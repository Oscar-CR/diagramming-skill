# Motor, parte 5 de 9

Código para copiar sin cambios. No se ejecuta por separado: lo une el comando de la sección 4 de `SKILL.md`.

<!-- MOTOR 5/9 03cecf7cf296b2cd -->
```python
            for i, (t, z, v, m) in enumerate(((e["m1"], p[0], u1, marcas1), (e["m2"], p[-1], u2, marcas2))):
                if t:
                    mejor = None; w = ancho(t, 12)
                    for av in (28 if any(m) else 14, 40, 54):
                        for sg in (1, -1):
                            x, y = (z[0]+v[0]*(av-10)+v[0]*w/2, z[1]+v[1]*av+sg*11) if abs(v[0]) > .5 else (z[0]+sg*(w/2+6), z[1]+v[1]*av)
                            r = (x-w/2, y-7, x+w/2, y+7); c = av + (sg < 0)*2 + sum(500 for o in ocup if choca(r, o, 1)) + sum(300 for f in s.a if f["p"] for a, b in zip(f["p"], f["p"][1:]) if seg_rect(a, b, r))
                            if mejor is None or c < mejor[0]: mejor = (c, r, x, y)
                    ocup.append(mejor[1]); s.cajas.append(mejor[1]); rot += T(mejor[2], mejor[3]+4, t, 12); e["mp"][i] = (t, mejor[2], mejor[3])
        for e in s.a:  # reservar el espacio de las puntas de flecha
            for (px, py), (qx, qy), m in ((e["p"][0], e["p"][1], e["c1"] or TIPOS[e["k"]][1]), (e["p"][-1], e["p"][-2], e["c2"] or TIPOS[e["k"]][2])):
                l = math.hypot(qx-px, qy-py) or 1; k = 27 if m in CARD else 21 if "rombo" in m else 15; ex, ey = px+(qx-px)/l*k, py+(qy-py)/l*k
                kx, ky = ((2, 9) if abs(ex-px) > abs(ey-py) else (9, 2)) if m in CARD else (4, 4)
                if m: ocup.append((min(px, ex)-kx, min(py, ey)-ky, max(px, ex)+kx, max(py, ey)+ky))
        for e in s.a:
            if e["t"]: rot = s._rotulo(e, ocup) + rot
        for n in s.n.values():
            f, c = COLORES[n["color"]]; s.cajas.append(n["r"]); cy = n["ty"] - sum(q*1.28 for _, q, _ in n["lin"])/2; tx = ""
            for t, q, b in n["lin"]:
                cy += q*1.28; ex = 'text-decoration="underline"' if (n["o"].get("subrayado") or n["o"].get("clave")) and q == 13 else 'font-style="italic"' if n["o"].get("cursiva") else ""
                izq = n["f"] == "anotacion"; tx += T(n["x"] - n["w"]/2 + 10 if izq else n["tx"], cy - q*.3, t, q, "start" if izq else "middle", bool(b), ex) if t else ""
            s.capas.append(f'<g fill="{f}" stroke="{c}" stroke-width="1.6" stroke-linejoin="round">' + en(n["x"], n["y"], n["dib"](n["w"], n["h"], n["o"])).replace("@S", c).replace("@F", f) + tx + "</g>")
        for v, caja in s.lib: s.capas.append(v); s.cajas.append(caja)
        s.capas += [puntas, rot]; s._geometria(); s._reglas()
    # --- revisión ---
    def _geometria(s):
        ns = list(s.n.values()); F_ = s.fallos.append
        for i, a in enumerate(ns):
            for b in ns[i+1:]:
                if choca(a["r"], b["r"]) and not (a["o"].get("sobre") == b["id"] or b["o"].get("sobre") == a["id"]): F_(f"se enciman {a['id']} y {b['id']}")
        for e in s.a:
            segs = list(zip(e["p"], e["p"][1:]))
            for n in ns:
                if n["id"] not in (e["a"], e["b"]) and any(seg_rect(p, q, n["r"], 2) for p, q in segs): F_(f"la línea {e['a']}->{e['b']} atraviesa {n['id']}")
        cr = sum(cruzan(p, q, a, b) for i, e in enumerate(s.a) for f in s.a[i+1:] for p, q in zip(e["p"], e["p"][1:]) for a, b in zip(f["p"], f["p"][1:]))
        if cr: s.avisos.append(f"{cr} cruce(s) de líneas: reordena nodos si se puede")
        for i, e in enumerate(s.a):
            for f in s.a[i+1:]:
                if not (e["b"] == f["b"] or e["a"] == f["a"]) and any(solapan(p, q, a, b) for p, q in zip(e["p"], e["p"][1:]) for a, b in zip(f["p"], f["p"][1:])): F_(f"se enciman las líneas {e['a']}->{e['b']} y {f['a']}->{f['b']}")
        for i, e in enumerate(s.a):
            for f in s.a[i+1:]:
                if not e["recta"] and not f["recta"] and e["a"] != f["a"] and e["b"] != f["b"] and (s._toca(e["p"], f["p"]) or s._toca(f["p"], e["p"])): s.avisos.append(f"{e['a']}->{e['b']} y {f['a']}->{f['b']} se tocan y pueden leerse como una sola línea")
            if e["k"] == "acceso" and s.n.get(e["a"], {}).get("f") == "archimate" and s.n[e["a"]]["o"].get("aspecto") != "comportamiento": F_(f"en ArchiMate el acceso sale de un comportamiento, no de {e['a']}")
        for g in s.g.values():
            if g["e"] == "pool":
                for n in ns:
                    if choca(n["r"], g["r"]):
                        n["pool"] = g["id"]
                        if not (g["r"][0]+30 <= n["r"][0] and n["r"][2] <= g["r"][2] and g["r"][1] <= n["r"][1] and n["r"][3] <= g["r"][3]): F_(f"{n['id']} se sale del pool {g['id']}")
            else:
                for n in ns:
                    dentro = lambda i, h: i in h["m"] or any(m in s.g and s.g[m]["e"] != "pool" and dentro(i, s.g[m]) for m in h["m"])
                    if not dentro(n["id"], g) and choca(n["r"], g["r"], 1): F_(f"{n['id']} cae dentro de '{g['t']}' sin ser miembro")
        if len(ns) > 25: s.avisos.append(f"{len(ns)} elementos: conviene dividir el diagrama")
    def _reglas(s):
        X, W = s.fallos.append, s.avisos.append; nt = ("nota", "anotacion"); sal = {k: [e for e in s.a if e["a"] == k] for k in s.n}; ent = {k: [e for e in s.a if e["b"] == k] for k in s.n}
        for k, n in s.n.items():
            if not sal[k] and not ent[k] and n["f"] not in nt + ("vsm_kaizen",) and s.norma: W(f"{k} no está conectado")
        N = s.norma
        if N in ("flujo", "actividad"):
            ini = [k for k, n in s.n.items() if n["f"] in ("terminador", "inicial") and not ent[k]]; fin = [k for k, n in s.n.items() if n["f"] in ("terminador", "final") and not sal[k]]
            if len(ini) != 1: X(f"debe haber un solo inicio (hay {len(ini)})")
            if not fin: X("falta un fin")
            for k, n in s.n.items():
                if n["f"] in ("decision", "fusion") and len(ent[k]) <= 1:
                    if len(sal[k]) < 2: X(f"la decisión {k} necesita al menos 2 salidas")
                if n["f"] in ("decision", "fusion") and len(sal[k]) > 1 and any(not e["t"] for e in sal[k]): X(f"todas las salidas de {k} necesitan rótulo")
                if n["f"] in ("proceso", "subproceso", "datos", "documento", "actividad") and len([e for e in sal[k] if e["k"] == "flujo"]) != 1: X(f"{k} debe tener exactamente 1 salida (tiene {len(sal[k])})")
        if N == "bpmn":
            for k, n in s.n.items():
                sec = [e for e in sal[k] if e["k"] in ("flujo", "predeterminado", "condicional")]; en_ = [e for e in ent[k] if e["k"] in ("flujo", "predeterminado", "condicional")]; c = n["o"].get("clase", "inicio")
                if n["f"] == "evento":
                    if c == "inicio" and en_: X(f"el evento de inicio {k} no admite flujo de secuencia entrante")
                    if c == "inicio" and any(e["k"] == "mensaje" for e in sal[k]): X(f"el evento de inicio {k} no puede enviar mensajes")
                    if c == "fin" and sec: X(f"el evento de fin {k} no admite flujo saliente")
                    if c == "fin" and any(e["k"] == "mensaje" for e in ent[k]): X(f"el evento de fin {k} no puede recibir mensajes")
                    if n["o"].get("sobre") and en_: X(f"el evento de borde {k} no admite flujo entrante")
                if n["f"] == "compuerta":
                    if len(sec) < 2 and len(en_) < 2: X(f"la compuerta {k} ni divide ni une")
                    if n["o"].get("tipo", "exclusiva") in ("exclusiva", "inclusiva") and len(sec) > 1 and any(not e["t"] and e["k"] != "predeterminado" for e in sec): X(f"rotula las salidas de {k} o marca una como 'predeterminado'")
                    if n["o"].get("tipo") in ("paralela", "eventos") and any(e["t"] or e["k"] != "flujo" for e in sec): X(f"las salidas de {k} no llevan condición")
                    if any(e["k"] == "mensaje" for e in sal[k] + ent[k]): X(f"la compuerta {k} no puede enviar ni recibir mensajes")
                if n["f"] == "tarea" and not n["o"].get("compensa") and not (sec and (en_ or any(e["k"] == "mensaje" for e in ent[k]))): W(f"la tarea {k} no tiene entrada o salida de secuencia")
            pool = lambda k: s.n[k]["pool"] if k in s.n else k
            for e in s.a:
                if e["k"] in ("flujo", "predeterminado", "condicional") and pool(e["a"]) != pool(e["b"]): X(f"el flujo de secuencia {e['a']}->{e['b']} cruza de pool: usa tipo='mensaje'")
                if e["k"] == "mensaje" and pool(e["a"]) == pool(e["b"]): X(f"el mensaje {e['a']}->{e['b']} está dentro del mismo pool: usa flujo de secuencia")
        if N == "dfd":
            pr = lambda k: s.n[k]["f"] in ("dfd_proceso", "dfd_burbuja")
            for e in s.a:
                if not (pr(e["a"]) or pr(e["b"])): X(f"el flujo {e['a']}->{e['b']} no pasa por un proceso")
                if not e["t"]: X(f"el flujo {e['a']}->{e['b']} no tiene nombre de dato")
            for k in s.n:
                if pr(k) and not ent[k]: X(f"{k} genera datos sin recibir (milagro)")
                if pr(k) and not sal[k]: X(f"{k} recibe datos y no produce nada (agujero negro)")
                if pr(k) and not s.n[k]["o"].get("num"): W(f"numera el proceso {k}")
                if s.n[k]["f"] == "dfd_almacen" and not (ent[k] and sal[k]): W(f"el almacén {k} solo se escribe o solo se lee: confirma que sea intencional")
        if N == "c4":
            for e in s.a:
                if not e["t"]: X(f"la relación {e['a']}->{e['b']} necesita descripción")
            for k, n in s.n.items():
                if not n["o"].get("desc"): W(f"{k} no tiene descripción")
                if n["f"] in ("c4_contenedor", "c4_bd", "c4_web", "c4_movil", "c4_cola", "c4_componente") and not n["o"].get("tec"): X(f"{k} necesita tecnología (tec=)")
            if not s._ley: X("C4 pide leyenda: llama a leyenda()")
        if N == "casos_uso":
            for e in s.a:
                a, b = s.n[e["a"]]["f"], s.n[e["b"]]["f"]
                if a == b == "actor" and e["k"] != "herencia": X(f"entre actores solo hay generalización ({e['a']}->{e['b']})")
                if a == b == "caso_uso" and e["k"] not in ("dependencia", "herencia"): X(f"entre casos de uso solo «include», «extend» o generalización ({e['a']}->{e['b']})")
                if a != b and "actor" in (a, b) and e["k"] not in ("asociacion", "navegable"): X(f"actor y caso de uso se unen con asociación ({e['a']}->{e['b']})")
                if e["k"] == "dependencia" and e["t"] not in ("«include»", "«extend»"): X(f"rotula {e['a']}->{e['b']} como «include» o «extend»")
        if N == "estados":
            for k, n in s.n.items():
                if n["f"] == "inicial" and (ent[k] or len(sal[k]) != 1): X(f"el estado inicial {k} lleva 1 salida y ninguna entrada")
                if n["f"] == "final" and sal[k]: X(f"el estado final {k} no tiene salidas")
            for e in s.a:
                if not e["t"] and s.n.get(e["a"], {}).get("f") == "estado" and s.n.get(e["b"], {}).get("f") != "final": W(f"la transición {e['a']}->{e['b']} no indica evento [guarda] / acción")
        if N == "er":
            for e in s.a:
                if e["k"].startswith("er") and not (e["c1"] and e["c2"]): X(f"faltan cardinalidades en {e['a']}-{e['b']}")
            for k, n in s.n.items():
                if n["f"] == "tabla" and not any("PK" in (c[0] or "") for c in n["o"].get("columnas", [])): X(f"la tabla {k} no tiene PK")

class Secuencia(Lienzo):
    """participantes: [(id, figura, texto)], figura: linea_vida | actor | frontera | control | entidad_uml | bd | cola | servidor...
    pasos: ('sync'|'async'|'ret', de, a, texto) ('crear', de, a, texto) ('destruir', id) ('nota', id, texto) ('perdido', de, texto) ('encontrado', a, texto)
           ('ref', id1, id2, texto) ('alt'|'opt'|'loop'|'par'|'break'|'critical', guarda) ('else', guarda) ('fin',)
           ('activar', id) ('desactivar', id): barra para un método que envuelve varios mensajes, p. ej. tras 'encontrado'"""
```
