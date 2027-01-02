#!/usr/bin/env python3
"""Genera cuadros 9:16 con nano-banana-pro (kie.ai). Uso: generar_escenas.py <lote.json> [nombre ...]
El primer cuadro del lote fija el decorado y se usa de referencia para el resto. No repite los que ya existen."""
import json, os, sys, threading, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
CANDADO = threading.Lock()
TAREAS = (sys.argv[1] if len(sys.argv) > 1 else "x.json").replace(".json", "_tareas.json")  # un archivo por lote
BARATO = os.environ.get("BARATO") == "1"  # nano-banana-edit, bastante más barato
FORMATO = os.environ.get("FORMATO", "9:16")
API = "https://api.kie.ai/api/v1/jobs/"
def api(ruta, body=None):
    r = urllib.request.Request(API + ruta, json.dumps(body).encode() if body else None,
                               {"Authorization": "Bearer dummy", "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=60))
def crear(nombre, prompt, refs):
    # las tareas pedidas quedan en <lote>_tareas.json: si se corta, se retoman sin pagar de nuevo
    with CANDADO:
        T = json.load(open(TAREAS)) if os.path.exists(TAREAS) else {}
        tid = T.get(nombre)
        if not tid:
            if BARATO: cuerpo = {"model": "google/nano-banana-edit", "input": {"prompt": prompt, "image_urls": refs, "image_size": FORMATO, "output_format": "png"}}
            else: cuerpo = {"model": "nano-banana-pro", "input": {"prompt": prompt, "image_input": refs, "aspect_ratio": FORMATO, "resolution": "2K", "output_format": "png"}}
            d = api("createTask", cuerpo)
            if d.get("code") != 200: print("ERROR", nombre, d, flush=True); return None
            tid = T[nombre] = d["data"]["taskId"]; json.dump(T, open(TAREAS, "w"), indent=1)
    for _ in range(int(os.environ.get("INTENTOS", 100))):
        time.sleep(5); q = api("recordInfo?taskId=" + tid)["data"]
        if q["state"] == "success":
            url = json.loads(q["resultJson"])["resultUrls"][0]
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            open(f"escenas/{nombre}.png", "wb").write(urllib.request.urlopen(req, timeout=120).read())
            print("ok", nombre, flush=True); return url
        if q["state"] == "fail":
            print("FALLO", nombre, q.get("failMsg"), flush=True)
            with CANDADO: T = json.load(open(TAREAS)); T.pop(nombre, None); json.dump(T, open(TAREAS, "w"), indent=1)
            return None
    print("SIN TERMINAR", nombre, tid, flush=True)
if __name__ == "__main__":
    L = json.load(open(sys.argv[1])); solo = sys.argv[2:]
    urls_f = sys.argv[1].replace(".json", "_urls.json")
    urls = json.load(open(urls_f)) if os.path.exists(urls_f) else {}
    cs = L["cuadros"]; primero = cs[0]["nombre"]
    def uno(c):
        refs = [L["refs"][r] for r in c["refs"]] + ([urls[primero]] if c["nombre"] != primero else [])
        p = L["estilo"] + " SETTING: " + L["decorado"] + " SCENE: " + c["escena"]
        if c["nombre"] != primero: p += " The LAST reference image shows this same room: keep its wall colour, furniture and line style, but use the new camera framing described."
        return c["nombre"], crear(c["nombre"], p, refs)
    pend = [c for c in cs if (c["nombre"] in solo if solo else not os.path.exists(f"escenas/{c['nombre']}.png"))]
    if any(c["nombre"] == primero for c in pend):
        urls[primero] = uno(cs[0])[1]; pend = [c for c in pend if c["nombre"] != primero]
        json.dump(urls, open(urls_f, "w"), indent=1)
    if not urls.get(primero): raise SystemExit("sin cuadro de decorado")
    with ThreadPoolExecutor(5) as ex: urls.update({n: u for n, u in ex.map(uno, pend) if u})
    json.dump(urls, open(urls_f, "w"), indent=1)
