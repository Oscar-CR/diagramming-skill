from diagramas import *

d = Diagrama("Clases: autenticación", "UML 2.5.1", norma="clases", celda=(330, 210))

d.nodo("s", "clase", 0, 0, "ServicioAutenticacion", "azul", atributos=["- maxIntentos: int = 5"], metodos=["+ autenticar(c: Credenciales): Sesion", "- verificarHash(clave: String): boolean"])
d.nodo("r", "clase", 1.15, 0, "RepositorioUsuarios", estereotipo="interface", metodos=["+ buscarPorCorreo(correo: String): Usuario", "+ guardar(u: Usuario): void"])
d.nodo("o", "clase", 2.3, 0, "RepositorioOracle", metodos=["+ buscarPorCorreo(correo: String): Usuario", "+ guardar(u: Usuario): void"])
d.nodo("c", "clase", 0, 1, "Credenciales", atributos=["- correo: String", "- contrasena: String"])
d.nodo("u", "clase", 1.15, 1, "Usuario", atributos=["- id: long", "- correo: String", "- hash: String", "- estado: EstadoCuenta"], metodos=["+ bloquear(): void"])
d.nodo("e", "clase", 2.3, 1, "Sesion", atributos=["- token: String", "- expira: Instant"], metodos=["+ estaVigente(): boolean"])

d.flecha("s", "r", tipo="dependencia")
d.flecha("o", "r", tipo="realizacion")
d.flecha("s", "c", tipo="dependencia")
d.flecha("r", "u", tipo="dependencia")
d.flecha("u", "e", "abre", "asociacion", m1="1", m2="0..*")

d.guardar("13-clases.svg", drawio=True)
