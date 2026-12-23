// Totes les peces estàtiques de NOZ. Ús: node peces.mjs <carpeta_treball> <carpeta_sortida> [filtre]
// La carpeta de treball conté img/ (fotos passades per prepara_fotos.py), logo.png i les fonts Titillium.
import {createRequire} from 'module'; import fs from 'fs';
const {chromium}=createRequire('/')('playwright');
const [W,OUT,FIL='']=process.argv.slice(2);
const TIRA='M6 50 C6 20 30 2 62 6 C100 11 130 22 200 22 C270 22 300 11 338 6 C370 2 394 20 394 50 C394 80 370 98 338 94 C300 89 270 78 200 78 C130 78 100 89 62 94 C30 98 6 80 6 50Z';
const css=`@font-face{font-family:T;font-weight:900;src:url(titillium-web-latin-900-normal.woff2)}
@font-face{font-family:T;font-weight:700;src:url(titillium-web-latin-700-normal.woff2)}
*{margin:0;box-sizing:border-box}body{background:#0B0B0B;color:#fff;font-family:Inter;overflow:hidden}
.c{position:relative;width:100vw;height:100vh;overflow:hidden;background:#0B0B0B}
.f{position:absolute;background-repeat:no-repeat}.g{position:absolute;inset:0}
h1{font:900 var(--s,150px)/.9 T;text-transform:uppercase;letter-spacing:-.025em;font-style:oblique 10deg;position:absolute;white-space:nowrap}
h1 b{color:#C6FF00;font-weight:900}.l{position:absolute;height:auto}
p{position:absolute;font-size:34px;line-height:1.35;font-weight:500}
.lg{position:absolute;background:center/contain no-repeat;aspect-ratio:1600/426}
.bt{position:absolute;background:#C6FF00;color:#0B0B0B;font:900 50px/1 T;font-style:oblique 10deg;text-transform:uppercase;padding:26px 44px 28px}
.pr{position:absolute;font:900 120px/1 T;font-style:oblique 10deg;color:#C6FF00;letter-spacing:-.03em}.eur{color:#fff;font-size:104px}
.clar{background:#E5E5E5;color:#0B0B0B}`;
const logo=(x,y,w,c='lima')=>`<div class=lg style="left:${x}px;top:${y}px;width:${w}px;background-image:url(logo_${c}.png)"></div>`;
// foto: amplada en px i posició
const foto=(n,w,x,y,H='100%',extra='')=>`<div class=f style="left:0;top:0;width:100%;height:${H};background-image:url(img/${n});background-size:${w}px auto;background-position:${x}px ${y}px;${extra}"></div>`;
const grad=(s)=>`<div class=g style="background:${s}"></div>`;
const baix=(a=45,b=82)=>grad(`linear-gradient(180deg,transparent ${a}%,rgba(11,11,11,.92) ${b}%,#0B0B0B)`);
const h=(t,x,y,s,c='#fff',ex='')=>`<h1 style="left:${x}px;${typeof y=='string'?`bottom:${y}`:`top:${y}px`};--s:${s}px;color:${c};${ex}">${t}</h1>`;
const p=(t,x,y,ex='')=>`<p style="left:${x}px;${typeof y=='string'?`bottom:${y}`:`top:${y}px`};${ex}">${t}</p>`;
const tira=(x,y,w,r,fill='#0B0B0B',lc='lima')=>`<div style="position:absolute;left:${x}px;top:${y}px;width:${w}px;transform:rotate(${r}deg)"><svg viewBox="0 0 400 100" style="display:block;width:100%"><path d="${TIRA}" fill="${fill}"/></svg><div class=lg style="left:32%;top:30%;width:36%;background-image:url(logo_${lc}.png)"></div></div>`;
const F=[1080,1350],V=[1080,1920];
const net=(n,t,d)=>`<div class=pr style="left:50px;top:40px;font-size:900px;letter-spacing:-.06em">${n}</div>`+h(t,64,'190px',170)+p(d,68,'110px','font-size:38px');
const packOferta=(y)=>`<div class="pr eur" style="left:70px;top:${y}px">23,90 €</div>`+p('30 tiras. Envío gratis en España.',74,y+130,'font-size:36px');
const pas=(n,t,d,im)=>im+baix(42,74)+`<div class=pr style="left:64px;top:52px;font-size:230px">${n}</div>`+h(t,64,'190px',170)+p(d,68,'72px','font-size:38px;width:900px');
const P={
// — FEED 4:5 —
'feed/01_no-me-he-roto-la-nariz':[F,foto('0458.jpg',1900,-430,-690)+baix(46,76)+h('No, no me he<br>roto <b>la nariz.</b>',60,'130px',146)+p('Es una tira nasal. Para entrenar.',66,'66px')],
'feed/02_ultima-serie':[F,foto('0243.jpg',1500,-210,-420)+baix(50,80)+h('Cara de<br><b>«última serie».</b>',60,'130px',130)+p('Nunca es la última.',66,'66px')],
'feed/03_silencio':[F,foto('0282.jpg',1160,-40,-90)+baix(56,86)+h('Silencio.<br><b>Voy a entrenar.</b>',60,'64px',124)],
'feed/04_una-esta-al-reves':[F,foto('0612.jpg',1700,-318,-240,'100%')+grad('linear-gradient(0deg,#0B0B0B 24%,transparent 24.05%)')+h('Una está <b>al revés.</b>',60,'140px',112)+p('30 tiras en cada bolsa. ¿Cuánto tardas en verla?',66,'76px')],
'feed/05_escrito-a-mano':[F,foto('0605.jpg',1140,-40,-150)+grad('linear-gradient(0deg,#0B0B0B 24%,transparent 24.05%)')+h('Escrito <b>a mano.</b>',60,'140px',122)+p('16 tiras, una sábana y cero prisa.',66,'76px')],
'feed/06_medalla':[F,foto('0242.jpg',1560,-150,-400)+baix(50,80)+h('Medalla al cuello.<br><b>NOZ en la nariz.</b>',60,'70px',104)],
'feed/07_no-es-una-tirita':[F,`<div class=g style="background:#C6FF00"></div>`+h('No es<br>una<br>tirita.',56,60,326,'#0B0B0B')+tira(90,1030,900,-7)],
'feed/08_ya-estan-aqui':[F,foto('0541.jpg',1240,-70,-330)+baix(48,78)+h('Ya están <b>aquí.</b>',60,'140px',138)+p('Primeras bolsas de NOZ. Disponibles en nozbalance.com',66,'76px')],
'feed/09_el-kit':[F,foto('0559.jpg',1190,-55,-870)+grad('linear-gradient(0deg,#0B0B0B 26%,transparent 26.05%)')+h('Zapas. Reloj. <b>NOZ.</b>',60,'150px',108)+p('Lo que dejo preparado la noche antes.',66,'86px')],
// — CARRUSEL —
'carrusel_como-se-pone/1':[F,`<div class=g style="background:#C6FF00"></div>`+h('Cómo<br>ponerse<br>una NOZ',56,80,240,'#0B0B0B')+tira(90,880,900,-7)+p('En tres pasos →',66,'70px','color:#0B0B0B;font-size:44px;font-weight:700')],
'carrusel_como-se-pone/2':[F,net(1,'Limpia','Nariz limpia y seca. Sin crema ni sudor.')],
'carrusel_como-se-pone/3':[F,pas(2,'Despega','Saca una tira y retira el papel protector.',foto('0596f.jpg',1500,-190,-650))],
'carrusel_como-se-pone/4':[F,pas(3,'Pega','Céntrala en el puente y presiona los extremos hacia abajo.',foto('0282.jpg',1500,-210,-430))],
'carrusel_como-se-pone/5':[F,foto('0277.jpg',1240,-80,-150)+baix(50,80)+h('Y <b>a entrenar.</b>',60,'140px',146)+p('Guárdalo para tu próxima sesión.',66,'76px')],
// — ANUNCIS —
...Object.fromEntries([['9x16',V],['4x5',F]].flatMap(([k,z])=>{const v=k=='9x16',y=v?1190:760;return[
[`ads/A1_tira-pega-entrena_${k}`,[z,`<div class=g style="background:#000"></div>`+(v?foto('pack.png',1080,0,-20):foto('pack.png',900,250,-230))+(v?grad('linear-gradient(180deg,transparent 44%,#000 59%)'):grad('linear-gradient(180deg,transparent 40%,#000 62%)'))+(v?h('Tira.<br>Pega.<br><b>Entrena.</b>',70,985,165)+packOferta(1470):h('Tira.<br>Pega.<br><b>Entrena.</b>',64,560,170)+packOferta(1060))]],
[`ads/A2_no-me-he-roto-la-nariz_${k}`,[z,(v?foto('0458.jpg',2100,-520,-460):foto('0458.jpg',1700,-350,-620))+baix(v?42:36,v?66:66)+h('No, no me he<br>roto <b>la nariz.</b>',64,v?1130:780,140)+packOferta(v?1450:1080)]],
[`ads/A3_tres-narices_${k}`,[z,['0243.jpg','0282.jpg','0458.jpg'].map((n,i)=>{const hh=v?1040:660;const [w,x,yy]=[[1250,-448,-560],[800,-195,-250],[1150,-435,-430]][i];return `<div class=f style="left:${i*360}px;top:0;width:${i<2?354:360}px;height:${hh}px;background-image:url(img/${n});background-size:${v?w*1.25:w}px auto;background-position:${v?x*1.25-45:x}px ${v?yy*1.25+120:yy+60}px"></div>`}).join('')+h('Tres narices.<br><b>Una tira.</b>',64,v?1110:745,142)+packOferta(v?1450:1070)]]
]})),
// — STORIES (espai lliure per a l'adhesiu) —
'stories/S1_enquesta':[V,foto('0277.jpg',1700,-310,-260)+baix(48,74)+h('¿Entrenarías<br><b>con esto?</b>',64,1150,148)],
'stories/S2_troba-la':[V,foto('0612.jpg',1900,-420,-190)+grad('linear-gradient(0deg,#0B0B0B 31%,transparent 31.05%)')+h('Una está<br><b>al revés.</b>',70,1370,150)],
'stories/S3_link':[V,`<div class=g style="background:#C6FF00"></div>`+h('30 tiras.<br>30 días.<br>Cero<br>excusas.',64,260,235,'#0B0B0B')+tira(90,1540,900,-7)],
// — WEB —
'web/hero_desktop':[[2400,1000],`<div class=f style="right:0;top:0;width:1300px;height:100%;background:url(img/0282.jpg) -60px -560px/1420px auto no-repeat"></div>`+grad('linear-gradient(90deg,#0B0B0B 46%,transparent 66%)')+h('Tira. Pega.<br><b>Entrena.</b>',120,250,230)+p('Tiras nasales para tu entrenamiento.<br>30 por bolsa.',130,690,'font-size:44px')],
'web/hero_mobil':[[1080,1500],foto('0282.jpg',1160,-40,-60)+baix(52,82)+h('Tira. Pega.<br><b>Entrena.</b>',60,'150px',190)+p('Tiras nasales para tu entrenamiento.',66,'70px','font-size:38px')],
};
const b=await chromium.launch(); const ks=Object.keys(P).filter(k=>k.includes(FIL));
await Promise.all([0,1,2].map(async i=>{const pg=await b.newPage();for(let j=i;j<ks.length;j+=3){const k=ks[j],[z,html]=P[k];
 await pg.setViewportSize({width:z[0],height:z[1]});const f=`${W}/_${i}.html`;fs.writeFileSync(f,`<meta charset=utf8><style>${css}</style><div class=c>${html}</div>`);
 await pg.goto('file://'+f);await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(80);
 const o=`${OUT}/${k}.jpg`;fs.mkdirSync(o.slice(0,o.lastIndexOf('/')),{recursive:true});await pg.screenshot({path:o,type:'jpeg',quality:93});}}));
await b.close();console.log(ks.length,'peces');
