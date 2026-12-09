/* =========================================================
   CENTER HOTEL — scripts do site
   ========================================================= */
(function () {
  'use strict';

  /* ---- Configuração (mude aqui e vale no site todo) ---- */
  var ZAP = '5551993731024';          // WhatsApp de reservas — único telefone do hotel
  var MAX_HOSPEDES = 6;               // o quarto acomoda no máximo 6 pessoas
  var FIM_TEMPORADA_DIA = 28;         // a temporada vai até 28 de fevereiro
  var FIM_TEMPORADA_MES = 1;          // 0 = janeiro, 1 = fevereiro

  var $  = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- Dinheiro ----------
     Um lugar só para ler e escrever valor, porque o preço chega escrito à
     mão: do HTML da tabela de diárias ou do CMS do Wix. Usado por
     tarifario.js, reservas.js e precos.js — nenhum deles tem a sua própria
     conta, senão um dia eles discordam. */
  var Moeda = {
    /* Aceita os jeitos que aparecem na prática, todos valendo 1040 reais:
           1.040,00     1040,00     1.040     1040     1040.00
       Havendo vírgula, ela é o centavo e todo ponto é milhar (formato
       brasileiro). Sem vírgula, um ponto seguido de TRÊS dígitos é milhar,
       porque centavo tem dois: "1.040" vira 1040. Com um ou dois dígitos
       depois do ponto ele é o decimal: "155.00" vira 155. */
    numero: function (txt) {
      if (typeof txt === 'number') return isFinite(txt) ? txt : 0;
      var s = String(txt == null ? '' : txt).replace(/[^\d.,-]/g, '');
      if (s.indexOf(',') > -1) s = s.replace(/\./g, '').replace(',', '.');
      else s = s.replace(/\.(?=\d{3}(\D|$))/g, '');
      var n = parseFloat(s);
      return isFinite(n) ? n : 0;
    },
    /* 1040 -> "1.040,00", do jeito que a tabela de diárias mostra */
    texto: function (v) {
      return Number(v).toLocaleString('pt-BR',
        { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    },
    /* 1040 -> "R$ 1.040", do jeito que os cartões de quarto mostram */
    reais: function (v) {
      return 'R$ ' + Math.round(Number(v)).toLocaleString('pt-BR');
    },
  };
  window.Moeda = Moeda;

  /* ---------- Datas ---------- */
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function brDate(v) {
    if (!v) return '—';
    var p = String(v).split('-');
    return p.length === 3 ? p[2] + '/' + p[1] + '/' + p[0] : v;
  }
  function hoje() { var d = new Date(); d.setHours(0, 0, 0, 0); return d; }
  function fimDaTemporada() {
    var h = hoje();
    var f = new Date(h.getFullYear(), FIM_TEMPORADA_MES, FIM_TEMPORADA_DIA);
    if (h > f) f = new Date(h.getFullYear() + 1, FIM_TEMPORADA_MES, FIM_TEMPORADA_DIA);
    return f;
  }
  function somaDias(v, n) { var d = new Date(v + 'T12:00:00'); d.setDate(d.getDate() + n); return iso(d); }
  function maisUmDia(v) { return somaDias(v, 1); }

  var HOJE = iso(hoje());
  var FIM  = iso(fimDaTemporada());   // última data de saída: 28 de fevereiro
  var FIM_ENTRADA = somaDias(FIM, -1); // última chegada, para caber ao menos uma diária

  /* ---------- Contador de + e − ----------
     Troca o <select> por dois botões e um número. O valor continua num
     <input type="hidden"> com o mesmo name, então o resto do site (FormData,
     a prévia do WhatsApp, a página de reservas) não muda nada.

     Atributos no <div data-contador>:
       data-min / data-max   limites deste contador
       data-grupo            contadores que somados têm um teto comum
       data-grupo-max        o teto do grupo (padrão: 6 hóspedes)
       data-rotulo           "adulto|adultos"
       data-zero             texto quando é 0 ("sem crianças")
       data-curto            mostra só o número
     --------------------------------------------------- */
  function contadorCampo(c) { return $('input[name]', c); }
  function contadorRaiz(c) { return c.closest('form, [data-contadores]') || document; }
  function contadorTexto(c, n) {
    if (n === 0 && c.dataset.zero) return c.dataset.zero;
    var r = (c.dataset.rotulo || 'pessoa|pessoas').split('|');
    return n + ' ' + (n === 1 ? r[0] : r[1]);
  }
  function contadorMax(c) {
    var max = parseInt(c.dataset.max, 10);
    if (isNaN(max)) max = 99;
    if (c.dataset.grupo) {
      var teto = parseInt(c.dataset.grupoMax, 10) || MAX_HOSPEDES, outros = 0;
      $$('[data-contador][data-grupo="' + c.dataset.grupo + '"]', contadorRaiz(c))
        .forEach(function (o) { if (o !== c) outros += parseInt(contadorCampo(o).value, 10) || 0; });
      max = Math.min(max, teto - outros);
    }
    return max;
  }
  function desenharContador(c) {
    var campo = contadorCampo(c);
    var min = parseInt(c.dataset.min, 10) || 0;
    var max = contadorMax(c);
    var n = parseInt(campo.value, 10);
    if (isNaN(n)) n = min;
    n = Math.max(min, Math.min(max, n));
    if (String(n) !== campo.value) campo.value = String(n);
    var texto = contadorTexto(c, n);
    var saida = $('[data-valor]', c);
    saida.textContent = c.hasAttribute('data-curto') ? String(n) : texto;
    saida.setAttribute('aria-label', texto);
    saida.title = texto;
    $('[data-menos]', c).disabled = n <= min;
    $('[data-mais]', c).disabled = n >= max;
  }
  function ligarContadores(raiz) {
    $$('[data-contador]', raiz || document).forEach(function (c) {
      var campo = contadorCampo(c);
      $$('[data-menos],[data-mais]', c).forEach(function (b) {
        b.addEventListener('click', function () {
          var passo = b.hasAttribute('data-mais') ? 1 : -1;
          var min = parseInt(c.dataset.min, 10) || 0;
          var n = (parseInt(campo.value, 10) || 0) + passo;
          n = Math.max(min, Math.min(contadorMax(c), n));
          if (String(n) === campo.value) return;
          campo.value = String(n);
          campo.dispatchEvent(new Event('change', { bubbles: true }));
        });
      });
      /* qualquer mudança no valor redesenha o grupo todo: o teto de um
         depende de quanto o outro já tem */
      campo.addEventListener('change', function () {
        $$('[data-contador]', contadorRaiz(c)).forEach(desenharContador);
      });
      desenharContador(c);
    });
  }

  /* ---------- Hóspedes (máx. 6, adultos + crianças) ---------- */
  function textoHospedes(a, c, idades) {
    a = a || 0; c = c || 0;
    var t = a + (a === 1 ? ' adulto' : ' adultos');
    if (c > 0) {
      t += ' e ' + c + (c === 1 ? ' criança' : ' crianças');
      if (idades && idades.length) t += ' (' + idades.join(', ') + ')';
    }
    return t;
  }
  /* o teto de hóspedes acompanha quantos quartos a pessoa pediu:
     cada quarto acomoda 6, então 2 quartos abrem espaço para 12 */
  function ajustarTetoHospedes(form) {
    var campo = $('[name="quartos"]', form);
    if (!campo) return;
    var teto = tetoDoForm(form);
    var contadores = $$('[data-contador][data-grupo="hospedes"]', form);
    /* de trás para a frente: diminuindo o número de quartos, quem cede
       lugar são as crianças, não os adultos */
    contadores.slice().reverse().forEach(function (c) {
      /* o teto deste contador é o do grupo menos o mínimo dos outros:
         sempre tem de caber pelo menos um adulto */
      var outros = 0;
      contadores.forEach(function (o) { if (o !== c) outros += parseInt(o.dataset.min, 10) || 0; });
      c.dataset.grupoMax = String(teto);
      c.dataset.max = String(teto - outros);
      desenharContador(c);
    });
  }

  function tetoDoForm(form) {
    var campo = $('[name="quartos"]', form);
    var quartos = campo ? Math.max(1, parseInt(campo.value, 10) || 1) : 1;
    return MAX_HOSPEDES * quartos;
  }
  function limitarHospedes(form) {
    var A = $('[name="adultos"]', form), C = $('[name="criancas"]', form);
    if (!A || !C) return;
    var teto = tetoDoForm(form);
    var a = parseInt(A.value, 10) || 1;
    var c = parseInt(C.value, 10) || 0;
    if (a + c > teto) {
      c = Math.max(0, teto - a);
      C.value = String(c);
      $$('[data-contador]', form).forEach(desenharContador);
    }
  }

  /* ---------- Prepara todo formulário (datas + hóspedes) ---------- */
  function prepararForm(form) {
    var ent = $('[name="entrada"]', form), sai = $('[name="saida"]', form);
    if (ent) {
      ent.min = HOJE; ent.max = FIM_ENTRADA;
      if (!ent.value || ent.value > FIM_ENTRADA) ent.value = HOJE > FIM_ENTRADA ? FIM_ENTRADA : HOJE;
    }
    if (sai) {
      sai.max = FIM;
      sai.min = ent && ent.value ? maisUmDia(ent.value) : HOJE;
      if (!sai.value || sai.value <= (ent ? ent.value : '')) {
        sai.value = ent && ent.value ? maisUmDia(ent.value) : HOJE;
      }
      if (sai.value > FIM) sai.value = FIM;
    }
    if (ent && sai) {
      ent.addEventListener('change', function () {
        if (ent.value > FIM_ENTRADA) ent.value = FIM_ENTRADA;
        sai.min = maisUmDia(ent.value);
        if (sai.value <= ent.value) sai.value = maisUmDia(ent.value);
        if (sai.value > FIM) sai.value = FIM;
        atualizarPrevia();
      });
      sai.addEventListener('change', function () {
        if (sai.value > FIM) sai.value = FIM;
        if (ent.value && sai.value <= ent.value) sai.value = maisUmDia(ent.value);
        atualizarPrevia();
      });
    }
    ajustarTetoHospedes(form);
    limitarHospedes(form);
    $$('[name="adultos"],[name="criancas"]', form).forEach(function (s) {
      s.addEventListener('change', function () { limitarHospedes(form); atualizarPrevia(); });
    });
    var campoQuartos = $('[name="quartos"]', form);
    if (campoQuartos) {
      campoQuartos.addEventListener('change', function () {
        ajustarTetoHospedes(form); atualizarPrevia();
      });
    }
  }

  /* ---------- Mensagens prontas para o WhatsApp ---------- */
  function abrirZap(texto) {
    window.open('https://wa.me/' + ZAP + '?text=' + encodeURIComponent(texto), '_blank', 'noopener');
  }

  /* só os assuntos de reserva e orçamento pedem datas, hóspedes e quartos */
  function assuntoPedeDatas(form) {
    var sel = $('[name="assunto"]', form);
    if (!sel) return true;
    return /reserva|orçamento|orcamento/i.test(sel.value);
  }
  function rotuloIdade(v) {
    v = parseInt(v, 10);
    return v === 0 ? 'menos de 1 ano' : v + (v === 1 ? ' ano' : ' anos');
  }
  function montarIdades(form) {
    var caixa = $('[data-idades]', form);
    if (!caixa) return [];
    var grade = $('.idades', caixa);
    var c = parseInt(($('[name="criancas"]', form) || {}).value, 10) || 0;
    caixa.hidden = c === 0 || !assuntoPedeDatas(form);
    if (grade.children.length !== c) {
      var antigos = $$('[data-idade]', grade).map(function (s) { return s.value; });
      grade.innerHTML = '';
      for (var i = 0; i < c; i++) {
        var bloco = document.createElement('div');
        var lab = document.createElement('label');
        lab.setAttribute('for', 'idade' + i);
        lab.textContent = (i + 1) + 'ª criança';
        var sel = document.createElement('select');
        sel.id = 'idade' + i; sel.name = 'idade' + i;
        sel.setAttribute('data-idade', '');
        for (var j = 0; j <= 17; j++) {
          var op = document.createElement('option');
          op.value = j; op.textContent = rotuloIdade(j);
          sel.appendChild(op);
        }
        sel.value = antigos[i] !== undefined ? antigos[i] : '6';
        bloco.appendChild(lab); bloco.appendChild(sel); grade.appendChild(bloco);
      }
    }
    return $$('[data-idade]', grade).map(function (s) { return rotuloIdade(s.value); });
  }
  function alternarCampos(form) {
    var bloco = $('[data-campos-reserva]', form);
    if (bloco) bloco.hidden = !assuntoPedeDatas(form);
    montarIdades(form);
  }

  function msgContato(form) {
    var d = new FormData(form);
    var a = parseInt(d.get('adultos'), 10) || 2;
    var c = parseInt(d.get('criancas'), 10) || 0;
    var L = ['Olá! Vim pelo site do Center Hotel.', ''];
    L.push('Assunto: ' + (d.get('assunto') || 'Contato'));
    L.push('');
    L.push('• Nome: ' + (d.get('nome') || '—'));
    L.push('• E-mail: ' + (d.get('email') || '—'));
    if ((d.get('telefone') || '').trim()) L.push('• Telefone: ' + d.get('telefone'));
    if (assuntoPedeDatas(form)) {
      L.push('• Período: ' + brDate(d.get('entrada')) + ' a ' + brDate(d.get('saida')));
      L.push('• Hóspedes: ' + textoHospedes(a, c, montarIdades(form)));
      if (d.get('quartos')) L.push('• Quartos: ' + d.get('quartos'));
    }
    var m = (d.get('mensagem') || '').trim();
    if (m) { L.push(''); L.push(m); }
    return L.join('\n');
  }

  /* ---------- Prévia ao vivo da mensagem ---------- */
  var formContato = $('[data-contato]');
  var caixaPrevia = $('[data-previa]');
  function atualizarPrevia() {
    if (!formContato || !caixaPrevia) return;
    caixaPrevia.textContent = msgContato(formContato);
  }

  /* ---------- Barra de reservas: leva as escolhas para a página de reservas ---------- */
  function linkReservas(form) {
    var q = new URLSearchParams();
    var ent = $('[name="entrada"]', form), sai = $('[name="saida"]', form);
    var a = $('[name="adultos"]', form), c = $('[name="criancas"]', form);
    if (ent && ent.value) q.set('entrada', ent.value);
    if (sai && sai.value) q.set('saida', sai.value);
    if (a) q.set('adultos', a.value);
    if (c) q.set('criancas', c.value);
    return 'reservas.html?' + q.toString();
  }
  // o formulario navega sozinho (action="reservas.html" method="get"),
  // entao funciona mesmo se o JS falhar; aqui so preparamos datas e hospedes
  /* a página de reservas cria contadores novos quando o hóspede
     acrescenta um quarto; por isso o componente fica exposto */
  window.Contadores = { ligar: ligarContadores, desenhar: desenharContador };
  ligarContadores(document);
  $$('[data-reserva]').forEach(prepararForm);

  /* ---------- Formulário de contato ---------- */
  if (formContato) {
    prepararForm(formContato);

    // sugestões de mensagem: acrescentam o texto na caixa
    $$('[data-pronta]').forEach(function (b) {
      b.addEventListener('click', function () {
        var campo = $('[name="mensagem"]', formContato);
        if (!campo) return;
        var atual = campo.value.trim();
        var novo = b.getAttribute('data-pronta');
        if (atual.indexOf(novo) === -1) campo.value = atual ? atual + '\n' + novo : novo;
        campo.focus();
        atualizarPrevia();
      });
    });

    formContato.addEventListener('input', atualizarPrevia);
    formContato.addEventListener('change', function () {
      alternarCampos(formContato);
      atualizarPrevia();
    });
    alternarCampos(formContato);
    atualizarPrevia();

    formContato.addEventListener('submit', function (e) {
      e.preventDefault();                 // o navegador já validou nome e e-mail
      abrirZap(msgContato(formContato));
      var ok = $('.form-ok');
      if (ok) ok.hidden = false;
    });
  }

  /* ---------- Menu mobile ---------- */
  var hamb = $('.hamb');
  if (hamb) {
    hamb.addEventListener('click', function () {
      var aberto = document.body.classList.toggle('menu-aberto');
      hamb.setAttribute('aria-expanded', aberto ? 'true' : 'false');
      document.body.style.overflow = aberto ? 'hidden' : '';
    });
    $$('.painel a').forEach(function (a) {
      a.addEventListener('click', function () {
        document.body.classList.remove('menu-aberto');
        hamb.setAttribute('aria-expanded', 'false');
        document.body.style.overflow = '';
      });
    });
  }

  /* ---------- Cabeçalho + barra fixa ---------- */
  var topo = $('.topo'), barra = $('.reserva-fixa'), caixa = $('.reserva');
  function aoRolar() {
    var y = window.pageYOffset;
    if (topo) topo.classList.toggle('fixo', y > 8);
    if (barra && caixa) {
      var limite = caixa.getBoundingClientRect().bottom + y;
      barra.classList.toggle('visivel', y > limite + 40);
    }
  }
  var pedindo = false;
  window.addEventListener('scroll', function () {
    if (pedindo) return;
    pedindo = true;
    window.requestAnimationFrame(function () { aoRolar(); pedindo = false; });
  }, { passive: true });
  aoRolar();

  // a barra fixa leva as escolhas feitas na barra principal
  var botaoFixo = $('.reserva-fixa .btn');
  if (botaoFixo && caixa) {
    var formPrincipal = $('[data-reserva]', caixa);
    var sincronizar = function () { botaoFixo.href = linkReservas(formPrincipal); };
    if (formPrincipal) {
      sincronizar();
      formPrincipal.addEventListener('change', sincronizar);
    }
  }


  /* ---------- Privacidade: aviso e mapa sob autorização ----------
     O site não grava cookies. A única coisa guardada é a resposta a este
     aviso, no localStorage do próprio aparelho, para não perguntar de novo.
     O mapa do Google só é carregado com autorização, porque ele grava
     cookies de terceiro. */
  var CHAVE_PRIV = 'ch-privacidade';

  function escolhaPrivacidade() {
    try { return localStorage.getItem(CHAVE_PRIV); } catch (e) { return null; }
  }
  function gravarPrivacidade(v) {
    try { localStorage.setItem(CHAVE_PRIV, v); } catch (e) {}
  }

  function carregarMapa(caixa) {
    var frame = $('[data-mapa]', caixa), aviso = $('[data-mapa-aviso]', caixa);
    if (frame) {
      if (!frame.getAttribute('src') && frame.dataset.src) frame.setAttribute('src', frame.dataset.src);
      frame.hidden = false;
    }
    if (aviso) aviso.hidden = true;
  }
  function prepararMapas() {
    var liberado = escolhaPrivacidade() === 'tudo';
    $$('[data-mapa-caixa]').forEach(function (caixa) {
      if (liberado) { carregarMapa(caixa); return; }
      var frame = $('[data-mapa]', caixa), aviso = $('[data-mapa-aviso]', caixa);
      if (frame) frame.hidden = true;
      if (aviso) {
        aviso.hidden = false;
        var b = $('[data-mapa-carregar]', aviso);
        if (b && !b.dataset.ligado) {
          b.dataset.ligado = '1';
          b.addEventListener('click', function () { carregarMapa(caixa); });
        }
      }
    });
  }

  function fecharAviso(caixa, escolha) {
    gravarPrivacidade(escolha);
    caixa.classList.remove('visivel');
    document.body.classList.remove('aviso-aberto');
    window.setTimeout(function () { caixa.remove(); }, 500);
    prepararMapas();
  }

  function mostrarAvisoPrivacidade() {
    if (escolhaPrivacidade()) return;
    var d = document.createElement('div');
    d.className = 'aviso-cookies';
    d.setAttribute('role', 'region');
    d.setAttribute('aria-label', 'Aviso de privacidade');
    d.innerHTML = '<div class="wrap">' +
      '<p>Este site <b>n\u00e3o usa cookies de rastreamento</b> e n\u00e3o guarda os seus dados. ' +
      'S\u00f3 precisamos da sua autoriza\u00e7\u00e3o para carregar o <b>mapa do Google</b>, ' +
      'que grava cookies pr\u00f3prios. <a href="privacidade.html">Ler a pol\u00edtica de privacidade</a>.</p>' +
      '<div class="acoes">' +
      '<button type="button" class="btn" data-aceitar>Aceitar o mapa</button>' +
      '<button type="button" class="btn btn--fantasma" data-recusar>S\u00f3 o essencial</button>' +
      '</div></div>';
    document.body.appendChild(d);
    $('[data-aceitar]', d).addEventListener('click', function () { fecharAviso(d, 'tudo'); });
    $('[data-recusar]', d).addEventListener('click', function () { fecharAviso(d, 'essencial'); });
    window.requestAnimationFrame(function () {
      d.classList.add('visivel');
      document.body.classList.add('aviso-aberto');
    });
  }

  prepararMapas();
  mostrarAvisoPrivacidade();

  /* botão "rever minha escolha", na página de privacidade */
  $$('[data-rever-cookies]').forEach(function (b) {
    b.addEventListener('click', function () {
      try { localStorage.removeItem(CHAVE_PRIV); } catch (e) {}
      prepararMapas();
      mostrarAvisoPrivacidade();
    });
  });

  /* ---------- Carrossel ---------- */
  $$('.carrossel').forEach(function (c) {
    var trilho = $('.trilho', c), ant = $('[data-ant]', c), prox = $('[data-prox]', c);
    if (!trilho) return;
    function passo() {
      var item = trilho.firstElementChild;
      if (!item) return 300;
      var gap = parseFloat(getComputedStyle(trilho).columnGap) || 18;
      return item.getBoundingClientRect().width + gap;
    }
    function estado() {
      if (!ant || !prox) return;
      ant.disabled = trilho.scrollLeft < 8;
      prox.disabled = trilho.scrollLeft + trilho.clientWidth >= trilho.scrollWidth - 8;
    }
    if (ant)  ant.addEventListener('click',  function () { trilho.scrollBy({ left: -passo(), behavior: 'smooth' }); });
    if (prox) prox.addEventListener('click', function () { trilho.scrollBy({ left:  passo(), behavior: 'smooth' }); });
    trilho.addEventListener('scroll', estado, { passive: true });
    window.addEventListener('resize', estado);
    estado();
  });

  /* ---------- Galeria com lupa ----------
     A lupa nao e mais so da galeria da home: a pagina de cada quarto abre
     ela com a propria lista de fotos. Por isso a lista deixou de ser fixa e
     virou argumento de window.Lupa.abrir(lista, i, aoFechar), onde cada
     item e { src, alt }. Quem fecha recebe de volta a foto em que parou,
     para a pagina acompanhar. */
  var lupa = $('.lupa');
  if (lupa) {
    var alvo = $('.lupa img');
    var contaLupa = $('.lupa .conta');
    var lista = [];
    var atual = 0;
    var aoFechar = null;

    function mostrar(i) {
      if (!lista.length) return;
      atual = (i + lista.length) % lista.length;
      alvo.src = lista[atual].src;
      alvo.alt = lista[atual].alt || '';
      if (contaLupa) contaLupa.textContent = (atual + 1) + ' / ' + lista.length;
    }
    function abrir(novaLista, i, aviso) {
      if (!novaLista || !novaLista.length) return;
      lista = novaLista;
      aoFechar = aviso || null;
      mostrar(i || 0);
      lupa.classList.add('ativa');
      document.body.style.overflow = 'hidden';
      var f = $('.fechar', lupa); if (f) f.focus();
    }
    function fechar() {
      lupa.classList.remove('ativa');
      document.body.style.overflow = '';
      if (aoFechar) { aoFechar(atual); aoFechar = null; }
    }

    /* a galeria da home e das paginas internas: botoes com data-foto */
    var fotos = $$('[data-foto]');
    var daPagina = fotos.map(function (b) {
      var img = $('img', b);
      return { src: b.dataset.foto || (img && img.src), alt: (img && img.alt) || '' };
    });
    fotos.forEach(function (b, i) {
      b.addEventListener('click', function () { abrir(daPagina, i); });
    });

    $('.lupa .fechar').addEventListener('click', fechar);
    $('.lupa .ant').addEventListener('click', function () { mostrar(atual - 1); });
    $('.lupa .prox').addEventListener('click', function () { mostrar(atual + 1); });
    lupa.addEventListener('click', function (e) { if (e.target === lupa) fechar(); });
    document.addEventListener('keydown', function (e) {
      if (!lupa.classList.contains('ativa')) return;
      if (e.key === 'Escape') fechar();
      if (e.key === 'ArrowRight') mostrar(atual + 1);
      if (e.key === 'ArrowLeft') mostrar(atual - 1);
    });

    window.Lupa = { abrir: abrir };
  }

  /* ---------- Galeria da página de um quarto ----------
     Uma foto grande no palco e as miniaturas embaixo. As miniaturas usam
     data-qfoto, e não data-foto, porque data-foto é o gatilho da lupa do
     resto do site — aqui a miniatura só troca a foto do palco. */
  var palco = $('.qdet-palco');
  if (palco) {
    var grande = $('img', palco);
    var contaQuarto = $('.qdet-conta', palco);
    var minis = $$('.qdet-miniaturas button');
    var qAtual = 0;

    function mostrarQuarto(i) {
      if (!minis.length) return;
      qAtual = (i + minis.length) % minis.length;
      var b = minis[qAtual], mini = $('img', b);
      grande.src = b.dataset.qfoto;
      grande.alt = (mini && mini.alt) || '';
      /* a primeira foto vem com fetchpriority alto; as seguintes não */
      grande.removeAttribute('fetchpriority');
      minis.forEach(function (o, n) {
        if (n === qAtual) o.setAttribute('aria-current', 'true');
        else o.removeAttribute('aria-current');
      });
      if (contaQuarto) contaQuarto.textContent = (qAtual + 1) + ' / ' + minis.length;
    }

    /* as mesmas fotos, do tamanho que a tela deixar, quando clica na grande */
    var fotosQuarto = minis.map(function (b) {
      var mini = $('img', b);
      return { src: b.dataset.qfoto, alt: (mini && mini.alt) || '' };
    });
    function ampliar() {
      if (window.Lupa) window.Lupa.abrir(fotosQuarto, qAtual, mostrarQuarto);
      else mostrarQuarto(qAtual + 1);   /* sem a lupa, pelo menos passa a foto */
    }

    minis.forEach(function (b, i) {
      b.addEventListener('click', function () { mostrarQuarto(i); });
    });
    $('.qdet-ant', palco).addEventListener('click', function () { mostrarQuarto(qAtual - 1); });
    $('.qdet-prox', palco).addEventListener('click', function () { mostrarQuarto(qAtual + 1); });
    grande.addEventListener('click', ampliar);
    var botaoZoom = $('.qdet-zoom', palco);
    if (botaoZoom) botaoZoom.addEventListener('click', ampliar);
    palco.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowRight') { mostrarQuarto(qAtual + 1); e.preventDefault(); }
      if (e.key === 'ArrowLeft') { mostrarQuarto(qAtual - 1); e.preventDefault(); }
      if (e.key === 'Enter' && e.target === grande) { ampliar(); e.preventDefault(); }
    });
  }

  /* ---------- Revelar ao rolar ---------- */
  var alvos = $$('.rev');
  if ('IntersectionObserver' in window && alvos.length) {
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) {
        if (!en.isIntersecting) return;
        var el = en.target;
        el.classList.add('vis');
        io.unobserve(el);
        /* O atraso abaixo é só para os blocos entrarem em escadinha. Se ficar,
           ele atrasa também o :hover do elemento — um cartão com 210ms de
           atraso parece que não responde ao mouse. Então some assim que a
           entrada termina. */
        window.setTimeout(function () { el.style.transitionDelay = ''; }, 1000);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    alvos.forEach(function (el, i) {
      el.style.transitionDelay = (Math.min(i % 4, 3) * 70) + 'ms';
      io.observe(el);
    });
  } else {
    alvos.forEach(function (el) { el.classList.add('vis'); });
  }

  /* ---------- Ano no rodapé ---------- */
  $$('[data-ano]').forEach(function (e) { e.textContent = new Date().getFullYear(); });
})();
