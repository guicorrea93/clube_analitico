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
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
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
2012/13 a 2024/25; autores dos gols de 1999/00 a 2005/06; a lista de artilheiros `qattops.html`, de 1972/73 a
2003/04); ogol (competição "liga-catari", jogos de 2008/09 a 2025/26: `data/coleta/qat-1/ogol/` e
`data/cache/ogol-qat-1/`); Wikipédia em inglês (títulos por clube, artilheiros, a identidade dos clubes e, como
terceira fonte, as temporadas 2003/04, 2009/10, 2010/11, 2011/12, 2016/17 e 2025/26, em `data/coleta/qat-1/wikipedia/`).
Pendência de fonte de 25/12/2026: o site da liga (qsl.qa, "Doha Bank Stars League Archive", `baixar_qsl.py`, em
`data/coleta/qat-1/qsl/`): de 2008/09 em diante o campeão, a tabela e os 20 primeiros artilheiros de cada temporada
(em {n_qsl} das 18 o campeão e o vice iguais aos do pacote), e os jogos de 2010/11 e 2011/12 rodada a rodada, com a data e a
hora local; o transfermarkt (`baixar_tm_gols.py`, em `data/coleta/qat-1/transfermarkt/`, 2011/12 em diante): o
calendário (2ª fonte dos jogos de 2011/12) e os autores dos gols das rodadas ({n_tm} gols, {j_tm} jogos). A ESPN não
tem a liga.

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
1991/92 e 3 de 1995/96 em diante; diferenças em `ajuste_pontos`. Rebaixado: o marcado na tabela da RSSSF, o perdedor
do desempate e o perdedor da repescagem contra a 2ª divisão ("NB: ... relegated" da página; só o Al-Markhiya em 2023/24). Datas de 2010/11: as do qsl.qa (o ogol dá a data da rodada; com mais de 3 dias de diferença, jogo
adiado, fica a do ogol). Datas (D-228, 25/12/2026): jogo da RSSSF em rodada de vários dias ("Round 2 [Nov 25,26]",
"Round 1 [Dec 31, Jan 1]"; 1996/97, 1998/99 e 1999/00) fica sem data, com "data entre ... (a página dá só o intervalo)"
na observação ({n_d228} jogos; nenhuma outra fonte tem o dia desses jogos); o jogo "[later]" de 1999/00 fica sem data,
com "data desconhecida (a página: later, ...)". Autores dos gols do transfermarkt só onde somam o placar, lado a lado (gol contra com o clube
que ganhou o gol). Autores da RSSSF: a grafia do mesmo jogador no mesmo
clube vira uma só (`explicacoes.NOMES_JOGADOR`, revisão de 26/12/2026), o apelido entre aspas fica entre parênteses e, em
1996/97, entram os autores sem minuto. Artilheiro: até 2001/02 o publicado pela RSSSF (`qattops.html` e páginas das
temporadas, conferido com a Wikipédia en; sem 1973/74, 1976/77, 1977/78 e 1979/80); de 2002/03 a 2005/06 a soma dos gols
com autor (ao menos 95% dos gols com autor; o publicado diferente na observação; 2005/06 sem artilheiro pela D-75: a soma
e a Wikipédia não se conferem); de 2008/09 em diante a lista oficial do qsl.qa (a soma do transfermarkt e a Wikipédia
diferentes na observação; D-253); 2006/07 e 2007/08 sem artilheiro. Hora: a do Catar (o ogol dá a de Brasília;
conferida com o transfermarkt, 95% iguais em UTC); em 2010/11 e 2011/12 a hora e o estádio do qsl.qa nos jogos com a
mesma data e o mesmo placar (a hora da noite sem o "PM" ganha 12 h); nas rodadas 1 e 2 de 2009/10 (Ramadã, jogos às 21:00
e 23:00) a do qsl.qa onde o ogol troca a hora dos jogos do dia.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (temporadas com os jogos todos); os placares do ogol
contra os da RSSSF; o campeão em duas fontes.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor ({n_rsssf} da RSSSF, {n_tm} do transfermarkt), {n_art} temporadas com
artilheiro; sem cartões (o transfermarkt só tem os vermelhos; ficam fora).

**Faltam (sem fonte):** os jogos de 1963/64 a 1995/96 (só 1979/80 com o desempate do título) e de 1997/98, e 1996/97
com 4 rodadas (nem a Wikipédia en ou ar, nem o ogol, o transfermarkt ou o qsl.qa têm os jogos; o qsl.qa começa em
2008/09); o mando dos confrontos repetidos da RSSSF (2001/02 a 2006/07; nenhuma outra fonte tem os jogos); autores dos gols de 2006/07 a 2010/11 (o transfermarkt começa em 2011/12; o "Match
Summary" do qsl.qa é um PDF por jogo, não baixado).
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
    n_tm = sum(1 for g in gols if g["fonte"] == "transfermarkt")
    j_tm = len({g["partida_id"] for g in gols if g["fonte"] == "transfermarkt"})
    n_qsl = 0   # temporadas do qsl.qa com o campeão e o vice (1º e 2º da tabela) iguais aos do pacote
    por_tp = {e["temporada"]: e for e in ed}
    for arq in sorted((PACOTE.parent / "qsl").glob("arquivo_*.json")):
        fim = int(arq.stem.split("_")[1])
        q = F.qsl_arquivo(fim)
        e = por_tp.get(f"{fim - 1}/{fim % 100:02d}")
        n_qsl += bool(e and len(q["tabela"]) > 1 and (q["tabela"][0]["clube"], q["tabela"][1]["clube"]) == (e["campeao"], e["vice"]))
    n_d228 = sum(1 for p_ in part if "data entre " in p_["observacao"] and not p_["data"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_tm=n_tm, j_tm=j_tm,
                            n_d228=n_d228,
                            n_rsssf=len(gols) - n_tm, n_qsl=n_qsl, n_art=len({a["temporada"] for a in art}),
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
