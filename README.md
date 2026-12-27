# engineersnail

Conceitos de engenharia de software explicados com desenhos animados e testes interativos.

| Página | Português | Inglês |
|---|---|---|
| Capa | `index.html` | `en/index.html` |
| Como escalar um banco de dados | `banco/` | `en/database/` |
| Observabilidade, traces e OpenTelemetry | `observabilidade/` | `en/observability/` |
| CQRS | `cqrs/` | `en/cqrs/` |

O site é estático, sem etapa de build. Para ver no computador:

```bash
python3 -m http.server 8000
```

Depois, abra http://localhost:8000.

## Idiomas

Edite só as páginas em português. A pasta `en/` é gerada a partir delas:

```bash
python3 tools/build_en.py
```

As traduções ficam em `tools/en.json`. Se um texto novo não tiver tradução, o comando avisa qual é.

## Novo tema

1. Crie uma pasta com um `index.html` em português.
2. Acrescente o link no menu do topo de todas as páginas e na lista da capa.
3. Inclua a página em `PAGES`, no arquivo `tools/build_en.py`, e as traduções em `tools/en.json`.
4. Gere a versão em inglês.
