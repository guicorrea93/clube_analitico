"""Escreve o relatório da coleta (docs/coleta/tkm-1.md) a partir do pacote e de data/coleta/tkm-1/conferencia_detalhe.json.

Uso: python coleta/tkm-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "tkm-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "tkm-1.md"

CABECALHO = """# Campeonato Turcomeno (Ýokary Liga, 1ª divisão) — coleta de dados

Gerado por `python coleta/tkm-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/tkm-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, as 34 edições da Ýokary Liga
desde a independência, da lista de campeões da RSSSF, `turkmchamp.html`). Não houve temporada 1997 nem 1999 separada (a
liga passou para outono e primavera em 1997/98 e 1998/99 e voltou ao ano civil em 2000). Em fases: 1993 (primeira fase
e os grupos do título e do rebaixamento) e 1997/98 (fase preliminar e campeonato), pelo `parte2.py`; 1995 e 1996 só com
a tabela da fase final (que soma a primeira). Campeão: a lista da RSSSF; o vice, da tabela. Títulos: {titulos}.

**Fora do pacote:** o campeonato da RSS Turcomena (1937/38 a 1991: uma liga regional, sem os clubes que jogavam as
divisões soviéticas), a copa, a supercopa, a copa da federação e a Birinji Liga (2ª divisão).

**Fontes:** RSSSF (`data/coleta/tkm-1/rsssf/`, pasta `tablest/`: uma página por temporada; de 1992 a 1994 a tabela de
confrontos, sem datas; de 1996 a 1998/99 jogos soltos; de 2002 em diante as rodadas, com a data de 2002 e de 2004 em
diante, e os autores de 2002 a 2007 e de 2025 e 2026); ogol (competição "liga-turcomenistao", id 1962, jogos de 2012 em
diante, menos 2016; `data/coleta/tkm-1/ogol/` e `data/cache/ogol-tkm-1/`); Wikipédia em inglês (artigos das temporadas,
com a tabela e, em 2009 a 2011, 2013 a 2015 e de 2019 em diante, a matriz de resultados; os artigos dos clubes, em
`data/coleta/tkm-1/wikipedia/`); Soccerway (26/12/2026: os 90 jogos de 2010, `data/coleta/tkm-1/soccerway/`, só para o
dia dos jogos de rodada com intervalo de datas; o arquivo dele começa em 2010; 30/12/2026: os 105 últimos jogos de 2022,
para o dia incerto da D-246); Sport-Express de 20/08/1998 (a tabela final de 1997/98, `data/cache/se-tkm-1/`).

**Clubes:** {n_cl}, todos do Turcomenistão. Nome na grafia turcomena (Köpetdag, Nebitçi, Şagadam, Aşgabat), com a cidade
quando o nome sozinho é genérico (Turan Daşoguz, Energetik Mary). Identidade pela regra D-29 a, pelos artigos dos clubes,
pelas notas de troca de nome da RSSSF e pelo código do clube no ogol (motivos no `coleta/tkm-1/clubes_tkm.py`): Nebitçi
= FC Balkan (2010 a 2018); Lebap = Exkavatorshchik-Lebap = Jeýhun = Garagum = Bagtyýarlyk = Bagtyýarlyk-Lebap; Turan
Daşoguz = Zarya-MALS Dashkovuz = FK Daşoguz; Ahal = Akhal Akdashayak = Ahal Annau; HTTU = ITTU = Ýedigen; Asudalyk =
Galkan; Büzmeýin = Sport Byuzmeyin = Bezmeyin; Pagtaçy Çärjew = Hlopkovik (confirmado em 24/12/2026); Balkan Nebit-Dag =
Arlan = Shazada (1992, 1993 e o "Balkan" de 1997/98; decisão do Guilherme de 24/12/2026); separados: Khazar Türkmenbaşy
(1992 e 1993) ≠ Şagadam (a RSSSF tem os dois em 1993, em divisões diferentes; decisão do Guilherme de 24/12/2026, com a
nota nos dois), Dagdan e Köpetdag-2 (times B do Köpetdag), Balkan Nebit-Dag ≠ Nebitçi, Jeýhun Seýdi ≠ Lebap.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; de 2012 em diante a RSSSF dá os jogos dados sem gols
("awarded 0-0 win to X", "X forfeited"), e a tabela conta a vitória sem os gols: o jogo fica W.O. (`wo_m`/`wo_v`), sem
placar, com o vencedor na observação; os W.O. da tabela de confrontos de 1992 e 1993 ("+:-") também (75 jogos; código
comum a, D-229; RC5-651); `awd` sem gols só na derrota dada aos dois (2011); o resultado sem placar ("bt"/"won", "lt"/"lst", "drw": 17 jogos de 2006 e
5 de 1998/99) fica vit_m, vit_v ou emp, sem gols (código comum a; a tabela da RSSSF depois da 20ª rodada de 2006 fecha
com eles; o "drw" de 1998/99 abaixo de "Rounds 20-22 missing." fica sem rodada, com a nota, RC5-653). Último que caiu no
campo e ficou pela saída de outro: com a marca e a nota (D-319; 2015 e 2016 Turan Daşoguz, RC5-650). Jogos: a
RSSSF quando tem todos; o ogol em 2012 e 2015 (a RSSSF tem 143 e 179 dos jogos), com o placar e o mando da RSSSF onde
ela fecha a tabela; a matriz da Wikipédia em 2011. Correções com prova em `coleta/tkm-1/explicacoes.py`. Classificação:
a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, a fase alcançada; 1997/98, a tabela final de
28 rodadas do Sport-Express de 20/08/1998 (D-285, decisão do Guilherme de 30/12/2026: o Dagdan, time B do Köpetdag,
vice; o Nisa 3º; com a correção de digitação Şagadam 1-2-25). Pontos por vitória tirados da tabela (2 até 1994, 3 desde
1995). Rebaixado (revisão de 30/12/2026): o marcado na tabela ("Relegation play-off", com ou sem hífen, não conta), o
"Relegated: X" de depois da tabela e o que outra fonte prova com a temporada seguinte confirmando
(`explicacoes.REBAIXADO`); quem sai da liga sem rebaixamento fica com a nota do motivo, ou "sem fonte para o motivo".
Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor, ou a lista da página, sempre com a 2ª
fonte que confere (D-75: a Wikipédia en em 2005, 2025 e 2026). D-246: o dia com "?" fica, com a nota; com o ogol e o
Soccerway em dias diferentes, fica o da página. Datas (D-228, 25/12/2026): o jogo de rodada com intervalo de datas na RSSSF
("Round 4 [May 17,18]") fica sem data, com "data entre ... (a página dá só o intervalo)" na observação: {d228}.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Pendências de fonte (26/12/2026):** procurados a Wikipédia em russo (artigos das temporadas, `data/cache/ruwiki-tkm-1/`:
só tabelas e, em 1992, 1997/98 e 1998/99, as mesmas tabelas de confrontos da RSSSF), as fichas do ogol (sem os autores
nem os cartões), o transfermarkt (não tem a liga), o Soccerway (desde 2010, sem os autores), o KLISF (fora do ar) e o
footballfacts (sem a liga). Achada a tabela final de 28 rodadas de 1997/98 no Sport-Express de 20/08/1998
(`data/cache/se-tkm-1/`): fecha com uma correção de digitação (Şagadam 1-2-25) e dá o Dagdan em 2º e o Nisa em 3º;
entrou em 30/12/2026 pela decisão do Guilherme (D-285).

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
    d228 = Counter(p["temporada"] for p in part if "a página dá só o intervalo" in p["observacao"])
    d228_dia = Counter(p["temporada"] for p in part if "a página dá só o intervalo" in p["observacao"] and p["data"])
    txt_d228 = (f"{sum(d228.values())} jogos (" + ", ".join(f"{t}: {n}" for t, n in sorted(d228.items())) + "), "
                f"{sum(d228.values()) - sum(d228_dia.values())} sem data e {sum(d228_dia.values())} com o dia do Soccerway "
                "(2010: o mesmo mando e placar, dentro do intervalo)") if d228 else "nenhum jogo"
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), d228=txt_d228,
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
