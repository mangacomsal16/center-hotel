# -*- coding: utf-8 -*-
"""
Lista as linhas da colecao "Precos" do Wix, prontas para colar.

Le a tabela de diarias de reservas.html e escreve, uma por linha, a chave e
o valor que estao no site hoje. E o conteudo inicial da colecao do CMS: o
hotel cola isso uma vez e depois so edita os valores por la.

    python ferramentas/chaves-precos.py              mostra na tela
    python ferramentas/chaves-precos.py precos.csv   grava um CSV

O CSV sai com cabecalho "chave,valor", que e o que o Wix pede para importar.
Depois de importar, confira em Permissoes da colecao que a LEITURA esta
como "Qualquer um", senao o site nao enxerga.
"""
import io, os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ORDEM_TEMPORADA = ["baixa", "alta", "reveillon", "carnaval", "planeta"]


def ordena(chave):
    if chave == "taxa":
        return (99, "", "", 0)
    p = chave.split("-")
    if len(p) != 4:
        return (98, chave, "", 0)
    temporada, quarto, regime, pessoas = p
    i = ORDEM_TEMPORADA.index(temporada) if temporada in ORDEM_TEMPORADA else 97
    return (i, quarto, regime, int(pessoas))


def main():
    reservas = io.open(os.path.join(BASE, "reservas.html"), encoding="utf-8").read()
    # o comentario que explica o formato da chave tambem casa com o padrao,
    # por isso o valor tem de ser um numero
    linhas = re.findall(r'data-preco="([\w-]+)">([\d.,]+)<', reservas)
    if not linhas:
        print("nao achei a tabela em reservas.html")
        return 1

    linhas.sort(key=lambda par: ordena(par[0]))

    destino = sys.argv[1] if len(sys.argv) > 1 else None
    if destino:
        with io.open(destino, "w", encoding="utf-8-sig", newline="\n") as f:
            f.write("chave,valor\n")
            for chave, valor in linhas:
                f.write('%s,"%s"\n' % (chave, valor))
        print("%d linhas gravadas em %s" % (len(linhas), os.path.abspath(destino)))
    else:
        largura = max(len(c) for c, _ in linhas)
        for chave, valor in linhas:
            print("%-*s  %s" % (largura, chave, valor))
        print("")
        print("%d linhas. Para gravar um CSV para o Wix:" % len(linhas))
        print("    python ferramentas/chaves-precos.py precos.csv")
    return 0


if __name__ == "__main__":
    sys.exit(main())
