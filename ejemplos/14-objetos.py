from diagramas import *

d = Diagrama("Objetos: un acceso correcto", "UML 2.5.1", celda=(280, 150))

d.nodo("u", "clase", 0, 0, "ana: Usuario", instancia=True, atributos=["id = 1024", "correo = \"ana@ejemplo.com\"", "estado = ACTIVA"])
d.nodo("s", "clase", 1.2, 0, "s1: Sesion", instancia=True, atributos=["token = \"a1b2…\"", "expira = 18:30"])
d.nodo("r", "clase", 0, 1, "r1: Rol", instancia=True, atributos=["nombre = \"Analista\""])

d.flecha("u", "s", tipo="linea")
d.flecha("u", "r", tipo="linea")

d.guardar("14-objetos.svg", drawio=True)
