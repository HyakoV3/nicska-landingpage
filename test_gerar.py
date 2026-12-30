"""Testes do gerar.py: o site gerado é byte a byte o que está em site/, o botão da loja e o Markdown."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import gerar

RAIZ = Path(__file__).resolve().parent
GERADOS = ["404.html", "novidades/index.html", "en/whats-new/index.html", "es/novedades/index.html", "index.html", "en/index.html", "es/index.html", "privacidade/index.html", "en/privacy/index.html",
           "es/privacidad/index.html", "robots.txt", "sitemap.xml"]


class TesteGerar(unittest.TestCase):
    def test_gera_o_site_igual_ao_versionado(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(gerar, "SITE", Path(tmp)):
            with contextlib.redirect_stdout(io.StringIO()):
                gerar.main()
            self.assertEqual(sorted(str(p.relative_to(tmp)) for p in Path(tmp).rglob("*") if p.is_file()), sorted(GERADOS))
            for nome in GERADOS:
                self.assertEqual((Path(tmp) / nome).read_bytes(), (RAIZ / "site" / nome).read_bytes(), nome)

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
