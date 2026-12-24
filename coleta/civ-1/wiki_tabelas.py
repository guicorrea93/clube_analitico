"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/civ-1/wikipedia/en_<temporada>.txt). A
lista de campeões vem do artigo da liga (2ª fonte do campeão).

É a terceira fonte quando a tabela da RSSSF e a soma dos jogos não fecham: os artigos dos anos antigos tiram a tabela do
site do Dr. Tarek Said (drtareksaid.net), um dos autores das páginas da RSSSF, em versão mais nova. Lê dois formatos:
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
    arq = arquivo(temporada)
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    return _sports_table(t) + _wikitable(t)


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


# lista de campeões do artigo da liga ("Ligue 1 (Ivory Coast)", seção "Champions", em marcadores: "*1960: Onze Frères de
# Bassam (1)"): 2ª fonte do campeão
_LISTA = ("liga", r"Champions")
# rótulo da Wikipédia -> temporada do pacote, quando as regras de wikipedia.casar_temporadas não bastam
TEMPORADA_WIKI: dict[str, str] = {}


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista de campeões do artigo da liga na Wikipédia em inglês (Ligue 1 (Ivory Coast)): temporada do pacote -> (campeão,
    "") como na Wikipédia (a lista não dá o vice). O importar confere com o campeão da RSSSF."""
    from edicoes import EDICOES
    from wikipedia import casar_temporadas
    arq = arquivo(_LISTA[0])
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Champions=="):]
    t = t[:t.index("\n==", 5)]
    lista = []
    for m in re.finditer(r"^\*\s*(?:\[\[[^\]|]*\|)?(\d{4}(?:\s*[–-]\s*\d{2,4})?)(?:\]\])?\s*:\s*(.+?)\s*$", t, re.M):
        nome = _limpa(re.sub(r"\s*\((?:\d+|Before Independence|[^)]*)\)\s*", " ", m.group(2))).strip()
        lista.append((m.group(1).replace(" ", ""), nome, ""))
    return casar_temporadas(lista, [e.temporada for e in EDICOES], TEMPORADA_WIKI)


# artilheiros: temporada -> [(jogador, clube, gols, fonte)], só onde duas fontes se conferem (como na tan-1, TAN1-003):
# - a lista de artilheiros da RSSSF (ivotops.html, 1992 a 2004) e a da Wikipédia em inglês ("Top goalscorers" do artigo
#   da liga) dão o mesmo jogador e os mesmos gols;
# - de 2005 a 2011, a página da temporada da RSSSF ("Top scorer: ...") e a Wikipédia dão o mesmo.
# As outras linhas da Wikipédia (2006, 2010, 2012/13 em diante) não têm fonte citada nem segunda fonte e ficam de fora
# (nesses anos, a contagem dos gols com autor, quando há). O nome é o da Wikipédia (nome e sobrenome).
_LISTA_R, _PAG_R = "RSSSF (lista de artilheiros, ivotops.html)", "RSSSF (página da temporada)"
_W = "; a Wikipédia en dá o mesmo"
_WF = "Wikipédia en (lista de artilheiros do artigo da liga) e Wikipédia fr (artigo da temporada)"
ARTILHEIROS: dict[str, list[tuple[str, str, int, str]]] = {
    "1992": [("Abdoulaye Traoré", "ASEC", 11, _LISTA_R + _W)],
    "1993": [("Ahmed Ouattara", "Africa", 13, _LISTA_R + _W)],
    "1994": [("Abdoulaye Traoré", "ASEC", 9, _LISTA_R + _W)],
    "1995": [("John Zaki", "ASEC", 9, _LISTA_R + _W)],
    "1996": [("Ibé Johnson", "Africa", 15, _LISTA_R + " (\"official top scorer\"; Elo Lokpo, do SOA, também fez 15)" + _W)],
    "1997": [("Tchiressoua Guel", "ASEC", 10, _LISTA_R + _W)],
    "1998": [("Elo Lokpo", "SOA", 12, _LISTA_R + _W)],
    "1999": [("Aruna Dindane", "ASEC", 13, _LISTA_R + _W)],
    "2000": [("Habib Tiéhi", "Stade", 10, _LISTA_R + _W)],
    "2002": [("Antonin Koutouan", "ASEC", 10, _LISTA_R + " (\"Koutouan Tony\")" + _W)],
    "2004": [("Abdramane Diaby", "Sabé", 13, _LISTA_R + " e " + _PAG_R + _W)],
    "2005": [("Seydou Doumbia", "Denguélé", 15, _PAG_R + _W)],
    "2007": [("Lébry Ouraga", "Bingerville", 16, _PAG_R + _W)],
    "2008": [("Gohi Bi Zoro Cyriac", "ASEC Mimosas", 21, _PAG_R + _W)],
    "2011": [("Kévin Zougoula", "Séwé Sport", 11, _PAG_R + _W)],
    # sem RSSSF: a lista da Wikipédia en e a infobox da Wikipédia fr da temporada ("meilleur buteur") dão o mesmo jogador
    # (duas fontes, regra da D-75, revisão CIV1-016; a fr pode ter copiado a en). Os gols são os da en (a fr dá os mesmos
    # quando dá o número)
    "2001": [("Jean-Marc Bénie", "Stella", 20, _WF)],
    "2015/16": [("Wilfried Yessoh", "Denguélé", 17, _WF + " (a fr: \"Kisito\", Nguessan Wilfried Kisito Yessoh, sem o número)")],
    "2016/17": [("Aristide Bancé", "ASEC", 13, _WF + " (a fr sem o número de gols)")],
    "2017/18": [("William Togui", "SC Gagnoa", 23, _WF)],
    "2018/19": [("Mohamed Sylla", "SC Gagnoa", 13, _WF + " (a fr: Sidiki Mohamed Sylla)")],
    "2022/23": [("Béranger Diby", "San-Pédro", 14, _WF + " (a en: \"Gautier Diby\"; o artigo da temporada, com a fonte "
                                                      "sport-ivoire.ci, dá 14; a fr sem o número)")],
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS; nas outras temporadas, a contagem dos gols com autor."""
    return ARTILHEIROS


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
