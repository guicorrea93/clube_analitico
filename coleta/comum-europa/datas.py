"""Datas das fontes: correções comuns a todas as ligas.

- data_ogol: o ano "0000" do ogol (SCO1-001).
- data_por_fontes (26/12/2026; KAZ1-014, GEO1-001, UKR1-005, BLR1-001, RUS1-004): em jogo adiado, antecipado ou fora do
  fim de semana o ogol dá a data da RODADA; quando o transfermarkt e a RSSSF (ou outras duas fontes independentes)
  concordam num outro dia, fica o delas, com a nota.
- corrigir_par (26/12/2026; KAZ1-013, CRO1-005): "2 fontes contra 1" quando o ogol inverte o MANDO dos dois jogos do par:
  troca-se o mando, não o placar.
"""
from __future__ import annotations

from collections import Counter
from datetime import date

NOME_FONTE = {"tm": "transfermarkt", "transfermarkt": "transfermarkt", "rsssf": "RSSSF", "ogol": "ogol", "espn": "ESPN",
              "soccerway": "Soccerway", "wiki_ru": "Wikipédia ru", "wiki": "Wikipédia"}


def data_ogol(data: str | None, ano_inicio: int, ano_civil: bool = False) -> str | None:
    """A data do link do ogol, para os importadores. Nos jogos antigos o ogol grava o ano como "0000" (SCO1-001):
    "0000-MM-DD" fica com o ano pela temporada (de julho em diante, o ano de início; senão, o seguinte; numa liga de ano
    civil, o próprio ano) e "0000-00-00" fica sem data. O calendário guarda a data como o ogol dá."""
    if not data or not data.startswith("0000"):
        return data
    mes = data[5:7]
    if mes == "00" or data[8:10] == "00":
        return None
    return f"{ano_inicio if ano_civil or int(mes) >= 7 else ano_inicio + 1}{data[4:]}"


FEMININO = {"RSSSF", "ESPN", "Wikipédia", "Wikipédia ru", "Wikipédia en"}


def _art(nome: str) -> str:
    return ("a " if nome in FEMININO else "o ") + nome


def _de(nome: str) -> str:
    return ("da " if nome in FEMININO else "do ") + nome


def _br(d: str) -> str:
    return f"{date.fromisoformat(d):%d/%m/%Y}"


def data_por_fontes(datas: dict[str, str | None], base: str = "ogol", minimo: int = 2) -> tuple[str | None, str, str | None]:
    """A data do jogo pelas fontes: {fonte: "AAAA-MM-DD" ou None}, com a fonte-base (a que o importador usa, o ogol) e as
    outras ("tm"/"transfermarkt", "rsssf", "soccerway", "espn", "wiki_ru"...). Devolve (data, fonte, nota):
    - pelo menos `minimo` fontes além da base concordam num dia diferente do da base: fica esse dia, com a nota
      "data do transfermarkt e da RSSSF; o ogol dá 12/05/2001" (sem a base: "...; o ogol não tem o jogo"). Sem
      "(a data da rodada)": a base pode estar 1 dia fora, ter trocado o par ou dar a data antiga do jogo remarcado;
    - senão, fica a da base (sem nota), ou, sem a base, a 1ª data que houver (sem nota: o importador diz a fonte).
    Use para a RSSSF só a data própria do jogo (o colchete da linha, ou o da rodada quando a página põe os adiados à
    parte com a data deles): o cabeçalho de vários dias é intervalo (intervalos.py). Duas fontes que copiam uma da outra
    não contam como duas (a Wikipédia en que repete a RSSSF)."""
    b = datas.get(base)
    outras = Counter(d for f, d in datas.items() if f != base and d)
    if outras:
        d, n = outras.most_common(1)[0]
        if n >= minimo and d != b and sum(1 for k in outras.values() if k == n) == 1:
            quem = sorted((f for f, x in datas.items() if f != base and x == d), key=lambda f: list(datas).index(f))
            txt = "data " + " e ".join(_de(NOME_FONTE.get(f, f)) for f in quem)
            if b:
                return d, "+".join(quem), f"{txt}; {_art(NOME_FONTE.get(base, base))} dá {_br(b)}"
            return d, "+".join(quem), f"{txt}; {_art(NOME_FONTE.get(base, base))} não tem o jogo"
    if b:
        return b, base, None
    if outras:
        f, d = next((f, d) for f, d in datas.items() if f != base and d)
        return d, f, None
    return None, base, None


def corrigir_par(jogos: list[dict], referencia: list[tuple], m: str = "m", v: str = "v", gm: str = "gm",
                 gv: str = "gv") -> list[tuple[dict, str]]:
    """Os jogos de UM par de clubes (ida e volta) na fonte-base (o ogol) contra a referência de duas fontes que concordam
    (a matriz da Wikipédia e a RSSSF): [(mandante, visitante, gols do mandante, gols do visitante), ...].

    Devolve [(jogo, ação)] com ação:
    - "ok": o jogo está na referência como está;
    - "trocar_mando": o mesmo jogo visto do outro lado ((v, m, gv, gm) está na referência): o ogol inverteu o mando; troque
      mandante e visitante E os gols junto (cada clube fica com os gols dele), e a data fica (KAZ1-013, CRO1-005);
    - "trocar_placar": o mando bate mas o placar não, e a troca de mando não explica: o placar é o da referência (o que
      sobrou dela para este mando);
    - "conflito": nada explica (mais jogos de um lado, placar que não existe na referência): decida à mão.
    A ordem importa: primeiro o que bate, depois a troca de mando, por último a troca de placar (o código antigo trocava o
    placar entre as datas do ogol quando o erro era o mando)."""
    ref = Counter(tuple(r) for r in referencia)
    res: list = [None] * len(jogos)
    for i, j in enumerate(jogos):
        k = (j[m], j[v], j[gm], j[gv])
        if ref[k]:
            ref[k] -= 1
            res[i] = (j, "ok")
    for i, j in enumerate(jogos):
        if res[i]:
            continue
        k = (j[v], j[m], j[gv], j[gm])
        if ref[k]:
            ref[k] -= 1
            res[i] = (j, "trocar_mando")
    for i, j in enumerate(jogos):
        if res[i]:
            continue
        mesmo = [r for r, n in ref.items() if n and r[:2] == (j[m], j[v])]
        if len(mesmo) == 1:
            ref[mesmo[0]] -= 1
            res[i] = (j, "trocar_placar")
        else:
            res[i] = (j, "conflito")
    return res
