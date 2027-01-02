"""Arma un muñeco para el escenario 3D (rig.json + capas PNG) a partir de una "hoja de piezas".

La hoja de piezas es una imagen generada en kie (Nano Banana Pro) con las partes separadas
sobre fondo blanco, en una cuadrícula de 3x3:
    fila 1 centro: cabeza
    fila 2: brazo (izq. de la imagen) | torso (centro, puede faltar) | brazo (der.)
    fila 3: pierna (izq.) | vacío | pierna (der.)

Uso:
    python3 armar_muneco.py <hoja_piezas.png> <carpeta_muneco> --tipo humano|libreta [--alto 1000]
"""
import argparse
import json
import os

import numpy as np
from PIL import Image
from scipy import ndimage


def recortar_piezas(ruta, tol=28):
    img = Image.open(ruta).convert("RGBA")
    a = np.asarray(img).astype(np.int16)
    fondo = np.median(np.concatenate([a[:8, :, :3].reshape(-1, 3), a[-8:, :, :3].reshape(-1, 3)]), axis=0)
    dist = np.abs(a[:, :, :3] - fondo).max(axis=2)
    mascara = dist > tol
    mascara = ndimage.binary_fill_holes(ndimage.binary_closing(mascara, iterations=2))
    etiquetas, n = ndimage.label(mascara)
    alto, ancho = mascara.shape
    celdas = {}
    for i, sl in enumerate(ndimage.find_objects(etiquetas), start=1):
        area = (etiquetas[sl] == i).sum()
        if area < 0.0008 * alto * ancho:
            continue
        cy = (sl[0].start + sl[0].stop) / 2 / alto
        cx = (sl[1].start + sl[1].stop) / 2 / ancho
        celda = (min(int(cy * 3), 2), min(int(cx * 3), 2))
        celdas.setdefault(celda, []).append(i)
    piezas = {}
    for celda, ids in celdas.items():
        m = np.isin(etiquetas, ids)
        ys, xs = np.nonzero(m)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        rgba = np.asarray(img).copy()
        rgba[:, :, 3] = np.where(m, 255, 0)
        piezas[celda] = rgba[y0:y1, x0:x1]
    return piezas


def elegir(piezas, celda, nombre):
    if celda not in piezas:
        raise SystemExit(f"falta la pieza '{nombre}' en la celda {celda}")
    return piezas[celda]


def armar(hoja, carpeta, tipo, alto_final):
    p = recortar_piezas(hoja)
    cabeza = elegir(p, (0, 1), "cabeza")
    brazo_i, brazo_d = elegir(p, (1, 0), "brazo izq."), elegir(p, (1, 2), "brazo der.")
    pierna_i, pierna_d = elegir(p, (2, 0), "pierna izq."), elegir(p, (2, 2), "pierna der.")
    capas = {}  # nombre -> (imagen, x, y, pivote)

    def poner(nombre, im, x, y, piv):
        capas[nombre] = (im, float(x), float(y), (float(piv[0]), float(piv[1])))

    if tipo == "humano":
        torso = elegir(p, (1, 1), "torso")
        th, tw = torso.shape[:2]
        tx, ty = 0.0, 0.0
        poner("body", torso, tx, ty, (tx + tw / 2, ty + th * 0.92))
        ch, cw = cabeza.shape[:2]
        hx, hy = tx + tw / 2 - cw / 2, ty + th * 0.16 - ch
        poner("head", cabeza, hx, hy, (tx + tw / 2, ty + th * 0.10))
        for nombre, im, lado in (("armL", brazo_i, -1), ("armR", brazo_d, 1)):
            h, w = im.shape[:2]
            hombro_x = tx + tw / 2 + lado * tw * 0.36
            x = hombro_x - w / 2 + lado * w * 0.18
            y = ty + th * 0.10
            poner(nombre, im, x, y, (hombro_x, y + w * 0.35))
        for nombre, im, lado in (("legL", pierna_i, -1), ("legR", pierna_d, 1)):
            h, w = im.shape[:2]
            cadera_x = tx + tw / 2 + lado * tw * 0.20
            y = ty + th * 0.80
            poner(nombre, im, cadera_x - w / 2, y, (cadera_x, y + w * 0.3))
    else:  # libreta: el libro entero es la cabeza (lleva las caras); no hay torso
        def achicar(im, f):
            pil = Image.fromarray(im)
            return np.asarray(pil.resize((max(1, round(pil.width * f)), max(1, round(pil.height * f))), Image.LANCZOS))
        brazo_i, brazo_d = achicar(brazo_i, 0.62), achicar(brazo_d, 0.62)
        pierna_i, pierna_d = achicar(pierna_i, 0.62), achicar(pierna_d, 0.62)
        bh, bw = cabeza.shape[:2]
        # el escenario exige un "body": uno invisible en la base del libro; la cabeza gira desde su centro
        invisible = np.zeros((4, 4, 4), dtype=np.uint8)
        poner("body", invisible, bw / 2 - 2, bh * 0.9, (bw / 2, bh * 0.9))
        poner("head", cabeza, 0, 0, (bw / 2, bh * 0.5))
        for nombre, im, lado in (("armL", brazo_i, -1), ("armR", brazo_d, 1)):
            h, w = im.shape[:2]
            hombro_x = bw / 2 + lado * bw * 0.46
            y = bh * 0.45
            poner(nombre, im, hombro_x - w / 2 + lado * w * 0.25, y, (hombro_x, y + w * 0.2))
        for nombre, im, lado in (("legL", pierna_i, -1), ("legR", pierna_d, 1)):
            h, w = im.shape[:2]
            cadera_x = bw / 2 + lado * bw * 0.22
            y = bh * 0.80
            poner(nombre, im, cadera_x - w / 2, y, (cadera_x, y + w * 0.3))

    # encuadre común y escala
    x0 = min(x for _, x, _, _ in capas.values())
    y0 = min(y for _, _, y, _ in capas.values())
    x1 = max(x + im.shape[1] for im, x, _, _ in capas.values())
    y1 = max(y + im.shape[0] for im, _, y, _ in capas.values())
    esc = alto_final / (y1 - y0)
    os.makedirs(carpeta, exist_ok=True)
    rig = {"version": 2, "name": os.path.basename(os.path.normpath(carpeta)),
           "size": [round((x1 - x0) * esc), round((y1 - y0) * esc)],
           "feetY": round((y1 - y0) * esc) - 2, "layers": {},
           "order": [n for n in ("legL", "legR", "armL", "armR", "body", "head") if n in capas]}
    lienzo = Image.new("RGBA", tuple(rig["size"]), (0, 0, 0, 0))
    for nombre in rig["order"]:
        im, x, y, piv = capas[nombre]
        pil = Image.fromarray(im)
        w, h = max(1, round(pil.width * esc)), max(1, round(pil.height * esc))
        pil = pil.resize((w, h), Image.LANCZOS)
        bx, by = round((x - x0) * esc), round((y - y0) * esc)
        pil.save(os.path.join(carpeta, nombre + ".png"))
        rig["layers"][nombre] = {"file": nombre + ".png", "box": [bx, by, w, h],
                                 "pivot": [round((piv[0] - x0) * esc, 1), round((piv[1] - y0) * esc, 1)]}
        lienzo.alpha_composite(pil, (bx, by))
    cab = rig["layers"]["head"]["box"]
    diam = cab[2] * (0.92 if tipo == "humano" else 1.0)
    rig["head"] = {"center": [cab[0] + cab[2] / 2, cab[1] + cab[3] * (0.48 if tipo == "humano" else 0.45)],
                   "diameter": round(diam, 1)}
    px = np.asarray(Image.fromarray(cabeza).convert("RGB")).reshape(-1, 3)
    rig["skin"] = "#%02x%02x%02x" % tuple(np.median(px, axis=0).astype(int))
    with open(os.path.join(carpeta, "rig.json"), "w") as f:
        json.dump(rig, f, indent=1)
    fondo = Image.new("RGBA", lienzo.size, (225, 225, 225, 255))
    fondo.alpha_composite(lienzo)
    fondo.convert("RGB").save(os.path.join(carpeta, "preview.png"))
    print(f"{carpeta}: {rig['size'][0]}x{rig['size'][1]}, capas {', '.join(rig['order'])}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("hoja")
    ap.add_argument("carpeta")
    ap.add_argument("--tipo", choices=["humano", "libreta"], required=True)
    ap.add_argument("--alto", type=int, default=1000)
    a = ap.parse_args()
    armar(a.hoja, a.carpeta, a.tipo, a.alto)
