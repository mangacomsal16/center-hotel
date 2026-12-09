# Fotos do site

## Já chegaram (7 de dezembro de 2026)

Dezesseis fotos novas entraram no site e resolveram boa parte da lista anterior:

| Foto | Onde está |
|------|-----------|
| `piscina-coberta.jpg` | Home (mosaico e galeria), Estrutura, Grupos |
| `salao-jogos.jpg` | Estrutura, Grupos, home |
| `brinquedoteca.jpg` | Estrutura, home |
| `pula-pula.jpg` | Faixa do cinema e da recreação, galeria |
| `banheiro.jpg` | Galeria da home |
| `fachada.jpg` | Home e prévia do WhatsApp |
| `quarto-casal-solteiro.jpg` | Capa do Standard Triplo, home |
| `quarto-familia.jpg` | Capa de Acomodações, cartões, home |
| `quarto-solteiros.jpg` | Capa do Standard Sêxtuplo |
| `cama-detalhe.jpg` | Galeria do Standard Duplo e do Superior Triplo |
| `sala-convivencia.jpg` | Acomodações, Grupos, home |
| `recepcao-balcao.jpg` | Galeria da home |
| `salgados.jpg`, `bolo.jpg`, `sobremesas.jpg`, `buffet-saladas.jpg` | Restaurante e galeria |

A repetição caiu bastante: a foto mais usada passou de **7 vezes para 5**, e as
36 fotos da galeria da home agora têm cada uma a sua legenda.

## Já chegaram (9 de dezembro de 2026)

Mais oito fotos de quarto. Com elas, **cada um dos nove tipos tem uma capa
diferente** no cartão — não há mais foto repetida na página de Acomodações.

| Foto | Onde está |
|------|-----------|
| `quarto-superior-ac.jpg` | Capa do Superior Triplo, galeria dos outros Superior |
| `ar-condicionado.jpg` | Galeria de todos os quartos Superior |
| `quarto-beliche-casal.jpg` | Capa do Standard Quádruplo |
| `quarto-beliche.jpg` | Galeria do Quádruplo e do Sêxtuplo |
| `quarto-duas-solteiro.jpg` | Capa do Superior Quádruplo |
| `quarto-tres-solteiro.jpg` | Capa do Superior Quíntuplo |
| `quarto-casal-enxoval.jpg` | Galeria do Standard Duplo |
| `quarto-casal-solteiro-janela.jpg` | Galeria do Triplo e do Sêxtuplo |

**Importante:** as fotos vieram sem dizer de que tipo de quarto era cada uma.
Elas foram distribuídas pelo que aparece nelas — beliche, duas camas de
solteiro, ar-condicionado na parede. Vale o hotel conferir se cada foto caiu no
tipo certo; a lista está em `QUARTOS`, no `ferramentas/paginas-quartos.py`.

---

## Ainda falta

### Prioridade 1 — o site fala e não mostra

| # | Foto | Quantas | Por que |
|---|------|---------|---------|
| 1 | **Sala de cinema** — a sala com as poltronas e a tela ligada | 2 | O bloco "Programa para os dias de chuva" promete sessões de cinema e hoje é ilustrado com o pula-pula. É o maior diferencial do hotel para dia de chuva. |
| 2 | **Recreação com as crianças** — gincana, brincadeira na área de lazer | 2 | O site promete equipe de recreação na temporada e não mostra ninguém. (Precisa de autorização dos pais — ver o fim desta página.) |
| 3 | **Praia de Santa Terezinha** — a praia e, se der, a quadra do hotel até a areia | 2 | "A 150 metros da praia" é o argumento mais repetido do site e nunca aparece. |
| 4 | **Mesa de tênis de mesa, em uso** | 1 | Aparece ao fundo na foto do salão, nunca sozinha. |
| 5 | **Mais um quarto Superior** — outro ambiente, com o ar-condicionado no enquadramento | 2 | Chegou uma foto de Superior (`quarto-superior-ac.jpg`) e um detalhe do aparelho. São as únicas: hoje as quatro páginas de Superior dividem as mesmas duas fotos. |
| 6 | **Estacionamento** | 1 | Está nas perguntas prontas do formulário de contato. |

### Prioridade 2 — fotos de verdade de cada tipo

A capa de cada um dos nove tipos já é diferente, mas as galerias ainda se
cruzam: os quatro tipos Superior dividem as mesmas duas fotos, e nenhuma foto
foi tirada sabendo de que tipo era o quarto.

O ideal é **três fotos de cada tipo** — o ambiente inteiro, as camas e o
banheiro — em pé (vertical), com a cama feita, anotando o tipo de cada uma:

Standard Duplo · Standard Triplo · Superior Triplo · Standard Quádruplo ·
Superior Quádruplo · Standard Quíntuplo · Superior Quíntuplo ·
Standard Sêxtuplo · Superior Sêxtuplo

Fotografando um Superior, deixe o ar-condicionado no enquadramento — é o que
separa ele do Standard.

### Prioridade 3 — para arejar o resto

| # | Foto | Quantas |
|---|------|---------|
| 7 | **Área das piscinas, outros ângulos** — do deck, com os guarda-sóis abertos | 3 |
| 8 | **Restaurante no movimento** — salão com as mesas ocupadas, buffet sendo servido | 3 |
| 9 | **Recepção com a equipe no balcão** | 1 |

---

## Como mandar

- **Arquivo original do celular**, sem passar por WhatsApp — o WhatsApp corta a
  qualidade pela metade. Manda por e-mail, Google Drive ou pendrive.
- **Mínimo de 1600 pixels** no lado maior. Celular recente já entrega isso.
- **Deitada (horizontal)** para piscinas, salões, restaurante, fachada e praia.
  **Em pé (vertical)** para quartos, banheiro, detalhes de comida e bar — são os
  cartões do site, que são mais altos do que largos.
- **Luz do dia**, cortina aberta, luz do ambiente acesa. Fim de manhã ou meio da
  tarde é o melhor horário para a área externa.
- **Ambiente arrumado**: cama feita, toalha dobrada, nada de material de limpeza,
  lixeira ou fio à mostra no enquadramento.
- **Duas ou três de cada**, de ângulos diferentes. Sobra é melhor que falta.
- **Pessoas nas fotos**: hotel cheio vende muito mais que hotel vazio, mas foto de
  hóspede — principalmente criança — só vai para o site com autorização por
  escrito de quem aparece ou dos pais. Sem autorização, fotografa de costas, de
  longe ou só as mãos.

Chegando as fotos, é só colocar na pasta `assets/img/` e rodar:

```powershell
python ferramentas/comprimir-imagens.py
```

O script deixa cada foto leve para o celular sem mudar o tamanho em pixels.
Guarde os originais em outro lugar antes — rodar duas vezes na mesma foto vai
tirando qualidade.
