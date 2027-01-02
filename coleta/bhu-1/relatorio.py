"""Escreve o relatório da coleta (docs/coleta/bhu-1.md) a partir do pacote e de data/coleta/bhu-1/conferencia_detalhe.json.

Uso: python coleta/bhu-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "bhu-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "bhu-1.md"

CABECALHO = """# Campeonato Butanês (1ª divisão) — coleta de dados

Gerado por `python coleta/bhu-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/bhu-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a A-Division de Thimphu de 1986 e de 1996
a 2011 (a 1ª divisão de fato, que dava o campeão nacional e, desde 2004, o representante na AFC President's Cup) e a
liga nacional de 2012/13 a 2026 (National League até 2018, Premier League de 2019 em diante). Campeão: a lista da RSSSF
(`bhutanchamp.html`, atualizada em 3/10/2026); vice: as listas da Wikipédia ("Thimphu League" e "Bhutan Premier
League") ou o 2º da tabela. Títulos: {titulos}.

Decisões do Guilherme (23/12/2026): (1) 1996 e 2000 com o Druk Pol campeão, como a lista; as finais das páginas da
RSSSF são de outros torneios e não entram como jogos da liga; (2) 1987 a 1995 ("not known") sem edição; (3) 2001 é a
Super League nacional (grupos e mata-mata em Phuentsholing), em fases; a fase de Thimphu fica fora; (4) a A-Division de
2012 (eliminatória da National League 2012/13), a Thimphu League de 2013 a 2018 e a Super League de 2019 e 2020 ficam
fora; 2013 tem duas edições ("2012/13", de dezembro de 2012 a fevereiro de 2013, e "2013", de setembro a novembro);
(5) 2026 entra (Paro FC campeão; os jogos da RSSSF). Do agente: 2002 só com o campeão (a A-Division de julho e agosto
era a fase de classificação da Super League, da qual não há jogos; os 6 resultados conhecidos ficam na observação, como
a fase de Thimphu de 2001); a temporada "2022/23" da RSSSF é a "2022" (de agosto de 2022 a janeiro de 2023).

O que há em cada período: só o campeão em 7 edições (1996 a 2000, 2002 e 2004) e em 2006 (com 6 jogos); só a ordem
de chegada em 2011; tabela sem os gols e parte dos jogos em 2003 e 2005; tabela parcial e parte dos jogos em 2007 e
2008; 2001 em fases (dois grupos de 3, semifinais, 3º lugar e final, com os autores dos gols do mata-mata); tabela e
todos os jogos em 1986 (pela tabela de confrontos, sem as datas), 2009, 2010 e de 2012/13 a 2026.

**Fora do pacote:** a fase de Thimphu de 2001 e a A-Division de 2002; a A-Division/Thimphu League de 2012 a 2019 e a
Super League de 2019 e 2020 (2ª divisão e eliminatórias); a B e a C Division; as eliminatórias da Premier League
(2022 a 2026); as copas (Club Championship, Knock-Out Championship, Club Cup, President's Cup 2022); a repescagem; as
finais de 1996 ("8th Thimphu Championship") e de 2000 ("Inter-club League cum Knockout-tournament").

**Fontes:** RSSSF (`data/coleta/bhu-1/rsssf/`, pasta `tablesb/`: as 29 páginas de temporada que a lista de campeões
liga e a lista de datas de fundação dos clubes, `bhutanfound.html`); ogol (competição "liga-butanesa", id 2084, jogos
em 2010, 2012/13, 2013 e de 2015 em diante; os rótulos do seletor estão deslocados e a edição de cada temporada sai das
datas, `fontes.OGOL_EDICAO`; `data/coleta/bhu-1/ogol/` e `data/cache/ogol-bhu-1/`); Wikipédia em inglês (artigos das
temporadas, com a tabela de 1986 a 2022, menos 1996 a 2000, 2002, 2004 e 2006; 2023 não tem artigo e o de 2026
redireciona para o da liga; os artigos dos clubes, em `data/coleta/bhu-1/wikipedia/clubes/`).

**Clubes:** {n_cl}, todos do Butão. Nome sem o "FC", menos onde ele diferencia (Paro FC, Thimphu FC, Samtse FC, FC
Tertons, FC Takin, FC Gelephu). Identidade pela regra D-29 a (motivos no `coleta/bhu-1/clubes_bhu.py`): Druk Pol =
Royal Bhutan Police (1986); Tensung = Royal Bhutan Army ("later renamed Tensung FC" e "formerly Royal Bhutan Army", RSSSF); Thimphu City =
Zimdra; Drukpa = Namlha; Druk United de 2003 = o de 2014 em diante ("revived 2009": inatividade, sem refundação); RIHS =
Health School (1986). Clubes à parte: o Paro FC, o Thimphu FC e o Samtse da Super League de 2001 ("(2001)": o Paro FC é
de 2018, o Thimphu FC de 2015 e o Samtse FC de 2012); o Thimphu FC promovido em 2026 ("(2026)": o de 2015 foi dissolvido
em 2019, e o ogol dá outro código); o Phuentsholing FC (2012/13, 2013; fundado em 2012) e o Phuentsholing City (2017:
"entered the league for the first time", Daily Bhutan; decisão do Guilherme de 24/12/2026; a Wikipédia e o ogol juntam
os dois); o Phuentsholing United (2018).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2009: 1; 2016: 5, os do Bhutan Clearing, que abandonou;
2024: 1); jogo interrompido e completado em outro dia: um jogo só, com o placar final, a data do início e "suspenso em
... e completado em ..." (D-259; 2024 e 2025); o dia com "?" fica, com "data incerta (a página: 24/07?)" (D-246; 2003 e
2007); resultados sem placar ("bt",
"lt", "drw", "-") fora dos jogos, na observação da edição. Jogos: a RSSSF (com a data; o ano pela temporada: a 2012/13
de dezembro a fevereiro, a 2022 de agosto a janeiro). O mando: o da lista da RSSSF (em 2009 e 2010 todos os jogos em
Thimphu, e a lista põe o mesmo clube na frente nos dois jogos de vários pares). Classificação: a tabela final da RSSSF,
com o campeão em cima; em 2001, o mata-mata e depois a fase de grupos. Pontos por vitória: 2 em 1986, 3 depois.
Artilheiro: o publicado (RSSSF em 2007 e 2016; o quadro do artigo da Wikipédia em 2015, 2017, 2019, 2021, 2022 e 2024).

**Recado da revisão de 02/01/2027 (BHU1-001, 002 e o código comum):** os rebaixados de 2019 (Phuentsholing United),
2021 (Gomo, FC Gelephu) e 2022 (FC Takin, Paro Rinpung), como os de 2023 a 2025: sem a vaga automática e fora da liga
seguinte; o artilheiro só com duas fontes (D-75): fica 2016, e 2024 (Richard Gadze, Paro FC, 27: a Wikipédia e a BBS
de 21/10/2024; 23 no transfermarkt, D-324); os de uma fonte só (2007, 2015, 2017, 2019, 2021, 2022) vão para a observação da edição; os jogos
"bt"/"lt" da página (2003, 2007 e 2008, 7 jogos) entram sem placar como vitória ("vit_m"/"vit_v"), com os ids no fim da
temporada, e contam na tabela.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com os jogos inteiros); a
tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol (com o jogo de mando trocado à parte).

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor (2001 e um jogo de 2007); sem cartões (nenhuma fonte os tem).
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
        og = d["conf"].get("ogol")
        if og:
            linhas.append(f"- ogol: {og['jogos_ogol']} jogos; {og['iguais']} placares iguais, {og['diferentes']} diferentes, "
                          f"{og['mando_trocado']} com o mando trocado, {og['sem_par']} jogos da RSSSF sem par no ogol; "
                          f"{og['datas_diferentes']} datas diferentes.")
        if "Wikipédia" in d["conf"]:
            linhas.append(f"- Wikipédia: {d['conf']['Wikipédia']} linhas da tabela iguais às da RSSSF.")
        if d["difs"]:
            linhas.append("- Diferenças: " + "; ".join(d["difs"]) + ".")
        if t in arts:
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']}" + (f" ({a['clube']})" if a["clube"] else "")
                                                       + f", {a['gols']}" for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
