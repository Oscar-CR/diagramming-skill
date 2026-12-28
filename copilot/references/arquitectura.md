# Arquitectura e infraestructura

Contenido: reglas de C4 · reglas de ArchiMate · reglas de Redes e infraestructura · ejemplos.

## C4

- Niveles: 1 contexto (personas y sistemas), 2 contenedores (lo que se ejecuta o almacena por separado), 3 componentes (dentro de un contenedor), 4 código (rara vez vale la pena). Complementarios: panorama, dinámico y despliegue.
- No mezcles niveles. «Contenedor» no significa Docker: es una aplicación, una base de datos, una cola.
- Cada elemento lleva nombre, tipo, tecnología (en contenedores y componentes) y una descripción breve: `tec="Contenedor: Node.js"`, `desc="..."`.
- Cada línea va en un solo sentido, con un rótulo específico («Consulta saldos en», no «Usa») y con protocolo entre contenedores. El texto debe leerse bien en el sentido de la flecha.
- El título indica tipo y alcance. Siempre lleva leyenda. El límite del sistema se dibuja con `grupo`.
- El color es libre, pero coherente. Aquí: azul para lo propio, gris para lo externo.

## ArchiMate

- Capas: negocio (`ambar`), aplicación (`cian`), tecnología (`verde`) y motivación (`morado`). El color es costumbre, no parte formal del lenguaje: explícalo en la leyenda.
- Esquinas rectas: estructura. Redondeadas: comportamiento. Cortadas: motivación.
- `asignacion`: quien ejecuta hacia lo que hace. `realizacion`: de lo concreto a lo abstracto. `servicio`: del que sirve al servido. `acceso`: del comportamiento (proceso, función, servicio) al objeto, nunca desde un componente. Disparo: `flujo`. Transferencia: `flujo_info`. Influencia: `dependencia` con `+` o `-`.
- Las capas se conectan por servicios. Haz una vista por interesado, no toda la empresa en una lámina.
- Las reglas de este archivo siguen la versión 3.2. Confirma cuál usa la organización.

## Redes e infraestructura

- Separa la vista física (equipos, puertos, cables) de la lógica (VLAN, subredes, rutas).
- Cada equipo lleva nombre y función, y dirección IP si se conoce. Cada zona, su nombre y subred, con `grupo`.
- De fuera hacia dentro: internet, perímetro, zona expuesta, red interna, datos. Coloca el cortafuegos sobre el camino, no a un lado.
- Rotula puerto y protocolo en los enlaces relevantes. Dibuja por separado los equipos redundantes.
- Las direcciones y los nombres reales son delicados: si el diagrama saldrá de la organización, propón ocultarlos.

## Ejemplos

Se ejecutan junto a `diagramas.py`.

### C4 con leyenda

```python
from diagramas import *
d = Diagrama("Diagrama de contenedores: Portal de citas", "C4 nivel 2", norma="c4", celda=(370, 220))
d.nodo("pac", "c4_persona", 1, 0, "Paciente", "azul", tec="Persona", desc="Agenda y consulta sus citas")
d.nodo("web", "c4_web", 0, 1, "Portal web", "azul", tec="Contenedor: React", desc="Agenda desde el navegador")
d.nodo("app", "c4_movil", 1, 1, "App móvil", "azul", tec="Contenedor: Flutter", desc="Agenda y avisos")
d.nodo("api", "c4_contenedor", 0, 2, "API de citas", "azul", tec="Contenedor: Node.js", desc="Reglas de agenda y permisos")
d.nodo("bd", "c4_bd", 1, 2, "Base de datos", "azul", tec="Contenedor: PostgreSQL", desc="Citas, pacientes y horarios")
d.nodo("cor", "c4_sistema", 0, 3, "Servicio de correo", "gris", tec="Sistema externo", desc="Entrega recordatorios")
d.grupo("sis", "Portal de citas [Sistema]", ["web","app","api","bd"], "limite", margen=30)
d.flecha("pac", "web", "Agenda citas con"); d.flecha("pac", "app", "Consulta citas en")
d.flecha("web", "api", "Solicita horarios [JSON/HTTPS]"); d.flecha("app", "api", "Solicita horarios [JSON/HTTPS]")
d.flecha("api", "bd", "Lee y guarda citas [SQL/TCP]"); d.flecha("api", "cor", "Envía recordatorios [SMTP]")
d.leyenda(("c4_persona","Persona",{"color":"azul"}), ("c4_contenedor","Contenedor propio",{"color":"azul"}), ("c4_bd","Almacén de datos",{"color":"azul"}), ("c4_sistema","Sistema externo",{"color":"gris"}), ("linea:flujo","Interacción"))
d.guardar("c4.svg")
```

### ArchiMate

```python
from diagramas import *
d=Diagrama("ArchiMate: atención a clientes","ArchiMate 3.2",celda=(250,130)); d.nodo("ac","archimate",0,0,"Cliente","ambar",tipo="actor"); d.nodo("pr","archimate",1,0,"Atender solicitud","ambar",aspecto="comportamiento",tipo="proceso"); d.nodo("sv","archimate",1,1,"Consulta de expediente","cian",aspecto="comportamiento",tipo="servicio",w=190); d.nodo("ap","archimate",1,2,"CRM","cian",tipo="componente"); d.nodo("ob","archimate",2,0,"Reducir espera","morado",aspecto="motivacion",tipo="objetivo"); d.nodo("nd","archimate",0,2,"Servidor de aplicaciones","verde",tipo="nodo",w=190)
d.flecha("ac","pr","","asignacion"); d.flecha("sv","pr","","servicio"); d.flecha("ap","sv","","realizacion"); d.flecha("pr","ob","+","dependencia"); d.flecha("nd","ap","","servicio")
d.leyenda(("color:ambar","Negocio"),("color:cian","Aplicación"),("color:verde","Tecnología"),("color:morado","Motivación"),("linea:asignacion","Asignación"),("linea:servicio","Sirve a"),("linea:realizacion","Realización")); d.guardar("archi.svg")
```

### Red

```python
from diagramas import *
d = Diagrama("Red de la oficina", "Topología lógica", celda=(190, 140))
d.nodo("net","internet",0,0,"Internet"); d.nodo("fw","cortafuegos",1,0,"FW-01\n10.0.0.1","rojo"); d.nodo("sw","conmutador",2,0,"SW-CORE","azul"); d.nodo("lb","balanceador",3,0,"LB-01","azul")
d.nodo("s1","servidor",4,-.5,"WEB-01\n10.0.20.11","verde"); d.nodo("s2","servidor",4,.5,"WEB-02\n10.0.20.12","verde"); d.nodo("pc","portatil",2,1,"Usuarios\nVLAN 10")
d.grupo("dmz","VLAN 20 · Servidores",["s1","s2"],color="verde")
for a,b in [("net","fw"),("fw","sw"),("sw","lb"),("lb","s1"),("lb","s2"),("sw","pc")]: d.flecha(a,b,tipo="linea")
d.guardar("red.svg")
```
