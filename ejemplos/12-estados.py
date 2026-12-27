from diagramas import *

d = Diagrama("Estados: cuenta de usuario", "UML 2.5.1", norma="estados", celda=(300, 150))

d.nodo("i", "inicial", 0, 0)
d.nodo("a", "estado", 1, 0, "Activa")
d.nodo("s", "estado", 2.2, 0, "En sesión")
d.nodo("b", "estado", 1, 1, "Bloqueada")
d.nodo("x", "estado", 2.2, 1, "Dada de baja")
d.nodo("f", "final", 3, 1)

d.flecha("i", "a", "crear")
d.flecha("a", "s", "autenticar [válida] / crear sesión")
d.flecha("s", "a", "cerrar sesión")
d.flecha("a", "b", "fallo [intentos = 5] / avisar")
d.flecha("b", "a", "desbloquear")
d.flecha("b", "x", "dar de baja")
d.flecha("x", "f")

d.guardar("12-estados.svg", drawio=True)
