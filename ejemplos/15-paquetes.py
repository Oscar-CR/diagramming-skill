from diagramas import *

d = Diagrama("Paquetes: módulo de acceso", "UML 2.5.1", celda=(260, 150))

d.nodo("p", "paquete", 0, 0, "presentacion")
d.nodo("b", "paquete", 1, 0, "proceso")
d.nodo("a", "paquete", 1, 1, "autenticacion")
d.nodo("d", "paquete", 0, 1, "persistencia")
d.nodo("c", "paquete", 2, 1, "comun")

d.flecha("p", "b", "«import»", "dependencia")
d.flecha("b", "a", "«import»", "dependencia")
d.flecha("a", "d", "«import»", "dependencia")
d.flecha("a", "c", "«import»", "dependencia")

d.guardar("15-paquetes.svg", drawio=True)
