const assert = require("node:assert/strict");
const { once } = require("node:events");
const { test } = require("node:test");
const app = require("./app");

test("the app reports its version and health", async () => {
  const server = app.listen(0, "127.0.0.1");
  await once(server, "listening");
  try {
    const url = `http://127.0.0.1:${server.address().port}`;
    const health = await fetch(`${url}/health`);
    assert.equal(health.status, 200);
    assert.deepEqual(await health.json(), { status: "healthy" });
    const version = await fetch(`${url}/version`);
    assert.equal(version.status, 200);
    assert.deepEqual(await version.json(), { version: process.env.APP_VERSION || "1.0.0" });
    const home = await fetch(url);
    assert.equal((await home.json()).version, process.env.APP_VERSION || "1.0.0");
  } finally {
    server.close();
  }
});
