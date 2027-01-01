const { after, before, test } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const dataFile = path.join(os.tmpdir(), `widgetool-api-test-${process.pid}.json`);
process.env.DATA_FILE = dataFile;
const { server } = require("../server");

let base;
before(async () => {
  await new Promise(resolve => server.listen(0, "127.0.0.1", resolve));
  base = `http://127.0.0.1:${server.address().port}`;
});

after(async () => {
  await new Promise(resolve => server.close(resolve));
  fs.rmSync(dataFile, { force: true });
  fs.rmSync(dataFile + ".tmp", { force: true });
});

async function request(pathname, { method = "GET", body, raw } = {}) {
  const response = await fetch(base + pathname, {
    method,
    headers: body || raw ? { "content-type": "application/json" } : undefined,
    body: raw ?? (body ? JSON.stringify(body) : undefined),
  });
  const text = await response.text();
  let json;
  try { json = JSON.parse(text); } catch { json = text; }
  return { status: response.status, body: json, headers: response.headers };
}

test("room, widgets, validation and static files work together", async () => {
  let result = await request("/api/join", { method: "POST", body: { name: "Test A", avatar: "🦊" } });
  assert.equal(result.status, 200);
  const room = result.body.roomCode;
  const memberId = result.body.memberId;

  result = await request("/api/join", { method: "POST", body: { name: "Test B", avatar: "🐼", code: room } });
  assert.equal(result.status, 200);
  assert.equal(result.body.state.members.length, 2);

  result = await request("/api/log", { method: "POST", body: { room, memberId, type: "water", amount: 6, day: "2026-12-31" } });
  assert.equal(result.status, 200);
  assert.equal(result.body.state.logs.at(-1).amount, 6);

  result = await request("/api/pet/create", { method: "POST", body: { room, memberId, name: "Milo", species: "🦊" } });
  const petId = result.body.state.pets[0].id;
  result = await request("/api/pet/action", { method: "POST", body: { room, memberId, petId, action: "feed" } });
  assert.equal(result.status, 200);
  assert.ok(result.body.state.pets[0].xp >= 15);

  result = await request("/api/plant/create", { method: "POST", body: { room, memberId, name: "Rose", seed: "🌹" } });
  assert.equal(result.status, 200);
  result = await request("/api/plant/action", { method: "POST", body: { room, memberId, action: "water" } });
  assert.equal(result.body.state.plant.water, 1);

  result = await request("/api/post", { method: "POST", body: { room, memberId, emoji: "☕", text: "coffee" } });
  const postId = result.body.state.posts[0].id;
  result = await request("/api/post/like", { method: "POST", body: { room, memberId, postId } });
  assert.equal(result.body.state.posts[0].likes.length, 1);
  result = await request("/api/post/comment", { method: "POST", body: { room, memberId, postId, text: "nice" } });
  assert.equal(result.body.state.posts[0].comments.length, 1);

  result = await request(`/api/state?room=${room}`);
  assert.equal(result.status, 401);
  result = await request(`/api/state?room=${room}&member=${memberId}`);
  assert.equal(result.status, 200);

  result = await request("/api/join", { method: "POST", raw: "{bad json" });
  assert.equal(result.status, 400);
  result = await request("/missing-file.js");
  assert.equal(result.status, 404);
  result = await request("/");
  assert.equal(result.status, 200);
  assert.match(result.headers.get("content-type"), /text\/html/);
});
