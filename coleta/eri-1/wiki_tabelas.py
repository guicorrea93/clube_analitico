"""Wikipédia do campeonato da Eritreia: as listas de campeões dos artigos da liga (en "Eritrean Premier League", fr
"Championnat d'Érythrée de football", pt "Campeonato Eritreu de Futebol") e as tabelas dos artigos de temporada.

- A lista em inglês é a 2ª fonte do campeão (importar.WIKI); a francesa e a portuguesa entram no relatório quando
  divergem (importar.WIKI_OUTRAS). As três usam o ano final ("1996" é a 1995/96, "2019" a 2018/19) e juntam anos
  seguidos com o mesmo campeão ("1998–2000", "2009–2014"): cada ano vira uma edição pelo edicoes.ROTULO_LISTA.
- O único artigo de temporada ("2019 Eritrean Premier League", a 2018/19) traz a tabela só com os pontos (a de 6 de junho
  da RSSSF): não há tabela de jogos para a 3ª fonte.
- Artilheiros: nenhuma lista na Wikipédia (só a RSSSF de 2025 e da Maekel League 2025/26 dão o artilheiro); como no
  COD1-009, só entram os de duas fontes: nenhum.
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Ficheiro|Fichier):[^\]]*\]\]", "", c)
    c = re.sub(r"^\s*(?:[a-z-]+\s*=\s*(?:\"[^\"]*\"|[^\s|\"]+)\s*)+\|(?!\|)", "", c)
    c = re.sub(r"\{\{(?:center|nowrap|small)\|([^{}]*)\}\}", r"\1", c)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    return re.sub(r"\s+", " ", c).strip()


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas (J V E D GP GC P) do artigo da temporada em inglês: nenhuma (o artigo da 2018/19 só tem os pontos)."""
    arq = arquivo(temporada, "en")
    if not arq.exists():
        return []
    saida = []
    for tab in re.findall(r"\{\|.*?\n\|\}", arq.read_text(encoding="utf-8"), flags=re.S):
        linhas = []
        for r in tab.split("\n|-")[1:]:
            cel = [_limpa(c) for c in re.split(r"\n\||\|\|", r)[1:]]
            nums = [int(c) for c in cel if re.fullmatch(r"-?\d+", c)]
            nome = next((c for c in cel if re.search(r"[A-Za-z]{2}", c)), "")
            if len(nums) >= 7 and nums[1] + nums[2] + nums[3] == nums[0]:
                linhas.append({"nome": nome, "j": nums[0], "v": nums[1], "e": nums[2], "d": nums[3], "gp": nums[4],
                               "gc": nums[5], "pts": nums[-1]})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


def _anos(rot: str) -> list[str]:
    """"1998–2000" -> ["1998", "1999", "2000"]; "2025–26" -> ["2025/26"]; "2015 à 2016" -> ["2015", "2016"]."""
    rot = rot.replace("–", "-").replace(" à ", "-").strip()
    if (m := re.fullmatch(r"(\d{4})-(\d{2})", rot)):
        return [f"{m.group(1)}/{m.group(2)}"]
    if (m := re.fullmatch(r"(\d{4})-(\d{4})", rot)):
        return [str(a) for a in range(int(m.group(1)), int(m.group(2)) + 1)]
    return [rot] if re.fullmatch(r"\d{4}", rot) else []


def campeoes(lingua: str = "en") -> dict[str, tuple[str, str]]:
    """Lista de campeões do artigo da liga: temporada -> (campeão, ""). Os anos "Unknown", "Not played", "Inconnu", "Non
    disputé" e "não conhecido" ficam de fora."""
    from edicoes import EDICOES, ROTULO_LISTA
    arq = arquivo("liga", lingua)
    if not arq.exists():
        return {}
    temporadas = {e.temporada for e in EDICOES}
    t = arq.read_text(encoding="utf-8")
    pares: list[tuple[str, str]] = []
    if lingua == "pt":   # "* [[1995]]: [[Red Sea Football Club|Red Sea]] ([[Asmara]])"
        for rot, camp in re.findall(r"^\*\s*(.+?):\s*(.+?)\s*$", t, flags=re.M):
            pares.append((_limpa(rot), re.sub(r"\s*\([^)]*\)\s*$", "", _limpa(camp))))
    else:
        corpo = t[t.index("{|"):t.index("|}")]
        for r in corpo.split("|-")[1:]:
            cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + r.strip().lstrip("|")) if c.strip()]
            cel = [c for c in cel if c and not c.startswith("bgcolor")]
            if len(cel) >= 2:
                pares.append((cel[0], re.sub(r"\s*\(\d+\)\s*$", "", cel[1])))
    saida: dict[str, tuple[str, str]] = {}
    for rot, camp in pares:
        if re.search(r"(?i)unknown|not played|inconnu|non disput|não conhecido|desconhecido", camp):
            continue
        for a in _anos(rot):
            temp = ROTULO_LISTA.get(a, a)
            if temp in temporadas:
                saida[temp] = (camp, "")
    return saida


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros com duas fontes (COD1-009): nenhum (a Wikipédia não tem lista de artilheiros da Eritreia)."""
    return {}


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for lg in ("en", "fr", "pt"):
        print(lg, campeoes(lg))
