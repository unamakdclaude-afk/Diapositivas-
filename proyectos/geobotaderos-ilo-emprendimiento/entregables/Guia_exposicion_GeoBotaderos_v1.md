# Guía de exposición y de estudio – GeoBotaderos Ilo v1 (23 diapositivas)

Curso: Emprendimiento Empresarial (Universidad Nacional de Moquegua, Escuela Profesional de Ingeniería Ambiental, Ilo).
Tema: *GeoBotaderos Ilo: mapeo SIG de botaderos informales* (informe técnico y de factibilidad con resultados piloto de Survey123).
Expositores: Daniel Paul Pinto Sotomayor (Parte I), Melida Mirtha Chambilla Vizcarra (Parte II), Celene Suemy Ripas Lanza (Parte III) y Diego Luis Zuni Tarqui (Parte IV).
Fuente única de datos: el informe del grupo (`material-de-apoyo/Informe_Completo_GeoBotaderos_Ilo_APA7.docx`). No se añadieron fuentes externas.
Actualizada: 17 de diciembre de 2026.

> **Cómo usar esta guía.** Léela en este orden: (a) la idea central, (b) el glosario, (c) el reparto (quién dice qué),
> (d) qué decir en tu parte, (e) el bloque «Si el profesor te pregunta…» de tu parte, (f) qué memorizar y el balotario.
> Lo marcado **[SIN VERIFICAR]** es estimación o dato que el propio informe no pudo comprobar: dilo como «según nuestra estimación»
> o «referencia preliminar», nunca como hecho. Lo marcado **(propuesta del grupo)** es diseño nuestro, no una norma.

---

## (a) Idea central y mapa del tema (5 líneas)

1. **Qué es:** GeoBotaderos Ilo vende **información**, no limpieza: un inventario georreferenciado y un diagnóstico SIG de acumulaciones informales de residuos para que la municipalidad o la empresa **decida dónde intervenir**.
2. **Qué probamos:** un piloto con Survey123 el **16/12/2026**: **64 observaciones** (no «64 botaderos») en un rectángulo de **332,52 × 283,15 m**.
3. **Cómo lo haríamos:** servicio en **5 etapas** (planificación → campo → control de datos → análisis SIG → entrega), con matriz de criticidad (propuesta) y control de calidad.
4. **Cuánto cuesta y deja:** precio **S/ 1 400** (más IGV), costo variable **S/ 880**, margen **S/ 520 (37,1 %)**, fijos **S/ 481/mes**, punto de equilibrio **0,925 servicios/mes**; inversión **S/ 1 625** = 4 × S/ 410 (reserva S/ 15).
5. **Veredicto:** viabilidad **técnica preliminar favorable**; comercial y económica **condicionadas** a 4 condiciones (instrumento de campo, demanda y precio reales, formalización, costos reales).

Frase salvavidas si te pierdes: **«No limpiamos botaderos: los ubicamos, los describimos y le decimos al cliente por dónde empezar.»**

---

## (b) Glosario (palabras que debes poder explicar en una frase)

| Término | Qué es (en simple) |
| --- | --- |
| **SIG** (Sistema de Información Geográfica) | Programas y datos para guardar, analizar y mapear información con ubicación (aquí: QGIS o ArcGIS). |
| **Survey123** | Formulario digital de ArcGIS para registrar datos en campo con coordenadas. Con él se hizo el piloto. Su licencia no está costeada en el modelo. |
| **QGIS / QField** | QGIS: SIG de acceso libre para procesar y hacer mapas. QField: app de campo compatible con QGIS que funciona sin conexión (alternativa a Survey123). |
| **ArcGIS** | SIG comercial; se usaría solo si el cliente da la licencia o pide compatibilidad con su geodatabase. |
| **GeoPackage** | Formato de archivo SIG abierto en el que se entrega la base de datos. |
| **Observación** | Una fila del formulario: un registro con coordenadas y atributos. **No es lo mismo que un sitio o botadero.** |
| **id_sitio / id_visita** | Campos que faltan en el formulario actual: el ID de sitio agrupa varias observaciones de una misma acumulación; el de visita distingue campañas. Sin ellos no se puede contar botaderos. |
| **GlobalID** | Identificador único que Survey123 da a cada registro (hay 64 distintos), no a cada botadero. |
| **CRS** (sistema de referencia de coordenadas) | Regla que dice qué significan las coordenadas. El Excel no lo declara. |
| **EPSG:4326** | WGS 84 geográfico (grados de longitud y latitud). Así se **interpretaron** x (≈ −71,33) e y (≈ −17,65). [SIN VERIFICAR: confirmar con metadatos de Survey123] |
| **EPSG:32719** | WGS 84 / UTM zona 19 Sur: coordenadas en metros (Este, Norte). Es la proyección oficial de trabajo del servicio. |
| **UTM 19S** | Zona de la proyección UTM que corresponde a Ilo; permite medir distancias en metros. |
| **Rectángulo envolvente** | El rectángulo más pequeño que encierra los 64 puntos (332,52 × 283,15 m ≈ 0,094 km²). **No es el área afectada.** |
| **Centroide aritmético** | Promedio de las coordenadas (253 013,15 E; 8 047 041,00 N). No es un sitio físico. |
| **Precisión horizontal / HDOP** | Indicadores de cuán exacta es la posición GPS. El Excel no los trae; por eso no se puede certificar ±5 m. |
| **GNSS / GPS** | Sistemas de posicionamiento por satélite. Un GNSS de mayor precisión se usaría solo si el contrato lo exige. |
| **Etiqueta truncada** | Texto de respuesta cortado en la exportación (p. ej., «Residuos mixtos (plasticos, org…»). Se reproduce tal cual; no se completa por inferencia. |
| **Matriz de criticidad** | Índice de 0 a 100 que ordena los puntos por prioridad con 5 criterios ponderados (propuesta del grupo; **no aplicada** a los 64). |
| **Criticidad no calculable** | Estado de un registro al que le faltan datos clave: no recibe puntaje ficticio. |
| **Propuesta de valor** | Por qué el cliente nos elegiría: «información espacial local, verificable y actualizable…». |
| **FODA** | Fortalezas y Debilidades (internas), Oportunidades y Amenazas (externas). Las estrategias FO, DO, FA y DA las cruzan. |
| **IPERC** | Matriz de Identificación de Peligros, Evaluación de Riesgos y medidas de Control. |
| **ATS** | Análisis de Trabajo Seguro: revisión de peligros antes de cada salida. |
| **EPP** | Equipo de protección personal (chaleco, calzado, guantes, protección ocular y respiratoria). Lo paga el empleador (Ley 29783). |
| **Ley 29783** | Ley de Seguridad y Salud en el Trabajo: prevención, capacitación, EPP gratuito; con menos de 20 trabajadores, un supervisor de SST. |
| **Ley 29733** | Ley de Protección de Datos Personales (Reglamento: D. S. 016-2024-JUS): no fotografiar rostros ni placas, limitar datos. |
| **D. Leg. 1278** | Ley de Gestión Integral de Residuos Sólidos (Reglamento: D. S. 014-2017-MINAM). Marco general; la limpieza es competencia de las autoridades. |
| **Geoportal Ilo** | Plataforma de la Municipalidad Provincial de Ilo con información geográfica; sirve de contexto, previa revisión de uso y calidad. |
| **SUNARP / SID-SUNARP** | Registros Públicos y su plataforma digital para constituir empresas. |
| **S.A.C.** | Sociedad Anónima Cerrada: 2 a 20 accionistas; con intervención notarial. |
| **S.A.C.S.** | S.A.C. Simplificada: 2 a 20 accionistas personas naturales; 100 % digital con firma digital, sin escritura pública; capital en dinero o bienes muebles no registrables. |
| **E.I.R.L.** | Empresa de un solo titular: no sirve para 4 cofundadores. |
| **RUC** | Registro Único de Contribuyentes (SUNAT): sin RUC no se puede facturar. |
| **CIIU** | Código de actividad económica que se declara en el RUC; debe ser el del servicio real. |
| **RER** | Régimen Especial de Renta (1,5 % mensual): **excluye** arquitectura, ingeniería y consultoría técnica. |
| **RMT** | Régimen MYPE Tributario: ingresos netos ≤ 1 700 UIT; pagos a cuenta de 1 % si no superan 300 UIT; escala anual 10 % hasta 15 UIT de renta neta y 29,5 % por el exceso. |
| **Nuevo RUS** | Régimen para personas naturales que solo emiten boletas/tickets: no sirve para facturar a municipios o empresas. |
| **IGV** | Impuesto General a las Ventas: 18 %. Una factura de S/ 1 400 + IGV = S/ 1 652. |
| **UIT** | Unidad Impositiva Tributaria: valor de referencia para topes tributarios y de contratación (el informe no da su monto). |
| **Comprobante electrónico** | Factura, boleta y notas electrónicas: obligatorias desde la inscripción en RMT, RER o Régimen General. |
| **RNP** | Registro Nacional de Proveedores (lo administra el **OECE**): necesario para contratar con el Estado; inscribirse como **proveedor de servicios**. Excepción: contrataciones ≤ 1 UIT. |
| **OECE** | Organismo Especializado para las Contrataciones Públicas Eficientes. |
| **Ley 32069** | Ley General de Contrataciones Públicas (Reglamento: D. S. 009-2025-EF). |
| **SEIA / RNCA / Senace** | Sistema Nacional de Evaluación del Impacto Ambiental; Registro Nacional de Consultoras Ambientales (exige, para personas jurídicas, un equipo mínimo de 6 especialistas por subsector); Senace lo administra. **No aplica** a nuestro servicio inicial. |
| **ITSE** | Inspección técnica de seguridad en edificaciones, ligada a la licencia de funcionamiento si se abre un local. |
| **Costo variable** | Costo que aparece con cada servicio (S/ 880: jornadas, transporte, impresión, útiles/EPP). |
| **Costo fijo** | Costo mensual que se paga haya o no servicio (S/ 481 contable; S/ 475 en efectivo). |
| **Margen de contribución** | Precio − costo variable = S/ 520 por servicio: lo que queda para cubrir fijos y ganar. |
| **Punto de equilibrio** | Ventas con las que no se gana ni se pierde: fijos ÷ margen = 0,925 servicios/mes. |
| **Depreciación** | Desgaste contable de un bien: disco duro S/ 200 ÷ 36 meses ≈ S/ 5,56 (se redondea a S/ 6). |
| **Capital de trabajo** | Dinero para operar al inicio (EPP, piloto, primer mes de fijos): S/ 1 075. |
| **Análisis de sensibilidad** | Cómo cambia el resultado si cambia un supuesto (n.º de servicios, laptops propias, IGV incluido). |
| **Flujo de fondos operativo** | Ingresos menos egresos en efectivo de la operación, sin la inversión inicial. |
| **Benchmarking / sustituto** | Comparar con otros proveedores; un sustituto resuelve una necesidad parecida con otro producto (p. ej., topografía). |

---

## (c) Reparto: quién dice qué, transiciones y tiempo

Tiempo total estimado: **unos 17 min 30 s** sin preguntas (cada Celene Ripas min 35 s – 3 min 55 s).

| Bloque | Diapositivas | Quién | Tiempo | Frase de transición al siguiente |
| --- | --- | --- | --- | --- |
| Apertura | 1 | Daniel | 30 s | (sigue él mismo) |
| Parte I – El proyecto y el piloto | 2–5 | **Daniel** | 3 min 35 s | «Ya vieron qué hacemos y qué encontramos en campo. Ahora **Melida** les explica por qué tiene sentido como negocio y qué necesitamos para operar legalmente.» |
| Parte II – Justificación y estrategia | 6–9 | **Melida Chambilla** | 3 min 40 s | «Ya estamos formalizados en el papel. Pero ¿alguien lo compraría y cómo lo haríamos? Eso lo explica **Celene**.» |
| Parte III – Mercado y estudio técnico | 10–13 | **Celene Ripas** | 3 min 45 s | «Sabemos a quién venderle y cómo producirlo. Ahora la pregunta clave: ¿da plata? **Diego** les muestra los números.» |
| Parte IV – Evaluación económica y viabilidad | 14–17 | **Diego Zuni** | 3 min 55 s | «Para cerrar, un video de 30 segundos que resume cómo trabajamos.» |
| Cierre | 18–22 | Sugerido: **Diego Zuni** pone el video; **Daniel** lee el balotario (abre y cierra el grupo) | 2 min 10 s | «Gracias. Quedamos atentos a sus preguntas.» |

Reglas del grupo para el día:
- Cada uno **anuncia su nombre y su parte** en una frase al empezar («Soy …, y les voy a explicar …»).
- El que termina **dice la transición** y nombra al siguiente; el siguiente no repite lo anterior.
- Preguntas del profesor: responde **el dueño de la parte** (ver bloques «Si el profesor te pregunta…»). Si no sabe, Daniel o Diego Zuni (números) apoyan.
- Nunca decir «64 botaderos» ni «somos más baratos que la competencia».

---

## (d) Qué decir en cada diapositiva

### Apertura

**1. Portada – GeoBotaderos Ilo (30 s) · Daniel.** «Buenos días. Somos el grupo de Emprendimiento Empresarial y les presentamos GeoBotaderos Ilo: un microemprendimiento de mapeo SIG de botaderos informales. Somos cuatro y cada uno expondrá una parte: el proyecto y el piloto; la estrategia; el mercado y el estudio técnico; y la evaluación económica.» *Recortar:* no leer los nombres; el docente los ve.

### PARTE I – Daniel Pinto: El proyecto y el piloto

**2. Qué es GeoBotaderos Ilo (50 s).** «GeoBotaderos Ilo es un **servicio de información**, no de limpieza. Inventariamos y diagnosticamos con SIG los puntos de acumulación informal de residuos. Entregamos seis cosas: (a) una base de datos geográfica editable, (b) mapa de ubicación y mapas temáticos, (c) fichas de caracterización con fotos cuando se tomen, (d) una matriz de priorización con advertencias de datos faltantes, (e) un informe técnico en PDF y (f) una sesión de presentación de resultados. Lo que **no** hacemos: recolectar, transportar, tratar, valorizar ni disponer residuos, ni certificar instrumentos ambientales.» *Recortar:* nombrar solo base, mapas e informe, y la frase «no limpiamos».

**3. El problema en Ilo y quiénes lo usan (45 s).** Señalar en la lámina 02 (imagen Sentinel-2) los tres distritos y el punto de la zona piloto. «En Ilo hay acumulaciones en zonas urbanas y periurbanas, eriazos, vías, quebradas, riberas y cerca del litoral; deterioran el paisaje, afectan el suelo y generan riesgos sanitarios, sobre todo cuando reaparecen después de la limpieza. Nuestros clientes directos son las tres municipalidades: la Provincial de Ilo y las distritales de Pacocha y El Algarrobal, en sus áreas de gestión ambiental, limpieza pública, fiscalización y planificación. También empresas, instituciones educativas, ONG, juntas vecinales y consultoras. Los beneficiarios indirectos son los vecinos y los ecosistemas urbanos y costeros, **siempre que la autoridad actúe**: el mapa solo no elimina residuos.» *Recortar:* los clientes secundarios.

**4. El piloto: 64 observaciones (1 min).** Señalar la lámina 01 (formato UNAM con rótulo): cada punto verde es una observación sobre las calles y edificaciones reales de Ilo; a la derecha, la ubicación en el Perú y en Moquegua. «Probamos el flujo con un formulario de Survey123 el 16 de diciembre de 2026: 64 registros, todos con coordenadas. Las coordenadas venían en grados; las interpretamos como longitud y latitud WGS 84 y las pasamos a UTM 19 Sur. Los puntos caben en un rectángulo de 332,52 por 283,15 metros, unas 9,4 hectáreas; ojo, ese rectángulo **no es el área contaminada**, solo encierra los puntos. Y hablamos de **observaciones, no de botaderos**: el formulario no tenía un código de sitio ni polígonos, así que dos filas podrían ser la misma acumulación.» *Recortar:* nunca la frase «observaciones, no botaderos». Si preguntan por el sistema de coordenadas: la interpretación está [SIN VERIFICAR] hasta revisar los metadatos de Survey123.

**5. Resultados del piloto (1 min).** Recorrer los 4 gráficos en sentido horario. «Tipo de residuo: 49 registros como ‘residuos mixtos’ —la etiqueta salió cortada en la exportación y no la completamos— y 15 domiciliarios. Nivel de acumulación: bajo 35, medio 21, alto 7 y uno sin dato. Superficie: 50 menores de 1 m² y 14 entre 3 y 5 m²; son clases aproximadas, no mediciones. Entorno: 38 junto a locales comerciales o puestos, 15 en eriazos o vías y 11 junto a viviendas. Que 38 estén cerca de comercios **no prueba** que los comercios generen el residuo. Conclusión: el piloto demuestra que sabemos capturar y procesar datos; **no** es una línea base provincial ni valida la demanda.» *Recortar:* decir solo «la mayoría: residuos mixtos, acumulación baja, menos de 1 m² y cerca de comercios».
→ *Transición:* «Ya vieron qué hacemos y qué encontramos en campo. Ahora Melida les explica por qué tiene sentido como negocio y qué necesitamos para operar legalmente.»

> **Si el profesor te pregunta… (Daniel)**
> 1. **¿Por qué no ofrecen también la limpieza?** Porque la limpieza, el transporte y la disposición son competencia de las municipalidades o de los titulares (D. Leg. 1278). Nosotros damos la información para que prioricen; prometer limpieza o «reducción de contaminación» sería prometer algo que no controlamos ni medimos.
> 2. **¿Por qué dicen 64 observaciones y no 64 botaderos?** Las 64 coordenadas y los 64 GlobalID son distintos, pero el formulario no tiene identificador de sitio ni polígonos: no se puede confirmar que cada fila sea una acumulación independiente.
> 3. **¿El rectángulo de 332 × 283 m es el área afectada?** No. Es la caja que encierra los puntos (≈ 0,094 km²). El área real exige polígonos trazados en campo; la superficie de la ficha es una clase aproximada.
> 4. **¿Quién hizo el levantamiento?** El usuario «NiltonRojasB» figura como creador/editor en 30 registros y 34 están vacíos; por eso no atribuimos los registros a una sola persona. La hora exportada (03:40–04:28) no trae zona horaria. [SIN VERIFICAR: si es hora local o UTC]

### PARTE II – Melida Chambilla: Justificación y estrategia

**6. Oportunidad y propuesta de valor (50 s).** «Nuestra oportunidad es un **producto intermedio**: más que una inspección visual suelta, menos que un levantamiento topográfico; un inventario ambiental con coordenadas, categorías, entorno, mapas y prioridades. En la avenida Pedro Huilca Tecse vimos negocios de planos, ploteo y fotogrametría, pero no un proveedor especializado en botaderos; fue una búsqueda exploratoria, no prueba que no haya competidores. Propuesta de valor: ‘información espacial local, verificable y actualizable para que el cliente sepa dónde se concentran las acumulaciones y organice sus intervenciones con criterios claros’. Tres niveles de oferta: diagnóstico inicial (puntos, base y mapas), diagnóstico ampliado (polígonos, distancias y verificación) y actualización (¿el punto sigue, fue atendido o reapareció?).» *Recortar:* la anécdota de Pedro Huilca Tecse.

**7. FODA y estrategias (50 s).** «Fortalezas: conocimientos de SIG y gestión ambiental, cuatro integrantes que conocen Ilo, el piloto de 64 registros y QGIS/QField. Debilidades: demanda y tarifa no validadas, faltan volumen, precisión, distancias y polígonos, poca experiencia en contratación pública, dependencia de alquileres. Oportunidades: necesidad de información territorial, el Geoportal municipal, alianzas con universidad, ONG y empresas, y monitoreo de puntos recurrentes. Amenazas: demoras presupuestarias, competidores indirectos en topografía y fotogrametría, riesgos de campo y cambios de normas o herramientas. Estrategias: **FO**, usar el piloto como demostración; **DO**, completar la ficha y capacitarnos; **FA**, diferenciarnos por especialización y seguimiento, aliándonos con topógrafos si se necesita más precisión; **DA**, no prometer plazos ni exactitudes que no podemos cumplir y guardar liquidez.» *Recortar:* leer solo una idea por cuadrante y las 4 estrategias.

**8. Riesgos y seguridad en campo (50 s).** «La matriz tiene seis riesgos: demora de contratos públicos, accidentes en campo, datos incompletos, pérdida o filtración de información, desviación de costos y confusión sobre el alcance regulatorio; cada uno con prevención e indicador. En campo: IPERC y un ATS antes de cada salida, trabajo de día y en parejas, ruta comunicada y EPP: chaleco, calzado antideslizante, guantes, lentes y respirador si hay polvo; el EPP lo paga la empresa, como exige la Ley 29783, y con menos de 20 trabajadores elegimos un supervisor de seguridad. Regla de oro: **no tocamos residuos**; ante jeringas, químicos, humo o animales peligrosos, registramos a distancia, nos retiramos y avisamos. Y por la Ley 29733 de datos personales no fotografiamos rostros ni placas.» *Recortar:* la lista de EPP.

**9. Formalización paso a paso (1 min 10 s).** Seguir la flecha. «Paso 1, **SUNARP**: comparar S.A.C.S. y S.A.C. La S.A.C.S. es digital, sin notario, para 2 a 20 accionistas personas naturales, pero todos necesitan firma digital o DNIe; si no, S.A.C. La E.I.R.L. no sirve porque es de un solo titular. Paso 2, **RUC** en SUNAT con el CIIU del servicio real. Paso 3, régimen: **no el RER**, porque SUNAT excluye la ingeniería y la consultoría técnica; evaluamos el **Régimen MYPE Tributario**, con pagos a cuenta de 1 % si los ingresos no pasan de 300 UIT; el Nuevo RUS no sirve porque no da facturas. Paso 4, **comprobantes electrónicos** desde la inscripción, e **IGV de 18 %**: cada cotización debe decir si los S/ 1 400 incluyen IGV. Paso 5, para venderle a una municipalidad: **RNP como proveedor de servicios** ante el OECE, según la Ley 32069; la excepción es para contratos de hasta una UIT. Y **no** necesitamos el RNCA, porque no elaboramos estudios del SEIA.» *Recortar:* el detalle de tasas del RMT.
→ *Transición:* «Ya estamos formalizados en el papel. Pero ¿alguien lo compraría y cómo lo haríamos? Eso lo explica Celene.»

> **Si el profesor te pregunta… (Melida Chambilla)**
> 1. **¿Por qué no se acogen al RER, que es más simple?** Porque SUNAT excluye del RER las actividades de arquitectura, ingeniería y consultoría técnica conexa, y nuestro servicio es consultoría técnica SIG/ambiental. Se evalúa el RMT, confirmando el CIIU con SUNAT o un contador.
> 2. **¿Necesitan inscribirse en el RNCA del Senace?** No para el servicio inicial: el RNCA es para elaborar estudios del SEIA que buscan certificación ambiental. Si algún día hacemos EIA o similares, debemos inscribirnos o aliarnos con una consultora habilitada (y hoy no tenemos el equipo mínimo de seis especialistas por subsector).
> 3. **¿Cuándo es obligatorio el RNP?** Como regla, para ser proveedor del Estado. En contratos menores, el RNP vigente se exige para montos de más de una UIT y hasta ocho UIT; para montos de hasta una UIT se accede con Clave SOL (excepción).
> 4. **¿Qué pasa si encuentran residuos peligrosos?** No los tocamos ni clasificamos: registramos a distancia, nos retiramos y avisamos al responsable competente. El EPP no autoriza a entrar en zonas con humo, taludes inestables o animales agresivos.

### PARTE III – Celene Ripas: Mercado y estudio técnico

**10. Mercado: segmentos y validación pendiente (45 s).** «Segmento principal: las áreas ambientales, de limpieza pública y fiscalización de las tres municipalidades; necesitan inventariar puntos, programar rutas, priorizar zonas y sustentar presupuestos. Secundarios: industrias, operadores logísticos, administradores de predios, colegios, ONG, juntas vecinales y consultoras. Siendo honestos: **la demanda no está validada**; el piloto no incluyó encuestas a clientes. Plan: entrevistar a los 3 municipios y al menos a 5 organizaciones, mostrar un prototipo y conseguir como mínimo 3 evidencias de interés: solicitudes de cotización, reuniones documentadas o cartas de intención. Comercialización: producto por zona; precio S/ 1 400; plaza directa en Ilo con entrega digital; promoción con prototipo, brochure y redes, sin exponer personas.» *Recortar:* la mezcla comercial (4P).

**11. Competencia y sustitutos (1 min).** «Comparamos por alcance, no solo por precio. Geonova publica en su web precios **desde** S/ 800 (urbano básico) hasta **desde** S/ 4 000 (rústico Pro), pero es topografía predial en Lima. Norte Urbano, S/ 2 200 a 3 500 por hasta una hectárea, dato del borrador sin verificar. Fotogrametría en Ilo, S/ 1 500 a 3 000 para 5 a 20 hectáreas, y CSG, S/ 800 a 1 500, son estimaciones nuestras sin cotización. Nosotros: S/ 1 400 por zona de hasta 20 observaciones, más S/ 50 por punto adicional y S/ 350 por actualización. **No son servicios equivalentes**: ellos delimitan predios y hacen planos; nosotros caracterizamos residuos y priorizamos. Por eso no podemos decir ‘somos más baratos’.» *Recortar:* la tesis de la UPN y Plotter Cad. [SIN VERIFICAR: Norte Urbano, CSG, fotogrametría Ilo y Plotter Cad son estimaciones sin cotización; Geonova es precio web «desde», consultado el 16/12/2026, no una cotización.]

**12. El servicio en 5 etapas (50 s).** Señalar cada etapa del flujo. «Uno, **planificación**: reunión con el cliente, área, alcance, rutas, permisos, riesgos; producto: plan de trabajo y mapa de cobertura. Dos, **campo**: registrar cada observación con Survey123 o QField, fotos autorizadas y precisión; producto: registros con ID de sitio y visita. Tres, **control de datos**: depurar faltantes, duplicados y transformar el sistema de coordenadas; producto: base validada y bitácora. Cuatro, **análisis SIG**: áreas y distancias si hay datos, matriz de criticidad y mapas. Cinco, **entrega y seguimiento**: presentación, acta de conformidad y cronograma de actualización. Validar y respaldar se hace en todas las etapas.» *Recortar:* las herramientas de cada etapa.

**13. Matriz de criticidad y control de calidad (1 min 10 s).** «Para priorizar proponemos un índice de 0 a 100 con cinco criterios: volumen 25 %, tipo de residuo 20 %, superficie 20 %, cercanía a receptores sensibles —viviendas, río Osmore, litoral— 25 %, y afectación visible 10 %. Cada criterio se califica de 1 a 5; puntaje = suma de (puntaje ÷ 5 × peso). Bandas: alta 70–100, media 40–69, baja 0–39. Importante: es **una propuesta**, **no se aplicó a los 64** porque faltan volumen y distancias; un registro sin datos queda como ‘criticidad no calculable’. Calidad: un segundo integrante revisa el 100 % de los campos críticos y se reverifica en campo al menos el 10 %: con 64, son **7 observaciones**. El objetivo de exactitud es ±5 m, pero **no está verificado** porque el Excel no trae precisión ni HDOP. Todo se trabaja en EPSG:32719, UTM 19 Sur.» *Recortar:* la fórmula del puntaje.
→ *Transición:* «Sabemos a quién venderle y cómo producirlo. Ahora la pregunta clave: ¿da plata? Diego les muestra los números.»

> **Si el profesor te pregunta… (Celene Ripas)**
> 1. **¿Son más baratos que la competencia?** No se puede afirmar: los servicios no son equivalentes (topografía predial vs. diagnóstico ambiental) y la mayoría de precios locales son estimaciones sin cotización. Nos diferenciamos por alcance: residuos, base editable, priorización y seguimiento.
> 2. **¿Cómo saben que hay demanda?** Todavía no lo sabemos: no hay entrevistas, cartas de intención ni cotizaciones. La meta es entrevistar a los 3 municipios y 5 organizaciones y obtener 3 evidencias de interés.
> 3. **¿Por qué no aplicaron la matriz a los 64 registros?** Porque faltan volumen, distancias medidas y niveles graduados de afectación; poner puntaje sin esos datos sería inventar.
> 4. **¿Por qué 7 puntos de reverificación?** Es el 10 % de 64 = 6,4, redondeado hacia arriba; repartidos entre categorías, sectores y condiciones de señal.

### PARTE IV – Diego Zuni: Evaluación económica y viabilidad

**14. Inversión inicial y aportes (45 s).** «La inversión inicial es S/ 1 625: S/ 200 de capital inmovilizado (un disco duro de 1 TB; laptops y GPS se alquilan y los celulares son nuestros), S/ 1 075 de capital de trabajo (4 kits de EPP S/ 320, costos del piloto S/ 280 y el primer mes de fijos en efectivo S/ 475) y S/ 350 de formalización, brochure e imprevistos. Cada integrante aporta S/ 410: 4 × 410 = S/ 1 640, y quedan S/ 15 de reserva. Sin crédito bancario. El aporte no define el porcentaje de acciones: eso va en el estatuto.» *Recortar:* el desglose del capital de trabajo.

**15. Precio, costos y punto de equilibrio (1 min 10 s).** «Precio: S/ 1 400 por zona de hasta 20 observaciones, **más IGV**. Costo variable: S/ 880 = 12 jornadas a S/ 50 (S/ 600; nuestras horas **no son gratis**) + transporte 120 + impresión 100 + útiles y EPP 60. Margen de contribución: 1 400 − 880 = **S/ 520**, el 37,1 %. Costos fijos: S/ 481 al mes (laptops 240, GPS 100, internet 50, publicidad 50, mantenimiento 20, útiles 15 y depreciación 6). Punto de equilibrio: 481 ÷ 520 = **0,925 servicios al mes**, unos S/ 1 295 de ventas. Como no se vende 0,925 de servicio, el mínimo práctico es **un servicio al mes**. El precio salió de costo variable más fijos asignados en un escenario de dos servicios (880 + 240 = 1 120) con un recargo de 25 %.» *Recortar:* el desglose de los fijos.

**16. Sensibilidad y proyección (1 min).** «Con 1, 2 y 3 servicios al mes el resultado es S/ 39, S/ 559 y S/ 1 079 alquilando laptops; con laptops propias sube a S/ 279, 799 y 1 319, pero ese escenario no incluye el costo de comprarlas. Proyección de flujo operativo: año 1, S/ 620 (12 mapeos, 4 actualizaciones y un piloto sin cobro); año 2, S/ 4 380; año 3, S/ 7 860; son escenarios, no ventas aseguradas, y no incluyen la inversión ni impuestos. Y el riesgo más importante: si los S/ 1 400 se entienden **con IGV incluido**, el ingreso neto baja a S/ 1 186,44 y el resultado del mes con un servicio cae a **−S/ 174,56**. Por eso toda cotización debe decir ‘más IGV’.» *Recortar:* la columna de laptops propias.

**17. Viabilidad y conclusiones (1 min).** «Técnica: **favorable en fase piloto**; tenemos un flujo reproducible con QGIS, pero falta confirmar el sistema de coordenadas y la precisión. Comercial: **condicionada**, no hay clientes validados. Económica: **condicionada**, débil a moderada; un solo servicio deja apenas S/ 39. Juicio final: **viabilidad condicionada** a cuatro condiciones: (a) corregir y validar el instrumento de campo y la calidad espacial; (b) confirmar demanda, precio y periodicidad con clientes reales; (c) formalizar, elegir régimen tributario y habilitar facturación y RNP; y (d) verificar costos de equipos, licencias, seguridad y transporte. El piloto es un avance, no reemplaza estas condiciones.» *Recortar:* nunca las 4 condiciones.
→ *Transición:* «Para cerrar, un video de 30 segundos que resume cómo trabajamos.»

> **Si el profesor te pregunta… (Diego Zuni)**
> 1. **¿Qué pasa si la municipalidad paga S/ 1 400 con IGV incluido?** El ingreso neto sería S/ 1 186,44 (IGV S/ 213,56); el margen de S/ 520 ya no vale y el mes con un servicio daría −S/ 174,56. Por eso cotizamos S/ 1 400 + IGV = S/ 1 652.
> 2. **¿Los S/ 620 del año 1 son ganancia?** No. Es saldo operativo en efectivo, sin inversión inicial, IGV ni impuesto a la renta; después de S/ 67 de depreciación queda un resultado contable de S/ 553, antes de impuestos.
> 3. **¿Por qué no compran laptops si ahorran S/ 240 al mes?** Porque el ahorro es teórico: falta sumar el precio de compra, mantenimiento, reemplazo y vida útil. Hay que comparar antes de comprar.
> 4. **¿Cuánto tienen al cierre del primer trimestre?** Mes 1: −755 (piloto gratis); mes 2: +45; mes 3: +565. El acumulado operativo es **−S/ 145**; los S/ 565 son solo del mes 3.

### Cierre

**18. Video «¿Cómo trabaja GeoBotaderos Ilo?» (30 s).** «Un repaso de 30 segundos de las cinco etapas del servicio.» Darle clic y dejarlo correr sin hablar encima (en el PDF solo se ve la imagen fija: llevar también el .mp4). *Recortar:* es lo primero que se quita.

**19. Balotario – preguntas (30 s).** «Dejamos cinco preguntas tipo examen que resumen el informe; pueden intentar responderlas antes de la siguiente diapositiva.» Leer solo los enunciados.

**20. Balotario – respuestas (1 min).** Leer la respuesta de una línea de cada pregunta (ver «Balotario» abajo). *Recortar:* responder solo la 2 (observaciones) y la 3 (margen y punto de equilibrio).

**21–22. Referencias y 23. Créditos de mapas y fotos (10 s).** Mostrarlas, no leerlas: «Las fuentes están en APA 7, son las mismas del informe, y lo que es estimación está marcado.»

### Plan de 12 minutos (qué recortar)
- **Pasar sin hablar:** video (18), referencias.
- **Solo una frase:** 3, 7, 8, 10, 12, 14.
- **Nunca recortar:** 2 (qué vendemos y qué no), 4 (observaciones, no botaderos), 9 (no RER; RMT y RNP), 15 (margen y punto de equilibrio), 17 (viabilidad condicionada).

---

## (e) Preguntas probables del profesor (generales, con respuesta corta)

1. **¿Cuál es el producto exactamente?** Un diagnóstico por zona de hasta 20 observaciones: fichas, base geográfica (GeoPackage), mapas de ubicación y temáticos, matriz de priorización, informe en PDF y exposición. S/ 1 400 + IGV.
2. **¿Por qué el piloto no sirve como línea base de Ilo?** Es un solo día, en un rectángulo de ≈ 0,094 km², sin precisión GNSS, volumen, polígonos ni fotos asociadas. Demuestra el flujo, no el estado de la provincia.
3. **¿Qué le falta al formulario (versión 2)?** Etiquetas completas (sin truncar), campos obligatorios, id_sitio, id_visita, precisión horizontal, método GPS, volumen estimado, distancia calculada, fotos codificadas y la opción «No se pudo determinar».
4. **¿Se puede deducir el volumen del nivel bajo/medio/alto?** No. El volumen debe medirse con un método reproducible (dimensiones o clases volumétricas definidas).
5. **¿Por qué trabajan en UTM 19 Sur?** Porque es la proyección de la zona de Ilo y permite medir en metros; se conserva el registro original y se documenta cada transformación.
6. **¿Cómo calcularon el precio?** Costo variable S/ 880 + fijos asignados ≈ S/ 240 (481 ÷ 2 servicios) = S/ 1 120, con recargo de 25 % = S/ 1 400. Falta validarlo con clientes y cotizaciones.
7. **¿Cuánto deja una actualización?** Precio S/ 350 − costo S/ 260 (4 jornadas 200 + transporte 40 + impresión 20) = S/ 90 de contribución.
8. **¿Qué impacto ambiental tiene el proyecto?** Indirecto: mejora la información para que la autoridad priorice y monitoree. No atribuimos porcentajes de reducción de residuos ni de contaminación.
9. **¿Qué indicadores usarán?** Observaciones registradas (64), sitios únicos (no calculable aún), registros completos (63/64 en nivel y afectación), puntos dentro de ±5 m (no verificable aún), puntos atendidos y puntos que reaparecen.
10. **¿Hay estacionalidad en la demanda?** Es una hipótesis del grupo: menos demanda en enero–marzo y diciembre (año fiscal y cierre presupuestal), más entre abril y noviembre. [SIN VERIFICAR: debe contrastarse con calendarios de contratación y entrevistas.]
11. **¿Qué es lo siguiente que harían?** Una segunda campaña controlada con el formulario corregido, reverificar 7 puntos, registrar tiempos y costos reales y presentar un prototipo a las municipalidades.
12. **¿Necesitan licencia de funcionamiento?** No se presupuestó porque no hay local propio; si se abre oficina o almacén, se consulta giro, zonificación, licencia e ITSE con la municipalidad.

---

## (f) Qué memorizar

**El piloto (Daniel):** 16/12/2026 · **64 observaciones** · 49 mixtos / 15 domiciliarios · bajo 35 / medio 21 / alto 7 / sin dato 1 · < 1 m² 50 / 3–5 m² 14 · comercios 38 / eriazos-vías 15 / viviendas 11 · afectación «visual y del suelo» 63 + 1 sin dato · rectángulo **332,52 × 283,15 m** (≈ 0,094 km²) · EPSG:4326 → **EPSG:32719**.

**Estrategia y legal (Melida Chambilla):** 3 niveles de oferta · FODA → FO/DO/FA/DA · IPERC + ATS + EPP · Ley 29783 (SST) · Ley 29733 (datos) · **SUNARP (S.A.C.S. o S.A.C.) → RUC → RMT (no RER) → comprobantes + IGV 18 % → RNP (OECE, Ley 32069)** · no RNCA.

**Mercado y técnica (Celene Ripas):** 3 municipios + 5 organizaciones → 3 evidencias de interés · Geonova desde S/ 800 / desde S/ 4 000 · Norte Urbano 2 200–3 500 · fotogrametría Ilo 1 500–3 000 · CSG 800–1 500 · nosotros **S/ 1 400** (+ S/ 50/punto, S/ 350 actualización) · 5 etapas · pesos **25/20/20/25/10** · bandas **70–100 / 40–69 / 0–39** · reverificar **7** · objetivo **±5 m** (no verificado).

**Números (Diego Zuni):** inversión **1 625 = 200 + 1 075 + 350** · aportes **4 × 410 = 1 640** (reserva 15) · **1 400 − 880 = 520 (37,1 %)** · fijos **481** (475 efectivo) · PE **0,925** servicios ≈ **S/ 1 295** · 1/2/3 servicios → **39 / 559 / 1 079** (laptops propias 279 / 799 / 1 319) · años 1–3 → **620 / 4 380 / 7 860** · con IGV incluido → **−174,56** · trimestre: −755 / +45 / +565 → acumulado **−145**.

**Veredicto:** técnica preliminar favorable; comercial y económica condicionadas; condiciones **(a) instrumento y calidad, (b) demanda y precio, (c) formalización y RNP, (d) costos reales**.

---

## Balotario: 5 preguntas para el examen

(Son las de las diapositivas 19 y 20. La respuesta modelo va primero en una línea y luego ampliada.)

**1) ¿Qué vende GeoBotaderos Ilo y qué NO incluye su servicio?**
*Respuesta modelo:* Vende información: un inventario georreferenciado y un diagnóstico SIG de acumulaciones informales de residuos; no incluye recolección, transporte, tratamiento, valorización ni disposición final de residuos, ni la certificación de instrumentos ambientales.
*Ampliación:* Los entregables estándar son (a) base de datos geográfica editable, (b) mapa de ubicación y mapas temáticos, (c) fichas de caracterización con evidencia fotográfica cuando se haya capturado, (d) matriz de priorización con advertencias sobre datos faltantes, (e) informe técnico en PDF y (f) sesión de presentación de resultados. Se cobra S/ 1 400 + IGV por zona de hasta 20 observaciones. Tampoco reemplaza el inventario oficial de áreas degradadas ni las competencias municipales del D. Leg. 1278, ni es un estudio del SEIA (no requiere RNCA).

**2) ¿Por qué el informe habla de «64 observaciones» y no de «64 botaderos»?**
*Respuesta modelo:* Porque el formulario de Survey123 no tiene identificador de sitio ni polígonos: las 64 filas tienen coordenadas y GlobalID distintos, pero no se puede confirmar que cada una sea una acumulación independiente.
*Ampliación:* Varias coordenadas cercanas podrían pertenecer a un mismo botadero. Tampoco hay precisión GNSS/HDOP, volumen ni fotos asociadas. Por eso la versión 2 de la ficha añade `id_sitio` e `id_visita`; el indicador «sitios únicos confirmados» queda como «no calculable» hasta tenerlos. Igualmente, el rectángulo de 332,52 × 283,15 m solo encierra los puntos: no es el área afectada.

**3) Calcule el margen de contribución y el punto de equilibrio mensual del servicio.**
*Respuesta modelo:* Margen = 1 400 − 880 = S/ 520 por servicio (37,1 %); punto de equilibrio = 481 ÷ 520 = 0,925 servicios/mes ≈ S/ 1 295 de ventas; en la práctica, 1 servicio al mes.
*Ampliación:* Costo variable S/ 880 = 12 jornadas × S/ 50 (600) + transporte 120 + impresión 100 + útiles/EPP 60. Fijos contables S/ 481 = laptops 240 + GPS 100 + internet 50 + publicidad 50 + mantenimiento 20 + útiles 15 + depreciación del disco 6 (S/ 475 en efectivo). Con 1 servicio el resultado es S/ 39; con 2, S/ 559; con 3, S/ 1 079. Con laptops propias el PE bajaría a 241 ÷ 520 = 0,463, sin contar la compra. Supuesto clave: el precio es **antes de IGV**; si lo incluyera, el resultado del mes con un servicio sería −S/ 174,56.

**4) ¿Puede GeoBotaderos Ilo acogerse al RER? ¿Qué régimen y qué registros necesita para venderle a una municipalidad?**
*Respuesta modelo:* No debe asumirse el RER, porque SUNAT excluye la ingeniería y la consultoría técnica; corresponde evaluar el Régimen MYPE Tributario y contar con constitución en SUNARP (S.A.C.S. o S.A.C.), RUC activo y habido, comprobantes electrónicos y RNP como proveedor de servicios (OECE).
*Ampliación:* RMT: ingresos netos anuales ≤ 1 700 UIT; pagos a cuenta de 1 % si no superan 300 UIT; escala anual 10 % hasta 15 UIT de renta neta y 29,5 % por el exceso. El Nuevo RUS no sirve (solo boletas, sin crédito fiscal). El CIIU debe ser el del servicio real (confirmar con SUNAT o un contador). La contratación pública se rige por la Ley 32069 y su Reglamento (D. S. 009-2025-EF); el RNP se exige en contratos menores de más de 1 UIT hasta 8 UIT, con excepción para montos ≤ 1 UIT. No se requiere RNCA mientras no se elaboren estudios del SEIA. Además: cotizar indicando si incluye IGV (18 %).

**5) ¿Es viable GeoBotaderos Ilo? Dé el juicio final y sus condiciones.**
*Respuesta modelo:* Es de viabilidad condicionada: técnica preliminar favorable; comercial y económica condicionadas a (a) validar el instrumento de campo y la calidad espacial, (b) confirmar demanda, precio y periodicidad con clientes reales, (c) formalizar, elegir régimen y habilitar facturación/RNP y (d) verificar costos de equipos, licencias, seguridad y transporte.
*Ampliación:* A favor: flujo reproducible con QGIS, piloto de 64 registros, inversión baja (S/ 1 625 cubierta por 4 × S/ 410), margen de S/ 520 y PE de 0,925 servicios. En contra: demanda sin validar (sin entrevistas, cartas ni cotizaciones), un solo servicio deja apenas S/ 39, la proyección (S/ 620 el año 1) excluye inversión, impuestos, licencias y RNP, y el resultado depende de que el precio sea más IGV. El piloto es un avance, no sustituye esas condiciones.

---

## Avisos para el grupo (revisar antes de exponer)

1. **Flujo del trimestre:** el texto del informe (3.3.7) dice «saldo acumulado de S/ 565 en el Mes 3», pero la nota de la Tabla 16 y el párrafo siguiente dicen que el **acumulado es −S/ 145** y que S/ 565 es solo el saldo del Mes 3. Decir siempre **−S/ 145 acumulado**; conviene corregir esa frase del informe.
2. **«Geonova S/ 800–4 000»:** no es un rango con máximo de S/ 4 000; son precios **«desde»** (urbano básico desde S/ 800 … rústico Pro desde S/ 4 000). Decirlo así en la diapositiva 11.
3. **«−S/ 174,56 por servicio»:** según el informe es el **resultado mensual con un servicio** (1 186,44 − 880 − 481), no la pérdida de cada servicio; la contribución por servicio con IGV incluido seguiría siendo positiva (≈ S/ 306,44). Decir «el mes con un servicio daría −S/ 174,56».
4. **Hora del piloto:** 03:40–04:28 del 16/12/2026, sin zona horaria. Leída como hora local chocaría con la regla de «trabajo diurno»; podría ser UTC. [SIN VERIFICAR] No afirmar la hora del levantamiento.
5. **Bandas de criticidad:** con escala 1–5 en todos los criterios, el puntaje mínimo posible es 20 (no 0); la banda baja «0–39» en la práctica es 20–39. No cambia nada del informe, pero puede salir como pregunta.
6. **No sumar inversión y flujo:** el capital de trabajo (S/ 1 075) ya incluye el primer mes de fijos (475) y el piloto (280), que también aparecen en el flujo del Mes 1 y del Año 1. No decir «tendremos 1 625 + 620».
7. **RNP y monto:** un servicio de S/ 1 400 (S/ 1 652 con IGV) podría caer en la excepción de ≤ 1 UIT, pero el informe no da el valor de la UIT; decir «según el monto del contrato».
8. **Superficie:** solo aparecen las clases «< 1 m²» y «3–5 m²»; el informe no dice si el formulario tenía una clase 1–3 m². No inventarla.
9. **Imagen satelital de la diap. 4:** no viene del informe (es fondo del mapa del deck); su crédito va en la diapositiva de créditos.

---

## (g) Fuentes (APA 7)

**Criterio.** La fuente única de los datos es el informe del grupo (leído completo para esta guía). Las demás referencias son las del propio informe, copiadas tal como figuran; **no se reabrieron en esta sesión** (verificado = no).

- Chambilla Vizcarra, M. M., Pinto Sotomayor, D. P., Ripas Lanza, C. S., y Zuni Tarqui, D. L. (2026). *GeoBotaderos Ilo: mapeo SIG de botaderos informales. Informe técnico y de factibilidad con resultados piloto de Survey123* [Informe de curso, Emprendimiento Empresarial]. Universidad Nacional de Moquegua.
- Congreso de la República. (2011). *Ley N.º 29783, Ley de Seguridad y Salud en el Trabajo*. https://www.sat.gob.pe/transparenciav2/Normas/descargar/Ley_29783.pdf
- Geonova Perú. (s. f.). *¿Cuánto cuesta un levantamiento topográfico en Perú?* https://geonovaperu.com/precio-de-levantamiento-topografico/
- Ministerio de Economía y Finanzas. (2025, 22 de enero). *Decreto Supremo N.º 009-2025-EF, que aprueba el Reglamento de la Ley N.º 32069, Ley General de Contrataciones Públicas*. https://mef.gob.pe/es/por-instrumento/decreto-supremo/34044-decreto-supremo-n-009-2025-ef/file
- Ministerio de Justicia y Derechos Humanos. (2024). *Decreto Supremo N.º 016-2024-JUS, que aprueba el Reglamento de la Ley N.º 29733, Ley de Protección de Datos Personales*. https://www.gob.pe/institucion/anpd/normas-legales/6554453-16-2024-jus
- Ministerio del Ambiente. (2017a). *Decreto Legislativo N.º 1278, Decreto Legislativo que aprueba la Ley de Gestión Integral de Residuos Sólidos*. https://www.gob.pe/es/institucion/minam/normas-legales/3610-1278
- Ministerio del Ambiente. (2017b). *Decreto Supremo N.º 014-2017-MINAM, que aprueba el Reglamento del Decreto Legislativo N.º 1278*. https://www.minam.gob.pe/disposiciones/decreto-supremo-n-014-2017-minam/
- Municipalidad Provincial de Ilo. (s. f.). *Consultar información geográfica de la provincia de Ilo: Geoportal Ilo*. Plataforma Digital Única del Estado Peruano. https://www.gob.pe/23300-consultar-informacion-geografica-de-la-provincia-de-ilo-geoportal-ilo
- Organismo Especializado para las Contrataciones Públicas Eficientes. (s. f.-a). *Gestionar contratos menores o iguales a 8 UIT*. Plataforma Digital Única del Estado Peruano. https://www.gob.pe/70088-gestionar-contrataciones-menores-o-iguales-a-8-uit-marcha-blanca
- Organismo Especializado para las Contrataciones Públicas Eficientes. (s. f.-b). *Inscribirme en el Registro Nacional de Proveedores (RNP) como proveedor de servicios*. Plataforma Digital Única del Estado Peruano. https://www.gob.pe/22007-registro-nacional-de-proveedores-rnp-nisqapi-qillqachikunayki-como-proveedor-de-servicios
- Presidencia del Consejo de Ministros. (s. f.). *Obtener licencia de funcionamiento para negocios de riesgo bajo o medio*. Plataforma Digital Única del Estado Peruano. https://www.gob.pe/20844-obtener-licencia-de-funcionamiento-para-negocios-de-riesgo-bajo-o-medio
- Servicio Nacional de Certificación Ambiental para las Inversiones Sostenibles. (2026, 10 de agosto). *Inscribirte en el Registro Nacional de Consultoras Ambientales (RNCA)*. Plataforma Digital Única del Estado Peruano. https://www.gob.pe/es/10768-inscribirte-en-el-registro-nacional-de-consultoras-ambientales-rnca
- Superintendencia Nacional de Aduanas y de Administración Tributaria. (s. f.-a). *Inscríbete en el RUC*. https://centrovirtual.sunat.gob.pe/tramites/inscribete-ruc
- Superintendencia Nacional de Aduanas y de Administración Tributaria. (s. f.-b). *Régimen Especial de Renta (RER)*. https://emprender.sunat.gob.pe/ruc/regimenes-tributarios-mype/regimen-especial-renta-rer
- Superintendencia Nacional de Aduanas y de Administración Tributaria. (s. f.-c). *Régimen MYPE Tributario*. https://emprender.sunat.gob.pe/ruc/regimenes-tributarios-mype/regimen-mype-tributario
- Superintendencia Nacional de Aduanas y de Administración Tributaria. (2026, 1 de junio). *¿Quiénes están obligados a emitir comprobantes de pago electrónicos?* https://cpe.sunat.gob.pe/informacion_general/obligados_cpe
- Superintendencia Nacional de los Registros Públicos. (s. f.-a). *Constituir tu empresa a través de la Plataforma Sistema de Intermediación Digital (SID-SUNARP)*. Plataforma Digital Única del Estado Peruano. https://www.gob.pe/10580-constituir-tu-empresa-a-traves-de-la-plataforma-sistema-de-intermediacion-digital-sid-sunarp
- Superintendencia Nacional de los Registros Públicos. (2022, 16 de septiembre). *Constituir tu empresa como Sociedad por Acciones Cerradas Simplificadas (SACS)*. Plataforma Digital Única del Estado Peruano. https://www.gob.pe/26692-constituir-tu-empresa-como-sociedad-por-acciones-cerradas-simplificadas-sacs
- Vásquez Castillo, L. M. (2022). *Implementación de drones para la automatización de los recursos topográficos en la planificación de minado en Mina Justa, 2020* [Tesis de licenciatura, Universidad Privada del Norte]. Repositorio Institucional UPN. https://repositorio.upn.edu.pe/backend/api/core/bitstreams/1123a316-f5c3-4337-b8c0-d3aae4967db6/content
