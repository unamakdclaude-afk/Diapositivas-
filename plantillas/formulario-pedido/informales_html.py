"""15 estilos informales con composición propia (2026-12-22, pedido de sbx: «más plantillas informales»).
Uso: UNI=unam|ucsg python3 informales_html.py <carpeta_fuentes_fontsource> <carpeta_salida> [clave ...]
Fuentes: npm pack @fontsource/<nombre> (bangers, permanent-marker, kalam, special-elite, shrikhand, press-start-2p, vt323,
old-standard-tt, barlow-condensed, luckiest-guy, courier-prime, archivo-black, nunito-sans, caveat-brush) y descomprimir cada una en su carpeta.
Regla: ningún número gigante; la cifra va del tamaño del texto.
"""
import os, subprocess, sys, tempfile
AQ = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(AQ, "..", ".."))
FU, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]); SOLO = sys.argv[3:]
MED = os.environ.get("UNI", "unam") == "ucsg"
W = REPO + "/proyectos/prueba-monitoreo-agua/material-de-apoyo/fotos-wikimedia/"; M = AQ + "/fotos_medicina/"
A = REPO + "/proyectos/aves-osmore-monitoreo/material-de-apoyo/recortes-aves/"; L = REPO + "/conocimiento/referencias-de-estilo/logos/"
u = lambda p: "file://" + p
if MED:
    LG = [L + "ucsg/logo_UCSG.png", L + "ucsg/logo_facultad_ciencias_salud.png"]
    F = dict(a=M + "tc.jpg", b=M + "rm.jpg", c=M + "eco.jpg", ph=M + "eco.jpg", coli=M + "rm.jpg", lab=M + "eco.jpg", eq=M + "tc.jpg")
    N = ["Tomografía", "Resonancia", "Laboratorio"]; V = ["ventrículos dilatados", "masa en la placa tectal", "estudios complementarios"]
    T = "La hidrocefalia se confirma con imágenes"; TEMA = "hidrocefalia"
    NOTA = "Nota. Ejemplo. Fotos: Vendiš (2022), CC BY-SA 4.0; Jto410 (2013), CC BY-SA 3.0; NIOSH (2003), dominio público."
else:
    LG = [L + "logo_UNAM.png", L + "sello_Ingenieria_Ambiental.png"]
    F = dict(a=W + "portada.jpg", b=W + "sucia.jpg", c=W + "temp.jpg", ph=W + "ph.jpg", coli=W + "coli.jpg", lab=W + "analisis.jpg", eq=W + "muestreo.jpg")
    N = ["Puente", "Desembocadura", "Playa"]; V = ["20 NMP/100 mL, cumple", "3 500 NMP/100 mL, no cumple", "2 400 NMP/100 mL, no cumple"]
    T = "Los coliformes superan el ECA en dos de tres puntos"; TEMA = "coliformes"
    NOTA = "Nota. Datos de ejemplo. Fotos: Erfil (2012), Silwal (2021), W.carter (2021) y otros, Wikimedia Commons, CC BY-SA."
F = {k: u(v) for k, v in F.items()}
S = lambda un, med: med if MED else un          # texto según universidad
def bg(k, pos="50% 50%", extra=""): return f"background:url('{F[k]}') {pos}/cover;{extra}"
def logos(st="", alto=44):
    if MED: alto = min(alto, 42)
    return f"<div class=lg style='{st}'>" + "".join(f"<img src='{u(p)}' style='height:{alto}px'>" for p in LG) + "</div>"
def nota(col="#333", st=""): return f"<div class=nt style='color:{col};{st}'>{NOTA}</div>"
def P(x, y, w, h, st="", inner=""): return f"<div style=\"position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}\">{inner}</div>"
def Tx(x, y, w, fam, size, col, s, st=""): return f"<div style=\"position:absolute;left:{x}px;top:{y}px;width:{w}px;font:{size}px/1.12 '{fam}';color:{col};{st}\">{s}</div>"
E = {}

# 1 Cómic: viñetas inclinadas
def cap(x, y, s, w="auto"): return f"<div style=\"position:absolute;left:{x}px;top:{y}px;width:{w};background:#ffe14d;border:3px solid #111;padding:5px 10px;font:21px/1.15 'Bangers';letter-spacing:.6px;color:#111\">{s}</div>"
pan = "position:absolute;inset:0;"
trama = "<div style='position:absolute;inset:0;background:radial-gradient(#0008 1.1px,transparent 1.5px) 0 0/5px 5px;mix-blend-mode:overlay'></div>"
E["comic"] = ("#fff", "".join([
  f"<div style=\"{pan}clip-path:polygon(16px 16px,560px 16px,500px 300px,16px 300px);{bg('a')}filter:contrast(1.35) saturate(1.7)\">{trama}</div>",
  f"<div style=\"{pan}clip-path:polygon(574px 16px,944px 16px,944px 300px,514px 300px);\"><div style=\"position:absolute;left:510px;top:16px;width:434px;height:284px;{bg('c','60% 60%')}filter:contrast(1.35) saturate(1.7)\">{trama}</div></div>",
  f"<div style=\"{pan}clip-path:polygon(16px 314px,944px 314px,944px 512px,16px 512px)\"><div style=\"position:absolute;left:16px;top:314px;width:928px;height:198px;{bg('b', S('50% 88%','50% 40%'))}filter:contrast(1.4) saturate(1.6)\">{trama}</div></div>",
  "<svg style='position:absolute;inset:0' width=960 height=540 fill=none stroke=#111 stroke-width=5><path d='M16 16H560L500 300H16Z M574 16H944V300H514Z M16 314H944V512H16Z'/></svg>",
  cap(30, 30, S("En el puente, el agua cumple…","Primero, una tomografía…")), cap(530, 250, S("En la playa ya no…","El laboratorio ayuda…")),
  f"<div style=\"position:absolute;left:560px;top:340px;width:330px;background:#fff;border:4px solid #111;border-radius:50%;padding:22px 30px;text-align:center;font:25px/1.1 'Bangers';letter-spacing:.6px\">{S('¡Y en la desembocadura hay 3 500 NMP/100 mL!','¡La resonancia muestra la masa en la placa tectal!')}</div>",
  "<svg style='position:absolute;inset:0' width=960 height=540><path d='M600 452 L540 492 L640 468Z' fill=#fff stroke=#111 stroke-width=4 /><path d='M596 446 L646 470 L640 440Z' fill=#fff /></svg>",
  logos("right:26px;top:26px;border:3px solid #111", 40), nota("#111", "left:18px;bottom:7px")]))

# 2 Fanzine: fotocopia, papel rasgado y máquina de escribir
ras = "clip-path:polygon(0 3%,7% 0,18% 3%,31% 1%,44% 4%,58% 0,73% 3%,88% 1%,100% 4%,98% 22%,100% 41%,97% 60%,100% 79%,98% 97%,84% 100%,69% 97%,52% 100%,37% 97%,21% 100%,8% 97%,0 100%,2% 78%,0 59%,3% 38%,1% 20%)"
bn = "filter:grayscale(1) contrast(1.7) brightness(1.1);"
E["fanzine"] = ("#fff", "".join([
  P(0,0,960,540,"background:#ff4f8b"), P(-20,150,600,410,f"background:#fff;transform:rotate(-3deg);{ras}"),
  P(20,170,520,340,f"transform:rotate(-3deg);{ras};{bg('b',S('50% 85%','50% 40%'))}{bn}"),
  P(560,60,240,190,f"transform:rotate(4deg);{ras};{bg('a')}{bn}"), P(690,250,250,200,f"transform:rotate(-5deg);{ras};{bg('c','60% 60%')}{bn}"),
  Tx(28,26,500,"Archivo Black",35,"#fff",f"<span style='background:#111;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:3px 10px;line-height:1.36'>{T}</span>","line-height:1.36"),
  *[Tx(x,y,w,"Special Elite",19,"#111",f"<span style='background:#fff;box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:3px 8px;line-height:1.55'>{s}</span>",f"transform:rotate({r}deg)") for x,y,w,s,r in
    [(560,258,130,N[0]+": "+V[0],2),(60,440,420,N[1]+": "+V[1],-3),(700,455,250,N[2]+": "+V[2],-2)]],
  logos("right:20px;top:14px;transform:rotate(2deg)",40), nota("#111","left:auto;right:14px;bottom:6px;background:#fff;padding:1px 6px")]))

# 3 Afiche chicha
def chi(s, x, y, size, c1, c2, w=900, st=""): return f"<div style=\"position:absolute;left:{x}px;top:{y}px;width:{w}px;font:{size}px/1.02 'Shrikhand';color:{c1};-webkit-text-stroke:9px #0a0a0a;paint-order:stroke fill;filter:drop-shadow(4px 4px 0 {c2});{st}\">{s}</div>"
E["chicha"] = ("#0a0a0a", "".join([
  "<svg style='position:absolute;inset:0' width=960 height=540>" + "".join(f"<polygon points='480,330 {480+900*__import__('math').cos(a*.2618)},{330+900*__import__('math').sin(a*.2618)} {480+900*__import__('math').cos(a*.2618+.13)},{330+900*__import__('math').sin(a*.2618+.13)}' fill='{['#1b1440','#3a0b33','#06343a'][a%3]}'/>" for a in range(24)) + "</svg>",
  chi(S("Los coliformes","La hidrocefalia"),40,26,58,"#ffe600","#ff1f8f"), chi(S("superan el ECA en dos de tres puntos","se confirma con imágenes"),42,98,32,"#2dfc6a","#0057ff"),
  *[P(40+i*300,170,280,220,f"{bg(k,p)}border:6px solid {c};box-sizing:border-box;transform:rotate({r}deg);filter:saturate(1.5) contrast(1.15)") for i,(k,p,c,r) in enumerate([("a","50% 60%","#19e3ff",-2),("b",S("50% 80%","50% 40%"),"#ff1f8f",1),("c","60% 60%","#ffe600",-1)])],
  *[chi(N[i],44+i*300,396,32,c,"#ff1f8f" if i!=1 else "#0057ff",280) for i,c in enumerate(["#19e3ff","#ffe600","#2dfc6a"])],
  *[Tx(46+i*300,444,270,"Barlow Condensed",25,"#fff",V[i],"font-weight:700") for i in range(3)],
  logos("right:22px;top:20px",46), nota("#ddd")]))

# 4 Periódico de barrio
E["periodico"] = ("#f4f4f2", "".join([
  P(30,14,900,0,"border-top:5px double #111"), Tx(30,24,900,"Old Standard TT",40,"#111",S("El Vocero del Osmore","El Diario de la Sala"),"font-weight:700;text-align:center"),
  P(30,72,900,22,"border-top:1px solid #111;border-bottom:1px solid #111;font:14px/22px 'Old Standard TT';display:flex;justify-content:space-between",f"<span>Edición del curso</span><span>{S('Ilo, Moquegua','Guayaquil')}</span><span>Ejemplar gratuito</span>"),
  Tx(30,106,560,"Old Standard TT",40,"#111",T,"font-weight:700;line-height:1.04"), P(30,202,560,268,bg("b",S("50% 75%","50% 40%"))+"filter:grayscale(1) contrast(1.15)"),
  Tx(30,474,560,"Old Standard TT",16,"#111",S("La desembocadura, el punto con más coliformes: 3 500 NMP/100 mL.","Resonancia sagital T1: la masa está en la placa tectal."),"font-style:italic"),
  P(608,106,0,390,"border-left:1px solid #111"),
  P(626,112,304,128,bg("a","50% 60%")+"filter:grayscale(1) contrast(1.15)"), Tx(626,246,304,"Old Standard TT",23,"#111",S("El puente sí cumple","La tomografía llega primero"),"font-weight:700"),
  Tx(626,274,304,"Old Standard TT",17,"#111",S("Aguas arriba hay 20 NMP/100 mL, lejos del límite de 1 000.","Es rápida y muestra los ventrículos dilatados."),"line-height:1.2"),
  P(626,326,304,96,bg("c","60% 60%")+"filter:grayscale(1) contrast(1.15)"), Tx(626,428,304,"Old Standard TT",23,"#111",S("La playa tampoco se salva","El laboratorio completa"),"font-weight:700"),
  Tx(626,456,304,"Old Standard TT",17,"#111",S("El tercer punto llega a 2 400 NMP/100 mL.","Los estudios complementarios cierran el caso."),"line-height:1.2"),
  logos("left:34px;top:22px;background:none;padding:0",46).replace("</div>","</div>"), nota("#333","left:30px")]))

# 5 Corcho con hilo rojo
pin = lambda x, y, c="#d8232a": f"<svg style='position:absolute;left:{x-9}px;top:{y-9}px' width=22 height=24><circle cx=11 cy=13 r=8 fill='#0005'/><circle cx=9 cy=9 r=8 fill='{c}'/><circle cx=6.5 cy=6.5 r=2.4 fill='#fff9'/></svg>"
def fotop(x,y,w,h,k,p,r,lab): return P(x,y,w,h+44,f"background:#fff;transform:rotate({r}deg);box-shadow:2px 5px 9px #0006",f"<div style=\"position:absolute;left:8px;top:8px;right:8px;height:{h-10}px;{bg(k,p)}\"></div><div style=\"position:absolute;left:10px;right:6px;top:{h+4}px;font:19px/1.05 'Kalam';color:#222\">{lab}</div>")
E["corcho"] = ("#b9834f", "".join([
  P(0,0,960,540,"background:radial-gradient(#8f5f34 1.3px,transparent 1.8px) 0 0/9px 11px,radial-gradient(#d3a06b 1.5px,transparent 2px) 4px 5px/13px 9px,#b9834f;box-shadow:inset 0 0 0 16px #5b3a20,inset 0 0 34px 18px #0005"),
  fotop(50,206,240,180,"a","50% 60%",-4,N[0]+": "+V[0]), fotop(345,176,280,210,"b",S("50% 80%","50% 40%"),2,N[1]+": "+V[1]), fotop(680,216,235,175,"c","60% 60%",-2,N[2]+": "+V[2]),
  "<svg style='position:absolute;inset:0' width=960 height=540 fill=none stroke='#d8232a' stroke-width=3><path d='M165 214 Q325 246 486 184 Q640 250 798 222 M486 184 Q440 160 330 136'/></svg>",
  P(40,40,470,104,"background:#ffe867;transform:rotate(-1.5deg);box-shadow:2px 4px 7px #0005",f"<div style=\"padding:16px 20px;font:700 30px/1.15 'Kalam';color:#222\">{T}</div>"),
  pin(165,214), pin(486,184), pin(798,222), pin(330,136,"#1f6fd1"), logos("right:38px;top:36px;transform:rotate(2deg);box-shadow:2px 4px 7px #0005",48), nota("#111","left:40px;bottom:24px;background:#fff;padding:1px 8px")]))

# 6 Chat del grupo
def bur(x,y,w,s,mio=False,h="",quien=""):
    return f"<div style=\"position:absolute;left:{x}px;top:{y}px;width:{w}px;background:{'#cdeccb' if mio else '#fff'};border-radius:9px;padding:8px 12px;font:18px/1.28 'Nunito Sans';color:#17212b;box-shadow:0 1px 1px #0003\">{f'<b style=color:#a02c7a;font-size:15px>{quien}</b><br>' if quien else ''}{h}{s}</div>"
im = lambda k,h,p="50% 50%": f"<div style=\"height:{h}px;{bg(k,p)};margin:4px 0 6px\"></div>"
E["chat"] = ("#dfe7ee", "".join([
  P(0,0,960,66,"background:#3b4a6b"), Tx(84,10,640,"Nunito Sans",23,"#fff",S("Grupo 4 · Muestreo del río","Grupo 4 · Neurología"),"font-weight:700"), Tx(84,40,600,"Nunito Sans",14,"#cfd8ea","Ana, Luis, Marco, tú"),
  P(24,10,46,46,f"border-radius:50%;{bg('eq',S('50% 40%','40% 50%'))}"),
  bur(26,84,330,S("Puente: 20 NMP/100 mL. Todo bien","TC: los ventrículos están dilatados"),h=im("a",120,"50% 60%"),quien="Ana"),
  bur(26,300,330,S("Playa: 2 400. Tampoco cumple","Laboratorio: falta el complementario"),h=im("c",110,"60% 60%"),quien="Luis"),
  bur(400,84,534,S("Desembocadura: 3 500. Miren la basura de la orilla","RM sagital: la masa está en la placa tectal"),True,h=im("b",236,S("50% 85%","50% 38%"))),
  bur(400,398,300,S("¿Y cuál es el límite?","¿Entonces ya se confirma?"),quien="Marco"),
  bur(560,466,374,S("1 000 para riego. <b>Dos no cumplen</b>","<b>Sí, la hidrocefalia se confirma con imágenes</b>"),True).replace("font:18px/1.28","font:17px/1.22"),
  logos("right:20px;top:9px;padding:3px 8px",40), nota("#445","left:26px")]))

# 7 Álbum de figuritas
def fig(x,y,k,p,n,nom,val,c,r=0): return P(x,y,206,250,f"background:#fff;transform:rotate({r}deg);box-shadow:0 2px 5px #0005",f"<div style=\"position:absolute;inset:7px 7px 62px;{bg(k,p)}\"></div><div style=\"position:absolute;left:7px;right:7px;bottom:7px;height:55px;background:{c};color:#fff;font:700 21px/1.05 'Barlow Condensed';padding:5px 8px;box-sizing:border-box\">{n} · {nom}<br><span style='font-weight:400;font-size:18px'>{val}</span></div>")
E["album"] = ("#0d8a5f", "".join([
  P(0,0,960,540,"background:linear-gradient(115deg,#0d8a5f 0 38%,#13a06f 38% 62%,#0d8a5f 62%)"), P(0,0,960,96,"background:#f4d11b"),
  Tx(30,S(16,30),S(720,690),"Luckiest Guy",S(33,30),"#0b3d2c",T,"line-height:1.0"),
  fig(34,122,"a","50% 60%",1,N[0],S("20 NMP · cumple",V[0]),"#1f5fbf",-1), fig(264,132,"b",S("50% 82%","50% 40%"),2,N[1],S("3 500 NMP · no cumple",V[1]),"#c4262e",1.5), fig(494,120,"c","60% 60%",3,N[2],S("2 400 NMP · no cumple",V[2]),"#c4262e",-1),
  P(724,126,202,246,"border:3px dashed #fff;box-sizing:border-box",f"<div style=\"padding:62px 14px;text-align:center;font:700 24px/1.15 'Barlow Condensed';color:#fff\">4 · {S('Nacimiento del río','Fondo de ojo')}<br><span style='font-weight:400'>{S('falta medir','falta pedir')}</span></div>"),
  Tx(34,408,890,"Barlow Condensed",28,"#fff",S("Página 1: puntos de muestreo. El límite para riego es 1 000 NMP/100 mL.","Página 1: estudios del caso. Cada figurita es un examen y lo que mostró."),"font-weight:700"),
  *[P(34+i*46,456,36,44,f"background:{'#f4d11b' if i<3 else 'none'};border:2px solid #f4d11b;box-sizing:border-box;font:700 22px/40px 'Barlow Condensed';text-align:center;color:{'#0b3d2c' if i<3 else '#f4d11b'}",str(i+1)) for i in range(4)],
  Tx(232,464,400,"Barlow Condensed",23,"#fff","3 de 4 pegadas"), logos("right:22px;top:20px",50), nota("#fff","left:34px;bottom:8px")]))

# 8 Videojuego retro
px = "image-rendering:pixelated;"
barra = lambda x,y,n,c: "".join(P(x+i*17,y,14,16,f"background:{c if i<n else '#2b2f55'}") for i in range(10))
E["videojuego"] = ("#12142b", "".join([
  P(0,0,960,540,"background:repeating-linear-gradient(0deg,#0000 0 3px,#0003 3px 4px),#12142b"),
  Tx(34,30,690,"Press Start 2P",S(22,20),"#ffd93d",T,"line-height:1.5"),
  *["<img class=px data-w=56 src='%s' data-p='%s' style='position:absolute;left:%dpx;top:112px;width:280px;height:200px;%sborder:5px solid %s;box-sizing:border-box'>"%(F[k],p,34+i*306,px,c) for i,(k,p,c) in enumerate([("a","","#4ade80"),("b","","#ff5470" if not MED else "#4ade80"),("c","","#ff5470" if not MED else "#4ade80")])],
  *[Tx(34+i*306,328,290,"Press Start 2P",13,"#fff",f"NIVEL {i+1}<br>{N[i]}","line-height:1.7") for i in range(3)],
  *([barra(34+i*306,382,[1,10,7][i],["#4ade80","#ff5470","#ff5470"][i]) for i in range(3)] if not MED else []),
  *[Tx(34+i*306,S(410,386),284,"VT323",26,["#4ade80","#ff8fa3" if not MED else "#4ade80","#ff8fa3" if not MED else "#4ade80"][i],V[i]) for i in range(3)],
  Tx(34,470,700,"VT323",27,"#9fb4ff",S("&gt; La barra se llena de coliformes. Límite del nivel: 1 000","&gt; Misión: encontrar qué bloquea el líquido"),""),
  logos("right:28px;top:26px",46), nota("#9aa","left:34px;bottom:8px")]))

# 9 Cartel de mercado (cartulina fosforescente y plumón)
est = "polygon(50% 0,58% 12%,70% 4%,73% 18%,87% 14%,85% 28%,98% 31%,90% 43%,100% 52%,89% 60%,96% 73%,82% 74%,82% 89%,69% 83%,62% 97%,51% 87%,39% 98%,33% 84%,19% 89%,19% 75%,4% 73%,12% 60%,0 51%,11% 42%,3% 29%,17% 27%,15% 13%,28% 17%,33% 3%,43% 12%)"
E["mercado"] = ("#2c6e9b", "".join([
  P(0,0,960,540,"background:repeating-linear-gradient(90deg,#2474a8 0 60px,#f3f6f8 60px 120px)"), P(0,150,960,390,"background:#6e4a2c"), P(0,150,960,12,"background:#4b301b"),
  P(26,18,640,112,"background:#f6ff3d;transform:rotate(-1deg);box-shadow:2px 4px 6px #0005",f"<div style=\"padding:15px 20px;font:32px/1.18 'Permanent Marker';color:#d5141e\">{T}</div>"),
  *[P(30+i*306,182,288,190,bg(k,p)+"border:5px solid #d9b98e;box-sizing:border-box") for i,(k,p) in enumerate([("a","50% 60%"),("b",S("50% 85%","50% 40%")),("c","60% 60%")])],
  *[P(44+i*306,352,262,136,f"background:{c};transform:rotate({r}deg);box-shadow:2px 4px 6px #0006",f"<div style=\"padding:14px 16px;font:25px/1.12 'Permanent Marker';color:#111\">{N[i]}<div style=\"font-size:20px;color:#1a2fb0;margin-top:6px\">{V[i]}</div></div>") for i,(c,r) in enumerate([("#7dff5a",-3),("#ff7ac3",2),("#ffa63d",-1)])],
  logos("right:26px;top:32px",60), nota("#fff","left:30px;bottom:8px")]))

# 10 Letrero de combi: la ruta y sus paraderos
E["combi"] = ("#ffffff", "".join([
  P(0,0,960,118,"background:#e4002b"), P(0,118,960,10,"background:#ffd100"), P(0,128,960,10,"background:#0a7d3c"),
  Tx(34,S(20,38),S(700,670),"Luckiest Guy",S(37,32),"#fff",S("Ruta del río: Puente – Desembocadura – Playa","Ruta del caso: TC – RM – Laboratorio"),"line-height:1.08"),
  P(0,330,960,16,"background:#e4002b"), *[P(150+i*306,316,44,44,"background:#fff;border:9px solid #e4002b;border-radius:50%;box-sizing:border-box") for i in range(3)],
  *[P(40+i*306,160,268,146,bg(k,p)) for i,(k,p) in enumerate([("a","50% 60%"),("b",S("50% 85%","50% 40%")),("c","60% 60%")])],
  *[Tx(40+i*306,370,268,"Barlow Condensed",32,"#111",N[i],"font-weight:700;text-align:center;text-transform:uppercase") for i in range(3)],
  *[Tx(30+i*306,408,288,"Barlow Condensed",24,["#0a7d3c",S("#e4002b","#0a7d3c"),S("#e4002b","#0a7d3c")][i],V[i],"font-weight:700;text-align:center") for i in range(3)],
  P(0,462,960,42,"background:#ffd100",f"<div style=\"font:700 25px/42px 'Barlow Condensed';padding-left:40px;color:#111\">{S('Paradero final: dos de tres puntos superan el ECA de riego (1 000).','Paradero final: la hidrocefalia se confirma con imágenes.')}</div>"),
  logos("right:26px;top:26px",62), nota("#333","left:40px;bottom:12px")]))

# 11 Foto rayada con plumón
E["plumon"] = ("#111", "".join([
  P(0,0,960,540,S(bg("b","50% 78%")+"filter:brightness(.72) contrast(1.1)","background:#000")), ("" if not MED else P(330,0,630,540,f"background:url('{F['b']}') 50% 42%/600px no-repeat #000")),
  Tx(34,30,S(640,330),"Permanent Marker",S(37,34),"#fff",T,"line-height:1.15"),
  S("""<svg style='position:absolute;inset:0' width=960 height=540 fill=none stroke-linecap=round stroke-linejoin=round><path d='M452 402 C470 330 680 316 716 384 C744 452 660 492 566 488 C470 484 436 448 462 380' stroke='#ffe600' stroke-width='7'/><path d='M250 330 C320 330 380 350 432 390 M432 390 L404 386 M432 390 L420 364' stroke='#ffe600' stroke-width='6'/><path d='M800 250 C780 300 750 336 722 362 M722 362 L748 354 M722 362 L728 336' stroke='#4df3ff' stroke-width='6'/></svg>""",
    """<svg style='position:absolute;inset:0' width=960 height=540 fill=none stroke-linecap=round><path d='M648 236 C646 196 724 190 727 232 C728 274 652 276 648 240 C648 226 654 212 666 202' stroke='#ffe600' stroke-width='6'/><path d='M310 318 C420 330 560 300 638 252 M638 252 L610 256 M638 252 L626 278' stroke='#ffe600' stroke-width='6'/><path d='M856 372 C850 340 826 306 786 282 M786 282 L814 284 M786 282 L798 308' stroke='#4df3ff' stroke-width='6'/></svg>"""),
  Tx(34,S(270,290),S(230,290),"Permanent Marker",25,"#ffe600",S("Basura de la orilla: aquí salió 3 500 NMP/100 mL","Aquí está la masa: placa tectal"),"line-height:1.15"),
  Tx(S(700,770),S(190,382),S(230,180),"Permanent Marker",25,"#4df3ff",S("En el puente eran solo 20","Cerebelo, como referencia"),"line-height:1.15"),
  logos("right:22px;top:20px",46), nota("#eee","left:34px")]))

# 12 Póster de película
E["pelicula"] = ("#000", "".join([
  P(0,0,960,540,bg("a",S("50% 60%","50% 40%"))+S("filter:saturate(.45) sepia(.2) hue-rotate(150deg) brightness(.75) contrast(1.2)","filter:saturate(.7) brightness(.6) contrast(1.2)")), P(0,0,960,540,"background:linear-gradient(#0000 35%,#000d 82%)"),
  P(0,0,960,34,"background:#000"), Tx(0,300,960,"Barlow Condensed",24,"#ffce54",S("En tres puntos de un río…","En un hospital, tres estudios…"),"text-align:center;font-weight:700;letter-spacing:1px"),
  Tx(130,332,700,"Barlow Condensed",44,"#fff",T,"text-align:center;font-weight:700;text-transform:uppercase;line-height:1.05"),
  Tx(40,440,880,"Barlow Condensed",22,"#e9e9e9","&nbsp;&nbsp;·&nbsp;&nbsp;".join(f"{N[i]}: {V[i].replace(' NMP/100 mL','')}" for i in range(3)),"text-align:center"),
  *([] if MED else [Tx(100,468,760,"Barlow Condensed",18,"#bbb","Coliformes en NMP/100 mL. Límite para riego: 1 000","text-align:center")]),
  logos("right:24px;top:48px",46), nota("#ccc","left:0;right:0;text-align:center")]))

# 13 VHS
E["vhs"] = ("#1a1440", "".join([
  P(0,0,960,540,"background:linear-gradient(#2a0f5c,#7a1f7e 60%,#ff5e7a)"),
  P(34,96,540,390,bg("b",S("50% 80%","50% 40%"))+"filter:saturate(1.3) contrast(1.05)"), P(34,96,540,390,"background:repeating-linear-gradient(0deg,#0000 0 2px,#0004 2px 4px),linear-gradient(90deg,#f0f2,#0ff2)"), P(34,356,540,7,"background:#fff6"), P(34,366,540,3,"background:#0ff7"),
  Tx(52,106,300,"VT323",32,"#fff","PLAY ▶","text-shadow:2px 0 #f0f,-2px 0 #0ff"), Tx(400,444,170,"VT323",30,"#fff",S("PUNTO 2","CORTE 10/19"),"text-shadow:2px 0 #f0f,-2px 0 #0ff"),
  Tx(34,S(34,24),780,"VT323",S(35,41),"#fff",T,"text-shadow:3px 0 #ff2fa0,-3px 0 #19e3ff;line-height:.95" if not MED else "text-shadow:3px 0 #ff2fa0,-3px 0 #19e3ff"),
  *[P(600,112+i*126,326,112,"background:#120b30;border-left:10px solid "+c,f"<div style=\"position:absolute;left:12px;top:10px;width:110px;height:92px;{bg(k,p)}\"></div><div style=\"position:absolute;left:134px;top:12px;right:8px;font:27px/1 'VT323';color:{c}\">{N[i]}<div style='color:#fff;font-size:23px;margin-top:5px'>{V[i]}</div></div>") for i,(c,k,p) in enumerate([("#19e3ff","a","50% 60%"),("#ff5fb0","b",S("50% 85%","50% 40%")),("#ffd93d","c","60% 60%")])],
  logos("right:30px;top:20px",46), nota("#fff","left:34px")]))

# 14 Meme de dos cuadros
E["meme"] = ("#fff", "".join([
  P(0,0,480,228,bg("a","50% 60%")), P(0,232,480,256,bg("b",S("50% 85%","50% 38%"))), P(0,228,960,4,"background:#111"), P(480,0,4,488,"background:#111"),
  Tx(512,84,420,"Archivo Black",30,"#111",S("El río visto desde el puente: 20 NMP/100 mL","La tomografía: “los ventrículos están dilatados”"),"line-height:1.2"),
  Tx(512,284,420,"Archivo Black",30,"#111",S("El mismo río en la desembocadura: 3 500 NMP/100 mL","La resonancia: “y esta es la masa que los tapa”"),"line-height:1.2"),
  P(0,488,960,52,"background:#111",f"<div style=\"font:19px/30px 'Nunito Sans';color:#fff;padding:2px 20px\">{T}{S('. El límite para riego es 1 000.','.')}</div>"),
  logos("right:18px;top:12px",46), nota("#ccc","left:20px;bottom:4px")]))

# 15 Stickers
stk = "filter:drop-shadow(3px 0 0 #fff) drop-shadow(-3px 0 0 #fff) drop-shadow(0 3px 0 #fff) drop-shadow(0 -3px 0 #fff) drop-shadow(2px 5px 3px #0005);"
def rec(x,y,w,h,k,p,clip,r): return f"<div style='position:absolute;left:{x}px;top:{y}px;{stk}transform:rotate({r}deg)'><div style=\"width:{w}px;height:{h}px;{bg(k,p)}clip-path:{clip}\"></div></div>"
cab = "polygon(30% 6%,52% 3%,74% 9%,86% 24%,89% 45%,82% 62%,80% 98%,45% 98%,38% 86%,17% 82%,13% 66%,8% 58%,14% 44%,14% 24%)"
E["stickers"] = ("#5b2bd9", "".join([
  Tx(40,34,620,"Archivo Black",38,"#fff",T,"line-height:1.1"),
  rec(S(50,40),S(190,170),S(250,290),S(250,300),S("eq","b"),S("50% 38%","50% 50%"),S("polygon(5% 16%,40% 3%,93% 8%,97% 58%,84% 95%,12% 90%)",cab),S(-5,-8)),
  rec(350,190,250,250,S("coli","a"),S("50% 45%","50% 45%"),S("circle(49%)","polygon(4% 10%,60% 4%,96% 40%,97% 84%,60% 96%,8% 86%)"),4),
  (P(640,130,290,210,f"background:url('{u(A)}pelicano.png') center/contain no-repeat;transform:rotate(3deg)") if not MED else rec(660,190,250,210,"c","50% 60%","polygon(3% 12%,40% 6%,97% 14%,96% 90%,10% 95%)",-5)),
  *[Tx(x,y,w,"Archivo Black",20,"#111",f"<span style='background:{c};box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:4px 10px;line-height:1.6'>{s}</span>",f"transform:rotate({r}deg);line-height:1.6") for x,y,w,s,c,r in S(
     [(50,462,290,"Puente: 20, cumple","#b8ff3d",-2),(345,446,300,"Desembocadura: 3 500, no cumple","#ffd400",2),(664,356,270,"Playa: 2 400, no cumple","#ff8ad0",-2)],
     [(40,470,280,"RM: placa tectal","#b8ff3d",-2),(350,442,290,"TC: ventrículos dilatados","#ffd400",2),(670,420,270,"Laboratorio: complementarios","#ff8ad0",-2)])],
  logos("right:26px;top:26px",56), nota("#fff","left:40px;bottom:6px")]))

fams = {"Bangers":("bangers",400),"Permanent Marker":("permanent-marker",400),"Kalam":("kalam",400),"Kalam ":("kalam",700),"Special Elite":("special-elite",400),"Shrikhand":("shrikhand",400),
  "Press Start 2P":("press-start-2p",400),"VT323":("vt323",400),"Old Standard TT":("old-standard-tt",400),"Old Standard TT ":("old-standard-tt",700),"Barlow Condensed":("barlow-condensed",400),"Barlow Condensed ":("barlow-condensed",700),
  "Luckiest Guy":("luckiest-guy",400),"Archivo Black":("archivo-black",400),"Nunito Sans":("nunito-sans",400),"Nunito Sans ":("nunito-sans",700)}
ff = "".join(f"@font-face{{font-family:'{n.strip()}';font-weight:{w};src:url('{u(FU)}/{d}/files/{d}-latin-{w}-normal.woff2')}}" for n,(d,w) in fams.items())
html = f"<meta charset=utf-8><style>{ff}*{{box-sizing:border-box}}body{{margin:0}}section{{position:relative;width:960px;height:540px;overflow:hidden}}.lg{{position:absolute;background:#fff;padding:5px 10px;display:flex;gap:12px;align-items:center}}.nt{{position:absolute;left:34px;bottom:10px;font:12px/1.3 'DejaVu Sans'}}</style>" + "".join(f"<section id={k} style='background:{b}'>{h}</section>" for k,(b,h) in E.items() if not SOLO or k in SOLO)
tmp = tempfile.mkdtemp(); open(tmp + "/i.html", "w").write(html); os.makedirs(OUT, exist_ok=True)
open(tmp + "/s.js", "w").write("""const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:960,height:540}});
await p.goto('file://%s/i.html');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(async()=>{for(const i of document.querySelectorAll('img.px')){await i.decode();const w=56,h=40,c=document.createElement('canvas');c.width=w;c.height=h;const r=Math.max(w/i.naturalWidth,h/i.naturalHeight),a=i.naturalWidth*r,d=i.naturalHeight*r;c.getContext('2d').drawImage(i,(w-a)/2,(h-d)*.75,a,d);c.style.cssText=i.style.cssText;i.replaceWith(c)}});
for(const s of await p.$$('section'))await s.screenshot({path:'%s/estilo_'+await s.getAttribute('id')+'.jpg',type:'jpeg',quality:88});await b.close()})()""" % (tmp, OUT))
subprocess.run(["node", tmp + "/s.js"], check=True, env={**os.environ, "NODE_PATH": subprocess.check_output(["npm", "root", "-g"], text=True).strip()})
print(len(E), "estilos,", "UCSG" if MED else "UNAM")
