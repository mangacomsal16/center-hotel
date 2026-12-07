# -*- coding: utf-8 -*-
"""Monta a 404.html reaproveitando o cabecalho e o rodape das outras paginas."""
import io, os, re

base = r"C:\Users\otavi\OneDrive\Desktop\Center Hotel"
# CAMINHO e o endereco que vai no <base> da 404, e de proposito ele NAO e o
# dominio do site.
#
# A 404 pode aparecer em qualquer endereco do site, entao ela precisa de um
# <base> para os links relativos nao resolverem a partir do caminho errado.
# Esse <base> tem de ser do MESMO servidor que esta servindo a pagina, porque
# a Content Security Policy das paginas traz "base-uri 'self'": um <base>
# apontando para outro dominio e bloqueado pelo navegador e a pagina quebra
# inteira — CSS, imagens e todos os links.
#
# Por isso aqui vai so o caminho, sem dominio:
#   enquanto o site estiver no GitHub Pages ..... /center-hotel/
#   depois de virar para centerhotelrs.com.br ... /
CAMINHO = "/center-hotel/"

modelo = io.open(os.path.join(base, "grupos.html"), encoding="utf-8").read()

cabecalho = modelo[modelo.index('<a class="pular"'):modelo.index('<main id="conteudo">')]
rodape = modelo[modelo.index('<footer class="rodape">'):]

# O bloco de SEGURANCA (Content Security Policy + referrer) e igual em todas as
# paginas. Em vez de copiar, a 404 tira ele do modelo, para nunca ficar atras.
MARCA_FIM = '<meta name="referrer" content="strict-origin-when-cross-origin">' + "\n"
i = modelo.index("<!-- ====================== SEGURAN")
seguranca = modelo[i:modelo.index(MARCA_FIM, i) + len(MARCA_FIM)]

css = re.search(r'assets/css/style\.css\?v=\d+', modelo).group(0)
js = re.search(r'assets/js/main\.js\?v=\d+', modelo).group(0)

# o cabecalho da 404 nao marca pagina atual
cabecalho = cabecalho.replace(' aria-current="page"', '')

html = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
''' + seguranca + '''<!-- O GitHub Pages serve esta pagina quando o endereco nao existe. Como ela
     pode aparecer em qualquer caminho, o <base> faz os links relativos
     resolverem a partir da raiz do site. Ele e so o caminho, sem dominio,
     porque a CSP traz base-uri 'self' e bloqueia <base> de outro dominio.
     Virando para centerhotelrs.com.br, troque CAMINHO para "/". -->
<base href="''' + CAMINHO + '''">
<title>P\u00e1gina n\u00e3o encontrada \u2014 Center Hotel | Imb\u00e9, RS</title>
<meta name="description" content="Esta p\u00e1gina n\u00e3o existe mais ou o endere\u00e7o foi digitado errado. Volte para o in\u00edcio do Center Hotel ou fale com a recep\u00e7\u00e3o pelo WhatsApp (51) 99373-1024.">
<meta name="robots" content="noindex, follow">
<meta name="theme-color" content="#0E2A52">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Center Hotel">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="P\u00e1gina n\u00e3o encontrada \u2014 Center Hotel">
<meta property="og:description" content="Esta p\u00e1gina n\u00e3o existe mais ou o endere\u00e7o foi digitado errado.">
<link rel="icon" href="favicon.ico?v=202612072030" sizes="32x32">
<link rel="icon" href="assets/img/favicon.png?v=202612072030" type="image/png" sizes="512x512">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png?v=202612072030">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="''' + css + '''">
<noscript><style>.rev{opacity:1!important;transform:none!important}</style></noscript>
</head>
<body>
''' + cabecalho + '''<main id="conteudo">

<section class="erro-404">
  <div class="wrap">
    <div class="erro-caixa rev">
      <span class="erro-numero" aria-hidden="true">404</span>
      <h1>Essa p\u00e1gina a mar\u00e9 levou</h1>
      <p class="chamada">O endere\u00e7o que voc\u00ea abriu n\u00e3o existe mais, ou veio digitado errado.
      Mas o hotel continua aqui, a 150 metros da praia de Santa Terezinha.</p>

      <div class="erro-acoes">
        <a class="btn" href="index.html">Voltar para o in\u00edcio</a>
        <a class="btn btn--contorno" href="reservas.html">Ver datas e valores</a>
      </div>

      <h2 class="erro-titulo">Talvez voc\u00ea procure</h2>
      <ul class="erro-links">
        <li><a href="acomodacoes.html"><b>Acomoda\u00e7\u00f5es</b><span>Quartos para casal, fam\u00edlia e grupos</span></a></li>
        <li><a href="estrutura.html"><b>Estrutura e lazer</b><span>Duas piscinas, sal\u00e3o de jogos, cinema e restaurante</span></a></li>
        <li><a href="grupos.html"><b>Grupos e excurs\u00f5es</b><span>Caravanas, times e terceira idade</span></a></li>
        <li><a href="contato.html"><b>Contato</b><span>WhatsApp, e-mail e como chegar</span></a></li>
      </ul>

      <p class="mini" style="margin-top:30px">Se ainda assim n\u00e3o achar o que queria, chame a recep\u00e7\u00e3o no WhatsApp
      <a href="https://wa.me/5551993731024" target="_blank" rel="noopener">(51) 99373-1024</a>.</p>
    </div>
  </div>
</section>

</main>

''' + rodape

io.open(os.path.join(base, "404.html"), "w", encoding="utf-8").write(html)
print("404.html criado (%d bytes)" % len(html))

# confere que o rodape trouxe o script
print("tem main.js:", js in html)
