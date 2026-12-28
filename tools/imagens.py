"""Gera as imagens de compartilhamento (og/<idioma>/<tema>.png) e os ícones.

Uso: python3 tools/imagens.py   (precisa de: pip install playwright pillow; playwright install chromium)
Rode ao criar um tema ou mudar o título dele, antes de tools/build.py.
"""
import base64, io, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from themes import TEMAS, CATEGORIAS
from PIL import Image
from playwright.sync_api import sync_playwright
TOOLS = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(TOOLS)
ler = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
lang = lambda x, l: re.sub(r'⟦(.*?)‖(.*?)⟧', lambda m: m[1 if l == 'pt' else 2], x, flags=re.S)
b64 = lambda p: base64.b64encode(open(os.path.join(ROOT, p), 'rb').read()).decode()
SNAIL = 'data:image/svg+xml;base64,' + b64('favicon.svg')
CSS = ler('tools/parts/style.css') + ler('tools/parts/home.css') + f'''
@font-face{{font-family:"Source Serif 4";font-weight:600;src:url(data:font/woff2;base64,{b64('tools/fonts/source-serif-4-latin-600-normal.woff2')})}}
:root{{color-scheme:light}}body{{width:1200px;height:630px;background:#d97757;color:#191917;overflow:hidden;display:grid;grid-template-rows:1fr 104px}}
.c{{display:grid;align-items:center;padding:0 64px;gap:52px}}.c.t{{grid-template-columns:1fr 500px}}
.k{{font:600 27px/1 Inter;margin:0 0 22px}}h1{{font-size:64px;line-height:1.08;margin:0}}h1.g{{font-size:54px}}
.tema{{display:block;background:#faf9f5;border:0;border-radius:14px;padding:46px 28px}}.tema svg{{max-width:none}}
.f{{background:#191917;color:#faf9f5;display:flex;align-items:center;justify-content:space-between;padding:0 64px;font:600 34px "Source Serif 4"}}.f span{{font:500 25px Inter;color:#d9d3c4}}
.home h1{{font-size:82px;max-width:15ch}}.home .c{{grid-template-columns:1fr 400px}}.home img{{width:400px}}.m{{display:flex;align-items:center;gap:18px}}.m img{{width:62px;margin-top:-8px}}'''

def pagina(l, t):
    pe = lang('<div class="f"><div class="m"><img src="/dark" alt="">engineersnail</div><span>⟦Explicado com desenhos animados‖Explained with animated drawings⟧</span></div>', l).replace('/dark', 'data:image/svg+xml;base64,' + b64('snail-dark.svg'))
    if t is None:
        corpo = f'<div class="c"><h1>⟦Engenharia de software, explicada com calma‖Software engineering, explained calmly⟧</h1><img src="{SNAIL}"></div>'
    else:
        titulo = lang(t[3], l)
        corpo = (f'<div class="c t"><div><p class="k">{CATEGORIAS[t[2]]}</p><h1 class="{"g" if len(titulo) > 44 else ""}">{titulo}</h1></div>'
                 f'<div class="tema">{ler(f"tools/parts/art-{t[0]}.svg")}</div></div>')
    return f'<!DOCTYPE html><meta charset="utf-8"><style>{CSS}</style><body class="{"" if t else "home"}">{lang(corpo, l)}{pe}'

with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport={'width': 1200, 'height': 630}, color_scheme='light')
    for l in ('pt', 'en'):
        os.makedirs(os.path.join(ROOT, 'og', l), exist_ok=True)
        for t in [None] + TEMAS:
            g.set_content(pagina(l, t)); g.evaluate('document.fonts.ready'); g.wait_for_timeout(80)
            over = g.evaluate("[document.querySelector('h1').scrollWidth>document.querySelector('h1').clientWidth+1,document.querySelector('.c').scrollHeight>527]")
            im = Image.open(io.BytesIO(g.screenshot())).convert('RGB').quantize(128, dither=Image.Dither.NONE)
            destino = os.path.join(ROOT, 'og', l, (t[0] if t else 'capa') + '.png'); im.save(destino)
            if any(over): print('Texto apertado:', destino)
    def icone(n, margem):
        q = b.new_page(viewport={'width': n, 'height': n})
        q.set_content(f'<body style="margin:0;background:#d97757;display:grid;place-items:center;height:{n}px"><img src="{SNAIL}" width="{int(n*(1-margem))}">')
        q.wait_for_timeout(80); x = Image.open(io.BytesIO(q.screenshot())).convert('RGB'); q.close(); return x
    icone(180, .16).save(os.path.join(ROOT, 'apple-touch-icon.png'))
    for n in (192, 512): icone(n, .16).save(os.path.join(ROOT, f'icon-{n}.png'))
    icone(192, .04).save(os.path.join(ROOT, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
print('Imagens geradas.')
