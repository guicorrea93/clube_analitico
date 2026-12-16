"""Escreve o relatório da coleta (docs/coleta/chn-1.md) a partir do pacote e de data/coleta/chn-1/conferencia_detalhe.json.

Uso: python coleta/chn-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "chn-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "chn-1.md"

CABECALHO = """# Campeonato Chinês (1ª divisão) — coleta de dados

Gerado por `python coleta/chn-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/chn-1/pacote/`.

**Edições:** {n_ed}. Parte 1 do escopo aprovado pelo Guilherme em 16/12/2026 (opção C, de 1951 a 2026, em duas partes):
a era profissional, de 1994 a 2026 (Jia-A League até 2003, Chinese Super League de 2004 em diante). A parte 2 (1951 a
1993, as eras amadora e semiprofissional) vem depois. Pontos corridos em turno e returno (vitória valendo 2 pontos em
1994); 2020 e 2021 (covid) com duas fases. Campeão: a lista da RSSSF (`chinachamp.html`); vice: o 2º da classificação.
2003 sem campeão: o título do Shanghai Shenhua foi cassado em 2013 por manipulação de resultados. Títulos: {titulos}.

**Fora do pacote:** a copa (FA Cup), a supercopa, a 2ª e a 3ª divisão (Jia-B, China League One e Two), a repescagem e o
jogo das estrelas (2006).

**Fontes:** ogol (competição "china-super-league", id 117: jogos de todas as temporadas menos 2002 e 2003; 1998 e 1999
sem as datas; `data/coleta/chn-1/ogol/` e `data/cache/ogol-chn-1/`); RSSSF (`data/coleta/chn-1/rsssf/`, pasta
`tablesc/`: uma página por temporada de 1990 a 2025, com a tabela e, menos em 2011 e 2025, os jogos, com os autores dos
gols de 2001 a 2010); Wikipédia em inglês (lista de campeões, artigos das temporadas com a tabela e, em várias, a matriz
de resultados, e os artigos dos clubes, em `data/coleta/chn-1/wikipedia/`).

**Clubes:** {n_cl}, todos da China. Nome atual (ou o último), na grafia da Wikipédia em inglês. Os nomes de patrocínio
mudam quase todo ano; a identidade segue a regra D-29 a, pelos artigos dos clubes e pelo código do clube no ogol (motivos
no `coleta/chn-1/clubes_chn.py`): mudança de cidade é o mesmo clube (Beijing Chengfeng = Shanghai Pudong/International =
Xi'an e Shaanxi Chanba = Guizhou e Beijing Renhe; Guangzhou City = Shenyang Ginde = Changsha Ginde = Guangzhou R&F;
Chongqing Liangjiang Athletic = Wuhan Qianwei = Chongqing Lifan...); separados: Dalian Shide ≠ Dalian Professional ≠
Dalian Yingbo, Guangzhou FC ≠ Guangzhou City ≠ Guangzhou Matsunichi, Qingdao Hainiu ≠ Qingdao FC ≠ Qingdao West Coast.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado e o de campo na observação (2008: o Wuhan Guanggu,
excluído, com todos os jogos dados por 0-3; os que não foram jogados ficam sem data); jogo abandonado sem placar dado fica
de fora. Jogos: do ogol, com a RSSSF completando os que faltam; 2002 e 2003 (o ogol não tem) e 2020 e 2021 (o ogol não
separa as fases) pela RSSSF; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde a RSSSF e a matriz da
Wikipédia dão o mesmo placar e o ogol outro, fica o das duas; onde o ogol discorda de uma delas só, fica o placar que fecha
a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte, falta (1998 e 1999, com o mesmo placar) ou
põe um clube em dois jogos no dia; os autores e o público da RSSSF entram também nos jogos do ogol (mesmo placar).
Correções com prova em `coleta/chn-1/explicacoes.py`. Classificação: a tabela final da RSSSF (a da Wikipédia em 2026),
com o campeão em cima; 2020 pelas disputas de colocação; 2021 pelas tabelas da segunda fase. Rebaixado: o marcado na
tabela ("Relegated", "Demoted"; 2026 pela Wikipédia). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols
têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (em 2020 e 2021, as dos grupos da primeira fase); a
tabela da RSSSF contra a da Wikipédia; os placares do ogol contra os da RSSSF e os que ficam contra a matriz da
Wikipédia.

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
