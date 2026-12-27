"""Gera a versão em inglês (pasta en/) a partir das páginas em português e de tools/en.json.

Uso: python3 tools/build_en.py
Falha se algum texto novo ainda não tiver tradução.
"""
import json, os, re, sys
from segments import parts, translatable, BLOCK, ATTR

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
# página em português: (endereço em português, arquivo em inglês, endereço em inglês)
PAGES = {
    'index.html': ('/', 'en/index.html', '/en'),
    'banco/index.html': ('/banco', 'en/database/index.html', '/en/database'),
    'observabilidade/index.html': ('/observabilidade', 'en/observability/index.html', '/en/observability'),
    'cqrs/index.html': ('/cqrs', 'en/cqrs/index.html', '/en/cqrs'),
}
data = json.load(open(os.path.join(ROOT, 'tools/en.json'), encoding='utf-8'))
T, S = data['texts'], data['scripts']
missing = []

def tr(t):
    if t not in T:
        missing.append(t)
    return T.get(t, t)

def script(s):
    for pt in sorted(S, key=len, reverse=True):
        s = s.replace(pt, S[pt])
    left = [l for l in s.splitlines() if re.search('[ãçõéíáêóúÁÉÍÓ]', l)]
    missing.extend(left)
    return s

for src, (url_pt, dst, url_en) in PAGES.items():
    html = open(os.path.join(ROOT, src), encoding='utf-8').read()
    before, lang, after = re.split(r'(<div class="lang".*?</div>)', html, flags=re.S)
    lang = (f'<div class="lang" role="group" aria-label="Language"><a href="{url_pt}" hreflang="pt-BR" lang="pt-BR" '
            'aria-label="Português" onclick="this.hash=location.hash">PT</a><span aria-current="true" aria-label="English">EN</span></div>')
    out = []
    for chunk in (before, None, after):
        if chunk is None:
            out.append(lang)
            continue
        for p in parts(chunk):
            if p.startswith('<script'):
                p = script(p)
            elif p.startswith('<style'):
                pass
            elif BLOCK.fullmatch(p):
                if 'viewport' not in p:
                    p = ATTR.sub(lambda m: m[1] + tr(m[2]) + m[3], p)
            elif translatable(p):
                p = p.replace(p.strip(), tr(p.strip()))
            out.append(p)
    page = ''.join(out).replace('<html lang="pt-BR">', '<html lang="en">')
    for pt, _, en in PAGES.values():
        page = re.sub(rf'(<a(?: class="\w+")? href="){pt}(#[\w-]+)?"(?! hreflang)', lambda m, en=en: m[1] + en + (m[2] or '') + '"', page)
    path = os.path.join(ROOT, dst)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(page)
if missing:
    sys.exit('Sem tradução em tools/en.json:\n- ' + '\n- '.join(dict.fromkeys(missing)))
print('Páginas em inglês geradas.')
