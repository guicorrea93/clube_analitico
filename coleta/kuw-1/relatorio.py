"""Escreve o relatório da coleta (docs/coleta/kuw-1.md) a partir do pacote e de data/coleta/kuw-1/conferencia_detalhe.json.

Uso: python coleta/kuw-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "kuw-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "kuw-1.md"

CABECALHO = """# Campeonato Kuwaitiano (1ª divisão) — coleta de dados

Gerado por `python coleta/kuw-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/kuw-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1961/62 a 2025/26, as 64 edições da lista
de campeões da RSSSF; 1990/91 não houve, pela Guerra do Golfo; 2026/27, em andamento, fica de fora). De 1961/62 a
1982/83 só a tabela final e os desempates do título (1963/64, 1971/72 e 1980/81); jogos de 1983/84 em diante, onde a
RSSSF ou o ogol têm. Temporadas em fases: 1991/92, 1993/94, 1995/96, 1996/97, 1998/99, 1999/2000, 2003/04, 2004/05 e
2020/21 (grupos, segunda fase, mata-mata) e 2022/23 a 2025/26 (fase regular, depois o grupo do título e o do
rebaixamento com os pontos acumulados). Campeão: a lista da RSSSF (`kuwchamp.html`, igual à da Wikipédia); vice: o 2º
da tabela ou o vencido da final. Títulos: {titulos}.

**Fora do pacote:** as copas (Emir Cup, Crown Prince Cup, Federation Cup, Super Cup, Kharafi Cup), a repescagem contra a
2ª divisão, a 2ª divisão ("Division 1"; em 2020/21, a "First League" dos 5 últimos da fase de classificação), a
repescagem interna do rebaixamento de 1977/78 (o escopo só traz os desempates do título antes de 1983/84) e a liga não
oficial de 1953 a 1961.

**Fontes:** RSSSF (`data/coleta/kuw-1/rsssf/`, pasta `tablesk/`: uma página por temporada, duas por década de 1961/62 a
1978/79; a tabela final em todas, as rodadas com as datas de 1983/84 em diante, menos 1992/93, 1994/95, 1997/98, 2010/11,
2011/12, 2025/26 e as primeiras fases de 1991/92, 1993/94, 1995/96 e 1996/97; os autores dos gols de 1999/2000 a 2005/06);
ogol (competição "liga-do-kuwait", jogos de 2004/05 em diante, `data/coleta/kuw-1/ogol/` e `data/cache/ogol-kuw-1/`);
Wikipédia em inglês (artigos das temporadas, com a tabela de 1961/62 a 1973/74 e de 1983/84 em diante e a matriz de
resultados em 2012/13, 2024/25 e 2025/26; os artigos dos clubes, em `data/coleta/kuw-1/wikipedia/`). Pendências de
fonte (26/12/2026): Soccerway (`coleta/kuw-1/soccerway.py`, `data/coleta/kuw-1/soccerway/`: os resultados de 2014/15,
2015/16, 2018/19, 2021/22 e 2022/23, segunda fonte do mando nos pares com os dois jogos com o mesmo mando na RSSSF) e
os calendários antigos do goalzz e do kooora pelo Web Archive (`coleta/kuw-1/kooora.py` e `baixar_kooora.py`,
`data/cache/goalzz-kuw-1/`: os autores dos gols de {n_goalzz} jogos de 2002/03 e 2003/04 que a RSSSF não tem; a tabela
de 2001/02). O transfermarkt não tem a liga do Kuwait (só a Copa da AFC); as fichas do ogol vêm sem os gols; a
Wikipédia em árabe não tem os jogos; o site da federação (kfa.org.kw) não guarda resultados. Do goalzz e do kooora o
Web Archive só guardou a tabela final das temporadas de 1961/62 a 2001/02 (sem os jogos); os calendários do kooora de
2006/07 a 2009/10 têm os autores, mas com os nomes em árabe (não entram).

**Clubes:** {n_cl}, todos do Kuwait. Nome na grafia da Wikipédia em inglês, com a cidade quando o nome árabe é comum
(Al-Arabi de Kuwait City, Al-Qadsia de Kuwait City, Al-Nasr de Jleeb Al-Shuyoukh, Al-Shabab de Ahmadi, Al-Yarmouk de
Mishref, Al-Tadamon de Farwaniya, Al-Sahel de Abu Halifa, Al-Shorta de Kuwait City). Identidade pela regra D-29 a, pelos
artigos dos clubes e pelas tabelas dos artigos das temporadas, casadas com a da RSSSF pelos números (motivos no
`coleta/kuw-1/clubes_kuw.py`): Al-Arabi = Al-Uruba; Al-Qadsia = Al-Jazira; Al-Jahra = Al-Shuhada (renomeados antes da
liga); o Al-Tadamon da falência de 2015/16 continua o mesmo (jogou as copas daquela temporada); os times de colégio, de faculdade e da
polícia de 1961/62 a 1963/64 (Thanwit Al-Shoike, Thanwit Kifan, Al-Kalia Al-Saneia, Al-Shorta) são clubes à parte.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2015/16: um 0-3 dado aos dois clubes); jogo dado sem
placar com vencedor é W.O. (`wo_m`/`wo_v`, sem gols; 2003/04, Al-Shabab de Ahmadi x Al-Tadamon; D-59, D-229, RC5-651); jogo abandonado
sem o resultado mantido fica de fora (o resto do jogo, quando jogado depois, entra com o placar final). Jogos: a RSSSF; o
ogol em 2010/11, 2011/12 e 2025/26 (a RSSSF só tem as tabelas) e para conferir. Correções com prova em
`coleta/kuw-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, o
mata-mata e depois cada fase, pela posição no grupo (os números somam as fases de grupos), ou as tabelas finais dos grupos
do título e do rebaixamento (2022/23 a 2025/26). Pontos por vitória tirados da tabela (2 até 1982/83, 3 depois).
Rebaixado: o marcado na tabela ou na página; quem caiu na fase de classificação e subiu na mesma temporada fica sem a
marca, com a nota (D-323: 2020/21 Al-Tadamon e Al-Yarmouk, pela First League; como 1999/00 Al-Arabi e Al-Nasr); o salvo
pela ampliação da liga fica sem a marca, com a nota
(2012/13, 2017/18, 2019/20, 2025/26). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.
Hora (só em 2025/26): a do Kuwait (o ogol dá a de Brasília; conferida com o Soccerway, 102 de 102 iguais em UTC).
Datas (D-228, 25/12/2026): o jogo da rodada de vários dias da RSSSF ("Round 1 [Jan 30,31]") fica sem data, com "data
entre ... (a página dá só o intervalo)" na observação: {n_d228} jogos de 1998/99 e 1999/00 (nenhuma outra fonte tem
esses anos). Mando: o par com os dois jogos com o mesmo mando na RSSSF fica com o mando do ogol, do Soccerway ou da
matriz da Wikipédia quando uma delas dá o jogo invertido; quando o ogol e o Soccerway também dão os dois jogos com o
mesmo mando, fica como na lista, com a nota.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor; sem cartões (só o calendário arquivado do kooora de 2009/10 os tem, com
os nomes em árabe).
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
    n_goalzz = len({g["partida_id"] for g in gols if g["fonte"] == "goalzz"})
    n_d228 = sum(1 for p in part if "(a página dá só o intervalo)" in p["observacao"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_goalzz=n_goalzz, n_d228=n_d228,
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
