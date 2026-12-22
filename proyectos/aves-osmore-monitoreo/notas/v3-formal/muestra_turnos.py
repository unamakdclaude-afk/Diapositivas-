import sys; exec(open('base.py').read())
N="141414"; G="5B5B5B"; TI="Bricolage Grotesque"; AM="FFC61A"; TU="19C9B5"; LI="A8E01E"; FU="F0287F"
_tx=tx
def tt(s,x,y,w,t,z,col=N):
    q=_tx(s,x,y,w,t,z,col,TI,ls=.92)
    for p in q.text_frame.paragraphs:
        for r in p.runs: r.font.bold=True
def cab(s,n,t,sub,col):
    rect(s,0,0,1.5,1.5,col); tx(s,0,.2,1.5,str(n),76,N,SH,al="c"); tt(s,1.8,.2,9.5,t,36); tx(s,1.82,.93,9.6,sub,20,G); logo(s)
# T1
s=nueva("FFFFFF"); foto(s,"cuad_oct",6.55,1.5,6.783,6.0,.5,.45); cab(s,1,"Mañana del 12 y 13 de octubre","De 06:00 a 09:00 h. Se cubrieron las seis zonas.",AM)
D=[("dominicana","Gaviotas",125),("pato","Patos",95),("gallineta1","Gallinetas y gallareta",43),("garza","Garzas y huaco",13),("cormoran","Cormoranes",12),("pelicano","Pelícano peruano",1),("zarapito","Otras cinco especies",5)]
for i,(a,n,v) in enumerate(D):
    y=1.72+i*.62; cabe(s,a,.95,y+.55,.95,.56); tx(s,1.6,y+.12,2.6,n,19,N); rect(s,4.15,y+.1,max(.05,1.5*v/125),.36,AM); tx(s,4.15+max(.05,1.5*v/125)+.1,y+.08,.8,str(v),20,N)
tx(s,.6,6.12,3,"294",64,N,SH); tx(s,2.75,6.28,3.6,["aves de 18 especies,","repartidas en seis zonas"],20,N)
tx(s,6.55,7.12,6.55,"La laguna, 12 de octubre. Foto propia.",13,B,al="r")
# T2
s=nueva("FFFFFF"); foto(s,"garzas_cuadricula_oct",0,1.5,W,4.15,.5,.42); cab(s,2,"Tarde del 27 de octubre","De 16:00 a 18:00 h. Cuatro zonas: sin barraje ni muro.",TU); rect(s,0,5.65,W,1.85,TU)
tx(s,.6,5.8,3,"83",80,N,SH); tx(s,.62,6.95,3,"aves; más garzas",20,N)
for i,(a,n,v) in enumerate([("garza","Garzas y huaco",33),("gallineta1","Gallinetas y gallareta",27),("belcher","Gaviotas",19),("cormoran","Cormoranes",2),("pato","Pato colorado",1),("zarapito","Zarapito",1)]):
    x=3.5+i*1.64; cabe(s,a,x+.42,6.75,.82,.82); tx(s,x+.92,6.0,.8,str(v),30,N,SH); tx(s,x+.0,6.85,1.6,n,15,N)
rect(s,8.75,5.3,4.6,.35,N); tx(s,8.85,5.36,4.3,"Garzas níveas en la boca del cauce. Foto propia.",13,B,al="r")
# T3
s=nueva("FFFFFF"); cab(s,3,"Mañana del 4 de diciembre","Hora no registrada. Cuatro zonas: sin playa ni muro.",LI); rect(s,9.35,1.5,3.99,6.0,LI)
for j,(a,n,v,k) in enumerate([("gallineta1","Gallinetas y gallaretas*","~143",14),("dominicana","Gaviotas","~130",13)]):
    y=1.75+j*1.75; tx(s,.6,y+.02,2.2,v,46,N,SH); tx(s,.62,y+.85,2.1,n,18,N)
    for i in range(k): cabe(s,a,3.35+(i%7)*.8,y+.72+(i//7)*.75,.72,.66)
for i,(a,n,v) in enumerate([("garza","Garzas y huaco",15),("pato","Patos",13),("cormoran","Cormoranes",5),("pelicano","Pelícanos",2)]):
    x=.6+i*2.15; cabe(s,a,x+.45,6.2,.95,.9); tx(s,x+1.05,5.45,1,str(v),34,N,SH); tx(s,x,6.28,2.1,n,17,N)
tx(s,.6,6.78,8.6,["Un dibujo de las filas grandes = 10 aves. *Se contaron de lejos:","parte pudo ser rayador negro. Falta revisar esas fotos."],14,G)
tx(s,9.7,1.7,3.4,"~308",64,N,SH); tx(s,9.72,2.75,3.4,"aves, casi todas en la laguna",20,N)
for i,(v,t) in enumerate([("4",["aves muertas, una de","ellas un pelícano"]),("1",["pelícano enfermo"]),("5",["perros sueltos en","el barraje"])]): tx(s,9.7,3.75+i*1.12,.7,v,48,N,SH); tx(s,10.5,3.87+i*1.12+(.12 if len(t)==1 else 0),2.7,t,19,N)
# T4
s=nueva("FFFFFF"); foto(s,"puente_tarde",0,1.5,W,2.9,.0,.25); cab(s,4,"Tarde y anochecer del 21 de diciembre","De 16:30 a 17:00 y de 18:30 a 19:00 h. Cuatro zonas: sin barraje ni muro.",FU)
tx(s,.6,4.6,3,"~338",60,N,SH); tx(s,.62,5.55,2.6,["aves por la tarde,","97 % en la laguna"],19,N)
for i,(a,n,v) in enumerate([("dominicana","Gaviotas","~190"),("rayador","Rayador negro","~110"),("cormoran","Cormoranes","~20"),("garza","Garzas","~10"),("gallineta1","Gallinetas","~7"),("pelicano","Pelícano","1")]):
    x=3.35+(i%3)*1.95; y=4.5+(i//3)*1.28; cabe(s,a,x+.42,y+.85,.85,.8); tx(s,x+.92,y+.12,1.1,v,25,N,SH); tx(s,x,y+.9,1.9,n,16,N)
rect(s,9.35,4.4,3.99,3.1,N); foto(s,"mar_noche",9.35,4.4,3.99,1.0,.3,.3); tx(s,9.65,5.45,3.6,"~710",62,FU,SH); tx(s,9.67,6.42,3.5,["aves posadas en la laguna","al anochecer: es un dormidero"],18,B)
tx(s,.6,7.14,8.6,"Banco del puente, por la tarde. Conteos con ±25 %. Fotos propias; rayador: B. Dupont, CC BY-SA 2.0.",13,G)
prs.save("m.pptx")
