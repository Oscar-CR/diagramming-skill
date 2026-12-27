from diagramas import *

d = Diagrama("Chen: acceso", "Entidad-relación conceptual", norma="er", celda=(205, 120))

d.nodo("u", "er_entidad", 0, 1, "USUARIO")
d.nodo("a", "er_relacion", 1.1, 1, "Abre")
d.nodo("s", "er_entidad", 2.2, 1, "SESIÓN")
d.nodo("t", "er_relacion", 0, 2.1, "Tiene")
d.nodo("r", "er_entidad", 1.1, 2.1, "ROL")
d.nodo("c", "er_atributo", -0.8, 0.2, "correo", clave=True)
d.nodo("p", "er_atributo", 0, 0, "contraseña")
d.nodo("e", "er_atributo", -0.95, 1, "estado")
d.nodo("k", "er_atributo", 1.8, 0, "token", clave=True)
d.nodo("v", "er_atributo", 2.6, 0, "vigente", derivado=True)
d.nodo("n", "er_atributo", 2.1, 2.1, "nombre", clave=True)

d.flecha("u", "a", tipo="linea", recta=True, m1="1")
d.flecha("s", "a", tipo="doble", recta=True, m1="N")
d.flecha("u", "t", tipo="doble", recta=True, m1="N")
d.flecha("r", "t", tipo="linea", recta=True, m1="M")
d.flecha("c", "u", tipo="linea", recta=True)
d.flecha("p", "u", tipo="linea", recta=True)
d.flecha("e", "u", tipo="linea", recta=True)
d.flecha("k", "s", tipo="linea", recta=True)
d.flecha("v", "s", tipo="linea", recta=True)
d.flecha("n", "r", tipo="linea", recta=True)

d.guardar("23-chen.svg", drawio=True)
