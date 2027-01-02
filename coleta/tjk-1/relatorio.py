"""Escreve o relatório da coleta (docs/coleta/tjk-1.md) a partir do pacote e de data/coleta/tjk-1/conferencia_detalhe.json.

Uso: python coleta/tjk-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "tjk-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "tjk-1.md"

CABECALHO = """# Campeonato Tajique (Higher League / Ligai Olii, 1ª divisão) — coleta de dados

Gerado por `python coleta/tjk-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/tjk-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, as 35 edições da Higher
League desde a independência, da lista de campeões da RSSSF, `tajichamp.html`). Decisões do Guilherme: 1995 com o Pamir
Dushanbe campeão (1º da tabela, como a lista da RSSSF e a Wikipédia; a página da temporada marca o Sitora, 3º); 2022 e
2023 com a fase regular e os grupos do título e do rebaixamento na mesma edição (campeão = 1º do grupo do título), pelo
`parte2.py`; 2000 (o Umed fora de concurso no lugar do Saddam Sarband), 2009 e 2013 (os resultados do Spitamen e do
Pandzhsher anulados) pela tabela final da RSSSF, com os jogos anulados fora e nota. Campeão: a lista da RSSSF; o vice,
da tabela. Títulos: {titulos}.

**Fora do pacote:** o campeonato da RSS Tajique (1937 e de 1948 a 1991: uma liga regional, sem os clubes que jogavam as
divisões soviéticas), a copa, a supercopa, a copa da federação (FFT Cup), a copa da liga, a 2ª divisão (Liga Avval /
Pervaya Liga / Ligai Yakum) e a repescagem.

**Fontes:** RSSSF (`data/coleta/tjk-1/rsssf/`, pasta `tablest/`: uma página por temporada; de 1992 a 1996 só a tabela;
de 1997 a 2003 e em 2006 a tabela e parte dos jogos; 2004 e 2005 com os jogos todos, 2004 sem as datas; de 2007 em diante
os jogos com a data, menos 2011, só com a tabela; autores em parte de 2000, 2004, 2005, 2007 e 2008 e quase todos em
2022, 2025 e 2026); transfermarkt (súmulas de 2020, 2021, 2023 e 2024, com os gols e os cartões;
`data/coleta/tjk-1/transfermarkt/`); ogol (competição "liga-tajiquistao", jogos de 2011 em diante; `data/coleta/tjk-1/ogol/` e
`data/cache/ogol-tjk-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, em 2009, 2012 e de 2014 em
diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/tjk-1/wikipedia/`).

**Clubes:** {n_cl}, todos do Tajiquistão. Nome na grafia inglesa da Wikipédia, sem patrocinador, com a cidade quando o
nome sozinho é genérico ou já existe (Pakhtakor Proletarsk, Dinamo Dushanbe, CSKA Dushanbe, Zarafshon Panjakent).
Identidade pela regra D-29 a, pelos artigos dos clubes, pelas notas de troca de nome da RSSSF e pelas tabelas da
Wikipédia (motivos no `coleta/tjk-1/clubes_tjk.py`): Vakhsh Bokhtar = Stroitel = Nuri Vakhsh = Khatlon (2018 a 2023);
FK Khujand = Khodjent = Mekhnat Hojent; Ravshan Kulob = Ansol = Olimp-Ansol; Hosilot Farkhor = Khosilot Parkhar = SKA
Hatlon Farhor; Panjsher Balkh = SKA-Panjsher = Pyanjsher Kolkhozabad; Varzob = BDA; Parvoz = Aviator; Barkchi Hisor =
Energetik Dushanbe = Barki Tajik; CSKA Pamir Dushanbe = SKA Pamir = CSKA/SSKA/KMVA Pomir = KMVA; Hulbuk Vose = Khulbuk =
Ranjbar Vose (1993 a 1999); Istaravshan = Istravshan Ura-Tyube = FK Uroteppa (1992 a 2013); Saykhun Chkalovsk = Saikhun
Khodjent (1992, em Khujand), Parvoz (Chkalovsk em 2003) e Barkchi Hisor (Dushanbe até 2017), com a cidade de cada época
na observação. Refundações, outro clube (decisão do Guilherme de
24/12/2026, com a nota nos dois): Istaravshan (2017), que voltou depois da falência de 2013, e Hulbuk (2005), reativado
depois da dissolução de 1999. Separados: o Pamir Dushanbe de 1992 a 1995 (campeão em
1992 e 1995; dissolvido em 1996, e o CSKA Pamir foi recriado em 1997: refundação, outro clube; a Wikipédia dá os 2 títulos
ao CSKA Pamir; confirmado separado em 24/12/2026); o CSKA Dushanbe (SKA Dushanbe) ≠ CSKA Pamir; Daleron-Uroteppa ≠ Istaravshan; Lokomotiv
Dushanbe (1999, 2000) ≠ Lokomotiv-Pamir (2020); Dushanbe-83 ≠ Eskhata Khujand; Oriyono ≠ Dinamo Dushanbe.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; a derrota dada aos dois (1999, 2004 e 2012) fica sem
placar e conta derrota para os dois; os resultados sem placar da RSSSF ("bt.", "lt.", "drw"; 1998, 1999, 2004 e 2006)
entram com o vencedor (`vit_m`, `vit_v`) ou o empate (`emp`), sem os gols, e ficam no fim da temporada. Jogos: a RSSSF quando tem todos (fecha a tabela final); o ogol em 2011, a temporada
em que a RSSSF só tem a tabela. Correções com prova em `coleta/tjk-1/explicacoes.py`. Classificação: a tabela final da
RSSSF, com o campeão em cima; em 2022 e 2023, os grupos do título e do rebaixamento (com os pontos das duas fases). Pontos
por vitória tirados da tabela (2 até 1994, 3 desde 1995). Rebaixado: o marcado na tabela, conferido contra a temporada
seguinte e corrigido por prova (`explicacoes.REBAIXAMENTO`: 1995 Shukhrat sem a marca; 2009 Guardia e 2025 Hulbuk com ela; 1999
Lokomotiv e Vakhsh e 2008 CSKA Pamir com a marca, rebaixados no campo que ficaram pela saída de outros, D-319; as saídas
de 1998, 2003 e 2008 que não são queda no campo, com a nota). Artilheiro: a soma dos gols com autor quando ao menos 95% dos
gols têm autor e a temporada tem todos os jogos, só quando a lista da RSSSF ou a da Wikipédia confere (D-75); nas outras,
a lista quando duas fontes batem no nome e nos gols (RSSSF, Wikipédia en, Wikipédia ru; as duas Wikipédias contam como
duas, D-312; `explicacoes.ARTILHEIRO`). Grafias do mesmo jogador num nome só (`explicacoes.GRAFIA_AUTOR`: no mesmo clube e
temporada, e entre temporadas seguidas no mesmo clube, D-313, com a grafia do transfermarkt). Autores dos gols e cartões de 2020,
2021, 2023 e 2024 pelas súmulas do transfermarkt (`fontes.sumulas_tm`; as de 2017 a 2019 vêm sem os lances), casadas
pelo par e pelo placar.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor; cartões só de 2020, 2021, 2023 e 2024 (transfermarkt).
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
