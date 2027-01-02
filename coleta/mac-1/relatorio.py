"""Escreve o relatório da coleta (docs/coleta/mac-1.md) a partir do pacote e de data/coleta/mac-1/conferencia_detalhe.json.

Uso: python coleta/mac-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "mac-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "mac-1.md"

CABECALHO = """# Campeonato Macaense (1ª divisão) — coleta de dados

Gerado por `python coleta/mac-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/mac-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1984/85 a 2026, os 41 títulos da lista de
campeões da RSSSF, `macaochamp.html`, "Number of Titles (41; since 1984/85)", mais 2020, não oficial). Decisões do
Guilherme: os 9 campeões soltos de antes de 1984 ficam fora; 2020 (a "Macau Cup - 1a Divisão", em turno único, na
covid-19) entra como edição não oficial (`oficial` = "não"), com o Benfica de Macau em 1º e os 45 jogos, sem contar como
título; as temporadas de ano único levam esse ano (2005, 2006, 2007, 2009 ... 2019; a lista escreve "2004/05" ... "2018/19"),
e ficam com dois anos só 1984/85 a 2003/04 e 2007/08; 1993/94 com o Negro Rubro campeão (a Wikipédia em português dá o Lam
Pak). Vice: o 2º da classificação (2003/04: a Wikipédia em português). Títulos: {titulos}.

**Fora do pacote:** os campeões de 1948/49 a 1972/73; a copa (Taça da Associação de Futebol de Macau), o Torneio de
Abertura, a 2ª, a 3ª e a 4ª divisão, o futsal e os juniores (todos na mesma página da RSSSF de cada ano); a 2027.

**O que há por período:** de 1984/85 a 1998/99, só o campeão (a RSSSF não tem a página do ano); 1999/00 com a tabela final
(as vitórias, os empates e as derrotas só do campeão) e um jogo; 2000/01 com a tabela e os 54 jogos jogados; 2001/02 com
a tabela final e 34 dos 56 jogos (16 só com o vencedor ou o empate, tirados da tabela); 2002/03 com a tabela depois da 11ª
rodada, o topo da tabela final e 13 jogos; 2003/04 com a tabela de 14/03/2004 (10 de 14 rodadas) e 21 jogos, sem a
classificação final; de 2005 a 2026, todos os jogos. 2024 e 2025 com a fase regular (turno único de 10) e a fase final em
dois grupos de 5 (o do título e o do rebaixamento, em turno e returno, com os pontos levados) na mesma edição.

**Fontes:** RSSSF (`data/coleta/mac-1/rsssf/`, pasta `tablesm/`, de Hans Schöggl: uma página por ano, de 1999/00 em diante,
com a liga e o resto do futebol de Macau; a liga é lida só no trecho dela, `coleta/mac-1/edicoes.py`; autores dos gols em
2007/08, 2009 e parte de 2005 e 2011); ogol (competição "liga-de-elite-macau", id 940, jogos de 2007/08 em diante;
`data/coleta/mac-1/ogol/` e `data/cache/ogol-mac-1/`); Wikipédia em inglês (o artigo "Liga de Elite", com a lista de
campeões; as temporadas de 2009 a 2022 e de 2024, com a tabela, a matriz de resultados em 2009 a 2011, 2019 a 2022 e
2024 e as caixas de jogo em 2014, 2015, 2016 e 2018, com os autores de 2014; os artigos dos clubes) e em português (a lista
de campeões com o vice), em `data/coleta/mac-1/wikipedia/`.

**Clubes:** {n_cl}, todos de Macau (país MAC, novo no banco). Nome sem o patrocinador; "de Macau" nos nomes portugueses que
já existem no banco (Benfica de Macau, Sporting de Macau, FC Porto de Macau). Identidade pela regra D-29 a, pelas notas da
RSSSF, pela lista de campeões e pelos artigos dos clubes (motivos no `coleta/mac-1/clubes_mac.py`): Must IPO = Chao Pak
Kei; Ka I = Windsor Arch Ka I = Tak Chun Ka I; Serviços de Alfândega = Polícia Marítima e Fiscal; Artilheiros = Pau Peng;
Polícia de Segurança Pública = Polícia; as seleções de base de Macau (sub-18 em 2006, sub-19 em 2007, sub-21 em 2007/08,
sub-23 de 2009 a 2011) e o MFA Development (2012 a 2019) num clube só, o MFA Development.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2007, o Keong Sai excluído; 2010, 2013 e 2025); os resultados só
com o vencedor ou o empate ("bt", "lt", "drw"; de 2001/02 a 2003/04 e os três de 2006 com "[*16] w/o goals", que quer
dizer "sem os gols", não W.O.) ficam sem placar, com resultado_especial vit_m, vit_v ou emp (código comum de 02/01/2027),
e a tabela os conta sem os gols; o jogo com só o intervalo ("[Dec 2,3]",
"[Feb 15-18]") fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228); o dia com "?" ("[Feb 8?]")
fica, com "data incerta (a página: 08/02?)" (D-246); o jogo sem a data exata ("[Dec]", "[dates?]") fica sem data, com o
texto na observação; o jogo completado depois do minuto em que parou (2014 e 2023) fica com a data do início e
"suspenso em ... e completado em ..." (D-259); a 9ª rodada de 2018 com as datas das caixas de jogo da Wikipédia (a
RSSSF erra o mês). Correções com prova em `coleta/mac-1/explicacoes.py`. As grafias do mesmo autor no mesmo clube e
temporada (acento, maiúscula, letra dobrada, variante da romanização) ficam juntas (`explicacoes.NOME_JOGADOR`).
Classificação: a tabela final da RSSSF; em 2024 e 2025, o grupo do título e depois o do rebaixamento; 2003/04 só com o
campeão e o vice; os rebaixados de 2002/03 sem posição; o rebaixado no campo que ficou pela desistência ou exclusão de
outro fica com a marca e a nota (D-319: 2007/08, 2013, 2017, 2024); o salvo pela ampliação fica sem (2005 Kuan Tai); os
pontos do Sporting em 2024 pela tabela da federação (12). 3 pontos por vitória. Artilheiro: só com duas fontes que se
conferem (D-75: a página da RSSSF e a Wikipédia en, 2001/02 e 2021).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (de cada fase e grupo); a tabela da RSSSF contra a da
Wikipédia; os placares da RSSSF contra os do ogol, da matriz (por mando) e das caixas de jogo da Wikipédia; a lista de
campeões contra as da Wikipédia em inglês e em português.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor, {n_c} cartões.
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, cart, clubes, conf, art = (ler(n) for n in ("edicoes", "partidas", "gols", "cartoes", "clubes",
                                                                 "conferencia", "artilheiros"))
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    por = Counter(p["temporada"] for p in part)
    sem = [e["temporada"] for e in ed if not por[e["temporada"]]]
    tit = Counter(e["campeao"] for e in ed if e["campeao"] and e.get("oficial") != "não")
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_c=len(cart),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)}" + (f" ({', '.join(sem)})" if sem else "")).strip(), "",
           "| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |", "|---|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        nao = " (não oficial)" if e.get("oficial") == "não" else ""
        out.append(f"| {t}{nao} | {e['num_clubes'] or '—'} | {cf[t]['jogos']} | {cf[t]['gols']} | {cf[t]['gols_com_autor']} | "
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
