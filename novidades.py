"""O corpo da página Novidades: por versão, o resumo escrito à mão e, recolhidos, os detalhes técnicos do CHANGELOG."""
import re
from datetime import date
from html import escape

from novidades_dados import VERSOES
from novidades_tecnico import TECNICO

POR_PAGINA = 10  # versões por página; as páginas 2 em diante ficam em /novidades/2/, /novidades/3/...

TEXTOS = {
    "pt": {"nav": "Novidades", "titulo": "Novidades", "desc": "O que mudou em cada versão do Nicska.", "versao": "Versão", "tecnico": "Detalhes técnicos", "nota": "Do CHANGELOG do projeto, em português.", "todas": "Baixar as versões no GitHub", "sumario": "Nesta página", "paginacao": "Páginas da lista de novidades", "pagina": "Página {n} de {total}", "mais_novas": "Mais novas", "mais_antigas": "Mais antigas"},
    "en": {"nav": "What's new", "titulo": "What's new", "desc": "What changed in each version of Nicska.", "versao": "Version", "tecnico": "Technical details", "nota": "From the project's CHANGELOG, in Portuguese.", "todas": "Download the versions on GitHub", "sumario": "On this page", "paginacao": "Pages of what is new", "pagina": "Page {n} of {total}", "mais_novas": "Newer", "mais_antigas": "Older"},
    "es": {"nav": "Novedades", "titulo": "Novedades", "desc": "Qué cambió en cada versión de Nicska.", "versao": "Versión", "tecnico": "Detalles técnicos", "nota": "Del CHANGELOG del proyecto, en portugués.", "todas": "Descargar las versiones en GitHub", "sumario": "En esta página", "paginacao": "Páginas de novedades", "pagina": "Página {n} de {total}", "mais_novas": "Más nuevas", "mais_antigas": "Más antiguas"},
}
SECOES = {
    "Código": {"en": "Code", "es": "Código"}, "Documentação": {"en": "Documentation", "es": "Documentación"}, "Testes": {"en": "Tests", "es": "Pruebas"},
    "Manutenção": {"en": "Maintenance", "es": "Mantenimiento"}, "Automação": {"en": "Automation", "es": "Automatización"},
    "Outras mudanças": {"en": "Other changes", "es": "Otros cambios"},
}
PR = re.compile(r"(?<![\w&])#(\d+)\b")
MESES = {
    "pt": ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
}


def data_por_extenso(idioma, iso):
    d = date.fromisoformat(iso)
    mes = MESES[idioma][d.month - 1]
    return f"{mes} {d.day}, {d.year}" if idioma == "en" else f"{d.day} de {mes} de {d.year}"


def _tecnico(idioma, numero, repo):
    secoes = [(nome, itens) for nome, itens in TECNICO.get(numero, []) if itens]
    if not secoes:
        return ""
    t = TEXTOS[idioma]
    grupos = ""
    for nome, itens in secoes:
        linhas = "".join(f"<li>{PR.sub(lambda m: f'<a href=\"{repo}/pull/{m[1]}\" rel=\"noopener\">#{m[1]}</a>', escape(i))}</li>" for i in itens)
        grupos += f'<h3>{escape(SECOES.get(nome, {}).get(idioma, nome))}</h3><ul lang="pt-BR">{linhas}</ul>\n'
    return f'<details class="tecnico"><summary>{t["tecnico"]}</summary><p class="meta">{t["nota"]}</p>\n{grupos}</details>\n'


def total_de_paginas():
    return max(1, -(-len(VERSOES) // POR_PAGINA))  # ao menos uma página: a /novidades/ base sempre existe


def versoes_da_pagina(numero):
    return VERSOES[(numero - 1) * POR_PAGINA : numero * POR_PAGINA]


def caminho(base, numero):
    """O endereço da página N: a primeira é a base ("/novidades/"), as outras levam o número ("/novidades/2/")."""
    return base if numero == 1 else f"{base}{numero}/"


def _id(numero):
    return "v" + numero.replace(".", "-")


def _sumario(idioma, versoes):
    t = TEXTOS[idioma]
    links = "".join(f'<li><a href="#{_id(v["versao"])}">{v["versao"]}</a></li>' for v in versoes)
    return f'<nav class="sumario" aria-label="{t["sumario"]}"><p class="sumario-titulo">{t["sumario"]}</p><ul>{links}</ul></nav>\n'


def _paginacao(idioma, base, atual, total):
    """Mais novas, os números e mais antigas; vazio se só há uma página."""
    if total < 2:
        return ""
    t = TEXTOS[idioma]
    numeros = "".join(
        f'<li><a href="{caminho(base, n)}"{" aria-current=\"page\"" if n == atual else ""} aria-label="{t["pagina"].format(n=n, total=total)}">{n}</a></li>'
        for n in range(1, total + 1)
    )
    anterior = f'<a class="pag-seta" rel="prev" href="{caminho(base, atual - 1)}">&larr; {t["mais_novas"]}</a>' if atual > 1 else ""
    proxima = f'<a class="pag-seta" rel="next" href="{caminho(base, atual + 1)}">{t["mais_antigas"]} &rarr;</a>' if atual < total else ""
    return f'<nav class="paginacao" aria-label="{t["paginacao"]}">{anterior}<ul>{numeros}</ul>{proxima}</nav>\n'


def com_pagina(idioma, texto, numero, total, titulo):
    """Nas páginas 2 em diante: "(página N de T)" antes do " · Nicska" do título, ou no fim da descrição."""
    marca = TEXTOS[idioma]["pagina"].format(n=numero, total=total)
    if titulo:
        return texto.replace(" · Nicska", f" ({marca.lower()}) · Nicska")
    return f"{texto} {marca}."


def corpo(idioma, repo, base, numero=1):
    t = TEXTOS[idioma]
    total = total_de_paginas()
    versoes = versoes_da_pagina(numero)
    blocos = ""
    for v in versoes:
        itens = "".join(f"<li>{escape(i)}</li>" for i in v["itens"][idioma])
        blocos += (f'<section class="versao" id="{_id(v["versao"])}"><div class="versao-cab"><h2>{t["versao"]} {v["versao"]}</h2>'
                   f'<time datetime="{v["data"]}">{data_por_extenso(idioma, v["data"])}</time></div>\n'
                   f'<p class="resumo">{escape(v["resumo"][idioma])}</p>\n<ul>{itens}</ul>\n{_tecnico(idioma, v["versao"], repo)}</section>\n')
    pag = _paginacao(idioma, base, numero, total)
    return (f'<article class="prose novidades"><h1>{t["titulo"]}</h1>\n{_sumario(idioma, versoes)}{pag}{blocos}{pag}'
            f'<p class="note"><a href="{repo}/releases" rel="noopener">{t["todas"]}</a></p></article>')
