"""Aves del Osmore v6, «cuaderno de campo» (un solo clic por diapositiva).
Uso: INTEGRANTES="Nombre 1|Nombre 2" python3 deck_cuaderno.py salida.pptx [abc]     PDF=1 delante para la versión del PDF"""
import sys, importlib
from comun import d
for p in (sys.argv[2] if len(sys.argv) > 2 else 'abc'): importlib.import_module('deck_' + p)
d.cierra(sys.argv[1]); print(len(d.plan), 'láminas;', sum(a['pdf'] for a in d.plan), 'sin tomas; animación más larga', round(max(a['fin'] for a in d.plan), 1), 's:', [round(a['fin'], 1) for a in d.plan])
