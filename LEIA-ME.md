# Center Hotel — site novo

Site estático (HTML + CSS + JS puro, sem dependências) reconstruído no estilo do site da
Meliá, com a identidade do Center Hotel: logo recolorida para o **azul do cartão** e o
motivo das **ondas do cartão** aplicado nos cantos das páginas.

## Como abrir

Basta abrir `index.html` no navegador. Para testar com um servidor local:

```powershell
python -m http.server 8787
```

E acessar `http://localhost:8787`.

## Estrutura

```
index.html          Home: hero, barra de reservas, o hotel, acomodações,
                    estrutura, restaurante, localização, galeria, CTA
acomodacoes.html    Quartos (casal, família, grupos)
estrutura.html      Piscinas, jogos, cinema, recreação, localização
restaurante.html    Restaurante, buffet, bar, grupos
contato.html        Formulário, telefones, e-mail e mapa
assets/css/style.css
assets/js/main.js
assets/img/         Fotos do hotel + logos + ondas.svg
.claude/launch.json Config do servidor local de preview
```

## Identidade visual

As seções se alternam em **três tons**: branco, o azul-névoa `--azul-suave` e o
azul-marinho `--navy`. O azul-névoa foi escolhido claro o bastante para o texto
cinza manter contraste AA sobre ele (4,7:1) e escuro o bastante para não se
confundir com o branco.

| Token | Cor | Onde veio |
|---|---|---|
| `--azul` | `#1F6AD4` | azul das ondas do cartão — substitui o laranja da logo |
| `--navy` | `#0E2A52` | fundo de seções escuras e rodapé |
| `--azul-claro` | `#7E9BEF` | onda periwinkle do cartão |
| `--gelo` | `#BCDCE6` | onda azul-gelo do cartão |
| `--menta` | `#8FD0AE` | onda verde do cartão |
| `--roxo` | `#7244C0` | fundo roxo do cartão (uso pontual) |
| `--azul-suave` | `#D6E7EF` | 3º tom das seções e do hero, tirado da onda gelo do cartão |
| `--azul-suave-2` | `#B3D0E0` | um tom abaixo: etiquetas e fundo das fotos |

Todas as cores ficam em `:root`, no topo de `assets/css/style.css`.

### Arquivos da marca

| Arquivo | Uso |
|---|---|
| `logo-h-azul.png` | logo horizontal azul — cabeçalho |
| `logo-h-branco.png` | logo horizontal branca — fundos escuros |
| `logo-azul.png` | logo empilhada azul — impressos, redes |
| `logo-branco.png` | logo empilhada branca — rodapé |
| `marca-azul.png` / `marca-branco.png` | só o símbolo (sol + ondas) — favicon, avatar |
| `ondas-logo.svg` | ondas da logo, na vertical (faixas laterais) |
| `ondas-logo-h.svg` | as mesmas ondas na horizontal (divisor do rodapé) |
| `ondas-logo-azul.svg` | a versão horizontal em azul, para fundos claros |

**Como as ondas estão distribuídas:**

- **Faixa vertical no canto direito** (`<div class="ondas-canto">`, ou `ondas-borda`
  no hero da home) nas seções azuis e nos heros das páginas internas — **menos na
  última seção de cada página**, que fica só com a onda horizontal. É um
  traço só por seção, que acompanha a altura — o filete branco não deforma porque o
  SVG usa `vector-effect="non-scaling-stroke"`.
- **Divisor horizontal** (`<div class="divisor">`) apenas na última seção, separando
  o conteúdo do rodapé. As fitas têm folga nas duas bordas, então a onda não aparece
  cortada. A seção que encosta nele leva a classe `secao--fim`, que reduz o espaço
  embaixo para a onda subir.

Para mudar a espessura da faixa lateral, mexa em `--ondas-w`; para a altura do
divisor, em `.divisor`.

A logo foi recolorida a partir do arquivo original, preservando o traço e a tipografia —
só a cor mudou (vermelho/laranja → azul do cartão), com fundo transparente.

## Dados de contato

O hotel atende **só pelo WhatsApp (51) 99373-1024** — os telefones fixos saíram do site
inteiro. O número e as regras de reserva ficam num lugar só, no topo de
`assets/js/main.js`:

```js
var ZAP = '5551993731024';   // WhatsApp de reservas
var MAX_HOSPEDES = 6;        // máximo de pessoas por quarto
var FIM_TEMPORADA_DIA = 28;  // temporada até 28 de fevereiro
var FIM_TEMPORADA_MES = 1;   // 0 = janeiro, 1 = fevereiro
```

Mudando `FIM_TEMPORADA_*` ou `MAX_HOSPEDES` ali, o site todo acompanha.

## Formulários

Não há servidor por trás: os formulários montam a mensagem e abrem o **WhatsApp** com
tudo escrito, começando por "Olá! Vim pelo site do Center Hotel". Não há envio por e-mail.

**Regras já aplicadas em todos os formulários:**

- Chegada e saída limitadas à temporada — a chegada vai até **27/02** e a saída até
  **28/02**, para caber pelo menos uma diária. A virada de ano é automática.
- A saída é sempre depois da chegada.
- Hóspedes separados em **adultos** e **crianças**, somando no máximo **6 por
  quarto**. O botão de **+** trava sozinho quando o quarto enche.
- **Cada quarto tem a sua gente.** Na página de reservas, acrescentar um quarto
  acrescenta um bloco de adultos e crianças só dele — então dois quartos cabem
  12 pessoas, três cabem 18, e dá para dizer quem fica em cada um. O valor é
  calculado quarto a quarto e somado. Na página de contato, onde o pedido é
  mais solto, o teto de hóspedes só acompanha o número de quartos.
- **Check-in a partir das 14h, check-out até as 12h**, com antecipação ou
  extensão mediante valor adicional.
- Na página de contato, **nome e e-mail são obrigatórios**.

**Mensagens prontas:** na página de contato há botões ("Valor da diária",
"Disponibilidade", "Antecipar check-in", "Refeições", "Grupo ou excursão", "Itens do
quarto", "Estacionamento") que acrescentam a pergunta na caixa de mensagem. Logo
abaixo há uma **prévia ao vivo** do texto exato que vai para o WhatsApp. Para mudar,
editar ou acrescentar botões, basta mexer no `data-pronta="..."` em `contato.html`.

## O que falta confirmar antes de publicar

Estes pontos estão marcados com `<!-- NOTA AO HOTEL ... -->` no HTML:

1. **Nomes e capacidades dos quartos** (`acomodacoes.html`) — foram usados
   "Casal", "Família" e "Grupos"; ajuste para os nomes reais do hotel.
2. **Itens do quarto** (`acomodacoes.html`) — confirmar se há frigobar,
   ar-condicionado e Wi-Fi para incluir na lista.
3. **Horários de café da manhã, almoço e jantar** (`estrutura.html`).
4. **Sessões de cinema e período da equipe de recreação** (`estrutura.html`).
5. **Endereço**: o cartão traz "Rua Edith de Lourdes, 288" e o Google Maps registra
   "R. Edith Lurdes, 288". O site usa a grafia do cartão — vale conferir qual é a oficial.

## Preços

Os valores ficam na página `reservas.html`, no bloco **"Tabela completa de
diárias 2026/27"**, cada um dentro de um `<span data-preco="...">`. São as cinco
tabelas do tarifário impresso, transcritas como estão.

A chave de cada valor é `temporada-quarto-regime-pessoas`:

| Parte | Valores |
|---|---|
| temporada | `baixa`, `alta`, `reveillon`, `carnaval`, `planeta` |
| quarto | `standard`, `superior` |
| regime | `cafe`, `pensao` |
| pessoas | `1` a `5` |

Exemplo: `alta-superior-pensao-3` é a diária de alta temporada, quarto
superior, pensão completa, três pessoas no quarto. Mais a chave solta `taxa`,
para a taxa de reserva — em `0,00` ela não aparece no resumo.

Há **duas formas** de mudar esses valores:

**1. Direto no HTML.** Abrir `reservas.html`, achar a tabela e trocar o número
dentro do span. É o jeito mais simples e não depende de nada.

**2. Pelo CMS do Wix.** `assets/js/precos.js` lê uma coleção do Wix e preenche os
spans sozinho quando a página carrega, usando o SDK importado direto da CDN (sem
build). Para ligar:

1. No CMS do Wix, criar a coleção `Precos` com dois campos de texto, `chave` e
   `valor`. Uma linha por preço — `chave` igual à chave acima
   (`alta-superior-pensao-3`, `taxa`...), `valor` com o número (`800,00`).
   Nas permissões da coleção, deixar a **leitura** como "Qualquer um".
2. Em Configurações › Headless, criar um projeto OAuth e copiar o **Client ID**.
3. Colar o Client ID na constante `CLIENT_ID`, no topo de `assets/js/precos.js`.

A partir daí, mudar o preço no Wix muda o preço no site. Se o Wix não responder,
ou se o Client ID estiver vazio, o site continua usando os valores escritos no
HTML — nunca fica sem preço na tela.

## Como o valor é calculado

`assets/js/tarifario.js` faz a conta de dois jeitos. Em baixa e alta temporada
é **noite a noite**: olha em que temporada cada noite cai e cobra a diária
daquela temporada. Se a estadia pernoita numa **data especial** (réveillon,
carnaval ou Planeta), a estadia inteira passa a ser cobrada pela tabela daquela
data, que cobre um número de noites; o que passar disso entra na alta temporada.

As regras vieram do "LEMBRETE" do tarifário e das datas passadas pelo hotel, e
foram conferidas contra as 400 células das tabelas impressas, sem nenhuma
divergência:

- **Réveillon manda na estadia inteira.** O valor da tabela cobre 1 diária — a da
  virada; as outras noites entram pela alta temporada. A reserva tem **mínimo de
  3 diárias**: quem pedir 1 ou 2 noites paga 3.
- **Carnaval** cobra 3 noites na tarifa própria; as demais entram pela alta.
- **Planeta Atlântida** é um pacote fechado de 2 diárias (o valor da tabela já é
  das duas noites), com mínimo de 2.
- **Quarto sêxtuplo**: valor de 5 pessoas ÷ 5 × 6.
- **Réveillon com 1 pessoa** paga como 2. Isso não está escrito no tarifário, mas
  a linha de 1 pessoa é idêntica à de 2 em todas as colunas — saiu dos números.
- **Crianças com menos de 5 anos não pagam.** Entram na lotação do quarto,
  que continua em 6 pessoas, mas ficam fora da diária. De 5 anos em diante,
  contam como pessoa. O limite fica em `IDADE_QUE_PAGA`, em `tarifario.js`.

Quanto cada data especial cobre e qual é o mínimo dela fica em `PACOTES`, no topo
de `tarifario.js`:

```js
var PACOTES = {
  reveillon: { cobre: 1, minimo: 3, bloco: false },
  carnaval:  { cobre: 3, minimo: 1, bloco: false },
  planeta:   { cobre: 2, minimo: 2, bloco: true  },
};
```

`cobre` é quantas noites saem na tarifa própria, `minimo` as diárias mínimas da
reserva e `bloco` marca o valor que já é de pacote fechado, não de uma noite.

O calendário da página de reservas **bloqueia** as saídas que não chegam ao
mínimo: escolhida a chegada, os dias que dariam uma estadia curta demais ficam
desabilitados e aparece um aviso dizendo a partir de quando dá para sair. Quem
chega pela barra da home com datas curtas tem a saída empurrada até o mínimo.

### Contador de hóspedes

Adultos e crianças são escolhidos num contador de + e −, não num `<select>`. O
valor continua num `<input type="hidden">` com o mesmo `name`, então o resto do
site não mudou. O componente fica em `assets/js/main.js` (procure por
`data-contador`) e os limites vêm dos atributos do HTML: `data-min`, `data-max`,
`data-grupo` e `data-grupo-max` (o teto de 6 hóspedes, somando adultos e
crianças).

`ferramentas/tarifas.py` guarda os 100 valores e roda essa conferência. Se o
tarifário mudar, é só atualizar os números lá e rodar
`python ferramentas/tarifas.py` para conferir o modelo de novo.

### Datas das temporadas

As tabelas trazem os valores mas não trazem as datas. O calendário fica no topo
de `assets/js/tarifario.js`, em `CALENDARIO`, e está com as datas que o hotel
passou:

| Temporada | Noites |
|---|---|
| Réveillon | 31/12/2026 |
| Planeta Atlântida | 30 e 31/01/2027 |
| Carnaval | 06 a 10/02/2027 |
| Alta | 23/12/2026 a 28/02/2027 |
| Baixa | 30/10 a 22/12/2026 |

A ordem da lista importa: a primeira faixa que casar com a noite é a que vale, e
é por isso que as datas especiais vêm antes da alta. Na virada de temporada, é
só mudar o ano das cinco linhas.

Outro ponto em aberto: **meia pensão foi removida** do site, a pedido do hotel.
Como a tabela do Planeta só trazia café da manhã e meia pensão, esse período
ficou só com café da manhã — quem escolher pensão completa nessas datas vê
"Sob consulta" e é mandado falar com a recepção. Se existir um valor de pensão
completa para o Planeta, é só acrescentar na tabela com a chave
`planeta-standard-pensao-1` (e as demais).

## Cache dos arquivos

Os links do CSS e dos JS nas páginas levam `?v=` com a data da última alteração.
Ao mexer no `style.css` ou num `.js`, trocar esse número em todas as páginas faz
o navegador buscar a versão nova em vez da guardada em cache.

## Publicação

O site está no ar em **https://mangacomsal16.github.io/center-hotel/**,
publicado pelo GitHub Pages a partir do repositório
https://github.com/mangacomsal16/center-hotel (branch `main`, pasta raiz).

Para atualizar, é só mandar as mudanças para o `main`:

```powershell
git add -A; git commit -m "o que mudou"; git push
```

O Pages republica sozinho em um ou dois minutos.

### Apontar o domínio do hotel

Quando quiser usar `centerhotelrs.com.br` no lugar do endereço do github.io:

1. No repositório, em **Settings › Pages › Custom domain**, escreva o domínio.
2. No painel do registrador do domínio, criar os registros DNS:
   - `A` para `185.199.108.153`, `185.199.109.153`, `185.199.110.153` e `185.199.111.153`
   - `CNAME` de `www` para `mangacomsal16.github.io`
3. Marcar **Enforce HTTPS** depois que o GitHub validar o domínio.
4. Trocar as URLs absolutas das tags `og:` e `canonical` no `<head>` das seis
   páginas, que hoje apontam para o endereço do github.io.

### Outras hospedagens

Como é um site estático, também sobe em Netlify, Vercel ou Cloudflare Pages —
basta arrastar a pasta — ou em hospedagem tradicional por FTP.

As fotos vieram do site atual do hotel e foram redimensionadas para carregar rápido
(site inteiro: ~5 MB). Fotos novas, de preferência na horizontal e com boa luz,
melhoram muito o resultado — principalmente das duas piscinas, da fachada e dos quartos.
