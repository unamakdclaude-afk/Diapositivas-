"""MUESTRA del estilo v5 (8 láminas): fotos del grupo de borde a borde, títulos en Georgia y texto en Calibri.
Esperando el sí de sbx antes de armar las 34. Uso: python3 muestra_v5.py salida.pptx"""
import re,os,sys
A0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,A0+'/../../../../plantillas/generador-pptx')
from plantilla import *
F=A0+'/../../material-de-apoyo/fotos-informe/'; f=lambda n:F+n+'.jpg'
T='16343B'; B='FFFFFF'; G='Georgia'
d=P(titulo=T,acento='C2562D',tam_t=36)
tp=[r.target_part for r in d.p.slide_master.part.rels.values() if r.reltype.endswith('/theme')][0]
tp._blob=re.sub(r'(<a:majorFont>\s*<a:latin typeface=")[^"]*',r'\1Georgia',tp.blob.decode()).encode()
def logos(x=11.1,y=.38):
    a,b,w,h=d.foto(LOG+'logo_UNAM.png',x,y,h=.85); d.foto(LOG+'sello_Ingenieria_Ambiental.png',x+w+.1,y-.02,h=.88)
def som(tb):
    for rr in tb._element.iter(qn('a:rPr')):
        ef=etree.fromstring('<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:outerShdw blurRad="50800" dist="19050" dir="2700000" algn="tl" rotWithShape="0"><a:srgbClr val="000000"><a:alpha val="75000"/></a:srgbClr></a:outerShdw></a:effectLst>')
        k=[c for c in rr if c.tag in(qn('a:solidFill'),qn('a:ln'))]; (k[-1].addnext(ef) if k else rr.insert(0,ef))
def pie(x,y,t,w=9,c='1A1A1A',al='l'): d.texto(x,y,w,.35,t,14,c,al=al)
# 1 portada
d.nueva(); d.foto(f('osmore_desembocadura'),0,0,w=13.333,alt='Desembocadura del río Osmore con gaviotas en vuelo'); logos()
d.texto(.7,.55,9.6,1.7,['Aves en la desembocadura','del río Osmore'],46,T,negrita=True,fuente=G)
d.texto(.7,2.2,9,.5,'Cuatro monitoreos entre octubre y diciembre de 2026',24,T)
d.texto(.7,6.2,7,.9,['Daniel Paul Pinto Sotomayor, Sebastian Otto Yañez Doroshenko,','Yordan Edy Ccama Choquegonza y Clinton Elmer Huaraya Mamani'],18,B)
d.texto(8.4,6.2,4.25,.9,['Gestión Ambiental','Docente: Milko Raúl Rivera Campano'],18,B,al='r')
# 2 especies
d.lam('Gaviotas, playeras y pelícano')
L=[('ave_gaviota_dominicana','Gaviota dominicana','Larus dominicanus'),('ave_gaviota_belcher','Gaviota de Belcher','Larus belcheri'),('ave_gaviota_gris','Gaviota gris','Leucophaeus modestus'),('ave_gaviota_andina','Gaviota andina','Chroicocephalus serranus'),('dic4_franklin_cerca','Gaviota de Franklin','Leucophaeus pipixcan'),
('rayador_dupont','Rayador negro','Rynchops niger'),('ave_ostrero','Ostrero americano','Haematopus palliatus'),('ave_zarapito','Zarapito trinador','Numenius phaeopus'),('ave_vuelvepiedras','Vuelvepiedras','Arenaria interpres'),('ave_pelicano','Pelícano peruano','Pelecanus thagus')]
w=(13.333-4*.05)/5; h=w*.79
for i,(n,a,b) in enumerate(L):
    W,H=Image.open(f(n)).size; ar=w/h; x=(i%5)*(w+.05); y=1.4+(i//5)*(h+.8)
    if W/H>ar: k=(1-ar*H/W); r=(k*.5,0,k*.5,0) if n!='rayador_dupont' else (0,0,k,0)
    else: k=1-W/ar/H; r=(0,k*.5,0,k*.5)
    d.foto(f(n),x,y,w=w,h=h,rec=r,alt=a); d.texto(x+.12,y+h+.05,w-.15,.65,[a,(b,{'i':True,'t':14,'f':G})],18,T,negrita=False)
pie(.12,7.08,'Fotos nuestras. Rayador: B. Dupont (Brasil), CC BY-SA 2.0',9)
# 3 un monitoreo
d.lam('4 de diciembre, al amanecer')
def fr(n,x,y,w,h,cx=.5,cy=.5,alt=''):
    W,H=Image.open(f(n)).size; ar=w/h
    if W/H>ar: k=1-ar*H/W; rec=(k*cx,0,k*(1-cx),0)
    else: k=1-W/ar/H; rec=(0,k*cy,0,k*(1-cy))
    d.foto(f(n),x,y,w=w,h=h,rec=rec,alt=alt)
A=4.3; w1=6.35; w2=(13.333-w1-.1)/2; h2=(A-.05)/2
fr('dic4_franklin_vuelo',0,1.35,w1,A,alt='Gaviotas de Franklin sobre el malecón')
for k,(n,t,cx,cy,tx) in enumerate([('dic4_huaco','huaco',.5,.3,2.35),('dic4_garza_azul','garza azul',.5,.2,2.2),('dic4_garzas_patos','garzas y gallinetas',.5,.3,.15),('dic4_perros','cuatro perros en el barraje',.5,.2,.15)]):
    x=w1+.05+(k%2)*(w2+.05); y=1.35+(k//2)*(h2+.05); fr(n,x,y,w2,h2,cx,cy,t); som(d.texto(x+tx,y+h2-.42,w2-.2,.4,t,18,T if 'azul' in t else B,negrita=True)) if 'azul' not in t else d.texto(x+tx,y+h2-.42,w2-.2,.4,t,18,T,negrita=True)
som(d.texto(.15,1.35+A-.42,6,.4,'gaviotas de Franklin sobre el malecón',18,B,negrita=True))
d.texto(.6,5.95,3.6,1.1,['Contamos unas 369 aves','entre las 05:00 y las 06:00'],24)
d.tabla(4.6,5.95,[1.35,1.75,1.45,1.45,1.0,1.25],[['Gaviotas','Gallinetas y gallaretas','Cormoranes','Garzas y huaco','Patos','Pelícanos'],['unas 300','23','16','15','13','2']],16,.5)
pie(.6,7.05,'Fotos nuestras, 4 de diciembre')
# 4 gráfico
d.lam('En diciembre contamos más aves')
cd=CategoryChartData()
c1=cd.add_category('Mañana'); c1.add_sub_category('12-13 oct'); c1.add_sub_category('4 dic'); c2=cd.add_category('Tarde'); c2.add_sub_category('27 oct'); c2.add_sub_category('21 dic')
Se=[('Gaviotas',(71,300,18,190),'8FB3C2'),('Rayador negro',(0,0,0,110),'1E2A30'),('Patos',(50,13,1,0),'B4532A'),('Gallinetas y gallaretas',(18,23,27,7),'5F7F2A'),('Garzas y huaco',(5,12,26,10),'E3B23C'),('Otras',(12,18,2,21),'A9AFB1')]
for n,v,c in Se: cd.add_series(n,v)
g=d.s.shapes.add_chart(XT.COLUMN_STACKED,I(.5),I(1.4),I(7.7),I(5.4),cd).chart; g.font.size=Pt(18); g.font.name='Calibri'; g.has_title=False; g.has_legend=False
pl=g.plots[0]; pl.gap_width=45; pl.overlap=100
for s,(n,v,c) in zip(pl.series,Se): s.format.fill.solid(); s.format.fill.fore_color.rgb=rgb(c)
va=g.value_axis; va.major_gridlines.format.line.color.rgb=rgb('D9DDDE'); va.format.line.fill.background(); va.has_title=True; va.axis_title.text_frame.text='Aves contadas'; r=va.axis_title.text_frame.paragraphs[0].runs[0]; r.font.size=Pt(16); r.font.bold=False; va.maximum_scale=400; va.major_unit=100
fr('dic_rayadores',8.55,1.35,4.783,3.1,alt='Rayadores y gaviotas en el banco de grava'); pie(8.55,4.5,'Rayadores y gaviotas, 21 de diciembre. Foto nuestra',4.7)
for i,(n,v,c) in enumerate(Se):
    x=8.55+(i%2)*2.0; y=5.35+(i//2)*.45; q=d.s.shapes.add_shape(SH.RECTANGLE,I(x),I(y+.06),I(.22),I(.22)); q.fill.solid(); q.fill.fore_color.rgb=rgb(c); q.line.fill.background(); q.shadow.inherit=False; d.texto(x+.32,y,2.6,.4,n,18)
pie(.6,6.95,'Laguna, cauce y río arriba del puente, que visitamos las cuatro veces. Conteos de diciembre: ±25 %')
# 5 anochecer
d.lam('El mismo banco, el 21 de diciembre')
hh=3.05; k=1-(13.333/hh)**-1*(932/256); 
d.foto(f('mar_tarde'),0,1.35,w=13.333,h=hh,rec=(0,0,0,1-(932/256)/(13.333/hh)),alt='Banco del mar por la tarde'); d.foto(f('mar_noche'),0,1.35+hh+.05,w=13.333,h=hh,rec=(.004,(1-(932/256)/(13.333/hh)),0,0),alt='El mismo banco al anochecer')
d.texto(.7,3.65,9,.55,'En la tarde: un bañista y ningún ave',28,B,fuente=G); d.texto(.7,6.7,9,.55,'A las 18:45: unas 320 aves',28,B,fuente=G)
# mapa
d.lam('Dónde contamos'); d.foto(A0+'/satelite_desembocadura.jpg',0,1.35,w=13.333,h=6.15,alt='Imagen satelital de la desembocadura del Osmore')
X=lambda e,n:((e-251080)/760*13.333,1.35+(8050317.5-165/1350*427.5-n)/427.5*7.5)
def rot(t,e,n,w=2.6,al='c'):
    x,y=X(e,n); som(d.texto(x-(w/2 if al=='c' else w if al=='r' else 0),y-.24,w,.48,t,26,B,negrita=True,cursiva=True,fuente=G,al=al))
rot('Laguna',251330,8050170,al='r'); d.flecha(*X(251338,8050168),*X(251458,8050125),B,2.5)
rot('Cauce',251330,8050088,al='r'); d.flecha(*X(251338,8050088),*X(251436,8050088),B,2.5)
rot('Playa',251478,8049990)
rot('Río arriba del puente',251712,8050200,w=4.2); d.flecha(*X(251660,8050186),*X(251568,8050096),B,2.5)
som(d.texto(.6,5.65,4.2,.8,['El barraje y el muro no salen:','no tomamos su posición con GPS'],18,B))
x,y=X(251690,8049935); L=100/760*13.333; d.flecha(x,y,x+L,y,B,4,punta=False); som(d.texto(x,y-.4,L,.35,'100 m',18,B,al='c',negrita=True))
x,y=12.85,6.75; d.flecha(x,y+.05,x,y-.65,B,3); som(d.texto(x-.3,y+.08,.6,.35,'N',18,B,al='c',negrita=True))
d.texto(.6,7.05,8,.3,'Imagen: Esri, Maxar, Earthstar Geographics (otra fecha)',14,B)
# 6 rayador
d.nueva(); W,H=Image.open(f('rayador_dupont')).size; k=1-(W/H)/(13.333/7.5)*1; d.foto(f('rayador_dupont'),0,0,w=13.333,h=7.5,rec=(0,k,0,0),alt='Rayador negro en un banco de arena'); logos()
d.texto(6.3,5.45,6.6,.7,'Rayador negro',40,T,negrita=True,fuente=G)
d.texto(6.3,6.15,6.8,.5,['Solo lo vimos el 21 de diciembre: unas 110 aves.'],24,'101A1D')
d.texto(6.3,6.6,6.6,.35,'Foto de referencia: B. Dupont (Brasil), CC BY-SA 2.0',14,'101A1D')
d.lam('Qué proponemos',['Dejar de 60 a 100 m sin ingreso alrededor de los dos bancos donde descansan','Exigir el estudio ambiental antes de volver a mover el cauce','Sacar de la playa los vehículos y los perros sueltos','Pedir que el humedal entre al Inventario Nacional'],(.6,1.6,6.6,4.8))
fr('osmore_laguna',7.75,1.35,5.583,6.15,cy=.6,alt='La laguna del Osmore')
pie(.6,6.75,'La distancia viene de un estudio en la Patagonia (Yorio y Quintana, 1996): falta',7); pie(.6,7.0,'ajustarla aquí. Foto nuestra',7)
d.p.save(sys.argv[1] if len(sys.argv)>1 else 'muestra_v5.pptx')
