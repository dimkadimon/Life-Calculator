// Run the page's simulation core (the <script id="core"> block) outside a browser.
const fs = require("fs");
const html = fs.readFileSync(process.argv[2], "utf8");
const m = html.match(/<script id="core">([\s\S]*?)<\/script>/);
new Function(m[1]).call(globalThis);
const { AdderSim, BlockSim } = globalThis;

function settle(sim, limit) {
  let quiet = 0;
  while (sim.gen < limit) {
    sim.step();
    if (sim.settled()) { if (++quiet >= 40) return true; } else quiet = 0;
  }
  return false;
}

let fails = 0, worst = 0;
for (const bits of [1, 2, 3, 4, 5, 6]) {
  const sim = new AdderSim(bits);
  for (let a = 0; a < 2 ** bits; a++) for (let b = 0; b < 2 ** bits; b++) {
    sim.reset(a, b);
    const ok = settle(sim, 400 + 250 * bits) && sim.total() === a + b;
    if (!ok) { fails++; if (fails < 6) console.log("FAIL", bits, a, b, sim.total(), sim.carries); }
    worst = Math.max(worst, sim.gen);
  }
  console.log(`${bits} bits: all ${4 ** bits} sums checked, failures so far ${fails}`);
}
// 8 bits: random sums, then keep adding to the same register
const sim = new AdderSim(8);
let seed = 12345; const rnd = (n) => (seed = (seed * 1103515245 + 12345) >>> 0) % n;
for (let t = 0; t < 300; t++) {
  const a = rnd(256), b = rnd(256);
  sim.reset(a, b);
  let expect = a + b;
  let ok = settle(sim, 3000) && sim.total() === expect;
  for (let j = 0; ok && j < 3; j++) {
    const c = j === 2 ? 1 : rnd(256);
    const g0 = sim.gen;
    sim.inject(c); expect += c;
    ok = settle(sim, g0 + 3000) && sim.total() === expect;
  }
  if (!ok) { fails++; if (fails < 6) console.log("FAIL8", a, b, sim.total(), expect); }
}
console.log("8 bits: 300 random sums each followed by 3 further additions, failures so far", fails);
// unary block: n salvos must leave the block alone, n cells along its track
for (const groups of [[1], [2, 1], [2, 3], [4], [1, 1, 1]]) {
  const u = new BlockSim(groups);
  const want = groups.reduce((x, y) => x + y, 0);
  let seen = new Set();
  while (u.gen < 1500 && !u.settled()) { u.step(); const c = u.count(); if (c >= 0) seen.add(c); }
  const ok = u.settled() && u.count() === want && u.marks()[0].text === String(want);
  if (!ok) fails++;
  console.log(`unary ${groups.join(" + ")}: block moved ${u.count()} (want ${want}) after ${u.gen} gens, grid ${u.w}x${u.h}: ${ok ? "OK" : "FAIL"}`);
}
// labels: every settled stage is marked with its own bit
{
  const m = new AdderSim(4); m.reset(10, 0);
  const txt = m.marks().map((x) => x.text).join("");
  if (txt !== "0101" || !m.settled()) { fails++; console.log("FAIL marks", txt); }
  else console.log("marks for 10 on 4 bits (low bit first):", txt);
}
// RLE round trip
sim.reset(157, 99);
const rle = sim.rle();
console.log(rle.split("\n")[0], "| population", sim.population());
fs.writeFileSync(process.argv[3] || "/dev/null", rle);
process.exit(fails ? 1 : 0);
