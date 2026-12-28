# Motor, parte 2 de 9

Código para copiar sin cambios. No se ejecuta por separado: lo une el comando de la sección 4 de `SKILL.md`.

<!-- MOTOR 2/9 57246b9c573fc125 -->
```python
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

```
