"""Ejemplo del método «que no se vea hecho con IA» (ejercicio de práctica, 2026-12-24): cinco láminas, cinco formas distintas.
Uso: python3 ejemplo_aves.py salida.pptx"""
import sys
from plantilla import *
f=lambda n:f'{REPO}proyectos/aves-osmore-monitoreo/material-de-apoyo/fotos-informe/{n}.jpg'; A='FFE600'
d=P(titulo='2F5D3A',acento='C8963E')
def pie(x,y,t,w=8): d.texto(x,y,w,.35,t,14)
def ovalo(x,y,w,h):
    o=d.s.shapes.add_shape(SH.OVAL,I(x),I(y),I(w),I(h)); o.fill.background(); o.line.color.rgb=rgb(A); o.line.width=Pt(3); o.shadow.inherit=False
def graf(cats,vals,caja,color,eje,colores=None):
    cd=CategoryChartData()
    if isinstance(cats,dict):
        for g,h in cats.items():
            c=cd.add_category(g); [c.add_sub_category(k) for k in h]
    else: cd.categories=cats
    cd.add_series('Aves',vals); g=d.s.shapes.add_chart(XT.COLUMN_CLUSTERED,*[I(v) for v in caja],cd).chart; g.font.size=Pt(20); g.has_title=False; g.has_legend=False
    pl=g.plots[0]; pl.has_data_labels=True; pl.data_labels.font.size=Pt(22); pl.gap_width=70; sr=pl.series[0]; sr.format.fill.solid(); sr.format.fill.fore_color.rgb=rgb(color)
    v=g.value_axis; v.major_gridlines.format.line.color.rgb=rgb('BFBFBF'); v.tick_labels.font.size=Pt(14); v.has_title=True; v.axis_title.text_frame.text=eje; r=v.axis_title.text_frame.paragraphs[0].runs[0]; r.font.size=Pt(16); r.font.bold=False
    return g
# 1
d.lam('4 de diciembre, al amanecer',['Fuimos de 05:00 a 06:00. Contamos unas 370 aves en cuatro de las seis zonas. Casi todas estaban en la laguna.'],(.6,4.75,6.2,2.0),vin=False,notas='Faltaron la playa y el muro. Los conteos grandes tienen un margen de ±25 %. Los perros importan porque en octubre los patos se juntaban en el barraje. Ese día también se vieron cuatro aves muertas.')
x,y,w,h=d.foto(f('dic4_laguna'),.6,1.4,w=12.1,alt='Laguna del Osmore el 4 de diciembre'); d.texto(6.4,1.6,4,.45,'unas 300 gaviotas',24,A,negrita=True); d.flecha(6.3,1.95,4.55,3.35,A,3.5)
x,y,w,h=d.foto(f('dic4_perros'),9.7,4.72,w=3.0,alt='Perros en el barraje'); d.texto(6.95,4.8,2.55,1.5,'En el barraje había cuatro perros',24)
pie(.6,6.86,'La laguna y el barraje, 4 de diciembre. Fotos nuestras')
# 2
d.lam('En diciembre contamos más aves',['El 4 de diciembre empezamos una hora antes, con las gaviotas todavía en la laguna. Parte de la diferencia puede ser por eso.'],(.6,1.4,12,1.1),vin=False,notas='Las cifras de diciembre tienen un margen de ±25 %. Las horas y la duración no fueron iguales: en octubre fueron unas 6 horas en dos días y el 4 de diciembre, una hora. Además, el 4 de diciembre empezamos una hora antes, cuando las gaviotas todavía no salían: parte de la diferencia puede deberse a eso. No se suman las 3 aves que el 4 de diciembre estaban en el barraje.')
g=graf({'Mañana':['12-13 oct','4 dic'],'Tarde':['27 oct','21 dic']},(156,366,74,338),(.6,2.5,12.1,4.25),'4F8A5B','Aves contadas'); g.value_axis.has_major_gridlines=False; from pptx.enum.chart import XL_TICK_LABEL_POSITION as TP; g.value_axis.tick_label_position=TP.NONE; g.value_axis.format.line.fill.background()
for i in(0,2): q=g.plots[0].series[0].points[i].format.fill; q.solid(); q.fore_color.rgb=rgb('B9B48F')
for i,t in((0,'156'),(1,'unas 366'),(2,'74'),(3,'unas 338')):
    q=g.plots[0].series[0].points[i].data_label.text_frame; q.text=t; q.paragraphs[0].runs[0].font.size=Pt(22)
pie(.6,6.86,'Solo la laguna, el cauce y el río arriba del puente, que visitamos las cuatro veces. Diciembre: ±25 %',12)
# 3
d.lam('El pelícano está En Peligro en el Perú',notas='En Peligro en el Perú según el D.S. 004-2014-MINAGRI; para la UICN está Casi Amenazado. Se vio en tres de los cuatro monitoreos. El 4 de diciembre había uno muerto y, a su lado, otro inmóvil y con un ala caída. No se tocó ningún cadáver y no se sabe la causa.')
x,y,w,h=d.foto(f('pelicano_osmore'),.6,1.45,w=6.9,alt='Pelícano peruano en la laguna'); k=w/1024; ovalo(x+400*k,y+235*k,220*k,140*k)
d.texto(.6,y+h+.12,6.9,.5,'Lo vimos en tres de los cuatro monitoreos',24)
x,y,w,h=d.foto(f('dic4_pelicanos'),7.75,1.45,w=4.95,alt='Un pelícano muerto y otro con un ala caída')
d.texto(7.75,y+h+.12,4.95,1.8,'El 4 de diciembre encontramos uno muerto y otro con un ala caída. No sabemos por qué',24)
d.texto(.6,6.86,9,.35,[['Pelícano peruano, ',('Pelecanus thagus',{'i':True}),'. Categoría: D.S. 004-2014-MINAGRI. Fotos nuestras']],14)
# 4
d.lam('En diciembre vimos menos patos',notas='«Laguna y río» son la laguna, el cauce y el río arriba del puente; el barraje va aparte. En octubre eran 36 patos colorados y 14 gargantillas. En el barraje había 45 más en octubre y ninguno el 4 de diciembre; el 21 no se revisó. Entre octubre y diciembre el tramo entre los puentes fue removido con maquinaria: las fechas coinciden, pero eso no demuestra la causa.')
x,y,w,h=d.foto(f('ave_pato_colorado'),.6,1.5,w=5.0,alt='Patos colorados y un pato gargantilla en el Osmore'); pie(.6,y+h+.04,'Patos colorados y un gargantilla (arriba). Foto nuestra',6)
d.tabla(6.1,1.5,[3.1,1.7,1.85],[['Patos contados','Octubre','Diciembre'],['Laguna y río, mañana','50','unos 13'],['Laguna y río, tarde','1','0'],['Barraje, mañana','45','0']],22,.6)
pie(6.1,3.95,'En las tardes no revisamos el barraje',6)
x,y,w,h=d.foto(f('cauce_oct'),8.95,4.6,w=3.8,rec=(0,0,.12,0),alt='Cauce removido entre los puentes'); pie(8.95,y+h+.02,'Entre los puentes, 27 de octubre',3.6); d.texto(6.1,4.6,2.75,1.9,'Removieron el cauce con maquinaria. No sabemos si por eso hay menos.',22)
# 5
d.lam('Conclusiones',['Registramos 20 especies. Una, el pelícano peruano, está En Peligro en el Perú.','En diciembre contamos más aves, pero más de 8 de cada 10 eran gaviotas o rayadores.','La laguna es un dormidero: el 21 de diciembre había unas 330 aves en la tarde y unas 710 al anochecer.'],(.6,1.4,12.1,2.6),notas='El 4 de diciembre 8 de cada 10 aves eran gaviotas; el 21, casi 9 de cada 10 eran gaviotas o rayadores. Por eso la diversidad (Shannon) bajó de 1,34 y 1,35 en octubre a 0,76 y 1,06. Las fotos son de los dos bancos, a las 18:45 y 18:46.')
for a,n,t in((.6,'mar_noche','Banco del mar: unas 320'),(6.75,'puente_noche','Banco del puente: unas 390')):
    x,y,w,h=d.foto(f(n),a,4.35,w=5.95,alt=t); d.texto(a,y+h+.1,5.95,.45,t,24)
pie(.6,6.86,'La laguna, 21 de diciembre, cerca de las 18:45. Fotos nuestras')
d.guarda(sys.argv[1] if len(sys.argv)>1 else 'deck.pptx')
