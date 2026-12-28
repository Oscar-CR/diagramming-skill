# Motor, parte 7 de 9

Código para copiar sin cambios. No se ejecuta por separado: lo une el comando de la sección 4 de `SKILL.md`.

<!-- MOTOR 7/9 7aababecbd471ac2 -->
```python
class Tiempos(Lienzo):
    """UML de tiempos. lineas=[(nombre, [estados de arriba abajo], [(t, estado), ...])]; mensajes=[(t, línea_origen, línea_destino, texto)] con índices desde 0;
    restricciones=[(línea, t0, t1, texto)]"""
    def __init__(s, titulo, lineas, fin, unidad="ms", subtitulo="", mensajes=(), restricciones=(), paso=None):
        super().__init__(titulo, subtitulo); s.li, s.fin, s.u, s.me, s.re, s.paso = lineas, fin, unidad, mensajes, restricciones, paso or fin/8
    def _componer(s):
        s.capas, s.cajas, s.fallos, s.avisos = [], [], [], []; W = 820; x0 = max(ancho(e, 12) for _, es, _ in s.li for e in es) + 52; X = lambda t: x0 + W*t/s.fin; q = ""; y = 0; ys = []; sup = ""
        for i, (n, es, ev) in enumerate(s.li):
            h = 32*len(es) + 50 + (24 if any(z[0] == i for z in s.re) else 0); Y = {e: y + 42 + 32*k for k, e in enumerate(es)}; ys.append(Y); q += R(0, y, x0+W+16, h) + T(10, y+18, n, 13, "start", True)
            for e in es: q += T(x0-10, Y[e]+4, e, 12, "end") + f'<path d="M{x0} {Y[e]}H{x0+W}" stroke="#E2E8F0" stroke-width="1"/>'
            if ev[0][0] != 0: s.fallos.append(f"'{n}' no dice su estado en t=0")
            if [t for t, _ in ev] != sorted(t for t, _ in ev) or ev[-1][0] > s.fin: s.fallos.append(f"los tiempos de '{n}' están desordenados o pasan del final")
            d = ""
            for (t, e), sig in zip(ev, ev[1:] + [(s.fin, None)]): d += f"{'L' if d else 'M'}{X(t):.1f} {Y[e]}H{X(sig[0]):.1f}"
            sup += f'<path d="{d}" stroke="#2563EB" stroke-width="2.4"/>'
            for j, a, b, t in s.re:
                if j == i:
                    yy = y + h - 20; sup += f'<path d="M{X(a)} {yy}H{X(b)}"/>' + marca("abierta", X(a), yy, 1, 0, LINEA) + marca("abierta", X(b), yy, -1, 0, LINEA) + TF((X(a)+X(b))/2, yy+4, t)
            s.cajas.append((0, y, x0+W+16, y+h)); y += h
        for t, a, b, tx in s.me:
            est = lambda i: ys[i][[e for z, e in s.li[i][2] if z <= t][-1]]; y1, y2 = est(a), est(b); sg = 1 if y2 > y1 else -1
            sup += f'<path d="M{X(t)} {y1}V{y2-4*sg}"/>' + marca("llena", X(t), y2, 0, -sg, LINEA) + TF(X(t)+ancho(tx, 12)/2+8, y2-14*sg+4, tx)
        n = round(s.fin/s.paso); q += "".join(f'<path d="M{X(k*s.paso):.1f} {y}v6"/>' + T(X(k*s.paso), y+20, f"{k*s.paso:g}", 11) for k in range(n+1)) + T(x0-10, y+20, f"t ({s.u})", 11, "end"); s.cajas.append((0, y, x0+W+16, y+26))
        s.capas = [f'<g fill="none" stroke="{LINEA}" stroke-width="1.4">{q}{sup}</g>']

# ---------- exportación editable a draw.io ----------
NS_ID = (1, 0, 0, 1, 0, 0)
def _mul(m, n): a, b, c, d, e, f = m; g, h, i, j, k, l = n; return (a*g+c*h, b*g+d*h, a*i+c*j, b*i+d*j, a*k+c*l+e, b*k+d*l+f)
def _matriz(t):
    m = NS_ID
    for n, v in re.findall(r"(\w+)\(([^)]*)\)", t or ""):
        v = [float(z) for z in re.split(r"[ ,]+", v.strip())]
        if n == "translate": k = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif n == "scale": k = (v[0], 0, 0, v[-1], 0, 0)
        elif n == "rotate": s, c = math.sin(math.radians(v[0])), math.cos(math.radians(v[0])); k = (c, s, -s, c, 0, 0)
        else: raise ValueError(n)
        m = _mul(m, k)
    return m
def _arco(x0, y0, rx, ry, giro, grande, sentido, x1, y1):
    """Arco SVG -> curvas de Bézier."""
    if not rx or not ry or (x0, y0) == (x1, y1): return [("L", x1, y1)]
    rx, ry, f = abs(rx), abs(ry), math.radians(giro); cf, sf = math.cos(f), math.sin(f); dx, dy = (x0-x1)/2, (y0-y1)/2
    u, v = cf*dx + sf*dy, -sf*dx + cf*dy; k = (u/rx)**2 + (v/ry)**2
    if k > 1: rx, ry = rx*math.sqrt(k), ry*math.sqrt(k)
    q = math.sqrt(max(0, (rx*ry)**2 - (rx*v)**2 - (ry*u)**2) / ((rx*v)**2 + (ry*u)**2)) * (-1 if bool(grande) == bool(sentido) else 1)
    a, b = q*rx*v/ry, -q*ry*u/rx; cx, cy = cf*a - sf*b + (x0+x1)/2, sf*a + cf*b + (y0+y1)/2
    t0 = math.atan2((v-b)/ry, (u-a)/rx); d = math.atan2((-v-b)/ry, (-u-a)/rx) - t0
    if sentido and d < 0: d += 2*math.pi
    if not sentido and d > 0: d -= 2*math.pi
    n = max(1, math.ceil(abs(d)/(math.pi/2) - 1e-6)); d /= n; h = 4/3*math.tan(d/4); out = []
    pt = lambda x, y: (cx + cf*rx*x - sf*ry*y, cy + sf*rx*x + cf*ry*y)
    for i in range(n):
        a, b = t0 + i*d, t0 + (i+1)*d; ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)
        out.append(("C", *pt(ca - h*sa, sa + h*ca), *pt(cb + h*sb, sb - h*cb), *pt(cb, sb)))
    return out
def _camino(d):
    """Atributo d de SVG -> [('M'|'L'|'C'|'Z', coordenadas absolutas...)]"""
    tk = re.findall(r"[A-Za-z]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?", d); i = 0; out = []; x = y = sx = sy = 0; c = ""; qx = qy = None
    while i < len(tk):
        if tk[i].isalpha(): c = tk[i]; i += 1
        k = c.upper(); n = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "Q": 4, "T": 2, "A": 7, "Z": 0}[k]; v = [float(z) for z in tk[i:i+n]]; i += n
        ox, oy = (x, y) if c.islower() else (0, 0); previo = (qx, qy); qx = qy = None
        if k == "Z": out.append(("Z",)); x, y = sx, sy; continue
        if k == "M": x, y = v[0]+ox, v[1]+oy; sx, sy = x, y; out.append(("M", x, y)); c = "l" if c == "m" else "L"
        elif k in "LHV": x, y = (v[0]+ox if k != "V" else x), (v[-1]+oy if k != "H" else y); out.append(("L", x, y))
        elif k == "C": p = [z + (ox, oy)[j % 2] for j, z in enumerate(v)]; out.append(("C", *p)); x, y = p[4:]
        elif k in "QT":
            qx, qy = (v[0]+ox, v[1]+oy) if k == "Q" else (2*x-previo[0], 2*y-previo[1]) if previo[0] is not None else (x, y); a, b = v[-2]+ox, v[-1]+oy
            out.append(("C", x+2/3*(qx-x), y+2/3*(qy-y), a+2/3*(qx-a), b+2/3*(qy-b), a, b)); x, y = a, b
        else: a, b = v[5]+ox, v[6]+oy; out += _arco(x, y, *v[:5], a, b); x, y = a, b
    return out
def _trazos(e, m=NS_ID, est=None):
    """Recorre un fragmento SVG y devuelve trazos dict(p=camino) y textos dict(t=texto), ya sin transformaciones."""
    est = dict(est or {}); a = e.attrib; m = _mul(m, _matriz(a.get("transform"))); etq = e.tag
    for k in ("fill", "stroke", "stroke-width", "stroke-dasharray"):
        if k in a: est[k] = a[k]
    n = lambda k: float(a.get(k, 0)); g = lambda x, y: (m[0]*x + m[2]*y + m[4], m[1]*x + m[3]*y + m[5]); esc = math.hypot(m[0], m[1])
    if etq == "g":
        out = [t for h in e for t in _trazos(h, m, est)]
        if "data-m" in a: return [dict(marca=a["data-m"], x=m[4], y=m[5], sub=out)]
        return [dict(grupo=out)] if "data-g" in a else out
    if etq == "text":
        x, y = g(n("x"), n("y")); return [dict(t="".join(e.itertext()), x=x, y=y, fs=float(a["font-size"])*esc, anc=a["text-anchor"], b="font-weight" in a, i="font-style" in a, u="text-decoration" in a, c=a["fill"], rot=math.degrees(math.atan2(m[1], m[0])))]
    if etq == "path": d = _camino(a["d"])
    elif etq == "polygon": q = [tuple(map(float, z.split(","))) for z in a["points"].split()]; d = [("M", *q[0])] + [("L", *z) for z in q[1:]] + [("Z",)]
    elif etq == "rect":
        x, y, w, h = n("x"), n("y"), n("width"), n("height"); r = min(n("rx"), w/2, h/2)
        d = _camino(f"M{x+r:.3f} {y:.3f}h{w-2*r:.3f}a{r} {r} 0 0 1 {r} {r}v{h-2*r:.3f}a{r} {r} 0 0 1 {-r} {r}h{2*r-w:.3f}a{r} {r} 0 0 1 {-r} {-r}v{2*r-h:.3f}a{r} {r} 0 0 1 {r} {-r}z" if r else f"M{x:.3f} {y:.3f}h{w:.3f}v{h:.3f}h{-w:.3f}z")
    elif etq in ("circle", "ellipse"): x, y, rx, ry = n("cx"), n("cy"), n("r") or n("rx"), n("r") or n("ry"); d = _camino(f"M{x-rx} {y}A{rx} {ry} 0 0 1 {x+rx} {y}A{rx} {ry} 0 0 1 {x-rx} {y}Z")
    elif etq in ("title", "desc"): return []
    else: raise ValueError(etq)
    d = [(c[0], *[z for i in range(1, len(c), 2) for z in g(c[i], c[i+1])]) for c in d]
    pts = [(c[i], c[i+1]) for c in d for i in range(1, len(c), 2)]
    caja = (min(p[0] for p in pts), min(p[1] for p in pts), max(p[0] for p in pts), max(p[1] for p in pts))
    return [dict(p=d, caja=caja, forma=(etq, min(n("rx"), n("height")/2) if etq == "rect" else 0) if not (m[1] or m[2]) else ("", 0), fill=est.get("fill"), stroke=est.get("stroke"), sw=float(est.get("stroke-width", 1))*esc, dash=est.get("stroke-dasharray", ""))]
def _leer(svg, sw=1): return _trazos(ET.fromstring(f'<g stroke-width="{sw}">{svg}</g>'))

DX_LINEA = {"": "none", "llena": ("block", 1, 9), "hueca": ("block", 0, 13), "abierta": ("open", 0, 11), "rombo": ("diamondThin", 0, 18), "rombo_lleno": ("diamondThin", 1, 18), "circulo": ("oval", 0, 8), "punto": ("oval", 1, 7), "barra": ("dash", 0, 10)}
DX_CARD = {"1": "ERmandOne", "0..1": "ERzeroToOne", "1..*": "ERoneToMany", "0..*": "ERzeroToMany"}
DX_VIDA = {"actor": "umlActor", "frontera": "umlBoundary", "control": "umlControl", "entidad_uml": "umlEntity", "bd": "datastore"}
class _Drawio:
    """Arma el archivo .drawio. pos guarda la caja absoluta de cada celda; las coordenadas se escriben relativas a su contenedor."""
    def __init__(s, l): s.l, s.x, s.n, s.pos, s.padre = l, [], 0, {"1": (0, 0, 0, 0)}, {"1": None}
    def celda(s, valor="", estilo="", caja=None, padre="1", id=None, lib="", arista=None):
        s.n += 1; id = f"c{s.n}" if id is None else id; q = lambda t: html.escape(str(t), quote=True).replace("\n", "&#xa;"); z = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
        ox, oy = s.pos[padre][:2]; s.padre[id] = padre; at = f'<mxCell id="{q(id)}" value="{q(valor)}" style="{q(estilo)}" parent="{q(padre)}"'
        if arista is None:
            x, y, w, h = caja; s.pos[id] = caja; s.x.append(f'{at} vertex="1"{lib}><mxGeometry x="{z(x-ox)}" y="{z(y-oy)}" width="{z(w)}" height="{z(h)}" as="geometry"/></mxCell>')
        else:
            a, b, p, lab = arista; pt = lambda v, k="": f'<mxPoint x="{z(v[0]-ox)}" y="{z(v[1]-oy)}"{k}/>'; s.pos[id] = (ox, oy, 0, 0)
            pos, corr = lab or (0, (0, 0)); medio = "".join(map(pt, p[1:-1]))
            s.x.append(f'{at} edge="1"' + (f' source="{q(a)}"' if a else "") + (f' target="{q(b)}"' if b else "") + f'><mxGeometry x="{z(pos)}" relative="1" as="geometry">' + pt(p[0], ' as="sourcePoint"') + pt(p[-1], ' as="targetPoint"') +
                       (f'<Array as="points">{medio}</Array>' if medio else "") + f'<mxPoint x="{z(corr[0])}" y="{z(corr[1])}" as="offset"/></mxGeometry></mxCell>')
        return id
    def rel(s, valor, estilo, padre, x, y, dx, dy, w=0, h=0):
        """Celda hija anclada a una fracción de su contenedor (o de su línea), para que lo siga al moverlo o cambiarle el tamaño."""
        s.n += 1; q = lambda t: html.escape(str(t), quote=True)
        s.x.append(f'<mxCell id="c{s.n}" value="{q(valor)}" style="{q(estilo)}" parent="{q(padre)}" vertex="1" connectable="0"><mxGeometry x="{x:g}" y="{y:g}" width="{w:.2f}" height="{h:.2f}" relative="1" as="geometry"><mxPoint x="{dx:.2f}" y="{dy:.2f}" as="offset"/></mxGeometry></mxCell>')
    @staticmethod
    def letra(fs=13, b=False, i=False, u=False, c=TINTA): return f"html=1;fontFamily=Arial;fontSize={fs:g};fontColor={c};fontStyle={b + 2*i + 4*u};"
    def texto(s, t, padre="1", fondo=False):
        w = ancho(t["t"], t["fs"], t["b"]) + 8; x = t["x"] - {"start": 0, "middle": w/2, "end": w}[t["anc"]]; h = t["fs"]*1.4
        return s.celda(html.escape(t["t"]), f"text;strokeColor=none;fillColor=none;align={dict(start='left', middle='center', end='right')[t['anc']]};verticalAlign=middle;spacing=0;whiteSpace=nowrap;" + s.letra(t["fs"], t["b"], t["i"], t["u"], t["c"]) + ("labelBackgroundColor=#ffffff;" if fondo else ""), (x, t["y"] - t["fs"]*.36 - h/2, w, h), padre)
    @staticmethod
    def plantilla(tr, caja, sw, fill, stroke):
        """Trazos -> forma vectorial propia de draw.io. 'fill' y 'stroke' siguen el color que el usuario elija después."""
        x0, y0, w, h = caja; col = lambda v, prop: "fill" if v in (None, "@F", fill) else "stroke" if v in ("@S", stroke) else v; o = []; f = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
        for t in tr:
            r = "<path>"
            for c in t["p"]:
                v = [f(z - (y0 if i % 2 else x0)) for i, z in enumerate(c[1:])]
                r += "<close/>" if c[0] == "Z" else f'<{"move" if c[0] == "M" else "line"} x="{v[0]}" y="{v[1]}"/>' if c[0] in "ML" else '<curve x1="{}" y1="{}" x2="{}" y2="{}" x3="{}" y3="{}"/>'.format(*v)
            hay, tra = t["fill"] != "none", t["stroke"] != "none"
            if not hay and not tra: continue
            pre = (f'<fillcolor color="{col(t["fill"], 0)}"/>' if hay else "") + (f'<strokecolor color="{t["stroke"]}"/>' if t["stroke"] not in (None, "none", "@S", stroke) else "")
            pre += (f'<strokewidth width="{f(t["sw"])}" fixed="1"/>' if abs(t["sw"] - sw) > .05 else "") + (f'<dashed dashed="1"/><dashpattern pattern="{" ".join(f(float(z)/t["sw"]) for z in t["dash"].split())}"/>' if t["dash"] else "")
            o.append("<save/>" + pre + r + "</path>" + ("<fillstroke/>" if hay and tra else "<fill/>" if hay else "<stroke/>") + "<restore/>")
        xml = f'<shape w="{f(w)}" h="{f(h)}" aspect="variable" strokewidth="inherit"><background>{o[0]}</background><foreground>{"".join(o[1:])}</foreground></shape>'
        k = zlib.compressobj(9, zlib.DEFLATED, -15); return "shape=stencil(" + base64.b64encode(k.compress(urllib.parse.quote(xml, safe="~()*!.'").encode()) + k.flush()).decode() + ");"
    @staticmethod
```
