"""Figuras de la semana 1. Solo paleta Unicauca; nunca bbox_inches='tight'."""
from figlib import *

# Diagrama de bloques: lienzo 0–100 × 0–40, cada caja queda con coordenadas señalables
fig, ax = lienzo()
caja(ax, 5, 28, 14, 28, 'Entrada', C['azul2'])
caja(ax, 39, 62, 14, 28, 'Proceso', AZUL)
caja(ax, 73, 96, 14, 28, 'Salida', C['verde'])
flecha(ax, 29, 21, 38, 21)
flecha(ax, 63, 21, 72, 21)
guardar(fig, 'bloques')
