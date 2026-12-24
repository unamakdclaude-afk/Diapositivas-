"""Ayudas mínimas para ejercicios: todo nativo y editable en PowerPoint."""
from pptx import Presentation
from pptx.util import Inches as I, Pt, Emu
from pptx.dml.color import RGBColor as C
from pptx.enum.text import PP_ALIGN as AL, MSO_ANCHOR as AN
from pptx.enum.shapes import MSO_SHAPE as SH, MSO_CONNECTOR as CN
from pptx.oxml.ns import qn
from lxml import etree
from PIL import Image
import os
REPO=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
LOG=REPO+'conocimiento/referencias-de-estilo/logos/'
def rgb(h): return C.from_string(h.lstrip('#'))
class D:
    def __init__(s,fuente='Calibri',tinta='1A1A1A'):
        s.p=Presentation(); s.p.slide_width=I(13.333); s.p.slide_height=I(7.5); s.f=fuente; s.t=tinta
    def nueva(s,fondo=None,notas=''):
        s.s=s.p.slides.add_slide(s.p.slide_layouts[6])
        if fondo: s.s.background.fill.solid(); s.s.background.fill.fore_color.rgb=rgb(fondo)
        if notas: s.s.notes_slide.notes_text_frame.text=notas
        return s.s
    def foto(s,ruta,x,y,w=None,h=None,rec=None,alt='',borde=None,giro=0):
        """rec=(izq,arr,der,aba) en fracción recortada."""
        pic=s.s.shapes.add_picture(ruta,I(x),I(y))
        if rec: pic.crop_left,pic.crop_top,pic.crop_right,pic.crop_bottom=rec
        W,H=Image.open(ruta).size; l,a,r,b=rec or (0,0,0,0); ar=(W*(1-l-r))/(H*(1-a-b))
        if w and not h: h=w/ar
        elif h and not w: w=h*ar
        pic.width,pic.height=I(w),I(h); pic.rotation=giro
        if borde: pic.line.color.rgb=rgb(borde[0]); pic.line.width=Pt(borde[1])
        if alt: pic._element.nvPicPr.cNvPr.set('descr',alt)
        return x,y,w,h
    def texto(s,x,y,w,h,parr,tam=20,color=None,negrita=False,cursiva=False,al='l',ancla='t',fuente=None,esp=0,inter=None,vinetas=False):
        tb=s.s.shapes.add_textbox(I(x),I(y),I(w),I(h)); tf=tb.text_frame; tf.word_wrap=True
        tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
        tf.vertical_anchor={'t':AN.TOP,'m':AN.MIDDLE,'b':AN.BOTTOM}[ancla]
        for i,pp in enumerate([parr] if isinstance(parr,str) else parr):
            p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.alignment={'l':AL.LEFT,'c':AL.CENTER,'r':AL.RIGHT}[al]
            if esp and i: p.space_before=Pt(esp)
            if inter: p.line_spacing=inter
            if vinetas:
                pr=p._p.get_or_add_pPr(); pr.set('marL','285750'); pr.set('indent','-285750')
                b=etree.SubElement(pr,qn('a:buFont')); b.set('typeface','Arial'); c=etree.SubElement(pr,qn('a:buChar')); c.set('char','•')
            for r in ([pp] if isinstance(pp,(str,tuple)) else pp):
                t,o=(r,{}) if isinstance(r,str) else r
                ru=p.add_run(); ru.text=t; f=ru.font; f.name=o.get('f',fuente or s.f); f.size=Pt(o.get('t',tam))
                f.bold=o.get('n',negrita); f.italic=o.get('i',cursiva); f.color.rgb=rgb(o.get('c',color or s.t))
                if o.get('sub'): ru._r.get_or_add_rPr().set('baseline','-25000')
                if o.get('sup'): ru._r.get_or_add_rPr().set('baseline','30000')
        return tb
    def flecha(s,x1,y1,x2,y2,color='1A1A1A',g=2.25,punta=True):
        c=s.s.shapes.add_connector(CN.STRAIGHT,I(x1),I(y1),I(x2),I(y2)); c.line.color.rgb=rgb(color); c.line.width=Pt(g)
        if punta: e=etree.SubElement(c.line._get_or_add_ln(),qn('a:tailEnd')); e.set('type','triangle')
        return c
    def trazo(s,pts,color='FFE100',g=3,punta=False,cierra=False,guion=None,relleno=None):
        """Línea libre (como el lápiz de PowerPoint) que pasa por los puntos."""
        b=s.s.shapes.build_freeform(I(pts[0][0]),I(pts[0][1]),scale=1.0); b.add_line_segments([(I(a),I(c)) for a,c in pts[1:]],close=cierra)
        sh=b.convert_to_shape(); sh.shadow.inherit=False
        if relleno: sh.fill.solid(); sh.fill.fore_color.rgb=rgb(relleno)
        else: sh.fill.background()
        sh.line.color.rgb=rgb(color); sh.line.width=Pt(g); ln=sh.line._get_or_add_ln()
        if guion: d=etree.SubElement(ln,qn('a:prstDash')); d.set('val',guion)
        etree.SubElement(ln,qn('a:round'))
        if punta: e=etree.SubElement(ln,qn('a:tailEnd')); e.set('type','triangle')
        return sh
    def rect(s,x,y,w,h,color,linea=None):
        r=s.s.shapes.add_shape(SH.RECTANGLE,I(x),I(y),I(w),I(h)); r.shadow.inherit=False
        if color: r.fill.solid(); r.fill.fore_color.rgb=rgb(color)
        else: r.fill.background()
        if linea: r.line.color.rgb=rgb(linea[0]); r.line.width=Pt(linea[1])
        else: r.line.fill.background()
        return r
    def guarda(s,r): s.p.save(r)
def curva(p,n=14):
    """Catmull-Rom para que el trazo no quede quebrado."""
    q=[p[0]]+p+[p[-1]]; o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for k in range(n):
            t=k/n; o.append(tuple(.5*((2*b[j])+(-a[j]+c[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(-a[j]+3*b[j]-3*c[j]+d[j])*t**3) for j in (0,1)))
    return o+[p[-1]]
