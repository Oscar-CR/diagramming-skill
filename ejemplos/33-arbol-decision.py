from diagramas import *

d = Diagrama("Árbol de decisión: segundo factor", "Costo anual esperado · cifras ilustrativas", celda=(260, 105))

d.nodo("d", "arbol_decision", 0, 1.5, "¿Agregar segundo factor?", "ambar")
d.nodo("a", "arbol_azar", 1, 0.5, "Con: $24,000", "azul")
d.nodo("b", "arbol_azar", 1, 2.5, "Sin: $50,000", "azul")
d.nodo("r1", "arbol_resultado", 2, 0, "$120,000", "rojo")
d.nodo("r2", "arbol_resultado", 2, 1, "$20,000", "verde")
d.nodo("r3", "arbol_resultado", 2, 2, "$100,000", "rojo")
d.nodo("r4", "arbol_resultado", 2, 3, "$33,333", "verde")

d.flecha("d", "a", "Sí", "linea", recta=True)
d.flecha("d", "b", "No", "linea", recta=True)
d.flecha("a", "r1", "Incidente 4 %", "linea", recta=True)
d.flecha("a", "r2", "Sin incidente 96 %", "linea", recta=True)
d.flecha("b", "r3", "Incidente 25 %", "linea", recta=True)
d.flecha("b", "r4", "Sin incidente 75 %", "linea", recta=True)

d.leyenda(("arbol_decision", "Decisión", {"color": "ambar"}), ("arbol_azar", "Azar", {"color": "azul"}), ("arbol_resultado", "Resultado"))

d.guardar("33-arbol-decision.svg", drawio=True)
