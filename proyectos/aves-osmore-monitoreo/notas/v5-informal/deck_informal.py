"""Aves del Osmore en estilo «foto y plumón» con transiciones de cine (un solo clic por diapositiva).
Uso: INTEGRANTES="Nombre 1|Nombre 2" python3 deck_informal.py salida.pptx [solo_parte]   (a, b, c)"""
import sys, importlib
from comun import d
partes = sys.argv[2] if len(sys.argv) > 2 else 'abc'
for p in partes: importlib.import_module('deck_' + p)
sal = sys.argv[1]; d.cierra(sal)
print(len(d.plan), 'diapositivas;', sum(a['pdf'] for a in d.plan), 'sin contar tomas; la animación más larga dura', round(max(a['fin'] for a in d.plan), 1), 's')
