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
resultados, e os artigos dos clubes, em `data/coleta/uzb-1/wikipedia/`).

**Clubes:** {n_cl}, todos do Uzbequistão. Nome atual (ou o último), na grafia da Wikipédia em inglês, sem "FC"/"FK".
Identidade pela regra D-29 a, pelos artigos dos clubes e pelas listas da RSSSF (motivos no
`coleta/uzb-1/clubes_uzb.py`): trocas de nome (Buxoro = Nurafshon; Andijon = Navro'z; Dinamo Samarqand = Maroqand =
Afrosiyob = Samarqand-Dinamo; Dustlik = Politotdel; Khorazm = Dinamo Urganch; Bunyodkor = Quruvchi; OKMK = O.T.M.K. =
Olmaliq FK...); o "Paxtakor-79" de 1992 é o MHSK (o time do exército), não o Pakhtakor; o Kokand (Temiryo'lchi, 1992-2011)
e o Kokand 1912 (revivido em 2012) são dois clubes (refundação). A confirmar: o Guliston de 2000, Kimyogar Chirchiq =
Chirchiq FK, Kimyogar Olmaliq ≠ OKMK.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (3-0; "+:-" sem placar também fica 3-0); em 2017 os
jogos do Obod depois da desistência ("awarded 0-0 loss") ficam sem placar, com o vencedor na observação; jogo abandonado
sem placar dado fica de fora. A liga nunca teve mata-mata (o da página é da copa). Jogos: da RSSSF até 2008, do ogol de
2009 em diante (2011 e 2012 só pelo ogol); o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol
discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do
ogol é a do dia seguinte ou põe um clube em dois jogos no dia; os autores e o público da RSSSF entram também nos jogos
do ogol (mesmo placar). Correções com prova em `coleta/uzb-1/explicacoes.py`. Classificação: a tabela final da RSSSF,
com o campeão em cima; em 2018, a dos dois grupos da segunda fase. Pontos por vitória tirados da tabela (2 até 1994, 3
de 1995 em diante). Rebaixado: o marcado na tabela da RSSSF. Artilheiro: a soma dos gols com autor quando ao menos 95%
dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (em 1992, 1994 e 1995 com os jogos dados sem gols, como
a RSSSF conta; em 2018, a da primeira fase); a tabela da RSSSF contra a da Wikipédia; os placares do ogol contra os da
RSSSF e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** {sem_jogos}. **Jogos que faltam:** 1997 (as rodadas 1 a 7, 63 jogos e mais 1), 1996 (3), 1999
(1), 2000 (10) e 2001 (11), que nenhuma fonte acessível tem.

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
