from diagramas import *

d = Diagrama("Perfil: seguridad del BPMS", "UML 2.5.1", celda=(290, 150))

d.nodo("m", "clase", 0, 0, "Class", estereotipo="metaclass")
d.nodo("o", "clase", 1, 0, "Operation", estereotipo="metaclass")
d.nodo("s", "clase", 0, 1, "DatoSensible", estereotipo="stereotype", atributos=["cifrado: Boolean"])
d.nodo("a", "clase", 1, 1, "Auditable", estereotipo="stereotype", atributos=["nivel: Integer"])

d.flecha("s", "m")
d.flecha("a", "o")
d.grupo("p", "«profile» SeguridadBPMS", ["m", "o", "s", "a"], "paquete")

d.guardar("21-perfil.svg", drawio=True)
