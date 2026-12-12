"""Diseños extra (2026-12-12): 23 más para la UNAM (total 50) y 10 para la UCSG.
Se importa desde generar_estilos.py (usa sus funciones: base, foto, font, logos, texto, nota, TITULO, LINEAS, W, H).
Motivos informales tomados de las referencias según la regla secundaria (solo ambientación).
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter

def instalar(g):
    base, foto, font, logos, texto, nota = g["base"], g["foto"], g["font"], g["logos"], g["texto"], g["nota"]
    W, H = g["W"], g["H"]
    T = lambda: g["TITULO"]; L = lambda: g["LINEAS"]

    # ---------------- motivos ----------------
    def capa(img):
        return Image.new("RGBA", img.size, (0, 0, 0, 0))

    def pegar(img, ov):
        img.paste(Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB"))

    def acuarela(img, cols, zona="abajo"):
        ov = capa(img); d = ImageDraw.Draw(ov); rnd = random.Random(3)
        for i in range(26):
            c = cols[i % len(cols)]
            x = rnd.randint(-60, W); y = (H - rnd.randint(10, 120)) if zona == "abajo" else rnd.randint(80, H)
            r = rnd.randint(40, 120); d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=c + (70,))
        pegar(img, ov.filter(ImageFilter.GaussianBlur(18)))

    def corales(img, col):
        ov = capa(img); d = ImageDraw.Draw(ov)
        def rama(x, y, ang, lon, w):
            if lon < 12: return
            x2, y2 = x + lon * math.cos(ang), y - lon * math.sin(ang)
            d.line([x, y, x2, y2], fill=col + (150,), width=w)
            rama(x2, y2, ang + 0.45, lon * 0.68, max(2, w - 2)); rama(x2, y2, ang - 0.4, lon * 0.7, max(2, w - 2))
        rama(30, H, math.pi / 2, 70, 9); rama(W - 30, H, math.pi / 2 + 0.2, 60, 8)
        pegar(img, ov)

    def hojas(img, col):
        ov = capa(img); d = ImageDraw.Draw(ov)
        for (cx, cy, a0) in [(W - 20, 120, 200), (W - 30, H - 20, 230), (10, H - 20, 300), (60, H, 320)]:
            for k in range(5):
                a = math.radians(a0 + k * 22); l = 70
                x2, y2 = cx + l * math.cos(a), cy + l * math.sin(a)
                d.line([cx, cy, x2, y2], fill=col + (180,), width=2)
                lf = Image.new("RGBA", (60, 24), (0, 0, 0, 0)); ImageDraw.Draw(lf).ellipse([0, 0, 59, 23], fill=col + (140,))
                lf = lf.rotate(-math.degrees(a), expand=True); ov.paste(lf, (int(x2 - lf.width / 2), int(y2 - lf.height / 2)), lf)
        pegar(img, ov)

    def garabatos(img, col):
        ov = capa(img); d = ImageDraw.Draw(ov); rnd = random.Random(7)
        for i in range(22):
            x, y = rnd.randint(10, W - 10), rnd.randint(90, H - 10)
            if 60 < x < W - 470 and 140 < y < H - 60: continue
            t = i % 4; c = col + (120,)
            if t == 0: d.ellipse([x, y, x + 16, y + 16], outline=c, width=2)
            elif t == 1: d.line([x - 8, y, x + 8, y], fill=c, width=2); d.line([x, y - 8, x, y + 8], fill=c, width=2)
            elif t == 2: d.line([(x + k * 5, y + 4 * math.sin(k)) for k in range(7)], fill=c, width=2)
            else: d.polygon([(x, y - 9), (x + 8, y + 7), (x - 8, y + 7)], outline=c)
        pegar(img, ov)

    def manchas(img, col, n=3):
        ov = capa(img); d = ImageDraw.Draw(ov); rnd = random.Random(11)
        for (cx, cy, r) in [(W + 10, 110, 140), (-50, H + 40, 105), (W - 60, H + 30, 90)][:n]:
            pts = [(cx + (r + rnd.randint(-25, 25)) * math.cos(a), cy + (r + rnd.randint(-25, 25)) * math.sin(a)) for a in [k * math.pi / 9 for k in range(18)]]
            d.polygon(pts, fill=col + (200,))
        pegar(img, ov.filter(ImageFilter.GaussianBlur(2)))

    def estrellas(img, col):
        d = ImageDraw.Draw(img); rnd = random.Random(5)
        for i in range(60):
            x, y = rnd.randint(0, W), rnd.randint(80, H)
            r = rnd.choice([1, 1, 2]); d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        d.ellipse([W - 140, 92, W - 90, 142], fill=col); d.ellipse([W - 128, 86, W - 80, 134], fill=img.getpixel((5, H - 5)))

    def ondas(img, col):
        ov = capa(img); d = ImageDraw.Draw(ov)
        for k in range(3):
            pts = [(x, H - 40 - k * 26 + 18 * math.sin(x / 90 + k)) for x in range(0, W + 10, 10)] + [(W, H), (0, H)]
            d.polygon(pts, fill=col + (90 - k * 20,))
        pegar(img, ov)

    def celulas(img, col, claro):
        d = ImageDraw.Draw(img); rnd = random.Random(9)
        for i in range(14):
            x = rnd.choice([rnd.randint(-30, 60), rnd.randint(W - 80, W + 30)]); y = rnd.randint(90, H + 20); r = rnd.randint(18, 40)
            d.ellipse([x - r, y - r, x + r, y + r], fill=col); d.ellipse([x - r * 0.45, y - r * 0.45, x + r * 0.45, y + r * 0.45], fill=claro)

    def puntos(img, col, y0=76):
        d = ImageDraw.Draw(img)
        for x in range(12, W, 24):
            for y in range(y0 + 12, H, 24): d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=col)

    def cinta(img, x, y, col=(246, 229, 141)):
        ov = capa(img); t = Image.new("RGBA", (90, 26), col + (210,)); t = t.rotate(-12, expand=True); ov.paste(t, (x, y), t); pegar(img, ov)

    def marco_doodle(img, col):
        d = ImageDraw.Draw(img); rnd = random.Random(2)
        for off in (10, 16):
            pts = []
            for x in range(off, W - off, 20): pts.append((x, off + rnd.randint(-2, 2)))
            for y in range(off, H - off, 20): pts.append((W - off + rnd.randint(-2, 2), y))
            for x in range(W - off, off, -20): pts.append((x, H - off + rnd.randint(-2, 2)))
            for y in range(H - off, off, -20): pts.append((off + rnd.randint(-2, 2), y))
            d.line(pts + [pts[0]], fill=col, width=2)

    def silueta(img, tipo, col):
        ov = capa(img); d = ImageDraw.Draw(ov); c = col + (60,)
        if tipo == "montana":
            d.polygon([(0, H), (120, H - 110), (220, H - 60), (360, H - 150), (520, H - 70), (640, H - 130), (800, H - 50), (W, H - 100), (W, H)], fill=c)
        elif tipo == "volcan":
            d.polygon([(W - 360, H), (W - 210, H - 170), (W - 170, H - 170), (W - 20, H)], fill=c)
            for k in range(3): d.ellipse([W - 230 + k * 18, H - 230 - k * 22, W - 180 + k * 18, H - 190 - k * 22], fill=col + (40,))
        elif tipo == "ciudad":
            x = 0; rnd = random.Random(4)
            while x < W:
                w = rnd.randint(30, 70); h = rnd.randint(25, 70); d.rectangle([x, H - h, x + w - 4, H], fill=c); x += w
        elif tipo == "juncos":
            rnd = random.Random(8)
            for i in range(70):
                x = rnd.randint(0, W); h = rnd.randint(30, 90); d.line([x, H, x + rnd.randint(-10, 10), H - h], fill=col + (90,), width=3)
        elif tipo == "burbujas":
            rnd = random.Random(6)
            for i in range(30):
                x, y, r = rnd.randint(0, W), rnd.randint(80, H), rnd.randint(4, 16)
                d.ellipse([x - r, y - r, x + r, y + r], outline=col + (110,), width=2)
        pegar(img, ov)

    # ---------------- layouts ----------------
    def diseno(sp):
        img, d = base(sp["fondo"])
        for m in sp.get("motivos_fondo", []): m(img)
        d = ImageDraw.Draw(img)
        lay = sp.get("layout", "clasico"); ft, fx_ = sp["ft"], sp["fx"]
        tit_txt = T().upper() if sp.get("mayus") else T()
        tcol, xcol, acol = sp["tit"], sp["txt"], sp["acc"]
        fn_ = sp.get("fotos", ["sucia.jpg"])
        if lay == "foto_fondo":
            img.paste(foto(fn_[0], W, H - 76), (0, 76))
            ov = capa(img); od = ImageDraw.Draw(ov)
            for x in range(W):
                a = int(245 * min(1, max(0, 1.25 - x / (W * 0.72))) ** 0.8); od.line([(x, 76), (x, H)], fill=sp["velo"] + (a,))
            pegar(img, ov); d = ImageDraw.Draw(img)
            d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img)
            y = texto(d, (40, 110), tit_txt, font(ft, 700, 40), tcol, 520) + 28
            fx = font(fx_, 400, 23); fb = font(fx_, 700, 23)
            for ln in L():
                k, v = ln.split("  ", 1); d.text((40, y), k, font=fb, fill=acol); texto(d, (40 + max(52, int(d.textlength(k, font=fb)) + 12), y), v, fx, xcol, 380); y += 62
            d.text((40, H - 34), nota(fn_[0]), font=font(fx_, 400, 12), fill=xcol)
        elif lay in ("clasico", "banda", "diagonal"):
            hb = sp.get("header", "#ffffff")
            d.rectangle([0, 0, W, 76], fill=hb); logos(img)
            if hb == "#ffffff" and lay == "clasico": d.line([0, 76, W, 76], fill=sp.get("linea", "#c8d3dc"), width=2)
            fx = font(fx_, 400, sp.get("tx", 23)); fb = font(fx_, 700, sp.get("tx", 23))
            if lay == "banda":
                d.rectangle([0, 76, W, 150], fill=sp["banda"]); texto(d, (40, 94), tit_txt, font(ft, 700, 32), sp["banda_txt"], 880); y = 190; fy, fh = 170, 330
            elif lay == "diagonal":
                d.polygon([(0, 92), (720, 92), (680, 152), (0, 152)], fill=sp["banda"]); d.polygon([(720, 100), (W, 100), (W, 116), (708, 116)], fill=sp["banda2"])
                texto(d, (40, 104), tit_txt, font(ft, 700, 28), sp["banda_txt"], 640); y = 190; fy, fh = 170, 330
            else:
                y = texto(d, (40, 100), tit_txt, font(ft, 700, sp.get("ts", 38)), tcol, 470, sp.get("gap", 1.15)) + 30; fy, fh = 104, 380
            fimg = foto(fn_[0], 400, fh)
            if sp.get("polar"):
                fr = Image.new("RGB", (420, fh + 20), "#ffffff"); fr.paste(fimg, (10, 10)); fr = fr.rotate(sp["polar"], expand=True, fillcolor=sp["fondo"]); img.paste(fr, (W - 460, fy - 6))
            elif sp.get("marco"):
                d.rectangle([W - 446, fy - 6, W - 34, fy + fh + 6], fill=sp["marco"]); img.paste(fimg, (W - 440, fy))
            else:
                img.paste(fimg, (W - 440, fy))
            if sp.get("cinta"): cinta(img, W - 300, fy - 18)
            d = ImageDraw.Draw(img)
            for ln in L():
                k, v = ln.split("  ", 1); d.text((40, y), k, font=fb, fill=acol)
                texto(d, (40 + max(52, int(d.textlength(k, font=fb)) + 12), y), v, fx, xcol, 360); y += sp.get("paso", 64)
            d.text((40, H - 40), nota(fn_[0]), font=font(sp.get("fn", "source-sans-3"), 400, 12), fill=sp.get("nota_col", xcol))
        for m in sp.get("motivos_frente", []): m(img)
        return img

    S = lambda **k: (lambda: diseno(k))
    nuevos_unam = [
        # clásicos +6
        ("cobalto", S(fondo="#ffffff", tit="#1d3fbb", txt="#1b1f2a", acc="#1d3fbb", ft="raleway", fx="raleway")),
        ("esmeralda", S(fondo="#ffffff", tit="#046c4e", txt="#1b2a24", acc="#046c4e", ft="raleway", fx="raleway", layout="banda", banda="#046c4e", banda_txt="#ffffff")),
        ("grafito", S(fondo="#f4f4f4", tit="#2b2b2b", txt="#2b2b2b", acc="#ff5a36", ft="dm-serif-display", fx="source-sans-3", ts=40)),
        ("indigo", S(fondo="#1a1f4b", tit="#ffffff", txt="#e6e8ff", acc="#ffd166", ft="playfair-display", fx="source-sans-3", layout="foto_fondo", velo=(20, 24, 70))),
        ("minimal", S(fondo="#ffffff", tit="#111111", txt="#333333", acc="#1f3864", ft="eb-garamond", fx="source-sans-3", ts=42, linea="#111111")),
        ("arena_carbon", S(fondo="#f2efe9", tit="#222222", txt="#2a2622", acc="#c27c3a", ft="anton", fx="source-sans-3", layout="banda", banda="#222222", banda_txt="#f2efe9", mayus=True)),
        # temáticos +5
        ("humedal", S(fondo="#ffffff", tit="#2f6f73", txt="#1e2b2c", acc="#8fb339", ft="nunito", fx="nunito", fotos=["portada.jpg"], motivos_frente=[lambda i: silueta(i, "juncos", (47, 111, 115))])),
        ("mineria", S(fondo="#ffffff", tit="#5b3a1e", txt="#2a2018", acc="#d4a017", ft="oswald", fx="source-sans-3", layout="banda", banda="#3a3a3a", banda_txt="#f4c542", motivos_frente=[lambda i: silueta(i, "montana", (90, 70, 50))])),
        ("pesca", S(fondo="#0b2d4f", tit="#ffffff", txt="#dcecf8", acc="#ffb703", ft="montserrat", fx="montserrat", header="#ffffff", motivos_fondo=[lambda i: silueta(i, "burbujas", (160, 210, 240))])),
        ("volcan", S(fondo="#ffffff", tit="#7a2e1f", txt="#2b1b16", acc="#e85d04", ft="merriweather", fx="source-sans-3", fotos=["portada.jpg"], motivos_fondo=[lambda i: silueta(i, "volcan", (122, 46, 31))])),
        ("urbano", S(fondo="#f5f5f5", tit="#263238", txt="#263238", acc="#00897b", ft="raleway", fx="raleway", motivos_fondo=[lambda i: silueta(i, "ciudad", (38, 50, 56))])),
        # informales +12 (ambientación de referencias, regla secundaria)
        ("acuarela_mar", S(fondo="#eef7fb", tit="#0b4f7c", txt="#12334a", acc="#1d7fb8", ft="fredoka", fx="fredoka", fotos=["portada.jpg"], motivos_fondo=[lambda i: acuarela(i, [(64, 156, 208), (120, 200, 230), (30, 110, 170)]), lambda i: corales(i, (240, 140, 120))])),
        ("floral", S(fondo="#ffffff", tit="#2f5d3a", txt="#22302a", acc="#5a8f5f", ft="playfair-display", fx="raleway", fotos=["portada.jpg"], motivos_fondo=[lambda i: hojas(i, (63, 125, 78))])),
        ("garabatos", S(fondo="#dff1ea", tit="#1f4d45", txt="#1d2e2b", acc="#2a9d8f", ft="quicksand", fx="quicksand", cinta=True, motivos_fondo=[lambda i: garabatos(i, (42, 157, 143))])),
        ("papel_kraft", S(fondo="#e3cfa6", tit="#4a3422", txt="#3a2a1c", acc="#7a4b2a", ft="patrick-hand", fx="patrick-hand", tx=25, ts=44, polar=-3, cinta=True, motivos_fondo=[lambda i: puntos(i, (200, 175, 130))])),
        ("manchas_rosa", S(fondo="#ffffff", tit="#b0304a", txt="#3a1d24", acc="#e05b7a", ft="raleway", fx="raleway", motivos_fondo=[lambda i: manchas(i, (247, 183, 195))])),
        ("marco_pastel", S(fondo="#fdf8f2", tit="#3c3a6e", txt="#2c2a45", acc="#8e7cc3", ft="caveat", fx="nunito", ts=46, gap=1.0, motivos_frente=[lambda i: marco_doodle(i, (142, 124, 195))])),
        ("noche_estrellas", S(fondo="#1d2433", tit="#f6d365", txt="#eef1f6", acc="#f6d365", ft="caveat", fx="nunito", ts=48, gap=1.0, header="#ffffff", motivos_fondo=[lambda i: estrellas(i, (246, 211, 101))])),
        ("ondas_beige", S(fondo="#f3ece3", tit="#5a3e2b", txt="#3b2a1e", acc="#a0704c", ft="eb-garamond", fx="source-sans-3", ts=42, motivos_fondo=[lambda i: ondas(i, (201, 169, 138))])),
        ("globulos", S(fondo="#8e0f1d", tit="#ffffff", txt="#ffe9ea", acc="#ffc2c8", ft="dm-serif-display", fx="source-sans-3", ts=40, header="#ffffff", motivos_fondo=[lambda i: celulas(i, (176, 32, 48), (120, 12, 26))])),
        ("cuaderno_rosa", S(fondo="#fde4e8", tit="#c2185b", txt="#3a1d2a", acc="#e91e63", ft="patrick-hand", fx="patrick-hand", tx=25, ts=44, polar=2, cinta=True, motivos_fondo=[lambda i: puntos(i, (240, 170, 185))])),
        ("pitch_verde", S(fondo="#12352a", tit="#f1e9d2", txt="#e7efe4", acc="#9ccc65", ft="anton", fx="source-sans-3", mayus=True, header="#ffffff", motivos_fondo=[lambda i: puntos(i, (40, 80, 64))])),
        ("diagonal", S(fondo="#fff4f5", tit="#8e1b2c", txt="#2b1a1d", acc="#8e1b2c", ft="oswald", fx="source-sans-3", layout="diagonal", banda="#8e1b2c", banda2="#e7a3ad", banda_txt="#ffffff")),
    ]
    nuevos_ucsg = [
        ("sobrio_ucsg", S(fondo="#ffffff", tit="#8a1c2b", txt="#222222", acc="#8a1c2b", ft="poppins", fx="poppins")),
        ("clinico", S(fondo="#ffffff", tit="#0d47a1", txt="#1b2230", acc="#00897b", ft="raleway", fx="raleway", layout="banda", banda="#0d47a1", banda_txt="#ffffff")),
        ("radiologia", S(fondo="#0b0f19", tit="#ffffff", txt="#dbe7f3", acc="#4fc3f7", ft="montserrat", fx="montserrat", header="#ffffff", marco="#4fc3f7")),
    ]
    return nuevos_unam, nuevos_ucsg
