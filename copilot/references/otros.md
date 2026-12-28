# Otros diagramas

Contenido: reglas de Otros · ejemplos.

## Otros

- **Organigrama:** puestos y no solo nombres; un jefe directo por puesto; línea continua para mando y `punteada` para relación funcional; mismo rango, misma fila.
- **EDT/WBS:** entregables en sustantivo, no actividades. Los hijos suman el 100 % del padre. Códigos 1, 1.1, 1.1.1.
- **SIPOC:** cinco columnas (proveedores, entradas, proceso, salidas, clientes), con el proceso en 5 a 7 pasos.
- **Gantt:** cada tarea con duración, dependencia y responsable; hitos con duración cero; ruta crítica marcada.
- **PERT/CPM:** cada actividad con inicio y fin tempranos, tardíos, y holgura. Sin ciclos. Holgura cero es ruta crítica: márcala en rojo. Añade una caja `pert` de muestra con el significado de cada casilla.
- **Árbol de decisión:** cuadro (`arbol_decision`) para lo que se elige, círculo (`arbol_azar`) para lo que ocurre, triángulo (`arbol_resultado`) para el resultado. Únelos con `linea` y `recta=True`. Las probabilidades que salen de cada círculo suman 1. El valor esperado se calcula de derecha a izquierda.
- **Mapa conceptual:** cada par concepto–enlace–concepto se lee como una oración. **Mapa mental:** una idea central, ramas de una a tres palabras.
- **Sankey:** misma unidad en todo; lo que entra en un nodo es igual a lo que sale.

## Ejemplos

Se ejecutan junto a `diagramas.py`.

### Organigrama

```python
from diagramas import *
d=Diagrama("Organigrama","2027",celda=(200,120))
for i,(k,c,f,t) in enumerate([("dg",1,0,"Dirección general"),("op",0,1,"Operaciones"),("fi",1,1,"Finanzas"),("ti",2,1,"Tecnología"),("so",1.6,2,"Soporte"),("de",2.6,2,"Desarrollo")]): d.nodo(k,"proceso",c,f,t)
for a,b in [("dg","op"),("dg","fi"),("dg","ti"),("ti","so"),("ti","de")]: d.flecha(a,b,tipo="linea",lados="aba-arr")
d.guardar("x_org.svg")
```
