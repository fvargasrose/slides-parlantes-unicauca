"""Geometría compartida figuras.py / guion.py · semana 3."""
def cy(i, paso, ytop): return ytop - paso * (i + .5)
COD_E = (5.4, 37); XS_E = 72          # código de estadística: 6 líneas
# desviación paso a paso: 5 cajas
DESV_W, DESV_GAP, DESV_X0, DESV_Y = 16.5, 3.4, 1, (5, 35)
def desv_x(i): x = DESV_X0 + i * (DESV_W + DESV_GAP); return x, x + DESV_W
