"""Escreve o relatório da coleta (docs/coleta/lao-1.md) a partir do pacote e de data/coleta/lao-1/conferencia_detalhe.json.

Uso: python coleta/lao-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "lao-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "lao-1.md"

CABECALHO = """# Campeonato Laosiano (1ª divisão) — coleta de dados

Gerado por `python coleta/lao-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/lao-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões da RSSSF inteira
(`laoschamp.html`, atualizada em 9/11/2026), de 1990 a 2025/26: 1990 a 1998, 2000 a 2005, 2005/06, 2006/07, 2008, 2010
a 2020, 2021 (sem campeão, abandonada pela covid-19), 2022, 2023, 2024/25 e 2025/26. São a L-League (até 2004), a Lao
League (2005 a 2014), a Lao Premier League (2015 a 2019) e a Lao League 1 (2020 em diante). Títulos: {titulos}
(co-campeões: {co}).

Decisões do Guilherme (23/12/2026):
1. 1993, 1995 e 1997 (dois torneios no ano): uma edição por ano com os dois campeões (D-07); o principal é o do torneio
   de Vientiane (1993 Lao Army, 1995 Education Team, 1997 Lao Army) e o outro é o co-campeão (Savannakhet, Pakse,
   Sayaboury, as seleções das províncias), com a nota da RSSSF;
2. 1999 sem edição ("not known");
3. 1998 (Khammouan Province Team, "unclear whether league championship") e 2000 (a final dos Jogos Nacionais, Vientiane
   Municipality) entram com o campeão da lista e a nota de que pode não ser a liga;
4. identidade: "Army" de 2008 = Lao Army; Telecom and Transportation = MCTPC = MPWT = Yotha (4 títulos); Banks 2001 = Bank
   of Laos; Lao Toyota = FC Chanthabouly; National Public Security = MPS = Lao Police;
5. os rótulos da RSSSF (2005/06, 2006/07 e 2008; a Wikipédia usa 2006, 2007 e 2008).
Fora: 2009 (a liga 2008/09 foi cancelada pela preparação dos Jogos do Sudeste Asiático), as copas (Prime Minister's Cup,
LFF Cup, os Jogos Nacionais, menos o de 2000), a 2ª divisão e a 2026/27 (em andamento).

Do agente: Vientiane FC = Vientiane Capital (2010, 2011; a RSSSF usa os dois nomes para o mesmo clube em 2011, e a
Wikipédia trata os dois como um só, o "Vientiane Capital F.C.", com os títulos de 2005 e 2006; confirmado em 24/12/2026,
contra o escopo, que os separava); 2001 é a
National Club Championship (a final de 22/03, Banks 3-1 Ministry of the Interior, e o pódio); a 14ª rodada de 2023 foi em
2 de julho (a RSSSF dá 2 de abril; `explicacoes.CONSERTA_TEXTO`).

O que há em cada período: só o campeão (e o vice ou o co-campeão) de 1990 a 1998 e em 2000; o pódio e a final em 2001;
só o campeão e parte dos jogos em 2002, 2003, 2005/06, 2006/07 e 2008 (com as tabelas parciais da RSSSF em
tabelas_publicadas); a ordem final, os números do campeão e 18 jogos em 2010; a tabela sem os gols e 11 jogos em 2011;
a tabela e 8 jogos em 2012; a tabela e todos os jogos em 2004, 2005 e de 2013 a 2025/26 (2021: a tabela do abandono e os
6 jogos).

**Fora do pacote:** 1999 e 2009; a 2026/27; a Prime Minister's Cup, a LFF Cup (Commando LFF Cup, Lao Ford Cup), a
Celebration Football Tournament, a Minister Cup, o Trio Cup, o PSI Cup e as outras copas; os Jogos Nacionais (menos o
de 2000, a edição da lista); a Championship League de outubro a dezembro de 2001; a 2ª divisão (Lao League 2, Division
One) e a repescagem.

**Fontes:** RSSSF (`data/coleta/lao-1/rsssf/`, pasta `tablesl/`: a lista de campeões e as 28 páginas de temporada do
escopo; a temporada sai do título, em `rsssf/paginas.json`; `laos08.html` é a "League 2008" e `laos2025.html` a
2024/25); ogol (competição "liga-do-laos", id 2303; jogos em 2013, 2014, 2015, de 2017 a 2020 e de 2023 em diante; o
rótulo do seletor é o ano em que a temporada termina, "2024" = 2024/25 e "2026" = 2025/26; `fontes.OGOL_EDICAO`;
`data/coleta/lao-1/ogol/` e `data/cache/ogol-lao-1/`); Wikipédia em inglês (o artigo da liga, com a lista de campeões
copiada da RSSSF; os artigos das temporadas, com a tabela em 2004, 2005, de 2012 a 2020 e de 2022 a 2025/26 e a matriz
em 2004, 2019, 2020 e 2025/26; os artigos dos clubes, em `data/coleta/lao-1/wikipedia/clubes/`).

**Clubes:** {n_cl}, todos de Laos (país novo: LAO). Nome sem o patrocinador (FC Chanthabouly, e não Lao Toyota;
Viengchanh, e não Mazda Laos GB); com o "(Laos)" onde o nome já existe no banco (Eastern Star (Laos), Education Ministry
(Laos)). Identidade pela regra D-29 a (motivos no `coleta/lao-1/clubes_lao.py`): Lao Army = Army = Army FC; Bank of Laos =
Bank = Banks; Yotha = MCTPC = Telecom and Transportation = MPWT; Lao Police = National Public Security = MPS = Police;
Vientiane FC = Vientiane Capital; Ministry of Information and Culture = National Radio = Lao Journalists'
Association; Lanexang United = Lao Lane Xang = Laolangxang = Lanexang Intra; FC Chanthabouly = Lao Toyota; National
University of Laos = NUoL/NUOL; Pheuanphatthana = Friends Development; Savan United = Savannakhet FC (2014) = Savan FC;
SHB Vientiane = SHB Champasak; Champasak Avenir = IDSEA Champasak United = Champasak FC; Viengchanh = Mazda Laos GB; Master
7 = BIS Master. À parte: Vientiane Municipality (2000 a 2003), CSC Champa (2016; a RSSSF diz que é o SHB, a Wikipédia
e o ZNews de 20/03/2016 que o SHB parou depois de 2015), Savannakhet FC (2025/26), TIP Savan, Vientiane United, Vientiane FT, Luang Prabang United (2018) e
Luang Prabang FC (2022 em diante), Education Team (1995) e as seleções de província (Savannakhet Province, Pakse,
Sayaboury Province, Khammouan Province, Champasak Province).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2005: National University x Na Video, 0-3); jogo
abandonado e jogado de novo (2014, 2017) com o placar final, e o abandonado fora; o terminado depois (2019) é um jogo
só, com o placar final, a data do início e "suspenso em ... e completado em ..." (D-259);
os resultados só com o vencedor ("bt", "lt") entram sem gols, com resultado_especial vit_m/vit_v, no fim da temporada
(código comum de 02/01/2027: 2001, 2002 e 2006/07); os sem placar ("-", "abd") e os de adversário desconhecido (2008:
"MIC/Ezra"; 2005/06: "[unknown] bt") ficam fora dos jogos, na observação da edição; o dia com "?" ("[Oct 23?]") fica, com "data incerta (a página: 23/10?)", ou com o dia do ogol
quando ele tem o jogo (D-246); o jogo com só o intervalo ("[Jan 5,6]", "[Jun 6-14?]") fica sem data, com "data entre ...
(a página dá só o intervalo)" (D-228); as outras datas incertas ("[Oct?]", "[date?]") deixam o jogo sem a data, com o
texto na observação. O mando: o da lista da RSSSF; nos pares em que ela põe o mesmo clube na frente nos dois jogos (2004, 2005,
2013 a 2015), o mando do ogol quando ele tem o jogo com o mesmo placar (3 jogos, que o Soccerway confirma), senão a ordem
da RSSSF, com a nota; onde o transfermarkt dá outro mando ou outra data, a nota diz o que o Soccerway dá
(`explicacoes.MANDO_NOTA`); o placar de 2022 Master 7 2-2 Ezra e a data de 18/01/2026 da 10ª rodada de 2025/26 pelo
transfermarkt e pelo Soccerway (`explicacoes.JOGO_CORRIGE`). Classificação: a tabela final da RSSSF, com o campeão em
cima; os rebaixados das edições sem tabela (2003, 2005/06) sem posição; o rebaixado no campo que ficou porque outros não
entraram fica com a marca e a nota (D-319: 2012 Eastern Star); a cidade de época (D-29 a: o SHB em Pakse em 2013 e 2014). Pontos por vitória: 3. Artilheiro: o publicado (RSSSF em
2004, 2005 e 2010; Wikipédia em 2015, 2016, 2020 e de 2022 em diante).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com os jogos inteiros: 2004,
2005, de 2013 a 2020 e de 2022 a 2025/26); a tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do
ogol (com o jogo de mando trocado à parte) e contra a matriz da Wikipédia; a lista de campeões da RSSSF contra a da
Wikipédia (iguais).

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor (3 jogos de 2003 e 1 de 2010); sem cartões (nenhuma fonte os tem).
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, clubes, conf, art = (ler(n) for n in ("edicoes", "partidas", "gols", "clubes", "conferencia",
                                                          "artilheiros"))
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    por = Counter(p["temporada"] for p in part)
    sem = [e["temporada"] for e in ed if not por[e["temporada"]]]
    tit = Counter(e["campeao"] for e in ed if e["campeao"])
    co = [f"{e['co_campeao']} {e['temporada']}" for e in ed if e["co_campeao"]]
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()), co=", ".join(co),
                            sem_jogos=f"{len(sem)} ({', '.join(sem)})").strip(), "",
           "| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |", "|---|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        camp = e["campeao"] or "—"
        if e["co_campeao"]:
            camp += f" / {e['co_campeao']}"
        out.append(f"| {t} | {e['num_clubes']} | {cf[t]['jogos']} | {cf[t]['gols']} | {cf[t]['gols_com_autor']} | "
                   f"{det[t]['fonte_jogos']} | {camp} | {e['vice'] or '—'} |")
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
        mz = d["conf"].get("matriz Wikipédia")
        if mz:
            linhas.append(f"- Matriz da Wikipédia: {mz['casas']} casas; {mz['iguais']} iguais aos jogos da RSSSF, "
                          f"{mz['sem_igual']} sem igual.")
        if "Wikipédia" in d["conf"]:
            linhas.append(f"- Wikipédia: {d['conf']['Wikipédia']} linhas da tabela iguais às da RSSSF.")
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
