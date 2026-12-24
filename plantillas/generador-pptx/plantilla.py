"""Plantilla de PowerPoint de verdad: patrón con logos, marcadores de título y texto, viñetas y colores del tema.
Quien la abra puede escribir en los marcadores o usar «Nueva diapositiva» y todo sale igual."""
import re
from base import *
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE as XT, XL_LEGEND_POSITION as LP, XL_LABEL_POSITION as XP
def plantilla(titulo='1F4E4A',acento='C8963E',fuente='Calibri',tam_t=38,tam_c=26):
    p=Presentation(); p.slide_width=I(13.333); p.slide_height=I(7.5); m=p.slide_master
    # colores y letras del tema
    tp=[r.target_part for r in m.part.rels.values() if r.reltype.endswith('/theme')][0]; x=tp.blob.decode()
    for k,v in dict(dk2=titulo,accent1=titulo,accent2=acento,accent3='7A8B8A',accent4='A5482F').items():
        x=re.sub(rf'(<a:{k}>)<a:srgbClr val="[0-9A-F]+"/>',rf'\1<a:srgbClr val="{v}"/>',x)
    x=re.sub(r'(<a:(?:major|minor)Font>\s*<a:latin typeface=")[^"]*',rf'\1{fuente}',x); tp._blob=x.encode()
    caja={'title':(.6,.35,10.3,.95),'body':(.6,1.65,12.1,5.2)}
    def pon(sh,b): sh.left,sh.top,sh.width,sh.height=[I(v) for v in b]
    for sh in list(m.placeholders):
        t=str(sh.placeholder_format.type)
        if 'TITLE' in t: pon(sh,caja['title'])
        elif 'BODY' in t: pon(sh,caja['body'])
        else: sh._element.getparent().remove(sh._element)
    L=p.slide_layouts
    for l in L:
        for sh in list(l.placeholders):
            t=str(sh.placeholder_format.type)
            if any(k in t for k in('DATE','FOOTER','SLIDE_NUMBER')): sh._element.getparent().remove(sh._element)
    for i in(1,3,5):
        for sh in L[i].placeholders:
            if 'TITLE' in str(sh.placeholder_format.type): pon(sh,caja['title'])
    b=[s for s in L[1].placeholders if 'TITLE' not in str(s.placeholder_format.type)][0]; pon(b,caja['body'])
    # estilos del patrón
    e=m._element; ts=e.find(qn('p:txStyles')); t1=ts.find(qn('p:titleStyle')).find(qn('a:lvl1pPr')); t1.set('algn','l'); d=t1.find(qn('a:defRPr')); d.set('sz',str(tam_t*100)); d.set('b','1')
    f=d.find(qn('a:solidFill')); [f.remove(c) for c in list(f)]; etree.SubElement(f,qn('a:schemeClr')).set('val','tx2')
    for n,(sz) in enumerate([tam_c,tam_c-4,tam_c-6],1):
        l=ts.find(qn('p:bodyStyle')).find(qn(f'a:lvl{n}pPr')); l.find(qn('a:defRPr')).set('sz',str(sz*100))
    for sh in m.placeholders:
        if 'TITLE' in str(sh.placeholder_format.type): sh.text_frame.vertical_anchor=AN.MIDDLE
    def logo(ruta,x,y,h,idd):
        ip,rid=m.part.get_or_add_image_part(ruta); W,H=Image.open(ruta).size
        pic=etree.fromstring(f'<p:pic xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><p:nvPicPr><p:cNvPr id="{idd}" name="Logo {idd}"/><p:cNvPicPr/><p:nvPr userDrawn="1"/></p:nvPicPr><p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="{int(I(x))}" y="{int(I(y))}"/><a:ext cx="{int(I(h*W/H))}" cy="{int(I(h))}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')
        e.find(qn('p:cSld')).find(qn('p:spTree')).append(pic); return h*W/H
    w=logo(LOG+'logo_UNAM.png',11.1,.38,.85,901); logo(LOG+'sello_Ingenieria_Ambiental.png',11.1+w+.1,.36,.88,902)
    return p
class P(D):
    def __init__(s,**k):
        s.f=k.get('fuente','Calibri'); s.t='1A1A1A'; s.p=plantilla(**k)
    def lam(s,titulo,texto=None,caja=None,notas='',tam=None,logos=True,vin=True):
        s.s=s.p.slides.add_slide(s.p.slide_layouts[1 if texto else 5]); s._t(s.s.shapes.title,[titulo])
        if texto:
            b=s.s.placeholders[1]
            if caja: b.left,b.top,b.width,b.height=[I(v) for v in caja]
            s._t(b,texto,tam)
            if not vin:
                for q in b.text_frame.paragraphs:
                    pr=q._p.get_or_add_pPr(); pr.set('marL','0'); pr.set('indent','0'); pr.append(etree.SubElement(pr,qn('a:buNone')))
        if notas: s.s.notes_slide.notes_text_frame.text=notas
        return s.s
    def _t(s,sh,parr,tam=None):
        tf=sh.text_frame
        for i,pp in enumerate(parr):
            p=tf.paragraphs[0] if i==0 else tf.add_paragraph()
            if i: p.space_before=Pt(10)
            for n,tr in enumerate(pp.split('*')):          # *negrita*, _{subíndice}, ^{superíndice}; se pueden combinar
                for t in re.split(r'(_\{[^}]*\}|\^\{[^}]*\})',tr):
                    if not t: continue
                    k=t[:2] if t[:2] in('_{','^{') else ''
                    r=p.add_run(); r.text=t[2:-1] if k else t
                    if k: r._r.get_or_add_rPr().set('baseline','-25000' if k=='_{' else '30000')
                    if n%2: r.font.bold=True
                    if tam: r.font.size=Pt(tam)
    def tabla(s,x,y,anchos,filas,tam=20,alto=.5,estilo='{5940675A-B579-460E-94D1-54222C63F5DA}'):
        g=s.s.shapes.add_table(len(filas),len(anchos),I(x),I(y),I(sum(anchos)),I(alto*len(filas))); t=g.table
        g._element.find('.//'+qn('a:tableStyleId')).text=estilo
        for j,w in enumerate(anchos): t.columns[j].width=I(w)
        for i,f in enumerate(filas):
            for j,v in enumerate(f):
                c=t.cell(i,j); c.vertical_anchor=AN.MIDDLE; s._t(c,[v],tam)
                if j: c.text_frame.paragraphs[0].alignment=AL.CENTER
                if i==0:
                    for r in c.text_frame.paragraphs[0].runs: r.font.bold=True
        return t
