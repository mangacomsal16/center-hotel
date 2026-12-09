# -*- coding: utf-8 -*-
"""
Monta as paginas de cada tipo de quarto e os cartoes de acomodacoes.html.

A lista QUARTOS aqui embaixo e a UNICA fonte da verdade sobre os tipos de
quarto. Dela saem:

    quarto-<slug>.html      uma pagina por tipo, com galeria, valor,
                            formulario de reserva e a ficha do apartamento
    acomodacoes.html        a grade de cartoes, entre os marcadores
                            <!-- CARTOES: inicio --> e <!-- CARTOES: fim -->

Os VALORES nao moram aqui: saem da tabela de reservas.html, igual aos
cartoes. Mexendo na tabela, rode este script (ou precos-cards.py).

Rodar da pasta do site:
    python ferramentas/paginas-quartos.py

Acrescentando ou tirando um tipo de quarto, mexa so no QUARTOS e rode de
novo. O sitemap tambem precisa ser refeito depois:
    python ferramentas/sitemap.py
"""
import io, os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.centerhotelrs.com.br/"
MAX_TABELA = 5          # a tabela impressa do hotel vai ate 5 pessoas

# ---------------------------------------------------------------------------
# OS TIPOS DE QUARTO
#
# "camas" e "tamanho" so aparecem na pagina quando o hotel confirmou. O unico
# confirmado ate agora e o Standard Duplo, que veio da ficha do site antigo
# (18 m2, uma cama de casal). Nao invente os outros: a ficha fica sem a linha
# ate o hotel dizer. Ver "O que falta confirmar" no LEIA-ME.
#
# A PRIMEIRA foto de cada lista e a capa, a que aparece no cartao. Elas sao
# todas diferentes de proposito: cartao repetido faz o hotel parecer menor
# do que e. As outras podem se repetir entre os tipos.
#
# So uma foto mostra um quarto Superior com o ar-condicionado na parede
# (quarto-superior-ac.jpg). Por isso ela, ou o detalhe do aparelho, aparece
# na galeria de todo Superior. Chegando fotos novas, ver FOTOS.md.
#
# O hotel nao tem Single: quem viaja sozinho fica num Duplo pagando a tarifa
# de 1 pessoa, que a tabela de reservas.html ja traz.
# ---------------------------------------------------------------------------
QUARTOS = [
    dict(slug="standard-duplo", nome="Standard Duplo", apto="standard", pessoas=2,
         tamanho="18 m²", camas="1 cama de casal",
         fotos=["quarto.jpg", "quarto-casal-enxoval.jpg", "cama-detalhe.jpg", "banheiro.jpg"]),

    dict(slug="standard-triplo", nome="Standard Triplo", apto="standard", pessoas=3,
         fotos=["quarto-casal-solteiro.jpg", "quarto-casal-solteiro-janela.jpg",
                "quarto-tres-solteiro.jpg", "banheiro.jpg"]),

    dict(slug="superior-triplo", nome="Superior Triplo", apto="superior", pessoas=3,
         fotos=["quarto-superior-ac.jpg", "ar-condicionado.jpg",
                "cama-detalhe.jpg", "banheiro.jpg"]),

    dict(slug="standard-quadruplo", nome="Standard Quádruplo", apto="standard", pessoas=4,
         fotos=["quarto-beliche-casal.jpg", "quarto-beliche.jpg",
                "quarto-duas-solteiro.jpg", "banheiro.jpg"]),

    dict(slug="superior-quadruplo", nome="Superior Quádruplo", apto="superior", pessoas=4,
         fotos=["quarto-duas-solteiro.jpg", "ar-condicionado.jpg",
                "quarto-superior-ac.jpg", "banheiro.jpg"]),

    dict(slug="standard-quintuplo", nome="Standard Quíntuplo", apto="standard", pessoas=5,
         fotos=["quarto-familia.jpg", "quarto-beliche-casal.jpg",
                "quarto-tres-solteiro.jpg", "banheiro.jpg"]),

    dict(slug="superior-quintuplo", nome="Superior Quíntuplo", apto="superior", pessoas=5,
         fotos=["quarto-tres-solteiro.jpg", "ar-condicionado.jpg",
                "quarto-superior-ac.jpg", "quarto-familia.jpg"]),

    dict(slug="standard-sextuplo", nome="Standard Sêxtuplo", apto="standard", pessoas=6,
         fotos=["quarto-solteiros.jpg", "quarto-beliche.jpg",
                "quarto-casal-solteiro-janela.jpg", "banheiro.jpg"]),

    dict(slug="superior-sextuplo", nome="Superior Sêxtuplo", apto="superior", pessoas=6,
         fotos=["quarto-estar.jpg", "ar-condicionado.jpg",
                "quarto-superior-ac.jpg", "quarto-solteiros.jpg"]),
]

# texto alternativo de cada foto, para quem usa leitor de tela
ALT = {
    "quarto.jpg": "Quarto de casal do Center Hotel",
    "quarto-casal-enxoval.jpg": "Cama de casal arrumada com as toalhas do hotel",
    "quarto-casal-solteiro.jpg": "Quarto com cama de casal e cama de solteiro",
    "quarto-casal-solteiro-janela.jpg": "Quarto com cama de casal, cama de solteiro e janela",
    "quarto-superior-ac.jpg": "Quarto Superior com ar-condicionado na parede",
    "ar-condicionado.jpg": "Ar-condicionado instalado no quarto Superior",
    "quarto-beliche-casal.jpg": "Quarto com beliche e cama ao lado",
    "quarto-beliche.jpg": "Quarto com beliche e cama de solteiro",
    "quarto-duas-solteiro.jpg": "Quarto com duas camas de solteiro",
    "quarto-tres-solteiro.jpg": "Quarto com três camas de solteiro",
    "quarto-familia.jpg": "Quarto de família do Center Hotel",
    "quarto-solteiros.jpg": "Quarto com várias camas de solteiro",
    "quarto-estar.jpg": "Quarto com cantinho de estar",
    "cama-detalhe.jpg": "Cama arrumada com as toalhas e os amenities do hotel",
    "banheiro.jpg": "Banheiro privativo do quarto, com chuveiro",
}

CLIMA = {"standard": "Ventilador de teto", "superior": "Ar-condicionado"}


# ---------------------------------------------------------------------------
# auxiliares
# ---------------------------------------------------------------------------
def ler(nome):
    return io.open(os.path.join(BASE, nome), encoding="utf-8").read()


def gravar(nome, texto):
    io.open(os.path.join(BASE, nome), "w", encoding="utf-8", newline="").write(texto)


def numero(txt):
    txt = txt.replace(".", "").replace(",", ".")
    return float(re.sub(r"[^\d.]", "", txt) or 0)


def reais(v):
    return "R$ " + "{:,}".format(int(round(v))).replace(",", ".")


def tabela_de_precos():
    reservas = ler("reservas.html")
    t = dict((m.group(1), numero(m.group(2)))
             for m in re.finditer(r'data-preco="([\w-]+)">([\d.,]+)<', reservas))
    if not t:
        raise SystemExit("nao achei a tabela de precos em reservas.html")
    return t


def chave(q):
    return "baixa-%s-cafe-%d" % (q["apto"], q["pessoas"])


def valor(tab, q):
    v = tab.get(chave(q))
    if v is None:                         # 6 pessoas: regra do sextuplo
        v = tab["baixa-%s-cafe-%d" % (q["apto"], MAX_TABELA)] / MAX_TABELA * q["pessoas"]
    return v


def bonecos(n):
    return "".join('<svg><use href="#i-pessoa"/></svg>' for _ in range(n))


def alt(f):
    return ALT.get(f, "Quarto do Center Hotel")


SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
  <symbol id="i-pessoa" viewBox="0 0 24 24"><path d="M12 12a5 5 0 1 0 0-10 5 5 0 0 0 0 10Zm0 2c-4.4 0-8 2.4-8 5.3V22h16v-2.7c0-2.9-3.6-5.3-8-5.3Z"/></symbol>
  <symbol id="i-ok" viewBox="0 0 24 24"><path d="m4.5 12.5 5 5 10-11" stroke-linecap="round" stroke-linejoin="round"/></symbol>
</svg>'''


# ---------------------------------------------------------------------------
# cartao (acomodacoes.html e o rodape das paginas de quarto)
# ---------------------------------------------------------------------------
def cartao(q, tab, com_rev=True):
    return '''      <article class="qcard%s">
        <div class="qcard-foto">
          <img src="assets/img/%s" alt="%s" loading="lazy" width="900" height="1600">
          <span class="qcard-selo qcard-selo--%s">%s</span>
        </div>
        <div class="qcard-corpo">
          <h3><a href="quarto-%s.html">Quarto %s</a></h3>
          <p class="qcard-gente"><span class="qcard-bonecos">%s</span>%d pessoas</p>
          <ul class="qcard-itens">
          <li><svg><use href="#i-ok"/></svg><span class="destaque">%s</span></li>
          <li><svg><use href="#i-ok"/></svg><span>TV</span></li>
          <li><svg><use href="#i-ok"/></svg><span>Banheiro privativo</span></li>
          <li><svg><use href="#i-ok"/></svg><span>Roupa de cama e banho</span></li>
          </ul>
          <div class="qcard-pe">
            <p class="qcard-preco"><small>a partir de</small><b data-card-preco="%s">%s</b><small>a diária, com café</small></p>
            <a class="btn" href="quarto-%s.html">Ver o quarto</a>
          </div>
        </div>
      </article>''' % (
        " rev" if com_rev else "",
        q["fotos"][0], alt(q["fotos"][0]),
        q["apto"], q["apto"].capitalize(),
        q["slug"], q["nome"],
        bonecos(q["pessoas"]), q["pessoas"],
        CLIMA[q["apto"]],
        chave(q), reais(valor(tab, q)),
        q["slug"])


# ---------------------------------------------------------------------------
# a pagina de um quarto
# ---------------------------------------------------------------------------
def galeria(q):
    palco = '''        <div class="qdet-palco">
          <img id="qfoto" src="assets/img/%s" alt="%s" width="900" height="1600" fetchpriority="high"
               tabindex="0" role="button" aria-label="Ver a foto em tela cheia">
          <button class="qdet-seta qdet-ant" type="button" aria-label="Foto anterior"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button>
          <button class="qdet-seta qdet-prox" type="button" aria-label="Próxima foto"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></button>
          <button class="qdet-zoom" type="button" aria-label="Ver a foto em tela cheia"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6M11 8v6M8 11h6"/></svg></button>
          <span class="qdet-conta" aria-hidden="true">1 / %d</span>
        </div>''' % (q["fotos"][0], alt(q["fotos"][0]), len(q["fotos"]))

    minis = "\n".join(
        '          <button type="button" data-qfoto="assets/img/%s"%s aria-label="Ver a foto %d de %d">'
        '<img src="assets/img/%s" alt="%s" loading="lazy" width="900" height="1600"></button>'
        % (f, ' aria-current="true"' if i == 0 else "", i + 1, len(q["fotos"]), f, alt(f))
        for i, f in enumerate(q["fotos"]))

    return '''      <div class="qdet-galeria rev">
%s
        <div class="qdet-miniaturas" role="group" aria-label="Fotos do quarto">
%s
        </div>
      </div>''' % (palco, minis)


def ficha(q):
    """As linhas de baixo: descricao, informacoes, amenidades, horarios."""
    linhas = ['<dt>Acomoda</dt><dd>%d pessoa%s</dd>' % (q["pessoas"], "s" if q["pessoas"] > 1 else "")]
    if q.get("tamanho"):
        linhas.append('<dt>Tamanho</dt><dd>%s</dd>' % q["tamanho"])
    if q.get("camas"):
        linhas.append('<dt>Camas</dt><dd>%s</dd>' % q["camas"])
    descricao = "\n            ".join(linhas)

    clima = ("ventilador de teto" if q["apto"] == "standard"
             else "ar-condicionado")
    return '''    <div class="qdet-fichas rev">

      <section class="qdet-ficha">
        <h2>Descrição</h2>
        <div>
          <dl class="qdet-dados">
            %s
          </dl>
        </div>
      </section>

      <section class="qdet-ficha">
        <h2>Mais informações</h2>
        <div>
          <p>O Center Hotel tem vários apartamentos nesta configuração. Todos com
          banheiro privativo, %s e enxoval completo para cada hóspede. A vista
          pode ser interna ou externa, conforme a disponibilidade no dia.</p>
          <p><b>Café da manhã incluso</b> em todas as diárias, servido no salão do
          restaurante. Também há a opção de pensão completa, com almoço e jantar.</p>
        </div>
      </section>

      <section class="qdet-ficha">
        <h2>No quarto</h2>
        <div>
          <ul class="qdet-amenidades">
            <li><svg viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="5" width="19" height="13" rx="1.5"/><path d="M8 21h8"/></svg>TV</li>
            <li><svg viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 11h16"/><path d="M12 11V5a2.5 2.5 0 0 1 5 0"/><path d="M8 15v.01M12 17v.01M16 15v.01M10 20v.01M14 20v.01"/></svg>Banheiro privativo com ducha</li>
            <li><svg viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h16v6H4z"/><path d="M7 13v4M17 13v4"/><path d="M9 7V5h6v2"/></svg>%s</li>
            <li><svg viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3Z"/><path d="M8 20a3 3 0 0 0 3-3V7"/></svg>Roupa de cama e toalhas</li>
            <li><svg viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M3 20h18"/><path d="M5 20V9l7-5 7 5v11"/><path d="M10 20v-6h4v6"/></svg>Limpeza diária</li>
            <li><svg viewBox="0 0 24 24" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/></svg>Recepção 24 horas</li>
          </ul>
        </div>
      </section>

      <section class="qdet-ficha">
        <h2>Check-in e check-out</h2>
        <div>
          <p><b>Check-in</b> a partir das 14h · <b>Check-out</b> até as 12h.</p>
          <p>A recepção é 24h, então chegar tarde não é problema. Dá para antecipar
          a chegada ou estender a saída com valor adicional, conforme a ocupação —
          combine antes com a recepção.</p>
        </div>
      </section>

      <section class="qdet-ficha">
        <h2>Condições</h2>
        <div>
          <p>Crianças com menos de 5 anos não pagam diária. Réveillon, carnaval e
          Planeta Atlântida têm tabela própria e mínimo de diárias — tudo calculado
          na <a href="reservas.html">página de reservas</a>.</p>
          <p class="mini">Reserva direta com a recepção, sem taxa de intermediário.
          <a href="privacidade.html">Política de privacidade</a>.</p>
        </div>
      </section>

    </div>''' % (descricao, clima, CLIMA[q["apto"]])


def caixa_reserva(q, tab):
    return '''      <aside class="qdet-reserva rev">
        <p class="qdet-valor">
          <small>A partir de</small>
          <b data-card-preco="%s">%s</b>
          <small>por noite, com café da manhã</small>
        </p>
        <form class="qdet-form" data-reserva action="reservas.html" method="get">
          <!-- leva o tipo inteiro, nao so a categoria: a pagina de reservas
               abre com este quarto escolhido -->
          <input type="hidden" name="quarto" value="%s">
          <div class="campo">
            <svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="1"/><path d="M8 3v4M16 3v4M3 10h18"/></svg>
            <div><label for="qe">Chegada</label><input type="date" id="qe" name="entrada" data-quando="entrada" max="2027-02-27"></div>
          </div>
          <div class="campo">
            <svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="1"/><path d="M8 3v4M16 3v4M3 10h18"/></svg>
            <div><label for="qs">Saída</label><input type="date" id="qs" name="saida" data-quando="saida" max="2027-02-28"></div>
          </div>
          <div class="campo">
            <svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round"><circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-5.4 6-5.4s6 2.1 6 5.4M17 11.5a3 3 0 1 0-1.8-5.4M18 20c0-2.2-.8-3.8-2.2-4.7"/></svg>
            <div class="hospedes" data-contadores>
              <div class="hospedes-item">
                <span class="rotulo-campo">Adultos</span>
                <div class="contador" data-contador data-curto role="group" aria-label="Adultos" data-grupo="hospedes" data-grupo-max="%d" data-min="1" data-max="%d" data-rotulo="adulto|adultos"><button type="button" data-menos aria-label="Menos adultos">−</button><output data-valor>%d</output><button type="button" data-mais aria-label="Mais adultos">+</button><input type="hidden" id="qad" name="adultos" value="%d"></div>
              </div>
              <div class="hospedes-item">
                <span class="rotulo-campo">Crianças</span>
                <div class="contador" data-contador data-curto role="group" aria-label="Crianças" data-grupo="hospedes" data-grupo-max="%d" data-min="0" data-max="%d" data-rotulo="criança|crianças"><button type="button" data-menos aria-label="Menos crianças">−</button><output data-valor>0</output><button type="button" data-mais aria-label="Mais crianças">+</button><input type="hidden" id="qcr" name="criancas" value="0"></div>
              </div>
            </div>
          </div>
          <button class="btn" type="submit">Ver datas e valores</button>
        </form>
        <p class="qdet-zap">Prefere falar com alguém?
          <a href="https://wa.me/5551993731024" target="_blank" rel="noopener">Chamar a recepção no WhatsApp</a></p>
      </aside>''' % (chave(q), reais(valor(tab, q)), "%s-%d" % (q["apto"], q["pessoas"]),
                     q["pessoas"], q["pessoas"], q["pessoas"], q["pessoas"],
                     q["pessoas"], q["pessoas"] - 1)


def outros(q, tab):
    """Tres outros tipos, os de lotacao mais parecida."""
    resto = [o for o in QUARTOS if o["slug"] != q["slug"]]
    resto.sort(key=lambda o: (abs(o["pessoas"] - q["pessoas"]), o["apto"] != q["apto"]))
    return "\n\n".join(cartao(o, tab) for o in resto[:3])


def pagina(q, tab, modelo):
    cabecalho = modelo[modelo.index('<a class="pular"'):modelo.index('<main id="conteudo">')]
    cabecalho = cabecalho.replace(' aria-current="page"', '')
    # o menu marca Acomodacoes como a pagina atual
    cabecalho = cabecalho.replace('href="acomodacoes.html"', 'href="acomodacoes.html" aria-current="page"', 1)
    rodape = modelo[modelo.index('<div class="divisor"'):]
    css = re.search(r'assets/css/style\.css\?v=\d+', modelo).group(0)
    i = modelo.index("<!-- ====================== SEGURAN")
    marca = '<meta name="referrer" content="strict-origin-when-cross-origin">' + "\n"
    seguranca = modelo[i:modelo.index(marca, i) + len(marca)]
    icones = "\n".join(re.findall(r'<link rel="(?:apple-touch-)?icon"[^>]*>', modelo))

    titulo = "Quarto %s — Center Hotel | Imbé, RS" % q["nome"]
    desc = ("Quarto %s do Center Hotel, em Imbé/RS: para %d pessoas, com %s, "
            "TV, banheiro privativo e café da manhã incluso. A partir de %s a diária."
            % (q["nome"], q["pessoas"], CLIMA[q["apto"]].lower(), reais(valor(tab, q))))

    return '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
''' + seguranca + '''<title>''' + titulo + '''</title>
<meta name="description" content="''' + desc + '''">
<meta name="theme-color" content="#0E2A52">
<link rel="canonical" href="''' + SITE + 'quarto-' + q["slug"] + '''.html">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Center Hotel">
<meta property="og:locale" content="pt_BR">
<meta property="og:url" content="''' + SITE + 'quarto-' + q["slug"] + '''.html">
<meta property="og:title" content="''' + titulo + '''">
<meta property="og:description" content="''' + desc + '''">
<meta property="og:image" content="''' + SITE + 'assets/img/' + q["fotos"][0] + '''">
<meta name="twitter:card" content="summary_large_image">
''' + icones + '''
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="''' + css + '''">
<noscript><style>.rev{opacity:1!important;transform:none!important}</style></noscript>
</head>
<body>
''' + cabecalho + '''<main id="conteudo">

<section class="hero-pagina" style="min-height:min(34vh,280px)">
  <img src="assets/img/''' + q["fotos"][0] + '''" alt="" aria-hidden="true" loading="eager">
  <div class="ondas-borda" aria-hidden="true"></div>
  <div class="wrap">
    <nav class="migalhas" aria-label="Você está aqui">
      <a href="index.html">Início</a> <span>/</span>
      <a href="acomodacoes.html">Acomodações</a> <span>/</span>
      <span>''' + q["nome"] + '''</span>
    </nav>
    <h1>Quarto ''' + q["nome"] + '''</h1>
    <p class="chamada">Para ''' + str(q["pessoas"]) + ''' pessoas, com ''' + CLIMA[q["apto"]].lower() + ''', TV,
    banheiro privativo e café da manhã incluso.</p>
  </div>
</section>

<section class="secao">
  <div class="wrap">
    <div class="qdet">
''' + galeria(q) + '''

''' + caixa_reserva(q, tab) + '''
    </div>

''' + ficha(q) + '''
  </div>
</section>

<section class="secao secao--azul" id="outros">
  <div class="wrap">
    <div class="cabeca rev">
      <div>
        <h2>Outros tipos de quarto</h2>
        <p class="chamada">São nove configurações, de duas a seis pessoas. A única
        diferença entre Standard e Superior é a climatização.</p>
      </div>
      <a class="seta" href="acomodacoes.html#quartos">Ver todos</a>
    </div>

''' + SPRITE + '''

    <div class="quartos-grade">
''' + outros(q, tab) + '''
    </div>
  </div>
</section>

</main>

<!-- a foto em tela cheia; quem abre e o clique na foto grande da galeria -->
<div class="lupa" role="dialog" aria-modal="true" aria-label="Foto ampliada">
  <button class="fechar" type="button" aria-label="Fechar">&times;</button>
  <button class="nav ant" type="button" aria-label="Foto anterior"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button>
  <img src="" alt="">
  <button class="nav prox" type="button" aria-label="Próxima foto"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg></button>
  <span class="conta"></span>
</div>

''' + rodape


# ---------------------------------------------------------------------------
def main():
    tab = tabela_de_precos()
    modelo = ler("grupos.html")

    for q in QUARTOS:
        for f in q["fotos"]:
            if not os.path.exists(os.path.join(BASE, "assets", "img", f)):
                raise SystemExit("falta a foto assets/img/%s (quarto %s)" % (f, q["slug"]))
        nome = "quarto-%s.html" % q["slug"]
        gravar(nome, pagina(q, tab, modelo))
        print("%-32s %s · %s" % (nome, reais(valor(tab, q)), q["fotos"][0]))

    # a grade de cartoes de acomodacoes.html
    s = ler("acomodacoes.html")
    ini, fim = "<!-- CARTOES: inicio -->", "<!-- CARTOES: fim -->"
    if ini not in s or fim not in s:
        raise SystemExit("acomodacoes.html esta sem os marcadores %s / %s" % (ini, fim))
    grade = "\n\n".join(cartao(q, tab) for q in QUARTOS)
    s = re.sub(re.escape(ini) + r".*?" + re.escape(fim),
               ini + "\n" + grade + "\n    " + fim, s, flags=re.S)
    gravar("acomodacoes.html", s)
    print("acomodacoes.html                 %d cartoes" % len(QUARTOS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
