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
            f'{" font-weight=\"700\"" if negrita else ""} {extra}>{html.escape(str(t))}</text>')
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
simple("c4_bd", 200, 124, _cil); simple("c4_cola", 220, 100, lambda w, h, o: P(f"M{-w/2+12} {-h/2}H{w/2-12}A12 {h/2} 0 0 1 {w/2-12} {h/2}H{-w/2+12}A12 {h/2} 0 0 1 {-w/2+12} {-h/2}Z") + L(f"M{w/2-12} {-h/2}A12 {h/2} 0 0 0 {w/2-12} {h/2}"))
simple("c4_web", 210, 124, lambda w, h, o: R(-w/2, -h/2, w, h, 6) + L(f"M{-w/2} {-h/2+18}H{w/2}") + "".join(C(-w/2+12+i*11, -h/2+9, 3, LLENO) for i in range(3)))
simple("c4_movil", 130, 170, lambda w, h, o: R(-w/2, -h/2, w, h, 14) + L(f"M{-w/2} {-h/2+16}H{w/2}M{-w/2} {h/2-18}H{w/2}") + C(0, h/2-9, 4))
# ArchiMate: esquinas rectas = estructura, redondas = comportamiento, cortadas = motivación
@fig("archimate", 160, 64)
def _archi(w, h, o):
    a, b, asp, k = w/2, h/2, o.get("aspecto", "estructura"), 9
    s = R(-a, -b, w, h, 12) if asp == "comportamiento" else R(-a, -b, w, h) if asp != "motivacion" else \
        G((-a+k, -b), (a-k, -b), (a, -b+k), (a, b-k), (a-k, b), (-a+k, b), (-a, b-k), (-a, -b+k))
    ic = {"actor": lambda: en(0, 0, f"<g stroke-width='2.6'>{_persona(26, 46)}</g>", .36), "rol": lambda: P("M-5 -4H5A3 4 0 0 1 5 4H-5A3 4 0 0 1 -5 -4Z") + L("M5 -4A3 4 0 0 0 5 4"),
          "proceso": lambda: MINI["enlace"](), "funcion": lambda: G((-6, 7), (-6, -3), (0, -7), (6, -3), (6, 7), (0, 3)), "servicio": lambda: R(-8, -4.5, 16, 9, 4.5),
          "objeto": lambda: R(-7, -6, 14, 12) + L("M-7 -2H7"), "componente": lambda: R(-4, -7, 11, 14) + R(-8, -4, 7, 3) + R(-8, 1, 7, 3), "interfaz": lambda: L("M-8 0H-1") + C(3, 0, 4),
          "nodo": lambda: en(0, 0, f"<g stroke-width='2.4'>{_cubo(34, 34)}</g>", .42), "dispositivo": lambda: R(-7, -6, 14, 9, 2) + L("M-4 3L-7 7H7L4 3"), "evento": lambda: P("M-8 -4.5H4A4.5 4.5 0 0 1 4 4.5H-8L-4 0Z"),
          "objetivo": lambda: C(0, 0, 7) + C(0, 0, 4) + C(0, 0, 1.4, LLENO), "requisito": lambda: G((-4, -4), (8, -4), (4, 4), (-8, 4)), "artefacto": lambda: _hoja(12, 15)}
    return s + (en(a - 14, -b + 13, f"<g {FINO}>{ic[o['tipo']]()}</g>") if o.get("tipo") else "")
# Árbol de decisión y PERT/CPM
simple("arbol_decision", 44, 44, _caja(), "abajo"); simple("arbol_azar", 44, 44, lambda w, h, o: C(0, 0, w/2), "abajo", "elipse")
simple("arbol_resultado", 44, 44, lambda w, h, o: G((-w/2, 0), (w/2, -h/2), (w/2, h/2)), "abajo")
@fig("pert", 150, 84, "propio")
def _pert(w, h, o):
    a, b = w/2, h/2; s = R(-a, -b, w, h) + L(f"M{-a} {-b+24}H{a}M{-a} {b-24}H{a}M{-w/6} {-b}V{-b+24}M{w/6} {-b}V{-b+24}M{-w/6} {b-24}V{b}M{w/6} {b-24}V{b}") + T(0, 5, o["_t"], 13, negrita=True)
    return s + "".join(T(w/3*(i % 3 - 1), -b+17 if i < 3 else b-7, o.get(k, ""), 12) for i, k in enumerate(("ip", "dur", "fp", "it", "holgura", "ft")))
# Mapa de flujo de valor (VSM)
@fig("vsm_proceso", 130, 70, "propio")
def _vsmp(w, h, o):
    d = o.get("datos", []); h0 = 62; y = -h/2
    s = R(-w/2, y, w, h0) + T(0, y + 25, o["_t"], 13, negrita=True) + en(-12 if o.get("operadores") else 0, y + 44, C(0, -4, 4) + L("M-9 5Q0 -5 9 5"))
    s += T(12, y + 50, o["operadores"], 12) if o.get("operadores") else ""
    for i, t in enumerate(d): s += R(-w/2, y + h0 + i*20, w, 20) + T(-w/2 + 7, y + h0 + 14 + i*20, t, 11, "start")
    return s
simple("vsm_inventario", 54, 48, lambda w, h, o: G((0, -h/2), (w/2, h/2), (-w/2, h/2)) + T(0, h/2-8, "I", 18, negrita=True), "abajo")
simple("vsm_externo", 140, 90, lambda w, h, o: G((-w/2, h/2), (-w/2, -h/2+22), (-w/6, -h/2), (-w/6, -h/2+22), (w/6, -h/2), (w/6, -h/2+22), (w/2, -h/2), (w/2, h/2)))
simple("vsm_kaizen", 150, 92, lambda w, h, o: G(*[(x*w/2, y*h/2) for x, y in _estrella(14, 1, .8)]))
simple("vsm_supermercado", 40, 66, lambda w, h, o: L(f"M{-w/2} {-h/2}H{w/2}V{h/2}H{-w/2}M{-w/2} {-h/6}H{w/2}M{-w/2} {h/6}H{w/2}"), "abajo")
simple("vsm_kanban", 60, 40, lambda w, h, o: P(f"M{-w/2} {-h/2}H{w/2-12}L{w/2} {-h/2+12}V{h/2}H{-w/2}Z"), "abajo")
# Infraestructura y negocio (iconos genéricos, sin marcas registradas)
def icono(n, f, w=56, h=52): F[n] = (w, h, "abajo", "rect", f)
icono("servidor", lambda w, h, o: "".join(R(-22, -26+i*18, 44, 16, 2) + C(-14, -18+i*18, 2, LLENO) + L(f"M-6 {-18+i*18}H16") for i in range(3)), 44)
icono("nube", _nube, 84, 54); icono("persona", lambda w, h, o: C(0, -13, 11) + P("M-22 25C-22 -4 22 -4 22 25Z"), 46)
icono("cortafuegos", lambda w, h, o: R(-26, -22, 52, 44) + L("M-26 -7.5H26M-26 7.5H26M-9 -22V-7.5M9 -22V-7.5M-18 -7.5V7.5M0 -7.5V7.5M18 -7.5V7.5M-9 7.5V22M9 7.5V22"), 52, 44)
icono("enrutador", lambda w, h, o: C(0, 0, 24) + L("M-17 0H-5M-9 -4L-5 0L-9 4M17 0H5M9 -4L5 0L9 4M0 -5V-17M-4 -13L0 -17L4 -13M0 5V17M-4 13L0 17L4 13"), 48, 48)
icono("conmutador", lambda w, h, o: R(-30, -17, 60, 34, 3) + L("M-20 -6H16M11 -11L17 -6L11 -1M20 7H-16M-11 2L-17 7L-11 12"), 60, 34)
icono("balanceador", lambda w, h, o: C(0, 0, 24) + L("M-15 0H-4M-4 0L10 -11M-4 0H13M-4 0L10 11M5 -12L11 -12L9 -6M9 -4L14 0L9 4M5 12L11 12L9 6"), 48, 48)
icono("portatil", lambda w, h, o: R(-21, -20, 42, 28, 3) + R(-16, -15, 32, 18) + P("M-21 8H21L29 18H-29Z"), 58, 40)
icono("movil", lambda w, h, o: R(-14, -26, 28, 52, 5) + R(-10, -20, 20, 35) + C(0, 20, 2.4, LLENO), 28)
icono("internet", lambda w, h, o: C(0, 0, 24) + L("M-24 0H24M0 -24V24M0 -24C-15 -10 -15 10 0 24M0 -24C15 -10 15 10 0 24M-21 -12H21M-21 12H21"), 48, 48)
icono("cola", lambda w, h, o: R(-30, -15, 60, 30, 4) + "".join(R(-24+i*16.5, -9, 13, 18) for i in range(3)), 60, 30)
icono("bd", _cil, 48, 52); icono("engranaje", lambda w, h, o: en(0, 0, _engrane(6), 2.7), 48, 48)
icono("candado", lambda w, h, o: L("M-10 -4V-13A10 10 0 0 1 10 -13V-4") + R(-17, -4, 34, 27, 4) + C(0, 7, 3.4, LLENO) + L("M0 8V15"), 36, 48)
icono("correo", lambda w, h, o: en(0, 0, f"<g stroke-width='.6'>{_sobre()}</g>", 3.2), 52, 36); icono("reloj", lambda w, h, o: en(0, 0, f"<g stroke-width='.6'>{_reloj()}</g>", 2.9), 48, 48)
icono("contenedor", lambda w, h, o: R(-28, -18, 56, 36, 2) + L("M-19 -11V11M-9.5 -11V11M0 -11V11M9.5 -11V11M19 -11V11"), 56, 36)
icono("api", lambda w, h, o: G((-14, -24), (14, -24), (28, 0), (14, 24), (-14, 24), (-28, 0)) + T(0, 5, "API", 14, negrita=True), 56, 48)
icono("edificio", lambda w, h, o: R(-18, -26, 36, 52) + "".join(R(x, y, 7, 7) for x in (-12, 5) for y in (-20, -8, 4)) + R(-4, 15, 8, 11), 36)
icono("fabrica", lambda w, h, o: G((-28, 24), (-28, -4), (-12, -16), (-12, -4), (4, -16), (4, -4), (14, -4), (16, -26), (23, -26), (25, 24)) + "".join(R(x, 6, 8, 8) for x in (-20, -5, 10)), 56, 52)
icono("camion", lambda w, h, o: R(-30, -18, 38, 28) + P("M8 -8H20L30 2V10H8Z") + C(-18, 12, 6) + C(18, 12, 6), 60, 38)
icono("carrito", lambda w, h, o: P("M-26 -20H-18L-10 8H16L24 -12H-15.5", 'fill="none"') + C(-6, 17, 4) + C(12, 17, 4), 54, 44)
icono("tarjeta_pago", lambda w, h, o: R(-28, -18, 56, 36, 4) + R(-28, -10, 56, 8, 0, LLENO) + L("M-21 8H-4"), 56, 36)
icono("grafica", lambda w, h, o: L("M-24 -22V22H26") + R(-16, 2, 9, 20) + R(-2, -8, 9, 30) + R(12, -18, 9, 40), 52, 46)
icono("ia", lambda w, h, o: R(-18, -18, 36, 36, 5) + L("M-10 -18V-26M0 -18V-26M10 -18V-26M-10 18V26M0 18V26M10 18V26M-18 -10H-26M-18 0H-26M-18 10H-26M18 -10H26M18 0H26M18 10H26") + T(0, 6, "IA", 16, negrita=True), 52, 52)
# Cajas con compartimentos
def _filas(o):
    if "columnas" in o: return [[(f"{(m or ''):<3}", n, t) for m, n, t in o["columnas"]]]
    return [g for g in (o.get("atributos", []), o.get("metodos", [])) if g]
@fig("clase", 170, 40, "propio")
def _clase(w, h, o):
    est = o.get("estereotipo"); y = -h/2; k = 42 if est else 28
    s = R(-w/2, y, w, h) + (T(0, y + 16, f"«{est}»", 11) if est else "")
    s += T(0, y + k - 9, o["_t"], 14, negrita=True, extra='font-style="italic"' if o.get("abstracta") else 'text-decoration="underline"' if o.get("instancia") else ""); y += k
    for grupo in _filas(o):
        s += L(f"M{-w/2} {y}H{w/2}")
        for i, t in enumerate(grupo):  # prefijos: '/' abstracto (cursiva), '_' estático (subrayado)
            ex = 'font-style="italic"' if t[0] == "/" else 'text-decoration="underline"' if t[0] == "_" else ""
            s += T(-w/2 + 9, y + 17 + i*18, t.lstrip("/_") if ex else t, 12, "start", extra=ex)
        y += 18 * len(grupo) + 8
    return s
@fig("tabla", 190, 40, "propio")
def _tabla(w, h, o):
    y = -h/2; s = R(-w/2, y, w, h, 0, 'fill="#fff"') + R(-w/2, y, w, 28) + T(0, y + 19, o["_t"], 13, negrita=True)
    for i, (m, n, t) in enumerate(o.get("columnas", [])):
        yy = y + 45 + i*20
        s += T(-w/2 + 8, yy, m, 10, "start", True, color="@S") + T(-w/2 + 54, yy, n, 12, "start", "PK" in (m or "")) + T(w/2 - 8, yy, t, 11, "end", color="#475569")
    return s + L(f"M{-w/2+48} {y+28}V{h/2}")

# ---------- líneas: tipo -> (guion, marca de origen, marca de destino) ----------
TIPOS = {"flujo": ("", "", "llena"), "linea": ("", "", ""), "asociacion": ("", "", ""), "navegable": ("", "", "abierta"), "bidireccional": ("", "llena", "llena"),
 "herencia": ("", "", "hueca"), "realizacion": ("7 4", "", "hueca"), "dependencia": ("7 4", "", "abierta"), "agregacion": ("", "rombo", ""), "composicion": ("", "rombo_lleno", ""),
 "mensaje": ("7 4", "circulo", "hueca"), "asociacion_datos": ("2 4", "", "abierta"), "punteada": ("2 4", "", ""), "predeterminado": ("", "barra", "llena"), "condicional": ("", "rombo", "llena"),
 "er": ("", "", ""), "er_no_identificante": ("7 4", "", ""), "asignacion": ("", "punto", "llena"), "acceso": ("2 4", "", "abierta"), "servicio": ("", "", "abierta"), "flujo_info": ("7 4", "", "llena"),
 "doble": ("", "", ""), "empuje": ("12 6", "", "llena"), "electronica": ("", "", "llena")}
CARD = {"1": ("uno", "uno2"), "0..1": ("uno", "cero"), "1..*": ("pata", "uno3"), "0..*": ("pata", "cero2")}
def marca(k, x, y, ux, uy, color, fondo="#fff"):
    """Dibuja el remate en (x,y); (ux,uy) apunta hacia afuera de la figura tocada."""
    if not k: return ""
    ang = math.degrees(math.atan2(uy, ux)); g = {
      "llena": f'<path d="M0 0L12 -5V5Z" fill="{color}"/>', "hueca": f'<path d="M0 0L15 -8V8Z" fill="{fondo}"/>', "abierta": '<path d="M12 -6L0 0L12 6" fill="none"/>',
      "rombo": f'<path d="M0 0L10 -6L20 0L10 6Z" fill="{fondo}"/>', "rombo_lleno": f'<path d="M0 0L10 -6L20 0L10 6Z" fill="{color}"/>', "circulo": f'<circle cx="5" r="4.5" fill="{fondo}"/>',
      "punto": f'<circle cx="4" r="4" fill="{color}"/>', "barra": '<path d="M9 6L15 -6"/>', "uno": '<path d="M8 -7V7"/>', "uno2": '<path d="M14 -7V7"/>', "uno3": '<path d="M18 -7V7"/>',
      "pata": '<path d="M0 -7L13 0L0 7" fill="none"/>', "cero": f'<circle cx="17" r="5" fill="{fondo}"/>', "cero2": f'<circle cx="19" r="5" fill="{fondo}"/>'}[k]
    return f'<g data-m="{k}" transform="translate({x:.1f} {y:.1f}) rotate({ang:.0f})" stroke="{color}" stroke-width="1.6">{g}</g>'

def choca(a, b, m=0): return a[0] < b[2] - m and b[0] < a[2] - m and a[1] < b[3] - m and b[1] < a[3] - m
def caja_seg(p, q): return (min(p[0], q[0]), min(p[1], q[1]), max(p[0], q[0]), max(p[1], q[1]))
def seg_rect(p, q, r, m=1):
    if p[0] == q[0] or p[1] == q[1]: s = caja_seg(p, q); return s[0] < r[2]-m and s[2] > r[0]+m and s[1] < r[3]-m and s[3] > r[1]+m
    return any(r[0]+m < p[0]+(q[0]-p[0])*i/40 < r[2]-m and r[1]+m < p[1]+(q[1]-p[1])*i/40 < r[3]-m for i in range(41))
def cruzan(a, b, c, d):
    o = lambda p, q, r: (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
    return o(a, b, c) * o(a, b, d) < -1e-6 and o(c, d, a) * o(c, d, b) < -1e-6
def solapan(a, b, c, d):
    for i, j in ((0, 1), (1, 0)):
        if a[i] == b[i] and c[i] == d[i] and abs(a[i]-c[i]) < 5: return min(max(a[j], b[j]), max(c[j], d[j])) - max(min(a[j], b[j]), min(c[j], d[j])) > 3
    return False
LADO = {"arr": (0, -1), "aba": (0, 1), "izq": (-1, 0), "der": (1, 0)}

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
    def guardar(s, ruta, png=True, drawio=False):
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
        elif nav:
            with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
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
            s.celda(k, f"shape=umlFrame;whiteSpace=nowrap;width={ancho(k, 12, True)+22:.0f};height=20;fillColor=#F1F5F9;swimlaneFillColor=none;strokeColor={LINEA};strokeWidth=1.5;container=0;align=left;verticalAlign=top;spacing=0;spacingLeft=8;spacingTop=-3;pointerEvents=0;" + s.letra(12, True), (a, y, b-a, y2-y))
            for i, (g, yy) in enumerate(gu):
                if i: s.linea([(a, yy), (b, yy)], dash="8 5", sw=1.5)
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
        for a, y, b, y2, k, gu in q["marcos"]:
            for i, (g, yy) in enumerate(gu):
                if g: s.texto(dict(t=f"[{g}]", x=a + (11 if i else ancho(k, 12, True) + 31), y=yy+15, fs=12, anc="start", b=False, i=False, u=False, c=TINTA), fondo=True)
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
