import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import MarkdownIt from 'markdown-it';
import texmath from 'markdown-it-texmath';
import katex from 'katex';
import { readingText } from './reading-edition.mjs';

const project = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const source = path.join(project, 'markdown');
const pdfFilename = 'Introduction to Calculus and Analysis I.pdf';
const publish = process.argv.includes('--pages');
const destination = publish ? path.join(project, 'dist') : project;
if (publish) fs.rmSync(destination, { recursive: true, force: true });
const output = path.join(destination, 'html');
fs.mkdirSync(output, { recursive: true });
const fonts = path.join(destination, 'assets/katex');
fs.mkdirSync(fonts, { recursive: true });
if (publish) {
  fs.copyFileSync(path.join(project, pdfFilename), path.join(destination, pdfFilename));
  fs.copyFileSync(path.join(project, 'assets/book.css'), path.join(destination, 'assets/book.css'));
  fs.cpSync(path.join(project, 'assets/figures'), path.join(destination, 'assets/figures'), {
    recursive: true, filter: entry => fs.statSync(entry).isDirectory() || entry.endsWith('.png')
  });
  fs.writeFileSync(path.join(destination, '.nojekyll'), '');
}
const katexDist = path.join(project, 'node_modules/katex/dist');
fs.copyFileSync(path.join(katexDist, 'katex.min.css'), path.join(fonts, 'katex.min.css'));
fs.cpSync(path.join(katexDist, 'fonts'), path.join(fonts, 'fonts'), { recursive: true, force: false });
fs.copyFileSync(path.join(project, 'node_modules/katex/LICENSE'), path.join(fonts, 'LICENSE'));

const esc = text => String(text).replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;').replaceAll('"', '&quot;');
const md = new MarkdownIt({ html: true, linkify: false }).use(texmath, { engine: katex, delimiters: 'dollars', katexOptions: { throwOnError: true, strict: 'ignore', output: 'htmlAndMathml' } });
const documents = fs.readdirSync(source).filter(n => n.endsWith('.md')).sort().map(name => {
  const text = fs.readFileSync(path.join(source, name), 'utf8');
  const match = text.match(/^<!-- (\{[^\n]*\}) -->\s*\n# ([^\n]+)\n/);
  if (!match) throw Error('缺少页码或一级标题 ' + name);
  return { ...JSON.parse(match[1]), title: match[2], text: text.slice(match[0].length), file: name, html: name.replace(/\.md$/, '.html') };
});
const numbers = '〇一二三四五六七八九';
const book = '微积分与数学分析引论';
const pdf = encodeURIComponent(pdfFilename);
const chapters = documents.filter(d => d.kind === 'chapter');
const chapterDir = path.join(project, 'chapters');
if (!publish) fs.mkdirSync(chapterDir, { recursive: true });
function headingLevel(doc) {
  if (doc.kind === 'chapter') return 1;
  if (doc.chapter === 3 && doc.file.startsWith('03-A08-')) {
    return doc.file.startsWith('03-A08-00') ? 3 : 4;
  }
  if (doc.chapter === 3 && doc.kind === 'section') return 3;
  if (/^01-S(?!00)|^05-AI{1,2}(?!00)\d/.test(doc.file)) return 3;
  return 2;
}
for (const chapter of publish ? [] : chapters) {
  chapter.collection = chapter.file.replace('-00-', '-');
  let previousAppendix;
  const pieces = documents.filter(d => d.chapter === chapter.chapter).map(doc => {
    const appendix = doc.kind === 'appendix' && doc.title.match(/^(?:第.章)?(附录(?: I{1,2})?)　(\*?A\..+)$/);
    const level = appendix ? 3 : headingLevel(doc);
    const body = doc.text.trim()
      .replace(/^(#{2,6}) /gm, (_, marks) => '#'.repeat(Math.min(6, marks.length + level - 1)) + ' ')
      .replace(/\]\(([^/:#()]+\.md)\)/g, '](../markdown/$1)');
    const heading = '#'.repeat(level) + ' ' + (appendix ? appendix[2] : doc.title);
    const prefix = appendix && appendix[1] !== previousAppendix ? '## ' + appendix[1] + '\n\n' : '';
    previousAppendix = appendix ? appendix[1] : undefined;
    return prefix + heading + (body ? '\n\n' + body : '');
  });
  fs.writeFileSync(path.join(chapterDir, chapter.collection), pieces.join('\n\n').trimEnd() + '\n');
}
const header = depth => '<header class="mast"><a class="brand" href="' + depth + 'index.html">' + book + '</a><span class="volume">第一卷</span><div class="mastnav"><a href="' + depth + 'index.html#contents">阅读目录</a><a href="' + depth + pdf + '">英文原书 ↗</a></div></header>';
function frame(title, body, depth = '') {
  return '<!doctype html>\n<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>' + esc(title) + ' · 柯朗与约翰</title><link rel="stylesheet" href="' + depth + 'assets/katex/katex.min.css"><link rel="stylesheet" href="' + depth + 'assets/book.css"></head><body><a class="skip" href="#main">跳至正文</a>' + header(depth) + body + '<footer>理查德·柯朗　弗里茨·约翰 <span>Introduction to Calculus and Analysis I</span></footer></body></html>';
}
function docLink(d, depth = '', text = d.title) {
  return '<a href="' + depth + encodeURIComponent(d.html) + '">' + md.renderInline(text) + '</a>';
}
function writePage(file, html) {
  if (publish && /(?:href|src)="[^"]*\.md(?:[?#"]|$)/i.test(html)) {
    throw Error('公开页面含有未发布的 Markdown 源稿链接：' + file);
  }
  fs.writeFileSync(file, html);
}
for (const [i, doc] of documents.entries()) {
  const h = [];
  const tokens = md.parse(publish ? readingText(doc, documents, md) : doc.text, {});
  for (let j = 0; j < tokens.length; j++) {
    const t = tokens[j];
    if (t.type === 'heading_open') {
      const text = tokens[j + 1].content;
      t.attrSet('id', 's-' + (h.length + 1));
      h.push({ text: text.replace(/\s*\[\d+\]\([^)]+\)$/, ''), id: t.attrGet('id'), level: +t.tag.slice(1) });
    }
    for (const c of t.children ?? []) {
      if (c.type === 'link_open') {
        const addr = c.attrGet('href');
        if (addr && /^[^/:?#]+\.md(?:#.*)?$/.test(addr)) c.attrSet('href', addr.replace(/\.md(?=#|$)/, '.html'));
      }
    }
  }
  let body = md.renderer.render(tokens, md.options, {});
  body = body.replace(/<p><img src="([^"]+)" alt="([^"]*)"\s*\/?><\/p>/g, (_, src, alt) => '<figure><img loading="lazy" src="' + src + '" alt="' + alt + '"/>' + (alt ? '<figcaption>' + alt + '</figcaption>' : '') + '</figure>');
  const jump = h.length > 1 && !(publish && doc.kind === 'contents') ? '<details class="jump"><summary>本页目录</summary><ul>' + h.map(q => '<li class="l' + q.level + '"><a href="#' + q.id + '">' + md.renderInline(q.text) + '</a></li>').join('') + '</ul></details>' : '';
  const ch = chapters.find(c => c.chapter === doc.chapter);
  const where = doc.chapter && ch ? docLink(ch, '', '第' + numbers[doc.chapter] + '章') : '第一卷';
  const siblings = doc.kind === 'chapter' ? documents.filter(q => q.chapter === doc.chapter && q !== doc) : [];
  const sectionLinks = siblings.length ? '<nav class="chapter-list"><h2>本章目录</h2>' + siblings.map(q => docLink(q)).join('') + '</nav>' : '';
  const links = '<nav class="turn"><span>' + (i ? '上一篇<br>' + docLink(documents[i - 1]) : '') + '</span><span>' + (i < documents.length - 1 ? '下一篇<br>' + docLink(documents[i + 1]) : '<a href="../index.html">返回目录</a>') + '</span></nav>';
  const collection = doc.collection ? '<a href="../chapters/' + encodeURIComponent(doc.collection) + '">整章 Markdown</a>' : '';
  const markdown = publish ? '' : '<a href="../markdown/' + encodeURIComponent(doc.file) + '">本页 Markdown</a>' + collection;
  const meta = '<div class="source"><a href="../' + pdf + '#page=' + doc.pdf[0] + '">原书 ' + esc(doc.pages) + ' ↗</a>' + markdown + '</div>';
  const article = '<main id="main" class="reader"><div class="crumb"><a href="../index.html">全卷</a><span>／</span>' + where + '</div><h1>' + md.renderInline(doc.title) + '</h1>' + meta + jump + '<article>' + body + '</article>' + sectionLinks + links + '</main>';
  writePage(path.join(output, doc.html), frame(doc.title, article, '../'));
}
const lead = chapters[0] ?? documents[0];
function group(label, docs, chapter) {
  if (!docs.length) return '';
  const title = chapter ? docLink(chapter, 'html/') : esc(label);
  const download = chapter && !publish ? '<a class="chapter-source" href="chapters/' + encodeURIComponent(chapter.collection) + '">整章 Markdown</a>' : '';
  const rows = docs.map(d => '<li>' + docLink(d, 'html/') + '<span>' + esc(d.pages) + '</span></li>');
  return '<section class="group"><div><h2>' + title + '</h2>' + download + '</div><ul>' + rows.join('') + '</ul></section>';
}
const directory = group('卷首', documents.filter(d => ['front', 'preface', 'contents'].includes(d.kind))) + chapters.map(c => group(c.title, documents.filter(d => d.chapter === c.chapter && d !== c), c)).join('') + group('卷末', documents.filter(d => d.kind === 'backmatter'));
const home = '<main id="main" class="home"><section class="lead"><div class="leadtext"><p class="eng">Introduction to Calculus and Analysis</p><h1>微积分与<br>数学分析引论</h1><p class="by">理查德·柯朗　弗里茨·约翰</p><p class="ed">第一卷　·　单变量微积分</p><a class="read" href="html/' + encodeURIComponent(lead.html) + '">从 ' + esc(lead.title) + ' 读起　→</a></div><figure class="frontfig"><img src="assets/figures/1-06.png" alt="半圆内的直角三角形。斜边上的高给出几何平均数，半径给出算术平均数"><figcaption>图 1.6　几何平均与算术平均</figcaption></figure></section><section id="contents"><div class="rulehead"><h2>阅读目录</h2><span>按原书编次</span></div>' + directory + '</section></main>';
writePage(path.join(destination, 'index.html'), frame(book, home));
console.log('已生成 ' + documents.length + ' 篇阅读页及首页。');
