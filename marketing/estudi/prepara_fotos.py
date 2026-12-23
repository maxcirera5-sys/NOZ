"""Look NOZ: foto real en blanc i negre, amb el verd de la tira com a únic color.
Ús: python prepara_fotos.py <carpeta_originals> <carpeta_sortida>"""
import sys,os,numpy as np
from PIL import Image,ImageOps
from concurrent.futures import ProcessPoolExecutor
LIMA=np.array([198,255,0],float)
# nom: (caixa on buscar el verd x0,y0,x1,y1; contrast; brillantor)
F={'0243':((.38,.48,.58,.6),1.25,.86),'0242':((.4,.3,.56,.42),1.2,.86),'0241':((.36,.3,.56,.45),1.2,.86),
'0282':((.28,.42,.62,.62),1.25,.9),'0277':((.3,.46,.62,.64),1.25,.9),'0280':((.6,.45,.9,.68),1.25,.9),'0281':((.0,.45,.2,.68),1.25,.9),
'0458':((.38,.44,.66,.64),1.2,.95),'0457':((.38,.44,.66,.64),1.2,.95),'0459':((.38,.34,.66,.54),1.2,1),'0272':((.38,.5,.66,.72),1.25,.9),
'11A2':((.42,.43,.64,.53),1.2,1),'0541':((0,.35,1,1),1.15,.95),'0559':((0,0,1,1),1.15,.92),
'0612':((0,0,1,1),1.2,1.02),'0605':((0,0,1,1),1.2,1.02),'0613':((0,0,1,1),1.2,1.02),'0554':((0,0,1,1),1.15,.92),'0596f':((.3,.3,.7,.7),1.2,1)}
def go(a):
    src,out,n=a; box,c,b=F[n]
    im=ImageOps.exif_transpose(Image.open(f'{src}/{n}.jpg')).convert('RGB'); im.thumbnail((2400,2900),Image.LANCZOS)
    x=np.asarray(im,float); h=np.asarray(im.convert('HSV'),float)
    H,Sa,V=h[...,0]*360/255,h[...,1]/255,h[...,2]/255
    y=x@[.35,.5,.15]/255*b; g=np.clip(.5+(y-.5)*c,0,1); g=g**1.05
    m=np.clip((Sa-.28)/.15,0,1)*np.clip((V-.3)/.12,0,1)*np.clip((H-52)/6,0,1)*np.clip((105-H)/10,0,1)
    hh,ww=m.shape; k=np.zeros_like(m); k[int(box[1]*hh):int(box[3]*hh),int(box[0]*ww):int(box[2]*ww)]=1; m*=k
    lum=np.clip(.35+V*.85,0,1)
    o=(g*255)[...,None]*(1-m[...,None])+(lum[...,None]*LIMA)*m[...,None]
    Image.fromarray(o.clip(0,255).astype('uint8')).save(f'{out}/{n}.jpg',quality=92); return n
if __name__=='__main__':
    s,o=sys.argv[1:3]; os.makedirs(o,exist_ok=True)
    with ProcessPoolExecutor(3) as p: print(*p.map(go,[(s,o,n) for n in F if os.path.exists(f'{s}/{n}.jpg')]))
