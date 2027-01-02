"""Escreve o relatório da coleta da liga da Síria (docs/coleta/syr-1.md) a partir do pacote e de data/coleta/syr-1/conferencia_detalhe.json.

Uso: python coleta/syr-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "syr-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "syr-1.md"

CABECALHO = """# Campeonato Sírio (1ª divisão) — coleta de dados

Gerado por `python coleta/syr-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/syr-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1966/67 a 2025/26, as 55 edições da
lista de campeões da RSSSF, `syrchamp.html`, "Number of Titles (55)"; os anos antigos com o que houver, sem tabela
inventada; 2026/27, em andamento, as copas e as divisões de baixo ficam de fora). Não houve liga em 1970/71, 1971/72,
1973/74, 1977/78 e 1980/81, nem em 2012/13 (depois da 2011/12 vêm as temporadas de ano civil 2013 e 2014). Campeão,
vice e 3º: a lista da RSSSF. **2010/11 fica sem campeão** (decisão do Guilherme de 23/12/2026, como a Wikipédia e a
federação, que cancelou o título em 11/08/2011): a tabela é a do abandono (15 rodadas), e a final Al-Shorta x Al-Jaish
de setembro (0-0 e 1-0) entra como fase à parte ("Final pela vaga na Copa da AFC"). A RSSSF dá esse título ao Al-Shorta
e conta 55; o pacote conta 54 (o Al-Shorta de Damasco fica com 2). Títulos: {titulos}.

O que há em cada período:
- só o campeão (e o vice e o 3º da lista): 1994/95;
- só a ordem final: 1968/69, 1972/73, 1974/75 e 1976/77 (os 3 primeiros e os outros participantes);
- só a tabela: 1967/68, 1969/70, 1975/76, 1978/79 (só a linha do Al-Jaish inteira e os pontos dos outros), 1984/85 (sem
  os gols), 1988/89, 1990/91 e 2025/26;
- jogos sem data, da tabela de confrontos: 1966/67, 1981/82 a 1983/84 e 1991/92 (sem os jogos em casa do Al-Foutoua,
  que a página não tem);
- jogos sem data, das rodadas: 1985/86 a 1987/88, 1989/90, 1992/93, 1993/94, 1995/96 e 1996/97 (só 49 dos 182);
- jogos com data (parte deles só com o intervalo dos dias da rodada até 2002/03) de 1997/98 a 2009/10 e de 2013 a
  2024/25; autores dos gols de 1998/99 a 2004/05; 2010/11 pela matriz de resultados da Wikipédia, sem data;
- em fases: 1979/80 (dois grupos só com as tabelas e o quadrangular final), 1995/96 (quadrangular final com os pontos
  acumulados), 2011/12 (só as tabelas das fases), 2013, 2014, 2014/15 e 2015/16 (dois grupos e a fase final; bônus de
  2014 em diante), 2024/25 (turno único e quadrangular com bônus); desempates em 2008/09 (título e 5º lugar) e 2014.

**Fora do pacote:** a Syrian Cup / FA Cup / Presidents' Cup, a Super Cup, a 2ª divisão, a repescagem
("Promotion/Relegation Playoff" de 1974/75), o playoff da Copa da AFC de 2022/23 e 2023/24, as ligas de cidade
(Damasco 1942, Aleppo 1966) e 2026/27; os 28 resultados do Al-Jaish em 1978/79 e os 12 do Al-Shorta no grupo A de
1979/80 ("Results Al-Jaish", "Results Al-Shorta"), que a página dá sem o mando.

**Fontes:** RSSSF (`data/coleta/syr-1/rsssf/`, pasta `tabless/`: as 55 páginas de temporada, de `syr67.html` a
`syr2026.html`, e as páginas das trocas de nome de 1970-72, `syr72.html`, e das datas de fundação, `syrfound.html`);
ogol (competição "liga-siria", id 484: jogos em 2008/09, 2009/10 e de 2016/17 a 2024/25, em `data/coleta/syr-1/ogol/` e
`data/cache/ogol-syr-1/`; 2018/19 só com 91 jogos); Wikipédia em inglês (o artigo da liga, os artigos das temporadas
de 2006/07 a 2025/26, com a tabela e, em 2010/11 e de 2017/18 a 2024/25, a matriz de resultados; os artigos dos clubes,
em `data/coleta/syr-1/wikipedia/clubes/`).

**Clubes:** {n_cl}, todos da Síria. Nome da RSSSF, sem "SC"/"Club"; o nome de hoje quando o clube mudou de nome (Homs
Al-Fidaa, ex-Al-Wathba e Al-Fidaa; Al-Ahli de Damasco, ex-Al-Majd e Al-Ahly; Homenetmen Aleppo, ex-Al-Yarmouk e
Al-Soori); com a cidade em português quando o nome já é de um clube de outro país (Al-Jaish de Damasco, Al-Shorta de
Damasco, Al-Wahda de Damasco, Al-Ittihad de Alepo, Al-Jazira de Hasaka, Al-Arabi de Sweida, Al-Sahel de Tartus) ou de
outro clube sírio (Al-Shorta de Alepo); Al-Nasr (Síria), sem a cidade conhecida. Identidade pela regra D-29 a (motivos
no `coleta/syr-1/clubes_syr.py`), pela página das trocas de nome da reforma de 1971/72 (`syr72.html`), pelas datas de
fundação da RSSSF e pelos artigos dos clubes: Al-Ittihad de Alepo = Al-Ahly (Aleppo); Al-Ahli de Damasco = Al-Ahly
(Damascus) = Al-Majd; Homs Al-Fidaa = Al-Fidaa = Al-Wathba; Al-Karama = Al-Wahda (Homs); Al-Wahda de Damasco =
Al-Qasioun; Al-Foutoua = Al-Ghazy; Al-Horriya = Al-Arabi (Aleppo); Homenetmen Aleppo = Al-Soori = Al-Yarmouk;
Al-Jazira de Hasaka = Al-Hasaka; Hottin = Al-Sahel (Latakia); Teshrin = Al-Jalaa = Al-Qadisiya (Latakia) (fusão com o
Al-Nahda em 1976, a história do Qadisiya); separados: Barada (1926, dissolvido) ≠ Barada (1992) (refundação), Al-Shorta
de Damasco ≠ Al-Shorta de Alepo (dissolvido em 2002), Umayya (Idlib) ≠ Al-Taliya (ex-Omayya de Hama), Al-Sahel de Tartus
≠ Hottin.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora;
jogos anulados (2001/02: os do Al-Jihad e do Teshrin; 2022/23: os do Al-Jazira; 1966/67, 1981/82, 1982/83: os de quem
desistiu, que a página já tira) ficam de fora, e quem foi excluído sai da tabela. Jogos: a RSSSF; o ogol só confere (os
placares de 2008/09 em que ele difere, a RSSSF fecha a tabela); a matriz da Wikipédia em 2010/11. O mando é o da lista
da RSSSF (de 1985/86 a 2003/04 a lista às vezes põe o mesmo clube na frente nos dois jogos do par; em 2013 e 2014 todos
os jogos foram em Damasco); onde a matriz da Wikipédia tem os dois jogos do par, o mando sai dela. Correções com prova
em `coleta/syr-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em
fases, a última fase e depois as outras (os números somam as tabelas das fases); em 1995/96 a tabela acumulada do
quadrangular final; em 2011/12 a ordem das fases (`parte2.ORDEM_FINAL`). Pontos por vitória tirados da tabela (2 até
1982/83, 4 com 2 por empate em 1978/79, 1983/84 e 1993/94, 3 nos outros). Rebaixado: o marcado na tabela. Artilheiro:
o publicado pela RSSSF (`explicacoes.ARTILHEIRO_RSSSF`, 11 temporadas) ou a soma dos gols com autor quando ao menos 95%
dos gols têm autor (2004/05).

**Regras comuns da Ásia (recado da revisão de 30/12/2026):** classificação das temporadas em fases (D-263, D-247,
D-268): a fase alcançada primeiro; entre os eliminados na mesma fase, pelos pontos dela, depois o saldo e os gols pró,
por jogo quando vêm de grupos de tamanhos diferentes (1979/80, 7 e 8 clubes; 2015/16, 9 e 10) e crus quando os grupos
têm o mesmo tamanho (2013, 2014, 2014/15); a posição no grupo não vem antes dos pontos. 2011/12 fica pela numeração da
página (`parte2.ORDEM_FINAL`). Datas: a rodada só com o intervalo dos dias (1996/97 a 1999/00) fica sem data, com "data
entre 13 e 14/02 (a página dá só o intervalo)" (D-228; nenhuma outra fonte tem esses anos); os 7 jogos da rodada 17 de
1998/99 ("[Feb 31-Mar 2]", um dia que não existe) ficam sem data, com "data entre 20/02 e 03/03" (as rodadas vizinhas;
SYR1-004); o jogo abandonado e completado depois do
minuto em que parou (2013, Musfat Baniyas x Umayya) é um jogo só, com a data do início e "suspenso em 11/03/2013 e
completado em 20/03/2013" (D-259); o "[remaining time or replay]" de 2008/09 (Al-Foutoua x Umayya) fica como estava (a
página não diz se foi completado ou jogado de novo).

**Recado da revisão de 02/01/2027 (SYR1-001 a 004, 008 e o código comum):** os excluídos de 2001/02 (Al-Jihad, Teshrin)
e o desistente de 2015/16 (Umayya), rebaixados pela RSSSF, entram no fim da classificação sem números e sem posição, com
a nota; os rebaixados de 1994/95 ficam sem posição (a liga tinha 12 clubes); 2011/12: Hottin, Al-Nawair e Teshrin com a
marca de rebaixado e a nota (D-319: ficaram pela desistência de outros); o artilheiro da RSSSF só onde a lista da
Wikipédia en confere os gols (D-75: ficam 1988/89, 1989/90, 1991/92, 1998/99, 1999/00 e 2000/01; saem 1987/88,
1990/91, 1995/96, 1996/97 e 2003/04, com as duas fontes na observação) e 2004/05 pela soma dos gols com autor e a
Wikipédia; as grafias do mesmo jogador no mesmo clube e temporada juntas (`importar.juntar_grafias_temporada` e
`explicacoes.GRAFIAS`); a ordem dos eliminados de grupos diferentes pela campanha toda (D-295; nenhuma posição muda); a
cidade de época do Al-Jazira (Damasco na RSSSF em 2009/10 e 2010/11). O Soccerway de 2013 e 2014 (guardado em
`data/coleta/syr-1/soccerway/`) confere os placares, mas não resolve o mando repetido (todos os jogos em Damasco).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e contra a matriz da Wikipédia.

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
