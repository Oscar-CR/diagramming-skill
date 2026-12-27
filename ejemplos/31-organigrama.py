from diagramas import *

d = Diagrama("Organigrama: equipo de acceso", "Puestos ilustrativos", celda=(200, 120))

d.nodo("d", "proceso", 1, 0, "Dirección de TI")
d.nodo("p", "proceso", 0, 1, "Procesos (BPMS)")
d.nodo("s", "proceso", 1, 1, "Seguridad")
d.nodo("b", "proceso", 2, 1, "Bases de datos")
d.nodo("a", "proceso", 0, 2, "Analista de procesos")
d.nodo("o", "proceso", 2, 2, "Administrador de Oracle")

d.flecha("d", "p", tipo="linea", lados="aba-arr")
d.flecha("d", "s", tipo="linea", lados="aba-arr")
d.flecha("d", "b", tipo="linea", lados="aba-arr")
d.flecha("p", "a", tipo="linea", lados="aba-arr")
d.flecha("b", "o", tipo="linea", lados="aba-arr")

d.guardar("31-organigrama.svg", drawio=True)
