"""Autores dos gols nas fichas dos jogos (pendência de fonte 3, 25/12/2026): transfermarkt de 2006/07 a 2011/12 (o ogol
vem sem os gols nesses anos) e ogol de 2012/13 em diante. As fichas são baixadas por baixar_fichas_tm.py e
baixar_fichas_ogol.py; os leitores são os da Europa (coleta/comum-europa/transfermarkt.py e ogol_ficha.py).

Regra: a lista de gols da ficha só entra quando soma o placar do pacote e o número de gols do mandante bate (um jogo com o
placar trocado pela RSSSF, decidido fora de campo ou com outro placar na ficha fica sem autor). Gol contra fica no clube
que ganhou o gol, como na RSSSF. Nos jogos do ogol com o mando corrigido (JOGO_CORRIGE), os lados da ficha são trocados.

Ligação com o transfermarkt: o calendário guardado (data/cache/tm-irn-1/<ano de início>.html) dá o id da ficha; os nomes
são ligados aos do pacote por votos (mesma data, ou 1 dia de diferença, e mesmo placar), como em
coleta/comum-asia/transfermarkt.py.

Nos anos do ogol, o jogo cuja ficha do ogol falta ou não soma o placar vai à ficha do transfermarkt (baixada só para
esses jogos: baixar_fichas_tm.py --faltam).

Conferência (25/12/2026): em 2009/10, onde as duas fichas têm os gols, 136 dos 179 jogos têm os mesmos autores nas duas
(nome parecido); nos outros a diferença é quase sempre de grafia (Hajsafi x Haji Safi), e em alguns o autor é outro.
Os artilheiros que saem da soma, com as grafias unificadas (unificar), batem com os da Wikipédia en de 2006/07 a
2024/25, menos 2018/19 (falta um gol do Luciano Pereira); o importar.py só publica o que bate (ARTILHEIRO_EN).

Uso como biblioteca: gols(fim, jogos) -> {id(jogo): [gol, ...]}, a fonte de cada temporada em FONTE e
faltam_tm(fim, jogos) -> ids do transfermarkt a baixar.
"""
from __future__ import annotations

import collections
import datetime
import difflib
import gzip
import importlib.util
import re
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
EUROPA = AQUI.parent / "comum-europa"


def _modulo(nome: str, arq: Path):
    spec = importlib.util.spec_from_file_location(nome, arq)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


TM_EU = _modulo("tm_europa", EUROPA / "transfermarkt.py")
OGOL_FICHA = _modulo("ogol_ficha_europa", EUROPA / "ogol_ficha.py")
CAL_TM = RAIZ / "data" / "cache" / "tm-irn-1"
FICHA_TM = RAIZ / "data" / "cache" / "tm-ficha-irn-1"
FICHA_OGOL = RAIZ / "data" / "cache" / "ogol-ficha-irn-1"
FONTE = {fim: "transfermarkt" for fim in range(2007, 2013)} | {fim: "ogol" for fim in range(2013, 2027)}


def _ler(arq: Path) -> str | None:
    return gzip.decompress(arq.read_bytes()).decode("utf-8", "replace") if arq.exists() else None


def _perto(a: str | None, b: str | None) -> bool:
    return bool(a and b) and abs((datetime.date.fromisoformat(a) - datetime.date.fromisoformat(b)).days) <= 1


def ids_tm(fim: int, jogos: list[dict]) -> dict[tuple[str, str], str]:
    """{(mandante, visitante) do pacote: id da ficha do transfermarkt}, só para os pares que aparecem uma vez."""
    arq = CAL_TM / f"{fim - 1}.html"
    if not arq.exists():
        return {}
    cal = [c for c in TM_EU.calendario(arq.read_text(encoding="utf-8", errors="replace")) if c["m"] and c["v"]]
    votos = collections.defaultdict(collections.Counter)
    for c in cal:
        for j in jogos:
            if (c["gm"], c["gv"]) == (j["gm"], j["gv"]) and _perto(c["data"], j["data"]):
                votos[c["m"]][j["mandante"]] += 1
                votos[c["v"]][j["visitante"]] += 1
    mapa = {k: v.most_common(1)[0][0] for k, v in votos.items() if v.most_common(1)[0][1] >= 3}
    por_par = collections.defaultdict(list)
    for c in cal:
        por_par[(mapa.get(c["m"]), mapa.get(c["v"]))].append(c["id"])
    return {par: ids[0] for par, ids in por_par.items() if None not in par and len(ids) == 1}


def _valida(j: dict, lista: list[tuple], fonte: str, troca: bool) -> list[dict] | None:
    """A lista de gols da ficha, nos clubes do pacote, quando soma o placar e o número de gols do mandante bate."""
    if not lista:
        return None
    lados = (j["visitante"], j["mandante"]) if troca else (j["mandante"], j["visitante"])
    g = [{"clube": lados[0] if lado == "m" else lados[1], "jogador": nome, "minuto": mi, "acrescimo": ac,
          "tipo": tipo, "fonte": fonte} for lado, nome, mi, ac, tipo in lista]
    if (len(g) != j["gm"] + j["gv"] or sum(1 for x in g if x["clube"] == j["mandante"]) != j["gm"]
            or not all(x["jogador"] for x in g)):
        return None
    for x in g:
        if x["minuto"] is not None and x["minuto"] > 90 and x["acrescimo"] is None:
            x["minuto"], x["acrescimo"] = 90, x["minuto"] - 90
    return sorted(g, key=lambda x: (x["minuto"] or 0, x["acrescimo"] or 0))


def _com_gol(j: dict) -> bool:
    return j["gm"] is not None and bool(j["gm"] + j["gv"]) and not j.get("awd") and not j.get("wo")


def _do_ogol(j: dict) -> list[dict] | None:
    if j["fonte"] != "ogol":
        return None
    html = _ler(FICHA_OGOL / f"{j['fonte_id'].split(':')[1]}.html.gz")
    return _valida(j, OGOL_FICHA.gols(html) if html else [], "ogol", j.get("mandante_fonte") not in (None, j["mandante"]))


def gols(fim: int, jogos: list[dict]) -> dict[int, list[dict]]:
    """{id(jogo): gols}: a ficha da fonte da temporada (FONTE); nos anos do ogol, a do transfermarkt quando a do ogol
    falta ou não soma o placar (a fonte fica em cada gol)."""
    fonte = FONTE.get(fim)
    if not fonte:
        return {}
    ids = None
    saida = {}
    for j in jogos:
        if not _com_gol(j):
            continue
        g = _do_ogol(j) if fonte == "ogol" else None
        if g is None:
            ids = ids_tm(fim, jogos) if ids is None else ids
            i = ids.get((j["mandante"], j["visitante"]))
            html = _ler(FICHA_TM / f"{i}.html.gz") if i else None
            g = _valida(j, TM_EU.gols(html) if html else [], "transfermarkt", False)
        if g is not None:
            saida[id(j)] = g
    unificar(saida)
    mesmo_jogador(fim, saida)
    return saida


def _tokens(nome: str) -> list[str]:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.findall(r"[a-z]+", s)


def _mesmo(a: str, b: str) -> bool:
    """O mesmo jogador com duas grafias: as mesmas palavras em outra ordem ("Taremi Mehdi"), uma grafia dentro da outra
    com 2 palavras ao menos ("Luciano Pereira" e "Luciano Pereira Mendes") ou quase a mesma ("Mensah" e "Mensha")."""
    ta, tb = _tokens(a), _tokens(b)
    if not ta or not tb:
        return False
    if sorted(ta) == sorted(tb):
        return True
    menor, maior = sorted((set(ta), set(tb)), key=len)
    if len(menor) >= 2 and menor <= maior:
        return True
    return difflib.SequenceMatcher(None, " ".join(ta), " ".join(tb)).ratio() >= 0.9


# apelido de um jogador numa das fichas: (clube, nome na ficha) -> nome; prova: a Wikipédia en de 2018/19 ("Chimba,
# Esteghlal FC vs Foolad FC" é a foto de Luciano Pereira, artilheiro do Foolad)
APELIDO = {("Foolad", "Chimba"): "Luciano Pereira"}


# RC5-326 (revisão de 26/12/2026): o mesmo jogador com 2 nomes no mesmo clube e temporada, que a junção automática
# (unificar) não pega: (fim da temporada, clube, nome depois do unificar) -> nome do ogol. Só os casos claros: o mesmo id
# de jogador no ogol (Azadi 618046, Ghazi 114233, Kamyabinia 110471/505622, Ghafouri 121601, Nasari 307708, Ashouri
# 525281, Rahmati 618018, Eslami 319645, Hazbavi 950752), o cabeçalho do ogol com o outro nome no mesmo gol do
# transfermarkt (Magno, Beytsaeid, Al Khatir, Reza Azadi 2019/20, Karim Eslami 2023/24) ou o nome do cabeçalho do ogol
# sem página de jogador e na ordem trocada ("Nassari Hakim"), que passa ao nome da página do ogol ou, sem ela, ao do
# transfermarkt ("Ghafouri Vouria" de 2018/19, já junto pelo unificar, passa a Voria Ghafouri, id 121601). "Jahan S.n."
# (cabeçalho do ogol, 2016-0173) é o Nariman Jahan da escalação da mesma ficha (79').
_MJ = {
    2015: {"Gostaresh Foolad": {"Magno Batista": "Magno"}},
    2016: {"Tractor": {"Iranpuorian Mohammad": "Mohamad Iranpourian"},
           "Gostaresh Foolad": {"Jahan S.n.": "Nariman Jahan"}},
    2017: {"Naft Tehran": {"Ghazi Najafabadi": "Mohammad Ghazi", "Arsalan Motahari": "Amir Motahari"},
           "Persepolis": {"Kamal Kamyabinia": "Kamaleddin Kamyabinia"},
           "Saba Qom": {"Enayati Reza": "Gholamreza Enayati", "Hassanzadeh Ahmad": "Ahmad Hasanzadeh"},
           "Sanat Naft": {"Nassari Hakim": "Hakim Nasari", "Jabirah Reza": "Reza Jabireh"},
           "Sepahan": {"Hajsafi Ehsan": "Ehsan Haji Safi"},
           "Tractor": {"Edinho Luciano": "Edinho"},
           "Esteghlal Khuzestan": {"Aliasghar Ashouri": "Ali Aashouri"}},
    2018: {"Foolad": {"Aliasghar Ashouri": "Ali Aashouri"}},
    2019: {"Persepolis": {"Kamal Kamyabinia": "Kamaleddin Kamyabinia"},
           "Sanat Naft": {"Taleb Reykani": "Taleb Rikani"},
           "Foolad": {"Hassan Beyt Saeed": "Hasan Beytsaeid"},
           "Paykan": {"Issa Alkasir": "Isa Al Khatir"},
           "Esteghlal": {"Ghafouri Vouria": "Voria Ghafouri"}},
    2020: {"Tractor": {"Mohammadreza Azadi": "Reza Azadi"},
           "Zob Ahan": {"Arsalan Motahari": "Amir Motahari"},
           "Esteghlal": {"Vouria Ghafoori": "Voria Ghafouri"}},
    2021: {"Nassaji Mazandaran": {"Mahmoud Ghaed Rahmati": "Mahmoud G. Rahmati"}},
    2022: {"Nassaji Mazandaran": {"Abdolkarim Eslami": "Karim Eslami"}},
    2023: {"Esteghlal": {"Arsalan Motahari": "Amir Motahari"},
           "Aluminium Arak": {"Mohammad Azadi": "Reza Azadi"}},
    2024: {"Havadar": {"Abdolkarim Eslami": "Karim Eslami"},
           "Nassaji Mazandaran": {"Mohammad Azadi": "Reza Azadi"}},
    2025: {"Sepahan": {"Mohammadamin Hazbavi": "Amin Hazbavi"}},
}
USADOS_MJ: set = set()


def mesmo_jogador(fim: int, saida: dict[int, list[dict]]) -> int:
    """Aplica _MJ (RC5-326) depois do unificar; devolve quantos gols mudaram de nome."""
    troca = _MJ.get(fim, {})
    mudou = 0
    for g in saida.values():
        for x in g:
            novo = troca.get(x["clube"], {}).get(x["jogador"])
            if novo:
                USADOS_MJ.add((fim, x["clube"], x["jogador"]))
                x["jogador"] = novo
                mudou += 1
    return mudou


def mj_sem_gol() -> list[tuple]:
    """Entradas de _MJ que não acharam gol (para o aviso do importar.py)."""
    return sorted({(f, c, n) for f, cs in _MJ.items() for c, ns in cs.items() for n in ns} - USADOS_MJ)


def unificar(saida: dict[int, list[dict]]) -> int:
    """Na mesma temporada e no mesmo clube, a grafia menos usada de um jogador passa à mais usada (o ogol e o
    transfermarkt escrevem os nomes de jeitos diferentes; sem isso a soma do artilheiro se parte). Devolve quantos gols
    mudaram de grafia."""
    for g in saida.values():
        for x in g:
            # espaço não separável no cabeçalho do ogol ("Amir&nbsp;Hossein Sadeghi", 2016/17, fichas 5063972 e 5063998)
            x["jogador"] = x["jogador"].replace(chr(160), " ")
            x["jogador"] = APELIDO.get((x["clube"], x["jogador"]), x["jogador"])
    conta = collections.Counter((x["clube"], x["jogador"]) for g in saida.values() for x in g)
    por_clube = collections.defaultdict(list)
    for (c, n), k in conta.most_common():
        por_clube[c].append(n)
    troca = {}
    for c, nomes in por_clube.items():
        for i, n in enumerate(nomes):
            alvo = next((m for m in nomes[:i] if (c, m) not in troca and _mesmo(n, m)), None)
            if alvo:
                troca[(c, n)] = alvo
    mudou = 0
    for g in saida.values():
        for x in g:
            novo = troca.get((x["clube"], x["jogador"]))
            if novo:
                x["jogador"] = novo
                mudou += 1
    return mudou


def faltam_tm(fim: int, jogos: list[dict]) -> list[str]:
    """Ids do transfermarkt dos jogos com gol que ficam sem autor pela ficha do ogol e cuja ficha do transfermarkt ainda
    não foi baixada (baixar_fichas_tm.py --faltam)."""
    ids = ids_tm(fim, jogos)
    saida = []
    for j in jogos:
        if _com_gol(j) and _do_ogol(j) is None:
            i = ids.get((j["mandante"], j["visitante"]))
            if i and not (FICHA_TM / f"{i}.html.gz").exists():
                saida.append(i)
    return saida
