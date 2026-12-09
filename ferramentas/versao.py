# -*- coding: utf-8 -*-
"""
Troca o selo de versao do CSS e do JS em todas as paginas.

O endereco do estilo e do script leva um "?v=202612091830". O navegador
guarda o arquivo pelo endereco inteiro, entao enquanto o selo nao muda ele
continua servindo a copia velha — o visitante ve o site de ontem. Depois de
mexer em qualquer arquivo de assets/css ou assets/js, rode:

    python ferramentas/versao.py

O selo e o minuto de agora. Se o selo novo der igual ao que ja estava (duas
rodadas no mesmo minuto), ele soma 1, senao a troca nao valeria de nada.

As paginas geradas (404, privacidade e as de quarto) copiam o selo de
grupos.html, entao rode os geradores DEPOIS deste script.
"""
import io, os, re, sys, glob, datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# qualquer .css ou .js nosso, para nenhum arquivo ficar com selo velho
PADRAO = re.compile(r'(assets/(?:css|js)/[a-z0-9-]+\.(?:css|js)\?v=)(\d+)')


def main():
    selo = datetime.datetime.now().strftime("%Y%m%d%H%M")
    paginas = sorted(glob.glob(os.path.join(BASE, "*.html")))

    atuais = set()
    for p in paginas:
        atuais.update(m.group(2) for m in PADRAO.finditer(
            io.open(p, encoding="utf-8").read()))
    while selo in atuais:            # mesmo minuto: forca um numero novo
        selo = str(int(selo) + 1)

    mexidas = 0
    for p in paginas:
        s = io.open(p, encoding="utf-8").read()
        novo = PADRAO.sub(lambda m: m.group(1) + selo, s)
        if novo != s:
            io.open(p, "w", encoding="utf-8", newline="").write(novo)
            mexidas += 1

    print("selo %s em %d de %d paginas" % (selo, mexidas, len(paginas)))
    print("agora rode os geradores, que copiam o selo de grupos.html:")
    print("  python ferramentas/paginas-quartos.py")
    print("  python ferramentas/pagina-404.py")
    print("  python ferramentas/pagina-privacidade.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
