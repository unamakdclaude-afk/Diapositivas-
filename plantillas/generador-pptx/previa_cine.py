"""Vista previa en video de un PPTX hecho con cine.py: imita las transiciones y animaciones de PowerPoint (aquí no hay PowerPoint para verlas).
Uso: python3 previa_cine.py deck.pptx salida.mp4 [carpeta_trabajo] [pausa_s] [laminas, p. ej. 3-8]     (necesita deck_plan.json al lado, LibreOffice, pdftoppm y ffmpeg)
Sirve para revisar tiempos y para mandarla al celular; NO reemplaza probar el PPTX en PowerPoint."""
import sys, os, json, copy, math, subprocess, tempfile, glob
import numpy as np, cv2
from io import BytesIO
from multiprocessing import Pool
from pptx import Presentation
from pptx.util import Emu
from pptx.oxml.ns import qn
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from pptx.dml.color import RGBColor
W, H, FPS, E = 1280, 720, 30, 914400; PX = W / 13.333; NPROC = 4
cv2.setNumThreads(1)

def leer(ruta, T):
    """Separa cada lámina en capas: las fotos sueltas se dibujan directo; lo demás se exporta con LibreOffice sobre blanco y sobre negro para sacar la transparencia."""
    p = Presentation(ruta); plan = json.load(open(ruta.replace('.pptx', '_plan.json'))); L = []; pag = []
    os.makedirs(T + '/img', exist_ok=True)
    for k, s in enumerate(p.slides):
        an = {q['id'] for q in plan[k]['pasos']}; vid = plan[k]['video'] and plan[k]['video'][0]; capas = []
        bg = s._element.cSld.find(qn('p:bg')); c = bg.find('.//' + qn('a:srgbClr')).get('val') if bg is not None else 'FFFFFF'
        for sh in s.shapes:
            el = sh._element; caja = [v / E for v in (sh.left, sh.top, sh.width, sh.height)] + [sh.rotation]; nom = sh.name if sh.name.startswith('!!') else None
            base = dict(id=sh.shape_id, nombre=nom, caja=caja, anim=sh.shape_id in an)
            if sh.shape_id == vid: capas.append(dict(base, tipo='video')); continue
            if el.tag == qn('p:pic') and el.spPr.find(qn('a:effectLst')) is None:
                b = s.part.related_part(el.blipFill.find(qn('a:blip')).get(qn('r:embed'))); f = f'{T}/img/{b.sha1}.png' if 'png' in b.content_type else f'{T}/img/{b.sha1}.jpg'
                if not os.path.exists(f): open(f, 'wb').write(b.blob)
                capas.append(dict(base, tipo='foto', img=f, rec=[sh.crop_left, sh.crop_top, sh.crop_right, sh.crop_bottom])); continue
            fija = nom is None and not base['anim']
            if fija and capas and capas[-1]['tipo'] == 'dib' and capas[-1].get('fija'): pag[capas[-1]['pag']]['els'].append((el, s)); continue
            x, y, w, h, _ = caja; dx = dy = 0.
            if not fija and (x < 0 or y < 0 or x + w > 13.33 or y + h > 7.5) and w < 13 and h < 7.3: dx, dy = (13.333 - w) / 2 - x, (7.5 - h) / 2 - y
            capas.append(dict(base, tipo='dib', pag=len(pag), fija=fija, d=(dx, dy))); pag.append(dict(els=[(el, s)], d=(dx, dy)))
        L.append(dict(fondo=c, capas=capas, **plan[k]))
    return L, pag

def exporta(a):
    ruta, T, i0, idx = a
    _, pag = leer(ruta, T); p = Presentation(ruta); ids = p.slides._sldIdLst
    for q in list(ids): p.part.drop_rel(q.get(qn('r:id'))); ids.remove(q)
    vacio = min(p.slide_layouts, key=lambda l: len(l.placeholders))
    for i in idx:
        for col in ('FFFFFF', '000000'):
            s = p.slides.add_slide(vacio); s._element.set('showMasterSp', '0')
            for q in list(s.placeholders): q._element.getparent().remove(q._element)
            s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor.from_string(col)
            for el, so in pag[i]['els']:
                n = copy.deepcopy(el)
                for b in n.iter(qn('a:blip')):
                    if b.get(qn('r:embed')): b.set(qn('r:embed'), s.part.relate_to(so.part.related_part(b.get(qn('r:embed'))), RT.IMAGE))
                    for x in b.findall(qn('a:extLst')): b.remove(x)
                dx, dy = pag[i]['d']
                if dx or dy: o = next(n.iter(qn('a:off'))); o.set('x', str(int(int(o.get('x')) + dx * E))); o.set('y', str(int(int(o.get('y')) + dy * E)))
                s.shapes._spTree.append(n)
    f = f'{T}/c{i0}.pptx'; p.save(f); subprocess.run(['soffice', f'-env:UserInstallation=file://{T}/lo{i0}', '--headless', '--convert-to', 'pdf', '--outdir', T, f], capture_output=True)
    subprocess.run(['pdftoppm', '-r', '96', '-png', f'{T}/c{i0}.pdf', f'{T}/q{i0}'], check=True); r = sorted(glob.glob(f'{T}/q{i0}-*.png'))
    for j, i in enumerate(idx):
        b, n = (cv2.resize(cv2.imread(r[2 * j + z]), (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) for z in (0, 1))
        al = np.clip(255 - (b - n).mean(2), 0, 255); al[al < 6] = 0; co = np.where(al[..., None] > 0, np.clip(n * 255 / np.maximum(al, 1)[..., None], 0, 255), 0); cv2.imwrite(f'{T}/dib{i}.png', np.dstack([co, al]).astype(np.uint8))
    for x in r: os.remove(x)
    return len(idx)

# ---------- dibujo
_c = {}
def abre(f):
    if f not in _c:
        i = cv2.imread(f, cv2.IMREAD_UNCHANGED); i = cv2.cvtColor(i, cv2.COLOR_GRAY2BGR) if i.ndim == 2 else i
        _c[f] = np.dstack([i, np.full(i.shape[:2], 255, np.uint8)]) if i.shape[2] == 3 else i
    return _c[f]
def cuadro_a(x, y, w, h, rot):
    a = math.radians(rot); cx, cy = x + w / 2, y + h / 2; r = lambda u, v: (cx + u * math.cos(a) - v * math.sin(a), cy + u * math.sin(a) + v * math.cos(a))
    return np.array([r(-w / 2, -h / 2), r(w / 2, -h / 2), r(-w / 2, h / 2)], np.float32) * PX
def lamina(im, src, caja):
    """Lleva el recorte src (x0,y0,x1,y1 en píxeles de im) a la caja (pulgadas, con giro). Devuelve RGBA y su ventana en pantalla."""
    q = cuadro_a(*caja); p4 = q[1] + q[2] - q[0]; todo = np.vstack([q, p4]); x0, y0 = np.floor(todo.min(0)).astype(int) - 1; x1, y1 = np.ceil(todo.max(0)).astype(int) + 1
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if x1 <= x0 or y1 <= y0: return None
    a, b, c, e = src; k = (c - a) * PX ** -1 / max(caja[2], 1e-6); 
    if k > 1.8:   # reducir antes para que no salga dentado
        f = 1 / k; clave = (id(im), round(f, 2)); 
        if clave not in _c: _c[clave] = cv2.resize(im, None, fx=round(f, 2), fy=round(f, 2), interpolation=cv2.INTER_AREA)
        z = _c[clave]; fx, fy = z.shape[1] / im.shape[1], z.shape[0] / im.shape[0]; im = z; a, c, b, e = a * fx, c * fx, b * fy, e * fy
    M = cv2.getAffineTransform(np.array([[a, b], [c, b], [a, e]], np.float32), (q - np.array([x0, y0])).astype(np.float32))
    o = cv2.warpAffine(im, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillConvexPoly(m, np.round((np.array([q[0], q[1], p4, q[2]]) - [x0, y0]) * 16).astype(np.int32), 255, cv2.LINE_AA, 4); o = o.copy(); o[..., 3] = (o[..., 3].astype(np.uint16) * m // 255).astype(np.uint8); return o, x0, y0
def bmp(c, caja=None, rec=None):
    """Capa → RGBA y ventana. Con caja distinta de la suya la deforma (Transformación)."""
    if c['tipo'] == 'foto':
        im = abre(c['img']); h, w = im.shape[:2]; r = rec or c['rec']; return lamina(im, (r[0] * w, r[1] * h, (1 - r[2]) * w, (1 - r[3]) * h), caja or c['caja'])
    im = abre(f"{c['T']}/dib{c['pag']}.png"); dx, dy = c['d']
    if caja is None and not (dx or dy):
        ys, xs = np.nonzero(im[..., 3])
        if not len(ys): return None
        x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1; return im[y0:y1, x0:x1], x0, y0
    x, y, w, h, r = c['caja']; X, Y, W2, H2, R = caja or c['caja']; a, b = cuadro_a(x + dx, y + dy, w, h, r), cuadro_a(X, Y, W2, H2, R); M = cv2.getAffineTransform(a, b)
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR), 0, 0
def pon(D, r, op=1., masc=None):
    if r is None or op <= 0: return
    o, x, y = r; h, w = o.shape[:2]; X0, Y0, X1, Y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if X1 <= X0 or Y1 <= Y0: return
    o = o[Y0 - y:Y1 - y, X0 - x:X1 - x]; a = o[..., 3].astype(np.float32) * (op / 255)
    if masc is not None: a = a * masc[Y0 - y:Y1 - y, X0 - x:X1 - x]
    d = D[Y0:Y1, X0:X1]; d += (o[..., :3] - d) * a[..., None]
sua = lambda u: u * u * (3 - 2 * u)
def paso(D, c, q, t):
    """Capa c con el efecto q cuando han pasado t segundos."""
    r = c['_b']; ef = q['ef']
    if ef == 'ruta':
        u = np.clip((t - q['t']) / q['dur'], 0, 1); P = np.array(q['pts']); n = len(P) - 1; s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); v = u * s[-1]; dx, dy = np.interp(v, s, P[:, 0]) - P[0, 0], np.interp(v, s, P[:, 1]) - P[0, 1]; o, x, y = r; return pon(D, (o, int(x + dx * PX), int(y + dy * PX)))
    if t < q['t'] or r is None: return
    u = 1. if q['dur'] <= 0 else min(1., (t - q['t']) / q['dur'])
    if u >= 1 or ef == 'aparece': return pon(D, r)
    o, x, y = r; h, w = o.shape[:2]
    if ef == 'funde': return pon(D, r, u)
    if ef.startswith('barre'):
        g = np.linspace(0, 1, w)[None] if ef[-1] in '<>' else np.linspace(0, 1, h)[:, None]; g = 1 - g if ef[-1] in '<^' else g; b = .06; return pon(D, r, 1, np.broadcast_to(np.clip((u * (1 + b) - g) / b, 0, 1), (h, w)).astype(np.float32))
    if ef == 'rueda':
        yy, xx = np.mgrid[0:h, 0:w]; a = np.mod(np.arctan2((xx - w / 2) / w, -(yy - h / 2) / h), 2 * np.pi) / 2 / np.pi; return pon(D, r, 1, np.clip((u * 1.02 - a) / .02, 0, 1).astype(np.float32))
    v = 1 - (1 - u) ** 2
    if ef == 'zoom':
        z = max(.02, v); q_ = cv2.resize(o, (max(1, int(w * z)), max(1, int(h * z))), interpolation=cv2.INTER_AREA); return pon(D, (q_, int(x + w * (1 - z) / 2), int(y + h * (1 - z) / 2)), u)
    d = {'>': (-(x + w), 0), '<': (W - x, 0), 'v': (0, -(y + h)), '^': (0, H - y)}[ef[-1]]; pon(D, (o, int(x + d[0] * (1 - v)), int(y + d[1] * (1 - v))))
def fondo(L): c = L['fondo']; return np.full((H, W, 3), [int(c[i:i + 2], 16) for i in (4, 2, 0)], np.float32)
def dibuja(L, t, cap=None):
    D = fondo(L)
    for c in L['capas']:
        if c['tipo'] == 'video':
            if cap is not None: ok, f = cap.read(); c['_u'] = cv2.resize(f, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) if ok else c.get('_u', D)
            D[:] = c.get('_u', D)
        elif c['anim']: paso(D, c, c['_q'], t)
        else: pon(D, c['_b'])
    return D
def morph(A, B, u):
    """Transformación: lo que tiene el mismo nombre viaja; lo demás se funde."""
    e = sua(u); fa, fb = fondo(A), fondo(B); D = fa * (1 - e) + fb * e; na = {c['nombre']: c for c in A['capas'] if c['nombre']}; usados = {c['nombre'] for c in B['capas'] if c['nombre'] and not c['anim']}
    for c in A['capas']:
        if c['nombre'] in usados and c['nombre']: continue
        if c['tipo'] != 'video' and not (c['anim'] and c['_q']['ef'] == 'ruta'): pon(D, c['_b'], 1 - min(1, e * 1.6))
    for c in B['capas']:
        if c['anim'] or c['tipo'] == 'video': continue
        a = na.get(c['nombre']) if c['nombre'] else None
        if a is None: pon(D, c['_b'], max(0, (e - .4) / .6)); continue
        ra, rb = a['caja'], c['caja']; g = ((rb[4] - ra[4] + 180) % 360) - 180; caja = [ra[i] + (rb[i] - ra[i]) * e for i in range(4)] + [ra[4] + g * e]
        if a['tipo'] == c['tipo'] == 'foto' and a['img'] == c['img']: pon(D, bmp(c, caja, [p + (q - p) * e for p, q in zip(a['rec'], c['rec'])])); continue
        pon(D, bmp(a, caja), 1 if e < .5 else 2 - 2 * e); pon(D, bmp(c, caja), min(1, 2 * e))
    return D
def segmento(a):
    k, L, T, PAUSA = a; B = L[k]; A = L[k - 1] if k else None
    for X in (A, B):
        if X is None: continue
        q = {p['id']: p for p in X['pasos']}
        for c in X['capas']:
            c['T'] = T
            if c['tipo'] != 'video': c['_b'] = bmp(c)
            if c['anim']: c['_q'] = q[c['id']]
    f = f'{T}/s{k:03d}.mp4'; P = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '24', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', f], stdin=subprocess.PIPE)
    esc = lambda D: P.stdin.write(np.clip(D, 0, 255).astype(np.uint8).tobytes()); tipo, dur = B['corte']
    def video(X, salta=0): v = X['video']; cap = cv2.VideoCapture(v[2]) if v else None; (cap is not None and salta and cap.set(cv2.CAP_PROP_POS_MSEC, salta * 1000)); return cap
    if A is not None and tipo != 'corte':
        ca = video(A, max(0, A['video'][1] - .1)) if A['video'] else None; FA = dibuja(A, 99, ca); cb = video(B); FB = dibuja(B, -1, cb); n = int(dur * FPS)
        for i in range(n):
            u = (i + 1) / n
            if tipo == 'morph': esc(morph(A, B, u))
            elif tipo == 'negro': esc(FA * (1 - 2 * u) if u < .5 else FB * (2 * u - 1))
            elif tipo == 'hoja':      # imita la página que se dobla por la mitad
                e = sua(u); X = FB.copy(); c = W // 2
                if e < .5: w = max(2, int(c * math.cos(math.pi * e))); X[:, :c] = FA[:, :c]; X[:, c:c + w] = cv2.resize(FA[:, c:].astype(np.float32), (w, H)) * (1 - .45 * e)
                else: w = max(2, int(-c * math.cos(math.pi * e))); X[:, :c] = FA[:, :c]; X[:, c - w:c] = cv2.resize(FB[:, :c].astype(np.float32), (w, H)) * (.55 + .45 * e)
                esc(X)
            elif tipo == 'funde': esc(FA * (1 - u) + FB * u)
            else:
                e = sua(u); m = int(e * (W if tipo[-1] == '<' else H)); esc(np.concatenate([FA[:, m:], FB[:, :m]], 1) if tipo[-1] == '<' else np.concatenate([FA[m:], FB[:m]], 0))
    cap = video(B); paso_v = 1; dv = 0
    if B['video']: fpsv = cap.get(cv2.CAP_PROP_FPS); paso_v = max(1, round(fpsv / FPS)); dv = min(B['video'][1], 7.)
    dura = B['auto'] if B['auto'] is not None else max(B['fin'], dv) + (PAUSA if not B['video'] else 0); dura = max(dura, B['fin'] if B['auto'] is not None else 0); fijo = None; n = int(dura * FPS)
    for i in range(n):
        t = i / FPS
        if fijo is None or cap is not None or t <= B['fin'] + .05:
            D = dibuja(B, t, cap); fijo = D
            for _ in range(paso_v - 1):
                if cap is not None: cap.grab()
        D = fijo
        if B['auto'] is None and k < len(L) - 1 and i >= n - 7:   # marca de clic, para que se vea que es uno solo
            D = D.copy(); r = 10 + (i - n + 7) * 2; cv2.circle(D, (W // 2, H - 26), r, (255, 255, 255), 3, cv2.LINE_AA); cv2.circle(D, (W // 2, H - 26), 7, (40, 40, 240), -1, cv2.LINE_AA)
        esc(D)
    P.stdin.close(); P.wait(); return f, n
if __name__ == '__main__':
    ruta, sal = map(os.path.abspath, sys.argv[1:3]); T = os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 else tempfile.mkdtemp(); PAUSA = float(sys.argv[4]) if len(sys.argv) > 4 else 1.3; os.makedirs(T, exist_ok=True)
    L, pag = leer(ruta, T); n = len(pag); print(len(L), 'láminas,', n, 'capas dibujadas'); m = NPROC; r = range(len(L))
    if len(sys.argv) > 5: a, b = map(int, sys.argv[5].split('-')); r = range(a - 1, b)
    with Pool(NPROC) as P:
        if not os.path.exists(f'{T}/listo'): P.map(exporta, [(ruta, T, i, list(range(i, n, m))) for i in range(m)]); open(f'{T}/listo', 'w').write('ok')
        s = P.map(segmento, [(k, L, T, PAUSA) for k in r], chunksize=1)
    open(f'{T}/lista.txt', 'w').write(''.join(f"file '{f}'\n" for f, _ in s)); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{T}/lista.txt', '-c', 'copy', '-movflags', '+faststart', sal], check=True); print(sal)
