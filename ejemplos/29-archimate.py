from diagramas import *

d = Diagrama("ArchiMate: acceso al BPMS", "ArchiMate 3.2", celda=(260, 130))

d.nodo("u", "archimate", 0, 0, "Usuario", "ambar", tipo="actor")
d.nodo("p", "archimate", 1, 0, "Iniciar sesión", "ambar", aspecto="comportamiento", tipo="proceso")
d.nodo("g", "archimate", 2, 0, "Proteger el acceso", "morado", aspecto="motivacion", tipo="objetivo")
d.nodo("s", "archimate", 1, 1, "Servicio de autenticación", "cian", aspecto="comportamiento", tipo="servicio", w=200)
d.nodo("b", "archimate", 1, 2, "BPMS", "cian", tipo="componente")
d.nodo("d", "archimate", 2, 1, "Datos de usuario", "cian", tipo="objeto")
d.nodo("n", "archimate", 1, 3, "Servidor de aplicaciones", "verde", tipo="nodo", w=200)
d.nodo("o", "archimate", 2, 3, "Oracle Database", "verde", tipo="nodo")

d.flecha("u", "p", tipo="asignacion")
d.flecha("s", "p", tipo="servicio")
d.flecha("b", "s", tipo="realizacion")
d.flecha("s", "d", tipo="acceso")
d.flecha("n", "b", tipo="servicio")
d.flecha("o", "n", tipo="servicio")
d.flecha("p", "g", "+", "dependencia")

d.leyenda(("color:ambar", "Negocio"), ("color:cian", "Aplicación"), ("color:verde", "Tecnología"), ("color:morado", "Motivación"), ("linea:asignacion", "Asignación"), ("linea:servicio", "Sirve a"), ("linea:realizacion", "Realización"), ("linea:acceso", "Acceso"), ("linea:dependencia", "Influencia"))

d.guardar("29-archimate.svg", drawio=True)
