"""Escreve o relatório da coleta (docs/coleta/bru-1.md) a partir do pacote e de data/coleta/bru-1/conferencia_detalhe.json.

Uso: python coleta/bru-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "bru-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "bru-1.md"

CABECALHO = """# Campeonato Bruneano (1ª divisão) — coleta de dados

Gerado por `python coleta/bru-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/bru-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões da RSSSF inteira
(`bruneichamp.html`, atualizada em 1/10/2026), de 1984 a 2025/26: o playoff entre os campeões dos 4 distritos (1984 a
1993, só com o campeão), a B-League e a Premier League (2002 a 2011) e a Brunei Super League (2012/13 em diante).
Títulos: {titulos}. Sem campeão: 2011, 2020 e 2021 (abandonadas).

Decisões do Guilherme (23/12/2026): (1) os rótulos dos anos antigos são os da RSSSF (1984, 1985/86), com o da
Wikipédia (1985, 1986) na observação; (2) a seletiva de 2011/12 ("DST National Football League 2011/12") fica fora,
citada na observação da 2012/13; (3) 2011 (da FFBD, a federação não reconhecida), 2020 (2 rodadas) e 2021 (7 rodadas)
entram sem campeão, com a tabela do abandono; a 2009/10, também da FFBD, conta normalmente (QAF campeão); (4) os
campeões de 1985/86 ("Brunei Muara") e de 1988 ("Kuala Belait") são clubes próprios (os representantes dos distritos),
sem ligar ao Kuala Belait FC atual. Ficam fora os anos sem campeonato (1990 a 1992, 1994 a 2001, 2006/07, 2008/09,
2022) e a 2026/27, em andamento.

O que há em cada período: só o campeão de 1984 a 1993 (6 edições); 2002 e 2003 em fases (1ª fase em dois grupos e 2ª
fase; 2002 só com os resultados conhecidos, e a classificação dos 8 primeiros pela tabela final da Pelita Brunei, no
artigo da Wikipédia); tabela e todos os jogos de 2004 a 2025/26 (16 edições, 3 delas abandonadas). Autores dos gols só
em 2007/08 e 2009/10 (a RSSSF).

**Fora do pacote:** a seletiva da B-League de 2003; a seletiva de 2011/12; as repescagens (2004, 2009/10); a 2ª
divisão (Premier League/Premier Two/Liga Perdana); as copas (FA Cup, League Cup, Super Cup, Sumbangsih Cup, Piala
Juara-Juara, Shaw Shield, as copas de 2002); a final da President's Cup de 1984 (o jogo do título de 1984, na
observação).

**Fontes:** RSSSF (`data/coleta/bru-1/rsssf/`, pasta `tablesb/`: a lista de campeões e as páginas de temporada que ela
liga; a temporada de cada página sai do título, em `rsssf/paginas.json`); ogol (competição "liga-brunei", id 2872;
jogos em 2014, 2017/18, 2018/19, 2020, 2021, 2023, 2024/25 e 2025/26; as edições de 2002 a 2013, 2015 e 2016 estão
vazias; a edição de cada temporada em `fontes.OGOL_EDICAO`; `data/coleta/bru-1/ogol/` e `data/cache/ogol-bru-1/`);
Wikipédia em inglês (artigos "Brunei Premier League" e "Brunei Super League", as temporadas de 2002 a 2025/26, com a
tabela, a matriz de resultados de 2025/26 e os artigos dos clubes em `data/coleta/bru-1/wikipedia/clubes/`).

**Clubes:** {n_cl}, todos do Brunei. Nome sem o "FC"/"SC"/"FT", com o nome mais novo do clube; o DPMM com o nome do
banco (clube 8796, o mesmo do mas-1 e do sgp-1). Identidade pela regra D-29 a (motivos no `coleta/bru-1/clubes_bru.py`):
MS ABDB = Brunei Armed Forces FC = Army = Armed Forces = ABDB (o time das Forças Armadas, campeão de 1984); MS PPDB = MS
PDB = Police Forces (2002); Wijaya = Wijaya United; Kota Ranger = Kota Rangers (o campeão de 1987 e 1993, antigo
Perkota); Indera = Indera FC = Indera SC; IKLS-MB5 = IKLS (fusão de 2017 com o Mulaut Ban 5, que ficou com a história
do IKLS); BSRC = Brunei Shell FC; Kuala Belait FC = Kuala Belait FT (fundado em 2019); Majra United = Majra FC;
Panchor Murai = Pancur Murai; Kasuka de 2002 a 2007/08 = o de 2016 em diante ("reformed in 2014"; a FABD conta uma história só). Clubes
à parte: Najip I-Team (até 2016) e Bakes (2017/18 em diante: o BAKES FC comprou o Najip em 2017 e jogou duas
temporadas com o nome dele, "Najip" e "Najip-Bakes"; a federação, decisão do Guilherme de 24/12/2026); Persatuan AKSE (2003) e AKSE Bersatu (2023 em diante, fusão de 2012 que fez um clube novo); DPMM e DPMM II
(o segundo time: "DPMM FC B" em 2020, "DPMM FC II" em 2024/25); Kuala Belait (1988) e Kuala Belait FC; Brunei Muara
(1985/86); Tabuan Muda (a seleção sub-21/sub-23, como clube do Brunei).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados de quem desistiu fora da tabela e dos
jogos (2005/06 o DPMM, 12 jogos e um jogo dado; 2007/08 o Kasuka, 18; 2014 o Majra, 8), na observação da edição;
resultados sem placar ("bt", "-", "n/p", "abd") fora dos jogos, na observação; jogo abandonado e completado depois
("[remaining 33']", 2018/19, 2023 e 2024/25) é um jogo só, com o placar final, a data do início e "suspenso em ... e
completado em ..." (D-259); jogo repetido ("[replay]") no lugar do abandonado. Jogos: a RSSSF (com a data; o dia com
"?", como "[Jul 30?]", fica, com "data incerta (a página: 30/07?)" (D-246); o jogo com só o intervalo ("[Jun 21,22]",
"[Jan 19 or 20]") fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228); o ano pela temporada, em
`ler_rsssf.JANELA`). O mando: o da lista da RSSSF (a liga joga em poucos estádios, e a lista às vezes põe o mesmo clube
na frente nos dois jogos do par; a observação da edição diz quais). Classificação: a tabela final da RSSSF (ou a do
abandono), com o campeão em cima; em 2002 e 2003, a 2ª fase e depois os eliminados na 1ª, pelos pontos da 1ª fase
(grupos do mesmo tamanho), saldo e gols pró (D-263). Pontos por vitória: 3.
Artilheiro: o publicado, só com duas fontes que dão o mesmo jogador e o mesmo número (D-75, D-324: a RSSSF, a Wikipédia,
o transfermarkt; a soma dos autores só quando cobre 95% dos gols): 2004, 2005/06, 2016 e 2025/26; 2007/08 e 2009/10 fora
(o número só pela Wikipédia; a soma cobre 84% e 87%).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições de tabela única; nas de
fases, a diferença é só o jogo sem placar que a tabela conta); a tabela da RSSSF contra a da Wikipédia; os placares da
RSSSF contra os do ogol (com o mando trocado à parte) e, em 2025/26, contra a matriz da Wikipédia; o pódio contra a
lista do artigo "Brunei Super League".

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
    tp_gol = Counter(next(p["temporada"] for p in part if p["id"] == g["partida_id"]) for g in gols)
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            gols_ed=", ".join(f"{t}: {n}" for t, n in sorted(tp_gol.items())),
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
            linhas.append(f"- ogol: {og['jogos_ogol']} jogos com placar; {og['iguais']} placares iguais, {og['diferentes']} "
                          f"diferentes, {og['mando_trocado']} com o mando trocado, {og['sem_par']} jogos da RSSSF sem par no "
                          f"ogol, {og['so_ogol']} só no ogol; {og['datas_diferentes']} datas diferentes.")
        if "Wikipédia" in d["conf"]:
            linhas.append(f"- Wikipédia: {d['conf']['Wikipédia']} linhas da tabela iguais às da RSSSF.")
        if "matriz da Wikipédia" in d["conf"]:
            linhas.append(f"- Matriz de resultados da Wikipédia: {d['conf']['matriz da Wikipédia']} placares iguais aos da RSSSF.")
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
