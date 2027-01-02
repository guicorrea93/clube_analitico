"""Escreve o relatório da coleta (docs/coleta/ind-1.md) a partir do pacote e de data/coleta/ind-1/conferencia_detalhe.json.
Cópia adaptada do coleta/idn-1/relatorio.py.

Uso: python coleta/ind-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "ind-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "ind-1.md"

CABECALHO = """# Campeonato Indiano (1ª divisão) — coleta de dados

Gerado por `python coleta/ind-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/ind-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A):
- a NFL (National Football League), de 1996/97 a 2006/07 (11);
- a I-League, de 2007/08 a 2021/22 (15; é a 2ª divisão desde 2022/23);
- a ISL (Indian Super League), de 2014 a 2025/26 (12). A de 2014, 2015 e 2016 é edição não oficial (`oficial` = "não",
  sem contar título, como o jpn-1 2026): liga de exibição de ano civil, por franquias, sem acesso e descenso e sem o
  reconhecimento da AFC.

De 2017/18 a 2021/22 as duas ligas dividiram o 1º nível: cada uma é uma edição da temporada, com o nome da liga no
rótulo ("2017/18 I-League" e "2017/18 ISL"), como a LPF e a APEA de 1913 a 1916 no `bra-sp-1`.

**Campeão** (`coleta/ind-1/campeoes.py`): a lista da RSSSF (`indiachamp.html`), com as decisões do Guilherme de 23/12/2026:
- na ISL, de 2014 a 2022/23, o vencedor do playoff (2022/23 = ATK Mohun Bagan; o Mumbai City, do Shield, na observação);
- 2023/24 e 2024/25, o vencedor do League Winners Shield (o 1º da fase de liga), pela regra da AIFF. Em 2023/24 é o
  Mohun Bagan; a RSSSF dá o Mumbai City, que venceu o playoff;
- 2025/26, o 1º da tabela (não houve playoff);
- I-League 2019/20: o Mohun Bagan, declarado campeão pela AIFF depois da parada pela covid.

Vice: o derrotado da final nas edições de playoff; nas outras, o 2º da classificação.

Títulos (sem as não oficiais): {titulos}.

**Fora do pacote:** antes de 1996/97 (não havia liga nacional); a I-League de 2022/23 em diante (2ª divisão); as copas
(Federation Cup, Super Cup, Durand, IFA Shield); o Santosh Trophy (seleções estaduais); as ligas estaduais; a ISL e a
I-League de 2026/27 (em andamento).

**Fontes:**
- RSSSF (`data/coleta/ind-1/rsssf/`, pasta `tablesi/`): uma página por temporada, com a NFL/I-League (âncora `nfl1`;
  em 2020/21 e 2021/22 `nflreg`, `nflch`/`champ` e `nflrel`/`releg`) e a ISL (`circreg` e `circpo`). Têm a tabela e os
  jogos com a data. Os autores vêm de 1997/98 a 2008/09, com o local de 2006/07 em diante. 2010/11, 2011/12 e a ISL de
  2025/26 só têm a tabela.
- ogol: as competições "i-league" (id 643) e "liga-indiana" (id 2732), em `data/coleta/ind-1/ogol/` e
  `data/cache/ogol-ind-1/`. São a base de 2010/11, 2011/12 e 2025/26 e conferem as outras edições.
- Wikipédia em inglês: os artigos das temporadas, com as tabelas e, na maioria, a matriz de resultados; os artigos dos
  clubes (`wikipedia/clubes/`); a lista de campeões.

**Clubes:** {n_cl}, todos da Índia. A identidade segue a regra D-29 a; os motivos estão no `coleta/ind-1/clubes_ind.py`:
- fusão (D-29 a 4, decisão do Guilherme): Mohun Bagan = Mohun Bagan AC = ATK Mohun Bagan = Mohun Bagan Super Giant;
- clube à parte: o ATK (Atlético de Kolkata, 2014-2020), encerrado em 2020, com os 3 títulos dele;
- troca de nome ou de dono (o mesmo clube): East Bengal (Quess, SC e Emami East Bengal); Punjab FC = Minerva Punjab;
  United SC = Chirag United = Prayag United; Viva Kerala = Chirag Kerala; JCT = JCT Mills; Mahindra United = Mahindra &
  Mahindra;
- mudança de cidade (D-29 a 1, o mesmo clube, com o nome e a cidade de época na observação das linhas): Odisha FC =
  Delhi Dynamos (Nova Délhi, 2014 a 2018/19); Sporting Club Delhi = Hyderabad FC (Hyderabad, 2019/20 a 2024/25); Indian
  Arrows = AIFF XI = Pailan Arrows;
- outro clube: FC Pune City ≠ Hyderabad FC; Pune FC ≠ FC Pune City; Mumbai FC ≠ Mumbai City; Chennai City FC ≠
  Chennaiyin FC;
- o Mohammedan leva a cidade ("Mohammedan de Calcutá"), porque o de Daca (Bangladesh) é outro clube.

**Regras:**
- Placar oficial. O jogo dado (`awd`) fica com o placar dado. O abandonado com derrota aos dois (Salgaocar x Air India,
  1996/97) fica sem placar, com `awd` e a derrota contada aos dois.
- Pênaltis e prorrogação do playoff pelo colchete da RSSSF ("[aet, 2-4 pen]", na ordem mandante-visitante).
- Classificação: a tabela final da RSSSF.
  - Nas edições de playoff, é a da fase de liga, com o campeão e o vice em cima.
  - NFL 1996/97 e 1998/99: a última fase em cima e os eliminados abaixo; os números somam as fases.
  - I-League 2020/21 e 2021/22: o grupo do título e o do rebaixamento, com os pontos acumulados, como a RSSSF.
- Pontos: 3 por vitória.
- Rebaixado: o marcado na tabela, conferido contra a temporada seguinte; o rebaixamento revogado pela AIFF (Aizawl
  2015/16, Churchill Brothers 2017/18, NEROCA 2020/21) fica sem a marca, com a nota (D-319).
- Artilheiro só com duas fontes (D-75): o que a RSSSF publica (`explicacoes.ARTILHEIRO_RSSSF`, e a lista de artilheiros
  da RSSSF, indiatops); nas outras edições, a soma dos gols com autor quando ao menos 95% dos gols têm autor; as duas
  conferidas com a caixa da temporada na Wikipédia en (`explicacoes.ARTILHEIRO_CONFERE`).
- Grafias do mesmo autor no mesmo clube e temporada juntas (acento, caixa, espaço, apóstrofo, hífen).
- Correções com prova: `coleta/ind-1/explicacoes.py`.

**Conferência:**
- a tabela calculada dos jogos contra a da RSSSF, fase a fase e grupo a grupo;
- a tabela da RSSSF contra a da Wikipédia;
- os placares da RSSSF contra os do ogol;
- os placares que ficam contra a matriz de resultados da Wikipédia.

**Resumo:** {n_j} jogos, {n_g} gols com autor. Sem cartões: nenhuma fonte acessível os tem.
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, clubes, conf, art = (ler(n) for n in ("edicoes", "partidas", "gols", "clubes", "conferencia", "artilheiros"))
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    tit = Counter(e["campeao"] for e in ed if e["campeao"] and e.get("oficial") != "não")
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common())).strip(), "",
           "| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |", "|---|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        camp = e["campeao"] or "—"
        if e.get("oficial") == "não":
            camp += " (não oficial)"
        out.append(f"| {t} | {e['num_clubes']} | {cf[t]['jogos']} | {cf[t]['gols']} | {cf[t]['gols_com_autor']} | "
                   f"{det[t]['fonte_jogos']} | {camp} | {e['vice'] or '—'} |")
    out += ["", "## Conferência e observações, edição a edição", ""]
    arts = {}
    for a in art:
        arts.setdefault(a["temporada"], []).append(a)
    for e in ed:
        t = e["temporada"]
        d = det[t]
        c = cf[t]
        linhas = [f"### {t}", "", f"- Formato: {d['formato']}.", f"- Jogos: {d['fonte_jogos']} ({c['jogos']} de "
                                                                   f"{c['jogos_esperados'] or '?'} esperados)."]
        linhas += [f"- {o.rstrip('.')}." for o in d["obs"]]
        if c["tabelas_conferidas"] and c["tabelas_conferidas"] != "0":
            linhas.append(f"- Tabelas da RSSSF x jogos: {c['tabelas_conferidas']} conferida(s), {c['tabelas_divergentes']} "
                          "com diferença.")
        for fonte, v in d["conf"].items():
            if fonte == "tabelas da Wikipédia":
                linhas.append(f"- Tabelas da RSSSF x Wikipédia: {v[0]} tabela(s) conferida(s), {v[1]} linha(s) diferente(s).")
            elif fonte == "ogol":
                linhas.append(f"- RSSSF x ogol: {v[0]} placares iguais, {v[1]} diferentes (o ogol tem {v[2]} jogos).")
            else:
                linhas.append(f"- Matriz de resultados da Wikipédia: {v[0]} placares iguais, {v[1]} diferentes.")
        if d["difs"]:
            linhas.append("- Diferenças: " + "; ".join(d["difs"]) + ".")
        if t in arts:
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']} ({a['clube']}), {a['gols']}" for a in arts[t]) +
                          f" ({arts[t][0]['fonte']}).")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
