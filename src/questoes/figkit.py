# -*- coding: utf-8 -*-
"""Kit para desenhar as figuras SVG dos resumos (cor da matéria em `c`)."""
import math

DK = "#1c2430"; GR = "#5b6675"; LG = "#b8c0cc"


def tint(c, a=0.15):
    c = c.lstrip("#"); r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    m = lambda v: round(255 - (255 - v) * a)
    return f"#{m(r):02x}{m(g):02x}{m(b):02x}"


def S(w, h, body, c):
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" font-family="Inter,Arial,sans-serif" font-size="13" fill="{DK}">'
            f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>'
            f'<marker id="ak" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{DK}"/></marker></defs>{body}</svg>')


def ar(x1, y1, x2, y2, c=None, w=2.5):
    col = c or DK; mk = "ah" if c else "ak"
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}" marker-end="url(#{mk})"/>'


def ln(x1, y1, x2, y2, col=DK, w=2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{w}"{d}/>'


def tx(x, y, s, a="start", b=False, col=DK, sz=13):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}" font-size="{sz}"{" font-weight=\"800\"" if b else ""} fill="{col}">{s}</text>'


def pa(d, col=DK, w=2, fill="none", dash=None, op=None):
    e = f' stroke-dasharray="{dash}"' if dash else ""
    o = f' fill-opacity="{op}"' if op is not None else ""
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="{fill}"{o}{e} stroke-linejoin="round" stroke-linecap="round"/>'


def rc(x, y, w, h, fill="#fff", col=DK, sw=2, r=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'


def ci(x, y, r, fill="#fff", col=DK, sw=2):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'


def eixos(x0, y0, w, h, xl, yl):
    return (ar(x0, y0, x0 + w, y0, w=1.8) + ar(x0, y0, x0, y0 - h, w=1.8)
            + tx(x0 + w, y0 + 18, xl, "end", col=GR, sz=12) + tx(x0 - 6, y0 - h + 4, yl, "end", col=GR, sz=12))


def poly(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def maquina(c, x, y, sentido, rotulos):
    """Reservatório quente em cima, frio embaixo, máquina no meio. sentido='motor' ou 'refrig'."""
    qh, w, ql = rotulos
    b = rc(x - 70, y, 140, 34, tint(c, .35), c, 2, 6) + tx(x, y + 22, "reservatório quente T<tspan font-size='9' dy='3'>H</tspan>", "middle", True, sz=12)
    b += rc(x - 70, y + 166, 140, 34, "#e6eef8", "#4b6b9a", 2, 6) + tx(x, y + 188, "reservatório frio T<tspan font-size='9' dy='3'>L</tspan>", "middle", True, sz=12)
    b += ci(x, y + 100, 30, "#fff", DK, 2.2)
    if sentido == "motor":
        b += ar(x, y + 36, x, y + 68, c, 3) + ar(x, y + 132, x, y + 164, c, 3) + ar(x + 32, y + 100, x + 88, y + 100, DK and None, 3)
    else:
        b += ar(x, y + 68, x, y + 36, c, 3) + ar(x, y + 164, x, y + 132, c, 3) + ar(x + 88, y + 100, x + 32, y + 100, None, 3)
    b += tx(x + 8, y + 58, qh, b=True, col=c) + tx(x + 8, y + 154, ql, b=True, col=c) + tx(x + 60, y + 92, w, "middle", True)
    return b
