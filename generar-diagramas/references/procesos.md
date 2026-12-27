# Procesos y mejora

Contenido: reglas de Flujo (ISO 5807) · reglas de Cursograma ASME · reglas de BPMN 2.0 · reglas de VSM · reglas de Ishikawa · ejemplos.

## Flujo (ISO 5807)

- Un solo inicio y al menos un fin, con `terminador`. Toda figura se alcanza desde el inicio y conduce a un fin.
- Cada proceso tiene una sola salida. Solo las decisiones se bifurcan.
- Cada decisión tiene dos o más salidas, todas rotuladas («Sí», «No» o el valor).
- El sentido normal es de arriba abajo y de izquierda a derecha. Pon punta de flecha en todas las líneas.
- Todo ciclo necesita una condición de salida.
- `conector` une partes de la misma página y `conector_pagina` partes de páginas distintas (este es de uso común, no de la ISO). Se usan en pares con la misma letra.
- `subproceso` indica que el detalle está en otro diagrama: di en cuál.
- Uso de las figuras: `datos` es entrada o salida sin especificar medio; `documento`, algo legible en papel o archivo; `entrada_manual`, captura por teclado; `operacion_manual`, trabajo hecho a mano; `preparacion`, valores iniciales o ajustes.
- **Con carriles:** cada paso va en el carril de quien lo ejecuta y la decisión en el de quien decide. Un carril es un rol o un área, no una persona ni una fase.

## Cursograma ASME

- Operación (círculo) transforma; inspección (cuadro) verifica; transporte (flecha) mueve; demora (D) espera sin querer; almacenamiento (triángulo invertido) guarda con control; combinada (círculo en cuadro) opera e inspecciona a la vez.
- Se sigue a **una** persona, material o documento de principio a fin. No mezcles sujetos.
- Va en vertical, numerado por tipo de actividad: el símbolo en la columna 0 y su descripción en la columna 1, con `anotacion`. Anota la distancia en los transportes y el tiempo en todas las actividades.
- Termina con un resumen: cantidad, tiempo y distancia por tipo. Solo operación suele agregar valor.

## BPMN 2.0

- **Pool** es un participante (organización o proceso). **Carril** es un rol dentro de él. Un participante cuyo proceso no conoces se dibuja como pool vacío (caja negra).
- El **flujo de secuencia** nunca sale de su pool ni atraviesa el borde de un subproceso; sí puede cruzar carriles.
- El **flujo de mensaje** solo une pools distintos. Se conecta a tareas, a eventos de mensaje o al borde del pool, nunca a compuertas.
- **Eventos:** inicio con borde fino, intermedio con borde doble, fin con borde grueso. Icono hueco si recibe, lleno si emite. El inicio no tiene entradas de secuencia y el fin no tiene salidas. Usa ambos siempre y nombra los fines por su resultado («Pedido rechazado»).
- **Eventos de borde:** van sobre el borde de la tarea, sin entradas y con una salida. Borde discontinuo si no interrumpen la tarea. Ejemplo: el temporizador que dispara un recordatorio.
- **Compuertas:**
  - Exclusiva (X): sale un solo camino. Rótulo en forma de pregunta y condición en cada salida.
  - Inclusiva (O): salen uno o varios. Condición en cada salida.
  - Paralela (+): salen todos. Sin condiciones. Lo que se abre con + se une con +.
  - De eventos: gana el primer evento que ocurra. Sus salidas van a eventos intermedios que reciben o a tareas de recibir, sin condiciones.
- Las compuertas no toman decisiones: la decisión se toma en la tarea anterior.
- No unas con (+) caminos que salieron de una (X): el proceso se quedaría esperando para siempre.
- No uses una compuerta para unir y dividir a la vez.
- Marca una salida como `predeterminado` si las condiciones podrían no cumplirse ninguna.
- Tareas con verbo y objeto, de 3 a 5 palabras. `objeto_datos` se une con `asociacion_datos` y no altera el flujo.
- Para eventos de borde, coloca el nodo con decimales sobre el borde de la tarea y pasa `sobre="id_tarea"`.

## VSM

- Cliente arriba a la derecha, proveedor arriba a la izquierda, control de producción arriba al centro, procesos abajo de izquierda a derecha y escalera de tiempos al pie.
- Información de derecha a izquierda; material de izquierda a derecha. Flecha simple si la información es manual, rayo si es electrónica.
- Cada proceso lleva operadores y caja de datos: T/C (ciclo), T/CP (cambio de producto), disponibilidad, tamaño de lote.
- Inventario entre procesos: cantidad y días. Días = piezas ÷ demanda diaria.
- Escalera: la espera arriba, el valor agregado abajo. Al final, el plazo total y el valor agregado total. Verifica las sumas.
- Takt = tiempo disponible ÷ demanda. Un T/C mayor que el takt señala un cuello de botella.
- Los símbolos no están normalizados por completo: incluye leyenda si el lector no es de Lean. Haz mapas separados para el estado actual y el futuro.

## Ishikawa

- El efecto va a la derecha, específico y medible («35 % de entregas fuera de plazo»), sin incluir causas ni soluciones.
- Categorías: 6M (método, máquina, mano de obra, material, medición, medio ambiente) en producción. En servicios: personas, procesos, políticas, entorno.
- Desciende preguntando «¿por qué?». Las causas son hipótesis hasta comprobarlas con datos: dilo al entregar y no inventes causas como si fueran hechos.

## Ejemplos

Se ejecutan junto a `diagramas.py`.

### Flujo

```python
from diagramas import *
d = Diagrama("Flujo: aprobación de gastos", "ISO 5807 · versión 1.0", norma="flujo")
d.nodo("ini", "terminador", 0, 0, "Inicio", "verde")
d.nodo("cap", "entrada_manual", 0, 1, "Capturar solicitud")
d.nodo("pol", "decision", 0, 2, "¿Cumple la política?", "ambar")
d.nodo("cor", "proceso", 1, 2, "Corregir solicitud")
d.nodo("mon", "decision", 0, 3, "¿Supera $10,000?", "ambar")
d.nodo("dir", "subproceso", 1, 3, "Autorización de dirección")
d.nodo("pag", "proceso", 0, 4, "Programar pago")
d.nodo("comp", "documento", 0, 5, "Comprobante")
d.nodo("fin", "terminador", 0, 6, "Fin", "rojo")
for a, b, t in [("ini","cap",""),("cap","pol",""),("pol","mon","Sí"),("pol","cor","No"),("cor","cap",""),("mon","dir","Sí"),("mon","pag","No"),("dir","pag",""),("pag","comp",""),("comp","fin","")]:
    d.flecha(a, b, t)
d.guardar("flujo.svg")
```

### Cursograma ASME

```python
from diagramas import *
d = Diagrama("Cursograma: recepción de material", "ASME · sujeto: tarima", celda=(230, 95)); previo = None
for i, (k, t) in enumerate([("transporte", "1 · Llevar al andén (20 m, 2 min)"), ("demora", "1 · Esperar turno (15 min)"), ("inspeccion", "1 · Revisar daños (4 min)"), ("operacion", "1 · Etiquetar (1 min)"), ("almacen", "1 · Guardar en rack")]):
    d.nodo(k, "asme_" + k, 0, i); d.nodo("t" + k, "anotacion", 1, i, t, w=240)
    if previo: d.flecha(previo, k, tipo="linea")
    previo = k
d.guardar("asme.svg")
```

### BPMN con dos pools, carriles y mensajes

```python
from diagramas import *
d = Diagrama("Atención de un pedido", "BPMN 2.0 · nivel descriptivo", norma="bpmn", celda=(180, 130))
d.pool("cli", "Cliente", 0, 6, 0)
d.pool("emp", "Tienda", 0, 6, 1.4, [("Ventas", 1), ("Almacén", 2)])
d.nodo("i", "evento", 0, 1.4, "Pedido recibido", clase="inicio", tipo="mensaje")
d.nodo("rev", "tarea", 1, 1.4, "Revisar existencias", tipo="servicio")
d.nodo("g", "compuerta", 2, 1.4, "¿Hay existencias?", tipo="exclusiva")
d.nodo("rec", "tarea", 3, 1.4, "Avisar rechazo", tipo="enviar")
d.nodo("f1", "evento", 4, 1.4, "Pedido rechazado", clase="fin")
d.nodo("p1", "compuerta", 2, 2.4, tipo="paralela", etq="abajo")
d.nodo("emb", "tarea", 3, 2.4, "Empacar", tipo="manual")
d.nodo("fac", "tarea", 3, 3.4, "Emitir factura", tipo="usuario")
d.nodo("p2", "compuerta", 4, 2.4, tipo="paralela")
d.nodo("env", "tarea", 5, 2.4, "Enviar paquete", tipo="enviar")
d.nodo("f2", "evento", 6, 2.4, "Pedido enviado", clase="fin")
for a, b, t in [("i","rev",""),("rev","g",""),("g","rec","No"),("rec","f1",""),("g","p1","Sí"),("p1","emb",""),("p1","fac",""),("emb","p2",""),("fac","p2",""),("p2","env",""),("env","f2","")]:
    d.flecha(a, b, t)
d.flecha("cli", "i", "Pedido", "mensaje"); d.flecha("rec", "cli", "Aviso", "mensaje"); d.flecha("env", "cli", "Paquete", "mensaje")
d.guardar("bpmn.svg")
```

### VSM con escalera de tiempos

```python
from diagramas import *
d = Diagrama("VSM actual: línea de ensamble", "Demanda: 460 piezas por día", celda=(170, 150))
d.nodo("prov", "vsm_externo", 0, 0, "Proveedor"); d.nodo("pcp", "proceso", 2.5, 0, "Control de producción"); d.nodo("cli", "vsm_externo", 5, 0, "Cliente")
d.nodo("i1", "vsm_inventario", 0, 1.5, "1,200 pzas\n2.6 días"); d.nodo("a", "vsm_proceso", 1, 1.5, "Corte", operadores="1", datos=["T/C = 39 s", "T/CP = 60 min", "Disp. = 85 %"])
d.nodo("i2", "vsm_inventario", 2.5, 1.5, "920 pzas\n2 días", ); d.nodo("b", "vsm_proceso", 4, 1.5, "Ensamble", operadores="2", datos=["T/C = 62 s", "T/CP = 0", "Disp. = 100 %"]); d.nodo("i3", "vsm_inventario", 5, 1.5, "460 pzas\n1 día")
d.nodo("k", "vsm_kaizen", 4, .72, "Reducir T/C", "ambar", w=140, h=70)
d.flecha("cli","pcp","pedidos","electronica", recta=True); d.flecha("pcp","prov","pronóstico","electronica", recta=True)
d.flecha("prov","i1","semanal"); d.flecha("i1","a",tipo="empuje"); d.flecha("a","i2",tipo="empuje"); d.flecha("i2","b",tipo="empuje"); d.flecha("b","i3",tipo="empuje"); d.flecha("i3","cli","diario")
d.linea_tiempo(2.35, [(-.3,.5,"2.6 días","espera"),(.5,1.5,"39 s","valor"),(1.5,3.4,"2 días","espera"),(3.4,4.5,"62 s","valor"),(4.5,5.4,"1 día","espera")], "Plazo de entrega: 5.6 días · Valor agregado: 101 s")
d.guardar("vsm.svg")
```

### Ishikawa

```python
from diagramas import *
Ishikawa("Causas de entregas tardías", "35 % de entregas fuera de plazo", {"Método":["Rutas sin planear",("Sin prioridad",["No hay criterio"])],"Máquina":["Camiones averiados"],"Mano de obra":["Falta de choferes","Capacitación escasa"],"Material":["Empaque insuficiente"],"Medición":["GPS sin calibrar"],"Medio ambiente":["Lluvias","Tráfico"]}, "Método 6M").guardar("ishi.svg")
```
