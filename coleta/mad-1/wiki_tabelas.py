"""Wikipédia do campeonato de Madagascar (data/coleta/mad-1/wikipedia/): a lista de campeões do artigo da liga em
francês ("Championnat de Madagascar de football", seção "Palmarès", 1962 a 2026), 2ª fonte do campeão; as tabelas dos
artigos de temporada em francês ("Foot classement", 2010 a 2025/26), 3ª fonte da tabela (os artigos citam a RSSSF como
fonte dos resultados: confirmam a digitação, não são independentes); e os artilheiros com duas fontes.
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo, temporada


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"<sup>.*?</sup>|<[^>]+>", "", c, flags=re.S)   # ("AS Espoir <sup>Forfait</sup>")
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    c = re.sub(r"\s*\(\d+\)\s*$", "", c.strip())
    return re.sub(r"\s+", " ", c).strip()


def tabelas(temp: str) -> list[list[dict]]:
    """Tabelas "Foot classement" do artigo de temporada em francês: [[{nome, j, v, e, d, gp, gc, pts}]], uma por
    "Foot classement début". Empates de 2011 e 2012 com os pênaltis ("1/0"): somados."""
    arq = arquivo(temp, "fr")
    if not arq.exists():
        return []
    saida: list[list[dict]] = []
    for bloco in re.split(r"\{\{Foot classement début", arq.read_text(encoding="utf-8"))[1:]:
        linhas = []
        for m in re.finditer(r"\{\{Foot classement\s*\|\s*(\d+)\s*\|(.*?)\|\s*(-?\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|"
                             r"\s*(\d+)(?:/(\d+))?\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|", bloco):
            pos, nome, pts, j, v, e1, e2, d, gp, gc = m.groups()
            linhas.append({"nome": _limpa(nome), "j": int(j), "v": int(v), "e": int(e1) + int(e2 or 0), "d": int(d),
                           "gp": int(gp), "gc": int(gc), "pts": int(pts)})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Palmarès" do artigo da liga em francês: temporada -> (campeão, ""). O rótulo é o ano do fim ("2022" é a
    2021/22: baixar_wikipedia.temporada); os anos sem campeão ("Championnat non disputé", "abandonée") e as temporadas
    fora do pacote (1964 a 1966: COSFAP, sem fonte; a RSSSF diz "not known") ficam de fora. O importar confere com o
    campeão da RSSSF."""
    arq = arquivo("liga", "fr")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("== Palmarès =="):t.index("== Bilan ==")]
    saida: dict[str, tuple[str, str]] = {}
    for r in t.split("\n|-")[1:]:
        cel = [c.strip() for c in r.split("\n|")[1:] if c.strip()]
        if len(cel) < 2:
            continue
        rot = re.search(r"(\d{4})\]?\]?\s*$", cel[0])
        camp = _limpa(cel[1])
        if not rot or not camp or re.search(r"(?i)non disput|abandon", camp):
            continue
        tp = temporada(rot.group(1))
        if tp:
            saida[tp] = (camp, "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes; a RSSSF não dá artilheiro em nenhuma página): a lista
# "Top goalscorers" do artigo da liga em inglês e a "Meilleurs buteurs" do artigo em francês, com o mesmo jogador, clube
# e gols. Só 2015 tem os gols nas duas (Elvi Brunat Baritoa, FC Prescoi, 11: "Prescot" na en); 2014 e 2016 vêm sem os
# gols; 2021/22, 2022/23 e 2024 só na en
ARTILHEIROS_2: dict[str, tuple[str, str, int]] = {"2015": ("Elvi Brunat Baritoa", "FC Prescoi", 11)}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2, conferidos nas duas listas (mesmo ano, jogador e gols): temporada -> [(jogador,
    clube, gols, fonte)]."""
    en = arquivo("liga", "en")
    fr = arquivo("liga", "fr")
    if not en.exists() or not fr.exists():
        return {}
    te, tf = en.read_text(encoding="utf-8"), fr.read_text(encoding="utf-8")
    saida: dict[str, list] = {}
    for temp, (jog, clu, gols) in ARTILHEIROS_2.items():
        assert re.search(rf"'''{temp}'''\s*\n\|[^\n]*\n\|{re.escape(jog)}\s*\n\|[^\n]*\n\|{gols}\b", te), temp
        assert re.search(rf"\* {temp} : {re.escape(jog)} \([^)]*{gols} buts\)", tf), temp
        saida[temp] = [(jog, clu, gols, "Wikipédia (en e fr)")]
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    print(campeoes())
    print(artilheiros())
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
