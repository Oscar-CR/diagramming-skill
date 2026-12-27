from diagramas import *

d = Diagrama("Estructura compuesta: ServicioAutenticacion", "UML 2.5.1", celda=(250, 130))

d.nodo("v", "objeto", 0, 0, "validador: Validador", w=185)
d.nodo("h", "objeto", 1, 0, "cifrador: Hash", w=185)
d.nodo("r", "objeto", 0, 1, "repo: RepositorioUsuarios", w=185)
d.nodo("g", "objeto", 1, 1, "sesiones: GestorSesion", w=185)
d.grupo("s", "ServicioAutenticacion", ["v", "h", "r", "g"], "sistema")

d.flecha("v", "h", tipo="linea")
d.flecha("v", "r", tipo="linea")
d.flecha("r", "g", tipo="linea")

d.guardar("17-estructura-compuesta.svg", drawio=True)
