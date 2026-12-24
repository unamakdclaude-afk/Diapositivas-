"""MUESTRA informal de las aves (8 láminas): fotos del grupo rayadas a plumón. Esperando el sí de sbx antes de armar las 34.
Uso: INTEGRANTES="Nombre 1, Nombre 2,|Nombre 3 y Nombre 4" python3 muestra_informal.py salida.pptx  (los nombres no van en el repo público)"""
import os, sys
A1 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A1 + '/../../../../plantillas/generador-pptx')
from informal import *
F=A1+'/../../material-de-apoyo/fotos-informe/'; f=lambda n:F+n+'.jpg'
AM,NA,VE,AZ,RO,NE,BL='FFE600','FF7A00','12A150','1C6DD0','F0287F','111111','FFFFFF'
d=I_(titulo=NE)
# 1 portada
d.nueva(); d.enc(f('osmore_desembocadura'),0,0,13.333,7.5,alt='Desembocadura del Osmore'); d.stickers()
d.nota(.6,.35,10.3,['Aves en la desembocadura','del río Osmore'],68,NE,-1.5)
d.nota(.72,2.36,9,'Fuimos a contarlas cuatro veces, de octubre a diciembre',29,NE,-1.5)
d.ovalo(5.95,5.2,1.95,.95,AM,.08,3); d.nota(2.75,5.2,2.6,['aquí hay unas','300 gaviotas'],33,AM,-3); d.flechita((4.95,5.75),(5.85,5.7),AM,.075,.18,2)
d.nota(.6,6.58,7.4,os.environ.get('INTEGRANTES','Integrantes').split('|'),21,BL)
d.nota(8.6,6.58,4.2,['Gestión Ambiental','Docente: Milko Raúl Rivera Campano'],21,BL,al='r')
# 2 cuatro visitas
d.nueva(); w=13.333/4
for i,(n,cx,cy,c,t) in enumerate([('cuad_oct',.62,.5,NA,['12 y 13 de octubre','de 6 a 9 de la mañana','294 aves en seis zonas']),('garzas_cuadricula_oct',.45,.5,VE,['27 de octubre','de 4 a 6 de la tarde','83 aves en cuatro zonas']),('dic4_franklin_vuelo',.3,.5,AZ,['4 de diciembre','de 5 a 6 de la mañana','unas 369 en cuatro zonas']),('cuad_dic',.4,.5,RO,['21 de diciembre','de 4:30 a 5 de la tarde','unas 338 en cuatro zonas'])]):
    d.enc(f(n),i*w+(.03 if i else 0),1.4,w-(.03 if i else 0),4.2,cx,cy,t[0]); d.nota(i*w+.25,5.72,w-.2,t[0],34,c); d.subraya(i*w+.25,6.3,2.55,c,.065,i+1); d.nota(i*w+.25,6.45,w-.2,t[1:],24,NE)
d.nota(.6,.3,10,'Fuimos cuatro veces',60,NE,-1)
# 3 figuritas
d.nueva(); q=d.s.shapes.add_shape(SH.RECTANGLE,0,0,I(13.333),I(7.5)); q.fill.solid(); q.fill.fore_color.rgb=rgb('0F8F8C'); q.line.fill.background(); d.limpia(q)
C={'R':'0B4F5C','M':'E86A00','A':'7A3FB8','V':'E0207A'}
L=[('ave_gaviota_dominicana','Gaviota dominicana','R',.8),('ave_gaviota_gris','Gaviota gris','R',.8),('ave_gaviota_andina','Gaviota andina','A',.5),('dic4_franklin_cerca','Gaviota de Franklin','M',.5),('ave_zarapito','Zarapito trinador','M',.5),('ave_ostrero','Ostrero americano','R',.5),('ave_pelicano','Pelícano peruano','R',.5),('ave_garza_nivea','Garza nívea','R',.5),('dic4_huaco','Huaco común','R',.6),('rayador_dupont','Rayador negro','V',0)]
fw,fh=2.12,2.62; gx=(13.333-1.1-5*fw)/4
for i,(n,t,r,cx) in enumerate(L):
    x=.55+(i%5)*(fw+gx); y=1.38+(i//5)*(fh+.13); ro=[-1.2,.8,0,1.5,-.6,.7,-1,0,1,-2.2][i]
    q=d.s.shapes.add_shape(SH.RECTANGLE,I(x),I(y),I(fw),I(fh)); q.fill.solid(); q.fill.fore_color.rgb=rgb(BL); q.line.fill.background(); d.limpia(q); q.rotation=ro
    p=d.enc(f(n),x+.08,y+.08,fw-.16,fh-.64,cx,.4,t); p.rotation=ro
    b=d.s.shapes.add_shape(SH.RECTANGLE,I(x+.08),I(y+fh-.52),I(fw-.16),I(.44)); b.fill.solid(); b.fill.fore_color.rgb=rgb(C[r]); b.line.fill.background(); d.limpia(b); b.rotation=ro
    d.nota(x+.05,y+fh-.49,fw-.1,t,20,BL,ro,al='c')
d.nota(.55,.25,9,'Álbum del Osmore (1 de 2)',54,BL,-1); d.stickers()
for x,r,t in ((.6,'R','residente'),(2.15,'A','de altura'),(3.75,'M','migra del hemisferio norte'),(6.85,'V','visitante, la difícil: solo salió el 21 de diciembre')): d.garabato(x,7.02,.3,.24,C[r],.09,.14,3); d.nota(x+.42,6.97,5.2,t,21,BL)
d.flechita((12.0,7.12),(12.3,6.74),AM,.055,.3,4,.18)
# 4 gallinetas
d.nueva(); q=d.s.shapes.add_shape(SH.RECTANGLE,0,0,I(13.333),I(7.5)); q.fill.solid(); q.fill.fore_color.rgb=rgb(NE); q.line.fill.background(); d.limpia(q); d.enc(f('dic4_contraluz'),0,0,13.333,3.41,alt='El grupo a contraluz'); d.nota(.55,.2,7,'¿Son gallinetas?',60,BL,-1); d.stickers()
d.ovalo(4.4,1.05,7.0,1.4,AM,.08,5); d.pegada(f('dic4_laguna'),4.75,3.25,8.2,3.9,-1.6,.12,.32,.5,alt='El mismo grupo con más luz')
d.nota(.55,3.85,4.0,['Al amanecer, a','contraluz, todas','se ven negras.'],35,BL); d.nota(.55,5.65,4.0,['Con más luz','eran gaviotas.'],40,AM); d.flechita((3.65,6.3),(5.7,5.75),AM,.08,.2,2)
# 5 gráfico
d.nueva(); d.nota(.6,.3,10,'En diciembre contamos más',60,NE,-1)
Se=[('gaviotas',(71,300,18,190),AZ),('rayadores',(0,0,0,110),NE),('patos',(50,13,1,0),NA),('gallinetas',(18,23,27,7),VE),('garzas',(5,12,26,10),'E0B400'),('otras',(12,18,2,21),'8A8F94')]
Y0=6.35; k=4.45/370; X=[.9,2.9,5.45,7.45]; bw=1.5
for j in range(4):
    yy=Y0
    for m,(n,v,c) in enumerate(Se):
        h=v[j]*k
        if v[j]<4: yy-=h; continue
        d.garabato(X[j]+.05,yy-h+.05,bw-.1,max(h-.1,.02),c,.1,.19,j*7+m); yy-=h
    d.nota(X[j]-.3,yy-.52,bw+.6,['156','unas 366','74','unas 338'][j],30,NE,al='c'); d.nota(X[j]-.4,Y0+.12,bw+.8,['12 y 13 oct','4 dic','27 oct','21 dic'][j],27,NE,al='c')
d.plumon([(.6,Y0+.04),(3,Y0+.07),(6,Y0+.03),(9.2,Y0+.06)],NE,.045,9); d.nota(1.35,6.88,2.6,'en la mañana',24,'555555',al='c'); d.nota(5.9,6.88,2.6,'en la tarde',24,'555555',al='c')
d.pegada(f('dic_rayadores'),9.75,1.6,3.15,2.25,2.5,.09,alt='Rayadores'); d.nota(9.75,4.02,3.4,['los rayadores llegaron','el 21 de diciembre'],25,NE)
for m,(n,v,c) in enumerate([Se[0],Se[1],Se[2],Se[3],Se[5],Se[4]]): xx,yy=[9.75,11.55][m%2],4.98+(m//2)*.45; d.garabato(xx,yy+.12,.26,.2,c,.08,.13,m); d.nota(xx+.4,yy,2.2,n,23,NE)
d.texto(9.75,6.5,3.3,.8,['Laguna, cauce y río arriba del puente.','Conteos de diciembre: ±25 %'],14,'333333')
# 6 anochecer
d.nueva(); d.enc(f('mar_tarde'),0,0,13.333,3.7,.5,.0,'Banco por la tarde'); d.enc(f('mar_noche'),0,3.75,13.333,3.75,.5,1,'Banco al anochecer'); d.stickers()
d.ovalo(2.15,.42,1.15,1.1,AM,.08,2); d.nota(4.1,1.2,7,'En la tarde: un bañista y ningún ave',38,AM,-1); d.flechita((4.0,1.55),(3.42,1.25),AM,.07,-.2,3,.2)
d.ovalo(.45,4.5,11.9,1.2,AM,.08,8,1.06); d.nota(1.6,5.95,11,'A las 6:45, sin gente: unas 320 en el mismo banco',38,AM,-1)
# 7 rayador
d.nueva(); d.enc(f('rayador_dupont'),0,0,13.333,7.5,.5,1,'Rayador negro'); d.stickers()
d.nota(6.3,4.7,6.7,'El rayador negro',64,BL,-2); d.nota(6.45,5.72,6.6,['Solo lo vimos el 21 de diciembre:','unas 110 aves en la laguna'],34,BL,-2)
d.nota(5.3,.3,2.6,'lomo negro',34,AM,-3); d.flechita((5.9,.95),(5.6,2.0),AM,.08,.2,4); d.nota(.35,5.3,2.0,['vientre','blanco'],34,AM,-4); d.flechita((1.1,5.2),(1.55,3.85),AM,.08,-.2,5)
d.texto(6.45,7.08,6.4,.3,'Foto de referencia: B. Dupont (Brasil), CC BY-SA 2.0',14,BL)
# 8 propuesta
d.nueva(); W,H=Image.open(f('am_banistas')).size; d.enc(f('am_banistas'),0,0,13.333,7.5,.5,0,'Bañistas junto al banco de descanso'); d.stickers()
sx=13.333/W; X=lambda a,b:(a/1400*13.333,b/1400*13.333)
x,y=X(660,165); x2,y2=X(1300,300); d.ovalo(x,y,x2-x,y2-y,AM,.08,4)
import math as _m
cx,cy=X(980,240); rx,ry=5.3,1.95
for a in range(0,360,12):
    p=[(cx+rx*_m.cos(_m.radians(a+t)),cy+ry*_m.sin(_m.radians(a+t))) for t in (0,2.5,5,7)]
    if all(.05<q[0]<13.28 and .05<q[1]<7.4 for q in p) and not (p[0][0]>10.6 and p[0][1]<1.5): d.plumon(p,BL,.07,a)
d.nota(5.75,3.12,3.6,'aquí descansan',34,AM,-1); d.flechita((8.1,3.25),(8.6,2.88),AM,.07,.2,2,.2)
d.nota(.6,4.6,12,'Pedimos una franja sin gente alrededor',58,BL,-1.5); d.nota(.75,5.55,9,'de 60 a 100 metros, sobre todo en verano',38,BL,-1.5)
d.texto(.75,7.08,9,.3,'Distancia: Yorio y Quintana (1996), estudio en la Patagonia. La línea es aproximada',14,BL)
d.p.save(sys.argv[1] if len(sys.argv)>1 else 'muestra_informal.pptx')
