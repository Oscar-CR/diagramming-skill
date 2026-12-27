from diagramas import *

d = Diagrama("Contenedores: BPMS", "C4 nivel 2", norma="c4", celda=(360, 210))

d.nodo("u", "c4_persona", 0, 0, "Usuario", "azul", tec="Persona", desc="Atiende tareas")
d.nodo("w", "c4_web", 0, 1, "Portal", "azul", tec="Contenedor: aplicación web", desc="Formulario de acceso y bandeja")
d.nodo("m", "c4_contenedor", 1, 1, "Motor BPMS", "azul", tec="Contenedor: Java", desc="Ejecuta el proceso de login")
d.nodo("a", "c4_contenedor", 1, 2, "Autenticación", "azul", tec="Contenedor: Java", desc="Verifica credenciales y sesiones")
d.nodo("o", "c4_bd", 0, 2, "Base de datos", "azul", tec="Contenedor: Oracle", desc="Usuarios, intentos y sesiones")
d.grupo("s", "BPMS [Sistema]", ["w", "m", "a", "o"], margen=30)

d.flecha("u", "w", "Captura credenciales en [HTTPS]")
d.flecha("w", "m", "Inicia el proceso en [JSON/HTTPS]")
d.flecha("m", "a", "Solicita autenticar a [JSON/HTTPS]")
d.flecha("a", "o", "Consulta usuarios en [JDBC/TCP]")

d.leyenda(("c4_persona", "Persona", {"color": "azul"}), ("color:azul", "Propio"), ("color:gris", "Externo"), ("linea:flujo", "Interacción"))

d.guardar("27-c4-contenedores.svg", drawio=True)
