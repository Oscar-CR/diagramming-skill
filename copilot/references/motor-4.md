# Motor, parte 4 de 9

Código para copiar sin cambios. No se ejecuta por separado: lo une el comando de la sección 4 de `SKILL.md`.

<!-- MOTOR 4/9 e5de3d5c3c9990fd -->
```python
    def _ob(s, k): return s.n.get(k) or s.g[k]
    def _puerto(s, n, lado, d=0):
        ux, uy = LADO[lado]; r = n["r"]
        if "x" not in n:
            cx, cy = (r[0]+r[2])/2, (r[1]+r[3])/2; return (cx + d if ux == 0 else (r[2] if ux > 0 else r[0]), cy + d if uy == 0 else (r[3] if uy > 0 else r[1]))
        x, y, a, b = n["x"], n["y"], n["w"]/2, n["h"]/2
        f = 1 if not d else (1 - abs(d)/(b if ux else a) if n["cont"] == "rombo" else math.sqrt(1 - (d/(b if ux else a))**2) if n["cont"] == "elipse" else 1)
        if ux: return (x + ux*(a*f - (9 if n["cont"] == "paralelogramo" else 0)), y + d)
        if n["f"] == "entrada_manual" and uy < 0: return (x + d, y - b + 8 - 16*d/n["w"])
        return (x + d, (r[3] if uy > 0 else r[1]) if n["modo"] in ("abajo", "arriba") else y + uy*b*f)
    def _rutear(s, e, hechas):
        A, B = s._ob(e["a"]), s._ob(e["b"]); obs = [n for n in s.n.values()]
        if e["recta"]:
            def borde(n, o):
                cx, cy = (n["x"], n["y"]) if "x" in n else ((n["r"][0]+n["r"][2])/2, (n["r"][1]+n["r"][3])/2); ox, oy = (o["x"], o["y"]) if "x" in o else ((o["r"][0]+o["r"][2])/2, (o["r"][1]+o["r"][3])/2)
                dx, dy = ox-cx, oy-cy; a, b = (n["w"]/2, n["h"]/2) if "x" in n else ((n["r"][2]-n["r"][0])/2, (n["r"][3]-n["r"][1])/2); c = n.get("cont")
                if n.get("modo") in ("abajo", "arriba"): a += 5; b = b + 5 if dy*(1 if n["modo"] == "abajo" else -1) <= 0 or abs(dx)*b > abs(dy)*a else abs((n["r"][3] if n["modo"] == "abajo" else n["r"][1]) - cy) + 2
                k = 1/math.hypot(dx/a, dy/b) if c == "elipse" else 1/(abs(dx)/a + abs(dy)/b) if c == "rombo" else min(a/abs(dx) if dx else 9e9, b/abs(dy) if dy else 9e9)
                return (cx + dx*k, cy + dy*k)
            return [borde(A, B), borde(B, A)]
        funde = lambda h: h["k"] == e["k"] and (s.norma in ("flujo", "bpmn", "actividad") or not (h["t"] or e["t"]))  # ¿pueden compartir punta?
        usados = {}
        for h in hechas:
            for k, p, rol in ((h["a"], h["p"][0], "s"), (h["b"], h["p"][-1], "e")): usados.setdefault(k, []).append((p, rol, h["k"] if funde(h) else None))
        la, lb = (e["l"].split("-") if e["l"] else (None, None)); st = 26 if (e["c1"] or e["c2"] or e["k"] in ("herencia", "realizacion", "agregacion", "composicion")) else 18
        def puertos(k, n, lado, rol):
            for l in ([lado] if lado else LADO):
                largo = (n["w"] if l in ("arr", "aba") else n["h"]) if "x" in n else (n["r"][2]-n["r"][0] if l in ("arr", "aba") else n["r"][3]-n["r"][1])
                ds = [0] if n.get("cont", "rect") in ("rombo", "elipse", "paralelogramo") or n.get("modo") in ("abajo", "arriba") or n.get("f") in ("c4_persona", "vsm_externo", "vsm_kaizen", "paquete") else [0, min(largo*.25, 12 if l in ("izq", "der") else 40), -min(largo*.25, 12 if l in ("izq", "der") else 40)]
                if n.get("f") == "barra":
                    if l in ("izq", "der"): continue
                    ox = (B if rol == "s" else A).get("x", n["x"]); ds = [max(-n["w"]/2+10, min(n["w"]/2-10, ox - n["x"]))]
                if "x" not in n:  # contenedor: puerto alineado con el otro extremo
                    o = B if rol == "s" else A; q = (o["x"], o["y"]) if "x" in o else ((o["r"][0]+o["r"][2])/2, (o["r"][1]+o["r"][3])/2); i = 0 if l in ("arr", "aba") else 1
                    if n["r"][i]+12 < q[i] < n["r"][i+2]-12: ds = [v for v in (q[i] - (n["r"][i]+n["r"][i+2])/2 + k*s.cel[i] for k in (0, -.55, .55, -.3, .3, 1, -1)) if abs(v) < (n["r"][i+2]-n["r"][i])/2 - 12]
                for d in ds:
                    p = s._puerto(n, l, d); pen = 60 if d and "x" in n and n["f"] != "barra" else 0
                    for q, r2, k2 in usados.get(k, []):
                        if abs(p[0]-q[0]) + abs(p[1]-q[1]) < 8: pen += 2 if k2 == e["k"] and (r2 == rol == "e" or r2 == rol and k2 == "linea") else 130
                    yield p, LADO[l], pen
        cand = []; xs = sorted({v for n in obs for v in (n["r"][0]-17, n["r"][2]+17)}); ys = sorted({v for n in obs for v in (n["r"][1]-17, n["r"][3]+17)})
        for p, u, k1 in puertos(e["a"], A, la, "s"):
            for q, v, k2 in puertos(e["b"], B, lb, "e"):
                a, b = (p[0]+u[0]*st, p[1]+u[1]*st), (q[0]+v[0]*st, q[1]+v[1]*st)
                medios = [[(x, a[1]), (x, b[1])] for x in [(a[0]+b[0])/2, a[0], b[0]] + xs] + [[(a[0], y), (b[0], y)] for y in [(a[1]+b[1])/2, a[1], b[1]] + ys]
                recto = u[0] == -v[0] and u[1] == -v[1] and (abs(p[0]-q[0]) < .3 and (q[1]-p[1])*u[1] > 8 or abs(p[1]-q[1]) < .3 and (q[0]-p[0])*u[0] > 8)
                for m in medios + ([None] if recto else []):
                    pts = [p, a] + m + [b, q] if m else [p, q]; lim = []; malo = False
                    for z in pts:
                        z = (round(z[0], 1), round(z[1], 1))
                        if lim and abs(z[0]-lim[-1][0]) + abs(z[1]-lim[-1][1]) < .3: continue
                        while len(lim) > 1 and any(abs(lim[-2][i]-lim[-1][i]) < .2 and abs(lim[-1][i]-z[i]) < .2 for i in (0, 1)):
                            j = 1 if abs(lim[-1][0]-z[0]) < .2 and abs(lim[-2][0]-lim[-1][0]) < .2 else 0
                            if (lim[-1][j]-lim[-2][j]) * (z[j]-lim[-1][j]) < 0: malo = True
                            lim.pop()
                        lim.append(z)
                    if malo or len(lim) < 2: continue
                    segs = list(zip(lim, lim[1:])); corto = sum(40 for c, d in segs if len(segs) > 1 and abs(c[0]-d[0]) + abs(c[1]-d[1]) < 12)
                    cand.append((sum(abs(c[0]-d[0]) + abs(c[1]-d[1]) for c, d in segs) + 45*(len(lim)-2) + k1 + k2 + corto, lim, segs))
        cand.sort(key=lambda c: c[0]); mejor, costo = None, 9e9
        for base, lim, segs in cand:
            if base >= costo: break
            c = base
            for i, (p, q) in enumerate(segs):
                for n in obs:
                    r = n["r"]
                    if n is A and i == 0 or n is B and i == len(segs)-1:
                        r = [n["x"]-n["w"]/2, n["y"]-n["h"]/2 + (14 if n["f"] == "entrada_manual" else 0), n["x"]+n["w"]/2, n["y"]+n["h"]/2]
                    if seg_rect(p, q, r): c += 5000
                for h in hechas:
                    for a, b in zip(h["p"], h["p"][1:]):
                        if solapan(p, q, a, b): c += (2 if h["b"] == e["b"] and funde(h) else 2 if h["a"] == e["a"] and funde(h) and e["k"] == "linea" else 260 if h["a"] == e["a"] and h["k"] == e["k"] else 1500)
                        elif cruzan(p, q, a, b): c += 160
                    if not (h["a"] == e["a"] or h["b"] == e["b"]) and (s._toca(lim, h["p"]) or s._toca(h["p"], lim)): c += 200
                for g in s.g.values():  # no viajar pegado a un borde de contenedor
                    r = g["r"]
                    if g["e"] != "pool" and seg_rect(p, q, (r[0], r[1]+2, r[0]+ancho(g["t"], 13, True)+16, r[1]+24)): c += 500
                    if any(solapan(p, q, a, b) for a, b in (((r[0], r[1]), (r[2], r[1])), ((r[0], r[3]), (r[2], r[3])), ((r[0], r[1]), (r[0], r[3])), ((r[2], r[1]), (r[2], r[3])))): c += 900
                if c >= costo: break
            if c < costo: mejor, costo = lim, c
        return mejor or [s._puerto(A, la or "der"), s._puerto(B, lb or "izq")]
    def _rotulo(s, e, ocup):
        lin = partir(e["t"], 150, 12); w, h = max(ancho(t, 12) for t in lin) + 8, len(lin)*15 + 3; segs = list(zip(e["p"], e["p"][1:])); mejor = None
        dec = s.n.get(e["a"], {}).get("cont") == "rombo" and "er_" not in s.n[e["a"]]["f"]
        for i, (p, q) in enumerate(segs):
            la = math.hypot(q[0]-p[0], q[1]-p[1]); hor = abs(p[1]-q[1]) <= abs(p[0]-q[0])*.15
            for t in ((.5, .3, .7, .15, .85) if not dec else (.3, .5, .2, .7)):
                x, y = p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t
                for dx, dy, pen in ((0, -h/2-17, 0), (0, h/2+17, 5)) if e["k"] == "electronica" else ((0, 0, 0 if (la > w + 40 if hor else la > h + 34) else 500), (0, -h/2-3, 12) if hor else (w/2+4, 0, 12), (0, h/2+3, 16) if hor else (-w/2-4, 0, 16)):
                    r = (x+dx-w/2, y+dy-h/2, x+dx+w/2, y+dy+h/2); c = pen + abs(t-.5)*30 - min(la, 200)*.15 + (i*40 if dec else 0)
                    t_n = sum(1 for o in ocup if choca(r, o, 1)); c += 900*t_n + sum(400 for f in s.a if f is not e for a, b in zip(f["p"], f["p"][1:]) if seg_rect(a, b, r))
                    c += sum(150 for f in s.g.values() for a, b in s._bordes(f) if seg_rect(a, b, r))
                    if mejor is None or c < mejor[0]: mejor = (c, r, x+dx, y+dy, t_n)
        c, r, x, y, t_n = mejor; e["rt"], e["rp"] = lin, (x, y); ocup.append(r); s.cajas.append(r)
        if t_n or c > 390: s.fallos.append(f"el rótulo '{e['t']}' tapa algo: separa {e['a']} y {e['b']} (celda más ancha o más alta) o acórtalo")
        return R(*r[:2], w, h, 2, 'fill="#fff"') + "".join(T(x, y - h/2 + 13 + i*15, t, 12) for i, t in enumerate(lin))
    def _toca(s, a, b):  # ¿algún quiebre de a cae sobre una línea de b?
        return any(min(p[0], q[0])-6 < v[0] < max(p[0], q[0])+6 and min(p[1], q[1])-6 < v[1] < max(p[1], q[1])+6 for v in a[1:-1] for p, q in zip(b, b[1:]) if p[0] == q[0] or p[1] == q[1])
    def _prioridad(s, e):  # primero lo que tiene un solo camino natural
        c = lambda k: ((s._ob(k)["r"][0]+s._ob(k)["r"][2])/2, (s._ob(k)["r"][1]+s._ob(k)["r"][3])/2) if "x" not in s._ob(k) else (s._ob(k)["x"], s._ob(k)["y"])
        a, b = c(e["a"]), c(e["b"]); dx, dy = abs(a[0]-b[0]), abs(a[1]-b[1]); return (not e["recta"], not e["l"], min(dx, dy) > 1, dx + dy)
    def _bordes(s, g): r = g["r"]; return [((r[0], r[1]), (r[2], r[1])), ((r[2], r[1]), (r[2], r[3])), ((r[2], r[3]), (r[0], r[3])), ((r[0], r[3]), (r[0], r[1]))]
    def _componer(s):
        s.capas, s.cajas, s.avisos = [], [], []; s._f0 = getattr(s, "_f0", None) or list(s.fallos); s.fallos = list(s._f0)
        for _ in range(4):  # grupos anidados: de adentro hacia afuera
            for g in s.g.values():
                if g["e"] == "pool": continue
                rs = [s._ob(m)["r"] for m in g["m"]]
                if all(rs):
                    mg = g["mg"]; g["r"] = [min(r[0] for r in rs)-mg, min(r[1] for r in rs)-mg-20, max(r[2] for r in rs)+mg, max(r[3] for r in rs)+mg]
                    g["r"][2] = max(g["r"][2], g["r"][0] + ancho(g["t"], 13, True) + 24)
        orden = sorted(s.a, key=s._prioridad); hechas = []
        for e in orden: e["p"] = s._rutear(e, hechas); hechas.append(e)
        for g in sorted(s.g.values(), key=lambda g: -(g["r"][2]-g["r"][0])*(g["r"][3]-g["r"][1])):
            x0, y0, x1, y1 = g["r"]; f, c = COLORES[g["c"]]; w, h = x1-x0, y1-y0; s.cajas.append(g["r"]); q = ""
            if g["e"] == "pool":
                giro = lambda x, y, t, b: f'<g transform="translate({x} {y}) rotate(-90)">{T(0, 5, t, 13, negrita=b)}</g>'
                if not g["car"] and not any(choca(n["r"], g["r"]) for n in s.n.values()): q = R(x0, y0, w, h) + T((x0+x1)/2, (y0+y1)/2+5, g["t"], 14, negrita=True)
                else: q = R(x0, y0, w, h) + R(x0, y0, 30, h, 0, f'fill="{f}"') + giro(x0+15, y0+h/2, g["t"], True)
                if ancho(g["t"], 13, True) > h and q.count("rotate"): s.fallos.append(f"el nombre del pool '{g['t']}' no cabe en vertical: dale más filas o acórtalo")
                yy = y0
                for t, k in g["car"]:
                    q += R(x0+30, yy, w-30, k*s.cel[1]) + giro(x0+46, yy + k*s.cel[1]/2, t, False)
                    if ancho(t) > k*s.cel[1]: s.fallos.append(f"el nombre del carril '{t}' no cabe en vertical: dale más filas o acórtalo")
                    yy += k*s.cel[1]
            else:
                d = 'stroke-dasharray="8 5"' if g["e"] == "limite" else 'stroke-dasharray="10 4 2 4"' if g["e"] == "bpmn" else ""
                q = R(x0, y0, w, h, 14 if g["e"] in ("bpmn", "estado") else 0, d) + T(x0+12, y0+18, g["t"], 13, "start", True)
                if g["e"] == "paquete": q = R(x0, y0-20, ancho(g["t"], 13, True)+24, 20) + R(x0, y0, w, h) + T(x0+12, y0-5, g["t"], 13, "start", True); s.cajas.append((x0, y0-20, x1, y1))
                if g["e"] == "estado": q += f'<path d="M{x0} {y0+26}H{x1}"/>'
            s.capas.append(f'<g fill="none" stroke="{c}" stroke-width="1.4">{q}</g>')
        ocup = [n["r"] for n in s.n.values()] + [(g["r"][0], g["r"][1], g["r"][0]+ancho(g["t"], 13, True)+16, g["r"][1]+24) for g in s.g.values() if g["e"] != "pool"]; rot = ""; puntas = ""
        for e in s.a:
            p = e["p"]; g, k1, k2 = TIPOS[e["k"]]; u = lambda a, b: ((b[0]-a[0])/(math.hypot(b[0]-a[0], b[1]-a[1]) or 1), (b[1]-a[1])/(math.hypot(b[0]-a[0], b[1]-a[1]) or 1))
            u1, u2 = u(p[0], p[1]), u(p[-1], p[-2]); q = list(p); marcas1 = CARD[e["c1"]] if e["c1"] else (k1,); marcas2 = CARD[e["c2"]] if e["c2"] else (k2,)
            if k2 in ("llena", "hueca"): q[-1] = (q[-1][0]+u2[0]*5, q[-1][1]+u2[1]*5)
            d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in q); gr = 5 if e["k"] == "empuje" else 4.6 if e["k"] == "doble" else 1.6
            if e["k"] == "electronica":
                (xa, ya), (xb, yb) = p[0], p[-1]; mx, my = (xa+xb)/2, (ya+yb)/2; n = (-(yb-ya), xb-xa); l = math.hypot(*n) or 1; n = (n[0]/l*13, n[1]/l*13); v = (-n[1]*.7, n[0]*.7)
                d = f"M{xa:.1f} {ya:.1f}L{mx+v[0]+n[0]:.1f} {my+v[1]+n[1]:.1f}L{mx-v[0]-n[0]:.1f} {my-v[1]-n[1]:.1f}L{q[-1][0]:.1f} {q[-1][1]:.1f}"
            s.capas.append(f'<path d="{d}" fill="none" stroke="{e["c"]}" stroke-width="{gr}" stroke-linejoin="round"' + (f' stroke-dasharray="{g}"' if g else "") + "/>" + (f'<path d="{d}" fill="none" stroke="#fff" stroke-width="1.8"/>' if e["k"] == "doble" else ""))
            puntas += "".join(marca(k, *p[0], *u1, e["c"]) for k in marcas1) + "".join(marca(k, *p[-1], *u2, e["c"]) for k in marcas2)
            s.cajas += [caja_seg(a, b) for a, b in zip(p, p[1:])]
            e["d"], e["mp"] = d, {}
```
