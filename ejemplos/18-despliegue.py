from diagramas import *

d = Diagrama("Despliegue: acceso al BPMS", "UML 2.5.1", celda=(270, 170))

d.nodo("n", "nodo", 0, 0, "Navegador", est="executionEnvironment", w=200)
d.nodo("s", "nodo", 1, 0, "Servidor BPMS", est="device")
d.nodo("o", "nodo", 2, 0, "Oracle Database", est="executionEnvironment", w=200)
d.nodo("a", "artefacto", 1, 1, "login.war", est="artifact")
d.nodo("q", "artefacto", 2, 1, "usuarios.sql", est="artifact")

d.flecha("n", "s", "HTTPS 443", "asociacion")
d.flecha("s", "o", "TCP 1521", "asociacion")
d.flecha("a", "s", "«deploy»", "dependencia")
d.flecha("q", "o", "«deploy»", "dependencia")

d.guardar("18-despliegue.svg", drawio=True)
