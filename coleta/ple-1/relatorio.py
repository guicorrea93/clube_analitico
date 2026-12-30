"""Escreve o relatório da coleta (docs/coleta/ple-1.md) a partir do pacote e de data/coleta/ple-1/conferencia_detalhe.json.

Uso: python coleta/ple-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "ple-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "ple-1.md"

CABECALHO = """# Campeonato Palestino (1ª divisão, liga da Cisjordânia) — coleta de dados

Gerado por `python coleta/ple-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/ple-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga da Cisjordânia, a West Bank
Premier League, que dá a vaga na AFC; de 1976/77 a 2023/24, as 26 temporadas da lista de campeões da RSSSF,
`paleschamp.html`, seção "West Bank League", de Hans Schöggl e Karel Stokkermans, atualizada em 12/10/2024). Campeão:
a lista; vice: o 2º da tabela. Títulos: {titulos}.

- **De 1976/77 a 1997 e em 2006/07 (10 edições):** só o que a página da temporada tem, sem número inventado: os 5
  primeiros com os pontos (1976/77), os 2 primeiros (1979), a ordem dos 12 (1981/82), os 3 primeiros (1984, 1985/86 e
  1986/87) ou só o campeão (1980, 1997 e 2006/07). Não houve liga de 1987/88 a 1996, de 1998 a 2004/05 nem em 2007/08.
- **2005/06:** as 7 rodadas que a RSSSF tem (22 clubes em turno único, em campo neutro) e a tabela parcial delas.
- **2008/09, 2009/10 e de 2012/13 a 2022/23:** todos os jogos e a tabela final; em 2008/09, 22 clubes em turno único e o
  desempate pelo 10º lugar (a vaga na nova 1ª divisão) em fase própria.
- **2010/11 e 2011/12:** só a tabela final (nenhuma fonte tem os jogos).
- **2023/24:** as 4 rodadas e a tabela na hora do abandono (a guerra de outubro de 2023).
- **Sem campeão** (decisões do Guilherme): 1986/87 (parou no começo da Intifada; os 3 primeiros da parada), 2005/06
  ("not known (possibly abandoned)"; o ogol e a Wikipédia dão o Markaz Tulkarm, sem fonte: fica na observação) e
  2023/24 (abandonada; o ogol põe um campeão que não houve).
- **Rótulos:** os da RSSSF (decisão do Guilherme): "1984" e "1985/86" (o ogol dá "1983/84" e "1984/85"), "2005/06" e
  "2006/07" (a lista de campeões escreve "2006" e "2007").
- **Divergências da Wikipédia** (o artigo "West Bank Premier League"): a lista dela não tem 1979 nem 1980, conta 1985 e
  1986 como dois títulos do Shabab Al-Khalil e acrescenta 1999 (Shabab Al-Khalil), 2000 (Wadi Al-Nes) e 2006 (Markaz
  Tulkarem), sem fonte. Vale a RSSSF em tudo (decisão do Guilherme): 1979 e 1980 entram, o segundo título de 1986 não
  entra (a RSSSF dá 1986/87 abandonada, com o Markaz Tulkarm na frente) e 1999 e 2000 não entram. A seção sem fonte do
  artigo dá ainda números para 1981/82 (24 clubes, 81 pontos do campeão), 1984, 1985/86 e 1997, que vão só na
  observação de cada edição.

**Fora do pacote:** a liga de Gaza (Gaza Strip League; pode virar competição à parte, com 19 edições e os jogos de 2012/13
a 2022/23 na RSSSF); o "Palestine Championship" nacional de 1996 a 2002; o campeonato do Mandato (APSF/PSF: 1938 e de
1944/45 a 1946/47); as copas (West Bank Cup, Yassir Arafat Cup, Super Cup, Palestine Cup, FA Cup); a 2ª divisão e as de
baixo; o "West Bank Club Championship" de 2007 (mata-mata); a temporada 2026/27, que recomeçou em setembro de 2026 depois
de três anos parada (2024/25 e 2025/26 não foram disputadas).

**Fontes:** RSSSF (`data/coleta/ple-1/rsssf/`, pasta `tablesp/`: a lista de campeões, a lista das datas de fundação
`palesfound.html` e as páginas que a lista liga, com a temporada pelo título: `pales2019.html` é a 2018/19, `pales06.html`
a 2005/06; a liga é o trecho da página entre o título dela e o da seção seguinte, `ler_rsssf.trecho`); ogol (competição
"liga-da-palestina", id 2999: a liga da Cisjordânia; jogos em 2014/15 e de 2017/18 a 2023/24, só para conferir;
`data/coleta/ple-1/ogol/` e `data/cache/ogol-ple-1/`); Wikipédia em inglês (o artigo da liga, os artigos das temporadas,
com a tabela de 2008/09 a 2021/22 e de 2023/24, sem matriz de resultados; os artigos dos clubes, em
`data/coleta/ple-1/wikipedia/clubes/`). Nenhuma fonte tem os autores dos gols nem os cartões.

**Clubes:** {n_cl}, todos com o país PLE (os de Jerusalém Oriental também). Nome do artigo da Wikipédia em inglês, com o
nome da cidade na grafia da RSSSF ("Al-Khalil", "Tulkarm"); sem artigo, o nome da RSSSF. Identidade pela regra D-29 a
(motivos no `coleta/ple-1/clubes_ple.py`):
- Shabab Al-Dhahiriya = Al-Thahriyeh (RSSSF, 2 títulos) = Shabab Al Thahrea (ogol) = Shabab Azthahiryya (1986/87);
- Taraji Wadi Al-Nes = Wadi Al-Neiss (RSSSF, ogol, 3 títulos) = Wadi Al-Nes;
- Markaz Shabab Al-Am'ari = Shabab Al-Am'ari (RSSSF, 2 títulos) = "Shabab al-Amaari" (1997);
- Markaz Balata = Markaz ash-Shabab al Ijtima'i [Balata] (1981/82) = "Shabab Balata";
- Markaz Tulkarm (o centro da juventude, 2 títulos) e Thaqafi Tulkarm (o clube cultural) são clubes diferentes;
  Shabab Al-Khalil (6 títulos) e Ahli Al-Khalil também; Hilal Al-Quds, Jabal Al-Mukaber e Silwan, os três de Jerusalém
  Oriental, também;
- Mosaset Al-Bireh = Al-Bireh (RSSSF, ogol) = Al-Bireh Institute e Shabab Al-Bireh (Wikipédia) = Mu'assassat al-Bireh
  (1981/82) = "Al-Bireh Group" (1976/77: o "Primeiro Grupo de Al-Bireh", de 1964, que a fusão de 1976 continua;
  decisão do Guilherme de 24/12/2026);
- Islami Bethlehem = Islamic Club of Bethlehem = "Al-Islam" (2005/06; a confirmar); Hittin Nablus = Majmoo'at Hittin
  (1984); Duwwara = Shabab Dura (Wikipédia); Al-Quwaat Al-Falistinia = Palestinian Forces;
- Silwan: o campeão de 1976/77 e o Silwan de hoje são o mesmo clube pela lista de campeões, embora a lista de fundação dê
  1992 (a confirmar); o "Shabab Azzaririya" de 1981/82 fica à parte (pode ser o Shabab Al-Dhahiriya; a confirmar).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado, também sobre o placar de campo do ogol (o ogol erra o
campeão de 2018/19 por isso); jogos anulados e abandonados sem o resultado mantido ficam fora, e o jogo de novo entra;
o resto de um jogo abandonado, jogado em outro dia, entra com o placar final, num jogo só, com a data do início e
"suspenso em ... e completado em ..." (D-259; 2018/19 e 2019/20); o dia com "?" fica, com "data incerta (a página:
30/10?)" (D-246; 2009/10). Jogos: a RSSSF; o ogol confere. Correções
com prova em `coleta/ple-1/explicacoes.py` (`CONSERTA_TEXTO`: as notas dos jogos dados que continuam na linha de baixo;
`OGOL_DIVERGE`: os placares em que o ogol diverge e fica a RSSSF; `TABELA_RSSSF`: as diferenças das tabelas da
Wikipédia). Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições antigas, os clubes que a página
dá, sem números (só os pontos de 1976/77). Pontos por vitória: 3 em todas as temporadas com tabela.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecham todas, inclusive as parciais de 2005/06 e
2023/24); a tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor (nenhuma fonte tem os autores); sem cartões.
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, clubes, conf = (ler(n) for n in ("edicoes", "partidas", "gols", "clubes", "conferencia"))
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    por = Counter(p["temporada"] for p in part)
    sem = [e["temporada"] for e in ed if not por[e["temporada"]]]
    tit = Counter(e["campeao"] for e in ed if e["campeao"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)} ({', '.join(sem)})").strip(), "",
           "| Temporada | Clubes | Jogos | Gols | Fonte dos jogos | Campeão | Vice |", "|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        out.append(f"| {t} | {e['num_clubes']} | {cf[t]['jogos']} | {cf[t]['gols']} | {det[t]['fonte_jogos']} | "
                   f"{e['campeao'] or '—'} | {e['vice'] or '—'} |")
    out += ["", "## Conferência e observações, edição a edição", ""]
    for e in ed:
        t = e["temporada"]
        d = det[t]
        linhas = [f"### {t}", "", f"- Formato: {d['formato']}.", f"- Jogos: {d['fonte_jogos']}."]
        linhas += [f"- {o.rstrip('.')}." for o in d["obs"]]
        for fonte, (ok, dif) in d["conf"].items():
            linhas.append(f"- {fonte}: {ok} iguais, {dif} diferentes.")
        if d["difs"]:
            linhas.append("- Diferenças: " + "; ".join(d["difs"]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
