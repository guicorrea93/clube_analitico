"""Monta o pacote do campeonato polonês (pol-1), 1921 a 2025/26, e o relatório docs/coleta/pol-1.md.

Três eras, três bases de jogos:
- torneios entre os campeões regionais (1921-1926, 1946 e 1947): a matriz da RSSSF (polhist.html), com o clube de cada
  linha casado pelos números com a tabela da Wikipédia (que traz o link do clube); as finais, o desempate de 1925 e o
  mata-mata de 1946 pelas fichas da Wikipédia; o grupo final de 1926 não tem os jogos em nenhuma fonte (fica a tabela);
- liga de 1927 a 1962: a matriz de resultados da Wikipédia (en), sem data nem rodada, conferida jogo a jogo com a matriz
  da RSSSF; o clube pelo alvo do link (clubes_pol.LINKS). Final de 1952 e play-offs de classificação de 1962 pela RSSSF;
- de 1962/63 em diante: o calendário do ogol (data, hora e rodada), o clube pelo código do ogol; conferido com a matriz da
  Wikipédia, a tabela e a matriz da RSSSF (até 2000/01) e o football-data (desde 2012/13).
Tabelas publicadas: Wikipédia (ordem oficial, punições, bônus) e RSSSF (polhist.html, até 2000/01). Campeões: RSSSF
(polchamp.html); artilheiros: RSSSF (poltops.html, com a grafia de polhist.html quando ela traz o nome). Data (até
2005/06), hora local, público e autores dos gols (desde 1988/89, menos 1990/91 a 1993/94): 90minut.pl (`aplicar_90minut`,
`autores_90`). Hora: PE-55, PE-57 e PE-64 (ver HORA_OGOL_MINIMO e a escolha da hora no laço das partidas).

Pontos: 2-1-0 até 1994/95, 3-1-0 depois. De 1986/87 a 1989/90, +1 ponto pela vitória por 3 gols ou mais e -1 pela derrota
por 3 ou mais (em `ajuste_pontos`). De 2013/14 a 2019/20, os pontos da fase regular divididos por dois antes dos grupos
(também em `ajuste_pontos`, pela tabela da Wikipédia).

Escopo (Guilherme, 25/11/2026): ver coleta/pol-1/edicoes.py.

Uso: python coleta/pol-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
sys.path.append(str(AQUI.parent / "gre-1"))   # leitor das fichas da Wikipédia, no fim da busca
import clubes_pol as clubes  # noqa: E402
import fuso  # noqa: E402
import casar_tabela  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_pol as rsssf  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import DADOS, RAIZ, TEMPORADAS, TORNEIOS, ano_fim, ano_inicio, nome_oficial, wiki_titulo  # noqa: E402
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "pol-1.md"
URL_HIST = "https://www.rsssf.org/tablesp/polhist.html"
DOIS, TRES = (2, 1, 0), (3, 1, 0)
N_HORA: Counter = Counter()   # de onde veio a hora local (PE-T1), para o relatório
# PE-55 (Guilherme, 25/12/2026): a hora do ogol só entra (onde falta a do 90minut) nas temporadas em que ela, convertida,
# bate com a do 90minut em 95% ou mais dos jogos conferidos (no mínimo 20 jogos). Antes de 2005/06 ela dá 1 hora a mais
# que a do 90minut em quase todos os jogos de 1999/00 a 2003/04 (o transfermarkt fica com o 90minut: 385 de 396 jogos de
# 2001/02 e 2003/04 iguais; conferência de 24/12/2026, PE-T1) e bate em 77% em 2004/05; de 1962/63 a 1998/99 o ogol só
# tem o 00:00 (hora desconhecida)
HORA_OGOL_MINIMO = 0.95
HORA_OGOL_CONFERIDOS = 20
TAXA_OGOL: dict[str, tuple[int, int]] = {}   # temporada -> (iguais, conferidos), para o relatório
N_GOLS: Counter = Counter()   # autores dos gols do 90minut, para o relatório


def aviso_hora_fora(fora: list[str], cidade: str) -> str:
    """Ocorrência da temporada (PE-T1): os jogos em que a hora do ogol, convertida, cai em outro dia; ficam sem hora."""
    return (f"{len(fora)} {'jogo fica' if len(fora) == 1 else 'jogos ficam'} sem hora: a do ogol (horário de Brasília), "
            f"convertida para a de {cidade}, cai no dia seguinte (hora desconhecida no ogol) — " + "; ".join(fora[:8])
            + (f"; e mais {len(fora) - 8}" if len(fora) > 8 else ""))

# torneios: (índice da seção da RSSSF, fase, grupo) e as fichas da Wikipédia (título da seção -> fase, grupo)
ESPEC_TORNEIO = {
    "1921": {"grupos": [(0, "Grupo final", None)]},
    "1922": {"grupos": [(0, "Grupos", "Grupo Sul"), (1, "Grupos", "Grupo Norte")], "final_rsssf": 2,
             "matriz_de": {0: 1, 1: 0}},   # a RSSSF trocou as matrizes dos dois grupos
    "1923": {"grupos": [(0, "Grupos", "Grupo Oeste"), (1, "Grupos", "Grupo Leste")],
             "fichas": {"Final matches": ("Final", None)}},
    "1925": {"grupos": [(0, "Grupos", "Grupo Norte"), (1, "Grupos", "Grupo Leste"), (2, "Grupos", "Grupo Sul"),
                        (3, "Grupo final", None)],
             "fichas": {"Southern Group": ("Desempate", "Grupo Sul")}},
    "1926": {"grupos": [(0, "Grupos", "Grupo Oeste"), (1, "Grupos", "Grupo Sul"), (2, "Grupos", "Grupo Norte"),
                        (3, "Grupo final", None)]},
    "1946": {"grupos": [(3, "Grupo final", None)],
             "fichas": {"Qualifying round": ("Preliminar", None), "First round": ("Oitavas de final", None),
                        "Second round": ("Quartas de final", None)}},
    "1947": {"grupos": [(0, "Grupos", "Grupo 1"), (1, "Grupos", "Grupo 2"), (2, "Grupos", "Grupo 3"),
                        (3, "Grupo final", None)]},
}
FORMATO_TORNEIO = {
    "1921": "torneio em turno e returno entre 5 campeões regionais",
    "1922": "dois grupos de 4 campeões regionais (turno e returno) e final de ida e volta entre os primeiros",
    "1923": "dois grupos de 4 campeões regionais (turno e returno) e final de ida e volta entre os primeiros, com jogo extra",
    "1925": "três grupos de 3 campeões regionais (turno e returno) e grupo final entre os primeiros",
    "1926": "três grupos de 3 campeões regionais (turno e returno) e grupo final entre os primeiros",
    "1946": "mata-mata em jogo único entre 18 campeões regionais (preliminar, oitavas e quartas de final) e grupo final "
            "de 4 (turno e returno)",
    "1947": "três grupos de campeões regionais (turno e returno) e grupo final entre os primeiros",
}
# ordem das fases na edição
ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Grupos": 1, "Preliminar": 1, "Oitavas de final": 2, "Quartas de final": 3,
               "Desempate": 4, "Grupo do título": 5, "Grupo de rebaixamento": 6, "Play-off de classificação": 7,
               "Grupo final": 8, "Final": 8, "Desempate da final": 9}
# temporadas da liga com mais de uma tabela: (fase, grupo) de cada matriz, na ordem do artigo
ESPEC_LIGA = {"1933": [("Grupos", "Grupo Leste"), ("Grupos", "Grupo Oeste"), ("Grupo do título", None),
                       ("Grupo de rebaixamento", None)],
              "1952": [("Grupos", "Grupo 1"), ("Grupos", "Grupo 2")],
              "1962": [("Grupos", "Grupo A"), ("Grupos", "Grupo B")]}
# jogos que nenhuma matriz tem: temporada -> [(fase, grupo, data, mandante, visitante, gols, gols, observação)]
# posição repetida: temporada -> {clube: posição}; o outro clube da mesma posição em POSICAO_DIVIDIDA_PAR (POL1-007:
# bronze dividido em 1922 e 1923, pela lista de medalhistas da Wikipédia polonesa)
POSICAO_DIVIDIDA = {"1922": {"ŁKS Łódź": 3}, "1923": {"Warta Poznań": 3}}
POSICAO_DIVIDIDA_PAR = {"1922": 3, "1923": 3}
EXTRAS = {"1952": [("Final", None, "1952-11-13", "Ruch Chorzów", "Polonia Bytom", 7, 0,
                    "final entre os primeiros dos grupos, 1º jogo; a RSSSF anota que um primeiro jogo (2-2) foi "
                    "interrompido aos 80 minutos pelas condições do campo"),
                   ("Final", None, "1952-11-16", "Polonia Bytom", "Ruch Chorzów", 0, 0,
                    "final entre os primeiros dos grupos, 2º jogo")]}
# jogo extra entre empatados em pontos: temporada -> [(data, mandante, visitante, gols, gols, observação)]
DESEMPATES = {"1948": [("1948-12-05", "Cracovia", "Wisła Cracóvia", 3, 1,
                        "jogo extra pelo título: Cracovia e Wisła terminaram empatadas em pontos (38) (RSSSF e Wikipédia)")]}
# jogos anulados (ficam fora do pacote): (temporada, mandante, visitante) -> motivo
ANULADOS = {
    ("1992/93", "ŁKS Łódź", "Olimpia Poznań"): "7-1 no campo, anulado pela federação por suspeita de manipulação",
    ("1992/93", "Wisła Cracóvia", "Legia Varsóvia"): "0-6 no campo, anulado pela federação por suspeita de manipulação",
}
# jogo decidido fora de campo ("DA" no ogol, sem placar) com o placar dado aqui: (temporada, mandante, visitante) -> ...
DECIDIDOS: dict[tuple, tuple] = {}
# jogo do ogol com data e placar errados, pelo código: id -> (data, gols, gols, motivo) (RC5-037)
CORRIGE_OGOL: dict[str, tuple] = {
    "1125259": ("2003-05-11", 3, 0, "o ogol dá 1-0 em 2002-05-11 (antes do início da temporada); data e placar do 90minut "
                "(3-0 em 11/05/2003), que fecham as tabelas da Wikipédia (Legia 61-29, Wisła Płock 29-38)"),
}
# título fora da ordem da liga: temporada -> (clube, motivo)
CAMPEAO_FORA = {"1951": ("Ruch Chorzów", "o título polonês foi para o vencedor da Copa da Polônia de 1950/51 (decisão da "
                                         "federação antes da temporada): o Ruch, 6º na liga; a Wisła venceu a liga")}
EXPLICACOES = {
    "1922": ["a Wikipédia polonesa dá Warta 23:6, Pogoń 37:6 e Ruch 6:38 (gols), como os jogos; a Wikipédia em inglês e a "
             "RSSSF dão 33:6, 37:8 e 8:38 (https://pl.wikipedia.org/wiki/Mistrzostwa_Polski_w_piłce_nożnej_(1922))"],
}
# clube que não está na temporada seguinte sem ter caído: (temporada, clube) -> motivo
NAO_REBAIXADOS = {
    ("1994/95", "Olimpia Poznań"): "fundiu-se com o Lechia Gdańsk (Olimpia/Lechia Gdańsk, que ficou com a vaga em 1995/96)",
    ("1994/95", "Sokół Pniewy"): "mudou-se para Tychy (Sokół Tychy, hoje GKS Tychy, que ficou com a vaga em 1995/96)",
    ("2005/06", "Amica Wronki"): "fundiu-se com o Lech Poznań depois da temporada (nota da tabela da Wikipédia)",
    ("2007/08", "Dyskobolia"): "fundiu-se com a Polonia Varsóvia, que ficou com a vaga em 2008/09",
}
# trava "pontos fora de ordem" do testar_carga (ordem.py, parecer de 26/12/2026): casos legítimos. Lido com ast, sem
# executar o importador; tem de ficar um dicionário literal.
EXCECOES_ORDEM = {
    ("2005/06", 15): "o Lech Poznań não pediu a licença para 2006/07 e foi posto em último (90minut.pl e Wikipédia en); o "
                     "Amica Wronki jogou 2006/07 com o nome do Lech",
    # (2008/09, o ŁKS Łódź 16º com 35 pontos: a observação "posto em último" já tira o caso da trava)
}
# parecer de 26/12/2026, item 2 (ordem oficial): onde a tabela da Wikipédia en não fecha com os jogos e a tabela do
# 90minut.pl (a fonte dela) fecha, vale a do 90minut: temporada -> (1ª posição do trecho, clubes na ordem, nota)
ORDEM_90MINUT = {
    "1988/89": (7, ["Widzew Łódź", "Jagiellonia Białystok", "Śląsk Wrocław"],
                "do 7º ao 9º pela tabela do 90minut.pl (liga585), que fecha com os jogos (ogol e 90minut): o Śląsk tem "
                "7-14-9 e 28 pontos (Pogoń 2-1 Śląsk em 24/06/1989); a Wikipédia en dá 7-15-8, 29 pontos, e o põe em 7º"),
}
# bônus da 1ª fase levado para os grupos finais que a tabela da Wikipédia en não traz (D-74; parecer de 26/12/2026,
# item 3): temporada -> {clube: bônus}. 2001/02: a metade dos pontos da 1ª fase, arredondada; as tabelas do 90minut.pl
# (liga41 e liga42) e da RSSSF (pol02, entre colchetes) concordam
BONUS_GRUPO = {
    "2001/02": {"Legia Varsóvia": 14, "Wisła Cracóvia": 14, "Amica Wronki": 12, "Polonia Varsóvia": 13,
                "Odra Wodzisław": 16, "GKS Katowice": 9, "Ruch Chorzów": 10, "Pogoń Szczecin": 12,
                "Górnik Zabrze": 6, "Widzew Łódź": 6, "Zagłębie Lubin": 9, "Dyskobolia": 8, "KSZO Ostrowiec": 8,
                "RKS Radomsko": 8, "Śląsk Wrocław": 9, "Stomil Olsztyn": 5},
}
# observação da linha da classificação, pelo motivo da queda ou da permanência (D-18; parecer de 26/12/2026, item 1):
# (temporada, clube) -> texto. Fonte: o texto da temporada na Wikipédia en.
OBS_CLASSIF = {
    ("2008/09", "ŁKS Łódź"): "posto em último e rebaixado: ficou sem a licença para 2009/10 por problemas financeiros "
                             "(em campo, 35 pontos)",
    ("2008/09", "Cracovia"): "ficaria na zona de queda em campo; ficou porque o ŁKS Łódź, sem licença, foi posto em último",
    ("2012/13", "Polonia Varsóvia"): "rebaixado fora de campo: ficou sem a licença da Ekstraklasa para 2013/14 por "
                                     "problemas financeiros (terminou em 6º)",
    ("2012/13", "Ruch Chorzów"): "rebaixado em campo (15º) e readmitido: ficou com a vaga da Polonia Varsóvia, sem licença",
}
# derrota para os dois (jogo não disputado, W.O. contra os dois): temporada -> [(mandante, visitante, motivo)]
DERROTA_DOIS = {"1934": [("Garbarnia Cracóvia", "ŁKS Łódź", "jogo não disputado; W.O. contra os dois (RSSSF)")]}

COMPETICAO = {
    "slug": "pol-1", "nome": "Campeonato Polonês", "nome_curto": "Polonês", "tipo": "liga", "nivel": 1,
    "pais": "POL", "pais_nome": "Polônia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Polonês", "menu_painel": "Polônia · 1ª divisão",
    "do_painel": "do Campeonato Polonês", "o_painel": "o Campeonato Polonês",
    "observacao": "Os 98 títulos poloneses que a federação (PZPN) reconhece: torneios entre os campeões regionais (1921-1926, "
                  "1946 e 1947) e a liga (Liga, I liga e Ekstraklasa) de 1927 a 1938 e desde 1948; 1962 só com a "
                  "primavera, na passagem para o calendário de outono a primavera. Não inclui 1920 (abandonado), 1924 (não "
                  "disputado), 1939 (interrompido pela guerra) nem as ligas municipais da guerra.",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + ["2026/27"])}


def pontos(t: str) -> tuple[int, int, int]:
    return DOIS if ano_inicio(t) < 1995 else TRES


def caixa_alta(s: str) -> bool:
    letras = [c for c in s if c.isalpha()]
    return bool(letras) and all(c.isupper() for c in letras)


# ------------------------------------------------------------------ fontes
def texto_wiki(t: str) -> str:
    return "\n".join(x.read_text(encoding="utf-8") for x in sorted((DADOS / "wikipedia").glob(f"{wiki_titulo(t)}*.wiki")))


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


# notas das células da matriz da Wikipédia (1927-1962), traduzidas
NOTAS_CELULA = {
    "Match awarded.": "resultado decidido fora de campo",
    "The match between Pogoń Lwów and Wisła Kraków was stopped after 85 minutes and was scored 3–0.":
        "jogo interrompido aos 85 minutos; resultado dado como 3-0",
    "Strzelec Siedlce withdrew in August 1934. The remaining ten games were rated 0:3 for the opponents.":
        "o Strzelec Siedlce desistiu em agosto de 1934; os dez jogos restantes foram dados como 0-3 para os adversários",
    "The match between Legia Warsaw and Pogoń Lwów was stopped at the score of 0–1 because a eliminated player refused to "
    "leave the field. It was scored 0–3.": "jogo interrompido com 0-1 porque um jogador expulso se recusou a sair de campo; "
                                           "resultado dado como 0-3",
    "The match between Śląsk Świętochłowice and Polonia Warsaw (originally finished 2–0) was rated with 3–0 win for home "
    "team.": "2-0 no campo; resultado dado como 3-0 para o mandante",
    "The match Garbarnia Kraków and Śląsk Świętochłowice was rated with 3–0 win for home team.":
        "resultado dado como 3-0 para o mandante",
    "The match between ŁKS Łódź and Polonia Bytom was stopped after 58 minutes due to riots and the score was 0–3.":
        "jogo interrompido aos 58 minutos por tumulto; resultado dado como 0-3",
}
AWD = re.compile(r"(?i)walk ?-?over|\bw\.?\s?o\b|awarded|rated|verified|forfeit")


def ler_wiki(t: str) -> dict:
    """Tabelas (clube pelo link, bônus das colunas OT somado), matrizes (blocos, com as notas das células) e fichas."""
    txt = texto_wiki(t)
    cod, vis = {}, {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, alvo.strip())
        vis.setdefault((nome or alvo).strip(), alvo.strip())

    def ident(alvo: str | None, nome: str) -> str:
        nome = (nome or "").replace("↑", "").strip()
        c = clubes.link(alvo) if alvo else None
        c = c or clubes.link(vis.get(nome)) or clubes.VISIVEIS.get(nome)
        if c is None:
            raise SystemExit(f"{t}: clube da Wikipédia sem cadastro: {nome} ({alvo})")
        return c

    tbs = []
    for tb in wiki_tabelas(txt):
        p = tb["params"]
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            x["nome"] = x["nome"].replace("↑", "").strip()
            x["clube"] = ident(m.group(1) if m else cod.get(x["codigo"]), x["nome"])
            ow, ol = _num(p.get(f"OTwin_{x['codigo']}")), _num(p.get(f"OTloss_{x['codigo']}"))
            x["bonus"] = 0
            if ow is not None or ol is not None:
                x["vitorias"] = (x["vitorias"] or 0) + (ow or 0)
                x["derrotas"] = (x["derrotas"] or 0) + (ol or 0)
                x["bonus"] = (ow or 0) - (ol or 0)
            x["ativo"] = x["vitorias"] is not None
        tb["bonus"] = any(k.startswith("OTwin_") for k in p)
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tbs.append(tb)
    blocos = []
    tm = re.sub(r"(?i)#invoke:\s*sports table", "#invoke:sports results", txt)
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bloco = tm[mm.start():_fecha(tm, mm.start())]
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", bloco, flags=re.I)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = dict(re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)", bloco))
        notas = {}
        for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco):
            notas[(a, b)] = re.split(r"\|\s*[\w ]+=", v)[0].strip()

        def nota(a, b):
            n = notas.get((a, b), "")
            k = tuple(n.split("_"))
            if len(k) == 2 and k in notas:
                n = notas[k]
            return limpar(n) or None
        jogos = []
        for (a, b), pl in g["jogos"].items():
            ma = ident(alvos.get(a) or cod.get(a), g["nomes"].get(a, a))
            mb = ident(alvos.get(b) or cod.get(b), g["nomes"].get(b, b))
            for gm, gv in pl:
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "nota": nota(a, b)})
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos})
    fichas = [f for f in wiki_gre.ler(txt)["jogos"] if f["fonte"] != "matriz"]
    for f in fichas:
        f["m"], f["v"] = ident(f["tm"], f["nm"]), ident(f["tv"], f["nv"])
    return {"tbs": tbs, "blocos": blocos, "fichas": fichas, "ident": ident}


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"pol1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
        if o["resultado"] in ("ADI", "ANU"):
            continue
        m = clubes.ogol(o["mandante_id"], t) or clubes.esd(o["mandante"])
        v = clubes.ogol(o["visitante_id"], t) or clubes.esd(o["visitante"])
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        res.append({"data": o["data"], "hora": None, "hora_ogol": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"],
                    "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"], "rodada": int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "etapa": o["fase"] or "", **({"obs": f"data e placar corrigidos: {corr[3]}"} if corr else {})})
    return res


def football_data() -> dict[str, list[dict]]:
    res = defaultdict(list)
    with open(DADOS / "football-data" / "POL.csv", encoding="utf-8-sig") as f:
        for x in csv.DictReader(f):
            if not x.get("HG"):
                continue
            a, b = x["Season"].split("/")
            d, mth, y = x["Date"].split("/")
            res[f"{a}/{b[-2:]}"].append({"data": f"{y if len(y) == 4 else '20' + y}-{mth}-{d}", "m": clubes.esd(x["Home"]),
                                         "v": clubes.esd(x["Away"]), "nm": x["Home"], "nv": x["Away"],
                                         "gm": int(x["HG"]), "gv": int(x["AG"]), "hora": x.get("Time") or None})
    return res


def campeoes_rsssf() -> dict[str, str]:
    t = rsssf.texto(DADOS / "rsssf" / "polchamp.html")
    return {m.group(1): m.group(2).strip() for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+([^\s\d\[].*?)\s*(?:\[\d+\])?\s*$", t, re.M)}


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts, bonus: bool = False) -> dict[str, list[int]]:
    """J V E D GP GC Pts Bônus (os pontos sem o bônus)."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j.get("dois"):   # derrota para os dois: um jogo e uma derrota para cada, sem gols
            for c in (j["m"], j["v"]):
                t[c][0] += 1
                t[c][3] += 1
            continue
        if j["gm"] is None:
            continue
        for c, gp, gc in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
            x = t[c]
            x[0] += 1; x[4] += gp; x[5] += gc
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += pts[k - 1]
            if bonus and abs(gp - gc) >= 3:
                x[7] += 1 if gp > gc else -1
    return t


def ordenar(t, ajuste, criterio, jogos, pts, bonus=False) -> list[str]:
    def p(c):
        return t[c][6] + t[c][7] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, *_ = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        return (-(gp - gc), -gp)
    if criterio != "confronto":
        return sorted(sorted(t), key=lambda c: (-p(c), *geral(c)))
    grupos = defaultdict(list)
    for c in sorted(t):
        grupos[p(c)].append(c)
    res = []
    for pt in sorted(grupos, reverse=True):
        g = grupos[pt]
        if len(g) > 1:
            mini = calcular([j for j in jogos if j["m"] in g and j["v"] in g], pts, bonus)
            g.sort(key=lambda c: (-(mini[c][6] + mini[c][7]), -(mini[c][4] - mini[c][5]), *geral(c)))
        else:
            g.sort(key=geral)
        res += g
    return res


def pub_wiki(x: dict, pts) -> list[int]:
    v, e, d = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], pts[0] * v + pts[1] * e + (x["ajuste"] or 0) + x["bonus"]]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


def casar_rs(rs: list[dict], tb: dict, pts) -> list[dict] | None:
    """Linhas da RSSSF com o clube da linha da Wikipédia: pelo nome, depois pelos números iguais (V, E, D, GP, GC) quando
    só uma linha os tem; nunca pela posição (POL1-002: em 1993/94 a posição casava a tabela da II liga). None se alguma
    linha fica sem par."""
    return casar_tabela.casar(rs, tb["ativos"], lambda n: {clubes.esd(n)} if clubes.esd(n) else set(),
                              lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6])


def melhor_rs(secs: list[dict], tb: dict, pts, usadas: set) -> list[dict] | None:
    melhor, nota = None, -1
    for k, s in enumerate(secs):
        if k in usadas or len(s["tabela"]) != len(tb["ativos"]):
            continue
        r = casar_rs(s["tabela"], tb, pts)
        if r is None:
            continue
        por_clube = {y["clube"]: y for y in tb["ativos"]}
        n = sum(pub_rs(x)[1:6] == pub_wiki(por_clube[x["clube"]], pts)[1:6] for x in r)
        if n > nota:
            melhor, nota = (k, r), n
    if melhor is None:
        return None
    usadas.add(melhor[0])
    return melhor[1]


def jogos_rs(linhas: list[dict], wo: int, fase: str, grupo: str | None) -> list[dict]:
    res = []
    for g in rsssf.jogos_da_matriz(linhas):
        gm, gv = (wo, 0) if g["wo"] and g["gm"] > g["gv"] else (0, wo) if g["wo"] else (g["gm"], g["gv"])
        res.append({"m": linhas[g["i"]]["clube"], "v": linhas[g["k"]]["clube"], "nm": linhas[g["i"]]["nome"],
                    "nv": linhas[g["k"]]["nome"], "gm": gm, "gv": gv, "fase": fase, "grupo": grupo, "rodada": None,
                    "data": None, "hora": None, "fonte": "RSSSF (matriz)", "fonte_id": None,
                    "especial": "awd" if g["wo"] else None,
                    "obs": f"W.O. ({gm}-{gv}, placar da tabela da RSSSF)" if g["wo"] else None})
    return res


def da_ficha(f: dict, fase: str, grupo: str | None, obs: str | None = None) -> dict:
    return {"m": f["m"], "v": f["v"], "nm": f["nm"], "nv": f["nv"], "gm": f["gm"], "gv": f["gv"], "fase": fase, "grupo": grupo,
            "rodada": None, "data": f["data"], "hora": None, "fonte": "Wikipédia (ficha)", "fonte_id": None, "especial": None,
            "obs": obs}


def da_matriz(j: dict, fase: str, grupo: str | None) -> dict:
    x = {"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": fase, "grupo": grupo,
         "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None, "especial": None,
         "obs": None}
    if j["nota"]:
        if j["nota"] not in NOTAS_CELULA:
            raise SystemExit(f"nota da matriz da Wikipédia sem tradução: {j['nota']!r}")
        x["especial"] = "awd"   # todas as notas das matrizes são de resultado dado fora de campo
        x["obs"] = NOTAS_CELULA[j["nota"]] + " (nota da matriz da Wikipédia)"
    return x


# ------------------------------------------------------------------ eras
def torneio(t: str, W: dict, secs: list[dict], pts, ocorr: list[str]) -> dict:
    esp = ESPEC_TORNEIO[t]
    etapas, jogos, livres = [], [], list(W["tbs"])
    for idx, fase, grupo in esp["grupos"]:
        s = secs[idx]
        cand = [tb for tb in livres if len(tb["ativos"]) == len(s["tabela"]) and casar_rs(s["tabela"], tb, pts)]
        tb = max(cand, key=lambda tb: sum(pub_rs(x)[1:6] == pub_wiki(y, pts)[1:6] for x, y in zip(s["tabela"], tb["ativos"])),
                 default=None)
        if tb is None:
            raise SystemExit(f"{t}: tabela da RSSSF ({s['titulo']}) sem a da Wikipédia")
        livres.remove(tb)
        linhas = casar_rs(s["tabela"], tb, pts)
        if idx in esp.get("matriz_de", {}):
            outra = secs[esp["matriz_de"][idx]]["tabela"]
            linhas = [dict(x, celulas=y["celulas"]) for x, y in zip(linhas, outra)]
            ocorr.append(f"{grupo}: a matriz da RSSSF está trocada com a do outro grupo (a nota dela sobre Ruch x Cracovia, 2-8 e "
                         f"0-7, está na matriz do outro grupo); os jogos vêm da matriz certa, linha a linha pela posição; com "
                         f"isso, os números fecham com as tabelas da Wikipédia polonesa")
        js = []
        if any(x["celulas"] for x in linhas):
            def dist(js_):
                c = calcular(js_, pts)
                return sum(abs(c[x["clube"]][q] - pub_rs(x)[q]) for x in linhas for q in (4, 5))
            js = min((jogos_rs(linhas, wo, fase, grupo) for wo in (3, 5)), key=dist)
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": linhas, "jogos": js, "base": [], "sem_jogos": not js})
        jogos += js
    for f in W["fichas"]:
        sec = f["secao"][-1] if f["secao"] else ""
        if sec not in esp.get("fichas", {}):
            continue
        fase, grupo = esp["fichas"][sec]
        obs = None
        if fase == "Desempate":
            obs = f"jogo extra{(' ' + f['extra']) if f['extra'] else ''} (campo neutro): empate em pontos no {grupo}"
            obs = obs.replace("in Lwów", "em Lwów")
        j = da_ficha(f, fase, grupo, obs)
        jogos.append(j)
    if t == "1923":   # a final terminou com uma vitória para cada lado: o 3º jogo decidiu
        finais = [j for j in jogos if j["fase"] == "Final"]
        finais[2]["fase"] = "Desempate da final"
        finais[2]["obs"] = "3º jogo da final: Pogoń e Wisła venceram um jogo cada"
    if "final_rsssf" in esp:
        for k, x in enumerate(secs[esp["final_rsssf"]]["jogos"], 1):
            m, v = clubes.esd(x["m"]), clubes.esd(x["v"])
            jogos.append({"m": m, "v": v, "nm": x["m"], "nv": x["v"], "gm": x["gm"], "gv": x["gv"], "fase": "Final", "grupo": None,
                          "rodada": None, "data": None, "hora": None, "fonte": "RSSSF", "fonte_id": None, "especial": None,
                          "obs": f"final entre os primeiros dos grupos, {k}º jogo"})
    # ordem final: o grupo final (ou a final), depois os outros pela posição no grupo
    ordem = []
    fin = next((e for e in etapas if e["fase"] == "Grupo final"), None)
    if fin:
        ordem = [x["clube"] for x in fin["tb"]["ativos"]]
    finais = [j for j in jogos if j["fase"] in ("Final", "Desempate da final")]
    if finais:
        des = [j for j in finais if j["fase"] == "Desempate da final"]
        tot = calcular(finais, pts)
        if des:
            d = des[0]
            venc = d["m"] if d["gm"] > d["gv"] else d["v"]
        else:
            venc = max(tot, key=lambda c: (tot[c][6], tot[c][4] - tot[c][5]))
        ordem = [venc, next(c for c in tot if c != venc)]
    ko = {"Preliminar": 3, "Oitavas de final": 2, "Quartas de final": 1}
    grupos = [e for e in etapas if e["fase"] == "Grupos"]
    resto = []
    for e in grupos:
        calc = calcular(e["jogos"], pts)
        for x in e["tb"]["ativos"]:
            if x["clube"] not in ordem:
                p = calc[x["clube"]] if e["jogos"] else pub_wiki(x, pts) + [0]
                resto.append((x["posicao"], -(p[6] + p[7] if len(p) > 7 else p[6]), -(p[4] - p[5]), -p[4], x["clube"]))
    ordem += [c for *_, c in sorted(resto)]
    perdedores = []
    for j in jogos:
        if j["fase"] in ko:
            perd = j["v"] if j["gm"] > j["gv"] else j["m"]
            perdedores.append((-ko[j["fase"]], len(perdedores), perd))
    ordem += [c for *_, c in sorted(perdedores, key=lambda x: (-x[0], x[1])) if c not in ordem]
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": FORMATO_TORNEIO[t],
            "fonte_ordem": "Wikipédia e RSSSF (grupo final ou final, depois a posição no grupo" +
                           ("; no mata-mata, a fase em que caiu)" if t == "1946" else ")"),
            "numeros": "todos"}


def liga_antiga(t: str, W: dict, secs: list[dict], pts, ocorr: list[str]) -> dict:
    nomes = ESPEC_LIGA.get(t, [("Liga", None)])
    etapas, livres, usadas = [], [tb for tb in W["tbs"] if tb["ativos"]], set()
    for b in W["blocos"]:
        tb = next((tb for tb in livres if {x["clube"] for x in tb["ativos"]} == b["clubes"]), None)
        if tb is None:
            ocorr.append(f"matriz da Wikipédia sem tabela de mesmos clubes, fora do pacote: {sorted(b['clubes'])}")
            continue
        livres.remove(tb)
        fase, grupo = nomes[len(etapas)]
        js = [da_matriz(j, fase, grupo) for j in b["jogos"]]
        rs = melhor_rs(secs, tb, pts, usadas)
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": rs, "jogos": js, "base": [], "sem_jogos": False})
    for tb in livres:
        ocorr.append(f"tabela da Wikipédia sem matriz (play-off contra clubes da 2ª divisão), fora do pacote: "
                     f"{[x['clube'] for x in tb['ativos']]}")
    if t == "1933":   # grupos finais: a conferência vê se os pontos da 1ª fase contam (não contam)
        primeira = etapas[0]["jogos"] + etapas[1]["jogos"]
        for e in etapas[2:]:
            cs = {x["clube"] for x in e["tb"]["ativos"]}
            e["base"] = [j for j in primeira if j["m"] in cs or j["v"] in cs]
    # matriz da RSSSF: conferência jogo a jogo; o placar dela fica quando só ele fecha com as tabelas
    for e in etapas:
        if not e["rs"] or not all(len(x["celulas"]) == len(e["rs"]) for x in e["rs"]):
            if e["rs"]:
                ocorr.append(f"sem a matriz da RSSSF{(' do ' + e['grupo']) if e['grupo'] else ''} para conferir os jogos")
            continue
        mz = {}
        for g in rsssf.jogos_da_matriz(e["rs"]):
            mz[(e["rs"][g["i"]]["clube"], e["rs"][g["k"]]["clube"])] = (g["gm"], g["gv"], g["wo"])
        pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}, {x["clube"]: pub_rs(x)[:6] for x in e["rs"]}]

        def distancia(cs):
            c_ = calcular(e["jogos"], pts)
            return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs for q in range(6))
        for j in e["jogos"]:
            r = mz.get((j["m"], j["v"]))
            if r is None or (r[0], r[1]) == (j["gm"], j["gv"]) or r[2] or j["especial"]:
                continue
            antes = distancia((j["m"], j["v"]))
            velho = (j["gm"], j["gv"])
            j["gm"], j["gv"] = r[0], r[1]
            if distancia((j["m"], j["v"])) < antes:
                j["obs"] = (f"placar da matriz da RSSSF; a da Wikipédia dá {velho[0]}-{velho[1]}, que fecha pior com as "
                            f"tabelas")
                ocorr.append(f"{j['m']} x {j['v']}: fica {r[0]}-{r[1]} (RSSSF); a matriz da Wikipédia dá {velho[0]}-{velho[1]}, "
                             f"que fecha pior com as tabelas")
            else:
                j["gm"], j["gv"] = velho
                ocorr.append(f"{j['m']} x {j['v']}: a matriz da RSSSF dá {r[0]}-{r[1]}; fica {velho[0]}-{velho[1]} (Wikipédia), "
                             f"que fecha melhor ou igual com as tabelas")
    for m, v, motivo in DERROTA_DOIS.get(t, []):
        etapas[0]["jogos"].append({"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": etapas[0]["fase"],
                                   "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "RSSSF", "fonte_id": None,
                                   "especial": "awd", "obs": f"derrota para os dois: {motivo}", "dois": True})
        ocorr.append(f"{m} x {v}: derrota para os dois ({motivo})")
    jogos = [j for e in etapas for j in e["jogos"]]
    extra = []
    for fase, grupo, data, m, v, gm, gv, obs in EXTRAS.get(t, []):
        extra.append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase, "grupo": grupo, "rodada": None,
                      "data": data, "hora": None, "fonte": "RSSSF e Wikipédia", "fonte_id": None, "especial": None, "obs": obs})
    for data, m, v, gm, gv, obs in DESEMPATES.get(t, []):
        extra.append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": "Desempate", "grupo": None, "rodada": None,
                      "data": data, "hora": None, "fonte": "RSSSF e Wikipédia", "fonte_id": None, "especial": None, "obs": obs})
    ordem, fonte_ordem, formato = None, "Wikipédia (ordem oficial)", "pontos corridos (turno e returno)"
    if t == "1962":   # play-offs de classificação: 1º contra 1º, 2º contra 2º...; o vencedor em caixa alta na RSSSF
        pares = {}
        for s in secs:
            if "playoff" not in s["titulo"].lower():
                continue
            for x in s["jogos"]:
                m, v = clubes.esd(x["m"]), clubes.esd(x["v"])
                par = pares.setdefault(frozenset((m, v)), {"jogos": [], "venc": None})
                par["jogos"].append((x, m, v))
                for nome, c in ((x["m"], m), (x["v"], v)):
                    if caixa_alta(nome):
                        par["venc"] = c
        ordem = []
        for k, par in enumerate(pares.values()):
            lugar = 2 * k + 1
            for n, (x, m, v) in enumerate(par["jogos"], 1):
                extra.append({"m": m, "v": v, "nm": x["m"].title(), "nv": x["v"].title(), "gm": x["gm"], "gv": x["gv"],
                              "fase": "Play-off de classificação", "grupo": f"{lugar}º lugar", "rodada": None, "data": None,
                              "hora": None, "fonte": "RSSSF", "fonte_id": None, "especial": None,
                              "obs": f"disputa do {lugar}º lugar, {n}º jogo"})
            venc = par["venc"]
            ordem += [venc, next(c for c in {m for _, m, v in par["jogos"]} | {v for _, m, v in par["jogos"]} if c != venc)]
        fonte_ordem = "RSSSF (play-offs de classificação)"
        formato = "dois grupos de 7 (turno e returno) e play-offs de classificação de ida e volta entre os de mesma posição"
    elif t == "1952":
        tot = calcular(extra, pts)
        venc = max(tot, key=lambda c: (tot[c][6], tot[c][4] - tot[c][5]))
        ordem = [venc, next(c for c in tot if c != venc)]
        resto = []
        for e in etapas:
            calc = calcular(e["jogos"], pts)
            do_campeao = venc in {x["clube"] for x in e["tb"]["ativos"]}
            for x in e["tb"]["ativos"]:
                if x["clube"] not in ordem:
                    p = calc[x["clube"]]
                    # na mesma posição de grupo, primeiro o clube do grupo do campeão (POL1-001: a Wikipédia polonesa,
                    # "miejsca 1, 3, 5, 7, 9, 11 zajęły kluby z grupy zwycięzcy finału"; Cracovia 3ª)
                    resto.append((x["posicao"], 0 if do_campeao else 1, -p[6], -(p[4] - p[5]), -p[4], x["clube"]))
        ordem += [c for *_, c in sorted(resto)]
        fonte_ordem = "RSSSF e Wikipédia (final entre os primeiros dos grupos; depois a posição no grupo)"
        formato = "dois grupos de 6 (turno e returno) e final de ida e volta entre os primeiros"
    elif t == "1933":
        ordem = [x["clube"] for e in etapas[2:] for x in e["tb"]["ativos"]]
        fonte_ordem = "Wikipédia (grupo do título, depois grupo de rebaixamento)"
        formato = ("dois grupos regionais de 6 (turno e returno), depois grupo do título e grupo de rebaixamento de 6 (turno "
                   "e returno)")
    return {"etapas": etapas, "jogos": jogos + extra, "ordem": ordem, "formato": formato + "; sem datas (só a matriz de "
            "resultados)", "fonte_ordem": fonte_ordem, "numeros": "todos" if t in ("1952", "1962") else None}


def liga_ogol(t: str, W: dict, jogos: list[dict], pts, ocorr: list[str]) -> dict:
    tbs = [tb for tb in W["tbs"] if tb["ativos"]]
    liga = {x["clube"] for tb in tbs for x in tb["ativos"]}
    fora = [j for j in jogos if not {j["m"], j["v"]} <= liga]
    for j in fora:
        ocorr.append(f"jogo com clube de fora da liga, fora do pacote: {j['m']} x {j['v']} ({j['data']}, {j['ogol']['resultado']})")
    jogos = [j for j in jogos if j not in fora]
    for j in list(jogos):
        if (t, j["m"], j["v"]) in ANULADOS:
            ocorr.append(f"{j['m']} x {j['v']} ({j['data']}, {j['gm']}-{j['gv']} no ogol): fora do pacote — "
                         f"{ANULADOS[(t, j['m'], j['v'])]}")
            jogos.remove(j)
    if len(tbs) == 1:
        e = {"fase": "Liga", "grupo": None, "tb": tbs[0], "rs": None, "jogos": jogos, "base": [], "sem_jogos": False}
        return {"etapas": [e], "jogos": jogos, "ordem": None, "formato": "pontos corridos (turno e returno)",
                "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None}
    regular = [j for j in jogos if j["rodada"]]
    resto = [j for j in jogos if not j["rodada"]]
    etapas = []
    if t == "2001/02":
        fases1 = [("Grupos", "Grupo A"), ("Grupos", "Grupo B")]
        tb1, tb2 = tbs[:2], tbs[2:]
    else:
        maior = max(tbs, key=lambda tb: len(tb["ativos"]))
        tb1, tb2 = [maior], [tb for tb in tbs if tb is not maior]
        fases1 = [("Fase regular", None)]
    for (fase, grupo), tb in zip(fases1, tb1):
        cs = {x["clube"] for x in tb["ativos"]}
        js = [j for j in regular if {j["m"], j["v"]} <= cs]
        for j in js:
            j["fase"], j["grupo"] = fase, grupo
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False})
    primeiro = tb1[0]["ativos"][0]["clube"] if len(tb1) == 1 else None
    for tb in tb2:
        cs = {x["clube"] for x in tb["ativos"]}
        tit = (primeiro in cs) if primeiro else (tb is tb2[0])
        fase = "Grupo do título" if tit else "Grupo de rebaixamento"
        js = [j for j in resto if {j["m"], j["v"]} <= cs]
        for j in js:
            j["fase"] = fase
        base = [j for j in regular if j["m"] in cs or j["v"] in cs]
        etapas.append({"fase": fase, "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": False})
    sobra = [j for j in jogos if not any(j in e["jogos"] for e in etapas)]
    for j in sobra:
        ocorr.append(f"jogo sem fase, fora do pacote: {j['m']} x {j['v']} ({j['data']})")
    jogos = [j for e in etapas for j in e["jogos"]]
    ordem = [x["clube"] for e in etapas if e["fase"] == "Grupo do título" for x in e["tb"]["ativos"]] + \
            [x["clube"] for e in etapas if e["fase"] == "Grupo de rebaixamento" for x in e["tb"]["ativos"]]
    if t == "2001/02":
        formato = "dois grupos de 8 (turno e returno), depois grupo do título e grupo de rebaixamento de 8 (turno e returno)"
    else:
        formato = ("fase regular em turno e returno e grupos do título e de rebaixamento em turno único, com os pontos da "
                   "fase regular divididos por dois")
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois grupo de rebaixamento)", "numeros": None}


# ------------------------------------------------------------------ artilheiros
def _dobra(s: str) -> str:
    return unicodedata.normalize("NFKD", s.replace("ł", "l").replace("Ł", "L")).encode("ascii", "ignore").decode().lower()


def _nome(s: str) -> str:
    return " ".join("-".join(p.capitalize() if p.isupper() and len(p) > 1 else p for p in w.split("-")) for w in s.split())


# POL1-006: a lista de artilheiros da RSSSF (poltops) erra por 1 gol; o bloco da temporada na própria RSSSF (polhist) e a
# página da temporada na Wikipédia polonesa concordam. (temporada, jogador) -> gols
CORRIGE_ARTILHEIRO = {("1934", "Ernest Wilimowski"): 34, ("1950", "Teodor Anioła"): 21, ("1981/82", "Grzegorz Kapica"): 15}


def artilheiros(hist: dict[str, str], ocorr) -> list[dict]:
    """poltops.html: "1922 - Waclaw KUCHAR (Pogon Lwow) - 21", empates em linhas de continuação; o ano depois de 1962 é o
    do fim da temporada. A grafia com acentos vem do bloco da temporada em polhist.html, quando ele traz o nome."""
    linhas, atual = [], None
    for l in rsssf.texto(DADOS / "rsssf" / "poltops.html").split("\n"):
        l = l.replace("\x96", "-")   # travessão do Windows-1252 no meio do texto
        m = re.match(r"^(\d{4})\s*-?\s+(\S.*)$", l)
        if m:
            atual = [int(m.group(1)), m.group(2)]
            linhas.append(atual)
        elif atual and re.match(r"^\s{4,}\S", l):
            atual[1] += " " + l.strip()
        else:
            atual = None
    res = []
    for ano, txt in linhas:
        t = str(ano) if ano <= 1962 else f"{ano - 1}/{str(ano)[-2:]}"
        if t not in TEMPORADAS:
            continue
        g = re.search(r"[-\s](\d+)\s*(?:\+\s*\d+ annulled)?\s*(\[[^\]]*\])?\s*$", txt)
        if not g:
            continue
        corpo = txt[:g.start()]
        bloco = hist.get(t, "")
        grafias = {_dobra(f"{a} {b}"): f"{a} {b}" for a, b in
                   re.findall(r"([A-ZÀ-ÝĄĆĘŁŃÓŚŹŻ][a-zà-ÿąćęłńóśźż]+)\s+([A-ZÀ-ÝĄĆĘŁŃÓŚŹŻ][A-Za-zÀ-ÿĄĆĘŁŃÓŚŹŻąćęłńóśźż-]+)", bloco)}
        for nome, clube_txt in re.findall(r"([^,()]+?)\s*\(([^)]*)\)", corpo):
            nome = nome.strip().lstrip(",- ").strip()
            nome = _nome(grafias.get(_dobra(nome), nome))
            nome = {"Carlitos Daniel Lopez": "Carlitos"}.get(nome, nome)
            c = clubes.esd(clube_txt)
            if c is None:
                ocorr[t].append(f"artilheiro com clube sem cadastro na lista da RSSSF: {nome} ({clube_txt})")
            gols = int(g.group(1))
            fonte = "RSSSF (tablesp/poltops.html" + ("; só a fase final)" if t in ("1946", "1947") else ")")
            if (t, nome) in CORRIGE_ARTILHEIRO:   # POL1-006
                gols = CORRIGE_ARTILHEIRO[(t, nome)]
                fonte = f"RSSSF (tablesp/polhist.html) e Wikipédia pl (temporada); a lista poltops dá {g.group(1)}"
                ocorr[t].append(f"artilheiro {nome}: {gols} gols pela RSSSF (polhist) e pela Wikipédia pl; a lista poltops "
                                f"dá {g.group(1)} (revisão POL1-006)")
            res.append({"temporada": t, "jogador": nome, "clube": clubes.exibicao(c) if c else None, "gols": gols,
                        "fonte": fonte})
    return res


def _dobra_nome(s: str) -> str:
    return _dobra(s.replace("æ", "ae").replace("Æ", "Ae").replace("ø", "o").replace("Ø", "O").replace("đ", "d"))


def conferir_artilheiros(tab: dict, ocorr) -> None:
    """Artilheiros da RSSSF x autores dos gols do 90minut (sem os gols contra), nas temporadas com autores: a grafia do
    90minut (com os diacríticos, "Paweł Brożek") fica quando o nome dobrado é o mesmo no mesmo clube; a diferença de gols
    vai para as ocorrências da temporada (duas fontes, sem a 3ª: fica o número da RSSSF)."""
    temp = {p["id"]: p["temporada"] for p in tab["partidas"]}
    cont = defaultdict(Counter)
    grafia = {}
    for g in tab["gols"]:
        if g["tipo"] != "contra":
            k = (temp[g["partida_id"]], g["clube"], _dobra_nome(g["jogador"]))
            cont[k[0]][k[1:]] += 1
            grafia[k] = g["jogador"]
    for a in tab["artilheiros"]:
        t = a["temporada"]
        if t not in cont or not a["clube"]:
            continue
        k = (a["clube"], _dobra_nome(a["jogador"]))
        if (t, *k) in grafia:
            a["jogador"] = grafia[(t, *k)]
        n = cont[t].get(k, 0)
        if n != a["gols"]:
            ocorr[t].append(f"artilheiro {a['jogador']} ({a['clube']}): {a['gols']} gols pela RSSSF; os autores do 90minut dão "
                            f"{n} (fica o número da RSSSF; falta uma 3ª fonte)")


# ------------------------------------------------------------------ 90minut
DATAS_90MINUT_ATE = "2005/06"   # até aqui a data do 90minut vale sobre a do ogol (POL1-003; o ogol põe o sábado da rodada)


# POL1-002: nome de outro clube que o ogol mostra para o ŁKS Łódź de 1971/72 a 1985/86 (o LKS Nędza é outro clube);
# fica fora dos nomes das fontes, para uma coleta futura não juntar os dois
NOME_ERRADO_OGOL = {"LKS Nedza"}


# ------------------------------------------------------------------ autores dos gols (90minut)
# Etapa 4 das pendências (25/12/2026): a página da liga do 90minut traz, na linha de baixo de cada jogo, os autores dos
# gols ("Robert Warzycha 30 - Ryszard Tarasiewicz 87": os do mandante, " - ", os do visitante; "(k)" pênalti, "(s)" gol
# contra, no lado de quem ganhou o gol). É o mesmo texto da ficha do jogo (mecz.php), conferido numa amostra; as notas
# (pênalti perdido, jogo decidido fora de campo, estádio) vêm em outras linhas. O site só tem os autores desde 1988/89, e
# de 1990/91 a 1993/94 não tem as fichas (nem os autores); de 1927 a 1962 não tem os autores (POL1-004, não é erro).
AUTORES_90MINUT_DESDE = "1988/89"
_ITEM_90 = re.compile(r"^(?:(?P<nome>\D.*?) )?(?P<min>\d{1,3})(?:\s*\+\s*(?P<ac>\d{1,2}))?(?: \((?P<t>[ks])\))?$")
TIPO_90 = {"k": "penalti", "s": "contra"}


def _lado_90(txt: str) -> list[tuple] | None:
    """"Tomasz Frankowski 31, 43, Maciej Żurawski 68, 84 (k)" -> [(nome, minuto, acréscimo, tipo)]; None fora da forma."""
    gols, nome = [], None
    for item in txt.split(", "):
        m = _ITEM_90.match(item.strip())
        if not m:
            return None
        nome = m.group("nome").strip() if m.group("nome") else nome
        if not nome or not 1 <= int(m.group("min")) <= 130:
            return None
        gols.append((nome, int(m.group("min")), int(m.group("ac")) if m.group("ac") else None,
                     TIPO_90.get(m.group("t"), "normal")))
    return gols


def _linha_90(txt: str) -> list[list[tuple]] | None:
    partes = [_lado_90(p) for p in txt.split(" - ")]
    return partes if len(partes) <= 2 and all(p is not None for p in partes) else None


def autores_90(linhas: list[str], gm: int, gv: int) -> tuple[list[tuple] | None, str | None]:
    """Gols de um jogo pela linha do 90minut: ([(lado, nome, minuto, acréscimo, tipo)], None) quando a soma de cada lado
    fecha com o placar; (None, motivo) quando não fecha ou a linha não tem a forma de autores."""
    if gm + gv == 0:
        return [], None
    cand = [(l, _linha_90(l)) for l in linhas]
    cand = [(l, p) for l, p in cand if p is not None]
    notas = [l for l in linhas if all(l != c for c, _ in cand)]
    nota = f"; nota do 90minut: \"{notas[0][:120]}\"" if notas else ""
    if not cand:
        return None, "sem a linha dos autores no 90minut" + nota
    if len(cand) > 1:
        return None, "duas linhas de autores no 90minut" + nota
    txt, partes = cand[0]
    if len(partes) == 1:
        if gm and gv:
            return None, f"a linha do 90minut não separa mandante e visitante (\"{txt}\"){nota}"
        partes = [partes[0], []] if gm else [[], partes[0]]
    if (len(partes[0]), len(partes[1])) != (gm, gv):
        return None, (f"os autores do 90minut somam {len(partes[0])}-{len(partes[1])} e o placar é {gm}-{gv} "
                      f"(\"{txt}\"){nota}")
    return [(lado, *g) for lado, p in (("m", partes[0]), ("v", partes[1])) for g in p], None


def aplicar_90minut(t: str, jogos: list[dict], ocorr: list[str], nomes) -> None:
    """Data, hora, público e autores dos gols do 90minut.pl (POL1-003, POL1-004), casados pelo par e pelo placar. A data
    entra onde o jogo não tem (até 1962) e, até 2005/06, no lugar da do ogol. Os autores, desde 1988/89, só quando a soma
    de cada lado fecha com o placar."""
    arq = DADOS / "90minut" / f"pol1_{t.replace('/', '-')}.json"
    if not arq.exists():
        return
    m90 = json.loads(arq.read_text(encoding="utf-8"))
    # nomes da época ("Kolejarz Warszawa", "Budowlani Chorzów") sem cadastro ou com um clube que não está na temporada:
    # casados pelos jogos, entre os clubes da temporada que sobraram (o que tem mais placares iguais)
    da_temporada = {c for j in jogos for c in (j["m"], j["v"])}
    mapa = {n: clubes.esd(n) for x in m90 for n in (x["m"], x["v"])}
    mapa = {n: (c if c in da_temporada else None) for n, c in mapa.items()}
    placares = {(j["m"], j["v"], j["gm"], j["gv"]) for j in jogos}
    for _ in range(3):
        livres = da_temporada - set(mapa.values())
        pontos_n = {}
        for n in (n for n, c in mapa.items() if c is None):
            conta = Counter()
            for x in m90:
                if n in (x["m"], x["v"]):
                    outro = mapa.get(x["v"] if x["m"] == n else x["m"])
                    for c in livres:
                        par = (c, outro) if x["m"] == n else (outro, c)
                        conta[c] += (*par, x["gm"], x["gv"]) in placares
            if conta and conta.most_common(1)[0][1] >= 3 and list(conta.values()).count(conta.most_common(1)[0][1]) == 1:
                pontos_n[n] = conta.most_common(1)[0]
        for n, (c, k) in sorted(pontos_n.items(), key=lambda x: -x[1][1]):
            if c in da_temporada - set(mapa.values()):
                mapa[n] = c
                ocorr.append(f"90minut: \"{n}\" casado com {clubes.exibicao(c)} pelos jogos ({k} placares iguais)")
    idx, sem_nome = defaultdict(list), Counter()
    for x in m90:
        cm, cv = mapa[x["m"]], mapa[x["v"]]
        for nome, c in ((x["m"], cm), (x["v"], cv)):
            if c is None:
                sem_nome[nome] += 1
        if cm and cv:
            idx[(cm, cv, x["gm"], x["gv"])].append(x)
    casados = datas = 0
    for j in jogos:
        cand = idx.get((j["m"], j["v"], j["gm"], j["gv"]))
        if not cand:
            continue
        x = cand.pop(0) if len(cand) == 1 or not j["data"] else min(
            cand, key=lambda y: abs((date.fromisoformat(y["data"]) - date.fromisoformat(j["data"])).days) if y["data"] else 999)
        if x in cand:
            cand.remove(x)
        casados += 1
        nomes[j["m"]][f"90minut:{x['m']}"].add(t)
        nomes[j["v"]][f"90minut:{x['v']}"].add(t)
        j["hora"] = (x["hora"] and x["hora"].zfill(5)) or j.get("hora")   # hora local polonesa ("9:30" -> "09:30")
        j["publico"] = x["publico"]
        if ano_inicio(t) >= ano_inicio(AUTORES_90MINUT_DESDE) and x.get("id_mecz"):
            j["gols90"], j["gols90_motivo"] = autores_90(x.get("linhas", []), j["gm"], j["gv"])
        elif ano_inicio(t) >= ano_inicio(AUTORES_90MINUT_DESDE) and any(y.get("id_mecz") for y in m90):
            j["gols90"], j["gols90_motivo"] = None, ("o 90minut não tem a ficha do jogo nem os autores (placar sem jogo, "
                                                     "talvez W.O.)")
        if x["data"] and x["data"] != j["data"] and (not j["data"] or ano_inicio(t) <= ano_inicio(DATAS_90MINUT_ATE)):
            if j["data"]:
                j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"data do 90minut; o ogol dá {j['data']}"
            j["data"] = x["data"]
            datas += 1
        j["fonte"] += " + 90minut"
    # autores de um jogo que o 90minut dá com o mando ao contrário (mesmo dia, mesmos clubes, placar invertido): os gols
    # vão para o clube de cada lado no 90minut; o mando do pacote não muda (achado para a revisão, sem 3ª fonte aqui)
    if ano_inicio(t) >= ano_inicio(AUTORES_90MINUT_DESDE):
        for j in jogos:
            if "gols90" in j or j["gm"] is None or j.get("especial"):
                continue
            cand = [y for y in idx.get((j["v"], j["m"], j["gv"], j["gm"]), []) if y["data"] == j["data"] and y.get("id_mecz")]
            if len(cand) != 1:
                continue
            idx[(j["v"], j["m"], j["gv"], j["gm"])].remove(cand[0])
            g, motivo = autores_90(cand[0].get("linhas", []), j["gv"], j["gm"])
            j["gols90"] = [({"m": "v", "v": "m"}[lado], *resto) for lado, *resto in g] if g else g
            j["gols90_motivo"] = motivo
            ocorr.append(f"{j['m']} x {j['v']} ({j['data']}, {j['gm']}-{j['gv']}): o 90minut dá o mando ao contrário "
                         f"({cand[0]['m']} {cand[0]['gm']}-{cand[0]['gv']} {cand[0]['v']}, no mesmo dia); os autores dos gols "
                         f"vêm dele, cada um com o seu clube; o mando fica o do ogol")
    ocorr.append(f"90minut: {casados} de {len(jogos)} jogos casados (data, hora e público); {datas} datas do 90minut"
                 + (f"; nomes sem cadastro: {', '.join(sorted(sem_nome))}" if sem_nome else ""))


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    hist = rsssf.blocos(rsssf.texto(DADOS / "rsssf" / "polhist.html"))
    camp_rs = campeoes_rsssf()
    fd = football_data()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel, criterios = [], {}

    wikis = {t: ler_wiki(t) for t in TEMPORADAS}
    clubes_de = {t: {x["clube"] for tb in w["tbs"] for x in tb["times"]} for t, w in wikis.items()}
    clubes_de["2026/27"] = {c for j in carregar_ogol("2026/27") for c in (j["m"], j["v"])}

    for t in TEMPORADAS:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        secs = rsssf.secoes(hist[t]) if t in hist else []
        if t in TORNEIOS:
            est = torneio(t, W, secs, pts, ocorr[t])
        elif ano_inicio(t) < 1962 or t == "1962":
            est = liga_antiga(t, W, secs, pts, ocorr[t])
        else:
            og = carregar_ogol(t)
            for j in og:
                for lado in ("m", "v"):
                    if j["n" + lado] not in NOME_ERRADO_OGOL:
                        nomes[j[lado]][f"ogol:{j['n' + lado]}"].add(t)
            est = liga_ogol(t, W, og, pts, ocorr[t])
            usadas = set()
            for e in est["etapas"]:
                if ano_inicio(t) <= 2000:
                    e["rs"] = melhor_rs(secs, e["tb"], pts, usadas)
        bonus = any(e["tb"]["bonus"] for e in est["etapas"] if e["tb"])
        etapas, jogos = est["etapas"], est["jogos"]

        # ---- decididos fora de campo, sem placar no ogol: placar da matriz da Wikipédia
        mz_w = defaultdict(list)
        for b in W["blocos"]:
            for w in b["jogos"]:
                mz_w[(w["m"], w["v"])].append((w["gm"], w["gv"]))
        for j in jogos:
            j.setdefault("especial", None)
            j.setdefault("obs", None)
            if j["gm"] is not None or j.get("dois"):
                continue
            if (t, j["m"], j["v"]) in DECIDIDOS:
                j["gm"], j["gv"], motivo = DECIDIDOS[(t, j["m"], j["v"])]
                j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): sem placar no ogol; fica {j['gm']}-{j['gv']} ({motivo})")
                continue
            cand = mz_w.get((j["m"], j["v"]), [])
            if not cand:
                raise SystemExit(f"{t}: jogo sem placar no ogol ({j['ogol']['resultado']}) e sem a matriz da Wikipédia: "
                                 f"{j['m']} x {j['v']} ({j['data']})")
            j["gm"], j["gv"] = cand[0] if j["fase"] in ("Liga", "Fase regular", "Grupos") else cand[-1]
            j["especial"] = "awd"
            j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); placar oficial "
                        f"pela matriz da Wikipédia")
            ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} pela "
                            f"matriz da Wikipédia")

        # ---- ogol x matriz da Wikipédia: mando trocado e placar diferente. Fica a matriz quando ela fecha melhor com as
        # tabelas publicadas ou, empatado, quando o football-data ou a matriz da RSSSF concordam com ela
        if ano_inicio(t) >= 1962 and t != "1962":
            fd_idx = defaultdict(list)
            for x in fd.get(t, []):
                fd_idx[(x["m"], x["v"])].append((x["gm"], x["gv"]))
            for e in etapas:
                if e["base"] or not e["tb"]:
                    continue
                pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
                rs_mz = {}
                if e["rs"]:
                    pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})
                    if all(len(x["celulas"]) == len(e["rs"]) for x in e["rs"]):
                        for g in rsssf.jogos_da_matriz(e["rs"]):
                            rs_mz[(e["rs"][g["i"]]["clube"], e["rs"][g["k"]]["clube"])] = (g["gm"], g["gv"])

                def distancia(cs):
                    c_ = calcular(e["jogos"], pts, bonus)
                    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs if c in p_ for q in range(6))

                def votos(m, v, pl):
                    return [f for f, ok in (("football-data", pl in fd_idx.get((m, v), [])), ("RSSSF", rs_mz.get((m, v)) == pl))
                            if ok]
                por_dir = defaultdict(list)
                for j in e["jogos"]:
                    if j["fonte"] == "ogol":
                        por_dir[(j["m"], j["v"])].append(j)
                for (m, v), js in list(por_dir.items()):   # mando trocado: o par duas vezes no mesmo sentido
                    if len(js) <= len(mz_w.get((m, v), [])) or len(por_dir.get((v, m), [])) >= len(mz_w.get((v, m), [])):
                        continue
                    for pl in mz_w[(v, m)][len(por_dir.get((v, m), [])):]:
                        antes = distancia((m, v))
                        melhor = None
                        for j in js:
                            velho_j = (j["m"], j["v"], j["gm"], j["gv"])
                            j["m"], j["v"], j["gm"], j["gv"] = v, m, pl[0], pl[1]
                            d = distancia((m, v))
                            if (d < antes or (d == antes and votos(v, m, pl))) and (melhor is None or d < melhor[0]):
                                melhor = (d, j, velho_j)
                            j["m"], j["v"], j["gm"], j["gv"] = velho_j
                        if melhor is None:
                            ocorr[t].append(f"{m} x {v}: o ogol tem o par duas vezes com o mesmo mandante; a matriz da Wikipédia "
                                            f"dá {v} {pl[0]}-{pl[1]} {m} no returno; fica o ogol (a troca não fecha melhor)")
                            continue
                        _, j, velho_j = melhor
                        j["m"], j["v"], j["gm"], j["gv"] = v, m, pl[0], pl[1]
                        j["obs"] = (f"mando e placar da matriz da Wikipédia ({v} {pl[0]}-{pl[1]} {m}); o ogol dá {m} "
                                    f"{velho_j[2]}-{velho_j[3]} {v}, o par duas vezes com o mesmo mandante")
                        ocorr[t].append(f"{v} x {m} ({j['data']}): fica {pl[0]}-{pl[1]} pela matriz da Wikipédia; o ogol dá "
                                        f"{m} {velho_j[2]}-{velho_j[3]} {v} (o par duas vezes com o mesmo mandante)")
                        js.remove(j)
                # placar diferente: primeiro o par inteiro (ida e volta com os placares trocados), depois jogo a jogo
                difs = defaultdict(list)
                for j in e["jogos"]:
                    pl = mz_w.get((j["m"], j["v"]))
                    if j["fonte"] == "ogol" and not j["especial"] and pl and len(pl) == 1 and (j["gm"], j["gv"]) not in pl:
                        difs[frozenset((j["m"], j["v"]))].append(j)
                for par, js in difs.items():
                    for grupo_js in ([js] if len(js) > 1 else []) + [[j] for j in js]:
                        if any(j.get("trocado") for j in grupo_js):
                            continue
                        cs = tuple(par)
                        antes = distancia(cs)
                        velhos = [(j["gm"], j["gv"]) for j in grupo_js]
                        for j in grupo_js:
                            j["gm"], j["gv"] = mz_w[(j["m"], j["v"])][0]
                        d = distancia(cs)
                        vts = [votos(j["m"], j["v"], (j["gm"], j["gv"])) for j in grupo_js]
                        if d < antes or (d == antes and all(vts)):
                            for j, vp, vt in zip(grupo_js, velhos, vts):
                                j["trocado"] = True
                                txt = f" (igual ao {' e à '.join(vt)})" if vt else ""
                                j["obs"] = f"placar da matriz da Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pela matriz da "
                                                f"Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}" +
                                                (", que fecha pior com as tabelas" if d < antes else ""))
                        else:
                            for j, vp in zip(grupo_js, velhos):
                                j["gm"], j["gv"] = vp

        # ---- jogos que faltam no ogol (só na liga de uma tabela): da matriz da Wikipédia, sem data
        if ano_inicio(t) >= 1962 and t != "1962" and len(etapas) == 1:
            tem = Counter((j["m"], j["v"]) for j in jogos)
            tem_par = Counter(frozenset((j["m"], j["v"])) for j in jogos)
            for (m, v), pl in mz_w.items():
                falta = min(len(pl) - tem[(m, v)],   # o ogol às vezes troca o mando: conta o par nos dois sentidos
                            len(pl) + len(mz_w.get((v, m), [])) - tem_par[frozenset((m, v))])
                for gm, gv in pl[len(pl) - max(falta, 0):] if falta > 0 else []:
                    j = {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": etapas[0]["fase"], "grupo": None,
                         "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None,
                         "especial": None, "obs": "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data"}
                    jogos.append(j)
                    if etapas[0]["jogos"] is not jogos:
                        etapas[0]["jogos"].append(j)
                    ocorr[t].append(f"{m} x {v}: o ogol não tem o jogo; entra {gm}-{gv} pela matriz da Wikipédia, sem data")

        # ---- conferência com a matriz da Wikipédia (ogol) e com o football-data
        if ano_inicio(t) >= 1962 and t != "1962":
            por_par = defaultdict(list)
            for j in jogos:
                por_par[(j["m"], j["v"])].append((j["gm"], j["gv"]))
            dif = [f"{m} x {v}: ogol {', '.join(f'{a}-{b}' for a, b in sorted(por_par[(m, v)]))}; Wikipédia "
                   f"{', '.join(f'{a}-{b}' for a, b in pl)}" for (m, v), pl in mz_w.items()
                   if por_par.get((m, v)) and sorted(pl) != sorted(por_par[(m, v)])]
            ocorr[t] += [f"placar diferente na matriz da Wikipédia — {d}" for d in dif[:15]]
            if len(dif) > 15:
                ocorr[t].append(f"... e mais {len(dif) - 15} pares com placar diferente na matriz da Wikipédia")
            if not mz_w:
                ocorr[t].append("sem matriz na Wikipédia para conferir os jogos")
            fdj = fd.get(t, [])
            if fdj:
                idx = defaultdict(list)
                for j in jogos:
                    idx[(j["m"], j["v"])].append(j)
                dif_fd = []
                for x in fdj:
                    if x["m"] is None or x["v"] is None:
                        ocorr[t].append(f"nome do football-data sem cadastro: {x['nm']} x {x['nv']}")
                        continue
                    c_ = idx.get((x["m"], x["v"]), [])
                    j = min(c_, key=lambda j: abs((int((j["data"] or "0000-00-00").replace("-", "")) -
                                                    int(x["data"].replace("-", "")))), default=None)
                    if j is None:
                        dif_fd.append(f"{x['m']} x {x['v']} ({x['data']}): no football-data, não no ogol")
                    elif (j["gm"], j["gv"]) != (x["gm"], x["gv"]) and not j["especial"]:
                        dif_fd.append(f"{x['m']} x {x['v']} ({j['data']}): ogol {j['gm']}-{j['gv']}, football-data {x['gm']}-{x['gv']}")
                ocorr[t] += [f"football-data — {d}" for d in dif_fd[:10]]
                if len(dif_fd) > 10:
                    ocorr[t].append(f"... e mais {len(dif_fd) - 10} diferenças com o football-data")

        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        ajuste: dict[str, int] = {}
        publicados: dict[str, list[int]] = {}
        acumula = {}
        for e in etapas:
            tb = e["tb"]
            for x in tb["ativos"]:
                nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                if x["ajuste"]:
                    ajuste[x["clube"]] = x["ajuste"]
            for x in e["rs"] or []:
                if x.get("casado_por", "nome") in casar_tabela.APELIDO_OK:   # nome sem casar de fato não vira apelido
                    nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
            if e["sem_jogos"]:   # grupo final de 1926: só a tabela
                for x in tb["ativos"]:
                    publicados[x["clube"]] = pub_wiki(x, pts)[:6]
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), **dict(zip(("jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                                                         "gols_contra", "pontos"), pub_wiki(x, pts))),
                        "fonte": url_wiki(t)})
                ocorr[t].append(f"{e['fase']}: sem os jogos em nenhuma fonte (RSSSF, Wikipédia em inglês e em polonês); fica a "
                                f"tabela publicada")
                continue
            so = calcular(e["jogos"], pts, bonus)
            com = calcular(e["base"] + e["jogos"], pts, bonus) if e["base"] else so

            def dist(c_):
                return sum(abs(c_[x["clube"]][q] - pub_wiki(x, pts)[q]) for x in tb["ativos"] for q in range(1, 6))
            acumula[id(e)] = bool(e["base"]) and dist(com) <= dist(so)
            calc = com if acumula[id(e)] else so
            erros = {}
            for fonte, url, linhas, f_pub in (("Wikipédia", url_wiki(t), tb["ativos"], lambda x: pub_wiki(x, pts)),
                                              ("RSSSF", URL_HIST, e["rs"] or [], pub_rs)):
                if not linhas:
                    continue
                erro = []
                for x in linhas:
                    c = calc.get(x["clube"])
                    pub = f_pub(x)
                    meu = (c[:6] + [c[6] + c[7] + ajuste.get(x["clube"], 0)]) if c else None
                    if pub != meu:
                        erro.append((x["clube"], pub, meu))
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), "jogos": pub[0], "vitorias": pub[1], "empates": pub[2],
                        "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5], "pontos": pub[6], "fonte": url})
                erros[fonte] = erro
                if erro:
                    divergentes += 1
                else:
                    conferidas += 1
            rot = f" ({e['grupo'] or e['fase']})" if len(etapas) > 1 else ""
            for fonte, erro in erros.items():
                outra = [f_ for f_ in erros if f_ != fonte]
                for c, pub, meu in erro[:8]:
                    fecha = outra and c not in {x[0] for x in erros[outra[0]]}
                    ocorr[t].append(f"tabela{rot} da {fonte} x jogos — {c} tabela {pub} jogos {meu}"
                                    + (f" (a tabela da {outra[0]} fecha com os jogos)" if fecha else ""))
            # matriz que não fecha com as duas tabelas, que concordam entre si: a classificação fica com os publicados
            if len(etapas) == 1 and ano_inicio(t) < 1962:
                for x in tb["ativos"]:
                    y = next((y for y in e["rs"] or [] if y["clube"] == x["clube"]), None)
                    pub = pub_wiki(x, pts)[:6]
                    if (y is None or pub_rs(y)[:6] == pub) and pub != calc[x["clube"]][:6]:
                        publicados[x["clube"]] = pub
                if publicados:
                    ocorr[t].append(f"os jogos da matriz não fecham com as tabelas publicadas, que concordam entre si, em "
                                    f"{len(publicados)} clubes: a classificação final fica com os números publicados "
                                    f"(observação na linha)")
            ordem_tb = [x["clube"] for x in tb["ativos"]]
            js_ord = (e["base"] + e["jogos"]) if acumula[id(e)] else e["jogos"]
            crits = ("media", "saldo") if ano_inicio(t) < 1962 else ("saldo", "media") if ano_inicio(t) < 1990 else \
                ("confronto", "saldo")
            tent = {cr: ordenar(calc, ajuste, cr, js_ord, pts, bonus) for cr in crits}
            ok = [cr for cr, o in tent.items() if o == ordem_tb]
            cr = ok[0] if ok else min(tent, key=lambda q: sum(a != b for a, b in zip(tent[q], ordem_tb)))
            if not ok:
                d_ = [c for c, d in zip(ordem_tb, tent[cr]) if c != d]
                ocorr[t].append(f"nenhum critério calculado reproduz a ordem oficial{rot}; o mais próximo ({cr}) difere em "
                                f"{len(d_)} posições (ex.: {d_[:2]})")
            criterios[(t, id(e))] = (cr, bool(ok))
            e["criterio"] = cr
            n_esp = len(tb["ativos"]) * (len(tb["ativos"]) - 1) * (1 if e["fase"] != "Grupo do título" or t == "2001/02" or
                                                                   ano_inicio(t) < 2000 else 0)
            if n_esp and len(e["jogos"]) != n_esp and e["fase"] in ("Liga", "Grupos", "Fase regular", "Grupo final"):
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")

        # ---- classificação final (o vencedor de um desempate fica à frente do perdedor)
        ordem = est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]]
        if t in ORDEM_90MINUT:
            p0, trecho, nota_o = ORDEM_90MINUT[t]
            assert set(ordem[p0 - 1:p0 - 1 + len(trecho)]) == set(trecho), (t, ordem[p0 - 1:p0 - 1 + len(trecho)])
            ordem[p0 - 1:p0 - 1 + len(trecho)] = trecho
            ocorr[t].append(f"ordem oficial: {nota_o} (ORDEM_90MINUT)")
        for j in jogos:
            if j["fase"] == "Desempate" and t not in TORNEIOS:
                venc, perd = (j["m"], j["v"]) if j["gm"] > j["gv"] else (j["v"], j["m"])
                a_, b_ = ordem.index(venc), ordem.index(perd)
                if a_ > b_:
                    ordem[a_], ordem[b_] = perd, venc
        todos = [j for j in jogos if not j["fase"].startswith("Desempate")]
        if est["numeros"] == "todos" or len(etapas) == 1 or all(acumula.get(id(e), True) for e in etapas if e["base"]):
            numeros = calcular(todos, pts, bonus)
            so_grupo = {}
        else:   # grupos finais sem os pontos da 1ª fase: os números do grupo
            numeros = calcular(todos, pts, bonus)
            so_grupo = {}
            for e in etapas:
                if e["fase"] in ("Grupo do título", "Grupo de rebaixamento"):
                    c_ = calcular(e["jogos"], pts, bonus)
                    for x in e["tb"]["ativos"]:
                        numeros[x["clube"]] = c_[x["clube"]]
                        so_grupo[x["clube"]] = e["fase"].lower()
        ajuste_final = dict(ajuste)
        for e in etapas:
            if e["fase"] in ("Grupo do título", "Grupo de rebaixamento"):
                for x in e["tb"]["ativos"]:
                    ajuste_final[x["clube"]] = x["ajuste"] or BONUS_GRUPO.get(t, {}).get(x["clube"], 0)
        prox = TEMPORADAS[TEMPORADAS.index(t) + 1] if t != TEMPORADAS[-1] else "2026/27"
        if t in TORNEIOS:
            rebaixados = set()
        elif t == "1938" or prox in TORNEIOS:   # a guerra: quem caiu pela tabela
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"] if "R" in (x["status"], x["resultado"])}
        else:
            rebaixados = set()
            for c in ordem:
                if c not in clubes_de[prox]:
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
            marca = {x["clube"] for e in etapas for x in e["tb"]["ativos"] if x["status"] == "R" or x["resultado"] == "R"}
            if marca and marca != rebaixados and len(etapas) == 1:
                ocorr[t].append(f"rebaixados pela temporada seguinte {sorted(rebaixados)}; marcados na tabela da Wikipédia "
                                f"{sorted(marca)}")
        campeao = ordem[0]
        obs_camp = None
        if t in CAMPEAO_FORA:
            campeao, obs_camp = CAMPEAO_FORA[t]
        nome_rs = camp_rs.get(t)
        if nome_rs and clubes.esd(nome_rs) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_rs} (classificação: {campeao})")
        notas_tb = {}
        for e in etapas:
            for x in e["tb"]["ativos"]:
                if x["nota"] or x["hth"]:
                    try:
                        notas_tb.setdefault(x["clube"], notas_wiki.traduzir(x["nota"] or x["hth"]))
                    except KeyError as k:
                        notas_tb.setdefault(x["clube"], None)
                        ocorr[t].append(f"nota da tabela sem tradução: {k}")
        for pos, c in enumerate(ordem, 1):
            j_, v_, e_, d_, gp, gc, p, b = numeros[c] if c in numeros else [0] * 8
            obs = []
            if c in publicados and c in numeros and len(etapas) == 1:
                obs.append(f"números das tabelas publicadas (Wikipédia e RSSSF, iguais); os jogos da matriz somam {j_} jogos, "
                           f"{v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = publicados[c]
                p = pts[0] * v_ + pts[1] * e_
                b = next((x["bonus"] for x in etapas[0]["tb"]["ativos"] if x["clube"] == c), 0)
            elif c in publicados:   # 1926: o grupo final só pela tabela
                q = publicados[c]
                j_, v_, e_, d_, gp, gc = j_ + q[0], v_ + q[1], e_ + q[2], d_ + q[3], gp + q[4], gc + q[5]
                p += pts[0] * q[1] + pts[1] * q[2]
                obs.append("inclui os números do grupo final, só da tabela publicada (sem os jogos)")
            if c in so_grupo and c in BONUS_GRUPO.get(t, {}):
                obs.append(f"números só do {so_grupo[c]}; os pontos levam {BONUS_GRUPO[t][c]} de bônus da 1ª fase (a "
                           f"metade dos pontos, arredondada: tabelas do 90minut.pl e da RSSSF; a Wikipédia en não traz)")
            elif c in so_grupo:
                obs.append(f"números só do {so_grupo[c]} (os pontos da 1ª fase não contam)")
            if t in ORDEM_90MINUT and c in ORDEM_90MINUT[t][1]:
                obs.append(ORDEM_90MINUT[t][2])
            if (t, c) in OBS_CLASSIF:
                obs.append(OBS_CLASSIF[(t, c)])
            if c == campeao and obs_camp:
                obs.append(obs_camp)
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            aj = ajuste_final.get(c, 0) + b
            if c in POSICAO_DIVIDIDA.get(t, {}):   # POL1-007: 3º lugar dividido entre os segundos dos grupos
                pos = POSICAO_DIVIDIDA[t][c]
                obs.append("3º lugar dividido com o outro segundo de grupo (não houve jogo entre eles; Wikipédia polonesa)")
            elif t in POSICAO_DIVIDIDA and pos == POSICAO_DIVIDIDA_PAR.get(t):
                obs.append("3º lugar dividido com o outro segundo de grupo (não houve jogo entre eles; Wikipédia polonesa)")
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        aplicar_90minut(t, jogos, ocorr[t], nomes)
        sem_d = "; sem datas (só a matriz de resultados)"
        if sem_d in est["formato"] and any(j["data"] for j in jogos):   # as datas agora vêm do 90minut (RC5-038)
            est["formato"] = est["formato"].replace(sem_d, "; datas e público do 90minut, sem rodadas")
        # ---- partidas
        if ano_inicio(t) < 1962 or t == "1962":
            ordem_fase = {f: k for k, f in enumerate(dict.fromkeys(j["fase"] for j in jogos))}
            jogos.sort(key=lambda j: (ordem_fase[j["fase"]], j["grupo"] or "", j["data"] or "", j["m"], j["v"]))
        else:
            jogos.sort(key=lambda j: (j["data"] or "9999", j["rodada"] or 0, j["m"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        fora = []
        # ---- hora local de Varsóvia (PE-T1): a do 90minut, que dá a hora local; a do ogol vem no horário de Brasília e a
        # do football-data no do Reino Unido, convertidas (sem o 00:00 do ogol, hora desconhecida, e sem a hora que,
        # convertida, cai em outro dia). PE-55: a do ogol só vale nas temporadas em que bate com a do 90minut em 95% ou
        # mais. PE-57: duas fontes que concordam valem contra uma; sem isso, fica a do 90minut (a hora local da liga),
        # depois a do football-data, depois a do ogol. PE-64: quando as três dão três horas diferentes, fica a do
        # football-data (a PE-57 ao pé da letra: a ESPN, que não tem a liga, depois o football-data)
        fd_hora = defaultdict(list)
        for x in fd.get(t, []):
            if x["hora"]:
                fd_hora[(x["data"], x["m"], x["v"])].append(fuso.hora_local(x["data"], x["hora"], "football-data", "pol-1"))
        for j in jogos:
            j["hora_og"] = None
            if j.get("hora_ogol") and j["hora_ogol"] != "00:00":
                d_og = j["ogol"]["data"]
                if fuso.mudou_dia(d_og, j["hora_ogol"], "ogol", "pol-1"):
                    j["hora_og_fora"] = f"{j['m']} x {j['v']} ({d_og}, {j['hora_ogol']} de Brasília)"
                else:
                    j["hora_og"] = fuso.hora_local(d_og, j["hora_ogol"], "ogol", "pol-1")
        conf = [j for j in jogos if j["hora"] and j["hora_og"]]
        TAXA_OGOL[t] = (sum(j["hora"] == j["hora_og"] for j in conf), len(conf))
        ogol_vale = len(conf) >= HORA_OGOL_CONFERIDOS and TAXA_OGOL[t][0] >= HORA_OGOL_MINIMO * len(conf)
        for j in jogos:
            h_fd = fd_hora.get((j["data"], j["m"], j["v"]), [None])
            h_fd = h_fd[0] if len(h_fd) == 1 else None
            h_og = j["hora_og"] if ogol_vale else None
            if j["hora"]:
                if h_fd and h_fd == h_og and h_fd != j["hora"]:   # PE-57: football-data e ogol juntos contra o 90minut
                    j["obs"] = ((j["obs"] + "; ") if j["obs"] else "") + (
                        f"hora do football-data e do ogol ({h_fd}), que concordam; o 90minut dá {j['hora']} (PE-57)")
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): hora {h_fd} pelo football-data e pelo ogol, que "
                                    f"concordam; o 90minut dá {j['hora']} (PE-57)")
                    j["hora"] = h_fd
                    N_HORA["football-data e ogol"] += 1
                elif h_fd and h_og and len({j["hora"], h_fd, h_og}) == 3:
                    # PE-64 (Guilherme, 26/12/2026): as três fontes dão três horas (2 jogos). A PE-57 ao pé da letra: sem
                    # duas que concordem, a ESPN (que não tem a liga polonesa), depois o football-data
                    j["obs"] = ((j["obs"] + "; ") if j["obs"] else "") + (
                        f"hora do football-data ({h_fd}); o 90minut dá {j['hora']} e o ogol {h_og}, três horas diferentes "
                        f"(PE-57: sem duas fontes que concordem e sem a ESPN, que não tem a liga, fica a do football-data) "
                        f"(PE-64)")
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): hora {h_fd} pelo football-data; o 90minut dá "
                                    f"{j['hora']} e o ogol {h_og}, três horas diferentes (PE-57 e PE-64)")
                    j["hora"] = h_fd
                    N_HORA["football-data, três horas"] += 1
                else:
                    N_HORA["90minut"] += 1
            elif h_fd:
                j["hora"] = h_fd
                N_HORA["football-data"] += 1
            elif h_og:
                j["hora"] = h_og
                N_HORA["ogol"] += 1
            elif j.get("hora_og_fora"):
                N_HORA["outro dia"] += 1
                fora.append(j["hora_og_fora"])
            elif j["hora_og"]:
                N_HORA["ogol sem conferência"] += 1
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): sem hora; a do ogol ({j['hora_og']}, convertida) "
                                f"não entra, porque na temporada ela bate com a do 90minut em {TAXA_OGOL[t][0]} de "
                                f"{TAXA_OGOL[t][1]} jogos (menos de 95%, PE-55)")
        for i, j in enumerate(jogos, 1):
            for lado in ("m", "v"):
                if not j["fonte"].startswith("ogol"):   # "ogol + 90minut" também
                    nomes[j[lado]][f"{'rsssf' if 'RSSSF' in j['fonte'] else 'wikipedia'}:{j['n' + lado]}"].add(t)
            tab["partidas"].append({
                "id": f"{rot_id}-{i:04d}", "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                "data": j["data"], "hora": j["hora"], "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": None, "penaltis_visitante": None,
                "resultado_especial": j["especial"], "estadio": None, "cidade": None, "publico": j.get("publico"),
                "fonte": j["fonte"],
                "fonte_id": j["fonte_id"], "gols_texto": None, "observacao": j["obs"], "arbitro": None,
                "_derrota_dois": bool(j.get("dois"))})
            gols_ano += (j["gm"] or 0) + (j["gv"] or 0)
            if j["especial"]:   # resultado decidido fora de campo: o placar não é o de campo, os gols de campo não entram
                j["gols90"] = None
            for lado, nome, minuto, acr, tipo in sorted(j.get("gols90") or [], key=lambda g: (g[2], g[3] or 0)):
                tab["gols"].append({"partida_id": f"{rot_id}-{i:04d}", "clube": clubes.exibicao(j[lado]), "jogador": nome,
                                    "minuto": minuto, "acrescimo": acr, "tipo": tipo, "fonte": "90minut"})
                autor_ano += 1
        if ano_inicio(t) >= ano_inicio(AUTORES_90MINUT_DESDE):
            com_gols = [j for j in jogos if (j["gm"] or 0) + (j["gv"] or 0) > 0 and not j["especial"]]
            fora_campo = [j for j in jogos if (j["gm"] or 0) + (j["gv"] or 0) > 0 and j["especial"]]
            sem = [j for j in com_gols if not j.get("gols90")]
            if any("gols90" in j for j in jogos):
                N_GOLS["temporadas"] += 1
                N_GOLS["gols"] += gols_ano
                N_GOLS["com autor"] += autor_ano
                N_GOLS["jogos com gols"] += len(com_gols)
                N_GOLS["jogos sem autor"] += len(sem)
                N_GOLS["fora de campo"] += len(fora_campo)
                ocorr[t].append(f"90minut: autores dos gols em {len(com_gols) - len(sem)} de {len(com_gols)} jogos com gols "
                                f"({autor_ano} de {gols_ano} gols)")
                for j in sem:
                    motivo = j.get("gols90_motivo") or "jogo sem par no 90minut (outro placar ou outro mando)"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}, {j['gm']}-{j['gv']}): sem autores dos gols — {motivo}")
                if fora_campo:
                    ocorr[t].append(f"90minut: {len(fora_campo)} {'jogo decidido' if len(fora_campo) == 1 else 'jogos decididos'} "
                                    f"fora de campo, sem autores (o placar não é o de campo): " +
                                    "; ".join(f"{j['m']} x {j['v']} ({j['data']}, {j['gm']}-{j['gv']})" for j in fora_campo))
            else:
                ocorr[t].append("90minut: sem os autores dos gols nesta temporada (o site não tem as fichas dos jogos)")

        if fora:
            ocorr[t].append(aviso_hora_fora(fora, "Varsóvia"))
        # ---- classificação rodada a rodada (liga ou fase regular do ogol)
        reg = [j for j in jogos if j["fase"] in ("Liga", "Fase regular") and j["rodada"]]
        if reg and len(reg) == len([j for j in jogos if j["fase"] in ("Liga", "Fase regular")]):
            e0 = next(e for e in etapas if e["fase"] in ("Liga", "Fase regular"))
            aj0 = {x["clube"]: x["ajuste"] for x in e0["tb"]["ativos"] if x["ajuste"]} if len(etapas) > 1 else ajuste
            pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
            for r in sorted({j["rodada"] for j in reg}):
                ate = [j for j in reg if j["rodada"] <= r]
                parcial = calcular(ate, pts, bonus)
                for pos, c in enumerate(ordenar(parcial, aj0, e0["criterio"], ate, pts, bonus), 1):
                    jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos, "pontos": p + b + aj0.get(c, 0),
                        "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_, "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})

        # ---- edição, fases, conferência
        pun = "; ".join(f"{c} {v:+d} pontos" for c, v in ajuste.items()
                        if not any(e["fase"] in ("Grupo do título", "Grupo de rebaixamento") for e in etapas) or
                        ano_inicio(t) < 2013)
        obs_ed = [x for x in (
            obs_camp,
            "os pontos de bônus estão em ajuste_pontos" if bonus else "",
            f"punições: {pun}" if pun else "",
            "pontos da fase regular divididos por dois antes dos grupos (em ajuste_pontos)" if 2013 <= ano_inicio(t) <= 2019 else "",
            "; ".join(f"{(c_)} saiu do campeonato e teve os jogos anulados (linha vazia na tabela da Wikipédia)"
                      for e in etapas for c_ in [x["clube"] for x in e["tb"]["times"] if not x["ativo"]]),
            "dois jogos da última rodada anulados pela federação (ŁKS 7-1 Olimpia Poznań e Wisła 0-6 Legia, suspeita de "
            "manipulação): Legia e ŁKS, 1º e 2º no campo, perderam a vantagem e o título foi do Lech" if t == "1992/93" else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len({c for j in jogos for c in (j["m"], j["v"])} | set(publicados)), "pontos_vitoria": pts[0],
            "pontos_empate": None, "pontos_derrota": None,
            "formato": est["formato"] + ("; +1 ponto pela vitória por 3 gols ou mais e -1 pela derrota por 3 ou mais"
                                         if bonus else ""),
            "campeao": clubes.exibicao(campeao), "vice": None if t in CAMPEAO_FORA else clubes.exibicao(ordem[1]),
            "co_campeao": None,
            "fontes": ("RSSSF + Wikipédia" if t in TORNEIOS else "Wikipédia + RSSSF" if ano_inicio(t) < 1962 or t == "1962"
                       else "ogol + Wikipédia" + (" + RSSSF" if ano_inicio(t) <= 2000 else "") +
                       (" + football-data" if t in fd else "")),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols", "media": "pontos, média de gols (goal average)",
                    "confronto": "pontos, confronto direto, saldo de gols"}
        fases_ed = {}
        for e in etapas:
            if e["fase"] in fases_ed:
                continue
            n_g = sum(1 for x in etapas if x["fase"] == e["fase"])
            fases_ed[e["fase"]] = {"temporada": t, "fase": e["fase"],
                                   "tipo": "liga" if e["fase"] in ("Liga", "Fase regular") else "grupos",
                                   "num_grupos": None if e["fase"] in ("Liga", "Fase regular") else n_g,
                                   "formato_serie": "pontos_corridos",
                                   "criterio": crit_txt[e.get("criterio", "saldo")] + (
                                       "; pontos da fase regular divididos por dois" if e["base"] and
                                       2013 <= ano_inicio(t) <= 2019 else
                                       "; pontos acumulados com a 1ª fase" if acumula.get(id(e)) else "")}
        for f in dict.fromkeys(j["fase"] for j in jogos):
            if f in fases_ed:
                continue
            ida_volta = f in ("Final", "Play-off de classificação")
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": "pontos nos dois jogos; empate, jogo extra" if t == "1923" and f == "Final" else
                           "pontos nos dois jogos, depois saldo" if ida_volta else "jogo único"}
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": None, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, conferidas, divergentes, clubes.exibicao(campeao), pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, "
              f"campeão {clubes.exibicao(campeao)}", flush=True)

    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join(f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items()))})
    tab["paises"] = [{"codigo": "POL", "nome": "Polônia", "confederacao": "UEFA"},
                     {"codigo": "UKR", "nome": "Ucrânia", "confederacao": "UEFA"},
                     {"codigo": "LTU", "nome": "Lituânia", "confederacao": "UEFA"}]
    tab["artilheiros"] = artilheiros(hist, ocorr)
    conferir_artilheiros(tab, ocorr)
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, criterios)


def relatorio(linhas, ocorr, tab, criterios) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Polonês (1ª divisão) — coleta de dados", "",
        "Gerado por `python coleta/pol-1/importar.py`. Pacote em `data/coleta/pol-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1921 a 2025/26: os 98 títulos que a federação reconhece (torneios entre os campeões "
        "regionais em 1921-1926, 1946 e 1947; liga de 1927 a 1938 e desde 1948; 1962 só com a primavera).", "",
        f"**Total:** {jogos} jogos, {gols} gols, {len(tab['clubes'])} clubes. Sem cartões; público do 90minut onde ele "
        "tem.", "",
        f"**Autores dos gols:** {N_GOLS['com autor']} gols com autor, pelo 90minut.pl, nas {N_GOLS['temporadas']} "
        f"temporadas em que o site tem as fichas dos jogos (1988/89, 1989/90 e de 1994/95 a 2025/26): "
        f"{N_GOLS['jogos com gols'] - N_GOLS['jogos sem autor']} dos {N_GOLS['jogos com gols']} jogos com gols dessas "
        f"temporadas (fora os {N_GOLS['fora de campo']} decididos fora de campo, sem gols de campo no placar). Os autores ficam na "
        f"linha de baixo de cada jogo, na página da liga (os do mandante, um traço e os do visitante; \"(k)\" pênalti, "
        f"\"(s)\" gol contra). Só entram quando o jogo casa com o do pacote pelo par, pelo placar e (no mando ao contrário) "
        f"pelo dia, e a soma de cada lado fecha com o placar; os {N_GOLS['jogos sem autor']} jogos que não fecham ficam sem "
        f"autores, com o motivo nas ocorrências da temporada. Sem autores antes de 1988/89 e de 1990/91 a 1993/94: o 90minut não tem as fichas e "
        f"nenhuma outra fonte em lote cobre a Polônia (sem ESPN).", "",
        f"**Hora:** a hora local de Varsóvia (PE-T1), em {sum(N_HORA[k] for k in ('90minut', 'football-data e ogol', 'football-data, três horas', 'football-data', 'ogol'))} "
        f"jogos: {N_HORA['90minut']} pelo 90minut, que dá a hora local; {N_HORA['football-data e ogol']} pelo football-data "
        f"e pelo ogol, que concordam entre si contra o 90minut (PE-57: duas fontes valem contra uma; o 90minut costuma dar "
        f"a hora em que o jogo começou de fato, com o atraso); {N_HORA['football-data, três horas']} pelo football-data "
        f"onde o 90minut, o football-data e o ogol dão três horas diferentes (PE-64: a PE-57 ao pé da letra, sem duas que "
        f"concordem e sem a ESPN, que não tem a liga; lista nas ocorrências da temporada); {N_HORA['football-data']} pelo football-data (horário do Reino "
        f"Unido, convertido) e {N_HORA['ogol']} pelo ogol (horário de Brasília, convertido) onde falta a do 90minut. A do "
        f"ogol só vale nas temporadas em que bate com a do 90minut em 95% ou mais dos jogos (PE-55): "
        f"{', '.join(t for t, (a, b) in TAXA_OGOL.items() if b >= HORA_OGOL_CONFERIDOS and a >= HORA_OGOL_MINIMO * b)}. "
        f"Sem hora: o 00:00 do ogol (hora desconhecida, de 1962/63 a 1998/99), a hora do ogol que, convertida, cai em outro "
        f"dia ({N_HORA['outro dia']} jogos) e a do ogol nas temporadas em que ela não bate com o 90minut "
        f"({N_HORA['ogol sem conferência']} jogos, nas ocorrências da temporada; de 1999/00 a 2003/04 ela dá 1 hora a mais "
        f"que a do 90minut e a do transfermarkt em quase todos os jogos).", "",
        "**Fontes:**",
        "- RSSSF (polhist.html): matriz dos torneios (base dos jogos de 1921-1926, 1946 e 1947), tabela e matriz de cada "
        "temporada até 2000/01 (conferência), final de 1922 e play-offs de 1962; lista de campeões e de artilheiros;",
        "- Wikipédia (en): tabela de cada fase (ordem oficial, punições, bônus), matriz de resultados (base dos jogos de 1927 "
        "a 1962, conferência depois), fichas das finais de 1923, do desempate de 1925 e do mata-mata de 1946;",
        "- ogol (zerozero): base dos jogos desde 1962/63, com data, hora (no horário de Brasília, convertida) e rodada; "
        "calendários em `data/cache/ogol-pol-1/`;",
        "- 90minut.pl: data (até 2005/06), hora local, público e, desde 1988/89 (menos 1990/91 a 1993/94), autores dos gols "
        "de cada jogo;",
        "- football-data: conferência dos placares e da hora desde 2012/13.", "",
        "**Regras:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a "
        "oficial (Wikipédia; nos torneios, o grupo final ou a final e depois a posição no grupo; em 1962, os play-offs de "
        "classificação). Pontos 2-1-0 até 1994/95 e 3-1-0 depois; bônus de 1986/87 a 1989/90 e pontos da fase regular "
        "divididos por dois de 2013/14 a 2019/20, em `ajuste_pontos`. Rebaixado = clube que não está na 1ª divisão na "
        "temporada seguinte (em 1938, a marca da tabela).", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em {cr['media']} fases, saldo em "
        f"{cr['saldo']}, confronto direto em {cr['confronto']}).", "",
        "| Temporada | Clubes | Jogos | Gols | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, ok, dv, camp, pun in linhas:
        out.append(f"| {t} | {n} | {j} | {g} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in linhas:
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_pol.py`, pela linhagem do clube (o alvo do link da Wikipédia, seguindo os "
        "redirecionamentos). Mesmo clube: Wisła Cracóvia = Gwardia Kraków; Lech = KKS Poznań e Kolejarz; Ruch = Unia "
        "Chorzów; Legia = CWKS; Wisła Płock = Petrochemia e Orlen; GKS Tychy = Sokół; ROW Rybnik = Energetyk; Stomil = OKS "
        "Olsztyn; Termalica = LKS Nieciecza; Rymer Niedobczyce = Rymer Rybnik. Pelo link, a Wikipédia dá o PKS Szczecin de "
        "1946-47 como o Pogoń Szczecin, o Motor Białystok de 1947 como o Jagiellonia, o Grochów de 1947 como o Gwardia "
        "Varsóvia e o RKU Sosnowiec como o Zagłębie Sosnowiec.",
        "- Clubes de Lwów e Wilno com o país de hoje: Ucrânia (Lviv) e Lituânia (Vilnius). O Strzelec Wilno de 1922 (a "
        "RSSSF o chama de Śmigły, clube fundado em 1933 da fusão do Strzelec com outros).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Datas de 1921 a 1926, 1946 e 1947 e rodadas até 1962** (só a matriz de resultados, fora as fichas da "
        "Wikipédia e a final de 1952); de 1927 a 1962 as datas vêm do 90minut, menos os jogos que ele não tem ou com outro "
        "placar.",
        "- **Os jogos do grupo final de 1926:** nenhuma fonte traz (a Wikipédia polonesa só cita a vitória decisiva do "
        "Pogoń sobre a Polonia, 2-0, sem o mando); fica a tabela publicada.",
        "- **Autores dos gols antes de 1988/89 e de 1990/91 a 1993/94:** o 90minut não tem as fichas desses jogos (de 1927 "
        "a 1962 ele não tem os autores, POL1-004) e nenhuma fonte em lote cobre a Polônia (sem ESPN).",
        "- **Cartões, estádio e árbitro:** nenhuma fonte em lote (o football-data não traz cartões da Polônia). A ficha de "
        "cada jogo no 90minut (mecz.php, desde 1988/89, menos 1990/91 a 1993/94) traz o árbitro e as escalações: fonte "
        "possível para depois (cerca de 9 mil fichas). Público só onde o 90minut tem.",
        "- **Jogos de acesso e rebaixamento contra clubes da 2ª divisão:** ficam de fora.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
