/* =========================================================
   CENTER HOTEL — preços vindos do Wix
   ---------------------------------------------------------
   Deixa o hotel mudar o preço sem mexer em código. Este arquivo lê uma
   coleção do CMS do Wix e escreve os valores em dois lugares do site:

     • a tabela de diárias da página de reservas  → <span data-preco="...">
     • os cartões de quarto das acomodações       → <b data-card-preco="...">

   Quem faz a CONTA é o tarifario.js, e ele lê o número já escrito na
   página. Ou seja: mudou no Wix, mudou na tabela, e a conta sai com o
   valor novo — não existe preço escrito dentro do código.

   COMO LIGAR (uma vez só, no painel do Wix):

   1. No CMS, crie a coleção "Precos" com dois campos de texto:
          chave  ->  alta-superior-pensao-3
          valor  ->  1.010,00
      Em Permissões da coleção, deixe a LEITURA como "Qualquer um".

   2. Em Configurações › Headless, crie um projeto OAuth e copie o Client ID.

   3. Cole o Client ID em CLIENT_ID aqui embaixo.

   A CHAVE é temporada-quarto-regime-pessoas:
       temporada  baixa | alta | reveillon | carnaval | planeta
       quarto     standard | superior
       regime     cafe | pensao      (o Planeta só tem cafe)
       pessoas    1 a 5
   Mais a chave solta "taxa", da taxa de reserva. São 91 linhas no total —
   as mesmas da tabela impressa. Para listar todas de uma vez, rode
   ferramentas/chaves-precos.py, que cospe a lista pronta para colar no Wix.

   O QUE NÃO VEM DO WIX: as datas das temporadas e as regras (réveillon e
   carnaval cobrirem até 5 diárias, o mínimo de 3 noites, o Planeta ser
   pacote de 2). Isso é regra, não preço, e fica em tarifario.js.

   Quarto de 6 pessoas não tem linha: vale a regra do hotel, valor de 5
   dividido por 5 e multiplicado por 6. Este arquivo já faz essa conta.

   Com CLIENT_ID vazio — ou se o Wix não responder — o site usa os valores
   escritos no próprio HTML e nada quebra.
   ========================================================= */

const CLIENT_ID = '';            // <- cole aqui o Client ID do Wix Headless
const COLECAO   = 'Precos';      // id da coleção no CMS
const CAMPO_CHAVE = 'chave';     // campo que casa com o data-preco
const CAMPO_VALOR = 'valor';     // campo com o valor

const MAX_TABELA = 5;            // a tabela vai até 5 pessoas

/* o jeito de ler e escrever valor mora em main.js */
const M = () => window.Moeda;

/* Valor de uma chave. Não achando e sendo de 6 pessoas, aplica a regra do
   sêxtuplo em cima da linha de 5. */
function valorDe(mapa, chave) {
  if (mapa[chave] !== undefined && mapa[chave] !== null && mapa[chave] !== '') {
    return M().numero(mapa[chave]);
  }
  const m = /^(.*)-(\d+)$/.exec(chave);
  if (!m) return null;
  const pessoas = Number(m[2]);
  if (pessoas <= MAX_TABELA) return null;
  const base = mapa[`${m[1]}-${MAX_TABELA}`];
  if (base === undefined || base === null || base === '') return null;
  return M().numero(base) / MAX_TABELA * pessoas;
}

function aplicar(mapa) {
  if (!M()) return 0;
  let mudou = 0;

  // tabela de diárias: "1.040,00", com o R$ fora do span
  document.querySelectorAll('[data-preco]').forEach(el => {
    const v = valorDe(mapa, el.dataset.preco);
    if (v === null) return;
    el.textContent = M().texto(v);
    mudou++;
  });

  // cartões de quarto: "R$ 1.040", sem centavos
  document.querySelectorAll('[data-card-preco]').forEach(el => {
    const v = valorDe(mapa, el.dataset.cardPreco);
    if (v === null) return;
    el.textContent = M().reais(v);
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

/* deixa testar sem o Wix, pelo console do navegador:
       Precos.aplicar({ 'baixa-standard-cafe-1': '199,00' })            */
window.Precos = { aplicar, valorDe };

(async () => {
  try {
    const mapa = await buscarNoWix();
    if (mapa && Object.keys(mapa).length) {
      const n = aplicar(mapa);
      console.info(`[precos] ${n} valores vieram do Wix.`);
      return;
    }
  } catch (e) {
    console.info('[precos] não foi possível ler do Wix, usando os valores do HTML.', e && e.message);
  }
  // sem Wix: o HTML já traz os valores, só avisa quem calcula
  document.dispatchEvent(new CustomEvent('precos:atualizados'));
})();
