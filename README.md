# engineersnail

Conceitos de engenharia de software explicados com desenhos animados e testes interativos.

Os temas e a ordem da trilha estão em `tools/themes.py`. Cada um tem uma versão em português (`/mensageria`) e outra em inglês (`/en/messaging`).

O site é estático, sem etapa de build. Para ver no computador:

```bash
python3 -m http.server 8000
```

Depois, abra http://localhost:8000.

## Editar

Depois de qualquer mudança, monte o site:

```bash
python3 tools/build.py
```

O comando refaz o menu, o "próximo tema", a capa e as versões nos dois idiomas. Ele avisa se faltar uma tradução.

- **Páginas novas** saem de `tools/pages/<tema>.html` e `.js`. Os textos ficam lado a lado, no formato `⟦português‖inglês⟧`, e `href="@banco#cache"` vira o endereço certo em cada idioma.
- **`banco`, `observabilidade` e `cqrs`** vieram antes: edite o `index.html` em português, e a versão em inglês usa as traduções de `tools/en.json`.

## Novo tema

1. Crie `tools/pages/<tema>.html` e `tools/pages/<tema>.js`.
2. Desenhe `tools/parts/art-<tema>.svg`, usado na capa.
3. Acrescente o tema em `tools/themes.py`.
4. Rode `python3 tools/build.py`.

## Compartilhamento e busca

O gerador cuida de endereço oficial, idiomas, cartão de compartilhamento, dados
estruturados, `sitemap.xml`, `robots.txt` e `404.html`. As imagens dos cartões ficam em
`og/` e saem de `python3 tools/imagens.py`. Rode esse comando antes de `tools/build.py`
ao criar um tema ou mudar um título.

## Busca

A lupa do cabeçalho usa `tools/parts/busca.js` e um índice por idioma em `busca/`. O
gerador refaz o índice a cada execução, então um tema novo já entra na busca.
