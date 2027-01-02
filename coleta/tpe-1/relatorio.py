"""Escreve o relatório da coleta (docs/coleta/tpe-1.md) a partir do pacote e de data/coleta/tpe-1/conferencia_detalhe.json.

Copiado de coleta/bhr-1/relatorio.py (23/12/2026); trocados o cabeçalho e os caminhos (tpe-1).

Uso: python coleta/tpe-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "tpe-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "tpe-1.md"

CABECALHO = """# Campeonato Taiwanês (1ª divisão de Taipé Chinesa) — coleta de dados

Gerado por `python coleta/tpe-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/tpe-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1983 a 2025/26, as 41 edições da lista
de campeões da RSSSF, `taiwanchamp.html`, "Number of Wins (41)", a mesma do artigo da Enterprise Football League e do da
TFPL na Wikipédia): National Football League (1983 a 2005), Fubon Enterprise Football League (2006 a 2008), Intercity
Football League (2009), City A-League (2010 a 2013), National Urban League (2014 e 2015/16) e Taiwan Football Premier
League (2017 em diante). Campeão, vice, 3º e 4º: a lista da RSSSF. Títulos: {titulos}.

Decisões do Guilherme (23/12/2026): 1994 com o Taipower campeão, como a lista (a tabela da RSSSF, com o Ta Tung em 1º e
depois desclassificado, fica só em `tabelas_publicadas`); a 1ª temporada da TFPL se chama "2017" (a "2016/17" da RSSSF;
o classificatório de 2016 fica fora); o 1967/68 (Wah Kiu Yat Po) e a Intercity de 2007 e 2008 (paralela à Enterprise)
ficam fora; os times que eram a seleção sub-23 (China Steel em 2006, Fubon Financial em 2007 e 2008) ficam como clubes
com o nome da época, com a nota.

O que há em cada período: só os quatro primeiros em 1984, 1998, 1999, 2001/02, 2002/03 e 2004; os quatro primeiros e a
lista dos outros participantes, sem números, em 1983, 1986 a 1993, 1995 e 1996; só a tabela em 1985, 1994, 1997 e
2000/01; todos os jogos de 2005 a 2025/26, com 2010 (primeira fase e fase final com os números da primeira), 2014 (duas
fases e a tabela somada), 2015/16 (torneio de outono e de primavera e a tabela somada) e 2017 (fase regular, final e 3º
lugar de ida e volta) em fases.

**Fora do pacote:** o 1967/68; a Intercity Football League de 2007 e 2008; os classificatórios (2009, 2014, 2015/16,
2016/17); a repescagem ("Promotion/Relegation Playoff", "Qualification Playoff"); a 2ª divisão ("Division B", "Taiwan B
League"); as copas (FA Cup, Chung Cheng Cup); 2026/27, em andamento.

**Fontes:** RSSSF (`data/coleta/tpe-1/rsssf/`, pasta `tablest/`: as 28 páginas que a lista de campeões liga; o trecho da
liga de cada página em `ler_rsssf.TRECHO`); ogol (competição "liga-taipe", id 745, jogos de 2009, de 2011 a 2014 e de 2017
em diante; a edição pelas datas dos jogos, porque o rótulo do seletor erra nas antigas; `data/coleta/tpe-1/ogol/` e
`data/cache/ogol-tpe-1/`); Wikipédia em inglês (artigos das temporadas: tabelas, matrizes de resultados e, de 2005 a 2007,
as caixas de jogo com os autores dos gols, os cartões e o estádio; os artigos dos clubes, em
`data/coleta/tpe-1/wikipedia/clubes/`).

**Clubes:** {n_cl}, todos de Taipé Chinesa. Nome sem o patrocinador (Tatung, Taipower, Tainan City, Hang Yuan, AC Taipei,
Taichung Rock), nenhum repetido em outro país. Identidade pela regra D-29 a (motivos no `coleta/tpe-1/clubes_tpe.py`):
Tatung = Ta Tung = Taiwan Shihu / Leopard Cat (2022 a 2024/25); Taipower = Taiwan Power Company; Flying Camel = Fei To;
National Sports Training Center = Lu Kuang (Army) = Fubon Financial (2006) = Chateau Kenting (2007) = NSTC; National
Taiwan University of Sport = Taiwan PEC (o college provincial de educação física de Taichung) = Molten Tso I = Chia Cheng
Hsin = Kaohsiung Yaoti (o campeão de 2009) = Hasus TSU = TSU = Taichung City (2013) = Taiwan University; Tainan City =
Taipei PEC = Hun Sing = Tainan County (2009) = Taipei PEC asics / Hung H = Taiwan Steel (a cidade de cada época na
observação: Taipei, o condado de Tainan em 2008 e 2009, Tainan de 2012 em diante); Ming Chuan University = Bros (2008) =
Taipei County Hanchuang (2009); Hang Yuan = Air Source Development / Utilities = Fujen University; Taipei Red Lions = FC
Taicheng; Taipei Elite = Taipei Flight Skywalkers = Taipei Tianlong (outro clube: assumiu a licença dos Red Lions em
2021); separados: Jing-feng (1989 a 1993), Taipei County (2010), Taichung City (2015/16), China Steel e Fubon Financial
(a seleção sub-23). Decisões do Guilherme de 24/12/2026 (Tainan City, Jing-feng, Hanchuang).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2008, 2018, 2020); o jogo abandonado fica de fora e o
jogo de novo entra (2025/26), ou entra o resultado do jogo terminado em outro dia (2020). Jogos: a RSSSF (as rodadas, com
a data e, em 2006 a 2008, o estádio). O mando é a ordem da lista da RSSSF: nas temporadas antigas os jogos eram em sede
fixa por rodada e a lista põe às vezes o mesmo clube na frente nos dois jogos do par (2005: três jogos com o mando da
caixa da Wikipédia). Correções com prova em `coleta/tpe-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o
campeão em cima; nas temporadas em fases, a regra de cada uma (`parte2.py`). Pontos por vitória tirados da tabela (2 em
1985 e 1994, 3 de 1997 em diante). Rebaixado: o marcado na tabela ou na lista de participantes, conferido contra a
temporada seguinte; quem perdeu a repescagem entra por prova (`explicacoes.REBAIXAMENTO`: 2017 Ming Chuan, 2018 Royal
Blues, 2021 Taipei Elite; 1993 Maritime College e 1994 Ming Chuan com a nota da divergência com a Wikipédia). Autores
dos gols: os das caixas de jogo da Wikipédia de 2005 a 2007, nos jogos em que os gols dos dois lados estão todos lá (os
nomes que o artigo dá só em caracteres chineses, em 2005, romanizados em Wade-Giles, com os caracteres na observação do
jogo: `explicacoes.ROMANIZA`), e, de 2020 em diante,
os das súmulas do transfermarkt, com os cartões (`fontes.sumulas_tm`; casadas pelo par e pelo placar; as súmulas de 2017
a 2019 vêm sem os lances); artilheiro só quando ao menos 95% dos gols têm autor e uma segunda fonte confere (D-75;
`explicacoes.ARTILHEIRO_CONFERE`: de 2020 a 2024 a tabela "Golden Boot" do artigo da liga na Wikipédia; em 2022, em
que ela dá 20, a tabela do artigo da temporada dá os 19 da soma, D-324). De 2017 em diante, o calendário do transfermarkt confere os placares e o mando
(`fontes.transfermarkt`).

**Regras comuns da Ásia (recado da revisão de 30/12/2026):** o jogo abandonado e completado depois (2020, Tainan City x
Ming Chuan University) é um jogo só, com a data do início e "suspenso em 14/06/2020 e completado em 29/07/2020" (D-259).
Sem intervalo de datas (D-228) nem dia com "?" (D-246) na liga. A ordem das temporadas em fases (a tabela somada da
página em 2014 e 2015/16; a fase final e a primeira fase em 2010; final, 3º lugar e fase regular em 2017) já segue a
fase alcançada: não mudou.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (em todas as temporadas com jogos, sem diferença); a
tabela da RSSSF contra a da Wikipédia; o top-4 da lista contra a tabela; os placares da RSSSF contra os do ogol, os da
matriz de resultados da Wikipédia e os das caixas de jogo.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor, {n_c} cartões.
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, clubes, conf, art, cart = (ler(n) for n in ("edicoes", "partidas", "gols", "clubes", "conferencia",
                                                               "artilheiros", "cartoes"))
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    por = Counter(p["temporada"] for p in part)
    sem = [e["temporada"] for e in ed if not por[e["temporada"]]]
    tit = Counter(e["campeao"] for e in ed if e["campeao"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_c=len(cart),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)} ({', '.join(sem)})").strip(), "",
           "| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |", "|---|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        out.append(f"| {t} | {e['num_clubes'] or '—'} | {cf[t]['jogos']} | {cf[t]['gols']} | {cf[t]['gols_com_autor']} | "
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
