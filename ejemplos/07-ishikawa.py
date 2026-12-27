from diagramas import *

d = Ishikawa("Ishikawa: fallos de acceso", "6 % de accesos fallan (ilustrativo)", {
    "Método": ["Política de bloqueo estricta", "Sin recuperación clara"],
    "Máquina": ["Pool de conexiones agotado", ("Oracle lento", ["Correo sin índice"])],
    "Personas": ["Olvidan la contraseña", "Escriben mal el correo"],
    "Material": ["Usuarios duplicados"],
    "Medición": ["Intentos sin registrar"],
    "Medio ambiente": ["Red inestable"],
}, "Hipótesis por comprobar con datos")

d.guardar("07-ishikawa.svg", drawio=True)
