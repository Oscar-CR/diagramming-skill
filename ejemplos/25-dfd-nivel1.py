from diagramas import *

d = Diagrama("DFD nivel 1: acceso al BPMS", "Gane-Sarson", norma="dfd", celda=(320, 180))

d.nodo("u", "dfd_entidad", 0, 1, "Usuario", "gris")
d.nodo("p1", "dfd_proceso", 1, 1, "Verificar credenciales", num="1")
d.nodo("d1", "dfd_almacen", 2, 1, "USUARIO", num="D1")
d.nodo("p2", "dfd_proceso", 1, 0, "Abrir sesión", num="2")
d.nodo("p3", "dfd_proceso", 1, 2, "Gestionar rechazo", num="3")
d.nodo("a", "dfd_entidad", 2, 2, "Administrador", "gris")
d.nodo("d2", "dfd_almacen", 2, 0, "SESION", num="D2")

d.flecha("u", "p1", "credenciales")
d.flecha("d1", "p1", "hash y estado")
d.flecha("p1", "p2", "usuario verificado")
d.flecha("p1", "p3", "intento fallido")
d.flecha("p2", "d2", "sesión nueva")
d.flecha("p2", "u", "acceso concedido")
d.flecha("p3", "d1", "intentos y estado")
d.flecha("p3", "a", "aviso de bloqueo")
d.flecha("p3", "u", "acceso rechazado")

d.guardar("25-dfd-nivel1.svg", drawio=True)
