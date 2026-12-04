const REPO = 'ChengPhysics/Group-Website';
const BASE = 'https://chengphysics.github.io/Group-Website/';
const H = { 'User-Agent': 'Mozilla/5.0', Accept: 'application/vnd.github+json' };

(async () => {
  console.log('=== 远程 main HEAD ===');
  const rc = await fetch(`https://api.github.com/repos/${REPO}/commits/main`, { headers: H });
  const jc = await rc.json();
  console.log('  ' + jc.sha.slice(0, 8) + '  ' + jc.commit.message.split('\n')[0] + '  ' + jc.commit.committer.date);

  console.log('\n=== 最近 6 次 workflow 运行 ===');
  const r = await fetch(`https://api.github.com/repos/${REPO}/actions/runs?per_page=6`, { headers: H });
  const j = await r.json();
  j.workflow_runs.forEach(w => console.log('  ' + w.head_sha.slice(0, 8) + '  ' + w.status + '/' + (w.conclusion || '—') +
    '  ' + w.created_at + '  ' + w.event));
  const newest = j.workflow_runs[0];
  console.log('  → 最新运行: ' + newest.head_sha.slice(0, 8) + ' (' + newest.status + '/' + (newest.conclusion || '—') + ')');

  console.log('\n=== 线上内容核对 ===');
  const rl = await fetch(BASE + '?t=' + Date.now(), { headers: { 'User-Agent': 'Mozilla/5.0', 'Cache-Control': 'no-cache' } });
  const t = await rl.text();
  console.log('  CSS v' + (t.match(/style\.css\?v(\d+)/) || [])[1] + '   (本地 v44)');
  const checks = [
    ['About us', /<h2>About us<\/h2>/.test(t)],
    ['We have two ongoing Projects', /We have two ongoing Projects/.test(t)],
    ['IAQMEP 新文案 (defect-free arrays)', /assemble defect-free arrays/.test(t)],
    ['AQPU 新文案 (continuous atom loading)', /continuous atom/.test(t)],
    ['join us 链接', /welcome to <a href="join\/">join us<\/a>/.test(t)],
    ['旧 IAQMEP 文案', /Rather than engineering every coupling/.test(t)],
    ['旧 AQPU 文案', /Building a prototype quantum computer/.test(t)],
  ];
  checks.forEach(([k, v]) => console.log('    ' + (v ? '命中' : '没有') + '  ' + k));

  console.log('\n=== 判断 ===');
  const allNew = /assemble defect-free arrays/.test(t) && /continuous atom/.test(t) &&
                 /welcome to <a href="join\/">join us<\/a>/.test(t) && /style\.css\?v44/.test(t);
  if (allNew) {
    console.log('  ✅ 全部更新已上线');
  } else if (!newest.head_sha.startsWith('b6f3bcd')) {
    console.log('  ★ workflow 最新运行仍不是 b6f3bcd —— 这次 push 又没触发部署。');
    console.log('    请手动触发：Actions → Deploy site to GitHub Pages → Run workflow');
    console.log('    https://github.com/' + REPO + '/actions/workflows/deploy-pages.yml');
  } else {
    console.log('  workflow 已针对 b6f3bcd 运行，但线上内容仍是旧的');
    console.log('  状态: ' + newest.status + '/' + (newest.conclusion || '—'));
    if (newest.status !== 'completed') console.log('  → 还在跑，等一会儿再看。');
  }
})();
