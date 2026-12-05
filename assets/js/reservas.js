/* =========================================================
   CENTER HOTEL — página de reservas
   Calendário da temporada + cálculo do valor ao vivo
   ========================================================= */
(function () {
  'use strict';

  var ZAP = '5551993731024';
  var MAX_HOSPEDES = 6;
  var FIM_DIA = 28, FIM_MES = 1;          // temporada até 28 de fevereiro

  var $  = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var cal = $('[data-calendario]');
  if (!cal) return;

  /* ---------- Datas ---------- */
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function doIso(v) { return new Date(v + 'T12:00:00'); }
  function br(v) { if (!v) return '—'; var p = v.split('-'); return p[2] + '/' + p[1] + '/' + p[0]; }
  function hoje() { var d = new Date(); d.setHours(0, 0, 0, 0); return d; }
  function fimTemporada() {
    var h = hoje(), f = new Date(h.getFullYear(), FIM_MES, FIM_DIA);
    if (h > f) f = new Date(h.getFullYear() + 1, FIM_MES, FIM_DIA);
    return f;
  }
  function noites(a, b) { return Math.round((doIso(b) - doIso(a)) / 864e5); }

  var INICIO = hoje(), FIM = fimTemporada();
  var MESES = ['janeiro','fevereiro','março','abril','maio','junho',
               'julho','agosto','setembro','outubro','novembro','dezembro'];
  var DIAS = ['D','S','T','Q','Q','S','S'];

  /* lista de meses da temporada, do mês de hoje até fevereiro */
  var mesesTemporada = [];
  (function () {
    var m = new Date(INICIO.getFullYear(), INICIO.getMonth(), 1);
    var ultimo = new Date(FIM.getFullYear(), FIM.getMonth(), 1);
    while (m <= ultimo) { mesesTemporada.push(new Date(m)); m.setMonth(m.getMonth() + 1); }
  })();

  var paginaMes = 0;                       // índice do 1º mês mostrado
  var entrada = null, saida = null;        // ISO ou null
  var ISO_FIM = iso(FIM);

  /* ---------- Mínimo de diárias das datas especiais ----------
     O réveillon pede 3 noites e o Planeta 2. Depois de escolher a chegada,
     as saídas que não chegam nesse mínimo ficam bloqueadas no calendário. */
  var bloqueio = null;                     // { datas, nome, minimo, primeira }
  function calcularBloqueio() {
    bloqueio = null;
    var T = window.Tarifario;
    if (!entrada || saida || !T || !T.minimoDeNoites) return;
    var datas = [], nome = '', minimo = 0, v = somaDiasIso(entrada, 1);
    while (v <= ISO_FIM) {
      var m = T.minimoDeNoites(entrada, v);
      if (noites(entrada, v) < m) {
        datas.push(v);
        minimo = m;
        nome = T.nomeTemporada(T.especialDaEstadia(entrada, v));
      }
      v = somaDiasIso(v, 1);
    }
    if (datas.length) {
      bloqueio = { datas: datas, nome: nome, minimo: minimo,
                   primeira: somaDiasIso(datas[datas.length - 1], 1) };
    }
  }
  function somaDiasIso(v, n) { var d = doIso(v); d.setDate(d.getDate() + n); return iso(d); }

  /* ---------- Desenha o calendário ---------- */
  function desenhar() {
    calcularBloqueio();
    var nota = $('[data-cal-aviso]', cal);
    if (nota) {
      nota.hidden = !bloqueio;
      if (bloqueio) {
        nota.textContent = bloqueio.nome + ' pede no mínimo ' + bloqueio.minimo +
          ' diárias — a saída só pode ser a partir de ' + br(bloqueio.primeira) + '.';
      }
    }
    var caixa = $('.cal-meses', cal);
    caixa.innerHTML = '';
    var quantos = window.matchMedia('(max-width:720px)').matches ? 1 : 2;
    for (var k = 0; k < quantos; k++) {
      var m = mesesTemporada[paginaMes + k];
      if (m) caixa.appendChild(mes(m));
    }
    $('[data-mes-ant]', cal).disabled = paginaMes <= 0;
    $('[data-mes-prox]', cal).disabled = paginaMes + quantos >= mesesTemporada.length;
  }

  function mes(data) {
    var div = document.createElement('div');
    div.className = 'cal-mes';
    var h = document.createElement('h4');
    h.textContent = MESES[data.getMonth()] + ' de ' + data.getFullYear();
    div.appendChild(h);

    var sem = document.createElement('div');
    sem.className = 'cal-semana';
    DIAS.forEach(function (d) { var s = document.createElement('span'); s.textContent = d; sem.appendChild(s); });
    div.appendChild(sem);

    var grade = document.createElement('div');
    grade.className = 'cal-dias';
    var primeiro = new Date(data.getFullYear(), data.getMonth(), 1);
    var total = new Date(data.getFullYear(), data.getMonth() + 1, 0).getDate();
    for (var v = 0; v < primeiro.getDay(); v++) grade.appendChild(document.createElement('span'));

    for (var d = 1; d <= total; d++) {
      var dia = new Date(data.getFullYear(), data.getMonth(), d);
      var val = iso(dia);
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = d;
      b.dataset.dia = val;
      var vetado = !!(bloqueio && bloqueio.datas.indexOf(val) > -1);
      b.disabled = dia < INICIO || dia > FIM || vetado;
      if (vetado) b.title = bloqueio.nome + ': mínimo de ' + bloqueio.minimo + ' diárias';
      if (!b.disabled) {
        if (val === entrada || val === saida) b.classList.add('ponta');
        else if (entrada && saida && val > entrada && val < saida) b.classList.add('faixa');
        b.setAttribute('aria-label', d + ' de ' + MESES[data.getMonth()]);
      }
      grade.appendChild(b);
    }
    div.appendChild(grade);
    return div;
  }

  /* ---------- Seleção ---------- */
  cal.addEventListener('click', function (e) {
    var b = e.target.closest('[data-dia]');
    if (!b || b.disabled) return;
    var v = b.dataset.dia;
    if (!entrada || saida || v <= entrada) { entrada = v; saida = null; }
    else { saida = v; }
    desenhar(); atualizar();
  });
  $('[data-mes-ant]', cal).addEventListener('click', function () { paginaMes = Math.max(0, paginaMes - 1); desenhar(); });
  $('[data-mes-prox]', cal).addEventListener('click', function () { paginaMes++; desenhar(); });
  window.addEventListener('resize', desenhar);

  /* ---------- Preços ---------- */
  function numero(txt) {
    var n = parseFloat(String(txt).replace(/[^\d,.-]/g, '').replace(/\.(?=\d{3}\b)/g, '').replace(',', '.'));
    return isFinite(n) ? n : 0;
  }
  function preco(chave) {
    var el = document.querySelector('[data-preco="' + chave + '"]');
    return el ? numero(el.textContent) : 0;
  }
  function moeda(v) {
    return v.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL', minimumFractionDigits: 2 });
  }

  /* ---------- Hóspedes ---------- */
  function limitar() {
    var A = $('[name="adultos"]'), C = $('[name="criancas"]');
    var a = parseInt(A.value, 10) || 1, c = parseInt(C.value, 10) || 0;
    if (a + c > MAX_HOSPEDES) { c = Math.max(0, MAX_HOSPEDES - a); C.value = String(c); }
    $$('option', C).forEach(function (o) { o.disabled = (a + (parseInt(o.value, 10) || 0)) > MAX_HOSPEDES; });
    $$('option', A).forEach(function (o) { o.disabled = ((parseInt(o.value, 10) || 0) + c) > MAX_HOSPEDES; });
    return { a: a, c: c };
  }
  function textoHospedes(a, c, idades) {
    var t = a + (a === 1 ? ' adulto' : ' adultos');
    if (c > 0) {
      t += ' e ' + c + (c === 1 ? ' criança' : ' crianças');
      if (idades && idades.length) t += ' (' + idades.join(', ') + ')';
    }
    return t;
  }

  /* ---------- Idade das crianças ---------- */
  function rotuloIdade(v) {
    v = parseInt(v, 10);
    return v === 0 ? 'menos de 1 ano' : v + (v === 1 ? ' ano' : ' anos');
  }
  function montarIdades() {
    var caixa = $('[data-idades]');
    if (!caixa) return [];
    var grade = $('.idades', caixa);
    var c = parseInt($('[name="criancas"]').value, 10) || 0;
    caixa.hidden = c === 0;
    if (grade.children.length !== c) {
      var antigos = $$('[data-idade]', grade).map(function (s) { return s.value; });
      grade.innerHTML = '';
      for (var i = 0; i < c; i++) {
        var bloco = document.createElement('div');
        var lab = document.createElement('label');
        lab.setAttribute('for', 'idade' + i);
        lab.textContent = (i + 1) + 'ª criança';
        var sel = document.createElement('select');
        sel.id = 'idade' + i;
        sel.name = 'idade' + i;
        sel.setAttribute('data-idade', '');
        for (var j = 0; j <= 17; j++) {
          var op = document.createElement('option');
          op.value = j;
          op.textContent = rotuloIdade(j);
          sel.appendChild(op);
        }
        sel.value = antigos[i] !== undefined ? antigos[i] : '6';
        sel.addEventListener('change', atualizar);
        bloco.appendChild(lab); bloco.appendChild(sel); grade.appendChild(bloco);
      }
    }
    return $$('[data-idade]', grade).map(function (s) { return rotuloIdade(s.value); });
  }
  function idadesCruas() {
    return $$('[data-idade]').map(function (s) { return parseInt(s.value, 10); });
  }

  /* ---------- Resumo ---------- */
  var ROTULO_APTO = { standard: 'Standard', superior: 'Superior' };
  var ROTULO_REGIME = { cafe: 'café da manhã', pensao: 'pensão completa' };

  function linhaResumo(rotulo, valor) {
    var d = document.createElement('div');
    d.className = 'resumo-linha';
    var a = document.createElement('span'); a.textContent = rotulo;
    var b = document.createElement('span'); b.textContent = valor;
    d.appendChild(a); d.appendChild(b);
    return d;
  }

  function atualizar() {
    var g = limitar();
    var idades = montarIdades();
    var aptos = parseInt(($('[name="quartos"]') || {}).value, 10) || 1;
    var apto = ($('[name="apto"]') || {}).value || 'standard';
    var regime = ($('[name="regime"]') || {}).value || 'cafe';
    var taxa = preco('taxa');
    var T = window.Tarifario;
    /* crianças com menos de 5 anos não entram na conta */
    var pagam = T ? T.pagantes(g.a, idadesCruas()) : g.a + g.c;
    var naoPagam = (g.a + g.c) - pagam;

    var conta = T
      ? T.calcular(entrada, saida, apto, regime, pagam, aptos)
      : { noites: 0, blocos: [], total: 0, completo: false, semTarifa: [] };
    var n = conta.noites;
    var total = conta.total + (conta.completo ? taxa : 0);

    $('[data-res="periodo"]').textContent = (entrada && saida)
      ? br(entrada) + ' a ' + br(saida)
      : (entrada ? br(entrada) + ' — escolha a saída' : 'Escolha as datas');
    $('[data-res="noites"]').textContent = n ? n + (n === 1 ? ' noite' : ' noites') : '—';
    $('[data-res="hospedes"]').textContent = textoHospedes(g.a, g.c, idades)
      + (naoPagam > 0 ? ' · ' + pagam + (pagam === 1 ? ' paga' : ' pagam') : '');
    $('[data-res="quartos"]').textContent =
      aptos + (aptos === 1 ? ' quarto ' : ' quartos ') + ROTULO_APTO[apto] +
      ', ' + ROTULO_REGIME[regime];

    /* uma linha por temporada que a estadia atravessa */
    var caixa = $('[data-res="blocos"]');
    caixa.innerHTML = '';
    conta.blocos.forEach(function (b) {
      caixa.appendChild(linhaResumo(
        b.nome + ' · ' + b.noites + (b.noites === 1 ? ' noite' : ' noites'),
        moeda(b.valor * aptos)
      ));
    });

    var linhaTaxa = $('[data-res="linha-taxa"]');
    linhaTaxa.hidden = !(taxa > 0 && conta.completo);
    $('[data-res="taxa"]').textContent = moeda(taxa);
    $('[data-res="total"]').textContent = conta.completo ? moeda(total) : 'Sob consulta';

    var aviso = $('[data-res="aviso"]');
    if (!n) aviso.textContent = 'Escolha a chegada e a saída no calendário para ver o valor.';
    else if (conta.semTarifa.length) aviso.textContent =
      'Para ' + ROTULO_REGIME[regime] + ' em ' + conta.semTarifa.join(' e ') +
      ' não há tarifa publicada. Envie as datas e a recepção responde com o valor.';
    else if (!conta.completo) aviso.textContent =
      'Os valores da temporada ainda não estão publicados. Envie as datas e a recepção responde com o orçamento.';
    else aviso.textContent = 'Valor para ' + n + (n === 1 ? ' noite' : ' noites') +
      (aptos > 1 ? ' em ' + aptos + ' quartos' : '') +
      (taxa > 0 ? ', já com a taxa de reserva' : '') + '. A confirmação é feita pela recepção.';

    var btn = $('[data-res="enviar"]');
    btn.textContent = conta.completo ? 'Reservar pelo WhatsApp' : 'Consultar valores no WhatsApp';
    btn.onclick = function () {
      var L = ['Olá! Vim pelo site do Center Hotel e gostaria de reservar.', ''];
      L.push('• Chegada: ' + br(entrada));
      L.push('• Saída: ' + br(saida));
      if (n) L.push('• Noites: ' + n);
      L.push('• Hóspedes: ' + textoHospedes(g.a, g.c, idades));
      L.push('• Quartos: ' + aptos + ' ' + ROTULO_APTO[apto] + ', ' + ROTULO_REGIME[regime]);
      if (conta.completo) {
        L.push('');
        conta.blocos.forEach(function (b) {
          L.push('• ' + b.nome + ': ' + b.noites + (b.noites === 1 ? ' noite' : ' noites') +
                 ' — ' + moeda(b.valor * aptos));
        });
        if (taxa > 0) L.push('• Taxa de reserva: ' + moeda(taxa));
        L.push('');
        L.push('Valor estimado pelo site: ' + moeda(total));
        L.push('Podem confirmar, por favor?');
      } else {
        L.push('');
        L.push('Podem me passar os valores, por favor?');
      }
      window.open('https://wa.me/' + ZAP + '?text=' + encodeURIComponent(L.join('\n')), '_blank', 'noopener');
    };
  }

  /* ---------- Datas vindas da barra de reservas ---------- */
  (function () {
    var q = new URLSearchParams(location.search);
    var e = q.get('entrada'), s = q.get('saida');
    if (e && /^\d{4}-\d{2}-\d{2}$/.test(e) && doIso(e) >= INICIO && doIso(e) <= FIM) entrada = e;
    if (entrada && s && /^\d{4}-\d{2}-\d{2}$/.test(s) && s > entrada && doIso(s) <= FIM) saida = s;
    /* se a estadia não chega ao mínimo da data especial, empurra a saída */
    var T0 = window.Tarifario;
    if (entrada && saida && T0 && T0.minimoDeNoites) {
      var guarda = 0;
      while (noites(entrada, saida) < T0.minimoDeNoites(entrada, saida) && saida < ISO_FIM && guarda++ < 40) {
        saida = somaDiasIso(saida, 1);
      }
      if (noites(entrada, saida) < T0.minimoDeNoites(entrada, saida)) saida = null;
    }
    var a = $('[name="adultos"]'), c = $('[name="criancas"]'), ap = $('[name="quartos"]');
    /* avisa o contador (e quem mais ouvir) que o valor mudou */
    function porValor(campo, v) {
      if (!campo || !v) return;
      campo.value = v;
      campo.dispatchEvent(new Event('change', { bubbles: true }));
    }
    porValor(a, q.get('adultos'));
    porValor(c, q.get('criancas'));
    porValor(ap, q.get('quartos'));
    if (entrada) {
      var m = doIso(entrada);
      mesesTemporada.forEach(function (mm, i) {
        if (mm.getFullYear() === m.getFullYear() && mm.getMonth() === m.getMonth()) paginaMes = i;
      });
    }
  })();

  $$('[name="adultos"],[name="criancas"],[name="quartos"],[name="apto"],[name="regime"]').forEach(function (s) {
    s.addEventListener('change', atualizar);
  });
  $('[data-limpar]').addEventListener('click', function () {
    entrada = saida = null; desenhar(); atualizar();
  });

  // quando os preços chegam do Wix, recalcula
  document.addEventListener('precos:atualizados', atualizar);

  desenhar();
  atualizar();
})();
