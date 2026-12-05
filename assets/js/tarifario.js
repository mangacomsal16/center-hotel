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

   REGRAS DO TARIFÁRIO (do "LEMBRETE" do hotel):
   1. Mais de 5 diárias na alta: multiplicar a diária pelo nº de dias.
   2. Mais de 5 diárias no réveillon: valor de 5 diárias + as que faltam
      pela tabela de alta. Ou seja, a diária de réveillon vale só a noite
      da virada; as demais são alta.
   3. Apartamento sêxtuplo: valor de 5 pessoas ÷ 5 × 6.

   O carnaval segue a mesma lógica do réveillon, com 3 noites próprias:
   conferido célula a célula contra a tabela impressa.
   ========================================================= */
(function (global) {
  'use strict';

  /* ---------------------------------------------------------
     CALENDÁRIO DAS TEMPORADAS   <<< CONFERIR COM O HOTEL >>>
     As tabelas do tarifário trazem os valores, mas não as datas.
     As faixas abaixo são uma estimativa e precisam ser confirmadas.
     Cada faixa é em NOITES: "de" é a primeira noite, "ate" a última.
     A ordem importa: a primeira faixa que casar é a que vale.
     O que não cair em nenhuma faixa é baixa temporada.
     --------------------------------------------------------- */
  var CALENDARIO = [
    { temporada: 'reveillon', de: '2026-12-31', ate: '2026-12-31' }, // 1 noite  — CONFERIR
    { temporada: 'planeta',   de: '2027-01-29', ate: '2027-01-30' }, // 2 noites — CONFERIR
    { temporada: 'carnaval',  de: '2027-02-06', ate: '2027-02-08' }, // 3 noites — CONFERIR
    { temporada: 'alta',      de: '2026-12-19', ate: '2027-02-28' }, //           CONFERIR
  ];

  /* quantas noites o valor impresso na tabela cobre */
  var TEMPORADAS = {
    baixa:     { nome: 'Baixa temporada', noitesDoValor: 1 },
    alta:      { nome: 'Alta temporada',  noitesDoValor: 1 },
    reveillon: { nome: 'Réveillon',       noitesDoValor: 1 },
    carnaval:  { nome: 'Carnaval',        noitesDoValor: 1 },
    planeta:   { nome: 'Planeta',         noitesDoValor: 2 },
  };

  var MAX_PESSOAS_TABELA = 5;   // acima disso vale a regra do sêxtuplo

  /* ---------- auxiliares ---------- */
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function iso(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function somaDias(v, n) { var d = new Date(v + 'T12:00:00'); d.setDate(d.getDate() + n); return iso(d); }

  function numero(txt) {
    var s = String(txt).replace(/[^\d.,-]/g, '');
    if (s.indexOf(',') > -1) s = s.replace(/\./g, '').replace(',', '.');
    var n = parseFloat(s);
    return isFinite(n) ? n : 0;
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

  /* ---------- diária de uma noite ---------- */
  function diaria(temporada, apto, regime, pessoas) {
    var p = Math.min(MAX_PESSOAS_TABELA, Math.max(1, pessoas));
    var v = valorDaTabela(temporada + '-' + apto + '-' + regime + '-' + p);
    if (!v) return 0;
    if (pessoas > MAX_PESSOAS_TABELA) v = v / MAX_PESSOAS_TABELA * pessoas;  // regra 3
    return v / TEMPORADAS[temporada].noitesDoValor;
  }

  /* ---------- conta a estadia noite a noite ---------- */
  function calcular(entrada, saida, apto, regime, pessoas, apartamentos) {
    apartamentos = apartamentos || 1;
    var fora = {}, blocos = [], total = 0, noites = 0, d;

    if (!entrada || !saida || saida <= entrada) {
      return { noites: 0, total: 0, blocos: [], completo: false, semTarifa: [] };
    }
    /* Mínimo de 2 pessoas quando a estadia pega a virada do ano: na tabela de
       réveillon a linha de 1 pessoa é idêntica à de 2, inclusive nas diárias
       extras. Conferido contra as 400 células das tabelas impressas. */
    if (pessoas < 2) {
      for (d = entrada; d < saida; d = somaDias(d, 1)) {
        if (temporadaDaNoite(d) === 'reveillon') { pessoas = 2; break; }
      }
    }
    for (d = entrada; d < saida; d = somaDias(d, 1)) {
      var t = temporadaDaNoite(d);
      var v = diaria(t, apto, regime, pessoas);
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
      blocos: blocos,
      total: total * apartamentos,
      apartamentos: apartamentos,
      completo: semTarifa.length === 0 && total > 0,
      semTarifa: semTarifa.map(function (t) { return TEMPORADAS[t].nome; }),
    };
  }

  global.Tarifario = {
    calcular: calcular,
    diaria: diaria,
    temporadaDaNoite: temporadaDaNoite,
    nomeTemporada: function (t) { return (TEMPORADAS[t] || {}).nome || t; },
    calendario: CALENDARIO,
  };
})(window);
