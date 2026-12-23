// Tanda 2: cartells amb trama i escenes 3D. Ús: node tanda2.mjs <treball> <renders> <sortida> [filtre]
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright'); import fs from 'fs'; import path from 'path';
const [W, R, O, F = ''] = process.argv.slice(2).map((v, i) => i < 3 ? path.resolve(v) : v);
const L = '#C6FF00', N = '#0B0B0B', G = '#E5E5E5';
const cara = (id, bg, tx, h, s, img, cinta, cs, cb = N, ct = L) => ({ id, w: 1080, h: 1350, bg, html: `<h1 style="color:${tx};${s}">${h}</h1><img class="cara" style="${img}" src="file://${R}/p_${id.match(/\d{4}$/)[0]}.png"><div class="cinta" style="background:${cb};color:${ct};${cs}"><span>${cinta}</span></div>` });
const obj = (id, esc, h, s, { alt = 1350, tx = N, sig = 'negre', extra = '', ls = '' } = {}) => ({ id, w: 1080, h: alt, bg: L, html: `<img class="ple" src="file://${R}/${esc}_1080x${alt}.png"><h1 style="color:${tx};${s}">${h}</h1>${extra}<img class="logo" style="${ls}" src="file://${W}/logo_${sig}.png">` });
const preu = `<div class="preu" style="top:1330px"><b>23,90 €</b><span>30 tiras. Envío gratis en España.</span></div>`;
const P = [
  cara('C1_que-miras_0272', L, N, '¿QUÉ', 'top:40px;left:80px;font-size:385px', 'width:1130px;left:-25px;bottom:-110px', 'MIRAS?', 'bottom:70px;font-size:250px'),
  cara('C2_no-molestar_0282', L, N, '', '', 'width:1040px;left:20px;top:-8px', 'NO MOLESTAR.', 'bottom:75px;font-size:157px'),
  cara('C3_no-es-una-tirita_0459', G, N, 'NO ES', 'top:35px;left:60px;font-size:318px', 'width:1100px;left:-20px;bottom:-30px', 'UNA TIRITA.', 'bottom:70px;font-size:200px', L, N),
  cara('C4_medalla-al-cuello_0242', L, N, 'MEDALLA', 'top:45px;left:60px;font-size:228px', 'width:1200px;left:40px;bottom:-60px', 'AL CUELLO.', 'bottom:70px;font-size:205px'),
  obj('O1_hoy-toca-nariz', 'barra', 'HOY TOCA<br>NARIZ.', 'top:80px;left:60px;font-size:228px'),
  obj('O2_solo-faltas-tu', 'kettlebell', 'YA SOLO<br>FALTAS TÚ.', 'top:70px;left:60px;font-size:192px'),
  obj('O3_la-pista-mas-corta', 'pista', 'LA PISTA<br>MÁS CORTA<br>DEL MUNDO.', 'top:55px;left:55px;font-size:118px'),
  obj('O4_30-tiras-30-entrenos', 'pluja', '', '', { ls: 'display:none', extra: `<div class="cinta" style="background:${N};color:${L};bottom:110px;font-size:98px"><span>30 TIRAS. 30 ENTRENOS.</span></div>` }),
  obj('O5_sin-podio', 'medalla', 'SIN PODIO<br>TAMBIÉN CUENTA.', 'bottom:125px;left:55px;font-size:124px'),
  obj('A4_hoy-toca-nariz_9x16', 'barra', 'HOY TOCA<br>NARIZ.', 'top:290px;left:60px;font-size:228px', { alt: 1920, extra: preu, ls: 'bottom:400px' }),
  obj('A5_solo-faltas-tu_9x16', 'kettlebell', 'YA SOLO<br>FALTAS TÚ.', 'top:290px;left:60px;font-size:192px', { alt: 1920, extra: preu, ls: 'bottom:400px' }),
];
// versió vertical dels cartells: mateix cartell pujat i base sòlida sota la cinta
for (const p of P.filter(p => p.id[0] == 'C')) P.push({ ...p, id: p.id.replace(/_(\d{4})$/, '_9x16_$1'), h: 1920, html: `<div class="puja">${p.html.replace('width:1040px;left:20px;top:-8px', 'width:1260px;left:-90px;top:-223px')}</div>` });
const css = `@font-face{font-family:T;font-weight:900;src:url(file://${W}/titillium-web-latin-900-normal.woff2)}@font-face{font-family:T;font-weight:600;src:url(file://${W}/titillium-web-latin-600-normal.woff2)}
*{margin:0;box-sizing:border-box}body{overflow:hidden;position:relative;font-family:T}h1{position:absolute;font-weight:900;line-height:.84;letter-spacing:-.035em;white-space:nowrap;transform:skewX(-8deg);transform-origin:0 100%}
.cara{position:absolute;filter:drop-shadow(7px 0 0 #fff) drop-shadow(-7px 0 0 #fff) drop-shadow(0 -7px 0 #fff)}.cinta{position:absolute;left:-60px;width:1200px;padding:.02em 0 .1em;text-align:center;font-weight:900;line-height:1;letter-spacing:-.035em;white-space:nowrap;transform:rotate(-4deg);box-shadow:0 14px 30px #0005}.cinta span{display:inline-block;transform:skewX(-8deg)}.puja{position:absolute;left:0;top:215px;width:1080px;height:1350px}.puja .cinta::after{content:'';position:absolute;left:0;right:0;top:98%;height:700px;background:inherit}.puja .cinta{box-shadow:none}.ple{position:absolute;inset:0;width:100%;height:100%}
.logo{position:absolute;right:50px;bottom:48px;width:170px}.preu{position:absolute;left:60px;color:${N}}.preu b{display:block;font-size:92px;font-weight:900;line-height:1;transform:skewX(-8deg)}.preu span{font-size:36px;font-weight:600}`;
const b = await chromium.launch(); fs.mkdirSync(O, { recursive: true });
for (const p of P.filter(p => p.id.includes(F))) {
  const pg = await b.newPage({ viewport: { width: p.w, height: p.h } }), f = `${W}/_t2.html`;
  fs.writeFileSync(f, `<meta charset=utf8><style>${css}body{width:${p.w}px;height:${p.h}px;background:${p.bg}}</style>${p.html}`);
  await pg.goto('file://' + f); await pg.evaluate(() => document.fonts.ready);
  await pg.screenshot({ path: `${O}/${p.id.replace(/_\d{4}$/, '')}.jpg`, type: 'jpeg', quality: 93 }); await pg.close();
}
await b.close();
