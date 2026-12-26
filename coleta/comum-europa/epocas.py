"""Nomes de época (D-03) a partir dos nomes com que o clube aparece em cada temporada numa fonte (a tabela da Wikipédia, a
da RSSSF), para o "epoca:<nome>:<faixa>" do nomes_fonte do clubes.csv (o painel mostra o nome da época nas telas de edição).

Revisão de 26/12/2026 (URS1-006, KAZ1-019, GEO1-004, BLR1-004, ARM1-012, MDA1-004): a epocas() do geo-1 e do kaz-1
descartava todo nome que contém a chave ou está contido nela ("Aktobe-Lento" contém "Aktobe": descartado; "Bolat" está
contido em "Shakhter-Bulat": descartado), e várias ligas tinham o EPOCAS vazio (a urs-1 mostrava o campeão de 1984 como
"Zenit Saint Petersburg"). A regra certa: o nome da temporada é nome de época quando
  (a) TRAZ ALGUMA PALAVRA NOVA, que não é da chave, nem da cidade de hoje, nem genérica (FC, FK, SK...), nem a mesma
      palavra em outra transliteração (Dinamo/Dynamo, Kairat/Kayrat, Moskva/Moscow, Don/Donu), ou
  (b) NÃO TEM A PALAVRA PRINCIPAL da chave (a 1ª palavra não genérica do nome de exibição: "Shakhter" em "Shakhter-Bulat",
      "Caspiy" em "Caspiy"): o clube jogava com outro nome ("Bolat", "Aktau").
Assim:
  "Zenit Leningrad"  x "Zenit Saint Petersburg"   -> época (palavra nova)     "Zenit"  x "Zenit Saint Petersburg" -> não
  "Aktobe-Lento"     x "Aktobe"                   -> época (palavra nova)     "Shakhter" x "Shakhter Karagandy"   -> não
  "Bolat"            x "Shakhter-Bulat"           -> época (sem "Shakhter")   "Zhenis Astana" x "Zhenis" (Astana) -> não
  "Aktau"            x "Caspiy" (Aktau)           -> época (sem "Caspiy")     "Dinamo Kiev" x "Dynamo Kyiv"       -> não
  "Dnipro Dnipropetrovsk" x "Dnipro" (Dnipro)     -> época (o nome antigo da cidade)
  "SKA Rostov-na-Donu" x "SKA Rostov-on-Don"      -> não (transliteração da cidade)

Uso no importador (no lugar da epocas() local):
    import epocas
    EPOCAS.update(epocas.epocas(NOME_TABELA, exibicao=clubes.exibicao, cidades=lambda c: [clubes.cidade(c)],
                                ordem=TEMPORADAS_ORDEM.get))
com NOME_TABELA = {chave: {temporada: nome na tabela}} (o nome da 1ª tabela da temporada, como o geo-1 e o kaz-1 já
montam; na urs-1, a tabela da RSSSF ou da Wikipédia). O resultado tem a forma do EPOCAS: {nome de exibição: [(nome, 1ª
temporada, última), ...]}; nomes_fonte(faixas) dá as entradas "epoca:...". Para o EPOCAS escrito à mão,
e_nome_de_epoca() confere cada entrada. Confira a lista: a fonte às vezes escreve o nome de hoje numa grafia muito
diferente (fica como época; tire à mão com `ignorar`).
"""
from __future__ import annotations

import re
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from typing import Callable, Iterable

GENERICOS = {"fc", "fk", "sk", "sc", "ac", "cf", "cd", "pfc", "pfk", "fsk", "ofk", "nk", "ks", "klub", "club", "clube", "de",
             "the", "football", "futbol", "futbolny", "sport", "sportiv", "sportivo", "cs", "afc", "if", "bk", "ik", "fbk",
             "tj", "sv", "vfb", "vfl", "tsv", "us", "as", "ss", "rc", "ca", "ud", "sd", "rcd", "cp", "gd", "fcm", "mfk",
             "saint", "sankt", "san", "st", "city", "town"}


def _palavras(s: str) -> list[str]:
    """As palavras do nome, sem acento e sem caixa; sem as genéricas e as de 1-2 letras ("na", "on": Rostov-na-Donu),
    menos os números ("93" em "Dinamo-93")."""
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\([^)]*\)", " ", s)            # "(1938)", "(Shymkent)": o desempate da chave não é nome
    s = re.sub(r"['`’.]", "", s)
    return [p for p in re.split(r"[^a-z0-9]+", s) if p and p not in GENERICOS and (len(p) > 2 or p.isdigit())]


def _esqueleto(p: str) -> str:
    """A palavra sem as diferenças comuns de transliteração (y/i/j, k/c/q, w/v, kh/h, letras dobradas)."""
    p = p.replace("kh", "h").replace("ph", "f").replace("y", "i").replace("j", "i").replace("q", "k").replace("c", "k")
    p = p.replace("w", "v")
    return re.sub(r"(.)\1+", r"\1", p)


def _mesma(a: str, b: str, limiar: float) -> bool:
    if a == b:
        return True
    ea, eb = _esqueleto(a), _esqueleto(b)
    if ea == eb:
        return True
    if a.isdigit() or b.isdigit():
        return False
    curto, longo = sorted((ea, eb), key=len)
    if len(curto) >= 3 and longo.startswith(curto) and len(longo) - len(curto) <= 2:   # "don"/"donu", "kiev"/"kievi"
        return True
    if len(curto) < 3:
        return False
    # (com 3 letras no esqueleto, "kiev"/"kyiv" -> "kiev"/"kiv", só com a semelhança mais alta)
    return SequenceMatcher(None, ea, eb).ratio() >= (limiar if len(curto) >= 4 else max(limiar, 0.85))


def palavras_novas(nome: str, chave: str, cidades: Iterable[str] = (), limiar: float = 0.75) -> list[str]:
    """As palavras do nome que não são da chave, nem da cidade de hoje, nem genéricas, nem transliteração de uma delas."""
    conhecidas = _palavras(chave) + [p for c in cidades if c for p in _palavras(c)]
    return [p for p in _palavras(nome) if not any(_mesma(p, q, limiar) for q in conhecidas)]


def falta_principal(nome: str, chave: str, limiar: float = 0.75) -> str | None:
    """A palavra principal da chave (a 1ª não genérica) quando o nome não a tem; senão None."""
    k = _palavras(chave)
    if not k:
        return None
    return None if any(_mesma(k[0], p, limiar) for p in _palavras(nome)) else k[0]


def e_nome_de_epoca(nome: str, chave: str, cidades: Iterable[str] = (), limiar: float = 0.75) -> bool:
    """O nome é de época (D-03): traz palavra nova ou não tem a palavra principal da chave. "chave" é o nome de exibição
    de hoje (o que o painel mostra); "cidades", a cidade de hoje e as formas dela (a do cadastro, em português, e a da
    exibição, quando houver)."""
    return bool(palavras_novas(nome, chave, cidades, limiar)) or falta_principal(nome, chave, limiar) is not None


def _igual(a: str, b: str) -> bool:
    """Mesmo nome em outra grafia ("Moldova Chisinau" e "Moldova Chișinău"; "Krylya Sovetov Kuibyshev" e "Krylia Sovetov
    Kuybyshev"): junta na mesma faixa."""
    return [_esqueleto(p) for p in _palavras(a)] == [_esqueleto(p) for p in _palavras(b)]


def faixas(por_temporada: dict[str, str], chave: str, cidades: Iterable[str] = (),
           ordem: Callable[[str], object] | None = None, limiar: float = 0.75,
           ignorar: Iterable[str] = ()) -> list[tuple[str, str, str]]:
    """[(nome, 1ª temporada, última)] dos nomes de época de UM clube, em faixas de temporadas seguidas DO CLUBE (a
    temporada em que ele não jogou a liga não quebra a faixa; uma temporada com o nome de hoje quebra). As grafias do
    mesmo nome se juntam, com a mais usada na faixa. `ignorar`: nomes que não são de época (a conferência à mão)."""
    cidades, ignorar = list(cidades), set(ignorar)
    ts = sorted(por_temporada, key=ordem) if ordem else list(por_temporada)
    res: list[list] = []
    for i, t in enumerate(ts):
        n = (por_temporada[t] or "").strip()
        if not n or n in ignorar or not e_nome_de_epoca(n, chave, cidades, limiar):
            continue
        if res and _igual(res[-1][0][0], n) and res[-1][3] == i - 1:
            res[-1][0].append(n)
            res[-1][2], res[-1][3] = t, i
        else:
            res.append([[n], t, t, i])
    return [(Counter(ns).most_common(1)[0][0], a, b) for ns, a, b, _ in res]


def epocas(nome_tabela: dict[str, dict[str, str]], exibicao: Callable[[str], str] = lambda c: c,
           cidades: Callable[[str], Iterable[str]] = lambda c: (), ordem: Callable[[str], object] | None = None,
           limiar: float = 0.75, ignorar: dict[str, Iterable[str]] | None = None) -> dict[str, list[tuple[str, str, str]]]:
    """O EPOCAS da liga: {nome de exibição: [(nome, 1ª temporada, última), ...]} a partir de {chave: {temporada: nome
    na fonte}}. Compara com o nome de EXIBIÇÃO (o que o painel mostra), com a chave e com a cidade do clube.
    ignorar: {nome de exibição: [nomes que não são de época]}."""
    res = {}
    for c, por_t in nome_tabela.items():
        ex = exibicao(c)
        cid = list(cidades(c) or ()) + ([c] if c != ex else [])   # (as palavras da chave contam como nome de hoje)
        fx = faixas(por_t, ex, cid, ordem, limiar, (ignorar or {}).get(ex, ()))
        if fx:
            res[ex] = fx
    return res


def nomes_fonte(faixas_: list[tuple[str, str, str]]) -> list[str]:
    """As entradas "epoca:<nome>:<1ª>-<última>" (ou "epoca:<nome>:<temporada>") para o nomes_fonte do clubes.csv."""
    return [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}" for n, a, b in faixas_]
