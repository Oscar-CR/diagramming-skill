from diagramas import *

d = Diagrama("Mapa conceptual: autenticación", "Cada par se lee como una oración", celda=(260, 130))

d.nodo("u", "estado", 0, 0, "Usuario")
d.nodo("c", "estado", 1, 0, "Credenciales")
d.nodo("b", "estado", 2, 0, "BPMS")
d.nodo("o", "estado", 2, 1, "Oracle")
d.nodo("h", "estado", 1, 1, "Hash de contraseña")
d.nodo("s", "estado", 3, 0, "Sesión")

d.flecha("u", "c", "presenta")
d.flecha("b", "c", "verifica")
d.flecha("b", "o", "consulta")
d.flecha("o", "h", "guarda")
d.flecha("c", "h", "se compara con")
d.flecha("b", "s", "abre")

d.guardar("35-mapa-conceptual.svg", drawio=True)
