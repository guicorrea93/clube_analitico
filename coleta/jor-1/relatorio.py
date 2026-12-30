"""Escreve o relatório da coleta (docs/coleta/jor-1.md) a partir do pacote e de data/coleta/jor-1/conferencia_detalhe.json.

Uso: python coleta/jor-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "jor-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "jor-1.md"

CABECALHO = """# Campeonato Jordaniano (1ª divisão) — coleta de dados

Gerado por `python coleta/jor-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/jor-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A: de 1944 a 2025/26, as edições da lista de
campeões da RSSSF; 2026/27, em andamento, fica de fora). Campeão: a lista da RSSSF (`jordchamp.html`); vice: o 2º da
tabela. Só o campeão de 1944 a 1966 e em 1992/93 e 1994/95 (nenhuma fonte confiável tem a tabela); 1944 com os quatro
participantes; 1993/94 com os dois primeiros (só jogos e pontos). Sem campeão: 1998 (abandonado), com a tabela do
abandono. Títulos: {titulos}.

**Fora do pacote:** a copa, a supercopa, o Shield (o "League Shield" de pré-temporada, 2001), a 2ª e a 3ª divisão; os
anos sem liga (1948, 1953, 1957, 1958, 1967 a 1969 e 2019/20).

**Fontes:** RSSSF (`data/coleta/jor-1/rsssf/`, pasta `tablesj/`: uma página por temporada, com a tabela; a tabela de
confrontos de 1980 a 1990; as rodadas com as datas e os autores de 1998 em diante); ogol (competição "liga-jordania",
jogos de 2017/18 em diante, `data/coleta/jor-1/ogol/` e `data/cache/ogol-jor-1/`); Wikipédia em inglês (artigos das
temporadas, com a tabela de 1970 em diante e, em parte, a matriz de resultados; os artigos dos clubes, em
`data/coleta/jor-1/wikipedia/`); Soccerway (pendências de fonte de 25/12/2026: a página de resultados de 2010/11, 2011/12
e 2012/13, que só mostra os ~103 últimos jogos de cada temporada; `coleta/jor-1/soccerway.py`,
`data/coleta/jor-1/soccerway/` e `data/cache/sw-jor-1/`): {sw_resumo}.

**Clubes:** {n_cl}, todos da Jordânia. Nome na grafia da Wikipédia em inglês, sem "SC"/"FC", com a cidade quando o nome
é também de um clube de outro país (Al-Faisaly de Amman, Al-Ahli de Amman, Al-Jazeera de Amman, Al-Arabi de Irbid,
Al-Hussein de Irbid...). Identidade pela regra D-29 a, pelos artigos dos clubes e pela RSSSF (motivos no
`coleta/jor-1/clubes_jor.py`): Al-Wehdat = Al-Deffatain (1986-1989); Al-Ahli = Koban Club (1944); Ittihad Al-Ramtha =
"Ramtha Union"; Al-Sarhan = Sama Al-Sarhan; Shabab Al-Ordon = Al-Qadisiya (decisão D-288, 30/12/2026); separados: Moghayer Al-Sarhan ≠
Al-Sarhan, Al-Hussein ≠ Shabab Al-Hussein, Al-Ramtha ≠ Ittihad Al-Ramtha.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem placar dado fica de fora. Jogos: a
RSSSF (as rodadas, com a data, e a tabela de confrontos, sem a data, juntas: o mesmo mando e o mesmo placar é o mesmo
jogo; o resto da tabela de confrontos entra sem a data); o ogol em 2025/26 e para conferir; a matriz da Wikipédia em
2011/12 (sem jogos na RSSSF nem no ogol), com a data e a rodada do Soccerway onde ele tem o jogo; o Soccerway em 2010/11
(a RSSSF só tem a tabela). Intervalo de datas na página (regra D-228, 25/12/2026: "Round 1 [Apr 20-22]", "[Nov 8,9]"):
o jogo fica sem data, com "data entre ... (a página dá só o intervalo)" na observação ({d228}). O desempate do título (1972, 1977, 1996/97, 2011/12) na fase
"Desempate do título". Correções com prova em `coleta/jor-1/explicacoes.py`. Classificação: a tabela final da RSSSF (a da
Wikipédia em 1996/97, quando a RSSSF só tem os pontos), com o campeão em cima; 2003/04 em fases (`parte2.py`). Pontos por
vitória tirados da tabela. Rebaixado: o marcado na tabela, o perdedor da "Relegation Playoff" da página (1976, 1988,
2010/11, 2013/14) e os de `explicacoes.REBAIXADO` (1996/97, a marca da RSSSF; 2005/06, o excluído), conferidos com a
temporada seguinte. Artilheiro (D-75): só quando duas fontes dão o mesmo jogador com os mesmos gols, entre a soma dos gols
com autor (95% dos gols e a temporada com todos os jogos), a lista "Topscorers" da RSSSF e o top_goalscorer da Wikipédia en.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares da
RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia; o Soccerway contra os jogos da RSSSF (2012/13) e da
matriz da Wikipédia (2011/12), no placar e na data.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor; sem cartões (nenhuma fonte acessível os tem).
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, clubes, conf, art = (ler(n) for n in ("edicoes", "partidas", "gols", "clubes", "conferencia", "artilheiros"))
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    por = Counter(p["temporada"] for p in part)
    sem = [e["temporada"] for e in ed if not por[e["temporada"]]]
    tit = Counter(e["campeao"] for e in ed if e["campeao"])
    d228 = Counter(p["temporada"] for p in part if "data entre" in p["observacao"])
    d228_txt = f"{sum(d228.values())} jogos: " + ", ".join(f"{t} {n}" for t, n in sorted(d228.items())) if d228 else "nenhum jogo"
    sw_t = Counter(p["temporada"] for p in part if p["fonte"] == "Soccerway")
    sw_d = Counter(p["temporada"] for p in part if "data do Soccerway" in p["observacao"])
    sw_resumo = "; ".join(x for x in (
        f"{sw_t['2010/11']} jogos de 2010/11 (de 110)" if sw_t["2010/11"] else "",
        f"2011/12, a data de {sw_d['2011/12'] + sw_t['2011/12']} jogos e os {sw_t['2011/12']} que a matriz da Wikipédia não tem"
        if sw_t["2011/12"] else "",
        f"2012/13, a data das rodadas 14 e 15 ({sw_d['2012/13']} jogos)" if sw_d["2012/13"] else "") if x)
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), d228=d228_txt, sw_resumo=sw_resumo,
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)} ({', '.join(sem)})").strip(), "",
           "| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |", "|---|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        out.append(f"| {t} | {e['num_clubes']} | {cf[t]['jogos']} | {cf[t]['gols']} | {cf[t]['gols_com_autor']} | "
                   f"{det[t]['fonte_jogos']} | {e['campeao'] or '—'}{' e ' + e['co_campeao'] if e.get('co_campeao') else ''} | {e['vice'] or '—'} |")
    out += ["", "## Conferência e observações, edição a edição", ""]
    arts = {}
    for a in art:
        arts.setdefault(a["temporada"], []).append(a)
    for e in ed:
        t = e["temporada"]
        d = det[t]
        linhas = [f"### {t}", "", f"- Formato: {d['formato']}.", f"- Jogos: {d['fonte_jogos']}."]
        linhas += [f"- {o.rstrip('.')}." for o in d["obs"]]
        for fonte, (ok, dif) in d["conf"].items():
            linhas.append(f"- {fonte}: {ok} placares iguais, {dif} diferentes.")
        if d["difs"]:
            linhas.append("- Diferenças: " + "; ".join(d["difs"]) + ".")
        if t in arts:
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']} ({a['clube']}), {a['gols']} ({a['fonte']})" for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
