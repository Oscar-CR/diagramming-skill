from diagramas import *

d = Diagrama("VSM actual: Login por correo y contraseña", "Datos ilustrativos · 2,000 accesos por día", celda=(175, 150))

d.nodo("u", "vsm_externo", 0, 0, "Usuario (solicita)")
d.nodo("m", "proceso", 2.5, 0, "Motor BPMS")
d.nodo("c", "vsm_externo", 5, 0, "Usuario (recibe)")
d.nodo("i1", "vsm_inventario", 0, 1.5, "3 solicitudes\n0.2 s")
d.nodo("a", "vsm_proceso", 1.2, 1.5, "Validar", datos=["T/C = 0.4 s", "Error = 6 %", "Disp. = 99 %"])
d.nodo("i2", "vsm_inventario", 2.5, 1.5, "2 solicitudes\n0.1 s")
d.nodo("b", "vsm_proceso", 3.8, 1.5, "Crear sesión", datos=["T/C = 0.1 s", "Error = 1 %", "Disp. = 99 %"])
d.nodo("i3", "vsm_inventario", 5, 1.5, "1 solicitud\n0.1 s")
d.nodo("k", "vsm_kaizen", 1.2, 0.72, "Indexar correo", "ambar", w=160, h=70)

d.flecha("c", "m", "demanda", "electronica", recta=True)
d.flecha("m", "u", "turno", "electronica", recta=True)
d.flecha("u", "i1", "credenciales")
d.flecha("i1", "a", tipo="empuje")
d.flecha("a", "i2", tipo="empuje")
d.flecha("i2", "b", tipo="empuje")
d.flecha("b", "i3", tipo="empuje")
d.flecha("i3", "c", "acceso")
d.linea_tiempo(2.35, [
    (-0.3, 0.6, "0.2 s", "espera"),
    (0.6, 1.8, "0.4 s", "valor"),
    (1.8, 3.2, "0.1 s", "espera"),
    (3.2, 4.4, "0.1 s", "valor"),
    (4.4, 5.4, "0.1 s", "espera"),
], "Plazo total: 0.9 s · Valor agregado: 0.5 s")

d.guardar("05-vsm.svg", drawio=True)
