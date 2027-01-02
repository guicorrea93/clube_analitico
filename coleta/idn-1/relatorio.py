"""Escreve o relatório da coleta (docs/coleta/idn-1.md) a partir do pacote e de data/coleta/idn-1/conferencia_detalhe.json.
Cópia adaptada do coleta/vie-1/relatorio.py.

Uso: python coleta/idn-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "idn-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "idn-1.md"

CABECALHO = """# Campeonato Indonésio (1ª divisão) — coleta de dados

Gerado por `python coleta/idn-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/idn-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1979/80 a 2025/26, as 43 edições da lista
de campeões da RSSSF, `indochamp.html`): a Galatama (13, de 1979/80 a 1993/94, a liga semiprofissional de clubes), a Liga
Indonesia (13, de 1994/95 a 2007), a Indonesia Super League (7, de 2008/09 a 2015), o Torabika Soccer Championship de 2016
(edição não oficial, `oficial` = "não", sem contar título, como a D-53 B do Japão) e a Liga 1, Super League desde 2025/26
(9, de 2017 a 2025/26). 2011/12: vale a ISL (Sriwijaya, como a RSSSF); a LPI (Semen Padang campeão) fica só na
observação. Sem campeão: 1997/98 (interrompida em 25/05/1998), 2015 (abandonada) e 2020 (anulada), com a tabela da parada.
Campeão e vice: a lista da RSSSF. Títulos (sem 2016): {titulos}.

**Fora do pacote:** a Perserikatan amadora (1951 a 1993/94, das seleções das cidades, que corria ao lado da Galatama), a LPI
rebelde (2011, 2011/12 e 2013), a Piala Liga, as copas, a 2ª divisão e as repescagens; 2026/27 (em andamento).

**Fontes:** RSSSF (`data/coleta/idn-1/rsssf/`, pasta `tablesi/`: uma página por temporada, com a tabela e as rodadas com
as datas; os autores na Galatama 1990/92, nas fases finais e de 2001 a 2009/10; a página de 1980/82 só com os jogos do
Cahaya Kita; 2010/11 e 2011/12 só com a tabela; várias Galatamas só com a tabela final); ogol (competição
"liga-indonesia", id 629: jogos em 2008/09, 2009/10 e de 2017 em diante, `data/coleta/idn-1/ogol/` e
`data/cache/ogol-idn-1/`); Wikipédia em inglês (artigos das temporadas, com as tabelas dos grupos e, em 1979/80, 2004, de
2008/09 em diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/idn-1/wikipedia/clubes/`, e os da
Wikipédia em indonésio para três clubes da Galatama); o site da PT Liga Indonesia (liga-indonesia.co.id, fora do ar,
pelas cópias do Internet Archive de 14/07/2011 e 11/07/2012: a página "HASIL PERTANDINGAN" com todos os jogos de 2010/11
e de 2011/12, com a data e o placar; `coleta/idn-1/site_liga.py`, `data/coleta/idn-1/site_liga/`); o transfermarkt
(calendário de 2011/12, com a data e a rodada, `data/coleta/idn-1/transfermarkt/`); a matriz de resultados de 2010/11 da
Wikipédia em indonésio (confere os 15 jogos que faltam na matriz em inglês).

**Clubes:** {n_cl}, todos da Indonésia. Nome do artigo do clube na Wikipédia em inglês, sem "F.C." e sem o patrocinador
("Persib Bandung", "PSM Makassar", "Arema", "Bali United"); os da Galatama como a RSSSF. Identidade pela regra D-29 a,
pelos artigos dos clubes e pelas notas da RSSSF, conferida casando as tabelas da RSSSF com as da Wikipédia pelos números
(motivos no `coleta/idn-1/clubes_idn.py`): mudança de cidade, o mesmo clube: Mitra Kukar = NIAC Mitra (Surabaya) = Mitra
Surabaya; Mataram Putra = Perkesa '78 = Perkesa Mataram = Mataram Indocement = Indocement Cirebon; Yanita Utama = Jaka
Utama; Deltras = Gelora Dewata; Pelita Jaya = Pelita Bakrie = Pelita Solo = Pelita Krakatau Steel = Pelita Bandung Raya;
Persijatim = Jakarta FC = Persijatim Solo FC; Badak Lampung = Perseru Serui; Bhayangkara (Surabaya, Bekasi, Jakarta,
Bandar Lampung); troca de nome: Bontang = Pupuk Kaltim; Putra Samarinda = Putra Mahakam = Persisam Putra; Arema = Arema
Indonesia = Arema Cronus; Persikabo 1973 = PS TNI = PS TIRA = TIRA-Persikabo; outro clube: Sriwijaya ≠ Persijatim, Bali
United ≠ Putra Samarinda, Madura United ≠ Pelita Jaya (a compra seguida de nome e fundação novos; conferido em 24/12/2026); Borneo
Samarinda; Bhayangkara ≠ Persebaya Surabaya (a ISL de 2014 e 2015 chama o Bhayangkara de "Persebaya"); Persikabo 1973 ≠
Persiram Raja Ampat ≠ Persikabo Bogor; Krama Yudha Tiga Berlian ≠ Yanita Utama; fusão: Gresik United = Petrokimia
Putra (a fusão de 2005 com o Persegres continua o Petrokimia, o campeão de 2002: o clube conta a fundação de 1988 e o
título; decisão do Guilherme de 24/12/2026) ≠ Persegres Gresik; Persiba Bantul ≠ Persiba Balikpapan.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora (o
complemento, "[remaining 35']", entra com o placar final); anulado fica de fora. Temporadas de tabela única: os jogos da
RSSSF (o ogol confere; o ogol é a base onde a RSSSF tem menos jogos, 2009/10 e 2019); 2010/11 e 2011/12 com os jogos da
matriz da Wikipédia e a data do site da PT Liga Indonesia (pendências de fonte, 26/12/2026): em 2011/12 a data é a mesma
do transfermarkt nos 306 jogos, que dá também a rodada, e o Persela x Gresik United fica com o 6-1 do site, que fecha a
tabela da RSSSF (a matriz e o transfermarkt dão 6-2); em 2010/11 entram os 15 jogos que faltavam, pelo site (o placar
confere com a matriz da Wikipédia em indonésio): os 210 fecham a tabela da RSSSF nos 15 clubes; o PSPS x Persiwa (0-3) é
o jogo dado (`awd`) da nota da Wikipédia. D-228 (data com intervalo na página, 25/12/2026): procurada em 26/12/2026 nas
páginas da RSSSF da liga, nenhum jogo sob cabeçalho de vários dias (o "Playoffs [Mar 16-Apr 9]" de 1998/99 é o título da
fase, cada jogo tem a sua data); o site da liga, o transfermarkt e o ogol dão um dia só. Temporadas em fases: as fases da página da RSSSF (`coleta/idn-1/parte2.py`), com a tabela
de confrontos completando as rodadas (1998/99). Correções com prova em `coleta/idn-1/explicacoes.py`. Classificação: a
tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, a final, o 3º lugar e as semifinais e depois cada
fase, da última para a primeira: entre os eliminados na mesma fase e entre os semifinalistas sem a disputa do 3º lugar,
pela campanha toda (D-295: as tabelas das fases de grupos somadas e os jogos do mata-mata; por jogo quando vêm de grupos
de tamanhos diferentes), o saldo e os gols pró, a ordem da tabela do grupo só desempata; com isento, pelos pontos da
última fase que todos jogaram (D-268); a fase de liga de tabela única (1993/94, 2023/24) na ordem da tabela (D-02 A); os
números somam as tabelas das fases de grupos.
Pontos por vitória tirados da tabela (2 até 1993/94, menos 1986/87 e 1987/88, e a fase final de 1993/94; 3 depois).
Rebaixado: o marcado na tabela (e os de `explicacoes.REBAIXADOS`, com a prova; D-319: o PSIS e o PKT de 2007, fora da
ISL nova pela tabela e nela pelas vagas do Persiter e do Persmin, ficam com a marca); sem a marca os de 2004 (rebaixamento
anulado). Artilheiro: o que a RSSSF publica (o de todas as fases, `explicacoes.ARTILHEIRO_RSSSF`;
1982/83, 1993/94 a 1997/98, 1999/00 a 2005, 2007 e 2008/09); nas outras, a soma dos gols com autor quando ao menos 95% dos
gols têm autor; em 1979/80 a 1992/93 (fora 1982/83) e em 2013, 2017 a 2019, 2021/22, 2022/23, 2024/25 e 2025/26, os de fonte nova que
duas fontes dão iguais (D-75, `explicacoes.ARTILHEIRO_FONTE_NOVA`: a Wikipédia en com o Arsip na Galatama, com o
transfermarkt depois).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia (também as dos
grupos); os placares da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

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
    tit = Counter(e["campeao"] for e in ed if e["campeao"] and e.get("oficial") != "não")
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)} ({', '.join(sem)})").strip(), "",
           "| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |", "|---|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        camp = e["campeao"] or "—"
        if e.get("oficial") == "não":
            camp += " (não oficial)"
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
        for fonte, (ok, dif) in d["conf"].items():
            if fonte == "tabelas da Wikipédia":
                linhas.append(f"- Tabelas dos grupos x Wikipédia: {ok} tabela(s) conferida(s), {dif} linha(s) diferente(s).")
            else:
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
