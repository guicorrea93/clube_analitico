"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/cgo-1/wikipedia/en_<temporada>.txt). A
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


# lista de campeões do artigo da liga ("Congo Ligue 1", seção "Previous winners", em marcadores, o campeão em negrito
# e a cidade entre parênteses: "*1961: CSM Diables Noirs (Brazzaville) bt AS Cheminots"): 2ª fonte do campeão
_LISTA = ("liga", r"Previous winners")
# rótulo da Wikipédia -> temporada do pacote, quando as regras de wikipedia.casar_temporadas não bastam
TEMPORADA_WIKI: dict[str, str] = {}


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista de campeões do artigo da liga na Wikipédia em inglês (Congo Ligue 1): temporada do pacote -> (campeão, "")
    como na Wikipédia: o nome em negrito, com a cidade entre parênteses ("no championship", "abandoned", "not held"
    ficam vazios). O importar confere com o campeão da RSSSF."""
    from edicoes import EDICOES
    from wikipedia import casar_temporadas
    arq = arquivo(_LISTA[0])
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Previous winners=="):]
    t = t[:t.index("\n==", 5)]
    lista = []
    # (de 2013 em diante o rótulo é um link: "*[[2021–22 Ligue 1 (Congo)|2021–22]]: ...")
    for m in re.finditer(r"^\*\s*(?:\[\[[^\]|]*\|)?(\d{4}(?:\s*[–-]\s*\d{2,4})?)(?:\]\])?\s*:\s*(.+?)\s*$", t, re.M):
        mb = re.match(r"'{3}(.+?)'{3}\s*(\([^)]*\))?", m.group(2))   # (o campeão em negrito)
        nome = _limpa(f"{mb.group(1)} {mb.group(2) or ''}") if mb else ""
        lista.append((m.group(1).replace(" ", ""), nome, ""))
    return casar_temporadas(lista, [e.temporada for e in EDICOES], TEMPORADA_WIKI)


# artilheiros onde a RSSSF ("Topscorer(s)" da página da temporada) e a Wikipédia fr (infobox "meilleur buteur" do artigo
# da temporada, data/coleta/cgo-1/wikipedia/fr_<temporada>.json) dão o mesmo jogador e os mesmos gols (D-75; CGO1-025).
# O nome e o clube são os da RSSSF; sem gols quando nenhuma das duas dá. Ficam de fora os que só uma fonte dá (1983: o
# "Nsa (Telesport)" da RSSSF; 1988, 2007, 2015 e 2021/22, só a RSSSF).
_TOPS_D75: dict[str, list[tuple[str, str, int | None, str]]] = {
    "1979": [("Gaspard Ngouété", "Inter Club (Brazzaville)", 16, "kong79"), ("Joseph Wamba", "Diables Noirs", 16, "kong79")],
    "1980": [("Jacques Ndomba", "Etoile du Congo", 12, "kong80")],
    "1982/83": [("Daniel Ebomoua", "Patronage", 21, "kong83")],
    "1983": [("Mandounou Maganga", "Inter Club (Brazzaville)", 14, "kong83a")],
    "1984": [("Ange Ngapy", "CARA", 17, "kong84")],
    "1985": [("Ekiembolé", "Etoile", 19, "kong85")],
    "1986": [("Pongui", "Cheminots", 13, "kong86")],
    "1990": [("Dinzebi", "Patronage", None, "kong90"), ("Bakana", "Diables Noirs", None, "kong90")],
    "1991": [("Amouzoud", "Etoile", None, "kong91")],
    "2002": [("Lepaye Wawa", "AS Police", 18, "kong02")],
    "2008": [("Alfred Mfoungang", "Diables Noirs", 7, "kong08")],
    "2009": [("Éric Niemba", "Diables Noirs", 22, "kong09")],
    "2016": [("Rox Thoury Oyoh", "Saint Michel de Ouenzé", 22, "kong2016")],
    "2017": [("Bercyl Obassi Ngatsongo", "Otohô", 16, "kong2017")],
}


def artilheiros() -> dict[str, list[tuple[str, str, int | None, str]]]:
    """Artilheiros conferidos nas duas fontes (D-75): temporada -> [(jogador, clube como a página, gols, fonte)]."""
    return {t: [(j, c, g, f"RSSSF ({pg}) e Wikipédia fr (artigo da temporada); D-75") for j, c, g, pg in xs]
            for t, xs in _TOPS_D75.items()}


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])
