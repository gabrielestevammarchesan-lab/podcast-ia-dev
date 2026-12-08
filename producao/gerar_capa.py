"""Gera a capa do episódio (1400 x 1400, formato padrão de podcast).

Uso: python producao/gerar_capa.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
LADO = 1400
FONTES = Path("C:/Windows/Fonts")


def fonte(nome, tamanho):
    try:
        return ImageFont.truetype(str(FONTES / nome), tamanho)
    except OSError:
        return ImageFont.load_default()


capa = Image.new("RGB", (LADO, LADO))
pixels = capa.load()
for y in range(LADO):                       # gradiente café escuro
    for x in range(LADO):
        t = (x + y) / (2 * LADO)
        pixels[x, y] = (int(34 + 30 * t), int(22 + 16 * t), int(18 + 10 * t))

brilho = Image.new("L", (LADO, LADO), 0)
ImageDraw.Draw(brilho).ellipse((300, 180, 1100, 900), fill=120)
brilho = brilho.filter(ImageFilter.GaussianBlur(160))
capa = Image.composite(Image.new("RGB", (LADO, LADO), (200, 120, 60)), capa, brilho.point(lambda v: v // 3))

d = ImageDraw.Draw(capa)
CREME, LARANJA, VERDE = (245, 230, 210), (232, 140, 70), (120, 200, 140)

# xícara
d.rounded_rectangle((470, 520, 870, 860), radius=60, fill=CREME)
d.rectangle((470, 520, 870, 600), fill=CREME)
d.ellipse((830, 600, 980, 760), outline=CREME, width=34)
d.rounded_rectangle((420, 870, 920, 905), radius=18, fill=CREME)
d.ellipse((490, 500, 850, 560), fill=(120, 72, 44))

# vapor em forma de branch do git: commits ligados
commits = [(600, 440), (600, 330), (600, 220), (740, 270), (740, 380)]
d.line([commits[0], commits[1], commits[2]], fill=LARANJA, width=14)
d.line([commits[1], commits[3]], fill=VERDE, width=14)
d.line([commits[3], commits[4]], fill=VERDE, width=14)
for i, (x, y) in enumerate(commits):
    cor = VERDE if i >= 3 else LARANJA
    d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=cor, outline=CREME, width=8)

d.text((LADO / 2, 1000), "Café com Commit", font=fonte("segoeuib.ttf", 128), fill=CREME, anchor="mm")
d.text((LADO / 2, 1120), "Ep. 1  ·  IA no dia a dia do dev", font=fonte("segoeui.ttf", 64), fill=LARANJA, anchor="mm")
d.text((LADO / 2, 1300), "PODCAST PRODUZIDO COM INTELIGÊNCIA ARTIFICIAL", font=fonte("segoeuib.ttf", 34),
       fill=(190, 170, 150), anchor="mm")

destino = RAIZ / "imagens" / "capa.png"
destino.parent.mkdir(exist_ok=True)
capa.save(destino, optimize=True)
print("Capa salva em", destino.relative_to(RAIZ))
