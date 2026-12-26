"""Monta o pacote do campeonato austríaco (aut-1), 1911/12 a 2025/26, e o relatório docs/coleta/aut-1.md.

Base dos jogos: o calendário do ogol (data, hora e rodada) em todas as temporadas, o clube pelo código do ogol. A fase
regular são os jogos com rodada, separada dos grupos finais pelo primeiro encontro de cada par; os grupos finais
(1985/86 a 1992/93: grupo do título; desde 2018/19: grupos do título e de rebaixamento, com a metade dos pontos) pelas
tabelas da Wikipédia. O grupo intermediário com clubes da 2ª divisão (1985/86 a 1992/93) e os play-offs de acesso ficam
de fora; o play-off europeu (desde 2018/19) entra.
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (a página de cada temporada, casada pelos números).
Campeões: RSSSF (oostchamp.html); artilheiros: RSSSF (oosttops.html). Autores dos gols e cartões: ESPN, quando ela cobre.

Pontos: 2-1-0 até 1994/95, 3-1-0 depois.

Resultados de mesa: o jogo fica 3-0 para o vencedor (como o ogol registra); quando as tabelas contam os gols de campo
(os primeiros anos e os da guerra), eles ficam em "campo" e o cálculo das tabelas os usa (MESA e a regra do 3-0 do ogol).

Escopo (Guilherme, 02/12/2026): ver coleta/aut-1/edicoes.py.

Uso: python coleta/aut-1/importar.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
sys.path.append(str(AQUI.parent / "cze-1"))   # leitor das páginas de temporada da RSSSF (mesmo formato)
import clubes_aut as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import fuso  # noqa: E402
import intervalos  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_cze as rsssf  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import DADOS, OGOL_DESDE, RAIZ, TEMPORADAS, ano_fim, ano_inicio, nome_oficial, wiki_titulo  # noqa: E402
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "aut-1.md"
LOCAL = fuso.fuso("aut-1")   # fuso dos jogos (FUSO_LIGA de coleta/comum-europa/fuso.py)
# hora (PE-T1): de onde veio a hora local de cada jogo, a conferência entre as fontes e as horas do ogol que ficam de fora
N_HORA: Counter = Counter()
CONF_HORA: Counter = Counter()
MARCAS: dict = defaultdict(list)   # (temporada, "dia" ou "fora") -> jogos
OGOL_HORA_LOCAL = {t for t in TEMPORADAS if ano_inicio(t) <= 1964}   # o ogol já dá a hora local (até 1964/65)


def hora_ogol(data: str | None, hora: str | None, t: str, jogo: str) -> str | None:
    """Hora local pela hora do ogol, ou None. O ogol dá a hora no horário de Brasília (conferido com a ESPN);
    até 1964/65 (OGOL_HORA_LOCAL), já dá a local, porque com a de Brasília os jogos de inverno, de domingo à tarde,
    começariam às 18:00 ou depois, antes dos refletores.
    Fora de 08:00-22:59 locais, ou em outro dia, é a marca de hora desconhecida do ogol (o 00:00 de Lisboa, que ele mostra
    como 19:00 a 22:00 de Brasília, ou o 00:00 das temporadas antigas): fica sem hora, contada em MARCAS."""
    if not data or not hora:
        return None
    if t in OGOL_HORA_LOCAL:
        local = hora[:5]
    elif fuso.mudou_dia(data, hora, "ogol", "aut-1"):
        MARCAS[(t, "dia")].append(f"{jogo} ({data}, {hora[:5]} no ogol)")
        return None
    else:
        local = fuso.hora_local(data, hora, "ogol", "aut-1")
    if not local or not "08:00" <= local < "23:00":
        MARCAS[(t, "fora")].append(f"{jogo} ({data}, {hora[:5]} no ogol)")
        return None
    return local


def contar_hora(hora_e: str | None, hora_o: str | None, hora_f: str | None) -> None:
    N_HORA["espn" if hora_e else "ogol" if hora_o else "football-data" if hora_f else "sem"] += 1
    for (a, ha), (b, hb) in ((("ogol", hora_o), ("ESPN", hora_e)), (("football-data", hora_f), ("ESPN", hora_e)),
                             (("ogol", hora_o), ("football-data", hora_f))):
        if ha and hb:
            CONF_HORA[(a, b, ha == hb)] += 1


def texto_hora() -> str:
    """Parágrafo do relatório sobre a hora."""
    de = [f"{N_HORA[k]} {txt}" for k, txt in (("espn", "pela ESPN (em UTC)"), ("ogol", "pelo ogol (no horário de Brasília)"),
                                             ("football-data", "pelo football-data (no horário do Reino Unido)"))
          if N_HORA[k]]
    conf = []
    for a, b in (("ogol", "ESPN"), ("football-data", "ESPN"), ("ogol", "football-data")):
        n = CONF_HORA[(a, b, True)] + CONF_HORA[(a, b, False)]
        if n:
            conf.append(f"{a} e {b} dão a mesma hora em {CONF_HORA[(a, b, True)]} de {n} jogos")
    dia = sum(len(v) for (t, k), v in MARCAS.items() if k == "dia")
    fora = sum(len(v) for (t, k), v in MARCAS.items() if k == "fora")
    txt = (f"**Hora:** a hora local do jogo, no horário de Viena (`{LOCAL.key}`; PE-T1): "
           f"{', '.join(de) or 'nenhuma'}, convertidas por `coleta/comum-europa/fuso.py`. A ESPN vem na frente; depois, o "
           f"ogol; depois, o football-data.")
    if conf:
        txt += f" Conferência: {'; '.join(conf)}."
    if dia or fora:
        partes = [f"{dia} {'passa' if dia == 1 else 'passam'} da meia-noite no horário local"] if dia else []
        partes += [f"{fora} {'cai' if fora == 1 else 'caem'} antes das 08:00 ou depois das 22:59"] if fora else []
        txt += (f" {dia + fora} horas do ogol ficam de fora ({' e '.join(partes)}): é a marca de hora desconhecida do "
                f"ogol.")
    txt += (" Até 1964/65 o ogol já dá a hora local, e ela fica como vem: com a hora de Brasília, os jogos de "
            "inverno, de domingo à tarde, começariam às 18:00 ou depois, antes dos refletores.")
    return txt


DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()

ORDEM_FASES = {"Fase regional": 0, "Grupos": 0, "Liga": 0, "Fase regular": 0, "Grupo final": 3, "Grupo dos segundos": 3,
               "Grupo do título": 4, "Grupo intermediário": 5,
               "Grupo de rebaixamento": 6, "Desempate": 7, "Quartas de final": 7, "Semifinal": 8, "Final": 9, "Desempate da final": 10,
               "Play-off europeu": 11, "Play-off de rebaixamento": 12}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {
    # 1943/44 (AUT1-004): o ogol dá 30/01/1943, antes do início da temporada; a RSSSF (oost44) dá 30/01, 1-3
    "9704665": ("1944-01-30", 1, 3, "o ogol dá 30/01/1943 (ano errado); 30/01/1944 pela RSSSF"),
    # 1995/96 (AUT1-004): datas do transfermarkt (gesamtspielplan A1 1995), iguais às da RSSSF (oost96)
    "1107194": ("1995-09-02", 3, 0, "o ogol dá 02/08/1995; 02/09/1995 pelo transfermarkt e pela RSSSF"),
    "1107339": ("1996-04-30", 3, 0, "o ogol dá 02/05/1996 (a data da decisão); jogado em 30/04/1996, pelo transfermarkt "
                "e pela RSSSF"),
    "1107340": ("1996-05-04", 0, 1, "o ogol dá 02/05/1996; 04/05/1996 pelo transfermarkt e pela RSSSF"),
    "1107341": ("1996-05-04", 2, 0, "o ogol dá 02/05/1996; 04/05/1996 pelo transfermarkt e pela RSSSF"),
    "1107342": ("1996-05-04", 0, 3, "o ogol dá 02/05/1996; 04/05/1996 pelo transfermarkt e pela RSSSF"),
    "1115365": ("1986-08-29", 5, 0, "o ogol dá 4-0; 5-0 pela matriz da Wikipédia, com que fecham as tabelas da Wikipédia e "
                "da RSSSF"),
}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {
    "2018/19": [("2019-05-28", "Rapid Viena", "Mattersburg", 2, 0, "Play-off europeu", "play-off europeu, semifinal",
                 "Wikipédia"),
                ("2019-05-30", "Rapid Viena", "Sturm Graz", 1, 2, "Play-off europeu", "play-off europeu, final (ida)",
                 "Wikipédia"),
                ("2019-06-02", "Sturm Graz", "Rapid Viena", 0, 1, "Play-off europeu",
                 "play-off europeu, final (volta); 2-2 no total, o Rapid passou pelo gol fora", "Wikipédia")],
}
# códigos de fase do ogol fora da fase regular e dos grupos: desde 2018/19 é o play-off europeu; antes, desempate (os
# play-offs com a 2ª divisão saem por ter clube de fora da liga)
FASES_OGOL = {"1R", "2R", "QF", "SF", "F"}
# nomes da lista de artilheiros que já vêm na ordem nome-sobrenome
ARTILHEIROS_NOME: dict[str, str] = {}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {
    ("1960/61", "Rapid Viena", "Wacker Viena", "1961-04-15"): (
        0, 3, "interrompido aos 65' com 1-1, quando um torcedor agrediu um jogador do Wacker; a federação deu 0-3 (RSSSF, "
        "oost61)"),
    ("1968/69", "FC Kärnten", "Admira Wacker", "1968-10-20"): (
        3, 0, "3-1 em campo; o Admira fez 3 substituições, só 2 eram permitidas, e a federação deu 3-0 (RSSSF, oost69)"),
    ("1971/72", "Simmeringer SC", "LASK", "1971-12-14"): (
        0, 3, "interrompido aos 70' com 0-2; a federação deu 0-3 (RSSSF, oost72)"),
    ("2012/13", "Wacker Innsbruck (2002)", "Sturm Graz", "2012-11-24"): (
        0, 3, "interrompido aos 90+1' com 0-1; a federação deu 0-3 ao Sturm (RSSSF, oost2013; a matriz da Wikipédia dá 0-1)"),
}
NAO_REBAIXADOS: dict[tuple, str] = {
    ("2006/07", "Pasching"): "vendeu a licença, e o Austria Kärnten jogou 2007/08 no lugar dele (RSSSF, oost07)",
    # parecer da revisão de 26/12/2026 (item 1, D-18): fusão, troca de nome, desistência e falência fora da zona de
    # queda não são queda
    ("1931/32", "Nicholson Viena"): "o SC Nicholson jogou 1932/33 e passou a se chamar FC Wien em fevereiro de 1933 (RSSSF, "
                                    "oost33: \"SC Nicholson changed name to FC Wien in February 1933\"); no cadastro são dois "
                                    "clubes (pergunta ao Guilherme)",
    ("1943/44", "Markersdorf"): "desistiu no fim da temporada, e o Wiener Sport-Club ficou com a vaga (RSSSF, oost44: "
                                "\"At the end of the season, LSV Markersdorf/Pielach withdrew\")",
    ("1965/66", "SV Schwechat"): "fundiu-se (por um tempo) com o Austria Viena depois da temporada e perdeu a vaga, que ficou "
                                 "com o 1. Wiener Neustädter SC (RSSSF, oost66)",
    ("1970/71", "WSG Tirol"): "formou em 1971 com o Wacker Innsbruck a Spielgemeinschaft Wattens-Wacker Innsbruck (SSW "
                              "Innsbruck), que jogou 1971/72 (Wikipédia de, \"WSG Tirol\": \"1971 gelang es, mit dem "
                              "zweiten Tiroler Erstligisten, dem FC Wacker Innsbruck, eine Spielgemeinschaft einzugehen\")",
    ("1996/97", "VÖEST Linz"): "o FC Linz fundiu-se com o LASK no fim da temporada, e o Admira/Wacker (10º) jogou o play-off "
                               "de rebaixamento no lugar dele (RSSSF, oost97: \"LASK and FC Linz are to merge into LASK Linz "
                               "at the end of the season\")",
    ("2019/20", "Mattersburg"): "a falência veio depois da temporada; era o 10º, fora da zona de queda (o 12º)",
}
# na zona de queda e na temporada seguinte (D-18 d): sem a marca, com "rebaixado em campo, readmitido: <motivo>"
READMITIDOS: dict[tuple, str] = {
    ("1943/44", "Wiener Sport-Club"): "ficou com a vaga do Markersdorf, que desistiu (RSSSF, oost44: \"which enabled Wiener "
                                      "Sport-Club to keep their place\")",
    ("1965/66", "1. Wiener Neustädter SC"): "ficou com a vaga do Schwechat, que se fundiu com o Austria (RSSSF, oost66: "
                                            "\"thereby saving 1. Wiener Neustädter SC from relegation\")",
    ("2019/20", "WSG Tirol"): "ficou com a vaga do Mattersburg, que pediu falência em 05/08/2020",
}
EXPLICACOES: dict[str, list[str]] = {
    "1980/81": ["a tabela da Wikipédia e a da RSSSF dão 46-49 ao Wiener Sport-Club, mas a soma da tabela da Wikipédia não "
                "fecha (509 gols pró, 489 contra): pelos jogos são 69 gols sofridos (erro de digitação das fontes)"],
}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {
    "1935/36": [("Austria Viena", "Libertas Viena", "Liga", "o jogo não foi disputado e a federação deu derrota por 0-0 aos "
                 "dois (nota da tabela da Wikipédia)")],
}
# jogo do ogol que não entra, pelo código: id -> motivo (o 0-0 de 1936 é o jogo da derrota para os dois)
IGNORA_OGOL = {"9708762": "Austria Viena x Libertas Viena de 1936: não disputado, derrota para os dois"}
# resultado de mesa em que as tabelas contam os gols de campo (os primeiros anos; RSSSF: "awarded 1-1/win Hertha"):
# (temporada, mandante, visitante, data) -> (vencedor, gols de campo, gols de campo, motivo). Fica 3-0 para o vencedor, como
# o ogol registra os outros, com os gols de campo em "campo" (usados no cálculo das tabelas)
MESA: dict[tuple, tuple] = {
    ("1914/15", "Hertha Viena", "Wiener Sport-Club", "1915-03-21"): (
        "Hertha Viena", 1, 1, "empate de 1-1 em campo; vitória dada ao Hertha (RSSSF, oost15)"),
    ("1915/16", "Wiener Sport-Club", "Simmeringer SC", "1915-08-29"): (
        "Simmeringer SC", 4, 0, "4-0 em campo; o Sport-Club usou jogador irregular e a vitória foi dada ao Simmering (RSSSF, "
        "oost16)"),
    ("1938/39", "Amateure Fiat", "Wacker Wiener Neustadt", "1938-12-31"): (
        "Amateure Fiat", 0, 0, "não disputado; vitória dada ao Amateure Fiat, sem gols nas tabelas (\"DA\" no ogol)"),
    ("1940/41", "LASK", "FC Wien", "1940-10-20"): (
        "FC Wien", 0, 0, "3-3 em campo; o LASK usou jogador irregular e a vitória foi dada ao FC Wien, sem gols nas tabelas "
        "(RSSSF, oost41)"),
    ("1940/41", "Grazer SC", "LASK", "1941-02-16"): (
        "Grazer SC", 0, 0, "o LASK não compareceu; vitória dada ao Grazer SC, sem gols nas tabelas (RSSSF, oost41)"),
    ("1940/41", "Floridsdorfer AC", "Grazer SC", "1941-02-23"): (
        "Floridsdorfer AC", 0, 0, "o Grazer SC não compareceu; vitória dada ao Floridsdorfer AC, sem gols nas tabelas "
        "(RSSSF, oost41)"),
    ("1940/41", "LASK", "First Vienna", "1941-02-23"): (
        "First Vienna", 0, 0, "o LASK não compareceu; vitória dada ao First Vienna, sem gols nas tabelas (RSSSF, oost41)"),
    ("1940/41", "FC Wien", "LASK", "1941-04-06"): (
        "FC Wien", 0, 0, "o LASK não compareceu; vitória dada ao FC Wien, sem gols nas tabelas (RSSSF, oost41)"),
    ("1941/42", "Austria Viena", "Floridsdorfer AC", "1941-10-05"): (
        "Floridsdorfer AC", 0, 0, "3-2 em campo; o Austria usou jogador irregular e a vitória foi dada ao Floridsdorfer AC, "
        "sem gols nas tabelas (RSSSF, oost42)"),
    ("1942/43", "Wacker Viena", "Sturm Graz", "1942-08-30"): (
        "Wacker Viena", 0, 0, "0-0 em campo; o Sturm usou jogador irregular e a vitória foi dada ao Wacker (RSSSF, oost43)"),
    ("1942/43", "Reichsbahn Viena", "Wiener AC", "1943-04-25"): (
        "Reichsbahn Viena", 0, 0, "0-1 em campo; o Wiener AC usou jogador irregular e a vitória foi dada ao Ostbahn XI, sem gols "
        "nas tabelas (RSSSF, oost43)"),
}

# nome da época (D-03, AUT1-008): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome do
# clube, sem os patrocínios (Casino, Wüstenrot, Energie), como a RSSSF e a Wikipédia de cada temporada o escrevem; a
# Spielgemeinschaft de Innsbruck com o Wattens (1971-1986) pela de.wikipedia ("SSW Innsbruck")
EPOCAS: dict[str, list[tuple[str, str, str]]] = {
    "Red Bull Salzburg": [("Austria Salzburg", "1953/54", "2004/05")],
    "Austria Viena": [("Amateure", "1911/12", "1925/26"), ("Austria/WAC", "1973/74", "1976/77")],
    "Wacker Innsbruck": [("SSW Innsbruck", "1971/72", "1985/86"), ("Swarovski Tirol", "1986/87", "1991/92"),
                         ("Tirol Innsbruck", "1993/94", "2001/02")],
    "Admira Wacker": [("Admira", "1919/20", "1970/71")],
}

COMPETICAO = {
    "slug": "aut-1", "nome": "Campeonato Austríaco", "nome_curto": "Austríaco", "tipo": "liga", "nivel": 1,
    "pais": "AUT", "pais_nome": "Áustria", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Austríaco", "menu_painel": "Áustria · 1ª divisão",
    "do_painel": "do Campeonato Austríaco", "o_painel": "o Campeonato Austríaco",
    "observacao": "Os 114 títulos que a federação (ÖFB) reconhece, desde 1911/12: o campeonato de Viena até 1937/38, a "
                  "Gauliga Ostmark de 1938/39 a 1943/44 (período alemão; os campeões também jogaram o Campeonato Alemão, "
                  "competição ger-1), a liga nacional e a Bundesliga. Não inclui 1944/45 (interrompida, sem campeão).",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + ["2026/27"])}  # noqa: E501


def pontos(t: str) -> tuple[int, int, int]:
    return DOIS if ano_inicio(t) < 1995 else TRES


def minuto(s: str | None) -> tuple[int | None, int | None]:
    m = re.match(r"^(\d+)'?(?:\+(\d+)'?)?", s or "")
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


def _normal(s: str) -> str:
    s = s.replace("ø", "o").replace("Ø", "O").replace("æ", "ae").replace("å", "a").replace("Å", "A")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


# ------------------------------------------------------------------ fontes
def texto_wiki(t: str) -> str:
    return "\n".join(x.read_text(encoding="utf-8") for x in sorted((DADOS / "wikipedia").glob(f"{wiki_titulo(t)}*.wiki")))


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


def ler_wiki(t: str) -> dict:
    """Tabelas (clube pelo link) e matrizes (blocos) e o texto; {{nowrap|...}} desembrulhado (2016/17)."""
    txt = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", texto_wiki(t), flags=re.I)
    cod, vis = {}, {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, alvo.strip())
        vis.setdefault((nome or alvo).strip(), alvo.strip())

    def ident(alvo: str | None, nome: str) -> str:
        c = clubes.link(alvo, nome) if alvo else None
        c = c or clubes.link(vis.get((nome or "").strip()), nome) or getattr(clubes, "VISIVEIS", {}).get((nome or "").strip())
        if c is None:   # clube da 2ª divisão sem link, nas tabelas dela no mesmo artigo: só para se cair na 1ª (sem_cadastro)
            return f"?{nome} ({alvo})"
        return c

    caminho = wiki_gre.secao_em(txt)
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            x["clube"] = ident(m.group(1) if m else cod.get(x["codigo"]), x["nome"])
            x["ativo"] = x["vitorias"] is not None
            pw, pl_ = _num(tb["params"].get(f"PKwin_{x['codigo']}")), _num(tb["params"].get(f"PKloss_{x['codigo']}"))
            x["bonus"] = pw or 0   # o ponto a mais do vencedor nos pênaltis
            x["pk"] = (pw, pl_) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + (pw or 0) + (pl_ or 0)
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"])
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    tm = re.sub(r"(?i)#invoke:\s*sports table", "#invoke:sports results", txt)
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bloco = tm[mm.start():_fecha(tm, mm.start())]
        pens = {(a, b): (int(p), int(q)) for a, b, p, q in
                re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=[^\n]*?<sup>\s*\(?\s*(\d+)\s*[–-]\s*(\d+)", bloco)}
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = dict(re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)", bloco))
        notas = {(a, b): re.split(r"\|\s*[\w ]+=", v)[0].strip()
                 for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        jogos = []
        for (a, b), pl in g["jogos"].items():
            # o link da própria matriz primeiro: o mesmo código pode ser outro clube noutra tabela do artigo (1960/61: "LIN"
            # é o SVS Linz numa tabela e o LASK noutra; CL4-023); sem link na matriz, o código da tabela
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            for gm, gv in pl:
                n = notas.get((a, b), "")
                k = tuple(n.split("_"))
                if len(k) == 2 and k in notas:
                    n = notas[k]
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "pen": pens.get((a, b)), "nota": limpar(n) or None})
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start())})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho}


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"aut1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
        if o["resultado"] in ("ADI", "ANU") or str(o["id"]) in IGNORA_OGOL:
            continue
        m = clubes.ogol(o["mandante_id"], t) or clubes.esd(o["mandante"])
        v = clubes.ogol(o["visitante_id"], t) or clubes.esd(o["visitante"])
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        res.append({"data": o["data"], "hora": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"], "rodada": int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": (f"data e placar corrigidos: {corr[3]}" if corr else None), "pen": None,
                    "regular": bool(r) or not (o["fase"] or ""),
                    "fase_fixa": (("Play-off europeu" if t >= "2018/19" else "Desempate")
                                  if (o["fase"] or "") in FASES_OGOL else None)})
    # datas do ogol x RSSSF (mesmo par e mesmo placar): com o mesmo dia e mês e outro ano, o ano do ogol está errado
    # (1926/27, 1943/44); as outras diferenças (muitas são a data da rodada na RSSSF) ficam, contadas no relatório
    rs = datas_rsssf(t)
    for j in res:
        if not j["data"] or j["gm"] is None or str(j["ogol"]["id"]) in CORRIGE_OGOL:
            continue
        cand = [x for x in rs if j["m"] in x[0] and j["v"] in x[1] and (x[2], x[3]) == (j["gm"], j["gv"])]
        if len(cand) != 1 or cand[0][4] is None:   # D-228: a RSSSF dá só o intervalo da rodada (ver intervalos_rsssf)
            continue
        # data do ogol fora da temporada, com o mesmo dia e mês da RSSSF: o ano do ogol está errado
        fora = not (f"{ano_inicio(t)}-06-15" <= j["data"] <= f"{ano_inicio(t) + 1}-07-31")
        if fora and cand[0][4][5:] == j["data"][5:]:
            j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"data da RSSSF; o ogol dá {j['data']} (ano errado)"
            j["data_ogol"], j["data"] = j["data"], cand[0][4]
            continue
        # senão, o ano da data da RSSSF é o mais perto da data do ogol (2019/20 foi até julho de 2020)
        validas = []
        for a in (ano_inicio(t), ano_inicio(t) + 1):
            try:
                validas.append((abs((date.fromisoformat(f"{a}{cand[0][4][4:]}") - date.fromisoformat(j["data"])).days),
                                f"{a}{cand[0][4][4:]}"))
            except ValueError:   # 29/02 fora de ano bissexto
                pass
        d_rs = min(validas)[1] if validas else j["data"]
        if d_rs != j["data"]:
            j["data_rs"] = d_rs
    return res


def football_data() -> dict[str, list[dict]]:
    res = defaultdict(list)
    arq = DADOS / "football-data" / "AUT.csv"
    if not arq.exists():
        return res
    with open(arq, encoding="utf-8-sig") as f:
        for x in csv.DictReader(f):
            if not x.get("HG"):
                continue
            d, mth, y = x["Date"].split("/")
            data = f"{y if len(y) == 4 else '20' + y}-{mth}-{d}"
            a_, b_ = x["Season"].split("/")
            res[f"{a_}/{b_[-2:]}"].append({"data": data, "hora": x.get("Time") or None, "m": clubes.esd(x["Home"]),
                                     "v": clubes.esd(x["Away"]), "nm": x["Home"], "nv": x["Away"],
                                     "gm": int(x["HG"]), "gv": int(x["AG"])})
    return res


def carregar_espn() -> dict[str, list[dict]]:
    res = {}
    for arq in sorted((DADOS / "espn").glob("aut1_*.json")):
        jogos = []
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL"):
                continue
            utc = datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00"))
            jogos.append(dict(j, data=utc.astimezone(LOCAL).date().isoformat(), utc=utc, gm=int(j["gols_mandante"]),
                              gv=int(j["gols_visitante"])))
        if jogos:
            res[arq.stem[5:].replace("-", "/")] = jogos
    return res


def votar_espn(ogol: dict[str, list[dict]], espn: dict[str, list[dict]]) -> dict[str, str]:
    """Código do clube na ESPN -> chave, pelos jogos de mesma data (±1 dia) e mesmo placar no ogol."""
    votos: dict[str, Counter] = defaultdict(Counter)
    for t, jogos in espn.items():
        por_dia = defaultdict(list)
        for b in ogol.get(t, []):
            if b["data"] and b["gm"] is not None:
                por_dia[(b["data"], b["gm"], b["gv"])].append(b)
        for j in jogos:
            d = date.fromisoformat(j["data"])
            cand = [b for k in (-1, 0, 1) for b in por_dia.get(((d + timedelta(days=k)).isoformat(), j["gm"], j["gv"]), [])]
            if len(cand) == 1:
                votos[j["mandante_id"]][cand[0]["m"]] += 1
                votos[j["visitante_id"]][cand[0]["v"]] += 1
    return {k: c.most_common(1)[0][0] for k, c in votos.items()}


def campeoes_rsssf() -> dict[str, str]:
    """oostchamp.html: "1911/12  Rapid"; "1944/45    not awarded" fica de fora."""
    t = rsssf.texto(DADOS / "rsssf" / "oostchamp.html")
    res = {}
    for m in re.finditer(r"^(\d{4}/\d{2})\s+([^\s\d\[].*?)\s*$", t, re.M):
        nome = re.split(r"\s{2,}\d+-\d+", m.group(2))[0].strip()
        if "not awarded" not in nome:
            res[m.group(1)] = nome
    return res


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    from edicoes import rsssf_urls
    for url in rsssf_urls(t):
        arq = DADOS / "rsssf" / url.rsplit("/", 1)[1]
        if arq.exists():
            return rsssf.texto(arq), url
    return None


# nomes curtos das páginas de temporada da RSSSF que o cadastro não reconhece sozinho
RSSSF_APELIDOS = {
    "sportclub": "Wiener Sport-Club", "sport-club": "Wiener Sport-Club", "wr. neustadt": "1. Wiener Neustädter SC",
    "austria": "Austria Viena", "austria w": "Austria Viena", "austria salzburg": "Red Bull Salzburg",
    "vienna": "First Vienna", "wacker": "Wacker Viena", "admira": "Admira Wacker", "admira/wacker": "Admira Wacker",
    "wac": "Wiener AC", "waf": "Wiener AF", "gak": "Grazer AK", "fac": "Floridsdorfer AC", "bac": "Brigittenauer AC",
    "kapfenberg": "Kapfenberger SV", "simmering": "Simmeringer SC", "svs linz": "SVS Linz", "voest": "VÖEST Linz",
    "linz": "VÖEST Linz", "klagenfurt": "FC Kärnten", "innsbruck": "Wacker Innsbruck", "tirol": "Wacker Innsbruck",
    "graz": "Grazer SC", "oberlaa": "Rapid Oberlaa", "ostmark": "FC Ostmark", "olympia": "Olympia 33",
}
FIM_1A_DIVISAO = re.compile(r"^\s*(2\.\s*Division|2\.\s*Liga|Second|Erste Liga|Regional|Landesliga|Tauernliga|Relegation|"
                            r"Promotion|Mittleres|Middle|Nationalliga B|Staatsliga B|Liga B|Topscorers|Cup)", re.I)


MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}


# D-228: cabeçalho de rodada com só o intervalo de datas ("Round 9 [Sep 14,15]", "[Aug 10-11]", "[Jul 30-Aug 1]"; na 1ª
# divisão, só 1996/97 e 1997/98)
INTERVALO_RS = re.compile(r"^\s*(?:Round\s+\d+\s*)?\[\s*([A-Z][a-z]{2})\.?\s+(\d{1,2})\s*(?:-|,)\s*(?:([A-Z][a-z]{2})\.?\s+)?"
                          r"(\d{1,2})\s*\]\s*$")


def _rsssf_1a(t: str) -> tuple[list, list]:
    """Jogos da 1ª divisão na página da temporada da RSSSF: (os com data, os de rodada com só o intervalo de datas).
    Com data: (mandantes, visitantes, gols, gols, data). Sob intervalo (D-228): (mandantes, visitantes, gols, gols, 1º dia,
    último dia); o W.O. ("X awd Y") vem com os gols None."""
    pg = pagina_rsssf(t)
    if not pg:
        return [], []

    def dia(mes: int, d: str) -> str:
        return f"{ano_inicio(t) if mes >= 7 else ano_inicio(t) + 1}-{mes:02d}-{int(d):02d}"
    res, sob_iv, data, iv, vistos = [], [], None, None, 0
    for l in pg[0].split("\n"):
        if FIM_1A_DIVISAO.match(l) and vistos:
            break
        if re.match(r"^\s*\d+\.\s*\S", l):
            vistos += 1
        m = INTERVALO_RS.match(l)
        if m and m.group(1) in MESES and (m.group(3) or m.group(1)) in MESES:
            data, iv = None, (dia(MESES[m.group(1)], m.group(2)), dia(MESES[m.group(3) or m.group(1)], m.group(4)))
            continue
        m = re.search(r"\[([A-Z][a-z]{2}) (\d+)", l) if re.match(r"^\s*(\[|Round)", l) else None
        if m and m.group(1) in MESES:
            data, iv = dia(MESES[m.group(1)], m.group(2)), None
            continue
        m = re.match(r"^\s*(\S.*?)\s+awd\s+(\S.*?)(?:\s{2,}|\t|\[|$)", l) if iv else None
        if m:   # W.O. sob o intervalo ("Admira/Wacker  awd Linz  [awarded 0-3 ...]")
            sob_iv.append((nome_rs(m.group(1)), nome_rs(m.group(2)), None, None) + iv)
            continue
        m = re.match(r"^\s*(\S.*?)\s+(\d+)\s*[-:]\s*(\d+)\s+(\S.*?)(?:\s{2,}|\t|\[|$)", l)
        if m and iv:
            # sob o intervalo, o jogo com a própria data na linha ("Linz  0-0 LASK  [Oct 5]", adiado) fica com ela
            p = re.search(r"\[([A-Z][a-z]{2}) (\d{1,2})\]\s*$", l)
            if p and p.group(1) in MESES:
                res.append((nome_rs(m.group(1)), nome_rs(m.group(4)), int(m.group(2)), int(m.group(3)),
                            dia(MESES[p.group(1)], p.group(2))))
            else:
                sob_iv.append((nome_rs(m.group(1)), nome_rs(m.group(4)), int(m.group(2)), int(m.group(3))) + iv)
            continue
        if m and data:
            res.append((nome_rs(m.group(1)), nome_rs(m.group(4)), int(m.group(2)), int(m.group(3)), data))
    return res, sob_iv


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """Jogos da 1ª divisão com data na página da temporada da RSSSF: "[Aug 22]" (às vezes a data da rodada) e
    "Mandante  2-5 Visitante". O ano sai da temporada (de julho em diante, o ano de início). Os de rodada com só o
    intervalo de datas vêm com a data None (D-228; ver intervalos_rsssf): contam no casamento pelo par e placar, mas não
    dão data."""
    com_data, sob_iv = _rsssf_1a(t)
    return com_data + [x[:4] + (None,) for x in sob_iv if x[2] is not None]


def intervalos_rsssf(t: str) -> list[tuple]:
    """Jogos da 1ª divisão de rodada com só o intervalo de datas na RSSSF (D-228): (mandantes, visitantes, gols, gols,
    1º dia, último dia)."""
    return _rsssf_1a(t)[1]


def texto_intervalo(d1: str, d2: str) -> str:
    """'1996-09-14', '1996-09-15' -> '14 e 15/09'; atravessando o mês, '30/07 e 01/08'; o do módulo comum (intervalos.py:
    o dia do mesmo mês sem o zero, '8 e 9/03')."""
    return intervalos.dias_intervalo(d1, d2)


def nome_rs_1(s: str) -> str | None:
    return RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(s)


def nome_rs(s: str) -> set:
    c = RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(s)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """Notas "X awd Y [nota]" da 1ª divisão na página da temporada da RSSSF: jogos decididos fora de campo."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    linhas, res, vistos = pg[0].split("\n"), [], 0
    for i, l in enumerate(linhas):
        if FIM_1A_DIVISAO.match(l) and vistos:
            break
        if re.match(r"^\s*\d+\.\s*\S", l):
            vistos += 1
        m = re.match(r"^\s*(\S.*?)\s+awd\s+(\S.*?)(?:\s{2,}|\t|\[|$)(.*)", l)
        if not m:
            continue
        nota, k = m.group(3).strip(), i + 1
        while "]" not in nota and k < len(linhas) and k < i + 4:   # a nota continua nas linhas de baixo
            nota += " " + linhas[k].strip()
            k += 1
        res.append((nome_rs(m.group(1)), nome_rs(m.group(2)), re.sub(r"\s+", " ", nota).strip()))
    return res


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra (o ponto a mais do vencedor nos pênaltis de 1987)."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j.get("dois"):   # derrota para os dois: um jogo e uma derrota para cada, sem gols
            for c in (j["m"], j["v"]):
                t[c][0] += 1
                t[c][3] += 1
            continue
        if j["gm"] is None:
            continue
        cm, cv = j.get("campo") or (j["gm"], j["gv"])   # resultado de mesa: as tabelas contam os gols de campo
        for c, gp, gc, gp_t, gc_t in ((j["m"], j["gm"], j["gv"], cm, cv), (j["v"], j["gv"], j["gm"], cv, cm)):
            x = t[c]
            x[0] += 1; x[4] += gp_t; x[5] += gc_t
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += pts[k - 1]
        if j["gm"] == j["gv"] and j["fase"] == "Liga" and (j.get("pen") or j.get("pen_venc")):
            t[j.get("pen_venc") or (j["m"] if j["pen"][0] > j["pen"][1] else j["v"])][7] += 1
    return t


def ordenar(t, ajuste, criterio, jogos, pts) -> list[str]:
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
            mini = calcular([j for j in jogos if j["m"] in g and j["v"] in g], pts)
            g.sort(key=lambda c: (-(mini[c][6] + mini[c][7]), -(mini[c][4] - mini[c][5]), *geral(c)))
        else:
            g.sort(key=geral)
        res += g
    return res


def pub_wiki(x: dict, pts) -> list[int]:
    v, e, d = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"],
            pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
LINHA_TAB = re.compile(r"^\s*(\d+)\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(-?\d+)(?:\s+(-?\d+))?(?:\s.*)?$")


def tabela_rsssf(t: str) -> tuple[list[dict], str] | None:
    """A primeira tabela da página da temporada: o formato do tcheco ("1.Pafos FC 26 20 2 4 50-12 62") ou o antigo, em
    colunas ("1. APOEL Nicosia  14 12 0 2 52 15 [GD] 24")."""
    pg = pagina_rsssf(t)
    if not pg:
        return None
    tbs = rsssf.tabelas(pg[0])
    if tbs:
        return tbs[0], pg[1]
    texto = pg[0][pg[0].find("Final Table"):]
    cab = next((l for l in texto.split("\n") if "Played" in l), "")
    gd_antes = re.search(r"\bGD\b.*Points", cab) is not None
    linhas = []
    for l in texto.split("\n"):
        m = LINHA_TAB.match(l.replace("\t", " "))
        if m:
            pos, nome, j, v, e, d, gp, gc, a, b = m.groups()
            pts = int(b) if (b is not None and gd_antes) else int(a)
            linhas.append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v), "empates": int(e),
                           "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc), "pontos": pts})
        elif linhas and l.strip() and not l.startswith(("-", " ")) and not re.match(r"^\s*\d+\.", l):
            break
    return (linhas, pg[1]) if linhas else None


def sem_cadastro(t: str, tbs: list[dict]) -> None:
    for tb in tbs:
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")


def fora_do_campeonato(tb: dict) -> bool:
    """Tabela de outra competição no mesmo artigo: a 2ª divisão (First League, 2. Liga), a 3ª (Regionalliga, Landesliga),
    o grupo intermediário com a 2ª divisão (1985/86 a 1992/93) e os play-offs de acesso e rebaixamento."""
    return bool(re.search(r"(?i)second league|first league|2\. liga|erste liga|regionalliga|regional league|middle play|mittleres|"
                          r"promotion|relegation play|landesliga|tauernliga|staatsliga b|\bliga b\b",
                          " / ".join(tb["caminho"] or [])))


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    cs = {x["clube"] for x in tb["ativos"]}
    js = []
    for b in W["blocos"]:
        if not b["clubes"] <= cs:
            ocorr.append(f"matriz da Wikipédia com outros clubes, fora do pacote: {sorted(b['clubes'] - cs)}")
            continue
        for j in b["jogos"]:
            nota = j["nota"]
            js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": "Liga",
                       "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                       "fonte_id": None, "especial": None, "pen": None,
                       "obs": (f"nota da matriz da Wikipédia: {nota}" if nota else None)})
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


def blocos_da(W: dict, cs: set) -> list[dict]:
    """Blocos da matriz de uma fase: todos com os clubes dela (a liga de 10 tem dois, rodadas 1-18 e 19-36); aceita um clube
    a menos (clube excluído no meio da temporada só está no primeiro)."""
    return [b for b in W["blocos"] if b["clubes"] <= cs and len(b["clubes"]) >= len(cs) - 1]


def separar(jogos: list[dict], so: set) -> tuple[list[dict], list[dict]]:
    """Fase regular (o primeiro jogo de cada par mandante x visitante, pela data, entre os clubes de `so`) e o resto."""
    vistos, regular, resto = set(), [], []
    for j in sorted(jogos, key=lambda j: (j["data"] or "9999", j["rodada"] or 0)):
        if (j["m"], j["v"]) in vistos or not {j["m"], j["v"]} <= so:
            resto.append(j)
        else:
            vistos.add((j["m"], j["v"]))
            regular.append(j)
    return regular, resto


def liga_ogol(t: str, W: dict, jogos: list[dict], ocorr: list[str]) -> dict:
    tbs = [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)]
    sem_cadastro(t, tbs)
    cs_reg = {c for j in jogos if j["regular"] for c in (j["m"], j["v"])}
    maior = max(tbs, key=lambda tb: (len({x["clube"] for x in tb["ativos"]} & cs_reg), len(tb["ativos"])))
    liga = {x["clube"] for x in maior["ativos"]}
    fora = [j for j in jogos if not {j["m"], j["v"]} <= liga]
    if fora:
        ocorr.append(f"{len(fora)} jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou "
                     f"play-off com a 2ª divisão), fora do pacote; ex.: {fora[0]['m']} x {fora[0]['v']} ({fora[0]['data']})")
    jogos = [j for j in jogos if j not in fora]
    if t in EXCLUI_CLUBE:
        c, motivo = EXCLUI_CLUBE[t]
        ocorr.append(f"{c}: {motivo}; os {sum(1 for j in jogos if c in (j['m'], j['v']))} jogos dele ficam no pacote")
    fixos = [j for j in jogos if j.get("fase_fixa")]   # desempates, fora da fase regular e dos grupos
    for j in fixos:
        j["fase"] = j["fase_fixa"]
    base_js = [j for j in jogos if not j.get("fase_fixa")]
    grupos_tb = [tb for tb in tbs if tb is not maior and {x["clube"] for x in tb["ativos"]} < liga]
    if not grupos_tb:
        e = {"fase": "Liga", "grupo": None, "tb": maior, "rs": None, "jogos": base_js, "base": [], "sem_jogos": False}
        formato = "pontos corridos (turno e returno)"
        if len(maior["ativos"]) == 10 and ano_inicio(t) >= 1974:
            formato = "pontos corridos (quatro turnos)"
        if fixos:
            formato += "; play-off europeu" if any(j["fase"] == "Play-off europeu" for j in fixos) else "; desempate em jogo extra"
        return {"etapas": [e], "jogos": jogos, "ordem": None, "formato": formato,
                "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": True}
    regular, resto = separar([j for j in base_js if j["regular"]], liga)
    resto += [j for j in base_js if not j["regular"]]
    for j in regular:
        j["fase"] = "Fase regular"
    etapas = [{"fase": "Fase regular", "grupo": None, "tb": maior, "rs": None, "jogos": regular, "base": [],
               "sem_jogos": False}]
    ordem_reg = [x["clube"] for x in maior["ativos"]]
    if t in TRIANGULAR:
        nomes = ["Desempate da final"]
    else:
        nomes = ["Grupo do título", "Grupo de rebaixamento"]
    grupos_tb.sort(key=lambda tb: min(ordem_reg.index(x["clube"]) for x in tb["ativos"]))
    sobra = list(resto)
    for tb, fase in zip(grupos_tb, nomes):
        cs = {x["clube"] for x in tb["ativos"]}
        cand = [j for j in sobra if {j["m"], j["v"]} <= cs]
        js, _ = separar(cand, cs)
        sobra = [j for j in sobra if j not in js]
        for j in js:
            j["fase"] = fase
        base = [j for j in regular if j["m"] in cs or j["v"] in cs]
        etapas.append({"fase": fase, "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": False})
    if sobra:   # jogos entre clubes da 1ª no grupo de acesso e rebaixamento com a 2ª divisão (fora do escopo)
        ocorr.append(f"{len(sobra)} jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de "
                     f"acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: {sobra[0]['m']} x {sobra[0]['v']} "
                     f"({sobra[0]['data']})")
        jogos = [j for j in jogos if j not in sobra]
    ordem = [x["clube"] for nome in nomes for e in etapas if e["fase"] == nome for x in e["tb"]["ativos"]]
    ordem += [c for c in ordem_reg if c not in ordem]
    if t in TRIANGULAR:
        formato = "pontos corridos (turno e returno); três clubes empatados no 1º lugar decidiram o título num triangular"
    elif len(grupos_tb) == 2:
        formato = ("fase regular em turno e returno; grupos do título e de rebaixamento em turno e returno, com a metade "
                   "dos pontos da fase regular")
    else:   # a divisão dos pontos ao meio começa em 1988/89; até 1987/88 eles se somam (RSSSF oost86; AUT1-006)
        formato = (f"fase regular em turno e returno; grupo do título ({len(grupos_tb[0]['ativos'])} clubes) em turno e "
                   "returno, " + ("com a metade dos pontos da fase regular" if ano_inicio(t) >= 1988 else
                                  "somando os pontos da fase regular")
                   + "; os outros vão ao grupo intermediário com a 2ª divisão (fora do pacote)")
    if fixos:
        formato += "; play-off europeu" if any(j["fase"] == "Play-off europeu" for j in fixos) else "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """oosttops.html: "1920/21 Uridil (Rapid)   35 (24)"; vários na mesma linha ("Dienst (Rapid), Stojaspal (Austria
    Wien)" ou "Maierhofer, Jantscher (Salzburg)"); empate na linha seguinte, sem a temporada. Quase sempre só o sobrenome."""
    res, t = [], None
    for l in rsssf.texto(DADOS / "rsssf" / "oosttops.html").split("\n"):
        m = re.match(r"^(\d{4}/\d{2})?\s+(\S.*?\))\s{2,}(\d+)\s+\(\d+\)\s*$", l.replace("\t", "  "))
        if not m:
            if l.strip() and not l.startswith(" "):
                t = None
            continue
        if m.group(1):
            t = m.group(1)
        if t not in TEMPORADAS:
            continue
        for nomes, clube_txt in re.findall(r"\s*([^()]+?)\s*\(([^)]*)\),?", m.group(2)):
            c = clubes.esd(clube_txt) if " and " not in clube_txt else None
            if c is None:
                ocorr[t].append(f"artilheiro sem um clube só na lista da RSSSF: {nomes} ({clube_txt})")
            for nome in (x.strip() for x in nomes.split(",")):
                res.append({"temporada": t, "jogador": nome, "clube": clubes.exibicao(c) if c else None,
                            "gols": int(m.group(3)), "fonte": "RSSSF (tableso/oosttops.html)"})
    for x in res:
        if (x["temporada"], x["jogador"]) in ARTILHEIRO_CLUBE:
            c, motivo = ARTILHEIRO_CLUBE[(x["temporada"], x["jogador"])]
            ocorr[x["temporada"]].append(f"artilheiro {x['jogador']}: {c} em vez de {x['clube']} ({motivo})")
            x["clube"] = c
    return artilheiros_de(ocorr, {x["temporada"] for x in res}) + res


# artilheiro com o clube diferente na lista da RSSSF: (temporada, jogador) -> (clube, motivo)
ARTILHEIRO_CLUBE = {
    ("1969/70", "Kaltenbrunner"): ("Wiener Sport-Club", "a lista da Wikipédia alemã e o artigo dele dão o Sport-Club em "
                                                         "1969/70; a RSSSF dá o Rapid, onde ele jogou até 1969 (AUT1-005)"),
}


def artilheiros_de(ocorr, ja: set) -> list[dict]:
    """Wikipédia alemã ("Liste der Fußball-Torschützenkönige (Österreich)") para as temporadas que a lista da RSSSF não
    tem (1911/12 a 1919/20): linhas "|[[...|1911/12]]", gols, média, "{{AUT|Artigo|Nome}}", idade, clube(s)."""
    arq = DADOS / "wikipedia-de" / "Torschuetzenkoenige_Oesterreich.wiki"
    if not arq.exists():
        return []
    res = []
    for linha in arq.read_text(encoding="utf-8").split("\n|-"):
        cel = [c.split("|", 1)[1].strip() if c.lstrip().startswith("align") else c.strip()
               for c in re.split(r"\n\|", linha) if c.strip()]
        if len(cel) < 6:
            continue
        m = re.search(r"\|(\d{4}/\d{2})\]\]", cel[0])
        if not m or m.group(1) in ja or m.group(1) not in TEMPORADAS:
            continue
        t = m.group(1)
        jog = re.search(r"\{\{[A-Z]{3}\|[^|}]*\|([^}]*)\}\}", cel[3])
        alvos = re.findall(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", cel[5])
        c = clubes.esd(alvos[0][1] or alvos[0][0]) if len(alvos) == 1 else None
        if len(alvos) != 1:
            ocorr[t].append(f"artilheiro sem um clube só na lista da Wikipédia alemã: {jog.group(1) if jog else cel[3]} "
                            f"({', '.join(a[1] or a[0] for a in alvos)})")
        res.append({"temporada": t, "jogador": jog.group(1) if jog else limpar(cel[3]), "clube": clubes.exibicao(c) if c else None,
                    "gols": int(re.sub(r"\D", "", cel[1])),
                    "fonte": "Wikipédia (de): Liste der Fußball-Torschützenkönige (Österreich)"})
    return res


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp_rs = campeoes_rsssf()
    fd = football_data()
    espn = carregar_espn()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel, criterios = [], {}

    wikis = {t: ler_wiki(t) for t in TEMPORADAS}
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in TEMPORADAS + ["2026/27"] if t >= OGOL_DESDE}
    # clube que o ogol junta num código e a Wikipédia separa (Innsbruck, Klagenfurt): o membro da família que está nas
    # tabelas da temporada
    for t, js in ogol.items():
        cs = clubes_de.get(t, set())
        for j in js:
            for k in ("m", "v"):
                if cs and j[k] not in cs:
                    alt = [c for c in clubes.familia(j[k]) if c in cs]
                    if len(alt) == 1:
                        j[k] = alt[0]
    clubes_de["2026/27"] = {c for j in ogol["2026/27"] for c in (j["m"], j["v"])}
    for t, lista in EXTRAS_OGOL.items():
        for d, m, v, gm, gv, fase, obs, fonte in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": None, "regular": False,
                            "fase_fixa": fase})

    mapa_espn = votar_espn(ogol, espn)

    for t in TEMPORADAS:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        if t in ogol:
            # jogos que o ogol não tem e o football-data tem (grupos de classificação de 2016/17): entram pelo football-data
            for x in fd.get(t, []) if t in COMPLETA_FD else []:
                if x["m"] is None or x["v"] is None:
                    continue
                d = date.fromisoformat(x["data"])
                if any((j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] and
                       abs((date.fromisoformat(j["data"]) - d).days) <= 2 for j in ogol[t]):
                    continue
                ogol[t].append({"data": x["data"], "hora": None, "m": x["m"], "v": x["v"], "nm": x["nm"], "nv": x["nv"],
                                "gm": x["gm"], "gv": x["gv"], "rodada": None, "fonte": "football-data", "fonte_id": None,
                                "ogol": {"fase": "", "resultado": "", "id": None}, "fase": "Liga", "grupo": None,
                                "especial": None, "obs": "jogo que o ogol não tem: placar e data do football-data", "pen": None})
                ocorr[t].append(f"{x['m']} x {x['v']} ({x['data']}): o ogol não tem o jogo; entra {x['gm']}-{x['gv']} pelo "
                                f"football-data")
            for j in ogol[t]:
                for lado in ("m", "v"):
                    nomes[j[lado]][f"ogol:{j['n' + lado]}"].add(t)
            est = liga_ogol(t, W, ogol[t], ocorr[t])
        else:
            est = liga_wiki(t, W, pts, ocorr[t])
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        unica = len(etapas) == 1
        # tabela da RSSSF (a página da temporada) para conferir a da Wikipédia, casada pelo nome e, no que sobrar, pelos
        # números; nunca pela posição (CL4-037: em 2019/20 a posição trocava LASK e Red Bull Salzburg)
        trs = tabela_rsssf(t) if t >= OGOL_DESDE else None
        e0_ = max(etapas, key=lambda e: len(e["tb"]["ativos"]), default=None)
        if trs and e0_ and not e0_["rs"]:
            faltam = []
            ok = casar_tabela.casar(trs[0], e0_["tb"]["ativos"],
                                    lambda n: set(clubes.familia(nome_rs_1(n))) if nome_rs_1(n) else set(),
                                    lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], faltam)
            if ok:
                e0_["rs"], e0_["fonte_rs"] = ok, trs[1]
            elif faltam:
                ocorr[t].append(f"tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida): "
                                f"{', '.join(faltam)}")
        mz_w = defaultdict(list)
        pen_w = {}
        for b in W["blocos"]:
            for w in b["jogos"]:
                mz_w[(w["m"], w["v"])].append((w["gm"], w["gv"]))
                if w["pen"]:
                    pen_w[(w["m"], w["v"])] = w["pen"]

        if era_ogol:
            e0 = etapas[0]
            # ---- decididos fora de campo (sem placar no ogol): placar da matriz da Wikipédia
            for j in jogos:
                chave_d = (t, j["m"], j["v"], j["data"]) if (t, j["m"], j["v"], j["data"]) in DECIDIDOS else (t, j["m"], j["v"])
                if chave_d in DECIDIDOS and len(chave_d) == 4 and not j.get("especial"):
                    j["gm"], j["gv"], motivo = DECIDIDOS[chave_d]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
                    continue
                if j["gm"] is not None or (t, j["m"], j["v"], j["data"]) in MESA:
                    continue
                if (t, j["m"], j["v"]) in DECIDIDOS:
                    j["gm"], j["gv"], motivo = DECIDIDOS[(t, j["m"], j["v"])]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    continue
                # a matriz da fase do jogo (todos os blocos dela: 1-18 e 19-36 na liga de 10), sem o placar dos outros
                # jogos do mesmo par nessa fase
                e_j = next((e for e in etapas if j in e["jogos"]), etapas[0])
                cs_e = {x["clube"] for x in e_j["tb"]["ativos"]}
                cand = [(w["gm"], w["gv"]) for b in blocos_da(W, cs_e) for w in b["jogos"]
                        if (w["m"], w["v"]) == (j["m"], j["v"])] or list(mz_w.get((j["m"], j["v"]), []))
                for k in e_j["jogos"]:
                    if k is not j and (k["m"], k["v"]) == (j["m"], j["v"]) and k["gm"] is not None and (k["gm"], k["gv"]) in cand:
                        cand.remove((k["gm"], k["gv"]))
                if not cand:
                    raise SystemExit(f"{t}: jogo sem placar no ogol ({j['ogol']['resultado']}) e sem a matriz da Wikipédia: "
                                     f"{j['m']} x {j['v']} ({j['data']})")
                j["gm"], j["gv"] = cand[0]
                j["especial"] = "awd"
                j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); placar "
                            f"oficial pela matriz da Wikipédia")
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} "
                                f"pela matriz da Wikipédia")
            for j in jogos:
                mesa = MESA.get((t, j["m"], j["v"], j["data"]))
                if mesa:
                    venc, cm, cv, motivo = mesa
                    j["campo"] = (cm, cv)
                    j["gm"], j["gv"] = (3, 0) if venc == j["m"] else (0, 3)
                    j["especial"], j["trocado"] = "awd", True
                    j["obs"] = f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
            if t in PENALTIS:
                for j in jogos:
                    if j["gm"] == j["gv"] and (j["m"], j["v"]) in pen_w:
                        j["pen"] = pen_w[(j["m"], j["v"])]
                sem = [j for j in jogos if j["gm"] == j["gv"] and not j["pen"]]
                pk = {x["clube"]: x["pk"][0] or 0 for x in e0["tb"]["ativos"] if x["pk"]}
                feitas = Counter(j["m"] if j["pen"][0] > j["pen"][1] else j["v"] for j in jogos if j["pen"])
                for j in sem:   # o vencedor pela contagem de vitórias nos pênaltis da tabela
                    falta_m, falta_v = pk.get(j["m"], 0) - feitas[j["m"]], pk.get(j["v"], 0) - feitas[j["v"]]
                    if (falta_m, falta_v) in ((1, 0), (0, 1)) and sum(1 for k in sem if j["m"] in (k["m"], k["v"])) == 1:
                        j["pen_venc"] = j["m"] if falta_m else j["v"]
                        j["obs"] = (f"empate; {j['pen_venc']} venceu nos pênaltis (pela contagem da tabela da Wikipédia; o "
                                    f"placar dos pênaltis não está nas fontes)")
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): empate sem os pênaltis na matriz da Wikipédia; "
                                        f"{j['pen_venc']} venceu, pela contagem da tabela")
                    else:
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): empate sem os pênaltis na matriz da Wikipédia")
            for m, v, fase, motivo in DERROTA_DOIS.get(t, []):
                e_ = next(e for e in etapas if e["fase"] == fase)
                j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": fase, "grupo": None, "rodada": None,
                     "data": None, "hora": None, "fonte": "Wikipédia (tabela)", "fonte_id": None, "especial": "awd", "pen": None,
                     "obs": f"derrota para os dois: {motivo}", "dois": True}
                e_["jogos"].append(j)
                jogos.append(j)
                ocorr[t].append(f"{m} x {v}: derrota para os dois ({motivo})")
            mz_reg = defaultdict(list)
            for e in etapas:
                blocos_e = blocos_da(W, {x["clube"] for x in e["tb"]["ativos"]})
                for w in (w for b in blocos_e for w in b["jogos"]):
                    if e is e0:
                        mz_reg[(w["m"], w["v"])].append((w["gm"], w["gv"]))
                    if not (w["nota"] and re.search(r"(?i)awarded|walk ?over|forfeit", w["nota"])):
                        continue
                    par = [j for j in e["jogos"] if (j["m"], j["v"]) == (w["m"], w["v"])]
                    if any(j["especial"] and (j["gm"], j["gv"]) == (w["gm"], w["gv"]) for j in par):
                        continue   # já resolvido (jogo sem placar no ogol)
                    cand = [j for j in par if not j["especial"]]
                    orig = re.search(r"(?i)original result:?\s*(\d+)\s*[–-]\s*(\d+)", w["nota"])
                    if len(cand) > 1 and orig:   # o jogo do par com o placar de campo da nota
                        cand = [j for j in cand if (j["gm"], j["gv"]) == (int(orig.group(1)), int(orig.group(2)))]
                    if len(cand) != 1:
                        continue
                    j = cand[0]
                    if (j["gm"], j["gv"]) != (w["gm"], w["gv"]):
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {w['gm']}-{w['gv']}, decidido fora de campo "
                                        f"(nota da matriz da Wikipédia); o ogol dá {j['gm']}-{j['gv']}")
                    j["gm"], j["gv"], j["especial"] = w["gm"], w["gv"], "awd"
                    j["obs"] = "resultado decidido fora de campo pela federação (nota da matriz da Wikipédia)"
            if not mz_reg:
                mz_reg = mz_w
            # ---- RSSSF: tabela e jogos da página da temporada (desde 1998)
            pg = pagina_rsssf(t)
            rs_jogos = []
            if pg:
                tbs_rs = rsssf.tabelas(pg[0])
                if False:
                    linhas = tbs_rs[0]
                    ok = [dict(x, clube=clubes.esd(x["nome"])) for x in linhas]
                    if {x["clube"] for x in ok} == {x["clube"] for x in e0["tb"]["ativos"]}:
                        e0["rs"] = ok
                    else:
                        ocorr[t].append(f"tabela da RSSSF com outros clubes: {sorted(str(x['clube']) for x in ok)}")
                for x in []:
                    m, v = clubes.esd(x["m"]), clubes.esd(x["v"])
                    if m and v and {m, v} <= {y["clube"] for y in e0["tb"]["ativos"]}:
                        rs_jogos.append(dict(x, cm=m, cv=v))
            if rs_jogos:
                pares = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in jogos)
                iguais = sum(1 for x in rs_jogos if pares[(x["cm"], x["cv"], x["gm"], x["gv"])])
                if iguais < 0.9 * len(rs_jogos):
                    ocorr[t].append(f"jogos da página da RSSSF fora da conferência: só {iguais} de {len(rs_jogos)} batem com o "
                                    f"ogol (a página mistura outras competições ou a leitura falhou)")
                    rs_jogos = []
            # ---- ogol x matriz da Wikipédia: placar diferente; fica a matriz quando fecha melhor com as tabelas ou, empatada,
            # quando o football-data ou a RSSSF concordam com ela
            fd_idx = defaultdict(list)
            for x in fd.get(t, []):
                fd_idx[(x["m"], x["v"])].append((x["gm"], x["gv"]))
            rs_idx = defaultdict(list)
            for x in rs_jogos:
                rs_idx[(x["cm"], x["cv"])].append((x["gm"], x["gv"]))
            pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e0["tb"]["ativos"]}]
            if e0["rs"]:
                pubs.append({x["clube"]: pub_rs(x)[:6] for x in e0["rs"]})

            def distancia(cs, qs=range(6)):
                c_ = calcular(e0["jogos"], pts)
                return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs if c in p_ for q in qs)
            difs = defaultdict(list)
            for j in jogos:
                pl = mz_reg.get((j["m"], j["v"]))
                if j["fase"] in ("Liga", "Fase regular") and j["fonte"] == "ogol" and not j["especial"] and pl and len(pl) == 1 \
                        and (j["gm"], j["gv"]) not in pl:
                    difs[frozenset((j["m"], j["v"]))].append(j)
            for par, js in difs.items():
                for grupo_js in ([js] if len(js) > 1 else []) + [[j] for j in js]:
                    if any(j.get("trocado") for j in grupo_js):
                        continue
                    antes = distancia(tuple(par))
                    antes_res = distancia(tuple(par), (1, 2, 3))
                    velhos = [(j["gm"], j["gv"]) for j in grupo_js]
                    for j in grupo_js:
                        j["gm"], j["gv"] = mz_reg[(j["m"], j["v"])][0]
                    d = distancia(tuple(par))
                    # W.O. dos primeiros anos: o ogol dá 3-0 e a matriz o placar de campo; as tabelas contam os gols de campo
                    # e a vitória dada pela federação. Fica o 3-0 (o resultado que vale), com o placar de campo na observação
                    if all(vp in ((3, 0), (0, 3)) for vp in velhos) and antes_res < distancia(tuple(par), (1, 2, 3)):
                        campos = [(j["gm"], j["gv"]) for j in grupo_js]
                        for j, vp, campo in zip(grupo_js, velhos, campos):
                            j["gm"], j["gv"], j["especial"], j["trocado"], j["campo"] = vp[0], vp[1], "awd", True, campo
                        # os gols das tabelas: os de campo (W.O. dos primeiros anos) ou os do 3-0 (placar de campo)
                        com_campo = distancia(tuple(par), (4, 5))
                        for j in grupo_js:
                            j["campo"] = None
                        usa_campo = com_campo < distancia(tuple(par), (4, 5))
                        if not usa_campo:
                            # as tabelas contam os gols do 3-0: é o placar de campo, e a matriz está errada (1960/61
                            # Schwechat 3-0 LASK, 1924/25 Hakoah 3-0 Amateure, pela RSSSF); W.O. assim vai em DECIDIDOS
                            for j, vp, campo in zip(grupo_js, velhos, campos):
                                j["especial"] = None
                                j["obs"] = f"placar do ogol, que fecha com as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}"
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {vp[0]}-{vp[1]} (ogol), que fecha com "
                                                f"as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}")
                            continue
                        for j, vp, campo in zip(grupo_js, velhos, campos):
                            j["campo"] = campo
                            j["obs"] = (f"resultado decidido fora de campo ({vp[0]}-{vp[1]} no ogol); placar de campo "
                                        f"{campo[0]}-{campo[1]} pela matriz da Wikipédia, cujos gols as tabelas contam")
                            ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {vp[0]}-{vp[1]} (W.O., ogol), que fecha "
                                            f"os resultados com as tabelas; placar de campo {campo[0]}-{campo[1]} pela matriz; "
                                            f"as tabelas contam os gols de campo")
                        continue
                    vts = [[f for f, ok in (("football-data", (j["gm"], j["gv"]) in fd_idx.get((j["m"], j["v"]), [])),
                                            ("RSSSF", (j["gm"], j["gv"]) in rs_idx.get((j["m"], j["v"]), []))) if ok]
                           for j in grupo_js]
                    if d < antes or (d == antes and all(vts)):
                        for j, vp, vt in zip(grupo_js, velhos, vts):
                            j["trocado"] = True
                            txt = f" (igual ao {' e à '.join(vt)})" if vt else ""
                            j["obs"] = f"placar da matriz da Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                            ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pela matriz da "
                                            f"Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                            + (", que fecha pior com as tabelas" if d < antes else ""))
                    else:
                        for j, vp in zip(grupo_js, velhos):
                            j["gm"], j["gv"] = vp
            # W.O. pelas notas da RSSSF: o ogol já traz o placar dado pela federação; aqui o jogo ganha a marca e a nota
            for a, b, nota in awd_rsssf(t):
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j["fonte"] == "ogol"]
                aw = re.search(r"awarded (\d+)[-:](\d+)", nota)
                if len(cand) > 1 and aw:
                    cand = [j for j in cand if (j["gm"], j["gv"]) == (int(aw.group(1)), int(aw.group(2)))]
                if len(cand) != 1:
                    ocorr[t].append(f"nota de W.O. da RSSSF sem um jogo do ogol: {sorted(a)} x {sorted(b)} [{nota}]")
                    continue
                j = cand[0]
                if not j["especial"]:
                    j["especial"] = "awd"
                    j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"resultado decidido fora de campo (RSSSF: \"{nota}\")"
            # D-228: rodada com só o intervalo de datas na RSSSF ("Round 9 [Sep 14,15]"; 1996/97 e 1997/98): o jogo fica com
            # o dia exato do ogol, a outra fonte; se ele cair fora do intervalo, a observação diz
            sob_iv, fora_iv, usados_iv = 0, [], set()
            for a, b, gm_, gv_, d1, d2 in intervalos_rsssf(t):
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j["fonte"] == "ogol" and j["data"]
                        and id(j) not in usados_iv
                        and ((j["gm"], j["gv"]) == (gm_, gv_) if gm_ is not None else j["especial"] == "awd")]
                if not cand:
                    ocorr[t].append(f"jogo de rodada com só o intervalo de datas na RSSSF ({texto_intervalo(d1, d2)}) sem "
                                    f"o jogo do ogol: {sorted(a)} x {sorted(b)}")
                    continue

                def longe(j, d1=d1, d2=d2):
                    d = date.fromisoformat(j["data"])
                    return 0 if d1 <= j["data"] <= d2 else min(abs((d - date.fromisoformat(x)).days) for x in (d1, d2))
                j = min(cand, key=longe)
                usados_iv.add(id(j))
                sob_iv += 1
                if d1 <= j["data"] <= d2:   # D-245 (26/12/2026): o dia do ogol, com a nota do intervalo
                    ivd = {"tipo": "intervalo", "ini": d1, "fim": d2, "dias": [d1, d2], "incerto": False}
                    j["obs"] = "; ".join(x for x in (j["obs"], intervalos.decidir(ivd, dia_fonte=j["data"], fonte="ogol")[1])
                                         if x)
                else:
                    fora_iv.append(j)
                    j["obs"] = ((j["obs"] + "; " if j["obs"] else "") + f"a RSSSF dá só o intervalo da rodada (data entre "
                                f"{texto_intervalo(d1, d2)}); fica a data do ogol, fora dele")
            if sob_iv:
                lista_fora = ", ".join(f"{j['m']} x {j['v']}, {j['data']}" for j in fora_iv)
                ocorr[t].append(f"{sob_iv} jogos de rodadas com só o intervalo de datas na RSSSF (\"[Sep 14,15]\"): fica o "
                                f"dia do ogol, com \"data entre ... (a página dá só o intervalo; dia do ogol)\" (D-245); {len(fora_iv)} fora do "
                                f"intervalo"
                                + (f" ({lista_fora})" if fora_iv else ""))
            ano_rs = [j for j in jogos if j.get("data_ogol")]
            if ano_rs:
                ocorr[t].append(f"{len(ano_rs)} datas do ogol com o ano errado, corrigidas pela RSSSF (mesmo dia e mês; ex.: "
                                f"{ano_rs[0]['m']} x {ano_rs[0]['v']}, {ano_rs[0]['data_ogol']} -> {ano_rs[0]['data']})")
            outra = [j for j in jogos if j.get("data_rs")]
            if outra:
                ocorr[t].append(f"{len(outra)} datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data "
                                f"da rodada; ex.: {outra[0]['m']} x {outra[0]['v']}, ogol {outra[0]['data']}, RSSSF "
                                f"{outra[0]['data_rs']})")
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]
                        and j["fonte"] == "ogol" and not j["especial"] and (j["gm"], j["gv"]) != (x["gm"], x["gv"])]
                if len(cand) != 1:
                    continue
                j = cand[0]
                # o par com os mesmos placares nas duas fontes, só em outra data (o ogol trocou as datas): fica o ogol
                par_og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"]) and k["fase"] == j["fase"])
                par_fd = Counter((y["gm"], y["gv"]) for y in fd.get(t, []) if (y["m"], y["v"]) == (j["m"], j["v"]))
                if par_og == par_fd:
                    continue
                vt = [f for f, ok in (("RSSSF", (x["gm"], x["gv"]) in rs_idx.get((j["m"], j["v"]), [])),
                                      ("matriz da Wikipédia", (x["gm"], x["gv"]) in mz_w.get((j["m"], j["v"]), []))) if ok]
                if vt:
                    velho = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = x["gm"], x["gv"]
                    j["obs"] = f"placar do football-data (igual à {' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {x['gm']}-{x['gv']} pelo football-data (igual à "
                                    f"{' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}")
            for e in etapas[1:]:
                cs = {x["clube"] for x in e["tb"]["ativos"]}
                bloco = next((b for b in W["blocos"] if b["clubes"] == cs), None)
                if bloco is None:
                    continue
                tem_e = Counter((j["m"], j["v"]) for j in e["jogos"])
                for w in bloco["jogos"]:
                    if tem_e[(w["m"], w["v"])]:
                        tem_e[(w["m"], w["v"])] -= 1
                        continue
                    j = {"m": w["m"], "v": w["v"], "nm": w["nm"], "nv": w["nv"], "gm": w["gm"], "gv": w["gv"], "fase": e["fase"],
                         "grupo": e["grupo"], "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                         "fonte_id": None, "especial": None, "pen": None,
                         "obs": "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data"}
                    e["jogos"].append(j)
                    jogos.append(j)
                    ocorr[t].append(f"{w['m']} x {w['v']} ({e['fase'].lower()}): o ogol não tem o jogo; entra "
                                    f"{w['gm']}-{w['gv']} pela matriz da Wikipédia, sem data")
            # ---- jogos que faltam no ogol: da matriz da Wikipédia, sem data
            tem = Counter((j["m"], j["v"]) for j in jogos)
            tem_par = Counter(frozenset((j["m"], j["v"])) for j in jogos)
            for (m, v), pl in mz_w.items():
                if not unica or not {m, v} <= {x["clube"] for x in e0["tb"]["ativos"]}:
                    continue
                if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] in (m, v):
                    continue
                falta = min(len(pl) - tem[(m, v)], len(pl) + len(mz_w.get((v, m), [])) - tem_par[frozenset((m, v))])
                for gm, gv in (pl[len(pl) - falta:] if falta > 0 else []):
                    j = {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": "Liga", "grupo": None, "rodada": None,
                         "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None, "especial": None,
                         "pen": pen_w.get((m, v)), "obs": "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data"}
                    jogos.append(j)
                    ocorr[t].append(f"{m} x {v}: o ogol não tem o jogo; entra {gm}-{gv} pela matriz da Wikipédia, sem data")
            # ---- conferência: matriz da Wikipédia, football-data, RSSSF
            por_par = defaultdict(list)
            for j in jogos:
                por_par[(j["m"], j["v"])].append((j["gm"], j["gv"]))
            dif = [f"{m} x {v}: ogol {', '.join(f'{a}-{b}' for a, b in sorted(por_par[(m, v)]))}; Wikipédia "
                   f"{', '.join(f'{a}-{b}' for a, b in pl)}" for (m, v), pl in mz_w.items()
                   if por_par.get((m, v)) and (sorted(pl) != sorted(por_par[(m, v)]) if unica else
                                               any(x not in por_par[(m, v)] for x in pl))]
            ocorr[t] += [f"placar diferente na matriz da Wikipédia — {d}" for d in dif[:15]]
            if len(dif) > 15:
                ocorr[t].append(f"... e mais {len(dif) - 15} pares com placar diferente na matriz da Wikipédia")
            for fonte, lista in (("football-data", [(x["m"], x["v"], x["data"], x["gm"], x["gv"], x["nm"], x["nv"]) for x in fd.get(t, [])]),
                                 ("RSSSF", [(x["cm"], x["cv"], None, x["gm"], x["gv"], x["m"], x["v"]) for x in rs_jogos])):
                if not lista:
                    continue
                difs_f = []
                for m, v, data, gm, gv, nm, nv in lista:
                    if m is None or v is None:
                        ocorr[t].append(f"nome do {fonte} sem cadastro: {nm} x {nv}")
                        continue
                    if (gm, gv) not in por_par.get((m, v), []) and por_par.get((m, v)):
                        difs_f.append(f"{m} x {v}{(' (' + data + ')') if data else ''}: ogol "
                                      f"{', '.join(f'{a}-{b}' for a, b in por_par[(m, v)])}, {fonte} {gm}-{gv}")
                ocorr[t] += [f"{fonte} — {d}" for d in difs_f[:10]]
                if len(difs_f) > 10:
                    ocorr[t].append(f"... e mais {len(difs_f) - 10} diferenças com o {fonte}")
            # ---- ESPN (gols e cartões) e football-data (hora), casados pelo par e pela data
            usados = set()
            for x in espn.get(t, []):
                m, v = mapa_espn.get(x["mandante_id"]), mapa_espn.get(x["visitante_id"])
                cand = [j for j in jogos if (j["m"], j["v"]) == (m, v) and id(j) not in usados and j["data"]]
                if not cand:
                    continue
                j = min(cand, key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days))
                if abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) > 3:
                    continue
                usados.add(id(j))
                j["espn"] = x
                nomes[m][f"espn:{x['mandante']}"].add(t)
                if (x["gm"], x["gv"]) != (j["gm"], j["gv"]) and not j["especial"]:
                    ocorr[t].append(f"placar diferente na ESPN — {m} x {v} ({j['data']}): {j['gm']}-{j['gv']}, ESPN "
                                    f"{x['gm']}-{x['gv']}")
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]]
                if cand:
                    cand[0]["fd"] = x
                    nomes[x["m"]][f"football-data:{x['nm']}"].add(t)
            for x in rs_jogos:   # autores dos gols da RSSSF (quando a conta fecha), para os jogos sem a ESPN
                if not x.get("gols_txt"):
                    continue
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["cm"], x["cv"]) and (j["gm"], j["gv"]) == (x["gm"], x["gv"])]
                if len(cand) == 1 and not cand[0].get("espn"):
                    au = rsssf.autores(x["gols_txt"], x["gm"], x["gv"])
                    if au:
                        cand[0]["autores_rs"] = au

        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        ajuste: dict[str, int] = {}
        punicao: dict[str, int] = {}   # só a da fase regular; nos grupos finais o ajuste é a divisão dos pontos ao meio
        publicados: dict[str, list[int]] = {}
        publicados_liga: dict[str, list[int]] = {}
        for e in etapas:
            tb = e["tb"]
            for x in tb["ativos"]:
                nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                if x["ajuste"]:
                    ajuste[x["clube"]] = x["ajuste"]
                    if not e["fase"].startswith("Grupo"):
                        punicao[x["clube"]] = x["ajuste"]
            for x in e["rs"] or []:
                if x.get("casado_por", "nome") in casar_tabela.APELIDO_OK:   # nome sem casar de fato não vira apelido
                    nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
            rot = f" ({e['grupo']})" if e["grupo"] else ""
            if e["sem_jogos"] or est["numeros"] == "publicados":
                for x in tb["ativos"]:
                    publicados[x["clube"]] = pub_wiki(x, pts)[:6]
            if e["sem_jogos"]:
                for x in tb["ativos"]:
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), **dict(zip(("jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                                                         "gols_contra", "pontos"), pub_wiki(x, pts))),
                        "fonte": e.get("fonte_tb") or url_wiki(t)})
                continue
            so = calcular(e["jogos"], pts)
            if e["base"]:
                com = calcular(e["base"] + e["jogos"], pts)

                def dist(c_):
                    return sum(abs(c_[x["clube"]][q] - pub_wiki(x, pts)[q]) for x in tb["ativos"] for q in range(1, 6))
                e["acumula"] = dist(com) <= dist(so)
                calc = com if e["acumula"] else so
            else:
                calc = so
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            erros = {}
            for fonte, url, linhas, f_pub in (("Wikipédia", url_wiki(t), tb["ativos"], lambda x: pub_wiki(x, pts)),
                                              ("RSSSF", e.get("fonte_rs") or (pagina_rsssf(t) or ("", ""))[1], e["rs"] or [],
                                               pub_rs)):
                if not linhas:
                    continue
                erro = []
                for x in linhas:
                    c = calc.get(x["clube"])
                    pub = f_pub(x)
                    meu = (c[:6] + [c[6] + c[7] + aj_tb.get(x["clube"], 0)]) if c else None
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
            for fonte, erro in erros.items():
                outra = [f_ for f_ in erros if f_ != fonte]
                for c, pub, meu in erro[:8]:
                    fecha = outra and c not in {x[0] for x in erros[outra[0]]}
                    ocorr[t].append(f"tabela{rot} da {fonte} x jogos — {c} tabela {pub} jogos {meu}"
                                    + (f" (a tabela da {outra[0]} fecha com os jogos)" if fecha else ""))
            if not era_ogol and len(etapas) == 1:
                for x in tb["ativos"]:
                    y = next((y for y in e["rs"] or [] if y["clube"] == x["clube"]), None)
                    pub = pub_wiki(x, pts)[:6]
                    c_ = calc.get(x["clube"])
                    if (y is None or pub_rs(y)[:6] == pub) and (c_ is None or pub != c_[:6]):
                        publicados_liga[x["clube"]] = pub
                if publicados_liga:
                    ocorr[t].append(f"os jogos da matriz não fecham com as tabelas publicadas em {len(publicados_liga)} clubes: a "
                                    f"classificação final fica com os números publicados (observação na linha)")
            ordem_tb = [x["clube"] for x in tb["ativos"]]
            crits = ("media", "saldo", "confronto") if ano_inicio(t) < 1962 else ("saldo", "confronto", "media")
            so_tb = {c: calc[c] for c in ordem_tb}
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            tent = {cr: ordenar(so_tb, aj_tb, cr, (e["base"] + e["jogos"]) if e.get("acumula") else e["jogos"], pts)
                    for cr in crits}
            ok = [cr for cr, o in tent.items() if o == ordem_tb]
            cr = ok[0] if ok else min(tent, key=lambda q: sum(a != b for a, b in zip(tent[q], ordem_tb)))
            if not ok:
                d_ = [c for c, d in zip(ordem_tb, tent[cr]) if c != d]
                ocorr[t].append(f"nenhum critério calculado reproduz a ordem oficial{rot}; o mais próximo ({cr}) difere em "
                                f"{len(d_)} posições (ex.: {d_[:2]})")
            criterios[(t, id(e))] = (cr, bool(ok))
            e["criterio"] = cr
            n_esp = len(tb["ativos"]) * (len(tb["ativos"]) - 1) * (4 if len(tb["ativos"]) == 10 and t >= "1974/75" else 2) // 2
            if len(e["jogos"]) != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")

        # ---- classificação final
        ordem = list(est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]])
        # o vencedor do jogo extra pelo título fica à frente (a tabela da Wikipédia de 1970/71 põe o Basel em 1º)
        fin_ = sorted((j for j in jogos if j["fase"] == "Desempate da final" and j["gm"] is not None and j["gm"] != j["gv"]),
                      key=lambda j: j["data"] or "")
        if fin_ and t not in TRIANGULAR:
            u = fin_[-1]
            venc, perd = (u["m"], u["v"]) if u["gm"] > u["gv"] else (u["v"], u["m"])
            if venc in ordem and perd in ordem and ordem.index(perd) < ordem.index(venc):
                i, k = ordem.index(perd), ordem.index(venc)
                ordem[i], ordem[k] = venc, perd
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off"))]
        if est["numeros"] == "publicados":   # tabelas sem os jogos: o grupo pela tabela, mais o mata-mata
            numeros = defaultdict(lambda: [0] * 8)
            ko = calcular(todos, pts)
            for c in set(publicados) | set(ko):
                q = publicados.get(c, [0] * 6)
                k_ = ko.get(c, [0] * 8)
                numeros[c] = [q[i] + k_[i] for i in range(6)] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3] + k_[6], 0]
        else:
            numeros = calcular(todos, pts)
        # pontos oficiais dos grupos finais (acumulados ou com o ponto de partida): o ajuste é a diferença
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas if e["fase"].startswith("Grupo d") for x in e["tb"]["ativos"]}
        prox = TEMPORADAS[TEMPORADAS.index(t) + 1] if t != TEMPORADAS[-1] else "2026/27"
        if prox != "2026/27" and ano_inicio(prox) - ano_inicio(t) > 1:   # a temporada seguinte não teve campeão
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if x["status"] in ("R", "REL") or x["resultado"] in ("R", "REL")}
            rebaixados -= {c for (t_, c) in NAO_REBAIXADOS if t_ == t}   # (1943/44: o Markersdorf desistiu; D-18)
        else:
            rebaixados = set()
            for c in ordem:
                if c not in clubes_de[prox]:
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
            # na 1ª fase dos anos com grupos, "R" é a vaga no grupo de rebaixamento: aí só os grupos contam
            com_grupo = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
            marca_w = {x["clube"] for e in com_grupo for x in e["tb"]["ativos"]
                       if x["status"] in ("R", "REL") or x["resultado"] in ("R", "REL")}
            if marca_w and marca_w != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                                f"({', '.join(sorted(marca_w))})")
        campeao = ordem[0]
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
            if c in publicados_liga:
                obs.append(f"números da tabela publicada; os jogos da matriz somam {j_} jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = publicados_liga[c]
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, 0
            if est["numeros"] == "publicados":
                obs.append("números do grupo pela tabela publicada (sem os jogos), mais os do mata-mata")
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] == c:
                obs.append(EXCLUI_CLUBE[t][1])
            if (t, c) in NAO_REBAIXADOS:   # saiu da liga sem cair (D-18)
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            if (t, c) in READMITIDOS:   # (D-18 d)
                obs.append(f"rebaixado em campo, readmitido: {READMITIDOS[(t, c)]}")
            aj = (oficial[c] - p) if c in oficial else ajuste.get(c, 0) + b
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        # ---- partidas, gols e cartões
        if era_ogol or all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"] or "9999", j["rodada"] or 0, ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["m"], j["v"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            e, x = j.get("espn"), j.get("fd")
            if j["fonte"] != "ogol":
                for lado in ("m", "v"):
                    nomes[j[lado]][f"{'rsssf' if j['fonte'] == 'RSSSF' else 'wikipedia'}:{j['n' + lado]}"].add(t)
            # hora local (PE-T1, coleta/comum-europa/fuso.py): a da ESPN (UTC) quando casa no mesmo dia; senão, a do ogol
            # (hora_ogol); senão, a do football-data (horário do Reino Unido)
            hora_e = hora_o = hora_f = None
            if e:
                local = e["utc"].astimezone(LOCAL)
                if local.date().isoformat() == j["data"]:
                    hora_e = local.strftime("%H:%M")
            if j["hora"]:
                hora_o = hora_ogol(j["data"], j["hora"], t, f"{j['m']} x {j['v']}")
            if x and x.get("hora") and x.get("data"):
                hora_f = fuso.hora_local(x["data"], x["hora"], "football-data", "aut-1")
                if fuso.mudou_dia(x["data"], x["hora"], "football-data", "aut-1"):
                    ocorr[t].append(f"hora do football-data que passa da meia-noite no horário de Viena: "
                                    f"{j['m']} x {j['v']} ({x['data']} {x['hora']} no Reino Unido)")
            hora = hora_e or hora_o or hora_f
            contar_hora(hora_e, hora_o, hora_f)
            fontes = [j["fonte"]] + (["football-data"] if x else []) + (["ESPN"] if e else [])
            ids = ([j["fonte_id"]] if j["fonte_id"] else []) + ([f"espn:{e['id']}"] if e else [])
            obs = j["obs"]
            if j.get("pen"):
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis (o vencedor ganhou 2 "
                                                   f"pontos e o perdedor 1)") if x_)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j["especial"], "estadio": (e or {}).get("estadio"), "cidade": (e or {}).get("cidade"),
                "publico": (e or {}).get("publico") or None, "fonte": " + ".join(fontes), "fonte_id": "|".join(ids) or None,
                "gols_texto": None, "observacao": obs, "arbitro": None, "_derrota_dois": bool(j.get("dois"))})
            gols_ano += (j["gm"] or 0) + (j["gv"] or 0)
            lado_de = {"home": j["m"], "away": j["v"]}
            if e and e["lances"] and not j["especial"]:
                vistos = set()
                lances = [l for l in e["lances"] if not ((k_ := (l["tipo"], l["minuto"], l["lado"], tuple(l["jogadores"] or ()),
                                                                 l["gol"], l["amarelo"], l["vermelho"])) in vistos or vistos.add(k_))]
                gl = [l for l in lances if l["gol"]]
                if all(l["lado"] in lado_de for l in gl) and \
                        (sum(l["lado"] == "home" for l in gl), sum(l["lado"] == "away" for l in gl)) == (j["gm"], j["gv"]):
                    for l in gl:
                        mi, ac = minuto(l["minuto"])
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(lado_de[l["lado"]]),
                                            "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                            "tipo": "contra" if l["contra"] else "penalti" if l["penalti"] else "normal",
                                            "fonte": "ESPN"})
                    autor_ano += len(gl)
                for l in lances:
                    if (l["amarelo"] or l["vermelho"]) and l["lado"] in lado_de:
                        mi, ac = minuto(l["minuto"])
                        tab["cartoes"].append({"partida_id": pid, "clube": clubes.exibicao(lado_de[l["lado"]]),
                                               "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                               "cor": "vermelho" if l["vermelho"] else "amarelo", "fonte": "ESPN"})
            elif j.get("autores_rs"):
                for c, lista in zip((j["m"], j["v"]), j["autores_rs"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": "RSSSF"})
                autor_ano += j["gm"] + j["gv"]

        # ---- classificação rodada a rodada (era do ogol)
        reg = [j for j in jogos if j["fase"] in ("Liga", "Fase regular")]
        if era_ogol and reg and all(j["rodada"] for j in reg):
            jogos_r, jogos = jogos, reg
            e0 = etapas[0]
            pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
            for r in sorted({j["rodada"] for j in jogos}):
                ate = [j for j in jogos if j["rodada"] <= r]
                parcial = calcular(ate, pts)
                for pos, c in enumerate(ordenar(parcial, ajuste, e0["criterio"], ate, pts), 1):
                    jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos,
                        "pontos": p + b + ajuste.get(c, 0), "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_,
                        "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})
            jogos = jogos_r

        # ---- edição, fases, conferência
        pun = "; ".join(f"{c} {v:+d} pontos" for c, v in punicao.items())
        metade = any(e["fase"].startswith("Grupo") for e in etapas) and ano_inicio(t) >= 1988
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            "pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)"
            if metade else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": est["formato"], "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(ordem[1]),
            "co_campeao": None,
            "fontes": (("RSSSF + Wikipédia" if etapas else "RSSSF")
                       if not era_ogol else
                       "ogol + Wikipédia" + (" + RSSSF" if pagina_rsssf(t) else "") + (" + football-data" if t in fd else "")
                       + (" + ESPN" if t in espn else "")),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols", "media": "pontos, média de gols (goal average)",
                    "confronto": "pontos, confronto direto, saldo de gols"}
        fases_ed = {}
        for e in etapas:
            if e["fase"] not in fases_ed:
                n_g = sum(1 for x in etapas if x["fase"] == e["fase"])
                liga_ = e["fase"] in ("Liga", "Fase regular")
                fases_ed[e["fase"]] = {"temporada": t, "fase": e["fase"], "tipo": "liga" if liga_ else "grupos",
                                       "num_grupos": None if liga_ else n_g, "formato_serie": "pontos_corridos",
                                       "criterio": crit_txt[e.get("criterio", "saldo")] +
                                       ("; pontos acumulados com a fase regular" if e.get("acumula") else "")}
        for f in dict.fromkeys(j["fase"] for j in jogos):
            if f in fases_ed:
                continue
            if f.startswith(("Grupo", "Fase regional")):   # grupo sem tabela publicada
                grupo_ = f.startswith("Grupo")
                fases_ed[f] = {"temporada": t, "fase": f, "tipo": "grupos" if grupo_ else "mata_mata",
                               "num_grupos": 1 if grupo_ else None,
                               "formato_serie": "pontos_corridos" if grupo_ else "jogo_unico",
                               "criterio": "pontos, saldo de gols" if grupo_ else "jogo único; empate, jogo extra"}
                continue
            ida_volta = f.startswith("Play-off")
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": "soma dos placares; empate, jogo extra ou sorteio" if ida_volta else
                           "jogo único; empate, jogo extra"}
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        for tipo, txt in (("dia", "passa da meia-noite no horário de Viena"),
                          ("fora", "cai antes das 08:00 ou depois das 22:59 no horário local")):
            js_m = MARCAS.get((t, tipo), [])
            if js_m:
                ocorr[t].append(f"hora do ogol que {txt} (a marca de hora desconhecida do ogol), fica sem hora: "
                                + (f"{len(js_m)} jogos" if len(js_m) > 5 else "; ".join(js_m)))
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": None, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes, clubes.exibicao(campeao),
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {clubes.exibicao(campeao)}", flush=True)

    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "AUT", "nome": "Áustria", "confederacao": "UEFA"}]
    tab["artilheiros"] = artilheiros(ocorr)
    da_liga = defaultdict(set)
    for x in tab["classificacao_final"]:
        da_liga[x["temporada"]].add(x["clube"])
    for a in tab["artilheiros"]:   # "Tirol", "Innsbruck", "Linz": o membro da família que está na classificação da temporada
        cs = da_liga.get(a["temporada"], set())
        if a["clube"] and cs and a["clube"] not in cs:
            alt = [c for c in clubes.familia(a["clube"]) if c in cs]
            if len(alt) == 1:
                a["clube"] = clubes.exibicao(alt[0])
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, criterios, mapa_espn)


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Austríaco (1ª divisão) — coleta de dados", "",
        "Gerado por `python coleta/aut-1/importar.py`. Pacote em `data/coleta/aut-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1911/12 a 2025/26: os 114 títulos que a federação reconhece.", "",
        f"**Total:** {jogos} jogos, {gols} gols, {len(tab['clubes'])} clubes. Autores dos gols e cartões pela ESPN, nas "
        "temporadas que ela cobre.", "",
        texto_hora(), "",
        "**Fontes:**",
        "- ogol (zerozero): base dos jogos em todas as temporadas, com data, hora e rodada; calendários em "
        "`data/cache/ogol-aut-1/`;",
        "- Wikipédia (en): tabelas (ordem oficial, punições, pontos dos grupos finais) e matriz de resultados (conferência);",
        "- RSSSF: página de cada temporada (tabela), lista de campeões e de artilheiros;",
        "- football-data (hora, conferência) e ESPN (autores dos gols e cartões), nas temporadas que cobrem.", "",
        "**Regras:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a "
        "oficial (com grupos finais, o grupo do título, depois o de rebaixamento, depois a fase regular). Pontos 2-1-0 até "
        "1994/95 e 3-1-0 depois. Rebaixado = clube que não está na 1ª divisão na temporada seguinte (antes de uma temporada "
        "sem campeão, a marca da tabela). O grupo intermediário com clubes da 2ª divisão (1985/86 a 1992/93) e os "
        "play-offs de acesso ficam de fora.", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (média de gols em {cr['media']} tabelas, saldo em "
        f"{cr['saldo']}, confronto direto em {cr['confronto']}).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in linhas:
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in linhas:
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_aut.py`, pela linhagem do clube (o alvo do link da Wikipédia, seguindo os "
        "redirecionamentos). Exceções: o artigo do Admira Wacker cobre também o SC Wacker Wien (até a fusão de 1971) e o "
        "VfB Mödling (até a de 1997), que jogaram contra o Admira: nele vale o nome visível (Wacker Viena e VfB Mödling "
        "separados; o título de 1946/47 é do Wacker Viena); e o link \"SV Austria Salzburg\" (o clube refundado em 2005, "
        "que nunca jogou a 1ª divisão) nas temporadas antigas é o Austria Salzburg de antes de 2005, o mesmo clube do Red "
        "Bull Salzburg. Pela decisão D-29 h do Guilherme (04/12/2026), Wacker Innsbruck, Swarovski Tirol e Tirol Innsbruck "
        "são um clube só (a mesma vaga), e o Wacker Innsbruck de 2002 fica à parte; o 1. Wiener Neustädter SC (1908) e o "
        "SC Wiener Neustadt (2008) ficam separados. Rapid Viena, First Vienna e Admira Wacker têm o mesmo nome do ger-1.",
        "- Clubes que o ogol junta num código e a Wikipédia separa (Innsbruck, Klagenfurt, Linz, Nicholson/FC Wien, "
        "Reichsbahn/Ostbahn, Radenthein): fica o membro da família que está nas tabelas da temporada.",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.",
        "- Nome da época (D-03), que o painel mostra nas telas de edição (entradas `epoca:` do `nomes_fonte`; sem os "
        "patrocínios): " + "; ".join(f"{c}: " + ", ".join(f"{n} ({a}-{b})" if a != b else f"{n} ({a})" for n, a, b in v)
                                     for c, v in EPOCAS.items()) + ".", "",
        "## O que não deu para coletar", "",
        "- **Autores dos gols e cartões** antes da cobertura da ESPN.",
        "- **O grupo intermediário de 1985/86 a 1992/93** (com clubes da 2ª divisão; fora do escopo).",
        "- **Datas conferidas:** cerca de 235 datas do ogol diferem da RSSSF em dias (a RSSSF às vezes dá a data da "
        "rodada); ficam as do ogol, à espera de uma 3ª fonte (contadas temporada a temporada acima).",
        "- **Rodadas com só o intervalo de datas na RSSSF** (\"Round 9 [Sep 14,15]\", 159 jogos de 1996/97 e 1997/98; "
        "D-228 e D-245): todos ficam com o dia do ogol; os que caem dentro do intervalo levam \"data entre ... (a página dá "
        "só o intervalo; dia do ogol)\" (D-245, 26/12/2026), e o único fora do intervalo (Admira Wacker x VÖEST Linz, "
        "W.O. de 1996/97: ogol 11/03/1997, RSSSF 8 e 9/03) leva a observação. Nenhum jogo ficou sem data por isso.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
