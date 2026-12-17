"""GeoBotaderos Ilo – deck de exposición del informe (Emprendimiento Empresarial, UNAM). Daniel, 2026-12-17.
Pedido: «diapos de mi informe; somos 4 integrantes, 4 diapos para cada uno».
Estructura: portada + 4 partes × 4 diapositivas (una por integrante) + video + balotario (2) + referencias y créditos.
Datos: SOLO del informe del grupo (material-de-apoyo/Informe_Completo_GeoBotaderos_Ilo_APA7.docx).
Uso: python3 generador_geobotaderos_v1.py <salida.pptx>
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "plantillas", "generador-pptx"))
import deck_base as D
from deck_base import text, rect, hline, vline, notes, nueva, titulo, nota, cita, tabla, foto, encajar, proceso, rgb, existe, cr
from paleta import BLANCO, FONT
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData, XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_MARKER_STYLE

BASE = os.path.join(AQUI, "..")
FOT = os.path.join(BASE, "material-de-apoyo", "fotos-deck")
MAP = os.path.join(BASE, "material-de-apoyo", "mapas")
OUT = sys.argv[1] if len(sys.argv) > 1 else "GeoBotaderos_v1.pptx"
D.iniciar(FOT, curso="Escuela Profesional de Ingeniería Ambiental · Emprendimiento Empresarial", tmp="/tmp/recortes_geobot")
prs = D.prs

# Integrantes (orden alfabético en la portada). Reparto: I Daniel, II Melida, III Celene, IV Diego.
INT = ["Chambilla Vizcarra, Melida Mirtha", "Pinto Sotomayor, Daniel Paul", "Ripas Lanza, Celene Suemy", "Zuni Tarqui, Diego Luis"]
CORTO = ["Daniel Pinto", "Melida Chambilla", "Celene Ripas", "Diego Zuni"]  # quién expone cada parte (I–IV)
FUENTE_INF = "Informe técnico y de factibilidad GeoBotaderos Ilo (2026)"


def f1(*nombres):
    """Primera imagen que exista de la lista: nombre en fotos-deck o ruta absoluta (mapas, figuras propias)."""
    return next((n for n in nombres if (os.path.isabs(n) and os.path.exists(n)) or existe(n)), None)


def foto_o(s, nombres, x, y, w, h, focus=(0.5, 0.5), velo=None):
    n = f1(*nombres)
    if n and os.path.isabs(n): foto(s, os.path.basename(n), x, y, w, h, focus, velo, ruta=n)
    elif n: foto(s, n, x, y, w, h, focus, velo)
    return n


ESQ_TOPO = os.path.join(MAP, "esquema_topografia.png")
LAM1 = os.path.join(MAP, "lamina_01_piloto_64_150dpi.png")
PTS = os.path.join(MAP, "mapa_piloto_64_150dpi.png")
INF = os.path.join(BASE, "material-de-apoyo", "figuras-informe", "informe_portada.png")


def barras(s, t, x, y, w, h, cats, vals, color=None, size=13, resalta=None, horizontal=True, fmt='0'):
    cd = CategoryChartData(); cd.categories = cats; cd.add_series("n", vals)
    tipo = XL_CHART_TYPE.BAR_CLUSTERED if horizontal else XL_CHART_TYPE.COLUMN_CLUSTERED
    ch = s.shapes.add_chart(tipo, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    D.estilo_grafico(ch, t, size)
    pl = ch.plots[0]; pl.gap_width = 55; pl.has_data_labels = True
    pl.data_labels.font.size = Pt(size); pl.data_labels.font.bold = True; pl.data_labels.number_format = fmt
    pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
    for i, pt in enumerate(pl.series[0].points):
        pt.format.fill.solid()
        pt.format.fill.fore_color.rgb = rgb(t["a1"] if (resalta is None and i == vals.index(max(vals))) or i == resalta else "#9AA39D")
    ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
    ch.category_axis.format.line.color.rgb = rgb("#B8C4BC"); ch.category_axis.tick_labels.font.size = Pt(size)
    if horizontal: ch.category_axis.reverse_order = True
    return ch


# =====================================================================================
# 1. PORTADA
s, t = nueva("inst", franja=False, motivo_pie=False)
foto_o(s, ["botadero_1.jpg", "ciudad_ilo.jpg"], 0, 0, 13.333, 7.5, velo="#151A17")
rect(s, 0.45, 0.3, 2.05, 0.95, "#FFFFFF")
s.shapes.add_picture(D.LOGO_UNAM, Inches(0.55), Inches(0.4), height=Inches(0.75))
s.shapes.add_picture(D.LOGO_SELLO, Inches(1.5), Inches(0.36), height=Inches(0.8))
text(s, 0.6, 1.55, 8, 0.4, "UNIVERSIDAD NACIONAL DE MOQUEGUA · INGENIERÍA AMBIENTAL · EMPRENDIMIENTO EMPRESARIAL", size=13, bold=True, color=rgb("#DCE6DE"))
text(s, 0.6, 2.0, 8, 1.1, "GeoBotaderos Ilo", size=54, bold=True, color=BLANCO, line=0.9)
text(s, 0.6, 3.05, 7.6, 1.0, "Mapeo SIG de botaderos informales: informe técnico y de factibilidad con el piloto de Survey123", size=22, color=rgb("#E8EEE9"), line=1.05)
text(s, 0.6, 4.55, 7.6, 1.6, [[("Integrantes", {"bold": True, "color": rgb("#C9DCCD")})]] + [[n] for n in INT], size=17, color=BLANCO, line=1.1)
text(s, 0.6, 6.75, 7, 0.35, "Ilo, Moquegua · diciembre de 2026", size=14, color=rgb("#DCE6DE"))
n_ = f1("botadero_1.jpg", "ciudad_ilo.jpg")
if n_: text(s, 8.3, 7.1, 4.8, 0.3, D.CRED.get(n_, "") + ".", size=11, color=rgb("#DCE6DE"), align=PP_ALIGN.RIGHT)
notes(s, "DECIR (Daniel): Buenos días. Somos el grupo de GeoBotaderos Ilo: un microemprendimiento de servicios SIG que inventaría y prioriza los puntos de acumulación informal de residuos en Ilo. Cada integrante presenta una parte de cuatro diapositivas.")

# =====================================================================================
# PARTE I – Integrante 1: el proyecto y el piloto (temática «ciudad»: Ilo urbano)
E = CORTO[0]
# 2. Qué es
s, t = nueva("ciudad")
foto_o(s, ["botadero_2.jpg", "botadero_1.jpg", "residuos_eriazo.jpg", "ciudad_ilo.jpg"], 0, 0.96, 5.3, 6.54, focus=(0.5, 0.5))
titulo(s, t, "GeoBotaderos Ilo vende información, no limpieza", "Parte I · Qué es el proyecto", x=5.75, w=7.2)
items = [("Inventario georreferenciado", "Cada acumulación con coordenadas, tipo de residuo, nivel y entorno."),
         ("Base SIG y mapas temáticos", "Base editable (GeoPackage) y mapas de ubicación."),
         ("Matriz de priorización e informe", "Qué atender primero, con los datos que faltan a la vista."),
         ("Exposición y actualización", "Se presenta al cliente y se vuelve a medir.")]
for i, (a, b) in enumerate(items):
    y = 2.55 + i * 0.86
    text(s, 5.75, y, 0.5, 0.6, str(i + 1), size=30, bold=True, color=rgb(t["a1"]))
    text(s, 6.3, y + 0.02, 6.6, 0.8, [[(a, {"bold": True, "color": rgb(t["tit"])})], [b]], size=17, color=rgb(t["txt"]), line=1.0)
    hline(s, 5.75, y + 0.8, 7.1, "#C9CCC4", 1)
text(s, 5.75, 6.05, 7.1, 0.6, [[("No incluye: ", {"bold": True, "color": rgb(t["a1"])}), "recoger, transportar ni disponer residuos, ni certificar estudios ambientales."]], size=16, color=rgb(t["txt"]))
n_ = f1("botadero_2.jpg", "botadero_1.jpg", "residuos_eriazo.jpg", "ciudad_ilo.jpg")
cita(s, t, f"{FUENTE_INF}, sección 1.2. Foto: {D.CRED.get(n_, '')}.", x=5.75, y=6.7, w=7.1)
notes(s, "DECIR: GeoBotaderos no limpia: convierte observaciones de campo en información geográfica verificable para que la municipalidad programe la limpieza, asigne recursos y haga seguimiento. Entregables: base de datos geográfica, mapas, fichas, matriz de priorización, informe en PDF y una sesión de presentación. La limpieza, el transporte y la disposición final son de la autoridad competente (D. Leg. 1278).")

# 3. Clientes: lámina 02
s, t = nueva("ciudad")
encajar(s, os.path.join(MAP, "lamina_02_clientes_provincia_ilo.png"), 0.2, 1.05, 8.9, 6.3, alinear="izq")
titulo(s, t, "Tres municipalidades son los primeros clientes", "Parte I · Problema y clientes", x=9.15, w=4.0, size=26)
text(s, 9.15, 2.75, 3.95, 3.6, [[("El problema: ", {"bold": True, "color": rgb(t["a1"])}), "residuos acumulados en calles, eriazos, quebradas y cerca del litoral, que vuelven después de cada limpieza."],
                               [("Clientes: ", {"bold": True, "color": rgb(t["a1"])}), "Ilo, Pacocha y El Algarrobal (gestión ambiental, limpieza pública y fiscalización)."],
                               [("También: ", {"bold": True, "color": rgb(t["a1"])}), "empresas, ONG, colegios y juntas vecinales."]], size=16, color=rgb(t["txt"]), line=1.05)
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(9)
cita(s, t, f"{FUENTE_INF}, secciones 1.3–1.5. Lámina 02: elaboración propia.", x=9.15, y=6.55, w=3.95)
notes(s, "DECIR: Señalar la lámina: la provincia de Ilo tiene tres distritos, y cada municipalidad es un cliente posible (áreas de gestión ambiental, limpieza pública, fiscalización y planificación). El punto blanco es la zona del piloto, en la ciudad de Ilo. Los beneficiarios indirectos son los vecinos y los espacios públicos; pero el mapa por sí solo no elimina residuos: depende de que la autoridad actúe.")

# 4. Piloto: lámina 01
s, t = nueva("ciudad")
encajar(s, os.path.join(MAP, "lamina_01_piloto_64.png"), 0.2, 1.05, 8.9, 6.3, alinear="izq")
titulo(s, t, "El piloto registró 64 observaciones en un día", "Parte I · Piloto con Survey123", x=9.15, w=4.0, size=26)
text(s, 9.15, 2.75, 3.95, 3.7, [[("16 de diciembre de 2026: ", {"bold": True, "color": rgb(t["a1"])}), "64 puntos con coordenadas, tipo de residuo, nivel, superficie y entorno."],
                               [("Son observaciones, no botaderos: ", {"bold": True, "color": rgb(t["a1"])}), "la ficha no tiene ID de sitio ni polígono; varios puntos pueden ser la misma acumulación."],
                               [("Faltan: ", {"bold": True, "color": rgb(t["a1"])}), "volumen, precisión GPS, distancias y fotos."]], size=16, color=rgb(t["txt"]), line=1.05)
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(9)
cita(s, t, f"{FUENTE_INF}, secciones 1.5 y 3.1.5; tablas 6 y 7. Lámina 01: elaboración propia.", x=9.15, y=6.55, w=3.95)
notes(s, "DECIR: Señalar la lámina: cada punto verde es una observación de Survey123; el rectángulo punteado mide 332,52 m por 283,15 m, pero NO es el área afectada, solo encierra los puntos. Coordenadas en WGS 84 / UTM 19S (EPSG:32719). Ojo: decimos «observaciones» y no «botaderos» porque no hay identificador de sitio. Nota técnica: las posiciones se tomaron de la Figura 6 del informe; para el mapa final hay que usar la capa original de Survey123.")

# 5. Resultados del piloto: 4 gráficos
s, t = nueva("ciudad")
titulo(s, t, "Predominan residuos mixtos en acumulaciones bajas y pequeñas", "Parte I · Resultados del piloto (N = 64)", size=28)
G = [("Tipo de residuo", ["Mixtos (plásticos, org…)", "Domiciliarios"], [49, 15]),
     ("Nivel de acumulación", ["Bajo", "Medio", "Alto", "Sin dato"], [35, 21, 7, 1]),
     ("Superficie aproximada", ["Menos de 1 m²", "Entre 3 y 5 m²"], [50, 14]),
     ("Elemento más próximo", ["Comercios / puestos", "Eriazos / vías", "Viviendas"], [38, 15, 11])]
for k, (tt, cats, vals) in enumerate(G):
    x = 0.55 + (k % 2) * 6.25; y = 2.3 + (k // 2) * 2.2
    text(s, x, y, 6.0, 0.35, tt, size=17, bold=True, color=rgb(t["tit"]))
    barras(s, t, x - 0.1, y + 0.3, 6.0, 1.8, cats, vals, size=13)
nota(s, t, 0.55, 6.72, 12.2, "Número de registros. Las etiquetas cortadas («org…») se copian tal como salen del archivo exportado. Elaboración propia con datos de Survey123 (tabla 1 del informe).", size=12)
notes(s, "DECIR: De 64 registros: 49 de residuos mixtos (76,6 %) y 15 domiciliarios; acumulación baja en 35 (54,7 %), media en 21, alta en 7 y uno sin dato; 50 de menos de 1 m² (78,1 %) y 14 de 3 a 5 m²; 38 cerca de comercios o puestos (59,4 %). Estar cerca de un comercio NO prueba que el comercio genere el residuo. En 63 registros se marcó «contaminación visual y del suelo», que es una observación, no un análisis de laboratorio.")

# =====================================================================================
# PARTE II – Integrante 2: justificación y estrategia (temática «inst»: papel)
E = CORTO[1]
# 6. Oportunidad y propuesta de valor
s, t = nueva("inst")
titulo(s, t, "Un punto medio entre mirar el botadero y hacer topografía", "Parte II · Oportunidad y propuesta de valor")
fila = [(["botadero_1.jpg", "residuos_eriazo.jpg", "ciudad_ilo.jpg"], "Inspección visual", "Aislada, sin datos comparables"),
        ([LAM1], "GeoBotaderos Ilo", "Inventario, mapas y prioridades"),
        (["estacion_total.jpg", ESQ_TOPO], "Topografía", "Linderos y curvas de nivel, más cara")]
for i, (ims, a, b) in enumerate(fila):
    x = 0.55 + i * 4.2
    foto_o(s, ims, x, 2.35, 3.75, 2.05, focus=(0.3, 0.4) if ims[0] == LAM1 else (0.5, 0.5))
    text(s, x, 4.45, 3.75, 0.4, a, size=19, bold=True, color=rgb(t["a1"] if i == 1 else t["tit"]))
    text(s, x, 4.85, 3.75, 0.4, b, size=15, color=rgb(t["sec"]))
    if i < 2: D.flecha(s, x + 3.78, 3.05, 0.38, 0.6, t["a2"])
hline(s, 0.55, 5.4, 12.2, "#C9CCC4", 1)
niv = [("Diagnóstico inicial", "Hasta 20 puntos, base y mapas: S/ 1 400"), ("Diagnóstico ampliado", "Polígonos, distancias y verificación: precio por definir"), ("Actualización", "Revisa si el punto sigue, fue atendido o volvió: S/ 350")]
for i, (a, b) in enumerate(niv):
    x = 0.55 + i * 4.2
    text(s, x, 5.5, 3.9, 0.9, [[(a, {"bold": True, "color": rgb(t["tit"])})], [b]], size=15, color=rgb(t["txt"]), line=1.0)
cita(s, t, f"{FUENTE_INF}, secciones 2.2, 2.3 y 3.1.4. Foto: {D.CRED.get('botadero_1.jpg', '')}; lámina 01 y esquema: elaboración propia.", y=6.68)
notes(s, "DECIR: La oportunidad está entre una inspección visual aislada y un levantamiento topográfico: un inventario ambiental de acumulaciones, con coordenadas, categorías, entorno, cartografía y prioridades. Propuesta de valor: «información espacial local, verificable y actualizable». Ofrecemos tres niveles. Lo que NO prometemos: eliminar botaderos ni reducir la contaminación; eso depende de quien limpia. El geoportal de la Municipalidad de Ilo sirve como capa de contexto.")

# 7. FODA
s, t = nueva("inst")
foto_o(s, ["ciudad_ilo.jpg", "mar_ilo.jpg"], 9.6, 0.96, 3.733, 6.54, focus=(0.5, 0.5))
titulo(s, t, "El piloto es la fortaleza; la demanda sin validar, la debilidad", "Parte II · Análisis FODA", w=8.8, size=28)
FODA = [("Fortalezas", ["Conocimiento de SIG y del contexto local", "64 registros de un piloto real", "QGIS y QField de acceso libre"]),
        ("Oportunidades", ["Municipios necesitan datos territoriales", "Geoportal municipal como referencia", "Alianzas con universidad, ONG y empresas"]),
        ("Debilidades", ["Demanda y precio sin validar", "Faltan volumen, precisión y polígonos", "Sin experiencia en contratación pública"]),
        ("Amenazas", ["Demoras presupuestarias públicas", "Topógrafos y fotogrametría como sustitutos", "Riesgos de seguridad en campo"])]
for k, (cab, its) in enumerate(FODA):
    x = 0.55 + (k % 2) * 4.45; y = 2.45 + (k // 2) * 2.05
    text(s, x, y, 4.2, 0.4, cab.upper(), size=16, bold=True, color=rgb(t["a1"] if k % 2 == 0 else t["a2"]))
    text(s, x, y + 0.42, 4.2, 1.5, [["· " + i_] for i_ in its], size=15, color=rgb(t["txt"]), line=1.05)
vline(s, 4.78, 2.45, 3.95, "#C9CCC4", 1); hline(s, 0.55, 4.43, 8.6, "#C9CCC4", 1)
text(s, 0.55, 6.5, 8.8, 0.5, [[("Estrategia FO: ", {"bold": True}), "usar el piloto como muestra para ofrecer un diagnóstico acotado a los municipios."]], size=14, color=rgb(t["txt"]))
cita(s, t, f"{FUENTE_INF}, tabla 2.", y=6.98, w=8.8)
notes(s, "DECIR: Fortaleza principal: ya tenemos un piloto con 64 registros. Debilidad principal: nadie nos ha dicho todavía que pagaría S/ 1 400. Estrategias: FO, usar el piloto como demostración; DO, completar la ficha (volumen, precisión, distancias) y capacitarnos en contratación pública; FA, diferenciarnos por especialización en residuos y seguimiento; DA, no prometer plazos ni precisiones que los equipos no garanticen y guardar liquidez.")

# 8. Riesgos y seguridad
s, t = nueva("inst")
foto_o(s, ["chaleco_epp.jpg", "guardaparques_sernanp.jpg"], 0, 0.96, 4.4, 6.54, focus=(0.5, 0.4))
titulo(s, t, "En campo se registra a distancia y nunca se toca el residuo", "Parte II · Riesgos y medidas", x=4.85, w=8.1, size=28)
tabla(s, t, 4.85, 2.45, 8.0, [["Riesgo", "Cómo se previene"],
      ["Accidente en campo", "Parejas, de día, IPERC/ATS y EPP; retirarse ante peligro"],
      ["Datos incompletos", "Validar campos y reverificar el 10 % en campo"],
      ["Contratos públicos lentos", "Clientes privados y ONG; piloto acotado"],
      ["Salirse del alcance legal", "Solo inventario SIG; estudios del SEIA a consultoras RNCA"]], [2.6, 5.4], size=15, alto=0.62)
text(s, 4.85, 5.75, 8.0, 0.8, [[("Ley 29783: ", {"bold": True, "color": rgb(t["a1"])}), "EPP gratuito y supervisor de SST.  ", ("Ley 29733: ", {"bold": True, "color": rgb(t["a1"])}), "sin rostros ni placas en las fotos."]], size=15, color=rgb(t["txt"]))
n_ = f1("chaleco_epp.jpg", "guardaparques_sernanp.jpg")
cita(s, t, f"{FUENTE_INF}, tabla 3 y secciones 2.6.6 y 3.2.7. Foto referencial de brigada con EPP (no es Ilo): {D.CRED.get(n_, '')}.", x=4.85, y=6.6, w=8.0)
notes(s, "DECIR: El riesgo más serio es el de campo: jeringas, químicos, humo, animales o taludes. Regla: trabajar por parejas, de día, con IPERC y ATS antes de salir, chaleco y calzado de seguridad; NO se manipulan residuos: se registran desde lejos y se avisa a la autoridad. Con menos de 20 trabajadores, la Ley 29783 pide un supervisor de seguridad. Las fotos y coordenadas pueden revelar datos personales: Ley 29733 (reglamento D. S. 016-2024-JUS).")

# 9. Formalización
s, t = nueva("inst")
titulo(s, t, "Para venderle a una municipalidad hay que formalizarse en cinco pasos", "Parte II · Formalización en el Perú", size=28)
proceso(s, t, 0.55, 3.2, 12.25, [("1", "Constituir la sociedad", "S.A.C.S. (digital, 2–20 socios) o S.A.C.; no E.I.R.L.", "SUNARP"),
                                  ("2", "Sacar el RUC", "Activo y habido, con el CIIU del servicio real", "SUNAT"),
                                  ("3", "Elegir régimen", "Régimen MYPE Tributario; el RER excluye la consultoría técnica", "SUNAT"),
                                  ("4", "Facturar", "Comprobante electrónico; IGV 18 %: S/ 1 400 + 252 = S/ 1 652", "SUNAT"),
                                  ("5", "Inscribirse en el RNP", "Proveedor de servicios (Ley 32069) para contratar con el Estado", "OECE")], et_size=40, desc_size=14)
text(s, 0.55, 5.95, 12.2, 0.5, [[("No hace falta el RNCA ", {"bold": True, "color": rgb(t["a1"])}), "mientras no se elaboren estudios del SEIA (Senace pide 6 especialistas por subsector)."]], size=16, color=rgb(t["txt"]))
cita(s, t, "SUNARP (2022, s. f.-a); SUNAT (s. f.-a, s. f.-b, s. f.-c, 2026); Ministerio de Economía y Finanzas (2025); OECE (s. f.-b); Senace (2026).", y=6.62)
notes(s, "DECIR: Uno: con cuatro socios conviene una S.A.C.S. (se constituye en línea por SID-SUNARP, sin notario, con firma digital) o una S.A.C.; la E.I.R.L. es de un solo dueño. Dos: RUC activo y habido. Tres: el RER NO sirve porque SUNAT excluye la ingeniería y la consultoría técnica; se evalúa el Régimen MYPE Tributario (pago a cuenta de 1 % si los ingresos no pasan de 300 UIT). Cuatro: factura electrónica desde la inscripción, aclarando si el precio incluye IGV. Cinco: RNP como proveedor de servicios ante el OECE para contratar con el Estado (para montos de hasta 1 UIT hay excepción).")

# =====================================================================================
# PARTE III – Integrante 3: mercado y estudio técnico (temática «sig»: curvas de nivel)
E = CORTO[2]
# 10. Mercado
s, t = nueva("sig")
titulo(s, t, "Hay clientes posibles, pero ninguno ha dicho todavía «sí compro»", "Parte III · Estudio de mercado", size=28)
seg = [(["muni_ilo.jpg"], "Municipalidades", "Ilo, Pacocha y El Algarrobal: inventario, rutas, presupuesto"),
       (["puerto_pesquero_ilo.jpg", "mar_ilo.jpg"], "Empresas", "Áreas de influencia y responsabilidad social"),
       (["malecon_ilo.jpg", "moquegua_plaza.jpg"], "ONG, colegios y vecinos", "Campañas y quejas por zonas")]
for i, (ims, a, b) in enumerate(seg):
    x = 0.55 + i * 4.15
    foto_o(s, ims, x, 2.3, 3.95, 1.75)
    text(s, x, 4.1, 3.95, 0.75, [[(a, {"bold": True, "color": rgb(t["tit"])})], [b]], size=15, color=rgb(t["txt"]), line=1.0)
proceso(s, t, 0.55, 5.55, 12.25, [("", "", "", "Entrevistar 3 municipios y 5 organizaciones"), ("", "", "", "Mostrar un prototipo"),
                                   ("", "", "", "Conseguir 3 evidencias de interés")], alto=0.62, et_size=12, desc_size=12)
text(s, 0.55, 5.05, 12.2, 0.45, "Validación pendiente", size=16, bold=True, color=rgb(t["a1"]))
cita(s, t, f"{FUENTE_INF}, sección 3.1.1. Fotos: ver créditos.", y=6.35)
notes(s, "DECIR: Segmento principal: las áreas ambientales, de limpieza pública y fiscalización de los tres municipios. Secundarios: empresas, ONG, colegios, juntas vecinales y consultoras. El piloto prueba que sabemos registrar datos, pero NO que alguien pague: faltan entrevistas. Meta: entrevistar a los 3 municipios y a 5 organizaciones, mostrarles un prototipo y obtener al menos 3 evidencias de interés (solicitud de cotización, reunión documentada o carta de intención).")

# 11. Competencia y sustitutos
s, t = nueva("sig")
titulo(s, t, "Los sustitutos hacen topografía; nosotros, diagnóstico ambiental", "Parte III · Competencia y precios de referencia", w=8.9, size=28)
tabla(s, t, 0.55, 2.45, 8.75, [["Proveedor", "Qué entrega", "Precio (S/)"],
      ["GeoBotaderos Ilo", "Inventario de residuos, base SIG, prioridades", "1 400 por zona"],
      ["Geonova Perú", "Topografía predial con GPS diferencial", "Desde 800 (urbano)"],
      ["Norte Urbano", "Topografía con dron y RTK", "2 200–3 500*"],
      ["Fotogrametría (Ilo)", "Fotogrametría y geodesia", "1 500–3 000*"],
      ["Ingenieros CSG (Ilo)", "Planos y asesoría técnica", "800–1 500*"]], [2.55, 3.85, 2.35], size=14, alto=0.55)
nota(s, t, 0.55, 5.85, 8.75, "* Estimación del equipo, sin cotización [SIN VERIFICAR]. Geonova publica precios «desde» en su web (consulta del 16/12/2026). No son servicios equivalentes: no se comparan solo por precio.", size=12)
foto_o(s, [ESQ_TOPO], 9.6, 0.96, 3.733, 3.25, focus=(0.5, 0.5))
foto_o(s, ["gps_mano_recorte.jpg", "gps_mano.jpg"], 9.6, 4.25, 3.733, 3.25, focus=(0.5, 0.5))
text(s, 9.75, 3.78, 3.4, 0.4, "Topografía: lindero y curvas", size=15, bold=True, color=rgb(t["tit"]))
text(s, 9.75, 7.0, 3.4, 0.4, "GeoBotaderos: GPS de mano", size=15, bold=True, color=BLANCO)
cita(s, t, f"{FUENTE_INF}, tabla 4; Geonova Perú (s. f.); Vásquez Castillo (2022).", y=6.6, w=8.75)
notes(s, "DECIR: Comparamos por alcance, no solo por precio. Los topógrafos definen linderos, áreas y curvas de nivel; nosotros caracterizamos acumulaciones y priorizamos. Geonova publica precios desde S/ 800 (urbano básico) hasta planes Pro desde S/ 4 000 (rústico). La tesis de la UPN estimó S/ 2 800 para 100 ha con dron, pero es un costo académico, no una tarifa. Los precios con asterisco son estimaciones del equipo sin cotización. En la Av. Pedro Huilca Tecse se vieron negocios de planos y ploteo, pero ningún proveedor especializado en botaderos (búsqueda no exhaustiva).")

# 12. El servicio en 5 etapas
s, t = nueva("sig")
titulo(s, t, "El servicio se entrega en cinco etapas, de la reunión al seguimiento", "Parte III · Estudio técnico-productivo", size=28)
proceso(s, t, 0.55, 3.1, 12.25, [("1", "Planificación", "Zona, alcance, rutas, permisos e IPERC/ATS", "Cliente + equipo"),
                                  ("2", "Campo", "Survey123 (o QField): coordenadas, atributos y fotos", "Brigada"),
                                  ("3", "Control de datos", "Depurar, revisar duplicados y pasar a UTM 19S", "Gabinete"),
                                  ("4", "Análisis SIG", "Matriz de criticidad, mapas e informe", "QGIS"),
                                  ("5", "Entrega", "PDF, GeoPackage, acta y fecha de actualización", "Equipo → cliente")], et_size=40, desc_size=14)
tira = [(["muni_ilo.jpg"], (0.5, 0.5)), (["gps_mano_recorte.jpg"], (0.5, 0.5)), ([PTS], (0.75, 0.4)), ([LAM1], (0.3, 0.4)), ([INF], (0.5, 0.15))]
seg_w = (12.25 - 0.45) / 5
for i, (ims, fc) in enumerate(tira):
    foto_o(s, ims, 0.55 + i * seg_w + 0.08, 5.25, seg_w - 0.16, 1.3, focus=fc)
cita(s, t, f"{FUENTE_INF}, tabla 9 y figura 7. Fotos: ver créditos; mapas: elaboración propia.", y=6.62)
notes(s, "DECIR: Uno, planificación con el cliente: zona, alcance, rutas, permisos y riesgos. Dos, campo: cada punto se registra en Survey123 (QField como alternativa) con coordenadas, atributos y fotos autorizadas. Tres, control: exportar, depurar, revisar vacíos y duplicados y transformar a WGS 84 / UTM 19S. Cuatro, análisis SIG en QGIS: distancias, matriz de criticidad y mapas. Cinco, entrega: PDF, GeoPackage, acta de conformidad y programación de la actualización. La validación y el respaldo van en todas las etapas.")

# 13. Matriz de criticidad y control de calidad
s, t = nueva("sig")
titulo(s, t, "Una matriz de 0 a 100 dirá qué punto atender primero", "Parte III · Priorización y control de calidad", size=28)
text(s, 0.55, 2.3, 6.4, 0.35, "Peso de cada criterio (%)", size=17, bold=True, color=rgb(t["tit"]))
barras(s, t, 0.45, 2.65, 6.5, 2.85, ["Volumen", "Cercanía a receptores", "Tipo de residuo", "Superficie afectada", "Afectación visible"], [25, 25, 20, 20, 10], size=14, resalta=-1)
ch = s.shapes[-1].chart; [setattr(pt.format.fill.fore_color, "rgb", rgb(t["a1"] if i < 2 else "#9AA39D")) for i, pt in enumerate(ch.plots[0].series[0].points)]
for i, (b, r_) in enumerate([("Alta", "70–100"), ("Media", "40–69"), ("Baja", "0–39")]):
    y = 2.35 + i * 0.72
    text(s, 7.4, y, 2.0, 0.6, b, size=24, bold=True, color=rgb(t["a1"] if i == 0 else t["tit"]))
    text(s, 9.3, y + 0.05, 3.6, 0.6, r_ + " puntos", size=20, color=rgb(t["txt"]))
    hline(s, 7.4, y + 0.66, 5.4, "#C9CCC4", 1)
text(s, 7.4, 4.65, 5.4, 1.0, [[("Control de calidad: ", {"bold": True, "color": rgb(t["a1"])}), "precisión objetivo ±5 m; se revisa el 100 % de campos críticos y se reverifica el 10 % en campo (7 de 64)."]], size=15, color=rgb(t["txt"]))
foto_o(s, ["gps_mano_recorte.jpg"], 7.4, 5.75, 5.4, 0.8, focus=(0.5, 0.45))
nota(s, t, 0.55, 5.75, 6.5, "Matriz propuesta, todavía no aplicada a los 64 registros: faltan volumen y distancias. Puntaje = Σ (puntaje del criterio / 5 × peso).", size=13)
cita(s, t, f"{FUENTE_INF}, tabla 8 y sección 3.2.6.", y=6.62)
notes(s, "DECIR: Cinco criterios con escala de 1 a 5: volumen (25 %), cercanía a receptores como viviendas, el río Osmore o el litoral (25 %), tipo de residuo (20 %), superficie (20 %) y afectación visible (10 %). El total va de 0 a 100: alta 70–100, media 40–69, baja 0–39 (umbrales provisionales). Un registro sin datos queda como «criticidad no calculable», nunca con un puntaje inventado. Control de calidad: ±5 m es un objetivo; hoy no se puede afirmar porque el Excel no trae precisión ni HDOP.")

# =====================================================================================
# PARTE IV – Integrante 4: evaluación económica y viabilidad (temática «cuentas»: cuadriculado)
E = CORTO[3]
# 14. Inversión
s, t = nueva("cuentas")
titulo(s, t, "La inversión es S/ 1 625 y la cubren los cuatro socios", "Parte IV · Inversión inicial", size=30)
cd = CategoryChartData(); cd.categories = ["Capital de trabajo", "Otros (formalización, brochure)", "Disco duro 1 TB"]; cd.add_series("S/", [1075, 350, 200])
ch = s.shapes.add_chart(XL_CHART_TYPE.DOUGHNUT, Inches(0.4), Inches(2.25), Inches(5.6), Inches(4.3), cd).chart
D.estilo_grafico(ch, t, 14, leyenda=True); ch.legend.position = XL_LEGEND_POSITION.BOTTOM
pl = ch.plots[0]; pl.has_data_labels = True; pl.data_labels.number_format = '"S/ "#,##0'; pl.data_labels.number_format_is_linked = False
pl.data_labels.font.size = Pt(15); pl.data_labels.font.bold = True; pl.data_labels.font.color.rgb = BLANCO
for i, pt in enumerate(pl.series[0].points):
    pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb([t["a1"], t["a2"], "#7E9C83"][i])
text(s, 2.0, 3.95, 2.4, 0.6, "S/ 1 625", size=26, bold=True, color=rgb(t["tit"]), align=PP_ALIGN.CENTER)
tabla(s, t, 6.5, 2.4, 6.3, [["Aporte", "Cálculo", "S/"], ["Cuatro socios", "4 × S/ 410", "1 640"], ["Inversión", "200 + 1 075 + 350", "1 625"], ["Reserva", "1 640 − 1 625", "15"]], [2.2, 2.7, 1.4], size=16, alto=0.55)
text(s, 6.5, 4.85, 6.3, 1.3, [[("Capital de trabajo: ", {"bold": True, "color": rgb(t["a1"])}), "4 kits de EPP (320), costos del piloto (280) y el primer mes de gastos fijos (475)."],
                              [("Sin crédito bancario. ", {"bold": True, "color": rgb(t["a1"])}), "Laptops y GPS se alquilan; los celulares son propios."]], size=15, color=rgb(t["txt"]))
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(6)
cita(s, t, f"{FUENTE_INF}, tabla 11 y sección 3.3.2.", y=6.62)
notes(s, "DECIR: La inversión inicial es S/ 1 625: capital de trabajo S/ 1 075 (EPP 320, costos del piloto 280 y el primer mes de fijos en efectivo 475), otros S/ 350 (formalización, registros, brochure e imprevistos) y un disco duro de S/ 200. Cada uno de los cuatro aporta S/ 410: S/ 1 640, y quedan S/ 15 de reserva. El aporte no es lo mismo que el porcentaje de acciones: eso se define en el estatuto.")

# 15. Precio, costos y punto de equilibrio
s, t = nueva("cuentas")
titulo(s, t, "Con un servicio al mes ya se cubren los costos", "Parte IV · Precio, margen y punto de equilibrio", size=30)
cd = XyChartData()
s1 = cd.add_series("Ingresos"); s2 = cd.add_series("Costo total")
for q in (0, 0.5, 0.925, 1, 1.5, 2, 2.5, 3):
    s1.add_data_point(q, 1400 * q); s2.add_data_point(q, 481 + 880 * q)
ch = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS, Inches(0.45), Inches(2.25), Inches(7.2), Inches(4.3), cd).chart
D.estilo_grafico(ch, t, 13, leyenda=True)
for sr, col, w in ((ch.series[0], t["a1"], 3.5), (ch.series[1], t["a2"], 2.5)):
    sr.format.line.color.rgb = rgb(col); sr.format.line.width = Pt(w); sr.smooth = False
ch.series[1].format.line.dash_style = 4
va = ch.value_axis; va.has_major_gridlines = True; va.major_gridlines.format.line.color.rgb = rgb("#DDDDD6"); va.maximum_scale = 4500
va.tick_labels.number_format = '"S/ "#,##0'; va.tick_labels.number_format_is_linked = False
ca = ch.category_axis; ca.minimum_scale = 0; ca.maximum_scale = 3; ca.major_unit = 1
ca.has_title = True; ca.axis_title.text_frame.text = "Servicios por mes"; ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(13)
text(s, 2.55, 3.55, 2.6, 0.6, "Equilibrio: 0,925 servicios", size=14, bold=True, color=rgb(t["a1"]))
filas = [("Precio por mapeo", "S/ 1 400"), ("Costo variable", "S/ 880"), ("Margen de contribución", "S/ 520 (37,1 %)"), ("Costos fijos al mes", "S/ 481"), ("Punto de equilibrio", "481 ÷ 520 = 0,925")]
for i, (a, b) in enumerate(filas):
    y = 2.35 + i * 0.68
    text(s, 8.0, y, 2.9, 0.5, a, size=16, color=rgb(t["txt"]))
    text(s, 10.6, y, 2.3, 0.5, b, size=17, bold=True, color=rgb(t["a1"] if i in (2, 4) else t["tit"]), align=PP_ALIGN.RIGHT)
    hline(s, 8.0, y + 0.55, 4.9, "#C9CCC4", 1)
text(s, 8.0, 5.85, 4.9, 0.7, "Costo variable = 12 jornadas × S/ 50 + transporte 120 + impresión 100 + útiles y EPP 60.", size=13, color=rgb(t["sec"]))
cita(s, t, f"Elaboración propia con datos del {FUENTE_INF}, tablas 12–14 y sección 3.3.5.", y=6.62)
notes(s, "DECIR: Precio S/ 1 400 (antes de IGV) por zona de hasta 20 observaciones; costo variable S/ 880 (incluye 12 jornadas del equipo a S/ 50, para no presentar nuestro trabajo como gratis). Margen: S/ 520 por servicio, 37,1 %. Fijos: S/ 481 al mes (laptops 240, GPS 100, internet 50, publicidad 50, mantenimiento 20, útiles 15 y depreciación 6). Punto de equilibrio: 481 ÷ 520 = 0,925 servicios, unos S/ 1 295 de ventas; como no se vende medio servicio, el mínimo es uno al mes. En el gráfico, donde la línea verde cruza la gris empieza la ganancia.")

# 16. Sensibilidad y proyección
s, t = nueva("cuentas")
titulo(s, t, "Dos servicios al mes dejan S/ 559; el IGV puede borrar la ganancia", "Parte IV · Sensibilidad y proyección", size=28)
cd = CategoryChartData(); cd.categories = ["1 servicio", "2 servicios", "3 servicios"]
cd.add_series("Con laptops alquiladas", [39, 559, 1079]); cd.add_series("Con laptops propias*", [279, 799, 1319])
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.45), Inches(2.25), Inches(6.6), Inches(3.75), cd).chart
D.estilo_grafico(ch, t, 13, leyenda=True)
pl = ch.plots[0]; pl.gap_width = 70; pl.overlap = -10; pl.has_data_labels = True; pl.data_labels.font.size = Pt(13); pl.data_labels.font.bold = True
pl.data_labels.number_format = '"S/ "#,##0'; pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
for sr, col in zip(pl.series, (t["a1"], "#9AA39D")):
    sr.format.fill.solid(); sr.format.fill.fore_color.rgb = rgb(col)
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
text(s, 7.5, 2.3, 5.3, 0.4, "Proyección del flujo operativo", size=17, bold=True, color=rgb(t["tit"]))
tabla(s, t, 7.5, 2.75, 5.3, [["Año", "Mapeos + actualiz.", "Saldo (S/)"], ["1", "12 + 4", "620"], ["2", "18 + 8", "4 380"], ["3", "24 + 12", "7 860"]], [0.9, 2.6, 1.8], size=15, alto=0.5)
text(s, 7.5, 4.9, 5.3, 1.2, [[("Cuidado con el IGV: ", {"bold": True, "color": rgb(t["a2"])}), "si los S/ 1 400 ya incluyeran IGV, el ingreso neto bajaría a S/ 1 186,44 y el mes con un servicio daría −S/ 174,56."]], size=15, color=rgb(t["txt"]))
nota(s, t, 0.55, 6.05, 6.6, "* Sin contar la compra de las laptops. Resultados mensuales antes de impuestos. La proyección no incluye la inversión inicial ni el IGV.", size=12)
cita(s, t, f"{FUENTE_INF}, tablas 15 y 17 y sección 3.3.6.", y=6.62)
notes(s, "DECIR: Con un servicio al mes solo quedan S/ 39; con dos, S/ 559; con tres, S/ 1 079. Con laptops propias el resultado sube S/ 240, pero falta pagar su compra. La proyección anual da S/ 620 el año 1 (12 mapeos, 4 actualizaciones y un piloto gratis), S/ 4 380 el año 2 y S/ 7 860 el año 3: son escenarios, no ventas aseguradas. Lo más delicado es el IGV: hay que cotizar siempre «S/ 1 400 + IGV» (total S/ 1 652). Ojo: en el trimestre inicial el saldo acumulado es −S/ 145 (−755 + 45 + 565).")

# 17. Viabilidad y conclusiones
s, t = nueva("cuentas")
foto_o(s, ["ciudad_ilo.jpg", "botadero_1.jpg"], 9.3, 0.96, 4.033, 6.54, focus=(0.5, 0.5))
titulo(s, t, "Viable con condiciones", "Parte IV · Juicio final y conclusiones", w=8.5, size=32)
ver = [("Técnica", "Favorable en fase piloto: flujo reproducible con Survey123 y QGIS."),
       ("Comercial", "Condicionada: la demanda y el precio no están validados."),
       ("Económica", "Condicionada: margen de S/ 520, pero un solo servicio deja S/ 39.")]
for i, (a, b) in enumerate(ver):
    y = 2.3 + i * 0.72
    text(s, 0.55, y, 2.2, 0.6, a, size=21, bold=True, color=rgb(t["a1"] if i == 0 else t["tit"]))
    text(s, 2.65, y + 0.05, 6.4, 0.65, b, size=16, color=rgb(t["txt"]))
    hline(s, 0.55, y + 0.66, 8.5, "#C9CCC4", 1)
text(s, 0.55, 4.6, 8.5, 0.4, "Antes de operar, cuatro condiciones:", size=17, bold=True, color=rgb(t["tit"]))
cond = ["Corregir la ficha: ID de sitio, volumen, precisión y polígonos", "Validar demanda y precio con clientes reales", "Formalizarse: régimen MYPE, facturación y RNP", "Cotizar equipos, licencias, seguridad y transporte"]
for i, c in enumerate(cond):
    x = 0.55 + (i % 2) * 4.3; y = 5.05 + (i // 2) * 0.72
    text(s, x, y, 0.45, 0.6, "abcd"[i], size=22, bold=True, color=rgb(t["a1"]))
    text(s, x + 0.42, y + 0.04, 3.8, 0.7, c, size=14, color=rgb(t["txt"]), line=1.0)
cita(s, t, f"{FUENTE_INF}, secciones 4.1–4.7 y 5.1.", y=6.62, w=8.5)
notes(s, "DECIR: Juicio final: viabilidad condicionada. Técnicamente funciona en piloto. Comercial y económicamente depende de cuatro condiciones: (a) corregir y validar la ficha y la calidad espacial; (b) confirmar demanda, precio y frecuencia con clientes reales; (c) formalizarse, elegir el régimen MYPE y habilitar facturación y RNP; (d) verificar costos de equipos, licencias, seguridad y transporte. El piloto de 64 registros es un avance, no reemplaza estas condiciones.")

# =====================================================================================
# CIERRE: video, balotario, referencias
VIDEO = os.path.join(BASE, "entregables", "Video_GeoBotaderos_como_trabaja_v1.mp4")
if os.path.exists(VIDEO):
    s, t = nueva("inst")
    titulo(s, t, "Video de repaso: ¿cómo trabaja GeoBotaderos Ilo?", "30 segundos para recordar")
    s.shapes.add_movie(VIDEO, Inches(2.58), Inches(2.3), Inches(8.18), Inches(4.6), poster_frame_image=os.path.join(FOT, "video_poster.jpg"), mime_type="video/mp4")
    notes(s, "Reproducir el video (29,5 s, sin audio). Las cinco etapas: planificar, registrar, depurar, analizar con la matriz de criticidad y entregar. Idea final: la empresa entrega información; la limpieza la hace la autoridad.")

BAL = [("¿Qué vende GeoBotaderos Ilo y qué NO incluye su servicio?",
        "Vende información: inventario georreferenciado y diagnóstico SIG (base, mapas, matriz de priorización, informe). No recoge, transporta ni dispone residuos, ni certifica instrumentos ambientales."),
       ("¿Por qué el informe habla de «64 observaciones» y no de «64 botaderos»?",
        "Porque la ficha no tiene ID de sitio ni polígonos: varias coordenadas pueden ser la misma acumulación. El rectángulo de 332,52 × 283,15 m solo encierra los puntos."),
       ("Calcule el margen de contribución y el punto de equilibrio mensual del servicio.",
        "Margen = 1 400 − 880 = S/ 520 (37,1 %). Punto de equilibrio = 481 ÷ 520 = 0,925 servicios ≈ S/ 1 295: en la práctica, 1 servicio al mes."),
       ("¿Puede GeoBotaderos Ilo acogerse al RER? ¿Qué régimen y registros necesita para venderle a una municipalidad?",
        "No: el RER excluye la consultoría técnica. Se evalúa el Régimen MYPE Tributario; además, sociedad en SUNARP, RUC, factura electrónica y RNP como proveedor de servicios (OECE)."),
       ("¿Es viable GeoBotaderos Ilo? Dé el juicio final y sus condiciones.",
        "Viabilidad condicionada: técnica favorable en piloto; comercial y económica sujetas a (a) corregir la ficha, (b) validar demanda y precio, (c) formalizarse y (d) verificar costos.")]
s, t = nueva("inst")
foto_o(s, ["botadero_1.jpg", "ciudad_ilo.jpg"], 10.1, 0.96, 3.233, 2.15, focus=(0.5, 0.5))
foto(s, "mapa", 10.1, 3.16, 3.233, 2.15, ruta=os.path.join(MAP, "lamina_01_piloto_64_150dpi.png"), focus=(0.3, 0.35))
foto_o(s, ["soles_peruanos.jpg", "muni_ilo.jpg"], 10.1, 5.36, 3.233, 2.14)
titulo(s, t, "Balotario: 5 preguntas para el examen", "Para estudiar", w=9.3)
for i, (q, _) in enumerate(BAL):
    y = 2.35 + i * 0.93
    text(s, 0.55, y - 0.08, 0.9, 0.9, str(i + 1), size=44, bold=True, color=rgb(t["a1"]))
    text(s, 1.45, y + 0.04, 8.35, 0.8, q, size=19, bold=True, color=rgb(t["tit"]), line=0.95)
    if i < 4: hline(s, 0.55, y + 0.88, 9.25, "#C9CCC4", 1)
notes(s, "DECIR: Dejamos cinco preguntas tipo examen; intenten responderlas antes de la siguiente diapositiva.")
s, t = nueva("inst")
titulo(s, t, "Balotario: respuestas modelo", "Para estudiar")
for i, (q, r) in enumerate(BAL):
    col, fila = i % 2, i // 2
    x = 0.55 + col * 6.25 if i < 4 else 0.55; w = 5.95 if i < 4 else 12.2
    y = 2.2 + fila * 1.75
    text(s, x, y - 0.05, 0.6, 0.7, str(i + 1), size=34, bold=True, color=rgb(t["a1"]))
    text(s, x + 0.6, y, w - 0.6, 1.5, [[(q, {"bold": True, "color": rgb(t["tit"])})], [r]], size=14 if i < 4 else 15, color=rgb(t["txt"]), line=0.98)
    if i < 4 and col == 0: hline(s, 0.55, y + 1.66, 12.2, "#C9CCC4", 1)
hline(s, 0.55, 6.68, 12.2, t["a1"], 1.5)
text(s, 0.55, 6.74, 12.2, 0.45, "Respuestas ampliadas: guía de exposición y formulario «Diapositivas» → Estudiar el tema", size=14, italic=True, color=rgb(t["sec"]))
notes(s, "Respuestas modelo del balotario. Ampliación en la guía de exposición (sección Balotario).")

refs = [
 "Congreso de la República. (2011). Ley N.º 29783, Ley de Seguridad y Salud en el Trabajo.",
 "Geonova Perú. (s. f.). ¿Cuánto cuesta un levantamiento topográfico en Perú? https://geonovaperu.com/precio-de-levantamiento-topografico/",
 "Ministerio de Economía y Finanzas. (2025, 22 de enero). Decreto Supremo N.º 009-2025-EF, Reglamento de la Ley N.º 32069, Ley General de Contrataciones Públicas.",
 "Ministerio de Justicia y Derechos Humanos. (2024). Decreto Supremo N.º 016-2024-JUS, Reglamento de la Ley N.º 29733, Ley de Protección de Datos Personales.",
 "Ministerio del Ambiente. (2017a). Decreto Legislativo N.º 1278, Ley de Gestión Integral de Residuos Sólidos.",
 "Ministerio del Ambiente. (2017b). Decreto Supremo N.º 014-2017-MINAM, Reglamento del Decreto Legislativo N.º 1278.",
 "Municipalidad Provincial de Ilo. (s. f.). Geoportal Ilo. https://www.gob.pe/23300-consultar-informacion-geografica-de-la-provincia-de-ilo-geoportal-ilo",
 "Organismo Especializado para las Contrataciones Públicas Eficientes. (s. f.-a). Gestionar contratos menores o iguales a 8 UIT. Plataforma gob.pe.",
 "Organismo Especializado para las Contrataciones Públicas Eficientes. (s. f.-b). Inscribirme en el RNP como proveedor de servicios. Plataforma gob.pe.",
 "Presidencia del Consejo de Ministros. (s. f.). Obtener licencia de funcionamiento para negocios de riesgo bajo o medio. Plataforma gob.pe.",
 "Servicio Nacional de Certificación Ambiental para las Inversiones Sostenibles. (2026, 10 de agosto). Inscribirte en el Registro Nacional de Consultoras Ambientales (RNCA).",
 "Superintendencia Nacional de Aduanas y de Administración Tributaria. (s. f.-a). Inscríbete en el RUC.",
 "Superintendencia Nacional de Aduanas y de Administración Tributaria. (s. f.-b). Régimen Especial de Renta (RER).",
 "Superintendencia Nacional de Aduanas y de Administración Tributaria. (s. f.-c). Régimen MYPE Tributario.",
 "Superintendencia Nacional de Aduanas y de Administración Tributaria. (2026, 1 de junio). ¿Quiénes están obligados a emitir comprobantes de pago electrónicos?",
 "Superintendencia Nacional de los Registros Públicos. (s. f.-a). Constituir tu empresa a través de SID-SUNARP. Plataforma gob.pe.",
 "Superintendencia Nacional de los Registros Públicos. (2022, 16 de septiembre). Constituir tu empresa como Sociedad por Acciones Cerradas Simplificadas (SACS).",
 "Vásquez Castillo, L. M. (2022). Implementación de drones para la automatización de los recursos topográficos en la planificación de minado en Mina Justa, 2020 [Tesis de licenciatura, Universidad Privada del Norte].",
]
datos = ["Datos de los mapas (elaboración propia):",
         "European Space Agency. (2026). Copernicus Sentinel-2 L2A, mosaico 19KBA, enero–abril de 2026 [Imágenes satelitales]. Registro abierto en AWS.",
         "Overture Maps Foundation. (2026). Overture Maps, versión 2026-11-18.0: vías y edificaciones [Datos geográficos]. © colaboradores de OpenStreetMap, ODbL.",
         "Santos, P. E. (2024). perugeopkg: límites distritales del INEI [Datos geográficos]. GitHub. CC BY-SA 4.0."]
for k, bl in enumerate([refs[:9], refs[9:]]):
    s, t = nueva("inst")
    titulo(s, t, "Referencias" + ("" if k == 0 else " (cont.)"))
    text(s, 0.55, 1.95, 12.2, 5.0, [[r] for r in bl], size=13.5, color=rgb(t["txt"]), line=1.0)
    for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(5)
    notes(s, "Referencias en APA 7, tomadas del informe del grupo.")
s, t = nueva("inst")
titulo(s, t, "Créditos de mapas y fotografías")
text(s, 0.55, 1.9, 12.2, 1.6, [[(datos[0], {"bold": True})]] + [[d] for d in datos[1:]], size=13, color=rgb(t["txt"]), line=1.0)
fotos_refs = sorted(set(v for k, v in D.CRED.items() if "propia" not in v))
tercio = (len(fotos_refs) + 2) // 3
for c_, grupo in enumerate([fotos_refs[:tercio], fotos_refs[tercio:2 * tercio], fotos_refs[2 * tercio:]]):
    text(s, 0.55 + c_ * 4.1, 3.55, 4.0, 2.3, [[r] for r in grupo], size=12, color=rgb(t["txt"]), line=1.0)
tira = [k for k in D.CRED if k.endswith(".jpg") and k not in ("video_poster.jpg", "gps_mano.jpg") and existe(k)][:8]
for k_, im_ in enumerate(tira):
    foto(s, im_, 0.55 + k_ * 1.54, 5.75, 1.46, 0.95)
cita(s, t, "Fotos: Wikimedia Commons, con la licencia indicada.", y=6.85)
notes(s, "Créditos (archivo CREDITOS.json en material-de-apoyo/fotos-deck).")

prs.save(OUT); print("OK", OUT, len(prs.slides), "diapositivas")
