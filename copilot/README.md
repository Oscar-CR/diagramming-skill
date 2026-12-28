# Skill generar-diagramas

Skill para que Copilot cree diagramas editables en draw.io. Son solo archivos Markdown.

| Archivo | Contenido |
|---|---|
| `SKILL.md` | Nombre, descripción e instrucciones de la skill |
| `references/procesos.md` | Flujo, carriles, ASME, BPMN, VSM, Ishikawa |
| `references/uml.md` | Tipos UML |
| `references/datos.md` | Entidad-relación, Chen, DFD |
| `references/arquitectura.md` | C4, ArchiMate, redes |
| `references/otros.md` | Organigrama, SIPOC, PERT, árbol de decisión |
| `references/mermaid-y-formatos.md` | Gantt, mapa mental y otros en Mermaid |
| `references/drawio-xml.md` | Cómo escribir el XML de draw.io sin el motor |
| `references/motor-1.md` a `motor-9.md` | Motor de Python que dibuja, dividido en 9 partes |

## Instrucciones para Copilot al crear la skill

1. Lee `SKILL.md` completo y crea una skill con su mismo nombre y descripción.
2. Usa el texto de `SKILL.md`, después del encabezado YAML, como instrucciones. No lo resumas ni lo reescribas.
3. Incluye los archivos de `references/` con el mismo nombre y contenido.
4. Las 9 partes del motor (`references/motor-1.md` a `references/motor-9.md`) son obligatorias. Cópialas de una en una, completas y carácter por carácter: no corrijas, resumas, traduzcas ni reformatees el código. No las unas.
5. Si puedes ejecutar Python, comprueba el motor con el comando de la sección 4 de `SKILL.md`. Debe responder `motor listo`. Si indica partes alteradas o faltantes, vuelve a copiar solo esas.
6. Al terminar, indica qué archivos incluiste, cuáles no y el resultado de la comprobación.
