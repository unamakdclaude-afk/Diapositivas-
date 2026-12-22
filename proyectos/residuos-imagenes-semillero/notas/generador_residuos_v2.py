"""Generador v2: «Medición de residuos sólidos mediante procesamiento de imágenes» (3 diapositivas).
Uso: python3 generador_residuos_v2.py salida.pptx
Pedido de sbx (2026-12-18): solo 3 diapositivas, sin nombres, docente, balotario, referencias ni video.
v2 (2026-12-22): rehecha con las notas de un equipo de 3 revisores (diseño, contenido, público).
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "plantillas", "generador-pptx"))
import deck_base as D
from deck_base import text, rect, hline, vline, notes, nueva, foto, rgb
from paleta import FONT, TITULO, TEXTO, SECUNDARIO, ACENTO, SALVIA, BLANCO, LINEA
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_MARK

FIG = os.path.join(AQUI, "..", "material-de-apoyo", "figuras-v2")
D.iniciar(FIG, temas={"b": dict(bg="#FFFFFF", tit="#1E1E1E", txt="#222222", sec="#5A5A5A", a1="#2F5D46", a2="#7E9C83", motivo="archivo")},
          tmp="/tmp/recortes_residuos_v2")
W = 13.333
G = dict(color=ACENTO, bold=True)


def cred(s, x, y, w, t): text(s, x, y, w, 0.25, t, size=12, color=SECUNDARIO, line=1.0)


# ============ 1. ¿Cuánto hay aquí? ============
s, t = nueva("b", motivo_pie=False)
rect(s, 8.75, 0.96, W - 8.75, 7.5 - 0.96, "#E6EFE8")
text(s, 0.55, 1.2, 7.9, 1.2, ["Medición de residuos sólidos", "mediante procesamiento de imágenes"], size=34, bold=True, color=TITULO, line=0.95)
text(s, 0.55, 2.38, 7.9, 0.4, "Software que estima volumen y peso aproximado con fotos · Ilo, Perú", size=18.5, color=ACENTO, bold=True)
foto(s, "problema.jpg", 0, 3.0, 8.75, 3.3, focus=(0.5, 1))
text(s, 0.55, 6.42, 7.9, 0.7, [[("¿Cuánto hay aquí? ", dict(bold=True, color=TITULO)), "Se estima a ojo o se mide a mano: es lento, impreciso y dificulta planificar el recojo."]], size=18, line=1.0)
cred(s, 0.55, 7.12, 7.9, "Foto referencial, botadero en Perú: Mendoza Pinedo (2022), CC BY-SA 4.0, Wikimedia Commons")
ph = 4.75; pw = ph * 808 / 1629; px = 9.2
s.shapes.add_picture(os.path.join(FIG, "celular.png"), Inches(px), Inches(1.2), height=Inches(ph))
# marcador señalado con una línea fina
mx, my = 11.02, 3.355
m = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(mx - 0.13), Inches(my - 0.13), Inches(0.26), Inches(0.26))
m.fill.background(); m.line.color.rgb = ACENTO; m.line.width = Pt(2.25); D.sin_sombra(m)
hline(s, mx + 0.13, my, 11.8 - mx - 0.13, "#2F5D46", 2.25)
text(s, 11.86, 1.35, 1.35, 1.2, "Ejemplo: app de otro estudio con un bidón", size=16, line=1.0)
text(s, 11.86, my - 0.17, 1.35, 1.3, [[("Marcador", G)], "de referencia: da la escala"], size=16, line=1.0)
text(s, 9.2, 6.08, 3.9, 0.95, [[("Fotos + marcador = volumen.", G)], "El software lo calcula, guarda el historial y genera reportes."], size=18, line=1.0)
cred(s, 9.2, 7.12, 3.95, "App de Arbeiter y Grenzdörffer (2020), CC BY 4.0")
notes(s, """QUÉ DECIR (≈ 1 min)
• Preguntar al público: «¿cuántos metros cúbicos hay en esta foto?». Nadie lo sabe: el volumen se estima a ojo o con medición manual. Es lento e impreciso y complica planificar el recojo y los costos.
• Solución: un software que, con fotos del residuo y marcadores de referencia, calcula el volumen; con la densidad medida por tipo de residuo da el peso aproximado. Guarda historial y genera reportes.
• La app de la foto NO es nuestra: es la de Arbeiter y Grenzdörffer (2020), que midieron así un bidón. Los cuadritos blancos son sus marcadores. La foto del botadero es referencial (Perú; la ficha no indica la ciudad): no decir que es de Ilo.
• Pendiente: confirmar con Inti Pampa cómo miden hoy.""")

# ============ 2. Un mismo montón, tres pasos ============
s, t = nueva("b", motivo_pie=False)
text(s, 0.55, 1.15, 12.2, 0.6, "Cómo se calcula el volumen", size=32, bold=True, color=TITULO)
g = 0.06; pw = (W - 2 * g) / 3; ph = pw * 856 / 1330; y0 = 1.95
P3 = [("paso1_foto.jpg", "1  Fotos", "Varias, unidas y vistas desde arriba."),
      ("paso2_separado.jpg", "2  Separar", "Se distingue el residuo del suelo."),
      ("paso3_alturas.jpg", "3  Medir la altura", "Sale de comparar las fotos.\nÁrea × altura media = volumen.")]
for i, (f, a, b) in enumerate(P3):
    x = i * (pw + g); foto(s, f, x, y0, pw, ph)
    text(s, x + (0.55, 0.2, 0.2)[i], y0 + ph + 0.12, pw - (0.6, 0.25, 0.2)[i], 1.0, [[(a, dict(bold=True, size=22, color=ACENTO))], *b.split("\n")], size=18, line=1.0)
text(s, 0.55, 5.98, 12.2, 0.45, [[("Este montón, en otro estudio: 104,1 m³. ", dict(bold=True, color=TITULO)), "Con la densidad medida, el peso aproximado."]], size=22)
text(s, 11.55, y0 + ph - 0.36, 1.6, 0.3, "claro = más alto", size=16, bold=True, color=TITULO, align=PP_ALIGN.RIGHT)
text(s, 0.55, 6.46, 12.2, 0.35, [[("Nuestro aporte: ", G), "adaptar a los residuos de Ilo un método ya probado y medir su error."]], size=18)
cred(s, 0.55, 7.05, 12.0, "Escombros medidos con dron: Jiang et al. (2022, Figs. 10 y 11), CC BY 4.0. Composición y color propios.")
notes(s, """QUÉ DECIR (≈ 1,5 min)
• Es el MISMO montón en las tres imágenes. No es nuestro: son escombros medidos con dron por Jiang et al. (2022). Nosotros lo haremos con celular y marcador.
• Paso 1, fotos: varias tomas de dron unidas en una vista desde arriba (una sola foto no da el volumen exacto). Paso 2, segmentación: el modelo separa el residuo del suelo. Paso 3, profundidad: se conoce la altura de cada punto; el área por la altura media sobre la base da el volumen: 104,1 m³ en este caso (Fig. 11a del artículo).
• Si preguntan por el hueco del centro: es material que el modelo no clasificó como escombro, por eso no se suma.
• El volumen no es el peso: hay que multiplicar por la densidad, que mediremos por tipo de residuo con balanza y recipientes.
• Antecedentes: Arbeiter y Grenzdörffer (2020) midieron un bidón con fotos de celular; Alexopoulos et al. (2023) estimaron el nivel de llenado de contenedores de chatarra con aprendizaje profundo. Nuestra novedad es moderada: adaptar y probar el método con residuos de Ilo.
• Si preguntan por las imágenes: el fondo gris y la escala de verdes son nuestros; el recorte y las alturas salen de las figuras 10a y 10b.
REFERENCIAS (APA 7), por si las piden:
Alexopoulos, K., Catti, P., Kanellopoulos, G., Nikolakis, N., Blatsiotis, A., Christodoulopoulos, K., Kaimenopoulos, A., y Ziata, E. (2023). Deep learning for estimating the fill-level of industrial waste containers of metal scrap: A case study of a copper tube plant. Applied Sciences, 13(4), Artículo 2575. https://doi.org/10.3390/app13042575
Arbeiter, M., y Grenzdörffer, G. J. (2020). Automated volume measurement of a waste bin with a smartphone app based on photogrammetric methods. ISPRS Annals of the Photogrammetry, Remote Sensing and Spatial Information Sciences, V-2-2020, 329-334. https://doi.org/10.5194/isprs-annals-V-2-2020-329-2020
Jiang, Y., Huang, Y., Liu, J., Li, D., Li, S., Nie, W., y Chung, I.-H. (2022). Automatic volume calculation and mapping of construction and demolition debris using drones, deep learning, and GIS. Drones, 6(10), Artículo 279. https://doi.org/10.3390/drones6100279""")

# ============ 3. Dinero y tiempo ============
s, t = nueva("b", motivo_pie=False)
lado = 2.42; xr = W - 2 * lado - 0.05
foto(s, "bidon_fotos.jpg", xr, 0.96, lado, lado); foto(s, "bidon_laser.jpg", xr + lado + 0.05, 0.96, lado, lado)
text(s, xr, 3.5, 4.8, 0.35, "Fotos y láser en un mismo bidón", size=20, bold=True, color=ACENTO)
for k, (q, v) in enumerate((("Con fotos", "223 L (−7 %)"), ("Con escáner láser", "230 L (−4 %)"))):
    text(s, xr + k * (lado + 0.05), 3.88, lado, 0.6, [q, [(v, dict(bold=True, size=20))]], size=16, line=1.0)
text(s, xr, 4.55, 4.75, 0.8, "Bidón vacío de 240 L, en otro estudio. Ese láser no es el equipo de este presupuesto.", size=16, line=1.0)
text(s, 0.55, 1.15, 7.6, 0.6, "Presupuesto y cronograma", size=32, bold=True, color=TITULO)
text(s, 0.55, 1.74, 7.6, 0.4, "Máximo S/ 20 000 en 6 meses; el LiDAR es el 40 %", size=20, bold=True, color=ACENTO)
rub = [("Equipo con LiDAR (láser de profundidad)", 8000), ("Computador o nube", 3000), ("Asesoría y capacitación", 2500), ("Imprevistos", 2500),
       ("Balanza, recipientes y marcadores", 1500), ("Movilidad y materiales", 1500), ("Difusión", 1000)]
cd = CategoryChartData(); cd.categories = [r[0] for r in rub]; cd.add_series("Soles", [r[1] for r in rub])
ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.45), Inches(2.15), Inches(7.6), Inches(3.05), cd).chart
ch.has_legend = False; ch.has_title = False; ch.font.name = FONT; ch.font.size = Pt(16); ch.font.color.rgb = TEXTO
pl = ch.plots[0]; pl.gap_width = 35; pl.vary_by_categories = False; se = pl.series[0]
se.format.fill.solid(); se.format.fill.fore_color.rgb = rgb("#A9C3AE")
for i, (_, v) in enumerate(rub):
    d = se.points[i].data_label; d.position = XL_LABEL_POSITION.OUTSIDE_END; d.text_frame.text = "S/\u00a0" + f"{v:,}".replace(",", "\u00a0")
    r = d.text_frame.paragraphs[0].runs[0]; r.font.size = Pt(16); r.font.bold = True; r.font.name = FONT; r.font.color.rgb = TEXTO
p0 = se.points[0]; p0.format.fill.solid(); p0.format.fill.fore_color.rgb = ACENTO
ca = ch.category_axis; ca.reverse_order = True; ca.format.line.fill.background(); ca.major_tick_mark = XL_TICK_MARK.NONE; ca.has_major_gridlines = False
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.minimum_scale = 0; va.maximum_scale = 9500
hitos = [(1, "Mes 1", "Permisos y compra de equipos", "#5F8A6C"), (2, "Meses 2 y 3", "Banco de fotos con volumen y peso reales; modelo de visión", "#5F8A6C"),
         (1, "Mes 4", "Software con historial y reportes", "#5F8A6C"), (1, "Mes 5", "Pruebas en campo: medir el error", "#5F8A6C"), (1, "Mes 6", "Ajustes, manual y entrega", "#5F8A6C")]
u = (W - 1.1) / 6; x = 0.55
for n, m, a, c in hitos:
    rect(s, x, 5.42, n * u - 0.05, 0.22, c)
    text(s, x, 5.72, n * u - 0.2, 1.2, [[(m, dict(bold=True, size=18, color=ACENTO))], a], size=16, line=1.0)
    x += n * u
cred(s, 0.55, 7.05, 12.0, "Montos tope propuestos; falta cotizar. Pruebas sujetas a permiso. Imágenes: Arbeiter y Grenzdörffer (2020, Fig. 6), CC BY 4.0, sin los rótulos originales.")
notes(s, """QUÉ DECIR (≈ 1 min)
• Presupuesto máximo S/ 20 000: LiDAR 8 000 (40 %), computador o nube 3 000, asesoría y capacitación 2 500, imprevistos 2 500, balanza, recipientes y marcadores 1 500, movilidad y materiales 1 500, difusión 1 000. Son topes; falta cotizar cada rubro.
• Pregunta segura: «si basta con fotos, ¿para qué el LiDAR?». El LiDAR es un sensor láser que mide la profundidad. Como referencia, con otro equipo: Arbeiter y Grenzdörffer (2020, Tabla 2 y Fig. 6) midieron un bidón vacío de 240 L; con fotos salió 223 L y con un escáner láser terrestre 230 L. OJO: ese escáner no es el mismo equipo que el que compraremos. DEFINIR EN EL GRUPO si será parte del sistema o solo la referencia para comprobar el error de las fotos; el proyecto todavía no lo dice.
• Cronograma: 6 meses. Lo más importante es el mes 5: probar en campo y medir el error.
• Entregables: software funcionando, manual de uso, informe de pruebas y banco de fotos con volumen y peso reales.
• Impacto: mejores datos para planificar el manejo de residuos y menos tiempo de medición; replicable en otras empresas de Ilo.
RIESGOS, si preguntan: falta el permiso escrito de Inti Pampa; los residuos compactados o en bolsas dan más error.""")
D.prs.save(sys.argv[1]); print("OK")
