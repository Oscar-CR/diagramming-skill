from diagramas import *

d = Secuencia("Secuencia: Login por correo y contraseña", [
    ("u", "actor", "Usuario"),
    ("f", "frontera", "Formulario de acceso"),
    ("m", "control", "Motor BPMS"),
    ("a", "control", "Servicio de autenticación"),
    ("o", "bd", "Oracle"),
], [
    ("sync", "u", "f", "enviar(correo, contraseña)"),
    ("sync", "f", "m", "iniciarProceso(credenciales)"),
    ("sync", "m", "a", "autenticar(correo, contraseña)"),
    ("sync", "a", "o", "consultarUsuario(correo)"),
    ("ret", "o", "a", "usuario, hash, estado"),
    ("sync", "a", "a", "verificarHash()"),
    ("alt", "válida y cuenta activa"),
    ("sync", "a", "o", "guardarSesion()"),
    ("ret", "o", "a", ""),
    ("ret", "a", "m", "token"),
    ("ret", "m", "f", "acceso"),
    ("ret", "f", "u", "bandeja de tareas"),
    ("else", "inválida"),
    ("sync", "a", "o", "registrarIntento()"),
    ("ret", "o", "a", "intentos"),
    ("opt", "intentos = 5"),
    ("sync", "a", "o", "bloquearCuenta()"),
    ("ret", "o", "a", ""),
    ("fin",),
    ("ret", "a", "m", "acceso denegado"),
    ("ret", "m", "f", "error"),
    ("ret", "f", "u", "error genérico"),
    ("fin",),
], "UML 2.5.1", True)

d.guardar("09-secuencia.svg", drawio=True)
