# Slides parlantes · Universidad del Cauca

Paquete para crear **clases de diapositivas parlantes** de cualquier asignatura (pensado para Ingeniería en Inteligencia Artificial y Ciencia de Datos) con ayuda de un asistente de IA.

Las slides parlantes funcionan como **videos interactivos que no requieren renderizado**: cada clase es un archivo HTML que, al abrirse en el navegador, narra con voz sintética, muestra subtítulos y mueve en vivo un puntero sobre lo que explica. El estudiante puede pausar, saltar, repetir y cambiar la velocidad. Para corregir una frase no se vuelve a producir un video: se reconstruye la clase y solo se regenera el audio nuevo.

**Cumple con la impronta Unicauca** ([alcance](#impronta-unicauca)).

## Guía de uso
📘 [**PDF**](guia/Guia_de_uso_slides_parlantes.pdf) · 📝 [**Word**](guia/Guia_de_uso_slides_parlantes.docx) — explicación con imágenes, instalación y paso a paso.

## Ejemplos en línea
- [Introducción a la Ciencia de Datos · clases parlantes](https://ing-ia-clases-parlantes-curso-ciencia-datos.pages.dev)
- [Lectura y Escritura · clases parlantes](https://ing-ia-clases-parlantes-curso-lectura-y-escritura.pages.dev)

En el repositorio: [`ejemplos/`](ejemplos/) (clase de Ciencia de Datos con su código fuente, y la clase corta del controlador PID). GitHub no ejecuta los HTML: descargue el paquete y ábralos con doble clic.

## Antes de empezar (obligatorio)
- **Instale en su computador un agente de IA**: Claude Code, Antigravity, Codex u otro. Un chat web no sirve. Instalación y comandos: sección 5 de la guía.
- **Ponga la documentación de la asignatura en `documentacion/`**: sin ella el agente no crea el material. Qué documentos entregar: sección 6 de la guía.

## Uso en 4 pasos
1. Descargue el paquete (botón **Code → Download ZIP**, o `git clone`) e instale los requisitos.
2. Pegue su material en [`documentacion/<su-asignatura>/`](documentacion/LEEME.md).
3. Abra la carpeta con su asistente de IA (Claude Code, Codex, Antigravity u otro que lea archivos y ejecute comandos) y escriba: **«Lee agente.md y empecemos»**.
4. Responda las **3 rondas de preguntas**, revise las diapositivas (PPTX) y el guion (Word), y **apruebe** para generar las slides parlantes.

```
material → 3 rondas de preguntas → PPTX + guion Word → revisión ⟲ → aprobación → slides parlantes → despliegue
```

## Requisitos
Python 3.9+, Node.js (LTS), Chrome o Edge, internet (asistente de IA y voz).
```
python -m pip install -r requirements.txt
python nucleo/herramientas/diagnostico.py --voz
```

## Contenido
| Carpeta o archivo | Para qué |
|---|---|
| `agente.md` | Instrucciones del agente: lo primero que lee el asistente |
| `documentacion/` | Aquí pega el docente su material |
| `proyectos/` | Aquí quedan los cursos que se construyen |
| `guia/` | Guía de uso en Word y PDF |
| `ejemplos/` | Clases de referencia |
| `nucleo/` | Motor, reproductor, herramientas, plantilla Unicauca y documentación técnica |

## Versión futura
Lo anotado para más adelante está en [VERSION_FUTURA.md](VERSION_FUTURA.md).

## Impronta Unicauca
El paquete está diseñado para cumplir las [condiciones de material académico Unicauca](nucleo/unicauca/condiciones_material_unicauca.md), compiladas a partir del Manual de Identidad Visual 2024 (versión provisional): fondos de la plantilla oficial sin modificar, portada y cierre oficiales, paleta institucional, Open Sans, encabezado Universidad + Facultad, textos alternativos, subtítulos y créditos.

Alcance: cada clase genera un informe `verificacion_unicauca.md` con **comprobaciones automáticas** y puntos de **revisión manual** (logo y área de protección, contraste, ausencia de otros logos, aspectos pedagógicos) que debe confirmar el docente. El escudo es el que ya viene en los fondos de la plantilla (imagen PNG/JPG; no se dispone del vectorial). Las diapositivas cargan Open Sans desde Google Fonts (sin internet se ven en Arial) y las gráficas la usan solo si está instalada en el equipo que construye. No es una certificación oficial de la Universidad.

## Privacidad
El material se envía al servicio de IA que use el docente. El texto del guion se envía a Microsoft para generar la voz. No incluya datos personales.

## Pruebas
Herramientas probadas en Linux y Windows. Ver el estado en [`ESTADO_PRUEBAS.md`](ESTADO_PRUEBAS.md).

## Autoría y licencia
Hermes Fabian Vargas, Universidad del Cauca. Licencia pendiente de definir: ver [LICENCIA.md](LICENCIA.md).
