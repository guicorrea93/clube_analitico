"""Monta o pacote do campeonato albanês (alb-1), 1930 a 2025/26, e o relatório docs/coleta/alb-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/alb-1/edicoes.py. Pelo calendário do ogol (data,
hora, rodada) desde 1997/98, conferido com a matriz de resultados da Wikipédia (en); antes, a matriz, com a rodada e a
data das páginas de temporada da RSSSF (de 1994/95 a 1996/97) e o 3º placar da matriz da RSSSF (de 1930 a 1949): as
duas pelo casar_rsssf; de 1950 a 1993/94, só a matriz da Wikipédia, sem datas. As trocas pela matriz só ficam quando
melhoram a conferência da temporada inteira (trava do isr-1). Tabelas publicadas: Wikipédia (ordem oficial, punições) e
RSSSF (as páginas de temporada), casadas pelo nome e pelos números. Campeões: RSSSF (albachamp.html). Autores dos gols:
as rodadas da RSSSF (de 1999/00 a 2008/09). As decisões depois da tabela (finais, desempates, Final Four): as páginas
de temporada da RSSSF, com a data dela ou do ogol e as fichas da Wikipédia. Sem a ESPN e sem o football-data.

Uso: python coleta/alb-1/importar.py
"""
from __future__ import annotations

import csv
import html
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
from fuso import hora_local, mudou_dia  # noqa: E402  (PE-T1: hora local)
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
import clubes_alb as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import ordem as ordem_comum  # noqa: E402
import fora_de_campo  # noqa: E402
import intervalos  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_alb  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import (DADOS, GRUPOS, INTERROMPIDA, OGOL_DESDE, PROXIMA, RAIZ, TEMPORADAS, ano_fim,  # noqa: E402
                     ano_inicio, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "alb-1.md"
OSLO = ZoneInfo("Europe/Tirane")   # fuso dos jogos (o nome vem do importador do nor-1; só para a ESPN, que não tem a liga)
LONDRES = ZoneInfo("Europe/London")
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
FINAL_GRUPOS: set = set()
METADE: set = {"2025/26"}   # o grupo dos 4 com a metade dos pontos da fase regular, para baixo (RSSSF, alba2026.html)
REGULAR_PELA_RODADA: set = {"2025/26"}
# o grupo final que começou do zero, sem os pontos da 1ª fase (1952: o "Champions Group" de 10 jogos, RSSSF alba52.html)
GRUPO_DO_ZERO: set = {"1952"}
PLAYOFF_EUROPA: set = set()
DESEMPATE_OGOL: dict[tuple, str] = {}
ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Eliminatória": 1, "Grupo do título": 4,
               "Grupo intermediário": 5, "Grupo de rebaixamento": 6, "Desempate": 7, "Semifinal": 8,
               "Disputa do 3º lugar": 9, "Final": 10, "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {
    "1235426": ("2010-04-02", 1, 2, "a RSSSF (alba2010.html, 26ª rodada) e a matriz da Wikipédia dão Kastrioti 1-2 "
                                    "Skënderbeu; o ogol repete o 2-1 da 7ª rodada; com o 1-2, as tabelas da Wikipédia e da "
                                    "RSSSF fecham"),
    "1235437": ("2010-04-17", 0, 2, "W.O. dado ao Skënderbeu (RSSSF, alba2010.html, 28ª rodada: \"awarded 0-2; originally "
                                    "3-2\"; matriz da Wikipédia: 0-2); o ogol dá o 3-2 de campo"),
    # 2023/24 (25/12/2026, achado da PE-T1): os 4 jogos com a hora desconhecida do ogol (19:00 ou 21:00 de Brasília, a
    # meia-noite local do dia seguinte) ficam no dia seguinte, o da RSSSF (alba2024.html) e o do transfermarkt
    # (data/coleta/alb-1/transfermarkt/gesamtspielplan_2023.html): duas fontes contra a data do ogol
    "9490693": ("2023-09-17", 2, 1, "a RSSSF (alba2024.html, 4ª rodada) e o transfermarkt dão 17/09/2023; o ogol dá 16/09 "
                                    "com a hora desconhecida (19:00 de Brasília, a meia-noite do dia 17 na Albânia)"),
    "9490715": ("2023-10-22", 2, 3, "a RSSSF (alba2024.html, 9ª rodada) e o transfermarkt dão 22/10/2023; o ogol dá 21/10 "
                                    "com a hora desconhecida (21:00 de Brasília, a meia-noite do dia 22 na Albânia)"),
    "9490843": ("2024-05-04", 1, 0, "a RSSSF (alba2024.html, 34ª rodada) e o transfermarkt dão 04/05/2024; o ogol dá 03/05 "
                                    "com a hora desconhecida (19:00 de Brasília, a meia-noite do dia 4 na Albânia)"),
    "9490841": ("2024-05-04", 1, 0, "a RSSSF (alba2024.html, 34ª rodada) e o transfermarkt dão 04/05/2024; o ogol dá 03/05 "
                                    "com a hora desconhecida (19:00 de Brasília, a meia-noite do dia 4 na Albânia)"),
}
# jogo do ogol que é outro jogo (os dois clubes trocados): id -> (mandante, visitante, gols, gols, data, motivo)
TROCA_JOGO_OGOL: dict[str, tuple] = {
    "4819096": ("Bylis", "Dinamo City", 2, 1, "2000-05-13",
                "o ogol repete na 25ª rodada o Elbasani 0-0 Flamurtari do mesmo dia (dois jogos iguais) e não tem o Bylis x "
                "Dinamo; a RSSSF (alba00.html, 25ª rodada, 13/05/2000) e a matriz da Wikipédia dão Bylis 2-1 Dinamo, que "
                "fecha com as tabelas"),
}
# os jogos de CORRIGE_OGOL que são W.O. (o placar corrigido é o dado pela federação)
AWD_OGOL = {"1235437"}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {}
CORRIGE_MANDO: dict[str, tuple] = {
    "4514429": ("Vllaznia", "Lushnja", 1, 1, "a RSSSF (alba09.html, 32ª rodada, 16/05/2009) e a matriz da Wikipédia dão "
                                            "Vllaznia 1-1 Lushnja, que fecha com as duas tabelas; o ogol dá Lushnja 0-0 "
                                            "Vllaznia"),
    # 2016/17: o ogol troca o mando dos jogos da 5ª e da 14ª rodadas; a RSSSF (alba2017.html) e a matriz da Wikipédia dão
    # Skënderbeu 3-0 Vllaznia (5ª, 01/10/2016) e Vllaznia 0-0 Skënderbeu (14ª, 04/12/2016) (as tabelas não mudam)
    "5055350": ("Skënderbeu", "Vllaznia", 3, 0, "a RSSSF (5ª rodada) e a matriz da Wikipédia dão Skënderbeu 3-0 Vllaznia; o "
                                              "ogol dá Vllaznia 0-3 Skënderbeu"),
    "5055395": ("Vllaznia", "Skënderbeu", 0, 0, "a RSSSF (14ª rodada) e a matriz da Wikipédia dão Vllaznia 0-0 Skënderbeu; o "
                                              "ogol dá o jogo na casa do Skënderbeu"),
}
MANDO_OGOL_CERTO: dict[str, str] = {}
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {}
CLUBE_OGOL_JOGO: dict[str, tuple[str, str, str]] = {}
CORRIGE_RODADA: dict[str, tuple[int, str]] = {}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {}
FASES_OGOL = {"1R", "2R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
# nome de jogador com erro de digitação na RSSSF: o nome certo
JOGADOR_NOME: dict[str, str] = {}
CAMPEAO_RSSSF: dict[str, str] = {}
DECIDIDOS: dict[tuple, tuple] = {}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
_SEM_2A_31 = ("não houve 2ª divisão em 1931 (RSSSF, alba31.html: \"Second Level: Not contested\"); ficou fora da liga de "
              "1932 sem queda em campo (o motivo não está nas fontes)")
_SEM_2A_32 = ("a 2ª divisão de 1932 foi um torneio de demonstração (RSSSF, alba32.html: \"played as a demonstration "
              "tournament\"); ficou fora da liga de 1933 sem queda em campo (o motivo não está nas fontes)")
_GUERRA = ("o campeonato parou depois de 1937 (a ocupação italiana; os torneios de 1939 a 1942 não são oficiais) e só "
           "voltou em 1945, sem este clube (RSSSF, alba37.html: \"Second Level: Not contested\"; alba45.html)")
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1931", "Flamurtari"): _SEM_2A_31, ("1931", "Tomori"): _SEM_2A_31,
    ("1932", "Elbasani"): _SEM_2A_32,
    ("1937", "Besëlidhja Lezhë"): _GUERRA, ("1937", "Pogradeci"): _GUERRA,
    ("1945", "Liria Korçë"): "dissolvido depois da temporada (RSSSF, alba45.html: \"Liria (Korçë) and Ylli (Shkodër) were "
                             "disbanded after the season\")",
    ("1945", "Ylli Shkodër"): "dissolvido depois da temporada (RSSSF, alba45.html: \"Liria (Korçë) and Ylli (Shkodër) were "
                              "disbanded after the season\")",
    ("1946", "Besa Kavajë"): "desistiu depois da temporada (RSSSF, alba46.html: \"Besa and Apolonia withdrew after the season\")",
    ("1946", "Apolonia"): "desistiu depois da temporada (RSSSF, alba46.html: \"Besa and Apolonia withdrew after the season\")",
    ("1946", "Erzeni"): "desistiu depois da temporada (RSSSF, alba46.html: \"Erzeni and Spartaku withdrew after the season\")",
    ("1946", "Naftëtari"): "desistiu depois da temporada (RSSSF, alba46.html: \"Erzeni and Spartaku withdrew after the "
                           "season\")",
    ("1948", "Flamurtari"): "a Vlora jogou a liga de 1949 e foi excluída depois de duas rodadas (Wikipédia, 1949: \"Vlora were "
                            "withdraw from the league after two rounds\"; RSSSF, alba49a.html: \"Vlora excluded\")",
    ("1950", "Besëlidhja Lezhë"): "desistiu depois da temporada (RSSSF, alba50.html: \"Lezha withdrew after the season\"; a "
                                  "Wikipédia marca a descida, \"demoted to the lower league for unknown reasons\")",
    ("1952", "Dinamo Vlora"): "substituída pela Dinamo Durrës na temporada seguinte (RSSSF, alba52.html: \"Dinamo Vlorë were "
                              "replaced by Dinamo Durrës for next season\"): troca administrativa, não queda em campo",
    ("1955", "Dinamo Durrës"): "dissolvida depois da temporada (RSSSF, alba55.html: \"Dinamo Shkodër and Dinamo Durrës were "
                               "dissolved after the season\")",
    ("1955", "Dinamo Shkodra"): "dissolvida depois da temporada (RSSSF, alba55.html: \"Dinamo Shkodër and Dinamo Durrës were "
                                "dissolved after the season\")",
    ("1955", 'Luftëtari i Sh.B.O. "Enver Hoxha"'): "desistiu depois da temporada (RSSSF, alba55.html: \"Luftëtari Tiranë and "
                                                   "Tekstilisti Yzberish withdrew after the season\")",
    ("1955", "Tekstilisti Stalin"): "desistiu depois da temporada (RSSSF, alba55.html: \"Luftëtari Tiranë and Tekstilisti "
                                    "Yzberish withdrew after the season\")",
    ("2013/14", "Bylis"): "excluído da liga depois do incidente violento no jogo contra o Laçi, na 24ª rodada (nota da tabela "
                          "da Wikipédia: \"Bylis was excluded from the league and relegated\"; os jogos que faltavam foram "
                          "dados aos adversários): exclusão, não queda em campo (D-18)",
    ("2018/19", "Kamza"):"excluído da liga depois da agressão de dirigentes e torcedores (RSSSF, alba2019.html: \"Kamza "
                          "excluded from the league\"; os jogos que faltavam foram dados aos adversários): exclusão, não queda "
                          "em campo (D-18)",
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
REBAIXADOS_PELA_MARCA: set = set()
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1961": ["a RSSSF (alba61.html) marca o Vllaznia e o Tomori como rebaixados, mas a liga seguinte (1962/63, depois de um "
             "ano sem campeonato) passou a 12 clubes e os dois a jogaram: pela regra do projeto (rebaixado = quem não está na "
             "seguinte), não caíram"],
}
# temporada interrompida (INTERROMPIDA, em edicoes.py): o que houve, para o formato da edição
INTERROMPIDA_TEXTO: dict[str, str] = {}
INTERROMPIDA_RODADA: dict[str, int] = {}
INTERROMPIDA_COM_QUEDA: set = set()
CAMPEAO_DECLARADO: dict[str, str] = {}
DERROTA_DOIS: dict[str, list[tuple]] = {}
MATRIZ_DOIS: dict[tuple, str] = {
    ("1965/66", "Elbasani", "Lushnja"): "RSSSF (alba66.html: \"one match (Labinoti-Traktori) was awarded a 0-3 loss against "
                                        "both clubs\") e nota da matriz da Wikipédia (o jogo, que terminou 0-2, foi dado como "
                                        "derrota por 0-3 aos dois clubes)",
    ("1966/67", "Tirana", "Partizani Tirana"): "RSSSF (alba67.html: \"one match (17 Nëntori-Partizani) was awarded a 0-3 "
                                               "loss against both clubs\") e nota da matriz da Wikipédia (o jogo da 17ª "
                                               "rodada, que terminou 2-0, foi dado como derrota por 0-3 aos dois)",
}
IGNORA_OGOL: dict[str, str] = {}
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas das temporadas, quando é outro que o de hoje (os nomes do regime comunista, pela RSSSF:
# albachamp.html e as notas das páginas de temporada)
EPOCAS: dict[str, list[tuple[str, str, str]]] = {}

COMPETICAO = {
    "slug": "alb-1", "nome": "Campeonato Albanês", "nome_curto": "Albanês", "tipo": "liga", "nivel": 1,
    "pais": "ALB", "pais_nome": "Albânia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Albanês", "menu_painel": "Albânia · 1ª divisão",
    "do_painel": "do Campeonato Albanês", "o_painel": "o Campeonato Albanês",
    "observacao": "A 1ª divisão da Albânia desde 1930: o Kampionati Kombëtar (a Kategoria Superiore desde 2003/04). Os 87 "
                  "títulos oficiais da RSSSF, sem os torneios da ocupação italiana (1939, 1940 e 1942) e sem a 1948/49 "
                  "anulada; de 1930 a 1993/94 os jogos só têm o placar.",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
LIGA = list(TEMPORADAS)
OGOL_COM_JOGOS = set(TEMPORADAS[TEMPORADAS.index(OGOL_DESDE):]) | {PROXIMA}
SEM_PONTO_0A0: set = set()
# pontos de bônus na tabela: 1989/90, um ponto a mais pela vitória por 3 gols ou mais e um a menos pela derrota por 3 ou
# mais; 1995/96, um ponto a mais pela vitória fora de casa (RSSSF, alba90.html e alba96.html: o número entre parênteses)
BONUS_GOLEADA = {"1989/90"}
BONUS_FORA = {"1995/96"}


def pontos(t: str) -> tuple:
    # 3 pontos por vitória desde 1996/97 (winpoints=2 até 1995/96, Wikipédia e RSSSF)
    return TRES if ano_inicio(t) >= 1996 else DOIS


def bonus_jogo(t: str, gm: int, gv: int) -> tuple[int, int]:
    """O ponto a mais (ou a menos) de cada clube num jogo, pelas regras de 1989/90 e 1995/96."""
    if t in BONUS_GOLEADA:
        d = gm - gv
        return (1, -1) if d >= 3 else (-1, 1) if d <= -3 else (0, 0)
    if t in BONUS_FORA:
        return (0, 1) if gv > gm else (0, 0)
    return (0, 0)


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
    txt = txt.replace("−", "–")   # (o sinal de menos no placar: "5−0", nas matrizes de 2019/20 a 2022/23)
    cod, vis = {}, {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, alvo.strip())
        vis.setdefault((nome or alvo).strip(), alvo.strip())

    def ident(alvo: str | None, nome: str) -> str:
        c = clubes.link(alvo, nome, t) if alvo else None
        c = LINK_TEMPORADA.get((t, c), c)
        c = c or clubes.link(vis.get((nome or "").strip()), nome, t)
        if c is None and not alvo:   # (o nome sem link: Liria Korçë e Ylli Shkodër em 1945, os nomes de cidade de 1948)
            c = clubes.esd(nome or "", t)
        if c is None:   # clube da 2ª divisão sem link, nas tabelas dela no mesmo artigo: só para se cair na 1ª (sem_cadastro)
            return f"?{nome} ({alvo})"
        return c

    caminho = wiki_gre.secao_em(txt)
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            x["clube"] = ident(m.group(1) if m else cod.get(x["codigo"]), x["nome"])
            if x["vitorias"] is None and (x["empates"] is not None or x["derrotas"] is not None):
                # campo em branco é zero ("win_ACA= |draw_ACA= |loss_ACA=9": o Clinceni no play-out de 2021/22)
                x["vitorias"], x["empates"], x["derrotas"] = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
            # (o clube com os resultados anulados fica fora da tabela, mesmo com a linha zerada: 2013/14)
            # (e a linha sem os gols: o clube retirado com os resultados anulados, como o de 1992 no grupo A)
            # (e a linha zerada: o clube que desistiu antes de começar, como o Kəpəz em 2006/07 e o Araz em 2014/15)
            x["ativo"] = (x["vitorias"] is not None and x["gols_pro"] is not None
                          and (x["vitorias"], x["empates"], x["derrotas"]) != (0, 0, 0)
                          and x["clube"] != ANULADOS_OGOL.get(t, ("",))[0])
            pw, pl_ = _num(tb["params"].get(f"PKwin_{x['codigo']}")), _num(tb["params"].get(f"PKloss_{x['codigo']}"))
            x["bonus"] = pw or 0   # o ponto a mais do vencedor nos pênaltis
            if t in BONUS_GOLEADA:   # 1989/90: "OTwin" = vitória por 3 gols ou mais (3 pontos), "OTloss" = derrota assim (-1)
                ow, ol = _num(tb["params"].get(f"OTwin_{x['codigo']}")) or 0, _num(tb["params"].get(f"OTloss_{x['codigo']}")) or 0
                if x["vitorias"] is not None:
                    x["vitorias"], x["derrotas"] = x["vitorias"] + ow, (x["derrotas"] or 0) + ol
                x["bonus"] += ow - ol
            if t in BONUS_FORA:   # 1995/96: o ajuste da tabela ("AW", away wins) é o ponto a mais das vitórias fora
                x["bonus"] += x["ajuste"] or 0
                x["ajuste"] = 0
            x["pk"] = (pw, pl_) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + (pw or 0) + (pl_ or 0)
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"])
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    tm = re.sub(r"(?i)#invoke:\s*sports table", "#invoke:sports results", txt)
    # matriz com dois jogos por par no mesmo quadro ("match1_MAR_OLI", "match2_MAR_OLI", 2025/26): um quadro para cada
    variantes = []
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bl = tm[mm.start():_fecha(tm, mm.start())]
        ks = sorted(set(re.findall(r"\|\s*match(\d)_", bl)))
        for k in ks:
            v_ = re.sub(r"\|\s*match(?!" + k + r"_)\d_[^\n]*", "", bl)
            variantes.append((mm, re.sub(r"\|\s*match" + k + "_", "|match_", v_)))
        if not ks:
            variantes.append((mm, bl))
    for mm, bloco in variantes:
        pens = {(a, b): (int(p), int(q)) for a, b, p, q in
                re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=[^\n]*?<sup>\s*\(?\s*(\d+)\s*[–-]\s*(\d+)", bloco)}
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
        # W.O. de 2019/20: "{{small|{{small|+/-}}{{efn|name=karpaty}}}}" -> "+:-"
        limpo = re.sub(r"\{\{\s*small\s*\|\s*\{\{\s*small\s*\|\s*([+-])\s*/\s*([+-])\s*\}\}\s*(?:\{\{\s*efn[^{}]*\}\})?\s*\}\}",
                       r"\1:\2", limpo)
        # nota de rodapé dentro do placar, com modelos aninhados ("3–0{{efn|...{{cite web|...}}...}}", 2016/17): sai
        # inteira (o placar ficava com os números do texto dela) e o texto vira a nota do jogo
        notas_efn = {}
        for me in reversed(list(re.finditer(r"\{\{\s*(?:efn|refn)\s*\|", limpo, flags=re.I))):
            fim = _fecha(limpo, me.start())
            dentro = limpo[me.end():fim - 2]
            antes = limpo[:me.start()]
            mm_ = list(re.finditer(r"\|\s*match\d*_([^_|=\s]+)_([^_|=\s]+)\s*=", antes))   # (também "match2_": 2025/26)
            if mm_ and "\n" not in antes[mm_[-1].end():]:
                txt_n = re.sub(r"<ref.*?(?:</ref>|/>)|\{\{.*?\}\}", "", dentro, flags=re.S)
                txt_n = re.sub(r"^\s*name\s*=\s*[^|]*\|?", "", txt_n).strip()
                if txt_n:
                    notas_efn[(mm_[-1].group(1), mm_[-1].group(2))] = limpar(txt_n)
            limpo = limpo[:me.start()] + limpo[fim:]
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        # W.O. ("+:-" = vitória do mandante, "-:+" = do visitante, sem gols nas tabelas): 3-0 com os gols de campo 0-0
        wo = {(a, b): x for a, b, x in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*([+-])\s*:\s*[+–-]", limpo)}
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)\+\s*:\s*[–-]", r"\g<1>3–0", limpo)
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)[–-]\s*:\s*\+", r"\g<1>0–3", limpo)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = dict(re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)", bloco))
        notas = {(a, b): re.sub(r"\{\{.*$|<ref.*$", "", re.split(r"\|\s*[\w ]+=", v)[0]).strip()   # (sem a ref cortada: 1919)
                 for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        for k_, v_ in notas_efn.items():
            notas.setdefault(k_, v_)
        jogos = []
        for (a, b), pl in g["jogos"].items():
            # o link da própria matriz primeiro: o mesmo código pode ser outro clube noutra tabela do artigo (1960/61: "LIN"
            # é o SVS Linz numa tabela e o LASK noutra; CL4-023); sem link na matriz, o código da tabela
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            # (placar impossível é texto lido como placar: "1962–2004" do nome de um artigo, 1998/99)
            for gm, gv in [x for x in pl if x[0] <= 40 and x[1] <= 40]:
                n = notas.get((a, b), "")
                k = tuple(n.split("_"))
                if len(k) == 2 and k in notas:
                    n = notas[k]
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "pen": pens.get((a, b)), "nota": limpar(n) or None, "wo": (a, b) in wo})
        for trecho, a, b, motivo in TROCA_MATRIZ.get(t, []):   # dois clubes com os jogos trocados na matriz
            if trecho in " / ".join(caminho(mm.start()) or []):
                sw = {a: b, b: a}
                for j in jogos:
                    # (os jogos entre os dois ficam: em 1989/90 eles batem com o ogol)
                    if {j["m"], j["v"]} & {a, b} and {j["m"], j["v"]} != {a, b}:
                        j["m"], j["v"] = sw.get(j["m"], j["m"]), sw.get(j["v"], j["v"])
                        j["troca"] = f"a matriz da Wikipédia troca os jogos do {a} e do {b}: {motivo}"
        for j in jogos:   # placar da matriz que uma 3ª fonte corrige (HUN1-009)
            k = (t, j["m"], j["v"], j["gm"], j["gv"])
            if k in CORRIGE_MATRIZ:
                USADOS_MATRIZ.add(k)
                gm2, gv2, fonte = CORRIGE_MATRIZ[k]
                j["troca"] = "; ".join(x for x in (j.get("troca"), f"placar de {fonte}; a matriz da Wikipédia (en) e a "
                                                   f"RSSSF dão {j['gm']}-{j['gv']}, que não fecha com as tabelas") if x)
                j["gm"], j["gv"] = gm2, gv2
        # célula "–" com a nota de resultado dado fora de campo ("The match was rated with 2–0 points", 1993/94): W.O. sem
        # placar e sem o vencedor; o vencedor sai das tabelas publicadas (resolver_wo)
        vazios = []
        for a, b in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*[–-]\s*(?=\n|\|)", limpo):
            n = notas.get((a, b), "")
            k = tuple(n.split("_"))
            if len(k) == 2 and k in notas:
                n = notas[k]
            if not n or not FORA_DE_CAMPO.search(n):
                continue
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            vazios.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "nota": limpar(n)})
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start()), "vazios": vazios})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho}


def hora_ogol(t: str, lista: list) -> list:
    """A hora do ogol, que vem no horário de Brasília, na hora local (PE-T1, 24/12/2026; fuso.hora_local). A que
    cai depois da meia-noite, no dia seguinte, fica sem hora (como no rus-1): é a que o ogol dá ao jogo sem horário (da
    meia-noite às 4 da manhã na hora local; nenhum jogo começa nessa hora). A data não muda aqui; nos 4 de 2023/24 a
    certa é a do dia seguinte (a RSSSF e o transfermarkt), e ela entra por CORRIGE_OGOL (25/12/2026). Nos 2 de 2008/09
    a RSSSF dá a data do ogol, que fica."""
    res, n, cedo = [], 0, 0
    for o in lista:
        if isinstance(o, dict) and o.get("hora"):
            # (só os jogos com placar entram na conta do aviso; os sem placar não vão para o pacote)
            jogado = o.get("gols_mandante") is not None and o.get("resultado") not in ("ADI", "ANU", "DA")
            if mudou_dia(o.get("data"), o["hora"], "ogol", "alb-1"):
                n += jogado and str(o["id"]) not in CORRIGE_OGOL   # (a data dos de CORRIGE_OGOL já está conferida)
                o = dict(o, hora=None)
            else:
                h = hora_local(o.get("data"), o["hora"], "ogol", "alb-1")
                if h and h < "08:00":   # (antes das 8 da manhã: erro do ogol, como nos 5 de 2015/16 do gib-1)
                    cedo += jogado
                    h = None
                o = dict(o, hora=h)
        res.append(o)
    if n:
        OGOL_AVISOS[t].append(f"{n} jogo{'s' if n > 1 else ''} do ogol com a hora (de Brasília) depois da meia-noite na "
                              f"hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): fica{'m' if n > 1 else ''} "
                              "sem hora, com a data do ogol, que pode estar um dia antes")
    if cedo:
        OGOL_AVISOS[t].append(f"{cedo} jogo{'s' if cedo > 1 else ''} do ogol com a hora antes das 8 da manhã na hora local "
                              f"(um erro do ogol): fica{'m' if cedo > 1 else ''} sem hora")
    return res


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in hora_ogol(t, json.loads((DADOS / "ogol" / f"alb1_{t.replace('/', '-')}.json").read_text(encoding="utf-8"))):
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2020 (19 a 22)
        if str(o["id"]) in PLACAR_ADI_OGOL:
            gm_, gv_, motivo_ = PLACAR_ADI_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): fica {gm_}-{gv_} ({motivo_})")
            o = dict(o, gols_mandante=gm_, gols_visitante=gv_, resultado=f"{gm_}-{gv_}")
        anu_jogo = o["resultado"] == "ANU" and not (t in INTERROMPIDA and (o.get("rodada") or 0) > INTERROMPIDA_RODADA[t])
        try:   # (o ogol dá "0000-00-00" aos jogos sem data: 1995/96)
            date.fromisoformat(o["data"] or "")
        except ValueError:
            o = dict(o, data=None, hora=None)
        if (o["resultado"] in ("ADI", "ANU") and not anu_jogo) or str(o["id"]) in IGNORA_OGOL:
            if str(o["id"]) in IGNORA_OGOL:
                OGOL_AVISOS[t].append(f"jogo do ogol fora do pacote: {IGNORA_OGOL[str(o['id'])]}")
            elif o["resultado"] in ("ADI", "ANU"):
                SEM_PLACAR_OGOL[t].append({"m": clubes.ogol(o["mandante_id"], t), "v": clubes.ogol(o["visitante_id"], t),
                                           "data": o["data"], "rodada": o.get("rodada"), "id": o["id"],
                                           "resultado": o["resultado"]})
            continue
        m = (OGOL_CLUBE_ERRADO.get((t, o["mandante_id"]), ("",))[0] or clubes.ogol(o["mandante_id"], t)
             or clubes.esd(o["mandante"], t))
        v = (OGOL_CLUBE_ERRADO.get((t, o["visitante_id"]), ("",))[0] or clubes.ogol(o["visitante_id"], t)
             or clubes.esd(o["visitante"], t))
        if str(o["id"]) in CLUBE_OGOL_JOGO:
            lado, certo, motivo = CLUBE_OGOL_JOGO[str(o["id"])]
            OGOL_AVISOS[t].append(f"{m} x {v} ({o['data']}): fica {certo} no lugar do {v if lado == 'v' else m} ({motivo})")
            m, v = (m, certo) if lado == "v" else (certo, v)
        if str(o["id"]) in TROCA_JOGO_OGOL:
            m_, v_, gm_, gv_, d_, motivo_ = TROCA_JOGO_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{m} {o['gols_mandante']}-{o['gols_visitante']} {v} ({o['data']}, ogol {o['id']}): fica "
                                  f"{m_} {gm_}-{gv_} {v_} ({d_}) ({motivo_})")
            m, v = m_, v_
            o = dict(o, mandante=m_, visitante=v_, gols_mandante=gm_, gols_visitante=gv_, data=d_, hora=None,
                     _troca=motivo_)
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            o_q = "data" if (corr[1], corr[2]) == (o["gols_mandante"], o["gols_visitante"]) else "placar"
            OGOL_AVISOS[t].append(f"{m} x {v}: {o_q} corrigid{'a' if o_q == 'data' else 'o'} para "
                                  f"{corr[0] if o_q == 'data' else f'{corr[1]}-{corr[2]}'} ({corr[3]})")
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        if mando:
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"{o_q} corrigid{'a' if o_q == 'data' else 'o'}: {corr[3]}"
        res.append({"data": o["data"], "hora": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": "awd" if str(o["id"]) in AWD_OGOL else None,
                    "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""),
                                                                   (f"jogo corrigido: {o['_troca']}" if o.get("_troca") else ""))
                                                       if x) or None, "pen": None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    "regular": bool(r) or not (o["fase"] or ""),
                    "fase_fixa": (DESEMPATE_OGOL.get((t, o["fase"])) or
                                  ((FASE_PLAYOFF.get(o["fase"], "Desempate") if t in PLAYOFF else "Desempate")
                                   if (o["fase"] or "") in FASES_OGOL else None))})
    # data do ogol fora da temporada (1946/47: 1944-04-26; 1999/00: 2009-10-26): o mesmo dia e mês no ano da temporada,
    # quando cai perto dos outros jogos da mesma rodada (até 7 dias)
    def na_temporada(d: str) -> bool:
        return (f"{ano_inicio(t)}-06-15" <= d <= f"{ano_inicio(t) + 1}-07-31") if "/" in t else d[:4] == t[:4]
    for j in res:
        if not j["data"] or na_temporada(j["data"]):
            continue
        rod = sorted(k["data"] for k in res if k["rodada"] == j["rodada"] and k is not j and k["data"]
                     and na_temporada(k["data"]))
        for a in (ano_inicio(t), ano_inicio(t) + 1):
            d = f"{a}{j['data'][4:]}"
            if na_temporada(d) and rod and min(abs((date.fromisoformat(d) - date.fromisoformat(r)).days) for r in rod) <= 7:
                quais = f"da rodada {j['rodada']}" if j["rodada"] else "da mesma fase (o ogol não dá a rodada)"
                j["obs"] = "; ".join(x for x in (j["obs"], f"data do ogol com o ano errado ({j['data']}): o mesmo dia e mês "
                                                 f"no ano da temporada, perto dos outros jogos {quais}") if x)
                j["data_ano"], j["data"] = j["data"], d
                break
    # datas do ogol x RSSSF (mesmo par e mesmo placar): com o mesmo dia e mês e outro ano, o ano do ogol está errado
    # (1926/27, 1943/44); as outras diferenças (muitas são a data da rodada na RSSSF) ficam, contadas no relatório
    rs = datas_rsssf(t)
    for j in res:
        if not j["data"] or j["gm"] is None or str(j["ogol"]["id"]) in CORRIGE_OGOL:
            continue
        cand = [x for x in rs if j["m"] in x[0] and j["v"] in x[1] and (x[2], x[3]) == (j["gm"], j["gv"])]
        if len(cand) != 1:
            continue
        # data do ogol fora da temporada, com o mesmo dia e mês da RSSSF: o ano do ogol está errado
        fora = not ((f"{ano_inicio(t)}-06-15" <= j["data"] <= f"{ano_inicio(t) + 1}-07-31") if "/" in t else
                    (f"{ano_inicio(t)}-01-01" <= j["data"] <= f"{ano_inicio(t)}-12-31"))   # (ano civil de 1950 a 1956)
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
    """(Sem uso no alb-1: o football-data não tem a liga albanesa.)"""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "ALB.csv"
    if not arq.exists():
        return res
    with open(arq, encoding="utf-8-sig") as f:
        for x in csv.DictReader(f):
            if not x.get("HG"):
                continue
            t = f"{x['Season'][:4]}/{x['Season'][-2:]}"
            d, mth, y = x["Date"].split("/")
            data = f"{y if len(y) == 4 else '20' + y}-{mth}-{d}"
            res[t].append({"data": data, "hora": x.get("Time") or None, "m": clubes.esd(x["Home"], t),
                           "v": clubes.esd(x["Away"], t), "nm": x["Home"], "nv": x["Away"],
                           "gm": int(x["HG"]), "gv": int(x["AG"])})
    return res


def carregar_espn() -> dict[str, list[dict]]:
    res = {}
    for arq in sorted((DADOS / "espn").glob("alb1_*.json")):
        jogos = []
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL"):
                continue
            utc = datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00"))
            jogos.append(dict(j, data=utc.astimezone(OSLO).date().isoformat(), utc=utc, gm=int(j["gols_mandante"]),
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


def _texto_html(raw: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", raw)).replace("\r", "").replace("\x96", "-")


def sem_pontos(s: str) -> str:
    """"C.F.R. Cluj" -> "CFR Cluj", "F.C.S.B." -> "FCSB" (as siglas da RSSSF com pontos)."""
    return re.sub(r"\b((?:[A-Z]\.){2,})", lambda m: m.group(1).replace(".", ""), s).strip()


def campeoes_rsssf() -> dict[str, str]:
    """albachamp.html: "1930    SK Tirana", "1962/63 Partizani Tiranë", "1999/00 SK Tirana" (os torneios de guerra, com
    recuo, e as linhas "no competition" ficam fora)."""
    t = texto_rsssf(DADOS / "rsssf" / "albachamp.html")
    res = {}
    for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*$", t, re.M):
        if re.search(r"(?i)no (official )?competition|abandoned", m.group(2)):
            continue
        res[m.group(1)] = m.group(2).strip()
    return res


def texto_rsssf(arq: Path) -> str:
    return rsssf_alb.texto(arq)


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF (rsssf_nome em edicoes.py), que traz depois a 2ª divisão e a copa."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return None
    return texto_rsssf(arq), rsssf_url(t)


RSSSF_APELIDOS: dict[str, str] = {}


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """As datas das rodadas da RSSSF (o par e o placar), para conferir as do ogol: (mandantes, visitantes, gols, gols,
    data)."""
    return [(nome_rs(r["a"], t), nome_rs(r["b"], t), r["gm"], r["gv"], r["data"]) for r in rodadas_rsssf(t) if r["data"]]


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    return RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(s, t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """W.O. das rodadas da RSSSF ("Delvina  awd  Maliqi  [awarded 3-0]"): (mandante, visitante, nota)."""
    return [(nome_rs(r["a"], t), nome_rs(r["b"], t), r["nota"]) for r in rodadas_rsssf(t) if r.get("awd")]


RODADAS_RS: dict[str, list[dict]] = {}


def rodadas_rsssf(t: str) -> list[dict]:
    """Os jogos da liga na página da temporada da RSSSF: as rodadas (desde 1994/95, com a data) ou, sem elas, a matriz de
    resultados (de 1930 a 1949 e 2011/12: sem rodada nem data; "2*0" é o W.O.). As decisões depois da tabela ficam em
    desempates_rsssf."""
    if t not in RODADAS_RS:
        pg = pagina_rsssf(t)
        res = []
        rod = [j for j in (rsssf_alb.jogos(pg[0], t) if pg else []) if j["secao"] == "liga"]
        for j in rod:
            res.append({"secao": "", "rodada": j["rodada"], "data": j["data"], "a": j["m"], "b": j["v"], "gm": j["gm"],
                        "gv": j["gv"], "nota": j["nota"], "awd": j["awd"], "gols_txt": j["gols_txt"]})
        if not rod and pg:
            for j in rsssf_alb.cruzadas(pg[0]):
                if j["np"]:
                    continue
                res.append({"secao": "", "rodada": None, "data": None, "a": j["a"], "b": j["b"], "gm": j["gm"],
                            "gv": j["gv"], "nota": "awarded (matriz da RSSSF: \"*\")" if j["awd"] else None,
                            "awd": j["awd"], "gols_txt": None, "matriz": True})
        RODADAS_RS[t] = res
    return RODADAS_RS[t]


def autores_rs(r: dict) -> tuple | None:
    """Os autores dos gols de um jogo da RSSSF (quando a conta fecha com o placar)."""
    return rsssf_alb.autores(r["gols_txt"], r["gm"], r["gv"]) if r.get("gols_txt") else None


def desempates_rsssf(t: str) -> list[dict]:
    """As decisões depois da tabela na página da temporada ("Championship Playoff", "Championship Final", "Relegation
    Playoff", "Top-4 Playoff"); a barragem com a 2ª divisão ("Promotion/Relegation Playoff") já fica fora da leitura."""
    pg = pagina_rsssf(t)
    return [j for j in (rsssf_alb.jogos(pg[0], t) if pg else []) if j["secao"] != "liga"]


N_D228: Counter = Counter()   # D-228, a conta das 87 temporadas (vai para o relatório)


def d228(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """D-228 (regra comum do Guilherme, 25/12/2026; intervalos.py): o jogo sob intervalo de datas nas rodadas da RSSSF
    ("Round 18 [Aug 2,3]", "Round 6 [Oct 17,18,20]") fica sem data, com "data entre 2 e 3/08 (a página dá só o
    intervalo)". Em 1996/97 o leitor (rsssf_alb.data_colchete) já o deixava sem data; faltava a observação. Em 1997/98 e
    1998/99 a data é a do ogol: até 25/12 (PE-58), quando ele punha todos os jogos do intervalo num dia só (o da rodada),
    o jogo ficava sem data; pela D-245 (26/12/2026) fica o dia do ogol dentro do intervalo, com "(...; dia do ogol)"; o dia
    do ogol fora do intervalo fica, com o aviso (em 1998/99 o ogol dá muitas vezes o dia anterior ao da RSSSF). D-246: o
    dia com "?" da página vale para o jogo sem data, com "data incerta"."""
    pg = pagina_rsssf(t)
    if not pg:
        return
    bls = intervalos.blocos("\n".join(rsssf_alb._corpo(pg[0])), ano_inicio(t))
    if not bls:
        return
    cs = {c for j in jogos for c in (j["m"], j["v"])}
    n, sem_par = intervalos.aplicar(jogos, bls, lambda nome: nome_rs_curto(nome, cs, t), "ogol")
    N_D228.update(n)
    if n["sob intervalo"]:
        ocorr.append(f"{n['sob intervalo']} jogos sob intervalo de datas na RSSSF (\"Round 2 [Sep 20,21]\", D-228): "
                     + (f"{n['sem data']} ficam sem data, com \"data entre ...\"" if n["sem data"] else "nenhum fica sem data")
                     + (f"; {n['D-245']} ficam com o dia do ogol dentro do intervalo, com \"(...; dia do ogol)\" (D-245)"
                        if n["D-245"] else "")
                     + (f" ({n['sem data (a rodada num dia só, fora do intervalo)']} porque o ogol põe a rodada toda num "
                        f"dia fora do intervalo)" if n["sem data (a rodada num dia só, fora do intervalo)"] else "")
                     + (f"; {n['fora do intervalo']} com a data do ogol fora do intervalo, que fica, com o aviso"
                        if n["fora do intervalo"] else ""))
    if n["sob dia incerto"]:
        ocorr.append(f"{n['sob dia incerto']} jogo(s) sob dia incerto na RSSSF: {n['D-246']} com o dia, com \"data incerta\" "
                     f"(D-246); {n['dia incerto, com a data de outra fonte']} com a data do ogol")
    for x in sem_par:
        ocorr.append(f"D-228: jogo da RSSSF sob intervalo sem par no pacote — {x}")


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Partizani", "SK. Tirana", "Ismail Qemali (Vl)", "IQ/Flamurtari") entre os clubes da
    temporada: o do cadastro, ou os clubes cujo nome (com a cidade) tem as palavras dele no começo das palavras, na ordem."""
    c = nome_rs_1(nome, t)
    if c in cs:
        return {c}
    n = clubes._normal(re.sub(r"\(.*?\)", "", nome)).split()
    res = set()
    for c in cs:
        for alvo_ in {f"{c} {clubes.CLUBES[c][0]}"} | {f"{n_} {clubes.CLUBES[c][0]}" for n_ in clubes.NOMES_EPOCA.get(c, [])}:
            alvo = clubes._normal(alvo_).split()
            k = 0
            for w in alvo:
                if k < len(n) and w.startswith(n[k]):
                    k += 1
            if n and k == len(n) and alvo[0].startswith(n[0]):
                res.add(c)
    return res


def mando_matriz_rsssf(t: str, etapas: list[dict], rs: list[dict], ocorr: list[str]) -> None:
    """De 1930 a 1949 a RSSSF tem a matriz (a linha é o mandante) e a da Wikipédia, que a cita como fonte, põe alguns pares
    com os dois jogos trocados de casa (1945: Vllaznia 9-0 Tomori em Shkodër e Tomori 0-2 Vllaznia em Berat; a RSSSF,
    Vllaznia 2-0 Tomori e Tomori 0-9 Vllaznia): os mesmos dois resultados, cada um na casa do outro, e as mesmas tabelas.
    Nesses pares fica o mando da RSSSF (a fonte da matriz da Wikipédia, atualizada em 2023)."""
    if not any(r.get("matriz") for r in rs):
        return
    unico = {}
    for r in rs:
        if len(r["A"]) == 1 and len(r["B"]) == 1:
            unico.setdefault((next(iter(r["A"])), next(iter(r["B"]))), []).append(r)
    n, pares = 0, []
    for e in etapas:
        por_par = defaultdict(list)
        for j in e["jogos"]:
            if j["gm"] is not None:
                por_par[(j["m"], j["v"])].append(j)
        for (a, b), js in list(por_par.items()):
            if a > b or len(js) != 1 or len(por_par.get((b, a), [])) != 1:
                continue
            ra, rb = unico.get((a, b), []), unico.get((b, a), [])
            if len(ra) != 1 or len(rb) != 1:
                continue
            jab, jba = js[0], por_par[(b, a)][0]
            r_ab, r_ba = ra[0], rb[0]
            if (jab["gm"], jab["gv"]) == (r_ab["gm"], r_ab["gv"]):
                continue
            # o jogo "a x-y b" da Wikipédia é o "b y-x a" da RSSSF, e o "b p-q a" é o "a q-p b"
            if (jab["gm"], jab["gv"]) == (r_ba["gv"], r_ba["gm"]) and (jba["gm"], jba["gv"]) == (r_ab["gv"], r_ab["gm"]):
                for j in (jab, jba):
                    velho = f"{j['m']} {j['gm']}-{j['gv']} {j['v']}"
                    j["m"], j["v"], j["nm"], j["nv"], j["gm"], j["gv"] = j["v"], j["m"], j["nv"], j["nm"], j["gv"], j["gm"]
                    j["obs"] = "; ".join(x for x in (j.get("obs"), f"mando da matriz da RSSSF; a da Wikipédia (que cita a RSSSF) "
                                                     f"dá {velho}, na outra casa") if x)
                n += 2
                pares.append(f"{a} x {b}")
    if n:
        ocorr.append(f"{n} jogos ({len(pares)} pares) com o mando da matriz da RSSSF: a da Wikipédia, que a cita como fonte, "
                     f"dá os dois jogos do par trocados de casa (os mesmos resultados; as tabelas não mudam): "
                     + ", ".join(pares))


def casar_rsssf(t: str, etapas: list[dict], jogos: list[dict], pts, ocorr: list[str]) -> None:
    """Rodada e data da RSSSF nos jogos da matriz da Wikipédia (o mesmo par, e o mesmo placar quando o par tem mais de um
    jogo na fase); com o placar diferente, fica o da RSSSF só quando ele fecha melhor com as tabelas publicadas (a da
    Wikipédia e a da RSSSF) — a RSSSF é a 3ª fonte. Jogo da matriz a mais (a fase com a RSSSF inteira e um jogo da matriz
    sem par nela, que, tirado, fecha as tabelas: a matriz repetida, 1996/97): sai."""
    rs = rodadas_rsssf(t)
    if not rs:
        return
    cs = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
    for r in rs:
        r["A"], r["B"] = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
    mando_matriz_rsssf(t, etapas, rs, ocorr)

    def fase_da(r):
        s_ = r["secao"].lower()
        return "Primeira fase" if "fall" in s_ else "Segunda fase" if "spring" in s_ else None

    def liga_da(r):
        m_ = re.search(r"1/([ab])\b", r["secao"].lower())
        return f"Liga I{m_.group(1).upper()}" if m_ else None

    def cand(r, mesmo_placar):
        res = []
        for e in etapas:
            if fase_da(r) and e["fase"] != fase_da(r) or liga_da(r) and e["grupo"] and e["grupo"] != liga_da(r):
                continue
            for j in e["jogos"]:
                if j.get("_rs") or j["gm"] is None or j["m"] not in r["A"] or j["v"] not in r["B"]:
                    continue
                if mesmo_placar and (j["gm"], j["gv"]) != (r["gm"], r["gv"]):
                    continue
                res.append((e, j))
        return res

    def dist(e, par):
        pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
        if e["rs"]:
            pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})
        c_ = calcular(e["base"] + e["jogos"] if e.get("acumula") else e["jogos"], pts)
        return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in par if c in p_ for q in range(6))

    def marca(j, r):
        j["_rs"] = r
        r["_j"] = j
        j["rodada"] = r["rodada"]
        j["data"] = j["data"] or r["data"]
        j["fonte"] = "Wikipédia (matriz) + RSSSF"
        if r["nota"] and re.search(r"(?i)award", r["nota"]):
            j["especial"] = "awd"
        if r["nota"]:
            j["obs"] = "; ".join(x for x in (j["obs"], f"RSSSF: {r['nota']}") if x)
    for r in rs:   # 1º, o mesmo par com o mesmo placar
        c_ = cand(r, True)
        if c_:
            marca(c_[0][1], r)
    trocas = []
    for r in rs:   # depois, o mesmo par com outro placar: um jogo só do par sem a RSSSF
        if r.get("_j"):
            continue
        c_ = cand(r, False)
        if len(c_) != 1:
            continue
        e, j = c_[0]
        antes = dist(e, (j["m"], j["v"]))
        velho = (j["gm"], j["gv"])
        j["gm"], j["gv"] = r["gm"], r["gv"]
        if dist(e, (j["m"], j["v"])) < antes:
            j["obs"] = "; ".join(x for x in (j["obs"], f"placar da RSSSF (rodada {r['rodada']}), que fecha com as tabelas; a "
                                             f"matriz da Wikipédia dá {velho[0]}-{velho[1]}") if x)
            j["trocado"] = True
            trocas.append(f"{j['m']} x {j['v']} (rodada {r['rodada']}): fica {r['gm']}-{r['gv']} pela RSSSF, que fecha com as "
                          f"tabelas; a matriz da Wikipédia dá {velho[0]}-{velho[1]}")
        else:
            j["gm"], j["gv"] = velho
            ocorr.append(f"placar diferente na RSSSF — {j['m']} x {j['v']} (rodada {r['rodada']}): matriz {velho[0]}-{velho[1]}, "
                         f"RSSSF {r['gm']}-{r['gv']} (fica a matriz, que fecha melhor com as tabelas)")
        marca(j, r)
    ocorr.extend(trocas)
    # o jogo que a RSSSF dá na outra casa do par (1959: "Valur 0-0 Fram" e "Valur 2-1 Fram", os dois com o Valur em casa; a
    # matriz dá Fram 0-0 Valur e Valur 2-1 Fram): o mesmo placar com os clubes trocados, num jogo da matriz que sobrou. Fica
    # o mando da matriz (a RSSSF repete o mandante)
    for r in rs:
        if r.get("_j"):
            continue
        c_ = [(e, j) for e in etapas for j in e["jogos"] if not j.get("_rs") and j["gm"] is not None and j["m"] in r["B"]
              and j["v"] in r["A"] and (j["gm"], j["gv"]) == (r["gv"], r["gm"])]
        if len(c_) == 1:
            e, j = c_[0]
            marca(j, r)
            j["obs"] = "; ".join(x for x in (j["obs"], f"a RSSSF dá o jogo na casa do {j['v']} (rodada {r['rodada']}); fica o "
                                             f"mando da matriz da Wikipédia") if x)
            ocorr.append(f"{j['m']} x {j['v']} ({j['gm']}-{j['gv']}): a RSSSF dá o jogo na outra casa (rodada {r['rodada']}, "
                         f"{r['a']} x {r['b']}); fica o mando da matriz da Wikipédia, com a rodada e a data da RSSSF")
    # o par a par não vê as trocas que só fecham juntas (a matriz e a RSSSF com dois jogos do mesmo clube trocados): as
    # diferenças que ficaram com a matriz, testadas na temporada inteira, uma a uma e duas a duas; fica a RSSSF quando a
    # distância total às duas tabelas publicadas cai
    for e in etapas:
        pend = [j for j in e["jogos"] if j.get("_rs") and not j.get("trocado") and j["gm"] is not None
                and (j["gm"], j["gv"]) != (j["_rs"]["gm"], j["_rs"]["gv"])]
        if not pend:
            continue
        cs_e = [x["clube"] for x in e["tb"]["ativos"]]

        def total():
            return dist(e, cs_e)
        melhorou = True
        while melhorou and pend:
            melhorou = False
            base_d = total()
            grupos_ = [[j] for j in pend] + [[a_, b_] for i_, a_ in enumerate(pend) for b_ in pend[i_ + 1:]]
            melhor = None
            for g_ in grupos_:
                velhos = [(j["gm"], j["gv"]) for j in g_]
                for j in g_:
                    j["gm"], j["gv"] = j["_rs"]["gm"], j["_rs"]["gv"]
                d_ = total()
                for j, vp in zip(g_, velhos):
                    j["gm"], j["gv"] = vp
                if d_ < base_d and (melhor is None or d_ < melhor[0]):
                    melhor = (d_, g_)
            if melhor:
                for j in melhor[1]:
                    velho = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = j["_rs"]["gm"], j["_rs"]["gv"]
                    j["trocado"] = True
                    j["obs"] = "; ".join(x for x in (j["obs"], f"placar da RSSSF (rodada {j['_rs']['rodada']}), que fecha com as "
                                                     f"tabelas junto com {'o outro jogo trocado' if len(melhor[1]) > 1 else 'os outros'}; "
                                                     f"a matriz da Wikipédia dá {velho[0]}-{velho[1]}") if x)
                    ocorr.append(f"{j['m']} x {j['v']} (rodada {j['_rs']['rodada']}): fica {j['gm']}-{j['gv']} pela RSSSF, que "
                                 f"fecha com as tabelas na temporada inteira; a matriz da Wikipédia dá {velho[0]}-{velho[1]}")
                    ocorr[:] = [o for o in ocorr if not (o.startswith(f"placar diferente na RSSSF — {j['m']} x {j['v']} "
                                                                       f"(rodada {j['_rs']['rodada']})"))]
                    pend.remove(j)
                melhorou = True
    for e in etapas:
        n_esp = sum(pub_wiki(x, pts)[0] for x in e["tb"]["ativos"]) // 2
        sobra = [j for j in e["jogos"] if not j.get("_rs")]
        if not sobra or sum(1 for j in e["jogos"] if j.get("_rs")) != n_esp:
            continue
        for j in sobra:
            antes = dist(e, (j["m"], j["v"]))
            e["jogos"].remove(j)
            if dist(e, (j["m"], j["v"])) < antes:
                if jogos is not e["jogos"]:
                    jogos.remove(j)
                ocorr.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: jogo a mais na matriz da Wikipédia (a RSSSF tem os "
                             f"{n_esp} jogos da {(e['grupo'] or e['fase'])}, sem este; sem ele, as tabelas fecham): fora do "
                             f"pacote")
            else:
                e["jogos"].append(j)
    total = sum(len(e["jogos"]) for e in etapas)
    casados = sum(1 for e in etapas for j in e["jogos"] if j.get("_rs"))
    sem = [r for r in rs if not r.get("_j")]
    if any(r.get("matriz") for r in rs):
        ocorr.append(f"matriz da RSSSF (3ª fonte dos placares): {casados} de {total} jogos da matriz da Wikipédia com par "
                     f"nela" + (f"; {len(sem)} jogos da RSSSF sem par na da Wikipédia (ex.: {sem[0]['a']} {sem[0]['gm']}-"
                                f"{sem[0]['gv']} {sem[0]['b']})" if sem else ""))
        return
    ocorr.append(f"RSSSF rodada a rodada: {casados} de {total} jogos da matriz com a rodada"
                 f" ({sum(1 for e in etapas for j in e['jogos'] if j.get('_rs') and j['data'])} com a data)"
                 + (f"; {len(sem)} jogos da RSSSF sem par na matriz (ex.: {sem[0]['a']} {sem[0]['gm']}-{sem[0]['gv']} "
                    f"{sem[0]['b']}, rodada {sem[0]['rodada']})" if sem else ""))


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
            x[6] += 0 if len(pts) > 3 and gp == gc == 0 else pts[k - 1]   # o 0-0 sem ponto (SEM_PONTO_0A0)
        if j["gm"] == j["gv"] and j["fase"] == "Liga" and (j.get("pen") or j.get("pen_venc")):
            t[j.get("pen_venc") or (j["m"] if j["pen"][0] > j["pen"][1] else j["v"])][7] += 1
        if TEMPORADA_ATUAL[0] in BONUS_GOLEADA | BONUS_FORA and j["fase"] in ("Liga", "Fase regular"):
            # (o ponto a mais ou a menos de 1989/90 e 1995/96: bonus_jogo; vai na coluna do ponto extra)
            bm, bv = bonus_jogo(TEMPORADA_ATUAL[0], j["gm"], j["gv"])
            t[j["m"]][7] += bm
            t[j["v"]][7] += bv
    return t


TEMPORADA_ATUAL: list = [None]   # (a temporada que o main está montando: o bônus de calcular)


def ordenar(t, ajuste, criterio, jogos, pts) -> list[str]:
    def p(c):
        return t[c][6] + t[c][7] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, *_ = t[c]
        if criterio == "ppj":   # 2020: a média de pontos por jogo, depois o saldo
            return (-(p(c) / t[c][0] if t[c][0] else 0), -(gp - gc), -gp)
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        if criterio == "vitorias":   # 1992 a 1993/94, 2002/03 e 2008/09: o número de vitórias antes do saldo
            return (-v, -(gp - gc), -gp)
        return (-(gp - gc), -gp)
    if criterio == "ppj":
        return sorted(sorted(t), key=geral)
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
    p = pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)
    if len(pts) > 3:   # os 0-0 que a tabela da Wikipédia não conta (SEM_PONTO_0A0): empates sem ponto
        e += pts[3] - (v + e + d)
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], p]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
def tabelas_rsssf(t: str) -> list[list[dict]]:
    """As tabelas da 1ª divisão na página da temporada da RSSSF (a da liga; nos anos de fases, a 1ª fase, os grupos e o
    grupo final), sem a "Halfway Table" (a do meio da temporada, 2023/24)."""
    pg = pagina_rsssf(t)
    return [b["linhas"] for b in rsssf_alb.tabelas(pg[0]) if "halfway" not in b["secao"].lower()] if pg else []


def url_tabela_rsssf(t: str) -> str:
    return rsssf_url(t)


def tabela_rsssf(t: str) -> tuple[list[dict], str] | None:
    """A primeira tabela da temporada na RSSSF (a da liga ou a da fase regular)."""
    tbs = tabelas_rsssf(t)
    return (tbs[0], url_tabela_rsssf(t)) if tbs else None


def sem_cadastro(t: str, tbs: list[dict]) -> None:
    for tb in tbs:
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")


def fora_do_campeonato(tb: dict) -> bool:
    """Tabela de outra competição no mesmo artigo: a 2ª divisão (First Division, Birinci Divizion) e as barragens de
    acesso e rebaixamento ("relegation play-offs", "promotion")."""
    # (a "Qualification round" de 1952 é a 1ª fase da liga; a "Interrupted Championship 1948-49", no artigo de 1948, é a
    # temporada anulada, fora do escopo)
    return bool(re.search(r"(?i)first division|kategoria e (par|dyt)|promotion|relegation play-?offs?\b|interrupted",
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
            obs = f"nota da matriz da Wikipédia: {nota}" if nota else None
            if j["wo"]:
                venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                obs = "; ".join(x for x in (f"W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+:-\" na matriz da "
                                            f"Wikipédia; o 3-0 é o placar do pacote para o W.O.)", obs) if x)
            if j.get("troca"):
                obs = "; ".join(x for x in (obs, j["troca"]) if x)
            js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": "Liga",
                       "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                       "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                       "campo": (0, 0) if j["wo"] else None, "obs": obs})
    for (t_, m, v), (venc, motivo) in PENALTI_VENCEDOR.items():   # vencedor dos pênaltis trocado na matriz (HUN1-012)
        cand = [j for j in js if t_ == t and (j["m"], j["v"]) == (m, v) and j["gm"] == j["gv"]]
        if t_ == t and len(cand) != 1:
            raise SystemExit(f"{t}: pênaltis sem o jogo: {m} x {v}")
        for j in cand:
            j["pen"], j["pen_venc"] = None, venc
            j["obs"] = "; ".join(x for x in (j["obs"], f"empate; {venc} venceu nos pênaltis: {motivo}") if x)
            ocorr.append(f"{m} x {v}: {venc} venceu nos pênaltis ({motivo})")
    for m, v, motivo in JOGOS_SEM_PONTOS.get(t, []):   # anulados e registrados 0-0 sem pontos, fora da matriz (HUN1-011)
        if any((j["m"], j["v"]) == (m, v) for j in js):
            raise SystemExit(f"{t}: o jogo anulado {m} x {v} já está na matriz")
        js.append({"m": m, "v": v, "nm": m, "nv": v, "gm": 0, "gv": 0, "fase": "Liga", "grupo": None, "rodada": None,
                   "data": None, "hora": None, "fonte": "magyarfutball", "fonte_id": None, "especial": "awd", "pen": None,
                   "campo": None, "obs": motivo})
        ocorr.append(f"{m} x {v}: a matriz da Wikipédia não tem o jogo; entra 0-0 decidido fora de campo, sem pontos ({motivo})")
    if t in VAGA_VENDIDA:   # os jogos do clube que vendeu a vaga, na matriz com o nome do comprador (D-70)
        comprador, vendedor, lista, motivo = VAGA_VENDIDA[t]
        for m, v, gm, gv, data, rodada in lista:
            alvo = (comprador if m == vendedor else m, comprador if v == vendedor else v, gm, gv)
            cand = [j for j in js if (j["m"], j["v"], j["gm"], j["gv"]) == alvo]
            if len(cand) != 1:
                raise SystemExit(f"{t}: jogo do {vendedor} sem um jogo só na matriz: {m} x {v} {gm}-{gv}")
            j = cand[0]
            j["m"], j["v"], j["data"], j["rodada"] = m, v, data, rodada
            j["fonte"] = "Wikipédia (matriz) + transfermarkt"
            j["obs"] = "; ".join(x for x in (j["obs"], motivo) if x)
        ocorr.append(f"os {len(lista)} jogos do {vendedor} (rodadas 1 a 17) estão na matriz com o nome do {comprador}: voltam ao "
                     f"{vendedor} (transfermarkt; D-70); a classificação fica com a linha oficial do {comprador}")
    if t in ANULADOS_CLUBE:   # resultados apagados: o jogo fica, sem placar (n/p), com o placar de campo na observação
        c, motivo = ANULADOS_CLUBE[t]
        anul = [j for j in js if c in (j["m"], j["v"])]
        for j in anul:
            j["obs"] = "; ".join(x for x in (f"jogo anulado ({j['gm']}-{j['gv']}): {motivo}",
                                             (j["obs"] or "").replace("nota da matriz da Wikipédia: Due to the exclusion of "
                                                                      "Szeged LC, the results against him did not count "
                                                                      "towards the final table of the championship.", "")) if x)
            j["gm"] = j["gv"] = None
            j["especial"], j["campo"] = "n/p", None
        ocorr.append(f"{len(anul)} jogos do {c} anulados (n/p, sem placar; o de campo na observação): {motivo}")
    for b in W["blocos"]:
        if b["clubes"] <= cs:
            js += [wo_pendente(v, "Liga", None) for v in b.get("vazios", [])]
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). 1992: os grupos A e
# B; de 2016/17 a 2019/20: o grupo do título ("Championship round") e o de rebaixamento ("Relegation round")
# (o grupo só com a letra: o painel escreve "Grupo A")
FASES_WIKI = [("group a", ("Primeira fase", "A")), ("group b", ("Primeira fase", "B")),
              ("group c", ("Primeira fase", "C")),
              ("group 1", ("Grupo do título", None)), ("group 2", ("Grupo intermediário", None)),
              ("group 3", ("Grupo de rebaixamento", None)),
              ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None)),
              ("final round", ("Grupo do título", None)), ("final four", ("Grupo do título", None)),
              ("first phase", ("Primeira fase", None)), ("first stage", ("Fase regular", None)),
              ("first round", ("Fase regular", None)), ("regular season", ("Fase regular", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {
}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {}
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {}
USADOS_MATRIZ: set = set()
DATAS_FINAL: dict[str, tuple] = {}
ANULADOS_CLUBE: dict[str, tuple] = {}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
MATRIZ_COM_DATAS_OGOL: set = set(GRUPOS)
LEVA_SO_DO_GRUPO: set = set()
ULTIMA_FASE: dict[str, tuple] = {}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {}


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    return [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
            and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
            and not re.search(r"(?i)^(?!.*group).*final standings", " / ".join(tb["caminho"] or []))]


def mata_mata_wiki(W: dict) -> list[tuple]:
    """Tabela de confrontos de colocação ("|1st place || Time 1 || 4–3 || Time 2 || 3–2 || 1–1"): [(posição, mandante
    do 1º jogo, visitante, gols, gols, gols, gols)]."""
    res = []
    for m in re.finditer(r"^\|\s*(\d+)(?:st|nd|rd|th) place\s*\|\|(.*)$", W["texto"], re.M):
        cel = [c.strip() for c in m.group(2).split("||")]
        alvos = [re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", c) for c in cel]
        pl = [re.match(r"^\s*(\d+)\s*[–-]\s*(\d+)", limpar(c)) for c in cel]
        if len(cel) < 5 or not alvos[0] or not alvos[2] or not pl[3] or not pl[4]:
            continue
        a = W["ident"](alvos[0].group(1), alvos[0].group(2) or alvos[0].group(1))
        b = W["ident"](alvos[2].group(1), alvos[2].group(2) or alvos[2].group(1))
        res.append((int(m.group(1)), a, b, int(pl[3].group(1)), int(pl[3].group(2)), int(pl[4].group(1)), int(pl[4].group(2))))
    return res


def liga_wiki_fases(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """Temporada com grupos e fase final (1945/46: grupos Leste e Oeste, depois o grupo do título e o de rebaixamento;
    1970: grupos A e B e os confrontos de colocação entre as mesmas posições). Cada tabela, com a sua matriz, é uma fase."""
    etapas, jogos = [], []
    for tb in tabelas_liga(W):
        cam = " / ".join(tb["caminho"] or []).lower()
        fase, grupo = next((fg for k, fg in FASES_WIKI if k in cam), ("Liga", None))
        cs = {x["clube"] for x in tb["ativos"]}
        js = []
        for b in blocos_da(W, cs):
            for j in b["jogos"]:
                js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": fase,
                           "grupo": grupo, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                           "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                           "campo": (0, 0) if j["wo"] else None,
                           "obs": "; ".join(x for x in (f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else "",
                                                        j.get("troca")) if x) or None})
        for b in blocos_da(W, cs):
            js += [wo_pendente(v, fase, grupo) for v in b.get("vazios", [])]
        if t in RETIRADO_WO and not fase.startswith("Grupo d"):
            # o clube retirado com os resultados anulados (linha sem os números): os adversários ganham por W.O. os jogos
            # que a matriz não tem (o vencedor pelas tabelas, em resolver_wo)
            tem_ = {(j["m"], j["v"]) for j in js}
            for x in tb["times"]:
                if x["clube"] in cs or x["clube"].startswith("?"):
                    continue
                for c in sorted(cs):
                    for m_, v_ in ((c, x["clube"]), (x["clube"], c)):
                        if (m_, v_) not in tem_:
                            js.append(wo_pendente({"m": m_, "v": v_, "nm": m_, "nv": v_, "nota": RETIRADO_WO[t]}, fase, grupo))
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a matriz da Wikipédia")
        # grupo do título e de rebaixamento: a base são os jogos da fase anterior dos seus clubes (a conferência soma os
        # dois quando isso fecha melhor com a tabela: 2001/02)
        # (1945/46: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo, 8 + 10 = 18 jogos)
        base = [k for k in jogos if k["fase"] in ("Primeira fase", "Fase regular") and
                ({k["m"], k["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (k["m"] in cs or k["v"] in cs))] \
            if fase.startswith(("Grupo d", "Grupo i")) else []
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": not js})
        jogos += js
    # os dois placares da tabela de confrontos estão do ponto de vista do time 1 (MTK 2-6 Honvéd = 1-3 e 1-3): o 2º jogo, no
    # campo do time 2, é h2-h1 (HUN1-016); as datas da final, pelas fichas do artigo
    for pos, a, b, g1, g2, h1, h2 in mata_mata_wiki(W):
        fase = "Final" if pos == 1 else "Play-off de colocação"
        for m, v, gm, gv, k in ((a, b, g1, g2, 1), (b, a, h2, h1, 2)):
            jogos.append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase,
                          "grupo": None if pos == 1 else f"{pos}º lugar", "rodada": None,
                          "data": DATAS_FINAL.get(t, ("", ""))[k - 1] or None if pos == 1 else None, "hora": None,
                          "fonte": "Wikipédia (confrontos)", "fonte_id": None, "especial": None, "pen": None,
                          "obs": f"{'final' if pos == 1 else f'disputa do {pos}º lugar'}, {k}º jogo"})
    if t in FINAL_GRUPOS:
        # 1993: semifinais (1º de um grupo x 2º do outro) e final em jogo único, pelas fichas da Wikipédia (seção
        # "Championship play-offs"); empate, pênaltis. Data e hora do ogol depois, pelo par e pelo placar
        txt = W["texto"]
        i = txt.find("==Championship play-offs==")
        sec = txt[i:txt.find("\n==Season statistics", i)] if i >= 0 else ""
        decisoes = {"Semifinal": [], "Final": []}
        for sub in re.split(r"\n===\s*", sec)[1:]:
            fase = "Final" if sub.lower().startswith("final") else "Semifinal"
            for fb in re.findall(r"\{\{\s*football box(.*?)\n\}\}", sub, flags=re.S | re.I):
                campo = dict((k.strip(), v.strip()) for k, v in re.findall(r"\n\s*\|\s*([a-z0-9_]+)\s*=([^\n]*)", fb))
                a_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", campo.get("team1", ""))
                b_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", campo.get("team2", ""))
                pl = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("score", ""))
                if not (a_ and b_ and pl):
                    raise SystemExit(f"{t}: ficha da fase final sem times ou placar: {campo}")
                a, b = W["ident"](a_.group(1), a_.group(2) or a_.group(1)), W["ident"](b_.group(1), b_.group(2) or b_.group(1))
                gm, gv = int(pl.group(1)), int(pl.group(2))
                pk = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("penaltyscore", ""))
                pen = (int(pk.group(1)), int(pk.group(2))) if pk else None
                if gm == gv and not pen:
                    raise SystemExit(f"{t}: jogo da fase final empatado sem pênaltis: {a} x {b}")
                venc = (a if gm > gv else b) if gm != gv else (a if pen[0] > pen[1] else b)
                data = None
                try:
                    data = datetime.strptime(re.sub(r"\{\{.*?\}\}", "", campo.get("date", "")).strip(), "%d %B %Y").date().isoformat()
                except ValueError:
                    pass
                obs = "jogo único" + ("; prorrogação" if campo.get("aet", "").lower() == "yes" else "")
                jogos.append({"m": a, "v": b, "nm": a_.group(2) or a_.group(1), "nv": b_.group(2) or b_.group(1), "gm": gm, "gv": gv,
                              "fase": fase, "grupo": None, "rodada": None, "data": data, "hora": None,
                              "fonte": "Wikipédia (fichas)", "fonte_id": None, "especial": None, "pen": pen,
                              "pen_venc": venc if pen else None, "obs": obs})
                decisoes[fase].append((venc, b if venc == a else a))
        if len(decisoes["Final"]) != 1 or len(decisoes["Semifinal"]) != 2:
            raise SystemExit(f"{t}: fase final sem as duas semifinais e a final: {decisoes}")
        campeao, vice = decisoes["Final"][0]
        semi = [p for _, p in decisoes["Semifinal"]]
        pos_tb = {x_["clube"]: x_ for e in etapas for x_ in e["tb"]["ativos"]}

        def chave(c):
            x_ = pos_tb[c]
            return (x_["posicao"], -pub_wiki(x_, pts)[6], -(pub_wiki(x_, pts)[4] - pub_wiki(x_, pts)[5]))
        topo = [campeao, vice] + sorted(semi, key=chave)
        ordem = topo + sorted((c for c in pos_tb if c not in topo), key=chave)
        fonte_ordem = ("Wikipédia (o campeão e o vice pela final, os eliminados nas semifinais em 3º e 4º; os outros pela "
                       "posição no grupo, depois pontos e saldo)")
        formato = (f"dois grupos (turno e returno); semifinais entre os dois primeiros de cada grupo e final, em jogo único "
                   "(empate, pênaltis); os números da classificação são os dos grupos")
        return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
                "numeros": None, "ogol": False}
    final = next((tb for tb in W["tbs"] if re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))), None)
    if final:
        ordem = [x["clube"] for x in final["ativos"] or final["times"]]
        fonte_ordem = "Wikipédia (classificação final, depois dos confrontos de colocação)"
    else:
        ordem = [x["clube"] for nome in ("Grupo do título", "Segunda fase", "Grupo intermediário", "Grupo de rebaixamento")
                 for e in etapas if e["fase"] == nome for x in e["tb"]["ativos"]]
        # (os eliminados na 1ª fase, de grupos diferentes: pela posição no grupo, depois pontos e saldo; 1952)
        resto_ = sorted((x for e in etapas for x in e["tb"]["ativos"] if x["clube"] not in ordem),
                        key=lambda x: (x["posicao"], -pub_wiki(x, pts)[6], -(pub_wiki(x, pts)[4] - pub_wiki(x, pts)[5])))
        ordem = list(dict.fromkeys(ordem + [x["clube"] for x in resto_]))
        fonte_ordem = "Wikipédia (grupo do título, depois o de rebaixamento)"
    formato = "fase regular; depois, o grupo do título e o de rebaixamento em turno e returno"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


# clube que desistiu no meio da temporada, com os resultados anulados (fora das tabelas; o ogol não tem os jogos):
# temporada -> (clube, motivo e fonte)
ANULADOS_OGOL: dict[str, tuple[str, str]] = {}
# clube excluído no meio da temporada, com os jogos depois de uma rodada anulados: temporada -> (clube, última rodada que
# vale, motivo e fonte). Os jogos dele depois dela ficam sem placar (n/p) e os que só a matriz tem não entram
EXCLUIDO_APOS: dict[str, tuple[str, int, str]] = {}
RETIRADO_WO: dict[str, str] = {}
# nota da matriz que diz que o resultado não saiu de campo (não jogado, interrompido, W.O.)
FORA_DE_CAMPO = re.compile(r"(?i)rated with|awarded|walk ?over|forfeit|technical|not (?:to )?conduct|interrupted|abandon|expell?ed|"
                           r"fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive|show)|would not travel|refused|give up|gave up|went off the field|determined to be the winner|"
                           r"left the pitch|withdr|lost by both|to both teams")


# Item 4 do parecer da revisão de 26/12/2026 (fora_de_campo.py): o jogo cuja nota (da matriz da Wikipédia ou da RSSSF) diz
# que o resultado foi dado fora de campo ("Match awarded.", "walkover", "rated 0–3 for the opponents", "awarded to X") e
# que ficava sem a marca "awd" (o caminho em que a matriz é a base dos jogos, ou em que o ogol leva a nota da matriz, não
# passava pelo FORA_DE_CAMPO). Fica "awd", com o placar que já está (o da matriz, que as tabelas contam), e o texto padrão
# "W.O.: vitória dada ao X (nota da matriz da Wikipédia); em campo 1-1" antes da nota. id da partida -> por que a nota
# do jogo não é W.O. dele (fica como está)
WO_NAO_E: dict[str, str] = {}
_NOTA_WO = re.compile(r"(nota da matriz da Wikipédia|nota da RSSSF|RSSSF): (.*?)(?=; (?:nota da |RSSSF: |data |W\.O\.|jogo )|$)")


def wo_pela_nota(obs: str | None, j: dict) -> str | None:
    """A observação nova (com o "W.O.: vitória dada ao ..." na frente) do jogo sem marca cuja nota é de W.O.; None se a
    nota não é de W.O. (fora_de_campo.ler) ou se o placar não tem vencedor."""
    if j["gm"] is None or j["gm"] == j["gv"]:
        return None
    for m_ in _NOTA_WO.finditer(obs or ""):
        r = fora_de_campo.ler(m_.group(2))
        if not r or r["tipo"] != "awd":
            continue
        campo = r["placar_campo"]
        if not campo and r["placar_oficial"] and r["placar_oficial"] != (j["gm"], j["gv"]) and                 re.search(r"(?i)score of|by the result|abandon", m_.group(2)):
            campo = r["placar_oficial"]   # ("abandoned ... with a score of 0–1": o placar de campo)
        fonte = "nota da matriz da Wikipédia" if m_.group(1).endswith("Wikipédia") else "nota da RSSSF"
        venc = j["m"] if j["gm"] > j["gv"] else j["v"]
        return "; ".join([fora_de_campo.observacao({**r, "placar_campo": campo}, fonte, clubes.exibicao(venc)), obs])
    return None

WO_NOTA: Counter = Counter()   # (a conta por temporada, para o relatório)


# D-247 (Guilherme, 26/12/2026): a D-02 (ordem pela fase alcançada) com grupos de tamanhos diferentes: entre os que pararam
# na mesma fase de grupos, a ordem é pontos por jogo, depois saldo por jogo e gols pró por jogo (ordem.ordenar_d247); até
# 26/12 era a posição no grupo e os pontos crus. temporada -> a fase de grupos
D247: dict[str, str] = {"1931": "Primeira fase", "1948": "Primeira fase", "1952": "Primeira fase"}


def ordem_d247(t: str, ordem_: list[str], numeros: dict, jogos: list[dict], oc: list[str]) -> list[str]:
    """Reordena, nos lugares que eles já ocupam, os clubes que só jogaram a fase D247[t] (os eliminados nela)."""
    fases_de = defaultdict(set)
    for j in jogos:
        for c in (j["m"], j["v"]):
            fases_de[c].add(j["fase"])
    bloco = [c for c in ordem_ if fases_de.get(c) == {D247[t]} and c in numeros]
    linhas = [{"clube": c, "jogos": numeros[c][0], "pontos": numeros[c][6], "gols_pro": numeros[c][4],
               "gols_contra": numeros[c][5]} for c in bloco]
    novo = iter(x["clube"] for x in ordem_comum.ordenar_d247(linhas))
    res = [next(novo) if c in set(bloco) else c for c in ordem_]
    if res != ordem_:
        oc.append(f"D-247: os {len(bloco)} eliminados na {D247[t].lower()} (grupos de tamanhos diferentes) na ordem dos pontos "
                  f"por jogo, do saldo por jogo e dos gols pró por jogo")
    return res

def wo_pendente(v: dict, fase: str, grupo) -> dict:
    """Jogo da matriz com a célula "–" e a nota de resultado dado fora de campo: sem placar até resolver_wo."""
    return {"m": v["m"], "v": v["v"], "nm": v["nm"], "nv": v["nv"], "gm": None, "gv": None, "fase": fase, "grupo": grupo,
            "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None, "especial": "awd",
            "pen": None, "campo": None, "obs": f"nota da matriz da Wikipédia: {v['nota']}", "wo_incerto": True}


def resolver_wo(e: dict, pts, ocorr: list[str]) -> None:
    """O vencedor dos W.O. sem placar da matriz, pelas tabelas publicadas (a da Wikipédia e a da RSSSF, quando casou):
    o clube que ainda precisa de uma vitória contra o que ainda precisa de uma derrota. Fica o 3-0 (ou 0-3) sem os gols,
    como os outros W.O.; os que não dá para decidir ficam sem placar (n/p)."""
    pend = [j for j in e["jogos"] if j.get("wo_incerto")]
    if not pend:
        return
    pub = {x["clube"]: pub_wiki(x, pts) for x in e["tb"]["ativos"]}
    base = e["base"] if e.get("base") else []
    mudou = True
    while mudou and pend:
        mudou = False
        calc = calcular([j for j in base + e["jogos"] if not j.get("wo_incerto")], pts)
        falta_v = {c: pub[c][1] - calc[c][1] for c in pub}
        # (o clube retirado, fora da tabela, perde todos)
        falta_d = defaultdict(lambda: 99, {c: pub[c][3] - calc[c][3] for c in pub})
        for j in list(pend):
            a, b = j["m"], j["v"]
            ga = falta_v.get(a, 0) > 0 and falta_d[b] > 0
            gb = falta_v.get(b, 0) > 0 and falta_d[a] > 0
            dois = not ga and not gb and a in pub and b in pub and falta_d[a] > 0 and falta_d[b] > 0
            if ga == gb and not dois:
                continue
            if dois:
                j.update(gm=None, gv=None, dois=True)
                j["obs"] += "; derrota para os dois (pelas tabelas da Wikipédia e da RSSSF)"
            else:
                venc = a if ga else b
                j["gm"], j["gv"] = (3, 0) if ga else (0, 3)
                j["campo"] = (0, 0)
                j["obs"] += (f"; W.O.: vitória dada ao {venc}, pelas tabelas da Wikipédia e da RSSSF (sem os gols; o 3-0 é o "
                             f"placar do pacote para o W.O.)")
            j.pop("wo_incerto")
            pend.remove(j)
            mudou = True
            break
    for j in pend:
        j.pop("wo_incerto")
        j["especial"] = "n/p"
        j["obs"] += "; o vencedor não sai das tabelas: fica sem placar"
    n_ok = sum(1 for j in e["jogos"] if j["fonte"] == "Wikipédia (matriz)" and "W.O.: vitória dada" in (j["obs"] or ""))
    ocorr.append(f"{n_ok + len(pend)} W.O. sem placar na matriz da Wikipédia (\"–\", com a nota de resultado dado fora "
                 f"de campo): {n_ok} com o vencedor pelas tabelas" + (f", {len(pend)} sem decidir (n/p)" if pend else ""))


def marca_matriz(j: dict, w: dict) -> None:
    """Jogo que entra pela matriz da Wikipédia: a nota dela na observação; W.O. ("+:-", sem os gols nas tabelas) e
    resultado dado fora de campo (pela nota) com a marca "awd"."""
    if w.get("nota"):
        j["obs"] = "; ".join(x for x in (j["obs"], f"nota da matriz da Wikipédia: {w['nota']}") if x)
    if w.get("wo"):
        j["especial"], j["campo"] = "awd", (0, 0)
        venc = j["m"] if j["gm"] > j["gv"] else j["v"]
        j["obs"] += f"; W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+/-\" na matriz; o 3-0 é o placar do pacote)"
    elif w.get("nota") and FORA_DE_CAMPO.search(w["nota"]):
        j["especial"] = "awd"


def caiu_marca(x: dict) -> bool:
    """A marca de rebaixado na tabela da Wikipédia: "R", "REL" ou junto com outra ("R,X" = caiu e desistiu: 2017/18)."""
    return bool({s.strip() for s in (x["status"] or "").split(",")} & {"R", "REL"}) or x["resultado"] in ("R", "REL")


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
    if t in EXCLUIDO_APOS:
        ex_c, ex_r, ex_m = EXCLUIDO_APOS[t]
        ex_js = [j for j in jogos if ex_c in (j["m"], j["v"]) and (j["rodada"] or 99) > ex_r and j["gm"] is not None]
        for j in ex_js:
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {ex_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        ocorr.append(f"{len(ex_js)} jogos do {ex_c} depois da {ex_r}ª rodada anulados (n/p, sem placar; o de campo na "
                     f"observação): {ex_m}")
    if t in ANULADOS_OGOL:
        an_c, an_m = ANULADOS_OGOL[t]
        an_js = [j for j in jogos if an_c in (j["m"], j["v"]) and {j["m"], j["v"]} - {an_c} <= liga]
        for j in an_js:
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {an_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        liga = liga | {an_c}
        ocorr.append(f"{len(an_js)} jogos do {an_c} anulados (n/p, sem placar; o de campo na observação): {an_m}" if an_js else
                     f"{an_c}: {an_m}; o ogol não tem os jogos dele, e ele fica no fim da classificação, sem números")
    fora = [j for j in jogos if not {j["m"], j["v"]} <= liga]
    if fora:
        ocorr.append(f"{len(fora)} jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou "
                     f"play-off com a 2ª divisão), fora do pacote; ex.: {fora[0]['m']} x {fora[0]['v']} ({fora[0]['data']})")
    jogos = [j for j in jogos if j not in fora]
    if t in EXCLUI_CLUBE:
        c, motivo = EXCLUI_CLUBE[t]
        ocorr.append(f"{c}: {motivo}; os {sum(1 for j in jogos if c in (j['m'], j['v']))} jogos dele ficam no pacote")
    fixos = [j for j in jogos if j.get("fase_fixa")]   # desempates, fora da fase regular e dos grupos
    if fixos and t in PLAYOFF_EUROPA:   # o play-off pela vaga na Liga Europa (2019/20): fora do campeonato
        ocorr.append(f"{len(fixos)} jogos do play-off pela vaga europeia (entre o play-off e o play-out, depois da liga), fora "
                     f"do pacote: " + "; ".join(f"{j['m']} x {j['v']} ({j['data']})" for j in fixos))
        jogos = [j for j in jogos if j not in fixos]
        fixos = []
    for j in fixos:
        j["fase"] = j["fase_fixa"]
    base_js = [j for j in jogos if not j.get("fase_fixa")]
    grupos_tb = [tb for tb in tbs if tb is not maior and {x["clube"] for x in tb["ativos"]} < liga]
    if not grupos_tb:
        e = {"fase": "Liga", "grupo": None, "tb": maior, "rs": None, "jogos": base_js, "base": [], "sem_jogos": False}
        formato = "pontos corridos (turno e returno)"
        if fixos:
            formato += "; desempate em jogo extra"
        return {"etapas": [e], "jogos": jogos, "ordem": None, "formato": formato,
                "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": True}
    if t in REGULAR_PELA_RODADA:   # (36 rodadas, cada par duas vezes em cada casa: a fase regular é a das rodadas do ogol)
        regular = [j for j in base_js if j["rodada"]]
        resto = [j for j in base_js if not j["rodada"]]
    else:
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
        # (2009/10: os grupos finais levam só os jogos da fase regular entre os clubes do mesmo grupo)
        base = [j for j in regular if ({j["m"], j["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (j["m"] in cs or j["v"] in cs))]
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
    elif len(grupos_tb) == 2:   # 2006/07 e desde 2015/16: o grupo do título e o de rebaixamento
        turno = "turno e returno" if len(grupos_tb[0]["ativos"]) <= 6 else "turno único"
        formato = (f"fase regular em turno e returno; depois, o grupo do título ({len(grupos_tb[0]['ativos'])} clubes) e o "
                   f"de rebaixamento ({len(grupos_tb[1]['ativos'])} clubes) em {turno}, "
                   + ("com a metade dos pontos da fase regular (arredondada para baixo)" if t in METADE else
                      "com os pontos da fase regular"))
    elif t in METADE:   # 2025/26: o grupo dos 4 primeiros, em turno único, com a metade dos pontos (para baixo)
        formato = ("fase regular de 36 rodadas (quatro turnos); depois, o grupo dos 4 primeiros em turno único, cada um com "
                   "a metade dos pontos da fase regular (arredondada para baixo, em ajuste_pontos), pelo título")
    else:
        formato = "fase regular em turno e returno; depois, um grupo final em turno e returno"
    if fixos:
        formato += "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


def resolver_mesmo_dia(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """Clube com 2 jogos no mesmo dia no ogol (a data de um jogo adiado copiada de outro): o jogo cuja data na rodada da
    RSSSF (o mesmo par e o mesmo placar) é outra e desfaz o choque fica com a data da RSSSF."""
    def tem_choque(j, d):
        return any(k is not j and k["data"] == d and {k["m"], k["v"]} & {j["m"], j["v"]} for k in jogos)
    cs = {c for j in jogos for c in (j["m"], j["v"])}
    rs_par = defaultdict(list)   # (sem a data_rs pelo placar, a do mesmo par, quando o par tem um jogo só na RSSSF)
    for r in rodadas_rsssf(t):
        a_, b_ = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a_) == 1 and len(b_) == 1 and r["data"]:
            rs_par[(next(iter(a_)), next(iter(b_)))].append(r)
    for j in sorted(jogos, key=lambda j: (j["data"] or "", j["m"])):
        d_rs = j.get("data_rs") or (rs_par[(j["m"], j["v"])][0]["data"] if len(rs_par.get((j["m"], j["v"]), [])) == 1
                                    else None)
        if not j["data"] or not d_rs or d_rs == j["data"] or not tem_choque(j, j["data"]) or tem_choque(j, d_rs):
            continue
        ocorr.append(f"{j['m']} x {j['v']} ({j['gm']}-{j['gv']}): fica {d_rs}, a data da RSSSF; o ogol dá {j['data']}, o dia de "
                     f"outro jogo de um dos dois clubes")
        j["obs"] = "; ".join(x for x in (j["obs"], f"data da RSSSF; o ogol dá {j['data']}, o dia de outro jogo de um dos dois "
                                                   f"clubes") if x)
        j["data"], j["hora"] = d_rs, None
        j.pop("data_rs", None)


# ------------------------------------------------------------------ desempates e temporadas especiais
LINK_W = r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]"


def fichas_wiki(W: dict) -> list[dict]:
    """As fichas ("football box") do artigo: times, placar, data, estádio e os autores dos gols ({{goal|13}})."""
    res = []
    for fb in re.findall(r"(?is)\{\{\s*football box(.*?)\n\}\}", W["texto"]):
        campo = dict((k.strip().lower(), v.strip()) for k, v in re.findall(r"\n\s*\|\s*([A-Za-z0-9_]+)\s*=([^\n]*)", fb))
        a_, b_ = re.search(LINK_W, campo.get("team1", "")), re.search(LINK_W, campo.get("team2", ""))
        pl = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("score", ""))
        gm, gv = (int(pl.group(1)), int(pl.group(2))) if pl else (_num(campo.get("score1")), _num(campo.get("score2")))
        if not (a_ and b_) or gm is None or gv is None:
            continue
        try:
            data = datetime.strptime(re.sub(r"\{\{.*?\}\}", "", campo.get("date", "")).strip(), "%d %B %Y").date().isoformat()
        except ValueError:
            data = None

        def gols(txt):
            out = []
            for pedaco in re.split(r"<br\s*/?>", txt or ""):
                nome = re.search(LINK_W, pedaco)
                nome = (nome.group(2) or nome.group(1)) if nome else re.sub(r"\{\{.*?\}\}", "", pedaco).strip()
                for g in re.findall(r"\{\{\s*goal\s*((?:\|[^{}]*)?)\}\}", pedaco, flags=re.I):
                    mins = [x for x in g.strip("|").split("|") if x.strip()] or [""]
                    for mi in mins:
                        mm = re.match(r"\s*(\d+)(?:\+(\d+))?", mi)
                        out.append((re.sub(r"\s*\(.*?\)\s*$", "", nome).strip(), int(mm.group(1)) if mm else None,
                                    int(mm.group(2)) if mm and mm.group(2) else None,
                                    "penalti" if "pen" in mi.lower() else "contra" if "o.g" in mi.lower() else "normal"))
            return out
        res.append({"m": W["ident"](a_.group(1), a_.group(2) or a_.group(1)),
                    "v": W["ident"](b_.group(1), b_.group(2) or b_.group(1)), "gm": gm, "gv": gv, "data": data,
                    "estadio": re.sub(r"\[\[([^\]|]+\|)?([^\]]*)\]\]", r"\2", campo.get("stadium", "")).strip() or None,
                    "autores": (gols(campo.get("goals1")), gols(campo.get("goals2")))})
    return res


def onelegs_wiki(W: dict) -> list[tuple]:
    """{{OneLegResult|[[A]]||3–0|[[B]]}} (1929 e os desempates de 1964 e 1974): (a, b, gols, gols, posição no texto)."""
    res = []
    for m in re.finditer(r"\{\{\s*OneLegResult\s*\|(.*?)\|\|\s*(\d+)\s*[–-]\s*(\d+)\s*\|(.*?)\}\}", W["texto"]):
        a_, b_ = re.search(LINK_W, m.group(1)), re.search(LINK_W, m.group(4))
        if a_ and b_:
            res.append((W["ident"](a_.group(1), a_.group(2) or a_.group(1)),
                        W["ident"](b_.group(1), b_.group(2) or b_.group(1)), int(m.group(2)), int(m.group(3)), m.start()))
    return res


def _jogo(m, v, gm, gv, fase, data, fonte, obs, grupo=None, autores=None) -> dict:
    return {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase, "grupo": grupo, "rodada": None,
            "data": data, "hora": None, "fonte": fonte, "fonte_id": None, "especial": None, "pen": None, "campo": None,
            "obs": obs, "autores_rs": autores, "autores_fonte": "Wikipédia (ficha)" if autores else None}


def desempates(t: str, W: dict, cs: set, tb: list[dict], pts, ocorr: list[str]) -> list[dict]:
    """As decisões depois da tabela entre clubes da 1ª divisão, pela página da temporada da RSSSF (com a data dela; a ficha
    da Wikipédia, quando tem o mesmo jogo, dá a data que faltar e os autores): o desempate pelo título (1930, 1957, 1961,
    1965/66, 1999/00), pela queda (1937, 1977/78, 2002/03, 2005/06) e pela vaga na Intertoto (1999/00), na fase
    "Desempate"; a final entre os campeões dos grupos (1931, 1945, 1946, 1948), na fase "Final"; o Final Four de 2023/24
    e 2024/25 ("Semifinal", "Disputa do 3º lugar", "Final"). A barragem com a 2ª divisão fica fora (rsssf_alb)."""
    lista = desempates_rsssf(t)
    fichas = fichas_wiki(W)
    pos = {x["clube"]: x for x in tb}
    res = []
    for k, x in enumerate(lista):
        m_, v_ = nome_rs_curto(x["m"], cs, t), nome_rs_curto(x["v"], cs, t)
        if len(m_) != 1 or len(v_) != 1:
            raise SystemExit(f"{t}: decisão da RSSSF sem os clubes na tabela: {x['m']} x {x['v']} ({sorted(m_)}, {sorted(v_)})")
        m, v = m_.pop(), v_.pop()
        sec = x["secao"].lower()
        if "top-4" in sec:
            fase = "Semifinal" if "semi" in sec else "Disputa do 3º lugar" if "third" in sec else "Final"
            motivo = {"Semifinal": "semifinal do Final Four (jogo único em Tirana)",
                      "Disputa do 3º lugar": "disputa do 3º lugar do Final Four (jogo único em Tirana)",
                      "Final": "final do Final Four (jogo único em Tirana)"}[fase]
        elif "championship final" in sec:
            fase, motivo = "Final", "final entre os campeões dos grupos"
        elif "releg" in sec:
            fase, motivo = "Desempate", "desempate pela queda entre dois clubes da 1ª divisão (o perdedor caiu)"
        elif "intertoto" in sec:
            fase, motivo = "Desempate", "desempate pela vaga na Copa Intertoto"
        else:
            fase, motivo = "Desempate", "desempate pelo título"
        pa, pb = pos.get(m), pos.get(v)
        empate = ""
        if pa and pb and fase == "Desempate":
            pts_a, pts_b = pub_wiki(pa, pts)[6], pub_wiki(pb, pts)[6]
            empate = f"empatados com {pts_a} pontos" if pts_a == pts_b else ""
        nota = x["nota"] or ""
        obs = [motivo, empate]
        if x["mao"]:
            obs.append(f"{x['mao']}º jogo de dois")
        elif "replay" in sec:
            obs.append("jogo extra (o 1º jogo empatou)")
        pen = None
        mp = re.search(r"(\d+)-(\d+) pen", nota)
        if mp:
            pen = (int(mp.group(1)), int(mp.group(2)))
        if re.search(r"(?i)\baet\b", nota):
            obs.append("prorrogação")
        if fase == "Semifinal" and x["gm"] == x["gv"] and not mp and pa and pb:
            # (Final Four: o empate na semifinal leva o mais bem colocado na fase regular; RSSSF, alba2024.html: "Egnatia
            # qualified on better record regular season")
            melhor = m if pa["posicao"] < pb["posicao"] else v
            obs.append(f"empate: passou o {melhor}, pela melhor campanha na fase regular")
        if x["awd"]:
            obs.append(f"W.O. (RSSSF: \"{nota}\"; sem os gols)")
        elif nota and not mp and not re.fullmatch(r"(?i)aet", nota.strip()):
            obs.append(f"RSSSF: {nota}")
        data, autores, fonte = x["data"], None, "RSSSF"
        if x.get("gols_txt"):
            autores = rsssf_alb.autores(x["gols_txt"], x["gm"], x["gv"])
        fi = [f for f in fichas if {f["m"], f["v"]} == {m, v}]
        f_ = next((f for f in fi if (f["m"], f["v"], f["gm"], f["gv"]) == (m, v, x["gm"], x["gv"])), None)
        if f_:
            data = data or f_["data"]
            if not autores and [len(y) for y in f_["autores"]] == [x["gm"], x["gv"]] and (x["gm"] or x["gv"]):
                autores = f_["autores"]
                fonte_a = "Wikipédia (ficha)"
            fonte += " + Wikipédia (ficha)"
        elif fi and not x["awd"]:
            f0 = fi[0]
            ocorr.append(f"decisão {m} x {v}: a ficha da Wikipédia dá {f0['m']} {f0['gm']}-{f0['gv']} {f0['v']}; fica a RSSSF "
                         f"({x['gm']}-{x['gv']})")
        j = _jogo(m, v, x["gm"], x["gv"], fase, data, fonte, "; ".join(y for y in obs if y), autores=autores)
        if autores and not (f_ and autores is f_["autores"]):
            j["autores_fonte"] = "RSSSF"
        if pen:
            j["pen"] = pen
            j["pen_venc"] = m if pen[0] > pen[1] else v
        if x["awd"]:
            j["especial"] = "awd"
        res.append(j)
    if res:
        ocorr.append(f"{len(res)} jogo(s) depois da tabela (fora dos números da liga): "
                     + "; ".join(f"{j['fase'].lower()} {j['m']} {j['gm']}-{j['gv']} {j['v']}" + (f" ({j['data']})" if j["data"] else "")
                                 for j in res))
    return res


def ordem_decisoes(t: str, jogos: list[dict], ordem: list[str], pts, etapas: list[dict], ocorr: list[str]) -> list[str]:
    """A classificação com as decisões depois da tabela: a final entre os campeões dos grupos (o campeão pela soma dos
    placares; os outros pela posição no grupo, depois pontos e saldo), o Final Four (o campeão e o vice pela final, o 3º e o
    4º pela disputa do 3º lugar, os outros pela fase regular) e o desempate pelo título (o vencedor do último jogo à frente
    do outro)."""
    finais = [j for j in jogos if j["fase"] == "Final" and j["gm"] is not None]
    if finais:
        par = {c for j in finais for c in (j["m"], j["v"])}
        if len(par) != 2:
            raise SystemExit(f"{t}: final com mais de dois clubes: {sorted(par)}")
        a, b = sorted(par)
        ga = sum(j["gm"] if j["m"] == a else j["gv"] for j in finais)
        gb = sum(j["gv"] if j["m"] == a else j["gm"] for j in finais)
        u = finais[-1]
        if ga == gb and not u.get("pen_venc"):
            raise SystemExit(f"{t}: final empatada na soma sem decisão: {a} {ga}-{gb} {b}")
        camp = (a if ga > gb else b) if ga != gb else u["pen_venc"]
        vice = b if camp == a else a
        terc = [j for j in jogos if j["fase"] == "Disputa do 3º lugar" and j["gm"] is not None]
        topo = [camp, vice]
        if terc:
            j3 = terc[-1]
            v3 = (j3["m"] if j3["gm"] > j3["gv"] else j3["v"]) if j3["gm"] != j3["gv"] else j3["pen_venc"]
            topo += [v3, j3["v"] if v3 == j3["m"] else j3["m"]]
            return topo + [c for c in ordem if c not in topo]
        if len(etapas) > 1:   # (os grupos: a posição no grupo, depois pontos e saldo)
            linhas = {x["clube"]: x for e in etapas for x in e["tb"]["ativos"]}

            def chave(c):
                x_ = linhas[c]
                q = pub_wiki(x_, pts)
                return (x_["posicao"], -q[6], -(q[4] - q[5]), -q[4])
            return topo + sorted((c for c in linhas if c not in topo), key=chave)
        return topo + [c for c in ordem if c not in topo]
    des = [j for j in jogos if j["fase"] == "Desempate" and "título" in (j["obs"] or "") and j["gm"] is not None]
    if des:
        u = des[-1]
        venc = (u["m"] if u["gm"] > u["gv"] else u["v"]) if u["gm"] != u["gv"] else u.get("pen_venc")
        perd = u["v"] if venc == u["m"] else u["m"]
        if venc and venc in ordem and perd in ordem and ordem.index(perd) < ordem.index(venc):
            i, k = ordem.index(perd), ordem.index(venc)
            ordem = list(ordem)
            ordem[i], ordem[k] = venc, perd
            ocorr.append(f"{venc} à frente do {perd} pelo desempate do título")
    return ordem


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """O artilheiro de cada temporada na página da RSSSF: "Topscorer: Riza Lushta (SK. Tirana)  25 goals." ou a lista
    ("Topscorers (number of penalties between brackets):", "24 (6) Dorian Bylykbashi (Partizani)": o 1º e os empatados
    com ele). Só 18 páginas trazem o artilheiro."""
    res = []
    for t in TEMPORADAS:
        pg = pagina_rsssf(t)
        if not pg:
            continue
        achou = False
        for m in re.finditer(r"(?im)^top ?scorers?\s*:\s*(.+?)\s*\(([^()]+)\)\s*(\d+)\s*goals?", pg[0]):
            jogador, clube_txt = m.group(1).strip(), m.group(2).strip()
            if re.search(r"(?i)\band\b|,", jogador):
                ocorr[t].append(f"artilheiro da RSSSF com mais de um nome, fora da lista: {m.group(0).strip()}")
                continue
            c = nome_rs_1(clube_txt, t)
            if c is None:
                ocorr[t].append(f"artilheiro com o clube sem cadastro na RSSSF: {jogador} ({clube_txt})")
            res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(jogador, jogador),
                        "clube": clubes.exibicao(c) if c else None, "gols": int(m.group(3)), "fonte": f"RSSSF ({pg[1]})"})
            achou = True
            break
        if achou:
            continue
        ml = re.search(r"(?im)^top ?scorers?\b[^\n]*:[ \t]*\n((?:[ \t]*\d+[^\n]*\n)+)", pg[0])
        topo = None
        for l in (ml.group(1).split("\n") if ml else []):
            mm = re.match(r"^\s*(\d+)\s*(?:\(\d+\))?\s+(\S.*?)\s+\((.+)\)\s*(?:\[.*\])?\s*$", l)
            if not mm:
                continue
            g = int(mm.group(1))
            if topo is not None and g < topo:
                break
            topo = g
            clube_txt = re.sub(r"\s*\(.*$", "", mm.group(3)).strip()   # ("Vllaznia (moved to Panionios Nea Smirni)")
            c = nome_rs_1(clube_txt, t)
            if c is None:
                ocorr[t].append(f"artilheiro com o clube sem cadastro na RSSSF: {mm.group(2)} ({clube_txt})")
            res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(mm.group(2), mm.group(2)),
                        "clube": clubes.exibicao(c) if c else None, "gols": g, "fonte": f"RSSSF ({pg[1]})"})
    return res


# o formato das temporadas com fases (RSSSF e Wikipédia de cada temporada)
FORMATO: dict[str, str] = {
    "1930": "6 clubes em turno e returno; o Tirana e o Skënderbeu empataram em pontos, e o desempate em dois jogos foi dado "
            "ao Tirana por W.O. (o Skënderbeu não compareceu)",
    "1931": "dois grupos (de 3 e de 4 clubes, turno e returno) e a final em dois jogos entre os campeões dos grupos",
    "1945": "dois grupos de 6 clubes (turno e returno) e a final em dois jogos entre os campeões dos grupos",
    "1946": "dois grupos de 6 clubes (turno e returno) e a final em dois jogos entre os campeões dos grupos",
    "1948": "dois grupos (de 6 e de 8 clubes, turno e returno; três jogos do Dinamo Korça foram adiados e não remarcados) "
            "e a final em jogo único entre os campeões dos grupos",
    "1950": "1ª fase em turno único (12 clubes); depois, o grupo do título e o de rebaixamento (6 clubes cada, turno único), "
            "com os pontos acumulados; a tabela publicada é a final, acumulada",
    "1952": "três grupos de 7 clubes em turno e returno (os 2 primeiros de cada foram ao grupo final; os 4 últimos caíram) e "
            "o grupo final de 6 em turno e returno, sem os pontos da 1ª fase (os números da classificação somam as duas "
            "fases)",
    "1996/97": "1ª fase em turno único (18 clubes), interrompida na metade pela crise civil de 1997; depois, três grupos de 6 "
               "montados pela posição na 1ª fase, em turno único e em sede única (o grupo 1 decidiu o título, o 3 o "
               "rebaixamento), com os pontos acumulados; o Shqiponja desistiu antes da 2ª fase",
    "2023/24": "fase regular de 36 rodadas (10 clubes, quatro turnos); depois, o Final Four em Tirana (semifinais, disputa do "
               "3º lugar e final, em jogo único; o empate na semifinal leva o mais bem colocado na fase regular)",
    "2024/25": "fase regular de 36 rodadas (10 clubes, quatro turnos); depois, o Final Four em Tirana (semifinais, disputa do "
               "3º lugar e final, em jogo único; o empate na semifinal leva o mais bem colocado na fase regular)",
}
TURNOS = {1: "turno único", 2: "turno e returno", 3: "três turnos", 4: "quatro turnos"}


def formato_edicao(t: str, est: dict, etapas: list[dict], jogos: list[dict], pts, era_ogol: bool) -> str:
    """O formato da edição: o de FORMATO, o do grupo final (1976/77, 1987/88, 1988/89, 2025/26) ou o da liga de uma
    fase (o número de clubes e de turnos pela tabela); depois, as datas e os desempates."""
    if t in FORMATO:
        txt = FORMATO[t]
    elif t in METADE:
        txt = est["formato"]
    elif len(etapas) > 1:
        e1 = etapas[0]
        g = [e for e in etapas if e["fase"].startswith("Grupo")]
        txt = (f"1ª fase em turno e returno ({len(e1['tb']['ativos'])} clubes); depois, "
               + " e ".join(f"o {e['fase'].lower().replace('grupo do ', 'grupo do ').replace('grupo de ', 'grupo de ')} "
                            f"({len(e['tb']['ativos'])} clubes)" for e in g)
               + " em turno e returno, com os pontos acumulados")
    else:
        tb = etapas[0]["tb"]["ativos"] if etapas else []
        n = len(tb)
        jj = max((pub_wiki(x, pts)[0] for x in tb), default=0)
        turnos = TURNOS.get(round(jj / (n - 1)) if n > 1 else 0, f"{jj} jogos por clube")
        txt = f"pontos corridos ({n} clubes, {turnos})"
    liga_ = [j for j in jogos if not j["fase"].startswith(("Desempate", "Final", "Semifinal", "Disputa"))]
    n_d, n_r = sum(1 for j in liga_ if j["data"]), sum(1 for j in liga_ if j["rodada"])
    if not n_d:
        txt += "; sem datas (a rodada das rodadas da RSSSF)" if n_r else "; sem datas (só a matriz de resultados)"
    elif not era_ogol:
        txt += ("; a data e a rodada das rodadas da RSSSF" if n_d >= 0.9 * len(liga_) else
                f"; a rodada das rodadas da RSSSF (a data só em {n_d} dos {len(liga_)} jogos)")
    des = [j for j in jogos if j["fase"] == "Desempate"]
    if des and t not in FORMATO:
        txt += "; desempate depois da tabela (" + ", ".join(dict.fromkeys(
            "pelo título" if "título" in (j["obs"] or "") else "pela queda" if "queda" in (j["obs"] or "")
            else "pela vaga na Intertoto" for j in des)) + ")"
    return txt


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

    wikis = {t: ler_wiki(t) for t in LIGA}
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if t in OGOL_COM_JOGOS and (DADOS / "ogol" / f"alb1_{t.replace('/', '-')}.json").exists()}
    ogol = {t: js for t, js in ogol.items() if js}
    # os desempates depois da tabela que o ogol tem (fase que não é rodada nem grupo final): saem do calendário e entram
    # pela RSSSF (desempates), com a data e o código do ogol
    ogol_desempates = defaultdict(list)
    for t, js in ogol.items():
        for j in list(js):
            if not re.match(r"^(R\d+|POff|POut|C|)$", j["ogol"]["fase"] or ""):   # ("": os grupos de 2026; "C": 1955, 1974)
                js.remove(j)
                ogol_desempates[t].append(j)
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
    if PROXIMA in ogol:
        clubes_de[PROXIMA] = {c for j in ogol[PROXIMA] for c in (j["m"], j["v"])}
    for t, lista in EXTRAS_OGOL.items():
        for d, m, v, gm, gv, fase, obs, fonte in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": None, "regular": False,
                            "fase_fixa": fase})

    mapa_espn = votar_espn(ogol, espn)

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in OGOL_CLUBE_ERRADO.items() if t_ == t)
        ocorr[t].extend(OGOL_AVISOS.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        TEMPORADA_ATUAL[0] = t
        if t in MATRIZ_COM_DATAS_OGOL:
            # fases que o ogol não separa (a rodada recomeça em "R1" na 2ª fase): base na matriz da Wikipédia, que separa as
            # fases; data e hora do ogol, pelo par e pelo placar (um jogo só)
            est = liga_wiki_fases(t, W, pts, ocorr[t])
            usados_og: set = set()
            for j in est["jogos"]:
                cand = [o for o in ogol.get(t, []) if (o["m"], o["v"], o["gm"], o["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])
                        and id(o) not in usados_og]
                if len(cand) == 1:
                    usados_og.add(id(cand[0]))
                    j["data"], j["hora"] = cand[0]["data"], cand[0]["hora"]
                    j["fonte"], j["fonte_id"] = "Wikipédia (matriz) + ogol", cand[0]["fonte_id"]
            sem_d = [j for j in est["jogos"] if not j["data"]]
            if sem_d:
                ocorr[t].append(f"{len(sem_d)} jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data "
                                f"(ex.: {sem_d[0]['m']} x {sem_d[0]['v']} {sem_d[0]['gm']}-{sem_d[0]['gv']})")
        elif t in ogol:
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
            est = (liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(
                t, W, pts, ocorr[t])
        if t in FASE_NACIONAL:   # depois da liga de Budapeste: os jogos da fase nacional, fora da tabela
            est["jogos"] = list(est["jogos"])   # a lista da liga (a da conferência) fica sem eles
            for fase, m, v, gm, gv, obs in FASE_NACIONAL[t]:
                est["jogos"].append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase, "grupo": None,
                                     "rodada": None, "data": None, "hora": None, "fonte": "RSSSF", "fonte_id": None,
                                     "especial": None, "pen": None,
                                     "obs": "; ".join(x for x in (obs, "sem data; mando não informado (a ordem é a da "
                                                                       "RSSSF)") if x)})
            # a classificação é só a da liga de Budapeste: os clubes do interior jogaram só a fase nacional, uma fase à parte
            # (D-72, HUN1-013)
            est["formato"] += ("; depois, a fase nacional contra os campeões do interior (RSSSF), uma fase à parte, fora "
                               "dos números da liga")
            est["fonte_ordem"] = "Wikipédia (ordem oficial da liga de Budapeste)"
        if est["etapas"]:   # as decisões depois da tabela (finais, desempates, Final Four)
            e_l = est["etapas"][0]
            des = desempates(t, W, {x["clube"] for e in est["etapas"] for x in e["tb"]["ativos"]}, e_l["tb"]["ativos"],
                             pts, ocorr[t])
            for j in des:   # a data e o código do ogol, pelo par e pelo placar
                og_ = [o for o in ogol_desempates.get(t, []) if {o["m"], o["v"]} == {j["m"], j["v"]}
                       and sorted((o["gm"], o["gv"])) == sorted((j["gm"], j["gv"]))]
                if len(og_) >= 1:
                    o = og_[0]
                    ogol_desempates[t].remove(o)
                    if (o["m"], o["gm"]) != (j["m"], j["gm"]) and o["m"] == j["v"]:
                        j["m"], j["v"], j["gm"], j["gv"] = j["v"], j["m"], j["gv"], j["gm"]
                        j["nm"], j["nv"] = j["nv"], j["nm"]
                        if j.get("pen"):
                            j["pen"] = (j["pen"][1], j["pen"][0])
                        if j.get("autores_rs"):
                            j["autores_rs"] = (j["autores_rs"][1], j["autores_rs"][0])
                    if j["data"] and o["data"] and j["data"] != o["data"]:
                        ocorr[t].append(f"desempate {j['m']} x {j['v']}: data {o['data']} do ogol (a RSSSF dá {j['data']})")
                    j["data"], j["hora"], j["fonte_id"] = o["data"] or j["data"], o["hora"], o["fonte_id"]
                    j["fonte"] += " + ogol"
            for o in ogol_desempates.get(t, []):
                ocorr[t].append(f"jogo do ogol fora da liga, sem par nos desempates da RSSSF (fora do pacote): {o['m']} "
                                f"{o['gm']}-{o['gv']} {o['v']} ({o['data']}, fase \"{o['ogol']['fase']}\")")
            if des:
                est["jogos"] = list(est["jogos"]) + des
                est["formato"] += "; desempate em jogo extra depois da tabela"
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        if era_ogol:
            resolver_mesmo_dia(t, jogos, ocorr[t])
        unica = len(etapas) == 1
        # tabela da RSSSF (a página da temporada) para conferir a da Wikipédia, casada pelo nome e, no que sobrar, pelos
        # números; nunca pela posição (CL4-037: em 2019/20 a posição trocava LASK e Red Bull Salzburg)
        # (cada fase com a tabela da RSSSF do mesmo tamanho que casa: os dois grupos; a fase regular, o play-off e o
        # play-out desde 2015/16)
        livres = tabelas_rsssf(t)   # a RSSSF tem a tabela de todas as temporadas (ijshist e as páginas de temporada)
        url_rs = url_tabela_rsssf(t)
        e0_ = max(etapas, key=lambda e: len(e["tb"]["ativos"]), default=None)
        for e_ in sorted(etapas, key=lambda e: -len(e["tb"]["ativos"])):
            if e_["rs"] or e_["sem_jogos"]:
                continue
            faltam = []
            # (as tabelas que casam pelo nome: a de números mais iguais aos da Wikipédia. Nos anos da IA e da IB, o outono e
            # a primavera têm quase os mesmos clubes)
            casadas = []
            for k_, tr in enumerate(livres):
                # (a tabela de outra fase, com o mesmo número de clubes: 1950, a 1ª fase da RSSSF e a final acumulada)
                if len(tr) != len(e_["tb"]["ativos"]) or \
                        sum((Counter(x["jogos"] for x in tr) & Counter(pub_wiki(y, pts)[0] for y in e_["tb"]["ativos"]))
                            .values()) < len(tr) / 2:
                    continue
                f_ = []
                ok = casar_tabela.casar(tr, e_["tb"]["ativos"],
                                        lambda n: set(clubes.familia(nome_rs_1(n, t))) if nome_rs_1(n, t) else set(),
                                        lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], f_)
                if ok:
                    pw_ = {y["clube"]: pub_wiki(y, pts)[1:6] for y in e_["tb"]["ativos"]}
                    casadas.append((-sum(pub_rs(x)[1:6] == pw_.get(x["clube"]) for x in ok), k_, ok))
                faltam = faltam or f_
            if casadas:
                _, k_, ok = min(casadas, key=lambda c_: c_[:2])
                e_["rs"], e_["fonte_rs"] = ok, url_rs
                livres.pop(k_)
            if not e_["rs"] and e_ is e0_:
                ocorr[t].append("tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)"
                                + (f": {', '.join(faltam)}" if faltam else ""))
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
            nao_jogados = []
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
                if not cand and j["ogol"]["resultado"] == "ANU":   # não jogado e fora das tabelas (2014/15)
                    nao_jogados.append(j)
                    continue
                if not cand:
                    raise SystemExit(f"{t}: jogo sem placar no ogol ({j['ogol']['resultado']}) e sem a matriz da Wikipédia: "
                                     f"{j['m']} x {j['v']} ({j['data']})")
                j["gm"], j["gv"] = cand[0]
                j["especial"] = "awd"
                j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); placar "
                            f"oficial pela matriz da Wikipédia")
                w_ = next((w for b in blocos_da(W, cs_e) for w in b["jogos"]
                           if (w["m"], w["v"], w["gm"], w["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])), None)
                if w_:   # a nota da matriz e o W.O. sem gols ("+/-")
                    marca_matriz(j, w_)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} "
                                f"pela matriz da Wikipédia")
            for j in nao_jogados:   # "ANU" sem o jogo na matriz nem nas tabelas: não houve
                jogos.remove(j)
                for e in etapas:
                    if j in e["jogos"]:
                        e["jogos"].remove(j)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}, rodada {j['rodada']}): \"ANU\" no ogol, sem o jogo na matriz "
                                f"da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote")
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
                    orig = re.search(r"(?i)original (?:result|score)(?: was)?:?\s*(\d+)\s*[–-]\s*(\d+)", w["nota"])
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
            # trava (do isr-1): as trocas pela matriz (mando, placar, W.O.) só ficam se melhoram a conferência da temporada
            # inteira com a tabela da Wikipédia (a matriz de três e quatro turnos confunde o casamento jogo a jogo)
            CAMPOS_ = ("m", "v", "nm", "nv", "gm", "gv", "especial", "obs", "campo", "trocado")
            foto_ = [(j, {k: j.get(k) for k in CAMPOS_}) for j in jogos]
            n_oc_ = len(ocorr[t])
            pub_e0_ = {x["clube"]: pub_wiki(x, pts)[:6] for x in e0["tb"]["ativos"]}

            def dist_total_():
                c_ = calcular(e0["jogos"], pts)
                return sum(abs(c_[c][q] - v[q]) for c, v in pub_e0_.items() for q in range(6))
            d_ogol_ = dist_total_()
            # ---- mando trocado pelo ogol (HUN1-007): o jogo do ogol que não está na matriz da Wikipédia e cujo par invertido
            # está, com os mesmos gols de cada clube (ou o mesmo placar escrito), fica com o mando da matriz
            for par in dict.fromkeys(frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"):
                js_par = [j for j in jogos if j["fonte"] == "ogol" and j["fase"] in ("Liga", "Fase regular") and not j["especial"]
                          and frozenset((j["m"], j["v"])) == par and j["gm"] is not None and not j.get("mando_certo")]
                if len(par) != 2 or not js_par:
                    continue
                a_, b_ = sorted(par)
                mz_p = Counter((m, v, gm, gv) for m, v in ((a_, b_), (b_, a_)) for gm, gv in mz_reg.get((m, v), []))
                og_p = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in js_par)
                if og_p == mz_p or sum(og_p.values()) != sum(mz_p.values()):
                    continue
                for j in js_par:
                    sobra_og, falta_og = og_p - mz_p, mz_p - og_p
                    k = (j["m"], j["v"], j["gm"], j["gv"])
                    if not sobra_og[k]:
                        continue
                    for novo, como in (((j["v"], j["m"], j["gv"], j["gm"]), "mando"),
                                       ((j["v"], j["m"], j["gm"], j["gv"]), "mando e placar")):
                        if falta_og[novo]:
                            og_p[k] -= 1
                            og_p[novo] += 1
                            j["obs"] = "; ".join(x for x in (j["obs"], f"{como} da matriz da Wikipédia (o par invertido, com o "
                                                             f"mesmo placar); o ogol dá {j['m']} {j['gm']}-{j['gv']} {j['v']}") if x)
                            ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {novo[0]} {novo[2]}-{novo[3]} {novo[1]} "
                                            f"({como} da matriz da Wikipédia); o ogol dá {j['m']} {j['gm']}-{j['gv']} {j['v']}")
                            j["m"], j["v"], j["gm"], j["gv"] = novo
                            j["nm"], j["nv"] = j["nv"], j["nm"]
                            j["trocado"] = True
                            break
            # ---- RSSSF: tabela e jogos da página da temporada (desde 1998)
            # (os nomes curtos da RSSSF, entre os clubes da temporada: nome_rs_curto; só os de um clube só)
            cs_rs = {x["clube"] for e_ in etapas for x in e_["tb"]["ativos"]}
            rs_jogos = []
            for r in rodadas_rsssf(t):
                a_, b_ = nome_rs_curto(r["a"], cs_rs, t), nome_rs_curto(r["b"], cs_rs, t)
                if len(a_) == 1 and len(b_) == 1:
                    rs_jogos.append({"cm": a_.pop(), "cv": b_.pop(), "gm": r["gm"], "gv": r["gv"], "m": r["a"], "v": r["b"],
                                     "r": r})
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
            mudados = []
            for j in jogos:
                pl = mz_reg.get((j["m"], j["v"]))
                if not (j["fase"] in ("Liga", "Fase regular") and j["fonte"] == "ogol" and not j["especial"] and pl
                        and (j["gm"], j["gv"]) not in pl):
                    continue
                if len(pl) == 1:
                    j["_mz"] = pl[0]
                else:   # liga de três turnos (2 jogos do par na matriz): só quando sobra um placar de cada lado
                    og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"])
                                 and k["fase"] == j["fase"])
                    falta, sobra = Counter(pl) - og, og - Counter(pl)
                    if sum(falta.values()) != 1 or sum(sobra.values()) != 1:
                        continue
                    j["_mz"] = next(iter(falta))
                difs[frozenset((j["m"], j["v"]))].append(j)
            # (duas passadas: a troca de um par pode depender da de outro, como o Partizan com o OFK e com o Radnički Niš
            # em 1999/00)
            for _passada in range(2):
                for par, js in difs.items():
                    for grupo_js in ([js] if len(js) > 1 else []) + [[j] for j in js]:
                        if any(j.get("trocado") for j in grupo_js):
                            continue
                        antes = distancia(tuple(par))
                        antes_res = distancia(tuple(par), (1, 2, 3))
                        velhos = [(j["gm"], j["gv"]) for j in grupo_js]
                        for j in grupo_js:
                            j["gm"], j["gv"] = j["_mz"]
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
                                art_ = {"football-data": "ao football-data", "RSSSF": "à RSSSF"}
                                txt = f" (igual {' e '.join(art_[f] for f in vt)})" if vt else ""
                                j["obs"] = f"placar da matriz da Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pela matriz da "
                                                f"Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                                + (", que fecha pior com as tabelas" if d < antes else ""))
                                mudados.append((j, vp, ocorr[t][-1], bool(vt)))
                        else:
                            for j, vp in zip(grupo_js, velhos):
                                j["gm"], j["gv"] = vp
            # a troca vista par a par depende da ordem (2006/07: o Pandurii 2-0 Gloria Bistrița da matriz só parecia melhor
            # antes de os jogos do Gloria com o Argeș mudarem): volta ao ogol a troca que, com todas feitas, fecha pior
            for j, vp, txt_oc, com_voto in mudados:
                if com_voto:
                    continue
                antes = distancia((j["m"], j["v"]))
                mz_ = (j["gm"], j["gv"])
                j["gm"], j["gv"] = vp
                if distancia((j["m"], j["v"])) < antes:
                    j["trocado"], j["obs"] = False, None
                    ocorr[t].remove(txt_oc)
                else:
                    j["gm"], j["gv"] = mz_
            # ---- W.O. sem os gols (até 2004/05): as tabelas contam a vitória dada pela federação, mas não os gols do 3-0. O
            # ogol dá o placar de campo (0-0, 2-1) ou o 3-0; a matriz da Wikipédia, o 3-0. Fica o 3-0, sem os gols nas
            # tabelas, quando os dois clubes passam a fechar melhor com elas
            for j in jogos:
                if j["fase"] not in ("Liga", "Fase regular") or j.get("campo"):
                    continue
                pl = mz_reg.get((j["m"], j["v"]), [])
                wo = [x for x in pl if x in ((3, 0), (0, 3))]
                if not ((j["especial"] == "awd" and (j["gm"], j["gv"]) in ((3, 0), (0, 3))) or
                        (not j["especial"] and wo and (j["gm"], j["gv"]) not in pl) or
                        (j.get("trocado") and (j["gm"], j["gv"]) in wo)):   # (já com o placar da matriz: 1993/94)
                    continue
                antes = distancia((j["m"], j["v"]))
                velho = (j["gm"], j["gv"], j["especial"], j["obs"])
                if not j["especial"]:
                    j["gm"], j["gv"] = wo[0]
                j["campo"] = (0, 0)
                if distancia((j["m"], j["v"])) < antes:
                    venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                    era = f"; o ogol dá {velho[0]}-{velho[1]}" if not velho[2] else ""
                    j["especial"], j["trocado"] = "awd", True
                    j["obs"] = (f"W.O.: vitória dada ao {venc} ({j['gm']}-{j['gv']} na matriz da Wikipédia), sem os gols nas "
                                f"tabelas da Wikipédia e da RSSSF{era}")
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): W.O., fica {j['gm']}-{j['gv']} sem os gols nas tabelas"
                                    + era)
                else:
                    j["gm"], j["gv"], j["especial"], j["obs"] = velho
                    j["campo"] = None
            if dist_total_() >= d_ogol_ and len(ocorr[t]) > n_oc_:
                for j, f_ in foto_:
                    j.update(f_)
                del ocorr[t][n_oc_:]
                ocorr[t].append("as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela "
                                "dela: ficam os placares do ogol")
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
            for j in jogos:
                if j.get("data_ano"):
                    quais = f"da rodada {j['rodada']}" if j["rodada"] else "da mesma fase (o ogol não dá a rodada)"
                    ocorr[t].append(f"{j['m']} x {j['v']}: o ogol dá {j['data_ano']} (fora da temporada); fica {j['data']}, o "
                                    f"mesmo dia e mês no ano da temporada (perto dos outros jogos {quais})")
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
            novos = []   # (jogo, fase) que entram pela matriz: depois, o teste do W.O. sem os gols
            for e in etapas[1:]:
                cs = {x["clube"] for x in e["tb"]["ativos"]}
                bloco = next((b for b in W["blocos"] if b["clubes"] == cs), None)
                if bloco is None:
                    continue
                tem_e = Counter((j["m"], j["v"]) for j in e["jogos"])
                # turno único (o play-out desde 2020/21: 9 jogos de cada um entre 10): a matriz mostra o jogo nas duas
                # casas; basta o jogo num sentido
                unico = all(pub_wiki(x, pts)[0] == len(cs) - 1 for x in e["tb"]["ativos"])
                tem_par_e = Counter(frozenset((j["m"], j["v"])) for j in e["jogos"])
                for w in bloco["jogos"]:
                    if tem_e[(w["m"], w["v"])]:
                        tem_e[(w["m"], w["v"])] -= 1
                        continue
                    if unico and tem_par_e[frozenset((w["m"], w["v"]))]:
                        continue
                    j = {"m": w["m"], "v": w["v"], "nm": w["nm"], "nv": w["nv"], "gm": w["gm"], "gv": w["gv"], "fase": e["fase"],
                         "grupo": e["grupo"], "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                         "fonte_id": None, "especial": None, "pen": None,
                         "obs": "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data"}
                    marca_matriz(j, w)
                    e["jogos"].append(j)
                    jogos.append(j)
                    novos.append((j, e))
                    ocorr[t].append(f"{w['m']} x {w['v']} ({e['fase'].lower()}): o ogol não tem o jogo; entra "
                                    f"{w['gm']}-{w['gv']} pela matriz da Wikipédia, sem data")
            # ---- jogos que faltam no ogol: da matriz da Wikipédia, sem data
            anulados_t = []
            tem = Counter((j["m"], j["v"]) for j in jogos)
            tem_par = Counter(frozenset((j["m"], j["v"])) for j in jogos)
            # (o ogol já tem todos os jogos que a tabela publicada conta: a matriz não acrescenta nada, 2001/02)
            n_tab_ = sum(pub_wiki(x, pts)[0] for x in e0["tb"]["ativos"]) // 2
            completo_ = unica and sum(1 for j in e0["jogos"] if j["especial"] != "n/p") >= n_tab_
            for (m, v), pl in ([] if completo_ else mz_w.items()):
                if not unica or not {m, v} <= {x["clube"] for x in e0["tb"]["ativos"]} | {ANULADOS_OGOL.get(t, ("",))[0]}:
                    continue
                if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] in (m, v):
                    continue
                falta = min(len(pl) - tem[(m, v)], len(pl) + len(mz_w.get((v, m), [])) - tem_par[frozenset((m, v))])
                # a matriz com o mesmo jogo duas vezes (2000/01: Dinamo București 4-5 Foresta Fălticeni em duas linhas):
                # cada par se enfrenta tantas vezes quantas a tabela publicada dá
                n_e0 = len(e0["tb"]["ativos"])
                por_par_esp = sum(pub_wiki(x, pts)[0] for x in e0["tb"]["ativos"]) // 2 / (n_e0 * (n_e0 - 1)) if n_e0 > 1 else 1
                if falta > 0 and len(pl) > por_par_esp and tem[(m, v)] >= por_par_esp:
                    ocorr[t].append(f"{m} x {v}: a matriz da Wikipédia tem o jogo repetido ({', '.join(f'{a}-{b}' for a, b in pl)}); "
                                    f"fica o do ogol")
                    continue
                for gm, gv in (pl[len(pl) - falta:] if falta > 0 else []):
                    w = next((w for b in W["blocos"] for w in b["jogos"]
                              if (w["m"], w["v"], w["gm"], w["gv"]) == (m, v, gm, gv)), None)
                    if t in EXCLUIDO_APOS and EXCLUIDO_APOS[t][0] in (m, v):
                        continue   # (os jogos anulados do excluído que o ogol não tem: fora)
                    if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] in (m, v):
                        # resultados anulados (o clube desistiu no meio da temporada): o jogo fica sem placar (n/p), com o
                        # de campo na observação, fora das tabelas
                        j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": "Liga", "grupo": None,
                             "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None,
                             "especial": "n/p", "pen": None,
                             "obs": f"jogo anulado ({gm}-{gv} em campo, pela matriz da Wikipédia; sem data): {ANULADOS_OGOL[t][1]}"}
                        jogos.append(j)
                        if e0["jogos"] is not jogos:
                            e0["jogos"].append(j)
                        anulados_t.append(j)
                        continue
                    # o jogo que o ogol tem sem placar ("ANU", "ADI"): a data e a rodada dele
                    anu = next((o for o in SEM_PLACAR_OGOL.get(t, []) if (o["m"], o["v"]) == (m, v)), None)
                    j = {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": "Liga", "grupo": None,
                         "rodada": anu["rodada"] if anu else None, "data": anu["data"] if anu else None, "hora": None,
                         "fonte": "Wikipédia (matriz)" + (" + ogol" if anu else ""),
                         "fonte_id": f"ogol:{anu['id']}" if anu else None, "especial": None, "pen": pen_w.get((m, v)),
                         "obs": (f"no ogol, \"{anu['resultado']}\" sem placar: placar da matriz da Wikipédia (que as tabelas "
                                 f"contam), data e rodada do ogol" if anu else
                                 "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data")}
                    if anu:
                        SEM_PLACAR_OGOL[t].remove(anu)
                        j["especial"] = "awd"   # (sem placar no ogol: o resultado foi dado pela federação)
                    if w:
                        marca_matriz(j, w)
                    jogos.append(j)
                    if e0["jogos"] is not jogos:   # (a lista da fase, que a conferência usa)
                        e0["jogos"].append(j)
                    novos.append((j, e0))
                    ocorr[t].append(f"{m} x {v}: " + (f"no ogol, \"{anu['resultado']}\" sem placar ({anu['data']}); entra "
                                                      f"{gm}-{gv} pela matriz da Wikipédia" if anu else
                                                      f"o ogol não tem o jogo; entra {gm}-{gv} pela matriz da Wikipédia, "
                                                      f"sem data"))
            if anulados_t:
                ocorr[t].append(f"{len(anulados_t)} jogos do {ANULADOS_OGOL[t][0]} anulados (n/p, sem placar; o de campo na "
                                f"observação; o ogol não os tem): {ANULADOS_OGOL[t][1]}")

            def dist_fase(e_, cs_):
                c_ = calcular(e_["base"] + e_["jogos"], pts)
                c_so = calcular(e_["jogos"], pts)
                pub_ = {x["clube"]: pub_wiki(x, pts)[:6] for x in e_["tb"]["ativos"]}
                return min(sum(abs(cc[c][q] - pub_[c][q]) for c in cs_ if c in pub_ for q in range(6)) for cc in (c_, c_so))
            # W.O. que entrou pela matriz com o 3-0 (ou sem placar no ogol): sem os gols, quando fecha melhor com a tabela
            for j, e_ in novos:
                if j["especial"] != "awd" or (j["gm"], j["gv"]) not in ((3, 0), (0, 3)) or j.get("campo"):
                    continue
                antes = dist_fase(e_, (j["m"], j["v"]))
                j["campo"] = (0, 0)
                if dist_fase(e_, (j["m"], j["v"])) < antes:
                    j["obs"] += "; sem os gols nas tabelas da Wikipédia e da RSSSF"
                    ocorr[t].append(f"{j['m']} x {j['v']}: W.O., {j['gm']}-{j['gv']} sem os gols nas tabelas")
                else:
                    j["campo"] = None
            # ---- conferência: matriz da Wikipédia, football-data, RSSSF
            por_par = defaultdict(list)
            for j in jogos:
                # (o play-off do título não está na matriz da liga; os anulados ficam sem placar)
                if not j["fase"].startswith(("Play-off", "Desempate")) and j["especial"] != "n/p":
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
            for x in rs_jogos:   # autores dos gols da RSSSF (quando a conta fecha com o placar), pelo par e pelo placar
                au = autores_rs(x["r"])
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["cm"], x["cv"]) and (j["gm"], j["gv"]) == (x["gm"], x["gv"])
                        and not j.get("especial")]
                if au and len(cand) == 1 and not cand[0].get("autores_rs"):
                    cand[0]["autores_rs"] = au
            # a rodada que o ogol não dá (1998/99: a fase vem como "C"), pela RSSSF: o mesmo par e o mesmo placar
            n_rod = 0
            for x in rs_jogos:
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["cm"], x["cv"]) and (j["gm"], j["gv"]) == (x["gm"], x["gv"])
                        and not j["rodada"] and j["fase"] in ("Liga", "Fase regular")]
                if len(cand) == 1 and x["r"]["rodada"]:
                    cand[0]["rodada"] = x["r"]["rodada"]
                    n_rod += 1
            if n_rod:
                ocorr[t].append(f"{n_rod} jogos do ogol sem a rodada: a rodada da RSSSF (o mesmo par e o mesmo placar)")

        if not era_ogol:
            casar_rsssf(t, etapas, jogos, pts, ocorr[t])   # rodada, data e o 3º placar (desde 1955)
            for j in jogos:   # e os autores dos gols, quando a conta fecha com o placar
                r_ = j.get("_rs")
                if r_ and (r_["gm"], r_["gv"]) == (j["gm"], j["gv"]) and not j.get("autores_rs") and not j.get("especial"):
                    j["autores_rs"] = autores_rs(r_)
            for e in etapas:
                resolver_wo(e, pts, ocorr[t])
        # ---- matriz da Wikipédia (antes do ogol) com o placar invertido num jogo: inverte só quando, com isso, os dois
        # clubes passam a fechar exatamente com as duas tabelas publicadas (a da Wikipédia e a da RSSSF), que concordam
        # entre si; não há outra fonte jogo a jogo (como no tch-1)
        if not era_ogol:
            # derrota para os dois (nota da matriz "lost by both teams", ou a RSSSF): o jogo fica sem placar, com o de campo
            # na observação, e conta uma derrota para cada, sem gols
            for e in etapas:
                for j in e["jogos"]:
                    k_ = (t, j["m"], j["v"])
                    if not (k_ in MATRIZ_DOIS or re.search(r"(?i)lost by both", j["obs"] or "")):
                        continue
                    if j["gm"] is None and k_ not in MATRIZ_DOIS:   # (sem placar: só o da lista, como o abandonado de 1998/99)
                        continue
                    motivo = MATRIZ_DOIS.get(k_) or "nota da matriz da Wikipédia: " + (j["obs"] or "").split(": ", 1)[-1]
                    campo = f" (em campo {j['gm']}-{j['gv']})" if j["gm"] is not None else ""
                    j["obs"] = f"derrota para os dois{campo}: {motivo}"
                    j["gm"] = j["gv"] = None
                    j.update(dois=True, especial="awd", campo=None)
                    ocorr[t].append(f"{j['m']} x {j['v']}: derrota para os dois ({motivo})")
            # W.O. sem os gols: o 3-0 da matriz que as duas tabelas publicadas contam como vitória sem gols (os dois clubes
            # passam a fechar exatamente com elas quando o jogo fica sem os gols)
            for e in etapas:
                if e["sem_jogos"]:
                    continue
                pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
                if e["rs"]:
                    pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})

                def dist_wo(cs_):
                    c_ = calcular(e["jogos"], pts)
                    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs_ if c in p_ for q in range(6))
                for j in e["jogos"]:
                    if (j["gm"], j["gv"]) not in ((3, 0), (0, 3)) or j["especial"] or not dist_wo((j["m"], j["v"])):
                        continue
                    j["campo"] = (0, 0)
                    if dist_wo((j["m"], j["v"])) == 0:
                        venc = j["m"] if j["gm"] else j["v"]
                        j["especial"] = "awd"
                        j["obs"] = "; ".join(x for x in (j["obs"], f"W.O.: vitória dada ao {venc}, sem gols nas tabelas da "
                                                         f"Wikipédia{' e da RSSSF' if e['rs'] else ''} (o 3-0 é o placar "
                                                         f"do pacote para o W.O.)") if x)
                        ocorr[t].append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: W.O. (as tabelas contam a vitória sem os "
                                        f"gols)")
                    else:
                        j["campo"] = None
            for e in etapas:
                if not e["rs"] or e["sem_jogos"]:
                    continue
                pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]},
                        {x["clube"]: pub_rs(x)[:6] for x in e["rs"]}]

                def dist_inv(cs_):
                    c_ = calcular(e["jogos"], pts)
                    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs_ if c in p_ for q in range(6))
                for j in e["jogos"]:
                    if j["gm"] == j["gv"] or j["especial"] or not dist_inv((j["m"], j["v"])):
                        continue
                    j["gm"], j["gv"] = j["gv"], j["gm"]
                    if dist_inv((j["m"], j["v"])) == 0:
                        j["obs"] = "; ".join(x for x in (j["obs"], f"placar invertido: a matriz da Wikipédia dá {j['gv']}-{j['gm']}, "
                                                         f"que não fecha com as tabelas da Wikipédia e da RSSSF") if x)
                        ocorr[t].append(f"{j['m']} x {j['v']}: fica {j['gm']}-{j['gv']}; a matriz da Wikipédia dá "
                                        f"{j['gv']}-{j['gm']} (invertido), que não fecha com as tabelas")
                    else:
                        j["gm"], j["gv"] = j["gv"], j["gm"]

        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        ajuste: dict[str, int] = {}
        punicao: dict[str, int] = {}   # só a da fase regular; nos grupos finais o ajuste é a divisão dos pontos ao meio
        bonus: dict[str, int] = {}     # pontos levados da 1ª fase para a 2ª (2000/01)
        publicados: dict[str, list[int]] = {}
        publicados_liga: dict[str, list[int]] = {}
        for e in etapas:
            tb = e["tb"]
            for x in tb["ativos"]:
                nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                if x["ajuste"] and EXCLUIDO.get(t, ("",))[0] != x["clube"]:   # (o excluído com os jogos anulados: sem ajuste)
                    ajuste[x["clube"]] = x["ajuste"]
                    if t in BONUS and x["ajuste"] > 0:
                        bonus[x["clube"]] = x["ajuste"]
                    # (nos grupos finais, a tabela leva os pontos da fase regular: a punição dela é a total, 2016/17)
                    elif ((not e["fase"].startswith("Grupo") or t not in METADE) and (t, x["clube"]) not in PONTOS_OFICIAIS
                          and (t, x["clube"]) not in PUNICAO_DEVOLVIDA):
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
                                              ("RSSSF", e.get("fonte_rs") or url_tabela_rsssf(t), e["rs"] or [],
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
            if not era_ogol and (len(etapas) == 1 or t in FINAL_GRUPOS or all(e_["fase"] == "Liga" for e_ in etapas)):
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
            crits = ("ppj",) if t in INTERROMPIDA else ("saldo", "confronto", "vitorias")
            so_tb = {c: calc[c] for c in ordem_tb}
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            tent = {cr: ordenar(so_tb, aj_tb, cr, (e["base"] + e["jogos"]) if e.get("acumula") else e["jogos"], pts)
                    for cr in crits}
            ok = [cr for cr, o in tent.items() if o == ordem_tb]
            cr = ok[0] if ok else min(tent, key=lambda q: sum(a != b for a, b in zip(tent[q], ordem_tb)))
            if not ok:
                d_ = [c for c, d in zip(ordem_tb, tent[cr]) if c != d]
                # (os empatados que um desempate depois da tabela separou: a ordem oficial é a do desempate)
                pares_des = {frozenset((j["m"], j["v"])) for j in jogos if j["fase"] == "Desempate"}
                if len(d_) == 2 and frozenset(d_) in pares_des:
                    ocorr[t].append(f"a ordem oficial entre {d_[0]} e {d_[1]} (empatados) é a do desempate depois da tabela; o "
                                    f"critério calculado ({cr}) os inverte")
                else:
                    ocorr[t].append(f"nenhum critério calculado reproduz a ordem oficial{rot}; o mais próximo ({cr}) difere "
                                    f"em {len(d_)} posições (ex.: {d_[:2]})")
            criterios[(t, id(e))] = (cr, bool(ok))
            e["criterio"] = cr
            n_esp = None if e.get("acumula") else sum(pub_wiki(x, pts)[0] for x in tb["ativos"]) // 2   # pela tabela publicada
            n_jogos = sum(1 for j in e["jogos"] if j["especial"] != "n/p")   # (sem os anulados)
            if n_esp is not None and n_jogos != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")

        # ---- classificação final
        ordem = list(est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]])
        # as decisões depois da tabela: a final dos grupos, o Final Four, o desempate pelo título (ordem_decisoes)
        ordem = ordem_decisoes(t, jogos, ordem, pts, etapas, ocorr[t])
        # (os jogos do play-off ficam fora dos números da classificação: são os da liga)
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Disputa", "Semifinal"))]
        if t in ULTIMA_FASE:   # a tabela publicada da última fase (D-74); os eliminados antes, com os jogos da 1ª fase
            numeros = calcular([j for j in todos if j["fase"] == "Primeira fase"], pts)
            for e in etapas:
                if e["fase"] in ULTIMA_FASE[t]:
                    for x in e["tb"]["ativos"]:
                        q = pub_wiki(x, pts)
                        numeros[x["clube"]] = q[:6] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], 0]
        elif est["numeros"] == "publicados":   # tabelas sem os jogos: o grupo pela tabela, mais o mata-mata
            numeros = defaultdict(lambda: [0] * 8)
            ko = calcular(todos, pts)
            for c in set(publicados) | set(ko):
                q = publicados.get(c, [0] * 6)
                k_ = ko.get(c, [0] * 8)
                numeros[c] = [q[i] + k_[i] for i in range(6)] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3] + k_[6], 0]
        else:
            numeros = calcular(todos, pts)
        # pontos oficiais dos grupos finais (acumulados ou com o ponto de partida): o ajuste é a diferença
        # (1952: o grupo final começou do zero; a classificação é a dele, mas os números e os pontos somam as duas fases)
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas
                   if (e["fase"].startswith(("Grupo d", "Grupo i")) and (e.get("acumula", True) or t in METADE)
                       and t not in GRUPO_DO_ZERO)
                   or e.get("oficial")
                   for x in e["tb"]["ativos"]}
        prox = LIGA[LIGA.index(t) + 1] if t != LIGA[-1] else PROXIMA
        if t in REBAIXADOS_PELA_MARCA:
            prox = "-"
        if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] not in ordem:   # o clube dos jogos anulados, no fim, sem números
            ordem.append(ANULADOS_OGOL[t][0])
        retirados = []
        if t in RETIRADO_WO:   # o clube retirado (só com as derrotas por W.O.), no fim, sem números
            retirados = sorted({c for j in jogos for c in (j["m"], j["v"])} - set(ordem))
            ordem += retirados
        for c, (pos_, motivo) in POSICAO_OFICIAL.get(t, {}).items():   # posição oficial fora da ordem da tabela
            ordem.remove(c)
            ordem.insert(pos_ - 1, c)
            ocorr[t].append(f"{c} em {pos_}º: {motivo}")
        if prox not in clubes_de:   # a temporada seguinte ainda não tem jogos (2027): a marca da Wikipédia
            # (com os grupos finais, o "REL" da fase regular é a vaga no grupo de rebaixamento: só os grupos contam)
            rebaixados = {x["clube"] for e in ([e for e in etapas if e["fase"].startswith("Grupo")] or etapas)
                          for x in e["tb"]["ativos"] if caiu_marca(x)}
            rebaixados |= REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]
            for c in sorted(rebaixados):
                if (t, c) in NAO_REBAIXADOS:
                    rebaixados.discard(c)
                    ocorr[t].append(f"{c} marcado como rebaixado na Wikipédia, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
        else:
            rebaixados = set()
            da_liga_t = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
            for c in ordem:
                if c not in clubes_de[prox] and c in da_liga_t:   # os clubes da fase nacional não eram da liga
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
            # na 1ª fase dos anos com grupos, "R" é a vaga no grupo de rebaixamento: aí só os grupos contam
            com_grupo = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
            marca_w = {x["clube"] for e in com_grupo for x in e["tb"]["ativos"]
                       if caiu_marca(x)}
            if marca_w and marca_w != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                                f"({', '.join(sorted(marca_w))})")
        if t in INTERROMPIDA and t not in INTERROMPIDA_COM_QUEDA:   # sem rebaixamento
            for c in sorted(rebaixados):
                ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu (temporada interrompida, sem "
                                f"rebaixamento): {NAO_REBAIXADOS.get((t, c), 'sem o motivo nas fontes')}")
            rebaixados = set()
        campeao = None if t in INTERROMPIDA and t not in CAMPEAO_DECLARADO else ordem[0]
        nome_rs = camp_rs.get(t)
        if (nome_rs or campeao) and CAMPEAO_RSSSF.get(nome_rs, nome_rs_1(nome_rs or "", t)) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_rs} (classificação: {campeao})")
        bonus_pk = {x["clube"]: x.get("bonus", 0) for e in etapas for x in e["tb"]["ativos"]}
        notas_tb = {}
        for e in etapas:
            for x in e["tb"]["ativos"]:
                if x["nota"] or x["hth"]:
                    try:
                        notas_tb.setdefault(x["clube"], notas_wiki.traduzir(x["nota"] or x["hth"]))
                    except KeyError as k:
                        notas_tb.setdefault(x["clube"], None)
                        ocorr[t].append(f"nota da tabela sem tradução: {k}")
        if t in D247:   # (D-247)
            ordem = ordem_d247(t, ordem, numeros, jogos, ocorr[t])
        for pos, c in enumerate(ordem, 1):
            j_, v_, e_, d_, gp, gc, p, b = numeros[c] if c in numeros else [0] * 8
            obs = []
            if c in publicados_liga and (t, c) not in PONTOS_OFICIAIS:
                obs.append(f"números da tabela publicada; os jogos da matriz somam {j_} jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = publicados_liga[c]
                # (o ponto a mais das vitórias nos pênaltis de 1988/89 é o da tabela: HUN1-012)
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, bonus_pk.get(c, 0)
            if c in PUBLICADOS_CONFIRMADOS.get(t, (set(), ""))[0]:   # (HUN1-010)
                x_ = next(x for e in etapas for x in e["tb"]["ativos"] if x["clube"] == c)
                obs.append(f"números da tabela publicada ({PUBLICADOS_CONFIRMADOS[t][1]}); os jogos da matriz somam {j_} "
                           f"jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = pub_wiki(x_, pts)[:6]
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, 0
            if est["numeros"] == "publicados":
                obs.append("números do grupo pela tabela publicada (sem os jogos), mais os do mata-mata")
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] == c:
                obs.append(EXCLUI_CLUBE[t][1])
            if (t, c) in NAO_REBAIXADOS and t not in INTERROMPIDA:   # saiu da liga sem cair (D-18)
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            if c in REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]:
                obs.append(REBAIXADOS_SEM_SEGUINTE[t][1])
            if c in POSICAO_OFICIAL.get(t, {}):
                obs.append(POSICAO_OFICIAL[t][c][1])
            if t in VAGA_VENDIDA and c == VAGA_VENDIDA[t][0]:
                obs.append(f"linha oficial: soma os 17 jogos do {VAGA_VENDIDA[t][1]} (rodadas 1 a 17), que lhe vendeu a vaga; "
                           f"nos jogos, cada um com o seu clube (D-70)")
            if t in ANULADOS_OGOL and c == ANULADOS_OGOL[t][0]:
                obs.append(f"sem números (resultados anulados): {ANULADOS_OGOL[t][1]}")
            if c in retirados:
                obs.append(f"sem números (fora da tabela): {RETIRADO_WO[t]}")
                j_ = v_ = e_ = d_ = gp = gc = p = b = 0
            if t in ANULADOS_CLUBE and c == ANULADOS_CLUBE[t][0]:
                obs.append(f"sem números: {ANULADOS_CLUBE[t][1]}")
            aj = (oficial[c] - p) if c in oficial else ajuste.get(c, 0) + b
            if (t, c) in PONTOS_OFICIAIS:   # (HUN1-011)
                aj = PONTOS_OFICIAIS[(t, c)][0] - p
                obs.append(PONTOS_OFICIAIS[(t, c)][1])
            if (t, c) in PUNICAO_DEVOLVIDA:
                obs.append(PUNICAO_DEVOLVIDA[(t, c)])
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        d228(t, jogos, ocorr[t])

        # ---- partidas, gols e cartões
        # (o dia incerto da D-246, "_dia_incerto", não muda a ordem nem os ids: o jogo ordena como sem data)
        if era_ogol or all(j["data"] and not j.get("_dia_incerto") for j in jogos):
            jogos.sort(key=lambda j: (j.get("_data_ord") or j["data"] or "9999", j["rodada"] or 0,
                                      ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["rodada"] or 99,
                                      "" if j.get("_dia_incerto") else j["data"] or "",
                                      j["m"], j["v"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            e, x = j.get("espn"), j.get("fd")
            if j["fonte"] != "ogol":
                for lado in ("m", "v"):
                    nomes[j[lado]][f"{'rsssf' if j['fonte'] == 'RSSSF' else 'wikipedia'}:{j['n' + lado]}"].add(t)
            hora = j["hora"]
            if not hora and x and x.get("hora"):
                hora = datetime.fromisoformat(f"{x['data']}T{x['hora']}").replace(tzinfo=LONDRES).astimezone(OSLO).strftime("%H:%M")
            elif not hora and e:
                local = e["utc"].astimezone(OSLO)
                if local.date().isoformat() == j["data"]:
                    hora = local.strftime("%H:%M")
            fontes = [j["fonte"]] + (["football-data"] if x else []) + (["ESPN"] if e else [])
            ids = ([j["fonte_id"]] if j["fonte_id"] else []) + ([f"espn:{e['id']}"] if e else [])
            obs = j["obs"]
            if not j["especial"] and pid not in WO_NAO_E:   # item 4 do parecer de 26/12/2026: W.O. pela nota (fora_de_campo)
                obs_wo = wo_pela_nota(obs, j)
                if obs_wo:
                    j["especial"], obs = "awd", obs_wo
                    WO_NOTA[t] += 1
            if j.get("pen"):   # (só nas decisões depois da tabela: a liga albanesa não teve pênaltis valendo ponto)
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis") if x_)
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
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c),
                                            "jogador": JOGADOR_NOME.get(nome, nome), "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": j.get("autores_fonte") or "RSSSF"})
                autor_ano += j["gm"] + j["gv"]

        # ---- classificação rodada a rodada (era do ogol)
        reg = [j for j in jogos if j["fase"] in ("Liga", "Fase regular")]
        if reg and all(j["rodada"] for j in reg) and len({j["grupo"] for j in reg}) == 1:   # (e os anos com a RSSSF)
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
        metade = t in METADE
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            f"pontos de bônus {BONUS.get(t, '')} (em ajuste_pontos): "
            + "; ".join(f"{c} {v}" for c, v in bonus.items()) if bonus else "",
            "pontos oficiais da RSSSF e do magyarfutball: " + "; ".join(f"{c}, {pt} ({m})" for (t_, c), (pt, m)
                                                                           in PONTOS_OFICIAIS.items() if t_ == t)
            if any(t_ == t for t_, _ in PONTOS_OFICIAIS) else "",
            "; ".join(f"{c}: {m}" for (t_, c), m in PUNICAO_DEVOLVIDA.items() if t_ == t),
            DIVERGENCIAS.get(t, ""),
            "pontos da fase regular divididos ao meio (arredondados para baixo) no início do grupo dos 4 primeiros (a "
            "classificação dos 4 traz os pontos oficiais do grupo; a diferença fica em ajuste_pontos)"
            if metade else "",
            "um ponto a mais pela vitória por 3 gols ou mais e um a menos pela derrota por 3 ou mais (RSSSF, alba90.html; "
            "em ajuste_pontos)" if t in BONUS_GOLEADA else "",
            "um ponto a mais pela vitória fora de casa (RSSSF, alba96.html; em ajuste_pontos)" if t in BONUS_FORA else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": formato_edicao(t, est, etapas, jogos, pts, era_ogol),
            "campeao": clubes.exibicao(campeao) if campeao else None,
            "vice": clubes.exibicao(ordem[1]) if campeao else None,
            "co_campeao": None,
            "fontes": (("Wikipédia + ogol + RSSSF" if t in MATRIZ_COM_DATAS_OGOL else
                        "RSSSF + Wikipédia" if etapas or jogos else "RSSSF")
                       if not era_ogol else
                       "ogol + Wikipédia" + (" + RSSSF" if pagina_rsssf(t) else "") + (" + football-data" if t in fd else "")
                       + (" + ESPN" if t in espn else "")),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"ppj": "média de pontos por jogo (temporada interrompida), saldo de gols",
                    "saldo": "pontos, saldo de gols, gols marcados", "media": "pontos, média de gols (goal average)",
                    "confronto": "pontos, confronto direto, saldo de gols",
                    "vitorias": "pontos, número de vitórias, saldo de gols"}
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
        # jogos esperados pela tabela publicada (só nas temporadas de uma fase sem a fase nacional e sem desempates): a ficha
        # lista as temporadas com jogos a menos ou a mais (HUN1-020)
        esperados = (sum(pub_wiki(x, pts)[0] for x in etapas[0]["tb"]["ativos"]) // 2
                     if len(etapas) == 1 and t not in FASE_NACIONAL and not any(j["fase"] != etapas[0]["fase"] for j in jogos)
                     else None)
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": (f"campeão {clubes.exibicao(campeao)}" if campeao else
                                                  "sem campeão (temporada interrompida)") + f"; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes,
                           clubes.exibicao(campeao) if campeao else "— (interrompida)",
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {campeao or '—'}", flush=True)

    for x in tab["classificacao_final"]:   # quem só está nas tabelas (a seleção de 1953, sem jogos): o nome da Wikipédia
        if x["clube"] not in nomes:
            nomes[x["clube"]][f"wikipedia:{x['clube']}"].add(x["temporada"])
    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    # nome da época (D-03): o nome das tabelas da Wikipédia que não é uma forma curta do de hoje ("17 Nëntori" e "Puna
    # Tiranë" no Tirana, "Labinoti" no Elbasani, "Dinamo Tirana" no Dinamo City), com a 1ª e a última temporada
    # (o mesmo nome em dois períodos, com outro nome no meio: dois trechos; "Shqiponja" de 1945 a 1948 e de 1994/95 a 1999/00)
    for c in nomes:
        k_ = re.sub(r"^(af|kf|fk|fc|ks) ", "", clubes._normal(c))
        cand = {n.split(":", 1)[1]: ts for n, ts in nomes[c].items() if n.startswith("wikipedia:")}
        todas = sorted({s for ts in nomes[c].values() for s in ts}, key=TEMPORADAS_ORDEM.get)
        for n, ts in sorted(cand.items()):
            nn = clubes._normal(n)
            if k_.startswith(nn) or nn.startswith(k_) or any(clubes._normal(m).startswith(nn + " ") for m in cand if m != n):
                continue
            idx = sorted(todas.index(s) for s in ts)
            trechos = [[idx[0], idx[0]]]
            for i_ in idx[1:]:
                if i_ == trechos[-1][1] + 1:
                    trechos[-1][1] = i_
                else:
                    trechos.append([i_, i_])
            for a_, b_ in trechos:
                EPOCAS.setdefault(clubes.exibicao(c), []).append((n, todas[a_], todas[b_]))
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "ALB", "nome": "Albânia", "confederacao": "UEFA"}]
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
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    autores = len(tab["gols"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Albanês — coleta de dados", "",
        "Gerado por `python coleta/alb-1/importar.py`. Pacote em `data/coleta/alb-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1930 a 2025/26: os títulos oficiais da lista da RSSSF (albachamp.html, \"Number of "
        "Wins (87; does not include tournaments 1939-1942)\"): 1930 a 1934, 1936 e 1937; 1945 a 1961; 1962/63 a 1966/67; "
        "1968; 1969/70 a 2025/26. Ficam de fora os torneios da ocupação italiana (1939, 1940 e 1942, que a federação não "
        "reconhece), a 1948/49 anulada (alba49.html; a de 1949 é a alba49a.html), as barragens com a 2ª divisão e "
        "2026/27.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols ({autores} com autor), "
        f"{len(tab['clubes'])} clubes. Sem a ESPN e sem o football-data (não têm a liga albanesa): sem cartões.", "",
        f"**Intervalo de datas (D-228 e D-245, 25 e 26/12/2026):** {N_D228['sob intervalo']} jogos sob intervalo de datas "
        "nas rodadas da RSSSF (1996/97 a 1998/99: \"Round 18 [Aug 2,3]\", \"Round 6 [Oct 17,18,20]\"). Ficam sem data, com "
        f"\"data entre ... (a página dá só o intervalo)\" na observação, {N_D228['sem data']}: os de 1996/97 (sem outra "
        "fonte) e os das rodadas em que o ogol põe todos os jogos num dia só FORA do intervalo (\"...; o ogol dá 06/11/1998, "
        f"fora dele\"). Ficam com o dia do ogol dentro do intervalo, com \"(...; dia do ogol)\" (D-245), {N_D228['D-245']}: "
        "também os das rodadas em que o ogol põe todos os jogos do intervalo num dia só (até 25/12, pela PE-58, eles ficavam "
        f"sem data). {N_D228['fora do intervalo']} ficam com o dia do ogol fora do intervalo, onde ele dá dias diferentes "
        "(em 1998/99, quase sempre 1 dia antes), e a observação diz.", "",
        *([f"**W.O. pela nota (item 4 do parecer de 26/12/2026, fora_de_campo.py):** {sum(WO_NOTA.values())} jogos cuja "
            "nota (da matriz da Wikipédia ou da RSSSF) diz que o resultado foi dado fora de campo ganham a marca \"awd\", "
            "com \"W.O.: vitória dada ao ...\" na observação (o placar fica o da matriz, que as tabelas contam): "
            + ", ".join(f"{t_} {n_}" for t_, n_ in sorted(WO_NOTA.items())) + ".", ""] if WO_NOTA else []),
        "**Fontes:**",
        "- ogol (zerozero: \"liga-albanesa\"): base dos jogos desde 1997/98, com data, hora (a do ogol, que vem no "
        "horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada (as edições "
        "de antes vêm vazias); calendários em `data/cache/ogol-alb-1/`; a 2026/27, para saber quem caiu em 2025/26;",
        "- Wikipédia (en): a matriz de resultados de todas as temporadas (base dos jogos de 1930 a 1996/97; depois, "
        "conferência jogo a jogo), as tabelas (ordem oficial, punições, notas, os bônus de 1989/90 e 1995/96) e as fichas "
        "das decisões;",
        "- RSSSF (tablesa, uma página por temporada): as tabelas (a conferência), a matriz de 1930 a 1949 e de 2011/12 (o 3º "
        "placar e o mando), as rodadas com a data desde 1994/95 (de 1994/95 a 1996/97, a rodada e a data dos jogos da "
        "matriz; depois, voto na conferência), os autores dos gols de 1999/00 a 2008/09, as decisões depois da tabela "
        f"(finais, desempates, Final Four), o artilheiro (as {len({a['temporada'] for a in tab['artilheiros']})} "
        "temporadas cuja página o traz) e a lista de campeões (albachamp.html).", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando "
        "melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): "
        "fica a RSSSF só quando fecha melhor com as tabelas. De 1930 a 1949, o par com os dois jogos trocados de casa na "
        "matriz da Wikipédia (os mesmos resultados) fica com o mando da matriz da RSSSF, a fonte que a Wikipédia cita. "
        "Quando os jogos da matriz não fecham com as tabelas publicadas (e as duas tabelas concordam), a classificação "
        "final fica com os números publicados, com a observação na linha. Rebaixado = clube que não está na 1ª divisão na "
        "temporada seguinte, depois de buscar o motivo (D-18: desistência, dissolução, exclusão e troca administrativa não "
        "são queda em campo). Pontos: 2 por vitória até 1995/96 (com os bônus de 1989/90 e 1995/96), 3 desde 1996/97. As "
        "decisões depois da tabela entre clubes da 1ª divisão ficam na fase \"Desempate\" (título, queda, vaga europeia), "
        "\"Final\" (os campeões dos grupos) ou nas fases do Final Four, fora dos números da liga.", "",
        "**Formatos:** pontos corridos em quase todas as temporadas (5 a 18 clubes; de 2 a 4 turnos). Grupos e final em "
        "1931, 1945, 1946 e 1948; 1ª fase e grupos do título e de rebaixamento em 1950 (a tabela publicada é a final, "
        "acumulada), 1952 (o grupo final do zero), 1976/77, 1987/88 e 1988/89; 1996/97 interrompida pela crise e retomada "
        "em três grupos; Final Four em 2023/24 e 2024/25; grupo dos 4 com a metade dos pontos em 2025/26.", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, número de vitórias em {cr['vitorias']}).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_alb.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/alb-1/wikipedia/"
        "_redirecionamentos.json`). Os nomes do regime comunista ficam com o clube do artigo (17 Nëntori e Puna Tiranë = "
        "Tirana; Labinoti = Elbasani; Lokomotiva = Teuta; Traktori = Lushnja; Naftëtari Qyteti Stalin = Naftëtari...); os "
        "nomes de 1949, só a cidade (Shkodra, Durrësi, Kavaja...), pelos links da Wikipédia e pela RSSSF.",
        "- Uma exceção aprovada: a Dinamo Durrës (1953 a 1955) fica separada do Teuta, porque as duas jogaram a liga de 1955. "
        "Os outros links vermelhos (Dinamo Shkodra, Dinamo Vlora, Spartaku Korçë, Spartaku Shkodër) e os nomes sem link de "
        "1945 (Liria Korçë, Ylli Shkodër) são clubes à parte. O AF Elbasani (2024/25 e 2025/26) tem artigo próprio e fica "
        "separado do KF Elbasani.",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos "
        "das matrizes e das rodadas da RSSSF (\"Dinamo\" em 1948 é o Dinamo Korça, hoje Skënderbeu) entre os clubes da "
        "temporada (`nome_rs_curto`, com `NOMES_EPOCA`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Datas de 1930 a 1993/94:** nenhuma fonte tem a data jogo a jogo (a RSSSF só dá o período da temporada e as "
        "datas das finais e desempates; o ogol está vazio antes de 1997/98). Esses jogos ficam só com o placar da matriz.",
        "- **Rodadas de 1930 a 1993/94:** não há.",
        "- **Placares de 1950 a 1993/94:** só a matriz da Wikipédia, sem uma 2ª fonte jogo a jogo; onde ela não fecha com "
        "as tabelas publicadas, a classificação final fica com os números publicados.",
        "- **Autores dos gols:** só de 1999/00 a 2008/09 (as rodadas da RSSSF) e nas fichas da Wikipédia das decisões.",
        "- **Cartões:** a ESPN e o football-data não têm a liga.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
