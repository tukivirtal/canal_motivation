#!/usr/bin/env python3
"""Arma los shorts de El Diván 2.0 a partir de shorts.json.
Uso: python3 armar_divan.py [id ...]   -> salida/<id>.mp4
Necesita la clave de ElevenLabs (la inyecta el proxy del entorno)."""
import base64, json, os, random, subprocess, sys, shutil, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__)); os.chdir(AQUI)
W, H, FPS = 1080, 1920, 30
VOCES = {"DOCTOR": "HQpgMW8Ge2z0VbRObe6q", "JUAN": "xMJx4r6gDNw8TRLAPrI7", "MARIA": "ApVAuUin4poWzufuvK44",
         "FABRICIO": "sZZQhJBoI66hYDRWpJqm", "JULI": "FATQNOPvjI2pMF1A8M2D"}
FONDO = (245, 230, 211)
PAUSA, PAUSA_REMATE, COLA = 0.18, 0.45, 0.9
SIN_CARTEL = os.environ.get("SIN_CARTEL") == "1"  # versión TikTok: sin cartel arriba
FUENTE_CARTEL = os.path.join(AQUI, "fuentes", "Inter-ExtraBold.otf")

def run(cmd):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if r.returncode: raise SystemExit(r.stderr[-2000:])
    return r.stdout

def dur(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))

def tts(personaje, texto, destino):
    """Voz con tiempos por palabra (cacheada en disco para no gastar caracteres de nuevo)."""
    if os.path.exists(destino + ".json"):
        return json.load(open(destino + ".json"))
    body = json.dumps({"text": texto, "model_id": "eleven_multilingual_v2", "language_code": "es",
                       "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0.2}}).encode()
    req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOCES[personaje]}/with-timestamps"
                                 "?output_format=mp3_44100_128", body,
                                 {"xi-api-key": "proxy-injected", "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=120))
    open(destino + ".mp3", "wb").write(base64.b64decode(d["audio_base64"]))
    a = d["alignment"]; pal, cur, s, e = [], "", 0, 0
    for c, t0, t1 in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
        if c.isspace():
            if cur: pal.append({"w": cur, "s": s, "e": e}); cur = ""
            continue
        if not cur: s = t0
        cur += c; e = t1
    if cur: pal.append({"w": cur, "s": s, "e": e})
    json.dump(pal, open(destino + ".json", "w"), ensure_ascii=False)
    return pal

def imagen_lienzo(nombre, destino):
    """Dibujo del consultorio sobre lienzo 9:16, con la marca de Gemini tapada."""
    ruta = f"personajes/{nombre}.png" if os.path.exists(f"personajes/{nombre}.png") else f"escenas/{nombre}.png"
    im = Image.open(ruta).convert("RGB")
    w, h = im.size
    if h / w > 1.6 or W > H:  # cuadro ya vertical 9:16: ocupa toda la pantalla
        im.resize((W, H), Image.LANCZOS).save(destino, quality=95); return None
    borde = im.getpixel((int(w * .5), int(h * .97)))
    ImageDraw.Draw(im).rectangle((int(w * .80), int(h * .84), w, h), fill=borde)  # marca ✦
    im = im.resize((W, int(h * W / w)), Image.LANCZOS)
    lienzo = Image.new("RGB", (W, H), borde)
    y = H - im.height - 60
    lienzo.paste(im, (0, max(380, y)))
    lienzo.save(destino, quality=95)
    return borde

def lluvia(lienzo, carpeta, nf, f0):
    """Anima lluvia solo sobre el vidrio azul noche; devuelve False si no hay ventana."""
    base = Image.open(lienzo).convert("RGB"); a = np.asarray(base).astype(int)
    m = (np.abs(a - np.array([24, 29, 64])).max(2) < 22)
    if m.mean() < 0.01: return False
    mask = Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.MinFilter(5)); os.makedirs(carpeta)
    rnd = random.Random(7); gotas = [(rnd.randrange(W + 200), rnd.randrange(H), rnd.uniform(34, 52), rnd.randint(28, 60)) for _ in range(420)]
    for i in range(nf):
        capa = base.copy(); d = ImageDraw.Draw(capa)
        for x, y, v, l in gotas:
            yy = (y + v * (i + f0)) % (H + 80) - 80; xx = x - yy * 0.12
            d.line((xx, yy, xx - l * 0.12, yy + l), fill=(150, 180, 215), width=3)
        Image.composite(capa, base, mask).save(f"{carpeta}/{i:04d}.jpg", quality=93)
    return True

def confeti(lienzo, carpeta, nf):
    """Papelitos que salen del centro hacia la cámara y después caen."""
    base = Image.open(lienzo).convert("RGB"); os.makedirs(carpeta); r = random.Random(5)
    col = [(255, 209, 59), (255, 92, 92), (72, 201, 176), (120, 170, 255), (255, 140, 210), (255, 255, 255)]
    P = [(r.uniform(-1, 1) * 1500, r.uniform(-1.3, .55) * 1700, r.uniform(16, 46), r.choice(col), r.uniform(0, 6.3), r.uniform(-9, 9)) for _ in range(230)]
    for i in range(nf):
        c = base.copy(); d = ImageDraw.Draw(c); t = (i + 1.5) / FPS; a = 1 - 2.718 ** (-4.5 * t)
        for vx, vy, z, co, g, vg in P:
            x = W * .53 + vx * a; y = H * .56 + vy * a + 520 * t * t; k = z * (.35 + 1.1 * a); an = g + vg * t
            ux, uy = np.cos(an) * k, np.sin(an) * k; q = .45 * np.cos(an * 1.7)
            d.polygon([(x - ux + uy * q, y - uy - ux * q), (x + ux + uy * q, y + uy - ux * q), (x + ux - uy * q, y + uy + ux * q), (x - ux - uy * q, y - uy + ux * q)], fill=co, outline=(20, 20, 20))
        c.save(f"{carpeta}/{i:04d}.jpg", quality=93)
    return True

def lanzar(lienzo, sprite, carpeta, nf, cuadros=17):
    """Objeto que vuela hacia la cámara en los primeros cuadros de una línea."""
    if sprite == "confeti": return confeti(lienzo, carpeta, nf)
    base = Image.open(lienzo).convert("RGB"); sp = Image.open(f"escenas/{sprite}.png").convert("RGBA"); os.makedirs(carpeta)
    for i in range(nf):
        c = base.copy()
        if i < cuadros:
            p = i / (cuadros - 1); ancho = int(330 * (9.5 ** (p ** 1.5)))
            o = sp.resize((ancho, int(sp.height * ancho / sp.width)), Image.LANCZOS).rotate(-12 + 70 * p, expand=True, resample=Image.BICUBIC)
            if p > .35: o = o.filter(ImageFilter.GaussianBlur(10 * (p - .35)))
            c.paste(o, (int(W * (.5 + .12 * p) - o.width / 2), int(H * (.60 + .25 * p) - o.height / 2)), o)
        c.save(f"{carpeta}/{i:04d}.jpg", quality=93)
    return True

def cartel_png(texto, destino):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FUENTE_CARTEL, 60)
    lineas = texto.split("\n")
    anchos = [d.textlength(l, font=f) for l in lineas]
    while max(anchos) > 900:
        f = ImageFont.truetype(FUENTE_CARTEL, f.size - 4); anchos = [d.textlength(l, font=f) for l in lineas]
    alto_l = f.size * 1.25; caja_h = alto_l * len(lineas) + 50; caja_w = max(anchos) + 80
    x0, y0 = (W - caja_w) / 2, 170
    d.rounded_rectangle((x0, y0, x0 + caja_w, y0 + caja_h), 28, fill=(255, 255, 255, 255), outline=(20, 20, 20, 255), width=5)
    for i, l in enumerate(lineas):
        d.text((W / 2, y0 + 25 + alto_l * i + alto_l / 2), l, font=f, fill=(20, 20, 20, 255), anchor="mm")
    img.save(destino)

def ts(x):
    return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"

def armar(sh):
    global W, H
    horiz = sh.get("horizontal"); W, H = (1920, 1080) if horiz else (1080, 1920)
    tmp = f"salida/tmp_{sh['id']}"; os.makedirs(tmp, exist_ok=True); os.makedirs("voces", exist_ok=True)
    t = 0.0; partes = []; eventos = []; audios = []; remate_t = None
    for n, (pj, texto, img, efecto) in enumerate(sh["lineas"]):
        base = f"voces/{sh['id']}_{n:02d}"
        pal = tts(pj, texto, base)
        wav = f"{tmp}/a{n:02d}.wav"
        run(["ffmpeg", "-y", "-i", base + ".mp3", "-af", "loudnorm=I=-16:TP=-2:LRA=7", "-ar", "48000", "-ac", "1", wav])
        d_voz = dur(wav)
        siguiente_es_remate = n + 1 < len(sh["lineas"]) and sh["lineas"][n + 1][3] == "remate"
        pausa = sh.get("cola", COLA) if efecto == "remate" else (PAUSA_REMATE if siguiente_es_remate else PAUSA)
        pausa += sh.get("silencios", {}).get(str(n), 0)  # silencio extra tras una línea
        d = round(d_voz + pausa, 3); nf = int(round(d * FPS))
        audios.append((wav, t))
        if efecto == "remate": remate_t = t + d_voz
        # subtítulos: grupos de hasta 4 palabras, palabra actual en amarillo
        grupos, g = [], []
        for i, p in enumerate(pal):
            g.append(i)
            if len(g) == 4 or p["w"][-1] in ".,:;?!": grupos.append(g); g = []
        if g: grupos.append(g)
        for gi, g in enumerate(grupos):
            fin_g = pal[g[-1]]["e"] + 0.12
            if gi + 1 < len(grupos): fin_g = min(fin_g, pal[grupos[gi + 1][0]]["s"])
            else: fin_g = d - 0.05
            for j, i in enumerate(g):
                ini = pal[i]["s"] if j else (pal[i]["s"] if gi else 0)
                fin = pal[g[j + 1]]["s"] if j + 1 < len(g) else fin_g
                txt = " ".join(("{\\c&H3CE2FF&}" + pal[k]["w"].upper() + "{\\c&HFFFFFF&}") if k == i else pal[k]["w"].upper() for k in g)
                eventos.append(f"Dialogue: 1,{ts(t + ini)},{ts(t + fin)},Sub,,0,0,0,,{txt}")
        # imagen con movimiento
        lienzo = f"{tmp}/l{n:02d}.jpg"; imagen_lienzo(img, lienzo)
        if efecto == "temblor":
            z = "1.06"; x = f"(iw-iw/zoom)/2+12*sin(on*1.7)"; y = f"(ih-ih/zoom)*0.6+9*cos(on*2.3)"
        elif efecto == "remate":
            z = f"1.0+0.12*min(on/{max(1, int(FPS * 0.35))},1)"; x = "(iw-iw/zoom)/2"; y = "(ih-ih/zoom)*0.62"
        else:
            z0, z1 = (1.0, 1.05) if n % 2 == 0 else (1.05, 1.0)
            z = f"{z0}+({z1}-{z0})*on/{nf}"; x = "(iw-iw/zoom)/2"; y = "(ih-ih/zoom)*0.6"
        out = f"{tmp}/v{n:02d}.mp4"; partes.append(out)
        llueve = sh.get("lluvia") and lluvia(lienzo, f"{tmp}/ll{n:02d}", nf, int(t * FPS))
        if str(n) in sh.get("lanza", {}): llueve = lanzar(lienzo, sh["lanza"][str(n)], f"{tmp}/ll{n:02d}", nf)
        ent_v = ["-framerate", str(FPS), "-i", f"{tmp}/ll{n:02d}/%04d.jpg"] if llueve else ["-loop", "1", "-i", lienzo]
        run(["ffmpeg", "-y", *ent_v, "-vf",
             f"scale={W*2}:{H*2},zoompan=z='{z}':x='{x}':y='{y}':d={1 if llueve else nf}:s={W}x{H}:fps={FPS},"
             + ("eq=brightness='0.55*max(0,1-n/8)':eval=frame," if n in sh.get("destello", []) else "")
             + ("drawbox=color=red@0.13:t=fill:enable='lt(mod(t,0.8),0.4)',drawbox=color=blue@0.13:t=fill:enable='gte(mod(t,0.8),0.4)'," if n in sh.get("sirenas", []) else "")
             + "format=yuv420p",
             "-frames:v", str(nf), "-c:v", "libx264", "-crf", "17", "-preset", "medium", out])
        t += d
    t_cierre = t  # el cartel desaparece en la placa final
    if sh.get("cierre"):  # placa final sin voz: [imagen, segundos]
        nf = int(sh["cierre"][1] * FPS); lienzo = f"{tmp}/cierre.jpg"; imagen_lienzo(sh["cierre"][0], lienzo)
        out = f"{tmp}/cierre.mp4"; partes.append(out); t += nf / FPS
        run(["ffmpeg", "-y", "-loop", "1", "-i", lienzo, "-vf", f"fps={FPS},format=yuv420p", "-frames:v", str(nf), "-c:v", "libx264", "-crf", "17", "-preset", "medium", out])
    total = round(t, 3)
    with open(f"{tmp}/lista.txt", "w") as f:
        for p in partes: f.write(f"file '{os.path.abspath(p)}'\n")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{tmp}/lista.txt", "-c", "copy", f"{tmp}/video.mp4"])
    if SIN_CARTEL or not sh.get("cartel"): Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(f"{tmp}/cartel.png")
    else: cartel_png(sh["cartel"], f"{tmp}/cartel.png")
    ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "",
           "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           f"Style: Sub,Anton,{84 if horiz else 96},&H00FFFFFF,&H00FFFFFF,&H00141414,&H80000000,0,0,0,0,100,100,1,0,1,8,3,2,70,70,{70 if horiz else 520},1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"] + eventos
    open(f"{tmp}/subs.ass", "w").write("\n".join(ass) + "\n")
    # audio: voces en su lugar + remate
    ent = []; fc = []; mez = []
    for k, (wav, at) in enumerate(audios):
        ent += ["-i", wav]; ms = int(at * 1000)
        fc.append(f"[{k}:a]adelay={ms}|{ms}[v{k}]"); mez.append(f"[v{k}]")
    k = len(audios)
    if remate_t is not None:
        ent += ["-i", "sonido/remate.mp3"]; ms = int((remate_t + 0.1) * 1000)
        fc.append(f"[{k}:a]aresample=48000,volume=0.35,adelay={ms}|{ms}[r]"); mez.append("[r]"); k += 1
    for n_l, archivo, vol in sh.get("sonidos", []):  # efectos: [línea, archivo, volumen]
        ent += ["-i", f"sonido/{archivo}"]; ms = int(audios[n_l][1] * 1000)
        fc.append(f"[{k}:a]aresample=48000,volume={vol},adelay={ms}|{ms}[fx{k}]"); mez.append(f"[fx{k}]"); k += 1
    if sh.get("lluvia"):  # murmullo de lluvia sintetizado
        ent += ["-f", "lavfi", "-i", f"anoisesrc=color=pink:r=48000:a=0.5:d={total}"]
        fc.append(f"[{k}:a]highpass=f=500,lowpass=f=6000,volume=0.035[ll]"); mez.append("[ll]"); k += 1
    fc.append("".join(mez) + f"amix=inputs={len(mez)}:normalize=0,apad,atrim=0:{total},loudnorm=I=-15:TP=-1.5[a]")
    ent += ["-i", f"{tmp}/video.mp4", "-i", f"{tmp}/cartel.png"]
    vi, ci = k, k + 1
    fc.append(f"[{vi}:v][{ci}:v]overlay=0:0:enable='lt(t,{t_cierre:.3f})',subtitles='{os.path.abspath(tmp)}/subs.ass':fontsdir='{os.path.abspath('fuentes')}'[v]")
    os.makedirs("salida/tiktok", exist_ok=True)
    run(["ffmpeg", "-y", *ent, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", str(total),
         "-c:v", "libx264", "-crf", "19", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", (f"salida/tiktok/{sh['id']}.mp4" if SIN_CARTEL else f"salida/{sh['id']}.mp4")])
    shutil.rmtree(tmp)
    print(sh["id"], total, "s")

if __name__ == "__main__":
    todos = json.load(open("shorts.json"))
    elegidos = [s for s in todos if not sys.argv[1:] or s["id"] in sys.argv[1:]]
    for s in elegidos: armar(s)
