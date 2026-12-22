"""Deck «¿Por qué monitorear el agua?» v3 (5 diapositivas): un solo caso real, el río Coralaque (Moquegua).
Uso: python3 generador_agua_v3.py salida.pptx
Fuentes: ANA (2026), Informe Técnico 0071-2026; ANA (2024), Tabla 28; CENEPRED (2025); Defensoría del Pueblo (2025).
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "plantillas", "generador-pptx"))
import deck_base as D
from deck_base import text, rect, foto, hline, notes, rgb, PP_ALIGN, MSO_ANCHOR
from paleta import TITULO, TEXTO, SECUNDARIO, ACENTO
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.util import Inches, Pt

D.iniciar(fotos=os.path.join(AQUI, "..", "material-de-apoyo", "caso-coralaque"), tmp="/tmp/recortes_agua_v3")
D.T["b"] = dict(D.T["inst"], bg="#FFFFFF")
W = 13.333
V, B = dict(bold=True, color=ACENTO), dict(bold=True, color=TITULO)
def nueva(): return D.nueva("b", motivo_pie=False)[0]
def credito(s, t, x=0.55, y=7.08, w=11.7): text(s, x, y, w, 0.3, t, size=12, color=SECUNDARIO)
def titulo(s, t, x=0.55, y=1.14, w=12.2, size=34): text(s, x, y, w, 0.65, t, size=size, bold=True, color=TITULO, line=0.95)

# ---------- 1. El río amarillo ----------
s = nueva()
foto(s, "rio_amarillo_coralaque.jpg", 4.75, 0.96, W - 4.75, 5.95, focus=(0.36, 0.5))
text(s, 0.55, 1.35, 4.0, 2.2, ["¿Por qué", "monitorear", "el agua?"], size=42, bold=True, color=TITULO, line=0.95)
text(s, 0.55, 3.85, 3.9, 2.4, ["En abril de 2026 el río Coralaque bajó amarillo.", [("¿Qué tiene y de dónde viene?", B)]], size=24, line=1.05)
credito(s, "Río Coralaque, Moquegua, 30/04/2026. Foto: Autoridad Nacional del Agua (ANA, 2026).")
notes(s, """Mostrar la foto y callar unos segundos. Es el río Coralaque, en Moquegua, el 30 de abril de 2026. Es la foto del informe oficial, sin cambios de color.
Hubo denuncias públicas y la ANA salió a medir en seis puntos, del 29 de abril al 1 de mayo.
Mirando el río nadie puede decir qué tiene ni de dónde viene. Las dos respuestas salen del monitoreo, y son las dos diapositivas que siguen.
Fuente: Autoridad Nacional del Agua. (2026). Informe Técnico N.° 0071-2026-ANA-AAA.CO-ALA.TAT: Monitoreo de emergencia de calidad de agua superficial (foto 9).""")

# ---------- 2. Qué tiene ----------
s = nueva()
titulo(s, "¿Qué tiene? Se mide en el mismo lugar")
y0, rh, xi, wi = 2.25, 0.85, 0.55, 4.0
xc = (4.95, 7.55, 9.35, 11.3)
Y2 = lambda k: y0 + k * rh
foto(s, "pantalla_coralaque.jpg", xi, y0, wi, 3 * rh - 0.05, focus=(0, 0.5))
foto(s, "turbidez_coralaque.jpg", xi, Y2(3) + 0.02, wi, rh - 0.07)
foto(s, "agua_coralaque.jpg", xi, Y2(4) + 0.02, wi, rh - 0.05)
e = max(wi / 243, (3 * rh - 0.05) / 160)  # escala de la pantalla: recorte de 243 x 160 px
dy = (160 * e - (3 * rh - 0.05)) / 2
for k, (bx, by, bw, bh) in enumerate(((14, 19, 110, 24), (14, 78, 74, 24), (14, 116, 119, 24))):
    ya = y0 + by * e - dy
    q = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(xi + bx * e), Inches(ya), Inches(bw * e), Inches(bh * e))
    q.fill.background(); q.line.color.rgb = rgb("#1E1E1E"); q.line.width = Pt(2.25); D.sin_sombra(q)
filas = [("Oxígeno disuelto", "7,52 mg/L", "mínimo 4", "Cumple"), ("pH", "3,37", "6,5 a 8,5", "No cumple"), ("Conductividad", "1 218 µS/cm", "máximo 2 500", "Cumple"),
         ("Turbidez", "285 NTU", "no fijado", "—"), ("Hierro (laboratorio)", "36,8 mg/L", "máximo 5", "No cumple")]
for x, h in zip(xc[1:], ("Medido", "Límite, riego", "Resultado")): text(s, x, 1.84, 1.9, 0.35, h, size=18, color=SECUNDARIO)
for k, f in enumerate(filas):
    for j, v in enumerate(f):
        text(s, xc[j], Y2(k), (2.5, 1.9, 1.7, 1.5)[j], rh, v, size=20, bold=j in (1, 3), color=ACENTO if v == "Cumple" else TITULO, anchor=MSO_ANCHOR.MIDDLE)
for k in range(6): hline(s, xc[0], Y2(k), 12.78 - xc[0], "#1E1E1E" if k in (0, 5) else "#C9CCC4", 1.75 if k in (0, 5) else 0.75)
text(s, 0.55, 6.6, 12.2, 0.4, [[("Es agua ácida con hierro: ", B), "7 veces el límite. Según la ANA, el hierro explica el color."]], size=20)
credito(s, "Río Coralaque, 30/04/2026. Fotos y datos: ANA (2026). Límite: ECA agua, categoría 3-D1, D.S. 004-2017-MINAM.")
notes(s, """Son las lecturas reales del mismo río Coralaque de la foto anterior.
La primera foto es la pantalla del multiparámetro: con un solo equipo se lee oxígeno 7.52 mg/L, pH 3.373 y conductividad 1218 µS/cm. La segunda es el turbidímetro: 285 NTU.
El hierro no se lee en campo: se toma la muestra, se conserva y va a un laboratorio acreditado. Salió 36,75 mg/L y el límite es 5: 7 veces. La tercera foto es el agua del Coralaque ese día.
Se compara con el Estándar de Calidad Ambiental (ECA), categoría 3, subcategoría D1, riego de vegetales. Esa categoría no fija un límite de turbidez.
Vale la pena decirlo: el oxígeno y la conductividad cumplen. Con dos parámetros no bastaba; por eso se miden varios.
Coliformes: en este monitoreo no se midieron, porque la emergencia era por el color y los metales.
Fuente: ANA (2026), Tabla 10 y fotos 10, 11 y 12.""")

# ---------- 3. De dónde viene ----------
s = nueva()
titulo(s, "¿De dónde viene? De la parte alta")
est = [("h1_margaritani.jpg", (0.35, 0.5), "Margaritani", 401.4, "401"), ("h2_titire.jpg", (0.4, 0.5), "Titire", 196.8, "197"), ("h3_coralaque.jpg", (0.8, 0.5), "Coralaque", 36.75, "37"),
       ("h4_tambo3.jpg", (0.4, 0.2), "Tambo,\nMatalaque", 5.30, "5,3"), ("h5_tambo4.jpg", (0.4, 0.3), "Tambo,\nQuinistaquillas", 5.66, "5,7"), ("h6_tambo6.jpg", (0.3, 0.6), "Tambo,\nCocachacra", 9.24, "9,2")]
fw, yb = W / 6, 6.3
for i, (f, fo, n, v, t) in enumerate(est):
    x = i * fw
    foto(s, f, x + (0.03 if i else 0), 1.9, fw - (0.03 if i else 0), 1.75, focus=fo)
    text(s, x + 0.05, 3.7, fw - 0.1, 0.6, n.split("\n"), size=16, line=0.95, color=TITULO, align=PP_ALIGN.CENTER)
    h = v / 401.4 * 1.72
    rect(s, x + fw / 2 - 0.55, yb - h, 1.1, h, "#4A4F55")
    text(s, x + 0.05, yb - h - 0.44, fw - 0.1, 0.4, t + (" mg/L" if i == 0 else ""), size=22, bold=True, color=TITULO, align=PP_ALIGN.CENTER)
hline(s, 0, yb, W, "#1E1E1E", 1.25)
text(s, 6.9, 4.62, 6.0, 0.75, ["Hierro en el agua, río abajo", "Límite para riego: 5 mg/L"], size=18, color=SECUNDARIO, align=PP_ALIGN.RIGHT, line=1.0)
text(s, 0.55, 6.45, 12.2, 0.5, [[("El máximo está aguas abajo de la mina Florencia Tucari. ", B), "En 2023 el agua ya era ácida aguas arriba."]], size=20)
credito(s, "Muestreo del 29/04 al 01/05/2026. Fotos y datos: ANA (2024, 2026). Límite: ECA 3-D1, D.S. 004-2017-MINAM.")
notes(s, """De izquierda a derecha es río abajo, desde la cabecera hasta cerca de la costa. Las distancias no están a escala.
Un solo punto no dice de dónde viene el problema; seis puntos, sí. El hierro baja de 401 a 5 mg/L entre el Margaritani y Matalaque, así que el aporte está arriba, en la cuenca del Coralaque. Eso concluye la ANA: la coloración «estaría asociada principalmente al transporte de hierro desde la cuenca Coralaque».
Si preguntan por la culpa: la OEFA determinó en 2020 una relación causa-efecto con la unidad minera Florencia Tucari (tajo, desmonte y lodos). La ANA también reporta mineralización natural y aguas termales: en 2023 ya midió agua ácida (pH 3,15) aguas arriba de la mina. Pesan las dos cosas; decir cuánto pone cada una exige seguir midiendo.
Ojo: en el Tambo el hierro todavía pasa el límite, y en Cocachacra vuelve a subir (9,2). El informe no explica esa subida; no inventar la causa.
En 2026 no se midió aguas arriba de la mina. En 2023 sí: pH 3,15 y 284 mg/L de hierro.
Fuentes: ANA (2026), Tabla 10 y conclusiones; CENEPRED (2025), sobre la evaluación de la OEFA; ANA (2024), Tabla 28.""")

# ---------- 4. Lo que no se ve ----------
s = nueva()
pw = 6.5
foto(s, "vaso_queullirijahuiri.jpg", 0, 0.96, pw, 5.1, focus=(0.4, 0.5))
text(s, 0.55, 6.17, 5.9, 0.8, "Río Queullirijahuiri, 2023: 0,31 mg/L de arsénico, tres veces el límite para riego (0,1).", size=18, line=1.0)
xr = pw + 0.5
text(s, xr, 1.14, 5.5, 1.1, "Y el arsénico no se ve", size=36, bold=True, color=TITULO, line=0.95)
lado, g = 0.38, 0.095
for k in range(71):
    f, c = divmod(k, 12)
    rect(s, xr + c * (lado + g), 2.1 + f * (lado + g), lado, lado, "#1E1E1E" if k < 17 else "#CDD3CB")
text(s, xr, 5.1, 5.75, 1.75, ["Cada cuadro es un pueblo de la cuenca.", [("En 17 de 71, el agua para beber", B), " pasa el límite de arsénico (0,01 mg/L). Solo se sabe midiendo."]], size=20, line=1.02)
credito(s, "Pueblos: DIRESA Moquegua, en CENEPRED (2025). Foto y río: ANA (2024). Límites: D.S. 031-2010-SA (beber) y ECA 3-D1 (riego).")
notes(s, """El hierro tiñe el agua cuando precipita; el arsénico no se ve nunca: no tiene color, olor ni sabor.
Si preguntan: esta misma muestra tiene 139,9 mg/L de hierro y es transparente, porque en agua muy ácida el hierro sigue disuelto. Ni siquiera el color basta para juzgar.
La foto es del río Queullirijahuiri, en la misma cuenca (12/10/2023). La muestra es transparente, pero tiene 0,308 mg/L de arsénico (límite para riego: 0,1) y pH 2,77.
Los cuadros son otro dato: centros poblados donde la Dirección Regional de Salud controló el agua de consumo. En 17 de 71 el arsénico pasa el límite máximo permisible, que es 0,010 mg/L (D.S. 031-2010-SA, anexo III). El informe es de 2025 y no indica la fecha del muestreo. La misma norma da un plazo de adecuación a los sistemas de agua que ya existían. No es el agua de la foto.
El sector salud identificó a niños y gestantes como los más vulnerables y empezó a medir arsénico en orina.
CENEPRED escribe «17 (el 25,35 %)», pero 17 de 71 es 23,9 %; por eso se usa solo el conteo.
Fuentes: CENEPRED. (2025). Escenario de riesgo por contaminación hídrica, departamento de Moquegua. Zheng, Y., y Flanagan, S. V. (2017). The case for universal screening of private well water quality in the U.S. and testing requirements to achieve it: Evidence from arsenic. Environmental Health Perspectives. https://doi.org/10.1289/EHP629 (el arsénico es invisible, sin olor ni sabor). ANA (2024), Tabla 28 y foto 43.""")

# ---------- 5. Para qué sirve ----------
s = nueva()
titulo(s, "Medir sirve para actuar")
pasos = [("muestreo_aruntaya.jpg", (0.62, 0.6), "1  Muestrear", "Dentro del río, punto por punto."),
         ("turbidimetro.jpg", (0.6, 0.5), "2  Analizar", "Una parte en el campo; los metales, en el laboratorio."),
         (None, None, "3  Comparar", "Lo medido contra el ECA. Aquí, el río Coralaque."),
         ("r2_margaritani_abajo.jpg", (0.5, 0.7), "4  Actuar", "Presupuesto 2025: S/\u00a031 millones para empezar a remediar la mina.")]
fw5, fh5 = 3.5, 2.38
for i, (f, fo, a, b) in enumerate(pasos):
    x, y = 0.55 + (i % 2) * 6.27, 1.95 + (i // 2) * (fh5 + 0.2)
    if f: foto(s, f, x, y, fw5, fh5, focus=fo)
    else:
        c = [0, 1.25, 2.25]; hline(s, x, y, fw5, "#1E1E1E", 1.75)
        for k, fila in enumerate((("", "Medido", "ECA"), ("pH", "3,37", "6,5 a 8,5"), ("Hierro", "36,8", "5"), ("Arsénico", "0,17", "0,1"))):
            for j, v in enumerate(fila): text(s, x + c[j], y + 0.1 + fh5 / 4 * k, 1.3, 0.4, v, size=18, bold=(j == 1 and k > 0), color=SECUNDARIO if k == 0 else TITULO)
            hline(s, x, y + fh5 / 4 * (k + 1), fw5, "#1E1E1E" if k in (0, 3) else "#C9CCC4", 1.75 if k == 3 else 0.75)
    text(s, x + fw5 + 0.2, y, 2.3, fh5, [[(a, dict(bold=True, size=24, color=ACENTO))], b], size=18, line=1.0, anchor=MSO_ANCHOR.MIDDLE)
credito(s, "Hierro y arsénico en mg/L. Datos: ANA (2026). Fotos de 2023 (4: río Margaritani): ANA (2024). Presupuesto inicial: Defensoría del Pueblo (2025).")
notes(s, """Los cuatro pasos, siempre en este orden:
1. Muestrear: la foto es del río Aruntaya, en el monitoreo de 2023. En la emergencia de 2026 fueron seis puntos en tres días.
2. Analizar: turbidez, pH, oxígeno y conductividad en el río; metales en un laboratorio acreditado. La foto es el turbidímetro con su frasco, en 2023.
3. Comparar: son los datos del Coralaque en 2026 contra el ECA para riego. Los tres incumplen.
4. Actuar: en diciembre de 2024 el Ministerio de Energía y Minas aprobó acciones inmediatas para el cierre definitivo y la remediación de Florencia Tucari, (R.M. 458-2024-MINEM/DM), con un presupuesto inicial de S/ 31 millones para 2025. Es solo el comienzo: una evaluación preliminar citada por Activos Mineros estima que el cierre pasaría los S/ 1 000 millones. También hubo declaratorias de emergencia desde 2019, reparto de agua y filtros. La foto es el río Margaritani en 2023, aguas abajo de la mina; en abril de 2026 su pH fue 2,78.
Ninguna fuente dice que el monitoreo por sí solo trajo ese presupuesto: no afirmarlo.
Cierre honesto: medir no limpia el río; en 2026, con el presupuesto ya aprobado, el agua volvió a bajar amarilla. Pero sin mediciones no se sabría qué tiene, de dónde viene ni si el dinero está funcionando.
Fuentes: ANA (2024, 2026); Defensoría del Pueblo. (2025). Informe Defensorial n.° 235 (pp. 16-17).""")

D.prs.save(sys.argv[1]); print("OK")
