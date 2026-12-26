"""Monta o pacote do campeonato andorrano (and-1), 1994/95 a 2025/26, e o relatório docs/coleta/and-1.md.

Escopo (Guilherme, 23/12/2026, opção B e identidade 1): ver coleta/and-1/edicoes.py. 1994/95, só o campeão; 1995/96, só a
tabela final (montar_antigas). Desde 1996/97, os jogos pela matriz de resultados da Wikipédia (en), fase a fase (a fase
regular e os grupos do título e do rebaixamento), com a rodada e a data das rodadas da RSSSF (casar_rsssf; a RSSSF é a 3ª
fonte do placar) e, desde 2008/09, a data, a hora e a rodada do ogol pelo par e pelo placar (o ogol confere os placares;
em 2008/09 e 2009/10 ele só tem a 1ª fase). A base é a matriz também nos anos do ogol, como no mda-1 desde 2022/23: o ogol
não separa as fases (a 1ª fase em três turnos de 2016/17 a 2021/22, os grupos finais como "POff" e "POut" sem rodada).
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (a página de cada temporada), casadas pelo nome e pelos
números. Campeões: RSSSF (andochamp.html); artilheiros: o voto da Wikipédia (en e es), da RSSSF, do ogol e do
transfermarkt (ajuste de 25/12/2026; `artilheiros`).
Sem autores dos gols (a RSSSF não os traz na liga), sem a ESPN e sem o football-data.

O importador veio do do mda-1 (as funções que só a Moldávia usava ficaram, vazias) e, para as edições só com o campeão ou
só com a tabela, do do kvx-1 (montar_antigas).

Uso: python coleta/and-1/importar.py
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
import clubes_and as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import notas_wiki  # noqa: E402
import intervalos  # noqa: E402  (D-228: as notas padrão da Europa, 26/12/2026)
import wiki_gre  # noqa: E402
from edicoes import (ANTIGAS, DADOS, GRUPOS, INTERROMPIDA, OGOL_DESDE, RAIZ, SO_TABELA, TEMPORADAS, WIKI,  # noqa: E402
                     ano_fim, ano_inicio, janela, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "and-1.md"
OSLO = ZoneInfo("Europe/Andorra")   # fuso dos jogos (o nome vem do importador do nor-1)
LONDRES = ZoneInfo("Europe/London")
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2026/27"   # a temporada depois da última do escopo (o ogol já tem: só para saber quem caiu)
FINAL_GRUPOS: set = set()
# os grupos finais começam com a metade dos pontos da fase regular: nenhum em Andorra (os pontos vão inteiros)
METADE: set = set()
PLAYOFF_EUROPA: set = set()
DESEMPATE_OGOL: dict[tuple, str] = {}

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo intermediário": 5, "Grupo de rebaixamento": 6,
               "Desempate": 7, "Semifinal": 8, "Disputa do 3º lugar": 9, "Final": 10, "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {}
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
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {}
# clube trocado num jogo do ogol: id -> (lado, chave certa, motivo)
CLUBE_OGOL_JOGO: dict[str, tuple[str, str, str]] = {}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {}
# data das rodadas da RSSSF que não pode estar certa (o clube com dois jogos no mesmo dia): (temporada, mandante,
# visitante, data) -> motivo. O jogo fica sem data
DATA_RSSSF_ERRADA: dict[tuple, str] = {}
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
# o mesmo jogador com outra grafia nas fontes dos artilheiros: fica a do artigo dele na Wikipédia em inglês
ARTILHEIROS_NOME: dict[str, str] = {"Guillaume López": "Guillaume Lopez"}
# nome da lista de campeões da RSSSF -> chave (quando o cadastro não o reconhece sozinho)
CAMPEAO_RSSSF: dict[str, str] = {}
# clube que desistiu no meio da temporada, com os jogos restantes dados por 3-0 aos adversários ("DA" no ogol, sem placar):
# temporada -> (clube, motivo e fonte). O placar dos outros "DA" sai da matriz da Wikipédia
WO_DA: dict[str, tuple[str, str]] = {}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
_SEM_SEGONA = ("não havia rebaixamento (a Segona Divisió só foi criada em 1999: \"No teams were relegated, as the "
               "Segona Divisió was introduced in 1999\", Wikipédia, \"1995–96 Primera Divisió\"); o clube não está na "
               "temporada seguinte, sem o motivo nas fontes")
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1995/96", "Construccions Emprim"): ("desistiu da liga depois da temporada (Wikipédia, \"1995–96 Primera Divisió\": "
                                         "\"Construccions Emprim withdrew from the league after the season\"); não havia "
                                         "rebaixamento"),
    ("1996/97", "Aldosa"): _SEM_SEGONA, ("1996/97", "Les Bons"): _SEM_SEGONA, ("1996/97", "Spordany Juvenil"): _SEM_SEGONA,
    ("1997/98", "Veterans d'Andorra"): ("não houve rebaixamento (RSSSF, ando98.html: \"NB: no relegation\"); o clube não "
                                       "está em 1998/99, sem o motivo nas fontes"),
    ("1999/00", "Constel·lació Esportiva"): ("a FAF o proibiu de jogar 2000/01 e, em 21/11/2000, o rebaixou e suspendeu por "
                                             "sete anos, por compra de votos e irregularidades financeiras (RSSSF, ando00.html: "
                                             "\"the Andorran FA first forbade Constel-lació to participate in the 2000/01 "
                                             "competition and on November 21, 2000, relegated the club and suspended it for "
                                             "seven (7!) years\"); o Sporting d'Escaldes, 7º e último, ficou na 1ª divisão "
                                             "por isso"),
    ("2025/26", "UE Santa Coloma"): ("2º colocado, não caiu em campo: a tabela da Wikipédia o marca como rebaixado à "
                                     "Segona Divisió de 2026/27 (\"Relegation to the 2026–27 Segona Divisió\"), com a nota "
                                     "\"UE Santa Coloma and Rànger's failed to obtain a UEFA license\"; o calendário de "
                                     "2026/27 do ogol não o tem (e tem o Sporting Club d'Escaldes, 2º da Segona Divisió, no "
                                     "lugar); nenhuma fonte dá o motivo inteiro (a licença?), a confirmar"),
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
# temporadas em que "rebaixado" é a marca da Wikipédia
REBAIXADOS_PELA_MARCA: set = set()
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {
    "2014/15": ("a tabela do grupo de rebaixamento da RSSSF (ando2015.html) tira 3 pontos do FC Encamp (\"[-3]\", sem o "
                "motivo: 21 pontos com 7 vitórias e 3 empates); a da Wikipédia não (24), e fecha com os jogos: fica a da "
                "Wikipédia"),
    "2015/16": ("a tabela da Wikipédia tira 3 pontos da Penya Encarnada (3 pontos com 1 vitória e 3 empates) e fecha com os "
                "jogos; a da RSSSF (ando2016.html) dá 6, sem punição: fica a da Wikipédia"),
    "2019/20": ("a RSSSF (ando2020.html, 24ª rodada) dá Atlètic Club 4-0 FC Ordino, e a tabela dela conta esse placar; a matriz "
                "da Wikipédia e o ogol dão 5-0, que fecha com a tabela da Wikipédia: fica o 5-0"),
    "2025/26": ("a tabela da RSSSF (ando2026.html, sem os jogos) dá à UE Santa Coloma 14-6-4 e 42-16 gols e ao Esperança "
                "3-5-16 e 18-44; a da Wikipédia, a matriz e o ogol dão 15-6-3 e 45-13, e 2-5-17 e 15-47 (a diferença equivale a "
                "um 3-0 ao contrário num jogo entre os dois; o único 3-0 entre eles no ogol é Esperança 0-3 UE Santa Coloma, "
                "em 10/05/2026); fica a Wikipédia, que fecha com os jogos"),
}
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1996/97": ["Principat 1-0 FC Santa Coloma (20ª rodada): resultado dado ao Principat, porque o Santa Coloma escalou um "
                "jogador irregular (RSSSF, ando97.html: \"awarded 1-0, S Coloma used ineligible player\"; nota da matriz da "
                "Wikipédia: \"Match rated due to the use of an unauthorized player\")"],
    "1998/99": ["o FC Engolasters perdeu 3 pontos por não comparecer contra o Francfurt Cerni na 22ª rodada (RSSSF, "
                "ando99.html: \"3 points deducted for not showing up against Francfurt Cerni in round 22\"), além do W.O. "
                "por 0-3"],
    "2002/03": ["o Sporting Club d'Escaldes, 9º e último da 1ª fase, caiu direto, sem jogar os grupos finais (a tabela da 1ª "
                "fase da Wikipédia: \"Relegation to Segona Divisió\"; a RSSSF, ando03.html, põe a linha dele abaixo do "
                "corte); a marca de rebaixado da Wikipédia nos grupos é só a do FC Cerni (Extremenya)"],
    "2017/18": ["a ficha do artigo da Wikipédia dá 104 jogos, mas a RSSSF (ando2018.html) tem as 21 rodadas da fase regular "
                "(84 jogos) e os dois grupos finais (12 e 12), o ogol também, e as tabelas fecham com os 108"],
    "2019/20": ["temporada encurtada pela covid: parada em março, depois da 18ª rodada, e retomada em 05/07/2020; a fase "
                "regular foi até a 21ª rodada e os grupos finais tiveram um turno só (RSSSF, ando2020.html: \"played as a "
                "single round robin\"); a temporada terminou (sem a marca de interrompida, escopo aprovado em 23/12/2026)",
                "Atlètic Club x UE Engordany (16ª rodada): abandonado aos 66 minutos, 0-0, em 23/02/2020, e completado em "
                "04/03 (os 24 minutos que faltavam), 1-1 (RSSSF: \"abandoned at 0-0 in 66'\", \"remaining 24'\"); fica o "
                "1-1, na data em que terminou"],
    "2022/23": ["a UE Engordany, 7ª, perdeu a barragem (Partit de Promoció, fora do pacote) para o CE Carroi (RSSSF, "
                "ando2023.html: \"CE Carroi promoted, UE Engordany relegated\"); a marca de rebaixado da Wikipédia é só a "
                "do 8º"],
}
# temporada interrompida (INTERROMPIDA, em edicoes.py): o que houve, para o formato da edição
INTERROMPIDA_TEXTO: dict[str, str] = {}
# temporada interrompida com o campeão declarado (o 1º da tabela): temporada -> o que diz a fonte
CAMPEAO_DECLARADO: dict[str, str] = {}
# temporada sem campeão: temporada -> o que diz a fonte
SEM_CAMPEAO: dict[str, str] = {}
# título dividido (D-07): temporada -> (co-campeão, o que diz a fonte)
CO_CAMPEAO: dict[str, tuple[str, str]] = {}
# derrota para os dois que a matriz não tem (célula "null" com a nota): temporada -> [(mandante, visitante, fase, gols
# contra de cada um nas tabelas, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {
    "2024/25": [("Penya Encarnada d'Andorra", "Atlètic Club d'Escaldes", "Liga", 3,
                 "1ª rodada (15/09/2024): os dois clubes não tinham jogadores inscritos suficientes (RSSSF, ando2025.html: "
                 "\"awarded 0-3 loss to both clubs as neither showed with sufficiently many registered players; Penya "
                 "Encarnada 3 points deducted\"; Wikipédia: \"Match annulled and considered a loss to both teams\"); as "
                 "tabelas da Wikipédia e da RSSSF contam o 0-3 para cada um (RSSSF: \"two more losses than wins and overall "
                 "goal difference -6\"); no ogol, 0-0")],
}
# jogo da matriz que valeu derrota para os dois: (temporada, mandante, visitante) -> motivo e fonte
MATRIZ_DOIS: dict[tuple, str] = {}
# jogo do ogol que não houve: id -> motivo e fonte
IGNORA_OGOL: dict[str, str] = {}
# jogo da matriz com o mando que outra fonte confirma e o ogol inverte (fica o da matriz, com a data do ogol): (temporada,
# mandante, visitante) -> a fonte
MANDO_MATRIZ_CERTO: dict[tuple, str] = {
    ("2011/12", "FC Santa Coloma", "Sant Julià"): (
        "a tabela cruzada do Play-off Pel Títol da RSSSF (ando2012.html) dá FC Santa Coloma 1-1 UE St. Julia, em casa do "
        "FC Santa Coloma, e UE St. Julia 3-0 FC Santa Coloma, como a matriz; o ogol dá os dois jogos em casa do Sant Julià "
        "(3-0 em 11/03/2012 e 1-1 em 01/04/2012)"),
}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}
# clube com os resultados anulados que fica FORA do pacote, como na tabela oficial (escopo aprovado em 23/12/2026): os jogos
# dele saem do ogol, da matriz e das rodadas da RSSSF; a nota vai para a edição. temporada -> [(clube, motivo e fonte)]
FORA_ANULADOS: dict[str, list[tuple[str, str]]] = {
    "1999/00": [("Benito", "o CE Benito desistiu na parada de inverno e os jogos dele foram anulados (RSSSF, ando00.html: \"CE "
                           "Benito withdrew during the winter break; their matches were annulled; their record at the time of "
                           "withdrawal: 7 1 0 6 5-27 3\"); os 7 jogos ficam fora, como na tabela oficial (escopo aprovado em "
                           "23/12/2026)")],
    "2025/26": [("Pas de la Casa", "o FC Pas de la Casa saiu da liga e os jogos dele foram anulados (RSSSF, ando2026.html: "
                                   "\"withdrew before start of season\"; Wikipédia: \"On 5 November 2025, the competition "
                                   "committee expelled Pas de la Casa from the league after they missed their first match "
                                   "and played the following two with only 13 players officially registered\"); os 27 jogos "
                                   "dele no ogol vêm como \"ANU\" e ficam fora, como na tabela oficial (escopo aprovado em "
                                   "23/12/2026)")],
}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas da Wikipédia das temporadas, quando é outro que o de hoje
EPOCAS: dict[str, list[tuple[str, str, str]]] = {}

COMPETICAO = {
    "slug": "and-1", "nome": "Campeonato Andorrano", "nome_curto": "Andorrano", "tipo": "liga", "nivel": 1,
    "pais": "AND", "pais_nome": "Andorra", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Andorrano", "menu_painel": "Andorra · 1ª divisão",
    "do_painel": "do Campeonato Andorrano", "o_painel": "o Campeonato Andorrano",
    "observacao": "A Primera Divisió, a liga da federação andorrana (FAF), desde 1995/96, e o título amador de 1994/95 que a "
                  "FAF reconhece (a lista de campeões da RSSSF): outono-primavera, com a fase regular e, de 2000/01 a "
                  "2021/22, os grupos do título e do rebaixamento.",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
LIGA = list(WIKI)   # (1994/95 e 1995/96, só o campeão ou só a tabela: montar_antigas)


SEM_PONTO_0A0: set = set()


def pontos(t: str) -> tuple:
    if t in SEM_PONTO_0A0:
        return (2, 1, 0, 30)
    return TRES   # 3 pontos por vitória em todas as edições (a tabela de 1995/96: 15-2-1 = 47)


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
        c = c or clubes.esd(nome or "", t)   # (os nomes sem link da tabela de 1995/96)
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
                          and x["clube"] != ANULADOS_OGOL.get(t, ("",))[0]
                          and x["clube"] not in {c for c, _ in FORA_ANULADOS.get(t, [])})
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
        # (W.O. com o travessão: "+–-" e "-–+", 1995/96)
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)([+-])\s*[–—]\s*([+-])(?=\s*(?:\n|\|))", r"\g<1>\2:\3", limpo)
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
        fora_an = {c for c, _ in FORA_ANULADOS.get(t, [])}   # (os resultados anulados ficam fora: FORA_ANULADOS)
        jogos = [j for j in jogos if not {j["m"], j["v"]} & fora_an]
        vazios = [j for j in vazios if not {j["m"], j["v"]} & fora_an]
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start()), "vazios": vazios, "inv": mm.start()})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho, "t": t}


def hora_ogol(t: str, lista: list) -> list:
    """A hora do ogol, que vem no horário de Brasília, na hora local (PE-T1, 24/12/2026; fuso.hora_local). A que
    cai depois da meia-noite, no dia seguinte, fica sem hora (como no rus-1): é a que o ogol dá ao jogo sem horário (da
    meia-noite às 4 da manhã na hora local; nenhum jogo começa nessa hora). A data não muda; em parte desses jogos, a
    certa é a do dia seguinte (alb-1 2023/24, pelo transfermarkt), e o relatório avisa."""
    res, n, cedo = [], 0, 0
    for o in lista:
        if isinstance(o, dict) and o.get("hora"):
            # (só os jogos com placar entram na conta do aviso; os sem placar não vão para o pacote)
            jogado = o.get("gols_mandante") is not None and o.get("resultado") not in ("ADI", "ANU", "DA")
            if mudou_dia(o.get("data"), o["hora"], "ogol", "and-1"):
                n += jogado
                o = dict(o, hora=None)
            else:
                h = hora_local(o.get("data"), o["hora"], "ogol", "and-1")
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
    fora_an = {c for c, _ in FORA_ANULADOS.get(t, [])}
    n_fora = Counter()
    for o in hora_ogol(t, json.loads((DADOS / "ogol" / f"and1_{t.replace('/', '-')}.json").read_text(encoding="utf-8"))):
        # (os jogos do clube com os resultados anulados ficam fora, como na tabela oficial: FORA_ANULADOS)
        c_fora = fora_an & {clubes.ogol(o["mandante_id"], t), clubes.ogol(o["visitante_id"], t)}
        if c_fora:
            n_fora.update(c_fora)   # (o jogo entre dois deles conta para os dois)
            continue
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2021/22 (19 a 30)
        if str(o["id"]) in PLACAR_ADI_OGOL:
            gm_, gv_, motivo_ = PLACAR_ADI_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): fica {gm_}-{gv_} ({motivo_})")
            o = dict(o, gols_mandante=gm_, gols_visitante=gv_, resultado=f"{gm_}-{gv_}")
        # ("DA" no ogol: o W.O. do clube que desistiu no meio da temporada, como o FC Yerevan em 2019/20: como o "ANU")
        anu_jogo = o["resultado"] in ("ANU", "DA") and not (t in INTERROMPIDA and (o.get("rodada") or 0) > 18)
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
            OGOL_AVISOS[t].append(f"{m} {o['gols_mandante']}-{o['gols_visitante']} {v} ({o['data']}): fica {mando[0]} "
                                  f"{mando[2]}-{mando[3]} {mando[1]} ({mando[4]})")
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if rod:
            OGOL_AVISOS[t].append(f"{m} x {v} ({o['data']}): rodada {rod[0]}, não {o['fase']} ({rod[1]})")
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"{o_q} corrigid{'a' if o_q == 'data' else 'o'}: {corr[3]}"
        res.append({"data": o["data"], "hora": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""))
                                                       if x) or None, "pen": None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    "regular": bool(r) or not (o["fase"] or ""),
                    "fase_fixa": (DESEMPATE_OGOL.get((t, o["fase"])) or
                                  ((FASE_PLAYOFF.get(o["fase"], "Desempate") if t in PLAYOFF else "Desempate")
                                   if (o["fase"] or "") in FASES_OGOL else None))})
    for c, n in sorted(n_fora.items()):
        OGOL_AVISOS[t].append(f"{n} jogos do {c} no ogol ficam fora do pacote (resultados anulados: FORA_ANULADOS)")
    # data do ogol fora da temporada (1946/47: 1944-04-26; 1999/00: 2009-10-26): o mesmo dia e mês no ano da temporada,
    # quando cai perto dos outros jogos da mesma rodada (até 7 dias)
    def na_temporada(d: str) -> bool:
        return janela(t)[0] <= d <= janela(t)[1]   # (2012/13: de março de 2012 a maio de 2013)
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
        fora = not na_temporada(j["data"])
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
    """(Sem uso no arm-1: o football-data não tem a liga armênia.)"""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "SRB.csv"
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
    for arq in sorted((DADOS / "espn").glob("mda1_*.json")):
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
    """andochamp.html: "1994/95 FC Santa Coloma", "1999/00 Constel-lació Esportiva" (a chave da temporada é "1999/00")."""
    t = texto_rsssf(DADOS / "rsssf" / "andochamp.html")
    t = t[:t.find("Number of Titles")]
    res = {}
    for m in re.finditer(r"^(\d{4}/\d{2})\s+(\S.*?)\s*$", t, re.M):
        if m.group(1) in TEMPORADAS_ORDEM and m.group(1) != PROXIMA:
            res[m.group(1)] = re.sub(r"\s*\[.*?\]|\s*\(.*?\)", "", m.group(2)).strip()
    return res


def texto_rsssf(arq: Path) -> str:
    """As páginas andorranas vêm em cp1252 (as antigas) ou em UTF-8 (as novas), com entidades HTML."""
    raw = arq.read_bytes()
    try:
        txt = raw.decode("utf-8")
    except UnicodeDecodeError:
        txt = raw.decode("cp1252", errors="replace")
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "").replace("\x96", "-").replace("﻿", "")


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF (rsssf_nome em edicoes.py): a página da temporada (que traz depois a copa e a 2ª
    divisão)."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return None
    return texto_rsssf(arq), rsssf_url(t)


RSSSF_APELIDOS: dict[str, str] = {}
# nome curto das rodadas da RSSSF que só vale numa temporada: (temporada, nome em minúsculas) -> chave
RSSSF_APELIDOS_T: dict[tuple, str] = {}


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    s_ = s.strip().lower()
    return RSSSF_APELIDOS_T.get((t, s_)) or RSSSF_APELIDOS.get(s_) or clubes.esd(sem_pontos(s), t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """(Sem uso no and-1: os W.O. vêm das notas da matriz da Wikipédia e das rodadas da RSSSF em casar_rsssf.)"""
    return []


# ------------------------------------------------------------------ rodadas da RSSSF (1996/97 a 2024/25)
MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# títulos de seção da página da temporada: as fases da liga ("Fase Regular", "Play-off pel Títol" e "Play-off pel Descens";
# "Championship Playoff" e "Relegation Playoff" até 2008/09), o que fica fora (a barragem com a 2ª divisão, a tabela
# cruzada) e o fim da liga (a copa, a supercopa, a 2ª divisão: o leitor para neles)
SECAO_LIGA = re.compile(r"(?i)^\s*(fase regular|regular (season|stage)|first (round|stage|phase)|play-?off pel t[ií]tol|"
                        r"play-?off pel descens|championship (play-?off|group|round)|relegation (play-?off|group|round|pool)|"
                        r"lliga de primera|1a divisi|primera divisi[oó]\s*$)")
SECAO_FORA = re.compile(r"(?i)^\s*(partit de promoci|promotion|crosstable|matches moved|topscorer)")
SECAO_FIM = re.compile(r"(?i)^\s*(copa constituci|andorra cup|cup\b|cup final|super ?cup|supercopa|second level|"
                       r"segona divisi|2a divisi|lliga de segona|list of champions)")
# nota entre colchetes depois do placar que não é a data
NOTA_RS = re.compile(r"(?i)award|annul|correct|abandon|dns|ineligib|forfeit|not played|replay|expel|withdr|w/o|technical|"
                     r"played later|remaining|unknown|unclear|both|originally")


def _data_rs(txt: str | None, t: str) -> str | None:
    """"Aug 22" -> "1997-08-22": de agosto a dezembro, o ano de início da temporada; de janeiro a julho, o do fim (2019/20
    terminou em julho de 2020). "Dec 17-20", "Mar 9 or 16" e as datas com "?" ficam sem data (a RSSSF dá os dias da
    rodada, não o do jogo)."""
    m = re.match(r"^\s*([A-Za-z]{3})\s+(\d{1,2})\s*$", txt or "")
    if not m or m.group(1).title() not in MESES:
        return None
    mes = MESES[m.group(1).title()]
    ano = ano_inicio(t) if mes >= 8 else ano_inicio(t) + 1
    try:
        return date(ano, mes, int(m.group(2))).isoformat()
    except ValueError:
        return None


# intervalo de datas entre colchetes (D-228): "Dec 17-20", "Nov 20,21", "Jul 31, Aug 1", "Nov 29-Dec 1"
INTERVALO_RS = re.compile(r"^\s*([A-Za-z]{3})\.?\s*(\d{1,2})((?:\s*[-,]\s*(?:[A-Za-z]{3}\.?\s*)?\d{1,2})+)\s*$")


def _intervalo_rs(txt: str | None, t: str) -> tuple[str, str] | None:
    """D-228 (Guilherme, 25/12/2026): (1º dia, último dia) do intervalo de datas que a RSSSF dá no lugar da data da rodada
    ("Round 5 [Dec 17-20]", 1996/97). O ano como em `_data_rs`. "Mar 9 or 16" (uma das duas) não é intervalo."""
    m = INTERVALO_RS.match(txt or "")
    if not m or m.group(1).title() not in MESES:
        return None
    m1 = m2 = MESES[m.group(1).title()]
    dias = re.findall(r"(?:([A-Za-z]{3})\.?\s*)?(\d{1,2})", m.group(3))
    for palavra, _ in dias:
        if palavra:
            if palavra.title() not in MESES:
                return None
            m2 = MESES[palavra.title()]
    try:
        d1 = date(ano_inicio(t) + (0 if m1 >= 8 else 1), m1, int(m.group(2)))
        d2 = date(ano_inicio(t) + (0 if m2 >= 8 else 1), m2, int(dias[-1][1]))
    except ValueError:
        return None
    return (d1.isoformat(), d2.isoformat()) if d1 < d2 else None


def dias_intervalo(iv: tuple[str, str]) -> str:
    """"17 e 20/12"; se atravessa o mês, "30/11 e 01/12"."""
    d1, d2 = date.fromisoformat(iv[0]), date.fromisoformat(iv[1])
    if (d1.year, d1.month) == (d2.year, d2.month):
        return f"{d1.day} e {d2.day}/{d2.month:02d}"
    return f"{d1.day:02d}/{d1.month:02d} e {d2.day:02d}/{d2.month:02d}"


def texto_intervalo(iv: tuple[str, str]) -> str:
    """"data entre 17 e 20/12 (a página dá só o intervalo)" (D-228)."""
    return f"data entre {dias_intervalo(iv)} (a página dá só o intervalo)"


# duas datas possíveis entre colchetes (PE-61, Guilherme, 26/12/2026): "Mar 9 or 16", "Mar 30 or Apr 6"
OPCOES_RS = re.compile(r"^\s*([A-Za-z]{3})\.?\s*(\d{1,2})\s+or\s+(?:([A-Za-z]{3})\.?\s*)?(\d{1,2})\s*$", flags=re.I)


def _opcoes_rs(txt: str | None, t: str) -> tuple[str, str] | None:
    """PE-61 (Guilherme, 26/12/2026): as duas datas possíveis que a RSSSF dá no lugar da data da rodada ("Round 12
    [Mar 9 or 16]", 1996/97: uma das duas, não um intervalo). O ano como em `_data_rs`. O jogo fica sem data, com as
    duas na observação, como a D-228, quando não há outra fonte com o dia exato."""
    m = OPCOES_RS.match(txt or "")
    if not m or m.group(1).title() not in MESES or (m.group(3) and m.group(3).title() not in MESES):
        return None
    m1 = MESES[m.group(1).title()]
    m2 = MESES[m.group(3).title()] if m.group(3) else m1
    try:
        d1 = date(ano_inicio(t) + (0 if m1 >= 8 else 1), m1, int(m.group(2)))
        d2 = date(ano_inicio(t) + (0 if m2 >= 8 else 1), m2, int(m.group(4)))
    except ValueError:
        return None
    return (d1.isoformat(), d2.isoformat()) if d1 < d2 else None


def dias_opcoes(op: tuple[str, str]) -> str:
    """"9 ou 16/03" (o texto do módulo comum, intervalos.py, 26/12/2026; antes, "09/03 ou 16/03")."""
    return intervalos._dias_alternativas(list(op))


def texto_opcoes(op: tuple[str, str]) -> str:
    """"data 9 ou 16/03 (a página dá as duas)" (PE-61, no texto padrão do intervalos.nota_d228)."""
    return intervalos.nota_d228({"tipo": "alternativas", "ini": op[0], "fim": op[1], "dias": list(op), "incerto": False})


# PE-61: as contas da regra e as rodadas com duas datas, para o relatório
N_PE61: Counter = Counter()
RODADAS_OU: dict[tuple[str, int], str] = {}


# D-228: as contas da regra, para o relatório
N_D228: Counter = Counter()

RODADAS_RS: dict[str, list[dict]] = {}


def rodadas_rsssf(t: str) -> list[dict]:
    """Os jogos da liga, rodada a rodada, na página da temporada da RSSSF: "Round 3 [Oct 3]" ou "Round 1" seguido de
    "[Oct 4]" (a data dos jogos de baixo); "Postponed Match [Round 7] [Feb 25]" (1997/98). Os jogos: "Inter     0-4
    Principat" e, em 1997/98, "Charlot Principat - Cava Benito    4-2". W.O.: "Principat  Awd S Coloma  [awarded 1-0, ...]"
    e "awarded 0-3 loss to both clubs" (derrota para os dois). "abd" (abandonado) fica fora: vale o jogo completado depois
    ("[remaining 24']"). A nota entre colchetes pode seguir em várias linhas, misturada com a linha seguinte (2019/20,
    2024/25): o fim da nota sai dela e o resto da linha fica. As seções separam as fases; a página acaba na copa, na
    supercopa ou na 2ª divisão. Sem os autores dos gols (a RSSSF não os traz na liga)."""
    if t in RODADAS_RS:
        return RODADAS_RS[t]
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, secao, na_liga, rodada, data = [], "", True, None, None
    intervalo = None   # (D-228: o intervalo de datas da rodada, "Round 5 [Dec 17-20]")
    opcoes = None   # (PE-61: as duas datas possíveis da rodada, "Round 12 [Mar 9 or 16]")
    tabela_vista = False   # (o índice do topo vem antes da tabela; a copa, depois: só ela encerra a liga)
    linhas = pg[0].split("\n")
    i = 0
    while i < len(linhas):
        l = linhas[i].replace("\t", "    ")
        i += 1
        st = l.strip()
        if not st:
            continue
        if re.match(r"(?i)^(final )?table|^\d+\.\S", st):
            tabela_vista = True
        if not l[0].isspace() and not re.search(r"\d\s*-\s*\d|\b(awd|abd)\b|\bbye\b", l, flags=re.I) \
                and not re.match(r"^(\[|NB\b|\*|\(|Free\b|Round\b|Postponed)", st, flags=re.I) and len(st) <= 70:
            if SECAO_FIM.match(l) and (res or tabela_vista):   # (o índice do topo, "Primera Divisió / Copa Constitució")
                break
            if "|" in st:   # (o índice das fases: "Fase Regular | Play-off Pel Títol | ...")
                continue
            if SECAO_FORA.match(l):
                na_liga = False
                continue
            if SECAO_LIGA.match(l):
                if re.match(r"(?i)^\s*(lliga de primera|1a divisi|primera divisi)", l) and secao:
                    continue   # (o nome da liga repetido no meio da página)
                secao, na_liga, rodada = st, True, None
                continue
        m = re.match(r"(?i)^(?:Round (\d+)|Postponed Match \[Round (\d+)\])\s*(.*)$", st)
        if m and not l[0].isspace():
            rodada = int(m.group(1) or m.group(2))
            notas_r = re.findall(r"\[([^\]]*)\]", m.group(3))
            data = None if any("?" in n for n in notas_r) else next((_data_rs(n, t) for n in notas_r if _data_rs(n, t)), None)
            intervalo = None if data else next((_intervalo_rs(n, t) for n in notas_r if _intervalo_rs(n, t)), None)
            opcoes = None if data or intervalo else next((_opcoes_rs(n, t) for n in notas_r if _opcoes_rs(n, t)), None)
            if opcoes:
                RODADAS_OU[(t, rodada)] = next(n for n in notas_r if _opcoes_rs(n, t))
            na_liga = True
            continue
        m = re.match(r"^\[([A-Za-z]{3}\s+\d{1,2})\]", st)
        if m and not l[0].isspace():   # "[Oct 4]": a data dos jogos de baixo
            data, intervalo, opcoes = _data_rs(m.group(1), t), None, None
            continue
        if l[0].isspace() or not na_liga or rodada is None or re.match(r"(?i)^(nb|note|free)\b", st):
            continue
        if re.match(r"^-?\d*\.", st) or re.search(r"(?i)\sbye\b", l) or re.search(r"(?i)\bpostponed\b\s*$", st):
            continue   # (tabela, folga, rodada adiada)
        # a nota entre colchetes que continua nas linhas de baixo: o fim dela sai de cada linha (a parte depois de 3
        # espaços); a linha que começa sem recuo ("Round 2 ... players; ...]", "UE Santa Coloma 1-4 FC Santa Coloma ...
        # kicked ...]") fica, sem o pedaço da nota
        while l.count("[") > l.count("]") and i < len(linhas):
            prox = linhas[i].replace("\t", "    ")
            partes = re.split(r"\s{3,}", prox.strip())
            cauda = partes[-1]
            l = l + " " + cauda
            if prox[:1].isspace() or len(partes) == 1:
                i += 1
            else:
                linhas[i] = prox[:prox.rfind(cauda)].rstrip()
        awd = dois = False
        w_ = re.match(r"(?i)^(\S.*?)\s+(awd|abd)\s+(.*?)\s*(\[.*)?$", l)
        if w_:
            if w_.group(2).lower() == "abd":   # abandonado: vale o jogo completado depois
                continue
            awd = True
            a_, b_, resto = w_.group(1), re.split(r"\s{3,}", w_.group(3))[0], w_.group(4) or ""
            aw_ = re.search(r"(?i)award\w*\s+(\d+)\s*[-:]\s*(\d+)", resto)
            if not aw_:
                continue
            gm_, gv_ = int(aw_.group(1)), int(aw_.group(2))
            dois = bool(re.search(r"(?i)loss to both|both clubs", resto))
            notas = [resto.strip(" []")]
        else:
            m = re.match(r"^(\S.*?)\s+-\s+(\S.*?)\s{2,}(\d+)\s*-\s*(\d+)\s*(.*?)\s*$", l)   # (1997/98)
            if m:
                a_, b_, gm_, gv_, cauda = m.group(1), m.group(2), int(m.group(3)), int(m.group(4)), m.group(5)
            else:
                m = re.match(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(.*?)\s*$", l)
                if not m:
                    continue
                a_, gm_, gv_, cauda = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
                b_ = re.split(r"\s{3,}|\s*\[|\s*\(", cauda)[0].strip()
            notas = re.findall(r"\[([^\]]*)\]?", cauda)
        d_jogo = next((_data_rs(n, t) for n in notas if _data_rs(n, t)), None)
        sem_dia = any(re.search(r"(?i)\?|unknown|later", n) for n in notas)
        op_jogo = next((_opcoes_rs(n, t) for n in notas if _opcoes_rs(n, t)), None)   # (PE-61, na linha do jogo)
        texto_n = [n.strip() for n in notas if not _data_rs(n, t) and NOTA_RS.search(n)]
        res.append({"secao": secao, "rodada": rodada, "data": d_jogo or (None if sem_dia else data),
                    "intervalo": None if d_jogo or sem_dia else intervalo,
                    "opcoes": None if d_jogo or sem_dia else (op_jogo or (None if intervalo else opcoes)), "a": a_.strip(),
                    "b": b_.strip(), "gm": gm_, "gv": gv_, "nota": "; ".join(texto_n) or None, "awd": awd, "dois": dois,
                    "anulado": any(re.search(r"(?i)annul", n) for n in notas), "gols_txt": None})
    # (os jogos anulados, "[annulled]", ficam fora: os clubes deles estão em FORA_ANULADOS)
    res = [r for r in res if not r["anulado"]]
    RODADAS_RS[t] = res
    return res


def autores_rs(r: dict, t: str) -> tuple | None:
    """(Sem uso no and-1: a RSSSF não traz os autores dos gols da liga.)"""
    return None


def anulados_rsssf(t: str, clube: str, cs: set) -> dict[tuple, tuple]:
    """Os jogos do clube com os resultados anulados que a RSSSF dá com o placar de campo e a nota "annulled":
    {(mandante, visitante): (gols, gols)}."""
    res = {}
    for r in rodadas_rsssf(t):
        if not re.search(r"(?i)annul", r["nota"] or ""):
            continue
        a, b = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
        if len(a) == 1 and len(b) == 1 and clube in a | b:
            res[(a.pop(), b.pop())] = (r["gm"], r["gv"], r["rodada"], r["data"], r["a"], r["b"])
    return res


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """(Sem uso no arm-1: as datas do ogol ficam; as da RSSSF só entram nos jogos da matriz, em casar_rsssf.)"""
    return []


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Radnicki K", "Hajduk K", "Obilic B", "OFK") entre os clubes da temporada: o do cadastro, ou
    os clubes cujo nome (com a cidade) tem as palavras dele no começo das palavras, na ordem."""
    c = nome_rs_1(nome, t)
    n = clubes._normal(nome).split()
    if c in cs:   # (o do cadastro, quando é da temporada: "Ararat" é o Ararat Yerevan, "Ararat-Arm" o Ararat-Armenia)
        return {c}
    res = set()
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
        s_ = r["secao"].lower()
        f_ = ("Grupo do título" if "championship" in s_ or "títol" in s_ or "titol" in s_ else
              "Grupo de rebaixamento" if "relegation" in s_ or "descens" in s_ else
              "Fase regular" if re.search(r"fase regular|regular|first", s_) else None)
        return f_ if f_ in fases_t else None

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
        if r.get("intervalo"):   # D-228: a RSSSF dá só o intervalo da rodada
            N_D228["sob intervalo"] += 1
            if not j["data"]:
                j["obs"] = "; ".join(x for x in (j["obs"], texto_intervalo(r["intervalo"])) if x)
                N_D228["sem data"] += 1
            else:
                N_D228["data exata de outra fonte"] += 1
                if not r["intervalo"][0] <= j["data"] <= r["intervalo"][1]:
                    N_D228["fora do intervalo"] += 1
                    j["obs"] = "; ".join(x for x in (j["obs"], f"a RSSSF dá só o intervalo (entre {dias_intervalo(r['intervalo'])}); "
                                                     f"a data do ogol, que fica, cai fora dele") if x)
        if r.get("opcoes"):   # PE-61: a RSSSF dá duas datas possíveis da rodada
            N_PE61["sob duas datas"] += 1
            if not j["data"]:
                j["obs"] = "; ".join(x for x in (j["obs"], texto_opcoes(r["opcoes"])) if x)
                N_PE61["sem data"] += 1
            else:
                N_PE61["data exata de outra fonte"] += 1
                if j["data"] not in r["opcoes"]:
                    N_PE61["fora das duas"] += 1
                    j["obs"] = "; ".join(x for x in (j["obs"], f"a RSSSF dá duas datas possíveis ({dias_opcoes(r['opcoes'])}); "
                                                     f"a data do ogol, que fica, não é nenhuma delas") if x)
        j["fonte"] = "Wikipédia (matriz) + RSSSF"
        if r["nota"] and re.search(r"(?i)award|technical", r["nota"]):
            j["especial"] = "awd"
        if r["nota"]:
            j["obs"] = "; ".join(x for x in (j["obs"], f"RSSSF: {r['nota']}") if x)
    for r in rs:   # a derrota para os dois (sem placar no pacote): a rodada e a data da RSSSF pelo par
        if r.get("dois"):
            j_ = next((j for e in etapas for j in e["jogos"] if j.get("dois") and j["m"] in r["A"] and j["v"] in r["B"]), None)
            if j_:
                j_["_rs"], r["_j"] = r, j_
                j_["rodada"], j_["data"] = r["rodada"], j_["data"] or r["data"]
    for r in rs:   # 1º, o mesmo par com o mesmo placar
        if r.get("_j"):
            continue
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
    # por fim, o par ao contrário com o mesmo placar (o mando diferente na RSSSF, sem uma 3ª fonte: fica o da matriz, com a
    # rodada e a data da RSSSF)
    for r in rs:
        if r.get("_j") or r.get("dois"):
            continue
        c_ = [(e, j) for e in etapas if not (fase_da(r) and e["fase"] != fase_da(r)) for j in e["jogos"]
              if not j.get("_rs") and j["gm"] is not None and j["m"] in r["B"] and j["v"] in r["A"]
              and (j["gm"], j["gv"]) == (r["gv"], r["gm"])]
        if len(c_) != 1:
            continue
        e, j = c_[0]
        marca(j, r)
        j["obs"] = "; ".join(x for x in (j["obs"], f"a RSSSF dá o mando ao contrário ({r['a']} {r['gm']}-{r['gv']} {r['b']}, "
                                         f"rodada {r['rodada']}); fica o da matriz da Wikipédia") if x)
        ocorr.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: a RSSSF dá o mando ao contrário ({r['a']} {r['gm']}-{r['gv']} "
                     f"{r['b']}, rodada {r['rodada']}); sem uma 3ª fonte, fica o da matriz, com a rodada e a data da RSSSF")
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
    ocorr.append(f"RSSSF rodada a rodada: {casados} de {total} jogos da matriz com a rodada"
                 f" ({sum(1 for e in etapas for j in e['jogos'] if j.get('_rs') and j['data'])} com a data)"
                 + (f"; {len(sem)} jogos da RSSSF sem par na matriz (ex.: {sem[0]['a']} {sem[0]['gm']}-{sem[0]['gv']} "
                    f"{sem[0]['b']}, rodada {sem[0]['rodada']})" if sem else ""))


# ------------------------------------------------------------------ ogol (2008/09 a 2025/26): data, hora e conferência
def _cat_ogol(o: dict) -> str:
    """A fase do jogo no ogol: "reg" na fase regular ("R1" ... "R27"), "grp" nos grupos finais ("POff", "POut", "A")."""
    return "reg" if re.match(r"^R\d+$", o["ogol"].get("fase") or "") else "grp"


def _cat_jogo(j: dict) -> str:
    return "reg" if j["fase"] in ("Liga", "Fase regular") else "grp"


def casar_ogol(t: str, est: dict, og: list[dict], nomes: dict, ocorr: list[str]) -> None:
    """A data, a hora e a rodada do ogol nos jogos da matriz da Wikipédia: 1º o mesmo par com o mesmo placar na mesma fase
    (a regular com as rodadas "R", os grupos finais com "POff"/"POut"); o mais cedo vai para o jogo que vem antes na lista
    (a fase regular de três turnos tem o par duas vezes). Depois, o mesmo par sem o mesmo placar (o ogol com outro placar,
    ou sem placar: "DA", W.O.): a data do ogol fica, e o placar diferente é testado depois com as tabelas (testar_ogol).
    O que sobra do ogol (jogos sem par na matriz) vai para o relatório."""
    usados: set = set()
    jogos = est["jogos"]
    exatos = por_par = 0
    difs = []
    for j in jogos:
        if j.get("dois"):
            continue
        cand = sorted((o for o in og if id(o) not in usados and _cat_ogol(o) == _cat_jogo(j)
                       and (o["m"], o["v"], o["gm"], o["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])),
                      key=lambda o: o["data"] or "9999")
        if cand:
            o = cand[0]
            usados.add(id(o))
            j["data"], j["hora"], j["rodada"] = o["data"], o["hora"], o["rodada"]
            j["fonte"], j["fonte_id"] = "Wikipédia (matriz) + ogol", o["fonte_id"]
            j["_ogol"] = o
            exatos += 1
    # mando invertido na matriz: o jogo da matriz sem par e o do ogol com o par ao contrário, na mesma fase. Fica o mando do
    # ogol quando as rodadas da RSSSF também o dão, com o mesmo placar da matriz (2022/23: 11 jogos; 2023/24: FC Santa
    # Coloma 4-2 Atlètic Amèrica); fica o da matriz quando outra fonte o confirma (MANDO_MATRIZ_CERTO), com a data do ogol
    rs_ = [(nome_rs_curto(r["a"], set(clubes.CLUBES), t), nome_rs_curto(r["b"], set(clubes.CLUBES), t), r["gm"], r["gv"])
           for r in rodadas_rsssf(t)]
    for j in jogos:
        if j.get("_ogol") or j.get("dois"):
            continue
        cand = sorted((o for o in og if id(o) not in usados and _cat_ogol(o) == _cat_jogo(j)
                       and (o["m"], o["v"]) == (j["v"], j["m"])),
                      key=lambda o: (o["gm"], o["gv"]) != (j["gv"], j["gm"]))
        if not cand:
            continue
        o = cand[0]
        certo = MANDO_MATRIZ_CERTO.get((t, j["m"], j["v"]))
        com_rs = any(j["v"] in a and j["m"] in b and (gm, gv) == (j["gv"], j["gm"]) for a, b, gm, gv in rs_)
        if not certo and not com_rs:
            if any(id(o2) not in usados and _cat_ogol(o2) == _cat_jogo(j) and (o2["m"], o2["v"]) == (j["m"], j["v"]) for o2 in og):
                continue   # (o ogol tem o par no mesmo sentido: fica para o casamento pelo par)
            difs.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: o ogol dá o mando ao contrário ({o['m']} "
                        f"{o['ogol'].get('resultado')} {o['v']}, {o['data']}), sem a RSSSF para desempatar: fica o da matriz, "
                        f"sem a data")
            continue
        usados.add(id(o))
        res_o = o["ogol"].get("resultado")
        if certo:
            difs.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: fica o mando da matriz, com a data do ogol ({o['data']}), "
                        f"que dá {o['m']} {res_o} {o['v']} ({certo})")
            j["obs"] = "; ".join(x for x in (j["obs"], f"data e hora do ogol, que dá o mando ao contrário ({o['m']} {res_o} "
                                             f"{o['v']}): {certo}") if x)
        else:
            difs.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: fica {j['v']} {j['gv']}-{j['gm']} {j['m']} ({o['data']}), o "
                        f"mando das rodadas da RSSSF e do ogol" + (f" (que dá {res_o})" if (o["gm"], o["gv"]) != (j["gv"], j["gm"])
                                                                   else "") + "; a matriz da Wikipédia o inverte")
            j["obs"] = "; ".join(x for x in (j["obs"], f"mando das rodadas da RSSSF e do ogol; a matriz da Wikipédia dá "
                                             f"{j['m']} {j['gm']}-{j['gv']} {j['v']}") if x)
            j["m"], j["v"], j["gm"], j["gv"], j["nm"], j["nv"] = j["v"], j["m"], j["gv"], j["gm"], j["nv"], j["nm"]
            if o["gm"] is not None and (o["gm"], o["gv"]) != (j["gm"], j["gv"]):
                j["_og"] = (o["gm"], o["gv"])
        j["data"], j["hora"], j["rodada"] = o["data"], o["hora"], o["rodada"]
        j["fonte"], j["fonte_id"] = "Wikipédia (matriz) + ogol", o["fonte_id"]
        j["_ogol"] = o
        por_par += 1
    for j in jogos:
        if j.get("_ogol"):
            continue
        cand = sorted((o for o in og if id(o) not in usados and _cat_ogol(o) == _cat_jogo(j)
                       and (o["m"], o["v"]) == (j["m"], j["v"])), key=lambda o: o["data"] or "9999")
        if not cand:
            continue
        o = cand[0]
        usados.add(id(o))
        j["data"], j["hora"], j["rodada"] = o["data"], o["hora"], o["rodada"]
        j["fonte"], j["fonte_id"] = "Wikipédia (matriz) + ogol", o["fonte_id"]
        j["_ogol"] = o
        por_par += 1
        res_o = o["ogol"].get("resultado") or ""
        if j.get("dois"):
            j["obs"] = "; ".join(x for x in (j["obs"], f"data e hora do ogol, que dá {res_o} (o jogo não houve)") if x)
            continue
        if o["gm"] is None:
            j["obs"] = "; ".join(x for x in (j["obs"], f"no ogol, \"{res_o}\" sem placar: placar da matriz da Wikipédia, "
                                             f"data e hora do ogol") if x)
            difs.append(f"{j['m']} x {j['v']} ({o['data']}): \"{res_o}\" no ogol, sem placar; a matriz da Wikipédia dá "
                        f"{j['gm']}-{j['gv']}")
            continue
        j["_og"] = (o["gm"], o["gv"])
        difs.append(f"{j['m']} x {j['v']} ({o['data']}): ogol {o['gm']}-{o['gv']}, matriz da Wikipédia {j['gm']}-{j['gv']}")
    # grupo final sem a matriz na Wikipédia (2017/18): os jogos do ogol entre os clubes do grupo
    for e in est["etapas"]:
        if not e["sem_jogos"]:
            continue
        cs = {x["clube"] for x in e["tb"]["ativos"]}
        novos = [o for o in og if id(o) not in usados and _cat_ogol(o) == "grp" and {o["m"], o["v"]} <= cs]
        for o in novos:
            usados.add(id(o))
            j = {"m": o["m"], "v": o["v"], "nm": o["nm"], "nv": o["nv"], "gm": o["gm"], "gv": o["gv"], "fase": e["fase"],
                 "grupo": e["grupo"], "rodada": o["rodada"], "data": o["data"], "hora": o["hora"], "fonte": "ogol",
                 "fonte_id": o["fonte_id"], "especial": None, "pen": None, "campo": None,
                 "obs": "jogo que a matriz da Wikipédia não tem (o artigo só traz a tabela do grupo): placar, data e hora "
                        "do ogol", "_ogol": o}
            e["jogos"].append(j)
            if est["jogos"] is not e["jogos"]:
                est["jogos"].append(j)
        if novos:
            e["sem_jogos"] = False
            ocorr[:] = [x for x in ocorr if x != f"tabela da fase {e['fase']} sem a matriz da Wikipédia"]
            ocorr.append(f"{len(novos)} jogos da fase {e['fase'].lower()} pelo ogol (o artigo da Wikipédia só traz a tabela "
                         f"do grupo, sem a matriz)")
    for j in jogos:
        o = j.get("_ogol")
        if o:   # (o do ogol com o mando ao contrário, MANDO_MATRIZ_CERTO: os nomes trocados)
            nm_, nv_ = (o["nm"], o["nv"]) if o["m"] == j["m"] else (o["nv"], o["nm"])
            nomes[j["m"]][f"ogol:{nm_}"].add(t)
            nomes[j["v"]][f"ogol:{nv_}"].add(t)
    sobra = [o for o in og if id(o) not in usados]
    sem = [j for j in jogos if not j.get("_ogol")]
    ocorr.append(f"ogol: {exatos} jogos da matriz com o mesmo par e placar no ogol (data, hora e rodada do ogol), {por_par} "
                 f"pelo par só" + (f"; {len(sem)} jogos da matriz sem o jogo no ogol" + (
                     f" (ex.: {sem[0]['m']} x {sem[0]['v']}, {sem[0]['fase'].lower()})" if sem else "") if sem else "")
                 + (f"; {len(sobra)} jogos do ogol sem par na matriz (ex.: {sobra[0]['m']} x {sobra[0]['v']} "
                    f"{sobra[0]['ogol'].get('resultado')}, {sobra[0]['data']}, {sobra[0]['ogol'].get('fase')})" if sobra else ""))
    ocorr.extend(f"placar diferente no ogol — {d}" for d in difs[:15])
    if len(difs) > 15:
        ocorr.append(f"... e mais {len(difs) - 15} diferenças com o ogol")


def testar_ogol(t: str, etapas: list[dict], jogos: list[dict], pts, ocorr: list[str]) -> None:
    """O placar do ogol diferente do da matriz (casar_ogol), quando a RSSSF não o trocou: fica o do ogol só quando ele
    fecha melhor com as tabelas publicadas (a da Wikipédia e a da RSSSF), como a RSSSF em casar_rsssf. E o jogo da matriz
    que não está no ogol nem nas rodadas da RSSSF, nos anos em que o ogol tem a fase inteira: sai, quando sem ele as
    tabelas fecham melhor (a matriz com a célula repetida: 2025/26)."""
    for e in etapas:
        pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
        if e["rs"]:
            pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})

        def dist(par):
            c_ = calcular(e["base"] + e["jogos"] if e.get("acumula") else e["jogos"], pts)
            return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in par if c in p_ for q in range(6))
        com_og = sum(1 for j in e["jogos"] if j.get("_ogol"))
        n_esp = sum(pub_wiki(x, pts)[0] for x in e["tb"]["ativos"]) // 2
        for j in list(e["jogos"]):
            if not com_og or len(e["jogos"]) <= n_esp or j.get("_ogol") or j.get("_rs") or j.get("dois") or e.get("acumula"):
                continue
            antes = dist((j["m"], j["v"]))
            e["jogos"].remove(j)
            if dist((j["m"], j["v"])) < antes:
                if jogos is not e["jogos"]:
                    jogos.remove(j)
                ocorr.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: jogo a mais na matriz da Wikipédia (o ogol tem os jogos da "
                             f"fase sem este, e sem ele as tabelas fecham melhor): fora do pacote")
            else:
                e["jogos"].append(j)
        for j in e["jogos"]:
            if "_og" not in j or j.get("trocado") or j["especial"]:
                continue
            antes = dist((j["m"], j["v"]))
            velho = (j["gm"], j["gv"])
            j["gm"], j["gv"] = j["_og"]
            if dist((j["m"], j["v"])) < antes:
                j["trocado"] = True
                j["obs"] = "; ".join(x for x in (j["obs"], f"placar do ogol, que fecha com as tabelas; a matriz da Wikipédia "
                                                 f"dá {velho[0]}-{velho[1]}") if x)
                ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pelo ogol, que fecha com as "
                             f"tabelas; a matriz da Wikipédia dá {velho[0]}-{velho[1]}")
            else:
                j["gm"], j["gv"] = velho


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra (o ponto a mais do vencedor nos pênaltis de 1987)."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j.get("dois"):   # derrota para os dois: um jogo e uma derrota para cada (sem gols, ou o 0-3 de cada um)
            for c in (j["m"], j["v"]):
                t[c][0] += 1
                t[c][3] += 1
                t[c][5] += j.get("dois_gc", 0)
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
    """Tabela de outra competição no mesmo artigo: a 2ª divisão (First Division, Birinci Divizion) e as barragens de
    acesso e rebaixamento ("relegation play-offs", "promotion")."""
    return bool(re.search(r"(?i)first division|birinci|promotion|qualification|relegation play-?offs?\b|"
                          r"divisi[oó] play-?offs?\b|segona", " / ".join(tb["caminho"] or [])))


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    # (o clube com os resultados anulados, fora da tabela: os jogos dele ficam na matriz, sem placar)
    cs = {x["clube"] for x in tb["ativos"]} | ({ANULADOS_CLUBE[t][0]} if t in ANULADOS_CLUBE else set())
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
            j["obs"] = "; ".join(x for x in (f"jogo anulado ({j['gm']}-{j['gv']}): {motivo}", j["obs"]) if x)
            j["gm"] = j["gv"] = None
            j["especial"], j["campo"] = "n/p", None
        if not anul:   # (a matriz da Wikipédia não tem os jogos dele: os da RSSSF com o placar de campo e "annulled")
            for (m, v), (gm, gv, rod, data, nm, nv) in sorted(anulados_rsssf(t, c, cs).items()):
                j = {"m": m, "v": v, "nm": nm, "nv": nv, "gm": None, "gv": None, "fase": "Liga", "grupo": None,
                     "rodada": rod, "data": data, "hora": None, "fonte": "RSSSF", "fonte_id": None, "especial": "n/p",
                     "pen": None, "campo": None, "obs": f"jogo anulado ({gm}-{gv} em campo, pela RSSSF): {motivo}"}
                js.append(j)
                anul.append(j)
        ocorr.append(f"{len(anul)} jogos do {c} anulados (n/p, sem placar; o de campo na observação): {motivo}")
    for b in W["blocos"]:
        if b["clubes"] <= cs:
            js += [wo_pendente(v, "Liga", None) for v in b.get("vazios", [])]
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). 1992: os grupos A e
# B; de 2016/17 a 2019/20: o grupo do título ("Championship round") e o de rebaixamento ("Relegation round")
# (1992 e 1995: os grupos 1 e 2 da 1ª fase; 1992, 1998, 2005 e 2019/20: o grupo do título e o de rebaixamento)
# (1998/99: "Fall season" e, na primavera, "Championship group" e "Relegation group"; desde 2022/23: "Phase I" e "Phase
# II", o grupo do título dos 6 primeiros; "phase ii" antes de "phase i", que está dentro dele)
FASES_WIKI = [("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None)),
              ("first round", ("Fase regular", None)), ("regular season", ("Fase regular", None)),
              ("first stage", ("Fase regular", None))]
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
# clube com os resultados anulados, nos anos da matriz (antes do ogol): temporada -> (clube, motivo e fonte). A matriz da
# Wikipédia não tem os jogos dele: entram os da RSSSF, sem placar (n/p), com o de campo na observação
ANULADOS_CLUBE: dict[str, tuple] = {}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
MATRIZ_COM_DATAS_OGOL: set = set()   # (no and-1, a matriz é a base em todas as temporadas com jogos)
# (1992: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo final, "teams carried head-to-head
# group records with them", RSSSF)
LEVA_SO_DO_GRUPO: set = set()
# a classificação final com os números das tabelas publicadas da última fase (D-74): 1992 e 2005, em que os grupos finais
# levam só os jogos da 1ª fase entre os clubes do grupo (os outros jogos da 1ª fase ficam fora da tabela final); 1998 e
# 1995, em que os jogos da matriz não fecham com as tabelas publicadas (a Wikipédia e a RSSSF de acordo entre si)
ULTIMA_FASE: dict[str, tuple] = {}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {"2000/01": "da 1ª fase nos grupos finais (um terço dos pontos, arredondado para cima; no grupo de "
                                     "rebaixamento, mais 1; RSSSF, ando01.html)"}
# tabela de uma fase que é a de partida, não a final: (temporada, trecho do título da seção). 2005: o grupo do título com
# os jogos da 1ª fase entre os seis ("The qualified teams only keep their head-to-head results ... resulting in the following
# table"); a final é a "Final classification"
TABELAS_FORA: set = set()


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    return [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
            and not any(t_ == W["t"] and k in " / ".join(tb["caminho"] or []) for t_, k in TABELAS_FORA)
            and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
            and not re.search(r"(?i)^(?!.*group).*final standings|starting table", " / ".join(tb["caminho"] or []))]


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
        # (a última seção primeiro: "Championship and relegation rounds / Relegation round" é o de rebaixamento)
        cam = " / ".join(tb["caminho"] or []).lower()
        ult = (tb["caminho"] or [""])[-1].lower()
        fase, grupo = next((fg for k, fg in FASES_WIKI if k in ult), None) or             next((fg for k, fg in FASES_WIKI if k in cam), ("Liga", None))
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
        if not js:   # (2005, grupo de rebaixamento: os jogos em "{{OneLegResult|time||placar|time}}", sem a matriz)
            txt_ = W["texto"]
            fim_ = re.search(r"\n==[^=]", txt_[tb["inicio"]:])
            trecho_ = txt_[tb["inicio"]:tb["inicio"] + fim_.start()] if fim_ else ""
            for a_, gm_, gv_, b_ in re.findall(r"\{\{\s*OneLegResult\s*\|\s*\[\[([^\]]+)\]\][^|]*\|\|\s*(\d+)\s*[–-]\s*(\d+)\s*"
                                               r"\|\s*\[\[([^\]]+)\]\]", trecho_, flags=re.I):
                (am, nm_), (av, nv_) = (a_.split("|") + [a_])[:2], (b_.split("|") + [b_])[:2]
                js.append({"m": W["ident"](am, nm_), "v": W["ident"](av, nv_), "nm": nm_, "nv": nv_, "gm": int(gm_),
                           "gv": int(gv_), "fase": fase, "grupo": grupo, "rodada": None, "data": None, "hora": None,
                           "fonte": "Wikipédia (resultados)", "fonte_id": None, "especial": None, "pen": None,
                           "campo": None, "obs": None})
            if js:
                ocorr.append(f"{len(js)} jogos da fase {fase} pelos resultados da Wikipédia (\"OneLegResult\"), sem a matriz")
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a matriz da Wikipédia")
        # grupo do título e de rebaixamento: a base são os jogos da fase anterior dos seus clubes (a conferência soma os
        # dois quando isso fecha melhor com a tabela: 2001/02)
        # (1945/46: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo, 8 + 10 = 18 jogos)
        base = [k for k in jogos if k["fase"] in ("Primeira fase", "Fase regular") and
                ({k["m"], k["v"]} <= cs if t in LEVA_SO_DO_GRUPO or (t, fase) in LEVA_SO_DO_GRUPO else (k["m"] in cs or k["v"] in cs))] \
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


# 1993/94 a 1995/96: a 1ª divisão em duas ligas de 10 (IA e IB), cada uma em turno e returno no outono e de novo na
# primavera; os 4 últimos da IA e os 4 primeiros da IB trocam de liga no inverno, e a primavera começa com pontos de bônus
# pelo outono. 1996/97 e 1997/98: IA e IB de 12, em três turnos. As duas ligas são a 1ª divisão (a IB abaixo da IA)
IA_IB: set = set()   # (sem uso no arm-1: o formato IA/IB da srb-1)
# (1993/94: as tabelas da primavera da Wikipédia vêm sem o bônus; a "Final table" dela e a RSSSF o trazem)
BONUS_DA_FINAL: set = set()


def liga_ia_ib(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """Uma etapa por tabela da IA e da IB: outono (Primeira fase) e primavera (Segunda fase) até 1995/96; depois, a liga
    (Liga) com as duas. Os jogos de cada etapa: as matrizes da mesma seção. A classificação: a IA e depois a IB da última
    fase; os pontos oficiais são os da tabela da primavera (com o bônus do outono)."""
    final = next((tb for tb in W["tbs"] if "Final table" in (tb["caminho"] or [])), None)
    bonus_f = {x["clube"]: x["ajuste"] or 0 for x in final["ativos"]} if final and t in BONUS_DA_FINAL else {}
    etapas, jogos = [], []
    for tb in W["tbs"]:
        cam = tb["caminho"] or []
        liga = next((g for g in ("IA", "IB") if f"{g} league" in cam), None)
        if not liga or not tb["ativos"]:
            continue
        fase = "Primeira fase" if "Autumn" in cam else "Segunda fase" if "Spring" in cam else "Liga"
        grupo = f"Liga {liga}"
        if fase == "Segunda fase" and bonus_f:
            # (e na ordem dos pontos da primavera, sem o bônus: a ordem oficial é a da "Final table", como a da RSSSF)
            for x in tb["ativos"]:
                x["ajuste"] = bonus_f.get(x["clube"], 0)
            ordem_f = [x["clube"] for x in final["ativos"]]
            tb["ativos"].sort(key=lambda x: ordem_f.index(x["clube"]))
            for k, x in enumerate(tb["ativos"], 1):
                x["posicao"] = k
        prefixo = cam[:-1]   # ["Autumn", "IA league"]: as matrizes da mesma seção
        js = []
        for b in W["blocos"]:
            if (b["caminho"] or [])[:len(prefixo)] != prefixo:
                continue
            for j in b["jogos"]:
                js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": fase,
                           "grupo": grupo, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                           "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                           "campo": (0, 0) if j["wo"] else None,
                           "obs": "; ".join(x for x in (f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else "",
                                                        j.get("troca")) if x) or None})
            js += [wo_pendente(v, fase, grupo) for v in b.get("vazios", [])]
        if not js:
            ocorr.append(f"tabela da {grupo} ({fase.lower()}) sem a matriz da Wikipédia")
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": not js,
                       "oficial": fase != "Primeira fase"})
        jogos += js
    ultima = "Segunda fase" if any(e["fase"] == "Segunda fase" for e in etapas) else "Liga"
    if bonus_f:
        ocorr.append("as tabelas da primavera da Wikipédia vêm sem os pontos de bônus do outono e na ordem dos pontos da "
                     "primavera; o bônus e a ordem oficial são os da \"Final table\" do artigo, como na RSSSF (\"Bonus "
                     "Points from fall\")")
    ordem = [x["clube"] for g in ("Liga IA", "Liga IB") for e in etapas if (e["fase"], e["grupo"]) == (ultima, g)
             for x in e["tb"]["ativos"]]
    if ultima == "Segunda fase":
        formato = ("a 1ª divisão em duas ligas de 10 (IA e IB): no outono, turno e returno em cada uma; no inverno, os 4 "
                   "últimos da IA descem para a IB e os 4 primeiros da IB sobem; na primavera, turno e returno de novo, com "
                   "pontos de bônus pelo outono; o campeão é o 1º da IA da primavera")
        fonte_ordem = ("Wikipédia (a IA da primavera e depois a IB; os números somam o outono e a primavera, os pontos são "
                       "os oficiais da primavera, com o bônus)")
    else:
        formato = ("a 1ª divisão em duas ligas de 12 (IA e IB), em três turnos (33 jogos); o campeão é o 1º da IA; os "
                   "últimos da IA e os primeiros da IB trocam de liga para a temporada seguinte")
        fonte_ordem = "Wikipédia (a IA e depois a IB)"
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
    base = [b for b in W["blocos"] if b["clubes"] <= cs and len(b["clubes"]) >= len(cs) - 1]
    # (e o 2º quadro da mesma matriz, "match2_", com só os pares que se enfrentaram duas vezes na mesma casa: Faza 2)
    invs = {b["inv"] for b in base}
    return [b for b in W["blocos"] if b["clubes"] <= cs and (b in base or b["inv"] in invs)]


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
        # (no ogol, os jogos dele vêm todos como "ANU", sem placar, até os que não houve depois da exclusão: ficam os que a
        # RSSSF dá com o placar de campo "[annulled]", com esse placar na observação; os outros saem)
        rs_an = anulados_rsssf(t, an_c, liga | {an_c})
        for j in list(an_js):
            if j["gm"] is None:
                fs = rs_an.pop((j["m"], j["v"]), None)
                if fs is None:
                    an_js.remove(j)
                    jogos.remove(j)
                    ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): \"{j['ogol']['resultado']}\" no ogol, sem o jogo "
                                 f"anulado na RSSSF (não houve: depois da saída do {an_c}): fora do pacote")
                    continue
                j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({fs[0]}-{fs[1]} em campo, pela RSSSF; no ogol, "
                                                 f"\"{j['ogol']['resultado']}\" sem placar): {an_m}") if x)
            else:
                j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {an_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        if rs_an:
            ocorr.append(f"jogos anulados do {an_c} na RSSSF sem o jogo no ogol: {sorted(rs_an)}")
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
        base = [j for j in regular if ({j["m"], j["v"]} <= cs if t in LEVA_SO_DO_GRUPO or (t, fase) in LEVA_SO_DO_GRUPO else (j["m"] in cs or j["v"] in cs))]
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


# ------------------------------------------------------------------ artilheiros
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


# temporada em que o artilheiro sai da tabela "Top goalscorers" e não da ficha do artigo: temporada -> motivo
ARTILHEIRO_TABELA: dict[str, str] = {
    "2024/25": ("a ficha do artigo dá Guillaume López com 11 gols (de antes do fim da temporada); fica a tabela \"Top scorers\" "
                "do artigo, com a classificação final (\"Final standings\", pelo Flashscore): Guillaume Lopez, 24"),
}


def artilheiros_wiki(t: str, W: dict, ocorr: list[str]) -> list[dict]:
    """O artilheiro (ou os empatados no 1º lugar): o "top_goalscorer" da ficha do artigo da temporada (nome e gols) e o
    clube pela tabela "Top goalscorers"; sem a ficha, os da tabela com o maior número de gols."""
    tab_ = _tabela_artilheiros(t, W)
    m = re.search(r"\|\s*top_goalscorer\s*=([^\n]*)", W["texto"])
    fonte = f"Wikipédia ({wiki_titulo(t)})"
    # (a ficha vazia ou "TBA": a tabela; a de 2024/25 é de agosto de 2024, do começo da temporada: a tabela)
    if m and (limpar(re.sub(r"<ref.*?(?:</ref>|/>)", "", m.group(1))).strip() in ("", "TBA") or t in ARTILHEIRO_TABELA):
        if t in ARTILHEIRO_TABELA:
            ocorr.append(f"artilheiro: {ARTILHEIRO_TABELA[t]}")
        m = None
    if m:
        v = re.sub(r"<ref.*?(?:</ref>|/>)", "", m.group(1))
        # (o clube e os gols juntos: "Luís dos Reis ([[FC Lusitanos|Lusitanos]], 13 goals)", 2013/14)
        cg = re.search(r"\(\s*\[\[([^\]|]+)(?:\|[^\]]*)?\]\]\s*,\s*(\d+)\s*goals?\)", v)
        if cg:
            c_ = clubes.link(cg.group(1), None, t)
            return [{"temporada": t, "jogador": _jogador(v[:cg.start()]), "clube": clubes.exibicao(c_) if c_ else None,
                     "gols": int(cg.group(2)), "fonte": fonte + " ficha"}]
        g = re.search(r"\((\d+)\s*(?:goals?)?(?:\s*each)?\)", v)
        nomes = [_jogador(x) for x in re.split(r"<br\s*/?>", re.sub(r"\(\d+\s*(?:goals?)?(?:\s*each)?\)", "", v))
                 if limpar(x).strip()]
        if not g or not nomes:
            ocorr.append(f"artilheiro da ficha do artigo sem ler: {limpar(v)}")
            return []
        res = []
        for n in nomes:
            linha = next((x for x in tab_ if _normal(x[0]) == _normal(n)), None)
            if linha and linha[2] != int(g.group(1)):
                ocorr.append(f"artilheiro: {n} com {g.group(1)} gols na ficha do artigo e {linha[2]} na tabela \"Top "
                             f"goalscorers\" (fica o da ficha)")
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


# ------------------------------------------------------------------ artilheiros: as outras fontes (ajuste de 25/12/2026)
# A ficha e a tabela do artigo da temporada (artilheiros_wiki) votam com a lista do artigo da liga ("Primera Divisió",
# "Top scorers"), a RSSSF (a linha "Topscorer" de 1996/97, 1997/98 e 2003/04), a Wikipédia em espanhol (a ficha e a tabela
# do artigo da temporada e a coluna "Goleador" do artigo da liga), as estatísticas do ogol (desde 2016/17: antes o ogol
# não tem os autores dos gols) e o transfermarkt (só nas temporadas de fase única: nas do split, de 2000/01 a 2021/22,
# a lista dele é só da fase regular, como a "Regular season top goalscorers" de 2016/17). PE-T2: duas fontes que
# concordam valem contra uma (artilheiros_fontes.votar).
from artilheiros_fontes import DOIS_CLUBES, ler_ogol, ler_tm, topo as topo_lista, votar  # noqa: E402

FONTE_EN_LISTA = "Wikipédia (Primera Divisió, Top scorers)"
FONTE_ES_LISTA = "Wikipédia (es) (Primera División de Andorra, Historial)"
# nome da RSSSF com o patrocínio que o cadastro não reconhece (o clube pelos números, clubes_and.py)
RSSSF_ARTILHEIRO_CLUBE = {"Don Pernil Santa Coloma": "FC Santa Coloma"}


def _limpo_wiki(s: str) -> str:
    s = re.sub(r"<ref.*?(?:</ref>|/>)", "", s, flags=re.S)
    s = re.sub(r"\{\{(?:flagicon|bandera|flag|small)\|[^{}]*\}\}", "", s, flags=re.I)
    return s.replace("'''", "").replace("''", "").strip()


def _clube_wiki(cel: str, t: str) -> str | None:
    lk = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", cel)
    if lk:
        return clubes.link(lk.group(1).strip(), None, t) or clubes.esd(limpar(lk.group(2) or lk.group(1)), t)
    n = limpar(_limpo_wiki(cel)).strip()
    return clubes.esd(n, t) if n and n != "-" else None


def _jog_wiki(cel: str) -> str:
    """O nome visível do jogador ("[[Rafael Sanchez Pedrosa|Rafael Sánchez]]" -> "Rafael Sánchez"; "{{ill|Faysal
    Chouaib|fr}}" -> "Faysal Chouaib")."""
    cel = re.sub(r"\{\{ill\|([^|{}]+)[^{}]*\}\}", r"\1", _limpo_wiki(cel))
    lk = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", cel)
    nome = (lk.group(2) or lk.group(1)) if lk else limpar(cel)
    return re.sub(r"\s*\([^)]*\)$", "", nome).strip()


def lista_en() -> dict[str, list[tuple]]:
    """A tabela "Top scorers" do artigo "Primera Divisió": temporada -> [(jogador, clube, gols)] (o rowspan de 2006/07 e a
    célula com dois nomes de 2021/22)."""
    arq = DADOS / "wikipedia" / "Primera Divisió.wiki"
    txt = arq.read_text(encoding="utf-8")
    i = txt.find("==Top scorers==")
    corpo = txt[i:txt.find("\n|}", i)]
    res, t = defaultdict(list), None
    for ln in re.split(r"\n\|-[^\n]*", corpo)[1:]:
        cels = [c.strip() for l in ln.strip().split("\n") if l.startswith("|") for c in l[1:].split("||")]
        cels = [c for c in cels]
        m = re.search(r"\[\[(\d{4})[–-](\d{2,4}) Primera Divisió", ln)
        if m:
            t = f"{m.group(1)}/{m.group(2)[-2:]}"
            cels = cels[1:]
        if t is None or len(cels) < 3:
            continue
        # (2021/22: os dois nomes e os dois clubes em linhas da mesma célula)
        jogs = [x for x in re.split(r"\n", ln) if re.search(r"\{\{flagicon", x)]
        if len(jogs) > 1:
            cl = [x for x in re.split(r"\n", ln) if re.fullmatch(r"\|?\[\[[^\]]+\]\]", x.strip())]
            g = int(re.findall(r"\n\|\s*(\d+)\s*$", ln)[-1]) if re.findall(r"\n\|\s*(\d+)\s*$", ln) else None
            for k, j in enumerate(jogs):
                c = _clube_wiki(cl[k], t) if k < len(cl) else None
                if g:
                    res[t].append((_jog_wiki(j.lstrip("|")), c, g))
            continue
        jog, clube, gols = cels[0], cels[1], cels[-1]
        if not re.fullmatch(r"\d+", limpar(gols).strip()):
            continue
        res[t].append((_jog_wiki(jog), _clube_wiki(clube, t), int(limpar(gols).strip())))
    return res


def es_titulo(t: str) -> str:
    return f"Primera División de Andorra {t[:4]}-{'2000' if t == '1999/00' else t[-2:]}"


def lista_es() -> dict[str, list[tuple]]:
    """A coluna "Goleador" do "Historial" do artigo "Primera División de Andorra" (es): "{{bandera|AND}} Patricio González
    - '''25''' ([[CE Principat|Principat]])", com os empatados separados por <br/>."""
    arq = DADOS / "wikipedia-es" / "Primera División de Andorra.wiki"
    if not arq.exists():
        return {}
    txt = arq.read_text(encoding="utf-8")
    i = txt.find("== Historial ==")
    res = defaultdict(list)
    for r in txt[i:txt.find("\n|}", i)].split('|- align="center"')[1:]:
        cels = [c.strip() for c in r.strip().split("\n")]
        m = re.search(r"(\d{4})-(\d{2,4})", cels[0])
        if not m or len(cels) < 5:
            continue
        t = f"{m.group(1)}/{m.group(2)[-2:]}"
        for parte in re.split(r"<br\s*/?>", cels[4]):
            g = re.search(r"-\s*'''(\d+)'''\s*\((.*)\)\s*$", parte.strip())
            if g:
                res[t].append((_jog_wiki(parte[:g.start()].split("|", 2)[-1] if parte.lstrip().startswith("|") else
                                         parte[:g.start()]), _clube_wiki(g.group(2), t), int(g.group(1))))
    return res


def temporada_es(t: str) -> tuple[list[tuple], str] | None:
    """O artigo da temporada na Wikipédia em espanhol: a ficha ("|est1 = {{bandera|AND}} [[Victor Bernat]] (16)", os
    empatados com <br />) com o clube pela tabela "Máximos goleadores" / "Goleadores"; sem a ficha, os primeiros da
    tabela. -> ([(jogador, clube, gols)], texto da fonte)."""
    arq = DADOS / "wikipedia-es" / f"{es_titulo(t)}.wiki"
    if not arq.exists():
        return None
    txt = arq.read_text(encoding="utf-8")
    fonte = f"Wikipédia (es) ({es_titulo(t)})"
    tab_ = []
    m = re.search(r"(?m)^==+\s*(?:Máximos goleadores|Goleadores|Tabla de goleadores)\s*==+\s*$", txt)
    if m:
        sec = txt[m.end():]
        k = sec.find("{|")
        corpo = sec[k:sec.find("\n|}", k)] if k >= 0 else ""
        for ln in re.split(r"\n\|-[^\n]*", corpo)[1:]:
            cels = [c.strip() for l in ln.strip().split("\n") if l[:1] in ("|", "!") for c in l[1:].split("||")]
            cels = [re.sub(r"^\s*(?:align|style|bgcolor|colspan)[^|]*\|", "", c).strip() for c in cels]
            ij = next((i for i, c in enumerate(cels) if re.search(r"\{\{(bandera|flag)", c, re.I)), None)
            if ij is None or ij + 2 >= len(cels):
                continue
            g = re.sub(r"\D", "", limpar(cels[ij + 2]))
            if g:
                tab_.append((_jog_wiki(cels[ij]), _clube_wiki(cels[ij + 1], t), int(g)))
    fi = re.search(r"\|\s*est1\s*=([^\n]*)", txt)
    ficha = []
    if fi and limpar(_limpo_wiki(fi.group(1))).strip():
        v = fi.group(1)
        clube_f = None
        partes = re.split(r"<br\s*/?>", v)
        for p in partes:
            g = re.search(r"\((\d+)(?:\s*goles)?\)", p)
            if g:
                ficha.append([_jog_wiki(p[:g.start()]), None, int(g.group(1))])
            elif re.search(r"\[\[", p):   # (2017/18: o clube depois do <br/>)
                clube_f = _clube_wiki(p, t)
        for x in ficha:
            linha = next((y for y in tab_ if mesmo_nome(y[0], x[0])), None)
            x[1] = (linha[1] if linha else None) or clube_f
        if ficha:
            return [tuple(x) for x in ficha], fonte + " ficha"
    if tab_:
        return topo_lista(tab_), fonte + " tabela Máximos goleadores"
    return None


def mesmo_nome(a: str, b: str) -> bool:
    from artilheiros_fontes import mesmo
    return mesmo(a, b)


def rsssf_artilheiro(t: str) -> list[tuple]:
    """A linha "Topscorer:" (1996/97: "Patricio Gonzalez Fernandez (CE Principat) - 25"; 1997/98: "Rafael Sanchez Pedrosa
    (Don Pernil Santa Coloma)  36") ou "Topscorer Overall:" (2003/04: "16 Jorge Filipe Sa Silva Carneiro (Sant Julià)")."""
    p = pagina_rsssf(t)
    if not p:
        return []
    m = re.search(r"(?m)^Topscorer(?: Overall)?:\s*\n(.+)$", p[0])
    if not m:
        return []
    ln = m.group(1).strip()
    a = re.match(r"^(\d+)\s+(.+?)\s*\(([^)]+)\)$", ln) or None
    b = re.match(r"^(.+?)\s*\(([^)]+)\)\s*-?\s*(\d+)$", ln)
    if a:
        nome, clube, gols = a.group(2), a.group(3), int(a.group(1))
    elif b:
        nome, clube, gols = b.group(1), b.group(2), int(b.group(3))
    else:
        return []
    c = clubes.esd(RSSSF_ARTILHEIRO_CLUBE.get(clube, clube), t)
    return [(nome, c, gols)]


def artilheiros(tab: dict, wikis: dict, ocorr: dict) -> list[dict]:
    """O voto das fontes, temporada a temporada; o clube tem de estar na classificação da temporada."""
    en_l, es_l = lista_en(), lista_es()
    da_liga = defaultdict(set)
    for x in tab["classificacao_final"]:
        da_liga[x["temporada"]].add(x["clube"])
    fases = Counter(f["temporada"] for f in tab["fases"])
    res = []
    for t in TEMPORADAS:
        fontes = []
        if t in wikis:
            # (as ocorrências do artigo sozinho: a do clube que falta deixa de valer, porque as outras fontes o dão)
            oc_en: list[str] = []
            en_t = artilheiros_wiki(t, wikis[t], oc_en)
            ocorr[t].extend(o for o in oc_en if not o.endswith("sem o clube"))
            if en_t:
                fontes.append({"site": "wiki-en", "fonte": en_t[0]["fonte"],
                               "artilheiros": [(a["jogador"], a["clube"], a["gols"]) for a in en_t]})
        fontes.append({"site": "wiki-en", "fonte": FONTE_EN_LISTA, "artilheiros": en_l.get(t, [])})
        rs = rsssf_artilheiro(t)
        fontes.append({"site": "rsssf", "fonte": f"RSSSF ({rsssf_nome(t)}.html, Topscorer)", "artilheiros": rs})
        es_t = temporada_es(t)
        if es_t:
            fontes.append({"site": "wiki-es", "fonte": es_t[1], "artilheiros": es_t[0]})
        fontes.append({"site": "wiki-es", "fonte": FONTE_ES_LISTA, "artilheiros": es_l.get(t, [])})
        arq_og = next(iter(sorted((DADOS / "ogol" / "artilheiros").glob(f"artilheiros_{t.replace('/', '-')}_*.html"))),
                      Path("-"))
        og = ler_ogol(arq_og)
        fontes.append({"site": "ogol", "fonte": "ogol (estatísticas da edição)",
                       "artilheiros": [(j, clubes.esd(c, t) if c else None, g) for j, c, g in topo_lista(og)]})
        tm = ler_tm(DADOS / "transfermarkt" / f"tm_{t.replace('/', '-')}.html")
        if tm and fases[t] > 1:
            ocorr[t].append("artilheiro: a lista do transfermarkt é só da fase regular (fica fora do voto): "
                            + ", ".join(f"{j} {g}" for j, c, g in topo_lista(tm)))
            tm = None
        fontes.append({"site": "tm", "fonte": "transfermarkt (torschuetzenliste)",
                       "artilheiros": [(j, clubes.esd(c, t) if c else None, g) for j, c, g in topo_lista(tm)]})
        escolhidos, oc = votar([f for f in fontes if f["artilheiros"]])
        ocorr[t].extend(oc)
        for x in escolhidos:
            cs = da_liga.get(t, set())
            # o nome: o da 1ª fonte (na ordem acima) que traz o jogador, mesmo com outro número de gols; o clube: o que
            # mais sites dão a ele (com qualquer número de gols), entre os da classificação da temporada
            mesmos = [(f["site"], a) for f in fontes for a in f["artilheiros"] if mesmo_nome(a[0], x["jogador"])]
            x["jogador"] = mesmos[0][1][0] if mesmos else x["jogador"]
            x["clubes"] = [(a[1], site) for site, a in mesmos if a[1]]
            # (um voto por site: o artigo da temporada e o da liga na mesma Wikipédia contam um só)
            votos = Counter(c for c, _ in dict.fromkeys(x["clubes"]) if c and clubes.exibicao(c) in cs)
            c = votos.most_common(1)[0][0] if votos else None
            outros = {clubes.exibicao(k) for k, _ in x["clubes"] if k} - ({clubes.exibicao(c)} if c else set())
            if outros:
                ocorr[t].append(f"artilheiro {x['jogador']}: clube {clubes.exibicao(c) if c else '(nenhum da temporada)'} "
                                f"(outras fontes: {', '.join(sorted(outros))})")
            # (o artilheiro que jogou por dois clubes na temporada: fica o clube do voto, com a lista do ogol)
            dois = next((v for (a_, j_), v in DOIS_CLUBES.items() if a_ == arq_og.name and mesmo_nome(j_, x["jogador"])),
                        None)
            if dois:
                ocorr[t].append(f"artilheiro {x['jogador']}: jogou por dois clubes na temporada (ogol: {', '.join(dois)}); "
                                f"fica {clubes.exibicao(c) if c else '(nenhum)'}, o clube que as fontes dão")
            res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(x["jogador"], x["jogador"]),
                        "clube": clubes.exibicao(c) if c else None, "gols": x["gols"], "fonte": " + ".join(x["fontes"])})
    return res



# ------------------------------------------------------------------ 1994/95 e 1995/96: só o campeão ou só a tabela
# o que se sabe da edição só com o campeão (1994/95)
ANTIGAS_TEXTO = ("só o campeão (lista de campeões da RSSSF, andochamp.html): o título amador de antes da criação da "
                 "Primera Divisió pela FAF em 1995, que a federação reconhece (artigo \"Primera Divisió\" da Wikipédia em "
                 "inglês e em catalão); a RSSSF não tem página da temporada (nem a tabela em andohist.html), a Wikipédia não "
                 "tem artigo e o ogol não tem a edição; sem a tabela nem os jogos")
# a nota de 1995/96 (só a tabela)
SO_TABELA_TEXTO = ("só a tabela final (RSSSF, ando96.html e andohist.html; Wikipédia, \"1995–96 Primera Divisió\"): nenhuma "
                   "fonte tem os jogos (a Wikipédia não tem a matriz, a RSSSF só a tabela e a final da copa, o ogol vem vazio)")


def montar_antigas(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict, clubes_de: dict, wikis: dict) -> list[tuple]:
    """1994/95: só o campeão da lista da RSSSF (sem classificação no pacote: o carregador põe o campeão em 1º). 1995/96: só
    a tabela final, a da RSSSF (ando96.html) conferida linha a linha com a da Wikipédia (as duas são as tabelas
    publicadas; não há jogos para conferir com elas). Rebaixado: quem não está na temporada seguinte do escopo (ninguém
    caiu em 1995/96: a Segona Divisió só foi criada em 1999)."""
    linhas_rel = []
    for t in ANTIGAS:
        nome = camp_rs[t]
        c = nome_rs_1(nome, t)
        if c is None:
            raise SystemExit(f"{t}: campeão da RSSSF sem cadastro: {nome}")
        nomes[c][f"rsssf:{re.sub(r'\s*\(.*?\)$', '', nome)}"].add(t)
        ocorr[t].append(ANTIGAS_TEXTO)
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": None, "pontos_vitoria": None, "pontos_empate": None, "pontos_derrota": None,
            "formato": "liga amadora; só o campeão (sem a tabela nem os jogos)", "campeao": clubes.exibicao(c),
            "vice": None, "co_campeao": None, "fontes": "RSSSF", "observacao": ANTIGAS_TEXTO, "oficial": None})
        tab["conferencia"].append({"temporada": t, "jogos": 0, "jogos_esperados": None, "tabelas_conferidas": 0,
                                   "tabelas_divergentes": 0, "gols": 0, "gols_com_autor": 0,
                                   "observacao": f"só o campeão ({clubes.exibicao(c)}); lista da RSSSF: {nome}"})
        linhas_rel.append((t, 0, 0, 0, 0, 0, 0, clubes.exibicao(c), ""))
        print(f"{t}: só o campeão, {c}", flush=True)
    for t in SO_TABELA:
        tb = tabelas_rsssf(t)[0]
        url = rsssf_url(t)
        W = wikis[t]
        tw = max(W["tbs"], key=lambda x: len(x["times"]))
        pw = {x["clube"]: x for x in tw["times"]}
        cs = []
        for x in tb:
            c = nome_rs_1(x["nome"], t)
            if c is None:
                raise SystemExit(f"{t}: clube da tabela da RSSSF sem cadastro: {x['nome']}")
            x["clube"] = c
            cs.append(c)
            nomes[c][f"rsssf:{x['nome']}"].add(t)
        for y in tw["times"]:
            nomes[y["clube"]][f"wikipedia:{y['nome']}"].add(t)
        seguinte = clubes_de.get(WIKI[0], set())
        clubes_de[t] = set(cs)
        # a tabela da RSSSF x a da Wikipédia, linha a linha (o clube, a posição e os números)
        difs = []
        for x in tb:
            y = pw.get(x["clube"])
            if y is None:
                difs.append(f"{x['clube']} sem a linha na tabela da Wikipédia")
                continue
            a_ = pub_rs(x)[:7]
            b_ = pub_wiki(y, TRES)
            if a_ != b_ or x["posicao"] != y["posicao"]:
                difs.append(f"{x['clube']}: RSSSF {x['posicao']}º {a_}, Wikipédia {y['posicao']}º {b_}")
        if set(pw) != set(cs):
            difs.append(f"clubes só numa das tabelas: {sorted(set(pw) ^ set(cs))}")
        ocorr[t].append(SO_TABELA_TEXTO)
        ocorr[t].append("tabela final da RSSSF x a da Wikipédia: " + ("iguais (os 10 clubes, as posições e os números)"
                                                                     if not difs else "diferentes — " + "; ".join(difs)))
        # as contas da tabela: J = V + E + D, pontos = 3V + E, gols pró = gols contra
        contas = []
        for x in tb:
            if x["jogos"] != x["vitorias"] + x["empates"] + x["derrotas"]:
                contas.append(f"{x['clube']}: {x['jogos']} jogos e {x['vitorias']}-{x['empates']}-{x['derrotas']}")
            if x["pontos"] != 3 * x["vitorias"] + x["empates"]:
                contas.append(f"{x['clube']}: {x['pontos']} pontos e o V-E-D dá {3 * x['vitorias'] + x['empates']}")
        gp, gc = sum(x["gols_pro"] for x in tb), sum(x["gols_contra"] for x in tb)
        v, d = sum(x["vitorias"] for x in tb), sum(x["derrotas"] for x in tb)
        if gp != gc:
            contas.append(f"a soma dos gols pró ({gp}) não é a dos gols contra ({gc})")
        if v != d:
            contas.append(f"a soma das vitórias ({v}) não é a das derrotas ({d})")
        ocorr[t].append("as contas da tabela " + ("fecham (jogos, pontos, gols e vitórias x derrotas)" if not contas else
                                                  "não fecham — " + "; ".join(contas)))
        rebaixados = set()
        for c in cs:
            if c not in seguinte:
                if (t, c) in NAO_REBAIXADOS:
                    ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                else:
                    rebaixados.add(c)
        for x in tb:
            obs = ["números da tabela publicada (sem os jogos)"]
            aj = x["pontos"] - (3 * x["vitorias"] + x["empates"])
            if aj:   # (1995/96: o Montanbaldosa com 25 pontos na RSSSF e 28 pelo V-E-D)
                y = pw.get(x["clube"])
                obs.append(f"{x['pontos']} pontos na tabela da RSSSF, {aj:+d} em relação às {x['vitorias']} vitórias e "
                           f"{x['empates']} empates, sem o motivo; a Wikipédia dá "
                           f"{pub_wiki(y, TRES)[6] if y else '—'}, sem punição")
            if (t, x["clube"]) in NAO_REBAIXADOS:
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, x['clube'])]}")
            tab["classificacao_final"].append({
                "temporada": t, "posicao": x["posicao"], "clube": clubes.exibicao(x["clube"]), "jogos": x["jogos"],
                "vitorias": x["vitorias"], "empates": x["empates"], "derrotas": x["derrotas"], "gols_pro": x["gols_pro"],
                "gols_contra": x["gols_contra"], "pontos": x["pontos"], "ajuste_pontos": aj,
                "situacao": "campeao" if x["posicao"] == 1 else "rebaixado" if x["clube"] in rebaixados else None,
                "fonte": "RSSSF (tabela final), igual à da Wikipédia" if not difs else "RSSSF (tabela final)",
                "observacao": "; ".join(obs)})
            for fonte, linha in (("RSSSF", x), ("Wikipédia", pw.get(x["clube"]))):
                if linha is None:
                    continue
                n_ = pub_rs(linha) if fonte == "RSSSF" else pub_wiki(linha, TRES)
                tab["tabelas_publicadas"].append({
                    "temporada": t, "fase": "Liga", "grupo": None, "posicao": linha["posicao"], "nome_fonte": linha["nome"],
                    "clube": clubes.exibicao(x["clube"]), "jogos": n_[0], "vitorias": n_[1], "empates": n_[2],
                    "derrotas": n_[3], "gols_pro": n_[4], "gols_contra": n_[5], "pontos": n_[6],
                    "fonte": url if fonte == "RSSSF" else url_wiki(t)})
        campeao = tb[0]["clube"]
        nome = camp_rs.get(t)
        if nome_rs_1(nome or "", t) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome} (tabela: {campeao})")
        n = len(tb)
        tab["fases"].append({"temporada": t, "ordem": 1, "fase": "Liga", "tipo": "liga", "num_grupos": None,
                             "formato_serie": "pontos_corridos", "criterio": "pontos (a ordem da tabela publicada)"})
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": n, "pontos_vitoria": 3, "pontos_empate": None, "pontos_derrota": None,
            "formato": f"pontos corridos em turno e returno, {n} clubes (18 jogos cada); só a tabela final (RSSSF e "
                       f"Wikipédia); sem rebaixamento (a Segona Divisió só foi criada em 1999)",
            "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(tb[1]["clube"]), "co_campeao": None,
            "fontes": "RSSSF + Wikipédia", "observacao": "; ".join([SO_TABELA_TEXTO] + [
                f"{y['clube']} {y['pontos'] - 3 * y['vitorias'] - y['empates']:+d} pontos na tabela da RSSSF (a Wikipédia não "
                f"tira os pontos; sem o motivo)" for y in tb if y["pontos"] != 3 * y["vitorias"] + y["empates"]]),
            "oficial": None})
        tab["conferencia"].append({"temporada": t, "jogos": 0, "jogos_esperados": None, "tabelas_conferidas": 0,
                                   "tabelas_divergentes": 0, "gols": 0, "gols_com_autor": 0,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome or '—'}; só a "
                                                 f"tabela final (a da RSSSF " + ("igual à" if not difs else "diferente da")
                                                 + " da Wikipédia; sem jogos para conferir)"})
        linhas_rel.append((t, n, 0, 0, 0, 0, 0, clubes.exibicao(campeao),
                           "; ".join(f"{y['clube']} {y['pontos'] - 3 * y['vitorias'] - y['empates']:+d} pontos (só na RSSSF)"
                                     for y in tb if y["pontos"] != 3 * y["vitorias"] + y["empates"])))
        print(f"{t}: tabela final, {n} clubes, campeão {campeao}", flush=True)
    return linhas_rel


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

    wikis = {t: ler_wiki(t) for t in SO_TABELA + LIGA}
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if t >= OGOL_DESDE and (DADOS / "ogol" / f"and1_{t.replace('/', '-')}.json").exists()}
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
        for d, m, v, gm, gv, fase, obs, fonte, *pen in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": pen[0] if pen else None,
                            "pen_venc": (m if pen[0][0] > pen[0][1] else v) if pen else None, "regular": False,
                            "fase_fixa": fase})

    mapa_espn = votar_espn(ogol, espn)
    linhas_rel += montar_antigas(tab, nomes, ocorr, camp_rs, clubes_de, wikis)   # (1994/95 e 1995/96)

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        ocorr[t].extend(f"resultados anulados, fora do pacote: {c} ({m})" for c, m in FORA_ANULADOS.get(t, []))
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in OGOL_CLUBE_ERRADO.items() if t_ == t)
        ocorr[t].extend(OGOL_AVISOS.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        est = (liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(t, W, pts, ocorr[t])
        for m, v, fase, gc_, motivo in DERROTA_DOIS.get(t, []):   # derrota para os dois que a matriz não tem ("null")
            e_ = next(e for e in est["etapas"] if e["fase"] == fase)
            j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": fase, "grupo": None, "rodada": None,
                 "data": None, "hora": None, "fonte": "Wikipédia (matriz, nota)", "fonte_id": None, "especial": "awd",
                 "pen": None, "campo": None, "obs": f"derrota para os dois: {motivo}", "dois": True, "dois_gc": gc_}
            e_["jogos"].append(j)
            if est["jogos"] is not e_["jogos"]:
                est["jogos"].append(j)
            ocorr[t].append(f"{m} x {v}: derrota para os dois ({motivo})")
        if t in ogol:
            casar_ogol(t, est, ogol[t], nomes, ocorr[t])
        for e in est["etapas"]:   # grupo final com a tabela acumulada (com a fase regular)? a RSSSF e o ogol casam com ela
            if e["base"]:
                n_j = Counter(c for j in e["jogos"] for c in (j["m"], j["v"]))
                e["acumula"] = sum(pub_wiki(x, pts)[0] > n_j[x["clube"]] for x in e["tb"]["ativos"]) > len(e["tb"]["ativos"]) / 2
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
                if j["gm"] is not None or (t, j["m"], j["v"], j["data"]) in MESA or j.get("especial") == "n/p":
                    continue   # (os anulados ficam sem placar)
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
                if not cand and t in WO_DA and WO_DA[t][0] in (j["m"], j["v"]) and j["ogol"]["resultado"] == "DA":
                    # o clube que desistiu no meio da temporada: o jogo dado por 3-0 ao adversário (a matriz tem o par com o
                    # mando invertido, ou não tem o jogo)
                    j["gm"], j["gv"] = (0, 3) if j["m"] == WO_DA[t][0] else (3, 0)
                    j["especial"] = "awd"
                    j["obs"] = f"W.O. (no ogol, \"DA\", sem placar): {WO_DA[t][1]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): \"DA\" no ogol; fica {j['gm']}-{j['gv']} (W.O.: "
                                    f"{WO_DA[t][1]})")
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
            # "DA" no ogol: o W.O. do clube que desistiu ou foi excluído; o jogo não houve, e a data do ogol é a marcada
            # (fica na observação; sem ela, o adversário ficava com dois jogos no mesmo dia: Shirak em 23/04/2021)
            # (só os do clube que saiu: em 2024/25 a RSSSF dá alguns "Technical result" com o placar de campo anulado)
            sem_data_da = [j for j in jogos if j.get("ogol") and j["ogol"].get("resultado") == "DA" and j["data"]
                           and t in WO_DA and WO_DA[t][0] in (j["m"], j["v"])]
            for j in sem_data_da:
                j["obs"] = "; ".join(x for x in (j["obs"], f"não houve jogo: {j['data']} é a data marcada no ogol") if x)
                j["data"] = j["hora"] = None
            if sem_data_da:
                ocorr[t].append(f"{len(sem_data_da)} W.O. (\"DA\" no ogol) sem data: não houve jogo, e a data do ogol (a "
                                f"marcada) fica na observação")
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
                # (só os pares que o ogol tem: em 2008/09 e 2014/15 o ogol não tem a primavera)
                pares = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in jogos)
                ult_og = max((j["data"] for j in jogos if j["fonte"] == "ogol" and j["data"]), default="9999")
                com_par = [x for x in rs_jogos if (x["r"]["data"] or "") <= ult_og]
                iguais = sum(1 for x in com_par if pares[(x["cm"], x["cv"], x["gm"], x["gv"])])
                if iguais < 0.9 * len(com_par):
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
            faltam_og = []   # jogos que o ogol não tem (2008/09, 2010/11 e 2014/15: a primavera), da matriz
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
                    if anu:
                        ocorr[t].append(f"{m} x {v}: no ogol, \"{anu['resultado']}\" sem placar ({anu['data']}); entra "
                                        f"{gm}-{gv} pela matriz da Wikipédia")
                    else:
                        faltam_og.append(j)
            if faltam_og:
                # a data, a rodada e os autores das rodadas da RSSSF, pelo par e pelo placar (um jogo só)
                usados_rs = set()
                for j in faltam_og:
                    cand = [x for x in rs_jogos if (x["cm"], x["cv"], x["gm"], x["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])
                            and id(x) not in usados_rs]
                    if len(cand) != 1:
                        continue
                    usados_rs.add(id(cand[0]))
                    r_ = cand[0]["r"]
                    j["data"], j["rodada"] = r_["data"], r_["rodada"]
                    j["fonte"] = "Wikipédia (matriz) + RSSSF"
                    j["obs"] = j["obs"].replace(", sem data", "; a data e a rodada da RSSSF") if r_["data"] else j["obs"]
                    j["autores_rs"] = autores_rs(r_, t) if not j.get("especial") else None
                n_rs = sum(1 for j in faltam_og if j["fonte"].endswith("RSSSF"))
                ocorr[t].append(f"{len(faltam_og)} jogos que o ogol não tem (o calendário dele para em "
                                f"{max(j['data'] for j in jogos if j['fonte'] == 'ogol' and j['data'])}): entram pela matriz da "
                                f"Wikipédia, {n_rs} com a data e a rodada das rodadas da RSSSF (pelo par e pelo placar)"
                                + (f"; {len(faltam_og) - n_rs} sem data" if len(faltam_og) > n_rs else "")
                                + f" (ex.: {faltam_og[0]['m']} {faltam_og[0]['gm']}-{faltam_og[0]['gv']} {faltam_og[0]['v']})")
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
                au = autores_rs(x["r"], t)
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["cm"], x["cv"]) and (j["gm"], j["gv"]) == (x["gm"], x["gv"])
                        and not j.get("especial")]
                if au and len(cand) == 1 and not cand[0].get("autores_rs"):
                    cand[0]["autores_rs"] = au

        if not era_ogol:
            casar_rsssf(t, etapas, jogos, pts, ocorr[t])   # rodada, data e o 3º placar
            testar_ogol(t, etapas, jogos, pts, ocorr[t])   # o placar do ogol, quando fecha melhor com as tabelas
            for j in jogos:   # e os autores dos gols, quando a conta fecha com o placar
                r_ = j.get("_rs")
                if r_ and (r_["gm"], r_["gv"]) == (j["gm"], j["gv"]) and not j.get("autores_rs") and not j.get("especial"):
                    j["autores_rs"] = autores_rs(r_, t)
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
            rot = f" (grupo {e['grupo']})" if e["grupo"] else ""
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
        fin_ = sorted((j for j in jogos if j["fase"] in ("Desempate", "Desempate da final") and j["gm"] is not None
                       and (j["gm"] != j["gv"] or j.get("pen_venc"))),
                      key=lambda j: j["data"] or "")
        if fin_ and t not in TRIANGULAR:
            u = fin_[-1]
            venc = u.get("pen_venc") or (u["m"] if u["gm"] > u["gv"] else u["v"])
            perd = u["v"] if venc == u["m"] else u["m"]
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
            numeros = calcular([j for j in todos if j["fase"] == "Primeira fase"], pts)
            for e in etapas:
                if e["fase"] in ULTIMA_FASE[t]:
                    for x in e["tb"]["ativos"]:
                        q = pub_wiki(x, pts)
                        numeros[x["clube"]] = q[:6] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], 0]
            ocorr[t].append(f"a classificação final traz os números das tabelas publicadas ({', '.join(ULTIMA_FASE[t]).lower()}), "
                            f"não a soma dos jogos")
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
        if t in ANULADOS_CLUBE and ANULADOS_CLUBE[t][0] not in ordem:   # (a matriz, antes do ogol: no fim, sem números)
            ordem.append(ANULADOS_CLUBE[t][0])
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
        if t in INTERROMPIDA:   # 1998/99: sem rebaixamento (o campeão foi declarado: CAMPEAO_DECLARADO)
            for c in sorted(rebaixados):
                ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu (temporada interrompida, sem "
                                f"rebaixamento): {NAO_REBAIXADOS.get((t, c), 'sem o motivo nas fontes')}")
            rebaixados = set()
        campeao = None if (t in INTERROMPIDA and t not in CAMPEAO_DECLARADO) or t in SEM_CAMPEAO else ordem[0]
        co_c = CO_CAMPEAO.get(t, (None, ""))[0]
        if t in SEM_CAMPEAO:
            ocorr[t].append(f"sem campeão: {SEM_CAMPEAO[t]}")
        if co_c:
            if co_c not in ordem[:2]:
                raise SystemExit(f"{t}: co-campeão {co_c} fora dos dois primeiros: {ordem[:3]}")
            ocorr[t].append(f"título dividido entre {ordem[0]} e {co_c} (D-07): {CO_CAMPEAO[t][1]}")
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
            if c == co_c:
                obs.insert(0, "co-campeão (título dividido; D-07)")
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
            if (t, j["m"], j["v"], j["data"]) in DATA_RSSSF_ERRADA:
                j["obs"] = "; ".join(x for x in (j["obs"], DATA_RSSSF_ERRADA[(t, j["m"], j["v"], j["data"])]) if x)
                ocorr[t].append(f"{j['m']} x {j['v']}: {DATA_RSSSF_ERRADA[(t, j['m'], j['v'], j['data'])]}")
                j["data"] = None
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
            if j.get("pen") and t not in PENALTIS:   # (o jogo de ouro de 2016/17: a nota já diz os pênaltis)
                pass
            elif j.get("pen"):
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
            "; ".join(f"resultados anulados, fora do pacote: {c} ({m})" for c, m in FORA_ANULADOS.get(t, [])),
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
            "formato": formato_liga(t, est, etapas) + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
            "campeao": clubes.exibicao(campeao) if campeao else None,
            "vice": clubes.exibicao(ordem[1]) if campeao and not co_c else None,
            "co_campeao": clubes.exibicao(co_c) if co_c else None,
            "fontes": (("Wikipédia + ogol + RSSSF" if t in ogol else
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
                                                  "sem campeão") + (f" e {clubes.exibicao(co_c)} (título dividido)" if co_c else "")
                                   + f"; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes,
                           (clubes.exibicao(campeao) + (f" e {clubes.exibicao(co_c)}" if co_c else "")) if campeao else
                           "— (sem campeão)",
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
    tab["paises"] = [{"codigo": "AND", "nome": "Andorra", "confederacao": "UEFA"}]
    tab["artilheiros"] = artilheiros(tab, wikis, ocorr)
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


# formato das temporadas em fases (o texto do liga_wiki_fases é o de outra liga)
# formato das temporadas em fases (o texto do liga_wiki_fases é o geral)
FORMATO_TEXTO: dict[str, str] = {
    "2000/01": ("fase regular em turno e returno, 8 clubes (14 jogos cada); depois, grupo do título (os 4 primeiros) e grupo "
                "de rebaixamento (os 4 últimos), em turno e returno, com pontos de bônus pela 1ª fase: um terço dos pontos, "
                "arredondado para cima, e mais 1 no grupo de rebaixamento (RSSSF, ando01.html: \"take 1/3 of their points "
                "(rounded upwards) as bonus points\"); a classificação traz os pontos dos grupos, com o bônus (os números "
                "somam as duas fases; a diferença fica em ajuste_pontos)"),
}
_TURNOS = {1: "turno único", 2: "turno e returno", 3: "três turnos", 4: "quatro turnos"}


def formato_liga(t: str, est: dict, etapas: list[dict]) -> str:
    """O formato da edição: o das temporadas com texto próprio (FORMATO_TEXTO) ou, pelos jogos das tabelas publicadas, o
    número de turnos da liga (Andorra jogou em dois, três e quatro turnos) e, nos anos do split, o da fase regular e o dos
    grupos do título e do rebaixamento (com os pontos da fase regular, quando a tabela deles é a acumulada)."""
    if t in FORMATO_TEXTO:
        return FORMATO_TEXTO[t]

    def turnos(e, menos=0):
        ativos = e["tb"]["ativos"]
        n = len(ativos)
        j_por = max((pub_wiki(x, pontos(t))[0] for x in ativos), default=0) - menos
        k = round(j_por / (n - 1)) if n > 1 else 0
        return n, j_por, _TURNOS.get(k, f"{k} turnos")
    if len(etapas) == 1:
        n, j_por, tt = turnos(etapas[0])
        return f"pontos corridos em {tt}, {n} clubes ({j_por} jogos cada)"
    reg = next((e for e in etapas if e["fase"] == "Fase regular"), etapas[0])
    n, j_por, tt = turnos(reg)
    partes = [f"fase regular em {tt}, {n} clubes ({j_por} jogos cada)"]
    gr = []
    for nome, rot in (("Grupo do título", "grupo do título"), ("Grupo de rebaixamento", "grupo de rebaixamento")):
        e = next((e for e in etapas if e["fase"] == nome), None)
        if e is None:
            continue
        n_g, j_g, tt_g = turnos(e, j_por if e.get("acumula") else 0)
        gr.append(f"{rot} ({n_g} clubes, {tt_g})")
    if gr:
        acum = all(e.get("acumula") for e in etapas if e["fase"].startswith("Grupo"))
        partes.append("depois, " + " e ".join(gr) + (", com os pontos da fase regular" if acum else ""))
    return "; ".join(partes)


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_hora = sum(1 for x in tab["partidas"] if x["hora"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    sem_data = Counter(x["temporada"] for x in tab["partidas"] if not x["data"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Andorrano — coleta de dados", "",
        "Gerado por `python coleta/and-1/importar.py`. Pacote em `data/coleta/and-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1994/95 a 2025/26: a lista inteira de campeões da RSSSF (andochamp.html), os 32 "
        "títulos da Primera Divisió (opção B e identidade 1, Guilherme, 23/12/2026). 1994/95 é o título amador de antes da "
        "liga da FAF, que a federação reconhece: só o campeão (FC Santa Coloma). 1995/96, a 1ª temporada da FAF: só a "
        "tabela final. Desde 1996/97, os jogos. Ficam de fora a barragem com a Segona Divisió (Partit de Promoció) e "
        "2026/27.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_hora} com hora, {com_rodada} com rodada), {gols} gols, nenhum "
        f"com o autor, {len(tab['clubes'])} clubes. Sem a ESPN e sem o football-data (não têm a liga andorrana): sem "
        "cartões.", "",
        "**Fontes:**",
        "- Wikipédia (en): a matriz de resultados de cada fase (a base dos jogos de 1996/97 a 2025/26) e as tabelas (ordem "
        "oficial, punições, notas); para os artilheiros, a ficha e a tabela \"Top scorers\" de cada artigo e a tabela \"Top "
        "scorers\" do artigo da liga (\"Primera Divisió\");",
        "- Artilheiros (ajuste de 25/12/2026): votam a Wikipédia em inglês, a RSSSF (a linha \"Topscorer\" de 1996/97, 1997/98 "
        "e 2003/04), a Wikipédia em espanhol (a ficha e a tabela \"Máximos goleadores\" de cada temporada e a coluna "
        "\"Goleador\" do artigo \"Primera División de Andorra\", em `data/coleta/and-1/wikipedia-es/`), as estatísticas de "
        "cada edição do ogol (desde 2016/17; antes ele não tem os autores dos gols) e a lista do transfermarkt (só desde "
        "2022/23: nas temporadas do split ela é só da fase regular). Duas fontes de sites diferentes que concordam valem "
        "contra uma (PE-T2; o artigo da temporada e o da liga na mesma Wikipédia contam como um site); com o mesmo jogador "
        "em dois números de dois sites cada, fica o do artigo da temporada em inglês; o clube é o que mais fontes dão, entre "
        "os da classificação (`artilheiros`, `coleta/and-1/artilheiros_fontes.py`);",
        "- RSSSF: a página de cada temporada (tablesa/ando96.html a ando09.html, ando2010.html a ando2026.html): as tabelas "
        "de cada fase e os jogos rodada a rodada (a rodada e a data, `casar_rsssf`: em 1996/97 a data da rodada quando a "
        "página a dá, em 1997/98 só as rodadas 12 a 22, desde 1998/99 todas; 2011/12 só com as tabelas cruzadas e 2025/26 "
        "só com a tabela, sem as rodadas); o 3º placar, quando a matriz não fecha com as tabelas; a lista de campeões "
        "(andochamp.html) e as tabelas de 1995/96 a 1998/99 (andohist.html). Páginas em cp1252 (as antigas) ou UTF-8;",
        "- ogol (zerozero, \"liga-andorra\"): desde 2008/09, a data, a hora (a do ogol, que vem no horário de "
        "Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e a rodada, pelo par e pelo "
        "placar (`casar_ogol`), e a conferência dos placares; em 2008/09 e 2009/10 o ogol só tem a 1ª fase, e as "
        "edições de 1995/96 a 2007/08 vêm vazias. Em 2017/18 o artigo da Wikipédia não tem as matrizes dos grupos finais: "
        "os 24 jogos deles vêm do ogol. Calendários em `data/cache/ogol-and-1/`.", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. A matriz é a base também nos anos do ogol (como no mda-1 desde 2022/23), porque o ogol não "
        "separa as fases (a 1ª fase em três turnos de 2016/17 a 2021/22; os grupos finais como \"POff\" e \"POut\", sem "
        "rodada). Placar diferente: fica o da RSSSF (`casar_rsssf`) ou o do ogol (`testar_ogol`) só quando fecha melhor com "
        "as tabelas. Mando invertido na matriz: fica o do ogol quando as rodadas da RSSSF o confirmam (2022/23, 2023/24); "
        "com a RSSSF ao contrário da matriz e sem o ogol (1996/97, 2001/02, 2003/04), fica o da matriz, com a rodada e a "
        "data da RSSSF. Jogo a mais na matriz (2025/26, as células repetidas): sai quando o ogol tem a fase inteira sem ele "
        "e as tabelas fecham sem ele. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar "
        "o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda; `NAO_REBAIXADOS`, com a fonte); até "
        "1998/99 não havia rebaixamento (a Segona Divisió é de 1999). Os resultados anulados (1999/00 CE Benito, 2025/26 "
        "Pas de la Casa) ficam fora do pacote, como na tabela oficial (`FORA_ANULADOS`), com a nota na edição. 2024/25 "
        "Penya Encarnada x Atlètic Club: derrota para os dois (`DERROTA_DOIS`), com os 3 gols contra de cada um, que as "
        "tabelas contam. 3 pontos por vitória em todas as edições.", "",
        "**Formatos:** 1995/96 a 1999/2000, pontos corridos em turno e returno (10, 12, 11, 12 e 7 clubes). De 2000/01 a "
        "2021/22, o split: a fase regular e depois o grupo do título (os 4 primeiros) e o de rebaixamento, em ida e volta "
        "(turno único em 2019/20), com os pontos da fase regular (em 2000/01, um terço deles como bônus, com as tabelas dos "
        "grupos só dos 6 jogos). 2022/23, quatro turnos com 8 clubes; desde 2023/24, três turnos (10 clubes; 9 em "
        "2025/26). O formato de cada edição diz o número de turnos e de clubes de cada fase.", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_and.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/and-1/wikipedia/"
        "_redirecionamentos.json`) e os links das tabelas de cada temporada. Os nomes de patrocínio dos anos 1990 e 2000 "
        "(Don Pernil e Pidasa Santa Coloma, Charlot e Don Denis Principat, Matecosa Sant Julià, Construccions Modernes e "
        "CM Inter, Encamp Dicoansa e Gran Valira, Pizzeria Venècia Ranger's, La Posa Lusitans) são os clubes que as "
        "tabelas da Wikipédia ligam, casados com a RSSSF pelos números. 1997/98, os nomes só de patrocínio da RSSSF "
        "(Joieries Aurum, Cava Benito, Magatzems Lima, Assegurances Doval, \"FC Andorra\"): a Wikipédia dá os clubes "
        "(Engolasters, Benito, Deportivo La Massana, Gimnàstic Valira, Veterans d'Andorra), com os mesmos números.",
        "- O Sporting Engordany (1995/96 a 1997/98) é o Sporting Club d'Escaldes (o artigo: \"Founded as Sporting Club "
        "d'Engordany in 1977 ... was renamed in 1998\"); a RSSSF anota o Sporting d'Escaldes de 1998/99 como \"formerly "
        "Spordany Juvenil\", mas os dois jogaram juntos em 1995/96 e 1996/97, e o Spordany Juvenil fica separado. O "
        "Francfurt Cerni e o FC Cerni são a UE Extremenya (redirecionamento; \"founded in 1998 as CE Cerni\").",
        "- O \"Veterans Andorra\" de 1996/97 e 1997/98, que a Wikipédia liga ao artigo FC Andorra (o clube da liga "
        "espanhola), fica com chave própria (Veterans d'Andorra): o artigo do FC Andorra não fala dele. A confirmar.",
        "- O FC Santa Coloma e o UE Santa Coloma ficam com a sigla na chave (sem ela, os dois seriam \"Santa Coloma\"). "
        "Links vermelhos (sem artigo), com a chave pelo título do link: Aldosa (o Montanbaldosa de 1995/96), Benito, "
        "Engolasters, Gimnàstic Valira, Les Bons, Deportivo La Massana, Spordany Juvenil; sem link: Construccions Emprim.",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`, com a faixa de "
        "temporadas dos nomes curtos que mudam de clube: o \"Engordany\" é o Sporting até 1997/98); os nomes curtos das "
        "rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **1994/95:** só o campeão; nenhuma fonte tem a tabela nem os jogos. **1995/96:** só a tabela final (RSSSF e "
        "Wikipédia).",
        "- **Datas:** " + ", ".join(f"{t}, {n} jogos sem data" for t, n in sorted(sem_data.items())) + " (em 1996/97, a "
        "RSSSF não dá a data de algumas rodadas; em 1997/98, ela só tem as rodadas 12 a 22). A hora só vem do ogol, desde "
        "2008/09 (em 2008/09 e 2009/10, só na 1ª fase).",
        f"- **Intervalo de datas (D-228, Guilherme, 25/12/2026):** {N_D228['sob intervalo']} jogos com só o intervalo de "
        f"datas na RSSSF (a rodada 5 de 1996/97, \"Round 5 [Dec 17-20]\"): {N_D228['sem data']} sem data, com \"data entre "
        f"17 e 20/12 (a página dá só o intervalo)\" na observação, {N_D228['data exata de outra fonte']} com a data exata "
        f"de outra fonte ({N_D228['fora do intervalo']} fora do intervalo); não há outra fonte de datas em 1996/97. Os "
        "outros intervalos das páginas da RSSSF (\"[Nov 21-22]\" em ando00.html, \"[Mar 30 and Apr 6]\" em ando2011.html) "
        "são da copa e da 2ª divisão.",
        f"- **Duas datas possíveis (PE-61, Guilherme, 26/12/2026):** {N_PE61['sob duas datas']} jogos com duas datas "
        "possíveis da rodada na RSSSF (uma das duas, não um intervalo: " + "; ".join(
            f"a rodada {r} de {t}, \"[{txt}]\"" for (t, r), txt in sorted(RODADAS_OU.items())) + f"): "
        f"{N_PE61['sem data']} sem data, com \"" + "\", \"".join(sorted({texto_opcoes(_opcoes_rs(txt, t)) for (t, _), txt
                                                                        in RODADAS_OU.items()})) + "\" na observação, "
        f"{N_PE61['data exata de outra fonte']} com a data exata de outra fonte ({N_PE61['fora das duas']} em outro dia); "
        "não há outra fonte de datas em 1996/97. O outro \"or\" das páginas da RSSSF (\"First Legs [Mar 9 or 12]\" em "
        "ando00.html) é das quartas de final da copa.",
        "- **Hora de manhã (conferida em 25/12/2026):** os 3 jogos antes das 11:00 são UE Santa Coloma x FC Santa Coloma "
        "(25/10/2009, 10:30), Inter Club d'Escaldes x Penya Encarnada (16/05/2025, 10:30) e Rànger's x Carroi (12/10/2025, "
        "10:00); nenhum é de 2023/24. O calendário do transfermarkt (gesamtspielplan AND1, na hora da Europa Central) dá "
        "as mesmas horas nos dois de 2024/25 e 2025/26; o de 2009/10 fica com a hora do ogol, sem outra fonte (o "
        "transfermarkt só tem a liga desde 2014/15). Ficam como estão.",
        "- **Autores dos gols:** a RSSSF não os traz na liga, a ESPN não tem a liga e o ogol só tem fichas parciais: nenhum "
        "gol com o autor. Sem cartões.",
        "- **Artilheiros:** sem nenhuma fonte em " + ", ".join(t for t in TEMPORADAS if t not in {a["temporada"] for a in
        tab["artilheiros"]}) + " (a RSSSF só tem a linha \"Topscorer\" em 1996/97, 1997/98 e 2003/04, as Wikipédias "
        "deixam essas temporadas em branco, o ogol não tem os autores dos gols antes de 2016/17 e o transfermarkt não tem "
        "a liga antes de 2014/15).",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
