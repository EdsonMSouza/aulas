"""Confere o site antes do commit. Uso: python scripts/verificar.py

Depois de alterar css/aulas.css ou js/aulas.js, use antes:
    python scripts/verificar.py --atualizar
Isso muda a versão nos links (?v=...), para que o navegador não use a cópia antiga.
"""
import hashlib
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTAS = ("slides", "materiais", "planos")  # três documentos por aula
erros = []

paginas = [RAIZ / "index.html"] + [p for d in ("pages",) + PASTAS for p in sorted((RAIZ / d).glob("*.html"))]
modulo = (RAIZ / "pages" / "modulo.html").read_text(encoding="utf-8")

# A versão nos links acompanha o conteúdo do CSS e do JavaScript.
versoes = {}
for arq in ("css/aulas.css", "js/aulas.js"):
    dados = (RAIZ / arq).read_bytes().replace(b"\r\n", b"\n")
    versoes[arq] = hashlib.sha256(dados).hexdigest()[:8]
for p in paginas + sorted((RAIZ / "modelos").glob("*.html")):
    original = p.read_bytes().decode("utf-8")
    novo = original
    for arq, v in versoes.items():
        novo = re.sub(re.escape(arq) + r'(\?v=\w+)?"', f'{arq}?v={v}"', novo)
    if novo != original:
        if "--atualizar" in sys.argv:
            p.write_bytes(novo.encode("utf-8"))
        else:
            erros.append(f"{p.relative_to(RAIZ).as_posix()}: versão desatualizada, execute com --atualizar")

# Cada aula tem os três documentos e aparece na página do módulo.
aulas = {p.name for d in PASTAS for p in (RAIZ / d).glob("aula-*.html")}
for nome in sorted(aulas):
    for d in PASTAS:
        if not (RAIZ / d / nome).exists():
            erros.append(f"{d}/{nome}: arquivo ausente")
        if f'href="../{d}/{nome}"' not in modulo:
            erros.append(f"pages/modulo.html: falta o link para {d}/{nome}")

for p in paginas:
    t = p.read_text(encoding="utf-8")
    nome = p.relative_to(RAIZ).as_posix()
    ids = set(re.findall(r'\bid="([^"]+)"', t))
    for alvo in re.findall(r'(?:href|src)="([^"]+)"', t):
        if re.match(r"(https?:|data:|mailto:)", alvo):
            continue
        arq, _, ancora = alvo.partition("#")
        arq = arq.split("?")[0]
        if arq and not (p.parent / arq).exists():
            erros.append(f"{nome}: link quebrado para {alvo}")
        if not arq and ancora and ancora not in ids:
            erros.append(f"{nome}: âncora inexistente #{ancora}")
    if re.search("[\u2013\u2014]", t):
        erros.append(f"{nome}: contém travessão")
    if re.search(r"\[(preencher|Título|N|data|a|b|comando)[\]\s]|Aula NN", t):
        erros.append(f"{nome}: restou texto do modelo")
    if p.parent.name == "planos" and len(re.findall(r"<h2[^>]*>\d+\. ", t)) != 12:
        erros.append(f"{nome}: o plano deve ter 12 seções numeradas")

print("\n".join(erros) if erros else f"Tudo certo: {len(aulas)} aula(s), {len(paginas)} páginas conferidas.")
sys.exit(bool(erros))
