from diagramas import *

d = Diagrama("Contexto del sistema: BPMS", "C4 nivel 1", norma="c4", celda=(360, 190))

d.nodo("u", "c4_persona", 0, 0, "Usuario", "azul", tec="Persona", desc="Atiende tareas de sus procesos")
d.nodo("b", "c4_sistema", 1, 0, "BPMS", "azul", tec="Sistema", desc="Autentica usuarios y ejecuta procesos")
d.nodo("c", "c4_sistema", 2, 0, "Servicio de correo", "gris", tec="Sistema externo", desc="Entrega avisos de bloqueo")

d.flecha("u", "b", "Inicia sesión y atiende tareas en")
d.flecha("b", "c", "Envía avisos mediante")

d.leyenda(("c4_persona", "Persona", {"color": "azul"}), ("color:azul", "Propio"), ("color:gris", "Externo"), ("linea:flujo", "Interacción"))

d.guardar("26-c4-contexto.svg", drawio=True)
