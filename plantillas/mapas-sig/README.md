# Mapas SIG para diapositivas

Script: `hacer_mapa.py`. Hace mapas reales (datos geográficos con fuente) en la paleta «Grafito y bosque» y con Source Sans 3,
en PNG a 300 dpi y 150 dpi. Regla del repo: **mapa con números en vez de tarjetas con cifras** («lo más visual y poco IA posible», Daniel).

## Uso rápido
```
pip install geopandas matplotlib
python3 plantillas/mapas-sig/hacer_mapa.py descargar                 # ~45 MB a ~/.cache/mapas-sig (no se sube al repo)
python3 plantillas/mapas-sig/hacer_mapa.py todos --salida <carpeta>  # o: peru_anp | moquegua_casos | rnsiipg
```
Otra carpeta de datos: `--datos <carpeta>` o variable `MAPAS_SIG_DATOS`.

## Capas que trae
| Capa | Función | Fuente / licencia |
|---|---|---|
| ANP nacionales, zonas reservadas, ACR y ACP | `cargar_anp()` (columna `nivel`: nacional/regional/privada) y `contar_anp()` | SERNANP vía github.com/PaulESantos/perugeopkg (abr. 2024), CC BY-SA 4.0 |
| Distritos y departamentos del Perú (generalizado) | `cargar_distritos()`, `departamentos()` | INEI vía perugeopkg, CC BY-SA 4.0 |
| Departamentos con límite completo (costa detallada) | `cargar_departamentos_detalle(datos, ["moquegua", ...])` | ídem; agregar el nombre a `DEPARTAMENTOS_DETALLE` y volver a `descargar` |
| Países | `cargar_paises()` | Natural Earth 1:10 m, dominio público |

Detalle de fuentes y fechas: `proyectos/sinanpe-gestion-ambiental/material-de-apoyo/mapas/FUENTES.md`.

## Hacer un mapa para otro tema (receta)
1. Copiar la función más parecida (`mapa_peru_anp` = país entero; `mapa_moquegua_casos` = una región con puntos numerados y
   detalle; `mapa_rnsiipg` = muchos sitios con números y lista al costado) y cambiarle el nombre; añadirla a `MAPAS`.
2. Extensión: elegir la proyección UTM de la zona (17S = norte, 18S = centro, 19S = sur del Perú) y el centro con `_proy(lon, lat, crs)`.
3. Puntos: agregarlos a `PUNTOS` **solo con coordenadas verificadas** y anotar la fuente en el comentario
   (Wikimedia Commons/Wikidata, Natural Earth, documento oficial). Si no hay fuente, no se dibuja o se rotula «ubicación referencial».
4. Capas nuevas (ríos, puntos de muestreo, etc.): leerlas con `gpd.read_file()` y pasarlas a la misma proyección (`.to_crs(crs)`);
   los datos pesados (> 5 MB) se bajan en `descargar()`, no se suben al repo.
5. Elementos obligatorios: `escala_grafica()`, `flecha_norte()`, leyenda y `nota_fuente()` (fuente, licencia, fecha de los datos, proyección).
6. Revisar el PNG (miniatura) y corregir etiquetas encimadas; texto ≥ 12 pt al tamaño de la figura (la nota de fuente puede ir a 10 pt).
   Para muchas etiquetas a lo largo de una costa o un río, usar `etiquetas_en_columna()`.
7. Colores: solo la paleta (`BOSQUE`, `VIOLETA`, `SALVIA`, `PIZARRA`, `MAR`...). Nada de azul vivo, rojo, naranja ni amarillo.
8. Guardar los PNG en `proyectos/<p>/material-de-apoyo/mapas/` con un `FUENTES.md`.

## Límites conocidos
- Los datos de ANP son de ≤ abril de 2024 (248 áreas); el listado oficial al 06-06-2025 dice 252. Si se consigue acceso a
  geoservicios.sernanp.gob.pe, cambiar `cargar_anp()` por la capa oficial actual.
- La costa de `nan_peru.gpkg` está generalizada: para escalas de ciudad usar `cargar_departamentos_detalle()`.
