"""Wikipédia do campeonato de Seicheles (data/coleta/sey-1/wikipedia/).

- tabelas(temporada): as tabelas dos artigos de temporada em francês ("Championnat des Seychelles de football 2000":
  "{{Foot classement| 1|[[Saint-Michel United]] |53|28|16| 5| 7|66|27|...}}", pontos antes dos jogos), 3ª fonte da
  tabela. Os artigos citam a RSSSF: confirmam a digitação, não o placar.
- campeoes(lingua): a lista de campeões do artigo da liga ("*1979 : [[Saint-Louis FC]]", "*[[...|2019-2020]] : [[Foresters
  FC]]"): 2ª fonte do campeão. A francesa (de 1979 a 2025/26, a mesma da RSSSF) é a que o importar confere; a inglesa
  (até 2024/25) e a portuguesa (até 2014) entram na conferência do relatório.
- artilheiros(): os artilheiros com duas fontes (COD1-009): a lista "Top goalscorers" do artigo em inglês e o
  "Topscorer" da página da RSSSF da temporada, com o mesmo jogador, clube e gols.
"""
from __future__ import annotations

import re

from baixar_wikipedia import arquivo


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\[\[(?:File|Image|Fichier):[^\]]*\]\]", "", c)
    c = re.sub(r"\{\{(?:center|nowrap|small)\|([^{}]*)\}\}", r"\1", c)
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    return re.sub(r"\s+", " ", c).strip()


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas do artigo da temporada em francês: [[{nome, j, v, e, d, gp, gc, pts}]], uma por bloco "Foot classement
    début" (os grupos e as fases de 2020/21 a 2022/23 são blocos separados)."""
    arq = arquivo(temporada, "fr")
    if not arq.exists():
        return []
    saida, atual = [], []
    for l in arq.read_text(encoding="utf-8").split("\n"):
        if "Foot classement début" in l:
            if atual:
                saida.append(atual)
            atual = []
            continue
        m = re.match(r"^\{\{Foot classement\|\s*\d+\s*\|(.*)$", l.strip())
        if not m:
            continue
        resto = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", m.group(1))
        resto = re.sub(r"\{\{[^{}|]*\}\}", "", resto)
        cel = [c.strip() for c in resto.split("|")]
        try:
            pts, j, v, e, d, gp, gc = (int(x) for x in cel[1:8])
        except ValueError:
            continue
        atual.append({"nome": _limpa(cel[0]), "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
    if atual:
        saida.append(atual)
    return [t for t in saida if len(t) >= 2]


def _temporada(rot: str) -> str:
    m = re.fullmatch(r"(\d{4})\s*[–−-]\s*(\d{2,4})", rot.strip())
    return f"{m.group(1)}/{m.group(2)[-2:]}" if m else rot.strip()


# rótulo da lista em inglês -> temporada do pacote (a lista rotula as temporadas de 2021/22 em diante pelo ano do fim)
_ROTULO_EN = {"2022": "2021/22", "2023": "2022/23", "2024": "2023/24", "2025": "2024/25"}


def campeoes(lingua: str = "fr") -> dict[str, tuple[str, str]]:
    """Lista de campeões do artigo da liga: temporada -> (campeão, ""). Os anos sem campeão ("pas de championnat",
    "saison de transition", "saison abandonnée", "Canceled", "no championship") ficam de fora. No título dividido de 2002
    ("[[La Passe FC]] et [[Saint-Michel United]] (titre partagé)") vale o primeiro, como na RSSSF."""
    from edicoes import EDICOES
    arq = arquivo("liga", lingua)
    if not arq.exists():
        return {}
    temporadas = {e.temporada for e in EDICOES}
    saida: dict[str, tuple[str, str]] = {}
    for l in arq.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^\*\s*(?:\[\[[^\]|]*\|)?(\d{4}(?:\s*[–−-]\s*\d{2,4})?)(?:\]\])?\s*:\s*(.*)$", l.strip())
        if not m:
            continue
        rot, txt = m.group(1), m.group(2)
        if re.search(r"(?i)pas de championnat|transition|abandonn|cancel|no championship|campeonato", _limpa(txt)) \
                or not re.search(r"\[\[|[A-Za-z]{3}", txt):
            continue
        t = _ROTULO_EN.get(rot, _temporada(rot)) if lingua == "en" else _temporada(rot)
        primeiro = re.search(r"\[\[([^\]]*)\]\]", txt)
        nome = _limpa(f"[[{primeiro.group(1)}]]") if primeiro else _limpa(txt)
        if t in temporadas:
            saida[t] = (nome, "")
    return saida


# artilheiros com duas fontes: rótulo da lista "Top goalscorers" da Wikipédia en -> (temporada, [(jogador, clube)],
# gols, página da RSSSF com o "Topscorer"). Ficam de fora 2003 (a RSSSF dá o Philip Zialor sem os gols; a Wikipédia,
# 16), 2018 (só a RSSSF: Kassah Voavy, 19) e os anos só da Wikipédia (2009 a 2012, 2016, 2017, 2019/20, 2022/23 a
# 2025/26): nesses o artilheiro sai da contagem dos gols com autor, quando quase todos os gols têm autor
ARTILHEIROS_2: dict[str, tuple[str, list[tuple[str, str]], int, str]] = {
    "2006": ("2006", [("Yelvanny Rose", "Anse Réunion FC")], 13, "sey06"),
    "2008": ("2008", [("Philip Zialor", "Saint Michel United")], 22, "sey08"),
}


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Artilheiros de ARTILHEIROS_2 (duas fontes), conferidos com a lista da Wikipédia en (mesmo rótulo e mesmos gols):
    temporada -> [(jogador, clube, gols, fonte)]."""
    arq = arquivo("liga", "en")
    if not arq.exists() or not ARTILHEIROS_2:
        return {}
    t = arq.read_text(encoding="utf-8")
    t = t[t.index("==Top goalscorers=="):t.index("==Multiple hat-tricks==")]
    wiki = {}
    for bloco in t.split("\n|-")[1:]:
        cel = [_limpa(c) for c in re.split(r"\n\||\|\|", "\n" + re.sub(r"align=left\|", "", bloco).strip()) if c.strip()]
        cel = [c for c in cel if c]
        if len(cel) >= 4 and re.fullmatch(r"\d{4}(?:[−–-]\d{2})?", cel[0]) and re.fullmatch(r"\d+", cel[3]):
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
        for lg in ("fr", "en", "pt"):
            c = campeoes(lg)
            print(lg, len(c), list(c.items())[:3], list(c.items())[-3:])
        print(artilheiros())
