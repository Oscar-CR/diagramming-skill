from diagramas import *

d = Diagrama("DFD de contexto: acceso al BPMS", "Gane-Sarson · nivel 0", norma="dfd", celda=(330, 150))

d.nodo("u", "dfd_entidad", 0, 0, "Usuario", "gris")
d.nodo("p", "dfd_proceso", 1, 0, "Controlar acceso", num="0")
d.nodo("a", "dfd_entidad", 2, 0, "Administrador", "gris")

d.flecha("u", "p", "credenciales")
d.flecha("p", "u", "resultado de acceso")
d.flecha("p", "a", "aviso de bloqueo")

d.guardar("24-dfd-contexto.svg", drawio=True)
