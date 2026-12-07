/* =========================================================
   CENTER HOTEL — motor de tarifas
   ---------------------------------------------------------
   Os VALORES ficam no HTML, em <span data-preco="...">, na
   tabela do fim da página de reservas. Este arquivo só tem o
   CALENDÁRIO das temporadas e as regras de cálculo.

   Chave de cada valor:  temporada-apto-regime-pessoas
     temporada : baixa | alta | reveillon | carnaval | planeta
     apto      : standard | superior
     regime    : cafe | meia | pensao
     pessoas   : 1 a 5   (6 pessoas sai da regra do sêxtuplo)

   REGRAS DO TARIFÁRIO (do "LEMBRETE" do hotel e das datas do hotel):
   1. Alta temporada: a diária multiplica pelo nº de noites.
   2. Réveillon (31/12): quem pernoita nessa data tem a estadia inteira na
      tabela de réveillon. Mínimo de 3 diárias. O valor impresso cobre a
      noite da virada; as demais entram na alta temporada.
   3. Carnaval: a tabela cobre 3 diárias; as demais entram na alta.
   4. Planeta Atlântida: pacote fechado de 2 diárias, mínimo de 2.
   5. Quarto sêxtuplo: valor de 5 pessoas ÷ 5 × 6.
   6. Criança com menos de 5 anos não paga diária.

   Tudo conferido célula a célula contra as tabelas impressas.
   ========================================================= */
(function (global) {
  'use strict';

  /* ---------------------------------------------------------
     CALENDÁRIO DAS TEMPORADAS
     As tabelas do tarifário trazem os valores, mas não as datas.
     Estas foram passadas pelo hotel. Cada faixa é em NOITES: "de" é a primeira
     noite, "ate" a última. A ordem importa: a primeira faixa que casar vale.
     --------------------------------------------------------- */
  var CALENDARIO = [
    { temporada: 'reveillon', de: '2026-12-31', ate: '2026-12-31' },
    { temporada: 'planeta',   de: '2027-01-29', ate: '2027-01-30' },
    { temporada: 'carnaval',  de: '2027-02-05', ate: '2027-02-10' },
    { temporada: 'alta',      de: '2026-12-23', ate: '2027-02-28' },
    { temporada: 'baixa',     de: '2026-10-30', ate: '2026-12-22' },
  ];

  var TEMPORADAS = {
    baixa:     { nome: 'Baixa temporada' },
    alta:      { nome: 'Alta temporada'  },
    reveillon: { nome: 'Réveillon'       },
    carnaval:  { nome: 'Carnaval'        },
    planeta:   { nome: 'Planeta'         },
  };

  /* ---------------------------------------------------------
     DATAS ESPECIAIS
     Quem pernoita numa dessas datas tem a ESTADIA INTEIRA cobrada por
     aquela tabela. Dentro dela:
       cobre  = quantas noites saem na tarifa própria; o que passar vai
                para a alta temporada
       minimo = diárias mínimas da reserva
       bloco  = o valor impresso já é do pacote fechado (não é por noite)

     Réveillon e Carnaval cobrem até 5 diárias: pegando uma noite da data,
     a reserva inteira sai naquela tarifa. Três noites no Réveillon = três
     diárias de Réveillon; seis noites = cinco de Réveillon mais uma de
     alta temporada. O Réveillon ainda exige 3 diárias no mínimo.
     --------------------------------------------------------- */
  var PACOTES = {
    reveillon: { cobre: 5, minimo: 3, bloco: false },
    carnaval:  { cobre: 5, minimo: 1, bloco: false },
    planeta:   { cobre: 2, minimo: 2, bloco: true  },
  };
  var ORDEM = ['reveillon', 'carnaval', 'planeta'];   // se a estadia pegar mais de uma

  var MAX_PESSOAS_TABELA = 5;   // acima disso vale a regra do sêxtuplo
  var IDADE_QUE_PAGA     = 5;   // criança com menos de 5 anos não paga

  /* ---------- auxiliares ---------- */
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function somaDias(v, n) { var d = new Date(v + 'T12:00:00'); d.setDate(d.getDate() + n); return iso(d); }

  /* a conta de ler valor escrito à mão mora em main.js (window.Moeda) */
  function numero(txt) {
    return window.Moeda ? window.Moeda.numero(txt) : 0;
  }
  function valorDaTabela(chave) {
    var el = document.querySelector('[data-preco="' + chave + '"]');
    return el ? numero(el.textContent) : 0;
  }

  /* ---------- temporada de cada noite ---------- */
  function temporadaDaNoite(dia) {
    for (var i = 0; i < CALENDARIO.length; i++) {
      var f = CALENDARIO[i];
      if (dia >= f.de && dia <= f.ate) return f.temporada;
    }
    return 'baixa';
  }

  /* ---------- valor da tabela ----------
     Para baixa, alta, réveillon e carnaval é a diária. Para o Planeta é o
     pacote fechado de 2 noites (PACOTES.planeta.bloco). */
  function diaria(temporada, apto, regime, pessoas) {
    var p = Math.min(MAX_PESSOAS_TABELA, Math.max(1, pessoas));
    var v = valorDaTabela(temporada + '-' + apto + '-' + regime + '-' + p);
    if (!v) return 0;
    if (pessoas > MAX_PESSOAS_TABELA) v = v / MAX_PESSOAS_TABELA * pessoas;  // regra 3
    return v;
  }

  /* qual data especial a estadia pega, se pegar alguma */
  function especialDaEstadia(entrada, saida) {
    var achada = null, d;
    for (d = entrada; d < saida; d = somaDias(d, 1)) {
      var t = temporadaDaNoite(d);
      if (!PACOTES[t]) continue;
      if (achada === null || ORDEM.indexOf(t) < ORDEM.indexOf(achada)) achada = t;
    }
    return achada;
  }

  /* mínimo de diárias da estadia (as datas especiais pedem mais) */
  function minimoDeNoites(entrada, saida) {
    var e = especialDaEstadia(entrada, saida);
    return e ? PACOTES[e].minimo : 1;
  }

  /* ---------- conta a estadia ---------- */
  function calcular(entrada, saida, apto, regime, pagantes, quartos) {
    quartos = quartos || 1;
    var fora = {}, blocos = [], total = 0, noites = 0, d;

    if (!entrada || !saida || saida <= entrada) {
      return { noites: 0, total: 0, blocos: [], completo: false, semTarifa: [] };
    }

    for (d = entrada; d < saida; d = somaDias(d, 1)) noites++;

    /* ---- as datas especiais mandam na estadia inteira ----
       Quem pernoita no réveillon, no carnaval ou no Planeta tem a estadia
       cobrada pela tabela daquela data. Cada uma cobre um número de noites
       (ver PACOTES); o que passar disso entra na alta temporada. O réveillon
       ainda tem mínimo de 3 diárias e mínimo de 2 pessoas — na tabela dele a
       linha de 1 pessoa é idêntica à de 2. */
    var especial = especialDaEstadia(entrada, saida);
    if (especial) {
      var cfg = PACOTES[especial];
      var p = (especial === 'reveillon') ? Math.max(2, pagantes) : pagantes;
      var vEsp = diaria(especial, apto, regime, p);
      var vAlta = diaria('alta', apto, regime, p);
      if (!vEsp || !vAlta) {
        return { noites: noites, blocos: [], total: 0, quartos: quartos,
                 especial: especial, minimo: cfg.minimo,
                 completo: false, semTarifa: [TEMPORADAS[especial].nome] };
      }
      var n = Math.max(noites, cfg.minimo);          // cobra o mínimo da data
      var nPropria = Math.min(n, cfg.cobre);
      var nAlta = n - nPropria;
      var valorPropria = cfg.bloco ? vEsp : nPropria * vEsp;
      blocos.push({ temporada: especial, nome: TEMPORADAS[especial].nome,
                    noites: nPropria, valor: valorPropria,
                    diaria: cfg.bloco ? valorPropria / nPropria : vEsp });
      if (nAlta > 0) blocos.push({ temporada: 'alta', nome: TEMPORADAS.alta.nome,
                                   noites: nAlta, diaria: vAlta, valor: nAlta * vAlta });
      total = valorPropria + nAlta * vAlta;
      return { noites: noites, noitesCobradas: n, especial: especial, minimo: cfg.minimo,
               blocos: blocos, total: total * quartos,
               quartos: quartos, completo: true, semTarifa: [] };
    }

    noites = 0;
    for (d = entrada; d < saida; d = somaDias(d, 1)) {
      var t = temporadaDaNoite(d);
      var v = diaria(t, apto, regime, pagantes);
      noites++;
      if (!v) { fora[t] = true; continue; }
      total += v;
      var ultimo = blocos[blocos.length - 1];
      if (ultimo && ultimo.temporada === t) { ultimo.noites++; ultimo.valor += v; }
      else blocos.push({ temporada: t, nome: TEMPORADAS[t].nome, noites: 1, diaria: v, valor: v });
    }
    var semTarifa = Object.keys(fora);
    return {
      noites: noites,
      noitesCobradas: noites,
      especial: null,
      minimo: 1,
      blocos: blocos,
      total: total * quartos,
      quartos: quartos,
      completo: semTarifa.length === 0 && total > 0,
      semTarifa: semTarifa.map(function (t) { return TEMPORADAS[t].nome; }),
    };
  }

  /* ---------- vários quartos, cada um com a sua gente ----------
     Recebe uma lista com o número de pagantes de cada quarto e soma. Como
     as datas, o tipo de quarto e o regime são os mesmos para todos, os
     blocos de temporada saem iguais — só o valor muda. */
  function calcularVarios(entrada, saida, apto, regime, pagantesPorQuarto) {
    var lista = (pagantesPorQuarto && pagantesPorQuarto.length) ? pagantesPorQuarto : [0];
    var base = null, total = 0, blocos = [], fora = {}, completo = true;
    lista.forEach(function (p) {
      var r = calcular(entrada, saida, apto, regime, p, 1);
      if (!base) {
        base = r;
        blocos = r.blocos.map(function (b) {
          return { temporada: b.temporada, nome: b.nome, noites: b.noites, valor: b.valor };
        });
      } else {
        r.blocos.forEach(function (b, i) { if (blocos[i]) blocos[i].valor += b.valor; });
      }
      total += r.total;
      if (!r.completo) completo = false;
      (r.semTarifa || []).forEach(function (n) { fora[n] = true; });
    });
    return {
      noites: base.noites,
      noitesCobradas: base.noitesCobradas,
      especial: base.especial,
      minimo: base.minimo,
      blocos: blocos,
      total: total,
      quartos: lista.length,
      completo: completo,
      semTarifa: Object.keys(fora),
    };
  }

  /* quantas pessoas entram na conta: adultos + crianças de 5 anos ou mais */
  function pagantes(adultos, idades) {
    var n = adultos || 0;
    (idades || []).forEach(function (i) { if (parseInt(i, 10) >= IDADE_QUE_PAGA) n++; });
    return n;
  }

  global.Tarifario = {
    calcular: calcular,
    calcularVarios: calcularVarios,
    pagantes: pagantes,
    idadeQuePaga: IDADE_QUE_PAGA,
    diaria: diaria,
    temporadaDaNoite: temporadaDaNoite,
    especialDaEstadia: especialDaEstadia,
    minimoDeNoites: minimoDeNoites,
    pacotes: PACOTES,
    nomeTemporada: function (t) { return (TEMPORADAS[t] || {}).nome || t; },
    calendario: CALENDARIO,
  };
})(window);
