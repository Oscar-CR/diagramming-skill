# Motor, parte 3 de 9

Código para copiar sin cambios. No se ejecuta por separado: lo une el comando de la sección 4 de `SKILL.md`.

<!-- MOTOR 3/9 45768e65222e7832 -->
```python
class Lienzo:
    def __init__(s, titulo, subtitulo=""):
        s.titulo, s.sub, s.capas, s.cajas, s.fallos, s.avisos, s._ley = titulo, subtitulo, [], [], [], [], []
    def leyenda(s, *pares):
        """pares: (figura | 'linea:tipo' | 'color:nombre', significado[, opciones])"""
        s._ley = pares
    def _svg(s):
        x0, y0 = min(c[0] for c in s.cajas), min(c[1] for c in s.cajas); x1, y1 = max(c[2] for c in s.cajas), max(c[3] for c in s.cajas)
        ley, lx, ly = "", x0, y1 + 46; s._legp = []
        for item in s._ley:
            k, t = item[0], item[1]; o = item[2] if len(item) > 2 else {}
            an = 56 + ancho(t, 12) + 26
            if lx > x0 and lx + an > max(x1, x0 + 620): lx, ly = x0, ly + 38
            s._legp.append((item, lx, ly))
            if k.startswith("linea:"):
                g, a, b = TIPOS[k[6:]]
                if o.get("c2"): a, b = CARD["1"][0], ""
                ley += f'<path d="M{lx} {ly}H{lx+44}" stroke="{LINEA}" stroke-width="1.6" stroke-dasharray="{g}"/>' + marca(a, lx, ly, 1, 0, LINEA) + marca(b, lx+44, ly, -1, 0, LINEA)
            elif k.startswith("color:"): f, c = COLORES[k[6:]]; ley += R(lx+8, ly-9, 28, 18, 3, f'fill="{f}" stroke="{c}"')
            else:
                w, h, _, _, d = F[k]; e = min(40/w, 26/h); f, c = COLORES[o.get("color", "blanco")]
                ley += en(lx+22, ly, f'<g fill="{f}" stroke="{c}" stroke-width="{1.3/e:.2f}">' + d(w, h, dict(o, _t="")).replace("@S", c).replace("@F", f) + "</g>", round(e, 3))
            ley += T(lx+54, ly+4, t, 12, "start"); lx += an
        if ley: s._legp.append((None, x0, max(c[3] for c in s.cajas) + 22)); y1 = ly + 18; ley = T(x0, ly - 24 - 38*0 if ly == max(c[3] for c in s.cajas) + 46 else max(c[3] for c in s.cajas) + 22, "Leyenda", 12, "start", True) + ley
        an_t = max(ancho(s.titulo, 20, True), ancho(s.sub, 13), *(56 + ancho(i[1], 12) + 26 for i in s._ley or [("", "")]))
        x1 = max(x1, x0 + an_t, x0 + 620 if s._ley else 0); m = 32; y0 -= 62 if s.sub else 42
        W, H = x1 - x0 + 2*m, y1 - y0 + 2*m; s.dim = (math.ceil(W), math.ceil(H)); s._org = (x0-m, y0-m); s._tit = [(x0, y0+16, s.titulo, 20, True, TINTA)] + ([(x0, y0+38, s.sub, 13, False, "#475569")] if s.sub else [])
        cab = T(x0, y0 + 16, s.titulo, 20, "start", True) + (T(x0, y0 + 38, s.sub, 13, "start", color="#475569") if s.sub else "")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0-m:.1f} {y0-m:.1f} {W:.1f} {H:.1f}" width="{s.dim[0]}" height="{s.dim[1]}" role="img" font-family="{FUENTE}">'
                f'<title>{html.escape(s.titulo)}</title><desc>{html.escape(s.sub or s.titulo)}</desc>' + R(x0-m, y0-m, W, H, 0, 'fill="#fff"') + cab + "".join(s.capas) + ley + "</svg>")
    def guardar(s, ruta, png=True, drawio=True):
        """drawio=True crea además un .drawio con figuras y conectores editables."""
        s._componer(); svg = s._svg(); ruta = os.path.abspath(ruta)
        with open(ruta, "w", encoding="utf-8") as f: f.write(svg)
        fuera = [ruta]
        if drawio:
            fuera.append(os.path.splitext(ruta)[0] + ".drawio")
            with open(fuera[-1], "w", encoding="utf-8") as f: f.write(_Drawio(s).xml())
        if png:
            p = a_png(ruta, *s.dim)
            if p: fuera.append(p)
            else: s.avisos.append("No hay navegador ni conversor para PNG: revisa el SVG a mano.")
        print(f"{os.path.basename(ruta)}: {len(s.fallos)} fallos, {len(s.avisos)} avisos"); [print("  FALLO", x) for x in s.fallos]; [print("  aviso", x) for x in s.avisos]; print("  creado:", ", ".join(map(os.path.basename, fuera)))
        return fuera
    def _componer(s): pass

def a_png(svg, w, h, escala=2):
    png = os.path.splitext(svg)[0] + ".png"
    nav = next((x for x in [shutil.which(n) for n in ("google-chrome", "chromium", "chromium-browser", "chrome", "msedge")] + glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")) +
        [r"C:\Program Files\Google\Chrome\Application\chrome.exe", r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] if x and os.path.exists(x)), None)
    if os.path.exists(png): os.remove(png)
    try:
        if shutil.which("rsvg-convert"): subprocess.run(["rsvg-convert", "-z", str(escala), "-o", png, svg], check=True, timeout=60)
        elif shutil.which("inkscape"): subprocess.run(["inkscape", svg, "--export-type=png", f"--export-filename={png}", f"--export-width={int(w*escala)}"], check=True, timeout=90, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        elif nav:
            with tempfile.TemporaryDirectory(**({"ignore_cleanup_errors": True} if sys.version_info >= (3, 10) else {})) as d:
                pag = os.path.join(d, "p.html")
                with open(svg, encoding="utf-8") as f, open(pag, "w", encoding="utf-8") as g: g.write("<!doctype html><meta charset=utf-8><style>body{margin:0}svg{display:block}</style>" + f.read())
                extra = ["--no-sandbox"] if hasattr(os, "geteuid") and os.geteuid() == 0 else []
                subprocess.run([nav, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={d}/u", f"--force-device-scale-factor={escala}", f"--window-size={w},{h}", f"--screenshot={png}", "file:///" + pag.replace("\\", "/").lstrip("/")] + extra,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60)
        else:
            import cairosvg; cairosvg.svg2png(url=svg, write_to=png, scale=escala)
    except Exception: pass
    return png if os.path.exists(png) else None

class Diagrama(Lienzo):
    """Grafo sobre cuadrícula. norma: flujo | bpmn | dfd | er | c4 | casos_uso | estados | actividad | clases | None"""
    def __init__(s, titulo, subtitulo="", norma=None, celda=(220, 130)):
        super().__init__(titulo, subtitulo); s.norma, s.cel, s.n, s.g, s.a, s.lib = norma, celda, {}, {}, [], []
    def nodo(s, id, figura, col, fila, texto="", color="blanco", w=None, h=None, **o):
        """Opciones comunes: est (estereotipo), tec (tecnología), desc (descripción), subrayado, etq (arriba|abajo)."""
        if id in s.n: raise ValueError(f"id repetido: {id}")
        W, H, modo, cont, dib = F[figura]; W, H = w or W, h or H; modo = o.get("etq", modo) if modo in ("arriba", "abajo") else modo
        o = dict(o, _t=texto); lin = []
        if modo == "propio":
            filas = [t if isinstance(t, str) else "   ".join(map(str, t)) for g in _filas(o) for t in g] + o.get("datos", [])
            W = max([W, ancho(texto, 14, True) + 28] + [ancho(t, 12) + (52 if figura == "tabla" else 22) for t in filas])
            if figura == "clase": H = (42 if o.get("estereotipo") else 28) + sum(18*len(g) + 8 for g in _filas(o))
            elif figura == "tabla": H = 34 + 20*len(o.get("columnas", []))
            elif figura == "vsm_proceso": H = 62 + 20*len(o.get("datos", []))
        else:
            k = {"rombo": .62, "elipse": .78}.get(cont, .8 if figura in ("datos", "operacion_manual", "preparacion", "pantalla", "vsm_kaizen", "senal_enviar", "senal_recibir") else .9)
            izq = 34 if figura == "dfd_almacen" else 0
            mx = (W - izq) * k if modo == "dentro" else max(120, W * 1.3)
            if o.get("est"): lin += [(f"«{o['est']}»", 11, 0)]
            if texto: lin += [(t, 13, 1 if o.get("desc") or o.get("tec") or figura.startswith("c4") else 0) for t in partir(texto, mx - 6, 13, bool(o.get("desc")))]
            if o.get("tec"): lin += [(t, 11, 0) for t in partir(f"[{o['tec']}]", mx - 6, 11)]
            if o.get("desc"): lin += [("", 4, 0)] + [(t, 12, 0) for t in partir(o["desc"], mx - 6, 12)]
            alto = sum(f * 1.28 for _, f, _ in lin)
            if modo == "dentro":
                libre = {"c4_persona": 46, "c4_web": 22, "c4_movil": 40, "c4_bd": 28, "base_datos": 28, "documento": 16, "multidocumento": 32, "paquete": 18, "dfd_proceso": 24, "dfd_burbuja": 0, "vsm_externo": 24, "nodo": 14, "entrada_manual": 14}.get(figura, 0)
                libre += 16 if figura == "tarea" and o.get("tipo") else 0; libre += 14 if o.get("marcas") else 0
                H = max(H, (alto + 12) / (.56 if cont == "rombo" else .74 if cont == "elipse" else 1) + libre)
                if figura in ("dfd_burbuja", "conector"): W = H = max(W, H)
        x, y = col * s.cel[0], fila * s.cel[1]; r = [x - W/2, y - H/2, x + W/2, y + H/2]; ty = y
        mxl = max([ancho(t, f, b) for t, f, b in lin] or [0])
        if modo in ("abajo", "arriba") and lin:
            r = [min(r[0], x - mxl/2), r[1] - (alto + 6 if modo == "arriba" else 0), max(r[2], x + mxl/2), r[3] + (alto + 6 if modo == "abajo" else 0)]
            ty = y + (H/2 + 5 + alto/2) * (1 if modo == "abajo" else -1)
        elif lin:
            ty += {"c4_persona": 20, "c4_web": 9, "c4_bd": 7, "base_datos": 8, "documento": -5, "multidocumento": 3, "paquete": 8, "dfd_proceso": 11, "dfd_burbuja": 6, "vsm_externo": 10, "nodo": 6, "entrada_manual": 6, "tarea": (6 if o.get("tipo") else 0) - (7 if o.get("marcas") else 0)}.get(figura, 0)
            if mxl > W * k + 4: s.fallos.append(f"'{texto}' no cabe en {figura} ({id}): usa w={math.ceil((mxl + 12) / k)} o acorta el texto")
        s.n[id] = dict(id=id, f=figura, x=x, y=y, w=W, h=H, r=r, cont=cont, o=o, lin=lin, ty=ty, tx=x + (17 if figura == "dfd_almacen" else -5 if figura in ("nodo", "multidocumento") else 0), dib=dib, color=color, modo=modo, pool=None)
        return id
    def grupo(s, id, texto, miembros, estilo="limite", color="gris", margen=26):
        """estilo: limite (guion, C4/subsistema) | sistema (continuo, casos de uso) | paquete | estado (compuesto) | bpmn (grupo)"""
        s.g[id] = dict(id=id, t=texto, m=miembros, e=estilo, c=color, mg=margen, r=None)
    def pool(s, id, texto, col0, col1, fila0, carriles=None, alto=1):
        """Contenedor horizontal BPMN. carriles=[(nombre, filas), ...]; sin carriles ocupa 'alto' filas (caja negra si va vacío)."""
        cw, ch = s.cel; tot = sum(f for _, f in carriles) if carriles else alto; y = (fila0 - .5) * ch
        s.g[id] = dict(id=id, t=texto, e="pool", car=carriles or [], c="gris", r=[(col0-.5)*cw - 66, y, (col1+.5)*cw, y + tot*ch])
    def flecha(s, a, b, texto="", tipo="flujo", lados=None, m1="", m2="", c1=None, c2=None, recta=False, color=None):
        """lados='der-izq' (arr/aba/izq/der) fuerza salida y entrada; m1/m2 rótulos de extremo; c1/c2 cardinalidad: 1, 0..1, 1..*, 0..*"""
        for k in (a, b):
            if k not in s.n and k not in s.g: raise ValueError(f"no existe el nodo {k!r}")
        s.a.append(dict(a=a, b=b, t=texto, k=tipo, l=lados, m1=m1, m2=m2, c1=c1, c2=c2, recta=recta, c=color or LINEA, p=None))
    def libre(s, svg, x0, y0, x1, y1):
        """Dibujo SVG propio (coordenadas = col*celda[0], fila*celda[1]); usar solo si ninguna figura sirve."""
        s.lib.append((svg, (x0, y0, x1, y1)))
    def linea_tiempo(s, fila, tramos, resumen=""):
        """Escalera VSM. tramos=[(col0, col1, texto, 'espera'|'valor'), ...]: la espera va arriba y el valor agregado abajo."""
        y = fila * s.cel[1]; d = ""; t = ""
        for a, b, tx, k in tramos:
            a, b = a*s.cel[0], b*s.cel[0]; yy = y if k == "espera" else y + 26; d += f"{'L' if d else 'M'}{a} {yy}H{b}"; t += T((a+b)/2, yy-6 if k == "espera" else yy+16, tx, 12)
        a, b = tramos[0][0]*s.cel[0], tramos[-1][1]*s.cel[0]; t += T(a, y+66, resumen, 13, "start", True)
        s.libre(f'<path d="{d}" fill="none" stroke="{LINEA}" stroke-width="1.8"/>' + t, a, y-20, max(b, a+ancho(resumen, 13, True)), y+70)
    # --- geometría ---
```
