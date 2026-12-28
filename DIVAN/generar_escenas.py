#!/usr/bin/env python3
"""Genera cuadros 9:16 con nano-banana-pro (kie.ai). Uso: generar_escenas.py <lote.json> [nombre ...]
El primer cuadro del lote fija el decorado y se usa de referencia para el resto. No repite los que ya existen."""
import json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
API = "https://api.kie.ai/api/v1/jobs/"
def api(ruta, body=None):
    r = urllib.request.Request(API + ruta, json.dumps(body).encode() if body else None,
                               {"Authorization": "Bearer dummy", "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=60))
def crear(nombre, prompt, refs):
    d = api("createTask", {"model": "nano-banana-pro", "input": {"prompt": prompt, "image_input": refs,
            "aspect_ratio": "9:16", "resolution": "2K", "output_format": "png"}})
    if d.get("code") != 200: raise SystemExit(f"{nombre}: {d}")
    tid = d["data"]["taskId"]
    for _ in range(100):
        time.sleep(5); q = api("recordInfo?taskId=" + tid)["data"]
        if q["state"] == "success":
            url = json.loads(q["resultJson"])["resultUrls"][0]
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            open(f"escenas/{nombre}.png", "wb").write(urllib.request.urlopen(req, timeout=120).read())
            print("ok", nombre, flush=True); return url
        if q["state"] == "fail": print("FALLO", nombre, q.get("failMsg"), flush=True); return None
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
