# Mapas SIG del deck SINANPE – fuentes, licencias y fecha de los datos

Hechos el 2026-12-15 con `plantillas/mapas-sig/hacer_mapa.py` (Python 3, geopandas 1.2, matplotlib 3.11).
Pedido de Daniel: «lo más visual y poco IA posible»: un mapa real en vez de tarjetas con números.

## Archivos

| Archivo | Qué muestra | Tamaño pensado |
|---|---|---|
| `mapa_peru_anp.png` (300 dpi) / `_150dpi.png` | Perú con todas las ANP de los datos, por nivel (nacional / regional / privada), leyenda con el n.º de cada nivel, escala, norte y fuente | 6,5 × 6,5 in (media diapositiva 16:9) |
| `mapa_moquegua_casos.png` / `_150dpi.png` | Moquegua con Arequipa, Tacna y Puno de contexto; ANP cercanas; números grandes: 1 Punta Coles, 2 propuesta ACR Huaynaputina–Pasto Grande, 3 Ilo, 4 desembocadura del Osmore; detalle de Ilo | 6,5 × 6,5 in |
| `mapa_rnsiipg.png` / `_150dpi.png` | Los 25 sectores (33 sitios) de la RN Sistema de Islas, Islotes y Puntas Guaneras numerados con su código SERNANP; Punta Coles (33) destacado; lista al costado | 12 × 6,75 in (diapositiva completa) |

Para regenerarlos (desde la raíz del repo):
```
pip install geopandas matplotlib
python3 plantillas/mapas-sig/hacer_mapa.py descargar
python3 plantillas/mapas-sig/hacer_mapa.py todos --salida proyectos/sinanpe-gestion-ambiental/material-de-apoyo/mapas
```
Los datos crudos (~45 MB) no están en el repo: el script los baja a `~/.cache/mapas-sig`.

## Capas

### 1. Límites de ANP (nacionales, zonas reservadas, ACR y ACP) – SERNANP
- **De dónde se bajó:** https://github.com/PaulESantos/perugeopkg, carpeta `anp/` (272 GeoPackage, uno por área),
  commit `dde38f172e62292723a5567d413c3ced9f75f9d9` del **01-04-2024** (descarga por raw.githubusercontent.com).
- **Fuente original declarada:** SERNANP, «Visor de información geográfica» (https://www.gob.pe/institucion/sernanp/pages/21261-acceder-a-informacion-espacial-de-las-area-naturales-protegidas-visor-de-informacion-geografica).
  El script del repo (`R/make_metadata_anp.R`) lee los shapefiles del SERNANP y el listado `ANP-ACR-ACP-ZR-dataset_v20230920.csv`.
  Lo usa el paquete de R `geoperu` (CRAN), del mismo autor (Paul E. Santos Andrade).
- **Licencia:** CC BY-SA 4.0 (README de perugeopkg). Los mapas derivados deben citar la fuente y compartirse con la misma licencia.
- **Fecha de los datos:** no está declarada con exactitud. Es anterior al 26-04-2024 (no incluye la RN Mar Tropical de Grau,
  con base legal de abril de 2024 según la capa SERNANP) y sí incluye la RN Illescas (base legal 24-12-2021 según la misma capa). Se rotula como «versión del 01-04-2024». **[SIN VERIFICAR la fecha exacta de descarga del SERNANP]**
- **Comprobación cruzada:** la capa nacional oficial del servicio ArcGIS del SERNANP (`peru_sernanp_0102`), copiada en
  https://github.com/unimauro/observatorio-ambiental-peruano (`public/data/anp-sernanp.geojson`, licencia MIT, actualizada en dic. 2026),
  tiene además la RN Mar Tropical de Grau, la RC Bajo Putumayo Yaguas y el BP Tijae–Río Nieva. Esa copia solo trae ANP nacionales
  definitivas (sin ZR, ACR ni ACP), por eso no se usó para el mapa 1. De ella salen los **códigos RN13.01–RN13.33** de los 33 sitios de la RNSIIPG (mapa 3).
- Polígono de Punta Coles en los datos: 3 365 ha (incluye el mar alrededor), centro en 17,713 S, 71,385 W.

### 2. Límites de departamentos – INEI
- `geo/nan_peru.gpkg` (todo el país, versión generalizada; mapas 1 y 3) y `geo/dep_moquegua|tacna|arequipa|puno.gpkg`
  (límite completo; mapa 2) del mismo repo perugeopkg, mismo commit. Fuente declarada: INEI (https://ide.inei.gob.pe/), vía `geoperu`.
- Licencia: CC BY-SA 4.0 (perugeopkg). La costa del INEI está generalizada: en el detalle de Ilo la península de Punta Coles casi no se ve;
  el polígono verde es el límite legal del SERNANP (tierra + 2 millas de mar).

### 3. Países vecinos – Natural Earth
- `ne_10m_admin_0_countries.geojson` de https://github.com/nvkelso/natural-earth-vector (rama master). Dominio público.

### 4. Puntos (mapa 2)
| Punto | Coordenada (lat, lon) | Fuente | Estado |
|---|---|---|---|
| 3 Ilo (ciudad) | −17,6486, −71,3306 | Wikimedia Commons, Category:Ilo (Wikidata Q1000341), CC0; coincide con Natural Earth (−17,640, −71,340) | verificado |
| 4 Desembocadura del río Osmore | −17,6223, −71,3426 | Wikimedia Commons, Category:Osmore River (Wikidata Q9072019), CC0 | verificado (coordenada del río en Wikidata, junto al mar en Ilo; coincide con la aproximación del pedido 17,63 S, 71,34 W) |
| 1 Punta Coles | polígono SERNANP | capa 1 | verificado |
| Moquegua (ciudad) | −17,190, −70,940 | Natural Earth populated places | verificado |
| 2 Volcán Huaynaputina | −16,608, −70,85 | Global Volcanism Program (Smithsonian), volcán 354030 | **[SIN VERIFICAR en esta sesión]**: Commons no respondió (límite de consultas) y volcano.si.edu está bloqueado; revisar antes de exponer |

**El número 2 es una ubicación referencial.** Las dos propuestas de ACR de Moquegua (Lomas y Desierto Costero; Huaynaputina–Pasto Grande)
no tienen límites publicados en ninguna fuente accesible; se marcó el volcán Huaynaputina (sector Huaynaputina de la propuesta) y no se dibujó
ningún polígono. La propuesta Lomas y Desierto Costero (costa de Ilo y Mariscal Nieto) **no tiene marca en el mapa** porque no hay coordenadas
verificables; decirlo en la explicación al lado del mapa. Pasto Grande (distrito de Carumas) tampoco se marcó por la misma razón.

## Números que muestra la leyenda del mapa 1 (conteo de los datos, no del listado oficial)

| Nivel | En los datos (perugeopkg, ≤ abr. 2024) | Listado oficial SERNANP al 06-06-2025 |
|---|---|---|
| Nacional | **76** (68 definitivas + 8 zonas reservadas) | 77 (69 + 8 ZR) |
| Regional (ACR) | **32** | 34 |
| Privada (ACP) | **140** | 141 |
| Total | **248** | 252 |

Regla de conteo: se cuentan áreas, no polígonos. Los 25 archivos de la RN Sistema de Islas, Islotes y Puntas Guaneras cuentan como 1.
La nota al pie del mapa 1 menciona el listado oficial (252) para que coincida con el resto del deck.

## Estilo
Fondo #F5F4F0; nacional #2F5D46 (zonas reservadas con trama); ACR #5B4B8A; ACP #7E9C83; mar #DDE5E1; textos #1E1E1E / #4A4F55 / #5A5A5A.
Letra Source Sans 3 (`conocimiento/tipografia/source-sans-3/`). Texto del mapa ≥ 12 pt al tamaño indicado; solo la nota de fuente va a 10 pt.
Proyección UTM 18S (mapas 1 y 3) y UTM 19S (mapa 2), WGS 84.

## Qué no se pudo conseguir
- Servidores del SERNANP (geoservidor/geoservicios.sernanp.gob.pe): bloqueados desde este entorno; no se bajó la versión 2025–2026 de ACR/ACP/ZR.
- Límites de las propuestas de ACR de Moquegua: no publicados / no accesibles.
- Línea del río Osmore: no está en Natural Earth (solo aparece el Tambo); se marcó solo la desembocadura.
- WDPA / Protected Planet: no se buscó una copia porque la de SERNANP (fuente oficial) ya cubría los tres niveles.
