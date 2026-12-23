# Leitura do painel local (painel/dados/<slug>.js), que é igual ao do site em 23/12 (md5 conferido). Só leitura.
import json, os
from pacotes import RAIZ

_cache = {}


def dados(slug):
    if slug not in _cache:
        s = open(os.path.join(RAIZ, "painel", "dados", slug + ".js"), encoding="utf-8").read()
        _cache[slug] = json.loads(s[s.index("{"):s.rindex("}") + 1])
    return _cache[slug]


def edicao(slug, ano):
    return [e for e in dados(slug)["EDS"] if str(e["id"]) == str(ano) or (str(e["ano"]) == str(ano) and not e.get("t"))]


def tab(slug, ano):
    return [(t[0], t[1], t[2], t[-1]) for e in edicao(slug, ano) for t in e["tab"]]


def njogos(slug, ano):
    return [e["j"] for e in edicao(slug, ano)]
