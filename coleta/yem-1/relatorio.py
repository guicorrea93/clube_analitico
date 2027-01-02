"""Escreve o relatório da coleta da liga do Iêmen (docs/coleta/yem-1.md) a partir do pacote e de
data/coleta/yem-1/conferencia_detalhe.json.

Uso: python coleta/yem-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "yem-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "yem-1.md"

CABECALHO = """# Campeonato Iemenita (1ª divisão) — coleta de dados

Gerado por `python coleta/yem-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/yem-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga do Iêmen unificado, de 1990/91 a
2023/24, as 26 edições da lista de campeões da RSSSF, `yemenchamp.html`, "Number of Wins (25; since 1990)": os 25
campeões e **2014/15 sem campeão**, abandonada pela guerra civil, com a tabela do abandono). Não houve liga em 1992/93,
1995/96, de 2015 a 2019, em 2020/21, 2022/23 e 2024/25. Campeão: a lista da RSSSF (a Wikipédia bate nos 25). Vice e 3º:
a tabela final ou o mata-mata, conferidos com a lista de campeões da Wikipédia. Títulos: {titulos}.

Decisões do Guilherme (23/12/2026):
- a **2025/26**, suspensa desde 04/10/2026 pela volta da guerra, fica fora (entra quando acabar ou for encerrada);
- **2019/20** (YFA Tournament, o Al-Sha'ab Hadramaut campeão nos pênaltis) é oficial, em duas fases: a classificatória
  regional (só as tabelas e os desempates do 1º lugar) e a fase final de Seiyun (grupos e mata-mata);
- **rótulos da RSSSF** ("2002", "2005", "2006", "2007", "2019/20", "2021"); o da Wikipédia (2001–02, 2004–05, 2005–06,
  2006–07, 2020, 2021–22) fica na observação da edição;
- os **jogos anulados** dos clubes excluídos (os três de Áden em 2021; o Al-Saqr e o Al-Taliya de Taiz em 2023/24) ficam
  fora, com a exclusão na observação;
- o **desempate do título** de 2011/12 (Al-Sha'ab de Ibb 3-2 Al-Ittihad de Ibb) é uma fase própria, como no Kuwait;
- os títulos do Iêmen do Norte e do Sul (até 1989/90) ficam só na observação da competição.

O que há em cada período:
- só a tabela, com 1 ou 2 resultados soltos: 1991/92, 1993/94, 1994/95, 1996/97; 1997/98 com 7 jogos; 2010/11 sem
  jogos; 2011/12 só com o desempate do título;
- jogos sem a data de cada jogo (a RSSSF dá o intervalo dos dias da rodada; ficam sem data, com "data entre 4 e 5/12 (a
  página dá só o intervalo)", D-228): a maior parte de 1998/99, 1999/2000, 2002/03 e 2003/04; jogos com data de 2000/01
  e de 2002 a 2014/15, 2021 e 2023/24;
- jogos incompletos: 1998/99 (139 dos 182), 2000/01 (119 dos 240) e 2002 (167 dos 182), os outros sem resultado na
  RSSSF ("-", "ppd");
- autores dos gols em 2002/03 (alguns), 2003/04 e 2005;
- em fases: 1990/91 (4 grupos só com as tabelas, semifinais, 3º lugar e final em ida e volta), 1999/2000 (2 grupos e o
  playoff do título), 2019/20 (fase regional e fase final), 2021 (2 grupos, semifinais, 3º lugar e final) e 2023/24 (2
  grupos e o "Golden Square"); desempates do título em 2011/12 e do 2º lugar em 2007/08. A ordem nas edições em fases:
  a fase alcançada (D-02, D-263) e, entre os eliminados na mesma fase, os pontos da última fase de liga que todos
  jogaram (por jogo só com grupos de tamanhos diferentes: a fase classificatória de 2019/20; D-247), o saldo e os gols pró.

**Fora do pacote:** as copas (President Cup, Unity Cup, September 26 Cup, Super Cup, Naseem, Tourism, Ali Mohsen
Al-Muraisi Cup...), a 2ª divisão, a repescagem ("Relegation Playoff" de 1999/2000, 2005, 2007 e 2021), as ligas
regionais (Aden Premier League, Sanaa League, Queen Belquis League, os torneios de 2020) e as ligas do Norte, do Sul e
de Áden colonial; os jogos sem resultado ("-", "ppd", "n/p" anulado, "bye"). Os dois resultados sem placar da liga
(1997/98, 19ª rodada: "bt" e "drw") entram com `vit_m` e `emp`, os gols vazios (código comum (a), 02/01/2027).

**Fontes:** RSSSF (`data/coleta/yem-1/rsssf/`, pasta `tablesy/`: a lista de campeões e as 26 páginas de temporada, de
`yemen91.html` a `yemen2024.html`; a `yemen2022.html` é a liga de 2021); ogol (competição "campeonato-do-iemen", id
3339: jogos só na final de 1999/2000, na final de 2019/20, em 2021, rótulo "2020/21", e em 2023/24; as outras edições
vêm vazias; em `data/coleta/yem-1/ogol/` e `data/cache/ogol-yem-1/`); Wikipédia em inglês (o artigo da liga, com os
campeões, vices, 3º e artilheiros; os artigos das temporadas, com a tabela, parcial em 1998-99, 2000-01 e 2002; os
artigos dos clubes, em `data/coleta/yem-1/wikipedia/clubes/`).

**Clubes:** {n_cl}, todos do Iêmen. Nome da RSSSF, com hífen no "Al-"; com a cidade em português quando o nome se
repete no país ou já existe em outro país (Al-Ahli de Sanaa, de Taiz, de Hodeida e de Ghayl Ba Wazir; Al-Wahda de Sanaa
e de Áden; Al-Sha'ab de Ibb e de Sanaa; Al-Hilal de Hodeida; Al-Ittihad de Ibb; Al-Taliya de Taiz e de Lahij; Al-Shorta,
Al-Minaa de Áden...); os clubes da fase regional de 2019/20 com a cidade que o YemSport (a fonte da RSSSF) põe no nome
(Al-Ain de Abyan, Al-Intilaq de Lahij, Al-Fath de Dhamar, Al-Tadamun de Al-Qaida; decisão do Guilherme de 24/12/2026).
Identidade pela regra D-29 a (motivos no `coleta/yem-1/clubes_yem.py`):
Al-Yarmuk Al-Rawda = Al-Yarmouk (Sanaa); Al-Shula = Al-Shoala = Shula; 22 May = May 22; Al-Tadamun Hadramaut = Al-Tadamon
(Mukalla); Al-Samoon = Al-Samoun (Shihr) (a confirmar); Al-Salam de Al-Garfa = o Al-Salam do grupo de Mukalla de 2019/20
(confirmado pelo YemSport); Al-Nasir de Al-Dhale = o "Al-Nasr (Aden)" da RSSSF no grupo Aden 2 de 2019/20 (o YemSport:
"Nasr Al-Dhale"; decisão do Guilherme de 24/12/2026); separados: Al-Ahli de Hodeida ≠ Al-Hilal de Hodeida (a Wikipédia liga o primeiro ao artigo do segundo
em quatro temporadas, um erro: os dois estão na tabela de 2000/01), Al-Mukalla ≠ Al-Sha'ab Hadramaut.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados e de clubes excluídos ficam de fora, e o
excluído fica no fim da classificação, sem números, como rebaixado quando a vaga dele foi para a 2ª divisão (2010/11 e
2023/24; código comum (e), 02/01/2027; os de Áden de 2021, que saíram para a liga de Áden, não). Jogos: a RSSSF; o ogol só confere. O mando é o da lista da RSSSF; quando ela põe o mesmo clube
em casa nos dois jogos do par, fica a lista, com a nota (não há matriz de resultados). Correções com prova em
`coleta/yem-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases,
a final, o 3º lugar, os semifinalistas e depois cada fase (os números somam as tabelas das fases de grupos). Pontos por
vitória tirados da tabela (2 até 1993/94, 3 depois). Rebaixado: o marcado na tabela, os que perderam a repescagem
(1999/2000, 2005, 2007 e 2021) e, em 1990/91, os 4 últimos de cada grupo, que jogaram a 2ª divisão de 1991/92 ("bottom-4
of each group played 2nd level 1991/92", como a D-113). Artilheiro (D-75, duas fontes que se conferem): o da lista de
campeões da Wikipédia conferido com a lista de artilheiros da RSSSF (yementops, 1991/92 a 2002/03), com a página da
temporada (2003/04; 2005 pela soma dos autores dos gols) ou com o national-football-teams.com (2006); 1990/91 e 2007 a
2011/12 sem artilheiro (só a Wikipédia, ou as fontes não se conferem).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol.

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
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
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
            coisa = "linhas iguais à tabela da RSSSF" if fonte.startswith("tabela") else "placares iguais"
            linhas.append(f"- {fonte}: {ok} {coisa}, {dif} diferentes.")
        if d["difs"]:
            linhas.append("- Diferenças: " + "; ".join(d["difs"]) + ".")
        if t in arts:
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']} ({a['clube']}), {a['gols']}" for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
