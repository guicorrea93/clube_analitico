"""Escreve o relatório da coleta (docs/coleta/lib-1.md) a partir do pacote e de data/coleta/lib-1/conferencia_detalhe.json.

Uso: python coleta/lib-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "lib-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "lib-1.md"

CABECALHO = """# Campeonato Libanês (1ª divisão) — coleta de dados

Gerado por `python coleta/lib-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/lib-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1933/34 a 2025/26, as 64 edições com
campeão da lista da RSSSF, "Number of Wins (64)", a mesma contagem da Wikipédia, e 2000/01 e 2019/20 sem campeão). A
temporada é a da Wikipédia e do ogol, com dois anos (a RSSSF usa o ano final: 1934 é a 1933/34). Campeão: a lista da
RSSSF (`lebchamp.html`). Títulos: {titulos}. Os 3 títulos da AUB (1934/35, 1936/37, 1937/38) e 2 do Nejmeh (1972/73,
1974/75) que a RSSSF marca como "apparently unofficial" ficam oficiais (decisão do Guilherme), com a observação.

O que há em cada período:
- 1933/34: só a final (a Edmond Rubeiz Cup, em mata-mata: Nahda 7-1 DPHB, sem a data);
- 1934/35 a 1972/73: só o campeão (26 edições), menos 1962/63, com a tabela só com os jogos e os pontos (turno único);
- 1974/75: só a tabela "reported", com números que não fecham (a própria RSSSF avisa);
- 1987/88 a 2025/26: tabela e jogos. Com autores de gol em 1987/88 e de 1998/99 a 2007/08. Em fases: 1991/92 (dois
  grupos, final, 3º lugar e repescagem do rebaixamento), 2002/03, 2020/21 e 2021/22 (segunda fase com os pontos
  inteiros da primeira), 2022/23 a 2025/26 (com a metade dos pontos da primeira, arredondada para cima). 2010/11 e
  2011/12 com os jogos da matriz da Wikipédia, sem a data (a RSSSF só tem a tabela). 2025/26 com os jogos da fase
  regular do ogol (116 de 121) e a segunda fase só com as tabelas;
- sem campeão: 2000/01 (anulada pelo escândalo de manipulação de resultados: os 132 jogos e a tabela "revogada") e
  2019/20 (parada pelos protestos depois de 3 rodadas e cancelada pela covid-19: os 15 jogos e a tabela do abandono).

**Fora do pacote:** os anos sem campeonato (1939/40, 1949/50, 1951/52, 1952/53, 1957/58 a 1959/60, 1961/62, 1963/64,
1965/66, 1967/68, 1970/71, 1971/72, 1973/74, 1975/76 a 1986/87 pela guerra civil e 1988/89, cancelada); as copas (FA
Cup, Federation Cup, Viceroy Cup, Prime Cup, Elite Cup, Challenge Cup, Super Cup, Beirut Cup); a 2ª e a 3ª divisão; o
National Solidarity Tournament de 2026; 2026/27, em andamento.

**Fontes:** RSSSF (`data/coleta/lib-1/rsssf/`, pasta `tablesl/`: as 40 páginas de temporada que a lista de campeões
liga, com a tabela e as rodadas com as datas); ogol (competição "liga-libano", id 826; {ogol}; `data/coleta/lib-1/ogol/`
e `data/cache/ogol-lib-1/`); Wikipédia em inglês (o artigo da liga, com a lista de campeões; os artigos das temporadas
de 1974/75 e de 1987/88 em diante, com a tabela e, em 2009/10, 2010/11, 2011/12 e 2020/21, a matriz de resultados; os
artigos dos clubes, em `data/coleta/lib-1/wikipedia/clubes/`).

**Clubes:** {n_cl}, todos do Líbano. Nome na grafia da Wikipédia em inglês, sem "SC"/"FC"/"Club", com a cidade quando o
nome já é de um clube de outro país ou é um nome árabe comum (Al-Ansar de Beirute, Al-Nahda de Beirute, Al-Tadamon de
Tiro, de Beirute e de Trípoli (Líbano), Al-Ahli de Saida, de Sarba e de Nabatieh, Al-Rayyan de Sarafand, Al-Salam de
Tiro, Al-Shaala de Tiro, Al-Shabab Al-Arabi de Beirute, Homenetmen de Beirute, Homenmen de Beirute). Identidade pela
regra D-29 a (motivos no `coleta/lib-1/clubes_lib.py`): Tripoli SC = Olympic Beirut = Al-Majd (troca de nome em 2001;
levado de Beirute para Trípoli em 2005, um clube só com o nome e a cidade de época na observação, D-318); Sagesse =
Al-Hikma = Cercle de la Sagesse; Shabab Al-Bourj = Al-Irshad (troca de nome em 2017; a confirmar); Shabab Baalbek =
Al-Nabi Sheet = Bekaa SC; Jwaya = Bint Jbeil; Shabiba Mazraa = a "Jeunesse sportive" de 1962/63 (a confirmar);
separados: Salam Zgharta ≠ Salam Achrafieh
(a vaga comprada em 1971), Homenetmen ≠ Homenmen, os três Al-Tadamon, os quatro Al-Ahli, Al-Bourj ≠ Shabab Al-Bourj.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora;
jogos anulados (1987/88, os de quem desistiu; 1989/90, os do Riyada Wal Adab; 2021/22, os do Shabab Al-Bourj na fase do
título) ficam de fora; os 6 jogos manipulados de 2000/01 ficam com a derrota por 0-2 dada aos dois clubes (no placar,
0-2 ao mandante; o placar de campo e os autores na observação). Jogos: a RSSSF; a matriz da Wikipédia em 2010/11 e
2011/12; o ogol em 2025/26 (com três correções que fecham a tabela da RSSSF). O mando: o da lista da RSSSF (ela às vezes
põe o mesmo clube na frente nos dois jogos do par; onde a matriz da Wikipédia tem os dois jogos, o mando sai dela).
Correções com prova em `coleta/lib-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas
temporadas em fases, o grupo do título, os do meio e o grupo do rebaixamento. Pontos por vitória tirados da tabela (2
até 1993/94, 3 de 1994/95 em diante). Rebaixado: o marcado na tabela (e o perdedor da repescagem em 1991/92 e
1992/93), conferido contra a temporada seguinte (quem caiu e voltou depois fica com a marca e a nota, D-319). Artilheiro
só com duas fontes (D-75): o que a página da RSSSF publica (15 temporadas, `explicacoes.ARTILHEIRO_RSSSF`); sem ele, a
soma dos gols com autor quando ao menos 95% dos gols têm autor (2004/05); as duas conferidas com a Wikipédia en. Grafias
do mesmo autor no mesmo clube e temporada juntas (acento, caixa, apóstrofo, hífen; "Eerol" = Erol McPharlane).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e contra a matriz da Wikipédia.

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
    eds_ogol = json.loads((PACOTE.parent / "ogol" / "edicoes.json").read_text(encoding="utf-8"))
    com_ogol = [e["rotulo"] for e in eds_ogol if e["jogos"]]
    ogol = (f"jogos em {', '.join(com_ogol)}" if com_ogol else "sem jogos") + f", das {len(eds_ogol)} edições do escopo"
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), ogol=ogol,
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
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']} ({a['clube']}), {a['gols']}" for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
