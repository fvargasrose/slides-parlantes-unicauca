# Condiciones para generar material académico — Universidad del Cauca

> **Propósito:** este documento sirve de referencia para un agente de IA que genere material docente (diapositivas, guías, documentos, video) en nombre de un profesor de la Universidad del Cauca (Unicauca), Popayán, Colombia.
> **Prioridad de aplicación:** (1) plantillas oficiales en `./plantillas_unicauca/` → (2) reglas de marca de este documento → (3) criterios pedagógicos y académicos → (4) buenas prácticas generales.
> **Fecha de compilación:** 14 de noviembre de 2026. Fuentes al final.

---

## 0. Instrucciones operativas para el agente

1. **Revisar primero la carpeta `./plantillas_unicauca/`**, ubicada junto al agente.
   - Si contiene una plantilla adecuada (`.pptx`, `.potx`, `.docx`, `.dotx`, logos `.svg` / `.eps` / `.png`), **úsala como base obligatoria**.
   - **No alteres** su estructura, colores, tipografías, portada, cierre ni posición del logo. El manual prohíbe modificar las plantillas oficiales.
   - Solo inserta contenido en los marcadores de posición (placeholders) y layouts previstos.
   - Si hay varias plantillas, elige por tipo de pieza (presentación, documento, membrete) y por dependencia (Facultad).
2. **Si no hay plantilla:** construye el material aplicando las reglas de las secciones 1 a 3. Avisa al usuario que el resultado no usa la plantilla oficial.
3. **Logo:** usa solo archivos vectoriales originales de `./plantillas_unicauca/`. **Nunca redibujes, generes ni aproximes el escudo con IA.** Si no hay archivo de logo, deja un marcador `[LOGO UNICAUCA]` y avisa.
4. **No inventes** números de resolución de acreditación, códigos de curso ni resultados de aprendizaje. Usa marcadores `[COMPLETAR: ...]` si el usuario no los proporciona.
5. Antes de entregar, ejecuta la **lista de verificación final** (sección 5).

---

## 1. Identidad institucional y marca

Norma base: **Manual de Identidad Visual Universidad del Cauca 2024** (versión provisional, Centro de Gestión de las Comunicaciones), en cumplimiento de la **Ley 2345 de 2023**.

### 1.1 Restricciones legales e institucionales
- Están **prohibidas las marcas de gobierno** (nacionales, regionales, municipales) y los logos rectorales o de planes de desarrollo.
- **Las dependencias no pueden tener logos propios:** vicerrectorías, centros, facultades, programas, departamentos, **grupos de investigación**, proyectos y celebraciones.
  - Excepciones registradas: Editorial UC, Unicauca Estéreo, Ciudad Libro, Territorio Libro, Amor a la Salud, Trabajo & Bien-estar.
  - **No incluyas logos de grupos** (p. ej. ALL CREATIVE) **como marca gráfica.** Se pueden mencionar en texto.

### 1.2 Logosímbolo
- Se compone del escudo y el nombre "Universidad del Cauca" en EB Garamond. Tiene versión **horizontal** y **vertical**.
- Debe reproducirse **solo desde archivos vectoriales originales**, sin modificaciones.
- **Área de protección:** espacio libre alrededor del logo (unidad X de la retícula). No se ubica ningún elemento gráfico ni fotográfico dentro de ella.
- **Tamaño mínimo** (impreso): vertical, 30 mm de ancho; horizontal, 20 mm de alto. En pantalla, conserva una legibilidad equivalente y nunca lo pongas más pequeño.
- **Ubicación en piezas digitales:** en áreas libres **superiores o inferiores**, nunca sobre fotografías ni fondos poco legibles o de color similar.

### 1.3 Usos incorrectos (prohibidos)
- Deformar el logo vertical u horizontalmente.
- Inclinarlo o rotarlo.
- Omitir elementos.
- Aplicar efectos (sombras, brillos, degradados, contornos).
- Cambiar la tipografía del nombre.
- Usar el escudo sin el nombre "Universidad del Cauca".
- Invadir el área de protección.
- Ponerlo sobre fondos similares a su color.

### 1.4 Arquitectura de marca (encabezados)
- Regla general: **logosímbolo de la Universidad + nombre de la dependencia en Open Sans Bold.**
- **Máximo dos niveles jerárquicos**, incluida la Universidad.
  - Correcto: `Universidad del Cauca` + `Facultad de Ingeniería Electrónica y Telecomunicaciones`.
  - Evitar: Universidad + Facultad + Departamento + Grupo en el encabezado. El departamento, el curso y el docente van en el cuerpo de la portada, no como nivel de marca.
- Si participan más de tres niveles o entidades, usa la fórmula **"Organiza:" / "Apoya:"** con el logo vertical y los nombres en Open Sans.
- Para nombrar programas se omite la palabra "Programa" (p. ej. "Ingeniería Electrónica y Telecomunicaciones").
- Facultades citadas como ejemplo en el manual (no es una lista exhaustiva; usa el nombre oficial completo de la Facultad):
  - Ciencias Naturales, Exactas y de la Educación
  - Ciencias de la Salud
  - Ciencias Humanas y Sociales
  - Ciencias Contables, Económicas y Administrativas
  - Ciencias Agrarias
  - Artes
  - Ingeniería Electrónica y Telecomunicaciones
- **Acreditación:** el texto "ACREDITADA EN ALTA CALIDAD" va a la derecha del logo, con el número de resolución del MEN. Es opcional en material de clase; si se usa, pide el número al usuario y no lo inventes.
- **"Vigilada Mineducación":** solo en piezas que promocionan inscripciones a programas académicos. **No se usa en material de clase.**

### 1.5 Tipografía
| Uso | Fuente | Variantes |
|---|---|---|
| Logosímbolo (no editable) | EB Garamond | Bold |
| Todo el texto: títulos, cuerpo, nombres de dependencias | **Open Sans** | Light, Regular, Medium, Bold |

Respaldo si Open Sans no está disponible: Arial o Helvetica. Avisa al usuario si usas el respaldo.

### 1.6 Color
Los colores institucionales son de **uso obligatorio**. El manual da CMYK y RGB; los valores HEX son conversiones directas desde RGB.

**Institucionales**
| Nombre | RGB | HEX | CMYK |
|---|---|---|---|
| Azul Unicauca | 0, 18, 130 | `#001282` | 100/92/26/11 |
| Rojo Unicauca | 173, 0, 0 | `#AD0000` | 21/100/100/16 |

**Complementarios**
| RGB | HEX | CMYK |
|---|---|---|
| 0, 42, 158 | `#002A9E` | 100/86/7/1 |
| 0, 81, 198 | `#0051C6` | 91/68/0/0 |
| 229, 39, 36 | `#E52724` | 0/93/88/0 |
| 76, 25, 175 | `#4C19AF` | 88/88/0/0 |
| 4, 178, 181 | `#04B2B5` | 74/0/34/0 |
| 22, 168, 225 | `#16A8E1` | 73/14/0/0 |
| 236, 108, 31 | `#EC6C1F` | 0/68/93/0 |
| 248, 174, 21 | `#F8AE15` | 0/36/93/0 |
| 36, 147, 55 | `#249337` | 82/15/100/2 |
| 140, 189, 34 | `#8CBD22` | 53/0/99/0 |

Uso sugerido en diapositivas:
- Azul `#001282` para títulos, barras y fondos de portada o cierre.
- Rojo `#AD0000` para acentos y énfasis puntual.
- Complementarios para gráficos y categorías.
- Fondo de contenido blanco o gris muy claro.

### 1.7 Presentaciones (PowerPoint y equivalentes)
- **Prohibido alterar la plantilla oficial.**
- Diseño **simple y sobrio**, con **portada** y **cierre** estandarizados.
- **Íconos** sencillos y relacionados con el contenido.
- **Fotografías** de alta calidad, preferiblemente propias y silueteadas. Evita los bancos de imágenes genéricos.
- **Jerarquía tipográfica clara.** Los textos largos se dividen en varias láminas (formato "carrusel").

### 1.8 Video y audiovisual
- **El logo nunca va al inicio. Va siempre al cierre:** versión vertical, centrada, sobre fondo de un solo color.
- Los pisadores (créditos en pantalla) muestran el nombre completo y, debajo, el cargo o la institución.
- Formato horizontal de referencia: 1920 × 1080.

### 1.9 Documentos y papelería
- **Hoja membreteada:**
  - Encabezado con el logo y el nombre de la dependencia (máximo dos niveles).
  - Pie con "Acreditada en Alta Calidad" a la izquierda, datos de contacto al centro y logos de Icontec a la derecha.
  - No alterarla.
- **Firma institucional de correo:** se genera en https://tic.unicauca.edu.co/firmasunicauca/ y no se modifica.

---

## 2. Criterios pedagógicos

### 2.1 Marco institucional
- **PEI (misión):** Unicauca se define como un *proyecto cultural* con compromiso con el desarrollo social mediante una **educación crítica, responsable y creativa**. El lema es *"Posteris lumen moriturus edat"*.
  - Favorece casos del contexto regional (Cauca, suroccidente colombiano), la interculturalidad y la reflexión ética.
- **Resultados de aprendizaje (RA):** son centrales en el aseguramiento de la calidad (Decreto 1330 de 2019, Acuerdo CESU 02 de 2020, Guía de Condiciones de Calidad de Unicauca).
- **Modalidad virtual o híbrida:** la Circular 4-12.2/06 de Vicerrectoría Académica (6 de febrero de 2025) pide:
  - Organización en **módulos o unidades temáticas**.
  - Materiales digitales en **formatos variados según el diseño instruccional**.
  - Adaptación a **distintos estilos de aprendizaje**.
  - Espacios de interacción síncrona y asíncrona.
  - Evaluación con **retroalimentación continua**.
  - Criterios de **calidad, accesibilidad y pertinencia**.

### 2.2 Estructura recomendada de una presentación de clase
1. **Portada** (de la plantilla): Universidad + Facultad / curso / unidad o tema / docente / periodo académico.
2. **Resultado(s) de aprendizaje** de la sesión, con verbo observable (Bloom): "Al finalizar, el estudiante podrá…". Vincúlalos al RA del curso con `[COMPLETAR: RA del curso]` si no se conoce.
3. **Agenda o ruta** de la sesión.
4. **Activación** de saberes previos o pregunta problematizadora.
5. **Desarrollo** por bloques:
   - Concepto → ejemplo → aplicación.
   - Una idea por lámina.
   - Máximo unas 6 líneas o 40 palabras por lámina; lo demás va a notas del orador.
6. **Actividad** práctica o de verificación (pregunta, ejercicio, caso, mini-quiz).
7. **Síntesis** o conclusiones.
8. **Referencias** (normas APA o IEEE, según el área).
9. **Cierre** (de la plantilla).

### 2.3 Principios didácticos
- Coherencia entre el RA, el contenido, la actividad y la evaluación (alineamiento constructivo).
- Ejemplos contextualizados (regionales y de la profesión) y variedad de formatos: texto, diagrama, video, simulación.
- Usa las **notas del orador** para la explicación extendida. La lámina es apoyo, no un documento.
- Lenguaje claro y preciso; define los términos técnicos la primera vez que aparecen.

---

## 3. Criterios académicos, legales y de inclusión

### 3.1 Propiedad intelectual (Acuerdo 008 de 1999, modificado por el Acuerdo Superior 004 de 2018)
- **Cita todas las fuentes** de texto, figuras, tablas y datos, con un crédito bajo cada figura ajena.
- Prefiere imágenes propias, de dominio público o con licencia abierta (Creative Commons), indicando autor y licencia.
- No reproduzcas fragmentos extensos de obras protegidas.
- Incluye en el cierre o en los créditos la autoría del material y una licencia sugerida, p. ej. `© [Año] [Docente], Universidad del Cauca. CC BY-NC-SA 4.0`. Confirma la licencia con el usuario.
- Si se usó IA para generar el contenido, sugiere una nota de transparencia, según lo que decida el docente.

### 3.2 Inclusión y accesibilidad (Acuerdo Superior 086 de 2021, Política de Educación Superior Inclusiva)
- **Contraste** de texto al menos 4.5:1 (WCAG AA). Azul `#001282` sobre blanco cumple; evita el rojo sobre azul.
- **Tamaño de letra** en proyección: títulos ≥ 28 pt y cuerpo ≥ 18 pt.
- **Texto alternativo** en todas las imágenes y gráficos.
- No transmitas información solo con color; añade etiquetas o patrones.
- **Subtítulos** en todo video; transcripción cuando sea posible.
- Orden de lectura lógico; usa los layouts de la plantilla, no cuadros de texto sueltos.
- Lenguaje incluyente y enfoque diferencial: diversidad étnica, cultural y de género.

---

## 4. Plantilla de prompt interno (para el agente)

```
Genera [tipo de material] para el curso [curso], unidad [unidad], tema [tema],
de la Facultad [facultad], Universidad del Cauca. Docente: [nombre]. Periodo: [periodo].
RA de la sesión: [RA o "proponer"]. Nivel: [pregrado/posgrado]. Duración: [min].
Modalidad: [presencial/virtual/híbrida].
Usa la plantilla de ./plantillas_unicauca/[archivo] sin alterarla.
Aplica las condiciones de condiciones_material_unicauca.md.
```

---

## 5. Lista de verificación final (obligatoria antes de entregar)

**Marca**
- [ ] Se usó la plantilla oficial de `./plantillas_unicauca/` sin modificarla (o se avisó que no existe).
- [ ] El logo es vectorial original, arriba o abajo, con el área de protección libre, sin efectos y por encima del tamaño mínimo.
- [ ] El encabezado tiene máximo dos niveles (Universidad + Facultad), en Open Sans Bold.
- [ ] No hay logos de grupos, dependencias ni marcas de gobierno.
- [ ] Colores dentro de la paleta: azul `#001282`, rojo `#AD0000` y complementarios.
- [ ] Tipografía Open Sans en todo el texto.
- [ ] Hay portada y cierre estandarizados; en video, el logo solo al cierre.
- [ ] No aparece "Vigilada Mineducación" en material de clase.

**Pedagogía**
- [ ] El RA de la sesión está declarado y alineado con las actividades.
- [ ] Hay estructura por unidad o módulo, con agenda, actividad y síntesis.
- [ ] Una idea por lámina, texto breve y notas del orador completas.

**Académico e inclusión**
- [ ] Todas las fuentes están citadas y las figuras ajenas tienen crédito y licencia.
- [ ] Hay créditos de autoría y licencia en el cierre.
- [ ] El contraste es adecuado, todas las imágenes tienen texto alternativo y los videos tienen subtítulos.
- [ ] No hay datos inventados; los pendientes están marcados con `[COMPLETAR: ...]`.

---

## 6. Contacto y fuentes

- Dudas de marca o solicitud de plantillas oficiales: **comunicaciones@unicauca.edu.co** (Centro de Gestión de las Comunicaciones).

**Fuentes**
- [Manual de Identidad Visual Unicauca 2024](https://www.unicauca.edu.co/wp-content/uploads/2024/08/Manual-de-Identidad-Visual_Unicauca_V2024-1.pdf)
- [Circular sobre el nuevo Manual de Identidad Visual (Ley 2345 de 2023), 22 de octubre de 2024](https://betaportal.unicauca.edu.co/archivos/publicos/DOC_671ac72987efc0_02702878.pdf)
- [Circular 4-12.2/06 de Vicerrectoría Académica: lineamientos para modalidad virtual o híbrida, 6 de febrero de 2025](https://unicauca.edu.co/archivos/publicos/DOC_67aa52d7295248_23254312.pdf)
- [Guía de Condiciones de Calidad para Registro Calificado](https://portalantiguo.unicauca.edu.co/prlvmen/sites/default/files/procesos/PE-GS-4-OD-2%20Gu%C3%ADa%20Condiciones%20de%20Calidad%20Registro%20Calificado%20Pregrado%20-%20Posgrado%20V1.doc)
- [Proyecto de actualización del PEI](https://portal.unicauca.edu.co/versionP/sites/default/files/files/Proyecto_Acuerdo_Actualizacion_PEI_Unicauca.pdf)
- [Acuerdo Superior 086 de 2021: Política de Educación Superior Inclusiva](https://www.unicauca.edu.co/wp-content/uploads/2024/04/Acuerdo-Superior-086.pdf)
- [Acuerdo Superior 004 de 2018: Estatuto de Propiedad Intelectual](https://unicauca.edu.co/wp-content/uploads/2024/08/ACUERDO-SUPERIOR-004-DE-2018-POR-EL-CUAL-SE-MODIFICA-Y-ADICIONA-EL-ACUERDO-008-DE-1999-O-ESTATUTO-SOBRE-LA-PROPIEDAD-INTELECTUAL-EN-LA-UNIVERSIDAD-DEL-CAUCA.pdf)
- [Circular sobre la firma institucional](https://www.unicauca.edu.co/archivos/publicos/DOC_6913351e39b871_43208337.pdf)

> Nota: el manual de identidad es una versión **provisional** y puede cambiar. Verifica que esté vigente antes de piezas oficiales de alto impacto.
