"""Distribuciones variadas para los 21 diseños temáticos (2026-12-12, pedido de sbx: «muy sosos, todos foto derecha y letra izquierda»).
8 distribuciones: foto_completa, arbol, mosaico, foto_arriba, mapa_puntos, secuencia, comparacion, grafico, tabla, acercamiento.
Se importa desde generar_estilos.py: reemplaza las funciones de los temáticos manteniendo su paleta y fuentes.
"""
from PIL import Image, ImageDraw


def instalar(g):
    base, foto, font, logos, texto, nota = g["base"], g["foto"], g["font"], g["logos"], g["texto"], g["nota"]
    W, H, UNI, CRED = g["W"], g["H"], g["UNI"], g["CRED"]
    CRED.update({"temp_crop.jpg": "W.carter (2021), CC BY-SA 4.0", "ph.jpg": "AgrisR (2016), CC BY-SA 4.0",
                 "od.jpg": "Nogueira (2007), CC BY-SA 2.5", "cond.jpg": "Nogueira (2007), CC BY-SA 2.5",
                 "coli.jpg": "Chaurasiya (2014), CC BY-SA 4.0", "analisis.jpg": "NIOSH (2003), dominio público",
                 "comparacion.jpg": "Sagdejev (2009), CC BY-SA 3.0", "accion.jpg": "PortlandAppraisalBlog (2025), CC BY-SA 4.0"})
    MED = UNI == "ucsg"
    # contenido de ejemplo por distribución (agua para la UNAM, medicina para la UCSG)
    C = {
        "foto_completa": dict(t="La hidrocefalia se confirma con imágenes" if MED else "El río se monitorea en tres puntos",
                              f="portada.jpg" if MED else "sucia.jpg"),
        "arbol": dict(t="Tres estudios confirman el diagnóstico" if MED else "Se miden tres grupos de parámetros",
                      raiz="Diagnóstico de hidrocefalia" if MED else "Calidad del agua",
                      ramas=[("Resonancia", "sucia.jpg", "Causa de la obstrucción"), ("Tomografía", "portada.jpg", "Tamaño de los ventrículos"),
                             ("Laboratorio", "muestreo.jpg", "Estudios complementarios")] if MED else
                            [("Físicos", "temp_crop.jpg", "Temperatura, conductividad"), ("Químicos", "ph.jpg", "pH, oxígeno disuelto"),
                             ("Biológicos", "coli.jpg", "Coliformes termotolerantes")]),
        "mosaico": dict(t="Cada estudio aporta algo distinto" if MED else "Cada parámetro tiene su equipo",
                        fotos=[("sucia.jpg", "Resonancia"), ("portada.jpg", "Tomografía"), ("muestreo.jpg", "Laboratorio")] if MED else
                              [("ph.jpg", "pH"), ("od.jpg", "Oxígeno disuelto"), ("cond.jpg", "Conductividad"), ("coli.jpg", "Coliformes")],
                        lineas=["Se combinan según la clínica", "Se informan con su hallazgo"] if MED else ["Medición in situ y en laboratorio", "Método: R. J. 010-2016-ANA"]),
        "foto_arriba": dict(t="Ruta de los estudios por imagen" if MED else "Tres puntos de muestreo a lo largo del río",
                            f="portada.jpg"),
        "mapa_puntos": dict(t="Hallazgos marcados en la imagen" if MED else "Puntos de muestreo en el río",
                            f="sucia.jpg" if MED else "portada.jpg",
                            puntos=[(0.568, 0.41), (0.72, 0.50), (0.56, 0.60)] if MED else [(0.18, 0.62), (0.5, 0.66), (0.82, 0.58)],
                            leyenda=["Masa en la placa tectal", "Cerebelo", "Tronco encefálico"] if MED else
                                    ["Puente: 20 NMP/100 mL", "Desembocadura: 3 500", "Playa: 2 400"]),
        "secuencia": dict(t="Ruta diagnóstica" if MED else "Así trabaja un monitoreo",
                          pasos=[("portada.jpg", "TC"), ("sucia.jpg", "RM"), ("muestreo.jpg", "Laboratorio")] if MED else
                                [("muestreo.jpg", "Muestreo"), ("analisis.jpg", "Análisis"), ("comparacion.jpg", "Comparación"), ("accion.jpg", "Acción")]),
        "comparacion": dict(t="Dos estudios, dos aportes" if MED else "Un mismo río, dos realidades",
                            lados=[("portada.jpg", "Tomografía", "Rápida y disponible en urgencias"), ("sucia.jpg", "Resonancia", "Más detalle de la causa")] if MED else
                                  [("portada.jpg", "Cumple el ECA", "Aguas arriba: 20 NMP/100 mL"), ("sucia.jpg", "No cumple", "Desembocadura: 3 500 NMP/100 mL")]),
        # 2026-12-22: «dato_grande» eliminado (sbx: los números gigantes se ven hechos con IA) → gráfico, tabla y acercamiento
        "grafico": dict(t="Solo el puente queda bajo el límite", f="sucia.jpg"),
        "tabla": dict(t="Qué aporta cada estudio" if MED else "Dos de tres puntos no cumplen", f="portada.jpg",
                      cab=["Estudio", "Hallazgo"] if MED else ["Punto", "NMP/100 mL", "ECA riego"],
                      filas=[["Resonancia", "Masa en la placa tectal"], ["Tomografía", "Ventrículos dilatados"], ["Laboratorio", "Complementario"]] if MED else
                            [["Puente", "20", "Cumple"], ["Desembocadura", "3 500", "No cumple"], ["Playa", "2 400", "No cumple"]]),
        "acercamiento": dict(t="La causa está en la placa tectal" if MED else "La basura llega hasta el agua de la desembocadura", f="sucia.jpg",
                             z=(0.44, 0.32, 0.72, 0.53) if MED else (0.42, 0.66, 0.86, 0.98),
                             sub="Resonancia sagital T1" if MED else "En ese punto hay 3 500 NMP/100 mL; el límite para riego es 1 000"),
    }

    def pie(d, s, col):
        f = font("source-sans-3", 400, 12)
        if d.textlength(s, font=f) <= 880: d.text((40, H - 26), s, font=f, fill=col)
        else: texto(d, (40, H - 40), s, f, col, 880, 1.2)

    def cab(img, linea="#c8d3dc"):
        d = ImageDraw.Draw(img); d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img); d.line([0, 76, W, 76], fill=linea, width=2)
        return d

    def flecha(d, x1, y, x2, col, w=4):
        d.line([x1, y, x2 - 10, y], fill=col, width=w); d.polygon([(x2, y), (x2 - 14, y - 8), (x2 - 14, y + 8)], fill=col)

    def rgba(hexc, a):
        hexc = hexc.lstrip("#"); return tuple(int(hexc[i:i + 2], 16) for i in (0, 2, 4)) + (a,)

    def diseno(sp):
        lay = sp["layout"]; c = C[lay]
        img, d = base(sp["fondo"])
        for m in sp.get("fondo_m", []): m(img)
        tf, xf = sp["ft"], sp["fx"]; tit, txt, acc = sp["tit"], sp["txt"], sp["acc"]
        fn12 = font(xf, 400, 12)
        if lay == "foto_completa":
            img.paste(foto(c["f"], W, H - 76), (0, 76))
            ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
            od.rectangle([0, 330, W, H], fill=rgba(sp.get("banda", "#0b2236"), 215))
            img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")); d = cab(img)
            texto(d, (40, 348), c["t"], font(tf, 700, 36), "#ffffff", 880)
            for i, ln in enumerate(g["LINEAS"]):
                k, v = ln.split("  ", 1); x = 40 + i * 300
                d.text((x, 410), k, font=font(xf, 700, 22), fill=sp.get("acc_claro", "#ffd166")); texto(d, (x, 440), v, font(xf, 400, 19), "#ffffff", 270)
            pie(d, nota(c["f"]), "#e0e0e0")
        elif lay == "arbol":
            d = cab(img); texto(d, (40, 90), c["t"], font(tf, 700, 32), tit, 880)
            rw = 360; rx = (W - rw) // 2
            d.rectangle([rx, 140, rx + rw, 184], fill=acc); fr = font(xf, 700, 21)
            d.text((W / 2 - d.textlength(c["raiz"], font=fr) / 2, 150), c["raiz"], font=fr, fill="#ffffff")
            cx = [45 + 135, 345 + 135, 645 + 135]
            d.line([W / 2, 184, W / 2, 205], fill=acc, width=3); d.line([cx[0], 205, cx[2], 205], fill=acc, width=3)
            for i, (nom, f, sub) in enumerate(c["ramas"]):
                x = 45 + i * 300; d.line([cx[i], 205, cx[i], 225], fill=acc, width=3)
                img.paste(foto(f, 270, 190), (x, 225))
                d.text((x, 424), nom, font=font(tf, 700, 22), fill=tit); texto(d, (x, 454), sub, font(xf, 400, 18), txt, 270)
            pie(d, nota(*[r[1] for r in c["ramas"]]), txt)
        elif lay == "mosaico":
            d = cab(img); fts = c["fotos"]
            y = texto(d, (40, 100), c["t"], font(tf, 700, 32), tit, 300) + 24
            for ln in c["lineas"]:
                y = texto(d, (40, y), ln, font(xf, 400, 20), txt, 300) + 14
            def celda(f, lab, x, y0, w, h):
                img.paste(foto(f, w, h), (x, y0))
                ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
                od.rectangle([x, y0 + h - 36, x + w, y0 + h], fill=rgba(acc, 225))
                img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB"))
                ImageDraw.Draw(img).text((x + 10, y0 + h - 31), lab, font=font(xf, 700, 19), fill="#ffffff")
            if len(fts) == 4:
                for i, (f, lab) in enumerate(fts): celda(f, lab, 370 + (i % 2) * 282, 96 + (i // 2) * 212, 272, 202)
            else:
                celda(fts[0][0], fts[0][1], 370, 96, 300, 414)
                celda(fts[1][0], fts[1][1], 680, 96, 244, 202); celda(fts[2][0], fts[2][1], 680, 308, 244, 202)
            d = ImageDraw.Draw(img); pie(d, nota(*[f for f, _ in fts]), txt)
        elif lay == "foto_arriba":
            d = cab(img); img.paste(foto(c["f"], W, 230, focus=(0.5, 0.55)), (0, 77)); d = ImageDraw.Draw(img)
            texto(d, (40, 322), c["t"], font(tf, 700, 32), tit, 880)
            for i, ln in enumerate(g["LINEAS"]):
                k, v = ln.split("  ", 1); x = 40 + i * 300
                d.line([x, 380, x + 260, 380], fill=acc, width=3)
                d.text((x, 392), k, font=font(xf, 700, 24), fill=acc); texto(d, (x, 428), v, font(xf, 400, 19), txt, 260)
            pie(d, nota(c["f"]), txt)
        elif lay == "mapa_puntos":
            d = cab(img); px, py, pw, ph = 40, 96, 520, 410
            img.paste(foto(c["f"], pw, ph), (px, py)); d = ImageDraw.Draw(img)
            for i, (rx, ry) in enumerate(c["puntos"]):
                x, y = px + rx * pw, py + ry * ph
                d.rectangle([x - 17, y - 17, x + 17, y + 17], fill=acc, outline="#ffffff", width=3)
                fnum = font(xf, 700, 22); d.text((x - d.textlength(str(i + 1), font=fnum) / 2, y - 14), str(i + 1), font=fnum, fill="#ffffff")
            y = texto(d, (590, 100), c["t"], font(tf, 700, 30), tit, 330) + 20
            for i, ley in enumerate(c["leyenda"]):
                d.rectangle([590, y + 2, 618, y + 30], fill=acc); d.text((598, y + 3), str(i + 1), font=font(xf, 700, 20), fill="#ffffff")
                y = texto(d, (630, y + 2), ley, font(xf, 400, 20), txt, 290) + 22
            pie(d, nota(c["f"]), txt)
        elif lay == "secuencia":
            d = cab(img); texto(d, (40, 92), c["t"], font(tf, 700, 32), tit, 880)
            n = len(c["pasos"]); gap = 40; w = (W - 80 - gap * (n - 1)) // n; h = 260
            for i, (f, lab) in enumerate(c["pasos"]):
                x = 40 + i * (w + gap); img.paste(foto(f, w, h), (x, 160)); d = ImageDraw.Draw(img)
                d.text((x, 432), lab, font=font(tf, 700, 24), fill=tit)
                if i < n - 1: flecha(d, x + w + 6, 160 + h // 2, x + w + gap - 4, acc)
            pie(d, nota(*[f for f, _ in c["pasos"]]), txt)
        elif lay == "comparacion":
            d = cab(img); texto(d, (40, 92), c["t"], font(tf, 700, 32), tit, 880)
            for i, (f, tag, sub) in enumerate(c["lados"]):
                x = 40 + i * 450; img.paste(foto(f, 430, 290), (x, 150)); d = ImageDraw.Draw(img)
                col = acc if i == 0 else sp.get("acc2", "#b23a1e")
                fb = font(xf, 700, 20); d.rectangle([x, 150, x + d.textlength(tag, font=fb) + 24, 186], fill=col); d.text((x + 12, 156), tag, font=fb, fill="#ffffff")
                texto(d, (x, 452), sub, font(xf, 400, 21), txt, 430)
            pie(d, nota(*[f for f, _, _ in c["lados"]]), txt)
        elif lay == "grafico":
            d = cab(img); texto(d, (40, 94), c["t"], font(tf, 700, 32), tit, 880)
            y0, y1, tope = 440, 190, 4000; yy = lambda v: y0 - (y0 - y1) * v / tope
            for v in (0, 2000, 4000):
                d.line([90, yy(v), 560, yy(v)], fill="#d9d2ca", width=1); s = f"{v:,}".replace(",", " "); f16 = font(xf, 400, 17)
                d.text((80 - d.textlength(s, font=f16), yy(v) - 11), s, font=f16, fill=txt)
            for k, (n, v) in enumerate([("Puente", 20), ("Desembocadura", 3500), ("Playa", 2400)]):
                x = 130 + k * 150; d.rectangle([x, yy(v), x + 90, y0], fill=acc)
                s = f"{v:,}".replace(",", " "); fb = font(xf, 700, 19); d.text((x + 45 - d.textlength(s, font=fb) / 2, yy(v) - 26), s, font=fb, fill=tit)
                fn = font(xf, 400, 18); d.text((x + 45 - d.textlength(n, font=fn) / 2, y0 + 8), n, font=fn, fill=txt)
            for x in range(90, 560, 14): d.line([x, yy(1000), x + 8, yy(1000)], fill="#b3261e", width=3)
            d.text((94, yy(1000) - 26), "ECA 1 000", font=font(xf, 700, 17), fill="#b3261e")
            d.text((40, 142), "Coliformes, NMP/100 mL", font=font(xf, 400, 17), fill=txt)
            img.paste(foto(c["f"], 330, 330), (590, 145)); pie(d, nota(c["f"]), txt)
        elif lay == "tabla":
            d = cab(img); img.paste(foto(c["f"], W, 190, focus=(0.5, 0.55)), (0, 77)); d = ImageDraw.Draw(img)
            texto(d, (40, 282), c["t"], font(tf, 700, 31), tit, 880); cols = [40, 420, 700]
            d.rectangle([40, 332, 920, 368], fill=acc)
            for k, h in enumerate(c["cab"]): d.text((cols[k] + 10, 338), h, font=font(xf, 700, 20), fill=tit)
            d.line([40, 368, 920, 368], fill=tit, width=2)
            for q, fila in enumerate(c["filas"]):
                for k, v in enumerate(fila): d.text((cols[k] + 10, 376 + q * 36), v, font=font(xf, 700 if v == "No cumple" else 400, 21), fill="#b3261e" if v == "No cumple" else txt)
            d.line([40, 488, 920, 488], fill=tit, width=3); pie(d, nota(c["f"]), txt)
        elif lay == "acercamiento":
            d = cab(img); im0 = foto(c["f"], 400, 400); img.paste(im0, (40, 100)); z = c["z"]
            big = foto(c["f"], 1100, 1100).crop([int(v * 1100) for v in z]); zw = 440; zh = int(zw * big.height / big.width); zh = min(zh, 300)
            big = big.resize((zw, int(zw * big.height / big.width))).crop((0, 0, zw, zh)); img.paste(big, (480, 100)); d = ImageDraw.Draw(img)
            a = [40 + z[0] * 400, 100 + z[1] * 400, 40 + z[2] * 400, 100 + z[3] * 400]
            d.rectangle(a, outline=acc, width=4); d.rectangle([480, 100, 480 + zw, 100 + zh], outline=acc, width=5)
            d.line([a[2], a[1], 480, 100], fill=acc, width=3); d.line([a[2], a[3], 480, 100 + zh], fill=acc, width=3)
            y = texto(d, (480, 112 + zh), c["t"], font(tf, 700, 24), tit, 440); texto(d, (480, y + 2), c["sub"], font(xf, 400, 18), txt, 440)
            pie(d, nota(c["f"]), txt)
        for m in sp.get("frente_m", []): m(img)
        return img

    curvas = lambda i: g["motivo_curvas"](ImageDraw.Draw(i), "#d7dccd")
    cuadr = lambda i: g["motivo_cuadricula"](ImageDraw.Draw(i), "#eef1fa")
    P = lambda **k: (lambda: diseno(k))
    return [
        ("oceano", P(layout="foto_completa", fondo="#f2f8fc", tit="#00578f", txt="#14202c", acc="#00578f", ft="montserrat", fx="montserrat", banda="#003a63", acc_claro="#86e7ff")),
        ("turquesa", P(layout="secuencia", fondo="#ffffff", tit="#0f7c8c", txt="#1d2b2e", acc="#0f7c8c", ft="montserrat", fx="montserrat")),
        ("desierto", P(layout="foto_arriba", fondo="#fbf7ef", tit="#7a5c2e", txt="#2b2418", acc="#b07d2b", ft="montserrat", fx="source-sans-3")),
        ("lomas", P(layout="mosaico", fondo="#eef2ef", tit="#3d5a47", txt="#1f2a23", acc="#5f7f6a", ft="nunito", fx="nunito")),
        ("bosque", P(layout="arbol", fondo="#ffffff", tit="#1b5e20", txt="#222222", acc="#2e7d32", ft="source-sans-3", fx="source-sans-3")),
        ("agricola", P(layout="comparacion", fondo="#ffffff", tit="#556b2f", txt="#25291c", acc="#556b2f", acc2="#c9a227", ft="merriweather", fx="source-sans-3")),
        ("tierra", P(layout="comparacion" if MED else "grafico", fondo="#faf7f2", tit="#5d4037", txt="#2b2420", acc="#8d6e63", ft="merriweather", fx="source-sans-3")),
        ("glaciar", P(layout="foto_completa", fondo="#f5fafd", tit="#1f3b4d", txt="#1a2a33", acc="#4a90a4", ft="montserrat", fx="montserrat", banda="#1f3b4d", acc_claro="#9ed3e3")),
        ("aire", P(layout="mapa_puntos", fondo="#eaf4fc", tit="#1565c0", txt="#1b2733", acc="#1e88e5", ft="nunito", fx="nunito")),
        ("solar", P(layout="tabla", fondo="#ffffff", tit="#263238", txt="#263238", acc="#f9a825", ft="montserrat", fx="montserrat")),
        ("reciclaje", P(layout="secuencia", fondo="#ffffff", tit="#2e3b2f", txt="#222222", acc="#7cb342", ft="nunito", fx="nunito")),
        ("laboratorio", P(layout="mosaico", fondo="#ffffff", tit="#283593", txt="#1c1f33", acc="#283593", ft="source-sans-3", fx="source-sans-3", fondo_m=[cuadr])),
        ("cartografia", P(layout="mapa_puntos", fondo="#f6f7f2", tit="#2f4f4f", txt="#1f2a2a", acc="#c0392b", ft="merriweather", fx="source-sans-3", fondo_m=[curvas])),
        ("salud", P(layout="comparacion", fondo="#ffffff", tit="#212121", txt="#212121", acc="#455a64", acc2="#c62828", ft="montserrat", fx="source-sans-3")),
        ("granate", P(layout="arbol", fondo="#ffffff", tit="#8e1b2c", txt="#222222", acc="#8e1b2c", ft="oswald", fx="source-sans-3")),
        ("industrial", P(layout="foto_completa", fondo="#263238", tit="#f2b705", txt="#eceff1", acc="#f2b705", ft="oswald", fx="source-sans-3", banda="#263238", acc_claro="#f2b705")),
        ("humedal", P(layout="foto_arriba", fondo="#ffffff", tit="#2f6f73", txt="#1e2b2c", acc="#8fb339", ft="nunito", fx="nunito")),
        ("mineria", P(layout="mapa_puntos", fondo="#ffffff", tit="#5b3a1e", txt="#2a2018", acc="#b8860b", ft="oswald", fx="source-sans-3")),
        ("pesca", P(layout="mosaico", fondo="#0b2d4f", tit="#ffffff", txt="#dcecf8", acc="#d98e04", ft="montserrat", fx="montserrat")),
        ("volcan", P(layout="acercamiento", fondo="#ffffff", tit="#7a2e1f", txt="#2b1b16", acc="#e85d04", ft="merriweather", fx="source-sans-3")),
        ("urbano", P(layout="arbol", fondo="#f5f5f5", tit="#263238", txt="#263238", acc="#00897b", ft="raleway", fx="raleway")),
    ]
