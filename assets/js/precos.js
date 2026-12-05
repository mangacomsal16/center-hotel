/* =========================================================
   CENTER HOTEL — preços vindos do Wix
   ---------------------------------------------------------
   Preenche todos os <span data-preco="..."> da página com os
   valores de uma coleção do Wix (CMS). Sem build: o SDK vem
   direto da CDN como módulo.

   COMO LIGAR (feito uma vez, no painel do Wix):

   1. No CMS, crie a coleção "Precos" com dois campos de texto:
        chave   -> diaria-2, diaria-3, ... diaria-6, taxa
        valor   -> 320,00
      Em Permissões da coleção, deixe a LEITURA como "Qualquer um".

   2. Em Configurações › Headless, crie um projeto OAuth e copie
      o Client ID.

   3. Cole o Client ID em CLIENT_ID aqui embaixo e pronto: a partir
      daí, mudar o preço no Wix muda o preço no site, sem mexer no código.

   Enquanto CLIENT_ID estiver vazio — ou se o Wix não responder —
   o site simplesmente usa os valores escritos no próprio HTML.
   ========================================================= */

const CLIENT_ID = '';            // <- cole aqui o Client ID do Wix Headless
const COLECAO   = 'Precos';      // id da coleção no CMS
const CAMPO_CHAVE = 'chave';     // campo que casa com o data-preco
const CAMPO_VALOR = 'valor';     // campo com o valor

function aplicar(mapa) {
  let mudou = 0;
  document.querySelectorAll('[data-preco]').forEach(el => {
    const v = mapa[el.dataset.preco];
    if (v === undefined || v === null || v === '') return;
    el.textContent = typeof v === 'number'
      ? v.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 })
      : String(v);
    mudou++;
  });
  if (mudou) document.dispatchEvent(new CustomEvent('precos:atualizados'));
  return mudou;
}

async function buscarNoWix() {
  if (!CLIENT_ID) return null;
  const [{ createClient, OAuthStrategy }, { items }] = await Promise.all([
    import('https://esm.sh/@wix/sdk@1'),
    import('https://esm.sh/@wix/data@1'),
  ]);
  const wix = createClient({ modules: { items }, auth: OAuthStrategy({ clientId: CLIENT_ID }) });

  // o nome do método mudou entre versões do SDK; tenta os dois
  const consulta = wix.items.queryDataItems
    ? wix.items.queryDataItems({ dataCollectionId: COLECAO })
    : wix.items.query(COLECAO);
  const r = await consulta.find();

  const mapa = {};
  (r.items || []).forEach(linha => {
    const d = linha.data || linha;
    if (d[CAMPO_CHAVE]) mapa[d[CAMPO_CHAVE]] = d[CAMPO_VALOR];
  });
  return mapa;
}

(async () => {
  try {
    const mapa = await buscarNoWix();
    if (mapa && Object.keys(mapa).length) {
      aplicar(mapa);
      return;
    }
  } catch (e) {
    console.info('[precos] não foi possível ler do Wix, usando os valores do HTML.', e && e.message);
  }
  // sem Wix: o HTML já traz os valores, só avisa quem calcula
  document.dispatchEvent(new CustomEvent('precos:atualizados'));
})();
