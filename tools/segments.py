"""Separa os textos traduzíveis de uma página: trechos entre tags de bloco e atributos."""
import re
INLINE = r'strong|em|code|a|br|wbr|b'
BLOCK = re.compile(r'(<style>.*?</style>|<script>.*?</script>|<!DOCTYPE[^>]*>|</?(?!(?:' + INLINE + r')\b)[a-zA-Z][^>]*>)', re.S)
ATTR = re.compile(r'((?:aria-label|alt|content)=")([^"]+)(")')
def parts(html):
    return BLOCK.split(html)
def translatable(t):
    return re.search(r'[A-Za-zÀ-ú]', re.sub(r'<[^>]+>', '', t)) is not None
