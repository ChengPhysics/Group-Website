const REPO = 'ChengPhysics/Group-Website';
const BASE = 'https://chengphysics.github.io/Group-Website/';
const H = { 'User-Agent': 'Mozilla/5.0', Accept: 'application/vnd.github+json' };

(async () => {
  console.log('=== 远程 main HEAD ===');
  const rc = await fetch(`https://api.github.com/repos/${REPO}/commits/main`, { headers: H });
  if (rc.ok) {
    const j = await rc.json();
    console.log('  ' + j.sha.slice(0, 8) + '  ' + j.commit.message.split('\n')[0] + '  ' + j.commit.committer.date);
  } else console.log('  HTTP ' + rc.status);

  console.log('\n=== 最近 5 次 workflow 运行 ===');
  const r = await fetch(`https://api.github.com/repos/${REPO}/actions/runs?per_page=5`, { headers: H });
  const j = await r.json();
  j.workflow_runs.forEach(w => console.log('  ' + w.head_sha.slice(0, 8) + '  ' + w.status + '/' + (w.conclusion || '—') +
    '  created ' + w.created_at + '  event=' + w.event));
  const newest = j.workflow_runs[0];
  console.log('  → 最新运行对应的提交: ' + newest.head_sha.slice(0, 8));

  console.log('\n=== 线上内容 ===');
  const rl = await fetch(BASE + '?t=' + Date.now(), { headers: { 'User-Agent': 'Mozilla/5.0', 'Cache-Control': 'no-cache' } });
  const t = await rl.text();
  console.log('  CSS v' + (t.match(/style\.css\?v(\d+)/) || [])[1]);
  console.log('  Research 副标题: ' + (/We have two ongoing Projects/.test(t) ? '✅ 已更新' : '★ 仍是 "Two projects, one platform"'));
  console.log('  About: ' + (/<h2>About us<\/h2>/.test(t) ? 'About us（新）' : '旧'));
  console.log('  H1: ' + ((t.match(/<h1>([^<]*)<\/h1>/) || [])[1] || '?'));

  console.log('\n=== 诊断 ===');
  if (newest.head_sha.startsWith('7fae9e6')) {
    console.log('  workflow 已针对 7fae9e6 运行过（' + newest.status + '/' + (newest.conclusion || '—') + '）');
    if (newest.conclusion === 'success' && !/We have two ongoing Projects/.test(t)) {
      console.log('  但线上内容还是旧的 —— 可能是 CDN 缓存，稍等再试或强制刷新。');
    }
  } else {
    console.log('  ★ 仍没有针对 7fae9e6 的运行 —— 部署没有被触发。');
    console.log('    需要手动触发：Actions → Deploy site to GitHub Pages → Run workflow');
  }
})();
