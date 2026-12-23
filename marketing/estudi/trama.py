"""Retall + trama de punts, amb la tira en color real. Ús: python trama.py <retall.png> <sortida.png> <x0> <y0> <x1> <y1> <pas> <tires.json>
El requadre és la part de la foto que es fa servir (0-1). Sortida: PNG transparent de 1600 px d'ample."""
import sys, re, json, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
src, out = sys.argv[1:3]; q = [float(v) for v in sys.argv[3:7]]; pas = float(sys.argv[7]) if len(sys.argv) > 7 else 13
im = Image.open(src).convert('RGBA'); w, h = im.size
im = im.crop((int(q[0]*w), int(q[1]*h), int(q[2]*w), int(q[3]*h))); im = im.resize((1600, int(1600*im.height/im.width)), Image.LANCZOS)
a = np.asarray(im).astype(float); rgb, al = a[..., :3], a[..., 3]/255
R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]; L = .3*R+.59*G+.11*B
clau = re.search(r'\d{4}', src).group(); pol = json.load(open(sys.argv[8]))[clau]      # contorn de la tira marcat a mà
t = Image.new('L', im.size); ImageDraw.Draw(t).polygon([tuple(p) for p in pol], fill=255); t = nd.gaussian_filter(np.asarray(t)/255., 1.5)
al = nd.gaussian_filter(nd.binary_opening(al > .6, iterations=7).astype(float), 1.5)
v = L[al > .9]; lo, hi = np.percentile(v, [3, 96]); g = np.clip((L-lo)/(hi-lo), 0, 1)
g = np.clip(g+.9*(g-nd.gaussian_filter(g, 9)), 0, 1)**.85
Y, X = np.mgrid[:g.shape[0], :g.shape[1]]; c = np.sqrt(.5); u, z = (X+Y)*c*np.pi/pas, (Y-X)*c*np.pi/pas
p = (np.cos(u)*np.cos(z)+1)/2; k = np.clip((nd.gaussian_filter(g, 2)-(.12+.76*p))*9+.5, 0, 1)
o = np.dstack([11+k*244]*3)
tc = np.clip((rgb-8)*1.25, 0, 255); s = np.clip((np.maximum(R, G)-B-45)/60, 0, 1)*np.clip((L-85)/45, 0, 1)*(t > .3); tc = np.dstack([L*.3]*3)*(1-s[..., None])+np.array([198, 255, 0])*s[..., None]
o = o*(1-t[..., None])+tc*t[..., None]
Image.fromarray(np.dstack([o, al*255]).astype(np.uint8)).save(out)
