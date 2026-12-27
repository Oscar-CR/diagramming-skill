from diagramas import *

d = Diagrama("SIPOC: Login por correo y contraseña", "Alcance: de la captura al acceso", celda=(215, 110))

d.nodo("h0", "proceso", 0, 0, "Proveedores", "gris", h=40, w=190)
d.nodo("n00", "proceso", 0, 0.65, "Usuario", w=190, h=48)
d.nodo("n01", "proceso", 0, 1.25, "Área de seguridad", w=190, h=48)
d.nodo("n02", "proceso", 0, 1.85, "Oracle", w=190, h=48)
d.nodo("h1", "proceso", 1, 0, "Entradas", "azul", h=40, w=190)
d.nodo("n10", "proceso", 1, 0.65, "Correo y contraseña", w=190, h=48)
d.nodo("n11", "proceso", 1, 1.25, "Política de bloqueo", w=190, h=48)
d.nodo("n12", "proceso", 1, 1.85, "Registro del usuario", w=190, h=48)

d.flecha("h0", "h1")

d.nodo("h2", "proceso", 2, 0, "Proceso", "ambar", h=40, w=190)
d.nodo("n20", "proceso", 2, 0.65, "1. Capturar credenciales", w=190, h=48)
d.nodo("n21", "proceso", 2, 1.25, "2. Buscar usuario", w=190, h=48)
d.nodo("n22", "proceso", 2, 1.85, "3. Verificar contraseña", w=190, h=48)
d.nodo("n23", "proceso", 2, 2.4499999999999997, "4. Crear sesión", w=190, h=48)
d.nodo("n24", "proceso", 2, 3.05, "5. Entregar acceso", w=190, h=48)

d.flecha("h1", "h2")

d.nodo("h3", "proceso", 3, 0, "Salidas", "azul", h=40, w=190)
d.nodo("n30", "proceso", 3, 0.65, "Sesión activa", w=190, h=48)
d.nodo("n31", "proceso", 3, 1.25, "Registro del intento", w=190, h=48)

d.flecha("h2", "h3")

d.nodo("h4", "proceso", 4, 0, "Clientes", "gris", h=40, w=190)
d.nodo("n40", "proceso", 4, 0.65, "Usuario", w=190, h=48)
d.nodo("n41", "proceso", 4, 1.25, "Auditoría", w=190, h=48)

d.flecha("h3", "h4")

d.guardar("06-sipoc.svg", drawio=True)
