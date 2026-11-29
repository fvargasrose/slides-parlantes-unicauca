# Dónde desplegar las clases

Cada clase es **un solo archivo HTML**. No necesita servidor ni base de datos.
Primero: `python nucleo/herramientas/preparar_despliegue.py proyectos/<curso>` (reúne los archivos y avisa de problemas; no publica).

| Opción | Cuándo conviene | Quién puede ver | Ojo |
|---|---|---|---|
| **Archivo local** | Revisar o proyectar en clase | Quien tenga el archivo | Se abre con doble clic; si trae voz grabada, suena sin internet (sin conexión, el texto usa Arial si Open Sans no está instalada) |
| **Moodle** (recurso «Archivo») | El curso está en el Campus Virtual y solo deben verlo los matriculados | Matriculados | Configure «Abrir» o «Forzar descarga» y pruébelo como estudiante; algunos sitios limitan el tamaño o bloquean HTML. Para que funcionen el índice y el paso entre clases, súbalas juntas (recurso «Carpeta» o paquete) y compruébelo |
| **Cloudflare Pages** *(recomendada para web abierta)* | Enlace estable para compartir; así están los ejemplos publicados | Cualquiera con el enlace | Límite de 25 MB por archivo |
| **GitHub Pages** | Si ya usa GitHub | Público | En cuentas gratuitas el repositorio debe ser público |
| **Netlify** (arrastrar la carpeta) | Publicación rápida sin terminal | Cualquiera con el enlace | Requiere cuenta |

Los planes y límites de cada servicio cambian: confírmelos en su sitio antes de decidir.

## Antes de publicar
- No hay datos personales, notas, exámenes ni respuestas.
- Las imágenes ajenas tienen permiso para publicarse (no basta con citarlas).
- No quedan `[COMPLETAR]` (o el docente acepta que se vean).
- El docente dio permiso explícito. Un sitio público puede quedar copiado o indexado aunque después se borre.

## Cloudflare Pages
Con la cuenta del docente; el inicio de sesión lo hace el docente. Requiere Node.js.
```
npx wrangler@latest login
npx wrangler@latest pages project create <nombre-del-proyecto> --production-branch main
cd proyectos/<curso>/salida/despliegue
npx wrangler@latest pages deploy . --project-name <nombre-del-proyecto> --branch main
```
Para actualizar: repita `preparar_despliegue.py` y `pages deploy`. Si `project create` indica que Pages se delega a Workers, lea el mensaje y la documentación vigente antes de forzar nada.
