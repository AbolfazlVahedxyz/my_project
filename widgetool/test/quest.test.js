const { after, before, test } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const dataFile = path.join(os.tmpdir(), `widgetool-quest-test-${process.pid}.json`);
process.env.DATA_FILE = dataFile;
const { server } = require("../server");
const QuestEngine = require("../public/quests.js");

let base;
const day = () => new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Tehran", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date());
async function request(pathname, { method = "GET", body } = {}) {
  const response = await fetch(base + pathname, { method, headers: body ? { "content-type": "application/json" } : undefined, body: body ? JSON.stringify(body) : undefined });
  return { status: response.status, body: await response.json() };
}

before(async () => { await new Promise(resolve => server.listen(0, "127.0.0.1", resolve)); base = `http://127.0.0.1:${server.address().port}`; });
after(async () => { await new Promise(resolve => server.close(resolve)); fs.rmSync(dataFile, { force: true }); fs.rmSync(dataFile + ".tmp", { force: true }); });

test("shared quest engine calculates progress and rotates three daily quests", () => {
  const today = day();
  const quests = QuestEngine.questsForDay(today);
  assert.equal(quests.length, 3);
  assert.deepEqual(quests.map(q => q.id), QuestEngine.questsForDay(today).map(q => q.id));
  const context = { day: today, memberId: "m", member: { sleep: { day: today, ts: Date.now() } }, logs: [
    { memberId: "m", type: "water", amount: 3, day: today },
    { memberId: "m", type: "poop", amount: 1, day: today },
    { memberId: "m", type: "fart", amount: 1, day: today },
  ], moodLog: [{ memberId: "m", day: today, ts: Date.now() }], posts: [], pins: [], pets: [], plant: null };
  assert.equal(QuestEngine.questProgress(QuestEngine.QUESTS.find(q => q.id === "water3"), context), 3);
  assert.equal(QuestEngine.questProgress(QuestEngine.QUESTS.find(q => q.id === "move2"), context), 2);
  assert.equal(QuestEngine.questProgress(QuestEngine.QUESTS.find(q => q.id === "mood"), context), 1);
  assert.equal(QuestEngine.questProgress(QuestEngine.QUESTS.find(q => q.id === "sleep"), context), 1);
  const createdAt = new Date(`${today}T12:00:00Z`).getTime();
  const socialContext = { ...context, posts: [{ memberId: "m", day: today, ts: Date.now() }], pins: [{ fromId: "m", day: today, ts: Date.now() }], pets: [{ createdBy: "m", createdAt }], plant: { createdBy: "m", createdAt } };
  assert.equal(QuestEngine.questProgress(QuestEngine.QUESTS.find(q => q.id === "social"), socialContext), 2);
  assert.equal(QuestEngine.questProgress(QuestEngine.QUESTS.find(q => q.id === "pet"), socialContext), 1);
  assert.equal(QuestEngine.questProgress(QuestEngine.QUESTS.find(q => q.id === "plant"), socialContext), 1);
  const oldContext = { ...socialContext, pets: [{ createdBy: "m", createdAt: createdAt - 86400000 }], plant: { createdBy: "m", createdAt: createdAt - 86400000 } };
  assert.equal(QuestEngine.questProgress(QuestEngine.QUESTS.find(q => q.id === "pet"), oldContext), 0, "an old pet must not complete a new daily quest");
  assert.equal(QuestEngine.questProgress(QuestEngine.QUESTS.find(q => q.id === "plant"), oldContext), 0, "an old plant must not complete a new daily quest");
});

test("daily quest claim validates progress, rewards once, and syncs XP/coins", async () => {
  const today = day();
  let result = await request("/api/join", { method: "POST", body: { name: "Quest Tester", avatar: "🦊" } });
  assert.equal(result.status, 200);
  const room = result.body.roomCode;
  const memberId = result.body.memberId;
  const quest = QuestEngine.questsForDay(today)[0];
  const auth = { room, memberId };
  assert.ok(Array.isArray(result.body.state.questClaims));

  result = await request("/api/quest/claim", { method: "POST", body: { ...auth, questId: quest.id, day: today } });
  assert.equal(result.status, 400, "incomplete quest must not be claimable");

  if (quest.kind === "sum") await request("/api/log", { method: "POST", body: { ...auth, type: "water", amount: quest.target, day: today } });
  if (quest.kind === "count") for (const type of quest.types.slice(0, quest.target)) await request("/api/log", { method: "POST", body: { ...auth, type, amount: 1, day: today } });
  if (quest.kind === "mood") await request("/api/mood", { method: "POST", body: { ...auth, emoji: "😄", label: "عالی" } });
  if (quest.kind === "sleep") await request("/api/sleep", { method: "POST", body: { ...auth, minutes: 480, quality: "😴" } });
  if (quest.kind === "social") await request("/api/log", { method: "POST", body: { ...auth, type: "missyou", amount: 1, day: today } });
  if (quest.kind === "pet") await request("/api/pet/create", { method: "POST", body: { ...auth, name: "Quest Pet", species: "🦊" } });
  if (quest.kind === "plant") await request("/api/plant/create", { method: "POST", body: { ...auth, name: "Quest Plant", seed: "🌱" } });

  result = await request("/api/quest/claim", { method: "POST", body: { ...auth, questId: quest.id, day: today } });
  assert.equal(result.status, 200);
  const member = result.body.state.members.find(item => item.id === memberId);
  assert.equal(member.xp, quest.rewardXp);
  assert.equal(member.coins, quest.rewardCoins);
  assert.equal(result.body.state.questClaims.length, 1);

  result = await request("/api/quest/claim", { method: "POST", body: { ...auth, questId: quest.id, day: today } });
  assert.equal(result.status, 409, "duplicate claim must be rejected");
  result = await request("/api/quest/claim", { method: "POST", body: { ...auth, questId: "not-a-quest", day: today } });
  assert.equal(result.status, 400, "unknown quest must be rejected");
  result = await request("/api/quest/claim", { method: "POST", body: { ...auth, questId: quest.id, day: "2000-01-01" } });
  assert.equal(result.status, 400, "past-day claim must be rejected");
  result = await request(`/api/state?room=${room}&member=${memberId}`);
  assert.equal(result.body.state.members.find(item => item.id === memberId).xp, quest.rewardXp);
  assert.equal(result.body.state.questClaims.length, 1);
  const second = await request("/api/join", { method: "POST", body: { code: room, name: "Friend", avatar: "🐼" } });
  assert.equal(second.status, 200);
  const friendView = await request(`/api/state?room=${room}&member=${second.body.memberId}`);
  assert.equal(friendView.body.state.questClaims.length, 1, "other room members must see the claim");
  assert.equal(friendView.body.state.members.find(item => item.id === second.body.memberId).xp, 0);
});

test("decrement removes units without negative counts and only changes own logs", async () => {
  const today = day();
  const created = await request("/api/join", { method: "POST", body: { name: "Decrement Tester", avatar: "🦊" } });
  const room = created.body.roomCode;
  const memberId = created.body.memberId;
  const auth = { room, memberId };
  const friend = await request("/api/join", { method: "POST", body: { code: room, name: "Friend", avatar: "🐼" } });
  const friendAuth = { room, memberId: friend.body.memberId };
  const add = (who, type, amount, logDay = today) => request("/api/log", { method: "POST", body: { ...who, type, amount, day: logDay } });
  const ownTotal = state => (state.logs || []).filter(log => log.memberId === memberId && log.type === "poop").reduce((sum, log) => sum + log.amount, 0);

  await add(auth, "poop", 2);
  await add(auth, "poop", 1);
  await add(friendAuth, "poop", 4);

  let result = await request("/api/log/decrement", { method: "POST", body: { ...auth, type: "poop", amount: 1, day: today } });
  assert.equal(result.status, 200);
  assert.equal(result.body.decremented, 1);
  assert.equal(ownTotal(result.body.state), 2, "one unit should be removed from the newest log");

  result = await request("/api/log/decrement", { method: "POST", body: { ...auth, type: "poop", amount: 24, day: today } });
  assert.equal(result.body.decremented, 2, "cannot remove more than the available amount");
  assert.equal(ownTotal(result.body.state), 0);
  assert.equal(result.body.state.logs.filter(log => log.memberId === friendAuth.memberId && log.type === "poop").reduce((sum, log) => sum + log.amount, 0), 4, "another member's logs must be untouched");

  result = await request("/api/log/decrement", { method: "POST", body: { ...auth, type: "poop", amount: 1, day: today } });
  assert.equal(result.body.decremented, 0, "decrementing at zero must be a no-op");
  assert.equal(ownTotal(result.body.state), 0);

  const water = await add(auth, "water", 6);
  const waterLog = water.body.state.logs.find(log => log.memberId === memberId && log.type === "water");
  result = await request("/api/log/decrement", { method: "POST", body: { ...auth, type: "water", amount: 1, logId: waterLog.id } });
  assert.equal(result.body.decremented, 1);
  assert.equal(result.body.state.logs.find(log => log.id === waterLog.id).amount, 5, "a multi-unit log should be reduced, not deleted");

  result = await request("/api/log/decrement", { method: "POST", body: { ...auth, type: "unknown", amount: 1 } });
  assert.equal(result.status, 400);
});
