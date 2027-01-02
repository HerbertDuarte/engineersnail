"""Monta o site: header, "próximo tema", capa e as versões em português e inglês.

Uso: python3 tools/build.py

Há dois tipos de página:
- Com modelo em tools/pages/<tema>.html e .js: as duas versões saem dele.
- Sem modelo (as primeiras): edite <tema>/index.html em português; a versão em
  inglês usa as traduções de tools/en.json.
"""
import html as H, json, os, re, sys, unicodedata
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from segments import parts, translatable, BLOCK, ATTR
from themes import TEMAS, CATEGORIAS

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
SITE = 'https://engineersnail.vercel.app'
GOOGLE = '1Ew4rsImJM4TG_k_NdcDpuzlz6YYDDtHuppn1WKeJTA'  # verificação do Google Search Console, na capa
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

def seo(slug, titulo, desc, l):
    """Endereço oficial, idiomas, cartão de compartilhamento e dados estruturados."""
    e = lambda x: H.escape(H.unescape(lang(x, l)), quote=True)
    puro = lambda x: H.unescape(lang(x, l))
    aqui, capa_url = SITE + url(slug, l), SITE + url('capa', l)
    img = f"{SITE}/og/{l}/{slug}.png"
    alt = '⟦Caracol em pixel art ao lado do título‖Pixel art snail next to the title⟧: ' + titulo
    dados = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebSite', '@id': SITE + '/#site', 'name': 'engineersnail', 'url': SITE + '/', 'inLanguage': ['pt-BR', 'en']}]}
    if slug != 'capa':
        cat = next(CATEGORIAS[t[2]] for t in TEMAS if t[0] == slug)
        dados['@graph'] += [
            {'@type': ['TechArticle', 'LearningResource'], 'headline': puro(titulo), 'description': puro(desc), 'url': aqui,
             'mainEntityOfPage': aqui, 'image': img, 'inLanguage': puro('⟦pt-BR‖en⟧'), 'articleSection': puro(cat),
             'learningResourceType': puro('⟦Explicação interativa‖Interactive explainer⟧'), 'isAccessibleForFree': True,
             'isPartOf': {'@id': SITE + '/#site'}, 'publisher': {'@type': 'Organization', 'name': 'engineersnail', 'url': SITE + '/', 'logo': SITE + '/icon-512.png'}},
            {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': puro('⟦Temas‖Topics⟧'), 'item': capa_url},
                {'@type': 'ListItem', 'position': 2, 'name': puro(titulo), 'item': aqui}]}]
    else:
        dados['@graph'].append({'@type': 'ItemList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': puro(t[3]), 'url': SITE + url(t[0], l)} for i, t in enumerate(TEMAS)]})
    if not os.path.exists(os.path.join(ROOT, f'og/{l}/{slug}.png')):
        erros.append(f'Falta a imagem de compartilhamento og/{l}/{slug}.png: rode python3 tools/imagens.py')
    google = f'<meta name="google-site-verification" content="{GOOGLE}">\n' if slug == 'capa' else ''
    return f'''<!--seo-->
{google}<link rel="canonical" href="{aqui}">
<link rel="alternate" hreflang="pt-BR" href="{SITE}{url(slug, 'pt')}">
<link rel="alternate" hreflang="en" href="{SITE}{url(slug, 'en')}">
<link rel="alternate" hreflang="x-default" href="{SITE}{url(slug, 'en')}">
<meta property="og:type" content="{'website' if slug == 'capa' else 'article'}">
<meta property="og:site_name" content="engineersnail">
<meta property="og:locale" content="{'pt_BR' if l == 'pt' else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if l == 'pt' else 'pt_BR'}">
<meta property="og:url" content="{aqui}">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#191917">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<script type="application/ld+json">{json.dumps(dados, ensure_ascii=False).replace('<', chr(92) + 'u003c')}</script>
<!--/seo-->
'''

def tema(slug):
    return next(t for t in TEMAS if t[0] == slug)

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
                   f'<button class="lupa" type="button" data-l="{l}" aria-label="⟦Pesquisar‖Search⟧"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg></button>'
                   f'<script src="/busca.js" defer></script>'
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

def cabeca(slug, titulo, desc, l, css, cartao=None):
    fonte = re.search(r'<link href="https://fonts[^>]+>', ler(ROOT, 'banco/index.html'))[0]
    return lang(f'''<!DOCTYPE html>
<html lang="⟦pt-BR‖en⟧">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
%SEO%{fonte}
<style>
{css}</style>
</head>
<body>
''', l).replace('%SEO%', seo(slug, cartao or tema(slug)[3], desc, l), 1)

def destino(slug, l):
    return url(slug, l).strip('/') + '/index.html' if url(slug, l) != '/' else 'index.html'

def principal(corpo):
    """Põe as seções dentro de <main>, logo depois do bloco de abertura."""
    return corpo.replace('</header>\n', '</header>\n<main>\n', 1).rstrip('\n') + '\n</main>\n'

# --- âncoras dos subtítulos e índice da busca
def ancoras(corpo, js, ids=None):
    """Dá um id a cada <h3>. O inglês recebe os mesmos ids, para a troca de idioma manter o lugar."""
    usados = set(re.findall(r'\bid="([^"]+)"', corpo)) | set(re.findall(r"\$\('([\w-]+)'\)", js))
    novos = []
    def por(m):
        if ids is not None:
            novo = ids[len(novos)]
        else:
            t = unicodedata.normalize('NFD', H.unescape(re.sub('<[^>]+>', '', m[1])).lower())
            palavras = re.findall('[a-z0-9]+', ''.join(c for c in t if not unicodedata.combining(c)))
            base = novo = '-'.join(palavras[:7]) or 'trecho'
            n = 2
            while novo in usados:
                novo, n = f'{base}-{n}', n + 1
            usados.add(novo)
        novos.append(novo)
        return f'<h3 id="{novo}"' + m[0][3:]
    return re.sub(r'<h3(?![^>]*\bid=)[^>]*>(.*?)</h3>', por, corpo, flags=re.S), novos

class Trechos(HTMLParser):
    """Separa o texto da página por título, com a âncora de cada um."""
    FORA = {'nav', 'script', 'style', 'svg', 'button', 'head'}
    COLADO = {'code', 'strong', 'em', 'a', 'b', 'i', 'span', 'abbr', 'sub', 'sup'}
    def __init__(self):
        super().__init__()
        self.fora, self.titulo, self.secao, self.lista = 0, None, '', []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in self.FORA:
            self.fora += 1
        elif tag == 'section':
            self.secao = a.get('id', self.secao)
        elif tag in ('h1', 'h2', 'h3'):
            self.titulo = tag
            self.lista.append(['' if tag == 'h1' else a.get('id', self.secao), '', ''])
        elif tag not in self.COLADO:
            self.handle_data(' ')
    def handle_endtag(self, tag):
        if tag in self.FORA:
            self.fora -= 1
        elif tag == self.titulo:
            self.titulo = None
        elif tag not in self.COLADO:
            self.handle_data(' ')
    def handle_data(self, d):
        if not self.fora and self.lista:
            self.lista[-1][1 if self.titulo else 2] += d

INDICE = {'pt': [], 'en': []}
def indexar(slug, l, html):
    p = Trechos()
    p.feed(html[html.index('<header'):html.index('</main>')])
    junto = lambda x: re.sub(r'\s+', ' ', x).strip()
    # Título preenchido pelo JavaScript fica vazio aqui: o texto dele vai para o trecho anterior.
    for i in range(len(p.lista) - 1, 0, -1):
        if not p.lista[i][1].strip():
            p.lista[i - 1][2] += ' ' + p.lista.pop(i)[2]
    INDICE[l].append({'t': H.unescape(lang(tema(slug)[3], l)), 'u': url(slug, l), 's': [[a, junto(h), junto(x)] for a, h, x in p.lista]})

# --- páginas com modelo
def pagina_modelo(t):
    slug = t[0]
    corpo = ler(TOOLS, f'pages/{slug}.html')
    titulo = re.search(r'<!--title (.*?)-->', corpo)[1]
    desc = re.search(r'<!--desc (.*?)-->', corpo, re.S)[1]
    corpo = re.sub(r'<!--(title|desc) .*?-->\n?', '', corpo, flags=re.S)
    js = ler(TOOLS, 'parts/base.js') + ler(TOOLS, f'pages/{slug}.js') + ler(TOOLS, 'parts/tail.js')
    ids = None
    for l in ('pt', 'en'):
        texto, novos = ancoras(lang(corpo, l), js, ids)
        ids = ids or novos
        if len(ids) != len(novos):
            erros.append(f'{slug}: português e inglês têm números diferentes de subtítulos')
        html = (cabeca(slug, titulo + ' | engineersnail', desc, l, ler(TOOLS, 'parts/style.css')) + header(slug, l)
                + principal(texto) + proximo(slug, l) + lang('<script>\n{\n' + js + '}\n</script>\n</body>\n</html>\n', l))
        gravar(destino(slug, l), html)
        indexar(slug, l, html)

# --- páginas antigas: português é a fonte, inglês vem de en.json
DADOS = json.loads(ler(TOOLS, 'en.json'))

def pagina_antiga(t):
    slug = t[0]
    pt = ler(ROOT, destino(slug, 'pt'))
    pt = re.sub(r'<style>\n\.site\{.*?</style>\n', '', pt, count=1, flags=re.S)
    pt = re.sub(r'<div class="site">.*?</div></div>\n', '', pt, count=1, flags=re.S)
    pt = re.sub(r'<nav class="next".*?</nav>\n', '', pt, count=1, flags=re.S)
    pt = re.sub(r'<!--seo-->.*?<!--/seo-->\n', '', pt, count=1, flags=re.S)
    pt = re.sub(r'<link rel="(alternate|icon)"[^>]*>\n', '', pt)
    pt = pt.replace('<main>\n', '', 1).replace('</main>\n', '', 1)
    if re.search(r'^(@media[^{]*\{)?\.(site|lang)\b', pt, re.M):
        erros.append(f'{slug}: estilo próprio de cabeçalho. Ele fica só em tools/parts/header.css')
    assert pt.count('<body>\n') == 1 and pt.count('<script>\n{') == 1, slug
    corte = pt.rindex('<script>\n{')
    pt = ancoras(pt[:corte], pt[corte:])[0] + pt[corte:]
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
        desc = re.search(r'<meta name="description" content="(.*?)">', h)[1]
        h = h.replace('<link href="https://fonts', seo(slug, t[3], desc, l) + '<link href="https://fonts', 1)
        i, j = h.rindex('<script>\n{'), h.index('</header>\n')
        html = h[:j] + principal(h[j:i]) + proximo(slug, l) + h[i:]
        gravar(destino(slug, l), html)
        indexar(slug, l, html)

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
    desc = '⟦Banco de dados, mensageria, APIs, segurança, deploy e testes, explicados com desenhos animados, exemplos em Java e testes para você mexer.‖Databases, messaging, APIs, security, deploys and testing, explained with animated drawings, Java examples and tests you can play with.⟧'
    frase = '⟦engenharia de software explicada com calma‖software engineering explained calmly⟧'
    for l in ('pt', 'en'):
        gravar(destino('capa', l), cabeca('capa', 'engineersnail: ' + frase, desc, l, css, frase) + header('capa', l) + lang(corpo, l))

for t in TEMAS:
    (pagina_modelo if os.path.exists(os.path.join(TOOLS, f'pages/{t[0]}.html')) else pagina_antiga)(t)
capa()

# --- arquivos para os mecanismos de busca
def busca():
    linhas = []
    for slug in ['capa'] + [t[0] for t in TEMAS]:
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{SITE}{url(slug, k)}"/>' for c, k in (('pt-BR', 'pt'), ('en', 'en'), ('x-default', 'en')))
        linhas += [f'<url><loc>{SITE}{url(slug, l)}</loc>{alts}</url>' for l in ('pt', 'en')]
    gravar('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + '\n'.join(linhas) + '\n</urlset>\n')
    gravar('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    gravar('site.webmanifest', json.dumps({'name': 'engineersnail', 'short_name': 'engineersnail', 'start_url': '/', 'display': 'browser',
           'background_color': '#faf9f5', 'theme_color': '#191917',
           'icons': [{'src': f'/icon-{n}.png', 'sizes': f'{n}x{n}', 'type': 'image/png'} for n in (192, 512)]}, indent=1) + '\n')
    fonte = re.search(r'<link href="https://fonts[^>]+>', ler(ROOT, 'banco/index.html'))[0]
    gravar('404.html', f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Página não encontrada | engineersnail</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{fonte}
<style>
{ler(TOOLS, 'parts/style.css')}.perdido{{min-height:78vh;display:grid;align-content:center}}.perdido img{{display:block;width:170px;margin-bottom:24px}}.perdido a{{color:#191917;font-weight:600;display:inline-block;padding:10px 0}}
</style>
</head>
<body>
{header('capa', 'pt')}<main class="band hero perdido"><div><img src="/favicon.svg" alt="">
<h1>Este caminho não leva a lugar nenhum</h1>
<p>O endereço mudou ou nunca existiu. <a href="/">Ver todos os temas</a></p>
<p lang="en">This page doesn't exist. <a href="/en">See all topics</a></p></div></main>
</body>
</html>
''')
busca()
gravar('busca.js', ler(TOOLS, 'parts/busca.js'))
for l in INDICE:
    gravar(f'busca/{l}.json', json.dumps(INDICE[l], ensure_ascii=False, separators=(',', ':')) + '\n')
if erros:
    sys.exit('Corrija antes de publicar:\n- ' + '\n- '.join(dict.fromkeys(erros)))
print(f'{len(TEMAS)} temas montados em português e inglês.')
