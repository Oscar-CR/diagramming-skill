from diagramas import *

d = Tiempos("Tiempos: Login por correo y contraseña", [
    (
        "Formulario",
        ["Con acceso", "Esperando", "Capturando"],
        [(0, "Capturando"), (100, "Esperando"), (700, "Con acceso")],
    ),
    (
        "Servicio de autenticación",
        ["Procesando", "Libre"],
        [(0, "Libre"), (150, "Procesando"), (650, "Libre")],
    ),
    ("Oracle", ["Consultando", "Inactivo"], [(0, "Inactivo"), (200, "Consultando"), (400, "Inactivo")]),
], 800, "ms", "UML 2.5.1 · tiempos ilustrativos", mensajes=[(150, 0, 1, "autenticar()"), (200, 1, 2, "consultar()")], restricciones=[(1, 150, 650, "menos de 500 ms")])

d.guardar("19-tiempos.svg", drawio=True)
