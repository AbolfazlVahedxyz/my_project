/* Shared daily-quest engine: browser global + Node.js module. */
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.WidgetoolQuests = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  const QUESTS = [
    { id: "water3", emoji: "💧", title: "۳ جرعه آب", description: "امروز ۳ جرعه آب ثبت کن.", kind: "sum", types: ["water"], target: 3, rewardXp: 20, rewardCoins: 10 },
    { id: "move2", emoji: "💨", title: "۲ حرکت روزانه", description: "۲ ثبت از ریدن، گوزیدن یا دلتنگی انجام بده.", kind: "count", types: ["poop", "fart", "missyou"], target: 2, rewardXp: 25, rewardCoins: 12 },
    { id: "mood", emoji: "🫧", title: "حالم رو ثبت کنم", description: "امروز یه مود برای خودت انتخاب کن.", kind: "mood", target: 1, rewardXp: 15, rewardCoins: 8 },
    { id: "sleep", emoji: "😴", title: "خواب خوب", description: "امروز ساعت خوابت رو ثبت کن.", kind: "sleep", target: 1, rewardXp: 20, rewardCoins: 10 },
    { id: "social", emoji: "💌", title: "یه لطف به رفیق", description: "امروز دلتنگی ثبت کن یا یه پست/پین بفرست.", kind: "social", target: 1, rewardXp: 30, rewardCoins: 15 },
    { id: "pet", emoji: "🦦", title: "دوست جدید", description: "یه حیون برای اتاق خودت بساز.", kind: "pet", target: 1, rewardXp: 25, rewardCoins: 12 },
    { id: "plant", emoji: "🌱", title: "یه باغچه‌ی کوچک", description: "یه گیاه برای باغ اتاق بکار.", kind: "plant", target: 1, rewardXp: 20, rewardCoins: 10 },
  ];

  function timestampDay(ts, context) {
    if (!ts) return "";
    try {
      if (context && typeof context.dayOf === "function") return context.dayOf(ts);
      return new Date(ts).toISOString().slice(0, 10);
    } catch { return ""; }
  }

  function inDay(item, day, context) {
    if (!item) return false;
    if (item.day) return item.day === day;
    return timestampDay(item.ts ?? item.createdAt, context) === day;
  }

  function questProgress(quest, context = {}) {
    if (!quest || !context) return 0;
    const day = context.day;
    const memberId = context.memberId;
    const logs = (context.logs || []).filter(log => log && log.memberId === memberId && inDay(log, day, context));
    if (quest.kind === "sum" || quest.kind === "count") {
      const matching = logs.filter(log => (quest.types || []).includes(log.type));
      if (quest.kind === "sum") return matching.reduce((sum, log) => sum + (Number(log.amount) || 1), 0);
      return matching.length;
    }
    if (quest.kind === "mood") {
      const entries = (context.moodLog || []).filter(entry => entry && entry.memberId === memberId && inDay(entry, day, context));
      if (entries.length) return entries.length;
      return context.member?.mood && inDay(context.member.mood, day, context) ? 1 : 0;
    }
    if (quest.kind === "sleep") return context.member?.sleep && inDay(context.member.sleep, day, context) ? 1 : 0;
    if (quest.kind === "social") {
      const missYou = logs.filter(log => log.type === "missyou").length;
      const posts = (context.posts || []).filter(post => post && post.memberId === memberId && inDay(post, day, context)).length;
      const pins = (context.pins || []).filter(pin => pin && pin.fromId === memberId && inDay(pin, day, context)).length;
      return missYou + posts + pins;
    }
    if (quest.kind === "pet") return (context.pets || []).filter(pet => pet && pet.createdBy === memberId && inDay(pet, day, context)).length;
    if (quest.kind === "plant") return context.plant?.createdBy === memberId && inDay(context.plant, day, context) ? 1 : 0;
    return 0;
  }

  function questsForDay(day) {
    const text = String(day || "widgetool");
    let seed = 0;
    for (let i = 0; i < text.length; i++) seed = (seed * 31 + text.charCodeAt(i)) >>> 0;
    const start = seed % QUESTS.length;
    return [0, 1, 2].map(offset => QUESTS[(start + offset) % QUESTS.length]);
  }

  return { QUESTS, questsForDay, questProgress };
});
