"""Wikipédia do campeonato de Serra Leoa: a lista de campeões do artigo em inglês ("Sierra Leone National Premier
League", seção "Previous winners": 2ª fonte do campeão), a tabela do artigo de temporada em inglês (só o da 2019 existe:
3ª fonte da tabela) e os artilheiros com duas fontes (a lista "Top goalscorers" do artigo em inglês e a página da
RSSSF da temporada).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from baixar_wikipedia import arquivo  # noqa: E402
from wikipedia import lista_campeoes, rotulo_padrao  # noqa: E402


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    return re.sub(r"\s+", " ", c).strip()


def _sports_table(t: str) -> list[list[dict]]:
    saida = []
    for bloco in re.findall(r"\{\{\s*#invoke:\s*Sports table.*?\n\}\}", t, flags=re.S | re.I):
        ordem = re.search(r"\|\s*team_order\s*=\s*([^\n|]+)", bloco)
        if ordem:
            times = [x.strip() for x in ordem.group(1).split(",")]
        else:   # "|team1=EEL|name_EEL=..." (a ordem é a do número)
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


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada (o "Sports table")."""
    arq = arquivo(temporada, "en")
    return _sports_table(arq.read_text(encoding="utf-8")) if arq.exists() else []


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Previous winners" do artigo da liga na Wikipédia em inglês: temporada -> (campeão, ""). Os rótulos são os
    do pacote ("2021–22" é a 2021/22; os anos civis ficam); os anos sem campeão ("Not held", "Not finished") e os de fora
    do escopo (1967 a 1979) ficam de fora. O importar confere com o campeão da RSSSF."""
    from edicoes import EDICOES
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    for rot, camp, _vice in lista_campeoes(arq.read_text(encoding="utf-8"), "Previous winners"):
        t = rotulo_padrao(rot)
        if camp and t in temporadas:
            saida[t] = (camp, "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Top scorers" / "Topscorer" da página da RSSSF da temporada, com o mesmo jogador, clube e gols. Só a 2000/01
# fecha: "1. Keifala Marrah (Blackpool) 5 goals / 2. Abdulai K. Conteh (Edwardians) 5" na RSSSF e "Kelfala Marah, Mighty
# Blackpool, 5" e "Abdulai K. Conteh, Old Edwardians" na Wikipédia (o nome como a RSSSF escreve). Ficam de fora a 2007/08
# (Lahai Freeman, 10, nas duas, mas sem o clube), 2011/12 e de 2019 em diante (só a Wikipédia), e os de 1989 a 1993
# (só a RSSSF, sem os gols)
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2000–01": ("2001", [("Keifala Marrah", "Mighty Blackpool"), ("Abdulai K. Conteh", "Old Edwardians")], 5, "sier01"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (o rótulo, os gols e o sobrenome
    na linha): temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com
    autor."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):t.index(";Most time goalscorers")]
    saida: dict[str, list] = {}
    for rot, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        bloco = t[t.index(f"'''{rot}'''"):]
        bloco = bloco[:bloco.index("\n|-\n|'''", 1)] if "\n|-\n|'''" in bloco[1:] else bloco
        assert re.search(rf"\|\s*{gols}\s*(\n|$)", bloco), (rot, gols)
        for jog, _ in jogs:
            assert jog.split()[-1][:3] in bloco, (rot, jog)   # ("Marrah" na RSSSF, "Marah" na Wikipédia)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(campeoes())
    print(artilheiros())
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
