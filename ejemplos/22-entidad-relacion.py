from diagramas import *

d = Diagrama("Modelo de datos: acceso", "Entidad-relación, pata de gallo · Oracle", norma="er", celda=(385, 215))

d.nodo("u", "tabla", 1, 0, "USUARIO", "azul", columnas=[
    ("PK", "ID_USUARIO", "NUMBER"),
    ("UK", "CORREO", "VARCHAR2(160)"),
    ("", "HASH_CLAVE", "VARCHAR2(255)"),
    ("", "ESTADO", "VARCHAR2(12)"),
    ("", "INTENTOS", "NUMBER(2)"),
])
d.nodo("s", "tabla", 2, 0, "SESION", columnas=[("PK", "ID_SESION", "NUMBER"), ("FK", "ID_USUARIO", "NUMBER"), ("", "EXPIRA", "TIMESTAMP")])
d.nodo("i", "tabla", 0, 0, "INTENTO_ACCESO", columnas=[
    ("PK", "ID_INTENTO", "NUMBER"),
    ("FK", "ID_USUARIO", "NUMBER"),
    ("", "FECHA", "TIMESTAMP"),
    ("", "EXITOSO", "NUMBER(1)"),
])
d.nodo("x", "tabla", 1, 1, "USUARIO_ROL", "gris", columnas=[("PK,FK", "ID_USUARIO", "NUMBER"), ("PK,FK", "ID_ROL", "NUMBER")])
d.nodo("r", "tabla", 2, 1, "ROL", columnas=[("PK", "ID_ROL", "NUMBER"), ("UK", "NOMBRE", "VARCHAR2(60)")])

d.flecha("u", "s", "abre", "er_no_identificante", c1="1", c2="0..*")
d.flecha("u", "i", "genera", "er_no_identificante", c1="1", c2="0..*")
d.flecha("u", "x", "tiene", "er", c1="1", c2="1..*")
d.flecha("r", "x", "se asigna en", "er", c1="1", c2="0..*")

d.guardar("22-entidad-relacion.svg", drawio=True)
