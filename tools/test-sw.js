#!/usr/bin/env node
/* Runs sw.js (Final Boss offline support) against a stand-in browser: a fake cache store and a network that can be
   switched off. Reads the real files from disk (the shared games/brand files from the games clone next to this repo,
   or a stand-in if it isn't there). Checks that the page, a question bank and the 🔢 New numbers scripts
   (assets/gen.js and games/brand/chemparse.v2.js) all work offline after one online visit.
   Modeled on teas/tools/test-sw.js. This checks the worker's logic, not a real phone.
   node tools/test-sw.js */
"use strict";
const fs = require("fs"), path = require("path"), vm = require("vm");
const ROOT = path.resolve(__dirname, ".."), GAMES = path.resolve(ROOT, "..", "games");
const ORIGIN = "https://itsdrdan.github.io", SCOPE = ORIGIN + "/finalexam/";
let fails = 0, checks = 0;
const ok = (c, m) => { checks++; if (!c) { fails++; console.log("  ✗ " + m); } };

const stores = new Map();
const keyOf = r => new URL(typeof r === "string" ? r : r.url, SCOPE).href;
const noSearch = u => u.split("?")[0];
class FakeCache {
  constructor() { this.m = new Map(); }
  async match(req, o = {}) { const k = keyOf(req); if (this.m.has(k)) return this.m.get(k).clone(); if (o.ignoreSearch) for (const [u, r] of this.m) if (noSearch(u) === noSearch(k)) return r.clone(); return undefined; }
  async put(req, res) { this.m.set(keyOf(req), res); }
  async delete(req) { return this.m.delete(keyOf(req)); }
  async add(req) { const res = await net(req); if (!res.ok) throw new TypeError("bad response " + res.status); await this.put(req, res); }
  async addAll(reqs) { for (const r of reqs) await this.add(r); }
  async keys() { return [...this.m.keys()].map(u => ({ url: u })); }
}
const caches = {
  async open(n) { if (!stores.has(n)) stores.set(n, new FakeCache()); return stores.get(n); },
  async keys() { return [...stores.keys()]; },
  async delete(n) { return stores.delete(n); }
};
const NET = { mode: "online", log: [] };
async function net(req) {
  const url = new URL(typeof req === "string" ? req : req.url, SCOPE); NET.log.push(url.pathname + url.search);
  if (NET.mode === "offline") throw new TypeError("Failed to fetch");
  const mk = (body, status) => { const r = new Response(body, { status }); Object.defineProperty(r, "type", { value: "basic" }); return r; };
  let f;
  if (url.pathname.startsWith("/games/")) { f = path.join(GAMES, url.pathname.slice(7)); if (!fs.existsSync(f)) return mk("/* stand-in chemparse */ var ChemParse={};", 200); }
  else f = path.join(ROOT, decodeURIComponent(url.pathname.replace(/^\/finalexam\//, "")) || "index.html");
  if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) f = path.join(f, "index.html");
  if (!fs.existsSync(f)) return mk("Not found", 404);
  return mk(fs.readFileSync(f), 200);
}
const handlers = {};
const self = { addEventListener: (t, f) => { handlers[t] = f; }, skipWaiting: async () => {}, clients: { claim: async () => {} }, registration: { scope: SCOPE } };
class ScopedRequest extends Request { constructor(u, o) { super(typeof u === "string" ? new URL(u, SCOPE).href : u, o && o.cache ? {} : o); } }
const ctx = vm.createContext({ self, caches, fetch: net, Request: ScopedRequest, Response, URL, Promise, setTimeout, console, location: { origin: ORIGIN } });
vm.runInContext(fs.readFileSync(path.join(ROOT, "sw.js"), "utf8"), ctx, { filename: "sw.js" });
const fire = async type => { let p; handlers[type]({ waitUntil: x => { p = x; } }); await p; };
const get = async (url, mode = "no-cors") => { let p = null; const req = new Request(new URL(url, SCOPE).href); Object.defineProperty(req, "mode", { value: mode });
  handlers.fetch({ request: req, respondWith: x => { p = x; } }); return p ? await p : null; };
const settle = () => new Promise(r => setTimeout(r, 20));
const CACHE = vm.runInContext("CACHE", ctx);
const html = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");
const GENSRC = (html.match(/<script src="(assets\/gen\.js\?v=[^"]+)"/) || [])[1];
const BANK = "data/bank-1A.json?v=test1";

(async () => {
  ok(GENSRC, "index.html loads assets/gen.js?v=… (needed for the 🔢 test)");
  await fire("install"); await fire("activate");
  const c = await caches.open(CACHE);
  ok(await c.match("./"), "install saves the page");

  // one online visit: the page loads its scripts and a bank
  let r = await get(SCOPE, "navigate"); ok(r && r.status === 200, "page loads online");
  r = await get(GENSRC); ok(r && r.status === 200, "gen.js loads online");
  r = await get(ORIGIN + "/games/brand/chemparse.v2.js"); ok(r && r.status === 200, "chemparse loads online");
  r = await get(BANK); ok(r && r.status === 200, "a bank loads online");
  await settle();
  const saved = (await c.keys()).map(k => k.url);
  ok(saved.includes(SCOPE + GENSRC), "gen.js is saved after one visit");
  ok(saved.includes(ORIGIN + "/games/brand/chemparse.v2.js"), "chemparse is saved after one visit");

  // offline: everything the 🔢 option needs still loads
  NET.mode = "offline";
  for (const [u, m, what] of [[SCOPE, "navigate", "page"], [GENSRC, "no-cors", "gen.js"], [ORIGIN + "/games/brand/chemparse.v2.js", "no-cors", "chemparse"], [BANK, "cors", "bank"]]) {
    r = await get(u, m); ok(r && r.status === 200, what + " loads offline (got " + (r && r.status) + ")");
  }
  { const g = await get(GENSRC); ok(g && String(await g.text()).includes("FBGEN"), "offline gen.js is the real file"); }

  // a new gen.js version replaces the old one instead of piling up
  NET.mode = "online";
  const next = GENSRC.replace(/v=[^&]+/, "v=next");
  r = await get(next); ok(r && r.status === 200, "new gen.js version loads"); await settle();
  const now = (await c.keys()).map(k => k.url).filter(u => u.includes("/assets/gen.js"));
  ok(now.length === 1 && now[0].endsWith("v=next"), "only the newest gen.js is kept: " + now.join(", "));

  // things the worker must leave alone
  ok(await get("https://script.google.com/macros/s/x/exec") === null, "stats/report requests go straight to the network");
  ok(await get(ORIGIN + "/games/track.js") === null, "other shared games files are not intercepted");

  if (fails) { console.log(`✗ test-sw: ${fails} of ${checks} checks failed`); process.exit(1); }
  console.log(`✓ test-sw: all ${checks} offline checks passed (page, bank, gen.js, chemparse)`);
})().catch(e => { console.log("✗ test-sw crashed: " + e.stack); process.exit(1); });
