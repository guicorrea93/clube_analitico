"""Monta o pacote do campeonato dinamarquês (den-1), 1912/13 a 2025/26, e o relatório docs/coleta/den-1.md.

Eras e bases de jogos:
- Landsfodboldturneringen (1912/13 a 1926/27): o campeão de Copenhague (tabela da Wikipédia, sem os jogos) e o
  mata-mata das províncias, com a final nacional e os jogos extras (listas e fichas da Wikipédia);
- 1928/29: duas fases, só as tabelas da RSSSF (denhist.html; a Wikipédia não tem o artigo);
- Danmarksturneringen (1929/30 a 1939/40): liga, só a tabela (nenhuma fonte em lote tem os jogos);
- torneio da guerra (1940/41 a 1944/45): as tabelas das séries regionais e o mata-mata (Wikipédia);
- 1945/46 a 1990: a matriz de resultados da Wikipédia (en), sem data nem rodada;
- de 1991 em diante: o calendário do ogol (data, hora e rodada), o clube pelo código do ogol; a fase regular é o
  primeiro encontro de cada par (o ogol não numera todas as rodadas); grupos do título, de classificação e de
  rebaixamento pelas tabelas da Wikipédia. Conferido com a matriz da Wikipédia, a página da temporada da RSSSF (desde
  1995/96) e o football-data (desde 2012/13). Gols e cartões da ESPN (desde 2006/07), casada pela data e pelo placar;
  autores dos gols da RSSSF onde a ESPN não tem (quando a conta fecha).
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (denhist.html, 1927-1998). Campeões: RSSSF (denchamp.html);
artilheiros: RSSSF (dentops.html), completada e com a grafia dos nomes pela da.wikipedia (Topscorere i
Danmarksturneringen i fodbold; DEN1-002, DEN1-003). Datas e público de 1945/46 a 1990: haslund.info (DEN1-004), quando o
placar é o mesmo da matriz da Wikipédia.

Pontos: 2-1-0 até 1994/95, 3-1-0 depois. De 1991/92 a 1994/95, o grupo final começa com metade dos pontos do outono (em
`ajuste_pontos`).

Escopo (Guilherme, 25/11/2026): ver coleta/den-1/edicoes.py.

Uso: python coleta/den-1/importar.py
"""
from __future__ import annotations

import csv
import html as html_m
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
import clubes_den as clubes  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import rebaixados as rebaixados_m  # noqa: E402
import rsssf_cze as rsssf  # noqa: E402
import wiki_gre  # noqa: E402
from edicoes import DADOS, GUERRA, LANDS, LIGA_ANTIGA, RAIZ, TEMPORADAS, ano_fim, ano_inicio, nome_oficial, wiki_titulo  # noqa: E402
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "den-1.md"
LOCAL = fuso.fuso("den-1")   # fuso dos jogos (FUSO_LIGA de coleta/comum-europa/fuso.py)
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
    elif fuso.mudou_dia(data, hora, "ogol", "den-1"):
        MARCAS[(t, "dia")].append(f"{jogo} ({data}, {hora[:5]} no ogol)")
        return None
    else:
        local = fuso.hora_local(data, hora, "ogol", "den-1")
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
    txt = (f"**Hora:** a hora local do jogo, no horário de Copenhague (`{LOCAL.key}`; PE-T1): "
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
PENALTIS: set = set()
URL_HIST = "https://www.rsssf.org/tablesd/denhist.html"

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Grupos": 1, "Torneio provincial": 2, "Série 1, mata-mata": 2,
               "Campeonato de Copenhague": 1, "Fase final": 3, "Grupo do título": 4, "Grupo de classificação": 5,
               "Grupo de rebaixamento": 6, "Quartas de final": 7, "Semifinal": 8, "Final": 9, "Desempate da final": 10,
               "Play-off europeu": 11, "Play-off de rebaixamento": 12}
# nomes das tabelas da RSSSF de 1928/29 (a Wikipédia não tem a temporada) -> chave
RS_1928 = {"Aalborg Freja": "Aalborg Freja", "Fredericia": "Fredericia BK", "FIF Hillerød": "Frederiksborg IF",
           "HIK": "Hellerup", "Korsør Boldklub": "Korsør", "Frem Saxkøbing": "Frem Saxkøbing", "Viktoria": "BK Viktoria",
           "Viking Rønne": "Viking Rønne", "ØB": "Østerbro BK", "Haslev": "Haslev", "Horsens fS": "AC Horsens",
           "B 1901": "Nykøbing FC", "Esbjerg fB": "Esbjerg", "Skovshoved IF": "Skovshoved", "BK Frem": "Frem",
           "B 93": "B.93", "Fremad Amager": "Fremad Amager"}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL = {
    "8811796": ("2022-08-08", 3, 1, "o ogol repete aqui o 2-2 de 21/04/2023; o football-data e a matriz da Wikipédia dão 3-1 "
                                    "em 08/08/2022"),
}
# temporadas em que o ogol não tem jogos que o football-data tem (os grupos de classificação de 2016/17)
COMPLETA_FD = {"2016/17"}
# D-64 c (Guilherme, 04/12/2026; DEN1-006): o clube de base fica separado da "overbygning" que o sucedeu. Chave do
# cadastro -> [(última temporada do clube de base, chave do clube de base)]
EPOCAS = {
    "Nykøbing FC": [("9999", "B 1901")],          # Nykøbing FC: fusão de B 1901 e B 1921 em 2013; na 1ª divisão só o B 1901
    "AC Horsens": [("1993/94", "Horsens fS")],    # AC Horsens: overbygning de 1994 (Horsens fS e FC Horsens)
    "SønderjyskE": [("2003/04", "Haderslev FK")],  # SønderjyskE: overbygning de 2004 (Haderslev FK e outros)
    "Helsingør": [("2004/05", "Helsingør IF")],   # FC Helsingør: Elite 3000, overbygning de 2005
}


def nova(c: str, t: str) -> str:
    """Chave do clube na temporada t (EPOCAS)."""
    for ate, chave in EPOCAS.get(c, []):
        if t <= ate:
            return chave
    return c


def separar_por_epoca(tab, nomes) -> None:
    """Troca o clube pela chave da época em todas as tabelas do pacote e nos nomes das fontes (EPOCAS)."""
    exib = {clubes.exibicao(c): c for c in EPOCAS}
    temporada_de = {p["id"]: p["temporada"] for p in tab["partidas"]}
    for nome_tab, linhas in tab.items():
        for x in linhas:
            t = x.get("temporada") or temporada_de.get(x.get("partida_id"))
            if not t:
                continue
            for campo in ("clube", "mandante", "visitante", "campeao", "vice", "co_campeao"):
                if x.get(campo) in exib:
                    x[campo] = clubes.exibicao(nova(exib[x[campo]], t))
    for c in EPOCAS:
        for fonte, ts in list(nomes.get(c, {}).items()):
            for t in list(ts):
                if nova(c, t) != c:
                    nomes[nova(c, t)][fonte].add(t)
                    ts.discard(t)
            if not ts:
                del nomes[c][fonte]
        if c in nomes and not nomes[c]:
            del nomes[c]


# jogo anulado pela DBU, com os 2 pontos dados a um clube e os gols fora das tabelas oficiais (DEN1-001; haslund.info "UHT",
# Wikipédia dinamarquesa e RSSSF): (temporada, mandante, visitante, na matriz) -> (vencedor, motivo). A matriz da Wikipédia
# traz um placar que não existiu; o jogo fica com os gols vazios
ANULADOS = {
    ("1951/52", "AB", "Skovshoved"): ("AB", "o AB 3-3 Skovshoved de 26/08/1951 foi anulado (jogador irregular do Skovshoved)"),
    ("1951/52", "Skovshoved", "B 1903"): ("B 1903", "o Skovshoved 2-2 B 1903 de 29/08/1951 foi anulado (jogador irregular do "
                                                    "Skovshoved)"),
    ("1965", "B 1913", "B 1909"): ("B 1913", "o B 1909 2-1 B 1913 de 29/04/1965 foi anulado (jogador irregular, John "
                                             "Danielsen)"),
}
DECIDIDOS = {
    ("2002/03", "Silkeborg", "AB"): (3, 0, "3-1 no campo; dado como 3-0 porque o AB escalou um jogador irregular (Lennart "
                                           "Lynge Larsen) (RSSSF)"),
    ("2002/03", "AB", "Midtjylland"): (0, 3, "1-2 no campo; dado como 0-3 porque o AB escalou um jogador irregular "
                                             "(Lennart Lynge Larsen) (RSSSF)"),
    ("2006/07", "Esbjerg", "Silkeborg", "2007-04-22"): (0, 3, "1-2 no campo; dado como 0-3 porque o Esbjerg escalou um jogador "
                                               "irregular (nota da Wikipédia; a ESPN e as tabelas dão 0-3)"),
}
NAO_REBAIXADOS = {("1991/92", "B 1903"): "fundiu-se com o KB e formou o FC København em 1992"}
EXPLICACOES: dict[str, list[str]] = {
    "1990": ["haslund.info (DEN1-004): as linhas do AGF e do B 1903 (jogos em casa) têm outros placares; com elas o B 1903 "
             "faria 8 V, 10 E, 8 D, 32-32, e a tabela oficial, que bate com a matriz da Wikipédia, é 10 V, 11 E, 5 D, 44-27. "
             "Esses 26 jogos ficam sem data (a data do haslund só entra com o mesmo placar)"],
}

COMPETICAO = {
    "slug": "den-1", "nome": "Campeonato Dinamarquês", "nome_curto": "Dinamarquês", "tipo": "liga", "nivel": 1,
    "pais": "DEN", "pais_nome": "Dinamarca", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Dinamarquês", "menu_painel": "Dinamarca · 1ª divisão",
    "do_painel": "do Campeonato Dinamarquês", "o_painel": "o Campeonato Dinamarquês",
    "observacao": "Os 112 títulos que a federação (DBU) reconhece, desde 1912/13: Landsfodboldturneringen (1912/13-1926/27, "
                  "o campeão de Copenhague contra o das províncias), Danmarksturneringen (liga desde 1928/29), torneio da "
                  "guerra (1940/41-1944/45), 1. division e, desde 1991, Superligaen. Não inclui o campeonato de Copenhague "
                  "de 1889 a 1912 (regional), 1914/15 (suspenso) nem 1927/28 (sem campeão).",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + ["2026/27"])}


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
    """Tabelas (clube pelo link), matrizes (blocos; pênaltis de 1987 à parte) e o texto."""
    txt = texto_wiki(t)
    cod, vis = {}, {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, alvo.strip())
        vis.setdefault((nome or alvo).strip(), alvo.strip())

    def ident(alvo: str | None, nome: str) -> str:
        c = clubes.link(alvo) if alvo else None
        c = c or clubes.link(vis.get((nome or "").strip())) or clubes.VISIVEIS.get((nome or "").strip())
        if c is None:
            raise SystemExit(f"{t}: clube da Wikipédia sem cadastro: {nome} ({alvo})")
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
            # o código da tabela vale para a matriz do mesmo artigo (1976: a matriz liga o Randers Freja ao Randers FC)
            ma = tbl_cod.get(a) or ident(alvos.get(a) or cod.get(a), g["nomes"].get(a, a))
            mb = tbl_cod.get(b) or ident(alvos.get(b) or cod.get(b), g["nomes"].get(b, b))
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
    for o in json.loads((DADOS / "ogol" / f"den1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
        if o["resultado"] in ("ADI", "ANU"):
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
                    "especial": None, "obs": (f"data e placar corrigidos: {corr[3]}" if corr else None), "pen": None})
    return res


def football_data() -> dict[str, list[dict]]:
    res = defaultdict(list)
    with open(DADOS / "football-data" / "DNK.csv", encoding="utf-8-sig") as f:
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
    for arq in sorted((DADOS / "espn").glob("den1_*.json")):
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
    t = rsssf.texto(DADOS / "rsssf" / "denchamp.html")
    return {m.group(1): re.sub(r"\s*\(.*\)\s*$", "", m.group(2)).strip()
            for m in re.finditer(r"^(\d{4}(?:/\d{2})?)\s+([^\s\d\[].*?)\s*$", t, re.M)}


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    from edicoes import rsssf_urls
    for url in rsssf_urls(t):
        arq = DADOS / "rsssf" / url.rsplit("/", 1)[1]
        if arq.exists():
            return rsssf.texto(arq), url
    return None


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra (o ponto a mais do vencedor nos pênaltis de 1987)."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j.get("vencedor_mesa"):   # anulado, vitória dada fora de campo, sem gols na tabela (DEN1-001)
            for c in (j["m"], j["v"]):
                t[c][0] += 1
                k = 1 if c == j["vencedor_mesa"] else 3
                t[c][k] += 1
                t[c][6] += pts[k - 1]
            continue
        if j["gm"] is None:
            continue
        for c, gp, gc in ((j["m"], j["gm"], j["gv"]), (j["v"], j["gv"], j["gm"])):
            x = t[c]
            x[0] += 1; x[4] += gp; x[5] += gc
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
            pts[0] * v + pts[1] * e + (x["ajuste"] or 0) + x.get("bonus", 0)]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
ROD_PT = {"first round": "1ª fase", "second round": "2ª fase", "third round": "3ª fase", "preliminary round": "Preliminar",
          "semi-finals": "Semifinal", "semifinal": "Semifinal", "final": "Final", "phase 2": "Fase 2", "phase 3": "Fase 3"}


def _fase_ko(caminho: list[str]) -> tuple[str, str | None] | None:
    j = " > ".join(caminho).lower()
    if "replay" in j:
        return ("Desempate da final", None)
    if "provinc" in j:
        rod = next((v for k, v in ROD_PT.items() if k in j), None)
        return ("Torneio provincial", rod)
    if "series 1, phase" in j:
        return ("Série 1, mata-mata", "Fase 2" if "phase 2" in j else "Fase 3")
    if "quarterfinal" in j or "quarter-final" in j:
        return ("Quartas de final", None)
    if "semifinal" in j or "semi-final" in j:
        return ("Semifinal", None)
    if "final" in j:
        return ("Final", None)
    return None


def mata_mata(t: str, W: dict, ocorr: list[str]) -> list[dict]:
    """Listas ("*[[A]] 3-1 [[B]]", com "**X was awarded winner by lot") e fichas da Wikipédia, pela seção."""
    txt = W["texto"]
    jogos = []
    linhas = txt.split("\n")
    pos = 0
    for k, l in enumerate(linhas):
        m = re.match(r"^\*\s*\[\[([^\]|]+)(?:\|[^\]]*)?\]\]\s*(\d+)\s*[-–]\s*(\d+)\s*\[\[([^\]|]+)", l)
        if m:
            fase = _fase_ko(W["caminho"](pos))
            if fase:
                a, b = W["ident"](m.group(1), m.group(1)), W["ident"](m.group(4), m.group(4))
                gm, gv = int(m.group(2)), int(m.group(3))
                venc = a if gm > gv else b if gv > gm else None
                obs = None
                if venc is None and k + 1 < len(linhas):
                    s = re.match(r"^\*\*\s*\[?\[?([^\]|]+?)(?:\|[^\]]*)?\]?\]?\s+was awarded winner by lot", linhas[k + 1])
                    if s:
                        venc = W["ident"](s.group(1).strip(), s.group(1).strip())
                        obs = f"empate; {venc} classificado por sorteio"
                jogos.append({"m": a, "v": b, "nm": a, "nv": b, "gm": gm, "gv": gv, "fase": fase[0], "grupo": fase[1],
                              "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (lista)", "fonte_id": None,
                              "especial": None, "pen": None, "venc": venc, "obs": obs})
        pos += len(l) + 1
    for f in wiki_gre.ler(txt)["jogos"]:
        if f["fonte"] == "matriz":
            continue
        fase = _fase_ko(f["secao"])
        if not fase:
            continue
        a, b = W["ident"](f["tm"], f["nm"]), W["ident"](f["tv"], f["nv"])
        venc = a if f["gm"] > f["gv"] else b if f["gv"] > f["gm"] else None
        jogos.append({"m": a, "v": b, "nm": f["nm"], "nv": f["nv"], "gm": f["gm"], "gv": f["gv"], "fase": fase[0],
                      "grupo": fase[1], "rodada": None, "data": f["data"], "hora": None, "fonte": "Wikipédia (ficha)",
                      "fonte_id": None, "especial": None, "pen": None, "venc": venc,
                      "obs": "com prorrogação" if f["extra"] else None})
    for j in jogos:
        if j["fase"] == "Desempate da final":
            j["obs"] = "; ".join(x for x in ("jogo extra da final", j["obs"]) if x)
    return jogos


def antigo_ko(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """Landsfodboldturneringen e torneio da guerra: tabelas sem jogos (Copenhague ou séries) e mata-mata."""
    etapas = []
    caminho = W["caminho"]
    for k, tb in enumerate(W["tbs"]):
        sec = caminho(tb["inicio"])
        if t in LANDS:
            fase, grupo = "Campeonato de Copenhague", None
        else:
            nome = (sec or [""])[-1]
            fase, grupo = "Grupos", nome.replace("Series", "Série").replace(", Phase 1", "")
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": [], "base": [], "sem_jogos": True})
    ko = mata_mata(t, W, ocorr)
    finais = [j for j in ko if j["fase"] in ("Final", "Desempate da final")]
    des = [j for j in finais if j["fase"] == "Desempate da final"]
    dec = (des or finais)[-1]
    if dec["venc"] is None:
        raise SystemExit(f"{t}: final sem vencedor")
    venc = dec["venc"]
    ordem = [venc, dec["v"] if dec["m"] == venc else dec["m"]]
    for fase in ("Semifinal", "Quartas de final"):
        for j in ko:
            if j["fase"] == fase:
                for c in (j["m"], j["v"]):
                    if c != j["venc"] and c not in ordem:
                        ordem.append(c)
    resto = []
    for e in etapas:
        for x in e["tb"]["ativos"]:
            if x["clube"] not in ordem:
                p = pub_wiki(x, pts)
                resto.append((x["posicao"], -p[6], -(p[4] - p[5]), -p[4], x["clube"]))
    ordem += [c for *_, c in sorted(resto)]
    for grupo in ("Final", "Semifinal", "3ª fase", "2ª fase", "1ª fase", "Preliminar", "Fase 3", "Fase 2"):
        for j in ko:
            if j["fase"] in ("Torneio provincial", "Série 1, mata-mata") and j["grupo"] == grupo:
                for c in (j["m"], j["v"]):
                    if c not in ordem and c != j["venc"]:
                        ordem.append(c)
    for j in ko:   # vencedores de fases que não chegaram adiante (o caminho incompleto na Wikipédia)
        for c in (j["m"], j["v"]):
            if c not in ordem:
                ordem.append(c)
    if t in LANDS:
        formato = ("o campeão de Copenhague (liga, só a tabela) contra o vencedor do mata-mata das províncias, na final "
                   "nacional")
    else:
        formato = "séries regionais (só as tabelas) e mata-mata entre os primeiros (quartas, semifinal e final)"
    return {"etapas": etapas, "jogos": ko, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (a final e o mata-mata, depois a tabela)", "numeros": "publicados", "ogol": False}


def tabelas_hist() -> dict[str, list[tuple[str, list[dict]]]]:
    """denhist.html: rótulo -> [(seção, linhas)]; linha "No. Team G W D L Gf Ga P"."""
    t = rsssf.texto(DADOS / "rsssf" / "denhist.html")
    t = t[t.find("Final Tables 1927 - 1998"):]
    res, rot, sec = defaultdict(list), None, ""
    for l in t.split("\n"):
        m = re.match(r"^\s*(?:DANMARKSTURNERINGEN\s+)?(\d{4})\s*-\s*(\d{4})\s*$", l) or \
            re.match(r"^\s*(?:DANMARKSTURNERINGEN\s+)?(\d{4})()\s*$", l)
        if m:
            a, b = m.group(1), m.group(2)
            rot = f"{a}/{b[-2:]}" if b else a
            continue
        mm = re.match(r"^\s*(\d+)\s+(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(-?\d+)(?:\s+[^\d\s].*)?\s*$", l)
        if mm and rot:
            pos, nome, j, v, e, d, gp, gc, p = mm.groups()
            if not res[rot] or res[rot][-1][0] != sec:
                res[rot].append((sec, []))
            res[rot][-1][1].append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v),
                                    "empates": int(e), "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc),
                                    "pontos": int(p)})
        elif l.strip() and not l.startswith(("No.", "---")) and not mm:
            sec = l.strip()
    return res


def so_rsssf_1928(t: str, hist: dict, pts, ocorr: list[str]) -> dict:
    """1928/29: 5 séries de 5 e a fase final de 5, só pelas tabelas da RSSSF."""
    etapas = []
    for sec, linhas in hist[t]:
        tb_ativos = []
        for x in linhas:
            c = RS_1928.get(x["nome"]) or clubes.esd(x["nome"])
            if c is None:
                raise SystemExit(f"{t}: clube da RSSSF sem cadastro: {x['nome']}")
            tb_ativos.append(dict(x, clube=c, ajuste=0, nota="", hth="", status="", resultado="", bonus=0, ativo=True))
        final = "Final" in sec or "Slutrunden" in sec
        grupo = None if final else re.sub(r'^Series (\d+).*$', r'Série \1', sec)
        etapas.append({"fase": "Fase final" if final else "Grupos", "grupo": grupo,
                       "tb": {"ativos": tb_ativos, "times": tb_ativos}, "rs": None, "jogos": [], "base": [],
                       "sem_jogos": True, "fonte_tb": URL_HIST})
    fin = next(e for e in etapas if e["fase"] == "Fase final")
    ordem = [x["clube"] for x in fin["tb"]["ativos"]]
    resto = sorted(((x["posicao"], -x["pontos"], -(x["gols_pro"] - x["gols_contra"]), x["clube"])
                    for e in etapas if e is not fin for x in e["tb"]["ativos"] if x["clube"] not in ordem))
    ordem += [c for *_, c in resto]
    return {"etapas": etapas, "jogos": [], "ordem": ordem,
            "formato": "5 séries regionais de 5 e fase final de 5 (só as tabelas da RSSSF)",
            "fonte_ordem": "RSSSF (fase final, depois a posição na série)", "numeros": "publicados", "ogol": False}


def so_tabela(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": [], "base": [], "sem_jogos": True}
    return {"etapas": [e], "jogos": [], "ordem": [x["clube"] for x in tb["ativos"]],
            "formato": "pontos corridos (turno e returno); só a tabela (nenhuma fonte em lote tem os jogos)",
            "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": "publicados", "ogol": False}


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    cs = {x["clube"] for x in tb["ativos"]}
    js = []
    for b in W["blocos"]:
        if b["clubes"] != cs:
            ocorr.append(f"matriz da Wikipédia com outros clubes, fora do pacote: {sorted(b['clubes'])}")
            continue
        for j in b["jogos"]:
            js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": "Liga",
                       "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                       "fonte_id": None, "especial": None, "pen": None,
                       "obs": (f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else None)})
    for j in js:
        an = ANULADOS.get((t, j["m"], j["v"]))
        if an:
            j["vencedor_mesa"], j["gm"], j["gv"], j["especial"] = an[0], None, None, "awd"
            j["obs"] = f"jogo anulado; vitória dada ao {an[0]} fora de campo, sem gols na tabela: {an[1]}"
            ocorr.append(f"{j['m']} x {j['v']}: {j['obs']}")
    datadas = datas_haslund(t, js, ocorr)
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    turnos = "três turnos" if t == "1956/57" else "turno e returno"
    datas = ("datas do haslund.info" if datadas == len(js) else
             f"datas do haslund.info em {datadas} de {len(js)} jogos" if datadas else "sem datas (só a matriz de resultados)")
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": f"pontos corridos ({turnos}); {datas}",
            "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


def ler_haslund(t: str) -> dict[tuple[str, str], list[tuple]]:
    """haslund.info (DEN1-004): matriz "Hold" com "30.05<hr>2 - 1<hr>9900" em cada célula (data, placar do mandante, que é
    a linha, e público); as colunas seguem a ordem das linhas. Ano: o da temporada, ou nas de dois anos o 1º de julho em diante."""
    arq = DADOS / "haslund" / f"{t.replace('/', '-')}.html"
    if not arq.exists():
        return {}
    linhas = []
    for tr in re.split(r"<tr[^>]*>", arq.read_text(encoding="utf-8")):
        if "<hr size=1" not in tr:
            continue
        cels = [c for c in re.split(r"<td[^>]*>", tr)[1:]]
        if len(cels) < 3:
            continue
        nome = html_m.unescape(re.sub(r"<[^>]+>", "", cels[0])).strip()
        linhas.append((nome, cels[1:]))
    res = defaultdict(list)
    a1 = int(t[:4])
    for nome, cels in linhas:
        for i, c in enumerate(cels[:len(linhas)]):
            if i >= len(linhas) or linhas[i][0] == nome:
                continue
            # um jogo ou mais por célula (1956/57 teve três turnos): data ("12-10" uma vez), placar e público opcionais
            for d in re.finditer(r"(?:^|>)\s*(\d{1,2})[.-](\d{1,2})\s*(?=<hr)(?:<hr[^>]*>\s*(?:(\d+)\s*-\s*(\d+))?)?"
                                 r"(?:\s*<hr[^>]*>\s*(\d+)(?![.\d-]))?", c):
                mes = int(d.group(2))
                ano = (a1 if mes >= 7 else a1 + 1) if "/" in t else a1
                gm, gv, pub = (int(x) if x else None for x in d.group(3, 4, 5))
                res[(nome, linhas[i][0])].append((f"{ano}-{mes:02d}-{int(d.group(1)):02d}", gm, gv, pub or None))
    return res


def datas_haslund(t: str, js: list[dict], ocorr: list[str]) -> int:
    """Data de cada jogo da matriz da Wikipédia pelo haslund.info, quando o placar é o mesmo (os anulados do
    DEN1-001, sem placar no haslund, levam a data também). Devolve quantos jogos ficaram com data."""
    h = ler_haslund(t)
    if not h:
        return 0
    por_chave = defaultdict(list)
    for (m, v), xs in h.items():
        cm, cv = (CLUBE_DA.get(x) or clubes.esd(x) for x in (m, v))
        if cm is None or cv is None:
            ocorr.append(f"haslund.info: clube fora do cadastro ({m} x {v}); jogo sem data")
            continue
        por_chave[(nova(cm, t), nova(cv, t))].extend(xs)
    n, difs = 0, []
    for j in js:
        xs = por_chave.get((nova(j["m"], t), nova(j["v"], t)), [])
        x = next((x for x in xs if (x[1], x[2]) == (j["gm"], j["gv"])), None)
        if x is None and j.get("vencedor_mesa") and len(xs) == 1:
            x = xs[0]
        if x is None:
            difs.append(f"{j['m']} x {j['v']} {j['gm']}-{j['gv']} (haslund: "
                        + (", ".join(f"{y[1]}-{y[2]} em {y[0]}" for y in xs) or "sem o jogo") + ")")
            continue
        xs.remove(x)
        j["data"], j["publico"] = x[0], x[3]
        j["fonte"] += " + haslund.info (data)"
        n += 1
    if difs:
        ocorr.append(f"haslund.info: {len(difs)} jogo(s) sem data (placar diferente ou ausente): " + "; ".join(difs))
    # clube com dois jogos no mesmo dia pelo haslund (RC5-036): uma das datas é de outra célula ou de jogo adiado; sem 2ª
    # fonte jogo a jogo (a Wikipédia dinamarquesa não traz as datas), as duas ficam vazias
    por_dia = defaultdict(list)
    for j in js:
        if j["data"] and "haslund" in j["fonte"]:
            for c in (j["m"], j["v"]):
                por_dia[(c, j["data"])].append(j)
    duvida = {id(j): (j, d) for (c, d), lista in por_dia.items() if len(lista) > 1 for j in lista}
    for j, d in duvida.values():
        j["data"], j["publico"] = None, None
        j["fonte"] = j["fonte"].replace(" + haslund.info (data)", "")
        j["obs"] = "; ".join(x for x in (j.get("obs"), f"sem data: o haslund.info dá {d}, o mesmo dia de outro jogo de um "
                                                       f"dos clubes, sem 2ª fonte para saber qual está certa") if x)
        n -= 1
    if duvida:
        ocorr.append(f"haslund.info: {len(duvida)} jogos sem data (dois jogos do mesmo clube no mesmo dia, sem 2ª fonte; "
                     f"RC5-036)")
    return n


N_D228: Counter = Counter()   # jogos sob intervalo de datas na RSSSF (D-228), para o relatório


def datas_d228(t: str, jogos: list[dict], rs_jogos: list[dict], ocorr: list[str]) -> None:
    """D-228: o jogo que a página da RSSSF põe sob um intervalo de datas ("Round 2 [Aug 1,3]", "[Nov 20,21]") fica sem
    data, com "data entre ..." na observação, a não ser que outra fonte dê o dia exato. Fonte exata: o football-data ou a
    ESPN no mesmo dia; o ogol, quando dá dias diferentes aos jogos do mesmo intervalo (separa o jogo de sexta dos de
    domingo, ou põe o adiado no dia em que foi jogado). Quando o ogol põe todos os jogos do intervalo num dia só, esse é o
    dia da rodada, não o de cada jogo: ficam sem data. Fica a data exata que cai fora do intervalo (jogo adiado), com aviso.
    O jogo da RSSSF casa com o do pacote pelo par e pelo placar e, havendo mais de um (três turnos), pela rodada."""
    blocos = defaultdict(list)
    usados = set()
    for x in rs_jogos:
        if not x.get("intervalo"):
            continue
        cand = [j for j in jogos if (j["m"], j["v"]) == (x["cm"], x["cv"]) and (j["gm"], j["gv"]) == (x["gm"], x["gv"])
                and id(j) not in usados and j["data"]]
        if not cand:
            N_D228["sem par no pacote"] += 1
            continue
        j = min(cand, key=lambda j: abs((j["rodada"] or 0) - (x["rodada"] or 0)))
        usados.add(id(j))
        blocos[x["bloco"]].append((x["intervalo"], j))
    sem_d = fora = exatos = 0
    for lst in blocos.values():
        dias = {j["data"] for _, j in lst}
        rodada_toda = len(lst) > 1 and len(dias) == 1
        for iv, j in lst:
            outra = j.get("fd") or (j.get("espn") and j["espn"]["data"] == j["data"])
            obs = None
            if rodada_toda and not outra:
                d = date.fromisoformat(j["data"])
                obs = (f"{rsssf.texto_intervalo(iv)}; o ogol põe os {len(lst)} jogos do intervalo em "
                       f"{d.day:02d}/{d.month:02d}/{d.year}, o dia da rodada")
                j["data_ord"], j["data"], j["hora"] = j["data"], None, None
                sem_d += 1
            elif not iv[0] <= j["data"] <= iv[1]:
                obs = f"a RSSSF dá só o intervalo (entre {rsssf.dias_intervalo(iv)}); a data do ogol, que fica, cai fora dele"
                fora += 1
            else:
                exatos += 1
            if obs:
                j["obs"] = (j["obs"] + "; " if j.get("obs") else "") + obs
    N_D228["sob intervalo"] += sem_d + fora + exatos
    N_D228["sem data"] += sem_d
    N_D228["data exata de outra fonte"] += exatos + fora
    N_D228["fora do intervalo"] += fora
    if sem_d:
        ocorr.append(f"{sem_d} jogos sob intervalo de datas na RSSSF (\"Round 2 [Aug 1,3]\") ficam sem data, com \"data entre "
                     f"...\" (D-228): o ogol põe todos os jogos do intervalo num dia só, o da rodada")
    if exatos or fora:
        ocorr.append(f"{exatos + fora} jogos sob intervalo de datas na RSSSF ficam com a data do ogol, que dá dias diferentes "
                     f"aos jogos do mesmo intervalo (D-228)" + (f"; {fora} fora do intervalo (adiados), com aviso" if fora else ""))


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
    tbs = [tb for tb in W["tbs"] if tb["ativos"]]
    maior = max(tbs, key=lambda tb: len(tb["ativos"]))
    liga = {x["clube"] for x in maior["ativos"]}
    fora = [j for j in jogos if not {j["m"], j["v"]} <= liga]
    for j in fora:
        ocorr.append(f"jogo com clube de fora da liga (acesso e rebaixamento), fora do pacote: {j['m']} x {j['v']} "
                     f"({j['data']}, {j['ogol']['resultado']})")
    jogos = [j for j in jogos if j not in fora]
    grupos_tb = [tb for tb in tbs if tb is not maior]
    if not grupos_tb:
        e = {"fase": "Liga", "grupo": None, "tb": maior, "rs": None, "jogos": jogos, "base": [], "sem_jogos": False}
        turnos = "três turnos" if 1995 <= ano_inicio(t) <= 2015 else "turno e returno"
        return {"etapas": [e], "jogos": jogos, "ordem": None, "formato": f"pontos corridos ({turnos})",
                "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": True}
    regular, resto = separar(jogos, liga)
    for j in regular:
        j["fase"] = "Fase regular"
    etapas = [{"fase": "Fase regular", "grupo": None, "tb": maior, "rs": None, "jogos": regular, "base": [],
               "sem_jogos": False}]
    primeiro = maior["ativos"][0]["clube"]
    ordem_reg = [x["clube"] for x in maior["ativos"]]
    sobra = list(resto)
    for k, tb in enumerate(grupos_tb):
        cs = {x["clube"] for x in tb["ativos"]}
        if ordem_reg[0] in cs or ano_inicio(t) < 1995 and k == 0:
            fase, grupo = "Grupo do título", None
        elif len(grupos_tb) == 3:
            fase, grupo = "Grupo de classificação", f"Grupo {'AB'[k - 1]}"
        else:
            fase, grupo = "Grupo de rebaixamento", None
        cand = [j for j in sobra if {j["m"], j["v"]} <= cs and j["ogol"]["fase"] not in ("QF", "SF", "F")]
        js, _ = separar(cand, cs)   # turno e returno no grupo: o que passa disso é play-off
        sobra = [j for j in sobra if j not in js]
        for j in js:
            j["fase"], j["grupo"] = fase, grupo
        base = [j for j in regular if j["m"] in cs or j["v"] in cs]
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": False})
    for j in sobra:   # play-offs entre clubes da liga: europeu (QF, SF, F no ogol) e de rebaixamento
        j["fase"] = "Play-off europeu" if j["ogol"]["fase"] in ("QF", "SF", "F") else "Play-off de rebaixamento"
        j["grupo"] = {"QF": "Quartas de final", "SF": "Semifinal", "F": "Final"}.get(j["ogol"]["fase"], None)
    tit = [x["clube"] for e in etapas if e["fase"] == "Grupo do título" for x in e["tb"]["ativos"]]
    meio = [x["clube"] for e in etapas if e["fase"] == "Grupo de classificação" for x in e["tb"]["ativos"]]
    meio.sort(key=ordem_reg.index)
    baixo = [x["clube"] for e in etapas if e["fase"] == "Grupo de rebaixamento" for x in e["tb"]["ativos"]]
    ordem = tit + meio + baixo
    ordem += [c for c in ordem_reg if c not in ordem]
    if ano_inicio(t) < 1995:
        formato = ("outono em turno e returno com 10 clubes; na primavera, grupo final de 8 em turno e returno, começando "
                   "com metade dos pontos do outono; os 2 últimos vão para a qualificação com a 2ª divisão")
        fonte = "Wikipédia (grupo final, depois o 9º e o 10º do outono)"
    elif len(grupos_tb) == 3:
        formato = ("fase regular em turno e returno; grupo do título (6) e dois grupos de classificação (4), com os pontos "
                   "acumulados; play-off europeu em mata-mata")
        fonte = "Wikipédia (grupo do título; do 7º ao 14º pela fase regular; os grupos de classificação não dão posição)"
    else:
        formato = ("fase regular em turno e returno; grupos do título e de rebaixamento (6 cada, turno e returno), com os "
                   "pontos acumulados; play-off europeu")
        fonte = "Wikipédia (grupo do título, depois grupo de rebaixamento)"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte, "numeros": None,
            "ogol": True}


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """dentops.html, em colunas: "1991/92 Peter Moller   (Aalborg Boldklub)   17"; empate na linha seguinte."""
    res, t = [], None
    for l in rsssf.texto(DADOS / "rsssf" / "dentops.html").split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)?\s+(\S.*?)\s+\(([^)]*)\)\s+(\d+)\s*$", l)
        if not m:
            if l.strip():
                t = None
            continue
        if m.group(1):
            t = m.group(1)
        if t not in TEMPORADAS:
            continue
        nome = " ".join(w.capitalize() if w.isupper() and len(w) > 1 else w for w in m.group(2).split())
        # DEN1-002: a RSSSF escreve o clube com a cidade ("Frem Kobenhavn", "B 1909 Odense"); a cidade casava com o clube
        # da cidade (Copenhague, OB)
        nome_c = m.group(3) if m.group(3) == "FC Kobenhavn" else re.sub(r"\s+(Kobenhavn|Odense|Nykobing)$", "", m.group(3))
        c = clubes.esd(nome_c) if "/" not in nome_c else None
        if c is None:
            ocorr[t].append(f"artilheiro sem um clube só na lista da RSSSF: {nome} ({m.group(3)})")
        res.append({"temporada": t, "jogador": nome, "clube": clubes.exibicao(c) if c else None, "gols": int(m.group(4)),
                    "fonte": "RSSSF (tablesd/dentops.html)"})
    juntar_artilheiros_da(res, ocorr)
    return res


FONTE_DA = "Wikipédia (da), Topscorere i Danmarksturneringen i fodbold"
CLUBE_DA = {"ØB": "Østerbro BK", "Østerbro Boldklub": "Østerbro BK", "Vejen SF": "Vejen", "Boldklubben Frem": "Frem",
            "Skovshoved Idrætsforening": "Skovshoved", "Boldklubben 1903": "B 1903", "B1909": "B 1909",
            # nomes curtos do haslund.info
            "AIA": "AIA Aarhus", "B1901": "B 1901", "Herning": "Herning Fremad", "KFUM": "KFUM København",
            "Skovbakken": "VSK Aarhus", "Horsens": "Horsens fS"}
# o mesmo jogador com outra grafia na da.wikipedia (RSSSF: "Jorgen L. Sorensen", "Mogens Haastrup")
NOME_DA = {"Jørgen Leschly": "Jørgen Leschly Sørensen", "Mogens Hastrup": "Mogens Haastrup"}


def artilheiros_da(ocorr) -> dict[str, list[dict]]:
    """da.wikipedia, "Topscorere i Danmarksturneringen i fodbold": tabela com rowspan (empates numa célula só de gols)."""
    txt = (DADOS / "wikipedia-da" / "Topscorere_i_Danmarksturneringen_i_fodbold.wiki").read_text(encoding="utf-8")
    res = defaultdict(list)
    for tabela in re.findall(r"\{\|.*?\n\|\}", txt, flags=re.S):
        pend = {}   # coluna -> [valor, linhas que ainda faltam]
        for linha in tabela.split("\n|-")[1:]:
            cels = [c for c in linha.split("\n|")[1:]]
            if not cels or linha.lstrip().startswith("!"):
                continue
            full = []
            for col in range(4):
                if pend.get(col, [None, 0])[1] > 0:
                    pend[col][1] -= 1
                    full.append(pend[col][0])
                    continue
                if not cels:
                    break
                c = cels.pop(0).strip()
                attr, sep, val = c.partition("|")
                if sep and "=" in attr and "[[" not in attr and "{{" not in attr:
                    c = val.strip()
                    rs = re.search(r"rowspan=\"?(\d+)", attr)
                    if rs:
                        pend[col] = [c, int(rs.group(1)) - 1]
                full.append(c)
            if len(full) < 4:
                continue
            ano, jog, clu, gols = full
            a = re.search(r"\[\[[^|\]]*?(\d{4})(?:-(\d{2}))?\b", ano)
            g = re.match(r"\d+", gols)
            if not a or not g:
                continue
            t = f"{a.group(1)}/{a.group(2)}" if a.group(2) else a.group(1)
            # empatados que perderam no critério de minutos ficam em nota: "[[Kasper Dalgas]] scorede også 22 mål"
            for n, gn in re.findall(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\] scorede også (\d+) mål", jog):
                res[t].append({"jogador": n.strip(), "clube": None, "gols": int(gn)})
            jog = re.sub(r"\{\{efn\|.*", "", jog)
            jog = re.sub(r"\{\{[^}]*\}\}", "", jog)
            lj = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", jog)
            jogador = ((lj.group(2) or lj.group(1)) if lj else jog).strip()
            jogador = NOME_DA.get(jogador, jogador)
            clube = None
            for alvo, vis in re.findall(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", clu)[:1]:
                alvo, vis = alvo.strip(), (vis or alvo).strip()
                clube = (CLUBE_DA.get(vis) or CLUBE_DA.get(alvo) or clubes.esd(vis) or clubes.link(alvo)
                         or clubes.esd(alvo))
                if clube is None:
                    ocorr[t].append(f"artilheiro da da.wikipedia sem clube no cadastro: {jogador} ({vis})")
            res[t].append({"jogador": jogador, "clube": clube, "gols": int(g.group(0))})
    return res


# DEN1-003: gols do artilheiro em que a RSSSF e a lista da da.wikipedia divergem, conferidos numa 3ª fonte (fica a RSSSF)
CONFERIDO_3A = {
    "1956/57": "o artigo da temporada na da.wikipedia (\"1. division 1956-57\", infobox: \"Søren Andersen, Frem - 27 mål\") e "
               "o do jogador (\"27 mål i 24 kampe\") dão 27; só a lista dá 26",
    "2013/14": "a en.wikipedia \"2013–14 Danish Superliga\" (tabela de artilheiros, pela UEFA) dá 18; só a lista dá 17",
}


def juntar_artilheiros_da(res: list[dict], ocorr) -> None:
    """DEN1-002, DEN1-003: a da.wikipedia completa as temporadas que a RSSSF não tem e dá a grafia dos nomes (ø, æ, å);
    onde as duas divergem fica a RSSSF, com a ocorrência (a decisão espera uma 3ª fonte)."""
    da = artilheiros_da(ocorr)
    def chave(n: str) -> tuple[str, str]:
        p = clubes._normal(n).split()
        return (p[0][:1], p[-1]) if p else ("", "")
    tem = {x["temporada"] for x in res}
    for t, lst in da.items():
        if t not in TEMPORADAS:
            continue
        if t not in tem:
            if t in GUERRA:
                # torneios da guerra (1940/41 a 1944/45): a lista dá o artilheiro de cada grupo; fica o maior
                ocorr[t].append("artilheiros dos grupos na da.wikipedia: "
                                + ", ".join(f"{x['jogador']} {x['gols']}" for x in lst) + "; fica o maior")
                lst = [x for x in lst if x["gols"] == max(y["gols"] for y in lst)]
            for x in lst:
                res.append({"temporada": t, "jogador": x["jogador"], "clube": clubes.exibicao(x["clube"]) if x["clube"] else None,
                            "gols": x["gols"], "fonte": FONTE_DA})
            ocorr[t].append(f"artilharia só na da.wikipedia (a RSSSF não tem a temporada): "
                            + ", ".join(f"{x['jogador']} {x['gols']}" for x in lst))
            continue
        usados = set()
        for r in (r for r in res if r["temporada"] == t):
            par = next((i for i, x in enumerate(lst) if i not in usados and chave(x["jogador"]) == chave(r["jogador"])), None)
            if par is None:
                ocorr[t].append(f"artilheiro só na RSSSF (a da.wikipedia não tem): {r['jogador']} {r['gols']}")
                continue
            usados.add(par)
            x = lst[par]
            r["jogador"] = x["jogador"]
            r["fonte"] += f" + {FONTE_DA}"
            if x["gols"] != r["gols"]:
                ocorr[t].append(f"gols do artilheiro {r['jogador']}: RSSSF {r['gols']}, da.wikipedia {x['gols']} (fica a RSSSF"
                                + (f": {CONFERIDO_3A[t]})" if t in CONFERIDO_3A else ")"))
            cx = clubes.exibicao(x["clube"]) if x["clube"] else None
            if r["clube"] is None and cx:
                r["clube"] = cx
            elif cx and cx != r["clube"]:
                ocorr[t].append(f"clube do artilheiro {r['jogador']}: RSSSF {r['clube']}, da.wikipedia {cx} (fica a RSSSF)")
        for i, x in enumerate(lst):
            if i not in usados:
                ocorr[t].append(f"artilheiro só na da.wikipedia (a RSSSF não tem): {x['jogador']} {x['gols']}")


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
    ogol = {t: carregar_ogol(t) for t in TEMPORADAS + ["2026/27"] if t == "1991" or ("/" in t and ano_inicio(t) >= 1991)}
    # quem estava na liga: pelos jogos do ogol (sem os clubes que só jogaram o play-off ou o grupo de acesso) ou,
    # antes dele, pelas tabelas da 1ª divisão do artigo (SUI1-001, NOR1-002: as outras faziam quem caiu parecer que ficou)
    clubes_de = {t: (rebaixados_m.clubes_pelos_jogos(ogol[t]) if ogol.get(t) else
                     rebaixados_m.clubes_pelas_tabelas(w["tbs"])) for t, w in wikis.items()}
    clubes_de["2026/27"] = rebaixados_m.clubes_pelos_jogos(ogol["2026/27"])
    hist = tabelas_hist()
    mapa_espn = votar_espn(ogol, espn)

    for t in TEMPORADAS:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        if t in LANDS or t in GUERRA:
            est = antigo_ko(t, W, pts, ocorr[t])
        elif t == "1928/29":
            est = so_rsssf_1928(t, hist, pts, ocorr[t])
        elif t in LIGA_ANTIGA:
            est = so_tabela(t, W, pts, ocorr[t])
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
            est = liga_wiki(t, W, pts, ocorr[t])
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        unica = len(etapas) == 1
        # tabela da RSSSF (denhist.html, 1927-1998) para conferir as tabelas da Wikipédia, casada pelos números
        if not era_ogol and t in hist and t != "1928/29":
            for e in etapas:
                melhor = None
                for sec, linhas in hist[t]:
                    if len(linhas) != len(e["tb"]["ativos"]):
                        continue
                    iguais = sum(pub_rs(x)[1:6] == pub_wiki(y, pts)[1:6] for x, y in zip(linhas, e["tb"]["ativos"]))
                    if iguais * 2 >= len(linhas) and (melhor is None or iguais > melhor[0]):
                        melhor = (iguais, linhas)
                if melhor:
                    e["rs"] = [dict(x, clube=y["clube"]) for x, y in zip(melhor[1], e["tb"]["ativos"])]
                    e["fonte_rs"] = URL_HIST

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
                if j["gm"] is not None:
                    continue
                if (t, j["m"], j["v"]) in DECIDIDOS:
                    j["gm"], j["gv"], motivo = DECIDIDOS[(t, j["m"], j["v"])]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    continue
                cand = mz_w.get((j["m"], j["v"]), [])
                if not cand:
                    raise SystemExit(f"{t}: jogo sem placar no ogol ({j['ogol']['resultado']}) e sem a matriz da Wikipédia: "
                                     f"{j['m']} x {j['v']} ({j['data']})")
                j["gm"], j["gv"] = cand[0]
                j["especial"] = "awd"
                j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); placar "
                            f"oficial pela matriz da Wikipédia")
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} "
                                f"pela matriz da Wikipédia")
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
            # ---- RSSSF: tabela e jogos da página da temporada (desde 1998)
            pg = pagina_rsssf(t)
            rs_jogos = []
            if pg:
                tbs_rs = rsssf.tabelas(pg[0])
                if tbs_rs:
                    linhas = tbs_rs[0]
                    ok = [dict(x, clube=clubes.esd(x["nome"])) for x in linhas]
                    if {x["clube"] for x in ok} == {x["clube"] for x in e0["tb"]["ativos"]}:
                        e0["rs"] = ok
                    else:
                        ocorr[t].append(f"tabela da RSSSF com outros clubes: {sorted(str(x['clube']) for x in ok)}")
                for x in rsssf.jogos(pg[0], ano_inicio(t), dois_dias=True):   # D-228: com o intervalo de datas e o bloco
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

            def distancia(cs):
                c_ = calcular(jogos, pts)
                return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs if c in p_ for q in range(6))
            difs = defaultdict(list)
            for j in jogos:
                pl = mz_w.get((j["m"], j["v"]))
                if unica and j["fonte"] == "ogol" and not j["especial"] and pl and len(pl) == 1 and (j["gm"], j["gv"]) not in pl:
                    difs[frozenset((j["m"], j["v"]))].append(j)
            for par, js in difs.items():
                for grupo_js in ([js] if len(js) > 1 else []) + [[j] for j in js]:
                    if any(j.get("trocado") for j in grupo_js):
                        continue
                    antes = distancia(tuple(par))
                    velhos = [(j["gm"], j["gv"]) for j in grupo_js]
                    for j in grupo_js:
                        j["gm"], j["gv"] = mz_w[(j["m"], j["v"])][0]
                    d = distancia(tuple(par))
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
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]
                        and j["fonte"] == "ogol" and not j["especial"] and (j["gm"], j["gv"]) != (x["gm"], x["gv"])]
                if len(cand) != 1:
                    continue
                j = cand[0]
                vt = [f for f, ok in (("RSSSF", (x["gm"], x["gv"]) in rs_idx.get((j["m"], j["v"]), [])),
                                      ("matriz da Wikipédia", (x["gm"], x["gv"]) in mz_w.get((j["m"], j["v"]), []))) if ok]
                if vt:
                    velho = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = x["gm"], x["gv"]
                    j["obs"] = f"placar do football-data (igual à {' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {x['gm']}-{x['gv']} pelo football-data (igual à "
                                    f"{' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}")
            # ---- jogos que faltam no ogol: da matriz da Wikipédia, sem data
            tem = Counter((j["m"], j["v"]) for j in jogos)
            tem_par = Counter(frozenset((j["m"], j["v"])) for j in jogos)
            for (m, v), pl in mz_w.items():
                if not unica or not {m, v} <= {x["clube"] for x in e0["tb"]["ativos"]}:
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
            datas_d228(t, jogos, rs_jogos, ocorr[t])

        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        ajuste: dict[str, int] = {}
        publicados: dict[str, list[int]] = {}
        for e in etapas:
            tb = e["tb"]
            for x in tb["ativos"]:
                nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                if x["ajuste"]:
                    ajuste[x["clube"]] = x["ajuste"]
            for x in e["rs"] or []:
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
            n_esp = len(tb["ativos"]) * (len(tb["ativos"]) - 1) * (3 if t == "1956/57" or 1995 <= ano_inicio(t) <= 2015 else 2) // 2
            if len(e["jogos"]) != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")

        # ---- classificação final
        ordem = est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]]
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off"))]
        if est["numeros"] == "publicados":   # tabelas sem os jogos: o grupo pela tabela, mais o mata-mata
            numeros = defaultdict(lambda: [0] * 8)
            ko = calcular(todos, pts)
            for c in set(publicados) | set(ko):
                q = publicados.get(c, [0] * 6)
                k_ = ko.get(c, [0] * 8)
                numeros[c] = [q[i] + k_[i] for i in range(6)] + [pts[0] * q[1] + pts[1] * q[2] + k_[6], 0]
        else:
            numeros = calcular(todos, pts)
        # pontos oficiais dos grupos finais (acumulados ou com o ponto de partida): o ajuste é a diferença
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas if e["fase"].startswith("Grupo d") for x in e["tb"]["ativos"]}
        prox = TEMPORADAS[TEMPORADAS.index(t) + 1] if t != TEMPORADAS[-1] else "2026/27"
        if t in LANDS or t in GUERRA or t == "1928/29":   # sem rebaixamento nacional
            rebaixados = set()
        elif t in LIGA_ANTIGA and prox not in LIGA_ANTIGA:   # a guerra: quem caiu pela marca da tabela
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if x["status"] in ("R", "REL") or x["resultado"] in ("R", "REL")}
        else:
            rebaixados = set()
            for c in ordem:
                if c not in clubes_de[prox]:
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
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
            if est["numeros"] == "publicados":
                obs.append("números do grupo pela tabela publicada (sem os jogos), mais os do mata-mata")
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if (t, c) in NAO_REBAIXADOS:   # saiu da liga sem cair (D-18)
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            aj = (oficial[c] - p) if c in oficial else ajuste.get(c, 0) + b
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        # ---- partidas, gols e cartões
        if era_ogol:
            # a ordem (e o id) segue a data de antes da D-228, para o id de cada jogo não mudar
            jogos.sort(key=lambda j: (j.get("data_ord") or j["data"] or "9999", j["rodada"] or 0, j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["m"], j["v"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            e, x = j.get("espn"), j.get("fd")
            if j["fonte"] != "ogol":
                for lado in ("m", "v"):
                    nomes[j[lado]][f"wikipedia:{j['n' + lado]}"].add(t)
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
                hora_f = fuso.hora_local(x["data"], x["hora"], "football-data", "den-1")
                if fuso.mudou_dia(x["data"], x["hora"], "football-data", "den-1"):
                    ocorr[t].append(f"hora do football-data que passa da meia-noite no horário de Copenhague: "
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
                "publico": (e or {}).get("publico") or j.get("publico"), "fonte": " + ".join(fontes), "fonte_id": "|".join(ids) or None,
                "gols_texto": None, "observacao": obs, "arbitro": None})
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
        pun = "; ".join(f"{c} {v:+d} pontos" for c, v in ajuste.items() if not oficial or ano_inicio(t) >= 1995)
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
            "liga de um ano e meio (1956-1957), em três turnos, na passagem para o ano civil" if t == "1956/57" else "",
            "só a primavera de 1991 (primeira Superliga), na passagem para outono a primavera" if t == "1991" else "",
            "grupo final com metade dos pontos do outono (em ajuste_pontos)" if oficial and ano_inicio(t) < 1995 else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0], "pontos_empate": None, "pontos_derrota": None,
            "formato": est["formato"], "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(ordem[1]),
            "co_campeao": None,
            "fontes": ("RSSSF" if t == "1928/29" else "Wikipédia" + (" + RSSSF" if any(e["rs"] for e in etapas) else "")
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
                                       ("; pontos acumulados com a fase regular" if e.get("acumula") else
                                        "; começa com metade dos pontos do outono" if e["base"] and ano_inicio(t) < 1995
                                        else "")}
        for f in dict.fromkeys(j["fase"] for j in jogos):
            if f in fases_ed:
                continue
            ida_volta = f.startswith("Play-off")
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": "soma dos placares; empate, jogo extra ou sorteio" if ida_volta else
                           "jogo único; empate, jogo extra"}
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        for tipo, txt in (("dia", "passa da meia-noite no horário de Copenhague"),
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

    tab["artilheiros"] = artilheiros(ocorr)
    separar_por_epoca(tab, nomes)
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join(f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items()))})
    tab["paises"] = [{"codigo": "DEN", "nome": "Dinamarca", "confederacao": "UEFA"}]
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, criterios, mapa_espn)


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Dinamarquês (1ª divisão) — coleta de dados", "",
        "Gerado por `python coleta/den-1/importar.py`. Pacote em `data/coleta/den-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1912/13 a 2025/26: os 112 títulos que a federação reconhece.", "",
        f"**Total:** {jogos} jogos, {gols} gols, {len(tab['gols'])} gols com autor, {len(tab['cartoes'])} cartões, "
        f"{len(tab['clubes'])} clubes.", "",
        texto_hora(), "",
        "**Fontes:**",
        "- Wikipédia (en): tabelas, matriz de resultados (base dos jogos de 1945/46 a 1990), mata-mata da "
        "Landsfodboldturneringen e do torneio da guerra;",
        "- haslund.info: data (e o público, quando tem) dos jogos de 1945/46 a 1990, pela matriz de cada temporada, só "
        "quando o placar é o mesmo da Wikipédia;",
        "- ogol (zerozero): base dos jogos desde 1991, com data, hora e rodada; calendários em `data/cache/ogol-den-1/`;",
        "- RSSSF: tabelas de 1927 a 1998 (denhist.html; a única fonte de 1928/29), página de cada temporada desde 1995/96, "
        "lista de campeões e de artilheiros;",
        "- Wikipédia (da), Topscorere i Danmarksturneringen i fodbold: artilheiros que faltam na RSSSF e a grafia dos nomes;",
        "- football-data: placar e hora desde 2012/13;",
        f"- ESPN (liga `den.1`): estádio, público, gols e cartões desde 2006/07 ({len(mapa_espn)} clubes casados por votação).",
        "",
        f"**Datas (D-228):** {N_D228['sob intervalo']} jogos estão sob um intervalo de datas na página da RSSSF (\"Round 2 "
        f"[Aug 1,3]\", só em 1997/98). Ficam com a data do ogol {N_D228['data exata de outra fonte']}, nos intervalos em que "
        f"ele dá dias diferentes aos jogos (o de sexta separado dos de domingo; {N_D228['fora do intervalo']} adiados, fora "
        f"do intervalo, com aviso). Ficam sem data, com \"data entre ...\" na observação, {N_D228['sem data']}: nos "
        f"intervalos em que o ogol põe todos os jogos num dia só, o da rodada, e não há outra fonte com o dia de cada jogo.",
        "",
        "**Regras:** cada tabela publicada é comparada com a tabela calculada dos jogos. A ordem da classificação final é a "
        "oficial (Wikipédia; antes de 1945, a final e o mata-mata, depois a tabela; com grupos finais, o grupo do título, "
        "depois os outros). Pontos 2-1-0 até 1994/95 e 3-1-0 depois. Rebaixado = clube que não está na 1ª divisão na "
        "temporada seguinte.", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_den.py`, pela linhagem do clube (o alvo do link da Wikipédia, seguindo os "
        "redirecionamentos). Pelos links, Farum BK e FC Nordsjælland são o mesmo clube. O clube de base fica separado da "
        "'overbygning' que o sucedeu (D-64 c, DEN1-006; EPOCAS): B 1901 (até 1982) e Nykøbing FC; Horsens fS (até 1970) e "
        "AC Horsens; Haderslev FK (2000/01) e SønderjyskE; Helsingør IF (até 1944/45) e FC Helsingør. KB, B 1903 e FC København (a fusão de 1992) "
        "ficam separados, como na lista de campeões da RSSSF.",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Jogos das ligas de Copenhague (até 1927), da liga de 1928/29 a 1939/40 e das séries da guerra:** nenhuma fonte "
        "em lote traz (só as tabelas).",
        "- **Datas até 1944/45 e rodadas até 1990** (só as matrizes e as listas do mata-mata); de 1945/46 a 1990, 27 jogos "
        "sem data (o haslund.info dá outro placar ou não tem o jogo).",
        "- **Autores dos gols e cartões** antes da ESPN (2006/07), fora as páginas da RSSSF.",
        "- **Jogos de acesso e rebaixamento contra clubes da 2ª divisão:** ficam de fora.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
