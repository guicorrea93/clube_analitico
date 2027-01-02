"""Escreve o relatório da coleta (docs/coleta/pak-1.md) a partir do pacote e de data/coleta/pak-1/conferencia_detalhe.json.

Uso: python coleta/pak-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "pak-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "pak-1.md"

CABECALHO = """# Campeonato Paquistanês (1ª divisão) — coleta de dados

Gerado por `python coleta/pak-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/pak-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: as 62 edições numeradas da lista de campeões da
RSSSF, `pakichamp.html`, de Syed Akber Ali Wahidi e Malik Riaz Hai Naveed, atualizada em 19/11/2025), em duas partes no
mesmo pacote. Campeão e vice: a lista. Títulos: {titulos}.

- **Parte 1, a liga (edições 50 a 62), de 2004 a 2021/22:** National A Division Football League em 2004, Pakistan Premier
  League depois; pontos corridos. Tabela e jogos da RSSSF (2004 com 51 dos 240 jogos pela matriz de resultados da
  Wikipédia, 2 deles com o dia pelo Dawn; 2011 com a tabela da RSSSF e os 240 jogos do Soccerway, que a fecham). 2021/22 abandonada e anulada, sem campeão, com a tabela e os 71 jogos do abandono. Sem
  liga de 2015 a 2018 e de 2019 a 2021.
- **Parte 2, o National Football Championship (edições 1 a 49), de 1948 a 2003:** um torneio por ano em sede única, de
  seleções de província e de divisão e times de departamento. Com os jogos (as fichas dos artigos da Wikipédia, que a
  RSSSF confere quando tem a página): 1957, 1960, 1961/62, 1981 (semifinais e final), 1983 a 1985, 1991 (semifinais e
  final) e 1999 a 2003; com a página da RSSSF: 1975-2 (a final), 1994 (a fase de liga e a final), 1997-1 e 1997-2 (o
  mata-mata); em liga, só com a tabela: 1992/93 e 1993/94; as outras, só o campeão e o vice, com a final quando a lista
  dá o placar (1975-1, 1982 e 1995).
- **Decisões do Guilherme (23/12/2026):** as 4 edições que a PFF não reconhece (1989-1, 1992/93, 1993/94 e 1994, as da
  gestão de Hafiz Salman Butt) entram como oficiais, com a nota; 1975, 1989 e 1997 com duas edições no mesmo ano e os
  rótulos da RSSSF ("1975-1", "1975-2"); as seleções entram como clubes, com as cores juntas como na RSSSF; East
  Pakistan, Dacca e Chittagong com o país BAN; 1948 com o Sindh Red campeão (algumas fontes dão o Karachi Red); 2018/19
  com o KRL campeão oficial (a liga das duas federações), sem os jogos anulados do Ashraf Sugar; os rótulos da lista
  (2008, 2009, 2010, 2011, 2012/13...).

**Fora do pacote:** as copas (National Challenge Cup, PFF Cup, President's Cup), a 2ª divisão (PFF League, B-Division), as
ligas de cidade (Karachi, Lahore), os National Games, a Super Football League de 2007 (franquias), o campeonato regional
da North-West India (1937) e o anúncio de uma liga nova em 2026.

**Fontes:** RSSSF (`data/coleta/pak-1/rsssf/`, pasta `tablesp/`: a lista e as páginas das temporadas; a temporada pelo rótulo
da lista, não pelo título da página: `paki08.html` diz "2008/09" e é a liga de 2008, `paki98.html` é a 1997-2; a liga
lida só no trecho dela, `ler_rsssf.TRECHO`); Wikipédia em inglês (os artigos das 28 temporadas, com as fichas de jogo
do campeonato nacional e a tabela e a matriz de resultados da liga; os artigos dos clubes em
`data/coleta/pak-1/wikipedia/clubes/`); ogol (competição "liga-paquistao", id 703: só 2018/19 e 2021/22 têm o
calendário, e conferem os placares; as outras edições do ogol só têm o campeão, com os rótulos trocados); Soccerway
(`coleta/pak-1/soccerway.py`, `data/coleta/pak-1/soccerway/`: os 240 jogos de 2011, que a RSSSF não tem; fecham a tabela
da RSSSF clube a clube, e os 25 do KRL até 29/11 batem com a página da RSSSF da série invicta do KRL); Dawn (8/9/2004: o
dia de 2 jogos de 2004 da matriz da Wikipédia).

**Clubes:** {n_cl} ({n_ban} de Bangladesh). Nome atual, sem "FC", na grafia do artigo da Wikipédia; "Pakistan" na frente dos
times das Forças Armadas, das ferrovias e da polícia (Army, Navy, Air Force, Railways e Police já existem em outros
países); as seleções de divisão com "Division". Identidade pela regra D-29 a (motivos no `coleta/pak-1/clubes_pak.py`):
- as cores das seleções juntas como na RSSSF (Punjab Blue, Red e A = Punjab; Karachi Red, Yellow, Blue e White = Karachi;
  Railway White = Pakistan Railways); o segundo time da mesma seleção no mesmo ano é outro clube, "<seleção> B": o Sindh
  Blue de 1948 (decisão do Guilherme) e, pela mesma regra (do agente), as "Green" de 1997 a 2003 (Punjab B, Sindh B,
  Balochistan B, NWFP B), o East Pakistan Green de 1957, o Karachi Greens e o Punjab Reds de 1960, o Karachi Whites de
  1961/62 e o Karachi Greens de 1984;
- K-Electric = KESC; WAPDA = WAPDA Lahore; PIA = Pakistan Airlines; Afghan Chaman = Afghan Club = Afghan FC; Muslim FC =
  Muslim Club; Wohaib = Wohaib Club = Wohaib FC; Karachi Metropolitan Corporation = KMC = CDGK; Higher Education
  Commission = University Grants Commission; PMC Athletico = Punjab Medical College; Bahawalpur State = Bahawalpur
  Division;
- separados: o Baloch Nushki (de 2009 em diante) e o Baloch Quetta (2004 e 2014/15).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; a vitória dada sem o placar (2000, "awarded to HBL") com
`wo_v`, e o "bt" sem placar (2005) com `vit_m` (código comum (a), 02/01/2027); os jogos anulados (2018/19, o Ashraf Sugar) e o
abandonado de 2021/22 ficam fora. Na liga, os jogos são da RSSSF (2011: do Soccerway); o ogol e a matriz da Wikipédia conferem; o mando é o da
lista da RSSSF (no par com os dois jogos no mesmo mando, a matriz da Wikipédia decide quando bate com os placares e o ogol
não confirma a lista). No campeonato nacional, a fase sai do título da seção do artigo; no mata-mata com jogo de
desempate ("replay", 1957 a 1961/62), o confronto é do vencedor do último jogo. Correções com prova em
`coleta/pak-1/explicacoes.py` (`CONSERTA_TEXTO`, `CORRIGE_RSSSF`, `WIKI_CORRIGE`, `WIKI_FORA`, `FORA_RSSSF`,
`TABELA_RSSSF`). Classificação: na liga, a tabela final da RSSSF com o campeão em cima; no campeonato nacional, o campeão e
o vice da lista e depois a fase alcançada (D-02, D-263; entre os eliminados na mesma fase, os pontos da última fase de
grupos que todos jogaram, por jogo só com grupos de tamanhos diferentes, D-247, depois o saldo e os gols pró); nas edições
só com o campeão, os dois sem números. O dia com "?" da RSSSF ("[Jul 12?]", 2004) fica, com "data incerta (a página:
12/07?)" (D-246). Pontos por vitória tirados
da tabela (2 até 1994; 3 de 1999 em diante). Rebaixados: os que a tabela da RSSSF marca ("Relegated") e os de
`importar.REBAIXADOS` (2004: os 5 que caíram com a liga reduzida a 12; 2011: os 2 abaixo da linha de corte, com a
Wikipédia e a temporada seguinte); sem a marca, com a nota, quem foi readmitido ou teve o rebaixamento revogado
(`importar.NAO_REBAIXADOS`: 2004 Allied Bank e Panther Club, 2006/07 Habib Bank, 2009 PMC Athletico e Baloch Nushki).
Artilheiro: só com a lista final de duas fontes que se conferem, a RSSSF e a Wikipédia (D-75;
`explicacoes.ARTILHEIROS`: 2000, 2003, 2005, 2007/08, 2008, 2009, 2010 e 2012/13); a soma dos autores não serve (uma
fonte só, e o mesmo jogador com o nome inteiro numa ficha e só o sobrenome em outra).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (na liga) e contra a dos grupos (no campeonato nacional);
a tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra o ogol, a matriz da Wikipédia e as fichas.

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
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_ban=sum(1 for c in clubes if c["pais"] == "BAN"),
                            n_j=len(part), n_g=len(gols), titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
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
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']} ({a['clube']}), {a['gols']}" for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
