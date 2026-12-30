"""Escreve o relatório da coleta (docs/coleta/phi-1.md) a partir do pacote e de data/coleta/phi-1/conferencia_detalhe.json.

Uso: python coleta/phi-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "phi-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "phi-1.md"

CABECALHO = """# Campeonato Filipino (1ª divisão) — coleta de dados

Gerado por `python coleta/phi-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/phi-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a Philippines Football League, a PFL, de
2017 a 2025/26, as 8 edições da contagem "Number of Wins PFL (8; since 2017)" da lista de campeões da RSSSF): 2017,
2018, 2019, 2020, 2022/23, 2024, 2024/25 e 2025/26 (2021 não houve, pela covid). Campeão: a lista da RSSSF
(`philchamp.html`); vice: a final em 2017 e a tabela nas outras. Títulos: {titulos}.

**Fora do pacote:** a UFL (United Football League, 2009/10 a 2016, liga de Manila, que pode virar competição à
parte), a lista "nacional" antiga da RSSSF e da Wikipédia (1911 a 2014/15: torneios de Manila, seleções provinciais e
o PFF National Men's Club Championship, uma copa), a Philippine Premier League de 2019 (abandonada depois de dois jogos,
sem a sanção da federação), a Final Series de 2024/25 (outra competição: vale uma vaga na Shopee Cup, e o campeão sai
da fase regular), as copas (Copa Paulino Alcantara, UFL Cup, Aboitiz Football Cup) e a 2026/27 (em andamento).

**Decisões do escopo (do agente, aprovadas):** 2017, o campeão é o da Final Series (o Ceres-Negros, hoje United City),
que fica como fase da edição, com o Meralco Manila (hoje Loyola), 1º da fase regular, na observação; 2025/26, a Final
Series dos 6 primeiros e o grupo de classificação dos 5 últimos são a segunda fase (dois grupos com os pontos da
primeira); 2024/25 sem a Final Series (o campeão é o 1º da fase regular).

**O que há:** todas as 8 edições com a tabela final e todos os jogos da RSSSF, com a data e a rodada (de 2024/25 em
diante também o estádio); autores de gol e cartões de 2020 em diante pelas súmulas do transfermarkt (as de 2017 a 2019
vêm sem os lances; em 2017, só os 5 gols da final, da RSSSF).

**Fontes:** RSSSF (`data/coleta/phi-1/rsssf/`, pasta `tablesp/`: uma página por temporada, `phil2017.html` a
`phil2026.html`; a de 2022/23 é a `phil2022.html`, a de 2024/25 a `phil2025.html` e a de 2025/26 a `phil2026.html`);
ogol (competição "Liga Filipina", que junta a UFL e a PFL; edições "2023" = 2022/23 e "2026" = 2025/26; jogos de 2018,
2019, 2020, 2024, 2024/25, 2025/26 e só o mata-mata de 2017; a de 2022/23 vazia; `data/coleta/phi-1/ogol/` e
`data/cache/ogol-phi-1/`); Wikipédia em inglês (os artigos da liga, das temporadas, com a matriz de resultados e a
tabela, às vezes num modelo à parte, e dos clubes, em `data/coleta/phi-1/wikipedia/`). A ESPN não tem a liga.

**Clubes:** {n_cl}, todos novos no banco, com o país PHI (novo). Nome sem o patrocinador, o último usado na PFL
(motivos no `coleta/phi-1/clubes_phi.py`); "Loyola (Filipinas)", "Philippine Air Force" e "Philippine Army" porque
"Loyola", "Air Force" e "Army" já são de clubes de outros países no banco. Identidade pela regra D-29 a, pelos artigos
dos clubes e pelas notas da RSSSF: United City = Ceres-Negros (vendido em 2020 com a história; a RSSSF soma os 4
títulos); Kaya-Iloilo = Kaya FC Makati; Loyola (Filipinas) = Meralco Manila (o artigo "F.C. Meralco Manila" é o do
Loyola); Global Cebu = Global = Global Makati; Aguilas-UMak = Davao Aguilas; Mendiola 1991 = Valenzuela PB-Mendiola;
Maharlika = Maharlika Manila = Maharlika Taguig; Cebu FC = Dynamic Herb Cebu; separados: Azkals
Development Team (2020 e 2022/23, um clube da federação) e Philippine Youth National Team (2024/25, a seleção de base;
a Wikipédia: "similar to the previous Azkals Development Team"). A
cidade de cada época vai na observação do clube (`clubes.csv`).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2020: um empate dado, "awarded 0-0"); 2019: os 6 jogos
que o Global Cebu não jogou entram como dados 0-3, como a RSSSF presume e as tabelas da RSSSF e da Wikipédia contam;
2022/23: os 6 jogos do ADT dados no dia da saída dele ficam com a data marcada; o jogo abandonado de 2017 fica de fora e
o jogo de novo entra. Correções com prova em `coleta/phi-1/explicacoes.py` (só o texto da página: notas partidas em duas
linhas); 2024/25: o mando de 5 jogos pelo ogol e pela matriz da Wikipédia, que concordam contra a RSSSF
(`importar.mando_ogol_wiki`). Classificação: a tabela final da RSSSF, com o campeão em cima; 2017 pela Final Series e
pela fase regular; 2025/26 pelos dois grupos; 2022/23 com o ADT e o United City no fim, fora da classificação ("-." na
RSSSF). Pontos por vitória: 3. Sem rebaixamento (a PFL não tem divisão de baixo). Artilheiro: o 1º da tabela "Top
goalscorers" do artigo de cada temporada na Wikipédia, só quando uma segunda fonte confere (D-75): a RSSSF em 2024, a
soma dos gols com autor das súmulas do transfermarkt em 2020, 2022/23, 2024/25 e 2025/26; 2017, 2018 e 2019 ficam sem
(a Wikipédia é a única fonte).

**Regras comuns da Ásia (recado da revisão de 30/12/2026):** o jogo suspenso e terminado na mesma noite (2024/25,
Stallion Laguna x Kaya-Iloilo) leva a nota "suspenso em 10/11/2024 e completado em 10/11/2024" (D-259). Sem intervalo de
datas (D-228) nem dia com "?" (D-246) na PFL. A ordem de 2017 (final, 3º lugar, fase regular) e a de 2025/26 (grupo do
título e grupo de classificação, cada um pela tabela) já seguem a fase alcançada: não mudaram.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha nas 8 edições); a tabela da RSSSF contra a da
Wikipédia; os placares da RSSSF contra os do ogol, contra o calendário do transfermarkt (todas as temporadas) e contra
a matriz da Wikipédia.

**Resumo:** {n_j} jogos, {n_g} gols com autor.
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, clubes, conf, art = (ler(n) for n in ("edicoes", "partidas", "gols", "clubes", "conferencia", "artilheiros"))
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    tit = Counter(e["campeao"] for e in ed if e["campeao"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common())).strip(), "",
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
