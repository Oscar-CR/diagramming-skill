from diagramas import *

d = Diagrama("PERT/CPM: implantar el login", "Días · la ruta crítica va en rojo", celda=(215, 130))

d.nodo("a", "pert", 0, 0.5, "Diseño", "rojo", ip="0", dur="5", fp="5", it="0", holgura="0", ft="5")
d.nodo("b", "pert", 1, 0, "Servicio", "rojo", ip="5", dur="8", fp="13", it="5", holgura="0", ft="13")
d.nodo("c", "pert", 1, 1, "Formulario", "blanco", ip="5", dur="4", fp="9", it="9", holgura="4", ft="13")
d.nodo("e", "pert", 2, 0.5, "Integración", "rojo", ip="13", dur="3", fp="16", it="13", holgura="0", ft="16")
d.nodo("f", "pert", 3, 0.5, "Pruebas", "rojo", ip="16", dur="4", fp="20", it="16", holgura="0", ft="20")

d.flecha("a", "b")
d.flecha("a", "c")
d.flecha("b", "e")
d.flecha("c", "e")
d.flecha("e", "f")

d.nodo("l", "pert", 0, 1.7, "Actividad", "gris", ip="Inicio t.", dur="Dur.", fp="Fin t.", it="Inicio T.", holgura="Holg.", ft="Fin T.", w=190)
d.nodo("ln", "anotacion", 1.1, 1.7, "t. = temprano · T. = tardío", w=200)

d.guardar("34-pert.svg", drawio=True)
