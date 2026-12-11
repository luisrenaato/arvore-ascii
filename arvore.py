#!/usr/bin/env python3
"""Árvore 3D ASCII em SVG animado, leve pro celular e densa no visual.

Performance: glifos da árvore compartilham keyframes CSS por "anel"
(mesmo raio e altura), mudando só o animation-delay (fase da rotação).
Cenário estático enxuto: montanhas, morros nevados, floresta e chão de
neve, sem casa. Bolas grandes com brilho.

Uso: python3 agac_svg2.py -> arvore.svg
"""
import math

import numpy as np

rng = np.random.default_rng(42)
CHARS = "abcdefghijklmnopqrstuvwxyz0123456789"
W, H = 960, 780
DUR, PASSOS = 20.0, 21
OMEGA = math.radians(18.0)
ESCALA, CENTRO_Y = 118.0, 402.0


class Parts:
    def __init__(self):
        self.pos, self.cor, self.tipo, self.nasce, self.tam = [], [], [], [], []

    def add(self, pos, cor, tipo, nasce, tam=12):
        self.pos.append(pos); self.cor.append(cor); self.tipo.append(tipo)
        self.nasce.append(nasce); self.tam.append(tam)


def fib(n):
    i = np.arange(n)
    phi = math.pi * (3 - math.sqrt(5))
    y = 1 - (i / max(n - 1, 1)) * 2
    r = np.sqrt(np.maximum(0, 1 - y * y))
    return np.stack([np.cos(phi * i) * r, y, np.sin(phi * i) * r], 1)


def envelope(y):
    return (1.55 * (1 - y) ** 0.92 + 0.04) * (1 - 0.16 * ((y * 5) % 1))


def construir():
    p = Parts()
    for v in fib(360):                                   # copa
        y = (v[1] + 1) / 2
        raio = envelope(y) * rng.uniform(0.80, 1.0)
        ang = math.atan2(v[2], v[0])
        luz = 0.45 + 0.55 * y
        p.add((raio * math.cos(ang), -1.55 + y * 4.1, raio * math.sin(ang)),
              (28 * luz, rng.uniform(125, 215) * luz, 52 * luz),
              "folha", 1.2 + y * 5.5, 14)
    for camada in range(10):                             # galhos em camadas
        y = camada / 10
        for k in range(24):
            t = k / 24
            ang = (camada * 0.618 + t) * math.tau * 3
            raio = envelope(y) * (0.52 + 0.52 * t)
            luz = 0.5 + 0.5 * y
            p.add((raio * math.cos(ang), -1.55 + y * 4.1 - 0.22 * t * t,
                   raio * math.sin(ang)),
                  (24 * luz, rng.uniform(115, 200) * luz, 46 * luz),
                  "folha", 2.0 + y * 5.0 + t * 0.6, 14)
    for i in range(40):                                  # caule surgindo
        y = -2.05 + (i / 40) * 0.78
        ang = rng.uniform(0, math.tau)
        raio = rng.uniform(0.05, 0.17)
        p.add((raio * math.cos(ang), y, raio * math.sin(ang)),
              (126, 84, 50), "caule", 0.7 + (i / 40) * 1.6, 13)
    for i in range(92):                                 # bolas grandes
        y = rng.uniform(0.04, 0.92); ang = rng.uniform(0, math.tau)
        raio = envelope(y) * 1.03
        cor = (238, 54, 64) if i % 2 == 0 else (250, 190, 56)
        p.add((raio * math.cos(ang), -1.55 + y * 4.1, raio * math.sin(ang)),
              cor, "luz", 7.5 + rng.uniform(0, 3), 17)
    voltas, n = 3.6, 122                                 # festão dourado
    for i in range(n):
        t = i / n; ang = t * voltas * math.tau; y = 0.92 - t * 0.85
        queda = 0.09 * abs(math.sin(t * voltas * math.pi * 2))
        raio = envelope(y) * 1.06
        p.add((raio * math.cos(ang), -1.55 + y * 4.1 - queda, raio * math.sin(ang)),
              (252, 206, 66), "festao", 8.0 + t * 2.5, 13)
    for v in fib(30):                                    # estrela do topo
        v = v * rng.uniform(0.02, 0.18)
        p.add((v[0], 2.94 + v[1], v[2]), (255, 218, 68), "topo", 10.5, 13)
    for eixo in range(4):
        for d in np.linspace(0.18, 0.48, 8):
            dx = d if eixo == 0 else -d if eixo == 1 else 0
            dy = d if eixo == 2 else -d if eixo == 3 else 0
            p.add((dx, 2.94 + dy, 0), (255, 230, 116), "topo", 10.8, 12)
    for cx, cz, cor in [(-1.3, 0.55, (218, 44, 61)), (1.2, 0.7, (244, 182, 44)),
                        (-0.55, 1.2, (244, 182, 44)), (0.68, 1.3, (218, 44, 61)),
                        (1.55, 0.1, (52, 120, 200))]:
        for _ in range(26):                              # presentes
            face = rng.integers(0, 3)
            u, w = rng.uniform(-0.27, 0.27), rng.uniform(-0.27, 0.27)
            pos = ((cx + u, -1.76, cz + w) if face == 0 else
                   (cx + u, -1.95 + abs(w) * 0.72, cz + 0.27) if face == 1 else
                   (cx + 0.27, -1.95 + abs(w) * 0.72, cz + u))
            p.add(pos, (255, 243, 206) if abs(u) < 0.05 else cor,
                  "presente", 11.0 + rng.uniform(0, 1.5), 11)
    return p


def cenario():
    """Fundo como o de antes (montanhas, floresta, chão de neve, lua),
    sem casa e sem morros. Glifos estáticos fundidos em uma linha de
    texto por faixa, pra pesar pouco no celular."""
    G = []
    def txt(x, y, glifo, cor, tam=11, op=1.0):
        G.append((x, y, glifo, cor, tam, op))
    for _ in range(300):                                 # estrelas
        txt(rng.uniform(0, W), rng.uniform(0, 430), "*",
            "#dfe8f5", int(rng.integers(8, 13)), rng.uniform(0.2, 0.8))
    for i in range(70):                                  # lua + halo
        a = rng.uniform(-1.3, 1.3); r = rng.uniform(24, 36)
        txt(862 + r * math.cos(a) - 16, 86 + r * math.sin(a), "*",
            "#f6ecd4", 12, rng.uniform(0.55, 1.0))
    for _ in range(44):
        a = rng.uniform(0, math.tau); r = rng.uniform(44, 72)
        txt(846 + r * math.cos(a), 86 + r * math.sin(a), ".",
            "#8fa3bd", 10, rng.uniform(0.15, 0.4))
    for base_y, cor, cor_neve, alt_max in [(512, "#1d2a3f", "#c3d4e8", 250),
                                           (548, "#162233", "#a7bcd6", 185),
                                           (580, "#101a29", "#8ba3c0", 125)]:
        xs = [-40]
        while xs[-1] < W + 40:
            xs.append(xs[-1] + rng.uniform(100, 210))
        picos = [(x, base_y - rng.uniform(alt_max * 0.35, alt_max)) for x in xs]
        for px, py in picos:
            if py < base_y - alt_max * 0.72:
                for _ in range(30):
                    txt(px + rng.normal(0, 17), py + abs(rng.normal(0, 11)) + 4,
                        "*", cor_neve, 10, rng.uniform(0.6, 0.95))
        for (x1, y1), (x2, y2) in zip(picos, picos[1:]):
            for s in np.linspace(0, 1, int(abs(x2 - x1) / 6)):
                x, y = x1 + (x2 - x1) * s, y1 + (y2 - y1) * s
                txt(x, y + rng.normal(0, 1.5), "/" if y2 < y1 else "\\",
                    cor, 12, 0.75)
            for _ in range(30):
                x = rng.uniform(x1, x2)
                topo = y1 + (y2 - y1) * (x - x1) / max(x2 - x1, 1)
                txt(x, rng.uniform(topo + 10, base_y),
                    rng.choice(list(".:;")), cor, 10, rng.uniform(0.35, 0.7))
    def pinheiro(cx, base_y, alt, cor):
        for i in range(int(alt * 0.95)):
            t = rng.uniform(0, 1)
            larg = (1 - t) * alt * 0.30
            neve = t > 0.80 or rng.uniform() < 0.12
            txt(cx + rng.uniform(-larg, larg), base_y - t * alt,
                "*" if neve else CHARS[rng.integers(len(CHARS))],
                "#d4e4f2" if neve else cor, 10, 0.96)
        for i in range(7):
            txt(cx + rng.normal(0, 2), base_y + i * 7, "#", "#3a2a1c", 10)
    for cx, by, alt, cor in [(30, 640, 210, "#0f2c1c"), (88, 655, 255, "#123620"),
                             (158, 642, 175, "#0f2c1c"), (238, 628, 130, "#0d2819"),
                             (722, 630, 135, "#0d2819"), (792, 645, 185, "#0f2c1c"),
                             (862, 658, 250, "#123620"), (922, 640, 205, "#0f2c1c"),
                             (668, 618, 100, "#0b2316"), (292, 615, 95, "#0b2316")]:
        pinheiro(cx, by, alt, cor)
    for lx, ly in [(300, 618), (392, 632)]:              # lanternas
        for i in range(5):
            txt(lx, ly - i * 8, "|", "#2c2118", 11)
        txt(lx, ly - 44, "*", "#ffd27a", 14, 1.0)
        for _ in range(12):
            a = rng.uniform(0, math.tau); r = rng.uniform(9, 24)
            txt(lx + r * math.cos(a), ly - 44 + r * math.sin(a), ".",
                "#ffca66", 9, rng.uniform(0.2, 0.5))
    for _ in range(2400):                                # chão de neve
        x = rng.uniform(0, W)
        y = 596 + (rng.uniform(0, 1) ** 1.6) * 128
        tom = rng.uniform(0.35, 1.0)
        txt(x, y, "." if rng.uniform() < 0.72 else "-",
            "#%02x%02x%02x" % (int(218 * tom), int(228 * tom), int(240 * tom)),
            10, rng.uniform(0.5, 1.0))
    for cx, cy, rx in [(180, 668, 150), (800, 676, 170), (480, 700, 260)]:
        for _ in range(240):
            a = rng.uniform(0, math.tau); r = math.sqrt(rng.uniform(0, 1))
            txt(cx + rx * r * math.cos(a), cy + 20 * r * math.sin(a), ".",
                "#e9f1f9", 10, rng.uniform(0.5, 0.95))
    # funde os glifos estáticos: um <text> por faixa de altura e tamanho
    faixas = {}
    for x, y, glifo, cor, tam, op in G:
        faixas.setdefault((round(y / 9), tam), []).append((x, y, glifo, cor, op))
    L = []
    for (faixa, tam), itens in sorted(faixas.items()):
        itens.sort()
        tspans = [f'<tspan x="{x:.0f}" y="{y:.0f}" fill="{cor}" '
                  f'opacity="{op:.2f}">{glifo}</tspan>'
                  for x, y, glifo, cor, op in itens]
        L.append(f'<text font-size="{tam}">{"".join(tspans)}</text>')
    return L


def projetar(raio, y, fase, t):
    ang = fase + OMEGA * t
    x, z = raio * math.cos(ang), -raio * math.sin(ang)
    persp = 9.0 / (9.0 + z)
    return W / 2 + x * ESCALA * persp, CENTRO_Y - y * ESCALA * persp, persp


p = construir()
aneis = {}
for i in range(len(p.pos)):
    x, y, z = p.pos[i]
    chave = (round(math.hypot(x, z) / 0.09), round(y / 0.09))
    aneis.setdefault(chave, len(aneis))

css = [".g{animation-timing-function:linear}"]
for (rq, yq), idx in aneis.items():
    raio, y = rq * 0.09, yq * 0.09
    quadros = []
    for s in range(PASSOS):
        t = DUR * s / (PASSOS - 1)
        sx, sy, persp = projetar(raio, y, 0.0, t)
        quadros.append(f"{100 * s / (PASSOS - 1):.1f}%"
                       f"{{transform:translate({sx:.0f}px,{sy:.0f}px);"
                       f"opacity:{0.42 + 0.58 * persp:.2f}}}")
    css.append(f"@keyframes r{idx}{{{''.join(quadros)}}}")
for b in range(25):
    nasce = b * 0.5
    p1, p2 = nasce / DUR * 100, min(100, (nasce + 0.7) / DUR * 100)
    css.append(f"@keyframes b{b}{{0%{{opacity:0}}{p1:.1f}%{{opacity:0}}"
               f"{p2:.1f}%{{opacity:1}}100%{{opacity:1}}}}")
css.append("@keyframes cai{from{transform:translate(0,-16px)}"
           "to{transform:translate(28px,796px)}}")

linhas = [
    f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
    f'viewBox="0 0 {W} {H}" font-family="ui-monospace,Menlo,Consolas,monospace">',
    '<title>Árvore de Natal 3D em ASCII</title>',
    '<defs><linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1">'
    '<stop offset="0" stop-color="#0a1424"/><stop offset="0.62" stop-color="#05080e"/>'
    '<stop offset="1" stop-color="#070b12"/></linearGradient></defs>',
    f'<rect width="{W}" height="{H}" rx="18" fill="url(#ceu)"/>',
    "<style>" + "".join(css) + "</style>",
] + cenario()

for i in range(len(p.pos)):
    x, y, z = p.pos[i]
    raio = math.hypot(x, z)
    fase = math.atan2(-z, x)
    idx = aneis[(round(raio / 0.09), round(y / 0.09))]
    atraso = -(fase / OMEGA) % DUR - DUR
    b = min(24, int(p.nasce[i] / 0.5))
    cor = "#%02x%02x%02x" % tuple(min(255, int(c)) for c in p.cor[i])
    tipo = p.tipo[i]
    glifo = "@" if tipo == "luz" else "*" if tipo in ("festao", "topo") \
        else CHARS[rng.integers(len(CHARS))]
    estilo = (f'animation-name:r{idx},b{b};animation-duration:{DUR:.0f}s,{DUR:.0f}s;'
              f'animation-delay:{atraso:.2f}s,0s;animation-iteration-count:infinite,1;'
              f'animation-fill-mode:none,backwards')
    linhas.append(f'<text class="g" font-size="{p.tam[i]}" fill="{cor}" '
                  f'style="{estilo}">{glifo}</text>')
    if tipo == "luz":                                    # brilho da bola
        linhas.append(f'<text class="g" x="-4" y="-5" font-size="10" '
                      f'fill="#ffffff" style="{estilo}">.</text>')

for i in range(56):                                     # neve caindo
    dur = rng.uniform(9, 16)
    linhas.append(
        f'<text x="{rng.uniform(0, W):.0f}" y="0" font-size="{rng.integers(9, 14)}" '
        f'fill="#eaf2fa" opacity="0.85" '
        f'style="animation:cai {dur:.1f}s linear {-rng.uniform(0, dur):.2f}s infinite">*</text>')

linhas += [
    f'<rect y="{H-46}" width="{W}" height="46" fill="#0a0c12"/>',
    f'<text x="16" y="{H-17}" font-size="15" fill="#c8cdd7">@luisrenaato · 2026</text>',
    f'<text x="{W-16}" y="{H-17}" font-size="15" fill="#c8cdd7" '
    f'text-anchor="end">lights 170&#160;&#160;&#160;letters 8,456</text>',
    '</svg>',
]
svg = "\n".join(linhas)
open("arvore.svg", "w", encoding="utf-8").write(svg)
print(f"arvore.svg: {len(p.pos)} glifos animados, {len(aneis)} anéis, "
      f"{svg.count('<text')} nós de texto, {len(svg)/1024:.0f} KB")
