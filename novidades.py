"""O corpo da página Novidades: por versão, o resumo escrito à mão e, recolhidos, os detalhes técnicos do CHANGELOG."""
import re
from datetime import date
from html import escape

from novidades_dados import VERSOES
from novidades_tecnico import TECNICO

TEXTOS = {
    "pt": {"nav": "Novidades", "titulo": "Novidades", "desc": "O que mudou em cada versão do Nicska.", "versao": "Versão", "tecnico": "Detalhes técnicos", "nota": "Do CHANGELOG do projeto, em português.", "todas": "Baixar as versões no GitHub"},
    "en": {"nav": "What's new", "titulo": "What's new", "desc": "What changed in each version of Nicska.", "versao": "Version", "tecnico": "Technical details", "nota": "From the project's CHANGELOG, in Portuguese.", "todas": "Download the versions on GitHub"},
    "es": {"nav": "Novedades", "titulo": "Novedades", "desc": "Qué cambió en cada versión de Nicska.", "versao": "Versión", "tecnico": "Detalles técnicos", "nota": "Del CHANGELOG del proyecto, en portugués.", "todas": "Descargar las versiones en GitHub"},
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


def corpo(idioma, repo):
    t = TEXTOS[idioma]
    blocos = ""
    for v in VERSOES:
        itens = "".join(f"<li>{escape(i)}</li>" for i in v["itens"][idioma])
        blocos += (f'<section class="versao" id="v{v["versao"].replace(".", "-")}"><div class="versao-cab"><h2>{t["versao"]} {v["versao"]}</h2>'
                   f'<time datetime="{v["data"]}">{data_por_extenso(idioma, v["data"])}</time></div>\n'
                   f'<p class="resumo">{escape(v["resumo"][idioma])}</p>\n<ul>{itens}</ul>\n{_tecnico(idioma, v["versao"], repo)}</section>\n')
    return f'<article class="prose novidades"><h1>{t["titulo"]}</h1>\n{blocos}<p class="note"><a href="{repo}/releases" rel="noopener">{t["todas"]}</a></p></article>'
