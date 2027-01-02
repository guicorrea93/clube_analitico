"""Escreve o relatório da coleta (docs/coleta/tls-1.md) a partir do pacote e de data/coleta/tls-1/conferencia_detalhe.json.

Uso: python coleta/tls-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "tls-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "tls-1.md"

CABECALHO = """# Campeonato Timorense (1ª divisão) — coleta de dados

Gerado por `python coleta/tls-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/tls-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: só a liga nacional atual, a Primeira
Divisão da Liga Futebol Amadora, a LFA, que virou Liga Futebol Timor-Leste, a LFTL, em agosto de 2020; de 2016 a 2026,
as 8 edições da contagem "Number of Wins (8, since 2015)" da lista de campeões da RSSSF e da Wikipédia): 2016, 2017,
2018, 2019, 2021, 2023, 2025 e 2026. Campeão: a lista da RSSSF (`oosttimchamp.html`); vice: a tabela. Títulos:
{titulos}.

**Decisões do Guilherme:** a Faze Apuramentu (a qualificação de dezembro de 2015 a janeiro de 2016, com 21 clubes em 4
grupos, que separou a Primeira da Segunda Divisaun) fica de fora, citada na observação, e a edição se chama "2016" (a
RSSSF diz "2015/16"; a Primeira Divisaun foi de fevereiro a julho de 2016); a Copa FFTL de 2020 e de 2024, que
substituiu a liga nesses anos, fica de fora (é copa; a RSSSF diz "not held" e a Wikipédia não conta o título): 2020,
2022 e 2024 ficam sem edição; os campeonatos da colônia portuguesa (1973, abandonado, e 1974) ficam de fora.

**Fora do pacote:** também os nacionais sem campeão conhecido (2001, 2004 e a Superliga de 2005/06), a Taça Digicel
(2010 e 2011, seleções distritais), a 2ª e a 3ª divisão, as copas (Taça 12 de Novembro, Supertaça, Taça da Liga) e a
temporada seguinte.

**O que há:** as 8 edições com a tabela final e todos os jogos da RSSSF, com a data e a rodada; autores de gol em
2021 (todos os 52 gols); sem cartões.

**Fontes:** RSSSF (`data/coleta/tls-1/rsssf/`, pasta `tableso/`: uma página por temporada, `oosttim2016.html` a
`oosttim2026.html`; a de 2021 é a `oosttim2022.html`, com o título "East Timor 2021"); ogol (competição
"liga-timor-leste", id 2734: as 8 temporadas completas; os rótulos 2006, 2010, 2011 e 2020 não são a liga;
`data/coleta/tls-1/ogol/` e `data/cache/ogol-tls-1/`); Wikipédia em inglês (o artigo da Primeira Divisão, com a lista
de campeões e os artilheiros; os artigos das temporadas, com a tabela e a matriz de resultados: os de 2017, 2018 e 2019
são "<ano> LFA Primeira"; o de 2023 não existe; os artigos dos clubes; `data/coleta/tls-1/wikipedia/`); Wikipédia
de e fr (os artigos das temporadas, `wikipedia/outras_linguas/`: a segunda fonte dos artilheiros e a conferência dos 36
jogos de 2023, todos iguais). A ESPN não tem
a liga.

**Clubes:** {n_cl}, todos novos no banco, com o país TLS (novo: Timor-Leste, AFC). Nome curto, sem o "FC"
(motivos no `coleta/tls-1/clubes_tls.py`); "Benfica Laulara", "Académica de Dili", "Boavista Timor-Leste" e "Santa Cruz
de Dili" porque "Benfica", "Académica", "Boavista" e "Santa Cruz" já são de clubes de outros países no banco.
Identidade pela regra D-29 a, pelas notas da RSSSF e pelos artigos dos clubes: Boavista Timor-Leste = Carsae FC
(trocou de nome em 2018); Coração = Atlético Ultramar (Manatuto) = Atlético Ultramar/Coração (trocas de nome em 2023 e
2025); Benfica Laulara (SLB Laulara) não é o Sport Dili e Benfica, da 2ª divisão; Porto Taibesse = "Porto Taibessi" =
"Porto Taibesi". Os nomes de cada época vão na observação do clube (`clubes.csv`).

**Regras:** placar oficial; o jogo dado de 2023 (Benfica Laulara x Karketu Dili, 0-5, W.O.) com o placar dado, e os 3
pontos a menos do Benfica Laulara no `ajuste_pontos`; o jogo abandonado e completado noutro dia (2019 e 2026) é um jogo
só, com o placar final, a data do início e "suspenso em ... e completado em ..." (D-259); os clubes que desistiram antes de jogar (Boavista em 2021,
Lalenok United em 2023) ficam fora da classificação; a hora de 28 jogos de 2026 onde a Wikipédia pt e o transfermarkt
dão a mesma (TLS1-007, como a D-251; 2025 sem hora: o transfermarkt não tem a temporada). Correções com prova em `coleta/tls-1/explicacoes.py` (só o texto da
página: uma nota partida em duas linhas e uma data com o mês trocado, "[Jan 21]" por "[Jun 21]"); 2025: o mando de um
jogo pelo ogol e pela matriz da Wikipédia, que concordam contra a RSSSF (`importar.mando_ogol_wiki`, a regra do
phi-1). Classificação: a tabela final da RSSSF, com o campeão em cima; desempate pelo saldo até 2023 e pelo confronto
direto em 2025 e 2026 (as notas da RSSSF). Rebaixado: quem a tabela final da RSSSF marca "Relegated", conferido com a
temporada seguinte; em 2026 só o AS Marca e o Aitana (a Wikipédia en e a fr não rebaixam o Coração e o Assalam, que a
RSSSF dá; a 2027 decide). Pontos por vitória: 3. Artilheiro: só onde duas fontes se conferem (D-75): o da tabela "Top
scorers" do artigo da Primeira Divisão na Wikipédia com a RSSSF (2018), a Wikipédia de (2017) ou a soma dos autores da
RSSSF (2021), e em 2026 a Wikipédia com a Rafa FM (23/07/2026; TLS1-002); 2016, 2019, 2023 e 2025 ficam sem (só a
Wikipédia en).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha nas 8 edições); a tabela da RSSSF contra a da
Wikipédia; os placares da RSSSF contra os do ogol (todos iguais) e contra a matriz da Wikipédia.

**Resumo:** {n_j} jogos, {n_g} gols com autor; sem cartões.
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, clubes, conf, art = (ler(n) for n in ("edicoes", "partidas", "gols", "clubes", "conferencia", "artilheiros"))
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    tit = Counter(e["campeao"] for e in ed if e["campeao"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common())).strip(), "",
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
