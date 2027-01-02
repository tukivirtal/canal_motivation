"""Genera descripciones, etiquetas y textos de TikTok del lote de fiestas."""
import json, sys, datetime
sys.path.insert(0, '.')
from lote_fiestas import L
MARCA = ("😂 Psicología explicada con humor: cada semana Juan, María y compañía se acuestan en El Diván "
         "y el Doctor intenta ayudarlos… más o menos (y cobra igual).\n\n"
         "👉 Suscríbete para tu sesión de terapia gratis: @eldivanterapia")
BASE = "psicologia,psicologia con humor,humor psicologico,terapia,terapia con humor,salud mental,ansiedad,sobrepensar,humor animado,el divan"
RAW = "https://raw.githubusercontent.com/tukivirtal/canal_motivation/claude/peaceful-dirac-98n793/DIVAN/salida/"
def gancho(s):
    return s["cartel"].replace("\n", " ").replace("…", "…").capitalize()
out = []
for s in L:
    desc = f"{s['titulo']}\n{s['concepto']}\n\n{MARCA}\n💬 {s['pregunta']}\n\n{s['hashtags']}"
    out.append({"id": s["id"], "publicar_en": s["fecha"], "titulo": s["titulo"], "descripcion": desc,
                "etiquetas": s["tags"] + "," + BASE, "url_video": RAW + s["id"] + ".mp4"})
json.dump(out, open("seo_lote.json", "w"), ensure_ascii=False, indent=1)
uy = lambda f: (datetime.datetime.fromisoformat(f.replace("Z", "+00:00")) - datetime.timedelta(hours=3)).strftime("%d-%m %H:%M")
mx = lambda f: (datetime.datetime.fromisoformat(f.replace("Z", "+00:00")) - datetime.timedelta(hours=6)).strftime("%H:%M")
md = ["# El Diván: lote de fiestas (24-dic al 1-ene)\n", "| # | Short | Montevideo | México |", "|---|---|---|---|"]
tk = ["# El Diván: textos para TikTok, lote de fiestas\n", "Mismo orden que el calendario. Copiar y pegar el bloque completo.\n"]
for s in L:
    md.append(f"| {s['id'][:2]} | {s['titulo']} | {uy(s['fecha'])} | {mx(s['fecha'])} |")
    tk.append(f"## {s['id']} · {uy(s['fecha'])} (Montevideo)\n{s['titulo']} {s['pregunta']}\n{' '.join(s['hashtags'].split()[:4])} #fyp\n")
open("calendario_fiestas.md", "w").write("\n".join(md) + "\n")
open("tiktok_fiestas.md", "w").write("\n".join(tk))
print(out[0]["descripcion"]); print(max(len(o["etiquetas"]) for o in out), "max chars etiquetas")
