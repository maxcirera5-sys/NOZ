"""Reels NOZ 1080x1920. Ús: python videos.py <treball> <clips> <sortida>
<clips> conté els .mov originals del Drive reanomenats pel número (0594.mov...)."""
import sys,os,subprocess as sp,numpy as np,wave,json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
W,C,O=[os.path.abspath(a) for a in sys.argv[1:4]]; T=W+'/tmp'; os.makedirs(T,exist_ok=True); os.makedirs(O,exist_ok=True)
FPS=30
HDR="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
LOOK="format=yuv444p,chromahold=color=0xA8D820:similarity=0.15:blend=0.04,eq=contrast=1.18:brightness=-0.03,"
def run(c): 
    r=sp.run(c,capture_output=True,text=True)
    if r.returncode: raise SystemExit(' '.join(c)+r.stderr[-1500:])
def crop(n,cx,cy,h):
    im=Image.open(f'{W}/img/{n}.jpg'); w0,h0=im.size; H=h*h0; w=H*9/16
    x=min(max(cx*w0-w/2,0),w0-w); y=min(max(cy*h0-H/2,0),h0-H)
    im.crop((int(x),int(y),int(x+w),int(y+H))).resize((2160,3840),Image.LANCZOS).save(f'{T}/{n}.png')
CR={'0458':(.52,.5,.7),'0243':(.49,.52,.78),'0282':(.45,.5,.95),'0280':(.7,.55,.8),'0242':(.47,.4,.78),'0277':(.47,.5,.92),'0459':(.52,.42,.72),'0612':(.52,.5,1.0)}
# segments: ('foto',nom,segons,zoom0,zoom1) | ('clip',nom,inici,velocitat,segons,hdr,filtre extra) | ('html',nom,segons); últim camp: text
E=[('html','final',2.5,'')]
V={
'R1_tira-pega-entrena':[('clip','0594',2.3,1.9,1.5,1,'crop=iw*0.6:ih*0.6:iw*0.17:ih*0.03,',''),('clip','0596',0,1,1.5,1,'','Tira.'),('foto','0282',1.5,1,1.25,'Pega.'),
  ('foto','0243',.5,1.1,1.13,'<b>Entrena.</b>'),('foto','0458',.5,1.1,1.13,'<b>Entrena.</b>'),('foto','0280',.5,1.1,1.13,'<b>Entrena.</b>'),('foto','0242',.5,1.1,1.13,'<b>Entrena.</b>'),
  ('clip','0544',5.6,1.6,1.5,0,'','')]+E,
'R2_que-te-ha-pasado':[('foto','0458',1.5,1,1.08,'¿Te has roto<br>la nariz?'),('foto','0459',1,1.12,1.16,'<b>No.</b>'),('foto','0243',1.5,1,1.08,'¿Es una<br>tirita?'),('foto','0242',1,1.3,1.35,'<b>Tampoco.</b>'),
  ('foto','0277',1.5,1,1.08,'¿Entonces?'),('foto','0282',1.5,1.2,1.5,'<b>Es NOZ.</b>')]+E,
'R3_una-esta-al-reves':[('foto','0612',1.5,1,1,'Una está<br>al revés.')]+[('foto','0612',1,1,1,f'<b>{i}</b>') for i in (5,4,3,2,1)]+[('zon','0612',2,'<b>Ahí.</b>')]+E,
'R4_la-noche-antes':[('clip','0557',1.2,2,4.5,0,'','^La noche antes.'),('foto','0459',1.5,1,1.1,'<b>La mañana<br>siguiente.</b>')]+E}
def html(texts):
    js=f"""const {{createRequire}}=require('module');const {{chromium}}=createRequire('/')('playwright');const fs=require('fs');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
const T={json.dumps(texts)};const css=`@font-face{{font-family:T;font-weight:900;src:url(titillium-web-latin-900-normal.woff2)}}*{{margin:0}}body{{width:1080px;height:1920px;overflow:hidden;background:transparent}}h1{{position:absolute;left:70px;bottom:400px;font:900 170px/.92 T;text-transform:uppercase;letter-spacing:-.025em;font-style:oblique 10deg;color:#fff;white-space:nowrap}}h1 b{{color:#C6FF00}}.n h1{{font-size:560px;bottom:400px}}.d h1{{bottom:auto;top:270px;color:#0B0B0B}}.g{{position:absolute;inset:0;background:linear-gradient(180deg,transparent 45%,rgba(11,11,11,.85) 72%,#0B0B0B)}}.d .g{{display:none}}`;
for(const [i,t] of T.entries()){{fs.writeFileSync('{W}/_t.html',`<meta charset=utf8><style>${{css}}</style><body class="${{/^<b>\\d/.test(t)?'n':t[0]=='^'?'d':''}}">${{t?'<div class=g></div><h1>'+t.replace('^','')+'</h1>':''}}`);await p.goto('file://{W}/_t.html');await p.evaluate(()=>document.fonts.ready);
const w=await p.evaluate(()=>document.querySelector('h1')?.scrollWidth||0);if(w>950)await p.evaluate(w=>document.querySelector('h1').style.fontSize=170*950/w+'px',w);await p.screenshot({{path:`{T}/t${{i}}.png`,omitBackground:true}})}}
fs.writeFileSync('{W}/_t.html',`<meta charset=utf8><style>${{css}}body{{background:#000}}.k{{position:absolute;left:0;top:0;width:1080px;height:1100px;background:url(img/pack.png) 0 -60px/1080px auto}}h1{{bottom:auto;top:1090px;font-size:150px}}p{{position:absolute;left:74px;font:500 40px Inter;color:#fff}}</style><div class=k></div><div class=g style="background:linear-gradient(180deg,transparent 42%,#000 56%)"></div><h1>30 tiras.<br><b>23,90 €</b></h1><p style="top:1400px">Envío gratis en España</p><p style="top:1460px;font-weight:700;color:#C6FF00">nozbalance.com</p>`);await p.goto('file://{W}/_t.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({{path:'{T}/final.png'}});await b.close()}})()"""
    open(T+'/r.cjs','w').write(js); run(['node',T+'/r.cjs'])
def seg(a):
    s,ti,out=a; k=s[0]; ov=f'{T}/t{ti}.png'; enc=['-r',str(FPS),'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-threads','2',out]
    if k in('foto','zon','html'):
        d=s[2]; n=round(d*FPS); src=f'{T}/{s[1]}.png'
        if k=='foto': z,x,y=f"{s[3]}+({s[4]}-{s[3]})*on/{n}","iw/2-(iw/zoom/2)","ih/2-(ih/zoom/2)"
        elif k=='zon': z,x,y=f"1+1.6*min(on/12,1)","min(max(iw*ZX-iw/zoom/2,0),iw-iw/zoom)".replace('ZX',str(ZON[0])),"min(max(ih*ZY-ih/zoom/2,0),ih-ih/zoom)".replace('ZY',str(ZON[1]))
        else: z,x,y=f"1+.03*on/{n}","iw/2-(iw/zoom/2)","0"
        vf=f"[0:v]zoompan=z='{z}':x='{x}':y='{y}':d={n}:s=1080x1920:fps={FPS}[v];[v][1:v]overlay=format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]"
        run(['ffmpeg','-v','error','-y','-i',src,'-i',ov,'-filter_complex',vf,'-map','[o]','-frames:v',str(n)]+enc)
    else:
        _,n,ss,sp_,d,hdr,ex,_t=s
        vf=f"[0:v]{HDR if hdr else ''}{ex}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{LOOK}setpts=PTS/{sp_},fps={FPS},format=yuv420p,tpad=stop_mode=clone:stop_duration=3[v];[v][1:v]overlay=format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]"
        run(['ffmpeg','-v','error','-y','-ss',str(ss),'-i',f'{C}/{n}.mov','-i',ov,'-filter_complex',vf,'-map','[o]','-an','-frames:v',str(round(d*FPS))]+enc)
def so(cuts,total,f):
    """Base rítmica pròpia (sintetitzada, sense drets de tercers): bombo a 120 bpm, hats i cop a cada tall."""
    sr=48000; N=int(total*sr); a=np.zeros(N+sr*2); r=np.random.default_rng(7)
    def add(t,x): i=int(t*sr); a[i:i+len(x)]+=x[:max(0,len(a)-i)]
    t=np.arange(int(.35*sr))/sr; kick=np.sin(2*np.pi*(48*t+ 90/28*(1-np.exp(-28*t))))*np.exp(-9*t)*.8
    th=np.arange(int(.05*sr))/sr; hat=np.diff(r.normal(size=len(th)+1))*np.exp(-90*th)*.07
    tc=np.arange(int(.25*sr))/sr; clap=np.diff(r.normal(size=len(tc)+1))*np.exp(-22*tc)*.13
    for i in range(int(total*2)): add(i*.5,kick); add(i*.5+.25,hat); add(i*.5+.375,hat*.5); i%2 and add(i*.5,clap)
    tb=np.arange(int(.22*sr))/sr
    for i in range(int(total*4)):
        if i%4: add(i*.25,np.sin(2*np.pi*[55,55,65.4,49][(i//8)%4]*tb)*np.exp(-6*tb)*.3)
    for c in cuts[1:]: add(max(c-.18,0),r.normal(size=int(.18*sr))*np.linspace(0,1,int(.18*sr))**3*.10)
    a=np.tanh(a[:N]*1.2)*.8; a[-int(.4*sr):]*=np.linspace(1,0,int(.4*sr))
    w=wave.open(f,'wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((a*32767).astype('<i2').tobytes()); w.close()
dur=lambda s:s[4] if s[0]=='clip' else s[2]
for n,c in CR.items(): crop(n,*c)
# posició de la tira girada dins del retall de 0612 (fila 2, columna 3)
_i=Image.open(f'{W}/img/0612.jpg'); _w=_i.size[1]*9/16/_i.size[0]; ZON=((.715-(.52-_w/2))/_w,.24)
texts=[''];jobs=[]
for v,ss in V.items():
    for j,s in enumerate(ss):
        t=s[-1]; texts.append(t) if t not in texts else 0
        jobs.append((s,texts.index(t),f'{T}/{v}_{j}.mp4'))
html(texts)
with ThreadPoolExecutor(3) as p: list(p.map(seg,jobs))
def munta(v):
    ss=V[v]; cuts=[0]
    for s in ss: cuts.append(cuts[-1]+dur(s))
    open(f'{T}/{v}.txt','w').writelines(f"file '{T}/{v}_{j}.mp4'\n" for j in range(len(ss))); so(cuts[:-1],cuts[-1],f'{T}/{v}.wav')
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{T}/{v}.txt','-i',f'{T}/{v}.wav','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'{O}/{v}.mp4']); print(v,cuts[-1])
with ThreadPoolExecutor(2) as p: list(p.map(munta,V))
