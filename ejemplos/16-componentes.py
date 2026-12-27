from diagramas import *

d = Diagrama("Componentes: acceso al BPMS", "UML 2.5.1", celda=(200, 150))

d.nodo("w", "componente", 0, 0, "Portal de acceso")
d.nodo("i1", "interfaz", 1, 0, "IProceso")
d.nodo("m", "componente", 2, 0, "Motor BPMS")
d.nodo("i2", "interfaz", 2, 1, "IAutenticacion")
d.nodo("a", "componente", 2, 2, "Autenticación")
d.nodo("i3", "interfaz", 1, 2, "IUsuarios")
d.nodo("p", "componente", 0, 2, "Persistencia Oracle")

d.flecha("w", "i1", tipo="dependencia")
d.flecha("m", "i2", tipo="dependencia")
d.flecha("a", "i3", tipo="dependencia")
d.flecha("m", "i1", tipo="linea")
d.flecha("a", "i2", tipo="linea")
d.flecha("p", "i3", tipo="linea")

d.guardar("16-componentes.svg", drawio=True)
