"""Monta o site: header, "próximo tema", capa e as versões em português e inglês.

Uso: python3 tools/build.py

Há dois tipos de página:
- Com modelo em tools/pages/<tema>.html e .js: as duas versões saem dele.
- Sem modelo (as primeiras): edite <tema>/index.html em português; a versão em
  inglês usa as traduções de tools/en.json.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from segments import parts, translatable, BLOCK, ATTR
from themes import TEMAS, CATEGORIAS

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
SITE = 'https://engineersnail.vercel.app'
ler = lambda *p: open(os.path.join(*p), encoding='utf-8').read()
erros = []

def gravar(caminho, texto):
    caminho = os.path.join(ROOT, caminho)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    open(caminho, 'w', encoding='utf-8').write(texto)

def lang(texto, l):
    """Escolhe o idioma em ⟦português‖inglês⟧ e resolve os links @tema."""
    texto = re.sub(r'⟦(.*?)‖(.*?)⟧', lambda m: m[1 if l == 'pt' else 2], texto, flags=re.S)
    if '⟦' in texto or '‖' in texto:
        erros.append('Marca de idioma aberta: ' + texto[max(0, texto.find('‖') - 60):][:120])
    return re.sub(r'"@([\w-]+)', lambda m: '"' + url(m[1], l), texto)

def url(slug, l):
    if slug == 'capa':
        return '/' if l == 'pt' else '/en'
    t = next(t for t in TEMAS if t[0] == slug)
    return f'/{t[0]}' if l == 'pt' else f'/en/{t[1]}'

def header(slug, l):
    pt, en = url(slug, 'pt'), url(slug, 'en')
    a = lambda h, code, nome, txt: (f'<a href="{h}" hreflang="{code}" lang="{code}" aria-label="{nome}" onclick="this.hash=location.hash">{txt}</a>')
    s = lambda nome, txt: f'<span aria-current="true" aria-label="{nome}">{txt}</span>'
    sw = s('Português', 'PT') + a(en, 'en', 'English', 'EN') if l == 'pt' else a(pt, 'pt-BR', 'Português', 'PT') + s('English', 'EN')
    casa = url('capa', l)
    temas = casa + '#temas'
    return ('<style>\n' + ler(TOOLS, 'parts/header.css') + '</style>\n'
            f'<div class="site"><a class="brand" href="{casa}"><img src="/snail-dark.svg" alt="" width="40" height="40">engineersnail</a>'
            + lang(f'<nav aria-label="⟦Principal‖Main⟧"><a href="{temas}">⟦Temas‖Topics⟧</a></nav>'
                   f'<div class="lang" role="group" aria-label="⟦Idioma‖Language⟧">', l) + sw + '</div></div>\n')

def proximo(slug, l):
    i = [t[0] for t in TEMAS].index(slug)
    todos = f'<a class="all" href="{url("capa", l)}#temas">⟦Ver todos os temas‖See all topics⟧</a>'
    if i + 1 < len(TEMAS):
        t = TEMAS[i + 1]
        go = f'<a class="go" href="{url(t[0], l)}"><span>⟦Próximo tema‖Next topic⟧</span><b>{t[3]}</b></a>'
    else:
        t = TEMAS[0]
        go = f'<a class="go" href="{url(t[0], l)}"><span>⟦Você chegou ao fim da trilha. Recomece por‖You reached the end of the trail. Start again with⟧</span><b>{t[3]}</b></a>'
    return lang(f'<nav class="next" aria-label="⟦Próximo tema‖Next topic⟧"><div>{go}{todos}</div></nav>\n', l)

def cabeca(slug, titulo, desc, l, css):
    fonte = re.search(r'<link href="https://fonts[^>]+>', ler(ROOT, 'banco/index.html'))[0]
    return lang(f'''<!DOCTYPE html>
<html lang="⟦pt-BR‖en⟧">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<link rel="alternate" hreflang="pt-BR" href="{SITE}{url(slug, 'pt')}">
<link rel="alternate" hreflang="en" href="{SITE}{url(slug, 'en')}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{fonte}
<style>
{css}</style>
</head>
<body>
''', l)

def destino(slug, l):
    return url(slug, l).strip('/') + '/index.html' if url(slug, l) != '/' else 'index.html'

# --- páginas com modelo
def pagina_modelo(t):
    slug = t[0]
    corpo = ler(TOOLS, f'pages/{slug}.html')
    titulo = re.search(r'<!--title (.*?)-->', corpo)[1]
    desc = re.search(r'<!--desc (.*?)-->', corpo, re.S)[1]
    corpo = re.sub(r'<!--(title|desc) .*?-->\n?', '', corpo, flags=re.S)
    js = ler(TOOLS, 'parts/base.js') + ler(TOOLS, f'pages/{slug}.js') + ler(TOOLS, 'parts/tail.js')
    for l in ('pt', 'en'):
        html = (cabeca(slug, titulo + ' | engineersnail', desc, l, ler(TOOLS, 'parts/style.css')) + header(slug, l)
                + lang(corpo, l) + proximo(slug, l) + lang('<script>\n{\n' + js + '}\n</script>\n</body>\n</html>\n', l))
        gravar(destino(slug, l), html)

# --- páginas antigas: português é a fonte, inglês vem de en.json
DADOS = json.loads(ler(TOOLS, 'en.json'))

def pagina_antiga(t):
    slug = t[0]
    pt = ler(ROOT, destino(slug, 'pt'))
    pt = re.sub(r'<style>\n\.site\{.*?</style>\n', '', pt, count=1, flags=re.S)
    pt = re.sub(r'<div class="site">.*?</div></div>\n', '', pt, count=1, flags=re.S)
    pt = re.sub(r'<nav class="next".*?</nav>\n', '', pt, count=1, flags=re.S)
    assert pt.count('<body>\n') == 1 and pt.count('<script>\n{') == 1, slug
    T, S = DADOS['texts'], DADOS['scripts']
    def tr(x):
        if x not in T:
            erros.append(f'{slug}, sem tradução em en.json: {x}')
        return T.get(x, x)
    out = []
    for p in parts(pt):
        if p.startswith('<script'):
            for k in sorted(S, key=len, reverse=True):
                p = p.replace(k, S[k])
            erros.extend(f'{slug}, script: {x}' for x in p.splitlines() if re.search('[ãçõéíáêóúÁÉÍÓ]', x))
        elif p.startswith('<style'):
            pass
        elif BLOCK.fullmatch(p):
            if 'viewport' not in p:
                p = ATTR.sub(lambda m: m[1] + tr(m[2]) + m[3], p)
        elif translatable(p):
            p = p.replace(p.strip(), tr(p.strip()))
        out.append(p)
    en = ''.join(out).replace('<html lang="pt-BR">', '<html lang="en">')
    for o in TEMAS:
        en = re.sub(rf'(<a(?: class="\w+")? href="){url(o[0], "pt")}(#[\w-]+)?"', lambda m: m[1] + url(o[0], 'en') + (m[2] or '') + '"', en)
    for l, h in (('pt', pt), ('en', en)):
        h = h.replace('<body>\n', '<body>\n' + header(slug, l), 1)
        i = h.rindex('<script>\n{')
        gravar(destino(slug, l), h[:i] + proximo(slug, l) + h[i:])

# --- capa
def capa():
    grupos = ''
    for c, nome in CATEGORIAS.items():
        itens = [t for t in TEMAS if t[2] == c]
        if not itens:
            continue
        grupos += f'<section class="cat"><h2>{nome}<span>{len(itens)} ⟦temas‖topics⟧</span></h2><div>\n'
        for t in itens:
            grupos += (f'<a class="tema" href="@{t[0]}"><div><h3>{t[3]}</h3><p>{t[4]}</p><p class="go2">⟦Abrir tema‖Open topic⟧</p></div>\n'
                       + ler(TOOLS, f'parts/art-{t[0]}.svg').strip() + '</a>\n')
        grupos += '</div></section>\n'
    base = re.match(r'.*?prefers-reduced-motion:reduce.*?\n', ler(TOOLS, 'parts/style.css'), re.S)[0]
    css = base + ler(TOOLS, 'parts/home.css')
    corpo = f'''<header class="band hero"><div>
<h1>⟦Engenharia de software, explicada com calma‖Software engineering, explained calmly⟧</h1>
<p>⟦Cada tema começa pelo problema, mostra a solução em movimento e deixa você testar.‖Each topic starts with the problem, shows the solution in motion and lets you try it.⟧</p>
<div class="walk"><div class="go"><img src="/favicon.svg" alt="⟦Caracol em pixel art com um banco de dados no lugar do casco‖Pixel art snail with a database for a shell⟧"></div></div>
</div></header>
<main class="band" id="temas"><div>
{grupos}</div></main>
</body>
</html>
'''
    desc = '⟦Conceitos de engenharia de software explicados com calma, desenhos animados e testes interativos.‖Software engineering concepts explained calmly, with animated drawings and interactive tests.⟧'
    for l in ('pt', 'en'):
        gravar(destino('capa', l), cabeca('capa', 'engineersnail', desc, l, css) + header('capa', l) + lang(corpo, l))

for t in TEMAS:
    (pagina_modelo if os.path.exists(os.path.join(TOOLS, f'pages/{t[0]}.html')) else pagina_antiga)(t)
capa()
if erros:
    sys.exit('Corrija antes de publicar:\n- ' + '\n- '.join(dict.fromkeys(erros)))
print(f'{len(TEMAS)} temas montados em português e inglês.')
