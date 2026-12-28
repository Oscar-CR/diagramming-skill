# Motor, parte 6 de 9

Código para copiar sin cambios. No se ejecuta por separado: lo une el comando de la sección 4 de `SKILL.md`.

<!-- MOTOR 6/9 43b93f2e2c009c56 -->
```python
    def __init__(s, titulo, participantes, pasos, subtitulo="", numerar=False):
        super().__init__(titulo, subtitulo); s.p, s.pasos, s.num = participantes, pasos, numerar
    def _componer(s):
        ids = [p[0] for p in s.p]; s.capas, s.cajas, s.fallos, s.avisos = [], [], [], []; X = s.fallos.append
        an = [max(120, ancho(p[2], 13) + 24) for p in s.p]; sep = [(an[i] + an[i+1])/2 + 24 for i in range(len(ids)-1)] + [150]
        num = 0; pasos = []
        for p in s.pasos:
            p = list(p)
            for k in p[1:3] if p[0] in ("sync", "async", "ret", "crear", "ref") else p[1:2] if p[0] in ("destruir", "nota", "perdido", "encontrado", "activar", "desactivar") else []:
                if k not in ids: raise ValueError(f"no existe el participante {k!r}")
            if p[0] in ("sync", "async", "ret", "crear"):
                if s.num and p[3]: num += 1; p[3] = f"{num}. {p[3]}"
                i, j = sorted((ids.index(p[1]), ids.index(p[2]))); need = ancho(p[3], 12) + 44 + (ancho("«create» ", 12) + an[ids.index(p[2])]/2 if p[0] == "crear" else 0)
                if i == j: sep[i] = max(sep[i], need + 30)
                elif sum(sep[i:j]) < need: d = (need - sum(sep[i:j]))/(j-i); sep[i:j] = [v + d for v in sep[i:j]]
            pasos.append(p)
        x = {}; c = 0
        for i, k in enumerate(ids): x[k] = c; c += sep[i]
        cab = {k: (F[f][1] if f != "linea_vida" else 40) for k, f, _ in s.p}; H = max(cab.values()); y = H + 58; ini = {k: H + 26 for k in ids}; fin = {}; act = {k: [] for k in ids}; barras = []; fr = []; pila = []; cuerpo = ""; creados = {p[2] for p in pasos if p[0] == "crear"}; vistos = set(); s.sem = dict(p=s.p, x=x, ini=ini, an=dict(zip(ids, an)), men=[], sueltos=[], notas=[], refs=[], marcos=[])
        def borde(k, hacia): n = len(act[k]); return x[k] + ((5 + 5*(n-1)) if hacia > 0 else -5) if n else x[k]
        def cabeza(k, yb):
            f, t = next((p[1], p[2]) for p in s.p if p[0] == k)
            if f == "linea_vida": s.cajas.append((x[k]-an[ids.index(k)]/2, yb-40, x[k]+an[ids.index(k)]/2, yb)); return R(x[k]-an[ids.index(k)]/2, yb-40, an[ids.index(k)], 40, 0, 'fill="#fff"') + T(x[k], yb-15, t, 13)
            w, h, _, _, d = F[f]; s.cajas.append((x[k]-an[ids.index(k)]/2, yb-h-20, x[k]+an[ids.index(k)]/2, yb))
            return en(x[k], yb-20-h/2, d(w, h, {"_t": ""}).replace("@S", LINEA).replace("@F", "#fff")) + T(x[k], yb-5, t, 13)
        previo = ""
        for p in pasos:
            k, antes_k = p[0], previo; previo = k
            if k in ("sync", "async", "ret", "crear"):
                a, b, t = p[1:4]
                if k != "crear" and any(q in creados and q not in vistos for q in (a, b)): X(f"'{t}' usa un participante antes de crearlo")
                if any(q in fin for q in (a, b)): X(f"'{t}' usa un participante ya destruido")
                gu = {"ret": 'stroke-dasharray="7 4"', "crear": 'stroke-dasharray="7 4"'}.get(k, ""); pt = "llena" if k == "sync" else "abierta"
                if a == b:
                    if k == "ret": X(f"retorno a sí mismo innecesario: '{t}'")
                    x1 = borde(a, 1); act[a].append(y+10); x2 = borde(a, 1)
                    cuerpo += f'<path d="M{x1} {y-6}H{x1+34}V{y+16}H{x2+(4 if pt == "llena" else 0)}" fill="none" {gu}/>' + marca(pt, x2, y+16, 1, 0, LINEA) + T(x1+42, y+9, t, 12, "start"); s.sem["men"].append(dict(k=k, a=a, b=b, t=t, x1=x1, x2=x2, y=y))
                    barras.append((a, len(act[a])-1, act[a].pop(), y+32)); s.cajas.append((x1, y, x1+46+ancho(t, 12), y+34)); y += 56; continue
                sg = 1 if x[b] > x[a] else -1; x1 = borde(a, sg)
                if k == "ret":
                    if not act[a]: X(f"retorno '{t}' de {a} sin llamada síncrona abierta")
                    else: barras.append((a, len(act[a])-1, act[a].pop(), y))
                if k == "crear": x2 = x[b] - sg*an[ids.index(b)]/2; vistos.add(b); ini[b] = y + 20 if next(q[1] for q in s.p if q[0] == b) == "linea_vida" else y + 40; cuerpo += cabeza(b, ini[b])
                else:
                    if k == "sync": act[b].append(y)
                    x2 = borde(b, -sg)
                cuerpo += f'<path d="M{x1} {y}H{x2-(4*sg if pt == "llena" else 0)}" {gu}/>' + marca(pt, x2, y, -sg, 0, LINEA) + TF((x1+x2)/2, y-7, ("«create» " if k == "crear" else "") + t); s.sem["men"].append(dict(k=k, a=a, b=b, t=t, x1=x1, x2=x2, y=y)); y += 60 if k == "crear" else 42
            elif k == "activar": act[p[1]].append(y - (42 if antes_k == "encontrado" else 20))
            elif k == "desactivar":
                if not act[p[1]]: X(f"'desactivar' {p[1]} sin activación abierta")
                else: barras.append((p[1], len(act[p[1]])-1, act[p[1]].pop(), y-12)); y += 8
            elif k == "destruir": cuerpo += L(f"M{x[p[1]]-9} {y-9}L{x[p[1]]+9} {y+9}M{x[p[1]]+9} {y-9}L{x[p[1]]-9} {y+9}"); fin[p[1]] = y; y += 36
            elif k in ("perdido", "encontrado"):
                xa = x[p[1]]; pe = k == "perdido"; la = max(90, ancho(p[2], 12) + 40); x1, x2 = (xa, xa+la) if pe else (xa-la, xa)
                cuerpo += f'<path d="M{x1} {y}H{x2-(8 if pe else 0)}"/>' + marca("abierta", x2-(5 if pe else 0), y, -1, 0, LINEA) + C(x2 if pe else x1, y, 5, f'fill="{LINEA}"') + TF((x1+x2)/2, y-8, p[2]); s.cajas.append((x1-6, y-20, x2+6, y)); s.sem["sueltos"].append((p[1], pe, x1, x2, y, p[2])); y += 42
            elif k == "nota":
                li = partir(p[2], 170, 12); h = 15*len(li) + 12; w = max(ancho(t, 12) for t in li) + 26; x1 = x[p[1]] + 14; y -= 14
                cuerpo += f'<g fill="#FEF3C7">' + en(x1+w/2, y+h/2, _hoja(w, h)) + "</g>" + "".join(T(x1+9, y+18+i*15, t, 12, "start") for i, t in enumerate(li)); s.cajas.append((x1, y, x1+w, y+h)); s.sem["notas"].append((x1, y, w, h, p[2])); y += h + 32
            elif k == "ref":
                i, j = sorted((x[p[1]], x[p[2]])); w = max(j-i+80, ancho(p[3], 12)+70); m = (i+j)/2; y -= 8
                cuerpo += R(m-w/2, y, w, 46, 0, 'fill="#fff"') + P(f"M{m-w/2} {y}h36v12l-8 8h-28z", 'fill="#F1F5F9"') + T(m-w/2+15, y+14, "ref", 11, negrita=True) + T(m, y+33, p[3], 12); s.cajas.append((m-w/2, y, m+w/2, y+46)); s.sem["refs"].append((m-w/2, y, w, 46, p[3])); y += 78
            elif k in ("alt", "opt", "loop", "par", "break", "critical"): pila.append(dict(k=k, y=y-14, g=[(p[1] if len(p) > 1 else "", y-14)], n=len(pila), act={q: list(v) for q, v in act.items()})); fr.append(pila[-1]); y += 42
            elif k == "else":
                if not pila or pila[-1]["k"] not in ("alt", "par"): X("'else' fuera de un alt/par")
                else:
                    for q, antes in pila[-1]["act"].items():  # cada rama parte de las mismas activaciones
                        ab = act[q]; igual = [i < len(ab) and ab[i] == v for i, v in enumerate(antes)]
                        for i, v in enumerate(ab):
                            if i >= len(antes) or not igual[i]: barras.append((q, i, v, y-20))
                        act[q] = [v if ok else y-8 for v, ok in zip(antes, igual)]
                    pila[-1]["g"].append((p[1] if len(p) > 1 else "", y-14)); y += 32
            elif k == "fin":
                if not pila: X("'fin' sin fragmento abierto")
                else: f = pila.pop(); f["y2"] = y-10; y += 22
            else: raise ValueError(f"paso desconocido {k!r}")
        for f in pila: X(f"el fragmento {f['k']} no se cerró con ('fin',)"); f["y2"] = y
        for k in ids:
            for i, y0 in enumerate(act[k]): barras.append((k, i, y0, y-8)); s.avisos.append(f"{k} recibió una llamada síncrona sin retorno (válido, pero confirma)")
        s.sem.update(barras=barras, fin={k: fin.get(k, y+6) for k in ids}, fines=list(fin.items()))
        lv = "".join(f'<path d="M{x[k]} {ini[k]}V{fin.get(k, y+6)}" stroke-dasharray="5 5"/>' for k in ids); s.cajas += [(x[k]-40, 0, x[k]+40, y+6) for k in ids]
        cabs = "".join(cabeza(k, H+26) for k in ids if k not in creados); bs = "".join(R(x[k]-5+i*5, a, 10, b-a, 0, 'fill="#E0EDFF"') for k, i, a, b in sorted(barras, key=lambda b: b[1])); marcos = ""
        if fr:
            mx0, mx1 = min(c[0] for c in s.cajas), max(c[2] for c in s.cajas); prof = max(f["n"] for f in fr)
            for f in fr:  # las guardas caben a la izquierda de la primera línea de vida, sin cortar su barra
                for i, (g, _) in enumerate(f["g"]):
                    if g: mx0 = min(mx0, x[ids[0]] - 14 - ancho(f"[{g}]", 12) - (11 if i else ancho(f["k"], 12, True) + 31) + 12*(prof-f["n"]+1))
            for f in fr:
                a, b = mx0 - 12*(prof-f["n"]+1), mx1 + 12*(prof-f["n"]+1); et = ancho(f["k"], 12, True) + 22; marcos += R(a, f["y"], b-a, f["y2"]-f["y"], 0, 'fill="none"') + P(f"M{a} {f['y']}h{et}v12l-8 8h{8-et}z", 'fill="#F1F5F9"') + T(a+8, f["y"]+14, f["k"], 12, "start", True)
                for i, (g, yy) in enumerate(f["g"]):
                    marcos += (f'<path d="M{a} {yy}H{b}" stroke-dasharray="8 5"/>' if i else "") + (R(a+et+6 if not i else a+8, yy+3, ancho(f"[{g}]", 12)+6, 16, 0, 'fill="#fff" stroke="none"') + T(a+et+9 if not i else a+11, yy+15, f"[{g}]", 12, "start") if g else "")
                s.cajas.append((a, f["y"], b, f["y2"])); s.sem["marcos"].append((a, f["y"], b, f["y2"], f["k"], f["g"]))
        s.capas = [f'<g fill="none" stroke="{LINEA}" stroke-width="1.5">{lv}{bs}{marcos}<g fill="#fff">{cabs}{cuerpo}</g></g>']

class Ishikawa(Lienzo):
    """causas = {categoría: [causa | (causa, [subcausas])]}"""
    def __init__(s, titulo, efecto, causas, subtitulo=""): super().__init__(titulo, subtitulo); s.ef, s.ca = efecto, causas
    def _componer(s):
        s.capas, s.cajas, s.fallos, s.avisos = [], [], [], []; it = list(s.ca.items()); q = ""; x = 0; n = lambda c: 1 + (len(c[1]) if isinstance(c, tuple) else 0)
        for i in range(0, len(it), 2):
            par = it[i:i+2]; filas = max(sum(n(c) for c in cs) for _, cs in it); alto = max(150, 26*filas + 40); an = max([ancho(c if isinstance(c, str) else c[0], 12) for _, cs in par for c in cs] + [90]) + 30; x += an + alto*.35
            for (cat, cs), sg in zip(par, (-1, 1)):
                w = max(120, ancho(cat, 13, True)+24); xt = x - alto*.45; yt = sg*alto; q += f'<g data-g="1"><path d="M{x} 0L{xt} {yt}" stroke-width="2.2"/>' + R(xt-w/2, yt-(32 if sg < 0 else 0), w, 32, 4, 'fill="#E0EDFF"') + T(xt, yt+(-11 if sg < 0 else 21), cat, 13, negrita=True)
                s.cajas.append((xt-w/2, min(yt, yt+32*sg), xt+w/2, max(yt, yt+32*sg))); k = 0
                if not cs: s.avisos.append(f"la categoría {cat} no tiene causas")
                for c in cs:
                    t, sub = (c, []) if isinstance(c, str) else c; yy = sg*(alto - 28 - k*26); xx = x + (xt-x)*abs(yy)/alto; la = ancho(t, 12)+14; q += f'<path d="M{xx-la} {yy}H{xx}"/>' + T(xx-la+4, yy-5 if sg < 0 else yy+13, t, 12, "start"); s.cajas.append((xx-la, yy-18, xx, yy+18)); k += 1
                    for z in sub: yz = sg*(alto - 28 - k*26); xz = xx-la+18; lz = ancho(z, 11)+10; q += f'<path d="M{xz-lz} {yz}H{xz}L{xz+8} {yy}"/>' + T(xz-lz+2, yz-4 if sg < 0 else yz+12, z, 11, "start"); s.cajas.append((xz-lz, yz-15, xz, yz+15)); k += 1
                q += "</g>"
        li = partir(s.ef, 170, 14, True); h = max(64, 20*len(li)+24); x1 = x + 50; x0 = min(c[0] for c in s.cajas)
        q += f'<path d="M{x0} 0H{x1-6}" stroke-width="3.4"/>' + marca("llena", x1, 0, -1, 0, LINEA) + R(x1, -h/2, 200, h, 4, 'fill="#FEE2E2" stroke="#B91C1C"') + "".join(T(x1+100, -10*len(li)+15+i*20, t, 14, negrita=True) for i, t in enumerate(li))
        s.cajas.append((x1, -h/2, x1+200, h/2)); s.capas = [f'<g fill="none" stroke="{LINEA}" stroke-width="1.4">{q}</g>']

```
