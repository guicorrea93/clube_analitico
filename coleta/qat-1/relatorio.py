"""Escreve o relatório da coleta (docs/coleta/qat-1.md) a partir do pacote e de data/coleta/qat-1/conferencia_detalhe.json.

Uso: python coleta/qat-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "qat-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "qat-1.md"

CABECALHO = """# Campeonato Catariano (1ª divisão) — coleta de dados

Gerado por `python coleta/qat-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/qat-1/pacote/`.

**Edições:** {n_ed}, de 1963/64 a 2025/26 (escopo aprovado pelo Guilherme em 02/12/2026): as 9 de 1963/64 a 1971/72 não
oficiais (`oficial` = "não", só o campeão; RSSSF e Wikipédia) e as oficiais de 1972/73 em diante (Qatar League; Qatar
Stars League de 2009/10 em diante). 1974/75 sem campeonato (sem edição). Campeão: a lista da RSSSF (`qatchamp.html`),
igual à da Wikipédia em inglês ("Qatar Stars League", títulos por clube) nas 53 oficiais; nas não oficiais, a Wikipédia
dá ao Qatar SC os 5 títulos do Al-Oruba (1966/67 a 1970/71), e a RSSSF os conta à parte (ver Clubes). Vice: o 2º da
tabela da RSSSF (sem a página da temporada, só o campeão). Títulos oficiais: {titulos}.

**Fora do pacote:** as copas (Emir/Amir Cup, Crown Prince Cup, Sheikh Jassem/Qassim Cup, Qatar Cup, a "Golden Four" de
1995/96, o "Combined Tournament" da 1ª e da 2ª divisão de 2002/03 e 2003/04), a 2ª divisão e a repescagem contra ela.

**Fontes:** RSSSF (`data/coleta/qat-1/rsssf/`, pasta `tablesq/` do site: campeões de todos os anos; páginas de 1979/80,
1983/84, 1984/85, 1991/92, 1993/94 e de 1995/96 em diante; jogos de 1996/97 (4 rodadas), de 1998/99 a 2009/10 e de
2012/13 a 2024/25; autores dos gols de 1999/00 a 2005/06); ogol (competição "liga-catari", jogos de 2008/09 a 2025/26:
`data/coleta/qat-1/ogol/` e `data/cache/ogol-qat-1/`); Wikipédia em inglês (títulos por clube, a identidade dos clubes e,
como terceira fonte, as temporadas 2003/04, 2009/10, 2010/11, 2011/12, 2016/17 e 2025/26, em
`data/coleta/qat-1/wikipedia/`). A ESPN não tem a liga; o transfermarkt não foi baixado.

**Clubes:** {n_cl}. Nome atual, na grafia da Wikipédia em inglês, com hífen; homônimo de clube de outro país leva a
cidade (Al-Ahli de Doha, Al-Arabi de Doha, Al-Oruba de Doha). Identidade (escopo, 02/12): Al-Duhail = Lekhwiya =
Al-Shorta (o El Jaish, que se juntou a ele em 2017, fica separado); Qatar SC = Al-Esteqlal; Al-Gharafa = Al-Ittihad. Do
agente, pelos artigos dos clubes: Al-Khor = Al-Taawun; Al-Markhiya = Al-Ittifaq; Al-Oruba ≠ Qatar SC (a fusão de 1972
com o Al-Nasour fez um clube novo; decisão do Guilherme de 15/12, D-29 a). Regras em `coleta/qat-1/clubes_qat.py`.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação. Jogos: da
RSSSF até 2007/08 e do ogol de 2008/09 em diante; o ogol e a RSSSF são casados pelo par de clubes e pela data mais perto
(o par se repete nos três turnos de 2004/05 a 2008/09); onde os dois discordam, fica o placar que fecha a tabela da RSSSF,
e a data da RSSSF quando a do ogol é a do dia seguinte. Correções com prova em `coleta/qat-1/explicacoes.py`. Jogos de
desempate: o do título de 1979/80 (Al-Sadd 1-0 Al-Arabi) e o do rebaixamento de 2010/11 (Al-Ahli 1-0 Al-Siliya), em
fases próprias. Classificação: a tabela da RSSSF, com o campeão em cima. Pontos por vitória tirados da tabela: 2 até
1991/92 e 3 de 1995/96 em diante; diferenças em `ajuste_pontos`. Rebaixado: o marcado na tabela da RSSSF (e o perdedor
do desempate). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor. Hora: a do Catar (o ogol
dá a de Brasília; conferida com o transfermarkt, 95% iguais em UTC).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (temporadas com os jogos todos); os placares do ogol
contra os da RSSSF; o campeão em duas fontes.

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
    tit = Counter(e["campeao"] for e in ed if e["oficial"] == "sim" and e["campeao"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)} ({', '.join(sem)})").strip(), "",
           "| Temporada | Oficial | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |",
           "|---|---|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        out.append(f"| {t} | {e['oficial']} | {e['num_clubes']} | {cf[t]['jogos']} | {cf[t]['gols']} | {cf[t]['gols_com_autor']} | "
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
