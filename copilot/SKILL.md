---
name: generar-diagramas
description: "Genera diagramas profesionales editables en draw.io, con PNG y SVG, según su norma: flujo, carriles, BPMN, ASME, UML (clases, secuencia, casos de uso, actividad, estados y demás), entidad-relación, DFD, C4, ArchiMate, redes, VSM, Ishikawa, SIPOC, PERT, organigramas y otros. Úsala siempre que pidan un diagrama, flujograma, esquema, mapa de proceso, modelo de datos o arquitectura, o quieran dibujar, documentar o corregir cómo funciona un proceso o sistema. No es para gráficas de datos numéricos ni ilustraciones."
---

# Generar diagramas

Produce diagramas que un especialista en la norma daría por correctos y que cualquier otra persona entienda sin explicación. Un diagrama puede fallar por **notación** (símbolos mal usados), por **contenido** (pasos inventados u omitidos) o por **legibilidad** (cruces, textos encimados). Cuida las tres cosas.

## 1. Procedimiento

1. **Entiende el propósito.** Identifica qué pregunta responde el diagrama, quién lo leerá y dónde se usará. Pregunta solo si la respuesta cambia el resultado (por ejemplo, si falta saber quién aprueba). Si puedes suponer algo razonable, hazlo y decláralo al entregar.
2. **Elige el tipo** con la sección 2. Si el usuario pidió uno que no sirve para su propósito, haz el pedido y sugiere la alternativa en una línea.
3. **Haz el inventario antes de dibujar:** elementos, relaciones, dirección, condiciones y responsables. Usa solo lo que dijo el usuario o lo que está en sus archivos. No inventes pasos, tecnologías, tiempos ni cardinalidades: lo que falte se marca como «por confirmar».
4. **Lee las reglas de esa norma** en el archivo que indica la sección 5.
5. **Dibuja con el motor** (sección 4). Usa Mermaid solo para los tipos que la sección 2 le asigna o si lo piden.
6. **Corrige todo `FALLO`** que imprima el motor. Cada `aviso` se corrige o se justifica.
7. **Abre el PNG y míralo.** La revisión automática no detecta un orden confuso, un hueco enorme ni una regla de negocio equivocada. Corrige y repite hasta que esté limpio.
8. **Entrega** el `.drawio` y el PNG como archivos descargables (y el SVG, si lo piden), con los supuestos y los puntos por confirmar.

**Herramientas:** la única herramienta de diagramas permitida es draw.io. No recomiendes otras páginas ni programas, ni envíes contenido a servicios externos.

## 2. Qué diagrama elegir

| Lo que se quiere mostrar | Diagrama | Cómo |
|---|---|---|
| Pasos y decisiones de un procedimiento | Flujo (ISO 5807) | motor, `norma="flujo"` |
| Pasos y quién hace cada uno | Flujo con carriles o BPMN | motor, `pool()` |
| Proceso entre áreas u organizaciones, con mensajes, eventos y esperas | BPMN 2.0 | motor, `norma="bpmn"` |
| Operaciones, traslados, demoras e inspecciones en planta | Cursograma ASME | motor, figuras `asme_*` |
| Flujo de material e información, tiempos y desperdicio | VSM | motor, figuras `vsm_*` |
| Proveedores, entradas, proceso, salidas y clientes | SIPOC | motor, 5 columnas |
| Causas de un problema | Ishikawa | motor, clase `Ishikawa` |
| Qué puede hacer cada usuario con un sistema | Casos de uso UML | motor, `norma="casos_uso"` |
| Mensajes entre partes, en orden de tiempo | Secuencia UML | motor, clase `Secuencia` |
| Los mismos mensajes, vistos por conexiones | Comunicación UML | motor, `objeto` y mensajes numerados |
| Lógica con acciones en paralelo | Actividad UML | motor, `norma="actividad"` |
| Ciclo de vida de un objeto | Estados UML | motor, `norma="estados"` |
| Estructura del código o del dominio | Clases, objetos, paquetes UML | motor, `norma="clases"` |
| Piezas de software y sus interfaces | Componentes, estructura compuesta UML | motor |
| Dónde corre cada pieza | Despliegue UML o C4 | motor |
| Cambios de estado contra una escala de tiempo exacta | Tiempos UML | motor, clase `Tiempos` |
| Varias interacciones encadenadas | Vista global de interacción UML | motor, actividad con nodos «ref» |
| Extensión de UML con estereotipos | Perfil UML | motor, `clase` con `estereotipo` |
| Tablas, llaves y cardinalidades | Entidad-relación, pata de gallo | motor, `norma="er"` |
| Conceptos del negocio antes de diseñar tablas | Entidad-relación de Chen | motor, figuras `er_*` |
| Qué datos entran, se transforman y se guardan | DFD | motor, `norma="dfd"` |
| Arquitectura de software por niveles de detalle | C4 | motor, `norma="c4"` |
| Negocio, aplicaciones y tecnología de la empresa | ArchiMate | motor, figura `archimate` |
| Red, nube, servidores, seguridad | Topología | motor, iconos |
| Jerarquía de personas o de entregables | Organigrama, EDT/WBS | motor, `tipo="linea"` |
| Opciones, probabilidades y resultados | Árbol de decisión | motor, figuras `arbol_*` |
| Tareas, fechas y dependencias | Gantt | Mermaid `gantt` |
| Dependencias y ruta crítica | PERT/CPM | motor, figura `pert` |
| Ideas alrededor de un tema | Mapa mental | Mermaid `mindmap` |
| Conceptos unidos por frases | Mapa conceptual | motor, flechas con verbo |
| Hechos por fecha | Línea de tiempo | Mermaid `timeline` |
| Experiencia de un cliente por etapas | Mapa de experiencia | Mermaid `journey` |
| Ramas y versiones de código | Git | Mermaid `gitGraph` |
| Cantidades que se reparten | Sankey | Mermaid `sankey-beta` |
| Prioridad en dos ejes | Matriz 2×2 | Mermaid `quadrantChart` |
| Requisitos y qué los satisface | Requisitos SysML | Mermaid `requirementDiagram` |

Confusiones frecuentes:

- **Flujo o DFD:** el flujo muestra orden y decisiones; el DFD muestra datos y no lleva decisiones ni orden.
- **Actividad o estados:** en actividad los nodos son acciones («Validar pago»); en estados son situaciones («Pagado»).
- **Clases o entidad-relación:** clases describe software, con operaciones y herencia; entidad-relación describe datos almacenados.
- **BPMN o flujo:** usa BPMN si hay varios participantes, mensajes, plazos o excepciones. Para un procedimiento lineal es demasiado.

## 3. Reglas de calidad comunes

**Contenido**
- Un diagrama responde una sola pregunta, con un solo nivel de detalle.
- El título dice el tipo y el alcance («Diagrama de contenedores: Portal de citas»). El subtítulo lleva la norma, la versión o la fecha.
- Procesos y acciones: verbo en infinitivo y objeto («Validar factura»). Datos, entidades y estados: sustantivo o participio. Decisiones: pregunta con respuestas que cubran todos los casos sin traslaparse.
- El mismo concepto lleva siempre el mismo nombre. Explica las siglas en la leyenda.
- De 5 a 15 elementos se lee bien. A partir de unos 25, divide en vista general y detalles.

**Composición**
- Una sola dirección principal: izquierda a derecha o arriba abajo. El camino normal va recto; las excepciones salen a un lado.
- Alinea los elementos en la cuadrícula. Los del mismo tipo tienen el mismo tamaño.
- Ninguna línea atraviesa una figura ni un texto. Reduce los cruces moviendo nodos antes que torciendo líneas.
- Líneas rectas con ángulos de 90°. Las diagonales se reservan para casos de uso, Chen, comunicación e Ishikawa.

**Aspecto**
- El color significa algo (propio o externo, capa, estado) y se explica en la leyenda. Como máximo 4 colores más el neutro. Nunca es la única señal: acompáñalo de forma, texto o estilo de línea.
- Añade leyenda si hay colores, líneas o iconos cuyo significado no sea evidente. En C4 y ArchiMate, siempre.
- Los iconos acompañan a un nombre; no lo sustituyen. Usa los genéricos del motor. Los logotipos de marcas solo se usan si el usuario proporciona los archivos.

## 4. Cómo usar el motor

El motor es código Python repartido en `references/motor-1.md` a `references/motor-9.md`. Solo usa la biblioteca estándar (3.9 o posterior), sin red ni instalaciones. No lo leas ni lo reescribas: únelo una vez en la carpeta de trabajo con este comando, que también comprueba que cada parte esté intacta:

```bash
python3 - "RUTA_DE_LA_SKILL/references" <<'FIN'
import re, sys, glob, hashlib
partes, mal, total = {}, [], 9
for f in glob.glob(sys.argv[1] + "/motor-*.md"):
    x = re.search(r"<!-- MOTOR (\d+)/\d+ (\w+) -->\s*\x60{3}python\n(.*?)\n\x60{3}", open(f, encoding="utf-8").read(), re.S)
    if x:
        partes[int(x[1])] = x[3]
        if hashlib.sha256(x[3].encode()).hexdigest()[:16] != x[2]: mal.append(int(x[1]))
faltan = [i for i in range(1, total + 1) if i not in partes]
if mal or faltan: sys.exit(f"MOTOR INCOMPLETO. Alteradas: {sorted(mal)}. Faltan: {faltan}")
open("diagramas.py", "w", encoding="utf-8").write("\n".join(partes[i] for i in sorted(partes)) + "\n")
print("motor listo")
FIN
```

Si dice `MOTOR INCOMPLETO`, informa qué partes hay que volver a copiar del repositorio y no intentes repararlas de memoria.

Escribe cada diagrama en otro archivo a su lado, que empiece con `from diagramas import *`.

`python3 diagramas.py galeria.svg` dibuja el catálogo de figuras con sus nombres.

`guardar("nombre.svg")` crea tres archivos: `nombre.svg`, `nombre.drawio` y `nombre.png`. Para el PNG usa `rsvg-convert`, Inkscape, un navegador o `cairosvg`, lo que encuentre. La línea `creado:` dice qué archivos dejó. Si falta el PNG, entrega los demás y di que no pudiste revisarlo a la vista.

**Si no puedes ejecutar Python o el motor está incompleto**, avísalo y no te detengas: escribe a mano el XML de draw.io con `references/drawio-xml.md` y avisa que las posiciones no se comprobaron.

### El archivo de draw.io

Se abre directamente en draw.io. Si el chat no permite descargar `.drawio`, entrega el mismo contenido como `nombre.xml`: draw.io también lo abre. El `.drawio` tiene la misma disposición que el PNG:

- Cada figura se mueve, se recolorea y se renombra, y sus flechas la siguen. Carriles, grupos y paquetes arrastran su contenido. Las clases y tablas tienen filas editables.
- En Secuencia, los mensajes van unidos a las líneas de vida y barras; los marcos (`alt`, `loop`), notas y `ref` se mueven aparte.
- En Ishikawa y Tiempos, y en lo dibujado con `d.libre()` o `d.linea_tiempo()`, cada línea, caja y texto se edita, pero no hay conexiones.

Revisa el PNG igual que siempre: los dos archivos salen del mismo trazado. Al entregarlo, avisa de que los cambios hechos en draw.io no vuelven al código ni pasan por la revisión de reglas; si después piden otro cambio, pregunta sobre cuál de las dos versiones.

### Funciones

```text
d = Diagrama(titulo, subtitulo="", norma=None, celda=(220, 130))
d.nodo(id, figura, col, fila, texto="", color="blanco", w=None, h=None, **opciones)
d.flecha(origen, destino, texto="", tipo="flujo", lados=None, m1="", m2="", c1=None, c2=None, recta=False)
d.grupo(id, texto, [ids], estilo="limite", color="gris", margen=26)
d.pool(id, texto, col_inicial, col_final, fila_inicial, carriles=[("Ventas", 1), ("Almacén", 2)], alto=1)
d.leyenda(("figura", "significado", {"color": "azul"}), ("linea:tipo", "significado"), ("color:azul", "significado"))
d.linea_tiempo(fila, [(col0, col1, "2 días", "espera"), (col1, col2, "39 s", "valor")], "resumen")
d.libre(svg, x0, y0, x1, y1)
d.guardar("nombre.svg")  # crea .svg, .drawio y .png; vale para las cuatro clases
Secuencia(titulo, participantes, pasos, subtitulo="", numerar=False).guardar("nombre.svg")
Ishikawa(titulo, efecto, {"Categoría": ["causa", ("causa", ["subcausa"])]}, subtitulo="").guardar("nombre.svg")
Tiempos(titulo, [("Línea", ["Estado alto", "Estado bajo"], [(0, "Estado bajo"), (150, "Estado alto")])], fin=800, unidad="ms",
        mensajes=[(150, 0, 1, "llamada()")], restricciones=[(1, 150, 650, "menos de 500 ms")]).guardar("nombre.svg")
```

- **Posición:** `col` y `fila` son celdas y admiten decimales (`1.5`). `celda` es su tamaño en píxeles. Si un rótulo no cabe, agranda la celda.
- **Opciones de todo nodo:** `est` (estereotipo, sale como «texto»), `tec` (tecnología, entre corchetes), `desc` (descripción), `subrayado`, `cursiva`. En figuras con el nombre fuera, `etq="arriba"` o `"abajo"`.
- **Trazado:** automático, evita figuras y cruces. Fuerza los lados con `lados="aba-izq"` (`arr`, `aba`, `izq`, `der`) solo si el resultado no convence.
- **`m1`, `m2`:** textos junto a cada extremo (multiplicidades, roles, puertos). **`c1`, `c2`:** patas de gallo `1`, `0..1`, `1..*`, `0..*`.
- **Colores:** `blanco`, `gris`, `azul`, `verde`, `ambar`, `rojo`, `morado`, `cian`.
- **Estilos de grupo:** `limite` (guiones), `sistema` (continuo), `paquete`, `estado` (compuesto), `bpmn` (grupo). Un grupo puede contener otros grupos.
- **`norma`:** activa la revisión: `flujo`, `bpmn`, `dfd`, `er`, `c4`, `casos_uso`, `estados`, `actividad`, `clases`. Úsala siempre que exista; comprueba parte de las reglas de la norma, no todas.
- **`libre()`:** para lo que ninguna figura cubra. Las coordenadas son `col*celda[0]`, `fila*celda[1]`.

### Figuras

| Familia | Nombres para `nodo()` |
|---|---|
| Flujo ISO 5807 | `terminador` `proceso` `decision` `datos` `documento` `multidocumento` `subproceso` `preparacion` `entrada_manual` `operacion_manual` `pantalla` `base_datos` `datos_almacenados` `almacen_interno` `bucle_inicio` `bucle_fin` `conector` `conector_pagina` `anotacion` |
| ASME | `asme_operacion` `asme_inspeccion` `asme_transporte` `asme_demora` `asme_almacen` `asme_combinada` |
| BPMN | `evento` `tarea` `compuerta` `objeto_datos` `almacen_datos` `anotacion` |
| UML | `actor` `caso_uso` `clase` `objeto` `interfaz` `paquete` `componente` `nodo` `artefacto` `nota` `estado` `actividad` `inicial` `final` `final_flujo` `historial` `barra` `fusion` `senal_enviar` `senal_recibir` `frontera` `control` `entidad_uml` |
| Datos | `tabla` `er_entidad` `er_relacion` `er_atributo` `dfd_entidad` `dfd_proceso` `dfd_burbuja` `dfd_almacen` |
| C4 | `c4_persona` `c4_sistema` `c4_contenedor` `c4_componente` `c4_bd` `c4_cola` `c4_web` `c4_movil` |
| ArchiMate | `archimate` |
| Decisión y proyecto | `arbol_decision` `arbol_azar` `arbol_resultado` `pert` |
| VSM | `vsm_proceso` `vsm_inventario` `vsm_externo` `vsm_kaizen` `vsm_supermercado` `vsm_kanban` |
| Iconos | `servidor` `nube` `internet` `cortafuegos` `enrutador` `conmutador` `balanceador` `portatil` `movil` `persona` `bd` `cola` `contenedor` `api` `ia` `engranaje` `candado` `correo` `reloj` `edificio` `fabrica` `camion` `carrito` `tarjeta_pago` `grafica` |

Opciones propias de algunas figuras:

| Figura | Opciones |
|---|---|
| `evento` | `clase`: `inicio`, `intermedio`, `fin`. `tipo`: `mensaje`, `temporizador`, `error`, `senal`, `escalamiento`, `compensacion`, `condicional`, `enlace`, `cancelacion`, `multiple`, `terminacion`. `lanza=True` si un intermedio emite. `no_interrumpe=True`. `sobre="id_tarea"` si va en el borde de una tarea |
| `tarea` | `tipo`: `usuario`, `servicio`, `manual`, `script`, `enviar`, `recibir`, `regla`. `marcas`: `subproceso`, `bucle`, `paralela`, `secuencial`, `compensacion`, `adhoc`. `llamada=True` (borde grueso) |
| `compuerta` | `tipo`: `exclusiva`, `paralela`, `inclusiva`, `eventos`, `compleja` |
| `clase` | `atributos=[...]`, `metodos=[...]`, `estereotipo="interface"`, `abstracta=True`, `instancia=True` (objeto: nombre subrayado). Los compartimentos vacíos no se dibujan. Prefijo `/` en un miembro: abstracto; `_`: estático |
| `tabla` | `columnas=[("PK", "id", "uuid"), ("FK", "id_cliente", "uuid"), ("", "fecha", "date")]` |
| `er_entidad`, `er_relacion` | `debil=True` |
| `er_atributo` | `clave=True`, `multivaluado=True`, `derivado=True` |
| `dfd_*` | `num="1.2"` en procesos, `num="D1"` en almacenes |
| `archimate` | `aspecto`: `estructura`, `comportamiento`, `motivacion`. `tipo`: `actor`, `rol`, `proceso`, `funcion`, `servicio`, `evento`, `objeto`, `componente`, `interfaz`, `nodo`, `dispositivo`, `artefacto`, `objetivo`, `requisito` |
| `vsm_proceso` | `operadores="2"`, `datos=["T/C = 39 s", ...]` |
| `historial` | `profundo=True` |
| `pert` | `ip`, `dur`, `fp` (inicio temprano, duración, fin temprano); `it`, `holgura`, `ft` (inicio tardío, holgura, fin tardío) |

### Líneas

| `tipo` | Trazo | Uso |
|---|---|---|
| `flujo` | continuo, punta llena | flujo, secuencia BPMN, transiciones, C4, DFD |
| `linea` / `punteada` | sin puntas | redes, organigramas / unión con notas |
| `asociacion` / `navegable` / `bidireccional` | sin punta / punta abierta / dos puntas | UML |
| `herencia` | continuo, triángulo hueco | de la subclase a la superclase |
| `realizacion` | guiones, triángulo hueco | de la clase a la interfaz |
| `dependencia` | guiones, punta abierta | del que depende al que provee; «include», «extend» |
| `agregacion` / `composicion` | rombo hueco / lleno en el origen | del todo a la parte |
| `mensaje` | guiones, círculo y triángulo hueco | mensaje BPMN entre pools |
| `predeterminado` / `condicional` | barra / rombo en el origen | salidas BPMN |
| `asociacion_datos` | punteado, punta abierta | datos BPMN |
| `er` / `er_no_identificante` | continuo / guiones, con `c1` y `c2` | entidad-relación |
| `asignacion` `servicio` `acceso` `flujo_info` | según ArchiMate | ArchiMate |
| `empuje` / `electronica` | franja gruesa / rayo | VSM (la segunda, con `recta=True`) |
| `doble` | línea doble | participación total en Chen |

## 5. Reglas y ejemplos por norma

Lee solo el archivo que corresponda antes de dibujar. Cada uno trae las reglas y un ejemplo ejecutable de cada tipo principal.

| Si el diagrama es de | Lee |
|---|---|
| Flujo, carriles, ASME, BPMN, VSM, Ishikawa | `references/procesos.md` |
| Cualquier tipo UML | `references/uml.md` |
| Entidad-relación (pata de gallo o Chen), DFD | `references/datos.md` |
| C4, ArchiMate, redes, nube | `references/arquitectura.md` |
| Organigrama, EDT, SIPOC, Gantt, PERT, árbol de decisión, mapas, Sankey | `references/otros.md` |
| Gantt, mapa mental, línea de tiempo y demás tipos en Mermaid; otros formatos | `references/mermaid-y-formatos.md` |
| XML de draw.io escrito a mano, sin motor | `references/drawio-xml.md` |

## 6. Lista de entrega

- [ ] El motor terminó con 0 fallos y cada aviso está resuelto o justificado.
- [ ] Viste el PNG: nada encimado, cortado ni ilegible al tamaño en que se usará.
- [ ] Cada elemento viene del usuario o de sus archivos; los supuestos están declarados.
- [ ] El título indica tipo y alcance, y hay leyenda donde hace falta.
- [ ] Seguiste con el dedo cada camino, incluidas las excepciones, y todos llegan a un final.
- [ ] Una persona ajena al tema entendería la idea principal en medio minuto.

Al entregar, di qué muestra el diagrama en una frase y luego enumera los supuestos y lo que falta por confirmar. No describas figura por figura.
