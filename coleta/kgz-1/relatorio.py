"""Escreve o relatório da coleta (docs/coleta/kgz-1.md) a partir do pacote e de data/coleta/kgz-1/conferencia_detalhe.json.

Uso: python coleta/kgz-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "kgz-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "kgz-1.md"

CABECALHO = """# Campeonato Quirguiz (Top Liga / Premier League / Jogorku Liga, 1ª divisão) — coleta de dados

Gerado por `python coleta/kgz-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/kgz-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, as 35 edições da liga desde a
independência, da lista de campeões da RSSSF, `kyrgchamp.html`). Em fases, pelo `parte2.py`: 1995 (zonas A e B e segunda
fase), 1998 (zonas Norte e Sul e fase final), 2003 (zonas Norte e Sul e grupo final), 2006 (grupos A e B e fase final),
2009 (fase regular e grupo do título) e 2013 e 2014 (primeira fase e grupos do título e do rebaixamento, com os pontos
somados). Desempates do título numa fase própria: 1996, 2006, 2008 e 2009 (jogo de ouro) e 2005 (play-off). Campeão: a
lista da RSSSF; o vice, da tabela. Títulos: {titulos}.

**Fora do pacote:** o campeonato da RSS Quirguiz (1934 a 1991: um torneio regional, sem os clubes que jogavam as
divisões soviéticas), a copa, a supercopa, a 2ª divisão (First League / Uluttuk Liga) e a repescagem.

**Fontes:** RSSSF (`data/coleta/kgz-1/rsssf/`, pasta `tablesk/`: uma página por temporada; de 1992 a 1996 a tabela de
confrontos, sem datas; de 1997 em diante as rodadas, com a data de 1998 em diante quase sempre, e os autores de 1997 a
2009, em 2022 e em 2025 e 2026); ogol (competição "liga-quirguizistao", id 1528, jogos em 2010 a 2013 e de 2016 em diante;
`data/coleta/kgz-1/ogol/` e `data/cache/ogol-kgz-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, em
2009, 2011 e de 2013 a 2025, a matriz de resultados; os artigos dos clubes, em `data/coleta/kgz-1/wikipedia/`).

**Clubes:** {n_cl}, todos do Quirguistão. Nome na grafia inglesa da Wikipédia (Dordoi, Alay, Abdysh-Ata), com a cidade
quando o nome sozinho é genérico ou já existe em outro país (Neftchi Kochkor-Ata, Energetik Kara-Kul, Lokomotiv
Jalal-Abad). Identidade pela regra D-29 a, pelos artigos dos clubes ("Name history"), pelas notas de troca de nome da
RSSSF e pela contagem de títulos da RSSSF (motivos no `coleta/kgz-1/clubes_kgz.py`): Alga Bishkek = Alga-RIIF (1993, o
time principal, campeão) = Alga-PVO = SKA-PVO = SKA-Shoro = Shoro-SKA, de 1992 a 2005; refundações, outro clube (decisão
do Guilherme de 24/12/2026, com a nota nos dois): Alga (2010), recriado em 2010, e Ala-Too (2012), revivido como time B do
Dordoi, ≠ Ala-Too Naryn (1992); o Alga (1993) é o segundo time do Alga em 1993; Dordoi Bishkek = Dordoy
Naryn = Dordoy-Dinamo Naryn; Dinamo Bishkek = Dinamo-Oil = CAG-Dinamo-MVD = CAG-Dinamo = Erkin Farm = Dinamo-Polyot =
Dinamo MVD (2012); Alay Osh = Alai Osh (1992 a 1995) ≠ Dinamo-UVD Osh (Dinamo Osh, Dinamo-Alay) ≠ SKA-Alay Osh (Alai
Gulcha); Kyrgyzaltyn = KVT Khimik = KVT Dinamo = Bakay = Jayil Baatyr = Khimik = Kara-Balta; FC Jalal-Abad = Kokart =
Dinamo Jalal-Abad = Dinamo KPK = Kambar-Ata; Shakhtyor Kyzyl-Kiya = Semetey; separados: Metallurg Kadamjay ≠ Semetey,
OshMU ≠ Aldiyer Kurshab, Zhashtyk Osh ≠
Zhashtyk-Ak-Altyn, Lokomotiv Jalal-Abad ≠ FC Jalal-Abad.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; os W.O. da tabela de confrontos ("+:-") como 3-0, como
as tabelas contam (menos na primeira fase de 1995, em que a tabela não conta os gols: o jogo fica sem placar, com o
vencedor, `wo_m`/`wo_v`); a vitória dada sem gols ("awarded 0-0 win", 2007, 2008, 2024 e 2026; "w/o"/"o/w", "awarded a
0-0 loss", 2007) fica sem placar, `wo_m`/`wo_v` (RC5-668); o resultado sem placar ("bt", 1998) fica `vit_m`; a derrota
dada aos dois (1994, 2004) fica `awd` sem placar.
Jogos: a RSSSF, com o ogol completando o que falta (2018 e 2026, um jogo cada) e o mando do ogol onde a lista da RSSSF
repete o mando do par (5 jogos, em 2012, 2024 e 2026). Correções com prova em `coleta/kgz-1/explicacoes.py`. Classificação: a tabela final da
RSSSF, com o campeão em cima; nas temporadas em fases, a fase alcançada. Pontos por vitória tirados da tabela (2 até
1994, 3 desde 1995). Rebaixado: o marcado na tabela, conferido contra a temporada seguinte (quem caiu e ficou na 1ª
divisão fica com a marca e a nota, D-319). Artilheiro só com duas fontes que batem no nome e nos gols (D-75): a soma dos
gols com autor (ao menos 95% dos gols com autor) conferida com a Wikipédia ru ou o transfermarkt, ou as listas da RSSSF
e da Wikipédia ru, ou as Wikipédias en e ru (D-312). Grafias do mesmo autor no mesmo clube e temporada juntas (acento,
caixa, apóstrofo, hífen; o sobrenome sozinho com o nome do único com aquele sobrenome no clube).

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
