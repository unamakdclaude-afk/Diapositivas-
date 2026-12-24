"""Aptitud para el cultivo de olivo en la región Moquegua (AHP + SIG). Daniel, 2026-12-24 · expo de 8 min.
Estructura del modelo usado en deslizamientos (Sección N:, banners-flecha, pasos, árbol) con la paleta del repo.
Datos SOLO del informe del grupo; mapas = las láminas de ArcGIS Pro del grupo (material-de-apoyo/mapas-arcgis).
Uso: python3 generador_olivo_v1.py <salida.pptx>
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "plantillas", "generador-pptx"))
import deck_base as D
from deck_base import text, rect, hline, vline, notes, nueva, cita, tabla, foto, encajar, rgb, flecha
from paleta import BLANCO
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION

BASE = os.path.join(AQUI, ".."); MAP = os.path.join(BASE, "material-de-apoyo", "mapas-arcgis"); FOT = os.path.join(BASE, "material-de-apoyo", "fotos-deck")
os.makedirs(FOT, exist_ok=True)
if not os.path.exists(os.path.join(FOT, "CREDITOS.json")): open(os.path.join(FOT, "CREDITOS.json"), "w").write("{}")
OUT = sys.argv[1] if len(sys.argv) > 1 else "Olivo_v1.pptx"
TEMAS = {"olivo": dict(bg="#F4F4EE", tit="#2A3317", txt="#22261A", sec="#585E4A", a1="#5E6E2A", a2="#4A4F55", motivo="colinas"),
         "metodo": dict(bg="#EFF3F0", tit="#1D2B26", txt="#1E2A26", sec="#4C5E57", a1="#2F5D46", a2="#4A4F55", motivo="curvas"),
         "result": dict(bg="#F5F4F0", tit="#1E1E1E", txt="#222222", sec="#5A5A5A", a1="#5E6E2A", a2="#2F5D46", motivo="cuadricula")}
D.iniciar(FOT, temas=TEMAS, curso="Escuela Profesional de Ingeniería Ambiental · Sistema de Información Geográfica", tmp="/tmp/recortes_olivo")
prs = D.prs
M = lambda n: os.path.join(MAP, n + ".png")
INF = "Informe del grupo (2026)"
CRIT = [("reclass_temperatura_media_ok", "Temperatura"), ("humedad_relativa", "Humedad relativa"), ("mapa_de_elevacion", "Elevación"),
        ("mapa_de_ph", "pH del suelo"), ("pendiente", "Pendiente"), ("cobertura_de_suelo", "Uso del suelo"),
        ("reclass_rios", "Red de agua"), ("mapa_de_proximacion_a_carreteras", "Carreteras"), ("zonas_urbanas", "Zonas urbanas")]

CLASES = ["Muy apta", "Moderadamente apta", "Marginalmente apta", "No apta"]
COL_CLASE = ["#2F5D46", "#7E9C83", "#C9B98A", "#8C5A5A"]  # solo para rotular las clases como en las láminas
FICHAS = [  # (lámina, kicker, titular, umbrales o pesos, % por clase, fuente, peso, lectura)
 ("reclass_temperatura_media_ok", "Climatológico · temperatura media anual", "La temperatura parte la región en dos", ["15–20 °C", "14–15 o > 20 °C", "13–14 °C", "< 13 °C"], [38.6, 3.6, 3.1, 54.7], "WorldClim 2.1 (1970–2000), ≈ 1 km", "48,3 %", "El suroeste, más bajo, es muy apto; el noreste, no apto; entre ambos, una franja angosta de transición."),
 ("humedad_relativa", "Climatológico · humedad relativa", "La humedad es marginal en casi toda la sierra", ["60–70 %", "55–60 o 70–75 %", "40–55 o 75–85 %", "< 40 o > 85 %"], [6.7, 10.7, 81.1, 1.5], "WorldClim 2.1 (presión de vapor y temperatura; Allen et al., 1998)", "13,6 %", "Mejora hacia la costa y los valles del suroeste, donde están las clases moderada y muy apta."),
 ("mapa_de_elevacion", "Físico · elevación", "La elevación es el subcriterio más restrictivo", ["0–550 m", "550–650 m", "650–800 m", "> 800 m"], [2.6, 0.8, 1.5, 95.1], "DEM ALOS PALSAR (2010), 12,5 m", "7,1 %", "Solo una franja estrecha junto a la costa queda por debajo de 800 m s. n. m."),
 ("mapa_de_ph", "Físico · pH del suelo (15–30 cm)", "El pH del suelo favorece al olivo en casi toda la región", ["7,0–8,0", "6,5–7,0 o 8,0–8,3", "5,5–6,5 o 8,3–8,5", "< 5,5 o > 8,5"], [28.8, 58.2, 11.8, 1.2], "SoilGrids 2.0 (Poggio et al., 2021), 250 m", "5,6 %", "Las zonas muy aptas están en el centro y el suroeste; el óptimo del olivo es pH 7–8 (COI, 2007)."),
 ("pendiente", "Físico · pendiente", "La pendiente forma un mosaico de pampas y laderas", ["< 10 %", "10–20 %", "20–35 %", "> 35 %"], [21.6, 21.8, 23.5, 33.0], "Derivada del DEM ALOS PALSAR, 12,5 m", "10,2 %", "Lo plano y muy apto está en las pampas del suroeste y las mesetas del este; las laderas no aptas, en los valles del centro y del norte."),
 ("cobertura_de_suelo", "Socioeconómico · uso actual del suelo", "Herbazales al norte y tierras desnudas al sur", ["Pastos y cultivos", "Herbazal y matorral", "Tierras desnudas y roca", "Tejido urbano"], [1.5, 56.0, 38.9, 3.6], "Meso ZEE de Moquegua (CORINE nivel III, 2019)", "3,9 %", "Los mosaicos de pastos y cultivos, muy aptos, son manchas pequeñas en los valles."),
 ("reclass_rios", "Socioeconómico · distancia a la red de agua", "Casi toda la región está a menos de 1 km de un cauce", ["< 1 000 m", "1 000–2 500 m", "2 500–5 000 m", "> 5 000 m"], [89.0, 10.2, 0.8, 0.0], "Cartas Nacionales del IGN (hidrografía)", "8,4 %", "Ojo: indica cercanía a un cauce, no agua disponible para riego; se lee con cautela."),
 ("mapa_de_proximacion_a_carreteras", "Socioeconómico · proximidad a carreteras", "Las vías dibujan franjas aptas en la región", ["< 500 m", "500–1 500 m", "1 500–3 000 m", "> 3 000 m"], [12.9, 18.4, 20.0, 48.7], "Red vial del SINAC (MTC, 2019)", "1,9 %", "Solo el 12,9 % está a menos de 500 m de una vía; casi la mitad queda lejos y no apta."),
 ("zonas_urbanas", "Socioeconómico · proximidad a zonas urbanas", "Los centros poblados forman anillos de aptitud", ["< 2 000 m", "2 000–5 000 m", "5 000–10 000 m", "> 10 000 m"], [6.2, 13.5, 24.0, 56.4], "Meso ZEE de Moquegua (2019)", "1,0 %", "Solo el 6,2 % está a menos de 2 km de un centro poblado; el 56,4 % queda no apto por lejanía."),
 ("climatologicos", "Submodelo climatológico", "El submodelo climatológico sigue a la temperatura", ["Temperatura 80 %", "Humedad relativa 20 %"], [38.6, 3.6, 3.1, 54.7], "Weighted Overlay de las figuras 3 y 4", "60 % del modelo", "Muy apto en la mitad suroeste (38,6 %) y no apto en el noreste (54,7 %)."),
 ("fisicos", "Submodelo físico", "El submodelo físico es casi todo marginal", ["Pendiente 45 %", "Elevación 30 %", "pH 25 %"], [1.4, 25.8, 70.5, 2.2], "Weighted Overlay de las figuras 5 a 7", "25 % del modelo", "La elevación deja casi toda la región como no apta: solo el 1,4 % resulta muy apto."),
 ("socioeconomicos", "Submodelo socioeconómico", "El submodelo socioeconómico es moderado casi en todo", ["Red de agua 55 %", "Uso del suelo 25 %", "Carreteras 15 %", "Zonas urbanas 5 %"], [15.7, 80.5, 3.8, 0.0], "Weighted Overlay de las figuras 8 a 11", "15 % del modelo", "Moderado en el 80,5 % por la cercanía a los ríos; muy apto en el 15,7 %."),
]
KM_FINAL = ["2 538,3", "4 116,2", "8 521,9", "549,2"]


def lamina_slide(k, f, kicker, tit, umb, pct, fuente, peso, lectura, tema="metodo", sec=3):
    """Una lámina por diapositiva: mapa completo (sin recortar) a toda la altura; lado y panel alternan (regla n.º 1)."""
    s, t = nueva(tema)
    izq = k % 2 == 0
    iw = 4.62
    mx = 0.12 if izq else 13.333 - iw - 0.12
    encajar(s, M(f), mx, 0.98, iw, 6.5, alinear="centro")
    x = (mx + iw + 0.35) if izq else 0.55
    w = 13.333 - iw - 0.12 - 0.35 - 0.55
    text(s, x, 1.1, w, 0.4, kicker.upper(), size=14, bold=True, color=rgb(t["a1"]))
    text(s, x, 1.5, w, 0.9, tit, size=26, bold=True, color=rgb(t["tit"]), line=0.95)
    modo = k % 3
    es_sub = kicker.startswith("Submodelo")
    if modo == 0 and not es_sub:  # tabla de umbrales con % por clase
        filas = [["Clase", "Umbral", "% de la región"]] + [[CLASES[i], umb[i], f"{pct[i]:.1f}".replace(".", ",")] for i in range(4)]
        tabla(s, t, x, 2.55, w, filas, [w * 0.36, w * 0.38, w * 0.26], size=15, alto=0.5)
        y0 = 5.2
    else:  # gráfico de barras de las cuatro clases
        cd = CategoryChartData(); cd.categories = CLASES; cd.add_series("%", pct)
        ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(x - 0.1), Inches(2.45), Inches(w * 0.62), Inches(2.6), cd).chart
        D.estilo_grafico(ch, t, 13); ch.category_axis.reverse_order = True; ch.category_axis.format.line.color.rgb = rgb("#B8C4BC")
        pl = ch.plots[0]; pl.gap_width = 40; pl.has_data_labels = True; pl.data_labels.font.size = Pt(14); pl.data_labels.font.bold = True
        pl.data_labels.number_format = '0.0" %"'; pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
        for i, pt in enumerate(pl.series[0].points): pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(COL_CLASE[i])
        ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.value_axis.maximum_scale = 115
        px = x + w * 0.64
        text(s, px, 2.5, w * 0.36, 0.4, "Pesos" if es_sub else "Umbrales", size=15, bold=True, color=rgb(t["tit"]))
        text(s, px, 2.9, w * 0.36, 2.1, [[(CLASES[i].split()[0] + ": " if not es_sub else "") , u] for i, u in enumerate(umb)], size=13, color=rgb(t["txt"]), line=1.05)
        y0 = 5.2
    for j, (a, b) in enumerate([("Fuente", fuente), ("Peso en el modelo", peso)]):
        yy = y0 + j * 0.45
        text(s, x, yy, 2.0, 0.4, a, size=13, color=rgb(t["sec"])); text(s, x + 2.0, yy, w - 2.0, 0.42, b, size=13, bold=True, color=rgb(t["tit"]))
    text(s, x, y0 + 0.95, w, 0.7, [[("Lectura: ", {"bold": True, "color": rgb(t["a1"])}), lectura]], size=14, color=rgb(t["txt"]))
    notes(s, f"(20 s) {tit}. {lectura} Peso en el modelo: {peso}. Fuente: {fuente}.")
    return s, t


def seccion(s, t, n, txt, w=12.2, x=0.55, size=28):
    text(s, x, 1.1, w, 0.5, f"Sección {n}:", size=24, color=rgb(t["a2"]))
    text(s, x, 1.6, w, 0.9, txt, size=size, bold=True, color=rgb(t["tit"]), line=0.95)


def mapa(s, n, x, y, w, h, focus=(0.5, 0.42)):
    return foto(s, n + ".png", x, y, w, h, focus=focus, ruta=M(n))


def banner(s, x, y, w, h, txt, color, punta="der", size=15):
    b = s.shapes.add_shape(MSO_SHAPE.PENTAGON, Inches(x), Inches(y), Inches(w), Inches(h))
    b.fill.solid(); b.fill.fore_color.rgb = rgb(color); b.line.fill.background(); b.shadow.inherit = False; b.adjustments[0] = 0.28
    if punta == "izq": b.rotation = 180
    pi, pd = (0.25, 0.25 + h * 0.3) if punta == "der" else (0.25 + h * 0.3, 0.25)
    text(s, x + pi, y + 0.06, w - pi - pd, h - 0.12, txt, size=size, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE, line=1.02)


def linea(s, x1, y1, x2, y2, color, w=1.75):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2)); ln.line.color.rgb = rgb(color); ln.line.width = Pt(w)


def barras(s, t, x, y, w, h, cats, vals, fmt='0.0" %"', colores=None, size=14):
    cd = CategoryChartData(); cd.categories = cats; cd.add_series("v", vals)
    ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    D.estilo_grafico(ch, t, size); ch.category_axis.reverse_order = True; ch.category_axis.format.line.color.rgb = rgb("#B8C4BC")
    pl = ch.plots[0]; pl.gap_width = 45; pl.has_data_labels = True; pl.data_labels.font.size = Pt(size); pl.data_labels.font.bold = True
    pl.data_labels.number_format = fmt; pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
    for i, pt in enumerate(pl.series[0].points):
        pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb((colores or [])[i] if colores else t["a1"])
    ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
    return ch


# 1. PORTADA – mapa final a la derecha, integrantes en banner-flecha
s, t = nueva("olivo", franja=False, motivo_pie=False)
rect(s, 0, 0.18, 13.333, 0.07, t["a1"]); rect(s, 0, 7.25, 13.333, 0.07, t["a1"])
mapa(s, "modelo_final", 8.85, 0.25, 4.483, 7.0, focus=(0.5, 0.35))
s.shapes.add_picture(D.LOGO_UNAM, Inches(0.55), Inches(0.5), height=Inches(1.15)); s.shapes.add_picture(D.LOGO_SELLO, Inches(2.0), Inches(0.5), height=Inches(1.15))
text(s, 0.6, 2.0, 8.0, 2.2, "Evaluación multicriterio mediante AHP y SIG para la zonificación de áreas aptas para el cultivo de olivo en la región Moquegua", size=30, bold=True, color=rgb(t["tit"]), line=1.0)
text(s, 0.6, 4.25, 8.0, 0.4, "Sistema de Información Geográfica · Docente: Rojas Briceño, Nilton Beltrán", size=15, color=rgb(t["sec"]))
banner(s, 0.0, 4.95, 8.3, 1.45, [[("INTEGRANTES", {"bold": True, "size": 13})], ["Ccama Choquegonza, Yordan Edy"], ["Pinto Sotomayor, Daniel Paul"], ["Zuni Tarqui, Diego Luis"]], t["a1"], size=14)
text(s, 0.6, 6.75, 6, 0.35, "Ilo (Moquegua), 2026", size=14, italic=True, color=rgb(t["txt"]))
notes(s, "(15 s) Presentar el trabajo: dónde conviene sembrar olivo en Moquegua, combinando 9 capas con pesos AHP en ArcGIS Pro. A la derecha, el mapa final.")

# 2. SECCIÓN 1 – problema y pregunta (banners alternados)
s, t = nueva("olivo")
seccion(s, t, 1, "Sembrar olivo sin evaluar el territorio es arriesgar la inversión")
casos = [("El olivo necesita clima templado, pH de 7 a 8 y pendientes de hasta 20–25 % para mecanizar (COI, 2007).", "der", t["a1"]),
         ("En Moquegua depende del riego: la cercanía al agua, a las vías y a los poblados define su manejo y su venta.", "izq", t["a2"]),
         ("No encontramos una zonificación del olivo en Moquegua con AHP y SIG: ¿qué zonas son las más aptas?", "der", "#3D6B4F")]
for i, (c, p, col) in enumerate(casos):
    y = 2.6 + i * 1.3
    banner(s, 0.55 if p == "der" else 3.4, y, 9.35, 1.1, c, col, punta=p, size=16)
mapa(s, "reclass_temperatura_media_ok", 10.15, 2.6, 2.7, 1.1, focus=(0.4, 0.5))
mapa(s, "reclass_rios", 0.55, 3.9, 2.6, 1.1, focus=(0.5, 0.5))
mapa(s, "modelo_final", 10.15, 5.2, 2.7, 1.1, focus=(0.4, 0.55))
cita(s, t, "COI (2007); Tuğaç y Sefer (2021); Bilgilioğlu (2021); informe del grupo (2026), introducción.", y=6.62)
notes(s, "(40 s) El olivo depende del clima, del suelo y del relieve, y en Moquegua también del riego y del acceso. Sin una evaluación conjunta se puede sembrar donde no conviene. Pregunta: ¿cuáles son las zonas con mayor aptitud para el olivo en la región, integrando criterios con AHP y SIG?")

# 3. ÁREA DE ESTUDIO + objetivos (mapa de ubicación grande, chevrons de objetivos abajo)
s, t = nueva("metodo")
encajar(s, M("mapa_de_ubicacion"), 0.3, 1.05, 7.4, 5.2, alinear="izq")
text(s, 7.95, 1.1, 5.0, 0.5, "Sección 2:", size=24, color=rgb(t["a2"]))
text(s, 7.95, 1.6, 5.0, 0.9, "Toda la región, de la costa a la puna", size=26, bold=True, color=rgb(t["tit"]), line=0.95)
for i, (a, b) in enumerate([("Provincias", "Mariscal Nieto, General Sánchez Cerro e Ilo"), ("Superficie", "1 580 730,98 ha (≈ 15 807 km²)"), ("Altitud", "21 a 5 666 m s. n. m. (DEM ALOS)")]):
    y = 2.65 + i * 0.62
    text(s, 7.95, y, 1.7, 0.5, a, size=14, color=rgb(t["sec"])); text(s, 9.6, y, 3.4, 0.55, b, size=15, bold=True, color=rgb(t["tit"]))
    hline(s, 7.95, y + 0.55, 5.0, "#C9CCC4", 1)
oe = ["OE1 · Mapear y estandarizar", "OE2 · Ponderar con AHP", "OE3 · Zonificar"]
for i, o in enumerate(oe):
    x = 0.55 + i * 4.15
    ch = s.shapes.add_shape(MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON, Inches(x), Inches(6.3), Inches(4.05), Inches(0.6))
    ch.fill.solid(); ch.fill.fore_color.rgb = rgb([t["a1"], "#3D6B4F", t["a2"]][i]); ch.line.fill.background(); ch.shadow.inherit = False
    text(s, x + (0.45 if i else 0.2), 6.3, 3.3, 0.6, o, size=15, bold=True, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE)
cita(s, t, "BCRP (2024); ASF DAAC (2015). Mapa: elaboración propia en ArcGIS Pro.", x=7.95, y=4.6, w=5.0)
notes(s, "(40 s) Área: toda la región Moquegua, unos 15 807 km², de 21 a 5666 m. Objetivo general: determinar las zonas aptas para el olivo con AHP y SIG, en tres pasos: mapear y estandarizar, ponderar y zonificar.")

# 4. JERARQUÍA – árbol objetivo → 3 criterios → 9 subcriterios
s, t = nueva("metodo")
seccion(s, t, 3, "Tres criterios y nueve subcriterios, adaptados del artículo guía")
rx, rw = 4.4, 4.5
rect(s, rx, 2.4, rw, 0.62, t["a1"]); text(s, rx, 2.4, rw, 0.62, "Aptitud para el cultivo de olivo", size=17, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
ramas = [("Climatológico", ["Temperatura media anual (WorldClim)", "Humedad relativa"]),
         ("Físico", ["Elevación (DEM ALOS)", "pH del suelo 15–30 cm (SoilGrids)", "Pendiente"]),
         ("Socioeconómico", ["Uso del suelo (CORINE III)", "Distancia a la red de agua", "Proximidad a carreteras", "Proximidad a zonas urbanas"])]
linea(s, rx + rw / 2, 3.02, rx + rw / 2, 3.3, t["a2"]); linea(s, 2.4, 3.3, 10.95, 3.3, t["a2"])
for i, (c, subs) in enumerate(ramas):
    x = 0.55 + i * 4.2; cx = x + 1.85
    linea(s, cx, 3.3, cx, 3.55, t["a2"])
    rect(s, x, 3.55, 3.7, 0.55, "#FFFFFF", line=t["a1"]); text(s, x, 3.55, 3.7, 0.55, c, size=17, bold=True, color=rgb(t["tit"]), align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    for j, sb in enumerate(subs):
        y = 4.3 + j * 0.52
        linea(s, x + 0.25, y - 0.2 if j == 0 else y - 0.26, x + 0.25, y + 0.22, "#B8C4BC", 1.25); linea(s, x + 0.25, y + 0.22, x + 0.45, y + 0.22, "#B8C4BC", 1.25)
        text(s, x + 0.55, y + 0.02, 3.3, 0.45, sb, size=14, color=rgb(t["txt"]))
cita(s, t, "Tuğaç y Sefer (2021), artículo guía; Fick y Hijmans (2017); Poggio et al. (2021); informe del grupo (2026), sección 4.2.", y=6.62)
notes(s, "(40 s) Adaptamos la jerarquía del artículo guía de Turquía. Lo obligatorio del curso: un criterio climático de WorldClim (temperatura) y uno de suelo de SoilGrids (pH). Como en Moquegua el olivo es de riego, usamos la distancia a la red de agua en lugar de la lluvia.")

# 5. UNA LÁMINA POR SUBCRITERIO (pedido de Daniel: cada mapa en su propia diapositiva)
for k, ficha in enumerate(FICHAS[:9]):
    lamina_slide(k, *ficha)

# 6. AHP – pesos de los criterios + consistencia
s, t = nueva("result")
seccion(s, t, 4, "El clima pesa casi dos tercios del modelo")
cd = CategoryChartData(); cd.categories = ["Climatológico · 61,9 %", "Físico · 22,8 %", "Socioeconómico · 15,3 %"]; cd.add_series("Peso", [61.9, 22.8, 15.3])
ch = s.shapes.add_chart(XL_CHART_TYPE.DOUGHNUT, Inches(0.4), Inches(2.3), Inches(5.6), Inches(4.25), cd).chart
D.estilo_grafico(ch, t, 16, leyenda=True); ch.legend.position = XL_LEGEND_POSITION.BOTTOM
pl = ch.plots[0]
for i, pt in enumerate(pl.series[0].points): pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb([t["a1"], t["a2"], "#7E9C83"][i])
text(s, 6.5, 2.4, 6.3, 0.6, [[("Tabla 1", {"bold": True})], [("Razón de consistencia (RC) de cada matriz", {"italic": True})]], size=14, color=rgb(t["txt"]))
tabla(s, t, 6.5, 3.0, 6.3, [["Matriz", "Ev. 1", "Ev. 2", "Ev. 3", "Consolidada"], ["Criterios", "3,69 %", "0,88 %", "3,69 %", "0,93 %"], ["Climatológico", "0,00 %", "0,00 %", "0,00 %", "0,00 %"],
      ["Físico", "0,00 %", "0,88 %", "0,88 %", "0,00 %"], ["Socioeconómico", "4,48 %", "1,29 %", "1,29 %", "2,09 %"]], [1.9, 1.0, 1.0, 1.0, 1.4], size=14, alto=0.5)
text(s, 6.5, 5.65, 6.3, 0.7, "Todas las matrices cumplen RC ≤ 10 %: los tres evaluadores fueron consistentes.", size=15, italic=True, color=rgb(t["txt"]))
cita(s, t, f"Saaty (1980); {INF}, tablas 5 y 6. Promedio geométrico de los juicios de los tres integrantes.", y=6.62)
notes(s, "(40 s) Cada integrante llenó sus matrices con la escala de Saaty; las unimos con el promedio geométrico. El clima quedó con 61,9 %, lo físico 22,8 % y lo socioeconómico 15,3 %. Todas las razones de consistencia están por debajo del 10 %.")

# 7. PESOS GLOBALES – barras de los 9 subcriterios
s, t = nueva("result")
seccion(s, t, 4, "La temperatura sola explica casi la mitad de la aptitud")
barras(s, t, 0.45, 2.35, 8.3, 4.2, ["Temperatura media anual", "Humedad relativa", "Pendiente", "Distancia a la red de agua", "Elevación", "pH del suelo", "Uso del suelo", "Proximidad a carreteras", "Proximidad a zonas urbanas"],
       [48.3, 13.6, 10.2, 8.4, 7.1, 5.6, 3.9, 1.9, 1.0], colores=["#5E6E2A", "#5E6E2A", "#2F5D46", "#7E9C83", "#2F5D46", "#2F5D46", "#7E9C83", "#7E9C83", "#7E9C83"])
for i, (a, b) in enumerate([("Climatológico", "#5E6E2A"), ("Físico", "#2F5D46"), ("Socioeconómico", "#7E9C83")]):
    rect(s, 9.15, 2.5 + i * 0.5, 0.3, 0.3, b); text(s, 9.55, 2.45 + i * 0.5, 3.3, 0.4, a, size=15, color=rgb(t["txt"]))
text(s, 9.15, 4.1, 3.8, 2.2, [[("Como en el artículo guía, ", {"bold": True, "color": rgb(t["a1"])}), "la temperatura es el factor principal."],
                             [("El agua de riego ", {"bold": True, "color": rgb(t["a1"])}), "pesa 55,2 % dentro de lo socioeconómico."]], size=15, color=rgb(t["txt"]))
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(10)
cita(s, t, f"{INF}, tabla 7. Peso global = peso del criterio × peso local. En Weighted Overlay se redondearon a múltiplos de 5 %.", y=6.62)
notes(s, "(40 s) Peso global de cada subcriterio: temperatura 48,3 %, humedad 13,6 %, pendiente 10,2 %, agua 8,4 %. Coincide con el artículo guía, donde la temperatura también fue lo más importante.")

# 8. UNA LÁMINA POR SUBMODELO
for k, ficha in enumerate(FICHAS[9:]):
    lamina_slide(k + 1, *ficha, tema="result", sec=4)

# 9. MODELO FINAL – mapa grande + barra apilada de clases
s, t = nueva("result")
encajar(s, M("modelo_final"), 0.12, 0.98, 4.62, 6.5)
text(s, 5.3, 1.1, 7.7, 0.5, "Sección 4:", size=24, color=rgb(t["a2"]))
text(s, 5.3, 1.6, 7.7, 0.9, "El 16,1 % de la región es muy apto para el olivo, hacia la costa", size=26, bold=True, color=rgb(t["tit"]), line=0.95)
tabla(s, t, 5.3, 2.75, 7.6, [["Clase de aptitud", "km²", "%"], ["Muy apta", "2 538,3", "16,1"], ["Moderadamente apta", "4 116,2", "26,2"], ["Marginalmente apta", "8 521,9", "54,2"], ["No apta", "549,2", "3,5"]], [3.8, 2.0, 1.8], size=16, alto=0.55)
text(s, 5.3, 5.65, 7.6, 0.85, [[("Dónde: ", {"bold": True, "color": rgb(t["a1"])}), "en el sur y suroeste, en la franja que baja al litoral y a lo largo de un valle del centro. El norte alto queda marginal."]], size=15, color=rgb(t["txt"]))
cita(s, t, f"{INF}, figura 15 y tabla 8. Pesos: climatológico 60 %, físico 25 %, socioeconómico 15 %.", x=5.3, y=6.62, w=7.6)
notes(s, "(50 s) Resultado principal: 16,1 % muy apto (2538 km²), 26,2 % moderado, 54,2 % marginal y 3,5 % no apto. Lo muy apto se concentra hacia la costa y en un valle central. El mapa final se parece al climatológico porque ese submodelo pesa 60 %.")

# 10. DISCUSIÓN – comparación con antecedentes (barras) + razones
s, t = nueva("result")
seccion(s, t, 4, "Moquegua resulta más apta que Turquía y menos que Cisjordania")
barras(s, t, 0.45, 2.35, 7.6, 4.1, ["Cisjordania · olivo (Shadeed et al., 2022)", "Moquegua · olivo (este estudio)", "Turquía · olivo, apto (artículo guía)", "Mersin · olivo (Bilgilioğlu, 2021)", "Apurímac · papa (Rojas Briceño et al., 2023)"],
       [26.7, 16.1, 6.7, 2.72, 2.4], fmt='0.0" %"', colores=["#9AA39D", "#5E6E2A", "#9AA39D", "#9AA39D", "#9AA39D"])
text(s, 8.4, 2.4, 4.5, 0.4, "¿Por qué la diferencia?", size=18, bold=True, color=rgb(t["tit"]))
raz = ["Usamos la distancia al agua (no la lluvia): califica muy apto al 89,0 % de la región", "Cisjordania evalúa olivo de secano; en Moquegua es de riego", "Cada estudio usa criterios y umbrales distintos"]
for i, r in enumerate(raz):
    y = 2.95 + i * 1.1
    text(s, 8.4, y, 0.45, 0.6, str(i + 1), size=22, bold=True, color=rgb(t["a1"])); text(s, 8.85, y + 0.04, 4.05, 1.0, r, size=15, color=rgb(t["txt"]))
cita(s, t, "Tuğaç y Sefer (2021); Shadeed et al. (2022); Bilgilioğlu (2021); Rojas Briceño et al. (2023); informe del grupo (2026), sección 5.3.", y=6.62)
notes(s, "(40 s) Comparado con otros estudios: más que el 6,7 % apto de Turquía, el 2,72 % de Mersin y el 2,4 % de Apurímac (papa), y menos que el 26,7 % de Cisjordania. Razones: la distancia al agua eleva la aptitud, Cisjordania es de secano y los criterios no son iguales.")

# 11. CONCLUSIONES – banners escalonados
s, t = nueva("olivo")
seccion(s, t, 5, "Conclusiones")
con = ["Las zonas más aptas para el olivo están en el sur y suroeste de Moquegua, hacia la costa",
       "16,1 % muy apto, 26,2 % moderado, 54,2 % marginal y 3,5 % no apto",
       "El clima define el modelo (61,9 %); la temperatura es el subcriterio clave (48,3 %)",
       "Las matrices AHP de los tres evaluadores fueron consistentes (RC ≤ 10 %)"]
for i, c in enumerate(con):
    banner(s, 0.55 + i * 0.4, 2.5 + i * 0.95, 8.7 - i * 0.4, 0.8, f"{i + 1}.  {c}", [t["a1"], "#3D6B4F", t["a2"], "#2F5D46"][i], size=15)
mapa(s, "modelo_final", 9.9, 2.4, 3.0, 4.1, focus=(0.5, 0.45))
cita(s, t, f"{INF}, secciones 5.2 y 5.3.", y=6.62)
notes(s, "(30 s) Cuatro ideas para cerrar. Mensaje final: el mapa sirve para orientar la ampliación del olivo y priorizar riego y accesos.")

# 12. REFERENCIAS (las citadas en el deck)
refs = ["Bilgilioğlu, S. S. (2021). Land suitability assessment for olive cultivation using GIS and multi-criteria decision-making in Mersin City, Turkey. Arabian Journal of Geosciences, 14, 2434. https://doi.org/10.1007/s12517-021-08768-8",
        "Consejo Oleícola Internacional. (2007). Production techniques in olive growing. International Olive Council.",
        "Fick, S. E., & Hijmans, R. J. (2017). WorldClim 2. International Journal of Climatology, 37(12), 4302–4315. https://doi.org/10.1002/joc.5086",
        "Poggio, L., et al. (2021). SoilGrids 2.0. SOIL, 7(1), 217–240. https://doi.org/10.5194/soil-7-217-2021",
        "Rojas Briceño, N. B., Soto Carrión, C., Silva López, J. O., & Saenz Pohl, G. (2023). Aptitud del territorio de Apurímac para el cultivo de papa. Revista de Investigación Hatun Yachay Wasi, 2(1), 54–65. https://doi.org/10.57107/hyw.v2i1.35",
        "Saaty, T. L. (1980). The analytic hierarchy process. McGraw-Hill.",
        "Shadeed, S., Alawna, S., Riksen, M., & Fleskens, L. (2022). Land suitability mapping for rainfed olive tree plantation in the West Bank, Palestine. Desalination and Water Treatment, 268, 194–204. https://doi.org/10.5004/dwt.2022.28716",
        "Tuğaç, M. G., & Sefer, F. (2021). Türkiye’de zeytin (Olea europaea L.) üretimine uygun alanların CBS tabanlı çoklu kriter analizi ile belirlenmesi. Ege Üniversitesi Ziraat Fakültesi Dergisi, 58(1), 97–113. https://doi.org/10.20289/zfdergi.678474",
        "Alaska Satellite Facility DAAC. (2015). ALOS PALSAR Radiometric Terrain Corrected high res. NASA. https://doi.org/10.5067/Z97HFCNKR6VA",
        "Banco Central de Reserva del Perú. (2024). Caracterización del departamento de Moquegua. BCRP."]
s, t = nueva("olivo")
D.titulo(s, t, "Referencias")
text(s, 0.55, 1.95, 9.3, 4.95, [[r] for r in refs], size=12.5, color=rgb(t["txt"]), line=1.0)
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(5)
mapa(s, "mapa_de_ubicacion", 10.1, 1.95, 2.8, 4.6, focus=(0.35, 0.5))
notes(s, "Referencias citadas en las diapositivas; la lista completa está en el informe.")

prs.save(OUT); print("OK", OUT, len(prs.slides), "diapositivas")
