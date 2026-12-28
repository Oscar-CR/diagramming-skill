# UML

Contenido: reglas de UML 2.5.1 · ejemplos.

## UML 2.5.1

UML define 14 tipos. **Estructura:** clases, objetos, paquetes, componentes, estructura compuesta, despliegue y perfil. **Comportamiento:** casos de uso, actividad, estados, secuencia, comunicación, tiempos y vista global de interacción.

**Clases**
- Tres compartimentos: nombre, atributos, operaciones. Atributo: `visibilidad nombre: Tipo [multiplicidad] = valor`. Operación: `visibilidad nombre(parámetro: Tipo): Tipo`.
- Visibilidad: `+` pública, `-` privada, `#` protegida, `~` de paquete. Clases en singular y con mayúscula inicial. Las abstractas van en cursiva y los miembros estáticos subrayados.
- Relaciones, de más débil a más fuerte: dependencia (la usa de paso), asociación (la conoce), agregación (la agrupa), composición (la contiene y la destruye consigo). La herencia exige que «es un» sea cierto siempre.
- En la composición, la parte pertenece a un solo todo: multiplicidad `1` o `0..1` del lado del rombo. Ante la duda entre agregación y asociación, usa asociación.
- Pon multiplicidad en ambos extremos de cada asociación. Un atributo cuyo tipo es otra clase del diagrama se dibuja como asociación, no dos veces.

**Objetos:** `clase` con `instancia=True`, nombre `nombre: Clase` y atributos con valores (`estado = ACTIVA`) y enlaces sin multiplicidad.

**Casos de uso**
- El actor es un rol externo (persona, sistema o tiempo) y va fuera del límite del sistema. Los casos van dentro, con verbo en infinitivo y un resultado de valor para el actor.
- «include»: del caso base al incluido, cuando siempre ocurre. «extend»: del caso que extiende al base, cuando es opcional. La flecha apunta en sentidos opuestos: es el error más común.
- Entre actores solo hay generalización. Actor y caso se unen con asociación, normalmente sin flecha.
- No es un flujo: no muestra orden ni pasos internos. «Iniciar sesión» rara vez es un objetivo en sí mismo.

**Secuencia**
- El tiempo baja. Ordena los participantes de izquierda a derecha según entran en acción.
- Síncrono: línea continua y punta llena. Asíncrono: continua y punta abierta. Respuesta: guiones y punta abierta. Creación: guiones hasta la cabecera del objeto. Destrucción: X al final.
- La barra de activación abarca desde que recibe la llamada hasta que responde. El motor la calcula con `sync` y `ret`. Si un método envuelve varias llamadas, no lo dibujes como un mensaje a sí mismo ya terminado: ábrelo con `("activar", id)` y ciérralo con `("desactivar", id)`. Para el método que inicia el escenario, usa antes `("encontrado", id, "metodo()")`.
- Pasos disponibles: `("sync"|"async"|"ret"|"crear", de, a, texto)`, `("destruir"|"activar"|"desactivar", id)`, `("nota"|"perdido"|"encontrado", id, texto)`, `("ref", id1, id2, texto)`, `("alt"|"opt"|"loop"|"par"|"break"|"critical", guarda)`, `("else", guarda)`, `("fin",)`. Un `ret` con texto vacío es válido.
- En lenguajes con señales o eventos, comprueba si el receptor se ejecuta de inmediato (síncrono) o en diferido (asíncrono).
- Fragmentos: `alt` (alternativas), `opt` (opcional), `loop` (repetición), `par` (paralelo), `break` (interrupción), `critical` (indivisible), `ref` (otro diagrama). Cada rama lleva su guarda entre corchetes; el motor los pone.
- Los mensajes son operaciones con nombre (`validar(pedido)`), no frases largas. Un diagrama muestra un escenario.

**Actividad:** un `inicial`, acciones con verbo, `fusion` (rombo) para decidir y unir, y `barra` para bifurcar y sincronizar. Las condiciones van en `[corchetes]`, son excluyentes y cubren todos los casos. Lo que se bifurca con barra se une con barra. `final` termina toda la actividad; `final_flujo`, solo esa rama.

**Estados:** los nombres son situaciones («Pagado»), no acciones. Transición: `evento [guarda] / acción`. Un solo `inicial` por región, con una salida y ninguna entrada. Todo estado se alcanza, y solo el `final` puede quedar sin salida. Actividades internas: `entry /`, `do /`, `exit /`. Usa `historial` para volver al último subestado.

**Componentes:** cada pieza es sustituible y se comunica por interfaces. La provista se dibuja con círculo (`interfaz`); la requerida, con una `dependencia` hacia ese círculo. Rotula la interfaz, no la tecnología interna.

**Estructura compuesta:** partes (`objeto` con `rol: Tipo`) dentro de un `grupo` de estilo `sistema` que representa la clase, unidas por conectores.

**Despliegue:** `nodo` con «device» o «executionEnvironment»; dentro o unido con «deploy», el `artefacto` real (`portal.war`). Las líneas entre nodos llevan el protocolo.

**Paquetes:** dependencias con guiones, sin ciclos. «import» y «access» donde aplique.

**Comunicación:** `objeto` unidos con líneas `recta=True`, y mensajes numerados jerárquicamente (`1:`, `1.1:`, `2:`).

**Tiempos:** una franja por participante, estados en vertical y tiempo en horizontal con escala uniforme. Cada franja declara su estado en t=0. Úsalo cuando importen las duraciones; si solo importa el orden, usa secuencia.

**Vista global de interacción:** como una actividad, pero cada nodo es un diagrama de interacción: `actividad` con `est="ref"`.

**Perfil:** «stereotype» que extiende una «metaclass», con flecha de punta llena.

## Ejemplos

Se ejecutan junto a `diagramas.py`.

### Clases

```python
from diagramas import *
d = Diagrama("Modelo de dominio: pedidos", "Diagrama de clases UML 2.5.1", norma="clases", celda=(290, 210))
d.nodo("cliente", "clase", 0, 0, "Cliente", atributos=["- id: UUID", "- nombre: String", "- correo: String [0..1]"], metodos=["+ registrar(): void"])
d.nodo("pedido", "clase", 1, 0, "Pedido", "azul", atributos=["- folio: String", "- fecha: Date", "- estado: EstadoPedido"], metodos=["+ total(): Money", "+ confirmar(): void"])
d.nodo("linea", "clase", 2, 0, "LineaPedido", atributos=["- cantidad: int", "- precio: Money"], metodos=["+ subtotal(): Money"])
d.nodo("pago", "clase", 1, 1, "Pago", abstracta=True, atributos=["# monto: Money"], metodos=["/+ procesar(): boolean"])
d.nodo("tarj", "clase", .5, 2, "PagoTarjeta", metodos=["+ procesar(): boolean"])
d.nodo("transf", "clase", 1.5, 2, "PagoTransferencia", metodos=["+ procesar(): boolean"])
d.nodo("aud", "clase", 2, 1, "Auditable", estereotipo="interface", metodos=["+ bitacora(): List<Evento>"])
d.flecha("cliente", "pedido", "realiza", "asociacion", m1="1", m2="0..*")
d.flecha("pedido", "linea", "", "composicion", m1="1", m2="1..*")
d.flecha("pedido", "pago", "", "asociacion", m1="1", m2="0..1")
d.flecha("tarj", "pago", "", "herencia", lados="arr-aba"); d.flecha("transf", "pago", "", "herencia", lados="arr-aba")
d.flecha("pago", "aud", "", "realizacion")
d.guardar("clases.svg")
```

### Secuencia con alternativas

```python
from diagramas import *
s = Secuencia("Inicio de sesión", [("u","actor","Usuario"), ("web","frontera","Pantalla de acceso"), ("api","control","Servicio de acceso"), ("bd","bd","Usuarios")], [
  ("sync","u","web","enviar credenciales"), ("sync","web","api","autenticar(correo, clave)"),
  ("sync","api","bd","buscarPorCorreo(correo)"), ("ret","bd","api","usuario"), ("sync","api","api","verificarHash()"), 
  ("alt","clave válida"), ("ret","api","web","token"), ("ret","web","u","mostrar inicio"),
  ("else","clave inválida"), ("async","api","bd","registrarIntento()"), ("nota","api","No revelar si falló el correo o la clave"), ("ret","api","web","acceso denegado"), ("ret","web","u","mostrar error"), ("fin",)],
  subtitulo="Secuencia UML 2.5.1", numerar=True)
s.guardar("secuencia.svg")
```

### Casos de uso

```python
from diagramas import *
d = Diagrama("Casos de uso: biblioteca", "UML 2.5.1", norma="casos_uso", celda=(230, 120))
d.nodo("lec", "actor", 0, 1, "Lector"); d.nodo("bib", "actor", 3.2, 1, "Bibliotecario")
d.nodo("bus", "caso_uso", 1, 0, "Buscar libro"); d.nodo("pre", "caso_uso", 1, 1, "Pedir préstamo"); d.nodo("ren", "caso_uso", 1, 2, "Renovar préstamo")
d.nodo("val", "caso_uso", 2.2, 1.5, "Validar credencial"); d.nodo("cat", "caso_uso", 2.2, .5, "Catalogar libro"); 
d.grupo("s", "Sistema de biblioteca", ["bus","pre","ren","val","cat"], "sistema")
for c in ("bus","pre","ren"): d.flecha("lec", c, tipo="asociacion", recta=True)
d.flecha("bib", "cat", tipo="asociacion", recta=True)
d.flecha("pre", "val", "«include»", "dependencia", recta=True); d.flecha("ren", "val", "«include»", "dependencia", recta=True)
d.guardar("casos.svg")
```

### Actividad

```python
from diagramas import *
d=Diagrama("Actividad: publicar artículo","UML 2.5.1",norma="actividad",celda=(200,95))
for n in [("i","inicial",1,0),("a","actividad",1,1,"Redactar"),("b1","barra",1,2),("r","actividad",.4,3,"Revisar estilo"),("s","actividad",1.6,3,"Revisar datos"),("b2","barra",1,4),("q","fusion",1,5),("p","actividad",1,6,"Publicar"),("f","final",1,7)]: d.nodo(*n,**({"w":260} if n[1]=="barra" else {}))
for a,b,t in [("i","a",""),("a","b1",""),("b1","r",""),("b1","s",""),("r","b2",""),("s","b2",""),("b2","q",""),("q","p","[aprobado]"),("q","a","[con cambios]"),("p","f","")]: d.flecha(a,b,t)
d.guardar("actv.svg")
```

### Estados

```python
from diagramas import *
d = Diagrama("Estados de un pedido", "Máquina de estados UML", norma="estados", celda=(320, 140))
d.nodo("i", "inicial", 0, 0); d.nodo("c", "estado", 1, 0, "Creado"); d.nodo("p", "estado", 2, 0, "Pagado", desc="entry / reservar"); d.nodo("e", "estado", 3, 0, "Enviado"); d.nodo("x", "estado", 2, 1, "Cancelado"); d.nodo("f", "final", 4, 0); d.nodo("f2", "final", 3, 1)
d.flecha("i","c"); d.flecha("c","p","pagar [monto correcto] / emitir recibo"); d.flecha("p","e","enviar"); d.flecha("e","f","entregar"); d.flecha("c","x","cancelar"); d.flecha("p","x","cancelar / reembolsar"); d.flecha("x","f2")
d.guardar("estados.svg")
```

### Despliegue

```python
from diagramas import *
d=Diagrama("Despliegue","UML",norma=None,celda=(260,170)); d.nodo("n1","nodo",0,0,"Servidor web",est="device"); d.nodo("n2","nodo",1,0,"PostgreSQL 16",est="executionEnvironment",w=210); d.nodo("ar","artefacto",0,1,"portal.war",est="artifact"); d.nodo("no","nota",1,1,"Respaldo diario"); d.flecha("n1","n2","TCP 5432","asociacion"); d.flecha("ar","n1","«deploy»","dependencia"); d.flecha("no","n2","","punteada"); d.guardar("desp.svg")
```
