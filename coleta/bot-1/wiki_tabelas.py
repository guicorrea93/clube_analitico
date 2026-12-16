"""Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/bot-1/wikipedia/en_<temporada>.txt; sem ele, o
fr_<temporada>.txt, em francês). A lista de campeões vem do artigo da liga em inglês ("Botswana Premier League"; 2ª fonte do campeão,
mas copiada da lista da RSSSF: o artigo a cita).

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


# lista de campeões do artigo da liga ("Botswana Premier League", seção "Champions", tabela "Years | Winner | Manager"):
# uma linha por ano ("|1967" e "|[[Gaborone United S.C.|Gaborone United]] (1)"; "''Champion unknown''" e "''Not
# finished''" nos anos sem campeão). A lista usa o ano do fim de 1999/2000 a 2004 (o "2000" é a 1999/00) e as duas
# metades de 2004/05 em diante, o que o wikipedia.casar_temporadas já resolve. O artigo cita a lista da RSSSF: não é
# uma fonte independente do campeão
TEMPORADA_WIKI: dict[str, str] = {}


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista de campeões do artigo da liga na Wikipédia em inglês (Botswana Premier League): temporada -> (campeão, "") (a lista não dá o
    vice). Os anos "Not held" ficam de fora. O importar confere com o campeão da RSSSF."""
    from edicoes import EDICOES
    from wikipedia import casar_temporadas
    arq = arquivo("liga")
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Champions=="):]
    t = t[:t.index("\n|}")]
    lista = []
    for r in t.split("\n|-")[1:]:
        cel = [c.strip() for c in r.strip().split("\n|") if c.strip()]
        cel = [re.sub(r"^\|", "", c).strip() for c in cel]
        if len(cel) < 2 or re.search(r"Not held|[Uu]nknown|Not finished", cel[1]):
            continue
        rot = _limpa(cel[0])
        nome = _limpa(re.sub(r"\s*\(\d+\).*$", "", cel[1].split("<br")[0]))
        lista.append((rot, nome, ""))
    return casar_temporadas(lista, [e.temporada for e in EDICOES], TEMPORADA_WIKI)


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer(s)" da página da RSSSF da temporada, com os mesmos gols. O jogador como a Wikipédia (a RSSSF põe o
# apelido entre aspas: "Malepa \"Chippa\" Bolelang"), o clube pelo clube(). Os outros anos da lista da Wikipédia não têm
# artilheiro na página da RSSSF (ou não dão os gols, 2011/12 e 2012/13): ficam de fora. 2005/06: a RSSSF dá 24 ("also
# reported with 25 goals"), como a Wikipédia
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2005–06": ("2005/06", [("Malepa Bolelang", "ECCO City Greens")], 24, "bots06"),
    "2006–07": ("2006/07", [("Pontsho Moloi", "Mochudi Centre Chiefs")], 22, "bots07"),
    "2007–08": ("2007/08", [("Master Masitara", "Nico United"), ("Jerome Ramatlhakwane", "Mochudi Centre Chiefs")], 18,
                "bots08"),
    "2021–22": ("2021/22", [("Thabang Sesinyi", "Jwaneng Galaxy")], 24, "bots2022"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com autor."""
    arq = arquivo("liga")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):]
    t = t[:t.index("\n|}")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        # "|'''2016–17'''\n|align=left|... || ||rowspan=2|16" (a linha do 2º empatado não repete o ano nem os gols)
        if (m := re.search(r"'''(\d{4}(?:[–-]\d{2})?)'''", bloco)):
            # (o recorde vem em negrito: "bgcolor=mistyrose| '''31'''"; sem os gols, 2011/12 e 2012/13, fica de fora)
            ult = bloco.strip().split("\n")[-1]
            if (g := re.findall(r"\|\s*(?:[a-z]+=\S+\|\s*)?'*(\d+)'*\s*(?:\|\})?$", ult)):
                wiki[m.group(1).replace("-", "–")] = int(g[0])
    saida: dict[str, list] = {}
    for rot, (temp, jogs, gols, pag) in ARTILHEIROS_2.items():
        assert wiki.get(rot) == gols, (rot, wiki.get(rot), gols)
        saida[temp] = [(jog, clu, gols, f"RSSSF ({pag}) e Wikipédia (en)") for jog, clu in jogs]
    return saida

if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
