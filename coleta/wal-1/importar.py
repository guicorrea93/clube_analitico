"""Monta o pacote do campeonato galês (wal-1), 1992/93 a 2025/26, e o relatório docs/coleta/wal-1.md.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): ver coleta/wal-1/edicoes.py. A base dos jogos é a matriz de
resultados da Wikipédia (en) de cada temporada (desde 2010/11, a da fase regular e as das duas fases do split; em 2019/20
só a da fase regular). Data, hora, rodada e o código do jogo: o calendário do ogol (1993/94 e desde 1999/00) e as rodadas
da RSSSF (1995/96, 1998/99 e depois), casados pelo par e pelo placar dentro de cada fase; com o placar diferente, fica o
que fecha melhor com as tabelas publicadas (Wikipédia e RSSSF) e, no empate, o das duas outras fontes quando concordam (a
RSSSF é a 3ª fonte; em 1997/98, a matriz dela). O mando da matriz só muda quando o ogol e a RSSSF concordam com a outra
casa. Os jogos do split de 2019/20, que a matriz não tem, vêm da RSSSF, com a data e o código do ogol; os não disputados
saem. Tabelas publicadas: Wikipédia (ordem oficial, ajustes, notas; desde 2010/11 a tabela da temporada inteira, com os
pontos acumulados) e RSSSF (as páginas de temporada; desde 2010/11 a da fase regular e as das duas fases do split,
acumuladas). Campeões: RSSSF (walchamp.html). Autores dos gols: as rodadas da RSSSF e a ESPN (de 2010/11 a 2024/25, só nos
jogos que ela tem). Sem o football-data (não tem o País de Gales).

Uso: python coleta/wal-1/importar.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from itertools import permutations
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
sys.path.append(str(AQUI.parent / "gre-1"))   # seções da Wikipédia, no fim da busca
import clubes_wal as clubes  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import rsssf_wal  # noqa: E402
import intervalos  # noqa: E402  (D-228, D-245, D-246: as notas padrão da Europa, 26/12/2026)
import wiki_gre  # noqa: E402
from edicoes import (CACHE, DADOS, INTERROMPIDA, OGOL_USAR, PROXIMA, RAIZ, SPLIT_DESDE, TEMPORADAS, ano_fim,  # noqa: E402
                     ano_inicio, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "wal-1.md"
SLUG = "wal-1"
# PE-T1 (Guilherme, 24/12/2026): a hora do pacote é a local (País de Gales). O ogol dá a hora no horário de Brasília: vai
# para o fuso da liga pelo fuso.hora_local. Nos jogos sem hora, o ogol mostra a meia-noite do dia seguinte na Europa
# Central ou em Lisboa, no horário de Brasília (19:00, 20:00, 21:00 ou 22:00, conforme os horários de verão): esses ficam
# sem hora.
BRASILIA = ZoneInfo("America/Sao_Paulo")
MEIA_NOITE_OGOL: set = set()   # códigos do ogol com a meia-noite no lugar da hora
OUTRO_DIA: dict[str, dict] = defaultdict(dict)   # temporada -> {código do ogol: aviso}, a hora local noutro dia


def meia_noite_ogol(data: str, hora: str) -> bool:
    d = date.fromisoformat(data[:10]) + timedelta(days=1)
    for z in ("Europe/Paris", "Europe/Madrid", "Europe/Lisbon"):
        b = datetime(d.year, d.month, d.day, tzinfo=ZoneInfo(z)).astimezone(BRASILIA)
        if (b.date().isoformat(), b.strftime("%H:%M")) == (data[:10], hora[:5]):
            return True
    return False


def hora_ogol(t: str, oid: str, data: str | None, hora: str | None) -> str | None:
    """A hora do ogol (Brasília) na hora local da liga; None sem data, sem hora ou com a meia-noite dos jogos sem hora."""
    if not hora or not data:
        return None
    try:
        date.fromisoformat(data[:10])
    except ValueError:
        return None
    if meia_noite_ogol(data, hora):
        MEIA_NOITE_OGOL.add(oid)
        return None
    local = fuso.hora_local(data, hora, "ogol", SLUG)
    if fuso.mudou_dia(data, hora, "ogol", SLUG):   # (não é a hora de um jogo do dia: fica sem hora, com o aviso)
        OUTRO_DIA[t][oid] = (f"hora do ogol noutro dia (ogol:{oid}, {data}): {hora} em Brasília é {local} do dia seguinte "
                             f"na hora local; o jogo fica sem hora")
        return None
    return local


def outro_dia(t: str, tab: dict) -> list[str]:
    """Os avisos da hora local noutro dia, dos jogos da temporada que estão no pacote."""
    ids = {i[5:] for x in tab["partidas"] if x["temporada"] == t for i in (x["fonte_id"] or "").split("|")
           if i.startswith("ogol:")}
    return [a for i, a in sorted(OUTRO_DIA.get(t, {}).items()) if i in ids]


PTS = (3, 1, 0)   # 3 pontos por vitória desde 1992/93 (RSSSF, wal93.html: Cwmbran 26 V e 9 E, 87 pontos)
URL_CAMP = "https://www.rsssf.org/tablesw/walchamp.html"

ORDEM_FASES = {"Liga": 0, "Primeira fase": 1, "Grupo do título": 4, "Grupo de rebaixamento": 5}
FASES_OGOL_LIGA = ("R", "POff", "POut")
SECAO_RS = {"": "Liga", "Regular Stage": "Primeira fase", "Championship Playoff": "Grupo do título",
            "Relegation Playoff": "Grupo de rebaixamento"}

# link da Wikipédia que, numa temporada e com um nome, é outro clube: (temporada, chave do link, nome na tabela) ->
# (chave certa, motivo)
_INTER = ("a Wikipédia liga o Inter Cardiff ao artigo do UWIC Inter Cardiff (hoje Cardiff Met F.C.), o clube da fusão de "
          "2000 com o time da UWIC; o Inter Cardiff de 1990 a 2000 tem artigo próprio (Inter Cardiff F.C.: \"Founded as "
          "Inter Cardiff in 1990 ... In 2000, Inter Cardiff merged with ... UWIC\"), que as outras temporadas da década "
          "ligam")
LINK_NOME: dict[tuple, tuple[str, str]] = {
    ("1992/93", "Cardiff Met", "Inter Cardiff"): ("Inter Cardiff", _INTER),
    ("1997/98", "Cardiff Met", "Inter CableTel"): ("Inter Cardiff", _INTER + " (o Inter CableTel é o nome de patrocínio)"),
    ("1998/99", "Cardiff Met", "Inter Cardiff"): ("Inter Cardiff", _INTER),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1996/97", "Ton Pentre"): ("18º, fora da zona de rebaixamento, decidiu jogar a 2ª divisão (RSSSF, wal97.html: \"Ton "
                                "Pentre have decided to play in Division 2 South from next season\"): desistência, não queda "
                                "em campo (D-18)"),
    ("1997/98", "Ebbw Vale"): ("3º, foi excluído antes da temporada seguinte por dificuldades financeiras e fechou "
                               "(Wikipédia, 1998–99 League of Wales: \"were expelled from the league before the season began "
                               "due to financial difficulties, and promptly went out of business\"; RSSSF, wal99.html: \"Ebbw "
                               "Vale withdrew just before the start of the season\"): exclusão, não queda em campo (D-18)"),
    ("1999/00", "Inter Cardiff"): ("16º, fora da zona de rebaixamento, fundiu-se em 2000 com o time da UWIC no UWIC Inter "
                                   "Cardiff, que jogou 2000/01 (Wikipédia, Inter Cardiff F.C.: \"In 2000, Inter Cardiff "
                                   "merged with ... UWIC to form UWIC Inter Cardiff F.C.\"): fusão, não queda em campo (D-18)"),
    ("2002/03", "Oswestry Town"): ("16º, fora da zona de rebaixamento, fundiu-se com o TNS (RSSSF, wal03.html: \"TNS "
                                   "(Llansantffraid) and Oswestry Town merged into TNS (Llansantffraid) for 2003/04\"): fusão, "
                                   "não queda em campo (D-18)"),
    ("2009/10", "Rhyl"): ("6º, não recebeu a licença da federação para a liga reduzida a 12 clubes (RSSSF, wal2010.html: "
                          "\"Rhyl ... had their licence applications rejected and Rhyl were relegated along with the bottom-5 "
                          "of the league\"): exclusão pela licença, não queda em campo (D-18)"),
    ("2011/12", "Neath"): ("3º, rebaixado por não obter a licença da federação (RSSSF, wal2012.html: \"Neath demoted for "
                           "failing to obtain a FAW license\"): exclusão pela licença, não queda em campo (D-18)"),
    ("2015/16", "Port Talbot Town"): ("10º, rebaixado por não obter a licença para 2016/17 (RSSSF, wal2016.html: \"Port "
                                      "Talbot Town are relegated after failing to obtain a license for 2016/17; because of "
                                      "this, Rhyl remain at the top level\"): exclusão pela licença, não queda em campo (D-18)"),
    ("2017/18", "Bangor City"): ("2º, não recebeu a licença para 2018/19 (RSSSF, wal2018.html: \"Bangor City were denied a "
                                 "first level license for 2018/19\"): exclusão pela licença, não queda em campo (D-18)"),
    # (item 1 do parecer de 26/12/2026, D-18)
    ("1993/94", "Haverfordwest County"): ("16º, saiu para a Welsh Division One por conta própria (Wikipédia, 1993–94 League "
                                          "of Wales: \"Resigned for Welsh Division One\", a marca do 16º; a RSSSF, wal94.html, "
                                          "não dá a zona): desistência, não queda em campo (D-18)"),
    ("2012/13", "Llanelli Town"): ("11º, liquidado depois de jogar todos os jogos, o que salvou o Afan Lido (RSSSF, "
                                   "wal2013.html: \"on Apr 22, Llanelli were liquidated, after having played all their "
                                   "fixtures; due to this, Afan Lido escaped relegation\"): não queda em campo (D-18)"),
}
# observação de uma linha da classificação: (temporada, clube) -> texto
OBS_CLUBE: dict[tuple, str] = {
    ("2012/13", "Afan Lido"): ("rebaixado em campo, readmitido: o Llanelli foi liquidado (RSSSF, wal2013.html: \"due to "
                               "this, Afan Lido escaped relegation\"); D-18 d"),
    ("2004/05", "Cefn Druids"): ("17º, escapou do rebaixamento porque só um clube da 2ª divisão cumpriu as exigências para "
                                 "subir (RSSSF, wal05.html: \"Cefn Druids later escaped relegation as only one club (Grange "
                                 "Quins) fulfilled promotion requirements\"); D-18"),
    ("2005/06", "Cwmbrân Town"): ("escapou do rebaixamento porque nenhum clube da 2ª divisão subiu (RSSSF, wal06.html: "
                                  "\"Cwmbran Town were reprieved as no second level team was promoted\")"),
    ("2005/06", "Cardiff Grange Harlequins"): ("último, na zona de rebaixamento; também saiu da liga (RSSSF, wal06.html: "
                                               "\"Cardiff Grange Quins resigned from the league\")"),
    ("2007/08", "Caersws"): ("escapou do rebaixamento (RSSSF, wal08.html: \"Caersws not relegated as only one qualified "
                             "second level team applied for promotion\")"),
    ("2008/09", "Caersws"): ("escapou do rebaixamento (RSSSF, wal09.html: \"Caersws escaped relegation due to Aberaman "
                             "(champions Welsh League Division 1) being barred from promotion\")"),
    ("2010/11", "Bala Town"): ("escapou do rebaixamento (RSSSF, wal2011.html: \"Bala Town not relegated as only one club "
                               "from the second level was eligible for promotion\")"),
    ("2015/16", "Rhyl"): ("ficou na 1ª divisão porque o Port Talbot Town não obteve a licença (RSSSF, wal2016.html: "
                          "\"because of this, Rhyl remain at the top level\")"),
    ("2017/18", "Carmarthen Town"): ("ficou na 1ª divisão porque o Bangor City não obteve a licença (RSSSF, wal2018.html: "
                                     "\"Carmarthen Town remain at first level because Bangor City were denied a license for "
                                     "2018/19\")"),
}
INTERROMPIDA_TEXTO: dict[str, str] = {
    "2019/20": ("suspensa pela covid-19 depois de 4 rodadas do split (a última em 07/03/2020) e abandonada em 19/05/2020; "
                "a classificação final foi pela média de pontos por jogo, com o Connah's Quay Nomads campeão (2,15 contra "
                "2,00 do The New Saints) e o Carmarthen Town e o Airbus UK Broughton rebaixados (RSSSF, wal2020.html: "
                "\"final ranking based on points/match average; Connah's Quay Nomads declared champions\")"),
}
CAMPEAO_DECLARADO: dict[str, str] = {
    "2019/20": ("campeão declarado: o Connah's Quay Nomads, 1º pela média de pontos por jogo (RSSSF, wal2020.html: "
                "\"Connah's Quay Nomads declared champions\")"),
}
INTERROMPIDA_COM_QUEDA: set = {"2019/20"}
# a ordem da classificação pela média de pontos por jogo (2019/20)
ORDEM_MEDIA: set = {"2019/20"}
# observação da edição: temporada -> texto
NOTA_EDICAO: dict[str, str] = {
    "2009/10": ("a liga foi reduzida a 12 clubes para 2010/11: caíram os 5 últimos e o Rhyl (6º), sem a licença (RSSSF, "
                "wal2010.html)"),
    "2011/12": ("ninguém caiu em campo: o Neath foi rebaixado pela licença e só um clube da 2ª divisão podia subir (RSSSF, "
                "wal2012.html: \"no clubs relegated as Neath were demoted for failing to obtain a FAW license\")"),
    "2020/21": ("ninguém caiu: as duas ligas da 2ª divisão foram canceladas pela covid (RSSSF, wal2021.html: \"no clubs will "
                "be relegated at the end of the season\")"),
}
# explicações das divergências que ficam: temporada -> [texto]
EXPLICACOES: dict[str, list[str]] = {
    "1999/00": ["Rhayader Town e Conwy United: as duas tabelas têm erros de digitação diferentes, e os jogos (o ogol, a "
                "RSSSF e a matriz concordam) fecham com o que as duas têm em comum: o Rhayader com 34-47 gols e 34 pontos "
                "(a RSSSF dá 36 pontos, que não fecham com 9 V e 7 E; a Wikipédia, 35-48 gols); o Conwy com 6 V, 5 E, 23 D, "
                "33-97 gols e 20 pontos com os -3 (a RSSSF dá 6 V, 4 E e 24 D, que com os -3 dariam 19; a Wikipédia, 96 "
                "gols sofridos)"],
}
# jogos da RSSSF corrigidos ou ignorados: (temporada, rodada, mandante, visitante, gols, gols) -> (campo, valor, motivo)
CORRIGE_RSSSF: dict[tuple, tuple] = {
    ("2003/04", 35, "Cwmbran Town", "Caernarfon Town", 3, 1): (
        "v", "Carmarthen Town", "a RSSSF (wal04.html, 35ª rodada, 24/04/2004) escreve Caernarfon Town; o ogol e a matriz da "
                                "Wikipédia dão Cwmbran 3-1 Carmarthen Town nesse dia, e o Cwmbran x Caernarfon da RSSSF já "
                                "está na 30ª rodada"),
    ("2005/06", 3, "Carmarthen Town", "Caernarfon Town", 1, 1): (
        "ignorar", True, "a RSSSF (wal06.html) repete na 3ª rodada o Carmarthen 1-1 Caernarfon de 04/09/2005 da 2ª rodada"),
}
# placar da matriz corrigido por outra fonte: (temporada, mandante, visitante, gols, gols) -> (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {}
# jogo do ogol corrigido: id -> (campo, valor, motivo com a fonte)
CORRIGE_OGOL: dict[str, tuple] = {
    "11571241": ("data", None, "o ogol dá o Cefn Druids 3-2 Rhayader Town (32ª rodada de 2000/01) em 05/05/2001, dia em que o "
                               "Rhayader jogou com o Connah's Quay (5-0, o ogol e a RSSSF); a RSSSF não dá a data deste: fica "
                               "sem data"),
}
# jogo do ogol fora do pacote: id -> motivo
IGNORA_OGOL: dict[str, str] = {
    "4984637": ("o ogol repete o Bala Town 4-0 Aberystwyth Town de 11/11/2016 na 17ª rodada; o jogo da 17ª é o Aberystwyth 1-3 "
                "Bala de 25/11/2016 (RSSSF, wal2017.html, e a matriz da Wikipédia)"),
}
# data da RSSSF que é erro de digitação: (temporada, mandante, visitante) -> motivo
DATA_RSSSF_ERRADA: dict[tuple, str] = {}

COMPETICAO = {
    "slug": "wal-1", "nome": "Campeonato Galês", "nome_curto": "Galês", "tipo": "liga", "nivel": 1,
    "pais": "WAL", "pais_nome": "País de Gales", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Galês", "menu_painel": "País de Gales · 1ª divisão",
    "do_painel": "do Campeonato Galês", "o_painel": "o Campeonato Galês",
    "observacao": "A liga nacional do País de Gales desde 1992/93: League of Wales (até 2001/02), Welsh Premier League "
                  "(2002/03 a 2018/19) e Cymru Premier (desde 2019/20). Os 34 títulos da RSSSF; desde 2010/11, a fase "
                  "regular e o split (grupo do título e grupo de rebaixamento, com os pontos acumulados), sem os play-offs "
                  "de vaga europeia.",
}

TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}



def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


def split(t: str) -> bool:
    return TEMPORADAS_ORDEM[t] >= TEMPORADAS_ORDEM[SPLIT_DESDE]


def junta(*partes) -> str | None:
    return "; ".join(dict.fromkeys(x for x in partes if x)) or None


# ------------------------------------------------------------------ Wikipédia
def texto_wiki(t: str) -> str:
    return (DADOS / "wikipedia" / f"{wiki_titulo(t)}.wiki").read_text(encoding="utf-8")


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


def ler_wiki(t: str) -> dict:
    """Tabelas (clube pelo link) e matrizes (blocos, com a seção) e o texto (copiado do mlt-1)."""
    txt = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", texto_wiki(t), flags=re.I)
    txt = txt.replace("−", "–")
    txt = re.sub(r"(\d)\s*—\s*(\d)", r"\1–\2", txt)
    cod, vis = {}, {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*[^\n|]*?\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, alvo.strip())
        vis.setdefault((nome or alvo).strip(), alvo.strip())
    usados_link = set()

    def ident(alvo: str | None, nome: str) -> str:
        c = clubes.link(alvo, nome, t) if alvo else None
        c = c or clubes.link(vis.get((nome or "").strip()), nome, t)
        if c is None and not alvo:
            c = clubes.esd(nome or "", t)
        k = (t, c, (nome or "").strip())
        if k in LINK_NOME:
            usados_link.add(k)
            c = LINK_NOME[k][0]
        if c is None:
            return f"?{nome} ({alvo})"
        return c

    caminho = wiki_gre.secao_em(txt)
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            x["clube"] = ident(m.group(1) if m else cod.get(x["codigo"]), x["nome"])
            x["ativo"] = x["vitorias"] is not None and x["gols_pro"] is not None
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"]) or []
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", txt, flags=re.I):
        bloco = txt[mm.start():_fecha(txt, mm.start())]
        limpo = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", bloco, flags=re.S)
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        wo = {(a, b) for a, b in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*[+-]\s*:\s*[+–-]", limpo)}
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)\+\s*:\s*[–-]", r"\g<1>3–0", limpo)
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)[–-]\s*:\s*\+", r"\g<1>0–3", limpo)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = dict(re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*[^\n|]*?\[\[([^\]|]+)", bloco))
        notas = {(a, b): limpar(re.sub(r"\{\{.*$|<ref.*$", "", re.split(r"\|\s*[\w ]+=", v)[0]).strip())
                 for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        jogos = []
        for (a, b), pl in sorted(g["jogos"].items()):
            ma = ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a))
            mb = ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b))
            for gm, gv in [x for x in pl if x[0] <= 40 and x[1] <= 40]:
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "nota": notas.get((a, b)) or None, "wo": (a, b) in wo})
        for j in jogos:   # placar da matriz que uma 3ª fonte corrige
            k = (t, j["m"], j["v"], j["gm"], j["gv"])
            if k in CORRIGE_MATRIZ:
                gm2, gv2, fonte = CORRIGE_MATRIZ[k]
                j["troca"] = f"placar de {fonte}; a matriz da Wikipédia dá {j['gm']}-{j['gv']}"
                j["gm"], j["gv"] = gm2, gv2
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start()) or []})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "links": usados_link}


def tabela_liga(t: str, W: dict) -> dict:
    """A tabela da temporada inteira na Wikipédia: a da seção "League table"; em 2024/25 e 2025/26 o artigo tem a da fase
    regular ("Regular season") e as dos dois grupos ("Championship Conference" e "Play-Off Conference", acumuladas): a da
    temporada são as dos dois grupos, uma depois da outra, e a da fase regular fica para a conferência da 1ª fase."""
    seis = [tb for tb in W["tbs"] if len(tb["ativos"]) == 6]
    doze = [tb for tb in W["tbs"] if len(tb["ativos"]) >= 10]
    if not doze:
        raise SystemExit(f"{t}: sem a tabela da liga na Wikipédia")
    if split(t) and len(seis) == 2 and len(doze) == 1:
        return {"ativos": seis[0]["ativos"] + seis[1]["ativos"], "regular": doze[0]["ativos"]}
    tb = next((tb for tb in doze if any(re.search(r"(?i)table|standings", c) for c in tb["caminho"])), doze[0])
    return {"ativos": tb["ativos"], "regular": None}


# ------------------------------------------------------------------ fases
def _jogo(m, v, gm, gv, fase, fonte="Wikipédia (matriz)", obs=None, nm=None, nv=None) -> dict:
    return {"m": m, "v": v, "nm": nm or m, "nv": nv or v, "gm": gm, "gv": gv, "fase": fase, "rodada": None, "data": None,
            "hora": None, "fonte": fonte, "fonte_id": None, "especial": None, "obs": obs, "publico": None, "ext": {},
            "gols_rs": None}


def de_bloco(b: dict, fase: str) -> list[dict]:
    res = []
    for w in b["jogos"]:
        j = _jogo(w["m"], w["v"], w["gm"], w["gv"], fase, nm=w["nm"], nv=w["nv"])
        if w.get("nota"):
            j["obs"] = f"nota da matriz da Wikipédia: {w['nota']}"
        if w.get("troca"):
            j["obs"] = junta(j["obs"], w["troca"])
        if w["wo"]:
            venc = j["m"] if j["gm"] > j["gv"] else j["v"]
            j["especial"] = "awd"
            j["obs"] = junta(j["obs"], f"W.O.: vitória dada ao {venc} (\"+:-\" na matriz da Wikipédia; o 3-0 é o placar do "
                                       f"pacote)")
        elif w.get("nota") and re.search(r"(?i)award|walk ?over|forfeit", w["nota"]):
            j["especial"] = "awd"
        res.append(j)
    return res


def etapas_de(t: str, W: dict, ocorr: list[str]) -> list[dict]:
    """Até 2009/10 uma fase ("Liga"); desde 2010/11 a fase regular e os dois grupos do split (os 6 primeiros e os 6 últimos
    da tabela da Wikipédia, que é a da temporada inteira, com os pontos acumulados)."""
    tb = tabela_liga(t, W)
    rows = tb["ativos"]
    cs = {x["clube"] for x in rows}
    if not split(t):
        bl = [b for b in W["blocos"] if b["clubes"] == cs]
        if len(bl) != 1:
            raise SystemExit(f"{t}: {len(bl)} matrizes com os clubes da tabela")
        return [{"fase": "Liga", "jogos": de_bloco(bl[0], "Liga"), "wiki": rows, "rs": None, "base": [], "acumula": False,
                 "url_rs": None}]
    topo, baixo = rows[:6], rows[6:]
    b12 = [b for b in W["blocos"] if b["clubes"] == cs]
    if len(b12) != 1:
        raise SystemExit(f"{t}: {len(b12)} matrizes da fase regular")
    prim = {"fase": "Primeira fase", "jogos": de_bloco(b12[0], "Primeira fase"), "wiki": tb["regular"], "rs": None, "base": [],
            "acumula": False, "url_rs": None}
    res = [prim]
    for nome, grupo in (("Grupo do título", topo), ("Grupo de rebaixamento", baixo)):
        cg = {x["clube"] for x in grupo}
        bl = [b for b in W["blocos"] if b["clubes"] == cg]
        js = de_bloco(bl[0], nome) if len(bl) == 1 else []
        if not js:
            ocorr.append(f"a Wikipédia não tem a matriz do {nome.lower()}: os jogos vêm da RSSSF e do ogol")
        res.append({"fase": nome, "jogos": js, "wiki": grupo, "rs": None, "base": prim["jogos"], "acumula": True,
                    "url_rs": None})
    return res


# ------------------------------------------------------------------ tabelas
def calcular(jogos: list[dict]) -> dict[str, list[int]]:
    """J V E D GP GC Pts."""
    t = defaultdict(lambda: [0] * 7)
    for j in jogos:
        if j["gm"] is None:
            continue
        for c, gp, gc in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
            x = t[c]
            x[0] += 1
            x[4] += gp
            x[5] += gc
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += PTS[k - 1]
    return t


def pub_wiki(x: dict) -> list[int]:
    v, e, d = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], 3 * v + e + (x["ajuste"] or 0)]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


def calc_etapa(e: dict) -> dict:
    return calcular(e["base"] + e["jogos"]) if e["acumula"] else calcular(e["jogos"])


def dist_etapa(e: dict) -> int:
    c_ = calc_etapa(e)
    pares = []
    if e["wiki"]:
        pares.append({x["clube"]: pub_wiki(x)[:6] for x in e["wiki"]})
    if e["rs"]:
        pares.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})
    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pares for c in p_ for q in range(6))


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF entre os clubes da temporada: o do cadastro, ou os clubes cujo nome (ou nome de época) tem as
    palavras dele no começo das palavras, na ordem (copiado do mlt-1)."""
    c = clubes.esd(nome, t)
    if c in cs:
        return {c}
    n = clubes._normal(re.sub(r"\(.*?\)", "", nome)).split()
    n = [w for w in n if w not in ("fc", "afc")]
    res = set()
    for c in sorted(cs):
        for alvo_ in [c] + clubes.NOMES_EPOCA.get(c, []):
            alvo = clubes._normal(alvo_).split()
            k = 0
            for w in alvo:
                if k < len(n) and w.startswith(n[k]):
                    k += 1
            if n and k == len(n) and alvo[0].startswith(n[0]):
                res.add(c)
    return res


def pagina_rsssf(t: str) -> str | None:
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    return rsssf_wal.texto(arq) if arq.exists() else None


def casar_rs_tabelas(t: str, etapas: list[dict], cs: set, ocorr: list[str]) -> None:
    """As tabelas da RSSSF: a da liga (até 2009/10) ou as três da era do split (pela seção), com os clubes pelo nome."""
    pg = pagina_rsssf(t)
    if not pg:
        ocorr.append("sem a página da RSSSF")
        return
    for b in rsssf_wal.tabelas(pg):
        fase = SECAO_RS.get(b["secao"])
        e = next((e for e in etapas if e["fase"] == fase), None)
        if e is None:
            continue
        linhas = []
        for x in b["linhas"]:
            c_ = nome_rs_curto(x["nome"], cs, t)
            if len(c_) != 1:
                ocorr.append(f"tabela da RSSSF ({b['secao'] or 'liga'}): clube sem cadastro ({x['nome']}); fica fora da "
                             f"conferência")
                linhas = []
                break
            linhas.append(dict(x, clube=next(iter(c_))))
        if linhas and e["rs"] is None:
            e["rs"], e["url_rs"] = linhas, rsssf_url(t)


# ------------------------------------------------------------------ fontes jogo a jogo
def carregar_ogol(t: str) -> list[dict]:
    arq = DADOS / "ogol" / f"wal1_{t.replace('/', '-')}.json"
    if not arq.exists():
        return []
    res = []
    for o in json.loads(arq.read_text(encoding="utf-8")):
        m = clubes.ogol(o["mandante_id"], t) or clubes.esd(o["mandante"], t)
        v = clubes.ogol(o["visitante_id"], t) or clubes.esd(o["visitante"], t)
        x = {"m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"], "gm": o["gols_mandante"], "gv": o["gols_visitante"],
             "data": o["data"], "hora": hora_ogol(t, str(o["id"]), o["data"], o.get("hora")), "rodada": o["rodada"],
             "fase_og": "R" if o["rodada"] else o["fase"], "id": str(o["id"]), "resultado": o["resultado"],
             "ids": (o["mandante_id"], o["visitante_id"]), "publico": None, "gols_txt": None, "nota": None}
        for campo, valor, _ in [CORRIGE_OGOL[x["id"]]] if x["id"] in CORRIGE_OGOL else []:
            x[campo] = valor
        res.append(x)
    return res


def etapa_ogol(o: dict, etapas: list[dict], grupos: dict) -> dict | None:
    """A fase de um jogo do ogol: "R" até a 22ª rodada é a fase regular (antes de 2010/11, a liga), "POff" o grupo do título,
    "POut" o de rebaixamento; em 2025/26 o split vem como "R23" a "R32" (a fase pelo grupo dos dois clubes). Os outros
    (QF, SF, F, 1RE, 2RE, 1PE, 2PE, 3PE e a fase vazia de 2025/26) são os play-offs de vaga europeia."""
    f = o["fase_og"]
    if f not in FASES_OGOL_LIGA:
        return None
    if len(etapas) == 1:
        return etapas[0]
    if f == "POff":
        nome = "Grupo do título"
    elif f == "POut":
        nome = "Grupo de rebaixamento"
    elif (o["rodada"] or 0) <= 22:
        nome = "Primeira fase"
    else:
        nome = next((g for g, cs in grupos.items() if {o["m"], o["v"]} <= cs), None)
    return next((e for e in etapas if e["fase"] == nome), None)


def casar(js: list[dict], xs: list[dict]) -> tuple[list[tuple], list[dict], list[dict]]:
    """Casa os jogos da matriz (js) com os de outra fonte (xs) na mesma fase, par a par (o par sem ordem): a combinação
    que mais casa o mesmo mando com o mesmo placar, depois o mando trocado com o mesmo resultado, depois o mesmo mando com
    outro placar (copiado do mlt-1). Devolve [(jogo, externo, tipo)], os jogos sem par e os externos sem par."""
    def nota(j, x):
        if (x["m"], x["v"], x["gm"], x["gv"]) == (j["m"], j["v"], j["gm"], j["gv"]):
            return 3, "igual"
        if (x["v"], x["m"], x["gv"], x["gm"]) == (j["m"], j["v"], j["gm"], j["gv"]):
            return 2, "mando"
        if (x["m"], x["v"]) == (j["m"], j["v"]):
            return 1, "placar"
        if (x["v"], x["m"]) == (j["m"], j["v"]):
            return 0.5, "mando_placar"
        return 0, None
    por_j, por_x = defaultdict(list), defaultdict(list)
    for j in js:
        por_j[frozenset((j["m"], j["v"]))].append(j)
    for x in xs:
        por_x[frozenset((x["m"], x["v"]))].append(x)
    pares, sem, livres = [], [], []
    for k in sorted(set(por_j) | set(por_x), key=lambda k: sorted(k)):
        a, b = por_j.get(k, []), por_x.get(k, [])
        if not a or not b:
            sem += a
            livres += b
            continue
        melhor = None
        if len(a) <= len(b):
            for perm in permutations(range(len(b)), len(a)):
                s_ = [nota(a[i], b[q]) for i, q in enumerate(perm)]
                tot = sum(n for n, _ in s_)
                if melhor is None or tot > melhor[0]:
                    melhor = (tot, [(i, q, tp) for i, (q, (n, tp)) in enumerate(zip(perm, s_))])
        else:
            for perm in permutations(range(len(a)), len(b)):
                s_ = [nota(a[i], b[q]) for q, i in enumerate(perm)]
                tot = sum(n for n, _ in s_)
                if melhor is None or tot > melhor[0]:
                    melhor = (tot, [(i, q, tp) for q, (i, (n, tp)) in enumerate(zip(perm, s_))])
        usados_a, usados_b = set(), set()
        for i, q, tp in melhor[1]:
            if tp is None:
                continue
            pares.append((a[i], b[q], tp))
            usados_a.add(i)
            usados_b.add(q)
        sem += [j for i, j in enumerate(a) if i not in usados_a]
        livres += [x for q, x in enumerate(b) if q not in usados_b]
    return pares, sem, livres


N_D228: dict[str, Counter] = defaultdict(Counter)   # D-228: temporada -> {"sob intervalo", "com data", "sem data", "fora"}


def data_entre(d1: str, d2: str) -> str:
    """D-228: "data entre 18 e 19/09"; se atravessa o mês, "data entre 31/03 e 03/04"."""
    a, b = date.fromisoformat(d1), date.fromisoformat(d2)
    if a.year != b.year:
        return f"data entre {a:%d/%m/%Y} e {b:%d/%m/%Y}"
    return f"data entre {a.day} e {b.day}/{b.month:02d}" if a.month == b.month else f"data entre {a:%d/%m} e {b:%d/%m}"


def iv_rsssf(t: str, j: dict) -> str | None:
    """D-228 (decisão do Guilherme, 25/12/2026): o jogo de uma rodada de vários dias na RSSSF ("Round 5 [Sep 18,19]", sem o
    dia de cada jogo) fica sem data, com o intervalo na observação; com o dia de outra fonte (o ogol), fica esse dia, e a
    observação diz se ele cai fora do intervalo."""
    iv = j.get("iv_rs")
    if not iv:
        return None
    d1, d2, duvida = iv
    N_D228[t]["sob intervalo"] += 1
    # (o texto e a regra do módulo comum: D-228 sem o dia; D-245 com o dia do ogol dentro do intervalo, que fica, com a
    # nota; o dia do ogol fora do intervalo não vale: sem data, com a nota)
    data_, nota = intervalos.decidir({"tipo": "intervalo", "ini": d1, "fim": d2, "dias": [d1, d2], "incerto": duvida},
                                     j["data"], "ogol")
    if not j["data"]:
        N_D228[t]["sem data"] += 1
    elif data_:
        N_D228[t]["com data"] += 1
    else:
        N_D228[t]["fora"] += 1
        j["data"] = None
    return nota


def esperados_fase(e: dict) -> int | None:
    """Os jogos da fase pela tabela publicada (sem os da fase regular, quando ela acumula)."""
    rows = e["wiki"] or e["rs"]
    if not rows:
        return None
    tot = sum((pub_wiki(x) if e["wiki"] else pub_rs(x))[0] for x in rows)
    if e["acumula"]:
        cs = {x["clube"] for x in rows}
        tot -= sum((j["m"] in cs) + (j["v"] in cs) for j in e["base"])
    return tot // 2


def aplicar_externo(t: str, etapas: list[dict], xs: list[dict], fonte: str, ocorr: list[str]) -> list[dict]:
    """Os jogos de uma fonte (ogol ou RSSSF) nos da matriz, fase a fase: a data, a hora, a rodada, o código, o público e os
    autores; a matriz incompleta (o split de 2019/20) ganha os jogos que faltam. Devolve os jogos da fonte sem par."""
    sobras = [x for x in xs if x.get("etapa") is None]
    art = "o" if fonte == "ogol" else "a"
    for e in etapas:
        lista = [x for x in xs if x.get("etapa") is e]
        if not lista:
            continue
        pares, sem_j, sem_x = casar(e["jogos"], lista)
        falta = (esperados_fase(e) or 0) - len(e["jogos"])
        if sem_x and 0 < len(sem_x) <= falta:
            for x in sorted(sem_x, key=lambda x: (x.get("data") or "", x["m"], x["v"])):
                j = _jogo(x["m"], x["v"], x["gm"], x["gv"], e["fase"], fonte=fonte, nm=x["nm"], nv=x["nv"],
                          obs=f"jogo que a matriz da Wikipédia não tem: placar d{art} {fonte}")
                e["jogos"].append(j)
                pares.append((j, x, "igual"))
            ocorr.append(f"{len(sem_x)} jogos que a matriz da Wikipédia não tem na fase {e['fase']} (ela tem "
                         f"{len(e['jogos']) - len(sem_x)} dos {esperados_fase(e)}): entram pel{art} {fonte}")
        else:
            sobras += sem_x
        for j, x, tipo in pares:
            j["ext"][fonte] = (x["gm"], x["gv"], tipo)
            if fonte == "ogol":
                if j["data"] and x["data"] and j["data"] != x["data"]:
                    j["data_rs"] = j["data"]
                j["data"], j["hora"], j["rodada"] = x["data"], x["hora"], x["rodada"] or j["rodada"]
                j["fonte_id"] = f"ogol:{x['id']}"
            else:
                if x.get("data") and not j["data"]:
                    j["data"] = x["data"]
                    if x.get("data_incerta"):   # (D-246: o dia com "?" da RSSSF)
                        j["nota_d246"] = intervalos.nota_d246(x["data"])
                elif x.get("data") and j["data"] != x["data"]:
                    j["data_rs"] = x["data"]
                if x.get("intervalo"):   # (D-228: a rodada de vários dias, no jogo que o casar juntou; ver iv_rsssf)
                    j["iv_rs"] = x["intervalo"]
                j["rodada"] = j["rodada"] or x.get("rodada")
                if x.get("publico"):
                    j["publico"] = x["publico"]
                if x.get("gols_txt"):
                    j["gols_rs"] = x["gols_txt"]
                if x.get("nota") and x["nota"] not in ("replay",):
                    j["obs"] = junta(j["obs"], f"RSSSF: {x['nota']}")
                elif x.get("nota") == "replay":
                    j["obs"] = junta(j["obs"], "jogado de novo depois de um jogo abandonado (RSSSF: \"replay\")")
            if j["fonte"] == "Wikipédia (matriz)":
                j["fonte"] = "Wikipédia (matriz) + " + fonte
            elif fonte not in j["fonte"]:
                j["fonte"] += " + " + fonte
        for j in sem_j:
            j.setdefault("sem_par", []).append(fonte)
    return sobras


def datas_repetidas(etapas: list[dict], ocorr: list[str]) -> None:
    """O clube com dois jogos no mesmo dia pela data do ogol: quando a RSSSF dá outra data a um deles, e nela o clube não
    joga, fica a da RSSSF (o ogol repete a data de outra rodada)."""
    jogos = [j for e in etapas for j in e["jogos"]]
    dia = Counter((j["data"], c) for j in jogos if j["data"] for c in (j["m"], j["v"]))
    for j in sorted(jogos, key=lambda j: (j["data"] or "", j["m"], j["v"])):
        rs = j.get("data_rs")
        if not (j["data"] and rs) or not any(dia[(j["data"], c)] > 1 for c in (j["m"], j["v"])):
            continue
        if any(dia[(rs, c)] for c in (j["m"], j["v"])):
            continue
        clube = next(c for c in (j["m"], j["v"]) if dia[(j["data"], c)] > 1)
        for c in (j["m"], j["v"]):
            dia[(j["data"], c)] -= 1
            dia[(rs, c)] += 1
        ocorr.append(f"{j['m']} x {j['v']}: data {rs} da RSSSF; o ogol dá {j['data']}, dia em que o {clube} tem outro jogo")
        j["obs"] = junta(j["obs"], f"data da RSSSF; o ogol dá {j['data']}, dia em que o {clube} tem outro jogo")
        j["data"], j["data_rs"] = rs, None


def decidir_mando(etapas: list[dict], ocorr: list[str]) -> None:
    """O mando da matriz só muda quando as duas outras fontes (ogol e RSSSF) concordam com a outra casa; com uma só, fica o
    da matriz, com a observação."""
    trocados, avisos = [], []
    for e in etapas:
        for j in e["jogos"]:
            if not j["fonte"].startswith("Wikipédia"):
                continue
            flip = sorted(f for f, (_, _, tp) in j["ext"].items() if tp in ("mando", "mando_placar"))
            keep = sorted(f for f, (_, _, tp) in j["ext"].items() if tp in ("igual", "placar"))
            if len(flip) >= 2 and not keep:
                velho = f"{j['m']} {j['gm']}-{j['gv']} {j['v']}"
                j["m"], j["v"], j["nm"], j["nv"], j["gm"], j["gv"] = j["v"], j["m"], j["nv"], j["nm"], j["gv"], j["gm"]
                for f_, (g1, g2, tp) in list(j["ext"].items()):
                    j["ext"][f_] = (g1, g2, {"igual": "mando", "mando": "igual", "placar": "mando_placar",
                                             "mando_placar": "placar"}[tp])
                j["obs"] = junta(j["obs"], f"mando do ogol e da RSSSF (a matriz da Wikipédia dá {velho}, na outra casa)")
                trocados.append(velho)
            elif flip:
                j["obs"] = junta(j["obs"], f"{' e '.join(flip)} dá o jogo na outra casa; fica o mando da matriz da Wikipédia")
                avisos.append(f"{j['m']} x {j['v']} ({j['gm']}-{j['gv']}, {flip[0]})")
    if trocados:
        ocorr.append(f"{len(trocados)} jogos com o mando do ogol e da RSSSF, que concordam; a matriz da Wikipédia os dá na "
                     f"outra casa (ex.: {trocados[0]})")
    if avisos:
        ocorr.append(f"{len(avisos)} jogos em que uma fonte só dá a outra casa (fica o mando da matriz): "
                     + "; ".join(avisos[:6]))


def resolver_placares(t: str, etapas: list[dict], ocorr: list[str]) -> None:
    """Placar diferente entre a matriz e as outras fontes: as trocas que diminuem a distância da fase inteira às tabelas
    publicadas, uma a uma e duas a duas; no empate, fica o placar das duas outras fontes quando elas concordam entre si, e a
    matriz nos outros casos (copiado do mlt-1)."""
    for e in etapas:
        pend = []
        for j in e["jogos"]:
            difs = {}
            for f, (gm, gv, tipo) in sorted(j["ext"].items()):
                pl = (gm, gv) if tipo not in ("mando", "mando_placar") else (gv, gm)
                if gm is not None and tipo in ("placar", "mando", "mando_placar") and pl != (j["gm"], j["gv"]):
                    difs[f] = pl
            for pl in dict.fromkeys(difs.values()):
                pend.append((j, pl, [f for f, x in difs.items() if x == pl], (j["gm"], j["gv"])))
        if not pend:
            continue
        feitos = set()
        while True:
            base = dist_etapa(e)
            melhor = None
            cands = [[x] for x in pend] + [[a, b] for i, a in enumerate(pend) for b in pend[i + 1:] if a[0] is not b[0]]
            for grupo in cands:
                if any(id(x[0]) in feitos for x in grupo):
                    continue
                velhos = [(x[0]["gm"], x[0]["gv"]) for x in grupo]
                for x in grupo:
                    x[0]["gm"], x[0]["gv"] = x[1]
                d = dist_etapa(e)
                for x, v in zip(grupo, velhos):
                    x[0]["gm"], x[0]["gv"] = v
                if d < base and (melhor is None or d < melhor[0]):
                    melhor = (d, grupo)
            if not melhor:
                break
            for j, pl, fontes, mz in melhor[1]:
                j["gm"], j["gv"] = pl
                feitos.add(id(j))
                junto = " (junto com o outro jogo trocado)" if len(melhor[1]) > 1 else ""
                nome = " e ".join(fontes)
                j["obs"] = junta(j["obs"], f"placar d{'o' if fontes[0] == 'ogol' else 'a'} {nome}, que fecha com as tabelas"
                                           f"{junto}; a matriz da Wikipédia dá {mz[0]}-{mz[1]}")
                ocorr.append(f"{j['m']} x {j['v']} ({j['data'] or 'sem data'}): fica {pl[0]}-{pl[1]} ({nome}), que fecha melhor "
                             f"com as tabelas{junto}; a matriz da Wikipédia dá {mz[0]}-{mz[1]}")
        for j, pl, fontes, mz in pend:
            if id(j) in feitos:
                continue
            base = dist_etapa(e)
            j["gm"], j["gv"] = pl
            d = dist_etapa(e)
            if len(fontes) >= 2 and d == base:
                feitos.add(id(j))
                j["obs"] = junta(j["obs"], f"placar do {' e da '.join(fontes)} (as duas concordam; as tabelas não decidem); a "
                                           f"matriz da Wikipédia dá {mz[0]}-{mz[1]}")
                ocorr.append(f"{j['m']} x {j['v']} ({j['data'] or 'sem data'}): fica {pl[0]}-{pl[1]} ({' e '.join(fontes)}, que "
                             f"concordam; as tabelas não decidem); a matriz da Wikipédia dá {mz[0]}-{mz[1]}")
                continue
            j["gm"], j["gv"] = mz
            como = "melhor" if d > base else "igual"
            ocorr.append(f"placar diferente — {j['m']} x {j['v']} ({j['data'] or 'sem data'}): matriz da Wikipédia "
                         f"{mz[0]}-{mz[1]}, {' e '.join(fontes)} {pl[0]}-{pl[1]} (fica a matriz, que fecha {como} com as "
                         f"tabelas)")


def externos_rsssf(t: str, etapas: list[dict], cs: set, ocorr: list[str]) -> list[dict]:
    """Os jogos da RSSSF (as rodadas; 1995/96 por data; 1997/98 a matriz), com a fase pela seção da página (ou pelo grupo
    dos dois clubes)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    lista = rsssf_wal.cruzada(pg) if t == "1997/98" else rsssf_wal.jogos(pg, t)
    res, sem_nome, nao_jog = [], [], []
    grupos = {e["fase"]: {x["clube"] for x in e["wiki"]} for e in etapas if e["acumula"]}
    for r in lista:
        k_ = (t, r.get("rodada"), r["m"], r["v"], r["gm"], r["gv"])
        if k_ in CORRIGE_RSSSF:
            campo, valor, motivo = CORRIGE_RSSSF[k_]
            ocorr.append(f"RSSSF corrigida ({r['m']} {r['gm']}-{r['gv']} {r['v']}): {motivo}")
            if campo == "ignorar":
                continue
            r = dict(r, **{campo: valor})
        a_, b_ = nome_rs_curto(r["m"], cs, t), nome_rs_curto(r["v"], cs, t)
        if len(a_) != 1 or len(b_) != 1:
            sem_nome.append(f"{r['m']} x {r['v']}")
            continue
        x = dict(r, m=next(iter(a_)), v=next(iter(b_)), nm=r["m"], nv=r["v"])
        if x["gm"] is None:
            nao_jog.append(f"{x['m']} x {x['v']}")
            continue
        fase = SECAO_RS.get(r["secao"], "Liga")
        if fase == "Primeira fase" and (r.get("rodada") or 0) > 22:
            fase = next((g for g, c_ in grupos.items() if {x["m"], x["v"]} <= c_), fase)
        x["etapa"] = next((e for e in etapas if e["fase"] == fase), None)
        res.append(x)
    if sem_nome:
        ocorr.append(f"{len(sem_nome)} jogos da RSSSF com clube sem cadastro (fora da conferência; ex.: {sem_nome[0]})")
    if nao_jog:
        ocorr.append(f"{len(nao_jog)} jogos que a RSSSF dá como não disputados (\"not played\"), fora do pacote: "
                     + "; ".join(nao_jog))
    return res


# ------------------------------------------------------------------ ESPN (autores dos gols)
def carregar_espn() -> dict[str, list[dict]]:
    """Os jogos da ESPN ("wal.1"), por data local (a data UTC da ESPN; os jogos à noite no inverno caem no mesmo dia)."""
    pasta = CACHE / "espn-europa" / "wal.1"
    res = defaultdict(list)
    if not pasta.exists():
        return res
    import espn
    for arq in sorted(pasta.glob("*.json")):
        for ev in json.loads(arq.read_text(encoding="utf-8")).get("events", []):
            x = espn.resumir(ev)
            if x["situacao"] != "STATUS_FULL_TIME":
                continue
            res[x["data_hora"][:10]].append(x)
    return res


LOCAL = fuso.fuso(SLUG)   # fuso dos jogos (coleta/comum-europa/fuso.py)
HORA_TROCADA: dict[str, list[str]] = defaultdict(list)   # jogos com outra hora que a do ogol pela PE-57 (hora_jogo)
HORA_ESPN: Counter = Counter()   # jogos com a hora da ESPN: "trocou" (no lugar da do ogol) e "encheu" (sem a do ogol)


def espn_do_jogo(t: str, j: dict, espn_dia: dict) -> dict | None:
    """O jogo da ESPN do mesmo dia, do mesmo par (um só) e com o mesmo placar."""
    if not j["data"] or j["gm"] is None:
        return None
    cands = [x for x in espn_dia.get(j["data"], [])
             if (clubes.esd(x["mandante"], t), clubes.esd(x["visitante"], t)) == (j["m"], j["v"])]
    if len(cands) != 1 or (int(cands[0]["gols_mandante"]), int(cands[0]["gols_visitante"])) != (j["gm"], j["gv"]):
        return None
    return cands[0]


def hora_jogo(t: str, j: dict, x: dict | None) -> str | None:
    """Hora local do jogo pela ordem única das fontes (PE-57, decisão do Guilherme de 25/12/2026): duas fontes que
    concordam valem contra uma; sem isso, a da ESPN (UTC, quando cai no dia do jogo), depois a do ogol (a liga não tem o
    football-data). Antes, só a do ogol."""
    h_es = None
    if x:
        u = datetime.fromisoformat(x["data_hora"].replace("Z", "+00:00")).astimezone(LOCAL)
        if u.date().isoformat() == j["data"]:
            h_es = u.strftime("%H:%M")
    h_og = j["hora"]
    cands = [h for h in (h_es, h_og) if h]
    hora = next((h for h in cands if cands.count(h) >= 2), cands[0] if cands else None)
    if h_og and hora != h_og:
        HORA_TROCADA[t].append(f"{j['m']} x {j['v']} ({j['data']}): {hora} pela ESPN, {h_og} no ogol")
        HORA_ESPN["trocou"] += 1
    elif hora and not h_og:
        HORA_ESPN["encheu"] += 1
    return hora


def gols_espn(x: dict, j: dict) -> list[tuple] | None:
    """Os gols da ESPN de um jogo: [(lado, jogador, minuto, acréscimo, tipo)], ou None se não fecham com o placar."""
    res = []
    for l in x["lances"]:
        if not l["gol"] or not l["jogadores"]:
            continue
        m = re.match(r"(\d+)'(?:\+(\d+)')?", l["minuto"] or "")
        tipo = "contra" if l["contra"] else "penalti" if l["penalti"] else "normal"
        res.append((l["lado"], l["jogadores"][0], int(m.group(1)) if m else None,
                    int(m.group(2)) if m and m.group(2) else None, tipo))
    n_m = sum(1 for g in res if g[0] == "home")
    n_v = sum(1 for g in res if g[0] == "away")
    if (n_m, n_v) != (j["gm"], j["gv"]):
        return None
    return res


# ------------------------------------------------------------------ formato
FORMATO: dict[str, str] = {}


def formato_edicao(t: str, etapas: list[dict], jogos: list[dict]) -> str:
    if t in FORMATO:
        txt = FORMATO[t]
    elif split(t):
        n = len(etapas[0]["jogos"]) and len({c for j in etapas[0]["jogos"] for c in (j["m"], j["v"])})
        txt = (f"fase regular de {n} clubes em turno e returno (22 rodadas); depois, o grupo do título (os 6 primeiros) e o "
               f"grupo de rebaixamento (os outros 6), em turno e returno (10 rodadas), com os jogos e os pontos da fase "
               f"regular")
    else:
        rows = etapas[0]["wiki"]
        n = len(rows)
        jj = max(pub_wiki(x)[0] for x in rows)
        txt = f"pontos corridos ({n} clubes, {'turno e returno' if jj == 2 * (n - 1) else f'{jj} jogos por clube'})"
    n_d, n_r = sum(1 for j in jogos if j["data"]), sum(1 for j in jogos if j["rodada"])
    if not n_d:
        txt += "; sem datas (só a matriz de resultados)"
    elif n_d < len(jogos):
        txt += f"; a data só em {n_d} dos {len(jogos)} jogos"
    if t in INTERROMPIDA:
        txt += "; " + INTERROMPIDA_TEXTO[t]
    return txt


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp_rs = rsssf_wal.campeoes(rsssf_wal.texto(DADOS / "rsssf" / "walchamp.html"))
    espn_dia = carregar_espn()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel, criterios = [], {}
    wikis = {t: ler_wiki(t) for t in TEMPORADAS}
    clubes_de = {t: {x["clube"] for x in tabela_liga(t, w)["ativos"]} for t, w in wikis.items()}
    og_prox = carregar_ogol(PROXIMA)
    clubes_de[PROXIMA] = {c for o in og_prox for c in (o["m"], o["v"]) if c}
    n_espn = Counter()
    for t in TEMPORADAS:
        W = wikis[t]
        ocorr[t].extend(EXPLICACOES.get(t, []))
        etapas = etapas_de(t, W, ocorr[t])
        for k in sorted(W["links"]):
            ocorr[t].append(f"{k[2]}: {LINK_NOME[k][1]}")
        tb = tabela_liga(t, W)
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro na tabela: {x['clube'][1:]}")
        cs = {x["clube"] for x in tb["ativos"]}
        casar_rs_tabelas(t, etapas, cs, ocorr[t])
        grupos = {e["fase"]: {x["clube"] for x in e["wiki"]} for e in etapas if e["acumula"]}
        # ---- as fontes jogo a jogo: em 2019/20 a RSSSF primeiro (os jogos do split que a matriz não tem vêm dela)
        og = carregar_ogol(t) if t in OGOL_USAR else []
        for o in og:
            if (o["m"] is None or o["v"] is None) and o["fase_og"] in FASES_OGOL_LIGA:
                raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['nm']} ({o['ids'][0]}) x {o['nv']} ({o['ids'][1]})")
            for lado in ("m", "v"):
                if o[lado]:
                    nomes[o[lado]][f"ogol:{o['n' + lado]}"].add(t)
        nao_jog = [o for o in og if o["gm"] is None]
        if nao_jog:
            ocorr[t].append(f"{len(nao_jog)} jogos do ogol sem placar (não disputados: "
                            f"{Counter(o['resultado'] or '—' for o in nao_jog).most_common(3)}), fora do pacote")
        og = [o for o in og if o["gm"] is not None]
        for o in [o for o in og if o["id"] in IGNORA_OGOL]:
            ocorr[t].append(f"jogo do ogol fora ({o['nm']} {o['gm']}-{o['gv']} {o['nv']}): {IGNORA_OGOL[o['id']]}")
            og.remove(o)
        for o in og:
            if o["id"] in CORRIGE_OGOL:
                ocorr[t].append(f"ogol corrigido ({o['nm']} {o['gm']}-{o['gv']} {o['nv']}): {CORRIGE_OGOL[o['id']][2]}")
        if split(t):
            # (2025/26: o ogol numera as rodadas do split de 1 a 10, junto com as da fase regular; as do split são as
            # depois do último jogo da 22ª rodada)
            por_r = Counter(o["rodada"] for o in og if o["fase_og"] == "R")
            if any(n > 6 for n in por_r.values()):
                fim = max(o["data"] for o in og if o["fase_og"] == "R" and o["rodada"] == 22)
                n_ = 0
                for o in og:
                    if o["fase_og"] == "R" and o["rodada"] <= 10 and o["data"] > fim:
                        o["rodada"] += 22
                        n_ += 1
                ocorr[t].append(f"o ogol numera as 10 rodadas do split de 1 a 10, junto com as da fase regular: os {n_} jogos "
                                f"depois da 22ª rodada ({fim}) ficam nas rodadas 23 a 32")
        for o in og:
            o["etapa"] = etapa_ogol(o, etapas, grupos)
        po = [o for o in og if o["fase_og"] not in FASES_OGOL_LIGA]
        if po:
            ocorr[t].append(f"{len(po)} jogos do ogol dos play-offs de vaga europeia (fases "
                            f"{', '.join(sorted({o['fase_og'] or '(sem nome)' for o in po}))}), fora do escopo")
        og = [o for o in og if o not in po]
        rs = externos_rsssf(t, etapas, cs, ocorr[t])
        ordem_fontes = [("RSSSF", rs), ("ogol", og)] if t in INTERROMPIDA else [("ogol", og), ("RSSSF", rs)]
        for fonte, xs in ordem_fontes:
            if not xs:
                continue
            sobras = aplicar_externo(t, etapas, xs, fonte, ocorr[t])
            for x in sobras[:8]:
                ocorr[t].append(f"jogo d{'o' if fonte == 'ogol' else 'a'} {fonte} sem par na matriz da Wikipédia: {x['m']} "
                                f"{x['gm']}-{x['gv']} {x['v']} ({x.get('data') or 'sem data'}, rodada {x.get('rodada')})")
            if len(sobras) > 8:
                ocorr[t].append(f"... mais {len(sobras) - 8} jogos d{'o' if fonte == 'ogol' else 'a'} {fonte} sem par")
            n_c = sum(1 for e in etapas for j in e["jogos"] if fonte in j["ext"])
            n_t = sum(len(e["jogos"]) for e in etapas)
            ocorr[t].append(f"{fonte}: {n_c} de {n_t} jogos com par nel{'e' if fonte == 'ogol' else 'a'}")
        datas_repetidas(etapas, ocorr[t])
        decidir_mando(etapas, ocorr[t])
        resolver_placares(t, etapas, ocorr[t])
        jogos = [j for e in etapas for j in e["jogos"]]
        sem_data = [j for j in jogos if not j["data"]]
        if sem_data and len(sem_data) < len(jogos):
            ocorr[t].append(f"{len(sem_data)} jogos sem data (sem par datado no ogol ou na RSSSF; ex.: {sem_data[0]['m']} x "
                            f"{sem_data[0]['v']} {sem_data[0]['gm']}-{sem_data[0]['gv']})")
        for j in jogos:
            for lado in ("m", "v"):
                nomes[j[lado]][f"wikipedia:{j['n' + lado]}" if j["fonte"].startswith("Wikipédia") else
                               f"rsssf:{j['n' + lado]}"].add(t)
        for x in rs:
            if x["etapa"] is not None:
                for lado in ("m", "v"):
                    nomes[x[lado]][f"rsssf:{x['n' + lado]}"].add(t)
        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        for e in etapas:
            calc = calc_etapa(e)
            aj_w = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            erros = {}
            for fonte, url, rows, f_pub in (("Wikipédia", url_wiki(t), e["wiki"], pub_wiki),
                                            ("RSSSF", e["url_rs"], e["rs"], pub_rs)):
                if not rows:
                    continue
                erro = []
                for x in rows:
                    c = calc.get(x["clube"])
                    pub = f_pub(x)
                    # (a RSSSF nem sempre marca a punição na linha: sem a marca, vale a tabela sem punição ou com a
                    # da Wikipédia, a que fechar; a punição aplicada depois da fase regular não está na tabela dela)
                    cands = [x["ajuste"] or 0] if fonte == "Wikipédia" or x["ajuste"] is not None else \
                        [0, aj_w.get(x["clube"], 0)]
                    aj = next((a for a in cands if c and c[6] + a == pub[6]), cands[0])
                    meu = (c[:6] + [c[6] + aj]) if c else None
                    if pub != meu:
                        erro.append((x["clube"], pub, meu))
                    nomes[x["clube"]][f"{'wikipedia' if fonte == 'Wikipédia' else 'rsssf'}:{x['nome']}"].add(t)
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": None, "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), "jogos": pub[0], "vitorias": pub[1], "empates": pub[2],
                        "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5], "pontos": pub[6], "fonte": url})
                erros[fonte] = erro
                if erro:
                    divergentes += 1
                else:
                    conferidas += 1
            rot = f" ({e['fase']})" if len(etapas) > 1 else ""
            for fonte, erro in erros.items():
                outra = [f_ for f_ in erros if f_ != fonte]
                for c, pub, meu in erro[:8]:
                    fecha = outra and c not in {x[0] for x in erros[outra[0]]}
                    ocorr[t].append(f"tabela{rot} da {fonte} x jogos — {c} tabela {pub} jogos {meu}"
                                    + (f" (a tabela da {outra[0]} fecha com os jogos)" if fecha else ""))
            esp = esperados_fase(e)
            if esp is not None and len(e["jogos"]) != esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para os {esp} da tabela publicada")
        # ---- classificação final: a ordem da tabela da Wikipédia (a da temporada inteira)
        ordem = [x["clube"] for x in tb["ativos"]]
        numeros = calcular(jogos)
        aj_f = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}

        def chave(c, crit):
            j_, v_, e_, d_, gp, gc, p = numeros[c]
            p += aj_f[c]
            return ((-(p / j_ if j_ else 0),) if crit == "media" else ()) + (-p, -(gp - gc), -gp)
        crit = "media" if t in ORDEM_MEDIA else "saldo"
        if split(t):   # (a ordem do split: os 6 do grupo do título à frente, cada grupo pela sua tabela)
            calc_ordem = (sorted(ordem[:6], key=lambda c: chave(c, crit)) + sorted(ordem[6:], key=lambda c: chave(c, crit)))
        else:
            calc_ordem = sorted(ordem, key=lambda c: chave(c, crit))
        if calc_ordem != ordem:
            d_ = [c for c, d in zip(ordem, calc_ordem) if c != d]
            ocorr[t].append(f"o critério calculado ({'média de pontos por jogo, ' if crit == 'media' else ''}pontos, saldo, gols "
                            f"marcados) não reproduz a ordem oficial em {len(d_)} posições (ex.: {d_[:2]}): fica a da "
                            f"Wikipédia")
        criterios[t] = (crit, calc_ordem == ordem)
        prox = TEMPORADAS[TEMPORADAS.index(t) + 1] if t != TEMPORADAS[-1] else PROXIMA
        rebaixados = set()
        for c in ordem:
            if c not in clubes_de[prox]:
                if (t, c) in NAO_REBAIXADOS:
                    ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                else:
                    rebaixados.add(c)
        marca = {x["clube"] for x in tb["ativos"] if "R" in re.split(r"[,\s]+", x["status"] or "")
                 or x["resultado"] in ("R", "REL")}
        marca -= {c for (t_, c) in NAO_REBAIXADOS if t_ == t}
        if marca != rebaixados:
            ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                            f"({', '.join(sorted(marca)) or '—'})")
        if t in INTERROMPIDA:
            ocorr[t].append(INTERROMPIDA_TEXTO[t])
            if t not in INTERROMPIDA_COM_QUEDA:
                rebaixados = set()
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        campeao = ordem[0]
        nome_c = camp_rs.get(t)
        if clubes.esd(nome_c or "", t) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_c} (classificação: {campeao})")
        notas_tb = {}
        for x in tb["ativos"]:
            txt_n = x["nota"] or x["hth"]
            if txt_n:
                try:
                    notas_tb[x["clube"]] = notas_wiki.traduzir(txt_n)
                except KeyError as k:
                    notas_tb[x["clube"]] = None
                    ocorr[t].append(f"nota da tabela sem tradução: {k}")
        punicao = {}
        for pos, c in enumerate(ordem, 1):
            j_, v_, e_, d_, gp, gc, p = numeros[c]
            aj = aj_f[c]
            if aj:
                punicao[c] = aj
            obs = [notas_tb.get(c), OBS_CLUBE.get((t, c))]
            if (t, c) in NAO_REBAIXADOS:
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            if t in ORDEM_MEDIA:
                obs.append(f"média de {(p + aj) / j_:.2f} pontos por jogo".replace(".", ","))
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": "Wikipédia (ordem oficial" + (", pela média de pontos por jogo)" if t in ORDEM_MEDIA else ")"),
                "observacao": junta(*obs)})
        # ---- partidas e gols
        if all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"], j["rodada"] or 0, ORDEM_FASES[j["fase"]], j["m"], j["v"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES[j["fase"]], j["data"] or "9999", j["rodada"] or 99, j["m"], j["v"],
                                      j["gm"], j["gv"]))
        gols_ano = autor_ano = espn_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            obs = j["obs"]
            if j.get("data_rs"):
                obs = junta(obs, f"a RSSSF dá a data {j['data_rs']}")
            obs = junta(obs, iv_rsssf(t, j))
            obs = junta(obs, j.get("nota_d246"))
            x_es = espn_do_jogo(t, j, espn_dia)   # (a hora pela ordem das fontes: hora_jogo, PE-57)
            hora = hora_jogo(t, j, x_es)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": None, "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": None, "penaltis_visitante": None,
                "resultado_especial": j["especial"], "estadio": None, "cidade": None, "publico": j["publico"],
                "fonte": j["fonte"] + (" + ESPN" if x_es else ""),
                "fonte_id": "|".join(i for i in (j["fonte_id"], f"espn:{x_es['id']}" if x_es else None) if i) or None,
                "gols_texto": None, "observacao": obs, "arbitro": None, "_derrota_dois": False})
            gols_ano += j["gm"] + j["gv"]
            if j["especial"]:
                continue
            gl, fonte_g = None, None
            rsx = j["ext"].get("RSSSF")
            if j.get("gols_rs") and rsx and rsx[2] in ("igual",) and (rsx[0], rsx[1]) == (j["gm"], j["gv"]):
                au = rsssf_wal.autores(j["gols_rs"], j["gm"], j["gv"])
                if au:
                    gl = [("home", *g) for g in au[0]] + [("away", *g) for g in au[1]]
                    fonte_g = "RSSSF"
            if gl is None and j["data"]:
                cands = [x for x in espn_dia.get(j["data"], [])
                         if (clubes.esd(x["mandante"], t), clubes.esd(x["visitante"], t)) == (j["m"], j["v"])]
                if len(cands) == 1 and (int(cands[0]["gols_mandante"]), int(cands[0]["gols_visitante"])) == (j["gm"], j["gv"]):
                    gl = gols_espn(cands[0], j)
                    fonte_g = "ESPN" if gl else None
                    n_espn["casados" if gl else "sem_fechar"] += 1
            if gl:
                for lado, nome, mi, ac, tipo in gl:
                    tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(j["m"] if lado == "home" else j["v"]),
                                        "jogador": nome, "minuto": mi, "acrescimo": ac, "tipo": tipo, "fonte": fonte_g})
                autor_ano += j["gm"] + j["gv"]
                espn_ano += fonte_g == "ESPN"
        if HORA_TROCADA.get(t):   # (PE-57: hora_jogo)
            js_ = HORA_TROCADA[t]
            ocorr[t].append(f"{len(js_)} jogo{'s' if len(js_) > 1 else ''} com outra hora que a do ogol, pela ordem única das "
                            f"fontes de hora (duas que concordam valem contra uma; sem isso, a ESPN e depois o ogol): "
                            + "; ".join(js_[:5]) + (f"; e mais {len(js_) - 5}" if len(js_) > 5 else ""))
        if N_D228.get(t):   # (D-228: iv_rsssf)
            n_ = N_D228[t]
            ocorr[t].append(f"{n_['sob intervalo']} jogos de rodadas de vários dias na RSSSF (\"Round 5 [Sep 18,19]\", sem o dia "
                            f"de cada jogo; D-228): " + (f"{n_['sem data']} sem data, com o intervalo na observação" if n_['sem data']
                                                         else "") + ("; " if n_['sem data'] and n_['com data'] else "")
                            + (f"{n_['com data']} com o dia do ogol ({n_['fora']} fora do intervalo, com o aviso na "
                               f"observação)" if n_['com data'] else ""))
        # ---- classificação rodada a rodada (liga de uma fase com todas as rodadas)
        if len(etapas) == 1 and all(j["rodada"] for j in jogos):
            pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
            for r in sorted({j["rodada"] for j in jogos}):
                ate = [j for j in jogos if j["rodada"] <= r]
                parcial = calcular(ate)
                for pos, c in enumerate(sorted(sorted(parcial), key=lambda c: (-(parcial[c][6] + aj_f.get(c, 0)),
                                                                                  -(parcial[c][4] - parcial[c][5]),
                                                                                  -parcial[c][4])), 1):
                    jj, v_, e_, d_, gp, gc, p = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos,
                        "pontos": p + aj_f.get(c, 0), "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_,
                        "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})
        # ---- edição, fases, conferência
        pun = "; ".join(f"{c} {v:+d} ponto{'s' if abs(v) > 1 else ''}" for c, v in sorted(punicao.items()))
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": 3, "pontos_empate": None, "pontos_derrota": None,
            "formato": formato_edicao(t, etapas, jogos),
            "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(ordem[1]), "co_campeao": None,
            "fontes": " + ".join(x for x in ("Wikipédia", "ogol" if og else "", "RSSSF", "ESPN" if espn_ano else "") if x),
            "observacao": junta(f"punições: {pun}" if pun else "", NOTA_EDICAO.get(t)), "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols, gols marcados",
                    "media": "média de pontos por jogo (temporada interrompida), pontos, saldo de gols"}
        # (com todas as datas, pela data do 1º jogo da fase: em 2013/14 o grupo de rebaixamento começou antes do grupo do
        # título; sem data, pela ordem fixa)
        ini_f = {e["fase"]: min((j["data"] for j in e["jogos"] if j["data"]), default=None) for e in etapas}
        com_datas = all(ini_f.values())
        for k, e in enumerate(sorted(etapas, key=lambda e: ((ini_f[e["fase"]] if com_datas else ""),
                                                            ORDEM_FASES[e["fase"]])), 1):
            tab["fases"].append({"temporada": t, "ordem": k, "fase": e["fase"],
                                 "tipo": "liga" if e["fase"] in ("Liga", "Primeira fase") else "grupos",
                                 "num_grupos": None if e["fase"] in ("Liga", "Primeira fase") else 1,
                                 "formato_serie": "pontos_corridos",
                                 "criterio": crit_txt["saldo" if e["fase"] == "Primeira fase" else crit]
                                 + ("; pontos acumulados com a fase regular" if e["acumula"] else "")})
        esperados = sum(pub_wiki(x)[0] for x in tb["ativos"]) // 2
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados,
                                   "tabelas_conferidas": conferidas, "tabelas_divergentes": divergentes, "gols": gols_ano,
                                   "gols_com_autor": autor_ano,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_c or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes, clubes.exibicao(campeao),
                           pun))
        print(f"{t}: {len(jogos)} jogos ({esperados} esperados), {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} "
              f"div, autores {autor_ano}, campeão {campeao}", flush=True)

    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join(f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items()))})
    tab["paises"] = [{"codigo": "WAL", "nome": "País de Gales", "confederacao": "UEFA"}]
    tab["artilheiros"] = []
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, criterios, n_espn)


def hora_texto(tab: dict) -> str:
    """O parágrafo da hora no relatório (PE-T1)."""
    ids = [i[5:] for x in tab["partidas"] for i in (x["fonte_id"] or "").split("|") if i.startswith("ogol:")]
    n_meia = sum(1 for i in ids if i in MEIA_NOITE_OGOL)
    outro = sum(len(outro_dia(t, tab)) for t in sorted(OUTRO_DIA))
    return (f"**Hora:** a hora local do País de Gales (PE-T1), em {sum(1 for x in tab['partidas'] if x['hora'])} jogos, "
            f"pela ordem única das fontes (PE-57, decisão do Guilherme de 25/12/2026): duas que concordam valem contra uma; "
            f"sem isso, a da ESPN (desde 2010/11; UTC, no dia do jogo, com o mesmo par e o mesmo placar; "
            f"{HORA_ESPN['trocou']} jogos com ela no lugar da do ogol e {HORA_ESPN['encheu']} sem a do ogol), depois a do "
            f"ogol, que vem no horário de Brasília, passada para o fuso da liga (`coleta/comum-europa/fuso.py`). "
            f"{n_meia} jogos do ogol sem hora (o ogol mostra a meia-noite do dia seguinte na Europa Central, de 19:00 a "
            f"21:00 em Brasília; quase todos de 1999/2000 a 2001/02) ficam sem hora. "
            + (f"{outro} jogos com a hora local noutro dia ficam sem hora (nas ocorrências da temporada)." if outro else "Nenhum jogo muda de dia com a conversão."))


def relatorio(linhas, ocorr, tab, criterios, n_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    autores = len(tab["gols"])
    por_fonte = Counter(g["fonte"] for g in tab["gols"])
    ok_crit = sum(1 for _, ok in criterios.values() if ok)
    out = [
        "# Campeonato Galês — coleta de dados", "",
        "Gerado por `python coleta/wal-1/importar.py`. Pacote em `data/coleta/wal-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1992/93 a 2025/26: os títulos \"League of Wales\" da lista da RSSSF (walchamp.html). "
        "Ficam de fora os play-offs de vaga europeia (desde 2010/11), as barragens e promoções com a 2ª divisão, as ligas "
        "regionais de antes de 1992 e 2026/27.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols ({autores} com autor: "
        f"{por_fonte.get('RSSSF', 0)} da RSSSF e {por_fonte.get('ESPN', 0)} da ESPN), {len(tab['clubes'])} clubes. Sem "
        "cartões.", "",
        hora_texto(tab), "",
        "**Fontes:**",
        "- Wikipédia (en): a matriz de resultados de cada temporada (desde 2010/11, a da fase regular e as dos dois grupos do "
        "split; em 2019/20 só a da fase regular), base dos jogos; a tabela da temporada (ordem oficial, ajustes, notas; desde "
        "2010/11 com os pontos acumulados, os 6 primeiros no grupo do título);",
        "- ogol (zerozero: \"liga-pais-de-gales/248\"): data, hora, rodada e o código dos jogos de 1993/94 e desde 1999/00 (as "
        "edições de 1994/95 a 1998/99 vêm vazias e a de 1992/93 sem datas), casados pelo par e pelo placar em cada fase; "
        "calendários em `data/cache/ogol-wal-1/`; a 2026/27, para saber quem caiu em 2025/26;",
        "- RSSSF (tablesw): as tabelas de cada temporada (desde 2010/11 a da fase regular e as do split, acumuladas); as rodadas "
        "de 1998/99 a 2024/25 (em 2010/11 só as 12 primeiras; a data, a rodada, os autores dos gols, sobretudo de 1999/2000 a "
        "2004/05, e o 3º placar); os jogos por data de 1995/96 (com o público); a matriz de 1997/98; a lista de campeões "
        "(walchamp.html);",
        f"- ESPN (\"wal.1\"): os autores dos gols de 2010/11 a 2024/25 (a ESPN não tem 2025/26), nos jogos que ela tem "
        f"({n_espn.get('casados', 0)} "
        f"casados pelo dia, pelo par e pelo placar; {n_espn.get('sem_fechar', 0)} sem os gols fechando com o placar ficam "
        "sem autores).", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF) é comparada com a tabela calculada dos jogos, fase a fase (as "
        "do split com os jogos da fase regular). Placar da matriz diferente do ogol ou da RSSSF: fica o que fecha melhor com as "
        "tabelas da fase; no empate, o das duas outras fontes quando concordam. O mando da matriz só muda quando o ogol e a "
        "RSSSF concordam com a outra casa. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de "
        "buscar o motivo (D-18). 3 pontos por vitória em todas as temporadas.", "",
        "**Formatos:** pontos corridos em turno e returno até 2009/10 (17 a 21 clubes); desde 2010/11, 12 clubes, 22 rodadas "
        "e o split (6 + 6, mais 10 rodadas, com os pontos acumulados). 2019/20 interrompida (média de pontos por jogo).", "",
        f"**Desempate:** pontos, saldo de gols, gols marcados (a ordem oficial reproduzida em {ok_crit} das {len(criterios)} "
        "temporadas; em 2019/20 a média de pontos por jogo).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) + outro_dia(t, tab) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_wal.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026 (`data/coleta/wal-1/wikipedia/"
        "_redirecionamentos.json`): o The New Saints com o Llansantffraid, o TNS Llansantffraid e o Total Network Solutions; o "
        "Barry Town no Barry Town United; o Llanelli no Llanelli Town; o Neath Athletic no Neath; os nomes de patrocínio do "
        "Cefn Druids no Cefn Druids; o Conwy United no Conwy Borough.",
        "- O Inter Cardiff de 1990 a 2000 (Inter CableTel, \"Inter Cable-Tel\" na RSSSF) é o artigo Inter Cardiff F.C.; o "
        "UWIC Inter Cardiff de 2000/01 e o Cardiff Metropolitan University são o Cardiff Met. A Wikipédia liga o Inter Cardiff "
        "de 1992/93, 1997/98 e 1998/99 ao artigo do UWIC: corrigido (LINK_NOME).",
        "- Ficam separados, por terem artigo próprio: Briton Ferry Athletic e Briton Ferry Llansawel.",
        "- Nas fontes sem link (ogol, RSSSF): o código do ogol e os padrões do cadastro; os nomes curtos das rodadas da RSSSF "
        "entre os clubes da temporada (`nome_rs_curto`, com `NOMES_EPOCA`).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Datas de 1992/93, 1994/95, 1996/97 e 1997/98:** nenhuma fonte tem a data jogo a jogo (o ogol tem 1992/93 sem "
        "datas e com as rodadas R1 a R40 numa liga de 38 rodadas; as edições de 1994/95 a 1998/99 vêm vazias; a RSSSF só tem as "
        "tabelas e, em 1997/98, a matriz); esses jogos ficam só com o placar da matriz.",
        "- **Rodadas antes de 1998/99:** só em 1993/94 (o ogol); 1995/96 tem a data e não a rodada.",
        "- **2010/11 e 2025/26:** a RSSSF só tem 12 rodadas em 2010/11 e nenhuma em 2025/26; a data, a hora e a rodada são as "
        "do ogol.",
        "- **Autores dos gols:** só onde a RSSSF os dá (sobretudo de 1999/2000 a 2004/05) e nos jogos que a ESPN tem (de "
        "2010/11 a 2024/25); as fichas do ogol não foram baixadas.",
        "- **Artilheiros, cartões, estádio, árbitro e o público (fora 1995/96):** não há fonte em lote.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
