from diagramas import *

d = Diagrama("Comunicación: Login por correo y contraseña", "UML 2.5.1 · acceso correcto", celda=(300, 170))

d.nodo("u", "actor", 0, 0, "Usuario")
d.nodo("f", "objeto", 1, 0, ":Formulario", w=180)
d.nodo("m", "objeto", 2, 0, ":MotorBPMS", w=180)
d.nodo("a", "objeto", 2, 1, ":ServicioAutenticacion", w=180)
d.nodo("r", "objeto", 0.9, 1, ":RepositorioUsuarios", w=180)

d.flecha("u", "f", "1: enviar()", "navegable", recta=True)
d.flecha("f", "m", "1.1: iniciar()", "navegable", recta=True)
d.flecha("m", "a", "1.1.1: autenticar()", "navegable", recta=True)
d.flecha("a", "r", "1.1.1.1: buscar()", "navegable", recta=True)

d.guardar("10-comunicacion.svg", drawio=True)
