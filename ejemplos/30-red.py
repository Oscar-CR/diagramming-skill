from diagramas import *

d = Diagrama("Topología: acceso al BPMS", "Vista lógica · direcciones omitidas", celda=(200, 150))

d.nodo("u", "portatil", 0, 0, "Usuario")
d.nodo("i", "internet", 1, 0, "Internet")
d.nodo("f", "cortafuegos", 2, 0, "Cortafuegos", "rojo")
d.nodo("l", "balanceador", 3, 0, "Balanceador", "azul")
d.nodo("a", "servidor", 4, -0.45, "BPMS 1", "azul")
d.nodo("b", "servidor", 4, 0.45, "BPMS 2", "azul")
d.nodo("g", "cortafuegos", 5, 0, "Cortafuegos interno", "rojo")
d.nodo("o", "bd", 6.2, 0, "Oracle", "verde")
d.grupo("z1", "Zona de aplicación", ["l", "a", "b"], color="azul")
d.grupo("z2", "Zona de datos", ["o"], color="verde")

d.flecha("u", "i", tipo="linea")
d.flecha("i", "f", "HTTPS 443", "linea")
d.flecha("f", "l", tipo="linea")
d.flecha("l", "a", tipo="linea")
d.flecha("l", "b", tipo="linea")
d.flecha("a", "g", tipo="linea")
d.flecha("b", "g", tipo="linea")
d.flecha("g", "o", "TCP 1521", "linea")

d.guardar("30-red.svg", drawio=True)
