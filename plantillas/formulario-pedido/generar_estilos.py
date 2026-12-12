"""Genera las vistas previas de los estilos del formulario (una diapositiva de ejemplo por estilo).
Uso: python3 generar_estilos.py <carpeta_fuentes_fontsource> <carpeta_salida>
Las fuentes se bajan con: npm pack @fontsource/<nombre> (poppins, lora, montserrat, merriweather, source-sans-3, oswald).
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FOTOS = os.path.join(REPO, "proyectos/prueba-monitoreo-agua/material-de-apoyo/fotos-wikimedia")
LOGO = Image.open(os.path.join(REPO, "conocimiento/referencias-de-estilo/logos/logo_UNAM.png")).convert("RGBA")
SELLO = Image.open(os.path.join(REPO, "conocimiento/referencias-de-estilo/logos/sello_Ingenieria_Ambiental.png")).convert("RGBA")
W, H = 960, 540

def font(fam, w=700, size=30):
    return ImageFont.truetype(os.path.join(FONTS, fam, "files", f"{fam}-latin-{w}-normal.woff"), size)

def foto(name, w, h, focus=(0.5, 0.5)):
    im = Image.open(os.path.join(FOTOS, name)).convert("RGB"); sw, sh = im.size; r = w / h
    if sw / sh > r:
        nw = int(sh * r); x0 = int((sw - nw) * focus[0]); im = im.crop((x0, 0, x0 + nw, sh))
    else:
        nh = int(sw / r); y0 = int((sh - nh) * focus[1]); im = im.crop((0, y0, sw, y0 + nh))
    return im.resize((w, h), Image.LANCZOS)

def logos(img, y=8, h=58, white_bg=True):
    l = LOGO.copy(); l.thumbnail((200, h)); s = SELLO.copy(); s.thumbnail((200, h))
    img.paste(l, (24, y), l); img.paste(s, (W - 24 - s.width, y), s)

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines

def texto(d, xy, text, f, fill, maxw, gap=1.15):
    x, y = xy
    for ln in wrap(d, text, f, maxw):
        d.text((x, y), ln, font=f, fill=fill); y += int(f.size * gap)
    return y

TITULO = "Los coliformes superan el ECA en dos de tres puntos"
LINEAS = ["P1  Puente: 20 NMP/100 mL · cumple", "P2  Desembocadura: 3 500 · no cumple", "P3  Playa: 2 400 · no cumple"]
CRED = {"sucia.jpg": "Silwal (2021), CC BY-SA 4.0", "portada.jpg": "Erfil (2012), CC BY-SA 4.0", "muestreo.jpg": "Cirosantilli2 (2019), CC BY-SA 4.0"}
def nota(*fs): return "Nota. Datos de ejemplo. Fotografía: " + "; ".join(CRED[f] for f in fs) + "."

def base(bg):
    img = Image.new("RGB", (W, H), bg); return img, ImageDraw.Draw(img)

def clasico(nombre, bg, titulo_col, texto_col, acento, ftit, ftxt, header="blanco", foto_n="sucia.jpg", serif_tit=False):
    img, d = base(bg)
    if header == "blanco":
        d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img); d.line([0, 76, W, 76], fill="#c8d3dc", width=2)
    else:
        d.rectangle([0, 0, W, 76], fill=header); logos(img)
    ft = font(ftit, 700, 38); fx = font(ftxt, 400, 23); fb = font(ftxt, 700, 23); fn = font(ftxt, 400, 12)
    y = texto(d, (40, 100), TITULO, ft, titulo_col, 470)
    img.paste(foto(foto_n, 400, 380), (W - 440, 104))
    y += 30
    for ln in LINEAS:
        k, v = ln.split("  ", 1); d.text((40, y), k, font=fb, fill=acento); texto(d, (92, y), v, fx, texto_col, 360); y += 64
    d.text((40, H - 40), nota(foto_n), font=fn, fill=texto_col)
    return img

def editorial():
    img, d = base("#ffffff")
    img.paste(foto("sucia.jpg", 440, H), (0, 0))
    l = LOGO.copy(); l.thumbnail((200, 58)); s = SELLO.copy(); s.thumbnail((200, 58))
    img.paste(l, (470, 14), l); img.paste(s, (W - 24 - s.width, 14), s)
    ft = font("lora", 700, 38); fx = font("source-sans-3", 400, 21); fb = font("source-sans-3", 700, 21)
    y = texto(d, (470, 100), TITULO, ft, "#1a1a1a", 450, 1.1); y += 16
    for ln in LINEAS:
        k, v = ln.split("  ", 1); d.text((470, y), k, font=fb, fill="#b23a1e"); d.text((520, y), v, font=fx, fill="#333333"); y += 38
    d.text((470, H - 40), nota("sucia.jpg"), font=font("source-sans-3", 400, 12), fill="#555555")
    return img

def tecnico():
    img, d = base("#ffffff")
    d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img); d.line([0, 76, W, 76], fill="#222222", width=2)
    ft = font("montserrat", 700, 32); fx = font("montserrat", 400, 17); fn = font("montserrat", 400, 12)
    texto(d, (40, 88), TITULO, ft, "#111111", 880)
    for i, (n, ln) in enumerate(zip(["muestreo.jpg", "sucia.jpg", "portada.jpg"], LINEAS)):
        x = 40 + i * 300
        img.paste(foto(n, 280, 230), (x, 175))
        d.ellipse([x + 10, 185, x + 50, 225], fill="#e0603a"); d.text((x + 20, 191), str(i + 1), font=font("montserrat", 700, 22), fill="#ffffff")
        texto(d, (x, 418), ln.split("  ", 1)[1], fx, "#222222", 280)
    d.text((40, H - 34), nota("muestreo.jpg", "sucia.jpg", "portada.jpg"), font=fn, fill="#555555")
    return img

def banda(nombre, bg, banda_col, titulo_col, texto_col, acento, ftit, ftxt):
    img, d = base(bg)
    d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img)
    d.rectangle([0, 76, W, 150], fill=banda_col)
    ft = font(ftit, 700, 32); texto(d, (40, 94), TITULO, ft, titulo_col, 880)
    fx = font(ftxt, 400, 23); fb = font(ftxt, 700, 23)
    img.paste(foto("sucia.jpg", 400, 330), (W - 440, 170))
    y = 190
    for ln in LINEAS:
        k, v = ln.split("  ", 1); d.text((40, y), k, font=fb, fill=acento); texto(d, (92, y), v, fx, texto_col, 360); y += 70
    d.text((40, H - 40), nota("sucia.jpg"), font=font(ftxt, 400, 12), fill=texto_col)
    return img

ESTILOS = [
    ("sobrio", lambda: clasico("sobrio", "#ffffff", "#1f3864", "#222222", "#1f3864", "poppins", "poppins")),
    ("oceano", lambda: clasico("oceano", "#f2f8fc", "#00578f", "#14202c", "#00578f", "montserrat", "montserrat", foto_n="portada.jpg")),
    ("noche", lambda: clasico("noche", "#0d1b2a", "#ffffff", "#dbe6f0", "#7fd1ff", "poppins", "poppins", header="#ffffff")),
    ("bosque", lambda: clasico("bosque", "#ffffff", "#1b5e20", "#222222", "#2e7d32", "source-sans-3", "source-sans-3", foto_n="portada.jpg")),
    ("tierra", lambda: clasico("tierra", "#faf7f2", "#5d4037", "#2b2420", "#8d6e63", "merriweather", "source-sans-3")),
    ("hueso", lambda: clasico("hueso", "#fffef7", "#0e4768", "#1e1e1e", "#0e4768", "poppins", "poppins")),
    ("editorial", editorial),
    ("granate", lambda: banda("granate", "#ffffff", "#8e1b2c", "#ffffff", "#222222", "#8e1b2c", "oswald", "source-sans-3")),
    ("tecnico", tecnico),
    ("lila", lambda: clasico("lila", "#f0eefc", "#3f3a8c", "#1f1d3a", "#5b52c7", "poppins", "poppins")),
    ("turquesa", lambda: banda("turquesa", "#ffffff", "#0f7c8c", "#ffffff", "#1d2b2e", "#0f7c8c", "montserrat", "montserrat")),
    ("industrial", lambda: banda("industrial", "#263238", "#f2b705", "#1a1a1a", "#eceff1", "#f2b705", "oswald", "source-sans-3")),
]

for clave, fn in ESTILOS:
    fn().save(os.path.join(OUT, f"estilo_{clave}.jpg"), quality=80)
    print("ok", clave)
