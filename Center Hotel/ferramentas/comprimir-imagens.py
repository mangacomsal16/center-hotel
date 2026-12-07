# -*- coding: utf-8 -*-
"""
Comprime as fotos de assets/img sem mudar o tamanho em pixels.

O que ele faz:
  - JPEG: regrava progressivo e otimizado, na qualidade de QUALIDADE abaixo.
           Progressivo faz a foto aparecer inteira e ir ficando nitida, em vez
           de descer linha a linha — parece mais rapido no celular.
  - PNG : reduz a paleta de cores (as logos tem poucas cores) mantendo a
           transparencia. Se nao ficar menor, mantem o arquivo como estava.
  - Tira os metadados (EXIF) de todas: alem de ocupar espaco, uma foto de
    celular pode carregar a localizacao de onde foi tirada.

Nunca grava um arquivo maior do que o que ja existia.

Como rodar, da pasta do site:
    python ferramentas/comprimir-imagens.py
    python ferramentas/comprimir-imagens.py --so-conferir   (nao grava nada)
"""
import io, os, sys, glob

from PIL import Image

PASTA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "img")
QUALIDADE = 70          # 0 a 95. Abaixo de 65 comeca a aparecer sujeira nas fotos
CORES_PNG = 180         # paleta das logos
SO_CONFERIR = "--so-conferir" in sys.argv


def kb(n):
    return "%.0f KB" % (n / 1024.0)


def grava_se_menor(caminho, dados):
    antes = os.path.getsize(caminho)
    if len(dados) >= antes:
        return antes, antes, False
    if not SO_CONFERIR:
        with open(caminho, "wb") as f:
            f.write(dados)
    return antes, len(dados), True


def comprime_jpeg(caminho):
    im = Image.open(caminho)
    if im.mode != "RGB":
        im = im.convert("RGB")
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=QUALIDADE, optimize=True,
            progressive=True, subsampling="4:2:0")
    return grava_se_menor(caminho, buf.getvalue())


def conserta_alfa(paleta):
    """O quantize tambem arredonda a transparencia, e o miolo da logo acaba
    ficando 95% opaco em vez de 100% — o fundo aparece por tras de leve.
    Aqui a escala e esticada de volta, para o mais opaco virar opaco mesmo
    e as bordas suaves continuarem suaves."""
    t = paleta.info.get("transparency")
    if not isinstance(t, bytes) or not t:
        # o quantize costuma deixar a transparencia na propria paleta RGBA,
        # e nao em info; aqui ela e tirada de la (1 byte de alfa a cada 4)
        pal = paleta.palette
        if pal is None or pal.mode != "RGBA":
            return paleta
        t = bytes(pal.palette[3::4])
    teto = max(t) if t else 0
    if teto == 0 or teto == 255:
        return paleta
    paleta.info["transparency"] = bytes(
        min(255, int(round(v * 255.0 / teto))) for v in t)
    return paleta


def comprime_png(caminho):
    im = Image.open(caminho).convert("RGBA")
    # quantize mantendo a transparencia
    paleta = conserta_alfa(
        im.quantize(colors=CORES_PNG, method=Image.Quantize.FASTOCTREE))
    buf = io.BytesIO()
    paleta.save(buf, "PNG", optimize=True)
    melhor = buf.getvalue()
    # compara com a simples otimizacao, por garantia
    buf2 = io.BytesIO()
    im.save(buf2, "PNG", optimize=True)
    if len(buf2.getvalue()) < len(melhor):
        melhor = buf2.getvalue()
    return grava_se_menor(caminho, melhor)


def main():
    arquivos = sorted(glob.glob(os.path.join(PASTA, "*.jpg")) +
                      glob.glob(os.path.join(PASTA, "*.jpeg")) +
                      glob.glob(os.path.join(PASTA, "*.png")))
    total_antes = total_depois = 0
    mexidos = 0
    for caminho in arquivos:
        nome = os.path.basename(caminho)
        if nome.lower().endswith(".png"):
            antes, depois, mudou = comprime_png(caminho)
        else:
            antes, depois, mudou = comprime_jpeg(caminho)
        total_antes += antes
        total_depois += depois
        if mudou:
            mexidos += 1
            corte = 100.0 * (antes - depois) / antes
            print("  %-26s %9s -> %9s  (-%.0f%%)" % (nome, kb(antes), kb(depois), corte))

    print("")
    print("arquivos menores: %d de %d" % (mexidos, len(arquivos)))
    print("total: %.2f MB -> %.2f MB  (-%.0f%%)" % (
        total_antes / 1048576.0, total_depois / 1048576.0,
        100.0 * (total_antes - total_depois) / total_antes if total_antes else 0))
    if SO_CONFERIR:
        print("(--so-conferir: nada foi gravado)")


if __name__ == "__main__":
    main()
