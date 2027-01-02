"""Escreve o relatório da coleta (docs/coleta/gum-1.md) a partir do pacote e de data/coleta/gum-1/conferencia_detalhe.json.

Uso: python coleta/gum-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "gum-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "gum-1.md"

CABECALHO = """# Campeonato Guamês (1ª divisão) — coleta de dados

Gerado por `python coleta/gum-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/gum-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a 1ª divisão de Guam (Guam Soccer League,
Budweiser Guam Men's Soccer League, G-League; a Håya Division desde 2025), de 1990 a 2026, a lista oficial inteira da
RSSSF (`guamchamp.html`, "Number of (Overall) Championships (34; since 1990)", atualizada em 09/11/2026), a mesma da
Wikipédia: 34 edições com campeão e 2019/20 sem campeão (abandonada pela covid, com a tabela do abandono); uma edição
por ano. Títulos: {titulos}.

Decisões do Guilherme (23/12/2026): (1) as seleções de base (U-19, U-18, U-17, U-16, U-15, a Manhoben Lalåhi e a U16
National Academy) entram cada uma como clube à parte, com o nome da época; a Guam U-18 fica com o título de 2004; os
jogos "hors concours" da Fall de 2005 entram só com placar e fora da tabela; (2) de 2002 a 2006 entram os jogos com
placar e os W.O. com placar dado; as tabelas da RSSSF vão em tabelas_publicadas; o "quem ganhou, sem placar" ("bt",
"lt", "drw", "w/o") ia na observação da edição e, desde 02/01/2027 (código comum (a) da revisão), entra como jogo sem
gols, com o código vit_m/vit_v/emp ou wo_m/wo_v; (3) de 1998 a 2006 a Spring League e a Fall League ficam na mesma
edição, como fases, com a final geral de 2000 como fase à parte (a de 1998 e a de 1999 não têm o placar: o campeão e o
vice na edição); (4) 2017/18 com o NAPA Rovers campeão pelo playoff e a Isla de Ladrones (1ª da fase regular) na
observação; (5) o torneio de pré-temporada de 2022/23 fica fora; (6) a Fall Classic de 2010/11 e a GFA Cup ficam fora.

O que há em cada período: só o campeão de 1990 a 1997; o campeão e o vice em 1998 e 1999; de 2000 a 2006 a Spring e a
Fall com o que houver (poucos jogos em 2000 e 2001; de 2002 a 2006 dezenas por ano, muitos sem placar; tabelas
parciais ou "presumidas"); de 2007 em diante todos os jogos (turno único, ou turnos repetidos; em fases em 2017/18, 2024
e 2025). Autores dos gols só nas finais de 2017/18 e de 2024.

**Fora do pacote:** 2020/21 e 2021/22 (não houve); a 2026/27 (em andamento); a 2ª divisão (Division Two e Three, a
First Division de 2003 e 2004, a Amateur Soccer League de 2019/20 e 2022/23, a Lagu Division); a GFA Cup; a Fall
Classic de 2010/11; o torneio de pré-temporada de 2022/23; o Marianas Club Championship.

**Fontes:** RSSSF (`data/coleta/gum-1/rsssf/`, pasta `tablesg/`: a lista de campeões e as 25 páginas de temporada de
2000 a 2026); a temporada de cada página vem do rótulo da lista ("Guam 2003/04" é a liga de 2003; "Guam 2009/10" é a
`guam2010.html`; ver `ler_rsssf.ARQUIVO`); ogol (competição "liga-guam", id 630: jogos de 2008/09 a 2014/15, de 2017/18
a 2018/19 e de 2022/23 a 2026, com os rótulos do seletor deslocados: o jogo vai para a edição pelas datas;
`fontes.OGOL_EDICOES`; `data/coleta/gum-1/ogol/` e `data/cache/ogol-gum-1/`); Wikipédia em inglês (o artigo da liga,
com a lista de campeões e os artilheiros desde 2006; os artigos das temporadas, com a tabela, de 2006, 2007 e de 2007/08
a 2019/20, e a matriz de resultados de 2016/17; os artigos dos clubes em `data/coleta/gum-1/wikipedia/clubes/`).

**Clubes:** {n_cl}, todos de Guam (país novo: GUM). Nome sem o patrocínio quando a fonte o separa; com o país quando o
nome já existe em outro país ("Rovers FC (Guam)", "Islanders FC (Guam)", "Tigers FC (Guam)", "Navy (Guam)", "Pumas
(Guam)"). Identidade pela regra D-29 a (motivos no `coleta/gum-1/clubes_gum.py`): Guam Shipyard = Continental
Micronesia G-Force = Coors Light Silver Bullets = Staywell Zoom = Shipyard Haya (9 títulos, como a RSSSF conta); Tumon
Soccer Club = Tumon Taivon = CSX Tumon Club; University of Guam = UOG Tritons = Tumon FC University of Guam (2024);
Quality Distributors = Quality Distribution (o antigo "Wolverines I") = Quality Wolverines; Rovers FC = NAPA Rovers;
Strykers FC = Paintco Strykers = Benjamin Moore Strykers = Bank of Guam Strykers; Southern Cobras = Team No Ka Oi = NO
KA OI Guam SC; Crushers FC = Orange Crushers = Mobil Crushers = IT&E Crushers = Bank of Guam Crushers; Blue Dragons =
Coretech Blue Dragons = CoreTech; Toyota 4-Runners = AK 4-Runners = Masters (2002); Pumas (Guam) = IT&E Pumas;
Anderson Bombers = Anderson Soccer Club (1998) = Wild Bill's II (2008/09). À parte: os times B e reservas (Blue Dragons
B, Strykers B, Bobcat Rovers), o Haya United, o RII Wolverines, o Carpet Masters (sem prova de ser o Tumon Taivon), o
Beercelona (o "Strykers FC Beercelona" de 2024) e cada seleção de base.

**Regras:** placar oficial; o jogo dado ("awd") com o placar dado e o de campo na observação; a derrota por 0-3 dada
aos dois clubes (2017/18) sem placar, com `resultado_especial` "awd"; o resultado sem placar ("bt"/"lt" = `vit_m`/`vit_v`,
"drw" = `emp`; o W.O. sem placar dado, "w/o", "o/w", "[by forfeit]", "[X dns]" = `wo_m`/`wo_v`) entra com os gols vazios,
no fim da temporada (os ids de antes não mudam); os "-", "ppd", "abd" e os duvidosos "lt (or drw)" fora, na observação; os
jogos anulados da U16 National Academy (2025) fora, na observação; o jogo não jogado ("n/p") fora. Mando: o da lista da
RSSSF (os jogos são quase todos no mesmo campo, o da GFA em Dededo e Harmon; os turnos repetidos dão o mesmo par com o
mesmo mando, daí os avisos "mesmo mando repetido" da varredura). Classificação: a tabela final da RSSSF, com o campeão em
cima; nas edições em fases, o mata-mata e depois a tabela (de 2000 a 2006, a Fall League, depois os clubes que só
jogaram a Spring, sem os números); os eliminados na mesma rodada do mata-mata pela tabela da fase regular (uma tabela só;
em 2024 a tabela geral das três fases de grupos, com os números levados). O jogo da rodada de vários dias ("[Jun 7,8]",
"[Sep 15-17]", 2006) fica sem data, com "data entre 7 e 8/06 (a página dá só o intervalo)" (D-228). Pontos por vitória: 3 em todas as edições com tabela. Artilheiro: o publicado (a lista
"Topscorers" da RSSSF; a tabela "Top goalscorers" da Wikipédia, que cita a GFA).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições de 2007 em diante e nas fases
completas de 2004 e 2006); a tabela da RSSSF contra a da Wikipédia (igual em todas, menos 2016/17, que vem do
Soccerway); os placares da RSSSF contra os do ogol (iguais, menos jogos sem o placar lançado no ogol, "0-0", e 3 placares
explicados); a matriz de resultados da Wikipédia de 2016/17.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor; sem cartões (nenhuma fonte os tem).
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
        og = d["conf"].get("ogol")
        if og:
            linhas.append(f"- ogol: {og['jogos_ogol']} jogos; {og['iguais']} placares iguais, {og['diferentes']} diferentes, "
                          f"{og['mando_trocado']} com o mando trocado, {og['sem_par']} jogos da RSSSF sem par no ogol; "
                          f"{og['datas_diferentes']} datas diferentes.")
        if "Wikipédia" in d["conf"]:
            linhas.append(f"- Wikipédia: {d['conf']['Wikipédia']} linhas da tabela iguais às da RSSSF.")
        mz = d["conf"].get("matriz da Wikipédia")
        if mz:
            linhas.append(f"- Matriz de resultados da Wikipédia: {mz['iguais']} jogos iguais, {mz['diferentes']} diferentes.")
        if d["difs"]:
            linhas.append("- Diferenças: " + "; ".join(d["difs"]) + ".")
        if t in arts:
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']}" + (f" ({a['clube']})" if a["clube"] else "")
                                                       + f", {a['gols']}" for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
