"""Escreve o relatório da coleta (docs/coleta/sgp-1.md) a partir do pacote e de data/coleta/sgp-1/conferencia_detalhe.json.

Uso: python coleta/sgp-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "sgp-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "sgp-1.md"

CABECALHO = """# Campeonato Singapuriano (1ª divisão) — coleta de dados

Gerado por `python coleta/sgp-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/sgp-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1975 a 2025/26, as 51 edições da
contagem "since 1975" da lista de campeões da RSSSF): a National Football League Division One (1975 a 1987, amadora), a
FAS Premier League (1988 a 1995, semiprofissional) e a S.League, hoje Singapore Premier League (1996 a 2025/26,
profissional). Campeão: a lista da RSSSF (`singchamp.html`), menos 1995: o Geylang International (2º da tabela), e não a
seleção de Singapura (as Singapore Lions, 1ª da tabela, que não podiam ser campeãs pelo regulamento), decisão do
Guilherme de 23/12/2026. Vice: a tabela; nos anos sem a tabela, a Wikipédia (1975 a 1981). Títulos: {titulos}.

**Fora do pacote:** a liga da FAS de 1904 a 1974 (a singhist.html; os clubes eram regimentos britânicos e associações
sem ligação com os de hoje), as copas (President Cup, FA Cup, Singapore Cup, League Cup, Pools Cup, Charity/Community
Shield), as divisões de baixo (NFL/SFL, Prime League, Island Wide League) e a 2026/27 (em andamento).

**O que há por período:** 1975, 1977, 1978, 1980, 1981, 1988 e 1990 só com o campeão (e o vice, quando há); 1979,
1982 a 1986, 1989, 1991, 1992 e 1994 com a tabela final da RSSSF (1994 também com os 18 jogos do Perth Kangaroos); 1976,
1993 e 1995 com a tabela final do fórum GIFFA, e 1987 com a tabela da primeira fase (GIFFA); de 1996 a 2025/26, a
tabela e todos os jogos, com a data e a rodada (2011 pelo ogol, porque a RSSSF só tem a tabela); 1996 em duas séries e
final; 2013 e 2014 com a segunda fase em dois grupos de pontos acumulados.

**Fontes:** RSSSF (`data/coleta/sgp-1/rsssf/`, pasta `tabless/`: uma página por temporada, de autores diferentes; os
autores dos gols de 1996 e de 2002 a 2009, cheios de 2002 a 2005 e em 2008); ogol (competição "liga-singapura", jogos
de 2008 em diante, `data/coleta/sgp-1/ogol/` e `data/cache/ogol-sgp-1/`); Wikipédia em inglês (os artigos da liga, das
temporadas de 1996 em diante, com a tabela e, em parte, a matriz de resultados, e os dos clubes, em
`data/coleta/sgp-1/wikipedia/`); fórum GIFFA (giffas.proboards.com, as tabelas que ele reconstrói com o Straits Times;
transcritas em `data/coleta/sgp-1/giffa/tabelas.json`, só as que fecham entram); transfermarkt (páginas de rodada,
`coleta/sgp-1/tm_rodadas.py`, `data/coleta/sgp-1/transfermarkt/`: os autores dos gols da temporada 2006 em diante, o
público, a conferência dos placares e das datas de 2011).

**Pendências de fonte de 26/12/2026:** tabelas de 1976, 1987 (primeira fase), 1993 e 1995 pelo GIFFA (fecham: vitórias
= derrotas, gols pró = contra, pontos certos, o campeão e o vice do pacote em cima); 1975, 1977, 1978, 1980, 1981, 1988
e 1990 ficam sem a tabela (o motivo de cada uma no `giffa/tabelas.json`: gols que não fecham, tabela não final, ou um
vice novo em 1988, que espera o Guilherme); 2005, Home United x Balestier Khalsa (31/05) 3-3 pelo transfermarkt, como as
tabelas da RSSSF e da Wikipédia (a lista da RSSSF dava 3-2); autores dos gols pelo transfermarkt nos jogos sem autores
(só quando os gols somam o placar, lado a lado), com o público onde faltava; 2011, as 198 datas do ogol conferidas com
o transfermarkt (todas iguais); identidade Lion City Sailors = Police SA, Tanjong Pagar United = Tiong Bahru CSC e
Balestier Khalsa = Balestier United confirmada pela lista de datas de fundação da RSSSF (`singfound.html`). Ficam: o
placar do Singapore Armed Forces x Tampines Rovers adiado de 2003 (o transfermarkt só tem a 1ª rodada de 2003 e o
NewspaperSG barra a leitura automática) e os cartões.

**D-228 (25/12/2026):** nenhum jogo com intervalo de datas. As páginas da RSSSF da liga dão um dia por cabeçalho
("Round 1 [Apr 11]", "[Jul 10]"); os cabeçalhos de vários dias ("[Jun 28,29]", "Quarterfinals [Aug 14-20]",
"[Oct 26,27]") são todos de copas (FA Cup, League Cup, Singapore Cup), fora do pacote; o ogol e o transfermarkt dão um
dia por jogo.

**Clubes:** {n_cl}. Nome sem o patrocinador, o último da 1ª divisão. Identidade pela regra D-29 a, pelos artigos dos
clubes e pela lista de campeões da RSSSF (motivos no `coleta/sgp-1/clubes_sgp.py`): Warriors = Singapore Armed Forces =
SAFSA; Geylang International = Geylang United; Lion City Sailors = Home United = Police = Police SA (a lista de campeões
da RSSSF conta o título de 1985 do Police SA à parte, mas a lista de datas de fundação dela e a Wikipédia ligam os dois;
confirmado em 26/12/2026); Tanjong Pagar United = Tiong Bahru United = Tiong Bahru CSC; Balestier
Khalsa = Balestier Central = Balestier United (a fusão de 2002/03 com o Clementi Khalsa ficou com a história do
Balestier); Hougang United = Sengkang Punggol = Sengkang Marine = Marine Castle United (o Paya Lebar Punggol, que se fundiu
a ele em 2006, é outro); Gombak United = Redhill Rangers; Jurong FC = Jurong Town; a seleção de 1995 (Singapore Lions) =
Singapore FA, o time da federação na liga da Malásia; separados: Sembawang Rangers (fusão de 1996) ≠ Gibraltar Crescent.
Os convidados de fora com o país deles: Albirex Niigata (S) JPN, Étoile FC FRA, Super Reds KOR, Sinchi, Liaoning
Guangyuan, Dalian Shide Siwu e Beijing Guoan Talent CHN, DPMM BRU, Harimau Muda A e B MAS, Perth Kangaroos e Darwin Cubs
AUS.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora;
jogos anulados (o DPMM em 2009 e em 2020) ficam de fora. 2003: o empate decidido nos pênaltis (2 pontos ao vencedor, 1
ao perdedor), com os pênaltis no jogo e o ponto a mais em `ajuste_pontos`. Correções com prova em
`coleta/sgp-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; 1996, o campeão e o vice
pela final e os outros pela soma das duas séries; 2013 e 2014, as tabelas finais dos dois grupos da segunda fase. Pontos
por vitória tirados da tabela (2 até 1980 e na FAS Premier League; 3 de 1981 a 1987 e desde 1996). Rebaixado: o
marcado na tabela. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor, de uma fonte só (os
nomes da RSSSF e do transfermarkt não se casam; de 2010 em diante, os do transfermarkt são os da Wikipédia onde ela os
dá).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol, os do transfermarkt e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor ({n_g_tm} do transfermarkt), {n_pub} jogos com público; sem cartões (o
transfermarkt só mostra os vermelhos; nenhuma fonte acessível tem os amarelos).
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
                            n_g_tm=sum(1 for g in gols if g["fonte"] == "transfermarkt"),
                            n_pub=sum(1 for p in part if p["publico"]),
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
