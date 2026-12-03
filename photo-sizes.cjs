const fs = require('fs');
const path = require('path');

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
  return null;
}

const t = fs.readFileSync('people/index.html', 'utf8');
const refs = [...new Set([...t.matchAll(/src="\.\.\/img\/people\/([^"]+)"/g)].map(m => m[1]))];

console.log('=== 成员照片：显示需求 vs 实际像素 ===');
console.log('  卡片显示 96x128 CSS 像素 → 视网膜屏需要 192x256');
console.log('');
console.log('  文件                实际尺寸     体积      过剩倍数');
console.log('  ' + '-'.repeat(58));
let total = 0;
for (const r of refs.sort()) {
  const p = path.join('img/people', r);
  const b = fs.readFileSync(p);
  const d = dims(b);
  total += b.length;
  const surplus = d ? (d[0] / 192) : 0;
  console.log('  ' + r.padEnd(20) + (d ? d[0] + 'x' + d[1] : '?').padEnd(13) +
    (b.length / 1024).toFixed(1).padStart(7) + ' KB   ' +
    surplus.toFixed(1) + '×' + (surplus > 2.5 ? '  ← 可缩小' : '  ✅'));
}
const cb = fs.readFileSync('img/chen.jpg');
const cd = dims(cb);
total += cb.length;
console.log('  ' + 'chen.jpg (PI)'.padEnd(20) + (cd ? cd[0] + 'x' + cd[1] : '?').padEnd(13) +
  (cb.length / 1024).toFixed(1).padStart(7) + ' KB   ' + (cd[0] / 212).toFixed(1) + '×');
console.log('  ' + '-'.repeat(58));
console.log('  合计 ' + (total / 1024).toFixed(0) + ' KB');

console.log('\n=== 如果全部压到 320x427 的预估 ===');
console.log('  （按当前 320x427 文件 15-17 KB 推算）');
const big = refs.filter(r => { const d = dims(fs.readFileSync(path.join('img/people', r))); return d && d[0] > 400; });
console.log('  可缩小的文件: ' + big.join(', '));
console.log('  预计从 ' + (big.reduce((a, r) => a + fs.statSync(path.join('img/people', r)).size, 0) / 1024).toFixed(0) +
  ' KB 降到约 ' + (big.length * 16) + ' KB');
