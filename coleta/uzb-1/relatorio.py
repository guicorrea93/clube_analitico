"""Escreve o relatório da coleta (docs/coleta/uzb-1.md) a partir do pacote e de data/coleta/uzb-1/conferencia_detalhe.json.

Uso: python coleta/uzb-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "uzb-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "uzb-1.md"

CABECALHO = """# Campeonato Uzbeque (1ª divisão) — coleta de dados

Gerado por `python coleta/uzb-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/uzb-1/pacote/`.

**Edições:** {n_ed}, de 1992 a 2026 (escopo aprovado pelo Guilherme em 16/12/2026): Oliy Liga (1992-2017) e Super Liga
(2018 em diante), desde a independência. Pontos corridos em turno e returno; 2018 com uma segunda fase em dois grupos
(título e rebaixamento). Campeão: a lista da RSSSF (`oezchamp.html`); vice: o 2º da tabela. 1992: título dividido entre
Pakhtakor e Neftchi (51 pontos cada): o Pakhtakor (1º da tabela, pelo saldo) em campeão, o Neftchi em co-campeão e o vice
vazio (D-07). Títulos: {titulos}.

**Fora do pacote:** o campeonato da república soviética (1926 a 1991; os clubes grandes jogavam o campeonato da URSS),
a copa, a supercopa, a 2ª e a 3ª divisão (Pro Liga, Birinchi Liga) e a repescagem contra a 2ª divisão.

**Fontes:** RSSSF (`data/coleta/uzb-1/rsssf/`, pasta `tableso/`: uma página por temporada, `oez92.html` a `oez09.html`
e `oez2010.html` em diante, de 2022 em diante em UTF-16; a lista de campeões, a de trocas de nome `oez-names.html` e a de
datas de fundação `oezfound.html`; jogos de todas as temporadas menos 2011 e 2012, com autores dos gols e público em
muitas); ogol (competição "liga-usbequistao", jogos de 2008 em diante: `data/coleta/uzb-1/ogol/` e
`data/cache/ogol-uzb-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, em várias, a matriz de
resultados, e os artigos dos clubes, em `data/coleta/uzb-1/wikipedia/`); fontes novas da 1ª revisão (16/12/2026),
usadas nas correções de 24/12: Wikipédia em russo (artigos das temporadas, com a matriz de resultados, a lista de jogos,
a tabela e os artilheiros, em `data/coleta/uzb-1/wikipedia/ru/`) e o calendário do transfermarkt (2007 a 2026,
`data/coleta/uzb-1/transfermarkt/`, extraído das páginas de `data/cache/tm-uzb-1/`). Fontes novas das pendências de
fonte de 25/12/2026: o site da liga (PFL, `pfl.uz`, API `api.pfl.uz/v1/web`: 2016 e 2018 a 2026, com estádio, público,
hora de início, gols e cartões; `coleta/uzb-1/baixar_pfl.py`, resumo em `data/coleta/uzb-1/pfl/`, respostas em
`data/cache/pfl-uzb-1/`); as rodadas do transfermarkt com os autores dos gols (2007 a 2026;
`coleta/uzb-1/baixar_tm_gols.py`, `transfermarkt/gols_<ano - 1>.json`, páginas em `data/cache/tm-uzb-1/`); a lista de
artilheiros da RSSSF (`rsssf/oeztops.html`) e as páginas de temporada do Bunyodkor e do Pakhtakor na Wikipédia en
(`wikipedia/clubes/*_season.txt`: a data do Lokomotiv x Bunyodkor de 2017 e a conferência da hora do site,
`coleta/uzb-1/conferir_hora.py`).

**Clubes:** {n_cl}, todos do Uzbequistão. Nome atual (ou o último), na grafia da Wikipédia em inglês, sem "FC"/"FK".
Identidade pela regra D-29 a, pelos artigos dos clubes e pelas listas da RSSSF (motivos no
`coleta/uzb-1/clubes_uzb.py`): trocas de nome (Buxoro = Nurafshon; Andijon = Navro'z; Dinamo Samarqand = Maroqand =
Afrosiyob = Samarqand-Dinamo; Dustlik = Politotdel; Khorazm = Dinamo Urganch; Bunyodkor = Quruvchi; OKMK = O.T.M.K. =
Olmaliq FK...); o "Paxtakor-79" de 1992 é o MHSK (o time do exército), não o Pakhtakor; o Kokand (Temiryo'lchi, 1992-2011)
e o Kokand 1912 (revivido em 2012) são dois clubes (refundação; a nota vai na classificação dos dois). Decididos pelo
Guilherme (D-135, 16/12): Kokand e Kokand 1912 separados; o Chirchiq FK (1992-1995) separado do Kimyogar Chirchiq
(2000-2001); o Guliston de 2000 no Guliston (com a nota da RSSSF); Kimyogar Olmaliq separado do OKMK.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (3-0); o jogo dado sem placar com vencedor é W.O.
(`wo_m`/`wo_v`, sem gols; código comum a, D-229; RC5-658): o "+:-" de 2001 e os 7 jogos do Obod depois da desistência
em 2017 ("awarded 0-0 loss"); jogo abandonado
sem placar dado fica de fora. A liga nunca teve mata-mata (o da página é da copa). Jogos: da RSSSF até 2008, do ogol de
2009 em diante (2011 e 2012 só pelo ogol); o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol
discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; data do ogol x data da RSSSF:
vale a que o transfermarkt confirma, e sem ele a da RSSSF quando a do ogol é a do dia seguinte ou põe um clube em dois
jogos no dia; os autores e o público da RSSSF entram também nos jogos do ogol (mesmo placar). Em 1996, 1997, 1999, 2000
e 2001 os jogos que a RSSSF não tem vêm da matriz de resultados da Wikipédia ru, sem data (D-136). Rodada com
cabeçalho de vários dias na RSSSF (1997 e 1998, inclusive o "[Sep 30, Oct 1]" da rodada 27 de 1997, achado em 25/12): o
jogo fica sem data, com "data entre ..." na observação (D-228, 25/12/2026). Autores dos gols: os da RSSSF; nos jogos sem
eles, os do site da liga (2016 e 2018 a 2026) e depois os do transfermarkt (2007 a 2026), só com o mesmo placar e quando
os gols somam o placar lado a lado (no transfermarkt, passo a passo). Estádio, público e cartões: o site da liga, nos jogos
de mesmo placar (o público da RSSSF fica onde já havia). Correções com
prova em `coleta/uzb-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; em 2018, a dos
dois grupos da segunda fase. Pontos por vitória tirados da tabela (2 até 1994, 3 de 1995 em diante). Rebaixado:
"Relegated" na tabela da RSSSF; "Relegation Playoff" só quando o clube não está na edição seguinte; quem caiu em campo e
ficou pela desistência, exclusão ou licença negada de outro fica com a marca e a nota (D-319); licença negada, desistências e exclusões com a nota da RSSSF. Artilheiro: a lista da RSSSF
conferida com a Wikipédia ru (D-75) em 1995, 2000, 2004, 2005 e 2024, e em 2003 a lista de artilheiros da RSSSF
(`oeztops`), a ru e a en (Idiatullin e Mirxoldirshoyev, 26; a página da temporada dá 25 e 21); em 2017 as Wikipédias ru e
en (Bikmaev, 27; a soma do transfermarkt dá 26; RC5-316); nas outras, a soma dos gols com autor quando ao menos 95% dos
gols têm autor, com a 2ª fonte (a `oeztops` da RSSSF e as Wikipédias ru/en) em todas: 1992, 1993, 2006 a 2010, 2013,
2014, 2015, 2019 a 2023, 2025 e 2026 (explicacoes.SEGUNDA_FONTE; D-324: nenhum artilheiro de uma fonte só; em 1993 a
soma, que cobre 711 de 714 gols, dá 24 como a ru, e a oeztops 26: fica 24, D-253; uma grafia só por jogador: Dragan
Ćeran, Igor Sergeyev; RC5-318).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (em 1992, 1994 e 1995 com os jogos dados sem gols, como
a RSSSF conta; em 2018, a da primeira fase); a tabela da RSSSF contra a da Wikipédia; os placares do ogol contra os da
RSSSF e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** {sem_jogos}. **Jogos sem data:** os 90 da matriz da Wikipédia ru (1996 3, 1997 64, 1999 1,
2000 10, 2001 12: os 11 que a RSSSF não tinha e o que ocupa o lugar da linha repetida da rodada 2), os {n_intervalo} das
rodadas de vários dias da RSSSF (D-228) e alguns da RSSSF ("[?]" em 1995, o jogo dado Nurafshon 0-3 Neftchi e o
Academia 2-1 Pakhtakor de 2001, adiado, que a página põe no dia de outro jogo do Academia: RC5-319).

**Hora:** {n_h} jogos, de 2018 a 2026, pela hora de início do site da liga (pfl.uz, em UTC, passada para a de Tashkent,
UTC+5), só onde o calendário do transfermarkt dá a mesma hora (D-251, 26/12/2026; `coleta/uzb-1/extrair_tm_hora.py`,
`data/coleta/uzb-1/transfermarkt/hora_<ano - 1>.json`; a conferência da revisão é `revisao/RC6/AS7/hora_pfl_tm.py`). Nos
outros jogos com hora no site, sem hora, com a nota "hora: o site da liga e o transfermarkt discordam" (ou "o
transfermarkt não tem a hora do jogo", nos da segunda fase de 2018, que a página dele não tem); com a hora do site fora
de 12:00-23:00 (a de lançamento do resultado, 2020), sempre sem hora. A do ogol não é a hora local (UZB1-020) e saiu por
decisão do Guilherme de 24/12/2026.

**Resumo:** {n_j} jogos, {n_g} gols com autor ({por_fonte}); {n_c} cartões (site da liga); estádio em {n_e} jogos.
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
    n_intervalo = sum(1 for p in part if "data entre " in p["observacao"])
    cart = ler("cartoes")
    fg = Counter(g["fonte"] for g in gols)
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_intervalo=n_intervalo,
                            por_fonte=", ".join(f"{f} {n}" for f, n in fg.most_common()), n_c=len(cart),
                            n_e=sum(1 for p in part if p["estadio"]), n_h=sum(1 for p in part if p["hora"]),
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
