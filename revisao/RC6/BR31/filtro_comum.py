"""BR31: ligação aproximada nome da página -> clube (norm, liga), usada por filtro.py e geral.py."""
import re, unicodedata


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)|\*|\[.*?\]", " ", s)
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def liga(nome, clubes, mapa):
    k = norm(nome)
    if k in mapa:
        return mapa[k]
    porn = {norm(c): c for c in clubes}
    if k in porn:
        return porn[k]
    for kk, c in porn.items():
        if k and (kk.startswith(k) or k.startswith(kk) or k.split()[0] == kk.split()[0] and len(k.split()[0]) > 3):
            return c
    return None


