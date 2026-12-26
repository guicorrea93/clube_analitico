"""Leitor das páginas por ano do kazhe.lv ("Latvijas futbola vēsture 1907-1940", https://kazhe.lv/futbols/gadi/<ano>),
para os jogos da liga letã antes da guerra (ajustes da coleta Europa, 25/12/2026).

Cada página traz, por torneio, a matriz de resultados em <table>: o cabeçalho é uma célula vazia, as siglas dos clubes e
as colunas "Vārti" (gols), "Punkti" (pontos) e "Vieta" (posição), em qualquer ordem; cada linha é o clube, as células
contra os outros (a linha é o mandante, a coluna o visitante) e os números dele. Formatos das células:
  "3:1"   placar;
  "w:o"   vitória por W.O. do clube da linha ("w:0" é o mesmo); "o:w" é a derrota por W.O. dele (a tabela conta a vitória
          ou a derrota, sem gols, como no arg-1);
  "-"     o jogo não houve na matriz (turno único: a metade de baixo vem com "-"; ou o jogo não foi disputado);
  vazio   a diagonal ou o jogo que falta (às vezes a página não achou o resultado).
A primeira matriz da página é a do campeonato: a Virslīga (1927 a 1940; a página de 1938 é a temporada 1937/38, a de 1939
a 1938/39 e a de 1940 a 1939/40) ou a 1ª classe / A klase de Riga (1922 a 1926). Não há datas nem rodadas.

Uso como biblioteca: matriz(arq) -> {"titulo", "clubes": [nome], "jogos": [{"m", "v", "gm", "gv", "wo"}], "faltam",
"numeros": {nome: (gols pró, gols contra, pontos)}, "turno_unico"}. Uso direto: python coleta/lva-1/kazhe.py (mede a
cobertura das páginas baixadas).
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
# temporada do pacote -> ano da página do kazhe.lv
PAGINA = {**{str(a): a for a in range(1922, 1937)}, "1937/38": 1938, "1938/39": 1939, "1939/40": 1940}


def _limpo(x: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", x)).strip()


def tabelas(t: str) -> list[tuple[str, list[str], list[list[str]]]]:
    """As tabelas da página: (título da seção logo acima, cabeçalho, linhas)."""
    res = []
    for m in re.finditer(r"<table>(.*?)</table>", t, re.S):
        tit = re.findall(r"<h[1-5][^>]*>(.*?)</h[1-5]>", t[:m.start()], re.S)
        cab = [_limpo(x) for x in re.findall(r"<th[^>]*>(.*?)</th>", m.group(1), re.S)]
        linhas = [[_limpo(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
                  for tr in re.findall(r"<tr>(.*?)</tr>", m.group(1), re.S)]
        res.append((_limpo(tit[-1]) if tit else "", cab, [l for l in linhas if l]))
    return res


def matriz(arq: Path) -> dict | None:
    """A primeira matriz da página (a do campeonato)."""
    t = arq.read_bytes().decode("utf-8", "replace")
    for tit, cab, linhas in tabelas(t):
        n = len(linhas)
        if cab[:1] != [""] or len(cab) < n + 1:
            continue
        nomes = [l[0] for l in linhas]
        extra = [c.lower() for c in cab[n + 1:]]
        numeros = {}
        for l in linhas:
            d = dict(zip(extra, l[n + 1:]))
            gols = re.match(r"^(\d+)\s*[-:]\s*(\d+)$", d.get("vārti", ""))
            pts = d.get("punkti", "")
            numeros[l[0]] = (int(gols.group(1)) if gols else None, int(gols.group(2)) if gols else None,
                             int(pts) if pts.isdigit() else None)
        jogos, faltam, traco = [], 0, 0
        for i, l in enumerate(linhas):
            for k, cel in enumerate(l[1:n + 1]):
                if k == i:
                    continue
                c = cel.strip().lower()
                g = re.match(r"^(\d+):(\d+)$", c)
                if g:
                    jogos.append({"m": nomes[i], "v": nomes[k], "gm": int(g.group(1)), "gv": int(g.group(2)), "wo": None})
                elif c in ("w:o", "w:0"):
                    jogos.append({"m": nomes[i], "v": nomes[k], "gm": None, "gv": None, "wo": "m"})
                elif c in ("o:w", "0:w"):
                    jogos.append({"m": nomes[i], "v": nomes[k], "gm": None, "gv": None, "wo": "v"})
                elif c == "-":
                    traco += 1
                else:
                    faltam += 1
        turno_unico = traco == n * (n - 1) // 2 and all(
            linhas[i][k + 1].strip() == "-" for i in range(n) for k in range(i))
        return {"titulo": tit, "clubes": nomes, "jogos": jogos, "faltam": faltam + (0 if turno_unico else traco),
                "numeros": numeros, "turno_unico": turno_unico}
    return None


def tabela(m: dict, pontos_vitoria: int = 2) -> dict[str, list[int]]:
    """A tabela calculada dos jogos da matriz: {clube: [jogos, vitórias, empates, derrotas, gols pró, gols contra,
    pontos]}; o W.O. conta a vitória (ou a derrota) sem gols."""
    calc = {c: [0] * 7 for c in m["clubes"]}
    for j in m["jogos"]:
        if j["wo"]:
            for c, ganhou in ((j["m"], j["wo"] == "m"), (j["v"], j["wo"] == "v")):
                calc[c][0] += 1
                calc[c][1 if ganhou else 3] += 1
                calc[c][6] += pontos_vitoria if ganhou else 0
            continue
        for c, p, q in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
            calc[c][0] += 1
            calc[c][4] += p
            calc[c][5] += q
            if p > q:
                calc[c][1] += 1
                calc[c][6] += pontos_vitoria
            elif p == q:
                calc[c][2] += 1
                calc[c][6] += 1
            else:
                calc[c][3] += 1
    return calc


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for t, a in PAGINA.items():
        arq = AQUI.parent.parent / "data" / "coleta" / "lva-1" / "kazhe" / f"gadi_{a}.html"
        m = matriz(arq) if arq.exists() else None
        print(t, "sem página" if not m else f"{m['titulo']}: {len(m['clubes'])} clubes, {len(m['jogos'])} jogos, faltam "
              f"{m['faltam']}{', turno único' if m['turno_unico'] else ''}")
