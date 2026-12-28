# Motor, parte 9 de 9

Código para copiar sin cambios. No se ejecuta por separado: lo une el comando de la sección 4 de `SKILL.md`.

<!-- MOTOR 9/9 a70fb9023d89e879 -->
```python
    def cabecera(s):
        for x, y, t, fs, b, c in s.l._tit: s.texto(dict(t=t, x=x, y=y, fs=fs, anc="start", b=b, i=False, u=False, c=c))
        for item, x, y in s.l._legp:
            if item is None: s.texto(dict(t="Leyenda", x=x, y=y, fs=12, anc="start", b=True, i=False, u=False, c=TINTA)); continue
            k, t = item[:2]; o = item[2] if len(item) > 2 else {}
            if k.startswith("linea:"):
                g, a, b = TIPOS[k[6:]]; s.linea([(x, y), (x+44, y)], ini=DX_CARD["1"] if o.get("c2") else DX_LINEA[a], fin=DX_CARD[o["c2"]] if o.get("c2") else DX_LINEA[b], dash=g)
            elif k.startswith("color:"): f, c = COLORES[k[6:]]; s.celda("", f"rounded=1;absoluteArcSize=1;arcSize=6;html=1;fillColor={f};strokeColor={c};", (x+8, y-9, 28, 18))
            else:
                w, h, _, cont, d = F[k]; e = min(40/w, 26/h); f, c = COLORES[o.get("color", "blanco")]; q = [z for z in _leer(d(w, h, dict(o, _t=""))) if "p" in z]
                for z in q: z["sw"] = 1.3
                s.celda("", s.plantilla(q, (-w/2, -h/2, w, h), 1.3, "@F", "@S") + f"html=1;strokeWidth=1.3;fillColor={f};strokeColor={c};", (x+22-w*e/2, y-h*e/2, w*e, h*e))
            s.texto(dict(t=t, x=x+54, y=y+4, fs=12, anc="start", b=False, i=False, u=False, c=TINTA))
    def grafo(s):
        d = s.l; gs = d.g; area = lambda g: (g["r"][2]-g["r"][0])*(g["r"][3]-g["r"][1]); carril = {}; hecho = {}
        def dentro(cx, cy): return next((v for v in carril.values() if v[0] <= cx <= v[0]+v[2] and v[1] <= cy <= v[1]+v[3]), None)
        for g in sorted(gs.values(), key=lambda g: (g["e"] != "pool", -area(g))):
            x0, y0, x1, y1 = g["r"]; f, c = COLORES[g["c"]]; id = "g-" + str(g["id"]); w, h = x1-x0, y1-y0; t = html.escape(g["t"]); com = f"strokeColor={c};strokeWidth=1.4;container=1;collapsible=0;recursiveResize=0;"; hecho[g["id"]] = id
            if g["e"] == "pool":
                if not g["car"] and not any(choca(n["r"], g["r"]) for n in d.n.values()): s.celda(t, "rounded=0;whiteSpace=wrap;fillColor=#ffffff;align=center;verticalAlign=middle;" + com + s.letra(14, True), (x0, y0, w, h), id=id); continue
                s.celda(t, f"swimlane;horizontal=0;startSize=30;fillColor={f};swimlaneFillColor=#ffffff;align=center;verticalAlign=middle;spacing=0;" + com + s.letra(13, True), (x0, y0, w, h), id=id); yy = y0
                if not g["car"]: carril[id] = (x0, y0, w, h, id)
                for i, (n, k) in enumerate(g["car"]): kh = k*d.cel[1]; q = s.celda(html.escape(n), "swimlane;horizontal=0;startSize=32;swimlaneLine=0;fillColor=none;align=center;verticalAlign=middle;spacing=0;" + com + s.letra(13), (x0+30, yy, w-30, kh), id, f"{id}-{i}"); carril[q] = (x0+30, yy, w-30, kh, q); yy += kh
                continue
            sup = [q for q in gs.values() if g["id"] in q["m"]] if g["e"] != "pool" else []; pa = "g-" + str(sup[0]["id"]) if sup and "g-" + str(sup[0]["id"]) in s.pos else None
            if not pa: q = dentro((x0+x1)/2, (y0+y1)/2); pa = q[4] if q else "1"
            tit = "align=left;verticalAlign=top;spacing=0;spacingLeft=12;spacingTop=2;" + s.letra(13, True)
            if g["e"] == "paquete": s.celda(t, f"shape=folder;tabWidth={ancho(g['t'], 13, True)+24:.0f};tabHeight=20;tabPosition=left;fillColor=none;" + com + tit.replace("spacingTop=2", "spacingTop=-3"), (x0, y0-20, w, h+20), pa, id)
            elif g["e"] == "estado": s.celda(t, "swimlane;rounded=1;absoluteArcSize=1;arcSize=28;startSize=26;fillColor=none;" + com + tit, (x0, y0, w, h), pa, id)
            else: s.celda(t, ("rounded=1;absoluteArcSize=1;arcSize=28;" if g["e"] == "bpmn" else "rounded=0;") + ("dashed=1;fixDash=1;dashPattern=8 5;" if g["e"] == "limite" else "dashed=1;fixDash=1;dashPattern=10 4 2 4;" if g["e"] == "bpmn" else "") + "whiteSpace=wrap;fillColor=none;" + com + tit, (x0, y0, w, h), pa, id)
        for n in sorted(d.n.values(), key=lambda n: bool(n["o"].get("sobre"))):
            due = [g for g in gs.values() if g["e"] != "pool" and n["id"] in g["m"]]; so = n["o"].get("sobre"); q = dentro(n["x"], n["y"])
            hecho[n["id"]] = s.figura(n, "n-" + str(so) if so in d.n else "g-" + str(min(due, key=area)["id"]) if due else q[4] if q else "1", "n-" + str(n["id"]))
        for v, _ in d.lib: s.libre(v, _)
        for e in d.a:
            p = [tuple(q) for q in e["p"]]; g, k1, k2 = TIPOS[e["k"]]; a, b = hecho[e["a"]], hecho[e["b"]]; doble = e["k"] == "doble"
            if e["k"] == "electronica": z = [tuple(map(float, q.split())) for q in e["d"][1:].split("L")]; p = [p[0], *z[1:-1], p[-1]]
            id = s.linea(p, "<br>".join(map(html.escape, e.get("rt", []))), a, b, DX_CARD[e["c1"]] if e["c1"] else DX_LINEA[k1], DX_CARD[e["c2"]] if e["c2"] else DX_LINEA[k2], e["c"], 5 if e["k"] == "empuje" else 1.6, g, e["recta"] or e["k"] == "electronica", e.get("rp"), "shape=link;width=3;" if doble else "")
            for i, (t, x, y) in e.get("mp", {}).items(): z = p if not i else p[::-1]; v, u = (p[0], p[1]) if not i else (p[-1], p[-2]); s.rel(html.escape(t), "edgeLabel;align=center;verticalAlign=middle;resizable=0;" + s.letra(12), id, 1 if i else -1, 0, x-v[0], y-v[1])
    def libre(s, v, caja):
        try: s.suelto(_leer(v))
        except Exception:  # SVG con elementos que no se pueden traducir: queda como imagen
            x0, y0, x1, y1 = caja; svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {x1-x0} {y1-y0}" width="{x1-x0}" height="{y1-y0}">{v}</svg>'
            s.celda("", "shape=image;imageAspect=0;image=data:image/svg+xml," + base64.b64encode(svg.encode()).decode() + ";", (x0, y0, x1-x0, y1-y0))
    def secuencia(s):
        q = s.l.sem; x, vida, an = q["x"], {}, q["an"]; barras = []
        for a, y, b, y2, k, gu in q["marcos"]:
            marco = s.celda(k, f"shape=umlFrame;whiteSpace=nowrap;width={ancho(k, 12, True)+22:.0f};height=20;fillColor=#F1F5F9;swimlaneFillColor=none;strokeColor={LINEA};strokeWidth=1.5;container=0;align=left;verticalAlign=top;spacing=0;spacingLeft=8;spacingTop=-3;pointerEvents=0;" + s.letra(12, True), (a, y, b-a, y2-y))
            for i, (g, yy) in enumerate(gu):
                if i: s.linea([(a, yy), (b, yy)], dash="8 5", sw=1.5, padre=marco)
                if g: s.texto(dict(t=f"[{g}]", x=a + (11 if i else ancho(k, 12, True) + 31), y=yy+15, fs=12, anc="start", b=False, i=False, u=False, c=TINTA), marco, True)
        for k, f, t in q["p"]:
            y = q["ini"][k]; fin = q["fin"][k]; w, h = (an[k], 40) if f == "linea_vida" else F[f][:2]; pa = DX_VIDA.get(f); caja = (x[k]-w/2, y-40, w, fin-y+40) if f == "linea_vida" else (x[k]-w/2, y-20-h, w, fin-y+20+h)
            com = f"shape=umlLifeline;perimeter=lifelinePerimeter;container=1;collapsible=0;recursiveResize=0;dropTarget=0;outlineConnect=0;fillColor=#ffffff;strokeColor={LINEA};strokeWidth=1.5;align=center;"
            if f == "linea_vida": st = com + "whiteSpace=wrap;size=40;verticalAlign=middle;" + s.letra()
            elif pa: st = com + f"participant={pa};size={h};verticalAlign=top;spacing=0;spacingTop={h+3};labelBackgroundColor=#ffffff;" + s.letra()
            else: caja = (x[k]-an[k]/2, y-22, an[k], fin-y+22); st = com + "size=22;verticalAlign=middle;" + s.letra()
            vida[k] = s.celda(html.escape(t), st, caja, id="p-" + str(k))
            if f != "linea_vida" and not pa: s.figura(dict(f=f, w=w, h=h, o=dict(_t=""), x=x[k], y=y-24-h/2, color="blanco", cont="rect", modo="abajo", lin=[], dib=F[f][4]), vida[k])
        for k, i, a, b in sorted(q["barras"], key=lambda b: b[1]): barras.append((k, i, a, b, s.celda("", f"rounded=0;html=1;fillColor=#E0EDFF;strokeColor={LINEA};strokeWidth=1.5;points=[];perimeter=rectanglePerimeter;outlineConnect=0;", (x[k]-5+i*5, a, 10, b-a), vida[k])))
        def en_(k, px, y):  # barra de activación que toca el mensaje, o la línea de vida
            c = [z for z in barras if z[0] == k and z[2]-1 <= y <= z[3]+1 and (abs(x[k]-5+z[1]*5 - px) < 1 or abs(x[k]+5+z[1]*5 - px) < 1)]; return max(c, key=lambda z: z[1])[4] if c else vida[k]
        for m in q["men"]:
            k = m["k"]; dash = "7 4" if k in ("ret", "crear") else ""; fin = DX_LINEA["llena" if k == "sync" else "abierta"]; t = html.escape(("«create» " if k == "crear" else "") + m["t"]) if m["t"] else ""
            if m["a"] == m["b"]: y = m["y"]; s.linea([(m["x1"], y-6), (m["x1"]+34, y-6), (m["x1"]+34, y+16), (m["x2"], y+16)], t, en_(m["a"], m["x1"], y-6), en_(m["a"], m["x2"], y+16), fin=fin, dash=dash, sw=1.5, rot=(m["x1"]+42, y+5), extra="align=left;"); continue
            s.linea([(m["x1"], m["y"]), (m["x2"], m["y"])], t, en_(m["a"], m["x1"], m["y"]), vida[m["b"]] if k == "crear" else en_(m["b"], m["x2"], m["y"]), fin=fin, dash=dash, sw=1.5, rot=((m["x1"]+m["x2"])/2, m["y"]-11))
        for k, pe, x1, x2, y, t in q["sueltos"]:
            pun = s.celda("", f"ellipse;html=1;fillColor={LINEA};strokeColor={LINEA};", ((x2 if pe else x1)-5, y-5, 10, 10)); xb = x1 if pe else x2; o = en_(k, xb, y)
            s.linea([(x1, y), (x2-5, y)] if pe else [(x1+5, y), (x2, y)], html.escape(t), o if pe else pun, pun if pe else o, fin=DX_LINEA["abierta"], sw=1.5, rot=((x1+x2)/2, y-12))
        for k, y in q["fines"]: s.celda("", f"shape=umlDestroy;html=1;strokeColor={LINEA};strokeWidth=2;", (x[k]-9, y-9, 18, 18), vida[k])
        for x1, y, w, h, t in q["notas"]: s.celda(html.escape(t), f"shape=note;size=12;whiteSpace=wrap;fillColor=#FEF3C7;strokeColor={LINEA};align=left;verticalAlign=middle;spacing=0;spacingLeft=9;spacingRight=6;" + s.letra(12), (x1, y, w, h))
        for x1, y, w, h, t in q["refs"]: g = s.celda("ref", f"shape=umlFrame;width=36;height=20;fillColor=#F1F5F9;swimlaneFillColor=#ffffff;strokeColor={LINEA};strokeWidth=1.5;align=left;verticalAlign=top;spacing=0;spacingLeft=8;spacingTop=-2;" + s.letra(11, True), (x1, y, w, h)); s.texto(dict(t=t, x=x1+w/2, y=y+33, fs=12, anc="middle", b=False, i=False, u=False, c=TINTA), g)
    def xml(s):
        l = s.l; s.pos["1"] = (*l._org, 0, 0); s.cabecera()
        if isinstance(l, Diagrama): s.grafo()
        elif isinstance(l, Secuencia): s.secuencia()
        else: s.suelto(_leer("".join(l.capas)))
        q = html.escape(l.titulo, quote=True)
        return (f'<mxfile host="diagramas.py"><diagram id="d1" name="{q[:60] if "&" not in q[:60] else "Diagrama"}"><mxGraphModel dx="1000" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="0" pageScale="1" pageWidth="{l.dim[0]}" pageHeight="{l.dim[1]}" background="#ffffff" math="0" shadow="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>\n'
                + "\n".join(s.x) + "\n</root></mxGraphModel></diagram></mxfile>\n")

def galeria(ruta="galeria.svg", png=True, drawio=False):
    d = Diagrama("Catálogo de figuras", "Nombre exacto que se pasa a nodo()", celda=(190, 150))
    for i, k in enumerate(F):
        w, h, m, _, _ = F[k]; d.nodo(k, k, i % 9, i // 9, k if m != "dentro" or w > 100 else "", w=min(w, 150) if m == "dentro" and w > 150 else None, etq="abajo", num="1", tipo={"evento": "mensaje", "tarea": "usuario", "archimate": "proceso"}.get(k, "exclusiva"))
    return d.guardar(ruta, png, drawio)
if __name__ == "__main__": galeria(sys.argv[1] if len(sys.argv) > 1 else "galeria.svg")
```
