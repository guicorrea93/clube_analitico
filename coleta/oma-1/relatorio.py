"""Escreve o relatório da coleta (docs/coleta/oma-1.md) a partir do pacote e de data/coleta/oma-1/conferencia_detalhe.json.

Uso: python coleta/oma-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "oma-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "oma-1.md"

CABECALHO = """# Campeonato Omanense (1ª divisão) — coleta de dados

Gerado por `python coleta/oma-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/oma-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1975/76 a 2025/26, as edições da lista
de campeões da RSSSF, `omanchamp.html`; 2026/27, em andamento, fica de fora). Campeão: a lista da RSSSF; vice: o 2º da
tabela (a nota da lista em 1982/83, 1984/85 e 1989/90; o perdedor da decisão em 1975/76). Sem campeão: 2020/21
(abandonada pela covid e anulada), com a tabela do abandono. A Wikipédia e o ogol começam em 1976/77: a edição de
1975/76 (Fanja 4-0 Rowi) dá ao Fanja um título a mais que eles (10 na RSSSF, 9 na Wikipédia). Títulos: {titulos}.

**Fora do pacote:** a Sultan Qaboos Cup, a Supercopa, a Prime Cup, a Professional Cup, a Copa da Federação, a 1ª
divisão (2º nível) e a repescagem contra ela.

**Fontes:** RSSSF (`data/coleta/oma-1/rsssf/`, pasta `tableso/`: 36 páginas de temporada, com a tabela; os jogos com a
data de 1998/99 em diante, 4 rodadas em 1996/97; os autores em 1998/99, 1999/00, 2001/02 e em parte de 2003/04, 2004/05
e 2008/09); ogol (competição "liga-oma", id 3360; jogos de 2016/17 em diante, `data/coleta/oma-1/ogol/` e
`data/cache/ogol-oma-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, de 2003/04 a 2016/17 e em
2024/25, a matriz de resultados; os artigos dos clubes, em `data/coleta/oma-1/wikipedia/`); Sportytrader e Sportradar
(dois jogos de 2025/26, `explicacoes.JOGO_CORRIGE`). Pendências de fonte de 26/12/2026 (`coleta/oma-1/outras_fontes.py`):
Soccerway (o feed da página de resultados, só as últimas rodadas: 104 jogos de 2010/11, 103 de 2011/12 e 106 de 2025/26,
em `data/coleta/oma-1/soccerway/`) e transfermarkt (os 182 jogos de 2025/26, em `data/coleta/oma-1/transfermarkt/`);
o jornal Oman Daily (a cidade do Al-Bashaer).

**Clubes:** {n_cl}, todos de Omã. Nome na grafia da Wikipédia em inglês, sem "SC"/"Club", com a cidade quando o nome é
também de um clube de outro país (Al-Nasr de Salalah, Al-Ittihad de Salalah, Al-Oruba de Sur, Al-Wahda de Sur,
Al-Shabab de Barka, Al-Nahda de Buraimi, Al-Salam de Sohar, Al-Shorta de Muscat, Al-Bashaer de Omã). Identidade pela
regra D-29 a (motivos no `coleta/oma-1/clubes_oma.py`): Salalah = Al-Hilal (renomeado em 2010; a nota da RSSSF de
2010/11, "Al-Itihad were renamed Salalah", está errada) e o Al-Ittihad de Salalah é outro clube; Muscat = Rowi/Ruwi
(fusão com o Al-Bustan no meio de 2003/04; o Muscat fica com a história do Ruwi); Ahli Sidab = Al-Ahli (fusão com o
Sidab em 2004; fica com o título de 1981/82); Nizwa = o "Nazwa" de 2002/03 (fusão com o Barkat Al-Moz); Al-Nahda de
Buraimi (fusão de 2003 do Buraimi com o Mehdha) separado do Buraimi; confirmados em 24/12: Muscat = Rowi, Ahli Sidab = Al-Ahli,
Nizwa = Nazwa.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem placar dado fica de fora ("abd" com
a "[replay]" depois, 2014/15). Jogos: a RSSSF (as rodadas, com a data); o ogol em 2025/26 e para conferir; a matriz da
Wikipédia em 2010/11 e 2011/12 (sem jogos na RSSSF nem no ogol), com a data e a rodada do Soccerway nos jogos que ele
tem (207 dos 264) e dois placares de 2010/11 corrigidos por ele (`explicacoes.MATRIZ_CORRIGE`: com eles a tabela da
RSSSF fecha nos 12 clubes). D-228 (25/12/2026): os 15 jogos das rodadas de vários dias da RSSSF ("Round 12 [Feb 20,21]"
de 1996/97; "[Jan 27,28]" e "Round 14 [Mar 10-13]" de 1999/00) ficam sem data, com "data entre ... (a página dá só o
intervalo)" na observação; nenhuma outra fonte tem esses anos. O mando dos pares que a lista da RSSSF dá
com o mesmo clube na frente: pela matriz da Wikipédia ou pelo ogol, quando eles têm o jogo. Os desempates (1994/95,
2011/12, 2012/13 do título; 1998/99 do 2º lugar) e a decisão de 1975/76 em fases próprias. Correções com prova em
`coleta/oma-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; 1985/86 em fases
(`parte2.py`, só as tabelas). Pontos por vitória tirados da tabela (2 até 1991/92, 3 desde 1994/95). Rebaixado: o
marcado na tabela (e o excluído, Dhofar 2023/24); quem caiu no campo e ficou pela desistência ou exclusão de outro fica
rebaixado, com a nota (D-319: 2019/20 Oman Club, 2023/24 Bahla); o salvo pela ampliação da liga fica sem a marca, com a
nota (2011/12). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm
autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia; em 2001/02, os jogos das rodadas 1 a 11 contra a
tabela da 11ª rodada; em 2010/11 e 2011/12, a matriz contra o Soccerway; em 2025/26, os jogos do ogol contra o
transfermarkt e o Soccerway (os mesmos pares e placares em todos).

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
