#!/usr/bin/env python3
"""Gera as páginas em site/ (pt em /, en em /en/, es em /es/, e a política de privacidade em cada idioma).

Uso: python3 gerar.py
Os links das lojas ficam em LOJAS: com None o botão aparece como "Em breve"; ao publicar, troque pela URL.
O estilo (site/style.css), o JavaScript (site/js/) e as imagens (site/img/) são editados à mão; o HTML, o robots e o sitemap saem daqui.
"""
import hashlib
import html
import shutil
from pathlib import Path
from typing import NamedTuple

import novidades
import svgs
from comparativo import APPS, ESTADOS, LINHAS, PLAY, QUANDO, TEXTOS
from site_conteudo import T
from site_markdown import md_para_html

RAIZ = Path(__file__).resolve().parent
SITE = RAIZ / "site"
DOMINIO = "nicska.app"
EMAIL = "contato@nicska.app"
REPO = "https://github.com/HyakoV3/nicska"
SPONSORS = "https://github.com/sponsors/HyakoV3"
PATROCINIO = False  # True volta a pedir dinheiro: botão do apoio, link no rodapé e os textos "_dinheiro"
LOJAS = {"play": None}  # troque None pela URL quando a loja publicar
NOMES = {"pt": "Português", "en": "English", "es": "Español"}
TELAS = ("cronometro", "tentativas", "splits", "evolucao", "comparar", "opcoes", "par-time", "ajustes")
TEMAS = (("so-escuro", "escuro"), ("so-claro", "claro"))


class Pagina(NamedTuple):
    idioma: str
    titulo: str
    desc: str
    chave: str  # "base", "caminho_nov" ou "caminho_priv": de qual página vêm os endereços nos outros idiomas
    numero: int = 1  # a página da lista de Novidades (1 é a base); os outros idiomas apontam para a mesma página N


def endereco(idioma, chave, numero=1):
    """O endereço da página nesse idioma; na Novidades, a página N."""
    return novidades.caminho(T[idioma][chave], numero) if chave == "caminho_nov" else T[idioma][chave]


def com_versao(caminho):
    """O endereço com o hash do conteúdo: o cache do navegador não segura um arquivo que mudou."""
    conteudo = (RAIZ / "site" / caminho.lstrip("/")).read_bytes()
    return f"{caminho}?v={hashlib.sha256(conteudo).hexdigest()[:8]}"


def script(nome):
    return f'<script src="{com_versao(f"/js/{nome}.js")}"></script>'


def atributos_dos_textos(t, chave, numero=1):
    """O que o theme.js e o lang.js leem do <html>."""
    enderecos = "".join(f' data-lang-{i}="{endereco(i, chave, numero)}" data-sugestao-{i}="{html.escape(T[i]["sugestao"])}"' for i in T)
    return f'data-rotulo-claro="{t["tema_claro"]}" data-rotulo-escuro="{t["tema_escuro"]}" data-sugestao-fechar="{t["fechar"]}"{enderecos}'


def cabeca(p):
    t = T[p.idioma]
    url = f"https://{DOMINIO}{endereco(p.idioma, p.chave, p.numero)}"
    alt = "".join(f'<link rel="alternate" hreflang="{i}" href="https://{DOMINIO}{endereco(i, p.chave, p.numero)}">' for i in T)
    alt += f'<link rel="alternate" hreflang="x-default" href="https://{DOMINIO}{endereco("pt", p.chave, p.numero)}">'
    return f"""<!doctype html>
<html lang="{t['lang']}" {atributos_dos_textos(t, p.chave, p.numero)}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(p.titulo)}</title>
{script("theme-init")}
{script("lang")}
<meta name="description" content="{html.escape(p.desc)}">
<link rel="canonical" href="{url}">{alt}
<link rel="icon" href="/favicon.ico" sizes="any">
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(p.titulo)}"><meta property="og:description" content="{html.escape(p.desc)}">
<meta property="og:image" content="https://{DOMINIO}/img/og.webp"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta property="og:url" content="{url}">
<link rel="stylesheet" href="{com_versao("/style.css")}">
</head>
<body>
"""


def topo(p):
    t = T[p.idioma]
    idiomas = "".join(
        f'<a href="{endereco(i, p.chave, p.numero)}" hreflang="{T[i]["lang"]}" lang="{T[i]["lang"]}" title="{n}"{" aria-current=\"true\"" if i == p.idioma else ""}>{i.upper()}</a>'
        for i, n in NOMES.items()
    )
    return f"""<a class="pular" href="#conteudo">{t['pular']}</a>
<header class="topbar">
<a href="{t['base']}" class="brand"><img src="/img/logo.webp" alt="" class="brand-mark" width="36" height="36"><span>Nicska</span></a>
<nav class="topbar-nav" aria-label="Nicska"><a href="{t['base']}#recursos">{t['nav_rec']}</a><a href="{t['base']}#telas">{t['nav_telas']}</a><a href="{t['base']}#comparativo">{TEXTOS[p.idioma]['nav']}</a><a href="{t['caminho_nov']}">{novidades.TEXTOS[p.idioma]['nav']}</a><a href="{t['caminho_priv']}">{t['priv_t']}</a><span class="lang" role="group" aria-label="{t['lang_rotulo']}">{idiomas}</span></nav>
</header>
<button id="theme-toggle" class="theme-toggle" type="button" aria-label="{t['tema_aria']}" title="{t['tema_claro']}">{svgs.PARA_CLARO}{svgs.PARA_ESCURO}</button>
"""


def rodape(p, scripts=("theme",)):
    """O desenho do rodapé do site do Biblioteca Musical: três linhas sobre o app e os links embaixo."""
    t = T[p.idioma]
    patrocinio = f'<a href="{SPONSORS}" rel="noopener">Sponsors</a>' if PATROCINIO else ""
    links = f'<a href="{t["caminho_priv"]}">{t["priv_t"]}</a><a href="{REPO}">{svgs.GITHUB}GitHub</a>{patrocinio}<a href="mailto:{EMAIL}">{t["contato"]}: {EMAIL}</a>'
    linhas = "<br>".join(html.escape(linha) for linha in t["rodape"])
    return f"""<footer class="footer"><p class="footer-aviso">{linhas}</p><nav class="footer-links" aria-label="{t['rodape_links']}">{links}</nav></footer>
{"".join(script(nome) for nome in scripts)}
</body>
</html>
"""


def botao_loja(t, loja):
    """O botão de uma loja (play): link se ela já publicou, "Em breve" se não."""
    rotulo, url = t[loja], LOJAS[loja]
    if url:
        return f'<a class="btn" href="{url}" rel="noopener">{rotulo}</a>'
    return f'<span class="btn" aria-disabled="true" role="link"><small>{t["soon"]}</small>{rotulo}</span>'


def heroi(t):
    botoes = f"""<a class="btn primary" href="{REPO}/releases/latest"><small>Android 7+</small>{t['apk']}</a>
{botao_loja(t, 'play')}
<a class="btn" href="{REPO}"><small>MIT</small>{t['gh']}</a>"""
    return f"""<section class="hero">
<img src="/img/icone.webp" alt="" class="hero-mark" width="180" height="180">
<h1>{html.escape(t['tag'])}</h1>
<p class="hero-sub">{html.escape(t['sub'])}</p>
<div class="cta">{botoes}</div>
<p class="note">{html.escape(t['teste'])}</p>
</section>
"""


def cartao(icone, titulo, texto):
    svg = f'<svg class="icone" viewBox="0 0 24 24" aria-hidden="true">{icone}</svg>'
    return f'<div class="card"><span class="card-icone">{svg}</span><h3>{html.escape(titulo)}</h3><p>{html.escape(texto)}</p></div>'


def recursos(t):
    cartoes = "".join(cartao(icone, *rec) for icone, rec in zip(svgs.CARTOES, t["rec"]))
    return f'<section class="section" id="recursos"><h2>{t["h_rec"]}</h2><div class="grid">{cartoes}</div></section>\n'


def imagem(caminho, alt, classe):
    return f'<img class="{classe}" src="{caminho}" alt="{html.escape(alt)}" width="360" height="640" loading="lazy" decoding="async">'


def slide(idioma, numero, nome):
    alt = T[idioma]["telas"][numero]
    imagens = "".join(imagem(com_versao(f"/img/telas/{idioma}/{tema}/{nome}.webp"), alt, classe) for classe, tema in TEMAS)
    rotulo = f"{numero + 1} / {len(TELAS)}: {html.escape(alt)}"
    return f'<div class="p-carousel-item" role="group" aria-roledescription="slide" aria-label="{rotulo}"><figure class="tela">{imagens}</figure></div>'


def carrossel(idioma):
    t = T[idioma]
    slides = "\n".join(slide(idioma, numero, nome) for numero, nome in enumerate(TELAS))
    return f"""<section class="section" id="telas"><h2>{t['h_telas']}</h2>
<div class="p-carousel" role="region" aria-roledescription="carousel" aria-label="{t['h_telas']}" data-ir="{t['car_ir']}" data-pausar="{t['car_pausar']}" data-tocar="{t['car_tocar']}">
<div class="p-carousel-content">
<button class="p-carousel-prev-button" type="button" hidden aria-label="{t['car_ant']}">{svgs.ANTERIOR}</button>
<div class="p-carousel-viewport" tabindex="0" role="group" aria-label="{t['car_faixa']}"><div class="p-carousel-item-list" aria-live="off">
{slides}
</div></div>
<button class="p-carousel-next-button" type="button" hidden aria-label="{t['car_prox']}">{svgs.PROXIMO}</button>
</div>
<div class="p-carousel-footer"><ul class="p-carousel-indicator-list" hidden></ul></div>
</div></section>
"""


def icone_estado(estado):
    return f'<span class="st st-{estado}"><svg aria-hidden="true" focusable="false"><use href="#i-{estado}"/></svg></span>'


def celula(app, conteudo):
    """Uma célula: a coluna do Nicska (a primeira) é destacada, e o nome do app vira o rótulo quando a tabela vira cartões."""
    classe = ' class="col-n"' if app == 0 else ""
    return f'<td role="cell"{classe} data-label="{html.escape(APPS[app][0])}">{conteudo}</td>'


def linha(titulo, celulas, classe=""):
    assert len(celulas) == len(APPS), titulo
    return f'<tr role="row"{classe}><th scope="row" role="rowheader">{titulo}</th>{"".join(celula(n, c) for n, c in enumerate(celulas))}</tr>\n'


def coluna(numero, nome, pacote):
    classe = ' class="col-n"' if numero == 0 else ""
    conteudo = f'<a href="{PLAY}{pacote}" rel="noopener">{html.escape(nome)}</a>' if pacote else html.escape(nome)
    return f'<th scope="col" role="columnheader"{classe}>{conteudo}</th>'


def tabela_comparativa(idioma):
    """Os critérios nas linhas e os apps nas colunas; em tela estreita ou em pé cada critério vira um cartão."""
    c, q = TEXTOS[idioma], QUANDO[idioma]
    nomes = "".join(coluna(n, nome, pacote) for n, (nome, pacote) in enumerate(APPS))
    linhas = "".join(linha(c["linhas"][chave], [icone_estado(ESTADOS[v]) + html.escape(c["frases"][v]) for v in valores]) for chave, valores in LINHAS)
    linhas += linha(html.escape(q["titulo"]), [html.escape(frase) for frase in q["apps"]], ' class="quando"')
    legenda = " · ".join(icone_estado(estado) + html.escape(texto) for estado, texto in zip(("ok", "meio", "nao", "ni"), q["legenda"], strict=True))
    fontes = " · ".join(f'<a href="{PLAY}{pacote}" rel="noopener">{html.escape(nome)}</a>' for nome, pacote in APPS if pacote)
    return f"""<section class="section comparativo" id="comparativo">{svgs.ESTADOS}<h2 id="comparativo-titulo">{c['titulo']}</h2>
<p class="legenda">{legenda}</p>
<div class="tabela-rolagem"><table class="tabela" role="table" aria-labelledby="comparativo-titulo">
<thead role="rowgroup"><tr role="row"><th scope="col" role="columnheader">{c['criterio']}</th>{nomes}</tr></thead>
<tbody role="rowgroup">
{linhas}</tbody>
</table></div>
<p class="fontes">{fontes}</p></section>
"""


def apoio(t):
    """Apoio com código e, com PATROCINIO ligado, também com dinheiro."""
    codigo = f'href="{REPO}/blob/main/CONTRIBUTING.md" rel="noopener">{t["apoio_codigo"]}</a>'
    if PATROCINIO:
        titulo, texto = t["h_apoio_dinheiro"], t["apoio_dinheiro"]
        botoes = f'<a class="btn primary" href="{SPONSORS}" rel="noopener">{t["apoio_btn"]}</a><a class="btn" {codigo}'
    else:
        titulo, texto = t["h_apoio"], t["apoio"]
        botoes = f'<a class="btn primary" {codigo}'
    return f'<section class="section centro" id="apoio"><h2>{titulo}</h2><p class="hero-sub">{html.escape(texto)}</p><div class="cta">{botoes}</div></section>\n'


def pagina(idioma):
    t = T[idioma]
    p = Pagina(idioma, t["titulo"], t["desc"], "base")
    return cabeca(p) + topo(p) + f"""<main id="conteudo">
{heroi(t)}{recursos(t)}{carrossel(idioma)}{tabela_comparativa(idioma)}<section class="section centro"><h2>{t['h_priv']}</h2><p class="hero-sub">{html.escape(t['priv'])} <a href="{t['caminho_priv']}">{t['priv_link']}</a>.</p></section>
{apoio(t)}</main>
""" + rodape(p, ("theme", "carousel"))


def privacidade(idioma):
    t = T[idioma]
    sufixo = "" if idioma == "pt" else f".{idioma}"
    texto = (RAIZ / "conteudo" / f"privacidade{sufixo}.md").read_text(encoding="utf-8")
    p = Pagina(idioma, f"{t['priv_t']} · Nicska", t["priv_desc"], "caminho_priv")
    return cabeca(p) + topo(p) + f'<main id="conteudo"><article class="prose">{md_para_html(texto)}</article></main>\n' + rodape(p)


def pagina_novidades(idioma, numero=1):
    n = novidades.TEXTOS[idioma]
    total = novidades.total_de_paginas()
    titulo, desc = f"{n['titulo']} · Nicska", n["desc"]
    if numero > 1:
        titulo, desc = novidades.com_pagina(idioma, titulo, numero, total, True), novidades.com_pagina(idioma, desc, numero, total, False)
    p = Pagina(idioma, titulo, desc, "caminho_nov", numero)
    return cabeca(p) + topo(p) + f'<main id="conteudo">{novidades.corpo(idioma, REPO, T[idioma]["caminho_nov"], numero)}</main>\n' + rodape(p)


def apagar_paginas_sobrando(idioma):
    """Se a Novidades encolher, as pastas de página que sobraram (/novidades/3/) saem: o gerador só escrevia, nunca apagava."""
    base = SITE / T[idioma]["caminho_nov"].strip("/")
    for pasta in base.iterdir() if base.is_dir() else []:
        if pasta.is_dir() and pasta.name.isdigit() and int(pasta.name) > novidades.total_de_paginas():
            shutil.rmtree(pasta)


def nao_encontrada():
    """A página de erro 404: a mesma cara do site, com o caminho de volta nos três idiomas."""
    t = T["pt"]
    p = Pagina("pt", "404 · Nicska", t["desc"], "base")
    cabecalho = "\n".join(linha for linha in cabeca(p).split("\n") if 'rel="canonical"' not in linha and 'property="og:' not in linha)
    voltar = "".join(f'<a class="btn" href="{T[i]["base"]}" lang="{T[i]["lang"]}">{T[i]["voltar"]}</a>' for i in T)
    mensagens = "".join(f'<p class="hero-sub" lang="{T[i]["lang"]}">{T[i]["nao_achei"]}</p>' for i in T)
    corpo = f'<main id="conteudo"><section class="section centro"><h1>404</h1>{mensagens}<div class="cta">{voltar}</div></section></main>\n'
    return cabecalho.replace("<head>", '<head>\n<meta name="robots" content="noindex">') + topo(p).replace(' aria-current="true"', "") + corpo + rodape(p)


def escrever(caminho, texto):
    """Grava a página de um endereço ("/en/privacy/" vira site/en/privacy/index.html)."""
    pasta = SITE / caminho.strip("/")
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "index.html").write_text(texto, encoding="utf-8")


def main():
    for idioma, t in T.items():
        escrever(t["base"], pagina(idioma))
        escrever(t["caminho_priv"], privacidade(idioma))
        for numero in range(1, novidades.total_de_paginas() + 1):
            escrever(novidades.caminho(t["caminho_nov"], numero), pagina_novidades(idioma, numero))
        apagar_paginas_sobrando(idioma)
    (SITE / "404.html").write_text(nao_encontrada(), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: https://{DOMINIO}/sitemap.xml\n", encoding="utf-8")
    enderecos = [t[chave] for chave in ("base", "caminho_priv") for t in T.values()]
    enderecos += [novidades.caminho(t["caminho_nov"], n) for t in T.values() for n in range(1, novidades.total_de_paginas() + 1)]
    urls = "".join(f"<url><loc>https://{DOMINIO}{e}</loc></url>" for e in enderecos)
    (SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    print("site/ gerado")


if __name__ == "__main__":
    main()
