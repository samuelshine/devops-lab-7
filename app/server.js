const http = require('http');

const info = {
  app: 'pipeline-demo',
  version: process.env.APP_VERSION || '1.0.0',
  build: process.env.BUILD_NUMBER || 'local',
  commit: (process.env.GIT_SHA || 'unknown').slice(0, 7),
  deployedBy: process.env.DEPLOYED_BY || 'manual',
};

function page() {
  const rows = Object.entries(info)
    .map(([k, v]) => `<tr><th>${k}</th><td>${v}</td></tr>`).join('');
  return `<!doctype html><html><head><meta charset="utf-8"><title>Pipeline Demo</title>
<style>body{font-family:system-ui;background:#0f172a;color:#e2e8f0;display:grid;place-items:center;height:100vh;margin:0}
.card{background:#1e293b;padding:40px 56px;border-radius:14px;min-width:420px}
h1{margin:0 0 6px}p{color:#94a3b8;margin:0 0 24px}th{text-align:left;color:#94a3b8;padding:8px 32px 8px 0}
td{font-family:monospace;font-size:17px}.ok{color:#4ade80}</style></head>
<body><div class="card"><h1>Pipeline Demo</h1><p>DevOps Lab 7 &middot; CI/CD with Jenkins and GitHub Actions</p>
<table>${rows}<tr><th>status</th><td class="ok">&#9679; deployed</td></tr></table></div></body></html>`;
}

function handler(req, res) {
  if (req.url === '/health') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    return res.end(JSON.stringify({ status: 'ok', ...info }));
  }
  res.writeHead(200, { 'Content-Type': 'text/html' });
  res.end(page());
}

if (require.main === module) {
  const port = process.env.PORT || 3000;
  http.createServer(handler).listen(port, () => console.log(`pipeline-demo on :${port}`));
}

module.exports = { handler, info };
