"""Escreve o relatório da coleta (docs/coleta/bhr-1.md) a partir do pacote e de data/coleta/bhr-1/conferencia_detalhe.json.

Uso: python coleta/bhr-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "bhr-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "bhr-1.md"

CABECALHO = """# Campeonato Bareinita (1ª divisão) — coleta de dados

Gerado por `python coleta/bhr-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/bhr-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1956/57 a 2025/26, as 70 edições da
lista de campeões da RSSSF, "Number of Titles (70, since 1957)", a mesma contagem da Wikipédia e do ogol; 2026/27, em
andamento, fica de fora). A temporada é a da lista, com dois anos (a RSSSF usa o ano final: 1957 é a 1956/57; a liga de
classificação de fevereiro a maio de 2002 é a 2001/02). Campeão: a lista da RSSSF (`bahchamp.html`). Títulos: {titulos}.

O que há em cada período: só o campeão em 36 edições (1956/57 a 1982/83, 1985/86 a 1987/88, 1989/90 a 1993/94 e
1996/97); só a tabela em 1983/84 (só os jogos e os pontos), 1984/85, 1988/89 (só a tabela do meio do turno e o
campeão), 1994/95 (com 6 resultados soltos), 1995/96 (só o quadrangular final) e 1997/98; tabela e jogos de 1998/99 a
2025/26, com 1999/00 em fases (dois grupos, segunda fase em dois grupos, semifinais, 3º lugar, final e grupo do
rebaixamento) e 2000/01 só com o 1º turno.

**Fora do pacote:** a Amir Cup / King's Cup, a FA Cup, a Crown Prince Cup, a Super Cup, a Federation Cup, a Elite Cup,
a 2ª divisão, a repescagem ("Promotion/Relegation Playoff", "Playoff Against Ninth Place") e a liga de empresas; o
torneio de 1931 (Muharraq) e o de 1951 (BAPCO), com a Força Aérea e empresas, que a RSSSF não conta; 2026/27.

**Fontes:** RSSSF (`data/coleta/bhr-1/rsssf/`, pasta `tablesb/`: as 34 páginas de temporada que a lista de campeões liga,
com a tabela e as rodadas com as datas; autores só em 2003/04 e 2005/06); ogol (competição "liga-barenita", id 821,
jogos em 2009/10, 2012/13, 2013/14 e de 2015/16 em diante, `data/coleta/bhr-1/ogol/` e `data/cache/ogol-bhr-1/`);
Wikipédia em inglês (artigos das temporadas: tabela de 1983/84 em diante e a matriz de resultados em 2009/10, 2011/12,
2019/20 e de 2022/23 em diante; os artigos dos clubes, em `data/coleta/bhr-1/wikipedia/clubes/`) e em árabe (os artigos
do Al-Najma, do Al-Shabab e do Al-Ittihad, em `wikipedia/clubes_ar/`). Pendências de fonte de 26/12/2026: Soccerway
(`coleta/bhr-1/soccerway.py`, cache `data/cache/sw-bhr-1/`): os 55 jogos de 2010/11 (fecham a tabela da RSSSF nos 8
clubes), a data de 85 jogos de 2011/12 e 2 jogos que a matriz não tem, e a data do jogo de 2025/26 que o ogol copiou;
kooora (notícia de 11/02/2012, `data/cache/kooora-bhr-1/`): os outros 2 jogos de 2011/12, que passa a ter os 90 e fecha
a tabela da RSSSF nos 10 clubes.

**Clubes:** {n_cl}, todos do Bahrein. Nome na grafia da Wikipédia em inglês, sem "SC"/"Club" (menos Bahrain Club e
Manama Club), com a cidade quando o nome já é de um clube de outro país (Al-Ahli de Manama, Al-Najma de Manama,
Al-Shabab de Manama, Al-Ittihad de Manama, Al-Qadisiya de Manama, Al-Ittifaq de Maqaba, Al-Tadamun de Buri) e com o
país quando nem a cidade se sabe (Al-Nasr (Bahrein), o campeão de 1958/59; Al-Khaleej (Bahrein), de 1988/89).
Identidade pela regra D-29 a (motivos no `coleta/bhr-1/clubes_bhr.py`): Al-Riffa = West Riffa (troca de nome em 2001;
a RSSSF: "Riffa (includes West Riffa)"); Bahrain Club = Bahrain (+ Al-Khaleej em 2002); Al-Hidd = Al-Sahel (fusão de
2002 do Qalali e do Hidd, rebatizada Al-Hadd em 2006/07; o clube guarda a fundação do Hidd, 1945); Al-Najma de Manama =
Al-Hilal (1996-2001) = Al-Wehda (1977-1996) = Al-Arabi, o campeão de 1974/75 (a linhagem do artigo em árabe do Al-Najma,
com a fonte do jornal Al-Ayam, e do artigo da liga na Wikipédia em inglês, "Al-Arabi (Al-Najma SC now)"; o "Al-Arabi"
da fusão do Al-Ittifaq de 2002 é outro, o de Daraz, de 1984; confirmado pelas conquistas do Al-Najma no Al-Ayam); separados: Al-Qadisiya de Manama, Qalali,
Jidhafs (no Al-Shabab de 2001), Al-Ittifaq de Maqaba e Al-Tadamun de Buri (fusões de 2002), East Riffa.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora;
jogos anulados (2010/11: o Al-Shabab e o Malkiya, que desistiram) ficam de fora. Jogos: a RSSSF; o ogol em 2025/26 (a
RSSSF só tem a tabela), com o placar da matriz da Wikipédia onde os dois discordam e a tabela da RSSSF fecha com ele; a
matriz da Wikipédia em 2011/12 (com o Soccerway e o kooora); o Soccerway em 2010/11. O mando: o da lista da RSSSF (quase todos os jogos no Estádio Nacional; a
lista às vezes põe o mesmo clube na frente nos dois jogos do par); onde a matriz da Wikipédia tem os dois jogos do par,
o mando sai dela. Correções com prova em `coleta/bhr-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o
campeão em cima; em 1999/00, o mata-mata e depois cada fase. Pontos por vitória tirados da tabela (2 até 1994/95, 3 de
1995/96 em diante). Rebaixado: o marcado na tabela e os de `explicacoes.REBAIXADO` (repescagem perdida e abaixo da linha
cheia: 2003/04, 2004/05, 2006/07, 2008/09, 2023/24); sem a marca os readmitidos (1998/99 e 2005/06, rebaixamento
anulado); conferido com a temporada seguinte. Mando do Soccerway em 5 jogos (`explicacoes.MANDO_SW`). Artilheiro: a soma
dos gols com autor quando ao menos 95% dos gols têm autor e a temporada tem todos os jogos (nenhuma temporada); e, pela D-312, a Wikipédia en e a ar quando batem (2006/07 Rico, 2019/20 Kamil Al-Aswad, 2020/21 e 2021/22 Mahdi Abduljabbar). Hora (só em 2025/26): a do Bahrein (o ogol dá a de Brasília; conferida com o Soccerway,
96 de 96 iguais em UTC). Data (D-228, 25/12/2026): o jogo de um cabeçalho com vários dias ("Round 2 [Dec 2-4]") fica
sem data, com "data entre 2 e 4/12 (a página dá só o intervalo)" na observação: {n_d228} jogos, todos de 1998/99 (os
outros cabeçalhos de vários dias das páginas são de copas).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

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
    n_d228 = sum(1 for p in part if "(a página dá só o intervalo)" in p["observacao"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_d228=n_d228,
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
