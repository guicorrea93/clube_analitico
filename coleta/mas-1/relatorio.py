"""Escreve o relatório da coleta (docs/coleta/mas-1.md) a partir do pacote e de data/coleta/mas-1/conferencia_detalhe.json.

Uso: python coleta/mas-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "mas-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "mas-1.md"

CABECALHO = """# Campeonato Malaio (1ª divisão) — coleta de dados

Gerado por `python coleta/mas-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/mas-1/pacote/`.

**Edições:** {n_ed}, de 1982 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026): Liga Malaysia (1982-1988, a fase
de classificação da Malaysia Cup), Liga Semi-Pro Divisyen 1 (1989-1993), Liga Perdana (1994-1997), Liga Perdana 1
(1998-2003) e Malaysia Super League (2004 em diante; 2005/06 a 2007/08 de dois anos, 2024/25 e 2025/26 também).
Campeão, vice e 3º: a lista da RSSSF (`malaychamp.html`). 2020 interrompida pela covid. Títulos: {titulos}.

**Fora do pacote:** 1979 a 1981 (a liga era a fase de classificação da Malaysia Cup, sem campeão), a Malaysia Cup, a FA
Cup, a Charity Shield, a 2ª divisão (Premier League) e a 3ª (FAM League), os campeonatos estaduais e a repescagem.

**Fontes:** RSSSF (`data/coleta/mas-1/rsssf/`, pasta `tablesm/`: uma página por temporada, ver `ARQUIVO` no
`ler_rsssf.py`; tabelas de todas, com só os pontos em 1987, 1989, 1990, 1991 e 1993 e só os 3 primeiros em 1982; jogos
de 1989 (25 conhecidos), 1994, 1995 e 1996 em parte, de 1997 a 2010 e de 2013 em diante; autores dos gols em vários anos
antigos); ogol (competição "liga-malaia", jogos de 2009, 2010 e de 2013 a 2024/25: `data/coleta/mas-1/ogol/` e
`data/cache/ogol-mas-1/`; a hora passada do horário de Brasília para o da Malásia); Wikipédia em inglês (artigos das
temporadas de 1989 em diante, com a tabela e a matriz de resultados, e os artigos dos clubes, em
`data/coleta/mas-1/wikipedia/`); arquivo malaysiafootball-dimos (blog, `data/coleta/mas-1/dimos/`, `ler_dimos.py`):
os jogos de 1987 e 1989 e a tabela de 1987, só onde fecham com a RSSSF (decisão D-98). Da revisão de 16/12/2026: o
transfermarkt (datas de 15 jogos do ogol e os artilheiros de 2017 a 2022, `data/cache/tmart-mas-1/`), o Soccerway (o
placar de 2001 e 3 datas de 2017 e 2019, `data/cache/sw-mas-1/`) e a Wikipédia em malaio (artilheiros). A ESPN não tem a
liga. Das pendências de fonte de 25/12/2026 (`coleta/mas-1/extras.py`): o transfermarkt por rodada (`tm_rodadas.py`,
2016 a 2025/26: autores dos gols e público; `data/coleta/mas-1/transfermarkt/`, páginas em `data/cache/tm-mas-1/`), a
Wikipédia em malaio (`wiki_ms.py`, `data/coleta/mas-1/wikipedia/ms/`: as caixas de jogo de 2009, 2012, 2016, 2017,
2024/25 e 2025/26, com autores e público, e as matrizes de resultados de 2011 e 2012) e o Soccerway (`soccerway.py`,
data e rodada de 2011 e 2012). Com elas entram os 182 jogos de 2011 e os 182 de 2012 (as matrizes da en e da ms, com
o calendário do transfermarkt e as caixas da ms em 2012 e o Soccerway em 2011), que refazem a tabela da RSSSF nos 14
clubes (o critério da D-98); 2011 tem 69 jogos sem data (rodadas 1 a 10, sem fonte com a data).

**Clubes:** {n_cl}, com o país (Singapore FA e Lions XII, de Singapura; Brunei FA e DPMM, do Brunei). Nome atual (ou o
último), sem "FC"; os times estaduais com o nome do estado. Identidade pela regra D-29 a, pelos artigos dos clubes
(motivos no `coleta/mas-1/clubes_mas.py`): a privatização dos times estaduais (2020-2021) é troca de nome (Kuala Lumpur
City = Federal Territory; Sri Pahang = Pahang FA; Kedah Darul Aman = Kedah FA...); Johor Darul Ta'zim = Johor FC ≠
Johor FA (campeão de 1991); Kelantan The Real Warriors = Kelantan Darul Naim = Kelantan United (D-97); o "Air Force" de
1988 é o ATM (D-96); separados: Kelantan ≠ Kelantan The Real Warriors, Sarawak ≠ Sarawak United, Melaka United ≠
Melaka FC ≠ Melaka Telekom, Brunei FA ≠ DPMM, Singapore FA ≠ Lions XII.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; jogo
abandonado sem placar dado fica de fora. A liga nunca teve mata-mata: o da página é da Malaysia Cup. Jogos: da RSSSF onde
o ogol não tem, do ogol nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol
discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do
ogol é a do dia seguinte ou põe um clube em dois jogos no dia. Jogo de rodada com vários dias na RSSSF ("[Apr 5,6]",
"[Jul 24-26]", "[23/24.03]"; 40 de 1997, 35 de 1998 e 5 de 1999, sem outra fonte com o dia): sem data, com "data entre
... (a página dá só o intervalo)" na observação (D-228, 25/12/2026; o 1º dia só ordena os jogos, e os ids não mudam).
Jogo suspenso e completado depois do minuto em que parou (3: 2023 e 2024/25): um jogo só, com o placar final, a data do
início e a nota "suspenso em ... e completado em ..." (D-259; a data do fim só ordena os jogos).
Autores dos gols das fontes novas só no jogo de mesmo placar e com os gols somando o placar, lado a lado; o público só
onde o pacote não tinha. Correções com prova em `coleta/mas-1/explicacoes.py`.
Classificação: a tabela final da RSSSF; quando ela só tem os pontos, as vitórias, empates, derrotas e gols da
Wikipédia (1989, 1990 e 1993) ou do arquivo dimos (1987), com os pontos, a ordem e as notas da RSSSF; o campeão e o vice
em cima. Pontos por vitória tirados da tabela, ou da época quando a tabela não tem vitórias (2 em 1983 e de 1990 a 1992;
1999: o empate decidido nos pênaltis vale 2 ou 1). Rebaixado: o marcado na tabela da RSSSF e, fora do padrão
(repescagem, play-off, divisão da liga em 1989, queda que a RSSSF não marca), o que a fonte chama de queda, com o motivo
na observação (D-18); quem caiu em campo e ficou pela desistência de outro (2009, Sri Pahang) fica com a marca e a
nota (D-319); as saídas sem queda (desistência, licença negada, expulsão) com a nota da fonte. Artilheiro: a soma
dos gols com autor quando ao menos 95% dos gols têm autor (menos onde há autores das caixas da Wikipédia ms, que dão o
mesmo jogador com dois nomes); onde duas fontes dão o mesmo jogador e os mesmos gols (D-75), fica o delas.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
do ogol contra os da RSSSF e os que ficam contra a matriz da Wikipédia; os do transfermarkt (rodadas e, em 2005, o
calendário) e os das caixas da Wikipédia ms contra os do pacote.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor; sem cartões (o transfermarkt por rodada só tem as expulsões, sem os
amarelos) e sem estádio (as caixas da ms escrevem o mesmo estádio de vários jeitos).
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
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)} ({', '.join(sem)})").strip(), "",
           "| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |", "|---|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        out.append(f"| {t} | {e['num_clubes']} | {cf[t]['jogos']} | {cf[t]['gols']} | {cf[t]['gols_com_autor']} | "
                   f"{det[t]['fonte_jogos']} | {e['campeao'] or '—'} | {e['vice'] or '—'} |")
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
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']} ({a['clube']}), {a['gols']}" for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
