"""Escreve o relatório da coleta (docs/coleta/hkg-1.md) a partir do pacote e de data/coleta/hkg-1/conferencia_detalhe.json.

Uso: python coleta/hkg-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "hkg-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "hkg-1.md"

CABECALHO = """# Campeonato Honconguês (1ª divisão) — coleta de dados

Gerado por `python coleta/hkg-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/hkg-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1908/09 a 2025/26, as 115 edições da
lista de campeões da RSSSF e da Wikipédia: a First Division de 1908/09 a 2013/14 e a Premier League de 2014/15 em
diante; de 1942 a 1945 não houve campeonato). Campeão e vice: a lista da RSSSF (`hkchamp.html`; o vice de 1993/94 pela
tabela). Títulos: {titulos}.

Decisões do Guilherme (23/12/2026): os anos de antes da guerra (1908/09 a 1941/42) entram como oficiais, com a nota da
RSSSF ("the Hongkong FA only recognises trophy winners since its own reconstruction in 1945") na observação; o "South
China B", campeão de 1937/38, é um clube à parte do South China (os dois jogaram a mesma 1ª divisão), e a Wikipédia e o
clube contam o título para o South China (41); 1941/42 (sem terminar, sem dados) e 2021/22 (abandonada, com a tabela do
abandono) ficam sem campeão; 2019/20 com a tabela oficial (6 clubes, Kitchee campeão), sem os jogos anulados dos quatro
que desistiram.

O que há em cada período: só o campeão (e o vice, quando a lista tem) em 1910/11, 1911/12, 1913/14, 1915/16 a 1917/18,
1919/20, 1920/21, 1922/23, 1927/28, 1931/32, 1937/38 a 1939/40, 1945/46 e 1946/47; 1941/42 sem dados; só a tabela nos
outros anos até 1994/95 (1921/22 só com os dois primeiros e o desempate do título; 1926/27 pela tabela da Wikipédia;
1963/64 com os jogos da tabela de confrontos, sem data; os desempates do título de 1921/22, 1928/29 e 1933/34; alguns
resultados soltos); em fases de 1995/96 a 2000/01 (duas fases ou primeira fase e grupos do título e do rebaixamento com
a metade dos pontos, e a final) e em 2020/21 e 2025/26 (fase regular e grupos com os pontos acumulados); jogos de 1995/96
em diante.

**Fora do pacote:** a guerra (1942 a 1945), a Senior Challenge Shield, a Viceroy Cup, a FA Cup, a League Cup, a 2ª e a 3ª
divisões, o "Season Playoff" das vagas da Ásia (2013/14 e 2014/15), os jogos de exibição e 2026/27, em andamento.

**Fontes:** RSSSF (`data/coleta/hkg-1/rsssf/`, pasta `tablesh/`: as 98 páginas de temporada que a lista de campeões liga;
a tabela, as tabelas de confrontos de 1963/64 e de 1995/96 a 1999/2000 e as rodadas com as datas de 2000/01 em diante;
sem autores de gols na liga); ogol (competição "premier-league-hong-kong", id 535, jogos de 2008/09 em diante, menos
2010/11, `data/coleta/hkg-1/ogol/` e `data/cache/ogol-hkg-1/`); Wikipédia em inglês (a lista de campeões; os artigos das
temporadas: a tabela, a matriz de resultados de 2008/09 em diante e as caixas de jogo, "football box", com os autores dos
gols, o estádio e o público, de 2004/05 em diante, em parte; os artigos dos clubes, em `data/coleta/hkg-1/wikipedia/clubes/`).

**Clubes:** {n_cl}. Nome sem o patrocinador, com "(Hong Kong)" quando o nome é genérico ou já é de um clube de outro país
(Police, Army, Rangers, Royal Navy, Royal Air Force, Royal Engineers, Eastern, Citizen...). Antes da guerra cada
regimento e cada navio é um clube. Identidade pela regra D-29 a (motivos no `coleta/hkg-1/clubes_hkg.py`): Sun Hei =
Michelotti = Voicelink = Golden (o Michelotti confirmado na Wikipédia zh); Double Flower = Instant-Dict; Sea Bee = Ernest
Borel; Po Chai Pills = Lai Sun; Rangers (Hong Kong) = Buler/Bulova/Biu Chun Rangers (o clube de 1958); Fourway Rangers
(Fourway Athletics, 2008/09 a 2011/12) ≠ Rangers; Metro Gallery (Yokohama FC Hong Kong, YFCMD, Dreams Metro Gallery; a
compra da vaga do Fourway em 2012) ≠ Fourway Rangers; Hong Kong Pegasus = TSW/Sun Pegasus; Tai Po = Wofoo Tai Po;
Southern District = Royal/KC Southern; Resources Capital = Tai Chung; Dreams (Hong Kong) = Biu Chun Glory Sky ≠ Hong
Kong Sapling (2011/12); os três times chineses "Xiangxue Pharmaceutical" (2001/02, 2002/03 e 2003/04, 2004/05) são
clubes à parte. Os times de clubes da China continental levam o país CHN.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados ficam de fora (2009/10, 2013/14 e 2019/20,
os de quem foi excluído ou desistiu); jogo abandonado e jogado de novo: fica o novo. Jogos: a RSSSF; o ogol em 2011/12
(conferido com as caixas de jogo da Wikipédia); a matriz da Wikipédia em 2010/11, com a data e a rodada do
transfermarkt (e o Tuen Mun 0-3 Tai Po dele, que fecha a tabela da RSSSF). Correções com prova em
`coleta/hkg-1/explicacoes.py` (placares virados nas tabelas de confrontos de 1997/98 e 1999/2000 e na rodada 7 de
2000/01, que fecham as tabelas da RSSSF). Classificação: a tabela final da RSSSF, com o campeão e o vice da lista em
cima; nas temporadas em fases, a final e os grupos (parte2.py). Pontos por vitória tirados da tabela (2 até 1986/87, 3
de 1987/88 em diante; em 1987/88 e 1988/89 o empate decidido nos pênaltis valia 2 pontos ao vencedor, que ficam em
`ajuste_pontos`). Rebaixado: o marcado na página, conferido contra a temporada seguinte (quem caiu e ficou pela vaga de
outro clube fica com a marca e a nota, D-319; o salvo pela ampliação da liga fica sem a marca, com a nota). Artilheiro só
com duas fontes que batem no nome e nos gols (D-75): a soma dos gols com autor (ao menos 95% dos gols com autor)
conferida com a Wikipédia zh, ou as listas das Wikipédias en e zh (D-312). Grafias do mesmo autor no mesmo clube e
temporada juntas (acento, caixa, apóstrofo, hífen, a sobra "*" da página).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol, os da matriz da Wikipédia e os das caixas de jogo.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor (das caixas de jogo da Wikipédia); sem cartões.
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
