"""Painel de comunicação do verso da parede de madeira (canto Parede, lado do corredor de trás).
Pedido do cliente (Ajustes V2): "comunicação visual, atributos e conceito do produto (ícones, imagens
de ambientes)". Tudo vem do KV aprovado da campanha (kv-haus-decor-2027), sem redesenhar nada:
logo Alltak RevestFácil, o título "Vida em novas camadas", a cozinha em camadas e os três ícones de
atributo. Cada peça é recortada do KV e só muda de escala, por igual (sem esticar).

Painel impresso: 1,34 x 2,20 m (adesivo sobre a madeira, com 8 cm de madeira aparecendo em volta).
Uso: python3 prepara_painel_comunicacao.py <kv.webp> <saida.png>
"""
import sys
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
kv = Image.open(src).convert("RGB")
assert kv.size == (1920, 1080), kv.size
W, H = 1340, 2200                       # 1 px = 1 mm
px = kv.load()
amostra = sorted(px[x, y] for x in range(20, 100, 7) for y in range(300, 1000, 23))
FUNDO = amostra[len(amostra) // 2]      # o bege do KV
pan = Image.new("RGB", (W, H), FUNDO)
foto = kv.copy()
foto.paste(FUNDO, (600, 875, 800, 990))   # o fim do texto do 3º ícone cai no recorte da foto: vira fundo


def cola(caixa, largura, y, x=None):
    p = (foto if caixa[0] >= 700 else kv).crop(caixa)
    h = round(p.size[1] * largura / p.size[0])
    p = p.resize((largura, h), Image.LANCZOS)
    pan.paste(p, ((W - largura) // 2 if x is None else x, y))
    print(caixa, "->", largura, "x", h, "em y", y)
    return y + h


y = cola((180, 96, 636, 222), 620, 70)            # logo Alltak RevestFácil
y = cola((144, 288, 696, 804), 760, y + 55)       # VIDA em NOVAS CAMADAS
y = cola((700, 200, 1920, 1040), W, y + 25, x=0)  # cozinha em camadas, com os cantos que descolam
cola((114, 888, 750, 972), 1100, max(y + 10, H - 75 - round(84 * 1100 / 636)))   # os três atributos
pan.save(out)
print("PAINEL", pan.size, "fundo", FUNDO)
