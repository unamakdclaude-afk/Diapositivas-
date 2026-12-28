"""Monitoreo ornitológico – humedal Boca del Río, Ilo (diciembre de 2026). Daniel, 2026-12-28. Sin video (pedido).
Sigue la ESTRUCTURA del modelo «Green Black and White Illustrated Forest» (banda superior con número romano y golondrinas,
recuadros de texto, tablas y fotos) con la paleta del repo. Datos y fotos SOLO del informe del grupo.
Uso: python3 generador_aves_dic_v1.py <salida.pptx>
"""
import os, sys, math
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "plantillas", "generador-pptx"))
import deck_base as D
from deck_base import text, rect, hline, vline, notes, cita, tabla, foto, encajar, rgb, flecha
from paleta import BLANCO
from PIL import Image, ImageDraw
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION

BASE = os.path.join(AQUI, ".."); FOT = os.path.join(BASE, "material-de-apoyo", "fotos-deck")
OUT = sys.argv[1] if len(sys.argv) > 1 else "Aves_dic_v1.pptx"
TEMAS = {"humedal": dict(bg="#F3F5F1", tit="#1D3A33", txt="#1B2A2B", sec="#4C6163", a1="#2F5D46", a2="#4A4F55", motivo="juncos")}
D.iniciar(FOT, temas=TEMAS, curso="Escuela Profesional de Ingeniería Ambiental · Gestión Ambiental", tmp="/tmp/recortes_aves")
prs = D.prs
BANDA = "#234A3A"; CAJA = "#E2EBE4"; INF = "Informe del grupo (2026)"
F = lambda n: os.path.join(FOT, n)


def golondrinas(ancho_px, alto_px, n=3, espejo=False):
    """Golondrinas en silueta blanca (dibujadas por nosotros), como los adornos del modelo."""
    im = Image.new("RGBA", (ancho_px, alto_px), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k in range(n):
        s = alto_px * (0.42 - 0.09 * k); cx = ancho_px * (0.25 + 0.3 * k); cy = alto_px * (0.55 - 0.12 * (k % 2))
        pts = [(cx - s, cy - s * 0.15), (cx - s * 0.35, cy - s * 0.05), (cx, cy - s * 0.35), (cx + s * 0.1, cy), (cx + s * 0.95, cy - s * 0.55),
               (cx + s * 0.3, cy + s * 0.12), (cx + s * 0.55, cy + s * 0.65), (cx + s * 0.05, cy + s * 0.25), (cx - s * 0.25, cy + s * 0.7),
               (cx - s * 0.2, cy + s * 0.15)]
        d.polygon(pts, fill=(255, 255, 255, 215 - 40 * k))
    if espejo: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    out = os.path.join(D.TMP, f"golond_{ancho_px}_{alto_px}_{n}_{espejo}.png"); im.save(out); return out


def nueva(titulo_banda, kicker=None):
    """Diapositiva con la banda del modelo: título romano centrado y golondrinas a ambos lados; logo UNAM a la derecha."""
    s = prs.slides.add_slide(D.BLANK); D.NUM[0] += 1; t = D.T["humedal"]
    s.background.fill.solid(); s.background.fill.fore_color.rgb = rgb(t["bg"])
    rect(s, 0, 0, 13.333, 1.05, BANDA)
    s.shapes.add_picture(golondrinas(420, 140), Inches(0.2), Inches(0.05), height=Inches(0.95))
    s.shapes.add_picture(golondrinas(420, 140, espejo=True), Inches(10.15), Inches(0.05), height=Inches(0.95))
    text(s, 2.6, 0.08, 8.1, 0.9, titulo_banda, size=30, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    rect(s, 12.25, 0.17, 0.95, 0.72, "#FFFFFF"); s.shapes.add_picture(D.LOGO_UNAM, Inches(12.33), Inches(0.21), height=Inches(0.64))
    s.shapes.add_picture(D.motivo("juncos", t["a1"], 0.6), 0, D.SH - Inches(0.6), D.SW, Inches(0.6))
    text(s, 12.55, 7.08, 0.6, 0.35, str(D.NUM[0]), size=13, bold=True, color=rgb(t["sec"]), align=PP_ALIGN.RIGHT)
    if kicker: text(s, 0.55, 1.2, 12.2, 0.45, kicker, size=20, bold=True, color=rgb(t["a1"]))
    return s, t


def caja(s, t, x, y, w, h, titulo, cuerpo, size=15):
    rect(s, x, y, w, h, CAJA)
    text(s, x + 0.18, y + 0.12, w - 0.36, h - 0.24, [[(titulo, {"bold": True, "color": rgb(t["tit"]), "size": size + 2})]] + [[c] for c in cuerpo], size=size, color=rgb(t["txt"]), line=1.04)


def barras(s, t, x, y, w, h, cats, vals, colores, suf="", size=14):
    cd = CategoryChartData(); cd.categories = cats; cd.add_series("v", vals)
    ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    D.estilo_grafico(ch, t, size); ch.category_axis.reverse_order = True; ch.category_axis.format.line.color.rgb = rgb("#B8C4BC")
    pl = ch.plots[0]; pl.gap_width = 45; pl.has_data_labels = True
    for i, (pt, v) in enumerate(zip(pl.series[0].points, vals)):
        pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(colores[i % len(colores)])
        tf = pt.data_label.text_frame; tf.text = f"{v}{suf[:-1] if (v == 1 and suf.endswith('s')) else suf}"
        for r in tf.paragraphs[0].runs: r.font.size = Pt(size); r.font.bold = True; r.font.name = D.FONT
        pt.data_label.position = XL_LABEL_POSITION.OUTSIDE_END
    ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
    return ch


ESPECIES = [("pato_gargantilla.jpg", "Pato gargantilla", "Anas bahamensis", "Solo mañana"), ("cormoran_neotropical.jpg", "Cormorán neotropical", "Nannopterum brasilianum", "Solo mañana"),
            ("cormoran_guanay.jpg", "Cormorán guanay", "Leucocarbo bougainvilliorum", "Solo tarde"), ("pelicano_peruano.jpg", "Pelícano peruano", "Pelecanus thagus", "Ambas"),
            ("garza_nivea.jpg", "Garza nívea", "Egretta thula", "Ambas"), ("huaco_comun.jpg", "Huaco común", "Nycticorax nycticorax", "Solo tarde"),
            ("gallineta_comun.jpg", "Gallineta común", "Gallinula galeata", "Ambas"), ("gallinazo_cabeza_roja.jpg", "Gallinazo de cabeza roja", "Cathartes aura", "Solo tarde"),
            ("zarapito_trinador.jpg", "Zarapito trinador americano", "Numenius hudsonicus", "Solo tarde"), ("gaviota_franklin.jpg", "Gaviota de Franklin", "Leucophaeus pipixcan", "Ambas"),
            ("gaviota_peruana.jpg", "Gaviota peruana", "Larus belcheri", "Solo tarde"), ("gaviota_dominicana.jpg", "Gaviota dominicana", "Larus dominicanus", "Solo tarde"),
            ("gaviotin_elegante.jpg", "Gaviotín elegante", "Thalasseus elegans", "Solo tarde"), ("rayador_americano.jpg", "Rayador americano", "Rynchops niger", "Solo tarde")]


def ficha_especie(s, t, f, nom, cien, reg, x, y, w, h, size=13):
    foto(s, f, x, y, w, h, focus=(0.5, 0.45))
    rect(s, x, y, w, 0.34, BANDA)
    text(s, x + 0.06, y, w - 0.12, 0.34, nom.upper(), size=size - 1, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x, y + h + 0.03, w, 0.32, [[(cien, {"italic": True}), f" · {reg}"]], size=size - 1, color=rgb(t["sec"]), align=PP_ALIGN.CENTER)


# 1. PORTADA (modelo: año, universidad, título en recuadro blanco, datos del curso, aves a los lados)
s = prs.slides.add_slide(D.BLANK); D.NUM[0] += 1; t = D.T["humedal"]
s.background.fill.solid(); s.background.fill.fore_color.rgb = rgb(BANDA)
foto(s, "pelicanos_gaviotas.jpg", 9.0, 0, 4.333, 7.5, focus=(0.5, 0.5))
rect(s, 0.35, 0.3, 1.0, 0.85, "#FFFFFF"); s.shapes.add_picture(D.LOGO_UNAM, Inches(0.42), Inches(0.36), height=Inches(0.72))
rect(s, 7.55, 0.3, 0.95, 0.9, "#FFFFFF"); s.shapes.add_picture(D.LOGO_SELLO, Inches(7.62), Inches(0.34), height=Inches(0.82))
text(s, 1.5, 0.28, 6.0, 1.05, [["«Año de la Esperanza y el Fortalecimiento de la Democracia»"], ["UNIVERSIDAD NACIONAL DE MOQUEGUA"], ["Facultad de Ingeniería y Arquitectura · Escuela Profesional de Ingeniería Ambiental"]], size=12, color=BLANCO, align=PP_ALIGN.CENTER, line=1.05)
rect(s, 0.55, 1.55, 8.0, 2.3, "#FFFFFF")
text(s, 0.75, 1.62, 7.6, 2.15, "Monitoreo ornitológico de la riqueza y composición de las aves, con énfasis en su hábitat, origen y alimentación, en el humedal Boca del Río, Ilo – Moquegua", size=23, bold=True, color=rgb(BANDA), align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line=1.0)
s.shapes.add_picture(golondrinas(420, 140), Inches(0.55), Inches(4.05), height=Inches(0.7))
datos = [("Curso:", "Gestión Ambiental"), ("Docente:", "Dr. Rivera Campano, Milko Raúl"), ("Presentado por:", "Cansaya Martinez, Yassmyn Esther"), ("", "Choque Huisa, Maria Isabel"), ("", "Peralta Rodriguez, Lucero Shail")]
for i, (a, b) in enumerate(datos):
    y = 4.85 + i * 0.36
    text(s, 0.7, y, 2.0, 0.35, a, size=14, bold=True, color=rgb("#C9DCCD")); text(s, 2.7, y, 5.8, 0.35, b, size=14, color=BLANCO)
text(s, 0.7, 6.85, 7.8, 0.35, "Ilo – Perú · diciembre de 2026", size=13, italic=True, color=rgb("#DCE6DE"))
notes(s, "Presentar el monitoreo de diciembre: el mismo humedal y la misma metodología que en octubre, para comparar. Foto: pelícanos y gaviotas en la desembocadura, 24/12/2026 (propia).")

# 2. INTRODUCCIÓN (modelo: foto grande a la izquierda y párrafo)
s, t = nueva("INTRODUCCIÓN")
foto(s, "bandada_sedimentos.jpg", 0.55, 1.35, 5.3, 5.4, focus=(0.5, 0.5))
text(s, 6.25, 1.5, 6.6, 4.9, [["El humedal Boca del Río, en la desembocadura del río Osmore, reúne en poco espacio agua dulce, salobre, vegetación palustre y playa marina."],
                             ["Está rodeado por la expansión urbana y por actividades productivas, por lo que necesita una línea base de las aves que lo usan."],
                             ["Este trabajo repite en diciembre el monitoreo de octubre de 2026, con la misma metodología, para ver cómo cambia la composición de especies."]], size=19, color=rgb(t["txt"]), line=1.12)
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(14)
cita(s, t, f"{INF}, sección 1.1. Foto: bandada sobre los bancos de sedimento, 04/12/2026 (propia).", x=6.25, y=6.4, w=6.6)
notes(s, "Por qué este humedal y por qué repetir el monitoreo: es un mosaico de hábitats en plena ciudad, y comparar octubre con diciembre muestra qué especies se mantienen y cuáles cambian.")

# 3. I. INTRODUCCIÓN: justificación, objetivos, hipótesis y preguntas (cuatro recuadros, como el modelo)
s, t = nueva("I. INTRODUCCIÓN")
caja(s, t, 0.55, 1.3, 6.05, 2.55, "1.1 Justificación", ["Aplica en campo las técnicas de inventario y de ecología de comunidades.", "Aporta una línea base para proteger un humedal rodeado por la ciudad."], size=14)
caja(s, t, 6.75, 1.3, 6.05, 2.55, "1.2 Objetivo general", ["Determinar la riqueza y la composición de la avifauna del humedal, con el hábitat, el origen, la alimentación y la condición migratoria de cada especie.", "Específicos: jornadas de mañana y tarde, taxonomía, Sørensen y Jaccard, comparación con octubre y amenazas."], size=14)
caja(s, t, 0.55, 4.0, 6.05, 2.75, "1.3 Hipótesis", ["General: el humedal albergará aves residentes de la costa y especies que llegan de otras regiones.", "Específicas: predominio de residentes; tarde igual o más rica; piscívoras y omnívoras acuáticas como gremios principales; presencia de migratorias altitudinales o australes."], size=14)
caja(s, t, 6.75, 4.0, 6.05, 2.75, "1.4 Pregunta general", ["¿Qué especies de aves usan el humedal Boca del Río y cuál es su condición, hábitat y alimentación?", "También: diferencias mañana–tarde, especies amenazadas y cambios respecto de octubre."], size=14)
notes(s, "Leer el objetivo general y las cuatro hipótesis específicas; al final se verá cuáles se cumplieron.")

# 4. II. MARCO TEÓRICO (cuatro conceptos + dos fotos)
s, t = nueva("II. MARCO TEÓRICO")
conc = [("Aves como indicadoras", "Responden rápido a cambios en el agua, la vegetación y el alimento (Stotz et al., 1996)."),
        ("Humedales costeros", "Sitios de alimentación, descanso y reproducción en el desierto (Brack y Mendiola, 2000)."),
        ("Corriente de Humboldt", "La anchoveta sostiene pelícanos, cormoranes y gaviotas."),
        ("Condición migratoria", "Residentes, migratorias boreales, australes y altitudinales."),
        ("Gremios tróficos", "Piscívoras, omnívoras acuáticas, carroñeras e invertívoras."),
        ("Índices de similitud", "Sørensen = 2c / (a + b); Jaccard = c / (a + b − c) (Magurran, 2004).")]
for i, (a, b) in enumerate(conc):
    x = 0.55 + (i % 2) * 4.3; y = 1.3 + (i // 2) * 1.82
    caja(s, t, x, y, 4.15, 1.68, a, [b], size=14)
foto(s, "pelicanos_gaviotas.jpg", 9.25, 1.3, 3.6, 2.6, focus=(0.5, 0.55)); foto(s, "aves_cauce.jpg", 9.25, 4.05, 3.6, 2.8, focus=(0.5, 0.5))
notes(s, "Seis ideas del marco teórico que se usan después: indicadoras, humedal costero, Humboldt, condición migratoria, gremios e índices. Fotos propias del 04 y 24/12/2026.")

# 5. III. MARCO LEGAL (tres columnas, como el modelo)
s, t = nueva("III. MARCO LEGAL")
cols = [("Ley N.° 29763 (2011)", "Ley Forestal y de Fauna Silvestre", ["Promueve la conservación, la protección y el uso sostenible del patrimonio de fauna silvestre.", "Enfoque ecosistémico y lista de especies amenazadas."]),
        ("D. S. N.° 019-2015-MINAGRI", "Reglamento para la Gestión de Fauna Silvestre", ["Declara de interés nacional la investigación y el monitoreo de la fauna.", "Protege los hábitats críticos de alimentación, reproducción o refugio."]),
        ("Otras normas", "De referencia", ["Ley N.° 26839: conservación de la diversidad biológica.", "D. S. N.° 004-2014-MINAGRI: lista oficial de especies amenazadas.", "Convención Ramsar: uso racional de los humedales."])]
for i, (a, b, its) in enumerate(cols):
    x = 0.55 + i * 4.18
    text(s, x, 1.35, 4.0, 0.45, a, size=18, bold=True, color=rgb(t["a1"]), align=PP_ALIGN.CENTER)
    caja(s, t, x, 1.9, 4.0, 3.5, b, ["· " + i_ for i_ in its], size=14)
foto(s, "bandada_sedimentos.jpg", 0.55, 5.55, 12.2, 1.25, focus=(0.5, 0.5))
cita(s, t, "Ley N.° 29763 (2011); MINAGRI (2015); Ley N.° 26839 (1997); D. S. N.° 004-2014-MINAGRI; Ramsar Convention Secretariat (2016).", y=6.85)
notes(s, "El monitoreo que hicimos es justamente lo que el reglamento declara de interés nacional; la lista del D. S. 004-2014 sirve para ver si hay especies amenazadas.")

# 6. IV. METODOLOGÍA – 4.1 Área de estudio (mapa grande + ficha)
s, t = nueva("IV. METODOLOGÍA", "4.1 Área de estudio")
encajar(s, F("mapa_area.jpg"), 0.45, 1.75, 7.6, 5.05, alinear="izq")
ficha = [("Ubicación", "Desembocadura del río Osmore, distrito y provincia de Ilo, Moquegua"), ("Coordenadas", "17°37'19,75\" S y 71°20'32,12\" O"), ("Altitud", "0 a 10 m s. n. m."),
         ("Clima", "Desértico y templado: menos de 10 mm de lluvia al año"), ("Hábitat", "Playa, agua salobre, juncales y gramadales, matorral ribereño y bordes urbanos")]
for i, (a, b) in enumerate(ficha):
    y = 1.8 + i * 0.95
    text(s, 8.35, y, 4.5, 0.35, a, size=14, bold=True, color=rgb(t["a1"])); text(s, 8.35, y + 0.33, 4.5, 0.6, b, size=14, color=rgb(t["txt"]))
    hline(s, 8.35, y + 0.88, 4.5, "#C9CCC4", 1)
notes(s, "El humedal está en la desembocadura del Osmore, a nivel del mar. Su mezcla de hábitats permite que convivan aves buceadoras, vadeadoras, nadadoras, playeras y marinas.")

# 7. IV. METODOLOGÍA – 4.2 a 4.4 (tablas + tira de fotos)
s, t = nueva("IV. METODOLOGÍA", "4.2 Condiciones climáticas, 4.3 materiales y 4.4 esfuerzo de muestreo")
tabla(s, t, 0.55, 1.75, 6.3, [["Variable", "Mañana (04/12)", "Tarde (24/12)"], ["Hora", "5:30 – 6:30 a. m.", "6:00 – 7:00 p. m."], ["Temperatura", "24 °C", "27 °C"],
      ["Nubes", "Mayormente nublado", "Nublado"], ["Viento", "Moderado, S–SE (21 km/h)", "Ligero, S (10 km/h)"], ["Lluvia", "Sin precipitación", "Sin precipitación"]], [1.7, 2.3, 2.3], size=13, alto=0.42)
tabla(s, t, 7.1, 1.75, 5.7, [["Material", "Finalidad"], ["Binoculares", "Observar a distancia"], ["Guías de campo", "Identificar especies"], ["Cámara o celular", "Evidencia fotográfica"], ["Libreta y reloj", "Anotar especie y hora"]], [2.2, 3.5], size=13, alto=0.42)
text(s, 0.55, 4.45, 12.2, 0.45, [[("Esfuerzo: ", {"bold": True, "color": rgb(t["a1"])}), "dos jornadas de 40 a 60 minutos: viernes 4 (mañana) y jueves 24 de diciembre de 2026 (tarde)."]], size=15, color=rgb(t["txt"]))
for i, f in enumerate(["aves_cauce.jpg", "bandada_franklin.jpg", "pelicanos_gaviotas.jpg", "humedal_tarde.jpg"]):
    foto(s, f, 0.55 + i * 3.08, 5.0, 2.95, 1.55, focus=(0.5, 0.5))
cita(s, t, f"{INF}, tablas 1 a 3. Clima: estación SPLO, hora más cercana disponible (Weather Underground, 2026a, 2026b).", y=6.65)
notes(s, "Las dos jornadas fueron en fechas distintas y con clima distinto: más viento en la mañana. La estación del aeropuerto solo publica de 8:00 a 16:00, así que se usó la hora más cercana.")

# 8. IV. METODOLOGÍA – 4.5 a 4.7 (técnicas, identificación y análisis) con flecha de pasos
s, t = nueva("IV. METODOLOGÍA", "4.5 Técnicas, 4.6 identificación y 4.7 análisis de datos")
D.proceso(s, t, 0.55, 2.75, 12.25, [("1", "Recorrer", "Recorridos fijos registrando todas las aves vistas u oídas", "Campo"),
                                    ("2", "Identificar", "Silueta, plumaje, pico y patas con binoculares y guías", "Plenge, 2024"),
                                    ("3", "Clasificar", "Nombre científico (SACC), hábitat, origen y gremio", "Bibliografía"),
                                    ("4", "Analizar", "Riqueza (S), Sørensen y Jaccard, octubre frente a diciembre", "Gabinete")], et_size=36, desc_size=14)
text(s, 0.55, 5.35, 12.2, 0.8, [[("Ojo: ", {"bold": True, "color": rgb(t["a2"])}), "se registró presencia o ausencia por jornada; permite calcular riqueza y similitud, pero no abundancia. Es la misma metodología de octubre."]], size=15, color=rgb(t["txt"]))
cita(s, t, f"{INF}, secciones 4.5 a 4.7; Remsen et al. (s. f.); Magurran (2004).", y=6.65)
notes(s, "Cuatro pasos: recorrer, identificar, clasificar y analizar. Importante: no contamos individuos, solo presencia; por eso no hay abundancia ni índices de diversidad como Shannon.")

# 9. V. RESULTADOS – 5.1 Riqueza y composición (tabla taxonómica)
s, t = nueva("V. RESULTADOS", "5.1 Riqueza y composición: 14 especies, 8 familias y 6 órdenes")
filas = [["N.°", "Orden / Familia", "Nombre científico", "Nombre común"]] + [[str(i + 1), of, e[2], e[1]] for i, (e, of) in enumerate(zip(ESPECIES,
         ["Anseriformes / Anatidae", "Suliformes / Phalacrocoracidae", "Suliformes / Phalacrocoracidae", "Pelecaniformes / Pelecanidae", "Pelecaniformes / Ardeidae",
          "Pelecaniformes / Ardeidae", "Gruiformes / Rallidae", "Cathartiformes / Cathartidae", "Charadriiformes / Scolopacidae", "Charadriiformes / Laridae",
          "Charadriiformes / Laridae", "Charadriiformes / Laridae", "Charadriiformes / Laridae", "Charadriiformes / Laridae"]))]
tabla(s, t, 0.55, 1.75, 9.3, filas, [0.55, 3.35, 2.85, 2.55], size=11.5, alto=0.315)
foto(s, "rayador_americano.jpg", 10.1, 1.75, 2.75, 2.3, focus=(0.5, 0.5)); foto(s, "gaviotin_elegante.jpg", 10.1, 4.2, 2.75, 2.3, focus=(0.5, 0.5))
text(s, 10.1, 6.55, 2.75, 0.3, "Laridae: la familia más diversa (5)", size=12, bold=True, color=rgb(t["a1"]))
notes(s, "Tabla 4 del informe: 14 especies. La familia con más especies fue Laridae (gaviotas, gaviotines y rayador), con 5; luego cormoranes y garzas, con 2 cada una. En la mañana también se fotografiaron gaviotas grandes que solo se identificaron hasta género (Larus sp.).")

# 10. V. RESULTADOS – 5.2 Registro por jornada (tabla + figura del informe)
s, t = nueva("V. RESULTADOS", "5.2 Registro por jornada: la tarde duplicó a la mañana (12 frente a 6)")
reg = [["Especie", "Mañana", "Tarde"]] + [[e[1], "X" if e[3] in ("Ambas", "Solo mañana") else "—", "X" if e[3] in ("Ambas", "Solo tarde") else "—"] for e in ESPECIES] + [["Riqueza (S)", "6", "12"]]
tabla(s, t, 0.55, 1.75, 5.6, reg, [3.4, 1.1, 1.1], size=11.5, alto=0.30)
encajar(s, F("fig1_riqueza.png"), 6.45, 1.8, 6.4, 3.3)
text(s, 6.45, 5.25, 6.4, 1.3, [[("En ambas: ", {"bold": True, "color": rgb(t["a1"])}), "pelícano peruano, garza nívea, gallineta común y gaviota de Franklin."],
                              [("Solo mañana: ", {"bold": True, "color": rgb(t["a1"])}), "pato gargantilla y cormorán neotropical. ", ("Solo tarde: ", {"bold": True, "color": rgb(t["a1"])}), "8 especies."]], size=14, color=rgb(t["txt"]))
notes(s, "Cuatro especies en ambas jornadas, dos solo en la mañana y ocho solo en la tarde. La figura 1 del informe muestra la riqueza por jornada y por familia.")

# 11–13. V. RESULTADOS – 5.3 Especies registradas (fotos propias; tres distribuciones distintas)
s, t = nueva("V. RESULTADOS", "5.3 Especies registradas (1/3): aves acuáticas del espejo de agua")
for i, e in enumerate(ESPECIES[:6]):
    x = 0.55 + (i % 3) * 4.15; y = 1.75 + (i // 3) * 2.55
    ficha_especie(s, t, *e, x, y, 3.95, 2.1)
notes(s, "Fotos propias: pato gargantilla y cormorán neotropical (solo mañana), cormorán guanay (solo tarde), pelícano peruano y garza nívea (ambas), huaco común (solo tarde).")
s, t = nueva("V. RESULTADOS", "5.3 Especies registradas (2/3): orilla, playa y carroñeros")
for i, e in enumerate(ESPECIES[6:10]):
    x = 0.55 + i * 3.1
    ficha_especie(s, t, *e, x, 1.75, 2.95, 4.7)
notes(s, "Gallineta común (ambas), gallinazo de cabeza roja (solo tarde), zarapito trinador americano (migratorio boreal, solo tarde) y gaviota de Franklin (migratoria boreal, en bandada en las dos jornadas).")
s, t = nueva("V. RESULTADOS", "5.3 Especies registradas (3/3): gaviotas, gaviotín y rayador de la tarde")
pos = [(0.55, 1.75, 6.05, 2.25), (6.75, 1.75, 6.05, 2.25), (0.55, 4.4, 6.05, 2.0), (6.75, 4.4, 6.05, 2.0)]
for e, (x, y, w, h) in zip(ESPECIES[10:], pos):
    ficha_especie(s, t, *e, x, y, w, h)
notes(s, "Gaviota peruana y gaviota dominicana (residentes), gaviotín elegante (migratorio boreal, Casi Amenazado) y rayador americano (visitante del verano austral). Todas solo en la tarde.")

# 14. V. RESULTADOS – 5.4 Condición migratoria (dona + tabla)
s, t = nueva("V. RESULTADOS", "5.4 Condición migratoria: 10 de 14 especies son residentes de la costa")
cd = CategoryChartData(); cd.categories = ["Residente de la costa · 71,4 %", "Migratoria boreal · 21,4 %", "Visitante del verano austral · 7,1 %"]; cd.add_series("n", [10, 3, 1])
ch = s.shapes.add_chart(XL_CHART_TYPE.DOUGHNUT, Inches(0.4), Inches(1.7), Inches(5.4), Inches(4.9), cd).chart
D.estilo_grafico(ch, t, 14, leyenda=True); ch.legend.position = XL_LEGEND_POSITION.BOTTOM
for i, pt in enumerate(ch.plots[0].series[0].points): pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(["#2F5D46", "#7E9C83", "#4A4F55"][i])
tabla(s, t, 6.2, 1.8, 6.65, [["Condición", "N.°", "Especies"], ["Residente de la costa", "10", "Pato gargantilla, cormoranes, pelícano, garza, huaco, gallineta, gallinazo, gaviota peruana y dominicana"],
      ["Migratoria boreal", "3", "Zarapito trinador americano, gaviota de Franklin, gaviotín elegante"], ["Visitante del verano austral", "1", "Rayador americano"],
      ["Residente andina, altitudinal o austral", "0", "—"]], [2.2, 0.6, 3.85], size=12.5, alto=0.78)
cita(s, t, f"{INF}, tabla 6. El rayador se separa de las boreales porque también se reproduce en ríos amazónicos del Perú.", y=6.65)
notes(s, "71,4 % residentes. En diciembre aparecen tres migratorias boreales, que vienen de Norteamérica, y no hubo especies andinas ni australes.")

# 15. V. RESULTADOS – 5.5 Gremios tróficos (barras)
s, t = nueva("V. RESULTADOS", "5.5 Gremios tróficos: dominan las aves piscívoras")
barras(s, t, 0.45, 1.75, 6.6, 3.6, ["Piscívoras", "Omnívoras oportunistas y carroñeras", "Omnívoras y herbívoras acuáticas", "Invertívoras costeras"], [7, 4, 2, 1], ["#2F5D46", "#7E9C83", "#7E9C83", "#7E9C83"], suf=" especies")
gr = [("Piscívoras", "cormoranes, pelícano, garza, huaco, gaviotín y rayador"), ("Oportunistas y carroñeras", "gallinazo y gaviotas de Franklin, peruana y dominicana"),
      ("Omnívoras acuáticas", "pato gargantilla y gallineta común"), ("Invertívora costera", "zarapito trinador americano")]
for i, (a, b) in enumerate(gr):
    y = 1.8 + i * 0.92
    text(s, 7.4, y, 5.45, 0.85, [[(a, {"bold": True, "color": rgb(t["a1"])})], [b]], size=14, color=rgb(t["txt"]))
    hline(s, 7.4, y + 0.85, 5.45, "#C9CCC4", 1)
foto(s, "pelicanos_gaviotas.jpg", 0.55, 5.5, 6.4, 1.05, focus=(0.5, 0.6))
cita(s, t, f"{INF}, tabla 7.", x=7.4, y=6.3, w=5.45)
notes(s, "7 de 14 especies comen peces, con técnicas distintas: buceo (cormoranes), zambullida (gaviotín), vuelo rasante (rayador) y vadeo (garzas).")

# 16. V. RESULTADOS – 5.6 Síntesis (tabla completa)
s, t = nueva("V. RESULTADOS", "5.6 Síntesis de las características de las especies")
GREM = ["Omnívora/herbívora acuática", "Piscívora", "Piscívora", "Piscívora", "Piscívora", "Piscívora", "Omnívora/herbívora acuática", "Carroñera", "Invertívora costera", "Omnívora oportunista", "Omnívora oportunista", "Omnívora oportunista", "Piscívora", "Piscívora"]
COND = ["Residente"] * 8 + ["Migratoria boreal", "Migratoria boreal", "Residente", "Residente", "Migratoria boreal", "Visitante verano austral"]
UICN = ["LC", "LC", "NT", "NT", "LC", "LC", "LC", "LC", "LC", "LC", "LC", "LC", "NT", "LC"]
filas = [["Especie", "Registro", "Condición en Ilo", "Gremio trófico", "UICN"]] + [[e[1], e[3], c, g, u] for e, c, g, u in zip(ESPECIES, COND, GREM, UICN)]
tabla(s, t, 0.55, 1.7, 12.2, filas, [3.3, 1.7, 2.9, 3.2, 1.1], size=11.5, alto=0.315)
cita(s, t, "LC = Preocupación Menor; NT = Casi Amenazada (UICN). En el D. S. N.° 004-2014-MINAGRI, el pelícano peruano figura En Peligro (EN) y el cormorán guanay Casi Amenazado (NT).", y=6.55, w=12.2)
notes(s, "Tres especies Casi Amenazadas para la UICN: cormorán guanay, pelícano peruano y gaviotín elegante. En la lista peruana, el pelícano está En Peligro.")

# 17. V. RESULTADOS – 5.7 Similitud entre jornadas (diagrama de dos círculos)
s, t = nueva("V. RESULTADOS", "5.7 Similitud entre jornadas: baja, solo 4 especies compartidas")
for cx, col, lab in ((2.6, "#7E9C83", "Mañana · a = 6"), (5.0, "#2F5D46", "Tarde · b = 12")):
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - 1.75), Inches(2.2), Inches(3.5), Inches(3.5))
    c.fill.solid(); c.fill.fore_color.rgb = rgb(col); c.line.fill.background(); c.shadow.inherit = False
    c.fill.transparency = 0.35
    text(s, cx - 1.7, 1.75, 3.4, 0.4, lab, size=16, bold=True, color=rgb(t["tit"]), align=PP_ALIGN.CENTER)
text(s, 2.65, 3.45, 2.3, 1.0, [["c = 4"], [("compartidas", {"size": 13})]], size=20, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
text(s, 0.95, 3.55, 1.4, 0.8, "2 solo\nmañana", size=13, bold=True, color=rgb(t["tit"]), align=PP_ALIGN.CENTER)
text(s, 5.25, 3.55, 1.4, 0.8, "8 solo\ntarde", size=13, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
for i, (n, f, r) in enumerate([("Sørensen", "2c / (a + b) = 2(4) / (6 + 12)", "0,44"), ("Jaccard", "c / (a + b − c) = 4 / (6 + 12 − 4)", "0,29")]):
    y = 2.3 + i * 1.6
    text(s, 7.6, y, 5.2, 0.45, f"Índice de {n}", size=18, bold=True, color=rgb(t["a1"]))
    text(s, 7.6, y + 0.48, 3.9, 0.5, f, size=16, color=rgb(t["txt"]))
    text(s, 11.4, y + 0.35, 1.4, 0.7, r, size=26, bold=True, color=rgb(t["tit"]), align=PP_ALIGN.RIGHT)
    hline(s, 7.6, y + 1.25, 5.2, "#C9CCC4", 1)
text(s, 7.6, 5.55, 5.2, 0.8, "Ambos valores indican una similitud baja entre las dos jornadas.", size=15, italic=True, color=rgb(t["txt"]))
cita(s, t, "Sørensen (1948); Jaccard (1912); informe del grupo (2026), sección 5.7.", y=6.65)
notes(s, "a = 6 en la mañana, b = 12 en la tarde, c = 4 compartidas. Sørensen 0,44 y Jaccard 0,29: similitud baja. En octubre habían sido 0,87 y 0,77.")

# 18. V. RESULTADOS – 5.8 Comparación octubre–diciembre (tabla + figura 16)
s, t = nueva("V. RESULTADOS", "5.8 Octubre frente a diciembre: misma riqueza, otra composición")
tabla(s, t, 0.55, 1.75, 6.5, [["Aspecto", "Octubre", "Diciembre"], ["Riqueza total", "13", "14"], ["Mañana / tarde", "10 / 13", "6 / 12"], ["Familias y órdenes", "7 y 5", "8 y 6"],
      ["Residentes de la costa", "9", "10"], ["Andinas, altitudinales y australes", "4", "0"], ["Migratorias boreales", "0", "3"], ["Casi Amenazadas (UICN)", "1", "3"],
      ["Similitud mañana–tarde (S / J)", "0,87 / 0,77", "0,44 / 0,29"]], [3.2, 1.6, 1.7], size=13, alto=0.47)
encajar(s, F("fig16_oct_dic.png"), 7.3, 1.85, 5.55, 3.4)
text(s, 7.3, 5.35, 5.55, 1.1, "Temperaturas: octubre 18,9 / 22 °C; diciembre 24 / 27 °C. Mismo humedal, misma metodología y dos jornadas de hasta una hora.", size=13, color=rgb(t["sec"]))
cita(s, t, f"{INF}, tabla 9 y figura 16.", y=6.65)
notes(s, "La riqueza casi no cambió (13 y 14), pero sí la composición: se fueron las especies andinas y australes y llegaron migratorias boreales.")

# 19. V. RESULTADOS – 5.8 Recambio de especies (tres columnas con fotos)
s, t = nueva("V. RESULTADOS", "5.8 Entre los dos monitoreos se acumulan 19 especies")
gr3 = [("Ambos monitoreos · 8", "Pato gargantilla, cormorán neotropical, pelícano peruano, garza nívea, huaco común, gallineta común, gaviota peruana y gaviota dominicana", "garza_nivea.jpg"),
       ("Solo octubre · 5", "Pato colorado, gallareta andina, gaviota andina, gaviota gris y ostrero americano", None),
       ("Solo diciembre · 6", "Cormorán guanay, gallinazo de cabeza roja, zarapito trinador americano, gaviota de Franklin, gaviotín elegante y rayador americano", "gaviota_franklin.jpg")]
for i, (a, b, f) in enumerate(gr3):
    x = 0.55 + i * 4.18
    rect(s, x, 1.75, 4.0, 0.5, BANDA if i != 1 else "#4A4F55"); text(s, x, 1.75, 4.0, 0.5, a, size=16, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.1, 2.35, 3.8, 1.7, b, size=14, color=rgb(t["txt"]))
    if f: foto(s, f, x, 4.1, 4.0, 1.75, focus=(0.5, 0.45))
    else: text(s, x + 0.1, 4.2, 3.8, 1.6, "Especies andinas y australes que no se detectaron en diciembre (sin foto: monitoreo de octubre).", size=13, italic=True, color=rgb(t["sec"]))
text(s, 0.55, 6.0, 12.2, 0.5, [[("Octubre–diciembre: ", {"bold": True, "color": rgb(t["a1"])}), "Sørensen = 2(8) / (13 + 14) = 0,59; Jaccard = 8 / (13 + 14 − 8) = 0,42: similitud media."]], size=15, color=rgb(t["txt"]))
cita(s, t, f"{INF}, tabla 10; Cansaya et al. (2026).", y=6.65)
notes(s, "Ocho especies residentes forman el núcleo común. La ausencia de una especie significa que no se la detectó, no que se haya ido: cuatro jornadas de una hora no bastan para probar un patrón estacional.")

# 20. VI. DISCUSIÓN – 6.1 y 6.2: por qué la tarde fue más rica (seis factores, como el modelo)
s, t = nueva("VI. DISCUSIÓN", "6.2 ¿Por qué la tarde tuvo el doble de especies?")
fac = [("Hora y actividad", "En la mañana las aves salen a alimentarse; en la tarde se concentran en la playa."), ("Luz", "La mañana se observó con luz baja y a contraluz."),
       ("Marea", "El zarapito depende de la zona intermareal; la marea no se registró."), ("Fecha", "La tarde fue 20 días después: pudieron llegar migratorias."),
       ("Viento", "Más fuerte en la mañana (21 km/h) que en la tarde (10 km/h)."), ("Perturbación humana", "Personas, vehículos y perros varían en el día; no se midió.")]
for i, (a, b) in enumerate(fac):
    x = 0.55 + (i % 3) * 3.05; y = 1.75 + (i // 3) * 2.25
    rect(s, x, y, 2.9, 0.48, "#4A4F55"); text(s, x, y, 2.9, 0.48, a.upper(), size=13, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.05, y + 0.58, 2.8, 1.5, b, size=14, color=rgb(t["txt"]))
foto(s, "bandada_franklin.jpg", 9.85, 1.75, 3.0, 4.6, focus=(0.5, 0.5))
text(s, 0.55, 6.25, 9.1, 0.4, "Como las jornadas fueron en fechas distintas, la diferencia no puede atribuirse a una sola causa.", size=14, italic=True, color=rgb(t["a1"]))
notes(s, "Seis posibles causas que no se pueden separar. En octubre la tarde también fue más rica (13 frente a 10). Recomendación: repetir mañana y tarde el mismo día.")

# 21. VI. DISCUSIÓN – 6.3 y 6.4: estudios previos y normativa
s, t = nueva("VI. DISCUSIÓN", "6.3 Comparación con estudios previos y 6.4 relación con la normativa")
barras(s, t, 0.45, 1.75, 6.6, 3.3, ["Lagunas de Mejía (Arequipa)", "Humedales de Ite (Tacna)", "Boca del Río · oct. + dic. 2026", "Boca del Río · dic. 2026"], [200, 139, 19, 14], ["#9AA39D", "#9AA39D", "#2F5D46", "#2F5D46"], suf=" especies")
text(s, 0.55, 5.1, 6.4, 1.3, "Mejía supera las 200 especies y Ite suma 139, pero con inventarios de varios años; aquí hubo como máximo 2 horas por monitoreo: no son directamente comparables.", size=13, color=rgb(t["txt"]))
caja(s, t, 7.4, 1.75, 5.45, 2.3, "Especies con categoría de amenaza", ["Pelícano peruano: En Peligro (D. S. N.° 004-2014-MINAGRI).", "Cormorán guanay: Casi Amenazado.", "Gaviotín elegante: Casi Amenazado (UICN)."], size=14)
foto(s, "pelicano_peruano_2.jpg", 7.4, 4.2, 5.45, 2.2, focus=(0.5, 0.5))
cita(s, t, "Vizcarra et al. (2009); Pulido et al. (2021); D. S. N.° 004-2014-MINAGRI; IUCN (s. f.). «Más de 200» en Mejía: se grafica 200.", y=6.65)
notes(s, "La riqueza de Boca del Río es una fracción de la de Ite o Mejía, lo esperable por el poco esfuerzo. La presencia del pelícano peruano (En Peligro) refuerza la necesidad de proteger las zonas de descanso.")

# 22. VI. DISCUSIÓN – 6.5 Amenazas potenciales (lista + fotos, como el modelo)
s, t = nueva("VI. DISCUSIÓN", "6.5 Amenazas potenciales")
rect(s, 0.55, 1.75, 7.4, 4.7, CAJA)
am = ["Pérdida y fragmentación del hábitat por la expansión urbana", "Contaminación por residuos sólidos y aguas residuales, que degrada el alimento",
      "Perturbación por tránsito de personas, vehículos y animales domésticos en zonas de descanso", "Alteración del régimen hídrico por la captación de agua del río Osmore"]
for i, a in enumerate(am):
    y = 1.95 + i * 1.12
    text(s, 0.8, y, 0.5, 0.6, str(i + 1), size=26, bold=True, color=rgb(t["a1"])); text(s, 1.35, y + 0.06, 6.4, 1.0, a, size=17, color=rgb(t["txt"]))
foto(s, "bandada_sedimentos.jpg", 8.2, 1.75, 4.65, 2.3, focus=(0.5, 0.4)); foto(s, "aves_cauce.jpg", 8.2, 4.15, 4.65, 2.3, focus=(0.5, 0.5))
cita(s, t, f"{INF}, sección 6.5. Fotos propias del 04 y 24/12/2026.", y=6.65)
notes(s, "Cuatro amenazas, de la más visible (la ciudad) a la menos visible (el agua que se capta del Osmore).")

# 23. VII. CONCLUSIONES
s, t = nueva("VII. CONCLUSIONES")
con = ["14 especies, 8 familias y 6 órdenes: 6 en la mañana y 12 en la tarde; Laridae la más diversa (5).",
       "10 de 14 son residentes de la costa; 3 migratorias boreales y 1 visitante del verano austral; no hubo altitudinales ni australes.",
       "Similitud baja entre jornadas (Sørensen 0,44; Jaccard 0,29): la tarde fue más rica, como se esperaba.",
       "Predominan las piscívoras (7); la hipótesis de los gremios se cumplió en parte.",
       "Pelícano peruano, cormorán guanay y gaviotín elegante (NT) dan valor de conservación al humedal.",
       "Octubre–diciembre: riqueza similar (13 y 14) y composición distinta; la línea base suma 19 especies."]
for i, c in enumerate(con):
    y = 1.35 + i * 0.86
    text(s, 0.55, y, 0.55, 0.6, str(i + 1), size=24, bold=True, color=rgb(t["a1"])); text(s, 1.15, y + 0.06, 7.9, 0.8, c, size=15, color=rgb(t["txt"]), line=1.02)
    if i < 5: hline(s, 0.55, y + 0.8, 8.5, "#C9CCC4", 1)
foto(s, "gaviota_dominicana.jpg", 9.35, 1.35, 3.5, 2.55, focus=(0.5, 0.5)); foto(s, "zarapito_trinador.jpg", 9.35, 4.05, 3.5, 2.55, focus=(0.5, 0.5))
notes(s, "Seis conclusiones. Mensaje final: se necesitan más jornadas y conteos de individuos para pasar de una línea base preliminar a un monitoreo.")

# 24. VIII. RECOMENDACIONES (flechas-banner)
s, t = nueva("VIII. RECOMENDACIONES")
rec = ["Monitoreos mensuales por un año, con conteo de individuos (Shannon-Wiener y Simpson)", "Seguir hasta el fin de la migración boreal (abril) y con distintas mareas",
       "Fotografiar cola, pico y patas de las aves dudosas (gaviotas grandes y cormoranes)", "Subir los registros a eBird para comparar con otros sitios",
       "Pedir a las autoridades regionales la protección del humedal y de sus zonas de descanso", "Señalización, manejo de residuos y control de animales domésticos",
       "Repetir mañana y tarde el mismo día y medir viento, marea y perturbación en el sitio"]
for i, r_ in enumerate(rec):
    y = 1.35 + i * 0.75
    b = s.shapes.add_shape(MSO_SHAPE.PENTAGON, Inches(0.55), Inches(y), Inches(8.6), Inches(0.62))
    b.fill.solid(); b.fill.fore_color.rgb = rgb(BANDA if i % 2 == 0 else "#4A4F55"); b.line.fill.background(); b.shadow.inherit = False; b.adjustments[0] = 0.3
    text(s, 0.75, y, 8.0, 0.62, f"{i + 1}.  {r_}", size=14, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE)
foto(s, "gallineta_comun.jpg", 9.45, 1.35, 3.4, 2.5, focus=(0.5, 0.5)); foto(s, "huaco_comun.jpg", 9.45, 4.0, 3.4, 2.5, focus=(0.5, 0.5))
notes(s, "Siete recomendaciones: las tres primeras mejoran el método; las demás, la gestión del humedal.")

# 25–26. IX. REFERENCIAS (las citadas en las diapositivas; la lista completa está en el informe)
refs = ["Bibby, C. J., Burgess, N. D., Hill, D. A., & Mustoe, S. H. (2000). Bird census techniques (2.ª ed.). Academic Press.",
        "Brack Egg, A., & Mendiola, C. (2000). Ecología del Perú. PNUD; Editorial Bruño.",
        "Cansaya Martinez, Y. E., Choque Huisa, M. I., & Peralta Rodriguez, L. S. (2026). Monitoreo ornitológico… humedal Boca del Río, Ilo – Moquegua [Informe de curso, octubre de 2026]. Universidad Nacional de Moquegua.",
        "Decreto Supremo N.° 004-2014-MINAGRI. (2014). Lista de clasificación y categorización de las especies amenazadas de fauna silvestre. El Peruano.",
        "IUCN. (s. f.). The IUCN Red List of Threatened Species. https://www.iucnredlist.org",
        "Jaccard, P. (1912). The distribution of the flora in the alpine zone. New Phytologist, 11(2), 37–50. https://doi.org/10.1111/j.1469-8137.1912.tb05611.x",
        "Ley N.° 26839. (1997). Ley sobre la conservación y aprovechamiento sostenible de la diversidad biológica. El Peruano.",
        "Ley N.° 29763. (2011). Ley Forestal y de Fauna Silvestre. El Peruano.",
        "Magurran, A. E. (2004). Measuring biological diversity. Blackwell Publishing.",
        "Ministerio de Agricultura y Riego. (2015). Reglamento para la Gestión de Fauna Silvestre (D. S. N.° 019-2015-MINAGRI). El Peruano.",
        "Plenge, M. A. (2024). Lista de las aves del Perú. Unión de Ornitólogos del Perú.",
        "Pulido, V., Málaga, E., Olivera, E., & Acevedo, J. (2021). Conservación de hábitats y aves en el Santuario Nacional de las Lagunas de Mejía, Arequipa, Perú. Arnaldoa, 28(1), 183–198. https://doi.org/10.22497/arnaldoa.281.28111",
        "Ramsar Convention Secretariat. (2016). An introduction to the Convention on Wetlands (5.ª ed.).",
        "Remsen, J. V., Jr., et al. (s. f.). A classification of the bird species of South America. American Ornithological Society.",
        "Schulenberg, T. S., Stotz, D. F., Lane, D. F., O’Neill, J. P., & Parker, T. A., III. (2010). Aves de Perú. Corbidge Publishing; Field Museum.",
        "Sørensen, T. (1948). A method of establishing groups of equal amplitude in plant sociology… Biologiske Skrifter, 5(4), 1–34.",
        "Stotz, D. F., Fitzpatrick, J. W., Parker, T. A., III, & Moskovits, D. K. (1996). Neotropical birds: Ecology and conservation. University of Chicago Press.",
        "Vizcarra, J. K., Hidalgo, N., & Chino, E. (2009). Adiciones a la avifauna de los Humedales de Ite, costa sur de Perú. Revista Peruana de Biología, 16(2), 221–225.",
        "Weather Underground. (2026a, 2026b). Ilo, PE weather history: December 4 y 24, 2026 [Estación SPLO]. The Weather Company."]
for k, bl in enumerate([refs[:10], refs[10:]]):
    s, t = nueva("IX. REFERENCIAS" + ("" if k == 0 else " (cont.)"))
    text(s, 0.55, 1.35, 9.0, 5.3, [[r] for r in bl], size=12.5, color=rgb(t["txt"]), line=1.0)
    for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(6)
    foto(s, ["pato_gargantilla.jpg", "cormoran_guanay.jpg"][k], 9.85, 1.35, 3.0, 5.2, focus=(0.5, 0.5))
    if k == 1: text(s, 0.55, 6.5, 9.0, 0.35, "Las fichas de especies (Audubon, Peru Aves, Red de Observadores de Chile, Cornell) están completas en el informe.", size=12, italic=True, color=rgb(t["sec"]))
    notes(s, "Referencias en APA 7 citadas en las diapositivas; la lista completa, con las fichas de cada especie, está en el informe.")

prs.save(OUT); print("OK", OUT, len(prs.slides), "diapositivas")
