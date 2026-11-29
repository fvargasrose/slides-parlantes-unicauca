"""Clase 3 · Explorar los datos (curso 92, semana 3). Datos de ../semana1/material (ficticios)."""
from semana3.geo import *

def R(fig, x0, x1, y0, y1, ax=0): return f"rg('{fig}', {ax}, [{x0}, {x1}], [{y0}, {y1}])"
def SP(obj, pad=8): return f"spot({obj}, {{ pad: {pad} }})"
def AT(fig, x, y, ax=0, r=40): return f"spot(at('{fig}', {ax}, {x}, {y}), {{ r: {r} }})"
def lin(fig, a, i, j=None, xs=72):
    paso, ytop = a; j = i if j is None else j
    return SP(R(fig, 1, xs - 1, cy(j, paso, ytop) - paso / 2, cy(i, paso, ytop) + paso / 2), 3)
def sal(fig, a, i, xs=72):
    paso, ytop = a
    return SP(R(fig, xs + 1, 99, cy(i, paso, ytop) - paso / 2, cy(i, paso, ytop) + paso / 2), 3)
PASO_E = (COD_E[0] + .8, COD_E[1])
EDG = [16, 16.8333, 17.6667, 18.5, 19.3333, 20.1667, 21]
CNT = [21, 15, 20, 18, 9, 17]
M_, C_ = 0.043173, 2.599124

TEMA = {
    'num': 3,
    'titulo': 'Explorar los datos',
    'archivo': 'Clase3_Explorar_los_datos.html',
    'descripcion': 'Media, mediana y desviación, histograma, diagrama de caja, valores atípicos y dispersión con los datos ficticios del curso.',
    'fondo': 'contenido_rojo',
    'h1px': 104,
    'datos': {},
    'portada': ('Hoy exploramos los datos. Veremos cuatro números para resumir una lista, tres gráficos para mirarla y una regla para encontrar los valores raros. '
                'Todo con los datos ficticios del curso.'),
    'marcas_portada': [('Hoy exploramos los datos', "sp(':scope > div > h1', { pad: 12 })"), ('Todo con los datos', 'CLEAR')],
    'pronunciacion': [
        ['\\bMatplotlib\\b', 'mat plot lib'], ['\\bIQR\\b', 'i cu erre'], ['\\bQ1\\b', 'cu uno'], ['\\bQ3\\b', 'cu tres'],
        ['\\bE008\\b', 'E cero cero ocho'], ['\\bE050\\b', 'E cero cincuenta'], ['\\bE042\\b', 'E cero cuarenta y dos'],
        ['\\bpandas\\b', 'pándas'], ['\\bPython\\b', 'páiton'], ['\\bICD_2\\b', 'i ce de dos'], ['\\bCSV\\b', 'ce ese ve'],
    ],
    'slides': [
        {
            'id': 'donde', 'ceja': 'Dónde estamos', 'titulo': 'Hoy trabajamos el paso 4: explorar',
            'cuerpo': [('ciclo', 4), ('lead', 'Números y gráficos para **mirar los datos**.', 'lead')],
            'guion': '''Tercera clase. Ya tenemos los datos preparados, así que estamos en el cuarto paso del ciclo: explorar.

Explorar es mirar los datos con números y con gráficos para contestar preguntas simples. ¿Cuántos hay? ¿Cuál es el valor típico? ¿Hay valores raros?

Hoy usaremos cuatro números para resumir una lista, tres gráficos para mirarla y una regla para encontrar los datos raros.''',
            'marcas': [('estamos en el cuarto paso', "sp('#p4', { pad: 8 })"), ('Explorar es mirar', "sp('#lead')"), ('Hoy usaremos cuatro números', 'CLEAR')],
        },
        {
            'id': 'notas', 'ceja': 'Estadística descriptiva', 'titulo': 'Cuatro números resumen una lista',
            'cuerpo': [('fig', 'notas', 1500, 600, 'Siete círculos azules sobre una recta de calificaciones: 3, 4, 4, 5, 5, 5 y 9. Una línea roja punteada marca la media, la mediana y la moda en 5; una banda turquesa muestra la desviación de 1,91 a cada lado.'),
                       ('lead', 'Siete notas: **3, 4, 4, 5, 5, 5 y 9**.')],
            'guion': '''Empecemos con un ejemplo pequeño: siete estudiantes sacaron 3, 4, 4, 5, 5, 5 y 9. Cada círculo azul es un estudiante, y los que tienen la misma nota se apilan.

El primer número es la media, o promedio, que responde: ¿cuál es el valor típico? Se suman todas las notas y se divide entre siete: 35 entre 7 da 5. Es la línea roja punteada.

El segundo es la mediana, el valor del medio. Con las notas ordenadas, la cuarta es un 5. También cae sobre la línea roja.

El tercero es la moda, el valor que más se repite. El 5 aparece tres veces: son los tres círculos apilados sobre la línea.

El cuarto es la desviación estándar, que responde qué tan dispersas están las notas. Aquí vale 1,91, y es el ancho de la banda turquesa: desde la media menos 1,91 hasta la media más 1,91. Fíjense en el 9: queda lejos de la banda, y es el que más estira la dispersión.''',
            'marcas': [('Cada círculo azul', SP(R('notas', 2.5, 9.6, .3, 1.7), 4)), ('El primer número es la media', f"la(pa('notas', 0, [[5, 0.1], [5, 3.9]]))"),
                       ('El segundo es la mediana', AT('notas', 5, 1)), ('El tercero es la moda', SP(R('notas', 4.5, 5.5, .35, 3.3), 4)),
                       ('El cuarto es la desviación', 'NOSPOT, HIDE, ' + SP(R('notas', 3.09, 6.91, 0, 4), 2)), ('Fíjense en el 9', AT('notas', 9, 1, 0, 60))],
        },
        {
            'id': 'desviacion', 'ceja': 'Estadística descriptiva', 'titulo': 'La desviación estándar, paso a paso',
            'cuerpo': [('fig', 'desviacion', 1500, 600, 'Cinco cajas en fila: 1 restar la media (−2, −1, −1, 0, 0, 0, 4); 2 elevar al cuadrado (4, 1, 1, 0, 0, 0, 16); 3 sumar (22); 4 dividir entre 6 (3,67); 5 raíz cuadrada (1,91).')],
            'guion': '''¿Cómo se calcula la desviación estándar? Son cinco pasos, y conviene verlos una vez.

Paso uno: a cada nota le restamos la media, que es 5. Salen menos dos, menos uno, menos uno, cero, cero, cero y cuatro. Es qué tan lejos está cada nota del promedio.

Paso dos: elevamos cada resultado al cuadrado, para que los negativos no cancelen a los positivos. Salen cuatro, uno, uno, cero, cero, cero y dieciséis.

Paso tres: sumamos todo, y da 22.

Paso cuatro: dividimos entre seis, que es el número de notas menos uno. Da 3,67.

Y paso cinco: sacamos la raíz cuadrada, y llegamos a 1,91.

No tienen que hacerlo a mano: pandas lo hace en una línea. Lo importante es la idea: la desviación dice, más o menos, qué tan lejos están las notas de la media.''',
            'marcas': [('Paso uno', SP(R('desviacion', *desv_x(0), *DESV_Y), 4)), ('Paso dos', SP(R('desviacion', *desv_x(1), *DESV_Y), 4)), ('Paso tres', SP(R('desviacion', *desv_x(2), *DESV_Y), 4)),
                       ('Paso cuatro', SP(R('desviacion', *desv_x(3), *DESV_Y), 4)), ('Y paso cinco', SP(R('desviacion', *desv_x(4), *DESV_Y), 4)), ('No tienen que hacerlo', 'CLEAR')],
        },
        {
            'id': 'sin_nueve', 'ceja': 'Estadística descriptiva', 'titulo': 'Un dato extremo cambia el cuadro',
            'cuerpo': [('fig', 'con_sin_9', 1500, 600, 'Barras de media, mediana y desviación con el 9 (azul) y sin el 9 (naranja): media 5,00 y 4,33; mediana 5,00 y 4,50; desviación 1,91 y 0,82.'),
                       ('lead', 'Mira **más de una medida**.')],
            'guion': '''¿Qué pasa si quitamos el 9? Comparemos con una gráfica de barras. Las barras azules son con el 9, y las naranjas, sin él.

La media baja de 5 a 4,33. La mediana baja de 5 a 4,5. Y la desviación cae mucho: de 1,91 a 0,82, menos de la mitad.

Un solo dato extremo cambió el cuadro, sobre todo la dispersión. Por eso conviene mirar siempre más de una medida. Y la moda sirve, sobre todo, para categorías: por ejemplo, el programa más frecuente.''',
            'marcas': [('La media baja', SP(R('con_sin_9', -.62, .62, 0, 5.6), 4)), ('La mediana baja', SP(R('con_sin_9', .38, 1.62, 0, 5.6), 4)),
                       ('Y la desviación cae', SP(R('con_sin_9', 1.38, 2.62, 0, 2.4), 4)), ('Un solo dato extremo', 'CLEAR')],
        },
        {
            'id': 'codigo_estadistica', 'ceja': 'Estadística descriptiva', 'titulo': 'Los cuatro números en pandas',
            'cuerpo': [('fig', 'codigo_estadistica', 1500, 600, "Código: df = pd.read_csv('calificaciones_ejemplo.csv'); cal = df['calificacion']; print(cal.mean(), cal.median()) da 5.0 5.0; print(cal.mode()[0], round(cal.std(), 2)) da 5 1.91; print(round(cal[cal != 9].std(), 2)) da 0.82.")],
            'guion': '''En pandas, cada número es una sola función. Veámoslo. La primera línea abre el archivo de calificaciones de ejemplo, y la segunda toma la columna de calificaciones.

La tercera línea calcula la media y la mediana. Resultado: cinco y cinco. La cuarta calcula la moda y la desviación. Resultado: cinco y uno coma noventa y uno. Y la quinta calcula la desviación sin el nueve: cero coma ochenta y dos.

Los resultados coinciden con la gráfica que acabamos de ver. Siempre es bueno comprobar que el código y la idea digan lo mismo.''',
            'marcas': [('La primera línea abre', lin('codigo_estadistica', PASO_E, 0, 1, XS_E)), ('La tercera línea calcula', lin('codigo_estadistica', PASO_E, 2, None, XS_E)),
                       ('Resultado: cinco y cinco', sal('codigo_estadistica', PASO_E, 2, XS_E)), ('La cuarta calcula', lin('codigo_estadistica', PASO_E, 3, None, XS_E)),
                       ('Resultado: cinco y uno', sal('codigo_estadistica', PASO_E, 3, XS_E)), ('Y la quinta calcula', lin('codigo_estadistica', PASO_E, 4, None, XS_E)),
                       ('cero coma ochenta y dos', sal('codigo_estadistica', PASO_E, 4, XS_E)), ('Los resultados coinciden', 'CLEAR')],
        },
        {
            'id': 'cuatro_graficos', 'ceja': 'Visualización', 'titulo': 'Cuatro gráficos, cuatro preguntas',
            'cuerpo': [('fig', 'cuatro_graficos', 1300, 650, 'Cuatro gráficos con los datos del curso: histograma de edades, barras de estudiantes por programa, dispersión de horas y promedio, y diagrama de caja de las horas de estudio.')],
            'guion': '''El gráfico correcto depende de la pregunta. Elegirlo bien es parte del análisis. Con unas pocas líneas de Matplotlib hacemos los cuatro con los datos del curso.

Arriba a la izquierda, el histograma, que responde cómo se distribuye una variable numérica: aquí, las edades. Arriba a la derecha, las barras: cuántos estudiantes hay en cada programa. Abajo a la izquierda, la dispersión, que muestra si dos variables se relacionan: horas de estudio y promedio. Y abajo a la derecha, el diagrama de caja, que muestra dónde está la mitad de los datos y cuáles son raros: las horas de estudio.

Un buen gráfico tiene título, ejes con nombre y un solo mensaje. Hoy nos quedamos con tres de ellos: el histograma, la caja y la dispersión.''',
            'marcas': [('Arriba a la izquierda', SP(R('cuatro_graficos', 15.8, 21.2, 0, 25, 0), 4)), ('Arriba a la derecha', SP(R('cuatro_graficos', 0, 35, -.6, 4.6, 1), 4)),
                       ('Abajo a la izquierda', SP(R('cuatro_graficos', 0, 100, .8, 5.2, 2), 4)), ('Y abajo a la derecha', SP(R('cuatro_graficos', 0, 100, .4, 1.6, 3), 4)),
                       ('Un buen gráfico tiene', 'CLEAR')],
        },
        {
            'id': 'histograma', 'ceja': 'Visualización', 'titulo': 'Histograma: cómo se reparten las edades',
            'cuerpo': [('fig', 'histograma', 1500, 600, 'Histograma de edades de 16 a 21 años con seis barras: 21, 15, 20, 18, 9 y 17 estudiantes.'),
                       ('lead', 'Cada barra cuenta **cuántos estudiantes** caen en un rango.')],
            'guion': '''Veamos el histograma con más calma. En el eje de abajo está la edad, de 16 a 21 años. Cada barra es un rango de edades, y su altura dice cuántos estudiantes caen en ese rango.

La primera barra, la de los más jóvenes, es la más alta: 21 estudiantes. La segunda baja a 15. La tercera sube a 20, la cuarta tiene 18, la quinta es la más baja, con solo 9, y la última tiene 17.

Fíjense en la forma. No hay una montaña clara en el centro: hay una barra baja, la de 9, entre barras más altas. El histograma muestra esa forma, que una media o una mediana no muestran. Por eso exploramos con números y con gráficos.''',
            'marcas': [('La primera barra', SP(R('histograma', EDG[0], EDG[1], 0, 22), 4)), ('La segunda baja', SP(R('histograma', EDG[1], EDG[2], 0, 16), 4)),
                       ('La tercera sube', SP(R('histograma', EDG[2], EDG[3], 0, 21), 4)), ('la cuarta tiene', SP(R('histograma', EDG[3], EDG[4], 0, 19), 4)),
                       ('la quinta es la más baja', SP(R('histograma', EDG[4], EDG[5], 0, 10), 4)), ('y la última tiene', SP(R('histograma', EDG[5], EDG[6], 0, 18), 4)),
                       ('Fíjense en la forma', 'CLEAR')],
        },
        {
            'id': 'caja', 'ceja': 'Valores atípicos', 'titulo': 'El diagrama de caja encuentra datos raros',
            'cuerpo': [('fig', 'caja', 1500, 600, 'Diagrama de caja horizontal de las horas de estudio: la caja va de 9,2 a 14,7 con la mediana en rojo; los límites punteados están en 0,9 y 23,0; dos puntos rojos fuera: E050 con 24,6 horas y E008 con 95 horas.'),
                       ('lead', 'Fuera de los límites: **sospechoso**.')],
            'guion': '''Ahora el diagrama de caja, con las horas de estudio de los cien estudiantes. Para leerlo, primero hay que conocer los cuartiles. Si ordenamos los datos y los partimos en cuatro grupos iguales, el primer cuartil, Q1, deja abajo el 25 por ciento, y el tercero, Q3, deja abajo el 75 por ciento.

La caja azul va de Q1 a Q3: de 9,2 a 14,7 horas. Dentro está la mitad de los datos. Su ancho, 5,5, se llama rango intercuartílico, o IQR. La línea roja del centro es la mediana.

Con eso se construye una regla: es sospechoso un dato menor que Q1 menos 1,5 veces el IQR, o mayor que Q3 más 1,5 veces el IQR. Los límites salen en 0,9 y 23,0: son las dos líneas punteadas.

Todo lo que cae fuera aparece como un punto rojo. Hay dos: E050, con 24,6 horas, apenas fuera del límite, y E008, con 95 horas, muy lejos de todos.''',
            'marcas': [('La caja azul', SP(R('caja', 9.2, 14.7, .7, 1.3), 4)), ('Dentro está la mitad', SP(R('caja', 9.2, 14.7, .6, 1.4), 6)),
                       ('La línea roja del centro', AT('caja', 11.6, 1, 0, 30)), ('Los límites salen', "NOSPOT, HIDE, la(pa('caja', 0, [[0.9, 1.55], [0.9, 0.45], [23, 0.45], [23, 1.55]]))"),
                       ('Todo lo que cae fuera', 'HIDE'), ('E050, con 24,6', AT('caja', 24.6, 1, 0, 40)), ('y E008, con 95', AT('caja', 95, 1, 0, 40))],
        },
        {
            'id': 'atipicos', 'ceja': 'Valores atípicos', 'titulo': 'Un atípico se revisa, no se borra',
            'cuerpo': [('cards', 3, [('E008 · 95 h', 'Casi seguro, un error', 'rojo2'), ('E050 · 24,6 h', 'Raro, pero posible', 'naranja'), ('E042 · 2 h', 'Lejos de la tendencia', 'turquesa')])],
            'guion': '''Un valor atípico es un dato muy alejado de los demás. Puede ser un error o un caso real, y no se borra solo porque molesta: primero se revisa.

Veamos tres casos de nuestros datos. E008 estudia 95 horas por semana. Una semana tiene 168 horas, así que 95 de estudio, además de dormir y comer, es casi seguro un error de captura. Se revisa, se corrige o se retira, y se anota por qué.

E050 estudia 24,6 horas. Es poco común, pero posible. No se borra: se anota y se explica.

Y E042 estudia solo 2 horas y tiene 4,9 de promedio. No es extremo en ninguna columna, pero en el gráfico de dispersión queda lejos de la tendencia. Por eso se miran siempre los gráficos, además de las reglas.''',
            'marcas': [('Veamos tres casos', "sp('#c1')"), ('E050 estudia 24,6', "sp('#c2')"), ('Y E042 estudia', "sp('#c3')"), ('Por eso se miran', 'CLEAR')],
        },
        {
            'id': 'dispersion', 'ceja': 'Relación entre variables', 'titulo': 'Un solo dato cambia la correlación',
            'cuerpo': [('fig', 'dispersion', 1500, 600, 'Dos diagramas de dispersión de horas de estudio contra promedio. Izquierda, con E008 en rojo a 95 horas: correlación 0,18. Derecha, sin E008, con una línea que sube y E042 marcado en naranja: correlación 0,31.'),
                       ('lead', 'Correlación: **0,18** con E008, **0,31** sin él.')],
            'guion': f'''Terminemos con la dispersión. Cada punto es un estudiante: a la derecha, más horas de estudio; arriba, mejor promedio. Es la gráfica que responde nuestra pregunta del principio: ¿estudiar más horas se relaciona con un mejor promedio?

En el panel de la izquierda están todos, con E008 en rojo, solo en el extremo derecho, a 95 horas. Los demás forman una nube apretada a la izquierda. Con E008 incluido, la correlación es 0,18.

Una correlación es un número entre menos uno y uno que dice qué tan juntas van dos variables. Cerca de cero, casi no se relacionan; cerca de uno, suben juntas.

En el panel de la derecha quitamos a E008. Ahora la nube se ve mejor, y la línea roja sube un poco: la correlación es 0,31. Sigue siendo una relación débil. Y fíjense en el círculo naranja: E042, que estudia poco y tiene buen promedio, queda lejos de la tendencia.

Un solo dato cambió la correlación de 0,18 a 0,31. Por eso hay que revisar los atípicos antes de sacar conclusiones.''',
            'marcas': [('Cada punto es un estudiante', SP(R('dispersion', 0, 100, .8, 5.4, 0), 4)), ('En el panel de la izquierda', SP(R('dispersion', 0, 100, .8, 5.4, 0), 4)),
                       ('con E008 en rojo', AT('dispersion', 95, 3.4, 0, 45)), ('Los demás forman', SP(R('dispersion', 0, 28, .8, 5.2, 0), 4)),
                       ('Una correlación es', 'CLEAR'), ('En el panel de la derecha', SP(R('dispersion', 0, 28, .8, 5.4, 1), 4)),
                       ('la línea roja sube', f"la(pa('dispersion', 1, [[2, {M_ * 2 + C_:.3f}], [25, {M_ * 25 + C_:.3f}]]))"),
                       ('el círculo naranja', 'HIDE, ' + AT('dispersion', 2, 4.9, 1, 45)), ('Un solo dato cambió', 'CLEAR')],
        },
        {
            'id': 'sintesis', 'ceja': 'Para recordar', 'titulo': 'Lo que vimos hoy',
            'cuerpo': [('chain', [('Resumir', 'Media, mediana, moda, desviación', 'azul2'), ('Graficar', 'Histograma, caja, dispersión', 'morado'),
                                  ('Detectar', 'Regla de 1,5 IQR', 'turquesa'), ('Revisar', 'Un atípico no se borra', 'naranja')])],
            'guion': '''Repasemos lo que vimos, de izquierda a derecha.

Primero, resumir: cuatro números, la media, la mediana, la moda y la desviación, y la idea de mirar siempre más de uno.

Segundo, graficar: el histograma para ver cómo se reparte una variable, la caja para ver dónde está la mitad de los datos, y la dispersión para ver si dos variables van juntas.

Tercero, detectar: la regla de 1,5 veces el IQR marca los datos sospechosos.

Y cuarto, revisar: un valor atípico puede ser un error o un caso real, así que no se borra sin antes revisarlo. Recuerden que un solo dato cambió la correlación de 0,18 a 0,31.

En la siguiente clase pasamos a los dos últimos pasos del ciclo: analizar y comunicar el resultado, con ética.''',
            'marcas': [('Primero, resumir', "sp('#b1')"), ('Segundo, graficar', "sp('#b2')"), ('Tercero, detectar', "sp('#b3')"), ('Y cuarto, revisar', "sp('#b4')"),
                       ('En la siguiente clase', 'CLEAR')],
        },
    ],
    'referencias': [
        'Khan Academy, «Repaso de media, mediana y moda». [En línea]. Disponible: https://es.khanacademy.org/math/statistics-probability/summarizing-quantitative-data/mean-median-basics/a/mean-median-and-mode-review. [Consultado: [COMPLETAR: fecha]].',
        'UNADM, «Medidas de tendencia central y dispersión». [En línea]. Disponible: https://dmd.unadmexico.mx/contenidos/TRONCO_COMUN/EBA/U2/descargables/EBA_U2_Contenidos.pdf. [Consultado: [COMPLETAR: fecha]].',
        'Matplotlib, «Quick start guide». [En línea]. Disponible: https://matplotlib.org/stable/users/explain/quick_start.html. [Consultado: [COMPLETAR: fecha]].',
        'datos.gob.es, «Guía de análisis exploratorio de datos». [En línea]. Disponible: https://datos.gob.es/sites/default/files/doc/file/analisis_exploratorio_de_datos_2021.pdf. [Consultado: [COMPLETAR: fecha]].',
    ],
    'guion_creditos': ('Estas son las fuentes del capítulo, en formato IEEE. Los datos son ficticios y las figuras las hicimos para el curso. '
                       'El material tiene licencia Creative Commons, atribución, no comercial, compartir igual.'),
    'guion_cierre': 'Gracias por acompañarnos. Nos vemos en la siguiente clase. Esta clase fue generada con inteligencia artificial, bajo la supervisión del profesor.',
}
