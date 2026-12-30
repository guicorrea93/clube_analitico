"""Escreve o relatório da coleta (docs/coleta/prk-1.md) a partir do pacote e de data/coleta/prk-1/conferencia_detalhe.json.

Uso: python coleta/prk-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "prk-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "prk-1.md"

CABECALHO = """# Campeonato Norte-Coreano (1ª divisão) — coleta de dados

Gerado por `python coleta/prk-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/prk-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1985 a 2025/26). A base é a lista de
campeões da RSSSF (`nkorchamp.html`, de 1985 a 2023/24), com três edições que ela não tem: 2017 (a última Highest Class
Football League, de março a outubro de 2017), 2024/25 e 2025/26, pela Wikipédia e pelo ogol. A temporada é o ano civil
até 2017 e tem dois anos de 2017/18 em diante (dezembro a outubro). Títulos: {titulos}.

Decisões do Guilherme (23/12/2026):
1. 2020/21 sem edição: a RSSSF diz "apparently not contested" e chama a 2021/22 de "fourth edition"; a Wikipédia e o
   ogol dão um título ao Ryomyong (a fonte da Wikipédia fala do Mangyongdae Prize de 2022). O Ryomyong fica com 2
   títulos, não 3.
2. 2017 entra: April 25 campeão, Hwaebul vice (Wikipédia e ogol).
3. 1984 fica de fora: só a Wikipédia, citando um livro de Pyongyang de 2014, dá o título ao April 25 (com o Amnokgang
   vice); a lista da RSSSF e a da própria Wikipédia dizem "1960-1984 unknown", e o ogol começa em 1985.
4. 2007: Pyongyang City campeão, como a lista da RSSSF, a Wikipédia e o ogol; a página nkor07 da RSSSF diz "Champions:
   Amnokgang Sports Group" numa fase final de maio.
5. 2014: Hwaebul campeão (a liga, não o Mangyongdae Prize); 2019/20 sem campeão (abandonada pela covid-19), com a
   tabela do abandono.

O que há em cada período: só o campeão em 1985 a 1994, 1997 a 2001, 2003 a 2006, 2008, 2009 e 2025/26; só o pódio
(às vezes com os números do campeão) em 2002, 2010, 2014, 2015, 2016, 2017 e de 2021/22 a 2024/25; só a tabela em
1995 (completa) e 1996 (os três primeiros); em fases em 2007 (o mata-mata), 2011 (o quadrangular final) e 2012 (grupos
e mata-mata, pela Wikipédia); com os jogos em 2013 (38 de 45), 2017/18 (completa), 2018/19 (os 152 jogados) e 2019/20
(abandonada depois de 6 rodadas).

**Fora do pacote:** a era antiga da RSSSF (1947 a 1960: National Tournament, Kukki League, First Class League,
torneios curtos de times de ministérios e do Exército, às vezes dois ou três no mesmo ano); 1984; 2020/21; as copas
(Republic Championship, Hwaebul Cup, FA Cup) e os "Prizes" (Mangyongdae, Pochonbo Torch, Paektusan, Osandok), que
a RSSSF às vezes conta como partes do campeonato; 2026/27, em andamento.

**Fontes:** RSSSF (`data/coleta/prk-1/rsssf/`, pasta `tablesn/`: a lista de campeões, 24 páginas de temporada e a lista
de datas de fundação `nkorfound.html`; nenhuma página tem autores de gol); Wikipédia em inglês (artigo da liga, com a
lista de campeões e os artilheiros; artigos das temporadas: tabelas em 1995, 2011, 2012, 2013, 2014 e de 2017/18 a
2019/20, a matriz de resultados de 2017/18, caixas de jogo em 2007, 2012, 2013 e nos anos recentes; os artigos dos
clubes, em `data/coleta/prk-1/wikipedia/clubes/`); ogol (competição "campeonato-da-coreia-do-norte", id 3037: só os
campeões, nenhuma edição tem jogos; `data/coleta/prk-1/ogol/` e `data/cache/ogol-prk-1/`).

**Clubes:** {n_cl}, todos da Coreia do Norte (país novo no banco: PRK). Nome na romanização da RSSSF e da Wikipédia,
sem "Sports Club" e sem os sinais do McCune-Reischauer. Identidade pela regra D-29 a (motivos no
`coleta/prk-1/clubes_prk.py`): April 25 = Central Sports Training School SC (o time do Exército); Pyongyang City =
Pyongyang Club (1991) = Pyongyang Municipal = Pyongyang SC; Kyonggongopsong = Kyonggongop = Ministry of Light Industry;
Kigwancha = Locomotive (Sinuiju); Amnokgang = Amrokgang = Amrokkang; Chadongcha = Jadongcha (1995) = Chandongcha, o
campeão de 1989 (mesmo nome em coreano, 자동차, e mesma cidade, Chongjin; confirmado pela RSSSF da Copa da Ásia de 1989/90). Sobaeksu, Ryomyong e Jebi
(também militares) ficam separados do April 25.

**Regras:** placar da RSSSF; jogos sem placar ("-", "bt", "probably won") ficam de fora, contados na observação da
edição. Data: só quando a página dá um dia; os dois dias do fim de semana ("[Dec 2,3]") e os intervalos ("[Sep 1-16]")
ficam sem data, com "data entre ... (a página dá só o intervalo)" na observação (D-228); o dia com "?" ("[Mar 20?]") fica,
com "data incerta (a página: 20/03?)" (D-246; sem data se põe um clube com 2 jogos no mesmo dia). Em 2017/18 o mando dos jogos que a lista da RSSSF dá com o mesmo clube
em casa nos dois turnos e os 10 jogos que ela não tem saem da matriz de resultados da Wikipédia. Autores dos gols: as
caixas de jogo da Wikipédia (2012 e 2013), só quando estão todos (os incompletos ficam em `gols_texto`). Classificação:
a tabela da RSSSF, com o pódio da lista de campeões em cima; nas edições só com o pódio, o pódio sem números (menos o
campeão, quando a página os dá). Pontos por vitória tirados da tabela (3 em todas as que têm números). Artilheiros: o
artigo da liga na Wikipédia (de 2017/18 em diante; sem o número de gols em 2021/22 e 2024/25). Correções com prova em
`coleta/prk-1/explicacoes.py`.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
contra a matriz da Wikipédia (2017/18) e as caixas de jogo (2013); o campeão da lista contra o da Wikipédia e o do ogol.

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
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']} ({a['clube']})" + (f", {a['gols']}" if a["gols"] else "")
                                                       for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
