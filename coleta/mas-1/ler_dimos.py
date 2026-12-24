"""Lê os jogos da fase de liga das páginas do arquivo malaysiafootball-dimos (blog com o resultado, a data e o estádio de
cada jogo, citado pela Wikipédia en), 1986 a 1992: data/coleta/mas-1/dimos/<ano>.html (as páginas da revisão de
16/12/2026, data/cache/revisao/MAS1/dimos_<ano>.html, mesmas URLs de URL abaixo).

Decisão D-98 (MAS1-D3, MAS1-022): o blog entra só onde os jogos fecham com a tabela da RSSSF, com a fonte escrita e um
aviso. A conferência é feita no importar.py; aqui só a leitura.

Formato da página (em malaio):
- data: "Jun 12, 1987 (Jumaat)", "Mei 05, 1990 (Sabtu)" (meses em malaio: Mac, Mei, Julai, Ogos, Disember);
- jogo: "Brunei 0-3 Pahang Std Negara Hassanal Bolkiah, BSB"; nota entre parênteses depois do placar ("(aet, penalti
  3-1, agg 2-2)") nos jogos de mata-mata;
- blocos: "Piala Malaysia 1987" (até 1988 a liga era a fase de classificação da Malaysia Cup; o mata-mata vem depois,
  em "Suku Akhir", "Separuh Akhir" e "Akhir"), "Divisyen 1" (1989 a 1992; "Pusingan Pertama/Kedua" são os turnos),
  "Divisyen 2", "Piala FA", "Piala Sumbangsih" (fora).

Uso como biblioteca: jogos(ano) -> [{"data", "mandante", "visitante", "gm", "gv", "linha"}] (nomes do blog); para ver:
python coleta/mas-1/ler_dimos.py <ano>
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "mas-1" / "dimos"
URL = {
    1986: "https://malaysiafootball-dimos.blogspot.com/2011/11/piala-malaysia-1986.html",
    1987: "https://malaysiafootball-dimos.blogspot.com/2011/10/piala-malaysia-1987.html",
    1988: "https://malaysiafootball-dimos.blogspot.com/2011/09/piala-malaysia-1988.html",
    1989: "https://malaysiafootball-dimos.blogspot.com/2011/10/liga-semi-pro-1989.html",
    1990: "https://malaysiafootball-dimos.blogspot.com/2011/10/liga-semi-pro-1990.html",
    1991: "https://malaysiafootball-dimos.blogspot.com/2011/12/liga-semi-pro-1991.html",
    1992: "https://malaysiafootball-dimos.blogspot.com/2012/03/liga-semi-pro-1992.html",
}
MES = {"jan": 1, "feb": 2, "mac": 3, "apr": 4, "mei": 5, "jun": 6, "jul": 7, "ogo": 8, "sep": 9, "okt": 10, "nov": 11,
       "dis": 12}
DATA = re.compile(r"([A-Za-z]{3})[a-z]* (\d{1,2}), (\d{4})")
JOGO = re.compile(r"([A-Z][\w .'&-]*?) (\d+)-(\d+)( \([^)]*\))? ([A-Z][\w .'&-]*?)(?: Std\b| Stadium\b|$)")
BLOCO = re.compile(r"(?i)^(divisyen|piala|playoff|layak)\b")
SUB = re.compile(r"(?i)^(pusingan|suku|separuh|akhir|kumpulan|perlawanan)\b")
MATA_MATA = re.compile(r"(?i)^(suku|separuh|akhir)")


def texto(ano: int) -> str:
    arq = PASTA / f"{ano}.html"
    if not arq.exists():
        return ""
    s = arq.read_text(encoding="utf-8", errors="replace")
    i = s.find("class='post-body")
    j = s.find("class='post-footer", i)
    t = re.sub(r"<br ?/?>", "\n", s[i:j])
    t = re.sub(r"<[^>]+>", " ", t)
    return html.unescape(re.sub(r"[ \t\xa0]+", " ", t))


def jogos(ano: int) -> list[dict]:
    """Os jogos da fase de liga: o bloco "Piala Malaysia <ano>" antes do mata-mata (1986 a 1988) ou "Divisyen 1"
    (1989 a 1992)."""
    saida, data, bloco, sub = [], None, "", ""
    for linha in texto(ano).splitlines():
        s = linha.strip()
        if not s:
            continue
        m = DATA.match(s)
        if m and m.group(1).lower()[:3] in MES:
            data = f"{m.group(3)}-{MES[m.group(1).lower()[:3]]:02d}-{int(m.group(2)):02d}"
            continue
        if not re.search(r"\d+-\d+", s):
            if BLOCO.match(s):
                bloco, sub = s, ""
            elif SUB.match(s):
                sub = s
            continue
        j = JOGO.match(s)
        if not j or not data:
            continue
        da_liga = (bloco.lower().startswith("divisyen 1") if ano >= 1989 else
                   bloco.lower().startswith(f"piala malaysia {ano}")) and not MATA_MATA.match(sub)
        if da_liga and not j.group(4):   # jogo com nota "(aet, agg ...)" é de mata-mata
            saida.append({"data": data, "mandante": j.group(1).strip(), "visitante": j.group(5).strip(),
                          "gm": int(j.group(2)), "gv": int(j.group(3)), "linha": s})
    return saida


LINHA_TABELA = re.compile(r"^(\d+) \*?([A-Za-z][\w .'&-]*?) (\d+) (\d+) (\d+) (\d+) (\d+) (\d+) -?\d+ (-?\d+)$")


def tabela(ano: int) -> list[dict]:
    """A tabela da fase de liga do blog ("Rk Kedudukan P M S K J B PG Mata" ou "Rk Divisyen 1 ..."; P jogos, M
    vitórias, S empates, K derrotas, J gols pró, B gols contra, PG saldo, Mata pontos): a primeira depois do cabeçalho
    da liga (a de "Kedudukan" com os anos anteriores, no começo das páginas de 1986 a 1988, não tem esse formato)."""
    saida, dentro = [], False
    for linha in texto(ano).splitlines():
        s = linha.strip()
        if s.startswith("Rk "):
            if saida:
                break
            dentro = ano < 1989 or "divisyen 1" in s.lower()
            continue
        m = LINHA_TABELA.match(s) if dentro else None
        if m:
            g = [int(x) for x in m.groups()[2:]]
            saida.append({"pos": int(m.group(1)), "nome": m.group(2).strip(" ."), "jogos": g[0], "v": g[1], "e": g[2],
                          "d": g[3], "gp": g[4], "gc": g[5], "pontos": g[6]})
        elif dentro and saida:
            break
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    js = jogos(int(sys.argv[1]))
    for x in js:
        print(x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"])
    print(len(js), "jogos")
