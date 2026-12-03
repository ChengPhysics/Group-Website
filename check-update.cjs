const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

function dims(b) {
  if (b[0] === 0xFF && b[1] === 0xD8) {
    let i = 2;
    while (i < b.length - 9) {
      if (b[i] !== 0xFF) { i++; continue; }
      const m = b[i + 1];
      if (m === 0xC0 || m === 0xC1 || m === 0xC2) return [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)];
      i += 2 + b.readUInt16BE(i + 2);
    }
  }
  if (b.readUInt32BE(0) === 0x89504e47) return [b.readUInt32BE(16), b.readUInt32BE(20)];
  if (b.slice(0, 3).toString('ascii') === 'GIF') return [b.readUInt16LE(6), b.readUInt16LE(8)];
  return null;
}

const t = fs.readFileSync('people/index.html', 'utf8');
const refs = [...new Set([...t.matchAll(/src="\.\.\/img\/people\/([^"]+)"/g)].map(m => m[1]))];

console.log('=== img/people/ 根目录 ===');
const onDisk = fs.readdirSync('img/people').filter(f => /\.(jpe?g|png|webp)$/i.test(f)).sort();
for (const f of onDisk) {
  const p = path.join('img/people', f);
  const b = fs.readFileSync(p);
  const d = dims(b);
  const ar = d ? d[0] / d[1] : 0;
  const frameOk = Math.abs(ar - 0.75) < 0.02;
  const used = refs.includes(f);
  const mtime = fs.statSync(p).mtime;
  console.log('  ' + (used ? '✓' : '★') + ' ' + f.padEnd(20) + (d ? d[0] + 'x' + d[1] : '?').padEnd(12) +
    (b.length / 1024).toFixed(1).padStart(7) + ' KB   ' +
    (frameOk ? '3:4 ✅' : '★ ' + ar.toFixed(2) + ':1') +
    '   ' + mtime.toLocaleString().slice(0, 16));
}

console.log('\n=== 未引用的文件（可能是新上传但名字不对）===');
const orphans = onDisk.filter(f => !refs.includes(f));
if (!orphans.length) console.log('  无');
else orphans.forEach(f => {
  const b = fs.readFileSync(path.join('img/people', f));
  const h = crypto.createHash('sha256').update(b).digest('hex').slice(0, 12);
  // find an identical file among the referenced ones
  const same = refs.find(r => {
    const q = path.join('img/people', r);
    return fs.existsSync(q) && crypto.createHash('sha256').update(fs.readFileSync(q)).digest('hex').slice(0, 12) === h;
  });
  console.log('  ' + f.padEnd(24) + (b.length / 1024).toFixed(1).padStart(7) + ' KB' +
    (same ? '  内容与 ' + same + ' 相同' : '  ★ 无对应引用'));
});

console.log('\n=== 页面引用是否都能解析 ===');
for (const r of refs) {
  const p = path.join('img/people', r);
  const ok = fs.existsSync(p);
  console.log('  ' + (ok ? 'ok  ' : 'FAIL') + '  ' + r);
}

console.log('\n=== 最近 30 分钟内修改的图片 ===');
const recent = [];
for (const dir of ['img/people', 'img/people/good size', 'img/people/photo', 'img/news', 'img']) {
  if (!fs.existsSync(dir)) continue;
  for (const f of fs.readdirSync(dir)) {
    const p = path.join(dir, f);
    if (!fs.statSync(p).isFile()) continue;
    if (!/\.(jpe?g|png|webp|gif)$/i.test(f)) continue;
    const mt = fs.statSync(p).mtime;
    if (mt > new Date(Date.now() - 30 * 60 * 1000)) {
      recent.push([p, mt, fs.statSync(p).size]);
    }
  }
}
recent.sort((a, b) => b[1] - a[1]);
if (!recent.length) console.log('  无');
else recent.forEach(([p, mt, sz]) => console.log('  ' + p.padEnd(40) +
  (sz / 1024).toFixed(1).padStart(9) + ' KB   ' + mt.toLocaleString().slice(0, 16)));
