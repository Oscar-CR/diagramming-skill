# Motor, parte 8 de 9

Código para copiar sin cambios. No se ejecuta por separado: lo une el comando de la sección 4 de `SKILL.md`.

<!-- MOTOR 8/9 5a8c5c40840c9ee9 -->
```python
    def rotulo(p, x, y):
        """(x, y) absoluto -> fracción de la línea y desvío, que es como draw.io coloca los rótulos."""
        largo = sum(math.dist(a, b) for a, b in zip(p, p[1:])) or 1; mejor = None; va = 0
        for a, b in zip(p, p[1:]):
            l = math.dist(a, b) or 1; t = max(0, min(1, ((x-a[0])*(b[0]-a[0]) + (y-a[1])*(b[1]-a[1]))/l/l)); q = (a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t); d = math.dist(q, (x, y))
            if mejor is None or d < mejor[0] - .01: mejor = (d, (va + t*l)/largo*2 - 1, (x-q[0], y-q[1]))
            va += l
        return mejor[1:]
    @staticmethod
    def remate(lado, k, sw=0):
        if isinstance(k, str): return f"{lado}Arrow={k};{lado}Size=10;{lado}Fill=0;"
        return f"{lado}Arrow={k[0]};{lado}Fill={k[1]};{lado}Size={3 if sw > 4 else k[2]};"
    def ancla(s, id, p, lado):
        if not id: return ""
        x, y, w, h = s.pos[id]; return f"{lado}X={(p[0]-x)/(w or 1):.4f};{lado}Y={(p[1]-y)/(h or 1):.4f};{lado}Dx=0;{lado}Dy=0;{lado}Perimeter=0;"
    def comun(s, a, b):
        c = []; k = s.padre.get(a)
        while k: c.append(k); k = s.padre[k]
        k = s.padre.get(b)
        while k and k not in c: k = s.padre[k]
        return k if a and b and k else "1"
    def linea(s, p, valor="", a=None, b=None, ini="none", fin="none", c=LINEA, sw=1.6, dash="", recta=True, rot=None, extra="", padre=None):
        e = ("edgeStyle=none;" if recta else "edgeStyle=orthogonalEdgeStyle;") + f"rounded=0;html=1;strokeColor={c};strokeWidth={sw:g};" + (f"dashed=1;fixDash=1;dashPattern={dash};" if dash else "") + s.remate("start", ini, sw) + s.remate("end", fin, sw) + s.ancla(a, p[0], "exit") + s.ancla(b, p[-1], "entry")
        lab = s.rotulo(p, *rot) if rot else None
        if valor and "<br>" not in valor and lab and math.hypot(*lab[1]) < 3: valor = f"&nbsp;{valor}&nbsp;"  # aire entre el rótulo y su línea
        return s.celda(valor, e + s.letra(12) + "labelBackgroundColor=#ffffff;" + extra, padre=padre or s.comun(a, b), arista=(a, b, p, lab))
    def figura(s, n, padre="1", id=None):
        """Nodo -> forma nativa si la figura base es un rectángulo, rombo, elipse o cilindro; si no, forma vectorial. Los iconos y textos internos quedan como celdas hijas."""
        fg, w, h, o = n["f"], n["w"], n["h"], n["o"]; f, c = COLORES[n["color"]]; caja = (n["x"]-w/2, n["y"]-h/2, w, h); base = f"whiteSpace=wrap;fillColor={f};strokeColor={c};strokeWidth=1.6;"
        if fg == "clase": return s.clase(n, caja, padre, id, f, c)
        if fg == "tabla": return s.tabla(n, caja, padre, id, f, c)
        todo = _leer(n["dib"](w, h, o), 1.6); tx = [t for t in todo if "t" in t and t["t"]]; tr = [t for t in todo if "p" in t]; hijo = []
        p0 = tr[0]; plena = all(abs(a-b) < .6 for a, b in zip(p0["caja"], (-w/2, -h/2, w/2, h/2))) and p0["fill"] is None; per = {"rombo": "perimeter=rhombusPerimeter;", "elipse": "perimeter=ellipsePerimeter;"}.get(n["cont"], "")
        dib = lambda q, k: s.plantilla(q, k, 1.6, "@F", "@S")
        forma = ("rounded=0;" if not p0["forma"][1] else f"rounded=1;absoluteArcSize=1;arcSize={2*p0['forma'][1]:g};") if p0["forma"][0] == "rect" else "ellipse;" + per if p0["forma"][0] in ("circle", "ellipse") else "rhombus;" + per if n["cont"] == "rombo" else ""
        if fg in ("base_datos", "c4_bd", "bd", "almacen_datos"): forma = f"shape=cylinder3;boundedLbl=1;backgroundOutline=1;size={min(12, h*.16):g};"; resto = []
        else: resto = tr[1:]
        if plena and forma and resto:
            k = [min(t["caja"][0] for t in resto), min(t["caja"][1] for t in resto), max(t["caja"][2] for t in resto), max(t["caja"][3] for t in resto)]
            if k[2]-k[0] <= w*.62 and k[3]-k[1] <= h*.62:  # icono pequeño: hijo anclado, no se deforma con la figura
                cx, cy = (k[0]+k[2])/2, (k[1]+k[3])/2; ax, ay = (0 if cx < -w*.2 else 1 if cx > w*.2 else .5), (0 if cy < -h*.2 else 1 if cy > h*.2 else .5); an, al = max(k[2]-k[0], 1), max(k[3]-k[1], 1)
                hijo.append((dib(resto, (k[0], k[1], an, al)) + f"fillColor={f};strokeColor={c};strokeWidth=1.6;html=1;pointerEvents=0;", ax, ay, k[0]+w/2-ax*w, k[1]+h/2-ay*h, an, al))
            else: forma = ""
        if not (plena and forma): forma = dib(tr, (-w/2, -h/2, w, h)) + per
        if p0["dash"] and "stencil" not in forma: forma += f"dashed=1;fixDash=1;dashPattern={p0['dash']};"
        if p0["sw"] > 1.7 and "stencil" not in forma: base = base.replace("strokeWidth=1.6", f"strokeWidth={p0['sw']:g}")
        if p0["fill"] == "@S" and all(t["fill"] for t in tr): base = base.replace(f"fillColor={f}", f"fillColor={c}")
        propio = next((t for t in tx if n["modo"] == "propio" and t["t"] == o["_t"] and abs(t["x"]) < 1), None); lin = n["lin"]; et = "align=center;verticalAlign=middle;spacing=0;"; val = ""
        esp = lambda d: f"spacingTop={2*d:.1f};" if d > 0 else f"spacingBottom={-2*d:.1f};" if d < 0 else ""
        if propio: tx.remove(propio); val = html.escape(propio["t"]); et += esp(propio["y"] - propio["fs"]*.36) + s.letra(propio["fs"], True)
        elif lin:
            dentro = n["modo"] == "dentro"; par = [("est", [f"«{o['est']}»"] if o.get("est") else [], 11, 0)]; k = {"rombo": .19, "elipse": .11}.get(n["cont"], .1 if fg in ("datos", "operacion_manual", "preparacion", "pantalla", "vsm_kaizen", "senal_enviar", "senal_recibir") else .05)
            cuerpo = [t for t in lin if t[0]]; val = ""; prev = None
            for t, q, b in cuerpo:  # dentro de la figura el texto se ajusta solo; fuera se respetan los renglones
                junta = "" if prev is None else (" " if dentro and prev == (q, b) else "<br>"); z = html.escape(t); prev = (q, b); val += junta + (f'<font style="font-size:{q}px">{z}</font>' if q != 13 else f"<b>{z}</b>" if b else z)
            et += s.letra(13, i=bool(o.get("cursiva")), u=bool(o.get("subrayado") or o.get("clave")))
            if fg == "anotacion": et = et.replace("align=center", "align=left") + "spacingLeft=10;"
            elif dentro: d = n["tx"] - n["x"]; et += f"spacingLeft={w*k + max(0, 2*d):.0f};spacingRight={w*k + max(0, -2*d):.0f};" + ("" if "boundedLbl" in forma else esp(n["ty"] - n["y"]))
            else: et = et.replace("verticalAlign=middle", "verticalAlign=top" if n["modo"] == "abajo" else "verticalAlign=bottom") + ("verticalLabelPosition=bottom;spacingTop=0;" if n["modo"] == "abajo" else "verticalLabelPosition=top;spacingBottom=5;"); base = base.replace("whiteSpace=wrap;", "")
        else: et += "html=1;"
        id = s.celda(val, forma + base + et, caja, padre, id)
        for st, *g in hijo: s.rel("", st, id, *g)
        for t in tx: ax, ay = (.5 if abs(t["x"]) < w*.2 else 1 if t["x"] > 0 else 0), (.5 if abs(t["y"]) < h*.2 else 1 if t["y"] > 0 else 0); a = {"start": 0, "middle": .5, "end": 1}[t["anc"]]; aw = ancho(t["t"], t["fs"], t["b"]) + 6; ah = t["fs"]*1.4; s.rel(html.escape(t["t"]), f"text;align={('left', 'center', 'right')[int(a*2)]};verticalAlign=middle;spacing=0;" + s.letra(t["fs"], t["b"], c=c if t["c"] == "@S" else t["c"]), id, ax, ay, t["x"]+w/2-ax*w-a*aw, t["y"]-t["fs"]*.36-ah/2+h/2-ay*h, aw, ah)
        return id
    def clase(s, n, caja, padre, id, f, c):
        o = n["o"]; est = o.get("estereotipo"); gs = _filas(o); k = 42 if est else 28; x, y, w, h = caja; val = (f'<span style="font-weight:normal;font-size:11px">«{html.escape(est)}»</span><br>' if est else "") + html.escape(o["_t"])
        id = s.celda(val, f"swimlane;align=center;verticalAlign=middle;childLayout=stackLayout;horizontal=1;horizontalStack=0;startSize={k};resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=0;marginBottom=0;spacing=0;swimlaneFillColor={f};fillColor={f};strokeColor={c};strokeWidth=1.6;" + s.letra(14, True, bool(o.get("abstracta")), bool(o.get("instancia"))), caja, padre, id); y += k
        for i, g in enumerate(gs):
            if i: s.celda("", f"line;strokeWidth=1.6;fillColor=none;strokeColor={c};spacing=0;points=[];portConstraint=eastwest;", (x, y, w, 8), id); y += 8
            for j, t in enumerate(g):
                pri, ult = not i + j, i == len(gs)-1 and j == len(g)-1; al = 18 + 4*pri + 4*ult
                s.celda(html.escape(t.lstrip("/_") if t[0] in "/_" else t), ("spacingTop=4;" if pri and not ult else "spacingBottom=4;" if ult and not pri else "") + "text;strokeColor=none;fillColor=none;align=left;verticalAlign=middle;spacing=0;spacingLeft=9;whiteSpace=nowrap;rotatable=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;" + s.letra(12, i=t[0] == "/", u=t[0] == "_"), (x, y, w, al), id); y += al
        return id
    def tabla(s, n, caja, padre, id, f, c):
        o = n["o"]; cs = o.get("columnas", []); x, y, w, h = caja; hf = (h-28)/len(cs) if cs else 0; w3 = max([ancho(str(t), 11) + 16 for *_, t in cs] or [0]); w2 = w - 48 - w3
        id = s.celda(html.escape(o["_t"]), f"shape=table;startSize=28;container=1;collapsible=0;childLayout=tableLayout;fixedRows=1;rowLines=0;columnLines=0;align=center;verticalAlign=middle;spacing=0;resizeLast=1;swimlaneFillColor=#ffffff;fillColor={f};strokeColor={c};strokeWidth=1.6;" + s.letra(13, True), caja, padre, id); y += 28
        for m, nom, t in cs:
            fila = s.celda("", f"shape=tableRow;horizontal=0;startSize=0;swimlaneHead=0;swimlaneBody=0;fillColor=none;collapsible=0;dropTarget=0;points=[[0,0.5],[1,0.5]];portConstraint=eastwest;top=0;left=0;right=0;bottom=0;strokeColor={c};", (x, y, w, hf), id); xx = x
            for v, a, st in ((m or "", 48, "align=left;spacingLeft=8;right=1;" + s.letra(10, True, c=c)), (nom, w2, "align=left;spacingLeft=6;right=0;" + s.letra(12, "PK" in (m or ""))), (t, w3, "align=right;spacingRight=8;right=0;" + s.letra(11, c="#475569"))):
                s.celda(html.escape(str(v)), f"shape=partialRectangle;connectable=0;fillColor=none;top=0;left=0;bottom=0;verticalAlign=middle;spacing=0;whiteSpace=nowrap;strokeColor={c};strokeWidth=1.6;" + st, (xx, y, a, hf), fila); xx += a
            y += hf
        return id
    def suelto(s, tr, padre="1"):
        """Dibujo sin nodos (Ishikawa, Tiempos, libre): cada trazo pasa a ser una línea, caja o texto editable."""
        rec = []; fondo = None
        for t in tr:
            if "grupo" in t:
                hojas = lambda q: [z for h in q for z in (hojas(h["grupo"]) if "grupo" in h else [h])]
                cs = [z["caja"] for z in hojas(t["grupo"]) if "caja" in z] + [(z["x"]-ancho(z["t"], z["fs"])*{"start": 0, "middle": .5, "end": 1}[z["anc"]], z["y"]-z["fs"], z["x"]+ancho(z["t"], z["fs"])*{"start": 1, "middle": .5, "end": 0}[z["anc"]], z["y"]+4) for z in hojas(t["grupo"]) if "t" in z]
                b = (min(c[0] for c in cs), min(c[1] for c in cs), max(c[2] for c in cs), max(c[3] for c in cs)); g = s.celda("", "group;", (b[0], b[1], b[2]-b[0], b[3]-b[1]), padre, lib=' connectable="0"'); s.suelto(t["grupo"], g)
            elif "marca" in t:
                r = min((z for z in rec if z["k"] == "l"), key=lambda z: min(math.dist(z["p"][0], (t["x"], t["y"])), math.dist(z["p"][-1], (t["x"], t["y"]))), default=None)
                if r: i = 0 if math.dist(r["p"][0], (t["x"], t["y"])) < math.dist(r["p"][-1], (t["x"], t["y"])) else -1; r["p"][i] = (t["x"], t["y"]); r["fin" if i else "ini"] = DX_LINEA[t["marca"]]
            elif "t" in t:
                if not t["t"]: continue
                cj = next((z for z in reversed(rec) if z["k"] == "c" and z["t"]["caja"][0] < t["x"] < z["t"]["caja"][2] and z["t"]["caja"][1] < t["y"] < z["t"]["caja"][3] + 2 and z["t"]["caja"][3]-z["t"]["caja"][1] < 140 and z["t"]["caja"][2]-z["t"]["caja"][0] < 262), None) if t["anc"] == "middle" else None
                if cj: cj["v"].append(t)
                else: rec.append(dict(k="t", t=t, f=fondo is not None and fondo["caja"][0] < t["x"] < fondo["caja"][2] and fondo["caja"][1] < t["y"] < fondo["caja"][3] + 2)); fondo = None
            elif t["stroke"] == "none" and t["fill"] == "#fff" and t["forma"][0] == "rect": fondo = t
            elif t["p"][-1][0] != "Z" and all(c[0] in "ML" for c in t["p"]):
                p = []
                for c in t["p"] + [("M", 0, 0)]:
                    if c[0] == "M":
                        if len(p) > 1: rec.append(dict(k="l", p=p, t=t))
                        p = []
                    p.append((c[1], c[2]))
            else: rec.append(dict(k="c", t=t, v=[]))
        for r in rec:
            t = r["t"]
            if r["k"] == "t": s.texto(t, padre, r["f"])
            elif r["k"] == "l": s.linea(r["p"], c=t["stroke"] or LINEA, sw=t["sw"], dash=t["dash"], ini=r.get("ini", "none"), fin=r.get("fin", "none"), padre=padre)
            else:
                x0, y0, x1, y1 = t["caja"]; k = (x0, y0, x1-x0, y1-y0); q = t["forma"]; col = t["stroke"] or LINEA; fi = t["fill"] or "none"; vs = r["v"]; z = vs[0] if vs else dict(fs=13, b=False, i=False, u=False, c=TINTA)
                fo = ("rounded=0;" if not q[1] else f"rounded=1;absoluteArcSize=1;arcSize={2*q[1]:g};") if q[0] == "rect" else "ellipse;" if q[0] in ("circle", "ellipse") else s.plantilla([dict(t, stroke=None if t["stroke"] != "none" else "none", fill=None if fi != "none" else "none")], k, t["sw"], fi, col)
                s.celda("<br>".join(html.escape(v["t"]) for v in vs), fo + f"fillColor={fi};strokeColor={col};strokeWidth={t['sw']:g};" + (f"dashed=1;fixDash=1;dashPattern={t['dash']};" if t["dash"] else "") + "align=center;verticalAlign=middle;" + s.letra(z["fs"], z["b"], z["i"], z["u"], z["c"]), k, padre)
```
