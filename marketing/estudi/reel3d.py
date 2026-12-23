"""Reel R5: animació 3D + cartells + tancament. Ús: python reel3d.py <treball> <renders> <peces> <sortida.mp4>"""
import sys, os, subprocess as sp, re, json
W, R, P, O = [os.path.abspath(a) for a in sys.argv[1:5]]; aqui = os.path.dirname(os.path.abspath(__file__))
src = open(f'{aqui}/videos.py').read(); ns = {}; exec('import numpy as np, wave\n' + src[src.index('def so('):src.index('dur=lambda')], ns)
T = f'{R}/_reel'; os.makedirs(T, exist_ok=True)
txt = {'a': 'TIRA.', 'b': 'PEGA.', 'c': 'ENTRENA.'}; css = f"@font-face{{font-family:T;font-weight:900;src:url(file://{W}/titillium-web-latin-900-normal.woff2)}}body{{margin:0;background:transparent;width:1080px;height:1920px;position:relative;overflow:hidden}}h1{{position:absolute;margin:0;left:70px;top:290px;font:900 262px/1 T;letter-spacing:-.035em;color:#0B0B0B;transform:skewX(-8deg);transform-origin:0 100%;white-space:nowrap}}"
for k, v in txt.items(): open(f'{T}/{k}.html', 'w').write(f'<meta charset=utf8><style>{css}</style><h1>{v}</h1>')
js = "const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});for(const k of 'abc'){await p.goto('file://%s/'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s/'+k+'.png',omitBackground:true})}await b.close()})()" % (T, T)
sp.run(['node', '-e', js], check=True)
cart = [f'{P}/{n}_9x16.jpg' for n in ('C1_que-miras', 'C2_no-molestar', 'C3_no-es-una-tirita', 'C4_medalla-al-cuello')]
fi = f'{P}/A4_hoy-toca-nariz_9x16.jpg'; tot = 3.5+4*.5+2.5
ns['so']([0, 1, 2, 3.5, 4, 4.5, 5, 5.5], tot, f'{T}/so.wav')
i = ['-framerate', '24', '-i', f'{R}/f/%03d.png'] + sum((['-loop', '1', '-t', '4', '-i', f'{T}/{k}.png'] for k in 'abc'), [])
for c in cart: i += ['-loop', '1', '-framerate', '30', '-t', '0.5', '-i', c]
i += ['-loop', '1', '-framerate', '30', '-t', '2.5', '-i', fi, '-i', f'{T}/so.wav']
f = "[0:v]scale=1080:1920:flags=lanczos,fps=30,format=gbrp[z];[z][1:v]overlay=enable='lt(t,1)':format=gbrp[y];[y][2:v]overlay=enable='between(t,1,1.999)':format=gbrp[x];[x][3:v]overlay=enable='gte(t,2)':format=gbrp,trim=0:3.5,setsar=1[v0];"
f += ''.join(f"[{n}:v]fps=30,scale=1080:1920,format=gbrp,zoompan=z='1.05-0.05*min(on/6,1)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,format=gbrp,setsar=1[v{n-3}];" for n in range(4, 9))
f += ''.join(f'[v{n}]' for n in range(6)) + 'concat=n=6:v=1[w];[w]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[o]'
sp.run(['ffmpeg', '-v', 'error', '-y', *i, '-filter_complex', f, '-map', '[o]', '-map', '9:a', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-c:a', 'aac', '-b:a', '192k', '-t', str(tot), '-movflags', '+faststart', O], check=True)
