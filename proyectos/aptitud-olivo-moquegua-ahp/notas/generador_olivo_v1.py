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
def M(n):
    """Lámina en JPG liviano (calidad 88, 1 800 px de alto) para que el PPTX pese poco."""
    from PIL import Image
    out = os.path.join(D.TMP, n + "_liv.jpg")
    if not os.path.exists(out):
        im = Image.open(os.path.join(MAP, n + ".png")).convert("RGB")
        im.thumbnail((1800, 1800), Image.LANCZOS); im.save(out, quality=88, optimize=True)
    return out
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
    text(s, x, 1.1, w, 0.4, ("5.1 · " if sec == 3 else "5.3 · ") + kicker.upper(), size=14, bold=True, color=rgb(t["a1"]))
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
        rotulos_coma(pl, pct)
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


def rotulos_coma(pl, vals, dec=1, suf=" %"):
    """Rótulos de datos con coma decimal (español), escritos punto por punto."""
    for pt, v in zip(pl.series[0].points, vals):
        txt = f"{v:.2f}".rstrip("0"); txt = txt + "0" if txt.endswith(".") else txt
        tf = pt.data_label.text_frame; tf.text = txt.replace(".", ",") + suf
        for r in tf.paragraphs[0].runs: r.font.size = Pt(14); r.font.bold = True; r.font.name = D.FONT
        pt.data_label.position = XL_LABEL_POSITION.OUTSIDE_END


def seccion(s, t, n, txt, w=12.2, x=0.55, size=28):
    text(s, x, 1.1, w, 0.5, n if isinstance(n, str) else f"Sección {n}:", size=22, color=rgb(t["a2"]))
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
    rotulos_coma(pl, vals, dec=2 if any(round(v, 1) != v for v in vals) else 1)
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
seccion(s, t, "2. Introducción", "Sembrar olivo sin evaluar el territorio es arriesgar la inversión")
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

# 2b. ANTECEDENTES (tabla APA: objetivo, criterios, ponderación y resultado)
s, t = nueva("olivo")
seccion(s, t, "3. Antecedentes de la investigación", "Cuatro estudios con AHP y SIG guiaron el modelo")
tabla(s, t, 0.55, 2.5, 12.2, [["Estudio", "Área", "Criterios y ponderación", "Resultado principal"],
      ["Tuğaç y Sefer (2021) · artículo guía", "Turquía", "13 factores climáticos, edáficos y topográficos; AHP", "6,7 % apto; la temperatura, factor de mayor peso"],
      ["Shadeed et al. (2022)", "Cisjordania", "9 criterios; AHP (RC = 0,09); precipitación 0,38", "26,7 % aptitud muy alta (olivo de secano)"],
      ["Bilgilioğlu (2021)", "Mersin, Turquía", "Clima, relieve, suelo e infraestructura; AHP", "2,72 % muy apto; excluye > 800 m"],
      ["Sarayrah et al. (2024)", "Jordania", "6 capas de WorldClim y DEM; precipitación 38 %", "Zonas altamente aptas al norte y oeste"]], [3.2, 1.7, 4.0, 3.3], size=14, alto=0.66)
text(s, 0.55, 5.95, 12.2, 0.5, [[("Del artículo guía ", {"bold": True, "color": rgb(t["a1"])}), "se adaptaron la jerarquía y los umbrales de temperatura y elevación; de Bilgilioğlu, los de distancia a ríos y zonas urbanas."]], size=15, color=rgb(t["txt"]))
cita(s, t, "Tuğaç y Sefer (2021); Shadeed et al. (2022); Bilgilioğlu (2021); Sarayrah et al. (2024).", y=6.62)
notes(s, "(30 s) El artículo guía es el de Turquía (Tuğaç y Sefer, 2021): AHP con 13 factores, 6,7 % del país apto y la temperatura como factor principal. Los otros tres sirven para comparar y para adaptar umbrales.")

# 3. ÁREA DE ESTUDIO + objetivos (mapa de ubicación grande, chevrons de objetivos abajo)
s, t = nueva("metodo")
encajar(s, M("mapa_de_ubicacion"), 0.3, 1.05, 7.4, 5.2, alinear="izq")
text(s, 7.95, 1.1, 5.0, 0.5, "4.1 Área de estudio", size=22, color=rgb(t["a2"]))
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

# 4a. ESQUEMA JERÁRQUICO (Figura 2 del informe, redibujado y editable) – 5.1 (a)
s, t = nueva("metodo")
seccion(s, t, "5.1 Mapeo y estandarización de criterios", "Esquema jerárquico: objetivo, criterios, subcriterios y niveles de aptitud", size=24)
for x_, w_, lab in [(0.45, 2.3, "Objetivo"), (3.05, 2.5, "Criterios · 1.ª jerarquía"), (5.95, 3.75, "Subcriterios · 2.ª jerarquía"), (10.05, 2.85, "Niveles de aptitud · 3.ª jerarquía")]:
    text(s, x_, 2.25, w_, 0.35, lab, size=13, italic=True, color=rgb(t["sec"]), align=PP_ALIGN.CENTER)
OBJ_Y, OBJ_H = 3.55, 2.0
rect(s, 0.45, OBJ_Y, 2.3, OBJ_H, t["a1"])
text(s, 0.55, OBJ_Y, 2.1, OBJ_H, "Determinar las zonas aptas para el cultivo de olivo en la región Moquegua", size=15, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
grupos = [("Climatológico", "61,9 %", [("Temperatura media anual", "48,3 %"), ("Humedad relativa", "13,6 %")]),
          ("Físico", "22,8 %", [("Elevación", "7,1 %"), ("pH del suelo (15–30 cm)", "5,6 %"), ("Pendiente", "10,2 %")]),
          ("Socioeconómico", "15,3 %", [("Uso/cobertura del suelo", "3,9 %"), ("Distancia a la red de agua", "8,4 %"), ("Proximidad a carreteras", "1,9 %"), ("Proximidad a zonas urbanas", "1,0 %")])]
y = 2.6; tronco_x = 2.9; centros = []
cy_crit = []
for g, (c, pc, subs) in enumerate(grupos):
    ys = [y + j * 0.39 for j in range(len(subs))]
    cy = (ys[0] + ys[-1]) / 2 + 0.16; cy_crit.append(cy)
    rect(s, 3.05, cy - 0.3, 2.5, 0.6, "#FFFFFF", line=t["a1"])
    text(s, 3.05, cy - 0.3, 2.5, 0.6, [[(c, {"bold": True})], [(pc, {"size": 12, "color": rgb(t["sec"])})]], size=15, color=rgb(t["tit"]), align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line=0.95)
    linea(s, 5.55, cy, 5.8, cy, t["a2"]); linea(s, 5.8, ys[0] + 0.16, 5.8, ys[-1] + 0.16, t["a2"])
    for (sb, pg), yy in zip(subs, ys):
        linea(s, 5.8, yy + 0.16, 5.95, yy + 0.16, t["a2"])
        centros.append(yy + 0.16)
        rect(s, 5.95, yy, 3.75, 0.32, "#FFFFFF", line="#B8C4BC")
        text(s, 6.05, yy, 2.85, 0.32, sb, size=12.5, color=rgb(t["txt"]), anchor=MSO_ANCHOR.MIDDLE)
        text(s, 8.85, yy, 0.8, 0.32, pg, size=12, bold=True, color=rgb(t["a1"]), anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.RIGHT)
        linea(s, 9.7, yy + 0.16, 9.85, yy + 0.16, "#B8C4BC", 1.25)
    y = ys[-1] + 0.39 + 0.22
linea(s, 2.75, OBJ_Y + OBJ_H / 2, tronco_x, OBJ_Y + OBJ_H / 2, t["a2"]); linea(s, tronco_x, cy_crit[0], tronco_x, cy_crit[-1], t["a2"])
for cy in cy_crit: linea(s, tronco_x, cy, 3.05, cy, t["a2"])
linea(s, 9.85, centros[0], 9.85, centros[-1], "#B8C4BC", 1.25); linea(s, 9.85, 4.55, 10.05, 4.55, "#B8C4BC", 1.25)
rect(s, 10.05, 3.35, 2.85, 2.4, "#FFFFFF", line=t["a1"])
text(s, 10.15, 3.42, 2.65, 0.4, "Reclasificación según aptitud", size=14, bold=True, color=rgb(t["tit"]), align=PP_ALIGN.CENTER)
for i, (n_, c_) in enumerate([("4 · Muy apta (S1)", COL_CLASE[0]), ("3 · Moderada (S2)", COL_CLASE[1]), ("2 · Marginal (S3)", COL_CLASE[2]), ("1 · No apta (N)", COL_CLASE[3])]):
    rect(s, 10.3, 3.95 + i * 0.43, 0.3, 0.3, c_); text(s, 10.7, 3.92 + i * 0.43, 2.1, 0.36, n_, size=14, color=rgb(t["txt"]))
cita(s, t, "Informe del grupo (2026), figura 2, adaptada de Tuğaç y Sefer (2021). El % es el peso AHP de cada criterio y el peso global de cada subcriterio.", y=6.7)
notes(s, "(30 s) El objetivo arriba de la jerarquía; tres criterios (clima, físico y socioeconómico) y nueve subcriterios; cada capa se reclasifica en cuatro niveles de aptitud, de 1 (no apta) a 4 (muy apta). Al lado de cada elemento, su peso AHP.")

# 4b. FUENTES, RESOLUCIÓN Y PROCESAMIENTO – 5.1 (b)
s, t = nueva("metodo")
seccion(s, t, "5.1 Mapeo y estandarización de criterios", "Fuentes, resolución y procesamiento en ArcGIS Pro", size=24)
tabla(s, t, 0.45, 2.45, 12.45, [["Subcriterio", "Fuente", "Resolución original", "Procesamiento en ArcGIS Pro"],
      ["Temperatura media anual", "WorldClim 2.1 (1970–2000)", "30 s (≈ 1 km)", "Cell Statistics (media de 12 meses), Project Raster, Reclassify"],
      ["Humedad relativa", "WorldClim 2.1 (vapr y tavg)", "30 s (≈ 1 km)", "Raster Calculator (ec. de Allen et al., 1998), Reclassify"],
      ["Elevación", "DEM ALOS PALSAR RTC (2010)", "12,5 m", "Mosaic To New Raster, Extract by Mask, Reclassify"],
      ["pH del suelo 15–30 cm", "SoilGrids 2.0 (WCS de ISRIC)", "250 m", "Project Raster, Extract by Mask, Reclassify (pH × 10)"],
      ["Pendiente", "Derivada del DEM ALOS", "12,5 m", "Slope (porcentaje), Reclassify"],
      ["Uso del suelo", "Meso ZEE Moquegua (CORINE III, 2019)", "Vectorial 1:100 000", "Polygon to Raster, Extract by Mask, Reclassify"],
      ["Red de agua", "Cartas Nacionales del IGN", "Vectorial", "Euclidean Distance, Reclassify"],
      ["Carreteras", "Red vial SINAC (MTC, 2019)", "Vectorial", "Project y Merge de 3 redes, Euclidean Distance, Reclassify"],
      ["Zonas urbanas", "Tejido urbano de la Meso ZEE (2019)", "Vectorial 1:100 000", "Polygon to Raster, Euclidean Distance, Reclassify"]], [2.55, 3.35, 2.0, 4.55], size=12.5, alto=0.39)
cita(s, t, "Informe del grupo (2026), tabla 1. Todas las capas: WGS 1984 UTM 19S (EPSG:32719), píxel de 12,5 m, misma extensión y alineación (Snap Raster).", y=6.55)
notes(s, "(30 s) Las fuentes obligatorias del curso: WorldClim para el clima y SoilGrids para el suelo. Todo se llevó a UTM 19S con píxel de 12,5 m y la misma alineación; ajustar el píxel no aumenta la resolución original de WorldClim (≈ 1 km) ni de SoilGrids (250 m).")

# 4c. UMBRALES DE ESTANDARIZACIÓN – 5.1 (b)
s, t = nueva("metodo")
seccion(s, t, "5.1 Mapeo y estandarización de criterios", "Umbrales de aptitud de los nueve subcriterios", size=24)
tabla(s, t, 0.45, 2.45, 12.45, [["Subcriterio", "Muy apta (4)", "Moderada (3)", "Marginal (2)", "No apta (1)"],
      ["Temperatura media anual (°C)", "15–20", "14–15 o > 20", "13–14", "< 13"],
      ["Humedad relativa (%)", "60–70", "55–60 o 70–75", "40–55 o 75–85", "< 40 o > 85"],
      ["Elevación (m s. n. m.)", "0–550", "550–650", "650–800", "> 800"],
      ["pH del suelo 15–30 cm", "7,0–8,0", "6,5–7,0 o 8,0–8,3", "5,5–6,5 o 8,3–8,5", "< 5,5 o > 8,5"],
      ["Pendiente (%)", "< 10", "10–20", "20–35", "> 35"],
      ["Uso del suelo (CORINE III)", "Pastos y cultivos", "Herbazal y matorral", "Tierras desnudas, roca", "Tejido urbano"],
      ["Distancia a la red de agua (m)", "< 1 000", "1 000–2 500", "2 500–5 000", "> 5 000"],
      ["Proximidad a carreteras (m)", "< 500", "500–1 500", "1 500–3 000", "> 3 000"],
      ["Proximidad a zonas urbanas (m)", "< 2 000", "2 000–5 000", "5 000–10 000", "> 10 000"]], [3.45, 2.1, 2.4, 2.4, 2.1], size=13, alto=0.39)
cita(s, t, "Informe del grupo (2026), tabla 2: Tuğaç y Sefer (2021); Bilgilioğlu (2021); COI (2007); SENAMHI (2024); INIA (2022); Iliquín Trigoso et al. (2020).", y=6.55)
notes(s, "(30 s) Los umbrales vienen del artículo guía y de normas técnicas del olivo: temperatura óptima 15–20 °C, pH 7–8, pendiente menor de 10 %. Algunos cortes son propuesta del grupo (por ejemplo, > 20 °C como moderada y 2500 m para el agua).")

# 5. UNA LÁMINA POR SUBCRITERIO (pedido de Daniel: cada mapa en su propia diapositiva)
for k, ficha in enumerate(FICHAS[:9]):
    lamina_slide(k, *ficha)

# 5b. TABLA DE ÁREAS POR CLASE DE CADA SUBCRITERIO – 5.1 (c)
s, t = nueva("metodo")
seccion(s, t, "5.1 Mapeo y estandarización de criterios", "Superficie por clase de aptitud de cada subcriterio (km² y %)", size=24)
for i_, cl in enumerate(["Muy apta", "Moderada", "Marginal", "No apta"]):
    x_ = 3.2 + i_ * 2.42
    text(s, x_, 2.42, 2.3, 0.32, cl, size=14, bold=True, color=rgb(t["tit"]), align=PP_ALIGN.CENTER)
    rect(s, x_ + 0.05, 2.75, 2.2, 0.04, COL_CLASE[i_])
tabla(s, t, 0.45, 2.85, 12.45, [["Subcriterio", "km²", "%", "km²", "%", "km²", "%", "km²", "%"],
      ['Temperatura media anual', '6 085,4', '38,6', '568,9', '3,6', '488,0', '3,1', '8 611,0', '54,7'],
      ['Humedad relativa', '1 054,2', '6,7', '1 679,9', '10,7', '12 776,5', '81,1', '241,1', '1,5'],
      ['Elevación', '407,1', '2,6', '123,8', '0,8', '233,8', '1,5', '15 001,6', '95,1'],
      ['pH del suelo 15–30 cm', '4 539,5', '28,8', '9 179,9', '58,2', '1 864,9', '11,8', '182,0', '1,2'],
      ['Pendiente', '3 410,9', '21,6', '3 440,8', '21,8', '3 700,8', '23,5', '5 204,5', '33,0'],
      ['Uso del suelo', '230,4', '1,5', '8 820,7', '56,0', '6 120,0', '38,9', '573,2', '3,6'],
      ['Distancia a la red de agua', '14 021,0', '89,0', '1 611,2', '10,2', '123,0', '0,8', '1,7', '0,0'],
      ['Proximidad a carreteras', '2 029,9', '12,9', '2 899,5', '18,4', '3 153,5', '20,0', '7 674,0', '48,7'],
      ['Proximidad a zonas urbanas', '972,0', '6,2', '2 129,6', '13,5', '3 773,9', '24,0', '8 881,5', '56,4']], [2.77] + [1.42, 1.0] * 4, size=13, alto=0.37)
cita(s, t, "Informe del grupo (2026), tabla 4. Superficie en km² y porcentaje de la región. Campo Area_km2 de cada ráster reclasificado.", y=6.62)
notes(s, "(30 s) Lo más restrictivo es la elevación: 95,1 % no apto. Le siguen zonas urbanas (56,4 %) y temperatura (54,7 %). Lo más favorable es la red de agua (89,0 % muy apto), que indica cercanía a un cauce, no agua disponible.")

# 6. AHP – pesos de los criterios + consistencia
s, t = nueva("result")
seccion(s, t, "5.2 Jerarquización y ponderación mediante AHP", "El clima pesa casi dos tercios del modelo")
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

# 6b. MATRICES CONSOLIDADAS – 5.2 (d)
s, t = nueva("result")
seccion(s, t, "5.2 Jerarquización y ponderación mediante AHP", "Matrices consolidadas por promedio geométrico", size=24)
tabla(s, t, 0.45, 2.4, 6.1, [["Criterios", "Clim.", "Fís.", "Socio.", "Peso"], ["Climatológico", "1,000", "3,000", "3,684", "61,9 %"], ["Físico", "0,333", "1,000", "1,651", "22,8 %"], ["Socioeconómico", "0,271", "0,606", "1,000", "15,3 %"]], [2.1, 0.95, 0.95, 0.95, 1.15], size=13, alto=0.42)
tabla(s, t, 0.45, 4.35, 6.1, [["Físico", "Elev.", "pH", "Pend.", "Peso"], ["Elevación", "1,000", "1,260", "0,693", "30,9 %"], ["pH del suelo", "0,794", "1,000", "0,550", "24,5 %"], ["Pendiente", "1,442", "1,817", "1,000", "44,6 %"]], [2.1, 0.95, 0.95, 0.95, 1.15], size=13, alto=0.42)
tabla(s, t, 6.85, 2.4, 6.05, [["Climatológico", "Temp.", "HR", "Peso"], ["Temperatura media", "1,000", "3,557", "78,1 %"], ["Humedad relativa", "0,281", "1,000", "21,9 %"]], [2.45, 1.1, 1.1, 1.4], size=13, alto=0.42)
tabla(s, t, 6.85, 3.95, 6.05, [["Socioeconómico", "Uso", "Agua", "Vías", "Urb.", "Peso"], ["Uso del suelo", "1,000", "0,382", "2,621", "3,915", "25,8 %"], ["Red de agua", "2,621", "1,000", "5,000", "6,316", "55,2 %"],
      ["Carreteras", "0,382", "0,200", "1,000", "2,289", "12,1 %"], ["Zonas urbanas", "0,255", "0,158", "0,437", "1,000", "6,8 %"]], [1.65, 0.8, 0.8, 0.8, 0.8, 1.2], size=12.5, alto=0.42)
text(s, 6.85, 6.15, 6.05, 0.4, "RC consolidada: criterios 0,93 %; socioeconómico 2,09 %", size=13, bold=True, color=rgb(t["a1"]))
cita(s, t, "Informe del grupo (2026), tablas 5 y 6. λmáx consolidado: criterios 3,010; físico 3,000; socioeconómico 4,055.", y=6.62)
notes(s, "(30 s) Estas son las matrices que entraron al modelo: el promedio geométrico de los juicios de los tres integrantes. Ejemplo: el clima es 3 veces más importante que lo físico. Todas las RC están por debajo del 10 %.")

# 7. PESOS GLOBALES – barras de los 9 subcriterios
s, t = nueva("result")
seccion(s, t, "5.2 Jerarquización y ponderación mediante AHP", "La temperatura sola explica casi la mitad de la aptitud")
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
text(s, 5.3, 1.1, 7.7, 0.5, "5.3 Zonificación, análisis territorial y discusión", size=20, color=rgb(t["a2"]))
text(s, 5.3, 1.6, 7.7, 0.9, "El 16,1 % de la región es muy apto para el olivo, hacia la costa", size=26, bold=True, color=rgb(t["tit"]), line=0.95)
tabla(s, t, 5.3, 2.75, 7.6, [["Clase de aptitud", "km²", "%"], ["Muy apta", "2 538,3", "16,1"], ["Moderadamente apta", "4 116,2", "26,2"], ["Marginalmente apta", "8 521,9", "54,2"], ["No apta", "549,2", "3,5"]], [3.8, 2.0, 1.8], size=16, alto=0.55)
text(s, 5.3, 5.65, 7.6, 0.85, [[("Dónde: ", {"bold": True, "color": rgb(t["a1"])}), "en el sur y suroeste, en la franja que baja al litoral y a lo largo de un valle del centro. El norte alto queda marginal."]], size=15, color=rgb(t["txt"]))
cita(s, t, f"{INF}, figura 15 y tabla 8. Pesos: climatológico 60 %, físico 25 %, socioeconómico 15 %.", x=5.3, y=6.62, w=7.6)
notes(s, "(50 s) Resultado principal: 16,1 % muy apto (2538 km²), 26,2 % moderado, 54,2 % marginal y 3,5 % no apto. Lo muy apto se concentra hacia la costa y en un valle central. El mapa final se parece al climatológico porque ese submodelo pesa 60 %.")

# 10. COMPARACIÓN CRÍTICA CON EL ARTÍCULO GUÍA – 5.3 (f)
s, t = nueva("result")
seccion(s, t, "5.3 Zonificación, análisis territorial y discusión", "Comparación crítica con el artículo guía", size=26)
barras(s, t, 0.45, 2.45, 6.3, 3.6, ["Cisjordania · olivo (Shadeed et al., 2022)", "Moquegua · olivo (este estudio)", "Turquía · olivo (artículo guía)", "Mersin · olivo (Bilgilioğlu, 2021)", "Apurímac · papa (Rojas Briceño et al., 2023)"],
       [26.7, 16.1, 6.7, 2.72, 2.4], fmt='0.0" %"', colores=["#9AA39D", "#5E6E2A", "#2F5D46", "#9AA39D", "#9AA39D"], size=12)
text(s, 0.55, 6.1, 6.2, 0.45, "Superficie muy apta (o apta) en cada estudio", size=12, italic=True, color=rgb(t["sec"]))
bloques = [("Coincidencias", ["El clima pesa más y la temperatura es el factor principal, como en el artículo guía", "Mismo método: AHP y superposición ponderada en cuatro clases"]),
           ("Diferencias", ["16,1 % muy apto en Moquegua frente a 6,7 % apto en Turquía", "Aquí se usa distancia a la red de agua; allá, precipitación"]),
           ("Posibles explicaciones", ["La red de agua califica muy apto al 89,0 % de la región", "Cisjordania es olivo de secano; Moquegua, de riego", "WorldClim (≈ 1 km) y SoilGrids (250 m) suavizan los límites de clase"])]
y = 2.45
for cab, its in bloques:
    text(s, 7.1, y, 5.8, 0.38, cab, size=16, bold=True, color=rgb(t["a1"] if cab != "Diferencias" else t["a2"]))
    text(s, 7.1, y + 0.38, 5.8, 0.4 * len(its) + 0.1, [["· " + i_] for i_ in its], size=13.5, color=rgb(t["txt"]), line=1.0)
    y += 0.5 + 0.42 * len(its)
cita(s, t, "Tuğaç y Sefer (2021); Shadeed et al. (2022); Bilgilioğlu (2021); Rojas Briceño et al. (2023); informe del grupo (2026), sección 5.3.", y=6.62)
notes(s, "(40 s) Coincidimos con el artículo guía en que el clima, y en especial la temperatura, define la aptitud. Diferimos en la superficie: 16,1 % muy apto frente a 6,7 % apto en Turquía. Tres explicaciones: usamos distancia a la red de agua (89 % muy apto) en vez de lluvia; Cisjordania es olivo de secano; y la resolución gruesa de WorldClim y SoilGrids suaviza los límites.")

# 11. CONCLUSIONES – banners escalonados
s, t = nueva("olivo")
seccion(s, t, "Cierre", "Conclusiones")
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
text(s, 0.55, 1.95, 8.75, 4.95, [[r] for r in refs], size=12.5, color=rgb(t["txt"]), line=1.0)
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(5)
if D.existe("olivo.jpg"):
    foto(s, "olivo.jpg", 9.55, 1.95, 3.35, 2.13, focus=(0.5, 0.5))
    text(s, 9.55, 4.15, 3.35, 0.9, [[("Olivo (Olea europaea L.)", {"italic": True, "bold": True})], ["en terreno árido con riego por goteo"]], size=14, color=rgb(t["txt"]))
    text(s, 9.55, 5.0, 3.35, 0.5, "Fotografía proporcionada por el grupo.", size=12, color=rgb(t["sec"]))
else:
    mapa(s, "mapa_de_ubicacion", 10.1, 1.95, 2.8, 4.6, focus=(0.35, 0.5))
notes(s, "Referencias citadas en las diapositivas; la lista completa está en el informe.")

prs.save(OUT); print("OK", OUT, len(prs.slides), "diapositivas")
