"""Escreve o relatório da coleta da liga de Bangladesh (docs/coleta/ban-1.md) a partir do pacote e de
data/coleta/ban-1/conferencia_detalhe.json.

Uso: python coleta/ban-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "ban-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "ban-1.md"

CABECALHO = """# Campeonato Bangladês (1ª divisão) — coleta de dados

Gerado por `python coleta/ban-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/ban-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1948 a 2025/26, a contagem oficial de 69
títulos da RSSSF e da Wikipédia): a liga de Dhaka de 1948 a 2005 (53 edições, contada como a 1ª divisão do país,
com os anos do Paquistão Oriental, 1948 a 1970; First Division até 1991/92, Premier Division de 1993 em diante) e a
liga nacional de 2007 a 2025/26 (18 edições: B.League, Bangladesh League, Bangladesh Premier League e Bangladesh
Football League). 1972 e 2020 (abandonadas) entram sem campeão. A temporada é a da lista de campeões da RSSSF
(`bangchamp.html`): um ano quando a liga coube num ano civil ("2012", "2019"...), dois quando passou a virada; a
"2004/05" da lista é a 2005 (jogada de maio a setembro de 2005). Campeão e vice: a lista da RSSSF (o vice de 1962 pela
tabela). Títulos: {titulos}.

O que há em cada período: só o campeão em 1949 a 1961, 1967, 1968, 1970 e 1973 a 1983 (1948 com os participantes);
só a tabela em 1984 a 1996 (1987 com o jogo extra do título; 1991/92 com um resultado solto); todos os jogos em 1962 a
1966 e 1969 (as fichas da Wikipédia, com os autores, do Pakistan Observer;
1964 a 1966 sem tabela publicada), na liga de Dhaka de 1997/98 a 2005 (1997/98 a 2002 em fases: primeira fase, grupos
do título e do rebaixamento com os pontos acumulados e, em 2000, fase final nas duas pontas) e na liga nacional de
2007 a 2025/26 (2012 pelo calendário do transfermarkt, que fecha a tabela da RSSSF; 2010/11 com o 2º turno pelo ogol,
conferido com o transfermarkt; 2020 até a parada). A liga de Dhaka de 2001 está no fim da página "Bangladesh 2001/02"
da RSSSF (bang01), com os jogos.

**Fora do pacote:** o Campeonato Nacional (2000 a 2005/06, uma copa em paralelo, que a federação não contava como 1º
nível), a Federation Cup, a Independence Cup, a Super Cup, a Sher-e-Bangla Cup, as divisões de baixo de Dhaka, a
Championship League (2ª divisão nacional), as ligas de Chittagong e das outras cidades, os campeonatos de Dhaka antes
de 1948 (não reconhecidos) e a 2026/27 (em andamento).

**Fontes:** RSSSF (`data/coleta/ban-1/rsssf/`, pasta `tablesb/`: a lista de campeões e as páginas das temporadas, com a
tabela e as rodadas com as datas; autores em 2008/09 e 2009/10); ogol (competição "liga-bangladexe", jogos de 2008/09
em diante, menos 2011/12 e 2016; `data/coleta/ban-1/ogol/` e `data/cache/ogol-ban-1/`); Wikipédia em inglês (a lista de
campeões, os artigos das temporadas da liga nacional, em `wikipedia/temporadas/`, e da liga de Dhaka, em
`wikipedia/dhaka/`, com as fichas dos jogos de 1962 a 1966 e 1969 e a matriz de resultados de 1997/98, 2003/04, 2005
e de 2016 em diante; os artigos dos clubes, em `wikipedia/clubes/`).

**Clubes:** {n_cl}, todos de Bangladesh. Nome do artigo da Wikipédia em inglês, sem o "Limited" e sem o patrocinador;
os de mesmo nome em cidades diferentes levam a cidade: Abahani de Dhaka, Abahani de Chittagong e Abahani de Khulna;
Mohammedan de Dhaka e Mohammedan de Chittagong (o Mohammedan de Calcutá, da Índia, é outro). Identidade pela regra D-29
a (motivos no `coleta/ban-1/clubes_ban.py`): Abahani de Dhaka = Abahani Krira Chakra (1972, a reorganização do Iqbal SC)
= Abahani Ltd.; Dhanmondi SC = Dhanmondi Club (1962) = Lt. Sheikh Jamal Dhanmondi Club (2010) = Dhanmondi Sports Club
(2026); Team BJMC = EPIDC = BIDC/BJIC (a RSSSF soma os 5 títulos); Bangladesh Police = Police AC; PWD SC = B.P.W.D.;
BG Press = Bengal Government Press = EGP Press; Bangladesh Railway = East Bengal Railway = P.E. Railway; Border Guard
Bangladesh = East Pakistan Rifles; Adamjee SSC = Adamjee Jute Mills; Fakirerpool YMC = Fakirerpool SC; Mirpur
Chalantika = Chalantika KC; AFC Uttara = Azampur FC Uttara.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; vitória sem o placar ("bt": `vit_m`, sem gols; 2002 e
2003/04), empate sem o placar ("drw", "draw": `emp`; 2000 e 1997/98) e W.O. das fichas da Wikipédia (o adversário não
compareceu: `wo_m`; 1962 a 1964), sem placar, contando na tabela (regra comum de 02/01/2027); jogo abandonado e repetido: fica o repetido; jogos do clube que desistiu e saiu
da tabela (1962, 1963) ficam de fora; a derrota dada aos dois (2001) fica sem placar. Jogos: a RSSSF; o ogol confere
e completa o 2º turno de 2010/11 (conferido com o transfermarkt) (o ogol junta os
dois Mohammedan num clube só de 2008/09 a 2010/11: qual é qual sai da RSSSF, `fontes._mohammedan`); a Wikipédia nas
fichas dos anos 60 e na 1ª fase de 1997/98. O mando: o da lista da RSSSF; onde a matriz da Wikipédia tem os dois jogos
do par, o mando sai dela. Classificação: a tabela final da RSSSF (ou da Wikipédia), com o campeão em cima; nas
temporadas em fases, cada clube com a linha da última fase em que jogou, na ordem da posição da RSSSF; em 1964 a 1966,
a tabela calculada dos jogos. Pontos por vitória tirados da tabela: 2 até 1983 e de 1987 a 1994, 3 de 1984 a 1986 e de
1995 em diante; de 2000 a 2002 o empate era decidido nos pênaltis (3, 2 e 1 pontos; o ponto a mais da vitória nos
pênaltis fica em `ajuste_pontos`). Artilheiro: a soma dos gols com autor quando todos os jogos estão e ao menos 95% dos
gols têm autor e a Wikipédia confere (2008/09 e 2009/10; D-75); nas outras, a lista quando a RSSSF e a Wikipédia dão o
mesmo nome e os mesmos gols (`explicacoes.ARTILHEIRO`: 1987, 1989/90, 1993, 1995, 1997/98, 2001, 2002, 2003/04 e 2007).
As grafias do mesmo jogador num nome só (`explicacoes.GRAFIA_AUTOR` e `GRAFIA_AUTOR_ED`: no mesmo clube e temporada, e
entre temporadas seguidas no mesmo clube, D-313). Rebaixado: o marcado na tabela, conferido contra a temporada seguinte e
corrigido por prova (`explicacoes.REBAIXAMENTO`: 1999 Fakirerpool e Mirpur Chalantika, pela nota da RSSSF depois da
repescagem; 2016 Feni e Uttar Baridhara, rebaixados pela BFF; 1991/92, os 10 de baixo, pela reforma de 1993, D-113 e
D-290; 1989/90 Dhaka Wanderers sem a marca, salvo pela ampliação da liga, D-319). Em 1999, o Fakirerpool fica em 9º e o
Brothers Union em 8º pela posição final da RSSSF (`explicacoes.POSICAO_FINAL`).

**Regras comuns da Ásia (recado da revisão de 30/12/2026):** a rodada só com o intervalo dos dias na página (1999,
grupo do rebaixamento, 9 jogos) fica sem data, com "data entre 4 e 7/08 (a página dá só o intervalo)" (D-228; nenhuma
outra fonte tem o dia); o dia com "?" da página fica, com "data incerta (a página: 24/11?)" (D-246), ou sem data quando
daria a um clube dois jogos no mesmo dia (2000, Badda Jagoroni x Brothers Union); o jogo abandonado e completado depois
do minuto em que parou ("[remaining 83']") é um jogo só, com o placar final, a data do início e "suspenso em ... e
completado em ..." (D-259; 2015, dois jogos, e 2024/25, um); o jogo abandonado e jogado de novo fica com o de novo. A
ordem das temporadas em fases já é a da página (a numeração seguida da RSSSF nos grupos do título e do rebaixamento):
não mudou.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (ou a da Wikipédia); a tabela da RSSSF contra a da
Wikipédia; os placares da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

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
