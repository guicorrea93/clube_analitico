"""Data e rodada da RSSSF nos jogos das ligas regionais de 2000 a 2005 (revisão de 23/12/2026, NZL2-006).

O pacote tem os jogos pela matriz do Ultimate NZ Soccer, sem data nem rodada; as páginas da temporada da RSSSF (nzYY.html,
em data/coleta/nzl-1/rsssf/) trazem as ligas das federações rodada a rodada. Um jogo da RSSSF só dá a data e a rodada ao
jogo do pacote quando: os dois nomes casam com clubes do mesmo grupo do pacote naquele ano (pelo nome ou por um nome de
fonte do clube; "2nds"/"B"/"Res" só com o time B), o pacote tem o confronto com o mesmo mando e o mesmo placar, e o jogo
do pacote ainda não tem data. Placar diferente não muda nada (a tabela da RSSSF bate com o pacote; as diferenças são, na
maioria, erros de cópia na própria RSSSF: revisao/NZL2/rsssf_jogos.txt).

Uso: completar(ano, jogos, nomes) com os dicts de jogos do importar.py (campos fase, grupo, m, v, gm, gv, data); devolve
quantos jogos ganharam a data.
"""
from __future__ import annotations

import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import rsssf_oce  # noqa: E402

RSSSF = AQUI.parent.parent / "data" / "coleta" / "nzl-1" / "rsssf"
ANOS = range(2000, 2006)
FASE = "Ligas regionais"


def _sim(a: str, b: str) -> float:
    a, b = rsssf_oce.chave(a), rsssf_oce.chave(b)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    if a.startswith(b + " ") or b.startswith(a + " "):
        return 0.92
    return SequenceMatcher(None, a, b).ratio()


# abreviações da RSSSF nas ligas regionais (revisão de 29/12/2026, RC5-423): "Fencibles Utd", "Glenfield Rov", "Otago Uni",
# "Wanganui Ath", "Nelson Sub B", "Dunedin Tech", "Chch City", "Oly Wellington", "Mt Wellington"
_EXPANDE = {"utd": "united", "u": "united", "rov": "rovers", "uni": "university", "univ": "university", "ath": "athletic",
            "sub": "suburbs", "tech": "technical", "t": "technical", "chch": "christchurch", "mt": "mount", "oly": "olympic",
            "nthn": "northern", "nth": "north"}   # "Nthn Hearts" (RC5-451), "Nth Wellington"


def _abrev(nome: str, clube: str) -> bool:
    """O nome da RSSSF é uma abreviação do nome do clube, palavra a palavra: a palavra igual, o começo dela ("Hamilton W" =
    Hamilton Wanderers, "E Suburbs" = Eastern Suburbs), a forma longa de _EXPANDE ou a sigla de várias palavras em
    maiúsculas ("ECB" = East Coast Bays, "PN Marist" = Palmerston North Marist, "Havelock NW" = Havelock North Wanderers).
    As palavras do clube que sobram no fim não contam ("Napier" = Napier City Rovers): por isso quem chama só aceita o
    casamento quando um único clube do ano serve."""
    r = [(w, w.isupper() and len(w) > 1) for w in re.sub(r"[^A-Za-z0-9 ]+", " ", nome).split()]
    c = rsssf_oce.chave(clube).split()
    if not r or not c:
        return False

    def anda(i: int, k: int) -> bool:
        if i == len(r):
            return k > 0
        w, sigla = r[i]
        lw = w.lower()
        if sigla and k + len(w) <= len(c) and all(c[k + x].startswith(lw[x]) for x in range(len(w))) and anda(i + 1, k + len(w)):
            return True
        if k < len(c) and (c[k] == lw or c[k].startswith(lw) or _EXPANDE.get(lw) == c[k]) and anda(i + 1, k + 1):
            return True
        return False
    return anda(0, 0)


def completar(ano: int, jogos: list[dict], nomes: dict) -> int:
    pag = RSSSF / f"nz{ano % 100:02d}.html"
    if ano not in ANOS or not pag.exists():
        return 0
    grupo_de: dict[str, str] = {}
    por_par: dict[tuple, list[dict]] = {}
    for d in jogos:
        if d["fase"] != FASE or d.get("data"):
            continue
        grupo_de[d["m"]], grupo_de[d["v"]] = d["grupo"], d["grupo"]
        por_par.setdefault((d["grupo"], d["m"], d["v"]), []).append(d)
    cache: dict[str, str | None] = {}

    def mapa(nome: str) -> str | None:
        if nome in cache:
            return cache[nome]
        n = re.sub(r"\s*\((n|2nds)\)", lambda m: " 2nds" if m[1] == "2nds" else "", nome)
        reserva = bool(re.search(r"(?i)\s(2nds|b|res|reserves)\.?$", n))
        base = re.sub(r"(?i)\s+(2nds|b|res|reserves)\.?$", "", n)
        melhor, nota = None, 0.0
        for c in grupo_de:
            if c.endswith(" B") != reserva:
                continue
            cb = re.sub(r" [BC]$", "", c)
            outros = [k.split(":", 1)[1] for k in nomes.get(c, {})]
            s = max([_sim(base, cb)] + [_sim(base, x) for x in outros])
            if s > nota:
                melhor, nota = c, s
        if nota < 1.0:
            # a abreviação da RSSSF, só quando um único clube do ano serve (RC5-423); ela vale antes da semelhança, que dava
            # "Western S" ao Western AFC (o "Western" é começo de "Western S"; revisão de 30/12/2026, RC5-451)
            serve = {c for c in grupo_de if c.endswith(" B") == reserva and any(
                _abrev(base, x) for x in [re.sub(r" [BC]$", "", c)] + [k.split(":", 1)[1] for k in nomes.get(c, {})])}
            if len(serve) == 1:
                melhor, nota = serve.pop(), 0.9
        cache[nome] = melhor if nota >= 0.9 else None
        return cache[nome]

    ls = rsssf_oce.texto(pag)
    if (sc := rsssf_oce.secao_chatham(ls)):
        # sem a seção da Chatham Cup (as linhas ficam em branco, para a numeração não mudar): o jogo da copa, sem data e com
        # a nota do intervalo ("Played May 17 to May 19", nz02), casava com o da liga (revisão de 29/12/2026)
        ls[sc[0]:sc[1]] = [""] * (sc[1] - sc[0])
    js, _ = rsssf_oce.ler(ls, ano)
    n = 0
    for j in js:
        # o jogo debaixo de um intervalo ("Round 3 [Mar 25-26]") fica sem data, com a rodada e a nota (D-228, 25/12/2026)
        intervalo = re.search(r"data entre [^()]*\(a página dá só o intervalo\)(?:; data incerta \(a página: \"[^\"]*\"\))?", j.nota or "")
        if j.gm is None or not (j.data or intervalo):
            continue
        h, a = mapa(j.mandante), mapa(j.visitante)
        if not h or not a or h == a or grupo_de[h] != grupo_de[a]:
            continue
        cand = [d for d in por_par.get((grupo_de[h], h, a), []) if not d.get("data") and not d.get("_rsssf")
                and (d["gm"], d["gv"]) == (j.gm, j.gv)]
        if not cand:
            continue
        d = cand[0]
        d["_rsssf"] = True
        if j.data:
            d["data"] = j.data
        if j.rodada:
            d["rodada"] = j.rodada
        d["fonte"] = "Ultimate NZ Soccer + RSSSF"
        d["fonte_id"] += f"|rsssf:{pag.stem}:{j.linha + 1}"
        if j.data:
            d["obs"].append("data" + (" e rodada" if j.rodada else "") + " da RSSSF")
        else:
            d["obs"].append(("rodada da RSSSF; " if j.rodada else "") + intervalo.group(0))
        n += 1
    return n
