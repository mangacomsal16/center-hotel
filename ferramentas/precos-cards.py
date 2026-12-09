# -*- coding: utf-8 -*-
"""
Copia os precos da tabela de reservas.html para os cartoes e as paginas de quarto.

A tabela da pagina de reservas e a UNICA fonte dos valores. Os cartoes de
acomodacoes.html e a caixa de reserva de cada quarto-<tipo>.html mostram o
"a partir de", que e o valor da BAIXA TEMPORADA com cafe da manha. Mexendo
na tabela, rode este script para nenhum deles ficar com preco velho:

    python ferramentas/precos-cards.py

Cada valor traz a chave da tabela em data-card-preco, por exemplo
data-card-preco="baixa-superior-cafe-3". Para mexer na lista de tipos de
quarto, o script e outro: ferramentas/paginas-quartos.py. Para 6 pessoas nao existe linha na
tabela: vale a regra do hotel, valor de 5 dividido por 5 e multiplicado por 6.
"""
import io, os, re, sys, glob

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_TABELA = 5          # a tabela impressa vai ate 5 pessoas


def numero(txt):
    txt = txt.replace(".", "").replace(",", ".")
    return float(re.sub(r"[^\d.]", "", txt) or 0)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def main():
    reservas = io.open(os.path.join(BASE, "reservas.html"), encoding="utf-8").read()
    # so os data-preco de verdade; o comentario que explica o formato da
    # chave tambem casa com o padrao, por isso o valor tem de ser um numero
    tabela = dict(
        (m.group(1), numero(m.group(2)))
        for m in re.finditer(r'data-preco="([\w-]+)">([\d.,]+)<', reservas))
    if not tabela:
        print("nao achei a tabela em reservas.html"); return 1

    mudou = [0]
    conferidos = [0]

    def troca(m):
        chave, atual = m.group(1), m.group(2)
        v = tabela.get(chave)
        if v is None:                       # 6 pessoas: regra do sextuplo
            base, pessoas = chave.rsplit("-", 1)
            v = tabela.get("%s-%d" % (base, MAX_TABELA))
            if v is None:
                print("  ! sem valor para", chave); return m.group(0)
            v = v / MAX_TABELA * int(pessoas)
        novo = reais(v)
        if novo != atual:
            mudou[0] += 1
            print("  %-26s %s -> %s" % (chave, atual, novo))
        return '<b data-card-preco="%s">%s</b>' % (chave, novo)

    # acomodacoes.html tem os cartoes; cada quarto-<tipo>.html tem o valor
    # da caixa de reserva e mais tres cartoes de "outros tipos de quarto"
    alvos = [os.path.join(BASE, "acomodacoes.html")]
    alvos += sorted(glob.glob(os.path.join(BASE, "quarto-*.html")))
    for p in alvos:
        s = io.open(p, encoding="utf-8").read()
        conferidos[0] += s.count("data-card-preco")
        s2 = re.sub(r'<b data-card-preco="([^"]+)">([^<]+)</b>', troca, s)
        if s2 != s:
            io.open(p, "w", encoding="utf-8", newline="").write(s2)
    print("valores conferidos: %d / atualizados: %d (em %d paginas)" % (
        conferidos[0], mudou[0], len(alvos)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
