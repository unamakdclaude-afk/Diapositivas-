from PIL import Image, ImageFilter, ImageEnhance
import glob, os
from scipy import ndimage as ndi
import numpy as np
O='../cut/o/'
def sel(im,k=0):   # se queda con la k-ésima mancha más grande
    a=np.asarray(im)[...,3]; l,n=ndi.label(a>60); z=ndi.sum(a>60,l,range(1,n+1)); i=np.argsort(-z)[k]+1
    m=ndi.binary_dilation(l==i,iterations=3); b=np.asarray(im).copy(); b[...,3]=np.where(m,a,0); r=Image.fromarray(b); return r.crop(r.getbbox())
def stk(n,o,col='#FFFFFF',g=.022,k=0,lum=1.15,alto=700):
    im=sel(Image.open(O+n+'.png').convert('RGBA'),k); e=alto/max(im.size); im=im.resize([int(v*e) for v in im.size],3)
    p=int(alto*g)+4; c=Image.new('RGBA',(im.width+2*p,im.height+2*p)); a=Image.new('L',c.size); a.paste(im.getchannel('A'),(p,p))
    b=a.point(lambda v:255*(v>90)); d=Image.fromarray((ndi.distance_transform_edt(np.asarray(b)==0)<p-3).astype('uint8')*255).filter(ImageFilter.GaussianBlur(1.6)); c.paste(Image.new('RGBA',c.size,col),(0,0),d)
    rgb=ImageEnhance.Contrast(ImageEnhance.Brightness(im.convert('RGB')).enhance(lum)).enhance(1.12); c.paste(rgb,(p,p),im.getchannel('A')); c.save(f's/{o}.png')
for a in [('rayador_dupont','rayador'),('pelicano_osmore','pelicano'),('ave_gaviota_andina','andina'),('ave_gaviota_belcher','belcher'),('ave_ostrero','ostrero'),('ave_pato_gargantilla','garg'),('ave_pato_colorado','pato'),('ave_garza_nivea','garza'),('ave_huaco','huaco')]: stk(*a,alto=1100 if a[1]=='rayador' else 700)
