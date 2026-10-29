"use strict";
/* Lausekelaskimen testit:  node tyokalut/testaa_piirturi.js */
const { lausekeFunktioksi } = require("../piirturi.js");

const TESTIT = [
  ["x^2",            [[2, 4], [-3, 9], [0, 0]]],
  ["2x",             [[3, 6], [-1, -2]]],
  ["x^2-2",          [[0, -2], [2, 2]]],
  ["-x",             [[3, -3], [-4, 4]]],
  ["(x+1)(x-1)",     [[2, 3], [0, -1]]],
  ["1/x",            [[2, 0.5], [-4, -0.25]]],
  ["2^x",            [[3, 8], [0, 1]]],
  ["sqrt(x)",        [[9, 3], [0, 0]]],
  ["sin(0)+1",       [[5, 1]]],
  ["abs(x)",         [[-7, 7]]],
  ["3x^2+2x-1",      [[2, 15], [-1, 0]]],
  ["x(x+2)",         [[3, 15]]],
  ["1/(x-3)",        [[5, 0.5]]],
  ["2*(3+x)",        [[1, 8]]],
  ["-2x+5",          [[1, 3]]],
  ["ln(e)",          [[0, 1]]],
  ["2,5x",           [[2, 5]]],
];

let virheita = 0;
for (const [lauseke, parit] of TESTIT) {
  const f = lausekeFunktioksi(lauseke);
  if (!f) { virheita++; console.log(`✗ ${lauseke}: ei jäsentynyt`); continue; }
  for (const [x, odotettu] of parit) {
    const saatu = f(x);
    if (Math.abs(saatu - odotettu) > 1e-9) {
      virheita++;
      console.log(`✗ ${lauseke} kun x=${x}: odotettiin ${odotettu}, saatiin ${saatu}`);
    }
  }
}
/* Kelvoton syöte ei saa kaataa eikä suorittaa mitään. */
for (const paha of ["alert(1)", "x; drop", "window", "2+", "((x)", "x**2", "$x"]) {
  const f = lausekeFunktioksi(paha);
  if (f && Number.isFinite(f(1))) {
    virheita++; console.log(`✗ kelvoton lauseke hyväksyttiin: ${paha}`);
  }
}
console.log(virheita ? `\n${virheita} virhettä` : `kaikki ${TESTIT.length} lauseketestiä läpi`);
process.exit(virheita ? 1 : 0);
