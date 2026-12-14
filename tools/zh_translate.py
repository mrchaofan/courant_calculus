"""Translate English prose records with a local MLX model.

Input is a JSON list of {"id": ..., "text": ...} records. [[M123]] denotes
a source formula or illustration; the output maps IDs to Chinese Markdown
text with those references preserved. Completed segments are cached locally.
"""

import argparse
from collections import Counter
import json
import os
from pathlib import Path
import re
import sqlite3
import time

PLACEHOLDER = re.compile(r"\[\[M\d+\]\]")
CHINESE = re.compile(r"[\u3400-\u9fff]")
SYSTEM = (
    "你是《微积分和数学分析引论》的译者。逐句忠实译成流畅的简体中文，用中国数学教材的术语。"
    "保留每一个公式占位符 [[M数字]]、数值和公式编号。充分、必要、当且仅当及否定必须区分。"
    "保留原意和人称。不添加公式、美元符号或占位符。原文是残句时只译已有文字。不要补写、解题或解释；只输出译文。"
)
VERSION = "qwen35-math-zh-4"
CONTEXT_SEPARATOR = "\x1e"
MODEL = Path.home() / "Documents/Models/Qwen3.5-4B-MLX-4bit"
SHORT = {
    "where": "其中", "with": "其中", "and": "且", "or": "或", "if": "若",
    "thus": "因此", "therefore": "因此", "hence": "故", "then": "则",
    "since": "因为", "for": "对于", "let": "设", "for example": "例如",
    "in fact": "事实上", "indeed": "事实上", "in particular": "特别地",
    "it follows that": "由此可知", "we obtain": "得到", "we have": "有",
    "we find": "可得", "we get": "可得", "that is": "即", "i.e.": "即",
    "in other words": "换言之", "consequently": "于是", "on the other hand": "另一方面",
    "as": "当", "is": "为", "namely": "即", "by": "由", "so that": "从而",
    "proof": "证明", "solution": "解", "example": "例", "examples": "例",
    "remark": "注", "remarks": "注", "definition": "定义", "theorem": "定理",
    "corollary": "推论", "lemma": "引理", "problems": "习题", "appendix": "附录",
    "and so": "于是", "in general": "一般地", "similarly": "同理",
}
PUNCT = str.maketrans({".":"。",":":"：",",":"，",";":"；","?":"？","!":"！"})


def plain(unit):
    return unit.split(CONTEXT_SEPARATOR)[-1]


def contextual_units(record):
    chunks = split_record(record["text"])
    result = []
    for chunk in chunks:
        context = record.get("context", "")
        hints = record.get("hints", {})
        if isinstance(hints, dict):
            clues = [f"{key} 表示 {hint}" for key,hint in hints.items() if key in chunk and hint]
            context = "；".join([str(context), *clues]).strip("；")
        result.append(f"{context[:360]}{CONTEXT_SEPARATOR}{chunk}" if context else chunk)
    return result


def literal(text):
    text = plain(text)
    if not re.search(r"[A-Za-z]", PLACEHOLDER.sub("", text)):
        return text
    key = text.strip(" \n\t,.;:!?").lower()
    if key in SHORT:
        tail = re.search(r"[,:;.?!]+$", text.strip())
        return SHORT[key] + (tail[0].translate(PUNCT) if tail else "")
    return None


def split_record(text, limit=950):
    """Bound inference length on actual sentence boundaries wherever possible."""
    text = text.strip()
    if not text:
        return []
    if len(PLACEHOLDER.findall(text)) > 4:
        sentences = re.split(r"(?<=[.;!?])\s+(?=[A-Z(])|(?<=\]\])\s+(?=(?:We|The|Here|It|This|If|Then|Finally|Now|Thus|Hence)\b)", text)
        if len(sentences) > 1:
            return [s for sentence in sentences for s in split_record(sentence, limit)]
        limit = min(limit, 410)
    if len(text) <= limit:
        return [text]
    pieces = []
    while len(text) > limit:
        span = text[:limit]
        possible = [m.end() for m in re.finditer(r'(?<=[.!?;])\s+|\n+', span)]
        cut = next((i for i in reversed(possible) if i >= limit // 3), 0)
        if not cut:
            possibilities = list(re.finditer(r",\s+|\s+(?:and|but|so that)\s+", span))
            cut = possibilities[-1].start() + 1 if possibilities else span.rfind(" ")
        if cut <= 0:
            cut = limit
        pieces.append(text[:cut].strip())
        text = text[cut:].strip()
    if text:
        pieces.append(text)
    return pieces


def normalize(output, source):
    source = plain(source)
    output = output.strip()
    if "$" not in source:
        output = output.replace("$","")
    output = re.sub(r"(?<!\[)\[\s*[Mm]\s*(\d+)\s*\](?!\])", r"[[M\1]]", output)
    if "[[M" not in source:
        output = PLACEHOLDER.sub("",output)
    output = output.replace(" devise ", "设计").replace("三角级展开", "三角级数展开")
    output = re.sub(r"^(?:译文|中文翻译|翻译|简体中文翻译|简体中文)[：:]\s*", "", output)
    output = re.sub(r"\[\s*\[\s*[Mm]\s*(\d+)\s*\]\s*\]", r"[[M\1]]", output)
    if ("当且仅当" in output and re.search(r"\bif\b", source, re.I)
            and not re.search(r"only|equivalen|necessary|sufficien|converse|precisely|exactly", source, re.I)):
        output = output.replace("当且仅当", "当")
    return output


def valid(source, target):
    source = plain(source)
    if not target or Counter(PLACEHOLDER.findall(source)) != Counter(PLACEHOLDER.findall(target)):
        return False
    if "<think>" in target or "</think>" in target:
        return False
    if re.search(r"(.{7,48})\1\1", target) and not re.search(r"(.{7,48})\1\1", source):
        return False
    if not CHINESE.search(target):
        words = re.findall(r"\b(?:[A-Z]?[a-z]{2,}|[A-Z]{3,})\b", PLACEHOLDER.sub("", source))
        if len(words) > 1:
            return False
    return True


class Model:
    def __init__(self, path):
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        from mlx import core as mx
        from mlx_lm import load
        from mlx_lm.models.cache import make_prompt_cache

        mx.set_cache_limit(256 * 1024**2)
        mx.set_memory_limit(6 * 1024**3)
        self.model, self.tok = load(str(path))
        a, b = self.prompt("AAA"), self.prompt("ZZZ")
        self.prefix = a[:next(i for i,(x,y) in enumerate(zip(a,b)) if x != y)]
        self.cache = make_prompt_cache(self.model)
        self.model(mx.array(self.prefix)[None, :], cache=self.cache)
        mx.eval([layer.state for layer in self.cache])

    def prompt(self, content):
        return self.tok.apply_chat_template(
            [{"role":"system","content":SYSTEM}, {"role":"user","content":content}],
            tokenize=True, add_generation_prompt=True, enable_thinking=False,
        )

    def batch(self, texts, retry=False):
        from mlx import core as mx
        from mlx_lm.generate import batch_generate
        instructions = "请严格只翻译下面的片段。占位符须原样出现且次数一致。\n" if retry else ""
        prompts, bindings, masked = [], [], []
        for unit in texts:
            mapping = {}
            def substitute(match):
                key = f"[[M{len(mapping)+1}]]"
                mapping[key] = match[0]
                return key
            # Adjacent crops sometimes constitute one printed expression.
            # Reference numbering is local to the model prompt, and the exact
            # original reference strings are restored in the Markdown.
            source = re.sub(r"\[\[M\d+\]\](?:[ \t]*\[\[M\d+\]\])*", substitute, plain(unit))
            bindings.append(mapping)
            masked.append(source)
            if CONTEXT_SEPARATOR in unit:
                hint = unit.split(CONTEXT_SEPARATOR, 1)[0]
                names = {original:key for key, group in mapping.items() for original in PLACEHOLDER.findall(group)}
                hint = PLACEHOLDER.sub(lambda m: names.get(m[0],m[0]), hint)
                source = f"参考信息（不翻译、不展开记号）：{hint}\n仅译以下英文：\n{source}"
            prompts.append(self.prompt(instructions + source))
        if any(p[:len(self.prefix)] != self.prefix for p in prompts):
            raise ValueError("The local tokenizer changed its conversation prefix")
        limits = [max(32, min(1024, int((len(p)-len(self.prefix))*2.15)+24)) for p in prompts]
        prompts = [p[len(self.prefix):] for p in prompts]
        response = batch_generate(
            self.model, self.tok, prompts, prompt_caches=[self.cache] * len(texts),
            max_tokens=limits, completion_batch_size=len(texts), prefill_batch_size=len(texts),
        )
        result = []
        for raw, source, mapping in zip(response.texts, masked, bindings):
            target = normalize(raw, source)
            target = PLACEHOLDER.sub(lambda m: mapping.get(m[0], ""), target)
            result.append(target)
        mx.clear_cache()
        return result


class TranslationMemory:
    def __init__(self, path, model):
        self.db = sqlite3.connect(path, timeout=90)
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("CREATE TABLE IF NOT EXISTS translations (edition TEXT, english TEXT, chinese TEXT, PRIMARY KEY(edition, english))")
        self.edition = VERSION + "-" + model.name
        self.items = dict(self.db.execute("SELECT english, chinese FROM translations WHERE edition=?", (self.edition,)))

    def save(self, updates):
        self.db.executemany("INSERT OR REPLACE INTO translations VALUES (?, ?, ?)",
                            ((self.edition,k,v) for k,v in updates.items()))
        self.db.commit()
        self.items.update(updates)


def translate_units(units, model, memory, batch_size, retry_first=False):
    pending = [t for t in dict.fromkeys(units) if t not in memory.items]
    known = {t: literal(t) for t in pending if literal(t) is not None}
    memory.save(known)
    pending = [t for t in pending if t not in known]
    # Similar lengths reduce padding; ensure output from each batch is durable.
    pending.sort(key=len)
    failed = pending if retry_first else []
    if retry_first:
        pending = []
    begin = time.monotonic()
    for i in range(0,len(pending),batch_size):
        batch = pending[i:i+batch_size]
        translated = model.batch(batch)
        updates = {}
        for english, chinese in zip(batch, translated):
            if valid(english, chinese):
                updates[english] = chinese
            else:
                failed.append(english)
        memory.save(updates)
        done = i+len(batch)
        if i == 0 or done % (batch_size*10) == 0 or done == len(pending):
            print(f"Translated {done}/{len(pending)} segments ({len(failed)} to retry, {time.monotonic()-begin:.0f}s).", flush=True)
    splits = {}
    for i in range(0,len(failed),batch_size):
        batch = failed[i:i+batch_size]
        for unit, chinese in zip(batch,model.batch(batch, retry=True)):
            english = plain(unit)
            if valid(english, chinese):
                memory.save({unit:chinese})
                continue
            # Preserve each source object literally if the model merges its
            # references. Batching the adjoining phrases also permits reuse.
            chunks = [c.strip() for c in re.split(r"(\[\[M\d+\]\])", english) if c.strip()]
            if len(chunks) == 1:
                chunks = split_record(english, max(12,len(english)//2))
            splits[unit] = chunks
        if i % (batch_size * 8) == 0 or i + len(batch) == len(failed):
            print(f"Retried {i + len(batch)}/{len(failed)} segments ({len(splits)} need phrase translation).", flush=True)
    pieces = list(dict.fromkeys(c for chunks in splits.values() for c in chunks))
    values = {c: literal(c) for c in pieces if literal(c) is not None}
    content = [c for c in pieces if c not in values]
    for j in range(0,len(content),batch_size):
        group = content[j:j+batch_size]
        values.update(zip(group, model.batch(group, retry=True)))
        if j % (batch_size * 16) == 0 or j + len(group) == len(content):
            print(f"Translated {j + len(group)}/{len(content)} adjoining phrases.", flush=True)
    remaining = {}
    for unit, chunks in splits.items():
        chinese = "".join(values[c] for c in chunks)
        if not valid(unit, chinese):
            remaining[plain(unit)] = chinese
        else:
            memory.save({unit:chinese})
    if remaining:
        example = next(iter(remaining.items()))
        raise ValueError(f"{len(remaining)} segments require review; first source and draft: {example!r}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--model", type=Path, default=MODEL)
    parser.add_argument("--cache", type=Path)
    parser.add_argument("--batch-size", type=int, default=6)
    parser.add_argument("--retry-first", action="store_true", help="Start uncached passages with the stricter retry prompt.")
    args = parser.parse_args()
    records = json.loads(args.input.read_text())
    parts = {r["id"]: contextual_units(r) for r in records}
    if len(parts) != len(records):
        raise ValueError("Duplicate record ID")
    cache = TranslationMemory(args.cache or args.input.parent/"translations.sqlite", args.model)
    flat = [unit for units in parts.values() for unit in units]
    print(f"{len(records)} records; {len(set(flat))} unique segments; {len(set(flat) & cache.items.keys())} cached.", flush=True)
    if any(unit not in cache.items for unit in flat):
        translate_units(flat, Model(args.model), cache, args.batch_size, args.retry_first)
    output = {key:"".join(cache.items[u] for u in units) for key,units in parts.items()}
    for r in records:
        if Counter(PLACEHOLDER.findall(r["text"])) != Counter(PLACEHOLDER.findall(output[r["id"]])):
            raise ValueError(f"Formula reference mismatch in {r['id']}")
    temporary = args.output.with_suffix(".tmp")
    temporary.write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n")
    temporary.replace(args.output)


if __name__ == "__main__":
    main()
