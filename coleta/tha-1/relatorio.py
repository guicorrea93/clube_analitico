"""Escreve o relatório da coleta (docs/coleta/tha-1.md) a partir do pacote e de data/coleta/tha-1/conferencia_detalhe.json.

Uso: python coleta/tha-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "tha-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "tha-1.md"

CABECALHO = """# Campeonato Tailandês (1ª divisão) — coleta de dados

Gerado por `python coleta/tha-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/tha-1/pacote/`.

**Edições:** {n_ed}, de 1996/97 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026: só a liga): 1996/97 e 1997;
1998 a 2000; 2001/02 a 2004/05; 2006 a 2019; 2020/21 a 2025/26 (sem 2005). A temporada é a escrita: 1996/97 e 1997
terminam no mesmo ano. Campeão, vice e 3º: a lista da Wikipédia em inglês ("List of Thai football champions"). 2016
interrompida pela morte do rei (tabela do dia 13/10 como final). Títulos: {titulos}.

**Fora do pacote:** a Yai Cup / Kor Royal Cup (1916-1995, copa em mata-mata; pode entrar na fase das copas), as copas
(Thai FA Cup, League Cup, Queen's Cup, King's Trophy), a 2ª divisão (Division 1, Thai League 2), a Provincial League e
a repescagem.

**Fontes:** RSSSF (`data/coleta/tha-1/rsssf/`, pasta `tablest/` do site; o nome do arquivo não segue o ano, ver
`ARQUIVO` no `ler_rsssf.py`; 1997 sem página; jogos de 1996/97 (43 conhecidos), 1999 (primeiras rodadas), 2000 a 2010
e 2013 em diante; autores dos gols em poucos jogos); ogol (competição "liga-tailandesa", jogos de 2009 a 2025/26, menos
2016: `data/coleta/tha-1/ogol/` e `data/cache/ogol-tha-1/`); Wikipédia em inglês (campeões, artigos das 29 temporadas,
com a tabela final até 2016 e a matriz de resultados de 2007 a 2016 e de 2025/26, e os artigos dos clubes, em
`data/coleta/tha-1/wikipedia/`). A ESPN não tem a liga. Desde a revisão de 16/12/2026 (`docs/revisao/tha-1.md`):
transfermarkt (lista de artilheiros de 2013 a 2024/25, `data/cache/tm-tha-1/`) e as fontes que a revisão usou
(transfermarkt, Soccerway e Wikipédia th, citadas nas provas do `coleta/tha-1/explicacoes.py`). Desde as pendências de
fonte de 25/12/2026: transfermarkt, páginas de rodada ("spieltag", 415 páginas de 2013 a 2025/26; `tm_rodadas.py`,
`data/coleta/tha-1/transfermarkt/`): autores dos gols ({n_tm} gols, de {n_tm_j} jogos) e público; site oficial da Thai
League (API pública do thaileague.co.th, 2019 a 2025/26; `site_oficial.py`, `data/coleta/tha-1/thaileague/`): estádio
({n_est} jogos) e público; a federação (fat.or.th/web/tplAAAA.php, 1996 a 2007, pelo archive.org): tabela oficial e o
artilheiro de 1997; o Soccerway pelo feed completo da temporada (o jogo que faltava em 2001/02, conferências de 2011 e
2012; e, pela D-228, a data do replay de 2003/04, do cache da revisão); a lista de artilheiros por temporada da Wikipédia th (artigo "ไทยลีก": 1997, 2010 e 2011).

**Clubes:** {n_cl}. Nome atual (ou o último), sem patrocinador. Identidade pela regra D-29 a, pelos artigos dos clubes
(motivos no `coleta/tha-1/clubes_tha.py`): Buriram United = PEA; Samut Prakan City = Pattaya United = Coke-Bangpra;
Super Power Samut Prakan = Osotspa; Port = Port Authority; Navy = Royal Thai Navy; Police Tero = BEC Tero Sasana;
pela revisão de 16/12/2026 (decisões D-90 a D-93): Air Force United (Royal Thai Air Force / Air Force Central; nome trocado pelo Guilherme em 24/12) ≠ Uthai
Thani (vaga vendida em 2019; os títulos de 1997 e 1999 são do Air Force), BBCU = Sinthana, RBAC = Stock Exchange of
Thailand = Bangkok Metropolitan Administration = Rattana Bundit, Sisaket = Esan United (o "Sisaket United" do ogol de
2014-2017); separados: Krung Thai Bank ≠ BG Pathum United (vaga vendida) e Police United ≠ Police Tero (fusão).

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; jogo
abandonado sem placar dado e jogo anulado (Esan United, 2013) ficam de fora. Jogos: da RSSSF até 2008 e em 2016, do ogol
nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz
da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou
põe um clube em dois jogos no dia. Correções com prova em `coleta/tha-1/explicacoes.py`. Classificação: a tabela da
RSSSF (a da Wikipédia em 1997), com o campeão e o vice em cima; 1996/97 com os semifinalistas da fase final em 3º e 4º.
3 pontos por vitória em todas. Rebaixado: o marcado na tabela da RSSSF e os 13 que ela não marca (redução da liga em
1996/97 e 2001/02, repescagem; `REBAIXADOS`). Artilheiro: o da lista de campeões da Wikipédia en, nas temporadas em que
o transfermarkt, a Wikipédia th ou a federação dão o mesmo jogador com os mesmos gols (regra D-75); 2025/26, que a en
ainda não tem, pela soma dos gols do transfermarkt e pela th. Hora: a da Tailândia (o ogol dá a de Brasília; igual à do
site oficial em 1.669 de 1.678 jogos de 2019 a 2025/26). Autores dos gols do transfermarkt só nos jogos com o mesmo
placar e com os gols somando o placar; público do site oficial (2019 em diante) e do transfermarkt (2013 a 2018).
Data (regra D-228, 25/12/2026): jogo com intervalo de datas na página da RSSSF fica sem data, com "data entre X e Y (a
página dá só o intervalo)" na observação: {n_d228} jogos (1996/97, o bloco "23/25- 1-97"); com o dia exato de outra
fonte, fica o dia: o replay de 2003/04 ("[Mar 7-11?]") em 11/03/2004, pelo Soccerway.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
do ogol contra os da RSSSF e os que ficam contra a matriz da Wikipédia; os placares contra os do transfermarkt e do
site oficial.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor, {n_pub} jogos com público e {n_est} com estádio; sem cartões (o
transfermarkt só mostra os vermelhos nas páginas de rodada; os amarelos ficam na ficha de cada jogo).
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
    tm = [g for g in gols if g["fonte"] == "transfermarkt"]
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_tm=len(tm),
                            n_tm_j=len({g["partida_id"] for g in tm}), n_est=sum(1 for p in part if p["estadio"]),
                            n_pub=sum(1 for p in part if p["publico"]),
                            n_d228=sum(1 for p in part if p["observacao"].startswith("data entre ")),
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
