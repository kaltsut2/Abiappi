"use strict";
/* Kaavamuuntimen testit:  node tyokalut/testaa_kaavat.js
   Tarkistaa rakenteen, ei koko merkkijonoa – muuten testit hajoaisivat
   jokaisesta kosmeettisesta muutoksesta. */
const { kaavaMathML } = require("../kaavat.js");

const TESTIT = [
  ["x^2",                     ["<msup><mi>x</mi><mn>2</mn></msup>"]],
  ["a_1",                     ["<msub><mi>a</mi><mn>1</mn></msub>"]],
  ["x_1^2",                   ["<msubsup><mi>x</mi><mn>1</mn><mn>2</mn></msubsup>"]],
  ["x^{n+1}",                 ["<msup><mi>x</mi><mrow><mi>n</mi><mo>+</mo><mn>1</mn></mrow></msup>"]],
  ["\\frac{a}{b}",            ["<mfrac><mi>a</mi><mi>b</mi></mfrac>"]],
  ["\\frac{1}{2}x",           ["<mfrac><mn>1</mn><mn>2</mn></mfrac>", "<mi>x</mi>"]],
  ["\\sqrt{x}",               ["<msqrt><mi>x</mi></msqrt>"]],
  ["\\sqrt[3]{8}",            ["<mroot><mn>8</mn><mn>3</mn></mroot>"]],
  ["a \\cdot b",              ["<mo>⋅</mo>"]],
  ["3 - x",                   ["<mo>−</mo>"]],
  ["2,5",                     ["<mn>2,5</mn>"]],
  ["2.5",                     ["<mn>2,5</mn>"]],
  ["\\pi r^2",                ["<mi>π</mi>", "<msup><mi>r</mi><mn>2</mn></msup>"]],
  ["\\alpha + \\beta",        ["<mi>α</mi>", "<mi>β</mi>"]],
  ["x \\neq 0",               ["<mo>≠</mo>"]],
  ["x \\geq 2",               ["<mo>≥</mo>"]],
  ["x \\in \\mathbb{R}",      ["<mo>∈</mo>", "<mi>ℝ</mi>"]],
  ["\\sin x",                 ["<mi>sin</mi>"]],
  ["\\log_{10} x",            ["<msub><mi>log</mi><mn>10</mn></msub>"]],
  ["\\lim_{x \\to 0}",        ["<munder>", "lim", "<mo>→</mo>"]],
  ["\\sum_{i=1}^{n} i",       ["<munderover>", "∑"]],
  ["\\int_0^1 x \\, dx",      ["<msubsup>", "∫", "<mspace"]],
  ["\\left( \\frac{a}{b} \\right)", ["fence=\"true\"", "<mfrac>"]],
  ["\\overline{AB}",          ["<mover accent=\"true\">", "<mo>‾</mo>"]],
  ["\\vec{v}",                ["<mo>→</mo>", "<mover"]],
  ["\\text{kun } x > 0",      ["<mtext>kun </mtext>", "<mo>&gt;</mo>"]],
  ["f(x) = ax^2 + bx + c",    ["<mi>f</mi>", "<mo stretchy=\"false\">(</mo>", "<msup>"]],
  ["\\begin{cases} x \\\\ y \\end{cases}", ["<mtable", "<mtr>", "<mo>{</mo>"]],
  ["D = b^2 - 4ac",           ["<msup><mi>b</mi><mn>2</mn></msup>"]],
  ["\\frac{-b \\pm \\sqrt{b^2-4ac}}{2a}", ["<mfrac>", "<mo>±</mo>", "<msqrt>"]],
  ["a^m \\cdot a^n = a^{m+n}", ["<msup><mi>a</mi><mi>m</mi></msup>", "<mo>⋅</mo>"]],
  ["\\infty",                 ["<mo>∞</mo>"]],
  ["a < b",                   ["<mo>&lt;</mo>"]],
  ["|a| = \\begin{cases} a, & a \\geq 0 \\\\ -a, & a < 0 \\end{cases}", ["<mtable", "<mtd>", "<mo>{</mo>"]],
  ["a^m a^n = a^{m+n}",       ["<msup><mi>a</mi><mi>m</mi></msup>", "<msup><mi>a</mi><mi>n</mi></msup>"]],
  ["\\sqrt[n]{ab}",           ["<mroot>", "<mi>n</mi>"]],
  ["a^{\\frac{m}{n}}",        ["<msup>", "<mfrac>"]],
  ["\\mathbb{Z}_+",           ["<msub><mi>ℤ</mi><mo>+</mo></msub>"]],
  ["\\left(\\frac{a}{b}\\right)^n", ["<msup>", "<mfrac>"]],
  /* Venyvä sulkupari on yksi ryhmä, jotta molemmat sulut venyvät samaan
     mittaan ja sijoitusmerkinnän indeksit osuvat koko ryhmään. */
  ["\\left[ \\frac{x^2}{2} \\right]_0^1",
   ["<msubsup><mrow><mo fence=\"true\" form=\"prefix\">[</mo>",
    "form=\"postfix\">]</mo></mrow><mn>0</mn><mn>1</mn></msubsup>"]],
  ["\\left. \\frac{x^2}{2} \\right|_0^1", ["<msubsup><mrow><mfrac>"]],
  ["\\left( \\left[ x \\right] \\right)", ["<mrow><mo fence=\"true\" form=\"prefix\">(</mo><mrow>"]],
  ["\\left( a+b \\right",  ["<mo fence=\"true\" form=\"prefix\">(</mo>"]],
  /* Sijoitusviivan alaraja kuuluu etuindeksiin, yläraja jälki-indeksiin. */
  ["\\sijoitus{0}{1} \\frac{x^2}{2}",
   ["<mmultiscripts><mo class=\"sijoitusviiva\"",
    "<none/><mn>1</mn><mprescripts/><mn>0</mn><none/></mmultiscripts>"]],
  ["\\sijoitus{1}{b} \\left( -\\frac{1}{x} \\right)", ["<mprescripts/><mn>1</mn>"]],
  ["x = \\frac{-b \\pm \\sqrt{b^2-4ac}}{2a}", ["<mfrac>", "<mo>±</mo>", "<msqrt>"]],
  ["a^n = \\underbrace{a \\cdot a \\cdot \\ldots \\cdot a}_{n \\text{ kpl}}", ["<munder>", "⏟", "<mtext> kpl</mtext>"]],
  ["a \\equiv b \\pmod{n}",   ["<mo>≡</mo>", "<mi>mod</mi>", "<mi>n</mi>"]],
  ["3 \\not\\equiv 8",        ["<mo>≢</mo>"]],
  ["a \\mid b",               ["<mo>∣</mo>"]],
  ["\\overline{u} \\nparallel \\overline{v}", ["<mo>∦</mo>"]],
  ["\\operatorname{syt}(a,b)", ["<mi mathvariant=\"normal\">syt</mi>"]],
  ["\\neg(a \\land b) \\Leftrightarrow (\\neg a) \\lor (\\neg b)", ["<mo>¬</mo>", "<mo>∧</mo>", "<mo>∨</mo>", "<mo>⇔</mo>"]],
  ["\\forall x \\exists y",   ["<mo>∀</mo>", "<mo>∃</mo>"]],
  ["x_{n+1} = x_n - \\frac{f(x_n)}{f'(x_n)}", ["<msub>", "<mfrac>", "<mo>′</mo>"]],
  ["\\mathrm{D} x^n = nx^{n-1}", ["<mi mathvariant=\"normal\">D</mi>", "<msup>"]],
  ["\\begin{vmatrix} a & b \\\\ c & d \\end{vmatrix} = ad - bc", ["<mo>|</mo>", "<mtable", "<mtd>"]],
  ["\\begin{pmatrix} a \\\\ b \\end{pmatrix}", ["<mo>(</mo>", "<mo>)</mo>"]],
  ["a \\text{ ja } b", ["<mtext>\u00A0ja\u00A0</mtext>"]],
  /* Itseisarvoviivan ympäriltä ei saa jäädä väljää eikä funktionimen
     jäljestä puuttua ohutta väliä – kumpikin näkyy heti kaavan ladonnassa. */
  ["\\ln |x|",               ["lspace=\"0em\" rspace=\"0em\">|</mo>"]],
  ["|2x - 1| = 5",           ["lspace=\"0em\" rspace=\"0em\">|</mo>"]],
  ["\\abs{x}",               ["lspace=\"0em\" rspace=\"0em\">|</mo>"]],
  ["\\sin x",                ["<mrow class=\"funktio\"><mi>sin</mi><mspace width=\"0.17em\"/></mrow><mi>x</mi>"]],
  ["\\cos^2 x",              ["<mrow class=\"funktio\"><msup><mi>cos</mi><mn>2</mn></msup><mspace width=\"0.17em\"/></mrow>"]],
  ["\\frac{\\sin x}{x}",      ["<mfrac><mrow><mrow class=\"funktio\">", "</mrow><mi>x</mi></mfrac>"]],
  ["x \\ln a",               ["<mi>x</mi><mspace width=\"0.17em\"/><mrow class=\"funktio\">"]],
  /* Etumerkki ei ole vähennyslasku: n \neq -1, ei "n ≠ − 1". */
  ["n \\neq -1",             ["<mo>≠</mo><mo form=\"prefix\">−</mo><mn>1</mn>"]],
  ["-\\cos x + C",           ["<mo form=\"prefix\">−</mo><mrow class=\"funktio\">"]],
  ["a - b",                  ["<mi>a</mi><mo>−</mo><mi>b</mi>"]],
  ["\\ln |x| + C",            ["|</mo><mo>+</mo><mi>C</mi>"]],
  ["(a + b) - c",            [")</mo><mo>−</mo><mi>c</mi>"]],
  /* <mover> alkaa kirjaimilla "<mo", joten vektorin jälkeinen miinus on
     vähennyslasku eikä etumerkki. */
  ["\\overline{a} - \\overline{b}", ["</mover><mo>−</mo><mover"]],
  ["\\overline{i} \\ln x",  ["</mover><mspace width=\"0.17em\"/><mrow class=\"funktio\">"]],
  ["x = 0{,}5",              ["<mn>0</mn><mo lspace=\"0em\" rspace=\"0em\">,</mo><mn>5</mn>"]],
  ["= \\ln x",               ["<mo>=</mo><mrow class=\"funktio\">"]],
  ["\\tuntematon",            ["kaavavirhe"]],
  ["",                        ["<math"]],

  /* Yo-aineiston tuonti toi mukanaan 26 komentoa, joita muunnin ei tuntenut.
     Nämä testit pitävät ne tuettuina. */
  ["\\big( x \\big)",        ["<mo stretchy=\"false\">(</mo>", "<mi>x</mi>"]],
  ["\\Bigl[ x \\Bigr]",      ["<mo stretchy=\"false\">[</mo>"]],
  ["\\displaystyle x",     ["<mi>x</mi>"]],
  ["\\mathbf{Z}",           ["<mi mathvariant=\"bold\">Z</mi>"]],
  ["\\mathrm{d}x",          ["<mi mathvariant=\"normal\">d</mi>"]],
  ["\\mathrm{\\frac{1}{2}}", ["<mfrac><mn>1</mn><mn>2</mn></mfrac>"]],
  ["\\texttt{fMin}",        ["kaavakoodi"]],
  ["\\verb$3*n+1$",         ["kaavakoodi"]],
  ["\\square",              ["<mo>□</mo>"]],
  ["\\measuredangle ABC",   ["<mo>∡</mo>"]],
  ["\\lfloor x \\rfloor",   ["<mo>⌊</mo>", "<mo>⌋</mo>"]],
  ["\\min\\limits_{x} f",   ["<mi>min</mi>"]],
  ["{8\\choose 4}",         ["<mfrac linethickness=\"0\"><mn>8</mn><mn>4</mn></mfrac>"]],
  ["{a\\over b}",           ["<mfrac><mi>a</mi><mi>b</mi></mfrac>"]],
  ["x\\",                   ["<mi>x</mi>"]],
];

let virheita = 0;
for (const [latex, odotetut] of TESTIT) {
  const tulos = kaavaMathML(latex);
  const puuttuu = odotetut.filter((o) => !tulos.includes(o));
  if (puuttuu.length) {
    virheita++;
    console.log(`✗ ${latex}`);
    for (const p of puuttuu) console.log(`    puuttuu: ${p}`);
    console.log(`    tulos:   ${tulos}`);
  }
}

/* Kaikki tulokset ovat tasapainoista XMLää – rikkinäinen MathML ei näkyisi. */
for (const [latex] of TESTIT) {
  const tulos = kaavaMathML(latex);
  const auki = (tulos.match(/<(?!\/)[a-z]+(?![^>]*\/>)/g) || []).length;
  const kiinni = (tulos.match(/<\/[a-z]+>/g) || []).length;
  if (auki !== kiinni) {
    virheita++;
    console.log(`✗ epätasapaino (${auki} auki, ${kiinni} kiinni): ${latex}\n    ${tulos}`);
  }
}

console.log(virheita
  ? `\n${virheita} virhettä / ${TESTIT.length} testiä`
  : `kaikki ${TESTIT.length} kaavatestiä läpi`);
process.exit(virheita ? 1 : 0);
