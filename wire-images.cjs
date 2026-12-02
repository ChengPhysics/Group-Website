/* Wire LOOSE images found in incoming/ into the site.
   Run with no arguments to see the slot map; runs automatically once images
   are present.

   Slots (label -> destination + page location):
     People:  pi, postdoc, phd1, phd2      -> img/people/  (people/index.html)
     News:    fci, spin, antiferromagnet   -> img/news/    (news/index.html)
*/
const fs = require('fs');
const path = require('path');

const SLOTS = {
  people: {
    page: 'people/index.html',
    dir: 'img/people',
    rel: '../img/people',
    entries: {
      pi: { alt: 'Portrait of Prof. Cheng Chen' },
      postdoc: { alt: 'Portrait of the postdoctoral researcher' },
      phd1: { alt: 'Portrait of a PhD student' },
      phd2: { alt: 'Portrait of a PhD student' },
    },
  },
  news: {
    page: 'news/index.html',
    dir: 'img/news',
    rel: '../img/news',
    entries: {
      fci: { link: 'https://arxiv.org/abs/2611.35057', alt: 'Screenshot of the arXiv abstract page' },
      spin: { link: 'https://arxiv.org/abs/2608.23711', alt: 'Screenshot of the arXiv abstract page' },
      antiferromagnet: { link: 'https://www.nature.com/articles/s41586-025-09377-1', alt: 'Screenshot of the Nature article page' },
    },
  },
};

const EXT = ['.jpg', '.jpeg', '.png', '.webp', '.gif', '.avif'];
const IMG_RE = new RegExp('\\.(' + EXT.map(e => e.slice(1)).join('|') + ')$', 'i');

// --- what is in incoming/? ------------------------------------------------
const incoming = fs.existsSync('incoming')
  ? fs.readdirSync('incoming').filter(f => IMG_RE.test(f))
  : [];

console.log('=== incoming/ 里的图片 ===');
if (!incoming.length) console.log('  （还没有图片）');
else incoming.forEach(f => console.log('  ' + f));

// --- slot map -------------------------------------------------------------
console.log('\n=== 接收清单 ===');
for (const [group, cfg] of Object.entries(SLOTS)) {
  console.log('\n' + (group === 'people' ? 'People 页' : 'News 页') + '  目标目录 ' + cfg.dir + '/');
  for (const label of Object.keys(cfg.entries)) {
    const found = incoming.find(f => f.toLowerCase().startsWith(label));
    console.log('  ' + label.padEnd(17) +
      (found ? '找到: ' + found : '缺失: 请放入 ' + label + '.<扩展名>'));
  }
}

if (!incoming.length) {
  console.log('\n没有图片可接入。把图片放进 incoming/ 后重新运行本脚本。');
  process.exit(0);
}

// --- place files + rewrite HTML -------------------------------------------
let changed = 0, missing = 0;
for (const [, cfg] of Object.entries(SLOTS)) {
  fs.mkdirSync(cfg.dir, { recursive: true });
}
for (const [group, cfg] of Object.entries(SLOTS)) {
  let html = fs.readFileSync(cfg.page, 'utf8');
  for (const [label, meta] of Object.entries(cfg.entries)) {
    const src = incoming.find(f => f.toLowerCase().startsWith(label));
    if (!src) { missing++; continue; }
    const ext = path.extname(src).toLowerCase();
    const dest = label + ext;
    fs.copyFileSync(path.join('incoming', src), path.join(cfg.dir, dest));
    console.log('\n  拷贝 incoming/' + src + '  ->  ' + cfg.dir + '/' + dest);

    const webPath = cfg.rel + '/' + dest;
    if (group === 'people') {
      // replace the dashed placeholder div with a real <img>
      const re = new RegExp('<div class="person__photo person__photo--placeholder">[^<]*</div>');
      const hit = html.match(re);
      if (!hit) { console.log('     WARN 没找到下一个占位 div，跳过 HTML 改写'); continue; }
      html = html.replace(re, '<img class="person__photo" src="' + webPath + '" alt="' + meta.alt + '">');
      console.log('     HTML: <img class="person__photo" src="' + webPath + '">');
    } else {
      // replace the placeholder div with a linked <img>
      const re = new RegExp('<div class="news-item__figure news-item__figure--placeholder">\\s*Screenshot\\s*<br>\\s*' +
        cfg.dir + '/' + label + '\\.jpg\\s*</div>');
      const hit = html.match(re);
      if (!hit) { console.log('     WARN 没找到对应占位 div，跳过 HTML 改写'); continue; }
      html = html.replace(re,
        '<a class="news-item__figure" href="' + meta.link + '">\n            <img src="' + webPath + '" alt="' + meta.alt + '">\n          </a>');
      console.log('     HTML: <a class="news-item__figure" href="' + meta.link + '"><img src="' + webPath + '"></a>');
    }
    changed++;
  }
  fs.writeFileSync(cfg.page, html, 'utf8');
}

console.log('\n=== 结果 ===');
console.log('  接入: ' + changed + ' 张   缺失: ' + missing + ' 张');
console.log('  提醒: 记得把 incoming/ 里的原图删掉或移走——它们不该被提交到仓库。');
