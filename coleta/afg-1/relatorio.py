"""Escreve o relatório da coleta (docs/coleta/afg-1.md) a partir do pacote e de data/coleta/afg-1/conferencia_detalhe.json.

Uso: python coleta/afg-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "afg-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "afg-1.md"

CABECALHO = """# Campeonato Afegão (1ª divisão) — coleta de dados

Gerado por `python coleta/afg-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/afg-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista inteira de campeões da RSSSF
(`afghchamp.html`, de Hans Schöggl e Neil Morrison, atualizada em 12/11/2026), em três blocos: a liga da cidade de Cabul
(a "Kabul City League", a 1ª divisão de fato de 1946 a 2011, só nos 22 anos com campeão conhecido), a Afghan Premier
League (2012 a 2020, as 8 franquias regionais) e a Afghanistan Champions League (2021 em diante). Títulos: {titulos}.

Decisões do Guilherme (23/12/2026): (1) a liga de Cabul conta, nos anos conhecidos, só com o campeão; (2) 1997/98 com o
Maiwand CSC campeão (RSSSF), sem edição de 1999 a 2002; a pretensão do Pamir aos títulos de 1997 a 2001 (pela
Wikipédia) fica na observação; (3) os anos desconhecidos (1956 a 1982, 1985 a 1994, 1996, 1999 a 2002) e os não
disputados (2008 e 2023) sem edição; (4) 2021 com o Sorkh Poshan campeão e o Istiqlal vice (Wikipédia), com os 5 jogos
com placar e os 3 sem placar na observação; (5) os rótulos da RSSSF ("2024/25", de dezembro de 2024 a janeiro de 2025;
"2025", novembro e dezembro de 2025, a "2025–26" da Wikipédia); (6) 2026 entra (Sorkh Poshan campeão, última rodada em
16/11/2026); (7) a liga de Cabul de 2012 em diante fica fora (já regional). Do agente: os 9 jogos anulados do MGM Khadim
(2024/25) e o jogo anulado de 2013 (Shaheen 3-1 Oqaban, jogado de novo) ficam fora; na APL a classificação segue o
mata-mata e depois a fase de grupos; o mando dos jogos de volta das semifinais de 2013 vem do ogol (a RSSSF repete o
mandante da ida; `explicacoes.JOGO_CORRIGE`).

O que há em cada período: só o campeão em 18 edições (1946 a 1955, 1983, 1995, 1997/98, 2003 a 2005, 2009 e 2011);
só o pódio em 1984 (13 clubes); o campeão e 1 jogo em 2006; a tabela final sem os jogos em 2007 (a Kabul Premier League,
12 clubes); o campeão e 2 jogos em 2010; a APL inteira (2012 a 2020: dois grupos de 4 em turno único, semifinais em jogo
único em 2012 e de 2018 a 2020 e em ida e volta de 2013 a 2017, disputa do 3º lugar até 2017, final); a ACL de 2021 com
o campeão, o vice e 5 jogos; a ACL de 2022 a 2026 com a tabela e todos os jogos (turno único até 2025, dois turnos em
2026).

**Fora do pacote:** a liga de Cabul de 2012 em diante (regional) e a B-League de Cabul; o Inter-zone Soccer Trophy, a
National Unity Cup (Herat, 2008) e os torneios regionais e provinciais; a repescagem e as ligas zonais de acesso à
Champions League (2024 e 2024/25); as copas; o "Kabul Tournament" de 2005 (torneio de seleção).

**Fontes:** RSSSF (`data/coleta/afg-1/rsssf/`, pasta `tablesa/`: a lista de campeões, as 20 páginas de temporada que ela
liga e as 5 que só as páginas ligam; a temporada sai do título: `afgh2025.html` é a 2024/25, `afgh2026.html` a 2025 e
`afgh2026b.html` a 2026); ogol (competição "liga-afeganistao", id 2291, jogos de 2012 a 2020 e de 2022; sem 2021 nem de
2024 em diante; em 2016 e 2017 só o mata-mata; `data/coleta/afg-1/ogol/` e `data/cache/ogol-afg-1/`); Wikipédia em
inglês (artigos das temporadas, com a tabela de 2007, de 2012 a 2020, de 2022 e de 2024 a 2025, as caixas de jogo de
2012 a 2018 (em 2016 e 2017 só o mata-mata), de 2020, de 2022 e de 2024, com autores em parte de 2012, 2014, 2015, 2020 e
2024, e a matriz de 2024/25; o artigo da liga com a lista de campeões e vices da ACL; os artigos dos clubes, em
`data/coleta/afg-1/wikipedia/clubes/`). 2021 e 2026 não têm artigo.

**Clubes:** {n_cl}, todos do Afeganistão (país novo: AFG). Nome sem "FC"/"Club" e sem patrocinador; com a cidade quando o
nome já existe no banco ou em outro clube da liga (Ariana de Cabul, Ordu de Cabul, Pamir de Cabul, Pas de Cabul, Maiwand
de Cabul, Maiwand de Helmand, Arman de Cabul, Jawanan de Laghman). Identidade pela regra D-29 a (motivos no
`coleta/afg-1/clubes_afg.py`): Feruzi = Kabul Bank FC; Ordu de Cabul = Urdo (2006); Seramiasht = Red Crescent Society
(2003) = Sarmiyasht (2007); Maiwand de Cabul = Maiwand CSC; Shiva = Shiwa (1984; a confirmar); Sorkh Poshan = Sorkh
Poshan Khafi; Maiwand de Helmand = Esmat Laghmani (2021); Toofan Herat = Sarrafan (à parte do Toofan Harirod da APL; a
confirmar); Ariana Khost à parte do Ariana de Cabul; Khadim = MGM Khadim; Wahidy = Jawanan Wahidy; Jawanan Perozi =
Perozi Kabul. As 8 franquias da APL (2012) não têm ligação com os clubes de Cabul nem com os da ACL.

**Regras:** placar oficial; jogos anulados fora (2013: 1; 2024/25: 9); resultados sem placar ("-", 2021) fora dos jogos,
na observação; prorrogação e pênaltis do mata-mata da APL ("[aet, 7-8 pen]"). Jogos: a RSSSF (com a data; a 2024/25 de
dezembro a janeiro; o dia com "?" fica, com "data incerta (a página: 25/03?)", D-246). Todos os jogos da APL e da ACL de 2025 e 2026 em Cabul (o mandante é só a designação; a RSSSF e o
ogol trocam o mando de alguns jogos). Classificação: a tabela final da RSSSF (2007 e ACL); na APL, o mata-mata e depois
os eliminados na fase de grupos pelos pontos dela, saldo e gols pró (D-263), com os números da fase de grupos (sem
disputa do 3º, os semifinalistas pela campanha toda, D-295); em 1984 o pódio; nas outras da liga de Cabul e em 2021 o
campeão (e o vice), com os rebaixados de 2021 sem posição. Pontos por vitória: 3. Artilheiro: só com duas fontes que se
conferem (D-75): nenhum (ver `explicacoes.SEM_ARTILHEIRO`). As grafias do mesmo autor no mesmo clube e temporada ficam
juntas (`explicacoes.NOME_JOGADOR`).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com os jogos inteiros: os grupos
da APL e a ACL de 2022 a 2026); a tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol, das
caixas de jogo e da matriz da Wikipédia (o jogo com o mando trocado à parte).

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor ({autores_por}); sem cartões (nenhuma fonte os tem).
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
    temp_de = {p["id"]: p["temporada"] for p in part}
    gols_por = Counter(temp_de[g["partida_id"]] for g in gols)
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)} ({', '.join(sem)})",
                            autores_por=", ".join(f"{t}: {n}" for t, n in sorted(gols_por.items()))).strip(), "",
           "| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |",
           "|---|---|---|---|---|---|---|---|"]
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
        if "tabela da Wikipédia" in d["conf"]:
            i, df = d["conf"]["tabela da Wikipédia"]
            linhas.append(f"- Tabela da Wikipédia: {i} linhas iguais às da RSSSF, {df} diferentes.")
        if "caixas da Wikipédia" in d["conf"]:
            i, df = d["conf"]["caixas da Wikipédia"]
            linhas.append(f"- Caixas de jogo da Wikipédia: {i} placares iguais, {df} diferentes.")
        if "matriz da Wikipédia" in d["conf"]:
            i, n = d["conf"]["matriz da Wikipédia"]
            linhas.append(f"- Matriz de resultados da Wikipédia: {i} de {n} casas iguais.")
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
