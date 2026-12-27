"""Regenera los ejemplos del motor (SVG, PNG y draw.io) en esta carpeta.

    python ejemplos/generar.py            todos
    python ejemplos/generar.py 03-bpmn    solo los indicados

Los .mmd se generan aparte con Mermaid (ver README).
"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
ENTORNO = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
               PYTHONPATH=str(AQUI.parent / "generar-diagramas" / "scripts"))


def ejecutar(archivo):
    r = subprocess.run([sys.executable, archivo.name], cwd=AQUI, env=ENTORNO, capture_output=True, text=True, encoding="utf-8")
    return r.returncode, (r.stdout + r.stderr).strip()


archivos = [AQUI / f"{n}.py" for n in sys.argv[1:]] or sorted(AQUI.glob("[0-9]*.py"))
with ThreadPoolExecutor(4) as grupo:
    resultados = list(grupo.map(ejecutar, archivos))
for _, salida in resultados:
    print(salida)
sys.exit(any(codigo or "FALLO" in salida for codigo, salida in resultados))
