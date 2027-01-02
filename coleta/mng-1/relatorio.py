"""Escreve o relatório da coleta (docs/coleta/mng-1.md) a partir do pacote e de data/coleta/mng-1/conferencia_detalhe.json.

Uso: python coleta/mng-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "mng-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "mng-1.md"

CABECALHO = """# Campeonato Mongol (1ª divisão) — coleta de dados

Gerado por `python coleta/mng-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/mng-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1955 a 2025/26, as 58 edições da lista de
campeões da RSSSF, `mongchamp.html`, de Neil Morrison e Andre Zlotkowski, atualizada em 10/11/2026). Campeão e vice: a
lista. Títulos: {titulos}.

- **National Championship, de 1955 a 1995 (27 edições):** só o campeão (e o vice, quando a lista dá). O pódio em 1970,
  1974, 1985, 1987 e 1989 e a final em 1987 e 1989 (as páginas da RSSSF da temporada). Os anos "not known" (1956 a 1963,
  1986, 1991 a 1993), "not held" (1965) e "not played?" (1977) não entram. A Wikipédia dá campeão para 1986
  (Nairamdal), 1991 (Sor), 1992 (Idsskh) e 1993 (Udriin-Od), sem outra fonte além da própria RSSSF, que diz "not known":
  ficam fora (decisão do Guilherme).
- **MFF League, de 1996 a 2025/26 (31 edições):** só os três primeiros em 1996 e de 1998 a 2002; tabela e jogos de 1997
  e de 2003 em diante (2004 e 2005 só com o mata-mata). Em fases: 1997, 2003 a 2011, 2013 e 2014 (fase regular ou
  grupos, depois o mata-mata), 2019 e 2025/26 (fase regular, depois o grupo do título e o de baixo, com os pontos
  levados). Tabela única: 2012, de 2015 a 2018 e de 2020 a 2024/25 (2022/23 a 2024/25 em três turnos).
- **2006 sem campeão** (decisão do Guilherme): a MFF não conta o título, disputado em duas fases de grupos de 4 por causa
  da reforma do único campo do país; o Khasiin Khulguud ganhou a final (2-2, 4-2 nos pênaltis), e a Wikipédia o conta
  como campeão.

**Fora do pacote:** a temporada de transição de 2026 (MFF Development League, decisão do Guilherme); as Spartakiadas de
1946 a 1961 e o campeonato da cidade de Ulaanbaatar; a copa (MFF Tsom / Federation Cup), a Supercopa, a National Cup das
províncias; a 2ª e a 3ª divisões; a repescagem contra a 2ª divisão; a Tiger League (amadora).

**Fontes:** RSSSF (`data/coleta/mng-1/rsssf/`, pasta `tablesm/`: as 38 páginas que a lista liga, com a temporada pelo
título: `mong2022.html` é a 2021/22 e `mong2026.html` a 2025/26; as rodadas com as datas de 2007 em diante; os autores
de todos os gols em 2003); ogol (competição "liga-mongolia", id 2627; jogos de 2011 em diante, menos 2016, que
o ogol não tem; a edição de cada temporada em `fontes.OGOL_ID`, pelas datas: os rótulos do seletor enganam, a "2015/16" é
a de 2015 e a "2018/19" a de 2019; `data/coleta/mng-1/ogol/` e `data/cache/ogol-mng-1/`); Wikipédia em inglês (o artigo
da liga, os 58 artigos das temporadas, com a tabela de 1997, 2003 e de 2006 em diante e a matriz de resultados em 1997,
2003, 2007, 2009, 2013 a 2017 e 2020; os artigos dos clubes, em `data/coleta/mng-1/wikipedia/clubes/`).

**Clubes:** {n_cl}, todos da Mongólia. Nome atual do clube, sem patrocinador e sem "FC" (o "FC" fica no FC Ulaanbaatar),
na grafia do artigo da Wikipédia ou, sem artigo, na da RSSSF. Identidade pela regra D-29 a (motivos no
`coleta/mng-1/clubes_mng.py`):
- Erchim = Khaan Khuns-Erchim (a fusão de 2020 com o Khaan Khuns Titem ficou com a história do Erchim: a RSSSF conta 13
  títulos "[includes Erchim]"; voltou a ser Erchim em 2024/25); o Khaan Khuns Titem de 2019 é outro clube;
- Ulaanbaataryn Unaganuud = Ulaanbaatar University = Ulaanbaatar DS (UBDES) = Ulaanbaatar IS = "UB College" (2007) =
  "Ulaanbaatar" (2006): o time da universidade, campeão de 2009; não é o FC Ulaanbaatar nem o Ulaanbaatar City (que
  comprou a vaga do Khangarid City em 2016: clube novo);
- SP Falcons = Selenge Press = Bulgan SP Falcons; Ulaanbaataryn Mazaalaynuud = Mazaalai; Khoromkhon = Bishrelt
  Khoromkhon; Central Stallions = Tuv Buganuud = Tuv Azarganuud; Brera Ilch = Erdenes Ilch = Bayanzurkh Sporting Ilch;
  Anduud City = Goyo; Sumida-Gepro = Gepro; New Mongol Bayangol = Bayangol FC; Khovdyn Khuleguud = Khovd (o Khovd
  Western é outro); Hunters = Hunters Mongolia;
- antigos: Khuch (a polícia, "aka Dynamo Ulan Bator") = "Strength" (Public Security Sports Association), vice de 1987;
  Khudulmur = "Labour Ulan Bator"; Sükhbaatar = o distrito Sükhbaatar de Ulaanbaatar ("Sukhe-Bator District"); Darkhan
  (o campeão de 1968, o "Darchan" de 2002 e o Darkhan de 2005 e 2006), Zamchin (1974, 1978 e 2006) e Udriin Od =
  Ordiin-Od = Odriin-Od: o mesmo nome na mesma cidade (a confirmar);
- separados, sem ligação conhecida: ITR Bank (1997) e ITI Bank-Bars (1999); Selenge CBB (1997) e SP Falcons; Erdenet Ninj
  (1997) e Khangarid; Bajangol (1999 e 2000) e New Mongol Bayangol; o Friendship Darkhan (a base militar soviética) e o
  Darkhan; os clubes antigos (Soyol, Aldar, Tengeriin Bugnuud, Ajilchin, October District, Idsskh) e os de hoje.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogos anulados de quem desistiu (2012, o
Mazaalaynuud; 2022/23, o Ulaanbaatar City; 2025/26, o SP Falcons) ficam fora, também os do ogol. Jogos: a RSSSF; o ogol
e a matriz da Wikipédia conferem. O mando: o da lista da RSSSF; nos pares com os dois jogos com o mesmo mandante na
lista (a RSSSF não diz o mando; em 1997 e 2007), o mando sai da matriz da Wikipédia quando ela bate com os placares.
Correções com prova em `coleta/mng-1/explicacoes.py` (`CONSERTA_TEXTO`, `EXTRAS`, `TABELA_RSSSF`). Classificação: a
tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, o mata-mata e depois cada fase, da última para a
primeira, e na mesma fase pelos pontos dela, o saldo e os gols pró (D-263, D-268; a fase de tabela única, pela ordem da
tabela; os números somam as fases de liga e de grupos), ou as tabelas finais dos grupos do título e de baixo (2019 e
2025/26); datas: o dia com "?" fica, com "data incerta (a página: 18/08?)" (D-246, 2003); o jogo sob o intervalo da
rodada fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228, 2010); nas edições só com o campeão ou o pódio, os clubes sem números. Pontos por vitória tirados da tabela (3 em
todas as temporadas com tabela). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (2003).

**Recado da revisão de 02/01/2027 (MNG1-001 a 003 e o código comum):** 2015, o Soyombiin Barsuud rebaixado (a 1st
League de 2016 da RSSSF o marca "[R]"); 2021/22, o BCH Lions com a marca de rebaixado e a nota (D-319: ficou pela
desistência ou exclusão do Athletic 220); 2024/25, rodada 10, o mando de 3 jogos pelo ogol e pelo Soccerway
(`explicacoes.MANDO`); 2007, a nota dos dois jogos do UB United no mesmo dia (`explicacoes.NOTA_JOGO`); 2010, o "lt" da
7ª rodada como vitória sem placar ("vit_v"); a ordem dos eliminados de grupos diferentes pela campanha toda (D-295; muda
só 2006, 7º e 8º); a grafia de letra trocada de 2003 (`explicacoes.GRAFIAS`).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (todas fecham, com as explicações de 1997 e 2008); a
tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol e contra a matriz da Wikipédia.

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
