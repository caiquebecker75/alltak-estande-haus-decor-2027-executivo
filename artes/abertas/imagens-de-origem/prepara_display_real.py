"""Artes do display Revest Fácil a partir do mockup de produção aprovado
(75LAB-ALLTAK-LANÇAMENTO-REVESTFÁCIL-DISPLAY-APLICADO.jpg, Drive ALL033 / DISPLAY DE CHÃO / V2).

Recorta cada peça impressa e ajusta ao formato da peça no modelo 3D, sem esticar logo:
  r_base.png    frente da caixa (0,376 x 0,559 m), só corta a sangria lateral
  r_topo.png    testeira (0,31 x 0,27 m), corta a foto da direita e mantém logo e selo
  r_banner.png  banner pendurado (0,178 x 1,11 m)
  r_lado_e.png  lateral esquerda: a borda de cima da arte é diagonal; cada coluna é levada
  r_lado_d.png  lateral direita   para o topo inclinado da peça (fundo 1,105 m, frente 0,77 m)

Uso: python3 prepara_display_real.py <mockup.jpg> <pasta_saida>
"""
import sys
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
ESC = 2   # amplia 2x (Lanczos) para não serrilhar no render


def salva(img, nome):
    img = img.resize((img.size[0] * ESC, img.size[1] * ESC), Image.LANCZOS)
    img.save(f"{out}/{nome}")
    print(nome, img.size, round(img.size[0] / img.size[1], 4))


def navy(p):
    r, g, b = p
    return b > 60 and b > r + 35 and b > g + 10


# ---------- frente da caixa: arte 552x779 (0,397 m de largura); a peça entre os pés tem 0,376 m
base = im.crop((493, 1883, 1059, 2674)).crop((2, 11, 554, 790))
w, h = base.size
corte = round(w * (1 - 0.376 / 0.397) / 2)
salva(base.crop((corte, 0, w - corte, h)), "r_base.png")

# ---------- testeira 0,31 x 0,27 m (1,148): da arte larga fica o logo e o selo, sai a foto
topo = im.crop((535, 260, 1004, 521)).crop((0, 3, 469, 258))
th = topo.size[1]; tw = round(th * 0.31 / 0.27)
x0 = 40                     # logo começa em 47 e o selo termina em 331
salva(topo.crop((x0, 0, x0 + tw, th)), "r_topo.png")

# ---------- banner pendurado
salva(im.crop((1073, 332, 1257, 1446)).crop((5, 1, 183, 1113)), "r_banner.png")

# ---------- laterais
Z0, ZF, ZB = 0.021, 0.77, 1.105
VF = (ZF - Z0) / (ZB - Z0)          # altura da frente / altura do fundo na peça


def lateral(caixa, nome, fundo_na_esquerda):
    lad = im.crop(caixa); px = lad.load(); w, h = lad.size
    cols = [x for x in range(w) if sum(navy(px[x, y]) for y in range(0, h, 3)) > h / 3 * 0.25]
    xa, xb = cols[0] + 1, cols[-1]
    # topo da arte em cada coluna (azul marinho ou azul claro da dobra), reta ajustada no miolo
    pts = []
    for x in range(xa + 8, xb - 8, 4):
        y = next((y for y in range(h) if navy(px[x, y]) or (px[x, y][2] > 150 and px[x, y][0] < 150)), None)
        if y is not None: pts.append((x, y))
    n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
    a = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
    b = my - a * mx
    print(nome, "topo da arte: y =", round(a, 3), "x +", round(b, 1), "| colunas", xa, xb)
    # azul marinho de fundo (mediana) para o que fica acima do topo da peça
    amostra = sorted(px[x, y] for x in range(xa, xb, 7) for y in range(h // 2, h, 9) if navy(px[x, y]))
    cor = amostra[len(amostra) // 2]
    ow = xb - xa; oh = h
    res = Image.new("RGB", (ow, oh), cor)
    for c in range(ow):
        x = xa + c; u = (c + 0.5) / ow
        vtop = 1 - (1 - VF) * u if fundo_na_esquerda else VF + (1 - VF) * u
        rt = round((1 - vtop) * oh)
        ys = max(0, min(h - 2, round(a * x + b) + 3))   # pula a borda serrilhada do recorte
        col = lad.crop((x, ys, x + 1, h)).resize((1, oh - rt), Image.LANCZOS)
        res.paste(col, (c, rt))
    salva(res, nome)


lateral((1524, 1578, 1871, 2585), "r_lado_e.png", True)    # vista da esquerda: fundo à esquerda
lateral((2082, 1578, 2426, 2585), "r_lado_d.png", False)   # vista da direita: frente à esquerda
