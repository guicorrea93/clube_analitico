"""Escreve o relatório da coleta (docs/coleta/vie-1.md) a partir do pacote e de data/coleta/vie-1/conferencia_detalhe.json.

Uso: python coleta/vie-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "vie-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "vie-1.md"

CABECALHO = """# Campeonato Vietnamita (1ª divisão) — coleta de dados

Gerado por `python coleta/vie-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/vie-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A: de 1980 a 2025/26, as 43 edições da lista
de campeões da RSSSF, a liga nacional unificada; 2026/27, em andamento, fica de fora), completo em duas partes: a 1
com as temporadas de tabela única (1997, 1998 e de 1999/00 a 2025/26, menos 2020 e 2023); a 2 com 2021 (abandonada)
e as em fases: 1980 a 1985 pela RSSSF (grupos, segunda fase, mata-mata; a classificação pela tabela agregada da
RSSSF), 1986 a 1996 pela Wikipédia (as tabelas dos grupos, quase sempre com a fonte VFF, e os jogos do mata-mata; os
jogos de 3 grupos de 1987 e 1989 pelo PDF da VFF), 2020
e 2023 pela RSSSF (a segunda fase em dois grupos, com os pontos da primeira). Campeão e vice: a lista da RSSSF
(`vietchamp.html`; o vice de 1991 pela Wikipédia e pelo PDF da VFF). Títulos: {titulos}.

**Fora do pacote:** a copa (Cúp QG), a supercopa, a Dunhill Cup, a 2ª, a 3ª e a 4ª divisão, as repescagens de acesso;
as ligas do Norte e do Sul (1955-1975) e as regionais de 1976 a 1979; os anos sem liga (1988 e 1999).

**Fontes:** RSSSF (`data/coleta/vie-1/rsssf/`, pasta `tablesv/`: uma página por temporada, com a tabela e as rodadas
com as datas de 1999/00 em diante, e os autores de 2004 a 2007 e de parte de 2009; 2011 e 2012 só com a tabela);
ogol (competição "liga-vietnamita", jogos de 2009 em diante, `data/coleta/vie-1/ogol/` e `data/cache/ogol-vie-1/`);
Wikipédia em inglês (artigos das temporadas, com a tabela e, de 2011 em diante, a matriz de resultados; os artigos dos
clubes, em `data/coleta/vie-1/wikipedia/`); desde as pendências de fonte de 25/12/2026, também: os PDFs da federação
(VFF, `vff.org.vn/uploads/docs/<ano>.pdf`, a fonte que a Wikipédia cita; texto em `data/coleta/vie-1/vff/`, `vff.py`),
com todos os jogos de 1997 e 1998 e os de alguns grupos de 1987 e 1989; a Wikipédia em vietnamita (`wikipedia/vi/`,
`wiki_vi.py`: os jogos de 1997 a 2003 e de 2021 a 2023 com a data, os autores e o público, quase sempre com o relatório
da época); o transfermarkt (as rodadas, com os autores dos gols de 2017 em diante, `transfermarkt/`).

**Pendências de fonte (25/12/2026):** {pend}

**Clubes:** {n_cl}, todos do Vietnã. Nome em vietnamita, com os acentos e sem o patrocinador do ano (os nomes mudam
quase todo ano: "TCDK.SLNA", "DPM.Nam Dinh", "XM Vicem Hải Phòng"), com o ano de fundação quando dois clubes têm o mesmo
nome. Identidade pela regra D-29 a, pelos artigos dos clubes e pelas tabelas dos artigos das temporadas, casadas com a
da RSSSF pelos números (motivos no `coleta/vie-1/clubes_vie.py`): Thành phố Hồ Chí Minh = Cảng Sài Gòn = Công An TP Hồ
Chí Minh de 2025/26; Thể Công-Viettel = Quân Đội = Viettel; Hà Nội = Hà Nội T&T; Hà Nội (1956) = Tổng cục Đường sắt =
Hà Nội ACB; Thanh Hóa = Halida = Lam Sơn = FLC = Đông Á Thanh Hóa (conferido em 24/12/2026); separados: Công An Hà Nội (1956) ≠
Công An Hà Nội (refundado em 2008; a RSSSF conta juntos), Khánh Hòa (1976) ≠ Khánh Hòa, Công An TP Hồ Chí Minh (1979)
≠ Vissai Ninh Bình ≠ Ninh Bình, Hòa Phát Hà Nội ≠ Hà Nội (1956), Sài Gòn ≠ Hà Nội, Than Quảng Ninh (1956, extinto
em 1991) ≠ Than Quảng Ninh (refundado em 1994). Dos anos 80: Bình Định = Công Nhân Nghĩa Bình; Khánh Hòa (1976) = Phú
Khánh; Nam Định = Công Nghiệp Hà Nam Ninh; Bình Dương = Sông Bé; Đà Nẵng = Quảng Nam-Đà Nẵng; Công An Thanh Hóa (o
time da polícia, de 1986 a 1993/94, extinto em 1994) ≠ Thanh Hóa (refundado em 2000 por outro dono; o artigo da
temporada liga um ao outro); Quân Khu 4 (2009, de Vinh) ≠ Navibank Sài Gòn (o banco recebeu o time e o levou para a
Cidade de Ho Chi Minh). Os dois separados por decisão do Guilherme de 24/12/2026.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora;
jogos anulados (o clube que desistiu ou foi excluído: 1999/00, 2013, 2014) ficam de fora. Jogos: a RSSSF; o ogol em
2011 e 2012 (a RSSSF só tem a tabela), com o placar da matriz da Wikipédia onde os dois discordam e a tabela da RSSSF
fecha com ele, e para conferir. Correções com prova em `coleta/vie-1/explicacoes.py`. Classificação: a tabela final da
RSSSF (em 1997, a tabela final impressa no PDF da VFF, D-287; em 1998, a da Wikipédia, com a fonte VFF; os jogos dessas
duas pelo PDF da VFF), com o campeão em cima e os empatados em pontos pelo confronto direto (o critério do regulamento,
D-263); nas temporadas em fases, a tabela
agregada da RSSSF (1980 a 1985), as tabelas finais dos dois grupos da segunda fase (2020 e 2023) ou o mata-mata e depois
cada fase, pela posição no grupo (1986 a 1996; 1995, a ordem do artigo; o grupo B de 1987 pela tabela impressa no PDF
da VFF, D-287). Pontos por vitória tirados da tabela.
Rebaixado: o marcado na tabela e, com a nota da prova, o que perdeu a repescagem ("NB: X relegated") ou ficou abaixo da
linha de corte (explicacoes.REBAIXADO_NOTA, 30/12/2026); o que caiu no campo e ficou pela vaga de outro fica com a
marca e a nota (D-269 e D-319: 2003, 2009, 2011 e 2012; explicacoes.REBAIXADO_FICOU). O "drw" de 1986 (empate sem
placar, decidido nos pênaltis) fica "emp" sem gols (código comum a). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (com os
autores do transfermarkt e da Wikipédia vi, só quando a soma dá a lista da Wikipédia en); em 1997 e 1998, o do PDF da
VFF. Autores dos gols: a RSSSF; nos jogos sem autor, o transfermarkt e a Wikipédia vi, só quando os gols com autor somam
o placar do jogo, lado a lado (o placar do pacote não muda; as diferenças ficam na conferência). Datas (regra D-228,
25/12/2026): jogo com intervalo de datas na página fica sem data; a liga não tem esse caso (os cabeçalhos de vários dias
das páginas da RSSSF são da copa, da repescagem e da A2).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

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
    pg = Counter(g["fonte"] for g in gols)
    vffj = Counter(p["temporada"] for p in part if p["fonte"] == "VFF")
    pend = (f"{sum(vffj.values())} jogos novos pelo PDF da VFF ({', '.join(f'{t}: {n}' for t, n in sorted(vffj.items()))}); "
            f"{pg['transfermarkt']} gols com autor do transfermarkt e {pg['Wikipédia vi']} da Wikipédia vi (antes, só os "
            f"{pg['RSSSF']} da RSSSF); o vice de 1991 confirmado pelo PDF da VFF; o mando de um jogo de 1999/00 pela "
            "Wikipédia vi. Nenhum campeão, vice ou classificação mudou.")
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), pend=pend,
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
