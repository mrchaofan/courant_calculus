function link(doc, label = doc.title, fragment = '') {
  return '[' + label + '](' + encodeURIComponent(doc.html) + fragment + ')';
}

function contents(source, documents, md) {
  // Rendering the printed contents separately keeps the Chinese contents' heading IDs stable.
  const lines = [
    '<details class="jump"><summary>按原书页码查阅</summary>',
    md.render(source.text).trimEnd(),
    '</details>'
  ];
  for (const doc of documents.filter(d => d.chapter > 0 || d.kind === 'backmatter')) {
    const top = doc.kind === 'chapter' || doc.kind === 'backmatter';
    lines.push('', (top ? '## ' : '### ') + link(doc), '');
    const tokens = md.parse(doc.text, {});
    let ordinal = 0;
    for (let i = 0; i < tokens.length; i++) {
      if (tokens[i].type !== 'heading_open') continue;
      ordinal++;
      const heading = tokens[i + 1].content;
      if (tokens[i].tag === 'h2' && (/^\*?\s*[a-z]\./.test(heading) || doc.kind === 'chapter')) {
        lines.push('- ' + link(doc, heading, '#s-' + ordinal));
      }
    }
  }
  return lines.join('\n');
}

function subjectIndex(doc, documents) {
  const sections = documents.filter(d => d.chapter && d.text.trim());
  const intro = '索引按英文字母顺序排列。点击页码可对照英文原书，点击节名可阅读相应译文。';
  return doc.text.split('\n').map(line => {
    if (line.startsWith('本索引')) return intro;
    const refs = [...line.matchAll(/\[([\d–—-]+)\]\([^)]*?\.pdf#page=(\d+)\)/gi)];
    if (!refs.length) return line;
    const targets = new Set();
    for (const match of refs) {
      const [start, suffix = start] = match[1].split(/[–—-]/);
      // The index also abbreviates ranges, e.g. 421–3 for 421–423.
      let end = Number(start.slice(0, Math.max(0, start.length - suffix.length)) + suffix);
      if (end < Number(start)) end += 10 ** suffix.length;
      const first = Number(match[2]);
      const last = first + end - start;
      // A printed page can span two sections. Include both when their ranges overlap.
      const matches = sections.filter(d => d.pdf[0] <= last && first <= d.pdf[1]);
      if (!matches.length) throw Error('索引页码没有对应章节：' + match[1]);
      for (const section of matches) targets.add(section);
    }
    return line.trimEnd() + '　' + [...targets].map(d => link(d)).join('、');
  }).join('\n');
}

export function readingText(doc, documents, md) {
  if (doc.kind === 'contents') return contents(doc, documents, md);
  if (doc.kind === 'backmatter' && doc.title === '索引') return subjectIndex(doc, documents);
  return doc.text;
}
