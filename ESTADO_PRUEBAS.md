# Estado de las pruebas (29-11-2026)

| Prueba | Linux (Ubuntu 22.04) | Windows 11 | Mac |
|---|---|---|---|
| `diagnostico.py --voz` | ✅ | ✅ (Python 3.12, Node 26, Chrome) | sin probar |
| Revisión sin voz: PPTX + Word, 66 marcas, 0 errores Unicauca | ✅ | ✅ | sin probar |
| Bloqueo: no hay voz sin aprobación | ✅ | no se probó el rechazo (sí aprobar y generar) | sin probar |
| Clase final con voz (125/125 frases) y PPTX + Word finales | ✅ | ✅ | sin probar |
| Ejemplo PID: 90 marcas | ✅ | ✅ | sin probar |
| Prueba de voz del navegador (simulada) y captura de una marca | ✅ | ✅ | sin probar |
| Extracción de Word, PDF, PPTX e imágenes | ✅ | ✅ (PDF con pypdf) | sin probar |
| Leer cambios y comentarios hechos en el Word | ✅ (editado por programa) | sin probar | sin probar |
| Plantilla de curso nuevo (revisión) | ✅ | sin probar | sin probar |

## No probado
- La **conversación completa** con `agente.md` (3 rondas con un docente y un material real) en ningún asistente.
- Codex, Antigravity u otros asistentes.
- Microsoft Edge como navegador sin ventana (en Windows se usó Chrome).
- Abrir el PPTX y el Word generados en Microsoft Office.
- Escuchar el audio: las pruebas comprueban que se genera, no cómo suena.
- La publicación en cualquiera de los servicios de despliegue con esta versión.
