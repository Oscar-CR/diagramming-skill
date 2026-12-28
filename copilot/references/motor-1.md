# Motor, parte 1 de 9

Código para copiar sin cambios. No se ejecuta por separado: lo une el comando de la sección 4 de `SKILL.md`.

<!-- MOTOR 1/9 5e6049cc98498b9a -->
```python
"""diagramas.py - motor SVG sin dependencias: figuras normalizadas, ruteo ortogonal y revisión."""
import base64, glob, html, math, os, re, shutil, subprocess, sys, tempfile, urllib.parse, zlib
import xml.etree.ElementTree as ET
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass

TINTA, LINEA, FUENTE = "#1F2937", "#475569", "Arial, Helvetica, 'Liberation Sans', sans-serif"
COLORES = {"blanco": ("#FFFFFF", "#475569"), "gris": ("#F1F5F9", "#64748B"), "azul": ("#E0EDFF", "#2563EB"),
           "verde": ("#DCFCE7", "#15803D"), "ambar": ("#FEF3C7", "#B45309"), "rojo": ("#FEE2E2", "#B91C1C"),
           "morado": ("#EDE9FE", "#6D28D9"), "cian": ("#CFFAFE", "#0E7490")}

# ---------- texto y primitivas (origen local = centro de la figura; @S = color de trazo, @F = relleno) ----------
def ancho(t, fs=13, negrita=False):
    k = sum(.29 if c in "iljI.,:;|!'()[]{}ftr /-" else .87 if c in "mwMW@%«»" else .70 if c.isupper() else .56 for c in t)
    return k * fs * (1.07 if negrita else 1)
def partir(t, maximo, fs=13, negrita=False):
    out = []
    for parrafo in str(t).split("\n"):
        linea = ""
        for p in parrafo.split():
            if linea and ancho(linea + " " + p, fs, negrita) > maximo: out.append(linea); linea = p
            else: linea = (linea + " " + p).strip()
        out.append(linea)
    return out
def T(x, y, t, fs=13, anc="middle", negrita=False, extra="", color=TINTA):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" text-anchor="{anc}" fill="{color}" stroke="none"'
            + (' font-weight="700"' if negrita else "") + f' {extra}>{html.escape(str(t))}</text>')
def TF(x, y, t, fs=12):  # texto centrado con fondo, para que ninguna línea lo atraviese
    return (R(x - ancho(t, fs)/2 - 3, y - fs + 1, ancho(t, fs) + 6, fs + 2, 0, 'fill="#fff" stroke="none"') + T(x, y, t, fs)) if t else ""
def R(x, y, w, h, r=0, e=""): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" {e}/>'
def C(x, y, r, e=""): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" {e}/>'
def E(rx, ry, e=""): return f'<ellipse cx="0" cy="0" rx="{rx:.1f}" ry="{ry:.1f}" {e}/>'
def P(d, e=""): return f'<path d="{d}" {e}/>'
def L(d): return P(d, 'fill="none"')
def G(*pts, e=""): return '<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" {e}/>'
def en(x, y, s, k=1): return f'<g transform="translate({x:.1f} {y:.1f}) scale({k})">{s}</g>'
LLENO, FINO = 'fill="@S"', 'stroke-width="1"'

# ---------- iconos pequeños (caja aprox. 16x16), usados dentro de otras figuras ----------
def _engrane(r=6):
    return "".join(f'<rect x="-1.6" y="{-r-2.4}" width="3.2" height="3.4" transform="rotate({a})" fill="@S"/>' for a in range(0, 360, 45)) + C(0, 0, r) + C(0, 0, r * .4)
def _estrella(n, r1, r2, giro=-90):
    return [((r1 if i % 2 == 0 else r2) * math.cos(math.radians(giro + 180 * i / n)), (r1 if i % 2 == 0 else r2) * math.sin(math.radians(giro + 180 * i / n))) for i in range(2 * n)]
def _reloj(): return C(0, 0, 8) + L("M0 -5V0L4 2") + "".join(f'<path d="M0 -8V-6.3" transform="rotate({a})"/>' for a in range(0, 360, 30))
def _sobre(lleno=False):
    return R(-8, -5.5, 16, 11, 0, LLENO if lleno else "") + P("M-8 -5.5L0 1L8 -5.5", 'fill="none"' + (' stroke="#fff"' if lleno else ""))
MINI = {
 "usuario": lambda: C(0, -4, 3.4) + P("M-7 7C-7 -1 7 -1 7 7Z"), "servicio": lambda: _engrane(5),
 "manual": lambda: P("M-7 5V-2Q-7 -4 -4 -5L1 -6Q2 -4 -1 -3H7Q8 -1.5 7 0H1H6Q7 1.5 6 2.6H1H5Q6 4 5 5Z"),
 "script": lambda: P("M-4 -7H6Q1 -3 4 0T3 7H-7Q-2 3 -5 0T-4 -7Z") + L("M-2 -4H2M-3 0H2M-2 4H2"),
 "enviar": lambda: _sobre(True), "recibir": lambda: _sobre(),
 "regla": lambda: R(-8, -6, 16, 12) + R(-8, -6, 16, 4, 0, LLENO) + L("M-8 2H8M-3 -2V6"),
 "mensaje": lambda f=False: _sobre(f), "temporizador": lambda f=False: _reloj(),
 "error": lambda f=False: G((-7, 7), (-3, -6), (2, 1), (7, -7), (3, 6), (-2, -1), e=LLENO if f else ""),
 "senal": lambda f=False: G((0, -7), (7, 5), (-7, 5), e=LLENO if f else ""),
 "escalamiento": lambda f=False: G((0, -7), (6, 7), (0, 1), (-6, 7), e=LLENO if f else ""),
 "compensacion": lambda f=False: G((-7, 0), (0, -5), (0, 5), e=LLENO if f else "") + G((0, 0), (7, -5), (7, 5), e=LLENO if f else ""),
 "condicional": lambda f=False: R(-6, -7, 12, 14) + L("M-4 -4H4M-4 -1H4M-4 2H4M-4 5H4"),
 "enlace": lambda f=False: G((-7, -3), (1, -3), (1, -7), (8, 0), (1, 7), (1, 3), (-7, 3), e=LLENO if f else ""),
 "cancelacion": lambda f=False: G((-7, -5), (-5, -7), (0, -2), (5, -7), (7, -5), (2, 0), (7, 5), (5, 7), (0, 2), (-5, 7), (-7, 5), (-2, 0), e=LLENO if f else ""),
 "multiple": lambda f=False: G(*[(7 * math.cos(math.radians(a)), 7 * math.sin(math.radians(a))) for a in range(-90, 270, 72)], e=LLENO if f else ""),
 "terminacion": lambda f=False: C(0, 0, 8.5, LLENO),
}
MARCAS = {"subproceso": R(-6, -6, 12, 12) + L("M0 -4V4M-4 0H4"), "bucle": L("M-2 5A5.5 5.5 0 1 1 3 4.6M-6 5H-1.5V0.8"),
          "paralela": L("M-4 -5V5M0 -5V5M4 -5V5"), "secuencial": L("M-5 -4H5M-5 0H5M-5 4H5"), "compensacion": MINI["compensacion"](),
          "adhoc": L("M-6 2Q-3 -5 0 0T6 -2")}

# ---------- catálogo: nombre -> (ancho, alto, texto dentro|abajo|arriba|propio, contorno, dibujo(w,h,opciones)) ----------
F = {}
def fig(nombre, w, h, texto="dentro", contorno="rect"):
    def deco(f): F[nombre] = (w, h, texto, contorno, f); return f
    return deco
def simple(nombre, w, h, f, texto="dentro", contorno="rect"): F[nombre] = (w, h, texto, contorno, f)
def _cil(w, h, o=None):
    a, b, k = w / 2, h / 2, min(12, h * .16)
    return P(f"M{-a} {-b+k}A{a} {k} 0 0 1 {a} {-b+k}V{b-k}A{a} {k} 0 0 1 {-a} {b-k}Z") + L(f"M{-a} {-b+k}A{a} {k} 0 0 0 {a} {-b+k}")
def _doc(w, h, o=None):
    a, b = w / 2, h / 2
    return P(f"M{-a} {-b}H{a}V{b-8}C{a*.4} {b-24} {-a*.3} {b+12} {-a} {b-4}Z")
def _caja(r=0): return lambda w, h, o: R(-w / 2, -h / 2, w, h, r)
def _hoja(w, h, o=None):
    a, b, k = w / 2, h / 2, min(12, w * .3)
    return P(f"M{-a} {-b}H{a-k}L{a} {-b+k}V{b}H{-a}Z") + L(f"M{a-k} {-b}V{-b+k}H{a}")
def _rombo(w, h, o=None): return G((0, -h / 2), (w / 2, 0), (0, h / 2), (-w / 2, 0))
def _persona(w, h, o=None): return C(0, -h / 2 + 7, 7) + L(f"M0 {-h/2+14}V{h/2-15}M{-w/2} {-h/2+23}H{w/2}M{-w/2+2} {h/2}L0 {h/2-15}L{w/2-2} {h/2}")
def _cubo(w, h, o=None):
    a, b, k = w / 2, h / 2, 12
    return R(-a, -b + k, w - k, h - k) + G((-a, -b + k), (-a + k, -b), (a, -b), (a - k, -b + k)) + G((a - k, -b + k), (a, -b), (a, b - k), (a - k, b))
def _nube(w, h, o=None):
    a, b = w / 2, h / 2
    return P(f"M{-a*.55} {b}C{-a*1.2} {b} {-a*1.15} {-b*.15} {-a*.62} {-b*.1}C{-a*.6} {-b*1.05} {a*.1} {-b*1.3} {a*.28} {-b*.5}C{a*.85} {-b*.75} {a*1.0} {-b*.05} {a*.72} {b*.1}C{a*1.15} {b*.3} {a*1.05} {b} {a*.6} {b}Z")

# Flujo (ISO 5807) y análisis de proceso (ASME)
simple("proceso", 150, 60, _caja()); simple("terminador", 140, 48, lambda w, h, o: R(-w/2, -h/2, w, h, h/2))
simple("decision", 160, 96, _rombo, contorno="rombo"); simple("documento", 150, 70, _doc); simple("base_datos", 130, 80, _cil)
simple("datos", 160, 60, lambda w, h, o: G((-w/2+18, -h/2), (w/2, -h/2), (w/2-18, h/2), (-w/2, h/2)), contorno="paralelogramo")
simple("subproceso", 160, 60, lambda w, h, o: R(-w/2, -h/2, w, h) + L(f"M{-w/2+10} {-h/2}V{h/2}M{w/2-10} {-h/2}V{h/2}"))
simple("preparacion", 160, 60, lambda w, h, o: G((-w/2, 0), (-w/2+20, -h/2), (w/2-20, -h/2), (w/2, 0), (w/2-20, h/2), (-w/2+20, h/2)))
simple("multidocumento", 150, 78, lambda w, h, o: en(8, -8, _doc(w-16, h-16)) + en(0, 0, _doc(w-16, h-16)) + en(-8, 8, _doc(w-16, h-16)))
simple("entrada_manual", 150, 64, lambda w, h, o: G((-w/2, -h/2+16), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)))
simple("operacion_manual", 160, 60, lambda w, h, o: G((-w/2, -h/2), (w/2, -h/2), (w/2-22, h/2), (-w/2+22, h/2)))
simple("pantalla", 160, 60, lambda w, h, o: P(f"M{-w/2} 0L{-w/2+24} {-h/2}H{w/2-20}Q{w/2} {-h/2} {w/2} 0T{w/2-20} {h/2}H{-w/2+24}Z"))
simple("datos_almacenados", 150, 60, lambda w, h, o: P(f"M{-w/2+12} {-h/2}H{w/2}Q{w/2-16} 0 {w/2} {h/2}H{-w/2+12}Q{-w/2-10} 0 {-w/2+12} {-h/2}Z"))
simple("almacen_interno", 140, 70, lambda w, h, o: R(-w/2, -h/2, w, h) + L(f"M{-w/2+12} {-h/2}V{h/2}M{-w/2} {-h/2+12}H{w/2}"))
simple("bucle_inicio", 150, 54, lambda w, h, o: G((-w/2, h/2), (-w/2, -h/2+14), (-w/2+14, -h/2), (w/2-14, -h/2), (w/2, -h/2+14), (w/2, h/2)))
simple("bucle_fin", 150, 54, lambda w, h, o: G((-w/2, -h/2), (w/2, -h/2), (w/2, h/2-14), (w/2-14, h/2), (-w/2+14, h/2), (-w/2, h/2-14)))
simple("conector", 36, 36, lambda w, h, o: C(0, 0, w/2), contorno="elipse")
simple("conector_pagina", 44, 48, lambda w, h, o: G((-w/2, -h/2), (w/2, -h/2), (w/2, h/2-16), (0, h/2), (-w/2, h/2-16)))
simple("anotacion", 160, 50, lambda w, h, o: R(-w/2, -h/2, w, h, 0, 'fill="none" stroke="none"') + L(f"M{-w/2+12} {-h/2}H{-w/2}V{h/2}H{-w/2+12}"))
simple("asme_operacion", 44, 44, lambda w, h, o: C(0, 0, w/2), "abajo", "elipse"); simple("asme_inspeccion", 42, 42, _caja(), "abajo")
simple("asme_transporte", 52, 42, lambda w, h, o: G((-w/2, -9), (4, -9), (4, -h/2), (w/2, 0), (4, h/2), (4, 9), (-w/2, 9)), "abajo")
simple("asme_demora", 46, 42, lambda w, h, o: P(f"M{-w/2} {-h/2}H0A{w/2} {h/2} 0 0 1 0 {h/2}H{-w/2}Z"), "abajo")
simple("asme_almacen", 48, 42, lambda w, h, o: G((-w/2, -h/2), (w/2, -h/2), (0, h/2)), "abajo")
simple("asme_combinada", 44, 44, lambda w, h, o: R(-w/2, -h/2, w, h) + C(0, 0, w/2), "abajo")
# BPMN 2.0
@fig("evento", 38, 38, "abajo", "elipse")
def _evento(w, h, o):
    clase, r = o.get("clase", "inicio"), w / 2
    dash = 'stroke-dasharray="4 3"' if o.get("no_interrumpe") else ""
    s = C(0, 0, r, 'stroke-width="3.6"' if clase == "fin" else dash)
    if clase == "intermedio": s += C(0, 0, r - 3.5, dash)
    lanza = clase == "fin" or o.get("lanza", False)
    return s + (en(0, 0, f"<g {FINO}>{MINI[o['tipo']](lanza)}</g>", 1.05) if o.get("tipo") else "")
@fig("tarea", 150, 72)
def _tarea(w, h, o):
    s = R(-w/2, -h/2, w, h, 9, 'stroke-width="3.4"' if o.get("llamada") else "")
    if o.get("tipo"): s += en(-w/2 + 15, -h/2 + 14, f"<g {FINO}>{MINI[o['tipo']]()}</g>")
    m = o.get("marcas", []); m = [m] if isinstance(m, str) else m
    return s + "".join(en((i - (len(m) - 1) / 2) * 18, h/2 - 9, MARCAS[k]) for i, k in enumerate(m))
@fig("compuerta", 52, 52, "arriba", "rombo")
def _compuerta(w, h, o):
    g = {"exclusiva": P("M-8 -9L8 9M8 -9L-8 9", 'stroke-width="3.6"'), "paralela": P("M0 -12V12M-12 0H12", 'stroke-width="3.6"'),
         "inclusiva": C(0, 0, 11, 'fill="none" stroke-width="3"'), "compleja": P("M0 -12V12M-12 0H12M-8 -8L8 8M8 -8L-8 8", 'stroke-width="2.8"'),
         "eventos": C(0, 0, 14) + C(0, 0, 11) + MINI["multiple"]()}
    return _rombo(w, h) + g[o.get("tipo", "exclusiva")]
simple("objeto_datos", 40, 52, _hoja, "abajo"); simple("almacen_datos", 56, 48, _cil, "abajo")
# UML
simple("actor", 36, 62, _persona, "abajo"); simple("caso_uso", 160, 64, lambda w, h, o: E(w/2, h/2), contorno="elipse")
simple("actividad", 150, 54, _caja(14)); simple("estado", 150, 60, _caja(14)); simple("objeto", 150, 54, _caja())
simple("inicial", 22, 22, lambda w, h, o: C(0, 0, w/2, LLENO), "abajo", "elipse")
simple("final", 28, 28, lambda w, h, o: C(0, 0, w/2) + C(0, 0, w/2 - 5, LLENO), "abajo", "elipse")
simple("final_flujo", 28, 28, lambda w, h, o: C(0, 0, w/2) + L("M-9 -9L9 9M9 -9L-9 9"), "abajo", "elipse")
simple("historial", 30, 30, lambda w, h, o: C(0, 0, w/2) + T(0, 5, "H*" if o.get("profundo") else "H", 13), "abajo", "elipse")
simple("barra", 120, 8, lambda w, h, o: R(-w/2, -h/2, w, h, 2, LLENO), "abajo"); simple("fusion", 40, 40, _rombo, "abajo", "rombo")
simple("senal_enviar", 160, 54, lambda w, h, o: G((-w/2, -h/2), (w/2-20, -h/2), (w/2, 0), (w/2-20, h/2), (-w/2, h/2)))
simple("senal_recibir", 160, 54, lambda w, h, o: G((-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2), (-w/2+20, 0)))
simple("nota", 160, 60, _hoja); simple("nodo", 170, 90, _cubo); simple("artefacto", 150, 60, lambda w, h, o: R(-w/2, -h/2, w, h) + en(w/2-13, -h/2+14, _hoja(12, 16)))
simple("componente", 170, 70, lambda w, h, o: R(-w/2, -h/2, w, h) + en(w/2-16, -h/2+15, R(-7, -8, 15, 16) + R(-11, -5, 8, 4) + R(-11, 1, 8, 4)))
simple("paquete", 170, 80, lambda w, h, o: R(-w/2, -h/2, w*.42, 16) + R(-w/2, -h/2+16, w, h-16))
simple("interfaz", 24, 24, lambda w, h, o: C(0, 0, w/2), "abajo", "elipse")
simple("frontera", 52, 40, lambda w, h, o: C(6, 0, 19) + L("M-26 -18V18M-26 0H-13"), "abajo")
simple("control", 40, 44, lambda w, h, o: C(0, 3, 19) + L("M5 -21L-2 -16L5 -11"), "abajo"); simple("entidad_uml", 40, 42, lambda w, h, o: C(0, -1, 19) + L("M-19 20H19"), "abajo")
# DFD, ER de Chen
simple("dfd_entidad", 140, 60, lambda w, h, o: (R(-w/2+5, -h/2+5, w, h, 0, LLENO) if o.get("sombra") else "") + R(-w/2, -h/2, w, h))
simple("dfd_proceso", 150, 84, lambda w, h, o: R(-w/2, -h/2, w, h, 12) + L(f"M{-w/2} {-h/2+22}H{w/2}") + T(0, -h/2+16, o.get("num", ""), 12, negrita=True))
simple("dfd_burbuja", 112, 112, lambda w, h, o: C(0, 0, w/2) + T(0, -h/2+20, o.get("num", ""), 12, negrita=True), contorno="elipse")
simple("dfd_almacen", 170, 44, lambda w, h, o: P(f"M{w/2} {-h/2}H{-w/2}V{h/2}H{w/2}") + L(f"M{-w/2+34} {-h/2}V{h/2}") + T(-w/2+17, 5, o.get("num", ""), 12, negrita=True))
simple("er_entidad", 140, 54, lambda w, h, o: R(-w/2, -h/2, w, h) + (R(-w/2+4, -h/2+4, w-8, h-8) if o.get("debil") else ""))
simple("er_relacion", 150, 84, lambda w, h, o: _rombo(w, h) + (_rombo(w-16, h-10) if o.get("debil") else ""), contorno="rombo")
simple("er_atributo", 124, 46, lambda w, h, o: E(w/2, h/2, 'stroke-dasharray="5 4"' if o.get("derivado") else "") + (E(w/2-4, h/2-4) if o.get("multivaluado") else ""), contorno="elipse")
# C4
simple("c4_persona", 190, 130, lambda w, h, o: R(-w/2, -h/2+34, w, h-34, 22) + C(0, -h/2+21, 21)); simple("c4_sistema", 210, 110, _caja(6)); simple("c4_contenedor", 210, 110, _caja(6)); simple("c4_componente", 210, 100, _caja(6))
```
