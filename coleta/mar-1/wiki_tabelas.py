"""Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/mar-1/wikipedia/en_<temporada>.txt) e a
lista de campeões ("List of Moroccan football champions"), com vice e artilheiro.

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
    c = re.sub(r"^\s*style=\"[^\"]*\"\s*\|", "", c)                  # célula com cor ("style=...|")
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


def _linhas_lista() -> list[list[str]]:
    """Linhas das tabelas da lista de campeões (fora a da "Ligue de la Libre", liga paralela que fica de fora)."""
    t = arquivo("campeoes").read_text(encoding="utf-8")
    i, j = t.find("Ligue de la Libre"), t.find("After Independence")
    if i >= 0 and j > i:
        t = t[:i] + t[j:]
    saida = []
    for r in t.split("\n|-"):
        cel = [c for c in re.split(r"\n\||\|\|", r) if c.strip()]
        if cel and _temporada(cel[0]):
            saida.append(cel)
    return saida


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista de campeões ("List of Moroccan football champions"): temporada -> (campeão, vice) ("" quando não houve)."""
    saida = {}
    for cel in _linhas_lista():
        temp = _temporada(cel[0])
        camp = re.sub(r"\s*\(\d+\)\s*$", "", _limpa(cel[1])) if len(cel) > 1 else ""
        if re.match(r"(No|Not) (completed|played|finished|held)|abandon", camp, re.I):
            camp = ""
        vice = _limpa(cel[2]) if len(cel) > 2 and not re.fullmatch(r"\d+", _limpa(cel[2])) else ""
        saida.setdefault(temp, (camp, vice))
    return saida


def artilheiros() -> dict[str, list[tuple[str, str, int]]]:
    """Lista de campeões, colunas de artilheiro (desde 1956/57): temporada -> [(jogador, clube como na Wikipédia, gols)]."""
    saida: dict[str, list] = {}
    for cel in _linhas_lista():
        if len(cel) >= 6 and (g := re.match(r"\s*(\d+)", _limpa(cel[5]))):
            # artilheiros empatados vêm na mesma célula, separados por "----" ou <br>: um par (jogador, clube) por linha
            sep = r"\s*(?:-{4,}|<br\s*/?>)\s*"
            jogs = [_limpa(re.sub(r"\{\{flagicon\|[^}]*\}\}", "", x)) for x in re.split(sep, cel[3])]
            clus = [_limpa(x) for x in re.split(sep, cel[4])]
            for k, jog in enumerate(jogs):
                if jog:
                    saida.setdefault(_temporada(cel[0]), []).append((jog, clus[min(k, len(clus) - 1)], int(g.group(1))))
    return saida


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb][:4])


def tabela_fr(nome: str) -> list[dict]:
    """Tabela "Classement final" de um artigo de temporada da Wikipédia fr (data/coleta/mar-1/wikipedia/fr_<nome>.txt),
    no modelo "Foot classement" (posição, clube, pontos, J, V, N, D, GP, GC): [{pos, nome, j, v, e, d, gp, gc, pts,
    obs}]; "↓" vira "Relegated". Só onde o Guilherme liberou a fr (D-61: 1973/74, o vice e a tabela)."""
    arq = arquivo("x").parent / f"fr_{nome}.txt"
    t = arq.read_text(encoding="utf-8") if arq.exists() else ""
    saida = []
    for m in re.finditer(r"\{\{Foot classement\s*\|\s*(\d+)\s*\|(.*?)\}\}\s*\n", t):
        cels = [c.strip() for c in re.split(r"\|(?![^\[]*\]\])", m.group(2))]
        nums = [int(c) for c in cels[1:9] if re.fullmatch(r"\d+", c)]
        if len(nums) < 7:
            continue
        pts, j, v, e, d, gp, gc = nums[:7]
        saida.append({"pos": int(m.group(1)), "nome": _limpa(re.sub(r"\'\'\'.*", "", cels[0])), "j": j, "v": v, "e": e,
                      "d": d, "gp": gp, "gc": gc, "pts": pts,
                      "obs": "Relegated" if "↓" in cels[0] or "relégué" in m.group(2) else ""})
    return saida
