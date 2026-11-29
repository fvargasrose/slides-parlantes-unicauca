# Plan · El controlador PID (versión Unicauca, 14 diapositivas, ≈ 13 min)

Decisiones tomadas de `preguntas_previas.md`:
- 14 diapositivas, priorizando la descripción de gráficas, el zoom y la animación del puntero.
- Portada 1 (acreditación, tal como viene la imagen oficial: Resolución 6218 de junio de 2019) + portada 2.
- Fondo de contenido siempre igual (`contenido_rojo`). Figuras originales sin recolorear, con crédito y texto alternativo.
- En la pregunta 16 se marcaron RA y mini-quiz, pero en las preguntas 17 y 18 se respondió "no": se aplicó lo
  más específico, así que no hay diapositiva de RA ni de quiz. Sí hay activación (pregunta problematizadora con
  pausa en el guion), síntesis, referencias IEEE y créditos.
- Cierre: solo la lámina oficial; la práctica queda integrada en la síntesis (diapositiva 12).

| # | id | Fondo | Título (idea) | Visual | Puntero |
|---|---|---|---|---|---|
| 1 | portada-acreditacion | portada_acreditacion | — | imagen oficial | — |
| 2 | portada-curso | portada_curso | El controlador PID | texto del curso | foco en título, curso y Facultad |
| 3 | activacion | contenido_rojo | ¿Qué hace el controlador dentro del lazo? | diagrama de bloques del lazo | recorrido SP → comparador → PID → válvula → proceso → TT-101; zoom al transmisor en la pregunta |
| 4 | onoff | contenido_rojo | On/Off: toda abierta o toda cerrada | simulación BH 1 % / 8 % | láser por la VP, foco en la oscilación, zoom al panel de la válvula |
| 5 | p-kc | contenido_rojo | Kc define la dinámica | Kc 1, 5 y 50 | láser por cada curva + foco en su tarjeta; zoom al EC saturado |
| 6 | pi-ess | contenido_rojo | El PI regresa exactamente al SP | P vs PI | escalón de SP, disturbio, zoom al EC del PI |
| 7 | pi-ti | contenido_rojo | Ti pequeño oscila | cuatro Ti | láser por cada curva; zoom al primer pico de Ti = 0,6 (92,7 °C) |
| 8 | pd-pred | contenido_rojo | El derivativo actúa sobre el error predicho | tangente y predicción | curva del error, tangente, punto predicho; zoom en t0 |
| 9 | pid-accion | contenido_rojo | Cómo reparten el trabajo P, I y D | aportes P, I, D | zoom al panel de aportes en el escalón y en el disturbio |
| 10 | windup | contenido_rojo | Windup: el integral se enrolla | con y sin anti-windup | saturación, zoom al sobrepico de 107 °C, curva roja de 92 °C |
| 11 | sint-zn | contenido_rojo | Ziegler-Nichols: el borde de la oscilación | oscilación sostenida | láser, zoom y medida del periodo entre dos picos |
| 12 | sintesis | contenido_rojo | Tres inteligencias, un solo controlador | diagrama HTML P → I → D + práctica | foco en cada bloque y en la práctica |
| 13 | creditos | contenido_rojo | Para profundizar | referencias IEEE, licencia, nota de IA | foco en cada referencia |
| 14 | cierre | cierre | — | imagen oficial | — |

Valores del guion verificados contra `clase/data.json`: Kc = 1 llega a 76,4 °C (se corrigió el "nunca pasa el SP"
del original), P con offset en 83 °C, pico de Ti = 0,6 en 92,7 °C, windup 106,8 °C sin anti-windup y 91,7 °C con
anti-windup, escalón del PID en t = 1 y disturbio en t = 12.
