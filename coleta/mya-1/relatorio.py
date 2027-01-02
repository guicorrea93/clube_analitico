"""Escreve o relatório da coleta (docs/coleta/mya-1.md) a partir do pacote e de data/coleta/mya-1/conferencia_detalhe.json.

Uso: python coleta/mya-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "mya-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "mya-1.md"

CABECALHO = """# Campeonato Birmanês (1ª divisão) — coleta de dados

Gerado por `python coleta/mya-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/mya-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1995/96 a 2025/26, as 30 edições da
lista de campeões da RSSSF, `myanchamp.html`, "Number of Titles (30, since 1995/96)"): a Premier League de Rangum
(1995/96 a 2008/09, 14 edições, a liga dos clubes dos ministérios, que a Wikipédia chama de "the top division of football
in Myanmar from 1996 to 2009") e a Myanmar National League (2009/10 em diante, 16 edições, profissional). Campeão: a lista
da RSSSF (a mesma da Wikipédia); vice: o 2º da tabela. Títulos: {titulos}.

Decisões do Guilherme (23/12/2026): (1) 2021, cancelada antes de começar (o golpe militar de fevereiro de 2021), fica sem
edição; (2) 2020 com a tabela válida (10 clubes, 90 jogos, Shan United campeão), sem os 21 jogos anulados do Chin United
e do Zwekapin United, que desistiram na parada da covid-19; (3) os rótulos das temporadas antigas são os da RSSSF, de
dois anos ("2005/06"); a Wikipédia usa o ano de fim ("2006"), que fica na observação de cada edição; (4) 2007/08 com a
tabela incoerente da RSSSF como publicada, com o campeão (Finance and Revenue) e a nota. Fora: a Rangoon League antiga
(1947 a 1987/88), o campeonato dos estados e das divisões, as copas (MFF Cup, General Aung San Shield, Charity Cup), a
MNL-2, a MNL Cup de 2009 (copa de preparação), os torneios dos ministérios e do exército e a 2026/27, em andamento.

O que há em cada período:
- só o campeão: 1995/96, 1996/97, 1997/98, 1998/99, 2000/01 e 2001/02 (sem tabela em fonte nenhuma); 2006/07 com os 14
  participantes;
- só a tabela: 1999/00 e 2007/08 (incoerente);
- tabela e parte dos jogos: 2002/03 (42 dos 91, alguns com os autores), 2003/04 (7 dos 120), 2004/05 (41 dos 120, e o
  Padamya Naga sem os números); 2008/09 só com a tabela de março (8 rodadas, em `tabelas_publicadas`), a ordem dos 5
  primeiros da tabela final (a classificação) e 2 jogos;
- todos os jogos: 2005/06 e a MNL de 2009/10 a 2025/26 (2011 e 2012 pelo ogol).

**Fontes:** RSSSF (`data/coleta/mya-1/rsssf/`, pasta `tablesm/`: as páginas de temporada que a lista de campeões liga e a
das datas de fundação dos clubes, `myanfound.html`; a tabela e as rodadas com a data; sem autores na MNL); ogol (competição
"liga-myanmar", jogos de 2010 em diante; os rótulos "2009", "2024" e "2025" são as temporadas 2009/10, 2023 e 2024/25,
`baixar_ogol.ROTULO`; `data/coleta/mya-1/ogol/` e `data/cache/ogol-mya-1/`); Wikipédia em inglês (os artigos da liga e
da Myanmar Premier League; os artigos das temporadas da MNL: a tabela, a matriz de resultados e as caixas de jogo,
"football box", com os autores dos gols, o estádio e o público, de 2013 em diante; os artigos dos clubes, em
`data/coleta/mya-1/wikipedia/clubes/`). Os artigos das temporadas da Premier League (2000, 2003 a 2008) copiam a tabela
da RSSSF e não são lidos.

**Clubes:** {n_cl}. Nome sem o patrocinador e sem o "FC"; na Premier League, o nome do ministério por extenso ("Ministry
of Energy"; a RSSSF usa também "Energy", "MOE"); "(Mianmar)" quando o nome já é de um clube de outro país (Ministry of
Commerce, Ministry of Transport, Royal FC); o exército é "Tatmadaw". Identidade pela regra D-29 a (motivos no
`coleta/mya-1/clubes_mya.py`): Shan United = Kanbawza (levado de Yangon para Taunggyi em 2009, com os 7 títulos juntos,
como a RSSSF e a Wikipédia contam); Yangon United = Air Bagan (fundado em 2007 como Air Bagan); Finance and Revenue =
Customs; Ayeyawady United = Delta United; Hantharwady United = Okkthar United; Rakhine United = Rakhapura United; Magwe =
Magway; Chinland = GFA; Sagaing United = Mahar United; Dagon Star United = Dagon; City Yangon = Horizon; Yangon City
Development Committee = YCDC = "Municipal" (2002/03 e 2003/04); Ministry of Communications, Posts and Telegraphs = "MAPT"
(a RSSSF pergunta "Municipal?", mas o YCDC está na mesma tabela); Myanmar Railways = MRT; Ruby Dragon = Padamya Naga.
Clubes à parte: Myawady (2009, do Ministério da Defesa) ≠ Tatmadaw ≠ Mawyawadi (2012); Banner ≠ Myanmar Railways (a RSSSF
diz "renamed or merged into MRT" em 2006, mas os dois estão na tabela de 2005/06); Yarmanya United (2024) ≠ Southern
Myanmar.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2017: os 5 jogos que faltavam ao Nay Pyi Taw, que
abandonou a liga, e o GFA x Yadanarbon); os jogos anulados ficam de fora (2020). Jogos: a RSSSF (com a data); o ogol em
2011 e 2012 (a RSSSF só tem a tabela). Correções com prova em `coleta/mya-1/explicacoes.py`. Classificação: a tabela
final da RSSSF, com o campeão em cima. 3 pontos por vitória em todas as edições com tabela. Autores dos gols: as caixas
de jogo da Wikipédia (2013 em diante; só nos jogos com o mesmo placar e com o autor de todos os gols) e a RSSSF (2002/03 e
2008/09, poucos jogos). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

**Regras comuns da Ásia (recado da revisão de 30/12/2026):** o dia com "?" da página fica, com "data incerta (a página:
25/08?)" (D-246; 2014, Manaw Myay x Zwekapin United); o jogo abandonado e completado depois ("[second half]") é um jogo
só, com a data do início e "suspenso em ... e completado em ..." (D-259; 2018, Yangon United x Hantharwady United, e
2024/25, Yadanarbon x ISPE); o abandonado e jogado de novo ("[replay]") fica com o de novo. Sem intervalo de datas
(D-228) na liga. Todas as edições são de fase única (a ordem não muda).

**Recado da revisão de 02/01/2027 (MYA1-001 a 003 e o código comum):** as grafias do mesmo jogador no mesmo clube e
temporada juntas (`importar.juntar_grafias_temporada` e `explicacoes.GRAFIAS`, 175 dos 182 pares; o nome mais
completo); o número de homônimo da Wikipédia fora do nome ("Nyi Nyi Aung (Hantharwady, n. 2)"); o artilheiro só com duas
fontes independentes (D-75): a Golden Boot da Wikipédia e o transfermarkt em 2017, 2019 e 2025/26, a soma dos gols com
autor (as caixas da Wikipédia) e o transfermarkt em 2022 e, pela D-324 (caso 3), em 2018 (o transfermarkt dá 17 ao
Mpande e ao Sylla; fica o Mpande com os 18 da soma, que cobre 98,7% dos gols); D-319: 2016 Southern Myanmar, 2018 Chinland e 2024/25 Rakhine United com a marca de rebaixado e a nota (ficaram
pela desistência de outro); a cidade de época do Shan United (o Kanbawza, em Yangon até 2008/09).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com todos os jogos); a tabela
da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol, os da matriz da Wikipédia e os das caixas de jogo.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor; sem cartões.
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
