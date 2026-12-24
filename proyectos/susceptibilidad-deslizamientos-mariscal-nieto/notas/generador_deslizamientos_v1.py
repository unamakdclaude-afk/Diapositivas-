"""Susceptibilidad a deslizamientos – Mariscal Nieto (AHP + SIG). Daniel, 2026-12-24.
Sigue la ESTRUCTURA del modelo «Blue Modern Beach Resort» (Sección N:, banners-flecha, pasos numerados con flechas,
árbol de resultados) con la paleta y reglas del repo. Datos SOLO del informe del grupo.
Uso: python3 generador_deslizamientos_v1.py <salida.pptx>
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "plantillas", "generador-pptx"))
import deck_base as D
from deck_base import text, rect, hline, vline, notes, nueva, nota, cita, tabla, foto, encajar, rgb, flecha
from paleta import BLANCO
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION

BASE = os.path.join(AQUI, ".."); FIG = os.path.join(BASE, "material-de-apoyo", "figuras-informe"); FOT = os.path.join(BASE, "material-de-apoyo", "fotos-deck")
os.makedirs(FOT, exist_ok=True)
if not os.path.exists(os.path.join(FOT, "CREDITOS.json")): open(os.path.join(FOT, "CREDITOS.json"), "w").write("{}")
OUT = sys.argv[1] if len(sys.argv) > 1 else "Deslizamientos_v1.pptx"
TEMAS = {"intro": dict(bg="#F5F4F0", tit="#1E1E1E", txt="#222222", sec="#5A5A5A", a1="#2F5D46", a2="#4A4F55", motivo="montes"),
         "metodo": dict(bg="#EFF3F0", tit="#1D2B26", txt="#1E2A26", sec="#4C5E57", a1="#2F5D46", a2="#4A4F55", motivo="curvas"),
         "result": dict(bg="#F5F4F0", tit="#1E1E1E", txt="#222222", sec="#5A5A5A", a1="#2F5D46", a2="#5B4B8A", motivo="cuadricula")}
D.iniciar(FOT, temas=TEMAS, curso="Escuela Profesional de Ingeniería Ambiental · Sistema de Información Geográfica", tmp="/tmp/recortes_desliz")
prs = D.prs
F = lambda n: os.path.join(FIG, n)
INF = "Informe del grupo (2026)"
MAPAS = [("fig05_pendiente.png", "Pendiente"), ("fig06_fallas.jpg", "Distancia a fallas"), ("fig07_precipitacion.jpg", "Precipitación anual"), ("fig08_rios.jpg", "Distancia a vías")]


def seccion(s, t, n, txt, y=1.1, w=12.2):
    """Encabezado del modelo: «Sección N:» en letra fina + titular-oración en negrita."""
    text(s, 0.55, y, w, 0.5, f"Sección {n}:", size=24, color=rgb(t["a2"]))
    text(s, 0.55, y + 0.5, w, 0.9, txt, size=28, bold=True, color=rgb(t["tit"]), line=0.95)


def banner(s, x, y, w, h, txt, color, punta="der", size=15, bold=False):
    """Banner con forma de flecha (pentágono) del modelo; el texto va encima, en blanco."""
    b = s.shapes.add_shape(MSO_SHAPE.PENTAGON, Inches(x), Inches(y), Inches(w), Inches(h))
    b.fill.solid(); b.fill.fore_color.rgb = rgb(color); b.line.fill.background(); b.shadow.inherit = False
    b.adjustments[0] = 0.28
    if punta == "izq": b.rotation = 180
    pad_i, pad_d = (0.25, 0.25 + h * 0.3) if punta == "der" else (0.25 + h * 0.3, 0.25)
    text(s, x + pad_i, y + 0.08, w - pad_i - pad_d, h - 0.16, txt, size=size, bold=bold, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE, line=1.02)


def circulo(s, x, y, d, n, color, size=20):
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(d), Inches(d))
    c.fill.solid(); c.fill.fore_color.rgb = BLANCO; c.line.color.rgb = rgb(color); c.line.width = Pt(2.5); c.shadow.inherit = False
    tf = c.text_frame
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = str(n)
    r.font.size = Pt(size); r.font.bold = True; r.font.color.rgb = rgb(color); r.font.name = D.FONT


def linea(s, x1, y1, x2, y2, color, w=1.75):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    ln.line.color.rgb = rgb(color); ln.line.width = Pt(w)


def mapa_tira(s, y, h, nombres=MAPAS, x0=0.55, ancho=12.2, rotulo=True, t=None):
    n = len(nombres); g = 0.15; w = (ancho - g * (n - 1)) / n
    for i, (f, lab) in enumerate(nombres):
        foto(s, f, x0 + i * (w + g), y, w, h, focus=(0.55, 0.45), ruta=F(f))
        if rotulo: text(s, x0 + i * (w + g), y + h + 0.04, w, 0.3, lab, size=13, bold=True, color=rgb(t["tit"]))


# 1. PORTADA (modelo: logo arriba a la izquierda, integrantes en banner-flecha, líneas arriba y abajo)
s, t = nueva("intro", franja=False, motivo_pie=False)
rect(s, 0, 0.18, 13.333, 0.07, t["a1"]); rect(s, 0, 7.25, 13.333, 0.07, t["a1"])
s.shapes.add_picture(D.LOGO_UNAM, Inches(0.55), Inches(0.5), height=Inches(1.3))
s.shapes.add_picture(D.LOGO_SELLO, Inches(2.15), Inches(0.5), height=Inches(1.3))
banner(s, 8.2, 0.5, 5.13, 1.35, [[("INTEGRANTES", {"bold": True, "size": 13})], ["Cansaya Martinez, Yassmyn Esther"], ["Choque Huisa, Maria Isabel"]], t["a1"], punta="izq", size=14)
text(s, 0.8, 2.25, 11.7, 1.6, "Evaluación multicriterio mediante AHP y SIG para la zonificación de la susceptibilidad a deslizamientos en la provincia Mariscal Nieto, Moquegua", size=30, bold=True, color=rgb(t["tit"]), align=PP_ALIGN.CENTER, line=1.0)
text(s, 0.8, 3.95, 11.7, 0.4, "Sistema de Información Geográfica · Docente: Mg. Rojas Briceño, Nilton Beltrán", size=16, color=rgb(t["sec"]), align=PP_ALIGN.CENTER)
mapa_tira(s, 4.6, 2.15, rotulo=False, t=t)
text(s, 0.55, 6.85, 6, 0.35, "Ilo (Moquegua), 2026", size=14, italic=True, color=rgb(t["txt"]))
notes(s, "Presentar el trabajo: zonificar la susceptibilidad a deslizamientos de toda la provincia Mariscal Nieto combinando siete capas con pesos AHP en ArcGIS Pro. Abajo, cuatro de los mapas de criterios que elaboramos.")

# 2. SECCIÓN 1 – el problema (banners-flecha alternados, como la sección 2 del modelo)
s, t = nueva("intro")
seccion(s, t, 1, "Los deslizamientos ya dañan vías, cultivos y viviendas en la provincia")
casos = [("Lambramane (Torata): un deslizamiento activo afecta 250 m de la vía a Chichisquea; peligro muy alto (INGEMMET, 2022).", "der"),
         ("Cuchumbaya: 4 deslizamientos antiguos y 2 recientes (3 y 1,4 ha) en laderas agrícolas con canales agrietados (INGEMMET, 2025).", "izq"),
         ("Samegua y Moquegua: la lluvia del 26/02/2020 generó flujos de detritos y dejó 20 viviendas inhabitables (INGEMMET, 2020).", "der")]
for i, (c, p) in enumerate(casos):
    y = 2.55 + i * 1.32
    x = 0.55 if p == "der" else 3.35
    banner(s, x, y, 9.4, 1.12, c, t["a1"] if i != 1 else t["a2"], punta=p, size=15)
foto(s, "fig01_ubicacion.jpg", 10.1, 2.55, 2.75, 1.12, focus=(0.3, 0.5), ruta=F("fig01_ubicacion.jpg"))
foto(s, "fig05_pendiente.png", 0.55, 3.87, 2.65, 1.12, focus=(0.5, 0.5), ruta=F("fig05_pendiente.png"))
foto(s, "fig06_fallas.jpg", 10.1, 5.19, 2.75, 1.12, focus=(0.5, 0.5), ruta=F("fig06_fallas.jpg"))
cita(s, t, "INGEMMET (2020, 2022, 2025); Mattos (2023). Mapas: elaboración propia.", y=6.62)
notes(s, "Tres casos documentados por INGEMMET. Los estudios existentes son puntuales y con métodos distintos: no permiten comparar laderas de toda la provincia con un mismo criterio. Ese vacío es lo que resuelve una zonificación multicriterio.")

# 3. OBJETIVOS – fila de chevrons OE1 → OE2 → OE3 con el producto de cada uno debajo
s, t = nueva("intro")
seccion(s, t, 1, "¿Qué zonas de Mariscal Nieto son más susceptibles a deslizamientos?")
text(s, 0.55, 2.4, 12.2, 0.6, [[("Objetivo general: ", {"bold": True, "color": rgb(t["a1"])}), "zonificar la susceptibilidad a deslizamientos de la provincia mediante evaluación multicriterio con AHP y SIG."]], size=17, color=rgb(t["txt"]))
oe = [("OE1 · Mapear y estandarizar", "7 subcriterios en escala de 1 a 5", "fig05_pendiente.png"),
      ("OE2 · Jerarquizar y ponderar", "matrices por pares con consistencia aceptable", "graf02_pesos.png"),
      ("OE3 · Zonificar y analizar", "superposición ponderada y análisis territorial", "graf03_altitud.png")]
for i, (a, b, f) in enumerate(oe):
    x = 0.55 + i * 4.15
    ch = s.shapes.add_shape(MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON, Inches(x), Inches(3.2), Inches(4.05), Inches(0.75))
    ch.fill.solid(); ch.fill.fore_color.rgb = rgb([t["a1"], "#3D6B4F", t["a2"]][i]); ch.line.fill.background(); ch.shadow.inherit = False
    text(s, x + (0.45 if i else 0.2), 3.2, 3.3, 0.75, a, size=15, bold=True, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.1, 4.05, 3.9, 0.5, b, size=14, color=rgb(t["txt"]))
    foto(s, f, x + 0.1, 4.6, 3.85, 1.85, focus=(0.5, 0.45), ruta=F(f))
cita(s, t, f"{INF}, introducción.", y=6.62)
notes(s, "La pregunta de investigación y los tres objetivos específicos; debajo de cada uno, su producto: los mapas reclasificados, los pesos AHP y la zonificación analizada por altitud.")

# 4. SECCIÓN 2 – antecedentes (tabla APA + artículo guía destacado)
s, t = nueva("intro")
seccion(s, t, 2, "El artículo guía también encontró que la pendiente es el factor principal")
text(s, 0.55, 2.45, 8.6, 0.6, [[("Tabla 1", {"bold": True})], [("Antecedentes con AHP y SIG", {"italic": True})]], size=14, color=rgb(t["txt"]))
tabla(s, t, 0.55, 3.05, 8.6, [["Estudio", "Zona", "Hallazgo"], ["Cargua et al. (2024)", "Carretera Puyo-Tena, Ecuador (153,52 km²)", "Pendiente 28,1 %; ríos 18,7 %; fallas 6,3 %; RC = 0,0039"],
      ["Rivera et al. (2025)", "Cuenca del Utcubamba, Perú", "Pendiente 23,96 %; RC = 0,085"], ["Ronda et al. (2024)", "Valle de Ticsani, Perú", "Los ríos sí pesan en los deslizamientos"],
      ["Mattos (2023)", "Cerro Cruz del Siglo, Torata", "Susceptibilidad muy alta en laderas"]], [2.2, 2.9, 3.5], size=13, alto=0.6)
vline(s, 9.55, 2.45, 4.0, "#C9CCC4", 1.2)
text(s, 9.85, 2.45, 3.0, 0.4, "ARTÍCULO GUÍA", size=14, bold=True, color=rgb(t["a1"]))
text(s, 9.85, 2.85, 3.0, 2.0, "Cargua et al. (2024): 6 variables a 12,5 m, AHP y superposición ponderada en una carretera amazónica.", size=15, color=rgb(t["txt"]))
foto(s, "graf02_pesos.png", 9.85, 4.7, 3.0, 1.75, focus=(0.4, 0.4), ruta=F("graf02_pesos.png"))
cita(s, t, "Cargua et al. (2024); Rivera et al. (2025); Ronda et al. (2024); Mattos (2023).", y=6.62)
notes(s, "El artículo guía (Cargua et al., 2024) usó seis variables y AHP; allí la pendiente fue lo más importante (28,1 %) y las fallas lo menos (6,3 %). Rivera et al. (2025) en el Utcubamba y Ronda et al. (2024) en Ticsani sirven para comparar.")

# 5. SECCIÓN 3 – área de estudio (mapa grande + ficha con líneas finas)
s, t = nueva("metodo")
encajar(s, F("fig01_ubicacion.jpg"), 0.3, 1.05, 8.4, 5.9, alinear="izq")
text(s, 8.95, 1.1, 4.1, 0.5, "Sección 3:", size=24, color=rgb(t["a2"]))
text(s, 8.95, 1.6, 4.1, 0.9, "Una provincia de la costa a la puna", size=26, bold=True, color=rgb(t["tit"]), line=0.95)
ficha = [("Superficie", "8 671,58 km²"), ("Población (2017)", "85 349 hab."), ("Altitud", "497 a 5 564 m s. n. m."), ("Pendiente", "media 12,1°; máx. 77,8°"),
         ("Lluvia anual", "1,4 a 645 mm"), ("Cobertura", "47 % tierra desnuda; 1,5 % agrícola")]
for i, (a, b) in enumerate(ficha):
    y = 2.7 + i * 0.6
    text(s, 8.95, y, 1.9, 0.5, a, size=14, color=rgb(t["sec"])); text(s, 10.8, y, 2.3, 0.5, b, size=15, bold=True, color=rgb(t["tit"]))
    hline(s, 8.95, y + 0.5, 4.1, "#C9CCC4", 1)
cita(s, t, "MINAM (2020); WorldClim (Fick y Hijmans, 2017). Mapa: elaboración propia (INEI).", x=8.95, y=6.4, w=4.1)
notes(s, "Mariscal Nieto va de 497 a 5564 m: pampas costeras casi sin lluvia (1,4 mm) hasta la zona altoandina (645 mm). Se eligió por ese gradiente, sus fallas, sus valles irrigados y los deslizamientos documentados.")

# 6. METODOLOGÍA – pasos numerados en círculo unidos por flechas (sección 3 del modelo)
s, t = nueva("metodo")
seccion(s, t, 3, "De siete capas a un mapa de susceptibilidad en cuatro pasos")
pasos = [("Datos de entrada", "DEM, fallas, lluvia (WorldClim), ríos, arcilla (SoilGrids), cobertura y vías"),
         ("Estandarizar", "Proyección WGS 84 / UTM 19S, celda de 30 m y reclasificación de 1 a 5"),
         ("Ponderar con AHP", "Comparación por pares de 2 evaluadoras, media geométrica y RC ≤ 0,10"),
         ("Superponer", "Weighted Overlay: 2 submodelos y el modelo final en ArcGIS Pro")]
for i, (a, b) in enumerate(pasos):
    x = 0.55 + i * 3.15
    rect(s, x, 2.6, 2.75, 3.6, "#FFFFFF", line="#B8C4BC")
    circulo(s, x + 0.97, 2.8, 0.8, i + 1, t["a1"], size=24)
    text(s, x + 0.15, 3.75, 2.45, 0.5, a, size=17, bold=True, color=rgb(t["tit"]), align=PP_ALIGN.CENTER)
    text(s, x + 0.15, 4.3, 2.45, 1.8, b, size=14, color=rgb(t["txt"]), align=PP_ALIGN.CENTER)
    if i < 3: flecha(s, x + 2.78, 4.05, 0.34, 0.5, t["a2"])
cita(s, t, f"{INF}, sección III y figura 2. Saaty (1977); Poggio et al. (2021).", y=6.62)
notes(s, "Uno: siete capas de entrada. Dos: todo a WGS 84 UTM 19S con celda de 30 m y reclasificado de 1 (muy baja) a 5 (muy alta). Tres: AHP con matrices de comparación por pares de dos evaluadoras. Cuatro: superposición ponderada en ArcGIS Pro.")

# 7. CRITERIOS – la tabla jerárquica del informe a todo ancho
s, t = nueva("metodo")
seccion(s, t, 3, "Cinco criterios y siete subcriterios, cada uno en cinco clases")
encajar(s, F("fig03_jerarquia_ahp.png"), 0.55, 2.5, 5.6, 3.9, alinear="izq")
vline(s, 6.4, 2.5, 3.9, "#C9CCC4", 1.2)
encajar(s, F("fig04_esquema_jerarquico.png"), 6.65, 2.4, 6.2, 4.15, alinear="der")
cita(s, t, f"{INF}, figuras 3 y 4. Elaboración propia.", y=6.62)
notes(s, "Leer de izquierda a derecha: criterio, subcriterio y los rangos de cada clase, de muy baja (1) a muy alta (5). Por ejemplo, pendiente de 45° o más es muy alta; estar a menos de 200 m de una falla también.")

# 8. MAPAS DE CRITERIOS – cuatro mapas en fila (N cosas = N imágenes)
s, t = nueva("metodo")
seccion(s, t, 3, "Cada criterio se convirtió en un mapa reclasificado de 1 a 5")
mapa_tira(s, 2.4, 3.75, t=t)
cita(s, t, f"{INF}, figuras 5 a 8. Mapas de elaboración propia en ArcGIS Pro (WGS 84 / UTM 19S).", y=6.62)
notes(s, "Cuatro de los siete mapas: pendiente, distancia a fallas, precipitación anual y distancia a vías. Todos usan la misma escala de 1 a 5 para poder sumarlos.")

# 9. CLASES POR SUBCRITERIO – gráfico del informe + lectura
s, t = nueva("result")
seccion(s, t, 4, "La lluvia marca el mayor contraste entre la costa y la puna", w=12.2)
encajar(s, F("graf01_clases_por_subcriterio.png"), 0.4, 2.4, 8.3, 4.15, alinear="izq")
lec = [("37,44 %", "del área tiene lluvia alta o muy alta"), ("11,96 %", "tiene pendiente alta o muy alta"), ("10,09 %", "está a alta o muy alta cercanía de fallas")]
for i, (a, b) in enumerate(lec):
    y = 2.5 + i * 1.3
    text(s, 9.0, y, 3.9, 0.6, a, size=28, bold=True, color=rgb(t["a1"])); text(s, 9.0, y + 0.58, 3.9, 0.5, b, size=15, color=rgb(t["txt"]))
    hline(s, 9.0, y + 1.12, 3.9, "#C9CCC4", 1)
cita(s, t, f"{INF}, gráfico 1 y conclusiones.", y=6.62)
notes(s, "El gráfico muestra cuánta área cae en cada clase. La precipitación es la que más área tiene en clases altas (37,44 %), porque sube fuerte hacia la zona altoandina.")

# 10. AHP – matriz consolidada (tabla) + consistencia
s, t = nueva("result")
seccion(s, t, 4, "La pendiente pesa 2,4 veces más que las fallas")
text(s, 0.55, 2.45, 9, 0.6, [[("Tabla 2", {"bold": True})], [("Matriz consolidada de comparación por pares", {"italic": True})]], size=14, color=rgb(t["txt"]))
tabla(s, t, 0.55, 3.05, 9.0, [["Criterio", "Topo.", "Geol.", "Hidro.", "Edáf.", "Antróp.", "Peso"],
      ["Topográfico", "1,000", "2,449", "2,000", "3,000", "4,472", "0,3895"], ["Geológico", "0,408", "1,000", "2,000", "2,449", "3,000", "0,2446"],
      ["Hidroclimático", "0,500", "0,500", "1,000", "2,000", "2,449", "0,1783"], ["Edáfico", "0,333", "0,408", "0,500", "1,000", "2,000", "0,1147"],
      ["Antrópico", "0,224", "0,333", "0,408", "0,500", "1,000", "0,0728"]], [2.0, 1.15, 1.15, 1.15, 1.15, 1.15, 1.25], size=14, alto=0.52)
vline(s, 9.95, 2.45, 3.9, "#C9CCC4", 1.2)
for i, (a, b) in enumerate([("λmáx", "5,108"), ("IC", "0,027"), ("RC", "0,024")]):
    y = 2.5 + i * 0.95
    text(s, 10.25, y, 1.2, 0.6, a, size=18, color=rgb(t["sec"])); text(s, 11.2, y - 0.05, 1.7, 0.7, b, size=28, bold=True, color=rgb(t["a1"] if a == "RC" else t["tit"]))
text(s, 10.25, 5.4, 2.7, 0.9, "RC ≤ 0,10: los juicios son consistentes", size=15, italic=True, color=rgb(t["txt"]))
cita(s, t, f"Saaty (1977); {INF}, tabla 20. Media geométrica de las dos evaluadoras.", y=6.62)
notes(s, "Cada celda dice cuántas veces es más importante la fila que la columna. La pendiente es 2,449 veces más importante que lo geológico y 4,472 que lo antrópico. La razón de consistencia, 0,024, está muy por debajo del límite de 0,10.")

# 11. PESOS FINALES – gráfico nativo de barras horizontales
s, t = nueva("result")
seccion(s, t, 4, "Pendiente y fallas reúnen el 63,4 % del peso del modelo")
cd = CategoryChartData(); cd.categories = ["Pendiente", "Distancia a fallas", "Precipitación anual", "Arcilla (30–60 cm)", "Cobertura y uso", "Distancia a ríos", "Distancia a vías"]
cd.add_series("%", [38.95, 24.46, 12.66, 11.47, 5.17, 5.17, 2.11])
ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.45), Inches(2.35), Inches(8.4), Inches(4.2), cd).chart
D.estilo_grafico(ch, t, 14); ch.category_axis.reverse_order = True; ch.category_axis.format.line.color.rgb = rgb("#B8C4BC")
pl = ch.plots[0]; pl.gap_width = 45; pl.has_data_labels = True; pl.data_labels.font.size = Pt(15); pl.data_labels.font.bold = True
pl.data_labels.number_format = '0.00" %"'; pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
for i, pt in enumerate(pl.series[0].points):
    pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(t["a1"] if i < 2 else "#9AA39D")
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
text(s, 9.2, 2.4, 3.7, 0.4, "Frente al artículo guía", size=17, bold=True, color=rgb(t["tit"]))
tabla(s, t, 9.2, 2.9, 3.7, [["Factor", "Guía", "Aquí"], ["Pendiente", "28,1 %", "38,95 %"], ["Fallas", "6,3 %", "24,46 %"], ["Ríos", "18,7 %", "5,17 %"]], [1.4, 1.1, 1.2], size=14, alto=0.5)
text(s, 9.2, 5.0, 3.7, 1.4, "En Moquegua los sismos pueden activar deslizamientos y las fallas son el único subcriterio geológico.", size=14, color=rgb(t["txt"]))
cita(s, t, f"{INF}, tabla 22; Cargua et al. (2024). Peso global = peso del criterio × peso local.", y=6.62)
notes(s, "Peso global de cada subcriterio. Lo nuevo frente al artículo guía: las fallas pasan del último lugar (6,3 %) al segundo (24,46 %) y los ríos bajan de 18,7 % a 5,17 %.")

# 12. ZONIFICACIÓN – árbol de resultados (sección 4 del modelo)
s, t = nueva("result")
seccion(s, t, 4, "El 87 % de la provincia resultó de susceptibilidad baja o muy baja")
raiz_x, raiz_w = 4.9, 3.5
rect(s, raiz_x, 2.4, raiz_w, 0.75, t["a1"])
text(s, raiz_x, 2.4, raiz_w, 0.75, "8 632,98 km² evaluados", size=18, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
clases = [("Muy baja", "1 717,09 km²", "19,89 %"), ("Baja", "5 833,20 km²", "67,57 %"), ("Moderada", "1 082,45 km²", "12,54 %"), ("Alta", "0,24 km²", "< 0,01 %"), ("Muy alta", "0,00 km²", "0,00 %")]
linea(s, raiz_x + raiz_w / 2, 3.15, raiz_x + raiz_w / 2, 3.45, t["a2"]); linea(s, 1.65, 3.45, 11.65, 3.45, t["a2"])
for i, (c, a, p) in enumerate(clases):
    x = 0.55 + i * 2.5; cx = x + 1.1
    linea(s, cx, 3.45, cx, 3.75, t["a2"])
    rect(s, x, 3.75, 2.2, 0.6, "#FFFFFF", line=t["a1"] if c == "Moderada" else "#9AA39D")
    text(s, x, 3.75, 2.2, 0.6, c, size=16, bold=True, color=rgb(t["tit"]), align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x, 4.45, 2.2, 0.5, p, size=24, bold=True, color=rgb(t["a1"] if c == "Moderada" else t["tit"]), align=PP_ALIGN.CENTER)
    text(s, x, 4.95, 2.2, 0.4, a, size=14, color=rgb(t["sec"]), align=PP_ALIGN.CENTER)
text(s, 0.55, 5.55, 12.2, 0.9, [[("Ojo: ", {"bold": True, "color": rgb(t["a2"])}), "ArcGIS agrupó los niveles 4 y 5 en 3. Repitiendo el cálculo con los cinco niveles, la clase moderada sube a 24,10 % y la alta a 1,58 % (136,51 km²): el mapa es un orden de prioridad, no una medida del peligro."]], size=15, color=rgb(t["txt"]))
cita(s, t, f"{INF}, tabla 23 y sección 4.3. Calculado en la tabla de atributos del mapa final.", y=6.62)
notes(s, "La mayor parte es baja (67,57 %) o muy baja (19,89 %); moderada 12,54 %; alta casi nada; muy alta no aparece. Explicar por qué: la herramienta agrupó niveles. Con cinco niveles, la moderada sube a 24,10 % y la alta a 1,58 %. [Falta insertar en el informe el mapa final de zonificación (figura 14).]")

# 13. ALTITUD – gráfico del informe a la derecha, lectura a la izquierda
s, t = nueva("result")
seccion(s, t, 4, "Entre 3 000 y 4 000 m se concentra la susceptibilidad moderada")
encajar(s, F("graf03_altitud.png"), 5.0, 2.35, 7.9, 4.2, alinear="der")
lec = [("39,9 %", "del área entre 3 000 y 4 000 m es moderada"), ("19,7°", "de pendiente media: valles encajonados"), ("< 5 %", "de área moderada por debajo de 2 000 m")]
for i, (a, b) in enumerate(lec):
    y = 2.45 + i * 1.3
    text(s, 0.55, y, 4.2, 0.6, a, size=30, bold=True, color=rgb(t["a1"])); text(s, 0.55, y + 0.62, 4.2, 0.5, b, size=15, color=rgb(t["txt"]))
    hline(s, 0.55, y + 1.15, 4.2, "#C9CCC4", 1)
cita(s, t, f"{INF}, gráfico 3. En la provincia, el relieve influye más que la lluvia.", y=6.62)
notes(s, "Entre 3000 y 4000 m están los valles más encajonados (Cuchumbaya, San Cristóbal), con 19,7° de pendiente media. Más arriba llueve más del doble, pero el terreno es más suave y la clase moderada baja a 7,3 %.")

# 14. VALIDACIÓN – barras de % de área moderada alrededor de cada deslizamiento vs. promedio
s, t = nueva("result")
seccion(s, t, 4, "El mapa acierta en Cuchumbaya y Lambramane")
cd = CategoryChartData(); cd.categories = ["Cuchumbaya, reciente 1", "Cuchumbaya, reciente 2", "Lambramane, Torata", "Cerro Cruz del Siglo", "Promedio provincial", "Pampa Jaguay 1", "Pampa Jaguay 2"]
cd.add_series("%", [53.5, 44.7, 24.6, 13.6, 12.5, 6.4, 0.0])
ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.45), Inches(2.35), Inches(8.0), Inches(4.2), cd).chart
D.estilo_grafico(ch, t, 14); ch.category_axis.reverse_order = True; ch.category_axis.format.line.color.rgb = rgb("#B8C4BC")
pl = ch.plots[0]; pl.gap_width = 45; pl.has_data_labels = True; pl.data_labels.font.size = Pt(14); pl.data_labels.font.bold = True
pl.data_labels.number_format = '0.0" %"'; pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
for i, pt in enumerate(pl.series[0].points):
    pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(t["a1"] if i < 3 else ("#4A4F55" if i == 4 else "#9AA39D"))
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
text(s, 8.85, 2.4, 4.05, 3.9, [[("Área moderada o mayor ", {"bold": True, "color": rgb(t["tit"])}), "en un radio de 500 m de cada deslizamiento conocido."],
                              [("Pampa Jaguay ", {"bold": True, "color": rgb(t["a2"])}), "falla por rocas poco consolidadas de la Formación Moquegua, que no se incluyeron."],
                              [("Huaicos ", {"bold": True, "color": rgb(t["a2"])}), "de Samegua: los 24 puntos quedaron en clase baja; necesitan otro estudio."]], size=15, color=rgb(t["txt"]))
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(10)
cita(s, t, f"{INF}, tabla 24. INGEMMET (2020, 2022, 2025); Mattos (2023). Cuchumbaya: ubicación aproximada.", y=6.62)
notes(s, "Validación preliminar con seis deslizamientos conocidos: los dos de Cuchumbaya y el de Lambramane superan el promedio provincial (12,5 %). Pampa Jaguay no, porque allí manda el tipo de roca, que no está en el modelo.")

# 15. CONCLUSIONES – cuatro ideas numeradas + mapa a sangre
s, t = nueva("intro")
foto(s, "fig05_pendiente.png", 9.3, 0.96, 4.033, 6.54, focus=(0.55, 0.5), ruta=F("fig05_pendiente.png"))
text(s, 0.55, 1.1, 8.4, 0.5, "Sección 5:", size=24, color=rgb(t["a2"]))
text(s, 0.55, 1.6, 8.4, 0.6, "Conclusiones", size=30, bold=True, color=rgb(t["tit"]))
con = ["Las zonas más susceptibles son laderas de 25° o más cerca de fallas, entre 2 000 y 4 000 m.",
       "Siete subcriterios se mapearon y estandarizaron en una escala de 1 a 5.",
       "La ponderación AHP fue consistente (RC = 0,024): pendiente y fallas suman 63,4 %.",
       "El mapa coincide con Cuchumbaya y Lambramane; no con Pampa Jaguay."]
for i, c in enumerate(con):
    y = 2.45 + i * 1.02
    text(s, 0.55, y, 0.6, 0.8, str(i + 1), size=34, bold=True, color=rgb(t["a1"]))
    text(s, 1.25, y + 0.08, 7.7, 0.9, c, size=18, color=rgb(t["txt"]), line=1.02)
    if i < 3: hline(s, 0.55, y + 0.94, 8.4, "#C9CCC4", 1)
cita(s, t, f"{INF}, sección V.", y=6.65, w=8.4)
notes(s, "Cerrar con las cuatro conclusiones. Recordar que el mapa ordena prioridades; no mide el peligro.")

# 16. RECOMENDACIONES – cascada de banners-flecha
s, t = nueva("intro")
seccion(s, t, 5, "Cinco recomendaciones para mejorar el modelo")
rec = ["Repetir los submodelos y el modelo final conservando los cinco niveles (y alinear la arcilla con Snap Raster)",
       "Incorporar la litología de INGEMMET como subcriterio geológico",
       "Completar la red vial y contrastar la lluvia de WorldClim con estaciones del SENAMHI",
       "Validar con el inventario de GEOCATMIN mediante la curva ROC",
       "Priorizar estudios de detalle y control del riego en Cuchumbaya y Torata"]
for i, r in enumerate(rec):
    y = 2.45 + i * 0.82
    banner(s, 0.55 + i * 0.35, y, 8.9 - i * 0.35, 0.7, f"{i + 1}.  {r}", t["a1"] if i % 2 == 0 else t["a2"], size=14)
foto(s, "fig06_fallas.jpg", 10.0, 2.45, 2.9, 4.0, focus=(0.5, 0.45), ruta=F("fig06_fallas.jpg"))
cita(s, t, f"{INF}, sección VI.", y=6.65)
notes(s, "Las recomendaciones van de lo técnico (repetir el modelo con cinco niveles, sumar litología) a lo práctico (validar con GEOCATMIN y priorizar Cuchumbaya y Torata).")

# 17. VIDEO (si existe)
VIDEO = os.path.join(BASE, "entregables", "Video_Deslizamientos_v1.mp4")
if os.path.exists(VIDEO):
    s, t = nueva("metodo")
    titulo = D.titulo; titulo(s, t, "Video de repaso: cómo se hace un mapa con AHP", "30 segundos para recordar")
    s.shapes.add_movie(VIDEO, Inches(2.58), Inches(2.3), Inches(8.18), Inches(4.6), poster_frame_image=os.path.join(FOT, "video_poster.jpg"), mime_type="video/mp4")

# 18. REFERENCIAS
refs = ["Cargua, C. J., Espin, R., Valencia, B. G., Simbaña, M., Araujo, S., Cornejo, C., & Ocampos, A. (2024). Análisis de susceptibilidad a deslizamientos empleando el proceso de jerarquía analítica en una carretera amazónica del Ecuador. La Granja, 39(1), 116-136. https://doi.org/10.17163/lgr.n39.2024.07",
        "Fick, S. E., & Hijmans, R. J. (2017). WorldClim 2: New 1-km spatial resolution climate surfaces for global land areas. International Journal of Climatology, 37(12), 4302-4315. https://doi.org/10.1002/joc.5086",
        "Instituto Geológico, Minero y Metalúrgico. (2020). Evaluación geológica-geodinámica de los flujos de detritos del 26/02/2020 en Samegua y Moquegua (Informe Técnico N.° A7079).",
        "Instituto Geológico, Minero y Metalúrgico. (2022). Evaluación de peligros geológicos por deslizamiento en el sector Lambramane, Torata (Informe Técnico N.° A7226).",
        "Instituto Geológico, Minero y Metalúrgico. (2025). Evaluación de peligros geológicos por deslizamiento en Cuchumbaya (Informe Técnico N.° A7705). https://hdl.handle.net/20.500.12544/5338",
        "Mattos, M. L. (2023). Evaluación de zonas susceptibles a deslizamientos en suelos volcanoclásticos en el sector «Cerro Cruz del Siglo», Torata - Moquegua [Tesis de título profesional, UNSAAC].",
        "Ministerio del Ambiente. (2020). Moquegua [Dossier regional]. SINIA.",
        "Poggio, L., de Sousa, L. M., Batjes, N. H., Heuvelink, G. B. M., Kempen, B., Ribeiro, E., & Rossiter, D. (2021). SoilGrids 2.0. SOIL, 7(1), 217-240. https://doi.org/10.5194/soil-7-217-2021",
        "Rivera, C. A., Valqui-Reina, S. V., García-Naranjo, L. F., et al. (2025). Geospatial landslide risk mapping using AHP and GIS: A case study of the Utcubamba River Basin, Peru. Applied Sciences, 15(17), 9423. https://doi.org/10.3390/app15179423",
        "Ronda, G., Santi, P., Pope, I. E., Vargas Luque, A. L., & Barriga Paria, C. J. (2024). Linking Inca terraces with landslide occurrence in the Ticsani Valley, Peru. Geosciences, 14(11), 315. https://doi.org/10.3390/geosciences14110315",
        "Saaty, T. L. (1977). A scaling method for priorities in hierarchical structures. Journal of Mathematical Psychology, 15(3), 234-281. https://doi.org/10.1016/0022-2496(77)90033-5",
        "Soil Science Division Staff. (2017). Soil survey manual (USDA Handbook 18). Government Printing Office.",
        "Vásquez Acuña, J. M., & Estrada Mendoza, M. (2023). A comparative study of the bivariate statistical methods and the Analytical Hierarchical Process for the assessment of mass movement susceptibility: The LM-116 Road - Peru. Rudarsko-geološko-naftni zbornik, 38(1), 149-166. https://doi.org/10.17794/rgn.2023.1.13"]
for k, bl in enumerate([refs[:7], refs[7:]]):
    s, t = nueva("intro")
    D.titulo(s, t, "Referencias" + ("" if k == 0 else " (cont.)"))
    text(s, 0.55, 1.95, 9.2, 4.9, [[r] for r in bl], size=13, color=rgb(t["txt"]), line=1.0)
    for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(6)
    f, lab = MAPAS[2 + k]
    foto(s, f, 10.1, 1.95, 2.8, 4.6, focus=(0.55, 0.45), ruta=F(f))
    notes(s, "Referencias en APA 7, las mismas del informe.")

prs.save(OUT); print("OK", OUT, len(prs.slides), "diapositivas")
