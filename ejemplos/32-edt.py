from diagramas import *

d = Diagrama("EDT: login en el BPMS", "Entregables", celda=(180, 115))

d.nodo("r", "proceso", 2.5, 0, "1 Login en el BPMS", "azul")
d.nodo("a", "proceso", 0.5, 1, "1.1 Diseño", "gris")
d.nodo("b", "proceso", 2.5, 1, "1.2 Desarrollo", "gris")
d.nodo("c", "proceso", 4.5, 1, "1.3 Pruebas", "gris")
d.nodo("a1", "proceso", 0, 2, "1.1.1 Modelo BPMN", "blanco")
d.nodo("a2", "proceso", 1, 2, "1.1.2 Modelo de datos", "blanco")
d.nodo("b1", "proceso", 2, 2, "1.2.1 Formulario", "blanco")
d.nodo("b2", "proceso", 3, 2, "1.2.2 Servicio", "blanco")
d.nodo("c1", "proceso", 4, 2, "1.3.1 Informe funcional", "blanco")
d.nodo("c2", "proceso", 5, 2, "1.3.2 Informe de seguridad", "blanco")

d.flecha("r", "a", tipo="linea", lados="aba-arr")
d.flecha("r", "b", tipo="linea", lados="aba-arr")
d.flecha("r", "c", tipo="linea", lados="aba-arr")
d.flecha("a", "a1", tipo="linea", lados="aba-arr")
d.flecha("a", "a2", tipo="linea", lados="aba-arr")
d.flecha("b", "b1", tipo="linea", lados="aba-arr")
d.flecha("b", "b2", tipo="linea", lados="aba-arr")
d.flecha("c", "c1", tipo="linea", lados="aba-arr")
d.flecha("c", "c2", tipo="linea", lados="aba-arr")

d.guardar("32-edt.svg", drawio=True)
