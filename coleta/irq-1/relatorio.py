"""Escreve o relatório da coleta (docs/coleta/irq-1.md) a partir do pacote e de data/coleta/irq-1/conferencia_detalhe.json.

Uso: python coleta/irq-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "irq-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "irq-1.md"

CABECALHO = """# Campeonato Iraquiano (1ª divisão) — coleta de dados

Gerado por `python coleta/irq-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/irq-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A: a liga nacional, de 1974/75 a 2025/26,
criada em 18/08/1974), em duas partes: a 1 com as temporadas de tabela única (e a de 2000/01, cuja liga é a fase final de
16 clubes), a 2 com as 11 em fases (`parte2.py`): 1988/89, 2003/04 a 2010/11, 2014/15 e 2015/16. Campeão: a lista da
RSSSF (`iraqchamp.html`); vice: o 2º da tabela ou o finalista. Sem campeão (abandonadas): 1984/85, 2002/03, 2003/04,
2013/14, 2019/20 e "2020" (a temporada curta de janeiro a junho de 2020), com a tabela no momento do abandono. Títulos:
{titulos}.

**Fora do pacote:** a liga de Bagdá (1948 a 1973) e a liga dos institutos de 1973/74, a copa, a supercopa, o Umm
Al-Maarik e os torneios, a 2ª divisão, as ligas do Curdistão, a repescagem, a fase de classificação de 2000/01 e a rodada
de acesso de dezembro de 2009.

**Fontes:** RSSSF (`data/coleta/irq-1/rsssf/`, pasta `tablesi/`: uma página por temporada, com a tabela, as rodadas e,
em muitos anos, a tabela de confrontos, a matriz de resultados lida em `ler_rsssf._cruzada`, por coluna; autores dos gols
em parte); ogol (competição "liga-iraquiana", jogos de 2018/19 em diante, `data/coleta/irq-1/ogol/` e
`data/cache/ogol-irq-1/`); Wikipédia em inglês (artigos das temporadas, quase todos com a tabela e a matriz de
resultados, e os artigos dos clubes, em `data/coleta/irq-1/wikipedia/`); transfermarkt (rodadas da "Iraq Stars League",
IRQ1, de 2018/19 em diante, com os autores dos gols de 2023/24 em diante: `coleta/irq-1/baixar_tm_gols.py`,
`data/coleta/irq-1/transfermarkt/` e `data/cache/tm-irq-1/`; pendência de fonte de 25/12/2026). A Wikipédia em árabe
(`data/cache/wikiar-irq-1/`, as matrizes do arquivo de Ali Al-Sabti e do kooora) só confere. O kooora.com antigo não
existe mais (o endereço leva ao site novo, sem o arquivo) e o site da federação não responde.

**Clubes:** {n_cl}, todos do Iraque. Nome atual (ou o último), na grafia da Wikipédia em inglês, sem "SC"/"FC".
Identidade pela regra D-29 a, pelos artigos dos clubes e pelas notas da RSSSF (motivos no `coleta/irq-1/clubes_irq.py`):
Al-Quwa Al-Jawiya = Al-Tayaran; Al-Talaba = Al-Jami'a; Amanat Baghdad = Al-Amana = Al-Baladiyat = o "Nadi Baghdad" da
RSSSF; Al-Tijara = Al-Iktisad; Kirkuk = Wahid Huzairan; Al-Difaa Al-Jawi = Al-Estiqlal; Al-Etisalat = Al-Bareed; Pires =
Dasinia; Masafi Al-Wasat = Al-Masafi; 1988/89: Al-Nasr = Al-Ramadi e Al-Hurriya = Al-Amarah (links da Wikipédia);
separados: Al-Rasheed (1983-1990) ≠ Al-Karkh (ficou com a vaga), Al-Kahrabaa ≠ Al-Sina'at Al-Kahrabaiya, Naft Maysan ≠
Maysan, Babil ≠ Al-Hilla, Sirwan ≠ Sirwan Al-Jadid, Masafi Al-Janoob ≠ Masafi Al-Wasat. Homônimos com a cidade: Al-Shabab
de Baghdad e Al-Ittihad de Basra (há os da Arábia Saudita), Ararat de Erbil (há o de Teerã).

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem placar dado fica de fora (menos o
de resultado mantido, "result stood"). Jogos: a RSSSF quando tem todos (as rodadas, com a data, e a tabela de confrontos,
sem a data, juntas: o mesmo mando e o mesmo placar é o mesmo jogo; o mando e o placar invertidos corrigem o mando da
lista; o resto da tabela de confrontos entra sem a data); em 1979/80 e 1989/90, a lista da RSSSF com os dois jogos do
par numa linha (as duas datas; lida desde 25/12/2026); o ogol em 2025/26; a matriz da Wikipédia em 2011/12 (sem jogos na
RSSSF nem no ogol), sem a data. Onde a lista da RSSSF não diz o mando (1974/75, 1975/76, 1981/82...) ou põe o mesmo
clube em casa nos dois jogos do par (nas temporadas em fases), o mando pela matriz da Wikipédia. A data do ogol quando a
da RSSSF põe um clube em dois jogos no dia. **D-228** (25/12/2026): o jogo sob um cabeçalho de vários dias da RSSSF
("Round 1 [Oct 3, 4]") fica sem data, com "data entre 3 e 4/10 (a página dá só o intervalo)" na observação: {n_d228}.
Correções com prova em `coleta/irq-1/explicacoes.py`. Classificação: nas de tabela única, a tabela final da RSSSF, com o
campeão em cima e os excluídos no meio da temporada (1990/91) no fim; nas em fases, campeão e vice pela final, 3º e 4º pela
disputa do 3º lugar (ou os semifinalistas), depois cada fase, da última para a primeira, pela posição no grupo e pelos
pontos, com os números das fases de grupos somados (sem o mata-mata). Pontos por vitória tirados da tabela (2 até 1993/94,
menos 1984/85; 3 depois; 1994/95 com bônus; 1988/89, no grupo de Bagdá, 3, 2 e 1). Rebaixado: o marcado na tabela.
Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (2024/25 e 2025/26 pelo transfermarkt,
iguais aos da Wikipédia); abaixo disso, quando o líder da soma é o 1º da lista de artilheiros da RSSSF, com os mesmos gols
(2009/10 e 2010/11; desde 25/12/2026).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (nas em fases, grupo a grupo); a tabela da RSSSF contra a
da Wikipédia e os placares que ficam contra a matriz da Wikipédia (só nas de tabela única; fora 1986/87 e 1992/93, com
mais de dois jogos por par); os placares da RSSSF contra os do ogol.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor ({n_tm} do transfermarkt); sem cartões e sem estádio (nenhuma fonte
acessível os tem; o transfermarkt só mostra o vermelho).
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
    d228 = Counter(p["temporada"] for p in part if "data entre" in p["observacao"])
    n_d228 = f"{sum(d228.values())} jogos (" + ", ".join(f"{t} {n}" for t, n in sorted(d228.items())) + ")" if d228 else "nenhum"
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_d228=n_d228,
                            n_tm=sum(1 for g in gols if g["fonte"] == "transfermarkt"),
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
