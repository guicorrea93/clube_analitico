"""Escreve o relatório da coleta (docs/coleta/uae-1.md) a partir do pacote e de data/coleta/uae-1/conferencia_detalhe.json.

Uso: python coleta/uae-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "uae-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "uae-1.md"

CABECALHO = """# Campeonato dos Emirados Árabes Unidos (1ª divisão) — coleta de dados

Gerado por `python coleta/uae-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/uae-1/pacote/`.

**Edições:** {n_ed}, de 1973/74 a 2025/26 (escopo aprovado pelo Guilherme em 25/11/2026): UAE Football League até 2007/08 e
UAE Pro League depois. O título de 1973/74 (Al-Oroba, hoje Sharjah) era "experimental" e foi declarado oficial pela
federação em 2001. 1990/91 (Guerra do Golfo) e 2019/20 (covid) sem campeão. Os torneios regionais de antes de 1973
ficam de fora. Campeão e vice: a lista da Wikipédia em inglês ("UAE Pro League"), igual à da RSSSF (`uaechamp.html`) nas
53 temporadas; em 2003/04 o vice é o Shabab Al-Ahli, 2º do grupo do título (D-309, 02/01/2027; a lista dá o Al-Shabab). Títulos: Al-Ain 15, Shabab Al-Ahli 9, Al-Wasl 8, Sharjah 6, Al-Wahda 4, Al-Nasr 3, Al-Shabab 3, Al-Jazira 3.

**Fora do pacote:** a Copa do Presidente, a Copa da Liga, a Supercopa, a 2ª divisão, a repescagem e a "Super League" de
1995/96 (torneio dos 6 primeiros depois da liga, ganho pelo Al-Nasr; o campeão oficial é o Sharjah, 1º da liga).

**Fontes:** RSSSF (`data/coleta/uae-1/rsssf/`, pasta `tablesu/` do site: tabelas de vários anos de 1973/74 a 1996/97,
a tabela de confrontos de 1993/94 e os jogos de 1996/97 a 2024/25 (1996/97: as 18 rodadas da 1ª fase, sem o dia, e as 10
da 2ª, que fecham as duas tabelas; RC5-605), com autores dos gols até 2005/06); ogol (competição
"liga-emiradense", jogos de 2006/07 a 2025/26: `data/coleta/uae-1/ogol/` e `data/cache/ogol-uae-1/`, para os escudos);
Wikipédia em inglês (campeões e vices; identidade dos clubes); site oficial da liga (uaeproleague.ae, 2008/09 em diante:
`data/coleta/uae-1/uaepl/` e `data/cache/uaepl-uae-1/`, `baixar_uaepl.py`): estádio dos jogos de 2020/21 em diante (até
2019/20 o site repete em todos os jogos o estádio de hoje de cada clube, como o Hazza bin Zayed, inaugurado em 2014, para
o Al-Ain de 2008/09: fica sem), gols com autor e cartões de
2018/19 em diante (a linha do tempo de cada jogo; antes as páginas vêm vazias) e conferência de placares, mandos e datas;
transfermarkt (datas, `data/coleta/uae-1/transfermarkt/<ano>.json`, e as rodadas, `gols_<ano>.json` e `baixar_tm_gols.py`:
autores dos gols de 2010/11 a 2017/18; o transfermarkt não tem a liga antes de 2010/11). A ESPN não tem a liga; o FBref
e o worldfootball bloqueiam o download (403), e o Kooora novo não tem os anos antigos.

**Clubes:** {n_cl}. Nome árabe com hífen, na grafia do ogol; homônimos com a cidade (Al-Wahda de Abu Dhabi, Al-Nasr de
Dubai, Al-Shabab de Dubai, Al-Arabi de Umm Al Quwain, Al-Urooba de Fujairah). Identidade (decisão do Guilherme, 25/11):
o Shabab Al-Ahli continua o Al-Ahli de Dubai (fusão de 2017 com o Al-Shabab e o Dubai CSC, que ficam separados); Sharjah
= Al-Oroba; Emirates Club = Oman Club (Ras Al Khaimah, 1969); Khor Fakkan = Al-Khaleej (1981); o Al-Shaab fica separado.
Regras em `coleta/uae-1/clubes_uae.py`.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação. Jogos: da
RSSSF até 2005/06 e do ogol de 2006/07 em diante; onde os dois discordam, fica o placar que fecha a tabela da RSSSF (e o
`awd` da RSSSF vale sobre o ogol); mando corrigido onde o ogol põe o mesmo clube em casa nos dois turnos e o site oficial
dá o outro (`OGOL_MANDO`: 1 jogo em 2008/09 e 5 em 2009/10; a RSSSF confirma 5); data do ogol trocada pela do site
oficial quando a RSSSF dá a mesma (26 jogos de 2008/09). Rodada com intervalo de datas na RSSSF ("[Sep 11-15]",
"[Dec 5,6]"; 1997/98 e 1999/00): jogo sem data, com "data entre ... (a página dá só o intervalo)" (D-228, 25/12/2026). Classificação: a tabela da RSSSF, com o campeão e o vice oficiais em cima (1997/98: a
2ª fase e depois a 1ª; 2003/04: o grupo final e os playoffs de classificação). Pontos por vitória tirados da tabela: 2 até
1994/95 (a tabela de 1987/88 fecha com 3) e 3 de 1995/96 em diante; bônus e punições em `ajuste_pontos`. Desempate do título
(fase "Desempate do título", fora da tabela) em 1989/90, 1993/94 e 2005/06. Rebaixado (RC5-601, 02/01/2027): a linha "Relegated" da tabela da RSSSF
(a "Relegation Playoff" não conta), o perdedor da repescagem e quem ficou na 2ª divisão pela 2ª fase de 1996/97
(`explicacoes.REBAIXADO`); sem a marca quem ganhou a repescagem (`explicacoes.NAO_REBAIXADO`), com a prova na observação.
Autores: as grafias do mesmo jogador que só diferem por acento, hífen, espaço, apóstrofo ou maiúscula ficam juntas no mesmo
clube e temporada e em temporadas seguidas no mesmo clube (D-313).
Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor, conferida com a ficha da temporada na
Wikipédia en (2008/09 em diante; a diferença vai para a observação da edição); em 2011/12, 2016/17, 2020/21, 2022/23 e 2025/26, o do site oficial da liga
(notícia "Golden Boot Legends"), que confere com a Wikipédia en (D-75, `ARTILHEIRO_OFICIAL`). 1998/99: a tabela da RSSSF dá 58 gols
contra ao Sharjah e não soma (657 pró, 655 contra); a classificação fica com os 60 dos jogos (`TABELA_RSSSF`).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (só nas temporadas com a fase de liga completa); os
placares do ogol contra os da RSSSF e os do site oficial (2008/09 em diante); o campeão e o vice em duas fontes. Gols com
autor do site oficial só nos jogos em que a linha do tempo soma o placar (o lado pelo ícone do gol; o gol contra pelo clube
do jogador); cartões só nos jogos em que todos têm o clube (lista de jogadores e substituições da página, ou o clube do
jogador na temporada). O site não marca o gol de pênalti nem dá o público: de 2018/19 em diante (autores do site) nenhum
gol é de pênalti, o pênalti conta como gol normal. Gols com autor do transfermarkt só nos jogos
em que somam o placar, lado a lado (o lado pelo placar depois de cada gol); os cartões do transfermarkt ficam fora (só
tem os vermelhos).

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor, {n_c} cartões, {n_e} jogos com estádio; sem público (nenhuma fonte acessível o tem).
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, clubes, conf, art, cart = (ler(n) for n in ("edicoes", "partidas", "gols", "clubes", "conferencia",
                                                                "artilheiros", "cartoes"))
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    por = Counter(p["temporada"] for p in part)
    sem = [e["temporada"] for e in ed if not por[e["temporada"]]]
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_c=len(cart),
                            n_e=sum(1 for p in part if p["estadio"]),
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
        linhas += [f"- {o}." for o in d["obs"]]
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
