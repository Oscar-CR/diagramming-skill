from diagramas import *

d = Diagrama("Vista global de interacción: acceso", "UML 2.5.1", norma="actividad", celda=(260, 115))

d.nodo("i", "inicial", 0, 0)
d.nodo("a", "actividad", 0, 1, "Autenticar", est="ref")
d.nodo("q", "fusion", 0, 2)
d.nodo("s", "actividad", 0, 3, "Abrir sesión", est="ref")
d.nodo("f", "final", 0, 4)
d.nodo("k", "actividad", 1, 2, "Gestionar rechazo", est="ref")
d.nodo("f2", "final", 1, 3)

d.flecha("i", "a")
d.flecha("a", "q")
d.flecha("q", "s", "[válido]")
d.flecha("s", "f")
d.flecha("q", "k", "[no válido]")
d.flecha("k", "f2")

d.guardar("20-interaccion-global.svg", drawio=True)
