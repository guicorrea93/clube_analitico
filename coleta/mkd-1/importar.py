"""Monta o pacote do campeonato macedônio (mkd-1), 1992/93 a 2025/26, e o relatório docs/coleta/mkd-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/mkd-1/edicoes.py. Pelo calendário do ogol (data, hora
e rodada) desde que ele tem os jogos (OGOL_DESDE), conferido com a matriz de resultados da Wikipédia (en); antes, a
matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF (casar_rsssf, desde 1997/98). As trocas pela matriz só
ficam quando melhoram a conferência da temporada inteira (trava do isr-1). 1993/94: a barragem entre o 14º e o 15º
(Borec x Karaorman) pela ficha da Wikipédia, fase "Desempate". 2019/20: interrompida (covid), sem campeão, como na RSSSF.
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (a página de cada temporada), casadas pelo nome e pelos
números. Campeões: RSSSF (fyromchamp.html). Sem a ESPN e sem o football-data.

Uso: python coleta/mkd-1/importar.py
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
import clubes_mkd as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import fora_de_campo  # noqa: E402
import notas_wiki  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import (DADOS, GRUPOS, INTERROMPIDA, OGOL_DESDE, RAIZ, TEMPORADAS, ano_fim, ano_inicio,  # noqa: E402
                     nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "mkd-1.md"
OSLO = ZoneInfo("Europe/Skopje")   # fuso dos jogos (o nome vem do importador do nor-1)
LONDRES = ZoneInfo("Europe/London")
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2026/27"   # a temporada depois da última do escopo (o ogol já tem: só para saber quem caiu)
FINAL_GRUPOS: set = set()
METADE: set = set()
PLAYOFF_EUROPA: set = set()
DESEMPATE_OGOL: dict[tuple, str] = {}
# a última rodada jogada da temporada interrompida (os jogos "ANU" do ogol depois dela não houve) e os turnos previstos
RODADA_INTERROMPIDA = {"2019/20": 23}
TURNOS_INTERROMPIDA = {"2019/20": 4}
# o formato da edição quando a regra geral não o descreve: temporada -> texto
FORMATO_TEXTO = {
    "2009/10": ("pontos corridos em três turnos previstos (33 rodadas, com folga); com a exclusão do Makedonija G.P. e do "
                "Sloga Jugomagnat (depois da 13ª rodada) e do Pobeda (depois da 28ª), 26 jogos para cada um dos outros"),
}
# temporada interrompida em que os últimos caíram mesmo assim: temporada -> a fonte
QUEDA_NA_INTERROMPIDA: dict[str, str] = {}
# a barragem entre clubes da própria 1ª divisão (o 14º x o 15º de 1993/94), pela ficha da Wikipédia: fase "Desempate"
BARRAGEM_INTERNA: dict[str, str] = {"1993/94": "Relegation tie-breaker"}

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo intermediário": 5,
               "Grupo de rebaixamento": 6, "Desempate": 7, "Semifinal": 8, "Disputa do 3º lugar": 9, "Final": 10,
               "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {
    "4916464": ("2016-04-17", 1, 1, "o ogol dá 24/04/2016, o dia do Vardar 1-0 Shkëndija do grupo do título (os dois "
                                    "clubes com 2 jogos no mesmo dia); a RSSSF dá a 27ª rodada, com este jogo, em "
                                    "17/04/2016, como os outros jogos dela no ogol"),
}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {}
# mando e placar do ogol trocados, sem a matriz da Wikipédia na temporada: id -> (mandante, visitante, gols, gols, motivo)
CORRIGE_MANDO: dict[str, tuple] = {}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {}
# avisos da leitura do ogol (jogos corrigidos ou deixados de fora), para o relatório: temporada -> [texto]
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
# jogos que o ogol tem sem placar ("ANU" anulado, "ADI" adiado), fora do calendário: temporada -> [jogo]
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
# clube trocado pelo ogol numa temporada: (temporada, código do ogol) -> (chave certa, motivo)
_MILANO = ("o ogol põe o Milano de Kumanovo na página do FK Kumanovo (código 9797), que não jogou a 1ª divisão nessas "
           "temporadas; a Wikipédia (KF Milano Kumanovë) e a RSSSF (\"Milano (Kumanovo)\") dão o Milano")
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {(t, "9797"): ("Milano Kumanovë", _MILANO)
                                                    for t in ("2007/08", "2008/09", "2009/10")}
# clube trocado num jogo do ogol: id -> (lado, chave certa, motivo)
CLUBE_OGOL_JOGO: dict[str, tuple[str, str, str]] = {}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {}
# códigos de fase do ogol fora da fase regular e dos grupos: os jogos de desempate e as barragens com a 2ª divisão
FASES_OGOL = {"1R", "2R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
CAMPEAO_RSSSF: dict[str, str] = {}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
_EXCL_2010 = ("excluído da liga em 2009/10 (RSSSF, fyrom2010.html: \"due to their refusal to honour two consecutive "
              "matches, Sloga and Makedonija were disqualified from the league\"; Wikipédia: \"suspended and expelled from "
              "Prva Liga\")")
_SAIU_2025 = ("abandonou o campeonato depois de deixar o campo, com 18 pontos descontados, e foi banido da temporada "
              "2025/26 (RSSSF, nmkd2025.html: \"withdrew after walking off ... they are banned from the 2025/26 season and "
              "will have to restart at the lowest league level in 2026/27\")")
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1997/98", "Bregalnica Štip"): ("tirado do campeonato depois da 19ª rodada por não ter ido ao jogo com o Sloga "
                                     "Jugomagnat, com os jogos desde a 14ª rodada anulados (RSSSF, fyrom98.html: "
                                     "\"Bregalnica removed from the championship\"; a RSSSF e a Wikipédia o marcam como "
                                     "rebaixado)"),
    ("2009/10", "Makedonija G.P."): _EXCL_2010, ("2009/10", "Sloga Jugomagnat"): _EXCL_2010,
    ("2009/10", "Pobeda (1941)"): ("excluído depois da 28ª rodada, com todos os resultados anulados (RSSSF, fyrom2010.html: "
                                   "\"Pobeda were excluded after round 28; all results were annulled\"), e extinto em 2010 "
                                   "(Wikipédia: o artigo FK Pobeda (1941–2010))"),
    ("2024/25", "Gostivari"): _SAIU_2025, ("2024/25", "Voska Sport"): _SAIU_2025,
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
# observação a mais na linha da classificação: (temporada, clube) -> texto (com o motivo e a fonte)
_VARDAR_2011 = ("caiu em campo (11º; RSSSF, fyrom2011.html: \"Relegated\") e ficou na 1ª divisão com a vaga do Miravci, "
                "comprada por fusão (RSSSF: \"Miravci sold their place to Vardar through a complicated merger procedure\"); "
                "fica sem a marca de rebaixado (fusão não é queda: D-18, regra PE-T5; decisão do Guilherme de 24/12/2026)")
OBS_LINHA: dict[tuple, str] = {("2010/11", "Vardar"): _VARDAR_2011}
# temporadas em que "rebaixado" é a marca da Wikipédia
REBAIXADOS_PELA_MARCA: set = set()
# a linha da tabela publicada (a da Wikipédia) no lugar dos números dos jogos: temporada -> (clubes, motivo)
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {
    "1995/96": ({"Pobeda (1941)", "Tikvesh"}, "a da Wikipédia; a da RSSSF dá as mesmas vitórias, empates e derrotas e "
                                               "outros gols"),
}
_PERDEU_2010 = ("excluído em 2009/10: perdeu todos os pontos das rodadas 1 a 11 (RSSSF, fyrom2010.html: \"they forfeited "
                "all their points gained in rounds 1-11\"; a tabela da Wikipédia dá os pontos de campo); os jogos "
                "continuam valendo para os adversários")
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {("2009/10", "Makedonija G.P."): (0, _PERDEU_2010),
                                                 ("2009/10", "Sloga Jugomagnat"): (0, _PERDEU_2010)}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {
    "2009/10": {"Milano Kumanovë": (9, "9º, à frente dos dois excluídos (RSSSF, fyrom2010.html, que os dá sem posição; o "
                                       "Milano foi à barragem do 9º lugar)")},
}
# clube sem nenhum jogo valendo (todos anulados) que fica no fim da classificação, sem números: temporada -> (clube, motivo)
SEM_NUMEROS_FIM: dict[str, tuple[str, str]] = {
    "2009/10": ("Pobeda (1941)", "excluído depois da 28ª rodada, com todos os resultados anulados (RSSSF: \"record at "
                                 "exclusion: 26 8 4 14 29-41 25\")"),
}
EXPLICACOES: dict[str, list[str]] = {
    "1993/94": ["a matriz da Wikipédia dá ao Sileks 55 gols pró e ao Borec 42 contra; as duas tabelas publicadas (iguais "
                "entre si, e com a soma dos gols fechando) dão 56 e 43: um gol a mais num jogo entre os dois, sem 3ª fonte "
                "jogo a jogo (a RSSSF só tem a tabela). A classificação fica com os números publicados"],
    "1995/96": ["as duas tabelas publicadas diferem entre si nos gols (Sileks, Pobeda, Makedonija G.P., Tikvesh, Rudar "
                "Probištip e Osogovo) e diferem da matriz da Wikipédia: nas tabelas, o Pobeda tem 2 vitórias a menos e 2 "
                "empates a mais, e o Sloga Jugomagnat e o Tikvesh, 1 derrota a menos e 1 empate a mais; sem 3ª fonte jogo a "
                "jogo (a RSSSF só tem a tabela). A classificação fica com os números publicados (os da Wikipédia para o "
                "Pobeda e o Tikvesh, cujas vitórias, empates e derrotas as duas tabelas dão iguais)"],
    "1997/98": ["o Borec (28-30) e o Cementarnica 55 (28-32) têm nas duas tabelas um gol a mais que nos jogos (27-30 e "
                "28-31), em que a matriz e as rodadas da RSSSF concordam (Cementarnica 3-0 Borec na 2ª rodada; a tabela da "
                "RSSSF marca os dois números com dúvida, \"[28-31?]\" e \"[29-32?]\"): a classificação fica com os "
                "números publicados"],
    "2008/09": ["o Bashkimi (1947) foi dissolvido antes do início (RSSSF, fyrom09.html: \"Baškimi (Kumanovo) were "
                "dissolved\"): a liga teve 11 clubes, em três turnos (30 jogos cada)"],
    "2010/11": ["o Vardar caiu em campo (11º; RSSSF: \"Relegated\") e ficou na 1ª divisão com a vaga do Miravci, que subiu "
                "da 2ª e a vendeu por uma fusão (RSSSF, fyrom2011.html: \"Miravci sold their place to Vardar through a "
                "complicated merger procedure\"); fica sem a marca de rebaixado, com a observação na linha dele (fusão "
                "não é queda: D-18, regra PE-T5; decisão do Guilherme de 24/12/2026)"],
    "2019/20": ["temporada parada depois da 23ª rodada (de 36) pela covid-19 e encerrada em 04/06/2020, sem campeão (RSSSF) e "
                "sem rebaixamento; segundo a Wikipédia, a federação deu o título ao Vardar (12 títulos na Wikipédia, 11 na "
                "RSSSF); fica como na RSSSF (escopo A, Guilherme, 23/12/2026)"],
    "2025/26": ["a liga de 2026/27 tem 10 clubes: caíram o 10º, o 11º e o 12º (Makedonija G.P., Rabotnički e Shkupi) e os dois "
                "que perderam a barragem (Pelister e AP Brera Strumica; RSSSF, nmkd2026.html: \"AP Brera (Strumica) and "
                "Pelister (Bitola) relegated\")"],
}
# temporada interrompida (INTERROMPIDA, em edicoes.py): o que houve, para o formato da edição
INTERROMPIDA_TEXTO = {
    "2019/20": ("parado em março de 2020, depois da 23ª rodada (de 36), pela pandemia de covid-19; a RSSSF dá a tabela "
                "daquele momento (\"table at abandonment\"), sem campeão e sem rebaixamento"),
}
# temporada interrompida com o campeão declarado (o 1º da tabela): temporada -> o que diz a fonte
CAMPEAO_DECLARADO: dict[str, str] = {}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
# jogo da matriz (antes do ogol) que valeu derrota para os dois: (temporada, mandante, visitante) -> motivo e fonte
MATRIZ_DOIS: dict[tuple, str] = {}
# clube que desistiu antes do início, com os jogos no calendário do ogol ("ANU"): temporada -> (clube, código do ogol, motivo,
# os ids que ficaram fora)
DESISTIU_ANTES: dict[str, tuple] = {
    "2022/23": ("Renova", "9799", "desistiu antes do início da temporada, por problemas financeiros (RSSSF, nmkd2023.html: "
                                  "\"Renova withdrew before the start of the season for financial reasons\"); a liga ficou "
                                  "com 11 clubes", []),
}
# jogo do ogol que fica fora (cópia de outro): id -> motivo
IGNORA_OGOL: dict[str, str] = {
    i: f"o ogol repete sem a fase (às 10:00) o jogo {r} da 19ª rodada, de 19/02/2017 (o mesmo par e o mesmo placar)"
    for i, r in (("5321129", "5322143"), ("5321130", "5322144"), ("5321131", "5322145"), ("5321132", "5322146"),
                 ("5321133", "5322147"))}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}
# a observação da edição
EDICAO_NOTA: dict[str, str] = {
    "2019/20": ("sem campeão, como na RSSSF (fyromchamp.html: \"season not finished\"; nmkd2020.html: \"table at "
                "abandonment\", descrita como \"frozen\" em 26/06/2020); segundo a Wikipédia (o artigo da temporada, a lista "
                "de campeões e o da liga), a federação deu o título ao Vardar; o Sileks foi à Liga dos Campeões, porque o "
                "Vardar não tinha a licença da UEFA (RSSSF)"),
    "2010/11": ("o Vardar caiu em campo (11º) e ficou na 1ª divisão com a vaga do Miravci, comprada por fusão (RSSSF, "
                "fyrom2011.html); sem a marca de rebaixado (decisão do Guilherme de 24/12/2026)"),
}
# jogos anulados que ficam fora do pacote, como na tabela oficial (o placar em itálico na matriz da Wikipédia): temporada
# -> o que houve e a fonte
ANULADOS_FORA: dict[str, str] = {
    "1997/98": ("o Bregalnica Štip foi tirado do campeonato depois da 19ª rodada, por não ter ido ao jogo com o Sloga "
                "Jugomagnat, e os jogos dele desde a 14ª rodada foram anulados (Wikipédia: \"Their matches from round 14 "
                "were annulled\"; RSSSF, fyrom98.html: \"Bregalnica removed from the championship; its matches from round "
                "14 onwards annulled\")"),
    "2009/10": ("o Makedonija G.P. e o Sloga Jugomagnat foram excluídos por não irem a dois jogos seguidos, com os jogos das "
                "rodadas 12 e 13 anulados e os pontos das rodadas 1 a 11 perdidos; o Pobeda foi excluído depois da 28ª "
                "rodada, com todos os resultados anulados (RSSSF, fyrom2010.html; Wikipédia: \"Matches expunged after the "
                "suspension and expulsion of Makedonija, Sloga Jugomagnat and Pobeda\")"),
}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas da Wikipédia das temporadas, quando é outro que o de hoje
EPOCAS: dict[str, list[tuple[str, str, str]]] = {}

COMPETICAO = {
    "slug": "mkd-1", "nome": "Campeonato Macedônio", "nome_curto": "Macedônio", "tipo": "liga", "nivel": 1,
    "pais": "MKD", "pais_nome": "Macedônia do Norte", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Macedônio", "menu_painel": "Macedônia do Norte · 1ª divisão",
    "do_painel": "do Campeonato Macedônio", "o_painel": "o Campeonato Macedônio",
    "observacao": "A Prva Liga da Macedônia (do Norte, desde 2019) independente, desde 1992/93. O campeonato macedônio "
                  "de antes, a liga da república iugoslava, era regional (a liga nacional da época é a iugoslava).",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
LIGA = list(TEMPORADAS)


SEM_PONTO_0A0: set = set()


def pontos(t: str) -> tuple:
    if t in SEM_PONTO_0A0:
        return (2, 1, 0, 30)
    return TRES if ano_inicio(t) >= 1994 else DOIS   # 2 pontos por vitória em 1992/93 e 1993/94, 3 desde 1994/95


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
        c = clubes.link(alvo, nome, t) if alvo else None
        c = LINK_TEMPORADA.get((t, c), c)
        c = c or clubes.link(vis.get((nome or "").strip()), nome, t)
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
            x["pk"] = (pw, pl_) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + (pw or 0) + (pl_ or 0)
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"])
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos, anulados = [], []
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
        notas = {(a, b): re.split(r"\|\s*[\w ]+=", v)[0].strip()
                 for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        for k_, v_ in notas_efn.items():
            notas.setdefault(k_, v_)
        jogos = []
        # (o placar em itálico é o jogo anulado nas temporadas de ANULADOS_FORA: "''2–1''<sup>2</sup>", "''1–0''")
        italico = set(re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*''", bloco)) if t in ANULADOS_FORA else set()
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
                (anulados if (a, b) in italico else jogos).append(
                    {"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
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
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho, "anulados": anulados}


def hora_ogol(t: str, lista: list) -> list:
    """A hora do ogol, que vem no horário de Brasília, na hora local (PE-T1, 24/12/2026; fuso.hora_local). A que
    cai depois da meia-noite, no dia seguinte, fica sem hora (como no rus-1): é a que o ogol dá ao jogo sem horário (da
    meia-noite às 4 da manhã na hora local; nenhum jogo começa nessa hora). A data não muda aqui; em 2005/06 e 2006/07
    a certa é a do dia seguinte, a da RSSSF, e ela entra em carregar_ogol (DIA_SEGUINTE_RSSSF, 25/12/2026)."""
    res, n, cedo = [], 0, 0
    for o in lista:
        if isinstance(o, dict) and o.get("hora"):
            # (só os jogos com placar entram na conta do aviso; os sem placar não vão para o pacote)
            jogado = o.get("gols_mandante") is not None and o.get("resultado") not in ("ADI", "ANU", "DA")
            if mudou_dia(o.get("data"), o["hora"], "ogol", "mkd-1"):
                n += jogado
                o = dict(o, hora=None, _hora_desconhecida=True)   # (a data pode ser o dia seguinte: DIA_SEGUINTE_RSSSF)
            else:
                h = hora_local(o.get("data"), o["hora"], "ogol", "mkd-1")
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


# observação a mais no jogo do ogol: id -> texto (25/12/2026: os 4 jogos de 15/03/2026 às 10:00, a hora que o ogol dá
# como 06:00 de Brasília, fora do padrão das outras rodadas; o transfermarkt, gesamtspielplan_2025.html, dá outra hora e,
# em dois, outro dia; sem uma 3ª fonte, fica o ogol)
OBS_OGOL: dict[str, str] = {
    "12108987": "o transfermarkt dá 14/03/2026 às 12:00; fica o ogol (15/03 às 10:00), falta uma 3ª fonte",
    "12108985": "o transfermarkt dá 14/03/2026 às 14:30; fica o ogol (15/03 às 10:00), falta uma 3ª fonte",
    "12108990": "o transfermarkt dá a hora 12:00; fica o ogol (10:00), falta uma 3ª fonte",
    "12108986": "o transfermarkt dá a hora 14:30; fica o ogol (10:00), falta uma 3ª fonte",
}
DIA_SEGUINTE_MINIMO = 20   # (DIA_SEGUINTE_RSSSF: o mínimo de jogos com a hora desconhecida casados com a RSSSF)


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in hora_ogol(t, json.loads((DADOS / "ogol" / f"mkd1_{t.replace('/', '-')}.json").read_text(encoding="utf-8"))):
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2019/20 (23 a 33)
        if str(o["id"]) in PLACAR_ADI_OGOL:
            gm_, gv_, motivo_ = PLACAR_ADI_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): fica {gm_}-{gv_} ({motivo_})")
            o = dict(o, gols_mandante=gm_, gols_visitante=gv_, resultado=f"{gm_}-{gv_}")
        anu_jogo = o["resultado"] == "ANU" and not (t in INTERROMPIDA and (o.get("rodada") or 0) > RODADA_INTERROMPIDA[t])
        try:   # (o ogol dá "0000-00-00" aos jogos sem data: 1995/96)
            date.fromisoformat(o["data"] or "")
        except ValueError:
            o = dict(o, data=None, hora=None)
        if t in DESISTIU_ANTES and DESISTIU_ANTES[t][1] in (o["mandante_id"], o["visitante_id"]):
            DESISTIU_ANTES[t][3].append(o["id"])   # (o clube que desistiu antes do início: os jogos dele não houve)
            continue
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
                    "especial": None, "obs": "; ".join(x for x in (OBS_OGOL.get(str(o["id"]), ""), (ob if corr else ""),
                                                                   (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""))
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
        if j["ogol"].get("_hora_desconhecida"):   # (DIA_SEGUINTE_RSSSF)
            seguinte = (date.fromisoformat(j["data"]) + timedelta(days=1)).isoformat()
            j["_desc_rs"] = "seguinte" if d_rs == seguinte else "igual" if d_rs == j["data"] else "outra"
    # DIA_SEGUINTE_RSSSF (25/12/2026, achado da PE-T1): o jogo com a hora desconhecida do ogol (19:00 a 22:00 de
    # Brasília, a meia-noite local do dia seguinte) tem, em parte das temporadas, a data 1 dia antes. Fica o dia
    # seguinte, o da RSSSF (a data da rodada da página e o horário do próprio ogol, passado para a hora local, concordam),
    # só nos jogos em que a RSSSF dá o dia seguinte e só na temporada em que ela o dá em 95% ou mais dos jogos com a
    # hora desconhecida casados com ela (mínimo de 20), como na PE-55. Nas outras, a data do ogol fica.
    desc = Counter(j["_desc_rs"] for j in res if j.get("_desc_rs"))
    vale = desc["seguinte"] >= DIA_SEGUINTE_MINIMO and desc["seguinte"] >= 0.95 * (desc["seguinte"] + desc["igual"])
    if desc:
        OGOL_AVISOS[t].append(f"jogos com a hora desconhecida do ogol casados com a RSSSF: {desc['seguinte']} com o dia "
                              f"seguinte na RSSSF, {desc['igual']} com o mesmo dia, {desc['outra']} com outro dia"
                              + (": a data fica a da RSSSF, o dia seguinte, nos " + str(desc["seguinte"]) if vale else
                                 ": a data do ogol fica (a RSSSF não confirma o dia seguinte em 95% deles)"))
    for j in res:
        if vale and j.get("_desc_rs") == "seguinte":
            d0 = date.fromisoformat(j["data"])
            j["obs"] = "; ".join(x for x in (j["obs"], f"data da RSSSF, o dia seguinte; o ogol dá {d0.day:02d}/"
                                             f"{d0.month:02d}/{d0.year} com a hora desconhecida (a meia-noite local do "
                                             f"dia seguinte, vista de Brasília)") if x)
            j["data_ogol_dia"], j["data"] = j["data"], j["data_rs"]
            j.pop("data_rs", None)
    return res


def football_data() -> dict[str, list[dict]]:
    """(Sem uso no mkd-1: o football-data não tem a liga macedônia.)"""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "BIH.csv"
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
    for arq in sorted((DADOS / "espn").glob("mkd1_*.json")):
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
    """fyromchamp.html, a parte "Since independence" (até "Number of Wins"): "1992/93 Vardar Skopje", "2021/22 Shkupi-1927
    Skopje", "2022/23 Struga Trim & Lum (Struga)"; "2019/20   season not finished" fica sem campeão."""
    t = texto_rsssf(DADOS / "rsssf" / "fyromchamp.html")
    t = t[t.find("Since independence"):t.find("Number of Wins")]
    res = {}
    for m in re.finditer(r"^(\d{4}/\d{2})\s+(\S.*?)\s*$", t, re.M):
        if "not finished" not in m.group(2):
            res[m.group(1)] = re.sub(r"\s*\(.*?\)$", "", m.group(2)).strip()   # "Struga Trim & Lum (Struga)" -> sem a cidade
    return res


def texto_rsssf(arq: Path) -> str:
    """(As páginas vêm em ASCII, UTF-8 ou windows-1250: "ë" = 0xEB; fyrom02, "š" = 0x9A.)"""
    raw = arq.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        txt = raw.decode("utf-16")
    else:
        try:
            txt = raw.decode("utf-8")
        except UnicodeDecodeError:
            txt = raw.decode("cp1250")
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "")


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF (rsssf_nome em edicoes.py): a página da temporada (que traz depois a copa e as divisões
    de baixo)."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return None
    return texto_rsssf(arq), rsssf_url(t)


# nomes curtos das páginas de temporada da RSSSF que o cadastro não reconhece sozinho
RSSSF_APELIDOS: dict[str, str] = {}


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """As datas das rodadas da RSSSF na era do ogol (desde 2002/03), para conferir as do ogol: [(clubes, clubes, gols,
    gols, data)]; os nomes curtos que o cadastro não resolve sozinho ("Rudar", "Mladost") ficam de fora."""
    if t < OGOL_DESDE:
        return []
    res = []
    for r in rodadas_rsssf(t):
        a, b = nome_rs(r["a"], t), nome_rs(r["b"], t)
        if r["data"] and a and b:
            res.append((a, b, r["gm"], r["gv"], r["data"]))
    return res


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    return RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(sem_pontos(s), t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """(Sem uso no mkd-1: os W.O. vêm do ogol, das notas da matriz da Wikipédia e das rodadas da RSSSF.)"""
    return []


# ------------------------------------------------------------------ rodadas da RSSSF
MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# o trecho da liga na página da temporada (as páginas trazem também a copa, a 2ª divisão e as barragens com ela):
# temporada -> (começo, fim). Por padrão, da 1ª tabela ("Final Table:", "Table:", "Table at abandonment:") até a 1ª seção
# que não é da liga (os artilheiros, a barragem, a copa, a 2ª divisão)
RS_TRECHO = {
    "2001/02": (r"^Table:", r"^Cup\b"),   # (os artilheiros vêm antes da 2ª fase, que é da liga)
}
RS_INICIO = r"^(Final Table:|Table:|Table at abandonment:|Regular Stage\s*$)"
RS_FIM = (r"(?i)^(cups?\b|kup\b|promotion/relegation|promotion playoff|relegation playoff|relegation tie|topscorers?:|"
          r"vtora|second level|second division|second league|link to full|quarterfinals|first legs|promoted:)")
# títulos de seção que não mudam a fase (as tabelas e as notas dentro da liga)
RS_SECAO_NAO = r"(?i)^(initial|final table|table|halfway|regular stage \||nb\b|promoted|relegated)"
# as rodadas cuja data da RSSSF ficou fora (fora da sequência): temporada -> {rodada}
RS_DATA_FORA: dict[str, set] = defaultdict(set)


def _data_rs(txt: str | None, t: str) -> str | None:
    """"Aug 22" -> "1997-08-22" (de julho em diante, o ano de início da temporada); "21.10.1995." -> "1995-10-21"; "Aug
    9,10", "Feb 28, Mar 1" e as datas com "?" ficam sem data (a RSSSF dá os dias da rodada, não o do jogo)."""
    m = re.match(r"^\s*(\d{1,2})\.(\d{1,2})\.(\d{4})\.?\s*$", txt or "")
    if m:
        return f"{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
    m = re.match(r"^\s*([A-Z][a-z]{2}) (\d{1,2})\s*$", txt or "")
    if not m or m.group(1) not in MESES:
        return None
    mes = MESES[m.group(1)]
    return f"{ano_inicio(t) if mes >= 7 else ano_inicio(t) + 1}-{mes:02d}-{int(m.group(2)):02d}"


# as três formas de linha de jogo nas páginas: "Olimpik       - Travnik         1-1" (e "0 - 1"), "Sloboda-Lukavac\t\t1:1"
# (1995/96 e 1996/97) e "Velež             2-1 Čelik"
_JOGO_A = re.compile(r"^(\S.*?)\s+-\s+(\S.*?)\s+(\d+)\s*-\s*(\d+)\b\s*(.*)$")
_JOGO_B = re.compile(r"^(\S.*?)\s*-\s*(\S.*?)\s+(\d+)\s*:\s*(\d+)\b\s*(.*)$")
_JOGO_C = re.compile(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)\s*(\[.*|\(.*)?$")


def rodadas_rsssf(t: str, trecho: tuple | None = None) -> list[dict]:
    """Os jogos da liga, rodada a rodada, na página da temporada da RSSSF (o trecho de RS_TRECHO): "Round 3 [Aug 22]",
    "Round 1" seguido de "[Aug 7]", ou "1.\t21.10.1995." (1995/96 e 1996/97), e as linhas de jogo nas três formas. A seção
    é a última linha de título antes do jogo (os grupos de 2001/02). Os autores dos gols (a linha de baixo, recuada, entre
    colchetes, às vezes em duas linhas) ficam em "gols_txt"; o W.O. ("Sileks  awd Cementarnica  [awarded 3-0; ...]") vira
    o jogo com o placar dado."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    ini, fim = trecho or RS_TRECHO.get(t, (RS_INICIO, RS_FIM))
    res, secao, rodada, data, dentro = [], "", None, None, ini is None
    ult = aberto = None   # o último jogo lido (os autores vêm na linha de baixo) e o de autores em duas linhas
    for l in pg[0].split("\n"):
        st = l.strip()
        if not st:
            continue
        if not dentro:
            dentro = bool(re.search(ini, l))
            continue
        if fim and re.search(fim, l):
            break
        if aberto is not None and not l[:1].isspace():   # (os autores sem o "]" no fim: "[Simoski 14; Blesing 499")
            aberto = None
        if aberto is not None:   # (a continuação dos autores: "   Igor Momirovski 34, Donev 78]")
            aberto["gols_txt"] += " " + st
            if "]" in st:
                aberto = None
            continue
        if l[:2].isspace() and st.startswith("["):   # os autores dos gols do jogo de cima
            if ult is not None and ult.get("gols_txt") is None:
                ult["gols_txt"] = st
                if "]" not in st:
                    aberto = ult
            ult = None
            continue
        ult = None
        # ("21.\t" com a data na linha de baixo: 1996/97)
        m = (re.match(r"^Rp?ound (\d+)\s*(?:\[(.*?)\])?", st) or   # ("Rpound 17": 2013/14)
             re.match(r"^(\d+)\.\s+(\d{1,2}\.\d{1,2}\.\d{4})\.?\s*$", st) or re.match(r"^(\d+)\.()\s*$", st))
        if m:
            rodada, data = int(m.group(1)), _data_rs(m.group(2), t)
            continue
        m = re.match(r"^(\d{1,2}\.\d{1,2}\.\d{4})\.?\s*$", st)
        if m:   # "16.04.1997.": a data dos jogos de baixo
            data = _data_rs(m.group(1), t)
            continue
        m = re.match(r"^\[([^\]]*)\]\s*$", st)
        if m:   # "[Aug 7]": a data dos jogos de baixo
            data = _data_rs(m.group(1), t)
            continue
        if (re.match(r"^-?\d*\.", st) or re.search(r"\d+\s+\d+\s+\d+\s+\d+\s+\d+\s*-\s*\d+", st)
                or l[:2].isspace() and st.startswith("[")):
            continue   # (linha de tabela e autores dos gols)
        nota = None
        if re.search(r"(?i)award|\bawd\b", l):
            nota = "awarded"
        w_ = re.match(r"^(\S.*?)\s+awd\s+(\S.*?)\s*\[.*?award\w*\s+(\d+)\s*-\s*(\d+)(.*)$", st)
        if w_:   # (W.O. com o placar dado na nota: o jogo, com o resto da nota)
            st = f"{w_.group(1)}  {w_.group(3)}-{w_.group(4)} {w_.group(2)}  [{w_.group(5).strip(' ;]')}]"
        mo = re.search(r"(?i)originally\s+(\d+)\s*[:-]\s*(\d+)", l)
        m = _JOGO_A.match(st) or _JOGO_B.match(st)
        if m:
            a, b, gm, gv, resto = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        else:
            m = _JOGO_C.match(st)
            if not m:
                if (not re.search(r"\d", st) and len(st) <= 70 and not re.match(r"^[-=_ ]+$", st)
                        and not re.match(RS_SECAO_NAO, st)):
                    secao = st
                continue
            a, gm, gv, b, resto = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        notas = re.findall(r"\[([^\]]*)\]?", resto or "")
        d_jogo = next((_data_rs(n, t) for n in notas if _data_rs(n, t)), None)
        res.append({"secao": secao, "rodada": rodada, "data": d_jogo or data, "a": a.strip(" -"), "b": b.strip(" -"),
                    "gm": int(gm), "gv": int(gv),
                    "nota": "; ".join(x for x in ([nota] + [n.strip() for n in notas if not _data_rs(n, t)]
                                                  + ([f"originally {mo.group(1)}-{mo.group(2)}"] if mo else [])) if x)
                    or None, "gols_txt": None})
        ult = res[-1]
    # a data da rodada fora da sequência (mais de 7 dias antes da última rodada com data boa: 2002/03, as rodadas 23 a 25
    # com "Mar 9", "Mar 13" e "Mar 20" depois da 22ª em "Apr 6"): erro de digitação, a rodada fica sem data
    # (seção a seção: em 2001/02, as rodadas dos grupos finais recomeçam em 1)
    for sec in dict.fromkeys(r["secao"] for r in res):
        boa = None
        for rod in sorted({r["rodada"] for r in res if r["rodada"] and r["secao"] == sec}):
            ds = sorted(r["data"] for r in res if r["rodada"] == rod and r["secao"] == sec and r["data"])
            if not ds:
                continue
            if boa and date.fromisoformat(ds[-1]) < date.fromisoformat(boa) - timedelta(days=7):
                for r in res:
                    if r["rodada"] == rod and r["secao"] == sec:
                        r["data"] = None
                RS_DATA_FORA[t].add(rod)
                continue
            boa = ds[len(ds) // 2]
    return res


def autores_rs(r: dict) -> tuple | None:
    """Os autores dos gols de um jogo da RSSSF ("[Zaharievski 21pen, Spasovski 33; Petkov 86]": antes do ";", os do
    mandante; sem ";", de quem marcou), cada gol (jogador, minuto, acréscimo, tipo). None se a conta não fecha com o
    placar. (Copiado de coleta/isl-1/rsssf_isl.py, autores; aceita "67og" e "90+2".)"""
    gm, gv = r["gm"], r["gv"]
    corpo = re.sub(r"^\[|\]\s*$", "", (r.get("gols_txt") or "").strip()).strip()
    if not corpo or "]" in corpo or "[" in corpo:
        return None
    lados = [x.strip() for x in corpo.split(";")]
    if len(lados) == 1:
        if gm and gv:
            return None
        lados = [lados[0], ""] if gm else ["", lados[0]]
    if len(lados) != 2:
        return None
    res = []
    for lado in lados:
        gols, nome = [], None
        for tok in [x.strip() for x in lado.split(",") if x.strip()]:
            mo = re.match(r"(?i)^(og|o\.g\.|own goal)\s*(\d+)?(?:\+(\d+))?'?$", tok)
            if mo:   # gol contra sem o nome ("og", "og 34")
                gols.append((None, int(mo.group(2)) if mo.group(2) else None, int(mo.group(3)) if mo.group(3) else None,
                             "contra"))
                continue
            mm = re.match(r"^([^\d()]+?)\s*\((\d)\)$", tok)
            if mm:   # "Georgiev (2)"
                gols += [(mm.group(1).strip(), None, None, "normal")] * int(mm.group(2))
                nome = mm.group(1).strip()
                continue
            m = re.match(r"^(.*?)\s*(\d+)(?:\+(\d*))?\s*'?\s*(pen|p|og|o\.g\.)?\.?$", tok, re.I)
            if not m:   # jogador sem minuto
                mp = re.match(r"^([^\d\[\]()]+?)(pen|og)?$", tok)
                if not mp:
                    return None
                tipo = {"pen": "penalti", "og": "contra"}.get(mp.group(2) or "", "normal")
                gols.append((mp.group(1).strip(), None, None, tipo))
                nome = mp.group(1).strip()
                continue
            if m.group(1):
                nome = m.group(1).strip()
            if not nome or re.search(r"\d", nome):
                return None
            if int(m.group(2)) > 130:   # (minuto impossível: erro de digitação, "Blesing 499")
                return None
            tipo = {"pen": "penalti", "p": "penalti", "og": "contra", "o.g.": "contra"}.get((m.group(4) or "").lower(), "normal")
            gols.append((nome, int(m.group(2)), int(m.group(3)) if m.group(3) else None, tipo))
        res.append(gols)
    if (len(res[0]), len(res[1])) != (gm, gv):
        return None
    return res[0], res[1]


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Radnicki K", "Hajduk K", "Obilic B", "OFK") entre os clubes da temporada: o do cadastro, ou
    os clubes cujo nome (com a cidade) tem as palavras dele no começo das palavras, na ordem."""
    c = nome_rs_1(nome, t)
    n = clubes._normal(nome).split()
    res = {c} if c in cs else set()   # (e os outros do mesmo começo: "Mladost" é o Lučani na IA e o Bački Jarak na IB)
    for c in cs:
        alvo = clubes._normal(f"{c} {clubes.CLUBES[c][0]}").split()
        k = 0
        for w in alvo:
            if k < len(n) and w.startswith(n[k]):
                k += 1
        if n and k == len(n) and alvo[0].startswith(n[0]):
            res.add(c)
    return res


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

    fases_t = {e["fase"] for e in etapas}

    def fase_da(r):
        """2001/02: a seção da RSSSF dá a fase ("Championship Group (Play-off)", "Relegation Group (play-out)"); antes
        delas, a fase regular."""
        if fases_t <= {"Liga"}:
            return None
        s_ = r["secao"].lower()
        return ("Grupo do título" if "championship" in s_ else "Grupo de rebaixamento" if "relegation" in s_ else
                "Fase regular")

    def liga_da(r):
        return None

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
    if RS_DATA_FORA.get(t):
        ocorr.append(f"rodadas da RSSSF com a data fora da sequência (mais de 7 dias antes da rodada anterior), que ficam "
                     f"sem data: {', '.join(map(str, sorted(RS_DATA_FORA[t])))}")
    total = sum(len(e["jogos"]) for e in etapas)
    casados = sum(1 for e in etapas for j in e["jogos"] if j.get("_rs"))
    sem = [r for r in rs if not r.get("_j")]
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
    return t


def ordenar(t, ajuste, criterio, jogos, pts) -> list[str]:
    def p(c):
        return t[c][6] + t[c][7] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, *_ = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        if criterio == "vitorias":   # 1992 a 1993/94, 2002/03 e 2008/09: o número de vitórias antes do saldo
            return (-v, -(gp - gc), -gp)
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
    p = pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)
    if len(pts) > 3:   # os 0-0 que a tabela da Wikipédia não conta (SEM_PONTO_0A0): empates sem ponto
        e += pts[3] - (v + e + d)
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], p]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
# linha de tabela da RSSSF: " 1.Maribor   36  22  8  6  70-35  74" (o leitor veio do ukr-1 e do isr-1: aceita o grupo na
# frente e a coluna do saldo antes dos pontos)
# (o grupo na frente da 1ª linha; "_7": o empate decidido no confronto direto)
LINHA_TAB = re.compile(r"^\s*(?:([A-Z]):\s+)?_?(?:(\d+)(?:\.\s*|\s+))?(\S.*?[^\s.])[.\s]+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*"
                       r"[:-]\s*(\d+)\s+(?:(?:[+-]\s*\d+|0)\s+(?=-?\d+\b))?(-?\d+)(?:\s.*)?$")


def tabelas_rsssf(t: str) -> list[list[dict]]:
    """As tabelas da temporada na RSSSF, na ordem da página (a 1ª é a da liga ou a da fase regular; nos anos de dois
    grupos, os grupos; nas páginas de temporada, depois vêm o play-off, o play-out e as divisões de baixo)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, linhas = [], []
    for l in pg[0].split("\n"):
        m = LINHA_TAB.match(l.replace("\t", " "))
        if m:
            grupo, pos, nome, j, v, e, d, gp, gc, p = m.groups()
            if grupo and linhas:   # 1992: o grupo B começa logo depois do A
                res.append(linhas)
                linhas = []
            linhas.append({"posicao": int(pos) if pos else len(linhas) + 1, "nome": nome.strip(" ."), "jogos": int(j),
                           "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                           "gols_contra": int(gc), "pontos": int(p)})
        elif linhas and l.strip() and not re.match(r"^[-_=\s]+$", l):   # (" - - - -": a zona do play-off)
            res.append(linhas)
            linhas = []
    if linhas:
        res.append(linhas)
    return res


def tabela_rsssf(t: str) -> tuple[list[dict], str] | None:
    """A primeira tabela da temporada na RSSSF (a da liga ou a da fase regular)."""
    tbs = tabelas_rsssf(t)
    return (tbs[0], pagina_rsssf(t)[1]) if tbs else None


def sem_cadastro(t: str, tbs: list[dict]) -> None:
    for tb in tbs:
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")


def fora_do_campeonato(tb: dict) -> bool:
    """Tabela de outra competição no mesmo artigo: a 2ª divisão, as barragens de acesso e rebaixamento ("relegation
    play-offs", "promotion") e a tabela do confronto direto ("Head-to-head table")."""
    return bool(re.search(r"(?i)second league|vtora|promotion|qualification|relegation play-?offs?\b|^play-offs\b",
                          " / ".join(tb["caminho"] or []))
                or re.search(r"(?i)head-to-head", tb["params"].get("title", "")))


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
FASES_WIKI = [("group a", ("Primeira fase", "Grupo A")), ("group b", ("Primeira fase", "Grupo B")),
              ("7-10 group", ("Grupo intermediário", None)),
              ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None)),
              ("first stage", ("Fase regular", None)), ("first round", ("Fase regular", None)),
              ("regular season", ("Fase regular", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {}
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
# (2014/15: o ogol só tem as rodadas 1 a 18 da fase regular, 90 de 162 jogos; 2015/16: a fase regular em três turnos, que a
# separação pelo par mandante x visitante não aceita; a base é a matriz, com as datas do ogol)
MATRIZ_COM_DATAS_OGOL: set = set(GRUPOS) | {"2014/15", "2015/16"}
# (2001/02: os grupos finais levam só os jogos da fase regular entre os clubes do mesmo grupo; RSSSF: "Initial
# (Head-to-Head First Stage) Records")
LEVA_SO_DO_GRUPO: set = {"2001/02"}
# a classificação final com os números das tabelas publicadas da última fase (D-74; item 3 do parecer da revisão de
# 26/12/2026, o modelo do arm-1): 2001/02, em que os grupos do título e de rebaixamento levam só os jogos da fase regular
# entre os 6 de cada grupo (LEVA_SO_DO_GRUPO); a soma das fases dava 32 jogos e ajustes de -4 a -31 pontos
ULTIMA_FASE: dict[str, tuple] = {"2001/02": ("Grupo do título", "Grupo de rebaixamento")}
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
        ordem = list(dict.fromkeys(ordem + [x["clube"] for e in etapas for x in e["tb"]["ativos"]]))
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
                           r"fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive)|would not travel|refused")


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
                   + ("com a metade dos pontos da fase regular (arredondada para cima)" if t in METADE else
                      "com os pontos da fase regular"))
    else:
        formato = "fase regular em turno e returno; depois, um grupo final em turno e returno"
    if fixos:
        formato += "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ quadros e fichas da Wikipédia (1994/95 e play-offs)
def _data_wiki(s: str) -> str | None:
    try:
        return datetime.strptime(limpar(s).strip(), "%d %B %Y").date().isoformat()
    except ValueError:
        return None


def _clube_link(W: dict, cel: str) -> tuple[str | None, str]:
    """"'''[[FK Vardar|Vardar]]'''" -> (chave, "Vardar")."""
    m = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", cel)
    if not m:
        return None, limpar(cel)
    nome = (m.group(2) or m.group(1)).strip()
    return W["ident"](m.group(1).strip(), nome), nome


def quadros(W: dict) -> list[dict]:
    """Os quadros de resultados com data ("{|width=100% cellspacing=1": a linha "|15 July 1994" e as linhas
    "|align=right|'''[[A|a]]'''||align=center|'''3–1'''||'''[[B|b]]'''"): [{m, v, gm, gv, data, secao}]. Placar sem
    número ("n.p.": não jogado) fica de fora, com o par em "nao_jogados"."""
    txt, res = W["texto"], []
    for mq in re.finditer(r"\{\|\s*width=100%\s*cellspacing=1", txt):
        fim = txt.find("\n|}", mq.start())
        data = None
        pos = mq.start()
        for l in txt[mq.start():fim].split("\n"):
            pos += len(l) + 1
            d = re.match(r"^\|\s*(\d{1,2} [A-Z][a-z]+ \d{4})\s*$", l)
            if d:
                data = _data_wiki(d.group(1))
                continue
            j = re.match(r"^\|\s*align=right\|(.*?)\|\|\s*align=center\|(.*?)\|\|(.*)$", l)
            if not j:
                continue
            (m, nm), (v, nv) = _clube_link(W, j.group(1)), _clube_link(W, j.group(3))
            pl = re.search(r"(\d+)\s*[–-]\s*(\d+)", limpar(j.group(2)))
            res.append({"m": m, "v": v, "nm": nm, "nv": nv, "gm": int(pl.group(1)) if pl else None,
                        "gv": int(pl.group(2)) if pl else None, "data": data, "secao": W["caminho"](pos),
                        "nota": None if pl else limpar(j.group(2))})
    return res


def _gols_ficha(s: str) -> list[tuple[str, int | None, int | None, str]] | None:
    """Os gols de um lado da ficha ("[[Hadis Zubanović|Zubanović]] {{goal|90}}<br>Filipović {{goal|34||41}}"): [(jogador,
    minuto, acréscimo, tipo)]; o nome do artigo do jogador quando há link. None quando a leitura falha."""
    s = re.sub(r"<!--.*?-->", "", s or "", flags=re.S)
    res = []
    for item in re.split(r"<br\s*/?>|\n", s):
        if not item.strip():
            continue
        g = re.search(r"\{\{\s*goal\s*\|([^{}]*)\}\}", item, flags=re.I)
        if not g:
            return None
        lk = re.search(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]", item[:g.start()])
        # (o marcador de lista "* " antes do nome: 1993/94)
        nome = lk.group(1).strip() if lk else limpar(re.sub(r"\{\{.*?\}\}", "", item[:g.start()])).strip(" *")
        if not nome:
            return None
        partes = [p.strip() for p in g.group(1).split("|")]
        for k in range(0, len(partes), 2):
            mi, ac = minuto(partes[k])
            nota = (partes[k + 1] if k + 1 < len(partes) else "").lower()
            if mi is None:
                return None
            res.append((nome, mi, ac, "contra" if "o.g" in nota or "og" == nota else "penalti" if "pen" in nota else
                        "normal"))
    return res


def fichas(W: dict) -> list[dict]:
    """As fichas ({{football box}}) do artigo: [{m, v, gm, gv, data, hora, estadio, cidade, publico, arbitro, gols, secao}]."""
    txt, res = W["texto"], []
    for mf in re.finditer(r"\{\{\s*football ?box\b", txt, flags=re.I):   # (1993/94: "{{footballbox")
        fim = _fecha(txt, mf.start())
        corpo = txt[mf.start() + 2:fim - 2]
        campo = {}
        for p in re.split(r"\n\s*\|", "\n" + corpo.split("\n", 1)[-1] if "\n" in corpo else corpo):
            if "=" in p:
                k, v = p.split("=", 1)
                campo[k.strip().lower()] = v.strip()
        (m, nm), (v, nv) = _clube_link(W, campo.get("team1", "")), _clube_link(W, campo.get("team2", ""))
        pl = re.match(r"(\d+)\s*[–-]\s*(\d+)", limpar(campo.get("score", "")))
        if not (m and v and pl):
            raise SystemExit(f"ficha sem times ou placar: {campo}")
        gm, gv = int(pl.group(1)), int(pl.group(2))
        gols = [_gols_ficha(campo.get("goals1")), _gols_ficha(campo.get("goals2"))]
        if any(g is None for g in gols) or (len(gols[0]), len(gols[1])) != (gm, gv):
            gols = None
        est = [limpar(x).strip() for x in re.split(r",\s*", campo.get("stadium", ""), maxsplit=1)]
        hora = re.match(r"\s*(\d{1,2}:\d{2})", campo.get("time", ""))
        pub = re.sub(r"[^\d]", "", limpar(campo.get("attendance", "")))
        pk = re.match(r"\s*(\d+)\s*[–-]\s*(\d+)", limpar(campo.get("penaltyscore", "")))
        res.append({"m": m, "v": v, "nm": nm, "nv": nv, "gm": gm, "gv": gv, "data": _data_wiki(campo.get("date", "")),
                    "hora": hora.group(1) if hora else None, "estadio": est[0] or None,
                    "cidade": est[1] if len(est) > 1 and est[1] else None, "publico": int(pub) if pub else None,
                    "arbitro": limpar(campo.get("referee", "")).strip() or None, "gols": gols,
                    "pen": (int(pk.group(1)), int(pk.group(2))) if pk else None,
                    "secao": W["caminho"](mf.start())})
    return res


def jogo_wiki(x: dict, fase: str, grupo, fonte: str, obs: str | None = None) -> dict:
    return {"m": x["m"], "v": x["v"], "nm": x["nm"], "nv": x["nv"], "gm": x["gm"], "gv": x["gv"], "fase": fase, "grupo": grupo,
            "rodada": None, "data": x.get("data"), "hora": x.get("hora"), "fonte": fonte, "fonte_id": None, "especial": None,
            "pen": None, "obs": obs, "estadio": x.get("estadio"), "cidade": x.get("cidade"), "publico": x.get("publico"),
            "arbitro": x.get("arbitro"), "autores_wiki": x.get("gols")}


def conferir_rsssf_jogos(t: str, jogos: list[dict], secoes: list[str], ocorr: list[str], rotulo: str,
                         trecho: tuple | None = None) -> None:
    """Os jogos (dos quadros e fichas da Wikipédia) contra os da RSSSF nas seções dadas: o mesmo par (nos dois mandos) e o
    mesmo placar. Conta os iguais e lista as diferenças (mando invertido, placar)."""
    rs = [r for r in rodadas_rsssf(t, trecho) if not secoes or any(s.lower() in r["secao"].lower() for s in secoes)]
    if not rs:
        return
    cs = {c for j in jogos for c in (j["m"], j["v"])}
    for r in rs:
        r["A"], r["B"] = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
    iguais, inv, dif = 0, [], []
    livres = list(rs)
    for j in jogos:
        r = next((r for r in livres if j["m"] in r["A"] and j["v"] in r["B"] and (r["gm"], r["gv"]) == (j["gm"], j["gv"])), None)
        if r:
            iguais += 1
            livres.remove(r)
            continue
        r = next((r for r in livres if j["v"] in r["A"] and j["m"] in r["B"]), None)
        if r and (r["gv"], r["gm"]) == (j["gm"], j["gv"]):
            inv.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']} (RSSSF: {r['a']} {r['gm']}-{r['gv']} {r['b']})")
            livres.remove(r)
            continue
        r = next((r for r in livres if {j["m"], j["v"]} <= r["A"] | r["B"] and (j["m"] in r["A"] or j["v"] in r["A"])), None)
        if r:
            dif.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']} (RSSSF: {r['a']} {r['gm']}-{r['gv']} {r['b']})")
            livres.remove(r)
    ocorr.append(f"{rotulo}: {iguais} de {len(jogos)} jogos iguais aos da RSSSF (par, mando e placar)"
                 + (f"; mando invertido na RSSSF em {len(inv)} (fica o da Wikipédia, que dá a data): {'; '.join(inv)}"
                    if inv else "")
                 + (f"; placar diferente em {len(dif)}: {'; '.join(dif)}" if dif else "")
                 + (f"; {len(livres)} jogos da RSSSF sem par" if livres else ""))
    if dif:
        ocorr.append(f"{rotulo}: placar diferente entre a Wikipédia e a RSSSF (fica o da Wikipédia; conferir na revisão)")


def _chave_grupo(x: dict, pts) -> tuple:
    p = pub_wiki(x, pts)
    return (x["posicao"], -p[6], -(p[4] - p[5]), -p[4])


def montar_barragem(t: str, W: dict, ocorr: list[str], est: dict) -> None:
    """A barragem entre clubes da própria 1ª divisão (1993/94: o 14º x o 15º), pela ficha da Wikipédia na seção da
    barragem: fase "Desempate", jogo único (empate, pênaltis), fora dos números da liga."""
    secao = BARRAGEM_INTERNA[t]
    fs = [x for x in fichas(W) if secao.lower() in " / ".join(x["secao"] or []).lower()]
    if len(fs) != 1:
        raise SystemExit(f"{t}: a barragem interna sem uma ficha só na seção '{secao}': {len(fs)}")
    x = fs[0]
    j = jogo_wiki(x, "Desempate", None, "Wikipédia (ficha)", "barragem entre o 14º e o 15º da 1ª divisão, jogo único")
    if x.get("pen"):
        j["pen"] = x["pen"]
        j["pen_venc"] = x["m"] if x["pen"][0] > x["pen"][1] else x["v"]
    est["jogos"] = list(est["jogos"]) + [j]   # (a lista da etapa da liga, a da conferência, fica sem ela)
    est["formato"] += "; depois, a barragem entre o 14º e o 15º, em jogo único (empate, pênaltis)"
    ocorr.append(f"barragem (14º x 15º, dentro da 1ª divisão): {x['m']} {x['gm']}-{x['gv']} {x['v']}"
                 + (f", {x['pen'][0]}-{x['pen'][1]} nos pênaltis" if x.get("pen") else "") + " (ficha da Wikipédia)")


def _jogador(cel: str) -> str:
    """"{{flagicon|CRO}} [[Ivan Lendrić]]" -> "Ivan Lendrić"; "[[Luka Juričić (footballer)|Luka Juričić]]" -> "Luka
    Juričić" (o artigo sem a desambiguação)."""
    lk = re.search(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]", cel)
    nome = lk.group(1) if lk else limpar(re.sub(r"\{\{[^{}]*\}\}", "", cel))
    return re.sub(r"\s*\([^)]*\)$", "", nome).strip()


def _tabela_artilheiros(t: str, W: dict) -> list[tuple[str, str | None, int]]:
    """As linhas da tabela "Top goalscorers" do artigo: [(jogador, clube, gols)], com os gols repetidos pelo rowspan."""
    txt = W["texto"]
    m = re.search(r"(?im)^=+\s*top (goal)?scorers\s*=+\s*$", txt)
    if not m:
        return []
    sec = txt[m.end():]
    prox = re.search(r"(?m)^=", sec)
    sec = sec[:prox.start()] if prox else sec
    i = sec.find("{|")
    if i < 0:
        return []
    corpo = sec[i:sec.find("\n|}", i)]
    res, gols_span = [], (None, 0)
    for ln in re.split(r"\n\|-[^\n]*", corpo)[1:]:
        cels = []
        for l in ln.strip().split("\n"):
            if not l[:1] in ("|", "!"):
                continue
            for c in l[1:].split("||"):
                c = c.lstrip("!|")
                if re.match(r"^[^|\[\]{}]*=[^|\[\]{}]*\|", c):   # ("align=left|", "rowspan=2|")
                    span = re.search(r'rowspan\s*=\s*"?(\d+)', c.split("|")[0])
                    c = c.split("|", 1)[1]
                else:
                    span = None
                cels.append((c.strip(), int(span.group(1)) if span else 1))
        if not cels or any(re.match(r"(?i)^(rank|player|scorer|club|goals)", c) for c, _ in cels):
            continue
        nums = [(int(limpar(c)), sp) for c, sp in cels if re.fullmatch(r"\d+", limpar(c).strip())]
        txts = [c for c, _ in cels if not re.fullmatch(r"\d+\.?", limpar(c).strip())]
        if len(txts) < 2:
            continue
        jog, clube_txt = txts[0], txts[1]
        lk = re.search(r"\[\[([^\]|]+)", clube_txt)
        clube = (clubes.link(lk.group(1), None, t) if lk else None) or clubes.esd(limpar(clube_txt), t)
        # os gols: a última coluna numérica da linha (a 1ª é a posição) ou a do rowspan de cima
        if len(nums) >= 2 or (nums and len(cels) == 3 and gols_span[1] <= 0):
            g, sp = nums[-1]
            gols_span = (g, sp)
        else:
            g = gols_span[0]
        gols_span = (gols_span[0], gols_span[1] - 1)
        if g is not None:
            res.append((_jogador(jog), clube, g))
    return res


def artilheiros_wiki(t: str, W: dict, ocorr: list[str]) -> list[dict]:
    """O artilheiro (ou os empatados no 1º lugar): o "top_goalscorer" da ficha do artigo da temporada (nome e gols) e o
    clube pela tabela "Top goalscorers"; sem a ficha, os da tabela com o maior número de gols."""
    tab_ = _tabela_artilheiros(t, W)
    m = re.search(r"\|\s*top_goalscorer\s*=([^\n]*)", W["texto"])
    fonte = f"Wikipédia ({wiki_titulo(t)})"
    if m:
        v = re.sub(r"<ref.*?(?:</ref>|/>)", "", m.group(1))
        g = re.search(r"\((\d+) goals\)", v)
        nomes = [_jogador(x) for x in re.split(r"<br\s*/?>", re.sub(r"\(\d+ goals\)", "", v)) if limpar(x).strip()]
        if not g or not nomes:
            ocorr.append(f"artilheiro da ficha do artigo sem ler: {limpar(v)}")
            return []
        res = []
        for n in nomes:
            linha = next((x for x in tab_ if _normal(x[0]) == _normal(n)), None)
            if linha and linha[2] != int(g.group(1)):
                ocorr.append(f"artilheiro: {n} com {g.group(1)} gols na ficha do artigo e {linha[2]} na tabela \"Top "
                             f"goalscorers\" (a lista da RSSSF decide)")
            if not linha:
                ocorr.append(f"artilheiro: {n} ({g.group(1)} gols, ficha do artigo) sem a linha na tabela \"Top goalscorers\": "
                             f"sem o clube")
            res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(n, n),
                        "clube": clubes.exibicao(linha[1]) if linha and linha[1] else None, "gols": int(g.group(1)),
                        "fonte": fonte + " ficha e tabela Top goalscorers" if linha else fonte + " ficha"})
        return res
    if not tab_:
        return []
    topo = max(x[2] for x in tab_)
    return [{"temporada": t, "jogador": ARTILHEIROS_NOME.get(n, n), "clube": clubes.exibicao(c) if c else None, "gols": g,
             "fonte": fonte + " tabela Top goalscorers"} for n, c, g in tab_ if g == topo]


def artilheiros_rsssf() -> dict[str, list[tuple[str, list[str], int]]]:
    """fyromtops.html: "1997/98 Vanco Atanasov (Belasica)    12", "1996/97 Vanco Micevski and Miroslav Gokic (both
    Sileks) 16", "2002/03 Ljubisa Savic (Bregalnica, Sloga Jugomagnat) 25" e os empatados na linha de baixo, sem a
    temporada: {temporada: [(jogador, [clubes], gols)]}."""
    txt = texto_rsssf(DADOS / "rsssf" / "fyromtops.html")
    res, t = defaultdict(list), None
    for l in txt.split("\n"):
        m = re.match(r"^(\d{4}/\d{2})?\s+(\S.*?)\s*\((.*?)\)\s+(\d+)\s*$", l)
        if not m:
            continue
        t = m.group(1) or t
        cl = [c.strip() for c in re.sub(r"^both\s+", "", m.group(3)).split(",")]
        for n in re.split(r"\s+and\s+", m.group(2)):
            res[t].append((n.strip(), cl, int(m.group(4))))
    return res


def conferir_artilheiros(t: str, W: dict, lista: list[dict], rs: list, ocorr: list[str]) -> list[dict]:
    """A lista da Wikipédia (artilheiros_wiki) conferida com a da RSSSF (fyromtops.html), pelo sobrenome: o clube que
    a Wikipédia não dá vem da RSSSF; com os gols diferentes, ficam os da tabela "Top goalscorers" da Wikipédia quando a
    RSSSF concorda com ela; o artilheiro que só a RSSSF tem entra pela RSSSF."""
    def tokens(n):   # (a RSSSF escreve sem as letras locais: "Gokic" é o "Gjokić", "Beciri" o "Beqiri", "Bozinovski" o
        # "Bozhinovski")
        x = _normal(n)
        for a_, b_ in (("gj", "g"), ("kj", "k"), ("zh", "z"), ("sh", "s"), ("ch", "c"), ("q", "c"), ("dj", "d")):
            x = x.replace(a_, b_)
        return x.split()

    def sob(n):
        return (tokens(n) or [""])[-1]

    def mesmo(a_, b_):
        return bool(tokens(a_)) and bool(tokens(b_)) and (sob(a_) in tokens(b_) or sob(b_) in tokens(a_))
    tab_ = {sob(x[0]): x for x in _tabela_artilheiros(t, W)}
    livres = list(rs)
    for a in lista:
        r = next((r for r in livres if mesmo(r[0], a["jogador"])), None)
        if r is None:
            ocorr.append(f"artilheiro da Wikipédia fora da lista da RSSSF: {a['jogador']} ({a['gols']} gols)")
            continue
        livres.remove(r)
        if not a["clube"]:
            c = nome_rs_1(r[1][0], t)
            a["clube"] = clubes.exibicao(c) if c else None
            a["fonte"] += "; o clube pela RSSSF (fyromtops.html)"
            ocorr.append(f"artilheiro: {a['jogador']} sem o clube na Wikipédia; fica o da RSSSF, {r[1][0]}")
        if r[2] != a["gols"]:
            linha = tab_.get(sob(a["jogador"]))
            if linha and linha[2] == r[2]:
                ocorr.append(f"artilheiro: {a['jogador']} com {a['gols']} gols na ficha do artigo; ficam os {r[2]} da RSSSF "
                             f"(fyromtops.html), iguais aos da tabela \"Top goalscorers\" da Wikipédia")
                a["gols"] = r[2]
                a["fonte"] += "; os gols pela RSSSF e pela tabela Top goalscorers"
            else:
                ocorr.append(f"artilheiro: {a['jogador']} com {a['gols']} gols na Wikipédia e {r[2]} na RSSSF (fica a "
                             f"Wikipédia)")
    for n, cl, g in livres:
        c = nome_rs_1(cl[0], t)
        lista.append({"temporada": t, "jogador": n, "clube": clubes.exibicao(c) if c else None, "gols": g,
                      "fonte": "RSSSF (tablesf/fyromtops.html)"})
        ocorr.append(f"artilheiro só na lista da RSSSF (empatado no 1º lugar): {n} ({', '.join(cl)}), {g} gols")
    return lista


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
            if t >= OGOL_DESDE and (DADOS / "ogol" / f"mkd1_{t.replace('/', '-')}.json").exists()}
    ogol = {t: js for t, js in ogol.items() if js}   # (as edições vazias do ogol: 2000/01 a 2002/03)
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
        if t in DESISTIU_ANTES:
            ocorr[t].append(f"{len(DESISTIU_ANTES[t][3])} jogos do {DESISTIU_ANTES[t][0]} no calendário do ogol (\"ANU\") "
                            f"ficam fora: {DESISTIU_ANTES[t][2]}")
        W = wikis[t]
        pts = pontos(t)
        if t in ANULADOS_FORA:   # (os jogos anulados, com o placar em itálico na matriz: fora, como na tabela oficial)
            an_ = Counter(c for j in W["anulados"] for c in (j["m"], j["v"]))
            ocorr[t].append(f"{len(W['anulados'])} jogos anulados fora do pacote (placar em itálico na matriz da Wikipédia; "
                            f"{', '.join(f'{c} {n}' for c, n in an_.most_common(3))}): {ANULADOS_FORA[t]}")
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
            # a liga (a matriz da Wikipédia); 2001/02, a fase regular e os dois grupos finais
            est = (liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(t, W, pts, ocorr[t])
            if t in BARRAGEM_INTERNA:   # (1993/94: depois, a barragem entre o 14º e o 15º)
                montar_barragem(t, W, ocorr[t], est)
        # (pontos corridos em três ou quatro turnos: de 2018/19 a 2024/25, 33 rodadas; 2025/26, 36; 2019/20 parou na 22ª)
        if est["ogol"] and len(est["etapas"]) == 1 and est["formato"].startswith("pontos corridos (turno e returno)"):
            n_ = len(est["etapas"][0]["tb"]["ativos"])
            k_ = TURNOS_INTERROMPIDA.get(t) or round(len(est["jogos"]) / (n_ * (n_ - 1) / 2))
            if k_ != 2:
                est["formato"] = est["formato"].replace("(turno e returno)", f"({ {3: 'três', 4: 'quatro'}[k_]} turnos)")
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
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        unica = len(etapas) == 1
        # tabela da RSSSF (a página da temporada) para conferir a da Wikipédia, casada pelo nome e, no que sobrar, pelos
        # números; nunca pela posição (CL4-037: em 2019/20 a posição trocava LASK e Red Bull Salzburg)
        # (cada fase com a tabela da RSSSF do mesmo tamanho que casa: os dois grupos; a fase regular, o play-off e o
        # play-out desde 2015/16)
        livres = tabelas_rsssf(t)   # a RSSSF tem a tabela de todas as temporadas (roemhist e as páginas de temporada)
        url_rs = (pagina_rsssf(t) or ("", ""))[1]
        e0_ = max(etapas, key=lambda e: len(e["tb"]["ativos"]), default=None)
        for e_ in sorted(etapas, key=lambda e: -len(e["tb"]["ativos"])):
            if e_["rs"] or e_["sem_jogos"]:
                continue
            faltam = []
            # (as tabelas que casam pelo nome: a de números mais iguais aos da Wikipédia. Nos anos da IA e da IB, o outono e
            # a primavera têm quase os mesmos clubes)
            casadas = []
            for k_, tr in enumerate(livres):
                if len(tr) != len(e_["tb"]["ativos"]):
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
            # ---- o jogo da mesma rodada na RSSSF, quando a matriz da Wikipédia concorda com ela e o ogol não (mando trocado ou
            # placar): a trava acima só vê a tabela, e o mando trocado não muda a tabela (2018/19). Fica o da RSSSF e da
            # matriz se a tabela não piora
            rs_rod = defaultdict(list)
            for x in rs_jogos:
                rs_rod[(frozenset((x["cm"], x["cv"])), x["r"]["rodada"])].append(x)
            liga_js = [j for j in jogos if j["fase"] in ("Liga", "Fase regular") and j["gm"] is not None]
            mz_cnt = Counter((m, v, gm, gv) for (m, v), pl in mz_reg.items() for gm, gv in pl)
            og_cnt = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in liga_js)
            d_antes_rs, feitos_rs = dist_total_(), []
            for j in liga_js:
                k = (j["m"], j["v"], j["gm"], j["gv"])
                if j["fonte"] != "ogol" or j["especial"] or j.get("mando_certo") or og_cnt[k] <= mz_cnt[k] or not j["rodada"]:
                    continue
                rr = rs_rod.get((frozenset((j["m"], j["v"])), j["rodada"]), [])
                if len(rr) != 1:
                    continue
                novo = (rr[0]["cm"], rr[0]["cv"], rr[0]["gm"], rr[0]["gv"])
                if novo == k or mz_cnt[novo] <= og_cnt[novo]:
                    continue
                og_cnt[k] -= 1
                og_cnt[novo] += 1
                feitos_rs.append((j, {q: j.get(q) for q in ("m", "v", "nm", "nv", "gm", "gv", "obs", "trocado")}))
                como = "mando" if (novo[0], novo[1]) != (j["m"], j["v"]) and (novo[2], novo[3]) == (j["gv"], j["gm"]) else \
                    "mando e placar" if (novo[0], novo[1]) != (j["m"], j["v"]) else "placar"
                txt_ = (f"{como} da RSSSF (rodada {j['rodada']}) e da matriz da Wikipédia, que concordam; o ogol dá "
                        f"{j['m']} {j['gm']}-{j['gv']} {j['v']}")
                if (novo[0], novo[1]) != (j["m"], j["v"]):
                    j["nm"], j["nv"] = j["nv"], j["nm"]
                j["m"], j["v"], j["gm"], j["gv"] = novo
                j["obs"] = "; ".join(x for x in (j["obs"], txt_) if x)
                j["trocado"], j["_txt_rs"] = True, txt_
            if feitos_rs and dist_total_() > d_antes_rs:
                for j, f_ in feitos_rs:
                    j.update(f_)
                ocorr[t].append(f"{len(feitos_rs)} jogos do ogol diferentes da RSSSF e da matriz da Wikipédia (que concordam) "
                                f"ficam como no ogol: com eles, a tabela fecharia pior")
            elif feitos_rs:
                ocorr[t] += [f"{j['m']} x {j['v']} ({j['data']}, rodada {j['rodada']}): fica {j['m']} {j['gm']}-{j['gv']} "
                             f"{j['v']} ({j['_txt_rs']})" for j, _ in feitos_rs]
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
                if not j["fase"].startswith("Play-off") and j["especial"] != "n/p":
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
            # jogo sem data no ogol ("0000-00-00": 2010/11): a data da RSSSF, pelo par e pela rodada
            sem_d_ = [j for j in jogos if not j["data"] and j["rodada"] and j["fonte"] == "ogol"]
            for j in sem_d_:
                rr = [x for x in rs_jogos if (x["cm"], x["cv"]) == (j["m"], j["v"]) and x["r"]["rodada"] == j["rodada"]
                      and x["r"]["data"]]
                if len(rr) == 1:
                    j["data"], j["fonte"] = rr[0]["r"]["data"], "ogol + RSSSF (data)"
                    j["obs"] = "; ".join(x for x in (j["obs"], "data da RSSSF (o ogol não dá a data)") if x)
            if sem_d_:
                ocorr[t].append(f"{len(sem_d_)} jogos sem data no ogol (\"0000-00-00\"): "
                                f"{sum(1 for j in sem_d_ if j['data'])} com a data da RSSSF (o mesmo par e a mesma rodada)")

        if not era_ogol:
            # rodada, data e o 3º placar (desde 1997/98); só na liga (a barragem de 1993/94 vem da ficha)
            casar_rsssf(t, etapas, jogos, pts, ocorr[t])
            for j in jogos:   # e os autores dos gols, quando a conta fecha com o placar (isl-1)
                r_ = j.get("_rs")
                if r_ and (r_["gm"], r_["gv"]) == (j["gm"], j["gv"]) and not j.get("autores_rs") and not j.get("especial"):
                    j["autores_rs"] = autores_rs(r_)
            for e in etapas:
                resolver_wo(e, pts, ocorr[t])
            if len(etapas) == 1:   # (2001/02: o formato é o de liga_wiki_fases)
                lj = etapas[0]["jogos"]
                nd, nr = sum(1 for j in lj if j["data"]), sum(1 for j in lj if j["rodada"])
                n_ = len(etapas[0]["tb"]["ativos"])
                k_ = round(len(lj) / (n_ * (n_ - 1) / 2)) if n_ > 1 else 2
                turnos = {2: "turno e returno", 3: "três turnos", 4: "quatro turnos"}.get(k_, "turno e returno")
                est["formato"] = (f"pontos corridos ({turnos}); jogos pela matriz da Wikipédia, " +
                                  ("sem rodada nem data (a RSSSF só tem a tabela final)" if not nr else
                                   "com a rodada e a data das rodadas da RSSSF" if nd == nr == len(lj) else
                                   "com a rodada das rodadas da RSSSF (sem a data, que ela não dá)" if nr == len(lj) and not nd
                                   else f"com a rodada das rodadas da RSSSF e a data delas em {nd} dos {len(lj)} jogos"))
                if t in BARRAGEM_INTERNA:
                    est["formato"] += "; depois, a barragem entre o 14º e o 15º, em jogo único (empate, pênaltis)"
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
            crits = ("saldo", "confronto", "vitorias")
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
            n_esp = None if e.get("acumula") else sum(pub_wiki(x, pts)[0] for x in tb["ativos"]) // 2   # pela tabela publicada
            n_jogos = sum(1 for j in e["jogos"] if j["especial"] != "n/p")   # (sem os anulados)
            if n_esp is not None and n_jogos != n_esp:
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
        # play-off do título (1982-1990): o campeão (o da lista da RSSSF, conferido com a final) e o vice (o outro finalista)
        # em 1º e 2º; os outros pela ordem da liga
        if t in PLAYOFF:
            finais_p = [j for j in jogos if j["fase"] == "Play-off · Final"]
            camp_p = clubes.esd(camp_rs.get(t, "")) if camp_rs.get(t) else None
            par = {c for j in finais_p for c in (j["m"], j["v"])}
            if camp_p not in par or len(par) != 2:
                raise SystemExit(f"{t}: campeão da RSSSF ({camp_p}) fora da final do play-off ({sorted(par)})")
            vice_p = next(iter(par - {camp_p}))
            ordem = [camp_p, vice_p] + [c for c in ordem if c not in par]
            ocorr[t].append(f"play-off do título: {camp_p} campeão e {vice_p} vice (a liga: {etapas[0]['tb']['ativos'][0]['clube']} "
                            f"em 1º); a classificação traz os dois em 1º e 2º, depois a ordem da liga")
        # (os jogos do play-off ficam fora dos números da classificação: são os da liga)
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Disputa", "Semifinal"))]
        if t in ULTIMA_FASE:   # a tabela publicada da última fase (D-74); os eliminados antes, com os jogos da 1ª fase
            numeros = calcular([j for j in todos if j["fase"] in ("Primeira fase", "Fase regular")], pts)
            for e in etapas:
                if e["fase"] in ULTIMA_FASE[t]:
                    for x in e["tb"]["ativos"]:
                        q = pub_wiki(x, pts)
                        numeros[x["clube"]] = q[:6] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], 0]
            ocorr[t].append(f"a classificação final traz os números das tabelas publicadas ({', '.join(ULTIMA_FASE[t]).lower()}), "
                            f"não a soma dos jogos (D-74); os eliminados antes, os da fase regular")
        elif est["numeros"] == "todos":   # 1994/95 e os anos do play-off do título: todas as fases somadas
            numeros = calcular(jogos, pts)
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
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas
                   if e["fase"].startswith(("Grupo d", "Grupo i")) or e.get("oficial")
                   for x in e["tb"]["ativos"]}
        prox = LIGA[LIGA.index(t) + 1] if t != LIGA[-1] else PROXIMA
        if t in REBAIXADOS_PELA_MARCA:
            prox = "-"
        if t in SEM_NUMEROS_FIM and SEM_NUMEROS_FIM[t][0] not in ordem:   # (2009/10: o Pobeda, com tudo anulado)
            ordem.append(SEM_NUMEROS_FIM[t][0])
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
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if caiu_marca(x)}
            rebaixados |= REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]
            for c in sorted(rebaixados):
                if (t, c) in NAO_REBAIXADOS:
                    rebaixados.discard(c)
                    ocorr[t].append(f"{c} marcado como rebaixado na Wikipédia, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
        else:
            rebaixados = set()
            # (só os clubes das tabelas da liga)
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
        if t in INTERROMPIDA and t not in QUEDA_NA_INTERROMPIDA:   # sem rebaixamento (o campeão foi declarado)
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
            if t in SEM_NUMEROS_FIM and c == SEM_NUMEROS_FIM[t][0]:
                obs.append(f"sem números (resultados anulados): {SEM_NUMEROS_FIM[t][1]}")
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
            if (t, c) in OBS_LINHA:
                obs.append(OBS_LINHA[(t, c)])
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        # ---- partidas, gols e cartões
        if era_ogol or all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"] or "9999", j["rodada"] or 0, ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["rodada"] or 99, j["data"] or "",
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
            if j.get("pen"):
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis (o vencedor ganhou 2 "
                                                   f"pontos e o perdedor 1)") if x_)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j["especial"], "estadio": (e or {}).get("estadio") or j.get("estadio"),
                "cidade": (e or {}).get("cidade") or j.get("cidade"),
                "publico": (e or {}).get("publico") or j.get("publico") or None, "fonte": " + ".join(fontes), "fonte_id": "|".join(ids) or None,
                "gols_texto": None, "observacao": obs, "arbitro": j.get("arbitro"), "_derrota_dois": bool(j.get("dois"))})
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
            elif j.get("autores_wiki") and not j["especial"]:   # as fichas da Wikipédia (play-offs de 1997/98 e 1999/00)
                for c, lista in zip((j["m"], j["v"]), j["autores_wiki"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia (ficha)"})
                autor_ano += j["gm"] + j["gv"]
            elif j.get("autores_rs"):
                for c, lista in zip((j["m"], j["v"]), j["autores_rs"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": "RSSSF"})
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
            "pontos oficiais: " + "; ".join(f"{c}, {pt} ({m})" for (t_, c), (pt, m)
                                                                           in PONTOS_OFICIAIS.items() if t_ == t)
            if any(t_ == t for t_, _ in PONTOS_OFICIAIS) else "",
            "; ".join(f"{c}: {m}" for (t_, c), m in PUNICAO_DEVOLVIDA.items() if t_ == t),
            DIVERGENCIAS.get(t, ""),
            EDICAO_NOTA.get(t, ""),
            "pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a "
            "diferença fica em ajuste_pontos)"
            if metade else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": FORMATO_TEXTO.get(t, est["formato"]) + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
            "campeao": clubes.exibicao(campeao) if campeao else None,
            "vice": clubes.exibicao(ordem[1]) if campeao else None,
            "co_campeao": None,
            "fontes": (("Wikipédia + ogol + RSSSF" if t in MATRIZ_COM_DATAS_OGOL else
                        "Wikipédia + RSSSF" if etapas else "RSSSF")
                       if not era_ogol else
                       "ogol + Wikipédia" + (" + RSSSF" if pagina_rsssf(t) else "") + (" + football-data" if t in fd else "")
                       + (" + ESPN" if t in espn else "")),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols, gols marcados", "media": "pontos, média de gols (goal average)",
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
            ida_volta = f.startswith("Play-off") or (f == "Final" and sum(1 for j in jogos if j["fase"] == f) == 2)
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": ("soma dos placares; empate, gols fora de casa" if f == "Final" else
                                        "soma dos placares; empate, jogo extra ou sorteio") if ida_volta else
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
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "MKD", "nome": "Macedônia do Norte", "confederacao": "UEFA"}]
    art_rs = artilheiros_rsssf()
    tab["artilheiros"] = [a for t in LIGA for a in conferir_artilheiros(t, wikis[t], artilheiros_wiki(t, wikis[t], ocorr[t]),
                                                                       art_rs.get(t, []), ocorr[t])]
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
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Macedônio — coleta de dados", "",
        "Gerado por `python coleta/mkd-1/importar.py`. Pacote em `data/coleta/mkd-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1992/93 a 2025/26: a Prva Liga da Macedônia (do Norte, desde 2019) independente "
        "(escopo A e identidade 1, Guilherme, 23/12/2026): os 33 títulos da lista de campeões da RSSSF (fyromchamp.html) "
        "mais 2019/20, interrompida pela covid-19 e sem campeão, como na RSSSF (\"season not finished\"). Entram as fases "
        "dentro da liga (2001/02, 2014/15 e 2015/16, com o grupo do título e o de rebaixamento) e a barragem de 1993/94 "
        "entre o 14º e o 15º (Borec x Karaorman, fase \"Desempate\"). Os jogos anulados dos clubes excluídos (1997/98 e "
        "2009/10) ficam fora, como na tabela oficial. Ficam de fora o campeonato macedônio de antes da independência (a "
        "liga da república iugoslava, regional: a liga nacional da época é a yug-1), as barragens com a 2ª divisão e "
        "2026/27.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols, {len(tab['clubes'])} clubes. "
        f"Gols com autor: {len(tab['gols'])}, os das rodadas da RSSSF de 2000/01 a 2014/15 (quando a conta fecha com o "
        "placar) e os da ficha da barragem de 1993/94. Sem a ESPN e sem o football-data (não têm a liga macedônia): sem "
        "cartões.", "",
        *([f"**W.O. pela nota (item 4 do parecer de 26/12/2026, fora_de_campo.py):** {sum(WO_NOTA.values())} jogos cuja "
            "nota (da matriz da Wikipédia ou da RSSSF) diz que o resultado foi dado fora de campo ganham a marca \"awd\", "
            "com \"W.O.: vitória dada ao ...\" na observação (o placar fica o da matriz, que as tabelas contam): "
            + ", ".join(f"{t_} {n_}" for t_, n_ in sorted(WO_NOTA.items())) + ".", ""] if WO_NOTA else []),
        "**Fontes:**",
        "- ogol (zerozero: \"liga-macedonia\"): base dos jogos desde 2005/06, com data, hora (a do ogol, que vem no "
        "horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada (de 1992/93 "
        "a 2004/05 as edições vêm vazias; o mesmo slug tem a liga da república iugoslava, fora do escopo); em 2010/11 "
        "sem as datas "
        "(\"0000-00-00\", que vêm da RSSSF); em 2014/15 (só as rodadas 1 a 18) e 2015/16 (três turnos e grupos), a base é a "
        "matriz, com as datas do ogol; calendários em `data/cache/ogol-mkd-1/`;",
        "- Wikipédia (en): a matriz de resultados (base dos jogos de 1992/93 a 2004/05, 2014/15 e 2015/16; depois, "
        "conferência jogo a jogo), as tabelas (ordem oficial, punições, notas), a ficha da barragem de 1993/94 e os "
        "artilheiros (a ficha do artigo e a tabela \"Top goalscorers\");",
        "- RSSSF: a página de cada temporada (tablesf/fyrom93.html a fyrom2019.html, tablesn/nmkd2020.html a "
        "nmkd2026.html): as tabelas e, desde 1997/98, os jogos rodada a rodada (a rodada, a data, o 3º placar e os autores "
        "dos gols dos jogos da matriz; na era do ogol, voto na conferência, a data que falta e os autores); a lista de "
        "campeões (fyromchamp.html) e a de artilheiros (fyromtops.html).", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando "
        "melhoram a conferência da temporada inteira (trava do isr-1); o jogo do ogol diferente da RSSSF da mesma rodada e "
        "da matriz, que concordam, fica como elas se a tabela não piora (o mando trocado, que a trava não vê). Placar da "
        "matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube "
        "que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo. Pontos: 2 por vitória em 1992/93 e "
        "1993/94, 3 desde 1994/95.", "",
        "**Formatos:** 1992/93, 18 clubes; 1993/94 e 1994/95, 16; 1995/96, 15; 1996/97 a 2000/01, 14; todos em turno e "
        "returno (1993/94, depois, a barragem entre o 14º e o 15º). 2001/02: fase regular de 12 em turno e returno e depois "
        "o grupo do título e o de rebaixamento (6 + 6), com os pontos dos jogos da fase regular entre os do mesmo grupo. "
        "2002/03 a 2013/14: 12 em três turnos (2008/09, 11; 2009/10, com três clubes excluídos). 2014/15 e 2015/16: 10 em "
        "três turnos (27 rodadas) e depois o grupo do título (6, turno único) e o de rebaixamento (4, turno e returno), com "
        "os pontos da fase regular. 2016/17 a 2019/20: 10 em quatro turnos; 2019/20 parou na 23ª rodada (covid-19), sem "
        "campeão e sem rebaixamento. 2020/21 a 2025/26: 12 em três turnos (2022/23, 11: o Renova desistiu antes do "
        "início).", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_mkd.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (47 artigos): a Akademija Pandev com o AP Brera "
        "Strumica; o FCU 55 com o Cementarnica 55; o Rabotnički Kometal com o Rabotnički; o Teteks 1953, o Tikveš 1930 e o "
        "Makedonija GP 1932 com os de antes; a Euromilk com o Gorno Lisiče. Ficam separados o Pobeda (1941–2010) e o "
        "Pobeda (2010), o Bashkimi (1947–2008) e o Bashkimi 1947, o Bregalnica Štip e o Bregalnica Delčevo, o Sloga "
        "Jugomagnat e o Shkupi, o Milano e o Kumanovo. O clube antigo dos dois artigos de mesmo nome leva o ano da "
        "fundação: \"Pobeda (1941)\" e \"Bashkimi (1947)\". Vardar, Pelister, Rabotnički e Teteks têm a mesma chave do "
        "clubes_yug.py.",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`); os nomes curtos "
        "das rodadas da RSSSF (\"Rabotnicki K\", \"Sloga Jugom.\", \"Bregalnica D\") entre os clubes da temporada "
        "(`nome_rs_curto`). O ogol põe o Milano de 2007/08 a 2009/10 na página do FK Kumanovo: corrigido pela temporada "
        "(`OGOL_CLUBE_ERRADO`). O ogol usa um código só para os dois Pobeda e os dois Bashkimi: o cadastro separa pela "
        "temporada (`por_temporada`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Datas e rodadas de 1992/93 a 1996/97:** o ogol vem vazio, a RSSSF só tem a tabela final e a Wikipédia só a "
        "matriz. Em 1997/98, a RSSSF dá a data de 12 das 26 rodadas; em 2002/03, as rodadas 23 a 25 vêm com data fora da "
        "sequência (antes da 22ª) e ficam sem data. Hora só nos jogos do ogol.",
        "- **Autores dos gols:** a RSSSF só os tem de 2000/01 a 2014/15 (em 2013/14 e 2014/15, em parte); a ESPN e o "
        "football-data não têm a liga. Sem cartões.",
        "- **1993/94, 1995/96 e 1997/98:** a matriz não fecha com as tabelas em alguns clubes (um gol, ou empates e "
        "vitórias em 1995/96), sem 3ª fonte jogo a jogo: ficam os números publicados.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
