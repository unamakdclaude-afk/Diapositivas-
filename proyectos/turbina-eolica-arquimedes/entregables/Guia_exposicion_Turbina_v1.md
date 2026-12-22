# Guía de exposición y de estudio – Turbina eólica de Arquímedes v1 (16 diapositivas)

Curso: Energías Renovables y Eficiencia Energética (Universidad Nacional de Moquegua, Escuela Profesional de Ingeniería Ambiental, Ilo).
Docente: Vizcarra Silva, Leila Marilyn.
Tema: *Diseño, construcción y evaluación eléctrica de un prototipo de turbina eólica de Arquímedes a escala* (informe final de proyecto propio).
Expositores (reparto propuesto): Belinda Katherin Chalco Cahuaya (Parte I), Maycol Stalim Caxi Arcata (Parte II), Daniel Paul Pinto Sotomayor (Parte III), Yordan Edy Ccama Choquegonza (Parte IV) y Nayely Mayumi Perez Quispe (Parte V).
Fuente única de datos: el informe del grupo (`material-de-apoyo/Informe_final_turbina_Arquimedes.docx`, texto en `notas/informe_texto.txt`). No se añadieron cifras ni fuentes externas.
Actualizada: 22 de diciembre de 2026.

> **Cómo usar esta guía.** Léela en este orden: (a) la idea central, (b) el glosario, (c) el reparto (quién dice qué),
> (d) qué decir en tu parte, el bloque «Si el profesor te pregunta…» de tu parte, (e) las preguntas generales, (f) qué memorizar y el balotario.
> Lo marcado **[SUPUESTO]** es un valor que el propio informe supone o toma de referencia (no se midió): dilo como «suponiendo…» o «con un valor de referencia…», nunca como medición.
> Lo marcado **[SIN VERIFICAR]** es algo que el informe deja pendiente de comprobar.
> Por ser la exposición de un **informe propio**, el deck **no lleva balotario ni diapositiva de créditos**: cierra con video y referencias. El balotario está solo aquí.

---

## (a) Idea central y mapa del tema (5 líneas)

1. **Qué hicimos:** una turbina eólica de Arquímedes a escala (rotor de **3 semicírculos de 18 cm de radio**) con material mayormente reciclado y **2 motores DC de juguete de 1,5 V en serie**, para intentar encender los LED de una maqueta urbana.
2. **Qué medimos:** **0,4 V DC** en total (una sola medición con multímetro), el **13 %** de los **3,0 V** que necesita un LED blanco: **no enciende**.
3. **Qué esperábamos:** con las pruebas manuales (0,8–1,2 V por motor) la serie debía dar **1,6–2,4 V**; medimos **4 a 6 veces menos**.
4. **Dónde está el problema:** la energía existe (a 5 m/s pasan **7,63 W** por el rotor [SUPUESTO]; incluso a 3 m/s, **1,65 W ≈ 27 veces un LED**), pero falla la **conversión**: poco giro, fricción, acople que patina y posible polaridad opuesta. Los cables no son el problema (**0,0034 V** de caída).
5. **Qué sigue:** plan en **4 etapas** (polaridad y cada motor → eje y acople → multiplicador de velocidad → medir viento, RPM, tensión y corriente con repeticiones) y un protocolo con R = 10 Ω.

Frase salvavidas si te pierdes: **«El viento trae energía de sobra para un LED; lo que nos falta es convertirla: el rotor gira muy despacio para los motores.»**

---

## (b) Glosario (palabras que debes poder explicar en una frase)

| Término | Qué es (en simple) |
| --- | --- |
| **Microgeneración eólica** | Producir electricidad a pequeña escala con el viento: energía cinética → mecánica (giro) → eléctrica. |
| **Turbina de Arquímedes** | Rotor en espiral de **eje horizontal** formado por **tres álabes**; opera a velocidades de punta moderadas. El nuestro: 3 semicírculos de cartulina/cartón de 18 cm de radio. |
| **Rotor / álabe** | Rotor: la parte que gira con el viento. Álabe (aspa): cada una de sus palas. |
| **Eje horizontal / vertical** | Dirección del eje de giro. Horizontal: tripala, multipala, Arquímedes. Vertical: Savonius, Darrieus. |
| **Tripala** | Rotor horizontal de 3 palas: alto rendimiento y altas RPM; necesita orientarse y perfiles precisos. |
| **Multipala** | Rotor horizontal de muchas palas: alto par de arranque y giro lento. |
| **Savonius** | Rotor vertical que funciona por **arrastre**: robusto y de baja eficiencia. |
| **Darrieus** | Rotor vertical que funciona por **sustentación**: arranca con dificultad. |
| **Área de barrido (A)** | Círculo que «barre» el rotor: A = π·R². El nuestro: π·0,18² = **0,1018 m²** [SUPUESTO: radio efectivo = radio de corte]. |
| **Densidad del aire (ρ)** | Masa de aire por m³; se usó **1,2 kg/m³** (aire a nivel del mar). |
| **Potencia del viento** | P = ½·ρ·A·v³: energía por segundo que trae el viento al pasar por A. Depende del **cubo** de la velocidad. |
| **Ley del cubo** | Si v se duplica, P se multiplica por 2³ = **8** (de 3 a 6 m/s: 1,65 W → 13,19 W). |
| **Coeficiente de potencia (Cp)** | Fracción de la potencia del viento que el rotor convierte en potencia mecánica: Cp = P rotor / P viento. |
| **Límite de Betz** | Máximo teórico de Cp: **16/27 ≈ 0,593 (59,3 %)** (Manwell et al., 2009). Ningún rotor lo supera. |
| **Relación de velocidad de punta (λ)** | λ = ω·R / v: cuántas veces más rápido va la punta del álabe que el viento. Referencia de Kim et al. (2014): λ ≈ 2,5. |
| **Velocidad angular (ω) y RPM** | ω en rad/s; RPM = vueltas por minuto. Referencia: 69,4 rad/s ≈ 663 RPM (con λ = 2,5 y v = 5 m/s) [SUPUESTO]. |
| **Torque (τ)** | «Fuerza de giro»: τ = P / ω. Referencia: 0,0275 N·m [SUPUESTO]. |
| **Motor DC como generador** | Si se hace girar su eje, las bobinas se mueven en el campo del imán e inducen tensión (**ley de Faraday**). En vacío, la tensión es aproximadamente **proporcional a la velocidad de giro**. |
| **Ley de Faraday** | Un conductor que se mueve respecto de un campo magnético genera una tensión inducida. |
| **«Motor de 1,5 V»** | Es la tensión nominal para usarlo como motor; como generador **no entrega necesariamente 1,5 V**: depende de cuán rápido gire. |
| **Circuito en serie** | Elementos uno detrás de otro: **las tensiones se suman** y circula **la misma corriente** (Boylestad, 2011). |
| **Circuito en paralelo** | Elementos lado a lado: **la tensión es común** y **las corrientes se suman**. |
| **Polaridad** | Qué borne es + y cuál −. Si los motores en serie quedan con polaridad opuesta, sus tensiones **se restan** en vez de sumarse. |
| **Multímetro en modo DC** | Instrumento para medir tensión continua (también corriente y resistencia). Con él se midieron los 0,4 V. |
| **Tensión en vacío (V₀)** | Tensión medida sin carga conectada. |
| **Tensión con carga (V_L)** | Tensión medida con una resistencia conectada (en el protocolo, R = 10 Ω). |
| **Resistencia interna (r)** | Resistencia propia del generador; «se come» parte de la tensión cuando circula corriente. Se supuso **5 Ω por motor (10 Ω en serie)** [SUPUESTO]. |
| **Potencia máxima entregable** | P máx = V² / (4·r): lo más que puede dar un generador a una carga (cuando la carga vale lo mismo que r). Con 0,4 V y r = 10 Ω: **4 mW** [SUPUESTO]. |
| **Ley de Ohm y potencia** | V = I·R; P = V·I; E = P·t. |
| **LED** | Diodo emisor de luz. LED blanco típico: **3,0 V y 20 mA → 60 mW**. Por debajo de su tensión no enciende. |
| **Resistencia limitadora** | Resistencia en serie con el LED que limita la corriente: R = (V fuente − V LED) / I. Con 3,6 V: **30 Ω** (disipa 0,012 W). |
| **Caída de tensión en cables** | ΔV = I·R cable. 2 m de cable **AWG 24** (≈ 0,17 Ω) a 20 mA: **0,0034 V**, despreciable. |
| **AWG 24** | Calibre de cable delgado (American Wire Gauge); a mayor número, más delgado. |
| **Acople** | Unión entre el eje del rotor y el eje del motor; aquí, una **mina de lapicero**. Si patina, se pierde giro. |
| **Multiplicador de velocidad** | Poleas o engranajes que hacen girar el motor más rápido que el rotor; **exige más torque** al rotor. Mínimo ideal: **7,5:1**. |
| **Elevador DC-DC** | Circuito que sube la tensión continua si la entrada supera su mínimo de arranque; **no aumenta la potencia**. |
| **Inversor** | Convierte corriente continua en alterna. **No se usa**: las cargas (LED) son de continua y la tensión es muy baja. |
| **Eficiencia global (η)** | P eléctrica / P viento. Ilustrativa: 0,004 / 7,63 ≈ **0,05 %** [SUPUESTO: v = 5 m/s y r = 10 Ω]. |
| **Anemómetro / soplador** | Anemómetro: mide la velocidad del viento. Soplador: fuente de aire controlada que propone el protocolo (medir a 3 distancias). |
| **Economía circular / valorización** | Mantener los materiales en uso el mayor tiempo posible; reutilizar cartón, papel y motores de juguete (MINAM, 2023). |

---

## (c) Reparto: quién dice qué, transiciones y tiempo

Tiempo total estimado: **unos 14 min 30 s** sin preguntas (cada parte entre 2 min 30 s y 2 min 50 s). Reparto propuesto, en el orden del informe; las diapositivas **no** llevan el nombre de quien expone.

| Bloque | Diapositivas | Quién | Tiempo | Frase de transición al siguiente |
| --- | --- | --- | --- | --- |
| Parte I – Problema y energía del viento | 1–3 | **Belinda Chalco** | 2 min 50 s | «El viento trae energía, pero ¿qué rotor la aprovecha mejor y qué dicen los estudios de la turbina de Arquímedes? Eso lo explica **Maycol**.» |
| Parte II – Rotores y antecedentes | 4–5 | **Maycol Caxi** | 2 min 30 s | «Ya saben qué se puede esperar de un rotor bien diseñado. Ahora **Daniel** les muestra cómo construimos el nuestro con material reciclado.» |
| Parte III – Construcción y circuito | 6–8 | **Daniel Pinto** | 2 min 50 s | «Con el prototipo armado y los motores en serie, medimos. **Yordan** les cuenta qué salió y por qué no fue lo esperado.» |
| Parte IV – Resultados y análisis | 9–11 | **Yordan Ccama** | 2 min 50 s | «Sabemos que la energía existe y que se pierde en la conversión. **Nayely** les explica qué necesitaría un LED y cómo pensamos cerrar la brecha.» |
| Parte V – Cálculo eléctrico, mejoras y cierre | 12–16 | **Nayely Perez** (pone el video y muestra las referencias) | 2 min 50 s + 40 s | «Gracias. Quedamos atentos a sus preguntas.» |

Reglas del grupo para el día:
- Cada uno **anuncia su nombre y su parte** en una frase al empezar («Soy …, y les voy a explicar …»).
- El que termina **dice la transición** y nombra al siguiente; el siguiente no repite lo anterior.
- Preguntas del profesor: responde **el dueño de la parte** (ver bloques «Si el profesor te pregunta…»). Si no sabe, apoyan Yordan (resultados) o Nayely (cálculos).
- Nunca decir «la turbina genera 4 mW» ni «la eficiencia del prototipo es 0,05 %» como si fueran mediciones: son **estimaciones con supuestos**.
- Nunca decir «medimos el viento» ni «medimos la corriente»: **solo se midió la tensión, una vez**.

---

## (d) Qué decir en cada diapositiva

### PARTE I – Belinda Chalco: El problema y la energía del viento

**1. Portada – Turbina eólica de Arquímedes (30 s).** «Buenos días, profesora. Somos el grupo de Energías Renovables y Eficiencia Energética y les presentamos nuestro proyecto: el diseño, la construcción y la evaluación eléctrica de una turbina eólica de Arquímedes a escala, hecha con material reciclado. Somos cinco y cada uno expondrá una parte: el problema y la energía del viento; los tipos de rotor; la construcción; los resultados; y los cálculos y mejoras.» *Recortar:* no leer los nombres; la docente los ve.

**2. El problema: ¿dos motores DC reciclados pueden encender los LED de la maqueta? (1 min 10 s).** «Los motores DC reciclados son baratos y fáciles de conseguir, pero entregan poca tensión cuando giran despacio. Nuestra pregunta fue: ¿una turbina de Arquímedes artesanal, con un rotor de 18 cm de radio y **dos motores en serie**, puede dar la tensión mínima que necesita un LED? Esperábamos que las tensiones de los dos motores se sumaran y se acercaran a los **3 V** del LED. Objetivo general: diseñar, construir y evaluar eléctricamente el prototipo con materiales reciclados. Específicos: (1) construir rotor, soporte y acople a los dos motores; (2) medir la tensión en serie; (3) calcular la potencia del viento y lo que piden los LED; y (4) identificar limitaciones y proponer mejoras. Es un estudio **exploratorio y demostrativo**: no medimos corriente, viento ni RPM.» *Recortar:* decir solo el objetivo general y «no medimos corriente, viento ni RPM».

**3. Potencia del viento P = ½ρAv³ (1 min 10 s).** Señalar la curva de 3 a 6 m/s. «La potencia que trae el viento depende del **cubo** de su velocidad: P = ½·ρ·A·v³. Con aire a nivel del mar, ρ = 1,2 kg/m³, y el área de nuestro rotor, A = π·0,18² = **0,1018 m²**, suponiendo que el radio efectivo es el de corte. A 3 m/s pasan **1,65 W**; a 4, **3,91 W**; a 5, **7,63 W**; a 6, **13,19 W**. Si la velocidad se **duplica**, de 3 a 6, la potencia sube unas **ocho veces**. Pero ningún rotor puede tomarla toda: el máximo teórico es el **límite de Betz, 16/27, o sea 59,3 %**. Ojo: no medimos el viento; estas velocidades son **escenarios**.» *Recortar:* decir solo 5 m/s → 7,63 W, «duplicar = ×8» y Betz 59,3 %.
→ *Transición:* «El viento trae energía, pero ¿qué rotor la aprovecha mejor y qué dicen los estudios de la turbina de Arquímedes? Eso lo explica Maycol.»

> **Si el profesor te pregunta… (Belinda Chalco)**
> 1. **¿Por qué el cubo de la velocidad?** Porque la energía cinética del aire crece con v² y, además, la cantidad de aire que pasa por segundo crece con v: v² · v = v³. Por eso pequeños cambios de viento dan grandes cambios de potencia.
> 2. **¿De dónde sale el 59,3 %?** Es el límite de Betz, Cp = 16/27 ≈ 0,593: el máximo teórico de potencia que un rotor puede extraer del viento (Manwell et al., 2009).
> 3. **¿El área de 0,1018 m² es medida?** No: suponemos que el radio efectivo del rotor armado es el radio de corte, 0,18 m [SUPUESTO]. Hay que confirmarlo midiendo el diámetro frontal.
> 4. **¿Por qué no usaron inversor?** Porque los LED son cargas de corriente continua y la tensión generada es muy baja.

### PARTE II – Maycol Caxi: Rotores y antecedentes

**4. Comparación de rotores (Tabla 1) (1 min 15 s).** Recorrer la tabla de arriba abajo. «Hay rotores de eje horizontal y vertical. El **tripala**, horizontal, tiene alto rendimiento y altas RPM, pero necesita orientarse y perfiles precisos. El **multipala**, horizontal, da mucho par de arranque pero gira lento. El **Savonius**, vertical, funciona por **arrastre**: es robusto pero poco eficiente. El **Darrieus**, vertical, funciona por **sustentación**, pero arranca con dificultad. Y la **turbina de Arquímedes**: eje horizontal, **tres álabes en espiral**, opera a velocidades de punta moderadas. En nuestro prototipo el eje está fijo en el soporte, así que hay que ponerla **de frente al flujo de aire**.» *Recortar:* decir solo tripala, Savonius y Arquímedes.

**5. Antecedentes: Cp de Kim (2014) y Kamal (2023) frente a Betz (1 min 15 s).** Señalar las barras frente a la línea de Betz. «¿Cuánto aprovecha una turbina de Arquímedes bien hecha? **Kim y colaboradores (2014)** estudiaron una turbina espiral para uso urbano y reportaron un **Cp cercano a 0,25**, con una relación de velocidad de punta de unos 2,5. **Kamal y colaboradores (2023)** compararon perfiles de álabe a 10 m/s: **0,243** el convencional, **0,286** el modificado y **0,305** el de perfil aerodinámico. Y **Ghonim y colaboradores (2022)** vieron que aumentar el diámetro y la longitud del rotor mejora el Cp. Todos quedan **por debajo del 0,593 de Betz**. Importante: son modelos de laboratorio, con geometrías controladas; **no** son lo que esperamos de un prototipo de cartulina.» *Recortar:* omitir Ghonim; decir «entre 0,24 y 0,31, lejos de 0,593».
→ *Transición:* «Ya saben qué se puede esperar de un rotor bien diseñado. Ahora Daniel les muestra cómo construimos el nuestro con material reciclado.»

> **Si el profesor te pregunta… (Maycol Caxi)**
> 1. **¿Qué diferencia hay entre arrastre y sustentación?** Por arrastre, el viento empuja la superficie (Savonius); por sustentación, el perfil genera una fuerza como el ala de un avión (Darrieus, tripala). La sustentación suele aprovechar mejor el viento.
> 2. **¿Por qué eligieron Arquímedes y no un tripala?** El informe no justifica la elección con una comparación medida; lo que sí dice es que antes probamos **hélices convencionales** y, según el equipo, daban menos tensión que la turbina de Arquímedes (sin valor numérico ni viento comparable).
> 3. **¿Su prototipo tiene Cp 0,25?** No se puede afirmar: no medimos viento ni potencia. La cartulina se deforma, las uniones desbalancean y los álabes pueden no quedar idénticos; atribuirle esos valores sin ensayo no es válido.
> 4. **¿Qué es λ?** La relación de velocidad de punta, λ = ω·R / v. Kim et al. trabajaron con λ ≈ 2,5.

### PARTE III – Daniel Pinto: Construcción y circuito

**6. Construcción en 4 pasos (1 min 10 s).** Seguir las fotos en orden. «Usamos material casi todo reciclado o doméstico. **Paso 1, rotor:** cortamos tres semicírculos de cartulina o cartón de **18 cm de radio** y los unimos con cinta alrededor de un eje de **tres brochetas gruesas**; las aspas se fijaron con brochetas delgadas, súper glue y silicona caliente. **Paso 2, eje y acople:** perforamos los extremos del haz de brochetas para meter una **mina de lapicero** que encaja en el eje de cada motor, y ajustamos el largo con una sierra delgada. **Paso 3, soporte:** tubos de cartón y papel reciclado enrollado, unidos con cinta y silicona; primero los marcos laterales y luego probamos el encaje del rotor. **Paso 4, ensamblaje:** un motor en cada extremo del eje, para repartir la carga, y los dos conectados en serie. Para elegir los motores hicimos pruebas a mano: el grande dio menos de 0,3 V, el mediano 0,4 a 0,6 V y el **pequeño, 0,8 a 1,2 V**; elegimos el pequeño.» *Recortar:* la prueba de los tres motores (decir solo «elegimos el que daba 0,8–1,2 V a mano»).

**7. El prototipo armado (partes numeradas sobre la foto) (50 s).** Seguir los números de la diapositiva. «Aquí está armado: el **rotor** de tres álabes en espiral, el **eje** de brochetas, el **acople** de mina de lapicero en cada extremo, los **dos motores DC de juguete de 1,5 V**, el **soporte** de tubos de cartón y los **cables** al multímetro. El objetivo final era alimentar la **maqueta urbana** con LED. Por seguridad, usamos sierra, súper glue y silicona caliente con ventilación y cuidando las manos, y antes de cada prueba verificamos que el rotor gire libre y que nada esté suelto.» *Recortar:* la frase de seguridad.

**8. Circuito en serie (V total = V1 + V2 si la polaridad coincide) (50 s).** Señalar el esquema y el punto de medición. «Conectamos los motores **en serie**: en serie las tensiones **se suman** y circula **la misma corriente**; en paralelo sería al revés, tensión común y corrientes que se suman. Por eso V total = V1 + V2… **pero solo si la polaridad coincide**. Como cada motor mira hacia un extremo distinto del eje, uno puede quedar invertido y sus tensiones **restarse**. Por eso recomendamos medir cada motor por separado. La tensión la medimos con el multímetro en modo DC en los extremos de la serie.» *Recortar:* la comparación con el paralelo.
→ *Transición:* «Con el prototipo armado y los motores en serie, medimos. Yordan les cuenta qué salió y por qué no fue lo esperado.»

> **Si el profesor te pregunta… (Daniel Pinto)**
> 1. **¿Por qué un motor en cada extremo?** Para repartir la carga y que todo el esfuerzo no caiga en un solo punto de acople.
> 2. **¿Por qué una mina de lapicero como acople?** Porque encaja en el eje de los motores sin piezas metálicas especiales; su desventaja es que puede **patinar**, una de las causas probables de la baja tensión.
> 3. **¿Cómo genera electricidad un motor?** Usado al revés, al girar su eje las bobinas se mueven en el campo del imán y se induce tensión (ley de Faraday), aproximadamente proporcional a la velocidad de giro.
> 4. **¿Qué tan reciclado es?** Mayormente: rotor de cartulina y cartón, soporte de tubos y papel, motores de juguetes de descarte. Cinta, pegamentos, brochetas y la mina no son reciclados.

### PARTE IV – Yordan Ccama: Resultados y análisis

**9. Resultado: 0,4 V frente a 3,0 V (13 %) (45 s).** Señalar las dos barras. «El resultado: con los dos motores en serie medimos **0,4 V DC**. Un LED blanco necesita **3,0 V**: llegamos a cerca del **13 %**. Faltan **2,6 V**; habría que multiplicar la tensión por **7,5**. Si los dos motores aportaran igual, serían **0,2 V por motor**, pero eso es un supuesto. Con esta configuración **la maqueta no se enciende**. Y es **un solo dato**: no registramos corriente, viento ni RPM.» *Recortar:* el promedio por motor.

**10. La brecha: esperábamos 1,6–2,4 V (1 min).** Recorrer de la prueba manual a la medición. «A mano, el motor elegido daba **0,8 a 1,2 V**. Dos motores así en serie deberían dar **1,6 a 2,4 V**. Medimos 0,4 V: entre **4 y 6 veces menos**. Eso sugiere que el rotor, movido por el viento, hace girar los motores **mucho más despacio que una mano**. Causas probables, todavía por verificar: **menor velocidad de giro, fricción o desalineación del eje, acople que patina y polaridad opuesta** entre motores. Antes habíamos probado **hélices convencionales**, que según el equipo daban menos tensión, pero no tenemos el valor ni un viento comparable. Ojo: la prueba manual y la medición no se hicieron en las mismas condiciones; la comparación es **orientativa**.» *Recortar:* la versión con hélices.

**11. La energía existe, falla la conversión (1 min 5 s).** Seguir la cascada de izquierda a derecha. «Si a 5 m/s pasan **7,63 W** por el rotor [supuesto], con un Cp de referencia de 0,25 quedarían **1,91 W** mecánicos. Pero la salida eléctrica estimada es de apenas **4 mW**, suponiendo una resistencia interna de 10 Ω en serie; un LED pide **60 mW**: estamos **unas 15 veces por debajo**. Incluso en el peor escenario, 3 m/s, el viento trae **1,65 W, unas 27 veces** lo que pide un LED. **La energía existe; lo que falla es la conversión**: poco giro, pérdidas mecánicas y motores que no están hechos para generar. La eficiencia global sería de un **0,05 %**, pero es **ilustrativa**: no medimos el viento real.» *Recortar:* decir solo «7,63 W en el viento, 4 mW estimados, 60 mW pide el LED».
→ *Transición:* «Sabemos que la energía existe y que se pierde en la conversión. Nayely les explica qué necesitaría un LED y cómo pensamos cerrar la brecha.»

> **Si el profesor te pregunta… (Yordan Ccama)**
> 1. **¿Solo una medición? ¿No es poco?** Sí, es la principal limitación del estudio: un solo dato, sin repeticiones ni condiciones de viento registradas. Por eso el objetivo de medir quedó **parcialmente cumplido**.
> 2. **¿Cómo saben que es la velocidad de giro y no los cables?** La caída en 2 m de cable a 20 mA es 0,0034 V, despreciable. Y si la tensión del motor es proporcional al giro, 4 a 6 veces menos tensión apunta a mucho menos giro, más pérdidas en eje y acople. Solo midiendo cada motor por separado se sabrá qué pesa más.
> 3. **¿Los 4 mW son medidos?** No. Salen de la tensión medida (0,4 V) con una resistencia interna **supuesta** de 5 Ω por motor: P máx = 0,4² / (4·10) = 0,004 W.
> 4. **¿La eficiencia del prototipo es 0,05 %?** Es ilustrativa: compara los 4 mW estimados con los 7,63 W de un viento **supuesto** de 5 m/s. Sin medir viento, tensión y corriente a la vez no se puede calcular la eficiencia real.

### PARTE V – Nayely Perez: Cálculo eléctrico, mejoras y conclusiones

**12. Cálculo eléctrico: LED, resistencia limitadora y cables (55 s).** «Un LED blanco típico pide **3,0 V y 20 mA**: P = 3,0 × 0,020 = **60 mW**. Cinco LED en paralelo pedirían 100 mA y 0,30 W. Con el conjunto actual harían falta **al menos 8 conjuntos en serie, 16 motores**, y aun así habría que comprobar la corriente. Si una mejora nos diera **3,6 V**, el LED necesitaría una resistencia limitadora de R = (3,6 − 3,0) / 0,020 = **30 Ω**, que disipa 0,012 W. ¿Y los cables? Para 1 m de distancia, 2 m de cable AWG 24, unos 0,17 Ω: a 20 mA caen **0,0034 V**. Conclusión: **el problema está en la generación, no en el cableado**.» *Recortar:* los 5 LED en paralelo y la potencia de la resistencia.

**13. Plan de mejora en 4 etapas + protocolo (1 min 10 s).** Seguir las 4 etapas y luego las fórmulas. «Proponemos cuatro etapas, de lo más simple a lo más exigente: **(1)** verificar la polaridad y medir cada motor por separado; **(2)** alinear el eje y reforzar el acople; **(3)** añadir un **multiplicador de velocidad** con poleas o engranajes —en condiciones ideales, al menos **7,5 a 1**, aunque exige más torque al rotor— y repetir la medición; y **(4)** registrar viento, RPM, tensión y corriente en cada ensayo, repitiendo para ver la variabilidad. Cada etapa se documenta antes de pasar a la siguiente. El protocolo: a **tres distancias** del soplador medir velocidad del viento con anemómetro, RPM, tensión en vacío V₀ y tensión con una resistencia de **10 Ω**, V_L. Con eso salen datos reales: r = R·(V₀/V_L − 1), I = V_L/R y P = V_L²/R. También se puede probar un motor con más tensión por RPM, un elevador DC-DC —sube la tensión, no la potencia— y álabes más rígidos y equilibrados.» *Recortar:* las mejoras extra (motor, DC-DC, álabes).

**14. Conclusiones (45 s).** «Uno: construimos una turbina de Arquímedes con material mayormente reciclado y dos motores en serie. Dos: medimos **0,4 V DC**, el **13 %** de los 3 V de un LED blanco. Tres: con la configuración actual **no se pueden encender** directamente los LED de la maqueta. Cuatro: la mejora empieza por **polaridad, acople y velocidad de giro**, y por **medir corriente y viento**. El prototipo demostró la conversión de viento en electricidad, pero no la iluminación. Y como recomendación ambiental: cuantificar los residuos reutilizados para sustentar el aporte con datos.» *Recortar:* nunca la conclusión 3 ni la 4.
→ *Transición:* «Para cerrar, un video de 30 segundos: del viento al LED.»

**15. Video «Del viento al LED» (30 s).** «Un repaso de 30 segundos del camino que sigue la energía en nuestro proyecto.» Darle clic y dejarlo correr sin hablar encima (en el PDF solo se ve la imagen fija: llevar también el .mp4). *Recortar:* es lo primero que se quita.

**16. Referencias (10 s).** Mostrarlas, no leerlas: «Las fuentes están en APA 7, son las mismas del informe, y lo que es supuesto está marcado como tal.» Luego: «Gracias. Quedamos atentos a sus preguntas.»

> **Si el profesor te pregunta… (Nayely Perez)**
> 1. **Si con el multiplicador llegan a 3 V, ¿ya enciende?** No necesariamente: 7,5:1 es el mínimo **en condiciones ideales** (tensión en vacío proporcional al giro). Con carga, la resistencia interna baja la tensión y el multiplicador pide más torque, así que el rotor girará más lento. Hay que medir la corriente.
> 2. **¿Por qué no ponen un elevador DC-DC y listo?** Porque solo sube la tensión si la entrada supera su mínimo de arranque, y **no aumenta la potencia**: con unos 4 mW estimados no alcanza para 60 mW.
> 3. **¿Para qué sirve medir con 10 Ω?** Comparando V₀ (sin carga) y V_L (con 10 Ω) se calcula la resistencia interna real, r = R·(V₀/V_L − 1), y con V_L, la corriente y la potencia reales; así reemplazamos los supuestos.
> 4. **¿Cumplieron los objetivos?** Construir: cumplido. Medir: parcial (un solo dato). Calcular: cumplido, con supuestos. Identificar limitaciones y mejoras: cumplido (causas por verificar y seis acciones).

### Plan de 10 minutos (qué recortar)
- **Pasar sin hablar:** video (15), referencias (16).
- **Solo una frase:** 4 (tripala, Savonius, Arquímedes), 5 («0,24–0,31, lejos de Betz; son laboratorio»), 7, 12 («los cables no son el problema»).
- **Nunca recortar:** 2 (la pregunta del proyecto), 3 (ley del cubo y Betz), 9 (0,4 V = 13 %), 10 (1,6–2,4 V esperados, 4 a 6 veces menos), 11 (la energía existe, falla la conversión), 14 (conclusiones).

---

## (e) Preguntas probables del profesor (generales, con respuesta corta)

1. **¿Cuál fue la pregunta del proyecto?** Si dos motores DC pequeños, acoplados a un rotor de Arquímedes de 18 cm de radio y conectados en serie, pueden entregar la tensión mínima de un LED (3 V). Respuesta: con la configuración actual, no (0,4 V).
2. **¿Qué midieron exactamente?** Solo la tensión total en serie con multímetro en modo DC, una vez: 0,4 V. Corriente, velocidad del viento y RPM no se registraron.
3. **¿Qué viento había cuando midieron?** No se registró. Por eso los cálculos usan escenarios de 3 a 6 m/s [SUPUESTO] y el protocolo propone medirlo con anemómetro.
4. **Si se duplica el viento, ¿se duplica la tensión?** No hay datos para decirlo. La **potencia del viento** sube ×8 al duplicar v; la tensión del motor depende de **cuánto gira**, y no medimos cómo cambia el giro con el viento.
5. **¿Por qué la corriente estimada (20 mA) es igual a la de un LED y aun así no enciende?** Porque esos 20 mA salen con una carga igual a la resistencia interna: la tensión en la carga sería solo 0,2 V, muy lejos de los 3 V que necesita el LED para conducir.
6. **¿Qué pasaría si conectan más motores?** Con el conjunto actual harían falta al menos 8 conjuntos en serie (16 motores) para llegar a 3 V, en las mismas condiciones, y aun así habría que comprobar la corriente.
7. **¿Cuánta energía darían en una hora?** Como máximo 0,004 Wh (14,4 J), con los supuestos de la estimación.
8. **¿Qué aporte ambiental tiene?** Formativo: relaciona un recurso renovable con mediciones eléctricas y reutiliza cartón, papel y motores de juguete (economía circular). No se cuantificaron residuos evitados ni emisiones, así que no afirmamos un beneficio numérico.
9. **¿Cuál es la principal limitación del estudio?** Un solo dato eléctrico, sin repeticiones; sin corriente, viento ni RPM; pruebas previas y final en condiciones distintas; r, radio efectivo y Cp supuestos.
10. **¿Por qué la turbina debe ponerse de frente al aire?** Porque el eje está fijo sobre el soporte: no se orienta sola.
11. **¿Qué harían primero si tuvieran una semana más?** Medir cada motor por separado y comprobar la polaridad, antes de cualquier otra modificación.
12. **¿Cuánto torque necesita el rotor?** Referencia: τ = P/ω = 1,91 / 69,4 ≈ 0,0275 N·m con λ = 2,5, v = 5 m/s y Cp = 0,25 [SUPUESTO: valores de referencia, no medidos].

**Preguntas trampa:**
- **«El motor dice 1,5 V, ¿por qué no da 1,5 V?»** Porque 1,5 V es su tensión nominal como motor; como generador, la tensión es proporcional a la velocidad de giro.
- **«Entonces el problema son los cables largos.»** No: 0,0034 V de caída en 2 m de AWG 24 a 20 mA.
- **«El prototipo tiene un Cp de 0,25.»** No: 0,25 es la referencia de Kim et al. (2014) para un diseño de ingeniería; nuestro Cp no se midió.
- **«En serie también se suman las corrientes.»** No: en serie se suman las tensiones y la corriente es la misma; en paralelo, al revés.

---

## (f) Qué memorizar

**Problema y viento (Belinda):** 2 motores DC de juguete de 1,5 V en serie · rotor R = **18 cm** · LED **3,0 V** · P = ½ρAv³ · ρ = **1,2 kg/m³** · A = **0,1018 m²** [SUPUESTO: R efectivo = 0,18 m] · 3/4/5/6 m/s → **1,65 / 3,91 / 7,63 / 13,19 W** · duplicar v → **×8** · Betz **16/27 ≈ 0,593** (59,3 %) · máx. Betz a 5 m/s 4,53 W.

**Rotores y antecedentes (Maycol):** tripala (horizontal, alto rendimiento, altas RPM) · multipala (par alto, giro lento) · Savonius (vertical, arrastre) · Darrieus (vertical, sustentación, arranque difícil) · Arquímedes (horizontal, 3 álabes en espiral) · Kim 2014 **Cp ≈ 0,25, λ ≈ 2,5** · Kamal 2023 a 10 m/s **0,243 / 0,286 / 0,305** · Ghonim 2022: más diámetro y longitud → mejor Cp.

**Construcción (Daniel):** 3 semicírculos **R = 18 cm** · eje de 3 brochetas gruesas · acople de **mina de lapicero** · soporte de tubos de cartón y papel · un motor en cada extremo · motores a mano: grande **< 0,3 V**, mediano **0,4–0,6 V**, pequeño **0,8–1,2 V** (elegido) · serie: **V total = V1 + V2 si la polaridad coincide**.

**Resultados (Yordan):** **0,4 V DC** (1 medición) · **13 %** de 3,0 V · déficit **2,6 V** · factor **7,5** · 0,2 V por motor (supone aporte igual) · esperado **1,6–2,4 V** → **4 a 6 veces** menos · 4 causas: giro, fricción/desalineación, acople, polaridad · cascada **7,63 W → 1,91 W → 4 mW** vs LED **60 mW** (≈ 15 veces menos) · a 3 m/s, 1,65 W ≈ **27×** un LED · η ≈ **0,05 %** (ilustrativa).

**Cálculos y mejoras (Nayely):** LED **3,0 V × 20 mA = 60 mW** · 5 LED en paralelo: 100 mA, 0,30 W · **8 conjuntos / 16 motores** · R limitadora **30 Ω** (con 3,6 V; disipa 0,012 W) · cables 2 m AWG 24 ≈ 0,17 Ω → **0,0034 V** · r supuesta **5 Ω/motor (10 Ω)** · P máx = V²/4r = **4 mW** · ω ≈ **69,4 rad/s ≈ 663 RPM**, τ ≈ **0,0275 N·m** (referencia) · multiplicador **≥ 7,5:1** (ideal) · 4 etapas: **polaridad → eje y acople → multiplicador → medir todo con repeticiones** · protocolo: **3 distancias, R = 10 Ω**, r = R(V₀/V_L − 1), I = V_L/R, P = V_L²/R.

---

## Balotario: 5 preguntas para el examen

(Solo para estudiar: no van en las diapositivas. La respuesta modelo va primero en una línea y luego ampliada.)

**1) Calcule la potencia del viento que atraviesa el rotor del prototipo a 5 m/s y explique qué ocurre si la velocidad se duplica.**
*Respuesta modelo:* Con A = π·0,18² = 0,1018 m² y ρ = 1,2 kg/m³, P = ½·1,2·0,1018·5³ ≈ 7,63 W; al duplicar la velocidad la potencia se multiplica por 2³ = 8 (de 3 a 6 m/s pasa de 1,65 W a 13,19 W).
*Ampliación:* La potencia depende del cubo de v, por eso pequeños cambios de viento dan grandes cambios de potencia. A 5 m/s, el máximo según Betz (Cp = 0,593) sería 4,53 W y con el Cp de referencia de 0,25, 1,91 W; son potencias **mecánicas** del rotor, no eléctricas. Supuestos: radio efectivo = radio de corte (0,18 m) y velocidad de viento no medida (escenario).

**2) ¿Qué es el límite de Betz y por qué no se puede atribuir al prototipo el Cp de los antecedentes?**
*Respuesta modelo:* Es el máximo teórico de potencia que un rotor puede extraer del viento, Cp = 16/27 ≈ 0,593; los Cp de Kim et al. (≈ 0,25) y Kamal et al. (0,243–0,305) se obtuvieron con geometrías controladas e instrumentos, no con un rotor de cartulina.
*Ampliación:* Cp = P rotor / P viento. Kim et al. (2014) reportaron Cp ≈ 0,25 con λ ≈ 2,5; Kamal et al. (2023), a 10 m/s, 0,243 (convencional), 0,286 (modificado) y 0,305 (perfil aerodinámico); Ghonim et al. (2022) vieron que más diámetro y longitud mejoran el Cp. En el prototipo la cartulina se deforma, las uniones introducen desbalance y los álabes pueden no ser idénticos; sin ensayo (viento, RPM, tensión y corriente) su Cp es desconocido.

**3) ¿Por qué se conectaron los motores en serie y por qué la tensión medida no basta para encender un LED?**
*Respuesta modelo:* En serie las tensiones se suman (V total = V1 + V2 si la polaridad coincide); aun así se midieron 0,4 V DC, el 13 % de los 3,0 V de un LED blanco, con un déficit de 2,6 V (factor 7,5).
*Ampliación:* En serie circula la misma corriente; en paralelo la tensión es común y se suman las corrientes. Un motor DC como generador da una tensión aproximadamente proporcional a su giro (Faraday), por eso «1,5 V» no está garantizado. Con el conjunto actual harían falta al menos 8 conjuntos en serie (16 motores), comprobando además la corriente. Como los motores miran a extremos opuestos del eje, una polaridad invertida haría que las tensiones se restaran: hay que medir cada motor por separado.

**4) Si la potencia del viento supera la de un LED, ¿dónde se pierde la energía? Justifique con los cálculos del informe.**
*Respuesta modelo:* Se pierde en la conversión mecánica y eléctrica (poco giro, fricción, acople que patina, motores poco adecuados), no en los cables: a 3 m/s el viento trae 1,65 W (≈ 27 veces los 60 mW de un LED), pero la salida eléctrica estimada es 4 mW y la caída en los cables es solo 0,0034 V.
*Ampliación:* Cadena a 5 m/s: 7,63 W en el viento → 1,91 W con Cp = 0,25 (referencia) → 4 mW eléctricos estimados con P máx = V²/(4r) = 0,4²/(4·10) [r = 5 Ω por motor, SUPUESTO] → eficiencia global ilustrativa ≈ 0,05 %. La prueba manual (0,8–1,2 V por motor) hacía esperar 1,6–2,4 V; se midió 4 a 6 veces menos, lo que indica que el viento hace girar los motores mucho más despacio que una mano. Cables: 2 m de AWG 24 (≈ 0,17 Ω) a 20 mA → ΔV = 0,0034 V.

**5) Proponga el plan de mejora del prototipo y el protocolo para obtener la resistencia interna, la corriente y la potencia reales.**
*Respuesta modelo:* Cuatro etapas: (1) verificar polaridad y medir cada motor, (2) alinear el eje y reforzar el acople, (3) añadir un multiplicador de velocidad (≥ 7,5:1 ideal) y repetir, (4) registrar viento, RPM, tensión y corriente con repeticiones; protocolo a tres distancias del soplador con R = 10 Ω: r = R·(V₀/V_L − 1), I = V_L/R, P = V_L²/R.
*Ampliación:* Cada etapa se documenta antes de pasar a la siguiente para saber qué cambio produjo qué efecto. Otras acciones: motor de menor tensión de arranque y más tensión por RPM; elevador DC-DC (sube la tensión si supera su mínimo de arranque, pero no aumenta la potencia); reforzar y equilibrar los álabes. El multiplicador exige más torque al rotor. Repetir cada medición al menos tres veces por distancia y anotar en la tabla del Apéndice A (distancia, v, RPM, V₀, V_L, r, I, P).

---

## Avisos para el grupo (revisar antes de exponer)

1. **La cascada 7,63 W → 1,91 W → 4 mW mezcla bases distintas.** Los dos primeros valores son teóricos con un viento **supuesto** de 5 m/s; los 4 mW salen de la tensión **medida** (0,4 V) con una resistencia interna **supuesta**, y no se sabe qué viento había en la medición. Por eso el 0,05 % es **ilustrativo**: nunca decir «nuestra eficiencia es 0,05 %».
2. **Kim et al. (2014): ¿simulación o ensayo?** El apartado 3.1 dice «simulación y ensayos a escala»; el 3.4 dice que obtuvieron el Cp ≈ 0,25 «mediante simulación». Decir solo «Kim et al. reportaron un Cp cercano a 0,25».
3. **Rango de Cp en la discusión:** el 7.1 dice «0,24 a 0,30», pero el máximo de Kamal es 0,305. En la exposición, mejor citar los valores exactos (0,243 / 0,286 / 0,305).
4. **«Conectar en serie ayuda» (5.3)** no está demostrado: no se midió cada motor por separado, así que no se sabe si las tensiones se sumaron o se restaron. Decir «en teoría la serie suma».
5. **Procedimiento: 5 etapas vs. 4 pasos.** El 4.1 describe 5 etapas (selección de motores, rotor, soporte, acople y conexión, medición); la diapositiva 6 muestra 4 pasos de construcción (4.2–4.5). No es un error, pero si preguntan, explicar que la selección y la medición van en otras diapositivas.
6. **Radio efectivo [SUPUESTO]:** 18 cm es el radio de corte de cada semicírculo; armado en espiral, el radio frontal podría ser menor y entonces A y todas las potencias serían menores. El informe pide medir el diámetro frontal.
7. **El LED de 3,0 V y 20 mA es un valor típico**, no medido en la maqueta, y el informe no dice cuántos LED tiene la maqueta (los «5 LED en paralelo» son un ejemplo). No afirmar el número de LED.
8. **Fuente de viento de la medición:** el informe no dice si se usó soplador, ventilador o viento natural (el soplador solo aparece en el protocolo propuesto). [SIN VERIFICAR] No inventarlo.
9. **Referencias incompletas:** Kamal et al. (2023) no trae número de artículo ni DOI, y MINAM (2023) no trae URL; APA 7 los pide. [SIN VERIFICAR: completar desde la fuente original; en esta sesión no hubo acceso a doi.org].
10. **Formato del texto del informe:** en algunas ecuaciones el texto exportado muestra «0, 1018» o «3, 0 ⋅ 0, 020» (espacio tras la coma). Si se copian a las diapositivas, escribir 0,1018 y 3,0 · 0,020.

---

## (g) Fuentes (APA 7)

**Criterio.** La fuente única de los datos es el informe del grupo (leído completo para esta guía). Las demás referencias son las del propio informe, copiadas tal como figuran; **no se reabrieron en esta sesión** (verificado = no; la red no permitió consultar doi.org).

- Boylestad, R. L. (2011). *Introducción al análisis de circuitos* (12.ª ed.). Pearson Educación.
- Chalco Cahuaya, B. K., Caxi Arcata, M. S., Pinto Sotomayor, D. P., Ccama Choquegonza, Y. E., y Perez Quispe, N. M. (2026). *Informe final: Diseño, construcción y evaluación eléctrica de un prototipo de turbina eólica de Arquímedes a escala* [Informe de curso, Energías Renovables y Eficiencia Energética]. Universidad Nacional de Moquegua.
- Ghonim, T. A., Farag, M. S., Hegazy, A., & Maher, A. (2022). Experimental study on the performance of spiral wind turbine. *ERJ. Engineering Research Journal, 45*(3), 281–287. https://doi.org/10.21608/erjm.2022.132106.1162
- Kamal, A. M., Nawar, M. A. A., Attai, Y. A., & Mohamed, M. H. (2023). Archimedes spiral wind turbine performance study using different aerofoiled blade profiles: Experimental and numerical analyses. *Energy, 262*. [SIN VERIFICAR: falta número de artículo y DOI]
- Kim, K. C., Ji, H. S., Kim, Y. K., Lu, Q., Baek, J. H., & Mieremet, R. (2014). Experimental and numerical study of the aerodynamic characteristics of an Archimedes spiral wind turbine blade. *Energies, 7*(12), 7893–7914. https://doi.org/10.3390/en7127893
- Manwell, J. F., McGowan, J. G., & Rogers, A. L. (2009). *Wind energy explained: Theory, design and application* (2nd ed.). John Wiley & Sons.
- Ministerio del Ambiente del Perú. (2023). *Guía de valorización de residuos sólidos y economía circular*. [SIN VERIFICAR: falta URL]
