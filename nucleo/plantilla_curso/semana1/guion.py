"""Plantilla de clase. Reemplace todo el contenido por el del material del docente.

Marcas: (frase EXACTA del guion, "acciones"), en el mismo orden en que aparecen. Acciones: ver nucleo/referencia/formato.md
Componentes de "cuerpo":
  ('lead', 'frase con **negrita**' [, id])
  ('fig', nombre, ancho_px, alto_px, 'texto alternativo' [, 'crédito'])
  ('cards', columnas, [(rótulo, texto, color), …])          ids c1, c2, …
  ('chain', [(rótulo, texto, color), …])                    cajas encadenadas, ids b1, b2, …
  ('compare', (rótulo, texto, color), (rótulo, texto, color))   ids izq, der
  ('quote', 'cita' [, 'fuente'])                            id q
  ('ciclo', n)                                              tira de curso.json → "pasos", ids p1, p2, …
"""

TEMA = {
    'titulo': 'Título de la clase',
    'archivo': 'Clase1_Titulo_de_la_clase.html',
    'descripcion': 'Una frase que resume la clase (aparece en el índice).',
    'portada': 'Hoy veremos tres ideas. Empecemos.',
    'marcas_portada': [('Hoy veremos', "sp(':scope > div > h1', { pad: 12 })"), ('Empecemos', 'CLEAR')],
    'pronunciacion': [],   # ['\\bCSV\\b', 'ce ese ve']
    'slides': [
        {
            'id': 'idea', 'ceja': 'Concepto', 'titulo': 'Todo proceso transforma una entrada',
            'cuerpo': [('fig', 'bloques', 1500, 600, 'Tres cajas en fila unidas por flechas: entrada, proceso y salida.'),
                       ('lead', 'De la **entrada** a la **salida**.')],
            'guion': '''Miren el diagrama de izquierda a derecha. La primera caja es la entrada.

La caja del centro es el proceso, que transforma lo que recibe. Y la caja verde es la salida.''',
            'marcas': [('La primera caja', "spot(rg('bloques', 0, [4, 29], [13, 29]))"),
                       ('La caja del centro', "spot(rg('bloques', 0, [38, 63], [13, 29]))"),
                       ('Y la caja verde', "spot(rg('bloques', 0, [72, 97], [13, 29]))")],
        },
        {
            'id': 'sintesis', 'ceja': 'Para recordar', 'titulo': 'Lo que vimos hoy',
            'cuerpo': [('cards', 3, [('Entrada', 'Lo que se recibe', 'azul2'), ('Proceso', 'Lo que transforma', 'morado'), ('Salida', 'Lo que se obtiene', 'verde')])],
            'guion': '''Repasemos. Primero, la entrada, que es lo que se recibe. Segundo, el proceso, que la transforma. Y tercero, la salida.''',
            'marcas': [('Primero, la entrada', "sp('#c1')"), ('Segundo, el proceso', "sp('#c2')"), ('Y tercero, la salida', "sp('#c3')")],
        },
    ],
    'referencias': ['[COMPLETAR: referencias del material, en el formato elegido]'],
    'guion_creditos': 'Estas son las fuentes de la clase.',
    'guion_cierre': 'Gracias por acompañarnos. Nos vemos en la siguiente clase.',
}
