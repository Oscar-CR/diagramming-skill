# Skill para generar diagramas

Skill de Claude que dibuja diagramas en SVG, PNG y draw.io editable con las figuras y reglas de su norma. Cubre 43 tipos: procesos, los 14 de UML, datos, arquitectura, redes, gestión y los de Mermaid.

Pides el diagrama con tus palabras. Claude elige el tipo, lo dibuja, comprueba las reglas y revisa la imagen antes de entregarla.

![Diagrama de secuencia de un login](ejemplos/09-secuencia.svg)

## Contenido

- [Instalación](#instalación)
- [Uso](#uso)
- [Editar en draw.io](#editar-en-drawio)
- [Ejemplos de cada diagrama](#ejemplos-de-cada-diagrama)
- [Documentación del motor](#documentación-del-motor)
- [Limitaciones](#limitaciones)
- [Estructura del repositorio](#estructura-del-repositorio)

## Instalación

### Requisitos

| Para | Necesitas |
|---|---|
| Dibujar en SVG | Python 3.9 o posterior. No hay que instalar paquetes |
| Obtener también PNG | Uno de estos: Chrome, Chromium, Edge, `rsvg-convert` o `cairosvg` |
| Exportar los tipos de Mermaid a imagen | Node.js y `@mermaid-js/mermaid-cli` |

### Claude Code, para ti

La skill queda disponible en todos tus proyectos.

Windows (PowerShell):

```powershell
git clone https://github.com/Oscar-CR/diagramming-skill.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force diagramming-skill\generar-diagramas "$HOME\.claude\skills\"
```

macOS o Linux:

```bash
git clone https://github.com/Oscar-CR/diagramming-skill.git
mkdir -p ~/.claude/skills
cp -r diagramming-skill/generar-diagramas ~/.claude/skills/
```

### Claude Code, para un equipo

Copia la carpeta `generar-diagramas` a `.claude/skills/` dentro del repositorio del proyecto y súbela con un commit. La tendrá todo el que trabaje en ese repositorio.

### claude.ai, para ti

1. Descarga [generar-diagramas.zip](https://github.com/Oscar-CR/diagramming-skill/raw/main/generar-diagramas.zip).
2. En **Settings > Capabilities**, activa la ejecución de código y creación de archivos.
3. Abre **Plugins**, pulsa **Add** y luego **Upload plugin**, y elige el `.zip`. Si tu menú aún muestra **Customize**, la ruta es **Customize > Skills > + > Create skill > Upload a skill**.

### claude.ai, para toda la organización

Requiere un plan Team o Enterprise y ser propietario (*owner*).

1. En **Organization settings > Plugins & skills**, pestaña **Policy**, activa la ejecución de código y las skills.
2. Pulsa **Add > Upload a skill** y elige `generar-diagramas.zip`.

Todos los miembros la reciben activada y cada uno puede desactivarla. Los menús pueden cambiar; la referencia es la ayuda oficial para [usar skills](https://support.claude.com/en/articles/12512180-using-skills-in-claude) y para [administrarlas en una organización](https://support.claude.com/en/articles/13119606-provisioning-and-managing-skills-for-your-organization).

### Comprobar que funciona

Escribe en Claude Code:

```text
/generar-diagramas Haz un diagrama de flujo de cómo pedir vacaciones
```

Si el comando no aparece, ejecuta `/reload-skills`.

### Actualizar

Ejecuta `git pull` en la carpeta clonada y repite la copia. En claude.ai, sube el `.zip` nuevo.

## Uso

No hace falta nombrar la skill: basta con pedir un diagrama. Tampoco hace falta saber qué tipo conviene.

| Quieres | Ejemplo |
|---|---|
| Un diagrama a partir de una descripción | «Dibuja cómo se aprueba una factura: la captura Compras y la autoriza Finanzas» |
| Un diagrama a partir de tu código | «Haz el diagrama de secuencia de lo que pasa al llamar a este endpoint» |
| Que elija el tipo por ti | «Necesito explicar a dirección cómo se conectan nuestros sistemas» |
| Corregir uno existente | «Revisa este BPMN y corrige lo que no cumpla la norma» |
| Editarlo tú en draw.io | «Dámelo también en draw.io para moverle cosas» |
| Texto editable | «Hazlo en Mermaid para pegarlo en la wiki» |

Para un mejor resultado, di quién participa, qué pasa cuando algo falla y quién leerá el diagrama. Lo que falte se marca como «por confirmar» en vez de inventarse.

## Editar en draw.io

Pide el diagrama «en draw.io» y recibirás un archivo `.drawio`. Ábrelo en [app.diagrams.net](https://app.diagrams.net) con **File > Open from > Device**, o en la aplicación de escritorio.

| Diagrama | Qué puedes editar |
|---|---|
| La mayoría | Mover, recolorear y renombrar figuras; las flechas siguen conectadas. Los carriles, grupos y paquetes arrastran su contenido, y las clases y tablas tienen filas editables |
| Secuencia | Los mensajes van unidos a las líneas de vida. Los marcos (`alt`, `loop`) y las notas se mueven aparte |
| Ishikawa y Tiempos | Cada línea, caja y texto por separado, sin conexiones entre ellos |
| Los ocho de Mermaid | No se exportan a draw.io: se editan en su texto |

Lo que cambies en draw.io no vuelve a la skill ni pasa por su revisión de reglas.

## Ejemplos de cada diagrama

Todos muestran el mismo caso: iniciar sesión con correo y contraseña en un BPMS con base de datos Oracle. Los datos, cifras y tiempos son ficticios. Los de Mermaid muestran aquí el código sin la cabecera de colores, que sí está en su archivo `.mmd`.

| Familia | Diagramas |
|---|---|
| Procesos | [Flujo (ISO 5807)](#1-flujo-iso-5807), [Flujo con carriles](#2-flujo-con-carriles), [BPMN 2.0](#3-bpmn-20), [Cursograma ASME](#4-cursograma-asme), [VSM](#5-vsm), [SIPOC](#6-sipoc), [Ishikawa](#7-ishikawa) |
| UML | [Casos de uso](#8-casos-de-uso), [Secuencia](#9-secuencia), [Comunicación](#10-comunicación), [Actividad](#11-actividad), [Estados](#12-estados), [Clases](#13-clases), [Objetos](#14-objetos), [Paquetes](#15-paquetes), [Componentes](#16-componentes), [Estructura compuesta](#17-estructura-compuesta), [Despliegue](#18-despliegue), [Tiempos](#19-tiempos), [Vista global de interacción](#20-vista-global-de-interacción), [Perfil](#21-perfil) |
| Datos | [Entidad-relación (pata de gallo)](#22-entidad-relación-pata-de-gallo), [Entidad-relación (Chen)](#23-entidad-relación-chen), [DFD de contexto](#24-dfd-de-contexto), [DFD nivel 1](#25-dfd-nivel-1) |
| Arquitectura y redes | [C4: contexto](#26-c4-contexto), [C4: contenedores](#27-c4-contenedores), [C4: componentes](#28-c4-componentes), [ArchiMate](#29-archimate), [Red e infraestructura](#30-red-e-infraestructura) |
| Gestión y decisión | [Organigrama](#31-organigrama), [EDT / WBS](#32-edt--wbs), [Árbol de decisión](#33-árbol-de-decisión), [PERT / CPM](#34-pert--cpm), [Mapa conceptual](#35-mapa-conceptual) |
| Mermaid | [Gantt](#36-gantt), [Mapa mental](#37-mapa-mental), [Línea de tiempo](#38-línea-de-tiempo), [Mapa de experiencia](#39-mapa-de-experiencia), [Git](#40-git), [Sankey](#41-sankey), [Matriz 2×2](#42-matriz-22), [Requisitos (SysML)](#43-requisitos-sysml) |

### Procesos

Reglas de esta familia: [procesos.md](generar-diagramas/references/procesos.md)

#### 1. Flujo (ISO 5807)

**Cuándo usarlo:** Pasos y decisiones de un procedimiento.

**Pídelo así:** «Haz el diagrama de flujo del login: captura, búsqueda del usuario, validación y bloqueo al quinto intento.»

![Flujo (ISO 5807)](ejemplos/01-flujo.svg)

[Abrir en draw.io: 01-flujo.drawio](ejemplos/01-flujo.drawio)

<details>
<summary>Código: 01-flujo.py</summary>

```python
from diagramas import *

d = Diagrama("Flujo: Login por correo y contraseña", "ISO 5807", norma="flujo", celda=(230, 125))

d.nodo("i", "terminador", 0, 0, "Inicio", "verde")
d.nodo("c", "entrada_manual", 0, 1, "Capturar correo y contraseña")
d.nodo("b", "proceso", 0, 2, "Buscar usuario por correo")
d.nodo("o", "decision", 0, 3, "¿Credenciales correctas y cuenta activa?", "ambar")
d.nodo("s", "proceso", 0, 4.2, "Crear sesión")
d.nodo("p", "pantalla", 0, 5.1, "Mostrar bandeja de tareas")
d.nodo("f", "terminador", 0, 6, "Fin: acceso", "verde")
d.nodo("r", "proceso", 1.1, 3, "Registrar intento fallido")
d.nodo("q", "decision", 2.2, 3, "¿Llegó a 5 intentos?", "ambar")
d.nodo("m", "pantalla", 2.2, 1, "Mostrar error genérico")
d.nodo("k", "proceso", 2.2, 4.2, "Bloquear cuenta")
d.nodo("a", "pantalla", 2.2, 5.1, "Mostrar aviso de bloqueo")
d.nodo("g", "terminador", 2.2, 6, "Fin: bloqueo", "rojo")

d.flecha("i", "c")
d.flecha("c", "b")
d.flecha("b", "o")
d.flecha("o", "s", "Sí")
d.flecha("s", "p")
d.flecha("p", "f")
d.flecha("o", "r", "No")
d.flecha("r", "q")
d.flecha("q", "m", "No")
d.flecha("m", "c")
d.flecha("q", "k", "Sí")
d.flecha("k", "a")
d.flecha("a", "g")

d.guardar("01-flujo.svg", drawio=True)
```

</details>

#### 2. Flujo con carriles

**Cuándo usarlo:** Pasos y quién hace cada uno.

**Pídelo así:** «Haz el flujo del login con carriles para usuario, BPMS y Oracle.»

![Flujo con carriles](ejemplos/02-flujo-carriles.svg)

[Abrir en draw.io: 02-flujo-carriles.drawio](ejemplos/02-flujo-carriles.drawio)

<details>
<summary>Código: 02-flujo-carriles.py</summary>

```python
from diagramas import *

d = Diagrama("Flujo con carriles: Login por correo y contraseña", "Quién hace cada paso", norma="flujo", celda=(195, 125))
d.pool("p", "Login", 0, 5, 0, [("Usuario", 1), ("BPMS", 1), ("Oracle", 1)])

d.nodo("i", "terminador", 0, 0, "Inicio", "verde", w=120)
d.nodo("c", "entrada_manual", 1, 0, "Capturar credenciales")
d.nodo("v", "proceso", 1, 1, "Solicitar usuario")
d.nodo("b", "proceso", 1, 2, "Consultar usuario")
d.nodo("o", "decision", 2.1, 1, "¿Acceso válido?", "ambar")
d.nodo("s", "proceso", 3.3, 1, "Crear sesión")
d.nodo("g", "proceso", 3.3, 2, "Guardar sesión")
d.nodo("w", "pantalla", 4.2, 0, "Ver bandeja de tareas")
d.nodo("f", "terminador", 5, 0, "Fin", "verde", w=120)
d.nodo("e", "pantalla", 2.1, 0, "Ver mensaje de error")

d.flecha("i", "c")
d.flecha("c", "v")
d.flecha("v", "b")
d.flecha("b", "o")
d.flecha("o", "s", "Sí")
d.flecha("s", "g")
d.flecha("g", "w")
d.flecha("w", "f")
d.flecha("o", "e", "No")
d.flecha("e", "c")

d.guardar("02-flujo-carriles.svg", drawio=True)
```

</details>

#### 3. BPMN 2.0

**Cuándo usarlo:** Procesos con varios participantes, mensajes, eventos o excepciones.

**Pídelo así:** «Modela en BPMN el login entre el usuario y la organización, con el camino de error y el de bloqueo.»

![BPMN 2.0](ejemplos/03-bpmn.svg)

[Abrir en draw.io: 03-bpmn.drawio](ejemplos/03-bpmn.drawio)

<details>
<summary>Código: 03-bpmn.py</summary>

```python
from diagramas import *

d = Diagrama("BPMN: Login por correo y contraseña", "BPMN 2.0", norma="bpmn", celda=(170, 130))
d.pool("u", "Usuario", 0, 10, 0)
d.pool("o", "Organización (BPMS)", 0, 10, 1.4, [("Acceso", 2), ("Seguridad", 2)])

d.nodo("i", "evento", 0, 1.4, "Credenciales recibidas", clase="inicio", tipo="mensaje")
d.nodo("b", "tarea", 1, 1.4, "Buscar usuario por correo", tipo="servicio")
d.nodo("v", "tarea", 2, 1.4, "Verificar contraseña", tipo="servicio")
d.nodo("g", "compuerta", 3, 1.4, "¿Acceso válido?")
d.nodo("s", "tarea", 4, 1.4, "Crear sesión", tipo="servicio")
d.nodo("e", "tarea", 5, 1.4, "Entregar acceso", tipo="enviar")
d.nodo("f", "evento", 6, 1.4, "Acceso concedido", clase="fin")
d.nodo("db", "almacen_datos", 1, 2.4, "Oracle: USUARIO")
d.nodo("ds", "almacen_datos", 4, 2.4, "Oracle: SESION")
d.nodo("r", "tarea", 3, 3.4, "Registrar intento fallido", tipo="servicio")
d.nodo("q", "compuerta", 4, 3.4, "¿5 intentos?")
d.nodo("n", "tarea", 7, 3.4, "Avisar error genérico", tipo="enviar")
d.nodo("f2", "evento", 8, 3.4, "Acceso rechazado", clase="fin")
d.nodo("k", "tarea", 4, 4.4, "Bloquear cuenta", tipo="servicio")
d.nodo("a", "tarea", 9, 4.4, "Avisar bloqueo", tipo="enviar")
d.nodo("f3", "evento", 10, 4.4, "Cuenta bloqueada", clase="fin")

d.flecha("i", "b")
d.flecha("b", "v")
d.flecha("v", "g")
d.flecha("g", "s", "Sí")
d.flecha("s", "e")
d.flecha("e", "f")
d.flecha("g", "r", "No", "predeterminado")
d.flecha("r", "q")
d.flecha("q", "n", "No", "predeterminado")
d.flecha("n", "f2")
d.flecha("q", "k", "Sí")
d.flecha("k", "a")
d.flecha("a", "f3")
d.flecha("db", "b", tipo="asociacion_datos")
d.flecha("s", "ds", tipo="asociacion_datos")
d.flecha("u", "i", "Credenciales", "mensaje")
d.flecha("e", "u", "Acceso", "mensaje")
d.flecha("n", "u", "Error", "mensaje")
d.flecha("a", "u", "Bloqueo", "mensaje")

d.guardar("03-bpmn.svg", drawio=True)
```

</details>

#### 4. Cursograma ASME

**Cuándo usarlo:** Operaciones, traslados, demoras e inspecciones, una por una.

**Pídelo así:** «Haz el cursograma ASME de una solicitud de acceso, con tiempos y resumen.»

![Cursograma ASME](ejemplos/04-asme.svg)

[Abrir en draw.io: 04-asme.drawio](ejemplos/04-asme.drawio)

<details>
<summary>Código: 04-asme.py</summary>

```python
from diagramas import *

d = Diagrama("Cursograma: solicitud de acceso", "ASME · sujeto: la solicitud · tiempos ilustrativos", celda=(250, 90))

d.nodo("s0", "asme_operacion", 0, 0)
d.nodo("t0", "anotacion", 1, 0, "1 · Capturar credenciales (12 s)", w=280)
d.nodo("s1", "asme_transporte", 0, 1)
d.nodo("t1", "anotacion", 1, 1, "1 · Enviar al BPMS (0.1 s)", w=280)

d.flecha("s0", "s1", tipo="linea")

d.nodo("s2", "asme_demora", 0, 2)
d.nodo("t2", "anotacion", 1, 2, "1 · Esperar en la cola (0.2 s)", w=280)

d.flecha("s1", "s2", tipo="linea")

d.nodo("s3", "asme_inspeccion", 0, 3)
d.nodo("t3", "anotacion", 1, 3, "1 · Verificar usuario y contraseña (0.4 s)", w=280)

d.flecha("s2", "s3", tipo="linea")

d.nodo("s4", "asme_operacion", 0, 4)
d.nodo("t4", "anotacion", 1, 4, "2 · Crear sesión (0.1 s)", w=280)

d.flecha("s3", "s4", tipo="linea")

d.nodo("s5", "asme_transporte", 0, 5)
d.nodo("t5", "anotacion", 1, 5, "2 · Devolver acceso (0.1 s)", w=280)

d.flecha("s4", "s5", tipo="linea")

d.nodo("s6", "asme_almacen", 0, 6)
d.nodo("t6", "anotacion", 1, 6, "1 · Archivar en bitácora", w=280)

d.flecha("s5", "s6", tipo="linea")

d.nodo("res", "tabla", 2.5, 3, "Resumen", columnas=[
    ("2", "Operación", "12.1 s"),
    ("1", "Inspección", "0.4 s"),
    ("2", "Transporte", "0.2 s"),
    ("1", "Demora", "0.2 s"),
    ("1", "Almacén", "—"),
    ("7", "Total", "12.9 s"),
])

d.guardar("04-asme.svg", drawio=True)
```

</details>

#### 5. VSM

**Cuándo usarlo:** Tiempos, esperas y desperdicio de punta a punta.

**Pídelo así:** «Dibuja el VSM actual del login con tiempos de ciclo y la línea de tiempo.»

![VSM](ejemplos/05-vsm.svg)

[Abrir en draw.io: 05-vsm.drawio](ejemplos/05-vsm.drawio)

<details>
<summary>Código: 05-vsm.py</summary>

```python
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
```

</details>

#### 6. SIPOC

**Cuándo usarlo:** Alcance de un proceso: proveedores, entradas, proceso, salidas y clientes.

**Pídelo así:** «Haz el SIPOC del login.»

![SIPOC](ejemplos/06-sipoc.svg)

[Abrir en draw.io: 06-sipoc.drawio](ejemplos/06-sipoc.drawio)

<details>
<summary>Código: 06-sipoc.py</summary>

```python
from diagramas import *

d = Diagrama("SIPOC: Login por correo y contraseña", "Alcance: de la captura al acceso", celda=(215, 110))

d.nodo("h0", "proceso", 0, 0, "Proveedores", "gris", h=40, w=190)
d.nodo("n00", "proceso", 0, 0.65, "Usuario", w=190, h=48)
d.nodo("n01", "proceso", 0, 1.25, "Área de seguridad", w=190, h=48)
d.nodo("n02", "proceso", 0, 1.85, "Oracle", w=190, h=48)
d.nodo("h1", "proceso", 1, 0, "Entradas", "azul", h=40, w=190)
d.nodo("n10", "proceso", 1, 0.65, "Correo y contraseña", w=190, h=48)
d.nodo("n11", "proceso", 1, 1.25, "Política de bloqueo", w=190, h=48)
d.nodo("n12", "proceso", 1, 1.85, "Registro del usuario", w=190, h=48)

d.flecha("h0", "h1")

d.nodo("h2", "proceso", 2, 0, "Proceso", "ambar", h=40, w=190)
d.nodo("n20", "proceso", 2, 0.65, "1. Capturar credenciales", w=190, h=48)
d.nodo("n21", "proceso", 2, 1.25, "2. Buscar usuario", w=190, h=48)
d.nodo("n22", "proceso", 2, 1.85, "3. Verificar contraseña", w=190, h=48)
d.nodo("n23", "proceso", 2, 2.4499999999999997, "4. Crear sesión", w=190, h=48)
d.nodo("n24", "proceso", 2, 3.05, "5. Entregar acceso", w=190, h=48)

d.flecha("h1", "h2")

d.nodo("h3", "proceso", 3, 0, "Salidas", "azul", h=40, w=190)
d.nodo("n30", "proceso", 3, 0.65, "Sesión activa", w=190, h=48)
d.nodo("n31", "proceso", 3, 1.25, "Registro del intento", w=190, h=48)

d.flecha("h2", "h3")

d.nodo("h4", "proceso", 4, 0, "Clientes", "gris", h=40, w=190)
d.nodo("n40", "proceso", 4, 0.65, "Usuario", w=190, h=48)
d.nodo("n41", "proceso", 4, 1.25, "Auditoría", w=190, h=48)

d.flecha("h3", "h4")

d.guardar("06-sipoc.svg", drawio=True)
```

</details>

#### 7. Ishikawa

**Cuándo usarlo:** Causas posibles de un problema.

**Pídelo así:** «Haz un Ishikawa de por qué fallan los accesos.»

![Ishikawa](ejemplos/07-ishikawa.svg)

[Abrir en draw.io: 07-ishikawa.drawio](ejemplos/07-ishikawa.drawio)

<details>
<summary>Código: 07-ishikawa.py</summary>

```python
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
```

</details>

### UML

Reglas de esta familia: [uml.md](generar-diagramas/references/uml.md)

#### 8. Casos de uso

**Cuándo usarlo:** Qué puede hacer cada usuario con el sistema.

**Pídelo así:** «Haz los casos de uso del acceso: usuario y administrador.»

![Casos de uso](ejemplos/08-casos-de-uso.svg)

[Abrir en draw.io: 08-casos-de-uso.drawio](ejemplos/08-casos-de-uso.drawio)

<details>
<summary>Código: 08-casos-de-uso.py</summary>

```python
from diagramas import *

d = Diagrama("Casos de uso: acceso al BPMS", "UML 2.5.1", norma="casos_uso", celda=(250, 115))

d.nodo("u", "actor", 0, 1, "Usuario")
d.nodo("a", "actor", 3.4, 1, "Administrador")
d.nodo("l", "caso_uso", 1, 0.5, "Iniciar sesión")
d.nodo("r", "caso_uso", 1, 2, "Restablecer contraseña")
d.nodo("v", "caso_uso", 2.3, 0, "Validar credenciales")
d.nodo("k", "caso_uso", 2.3, 1, "Bloquear cuenta")
d.nodo("d", "caso_uso", 2.3, 2, "Desbloquear cuenta")
d.grupo("s", "BPMS", ["l", "r", "v", "k", "d"], "sistema")

d.flecha("u", "l", tipo="asociacion", recta=True)
d.flecha("u", "r", tipo="asociacion", recta=True)
d.flecha("a", "d", tipo="asociacion", recta=True)
d.flecha("l", "v", "«include»", "dependencia", recta=True)
d.flecha("k", "l", "«extend»", "dependencia", recta=True)

d.guardar("08-casos-de-uso.svg", drawio=True)
```

</details>

#### 9. Secuencia

**Cuándo usarlo:** Mensajes entre partes, en orden de tiempo.

**Pídelo así:** «Haz el diagrama de secuencia del login, con el caso válido y el inválido.»

![Secuencia](ejemplos/09-secuencia.svg)

[Abrir en draw.io: 09-secuencia.drawio](ejemplos/09-secuencia.drawio)

<details>
<summary>Código: 09-secuencia.py</summary>

```python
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
```

</details>

#### 10. Comunicación

**Cuándo usarlo:** Los mismos mensajes, vistos por conexiones.

**Pídelo así:** «Haz el diagrama de comunicación del login correcto.»

![Comunicación](ejemplos/10-comunicacion.svg)

[Abrir en draw.io: 10-comunicacion.drawio](ejemplos/10-comunicacion.drawio)

<details>
<summary>Código: 10-comunicacion.py</summary>

```python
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
```

</details>

#### 11. Actividad

**Cuándo usarlo:** Lógica con decisiones y acciones en paralelo.

**Pídelo así:** «Haz el diagrama de actividad del login; crear sesión y registrar acceso van en paralelo.»

![Actividad](ejemplos/11-actividad.svg)

[Abrir en draw.io: 11-actividad.drawio](ejemplos/11-actividad.drawio)

<details>
<summary>Código: 11-actividad.py</summary>

```python
from diagramas import *

d = Diagrama("Actividad: Login por correo y contraseña", "UML 2.5.1", norma="actividad", celda=(230, 98))

d.nodo("i", "inicial", 0, 0)
d.nodo("c", "actividad", 0, 1, "Capturar credenciales")
d.nodo("b", "actividad", 0, 2, "Buscar usuario")
d.nodo("v", "actividad", 0, 3, "Verificar contraseña")
d.nodo("q", "fusion", 0, 4)
d.nodo("h1", "barra", 0, 5, w=260)
d.nodo("s", "actividad", -0.45, 6, "Crear sesión")
d.nodo("g", "actividad", 0.45, 6, "Registrar acceso")
d.nodo("h2", "barra", 0, 7, w=260)
d.nodo("m", "actividad", 0, 8, "Mostrar bandeja")
d.nodo("f", "final", 0, 9)
d.nodo("r", "actividad", 1.2, 4, "Registrar intento")
d.nodo("e", "actividad", 1.2, 3, "Mostrar error")
d.nodo("f2", "final", 1.2, 2)

d.flecha("i", "c")
d.flecha("c", "b")
d.flecha("b", "v")
d.flecha("v", "q")
d.flecha("q", "h1", "[válidas]")
d.flecha("h1", "s")
d.flecha("h1", "g")
d.flecha("s", "h2")
d.flecha("g", "h2")
d.flecha("h2", "m")
d.flecha("m", "f")
d.flecha("q", "r", "[no válidas]")
d.flecha("r", "e")
d.flecha("e", "f2")

d.guardar("11-actividad.svg", drawio=True)
```

</details>

#### 12. Estados

**Cuándo usarlo:** Ciclo de vida de un objeto.

**Pídelo así:** «Haz el diagrama de estados de una cuenta de usuario.»

![Estados](ejemplos/12-estados.svg)

[Abrir en draw.io: 12-estados.drawio](ejemplos/12-estados.drawio)

<details>
<summary>Código: 12-estados.py</summary>

```python
from diagramas import *

d = Diagrama("Estados: cuenta de usuario", "UML 2.5.1", norma="estados", celda=(300, 150))

d.nodo("i", "inicial", 0, 0)
d.nodo("a", "estado", 1, 0, "Activa")
d.nodo("s", "estado", 2.2, 0, "En sesión")
d.nodo("b", "estado", 1, 1, "Bloqueada")
d.nodo("x", "estado", 2.2, 1, "Dada de baja")
d.nodo("f", "final", 3, 1)

d.flecha("i", "a", "crear")
d.flecha("a", "s", "autenticar [válida] / crear sesión")
d.flecha("s", "a", "cerrar sesión")
d.flecha("a", "b", "fallo [intentos = 5] / avisar")
d.flecha("b", "a", "desbloquear")
d.flecha("b", "x", "dar de baja")
d.flecha("x", "f")

d.guardar("12-estados.svg", drawio=True)
```

</details>

#### 13. Clases

**Cuándo usarlo:** Estructura del código o del dominio.

**Pídelo así:** «Haz el diagrama de clases del módulo de autenticación.»

![Clases](ejemplos/13-clases.svg)

[Abrir en draw.io: 13-clases.drawio](ejemplos/13-clases.drawio)

<details>
<summary>Código: 13-clases.py</summary>

```python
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
```

</details>

#### 14. Objetos

**Cuándo usarlo:** Instancias concretas en un momento dado.

**Pídelo así:** «Haz un diagrama de objetos de un acceso correcto.»

![Objetos](ejemplos/14-objetos.svg)

[Abrir en draw.io: 14-objetos.drawio](ejemplos/14-objetos.drawio)

<details>
<summary>Código: 14-objetos.py</summary>

```python
from diagramas import *

d = Diagrama("Objetos: un acceso correcto", "UML 2.5.1", celda=(280, 150))

d.nodo("u", "clase", 0, 0, "ana: Usuario", instancia=True, atributos=["id = 1024", "correo = \"ana@ejemplo.com\"", "estado = ACTIVA"])
d.nodo("s", "clase", 1.2, 0, "s1: Sesion", instancia=True, atributos=["token = \"a1b2…\"", "expira = 18:30"])
d.nodo("r", "clase", 0, 1, "r1: Rol", instancia=True, atributos=["nombre = \"Analista\""])

d.flecha("u", "s", tipo="linea")
d.flecha("u", "r", tipo="linea")

d.guardar("14-objetos.svg", drawio=True)
```

</details>

#### 15. Paquetes

**Cuándo usarlo:** Organización y dependencias entre módulos.

**Pídelo así:** «Haz el diagrama de paquetes del módulo de acceso.»

![Paquetes](ejemplos/15-paquetes.svg)

[Abrir en draw.io: 15-paquetes.drawio](ejemplos/15-paquetes.drawio)

<details>
<summary>Código: 15-paquetes.py</summary>

```python
from diagramas import *

d = Diagrama("Paquetes: módulo de acceso", "UML 2.5.1", celda=(260, 150))

d.nodo("p", "paquete", 0, 0, "presentacion")
d.nodo("b", "paquete", 1, 0, "proceso")
d.nodo("a", "paquete", 1, 1, "autenticacion")
d.nodo("d", "paquete", 0, 1, "persistencia")
d.nodo("c", "paquete", 2, 1, "comun")

d.flecha("p", "b", "«import»", "dependencia")
d.flecha("b", "a", "«import»", "dependencia")
d.flecha("a", "d", "«import»", "dependencia")
d.flecha("a", "c", "«import»", "dependencia")

d.guardar("15-paquetes.svg", drawio=True)
```

</details>

#### 16. Componentes

**Cuándo usarlo:** Piezas de software y sus interfaces.

**Pídelo así:** «Haz el diagrama de componentes del acceso, con las interfaces que ofrece y usa cada uno.»

![Componentes](ejemplos/16-componentes.svg)

[Abrir en draw.io: 16-componentes.drawio](ejemplos/16-componentes.drawio)

<details>
<summary>Código: 16-componentes.py</summary>

```python
from diagramas import *

d = Diagrama("Componentes: acceso al BPMS", "UML 2.5.1", celda=(200, 150))

d.nodo("w", "componente", 0, 0, "Portal de acceso")
d.nodo("i1", "interfaz", 1, 0, "IProceso")
d.nodo("m", "componente", 2, 0, "Motor BPMS")
d.nodo("i2", "interfaz", 2, 1, "IAutenticacion")
d.nodo("a", "componente", 2, 2, "Autenticación")
d.nodo("i3", "interfaz", 1, 2, "IUsuarios")
d.nodo("p", "componente", 0, 2, "Persistencia Oracle")

d.flecha("w", "i1", tipo="dependencia")
d.flecha("m", "i2", tipo="dependencia")
d.flecha("a", "i3", tipo="dependencia")
d.flecha("m", "i1", tipo="linea")
d.flecha("a", "i2", tipo="linea")
d.flecha("p", "i3", tipo="linea")

d.guardar("16-componentes.svg", drawio=True)
```

</details>

#### 17. Estructura compuesta

**Cuándo usarlo:** Partes internas de una clase y cómo se conectan.

**Pídelo así:** «Muestra la estructura interna del servicio de autenticación.»

![Estructura compuesta](ejemplos/17-estructura-compuesta.svg)

[Abrir en draw.io: 17-estructura-compuesta.drawio](ejemplos/17-estructura-compuesta.drawio)

<details>
<summary>Código: 17-estructura-compuesta.py</summary>

```python
from diagramas import *

d = Diagrama("Estructura compuesta: ServicioAutenticacion", "UML 2.5.1", celda=(250, 130))

d.nodo("v", "objeto", 0, 0, "validador: Validador", w=185)
d.nodo("h", "objeto", 1, 0, "cifrador: Hash", w=185)
d.nodo("r", "objeto", 0, 1, "repo: RepositorioUsuarios", w=185)
d.nodo("g", "objeto", 1, 1, "sesiones: GestorSesion", w=185)
d.grupo("s", "ServicioAutenticacion", ["v", "h", "r", "g"], "sistema")

d.flecha("v", "h", tipo="linea")
d.flecha("v", "r", tipo="linea")
d.flecha("r", "g", tipo="linea")

d.guardar("17-estructura-compuesta.svg", drawio=True)
```

</details>

#### 18. Despliegue

**Cuándo usarlo:** En qué equipo o entorno corre cada pieza.

**Pídelo así:** «Haz el diagrama de despliegue: navegador, servidor BPMS y Oracle.»

![Despliegue](ejemplos/18-despliegue.svg)

[Abrir en draw.io: 18-despliegue.drawio](ejemplos/18-despliegue.drawio)

<details>
<summary>Código: 18-despliegue.py</summary>

```python
from diagramas import *

d = Diagrama("Despliegue: acceso al BPMS", "UML 2.5.1", celda=(270, 170))

d.nodo("n", "nodo", 0, 0, "Navegador", est="executionEnvironment", w=200)
d.nodo("s", "nodo", 1, 0, "Servidor BPMS", est="device")
d.nodo("o", "nodo", 2, 0, "Oracle Database", est="executionEnvironment", w=200)
d.nodo("a", "artefacto", 1, 1, "login.war", est="artifact")
d.nodo("q", "artefacto", 2, 1, "usuarios.sql", est="artifact")

d.flecha("n", "s", "HTTPS 443", "asociacion")
d.flecha("s", "o", "TCP 1521", "asociacion")
d.flecha("a", "s", "«deploy»", "dependencia")
d.flecha("q", "o", "«deploy»", "dependencia")

d.guardar("18-despliegue.svg", drawio=True)
```

</details>

#### 19. Tiempos

**Cuándo usarlo:** Cambios de estado sobre una escala de tiempo exacta.

**Pídelo así:** «Haz el diagrama de tiempos del login en milisegundos.»

![Tiempos](ejemplos/19-tiempos.svg)

[Abrir en draw.io: 19-tiempos.drawio](ejemplos/19-tiempos.drawio)

<details>
<summary>Código: 19-tiempos.py</summary>

```python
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
```

</details>

#### 20. Vista global de interacción

**Cuándo usarlo:** Varias interacciones encadenadas.

**Pídelo así:** «Haz la vista global de interacción del acceso.»

![Vista global de interacción](ejemplos/20-interaccion-global.svg)

[Abrir en draw.io: 20-interaccion-global.drawio](ejemplos/20-interaccion-global.drawio)

<details>
<summary>Código: 20-interaccion-global.py</summary>

```python
from diagramas import *

d = Diagrama("Vista global de interacción: acceso", "UML 2.5.1", norma="actividad", celda=(260, 115))

d.nodo("i", "inicial", 0, 0)
d.nodo("a", "actividad", 0, 1, "Autenticar", est="ref")
d.nodo("q", "fusion", 0, 2)
d.nodo("s", "actividad", 0, 3, "Abrir sesión", est="ref")
d.nodo("f", "final", 0, 4)
d.nodo("k", "actividad", 1, 2, "Gestionar rechazo", est="ref")
d.nodo("f2", "final", 1, 3)

d.flecha("i", "a")
d.flecha("a", "q")
d.flecha("q", "s", "[válido]")
d.flecha("s", "f")
d.flecha("q", "k", "[no válido]")
d.flecha("k", "f2")

d.guardar("20-interaccion-global.svg", drawio=True)
```

</details>

#### 21. Perfil

**Cuándo usarlo:** Extensión de UML con estereotipos propios.

**Pídelo así:** «Haz un perfil UML con estereotipos de seguridad.»

![Perfil](ejemplos/21-perfil.svg)

[Abrir en draw.io: 21-perfil.drawio](ejemplos/21-perfil.drawio)

<details>
<summary>Código: 21-perfil.py</summary>

```python
from diagramas import *

d = Diagrama("Perfil: seguridad del BPMS", "UML 2.5.1", celda=(290, 150))

d.nodo("m", "clase", 0, 0, "Class", estereotipo="metaclass")
d.nodo("o", "clase", 1, 0, "Operation", estereotipo="metaclass")
d.nodo("s", "clase", 0, 1, "DatoSensible", estereotipo="stereotype", atributos=["cifrado: Boolean"])
d.nodo("a", "clase", 1, 1, "Auditable", estereotipo="stereotype", atributos=["nivel: Integer"])

d.flecha("s", "m")
d.flecha("a", "o")
d.grupo("p", "«profile» SeguridadBPMS", ["m", "o", "s", "a"], "paquete")

d.guardar("21-perfil.svg", drawio=True)
```

</details>

### Datos

Reglas de esta familia: [datos.md](generar-diagramas/references/datos.md)

#### 22. Entidad-relación (pata de gallo)

**Cuándo usarlo:** Tablas, llaves y cardinalidades.

**Pídelo así:** «Haz el modelo entidad-relación de usuarios, sesiones, intentos y roles para Oracle.»

![Entidad-relación (pata de gallo)](ejemplos/22-entidad-relacion.svg)

[Abrir en draw.io: 22-entidad-relacion.drawio](ejemplos/22-entidad-relacion.drawio)

<details>
<summary>Código: 22-entidad-relacion.py</summary>

```python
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
```

</details>

#### 23. Entidad-relación (Chen)

**Cuándo usarlo:** Conceptos del negocio antes de diseñar tablas.

**Pídelo así:** «Haz el modelo conceptual de Chen del acceso.»

![Entidad-relación (Chen)](ejemplos/23-chen.svg)

[Abrir en draw.io: 23-chen.drawio](ejemplos/23-chen.drawio)

<details>
<summary>Código: 23-chen.py</summary>

```python
from diagramas import *

d = Diagrama("Chen: acceso", "Entidad-relación conceptual", norma="er", celda=(205, 120))

d.nodo("u", "er_entidad", 0, 1, "USUARIO")
d.nodo("a", "er_relacion", 1.1, 1, "Abre")
d.nodo("s", "er_entidad", 2.2, 1, "SESIÓN")
d.nodo("t", "er_relacion", 0, 2.1, "Tiene")
d.nodo("r", "er_entidad", 1.1, 2.1, "ROL")
d.nodo("c", "er_atributo", -0.8, 0.2, "correo", clave=True)
d.nodo("p", "er_atributo", 0, 0, "contraseña")
d.nodo("e", "er_atributo", -0.95, 1, "estado")
d.nodo("k", "er_atributo", 1.8, 0, "token", clave=True)
d.nodo("v", "er_atributo", 2.6, 0, "vigente", derivado=True)
d.nodo("n", "er_atributo", 2.1, 2.1, "nombre", clave=True)

d.flecha("u", "a", tipo="linea", recta=True, m1="1")
d.flecha("s", "a", tipo="doble", recta=True, m1="N")
d.flecha("u", "t", tipo="doble", recta=True, m1="N")
d.flecha("r", "t", tipo="linea", recta=True, m1="M")
d.flecha("c", "u", tipo="linea", recta=True)
d.flecha("p", "u", tipo="linea", recta=True)
d.flecha("e", "u", tipo="linea", recta=True)
d.flecha("k", "s", tipo="linea", recta=True)
d.flecha("v", "s", tipo="linea", recta=True)
d.flecha("n", "r", tipo="linea", recta=True)

d.guardar("23-chen.svg", drawio=True)
```

</details>

#### 24. DFD de contexto

**Cuándo usarlo:** Datos que entran y salen del sistema.

**Pídelo así:** «Haz el DFD de contexto del control de acceso.»

![DFD de contexto](ejemplos/24-dfd-contexto.svg)

[Abrir en draw.io: 24-dfd-contexto.drawio](ejemplos/24-dfd-contexto.drawio)

<details>
<summary>Código: 24-dfd-contexto.py</summary>

```python
from diagramas import *

d = Diagrama("DFD de contexto: acceso al BPMS", "Gane-Sarson · nivel 0", norma="dfd", celda=(330, 150))

d.nodo("u", "dfd_entidad", 0, 0, "Usuario", "gris")
d.nodo("p", "dfd_proceso", 1, 0, "Controlar acceso", num="0")
d.nodo("a", "dfd_entidad", 2, 0, "Administrador", "gris")

d.flecha("u", "p", "credenciales")
d.flecha("p", "u", "resultado de acceso")
d.flecha("p", "a", "aviso de bloqueo")

d.guardar("24-dfd-contexto.svg", drawio=True)
```

</details>

#### 25. DFD nivel 1

**Cuándo usarlo:** Cómo se transforman y guardan los datos por dentro.

**Pídelo así:** «Haz el DFD de nivel 1 del control de acceso.»

![DFD nivel 1](ejemplos/25-dfd-nivel1.svg)

[Abrir en draw.io: 25-dfd-nivel1.drawio](ejemplos/25-dfd-nivel1.drawio)

<details>
<summary>Código: 25-dfd-nivel1.py</summary>

```python
from diagramas import *

d = Diagrama("DFD nivel 1: acceso al BPMS", "Gane-Sarson", norma="dfd", celda=(320, 180))

d.nodo("u", "dfd_entidad", 0, 1, "Usuario", "gris")
d.nodo("p1", "dfd_proceso", 1, 1, "Verificar credenciales", num="1")
d.nodo("d1", "dfd_almacen", 2, 1, "USUARIO", num="D1")
d.nodo("p2", "dfd_proceso", 1, 0, "Abrir sesión", num="2")
d.nodo("p3", "dfd_proceso", 1, 2, "Gestionar rechazo", num="3")
d.nodo("a", "dfd_entidad", 2, 2, "Administrador", "gris")
d.nodo("d2", "dfd_almacen", 2, 0, "SESION", num="D2")

d.flecha("u", "p1", "credenciales")
d.flecha("d1", "p1", "hash y estado")
d.flecha("p1", "p2", "usuario verificado")
d.flecha("p1", "p3", "intento fallido")
d.flecha("p2", "d2", "sesión nueva")
d.flecha("p2", "u", "acceso concedido")
d.flecha("p3", "d1", "intentos y estado")
d.flecha("p3", "a", "aviso de bloqueo")
d.flecha("p3", "u", "acceso rechazado")

d.guardar("25-dfd-nivel1.svg", drawio=True)
```

</details>

### Arquitectura y redes

Reglas de esta familia: [arquitectura.md](generar-diagramas/references/arquitectura.md)

#### 26. C4: contexto

**Cuándo usarlo:** El sistema, sus usuarios y sistemas vecinos.

**Pídelo así:** «Haz el diagrama C4 de contexto del BPMS.»

![C4: contexto](ejemplos/26-c4-contexto.svg)

[Abrir en draw.io: 26-c4-contexto.drawio](ejemplos/26-c4-contexto.drawio)

<details>
<summary>Código: 26-c4-contexto.py</summary>

```python
from diagramas import *

d = Diagrama("Contexto del sistema: BPMS", "C4 nivel 1", norma="c4", celda=(360, 190))

d.nodo("u", "c4_persona", 0, 0, "Usuario", "azul", tec="Persona", desc="Atiende tareas de sus procesos")
d.nodo("b", "c4_sistema", 1, 0, "BPMS", "azul", tec="Sistema", desc="Autentica usuarios y ejecuta procesos")
d.nodo("c", "c4_sistema", 2, 0, "Servicio de correo", "gris", tec="Sistema externo", desc="Entrega avisos de bloqueo")

d.flecha("u", "b", "Inicia sesión y atiende tareas en")
d.flecha("b", "c", "Envía avisos mediante")

d.leyenda(("c4_persona", "Persona", {"color": "azul"}), ("color:azul", "Propio"), ("color:gris", "Externo"), ("linea:flujo", "Interacción"))

d.guardar("26-c4-contexto.svg", drawio=True)
```

</details>

#### 27. C4: contenedores

**Cuándo usarlo:** Aplicaciones y bases de datos que forman el sistema.

**Pídelo así:** «Haz el C4 de contenedores del BPMS.»

![C4: contenedores](ejemplos/27-c4-contenedores.svg)

[Abrir en draw.io: 27-c4-contenedores.drawio](ejemplos/27-c4-contenedores.drawio)

<details>
<summary>Código: 27-c4-contenedores.py</summary>

```python
from diagramas import *

d = Diagrama("Contenedores: BPMS", "C4 nivel 2", norma="c4", celda=(360, 210))

d.nodo("u", "c4_persona", 0, 0, "Usuario", "azul", tec="Persona", desc="Atiende tareas")
d.nodo("w", "c4_web", 0, 1, "Portal", "azul", tec="Contenedor: aplicación web", desc="Formulario de acceso y bandeja")
d.nodo("m", "c4_contenedor", 1, 1, "Motor BPMS", "azul", tec="Contenedor: Java", desc="Ejecuta el proceso de login")
d.nodo("a", "c4_contenedor", 1, 2, "Autenticación", "azul", tec="Contenedor: Java", desc="Verifica credenciales y sesiones")
d.nodo("o", "c4_bd", 0, 2, "Base de datos", "azul", tec="Contenedor: Oracle", desc="Usuarios, intentos y sesiones")
d.grupo("s", "BPMS [Sistema]", ["w", "m", "a", "o"], margen=30)

d.flecha("u", "w", "Captura credenciales en [HTTPS]")
d.flecha("w", "m", "Inicia el proceso en [JSON/HTTPS]")
d.flecha("m", "a", "Solicita autenticar a [JSON/HTTPS]")
d.flecha("a", "o", "Consulta usuarios en [JDBC/TCP]")

d.leyenda(("c4_persona", "Persona", {"color": "azul"}), ("color:azul", "Propio"), ("color:gris", "Externo"), ("linea:flujo", "Interacción"))

d.guardar("27-c4-contenedores.svg", drawio=True)
```

</details>

#### 28. C4: componentes

**Cuándo usarlo:** Partes internas de un contenedor.

**Pídelo así:** «Haz el C4 de componentes de la autenticación.»

![C4: componentes](ejemplos/28-c4-componentes.svg)

[Abrir en draw.io: 28-c4-componentes.drawio](ejemplos/28-c4-componentes.drawio)

<details>
<summary>Código: 28-c4-componentes.py</summary>

```python
from diagramas import *

d = Diagrama("Componentes: Autenticación", "C4 nivel 3", norma="c4", celda=(360, 190))

d.nodo("c", "c4_componente", 0, 0, "Controlador de acceso", "azul", tec="Componente: REST", desc="Recibe credenciales")
d.nodo("v", "c4_componente", 1, 0, "Verificador", "azul", tec="Componente: Java", desc="Compara el hash")
d.nodo("i", "c4_componente", 0, 1, "Control de intentos", "azul", tec="Componente: Java", desc="Cuenta fallos y bloquea")
d.nodo("r", "c4_componente", 1, 1, "Repositorio", "azul", tec="Componente: JDBC", desc="Lee y guarda usuarios")
d.nodo("o", "c4_bd", 2, 1, "Base de datos", "gris", tec="Contenedor: Oracle", desc="Usuarios y sesiones")
d.grupo("g", "Autenticación [Contenedor]", ["c", "v", "i", "r"], margen=30)

d.flecha("c", "v", "Pide verificar a")
d.flecha("c", "i", "Informa fallos a")
d.flecha("v", "r", "Obtiene usuario de")
d.flecha("i", "r", "Guarda intentos con")
d.flecha("r", "o", "Ejecuta SQL en [JDBC/TCP]")

d.leyenda(("color:azul", "Componente"), ("color:gris", "Fuera del contenedor"), ("linea:flujo", "Interacción"))

d.guardar("28-c4-componentes.svg", drawio=True)
```

</details>

#### 29. ArchiMate

**Cuándo usarlo:** Relación entre negocio, aplicaciones y tecnología.

**Pídelo así:** «Haz una vista ArchiMate del acceso al BPMS por capas.»

![ArchiMate](ejemplos/29-archimate.svg)

[Abrir en draw.io: 29-archimate.drawio](ejemplos/29-archimate.drawio)

<details>
<summary>Código: 29-archimate.py</summary>

```python
from diagramas import *

d = Diagrama("ArchiMate: acceso al BPMS", "ArchiMate 3.2", celda=(260, 130))

d.nodo("u", "archimate", 0, 0, "Usuario", "ambar", tipo="actor")
d.nodo("p", "archimate", 1, 0, "Iniciar sesión", "ambar", aspecto="comportamiento", tipo="proceso")
d.nodo("g", "archimate", 2, 0, "Proteger el acceso", "morado", aspecto="motivacion", tipo="objetivo")
d.nodo("s", "archimate", 1, 1, "Servicio de autenticación", "cian", aspecto="comportamiento", tipo="servicio", w=200)
d.nodo("b", "archimate", 1, 2, "BPMS", "cian", tipo="componente")
d.nodo("d", "archimate", 2, 1, "Datos de usuario", "cian", tipo="objeto")
d.nodo("n", "archimate", 1, 3, "Servidor de aplicaciones", "verde", tipo="nodo", w=200)
d.nodo("o", "archimate", 2, 3, "Oracle Database", "verde", tipo="nodo")

d.flecha("u", "p", tipo="asignacion")
d.flecha("s", "p", tipo="servicio")
d.flecha("b", "s", tipo="realizacion")
d.flecha("s", "d", tipo="acceso")
d.flecha("n", "b", tipo="servicio")
d.flecha("o", "n", tipo="servicio")
d.flecha("p", "g", "+", "dependencia")

d.leyenda(("color:ambar", "Negocio"), ("color:cian", "Aplicación"), ("color:verde", "Tecnología"), ("color:morado", "Motivación"), ("linea:asignacion", "Asignación"), ("linea:servicio", "Sirve a"), ("linea:realizacion", "Realización"), ("linea:acceso", "Acceso"), ("linea:dependencia", "Influencia"))

d.guardar("29-archimate.svg", drawio=True)
```

</details>

#### 30. Red e infraestructura

**Cuándo usarlo:** Equipos, zonas y conexiones.

**Pídelo así:** «Dibuja la topología: internet, cortafuegos, balanceador, dos servidores y Oracle.»

![Red e infraestructura](ejemplos/30-red.svg)

[Abrir en draw.io: 30-red.drawio](ejemplos/30-red.drawio)

<details>
<summary>Código: 30-red.py</summary>

```python
from diagramas import *

d = Diagrama("Topología: acceso al BPMS", "Vista lógica · direcciones omitidas", celda=(200, 150))

d.nodo("u", "portatil", 0, 0, "Usuario")
d.nodo("i", "internet", 1, 0, "Internet")
d.nodo("f", "cortafuegos", 2, 0, "Cortafuegos", "rojo")
d.nodo("l", "balanceador", 3, 0, "Balanceador", "azul")
d.nodo("a", "servidor", 4, -0.45, "BPMS 1", "azul")
d.nodo("b", "servidor", 4, 0.45, "BPMS 2", "azul")
d.nodo("g", "cortafuegos", 5, 0, "Cortafuegos interno", "rojo")
d.nodo("o", "bd", 6.2, 0, "Oracle", "verde")
d.grupo("z1", "Zona de aplicación", ["l", "a", "b"], color="azul")
d.grupo("z2", "Zona de datos", ["o"], color="verde")

d.flecha("u", "i", tipo="linea")
d.flecha("i", "f", "HTTPS 443", "linea")
d.flecha("f", "l", tipo="linea")
d.flecha("l", "a", tipo="linea")
d.flecha("l", "b", tipo="linea")
d.flecha("a", "g", tipo="linea")
d.flecha("b", "g", tipo="linea")
d.flecha("g", "o", "TCP 1521", "linea")

d.guardar("30-red.svg", drawio=True)
```

</details>

### Gestión y decisión

Reglas de esta familia: [otros.md](generar-diagramas/references/otros.md)

#### 31. Organigrama

**Cuándo usarlo:** Jerarquía de personas o áreas.

**Pídelo así:** «Haz el organigrama del equipo de acceso.»

![Organigrama](ejemplos/31-organigrama.svg)

[Abrir en draw.io: 31-organigrama.drawio](ejemplos/31-organigrama.drawio)

<details>
<summary>Código: 31-organigrama.py</summary>

```python
from diagramas import *

d = Diagrama("Organigrama: equipo de acceso", "Puestos ilustrativos", celda=(200, 120))

d.nodo("d", "proceso", 1, 0, "Dirección de TI")
d.nodo("p", "proceso", 0, 1, "Procesos (BPMS)")
d.nodo("s", "proceso", 1, 1, "Seguridad")
d.nodo("b", "proceso", 2, 1, "Bases de datos")
d.nodo("a", "proceso", 0, 2, "Analista de procesos")
d.nodo("o", "proceso", 2, 2, "Administrador de Oracle")

d.flecha("d", "p", tipo="linea", lados="aba-arr")
d.flecha("d", "s", tipo="linea", lados="aba-arr")
d.flecha("d", "b", tipo="linea", lados="aba-arr")
d.flecha("p", "a", tipo="linea", lados="aba-arr")
d.flecha("b", "o", tipo="linea", lados="aba-arr")

d.guardar("31-organigrama.svg", drawio=True)
```

</details>

#### 32. EDT / WBS

**Cuándo usarlo:** Entregables de un proyecto, desglosados.

**Pídelo así:** «Haz la EDT del proyecto de login.»

![EDT / WBS](ejemplos/32-edt.svg)

[Abrir en draw.io: 32-edt.drawio](ejemplos/32-edt.drawio)

<details>
<summary>Código: 32-edt.py</summary>

```python
from diagramas import *

d = Diagrama("EDT: login en el BPMS", "Entregables", celda=(180, 115))

d.nodo("r", "proceso", 2.5, 0, "1 Login en el BPMS", "azul")
d.nodo("a", "proceso", 0.5, 1, "1.1 Diseño", "gris")
d.nodo("b", "proceso", 2.5, 1, "1.2 Desarrollo", "gris")
d.nodo("c", "proceso", 4.5, 1, "1.3 Pruebas", "gris")
d.nodo("a1", "proceso", 0, 2, "1.1.1 Modelo BPMN", "blanco")
d.nodo("a2", "proceso", 1, 2, "1.1.2 Modelo de datos", "blanco")
d.nodo("b1", "proceso", 2, 2, "1.2.1 Formulario", "blanco")
d.nodo("b2", "proceso", 3, 2, "1.2.2 Servicio", "blanco")
d.nodo("c1", "proceso", 4, 2, "1.3.1 Informe funcional", "blanco")
d.nodo("c2", "proceso", 5, 2, "1.3.2 Informe de seguridad", "blanco")

d.flecha("r", "a", tipo="linea", lados="aba-arr")
d.flecha("r", "b", tipo="linea", lados="aba-arr")
d.flecha("r", "c", tipo="linea", lados="aba-arr")
d.flecha("a", "a1", tipo="linea", lados="aba-arr")
d.flecha("a", "a2", tipo="linea", lados="aba-arr")
d.flecha("b", "b1", tipo="linea", lados="aba-arr")
d.flecha("b", "b2", tipo="linea", lados="aba-arr")
d.flecha("c", "c1", tipo="linea", lados="aba-arr")
d.flecha("c", "c2", tipo="linea", lados="aba-arr")

d.guardar("32-edt.svg", drawio=True)
```

</details>

#### 33. Árbol de decisión

**Cuándo usarlo:** Opciones, probabilidades y resultados.

**Pídelo así:** «Haz el árbol de decisión sobre agregar un segundo factor, con estos costos y probabilidades: …»

![Árbol de decisión](ejemplos/33-arbol-decision.svg)

[Abrir en draw.io: 33-arbol-decision.drawio](ejemplos/33-arbol-decision.drawio)

<details>
<summary>Código: 33-arbol-decision.py</summary>

```python
from diagramas import *

d = Diagrama("Árbol de decisión: segundo factor", "Costo anual esperado · cifras ilustrativas", celda=(260, 105))

d.nodo("d", "arbol_decision", 0, 1.5, "¿Agregar segundo factor?", "ambar")
d.nodo("a", "arbol_azar", 1, 0.5, "Con: $24,000", "azul")
d.nodo("b", "arbol_azar", 1, 2.5, "Sin: $50,000", "azul")
d.nodo("r1", "arbol_resultado", 2, 0, "$120,000", "rojo")
d.nodo("r2", "arbol_resultado", 2, 1, "$20,000", "verde")
d.nodo("r3", "arbol_resultado", 2, 2, "$100,000", "rojo")
d.nodo("r4", "arbol_resultado", 2, 3, "$33,333", "verde")

d.flecha("d", "a", "Sí", "linea", recta=True)
d.flecha("d", "b", "No", "linea", recta=True)
d.flecha("a", "r1", "Incidente 4 %", "linea", recta=True)
d.flecha("a", "r2", "Sin incidente 96 %", "linea", recta=True)
d.flecha("b", "r3", "Incidente 25 %", "linea", recta=True)
d.flecha("b", "r4", "Sin incidente 75 %", "linea", recta=True)

d.leyenda(("arbol_decision", "Decisión", {"color": "ambar"}), ("arbol_azar", "Azar", {"color": "azul"}), ("arbol_resultado", "Resultado"))

d.guardar("33-arbol-decision.svg", drawio=True)
```

</details>

#### 34. PERT / CPM

**Cuándo usarlo:** Dependencias y ruta crítica.

**Pídelo así:** «Haz el PERT de la implantación con estas tareas y duraciones: …»

![PERT / CPM](ejemplos/34-pert.svg)

[Abrir en draw.io: 34-pert.drawio](ejemplos/34-pert.drawio)

<details>
<summary>Código: 34-pert.py</summary>

```python
from diagramas import *

d = Diagrama("PERT/CPM: implantar el login", "Días · la ruta crítica va en rojo", celda=(215, 130))

d.nodo("a", "pert", 0, 0.5, "Diseño", "rojo", ip="0", dur="5", fp="5", it="0", holgura="0", ft="5")
d.nodo("b", "pert", 1, 0, "Servicio", "rojo", ip="5", dur="8", fp="13", it="5", holgura="0", ft="13")
d.nodo("c", "pert", 1, 1, "Formulario", "blanco", ip="5", dur="4", fp="9", it="9", holgura="4", ft="13")
d.nodo("e", "pert", 2, 0.5, "Integración", "rojo", ip="13", dur="3", fp="16", it="13", holgura="0", ft="16")
d.nodo("f", "pert", 3, 0.5, "Pruebas", "rojo", ip="16", dur="4", fp="20", it="16", holgura="0", ft="20")

d.flecha("a", "b")
d.flecha("a", "c")
d.flecha("b", "e")
d.flecha("c", "e")
d.flecha("e", "f")

d.nodo("l", "pert", 0, 1.7, "Actividad", "gris", ip="Inicio t.", dur="Dur.", fp="Fin t.", it="Inicio T.", holgura="Holg.", ft="Fin T.", w=190)
d.nodo("ln", "anotacion", 1.1, 1.7, "t. = temprano · T. = tardío", w=200)

d.guardar("34-pert.svg", drawio=True)
```

</details>

#### 35. Mapa conceptual

**Cuándo usarlo:** Conceptos unidos por frases.

**Pídelo así:** «Haz un mapa conceptual de la autenticación.»

![Mapa conceptual](ejemplos/35-mapa-conceptual.svg)

[Abrir en draw.io: 35-mapa-conceptual.drawio](ejemplos/35-mapa-conceptual.drawio)

<details>
<summary>Código: 35-mapa-conceptual.py</summary>

```python
from diagramas import *

d = Diagrama("Mapa conceptual: autenticación", "Cada par se lee como una oración", celda=(260, 130))

d.nodo("u", "estado", 0, 0, "Usuario")
d.nodo("c", "estado", 1, 0, "Credenciales")
d.nodo("b", "estado", 2, 0, "BPMS")
d.nodo("o", "estado", 2, 1, "Oracle")
d.nodo("h", "estado", 1, 1, "Hash de contraseña")
d.nodo("s", "estado", 3, 0, "Sesión")

d.flecha("u", "c", "presenta")
d.flecha("b", "c", "verifica")
d.flecha("b", "o", "consulta")
d.flecha("o", "h", "guarda")
d.flecha("c", "h", "se compara con")
d.flecha("b", "s", "abre")

d.guardar("35-mapa-conceptual.svg", drawio=True)
```

</details>

### Mermaid

Reglas de esta familia: [mermaid-y-formatos.md](generar-diagramas/references/mermaid-y-formatos.md)

#### 36. Gantt

**Cuándo usarlo:** Tareas, fechas y dependencias.

**Pídelo así:** «Haz el Gantt de la implantación del login desde el 4 de enero.»

![Gantt](ejemplos/36-gantt.png)

<details>
<summary>Código: 36-gantt.mmd</summary>

```text
gantt
  title Implantar el login (fechas ilustrativas)
  dateFormat YYYY-MM-DD
  axisFormat %d/%m
  section Diseño
  Diseño :crit, a, 2027-01-04, 5d
  section Desarrollo
  Servicio de autenticación :crit, b, after a, 8d
  Formulario :c, after a, 4d
  Integración :crit, d, after b c, 3d
  section Pruebas
  Pruebas :crit, e, after d, 4d
  Puesta en marcha :milestone, m, after e, 0d
```

</details>

#### 37. Mapa mental

**Cuándo usarlo:** Ideas alrededor de un tema.

**Pídelo así:** «Haz un mapa mental del login.»

![Mapa mental](ejemplos/37-mapa-mental.png)

<details>
<summary>Código: 37-mapa-mental.mmd</summary>

```text
mindmap
  root((Login))
    Usuario
      Correo
      Contraseña
    BPMS
      Formulario
      Proceso
    Oracle
      Usuarios
      Sesiones
    Seguridad
      Hash
      Bloqueo
```

</details>

#### 38. Línea de tiempo

**Cuándo usarlo:** Hechos por fecha u orden.

**Pídelo así:** «Haz la línea de tiempo de un acceso correcto.»

![Línea de tiempo](ejemplos/38-linea-de-tiempo.png)

<details>
<summary>Código: 38-linea-de-tiempo.mmd</summary>

```text
timeline
  title Un acceso correcto (tiempos ilustrativos)
  0 ms : Envío de credenciales
  200 ms : Consulta a Oracle
  400 ms : Verificación del hash
  650 ms : Sesión creada
  700 ms : Bandeja visible
```

</details>

#### 39. Mapa de experiencia

**Cuándo usarlo:** Cómo vive el usuario cada etapa.

**Pídelo así:** «Haz el mapa de experiencia de iniciar sesión.»

![Mapa de experiencia](ejemplos/39-mapa-de-experiencia.png)

<details>
<summary>Código: 39-mapa-de-experiencia.mmd</summary>

```text
journey
  title Iniciar sesión en el BPMS
  section Entrar
    Abrir el portal: 4: Usuario
    Escribir credenciales: 3: Usuario
  section Resolver
    Recibir un error genérico: 1: Usuario
    Corregir la contraseña: 2: Usuario
  section Trabajar
    Ver la bandeja: 5: Usuario
```

</details>

#### 40. Git

**Cuándo usarlo:** Ramas y versiones.

**Pídelo así:** «Dibuja la rama de login y su integración a main.»

![Git](ejemplos/40-git.png)

<details>
<summary>Código: 40-git.mmd</summary>

```text
gitGraph
  commit id: "base"
  branch login
  commit id: "formulario"
  commit id: "servicio"
  checkout main
  merge login tag: "v1.0"
```

</details>

#### 41. Sankey

**Cuándo usarlo:** Cantidades que se reparten.

**Pídelo así:** «Haz un Sankey de 2,000 intentos: 1,880 correctos y 120 fallidos.»

![Sankey](ejemplos/41-sankey.png)

<details>
<summary>Código: 41-sankey.mmd</summary>

```text
sankey-beta

Intentos,Correctos,1880
Intentos,Fallidos,120
Fallidos,Corregidos,100
Fallidos,Bloqueados,20
```

</details>

#### 42. Matriz 2×2

**Cuándo usarlo:** Prioridad en dos ejes.

**Pídelo así:** «Haz una matriz de impacto y esfuerzo con las mejoras del login.»

![Matriz 2×2](ejemplos/42-matriz-2x2.png)

<details>
<summary>Código: 42-matriz-2x2.mmd</summary>

```text
quadrantChart
  title Mejoras del login
  x-axis Poco esfuerzo --> Mucho esfuerzo
  y-axis Poco impacto --> Mucho impacto
  quadrant-1 Planear
  quadrant-2 Hacer ya
  quadrant-3 Si sobra tiempo
  quadrant-4 Evitar
  Indexar correo: [0.15, 0.7]
  Segundo factor: [0.7, 0.9]
  Cambiar colores: [0.25, 0.15]
```

</details>

#### 43. Requisitos (SysML)

**Cuándo usarlo:** Requisitos y qué los satisface.

**Pídelo así:** «Haz el diagrama de requisitos de autenticar y bloquear.»

![Requisitos (SysML)](ejemplos/43-requisitos.png)

<details>
<summary>Código: 43-requisitos.mmd</summary>

```text
requirementDiagram
  requirement autenticar {
    id: R1
    text: "Validar correo y contraseña"
    risk: high
    verifymethod: test
  }
  requirement bloquear {
    id: R2
    text: "Bloquear al quinto fallo"
    risk: medium
    verifymethod: test
  }
  element servicio {
    type: "Servicio de autenticación"
  }
  servicio - satisfies -> autenticar
  servicio - satisfies -> bloquear
```

</details>

## Documentación del motor

Claude usa el motor por ti, pero también puedes llamarlo desde Python. Es un solo archivo: [diagramas.py](generar-diagramas/scripts/diagramas.py).

```python
from diagramas import *

d = Diagrama("Aprobar una factura", norma="flujo")
d.nodo("i", "terminador", 0, 0, "Inicio")
d.nodo("r", "proceso", 0, 1, "Revisar factura")
d.nodo("q", "decision", 0, 2, "¿Es correcta?")
d.nodo("p", "proceso", 0, 3, "Programar pago")
d.nodo("f", "terminador", 0, 4, "Fin")
d.nodo("c", "proceso", 1, 2, "Pedir corrección")
d.flecha("i", "r")
d.flecha("r", "q")
d.flecha("q", "p", "Sí")
d.flecha("q", "c", "No")
d.flecha("c", "r")
d.flecha("p", "f")
d.guardar("factura.svg", drawio=True)
```

Se colocan los nodos en una cuadrícula de columna y fila; el motor traza las flechas sin atravesar figuras.

| Elemento | Para qué |
|---|---|
| `Diagrama` | La mayoría de los tipos: nodos, flechas, grupos, carriles y leyenda |
| `Secuencia` | Secuencia UML |
| `Tiempos` | Tiempos UML |
| `Ishikawa` | Causa y efecto |
| `norma="…"` | Activa la revisión: `flujo`, `bpmn`, `dfd`, `er`, `c4`, `casos_uso`, `estados`, `actividad`, `clases` |

`guardar()` crea el SVG y, si hay con qué, el PNG. Con `drawio=True` crea también el `.drawio` editable. Después informa de lo que encontró:

- **`FALLO`:** hay que corregirlo. Por ejemplo, una decisión con una sola salida o un texto que no cabe.
- **`aviso`:** conviene revisarlo. Por ejemplo, líneas que se cruzan.

La lista completa de funciones, figuras y tipos de línea está en [SKILL.md](generar-diagramas/SKILL.md). Para ver todas las figuras dibujadas con su nombre:

```text
python generar-diagramas/scripts/diagramas.py galeria.svg
```

Para regenerar los ejemplos del motor, o solo uno:

```text
python ejemplos/generar.py
python ejemplos/generar.py 03-bpmn
```

Para exportar uno de Mermaid:

```text
npx -p @mermaid-js/mermaid-cli mmdc -i ejemplos/36-gantt.mmd -o 36-gantt.svg
```

## Limitaciones

- La revisión automática cubre parte de cada norma, no toda. Un especialista debe validar los diagramas que sirvan para auditoría o certificación.
- Las reglas de BPMN, ISO 5807 y parte de UML provienen de fuentes secundarias, no del texto oficial de la norma. Las fuentes consultadas están en [fuentes.md](generar-diagramas/references/fuentes.md).
- Los iconos de red y nube son genéricos. No incluye logotipos de marcas.
- Los tipos de Mermaid dependen de su propio trazado y algún rótulo puede quedar sobre una línea.

## Estructura del repositorio

| Ruta | Contenido |
|---|---|
| `generar-diagramas/` | La skill: `SKILL.md`, el motor y las reglas de cada norma |
| `generar-diagramas.zip` | La misma skill, lista para subir a claude.ai |
| `ejemplos/` | Código e imágenes de los 43 diagramas, y el `.drawio` de los 35 del motor |
