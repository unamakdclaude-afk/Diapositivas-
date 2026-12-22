"""Prepara las imágenes de la v2 (composición propia a partir de figuras CC BY 4.0).
Uso: python3 preparar_imagenes_v2.py e.png seg.png alt.png fig1_app.png botadero.jpg carpeta_salida fig6_fotos.png fig6_laser.png"""
import sys, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as N
from matplotlib import colors
e,seg,alt,app,bot,O=sys.argv[1:7]; FO,LA=sys.argv[7:9]
S=(1330,874)
E=Image.open(e).convert('RGB').resize(S,Image.LANCZOS)
G=np.asarray(Image.open(seg).convert('RGB').resize(S,Image.LANCZOS)).astype(int)
A=np.asarray(Image.open(alt).convert('L').resize(S,Image.LANCZOS)).astype(float)
R,Gc,B=G[...,0],G[...,1],G[...,2]
suave=N.gaussian_filter(Gc.astype(float),4); m=(suave>133)&(R>B-10)
yy,xx=np.mgrid[:S[1],:S[0]]; m[((xx-440)**2+(yy-101)**2)<64**2]=False   # anotación amarilla de los autores
m=N.binary_closing(m,iterations=5); m=N.binary_opening(m,iterations=3); m=N.binary_fill_holes(m)|m
lab,n=N.label(m); sz=N.sum(m,lab,range(1,n+1)); m=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>15000])
# los huecos grandes (tierra y grava) no son residuo: reabrir
hue=(B>R+12); hue=N.binary_opening(hue,iterations=4); lab,n=N.label(hue&m); sz=N.sum(hue&m,lab,range(1,n+1)) if n else []
m&=~np.isin(lab,[i+1 for i,s in enumerate(sz) if s>1500])
borde=N.binary_dilation(m,iterations=3)&~m
a=np.asarray(E).astype(int); rojo=(a[...,0]>a[...,1]+55)&(a[...,0]>a[...,2]+45); caja=np.zeros_like(rojo); caja[405:450,530:755]=True
rojo=N.binary_dilation(rojo&caja,iterations=3)&caja   # rótulo rojo ilegible de los autores: se rellena con el píxel vecino más próximo
idx=N.distance_transform_edt(rojo,return_distances=False,return_indices=True); E=Image.fromarray(a[idx[0],idx[1]].astype('uint8'))
a=np.asarray(E).copy(); negro=N.binary_opening((a.max(2)<16),iterations=3); lab,n=N.label(negro)   # vacío negro fuera de la foto -> gris como en 2 y 3
for i in range(1,n+1):
    z_=lab==i
    if z_.sum()>8000: a[N.binary_dilation(z_,iterations=5)]=150
E=Image.fromarray(a)
E.save(O+'/paso1_foto.jpg',quality=93)
P=np.asarray(E).astype(float); gris=(P.mean(2,keepdims=True)*.35+150).repeat(3,2)
s=np.where(m[...,None],P,gris); s[borde]=(47,93,70); Image.fromarray(s.astype('uint8')).save(O+'/paso2_separado.jpg',quality=93)
z=A/255*5-1                                   # escala de la Fig. 10b: negro = -1 m, blanco = 4 m
lo,hi=np.percentile(z[m],[2,98]); print('alturas en el montón (m):',lo.round(2),hi.round(2))
cm=colors.LinearSegmentedColormap.from_list('h',['#12352A','#2F7D55','#9CC45B','#F6F2A0'])
c=cm(np.clip((z-lo)/(hi-lo),0,1))[...,:3]*255
h=np.where(m[...,None],c,gris); h[borde]=(47,93,70); Image.fromarray(h.astype('uint8')).save(O+'/paso3_alturas.jpg',quality=93)
# celular (segunda pantalla de la Fig. 1 de Arbeiter y Grenzdörffer): fondo exterior transparente
p=Image.open(app).convert('RGB').crop((345,24,554,440)).resize((209*4,416*4),Image.LANCZOS)
fl=p.copy(); ImageDraw.floodfill(fl,(2,2),(255,0,255),thresh=70); 
for q in [(833,2),(2,1660),(833,1660)]: ImageDraw.floodfill(fl,q,(255,0,255),thresh=70)
al=~(np.asarray(fl)==(255,0,255)).all(2); al=N.binary_opening(al,iterations=2)
im=p.convert('RGBA'); im.putalpha(Image.fromarray((N.gaussian_filter(al.astype(float),1.2)*255).astype('uint8'))); im=im.crop(im.getbbox()); im.save(O+'/celular.png'); print(im.size)
Image.open(bot).convert('RGB').save(O+'/problema.jpg',quality=93)

# Fig. 6 de Arbeiter y Grenzdörffer: se quitan los rótulos azules y los ejes del programa (fondo gris liso)
for f,n_ in ((FO,'bidon_fotos'),(LA,'bidon_laser')):
    q=Image.open(f).convert('RGB'); w,h=q.size; q=q.crop((0,0,w,h)); a=np.asarray(q).astype(int).copy(); bg=np.median(a[h//2-20:h//2+20,1:6].reshape(-1,3),0)
    print(n_,q.size,bg)
    a[:18,:75]=bg; a[h-18:,:75]=bg; a[h-62:,w-48:]=bg
    L=max(w,h); c=np.ones((L,L,3))*bg; oy,ox=(L-h)//2,(L-w)//2; c[oy:oy+h,ox:ox+w]=a
    Image.fromarray(c.astype('uint8')).resize((900,900),Image.LANCZOS).save(O+f'/{n_}.jpg',quality=93)

for f in ('paso1_foto','paso2_separado','paso3_alturas'):   # quitar la franja negra del borde superior
    im=Image.open(O+f'/{f}.jpg'); im.crop((0,18,1330,874)).save(O+f'/{f}.jpg',quality=94)
