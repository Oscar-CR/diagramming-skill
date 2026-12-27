from diagramas import *

d = Diagrama("Casos de uso: acceso al BPMS", "UML 2.5.1", norma="casos_uso", celda=(250, 115))

d.nodo("u", "actor", 0, 1, "Usuario")
d.nodo("a", "actor", 3.4, 1, "Administrador")
d.nodo("l", "caso_uso", 1, 0.5, "Iniciar sesión")
d.nodo("r", "caso_uso", 1, 2, "Restablecer contraseña")
d.nodo("v", "caso_uso", 2.3, 0, "Validar credenciales")
d.nodo("k", "caso_uso", 2.3, 1, "Bloquear cuenta")
d.nodo("d", "caso_uso", 2.3, 2, "Desbloquear cuenta")
d.grupo("s", "BPMS", ["l", "r", "v", "k", "d"], "sistema")

d.flecha("u", "l", tipo="asociacion", recta=True)
d.flecha("u", "r", tipo="asociacion", recta=True)
d.flecha("a", "d", tipo="asociacion", recta=True)
d.flecha("l", "v", "«include»", "dependencia", recta=True)
d.flecha("k", "l", "«extend»", "dependencia", recta=True)

d.guardar("08-casos-de-uso.svg", drawio=True)
