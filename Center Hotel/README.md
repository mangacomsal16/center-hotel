# Center Hotel — site

Site institucional do **Center Hotel — O Gigante do Litoral**, em Imbé/RS.

🔗 **Endereço de teste:** https://mangacomsal16.github.io/center-hotel/
🔗 **Endereço definitivo:** https://www.centerhotelrs.com.br/ (ainda no site antigo — ver *Virar a chave* no LEIA-ME.md)

Site estático (HTML, CSS e JavaScript puros, sem dependências e sem build).
A documentação completa — identidade visual, como trocar os dados de contato,
como funcionam os formulários e o que ainda falta confirmar com o hotel — está
em [LEIA-ME.md](LEIA-ME.md).

## Páginas

| Arquivo | Conteúdo |
|---|---|
| `index.html` | Home: hero, barra de reservas, o hotel, acomodações, estrutura, restaurante, localização e galeria |
| `acomodacoes.html` | Apartamentos (casal, família, grupos) |
| `estrutura.html` | Piscinas, salão de jogos, cinema, recreação e localização |
| `restaurante.html` | Restaurante, buffet, café da manhã e bar |
| `galeria.html` | Galeria de fotos com lightbox |
| `contato.html` | Formulário que monta a mensagem pronta para o WhatsApp |

## Rodar localmente

```powershell
python -m http.server 8787
```

E abrir `http://localhost:8787`.
