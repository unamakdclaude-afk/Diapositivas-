"""Turbina eólica de Arquímedes – deck mejorado (Daniel, 2026-12-22). Reemplaza el deck original (12 diap. con cajas azules).
Regla prioritaria n.º 1: cada diapositiva con una distribución distinta. Datos: SOLO del informe final del equipo.
Uso: python3 generador_turbina_v2.py <salida.pptx>
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "plantillas", "generador-pptx"))
import deck_base as D
from deck_base import text, rect, hline, vline, notes, nueva, titulo, nota, cita, tabla, foto, encajar, proceso, rgb, flecha
from paleta import BLANCO
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_MARKER_STYLE

BASE = os.path.join(AQUI, ".."); FOT = os.path.join(BASE, "material-de-apoyo", "fotos-deck"); FIG = os.path.join(BASE, "material-de-apoyo", "figuras")
OUT = sys.argv[1] if len(sys.argv) > 1 else "Turbina_v2.pptx"
TEMAS = {"viento": dict(bg="#EFF3F0", tit="#1D2B26", txt="#1E2A26", sec="#4C5E57", a1="#2F5D46", a2="#4A4F55", motivo="curvas"),
         "taller": dict(bg="#F3F1EC", tit="#2A3317", txt="#22261A", sec="#585E4A", a1="#5E6E2A", a2="#4A4F55", motivo="archivo"),
         "lab": dict(bg="#F5F4F0", tit="#1E1E1E", txt="#222222", sec="#5A5A5A", a1="#2F5D46", a2="#5B4B8A", motivo="cuadricula"),
         "mejora": dict(bg="#EEF1EC", tit="#1F2A22", txt="#1E2A22", sec="#4F5F55", a1="#3D6B4F", a2="#4A4F55", motivo="colinas")}
D.iniciar(FOT, temas=TEMAS, curso="Escuela Profesional de Ingeniería Ambiental · Energías Renovables y Eficiencia Energética", tmp="/tmp/recortes_turbina")
prs = D.prs
INF = "Informe final del equipo (2026)"
INT = ["Chalco Cahuaya, Belinda Katherin", "Caxi Arcata, Maycol Stalim", "Ccama Choquegonza, Yordan Edy", "Perez Quispe, Nayely Mayumi", "Pinto Sotomayor, Daniel Paul"]


def estilo_ejes(ch, t, size=13):
    D.estilo_grafico(ch, t, size)
    ch.category_axis.format.line.color.rgb = rgb("#B8C4BC"); ch.category_axis.tick_labels.font.size = Pt(size)


# 1. PORTADA – foto a sangre del prototipo midiendo
s, t = nueva("viento", franja=False, motivo_pie=False)
foto(s, "turbina_multimetro.jpg", 0, 0, 13.333, 7.5, focus=(0.6, 0.5), velo="#14201B")
rect(s, 0.45, 0.3, 2.05, 0.95, "#FFFFFF")
s.shapes.add_picture(D.LOGO_UNAM, Inches(0.55), Inches(0.4), height=Inches(0.75)); s.shapes.add_picture(D.LOGO_SELLO, Inches(1.5), Inches(0.36), height=Inches(0.8))
text(s, 0.6, 1.6, 7.5, 0.4, "ENERGÍAS RENOVABLES Y EFICIENCIA ENERGÉTICA · INGENIERÍA AMBIENTAL", size=13, bold=True, color=rgb("#C9DCCD"))
text(s, 0.6, 2.05, 7.5, 1.6, [["Turbina eólica"], ["de Arquímedes"]], size=50, bold=True, color=BLANCO, line=0.92)
text(s, 0.6, 3.75, 6.8, 0.9, "Diseño, construcción y evaluación eléctrica de un prototipo a escala con material reciclado", size=19, color=rgb("#E8EEE9"))
text(s, 0.6, 4.85, 6.8, 1.8, [[("Integrantes", {"bold": True, "color": rgb("#C9DCCD")})]] + [[n] for n in INT], size=14, color=BLANCO, line=1.08)
text(s, 0.6, 6.85, 7, 0.35, "Docente: Vizcarra Silva, Leila Marilyn · Ilo, 2026", size=13, color=rgb("#DCE6DE"))
notes(s, "Presentar el proyecto: una turbina de Arquímedes a escala, hecha con cartón, cartulina y dos motores DC de juguete, para intentar encender los LED de una maqueta.")

# 2. PROBLEMA – foto vertical a sangre + pregunta grande + objetivos numerados
s, t = nueva("viento")
foto(s, "maqueta.jpg", 0, 0.96, 4.3, 6.54, focus=(0.5, 0.45))
text(s, 4.75, 1.15, 8.2, 0.4, "EL PROBLEMA", size=15, bold=True, color=rgb(t["a1"]))
text(s, 4.75, 1.55, 8.2, 1.6, "¿Pueden dos motores DC reciclados, movidos por el viento, encender los LED de esta maqueta?", size=28, bold=True, color=rgb(t["tit"]), line=0.98)
text(s, 4.75, 3.3, 8.2, 0.7, [[("Objetivo general: ", {"bold": True, "color": rgb(t["a1"])}), "diseñar, construir y evaluar eléctricamente una turbina de Arquímedes a escala con materiales reciclados."]], size=16, color=rgb(t["txt"]))
obj = ["Construir el rotor, el soporte y el acople a dos motores DC", "Medir la tensión de los motores en serie", "Calcular la potencia del viento y lo que pide un LED", "Identificar limitaciones y proponer mejoras"]
for i, o in enumerate(obj):
    y = 4.25 + i * 0.6
    text(s, 4.75, y, 0.5, 0.5, str(i + 1), size=24, bold=True, color=rgb(t["a1"])); text(s, 5.3, y + 0.08, 7.6, 0.5, o, size=16, color=rgb(t["txt"]))
    if i < 3: hline(s, 4.75, y + 0.56, 8.1, "#C9CCC4", 1)
cita(s, t, f"{INF}, secciones 1.1 y 2. Foto: maqueta urbana que se busca alimentar (equipo, 2026).", x=4.75, y=6.75, w=8.1)
notes(s, "Los motores DC reciclados son baratos, pero dan poca tensión si giran despacio. La pregunta: ¿alcanzan dos en serie para los LED de la maqueta? Leer el objetivo general y los cuatro específicos.")

# 3. POTENCIA DEL VIENTO – fórmula grande a la izquierda + gráfico de líneas
s, t = nueva("viento")
titulo(s, t, "Si el viento duplica su velocidad, la potencia se multiplica por 8", "Marco teórico · potencia del viento", size=28)
text(s, 0.55, 2.4, 4.6, 0.9, "P = ½ · ρ · A · v³", size=36, bold=True, color=rgb(t["a1"]))
defs = [("ρ", "densidad del aire: 1,2 kg/m³"), ("A", "área de barrido: π · 0,18² = 0,1018 m²"), ("v", "velocidad del viento (m/s)"), ("Betz", "máximo aprovechable: 59,3 % (Cp = 16/27)")]
for i, (a, b) in enumerate(defs):
    y = 3.45 + i * 0.62
    text(s, 0.55, y, 0.9, 0.5, a, size=18, bold=True, color=rgb(t["tit"])); text(s, 1.45, y + 0.03, 3.8, 0.55, b, size=15, color=rgb(t["txt"]))
    hline(s, 0.55, y + 0.55, 4.6, "#C9CCC4", 1)
cd = CategoryChartData(); cd.categories = ["3 m/s", "4 m/s", "5 m/s", "6 m/s"]
cd.add_series("Potencia del viento", [1.65, 3.91, 7.63, 13.19]); cd.add_series("Máximo de Betz", [0.98, 2.32, 4.53, 7.82]); cd.add_series("Con Cp = 0,25", [0.41, 0.98, 1.91, 3.30])
ch = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(5.6), Inches(2.25), Inches(7.3), Inches(4.25), cd).chart
estilo_ejes(ch, t); D.estilo_grafico(ch, t, 13, leyenda=True)
for sr, col, dash in zip(ch.series, (t["a1"], t["a2"], "#7E9C83"), (None, 4, None)):
    sr.format.line.color.rgb = rgb(col); sr.format.line.width = Pt(3); sr.smooth = False
    sr.marker.style = XL_MARKER_STYLE.CIRCLE; sr.marker.size = 8; sr.marker.format.fill.solid(); sr.marker.format.fill.fore_color.rgb = rgb(col)
    if dash: sr.format.line.dash_style = dash
pl = ch.plots[0]; ch.series[0].data_labels.show_value = True
ch.series[0].data_labels.font.size = Pt(12); ch.series[0].data_labels.font.bold = True; ch.series[0].data_labels.number_format = '0.00" W"'; ch.series[0].data_labels.number_format_is_linked = False; ch.series[0].data_labels.position = XL_LABEL_POSITION.ABOVE
va = ch.value_axis; va.has_major_gridlines = True; va.major_gridlines.format.line.color.rgb = rgb("#DDDDD6"); va.tick_labels.number_format = '0" W"'; va.tick_labels.number_format_is_linked = False
cita(s, t, f"Manwell et al. (2009); {INF}, tabla 7. Velocidades supuestas: no se midió el viento.", y=6.62)
notes(s, "La potencia crece con el cubo de la velocidad: de 3 a 6 m/s pasa de 1,65 a 13,19 W, unas 8 veces. Ningún rotor capta más del 59,3 % (límite de Betz). Con el Cp de 0,25 que reporta la literatura para el rotor de Arquímedes quedan 1,91 W a 5 m/s. Son velocidades supuestas.")

# 4. ROTORES – tabla APA + foto vertical del rotor a sangre derecha
s, t = nueva("viento")
foto(s, "rotor_armado.jpg", 9.6, 0.96, 3.733, 6.54, focus=(0.5, 0.4))
titulo(s, t, "El rotor de Arquímedes gira en espiral", "Marco teórico · tipos de rotor", w=8.8, size=30)
text(s, 0.55, 2.4, 8.8, 0.6, [[("Tabla 1", {"bold": True})], [("Características de los principales tipos de rotor", {"italic": True})]], size=14, color=rgb(t["txt"]))
tabla(s, t, 0.55, 3.0, 8.75, [["Rotor", "Eje", "Característica"], ["Tripala", "Horizontal", "Alto rendimiento y altas RPM; necesita orientarse"],
      ["Multipala", "Horizontal", "Alto par de arranque y giro lento"], ["Savonius", "Vertical", "Arrastre: robusto y de baja eficiencia"],
      ["Darrieus", "Vertical", "Sustentación: arranca con dificultad"], ["Arquímedes", "Horizontal", "Álabes en espiral; velocidad de punta moderada"]], [1.8, 1.6, 5.35], size=15, alto=0.55)
nota(s, t, 0.55, 6.4, 8.75, "Adaptado de Manwell et al. (2009) y del informe de avance del equipo. Foto: rotor armado (equipo, 2026).", size=12)
notes(s, "Comparar los rotores: el de Arquímedes es de eje horizontal, con tres álabes en espiral; trabaja a velocidades de punta moderadas, lo que lo hace interesante para viento urbano.")

# 5. ANTECEDENTES – barras de Cp frente a Betz
s, t = nueva("viento")
titulo(s, t, "En laboratorio, estos rotores aprovechan el 24–31 % del viento", "Marco teórico · antecedentes", size=28)
cd = CategoryChartData(); cd.categories = ["Límite de Betz (teórico)", "Kamal et al. (2023) · perfil aerodinámico", "Kamal et al. (2023) · modificado", "Kim et al. (2014) · simulación", "Kamal et al. (2023) · convencional"]
cd.add_series("Cp", [0.593, 0.305, 0.286, 0.25, 0.243])
ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.45), Inches(2.3), Inches(8.3), Inches(4.2), cd).chart
estilo_ejes(ch, t, 14); ch.category_axis.reverse_order = True
pl = ch.plots[0]; pl.gap_width = 45; pl.has_data_labels = True; pl.data_labels.font.size = Pt(15); pl.data_labels.font.bold = True
pl.data_labels.number_format = '0.000'; pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
for i, pt in enumerate(pl.series[0].points):
    pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb("#B9BDB6" if i == 0 else (t["a1"] if i == 3 else "#7E9C83"))
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
text(s, 9.1, 2.4, 3.8, 3.6, [[("Kim et al. (2014): ", {"bold": True, "color": rgb(t["a1"])}), "Cp ≈ 0,25 con λ ≈ 2,5."],
                            [("Ghonim et al. (2022): ", {"bold": True, "color": rgb(t["a1"])}), "más diámetro y más longitud mejoran el Cp."],
                            [("Ojo: ", {"bold": True, "color": rgb(t["a2"])}), "son modelos con geometría controlada; no es lo que se espera de un rotor de cartulina."]], size=16, color=rgb(t["txt"]))
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(12)
cita(s, t, "Kim et al. (2014); Ghonim et al. (2022); Kamal et al. (2023); Manwell et al. (2009).", y=6.62)
notes(s, "El coeficiente de potencia (Cp) dice qué fracción del viento capta el rotor. En laboratorio, los rotores de Arquímedes llegan a 0,24–0,31; el máximo teórico es 0,593. Nuestro prototipo no se midió, así que usamos 0,25 solo como referencia.")

# 6. CONSTRUCCIÓN – flecha de 4 pasos + tira de 4 fotos
s, t = nueva("taller")
titulo(s, t, "Construimos el prototipo en cuatro pasos con material reciclado", "Construcción", size=28)
proceso(s, t, 0.55, 2.85, 12.25, [("1", "Rotor", "3 semicírculos de cartulina de 18 cm de radio, en espiral", "Cartulina"),
                                  ("2", "Eje y acople", "Brochetas delgadas fijan los álabes al eje", "Brochetas"),
                                  ("3", "Soporte", "Dos caballetes de tubos de cartón", "Cartón"),
                                  ("4", "Ensamblaje", "Eje unido a 2 motores DC de 1,5 V en serie", "Motores DC")], et_size=40, desc_size=14)
sw = (12.25 - 0.45) / 4
for i, f in enumerate(["rotor_corte.jpg", "rotor_taladro.jpg", "soporte_tubos.jpg", "eje_tubos.jpg"]):
    foto(s, f, 0.55 + i * sw + 0.08, 4.95, sw - 0.16, 1.6, focus=(0.5, 0.45))
cita(s, t, f"{INF}, sección 4. Fotos del equipo (2026).", y=6.65)
notes(s, "Paso a paso: cortamos tres semicírculos de cartulina de 18 cm de radio y los fijamos en espiral; los unimos al eje con brochetas; armamos el soporte con tubos de cartón; y acoplamos el eje a dos motores DC de 1,5 V conectados en serie.")

# 7. PROTOTIPO ARMADO – foto grande con números + leyenda
s, t = nueva("taller")
pic = foto(s, "turbina_multimetro.jpg", 0, 0.96, 8.6, 6.54, focus=(0.5, 0.5))
# posiciones aproximadas sobre la foto (908 × 617 px recortada a la caja)
for n, (fx, fy) in enumerate([(0.47, 0.25), (0.90, 0.20), (0.88, 0.62), (0.17, 0.70)], 1):
    cx, cy = fx * 8.6, 0.96 + fy * 6.54
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - 0.28), Inches(cy - 0.28), Inches(0.56), Inches(0.56))
    c.fill.solid(); c.fill.fore_color.rgb = rgb(t["a1"]); c.line.color.rgb = BLANCO; c.line.width = Pt(2.5); c.shadow.inherit = False
    tf = c.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = str(n); r.font.size = Pt(20); r.font.bold = True; r.font.color.rgb = BLANCO; r.font.name = D.FONT
titulo(s, t, "Así quedó el prototipo", "Construcción · partes", x=9.0, w=4.0, size=28)
partes = [("Rotor en espiral", "3 álabes de cartulina; R = 18 cm"), ("Motores y acople", "2 motores DC de 1,5 V en serie"), ("Soporte", "Tubos de cartón y brochetas"), ("Multímetro", "Mide la tensión total (V DC)")]
for i, (a, b) in enumerate(partes):
    y = 2.45 + i * 0.95
    text(s, 9.0, y, 0.5, 0.6, str(i + 1), size=26, bold=True, color=rgb(t["a1"]))
    text(s, 9.5, y + 0.02, 3.6, 0.85, [[(a, {"bold": True, "color": rgb(t["tit"])})], [b]], size=15, color=rgb(t["txt"]), line=1.0)
    hline(s, 9.0, y + 0.85, 4.0, "#C9CCC4", 1)
cita(s, t, "Foto del equipo (2026).", x=9.0, y=6.65, w=4.0)
notes(s, "Señalar cada número: 1 el rotor en espiral, 2 los motores en el extremo del eje, 3 el soporte de cartón, 4 el multímetro con el que medimos.")

# 8. CIRCUITO – esquema grande centrado
s, t = nueva("lab")
titulo(s, t, "Los dos motores van en serie para sumar sus tensiones", "Pruebas · circuito", size=28)
encajar(s, os.path.join(FIG, "circuito_serie.png"), 0.8, 2.2, 8.2, 4.3)
text(s, 9.4, 2.4, 3.5, 3.8, [[("Por qué en serie: ", {"bold": True, "color": rgb(t["a1"])}), "un solo motor gira despacio y da muy poca tensión."],
                            [("La trampa: ", {"bold": True, "color": rgb(t["a2"])}), "cada motor mira a un extremo del eje; si uno queda con la polaridad invertida, las tensiones se restan."]], size=16, color=rgb(t["txt"]))
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(14)
cita(s, t, f"Boylestad (2011); {INF}, figura 7. Esquema: elaboración propia.", y=6.62)
notes(s, "En serie, la tensión total es la suma de las dos. Pero como cada motor está en un extremo del eje, pueden girar en sentidos opuestos respecto de sus bornes: hay que medir cada motor por separado para confirmar que se suman.")

# 9. RESULTADO – barras horizontales anchas + frase
s, t = nueva("lab")
titulo(s, t, "La turbina dio 0,4 V: solo el 13 % de lo que pide un LED", "Pruebas · resultado", size=30)
cd = CategoryChartData(); cd.categories = ["Turbina con 2 motores en serie (medido)", "Motor solo, girado a mano (máx., avance)", "LED blanco (requerido)"]
cd.add_series("V", [0.4, 1.2, 3.0])
ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.45), Inches(2.3), Inches(8.6), Inches(3.9), cd).chart
estilo_ejes(ch, t, 15); ch.category_axis.reverse_order = True
pl = ch.plots[0]; pl.gap_width = 40; pl.has_data_labels = True; pl.data_labels.font.size = Pt(18); pl.data_labels.font.bold = True
pl.data_labels.number_format = '0.0" V"'; pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
for i, pt in enumerate(pl.series[0].points):
    pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb([t["a1"], "#9AA39D", t["a2"]][i])
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.value_axis.maximum_scale = 3.6
foto(s, "turbina_multimetro.jpg", 9.4, 2.3, 3.5, 2.4, focus=(0.12, 0.72))
text(s, 9.4, 4.85, 3.5, 1.4, [[("Faltan 2,6 V. ", {"bold": True, "color": rgb(t["a1"])}), "Habría que multiplicar la tensión por 7,5 para llegar a 3 V."]], size=16, color=rgb(t["txt"]))
nota(s, t, 0.55, 6.3, 8.6, "Una sola medición; sin corriente, viento ni RPM registrados. Las pruebas a mano y en la turbina no se hicieron en las mismas condiciones.", size=12)
cita(s, t, f"{INF}, tablas 5 y 6 y figura 8.", y=6.85)
notes(s, "Resultado: 0,4 V DC con los dos motores en serie, unos 0,2 V por motor. Un LED blanco necesita unos 3 V: estamos en el 13 %. Con la configuración actual no se encienden los LED.")

# 10. BRECHA – foto de las hélices a la izquierda, tabla de la brecha y causas
s, t = nueva("lab")
foto(s, "helices_anteriores.jpg", 0, 0.96, 4.6, 6.54, focus=(0.4, 0.5))
titulo(s, t, "A mano, cada motor daba 0,8–1,2 V; con el viento, 4 a 6 veces menos", "Pruebas · análisis de la brecha", x=5.0, w=8.0, size=26)
tabla(s, t, 5.0, 2.55, 7.9, [["Comparación", "Valor"], ["Medido con 2 motores en serie", "0,4 V"], ["Esperado con la prueba manual (2 × 0,8–1,2 V)", "1,6–2,4 V"],
      ["Relación esperado / medido", "4 a 6 veces"]], [5.6, 2.3], size=15, alto=0.52)
text(s, 5.0, 4.8, 7.9, 0.4, "Causas por verificar", size=17, bold=True, color=rgb(t["tit"]))
for i, c in enumerate(["Giro más lento que a mano", "Fricción o eje desalineado", "Acople que patina", "Polaridad opuesta entre motores"]):
    x = 5.0 + (i % 2) * 3.95; y = 5.25 + (i // 2) * 0.5
    text(s, x, y, 3.9, 0.45, "· " + c, size=15, color=rgb(t["txt"]))
cita(s, t, f"{INF}, sección 5.4. Foto: hélices ensayadas antes, que daban menos tensión (equipo, 2026).", x=5.0, y=6.55, w=7.9)
notes(s, "Antes probamos hélices convencionales (foto) y daban menos tensión que el rotor de Arquímedes. En las pruebas a mano cada motor dio 0,8 a 1,2 V: dos deberían sumar 1,6 a 2,4 V, pero medimos 0,4 V. El viento hace girar el rotor mucho más despacio que la mano. Las causas aún hay que verificarlas por separado.")

# 11. LA ENERGÍA EXISTE – escalera de potencias en escala logarítmica (figura propia) + lectura
s, t = nueva("lab")
titulo(s, t, "La energía existe; lo que falla es la conversión", "Cálculos · del viento al LED (v = 5 m/s)", size=30)
encajar(s, os.path.join(FIG, "escalera_potencias.png"), 0.45, 2.2, 8.6, 4.35, alinear="izq")
pasos = [("7,63 W", "trae el viento (teórico, 5 m/s)"), ("1,91 W", "podría captar el rotor (Cp = 0,25)"), ("≈ 4 mW", "estimado con los 0,4 V medidos"), ("60 mW", "necesita un LED")]
for i, (a, b) in enumerate(pasos):
    y = 2.35 + i * 0.95
    text(s, 9.4, y, 3.5, 0.5, a, size=24, bold=True, color=rgb(t["a1"] if i < 3 else t["a2"]))
    text(s, 9.4, y + 0.47, 3.5, 0.4, b, size=14, color=rgb(t["txt"]))
text(s, 9.4, 6.15, 3.5, 0.5, "Eficiencia ilustrativa ≈ 0,05 %", size=15, bold=True, color=rgb(t["tit"]))
cita(s, t, f"{INF}, secciones 6.2–6.5. Supuestos: v = 5 m/s, Cp = 0,25, r = 10 Ω en serie. Figura: elaboración propia.", y=6.68)
notes(s, "Con 5 m/s llegan 7,63 W; el rotor podría captar 1,91 W; pero a la salida eléctrica estimamos solo 4 mW, unas 15 veces menos de los 60 mW de un LED. Eficiencia ≈ 0,05 %. Incluso a 3 m/s el viento trae 27 veces lo que pide un LED: el problema está en el giro, el acople y los motores, no en el viento.")

# 12. CÁLCULO ELÉCTRICO – hoja de fórmulas en tres filas
s, t = nueva("lab")
titulo(s, t, "Un LED pide 60 mW y el cable casi no pierde", "Cálculos · requerimientos eléctricos", w=8.7, size=26)
filas = [("LED blanco", "P = V · I = 3,0 V × 0,020 A", "60 mW", "5 LED en paralelo: 100 mA y 0,30 W"),
         ("Resistencia limitadora", "R = (3,6 − 3,0) V / 0,020 A", "30 Ω", "Si una mejora diera 3,6 V"),
         ("Caída en 2 m de cable AWG 24", "ΔV = 0,020 A × 0,17 Ω", "0,0034 V", "Despreciable: el problema es generar")]
for i, (a, f, r_, n) in enumerate(filas):
    y = 2.4 + i * 1.35
    text(s, 0.55, y, 3.2, 0.9, [[(a, {"bold": True, "color": rgb(t["tit"])})], [(n, {"size": 13, "color": rgb(t["sec"])})]], size=16, line=1.0)
    text(s, 3.85, y + 0.1, 3.4, 0.6, f, size=17, color=rgb(t["txt"]))
    text(s, 7.2, y + 0.02, 1.7, 0.7, r_, size=24, bold=True, color=rgb(t["a1"]), align=PP_ALIGN.RIGHT)
    hline(s, 0.55, y + 1.12, 8.35, "#C9CCC4", 1)
foto(s, "maqueta.jpg", 9.3, 0.96, 4.033, 6.54, focus=(0.5, 0.75))
cita(s, t, f"Boylestad (2011); {INF}, secciones 6.4 y 6.6.", y=6.62, w=8.5)
notes(s, "Un LED blanco típico pide 3 V y 20 mA: 60 mW. Si una mejora diera 3,6 V, haría falta una resistencia de 30 Ω. La caída en el cable es de solo 0,0034 V: no es el problema; el problema es la generación.")

# 13. MEJORAS – escalera vertical de 4 etapas + protocolo
s, t = nueva("mejora")
titulo(s, t, "Plan de mejora: verificar, reducir pérdidas, subir RPM y medir", "Propuestas de mejora", size=28)
etapas = [("Verificar", "Medir cada motor por separado y revisar la polaridad"), ("Reducir pérdidas", "Alinear el eje y usar un acople firme"),
          ("Subir las RPM", "Multiplicador de poleas o engranajes de al menos 7,5:1"), ("Medir todo junto", "Viento, RPM, tensión y corriente, con repeticiones")]
for i, (a, b) in enumerate(etapas):
    x = 0.55 + i * 0.55; y = 2.3 + i * 1.02
    text(s, x, y, 0.6, 0.7, str(i + 1), size=34, bold=True, color=rgb(t["a1"]))
    text(s, x + 0.65, y + 0.02, 6.2, 0.9, [[(a, {"bold": True, "color": rgb(t["tit"])})], [b]], size=16, color=rgb(t["txt"]), line=1.0)
    if i < 3: flecha(s, x + 0.12, y + 0.7, 0.4, 0.32, t["a1"], dir="aba")
vline(s, 8.55, 2.3, 4.2, "#C9CCC4", 1.2)
text(s, 8.85, 2.3, 4.1, 0.4, "Protocolo de medición", size=18, bold=True, color=rgb(t["tit"]))
text(s, 8.85, 2.75, 4.1, 1.0, "A tres distancias del soplador: v (anemómetro), RPM, V₀ en vacío y VL con R = 10 Ω.", size=14, color=rgb(t["txt"]))
for i, f in enumerate(["r = R · (V₀ / VL − 1)", "I = VL / R", "P = VL² / R"]):
    text(s, 8.85, 3.85 + i * 0.6, 4.1, 0.5, f, size=20, bold=True, color=rgb(t["a1"]))
foto(s, "soporte_tubos.jpg", 8.85, 5.7, 4.1, 0.85, focus=(0.5, 0.5))
cita(s, t, f"{INF}, sección 8 y tabla 10. Son propuestas aún no ensayadas.", y=6.65, w=7.9)
notes(s, "Cuatro etapas, de lo más simple a lo más exigente: 1) medir cada motor y revisar polaridad; 2) alinear el eje y reforzar el acople; 3) añadir un multiplicador de al menos 7,5:1 (exige más torque); 4) medir viento, RPM, tensión y corriente a la vez. Con V₀ y VL se obtienen la resistencia interna, la corriente y la potencia reales.")

# 14. CONCLUSIONES – cuatro líneas grandes + foto de la maqueta
s, t = nueva("mejora")
foto(s, "eje_tubos.jpg", 8.9, 0.96, 4.433, 6.54, focus=(0.5, 0.4))
titulo(s, t, "Conclusiones", None, w=8.0, size=34)
con = ["Construimos una turbina de Arquímedes con material reciclado y dos motores en serie.",
       "Medimos 0,4 V DC: el 13 % de los 3 V que pide un LED blanco.",
       "Con la configuración actual no se encienden los LED de la maqueta.",
       "La mejora empieza por la polaridad, el acople y las RPM, y por medir corriente y viento."]
for i, c in enumerate(con):
    y = 2.2 + i * 1.08
    text(s, 0.55, y, 0.6, 0.8, str(i + 1), size=36, bold=True, color=rgb(t["a1"]))
    text(s, 1.25, y + 0.08, 7.3, 0.95, c, size=19, color=rgb(t["txt"]), line=1.02)
    if i < 3: hline(s, 0.55, y + 0.98, 8.0, "#C9CCC4", 1)
cita(s, t, f"{INF}, sección 9.", y=6.65, w=8.0)
notes(s, "Cerrar con las cuatro conclusiones. Mensaje final: el viento trae energía de sobra; el reto es convertirla.")

# 15. VIDEO
VIDEO = os.path.join(BASE, "entregables", "Video_Turbina_del_viento_al_LED_v1.mp4")
if os.path.exists(VIDEO):
    s, t = nueva("viento")
    titulo(s, t, "Video de repaso: del viento al LED", "30 segundos para recordar")
    s.shapes.add_movie(VIDEO, Inches(2.58), Inches(2.3), Inches(8.18), Inches(4.6), poster_frame_image=os.path.join(FOT, "video_poster.jpg"), mime_type="video/mp4")
    notes(s, "Reproducir el video (≤ 30 s, sin audio): dónde se pierde la energía entre el viento y el LED.")

# 16. REFERENCIAS
refs = ["Boylestad, R. L. (2011). Introducción al análisis de circuitos (12.ª ed.). Pearson Educación.",
        "Ghonim, T. A., Farag, M. S., Hegazy, A., & Maher, A. (2022). Experimental study on the performance of spiral wind turbine. ERJ. Engineering Research Journal, 45(3), 281–287. https://doi.org/10.21608/erjm.2022.132106.1162",
        "Kamal, A. M., Nawar, M. A. A., Attai, Y. A., & Mohamed, M. H. (2023). Archimedes spiral wind turbine performance study using different aerofoiled blade profiles: Experimental and numerical analyses. Energy, 262.",
        "Kim, K. C., Ji, H. S., Kim, Y. K., Lu, Q., Baek, J. H., & Mieremet, R. (2014). Experimental and numerical study of the aerodynamic characteristics of an Archimedes spiral wind turbine blade. Energies, 7(12), 7893–7914. https://doi.org/10.3390/en7127893",
        "Manwell, J. F., McGowan, J. G., & Rogers, A. L. (2009). Wind energy explained: Theory, design and application (2nd ed.). John Wiley & Sons.",
        "Ministerio del Ambiente del Perú. (2023). Guía de valorización de residuos sólidos y economía circular."]
s, t = nueva("viento")
titulo(s, t, "Referencias")
text(s, 0.55, 2.0, 8.6, 4.8, [[r] for r in refs], size=14, color=rgb(t["txt"]), line=1.02)
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(9)
foto(s, "rotor_corte.jpg", 9.5, 2.0, 3.4, 2.2, focus=(0.5, 0.5)); foto(s, "soporte_tubos.jpg", 9.5, 4.35, 3.4, 2.2, focus=(0.5, 0.5))
notes(s, "Referencias en APA 7, las mismas del informe. Todas las fotos son del equipo.")

prs.save(OUT); print("OK", OUT, len(prs.slides), "diapositivas")
