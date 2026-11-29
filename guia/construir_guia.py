#!/usr/bin/env python3
"""Genera la guía de uso (Word y, si hay LibreOffice, PDF). Uso: python guia/construir_guia.py"""
import os, shutil, subprocess
import docx, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from PIL import Image, ImageDraw, ImageFont
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

AQUI = os.path.dirname(os.path.abspath(__file__)); IMG = os.path.join(AQUI, 'img')
AZUL, ROJO = '#001282', '#AD0000'
REPO = 'https://github.com/fvargasrose/slides-parlantes-unicauca'
EJ1 = 'https://ing-ia-clases-parlantes-curso-ciencia-datos.pages.dev'
EJ2 = 'https://ing-ia-clases-parlantes-curso-lectura-y-escritura.pages.dev'
def p_(n): return os.path.join(IMG, n)


# ---------- imágenes dibujadas ----------
def caja(ax, x, y, w, h, t, color, fs=11, relleno='white', tc='#222222'):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.3,rounding_size=1.5', fc=relleno, ec=color, lw=2.2))
    ax.text(x + w / 2, y + h / 2, t, ha='center', va='center', fontsize=fs, color=tc, linespacing=1.3)


def flujo():
    fig, ax = plt.subplots(figsize=(9, 4.6)); ax.set_xlim(0, 100); ax.set_ylim(0, 52); ax.axis('off')
    fila1 = [('1. Pegar el\nmaterial', AZUL), ('2. «Lee agente.md\ny empecemos»', AZUL), ('3. Tres rondas\nde preguntas', '#4C19AF'), ('4. Diapositivas\n+ guion (sin voz)', '#0051C6')]
    fila2 = [('8. Desplegar\n(opcional)', '#249337'), ('7. Slides\nparlantes', '#249337'), ('6. Usted\naprueba', ROJO), ('5. Usted revisa\ny pide cambios', '#EC6C1F')]
    for i, (t, c) in enumerate(fila1):
        caja(ax, 1 + i * 25.5, 33, 20, 14, t, c)
        if i < 3: ax.annotate('', (26 + i * 25.5, 40), (22 + i * 25.5, 40), arrowprops=dict(arrowstyle='-|>', lw=2, color=AZUL))
    for i, (t, c) in enumerate(fila2):
        caja(ax, 1 + i * 25.5, 5, 20, 14, t, c)
        if i < 3: ax.annotate('', (22 + i * 25.5, 12), (26 + i * 25.5, 12), arrowprops=dict(arrowstyle='-|>', lw=2, color=AZUL))
    ax.annotate('', (87.5, 20), (87.5, 32), arrowprops=dict(arrowstyle='-|>', lw=2, color=AZUL))
    ax.text(87.5, 1, 'repetir 4 y 5 hasta estar conforme', ha='center', fontsize=9, color='#555555')
    fig.tight_layout(pad=.2); fig.savefig(p_('flujo.png'), dpi=190); plt.close(fig)


def comparacion():
    fig, ax = plt.subplots(figsize=(9, 3.4)); ax.set_xlim(0, 100); ax.set_ylim(0, 40); ax.axis('off')
    ax.text(2, 36, 'Video tradicional', fontsize=12, fontweight='bold', color=ROJO)
    ax.text(2, 15.5, 'Slides parlantes', fontsize=12, fontweight='bold', color=AZUL)
    for y, color, pasos in ((22, ROJO, ['Guion', 'Grabar', 'Editar', 'Renderizar', 'Archivo de video']),
                            (2, AZUL, ['Guion y\ndiapositivas', 'Generar la voz\npor frases', 'Un archivo\nHTML', 'El navegador anima\nen el momento'])):
        n = len(pasos); w = (96 - (n - 1) * 4) / n
        for i, t in enumerate(pasos):
            x = 2 + i * (w + 4); caja(ax, x, y, w, 10, t, color, 10)
            if i < n - 1: ax.annotate('', (x + w + 3.7, y + 5), (x + w + .5, y + 5), arrowprops=dict(arrowstyle='-|>', lw=1.8, color=color))
    fig.tight_layout(pad=.2); fig.savefig(p_('comparacion.png'), dpi=190); plt.close(fig)


def fuente(n, negrita=False, mono=False):
    base = 'DejaVuSansMono' if mono else 'DejaVuSans'
    for f in (f'{base}{"-Bold" if negrita else ""}.ttf', f'/usr/share/fonts/truetype/dejavu/{base}{"-Bold" if negrita else ""}.ttf',
              'consola.ttf' if mono else ('arialbd.ttf' if negrita else 'arial.ttf')):
        try: return ImageFont.truetype(f, n)
        except OSError: pass
    return ImageFont.load_default()


def carpetas():
    L = [('slides-parlantes-unicauca/', 0, False), ('agente.md          ← lo lee el asistente', 1, False), ('documentacion/     ← AQUÍ pega usted su material', 1, True),
         ('redes_neuronales/', 2, True), ('programa.pdf', 3, False), ('semana1/   apuntes.docx  clase.pptx  figura.png', 3, False), ('semana2/   capitulo.pdf  datos.csv', 3, False),
         ('proyectos/         ← aquí aparecen los resultados', 1, False), ('guia/   ejemplos/   nucleo/', 1, False)]
    im = Image.new('RGB', (1500, 90 + 68 * len(L)), 'white'); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, 1492, im.height - 8], 24, outline=AZUL, width=4)
    for i, (t, nivel, dest) in enumerate(L):
        x, y = 55 + 75 * nivel, 52 + 68 * i
        if dest: d.rounded_rectangle([x - 18, y - 10, 1450, y + 48], 10, fill='#FFF1CC')
        d.text((x, y), t, font=fuente(30, dest, True), fill='#111111')
    im.save(p_('carpetas.png'))


def chat(nombre, burbujas):
    """Esquema ilustrativo de la conversación (no es una captura de ninguna herramienta)."""
    f, fb = fuente(28), fuente(22, True)
    alto = 70 + sum(56 + 42 * len(t.split('\n')) + 24 for _, t in burbujas)
    im = Image.new('RGB', (1500, alto), '#F2F2F2'); d = ImageDraw.Draw(im)
    d.text((30, 18), 'ESQUEMA ILUSTRATIVO — el aspecto cambia según la herramienta', font=fb, fill='#555555')
    y = 66
    for quien, t in burbujas:
        ls = t.split('\n'); h = 56 + 42 * len(ls); yo = quien == 'Usted'
        x0, x1 = (480, 1470) if yo else (30, 1260)
        d.rounded_rectangle([x0, y, x1, y + h], 22, fill=AZUL if yo else 'white', outline=AZUL, width=3)
        d.text((x0 + 28, y + 14), quien, font=fb, fill='#F8AE15' if yo else ROJO)
        for i, l in enumerate(ls):
            d.text((x0 + 28, y + 46 + 42 * i), l, font=f, fill='white' if yo else '#222222')
        y += h + 24
    im.save(p_(nombre))


def reproductor():
    """Captura real del reproductor con números sobre los controles."""
    im = Image.open(p_('marca_histograma.png')).convert('RGB'); d = ImageDraw.Draw(im)
    for n, (x, y) in enumerate([(636, 300), (62, 912), (190, 912), (272, 912), (697, 912), (905, 912), (1470, 912), (1515, 912), (1562, 912)], 1):
        d.ellipse([x - 23, y - 23, x + 23, y + 23], fill=ROJO, outline='white', width=3)
        d.text((x, y), str(n), font=fuente(28, True), fill='white', anchor='mm')
    im.save(p_('reproductor_numerado.png'))


# ---------- documento ----------
d = None
def H(t, n=1): return d.add_heading(t, n)
def P(t='', negrita=False):
    p = d.add_paragraph(); partes = t.split('**')
    for i, s in enumerate(partes):
        r = p.add_run(s); r.bold = negrita or i % 2 == 1
    return p
def B(items, estilo='List Bullet'):
    for t in items:
        p = d.add_paragraph(style=estilo)
        for i, s in enumerate(t.split('**')): p.add_run(s).bold = i % 2 == 1
def num(items):
    for i, t in enumerate(items, 1):
        p = d.add_paragraph(); p.paragraph_format.left_indent = Inches(.35); p.paragraph_format.first_line_indent = Inches(-.25)
        p.add_run(f'{i}.  ').bold = True
        for k, s in enumerate(t.split('**')): p.add_run(s).bold = k % 2 == 1
def sombrear(celda, color):
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:fill'), color); celda._tc.get_or_add_tcPr().append(s)
def codigo(t):
    tb = d.add_table(rows=1, cols=1); tb.style = 'Table Grid'; c = tb.rows[0].cells[0]; sombrear(c, 'F2F2F2')
    r = c.paragraphs[0].add_run(t); r.font.name = 'Consolas'; r.font.size = Pt(9.5)
    d.add_paragraph().paragraph_format.space_after = Pt(0)
def tabla(filas, anchos):
    tb = d.add_table(rows=len(filas), cols=len(filas[0])); tb.style = 'Table Grid'; tb.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, f in enumerate(filas):
        for j, v in enumerate(f):
            c = tb.rows[i].cells[j]; c.width = Inches(anchos[j]); c.text = ''
            r = c.paragraphs[0].add_run(v); r.font.size = Pt(10); r.bold = i == 0
            if i == 0: sombrear(c, '001282'); r.font.color.rgb = RGBColor(255, 255, 255)
    tr = tb.rows[0]._tr.get_or_add_trPr(); h = OxmlElement('w:tblHeader'); h.set(qn('w:val'), 'true'); tr.append(h)
    d.add_paragraph().paragraph_format.space_after = Pt(0)
def figura(archivo, pie, alt, ancho=6.3):
    p = d.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.keep_with_next = True
    s = p.add_run().add_picture(p_(archivo), width=Inches(ancho))
    s._inline.docPr.set('descr', alt)
    c = d.add_paragraph(pie, style='Caption'); c.alignment = WD_ALIGN_PARAGRAPH.CENTER
def enlace(texto, url):
    p = d.add_paragraph(style='List Bullet'); p.add_run(texto + ': ')
    rid = p.part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
    h = OxmlElement('w:hyperlink'); h.set(qn('r:id'), rid); r = OxmlElement('w:r'); rp = OxmlElement('w:rPr')
    c = OxmlElement('w:color'); c.set(qn('w:val'), '0051C6'); u = OxmlElement('w:u'); u.set(qn('w:val'), 'single'); rp.append(c); rp.append(u)
    t = OxmlElement('w:t'); t.text = url; r.append(rp); r.append(t); h.append(r); p._p.append(h)
def salto(): d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def documento():
    global d
    d = docx.Document(); s = d.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    s.left_margin = s.right_margin = Inches(.95); s.top_margin = s.bottom_margin = Inches(.85)
    st = d.styles['Normal']; st.font.name = 'Open Sans'; st.font.size = Pt(10.5); st.paragraph_format.space_after = Pt(6)
    for nombre, tam, color in (('Title', 26, '001282'), ('Heading 1', 16, '001282'), ('Heading 2', 12.5, 'AD0000'), ('Caption', 9, '555555')):
        e = d.styles[nombre]; e.font.name = 'Open Sans'; e.font.size = Pt(tam); e.font.color.rgb = RGBColor.from_string(color)
        rf = e.element.get_or_add_rPr().get_or_add_rFonts()
        for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
            rf.attrib.pop(qn(a), None)
    d.core_properties.title = 'Guía de uso · Slides parlantes · Universidad del Cauca'
    d.core_properties.author = 'Hermes Fabian Vargas'
    # número de página
    fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fp.add_run('Slides parlantes · Universidad del Cauca · ').font.size = Pt(8.5)
    f = OxmlElement('w:fldSimple'); f.set(qn('w:instr'), 'PAGE'); fp._p.append(f)

    d.add_paragraph('Guía de uso · Slides parlantes', style='Title')
    P('**Universidad del Cauca** · Facultad de Ingeniería Electrónica y Telecomunicaciones\nAutor del paquete: Hermes Fabian Vargas · Para docentes de Ingeniería en Inteligencia Artificial y Ciencia de Datos y de otras asignaturas.')
    figura('portada_ejemplo.png', 'Figura 1. Portada de una clase real generada con el paquete (plantilla oficial Unicauca).', 'Portada azul con el escudo de la Universidad del Cauca, la facultad, el título Explorar los datos, el curso y el docente.', 6.0)
    P('**Cumple con la impronta Unicauca.** El alcance de esta afirmación está en la sección 13.')
    P('**Antes de empezar, dos cosas son obligatorias:** (1) un **agente de IA instalado en su computador** (Claude Code, Antigravity, Codex u otro; sección 5) y (2) la **documentación de su asignatura pegada en la carpeta documentacion/** (sección 6). Sin documentación el agente no crea el material.')
    P('**Contenido:** 1. Qué son · 2. Ejemplos · 3. Qué necesita · 4. Instalar el paquete · 5. Instalar el agente de IA · 6. Documentación obligatoria · 7. Qué ejecutar · 8. Las tres rondas · 9. Revisar y aprobar · 10. Usar la clase · 11. Desplegar · 12. Problemas frecuentes · 13. Impronta, privacidad y licencia.')
    salto()

    H('1. ¿Qué son las slides parlantes?')
    P('Son **videos interactivos que no requieren renderizado**. Cada clase es un solo archivo HTML que se abre en el navegador: una voz sintética narra cada diapositiva, aparecen subtítulos con la palabra actual resaltada y un puntero (flecha, láser, foco o zoom) señala en las gráficas y diagramas lo que se está diciendo.')
    P('Se ven como un video, pero técnicamente no lo son: no existe un archivo de video. El navegador dibuja y anima la clase en el momento.')
    figura('comparacion.png', 'Figura 2. Un video se renderiza; las slides parlantes se reproducen directamente.', 'Dos flujos. Video: guion, grabar, editar, renderizar y archivo de video. Slides parlantes: guion y diapositivas, voz por frases, un archivo HTML y el navegador anima en el momento.')
    tabla([['', 'Video tradicional', 'Slides parlantes'],
           ['Corregir una frase', 'Volver a editar y renderizar', 'Reconstruir; solo se genera el audio de las frases nuevas'],
           ['Peso', 'Suele ser grande', 'El ejemplo de 15 diapositivas (≈ 11 min) pesa unos 6 MB'],
           ['El estudiante puede', 'Pausar y adelantar', 'Además: saltar por diapositivas, repetir una, ir a mano y volver al índice'],
           ['Texto y gráficas', 'Fijos en la imagen', 'Diapositivas nítidas en cualquier tamaño de pantalla']], [1.5, 1.9, 3.0])
    figura('reproductor_numerado.png', 'Figura 3. Reproductor (captura real). Los números se explican en la tabla.', 'Diapositiva con un histograma; un foco amarillo resalta la barra de 20 estudiantes. Debajo, la barra de controles numerada del 2 al 9.')
    tabla([['N.º', 'Qué es'], ['1', 'Foco que señala lo que el guion está nombrando'], ['2', 'Índice de las clases'], ['3', 'Diapositiva anterior (en la primera, clase anterior)'],
           ['4', 'Reproducir o pausar (barra espaciadora)'], ['5', 'Modo automático o manual'], ['6', 'Velocidad'], ['7', 'Subtítulos (tecla C)'], ['8', 'Mostrar u ocultar puntero y foco (P)'], ['9', 'Pantalla completa (F)']], [.6, 5.0])

    H('2. Dónde ver ejemplos')
    P('Cursos ya publicados (ábralos en Edge o Chrome y pulse ▶):')
    enlace('Introducción a la Ciencia de Datos', EJ1); enlace('Lectura y Escritura', EJ2)
    figura('web_datos.png', 'Figura 4. Índice publicado del curso de Ciencia de Datos.', 'Página con cuatro clases, una por semana.', 5.4)
    figura('web_lectura.png', 'Figura 5. Índice publicado del curso de Lectura y Escritura.', 'Página con veinte clases agrupadas por semana.', 5.4)
    P('Son los cursos tal como se publicaron; el de Ciencia de Datos todavía muestra el periodo como [COMPLETAR]. Se crearon con versiones anteriores de este sistema.')
    P('Dentro del paquete, carpeta **ejemplos/**:')
    B(['**curso_ejemplo_ciencia_datos/**: una clase completa con voz grabada (salida/clases_html/) y todo su código fuente (curso.json, guion.py, figuras.py).',
       '**ejemplo_PID/**: una clase corta del controlador PID, con la voz del navegador.'])
    enlace('Repositorio del paquete', REPO)
    figura('diapositiva_ejemplo.png', 'Figura 6. Una diapositiva de contenido: poco texto, una gráfica que se explica con la voz.', 'Diagrama de caja de horas de estudio sobre la plantilla Unicauca.', 5.6)

    H('3. Qué necesita')
    tabla([['Requisito', 'Para qué', 'Dónde'], ['OBLIGATORIO: un agente de IA instalado en su computador', 'Es quien hace las preguntas y construye', 'Sección 5'],
           ['OBLIGATORIO: documentación de la asignatura en documentacion/', 'Es la base del material', 'Sección 6'],
           ['Python 3.9 o posterior', 'Figuras, Word, PowerPoint y voz', 'python.org/downloads'], ['Node.js (versión LTS)', 'Armar el archivo HTML', 'nodejs.org'],
           ['Google Chrome o Microsoft Edge', 'Capturas y comprobaciones', 'google.com/chrome'], ['Internet', 'El asistente de IA y la voz', ''],
           ['Word y PowerPoint, o LibreOffice', 'Revisar el guion y las diapositivas', '']], [2.5, 2.4, 1.5])
    P('Los asistentes de IA pueden requerir cuenta, suscripción o pago según el proveedor.')

    H('4. Instalar el paquete y sus requisitos (una sola vez)')
    num([f'Descargue el paquete: en la página del repositorio, botón **Code → Download ZIP**, y descomprímalo en una carpeta suya. (Si sabe usar git: git clone {REPO}.git)',
         'Instale Python (en Windows marque **Add python.exe to PATH**), Node.js LTS y, si no tiene, Chrome.',
         'Abra una terminal **dentro de la carpeta del paquete** y ejecute los comandos de su sistema.'])
    P('Windows (PowerShell):', True); codigo('py -m pip install -r requirements.txt\npy nucleo\\herramientas\\diagnostico.py --voz')
    P('Linux y Mac:', True); codigo('python3 -m pip install -r requirements.txt\npython3 nucleo/herramientas/diagnostico.py --voz')
    P('Debe terminar con **«Todo listo»**. Si su sistema no permite instalar paquetes con pip (entorno gestionado), use un entorno virtual o pida ayuda al asistente. También puede pedirle que haga esta instalación; revise y apruebe cada comando.')

    H('5. Instale un agente de IA en su computador (obligatorio)')
    P('**Le recomendamos instalar localmente un agente de IA**, como **Claude Code**, **Antigravity** o **Codex**. «Local» significa que el programa se instala en su computador y puede abrir la carpeta del paquete, leer y escribir archivos y ejecutar comandos. **Un chat en la página web (ChatGPT, Claude o Gemini en el navegador) no sirve** para este proceso. El modelo de IA funciona en los servidores del proveedor: se necesita internet y una cuenta.')
    P('**Basta con instalar uno.** Cada uno ofrece aplicación de escritorio (con ventanas) o versión de terminal. Si no suele usar la terminal, empiece por la aplicación.')
    P('Pasos y comandos tomados de las páginas oficiales el 29-11-2026. Pueden cambiar: si algo difiere, siga la página oficial. Copie los comandos solo de esta guía o de esas páginas.')

    H('Opción A · Claude Code (Anthropic)', 2)
    P('**Cuenta:** requiere plan Pro, Max, Ultra, Team o Enterprise, o una cuenta de Console. El plan gratuito no lo incluye. **Equipo:** Windows 10 (1809) o posterior, macOS 13 o posterior, o Linux (p. ej. Ubuntu 20.04+); 4 GB de RAM o más.')
    P('**Aplicación de escritorio** (Windows y Mac): descárguela desde la página oficial, instálela, inicie sesión y entre en la pestaña **Code**.')
    P('**Terminal · Windows (PowerShell):**'); codigo('irm https://claude.ai/install.ps1 | iex')
    P('**Terminal · Mac y Linux:**'); codigo('curl -fsSL https://claude.ai/install.sh | bash')
    P('Compruebe con claude --version. La primera vez que ejecute claude se abrirá el navegador para iniciar sesión.')
    enlace('Instrucciones oficiales', 'https://code.claude.com/docs/en/setup')

    H('Opción B · Antigravity (Google)', 2)
    P('**Cuenta:** cuenta personal de Google (hay planes Free, Plus, Pro y Ultra) o la opción de cuenta empresarial (Gemini Enterprise / Google Cloud). La página de planes indica que los planes de Google Workspace no incluyen planes de Antigravity: téngalo en cuenta con una cuenta institucional. **Equipo (aplicación):** Windows 10 de 64 bits o posterior, macOS 13 o posterior, o Linux con glibc 2.28 o posterior.')
    P('**Aplicación:** descárguela, instálela, inicie sesión y cree el proyecto con **New Project → Add Folder → Create**, eligiendo la carpeta del paquete. En Linux se descarga un .tar.gz que se descomprime para ejecutar ./Antigravity.')
    P('**Terminal · Windows (PowerShell):**'); codigo('irm https://antigravity.google/cli/install.ps1 | iex')
    P('**Terminal · Mac y Linux:**'); codigo('curl -fsSL https://antigravity.google/cli/install.sh | bash')
    P('Compruebe con agy --version. Se abre con el comando agy.')
    enlace('Descarga oficial', 'https://antigravity.google/download'); enlace('Instrucciones oficiales', 'https://antigravity.google/docs/getting-started')

    H('Opción C · Codex (OpenAI / ChatGPT)', 2)
    P('**Cuenta:** al abrirlo por primera vez, inicie sesión con ChatGPT u otro método que ofrezca. Confirme en la página oficial qué plan lo incluye y los requisitos del equipo.')
    P('**Terminal · Mac y Linux:**'); codigo('curl -fsSL https://chatgpt.com/codex/install.sh | sh')
    P('Se abre con el comando codex. Hay aplicación de escritorio para Mac (Apple Silicon). **Para Windows**, y para la aplicación en otros sistemas, siga las instrucciones vigentes de la página oficial.')
    enlace('Instrucciones oficiales', 'https://developers.openai.com/codex')

    P('**Otros agentes** (por ejemplo Cursor o Gemini CLI) pueden servir si abren una carpeta y ejecutan comandos.')
    P('**Estado de las pruebas:** las herramientas del paquete se probaron en Linux y Windows desde Claude Code. No se probaron los instaladores anteriores, ni la conversación completa con agente.md en ningún agente, ni el paquete en Codex o Antigravity.')

    H('6. Documentación en la carpeta (obligatoria)')
    P('**Para que el agente cree el material, usted debe poner la documentación de la asignatura en la carpeta documentacion/.** No basta con escribir el nombre del tema en el chat: si la carpeta está vacía, el agente se detiene y la pide. Las clases se construyen a partir de lo que usted entregue.')
    P('**Lo mínimo:** al menos un documento **con el contenido desarrollado** de cada clase que quiera construir (apuntes, capítulo, guía o presentación). Un índice o una lista de temas no alcanza.')
    tabla([['Qué documentación', 'Para qué la usa el agente', '¿Necesaria?'],
           ['Contenido de cada semana o clase: apuntes, capítulos, guías, presentaciones', 'Explicaciones, definiciones, diapositivas y guion', 'Sí, obligatoria'],
           ['Programa o microcurrículo: temas por semana, resultados de aprendizaje', 'Repartir las clases y fijar el alcance', 'Muy recomendada'],
           ['Ejemplos, casos y ejercicios resueltos', 'Los ejemplos de las clases', 'Recomendada'],
           ['Datos (.csv, .xlsx) y resultados', 'Gráficas y cifras comprobables', 'Si habrá gráficas de datos'],
           ['Código (.py, .ipynb) con sus datos', 'Mostrarlo y explicarlo', 'Si el tema usa código'],
           ['Imágenes, figuras y fotos, con su fuente y licencia', 'Figuras de las diapositivas', 'Opcional'],
           ['Bibliografía y enlaces citados', 'Diapositiva de referencias', 'Recomendada'],
           ['Notas suyas: enfoque, público, qué incluir o excluir', 'Ajustar el tono y el alcance', 'Opcional']], [2.9, 2.3, 1.2])
    P('Si falta algo, el agente debe decirlo y marcar [COMPLETAR]. Solo crea ejemplos propios si usted lo autoriza en las preguntas, y deben quedar señalados como ficticios.')
    H('Cómo organizarla', 2)
    num(['Entre en la carpeta **documentacion/** del paquete.', 'Cree una carpeta con el nombre de la asignatura.', 'Pegue allí los archivos. Si tiene varias semanas, use subcarpetas semana1, semana2… y deje en la carpeta de la asignatura lo que es común, como el programa.', 'Use nombres que digan qué es cada archivo (por ejemplo, semana2_apuntes_redes.docx).'])
    figura('carpetas.png', 'Figura 7. Dónde pegar la documentación.', 'Árbol de carpetas: dentro de documentacion se crea una carpeta por asignatura con subcarpetas por semana.', 6.0)
    tabla([['Tipo de archivo', 'Formatos admitidos'], ['Texto', '.txt .md .tex .rst .html'], ['Word, PDF, PowerPoint', '.docx .pdf .pptx (incluye notas del orador)'],
           ['Imágenes', '.png .jpg .jpeg .gif .webp .svg .bmp .tif'], ['Datos y código', '.csv .xlsx .json .ipynb .py']], [1.8, 4.4])
    B(['Los .doc y .ppt antiguos se deben guardar como .docx y .pptx. Un PDF escaneado puede no leerse. No se procesan audio ni video.',
       '**No pegue datos personales**: listas, notas, exámenes ni claves.',
       'Use solo material que tenga derecho a usar.'])

    H('7. Qué debe ejecutar para empezar')
    P('Con los requisitos (sección 4), el agente (sección 5) y la documentación (sección 6) listos:')
    num(['Compruebe que la documentación está en documentacion/<su-asignatura>/.',
         '**Si usa una aplicación** (Claude, Antigravity o Codex): abra en ella la carpeta del paquete, la que contiene agente.md.',
         '**Si usa la terminal:** vaya a esa carpeta y ejecute **uno** de los comandos claude, agy o codex.',
         'Escriba al agente la frase de arranque y responda sus preguntas.'])
    P('En los ejemplos se usa Claude Code. Con Antigravity, escriba **agy** en lugar de claude; con Codex, **codex**.')
    P('Ejemplo en Windows (PowerShell), si descomprimió el ZIP en Documentos. Cambie la ruta si lo guardó en otro sitio (el ZIP suele crear la carpeta slides-parlantes-unicauca-main):')
    codigo('cd "$HOME\\Documents\\slides-parlantes-unicauca-main"\nclaude')
    P('Ejemplo en Mac o Linux:')
    codigo('cd ~/Documents/slides-parlantes-unicauca-main\nclaude')
    P('**La frase para empezar es** (se escribe dentro del agente, no en la terminal vacía):'); codigo('Lee agente.md y empecemos')
    P('El agente pedirá permiso para leer archivos o ejecutar comandos. Lea cada solicitud antes de aprobarla. Usted no tiene que ejecutar a mano los programas que construyen las clases: lo hace el agente.')
    chat('chat_inicio.png', [('Usted', 'Lee agente.md y empecemos'), ('Agente', 'Revisé los requisitos y leí documentacion/redes_neuronales (4 archivos).\nEncontré tres temas y una tabla de datos. Un PDF parece escaneado.\nEmpecemos con la ronda 1 de 3.')])
    figura('chat_inicio.png', 'Figura 8. Arranque (esquema ilustrativo).', 'Conversación de ejemplo: el docente escribe Lee agente.md y empecemos y el agente resume el material.', 5.8)

    H('8. Las tres rondas de preguntas')
    P('El agente pregunta en el chat y **se detiene** después de cada ronda. Puede contestar con número y letra, o con sus palabras.')
    tabla([['Ronda', 'Sobre qué pregunta'],
           ['1 · Curso y alcance', 'Asignatura, facultad, programa, docente, periodo, cuántas semanas o clases y con qué temas, duración, público, clase piloto'],
           ['2 · Contenido y estilo', 'Si lleva ejemplos o casos (cuántos y de dónde), actividades, síntesis, figuras, tono, voz y velocidad, referencias, licencia'],
           ['3 · Plan', 'Le muestra diapositiva por diapositiva lo que va a construir; entregables adicionales y dónde piensa usar las clases']], [1.6, 4.8])
    chat('chat_ronda.png', [('Agente', 'Ronda 1 de 3\n1. ¿Cuántas semanas construimos?\n     a) 4, una por tema (recomendada)   b) 1 clase piloto   c) Otra\n2. ¿Duración de cada clase?\n     a) 12 minutos (recomendada)   b) 15 minutos   c) Otra'),
                            ('Usted', '1a  2a   La asignatura es Redes Neuronales.')])
    figura('chat_ronda.png', 'Figura 9. Cómo responder (esquema ilustrativo).', 'El agente hace preguntas numeradas con opciones y el docente responde 1a 2a.', 5.8)
    P('No hay datos de portada predefinidos. Lo que usted no informe quedará como **[COMPLETAR]**; el agente no debe inventarlo.')

    H('9. Revise y apruebe')
    figura('flujo.png', 'Figura 10. El recorrido completo.', 'Ocho pasos: pegar material, lanzar el agente, tres rondas, diapositivas y guion sin voz, revisar, aprobar, slides parlantes y desplegar.')
    P('Antes de generar la voz recibe dos archivos en proyectos/<su-curso>/salida/revision/:')
    B(['**Diapositivas (.pptx):** así se verá cada lámina. Tiene el guion en las notas. Son imágenes: no se editan aquí.',
       '**Guion (.docx):** cada diapositiva con su miniatura y el texto que se narrará.'])
    figura('word_revision.png', 'Figura 11. Página del guion en Word para revisar (captura real).', 'Documento con el texto narrado bajo cada miniatura y un espacio para comentarios del docente.', 4.4)
    P('**Para pedir cambios** tiene tres caminos:')
    num(['Edite el texto narrado directamente en el Word.', 'Escriba debajo de **«Comentarios del docente»** (por ejemplo: «cambiar la gráfica por una tabla»).', 'Pídalo en el chat.'])
    P('No cambie los títulos ni los códigos [id: …]. Los globos de comentario de Word y las ediciones hechas en el PPTX **no se leen**. Guarde con el mismo nombre y avise al agente: él lee los cambios, los aplica y vuelve a entregar la revisión.')
    P('Cuando esté conforme, escriba claramente: **«Apruebo la generación de las slides parlantes»** (de una clase o de todas). Solo entonces se genera la voz. Si algo cambia después, habrá que aprobar de nuevo.')
    P('Revise con cuidado: **usted es responsable del contenido**. La IA puede equivocarse en conceptos, cifras o referencias.', False)

    H('10. Use y compruebe la clase')
    P('El resultado queda en proyectos/<su-curso>/salida/clases_html/: un HTML por clase y un index.html. Ábralo con doble clic. La clase empieza al pulsar ▶ y pasa sola a la siguiente.')
    figura('indice_local.png', 'Figura 12. Índice generado para el curso de ejemplo.', 'Índice con una clase de la semana 3.', 5.4)
    B(['**Escuche cada clase completa**: el agente no puede oírla. Reporte palabras mal pronunciadas o punteros a destiempo.',
       'Revise el informe verificacion_unicauca.md de cada semana y los pendientes [COMPLETAR].',
       'Si pidió el paquete adicional, encontrará el PPTX y el guion finales en salida/entrega/.'])

    H('11. Dónde desplegar')
    P('El agente le recomienda una opción según quién deba ver las clases. **No publica nada sin su permiso**, y el inicio de sesión en cada servicio lo hace usted.')
    tabla([['Opción', 'Cuándo conviene', 'Tenga en cuenta'], ['Archivo local', 'Proyectar o revisar', 'Basta con doble clic'],
           ['Moodle (recurso Archivo o Carpeta)', 'Solo para matriculados', 'Pruébelo como estudiante; puede haber límites de tamaño'],
           ['Cloudflare Pages', 'Enlace estable para compartir (así están los ejemplos)', 'Público con el enlace; 25 MB por archivo'],
           ['GitHub Pages', 'Si ya usa GitHub', 'Sitio público'], ['Netlify', 'Publicar arrastrando la carpeta', 'Requiere cuenta']], [2.1, 2.2, 2.1])
    P('Los planes y límites de estos servicios pueden cambiar. Los pasos están en nucleo/DESPLIEGUE.md. Antes de publicar, confirme que no haya datos personales y que tenga permiso para difundir las imágenes ajenas.')

    H('12. Problemas frecuentes')
    tabla([['Si pasa esto', 'Haga esto'], ['El agente dice que la carpeta está vacía', 'Pegue la documentación en documentacion/<asignatura>/ y revise que abrió la carpeta correcta'],
           ['«claude», «agy» o «codex» no se reconoce', 'Cierre y abra la terminal; si sigue, revise la instalación en la página oficial'],
           ['«py» o «python» no se reconoce', 'Reinstale Python marcando Add to PATH y abra una terminal nueva'],
           ['No encuentra Node.js', 'Instale la versión LTS y reinicie la terminal y el asistente'],
           ['No encuentra Chrome', 'Instale Chrome o Edge, o defina la variable CHROME_PATH'],
           ['Falla la voz', 'Revise internet y cortafuegos; pip install -U edge-tts. Es un servicio externo y podría cambiar'],
           ['No se oye al abrir', 'Pulse ▶; los navegadores no dejan sonar sin un clic'],
           ['El asistente genera la voz sin pedir aprobación', 'Deténgalo y recuérdele las reglas de agente.md'],
           ['El asistente se saltó las preguntas', 'Escriba: «Vuelve a leer agente.md y empieza por la ronda 1»'],
           ['Un PDF sale vacío', 'Es escaneado: pegue una versión con texto o el Word original']], [2.5, 3.9])

    H('13. Impronta Unicauca, privacidad y licencia')
    H('Impronta Unicauca', 2)
    P('**El paquete cumple con la impronta Unicauca** según las condiciones de material académico incluidas en nucleo/unicauca/, compiladas a partir del Manual de Identidad Visual 2024 (versión provisional):')
    B(['Fondos de la plantilla oficial sin modificar, con portada y cierre oficiales.', 'Paleta institucional, tipografía Open Sans y tamaños mínimos legibles.',
       'Encabezado de dos niveles (Universidad + Facultad), sin logos de grupos ni dependencias.', 'Texto alternativo, subtítulos, créditos, licencia y nota de transparencia sobre IA.'])
    P('**Alcance:** parte se comprueba automáticamente y parte la debe revisar el docente (logo y área de protección, contraste, otros logos, aspectos pedagógicos como resultados de aprendizaje y actividades, que aquí son opcionales). El escudo es el que traen los fondos de la plantilla en formato de imagen; no se dispone del archivo vectorial. No es una certificación oficial de la Universidad. Las consultas de marca se dirigen a comunicaciones@unicauca.edu.co. El texto de las diapositivas carga Open Sans desde Google Fonts: sin internet (y sin la fuente instalada) se ve en Arial. Las gráficas usan Open Sans solo si está instalada en el equipo que construye la clase; si no, DejaVu Sans. Para cumplir plenamente la tipografía, instale Open Sans antes de construir.')
    H('Privacidad', 2)
    P('Su material se envía al proveedor del asistente de IA que usted use. Para la voz, el texto del guion se envía a un servicio de Microsoft (Edge TTS, mediante la biblioteca de terceros edge-tts). No incluya información personal ni reservada.')
    H('Autoría y licencia', 2)
    P('Paquete: Hermes Fabian Vargas, Universidad del Cauca. **Licencia pendiente de definir** (se conservan todos los derechos). La plantilla, el escudo y el logosímbolo son de la Universidad del Cauca. Cada docente define la licencia de sus clases.')


for fn in (flujo, comparacion, carpetas, reproductor):
    fn()
# los esquemas de chat deben existir antes de insertarlos
documento()
salida = os.path.join(AQUI, 'Guia_de_uso_slides_parlantes.docx')
d.save(salida); print(salida)
so = shutil.which('soffice') or shutil.which('libreoffice')
if so:
    subprocess.run([so, '--headless', '--convert-to', 'pdf', '--outdir', AQUI, salida], check=True, capture_output=True)
    print(salida[:-5] + '.pdf')
else:
    print('Sin LibreOffice: guarde el Word como PDF a mano.')
