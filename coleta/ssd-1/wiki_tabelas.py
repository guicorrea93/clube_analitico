"""Wikipédia do campeonato do Sudão do Sul (data/coleta/ssd-1/wikipedia/):
- tabelas(temporada): a tabela final do artigo de temporada em inglês ("2024–25 South Sudan Premier League", a 2025 da
  RSSSF: 3ª fonte da tabela). A do "2025–26" fica de fora: o artigo parou em 11/03/2026, com 20 rodadas ("updated 11 March
  2026"), e não é a tabela final;
- campeoes(): a lista "Palmarès" do artigo fr "Championnat du Soudan du Sud de football" (2012 a 2026, a única que cobre
  todas as edições do pacote: a 2ª fonte do campeão; o "2012" é a 2011/12, fora do pacote, e o "2026" é a 2025/26);
- outras_listas(): as listas en ("Previous winners" do "South Sudan National League", até 2023, e "Champions by Club" do
  "South Sudan Premier League", 2024/25 e 2025/26) e pt ("Lista de Campeões" do "Campeonato Sul-Sudanês de Futebol", até
  2021), para o relatório dizer onde divergem;
- artilheiros(): nenhum. A lista "Top goalscorers" do artigo en da Premier League (2024-25: Christopher Kirrya, Koryom, 24;
  2025-26: George Rodrigue, Jamus, 23) é a única fonte: a RSSSF não dá artilheiro (COD1-009: só os de duas fontes).
"""
from __future__ import annotations

import re

from baixar_wikipedia import PASTA, arquivo


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"<small>.*?</small>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Ficheiro|Fichier):[^\]]*\]\]", "", c)   # ícone de taça ao lado do nome
    # atributos da célula antes do "|" ('align="left" style="background-color:#FBCEB1"|', "align=center|")
    c = re.sub(r"^\s*(?:[a-z-]+\s*=\s*(?:\"[^\"]*\"|[^\s|\"]+)\s*)+\|(?!\|)", "", c)
    c = re.sub(r"\{\{(?:center|nowrap|small)\|([^{}]*)\}\}", r"\1", c)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    c = re.sub(r"<[^>]+>", "", c)
    c = re.sub(r"\s*\(\d+\)\s*$", "", c.strip())   # a contagem de títulos, "Atlabara FC (3)"
    return re.sub(r"\s+", " ", c).strip()


def _sports_table(t: str) -> list[list[dict]]:
    saida = []
    for bloco in re.findall(r"\{\{\s*#invoke:\s*Sports table.*?\n\}\}", t, flags=re.S | re.I):
        ordem = re.search(r"\|\s*team_order\s*=\s*([^\n|]+)", bloco)
        if ordem:
            times = [x.strip() for x in ordem.group(1).split(",")]
        else:   # "|team1=JAM |team2=KAT ..." (a ordem é a do número)
            times = [x for _, x in sorted((int(n), x) for n, x in re.findall(r"\|\s*team(\d+)\s*=\s*(\w+)", bloco))]
        val = lambda campo, x: int(m.group(1)) if (m := re.search(rf"\|\s*{campo}_{re.escape(x)}\s*=\s*(-?\d+)", bloco)) else 0
        linhas = []
        for x in times:
            nm = re.search(rf"\|\s*name_{re.escape(x)}\s*=\s*(\[\[[^\]]*\]\]|[^|\n]*)", bloco)
            nome = _limpa(nm.group(1)) if nm else x
            v, e, d, gp, gc = val("win", x), val("draw", x), val("loss", x), val("gf", x), val("ga", x)
            linhas.append({"nome": nome, "j": v + e + d, "v": v, "e": e, "d": d, "gp": gp, "gc": gc,
                           "pts": v * 3 + e + val("adjust_points", x)})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


# temporadas cujo artigo não tem a tabela final (só a de uma rodada no meio)
TABELA_PARCIAL = {"2025/26": "o artigo parou em 11/03/2026 (20 rodadas)"}


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada (só a 2025 tem a tabela final)."""
    arq = arquivo(temporada, "en")
    if temporada in TABELA_PARCIAL or not arq.exists():
        return []
    return _sports_table(arq.read_text(encoding="utf-8"))


def _linhas(t: str) -> list[list[str]]:
    """Células de cada linha das tabelas de um artigo ("|-" separa as linhas; "|" ou "||" as células)."""
    saida = []
    for r in t.split("\n|-")[1:]:
        r = r.split("\n|}")[0]
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + r.split("\n", 1)[-1]) if c.strip()]
        saida.append([c for c in cel if c])
    return saida


def _ler(nome: str) -> str:
    arq = PASTA / f"{nome}.txt"
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Palmarès" do artigo fr: temporada -> (campeão, ""). O "2026" é a 2025/26; os anos "non joué" e
    "abandonné" ficam de fora (não são edições do pacote). O importar confere com o campeão da RSSSF."""
    from edicoes import EDICOES
    temporadas = {e.temporada for e in EDICOES}
    t = _ler("fr_liga")
    if "== Palmarès ==" not in t:
        return {}
    t = t[t.index("== Palmarès =="):t.index("== Bilan ==")]
    saida = {}
    for cel in _linhas(t):
        if len(cel) >= 2 and re.fullmatch(r"\d{4}", cel[0]) and not re.search(r"(?i)non joué|abandonn", cel[1]):
            rot = {"2026": "2025/26"}.get(cel[0], cel[0])
            if rot in temporadas:
                saida[rot] = (cel[1], "")
    return saida


def outras_listas() -> dict[str, dict[str, str]]:
    """{"en": {temporada: campeão}, "pt": {...}}: a lista "Previous winners" do en "South Sudan National League" (2013 a
    2023; o "2025/26 Super Stare FC Bor" é a National League que virou 2ª divisão, e fica de fora), a "Champions by Club"
    do en "South Sudan Premier League" ("2024/25" = a 2025, "2025/26") e a "Lista de Campeões" do pt (2013 a 2019; o "2014
    Não houve campeonato" fica como campeão vazio). Temporada sem linha: a lista não tem a edição."""
    from edicoes import EDICOES
    temporadas = {e.temporada for e in EDICOES}
    en: dict[str, str] = {}
    t = _ler("en_national_league")
    if "==Previous winners==" in t:
        for cel in _linhas(t[t.index("==Previous winners=="):t.index("==Performance by club==")]):
            if len(cel) >= 2 and re.fullmatch(r"\d{4}", cel[0]) and cel[0] in temporadas and \
                    not re.search(r"(?i)not held|not finished", cel[1]):
                en[cel[0]] = cel[1]
    t = _ler("en_liga")
    if "Champions by Club" in t:
        bloco = t[t.index("Champions by Club"):]
        bloco = bloco[:bloco.index("\n|}")]
        for cel in _linhas(bloco):
            if len(cel) >= 4:
                for rot in re.findall(r"\d{4}/\d{2}", cel[3]):
                    temp = {"2024/25": "2025"}.get(rot, rot)
                    if temp in temporadas:
                        en[temp] = cel[0]
    pt: dict[str, str] = {}
    t = _ler("pt_liga")
    if "==Lista de Campeões==" in t:
        for cel in _linhas(t[t.index("==Lista de Campeões=="):t.index("===Títulos por clube===")]):
            if len(cel) >= 3 and cel[1] in temporadas:
                pt[cel[1]] = "" if re.search(r"(?i)não houve", cel[2]) else cel[2]
    return {"en": en, "pt": pt}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Nenhum artilheiro com duas fontes (ver o topo do arquivo)."""
    return {}


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    print("fr", campeoes())
    print(outras_listas())
    print("2025", [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for tb in tabelas("2025") for r in tb])
