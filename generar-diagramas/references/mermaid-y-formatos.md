# Mermaid y otros formatos

Usa Mermaid para texto que se muestra solo en GitHub, GitLab o wikis. Los tipos nuevos (`swimlane-beta`, `usecase-beta`, `ishikawa-beta`, `architecture-beta`) dependen de la versión instalada en el destino: si no la conoces, evítalos.

- Pon entre comillas los textos con paréntesis, signos o acentos dudosos: `a["Validar (paso 1)"]`.
- No uses `end` en minúsculas como identificador de un nodo de flujo: rompe el diagrama.
- Antepón esta cabecera a cada diagrama para que use los mismos colores que el motor (el tema por defecto mezcla tonos saturados y texto poco legible). Conserva las variables que el tipo necesite:

```yaml
---
config:
  theme: base
  themeVariables:
    fontFamily: Arial
    primaryColor: "#E0EDFF"
    primaryBorderColor: "#2563EB"
    primaryTextColor: "#1F2937"
    lineColor: "#475569"
    cScale0: "#E0EDFF"
    cScale1: "#DCFCE7"
    cScale2: "#FEF3C7"
    cScale3: "#EDE9FE"
    cScale4: "#CFFAFE"
    cScaleLabel0: "#1F2937"
    cScaleLabel1: "#1F2937"
    cScaleLabel2: "#1F2937"
    cScaleLabel3: "#1F2937"
    cScaleLabel4: "#1F2937"
    git0: "#2563EB"
    git1: "#15803D"
    git2: "#B45309"
    gitBranchLabel0: "#FFFFFF"
    gitBranchLabel1: "#FFFFFF"
    critBkgColor: "#FEE2E2"
    critBorderColor: "#B91C1C"
    taskTextColor: "#1F2937"
    sectionBkgColor: "#F1F5F9"
    altSectionBkgColor: "#FFFFFF"
---
```

- Para comprobar y exportar: `npx -y @mermaid-js/mermaid-cli -i d.mmd -o d.svg`. Descarga el paquete, así que pide permiso si el entorno lo requiere. Si no lo compruebas, dilo.

**Flujo**

```mermaid
flowchart TD
  ini([Inicio]) --> cap[/Capturar datos/]
  cap --> val{"¿Datos válidos?"}
  val -->|Sí| gua[(Guardar)]
  val -->|No| cap
  gua --> fin([Fin])
```

**Secuencia**

```mermaid
sequenceDiagram
  autonumber
  actor U as Usuario
  participant A as API
  U->>+A: autenticar(correo, clave)
  alt clave válida
    A-->>U: token
  else clave inválida
    A-->>U: error 401
  end
  deactivate A
```

**Clases**

```mermaid
classDiagram
  direction LR
  class Pedido {
    -String folio
    +total() Money
  }
  class Linea
  Pedido "1" *-- "1..*" Linea : contiene
  PagoTarjeta --|> Pago
```

**Estados**

```mermaid
stateDiagram-v2
  [*] --> Creado
  Creado --> Pagado : pagar [monto correcto] / emitir recibo
  Pagado --> [*]
```

**Entidad-relación**

```mermaid
erDiagram
  CLIENTE ||--o{ PEDIDO : realiza
  PEDIDO ||--|{ DETALLE : contiene
  CLIENTE {
    uuid id PK
    string correo UK
  }
```

**Gantt**

```mermaid
gantt
  title Plan de lanzamiento
  dateFormat YYYY-MM-DD
  axisFormat %d/%m
  section Diseño
  Prototipo :done, a1, 2027-01-04, 10d
  section Desarrollo
  API :crit, a2, after a1, 15d
  Lanzamiento :milestone, m1, after a2, 0d
```

**Mapa mental**

```mermaid
mindmap
  root((Producto))
    Usuarios
      Clientes
      Operadores
    Riesgos
      Costo
```

**Línea de tiempo**

```mermaid
timeline
  title Historia del proyecto
  2025 : Idea : Prototipo
  2026 : Primera versión
```

**Git**

```mermaid
gitGraph
  commit id: "inicio"
  branch desarrollo
  commit id: "función"
  checkout main
  merge desarrollo tag: "v1.0"
```

**Sankey**

```mermaid
sankey-beta

Ventas,Costo,60
Ventas,Margen,40
```

**Matriz 2×2**

```mermaid
quadrantChart
  title Prioridad de iniciativas
  x-axis Poco esfuerzo --> Mucho esfuerzo
  y-axis Poco impacto --> Mucho impacto
  quadrant-1 Planear
  quadrant-2 Hacer ya
  quadrant-3 Si sobra tiempo
  quadrant-4 Evitar
  Buscador: [0.3, 0.8]
```

**Mapa de experiencia**

```mermaid
journey
  title Compra en línea
  section Buscar
    Encontrar producto: 4: Cliente
  section Pagar
    Capturar tarjeta: 2: Cliente
```

**Requisitos**

```mermaid
requirementDiagram
  requirement acceso {
    id: R1
    text: "Autenticar en menos de 2 s"
    risk: high
    verifymethod: test
  }
  element api {
    type: "servicio"
  }
  api - satisfies -> acceso
```

**Otros formatos, si el usuario los pide:**
- **PlantUML:** para equipos que ya lo usan. No envíes contenido de la organización a servidores públicos de PlantUML, Kroki ni similares: usa una instalación local.
- **BPMN editable (Camunda, bpmn.io, Bizagi):** entrega un `.bpmn` con XML de BPMN 2.0, incluida la sección `BPMNDI` con coordenadas; sin ella las herramientas no lo muestran. El SVG no es ejecutable.
- **draw.io (diagrams.net):** `guardar("nombre.svg", drawio=True)` crea además un `.drawio` editable. Sirve para cualquier diagrama hecho con el motor, no para los de Mermaid.
- **Visio, Figma, PowerPoint:** aceptan el SVG como imagen o grupo de formas, no como diagrama con conectores vivos. Avísalo.
