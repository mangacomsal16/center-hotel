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
grupos.html         Caravanas, times e terceira idade
reservas.html       Calendário, hóspedes por quarto e cálculo do valor
contato.html        Formulário, telefones, e-mail e mapa
privacidade.html    Política de privacidade e cookies (LGPD)
404.html            Página de endereço não encontrado

robots.txt          O que os buscadores podem varrer
sitemap.xml         Lista das páginas para o Google
.nojekyll           Diz ao GitHub Pages para servir os arquivos como estão
.well-known/security.txt   Por onde avisar de uma falha de segurança

assets/css/style.css
assets/js/main.js        Menu, carrossel, contadores, aviso de privacidade
assets/js/tarifario.js   Tabela de preços e temporadas
assets/js/reservas.js    Página de reservas (calendário, quartos, resumo)
assets/js/precos.js      Ligação opcional com o Wix (ainda sem chave)
assets/img/              Fotos do hotel + logos + ondas.svg

FOTOS.md            Lista das fotos que faltam, para pedir ao hotel

ferramentas/        Scripts de manutenção, não vão para o ar
  comprimir-imagens.py   Reduz o peso das fotos e das logos
  versao.py              Troca o selo ?v= do CSS e do JS nas páginas
  sitemap.py             Regera o sitemap.xml
  pagina-404.py          Regera a 404.html
  pagina-privacidade.py  Regera a privacidade.html
  paginas-quartos.py     Monta as páginas quarto-*.html e os cartões
  precos-cards.py        Copia os preços da tabela para os cartões de quarto
  chaves-precos.py       Lista as 91 linhas de preço para importar no Wix
  tarifas.py             Confere a tabela de preços célula a célula
  tabela-precos.html     Tabela impressa do hotel, para conferência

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

1. **Falta o Superior Duplo?** No Standard existe o Duplo, no Superior não.
   Se existir, é só acrescentar uma linha em `QUARTOS`, no
   `ferramentas/paginas-quartos.py` — a tabela de preços já tem a linha de
   2 pessoas no Superior (R$ 280 na baixa, com café).
2. **Camas e tamanho de cada tipo** — só o Standard Duplo está confirmado
   (18 m², uma cama de casal), que veio da ficha do site antigo. Nos outros
   oito a ficha sai sem essas linhas, de propósito: não dá para adivinhar.
   Confirmando, basta preencher `tamanho` e `camas` em `QUARTOS`.
3. **As fotos de cada tipo** — as fotos foram distribuídas pelo que apareceu
   nelas (beliche, duas camas de solteiro, ar-condicionado na parede). O hotel
   mandou sem dizer de que quarto era cada uma, então vale conferir se cada
   foto está no tipo certo. A lista está em `QUARTOS`.
4. **Frigobar e Wi-Fi** (`acomodacoes.html`) — confirmar se entram na lista dos
   itens do quarto. O Wi-Fi tem placa no salão de jogos, mas não se sabe se
   pega nos quartos.
5. **Horários de café da manhã, almoço e jantar** (`estrutura.html`).
6. **Sessões de cinema e período da equipe de recreação** (`estrutura.html`).
7. **Fotos**: a lista do que falta fotografar está em `FOTOS.md`.
8. **Endereço**: o cartão traz "Rua Edith de Lourdes, 288" e o Google Maps
   registra "R. Edith Lurdes, 288". O site usa a grafia do cartão — vale
   conferir qual é a oficial.

## Os tipos de quarto

O hotel tem **nove tipos**, de duas a seis pessoas. A única diferença entre
**Standard** e **Superior** é a climatização: o Standard tem ventilador de teto,
o Superior tem ar-condicionado. Tudo o mais é igual — TV, banheiro privativo,
roupa de cama e banho, limpeza diária.

| Pessoas | Standard | Superior |
|---------|----------|----------|
| 2 | Standard Duplo | *(não existe na lista do hotel — confirmar)* |
| 3 | Standard Triplo | Superior Triplo |
| 4 | Standard Quádruplo | Superior Quádruplo |
| 5 | Standard Quíntuplo | Superior Quíntuplo |
| 6 | Standard Sêxtuplo | Superior Sêxtuplo |

Não existe quarto Single: quem viaja sozinho fica num Duplo pagando a tarifa
de 1 pessoa, que a tabela de `reservas.html` já traz.

### Tudo sai de um arquivo só

A lista `QUARTOS`, no começo de `ferramentas/paginas-quartos.py`, é a **única
fonte** sobre os tipos de quarto. Dela saem duas coisas:

- **`quarto-<tipo>.html`** — uma página por tipo, com galeria de fotos, valor,
  formulário de reserva e a ficha do apartamento (acomoda, tamanho, camas,
  o que tem no quarto, check-in e check-out, condições). Clicar na foto grande
  (ou na lupinha do canto) abre ela em tela cheia, com seta e Esc — é a mesma
  lupa da galeria da home, que agora recebe a lista de fotos de quem chama
  (`window.Lupa.abrir`, em `assets/js/main.js`).
- **a grade de cartões de `acomodacoes.html`**, entre os marcadores
  `<!-- CARTOES: inicio -->` e `<!-- CARTOES: fim -->`.

Por isso **não se edita cartão na mão**: a próxima rodação apaga. Mexeu na
lista, rode os dois:

```powershell
python ferramentas/paginas-quartos.py
```

```powershell
python ferramentas/sitemap.py
```

Acrescentar um tipo é acrescentar um `dict` em `QUARTOS` com `slug`, `nome`,
`apto` (standard ou superior), `pessoas` e a lista de `fotos`. `tamanho` e
`camas` são opcionais: sem eles, a ficha simplesmente não traz a linha.
As fotos precisam existir em `assets/img/` — o script para e avisa se faltar.

### O preço

O "a partir de" é o valor da **baixa temporada com café da manhã**, e sai da
tabela de `reservas.html`, a única fonte de preço do site. O gerador acima já
pega de lá. Para só atualizar os valores, sem refazer as páginas:

```powershell
python ferramentas/precos-cards.py
```

Para o quarto de 6 pessoas, que não tem linha na tabela, vale a regra do hotel:
valor de 5 dividido por 5 e multiplicado por 6.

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

**2. Pelo CMS do Wix.** `assets/js/precos.js` lê uma coleção do Wix e escreve
os valores na página quando ela carrega, usando o SDK direto da CDN (sem build).
É o caminho para quem não mexe em código: o hotel edita no painel do Wix e o
site acompanha.

Para ligar, uma vez só:

1. Gerar a lista de preços que o site tem hoje, pronta para importar:

   ```powershell
   python ferramentas/chaves-precos.py precos.csv
   ```

   São **91 linhas** (as 90 diárias das cinco tabelas, mais a `taxa`).
2. No CMS do Wix, criar a coleção `Precos` com dois campos de **texto**, `chave`
   e `valor`, e importar o `precos.csv`. Nas permissões da coleção, deixar a
   **leitura** como "Qualquer um" — senão o site não enxerga.
3. Em Configurações › Headless, criar um projeto OAuth e copiar o **Client ID**.
4. Colar o Client ID na constante `CLIENT_ID`, no topo de `assets/js/precos.js`.

A partir daí o dono do hotel muda o valor no Wix e pronto: a página de reservas
e os onze cartões de acomodações passam a mostrar e a **calcular** com o valor
novo, sem republicar o site e sem rodar nada. O `ferramentas/precos-cards.py` só
é necessário enquanto os preços estiverem escritos no HTML.

Se o Wix não responder, ou se o Client ID estiver vazio, o site usa os valores
escritos no HTML — nunca fica sem preço na tela.

### Como o preço chega até a conta

```
Wix (ou o HTML)  ->  <span data-preco="baixa-standard-cafe-3">
                     <b data-card-preco="baixa-standard-cafe-3">
                              |
                     tarifario.js lê o número que está escrito ali
                              |
                     resumo da reserva
```

Não existe valor em dinheiro escrito dentro do JavaScript. Por isso trocar o
número — no Wix ou no HTML — já muda a conta, e trocar só metade não acontece:
o resumo recalcula sozinho quando os preços chegam (`precos:atualizados`).

### Três coisas para saber antes de mexer em preço

**O formato do número não atrapalha mais.** `1.040,00`, `1040,00`, `1.040`,
`1040` e `1040.00` são todos lidos como mil e quarenta reais. A conta que lê
isso mora em um lugar só, `window.Moeda`, em `main.js` — não faça outra cópia
dela em outro arquivo.

**O quarto de 6 pessoas não tem linha.** O valor sai de *5 pessoas ÷ 5 × 6*,
tanto na tabela quanto nos cartões. Mexendo na linha de 5, o de 6 vai junto.
Se um dia o hotel definir um preço próprio para 6, aí precisa de linha nova na
tabela e de um ajuste em `MAX_PESSOAS_TABELA`, em `tarifario.js`.

**Réveillon com 1 pessoa cobra como 2.** Isso está no código porque, no
tarifário impresso, a linha de 1 pessoa do réveillon é idêntica à de 2. Se o
hotel passar a ter um valor de réveillon realmente mais barato para uma pessoa,
a tabela vai dizer uma coisa e o site vai cobrar a de duas — é o único lugar
onde mudar um preço dá resultado errado. A regra está em `calcular()`, em
`tarifario.js`.

E lembre: **data e regra não são preço.** Quais dias são alta temporada, o
réveillon cobrir até 5 diárias, o mínimo de 3 noites, o Planeta ser pacote de 2
— isso fica em `tarifario.js` e não vem do Wix.

## Como o valor é calculado

`assets/js/tarifario.js` faz a conta de dois jeitos. Em baixa e alta temporada
é **noite a noite**: olha em que temporada cada noite cai e cobra a diária
daquela temporada. Se a estadia pernoita numa **data especial** (réveillon,
carnaval ou Planeta), a estadia inteira passa a ser cobrada pela tabela daquela
data, que cobre um número de noites; o que passar disso entra na alta temporada.

As regras vieram do "LEMBRETE" do tarifário e das datas passadas pelo hotel, e
foram conferidas contra as 400 células das tabelas impressas, sem nenhuma
divergência:

- **Réveillon manda na estadia inteira**, cobrindo até **5 diárias**. Pegando uma
  noite da virada, a reserva toda sai na tarifa do réveillon: 3 noites = 3 diárias
  de réveillon, 5 noites = 5 diárias de réveillon. Passando de 5, as noites a mais
  entram pela alta temporada (6 noites = 5 de réveillon + 1 de alta). A reserva
  tem **mínimo de 3 diárias**: quem pedir 1 ou 2 noites paga 3.
- **Carnaval é a mesma coisa**, também até **5 diárias** e sem mínimo. Qualquer
  noite dentro do carnaval já joga a estadia inteira para a tabela do carnaval.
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
  reveillon: { cobre: 5, minimo: 3, bloco: false },
  carnaval:  { cobre: 5, minimo: 1, bloco: false },
  planeta:   { cobre: 2, minimo: 2, bloco: true  },
};
```

`cobre` é quantas noites saem na tarifa própria, `minimo` as diárias mínimas da
reserva e `bloco` marca o valor que já é de pacote fechado, não de uma noite.

O calendário da página de reservas **bloqueia** as saídas que não chegam ao
mínimo: escolhida a chegada, os dias que dariam uma estadia curta demais ficam
desabilitados e aparece um aviso dizendo a partir de quando dá para sair. Quem
chega pela barra da home com datas curtas tem a saída empurrada até o mínimo.

### Escolher o tipo de quarto na reserva

Em cima do resumo há um **Tipo de quarto** com os nove: Standard Duplo até
Superior Sêxtuplo. Ele e os contadores de hóspedes dizem a mesma coisa de dois
jeitos, e por isso andam juntos:

- **escolheu o tipo** → o quarto fica com a lotação dele (Quíntuplo → 5 pessoas)
  e o **+** trava aí;
- **mexeu nos contadores** → o nome do tipo acompanha (tirou uma pessoa de um
  Quíntuplo, virou Quádruplo).

Isso é de propósito: **a tabela do hotel cobra por número de pessoas, não pelo
nome do quarto**. Dizer "Quádruplo com 2 pessoas" seria mostrar um nome e cobrar
outro valor. Se um dia o hotel passar a cobrar pelo quarto e não pela pessoa,
isso aqui muda — é em `tipoSegueOsHospedes` e `encherAteALotacao`, em
`assets/js/reservas.js`.

O select guarda `"<categoria>-<lotação>"`, por exemplo `superior-4`, e o campo
escondido `apto` continua existindo com `standard` ou `superior`, que é o que a
conta usa.

Quem chega da página de um quarto chega com ele escolhido: o botão de lá manda
`reservas.html?quarto=superior-4&...`. Link antigo com `?apto=superior` ainda
funciona.

> **Ordem importa:** o tipo tem de ser aplicado **antes** do número de pessoas.
> O contador se redesenha cortando o valor no teto, então pedir 5 pessoas com o
> teto de Duplo ainda ligado devolve 2.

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
| Planeta Atlântida | 29 e 30/01/2027 |
| Carnaval | 05 a 10/02/2027 |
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

## Busca no Google

Cada página tem `<title>`, `meta name="description"`, `canonical` e as tags `og:`
(que montam a prévia quando alguém manda o link no WhatsApp). A descrição é o
texto que aparece embaixo do título no resultado de busca — vale reescrever se o
hotel mudar o que quer destacar.

- **`sitemap.xml`** lista as sete páginas públicas para o Google. Criando ou
  apagando página, rodar `python ferramentas/sitemap.py` para refazer a lista.
- **`robots.txt`** libera o site inteiro e fecha só a pasta `ferramentas/` e a
  página 404. É ele que aponta o endereço do sitemap.
- **`404.html`** é servida sozinha pelo GitHub Pages quando o endereço não existe.
  Ela leva `<base href>` com o endereço do site, porque pode aparecer em qualquer
  caminho — **trocando de domínio, trocar essa linha também**. Para refazer a
  página depois de mexer no cabeçalho ou no rodapé: `python ferramentas/pagina-404.py`.

## Segurança

O site é estático: não tem login, não tem painel de administração, não tem banco
de dados e não recebe nada de ninguém. Não existe cadastro de cliente para ser
vazado, e o formulário de contato só monta um texto e abre o WhatsApp no aparelho
do próprio visitante.

Em cima disso, o `<head>` das páginas traz uma **Content Security Policy**: uma
lista do que o navegador pode carregar (as letras do Google, o mapa do Google, os
scripts do próprio site). Tudo que não está na lista é bloqueado, o que barra
injeção de script. **Esse bloco é igual nas oito páginas** — incluindo um serviço
novo (um medidor, uma fonte nova, um chat), é preciso acrescentar o endereço dele
em todas, senão o navegador bloqueia e a página quebra em silêncio.

O que ainda depende de configuração fora do código:

- **Settings › Pages › Enforce HTTPS**, no repositório do GitHub, para o site nunca
  abrir sem criptografia. Marcar uma vez e esquecer.
- `X-Frame-Options`, `X-Content-Type-Options` e `Permissions-Policy` só funcionam
  como cabeçalho de servidor, e o GitHub Pages não deixa configurar cabeçalho.
  Mudando para Netlify ou Cloudflare Pages, dá para acrescentar — não é urgente
  num site sem login.
- A conta do GitHub que publica o site é a chave de tudo: **ligar a verificação em
  duas etapas** nela é a proteção que mais importa aqui.

## Privacidade e cookies

O site não grava cookie nenhum e não tem Google Analytics nem pixel de rede
social. A única coisa guardada é a resposta ao aviso de privacidade, no
`localStorage` do próprio aparelho, com o nome `ch-privacidade`.

O mapa do Google é o único terceiro que gravaria cookie, por isso ele **só carrega
depois que o visitante autoriza**: enquanto isso fica no lugar dele um aviso com
um botão para carregar e um link para abrir no Google Maps. O aviso aparece na
primeira visita e some depois da escolha; o botão "Rever minha escolha", no fim da
`privacidade.html`, apaga a resposta e faz o aviso voltar.

Entrando um serviço novo que grave cookie, ele precisa entrar na
`privacidade.html` e, se for de medição ou publicidade, passar a depender do mesmo
aviso. Para refazer a página depois de mexer no cabeçalho ou no rodapé:
`python ferramentas/pagina-privacidade.py`.

## Imagens

As fotos vieram do site atual do hotel. Para não pesar no celular, elas são
regravadas por `python ferramentas/comprimir-imagens.py`, que:

- regrava os JPEG na qualidade `QUALIDADE` (hoje 70) e em modo progressivo — a
  foto aparece inteira e vai ficando nítida, em vez de descer linha a linha;
- reduz a paleta de cores dos PNG das logos, mantendo a transparência;
- apaga os metadados (EXIF) de todas — além de ocupar espaço, foto de celular
  pode carregar a localização de onde foi tirada;
- nunca grava um arquivo maior do que o que já existia.

O site inteiro saiu de 5,5 MB para **4,3 MB**. Rodando com `--so-conferir`, ele
mostra o que faria sem gravar nada. Foto nova entra na pasta `assets/img/` e é só
rodar o script de novo — rodar duas vezes na mesma foto vai tirando qualidade,
então o jeito certo é guardar o original em outro lugar.

## Cache dos arquivos

Os links do CSS e do JS nas páginas levam `?v=202612091830`, o minuto da última
alteração. O navegador guarda o arquivo pelo endereço inteiro, então enquanto
esse número não muda ele continua servindo a cópia velha — o visitante vê o
site de ontem mesmo depois de publicar.

Depois de mexer em `assets/css/style.css` ou `assets/js/main.js`:

```powershell
python ferramentas/versao.py
```

Ele troca o selo nas dezessete páginas de uma vez. Se rodar duas vezes no mesmo
minuto, soma 1 ao número — senão a troca não valeria de nada.

As páginas geradas (404, privacidade e as de quarto) copiam o selo de
`grupos.html`, então **rode os geradores depois**:

```powershell
python ferramentas/paginas-quartos.py
```

```powershell
python ferramentas/pagina-404.py
```

```powershell
python ferramentas/pagina-privacidade.py
```

## Publicação

O site é publicado pelo GitHub Pages a partir do repositório
https://github.com/mangacomsal16/center-hotel (branch `main`, pasta raiz).

Hoje ele abre em **https://mangacomsal16.github.io/center-hotel/**, que é o
endereço de teste. O endereço definitivo é **https://www.centerhotelrs.com.br/**,
que ainda aponta para o site antigo — todos os endereços absolutos do código
(`canonical`, tags `og:`, `base href` da 404, `robots.txt`, `sitemap.xml`,
`security.txt` e a constante `SITE` dos scripts) **já apontam para ele**.

Para atualizar o site, é só mandar as mudanças para o `main`:

```powershell
git add -A; git commit -m "o que mudou"; git push
```

O Pages republica sozinho em um ou dois minutos.

### Virar a chave para centerhotelrs.com.br

A ordem importa. Fazendo fora de ordem, o site fica fora do ar no meio do
caminho.

1. **No registrador do domínio** (onde o `centerhotelrs.com.br` foi comprado),
   criar os registros DNS:
   - `A` de `centerhotelrs.com.br` para `185.199.108.153`, `185.199.109.153`,
     `185.199.110.153` e `185.199.111.153`
   - `CNAME` de `www` para `mangacomsal16.github.io`

   O DNS leva de alguns minutos a algumas horas para valer no mundo todo.
2. **Só depois**, criar na raiz do projeto um arquivo chamado `CNAME`, sem
   extensão, com uma única linha dentro:

   ```
   www.centerhotelrs.com.br
   ```

   e mandar para o `main`. É esse arquivo que diz ao GitHub Pages qual é o
   domínio. **Antes do passo 1 ele derruba o endereço de teste**, porque o
   github.io passa a redirecionar para um domínio que ainda não existe lá.
3. Na mesma leva, trocar em `ferramentas/pagina-404.py` a constante
   `CAMINHO = "/center-hotel/"` por `CAMINHO = "/"` e rodar
   `python ferramentas/pagina-404.py`.

   Essa constante é o `<base>` da página 404 — é ele que faz os links dela
   funcionarem, já que a 404 aparece em qualquer endereço errado que o
   visitante digitar. No GitHub Pages o site mora dentro de `/center-hotel/`;
   no domínio próprio ele mora na raiz. Esquecendo essa troca, **todos os
   links e o CSS da 404 quebram**. Ela não pode levar o domínio inteiro:
   a Content Security Policy das páginas traz `base-uri 'self'`, que bloqueia
   um `<base>` apontando para fora do servidor.
4. No repositório, em **Settings › Pages**, conferir que o domínio apareceu
   validado e marcar **Enforce HTTPS**. O certificado leva alguns minutos.
5. No painel do site antigo (Wix), desligar a publicação ou tirar o domínio de
   lá, para os dois não brigarem pelo mesmo endereço.
6. No **Google Search Console**, cadastrar o domínio e mandar o
   `https://www.centerhotelrs.com.br/sitemap.xml`. É o que faz o Google trocar
   o site antigo pelo novo nos resultados mais rápido.

Mudando o domínio para outro depois, trocar a constante `SITE` em
`ferramentas/sitemap.py` e `ferramentas/pagina-privacidade.py`, e o `CAMINHO`
de `ferramentas/pagina-404.py` (só o caminho dentro do servidor, nunca o
domínio). Rodar os três e procurar o endereço antigo no resto do projeto com
`grep -r centerhotelrs .`

### Outras hospedagens

Como é um site estático, também sobe em Netlify, Vercel ou Cloudflare Pages —
basta arrastar a pasta — ou em hospedagem tradicional por FTP.

Mudando de hospedagem, vale aproveitar para configurar os cabeçalhos de segurança
que o GitHub Pages não deixa (ver **Segurança**, acima).

Fotos novas, de preferência na horizontal e com boa luz, melhoram muito o
resultado — principalmente das duas piscinas, da fachada e dos quartos.
