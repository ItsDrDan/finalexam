#!/usr/bin/env node
/* Regression test for the Boss Battle builder and answer mapping (added in the 2026-11-18 ACS-rigor audit).
   Runs the shipped buildExam() from index.html against the real banks.  Usage: node tools/test_exam.js [runs=400] */
const fs = require('fs'), path = require('path'), assert = require('assert');
const ROOT = path.join(__dirname, '..'), html = fs.readFileSync(path.join(ROOT, 'index.html'), 'utf8');
const grab = re => { const m = html.match(re); if (!m) throw new Error('not found ' + re); return m[0]; };
const N = +(process.argv[2] || 400);
const src = [grab(/const COURSES=\{[\s\S]*?\nconst MODES=/).replace(/\nconst MODES=$/, ''), grab(/const DMIX=[^\n]*\n/), grab(/const TOPIC_W=\{[\s\S]*?\};\n/),
  grab(/function buildExam\(len\)\{[\s\S]*?\nfunction bossStart/).replace(/\nfunction bossStart$/, ''),
  grab(/const stillWeak=[^\n]*/), grab(/const mixTopics=[\s\S]*?return out\};/)].join('\n');
const BANK = {}, BYID = {};
for (const c of ['3A', '3B', '1A', '1B', '28A', '28B']) { BANK[c] = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'bank-' + c + '.json'))); BANK[c].forEach((q, i) => { q.id = c + '-' + i; q.course = c; BYID[q.id] = q; }); BANK[c] = BANK[c].filter(q => !q.off); }
/* retired questions (off:1) never reach a mode; 3A osmolality was retired 2026-12-01 */
assert(!BANK['3A'].some(q => /osmolality/i.test(q.q)), '3A osmolality question is back in play');
const shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const state = { course: '' }; let cur = null; const R = {};
const G = new Function('BANK', 'state', 'shuf', 'R', 'curIn', src + `
 const C=()=>COURSES[state.course];
 const examDef=(c,e)=>{const cfg=COURSES[c];if(!cfg.exams)return {id:'final',topics:cfg.topics.map(t=>t[0]).filter(t=>!(cfg.noExam||[]).includes(t))};return cfg.exams.find(x=>x.id===e)||cfg.exams[0]};
 const curExam=()=>curIn();return {COURSES,TOPIC_W,DMIX,buildExam,stillWeak};`)(BANK, state, shuf, R, () => cur);
let checks = 0; const ok = (c, m) => { assert(c, m); checks++; };

/* 1. bank shape: 4 distinct choices, key in c[0], feedback slots line up */
for (const [c, b] of Object.entries(BANK)) b.forEach(q => {
  ok(Array.isArray(q.c) && q.c.length === 4, q.id + ' needs 4 choices');
  ok(new Set(q.c.map(x => String(x).replace(/<[^>]+>/g, '').trim())).size === 4 || q.cs, q.id + ' has duplicate choice text');
  ok(Array.isArray(q.x) && q.x.length === 4 && !q.x[0] && q.x.slice(1).every(s => s && s.length > 10), q.id + ' why-wrong slots');
  ok(q.h && q.w && [1, 2, 3].includes(q.d), q.id + ' hint/explanation/difficulty');
  if (q.cs) ok(q.cs.length === 4, q.id + ' cs length');
});

/* 2. Boss Battles */
for (const c of Object.keys(G.COURSES)) {
  const cfg = G.COURSES[c];
  for (const e of (cfg.exams ? cfg.exams.map(x => x.id) : ['final'])) for (const len of ['full', 'half']) {
    state.course = c; cur = e; let first = null; const dmix = []; let inOrder = 0, firstQ = new Set(), adjBad = 0;
    for (let r = 0; r < N; r++) {
      const ex = G.buildExam(len), n = len === 'full' ? cfg.n : Math.round(cfg.n / 2);
      ok(ex.qids.length === n, `${c}/${e}/${len}: ${ex.qids.length} questions, want ${n}`);
      ok(new Set(ex.qids).size === n, `${c}/${e}: repeated question`);
      ok(ex.qids.every(id => BYID[id]), `${c}: unknown id`);
      ok(ex.qids.every(id => !(cfg.noExam || []).includes(BYID[id].t) || BYID[id].course !== c), `${c}: practice-only topic on exam`);
      if (c === '1A') { const sc = {}; ex.qids.forEach(id => { const u = BYID[id].sub; if (u) sc[u] = (sc[u] || 0) + 1; }); ok(Object.values(sc).every(v => v <= 1), `1A/${len}: more than one question of a sub-topic (colligative or unit cell) ${JSON.stringify(sc)}`); }
      const exT = cfg.exams ? cfg.exams.find(x => x.id === e).topics : null;
      if (exT) ok(ex.qids.every(id => exT.includes(BYID[id].t)), `${c}/${e}: topic from the other exam`);
      ok(ex.qids.every(id => ex.ord[id].slice().sort().join() === '0,1,2,3'), `${c}: answer order is not a permutation`);
      const tc = {}; ex.qids.forEach(id => { const q = BYID[id], k = (q.course !== c ? q.course + ':' : '') + q.t; tc[k] = (tc[k] || 0) + 1; });
      const lo = {}; ex.qids.forEach(id => { if (BYID[id].lo) lo[BYID[id].t] = (lo[BYID[id].t] || 0) + 1; });
      const tcs = JSON.stringify(Object.keys(tc).sort().map(k => [k, tc[k]])); if (!first) first = tcs; else ok(tcs === first, `${c}/${e}: topic counts differ between exams`);
      /* order: random, not chapter by chapter; same-topic neighbors only when one topic is over half the exam */
      const tk = ex.qids.map(id => (BYID[id].course !== c ? BYID[id].course + ':' : '') + BYID[id].t), units = [...new Set(tk)];
      const rank = k => { const [cc, t] = k.includes(':') ? k.split(':') : [c, k]; return (cc === c ? 0 : 100) + G.COURSES[cc].topics.findIndex(x => x[0] === t); }, tix = tk.map(rank); if (tix.every((v, i) => !i || v >= tix[i - 1])) inOrder++;
      firstQ.add(tk[0]); const mx = Math.max(...Object.values(tc));
      if (mx * 2 <= tk.length + 1) adjBad += tk.filter((k, i) => i && k === tk[i - 1]).length;
      const d = [1, 2, 3].map(L => ex.qids.filter(id => BYID[id].d === L).length); dmix.push(d);
      /* scoring: picking the stored key (0) through the shuffled order scores right */
      const ans = {}; ex.qids.forEach(id => ans[id] = ex.ord[id][ex.ord[id].indexOf(0)]); ok(ex.qids.every(id => ans[id] === 0), 'key mapping');
    }
    ok(inOrder === 0, `${c}/${e}/${len}: ${inOrder} of ${N} exams came out in chapter order`);
    ok(adjBad === 0, `${c}/${e}/${len}: ${adjBad} same-topic neighbors that could have been avoided`);
    ok(firstQ.size >= Math.min(5, JSON.parse(first).length), `${c}/${e}/${len}: question 1 is always from the same few topics (${[...firstQ]})`);
    for (let L = 0; L < 3; L++) { const v = dmix.map(x => x[L]); ok(Math.max(...v) - Math.min(...v) <= 2, `${c}/${e}/${len}: difficulty-${L + 1} count ranges ${Math.min(...v)}-${Math.max(...v)} (should be balanced)`); }
    /* DMIX courses (3A and 1A, 2026-12-09): the average easy/medium/hard share is within 1.5 questions of the target */
    const dm = G.DMIX[c]; if (dm) { const n = dmix[0].reduce((a, b) => a + b, 0); for (let L = 0; L < 3; L++) { const avg = dmix.reduce((a, x) => a + x[L], 0) / dmix.length; ok(Math.abs(avg - n * dm[L + 1]) <= 1.5, `${c}/${e}/${len}: difficulty-${L + 1} averages ${avg.toFixed(1)}, target ${(n * dm[L + 1]).toFixed(1)}`); } }
  }
}
/* 3b. Weak Spots deck (draw with mix, 2026-12-09): random order, no repeat within a cycle, ids that leave and come back are asked */
{
  const dsrc = grab(/function newFirst\(L\)[^\n]*\n/) + grab(/function draw\(pool,key,mix\)[\s\S]*?return BYID\[id\]\}/);
  const mk = () => { const st = { deck: {}, lastId: null }, B = {}; const rnd = n => Math.floor(Math.random() * n);
    const f = new Function('state', 'R', 'BYID', 'rnd', 'shuf', dsrc + '\nreturn draw;')(st, {}, B, rnd, shuf); return { st, B, draw: f }; };
  const orders = new Set();
  for (let run = 0; run < 300; run++) {
    const { st, B, draw } = mk(); const pool = []; for (let i = 0; i < 10; i++) { const q = { id: 'q' + i }; B[q.id] = q; pool.push(q); }
    const seen = []; let cur = pool.slice();
    for (let i = 0; i < 10; i++) { const q = draw(cur, 'k', 1); seen.push(q.id); st.lastId = q.id;
      if (i === 1) { const gone = new Set(cur.filter(x => !seen.includes(x.id)).slice(0, 3).map(x => x.id)); cur = cur.filter(x => !gone.has(x.id)); cur._gone = gone; }
      if (i === 3) cur = pool.slice(); /* the 3 dropped ids come back */ }
    ok(new Set(seen).size === 10, 'weak deck: repeat inside a cycle or a returning id was skipped: ' + seen.join(' '));
    orders.add(seen.join(' '));
  }
  ok(orders.size > 250, 'weak deck order is not random enough (' + orders.size + ' distinct of 300)');
}
/* 3. Weak Spots: one right answer after a miss is not enough */
ok(G.stillWeak({ last: 0, r: 0, w: 1, fx: 0 }), 'missed is weak');
ok(G.stillWeak({ last: 1, r: 1, w: 1, fx: 1 }), 'one fix still weak');
ok(!G.stillWeak({ last: 1, r: 2, w: 1, fx: 2 }), 'two fixes clears it');
ok(!G.stillWeak({ last: 1, r: 1, w: 1 }), 'old records without fx stay cleared');
/* 4. nuclide symbols are stacked (mass number directly above atomic number) */
{ const r = require('child_process').spawnSync(process.execPath, [path.join(__dirname, 'audit-2026-11-18-acs', 'stack_nuclides.js'), '--check'], { encoding: 'utf8' });
  ok(r.status === 0, 'nuclide symbols not stacked: run node tools/audit-2026-11-18-acs/stack_nuclides.js and apply its fix file\n' + r.stdout); }
console.log(`test_exam: ${checks} checks passed (${N} exams per course/exam/length)`);
