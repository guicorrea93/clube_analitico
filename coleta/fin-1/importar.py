"""Monta o pacote do campeonato finlandês (fin-1), 1908 a 2026, e o relatório docs/coleta/fin-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/fin-1/edicoes.py. A era de copa (1908 a 1929, 1940 e
1942) pela Wikipédia em finlandês (todas as rodadas, com as datas), conferida com as semifinais e as finais da RSSSF
(finhist.html): montar_copa. 1945 a 1947: a liga interna da SPL (Wikipédia em finlandês: tabela e matriz) e a fase final
SPL x TUL (1945: a copa inteira; 1946: a final em três jogos; 1947: o quadrangular e o jogo extra): montar_fase_final.
A liga desde 1930: pelo calendário do ogol (data, hora, rodada) quando ele tem os jogos (1991, 1992, 2000, 2001 e desde
2003), conferido com a matriz de resultados da Wikipédia (en) e com o football-data (desde 2012); nos outros anos, a
matriz, com a rodada, a data e o 3º placar das páginas de temporada da RSSSF (1998, 1999 e 2002: casar_rsssf); de 1930 a
1997, a matriz sem datas. As trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do
isr-1). Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (finhist.html até 2019; as páginas de temporada
de 2020 a 2025), casadas pelo nome e pelos números. Os desempates entre clubes da 1ª divisão (título, posição) da
finhist.html entram na fase "Desempate"; o mata-mata do título de 1984, 1985 e 1990, pela finhist.html e pelos
{{OneLegResult}}/{{TwoLegResult}} da Wikipédia. Campeões: RSSSF (finchamp.html). Artilheiros: o voto da RSSSF
(fintops.html), da Wikipédia (en e fi), do ogol e do transfermarkt (ajustes de 25/12/2026; `artilheiros`). Autores dos
gols: as rodadas da RSSSF (de 1999 a 2006) e as fichas das finais da Wikipédia em finlandês. Sem a ESPN (a liga "fin.1"
não tem jogos).

Uso: python coleta/fin-1/importar.py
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
import clubes_fin as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_fin  # noqa: E402
import wiki_fi  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import (COPA, DADOS, FASE_FINAL, GRUPOS, INTERROMPIDA, LIGA, OGOL_COM_JOGOS, RAIZ, TEMPORADAS,  # noqa: E402
                     WIKI_FI, ano_fim, ano_inicio, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402


PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "fin-1.md"
# nome de exibição -> chave do cadastro (PE-T3, decisão do Guilherme, 24/12/2026: o pacote mostra o nome curto, "HJK",
# e a chave fica "Helsingin Jalkapalloklubi"; ver EXIBICAO em clubes_fin.py): para o que o importador lê de volta do pacote
CHAVE_DE_EXIBICAO = {clubes.exibicao(k): k for k in clubes.CLUBES}
SLUG = "fin-1"
LOCAL = fuso.fuso(SLUG)   # fuso dos jogos (coleta/comum-europa/fuso.py; PE-T1)
MEIA_NOITE_EUROPA = (ZoneInfo("Europe/Paris"), ZoneInfo("Europe/Lisbon"), LOCAL,   # (hora_ogol)
                     ZoneInfo(fuso.FUSO_FONTE["ogol"]))
MEIA_NOITE_OGOL: dict[str, list[str]] = defaultdict(list)   # jogos com a hora que o ogol põe quando não a tem
HORA_PE57: dict[str, list[str]] = defaultdict(list)   # jogos cuja hora não é a do ogol (PE-57: a do football-data)
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2027"   # a temporada depois da última do escopo (o ogol ainda não tem: os rebaixados de 2026 pela marca)
FINAL_GRUPOS: set = set()
METADE: set = set()
# o play-off pela vaga europeia depois da liga (desde 2019): fora do campeonato
PLAYOFF_EUROPA: set = {str(a) for a in range(2019, 2027)}
DESEMPATE_OGOL: dict[tuple, str] = {}
ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Eliminatória": 1, "Grupo do título": 4,
               "Grupo intermediário": 5, "Grupo de rebaixamento": 6, "Desempate": 7, "Play-off · Quartas de final": 8,
               "Play-off · Semifinal": 9, "Play-off · Disputa do 3º lugar": 10, "Play-off · Final": 11,
               "Semifinal": 8, "Disputa do 3º lugar": 9, "Final": 10, "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {
    "8538008": ("2022-08-21", 0, 3, "o jogo foi dado 0-3 ao Inter Turku (RSSSF, fin2022.html, 19ª rodada: \"awarded 0-3; "
                                    "originally 1-0; Oulu did not field sufficiently many 'Finnish raised' players\"), como "
                                    "contam as tabelas da Wikipédia e da RSSSF; o ogol e o football-data dão o 1-0 de campo"),
}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {}
CORRIGE_MANDO: dict[str, tuple] = {}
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
FASES_OGOL = {"1R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
ARTILHEIRO_CLUBE: dict[str, str] = {}
# nome de jogador com erro de digitação na RSSSF: o nome certo
JOGADOR_NOME: dict[str, str] = {}
CAMPEAO_RSSSF: dict[str, str] = {}
DECIDIDOS: dict[tuple, tuple] = {}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1991", "Oulun Työväen Palloilijat"): ("ficou na 1ª divisão pela barragem e se fundiu com o OLS no FC Oulu antes de "
                                            "1992 (RSSSF, finhist.html: \"OTP Oulu stayed in Premier Division\" e \"# "
                                            "merger of OTP Oulu and OLS Oulu\")"),
    ("1998", "PK-35"): ("o PK-35 virou o Jokerit antes de 1999 (RSSSF, fin99.html: \"PK-35 Helsinki changed name to Jokerit "
                        "Helsinki before this season\"; finhist.html: \"a new club founded on the divisional place of PK-35 "
                        "Helsinki\"); a Wikipédia tem artigos separados para os dois"),
    ("2001", "Atlantis"): ("o Atlantis virou o AC Allianssi antes de 2002 (RSSSF, fin02.html: \"Atlantis were renamed "
                           "Allianssi\"; finhist.html: \"a new club founded on the divisional place of Atlantis "
                           "Helsinki\"); a Wikipédia tem artigos separados para os dois"),
    ("2003", "Jokerit"): ("desistiu da 1ª divisão antes de 2004, e a vaga ficou com o KooTeePee (RSSSF, finhist.html: "
                          "\"Jokerit Helsinki withdrew; their divisional place was inherited by KooTeePee Kotka\")"),
    ("2005", "Allianssi"): ("não recebeu a licença para 2006 e desistiu (RSSSF, finhist.html: \"Allianssi Vantaa did not get "
                            "a licence to the Premier Division and withdrew\")"),
    ("2010", "Tampere United"): ("banido de todas as competições nacionais em 2011 por causa da ligação com uma empresa de "
                                 "apostas ilegais (RSSSF, finhist.html: \"TamU Tampere were banned from all domestic "
                                 "competitions\")"),
    ("2010", "AC Oulu"): ("não recebeu a licença para 2011 e jogou a 2ª divisão (RSSSF, finhist.html: \"AC Oulu did not get "
                          "a licence to the Premier Division and played in Division One instead\")"),
    # (item 1 do parecer de 26/12/2026, D-18: fora da zona de queda e sem a licença não é queda)
    ("2014", "Myllykosken Pallo −47"): ("8º, fora da zona de queda (a RSSSF, fin2014.html, risca a linha depois do 11º): ficou sem a licença "
                       "para 2015 por problemas financeiros (RSSSF: \"MyPa-47 and Honka were refused licenses for 2015 for "
                       "financial reasons\")"),
    ("2014", "Honka"): ("11º, fora da zona de queda (a RSSSF, fin2014.html, risca a linha depois do 11º): ficou sem a "
                        "licença para 2015 por problemas financeiros (RSSSF: \"MyPa-47 and Honka were refused licenses for "
                        "2015 for financial reasons\")"),
    ("2023", "Honka"): ("5º, no grupo do título: ficou sem a licença da 1ª divisão para 2024 e foi para a 4ª divisão (RSSSF, "
                        "fin2023.html: \"Honka were denied a first level license for the 2024 season ... they therefore "
                        "were relegated to the fourth level\"; Wikipédia, 2024 Veikkausliiga: \"Honka were demoted due to "
                        "bankruptcy\"); a vaga ficou com o Gnistan"),
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
REBAIXADOS_PELA_MARCA: set = set()
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {}
EXPLICACOES: dict[str, list[str]] = {}
# observação da edição: o que a tabela publicada não diz (temporada abandonada, desempate, cancelamento)
NOTA_EDICAO: dict[str, str] = {
    "1939": ("abandonado pela guerra (14 rodadas previstas) e a tabela declarada final, com os clubes com 11 a 13 jogos "
             "(RSSSF, finhist.html: \"The league was abandoned due to World War II ... The above table was declared final\")"),
    "1941": ("a liga de 1940/41 (o título de 1941, na lista da RSSSF), abandonada pela guerra e com a tabela declarada final "
             "(RSSSF, finhist.html); o Sudet mandou os jogos em Helsinque"),
    "1944": ("a liga de 1943/44 (o título de 1944), em turno único, com o desempate VIFK 5-1 TPS; o MKV Turku e o TPV Tampere, "
             "do TUL, desistiram antes da última rodada e todos os jogos deles foram anulados (fora do pacote: a RSSSF só dá "
             "a campanha deles, e a matriz da Wikipédia não os tem)"),
    "1948": ("temporada de transição de outono: os 8 clubes da SPL e 8 do TUL em turno único, com o desempate VPS 3-0 TPS "
             "(RSSSF, finhist.html); a liga interna da SPL de 1947/48, terminada na primavera, fica fora (decisão do "
             "Guilherme, 23/12/2026)"),
    "2006": ("13 clubes: o Allianssi não recebeu a licença e desistiu (RSSSF, finhist.html)"),
    "2020": ("a fase final (o grupo do título e o de rebaixamento) foi cancelada em 28/10/2020 pela covid-19, e a tabela "
             "depois das 22 rodadas valeu como a final (Wikipédia: \"it was decided to cancel the championship and "
             "relegation round ... the regular season standings after 22 rounds would be considered final\"; RSSSF, "
             "fin2020.html: \"cancelled on Oct 29 due to Covid-19 pandemic\"); a liga não foi interrompida: todos os "
             "jogos da fase regular foram disputados"),
}
# temporada interrompida (INTERROMPIDA, em edicoes.py): o que houve, para o formato da edição
INTERROMPIDA_TEXTO: dict[str, str] = {}
INTERROMPIDA_RODADA: dict[str, int] = {}
INTERROMPIDA_COM_QUEDA: set = set()
CAMPEAO_DECLARADO: dict[str, str] = {}
DERROTA_DOIS: dict[str, list[tuple]] = {}
MATRIZ_DOIS: dict[tuple, str] = {}
IGNORA_OGOL: dict[str, str] = {}
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição
EPOCAS: dict[str, list[tuple[str, str, str]]] = {}

COMPETICAO = {
    "slug": "fin-1", "nome": "Campeonato Finlandês", "nome_curto": "Finlandês", "tipo": "liga", "nivel": 1,
    "pais": "FIN", "pais_nome": "Finlândia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Finlandês", "menu_painel": "Finlândia · 1ª divisão",
    "do_painel": "do Campeonato Finlandês", "o_painel": "o Campeonato Finlandês",
    "observacao": "O campeonato da Finlândia desde 1908: em copa (Mestaruuskilpailu) até 1929 e em 1940 e 1942; a "
                  "Mestaruussarja desde 1930 (de 1945 a 1947, com a fase final entre os clubes da SPL e do TUL), a "
                  "Futisliiga em 1990 e 1991 e a Veikkausliiga desde 1992. 1914 e 1943 não foram disputados.",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
SEM_JOGOS: set = set()


SEM_PONTO_0A0: set = set()


def pontos(t: str) -> tuple:
    if t in SEM_PONTO_0A0:
        return (2, 1, 0, 30)
    return TRES if ano_inicio(t) >= 1991 else DOIS   # 3 pontos por vitória desde 1991 (winpoints=2 até 1990)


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


def hora_ogol(t: str, o: dict, m: str, v: str) -> str | None:
    """A hora do ogol, que vem no horário de Brasília, na hora local (PE-T1, coleta/comum-europa/fuso.py). Quando não tem
    a hora, o ogol põe a meia-noite da Europa (a da Europa Central, a de Lisboa ou a do país), vista de Brasília (na hora
    local, 23:00, 00:00, 01:00 ou 02:00), ou a meia-noite de Brasília. Essa hora, e a que passa da meia-noite na hora
    local, fica sem hora (como no rus-1); a lista vai às ocorrências da temporada."""
    h, d = o.get("hora"), o.get("data")
    if not (h and d):
        return None
    inst = datetime.fromisoformat(f"{d}T{h[:5]}").replace(tzinfo=ZoneInfo(fuso.FUSO_FONTE["ogol"]))
    if fuso.mudou_dia(d, h, "ogol", SLUG) or any(inst.astimezone(z).strftime("%H:%M") == "00:00" for z in MEIA_NOITE_EUROPA):
        MEIA_NOITE_OGOL[t].append(f"{m} x {v} ({d}, {h} no ogol)")
        return None
    return fuso.hora_local(d, h, "ogol", SLUG)


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"fin1_{t}.json").read_text(encoding="utf-8")):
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
        res.append({"data": o["data"], "hora": hora_ogol(t, o, m, v), "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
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
    """FIN.csv (desde 2012; ano civil): data, placar e os nomes curtos ("HJK", "Mariehamn", "Rovaniemi"). Traz também a
    barragem com a 2ª divisão (fica sem par na conferência)."""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "FIN.csv"
    if not arq.exists():
        return res
    with open(arq, encoding="utf-8-sig") as f:
        for x in csv.DictReader(f):
            if not x.get("HG"):
                continue
            t = x["Season"][:4]
            d, mth, y = x["Date"].split("/")
            data = f"{y if len(y) == 4 else '20' + y}-{mth}-{d}"
            res[t].append({"data": data, "hora": x.get("Time") or None, "m": clubes.esd(x["Home"], t),
                           "v": clubes.esd(x["Away"], t), "nm": x["Home"], "nv": x["Away"],
                           "gm": int(x["HG"]), "gv": int(x["AG"])})
    return res


def carregar_espn() -> dict[str, list[dict]]:
    res = {}
    for arq in sorted((DADOS / "espn").glob("fin1_*.json")):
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


def _texto_html(raw: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", raw)).replace("\r", "").replace("\x96", "-")


def sem_pontos(s: str) -> str:
    """"C.F.R. Cluj" -> "CFR Cluj", "F.C.S.B." -> "FCSB" (as siglas da RSSSF com pontos)."""
    return re.sub(r"\b((?:[A-Z]\.){2,})", lambda m: m.group(1).replace(".", ""), s).strip()


def campeoes_rsssf() -> dict[str, str]:
    """finchamp.html: "1908  Unitas Helsinki" ... "2026  Inter Turku" (as linhas "- not played -" ficam fora); para na nota
    dos campeões internos da SPL ("Before 1945")."""
    t = texto_rsssf(DADOS / "rsssf" / "finchamp.html")
    t = t.split("Before 1945")[0]
    res = {}
    for m in re.finditer(r"^(\d{4})\s+(\S.*?)\s*$", t, re.M):
        if "not played" not in m.group(2):
            res[m.group(1)] = m.group(2).strip()
    return res


def campeoes_spl() -> dict[str, str]:
    """finchamp.html: os campeões internos da SPL de 1945 a 1948 ("1945  TPS Turku"), depois da nota "From 1945 to 1948"."""
    t = texto_rsssf(DADOS / "rsssf" / "finchamp.html")
    i = t.find("The SPL champions during those years were")
    res = {}
    for m in re.finditer(r"^(\d{4})\s+(\S.*?)\s*$", t[i:i + 400] if i >= 0 else "", re.M):
        res[m.group(1)] = m.group(2).strip()
    return res


def texto_rsssf(arq: Path) -> str:
    return rsssf_fin.texto(arq)


HIST: dict[str, list] = {}


def hist() -> dict[str, list]:
    """As seções da finhist.html (a era de copa e as tabelas de 1930 a 2019), lidas uma vez."""
    if not HIST:
        HIST.update(rsssf_fin.hist(DADOS / "rsssf" / "finhist.html"))
    return HIST


URL_HIST = "https://www.rsssf.org/tablesf/finhist.html"


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF (rsssf_nome em edicoes.py): a página da temporada (1993 a 2025), que traz depois a
    barragem, a copa e as divisões de baixo."""
    n = rsssf_nome(t)
    arq = DADOS / "rsssf" / f"{n}.html" if n else None
    if not arq or not arq.exists():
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
    """W.O. das rodadas da RSSSF ("IBV  awd  Valur  [awarded 3-0, originally 0-1]"): (mandante, visitante, nota)."""
    return [(nome_rs(r["a"], t), nome_rs(r["b"], t), r["nota"]) for r in rodadas_rsssf(t) if r.get("awd")]


RODADAS_RS: dict[str, list[dict]] = {}


def rodadas_rsssf(t: str) -> list[dict]:
    """Os jogos da liga, rodada a rodada, na página da temporada da RSSSF (rsssf_fin.jogos): só a liga (e, desde 2022, os
    grupos finais, rodadas 23 a 27); os desempates depois da tabela ficam em desempates_rsssf."""
    if t not in RODADAS_RS:
        pg = pagina_rsssf(t)
        res = []
        for j in (rsssf_fin.jogos(pg[0], ano_inicio(t)) if pg else []):
            res.append({"secao": "" if j["secao"] == "liga" else j["secao"], "rodada": j["rodada"], "data": j["data"],
                        "intervalo": j.get("intervalo"), "a": j["m"], "b": j["v"], "gm": j["gm"],
                        "gv": j["gv"], "nota": j["nota"], "awd": j["awd"], "gols_txt": j["gols_txt"],
                        "autores": j.get("autores")})
        RODADAS_RS[t] = res
    return RODADAS_RS[t]


def dias_intervalo(iv: tuple[str, str]) -> str:
    """"2 e 4/05"; se atravessa o mês, "30/05 e 01/06" (como o cze-1)."""
    a, b = date.fromisoformat(iv[0]), date.fromisoformat(iv[1])
    if (a.year, a.month) == (b.year, b.month):
        return f"{a.day} e {b.day}/{b.month:02d}"
    return f"{a:%d/%m} e {b:%d/%m}"


def texto_intervalo(iv: tuple[str, str], data: str | None = None, fonte: str = "") -> str:
    """D-228: "data entre 2 e 4/05 (a página dá só o intervalo)"; com a data exata de outra fonte que cai fora do
    intervalo, "a RSSSF dá só o intervalo (entre ...); a data do <fonte>, que fica, cai fora dele" (como o cze-1)."""
    if data and not iv[0] <= data <= iv[1]:
        return f"a RSSSF dá só o intervalo (entre {dias_intervalo(iv)}); a data do {fonte}, que fica, cai fora dele"
    return "" if data else f"data entre {dias_intervalo(iv)} (a página dá só o intervalo)"


def autores_rs(r: dict) -> tuple | None:
    """Os autores dos gols de um jogo da RSSSF (quando a conta fecha com o placar)."""
    if r.get("autores"):
        return r["autores"]
    return rsssf_fin.autores(r["gols_txt"], r["gm"], r["gv"]) if r.get("gols_txt") else None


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
        if r.get("intervalo"):   # (D-228: sem data, com o intervalo na observação; com a data de outra fonte, ela fica)
            j["obs"] = "; ".join(x for x in (j["obs"], texto_intervalo(r["intervalo"], j["data"], "ogol")) if x)
            j["intervalo"] = r["intervalo"]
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
    # o jogo que a RSSSF dá na outra casa do par (a RSSSF repete o mandante do par; a matriz dá os dois jogos, um em cada
    # casa): o mesmo placar com os clubes trocados, num jogo da matriz que sobrou. Fica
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
    iv_ = [j for e in etapas for j in e["jogos"] if j.get("intervalo")]
    if iv_:   # (D-228)
        ocorr.append(f"D-228: {len(iv_)} jogos com só o intervalo de dias na RSSSF ficam sem data, com \"data entre ... (a "
                     f"página dá só o intervalo)\" ({sum(1 for j in iv_ if j['data'])} com a data de outra fonte)")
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
    """As tabelas da temporada na RSSSF: até 2019, as da finhist.html (Heikki Pietarinen; as fases preliminares e os grupos
    finais, sem os grupos de acesso e rebaixamento com a 2ª divisão); de 2020 a 2025, as da página da temporada (a fase
    regular e os dois grupos finais)."""
    if ano_inicio(t) <= 2019:
        return [[dict(x) for x in s["linhas"]] for s in hist().get(t, []) if s["linhas"] and not s["fora"]]
    pg = pagina_rsssf(t)
    return rsssf_fin.tabelas(pg[0]) if pg else []


def url_tabela_rsssf(t: str) -> str:
    return URL_HIST if ano_inicio(t) <= 2019 else (rsssf_url(t) or URL_HIST)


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
    return bool(re.search(r"(?i)first division|birinci|promotion|qualification|relegation play-?offs?\b",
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
FASES_WIKI = [("preliminary", ("Fase regular", None)), ("regular season", ("Fase regular", None)),
              ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None)),
              ("first stage", ("Fase regular", None)), ("first round", ("Fase regular", None))]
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
MATRIZ_COM_DATAS_OGOL: set = set(GRUPOS)
LEVA_SO_DO_GRUPO: set = set()
ULTIMA_FASE: dict[str, tuple] = {}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {}


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    tbs = [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
           and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
           and not re.search(r"(?i)^(?!.*group).*final standings", " / ".join(tb["caminho"] or []))]
    if len(tbs) > 1:   # (o grupo com clubes que não estão na fase preliminar é o de acesso e rebaixamento: 1993, 2002)
        base = {x["clube"] for x in max(tbs, key=lambda tb: len(tb["ativos"]))["ativos"]}
        tbs = [tb for tb in tbs if {x["clube"] for x in tb["ativos"]} <= base]
    return tbs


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
                           r"fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive|show)|would not travel|refused|give up|gave up|went off the field|determined to be the winner|"
                           r"left the pitch|withdr")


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


def secoes_liga(t: str) -> list[dict]:
    """As seções da finhist.html da temporada que são da 1ª divisão (sem as barragens com a 2ª divisão)."""
    return [s for s in hist().get(t, []) if not s["fora"]]


def desempates(t: str, W: dict, cs: set, tb: list[dict], pts, ocorr: list[str]) -> list[dict]:
    """Os desempates depois da tabela entre clubes da 1ª divisão, da finhist.html ("Championship replay: HIFK Helsinki -
    TPS Turku  4-1", "Replay for 6th place: ...", "Replay for 4th place: ... 3-3 aet., 6-5 pen."): sem data e sem o mando
    (a ordem é a da RSSSF). Os com a 2ª divisão (as seções "Promotion/Relegation") ficam fora do escopo."""
    pos = {x["clube"]: x for x in tb}
    res = []
    for sec in secoes_liga(t):
        for r in sec["replays"]:
            m_, v_ = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
            if len(m_) != 1 or len(v_) != 1:
                raise SystemExit(f"{t}: desempate da RSSSF sem os clubes na tabela: {r['a']} x {r['b']} ({sorted(m_)}, "
                                 f"{sorted(v_)})")
            m, v = m_.pop(), v_.pop()
            pa, pb = pos.get(m), pos.get(v)
            pts_a = pub_wiki(pa, pts)[6] if pa else None
            pts_b = pub_wiki(pb, pts)[6] if pb else None
            if r["lugar"]:
                motivo = f"desempate pelo {r['lugar']}º lugar (RSSSF: \"Replay for {r['lugar']}th place\")"
            elif r["tipo"].lower().startswith("relegation"):
                motivo = "desempate pelo rebaixamento: o perdedor caiu (RSSSF: \"Relegation replay\")"
            else:
                motivo = "desempate pelo título (RSSSF: \"Championship replay\")"
            obs = [motivo, f"empatados com {pts_a} pontos" if pts_a is not None and pts_a == pts_b else "",
                   "mando não informado (a ordem é a da RSSSF)",
                   "prorrogação" if r["aet"] else "",
                   f"{r['pen'][0]}-{r['pen'][1]} nos pênaltis" if r["pen"] else ""]
            j = _jogo(m, v, r["gm"], r["gv"], "Desempate", None, "RSSSF (finhist)", "; ".join(x for x in obs if x))
            if r["pen"]:
                j["pen"] = r["pen"]
            res.append(j)
    if res:
        ocorr.append(f"{len(res)} jogo(s) de desempate depois da tabela (fase \"Desempate\", fora dos números da liga; "
                     f"RSSSF, finhist.html): " + "; ".join(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}" for j in res))
    return res


PLAYOFF = {"1984", "1985", "1990"}
# temporadas em que a Wikipédia não tem as tabelas dos grupos finais: as da RSSSF no lugar delas
GRUPOS_RSSSF = {"2019"}


# o grupo de acesso e rebaixamento com a 2ª divisão (fora do pacote) depois da fase preliminar: temporada -> quantos clubes
# da 1ª divisão foram para ele
GRUPO_ACESSO = {"1979": 4, "1980": 4, "1981": 4, "1982": 4, "1983": 4, "1993": 4, "2002": 4}


def turnos(e: dict) -> str:
    """Turno único, turno e returno ou turno triplo, pelo número de jogos da fase e de clubes da tabela."""
    n = len(e["tb"]["ativos"])
    k = round(len([j for j in e["jogos"] if j["gm"] is not None or j.get("especial")]) / (n * (n - 1) / 2)) if n > 1 else 0
    return {1: "turno único", 2: "turno e returno", 3: "turno triplo"}.get(k, f"{k} turnos")


def formato_grupos(t: str, etapas: list[dict]) -> str:
    """O formato das temporadas com a fase preliminar e os grupos finais, pelo número de jogos de cada fase: turno único,
    turno e returno ou turno triplo; com os pontos levados quando a tabela do grupo soma os da fase preliminar."""
    turno = turnos
    e0 = etapas[0]
    partes = [f"fase preliminar com {len(e0['tb']['ativos'])} clubes ({turno(e0)})"]
    for e in etapas[1:]:
        nome = {"Grupo do título": "o grupo do título", "Grupo de rebaixamento": "o grupo de rebaixamento"}.get(e["fase"],
                                                                                                         e["fase"].lower())
        partes.append(f"{nome} ({len(e['tb']['ativos'])} clubes, {turno(e)}"
                      + (", com os pontos da fase preliminar)" if e.get("acumula") else ")"))
    txt = partes[0] + "; depois, " + " e ".join(partes[1:])
    if t in GRUPO_ACESSO:
        txt += (f"; os {GRUPO_ACESSO[t]} últimos da fase preliminar foram para o grupo de acesso e rebaixamento com clubes da "
                f"2ª divisão (fora do pacote, como barragem)")
    return txt


def tabela_rs_como_wiki(t: str, sec: dict, cs: set) -> dict:
    """A tabela de uma seção da finhist.html no formato das da Wikipédia (os pontos dos grupos finais de 2019 são os
    acumulados com a fase regular, como os jogos: 22 + 5)."""
    times = []
    for x in sec["linhas"]:
        c_ = nome_rs_curto(x["nome"], cs, t)
        if len(c_) != 1:
            raise SystemExit(f"{t}: clube da tabela da RSSSF sem cadastro: {x['nome']}")
        c = c_.pop()
        aj = x["pontos"] - (3 * x["vitorias"] + x["empates"])
        times.append({"codigo": c, "nome": x["nome"], "nome_wiki": x["nome"], "clube": c, "vitorias": x["vitorias"],
                      "empates": x["empates"], "derrotas": x["derrotas"], "gols_pro": x["gols_pro"],
                      "gols_contra": x["gols_contra"], "ajuste": aj or None, "posicao": x["posicao"], "status": None,
                      "resultado": None, "nota": None, "hth": None, "bonus": 0, "pk": None, "ativo": True})
    return {"times": times, "ativos": times, "params": {}, "caminho": [sec["sufixo"]], "inicio": 0, "da_rsssf": True}
FASE_PLAYOFF_RS = {"Quartas de final": "Play-off · Quartas de final", "Semifinal": "Play-off · Semifinal",
                   "Disputa do 3º lugar": "Play-off · Disputa do 3º lugar", "Final": "Play-off · Final"}


def playoffs(t: str, cs: set, ocorr: list[str]) -> tuple[list[dict], list[str]]:
    """O mata-mata do título de 1984, 1985 (semifinais, 3º lugar e final em ida e volta, gol fora) e 1990 (melhor de 3, com
    os pênaltis logo depois do empate e sem prorrogação): os jogos da finhist.html (sem data), na ordem e com o mando da
    RSSSF; conferidos com os {{TwoLegResult}} da Wikipédia (só a soma). A ordem: o campeão e o vice (a final), o 3º e o 4º
    (a disputa do 3º lugar), os eliminados nas quartas (1990), depois a fase preliminar."""
    sec = next(s for s in secoes_liga(t) if "Playoff" in s["titulo"])
    jogos = []
    for x in sec["mata"]:
        m_, v_ = nome_rs_curto(x["a"], cs, t), nome_rs_curto(x["b"], cs, t)
        if len(m_) != 1 or len(v_) != 1:
            raise SystemExit(f"{t}: jogo do play-off sem os clubes: {x['a']} x {x['b']}")
        m, v = m_.pop(), v_.pop()
        for k, (gm, gv) in enumerate(x["placares"]):
            obs = ["mata-mata do título (RSSSF, finhist.html)"]
            if x["aet"]:
                obs.append("prorrogação")
            j = _jogo(m, v, gm, gv, FASE_PLAYOFF_RS[x["fase"]], None, "RSSSF (finhist)", "; ".join(obs))
            if x["pen"]:
                j["pen"] = x["pen"]
                j["pen_venc"] = m if x["pen"][0] > x["pen"][1] else v
            jogos.append(j)
    # o vencedor de cada série: ida e volta pela soma (e o gol fora); 1990, quem ganhou dois jogos (empate: os pênaltis)
    def series(fase):
        por = defaultdict(list)
        for j in jogos:
            if j["fase"] == fase:
                por[frozenset((j["m"], j["v"]))].append(j)
        res = []
        for par, js in por.items():
            a, b = sorted(par)
            if t == "1990":
                vit = Counter()
                for j in js:
                    if j["gm"] != j["gv"]:
                        vit[j["m"] if j["gm"] > j["gv"] else j["v"]] += 1
                    elif j.get("pen_venc"):
                        vit[j["pen_venc"]] += 1
                venc = max((a, b), key=lambda c: vit[c])
            else:
                gols = Counter()
                fora = Counter()
                for j in js:
                    gols[j["m"]] += j["gm"]
                    gols[j["v"]] += j["gv"]
                    fora[j["v"]] += j["gv"]
                if gols[a] != gols[b]:
                    venc = a if gols[a] > gols[b] else b
                elif fora[a] != fora[b]:
                    venc = a if fora[a] > fora[b] else b
                else:
                    pen = [j for j in js if j.get("pen_venc")]
                    venc = pen[-1]["pen_venc"] if pen else None
                if venc is None:
                    raise SystemExit(f"{t}: série do play-off sem vencedor: {a} x {b}")
            res.append((venc, b if venc == a else a))
        return res
    fin = series("Play-off · Final")
    terc = series("Play-off · Disputa do 3º lugar")
    qf = series("Play-off · Quartas de final")
    topo = [fin[0][0], fin[0][1]] + ([terc[0][0], terc[0][1]] if terc else [])
    sf = series("Play-off · Semifinal")
    for venc, perd in sf:   # (sem disputa do 3º lugar: os eliminados nas semifinais)
        if perd not in topo:
            topo.append(perd)
    eliminados_qf = [perd for _, perd in qf]
    ocorr.append(f"mata-mata do título (RSSSF, finhist.html): {len(jogos)} jogos; campeão {fin[0][0]}, vice {fin[0][1]}"
                 + (f", 3º {terc[0][0]}" if terc else ""))
    return jogos, topo + [c for c in eliminados_qf if c not in topo]


# ------------------------------------------------------------------ era de copa e fases finais (Wikipédia em finlandês)
IL: dict[str, list] = {}
RED: dict[str, str] = {}


def interlinks() -> None:
    if not IL:
        IL.update(json.loads((DADOS / "wikifi" / "_interlinks.json").read_text(encoding="utf-8")))
        RED.update(json.loads((DADOS / "wikipedia" / "_redirecionamentos.json").read_text(encoding="utf-8")))


def clube_fi(alvo: str | None, nome: str, t: str, nomes_ano: dict[str, str]) -> str | None:
    """O clube de um link da Wikipédia em finlandês: o artigo em inglês pelo interlink (e o redirecionamento dele), ou o
    artigo em finlandês, ou o link vermelho; sem link, o nome entre os clubes do mesmo artigo (nomes_ano) ou o cadastro."""
    interlinks()
    if alvo:
        a = alvo.strip().replace("_", " ")
        a = a[0].upper() + a[1:]
        fi_t, en = IL.get(a, ["", ""])
        if fi_t == "Suomen Lyseoiden Urheilijat":   # (a federação dos clubes escolares: o clube pelo nome mostrado)
            return clubes.esd(nome, t)
        en2 = RED.get(en, en) if en else ""
        for x in (en2, fi_t, a):
            c = clubes.link(x, nome, t) if x else None
            if c:
                return c
        return None
    n = clubes._normal(nome)
    if n in nomes_ano:
        return nomes_ano[n]
    cand = {c for k, c in nomes_ano.items() if re.search(rf"(^| ){re.escape(n)}( |$)", k)} if n else set()
    if not cand and n:   # ("J.I.F. Mackabé, Turku": o nome do link com a cidade)
        cand = {c for k, c in nomes_ano.items() if len(k) >= 4 and re.search(rf"(^| ){re.escape(k)}( |$)", n)}
    if len(cand) == 1:
        return cand.pop()
    return COPA_NOMES.get((t, nome)) or clubes.esd(nome, t)


# nome sem link na chave da copa que o artigo não resolve sozinho: (ano, nome) -> chave
COPA_NOMES: dict[tuple, str] = {
    # 1916 e 1918: "WBJS" (Wiipurin Bandy- & Jalkapalloseura) é o Sudet (o link das tabelas do mesmo artigo)
    ("1916", "WBJS"): "Sudet",
    ("1916", "Veikot"): "Helsingin Veikot",
    ("1917", "Kisa"): "Helsingin Kisa",
    ("1917", "Pallo-Veikot"): "Helsingin Pallo-Veikot",
    ("1917", "Lappeenrannan LS"): "Lappeenrannan Urheilu-Miehet",
    ("1917", "AIK"): "Turun AIK",
    ("1945", "T. Yritys"): "Tampereen Yritys",
    # 1945: "Visa" sem link e sem a cidade (o adversário do Porvoon Veikot na 1ª rodada): fica com o nome do artigo
    ("1945", "Visa"): "Visa",
}
FASE_FI = [(r"(?i)^(alkuer|alkukierr|aloituskierr|karsintakierr|1\.\s*kierros|ensimm)", "Rodada preliminar"),
           (r"(?i)^neljännesvälier", "Oitavas de final"), (r"(?i)^puolivälier", "Quartas de final"),
           (r"(?i)^välier", "Semifinal"), (r"(?i)^(loppuottelu|uusinta mestaruudesta|finaali)", "Final")]
ORDEM_COPA = ["Qualificação", "Qualificação · 2ª rodada", "Rodada preliminar", "1ª rodada", "2ª rodada",
              "Oitavas de final", "Quartas de final", "Semifinal", "Final"]


def fase_copa(s: str) -> str | None:
    return next((f for p, f in FASE_FI if re.search(p, s.strip())), None)


# jogo da copa anulado e jogado de novo (o jogo fica sem placar, n/p, com o de campo na observação): (ano, mandante,
# visitante, data) -> motivo e fonte
COPA_ANULADOS: dict[tuple, str] = {
    ("1909", "HIFK", "Helsingin Jalkapalloklubi", "1909-09-26"):
        "a semifinal de 26/09 (2-1 em campo) foi declarada \"riidan alaiseksi\" e mandada jogar de novo pela federação "
        "(Wikipédia em finlandês: \"ottelu julistettiin riidan alaiseksi ja palloliiton harkinnan jälkeen määrättiin "
        "uusittavaksi\"); o jogo que valeu foi o de 10/10",
}
# jogo de W.O. que o artigo conta só no texto: ano -> [(fase, mandante, visitante, vencedor, motivo e fonte)]
COPA_EXTRAS: dict[str, list[tuple]] = {
    "1942": [("Semifinal", "Sudet", "Helsingin Palloseura", "Sudet",
              "W.O.: o HPS não conseguiu levar o time a Viipuri por causa dos jogos militares (Wikipédia em finlandês: \"HPS "
              "ei saanut sotilasotteluiden vuoksi joukkuetta Viipuriin\"; RSSSF, finhist.html: \"walk-over\")")],
    "1945": [("Qualificação", "Toukolan Teräs", "Käpylän Kunto", "Toukolan Teräs",
              "a única qualificação do lado do TUL, 5-1 (Wikipédia em finlandês, no texto: \"Toukolan Teräs - Käpylän "
              "Kunto 5-1\"); sem data")],
}


def calcular_copa(jogos: list[dict]) -> dict[str, list[int]]:
    t = defaultdict(lambda: [0] * 7)
    for j in jogos:
        if j["gm"] is None or j["especial"]:
            continue
        for c, gp, gc in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
            x = t[c]
            x[0] += 1; x[4] += gp; x[5] += gc
            x[1 if gp > gc else 2 if gp == gc else 3] += 1
            x[6] += 2 if gp > gc else 1 if gp == gc else 0
    return t


def jogos_copa(t: str, arquivos: list[Path], ocorr: list[str], nomes: dict, so_secao=None) -> list[dict]:
    """Os jogos da copa do ano pelos artigos em finlandês: as tabelas e as fichas de cada fase e as chaves (o jogo da chave
    que já está numa tabela fica fora; a data da chave completa a da tabela). 1945: a qualificação da SPL e a 1ª e a 2ª
    rodada (na coluna da direita da tabela)."""
    brutos, chaves_, r2 = [], [], []
    for arq in arquivos:
        txt = arq.read_text(encoding="utf-8")
        brutos += [dict(x, arq=arq.stem) for x in wiki_fi.copa(txt, int(t))]
        chaves_ += [dict(x, arq=arq.stem) for x in wiki_fi.chaves(txt, int(t))]
        r2 += wiki_fi.rodada2(txt, int(t))
    # os nomes do ano (os mostrados e os alvos dos links) -> o clube, para os nomes sem link das chaves
    nomes_ano: dict[str, str] = {}
    for x in brutos + chaves_:
        for lado in ("a", "b"):
            if x[lado]:
                c = clube_fi(x[lado], x["n" + lado], t, {})
                if c:
                    nomes_ano.setdefault(clubes._normal(x["n" + lado]), c)
                    nomes_ano.setdefault(clubes._normal(x[lado]), c)
                    nomes_ano.setdefault(clubes._normal(c), c)
    jogos = []

    def novo(x, fase, fonte):
        m = clube_fi(x["a"], x["na"], t, nomes_ano)
        v = clube_fi(x["b"], x["nb"], t, nomes_ano)
        if m is None or v is None:
            raise SystemExit(f"{t}: clube da copa sem cadastro: {x['a']} / {x['na']} x {x['b']} / {x['nb']}")
        for c, n in ((m, x["na"]), (v, x["nb"])):
            nomes[c][f"wikipedia-fi:{n}"].add(t)
        j = {"m": m, "v": v, "nm": x["na"], "nv": x["nb"], "gm": x["gm"], "gv": x["gv"], "fase": fase, "grupo": None,
             "rodada": None, "data": x["data"], "hora": None, "fonte": fonte, "fonte_id": None, "especial": None,
             "pen": x.get("pen"), "campo": None, "obs": None, "extra": False, "aet": x.get("aet"),
             "estadio": x.get("estadio"), "publico": x.get("publico"), "arbitro": x.get("arbitro"), "gols": x.get("gols"),
             "negrito": x.get("negrito"), "nota": x.get("nota"), "wo": x.get("wo"), "tab": x.get("tab"),
             "linha": x.get("linha"), "texto": x.get("texto")}
        return j
    for x in brutos:
        fase = fase_copa(x["fase_fi"])
        if t == "1945":
            sub = next((r["subtitulo"] for r in r2 if r["tab"] == x.get("tab")), "")
            fase = ("Qualificação" if "karsinta" in sub.lower() else "1ª rodada") if x.get("tab") else fase
        if so_secao and not re.search(so_secao, x["fase_fi"]):
            continue
        if fase is None:
            raise SystemExit(f"{t}: fase da copa sem tradução: {x['fase_fi']!r}")
        jogos.append(novo(x, fase, "Wikipédia (fi)"))
    # 1945: a 2ª rodada de cada par de linhas (a qualificação e a 1ª rodada), entre os vencedores delas
    for r in r2:
        linhas = [j for j in jogos if j.get("tab") == r["tab"] and j.get("linha") in (r["linha"], r["linha"] + 1)]
        venc = []
        for j in sorted(linhas, key=lambda j: j["linha"]):
            if j["gm"] is None or j["gm"] == j["gv"]:
                venc.append(j["m"] if j["negrito"] == "a" else j["v"])
            else:
                venc.append(j["m"] if j["gm"] > j["gv"] else j["v"])
        if len(venc) != 2:
            raise SystemExit(f"{t}: 2ª rodada sem as duas linhas: {r}")
        fase = "Qualificação · 2ª rodada" if "karsinta" in r["subtitulo"].lower() else "2ª rodada"
        jogos.append({"m": venc[0], "v": venc[1], "nm": r["nomes"][0], "nv": r["nomes"][1], "gm": r["gm"], "gv": r["gv"],
                      "fase": fase, "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (fi)",
                      "fonte_id": None, "especial": None, "pen": None, "campo": None,
                      "obs": "entre os vencedores das duas linhas de cima (Wikipédia em finlandês; a ordem é a do artigo)",
                      "extra": False, "aet": False, "estadio": None, "publico": None, "arbitro": None, "gols": None,
                      "negrito": r["negrito"], "nota": None, "wo": False})
    # as chaves: o jogo que já está numa tabela (o mesmo par, com o mesmo placar) fica fora; a data dela completa a da tabela
    usados = set()
    for x in chaves_:
        fase = fase_copa(x["fase_fi"])
        j = novo(x, fase, "Wikipédia (fi, chave)")
        igual = None
        for k in jogos:
            if id(k) in usados or frozenset((k["m"], k["v"])) != frozenset((j["m"], j["v"])):
                continue
            pk = (k["gm"], k["gv"]) if k["m"] == j["m"] else (k["gv"], k["gm"])
            if pk == (j["gm"], j["gv"]) or (k["wo"] and j["wo"]):
                igual = k
                break
        if igual:
            usados.add(id(igual))
            if not igual["data"] and j["data"]:
                igual["data"] = j["data"]
            continue
        jogos.append(j)
    for fase, m, v, venc, motivo in COPA_EXTRAS.get(t, []):
        if any({j["m"], j["v"]} == {m, v} and j["fase"] == fase for j in jogos):
            continue
        gm, gv = (5, 1) if t == "1945" else (None, None)
        jogos.append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase, "grupo": None, "rodada": None,
                      "data": None, "hora": None, "fonte": "Wikipédia (fi, texto)" + (" + RSSSF" if t == "1942" else ""),
                      "fonte_id": None, "especial": None, "pen": None, "campo": None, "obs": motivo, "extra": False,
                      "aet": False, "estadio": None, "publico": None, "arbitro": None, "gols": None,
                      "negrito": "a" if venc == m else "b", "nota": None, "wo": gm is None})
        nomes[m][f"wikipedia-fi:{m}"].add(t)
        nomes[v][f"wikipedia-fi:{v}"].add(t)
    # W.O. ("luovutus"; "–" e "peruttu" com o vencedor em negrito), anulados, jogos de desempate e prorrogação
    for j in jogos:
        anul = COPA_ANULADOS.get((t, j["m"], j["v"], j["data"]))
        if anul:
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {anul}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
            ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): jogo anulado e jogado de novo; fica sem placar (n/p): {anul}")
            continue
        if j["gm"] is None:
            if j["negrito"] in ("a", "b"):
                venc = j["m"] if j["negrito"] == "a" else j["v"]
                j["especial"], j["vencedor"] = "wo", venc
                txt_ = (j.get("texto") or "").strip()
                j["obs"] = "; ".join(x for x in (j["obs"], f"vitória de {clubes.exibicao(venc)} sem jogo (W.O.; "
                                                 f"no artigo: "
                                                 f"\"{txt_ or 'luovutus'}\")") if x)
            else:
                j["especial"] = "n/p"
                j["obs"] = "; ".join(x for x in (j["obs"], f"não disputado (no artigo: \"{j.get('texto') or '—'}\")") if x)
        if j.get("aet"):
            j["obs"] = "; ".join(x for x in (j["obs"], "prorrogação") if x)
        if j.get("nota"):
            j["obs"] = "; ".join(x for x in (j["obs"], f"nota do artigo: {j['nota']}") if x)
    vistos: dict = {}
    for j in sorted(jogos, key=lambda j: (ORDEM_COPA.index(j["fase"]), j["data"] or "9999")):
        k = (j["fase"], frozenset((j["m"], j["v"])))
        if j["especial"] == "n/p":
            continue
        if k in vistos and vistos[k]["gm"] is not None and vistos[k]["gm"] == vistos[k]["gv"]:
            j["extra"] = True
            j["obs"] = "; ".join(x for x in ("jogo de desempate (o anterior empatou)", j["obs"]) if x)
        vistos[k] = j
    return jogos


def ordem_copa(t: str, jogos: list[dict], campeao: str) -> tuple[list[str], dict, str]:
    """A classificação do mata-mata (como no swe-1): o campeão, o vice, depois a fase alcançada e a campanha."""
    finais = sorted((j for j in jogos if j["fase"] == "Final" and j["especial"] != "n/p"), key=lambda j: j["data"] or "")
    ult = finais[-1]
    vice = next(c for c in (ult["m"], ult["v"]) if c != campeao)
    calc = calcular_copa(jogos)
    prof = defaultdict(int)
    for j in jogos:
        for c in (j["m"], j["v"]):
            prof[c] = max(prof[c], ORDEM_COPA.index(j["fase"]))
    ordem = sorted(prof, key=lambda c: (c != campeao, c != vice, -prof[c], -calc[c][6], -(calc[c][4] - calc[c][5]),
                                        -calc[c][4], clubes.exibicao(c)))
    return ordem, calc, vice


def conferir_rsssf_copa(t: str, jogos: list[dict], ocorr: list[str], cs: set) -> tuple[int, int]:
    """As semifinais e a final da finhist.html contra os jogos lidos: o mesmo par e os mesmos placares (com o jogo extra)."""
    ok = dif = 0
    for sec in hist().get(t, []):
        if not sec["titulo"].startswith("Finnish Championship") and not (t == "1945" and "Final Rounds" in sec["titulo"]):
            continue
        for x in sec["mata"]:
            m_, v_ = nome_rs_curto(x["a"], cs, t), nome_rs_curto(x["b"], cs, t)
            if len(m_) != 1 or len(v_) != 1:
                ocorr.append(f"RSSSF: {x['a']} x {x['b']} ({x['fase'].lower()}) sem os clubes da copa")
                dif += 1
                continue
            m, v = m_.pop(), v_.pop()
            nossos = sorted((j for j in jogos if frozenset((j["m"], j["v"])) == frozenset((m, v)) and j["fase"] == x["fase"]),
                            key=lambda j: (j["data"] or "9999", j["extra"]))
            pl = [(j["gm"], j["gv"]) if j["m"] == m else (j["gv"], j["gm"]) for j in nossos if j["especial"] != "n/p"]
            if x["wo"]:
                igual = any(j["especial"] == "wo" for j in nossos)
            else:
                igual = pl == x["placares"]
            if igual:
                ok += 1
            else:
                dif += 1
                ocorr.append(f"RSSSF diferente — {x['fase'].lower()} {m} x {v}: RSSSF "
                             f"{'W.O.' if x['wo'] else ', '.join(f'{a}-{b}' for a, b in x['placares'])}, Wikipédia (fi) "
                             f"{', '.join(f'{a}-{b}' for a, b in pl) or '—'} (fica a Wikipédia em finlandês, que cita os "
                             f"jornais da época)")
    return ok, dif


def gravar_copa(t: str, jogos: list[dict], ordem: list[str], calc: dict, campeao: str, vice: str, tab: dict,
                ocorr: list[str], conf: tuple[int, int], camp_rs: dict, formato: str, obs_ed: str | None,
                nome_fase_extra: dict | None = None) -> tuple:
    for pos, c in enumerate(ordem, 1):
        x = calc[c]
        prof = max((j["fase"] for j in jogos if c in (j["m"], j["v"])), key=ORDEM_COPA.index)
        tab["classificacao_final"].append({
            "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": x[0], "vitorias": x[1], "empates": x[2],
            "derrotas": x[3], "gols_pro": x[4], "gols_contra": x[5], "pontos": x[6], "ajuste_pontos": 0,
            "situacao": "campeao" if c == campeao else None,
            "fonte": "Wikipédia (fi) e RSSSF (copa: o campeão em 1º, o vice em 2º, depois a fase alcançada e a campanha; D-02)",
            "observacao": f"parou em: {prof}" if c not in (campeao, vice) else None})
    fases_ed = list(dict.fromkeys(j["fase"] for j in sorted(jogos, key=lambda j: ORDEM_COPA.index(j["fase"]))))
    for k, f in enumerate(fases_ed, 1):
        tab["fases"].append({"temporada": t, "ordem": k, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                             "formato_serie": "jogo_unico", "criterio": "jogo único; empate, prorrogação e novo jogo"})
    jogos.sort(key=lambda j: (ORDEM_COPA.index(j["fase"]), j["data"] or "9999", j["extra"], j["m"]))
    gols_ano = autor_ano = 0
    for i, j in enumerate(jogos, 1):
        pid = f"{t}-{i:04d}"
        tab["partidas"].append({
            "id": pid, "temporada": t, "fase": j["fase"], "grupo": None, "rodada": None, "data": j["data"], "hora": None,
            "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
            "gols_mandante": j["gm"], "gols_visitante": j["gv"],
            "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
            "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
            "resultado_especial": j["especial"], "estadio": j.get("estadio"), "cidade": None, "publico": j.get("publico"),
            "fonte": j["fonte"], "fonte_id": None, "gols_texto": None, "observacao": j["obs"] or None,
            "arbitro": j.get("arbitro"), "_derrota_dois": False})
        if j["gm"] is not None:
            gols_ano += j["gm"] + j["gv"]
            g = j.get("gols") or ([], [])
            if (len(g[0]), len(g[1])) == (j["gm"], j["gv"]) and j["gm"] + j["gv"] and \
                    all(n or tp == "contra" for lado in g for n, _, _, tp in lado):
                for c, lista in zip((j["m"], j["v"]), g):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia (fi)"})
                autor_ano += j["gm"] + j["gv"]
            elif g[0] or g[1]:
                ocorr.append(f"autores da Wikipédia em finlandês que não fecham com o placar (ou com autor desconhecido): "
                             f"{j['m']} {j['gm']}-{j['gv']} {j['v']}")
    tab["edicoes"].append({
        "temporada": t, "ano_inicio": int(t), "ano_fim": int(t), "nome_oficial": nome_oficial(t),
        "num_clubes": len(ordem), "pontos_vitoria": 2, "pontos_empate": None, "pontos_derrota": None,
        "formato": formato, "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(vice),
        "co_campeao": None, "fontes": "Wikipédia (fi) + RSSSF", "observacao": obs_ed, "oficial": None})
    tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": None, "tabelas_conferidas": 0,
                               "tabelas_divergentes": 0, "gols": gols_ano, "gols_com_autor": autor_ano,
                               "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {camp_rs.get(t, '—')}; "
                                             f"semifinais e final da RSSSF: {conf[0]} iguais, {conf[1]} diferentes"})
    print(f"{t}: copa, {len(jogos)} jogos, {len(ordem)} clubes, campeão {campeao}", flush=True)
    return (t, len(ordem), len(jogos), gols_ano, autor_ano, 0, 0, clubes.exibicao(campeao), "")


def arquivos_fi(t: str) -> list[Path]:
    return [DADOS / "wikifi" / f"{x}.wiki" for x in WIKI_FI.get(t, []) if (DADOS / "wikifi" / f"{x}.wiki").exists()]


def montar_copa(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict) -> list[tuple]:
    """A era de copa (1908 a 1929, sem 1914) e as copas de 1940 e 1942: todas as rodadas pela Wikipédia em finlandês,
    conferidas com as semifinais e a final da RSSSF (finhist.html). O campeão é o da lista da RSSSF (finchamp.html)."""
    linhas = []
    for t in [x for x in COPA]:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        jogos = jogos_copa(t, arquivos_fi(t), ocorr[t], nomes)
        campeao = clubes.esd(camp_rs[t], t)
        if campeao is None:
            raise SystemExit(f"{t}: campeão da RSSSF sem cadastro: {camp_rs[t]}")
        finais = sorted((j for j in jogos if j["fase"] == "Final" and j["especial"] != "n/p"), key=lambda j: j["data"] or "")
        ult = finais[-1]
        venc = ult.get("vencedor") or (ult["m"] if ult["gm"] > ult["gv"] else ult["v"] if ult["gm"] < ult["gv"] else None)
        if venc != campeao:
            ocorr[t].append(f"campeão da lista da RSSSF ({campeao}) diferente do vencedor da final lida ({venc})")
        ordem, calc, vice = ordem_copa(t, jogos, campeao)
        conf = conferir_rsssf_copa(t, jogos, ocorr[t], set(ordem))
        ocorr[t].insert(0, f"{len(jogos)} jogos pela Wikipédia em finlandês ({sum(1 for j in jogos if j['data'])} com data); "
                           f"as semifinais e a final da RSSSF (finhist.html): {conf[0]} iguais e {conf[1]} diferentes")
        formato = ("copa em mata-mata (jogo único; empate, prorrogação e novo jogo), com as rodadas regionais antes das "
                   "quartas de final")
        if t in ("1940", "1942"):
            formato = ("copa em mata-mata (jogo único) no lugar da liga, que não pôde ser disputada por causa da guerra "
                       "(RSSSF: \"The league could not be played in %s; a cup competition instead\")" % t)
        linhas.append(gravar_copa(t, jogos, ordem, calc, campeao, vice, tab, ocorr[t], conf, camp_rs, formato,
                                  OBS_EDICAO.get(t)))
    return linhas


OBS_EDICAO: dict[str, str] = {}


# ------------------------------------------------------------------ 1945 a 1947: a liga interna da SPL e a fase final
FASES_FF = ["Liga interna da SPL", "Desempate da SPL", "Final da SPL"] + ORDEM_COPA + ["Fase final", "Desempate da final"]


def liga_fi(t: str, txt: str, k: int, fase: str, grupo: str | None, nomes: dict) -> dict:
    """A k-ª tabela e a k-ª matriz de um artigo em finlandês (a liga interna da SPL; a fase final de 1947): os jogos da
    matriz (sem data), com o clube pelo link."""
    tb = wiki_fi.tabelas(txt)[k]
    mzs = wiki_fi.matrizes(txt)
    mz = mzs[k] if len(mzs) > k else None
    linhas = []
    for x in tb:
        c = clube_fi(x["alvo"], x["nome"], t, {})
        if c is None:
            raise SystemExit(f"{t}: clube da tabela da Wikipédia (fi) sem cadastro: {x['alvo']} / {x['nome']}")
        nomes[c][f"wikipedia-fi:{x['nome']}"].add(t)
        linhas.append(dict(x, clube=c))
    jogos = []
    if mz:
        cs = [clube_fi(a, n, t, {}) for a, n in mz["clubes"]]
        for i, kk, gm, gv in mz["jogos"]:
            jogos.append(_jogo(cs[i], cs[kk], gm, gv, fase, None, "Wikipédia (fi, matriz)", None, grupo=grupo))
    return {"fase": fase, "grupo": grupo, "linhas": linhas, "jogos": jogos}


def partida_fi(t: str, x: dict, fase: str, nomes: dict) -> dict:
    m = clube_fi(x["a"], x["na"], t, {})
    v = clube_fi(x["b"], x["nb"], t, {})
    if m is None or v is None:
        raise SystemExit(f"{t}: clube da ficha (fi) sem cadastro: {x['a']} x {x['b']}")
    nomes[m][f"wikipedia-fi:{x['na']}"].add(t)
    nomes[v][f"wikipedia-fi:{x['nb']}"].add(t)
    j = _jogo(m, v, x["gm"], x["gv"], fase, x["data"], "Wikipédia (fi, ficha)", "prorrogação" if x.get("aet") else None)
    j.update(estadio=x.get("estadio"), publico=x.get("publico"), arbitro=x.get("arbitro"), gols=x.get("gols"),
             extra=False, especial=None)
    return j


def conferir_ff(t: str, etapa: dict, sec_rs: dict | None, tab: dict, ocorr: list[str]) -> tuple[int, int]:
    """A tabela da Wikipédia (fi) e a da RSSSF (a seção da finhist.html) contra os jogos da matriz."""
    calc = calcular(etapa["jogos"], DOIS)
    ok = dv = 0
    fontes = [("Wikipédia (fi)", f"https://fi.wikipedia.org/wiki/{etapa['arq'].replace(' ', '_')}", etapa["linhas"],
               lambda x: [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"],
                          2 * x["vitorias"] + x["empates"]])]
    if sec_rs:
        f_ = []
        rs = casar_tabela.casar(sec_rs["linhas"], etapa["linhas"], lambda n: {clubes.esd(n, t)} - {None},
                                lambda x: pub_rs(x)[1:6], lambda y: [y["vitorias"], y["empates"], y["derrotas"],
                                                                      y["gols_pro"], y["gols_contra"]], f_)
        if rs:
            fontes.append(("RSSSF", URL_HIST, rs, pub_rs))
        else:
            ocorr.append(f"tabela da RSSSF ({sec_rs['titulo']}) sem casar com a da Wikipédia (fi): {f_}")
    for fonte, url, linhas, f_pub in fontes:
        erro = []
        for x in linhas:
            pub = f_pub(x)
            c = calc.get(x["clube"])
            meu = (c[:6] + [c[6]]) if c else None
            if pub != meu:
                erro.append((x["clube"], pub, meu))
            tab["tabelas_publicadas"].append({
                "temporada": t, "fase": etapa["fase"], "grupo": etapa["grupo"], "posicao": x["posicao"],
                "nome_fonte": x["nome"], "clube": clubes.exibicao(x["clube"]), "jogos": pub[0], "vitorias": pub[1],
                "empates": pub[2], "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5], "pontos": pub[6],
                "fonte": url})
        if erro:
            dv += 1
            for c, pub, meu in erro[:8]:
                ocorr.append(f"tabela ({etapa['fase']}{' · ' + etapa['grupo'] if etapa['grupo'] else ''}) da {fonte} x "
                             f"jogos — {c} tabela {pub} jogos {meu}")
        else:
            ok += 1
    return ok, dv


def montar_fase_final(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict) -> list[tuple]:
    """1945 a 1947 (decisão do Guilherme, 23/12/2026): a liga interna da SPL do ano como 1ª fase e a fase final SPL x TUL
    que deu o título. 1945: os dois grupos da SPL na primavera, a final da SPL e a copa SPL x TUL (todas as rodadas); 1946:
    a liga da SPL de 1945/46 e a final VIFK x TPV (dois jogos e o extra); 1947: a liga da SPL de 1946/47 (com o desempate
    VIFK x HIFK), o quadrangular final e o desempate HIFK x TuTo. O campeão finlandês é o da fase final; o campeão interno
    da SPL fica na observação da edição."""
    spl = campeoes_spl()
    linhas_rel = []
    for t in FASE_FINAL:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        arqs = arquivos_fi(t)
        etapas, jogos_liga, finais, topo, obs_pub = [], [], [], [], {}
        secs = hist().get(t, [])
        conf = (0, 0)
        txt = arqs[0].read_text(encoding="utf-8")
        if t == "1945":
            for k, g in enumerate(("A", "B")):
                e = liga_fi(t, txt, k, "Liga interna da SPL", g, nomes)
                e["arq"] = arqs[0].stem
                etapas.append(e)
            for x in wiki_fi.partidas(txt, 1945):
                if x["fase_fi"] == "Loppuottelu":
                    finais.append(partida_fi(t, x, "Final da SPL", nomes))
            copa_js = jogos_copa(t, arqs[1:], ocorr[t], nomes)
            campeao = clubes.esd(camp_rs[t], t)
            ordem, calc_c, vice = ordem_copa(t, copa_js, campeao)
            conf = conferir_rsssf_copa(t, copa_js, ocorr[t], set(ordem))
            ocorr[t].insert(0, f"a copa SPL x TUL: {len(copa_js)} jogos pela Wikipédia em finlandês (a qualificação da SPL, a "
                               f"do TUL, a 1ª e a 2ª rodada e a chave das oitavas à final, sem datas); as semifinais e a "
                               f"final da RSSSF: {conf[0]} iguais e {conf[1]} diferentes; a liga interna da SPL (dois "
                               f"grupos e a final TPS 2-1 VIFK) pela Wikipédia em finlandês, sem datas fora a final")
            fase_decisiva = copa_js
        else:
            e = liga_fi(t, txt, 0, "Liga interna da SPL", None, nomes)
            e["arq"] = arqs[0].stem
            etapas.append(e)
            for x in wiki_fi.partidas(txt, int(t)):
                if re.match(r"(?i)uusinta", x["fase_fi"]):
                    finais.append(partida_fi(t, x, "Desempate da SPL", nomes))
            ff = [x for x in wiki_fi.partidas(txt, int(t)) if re.match(r"(?i)suomen mestaruus", x["fase_fi"])]
            if t == "1946":
                fase_decisiva = [partida_fi(t, x, "Final" if k < 2 else "Desempate da final", nomes)
                                 for k, x in enumerate(ff)]
                fase_decisiva[2]["obs"] = ("jogo extra em campo neutro (Helsinque): depois dos dois jogos os pontos "
                                           "estavam 2-2 (Wikipédia em finlandês: \"Kahden ottelun jälkeen pisteet olivat "
                                           "tasan 2–2\"; RSSSF: \"Replay\")")
                campeao, vice = "Vasa IFK", "Tampereen Pallo-Veikot"
                topo = [campeao, vice]
            else:
                e2 = liga_fi(t, txt, 1, "Fase final", None, nomes)
                e2["arq"] = arqs[0].stem
                fase_decisiva = [partida_fi(t, x, "Fase final" if k < 6 else "Desempate da final", nomes)
                                 for k, x in enumerate(ff)]
                e2["jogos"] = [j for j in fase_decisiva if j["fase"] == "Fase final"]
                fase_decisiva[6]["obs"] = ("jogo extra pelo título: HIFK e TuTo terminaram o quadrangular com 4 pontos "
                                           "(RSSSF: \"Championship replay\")")
                etapas.append(e2)
                campeao, vice = "HIFK", "Turun Toverit"
                topo = [x["clube"] for x in e2["linhas"]]
            jogos_liga = etapas[0]["jogos"]
        # conferência das tabelas (a da Wikipédia em finlandês e a da RSSSF)
        ok = dv = 0
        for e in etapas:
            sec = None
            for s in secs:
                if not s["linhas"]:
                    continue
                if e["fase"] == "Liga interna da SPL" and s["titulo"].startswith("SPL Internal") and \
                        (e["grupo"] is None or s["titulo"].endswith(f"Group {e['grupo']}")):
                    sec = s
                if e["fase"] == "Fase final" and "Final Tournament" in s["titulo"]:
                    sec = s
            o_, d_ = conferir_ff(t, e, sec, tab, ocorr[t])
            ok += o_
            dv += d_
        if t == "1945":
            jogos_pac = [j for e in etapas for j in e["jogos"]] + finais + copa_js
            ordem_ = list(ordem) + [c for e in etapas for c in (x["clube"] for x in e["linhas"]) if c not in ordem]
            numeros = {c: calc_c[c] for c in ordem}
            formato = ("1ª fase: a liga interna da SPL na primavera, em dois grupos de 6 (turno único), e a final da SPL "
                       "entre os vencedores dos grupos (TPS 2-1 VIFK, prorrogação); o título: a copa entre 32 clubes da SPL "
                       "e 32 do TUL (com a qualificação da SPL), em mata-mata de jogo único")
            fonte_ordem = ("Wikipédia (fi) e RSSSF (a copa decide: o campeão em 1º, o vice em 2º, depois a fase alcançada "
                           "e a campanha nela; D-02 e D-74 A)")
        else:
            ja = {id(k) for e in etapas for k in e["jogos"]}
            jogos_pac = [j for e in etapas for j in e["jogos"]] + finais + [j for j in fase_decisiva if id(j) not in ja]
            calc_liga = calcular(jogos_liga, DOIS)
            calc_ff = calcular([j for j in fase_decisiva if j["fase"] in ("Final", "Fase final")], DOIS)
            ordem_ = topo + [x["clube"] for x in etapas[0]["linhas"] if x["clube"] not in topo]
            numeros = {c: (calc_ff[c] if c in topo else calc_liga[c]) for c in ordem_}
            # a matriz que não fecha com as duas tabelas publicadas, que concordam entre si: os números publicados
            sec_l = next((s_ for s_ in secs if s_["titulo"].startswith("SPL Internal") and s_["linhas"]), None)
            rs_l = casar_tabela.casar(sec_l["linhas"], etapas[0]["linhas"], lambda n: {clubes.esd(n, t)} - {None},
                                      lambda x: pub_rs(x)[1:6], lambda y: [y["vitorias"], y["empates"], y["derrotas"],
                                                                            y["gols_pro"], y["gols_contra"]], [])                 if sec_l else None
            pub_rs_l = {x["clube"]: pub_rs(x)[:6] for x in rs_l or []}
            for x in etapas[0]["linhas"]:
                c = x["clube"]
                pub = [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"]]
                if c in topo or pub_rs_l.get(c) != pub or calc_liga[c][:6] == pub:
                    continue
                q = calc_liga[c]
                obs_pub[c] = (f"números da tabela publicada (a da Wikipédia em finlandês e a da RSSSF concordam); os jogos "
                              f"da matriz somam {q[0]} jogos, {q[1]}-{q[2]}-{q[3]} e {q[4]}-{q[5]} gols")
                numeros[c] = pub + [2 * pub[1] + pub[2], 0]
                ocorr[t].append(f"{c}: a matriz da Wikipédia (fi) não fecha com as duas tabelas publicadas, que concordam: "
                                f"a classificação fica com os números publicados")
            formato = ("1ª fase: a liga interna da SPL de 1945/46 (8 clubes, turno e returno); o título: a final entre o "
                       "campeão da SPL e o do TUL em dois jogos, pelos pontos, e o jogo extra em campo neutro"
                       if t == "1946" else
                       "1ª fase: a liga interna da SPL de 1946/47 (8 clubes, turno e returno) e o desempate VIFK x HIFK "
                       "pelo 1º lugar; o título: o quadrangular final (os dois primeiros da SPL e do TUL, turno único) e o "
                       "jogo extra HIFK x TuTo")
            fonte_ordem = ("Wikipédia (fi) e RSSSF (a fase final decide, com os números dela; os outros pela liga da SPL, "
                           "com os números dela: D-02 e D-74 A)")
        if clubes.esd(camp_rs[t], t) != campeao:
            ocorr[t].append(f"campeão diferente na lista da RSSSF: {camp_rs[t]} (classificação: {campeao})")
        c_spl = clubes.esd(spl.get(t, ""), t)
        obs_ed = (f"campeão interno da SPL: {clubes.exibicao(c_spl)} (RSSSF, finchamp.html: \"The SPL champions during "
                  f"those years were\"); o campeão finlandês saiu da fase final entre os clubes da SPL e do TUL (a "
                  f"federação operária), que até 1944 não jogavam o campeonato") if c_spl else None
        for pos, c in enumerate(ordem_, 1):
            x = numeros.get(c) or [0] * 8
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": x[0], "vitorias": x[1],
                "empates": x[2], "derrotas": x[3], "gols_pro": x[4], "gols_contra": x[5], "pontos": x[6],
                "ajuste_pontos": 0, "situacao": "campeao" if c == campeao else None, "fonte": fonte_ordem,
                "observacao": "; ".join(x_ for x_ in (None if t == "1945" or c in topo else
                                                      "eliminado na liga interna da SPL; os números são os dela",
                                                      obs_pub.get(c)) if x_) or None})
        # (1947: o desempate interno da SPL, VIFK x HIFK, foi jogado em outubro, depois da fase final de julho)
        ordem_fases = FASES_FF if t != "1947" else [f for f in FASES_FF if f != "Desempate da SPL"] + ["Desempate da SPL"]
        jogos_pac.sort(key=lambda j: (ordem_fases.index(j["fase"]), j["data"] or "9999", j.get("extra", False),
                                      j["grupo"] or "", j["m"]))
        gols_ano = autor_ano = 0
        for i, j in enumerate(jogos_pac, 1):
            pid = f"{t}-{i:04d}"
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": None, "data": j["data"],
                "hora": None, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j.get("especial"), "estadio": j.get("estadio"), "cidade": None,
                "publico": j.get("publico"), "fonte": j["fonte"], "fonte_id": None, "gols_texto": None,
                "observacao": j.get("obs") or None, "arbitro": j.get("arbitro"), "_derrota_dois": False})
            if j["gm"] is not None:
                gols_ano += j["gm"] + j["gv"]
                g = j.get("gols") or ([], [])
                if (len(g[0]), len(g[1])) == (j["gm"], j["gv"]) and j["gm"] + j["gv"] and \
                        all(n or tp == "contra" for lado in g for n, _, _, tp in lado):
                    for c, lista in zip((j["m"], j["v"]), g):
                        for nome, mi, ac, tipo in lista:
                            tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome,
                                                "minuto": mi, "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia (fi)"})
                    autor_ano += j["gm"] + j["gv"]
        for k, f in enumerate(dict.fromkeys(j["fase"] for j in jogos_pac), 1):
            liga_ = f in ("Liga interna da SPL", "Fase final")
            grupos_ = {j["grupo"] for j in jogos_pac if j["fase"] == f} - {None}
            tab["fases"].append({"temporada": t, "ordem": k, "fase": f,
                                 "tipo": ("grupos" if grupos_ else "liga") if liga_ else "mata_mata",
                                 "num_grupos": len(grupos_) or None,
                                 "formato_serie": "pontos_corridos" if liga_ else "jogo_unico",
                                 "criterio": "pontos, média de gols" if liga_ else
                                 ("dois jogos, pelos pontos; empate, jogo extra" if f == "Final" and t == "1946" else
                                  "jogo único; empate, prorrogação e novo jogo")})
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": int(t), "ano_fim": int(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem_), "pontos_vitoria": 2, "pontos_empate": None, "pontos_derrota": None,
            "formato": formato, "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(vice), "co_campeao": None,
            "fontes": "Wikipédia (fi) + RSSSF", "observacao": obs_ed, "oficial": None})
        tab["conferencia"].append({
            "temporada": t, "jogos": len(jogos_pac), "jogos_esperados": None, "tabelas_conferidas": ok,
            "tabelas_divergentes": dv, "gols": gols_ano, "gols_com_autor": autor_ano,
            "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {camp_rs.get(t, '—')}"
                          + (f"; semifinais e final da RSSSF: {conf[0]} iguais, {conf[1]} diferentes" if t == "1945" else "")})
        linhas_rel.append((t, len(ordem_), len(jogos_pac), gols_ano, autor_ano, ok, dv, clubes.exibicao(campeao), ""))
        print(f"{t}: fase final, {len(jogos_pac)} jogos, {len(ordem_)} clubes, tabelas {ok} ok / {dv} div, campeão "
              f"{campeao}", flush=True)
    return linhas_rel


# ------------------------------------------------------------------ artilheiros
# Etapa 4 (25/12/2026): votam a lista da RSSSF (fintops.html), a ficha do artigo da temporada e as listas "Top scorers"
# dos artigos "Mestaruussarja" e "Veikkausliiga" (en), a "Maalikuninkaat" do "Veikkausliiga" (fi), as estatísticas de cada
# edição do ogol (desde 2008: antes ele não tem os autores dos gols) e a lista do transfermarkt (só nas temporadas de fase
# única: nas que têm grupo do título e de rebaixamento, ela é só da 1ª fase, como as "Preliminary stage topscorers" da
# RSSSF). PE-T2: duas fontes de sites diferentes que concordam valem contra uma (coleta/fin-1/artilheiros_fontes.py).
from artilheiros_fontes import alvo_link, lista_wiki, ler_ogol, ler_tm, mesmo, nome_link, tabela_da_secao  # noqa: E402
from artilheiros_fontes import topo as topo_lista, votar  # noqa: E402

FONTE_RS_TOPS = "RSSSF (tablesf/fintops.html)"
# o mesmo artilheiro com a grafia que o voto não reconhece sozinho: grafia -> a da RSSSF
APELIDOS_ARTILHEIRO = {"Valeri Popovitš": "Valeri Popovitch", "Valeriy Popovich": "Valeri Popovitch"}


def _clube_wiki(alvo: str | None, texto: str, t: str) -> str | None:
    return (clubes.link(alvo, texto, t) if alvo else None) or clubes.esd(texto, t) or (clubes.esd(alvo, t) if alvo else None)


def rsssf_tops() -> dict[str, list[tuple]]:
    """A lista principal da fintops.html (até "Preliminary stage topscorers"), em colunas: "1930  Holger Salin  HIFK
    Helsinki  9  7"; o empatado na linha de baixo, sem o ano. O nome entre aspas com a nota ('"Luiz Antonio" [1]') fica
    sem as aspas e sem a nota. As listas da 1ª fase e da liga interna da SPL (1945 a 1948) ficam de fora."""
    txt = rsssf_fin.texto(DADOS / "rsssf" / "fintops.html").split("Preliminary stage topscorers")[0]
    res, t = defaultdict(list), None
    for ln in txt.split("\n"):
        m = re.match(r"^(\d{4})?\s+(\S.*?)\s{2,}(\S.*?)\s{2,}(\d+)\s+(\d+)", ln)
        if not m:
            continue
        t = m.group(1) or t
        nome = re.sub(r'^"(.*)"$', r"\1", re.sub(r"\s*\[\d+\]", "", m.group(2)).strip())
        res[t].append((nome, clubes.esd(m.group(3), t), int(m.group(4))))
    return res


def _ano_wiki(cel: str) -> str | None:
    m = re.search(r"\[\[[^\]|]*?(\d{4})[^\]]*\|", cel) or re.search(r"(\d{4})", cel)
    return m.group(1) if m else None


def listas_wiki() -> tuple[dict, dict]:
    """(en, fi): temporada -> [(jogador, clube, gols)] das listas "Top scorers" (en, "Mestaruussarja" até 1989 e
    "Veikkausliiga" desde 1990) e "Maalikuninkaat" (fi, "Veikkausliiga")."""
    en: dict[str, list] = defaultdict(list)
    for arq in ("Mestaruussarja", "Veikkausliiga"):
        f = DADOS / "wikipedia" / f"{arq}.wiki"
        tb = tabela_da_secao(f.read_text(encoding="utf-8"), "Top scorers") if f.exists() else None
        for t, lst in (lista_wiki(tb, _ano_wiki) if tb else {}).items():
            if not en.get(t):
                en[t] = [(j, _clube_wiki(a, x, t), g) for j, (a, x), g in lst]
    fi: dict[str, list] = defaultdict(list)
    f = DADOS / "wikifi" / "Veikkausliiga.wiki"
    tb = tabela_da_secao(f.read_text(encoding="utf-8"), "Maalikuninkaat") if f.exists() else None
    for t, lst in (lista_wiki(tb, _ano_wiki) if tb else {}).items():
        fi[t] = [(j, _clube_wiki(a, x, t), g) for j, (a, x), g in lst]
    return en, fi


def ficha_en(t: str) -> list[tuple]:
    """O "top_goalscorer" da ficha do artigo da temporada: "[[Holger Salin]], [[HIFK Helsinki]]<br>[[Olof Strömsten]],
    [[KIF Helsinki]] (9)", "[[Aleksandr Kokko]]<br />[[Henri Myntti]]<br />(13 goals each)", "[[Aleksei Kangaskolkka]]<br />16
    goals". Sem o número de gols ("[[Lee Erwin (footballer)|Lee Erwin]]", 2022), fica vazio."""
    tit = wiki_titulo(t)
    f = DADOS / "wikipedia" / f"{tit}.wiki"
    if not tit or not f.exists():
        return []
    m = re.search(r"\|\s*top_goalscorer\s*=([^\n]*)", f.read_text(encoding="utf-8"))
    if not m:
        return []
    v = re.sub(r"<ref.*?(?:</ref>|/>)", "", m.group(1))
    g = re.search(r"\((\d+)(?:\s*goals?)?(?:\s*each)?\)", v) or re.search(r"(\d+)\s*goals", v)
    if not g:
        return []
    res = []
    for parte in re.split(r"<br\s*/?>", v[:g.start()]):
        lks = re.findall(r"\[\[[^\]]+\]\]", parte)
        if not lks:
            continue
        alvo, texto = alvo_link(lks[1]) if len(lks) > 1 else (None, "")
        res.append((nome_link(lks[0]), _clube_wiki(alvo, texto, t) if len(lks) > 1 else None, int(g.group(1))))
    return res


def artilheiros(tab: dict, ocorr) -> list[dict]:
    """O voto das fontes, temporada a temporada; o clube tem de estar na classificação da temporada."""
    rs, (en_l, fi_l) = rsssf_tops(), listas_wiki()
    da_liga = defaultdict(set)
    for x in tab["classificacao_final"]:
        da_liga[x["temporada"]].add(CHAVE_DE_EXIBICAO.get(x["clube"], x["clube"]))
    fases = Counter(f["temporada"] for f in tab["fases"] if f["fase"] != "Desempate")
    pref = {"wiki-en": 0, "wiki-fi": 1, "rsssf": 2, "ogol": 3, "tm": 4}
    res = []
    for t in LIGA:
        fontes = [{"site": "rsssf", "fonte": FONTE_RS_TOPS, "artilheiros": rs.get(t, [])},
                  {"site": "wiki-en", "fonte": f"Wikipédia ({wiki_titulo(t)}) ficha", "artilheiros": ficha_en(t)},
                  {"site": "wiki-en", "fonte": "Wikipédia (" + ("Mestaruussarja" if int(t) < 1990 else "Veikkausliiga")
                   + ", Top scorers)", "artilheiros": en_l.get(t, [])},
                  {"site": "wiki-fi", "fonte": "Wikipédia (fi) (Veikkausliiga, Maalikuninkaat)", "artilheiros": fi_l.get(t, [])}]
        og = None
        if t in OGOL_COM_JOGOS:
            og = ler_ogol(next(iter(sorted((DADOS / "ogol" / "artilheiros").glob(f"artilheiros_{t}_*.html"))), Path("-")))
        fontes.append({"site": "ogol", "fonte": "ogol (estatísticas da edição)",
                       "artilheiros": [(j, clubes.esd(c, t) if c else None, g) for j, c, g in topo_lista(og)]})
        tm = ler_tm(DADOS / "transfermarkt" / f"tm_{t}.html")
        if tm and fases[t] > 1:
            ocorr[t].append("artilheiro: a lista do transfermarkt é só da 1ª fase (fica fora do voto): "
                            + ", ".join(f"{j} {g}" for j, c, g in topo_lista(tm)))
            tm = None
        fontes.append({"site": "tm", "fonte": "transfermarkt (torschuetzenliste)",
                       "artilheiros": [(j, clubes.esd(c, t) if c else None, g) for j, c, g in topo_lista(tm)]})
        escolhidos, oc = votar([f for f in fontes if f["artilheiros"]], APELIDOS_ARTILHEIRO)
        ocorr[t].extend(oc)
        cs = da_liga.get(t, set())
        # o nome: o da Wikipédia em inglês, depois a finlandesa, a RSSSF, o ogol e o transfermarkt (os nomes com os
        # acentos: "Bojan Radulović", que a RSSSF escreve "Bojan Radulovic")
        for x in escolhidos:
            mesmos = sorted(((pref[f["site"]], a) for f in fontes for a in f["artilheiros"]
                             if mesmo(a[0], x["jogador"], APELIDOS_ARTILHEIRO)),
                            key=lambda y: y[0])
            nome = mesmos[0][1][0] if mesmos else x["jogador"]
            votos = Counter(a[1] for _, a in mesmos if a[1] and a[1] in cs)
            c = votos.most_common(1)[0][0] if votos else None
            outros = {clubes.exibicao(a[1]) for _, a in mesmos if a[1]} - ({clubes.exibicao(c)} if c else set())
            if outros:
                ocorr[t].append(f"artilheiro {nome}: clube {clubes.exibicao(c) if c else '(nenhum da temporada)'} "
                                f"(outras fontes: {', '.join(sorted(outros))})")
            res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(nome, nome),
                        "clube": clubes.exibicao(c) if c else None, "gols": x["gols"], "fonte": " + ".join(x["fontes"])})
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
            if t in OGOL_COM_JOGOS and (DADOS / "ogol" / f"fin1_{t}.json").exists()}
    ogol = {t: js for t, js in ogol.items() if js}   # (as edições vazias do ogol: até 1990, 1993 a 1999 e 2002)
    # os desempates depois da tabela que o ogol tem (fase que não é rodada nem grupo final): saem do calendário e entram
    # pela RSSSF (desempates), com a data e o código do ogol
    ogol_desempates = defaultdict(list)
    for t, js in ogol.items():
        for j in list(js):
            if not re.match(r"^(R\d+|POff|POut|C|2R|)$", j["ogol"]["fase"] or "") or (
                    t in ("2023", "2024") and not j["ogol"]["fase"]):   # ("2R" e "": os grupos finais; em 2023 e 2024,
                # o "" é o play-off da vaga europeia, fora do campeonato)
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

    # a era de copa e as fases finais de 1945 a 1947 (Wikipédia em finlandês)
    linhas_rel += montar_copa(tab, nomes, ocorr, camp_rs)
    linhas_rel += montar_fase_final(tab, nomes, ocorr, camp_rs)
    # (a temporada seguinte de 1943/44 é a liga interna da SPL de 1945, os dois grupos da primavera)
    # (o pacote tem o nome de exibição, PE-T3: de volta à chave)
    clubes_de["1945"] = {CHAVE_DE_EXIBICAO.get(x["clube"], x["clube"]) for x in tab["tabelas_publicadas"]
                         if x["temporada"] == "1945" and x["fase"] == "Liga interna da SPL"}

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in OGOL_CLUBE_ERRADO.items() if t_ == t)
        ocorr[t].extend(OGOL_AVISOS.get(t, []))
        if MEIA_NOITE_OGOL.get(t):   # (PE-T1: hora_ogol)
            js_ = MEIA_NOITE_OGOL[t]
            ocorr[t].append(f"{len(js_)} jogo{'s' if len(js_) > 1 else ''} do ogol com a hora que ele põe quando não a tem "
                            f"(a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), "
                            f"sem hora: " + "; ".join(js_[:5]) + (f"; e mais {len(js_) - 5}" if len(js_) > 5 else ""))
        W = wikis[t]
        pts = pontos(t)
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
            if t in GRUPOS_RSSSF:   # (2019: a Wikipédia só tem a tabela final, com os 27 jogos de cada clube)
                W["tbs"] = [tabela_rs_como_wiki(t, s_, {x["clube"] for x in W["tbs"][0]["ativos"]})
                            for s_ in secoes_liga(t) if s_["linhas"]]
                ocorr[t].append("a fase regular e os grupos finais (o do título e o de rebaixamento) pelas tabelas da RSSSF "
                                "(finhist.html): a Wikipédia só tem a tabela final, com os 27 jogos de cada clube (a ordem "
                                "dela é a mesma: o grupo do título e depois o de rebaixamento)")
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
        if t in PLAYOFF:   # o mata-mata do título (1984, 1985 e 1990), depois da fase preliminar
            for e_ in est["etapas"]:
                e_["fase"] = "Fase regular"
                for j in e_["jogos"]:
                    j["fase"] = "Fase regular"
            po_js, topo_po = playoffs(t, {x["clube"] for x in est["etapas"][0]["tb"]["ativos"]}, ocorr[t])
            est["jogos"] = list(est["jogos"]) + po_js
            est["ordem"] = topo_po + [x["clube"] for x in est["etapas"][0]["tb"]["ativos"] if x["clube"] not in topo_po]
            est["fonte_ordem"] = ("RSSSF (o campeão e o vice pela final do mata-mata, o 3º e o 4º pela disputa do 3º lugar"
                                  + (", os eliminados nas quartas" if t == "1990" else "") + "; os outros pela fase "
                                  "preliminar, ordem oficial da Wikipédia)")
            est["formato"] = ("fase preliminar em turno e returno (12 clubes); depois, o mata-mata do título entre os "
                              + ("8 primeiros (quartas, semifinais e final em melhor de 3, com os pênaltis logo depois do "
                                 "empate e sem prorrogação; disputa do 3º lugar em jogo único)" if t == "1990" else
                                 "4 primeiros (semifinais, disputa do 3º lugar e final em ida e volta, com o gol fora)"))
        if est["etapas"]:   # desempates depois da tabela (título, rebaixamento, vaga europeia)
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
        livres = tabelas_rsssf(t)   # a RSSSF tem a tabela de todas as temporadas (finhist e as páginas de temporada)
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
            if not e_["rs"] and e_ is e0_ and tabelas_rsssf(t):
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
            for par in sorted({frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"}, key=sorted):   # (ordem fixa)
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
            for fonte, url, linhas, f_pub in ((("RSSSF", URL_HIST) if tb.get("da_rsssf") else ("Wikipédia", url_wiki(t)))
                                              + (tb["ativos"], lambda x: pub_wiki(x, pts)),
                                              ("RSSSF", e.get("fonte_rs") or url_tabela_rsssf(t),
                                               [] if tb.get("da_rsssf") else e["rs"] or [], pub_rs)):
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
            crits = ("ppj",) if t in INTERROMPIDA else ("saldo", "media", "confronto", "vitorias")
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
        todos = (jogos if t in ("1929", "1953") else   # (a eliminatória de 1929 e a final de 1953 contam)
                 [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Disputa", "Semifinal"))])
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
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas
                   if e["fase"].startswith(("Grupo d", "Grupo i")) or e.get("oficial")
                   for x in e["tb"]["ativos"]}
        prox = "1945" if t == "1944" else LIGA[LIGA.index(t) + 1] if t != LIGA[-1] else PROXIMA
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

        # ---- partidas, gols e cartões
        if t == "1929":   # (a eliminatória na ordem das fontes)
            pass
        elif era_ogol or all(j["data"] for j in jogos):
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
            # a hora (PE-57, Guilherme, 25/12/2026): duas fontes que concordam valem contra uma; sem isso, a ESPN, depois o
            # football-data, depois o ogol (as três já na hora local; a do ogol pela hora_ogol, sem a hora desconhecida)
            h_espn = h_fd = None
            if e:
                local = e["utc"].astimezone(LOCAL)
                if local.date().isoformat() == j["data"]:
                    h_espn = local.strftime("%H:%M")
            if x and x.get("hora") and j["data"] and not fuso.mudou_dia(j["data"], x["hora"], "football-data", SLUG):
                h_fd = fuso.hora_local(j["data"], x["hora"], "football-data", SLUG)
                h_fd = h_fd if h_fd and h_fd >= "08:00" else None
            horas = [h for h in (h_espn, h_fd, j["hora"]) if h]
            hora = next((h for h in horas if horas.count(h) >= 2), horas[0] if horas else None)
            if hora and hora != j["hora"]:
                HORA_PE57[t].append(f"{j['m']} x {j['v']} ({j['data']}): {hora}, "
                                    f"{'do football-data' if hora == h_fd else 'da ESPN'}" +
                                    (f"; o ogol dá {j['hora']}" if j["hora"] else " (o ogol não tem a hora)"))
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
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c),
                                            "jogador": JOGADOR_NOME.get(nome, nome), "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": j.get("autores_fonte") or "RSSSF"})
                autor_ano += j["gm"] + j["gv"]

        if HORA_PE57.get(t):   # (PE-57)
            js_ = HORA_PE57[t]
            ocorr[t].append(f"hora pela ordem da PE-57 (duas fontes que concordam valem contra uma; sem isso, a ESPN, depois "
                            f"o football-data, depois o ogol), diferente da do ogol em {len(js_)} jogo{'s' if len(js_) > 1 else ''}: "
                            + "; ".join(js_[:6]) + (f"; e mais {len(js_) - 6}" if len(js_) > 6 else ""))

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
        pun = "; ".join(f"{clubes.exibicao(c)} {v:+d} pontos" for c, v in punicao.items())   # nome de exibição (PE-T3)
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
            NOTA_EDICAO.get(t, ""),
            "pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a "
            "diferença fica em ajuste_pontos)"
            if metade else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
        ) if x]
        if t not in PLAYOFF and etapas and etapas[0].get("tb"):
            est["formato"] = ((formato_grupos(t, etapas) if len(etapas) > 1 else
                               f"pontos corridos ({turnos(etapas[0])}, {len(etapas[0]['tb']['ativos'])} clubes)")
                              + ("; desempate em jogo extra depois da tabela"
                                 if any(j["fase"] == "Desempate" for j in jogos) else ""))
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": est["formato"] + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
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
        if CHAVE_DE_EXIBICAO.get(x["clube"], x["clube"]) not in nomes:   # (o pacote tem o nome de exibição, PE-T3)
            nomes[CHAVE_DE_EXIBICAO.get(x["clube"], x["clube"])][f"wikipedia:{x['clube']}"].add(x["temporada"])
    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "FIN", "nome": "Finlândia", "confederacao": "UEFA"}]
    tab["artilheiros"] = artilheiros(tab, ocorr)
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


_CHAVE_LONGA = re.compile(r"(?<![\w-])(" + "|".join(re.escape(k) for k in sorted(clubes.EXIBICAO, key=len, reverse=True))
                          + r")(?![\w-])")


def exibir_texto(s: str) -> str:
    """As ocorrências do relatório com o nome de exibição no lugar da chave (PE-T3, decisão do Guilherme, 24/12/2026:
    "Helsingin Jalkapalloklubi" -> "HJK"), fora dos trechos entre aspas duplas (citações das fontes ficam como estão)."""
    partes = re.split(r'("[^"]*")', s)
    return "".join(p if p.startswith('"') else _CHAVE_LONGA.sub(lambda m: clubes.exibicao(m.group(1)), p)
                   for p in partes)


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    autores = len(tab["gols"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Finlandês — coleta de dados", "",
        "Gerado por `python coleta/fin-1/importar.py`. Pacote em `data/coleta/fin-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1908 a 2026 (escopo A e identidade 1, Guilherme, 23/12/2026): os títulos da lista "
        "da RSSSF (finchamp.html), um por ano; 1914 e 1943 não foram disputados. De 1908 a 1929 o campeonato foi em "
        "mata-mata (Mestaruuskilpailu), com todas as rodadas, inclusive as preliminares regionais, pela Wikipédia em "
        "finlandês. A liga (Mestaruussarja) começa em 1930; 1940 e 1942 voltaram a ser em copa (a guerra). \"1941\" é a "
        "liga de 1940/41 (abandonada, a tabela declarada final) e \"1944\" a de 1943/44 (com o desempate; sem os jogos "
        "anulados do MKV e do TPV). De 1945 a 1947, a liga interna da SPL (a federação) como 1ª fase e a fase final contra "
        "os clubes do TUL (a federação operária), que deu o título. 1948: só a temporada de outono. Futisliiga em 1990 e "
        "1991, Veikkausliiga desde 1992. Ficam de fora os grupos de acesso e rebaixamento de 1979 a 1983, 1993 e 2002 "
        "(com clubes da 2ª divisão), as barragens, o play-off da vaga europeia (desde 2019) e 2027.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols ({autores} com autor), "
        f"{len(tab['clubes'])} clubes. A ESPN tem a liga (\"fin.1\"), mas sem nenhum jogo: sem cartões.", "",
        "**Fontes:**",
        "- Artilheiros (ajustes de 25/12/2026): votam a lista da RSSSF (tablesf/fintops.html, a principal; as da 1ª fase e da "
        "liga interna da SPL ficam fora), a ficha de cada artigo e as listas \"Top scorers\" dos artigos \"Mestaruussarja\" "
        "e \"Veikkausliiga\" (en), a lista \"Maalikuninkaat\" do \"Veikkausliiga\" (fi), as estatísticas de cada edição "
        "do ogol (desde 2008; antes ele não tem os autores dos gols) e a lista do transfermarkt (só nas temporadas de fase "
        "única: nas outras ela é só da 1ª fase). Duas fontes de sites diferentes que concordam valem contra uma (PE-T2; o "
        "artigo da temporada e a lista na mesma Wikipédia contam como um site); o nome é o da Wikipédia em inglês e o clube "
        "o que mais fontes dão, entre os da classificação (`artilheiros`, `coleta/fin-1/artilheiros_fontes.py`);",
        "- Wikipédia (fi): os artigos da era de copa (\"Jalkapallon suomenmestaruuskilpailut 1908\" a 1929, 1942, 1945 a "
        "1947; \"Jalkapallon cup-kilpailu 1940\"), com as tabelas de cada rodada, as chaves ({{4RoundBracket-Byes}}, "
        "{{Turnauspuu16}}) e as fichas ({{Jalkapallo-ottelu}}: data, estádio, público, árbitro, autores dos gols), e as ligas "
        "internas da SPL de 1945 a 1947 (tabela e matriz {{Fb r}}); leitor `coleta/fin-1/wiki_fi.py`;",
        "- ogol (zerozero: \"liga-finlandesa\"): base dos jogos em 1991, 1992, 2000, 2001 e desde 2003, com data, hora (convertida do horário de "
        "Brasília para a hora local) e "
        "rodada (as outras edições vêm vazias); calendários em `data/cache/ogol-fin-1/`;",
        "- Wikipédia (en): a matriz de resultados (base dos jogos de 1930 a 1990 e de 1993 a 1999 e 2002; depois, "
        "conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas);",
        "- RSSSF: a finhist.html (as tabelas de 1930 a 2019, os desempates, o mata-mata do título de 1984, 1985 e 1990, as "
        "semifinais e as finais da era de copa e as ligas internas da SPL), a página de cada temporada de 1993 a 2025 "
        "(tablesf/fin93.html a fin2025.html: as tabelas e, desde 1998, os jogos rodada a rodada, com os autores dos gols de "
        "1999 a 2001 e de 2004 a 2006; nos anos sem o ogol, a rodada, a data e o 3º placar dos jogos da matriz; nos do "
        "ogol, voto na conferência) e a lista de campeões (finchamp.html); leitor `coleta/fin-1/rsssf_fin.py`;",
        "- football-data (FIN.csv, desde 2012): 3ª fonte dos placares e das datas.", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando "
        "melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): "
        "fica a RSSSF só quando fecha melhor com as tabelas. A matriz que não fecha com as duas tabelas publicadas, que "
        "concordam entre si: a classificação fica com os números publicados (observação na linha). Rebaixado = clube que "
        "não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18). Pontos: 2 por vitória até 1990, 3 "
        "desde 1991. Os desempates entre clubes da 1ª divisão (título, rebaixamento, posição) ficam na fase \"Desempate\", "
        "fora dos números da liga. No mata-mata (a era de copa, 1940, 1942, a copa de 1945): o campeão (o da lista da "
        "RSSSF), o vice, depois a fase alcançada e a campanha (D-02); a Wikipédia em finlandês (que cita os jornais da "
        "época) fica quando difere da RSSSF, com a diferença nas ocorrências.", "",
        "**Formatos:** 1908 a 1929, 1940 e 1942: copa em jogo único (empate, prorrogação e jogo extra). 1930 a 1978: liga "
        "de 8 a 14 clubes (turno único em 1930, 1931, 1943/44 e 1948). 1979 a 1983: fase preliminar e grupo do título "
        "(com os pontos levados). 1984, 1985 e 1990: fase preliminar e mata-mata do título. 1988, 1989, 1996 e 1999: grupo "
        "do título e de rebaixamento. Desde 2019 (menos 2020, com a fase final cancelada pela covid): 22 rodadas, depois os "
        "grupos do título e de rebaixamento, com os pontos levados.", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, média de gols "
        f"em {cr['media']}, confronto direto em {cr['confronto']}, número de vitórias em {cr['vitorias']}).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out += [f"### {t}", ""] + [f"- {exibir_texto(o)}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_fin.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/fin-1/wikipedia/"
        "_redirecionamentos.json`); nos artigos em finlandês, o artigo em inglês pelo interlink (`data/coleta/fin-1/wikifi/"
        "_interlinks.json`); sem artigo em inglês, o artigo em finlandês ou o link vermelho.",
        "- Juntos, porque o mesmo time aparece ligado a dois artigos na mesma temporada: HIFK (o clube e o \"HIFK Fotboll\"), "
        "Ilves (o clube e o \"Ilves (football)\") e TPS (\"Turun Palloseura\" e \"TPS Turku\"). O link \"IKissat Tampere\" "
        "redireciona para o Ilves, mas o time é o IKissat (\"Tampereen-Viipurin Ilves-Kissat\"); até 1995 o \"FC Lahti\" "
        "com o nome Kuusysi é o FC Kuusysi.",
        "- Separados (artigos diferentes): Viipurin Reipas e Reipas Lahti; Kuusysi e FC Lahti; IKissat, Ilves e Tampere "
        "United; PK-35 e PK-35 Vantaa; PK-35 e Jokerit; Atlantis e Allianssi; KooTeePee e KTP (o código 1906 do ogol é o "
        "KooTeePee até 2008 e o KTP desde 2015).",
        "- Nas fontes sem link (ogol, RSSSF, football-data), o código do ogol e os padrões do cadastro (`OGOL`, `NOMES`, "
        "`PADROES`); os nomes curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.",
        "- Nome de exibição (PE-T3, decisão do Guilherme, 24/12/2026, como na isl-1): os clubes de nome por extenso "
        "aparecem com o nome curto de uso comum, o que o artigo da Wikipédia (em inglês) dá ou, sem ele, o das tabelas da "
        "Wikipédia; a chave do cadastro não muda (`EXIBICAO` em `clubes_fin.py`): "
        + "; ".join(f"{k} -> {v}" for k, v in clubes.EXIBICAO.items()) + ".", "",
        "## O que não deu para coletar", "",
        "- **Datas de 1930 a 1990 e de 1993 a 1997:** a matriz não tem as datas e a RSSSF só tem as tabelas (fora os "
        "desempates e o mata-mata de 1984, 1985 e 1990, sem data); 1911, 1915 e a copa de 1945 também sem data.",
        "- **Mando no mata-mata da era de copa:** o artigo em finlandês nem sempre diz quem jogou em casa (a ordem é a dele).",
        "- **Autores dos gols:** só as rodadas da RSSSF de 1999 a 2001 e de 2004 a 2006 (2002 e 2003 sem os autores) e as "
        "fichas das finais na Wikipédia em finlandês; sem cartões (a ESPN não tem os jogos).",
        "- **Artilheiros:** fora da liga não há artilheiro (a era de copa, 1940, 1942 e a fase final SPL x TUL de 1945 a "
        "1947: a RSSSF só dá o artilheiro da liga interna da SPL, a 1ª fase, que não é o da temporada inteira). Sem "
        "artilheiro, porque as fontes divergem e nenhuma versão tem duas fontes: "
        + ", ".join(t for t in LIGA if t not in {a["temporada"] for a in tab["artilheiros"]}) + " (ver as ocorrências).",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
