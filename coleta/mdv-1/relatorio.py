"""Escreve o relatório da coleta (docs/coleta/mdv-1.md) a partir do pacote e de data/coleta/mdv-1/conferencia_detalhe.json.

Uso: python coleta/mdv-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "mdv-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "mdv-1.md"

CABECALHO = """# Campeonato Maldívio (1ª divisão) — coleta de dados

Gerado por `python coleta/mdv-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/mdv-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga, de 2000 a 2025/26, as 24 edições
da lista de campeões da RSSSF e da Wikipédia): a Dhivehi League (2000 a 2014) e a Dhivehi Premier League (2015 a
2025/26). 2024 e 2025 sem campeonato (a briga entre a FAM e os clubes). Campeão: a lista da RSSSF (`maledchamp.html`).
De 2000 a 2008 a liga era a fase classificatória do playoff nacional (o "National Championship", depois President's Cup):
decisão do Guilherme, o campeão da edição é o da liga, com o vencedor do playoff nacional na observação. Vice: o 2º da
classificação. Títulos: {titulos}.

**Fora do pacote:** o National Championship (1946 a 2005) e a President's Cup (2006 em diante), que entram depois com as
copas; a Malé League e os torneios dos atóis (as classificatórias da Dhivehi League de 2001 a 2008 e de 2017 e 2018); a
repescagem ("Promotion/Relegation Playoff"); a 2ª divisão; a 2026/27 (em andamento).

**O que há por período:** 2000 com os 22 jogos conhecidos e a tabela da RSSSF montada com eles (dados incompletos,
decisão do Guilherme); de 2001 a 2025/26, todos os jogos com a data e a tabela final. Em duas fases (decisão do
Guilherme): 2002 a 2008 (a "Second Stage" entre os 6 primeiros, com os números da primeira fase) e 2011 a 2014 e 2019/20
(a "Fase do título", o "Championship Playoff" dos 6 primeiros, com os pontos levados). 2025/26 com os jogos do ogol (a
RSSSF só tem a tabela de confrontos).

**Fontes:** RSSSF (`data/coleta/mdv-1/rsssf/`, pasta `tablesm/`: uma página por ano, com a liga e o resto do futebol do
país; os autores dos gols de 2001 a 2004 e de 2007 a 2009); ogol (competição "liga-das-maldivas", jogos de 2017 em
diante, `data/coleta/mdv-1/ogol/` e `data/cache/ogol-mdv-1/`); Wikipédia em inglês (o artigo da liga; as temporadas de
2007 em diante, com a tabela, a matriz por turno e, de 2015 a 2019/20, em 2023 e em 2025/26, as caixas de jogo, com os
autores e os cartões; os artigos dos clubes, em `data/coleta/mdv-1/wikipedia/`).

**Clubes:** {n_cl}. Nome sem o patrocinador, por extenso quando o curto já existe (Victory Sports Club, Club Valencia, Club
Eagles, Club Green Streets); os times de ilha da Minivan Championship com o código do atol (AA. Maalhos). Identidade pela
regra D-29 a, pelos artigos dos clubes, pelas notas da RSSSF e pela tabela histórica do artigo da liga (motivos no
`coleta/mdv-1/clubes_mdv.py`): VB Addu FC = VB Sports = IFC (Island FC) = New Lagoons (o Club Lagoons, campeão de 1989,
é outro clube); Thoddoo FC = Kalhaidhoo ZJ ("renamed", a confirmar: outra ilha); Foakaidhoo FC = Foakaidhoo EJ/ZJ = Sh.
Foakaidhoo; Maziya = Maaziya SRC; TC Sports Club = Trust and Care; Mahibadhoo ZJ (2004, 2006) ≠ Mahibadhoo SC (2014, 2015,
refundado em 2010); United Victory ≠ Victory Sports Club; o New Radiant de 2025/26 é o mesmo de 1979.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (os W.O. do Victory Sports Club em 2019/20, os dos que
desistiram em 2023, o Green Streets em 2025/26). Todos os jogos no Estádio Nacional, em Malé: o mandante é só a
designação, e há pares com o mesmo mandante nos dois jogos (as matrizes da Wikipédia são por turno e a tabela de
confrontos da RSSSF de 2025/26 põe o 2º jogo na casa trocada: a conferência com elas é pelo par de clubes). Correções
com prova em `coleta/mdv-1/explicacoes.py`. Classificação: a tabela final da RSSSF; nas de duas fases, a da segunda (que
soma as duas) e, depois, os outros pela da primeira. 3 pontos por vitória. Artilheiro: a soma dos gols com autor quando
ao menos 95% dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (de cada fase); a tabela da RSSSF contra a da Wikipédia;
os placares da RSSSF contra os do ogol, da matriz e das caixas de jogo da Wikipédia.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor, {n_c} cartões (das caixas de jogo da Wikipédia).
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, cart, clubes, conf, art = (ler(n) for n in ("edicoes", "partidas", "gols", "cartoes", "clubes",
                                                                 "conferencia", "artilheiros"))
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    por = Counter(p["temporada"] for p in part)
    sem = [e["temporada"] for e in ed if not por[e["temporada"]]]
    tit = Counter(e["campeao"] for e in ed if e["campeao"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_c=len(cart),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)}" + (f" ({', '.join(sem)})" if sem else "")).strip(), "",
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
        for fonte, (ok, dif) in d["conf"].items():
            linhas.append(f"- {fonte}: {ok} iguais, {dif} diferentes.")
        if d["difs"]:
            linhas.append("- Diferenças: " + "; ".join(d["difs"]) + ".")
        if t in arts:
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']} ({a['clube']}), {a['gols']}" for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
