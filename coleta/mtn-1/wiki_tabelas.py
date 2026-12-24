"""Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/mtn-1/wikipedia/en_<temporada>.txt; sem ele, o
fr_<temporada>.txt, em francês). A lista de campeões vem do artigo da liga em inglês ("Super D1"; 2ª fonte do campeão).

É a terceira fonte quando a tabela da RSSSF e a soma dos jogos não fecham. Lê dois formatos:
- wikitable com uma célula por linha ("|{{center|22}}"), dos anos antigos;
- o modelo "Sports table" (win_XXX=, draw_XXX=, ...), dos anos recentes.

Uso como biblioteca: tabelas(temporada) -> [[{nome, j, v, e, d, gp, gc, pts}]] (uma lista por tabela do artigo)
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Ficheiro):[^\]]*\]\]", "", c)   # ícone de taça ao lado do nome
    # atributos da célula antes do "|" ('align="left" style="background-color:#FBCEB1"|', "align=center|")
    c = re.sub(r"^\s*(?:[a-z-]+\s*=\s*(?:\"[^\"]*\"|[^\s|\"]+)\s*)+\|(?!\|)", "", c)
    c = re.sub(r"\{\{(?:center|nowrap|small)\|([^{}]*)\}\}", r"\1", c)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    c = re.sub(r"^\s*[a-z]+=\"[^\"]*\"\s*\|", "", c)   # atributos da célula (style="..." |)
    return re.sub(r"\s+", " ", c).strip()


def _wikitable(t: str) -> list[list[dict]]:
    saida = []
    for tab in re.findall(r"\{\|.*?\n\|\}", t, flags=re.S):
        linhas = []
        for r in tab.split("\n|-")[1:]:
            cel = [_limpa(c) for c in re.split(r"\n\||\|\|", r)[1:]]
            cel = [c for c in cel if c != ""]
            k = next((i for i, c in enumerate(cel) if re.search(r"[A-Za-z]{2}", c) and not re.fullmatch(r"\d+", c)), None)
            if k is None:
                continue
            nums = []
            for c in cel[k + 1:]:
                m = re.fullmatch(r"[+−-]?\d+", c.replace("−", "-"))
                if m:
                    nums.append(int(c.replace("−", "-")))
            if len(nums) < 7:
                continue
            j, v, e, d, gp, gc = nums[:6]
            pts = nums[7] if len(nums) >= 8 and nums[6] == gp - gc else nums[6]
            if v + e + d != j:
                continue
            nome = re.sub(r"(\s*\([A-Z]{1,3}\))+\s*$", "", cel[k]).strip()   # "(C)", "(R)", "(QR)"
            linhas.append({"nome": nome, "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
        if len(linhas) >= 2:
            saida.append(linhas)
    return saida


def _sports_table(t: str) -> list[list[dict]]:
    saida = []
    for bloco in re.findall(r"\{\{\s*#invoke:\s*Sports table.*?\n\}\}", t, flags=re.S | re.I):
        ordem = re.search(r"\|\s*team_order\s*=\s*([^\n|]+)", bloco)
        if ordem:
            times = [x.strip() for x in ordem.group(1).split(",")]
        else:   # "|team1=AHL|name_AHL=..." (a ordem é a do número)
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
    """Tabelas do artigo em inglês da temporada; sem tabela nele, as do artigo em francês."""
    for lingua in ("en", "fr"):
        arq = arquivo(temporada, lingua)
        t = arq.read_text(encoding="utf-8") if arq.exists() else ""
        if (tbs := _sports_table(t) + _wikitable(t)):
            return tbs
    return []


def _temporada(rot: str) -> str | None:
    m = re.search(r"(\d{4})[–-](\d{2,4})", rot)
    return f"{m.group(1)}/{m.group(2)[-2:]}" if m else None


def _linhas(nome: str) -> list[list[str]]:
    """Linhas (células) das tabelas de um artigo de lista, as que começam por uma temporada."""
    t = arquivo(nome).read_text(encoding="utf-8")
    saida = []
    for r in t.split("\n|-"):
        r = r.split("\n|}")[0]   # a última linha de cada tabela leva junto o cabeçalho da seguinte
        cel = [c for c in re.split(r"\n\||\|\|", r) if c.strip()]
        # (célula curta: a data de acesso das referências, "2025-05-18", não é temporada)
        k = next((i for i, c in enumerate(cel[:3]) if _temporada(c) and len(_limpa(c)) <= 12), None)
        if k is not None:
            saida.append(cel[k:])
    return saida


# lista de campeões do artigo da liga ("Super D1", tabela "Season | Champions"): uma linha por ano ("|1976" e
# "|[[AS Garde Nationale]] (1)"; "''Not held''" nos anos sem campeonato): 2ª fonte do campeão. A lista usa o ano do fim
# de 2006 a 2008 (o "2006" é a 2005/06), o que o wikipedia.casar_temporadas já resolve; em 2024/25 ela dá o FC Nouadhibou
# e o Al-Hilal ("<br>"): vale o primeiro, o campeão (o Al-Hilal foi o "champion d'honneur")
TEMPORADA_WIKI: dict[str, str] = {}


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista de campeões do artigo da liga na Wikipédia em inglês (Super D1): temporada -> (campeão, "") (a lista não dá o
    vice). Os anos "Not held" ficam de fora. O importar confere com o campeão da RSSSF."""
    from edicoes import EDICOES
    from wikipedia import casar_temporadas
    arq = arquivo("liga")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("! Champions"):]
    t = t[:t.index("\n|}")]
    lista = []
    for r in t.split("\n|-")[1:]:
        cel = [c.strip() for c in r.strip().split("\n|") if c.strip()]
        cel = [re.sub(r"^\|", "", c).strip() for c in cel]
        if len(cel) < 2 or "Not held" in cel[1]:
            continue
        rot = _limpa(cel[0])
        nome = _limpa(re.sub(r"\s*\(\d+\).*$", "", cel[1].split("<br")[0]))
        lista.append((rot, nome, ""))
    return casar_temporadas(lista, [e.temporada for e in EDICOES], TEMPORADA_WIKI)


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Top scorer(s)" da página da RSSSF da temporada, com os mesmos gols. O clube como a RSSSF (o nome de hoje, pelo
# clube()); o jogador como a RSSSF, com o nome completo da Wikipédia onde a RSSSF abrevia ("A.S. Gaye", "H. Tanji") e com
# uma grafia só para o mesmo jogador ("Bayla Diallo" em 2003, "Baïla Diallo" em 2006/07). Os outros anos da lista da
# Wikipédia (2018/19, 2019/20, 2020/21, 2022/23 a 2025/26) não têm artilheiro na página da RSSSF: ficam de fora; 2003 é o
# artilheiro da 1ª fase na RSSSF ("Top scorer (first stage)"), o mesmo da Wikipédia
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2003": ("2003", [("Baïla Diallo", "FC Ksar")], 18, "maur03"),
    "2004": ("2004", [("Bouha Ould Brahim", "FC Ksar")], 21, "maur04"),
    "2005": ("2005", [("Bouha Ould Brahim", "FC Ksar")], 14, "maur05"),
    "2006–07": ("2006/07", [("Baïla Diallo", "FC Ksar")], 21, "maur07"),
    "2007–08": ("2007/08", [("Ely Cheikh Ould Voulany", "FC Ksar")], 16, "maur08"),
    "2012–13": ("2012/13", [("Wilfried Kissito N'Guessan Yessoh", "FC Nouadhibou")], 18, "maur2013"),
    "2016–17": ("2016/17", [("Abdoulaye Gaye", "FC Nouadhibou"), ("Hemeya Tanjy", "Chemal FC")], 16, "maur2017"),
    "2021–22": ("2021/22", [("Sidi Cheikh Maatala", "FC Tevragh-Zeïne")], 17, "maur2022"),
}


# observação da fonte do artilheiro: 2003 é o da 1ª fase ("Top scorer (first stage)", maur03 l.277; a fase final teve mais
# 10 jogos; MTN1-016)
NOTA_ARTILHEIRO: dict[str, str] = {"2003": ", só a 1ª fase: \"Top scorer (first stage)\""}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com autor."""
    arq = arquivo("liga")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("===Top goalscorers==="):]
    t = t[:t.index("\n|}")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        # "|'''2016–17'''\n|align=left|... || ||rowspan=2|16" (a linha do 2º empatado não repete o ano nem os gols)
        if (m := re.search(r"'''(\d{4}(?:[–-]\d{2})?)'''", bloco)):
            wiki[m.group(1).replace("-", "–")] = int(re.findall(r"(\d+)\s*$", bloco.strip())[0])
    saida: dict[str, list] = {}
    for rot, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}{NOTA_ARTILHEIRO.get(temp, '')}) e Wikipédia (en)") for jog, clu in jogs]
    return saida

if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
