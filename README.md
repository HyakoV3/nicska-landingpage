# nicska-landingpage

Landing page do app [Nicska](https://github.com/HyakoV3/nicska), em **https://nicska.app**: apresentação do app e **política de privacidade** (URL exigida pela Google Play), em pt-BR, en e es.

Site estático (HTML e CSS) servido por nginx. O HTML é **gerado** por `gerar.py` e fica versionado em `site/`: o deploy não tem build.

## Começando

```bash
python3 gerar.py                 # reescreve as páginas, o sitemap e o robots
python3 -m unittest test_gerar   # confere que site/ está em dia
docker compose build             # a imagem que o Dokploy publica
```

Só precisa de Python 3 (sem dependências).

## Editar o conteúdo

- Textos da página inicial: `site_conteudo.py`, nos três idiomas.
- Política de privacidade: `conteudo/privacidade.md` (referência), `.en.md` e `.es.md`.
- Telas do app: `site/img/telas/<idioma>/<tema>/`, tiradas do emulador com dados inventados por `node tools/capturar.mjs`.
- Estilo e JavaScript (tema, carrossel, aviso de idioma): `site/style.css` e `site/js/`, editados à mão.
- Links das lojas: `LOJAS` em `gerar.py` (com `None`, o botão diz "Em breve").

Depois de editar, rode `python3 gerar.py` e commite o HTML junto.

**A política precisa continuar verdadeira.** Se o app passar a coletar ou enviar qualquer dado, ou a pedir outra permissão, atualize a política **antes** de lançar a versão. Os fatos vêm do `AndroidManifest.xml` do repositório do app.

## Deploy

Dokploy, serviço Compose apontando para `./docker-compose.yml`, domínios `nicska.app` e `www.nicska.app` no serviço `nginx`, porta 80. O `www` redireciona para o domínio raiz. O `.app` só abre por HTTPS.

## Novidades (a cada versão do app)

1. Acrescente a versão no topo de `VERSOES`, em `novidades_dados.py` (resumo e itens curtos, em pt, en e es).
2. `python3 importar_changelog.py ../nicska/CHANGELOG.md` (os detalhes técnicos; não edite `novidades_tecnico.py` à mão). Ele recusa a data de `novidades_dados.py` que difira da do CHANGELOG e deixa de fora os itens internos (ideia `I-NN`) ou do iOS, dizendo quantos pulou.
   A lista é paginada: `POR_PAGINA` (10, em `novidades.py`) versões por página, em `/novidades/`, `/novidades/2/`..., e o gerador cria (e apaga, se sobrarem) as pastas sozinho. Cada página traz o sumário das suas versões e a navegação entre páginas.
3. `python3 gerar.py` e abra a PR.
