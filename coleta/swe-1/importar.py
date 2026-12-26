"""Monta o pacote do campeonato sueco (swe-1), 1896 a 2026, e o relatório docs/coleta/swe-1.md.

Escopo (Guilherme, 16/12/2026, opção A): ver coleta/swe-1/edicoes.py. Duas partes:
  1896-1925      a copa Svenska Mästerskapet, que dava o título: edições de mata-mata pela Wikipédia em sueco (copa.py e
                 montar_copa, no fim deste arquivo);
  1924/25-2026   a Allsvenskan: até 1938/39 a matriz de resultados da Wikipédia (en), sem data; desde 1939/40 o calendário
                 do ogol (data, hora e rodada), conferido com a matriz da Wikipédia; ESPN (gols e cartões, desde 2009) e
                 football-data (desde 2012). As seis primeiras (1924/25-1929/30) não davam título: edições não oficiais.
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (zwedhist.html até 1997; a página de cada temporada desde
1998), casadas pelo nome e pelos números. Campeões: RSSSF (zwedchamp.html); artilheiros: RSSSF (zwedtops.html).

Pontos: 2-1-0 até 1989; 3-1-0 desde 1990. Play-off do título de 1982 a 1990 (quartas, semifinais e final de ida e volta:
o campeão é o vencedor); 1991 e 1992: a Mästerskapsserien (os 6 primeiros, com a metade dos pontos da 1ª fase) dá o
título; a Kvalsvenskan (os outros 4 com os 4 primeiros da 2ª divisão) fica de fora.

Uso: python coleta/swe-1/importar.py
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

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
sys.path.append(str(AQUI.parent / "cze-1"))   # leitor das páginas de temporada da RSSSF (mesmo formato)
import clubes_swe as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import copa  # noqa: E402
import fora_de_campo  # noqa: E402
import fuso  # noqa: E402
import intervalos  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_cze as rsssf  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import (COPA, DADOS, MASTERSKAPSSERIEN, NAO_OFICIAIS, OGOL_DESDE, PLAYOFF, RAIZ, TEMPORADAS, ano_fim,  # noqa: E402
                     ano_inicio, nome_oficial, wiki_sv_titulo, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "swe-1.md"
LOCAL = fuso.fuso("swe-1")   # fuso dos jogos (FUSO_LIGA de coleta/comum-europa/fuso.py)
# hora (PE-T1): de onde veio a hora local de cada jogo, a conferência entre as fontes e as horas do ogol que ficam de fora
N_HORA: Counter = Counter()
CONF_HORA: Counter = Counter()
MARCAS: dict = defaultdict(list)   # (temporada, "dia" ou "fora") -> jogos
OGOL_HORA_LOCAL: set = set()   # temporadas em que o ogol já dá a hora local (nenhuma nesta liga)


def hora_ogol(data: str | None, hora: str | None, t: str, jogo: str) -> str | None:
    """Hora local pela hora do ogol, ou None. O ogol dá a hora no horário de Brasília (conferido com a ESPN).
    Fora de 08:00-22:59 locais, ou em outro dia, é a marca de hora desconhecida do ogol (o 00:00 de Lisboa, que ele mostra
    como 19:00 a 22:00 de Brasília, ou o 00:00 das temporadas antigas): fica sem hora, contada em MARCAS."""
    if not data or not hora:
        return None
    if t in OGOL_HORA_LOCAL:
        local = hora[:5]
    elif fuso.mudou_dia(data, hora, "ogol", "swe-1"):
        MARCAS[(t, "dia")].append(f"{jogo} ({data}, {hora[:5]} no ogol)")
        return None
    else:
        local = fuso.hora_local(data, hora, "ogol", "swe-1")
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
    txt = (f"**Hora:** a hora local do jogo, no horário de Estocolmo (`{LOCAL.key}`; PE-T1): "
           f"{', '.join(de) or 'nenhuma'}, convertidas por `coleta/comum-europa/fuso.py`. A ESPN vem na frente; depois, o "
           f"ogol; depois, o football-data.")
    if conf:
        txt += f" Conferência: {'; '.join(conf)}."
    if dia or fora:
        partes = [f"{dia} {'passa' if dia == 1 else 'passam'} da meia-noite no horário local"] if dia else []
        partes += [f"{fora} {'cai' if fora == 1 else 'caem'} antes das 08:00 ou depois das 22:59"] if fora else []
        txt += (f" {dia + fora} horas do ogol ficam de fora ({' e '.join(partes)}): é a marca de hora desconhecida do "
                f"ogol.")
    return txt


DOIS, TRES = (2, 1, 0), (3, 1, 0)
TRES_PONTOS: set = set()   # 3 pontos por vitória desde 1990 (ver pontos())
PENALTIS: set = set()

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo de rebaixamento": 6,
               "Desempate": 7, "Play-off · Quartas de final": 8, "Play-off · Semifinal": 9, "Play-off · Final": 10,
               "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {
    # 2000, rodada 21: o ogol põe a rodada inteira em 20/09, o dia do Örgryte 1-2 Elfsborg adiado da 19ª; a RSSSF dá as
    # datas de 20 a 26/09. Corrigidos os dois que ficavam com dois jogos do mesmo clube no mesmo dia
    "4353654": ("2000-09-24", 1, 2, "o ogol dá 20/09 (o dia do Örgryte x Elfsborg adiado da 19ª rodada); data da RSSSF"),
    "4353656": ("2000-09-25", 3, 1, "o ogol dá 20/09 (o dia do Örgryte x Elfsborg adiado da 19ª rodada); data da RSSSF"),
    # PE-54 (decisão do Guilherme, 24/12/2026): data None = o jogo fica sem data
    "3475617": (None, 0, 1, "o ogol dá 05/04/1998, a data da 1ª rodada, que está errada; o transfermarkt dá 11/06/1998 e a "
                            "RSSSF, 12/06/1998; sem uma 3ª fonte, fica sem data (PE-54)"),
}
# placar do play-off do título errado no ogol (SWE1-005): id -> (gols, gols, pênaltis, pênaltis, motivo). A Wikipédia sueca
# ("SM-slutspel" de cada temporada) e a RSSSF (zwedhist.html, "SM-Slutspel") dão o mesmo placar
PLACAR_PLAYOFF: dict[str, tuple] = {
    "12861888": (0, 0, 4, 5, "o ogol dá 0-4; 0-0 e 5-4 nos pênaltis para o IFK Norrköping pela Wikipédia sueca e pela RSSSF "
                             "(as duas semifinais terminaram 0-0)"),
    "12861598": (1, 0, None, None, "o ogol dá 1-3, que poria o GAIS na final; 1-0 pela Wikipédia sueca e pela RSSSF (o Malmö "
                                   "FF passou: 2-2 e 1-0)"),
    "12861599": (3, 0, None, None, "o ogol dá 3-4, que poria o Örebro SK na final; 3-0 pela Wikipédia sueca e pela RSSSF "
                                   "(o IFK Norrköping passou: 1-1 e 3-0)"),
    "12861602": (0, 0, 3, 4, "o ogol dá 0-3; 0-0 com prorrogação e 4-3 nos pênaltis para o IFK Norrköping (3º jogo da final "
                             "em melhor de três) pela Wikipédia sueca e pela RSSSF"),
}
# mando e placar do ogol trocados, sem a matriz da Wikipédia na temporada: id -> (mandante, visitante, gols, gols, motivo)
CORRIGE_MANDO: dict[str, tuple] = {}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {}
# códigos de fase do ogol fora da fase regular e dos grupos: o play-off do título de 1982 a 1990
FASES_OGOL = {"1R", "2R", "QF", "SF", "F"}
FASE_PLAYOFF = {"QF": "Play-off · Quartas de final", "SF": "Play-off · Semifinal", "F": "Play-off · Final"}
ARTILHEIROS_NOME: dict[str, str] = {}
CAMPEAO_RSSSF: dict[str, str] = {}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {
    # SWE1-006: a comissão de competições da SvFF (05/11/2004) deu a vitória ao Sundsvall por jogadores estrangeiros
    # irregulares do Örgryte; as tabelas oficiais (Wikipédia sueca e inglesa) contam o 3-0
    ("2004", "GIF Sundsvall", "Örgryte IS", "2004-04-18"): (
        3, 0, "1-1 em campo; vitória dada ao GIF Sundsvall pela SvFF em 05/11/2004 (jogadores estrangeiros irregulares no "
              "Örgryte IS; Wikipédia sueca, \"Fotbollsallsvenskan 2004\", com a decisão da SvFF)"),
}
# W.O. que só a nota da matriz da Wikipédia diz, sem o "+:-" na célula (item 4 do parecer de 26/12/2026; a nota lida pelo
# fora_de_campo.py): (temporada, mandante, visitante) -> (vencedor, placar de campo, texto). Os gols ficam os da célula,
# como as tabelas publicadas contam
WO_NOTA: dict[tuple, tuple] = {
    ("1930/31", "IFK Göteborg", "Sandvikens IF"): (
        "Sandvikens IF", (4, 1), "contado 0-0 nas tabelas, com os 2 pontos para o Sandvikens IF; o jogo foi atrasado e o "
                                 "Sandvikens e a arbitragem estavam prontos no horário marcado"),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
# clubes cujos números da classificação final são os da tabela publicada (as fontes concordam entre si e os jogos da
# matriz não fecham com elas; HUN1-010): temporada -> (clubes, motivo[, "resultados" = só jogos, V-E-D e pontos, com os
# gols dos jogos])
PUBLICADOS_CONFIRMADOS: dict[str, tuple] = {
    # SWE1-007: a matriz (Wikipédia inglesa e sueca, RSSSF) tem Degerfors 0-0 AIK, e as três tabelas dão a vitória ao
    # Degerfors (provavelmente pontos dados fora de campo; nenhuma fonte explica): AIK 16-0-6 32 e Degerfors 9-7-6 25. Os
    # gols ficam os dos jogos: a sueca dá os da matriz (Degerfors 42-30, Elfsborg 63-30), a inglesa e a RSSSF trocam um
    # gol sofrido entre os dois (42-31 e 63-29), sem uma 3ª fonte
    "1943/44": ({"AIK", "Degerfors IF"}, "Wikipédia inglesa e sueca e RSSSF; a matriz das três tem Degerfors 0-0 AIK, que "
                                         "as tabelas contam como vitória do Degerfors", "resultados"),
    # SWE1-007: as três tabelas (Wikipédia inglesa e sueca, RSSSF) dão IFK Göteborg 22-26 e Kalmar FF 33-42
    "1953/54": ({"IFK Göteborg", "Kalmar FF"}, "Wikipédia inglesa e sueca e RSSSF, que concordam nos gols"),
}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
# artilheiro que a lista da RSSSF não tem (ou erra), com duas fontes que se conferem (D-75): temporada -> [(jogador, clube,
# gols)], e as fontes
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {
    "2026": [("Paulos Abraham", "Hammarby IF", 18)],   # SWE1-013: a zwedtops.html ainda não tem 2026
}
ARTILHEIRO_FONTE: dict[str, str] = {
    "2026": "Wikipédia (sv e en, \"Fotbollsallsvenskan 2026\" e \"2026 Allsvenskan\"; a sueca cita a estatística da SvFF); a "
            "lista da RSSSF ainda não tem 2026",
}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2004": ["Örebro SK (8º) rebaixado pela federação: a comissão de licenças negou a licença da Allsvenskan de 2005 pela situação financeira do clube; o Assyriska FF subiu no lugar (Wikipédia)"],
    "1901": ["final: o AIK venceu o Örgryte IS 2 por W.O. no mesmo dia da semifinal (08/09/1901), como a Wikipédia sueca e a RSSSF dão"],
    "1905": ["IFK Sala x IF Norden de 18/06 anulado e jogado de novo em 09/07 (Wikipédia sueca); a mesma página dá o IFK Sala 0-14 IFK Köping (2ª eliminatória) também em 09/07, sem outra fonte"],
    "2000": ["rodada 21: o ogol põe os 7 jogos em 20/09, o dia do Örgryte x Elfsborg adiado da 19ª; a RSSSF dá de 20 a 26/09. Corrigidos pela RSSSF os dois que ficavam com dois jogos do mesmo clube no dia (Örgryte x Halmstad 24/09, Elfsborg x Västra Frölunda 25/09) e, desde 24/12/2026, mais 4 pelo transfermarkt, igual à RSSSF (SWE1-008); o Hammarby x AIK fica em 20/09 (ogol e RSSSF; o transfermarkt dá 21/09)"],
    "1998": ["Örgryte IS 0-1 AIK (1ª rodada) fica sem data (PE-54, decisão do Guilherme de 24/12/2026): o ogol dá 05/04/1998, a data da rodada, que está errada; o transfermarkt dá 11/06/1998 e a RSSSF, 12/06/1998, e não há uma 3ª fonte; as datas ficam na observação do jogo"],
    "1933/34": ["Malmö FF excluído depois de 13 rodadas por pagar os jogadores (regras do amadorismo); os resultados dele foram apagados e não estão na matriz: fica em 12º, sem números, e rebaixado (Wikipédia e RSSSF)"],
}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
IGNORA_OGOL: dict[str, str] = {}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
# clube excluído no meio da temporada com os resultados apagados (não estão na matriz): fica no fim, sem números e sem
# ajuste de pontos (a tabela da Wikipédia dá os jogos dele com 0 ponto; a RSSSF, zeros)
EXCLUIDO: dict[str, tuple[str, str]] = {
    "1933/34": ("Malmö FF", "excluído depois de 13 rodadas por pagar os jogadores; os resultados dele foram apagados "
                            "(Wikipédia e RSSSF)"),
}

COMPETICAO = {
    "slug": "swe-1", "nome": "Campeonato Sueco", "nome_curto": "Sueco", "tipo": "liga", "nivel": 1,
    "pais": "SWE", "pais_nome": "Suécia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Sueco", "menu_painel": "Suécia · 1ª divisão",
    "do_painel": "do Campeonato Sueco", "o_painel": "o Campeonato Sueco",
    "observacao": "Os 126 títulos que a federação (SvFF) reconhece: a copa Svenska Mästerskapet de 1896 a 1925 e a "
                  "Allsvenskan desde 1930/31 (com o play-off do título de 1982 a 1990 e a Mästerskapsserien em 1991 e "
                  "1992). As seis primeiras edições da Allsvenskan (1924/25 a 1929/30) não davam o título e entram como "
                  "não oficiais; não inclui a Svenska Serien (1910 a 1924).",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + ["2027"])}  # noqa: E501
LIGA = [t for t in TEMPORADAS if t not in COPA]


def pontos(t: str) -> tuple[int, int, int]:
    return TRES if "/" not in t and ano_inicio(t) >= 1990 else DOIS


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
        c = LINK_TEMPORADA.get((t, c), c)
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
                    if {j["m"], j["v"]} & {a, b}:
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
    for o in json.loads((DADOS / "ogol" / f"swe1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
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
        pl_po = PLACAR_PLAYOFF.get(str(o["id"]))
        if pl_po:
            o = dict(o, gols_mandante=pl_po[0], gols_visitante=pl_po[1])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        if mando:
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"data corrigida: {corr[3]}" if corr[0] else f"sem data: {corr[3]}"
        res.append({"data": o["data"], "hora": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""),
                                                                   (f"placar corrigido: {pl_po[4]}" if pl_po else ""))
                                                       if x) or None,
                    "pen": (pl_po[2], pl_po[3]) if pl_po and pl_po[2] is not None else None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    "regular": bool(r) or not (o["fase"] or ""),
                    "fase_fixa": ((FASE_PLAYOFF.get(o["fase"], "Desempate") if t in PLAYOFF else "Desempate")
                                  if (o["fase"] or "") in FASES_OGOL else None)})
    # datas do ogol x RSSSF (mesmo par e mesmo placar): com o mesmo dia e mês e outro ano, o ano do ogol está errado
    # (1926/27, 1943/44); as outras diferenças (muitas são a data da rodada na RSSSF) ficam, contadas no relatório
    rs = datas_rsssf(t)
    # transfermarkt (desde 1998; SWE1-008): a data dele vale quando é a mesma da RSSSF (o dia, não só a rodada) ou a do
    # football-data, e o ogol dá outra (o ogol põe o jogo adiado na data da rodada e erra o dia)
    tmj = tm_jogos(t)
    fdt = fd_cache().get(t, [])
    for j in res:
        if not j["data"] or j["gm"] is None or str(j["ogol"]["id"]) in CORRIGE_OGOL:
            continue
        cand = [x for x in rs if j["m"] in x[0] and j["v"] in x[1] and (x[2], x[3]) == (j["gm"], j["gv"])]
        c_tm = [x for x in tmj if (x["cm"], x["cv"], x["gm"], x["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])]
        if len(c_tm) == 1 and c_tm[0]["data"] and c_tm[0]["data"] != j["data"]:
            d_tm = c_tm[0]["data"]
            iguais = [f for f, ok in (("RSSSF", len(cand) == 1 and cand[0][4] == (d_tm,)),
                                      ("football-data", any((x["m"], x["v"], x["gm"], x["gv"], x["data"]) ==
                                                            (j["m"], j["v"], j["gm"], j["gv"], d_tm) for x in fdt))) if ok]
            if iguais:
                j["obs"] = "; ".join(x for x in (j["obs"], f"data do transfermarkt (igual à da {' e à do '.join(iguais)}); "
                                                           f"o ogol dá {j['data']}") if x)
                j["data_tm"], j["data"] = j["data"], d_tm
                continue
        if len(cand) != 1:
            continue
        ds = cand[0][4]
        if len(ds) > 1:   # D-228: rodada de vários dias na RSSSF ("[Apr 25-26]"), sem o dia de cada jogo: fica o dia do ogol
            j["intervalo_rs"] = ds
            if j["data"] not in ds:
                j["obs"] = "; ".join(x for x in (j["obs"], f"o ogol dá um dia fora do intervalo da RSSSF "
                                                           f"({data_entre(ds[0], ds[-1])}); fica a do ogol") if x)
            else:   # D-245 (26/12/2026): o dia do ogol, com a nota do intervalo (módulo comum intervalos.py)
                ivd = {"tipo": "intervalo", "ini": ds[0], "fim": ds[-1], "dias": list(ds), "incerto": False}
                j["obs"] = "; ".join(x for x in (j["obs"], intervalos.decidir(ivd, dia_fonte=j["data"], fonte="ogol")[1])
                                     if x)
        if j["data"] in ds:
            continue
        # data do ogol fora da temporada, com o mesmo dia e mês da RSSSF: o ano do ogol está errado
        fora = not ((f"{ano_inicio(t)}-06-15" <= j["data"] <= f"{ano_inicio(t) + 1}-07-31") if "/" in t else
                    (f"{ano_inicio(t)}-01-01" <= j["data"] <= f"{ano_inicio(t)}-12-31"))   # (ano civil desde 1959)
        if fora and len(ds) == 1 and ds[0][5:] == j["data"][5:]:
            j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"data da RSSSF; o ogol dá {j['data']} (ano errado)"
            j["data_ogol"], j["data"] = j["data"], ds[0]
            continue
        j["data_rs"] = ds[0] if len(ds) == 1 else f"{ds[0]} a {ds[-1]}"
    return res


def football_data() -> dict[str, list[dict]]:
    """football-data.co.uk "new" (SWE.csv), desde 2012: a temporada é o ano ("2012")."""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "SWE.csv"
    if not arq.exists():
        return res
    with open(arq, encoding="utf-8-sig") as f:
        for x in csv.DictReader(f):
            if not x.get("HG"):
                continue
            d, mth, y = x["Date"].split("/")
            data = f"{y if len(y) == 4 else '20' + y}-{mth}-{d}"
            res[x["Season"]].append({"data": data, "hora": x.get("Time") or None, "m": clubes.esd(x["Home"]),
                                     "v": clubes.esd(x["Away"]), "nm": x["Home"], "nv": x["Away"],
                                     "gm": int(x["HG"]), "gv": int(x["AG"])})
    return res


def carregar_espn() -> dict[str, list[dict]]:
    res = {}
    for arq in sorted((DADOS / "espn").glob("swe1_*.json")):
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


def campeoes_rsssf() -> dict[str, str]:
    """zwedchamp.html: a copa ("1912   Djurgårdens IF      0-0 2-2 3-1 Örgryte IS") e a Allsvenskan oficial ("1930/31 GAIS",
    "1983    IFK Göteborg        [regular season: AIK]"); as não oficiais (1924/25-1929/30) e a Svenska Serien ficam de
    fora."""
    t = _texto_html((DADOS / "rsssf" / "zwedchamp.html").read_bytes().decode("latin-1"))
    res = {}
    copa_ = t[t.find("Svenska Mästerskapet"):t.find("Number of titles 1896-1925")]
    for m in re.finditer(r"^(\d{4})\s+(\S.*?)\s{2,}", copa_, re.M):
        res[m.group(1)] = m.group(2).strip()
    liga = t[t.find("Allsvenskan - official tournaments"):t.find("Number of titles since 1930/31")]
    for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+(\S.*?)\s*(?:\[.*)?$", liga, re.M):
        res[m.group(1)] = m.group(2).strip()
    return res


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF: a página dela desde 1998 (zwed98.html ... zwed09.html, zwed2010.html ...); antes, o
    trecho de zwedhist.html entre "Allsvenskan <temporada>" e a seção seguinte de outra temporada."""
    a = ano_inicio(t)
    if "/" not in t and a >= 1998:
        nome = f"zwed{str(a)[-2:]}" if a < 2010 else f"zwed{a}"
        arq = DADOS / "rsssf" / f"{nome}.html"
        return (_texto_html(arq.read_bytes().decode("latin-1")), f"https://www.rsssf.org/tablesz/{nome}.html") \
            if arq.exists() else None
    txt = _texto_html((DADOS / "rsssf" / "zwedhist.html").read_bytes().decode("latin-1"))
    m = re.search(rf"^Allsvenskan {re.escape(t)}\s*$", txt, re.M)
    if not m:
        return None
    prox = re.search(r"^Allsvenskan \d{4}(?:/\d{2})?\s*$", txt[m.end():], re.M)
    return txt[m.start(): m.end() + prox.start()] if prox else txt[m.start():], "https://www.rsssf.org/tablesz/zwedhist.html"


# nomes curtos das páginas de temporada da RSSSF que o cadastro não reconhece sozinho
RSSSF_APELIDOS: dict[str, str] = {}
FIM_1A_DIVISAO = re.compile(r"^\s*(Superettan|Division 1|Division 2|Kvalsvenskan|Mdsterskapsserien|Mästerskapsserien|"
                            r"Relegation|Promotion|Playoff|Play-off|Qualification|Topscorers|Top scorers|Cup|SM-Slutspel)", re.I)


MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}


# o nome do mês, abreviado ou inteiro ("[Marek 30]" é autor de gol, não 30 de março)
NOME_MES = {**{m: m for m in MESES}, "January": "Jan", "February": "Feb", "March": "Mar", "April": "Apr", "June": "Jun",
            "July": "Jul", "August": "Aug", "September": "Sep", "Sept": "Sep", "October": "Oct", "November": "Nov",
            "December": "Dec"}


def datas_expr(expr: str, ano: int) -> tuple[str, ...] | None:
    """Datas de um cabeçalho da RSSSF: "Apr 8", "Apr 4,5", "Apr 26-28", "Aug 30-Sep 1", "Jun 18,21-23", "Jun 28; Jul 11,12"
    (RC5-129: antes só "Apr 8" era lido, e a rodada de dois dias ficava com a data da anterior). None quando não é data."""
    res, mes = [], None
    for parte in re.split(r"[;,]", expr):
        m = re.match(r"^\s*(?:([A-Z][a-z]+)\.?\s+)?(\d{1,2})(?:\s*-\s*(?:([A-Z][a-z]+)\.?\s+)?(\d{1,2}))?\s*$", parte)
        if not m or any(x and x not in NOME_MES for x in (m.group(1), m.group(3))):
            return None
        mes = MESES[NOME_MES[m.group(1)]] if m.group(1) else mes
        if mes is None:
            return None
        try:
            d1 = date(ano, mes, int(m.group(2)))
            if m.group(4):
                mes = MESES[NOME_MES[m.group(3)]] if m.group(3) else mes
                d2 = date(ano, mes, int(m.group(4)))
            else:
                d2 = d1
        except ValueError:
            return None
        if not timedelta(0) <= d2 - d1 <= timedelta(days=10):
            return None
        while d1 <= d2:
            res.append(d1.isoformat())
            d1 += timedelta(days=1)
    return tuple(res) or None


def data_entre(d1: str, d2: str) -> str:
    """D-228: "data entre 20 e 21/05", ou "data entre 30/11 e 01/12" quando o intervalo atravessa o mês (e com o ano, se
    atravessar o ano)."""
    return f"data entre {intervalos.dias_intervalo(d1, d2)}"   # (o texto do módulo comum: "9 e 10/08")


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, tuple[str, ...]]]:
    """Jogos com data na página da temporada da RSSSF (desde 1998): o cabeçalho da rodada ou do dia ("[Apr 2]", "Round 1
    [Apr 4,5]") e "Mandante  2-5 Visitante"; a data à direita do jogo ("Orgryte 0-1 AIK  [Jun 12]", o jogo adiado) vale
    para ele. A data é a tupla das datas possíveis (uma só quando a fonte dá o dia)."""
    if "/" in t or ano_inicio(t) < 1998:
        return []
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, datas = [], None
    for l in pg[0].split("\n"):
        if re.match(r"^\s*(\[|Round)", l):
            m = re.search(r"\[([^\]]+)\]", l)
            d = datas_expr(m.group(1), ano_inicio(t)) if m else None
            if d:
                datas = d
                continue
        m = re.match(r"^\s*(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)(?:\s{2,}|\t|\[|$)", l)
        if m and datas:
            dir_ = re.search(r"\[([A-Z][a-z]+\.? \d{1,2})\]", l[m.end(4):])
            d = (datas_expr(dir_.group(1), ano_inicio(t)) if dir_ else None) or datas
            res.append((nome_rs(m.group(1)), nome_rs(m.group(4)), int(m.group(2)), int(m.group(3)), d))
    return res


def tm_jogos(t: str) -> list[dict]:
    """Calendário do transfermarkt da temporada (desde 1998; transfermarkt/SE1_<ano>.json, de baixar.py tm), com as
    chaves dos clubes."""
    arq = DADOS / "transfermarkt" / f"SE1_{t}.json"
    if "/" in t or not arq.exists():
        return []
    res = []
    for x in json.loads(arq.read_text(encoding="utf-8")):
        m, v = clubes.esd(x["m"]), clubes.esd(x["v"])
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do transfermarkt sem cadastro: {x['m']} x {x['v']}")
        res.append(dict(x, cm=m, cv=v))
    return res


_FD: list = []


def fd_cache() -> dict[str, list[dict]]:
    if not _FD:
        _FD.append(football_data())
    return _FD[0]


def nome_rs_1(s: str) -> str | None:
    return RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(s)


def nome_rs(s: str) -> set:
    c = RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(s)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """Notas "X awd Y" da página da temporada da RSSSF (desde 1998): jogos decididos fora de campo."""
    if "/" in t or ano_inicio(t) < 1998:
        return []
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res = []
    for l in pg[0].split("\n"):
        m = re.match(r"^\s*(\S.*?)\s+awd\s+(\S.*?)(?:\s{2,}|\t|\[|$)(.*)", l)
        if m:
            res.append((nome_rs(m.group(1)), nome_rs(m.group(2)), m.group(3).strip()))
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
# linha de tabela da RSSSF da Suécia: "GAIS.........................22  17  4  1   63-16   38  (+47)" (zwedhist, sem a
# posição) e " 1.Malmö FF                30  21  5  4  67-26  68" (páginas de temporada, com a posição)
LINHA_TAB = re.compile(r"^\s*(?:(\d+)\.\s*)?(\S.*?[^\s.])[.\s]+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*[:-]\s*(\d+)\s+(-?\d+)"
                       r"(?:\s.*)?$")


def tabela_rsssf(t: str) -> tuple[list[dict], str] | None:
    """A primeira tabela da temporada na RSSSF (a da Allsvenskan; a Mästerskapsserien, a Kvalsvenskan e as divisões de
    baixo vêm depois)."""
    pg = pagina_rsssf(t)
    if not pg:
        return None
    linhas = []
    for l in pg[0].split("\n"):
        m = LINHA_TAB.match(l.replace("\t", " "))
        if m:
            pos, nome, j, v, e, d, gp, gc, p = m.groups()
            linhas.append({"posicao": int(pos) if pos else len(linhas) + 1, "nome": nome.strip(" ."), "jogos": int(j),
                           "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                           "gols_contra": int(gc), "pontos": int(p)})
        elif linhas and l.strip() and not re.match(r"^[-_=\s]+$", l):   # (" - - - -": a zona do play-off)
            break
    return (linhas, pg[1]) if linhas else None


def sem_cadastro(t: str, tbs: list[dict]) -> None:
    for tb in tbs:
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")


def fora_do_campeonato(tb: dict) -> bool:
    """Tabela de outra competição no mesmo artigo: a 2ª divisão (First League, 2. Liga), a 3ª (Regionalliga, Landesliga),
    o grupo com a 2ª divisão (a Kvalsvenskan de 1991 e 1992) e os play-offs de acesso e rebaixamento."""
    return bool(re.search(r"(?i)second league|first league|2\. liga|erste liga|regionalliga|regional league|middle play|mittleres|"
                          r"promotion|landesliga|tauernliga|staatsliga b|\bliga b\b|kvalsvenskan|superettan|division 1|division 2|"
                          r"qualification|relegation play|allsvenskan play-?offs",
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
            wo_nota = WO_NOTA.get((t, j["m"], j["v"]))
            if wo_nota and not j["wo"]:
                r = fora_de_campo.ler(nota)
                if not r or r["tipo"] != "awd":
                    raise SystemExit(f"{t}: WO_NOTA sem a nota de W.O. na matriz: {j['m']} x {j['v']}")
                obs = "; ".join(x for x in (fora_de_campo.observacao(dict(r, placar_campo=wo_nota[1]), vencedor=wo_nota[0])
                                            + f" ({wo_nota[2]})", obs) if x)
                USADOS_WO_NOTA.add((t, j["m"], j["v"]))
            js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": "Liga",
                       "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                       "fonte_id": None, "especial": "awd" if j["wo"] or wo_nota else None, "pen": j["pen"],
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


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). Em 1991 e 1992 a
# Mästerskapsserien (os 6 primeiros) é o grupo do título; a Kvalsvenskan (com a 2ª divisão) fica fora do pacote
FASES_WIKI = [("mästerskapsserien", ("Grupo do título", None)), ("masterskapsserien", ("Grupo do título", None)),
              ("championship", ("Grupo do título", None)), ("first stage", ("Primeira fase", None)),
              ("regular season", ("Primeira fase", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
LINK_TEMPORADA: dict[tuple, str] = {}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {}
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {}
USADOS_MATRIZ: set = set()
USADOS_WO_NOTA: set = set()
DATAS_FINAL: dict[str, tuple] = {}
ANULADOS_CLUBE: dict[str, tuple] = {}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
MATRIZ_COM_DATAS_OGOL: set = set()
LEVA_SO_DO_GRUPO: set = set()
# temporada com fases cuja classificação final é a tabela publicada da última fase (D-74; SWE1-002): os clubes dela com os
# números dessa tabela (e o bônus da 1ª fase em ajuste_pontos); os eliminados antes, com os da 1ª fase
ULTIMA_FASE: dict[str, tuple] = {"1991": ("Grupo do título",), "1992": ("Grupo do título",)}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {
    "1991": "levados da 1ª fase para a Mästerskapsserien (a metade dos pontos da 1ª fase, arredondada para cima; Wikipédia "
            "sueca e inglesa)",
    "1992": "levados da 1ª fase para a Mästerskapsserien (a metade dos pontos da 1ª fase, arredondada para cima; Wikipédia "
            "sueca e inglesa)",
}


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    return [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
            and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
            and not re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))]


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
    final = next((tb for tb in W["tbs"] if re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))), None)
    if final:
        ordem = [x["clube"] for x in final["ativos"] or final["times"]]
        fonte_ordem = "Wikipédia (classificação final, depois dos confrontos de colocação)"
    else:
        ordem = [x["clube"] for nome in ("Grupo do título", "Segunda fase", "Grupo de rebaixamento") for e in etapas
                 if e["fase"] == nome for x in e["tb"]["ativos"]]
        ordem += [x["clube"] for e in etapas for x in e["tb"]["ativos"] if x["clube"] not in ordem]
        fonte_ordem = "Wikipédia (grupo do título, depois o de rebaixamento)"
    if t == "2000/01":
        formato = ("primeira fase em dois grupos de 8 (turno e returno); segunda fase com 12 clubes (turno e returno), que dá "
                   "a classificação final; os outros ficam pela posição nos grupos")
    elif t == "2001/02":
        formato = ("primeira fase com 12 clubes (três turnos); depois, o grupo do título e o de rebaixamento (turno único), "
                   "somando os pontos da primeira fase")
    elif t == "1970":
        formato = ("dois grupos de 8 (turno e returno); depois, confrontos de ida e volta entre os clubes da mesma posição "
                   "nos dois grupos (os primeiros na final); campeonato de primavera, na passagem para o calendário de "
                   "outono-primavera; os números da classificação são os da fase de grupos")
    else:
        formato = ("dois grupos regionais (Leste e Oeste) em turno e returno; depois, o grupo do título e o de rebaixamento "
                   "em turno e returno")
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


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
            quartas = any(j["fase"] == "Play-off · Quartas de final" for j in fixos)
            formato += ((f"; depois, o play-off do título entre os {8 if quartas else 4} primeiros ("
                         + ("quartas, " if quartas else "") + "semifinais e final em ida e volta), que dá o campeão")
                        if t in PLAYOFF else "; desempate em jogo extra")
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
    elif len(grupos_tb) == 2:   # 2002/03 e 2003/04: os grupos somam os pontos da fase regular (sem dividir ao meio)
        formato = ("fase regular em turno e returno; grupos do título e de rebaixamento (6 clubes cada) em turno e "
                   "returno, somando os pontos da fase regular")
    else:   # 1991 e 1992: a Mästerskapsserien, com a metade dos pontos da 1ª fase
        formato = (f"1ª fase em turno e returno; a Mästerskapsserien ({len(grupos_tb[0]['ativos'])} clubes) em turno e "
                   "returno, com a metade dos pontos da 1ª fase, dá o título; os outros vão à Kvalsvenskan com a 2ª "
                   "divisão (fora do pacote)")
    if fixos:
        formato += "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """zwedtops.html: "1925 Filip Johansson, IFK Göteborg        39" (o ano final da temporada: 1925 = 1924/25); empate na
    linha seguinte, sem o ano. Só a Allsvenskan (a copa não tem lista)."""
    res, t = [], None
    por_fim = {str(ano_fim(x)): x for x in LIGA}
    texto = _texto_html((DADOS / "rsssf" / "zwedtops.html").read_bytes().decode("latin-1"))
    for l in texto.split("\n"):
        m = re.match(r"^(\d{4})?\s+(\S[^,]*?),\s*(\S.*?)\s+(\d+)\s*$", l)
        if not m:
            if l.strip():
                t = None
            continue
        if m.group(1):
            t = por_fim.get(m.group(1))
        if t is None or t in ARTILHEIRO_CERTO:
            continue
        nome = re.sub(r"\s+", " ", m.group(2)).strip()
        c = clubes.esd(m.group(3))
        if c is None:
            ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da RSSSF: {nome} ({m.group(3)})")
        res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(nome, nome), "clube": clubes.exibicao(c) if c else None,
                    "gols": int(m.group(4)), "fonte": "RSSSF (tablesz/zwedtops.html)"})
    for t, lista in ARTILHEIRO_CERTO.items():
        for jogador, clube, gols in lista:
            res.append({"temporada": t, "jogador": jogador, "clube": clube, "gols": gols,
                        "fonte": "Wikipédia (sv e en)"})
        ocorr[t].append(f"artilheiro: {', '.join(f'{a} ({b}), {g}' for a, b, g in lista)}, pela {ARTILHEIRO_FONTE[t]}")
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
    ogol = {t: carregar_ogol(t) for t in LIGA + ["2027"] if t >= OGOL_DESDE
            and (DADOS / "ogol" / f"swe1_{t.replace('/', '-')}.json").exists()}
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
    if "2027" in ogol:
        clubes_de["2027"] = {c for j in ogol["2027"] for c in (j["m"], j["v"])}
    for t, lista in EXTRAS_OGOL.items():
        for d, m, v, gm, gv, fase, obs, fonte in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": None, "regular": False,
                            "fase_fixa": fase})

    mapa_espn = votar_espn(ogol, espn)

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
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
        trs = tabela_rsssf(t)   # a RSSSF tem a tabela de todas as temporadas (páginas da década e da temporada)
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
            # ---- mando trocado pelo ogol (HUN1-007): o jogo do ogol que não está na matriz da Wikipédia e cujo par invertido
            # está, com os mesmos gols de cada clube (ou o mesmo placar escrito), fica com o mando da matriz
            for par in dict.fromkeys(frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"):   # na ordem dos jogos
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
            ano_rs = [j for j in jogos if j.get("data_ogol")]
            if ano_rs:
                ocorr[t].append(f"{len(ano_rs)} datas do ogol com o ano errado, corrigidas pela RSSSF (mesmo dia e mês; ex.: "
                                f"{ano_rs[0]['m']} x {ano_rs[0]['v']}, {ano_rs[0]['data_ogol']} -> {ano_rs[0]['data']})")
            por_tm = sorted((j for j in jogos if j.get("data_tm")), key=lambda j: j["data"])
            if por_tm:
                ocorr[t].append(f"{len(por_tm)} datas do ogol corrigidas pelo transfermarkt, iguais às da RSSSF ou do "
                                f"football-data (SWE1-008): " + "; ".join(f"{j['m']} x {j['v']}, {j['data_tm']} -> {j['data']}"
                                                                          for j in por_tm[:8])
                                + (f"; e mais {len(por_tm) - 8}" if len(por_tm) > 8 else ""))
            outra = [j for j in jogos if j.get("data_rs")]
            if outra:
                ocorr[t].append(f"{len(outra)} datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data "
                                f"da rodada; ex.: {outra[0]['m']} x {outra[0]['v']}, ogol {outra[0]['data']}, RSSSF "
                                f"{outra[0]['data_rs']})")
            iv = [j for j in jogos if j.get("intervalo_rs")]
            if iv:
                fora_iv = sum(1 for j in iv if j["data"] not in j["intervalo_rs"])
                ocorr[t].append(f"{len(iv)} jogos de rodadas de vários dias na RSSSF (\"[Apr 25-26]\"), sem o dia de cada jogo: "
                                f"fica o dia do ogol, com \"data entre ... (a página dá só o intervalo; dia do ogol)\" (D-245); {fora_iv} fora "
                                f"do intervalo")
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
                if not j["fase"].startswith("Play-off"):   # (o play-off do título não está na matriz da liga)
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

        # ---- matriz da Wikipédia (antes do ogol) com o placar invertido num jogo: inverte só quando, com isso, os dois
        # clubes passam a fechar exatamente com as duas tabelas publicadas (a da Wikipédia e a da RSSSF), que concordam
        # entre si; não há outra fonte jogo a jogo (como no tch-1)
        if not era_ogol:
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
                    elif not e["fase"].startswith("Grupo") and (t, x["clube"]) not in PONTOS_OFICIAIS                             and (t, x["clube"]) not in PUNICAO_DEVOLVIDA:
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
            n_esp = None if e.get("acumula") else sum(pub_wiki(x, pts)[0] for x in tb["ativos"]) // 2   # pela tabela publicada
            if n_esp is not None and len(e["jogos"]) != n_esp:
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
            # depois, os eliminados pela fase alcançada (semifinal, depois quartas) e, na mesma fase, pela ordem da liga (os
            # pontos da campanha são os da liga: D-02 e D-94 B, SWE1-004); depois o resto da liga
            semi = {c for j in jogos if j["fase"] == "Play-off · Semifinal" for c in (j["m"], j["v"])} - par
            quartas = {c for j in jogos if j["fase"] == "Play-off · Quartas de final" for c in (j["m"], j["v"])} - par - semi
            ordem = ([camp_p, vice_p] + [c for c in ordem if c in semi] + [c for c in ordem if c in quartas]
                     + [c for c in ordem if c not in par | semi | quartas])
            ocorr[t].append(f"play-off do título: {camp_p} campeão e {vice_p} vice (a liga: {etapas[0]['tb']['ativos'][0]['clube']} "
                            f"em 1º); a classificação traz os dois em 1º e 2º, depois os eliminados nas semifinais e nas "
                            f"quartas (na mesma fase, pela ordem da liga) e o resto pela ordem da liga (D-02 e D-94)")
        # (os jogos do play-off ficam fora dos números da classificação: são os da liga)
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Campeonato nacional"))]
        if t in ULTIMA_FASE:   # a tabela publicada da última fase (D-74); os eliminados antes, com os jogos da 1ª fase
            numeros = calcular([j for j in todos if j["fase"] in ("Primeira fase", "Fase regular")], pts)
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
        prox = LIGA[LIGA.index(t) + 1] if t != LIGA[-1] else "2027"
        for c, (pos_, motivo) in POSICAO_OFICIAL.get(t, {}).items():   # posição oficial fora da ordem da tabela
            ordem.remove(c)
            ordem.insert(pos_ - 1, c)
            ocorr[t].append(f"{c} em {pos_}º: {motivo}")
        if prox not in clubes_de:   # a temporada seguinte ainda não tem jogos (2027): a marca da Wikipédia
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if x["status"] in ("R", "REL") or x["resultado"] in ("R", "REL")}
            rebaixados |= REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]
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
                       if x["status"] in ("R", "REL") or x["resultado"] in ("R", "REL")}
            if marca_w and marca_w != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                                f"({', '.join(sorted(marca_w))})")
        campeao = ordem[0]
        nome_rs = camp_rs.get(t)
        if nome_rs and CAMPEAO_RSSSF.get(nome_rs, clubes.esd(nome_rs)) != campeao:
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
                if PUBLICADOS_CONFIRMADOS[t][2:] == ("resultados",):
                    obs.append(f"vitórias, empates, derrotas e pontos da tabela publicada ({PUBLICADOS_CONFIRMADOS[t][1]}); "
                               f"os jogos da matriz somam {v_}-{e_}-{d_}")
                    j_, v_, e_, d_ = pub_wiki(x_, pts)[:4]
                else:
                    obs.append(f"números da tabela publicada ({PUBLICADOS_CONFIRMADOS[t][1]}); os jogos da matriz somam {j_} "
                               f"jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                    j_, v_, e_, d_, gp, gc = pub_wiki(x_, pts)[:6]
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, 0
            if est["numeros"] == "publicados":
                obs.append("números do grupo pela tabela publicada (sem os jogos), mais os do mata-mata")
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if EXCLUIDO.get(t, ("",))[0] == c:   # (SWE1-014) os jogos apagados, pela tabela da Wikipédia
                x_ = next(x for e in etapas for x in e["tb"]["ativos"] if x["clube"] == c)
                q_ = pub_wiki(x_, pts)
                obs.append(f"{q_[0]} jogos ({q_[1]}-{q_[2]}-{q_[3]}, {q_[4]}-{q_[5]} gols) apagados com a exclusão "
                           f"(Wikipédia inglesa e sueca; a RSSSF dá zeros)")
            if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] == c:
                obs.append(EXCLUI_CLUBE[t][1])
            if (t, c) in NAO_REBAIXADOS:   # saiu da liga sem cair (D-18)
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            if c in REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]:
                obs.append(REBAIXADOS_SEM_SEGUINTE[t][1])
            if c in POSICAO_OFICIAL.get(t, {}):
                obs.append(POSICAO_OFICIAL[t][c][1])
            if t in VAGA_VENDIDA and c == VAGA_VENDIDA[t][0]:
                obs.append(f"linha oficial: soma os 17 jogos do {VAGA_VENDIDA[t][1]} (rodadas 1 a 17), que lhe vendeu a vaga; "
                           f"nos jogos, cada um com o seu clube (D-70)")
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
                hora_f = fuso.hora_local(x["data"], x["hora"], "football-data", "swe-1")
                if fuso.mudou_dia(x["data"], x["hora"], "football-data", "swe-1"):
                    ocorr[t].append(f"hora do football-data que passa da meia-noite no horário de Estocolmo: "
                                    f"{j['m']} x {j['v']} ({x['data']} {x['hora']} no Reino Unido)")
            hora = hora_e or hora_o or hora_f
            contar_hora(hora_e, hora_o, hora_f)
            fontes = [j["fonte"]] + (["football-data"] if x else []) + (["ESPN"] if e else [])
            ids = ([j["fonte_id"]] if j["fonte_id"] else []) + ([f"espn:{e['id']}"] if e else [])
            obs = j["obs"]
            if j.get("pen") and j["fase"] == "Liga":   # (no play-off do título os pênaltis só decidem quem passa)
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
            # 1991 e 1992 (SWE1-003): na 1ª fase só o ajuste da tabela dela (o bônus da Mästerskapsserien só vale no grupo do
            # título); depois, as rodadas da Mästerskapsserien (19 a 28), só com os 6 clubes dela, a partir do bônus
            aj_r = ({x["clube"]: x["ajuste"] for x in e0["tb"]["ativos"] if x["ajuste"]} if t in MASTERSKAPSSERIEN
                    else ajuste)
            for r in sorted({j["rodada"] for j in jogos}):
                ate = [j for j in jogos if j["rodada"] <= r]
                parcial = calcular(ate, pts)
                for pos, c in enumerate(ordenar(parcial, aj_r, e0["criterio"], ate, pts), 1):
                    jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos,
                        "pontos": p + b + aj_r.get(c, 0), "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_,
                        "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})
            eg = next((e for e in etapas if e["fase"] == "Grupo do título"), None) if t in MASTERSKAPSSERIEN else None
            gj = [j for j in jogos_r if j["fase"] == "Grupo do título"]
            if eg and gj and all(j["rodada"] for j in gj):
                ini_r = max(j["rodada"] for j in jogos)
                aj_g = {x["clube"]: x["ajuste"] or 0 for x in eg["tb"]["ativos"]}
                for r in sorted({j["rodada"] for j in gj}):
                    ate = [j for j in gj if j["rodada"] <= r]
                    parcial = calcular(ate, pts)
                    for pos, c in enumerate(ordenar(parcial, aj_g, eg["criterio"], ate, pts), 1):
                        jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                        tab["classificacao_rodada"].append({
                            "temporada": t, "rodada": ini_r + r, "clube": clubes.exibicao(c), "posicao": pos,
                            "pontos": p + b + aj_g.get(c, 0), "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_,
                            "gols_pro": gp, "gols_contra": gc, "zona": "titulo" if pos == 1 else "meio"})
            jogos = jogos_r

        # ---- edição, fases, conferência
        pun = "; ".join(f"{c} {v:+d} pontos" for c, v in punicao.items())
        # (1991 e 1992: a Mästerskapsserien começa com a metade dos pontos da 1ª fase)
        metade = t in MASTERSKAPSSERIEN
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            f"pontos de bônus {BONUS.get(t, '')} (em ajuste_pontos): "
            + "; ".join(f"{c} {v}" for c, v in bonus.items()) if bonus else "",
            "pontos oficiais da RSSSF e do magyarfutball: " + "; ".join(f"{c}, {pt} ({m})" for (t_, c), (pt, m)
                                                                           in PONTOS_OFICIAIS.items() if t_ == t)
            if any(t_ == t for t_, _ in PONTOS_OFICIAIS) else "",
            "; ".join(f"{c}: {m}" for (t_, c), m in PUNICAO_DEVOLVIDA.items() if t_ == t),
            DIVERGENCIAS.get(t, ""),
            "pontos da fase regular divididos ao meio no início dos grupos finais (a diferença fica em ajuste_pontos)"
            if metade and t not in BONUS else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
        ) if x]
        if t in NAO_OFICIAIS:   # 1924/25-1929/30: a Allsvenskan ainda não dava o título (RSSSF, SvFF)
            obs_ed.insert(0, "edição não oficial: a Allsvenskan só passou a dar o título de campeão sueco em 1930/31 (até 1925 "
                             "o título era da copa Svenska Mästerskapet; de 1926 a 1930 não houve campeão sueco)")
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
            "observacao": "; ".join(obs_ed) or None, "oficial": "não" if t in NAO_OFICIAIS else None})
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
            ida_volta = f.startswith("Play-off") or f == "Final"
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
        for tipo, txt in (("dia", "passa da meia-noite no horário de Estocolmo"),
                          ("fora", "cai antes das 08:00 ou depois das 22:59 no horário local")):
            js_m = MARCAS.get((t, tipo), [])
            if js_m:
                ocorr[t].append(f"hora do ogol que {txt} (a marca de hora desconhecida do ogol), fica sem hora: "
                                + (f"{len(js_m)} jogos" if len(js_m) > 5 else "; ".join(js_m)))
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes, clubes.exibicao(campeao),
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {clubes.exibicao(campeao)}", flush=True)

    linhas_rel += montar_copa(tab, nomes, ocorr, camp_rs)   # a copa de 1896 a 1925
    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    if set(WO_NOTA) - USADOS_WO_NOTA:
        raise SystemExit(f"WO_NOTA sem o jogo: {sorted(set(WO_NOTA) - USADOS_WO_NOTA)}")
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join(f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items()))})
    tab["paises"] = [{"codigo": "SWE", "nome": "Suécia", "confederacao": "UEFA"}]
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


# ------------------------------------------------------------------ copa (1896-1925)
FASE_COPA = {"Kvalomgång": "Eliminatória", "Slutomgång": "Fase principal", "Kvartsfinaler": "Quartas de final",
             "Semifinaler": "Semifinal", "Final": "Final"}
ORDEM_COPA = ["Eliminatória", "1ª eliminatória", "2ª eliminatória", "3ª eliminatória", "4ª eliminatória", "Fase principal",
              "Quartas de final", "Semifinal", "Final"]


def fase_copa(s: str) -> str:
    m = re.match(r"Kvalomgång (\d)", s)
    if m:
        return f"{m.group(1)}ª eliminatória"
    if s not in FASE_COPA:
        raise SystemExit(f"fase da copa sem tradução: {s!r}")
    return FASE_COPA[s]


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


# jogo da copa anulado e jogado de novo: (ano, mandante, visitante, data) -> motivo
COPA_ANULADOS: dict[tuple, str] = {
    ("1905", "IFK Sala", "IF Norden", "1905-06-18"): "o jogo de 18/06 foi anulado (\"förklarades ogiltig\", Wikipédia sueca) e jogado de novo em 09/07",
    # SWE1-011: "Resultatet efter förlängningen mellan Gefle IF och IK Stjärnan ogiltigförklarades ... Matchen spelades om
    # senare" (o IK Stjärnan é o Sandvikens AIK: link da página)
    ("1905", "Gefle IF", "Sandvikens AIK", "1905-08-27"): "o resultado depois da prorrogação foi anulado (\"ogiltigförklarades\", "
                                                         "Wikipédia sueca: não estava claro se devia haver prorrogação) e o "
                                                         "jogo foi repetido em 10/09",
}
# jogo da copa que fica de fora: (ano, mandante, visitante, data) -> motivo
COPA_FORA: dict[tuple, str] = {
    # PE-52 (decisão do Guilherme, 24/12/2026; SWE1-012): a chave de 1915 tem "[[IF Sleipner]] 1 - 3 [[IFK Stockholm]]" na
    # Kvalomgång 1, mas a ficha copia a do IK Sleipner 1-3 IFK Stockholm de 06/09/1914 (o mesmo dia, placar e local)
    ("1915", "IK Sleipner", "IFK Stockholm", "1915-09-06"): "a ficha copia a do IK Sleipner 1-3 IFK Stockholm de 06/09/1914, "
                                                            "com o mesmo dia, placar e local (Norrköping); em 1915 o IK "
                                                            "Sleipner jogou a 2ª eliminatória e o IFK Stockholm caiu em "
                                                            "08/08 (PE-52)",
}
# observação de um jogo da copa, pela nota da página sueca: (ano, mandante, visitante, data) -> texto
COPA_OBS: dict[tuple, str] = {
    # SWE1-015: "IK Vikingen lämnade planen och matchen efter 60 minuter i protest mot det tredje målet"
    ("1905", "Örgryte IS", "IK Vikingen", "1905-07-20"): "o IK Vikingen saiu de campo aos 60 min, em protesto contra o 3º gol; "
                                                         "vale o 3-0 (Wikipédia sueca)",
}


def montar_copa(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict) -> list[tuple]:
    """A copa Svenska Mästerskapet de 1896 a 1925 (o título dessas temporadas), pela Wikipédia em sueco: edições de
    mata-mata, com a classificação como no ger-1 antes da Bundesliga (campeão, vice, depois a fase alcançada e a campanha)."""
    linhas = []
    usados_fora: set = set()
    for t in COPA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        url = f"https://sv.wikipedia.org/wiki/{wiki_sv_titulo(t).replace(' ', '_')}"
        jogos = []
        for x in copa.ler(DADOS / "wikipedia-sv" / f"{wiki_sv_titulo(t)}.wiki", int(t)):
            if not (x["am"] or x["nm"]) or not (x["av"] or x["nv"]):
                outro = x["nm"] or x["nv"]
                ocorr[t].append(f"{fase_copa(x['fase_sv']).lower()}: {outro} passou sem adversário (o adversário desistiu); "
                                f"sem jogo no pacote")
                continue
            m = clubes.link(x["am"], x["nm"]) or clubes.esd(x["nm"])
            v = clubes.link(x["av"], x["nv"]) or clubes.esd(x["nv"])
            if m is None or v is None:
                raise SystemExit(f"{t}: clube da copa sem cadastro: {x['am']} / {x['nm']} x {x['av']} / {x['nv']}")
            fora = COPA_FORA.get((t, m, v, x["data"]))
            if fora:
                usados_fora.add((t, m, v, x["data"]))
                ocorr[t].append(f"{fase_copa(x['fase_sv']).lower()}: {x['nm']} {x['gm']}-{x['gv']} {x['nv']} "
                                f"({x['data']}) fica de fora: {fora}")
                continue
            nomes[m][f"wikipedia-sv:{x['nm']}"].add(t)
            nomes[v][f"wikipedia-sv:{x['nv']}"].add(t)
            anul = COPA_ANULADOS.get((t, m, v, x["data"]))
            jogos.append({**x, "m": m, "v": v, "fase": fase_copa(x["fase_sv"]), "especial": "n/p" if anul else None,
                          "extra": False, **({"obs_wo": f"jogo anulado ({x['gm']}-{x['gv']}): {anul}", "gm": None, "gv": None}
                                           if anul else {})})
        # jogo de desempate: o mesmo par de novo na mesma fase (o anterior empatou)
        vistos, anulados = set(), {}
        for j in jogos:
            k = (j["fase"], frozenset((j["m"], j["v"])))
            if k in anulados and j["especial"] != "n/p":   # o jogo repetido depois do anulado
                j["repete"] = anulados.pop(k)
            j["extra"] = k in vistos and j["especial"] != "n/p"
            if j["especial"] != "n/p":
                vistos.add(k)
            elif (t, j["m"], j["v"], j["data"]) in COPA_ANULADOS:
                anulados[k] = j["data"]
        # W.O. e jogo sem placar: o vencedor é quem joga a fase seguinte (a marca "w.o." da página às vezes fica no clube
        # que desistiu); na final, o campeão da lista da RSSSF
        campeao = clubes.esd(camp_rs[t]) if t in camp_rs else None
        if t in camp_rs and campeao is None:
            raise SystemExit(f"{t}: campeão da RSSSF sem cadastro: {camp_rs[t]}")
        for j in jogos:
            if j["gm"] is not None or j["especial"] == "n/p":
                continue
            if j["wo"] == "dois":
                j["especial"] = "n/p"
                j["obs_wo"] = "não disputado: os dois clubes desistiram"
                continue
            k = ORDEM_COPA.index(j["fase"])
            depois = {c for y in jogos if ORDEM_COPA.index(y["fase"]) > k for c in (y["m"], y["v"])}
            venc = [c for c in (j["m"], j["v"]) if c in depois] or ([campeao] if j["fase"] == "Final" else [])
            if len(venc) != 1:
                j["especial"] = "n/p"
                j["obs_wo"] = "não disputado (nenhum dos dois segue na copa)"
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['fase'].lower()}): sem placar e sem vencedor nas fases seguintes; n/p")
                continue
            j["especial"], j["vencedor"] = "wo", venc[0]
            j["obs_wo"] = f"vitória de {clubes.exibicao(venc[0])} sem jogo (W.O.: o adversário desistiu)"
        finais = [j for j in jogos if j["fase"] == "Final"]
        ult = finais[-1] if finais else None

        def vencedor(j):
            if j.get("vencedor"):
                return j["vencedor"]
            if j["gm"] is None or j["gm"] == j["gv"]:
                return None
            return j["m"] if j["gm"] > j["gv"] else j["v"]
        venc_final = vencedor(ult) if ult else None
        if campeao != venc_final:
            ocorr[t].append(f"campeão da lista da RSSSF ({campeao}) diferente do vencedor da final lida ({venc_final})")
        vice = next((c for c in (ult["m"], ult["v"]) if c != campeao), None) if ult else None
        calc = calcular_copa(jogos)
        prof = defaultdict(int)
        for j in jogos:
            for c in (j["m"], j["v"]):
                prof[c] = max(prof[c], ORDEM_COPA.index(j["fase"]))
        ordem = sorted(prof, key=lambda c: (c != campeao, c != vice, -prof[c], -calc[c][6], -(calc[c][4] - calc[c][5]),
                                            -calc[c][4], clubes.exibicao(c)))
        for pos, c in enumerate(ordem, 1):
            x = calc[c]
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": x[0], "vitorias": x[1], "empates": x[2],
                "derrotas": x[3], "gols_pro": x[4], "gols_contra": x[5], "pontos": x[6], "ajuste_pontos": 0,
                "situacao": "campeao" if c == campeao else None,
                "fonte": "Wikipédia (sv) e RSSSF (copa; campeão oficial em 1º, vice em 2º, depois a fase alcançada)",
                "observacao": f"parou em: {ORDEM_COPA[prof[c]]}" if c not in (campeao, vice) else None})
        fases_ed = list(dict.fromkeys(j["fase"] for j in sorted(jogos, key=lambda j: ORDEM_COPA.index(j["fase"]))))
        for k, f in enumerate(fases_ed, 1):
            tab["fases"].append({"temporada": t, "ordem": k, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                                 "formato_serie": "jogo_unico", "criterio": "jogo único; empate, prorrogação e novo jogo"})
        jogos.sort(key=lambda j: (ORDEM_COPA.index(j["fase"]), j["data"] or "9999", j["extra"], j["m"]))
        gols_ano = autor_ano = 0
        for i, j in enumerate(jogos, 1):
            pid = f"{t}-{i:04d}"
            obs = [x for x in (j.get("obs_wo"), "jogo de desempate (o anterior empatou)" if j["extra"] else "",
                               f"jogo repetido (o de {j['repete'][8:]}/{j['repete'][5:7]} foi anulado)" if j.get("repete") else "",
                               "prorrogação" if j["prorrogacao"] else "", COPA_OBS.get((t, j["m"], j["v"], j["data"]), ""))
                   if x]
            estadio, _, cidade = (j["arena"] or "").rpartition(",")
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": None, "rodada": None, "data": j["data"], "hora": None,
                "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": None, "penaltis_visitante": None,
                "resultado_especial": j["especial"], "estadio": estadio.strip() or None, "cidade": cidade.strip() or None,
                "publico": j["publico"], "fonte": "Wikipédia (sv)", "fonte_id": None, "gols_texto": None,
                "observacao": "; ".join(obs) or None, "arbitro": j["arbitro"], "_derrota_dois": False})
            if j["gm"] is not None:
                gols_ano += j["gm"] + j["gv"]
                if (len(j["gols"][0]), len(j["gols"][1])) == (j["gm"], j["gv"]) and j["gm"] + j["gv"]:
                    for c, lista in zip((j["m"], j["v"]), j["gols"]):
                        for nome, mi, ac, tipo in lista:
                            tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                                "acrescimo": ac, "tipo": tipo, "fonte": "Wikipédia (sv)"})
                    autor_ano += j["gm"] + j["gv"]
                elif j["gols"][0] or j["gols"][1]:
                    ocorr[t].append(f"autores da Wikipédia não batem com o placar: {j['m']} {j['gm']}-{j['gv']} {j['v']}")
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": int(t), "ano_fim": int(t), "nome_oficial": "Svenska Mästerskapet",
            "num_clubes": len(ordem), "pontos_vitoria": 2, "pontos_empate": None, "pontos_derrota": None,
            "formato": "copa em mata-mata (jogo único; empate, prorrogação e novo jogo)",
            "campeao": clubes.exibicao(campeao) if campeao else None, "vice": clubes.exibicao(vice) if vice else None,
            "co_campeao": None, "fontes": "Wikipédia (sv) + RSSSF", "observacao": None, "oficial": None})
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": None, "tabelas_conferidas": 0,
                                   "tabelas_divergentes": 0, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao) if campeao else '—'}; lista da RSSSF: "
                                                 f"{camp_rs.get(t, '—')}"})
        linhas.append((t, len(ordem), len(jogos), gols_ano, autor_ano, 0, 0, clubes.exibicao(campeao) if campeao else "—", ""))
        print(f"{t}: copa, {len(jogos)} jogos, {len(ordem)} clubes, campeão {campeao}", flush=True)
    if set(COPA_FORA) - usados_fora:
        raise SystemExit(f"COPA_FORA sem o jogo na página: {sorted(set(COPA_FORA) - usados_fora)}")
    return linhas


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Sueco — coleta de dados", "",
        "Gerado por `python coleta/swe-1/importar.py`. Pacote em `data/coleta/swe-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}: os 126 títulos que a federação (SvFF) reconhece, como a lista da RSSSF — a copa "
        "Svenska Mästerskapet de 1896 a 1925 (30) e a Allsvenskan de 1930/31 a 2026 (96) — mais as seis primeiras edições "
        "da Allsvenskan (1924/25 a 1929/30), que não davam o título (não oficiais). Ficam de fora a Svenska Serien (1910 a "
        "1924), a Kvalsvenskan de 1991 e 1992 e 2027.", "",
        f"**Total:** {jogos} jogos, {gols} gols, {len(tab['clubes'])} clubes. Autores dos gols e cartões pela ESPN (desde "
        "2009) e, na copa, os da Wikipédia em sueco onde a ficha traz.", "",
        texto_hora(), "",
        "**Fontes:**",
        "- Wikipédia (sv): a copa de cada ano (\"Svenska mästerskapet i fotboll 1912\"), com rodada, data, estádio, público "
        "e árbitro;",
        "- Wikipédia (en): matriz de resultados da Allsvenskan (base dos jogos até 1938/39) e tabelas (ordem oficial, "
        "punições);",
        "- ogol (zerozero): base dos jogos desde 1939/40, com data, hora e rodada; calendários em `data/cache/ogol-swe-1/`;",
        "- ESPN (desde 2009): hora, estádio, público, gols e cartões; football-data (desde 2012): conferência de placar e hora;",
        "- RSSSF: tabelas finais (zwedhist.html até 1997 e a página de cada temporada desde 1998), lista de campeões e de "
        "artilheiros.", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Pontos 2-1-0 até 1989 e 3-1-0 desde 1990. Rebaixado = clube que não está na 1ª divisão na "
        "temporada seguinte, depois de buscar o motivo (fusão, desistência e retirada viram \"não caiu\"). Mando invertido "
        "no ogol: vale a matriz da Wikipédia quando ela tem o par ao contrário com o mesmo placar. Copa: o vencedor do W.O. é "
        "quem joga a fase seguinte (a marca da página às vezes fica no clube que desistiu); na final, o campeão da RSSSF.", "",
        "**Formatos:** copa em mata-mata (jogo único; empate, prorrogação e novo jogo) de 1896 a 1925; Allsvenskan em turno "
        "e returno, de outono-primavera até 1957/58 (esta de um ano e meio, em três turnos) e de ano civil desde 1959; "
        "play-off do título depois da liga de 1982 a 1990 (o campeão é o vencedor; a classificação traz o campeão e o vice "
        "em 1º e 2º, depois os eliminados nas semifinais e nas quartas, pela ordem da liga, e o resto da liga; os números "
        "são só os da liga, D-94); em 1991 e 1992 a Mästerskapsserien (os 6 primeiros, com a metade dos pontos "
        "da 1ª fase) dá o título.", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, média de gols em {cr['media']}).", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_swe.py`, pelo alvo do link da Wikipédia (en nas tabelas da Allsvenskan, sv "
        "na copa), os mesmos artigos nas duas: \"AIK Fotboll\" = AIK, \"Hammarby Fotboll\" = Hammarby IF, \"Eskilstuna City "
        "FK\" = IK City, o \"Kalmar IS\" (1919-1923) e o \"IF Gothia\" (1917) da copa = Kalmar FF (D-95 a); o segundo time "
        "do Örgryte das finais de 1897 e 1901 é \"Örgryte IS 2\". Na copa, as grafias do mesmo clube em anos diferentes "
        "ficam juntas (Köping IS / Köpings IS, Johanneshof IF / Johanneshofs IF / IK); o IF Svithiod de Helsingborg (1905) "
        "fica separado do IF Swithiod de Estocolmo (D-95 b) e o IF Sleipner de Estocolmo (1904), do IK Sleipner de Norrköping.",
        "- Nas fontes sem link (ogol, RSSSF, ESPN, football-data), o código do ogol e os padrões do cadastro (`OGOL`, "
        "`PADROES`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Datas da Allsvenskan antes de 1939/40:** o ogol não tem os jogos; a Wikipédia e a RSSSF só têm a matriz.",
        "- **Autores dos gols antes de 2009:** sem a ESPN; na copa, só os das fichas da Wikipédia em sueco.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
