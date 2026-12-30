"""Escreve o relatório da coleta (docs/coleta/irn-1.md) a partir do pacote e de data/coleta/irn-1/conferencia_detalhe.json.

Uso: python coleta/irn-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "irn-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "irn-1.md"

CABECALHO = """# Campeonato Iraniano (1ª divisão) — coleta de dados

Gerado por `python coleta/irn-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/irn-1/pacote/`.

**Edições:** {n_ed}, de 1970/71 a 2025/26 (escopo aprovado pelo Guilherme em 02/12/2026): Local League (1970/71 e
1971/72), Takht Jamshid Cup (1973/74 a 1978/79), Qods League (1989/90), Azadegan League (1991/92 a 2000/01) e Iran Pro
League (Persian Gulf Pro League, 2001/02 em diante). 1978/79 (revolução) e 2025/26 (guerra de 2026) sem campeão, com a
tabela e os jogos até a parada. Sem campeonato nacional (sem edição): 1972/73, 1979/80 a 1988/89 e 1990/91. Campeão e
vice: a lista da Wikipédia em inglês ("List of Iranian football champions"), igual à da RSSSF (`iranchamp.html`) nas
44 temporadas. Títulos: Persepolis 16, Esteghlal 9 (com o Taj), Pas Tehran 5, Sepahan 5, Saipa 3, Foolad 2, Esteghlal
Khuzestan 1, Tractor 1.

**Fora do pacote:** a Qods League das seleções provinciais (1985/86 a 1988/89), as ligas regionais (a de Tehran), a Copa
Hazfi, a Supercopa, a 2ª divisão (Azadegan League de 2001/02 em diante), a repescagem e a disputa de vaga na Liga dos
Campeões da AFC de 2025/26.

**Fontes:** RSSSF (`data/coleta/irn-1/rsssf/`, pasta `tablesi/` do site: tabelas de todos os anos; jogos do mata-mata de
1970/71, 1971/72, 1989/90, 1992/93 e 1994/95 e da fase de liga de 1998/99 a 2024/25, menos 2010/11 e 2011/12; autores dos
gols sobretudo em 2001/02 e de 2003/04 a 2005/06; público em 1999/00 e 2000/01); ogol (competição "liga-iraniana", jogos
de 2005/06 a 2025/26: `data/coleta/irn-1/ogol/` e `data/cache/ogol-irn-1/`); Wikipédia em inglês (campeões e vices,
1970/71, nomes da Qods League de 1989/90 e a identidade dos clubes, em `data/coleta/irn-1/wikipedia/`). A ESPN não tem
a liga.

**Fontes novas (pendências de fonte, 25/12/2026):** autores dos gols de 2006/07 em diante pelas fichas dos jogos: o
transfermarkt de 2006/07 a 2011/12 (`baixar_fichas_tm.py`, cache em `data/cache/tm-ficha-irn-1/`) e o ogol de 2012/13
em diante (`baixar_fichas_ogol.py`, cache em `data/cache/ogol-ficha-irn-1/`), com o transfermarkt onde a ficha do ogol
falta ou não soma; só entra a ficha cuja lista de gols soma o placar do pacote, com o número certo de gols do mandante
(`autores_fichas.py`; a grafia do mesmo jogador é unificada no clube e na temporada). O artilheiro só entra
quando a soma bate com o da Wikipédia en (`explicacoes.ARTILHEIRO_EN`): 2018/19 e 2025/26 ficam sem. Wikipédias en e fa (cache em
`data/cache/wikipedia-irn-1/`, `baixar_wikipedia.py`): a semifinal Pas Tehran x Tractor de 1992/93 (1-0 e 1-1), os
pênaltis (5-3) e os autores da final de 1992/93; os autores do mata-mata de 1989/90 e a data da final (25/05/1990); o
mando de 7 jogos de 1998/99, 1999/00 e 2003/04 que a RSSSF repete nos dois turnos (tabelas de resultados da en) e o
do Rah Ahan x Shahrdari Tabriz de 2010/11 (fa e transfermarkt); as tabelas de resultados da fa (2010/11 e 2011/12) e da
en (1998/99, 2010/11 e 2011/12), que confirmam os jogos: o gol de diferença nessas temporadas é da tabela da RSSSF. As
matrizes de resultados da Wikipédia fa de 1974/75 a 1978/79 (jornal Ettela'at) foram conferidas e não fecham com a
tabela (1 a 9 gols em vários clubes por temporada): ficaram de fora.

**Clubes:** {n_cl}. Nome atual, na grafia mais comum (Esteghlal, Persepolis, Tractor, Shahr Khodro), com a cidade quando
as fontes a usam para distinguir. Identidade (decisões do Guilherme, 02/12): Taj = Esteghlal; Persepolis = Piroozi; Pas
Tehran ≠ Pas Hamedan (vaga vendida em 2007); Saba Battery (Tehran) ≠ Saba Qom (mudou de cidade em 2008); Esteghlal Ahvaz
≠ Esteghlal Khuzestan; Saipa continua (só mandava jogos em Karaj). Do agente, pelos artigos dos clubes: Paykan (1967),
desfeito em 1970, ≠ Paykan (2000, cotas do Bahman); Esteghlal Rasht (= Taj Rasht) ≠ Damash Gilan (= Pegah Gilan, que
comprou a vaga em 2002); Foolad ≠ Jonoob Ahvaz (o Foolad ocupou a vaga em 1995); Shahr Khodro = Padideh ≠ Mes
Sarcheshmeh; o Paykan que passou 2008-2012 em Qazvin fica um clube só (a confirmar). Regras em
`coleta/irn-1/clubes_irn.py`.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; W.O. (`wo`)
sem placar. Jogos: da RSSSF até 2005/06 e do ogol de 2006/07 em diante; onde os dois discordam, fica o placar que fecha
a tabela da RSSSF (e o `awd` da RSSSF vale sobre o ogol); os jogos sem placar no ogol entram pela RSSSF. Classificação: a
tabela da RSSSF, com o campeão e o vice oficiais em cima; nos anos de grupos e mata-mata, pela fase alcançada (D-263):
o campeão e o vice das fontes, e na mesma fase (semifinalistas, eliminados nos grupos) pelos pontos da fase de grupos,
por jogo só quando os grupos têm tamanhos diferentes (D-247; fase regional de 1970/71 e 1971/72), depois saldo e gols
pró; a "Final Ranking" da página vale para o 3º e o 4º de 1970/71 (D-74) (números da fase de grupos). Jogo suspenso e
completado depois: um jogo só, com a data do início e a nota (D-259). Pontos por vitória tirados
da tabela: 2 até 1994/95 e 3 de 1995/96 em diante; punições em `ajuste_pontos`. Rebaixado: o marcado na tabela da RSSSF.
Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (fora dos anos de grupos e mata-mata, em
que só o mata-mata tem jogos).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (temporadas de pontos corridos com os jogos todos); os
placares do ogol contra os da RSSSF; o campeão e o vice em duas fontes.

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
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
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
        if d.get("autores"):
            linhas.append(f"- Autores dos gols: {d['autores']}.")
        if t in arts:
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']} ({a['clube']}), {a['gols']}" for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
