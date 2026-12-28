"""Gera snail-dark.svg, o caracol para fundos escuros: antenas claras e contorno externo cinza."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
px = re.search(r'const px=`(.*?)`', open(os.path.join(ROOT, 'tools/parts/tail.js'), encoding='utf-8').read(), re.S)[1].split('\n')
px = [l.ljust(23, '.') for l in px]
W, H = 23, 18
COR = dict(h='#8fc4e0', c='#245f7c', l='#4f93b5', b='#f4dc9b', w='#fffefa', p='#e98f8f')
ponto = lambda x, y: px[y][x] if 0 <= y < H and 0 <= x < W else '.'
fora, fila = {(-1, -1)}, [(-1, -1)]
while fila:
    x, y = fila.pop()
    for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if -1 <= q[0] <= W and -1 <= q[1] <= H and q not in fora and ponto(*q) == '.':
            fora.add(q); fila.append(q)

def svg(contorno):
    d = {}
    for y in range(H):
        for x in range(W):
            c = ponto(x, y)
            if c == '.':
                continue
            if c != 'o':
                f = COR[c]
            elif (y < 4 and x in (16, 20)) or (x, y) == (16, 4):
                f = COR['b']
            else:
                borda = any(q in fora for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
                f = contorno if borda else '#191917'
            d.setdefault(f, []).append(f'M{x} {y}h1v1h-1z')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -2.5 23 23" shape-rendering="crispEdges">'
            + ''.join(f'<path fill="{k}" d="{"".join(v)}"/>' for k, v in d.items()) + '</svg>\n')

if __name__ == '__main__':
    open(os.path.join(ROOT, 'snail-dark.svg'), 'w').write(svg('#4f4c44'))
