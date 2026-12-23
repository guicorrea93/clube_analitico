"""Wikipédia da liga da Guiné Equatorial (data/coleta/eqg-1/wikipedia/): a lista de campeões do artigo em inglês
("Equatoguinean Primera División", seção "Previous winners", "*1979 : [[Real Rebola]]"), 2ª fonte do campeão, e o
campeão da temporada mais recente, que só está no quadro do topo ("champions = [[15 de Agosto ]]", "season = 2025–26",
a "2026" do pacote).

Não há artigos de temporada (o "2025–26 Equatoguinean Primera División" que o artigo liga não existe, visto em
23/12/2026), então não há 3ª fonte das tabelas; a tabela da liguilla de 2023/24 do artigo só tem vitórias, empates,
derrotas e pontos (é a da RSSSF, citada como fonte). Nenhum dos quatro artigos traz artilheiros.
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo, temporada


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    return re.sub(r"\s+", " ", c).strip()


def tabelas(temporada_: str) -> list[list[dict]]:
    """Tabelas do artigo de temporada da Wikipédia (não há nenhum: lista vazia)."""
    arq = arquivo(temporada_, "en")
    return [] if not arq.exists() else []


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Previous winners" do artigo em inglês e o campeão do quadro do topo (a temporada "2025–26"): temporada ->
    (campeão, ""). "Not known", "Abandoned" e "Not held" ficam de fora. O importar confere com o campeão da RSSSF."""
    arq = arquivo("liga", "en")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    saida: dict[str, tuple[str, str]] = {}
    lista = t[t.index("==Previous winners=="):t.index("==Performance by clubs==")]
    for rot, nome in re.findall(r"^\*\s*(\d{4}(?:[–-]\d{2})?)\s*:\s*(.+?)\s*$", lista, flags=re.M):
        nome = _limpa(nome)
        tp = temporada(rot)
        if tp and nome and not re.search(r"(?i)not known|abandoned|not held", nome):
            saida[tp] = (nome, "")
    m = re.search(r"\|\s*champions\s*=\s*(.+?)\n", t)
    s = re.search(r"\|\s*season\s*=\s*\[\[[^\]|]*\|([^\]]+)\]\]", t)
    if m and s and (tp := temporada(s.group(1))) and tp not in saida:
        saida[tp] = (re.sub(r"\s*\(\d+\w* title\)\s*$", "", _limpa(m.group(1))), "")
    return saida


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Os artigos não têm lista de artilheiros: nada (o artilheiro sai da contagem dos gols com autor, quando quase
    todos os gols da edição têm autor)."""
    return {}


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for k, v in campeoes().items():
        print(k, v)
