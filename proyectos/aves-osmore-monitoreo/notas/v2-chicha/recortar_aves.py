import onnxruntime as o, numpy as np, sys, os, glob
from PIL import Image, ImageFilter
S=os.path.dirname(os.path.abspath(__file__)); ses=o.InferenceSession(S+'/isnet.onnx',providers=['CPUExecutionProvider'])
def cut(p,out,esc=1):
    im=Image.open(p).convert('RGB'); 
    if min(im.size)<900: im=im.resize([int(v*esc) for v in im.size],3)
    x=np.asarray(im.resize((1024,1024),2)).astype('f')/255; x=(x-.5)[None].transpose(0,3,1,2).astype('f')
    m=ses.run(None,{ses.get_inputs()[0].name:x})[0][0,0]; m=(m-m.min())/(m.max()-m.min()+1e-6)
    a=Image.fromarray((np.clip((m-.35)/.4,0,1)*255).astype('uint8')).resize(im.size,3); im.putalpha(a); b=a.point(lambda v:255*(v>40)).getbbox()
    if b: im=im.crop(b)
    im.save(out); return im.size
if __name__=='__main__':
    for p in sys.argv[2:]: print(os.path.basename(p), Image.open(p).size, cut(p,sys.argv[1]+'/'+os.path.basename(p)[:-4]+'.png',3))
