"""Monta o pacote do campeonato ucraniano (ukr-1), 1992 a 2025/26, e o relatório docs/coleta/ukr-1.md.

Escopo (Guilherme, 16/12/2026, opção A e identidade 1): ver coleta/ukr-1/edicoes.py. A Vyshcha Liha (1992 a 2007/08) e a
Premier League (desde 2008/09) pelo calendário do ogol (data, hora e rodada), conferido com a matriz de resultados da
Wikipédia (en). 1992 em dois grupos, com a final e a disputa do 3º lugar em jogo único; de 2016/17 a 2019/20, o grupo do
título e o de rebaixamento depois da fase regular; 2021/22 interrompida na 18ª rodada (invasão russa), sem campeão.
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (a página de cada temporada), casadas pelo nome e pelos
números. Campeões: RSSSF (oekrchamp.html); artilheiros: a lista de campeões da Wikipédia.
Sem a ESPN e sem o football-data (não têm a liga ucraniana): sem autores dos gols nem cartões.

Pontos: 2-1-0 até 1993/94; 3-1-0 desde 1994/95 (a Wikipédia e a RSSSF).

Uso: python coleta/ukr-1/importar.py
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
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
import clubes_ukr as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import datas as datas_comum  # noqa: E402
import datas_fontes  # noqa: E402
import fora_de_campo  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import rebaixados as queda  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import (DADOS, GRUPOS, INTERROMPIDA, RAIZ, TEMPORADAS, ano_fim, ano_inicio, nome_oficial,  # noqa: E402
                     wiki_titulo)
from pacote import CAMPOS as CAMPOS_PACOTE  # noqa: E402
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "ukr-1.md"
OSLO = ZoneInfo("Europe/Kyiv")   # fuso dos jogos (o nome vem do importador do nor-1)
LONDRES = ZoneInfo("Europe/London")
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
MEIA_NOITE: dict = defaultdict(list)   # jogos com a hora do ogol de quando ele não a tem
PROXIMA = "2026/27"   # a temporada depois da última do escopo (o ogol já tem: só para saber quem caiu)
# dois grupos, a final e a disputa do 3º lugar (jogo único)
FINAL_GRUPOS = set(GRUPOS)
# (sem divisão dos pontos ao meio na Ucrânia: os grupos finais de 2016/17 a 2019/20 levam os pontos da fase regular)
METADE: set = set()
# o play-off pela vaga na Liga Europa depois da liga (semifinais e final no ogol): fora do campeonato
PLAYOFF_EUROPA = {"2019/20"}

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo de rebaixamento": 6,
               "Desempate": 7, "Disputa do 3º lugar": 9, "Final": 10, "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {}
# mando e placar do ogol trocados, sem a matriz da Wikipédia na temporada: id -> (mandante, visitante, gols, gols, motivo)
CORRIGE_MANDO: dict[str, tuple] = {}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {}
# mando com as fontes divididas (UKR1-007): o ogol e as matrizes da Wikipédia en e uk dão um, o transfermarkt e a RSSSF (com
# as datas) o outro, nos dois jogos do par. Fica o do ogol, com a nota, até uma 4ª fonte (o site da UPL ou dos clubes):
# (temporada, mandante, visitante, data) -> o porquê
_GUERRA_MANDO = "em 2014 houve troca de mando por causa da guerra"
MANDO_DIVIDIDO: dict[tuple, str] = {
    ("2009/10", "Shakhtar Donetsk", "Zorya Luhansk", "2009-08-31"): "",
    ("2009/10", "Zorya Luhansk", "Shakhtar Donetsk", "2010-03-20"): "",
    ("2014/15", "Mariupol", "Volyn Lutsk", "2014-07-26"): _GUERRA_MANDO,
    ("2014/15", "Volyn Lutsk", "Mariupol", "2014-11-30"): _GUERRA_MANDO,
    ("2014/15", "Mariupol", "Chornomorets Odesa", "2014-08-04"): _GUERRA_MANDO,
    ("2014/15", "Chornomorets Odesa", "Mariupol", "2015-02-27"): _GUERRA_MANDO,
    ("2014/15", "Mariupol", "Dynamo Kyiv", "2014-08-17"): _GUERRA_MANDO,
    ("2014/15", "Dynamo Kyiv", "Mariupol", "2015-03-15"): _GUERRA_MANDO,
}
# avisos da leitura do ogol (jogos corrigidos ou deixados de fora), para o relatório: temporada -> [texto]
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
# jogos que o ogol tem sem placar ("ANU" anulado, "ADI" adiado), fora do calendário: temporada -> [jogo]
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
# clube trocado pelo ogol numa temporada: (temporada, código do ogol) -> (chave certa, motivo)
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte[, extras])]
# 2005/06 (UKR1-003): o jogo extra pelo título ("Golden Match"), Shakhtar e Dynamo empatados com 75 pontos; numa fase
# "Desempate" (mata-mata, jogo único), fora dos números da classificação
EXTRAS_OGOL: dict[str, list[tuple]] = {
    "2005/06": [("2006-05-14", "Shakhtar Donetsk", "Dynamo Kyiv", 2, 1, "Desempate",
                 "jogo extra pelo título (\"Golden Match\"), em campo neutro em Kryvyi Rih: Shakhtar e Dynamo terminaram a liga "
                 "empatados com 75 pontos; 1-1 no tempo normal e 2-1 na prorrogação (RSSSF: \"Golden Match for Championship "
                 "[May 14, Kryvyj Rih] Shakhtar Donets'k 2-1 Dynamo Kyiv [aet]\", gols aos 60', 80' e 100'; Wikipédia en: "
                 "\"The game took place soon upon the conclusion of the regular season on May 14\"); o ogol não tem o jogo",
                 "RSSSF + Wikipédia", {"cidade": "Kryvyi Rih", "publico": 29734})],
}
# códigos de fase do ogol fora da fase regular e dos grupos: os jogos de desempate e as barragens com a 2ª divisão
FASES_OGOL = {"1R", "2R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
CAMPEAO_RSSSF: dict[str, str] = {}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {}
# resultado mudado depois do jogo pela federação ou por tribunal (parecer de 26/12/2026, item 4; fora_de_campo.py):
# (temporada, mandante, visitante, data do ogol) -> (tipo "awd" ou "derrota_dois", placar oficial, placar de campo, motivo
# e fonte). As tabelas publicadas contam o resultado oficial
TRIBUNAL: dict[tuple, tuple] = {
    # UKR1-004: anulado por combinação de resultado; derrota para os dois, sem gols (D-20 b)
    ("2007/08", "Metalist Kharkiv", "Karpaty Lviv", "2008-04-19"): (
        "derrota_dois", None, (4, 0),
        "jogo anulado pela comissão disciplinar da federação ucraniana (09/08/2010) e pelo CAS (02/08/2013), por combinação "
        "de resultado; o Metalist perdeu a medalha de bronze (Wikipédia uk: \"Згідно з рішенням КДК ФФУ від 9 серпня 2010 "
        "року, рішенням САС від 2 серпня 2013 року результат матчу (4:0) анульований, обом командам зараховані технічні "
        "поразки −:−\"; a tabela dela: Metalist 18-6-6, 47-27, 60 pontos, e Karpaty 29-37 gols)"),
    # UKR1-006: 3-2 em campo; vitória dada ao Zorya, que as tabelas contam com o 3-0
    ("2012/13", "Zorya Luhansk", "Dnipro", "2012-10-20"): (
        "awd", (3, 0), (3, 2),
        "o Dnipro escalou 8 estrangeiros (RSSSF: \"Zorja Luhans'k awd Dnipro Dnipropetrovs'k [awarded 3-0; Dnipro due to "
        "fielding 8 foreign players]\"); a matriz da Wikipédia e as tabelas contam o 3-0"),
}
USADOS_TRIBUNAL: set = set()
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
_GUERRA = ("não pôde disputar 2022/23, com o estádio destruído e a cidade na guerra (Wikipédia: \"cannot compete next season "
           "due to destroyed infrastructure\"); a temporada foi interrompida, sem rebaixamento")
NAO_REBAIXADOS: dict[tuple, str] = {
    ("2014/15", "Metalurh Donetsk"): ("fundiu-se com o Stal Dniprodzerzhynsk, que ficou com a vaga dele na Premier League de "
                                      "2015/16 (Wikipédia, 14/06/2015)"),
    ("2015/16", "Metalurh Zaporizhzhia"): ("desistiu no meio da temporada (falência); os jogos que faltavam viraram W.O. "
                                           "(Wikipédia)"),
    ("2017/18", "Veres Rivne"): ("fundiu-se com o FC Lviv, que ficou com a vaga dele em 2018/19 (Wikipédia: \"a team swap "
                                 "after merging with NK Veres Rivne\")"),
    ("2019/20", "Karpaty Lviv"): ("excluído da liga no grupo de rebaixamento por não comparecer a dois jogos; os que faltavam "
                                  "viraram W.O. (Wikipédia)"),
    ("2021/22", "Desna Chernihiv"): _GUERRA, ("2021/22", "Mariupol"): _GUERRA,
    ("2023/24", "Dnipro-1"): ("faliu e desistiu de todas as competições de 2024/25, depois de terminar em 4º (Wikipédia: "
                              "\"withdrew from all tournaments of the 2024–25 season due to financial hardship\")"),
    ("2025/26", "Rukh Lviv"): ("desistiu da Premier League depois da temporada (Wikipédia: \"Rukh Lviv (withdrew)\"; a "
                               "barragem de rebaixamento ficou com o Oleksandriya no lugar dele)"),
}
# D-18 (parecer de 26/12/2026, UKR1-001 e UKR1-002): só a zona de queda é rebaixamento (rebaixados.situacao_queda). A
# zona: a linha "-----" da tabela da RSSSF (rebaixados.notas_rsssf) e a marca "R" das tabelas da Wikipédia (en), menos a
# marca que não é a zona:
FORA_DA_ZONA: dict[tuple, str] = {
    ("2020/21", "Olimpik Donetsk"): ("13º, acima da linha de queda da RSSSF (só o 14º caía); a marca \"R\" da Wikipédia é "
                                     "a desistência"),
}
# saiu da liga fora da zona, por motivo não esportivo: (temporada, clube) -> motivo e fonte ("não caiu: <motivo>")
_SEM_LICENCA = ("ficou sem licença para 2016/17 (RSSSF: \"Metalist Kharkiv and Hoverla Uzhhorod have not obtained a license "
                "for 2016-17 and will sit out the season\")")
SAIDAS: dict[tuple, str] = {
    ("2002/03", "Oleksandriya"): ("faliu depois da temporada e não disputou 2003/04 (RSSSF: \"after the season FC Olexandria "
                                  "went bankrupt and will not enter the 2003/04 season\")"),
    ("2012/13", "Kryvbas Kryvyi Rih"): ("expulso da liga depois da temporada, sem o atestado (RSSSF: \"After the season the PL "
                                        "expelled Kryvbas Kryvyj Rih after the team failed attestation\"; Wikipédia uk: "
                                        "\"Кривбас (не отримав атестата)\")"),
    ("2013/14", "Sevastopol"): ("excluído com os clubes da Crimeia, depois da anexação pela Rússia em 2014 (RSSSF 2014/15: "
                                "\"expulsion of teams based in Crimea (FC Sevastopol, Tavria Simferopol) following annexation "
                                "by Russia\")"),
    ("2015/16", "Metalist Kharkiv"): _SEM_LICENCA, ("2015/16", "Hoverla Uzhhorod"): _SEM_LICENCA,
    ("2020/21", "Olimpik Donetsk"): "desistiu depois da temporada (RSSSF: \"after the season, Olimpik Donets'k withdrew\")",
}
# na zona e na temporada seguinte (D-18 d): (temporada, clube) -> motivo ("rebaixado em campo, readmitido: <motivo>")
_CANCELADO = ("o rebaixamento foi cancelado depois da temporada (Wikipédia: \"Relegation was canceled after the season was "
              "over\")")
READMITIDOS: dict[tuple, str] = {
    ("1992/93", "Veres Rivne"): _CANCELADO, ("1992/93", "Zorya Luhansk"): _CANCELADO,
    ("2002/03", "Metalurh Zaporizhzhia"): ("ficou com a vaga do Oleksandriya, que faliu (RSSSF 2003/04: \"Metalurh "
                                           "Zaporizhzhja finished 15th and were relegated in 2003, but because FC Oleksandrija "
                                           "became defunct the Ukrainian Football Federation reinstalled them in the Premier "
                                           "League (July 4, 2003)\")"),
    ("2012/13", "Hoverla Uzhhorod"): ("ficou com a vaga do Kryvbas, expulso (RSSSF: \"Hoverla Uzhhorod were to be relegated "
                                      "but due to the expulsion of Kryvbas the team was allowed to remain in the PL\")"),
    ("2012/13", "Metalurh Zaporizhzhia"): ("ficou porque o Stal Alchevsk, 2º da First League, recusou o acesso (RSSSF: "
                                           "\"Metalurh Zaporizhzhja were to be relegated, but as Stal' Alchevs'k, who finished "
                                           "in second place in the 2012-13 First League, refused promotion, Metalurh was "
                                           "allowed to remain\")"),
    ("2020/21", "Mynai"): ("ficou com a vaga do Olimpik Donetsk, que desistiu (RSSSF: \"after the season, Olimpik Donets'k "
                           "withdrew; because of that, FC Mynaj were reinstated in the Premier League\")"),
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {}
_GOLS_FORA = ("empate nos pontos do confronto direto, desfeito pelos gols marcados fora de casa nele (nota da Wikipédia); o "
              "cálculo não tem esse critério")
EXPLICACOES: dict[str, list[str]] = {
    "1992/93": ["o rebaixamento foi cancelado depois da temporada (Wikipédia: \"Relegation was canceled after the season was "
                "over\"); a marca \"R\" de Veres Rivne e Zorya Luhansk na tabela está riscada, e os dois jogaram 1993/94"],
    "1999/00": [_GOLS_FORA + " (Metalist Kharkiv à frente do Metalurh Zaporizhzhia)"],
    "2001/02": [_GOLS_FORA + " (Metalurh Zaporizhzhia e Metalist Kharkiv)"],
    "2002/03": ["a tabela da Wikipédia marca só o Metalist Kharkiv como rebaixado; o quadro do artigo dá os dois, Metalist "
                "Kharkiv e Oleksandriya; pela RSSSF, a zona de queda é a do Metalurh Zaporizhzhia (15º, readmitido no lugar do "
                "Oleksandriya) e a do Metalist (16º), e o Oleksandriya (13º) saiu por falência (D-18: não caiu)"],
    "2007/08": ["as tabelas da Wikipédia (en) e da RSSSF contam o Metalist 4-0 Karpaty, de antes da decisão do CAS (02/08/2013) "
                "que anulou o jogo; a classificação fica com a derrota para os dois, como a tabela da Wikipédia uk (Metalist "
                "60 pontos, ainda 3º; UKR1-004)"],
    "2021/22": ["temporada interrompida depois da 18ª rodada pela invasão russa (24/02/2022): sem campeão e sem rebaixamento "
                "(RSSSF: \"abandoned due to Russian invasion\"); a classificação é a do momento da interrupção"],
}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
# edição sem campeão (D-31: só a nota da edição; UKR1-009)
SEM_CAMPEAO: dict[str, str] = {
    "2021/22": ("temporada interrompida depois da 18ª rodada pela invasão russa (24/02/2022): sem campeão e sem rebaixamento "
                "(RSSSF: \"Table at abandonment\"; oekrchamp: \"abandoned due to Russian invasion\"); a classificação é a do "
                "momento da interrupção"),
}
# jogo da matriz (antes do ogol) que valeu derrota para os dois: (temporada, mandante, visitante) -> motivo e fonte
MATRIZ_DOIS: dict[tuple, str] = {}
IGNORA_OGOL: dict[str, str] = {}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas da Wikipédia das temporadas, quando é outro que o de hoje
EPOCAS: dict[str, list[tuple[str, str, str]]] = {
    "Arsenal Kyiv": [("CSKA-Borysfen Kyiv", "1995/96", "1995/96"), ("CSKA Kyiv", "1996/97", "2000/01")],
    "Dnipro": [("Dnipro Dnipropetrovsk", "1992", "2015/16")],
    "Hoverla Uzhhorod": [("Zakarpattia Uzhhorod", "2001/02", "2009/10")],
    "Mariupol": [("Metalurh Mariupol", "1997/98", "2000/01"), ("Illichivets Mariupol", "2001/02", "2014/15")],
    "Mykolaiv": [("Evis Mykolaiv", "1992", "1992"), ("SC Mykolaiv", "1994/95", "1998/99")],
    "Naftovyk Okhtyrka": [("Naftovyk-Ukrnafta Okhtyrka", "2007/08", "2007/08")],
    "Oleksandriya": [("Polihraftekhnika Oleksandriya", "2001/02", "2001/02")],
    "SC Odesa": [("SKA Odesa", "1992", "1992")],
    "Spartak Ivano-Frankivsk": [("Prykarpattia Ivano-Frankivsk", "1992", "1999/00")],
    "Stal Kamianske": [("Stal Dniprodzerzhynsk", "2015/16", "2015/16")],
    "Vorskla Poltava": [("Vorskla-Naftohaz Poltava", "2003/04", "2004/05")],
    "Zirka Kropyvnytskyi": [("Zirka-NIBAS Kirovohrad", "1995/96", "1996/97"), ("Zirka Kirovohrad", "1997/98", "2003/04")],
    "Zorya Luhansk": [("Zorya-MALS Luhansk", "1992", "1994/95")],
}

COMPETICAO = {
    "slug": "ukr-1", "nome": "Campeonato Ucraniano", "nome_curto": "Ucraniano", "tipo": "liga", "nivel": 1,
    "pais": "UKR", "pais_nome": "Ucrânia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Ucraniano", "menu_painel": "Ucrânia · 1ª divisão",
    "do_painel": "do Campeonato Ucraniano", "o_painel": "o Campeonato Ucraniano",
    "observacao": "A liga da Ucrânia independente: a Vyshcha Liha de 1992 a 2007/08 e a Premier League desde 2008/09. "
                  "2021/22 foi interrompida na 18ª rodada pela invasão russa, sem campeão. Não inclui os campeonatos da "
                  "república soviética da Ucrânia (1921 a 1991), abaixo da liga soviética.",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
LIGA = list(TEMPORADAS)


def pontos(t: str) -> tuple[int, int, int]:
    return TRES if ano_inicio(t) >= 1994 else DOIS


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
            x["ativo"] = x["vitorias"] is not None and x["clube"] != ANULADOS_OGOL.get(t, ("",))[0]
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
        # W.O. de 2019/20: "{{small|{{small|+/-}}{{efn|name=karpaty}}}}" -> "+:-"
        limpo = re.sub(r"\{\{\s*small\s*\|\s*\{\{\s*small\s*\|\s*([+-])\s*/\s*([+-])\s*\}\}\s*(?:\{\{\s*efn[^{}]*\}\})?\s*\}\}",
                       r"\1:\2", limpo)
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
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start())})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho}


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"ukr1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
        # "ANU" no ogol da Ucrânia é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2021/22 (19 a 30)
        anu_jogo = o["resultado"] == "ANU" and not (t in INTERROMPIDA and (o.get("rodada") or 0) > 18)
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
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            OGOL_AVISOS[t].append(f"{m} x {v}: data corrigida para {corr[0]} ({corr[3]})")
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        if mando:
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"data corrigida: {corr[3]}"
        res.append({"data": o["data"], "hora": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""))
                                                       if x) or None, "pen": None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    "regular": bool(r) or not (o["fase"] or ""),
                    "fase_fixa": ((FASE_PLAYOFF.get(o["fase"], "Desempate") if t in PLAYOFF else "Desempate")
                                  if (o["fase"] or "") in FASES_OGOL else None)})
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
    """(Sem uso no ukr-1: o football-data não tem a liga ucraniana.)"""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "UKR.csv"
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
    for arq in sorted((DADOS / "espn").glob("ukr1_*.json")):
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
    """oekrchamp.html, a parte "As independent state": "1992    Tavriya Simferopil'", "1999/00 Dynamo Kyiv",
    "2021/22   abandoned due to Russian invasion" (fica fora)."""
    t = _texto_html((DADOS / "rsssf" / "oekrchamp.html").read_bytes().decode("latin-1"))
    t = t[t.find("As independent state"):t.find("Number of Wins")]
    res = {}
    for m in re.finditer(r"^(\d{4})(?:/(\d{2}))?\s+(\S.*?)\s*$", t, re.M):
        a = int(m.group(1))
        chave = f"{a}/{str(a + 1)[-2:]}" if m.group(2) else m.group(1)
        if not m.group(3).startswith("abandoned"):
            res[chave] = sem_pontos(m.group(3))
    return res


def texto_rsssf(arq: Path) -> str:
    """(As páginas desde 2022/23 vêm em UTF-16, com o BOM.)"""
    raw = arq.read_bytes()
    txt = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "")


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da página da temporada na RSSSF, pelo ano do fim: oekr92.html (1992), oekr93.html ... oekr09.html,
    oekr2010.html ... (a mesma página traz depois a copa e as divisões de baixo)."""
    f = ano_fim(t)
    nome = f"oekr{str(f)[-2:]}" if f < 2010 else f"oekr{f}"
    arq = DADOS / "rsssf" / f"{nome}.html"
    return (texto_rsssf(arq), f"https://www.rsssf.org/tableso/{nome}.html") if arq.exists() else None


# nomes curtos das páginas de temporada da RSSSF que o cadastro não reconhece sozinho
RSSSF_APELIDOS: dict[str, str] = {}
# só para as datas dos jogos (datas_fontes.py; UKR1-005): os nomes das rodadas da RSSSF que nem o cadastro nem o começo do
# nome resolvem (normalizados) e os nomes do transfermarkt que a votação não casa
RSSSF_APELIDOS_DATAS: dict[str, str] = {
    "metalurh m": "Mariupol", "metalurg m": "Mariupol", "metalurh zap zaporizhzhja": "Metalurh Zaporizhzhia",
    "casc borysphen": "Arsenal Kyiv", "cask borysphen": "Arsenal Kyiv", "csac borysphen": "Arsenal Kyiv",
    "cska borisphen kyjv": "Arsenal Kyiv",
}
TM_NOMES: dict[str, dict[str, str]] = {
    "2001/02": {"CSKA Kyiv": "Arsenal Kyiv"},   # (o Arsenal jogou o 1º turno como CSKA: o tm tem os dois nomes)
    "2013/14": {"Arsenal Kyiv": "Arsenal Kyiv"},   # (os 14 jogos anulados, que o pacote tem sem placar: UKR1-008)
}


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """(Sem uso no ukr-1: as páginas de temporada da RSSSF usam nomes curtos; as datas ficam as do ogol.)"""
    return []


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    return RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(sem_pontos(s), t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """(Sem uso no ukr-1: os W.O. vêm do ogol e das notas da matriz da Wikipédia.)"""
    return []


def zona_rsssf(t: str, cs: set) -> set:
    """A zona de queda pela tabela da página da temporada na RSSSF: os clubes abaixo da linha "-----" (rebaixados.notas_rsssf,
    com o trecho da 1ª tabela até a 1ª rodada). Vazia sem a linha (1992, 1992/93, 1993/94 a 1995/96, 2011/12, os anos com
    grupos: aí vale a marca da Wikipédia)."""
    pg = pagina_rsssf(t)
    if not pg:
        return set()
    txt = pg[0]
    i = next((k for k in (txt.find("Final Table"), txt.find("Table at abandonment"), txt.find("Table:")) if k >= 0), -1)
    if i < 0:
        return set()
    j = re.search(r"(?im)^\s*(round|tour|matchday)\s+1\b", txt[i:])
    zona = queda.notas_rsssf(txt[i:i + j.start()] if j else txt[i:i + 6000])["zona"]
    res = set()
    for n in zona:
        c = nome_rs_1(n, t)
        if c not in cs:
            raise SystemExit(f"{t}: clube da zona de queda da RSSSF sem cadastro na temporada: {n}")
        res.add(c)
    return res


def _br(d: str) -> str:
    return f"{date.fromisoformat(d):%d/%m/%Y}"


def datas_tm_rs(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """UKR1-005 (parecer de 26/12/2026, item 5): em jogo adiado ou antecipado o ogol dá a data da rodada; quando o
    transfermarkt e a RSSSF (a data própria do jogo: datas_fontes.py) dão os dois o mesmo outro dia, fica o deles
    (datas.data_por_fontes), com a nota, e a hora do ogol (a do dia errado) sai. Se o dia novo der a um clube dois jogos
    no mesmo dia, fica o do ogol. Com o transfermarkt e a RSSSF a um dia um do outro e os dois longe do ogol (2 dias ou
    mais), fica o ogol, com a nota das duas datas. UKR1-008: o jogo sem data (os anulados do Arsenal em 2013/14, que o
    ogol não tem) fica com a data do transfermarkt."""
    alvo = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Disputa"))
            and ("ogol" in j["fonte"] or not j["data"])]
    base = [{"m": j["m"], "v": j["v"], "gm": j["gm"] if j["gm"] is not None else (j.get("campo_np") or (None, None))[0],
             "gv": j["gv"] if j["gv"] is not None else (j.get("campo_np") or (None, None))[1]} for j in alvo]
    pg = pagina_rsssf(t)
    res, rz = datas_fontes.datas_das_fontes(t, base, lambda n: nome_rs_1(n, t), pg[0] if pg else None, ano_inicio(t),
                                            "/" not in t, TM_NOMES.get(t), RSSSF_APELIDOS_DATAS)
    por_dia = Counter((c, j["data"]) for j in jogos if j["data"] for c in (j["m"], j["v"]))
    mudou, novas, perto = [], [], []
    # (em passadas: no par com as datas trocadas pelo ogol, 2024/25 Vorskla x Polissya, o 2º jogo só muda depois do 1º)
    pend = [(j, d_tm, d_rs) for j, (d_tm, d_rs) in zip(alvo, res) if j["data"]]
    while True:
        bloqueados, moveu = [], False
        for j, d_tm, d_rs in pend:
            d, _, nota = datas_comum.data_por_fontes({"ogol": j["data"], "tm": d_tm, "rsssf": d_rs})
            if d == j["data"]:
                continue
            if any(por_dia[(c, d)] for c in (j["m"], j["v"])):
                bloqueados.append((j, d_tm, d_rs))
                continue
            for c in (j["m"], j["v"]):
                por_dia[(c, j["data"])] -= 1
                por_dia[(c, d)] += 1
            dias = abs((date.fromisoformat(d) - date.fromisoformat(j["data"])).days)
            mudou.append((dias, f"{j['m']} x {j['v']}: {j['data']} -> {d}"))
            j["obs"] = "; ".join(x for x in (j["obs"], nota + (", sem a hora do ogol" if j.get("hora") else "")) if x)
            j["data"], j["hora"] = d, None
            moveu = True
        if not moveu or not bloqueados:
            break
        pend = bloqueados
    for j, d_tm, d_rs in bloqueados:
        d = datas_comum.data_por_fontes({"ogol": j["data"], "tm": d_tm, "rsssf": d_rs})[0]
        ocorr.append(f"{j['m']} x {j['v']}: o transfermarkt e a RSSSF dão {d}, mas um dos clubes já joga nesse dia; fica a "
                     f"data do ogol ({j['data']})")
    for j, (d_tm, d_rs) in zip(alvo, res):
        if j["data"]:
            if d_tm and d_rs and d_tm != d_rs and j["data"] not in (d_tm, d_rs) \
                    and abs((date.fromisoformat(d_tm) - date.fromisoformat(d_rs)).days) == 1 \
                    and min(abs((date.fromisoformat(x) - date.fromisoformat(j["data"])).days) for x in (d_tm, d_rs)) >= 2:
                j["obs"] = "; ".join(x for x in (j["obs"], f"data do ogol, que pode ser a da rodada: o transfermarkt dá "
                                                 f"{_br(d_tm)} e a RSSSF {_br(d_rs)}") if x)
                perto.append(f"{j['m']} x {j['v']} ({j['data']}: tm {d_tm}, RSSSF {d_rs})")
        elif d_tm:
            j["data"] = d_tm
            j["fonte"] += " + transfermarkt"
            j["obs"] = "; ".join(x for x in (j["obs"], "data do transfermarkt (o ogol não tem o jogo)") if x)
            novas.append(f"{j['m']} x {j['v']} ({d_tm})")
    if mudou:
        n2 = sum(1 for k, _ in mudou if k >= 2)
        ocorr.append(f"{len(mudou)} datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da "
                     f"rodada ({n2} com 2 dias ou mais de diferença, {len(mudou) - n2} com 1 dia; UKR1-005): "
                     + "; ".join(x for _, x in mudou))
    if perto:
        ocorr.append(f"{len(perto)} jogos com o transfermarkt e a RSSSF a um dia um do outro, longe do ogol: fica a data do "
                     f"ogol, com a nota das duas: " + "; ".join(perto))
    if novas:
        ocorr.append(f"{len(novas)} jogos sem data no ogol com a data do transfermarkt (UKR1-008): " + "; ".join(novas))
    ocorr.append(f"datas conferidas: transfermarkt {rz['tm_casados']} jogos casados ({rz['tm']} no calendário), RSSSF "
                 f"{rz['rsssf_com_data']} com a data própria do jogo")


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
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"],
            pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
# linha de tabela da RSSSF da Ucrânia: " 1.Dynamo Kyiv                    30  27  3  0  85-18  84  Champions" (páginas de
# temporada), " 1. Dynamo Kyiv     34  24  7  3  65-17  79" e, em 1992, " A:   1 Tavria Simpheropol    18 11  6  1  30- 9   28"
# (o grupo na frente da 1ª linha; "_7": o empate decidido no confronto direto)
LINHA_TAB = re.compile(r"^\s*(?:([A-Z]):\s+)?_?(?:(\d+)(?:\.\s*|\s+))?(\S.*?[^\s.])[.\s]+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*"
                       r"[:-]\s*(\d+)\s+(-?\d+)(?:\s.*)?$")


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
    """Tabela de outra competição no mesmo artigo: a 2ª divisão (First League, Persha Liha) e as barragens de acesso e
    rebaixamento ("relegation play-offs", "promotion")."""
    return bool(re.search(r"(?i)first league|persha liha|promotion|qualification|relegation play-?offs?\b",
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
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). 1992: os grupos A e
# B; de 2016/17 a 2019/20: o grupo do título ("Championship round") e o de rebaixamento ("Relegation round")
FASES_WIKI = [("group a", ("Primeira fase", "Grupo A")), ("group b", ("Primeira fase", "Grupo B")),
              ("championship round", ("Grupo do título", None)), ("relegation round", ("Grupo de rebaixamento", None)),
              ("first stage", ("Fase regular", None)), ("regular season", ("Fase regular", None))]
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
MATRIZ_COM_DATAS_OGOL: set = set(GRUPOS)   # 1992: os dois grupos pela matriz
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
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a matriz da Wikipédia")
        # grupo do título e de rebaixamento: a base são os jogos da fase anterior dos seus clubes (a conferência soma os
        # dois quando isso fecha melhor com a tabela: 2001/02)
        # (1945/46: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo, 8 + 10 = 18 jogos)
        base = [k for k in jogos if k["fase"] == "Primeira fase" and
                ({k["m"], k["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (k["m"] in cs or k["v"] in cs))] \
            if fase.startswith("Grupo d") else []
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
        # 1992: a final entre os primeiros dos dois grupos e a disputa do 3º lugar entre os segundos, em jogo único, pela
        # RSSSF ("1-2 / Tavria Simpheropol - Dinamo Kiev   1 : 0"); data e hora do ogol depois, pelo par e pelo placar
        sec = (pagina_rsssf(t) or ("", ""))[0]
        decisoes = []
        for rot, fase, grupo in (("1-2", "Final", None), ("3-4", "Disputa do 3º lugar", None)):
            lin = re.search(rf"(?m)^\s*{rot}\s*\n\s*(\S.*?)\s+-\s+(\S.*?)\s+(\d+)\s*:\s*(\d+)\s*$", sec)
            if not lin:
                raise SystemExit(f"{t}: {fase.lower()} sem a linha da RSSSF")
            a, b = nome_rs_1(lin.group(1), t), nome_rs_1(lin.group(2), t)
            if a is None or b is None:
                raise SystemExit(f"{t}: {fase.lower()} sem cadastro: {lin.group(0).strip()}")
            gm, gv = int(lin.group(3)), int(lin.group(4))
            if gm == gv:
                raise SystemExit(f"{t}: {fase.lower()} empatada: {lin.group(0).strip()}")
            jogos.append({"m": a, "v": b, "nm": lin.group(1), "nv": lin.group(2), "gm": gm, "gv": gv, "fase": fase,
                          "grupo": grupo, "rodada": None, "data": None, "hora": None, "fonte": "RSSSF", "fonte_id": None,
                          "especial": None, "pen": None, "obs": "jogo único em campo neutro (mando pela ordem da RSSSF)"})
            decisoes.append((a, b) if gm > gv else (b, a))
        topo = [c for par in decisoes for c in par]
        resto = sorted((x_ for e in etapas for x_ in e["tb"]["ativos"] if x_["clube"] not in topo),
                       key=lambda x_: (x_["posicao"], -pub_wiki(x_, pts)[6], -(pub_wiki(x_, pts)[4] - pub_wiki(x_, pts)[5])))
        ordem = topo + [x_["clube"] for x_ in resto]
        fonte_ordem = ("RSSSF e Wikipédia (do 1º ao 4º pela final e pela disputa do 3º lugar; os outros pela posição no "
                       "grupo, depois pontos e saldo)")
        formato = (f"dois grupos de {len(etapas[0]['tb']['ativos'])} (turno e returno); final entre os primeiros dos grupos "
                   "e disputa do 3º lugar entre os segundos, em jogo único; os números da classificação são os dos grupos")
        return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
                "numeros": None, "ogol": False}
    final = next((tb for tb in W["tbs"] if re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))), None)
    if final:
        ordem = [x["clube"] for x in final["ativos"] or final["times"]]
        fonte_ordem = "Wikipédia (classificação final, depois dos confrontos de colocação)"
    else:
        ordem = [x["clube"] for nome in ("Grupo do título", "Segunda fase", "Grupo de rebaixamento") for e in etapas
                 if e["fase"] == nome for x in e["tb"]["ativos"]]
        ordem += [x["clube"] for e in etapas for x in e["tb"]["ativos"] if x["clube"] not in ordem]
        fonte_ordem = "Wikipédia (grupo do título, depois o de rebaixamento)"
    formato = "fase regular; depois, o grupo do título e o de rebaixamento em turno e returno"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


# clube que desistiu no meio da temporada, com os resultados anulados (fora das tabelas; o ogol não tem os jogos):
# temporada -> (clube, motivo e fonte)
ANULADOS_OGOL: dict[str, tuple[str, str]] = {
    "2013/14": ("Arsenal Kyiv", "o Arsenal Kyiv pediu falência e desistiu em 29/10/2013, na 14ª rodada; os resultados "
                                "dele foram anulados e ele saiu da tabela (Wikipédia: \"Club officially expelled from the "
                                "league\"; RSSSF: \"record at withdrawal\")"),
}
# nota da matriz que diz que o resultado não saiu de campo (não jogado, interrompido, W.O.)
FORA_DE_CAMPO = re.compile(r"(?i)awarded|walk ?over|forfeit|technical|not (?:to )?conduct|interrupted|abandon|expell?ed|"
                           r"fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive)|would not travel|refused")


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
    elif len(grupos_tb) == 2:   # desde 2015/16: play-off e play-out com a metade dos pontos da fase regular
        formato = (f"fase regular em turno e returno; depois, o play-off do título ({len(grupos_tb[0]['ativos'])} clubes) e o "
                   f"play-out ({len(grupos_tb[1]['ativos'])} clubes) em turno e returno, com a metade dos pontos da fase "
                   "regular (arredondada para cima)")
    else:
        formato = "fase regular em turno e returno; depois, um grupo final em turno e returno"
    if fixos:
        formato += "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """A coluna "Top goalscorer" da lista de campeões da Wikipédia ("List of Ukrainian football champions"), linha a linha
    desde 1992: "{{flagicon|UKR}} [[Oleksandr Hladky]] ([[FC Kharkiv]], 13 goals)"; os empates separados por <br>."""
    txt = (DADOS / "wikipedia" / "List of Ukrainian football champions.wiki").read_text(encoding="utf-8")
    txt = txt[txt.find("==List of winners since the post-Soviet independence=="):txt.find("==Performance by club==")]
    por_titulo = {wiki_titulo(t): t for t in LIGA}
    res = []
    for linha in re.split(r"\n\|-", txt):
        m = re.search(r"\[\[([^\]|]+)\|", linha)
        t = por_titulo.get(m.group(1).strip()) if m else None
        if t is None:
            continue
        achou = re.findall(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]\s*\(\[\[([^\]|]+)(?:\|[^\]]*)?\]\],\s*(\d+) goals?\)", linha)
        if not achou:
            ocorr[t].append("artilheiro sem a linha na lista de campeões da Wikipédia")
        for alvo, nome, clube_alvo, gols in achou:
            c = clubes.link(clube_alvo, None, t)
            if c is None:
                ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da Wikipédia: {nome or alvo} ({clube_alvo})")
            res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(nome or alvo, re.sub(r"\s*\(.*?\)$", "", nome or alvo)),
                        "clube": clubes.exibicao(c) if c else None, "gols": int(gols),
                        "fonte": "Wikipédia (List of Ukrainian football champions)"})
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

    wikis = {t: ler_wiki(t) for t in LIGA}
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if (DADOS / "ogol" / f"ukr1_{t.replace('/', '-')}.json").exists()}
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
        for d, m, v, gm, gv, fase, obs, fonte, *extra in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": None, "regular": False,
                            "fase_fixa": fase, **(extra[0] if extra else {})})

    mapa_espn = votar_espn(ogol, espn)

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in OGOL_CLUBE_ERRADO.items() if t_ == t)
        ocorr[t].extend(OGOL_AVISOS.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        if t in MATRIZ_COM_DATAS_OGOL:
            # fases que o ogol não separa (a rodada recomeça em "R1" na 2ª fase): base na matriz da Wikipédia, que separa as
            # fases; data e hora do ogol, pelo par e pelo placar (um jogo só)
            est = liga_wiki_fases(t, W, pts, ocorr[t])
            usados_og: set = set()
            for j in est["jogos"]:
                cand = [o for o in ogol[t] if (o["m"], o["v"], o["gm"], o["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])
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
            est = (liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(t, W, pts, ocorr[t])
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
            for k_, tr in enumerate(livres):
                if len(tr) != len(e_["tb"]["ativos"]):
                    continue
                f_ = []
                ok = casar_tabela.casar(tr, e_["tb"]["ativos"],
                                        lambda n: set(clubes.familia(nome_rs_1(n, t))) if nome_rs_1(n, t) else set(),
                                        lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], f_)
                if ok:
                    e_["rs"], e_["fonte_rs"] = ok, url_rs
                    livres.pop(k_)
                    break
                faltam = faltam or f_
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
            # ---- mando trocado pelo ogol (HUN1-007): o jogo do ogol que não está na matriz da Wikipédia e cujo par invertido
            # está, com os mesmos gols de cada clube (ou o mesmo placar escrito), fica com o mando da matriz
            # (na ordem dos jogos: o conjunto mudava a ordem das ocorrências de uma execução para outra)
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
            rs_jogos = []   # (os jogos das páginas da RSSSF ficam fora: nomes curtos, sem a conferência jogo a jogo)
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
                            txt = f" (igual ao {' e à '.join(vt)})" if vt else ""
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
            for (m, v), pl in mz_w.items():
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
                    if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] in (m, v):
                        # resultados anulados (o clube desistiu no meio da temporada): o jogo fica sem placar (n/p), com o
                        # de campo na observação, fora das tabelas
                        j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": "Liga", "grupo": None,
                             "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None,
                             "especial": "n/p", "pen": None, "campo_np": (gm, gv),
                             "obs": f"jogo anulado ({gm}-{gv} em campo, pela matriz da Wikipédia): {ANULADOS_OGOL[t][1]}"}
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
            # ---- resultado mudado pela federação ou por tribunal (TRIBUNAL; UKR1-004, UKR1-006)
            for (t_, m_, v_, d_), (tipo, oficial, campo, motivo) in TRIBUNAL.items():
                if t_ != t:
                    continue
                cand = [j for j in jogos if (j["m"], j["v"], j["data"]) == (m_, v_, d_)]
                if len(cand) != 1:
                    raise SystemExit(f"{t}: TRIBUNAL sem o jogo {m_} x {v_} ({d_})")
                j = cand[0]
                USADOS_TRIBUNAL.add((t_, m_, v_, d_))
                antes = f"{j['gm']}-{j['gv']}"
                if tipo == "derrota_dois":
                    j["gm"] = j["gv"] = None
                    j.update(dois=True, especial="awd", campo=None)
                    j["obs"] = f"derrota para os dois ({campo[0]}-{campo[1]} em campo): {motivo}"
                else:
                    j["gm"], j["gv"] = oficial
                    j["especial"], j["campo"] = "awd", None
                    venc = m_ if oficial[0] > oficial[1] else v_
                    j["obs"] = (fora_de_campo.observacao({"tipo": "awd", "placar_campo": campo}, "decisão da federação", venc)
                                + f": {motivo}")
                ocorr[t].append(f"{m_} x {v_} ({d_}): {'derrota para os dois' if tipo == 'derrota_dois' else 'W.O., fica ' + f'{oficial[0]}-{oficial[1]}'} "
                                f"(decisão fora de campo; o jogo tinha {antes})")
            # ---- conferência: matriz da Wikipédia, football-data, RSSSF
            por_par = defaultdict(list)
            for j in jogos:
                # (o play-off do título não está na matriz da liga; os anulados ficam sem placar; o jogo extra e a derrota
                # para os dois, também não)
                if (not j["fase"].startswith(("Play-off", "Desempate")) and j["especial"] != "n/p" and not j.get("dois")):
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

        # ---- matriz da Wikipédia (antes do ogol) com o placar invertido num jogo: inverte só quando, com isso, os dois
        # clubes passam a fechar exatamente com as duas tabelas publicadas (a da Wikipédia e a da RSSSF), que concordam
        # entre si; não há outra fonte jogo a jogo (como no tch-1)
        if not era_ogol:
            # derrota para os dois (nota da matriz "lost by both teams", ou a RSSSF): o jogo fica sem placar, com o de campo
            # na observação, e conta uma derrota para cada, sem gols
            for e in etapas:
                for j in e["jogos"]:
                    k_ = (t, j["m"], j["v"])
                    if not (k_ in MATRIZ_DOIS or re.search(r"(?i)lost by both", j["obs"] or "")) or j["gm"] is None:
                        continue
                    motivo = MATRIZ_DOIS.get(k_) or "nota da matriz da Wikipédia: " + (j["obs"] or "").split(": ", 1)[-1]
                    j["obs"] = f"derrota para os dois (em campo {j['gm']}-{j['gv']}): {motivo}"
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
            if not era_ogol and (len(etapas) == 1 or t in FINAL_GRUPOS):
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
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Disputa"))]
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
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas if e["fase"].startswith("Grupo d") for x in e["tb"]["ativos"]}
        prox = LIGA[LIGA.index(t) + 1] if t != LIGA[-1] else PROXIMA
        notas_queda: dict[str, str] = {}
        if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] not in ordem:   # o clube dos jogos anulados, no fim, sem números
            ordem.append(ANULADOS_OGOL[t][0])
        for c, (pos_, motivo) in POSICAO_OFICIAL.get(t, {}).items():   # posição oficial fora da ordem da tabela
            ordem.remove(c)
            ordem.insert(pos_ - 1, c)
            ocorr[t].append(f"{c} em {pos_}º: {motivo}")
        if prox not in clubes_de:   # a temporada seguinte ainda não tem jogos (2027): a marca da Wikipédia
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if caiu_marca(x)}
            rebaixados |= REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]
        else:
            # D-18 (parecer de 26/12/2026, UKR1-001/002): só a zona de queda é rebaixamento; quem saiu fora dela por motivo
            # não esportivo "não caiu", e quem estava nela e ficou é "rebaixado em campo, readmitido" (situacao_queda)
            da_liga_t = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}   # (o anulado de 2013/14 fica de fora)
            # na 1ª fase dos anos com grupos, "R" é a vaga no grupo de rebaixamento: aí só os grupos contam
            com_grupo = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
            marca_w = {x["clube"] for e in com_grupo for x in e["tb"]["ativos"]
                       if caiu_marca(x)}
            antigo = {c for c in ordem if c not in clubes_de[prox] and c in da_liga_t and (t, c) not in NAO_REBAIXADOS}
            fora_z = {c for (t_, c) in FORA_DA_ZONA if t_ == t}
            zona = (zona_rsssf(t, da_liga_t) | marca_w) - fora_z
            q = queda.situacao_queda([c for c in ordem if c in da_liga_t], zona, clubes_de[prox],
                                     nao_rebaixados={c: m for (t_, c), m in NAO_REBAIXADOS.items() if t_ == t},
                                     saidas={c: m for (t_, c), m in SAIDAS.items() if t_ == t},
                                     readmitidos={c: m for (t_, c), m in READMITIDOS.items() if t_ == t})
            rebaixados = {c for c, r in q.items() if r["rebaixado"]}
            if t not in INTERROMPIDA:
                notas_queda = {c: r["nota"] for c, r in q.items() if r["nota"]}
                ocorr[t] += [r["ocorrencia"] for r in q.values() if r["ocorrencia"]]
            for c in sorted(antigo - rebaixados):
                ocorr[t].append(f"{c}: não está na temporada seguinte, mas não caiu (D-18; fora da zona de queda): "
                                f"{SAIDAS.get((t, c), 'motivo não achado')}")
            for c in ordem:
                if (t, c) in NAO_REBAIXADOS:
                    ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
            for c, m in ((c, m) for (t_, c), m in READMITIDOS.items() if t_ == t):
                ocorr[t].append(f"{c}: na zona de queda, mas jogou a temporada seguinte (rebaixado em campo, readmitido): {m}")
            readm = {c for (t_, c) in READMITIDOS if t_ == t}
            if marca_w and marca_w - fora_z - readm != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                                f"({', '.join(sorted(marca_w))})")
        if t in INTERROMPIDA:   # 2021/22: sem campeão e sem rebaixamento
            for c in sorted(rebaixados):
                ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu (temporada interrompida, sem "
                                f"rebaixamento): {NAO_REBAIXADOS.get((t, c), 'sem o motivo nas fontes')}")
            rebaixados = set()
        campeao = None if t in INTERROMPIDA else ordem[0]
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
            if notas_queda.get(c):   # saiu da liga sem cair, ou caiu em campo e ficou (D-18)
                obs.append(notas_queda[c])
            if c in REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]:
                obs.append(REBAIXADOS_SEM_SEGUINTE[t][1])
            if c in POSICAO_OFICIAL.get(t, {}):
                obs.append(POSICAO_OFICIAL[t][c][1])
            if t in VAGA_VENDIDA and c == VAGA_VENDIDA[t][0]:
                obs.append(f"linha oficial: soma os 17 jogos do {VAGA_VENDIDA[t][1]} (rodadas 1 a 17), que lhe vendeu a vaga; "
                           f"nos jogos, cada um com o seu clube (D-70)")
            if t in ANULADOS_OGOL and c == ANULADOS_OGOL[t][0]:
                obs.append(f"sem números (resultados anulados): {ANULADOS_OGOL[t][1]}")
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

        # ---- mando com as fontes divididas (UKR1-007): fica o do ogol, com a nota
        for (t_, m_, v_, d_), extra in MANDO_DIVIDIDO.items():
            if t_ != t:
                continue
            cand = [j for j in jogos if (j["m"], j["v"], j["data"]) == (m_, v_, d_)]
            if len(cand) != 1:
                raise SystemExit(f"{t}: MANDO_DIVIDIDO sem o jogo {m_} x {v_} ({d_})")
            j = cand[0]
            j["obs"] = "; ".join(x for x in (j["obs"], f"mando com as fontes divididas: o ogol e as matrizes da Wikipédia (en e "
                                             f"uk) dão este; o transfermarkt e a RSSSF dão {v_} {j['gv']}-{j['gm']} {m_}"
                                             + (f" ({extra})" if extra else "") + "; fica o do ogol") if x)
        # ---- datas: transfermarkt e RSSSF contra o ogol (UKR1-005) e a do transfermarkt no jogo sem data (UKR1-008)
        if era_ogol or t in MATRIZ_COM_DATAS_OGOL:
            datas_tm_rs(t, jogos, ocorr[t])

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
            # hora local (PE-T1): a do ogol vem no horário de Brasília; a do football-data, no do Reino Unido; a da ESPN, em
            # UTC. A hora do ogol que passa da meia-noite na hora local é a que ele põe quando não tem a hora (a meia-noite
            # do dia do jogo, vista de Brasília: 19:00 a 22:00): fica sem hora, contada nas ocorrências da temporada
            hora = None
            for fonte_h, d_h, h_h in (("ogol", j["data"], j["hora"]), ("football-data", (x or {}).get("data"),
                                                                        (x or {}).get("hora"))):
                if hora or not (d_h and h_h):
                    continue
                if fuso.mudou_dia(d_h, h_h, fonte_h, "ukr-1"):
                    MEIA_NOITE[t].append(f"{j['m']} x {j['v']} ({d_h}, {h_h} no {fonte_h})")
                    continue
                hora = fuso.hora_local(d_h, h_h, fonte_h, "ukr-1")
            if not hora and e:
                local = e["utc"].astimezone(OSLO)
                if local.date().isoformat() == j["data"]:
                    hora = local.strftime("%H:%M")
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
                "resultado_especial": j["especial"], "estadio": (e or {}).get("estadio"),
                "cidade": (e or {}).get("cidade") or j.get("cidade"), "publico": (e or {}).get("publico") or j.get("publico"), "fonte": " + ".join(fontes), "fonte_id": "|".join(ids) or None,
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
            "pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a "
            "diferença fica em ajuste_pontos)"
            if metade else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
            SEM_CAMPEAO.get(t, ""),
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": est["formato"] + ("; interrompido depois da 18ª rodada (invasão russa, 24/02/2022), sem campeão e "
                                         "sem rebaixamento" if t in INTERROMPIDA else ""),
            "campeao": clubes.exibicao(campeao) if campeao else None,
            "vice": clubes.exibicao(ordem[1]) if campeao else None,
            "co_campeao": None,
            "fontes": (("Wikipédia + ogol + RSSSF" if t in MATRIZ_COM_DATAS_OGOL else
                        "RSSSF + Wikipédia" if etapas else "RSSSF")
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

    if set(TRIBUNAL) - USADOS_TRIBUNAL:
        raise SystemExit(f"decisão de tribunal sem o jogo: {sorted(set(TRIBUNAL) - USADOS_TRIBUNAL)}")
    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    # (UKR1-010, D-29 a 1: a cidade de cada época vai na observação do clube; o clubes.csv da Europa ainda não tem a
    # coluna: entra quando o pacote comum a tiver, pedido em 26/12/2026)
    com_obs = "observacao" in CAMPOS_PACOTE["clubes"].split(",")
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])]),
                                  **({"observacao": clubes.CIDADES_DA_EPOCA.get(c)} if com_obs else {})})
    tab["paises"] = [{"codigo": "UKR", "nome": "Ucrânia", "confederacao": "UEFA"}]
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
    for t_, js in MEIA_NOITE.items():   # (a hora que o ogol põe quando não a tem: fica sem hora)
        ocorr[t_].append(f"{len(js)} jogo{'s' if len(js) > 1 else ''} com a hora da fonte depois da meia-noite na hora "
                         f"local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: "
                         + "; ".join(js[:5]) + (f"; e mais {len(js) - 5}" if len(js) > 5 else ""))
    relatorio(linhas_rel, ocorr, tab, criterios, mapa_espn)


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_hora = sum(1 for x in tab["partidas"] if x["hora"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Ucraniano — coleta de dados", "",
        "Gerado por `python coleta/ukr-1/importar.py`. Pacote em `data/coleta/ukr-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}: a liga da Ucrânia independente, a Vyshcha Liha de 1992 a 2007/08 e a Premier League "
        "desde 2008/09 (34 campeões; 2021/22 interrompida na 18ª rodada pela invasão russa, sem campeão). Ficam de fora os "
        "campeonatos da república soviética da Ucrânia (1921 a 1991, abaixo da liga soviética), as barragens com a 2ª "
        "divisão, os play-offs pela vaga europeia e 2026/27.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_hora} com a hora local), {gols} gols, {len(tab['clubes'])} clubes. Sem a ESPN e sem o "
        "football-data (não têm a liga ucraniana): sem autores dos gols nem cartões.", "",
        "**Fontes:**",
        "- ogol (zerozero): base dos jogos, com data, hora (no horário de Brasília; no pacote, a hora local da Ucrânia) e rodada; calendários em `data/cache/ogol-ukr-1/` (a primavera de "
        "1992 é a edição \"1991/92\" do ogol);",
        "- Wikipédia (en): matriz de resultados (conferência jogo a jogo e os jogos que o ogol não tem), tabelas (ordem "
        "oficial, punições, notas) e a lista de campeões (\"List of Ukrainian football champions\", com os artilheiros);",
        "- RSSSF: a página de cada temporada (tableso/oekrYY.html; a tabela, conferida com a da Wikipédia; a zona de queda, "
        "pela linha \"-----\", e as notas de quem saiu ou ficou; a data própria de cada jogo nas rodadas), a final e a "
        "disputa do 3º lugar de 1992, o jogo extra pelo título de 2005/06 e a lista de campeões (oekrchamp.html);",
        "- transfermarkt (desde 26/12/2026): o calendário de cada temporada (`data/coleta/ukr-1/transfermarkt/cal/`, as "
        "páginas que a revisão UKR1 baixou em 25/12/2026, reduzidas aos jogos; o tm não tem 1992/93), só para as datas: "
        "com a RSSSF, contra a data da rodada que o ogol dá ao jogo adiado (`datas_fontes.py`), e a data dos jogos que o "
        "ogol não tem (os anulados do Arsenal em 2013/14).", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Pontos 2-1-0 até 1993/94 e 3-1-0 desde 1994/95. Placar do ogol diferente da matriz da "
        "Wikipédia: fica o que fecha com as tabelas. Jogo decidido fora de campo (\"ANU\", \"DA\" ou \"WO\" no ogol, sem "
        "placar): o placar da matriz, com a marca \"awd\"; W.O. que as tabelas contam sem os gols (até 2004/05, em 2015/16 e "
        "em 2019/20): o 3-0, sem os gols. Resultado mudado pela federação ou por tribunal (`TRIBUNAL`): o oficial, com o de "
        "campo na observação (2007/08 Metalist x Karpaty, derrota para os dois; 2012/13 Zorya x Dnipro, W.O.). Rebaixado "
        "(D-18, revisão de 26/12/2026): só quem terminou na zona de queda (a linha da RSSSF e a marca da Wikipédia) e não "
        "está na temporada seguinte; quem saiu fora da zona (falência, expulsão, licença, desistência, fusão, a guerra) "
        "\"não caiu\", e quem caiu em campo e ficou é \"rebaixado em campo, readmitido\", com o motivo. Datas: as do ogol; "
        "quando o transfermarkt e a RSSSF dão os dois o mesmo outro dia (o ogol põe o jogo adiado na data da rodada), fica o "
        "deles, sem a hora do ogol (datas.data_por_fontes).", "",
        "**Formatos:** 1992 em dois grupos de 10 (turno e returno), com a final e a disputa do 3º lugar em jogo único; "
        "pontos corridos de 1992/93 a 2015/16 e desde 2020/21; de 2016/17 a 2019/20, fase regular de 12 e depois o grupo do "
        "título e o de rebaixamento (6 cada, turno e returno), com os pontos da fase regular.", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_ukr.py` (identidade 1, Guilherme, 16/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 16/12/2026, com a regra da Europa por cima (D-230 e D-232, "
        "26/12/2026: clube refundado é outro clube): o Karpaty Lviv (2020), o Metalist Kharkiv (2019) e o Obolon Kyiv (2013, "
        "o ex-Obolon-Brovar) com chave própria, à parte do Karpaty de 1963, do Metalist de 1925 e do Obolon de 1992 (a "
        "Wikipédia uk tem um artigo para cada um). Metalist Kharkiv separado do Metalist 1925 Kharkiv (que hoje se chama "
        "FC Kharkiv); o FC Kharkiv de 2005/06 a 2008/09 é outro clube; os dois Kryvbas (1959-2013 e 2020) juntos (as duas "
        "Wikipédias têm um artigo só); Dnipro separado do Dnipro-1; Arsenal Kyiv com o CSKA Kyiv; Mariupol com o Metalurh e "
        "o Illichivets.",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`; a RSSSF usa "
        "transliterações russas e alemãs nos primeiros anos e eslovacas nos últimos).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época, nas entradas "
        "`epoca:`.", "",
        "## O que não deu para coletar", "",
        "- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga ucraniana.",
        "- **Cidade de cada época** (D-29 a 1; UKR1-010): o Shakhtar, o Zorya, o Olimpik e o Stal jogaram longe de casa "
        "desde 2014 (guerra no Donbass); o texto está em `CIDADES_DA_EPOCA` (clubes_ukr.py), mas o clubes.csv da Europa "
        "ainda não tem a coluna `observacao` (pedido ao código comum).",
        "- **Mando de 4 pares com as fontes divididas** (UKR1-007): 2009/10 Shakhtar x Zorya e 2014/15 Mariupol x Volyn, "
        "Chornomorets e Dynamo; o ogol e as matrizes en e uk dão um mando, o transfermarkt e a RSSSF o outro. Fica o do "
        "ogol, até uma 4ª fonte.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
