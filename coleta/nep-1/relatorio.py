"""Escreve o relatório da coleta (docs/coleta/nep-1.md) a partir do pacote e de data/coleta/nep-1/conferencia_detalhe.json.

Uso: python coleta/nep-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "nep-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "nep-1.md"

CABECALHO = """# Campeonato Nepalês (1ª divisão) — coleta de dados

Gerado por `python coleta/nep-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/nep-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a Martyr's Memorial A-Division League, a
liga de Kathmandu (a "Kathmandu league championship", a 1ª divisão de fato, como em Bangladesh e no Butão), de 1954/55
a 2023, as 45 edições da lista de campeões da RSSSF (`nepalchamp.html`, "Number of Titles (45)", atualizada em
04/07/2026); a Wikipédia também conta 45. Os anos "not held" não têm edição (1958-60, 1961/62, 1964-66, 1988, 1990-94,
1996, 1999, 2001, 2002, 2007/08, 2008/09, 2014-17, 2020/21, 2024-25). Títulos: {titulos}.

Decisões do Guilherme (23/12/2026): (1) 1974 com o New Road Team campeão (RSSSF); a Wikipédia dá o "1973–74" ao
Ranipokhari Corner Team (na observação); (2) 2023 com a tabela do campo (1-0 para o Three Star contra o Jawalakhel, em
10/06/2023; a tabela de 11/06/2023 da RSSSF), com a nota das duas decisões (o 3-0 dado ao Jawalakhel pela ANFA em
17/06/2025 e a revogação pelo Tribunal Superior de Patan em 25/02/2026); o campeão (Church Boys United) não muda; (3) a
National League (2011/12, 2015 e 2026) e a Nepal Super League (franquias) ficam fora.

O que há em cada período: só o campeão em 29 edições (de 1954/55 a 1980, de 1982 a 1984, de 1986 a 1995 e 1998); o
campeão e o vice com os pontos em 1981/82; a ordem dos 4 primeiros em 1985; só a tabela em 1997 (12 clubes) e em 2011
(18 clubes); tabela e todos os jogos em 2000, 2003, 2005/06, 2006/07, 2010, 2018/19, 2019/20, 2021/22 e 2023; em fases
(a primeira fase e a Super League dos primeiros, com os pontos levados) em 2004, 2012/13 e 2013/14. Autores dos gols
em 2000, 2003, 2004 e 2010.

**Fora do pacote:** os torneios de antes da liga (1934, 1947, o Ram Janaki de 1951); a National League (2011/12, 2015,
2026) e a Nepal Super League (2021, 2023, 2025); a B e a C Division; as copas (National League Cup, Tribhuvan Challenge
Shield, Khukuri Gold Cup, Budha Subba Gold Cup, Aaha Rara Gold Cup e outras); a 2026/27 (começou em 18/12/2026).

**Fontes:** RSSSF (`data/coleta/nep-1/rsssf/`, pasta `tablesn/`: a lista de campeões, as páginas de temporada que ela
liga e a lista de datas de fundação dos clubes, `nepalfound.html`); a temporada de cada página vem do rótulo da lista
("Nepal 2003/04" é a liga de 2003; "Nepal 1996/97" é a de 1997; ver `ler_rsssf.ARQUIVO`); ogol (competição
"liga-nepal", id 2036: jogos só de 2018/19 em diante, com os rótulos deslocados, "2017/18" = 2018/19; `fontes.OGOL_EDICAO`;
`data/coleta/nep-1/ogol/` e `data/cache/ogol-nep-1/`); Wikipédia em inglês (o artigo da liga, com a lista de campeões e
os artilheiros; os artigos das temporadas, com a tabela, de 2005/06, 2010, 2011, 2012/13, 2013/14, 2018/19, 2019/20,
2021/22 e 2023, e a matriz de resultados de 2021/22 e 2023; os artigos dos clubes em `data/coleta/nep-1/wikipedia/clubes/`).

**Clubes:** {n_cl}, todos do Nepal (país novo: NEP). Nome atual sem o patrocínio (Yeti, Iceberg, Mahindra, Nabil, NIB,
Samsung, Kathmandu Mall). Identidade pela regra D-29 a (motivos no `coleta/nep-1/clubes_nep.py`): Nepal Police Club =
Mahendra Police Club = "Police Force" (1955/56 e 1956/57; a confirmar: a RSSSF conta à parte, a Wikipédia junta, e o
clube fica com 5 títulos); Tribhuvan Army Club = Nepal Army Club = "Army XI" (1957/58; "founded as Army XI Club", lista
de fundação da RSSSF); Sankata Club = Sankata Boys (Sports) Club = Sankata Kathmandu Mall; APF FC = Nepal
Armed Police Force = Gyanendra APF Team; Himalayan Sherpa Club = Yeti Himalayan Sherpa; Madhyapur Youth Association =
Iceberg MYA; Bansbari Club = Mahindra Bansbari; FC Khumaltar = Khumaltar Youth Club; Naxal Yuwa Mandal = Naxal Youth
Alliance. À parte: o Annapurna Club (campeão de 1977 e 1982) do Ranipokhari; o Friends Union (1967/68) do Friends Club
(de 1972); o Brigade Boys Club do Boys Sports Club.

**Regras:** placar oficial; o jogo dado de 2023 com o placar de campo (decisão do Guilherme); o jogo interrompido e
completado depois (2010, Friends Club x New Road Team; 2023, dois jogos) entra uma vez, com o placar final, a data do
início e "suspenso em ... e completado em ..." (D-259); jogos abandonados e
jogados de novo ("abd") fora, na observação. Jogos: a RSSSF, com a data (em 2000 só o intervalo de cada rodada; os jogos
ficam sem a data, com "data entre ... (a página dá só o intervalo)", D-228). O mando: o da lista da RSSSF (a liga é jogada no Dasharath, e a lista às vezes põe o mesmo clube na
frente nos dois jogos do par). Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições em fases, a
Super League e depois os outros pela primeira fase. Pontos por vitória: 3 em todas as edições com a tabela (a de 1981/82
não diz). Artilheiro: o publicado (a lista "Topscorers" da RSSSF de 2000 a 2005/06; a lista de campeões da Wikipédia
depois), só com duas fontes que se conferem (D-75); em 2010 a soma dos autores da RSSSF (todos os gols) e a Wikipédia
confirmam o Santosh Saukhala com 20 e 19: fica o da soma (D-253, D-324); os empatados entram todos (2005/06, 2021/22). As grafias do mesmo
autor no mesmo clube e temporada ficam juntas (`explicacoes.NOME_JOGADOR`).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com jogos); a tabela da RSSSF
contra a da Wikipédia; os placares da RSSSF contra os do ogol (de 2018/19 em diante) e contra a matriz de resultados da
Wikipédia (2021/22 e 2023).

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
            linhas.append(f"- Matriz de resultados da Wikipédia: {mz['iguais']} jogos iguais, {mz['diferentes']} diferentes, "
                          f"{mz['casas que não batem']} par com as duas casas diferentes.")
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
