"""Escreve o relatório da coleta (docs/coleta/nmi-1.md) a partir do pacote e de data/coleta/nmi-1/conferencia_detalhe.json.

Uso: python coleta/nmi-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "nmi-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "nmi-1.md"

CABECALHO = """# Campeonato Norte-Marianense (1ª divisão das Ilhas Marianas do Norte) — coleta de dados

Gerado por `python coleta/nmi-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/nmi-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões da RSSSF inteira
(`nmarianaschamp.html`, de Hans Schöggl, atualizada em 3/12/2026), de 2006/07 a 2026, um torneio por edição, como o
Apertura e o Clausura do Belize: até 2011 um por ano; de 2012 a 2025 dois, Spring e Fall (2013/14 é o Fall longo de
2013; não houve 2014 Spring); 2026 um só. São os 31 títulos e 2018 Fall (tufão Yutu) e 2020 Spring (covid-19),
abandonados, sem campeão, com a tabela do abandono. Títulos: {titulos}.

Decisões do Guilherme (23/12/2026): (1) os nomes "2012 Spring", "2012 Fall"; os de torneio único com o ano ("2009",
"2026"); os que cruzam o ano "2006/07" e "2013/14"; (2) 2021 Fall: o campeão é o "CNMI U-18" da RSSSF (o Teen Ayuyu, que
ganhou a final nos pênaltis), com o All Blue da Wikipédia na observação; (3) as seleções de base como clubes, com o nome
da época: o Teen Ayuyu = CNMI U-18 (um clube, como a RSSSF conta); o All Blue à parte; (4) o Eleven Tiger = Matansa FC,
um clube só (o nome de 2021 a 2023); o Matansa da divisão B de 2022 e 2023 é o time B (fora); (5) o código do país é NMI
(o da AFC; as Marianas não são membro da FIFA), na AFC. Os playoffs são fases da edição. Ficam fora 2005 (cancelado),
2015 Fall e 2020 Fall (não disputados), a divisão B (Division B, Division 2, MSL 2), as copas (Marcos Alonso Cup,
President's Cup, Saipan Cup, Han Nam Market Cup, Yearend Tournament, Plate Championship, a Cup/Fall League de 2011), o
"Inter-Group Play" de 2012, os jogos com a divisão 2 de 2013/14, o Marianas Club Championship (contra o campeão de Guam)
e o futebol feminino.

**O que há:** a liga é pequena (4 a 8 clubes, quase todos com o nome do patrocinador) e as fontes são irregulares. Jogos
com data em quase todas as edições, mas muitas só com parte deles (formato "jogos incompletos"): resultados só com o
vencedor ("bt", "lt", "drw"), W.O. e jogos sem resultado. 2013 Spring e 2016 Spring sem jogos (só a tabela). Tabela final
completa em 21 edições; nas outras, a última que houver ou só o topo. Autores dos gols em 2012 Fall (quase todos os jogos)
e em algumas finais. De 2021 em diante vale a "skunk rule": a vitória conta por no máximo 5 gols (o placar que conta fica
no jogo e o de campo na observação).

**Fontes:** RSSSF (`data/coleta/nmi-1/rsssf/`, pasta `tablesn/`: a lista de campeões e as 22 páginas de temporada,
`nmarianas05` a `nmarianas2013` e `nmi2014` a `nmi2026`; o trecho de cada edição em `ler_rsssf.TRECHO`); Wikipédia em
inglês (o artigo "Marianas Soccer League 1", os artigos de temporada de 2006/07 a 2010, 2012, 2019, 2024 e 2025, com
tabela e às vezes matriz de resultados, e os artigos dos clubes em `data/coleta/nmi-1/wikipedia/clubes/`); ogol
(competição "liga-das-ilhas-marianas-setentrionais", id 2957: 17 edições anuais, todas só com o campeão, sem jogos; o
campeão em `data/coleta/nmi-1/ogol/campeoes.json`, as páginas em `data/cache/ogol-nmi-1/`).

**Clubes:** {n_cl}, todos de Saipan (país NMI). Identidade pela regra D-29 a (motivos no `coleta/nmi-1/clubes_nmi.py`):
Inter Godfather's = Fiesta Inter Saipan; Wild Bill's = Independents = Independent FC = Wild Bill's Independents FC;
MP United = Marianas Pacific United = MP United-PTI = Pacific Telecom = PTI Guardians; KFAS = Korean FA = FC Arirang =
Korean Senior; Latte = Tan Holdings (o nome sem o patrocinador, desde agosto de 2023); Matansa = Eleven Tiger; Kanoa =
Kanoa Resort; Paire = Paire/Inter Godfather's = Paire/Hawaiian Rock (o time conjunto de 2016 e 2017 ficou com a história
do Paire); Teen Ayuyu = CNMI U-16 National Team = U-18 National Team A = NMI U18. Clubes à parte: o Korean FA Juniors
(Korean Junior), o Korean One, o Young Guns (o sub-18 do Independents), o The Old B Bank (time novo, com ex-jogadores do
Okadaya), o All Blue (sub-19), o Northern Mariana Islands U-18 B, U-17 e U-15, o Marianas Development Team ("Men's
Development Team") e o Marianas Development Team 2. Homônimos com a cidade: Alliance (Saipan), Hana (Saipan), Victory
(Saipan).

**Regras:** placar oficial (o da "skunk rule" de 2021 em diante); jogo dado com o placar dado (`awd`); W.O. sem o
placar dado como `wo_m`/`wo_v`; vitória sem placar conhecido como `vit_m`/`vit_v` e empate sem placar como `emp` (a regra
da Oceania de 23/12/2026); "-" e "n/p" (não jogado ou sem resultado) fora dos jogos, na observação. Datas da RSSSF (a
data incerta fica com a nota: o dia com "?" com "data incerta (a página: 09/09?)", D-246; o ano é o da edição, e nas que cruzam o ano, julho a dezembro no ano de início). O mando é
o da lista da RSSSF (a liga joga num campo só por vez). Classificação: a tabela final da RSSSF (ou a do abandono, ou a
última que houver), com o campeão e o vice (o finalista) em cima, depois a fase alcançada no playoff (D-02, D-263: o 3º
e o 4º pela disputa do 3º lugar; os perdedores da semifinal, das quartas e da rodada preliminar, cada um na ordem da
tabela) e os outros na ordem da tabela, como no aus-1; os
números são os da fase regular; 2008 Fall e 2023 Spring pelo playoff, sem os números; 2011 só com o campeão. Pontos por
vitória: 3. Artilheiro: o publicado (RSSSF ou Wikipédia).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com os jogos completos; nas
outras, a diferença são os jogos que a página não tem); a tabela e a matriz da Wikipédia contra a RSSSF; o campeão do
ogol contra a lista (o ogol erra 2010, 2011 e 2019).

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor ({gols_ed}); sem cartões (nenhuma fonte os tem).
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
    temp_de = {p["id"]: p["temporada"] for p in part}
    tp_gol = Counter(temp_de[g["partida_id"]] for g in gols)
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            gols_ed=", ".join(f"{t}: {n}" for t, n in tp_gol.items()),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)} ({', '.join(sem)})").strip(), "",
           "| Temporada | Clubes | Jogos | Esperados | Gols | c/ autor | Campeão | Vice |", "|---|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        out.append(f"| {t} | {e['num_clubes']} | {cf[t]['jogos']} | {cf[t]['jogos_esperados'] or '?'} | {cf[t]['gols']} | "
                   f"{cf[t]['gols_com_autor']} | {e['campeao'] or '—'} | {e['vice'] or '—'} |")
    out += ["", "## Conferência e observações, edição a edição", ""]
    arts = {}
    for a in art:
        arts.setdefault(a["temporada"], []).append(a)
    for e in ed:
        t = e["temporada"]
        d = det[t]
        linhas = [f"### {t}", "", f"- Formato: {d['formato']}.", f"- Jogos: {d['fonte_jogos']}."]
        linhas += [f"- {o.rstrip('.')}." for o in d["obs"]]
        for k, v in d["conf"].items():
            linhas.append(f"- {k}: {v}" + (" linhas iguais às da RSSSF." if k.startswith("Wikipédia") and isinstance(v, int)
                                           else " placares iguais aos da RSSSF." if k.startswith("matriz") else "."))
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
