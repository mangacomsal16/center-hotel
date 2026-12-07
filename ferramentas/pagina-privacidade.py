# -*- coding: utf-8 -*-
"""Monta a privacidade.html reaproveitando cabecalho e rodape."""
import io, os, re

base = r"C:\Users\otavi\OneDrive\Desktop\Center Hotel"
SITE = "https://www.centerhotelrs.com.br/"

modelo = io.open(os.path.join(base, "grupos.html"), encoding="utf-8").read()
cabecalho = modelo[modelo.index('<a class="pular"'):modelo.index('<main id="conteudo">')]
rodape = modelo[modelo.index('<footer class="rodape">'):]
css = re.search(r'assets/css/style\.css\?v=\d+', modelo).group(0)
cabecalho = cabecalho.replace(' aria-current="page"', '')

# O bloco de SEGURANCA (Content Security Policy + referrer) e igual em todas as
# paginas. Sai do modelo, para esta pagina nunca ficar sem ele ao ser regerada.
MARCA_FIM = '<meta name="referrer" content="strict-origin-when-cross-origin">' + "\n"
_i = modelo.index("<!-- ====================== SEGURAN")
seguranca = modelo[_i:modelo.index(MARCA_FIM, _i) + len(MARCA_FIM)]

corpo = '''<main id="conteudo">

<section class="hero-pagina" style="min-height:min(34vh,260px)">
  <img src="assets/img/recepcao-hall.jpg" alt="" aria-hidden="true" loading="eager">
  <div class="ondas-borda" aria-hidden="true"></div>
  <div class="wrap">
    <nav class="migalhas" aria-label="Voc\u00ea est\u00e1 aqui">
      <a href="index.html">In\u00edcio</a> <span>/</span> <span>Privacidade</span>
    </nav>
    <h1>Privacidade e cookies</h1>
    <p class="chamada">O que o site faz \u2014 e o que n\u00e3o faz \u2014 com os seus dados.</p>
  </div>
</section>

<section class="secao">
  <div class="wrap">
    <div class="texto-longo rev">

      <p class="chamada">Resumindo: este site n\u00e3o guarda nada sobre voc\u00ea. N\u00e3o tem cadastro,
      n\u00e3o tem login, n\u00e3o tem banco de dados e n\u00e3o tem rastreador de publicidade. O que voc\u00ea
      preenche aqui vira uma mensagem que \u00e9 enviada por voc\u00ea, do seu WhatsApp, para a recep\u00e7\u00e3o.</p>

      <h2>Quem \u00e9 o respons\u00e1vel</h2>
      <p>Center Hotel \u2014 Rua Edith de Lourdes, 288, Santa Terezinha, Imb\u00e9/RS, CEP 95625-000.
      Contato para assuntos de privacidade: WhatsApp
      <a href="https://wa.me/5551993731024" target="_blank" rel="noopener">(51) 99373-1024</a>
      ou <a href="mailto:centerhotel@terra.com.br">centerhotel@terra.com.br</a>.</p>

      <h2>Que dados o site trata</h2>
      <ul class="lista-texto">
        <li><b>Nenhum dado \u00e9 gravado neste site.</b> N\u00e3o h\u00e1 servidor que receba formul\u00e1rio,
        nem planilha, nem banco de dados. As p\u00e1ginas s\u00e3o arquivos est\u00e1ticos.</li>
        <li><b>Formul\u00e1rio de contato:</b> o que voc\u00ea escreve serve apenas para montar o texto
        da mensagem na sua tela. Ao clicar em enviar, o site abre o WhatsApp com esse texto
        pronto \u2014 quem envia \u00e9 voc\u00ea, do seu pr\u00f3prio n\u00famero. Nada passa por aqui.</li>
        <li><b>Datas, h\u00f3spedes e valores</b> da p\u00e1gina de reservas s\u00e3o calculados no seu
        pr\u00f3prio navegador e desaparecem quando voc\u00ea fecha a p\u00e1gina.</li>
        <li><b>Reserva de fato:</b> quando voc\u00ea fecha uma reserva com a recep\u00e7\u00e3o, a\u00ed sim o hotel
        trata nome, contato e dados da hospedagem \u2014 pelo WhatsApp, por e-mail ou no balc\u00e3o,
        para executar o contrato de hospedagem e cumprir as obriga\u00e7\u00f5es legais de registro de
        h\u00f3spedes. Isso acontece fora deste site.</li>
      </ul>

      <h2>Cookies</h2>
      <p>O site <b>n\u00e3o usa cookies pr\u00f3prios</b> e n\u00e3o tem Google Analytics, pixel de rede social
      nem qualquer rastreador. A \u00fanica coisa guardada no seu navegador \u00e9 a sua resposta ao aviso
      de privacidade, para o aviso n\u00e3o aparecer de novo a cada visita. Ela fica no
      <i>localStorage</i> do seu pr\u00f3prio aparelho, com o nome <code>ch-privacidade</code>, e some
      se voc\u00ea limpar os dados do navegador.</p>

      <h2>Servi\u00e7os de terceiros</h2>
      <ul class="lista-texto">
        <li><b>Google Maps</b> \u2014 o mapa da p\u00e1gina de contato s\u00f3 \u00e9 carregado se voc\u00ea autorizar.
        Enquanto voc\u00ea n\u00e3o autorizar, fica no lugar dele um aviso com um link para abrir o mapa
        no Google. Carregando o mapa, o Google pode gravar cookies e receber o seu IP, segundo a
        <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">pol\u00edtica de privacidade do Google</a>.</li>
        <li><b>Google Fonts</b> \u2014 as letras do site v\u00eam dos servidores do Google, que recebem o
        seu IP para entregar o arquivo. N\u00e3o gravam cookies.</li>
        <li><b>WhatsApp (Meta)</b> \u2014 ao clicar em qualquer bot\u00e3o de WhatsApp, voc\u00ea sai do site e
        passa a valer a pol\u00edtica da Meta.</li>
        <li><b>GitHub Pages</b> \u2014 hospeda as p\u00e1ginas e, como todo servidor, registra o acesso
        (IP e hor\u00e1rio) nos seus pr\u00f3prios logs t\u00e9cnicos, aos quais o hotel n\u00e3o tem acesso.</li>
      </ul>

      <h2>Seus direitos</h2>
      <p>A Lei Geral de Prote\u00e7\u00e3o de Dados (Lei 13.709/2018) garante a voc\u00ea pedir confirma\u00e7\u00e3o do
      tratamento, acesso, corre\u00e7\u00e3o, anonimiza\u00e7\u00e3o, portabilidade, elimina\u00e7\u00e3o e informa\u00e7\u00e3o sobre
      compartilhamento dos seus dados, al\u00e9m de revogar o consentimento. Como este site n\u00e3o guarda
      nada, esses pedidos valem para os dados da sua hospedagem: fale com a recep\u00e7\u00e3o pelo WhatsApp
      ou pelo e-mail acima e o hotel responde.</p>

      <h2>Seguran\u00e7a</h2>
      <ul class="lista-texto">
        <li>O site \u00e9 servido sempre por <b>HTTPS</b>, com o conte\u00fado criptografado entre o seu
        navegador e o servidor.</li>
        <li>N\u00e3o existe \u00e1rea de login, painel administrativo nem banco de dados \u2014 n\u00e3o h\u00e1 cadastro
        de cliente para ser vazado.</li>
        <li>As p\u00e1ginas trazem uma <i>Content Security Policy</i>, que proíbe o navegador de
        executar qualquer script que n\u00e3o seja do pr\u00f3prio site, barrando a inje\u00e7\u00e3o de c\u00f3digo.</li>
        <li>Nenhum pagamento \u00e9 feito pelo site. O site n\u00e3o pede e n\u00e3o aceita cart\u00e3o, CPF, senha
        nem dados banc\u00e1rios \u2014 se alguma p\u00e1gina pedir isso dizendo ser o Center Hotel,
        <b>desconfie e fale com a recep\u00e7\u00e3o</b>.</li>
      </ul>

      <h2>Mudar a sua escolha</h2>
      <p>Pode rever a qualquer momento a resposta que voc\u00ea deu ao aviso de privacidade.</p>
      <p><button type="button" class="btn btn--contorno" data-rever-cookies>Rever minha escolha</button></p>

      <h2>Mudan\u00e7as nesta p\u00e1gina</h2>
      <p>Se algo mudar \u2014 um servi\u00e7o novo, uma ferramenta de medi\u00e7\u00e3o \u2014 esta p\u00e1gina \u00e9 atualizada
      antes. \u00daltima atualiza\u00e7\u00e3o: <b>dezembro de 2026</b>.</p>

    </div>
  </div>
</section>

</main>

'''

html = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
''' + seguranca + '''<title>Privacidade e cookies \u2014 Center Hotel | Imb\u00e9, RS</title>
<meta name="description" content="O site do Center Hotel n\u00e3o guarda dados, n\u00e3o usa cookies de rastreamento e n\u00e3o pede cart\u00e3o nem senha. Veja o que \u00e9 tratado e quais s\u00e3o os seus direitos pela LGPD.">
<meta name="theme-color" content="#0E2A52">
<link rel="canonical" href="''' + SITE + '''privacidade.html">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Center Hotel">
<meta property="og:locale" content="pt_BR">
<meta property="og:url" content="''' + SITE + '''privacidade.html">
<meta property="og:title" content="Privacidade e cookies \u2014 Center Hotel | Imb\u00e9, RS">
<meta property="og:description" content="O site do Center Hotel n\u00e3o guarda dados, n\u00e3o usa cookies de rastreamento e n\u00e3o pede cart\u00e3o nem senha.">
<meta property="og:image" content="''' + SITE + '''assets/img/fachada.jpg">
<meta name="twitter:card" content="summary_large_image">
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
''' + cabecalho + corpo + rodape

io.open(os.path.join(base, "privacidade.html"), "w", encoding="utf-8").write(html)
print("privacidade.html criada (%d bytes)" % len(html))
