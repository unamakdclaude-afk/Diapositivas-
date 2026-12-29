"""Atlas de Comisarías Básicas del Perú (R Shiny) – trabajo final de Lenguaje de programación. 2026-12-28.
Sigue las secciones de la plantilla del curso (PRESENTACION_PROY_FINAL.pptx): título, índice, problema, dataset, flujo de datos,
nuevas variables, estructura de la app, mapa, gráficos, interfaz, resultados y demostración.
Capturas y video: la app real corriendo (Shiny en este contenedor, Playwright). Datos: comisarias_utm.csv que genera app.R.
Uso: python3 generador_atlas_v1.py <salida.pptx>
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "plantillas", "generador-pptx"))
import deck_base as D
from deck_base import text, rect, hline, vline, notes, tabla, foto, encajar, rgb, flecha
from paleta import BLANCO
from PIL import Image
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE = os.path.join(AQUI, ".."); FOT = os.path.join(BASE, "material-de-apoyo", "capturas")
OUT = sys.argv[1] if len(sys.argv) > 1 else "Atlas_v1.pptx"
TEMAS = {"atlas": dict(bg="#FFFFFF", tit="#1E1E1E", txt="#222222", sec="#5A5A5A", a1="#2F5D46", a2="#4A4F55", motivo="cuadricula")}
D.iniciar(FOT, temas=TEMAS, curso="Escuela Profesional de Ingeniería Ambiental · Lenguaje de programación", tmp="/tmp/recortes_atlas")
prs = D.prs; t = D.T["atlas"]
C = lambda n: os.path.join(FOT, n)
VERDE, GRIS, CLARO, TINTA = "#2F5D46", "#4A4F55", "#E8EFEA", "#1F2421"
CODIGO = "Consolas"


def recorte(nombre, caja, sufijo):
    out = os.path.join(D.TMP, f"{nombre[:-4]}_{sufijo}.jpg")
    Image.open(C(nombre)).crop(caja).save(out, quality=90); return out


def nueva(titulo):
    """Como la plantilla del curso: fondo blanco y título arriba a la izquierda. Se agrega logo, línea y número."""
    s = prs.slides.add_slide(D.BLANK); D.NUM[0] += 1
    text(s, 0.6, 0.32, 10.6, 0.8, titulo, size=34, bold=True, color=rgb(t["tit"]), anchor=MSO_ANCHOR.MIDDLE)
    rect(s, 0.6, 1.12, 1.1, 0.06, VERDE)
    s.shapes.add_picture(D.LOGO_UNAM, Inches(12.25), Inches(0.33), height=Inches(0.66))
    text(s, 0.6, 7.08, 9, 0.3, "Atlas de Comisarías del Perú · Lenguaje de programación", size=11, color=rgb(t["sec"]))
    text(s, 12.2, 7.05, 0.75, 0.32, str(D.NUM[0]), size=13, bold=True, color=rgb(t["sec"]), align=PP_ALIGN.RIGHT)
    return s


def codigo(s, x, y, w, h, lineas, size=12.5):
    rect(s, x, y, w, h, TINTA)
    tb = text(s, x + 0.15, y + 0.1, w - 0.3, h - 0.2, [[l] for l in lineas], size=size, color=rgb("#DCE5DE"), line=1.0)
    for p in tb.text_frame.paragraphs:
        for r in p.runs: r.font.name = CODIGO
    return tb


def bloque(s, x, y, w, h, nombre, formula, porque, tipo, resultado, size=13.5):
    rect(s, x, y, w, h, CLARO); rect(s, x, y, 0.08, h, VERDE)
    text(s, x + 0.25, y + 0.15, w - 0.4, 0.4, [[("Variable  ", {"color": rgb(t["sec"]), "bold": False}), (nombre, {})]], size=18, bold=True, color=rgb(t["tit"]))
    codigo(s, x + 0.25, y + 0.62, w - 0.45, 0.95, formula, size=11.5)
    text(s, x + 0.25, y + 1.7, w - 0.45, h - 1.8, [[("¿Por qué? ", {"bold": True, "color": rgb(VERDE)}), porque],
                                                  [("Tipo de dato final: ", {"bold": True, "color": rgb(VERDE)}), tipo],
                                                  [("En los datos: ", {"bold": True, "color": rgb(VERDE)}), resultado]], size=size, color=rgb(t["txt"]), line=1.05)
    for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(6)


def pie(s, txt, x=0.6, y=6.72, w=12.1, size=12):
    text(s, x, y, w, 0.35, txt, size=size, italic=True, color=rgb(t["sec"]))


# 1. TÍTULO
s = prs.slides.add_slide(D.BLANK); D.NUM[0] += 1
rect(s, 5.55, 0, 7.783, 7.5, TINTA)
encajar(s, C("s01_inicio.jpg"), 5.75, 1.2, 7.38, 5.1)
text(s, 5.75, 6.55, 7.38, 0.35, "Portada de la app", size=12, italic=True, color=rgb("#C9D2CC"))
s.shapes.add_picture(D.LOGO_UNAM, Inches(0.6), Inches(0.5), height=Inches(0.85))
text(s, 1.6, 0.52, 3.9, 0.85, [["Universidad Nacional de Moquegua"], ["Escuela Profesional de Ingeniería Ambiental"]], size=13, color=rgb(t["sec"]), anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 1.9, 4.75, 1.9, "Atlas de Comisarías Básicas del Perú", size=38, bold=True, color=rgb(t["tit"]), line=0.95)
rect(s, 0.6, 3.85, 1.1, 0.06, VERDE)
text(s, 0.6, 4.05, 4.75, 1.1, "Aplicación interactiva en R Shiny: ubicación, coordenadas UTM y aislamiento de 1317 comisarías", size=17, color=rgb(t["txt"]))
text(s, 0.6, 5.3, 4.75, 1.4, [[("Trabajo final · Lenguaje de programación", {"bold": True})], ["Integrantes:"], ["Yassmyn Esther Cansaya Martinez"], ["María Isabel Choque Huisa"]], size=15, color=rgb(t["txt"]))
text(s, 0.6, 6.85, 4.75, 0.35, "Ilo – Perú, 2026", size=13, italic=True, color=rgb(t["sec"]))
notes(s, "Presentar el atlas: una app hecha en R Shiny que convierte la relación de comisarías básicas de la PNP en un mapa interactivo con estadísticas. Imagen: captura de la portada de la app tal como se ve al abrirla.")

# 2. ÍNDICE (cuatro columnas con miniatura, como los puntos de la plantilla)
s = nueva("Índice")
idx = [("1", "Problema y dataset", "Contexto, pregunta, objetivo y la tabla original", "c_csv.jpg", (0.15, 0.5)),
       ("2", "Flujo de datos", "Carga, inspección, validación, derivación y las 4 variables nuevas", "s07_loreto.jpg", (0.4, 0.75)),
       ("3", "Estructura Shiny", "Interfaz, servidor, mapa interactivo, gráficos e interfaz visual", "s08_barras.jpg", (0.5, 0.5)),
       ("4", "Resultados y demo", "Preguntas que responde la app, limitaciones y video de prueba", "demo_poster.png", (0.3, 0.5))]
for i, (n, a, b, f, fc) in enumerate(idx):
    x = 0.6 + i * 3.08
    foto(s, f, x, 1.55, 2.9, 2.3, focus=fc)
    text(s, x, 4.0, 0.5, 0.6, n, size=26, bold=True, color=rgb(VERDE))
    text(s, x + 0.45, 4.08, 2.45, 0.6, a, size=19, bold=True, color=rgb(t["tit"]))
    text(s, x + 0.45, 4.7, 2.45, 1.5, b, size=15, color=rgb(t["txt"]))
notes(s, "Cuatro partes, en el orden de la plantilla del curso: problema y dataset, flujo de datos, estructura de la app en Shiny, y resultados con la demostración.")

# 3. EL PROBLEMA
s = nueva("El problema")
foto(s, "s07_loreto.jpg", 0.6, 1.5, 6.1, 5.0, focus=(0.35, 0.78))
pie(s, "Loreto en la app: el anillo celeste marca las comisarías a más de 20 km de otra (aislamiento alto).", x=0.6, y=6.55, w=6.1)
text(s, 7.1, 1.45, 5.6, 0.45, "Contexto", size=20, bold=True, color=rgb(VERDE))
text(s, 7.1, 1.9, 5.6, 1.55, "La relación original lista cada comisaría con su departamento, provincia, distrito, región policial, división y tipo (A a E), además de si es rural, sectorial o zonal. Las coordenadas venían juntas en una sola columna GPS y en dos formatos.", size=14, color=rgb(t["txt"]))
text(s, 7.1, 3.5, 5.6, 0.45, "Preguntas", size=20, bold=True, color=rgb(VERDE))
rect(s, 7.1, 3.98, 0.07, 1.45, VERDE)
text(s, 7.35, 3.98, 5.35, 1.45, [["¿Cuántas hay de cada tipo y qué parte está aislada?"], ["¿La distancia depende del tipo y del ámbito?"], ["¿Las que tienen lejos a la más cercana tienen también pocas alrededor?"]], size=14, bold=True, italic=True, color=rgb(t["tit"]), anchor=MSO_ANCHOR.MIDDLE)
text(s, 7.1, 5.55, 5.6, 0.45, "Objetivo", size=20, bold=True, color=rgb(VERDE))
text(s, 7.1, 6.0, 5.6, 0.9, "Ubicar las 1317 comisarías básicas sobre imagen satelital, con su tipo, región policial y coordenadas UTM por zona, y medir a qué distancia está la comisaría más cercana.", size=14, color=rgb(t["txt"]))
notes(s, "El contexto está tomado de la sección «Sobre los datos» de la app. Las tres preguntas son las que guían los gráficos en app.R (secciones 8.1, 8.2 y 8.3). El objetivo resume el texto de la portada de la app.")

# 4. DATASET
s = nueva("Dataset")
text(s, 0.6, 1.4, 7.6, 0.4, [["Las 14 columnas se leen como ", ("character", {"bold": True}), "; en la limpieza cambian 4."]], size=14, color=rgb(t["txt"]))
filas = [["Campo", "Al leer", "Final", "Descripción"], ["CODIGO INEI", "character", "character", "4 dígitos; conserva el 0 inicial (0957)"],
         ["CODIGO CPNP", "character", "character", "Identificador de la comisaría"], ["NOMBREDD, PP, DI", "character", "character", "Departamento, provincia y distrito"],
         ["GPS", "character", "lat, long: numeric", "«lat,long» decimal o grados-min-seg"],
         ["MACREGPOL, REGPOL, DIVPOL", "character", "character", "Macro región, región y división"], ["COMISARÍA", "character", "character", "Nombre, p. ej., «CPNP ILO»"],
         ["TIPO*", "character", "character", "Categoría de A (mayor) a E (menor)"], ["RURAL*, SECTORIAL*, ZONAL*", "character", "logical", "«X» = TRUE; vacío = FALSE"]]
tabla(s, t, 0.6, 1.9, 7.6, filas, [2.65, 1.0, 1.5, 2.45], size=12.5, alto=0.52)
encajar(s, C("c_csv.jpg"), 8.55, 1.45, 4.2, 1.6, alinear="izq")
hechos = [("Fuente", "Relación de comisarías PNP básicas a nivel nacional, noviembre de 2019"),
          ("Registros", "1331 filas leídas → 1318 comisarías → 1317 en el mapa"), ("Formato", "CSV (comisarias_1318.csv), 17 columnas; las 3 últimas vacías")]
for i, (a, b) in enumerate(hechos):
    y = 3.35 + i * 1.12
    text(s, 8.55, y, 4.2, 0.35, a, size=15, bold=True, color=rgb(VERDE)); text(s, 8.55, y + 0.36, 4.2, 0.7, b, size=14, color=rgb(t["txt"]))
notes(s, "Explicar la tabla: 14 columnas con datos y 3 vacías. Todo se lee como character a propósito, para no perder los ceros del código INEI y para que R no adivine tipos. Después de limpiar, RURAL, SECTORIAL y ZONAL pasan a logical (la X es TRUE) y del GPS salen lat y long como numeric. Se hace con col_types = cols(.default = col_character()). Comprobado con sapply(datos, class). La imagen es la vista del archivo original: dos filas de título y luego el encabezado.")

# 5. FLUJO DE DATOS (flechas como en la plantilla)
s = nueva("Flujo de datos")
etapas = [("Carga de datos", ["read_csv(skip = 2): salta el título y la línea vacía", "Todo como texto (col_character)", "Busca el CSV por «1318» y avisa si falta un archivo"]),
          ("Inspección", ["glimpse() y NA por columna", "12 filas repetidas: son las filas vacías del final", "count(): TIPO de A a E; RURAL solo «X» o vacío"]),
          ("Validación", ["14 columnas útiles, sin tildes", "Fuera 13 filas sin nombre", "NA en RURAL/SECTORIAL/ZONAL = FALSE", "Fuera CPNP Quichuas: cae a ~630 km de su provincia", "leer_gps(): 2 números = decimal; 6 = GMS"]),
          ("Derivación de datos", ["Zona UTM = floor((long + 180) / 6) + 1", "EPSG = 32700 + zona", "Este y Norte con st_transform() por zona", "4 variables nuevas"]),
          ("Visualización", ["leaflet y ggplot2 dentro de Shiny", "Guarda comisarias_utm.csv y mapa_comisarias.html"])]
for i, (et, its) in enumerate(etapas):
    x = 0.6 + i * 2.44
    sh = s.shapes.add_shape(MSO_SHAPE.PENTAGON if i == 0 else MSO_SHAPE.CHEVRON, Inches(x), Inches(1.5), Inches(2.5), Inches(0.75))
    sh.fill.solid(); sh.fill.fore_color.rgb = rgb(VERDE if i % 2 == 0 else GRIS); sh.line.fill.background(); sh.shadow.inherit = False
    text(s, x + (0.2 if i == 0 else 0.42), 1.5, 1.85, 0.75, et, size=15, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line=0.9)
    text(s, x + 0.08, 2.45, 2.25, 3.8, [["· " + it] for it in its], size=13, color=rgb(t["txt"]), line=1.0)
    for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(7)
encajar(s, recorte("s03_mapa.jpg", (290, 880, 2600, 1720), "mapa"), 10.4, 4.55, 2.35, 1.6)
pie(s, "Resultado del flujo: 1317 comisarías con coordenadas UTM y 4 variables nuevas; 0 filas quedaron sin ubicar.", y=6.45)
notes(s, "Recorrer las cinco etapas. Lo clave: en la inspección se vio que el GPS mezcla formatos y que los vacíos de RURAL no son datos faltantes; en la validación se quitó Quichuas porque su coordenada cae fuera de su provincia.")

# 6. NUEVAS VARIABLES (1/2)
s = nueva("Nuevas variables (1/2)")
bloque(s, 0.6, 1.5, 4.05, 5.2, "ambito", ['if_else(rural, "Rural",', '        "Urbana")'],
       "El CSV solo marca con «X» las rurales; esta variable nombra los dos grupos para filtrar y comparar.", "character", "876 rurales y 441 urbanas.")
bloque(s, 4.85, 1.5, 4.05, 5.2, "dist_cercana_km", ["cercana <- st_nearest_feature(x)", "st_distance(geometry,", "  geometry[cercana],", "  by_element = TRUE) / 1000"],
       "Mide a qué distancia está el apoyo de otra comisaría.", "numeric (km, 2 decimales)", "mediana 7,44 km; máximo 237,27 km (CPNP Torres Causana, Loreto).")
encajar(s, recorte("s06_seleccion_graf.jpg", (270, 640, 1500, 1500), "sel"), 9.15, 1.5, 3.6, 4.8)
pie(s, "En la app: «la más cercana está a 2,19 km» (CPNP Ilo) y el gráfico por ámbito.", x=9.15, y=6.35, w=3.6)
notes(s, "Dos de las cuatro variables nuevas. ámbito ordena el dato de RURAL; dist_cercana_km usa sf: st_nearest_feature busca la más cercana sin contarse a sí misma y st_distance mide la distancia en línea recta, en metros, y se pasa a km.")

# 7. NUEVAS VARIABLES (2/2) – bandas horizontales
s = nueva("Nuevas variables (2/2)")
for i, (nom, form, porque, tipo, res) in enumerate([
        ("aislamiento", ["cut(dist_cercana_km,", "  breaks = c(0, 5, 20, Inf),", '  labels = c("Bajo", "Medio", "Alto"))'],
         "Agrupa la distancia en tres niveles para contar, filtrar y comparar; «Alto» responde la pregunta.", "factor (Bajo, Medio, Alto)", "489 bajo, 658 medio y 170 alto."),
        ("cerca_50km", ["lengths(st_is_within_distance(", "  geometry, geometry,", "  dist = 50000)) - 1"],
         "La distancia dice si el apoyo está cerca; esta, si es una comisaría o muchas. Se resta 1 porque cada una se cuenta a sí misma.", "numeric (conteo)", "20 comisarías no tienen ninguna otra a menos de 50 km.")]):
    y = 1.5 + i * 2.6
    rect(s, 0.6, y, 8.3, 2.4, CLARO); rect(s, 0.6, y, 0.08, 2.4, VERDE)
    text(s, 0.85, y + 0.15, 3.2, 0.4, nom, size=19, bold=True, color=rgb(t["tit"]))
    codigo(s, 0.85, y + 0.65, 3.55, 1.5, form, size=11.5)
    text(s, 4.65, y + 0.18, 4.1, 2.1, [[("¿Por qué? ", {"bold": True, "color": rgb(VERDE)}), porque], [("Tipo de dato final: ", {"bold": True, "color": rgb(VERDE)}), tipo],
                                      [("En los datos: ", {"bold": True, "color": rgb(VERDE)}), res]], size=13.5, color=rgb(t["txt"]))
    for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(6)
encajar(s, C("s09_moq_barras.jpg"), 9.2, 1.5, 3.55, 4.7)
pie(s, "Moquegua en la app: aislamiento por tipo.", x=9.2, y=6.3, w=3.55)
notes(s, "aislamiento convierte la distancia en tres niveles: hasta 5, de 5 a 20 y más de 20 km. cerca_50km cuenta cuántas otras comisarías hay a menos de 50 km; juntas distinguen una comisaría lejana pero rodeada de otras de una realmente sola.")

# 8–11. ESTRUCTURA DE LA APP con capturas del código (archivo y líneas reales)
K = lambda k: os.path.join(FOT, "codigo", k + ".png")
V = rgb(VERDE)
def etiqueta(s, x, y, w, fn, desc, size=13.5, h=0.75):
    tb = text(s, x, y, w, h, [[(fn, {"bold": True, "color": V, "size": size + 2})], [desc]], size=size, color=rgb(t["txt"]), line=1.02)
    tb.text_frame.paragraphs[0].runs[0].font.name = CODIGO
    return tb
def pon(s, k, x, y, w):
    iw, ih = Image.open(K(k)).size
    s.shapes.add_picture(K(k), Inches(x), Inches(y), width=Inches(w)); return y + w * ih / iw

# 8. UI (1/3): ui <- htmlTemplate() – sección 9 de app.R
s = nueva("Shiny UI (1/3): htmlTemplate()")
pon(s, "k9", 0.6, 1.42, 5.6)
args = [("departamentos", "opciones del selector: «Todo el Perú» y los 25 departamentos con su nombre legible (nombre())."),
        ("tipos", "las casillas A a E."), ("colores, colores_tipo", "la paleta de app.R, que la plantilla pasa al CSS."),
        ("total", "el número de comisarías, escrito con miles()."),
        ("indicadores", "las 4 cifras de «Sobre los datos», hechas con indicador(): se calculan para que siempre coincidan con los datos.")]
text(s, 6.55, 1.42, 6.2, 0.45, "Lo que app.R le pasa a la plantilla", size=17, bold=True, color=V)
tb = text(s, 6.55, 1.92, 6.2, 3.3, [[(a, {"bold": True, "color": V}), "  " + b] for a, b in args], size=13, color=rgb(t["txt"]), line=1.02)
for p in tb.text_frame.paragraphs:
    p.space_after = Pt(6); p.runs[0].font.name = CODIGO
encajar(s, recorte("s02_sobre.jpg", (270, 675, 2610, 965), "kpis"), 6.55, 5.35, 6.2, 0.95, alinear="izq")
pie(s, "Resultado en la app: los indicadores de la sección «Sobre los datos».", x=6.55, y=6.4, w=6.2)
notes(s, "Sección 9 de app.R (líneas 415 a 440). htmlTemplate() es la estructura principal: la página está en plantilla_shiny.html y cada {{ }} se reemplaza por un elemento de Shiny. Aquí solo se le pasan los valores que necesita y que salen de los datos.")

# 9. UI (2/3): inputs a la izquierda; leafletOutput y plotOutput apilados a la derecha
s = nueva("Shiny UI (2/3): inputs y outputs")
etiqueta(s, 0.6, 1.45, 6.0, "inputs Shiny", "5 en el panel: departamento (Todo el Perú + 25), buscador, tipo A–E, ámbito (Todas, Rural, Urbana) y limpiar. Además, 8 por clic en el mapa, los gráficos y la tabla.", size=13, h=1.0)
yb = pon(s, "u3", 0.6, 2.5, 6.0)
encajar(s, C("s03b_filtros.jpg"), 0.6, yb + 0.12, 6.0, 6.85 - yb - 0.12, alinear="izq")
etiqueta(s, 7.25, 1.45, 5.5, "leafletOutput", "2 mapas: Esri World Imagery (por defecto), OpenStreetMap, CARTO y nombres de Esri.", size=12.5, h=0.75)
yb = pon(s, "u4", 7.25, 2.25, 5.2)
etiqueta(s, 7.25, yb + 0.12, 5.5, "plotOutput", "3 gráficos: barras, cajas y dispersión (con clic).", size=12.5, h=0.5)
pon(s, "u5", 7.25, yb + 0.68, 5.2)
notes(s, "Los inputs están en plantilla_shiny.html, líneas 103 a 114, dentro de la barra de filtros (abajo, cómo se ven). Los proveedores del mapa se agregan en app.R, líneas 213 a 220, y el mapa se muestra con leafletOutput(\"mapa\") en la línea 122 de la plantilla. Los tres gráficos se colocan en las líneas 130 a 132; la dispersión tiene click = \"clic_punto\".")

# 10. UI (3/3): CSS propio – título arriba, dos capturas lado a lado, tres columnas abajo
s = nueva("Shiny UI (3/3): CSS propio")
text(s, 0.6, 1.42, 12.15, 0.75, [[("www/atlas.css", {"bold": True, "color": V}), "  define la paleta y las fuentes; los colores de los datos los pone app.R a través de la plantilla, así un color significa siempre lo mismo."]], size=14, color=rgb(t["txt"]))
s.shapes[-1].text_frame.paragraphs[0].runs[0].font.name = CODIGO
pon(s, "u2", 0.6, 2.3, 6.0)
pon(s, "u2b", 6.85, 2.3, 5.9)
for i, (a, b) in enumerate([("Paleta", "azul marino #1E2A78 y #0B1220, rojo #C8202F y dorado #F2A33A; datos: naranjas A–E y celeste #00B1D2."),
                             ("Formas y tipografía", "esquinas de 2 px y tarjetas con borde fino; Rajdhani en títulos y Nunito Sans en texto."),
                             ("Distribución", "menú fijo, portada con mapa y 3 pestañas con la misma barra de filtros; se adapta a 980 y 560 px.")]):
    x = 0.6 + i * 4.1
    text(s, x, 5.3, 3.9, 0.4, a, size=15, bold=True, color=V); text(s, x, 5.72, 3.9, 1.1, b, size=13, color=rgb(t["txt"]))
notes(s, "El CSS propio está en www/atlas.css: las líneas 1 a 9 definen la paleta y las dos fuentes. Los colores de los datos se definen una sola vez en app.R y pasan al CSS en plantilla_shiny.html, líneas 12 a 22.")

# 11. SERVER (1/6): organización – tabla de secciones y funciones de ayuda
s = nueva("Shiny server (1/6): organización")
filas = [["Sección", "Líneas", "Qué hace", "Salidas"],
         ["10.1 Filtros", "459–519", "buscado(), sin_dep(), filtradas(); limpiar y quitar filtros", "contador, activos, sugerencias"],
         ["10.2 Selección", "521–576", "codigo(), ver_en_mapa(), elegida()", "seleccion"],
         ["10.3 Datos de gráficos", "578–583", "para_graficos()", "—"],
         ["10.4 Mapas", "585–619", "renderLeaflet ×2, leafletProxy, observe()", "mapa_inicio, mapa, sin_resultados"],
         ["10.5 Gráficos", "621–640", "hay_datos() y renderPlot ×3", "barras, cajas, dispersion"],
         ["10.6 Tarjetas", "642–703", "fila_barra() y renderUI ×4", "departamentos, tipos_barras, rural_urbana, zonas"],
         ["10.7 Directorio", "705–782", "orden, página, directorio(), descarga", "tabla, descargar"]]
tabla(s, t, 0.6, 1.45, 7.6, filas, [1.85, 0.85, 2.6, 2.3], size=12, alto=0.62)
text(s, 8.55, 1.45, 4.2, 0.75, [[("Antes del server: ", {"bold": True, "color": V}), "dos funciones de ayuda."]], size=14, color=rgb(t["txt"]))
pon(s, "k10", 8.55, 2.05, 4.2)
text(s, 8.55, 4.75, 4.2, 1.9, [[("simplificar()", {"bold": True, "color": V}), " quita tildes y mayúsculas para que «cañete» y «CANETE» se encuentren igual."],
                               [("boton()", {"bold": True, "color": V}), " crea un botón que al pulsarlo cambia input$<id>."]], size=13, color=rgb(t["txt"]))
for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(6); p.runs[0].font.name = CODIGO
notes(s, "El servidor está entre las líneas 457 y 783 y se divide en siete secciones, numeradas en los comentarios de app.R. Las funciones de ayuda simplificar() y boton() están antes, en las líneas 443 a 455.")

# 12. SERVER (2/6): 10.1 Filtros – texto e imagen a la izquierda, código a la derecha
s = nueva("Shiny server (2/6): filtros")
txt = [("buscado()", "lee el buscador y espera 300 ms (debounce) a que se deje de escribir."),
       ("sin_dep()", "aplica tipo, ámbito y búsqueda; todo menos el departamento, porque su gráfico muestra siempre los 25."),
       ("filtradas()", "agrega el departamento: de aquí salen el mapa, los gráficos y el directorio."),
       ("quitar_filtro()", "limpia uno o todos los filtros (botón «Limpiar filtros» y las × de los filtros activos)."),
       ("renderText / renderUI", "el contador, los filtros activos y las sugerencias del buscador (líneas 487 a 519).")]
tb = text(s, 0.6, 1.42, 6.9, 3.6, [[(a, {"bold": True, "color": V}), "  " + b] for a, b in txt], size=13, color=rgb(t["txt"]), line=1.02)
for p in tb.text_frame.paragraphs: p.space_after = Pt(6); p.runs[0].font.name = CODIGO
encajar(s, C("c_buscador.jpg"), 0.6, 5.0, 3.0, 1.85, alinear="izq")
pie(s, "Sugerencias al escribir «ilo» en el buscador.", x=3.0, y=5.1, w=3.6)
pon(s, "k101", 7.75, 1.42, 5.0)
notes(s, "Sección 10.1 (líneas 459 a 519). Todo el servidor parte de filtradas(). sin_dep() existe aparte porque el gráfico de departamentos siempre muestra los 25.")

# 13. SERVER (3/6): 10.2 Selección – código a la izquierda; texto, código y franja a la derecha
s = nueva("Shiny server (3/6): selección")
pon(s, "k102", 0.6, 1.42, 5.6)
text(s, 6.55, 1.42, 6.2, 1.9, [[("codigo()", {"bold": True, "color": V}), " guarda la comisaría elegida en el mapa, en la dispersión, en el buscador o en el directorio."],
                               [("ver_en_mapa()", {"bold": True, "color": V}), " la elige, abre la pestaña del mapa y se acerca a ella (setView, zoom 13) con su pop-up."]], size=13, color=rgb(t["txt"]))
for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(6); p.runs[0].font.name = CODIGO
yb = pon(s, "k102b", 6.55, 3.35, 6.2)
text(s, 6.55, yb + 0.1, 6.2, 0.6, "Si un filtro oculta la elegida, la selección se borra; elegida() devuelve su fila.", size=13, color=rgb(t["txt"]))
encajar(s, C("c_seleccion.jpg"), 6.55, yb + 0.75, 6.2, 0.4, alinear="izq")
notes(s, "Sección 10.2 (líneas 521 a 576). Hay cuatro formas de elegir una comisaría: clic en el marcador, «Ver» en el directorio o en una sugerencia, y clic en un punto de la dispersión. output$seleccion (líneas 565 a 576) muestra la franja de arriba.")

# 14. SERVER (4/6): 10.3 y 10.4 – código de 10.3 y texto a la izquierda arriba, mapa abajo; 10.4 a la derecha
s = nueva("Shiny server (4/6): datos de gráficos y mapas")
text(s, 0.6, 1.42, 6.2, 0.6, [[("10.3 para_graficos()", {"bold": True, "color": V}), "  los filtrados y, si hay una elegida, solo su departamento."]], size=13, color=rgb(t["txt"]))
s.shapes[-1].text_frame.paragraphs[0].runs[0].font.name = CODIGO
pon(s, "g1r", 0.6, 2.05, 6.2)
text(s, 0.6, 3.85, 6.2, 1.3, [[("10.4 Mapas", {"bold": True, "color": V}), "  renderLeaflet() los dibuja una vez; al filtrar, leafletProxy() cambia solo los puntos y acerca el mapa. observe() pone el aro rojo sobre la elegida."]], size=13, color=rgb(t["txt"]))
s.shapes[-1].text_frame.paragraphs[0].runs[0].font.name = CODIGO
foto(s, "s07_loreto.jpg", 0.6, 5.15, 6.2, 1.7, focus=(0.4, 0.5), ruta=recorte("s07_loreto.jpg", (290, 880, 2600, 1720), "lor"))
pon(s, "k104", 7.15, 1.42, 5.6)
notes(s, "10.3 en las líneas 578 a 583 y 10.4 en las líneas 585 a 619. Abajo, el mapa filtrado por Loreto: solo cambiaron los puntos, no el mapa entero.")

# 15. SERVER (5/6): 10.5 y 10.6 – código a la izquierda, texto arriba y pantalla de estadísticas abajo a la derecha
s = nueva("Shiny server (5/6): gráficos y tarjetas")
pon(s, "k105", 0.6, 1.42, 6.0)
text(s, 6.95, 1.42, 5.8, 2.6, [[("hay_datos()", {"bold": True, "color": V}), " usa validate(need()): si los filtros no dejan ninguna comisaría, el gráfico muestra un mensaje. La app no usa req()."],
                               [("renderPlot() ×3", {"bold": True, "color": V}), " barras, cajas y dispersión, con res = 96 y texto alternativo."],
                               [("10.6 Tarjetas", {"bold": True, "color": V}), " fila_barra() y 4 renderUI (líneas 642 a 703); ver Gráficos (4/4)."]], size=13, color=rgb(t["txt"]))
for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(6); p.runs[0].font.name = CODIGO
encajar(s, C("s08_estadisticas.jpg"), 6.95, 4.15, 5.8, 2.7, alinear="izq")
notes(s, "10.5 en las líneas 621 a 640. Cada renderPlot llama a hay_datos() y a la función del gráfico con para_graficos(); cajas y dispersión reciben además elegida().")

# 16. SERVER (6/6): 10.7 Directorio – código grande a la izquierda; texto, código y captura a la derecha
s = nueva("Shiny server (6/6): directorio")
pon(s, "k107", 0.6, 1.42, 5.6)
text(s, 6.55, 1.42, 6.2, 1.25, [[("orden() y pagina()", {"bold": True, "color": V}), " con reactiveVal(): un clic en el encabezado ordena y otro invierte; 15 filas por página."]], size=13, color=rgb(t["txt"]))
s.shapes[-1].text_frame.paragraphs[0].runs[0].font.name = CODIGO
yb = pon(s, "k107b", 6.55, 2.3, 6.2)
text(s, 6.55, yb + 0.08, 6.2, 0.6, "downloadHandler() descarga el CSV filtrado; outputOptions() hace que Shiny calcule los elementos ocultos.", size=12.5, color=rgb(t["txt"]))
foto(s, "s10_directorio.jpg", 6.55, yb + 0.75, 6.2, 6.85 - yb - 0.75, focus=(0.5, 0.62))
notes(s, "Sección 10.7 (líneas 705 a 782): tabla con orden y páginas (output$tabla, líneas 729 a 770), descarga del CSV filtrado (772 a 776) y outputOptions para los elementos ocultos (778 a 782).")

# 10. MAPA INTERACTIVO: capas y marcadores
s = nueva("Mapa interactivo: capas y marcadores")
encajar(s, recorte("s03_mapa.jpg", (290, 880, 2600, 1720), "mapa"), 0.6, 1.45, 9.0, 3.3, alinear="izq")
encajar(s, C("c_leyenda.jpg"), 9.95, 1.45, 2.8, 3.3)
info = [("¿Capa base?", "Satélite (Esri World Imagery) por defecto; también Calles (OpenStreetMap), Claro (CARTO) y «Nombres y límites» de Esri encima."),
        ("¿Qué variables?", "Tipo (color y tamaño), aislamiento alto (anillo) y la comisaría elegida (aro rojo)."),
        ("¿Por qué círculos?", "addCircleMarkers con color naranja y radio de 9 a 4,5 px de A a E: la jerarquía se entiende sin leer la leyenda. El anillo celeste no tapa el color del tipo y se puede apagar.")]
for i, (a, b) in enumerate(info):
    x = 0.6 + i * 4.1
    text(s, x, 5.0, 3.9, 0.4, a, size=16, bold=True, color=rgb(VERDE)); text(s, x, 5.42, 3.9, 1.3, b, size=13.5, color=rgb(t["txt"]))
notes(s, "Capas: fondo satelital y tres alternativas en el control de capas. Paneles con zIndex 410, 420 y 430 para que las aisladas y la elegida queden siempre encima. Hay escala en metros y minimapa.")

# 11. MAPA INTERACTIVO: la ficha (popup)
s = nueva("Mapa interactivo: la ficha (pop-up)")
encajar(s, C("c_popup.jpg"), 0.6, 1.45, 4.6, 5.3, alinear="izq")
filas = [["Parte de la ficha", "Campos", "Por qué"], ["Etiquetas", "Tipo, ámbito, sectorial, zonal", "Se ve la categoría sin leer la tabla"],
         ["Del dataset", "Departamento, provincia, distrito, región, división, código CPNP", "Ubica la comisaría en el territorio y en la PNP"],
         ["Calculado por nosotras", "Más cercana (km), aislamiento, a menos de 50 km", "Responde la pregunta del proyecto"],
         ["Coordenadas", "Zona UTM (EPSG) y Este / Norte en metros", "Para usarlas en un SIG"]]
tabla(s, t, 5.6, 1.5, 7.15, filas, [1.9, 2.85, 2.4], size=13, alto=0.82)
text(s, 5.6, 5.8, 7.15, 0.8, "El pop-up se arma una sola vez con paste0() y lo usan las dos capas de puntos. Ejemplo: CPNP Ilo, la más cercana a 2,19 km, aislamiento bajo, 4 comisarías a menos de 50 km, zona 19S (EPSG 32719).", size=13.5, color=rgb(t["txt"]))
notes(s, "La ficha separa lo que trae el dataset de lo que calculamos. Mostrar el ejemplo de la CPNP Ilo, que se abre desde el buscador.")

# 14–17. GRÁFICOS – bloque de la plantilla (tipo, qué muestra, código, reactivo a) con capturas de app.R
def bloque_g(s, x, y, w, h, tipo, muestra, size=13):
    tb = text(s, x, y, w, h, [[("Tipo: ", {"bold": True, "color": V}), tipo], [("¿Qué muestra? ", {"bold": True, "color": V}), muestra]], size=size, color=rgb(t["txt"]), line=1.02)
    for p in tb.text_frame.paragraphs: p.space_after = Pt(5)
def reactivo(s, x, y, w, h, txt, size=13):
    text(s, x, y, w, h, [[("Reactivo a: ", {"bold": True, "color": V}), txt]], size=size, color=rgb(t["txt"]), line=1.02)

# 14. Gráfico 1 – barras: gráfico y texto lado a lado, código de reacción abajo; función a la derecha
s = nueva("Gráficos (1/4): barras")
encajar(s, C("s08_barras.jpg"), 0.6, 1.4, 2.95, 2.6, alinear="izq")
bloque_g(s, 3.7, 1.4, 2.45, 2.65, "barras apiladas (geom_bar y geom_text).", "¿cuántas hay de cada tipo y qué parte está aislada? Encima de cada barra, el % con aislamiento alto.", size=12.5)
reactivo(s, 0.6, 4.15, 5.55, 0.9, "para_graficos(): los filtros de departamento, buscador, tipo y ámbito; si hay una comisaría elegida, solo su departamento.", size=12.5)
pon(s, "g1r", 0.6, 5.1, 5.55)
pon(s, "g1", 6.45, 1.4, 6.3)
notes(s, "La función grafico_barras está en app.R, líneas 337 a 358. «Alto» va pegado a la base para comparar su altura entre tipos. Los datos llegan de para_graficos() (líneas 578 a 583) y se dibuja con renderPlot en las líneas 627 a 630.")

# 15. Gráfico 2 – cajas: función a la izquierda; a la derecha gráfico y texto, eje logarítmico y reacción
s = nueva("Gráficos (2/4): diagrama de cajas")
pon(s, "g2", 0.6, 1.4, 5.0)
encajar(s, C("s08_cajas.jpg"), 5.95, 1.4, 4.4, 2.5, alinear="izq")
bloque_g(s, 10.5, 1.4, 2.25, 2.6, "cajas (geom_boxplot), un panel por ámbito.", "¿la distancia depende del tipo y del ámbito?", size=12.5)
text(s, 5.95, 4.0, 6.8, 0.4, [[("Eje y línea de 20 km: ", {"bold": True, "color": V}), "la distancia va de 0,15 a 237 km, por eso escala logarítmica."]], size=12.5, color=rgb(t["txt"]))
yb = pon(s, "g2e", 5.95, 4.42, 5.6)
reactivo(s, 5.95, yb + 0.1, 6.8, 0.75, "para_graficos() y elegida(): la comisaría elegida aparece con aro rojo. Con menos de 5 comisarías en un grupo, se dibujan puntos.", size=12.5)
notes(s, "grafico_cajas está en las líneas 360 a 388; el eje logarítmico y la línea de 20 km, en las líneas 330 a 335. Se dibuja con renderPlot en las líneas 632 a 635, que le pasa para_graficos() y elegida().")

# 16. Gráfico 3 – dispersión: a la izquierda texto, gráfico y clic (de arriba abajo); función a la derecha
s = nueva("Gráficos (3/4): dispersión")
bloque_g(s, 0.6, 1.4, 6.1, 1.2, "dispersión (geom_point).", "¿las que tienen lejos a la más cercana tienen también pocas alrededor? Arriba a la izquierda queda el caso más crítico: lejos y con pocas.", size=12.5)
encajar(s, C("s08_dispersion.jpg"), 0.6, 2.65, 6.1, 2.1, alinear="izq")
reactivo(s, 0.6, 4.85, 6.1, 0.55, "filtros y elegida(); al hacer clic en un punto (input$clic_punto) se abre esa comisaría en el mapa.", size=12.5)
pon(s, "g3c", 0.6, 5.42, 5.6)
pon(s, "g3", 7.0, 1.4, 5.75)
notes(s, "grafico_dispersion está en las líneas 390 a 412. El clic se maneja en las líneas 542 a 547: nearPoints() busca el punto más cercano al clic y ver_en_mapa() abre la comisaría en el mapa.")

# 17. Gráfico 4 – tarjetas HTML: captura arriba a la izquierda, clic y texto abajo; función a la derecha
s = nueva("Gráficos (4/4): tarjetas en HTML")
encajar(s, C("s08_tarjetas.jpg"), 0.6, 1.4, 6.3, 2.85, alinear="izq")
bloque_g(s, 4.75, 1.4, 2.15, 2.9, "barras hechas con HTML (fila_barra), no con ggplot.", "comisarías por departamento, tipo, rural/urbana y zona UTM.", size=12)
reactivo(s, 0.6, 4.4, 6.3, 0.75, "sin_dep(): siempre muestra los 25 departamentos. Un clic en uno envía input$clic_dep y lo filtra; un segundo clic quita el filtro.", size=12.5)
pon(s, "g4c", 0.6, 5.2, 6.0)
pon(s, "g4", 7.15, 1.4, 5.6)
notes(s, "Las tarjetas están en las líneas 642 a 703: fila_barra (643 a 649) dibuja cada barra con HTML y output$departamentos (652 a 664) arma la lista. El clic en un departamento se maneja en las líneas 666 a 670.")

# 16. INTERFAZ (collage de vistas + paleta)
s = nueva("Interfaz")
foto(s, "s01_inicio.jpg", 0.6, 1.45, 6.9, 3.25, focus=(0.5, 0.35))
foto(s, "s02_sobre.jpg", 0.6, 4.85, 3.38, 1.85, focus=(0.5, 0.7)); foto(s, "s10_directorio.jpg", 4.12, 4.85, 3.38, 1.85, focus=(0.5, 0.75))
text(s, 7.85, 1.45, 4.9, 0.4, "Paleta de la página", size=16, bold=True, color=rgb(VERDE))
for i, (c, n) in enumerate([("#1E2A78", "azul"), ("#C8202F", "rojo"), ("#F2A33A", "dorado"), ("#151A24", "tinta")]):
    rect(s, 7.85 + i * 1.22, 1.9, 1.1, 0.42, c); text(s, 7.85 + i * 1.22, 2.35, 1.1, 0.3, n, size=11, color=rgb(t["sec"]), align=PP_ALIGN.CENTER)
text(s, 7.85, 2.8, 4.9, 0.4, "Colores de los datos", size=16, bold=True, color=rgb(VERDE))
for i, c in enumerate(["#FEE3CC", "#FCB886", "#F68A48", "#E2621F", "#B74A12"]):
    rect(s, 7.85 + i * 0.5, 3.25, 0.45, 0.42, c)
rect(s, 10.5, 3.25, 0.95, 0.42, "#00B1D2"); rect(s, 11.6, 3.25, 0.95, 0.42, "#C8202F")
text(s, 7.85, 3.7, 2.45, 0.3, "Tipo A → E", size=11, color=rgb(t["sec"]), align=PP_ALIGN.CENTER); text(s, 10.3, 3.7, 1.35, 0.3, "aislamiento alto", size=11, color=rgb(t["sec"]), align=PP_ALIGN.CENTER); text(s, 11.6, 3.7, 0.95, 0.3, "elegida", size=11, color=rgb(t["sec"]), align=PP_ALIGN.CENTER)
text(s, 7.85, 4.15, 4.9, 2.6, [[("Tipografía: ", {"bold": True, "color": rgb(VERDE)}), "Rajdhani en títulos y Nunito Sans en texto."],
                               [("Distribución: ", {"bold": True, "color": rgb(VERDE)}), "4 vistas (Inicio, Mapa, Estadísticas, Directorio) con la misma barra de filtros."],
                               [("Decisión: ", {"bold": True, "color": rgb(VERDE)}), "un color significa siempre lo mismo en el mapa, los gráficos y el CSS; se adapta a 980 y 560 px."]], size=13.5, color=rgb(t["txt"]))
for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(6)
notes(s, "Portada con el mapa decorativo, sección «Sobre los datos» con las cifras y el directorio con orden y páginas. La paleta se define una vez en app.R y pasa al CSS.")

# 17. VERSIÓN EN GOOGLE APPS SCRIPT
s = nueva("Versión web en Google Apps Script")
pasos = [("Google Sheets", "la hoja con las comisarías"), ("Código.gs", "getDatosComisarias() y latLonToUTM()"), ("HtmlService", "doGet() sirve index.html"), ("Navegador", "Leaflet y Chart.js; aislamiento con haversine")]
for i, (a, b) in enumerate(pasos):
    x = 0.6 + i * 3.15
    rect(s, x, 1.5, 2.6, 1.15, VERDE if i % 2 == 0 else GRIS)
    text(s, x + 0.12, 1.5, 2.36, 1.15, [[(a, {"bold": True, "size": 16})], [b]], size=12.5, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE, align=PP_ALIGN.CENTER)
    if i < 3: flecha(s, x + 2.65, 1.8, 0.45, 0.55)
filas = [["", "R Shiny", "Apps Script"], ["Datos", "CSV local", "Hoja de Google, en vivo"], ["Cálculos", "sf: st_distance(), st_transform()", "JavaScript: haversine y fórmulas UTM"],
         ["Gráficos", "ggplot2", "Chart.js y cajas en canvas"], ["Publicación", "Requiere R y RStudio", "Enlace web de Google"]]
tabla(s, t, 0.6, 3.0, 6.4, filas, [1.5, 2.35, 2.55], size=13, alto=0.6)
encajar(s, C("c_gs.jpg"), 7.3, 3.0, 5.45, 3.0, alinear="izq")
pie(s, "Código.gs busca cada columna por su encabezado, separa «lat,long» si vienen juntas y calcula UTM si falta.", y=6.4)
notes(s, "Además de Shiny, el grupo hizo una versión que lee los datos desde Google Sheets: así se pueden agregar comisarías sin tocar el código. Antes hubo un prototipo HTML estático con los datos dentro.")

# 18. RESULTADOS (preguntas con su respuesta en la app)
s = nueva("Resultados: preguntas que responde la app")
qa = [("¿Cuántas hay de cada tipo y qué parte está aislada?", "D 359, E 307, B 283, C 202 y A 166. Con aislamiento alto: E 16 %, D 15 %, C 14 %, B 10 % y A 7 %.", C("s08_barras.jpg"), (0.5, 0.6)),
      ("¿La distancia depende del tipo y del ámbito?", "Sobre todo del ámbito: mediana rural 9,32 km y urbana 2,29 km; 138 de las 170 aisladas son rurales.", C("s08_cajas.jpg"), (0.5, 0.5)),
      ("¿Las que tienen lejos a la más cercana tienen también pocas alrededor?", "20 comisarías no tienen ninguna otra a menos de 50 km; la más lejana es la CPNP Torres Causana (Loreto), a 237,27 km.", C("s08_dispersion.jpg"), (0.12, 0.5)),
      ("Ejemplo de uso: ¿cómo está Moquegua?", "Departamento = Moquegua: 18 comisarías; 2 con aislamiento alto, Ichuña (28,30 km) y Puquina (20,88 km). Las 4 de Ilo tienen aislamiento bajo o medio.", recorte("s09_moq_mapa.jpg", (290, 880, 2600, 1720), "moq"), (0.5, 0.5))]
for i, (q, a, f, fc) in enumerate(qa):
    x = 0.6 + (i % 2) * 6.2; y = 1.35 + (i // 2) * 2.8
    if "moq" in f: foto(s, os.path.basename(f), x, y, 5.95, 1.5, focus=fc, ruta=f)
    else: encajar(s, f, x, y, 5.95, 1.5, alinear="izq")
    text(s, x, y + 1.56, 5.95, 0.5, q, size=13.5, bold=True, color=rgb(t["tit"]), anchor=MSO_ANCHOR.BOTTOM, line=0.95)
    text(s, x, y + 2.1, 5.95, 0.62, a, size=12.5, color=rgb(t["txt"]))
notes(s, "Las tres primeras son las preguntas que app.R escribe para cada gráfico (8.1 barras, 8.2 cajas, 8.3 dispersión); la cuarta es un ejemplo de uso con el filtro de departamento. Todas las cifras salen de la app (comisarias_utm.csv).")

# 19. RESULTADOS: limitaciones
s = nueva("Resultados: limitaciones")
foto(s, "s07_loreto.jpg", 0.6, 1.45, 3.6, 4.85, focus=(0.4, 0.5), ruta=recorte("s07_loreto.jpg", (290, 880, 2600, 1720), "lor"))
pie(s, "Loreto en la app: comisarías con aislamiento alto.", x=0.6, y=6.35, w=3.6)
for i, (a, its) in enumerate([("De los datos", ["La relación es de noviembre de 2019 y solo incluye comisarías básicas.", "La distancia a la más cercana es en línea recta.", "En Lima y Callao la relación no marca ninguna comisaría como rural: allí todas figuran como urbanas.", "Se excluyó la CPNP Quichuas: su coordenada cae a unos 630 km de su provincia."]),
                              ("De la app", ["Se abre con Run App desde la carpeta atlas_shiny; app.R se detiene si falta un archivo.", "Los fondos del mapa (Esri, OpenStreetMap y CARTO) se cargan de internet.", "El aislamiento se mide con todas las comisarías del país, aunque haya filtros.", "comisarias_utm.csv y mapa_comisarias.html se guardan solo la primera vez: si cambian los datos, hay que borrarlos."])]):
    x = 4.55 + i * 4.15
    text(s, x, 1.45, 3.95, 0.45, a, size=18, bold=True, color=rgb(VERDE)); hline(s, x, 1.95, 3.95, "#C9CCC4", 1)
    text(s, x, 2.1, 3.95, 4.6, [["· " + it] for it in its], size=14, color=rgb(t["txt"]))
    for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(8)
notes(s, "Todo sale del propio proyecto: el título del CSV, los comentarios de app.R (secciones 2, 4 y 7) y la nota de la pestaña Estadísticas de la app.")

# 20. DEMOSTRACIÓN (video real de la app)
s = nueva("Demostración")
mov = s.shapes.add_movie(C("demo_app.mp4"), Inches(0.6), Inches(1.45), Inches(8.3), Inches(4.67), poster_frame_image=C("demo_poster.png"), mime_type="video/mp4")
pasos = ["Portada y cifras de los datos", "Buscar «Ilo» y abrir su ficha", "Ver los gráficos de la elegida (aro rojo)", "Clic en Loreto: filtra mapa y gráficos", "Solo tipo E, con los anillos de aislamiento", "Directorio: ordenar por Este y «Ver» en el mapa"]
text(s, 9.25, 1.45, 3.5, 0.4, "En el video (1 min 13 s)", size=16, bold=True, color=rgb(VERDE))
for i, p_ in enumerate(pasos):
    y = 1.95 + i * 0.7
    text(s, 9.25, y, 0.4, 0.6, str(i + 1), size=18, bold=True, color=rgb(VERDE)); text(s, 9.65, y + 0.03, 3.1, 0.65, p_, size=13, color=rgb(t["txt"]))
text(s, 0.6, 6.3, 12.15, 0.4, [[("En vivo: ", {"bold": True, "color": rgb(VERDE)}), "abrir app.R en RStudio desde la carpeta atlas_shiny (con el CSV) y presionar Run App."]], size=14, color=rgb(t["txt"]))
notes(s, "El video es una grabación de la app real. Si hay tiempo y conexión, hacer la demo en vivo siguiendo los mismos seis pasos.")

# 21. REFERENCIAS
s = nueva("Referencias")
refs = ["Chang, W., Cheng, J., Allaire, J., Sievert, C., Schloerke, B., Xie, Y., Allen, J., McPherson, J., Dipert, A., & Borges, B. (2023). shiny: Web application framework for R (Versión 1.8.0) [Paquete de R]. https://CRAN.R-project.org/package=shiny",
        "Cheng, J., Schloerke, B., Karambelkar, B., & Xie, Y. (s. f.). leaflet: Create interactive web maps with the JavaScript «Leaflet» library (Versión 2.2.2) [Paquete de R]. https://rstudio.github.io/leaflet/",
        "Pebesma, E. (2018). Simple features for R: Standardized support for spatial vector data. The R Journal, 10(1), 439–446. https://doi.org/10.32614/RJ-2018-009",
        "Relación de comisarías PNP básicas a nivel nacional a noviembre 2019 [Conjunto de datos, CSV]. (2019).",
        "Vaidyanathan, R., Xie, Y., Allaire, J., Cheng, J., Sievert, C., & Russell, K. (2023). htmlwidgets: HTML widgets for R (Versión 1.6.4) [Paquete de R]. https://CRAN.R-project.org/package=htmlwidgets",
        "Wickham, H. (2016). ggplot2: Elegant graphics for data analysis. Springer-Verlag New York.",
        "Wickham, H., François, R., Henry, L., Müller, K., & Vaughan, D. (2023). dplyr: A grammar of data manipulation (Versión 1.1.4) [Paquete de R]. https://CRAN.R-project.org/package=dplyr",
        "Wickham, H., Hester, J., & Bryan, J. (2024). readr: Read rectangular text data (Versión 2.1.5) [Paquete de R]. https://CRAN.R-project.org/package=readr"]
text(s, 0.6, 1.45, 8.6, 5.3, [[r] for r in refs], size=12.5, color=rgb(t["txt"]), line=1.0)
for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(7)
foto(s, "s03_mapa.jpg", 9.55, 1.45, 3.2, 5.25, focus=(0.42, 0.5), ruta=recorte("s03_mapa.jpg", (290, 880, 2600, 1720), "mapa"))
notes(s, "Paquetes de R en APA 7 (versiones con las que se probó la app para estas diapositivas; revisar las propias con packageVersion()). Fondos del mapa: Esri, OpenStreetMap y CARTO.")

prs.save(OUT); print("OK", OUT, len(prs.slides), "diapositivas")
