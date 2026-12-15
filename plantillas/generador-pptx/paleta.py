"""Paleta «Grafito y bosque» y letra por defecto (Daniel, 2026-12-15). Detalle: conocimiento/tipografia/README.md
Casi nunca azul (ni azul marino) ni rojo/granate/naranja/ámbar/dorado/amarillo: Daniel los ve «de IA».
Máximo dos acentos por diapositiva. Comparar con VERDE BOSQUE vs GRIS PIZARRA (no colores opuestos).
Uso: import sys; sys.path.insert(0, "<repo>/plantillas/generador-pptx"); from paleta import *
"""
from pptx.dml.color import RGBColor
FONT = "Source Sans 3"           # instalar desde conocimiento/tipografia/source-sans-3/
FONT_RESPALDO = "Arial"
TITULO = RGBColor(0x1E, 0x1E, 0x1E)     # grafito
TEXTO = RGBColor(0x22, 0x22, 0x22)
SECUNDARIO = RGBColor(0x5A, 0x5A, 0x5A)
ACENTO = RGBColor(0x2F, 0x5D, 0x46)     # verde bosque: dato clave
CONTRASTE = RGBColor(0x4A, 0x4F, 0x55)  # gris pizarra: referencia, comparación
TERCERO = RGBColor(0x5B, 0x4B, 0x8A)    # violeta sobrio, rara vez
SALVIA = RGBColor(0x7E, 0x9C, 0x83)     # relleno suave (no lleva texto blanco encima)
LINEA = RGBColor(0xC9, 0xCC, 0xC4)
BLANCO = RGBColor(0xFF, 0xFF, 0xFF); NEGRO = RGBColor(0, 0, 0)
PROHIBIDOS = ["azul (salvo mar u océano muy apagado)", "rojo", "granate", "naranja", "ámbar", "dorado", "ocre", "coral", "terracota", "amarillo"]
