#!/usr/bin/env python3
"""Arma el short 01: escenas (imágenes con movimiento + clips Kling), subtítulos palabra a palabra,
gancho, stickers, sonido y normalización. Uso: python3 armar.py  -> salida/short01.mp4"""
import json, os, subprocess, shutil

AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(AQUI)
FUENTES = os.path.abspath("../../marca/fuentes")
TMP = "salida/tmp"; os.makedirs(TMP, exist_ok=True)
FPS = 30
palabras = json.load(open("voice/palabras.json"))
DUR = palabras[-1]["e"] + 0.7

def t(i):  # inicio de la palabra i, un poco antes
    return max(0, round(palabras[i]["s"] - 0.08, 2))

# (imagen o clip, inicio, fin, zoom0, zoom1, px0, py0, px1, py1)
seg = [
    ("00", 0, t(11), 1.00, 1.12, .5, .45, .5, .4),
    ("01", t(11), t(28), 1.15, 1.02, .5, .3, .5, .5),
    ("02", t(28), t(31), 1.00, 1.08, .5, .4, .5, .4),
    ("02", t(31), t(45), 1.30, 1.40, .45, .3, .55, .3),
    ("03k", t(45), t(54)),
    ("04", t(54), t(62), 1.00, 1.15, .5, .6, .5, .5),
    ("04", t(62), t(71), 1.45, 1.55, .25, .35, .35, .4),
    ("02", t(71), t(78), 1.20, 1.00, .5, .3, .5, .4),
    ("05", t(78), t(93), 1.00, 1.15, .5, .5, .45, .45),
    ("06", t(93), t(103), 1.05, 1.25, .5, .5, .4, .45),
    ("07", t(103), t(111), 1.15, 1.00, .5, .6, .5, .5),
    ("07", t(111), t(126), 1.40, 1.50, .4, .65, .55, .65),
    ("01", t(126), t(135), 1.25, 1.05, .5, .25, .5, .4),
    ("08k", t(135), t(146)),
    ("09k", t(146), DUR),
]

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

partes = []
for n, s in enumerate(seg):
    nombre, a, b = s[0], s[1], s[2]
    d = round(b - a, 3); nf = int(round(d * FPS))
    out = f"{TMP}/{n:02d}.mp4"; partes.append(out)
    if nombre.endswith("k"):
        clip = f"escenas/{nombre[:-1]}_kling.mp4"
        lento = max(1.0, d / 5.0)  # si la escena dura más que el clip, se estira un poco
        vf = (f"setpts={lento}*PTS,fps={FPS},scale=1080:1942,crop=1080:1920,"
              f"tpad=stop_mode=clone:stop_duration=2,trim=duration={d},setpts=PTS-STARTPTS,format=yuv420p")
        run(["ffmpeg", "-y", "-i", clip, "-vf", vf, "-an", "-c:v", "libx264", "-crf", "17", "-preset", "medium", out])
    else:
        z0, z1, x0, y0, x1, y1 = s[3:]
        z = f"{z0}+({z1}-{z0})*on/{nf}"
        px = f"({x0}+({x1}-{x0})*on/{nf})"; py = f"({y0}+({y1}-{y0})*on/{nf})"
        vf = (f"scale=2160:3840,zoompan=z='{z}':x='(iw-iw/zoom)*{px}':y='(ih-ih/zoom)*{py}'"
              f":d={nf}:s=1080x1920:fps={FPS},format=yuv420p")
        run(["ffmpeg", "-y", "-loop", "1", "-i", f"escenas/{nombre}.jpg", "-vf", vf, "-frames:v", str(nf),
             "-c:v", "libx264", "-crf", "17", "-preset", "medium", out])
    print("escena", n, nombre, d, "s")

with open(f"{TMP}/lista.txt", "w") as f:
    for p in partes: f.write(f"file '{os.path.abspath(p)}'\n")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{TMP}/lista.txt", "-c", "copy", f"{TMP}/video.mp4"])

# ---------- Subtítulos (ASS) ----------
def ts(x):
    h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60
    return f"{h}:{m:02d}:{s:05.2f}"

ORO = "&H006AC3E8&"; BLANCO = "&H00FFFFFF&"
ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "WrapStyle: 2", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Sub,Inter,76,&H00FFFFFF,&H00FFFFFF,&H0023345A,&H64000000,1,0,0,0,100,100,0,0,1,7,2,2,80,80,560,1",
       "Style: Gancho,Playfair Display,118,&H00E4F1FB,&H00FFFFFF,&H0023345A,&H96000000,1,0,0,0,100,100,0,0,1,8,3,8,60,60,330,1",
       "Style: Tag,Inter,62,&H00E4F1FB,&H00FFFFFF,&H003E58A5,&H003E58A5,1,0,0,0,100,100,2,0,3,22,0,8,60,60,360,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]

# grupos de hasta 3 palabras, cortando en puntuación
grupos, g = [], []
for i, p in enumerate(palabras):
    g.append(i)
    if len(g) == 3 or p["w"][-1] in ".,:;?!":
        grupos.append(g); g = []
if g: grupos.append(g)
for gi, g in enumerate(grupos):
    fin_g = palabras[g[-1]]["e"] + 0.15
    if gi + 1 < len(grupos):
        fin_g = min(fin_g, palabras[grupos[gi + 1][0]]["s"])
    for j, i in enumerate(g):
        ini = palabras[i]["s"]
        fin = palabras[g[j + 1]]["s"] if j + 1 < len(g) else fin_g
        txt = " ".join((r"{\c" + ORO + "}" + palabras[k]["w"] + r"{\c" + BLANCO + "}") if k == i else palabras[k]["w"] for k in g)
        ass.append(f"Dialogue: 1,{ts(ini)},{ts(fin)},Sub,,0,0,0,,{txt}")

pop = r"{\fscx70\fscy70\t(0,160,\fscx100\fscy100)}"
ass.append(f"Dialogue: 2,{ts(0)},{ts(2.6)},Gancho,,0,0,0,,{pop}3 A. M.\\N¿Y TU MENTE\\NNO PARA?")
for txt, a, b in [("1998", 17.4, 22.0), ("OTTO", 26.6, 30.1), ("2011", 38.0, 42.5), ("3:05 A. M.", 49.4, 52.6)]:
    ass.append(f"Dialogue: 2,{ts(a)},{ts(b)},Tag,,0,0,0,,{pop}{txt}")
open(f"{TMP}/subs.ass", "w").write("\n".join(ass) + "\n")

# ---------- Sonido ----------
efectos = [("brillo", t(45), 0.55), ("pagina", t(54), 0.45), ("pagina", t(78), 0.45),
           ("pluma", t(135) + 0.3, 0.5), ("cerrar", palabras[149]["s"] + 0.2, 0.6)]
entradas = ["-i", f"{TMP}/video.mp4", "-i", "voice/original.mp3",
            "-stream_loop", "-1", "-i", "sonido/ambiente.mp3"]
for e, _, _ in efectos: entradas += ["-i", f"sonido/{e}.mp3"]
fc = [f"[1:a]aresample=48000,apad=pad_dur=1[voz]",
      f"[2:a]aresample=48000,atrim=0:{DUR},volume=0.16,afade=t=in:d=1.5,afade=t=out:st={DUR-1.5}:d=1.5[amb]"]
mez = ["[voz]", "[amb]"]
for k, (e, at, vol) in enumerate(efectos):
    ms = int(at * 1000)
    fc.append(f"[{3+k}:a]aresample=48000,volume={vol},adelay={ms}|{ms}[e{k}]"); mez.append(f"[e{k}]")
fc.append("".join(mez) + f"amix=inputs={len(mez)}:normalize=0:duration=first,atrim=0:{DUR},"
          "loudnorm=I=-14:TP=-1.5:LRA=11[a]")
subs = os.path.abspath(f"{TMP}/subs.ass")
fc.append(f"[0:v]subtitles='{subs}':fontsdir='{FUENTES}',fade=t=out:st={DUR-0.4}:d=0.4[v]")
run(["ffmpeg", "-y", *entradas, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
     "-t", str(DUR), "-c:v", "libx264", "-crf", "18", "-preset", "slow", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "salida/short01.mp4"])
shutil.rmtree(TMP)
print("listo: salida/short01.mp4", round(DUR, 2), "s")
