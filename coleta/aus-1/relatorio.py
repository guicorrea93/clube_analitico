"""Escreve o relatório da coleta (docs/coleta/aus-1.md) a partir do pacote e de data/coleta/aus-1/conferencia_detalhe.json.

Uso: python coleta/aus-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "aus-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "aus-1.md"

CABECALHO = """# Campeonato Australiano (1ª divisão) — coleta de dados

Gerado por `python coleta/aus-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/aus-1/pacote/`.

**Edições:** {n_ed}, de 1977 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026): National Soccer League (1977 a
2003/04) e A-League (2005/06 em diante); 2004/05 sem liga. Campeão: a lista da RSSSF (`auschamp.html`), o vencedor da
Grand Final desde 1984 (antes, o primeiro da tabela); a melhor campanha da fase regular (Premier) na observação. Vice:
o perdedor da Grand Final (RSSSF e Wikipédia; até 1983, o 2º da tabela). Títulos: {titulos}.

**Fora do pacote:** as ligas estaduais, as copas (NSL Cup, FFA Cup / Australia Cup), o Australian Championship, a
W-League / A-League Women e os campeonatos de antes de 1977.

**Fontes:** RSSSF (`data/coleta/aus-1/rsssf/`, pasta `tablesa/`: uma página por temporada, menos 1986, 1989/90 e
1990/91, que vêm das tabelas finais `aushist.html`; jogos da fase regular de 1987 em parte e de 1996/97 a 2003/04, e da
fase final de todas); ogol (competição "liga-australiana", jogos da fase regular de 1977 a 1983 e de 2005/06 em diante:
`data/coleta/aus-1/ogol/` e `data/cache/ogol-aus-1/`); ozfootball.net (arquivo de John Punshon e Greg Stock, aceito na
D-124: os jogos da fase regular de 1984 a 1993/94, e de 1994/95 e 1995/96 (estendida pelo Guilherme em 24/12/2026),
nas temporadas em que a tabela refeita fecha com a da RSSSF, a fase final de 1989/90 e 1990/91, as datas e os mandos que
faltam na RSSSF e os artilheiros; `data/coleta/aus-1/ozfootball/`);
Wikipédia em inglês (lista de campeões com o vice, artigos das temporadas e dos clubes, em `data/coleta/aus-1/wikipedia/`).
Fontes novas das pendências de fonte de 25/12/2026, só na A-League (2005/06 em diante) e só no jogo com o mesmo placar do
pacote: o transfermarkt (`baixar_tm.py`, rodadas e fase final, `data/coleta/aus-1/transfermarkt/`: autores dos gols
quando somam o placar, lado a lado, e público) e a ESPN (`baixar_espn.py`, liga aus.1, `data/coleta/aus-1/espn/`:
estádio, cartões amarelos e vermelhos, o público e os autores que o transfermarkt não deu, e a hora). As datas, os mandos
e os placares não mudam por elas. Artilheiros da A-League: a soma dos gols com autor contra o infobox da Wikipédia en (D-75).
Também das pendências de fonte: 1984 entra com os jogos do ozfootball (a página repetia 3 blocos de jogo; sem as cópias, a
tabela fecha com a da RSSSF); de 1996/97 a 2003/04, os autores e o público dos jogos da RSSSF pelas páginas das rodadas e
da fase final do ozfootball (quando a lista de gols de cada lado soma o placar). Procurados sem proveito: FBref (403), o
site da A-League (aleagues.com.au, jogos num widget da Opta), o Trove (a API pede chave) e os artigos de temporada dos
clubes de 1977 a 1983 na Wikipédia en (copiam o ozfootball: não são 3ª fonte para as datas e os mandos).

**Clubes:** {n_cl}, com o país (os da Nova Zelândia: Football Kingz, New Zealand Knights, Wellington Phoenix e Auckland
FC). Nome atual (ou o último); homônimos de outro país com a cidade (Western United de Melbourne, Carlton de Melbourne,
Western Suburbs de Sydney). Identidade pela regra D-29 a, pelos artigos dos clubes (motivos no
`coleta/aus-1/clubes_aus.py`): trocas de nome (Hakoah Sydney City East = Eastern Suburbs = Sydney City; South Melbourne;
Melbourne Knights = Melbourne Croatia; Sydney United = Sydney Croatia; Brisbane Roar = Queensland Roar; Melbourne City =
Melbourne Heart; Newcastle Jets = o Newcastle United da NSL...); separados: Newcastle KB United, Rosebud United,
Breakers e Jets; Football Kingz e New Zealand Knights; Brisbane Lions e Brisbane Roar (D-125 e D-126). O clube de
Morwell da NSL tem o nome de exibição "Eastern Pride", o último dele (D-126 c; antes, "Falcons 2000").

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação (2000/01:
todos os jogos do Carlton, que desistiu). A fase final em fases próprias ("Eliminatória", "Semifinal maior", "Semifinal
menor", "Preliminar da Grand Final", "Final"...), na ordem das datas; 2002/03 com o "Grupo do título" dos 6 primeiros;
1984 e 1985 com a "Decisão da conferência" e a final nacional em ida e volta. Jogos: do ogol onde ele tem, da RSSSF nos
outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz da
Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou põe
um clube em dois jogos no dia (menos onde o transfermarkt confirma a do ogol). Correções com prova em
`coleta/aus-1/explicacoes.py`. Classificação (D-02): o campeão e o vice; em 2002/03 o grupo dos 6 pela tabela publicada
(D-74); depois os eliminados por fase alcançada e, na mesma fase, pelos pontos da campanha toda; os outros pela tabela.
Os números somam a fase regular (tabela da RSSSF) e a fase final. Artilheiros só onde duas fontes conferem (D-75). Hora:
a local da cidade do mandante: a do ogol (de Brasília, convertida) de 2009/10 em diante (o transfermarkt confere); onde o
pacote não tem hora (2005/06 a 2008/09, a fase final, alguns jogos), a da ESPN quando bate, a até 5 minutos, com a do ogol
ou, sem ela, com a do transfermarkt (fica a hora marcada da outra fonte); sem as duas, fica vazia.
**D-228:** o jogo da rodada de vários dias, sem o dia em nenhuma fonte, fica sem data, com "data entre X e Y (a página dá
só o intervalo)" na observação: {n_d228} jogos ({d228_txt}). O 1º dia fica só por dentro do código (ordem e casamento
com as outras fontes).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
do ogol contra os da RSSSF e os que ficam contra a matriz da Wikipédia.

**Edições sem os jogos da fase regular:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor, {n_c} cartões (ESPN, A-League), {n_e} jogos com estádio, {n_p} com
público, {n_h} com hora. Sem cartões e estádio na NSL (nenhuma fonte acessível os tem).
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, clubes, conf, art, cart = (ler(n) for n in ("edicoes", "partidas", "gols", "clubes", "conferencia",
                                                                "artilheiros", "cartoes"))
    d228 = Counter(p["temporada"] for p in part if "data entre " in p["observacao"] and not p["data"])
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    por = Counter(p["temporada"] for p in part)
    liga = Counter(p["temporada"] for p in part if p["fase"] == "Liga")
    sem = [e["temporada"] for e in ed if not liga[e["temporada"]]]
    tit = Counter(e["campeao"] for e in ed if e["campeao"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_c=len(cart),
                            n_e=sum(1 for p in part if p["estadio"]), n_p=sum(1 for p in part if p["publico"]),
                            n_h=sum(1 for p in part if p["hora"]), n_d228=sum(d228.values()),
                            d228_txt=", ".join(f"{t} {n}" for t, n in sorted(d228.items())),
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
