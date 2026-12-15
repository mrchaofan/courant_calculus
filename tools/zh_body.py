"""Assemble the Chinese edition from the source scans and verified notation.

Run zh_regions.py once before `prepare DIR`. Translate DIR/source.json and
DIR/refine-source.json with zh_translate.py, saving out.json and refine-out.json
in DIR. Run `assemble DIR` to write the chapters, then build.py to render HTML.
Editing the published Markdown only requires running build.py.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor
from html import escape, unescape
from itertools import groupby
import json
from pathlib import Path
import re

import numpy as np
from PIL import Image

from extract import BOOK, FIGURES, print_label
from layout import ZH_BOOK
from source_paths import ROOT, SOURCES, normalize_source_links
from zh_regions import OPENINGS, WORK
from zh_refine import prepare_refinements
from zh_math_crop import safe_math_markup
from zh_display_bands import apply_bands
from zh_figure_prose import apply_figure_prose
from zh_inline_prose import apply_inline_prose

ZMD = SOURCES / "zh/markdown"
ZASSETS = SOURCES / "zh/notation"
MARKER = re.compile(r'^<a id="page-(\d+)"></a>\n\n## ([^\n]+)\n\n\[Original page\]\(([^)]+)\)\n', re.M)
TAG = re.compile(r'<img\b[^>]*>')
BAND = re.compile(r'^\[!\[([^\]]*)\]\(([^)]+)\)\]\([^)]+\)$')
TOKEN = re.compile("\ue000(\\d+)\ue001")
SYMBOL_FUNCTION = {"log","sin","cos","tan","lim","ln","exp","arc","cot","sgn","sec","sinh","cosh","tanh","dx","dy","dt"}
CAPTION_ONLY = {
    234: "Figure 3.2. Parabola. Figure 3.3. Cubic parabola.",
    260: "Figure 3.12. Figure 3.13. To illustrate the hyperbolic functions.",
    603: "Figure 8.3. Combination of vibrations. The proportions of the figure correspond to the assumption that the angular frequency is one.",
    604: "Figure 8.4. Combination of vibrations. The parameters and the equations of the resulting vibration are given in the caption.",
    605: "Figure 8.5. Combination of vibrations. The equations of the component vibrations and their sum are given beside the graph.",
}

def native_word(w):
    text = w[0].strip('.,;:!?“”"\'()[]')
    if not text:
        return True
    if text.lower() in SYMBOL_FUNCTION or (len(text)==1 and (w[5] or text not in ('a','A','I'))):
        return False
    if w[5] and len(text) <= 2:
        return False
    if re.fullmatch(r'[A-Za-z]{3,}(?:[-’\'][a-z]+)*-?', text):
        return w[3] or (not w[5] and len(text)>=4 and w[4] and text.lower() not in ('infty','infin','tanh','coth'))
    return w[3] and w[4]


def text_of(words):
    return " ".join(w[0] for w in words)


def english(text):
    return re.sub(r"\s+", " ", text.replace("*", "").replace("ﬁ","fi").replace("ﬂ","fl")).strip()


class TranslatorPage:
    def __init__(self, n):
        self.n = n
        self.key = f"p{n:04d}"
        self.regions, (self.ox,self.oy,self.sx,self.sy), self.lines = json.loads((WORK/"pages"/f"{n}.json").read_text())
        self.img = Image.open(SOURCES/"scans"/f"{self.key}.png")
        self.ink = ~np.array(self.img)
        self.tokens = []
        self.sequence = []
        self.fragments = []
        self.crops = 0

    def point_box(self, coords):
        x,y,r,b=coords
        return (x/self.sx+self.ox,y/self.sy+self.oy,r/self.sx+self.ox,b/self.sy+self.oy)

    def within(self, box):
        x0,y0,x1,y1 = self.point_box(box)
        return [l for l in self.lines if y0 <= l[0]-(l[2]*.30) < y1 and l[1][2]>=x0 and l[1][0]<x1]

    def token(self, markup, hint=""):
        self.tokens.append((markup, hint))
        return f"\ue000{len(self.tokens)-1}\ue001"

    def original(self, tag, hint=""):
        tag = re.sub(r'\balt="[^"]*"', 'alt="原书行内记号"',tag)
        return self.token(tag,hint)

    def glyph(self, box, line, hint):
        x,y,r,b=map(int,box)
        ink=self.ink[y:b,x:r]
        rows,cols=np.flatnonzero(ink.any(axis=1)),np.flatnonzero(ink.any(axis=0))
        if not len(rows):
            return None
        y0=max(0,y+int(rows[0])-2);y1=min(self.img.height,y+int(rows[-1])+3)
        x0=max(0,x+int(cols[0])-2);x1=min(self.img.width,x+int(cols[-1])+3)
        # A new inline image must have white on every edge.
        piece=self.ink[y0:y1,x0:x1]
        if piece[0].any() or piece[-1].any() or piece[:,0].any() or piece[:,-1].any():
            return None
        self.crops+=1
        path=ZASSETS/self.key/f"m{self.crops:03d}.png"
        path.parent.mkdir(exist_ok=True,parents=True)
        self.img.crop((x0,y0,x1,y1)).save(path)
        w,h=x1-x0,y1-y0
        size=max(line[2],8)
        width=w/self.sx/size
        offset=((line[0]-self.oy)*self.sy-y1)/self.sy/size
        markup=(f'<img class="inline-scan" src="../notation/{self.key}/{path.name}" alt="原书行内记号" '
                f'width="{w}" height="{h}" style="width:{width:.3f}em;height:auto;vertical-align:{offset:.3f}em">')
        return self.token(markup,hint)

    def cluster(self, line, words, region, fallback):
        """Resolve word spaces optically before separating prose and symbols."""
        if all(native_word(w) for w in words):
            return text_of(words)
        kinds=[native_word(w) for w in words]
        if not any(kinds):
            return fallback(text_of(words))
        groups=[(k,list(ws)) for k,ws in groupby(words,key=native_word)]
        x,y,r,b=region
        cols=self.ink[y:b,x:r].any(axis=0)
        cuts=[x]
        for (_,a),(_,z) in zip(groups,groups[1:]):
            end=round((a[-1][2]-self.ox)*self.sx)
            start=round((z[0][1]-self.ox)*self.sx)
            lo=max(x,end-5);hi=min(r,start+5)
            if hi<=lo:
                return fallback(text_of(words))
            gaps=np.flatnonzero(np.diff(np.r_[False,~cols[lo-x:hi-x],False])).reshape(-1,2)
            mids=[lo+(l+h)//2 for l,h in gaps if h-l>=4]
            if not mids:
                return fallback(text_of(words))
            cuts.append(min(mids,key=lambda v:abs(v-(end+start)/2)))
        cuts.append(r)
        pieces=[]
        for i,(k,ws) in enumerate(groups):
            if k:
                pieces.append(text_of(ws))
            else:
                g=self.glyph((cuts[i],y,cuts[i+1],b),line,text_of(ws))
                if not g:
                    return fallback(text_of(words))
                pieces.append(g)
        return " ".join(pieces)

    def inline(self, tag):
        name=re.search(r'\bsrc="[^"]+/([^"/]+)"',tag)[1]
        box=self.regions[name]
        x0,y0,x1,y1=self.point_box(box)
        lines=self.within(box)
        if len(lines)!=1:
            return self.original(tag)
        l=lines[0]
        words=[w for w in l[4] if x0-.4 <= (w[1]+w[2])/2 <= x1+.4]
        if not words:
            return self.original(tag)
        raw=text_of(words)
        # Keep detached footnote marks and stacked glyphs even when their
        # ordinary OCR transcription happens to contain a dictionary word.
        if self.ink[box[1]:box[3],box[0]:box[2]].any() and max(box[3]-box[1],1)/self.sy>1.38*l[2]:
            return self.original(tag,raw)
        if raw=='magnitu<!es.':
            return 'magnitudes.'
        if re.fullmatch(r'[a-zA-Z]+[.]\d',raw):
            text,foot=raw.split('.')
            return text+'. '+self.token('⁰¹²³⁴⁵⁶⁷⁸⁹'[int(foot)],'footnote '+foot)
        return self.cluster(l,words,box,lambda hint:self.original(tag,hint))

    def body_line(self,line,band,link):
        baseline,bbox,size,indent,words=line
        # Ordinary prose, captions, and exercise instructions all use the
        # same reading order. Centered mathematical displays stay as images.
        lex=[w for w in words if native_word(w) and re.search(r'[A-Za-z]{2,}',w[0])]
        raw=text_of(words)
        if not lex or (len(lex)<2 and not re.search(r'^(?:figure|where|hence|thus|therefore|since|proof|solution|example|or\b|for\b|which|and\b|then\b|if\b|with\b|yields?|becomes?|gives?|equals?|is\b|that\b|let\b|provided)\b',raw,re.I)):
            return None
        if raw.startswith('Figure '):
            raw=re.sub(r'^Figure\s+(\d+\.\d+)\s*',r'Figure \1. ',raw)
            if not any(re.search(r'[=+~{}\\|]', w[0]) for w in words):
                return raw
        if all(native_word(w) for w in words):
            return raw
        # A few tokens (numbers, enumeration and cross-reference labels)
        # are unambiguous in ordinary captions and numbered problems.
        if all(native_word(w) or re.fullmatch(r'[\d.,():;]+',w[0]) for w in words) and len(lex)>=2:
            return raw
        x0,y0,x1,y1=band
        # Restrict the geometry test to this record's own horizontal span.
        left=max(x0,round((words[0][1]-self.ox-1.6)*self.sx))
        right=min(x1,round((words[-1][2]-self.ox+1.6)*self.sx))
        if left>=right:
            return None
        def boundary(ideal,radius):
            center=round((ideal-self.oy)*self.sy)
            a=max(y0,center-radius);b=min(y1,center+radius+1)
            if b<=a:return None
            occupied=self.ink[a:b,left:right].any(axis=1)
            gaps=np.flatnonzero(np.diff(np.r_[False,~occupied,False])).reshape(-1,2)
            mids=[a+(lo+hi)//2 for lo,hi in gaps if hi-lo>=4]
            return min(mids,key=lambda v:abs(v-center)) if mids else None
        top=boundary(bbox[1]+.6,24);bottom=boundary(bbox[3]+1,25)
        if top is not None and bottom is not None and top<bottom and (bottom-top)/self.sy <= 1.5*size:
            result=self.cluster(line, words, (left,top,right,bottom), lambda _: None)
            if result is not None:
                return result
        # In a stacked expression the full scan remains the mathematical
        # reference. Use the recognizable words and refer to the original
        # expression instead of publishing unverified OCR as mathematics.
        results=[]
        for k,ws in groupby(words,key=native_word):
            ws=list(ws);value=text_of(ws)
            if k:
                results.append(value)
            elif re.fullmatch(r'\(?\d+(?:\.\d+)*[).,;]?',value):
                results.append(value)
            else:
                markup = safe_math_markup(self, line, words, ws, band, link)
                results.append(self.token(markup or f'[原式]({link})', value))
        return " ".join(results)

    def push(self,kind,value):
        if not value.strip():return
        self.sequence.append((kind,value.strip()))

    def text(self,value,continuation=True):
        value=english(value)
        if not value:return
        if self.sequence and self.sequence[-1][0]=='text' and continuation:
            previous=self.sequence[-1][1]
            if not re.search(r'[.!?;:][\"”\x27)]?$',previous) and len(previous.split())<195:
                separator=" "
                if previous.endswith('-') and value[:1].islower():
                    previous=previous[:-1];separator=""
                self.sequence[-1]=('text',previous+separator+value)
                return
        self.push('text',value)

    def scan(self,match):
        original=match[2]
        name=Path(original).name
        box=self.regions[name]
        label=f"原书图文，第 {print_label(self.n)} 页"
        fig=f"[![{label}]({original})]({original})"
        if self.n in CAPTION_ONLY:
            self.push('literal',fig)
            self.text(CAPTION_ONLY[self.n])
            return
        lines=self.within(box)
        # Connect PDF OCR records from one justified print line.
        rows=[]
        for l in lines:
            if rows and abs(rows[-1][0]-l[0])<.8 and 0<=l[4][0][1]-rows[-1][4][-1][2]<17:
                a=rows[-1]
                rows[-1]=[a[0],[min(a[1][0],l[1][0]),min(a[1][1],l[1][1]),max(a[1][2],l[1][2]),max(a[1][3],l[1][3])],a[2],a[3],a[4]+l[4]]
            else:rows.append(l)
        records=[self.body_line(l,box,original) for l in rows]
        _,y0,_,y1=self.point_box(box)
        guard=any(a<y1 and b>y0 for a,b in FIGURES.get(str(self.n),[]))
        # Remove only purely typographic facsimiles whose ink is completely
        # explained by normal English rows. All other bands remain available.
        height=(box[3]-box[1])/self.sy
        prose_only=bool(rows) and not guard and all(records) and all(TOKEN.search(t) is None for t in records) and height <= sum(l[2]*1.4 for l in rows)+4
        def paragraphs(start,end):
            buf='';last=None
            for l,t in zip(rows[start:end],records[start:end]):
                if not t:
                    self.text(buf);buf='';last=None;continue
                newpara=(last and (l[0]-last[0]>1.85*max(l[2],last[2]) or (l[3] and l[1][0]>last[1][0]+4)))
                if newpara:self.text(buf);buf=''
                if buf.endswith('-') and t[0].islower():buf=buf[:-1]+t
                else:buf=(buf+' '+t).strip()
                last=l
            self.text(buf)
        if prose_only:
            paragraphs(0,len(rows))
        else:
            cut=0
            if not guard and None in records:
                cut=records.index(None)
            paragraphs(0,cut)
            self.push('literal',fig)
            paragraphs(cut,len(rows))

    def compile(self,body,titles,part_id):
        for block in body.split('\n\n'):
            if not block.strip():continue
            header=re.search(r'\{#('+re.escape(part_id)+r'-s(\d+))\}\s*$',block)
            if header:
                zh=titles[int(header[2])-1]
                self.push('literal',f"### {zh} {{#{header[1]}}}")
                # Keep this slot in translation plans so existing translation IDs stay stable.
                b=BAND.fullmatch(block[4:header.start()].strip())
                if b:
                    url=b[2]
                    self.push('literal',f'[![{zh}]({url})]({url})')
                continue
            b=BAND.fullmatch(block.strip())
            if b:self.scan(b);continue
            self.text(TAG.sub(lambda m:self.inline(m[0]),block))
        plan=[];requests=[]
        for i,(kind,value) in enumerate(self.sequence):
            if kind=='literal':plan.append({'md':value});continue
            tokens={};hints={}
            def encode(m):
                mark='[[M'+str(len(tokens)+1)+']]'
                html,hint=self.tokens[int(m[1])];tokens[mark]=html
                if hint:hints[mark]=hint
                return mark
            value=TOKEN.sub(encode,value)
            id_=f"{self.key}-{i:03}"
            if not re.search('[a-zA-Z]',re.sub(r'\[\[M\d+\]\]','',value)):
                for t,img in tokens.items():value=value.replace(t,img)
                plan.append({'md':value});continue
            plan.append({'id':id_,'tokens':tokens})
            requests.append({'id':id_,'text':value, 'hints':hints})
        return plan,requests


def prepare_job(job):
    part_id,titles,n,body=job
    p=TranslatorPage(n)
    return n,p.compile(body,titles,part_id)


def input_pages(part):
    source=(SOURCES/'en/markdown'/f'{part["id"]}.md').read_text()
    markers=list(MARKER.finditer(source))
    for i,m in enumerate(markers):
        end=markers[i+1].start() if i+1<len(markers) else len(source)
        yield int(m[1]),m,source[m.end():end].strip()


def prepare(outdir):
    titles=json.loads((ROOT/'tools/zh_titles.json').read_text())
    # Translation IDs refer to the original extraction, before English editorial reflow.
    jobs = [
        (part['id'], titles[part['id']]['sections'], n,
         normalize_source_links((WORK / 'replay' / f'{n}.md').read_text(), 'en').strip())
        for part in BOOK['parts'] if part['kind'] == 'chapter'
        for n in range(part['start_pdf'], part['end_pdf'] + 1) if n not in OPENINGS
    ]
    plans={};records=[]
    with ProcessPoolExecutor(6) as pool:
        for n,(plan,rs) in pool.map(prepare_job,jobs):
            plans[str(n)]=plan;records.extend(rs)
    outdir.mkdir(parents=True,exist_ok=True)
    (outdir/'plan.json').write_text(json.dumps(plans,ensure_ascii=False))
    (outdir/'source.json').write_text(json.dumps(records,ensure_ascii=False))
    print(f"Prepared {len(records)} translation units on {len(plans)} pages.",flush=True)
    prepare_refinements(outdir)


def render_section_headings(chapter, part_id, titles):
    # The translated heading includes the printed star. Omit its duplicate scan
    # only when the image is explicitly labelled with that same heading.
    pattern = (
        r'^### (?P<title>[^\n]+?) \{#(?P<anchor>' + re.escape(part_id) + r'-s(?P<number>\d+))\}'
        r'(?:\n\n\[!\[(?P=title)\]\((?P<scan>[^)\n]+/p\d+/b\d+\.png)\)\]\((?P=scan)\))?'
    )
    def heading(match):
        title = titles[int(match['number']) - 1]
        return f"### {title} {{#{match['anchor']}}}"
    return re.sub(pattern, heading, chapter, flags=re.MULTILINE)


def assemble(outdir):
    titles=json.loads((ROOT/'tools/zh_titles.json').read_text())
    plans=json.loads((outdir/'plan.json').read_text())
    translated=json.loads((outdir/'out.json').read_text())
    def load_overrides(*names):
        merged = {}
        for name in names:
            path = ROOT / "tools" / name
            if path.exists():
                merged.update(json.loads(path.read_text()))
        return merged

    reviewed = load_overrides("zh_reviewed_pages.json", "zh_edited_pages.json",
                              "zh_definition_pages.json", "zh_reference_pages.json")
    special = load_overrides("zh_body_edits.json", "zh_caption_edits.json",
                             "zh_symbol_edits.json", "zh_extra_edits.json", "zh_proof_edits.json")
    special_tokens = {}
    for name in ("zh_caption_notation.json", "zh_symbol_notation.json", "zh_extra_notation.json", "zh_proof_notation.json"):
        for key, values in load_overrides(name).items():
            special_tokens.setdefault(key, {}).update(values)
    refined = json.loads((outdir/'refine-out.json').read_text())
    refined_tokens = json.loads((outdir/'refine-plan.json').read_text())
    original_records = {r['id']:r for r in json.loads((outdir/'source.json').read_text())}
    ZMD.mkdir(parents=True,exist_ok=True)
    contents = [f"# {ZH_BOOK}（第一卷）", "理查德·柯朗、弗里茨·约翰", "## 目录"]
    for p in BOOK['parts']:
        first=titles[p['id']]['title']
        if p['kind']=='chapter':first=f'第 {p["number"]} 章　{first}'
        contents.append(f'- [{first}]({p["id"]}.md)')
        sections=['# '+first]
        for n,m,b in input_pages(p):
            label={'C1':'封面','N1':'丛书书名页','N2':'出版者'}.get(print_label(n),f'第 {print_label(n)} 页')
            sections += [f'<a id="page-{n}"></a>',f'## {label}',f'[原始扫描页]({m[3]})']
            if str(n) in reviewed:
                sections.append(reviewed[str(n)])
                continue
            for unit in plans[str(n)]:
                if 'md' in unit:sections.append(unit['md']);continue
                key=unit['id']
                value=special.get(key, translated[key])
                tokens=dict(unit['tokens'])
                if key in refined and key not in special and key not in special_tokens:
                    value=refined[key]
                    tokens=dict(refined_tokens[key])
                # Make unambiguous printed-page references navigable in Chinese.
                for token,hint in original_records[key]['hints'].items():
                    page_ref=re.fullmatch(r'p\.\s*(\d{1,3})([).,;:]*)', hint)
                    if not page_ref or token not in tokens:
                        continue
                    page_number=int(page_ref[1])
                    if not 1<=page_number<=649:
                        continue
                    physical=page_number+25
                    target=next(part for part in BOOK['parts'] if part['start_pdf']<=physical<=part['end_pdf'])
                    tokens[token]=f'[第 {page_number} 页]({target["id"]}.md#page-{physical})'
                    value=re.sub(r'第\s*'+re.escape(token)+r'\s*页', lambda _:token, value)
                    tail=page_ref[2].translate(str.maketrans(').,;:', '）。，；：'))
                    if tail:
                        last=value.index(token)+len(token) if token in value else 0
                        following=value[last:].lstrip()
                        if last and not following.startswith(tuple('。，：；）.,);:')):
                            if '）' not in tail or '（' in value[:last] or '(' in value[:last]:
                                tokens[token]+=tail
                tokens.update(special_tokens.get(key,{}))
                if sorted(re.findall(r'\[\[M\d+\]\]',value))!=sorted(tokens):
                    raise ValueError('Unresolved mathematical symbols in '+key)
                for token,markup in tokens.items():
                    value=value.replace(token,markup)
                sections.append(value)
        chapter = normalize_source_links('\n\n'.join(sections).strip() + '\n', 'zh')
        if p['kind'] == 'chapter':
            chapter = render_section_headings(chapter, p['id'], titles[p['id']]['sections'])
            chapter = apply_figure_prose(chapter)
            chapter = apply_inline_prose(chapter)
            chapter = apply_bands(chapter)
        (ZMD/(p['id']+'.md')).write_text(chapter, encoding='utf-8')
    (ZMD / 'contents.md').write_text('\n\n'.join(contents) + '\n', encoding='utf-8')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage',choices=['prepare','assemble'])
    parser.add_argument('outdir',type=Path)
    args=parser.parse_args()
    (prepare if args.stage=='prepare' else assemble)(args.outdir)
