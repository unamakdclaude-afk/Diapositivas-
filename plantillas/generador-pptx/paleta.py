"""Paleta y letra por defecto (Daniel, 2026-12-14). Detalle: conocimiento/tipografia/README.md
Sin naranja/ámbar/ocre/dorado. Máximo dos acentos por diapositiva. Comparar con AZUL vs GRANATE.
Uso: import sys; sys.path.insert(0, "<repo>/plantillas/generador-pptx"); from paleta import *
"""
from pptx.dml.color import RGBColor
FONT = "Source Sans 3"           # instalar desde conocimiento/tipografia/source-sans-3/
FONT_RESPALDO = "Arial"
TITULO = RGBColor(0x1F, 0x38, 0x64)   # azul marino
TEXTO = RGBColor(0x22, 0x22, 0x22)
SECUNDARIO = RGBColor(0x59, 0x59, 0x59)
ACENTO = RGBColor(0x9B, 0x22, 0x26)   # granate: dato clave, daño, expuesto
CONTRASTE = RGBColor(0x2E, 0x6D, 0xA4)  # azul medio: referencia, comparación
TERCERO = RGBColor(0x5B, 0x4B, 0x8A)  # violeta sobrio, solo si hace falta
LINEA = RGBColor(0xC8, 0xD3, 0xDC)
BLANCO = RGBColor(0xFF, 0xFF, 0xFF); NEGRO = RGBColor(0, 0, 0)
PROHIBIDOS = ["naranja", "ámbar", "dorado", "ocre", "coral", "terracota", "amarillo"]
