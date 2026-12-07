# Fotos que faltam no site

Esta lista nasceu de duas conferências no site pronto:

1. **O que o texto promete e não tem foto.** O site fala de sala de cinema,
   recreação, piscina coberta, tênis de mesa e dos 150 metros até a praia — e
   nenhuma dessas coisas tem foto própria hoje.
2. **O que está repetido.** Com 34 fotos para 7 páginas, algumas aparecem muitas
   vezes. A da piscina descoberta aparece **7 vezes**, a do quarto de casal **5**,
   a do salão de jogos **5**. Quem navega duas páginas percebe.

As fotos de hoje vieram do site antigo e são pequenas. Vale refazer tudo o que
der, de preferência no mesmo dia, com a mesma luz.

---

## Prioridade 1 — o site fala e não mostra

| # | Foto | Quantas | Onde entra | Por que |
|---|------|---------|------------|---------|
| 1 | **Sala de cinema** — a sala com as poltronas e a tela ligada | 2 | Estrutura, "Programa para os dias de chuva"; home | Hoje esse bloco é ilustrado com um salão vazio. É o maior diferencial do hotel para dia de chuva e não tem uma foto sequer. |
| 2 | **Piscina coberta** — do fundo, pegando a água e a cobertura | 3 | Estrutura, home, reservas | "Duas piscinas, uma delas coberta" aparece no site inteiro, mas quase sempre ilustrado com a piscina de fora. |
| 3 | **Recreação com as crianças** — gincana, brincadeira na área de lazer | 2 | Estrutura e home | O site promete equipe de recreação na temporada e não mostra nada. (Precisa de autorização dos pais — ver o rodapé desta lista.) |
| 4 | **Praia de Santa Terezinha** — a praia e, se der, a quadra do hotel até a areia | 2 | Home, Estrutura, Localização | "A 150 metros da praia" é o argumento mais repetido do site e nunca aparece. |
| 5 | **Mesa de tênis de mesa** | 1 | Estrutura, home | Tem foto da sinuca, não da mesa de tênis de mesa — e as duas são citadas juntas. |
| 6 | **Banheiro do quarto** — box, chuveiro, pia arrumada | 2 | Acomodações | "Banheiro privativo com chuveiro quente" está em todos os quartos e não tem foto. Hóspede de hotel de praia olha isso. |
| 7 | **Quarto com ar-condicionado** — enquadrando o aparelho | 2 | Acomodações, home | Agora que o site diz que há quartos com ar-condicionado, precisa provar. |
| 8 | **Fachada inteira, de frente, da calçada oposta** | 2 | Home, Contato, prévia do WhatsApp | A atual está cortada em quadrado e é pequena. É ela que aparece quando alguém manda o link do hotel no WhatsApp. |
| 9 | **Estacionamento** | 1 | Contato | Está nas perguntas prontas do formulário ("tem estacionamento para hóspedes?"). |

## Prioridade 2 — para parar de repetir

| # | Foto | Quantas | Substitui |
|---|------|---------|-----------|
| 10 | **Área das piscinas, outros ângulos** — de cima, do deck, com os guarda-sóis abertos | 4 | A foto da piscina usada 7 vezes |
| 11 | **Quartos diferentes** — casal, família (mostrando a cama de casal **e** as de solteiro no mesmo ambiente) e um quarto montado para grupo | 5 | A foto do quarto de casal usada 5 vezes; hoje o cartão "Grupos e excursões" é ilustrado com uma sala de estar |
| 12 | **Salão de jogos, outros ângulos** — o salão cheio, a sinuca em uso | 3 | A foto do salão usada 5 vezes |
| 13 | **Recepção** — o balcão com a equipe, o hall de entrada | 2 | A foto da recepção usada 4 vezes |
| 14 | **Restaurante no movimento** — salão com as mesas ocupadas, buffet sendo servido | 3 | Há fotos de comida, mas quase nenhuma de gente comendo |
| 15 | **Áreas de convivência** — as salas de estar, a área do jardim | 3 | As três fotos de salão/convivência rodam entre quatro páginas |

**Total: cerca de 40 fotos.** Dá para fazer em uma manhã e uma tarde.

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
