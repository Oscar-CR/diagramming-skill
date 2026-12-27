from diagramas import *

d = Diagrama("Cursograma: solicitud de acceso", "ASME · sujeto: la solicitud · tiempos ilustrativos", celda=(250, 90))

d.nodo("s0", "asme_operacion", 0, 0)
d.nodo("t0", "anotacion", 1, 0, "1 · Capturar credenciales (12 s)", w=280)
d.nodo("s1", "asme_transporte", 0, 1)
d.nodo("t1", "anotacion", 1, 1, "1 · Enviar al BPMS (0.1 s)", w=280)

d.flecha("s0", "s1", tipo="linea")

d.nodo("s2", "asme_demora", 0, 2)
d.nodo("t2", "anotacion", 1, 2, "1 · Esperar en la cola (0.2 s)", w=280)

d.flecha("s1", "s2", tipo="linea")

d.nodo("s3", "asme_inspeccion", 0, 3)
d.nodo("t3", "anotacion", 1, 3, "1 · Verificar usuario y contraseña (0.4 s)", w=280)

d.flecha("s2", "s3", tipo="linea")

d.nodo("s4", "asme_operacion", 0, 4)
d.nodo("t4", "anotacion", 1, 4, "2 · Crear sesión (0.1 s)", w=280)

d.flecha("s3", "s4", tipo="linea")

d.nodo("s5", "asme_transporte", 0, 5)
d.nodo("t5", "anotacion", 1, 5, "2 · Devolver acceso (0.1 s)", w=280)

d.flecha("s4", "s5", tipo="linea")

d.nodo("s6", "asme_almacen", 0, 6)
d.nodo("t6", "anotacion", 1, 6, "1 · Archivar en bitácora", w=280)

d.flecha("s5", "s6", tipo="linea")

d.nodo("res", "tabla", 2.5, 3, "Resumen", columnas=[
    ("2", "Operación", "12.1 s"),
    ("1", "Inspección", "0.4 s"),
    ("2", "Transporte", "0.2 s"),
    ("1", "Demora", "0.2 s"),
    ("1", "Almacén", "—"),
    ("7", "Total", "12.9 s"),
])

d.guardar("04-asme.svg", drawio=True)
