const test = require('node:test');
const assert = require('node:assert');
const http = require('http');
const { handler } = require('../server');

function get(path) {
  return new Promise((resolve) => {
    const srv = http.createServer(handler).listen(0, () => {
      http.get(`http://localhost:${srv.address().port}${path}`, (res) => {
        let body = '';
        res.on('data', (c) => (body += c));
        res.on('end', () => { srv.close(); resolve({ status: res.statusCode, body }); });
      });
    });
  });
}

test('health endpoint returns ok', async () => {
  const r = await get('/health');
  assert.strictEqual(r.status, 200);
  assert.strictEqual(JSON.parse(r.body).status, 'ok');
});

test('home page shows the app name', async () => {
  const r = await get('/');
  assert.strictEqual(r.status, 200);
  assert.match(r.body, /Pipeline Demo/);
});
