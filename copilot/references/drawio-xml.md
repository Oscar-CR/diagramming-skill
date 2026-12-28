# XML de draw.io escrito a mano

Úsalo solo si no puedes ejecutar el motor. Entrega el XML completo; nunca lo abrevies con «…». Sigue también las reglas de la norma elegida.

**Límites:** hasta unos 15 elementos; con más, divide en páginas o diagramas. Para secuencia, Gantt, mapa mental, línea de tiempo y Git, recomienda Mermaid.

**Cómo abrirlo (díselo al usuario):** guardar el código como `nombre.drawio` y abrirlo en draw.io, o pegarlo en Extras > Editar diagrama.

## Procedimiento

1. Asigna a cada elemento una columna `c` y una fila `f`, desde 0. Una celda, un elemento. El camino normal ocupa una sola fila o columna; las excepciones van en la contigua.
2. Calcula la posición con el centro de la celda: `x = 120 + 200·c − ancho/2`, `y = 120 + 120·f − alto/2`. Si el elemento mide más de 160 × 80, usa celdas de 280 × 200: `x = 160 + 280·c − ancho/2`, `y = 140 + 200·f − alto/2`.
3. Escribe primero los contenedores, luego los nodos y al final las flechas.
4. Dentro de un contenedor (`parent="id"`), las coordenadas son relativas a su esquina.
5. Toda flecha lleva `source` y `target` con identificadores que existan. No dejes puntas sueltas.
6. Si una flecha regresa o salta elementos, fija por dónde sale y entra, para que rodee: `exitX`, `exitY`, `entryX`, `entryY` (0 a 1). Arriba es `0.5, 0`; abajo, `0.5, 1`; izquierda, `0, 0.5`; derecha, `1, 0.5`. Dos flechas no comparten el mismo lado si se pueden confundir.

## Reglas del XML

- `id` únicos, sin espacios ni acentos. Las celdas `0` y `1` son obligatorias.
- En `value` escribe `&amp;`, `&lt;`, `&gt;` y `&quot;` en lugar de los signos. Salto de línea: `&lt;br&gt;`. Negrita: `&lt;b&gt;texto&lt;/b&gt;`.
- Los nodos llevan `vertex="1"`; las flechas, `edge="1"`. Todo estilo incluye `html=1`; los nodos, también `whiteSpace=wrap`.
- Sin comentarios XML. El título es un texto en `x=40, y=10`.

## Plantilla: flujo

```xml
<mxfile><diagram id="d1" name="Flujo"><mxGraphModel grid="1" gridSize="10" page="0" background="#ffffff"><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="tit" value="Flujo: aprobación de gastos" style="text;html=1;align=left;fontSize=18;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="40" y="10" width="500" height="30" as="geometry"/></mxCell>
<mxCell id="ini" value="Inicio" style="rounded=1;arcSize=50;html=1;whiteSpace=wrap;fillColor=#DCFCE7;strokeColor=#15803D;" vertex="1" parent="1"><mxGeometry x="60" y="100" width="120" height="40" as="geometry"/></mxCell>
<mxCell id="cap" value="Capturar solicitud" style="rounded=0;html=1;whiteSpace=wrap;fillColor=#FFFFFF;strokeColor=#475569;" vertex="1" parent="1"><mxGeometry x="50" y="210" width="140" height="60" as="geometry"/></mxCell>
<mxCell id="dec" value="¿Cumple la política?" style="rhombus;html=1;whiteSpace=wrap;fillColor=#FEF3C7;strokeColor=#B45309;" vertex="1" parent="1"><mxGeometry x="40" y="320" width="160" height="80" as="geometry"/></mxCell>
<mxCell id="cor" value="Corregir solicitud" style="rounded=0;html=1;whiteSpace=wrap;fillColor=#FFFFFF;strokeColor=#475569;" vertex="1" parent="1"><mxGeometry x="250" y="330" width="140" height="60" as="geometry"/></mxCell>
<mxCell id="fin" value="Fin" style="rounded=1;arcSize=50;html=1;whiteSpace=wrap;fillColor=#FEE2E2;strokeColor=#B91C1C;" vertex="1" parent="1"><mxGeometry x="60" y="460" width="120" height="40" as="geometry"/></mxCell>
<mxCell id="e1" style="edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;endFill=1;" edge="1" parent="1" source="ini" target="cap"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e2" style="edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;endFill=1;" edge="1" parent="1" source="cap" target="dec"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e3" value="Sí" style="edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;endFill=1;" edge="1" parent="1" source="dec" target="fin"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e4" value="No" style="edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;endFill=1;" edge="1" parent="1" source="dec" target="cor"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="e5" style="edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;endFill=1;exitX=0.5;exitY=0;entryX=1;entryY=0.5;" edge="1" parent="1" source="cor" target="cap"><mxGeometry relative="1" as="geometry"/></mxCell>
</root></mxGraphModel></diagram></mxfile>
```

## Plantilla: pools y carriles (BPMN)

- El pool y sus carriles son `swimlane;horizontal=0`. El primer carril empieza en `x=30, y=0` del pool; cada uno mide 140 de alto y el ancho del pool menos 30.
- Los nodos van dentro del carril: `x = 110 + 180·c − ancho/2`, `y = 65 − alto/2`. La misma `c` queda alineada en todos los carriles.
- Ancho del pool: `60 + 180 × columnas + 20`. Deja 60 px entre pools.
- Para un flujo con carriles que no sea BPMN, usa el mismo contenedor con las figuras de flujo.

```xml
<mxfile><diagram id="d1" name="BPMN"><mxGraphModel grid="1" gridSize="10" page="0" background="#ffffff"><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="tit" value="BPMN: atención de un pedido" style="text;html=1;align=left;fontSize=18;fontStyle=1;" vertex="1" parent="1"><mxGeometry x="40" y="10" width="500" height="30" as="geometry"/></mxCell>
<mxCell id="cli" value="Cliente" style="swimlane;horizontal=0;startSize=30;html=1;fillColor=#F1F5F9;strokeColor=#475569;" vertex="1" parent="1"><mxGeometry x="40" y="60" width="800" height="70" as="geometry"/></mxCell>
<mxCell id="tda" value="Tienda" style="swimlane;horizontal=0;startSize=30;html=1;fillColor=#F1F5F9;strokeColor=#475569;" vertex="1" parent="1"><mxGeometry x="40" y="190" width="800" height="280" as="geometry"/></mxCell>
<mxCell id="ven" value="Ventas" style="swimlane;horizontal=0;startSize=30;html=1;fillColor=none;strokeColor=#475569;" vertex="1" parent="tda"><mxGeometry x="30" y="0" width="770" height="140" as="geometry"/></mxCell>
<mxCell id="alm" value="Almacén" style="swimlane;horizontal=0;startSize=30;html=1;fillColor=none;strokeColor=#475569;" vertex="1" parent="tda"><mxGeometry x="30" y="140" width="770" height="140" as="geometry"/></mxCell>
<mxCell id="i" value="Pedido recibido" style="shape=mxgraph.bpmn.event;outline=standard;symbol=message;perimeter=ellipsePerimeter;html=1;verticalLabelPosition=bottom;verticalAlign=top;" vertex="1" parent="ven"><mxGeometry x="90" y="45" width="40" height="40" as="geometry"/></mxCell>
<mxCell id="rev" value="Revisar existencias" style="shape=mxgraph.bpmn.task2;rectStyle=rounded;size=10;taskMarker=user;html=1;whiteSpace=wrap;" vertex="1" parent="ven"><mxGeometry x="230" y="35" width="120" height="60" as="geometry"/></mxCell>
<mxCell id="g" value="¿Hay existencias?" style="shape=mxgraph.bpmn.gateway2;outline=none;symbol=none;gwType=exclusive;perimeter=rhombusPerimeter;html=1;verticalLabelPosition=top;verticalAlign=bottom;" vertex="1" parent="ven"><mxGeometry x="445" y="40" width="50" height="50" as="geometry"/></mxCell>
<mxCell id="f1" value="Pedido rechazado" style="shape=mxgraph.bpmn.event;outline=end;symbol=message;perimeter=ellipsePerimeter;html=1;verticalLabelPosition=bottom;verticalAlign=top;" vertex="1" parent="ven"><mxGeometry x="630" y="45" width="40" height="40" as="geometry"/></mxCell>
<mxCell id="env" value="Enviar pedido" style="shape=mxgraph.bpmn.task2;rectStyle=rounded;size=10;taskMarker=manual;html=1;whiteSpace=wrap;" vertex="1" parent="alm"><mxGeometry x="410" y="35" width="120" height="60" as="geometry"/></mxCell>
<mxCell id="f2" value="Pedido enviado" style="shape=mxgraph.bpmn.event;outline=end;symbol=general;perimeter=ellipsePerimeter;html=1;verticalLabelPosition=bottom;verticalAlign=top;" vertex="1" parent="alm"><mxGeometry x="630" y="45" width="40" height="40" as="geometry"/></mxCell>
<mxCell id="s1" style="edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;endFill=1;" edge="1" parent="1" source="i" target="rev"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="s2" style="edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;endFill=1;" edge="1" parent="1" source="rev" target="g"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="s3" value="No" style="edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;endFill=1;" edge="1" parent="1" source="g" target="f1"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="s4" value="Sí" style="edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;endFill=1;" edge="1" parent="1" source="g" target="env"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="s5" style="edgeStyle=orthogonalEdgeStyle;html=1;endArrow=block;endFill=1;" edge="1" parent="1" source="env" target="f2"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="m1" value="Pedido" style="html=1;dashed=1;startArrow=oval;startFill=0;endArrow=block;endFill=0;exitX=0.175;exitY=1;entryX=0.5;entryY=0;" edge="1" parent="1" source="cli" target="i"><mxGeometry relative="1" as="geometry"/></mxCell>
<mxCell id="m2" value="Aviso" style="html=1;dashed=1;startArrow=oval;startFill=0;endArrow=block;endFill=0;exitX=0.5;exitY=0;entryX=0.85;entryY=1;" edge="1" parent="1" source="f1" target="cli"><mxGeometry relative="1" as="geometry"/></mxCell>
</root></mxGraphModel></diagram></mxfile>
```

Las flechas de mensaje son verticales: `exitX` o `entryX` del pool = (posición horizontal del nodo − `x` del pool) ÷ ancho del pool.

## Plantilla: tabla o clase

Contenedor con una fila por atributo. Alto total = 30 + 26 × filas; cada fila va en `y = 30 + 26 × n`. En clases, separa atributos y operaciones con una fila de estilo `line;html=1;strokeColor=#475569;` y 8 de alto. Las flechas se unen al contenedor, no a las filas.

```xml
<mxfile><diagram id="d1" name="ER"><mxGraphModel grid="1" gridSize="10" page="0" background="#ffffff"><root>
<mxCell id="0"/><mxCell id="1" parent="0"/>
<mxCell id="cli" value="cliente" style="swimlane;childLayout=stackLayout;horizontal=1;startSize=30;horizontalStack=0;resizeParent=1;collapsible=0;html=1;fillColor=#E0EDFF;strokeColor=#2563EB;" vertex="1" parent="1"><mxGeometry x="70" y="99" width="180" height="82" as="geometry"/></mxCell>
<mxCell id="cli1" value="PK  id_cliente: uuid" style="text;html=1;align=left;verticalAlign=middle;spacingLeft=6;fontStyle=4;" vertex="1" parent="cli"><mxGeometry y="30" width="180" height="26" as="geometry"/></mxCell>
<mxCell id="cli2" value="UK  correo: varchar" style="text;html=1;align=left;verticalAlign=middle;spacingLeft=6;" vertex="1" parent="cli"><mxGeometry y="56" width="180" height="26" as="geometry"/></mxCell>
<mxCell id="ped" value="pedido" style="swimlane;childLayout=stackLayout;horizontal=1;startSize=30;horizontalStack=0;resizeParent=1;collapsible=0;html=1;fillColor=#E0EDFF;strokeColor=#2563EB;" vertex="1" parent="1"><mxGeometry x="350" y="99" width="180" height="82" as="geometry"/></mxCell>
<mxCell id="ped1" value="PK  id_pedido: uuid" style="text;html=1;align=left;verticalAlign=middle;spacingLeft=6;fontStyle=4;" vertex="1" parent="ped"><mxGeometry y="30" width="180" height="26" as="geometry"/></mxCell>
<mxCell id="ped2" value="FK  id_cliente: uuid" style="text;html=1;align=left;verticalAlign=middle;spacingLeft=6;" vertex="1" parent="ped"><mxGeometry y="56" width="180" height="26" as="geometry"/></mxCell>
<mxCell id="r1" value="realiza" style="edgeStyle=orthogonalEdgeStyle;html=1;dashed=1;startArrow=ERmandOne;startSize=12;endArrow=ERzeroToMany;endSize=12;" edge="1" parent="1" source="cli" target="ped"><mxGeometry relative="1" as="geometry"/></mxCell>
</root></mxGraphModel></diagram></mxfile>
```

## Estilos de figuras

Añade a cada uno `html=1;whiteSpace=wrap;` y los colores `fillColor` y `strokeColor` de esta lista (relleno / trazo): blanco `#FFFFFF` / `#475569`, gris `#F1F5F9` / `#64748B`, azul `#E0EDFF` / `#2563EB`, verde `#DCFCE7` / `#15803D`, ámbar `#FEF3C7` / `#B45309`, rojo `#FEE2E2` / `#B91C1C`, morado `#EDE9FE` / `#6D28D9`, cian `#CFFAFE` / `#0E7490`.

| Figura | Estilo | Tamaño |
|---|---|---|
| Inicio o fin | `rounded=1;arcSize=50;` | 120×40 |
| Proceso | `rounded=0;` | 140×60 |
| Decisión | `rhombus;` | 160×80 |
| Entrada o salida | `shape=parallelogram;perimeter=parallelogramPerimeter;fixedSize=1;` | 140×60 |
| Documento | `shape=document;boundedLbl=1;` | 140×70 |
| Subproceso | `shape=process;backgroundOutline=1;` | 140×60 |
| Base de datos | `shape=cylinder3;boundedLbl=1;backgroundOutline=1;size=12;` | 140×80 |
| BPMN evento | `shape=mxgraph.bpmn.event;perimeter=ellipsePerimeter;verticalLabelPosition=bottom;verticalAlign=top;outline=standard;symbol=general;` | 40×40 |
| BPMN tarea | `shape=mxgraph.bpmn.task2;rectStyle=rounded;size=10;taskMarker=user;` | 120×60 |
| BPMN compuerta | `shape=mxgraph.bpmn.gateway2;perimeter=rhombusPerimeter;verticalLabelPosition=top;verticalAlign=bottom;outline=none;symbol=none;gwType=exclusive;` | 50×50 |
| Actor | `shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;` | 30×60 |
| Caso de uso o atributo de Chen | `ellipse;` | 150×60 |
| Relación de Chen | `rhombus;` | 130×70 |
| Estado, actividad o proceso DFD | `rounded=1;arcSize=20;` | 140×60 |
| Inicial UML | `ellipse;fillColor=#1F2937;` | 24×24 |
| Final UML | `shape=endState;fillColor=#1F2937;` | 28×28 |
| Barra UML | `rounded=0;fillColor=#1F2937;` | 160×6 |
| Almacén DFD | `shape=partialRectangle;right=0;` | 150×40 |
| Componente | `shape=module;jettyWidth=12;jettyHeight=8;` | 150×70 |
| Nodo de despliegue | `shape=cube;size=10;boundedLbl=1;` | 160×80 |
| Paquete | `shape=folder;tabWidth=60;tabHeight=16;tabPosition=left;` | 150×80 |
| Nota | `shape=note;size=14;align=left;spacingLeft=6;` | 150×60 |
| Elemento C4 | `rounded=1;arcSize=8;` | 200×100 |
| Inventario VSM | `triangle;direction=north;verticalLabelPosition=bottom;verticalAlign=top;` | 60×50 |
| Nube o internet | `ellipse;shape=cloud;` | 130×80 |
| Límite o zona | `rounded=0;dashed=1;fillColor=none;verticalAlign=top;align=left;spacingLeft=8;` | 30 px más que su contenido |

El inicial, el final y la barra de UML llevan `value=""`.

Valores en BPMN:

- `outline`: `standard` inicio, `catching` intermedio que recibe, `throwing` intermedio que emite, `end` fin. En el borde de una tarea: `boundInt` si la interrumpe, `boundNonint` si no.
- `symbol`: `general`, `message`, `timer`, `error`, `signal`, `terminate`.
- `taskMarker`: `user`, `service`, `manual`, `send`, `receive`, `script`, `businessRule`, `abstract`.
- `gwType`: `exclusive`, `parallel`. Inclusiva: `outline=end;symbol=general;` sin `gwType`.

En C4, el texto lleva nombre en negrita, tipo y tecnología entre corchetes, y descripción: `&lt;b&gt;API&lt;/b&gt;&lt;br&gt;[Contenedor: Node.js]&lt;br&gt;Reglas de agenda`.

## Estilos de líneas

Empieza con `edgeStyle=orthogonalEdgeStyle;html=1;` y añade:

| Línea | Estilo |
|---|---|
| Flujo, secuencia BPMN, C4, DFD | `endArrow=block;endFill=1;` |
| Mensaje BPMN | `dashed=1;startArrow=oval;startFill=0;endArrow=block;endFill=0;` |
| Asociación, red, organigrama | `endArrow=none;` |
| Dependencia, «include», «extend» | `dashed=1;endArrow=open;` |
| Herencia | `endArrow=block;endFill=0;endSize=14;` |
| Realización | `dashed=1;endArrow=block;endFill=0;endSize=14;` |
| Agregación (`source` es el todo) | `startArrow=diamondThin;startFill=0;startSize=14;endArrow=none;` |
| Composición (`source` es el todo) | `startArrow=diamondThin;startFill=1;startSize=14;endArrow=none;` |
| Entidad-relación | `startArrow` y `endArrow`: `ERmandOne` uno, `ERzeroToOne` cero o uno, `ERoneToMany` uno o más, `ERzeroToMany` cero o más; con `startSize=12;endSize=12;` |

En casos de uso y Chen, quita `edgeStyle` para que las líneas sean rectas. La multiplicidad de clases va en una celda de texto hija de la flecha:

`<mxCell id="t1" value="0..*" style="edgeLabel;html=1;align=center;verticalAlign=middle;" vertex="1" connectable="0" parent="ID_FLECHA"><mxGeometry x="0.7" relative="1" as="geometry"><mxPoint x="0" y="-14" as="offset"/></mxGeometry></mxCell>`

En ella, `x` va de -1 (origen) a 1 (destino). El `mxPoint` separa el texto de la línea: usa `y="-14"` si la línea es horizontal y `x="16" y="0"` si es vertical.

## Revisión antes de entregar

- Cada `<mxCell>` está cerrado y las comillas y los signos `&` y `<` están escapados.
- Todo `source`, `target` y `parent` existe.
- Dos nodos no comparten celda y ningún nodo sale de su carril.
- Ninguna flecha recta pasa por encima de un nodo intermedio.
- Avisa que calculaste las posiciones sin ver el dibujo y que quizá haya que acomodar alguna línea.
