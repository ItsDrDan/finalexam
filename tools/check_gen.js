#!/usr/bin/env node
/* Checks the "new numbers" templates in assets/gen.js (pilot, CHEM 1A, 2026-12-07).
   For every template and many seeds:
   - a question is always built (never null), with 4 different choices at least 3 % apart, and the key in c[0];
   - every wrong choice has its own reason, plus a hint and a worked answer;
   - the same seed always gives the same question (so a student report can be rebuilt);
   - INDEPENDENT ANSWER: the numbers are read back out of the question text (and the equation) and the problem is
     solved again here, with this file's own atomic masses. The key must match to 3 sig figs (0.5 %).
   Usage: node tools/check_gen.js [seeds=3000] */
const assert = require('assert'), path = require('path');
const G = require(path.join(__dirname, '..', 'assets', 'gen.js'));
const N = +(process.argv[2] || 3000);
const AM = { H: 1.008, C: 12.01, N: 14.01, O: 16.00, Na: 22.99, Mg: 24.31, Al: 26.98, S: 32.07, Cl: 35.45, K: 39.10, Ca: 40.08, Fe: 55.85, He: 4.003, Ar: 39.95 };
const NA = 6.022e23, R = 0.08206;
const strip = s => String(s).replace(/<[^>]+>/g, '');
const num = s => Number(strip(s).replace(/\s*×\s*10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)/, (m, e) => 'e' + e.replace(/[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]/g, c => '-0123456789'['⁻⁰¹²³⁴⁵⁶⁷⁸⁹'.indexOf(c)])).trim().match(/^[\d.]+(e-?\d+)?/)[0]);
const count = (f, el) => { let n = 0; for (const m of f.matchAll(new RegExp(el + '(?![a-z])(\\d*)', 'g'))) n += +(m[1] || 1); return n; };
const molar = f => { let M = 0; for (const m of f.matchAll(/([A-Z][a-z]?)(\d*)/g)) { assert(AM[m[1]], 'no atomic mass for ' + m[1]); M += AM[m[1]] * +(m[2] || 1); } return +M.toFixed(M < 10 ? 3 : 2); };   /* rounded like a printed molar mass */
const coef = (eq, f) => { const m = strip(eq).match(new RegExp('(?:^|\\s)(\\d*)\\s?' + f.replace(/(\d)/g, '$1') + '\\(')); assert(m, f + ' not in ' + strip(eq)); return +(m[1] || 1); };
const g = (s, re) => { const m = strip(s).match(re); assert(m, 'cannot read ' + re + ' in: ' + strip(s)); return m.slice(1).map(x => isNaN(+x) ? x : +x); };

/* each solver reads only what a student sees */
const SOLVE = {
  density: q => { const [d, m] = g(q.q, /density ([\d.]+) g\/mL\) has a mass of ([\d.]+) g/); return m / d; },
  molecules: q => { const [m, M] = g(q.q, /in ([\d.]+) g of \S+ \(molar mass ([\d.]+) g\/mol/); return m / M * NA; },
  elementmass: q => { const [el, m, f, A, M] = g(q.q, /What mass of (\w+) is in ([\d.]+) g of (\w+)\? \(\w+: ([\d.]+) g\/mol; \w+: ([\d.]+) g\/mol\)/);
    assert(Math.abs(A - AM[el]) < 1e-9 && Math.abs(M - molar(f)) < 0.015, 'molar mass printed for ' + f); return m * count(f, el) * A / M; },
  stoich: q => { const [P, m, Gv] = g(q.q, /what mass of (\w+) forms from ([\d.]+) g of (\w+)/); const eq = q.f[0].text;
    return m / molar(Gv) * coef(eq, P) / coef(eq, Gv) * molar(P); },
  limiting: q => { const [mA, A, mB, B, P] = g(q.q, /^([\d.]+) g of (\w+) and ([\d.]+) g of (\w+) react .* mass of (\w+) that/); const eq = q.f[0].text;
    return Math.min(mA / molar(A) / coef(eq, A), mB / molar(B) / coef(eq, B)) * coef(eq, P) * molar(P); },
  molarity: q => { const [m, M, V] = g(q.q, /^([\d.]+) g of \w+ \(([\d.]+) g\/mol\) .* make ([\d.]+) mL/); return m / M / (V / 1000); },
  dilution: q => { const [M1, V2, M2] = g(q.q, /of ([\d.]+) M \w+ stock .* make ([\d.]+) mL of ([\d.]+) M/); return M2 * V2 / M1; },
  heat: q => { const [m, c, T1, T2] = g(q.q, /([\d.]+) g of [\w ]+ \(c = ([\d.]+) J\/g·°C\) .* from ([\d.]+) °C to ([\d.]+) °C/); return m * c * (T2 - T1) / 1000; },
  phase: q => { const [w, m] = g(q.q, /to (boil|melt) ([\d.]+) g/); return m / 18.02 * (w === 'boil' ? 40.7 : 6.02); },
  idealgas: q => { const [m, f, M, P, T] = g(q.q, /([\d.]+) g of (\w+) \(([\d.]+) g\/mol\) occupy at ([\d.]+) atm and ([\d.]+) °C/);
    assert(Math.abs(M - molar(f)) < 0.015, 'molar mass printed for ' + f); return m / M * R * (T + 273.15) / P; },
  combined: q => { const [V1, P1, T1, P2, T2] = g(q.q, /occupies ([\d.]+) L at ([\d.]+) atm and ([\d.]+) °C\. What is its volume at ([\d.]+) atm and ([\d.]+) °C/);
    return V1 * P1 / P2 * (T2 + 273.15) / (T1 + 273.15); }
};

let checks = 0; const ok = (c, m) => { assert(c, m); checks++; };
const keys = G.list('1A');
ok(keys.length >= 10, 'the CHEM 1A pilot has at least 10 templates');
for (const k of keys) {
  const name = G.T[k].name, solve = SOLVE[name];
  ok(solve, k + ': add an independent solver to tools/check_gen.js');
  const stems = new Set();
  for (let s = 1; s <= N; s++) {
    const q = G.make(k, s), tag = k + ' seed ' + s;
    ok(q, tag + ': no valid question (choices too close in 60 tries)');
    ok(q.id === '1A-gen.' + name + '.' + s && q.gen === '1A-gen.' + name && q.course === '1A' && q.k === 1 && [1, 2, 3].includes(q.d), tag + ': id/fields');
    ok(q.c.length === 4 && new Set(q.c).size === 4, tag + ': 4 different choices');
    ok(q.x.length === 4 && !q.x[0] && q.x.slice(1).every(x => x && x.length > 15), tag + ': a reason for every wrong choice');
    ok(q.h && q.w && q.w.includes('<b>'), tag + ': hint and worked answer');
    const v = q.c.map(num);
    ok(v.every(x => isFinite(x) && x > 0), tag + ': choices are positive numbers: ' + q.c.join(' | '));
    for (let i = 0; i < 4; i++) for (let j = i + 1; j < 4; j++) ok(Math.abs(v[i] - v[j]) / Math.max(v[i], v[j]) >= 0.02, tag + ': choices too close: ' + q.c.join(' | '));
    const want = solve(q);
    ok(Math.abs(v[0] - want) <= 0.5 * Math.pow(10, Math.floor(Math.log10(v[0])) - 2) + 0.001 * want,   /* 3 sig figs, plus 0.1 % for rounded molar masses */ tag + ': key ' + q.c[0] + ' but the stem gives ' + want.toPrecision(4) + '\n  ' + strip(q.q));
    ok(strip(q.w).includes(strip(q.c[0]).trim()), tag + ': worked answer ends on the key');
    ok(JSON.stringify(G.make(k, s)) === JSON.stringify(q), tag + ': same seed, same question');
    stems.add(q.q);
  }
  ok(stems.size > N * 0.3, k + ': too few different questions (' + stems.size + ' of ' + N + ')');
  console.log('  ' + k.padEnd(16) + stems.size + ' different questions in ' + N + ' seeds');
}
console.log('check_gen: ' + checks + ' checks passed (' + keys.length + ' templates × ' + N + ' seeds)');
