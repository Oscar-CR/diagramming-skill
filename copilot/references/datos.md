# Datos

Contenido: reglas de Entidad-relación · reglas de DFD · ejemplos.

## Entidad-relación

**Pata de gallo (modelo lógico o físico)**
- El símbolo junto a una entidad dice cuántas de **esa** entidad corresponden a una de la otra. Se lee en los dos sentidos: «un cliente realiza cero o más pedidos; un pedido es de un cliente».
- Mínimo y máximo siempre: `1`, `0..1`, `1..*`, `0..*`. Si no conoces el mínimo, pregúntalo o márcalo por confirmar.
- Línea continua si la relación es identificante (la FK forma parte de la PK del hijo); con guiones si no.
- Muchos a muchos se resuelve con una tabla intermedia en el modelo físico.
- Cada tabla tiene PK. Marca `FK` y `UK`. Nombres en singular y con un solo estilo.
- Revisa que no haya grupos repetidos ni datos que dependan de otra cosa que la llave (tercera forma normal), salvo decisión explícita.

**Chen (modelo conceptual)**
- Entidad en rectángulo, relación en rombo con verbo, atributo en elipse. Clave subrayada, multivaluado con doble elipse, derivado con guiones. Entidad débil y su relación, con doble borde.
- La participación total se dibuja con línea `doble`. Las cardinalidades `1`, `N`, `M` van en `m1` o `m2`, junto a la entidad.
- Sin llaves foráneas ni tipos de datos. No mezcles Chen con pata de gallo.

## DFD

- Elige una notación: Gane-Sarson (`dfd_proceso`) o Yourdon-DeMarco (`dfd_burbuja`). No las mezcles.
- Todo flujo empieza o termina en un proceso. Quedan prohibidos los flujos entre entidades, entre almacenes, y entre entidad y almacén.
- Cada flujo lleva el nombre del **dato** («factura aprobada»), no de una acción. Los procesos llevan número y verbo.
- Ningún proceso solo recibe (agujero negro) ni solo produce (milagro). Las entradas deben bastar para producir las salidas (agujero gris).
- Niveles: contexto (un único proceso 0, sin almacenes), nivel 1 (1, 2, 3), nivel 2 (1.1, 1.2). **Balanceo:** los flujos que entran y salen de un proceso son los mismos en su detalle.
- Sin decisiones, ciclos ni orden temporal. De 3 a 9 procesos por nivel.
- Para análisis de seguridad, encierra las zonas de confianza en `grupo(estilo="limite")` y rotula los flujos que las cruzan.

## Ejemplos

Se ejecutan junto a `diagramas.py`.

### Entidad-relación

```python
from diagramas import *
d = Diagrama("Modelo de datos: ventas", "Entidad-relación, notación pata de gallo", norma="er", celda=(330, 200))
d.nodo("cli", "tabla", 0, 0, "cliente", "azul", columnas=[("PK","id_cliente","uuid"),("","nombre","varchar(120)"),("UK","correo","varchar(160)")])
d.nodo("ped", "tabla", 1, 0, "pedido", "azul", columnas=[("PK","id_pedido","uuid"),("FK","id_cliente","uuid"),("","fecha","timestamp")])
d.nodo("det", "tabla", 1, 1, "pedido_detalle", "gris", columnas=[("PK,FK","id_pedido","uuid"),("PK,FK","id_producto","uuid"),("","cantidad","int")])
d.nodo("pro", "tabla", 0, 1, "producto", "azul", columnas=[("PK","id_producto","uuid"),("","nombre","varchar(120)"),("","precio","numeric(12,2)")])
d.flecha("cli", "ped", "realiza", "er_no_identificante", c1="1", c2="0..*")
d.flecha("ped", "det", "contiene", "er", c1="1", c2="1..*")
d.flecha("pro", "det", "aparece en", "er", c1="1", c2="0..*")
d.guardar("er.svg")
```

### Chen

```python
from diagramas import *
d=Diagrama("Chen: matrícula","Entidad-relación conceptual",norma="er",celda=(200,120))
for n,o in [(("a","er_entidad",0,1,"ALUMNO"),{}),(("r","er_relacion",1.1,1,"Cursa"),{}),(("m","er_entidad",2.2,1,"MATERIA"),{}),(("id","er_atributo",-.4,0,"matrícula"),dict(clave=True)),(("t","er_atributo",.45,0,"teléfono"),dict(multivaluado=True)),(("e","er_atributo",0,2,"edad"),dict(derivado=True)),(("c","er_atributo",2.2,0,"clave"),dict(clave=True))]: d.nodo(*n,**o)
d.flecha("a","r","","linea",recta=True,m1="N"); d.flecha("m","r","","linea",recta=True,m1="M")
for x,y in [("id","a"),("t","a"),("e","a"),("c","m")]: d.flecha(x,y,"","linea",recta=True)
d.guardar("chen.svg")
```

### DFD

```python
from diagramas import *
d = Diagrama("DFD nivel 1: inscripciones", "Notación Gane-Sarson", norma="dfd", celda=(310, 170))
d.nodo("alu", "dfd_entidad", 0, 0, "Alumno", "gris"); d.nodo("ban", "dfd_entidad", 2, 1, "Banco", "gris")
d.nodo("p1", "dfd_proceso", 1, 0, "Validar solicitud", num="1"); d.nodo("p2", "dfd_proceso", 1, 1, "Registrar pago", num="2")
d.nodo("d1", "dfd_almacen", 2, 0, "Inscripciones", num="D1")
d.flecha("alu", "p1", "solicitud", lados="der-izq"); d.flecha("p1", "d1", "inscripción válida"); d.flecha("d1", "p2", "adeudo"); d.flecha("ban", "p2", "confirmación de pago"); d.flecha("p2", "alu", "recibo")
d.guardar("dfd.svg")
```
