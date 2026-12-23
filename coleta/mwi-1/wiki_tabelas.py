"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/mwi-1/wikipedia/en_<temporada>.txt: 1986
e de 2010/11 a 2024). A lista de campeões e vices vem do artigo da liga em inglês ("Super League of Malawi", seção
"Previous winners", de 1986 a 2025): 2ª fonte do campeão. Os artilheiros com duas fontes vêm da lista "Top goalscorers"
do mesmo artigo e do "Topscorer(s)" da página da RSSSF da temporada.
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo, temporada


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
        else:   # "|team1=BIG|name_BIG=..." (a ordem é a do número)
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


def tabelas(temp: str) -> list[list[dict]]:
    """Tabelas do artigo em inglês da temporada."""
    arq = arquivo(temp, "en")
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    return _sports_table(t) + _wikitable(t)


def _secao(nome: str) -> str:
    """Texto de uma seção do artigo da liga em inglês ("== Previous winners ==")."""
    arq = arquivo("liga", "en")
    if not arq.exists():
        return ""
    t = arq.read_text(encoding="utf-8")
    m = re.search(rf"==\s*{nome}\s*==(.*?)(?=\n==[^=])", t, flags=re.S)
    return m.group(1) if m else ""


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista "Previous winners" do artigo da liga na Wikipédia em inglês: temporada -> (campeão, vice). Uma linha por
    temporada ("|align=center|[[1986 Super League of Malawi|1986]]", "|[[Bata Bullets]]", "|[[Tigers FC
    (Blantyre)|ADMARC Tigers]]", o 3º e o técnico); os rótulos vêm para as temporadas do pacote por
    baixar_wikipedia.temporada ("1986–87" é a 1987, "2005" a 2005/06, "2013" a 2013/14). O importar confere com o campeão
    da RSSSF."""
    saida: dict[str, tuple[str, str]] = {}
    for r in _secao("Previous winners").split("\n|-")[1:]:
        r = r.split("\n|}")[0]
        cel = [_limpa(c) for c in r.split("\n|")[1:]]
        if len(cel) < 2:
            continue
        t = temporada(cel[0])
        if t:
            saida[t] = (cel[1], cel[2] if len(cel) > 2 else "")
    return saida


# artilheiros com duas fontes (COD1-009: só os de duas fontes): a lista "Top goalscorers" do artigo da liga na Wikipédia
# en e o "Topscorer(s)" da página da RSSSF da temporada, com o mesmo jogador, clube e gols. Ficam de fora 2005/06 (a
# RSSSF: Charles Ngosi, do ADMARC Tigers, sem os gols; a Wikipédia: Aggrey Kanyenda, 26) e 2006 (a RSSSF: Kanyenda, 16;
# a Wikipédia: 18); de 2009/10 em diante as páginas da RSSSF não dão o artilheiro
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    # rótulo da Wikipédia: (temporada, [(jogador, clube)], gols, página da RSSSF)
    "2001–02": ("2001/02", [("Heston Munthali", "MDC United")], 24, "malaw02"),
    "2002–03": ("2002/03", [("Ganizani Malunga", "Bakili Bullets")], 28, "malaw03"),
    "2004": ("2004", [("Rodrick Douglas", "Illovo")], 18, "malaw04"),
    "2007": ("2007", [("Chiukepo Msowoya", "Escom United")], 17, "malaw07"),
    "2008": ("2008", [("Diverson Mlozi", "Bullets")], 14, "malaw08"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]. Nos outros anos, o artilheiro sai da contagem dos gols com autor."""
    t = _secao("Top goalscorers")
    if not t or not ARTILHEIROS_2:
        return {}
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        # o ano numa linha e na de baixo "|{{flagicon|Malawi}} [[Heston Munthali]] || MDC United || 24" (jogador, clube,
        # gols)
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + re.sub(r"^\s*align ?(?:left)?=left", "", bloco).strip())
               if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}(?:–\d{2})?", cel[0]) and re.fullmatch(r"\d+", cel[3]):
            wiki[cel[0]] = int(cel[3])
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
    if not sys.argv[1:]:
        for k, v in campeoes().items():
            print(k, v)
        print(artilheiros())
