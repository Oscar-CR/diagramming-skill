from diagramas import *

d = Diagrama("Componentes: Autenticación", "C4 nivel 3", norma="c4", celda=(360, 190))

d.nodo("c", "c4_componente", 0, 0, "Controlador de acceso", "azul", tec="Componente: REST", desc="Recibe credenciales")
d.nodo("v", "c4_componente", 1, 0, "Verificador", "azul", tec="Componente: Java", desc="Compara el hash")
d.nodo("i", "c4_componente", 0, 1, "Control de intentos", "azul", tec="Componente: Java", desc="Cuenta fallos y bloquea")
d.nodo("r", "c4_componente", 1, 1, "Repositorio", "azul", tec="Componente: JDBC", desc="Lee y guarda usuarios")
d.nodo("o", "c4_bd", 2, 1, "Base de datos", "gris", tec="Contenedor: Oracle", desc="Usuarios y sesiones")
d.grupo("g", "Autenticación [Contenedor]", ["c", "v", "i", "r"], margen=30)

d.flecha("c", "v", "Pide verificar a")
d.flecha("c", "i", "Informa fallos a")
d.flecha("v", "r", "Obtiene usuario de")
d.flecha("i", "r", "Guarda intentos con")
d.flecha("r", "o", "Ejecuta SQL en [JDBC/TCP]")

d.leyenda(("color:azul", "Componente"), ("color:gris", "Fuera del contenedor"), ("linea:flujo", "Interacción"))

d.guardar("28-c4-componentes.svg", drawio=True)
