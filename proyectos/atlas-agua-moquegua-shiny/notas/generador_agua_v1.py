"""Atlas de Calidad del Agua Superficial – Moquegua (R Shiny), de Susan y Renzo. Lenguaje de programación. 2026-12-31.
Mismas secciones que la plantilla del curso (modelo del Atlas de Comisarías), con diseño celeste: píldora de sección,
título azul noche, tarjetas redondeadas y olas al pie. Capturas, video y cifras: la app real corriendo (sin cambios).
Uso: python3 generador_agua_v1.py <salida.pptx>
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "plantillas", "generador-pptx"))
import deck_base as D
from deck_base import text, rect, hline, notes, tabla, foto, encajar, rgb, flecha
from paleta import BLANCO
from PIL import Image, ImageDraw
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION

BASE = os.path.join(AQUI, ".."); FOT = os.path.join(BASE, "material-de-apoyo", "capturas")
OUT = sys.argv[1] if len(sys.argv) > 1 else "Agua_v1.pptx"
NOCHE, AZUL, AZUL2, CELESTE, AQUA = "#071E30", "#0B2C44", "#145C7D", "#0EA5B7", "#5EEAD4"
CLARO, CLARO2, TEXTO, SUAVE, AMBAR = "#E6F6F8", "#F2FAFB", "#162B3A", "#526B7D", "#F59E0B"
TEMAS = {"agua": dict(bg="#FFFFFF", tit=AZUL, txt=TEXTO, sec=SUAVE, a1=CELESTE, a2=AZUL2, motivo="curvas")}
D.iniciar(FOT, temas=TEMAS, curso="Lenguaje de programación", tmp="/tmp/recortes_agua")
prs = D.prs; t = D.T["agua"]
C = lambda n: os.path.join(FOT, n)
K = lambda k: os.path.join(FOT, "codigo", k + ".png")
CODIGO = "Consolas"; V = rgb(CELESTE); A = rgb(AZUL)


def olas(ancho=2000, alto=90, fondo=None):
    """Olas al pie, como las de la portada de la app (dibujadas aquí)."""
    import math
    im = Image.new("RGBA", (ancho, alto), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for k, (col, al, fase, amp, base) in enumerate([((14, 165, 183), 90, 0.0, 14, 34), ((94, 234, 212), 75, 1.6, 11, 50), ((11, 44, 68), 255 if fondo else 0, 3.1, 8, 66)]):
        if al == 0: continue
        pts = [(x, base + amp * math.sin(x / ancho * 2 * math.pi * 1.6 + fase)) for x in range(0, ancho + 1, 8)] + [(ancho, alto), (0, alto)]
        d.polygon(pts, fill=col + (al,))
    out = os.path.join(D.TMP, f"olas_{ancho}_{alto}_{bool(fondo)}.png"); im.save(out); return out


def recorte(nombre, caja, sufijo):
    out = os.path.join(D.TMP, f"{nombre[:-4]}_{sufijo}.jpg")
    Image.open(C(nombre)).crop(caja).save(out, quality=90); return out


def caja_r(s, x, y, w, h, fill=CLARO, radio=0.08):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = radio; sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill); sh.line.fill.background(); sh.shadow.inherit = False
    return sh


def nueva(titulo, seccion):
    s = prs.slides.add_slide(D.BLANK); D.NUM[0] += 1
    p = caja_r(s, 0.6, 0.3, 0.25 + 0.105 * len(seccion), 0.32, CELESTE, 0.5)
    text(s, 0.6, 0.3, 0.25 + 0.105 * len(seccion), 0.32, seccion.upper(), size=11, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 0.6, 0.66, 10.9, 0.68, titulo, size=30, bold=True, color=A, anchor=MSO_ANCHOR.MIDDLE)
    s.shapes.add_picture(D.LOGO_UNAM, Inches(12.2), Inches(0.3), height=Inches(0.7))
    s.shapes.add_picture(olas(), 0, Inches(7.02), D.SW, Inches(0.48))
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(12.45), Inches(6.93), Inches(0.48), Inches(0.48))
    c.fill.solid(); c.fill.fore_color.rgb = rgb(AZUL); c.line.color.rgb = BLANCO; c.shadow.inherit = False
    text(s, 12.45, 6.93, 0.48, 0.48, str(D.NUM[0]), size=12, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    return s


def pon(s, k, x, y, w):
    iw, ih = Image.open(K(k)).size
    s.shapes.add_picture(K(k), Inches(x), Inches(y), width=Inches(w)); return y + w * ih / iw


def alto(k, w):
    iw, ih = Image.open(K(k)).size; return w * ih / iw


def fn_txt(s, x, y, w, h, items, size=13, sp=6):
    """items: [(nombre_de_código, explicación)] – el nombre va en Consolas celeste."""
    tb = text(s, x, y, w, h, [[(a, {"bold": True, "color": V}), "  " + b] for a, b in items], size=size, color=rgb(TEXTO), line=1.02)
    for p in tb.text_frame.paragraphs:
        p.space_after = Pt(sp); p.runs[0].font.name = CODIGO
    return tb


def tarjeta(s, x, y, w, h, titulo, cuerpo, size=13, fill=CLARO):
    caja_r(s, x, y, w, h, fill)
    text(s, x + 0.18, y + 0.12, w - 0.36, h - 0.2, [[(titulo, {"bold": True, "color": A, "size": size + 2})]] + [[c] for c in cuerpo], size=size, color=rgb(TEXTO), line=1.03)


def pie(s, txt, x, y, w, size=11.5):
    text(s, x, y, w, 0.35, txt, size=size, italic=True, color=rgb(SUAVE))


def bloque_graf(s, x, y, w, h, tipo, muestra, reactivo, size=13):
    tb = text(s, x, y, w, h, [[("Tipo: ", {"bold": True, "color": V}), tipo], [("¿Qué muestra? ", {"bold": True, "color": V}), muestra],
                              [("Reactivo a: ", {"bold": True, "color": V}), reactivo]], size=size, color=rgb(TEXTO), line=1.03)
    for p in tb.text_frame.paragraphs: p.space_after = Pt(7)


# 1. PORTADA – fondo noche, olas y la silueta que dibuja la app
s = prs.slides.add_slide(D.BLANK); D.NUM[0] += 1
bg = rect(s, 0, 0, 13.333, 7.5, NOCHE)
bg.fill.gradient(); bg.fill.gradient_angle = 135
st = bg.fill.gradient_stops; st[0].color.rgb = rgb(NOCHE); st[0].position = 0; st[1].color.rgb = rgb(AZUL2); st[1].position = 1.0
encajar(s, recorte("a01_portada.jpg", (1640, 170, 2760, 1180), "silueta"), 7.6, 0.45, 5.3, 5.3)
caja_r(s, 0.6, 0.55, 0.95, 0.85, "#FFFFFF", 0.15); s.shapes.add_picture(D.LOGO_UNAM, Inches(0.68), Inches(0.62), height=Inches(0.7))
text(s, 1.75, 0.55, 5.4, 0.85, [["Universidad Nacional de Moquegua"], ["Escuela Profesional de Ingeniería Ambiental"]], size=13, color=rgb("#BFE9EE"), anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 1.85, 7.0, 2.0, [["Atlas de Calidad del Agua Superficial"], [("Moquegua", {"color": rgb(AQUA)})]], size=38, bold=True, color=BLANCO, line=0.95)
text(s, 0.6, 3.95, 6.6, 0.9, "Aplicación interactiva en R Shiny con los registros de laboratorio del OEFA, 2013–2026", size=17, color=rgb("#DCEFF3"))
caja_r(s, 0.6, 5.0, 6.2, 1.25, "#0E3A57", 0.12)
text(s, 0.85, 5.08, 5.8, 1.1, [[("Trabajo final · Lenguaje de programación", {"bold": True, "color": rgb(AQUA)})], ["Integrantes: Susan y Renzo"]], size=15, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE)
text(s, 7.6, 5.8, 5.3, 0.35, "La silueta y los puntos salen de los datos (portada de la app)", size=11, italic=True, color=rgb("#9FD3DC"), align=PP_ALIGN.CENTER)
s.shapes.add_picture(olas(fondo=True), 0, Inches(6.75), D.SW, Inches(0.75))
notes(s, "Presentar el atlas: una app en R Shiny que ordena por lugar, fecha y parámetro los registros de laboratorio del OEFA sobre el agua superficial de Moquegua. La silueta es la de la portada de la app: el límite del departamento y los lugares de muestreo reales.")

# 2. ÍNDICE – recorrido vertical con círculos y captura de la app a la izquierda
s = nueva("Índice", "Contenido")
encajar(s, C("a01_portada.jpg"), 0.6, 1.6, 5.8, 4.8, alinear="izq")
partes = [("Problema y datos", "Pregunta, contexto, objetivo y la base del OEFA"), ("Flujo de datos", "Carga, inspección, limpieza, transformación y variables nuevas"),
          ("Estructura Shiny", "Interfaz (UI), servidor, mapa y cinco gráficos"), ("Resultados y demo", "Qué responde el atlas, limitaciones y video de prueba")]
rect(s, 7.08, 1.85, 0.06, 4.1, AQUA)
for i, (a, b) in enumerate(partes):
    y = 1.6 + i * 1.25
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(6.8), Inches(y), Inches(0.62), Inches(0.62)); c.fill.solid(); c.fill.fore_color.rgb = rgb(CELESTE); c.line.color.rgb = BLANCO; c.shadow.inherit = False
    text(s, 6.8, y, 0.62, 0.62, str(i + 1), size=18, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 7.65, y - 0.02, 5.1, 0.42, a, size=19, bold=True, color=A); text(s, 7.65, y + 0.42, 5.1, 0.6, b, size=14, color=rgb(SUAVE))
notes(s, "Cuatro partes, en el orden de la plantilla del curso.")

# 3. EL PROBLEMA – pregunta en franja oscura arriba; contexto y objetivo en tarjetas; mapa a la derecha
s = nueva("El problema", "Problema")
caja_r(s, 0.6, 1.5, 12.15, 1.15, AZUL, 0.12)
text(s, 0.9, 1.5, 11.6, 1.15, [[("Pregunta  ", {"color": rgb(AQUA), "size": 14}), "¿Cómo se distribuyen los puntos de monitoreo y qué patrones muestran los registros de calidad del agua superficial en Moquegua?"]], size=19, bold=True, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE)
tarjeta(s, 0.6, 2.9, 5.6, 1.75, "Contexto", ["El OEFA registra miles de resultados de laboratorio. En una tabla no se ve dónde se monitoreó, qué se midió ni cuánto se pudo cuantificar."], size=13.5)
tarjeta(s, 0.6, 4.85, 5.6, 1.7, "Objetivo", ["Ordenar los registros por lugar, fecha y parámetro para poder compararlos, en un atlas con mapa, gráficos y directorio."], size=13.5)
foto(s, "a03_mapa.jpg", 6.5, 2.9, 6.25, 3.65, focus=(0.42, 0.45))
pie(s, "Mapa de la app: cada punto es un lugar donde se tomó una muestra.", 6.5, 6.58, 6.25)
notes(s, "La pregunta está escrita al inicio de app.R (líneas 5 y 6). El contexto y el objetivo resumen el texto de la portada de la app: «De una tabla de laboratorio a un atlas».")

# 4. DATASET – tabla de columnas con su clase al leer y al final; ficha de la base a la derecha
s = nueva("Dataset", "Datos")
filas = [["Campo", "Al leer", "Final", "Descripción"], ["anho, mes", "numeric, character", "igual", "Año y mes del monitoreo"],
         ["txubigeo", "character", "igual", "Región, provincia y distritos"], ["txzona", "numeric", "igual", "Zona UTM (19)"],
         ["coord_este, coord_norte", "numeric", "→ latitud, longitud", "Coordenadas UTM 19 Sur, en metros"],
         ["punto_muestreo", "character", "igual", "Código del punto, p. ej., ESP-AS-1"], ["fecha_pto", "POSIXct", "→ fecha (Date)", "Fecha del muestreo"],
         ["parametro", "character", "unido", "Lo que se midió: 93 nombres, 86 al unir tildes"], ["signo_parametro", "character", "→ tipo_resultado", "=, <, > o vacío"],
         ["unidad_medida_parametro", "character", "→ unidad", "mg/L, µS/cm…; vacío = «Sin unidad»"], ["columna_origen", "character", "→ grupo_analitico", "Familia del parámetro"],
         ["resultado", "numeric", "igual", "Valor del laboratorio"]]
tabla(s, t, 0.6, 1.5, 8.2, filas, [2.35, 1.6, 1.75, 2.5], size=11.5, alto=0.42)
tarjeta(s, 9.1, 1.5, 3.65, 3.45, "La base", ["Fuente: OEFA, 2013–2026.", "BASE_ANALITICA_MOQUEGUA.xlsx (Excel): 58 085 filas y 13 columnas.", "limite_moquegua.geojson: límite del departamento."], size=12.5)
fn_txt(s, 9.1, 5.1, 3.65, 1.4, [("read_excel(guess_max = 60000)", "mira casi todas las filas antes de decidir el tipo de cada columna.")], size=12)
notes(s, "Las clases «Al leer» son las que da read_excel (se comprobó con sapply(original, class)). guess_max alto porque el signo y la unidad tienen vacíos: si R mirara solo las primeras filas podría equivocarse con el tipo. La columna Final dice qué variable sale de cada una en la limpieza o la transformación.")

# 5. FLUJO DE DATOS – cinco tarjetas unidas por flechas, con miniatura del resultado
s = nueva("Flujo de datos", "Flujo de datos")
etapas = [("Carga", ["Comprueba los 5 archivos", "read_excel y st_read"]), ("Inspección", ["Vacíos, repetidas, signos y unidades", "Códigos en varios lugares"]),
          ("Limpieza", ["34 filas repetidas fuera", "7 parámetros unidos", "Resultados sin modificar"]), ("Transformación", ["Ubicación por coordenada", "UTM 19S → latitud y longitud", "6 variables nuevas"]),
          ("Visualización", ["Mapa (leaflet) y 5 gráficos (ggplot2)", "Guarda .rds y .csv solo la primera vez"])]
for i, (a, its) in enumerate(etapas):
    x = 0.6 + i * 2.5
    caja_r(s, x, 1.55, 2.15, 3.3, CLARO if i % 2 == 0 else CLARO2, 0.1)
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.15), Inches(1.7), Inches(0.5), Inches(0.5)); c.fill.solid(); c.fill.fore_color.rgb = rgb(CELESTE); c.line.fill.background(); c.shadow.inherit = False
    text(s, x + 0.15, 1.7, 0.5, 0.5, str(i + 1), size=15, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + 0.72, 1.72, 1.42, 0.5, a, size=13 if len(a) > 10 else 14.5, bold=True, color=A, anchor=MSO_ANCHOR.MIDDLE)
    tb = text(s, x + 0.18, 2.4, 1.85, 2.4, [["· " + it] for it in its], size=12.5, color=rgb(TEXTO))
    for p in tb.text_frame.paragraphs: p.space_after = Pt(6)
    if i < 4: flecha(s, x + 2.17, 3.0, 0.31, 0.4, color=CELESTE)
encajar(s, C("a07_graf5.jpg"), 0.6, 5.05, 12.15, 1.5)
pie(s, "Resultado del flujo: 58 051 registros en 1330 ubicaciones, listos para el mapa y los gráficos.", 0.6, 6.55, 12.15)
notes(s, "Cinco etapas, cada una en una sección de app.R (2 a 6). En las siguientes diapositivas está el código de cada una.")

# 6. CARGA – tres tarjetas a la izquierda, código a la derecha
s = nueva("Carga de datos", "Flujo de datos")
tarjeta(s, 0.6, 1.5, 5.6, 1.45, "Antes de leer", ["Comprueba que estén los 5 archivos y, si falta uno, se detiene con un mensaje claro."], size=13)
tarjeta(s, 0.6, 3.1, 5.6, 1.45, "La base", ["read_excel lee el Excel; guess_max = 60000 para no equivocarse con los tipos."], size=13)
tarjeta(s, 0.6, 4.7, 5.6, 1.75, "El límite", ["st_read lee el GeoJSON del departamento: se dibuja en el mapa y sirve de control de las coordenadas."], size=13)
pon(s, "c1", 6.5, 1.5, 6.25)
notes(s, "Sección 2 de app.R (líneas 19 a 34).")

# 7. INSPECCIÓN – código a la izquierda, tabla de hallazgos a la derecha
s = nueva("Inspección: cada revisión justifica una regla", "Flujo de datos")
pon(s, "c2", 0.6, 1.5, 5.6)
filas = [["Revisión", "Resultado", "Regla"], ["Vacíos", "3142 sin signo ni unidad", "Sin dato válido"], ["Filas repetidas", "34", "distinct()"],
         ["Signos", "=: 34 490 · <: 20 436 · >: 17", "tipo_resultado"], ["Unidades", "11, algunas imposibles (Huevos/L)", "Parámetro de referencia"],
         ["Sin signo", "Todos valen 0", "No se usan como medición"], ["Negativos", "M-2, 12/07/2023", "Sin dato válido"], ["Códigos", "ESP-AS-1 en 60 lugares", "Ubicación por coordenada"]]
tabla(s, t, 6.5, 1.5, 6.25, filas, [1.45, 2.65, 2.15], size=12, alto=0.6)
notes(s, "Sección 3 (líneas 37 a 52). Los números salen de correr esas líneas: 3142 registros sin signo ni unidad, 34 filas repetidas, 9 resultados negativos del punto M-2 el 12 de julio de 2023, y el código ESP-AS-1 usado en 60 coordenadas distintas.")

# 8. LIMPIEZA – código grande a la izquierda; tres tarjetas apiladas y aviso a la derecha
s = nueva("Limpieza", "Flujo de datos")
pon(s, "c3", 0.6, 1.5, 5.5)
tarjeta(s, 6.45, 1.5, 6.3, 1.25, "distinct()", ["Quita las 34 filas idénticas: contarían dos veces el mismo análisis (58 085 → 58 051)."], size=12.5)
tarjeta(s, 6.45, 2.9, 6.3, 1.25, "mismo_nombre", ["Une 7 parámetros escritos con y sin tilde: 93 nombres → 86."], size=12.5)
tarjeta(s, 6.45, 4.3, 6.3, 1.25, "unidad y fecha", ["Unidad vacía = «Sin unidad»; la fecha pasa a Date con as.Date()."], size=12.5)
caja_r(s, 6.45, 5.7, 6.3, 0.8, AZUL, 0.15)
text(s, 6.65, 5.7, 5.9, 0.8, "Los resultados no se modifican: los negativos y los ceros sin signo se conservan y se marcan, para no perder la trazabilidad.", size=12.5, bold=True, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Sección 4 (líneas 55 a 73). coalesce(unname(mismo_nombre[parametro]), parametro) busca el nombre con tilde; si no está en la lista, deja el original.")

# 9. NUEVAS VARIABLES (1/3) – código arriba a lo ancho; tres tarjetas y gráfico nativo abajo
s = nueva("Nuevas variables (1/3): ubicación, periodo y tipo", "Variables nuevas")
yb = pon(s, "c4a", 0.6, 1.45, 6.9)
for i, (a, b) in enumerate([("ubicacion", "Un número por cada par Este/Norte distinto: U1, U2… (1330). character."),
                            ("periodo_anual", "4 intervalos: 2013–2014, 2015–2019, 2020–2024 y 2025–2026. character."),
                            ("tipo_resultado", "Qué significa el número según su signo. factor de 4 niveles.")]):
    tarjeta(s, 7.8, 1.45 + i * 1.28, 4.95, 1.15, a, [b], size=12)
cd = CategoryChartData(); cd.categories = ["Cuantificado · 34 481", "Menor al límite · 20 413", "Mayor al límite · 17", "Sin dato válido · 3 140"]; cd.add_series("Registros", [34481, 20413, 17, 3140])
ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.6), Inches(yb + 0.1), Inches(6.9), Inches(6.55 - yb - 0.1), cd).chart
D.estilo_grafico(ch, t, 12); ch.category_axis.reverse_order = True; ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
pl = ch.plots[0]; pl.gap_width = 40
for pt, col in zip(pl.series[0].points, [CELESTE, AMBAR, "#F43F5E", "#B4C3CD"]):
    pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(col)
text(s, 7.8, 5.35, 4.95, 1.2, "Con «<» el valor es el límite del laboratorio, no una concentración medida. Sin signo o negativo, no hay dato que se pueda usar.", size=12, italic=True, color=rgb(SUAVE))
notes(s, "Líneas 92 a 105. El gráfico cuenta los registros de cada tipo_resultado en los datos limpios.")

# 10. NUEVAS VARIABLES (2/3) – captura de la app grande a la izquierda; código y explicación a la derecha
s = nueva("Nuevas variables (2/3): grupo analítico y medible", "Variables nuevas")
encajar(s, C("a07_graf3.jpg"), 0.6, 1.5, 6.2, 4.4, alinear="izq")
pie(s, "En la app: registros por grupo analítico.", 0.6, 5.95, 6.2)
yb = pon(s, "c4b", 7.1, 1.5, 5.65)
fn_txt(s, 7.1, yb + 0.15, 5.65, 6.5 - yb - 0.15, [("grupo_analitico", "reúne los parámetros en 5 familias; las columnas con «icp_ms» son las mismas familias medidas con otro equipo. character."),
                                                  ("mes_num", "el mes como número, para los gráficos por mes. integer."),
                                                  ("medible", "TRUE si es cuantificado y mayor que 0: con 0 no se puede calcular logaritmo. logical.")], size=12.5)
notes(s, "Líneas 106 a 115. Metales totales reúnen 51 265 de los 58 051 registros (88,3 %).")

# 11. TRANSFORMACIÓN: coordenadas – código arriba a la derecha, mapa abajo; texto a la izquierda
s = nueva("Transformación: de UTM a latitud y longitud", "Flujo de datos")
tarjeta(s, 0.6, 1.5, 4.7, 2.35, "Una vez por ubicación", ["La base viene en UTM 19 Sur (EPSG 32719) y leaflet necesita longitud y latitud (EPSG 4326).", "Se transforma una vez por ubicación (1330) y no por registro (58 051)."], size=12.5)
tarjeta(s, 0.6, 4.0, 4.7, 1.25, "Control", ["Ubicaciones fuera del departamento: 0."], size=12.5)
fn_txt(s, 0.6, 5.4, 4.7, 1.2, [("st_transform(4326)", "cambia el sistema de coordenadas; st_coordinates saca la longitud y la latitud.")], size=12)
yb = pon(s, "c5", 5.6, 1.5, 7.15)
foto(s, "a02_mapa_vista.jpg", 5.6, yb + 0.12, 7.15, 6.55 - yb - 0.12, focus=(0.42, 0.58))
notes(s, "Sección 5.3 (líneas 117 a 131). st_intersects con el límite cuenta las ubicaciones que caen fuera del departamento: dio 0.")

# 12. NUEVAS VARIABLES (3/3) – código largo a la izquierda; explicación, conteo y ficha a la derecha
s = nueva("Nuevas variables (3/3): por ubicación", "Variables nuevas")
pon(s, "c6", 0.6, 1.45, 5.25)
fn_txt(s, 6.15, 1.45, 6.6, 2.2, [("pct_cuantificado", "de los resultados válidos, qué % pudo medir el laboratorio. Sirve para comparar lugares aunque sus parámetros tengan unidades distintas. numeric."),
                                 ("nivel_deteccion", "Bajo (< 50 %), Medio (50 a 75 %) y Alto (75 % o más). character.")], size=12.5)
filas = [["Nivel", "Ubicaciones"], ["Alto", "400"], ["Medio", "635"], ["Bajo", "295"]]
tabla(s, t, 6.15, 3.75, 2.8, filas, [1.5, 1.3], size=12.5, alto=0.42)
encajar(s, recorte("a05b_mapa_popup.jpg", (420, 0, 1520, 760), "ficha"), 9.25, 3.7, 3.5, 2.85)
text(s, 6.15, 5.6, 2.9, 0.9, "resumir_sitios() es una función porque se recalcula con cada filtro.", size=12, italic=True, color=rgb(SUAVE))
notes(s, "Sección 5.4 (líneas 133 a 158). La ficha de la derecha muestra ESP-AS-02: 97 % cuantificado, nivel alto.")

# 13. SHINY UI (1/4): htmlTemplate y la silueta – htmlTemplate y portada a la izquierda; silueta a la derecha
s = nueva("Shiny UI (1/4): htmlTemplate()", "Shiny UI")
yb = pon(s, "u1b", 0.6, 1.45, 6.2)
fn_txt(s, 0.6, yb + 0.1, 6.2, 1.2, [("htmlTemplate()", "la página está en plantilla_shiny.html; cada {{ }} se reemplaza por un elemento de Shiny. Recibe los colores, 4 totales y la silueta.")], size=12.5)
foto(s, "a01_portada.jpg", 0.6, yb + 1.35, 6.2, 6.55 - yb - 1.35, focus=(0.75, 0.3))
pon(s, "u1a", 7.1, 1.45, 5.65)
notes(s, "Líneas 477 a 505. La silueta es un SVG armado en R con el límite real (simplificado a 400 m) y las ubicaciones; se usan coordenadas UTM porque están en metros y no deforman el departamento.")

# 14. SHINY UI (2/4): inputs – código de la plantilla a la izquierda; lista de inputs a la derecha y barra abajo
s = nueva("Shiny UI (2/4): inputs", "Shiny UI")
pon(s, "p1", 0.6, 1.45, 6.3)
fn_txt(s, 7.2, 1.45, 5.55, 3.9, [("selectInput(\"anio\")", "año: Todos o uno de 2013 a 2026."), ("selectInput(\"grupo\")", "grupo analítico: Todos o una de las 5 familias."),
                                 ("selectInput(\"parametro\")", "parámetro: Todos o uno de los 86."), ("textInput(\"buscar\")", "código del punto, p. ej., ESP-AS-1."),
                                 ("actionButton(\"limpiar\")", "vuelve todo a «Todos»."), ("radioButtons(\"modo\", \"forma\")", "color del mapa y tipo de gráfico de distribución.")], size=12.5)
encajar(s, C("a02b_filtros.jpg"), 0.6, 6.0, 12.15, 0.55)
notes(s, "plantilla_shiny.html, líneas 91 a 105. Las listas empiezan solo con «Todos»: el servidor les pone las opciones según los datos (sección 11.1). Además hay clics: un punto del mapa, «Ver» en el directorio y los botones de página.")

# 15. SHINY UI (3/4): outputs – mapa y gráficos de la plantilla, con la vista de estadísticas
s = nueva("Shiny UI (3/4): outputs", "Shiny UI")
yb = pon(s, "p2", 0.6, 1.45, 5.9)
fn_txt(s, 0.6, yb + 0.1, 5.9, 1.0, [("leafletOutput(\"mapa\")", "proveedores Esri: WorldGrayCanvas (Claro, por defecto), WorldImagery (Satélite) y WorldTopoMap (Relieve y ríos).")], size=12)
foto(s, "a06_estadisticas.jpg", 0.6, yb + 1.15, 5.9, 6.55 - yb - 1.15, focus=(0.5, 0.45))
yb = pon(s, "p3", 6.85, 1.45, 5.9)
fn_txt(s, 6.85, yb + 0.1, 5.9, 6.55 - yb - 0.1, [("plotOutput ×5", "tiempo, barras, grupos, distribución y calor; todos se dibujan en R con ggplot2."),
                                                  ("textOutput ×9 · uiOutput ×2 · downloadLink", "indicadores, metas, selección, tabla y descarga.")], size=12)
notes(s, "plantilla_shiny.html, líneas 107 a 136. Los proveedores del mapa se agregan en app.R, líneas 214 a 231.")

# 16. SHINY UI (4/4): colores y CSS – tres capturas y paleta
s = nueva("Shiny UI (4/4): colores y CSS propio", "Shiny UI")
yb = pon(s, "c8", 0.6, 1.45, 6.2)
for i, (c, n) in enumerate([(AZUL, "azul"), (AZUL2, "azul_2"), (CELESTE, "celeste"), (AQUA, "aqua"), ("#10B981", "esmeralda"), (AMBAR, "ambar"), ("#F43F5E", "coral"), ("#B4C3CD", "gris")]):
    caja_r(s, 0.6 + i * 0.775, yb + 0.15, 0.68, 0.45, c, 0.2); text(s, 0.6 + i * 0.775, yb + 0.62, 0.68, 0.3, n, size=9.5, color=rgb(SUAVE), align=PP_ALIGN.CENTER)
text(s, 0.6, yb + 1.0, 6.2, 6.55 - yb - 1.0, "Los azules recuerdan el agua; el ámbar advierte que el valor es un límite del laboratorio y no una medición. La paleta se define una vez en app.R.", size=12.5, color=rgb(TEXTO))
yb = pon(s, "p4", 7.1, 1.45, 5.65)
pon(s, "css1", 7.1, yb + 0.12, 4.4)
notes(s, "Colores en app.R, líneas 172 a 186; pasan al CSS en plantilla_shiny.html, líneas 13 a 26; atlas.css define el fondo, la sombra y la fuente Plus Jakarta Sans (líneas 1 a 12).")

# 17. SERVER (1/7): organización – tabla de secciones y función de ayuda
s = nueva("Shiny server (1/7): organización", "Shiny server")
filas = [["Sección", "Líneas", "Qué hace", "Salidas"],
         ["11.1 Filtros", "518–551", "buscado(), filtrar(), filtrados(), opciones de las listas", "listas anio, grupo, parametro"],
         ["11.2 Referencia", "553–573", "referencia(), de_referencia()", "—"],
         ["11.3 Selección", "575–597", "elegida(), para_graficos()", "seleccion"],
         ["11.4 Indicadores", "599–612", "6 renderText", "kpi_*"],
         ["11.5 Mapa", "614–651", "resumen_sitios(), renderLeaflet, leafletProxy, observe()", "mapa, meta_mapa"],
         ["11.6 Gráficos", "653–710", "hay(), 5 renderPlot con bindCache", "tiempo, barras, grupos, distribucion, calor"],
         ["11.7 Directorio", "712–765", "pagina(), tabla, «Ver», descarga", "contador, tabla, descargar"]]
tabla(s, t, 0.6, 1.45, 8.3, filas, [1.6, 0.85, 3.3, 2.55], size=11.5, alto=0.62)
yb = pon(s, "s0", 9.2, 1.45, 3.55)
fn_txt(s, 9.2, yb + 0.15, 3.55, 6.55 - yb - 0.15, [("boton()", "crea un botón que al pulsarlo cambia input$<id>; lo usan «Ver» y las páginas."),
                                                   ("server()", "input, output y session.")], size=12)
notes(s, "El servidor está en las líneas 516 a 770 y se divide en siete secciones, numeradas en los comentarios de app.R.")

# 18. SERVER (2/7): filtros – dos capturas lado a lado y explicación abajo
s = nueva("Shiny server (2/7): filtros", "Shiny server")
y1 = pon(s, "s1a", 0.6, 1.45, 5.4); y2 = pon(s, "s1b", 6.75, 1.45, 5.4)
yb = max(y1, y2) + 0.12
fn_txt(s, 0.6, yb, 6.0, 6.55 - yb, [("buscado()", "espera 350 ms (debounce) a que se deje de escribir."), ("filtrar(excluir)", "aplica todos los filtros menos uno: así las opciones de cada lista dependen de los demás y nunca se ofrece una combinación sin datos.")], size=12)
fn_txt(s, 6.75, yb, 6.0, 6.55 - yb, [("actualizar()", "un observe por lista: pone las opciones posibles y conserva la elegida si sigue existiendo (isolate)."), ("limpiar", "devuelve todo a «Todos» y borra la selección.")], size=12)
notes(s, "Sección 11.1 (líneas 518 a 551).")

# 19. SERVER (3/7): parámetro de referencia – código a la izquierda; explicación y meta a la derecha
s = nueva("Shiny server (3/7): parámetro de referencia", "Shiny server")
pon(s, "s2", 0.6, 1.45, 6.0)
tarjeta(s, 6.95, 1.45, 5.8, 2.15, "Por qué", ["No se pueden mezclar concentraciones de parámetros, grupos o unidades distintas.", "Si no se elige un parámetro, se toma el que tiene más valores medidos y su unidad más frecuente."], size=12.5)
tarjeta(s, 6.95, 3.75, 5.8, 1.55, "Ejemplo", ["Sin filtros, la referencia es Manganeso (metales totales, mg/L): 1477 valores medidos."], size=12.5)
text(s, 6.95, 5.45, 5.8, 0.8, "También descarta unidades mal digitadas en la base, como cobre en «Huevos/L».", size=12.5, italic=True, color=rgb(SUAVE))
encajar(s, C("a08b_meta.jpg"), 6.95, 6.25, 5.8, 0.3, alinear="izq")
notes(s, "Sección 11.2 (líneas 553 a 573). de_referencia() deja solo los registros del parámetro, grupo y unidad de referencia, válidos y mayores que 0.")

# 20. SERVER (4/7): selección e indicadores – código de selección a la izquierda; texto, franja y código de indicadores a la derecha
s = nueva("Shiny server (4/7): selección e indicadores", "Shiny server")
pon(s, "s3", 0.6, 1.45, 5.7)
fn_txt(s, 6.6, 1.45, 6.15, 1.9, [("elegida()", "reactiveVal con la ubicación del punto en que se hizo clic; si un filtro la oculta, se borra."), ("para_graficos()", "los filtrados o solo esa ubicación."),
                                 ("renderText ×6", "indicadores de lo filtrado; los de la portada son los totales.")], size=12)
encajar(s, C("a05c_seleccion.jpg"), 6.6, 3.4, 6.15, 0.3, alinear="izq")
pon(s, "s4", 6.6, 3.8, 4.6)
notes(s, "Secciones 11.3 (líneas 575 a 597) y 11.4 (líneas 599 a 612). Los seis indicadores son registros, ubicaciones, códigos, parámetros, % cuantificado y años.")

# 21. SERVER (5/7): mapa – texto arriba a lo ancho; dos capturas debajo
s = nueva("Shiny server (5/7): mapa", "Shiny server")
fn_txt(s, 0.6, 1.4, 12.15, 1.0, [("leafletProxy()", "el mapa se dibuja una vez (renderLeaflet con isolate) y después solo cambian los puntos y la leyenda. El encuadre (fitBounds) va aparte, para que cambiar el color no mueva el mapa.")], size=12.5)
pon(s, "s5a", 0.6, 2.35, 5.7); pon(s, "s5b", 6.75, 2.35, 5.5)
notes(s, "Sección 11.5 (líneas 614 a 651). resumen_sitios() ordena las ubicaciones de más a menos registros, para que las grandes no tapen a las chicas. observe() pone el aro coral sobre la elegida.")

# 22. SERVER (6/7): gráficos – código a la derecha, explicación a la izquierda
s = nueva("Shiny server (6/7): gráficos", "Shiny server")
fn_txt(s, 0.6, 1.45, 5.9, 4.0, [("estado()", "reúne todo lo que puede cambiar un gráfico: año, grupo, parámetro, búsqueda y elegida."),
                                ("bindCache(estado())", "guarda cada gráfico ya dibujado: al volver a un filtro anterior no se calcula otra vez."),
                                ("hay()", "validate(need()): si no quedan registros, muestra un mensaje en vez de un error."),
                                ("por_mes()", "si se elige un año, los gráficos pasan de años a meses.")], size=12.5)
foto(s, "a06_estadisticas.jpg", 0.6, 5.0, 5.9, 1.55, focus=(0.5, 0.35))
y1 = pon(s, "s6a", 7.2, 1.45, 5.3)
notes(s, "Sección 11.6 (líneas 653 a 710). Las líneas 675 a 693 dibujan tiempo, barras y grupos con renderPlot(res = 82) y bindCache.")

# 23. SERVER (7/7): directorio – captura de la app y código de la tabla a la izquierda; «Ver» y descarga a la derecha
s = nueva("Shiny server (7/7): directorio", "Shiny server")
foto(s, "a09_directorio.jpg", 0.6, 1.45, 5.6, 2.35, focus=(0.5, 0.55))
pon(s, "s7a", 0.6, 3.95, 5.4)
fn_txt(s, 6.5, 1.45, 6.25, 1.15, [("«Ver»", "elige la ubicación, abre el mapa, se acerca y abre la ficha."), ("downloadHandler", "descarga el CSV filtrado.")], size=12)
pon(s, "s7b", 6.5, 2.55, 5.25)
notes(s, "Sección 11.7 (líneas 712 a 765). La tabla (renderUI) muestra 15 filas por página, escribe el signo junto al valor y «sin dato» en vez de un 0 engañoso.")

# 24. MAPA (1/3): capas – código de mapa_base a la derecha; captura y explicación a la izquierda
s = nueva("Mapa interactivo (1/3): capas", "Mapa")
foto(s, "a03_mapa.jpg", 0.6, 1.45, 7.0, 3.15, focus=(0.42, 0.5))
fn_txt(s, 0.6, 4.75, 7.0, 1.8, [("Capa base", "Claro (Esri WorldGrayCanvas) por defecto; también Satélite y Relieve y ríos."),
                                ("Encima", "límite de Moquegua, todas las ubicaciones en gris y las filtradas en color; paneles con zIndex 410, 420 y 430.")], size=12.5)
pon(s, "c9", 8.0, 1.45, 4.6)
notes(s, "Sección 8, líneas 205 a 231: lo que no cambia con los filtros. Las ubicaciones grises quedan de referencia debajo de las filtradas.")

# 25. MAPA (2/3): color y tamaño – dos mapas lado a lado arriba; dos códigos abajo
s = nueva("Mapa interactivo (2/3): color y tamaño", "Mapa")
encajar(s, C("a03_mapa.jpg"), 0.6, 1.45, 6.0, 2.4, alinear="izq"); encajar(s, C("a04_mapa_mediana.jpg"), 6.75, 1.45, 6.0, 2.4, alinear="izq")
pie(s, "Color: % cuantificado (izquierda) o mediana del parámetro de referencia (derecha).", 0.6, 3.85, 12.15)
y1 = pon(s, "c11a", 0.6, 4.25, 3.6); pon(s, "c11b", 4.35, 4.25, 4.1)
fn_txt(s, 8.65, 4.25, 4.1, 2.3, [("cortes", "fijos para el %; quintiles para la mediana, así cada color reúne una cantidad parecida de ubicaciones."),
                                 ("radius", "4 + √registros / 2,5: el ojo compara el área del círculo, no su radio.")], size=11.5)
notes(s, "dibujar_sitios(), líneas 256 a 306.")

# 26. MAPA (3/3): la ficha – ficha grande a la izquierda; código a la derecha
s = nueva("Mapa interactivo (3/3): la ficha", "Mapa")
encajar(s, recorte("a05b_mapa_popup.jpg", (420, 0, 1520, 760), "ficha"), 0.6, 1.45, 5.2, 3.6, alinear="izq")
fn_txt(s, 0.6, 5.15, 5.2, 1.4, [("Datos originales (OEFA)", "distritos, Este/Norte, fechas, registros y parámetros."), ("Variables derivadas", "latitud/longitud, periodo, % cuantificado, nivel y mediana.")], size=12)
pon(s, "c10", 6.2, 1.45, 5.0)
notes(s, "armar_popup(), líneas 233 a 254. seguro() evita que un texto de los datos se interprete como HTML. Ejemplo: ESP-AS-02 (Carumas), 32 registros, 97 % cuantificado, nivel alto.")

# 27. GRÁFICO 1 – línea de tiempo
s = nueva("Gráficos (1/5): evolución en el tiempo", "Gráficos")
encajar(s, C("a07_graf1.jpg"), 0.6, 1.45, 5.0, 3.55, alinear="izq")
bloque_graf(s, 0.6, 5.1, 7.0, 1.5, "línea con franja (geom_line y geom_ribbon).", "la mediana del parámetro de referencia por año (o por mes) y el 50 % central.", "filtros y elegida: si hay una, la compara (línea punteada) con todas las filtradas.", size=12)
encajar(s, C("a08_arsenico1.jpg"), 5.75, 1.45, 2.0, 1.45, alinear="izq"); pie(s, "Con Arsénico", 5.75, 2.9, 2.0, size=10)
pon(s, "g1", 8.3, 1.45, 4.4)
notes(s, "grafico_tiempo(), líneas 340 a 367. Se usa la mediana y no el promedio porque hay valores extremos, como un aluminio de 489 011 mg/L, que levantarían todo el promedio de un año.")

# 28. GRÁFICO 2 – barras
s = nueva("Gráficos (2/5): registros por tipo de resultado", "Gráficos")
pon(s, "g2", 0.6, 1.45, 4.8)
encajar(s, C("a07_graf2.jpg"), 5.85, 1.45, 3.4, 2.45, alinear="izq"); encajar(s, C("a08_arsenico2.jpg"), 9.35, 1.45, 3.4, 2.45, alinear="izq")
pie(s, "Todos los parámetros (izquierda) y solo Arsénico (derecha).", 5.85, 3.95, 6.9)
bloque_graf(s, 5.85, 4.4, 6.9, 2.15, "barras apiladas (geom_bar con position_stack).", "sin parámetro elegido, los 10 con más registros; con uno, sus registros por año o mes. Color: tipo de resultado.", "año, grupo, parámetro, búsqueda y elegida.", size=12.5)
notes(s, "grafico_barras(), líneas 369 a 394. Con un parámetro elegido habría una sola barra, por eso pasa a mostrar sus registros en el tiempo.")

# 29. GRÁFICO 3 – grupos
s = nueva("Gráficos (3/5): composición por grupo", "Gráficos")
encajar(s, C("a07_graf3.jpg"), 0.6, 1.45, 5.4, 3.85, alinear="izq")
bloque_graf(s, 0.6, 5.35, 5.6, 1.2, "barras horizontales (geom_col).", "registros y % de cada grupo analítico.", "todos los filtros menos el de grupo (filtrar(\"grupo\")): el elegido se resalta y los demás quedan de referencia.", size=11.5)
pon(s, "g3", 6.4, 1.45, 6.35)
caja_r(s, 6.4, 5.85, 6.35, 0.7, CLARO, 0.2)
text(s, 6.55, 5.85, 6.1, 0.7, "Metales totales: 51 265 registros (88,3 %).", size=13, bold=True, color=A, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "grafico_grupos(), líneas 396 a 409. str_wrap parte los nombres largos en dos líneas.")

# 30. GRÁFICO 4 – distribución (cajas y dispersión)
s = nueva("Gráficos (4/5): distribución", "Gráficos")
encajar(s, C("a08_arsenico4.jpg"), 0.6, 1.45, 3.75, 2.65, alinear="izq"); encajar(s, C("a08_arsenico4_disp.jpg"), 0.6, 4.15, 3.75, 2.65, alinear="izq")
pon(s, "g4", 4.55, 1.45, 4.45)
bloque_graf(s, 9.2, 1.45, 3.55, 5.1, "cajas (geom_boxplot) o dispersión (geom_point), según input$forma.", "qué tan variables son los resultados. Escala logarítmica.", "filtros, elegida y el botón Cajas / Dispersión. Un «<» se dibuja a la altura de su límite y no en 0, porque 0 significaría «no hay contaminante».", size=12)
notes(s, "grafico_cajas() y grafico_dispersion(), líneas 411 a 438. Con menos de 5 datos una caja no resume nada: se dibujan puntos.")

# 31. GRÁFICO 5 – mapa de calor
s = nueva("Gráficos (5/5): mapa de calor", "Gráficos")
encajar(s, C("a07_graf5.jpg"), 0.6, 1.45, 7.1, 2.5, alinear="izq"); encajar(s, C("a08_arsenico5.jpg"), 0.6, 4.05, 7.1, 2.5, alinear="izq")
yb = pon(s, "g5b", 7.95, 1.45, 4.8)
bloque_graf(s, 7.95, yb + 0.15, 4.8, 6.55 - yb - 0.15, "mosaico (geom_tile) con el % en cada celda.", "qué se cuantifica y cuándo: los 10 parámetros con más resultados por año; con uno elegido, mes por año.", "año, grupo, parámetro, búsqueda y elegida.", size=12)
notes(s, "grafico_calor(), líneas 440 a 474 (las líneas 444 a 464 preparan los datos). Compara porcentajes y no concentraciones, porque cada parámetro tiene su propio rango.")

# 32. INTERFAZ – página completa a la izquierda; decisiones y atlas.js a la derecha
s = nueva("Interfaz", "Interfaz")
foto(s, "a01c_pagina.jpg", 0.6, 1.45, 5.3, 5.1, focus=(0.5, 0.0))
fn_txt(s, 6.2, 1.45, 6.55, 2.75, [("Tipografía", "Plus Jakarta Sans en toda la página."), ("Formas", "tarjetas con esquinas redondeadas y sombra suave; olas en la portada."),
                                 ("Distribución", "4 pestañas (Resumen, Mapa, Estadísticas, Directorio) con la misma barra de filtros."), ("Colores", "cada color significa siempre lo mismo en el mapa, los gráficos y la página.")], size=12.5)
pon(s, "j1", 6.2, 4.25, 4.4)
text(s, 10.75, 4.3, 2.0, 2.2, "atlas.js cambia de pestaña y guarda la pestaña en la dirección, para que funcione el botón Atrás.", size=11.5, italic=True, color=rgb(SUAVE))
notes(s, "Captura de la página completa en la pestaña Resumen.")

# 33. RESULTADOS – cuadrícula 2 × 2 con gráfico nativo de registros por año
s = nueva("Resultados: qué muestra el atlas", "Resultados")
cd = CategoryChartData(); cd.categories = [str(a) for a in range(2013, 2027)]
cd.add_series("Registros", [1207, 50, 2393, 1085, 3269, 6231, 3347, 1641, 3849, 6966, 6725, 10681, 8351, 2256])
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.45), Inches(6.0), Inches(2.45), cd).chart
D.estilo_grafico(ch, t, 10); ch.value_axis.has_major_gridlines = False; ch.value_axis.visible = False
pl = ch.plots[0]; pl.gap_width = 35
for pt in pl.series[0].points: pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(CELESTE)
text(s, 0.6, 3.95, 6.0, 0.75, [[("Cuándo: ", {"bold": True, "color": V}), "los monitoreos cambian mucho entre años: 50 registros en 2014 y 10 681 en 2024."]], size=12.5, color=rgb(TEXTO))
foto(s, "a03_mapa.jpg", 6.85, 1.45, 2.4, 2.45, focus=(0.42, 0.45))
text(s, 9.4, 1.45, 3.35, 2.6, [[("Dónde: ", {"bold": True, "color": V}), "1330 ubicaciones; la mayoría de registros son de Mariscal Nieto (51 899 de 58 051). Mediana: 37 registros por ubicación."]], size=12.5, color=rgb(TEXTO))
encajar(s, C("a07_graf3.jpg"), 0.6, 4.75, 2.6, 1.8, alinear="izq")
text(s, 3.3, 4.8, 3.3, 1.75, [[("Qué: ", {"bold": True, "color": V}), "86 parámetros; los metales totales son el 88,3 % de los registros."]], size=12.5, color=rgb(TEXTO))
caja_r(s, 6.85, 4.2, 5.9, 2.35, CLARO, 0.08)
text(s, 7.05, 4.3, 5.5, 2.2, [[("Cuánto se cuantifica: ", {"bold": True, "color": V}), "62,8 % de los resultados válidos."], ["Manganeso 98 %, Arsénico 76,1 %, Plomo 51,6 %; BTEX 4,8 % e hidrocarburos aromáticos 6,6 %."],
                              ["Nivel de detección: alto en 400 ubicaciones, medio en 635 y bajo en 295."]], size=12.5, color=rgb(TEXTO))
for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(5)
notes(s, "Respuesta a la pregunta del proyecto. Todas las cifras salen de correr app.R sobre la base del OEFA (registros por año, por grupo y por tipo de resultado).")

# 34. LIMITACIONES – dos columnas con línea celeste
s = nueva("Resultados: limitaciones", "Resultados")
for i, (a, its) in enumerate([("De los datos", ["El atlas es descriptivo: que un resultado se cuantifique no significa que el agua incumpla los ECA.", "El código de punto no identifica un lugar: ESP-AS-1 aparece en 60 coordenadas.", "Hay unidades mal digitadas (cobre en «Huevos/L») y 3142 registros sin signo ni unidad.", "La cantidad de monitoreos cambia mucho entre años: comparar años exige cuidado."]),
                              ("De la app", ["Las concentraciones solo se comparan dentro de un parámetro, grupo y unidad (parámetro de referencia).", "Una supervisión puede abarcar varios distritos.", "base_procesada.rds y ubicaciones_moquegua.csv se guardan solo la primera vez: si cambian los datos, hay que borrarlos.", "Los fondos del mapa (Esri) se cargan de internet."])]):
    x = 0.6 + i * 6.2
    rect(s, x, 1.5, 0.07, 5.0, CELESTE)
    text(s, x + 0.25, 1.45, 5.6, 0.45, a, size=18, bold=True, color=A)
    tb = text(s, x + 0.25, 2.0, 5.6, 4.5, [[it] for it in its], size=13.5, color=rgb(TEXTO))
    for p in tb.text_frame.paragraphs: p.space_after = Pt(10)
notes(s, "Todo sale del proyecto: los comentarios de app.R y la nota de la pestaña Estadísticas.")

# 35. DEMOSTRACIÓN – video a la derecha, pasos a la izquierda
s = nueva("Demostración", "Demo")
pasos = ["Resumen: totales y silueta", "Mapa: % cuantificado y mediana", "Clic en un punto: su ficha", "Ver gráficos de esa ubicación", "Parámetro Arsénico: cajas y dispersión", "Directorio: páginas y «Ver»"]
for i, p_ in enumerate(pasos):
    y = 1.5 + i * 0.78
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.6), Inches(y), Inches(0.5), Inches(0.5)); c.fill.solid(); c.fill.fore_color.rgb = rgb(CELESTE); c.line.fill.background(); c.shadow.inherit = False
    text(s, 0.6, y, 0.5, 0.5, str(i + 1), size=14, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 1.25, y + 0.04, 3.2, 0.6, p_, size=13, color=rgb(TEXTO))
s.shapes.add_movie(C("demo_app.mp4"), Inches(4.6), Inches(1.5), Inches(8.15), Inches(4.58), poster_frame_image=C("demo_poster.png"), mime_type="video/mp4")
text(s, 4.6, 6.15, 8.15, 0.4, [[("En vivo: ", {"bold": True, "color": V}), "abrir app.R desde la carpeta atlas_shiny y presionar Run App."]], size=13, color=rgb(TEXTO))
notes(s, "El video es una grabación de la app real (1 min 26 s), sin cambios.")

prs.save(OUT); print("OK", OUT, len(prs.slides), "diapositivas")
