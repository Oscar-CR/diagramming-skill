from diagramas import *

d = Diagrama("Flujo con carriles: Login por correo y contraseña", "Quién hace cada paso", norma="flujo", celda=(195, 125))
d.pool("p", "Login", 0, 5, 0, [("Usuario", 1), ("BPMS", 1), ("Oracle", 1)])

d.nodo("i", "terminador", 0, 0, "Inicio", "verde", w=120)
d.nodo("c", "entrada_manual", 1, 0, "Capturar credenciales")
d.nodo("v", "proceso", 1, 1, "Solicitar usuario")
d.nodo("b", "proceso", 1, 2, "Consultar usuario")
d.nodo("o", "decision", 2.1, 1, "¿Acceso válido?", "ambar")
d.nodo("s", "proceso", 3.3, 1, "Crear sesión")
d.nodo("g", "proceso", 3.3, 2, "Guardar sesión")
d.nodo("w", "pantalla", 4.2, 0, "Ver bandeja de tareas")
d.nodo("f", "terminador", 5, 0, "Fin", "verde", w=120)
d.nodo("e", "pantalla", 2.1, 0, "Ver mensaje de error")

d.flecha("i", "c")
d.flecha("c", "v")
d.flecha("v", "b")
d.flecha("b", "o")
d.flecha("o", "s", "Sí")
d.flecha("s", "g")
d.flecha("g", "w")
d.flecha("w", "f")
d.flecha("o", "e", "No")
d.flecha("e", "c")

d.guardar("02-flujo-carriles.svg", drawio=True)
