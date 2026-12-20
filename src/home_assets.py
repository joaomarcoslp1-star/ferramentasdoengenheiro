# -*- coding: utf-8 -*-
"""Recortes sem texto das ilustrações originais (img-ia/) para a página inicial."""
import os
from PIL import Image

THUMB = (176, 112)  # 2x de 88 x 56


def make(src, out):
    d = os.path.join(out, "img", "home")
    os.makedirs(d, exist_ok=True)
    ia = os.path.join(src, "img-ia")
    for f in os.listdir(ia):
        if not (f.startswith("capa-") and f.endswith(".png")):
            continue
        name = f[5:-4]
        im = Image.open(os.path.join(ia, f)).convert("RGB")
        w, h = im.size
        # miniatura: o objeto fica na metade direita da ilustração
        cw = int(w * 0.56); ch = int(cw * THUMB[1] / THUMB[0])
        x0 = w - cw; y0 = max(0, min(h - ch, int(h * 0.5 - ch / 2)))
        im.crop((x0, y0, x0 + cw, y0 + ch)).resize(THUMB, Image.LANCZOS).save(os.path.join(d, f"{name}-t.jpg"), quality=84)
        # painel largo (simulado)
        if name == "simulado-mecanica":
            x0 = int(w * 0.18); cw = w - x0; ch = int(cw * 560 / 1200)
            y0 = int(h * 0.5 - ch / 2)
            im.crop((x0, y0, x0 + cw, y0 + ch)).resize((1200, 560), Image.LANCZOS).save(os.path.join(d, f"{name}-p.jpg"), quality=82)
