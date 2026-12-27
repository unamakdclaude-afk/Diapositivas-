"""Transiciones de cine y animaciones con UN SOLO CLIC por diapositiva, en PowerPoint nativo (editables en Transiciones y Animaciones).

    d = Cine(titulo='111111')
    d.nueva(); d.corte('morph', 1.6)                       # cómo se ENTRA a esta diapositiva
    p = d.enc(foto, ...); d.nombre(p, 'foto1')              # mismo nombre en dos diapositivas seguidas = la cámara viaja (Transformación)
    with d.paso('rueda', .7): d.ovalo(...)                  # se dibuja solo al entrar; cada paso empieza cuando acaba el anterior
    with d.paso('barre>', .5, con=.2): d.nota(...)          # con=.2: empieza .2 s después del ANTERIOR, sin esperar a que acabe
    d.toma(.1)                                              # diapositiva intermedia: pasa sola a la siguiente después de .1 s
    d.cierra('salida.pptx')

Cortes: morph (Transformación; en PowerPoint 2016 o anterior se ve como fundido), negro (fundido a negro), funde, empuje< (entra desde la derecha),
empuje^ (entra desde abajo), hoja (pasa la página del cuaderno), corte (sin transición).
Efectos: aparece, funde, barre> barre< barrev barre^ (el trazo avanza hacia ese lado), rueda (en círculo, para óvalos), zoom, entra< entra> entrav entra^
(entra moviéndose hacia ese lado), ruta (mueve por una línea). Ningún efecto espera clic: el clic siempre pasa a la siguiente."""
from informal import *
from contextlib import contextmanager
import copy, json, os
NP, NA_, NR = ('http://schemas.openxmlformats.org/presentationml/2006/main', 'http://schemas.openxmlformats.org/drawingml/2006/main', 'http://schemas.openxmlformats.org/officeDocument/2006/relationships')
MC, P14, P159 = 'http://schemas.openxmlformats.org/markup-compatibility/2006', 'http://schemas.microsoft.com/office/powerpoint/2010/main', 'http://schemas.microsoft.com/office/powerpoint/2015/09/main'
BARRE = {'barre>': (8, 'left'), 'barre<': (2, 'right'), 'barrev': (1, 'up'), 'barre^': (4, 'down')}
ENTRA = {'entra>': (8, 'x', '0-#ppt_w/2'), 'entra<': (2, 'x', '1+#ppt_w/2'), 'entrav': (1, 'y', '0-#ppt_h/2'), 'entra^': (4, 'y', '1+#ppt_h/2')}

class Cine(I_):
    def __init__(s, **k): super().__init__(**k); s.plan = []; s.a = None
    # ---------- diapositivas ----------
    def nueva(s, *a, **k):
        r = super().nueva(*a, **k); s.plan.append(dict(slide=s.s, corte=('funde', .7), auto=None, pasos=[], fin=0., ini=0., video=None, pdf=True)); s.a = s.plan[-1]; return r
    def corte(s, tipo='morph', dur=1.5): s.a['corte'] = (tipo, dur)
    def toma(s, espera=0., pdf=False): s.a['auto'] = espera; s.a['pdf'] = pdf
    def nombre(s, sh, n): sh.name = '!!' + n; return sh
    def viaja(s, foto, n):
        """Nombre para una foto que viaja entre diapositivas junto con su marco de papel: si no tiene marco (d.pegada), le pone uno escondido detrás.
        Sin esto, el marco blanco aparece vacío en su sitio antes de que llegue la foto."""
        a = foto._element.getprevious(); m = next((x for x in s.s.shapes if x._element is a), None)
        if m is None or a.tag != qn('p:sp') or abs(m.left + m.width / 2 - foto.left - foto.width / 2) > 20000 or m.width < foto.width:
            m = s.s.shapes.add_shape(SH.RECTANGLE, foto.left, foto.top, foto.width, foto.height); m.fill.solid(); m.fill.fore_color.rgb = rgb('FFFFFF'); m.line.fill.background(); s.limpia(m); m.rotation = foto.rotation; foto._element.addprevious(m._element)
        m.name = '!!marco_' + n; foto.name = '!!' + n; return foto
    def lleno(s, color):
        q = s.s.shapes.add_shape(SH.RECTANGLE, 0, 0, I(13.333), I(7.5)); q.fill.solid(); q.fill.fore_color.rgb = rgb(color); q.line.fill.background(); q.shadow.inherit = False; s.limpia(q); return q
    def velo(s, color='000000', alfa=45, x=0, y=0, w=13.333, h=7.5):
        """Rectángulo transparente para que la letra se lea sobre la foto."""
        q = s.s.shapes.add_shape(SH.RECTANGLE, I(x), I(y), I(w), I(h)); q.fill.solid(); q.fill.fore_color.rgb = rgb(color); q.line.fill.background(); s.limpia(q)
        etree.SubElement(q._element.spPr.find(qn('a:solidFill')).find(qn('a:srgbClr')), qn('a:alpha')).set('val', str(alfa * 1000)); return q
    def grupo(s, desde, nombre=None):
        """Junta en un grupo todo lo creado después de «desde» (= d.marca())."""
        g = s.s.shapes.add_group_shape([x for x in s.s.shapes if x.shape_id not in desde]); g.name = nombre or 'Grupo'; return g
    def marca(s): return {x.shape_id for x in s.s.shapes}
    # ---------- animación ----------
    @contextmanager
    def paso(s, ef='funde', dur=.5, espera=0., con=None, junto=False, cada=0., **k):
        """Todo lo creado dentro del bloque entra con el mismo efecto. con=segundos después de que EMPEZÓ el anterior; espera=segundos después de que ACABÓ."""
        m = s.marca(); yield
        if junto: s.grupo(m)
        s.anima([x for x in s.s.shapes if x.shape_id not in m], ef, dur, espera, con, cada, **k)
    def anima(s, shs, ef='funde', dur=.5, espera=0., con=None, cada=0., **k):
        shs = shs if isinstance(shs, (list, tuple)) else [shs]; t = s.a['ini'] + con if con is not None else s.a['fin'] + espera; s.a['ini'] = t
        for i, x in enumerate(shs): s.a['pasos'].append(dict(sh=x, ef=ef, t=t + i * cada, dur=dur, **k)); s.a['fin'] = max(s.a['fin'], t + i * cada + dur)
    def pelicula(s, ruta, x, y, w, h, poster, dur):
        """Video que arranca solo al entrar."""
        v = s.s.shapes.add_movie(ruta, I(x), I(y), I(w), I(h), poster_frame_image=poster, mime_type='video/mp4'); s.a['video'] = (v, dur, ruta)
        for e in s.s._element.findall(qn('p:timing')): s.s._element.remove(e)
        return v
    # ---------- XML ----------
    def _transicion(s, a):
        tipo, dur = a['corte']; ms = int(dur * 1000); av = '' if a['auto'] is None else f' advTm="{int(a["auto"] * 1000)}"'
        cu = {'hoja': '', 'negro': '<p:fade thruBlk="1"/>', 'funde': '<p:fade/>', 'morph': '<p:fade/>', 'empuje<': '<p:push dir="l"/>', 'empuje^': '<p:push dir="u"/>', 'corte': ''}[tipo]
        if tipo == 'hoja':     # pasar la hoja (Curvatura de página de PowerPoint 2013 o posterior; antes, fundido)
            return (f'<mc:AlternateContent xmlns:mc="{MC}" xmlns:p="{NP}"><mc:Choice xmlns:p15="http://schemas.microsoft.com/office/powerpoint/2012/main" Requires="p15"><p:transition spd="slow" p14:dur="{ms}"{av} xmlns:p14="{P14}"><p15:prstTrans prst="pageCurlDouble"/></p:transition></mc:Choice>'
                    f'<mc:Fallback><p:transition spd="slow"{av}><p:fade/></p:transition></mc:Fallback></mc:AlternateContent>')
        if tipo == 'corte': return f'<p:transition xmlns:p="{NP}"{av}/>' if av else None
        el = f'<mc:Choice xmlns:p159="{P159}" Requires="p159"><p:transition spd="slow" p14:dur="{ms}"{av} xmlns:p14="{P14}"><p159:morph option="byObject"/></p:transition></mc:Choice>' if tipo == 'morph' else f'<mc:Choice xmlns:p14="{P14}" Requires="p14"><p:transition spd="slow" p14:dur="{ms}"{av}>{cu}</p:transition></mc:Choice>'
        return f'<mc:AlternateContent xmlns:mc="{MC}" xmlns:p="{NP}">{el}<mc:Fallback><p:transition spd="slow"{av}>{cu}</p:transition></mc:Fallback></mc:AlternateContent>'
    def _tiempo(s, a):
        if not a['pasos'] and not a['video']: return None
        n = [2]; bld = []
        def nid(): n[0] += 1; return n[0]
        def cond(ms): return f'<p:stCondLst><p:cond delay="{ms}"/></p:stCondLst>'
        c1, c2 = nid(), nid(); cuerpo = ''; pasos = sorted(a['pasos'], key=lambda q: q['t'])
        for i, q in enumerate(pasos):
            x, ef, d, t = q['sh'], q['ef'], int(q['dur'] * 1000), int(round(q['t'] * 1000)); sid = x.shape_id; esp = x._element.tag == qn('p:sp')
            tg = f'<p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl>'; gr = ' grpId="0"' if esp else ''; nodo = 'afterEffect' if i == 0 else 'withEffect'
            if esp and sid not in [b[0] for b in bld]: bld.append((sid, x.has_text_frame and x.text_frame.text.strip() == '' or x._element.spPr.find(qn('a:solidFill')) is not None))
            pre = {'aparece': (1, 0), 'funde': (10, 0), 'rueda': (21, 1), 'zoom': (53, 16), 'ruta': (0, 0)}.get(ef) or ((22, BARRE[ef][0]) if ef in BARRE else (2, ENTRA[ef][0]))
            cid = nid(); clase = 'path' if ef == 'ruta' else 'entr'; suave = ' decel="100000"' if ef in ENTRA or ef == 'zoom' else ''
            ab = f'<p:par><p:cTn id="{cid}" presetID="{pre[0]}" presetClass="{clase}" presetSubtype="{pre[1]}"{suave} fill="hold"{gr} nodeType="{nodo}">{cond(t)}<p:childTnLst>'
            ver = f'<p:set><p:cBhvr><p:cTn id="{nid()}" dur="1" fill="hold">{cond(0)}</p:cTn>{tg}<p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr><p:to><p:strVal val="visible"/></p:to></p:set>'
            def filtro(f): return f'<p:animEffect transition="in" filter="{f}"><p:cBhvr><p:cTn id="{nid()}" dur="{d}"/>{tg}</p:cBhvr></p:animEffect>'
            def mueve(at, de, tipo='num', ad=''): return f'<p:anim calcmode="lin" valueType="{tipo}"><p:cBhvr{ad}><p:cTn id="{nid()}" dur="{d}" fill="hold"/>{tg}<p:attrNameLst><p:attrName>{at}</p:attrName></p:attrNameLst></p:cBhvr><p:tavLst><p:tav tm="0"><p:val>{de}</p:val></p:tav><p:tav tm="100000"><p:val><p:strVal val="#{at}"/></p:val></p:tav></p:tavLst></p:anim>'
            if ef == 'aparece': m = ver
            elif ef == 'funde': m = ver + filtro('fade')
            elif ef == 'rueda': m = ver + filtro('wheel(1)')
            elif ef in BARRE: m = ver + filtro(f'wipe({BARRE[ef][1]})')
            elif ef == 'zoom': m = ver + mueve('ppt_w', '<p:fltVal val="0"/>') + mueve('ppt_h', '<p:fltVal val="0"/>') + filtro('fade')
            elif ef in ENTRA:
                _, eje, de = ENTRA[ef]; otro = 'y' if eje == 'x' else 'x'
                m = ver + mueve('ppt_' + eje, f'<p:strVal val="{de}"/>', ad=' additive="base"') + mueve('ppt_' + otro, f'<p:strVal val="#ppt_{otro}"/>', ad=' additive="base"')
            elif ef == 'ruta':
                P_ = q['pts']; x0, y0 = P_[0]; tr = 'M 0 0 ' + ' '.join(f'L {(u - x0) / 13.333:.5f} {(v - y0) / 7.5:.5f}' for u, v in P_[1:]) + ' E'
                m = f'<p:animMotion origin="layout" path="{tr}" pathEditMode="relative" ptsTypes="{"A" * len(P_)}"><p:cBhvr><p:cTn id="{nid()}" dur="{d}" fill="hold"/>{tg}<p:attrNameLst><p:attrName>ppt_x</p:attrName><p:attrName>ppt_y</p:attrName></p:attrNameLst></p:cBhvr></p:animMotion>'
            cuerpo += ab + m + '</p:childTnLst></p:cTn></p:par>'
        vid = ''
        if a['video']:
            v, dv, _ = a['video']; tg = f'<p:tgtEl><p:spTgt spid="{v.shape_id}"/></p:tgtEl>'; nodo = 'withEffect' if pasos else 'afterEffect'
            cuerpo += f'<p:par><p:cTn id="{nid()}" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="{nodo}">{cond(0)}<p:childTnLst><p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="{nid()}" dur="{int(dv * 1000)}" fill="hold"/>{tg}</p:cBhvr></p:cmd></p:childTnLst></p:cTn></p:par>'
            vid = f'<p:video><p:cMediaNode vol="80000"><p:cTn id="{nid()}" fill="hold" display="0"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst></p:cTn>{tg}</p:cMediaNode></p:video>'
        lst = ''.join(f'<p:bldP spid="{i}" grpId="0"{" animBg=" + chr(34) + "1" + chr(34) if bg else ""}/>' for i, bg in bld)
        sl = '<p:cond evt="{}" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond>'
        return (f'<p:timing xmlns:p="{NP}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst><p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>'
                f'<p:par><p:cTn id="{c1}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst><p:par><p:cTn id="{c2}" fill="hold">{cond(0)}<p:childTnLst>{cuerpo}</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>'
                f'</p:childTnLst></p:cTn><p:prevCondLst>{sl.format("onPrev")}</p:prevCondLst><p:nextCondLst>{sl.format("onNext")}</p:nextCondLst></p:seq>{vid}</p:childTnLst></p:cTn></p:par></p:tnLst>' + (f'<p:bldLst>{lst}</p:bldLst>' if lst else '') + '</p:timing>')
    def cierra(s, salida):
        for a in s.plan:
            e = a['slide']._element
            for t in ('p:transition', 'p:timing'):
                for v in e.findall(qn(t)): e.remove(v)
            fin = e.find(qn('p:extLst'))
            for x in (s._transicion(a), s._tiempo(a)):
                if x is not None: q = etree.fromstring(x); (fin.addprevious(q) if fin is not None else e.append(q))
        s.p.save(salida)
        json.dump([dict(corte=a['corte'], auto=a['auto'], pdf=a['pdf'], fin=a['fin'], video=[a['video'][0].shape_id, a['video'][1], os.path.abspath(a['video'][2])] if a['video'] else None,
                        pasos=[{**{k: v for k, v in q.items() if k != 'sh'}, 'id': q['sh'].shape_id} for q in a['pasos']]) for a in s.plan], open(salida.replace('.pptx', '_plan.json'), 'w'))
