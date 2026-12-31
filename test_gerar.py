"""Testes do gerar.py: o site gerado é byte a byte o que está em site/, o botão da loja e o Markdown."""

import contextlib
from datetime import date
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import gerar
import novidades
from novidades_dados import VERSOES

RAIZ = Path(__file__).resolve().parent
BASES_NOVIDADES = ("novidades", "en/whats-new", "es/novedades")
GERADOS = ["404.html", "index.html", "en/index.html", "es/index.html", "privacidade/index.html", "en/privacy/index.html", "es/privacidad/index.html", "robots.txt", "sitemap.xml",
           *(f"{base}/index.html" if n == 1 else f"{base}/{n}/index.html" for base in BASES_NOVIDADES for n in range(1, novidades.total_de_paginas() + 1))]


def numero(versao):
    return tuple(int(p) for p in versao.split("."))


class TesteGerar(unittest.TestCase):
    def test_gera_o_site_igual_ao_versionado(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(gerar, "SITE", Path(tmp)):
            with contextlib.redirect_stdout(io.StringIO()):
                gerar.main()
            self.assertEqual(sorted(str(p.relative_to(tmp)) for p in Path(tmp).rglob("*") if p.is_file()), sorted(GERADOS))
            for nome in GERADOS:
                self.assertEqual((Path(tmp) / nome).read_bytes(), (RAIZ / "site" / nome).read_bytes(), nome)

    def test_dados_das_novidades(self):
        self.assertTrue(VERSOES)
        versoes = [v["versao"] for v in VERSOES]
        self.assertEqual(len(versoes), len(set(versoes)), "versão repetida")
        self.assertEqual(versoes, sorted(versoes, key=numero, reverse=True), "fora de ordem decrescente")
        datas = [date.fromisoformat(v["data"]) for v in VERSOES]
        self.assertEqual(datas, sorted(datas, reverse=True), "datas fora de ordem")
        for v in VERSOES:
            self.assertEqual({len(v["itens"][i]) for i in "pt en es".split()}, {len(v["itens"]["pt"])}, v["versao"])
            for i in "pt en es".split():
                self.assertTrue(v["resumo"][i].strip(), f'{v["versao"]} sem resumo em {i}')
                self.assertTrue(all(x.strip() for x in v["itens"][i]), f'{v["versao"]} item vazio em {i}')

    def test_paginacao_das_novidades(self):
        total = novidades.total_de_paginas()
        self.assertGreaterEqual(total, 1)
        self.assertEqual([v for n in range(1, total + 1) for v in novidades.versoes_da_pagina(n)], VERSOES)
        self.assertEqual(novidades.caminho("/novidades/", 1), "/novidades/")
        self.assertEqual(novidades.caminho("/novidades/", 2), "/novidades/2/")
        if total > 1:  # os idiomas apontam para a mesma página N, e a página 2 tem título e descrição próprios
            pagina = gerar.pagina_novidades("en", 2)
            self.assertIn('hreflang="es" href="https://nicska.app/es/novedades/2/"', pagina)
            self.assertIn("<title>What&#x27;s new (page 2 of %d) · Nicska</title>" % total, pagina)
            self.assertIn('aria-current="page" aria-label="Page 2 of %d"' % total, pagina)

    def test_sem_px_no_estilo_nem_no_javascript(self):
        for arquivo in [RAIZ / "site" / "style.css", *(RAIZ / "site" / "js").glob("*.js")]:
            self.assertNotRegex(arquivo.read_text(encoding="utf-8"), r"\dpx\b", arquivo.name)

    def test_botao_da_loja_publicada(self):
        with mock.patch.dict(gerar.LOJAS, {"play": "https://play.example/x"}):
            pagina = gerar.pagina("en")
        self.assertIn('<a class="btn" href="https://play.example/x" rel="noopener">Google Play</a>\n', pagina)
        self.assertNotIn('App Store', pagina)

    def test_markdown(self):
        md = ("# Título *com* `código`\n\n## Seção\n- item **forte**\n- [link](https://a.b/c)\n"
              "texto <https://x.y> <a@b.co> & <b>\n---\n   \n- fim")
        self.assertEqual(gerar.md_para_html(md), "\n".join([
            "<h1>Título com <code>código</code></h1>",
            "<h2>Seção</h2>",
            "<ul>",
            "<li>item <strong>forte</strong></li>",
            '<li><a href="https://a.b/c" rel="noopener">link</a></li>',
            "</ul>",
            '<p>texto <a href="https://x.y" rel="noopener">https://x.y</a> <a href="mailto:a@b.co">a@b.co</a> &amp; &lt;b&gt;</p>',
            "<hr>",
            "<ul>",
            "<li>fim</li>",
            "</ul>",
        ]))
        self.assertEqual(gerar.md_para_html(""), "")


if __name__ == "__main__":
    unittest.main()
