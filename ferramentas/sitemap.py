# -*- coding: utf-8 -*-
"""Gera o sitemap.xml a partir das paginas que existem na pasta."""
import io, os, glob, time

base = r"C:\Users\otavi\OneDrive\Desktop\Center Hotel"
SITE = "https://mangacomsal16.github.io/center-hotel/"

# prioridade e frequencia de cada pagina; o que nao estiver aqui fica de fora
paginas = [
    ("index.html",       "1.0", "weekly"),
    ("reservas.html",    "0.9", "weekly"),
    ("acomodacoes.html", "0.8", "monthly"),
    ("estrutura.html",   "0.8", "monthly"),
    ("grupos.html",      "0.7", "monthly"),
    ("contato.html",     "0.7", "monthly"),
    ("privacidade.html", "0.2", "yearly"),
]

hoje = time.strftime("%Y-%m-%d")
linhas = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<!-- Mapa do site do Center Hotel. Gerado por ferramentas/sitemap.py. -->',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']

for nome, prio, freq in paginas:
    caminho = os.path.join(base, nome)
    if not os.path.exists(caminho):
        continue
    data = time.strftime("%Y-%m-%d", time.localtime(os.path.getmtime(caminho)))
    endereco = SITE if nome == "index.html" else SITE + nome
    linhas += ["  <url>",
               "    <loc>" + endereco + "</loc>",
               "    <lastmod>" + data + "</lastmod>",
               "    <changefreq>" + freq + "</changefreq>",
               "    <priority>" + prio + "</priority>",
               "  </url>"]

linhas.append("</urlset>")
io.open(os.path.join(base, "sitemap.xml"), "w", encoding="utf-8", newline="\n").write("\n".join(linhas) + "\n")
print("sitemap.xml com", len([p for p in paginas if os.path.exists(os.path.join(base, p[0]))]), "paginas")
