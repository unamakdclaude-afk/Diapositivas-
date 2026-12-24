"""Toma «caída desde el espacio»: acercamiento continuo con imágenes de Esri (concéntricas, UTM 19S). python3 caida.py salida.mp4 [fps]"""
import cv2, numpy as np, subprocess, sys, os
S=os.path.dirname(os.path.abspath(__file__))+'/'; W,H=1920,1080; FPS=int(sys.argv[2]) if len(sys.argv)>2 else 60; T=5.0
K=[4096,1024,256,64,16,4,1]; im={k:cv2.imread(S+f'sat_{k}.png').astype(np.float32) for k in K}
def masc(h,w):
    y,x=np.mgrid[0:h,0:w]; d=np.minimum(np.minimum(x,w-1-x)/w,np.minimum(y,h-1-y)/h); return np.clip(d/.16,0,1).astype(np.float32)**1.5
M={k:masc(*im[k].shape[:2]) for k in K}
def cuadro(u):
    e=u*u*u*(u*(6*u-15)+10); e=.25*u+.75*e if False else e; s=np.exp(np.log(2500.)*(1-e)); g=np.deg2rad(-14*(1-e)**1.0); out=None
    for k in K:
        r=k/s                                  # ancho en pantalla de este nivel
        if out is not None and r<.18: continue
        if out is not None and r>60: continue
        h,w=im[k].shape[:2]; z=r*W/w; c,sn=np.cos(g)*z,np.sin(g)*z
        A=np.array([[c,-sn,W/2-c*w/2+sn*h/2],[sn,c,H/2-sn*w/2-c*h/2]]); f=cv2.INTER_AREA if z<.5 else cv2.INTER_CUBIC
        q=cv2.warpAffine(im[k],A,(W,H),flags=cv2.INTER_LINEAR if z<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE if out is None else cv2.BORDER_CONSTANT)
        if out is None: out=q; continue
        a=cv2.warpAffine(M[k],A,(W,H),flags=cv2.INTER_LINEAR); 
        if r>=1: a=np.where(a>0,np.maximum(a,min(1,(r-1)/.25)),a)
        a=a*np.clip((r-.18)/.35,0,1); out=out*(1-a[...,None])+q*a[...,None]
    return np.clip(out,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='prueba':
        cv2.imwrite(S+'caida_chk.jpg',cv2.resize(np.vstack([np.hstack([cuadro(u) for u in f]) for f in ((0,.3,.45),(.55,.7,1))]),(1950,731),interpolation=cv2.INTER_AREA)); sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    n=int(T*FPS)
    for i in range(n+1): p.stdin.write(cuadro(min(1,i/(n-6))).tobytes())
    p.stdin.close(); p.wait()
