# -*- coding: utf-8 -*-
"""
Monta o favicon do site a partir da marca azul.

A marca e um desenho de linha fina com fundo transparente. Na aba do
navegador isso fica ruim: em tema escuro o azul some, e o desenho deitado
(445x318) nao preenche o quadrado. Aqui ele ganha FUNDO BRANCO e vai para
o meio de um quadrado, com uma margem pequena para a linha nao encostar
na borda.

Gera:
    favicon.ico                   16, 32 e 48 px, pedido sozinho pelo navegador
    assets/img/favicon.png        512 px, para navegador novo e atalho
    assets/img/apple-touch-icon.png  180 px, atalho na tela do iPhone

Rodar da pasta do site, depois de mexer na marca:
    python ferramentas/favicon.py
"""
import os
from PIL import Image, ImageFilter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARCA = os.path.join(BASE, "assets", "img", "marca-azul.png")
FUNDO = (255, 255, 255, 255)
MARGEM = 0.07          # 7% de folga de cada lado

# A marca e desenhada com traco de uns 9 px na largura original. Reduzida
# para 32 px o traco vira meio pixel e o desenho sai lavado, cinza. Por
# isso, nos tamanhos pequenos, o traco e engrossado ANTES de reduzir, ate
# dar pelo menos TRACO_MINIMO pixel no icone pronto. O engrossamento tem
# teto (RAIO_MAX) porque passando disso os raios do sol se encostam e a
# marca vira um borrao.
TRACO_FONTE  = 9.0     # espessura do traco na imagem original, em pixels
TRACO_MINIMO = 1.5     # espessura desejada no icone pronto
RAIO_MAX     = 8       # ate onde da para engrossar sem colar os raios


def engrossa(marca, escala):
    """Engorda o traco para ele sobreviver a reducao."""
    if TRACO_FONTE * escala >= TRACO_MINIMO:
        return marca                            # ja nasce grosso o bastante
    alvo = TRACO_MINIMO / escala                # espessura necessaria na fonte
    raio = min(RAIO_MAX, int(round((alvo - TRACO_FONTE) / 2)))
    if raio < 1:
        return marca
    # dilata so a silhueta e repinta com a cor da marca, para o traco novo
    # sair da mesma cor do antigo
    alpha = marca.split()[3].filter(ImageFilter.MaxFilter(2 * raio + 1))
    grosso = Image.new("RGBA", marca.size, cor_da_marca(marca) + (255,))
    grosso.putalpha(alpha)
    return grosso


def cor_da_marca(marca):
    """A cor do traco, tirada dos pixels mais opacos."""
    # o nome do metodo mudou no Pillow 11; serve os dois
    dados = (marca.get_flattened_data() if hasattr(marca, "get_flattened_data")
             else marca.getdata())
    pontos = [p[:3] for p in dados if p[3] > 240]
    if not pontos:
        return (31, 106, 212)                   # --azul, se algo der errado
    n = len(pontos)
    return tuple(sum(p[i] for p in pontos) // n for i in range(3))


def quadrado(lado):
    """A marca centralizada num quadrado branco de `lado` pixels."""
    marca = Image.open(MARCA).convert("RGBA")
    marca = marca.crop(marca.getbbox())        # tira a transparencia das bordas

    util = int(round(lado * (1 - 2 * MARGEM)))
    escala = min(util / marca.width, util / marca.height)
    marca = engrossa(marca, escala)

    novo = (max(1, int(round(marca.width * escala))),
            max(1, int(round(marca.height * escala))))
    marca = marca.resize(novo, Image.LANCZOS)

    tela = Image.new("RGBA", (lado, lado), FUNDO)
    tela.alpha_composite(marca, ((lado - novo[0]) // 2, (lado - novo[1]) // 2))
    return tela


# ---------------------------------------------------------------- 16 px
# Em 16 px nao adianta reduzir a marca: o traco fica com menos de um pixel
# e o sol vira um borrao redondo, sem raios e sem agua. Foi testado reduzir
# a marca inteira, recortar so o sol e ate preencher a cupula -- em todos
# o desenho some. Entao nesse tamanho o icone e redesenhado na grade de 16:
# mesmo motivo (sol nascendo sobre a agua) e mesmo azul da marca, com a
# espessura que cabe. Os outros tamanhos continuam vindo da marca de verdade.
AZUL = (31, 106, 212)          # --azul, o mesmo do site

RAIOS = [(7, 1), (8, 1), (7, 2), (8, 2),      # o de cima, 2x2
         (2, 4), (3, 5), (12, 5), (13, 4),    # os dois diagonais
         (1, 8), (14, 8)]                     # os dois deitados
AGUA  = [(12, 1, 15), (14, 3, 13)]            # linha, de x, ate x
SOL = (7.5, 9.4, 4.9)                         # meio x, meio y e raio


def miniatura():
    """O icone de 16 px, desenhado pixel a pixel."""
    cx, cy, r = SOL
    im = Image.new("RGB", (16, 16), FUNDO[:3])
    px = im.load()
    for y in range(16):                        # a cupula: meio disco cheio
        for x in range(16):
            if y <= cy and (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                px[x, y] = AZUL
    for p in RAIOS:
        px[p] = AZUL
    for y, de, ate in AGUA:
        for x in range(de, ate):
            px[x, y] = AZUL
    return im


def main():
    grande = quadrado(512)

    p = os.path.join(BASE, "assets", "img", "favicon.png")
    grande.convert("RGB").save(p, "PNG", optimize=True)
    print("favicon.png            512x512  %5.1f KB" % (os.path.getsize(p) / 1024))

    p = os.path.join(BASE, "assets", "img", "apple-touch-icon.png")
    quadrado(180).convert("RGB").save(p, "PNG", optimize=True)
    print("apple-touch-icon.png   180x180  %5.1f KB" % (os.path.getsize(p) / 1024))

    # o .ico leva as tres medidas pequenas, cada uma desenhada no seu tamanho
    # (reduzir uma unica imagem grande borra a linha fina da marca)
    p = os.path.join(BASE, "favicon.ico")
    pequenos = [quadrado(48).convert("RGB"), quadrado(32).convert("RGB"),
                miniatura()]
    pequenos[0].save(p, "ICO", sizes=[(48, 48), (32, 32), (16, 16)],
                     append_images=pequenos[1:])
    print("favicon.ico            16/32/48 %5.1f KB" % (os.path.getsize(p) / 1024))


if __name__ == "__main__":
    main()
