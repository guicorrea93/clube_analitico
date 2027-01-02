"""Monta o pacote do Campeonato Saudita (ksa-1) em data/coleta/ksa-1/pacote/ e o relatório docs/coleta/ksa-1.md.

- Edições: as 69 temporadas da lista oficial (campeoes_wiki.py), 1957/58 a 2025/26 (edicoes.py diz as eras).
- 1957/58-1973/74: campeão e vice da lista oficial; o jogo da final da Copa do Rei da RSSSF quando é o mesmo par.
- 1974/75 em diante: a tabela da liga da RSSSF (classificação e conferência) e os jogos: da RSSSF até 2005/06 quando ela
  tem a fase de liga completa; do ogol de 2006/07 em diante e nos anos em que a RSSSF não está completa (2003/04,
  2004/05); o playoff do título sempre da RSSSF. Autores dos gols: RSSSF (até 2005/06), transfermarkt (rodadas, 2006/07 a
  2021/22, só quando somam o placar: autores_tm) e ESPN (2022/23 em diante, com cartões, estádio, público e hora).
- Classificação final: o campeão e o vice oficiais em cima; os outros pela ordem da tabela da RSSSF (nos anos de dois
  grupos, por pontos e saldo); nos anos de playoff, a fase alcançada nele vem antes (D-02/D-263, bloco de 30/12/2026:
  a disputa do 3º lugar decide o 3º e o 4º; na escadinha, o eliminado na 2ª fase acima do da 1ª). Os números são os da tabela da RSSSF (só a fase de liga); quando a RSSSF dá só jogos e
  pontos, ou só a ordem, o resto fica vazio. Entre os eliminados na mesma fase do playoff, a campanha toda (liga e
  playoff: pontos, saldo, gols pró; D-295, recado de 02/01/2027, RC5-597).
- Rebaixado (RC5-600, 02/01/2027): a linha da tabela da RSSSF com "Relegated" (a "Relegation Playoff" não conta), mais
  explicacoes.REBAIXADO (perdeu a repescagem, "Relegated: X" depois da tabela, linha de corte com a temporada seguinte),
  sem a marca quem ganhou a repescagem (explicacoes.NAO_REBAIXADO), sempre com a prova na observação.
- Datas (D-228, 25/12/2026): jogo da RSSSF em rodada de vários dias ("[Oct 20,21]", 1997/98 e 1999/00) fica sem data,
  com "data entre ... (a página dá só o intervalo)" na observação, ou com o dia do ogol quando ele tem o mesmo par e
  placar dentro do intervalo (d228).
- Artilheiro (D-324, RC5-656, 02/01/2027; a função artilheiro): a lista da RSSSF, a soma dos gols com autor conferida, a
  Wikipédia en (Top scorers by season, en_spl.txt) e a ar (página da temporada, ar_*.txt, D-312); fica o que duas
  fontes independentes dão; o mesmo jogador com números diferentes fica com o da soma (D-253); senão sai, com a nota.
  (A "List of Saudi Pro League top scorers" da en não existe: 404.)
- Conferência: a tabela calculada dos jogos contra a tabela da RSSSF; o campeão e o vice contra a lista oficial; os
  placares contra o ogol e a ESPN.

Uso: python coleta/ksa-1/importar.py [fim ...]   (fim = ano em que a temporada termina)
"""
from __future__ import annotations

import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, timedelta
from difflib import SequenceMatcher
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402
from explicacoes import AR_NOMES, DATA_INCERTA, EXTRAS, GRAFIA, NAO_REBAIXADO, NOTA_LINHA, REBAIXADO, TABELA_CLUBE  # noqa: E402
from campeoes_wiki import lista  # noqa: E402
from clubes_ksa import CLUBES, clube  # noqa: E402
from edicoes import GRUPOS, nome_oficial  # noqa: E402

RAIZ = AQUI.parent.parent
DADOS = RAIZ / "data" / "coleta" / "ksa-1"
PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "ksa-1.md"
ORDEM_FASE = {"Liga": 0, "Primeira fase": 1, "Semifinal": 2, "Segunda fase": 2, "Disputa do 3º lugar": 3, "Final": 4}


def dia(s: str, d: int) -> str:
    return (date.fromisoformat(s) + timedelta(days=d)).isoformat()


def motivo_pt(s: str) -> str:
    s = s.strip()
    for en, pt in (("fielded ineligible player", "escalou jogador irregular"), ("fielded suspended player", "escalou jogador suspenso"),
                   ("used ineligible player", "escalou jogador irregular"), ("used 3 foreigners", "usou 3 estrangeiros"),
                   ("dns", "não compareceu")):
        s = s.replace(en, pt)
    return s


def nome_jogador(s: str) -> str:
    """O nome do autor: espaços e pontas limpos; o "al-" minúsculo vira "Al-" (RC5-343: a RSSSF de 1998/99 escreve todos
    os nomes com "al-", as outras temporadas com "Al-": "Sami al-Jaber" x "Sami Al-Jaber")."""
    return re.sub(r"(?<![A-Za-z])al-", "Al-", re.sub(r"\s+", " ", s).strip(" .,'"))


def _chave_nome(s: str) -> str:
    """Sem apóstrofo, aspas, parênteses, hífen, acento e maiúscula (RC5-343, RC5-608, D-313)."""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", re.sub(r"['\"()]", "", s.replace("-", " "))).strip().lower()


def unificar_nomes(jogos: list[dict], geral: Counter, tp: str = "") -> None:
    """RC5-343, RC5-608 e D-313: no mesmo clube e na mesma temporada, os nomes do autor que só diferem por apóstrofo,
    aspas, parênteses, hífen, acento ou maiúscula ("Saeed Al-Wadaani" 5 x "Saeed Al-Wada'ani" 2; "Delem" 2 x "Delém" 1)
    viram a grafia mais usada no clube na temporada (no empate, a mais usada no clube em todas as
    temporadas; depois, a que aparece primeiro). Antes, as grafias de explicacoes.GRAFIA (outra letra, com a prova)."""
    for j in jogos:
        for g in j["gols"]:
            if (tp, g["clube"], g["jogador"]) in GRAFIA:
                g["jogador"] = GRAFIA[(tp, g["clube"], g["jogador"])][0]
    por = defaultdict(Counter)
    for j in jogos:
        for g in j["gols"]:
            por[(g["clube"], _chave_nome(g["jogador"]))][g["jogador"]] += 1
    troca = {}
    for (cl, _), c in por.items():
        if len(c) > 1:
            fica = max(c, key=lambda n_: (c[n_], geral[(cl, n_)]))   # max fica com o 1º no empate
            troca |= {(cl, n_): fica for n_ in c}
    for j in jogos:
        for g in j["gols"]:
            g["jogador"] = troca.get((g["clube"], g["jogador"]), g["jogador"])


def unificar_entre_temporadas(res: list[dict]) -> list[tuple]:
    """D-313: a mesma chave de nome (_chave_nome) no mesmo clube em temporadas seguidas é o mesmo jogador; a sequência de
    temporadas seguidas fica com a grafia mais usada nela (no empate, a que aparece primeiro). Fora disso (outro clube, ou
    temporada no meio sem ele), ficam separados. Devolve as trocas (clube, grafias, temporadas)."""
    por = defaultdict(lambda: defaultdict(Counter))   # (clube, chave) -> fim -> grafia -> gols
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                por[(g["clube"], _chave_nome(g["jogador"]))][r["fim"]][g["jogador"]] += 1
    troca, log = {}, []
    for (cl, _), anos in por.items():
        if len({n_ for c in anos.values() for n_ in c}) < 2:
            continue
        corridas = []
        for a in sorted(anos):
            if corridas and a == corridas[-1][-1] + 1:
                corridas[-1].append(a)
            else:
                corridas.append([a])
        for cor in corridas:
            tot = Counter()
            for a in cor:
                tot.update(anos[a])
            if len(tot) < 2:
                continue
            fica = max(tot, key=lambda n_: tot[n_])
            for a in cor:
                for n_ in anos[a]:
                    if n_ != fica:
                        troca[(a, cl, n_)] = fica
            log.append((cl, dict(tot), cor))
    for r in res:
        for j in r["jogos"]:
            for g in j["gols"]:
                g["jogador"] = troca.get((r["fim"], g["clube"], g["jogador"]), g["jogador"])
    return log


# ----------------------------------------------------------------------------------------------------- artilheiro
_NOMES_COMUNS = {"mohammed", "mohamed", "mohammad", "muhammad", "ahmed", "ahmad", "abdullah"}


def _tokens(s: str) -> list[str]:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\bal[\s-]", " ", s)
    return [t for t in re.split(r"[^a-z]+", s) if len(t) >= 3 and t not in _NOMES_COMUNS]


def _esqueleto(t: str) -> str:
    return re.sub(r"(.)\1+", r"\1", re.sub(r"[aeiouyh]", "", t))


def mesmo_jogador(a: str, b: str) -> bool:
    """O mesmo jogador em duas grafias (RC5-656): um sobrenome igual, quase igual ("Al-Mahyani"/"Al-Mehyani") ou com as
    mesmas consoantes ("Al-Suwayed"/"Suwaidi", "Abo Dawood"/"Abu Dawood"); o prenome só conta fora da 1ª posição
    ("Ricardo Sergio"/"Sérgio Ricardo"), para "Carlos X" não casar com "Carlos Y"."""
    ta, tb = _tokens(a), _tokens(b)
    for i, x in enumerate(ta):
        for k, y in enumerate(tb):
            if i == 0 and k == 0 and len(ta) > 1 and len(tb) > 1:
                continue
            if x == y or (_esqueleto(x) == _esqueleto(y) and len(_esqueleto(x)) >= 3) or \
                    (len(x) >= 5 and SequenceMatcher(None, x, y).ratio() >= 0.8):
                return True
    return False


def _fim_rotulo(s: str) -> int:
    a, b = re.match(r"(\d{4})[–-](\d{2,4})", s).groups()
    return int(a) + 1


def wiki_en_artilheiros() -> dict[int, list[tuple[str, str, int]]]:
    """A tabela "Top scorers by season" da página da liga na Wikipédia en (wikipedia/en_spl.txt): fim -> [(jogador,
    clube, gols)] (os empatados em linhas "<br />" da mesma célula)."""
    t = (DADOS / "wikipedia" / "en_spl.txt").read_text(encoding="utf-8")
    t = t[t.index("===Top scorers by season==="):]
    t = t[:t.index("\n|}")]
    saida = {}
    link = r"\[\[(?:[^|\]]*\|)?([^\]]+)\]\]"
    for bloco in t.split("\n|-")[1:]:
        m = re.search(r"'''\[\[[^|\]]*\|(\d{4}[–-]\d{2,4})\]\]'''", bloco)
        if not m:
            continue
        cel = bloco[m.end():].strip().lstrip("|").split("||")
        if len(cel) < 4:
            continue
        nomes, clubes = re.findall(link, cel[1]), [clube(c) or c for c in re.findall(link, cel[2])]
        gols = int(re.findall(r"\d+", cel[3])[-1])
        saida[_fim_rotulo(m.group(1))] = [(n.strip(), clubes[min(i, len(clubes) - 1)], gols) for i, n in enumerate(nomes)]
    return saida


def wiki_ar_artilheiros() -> dict[int, list[tuple[str, str, int]]]:
    """O artilheiro da infobox ("الهداف") das páginas da temporada na Wikipédia ar (wikipedia/ar_<aaaa-aa>.txt): fim ->
    [(nome da en pelo explicacoes.AR_NOMES, ou o nome árabe, "", gols)]; sem o número de gols, a temporada fica fora."""
    saida = {}
    for arq in sorted((DADOS / "wikipedia").glob("ar_*.txt")):
        fim = _fim_rotulo(arq.stem[3:])
        m = re.search(r"الهداف\s*=([^\n]*)", arq.read_text(encoding="utf-8"))
        n = re.search(r"\((\d+)\s*هد", m.group(1)) if m else None
        if n:
            saida[fim] = [(AR_NOMES.get(x.split("|")[-1].strip(), x.split("|")[-1].strip()), "", int(n.group(1)))
                          for x in re.findall(r"\[\[([^\]]+)\]\]", m.group(1))]
    return saida


def artilheiro(r: dict, en: dict, ar: dict, ar_diverge: list[int]) -> tuple[list[dict], str]:
    """D-324 (02/01/2027, a D-253 para todas as ligas) e RC5-656: as fontes do artilheiro são a lista da RSSSF (a página
    da temporada), a soma dos gols com autor do pacote (conferida: 95% ou mais dos gols com autor e a fase de liga com
    todos os jogos; até 2005/06 os autores vêm da mesma página da RSSSF, então a soma e a lista da RSSSF contam como uma
    fonte só), a Wikipédia en (Top scorers by season) e a ar (a página da temporada; fonte à parte pela D-312, porque
    diverge da en em outras temporadas). Fica o jogador e o número que duas fontes independentes dão; o jogador de duas
    fontes com o número diferente fica com o número da soma conferida (D-253); sem isso, sai, com a nota na edição.
    Devolve as linhas do artilheiros.csv e a nota da edição ("" quando não há)."""
    fim, tp, jogos = r["fim"], r["of"]["temporada"], r["jogos"]
    gols_ed = sum(j["gm"] + j["gv"] for j in jogos)
    autores = sum(len(j["gols"]) for j in jogos)
    liga = [j for j in jogos if j["fase"] == "Liga"]
    fontes = []   # (grupo independente, rótulo, [(jogador, clube, gols)])
    if r["art"]:
        fontes.append(("rsssf", f"RSSSF (sau{fim}, artilheiros)", r["art"]))
    soma_rot = None
    if jogos and gols_ed and autores >= 0.95 * gols_ed and (not r["esperados"] or len(liga) >= r["esperados"]):
        por = defaultdict(Counter)   # o jogador pelo id do transfermarkt, quando há (há vários "Leonardo" em 2017/18)
        for j in liga:
            for g in j["gols"]:
                if g["tipo"] != "contra":
                    por[(g["jogador"], g.get("id_tm"))][g["clube"]] += 1
        if por:
            topo = max(sum(c.values()) for c in por.values())
            soma_rot = f"soma dos gols com autor ({autores} de {gols_ed})"
            fontes.append(("rsssf" if fim <= 2006 else "soma", soma_rot,
                           [(p, c.most_common(1)[0][0], topo) for (p, _), c in por.items() if sum(c.values()) == topo]))
    if fim in en:
        fontes.append(("en", "Wikipédia en (Top scorers by season)", en[fim]))
    if fim in ar:
        fontes.append(("ar" if ar_diverge else "en", f"Wikipédia ar (الدوري السعودي الممتاز {tp.replace('/', '–')})",
                       ar[fim]))
    grupos = []   # as entradas das fontes juntadas pelo jogador: {"nomes": [...], "es": [(grupo, rótulo, jogador, clube, gols)]}
    for gr, rot, lst in fontes:
        for jog, cl, g in lst:
            alvo = next((x for x in grupos if any(mesmo_jogador(jog, n_) for n_ in x["nomes"])), None)
            if alvo is None:
                alvo = {"nomes": [], "es": []}
                grupos.append(alvo)
            alvo["nomes"].append(jog)
            alvo["es"].append((gr, rot, jog, cl, g))

    def linha(x: dict, gols: int, fonte: str) -> dict:
        ordem = sorted(x["es"], key=lambda e: (e[1] != soma_rot, not e[1].startswith("RSSSF")))
        cl = next((e[3] for e in ordem if e[3]), "")
        return {"temporada": tp, "jogador": nome_jogador(ordem[0][2]), "clube": cl, "gols": gols, "fonte": fonte}

    def rotulo(e: tuple, x: dict) -> str:
        nome_base = sorted(x["es"], key=lambda e_: (e_[1] != soma_rot, not e_[1].startswith("RSSSF")))[0][2]
        return e[1] + ("" if _chave_nome(e[2]) == _chave_nome(nome_base) or e[0] == "ar" else f": {e[2]}")

    conf = []
    for x in grupos:
        por_num = defaultdict(dict)   # gols -> grupo -> entrada
        for e in x["es"]:
            por_num[e[4]].setdefault(e[0], e)
        bons = [g for g, d in por_num.items() if len(d) >= 2]
        if bons:
            g = max(bons)
            fica = list(por_num[g].values())
            outros = [e for e in x["es"] if e not in fica]
            texto = " e ".join(rotulo(e, x) for e in fica) + (" (D-312)" if any(e[0] == "ar" for e in fica) else "")
            if outros:
                texto += "; " + "; ".join(f"{rotulo(e, x)} dá {e[4]}" for e in outros)
            conf.append((g, linha(x, g, texto), x))
        elif len({e[0] for e in x["es"]}) >= 2 and any(e[1] == soma_rot for e in x["es"]):
            g = next(e[4] for e in x["es"] if e[1] == soma_rot)
            outros = [e for e in x["es"] if e[1] != soma_rot]
            conf.append((g, linha(x, g, f"{soma_rot}; o mesmo jogador com outro número: " +
                                  "; ".join(f"{rotulo(e, x)} dá {e[4]}" for e in outros) + " (D-253)"), x))
    if conf:
        topo = max(g for g, *_ in conf)
        fica = [(ln, x) for g, ln, x in conf if g == topo]
        outros = [e for x in grupos if all(x is not y for _, y in fica) for e in x["es"]]
        if outros:   # fonte que dá outro jogador (1995/96: a RSSSF dá A Da Silva 12)
            for ln, _ in fica:
                ln["fonte"] += "; outro jogador: " + "; ".join(f"{e[1]} dá {e[2]} ({e[3] or '?'}) {e[4]}" for e in outros)
        return [ln for ln, _ in fica], ""
    if not any(gr in ("rsssf", "soma") for gr, *_ in fontes):   # só as Wikipédias: a edição nunca teve artilheiro
        return [], ""
    todas = "; ".join(f"{rot}: " + ", ".join(f"{jog} ({cl or '?'}) {g}" for jog, cl, g in lst) for _, rot, lst in fontes)
    return [], f"artilheiro fora do pacote (D-324: sem duas fontes que confirmem o jogador e o número): {todas}"

# ----------------------------------------------------------------------------------------------------- autores
def autores_rsssf(j: dict) -> tuple[list[dict], str]:
    """Gols da linha de autores da RSSSF quando fecham com o placar: (gols, texto quando não fecham)."""
    if not j["autores"]:
        return [], ""
    inv = j.get("autores_invertidos")   # mando trocado e autores na ordem da página (explicacoes.RSSSF_CORRIGE)
    a = F.ler_rsssf.autores(j["autores"], *((j["gv"], j["gm"]) if inv else (j["gm"], j["gv"])))
    if not a:
        return [], j["autores"].strip("[] ")
    lados = {0: (j["mandante"], j["visitante"]), 1: (j["visitante"], j["mandante"])}
    if inv:
        lados = {0: lados[1], 1: lados[0]}
    gols = []
    for i, lado in enumerate(a):
        for nome, mi, tipo in lado:
            # a RSSSF põe o gol contra do lado de quem ganhou o gol, com o nome de quem chutou
            gols.append({"clube": lados[i][0], "jogador": nome_jogador(nome), "minuto": mi, "acrescimo": None, "tipo": tipo,
                         "fonte": "RSSSF"})
    if len(gols) != j["gm"] + j["gv"] or sum(1 for g in gols if g["clube"] == j["mandante"]) != j["gm"]:
        return [], j["autores"].strip("[] ")
    for g in gols:
        if g["minuto"] is not None and g["minuto"] > 90 and not j["prorrogacao"]:
            g["minuto"], g["acrescimo"] = 90, g["minuto"] - 90
    return gols, ""


def minuto_espn(s: str) -> tuple[int | None, int | None]:
    m = re.match(r"(\d+)'?(?:\+(\d+))?", s or "")
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


def juntar_espn(j: dict, e: dict) -> None:
    lados = {"home": j["mandante"], "away": j["visitante"]}
    gols, cart = [], []
    for l in e["lances"]:
        if not l["jogadores"] or l["lado"] not in lados:
            continue
        mi, ac = minuto_espn(l["minuto"])
        if l["gol"]:
            # na ESPN o gol contra já vem do lado do time que ganhou o gol (conferido nos placares)
            gols.append({"clube": lados[l["lado"]], "jogador": nome_jogador(l["jogadores"][0]),
                         "minuto": mi, "acrescimo": ac, "fonte": "ESPN",
                         "tipo": "contra" if l["contra"] else "penalti" if l["penalti"] else "normal"})
        elif l["amarelo"] or l["vermelho"]:
            cart.append({"clube": lados[l["lado"]], "jogador": nome_jogador(l["jogadores"][0]), "minuto": mi, "acrescimo": ac,
                         "cor": "vermelho" if l["vermelho"] else "amarelo"})
    gm = sum(1 for g in gols if g["clube"] == j["mandante"])
    if (gm, len(gols) - gm) == (j["gm"], j["gv"]):
        j["gols"] = gols
    else:
        j["gols_dif"] = f"{j['mandante']} {j['gm']}-{j['gv']} {j['visitante']}: ESPN {gm}+{len(gols) - gm} autores"
    j["cartoes"] = cart
    j["estadio"] = e.get("estadio") or j["estadio"]
    j["publico"] = e.get("publico") or j["publico"]
    j["hora"] = e.get("hora_local")


TM_TIPO = {"Goal": "normal", "Penalty goal": "penalti", "Penalty": "penalti", "Own-goal": "contra", "Own goal": "contra"}


def autores_tm(fim: int, liga: list[dict], r: dict) -> None:
    """Autores dos gols das rodadas do transfermarkt (baixar_tm_gols.py) nos jogos da liga sem autor. Os nomes do
    transfermarkt vão para os do pacote por votos (mesmo placar com até 1 dia de diferença; vale com 3 votos ou mais). O
    jogo só recebe os autores quando o placar do transfermarkt é o do pacote e os gols com autor contam o placar passo a
    passo ("1:0", "1:1"...: o lado do gol vem do placar, também no gol contra) até o placar final."""
    tm = F.tm_gols(fim)
    if not tm:
        return
    votos = defaultdict(Counter)
    for t in tm:
        for j in liga:
            if (t["gm"], t["gv"]) == (j["gm"], j["gv"]) and t["data"] and j["data"] and \
                    abs((date.fromisoformat(t["data"]) - date.fromisoformat(j["data"])).days) <= 1:
                votos[t["m"]][j["mandante"]] += 1
                votos[t["v"]][j["visitante"]] += 1
    mapa = {k: c.most_common(1)[0][0] for k, c in votos.items() if c.most_common(1)[0][1] >= 3}
    if len(set(mapa.values())) != len(mapa):
        raise SystemExit(f"{fim}: dois nomes do transfermarkt para o mesmo clube: {mapa}")
    por_par = defaultdict(list)
    for t in tm:
        por_par[(mapa.get(t["m"]), mapa.get(t["v"]))].append(t)
    ok = dif = com = 0
    for j in liga:
        ts = por_par.get((j["mandante"], j["visitante"]), [])
        if len(ts) != 1 or j.get("awd"):
            continue
        t = ts[0]
        if (t["gm"], t["gv"]) != (j["gm"], j["gv"]):
            dif += 1
            r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (transfermarkt {t['gm']}-{t['gv']})")
            continue
        ok += 1
        if j["gols"]:
            continue
        gols, antes = [], (0, 0)
        for l in (l for l in t["lances"] if l["placar"]):
            agora = tuple(l["placar"])
            lado = 0 if agora == (antes[0] + 1, antes[1]) else 1 if agora == (antes[0], antes[1] + 1) else None
            if lado is None or not l["jogador"] or l["tipo"] not in TM_TIPO:
                gols = None
                break
            mi, ac = l["minuto"] or None, l["acrescimo"]   # "0'" = minuto desconhecido
            if mi and mi > 90 and ac is None:
                mi, ac = 90, mi - 90
            gols.append({"clube": (j["mandante"], j["visitante"])[lado], "jogador": nome_jogador(l["jogador"]), "minuto": mi,
                         "acrescimo": ac, "tipo": TM_TIPO[l["tipo"]], "fonte": "transfermarkt", "id_tm": l["tm_jogador"]})
            antes = agora
        if gols is not None and antes == (j["gm"], j["gv"]):
            j["gols"] = gols
            com += 1
    r["conf"]["transfermarkt"] = (ok, dif)
    r["tm"] = com


# ----------------------------------------------------------------------------------------------------- tabela
def tabela(jogos: list[dict], pv: int) -> dict[str, dict]:
    t = defaultdict(lambda: {"jogos": 0, "vitorias": 0, "empates": 0, "derrotas": 0, "gols_pro": 0, "gols_contra": 0, "pontos": 0})
    for j in jogos:
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            x = t[c]
            x["jogos"] += 1
            x["gols_pro"] += gp
            x["gols_contra"] += gc
            k = "vitorias" if gp > gc else "derrotas" if gp < gc else "empates"
            x[k] += 1
            x["pontos"] += pv if gp > gc else 1 if gp == gc else 0
    return t


def pontos_vitoria(tab: list[dict]) -> int | None:
    linhas = [x for x in tab if x.get("v") is not None]
    for pv in (2, 3):
        if linhas and all(x["pontos"] == pv * x["v"] + x["e"] for x in linhas):
            return pv
    # uma ou outra linha com punição: vale a regra da maioria
    for pv in (2, 3):
        if linhas and sum(x["pontos"] == pv * x["v"] + x["e"] for x in linhas) >= 0.8 * len(linhas):
            return pv
    return None


def d228(jogos: list[dict], liga_o: list[dict], r: dict) -> None:
    """D-228 (25/12/2026): jogo da RSSSF em rodada de vários dias ("Round 2 [Oct 20,21]", "[Oct 27,29,30]"): fica o dia
    do ogol quando ele tem o mesmo par e placar dentro do intervalo; senão o jogo fica sem data no pacote, com "data entre
    ... (a página dá só o intervalo)" na observação. O 1º dia fica só por dentro (ordem dos jogos: os ids não mudam)."""
    og = defaultdict(list)
    for o in liga_o:
        og[(o["mandante"], o["visitante"])].append(o)
    n_og = n_sem = 0
    for j in jogos:
        ent = j.get("entre")
        if not ent or j["fonte"] != "RSSSF":
            continue
        d1, d2 = ent
        nota = F.ler_rsssf.entre(d1, d2)
        o = next((x for x in og.get((j["mandante"], j["visitante"]), []) if (x["gm"], x["gv"]) == (j["gm"], j["gv"])
                  and x["data"]), None)
        if o and d1 <= o["data"] <= d2:
            j["data_saida"] = o["data"]
            j["obs"].append(nota[:-1] + "; dia do ogol)")   # D-245 (26/12/2026): o dia do ogol fica, com a nota do intervalo
            n_og += 1
        else:
            j["data_saida"] = None
            if o:
                nota = nota[:-1] + f"; o ogol dá {o['data'][8:]}/{o['data'][5:7]}/{o['data'][:4]}, fora desses dias)"
            j["obs"].append(nota)
            n_sem += 1
    if n_og:
        r["obs"].append(f"{n_og} jogo(s) da rodada de vários dias da RSSSF com o dia do ogol (D-228 e D-245)")
    if n_sem:
        r["obs"].append(f"{n_sem} jogo(s) da rodada de vários dias da RSSSF ficam sem data, com o intervalo na observação "
                        "(a página não dá o dia do jogo; D-228)")


# ----------------------------------------------------------------------------------------------------- uma edição
def edicao(of: dict, finais_copa: list[dict], usadas: set) -> dict:
    fim = of["fim"]
    r = {"of": of, "fim": fim, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "gols_dif": [], "art": [], "fonte_jogos": "", "pv": None, "esperados": None, "formato": ""}
    if fim <= 1974:
        return edicao_antiga(r, of, finais_copa, usadas)
    tabs = F.rsssf_tabelas(fim)
    for tab in tabs:   # clube que a página escreve errado (explicacoes.TABELA_CLUBE, com a prova)
        for x in tab:
            if (fim, x["nome"]) in TABELA_CLUBE:
                x["clube"], x["nota_clube"] = TABELA_CLUBE[(fim, x["nome"])]
    n_tab = GRUPOS.get(fim, 1)
    tabs = tabs[:n_tab] if fim != 1986 else tabs
    grupos = {}
    if fim in GRUPOS and fim != 1986:
        for g, tab in zip("AB", tabs):
            for x in tab:
                grupos[x["clube"]] = g
    base = [x for tab in tabs for x in tab] if fim != 1986 else tabs_1986(tabs)
    clubes_tab = {x["clube"] for x in base}
    n = len(clubes_tab) if fim not in GRUPOS else None
    esperados = n * (n - 1) if n else sum(len(t) * (len(t) - 1) for t in tabs) if fim in (1975, 1982) else None
    r["esperados"] = esperados
    pv = pontos_vitoria(base)
    r["pv"] = pv
    # jogos da liga
    liga_r = F.rsssf_liga(fim)
    liga_o = F.ogol(fim)
    if n:   # o ogol põe jogos do playoff como rodadas a mais (2002/03, 2003/04: R23-R25)
        liga_o = [j for j in liga_o if not j["rodada"] or j["rodada"] <= 2 * (n - 1)]
    if fim <= 2006 and esperados and len(liga_r) == esperados:
        liga, r["fonte_jogos"] = liga_r, "RSSSF"
    elif liga_o:
        liga, r["fonte_jogos"] = liga_o, "ogol"
    elif liga_r and esperados and len(liga_r) >= 0.9 * esperados:
        liga, r["fonte_jogos"] = liga_r, "RSSSF"
        if len(liga_r) < esperados:
            r["obs"].append(f"a RSSSF tem {len(liga_r)} dos {esperados} jogos da fase de liga")
    else:
        liga = []
        r["fonte_jogos"] = "nenhuma (só a tabela)" if not liga_r else f"RSSSF incompleta ({len(liga_r)} jogos): fora"
        if liga_r and fim == 1976:   # temporada abandonada: entram os jogos que houve
            liga, r["fonte_jogos"] = liga_r, f"RSSSF (temporada abandonada: {len(liga_r)} jogos)"
    # jogos decididos fora de campo (RSSSF "awd"): vale o placar dado, também quando os jogos vêm do ogol
    for x in (x for x in liga_r if x["awd"]):
        alvo = next((j for j in liga if (j["mandante"], j["visitante"]) == (x["mandante"], x["visitante"])), None)
        if alvo is None:
            liga.append(x)
            alvo = x
        alvo.update(gm=x["gm"], gv=x["gv"], awd=True, campo=x["campo"], gols=[], obs_fonte=x["obs_fonte"])
    for j in liga:
        j["grupo"] = grupos.get(j["mandante"], "")
        if j.get("awd"):
            motivo = re.search(r"([A-Z][\w'-]+ (?:fielded|used)[^\];]*|[A-Z][\w'-]+ dns)", j["obs_fonte"])
            j["obs"].append("decidido fora de campo: placar dado " + f"{j['gm']}-{j['gv']}" +
                            (f", {j['campo'][0]}-{j['campo'][1]} em campo" if j.get("campo") else "") +
                            (f" ({motivo_pt(motivo.group(1))})" if motivo else "") + " (RSSSF)")
    # autores: RSSSF (quando os jogos vêm do ogol, procura o mesmo jogo na RSSSF)
    idx_r = {(x["mandante"], x["visitante"]): x for x in liga_r}
    for j in liga:
        fonte_aut = j if j["fonte"] == "RSSSF" else idx_r.get((j["mandante"], j["visitante"]))
        if fonte_aut and (fonte_aut["gm"], fonte_aut["gv"]) == (j["gm"], j["gv"]):
            j["gols"], txt = autores_rsssf(fonte_aut)
            if txt and not j["gols"]:
                j["gols_texto"] = txt
    if 2007 <= fim <= 2022:   # autores do transfermarkt (rodadas), onde a RSSSF e a ESPN não têm
        autores_tm(fim, liga, r)
    playoff =F.rsssf_playoff(fim) if fim in (1975, 1982) or 1991 <= fim <= 2007 else []
    for j in playoff:
        a, txt = autores_rsssf(j)
        j["gols"], j["gols_texto"] = a, (txt if not a else "")
        if j.get("gols_fonte"):   # autores de outra fonte (explicacoes.RSSSF_CORRIGE)
            j["gols"] = [{"clube": c, "jogador": n, "minuto": mi, "acrescimo": None, "tipo": "normal", "fonte": "Wikipédia"}
                         for c, n, mi in j["gols_fonte"]]
            j["gols_texto"] = ""
    for x in EXTRAS.get(fim, []):   # finais que a página da RSSSF não tem (explicacoes.EXTRAS)
        playoff.append({"mandante": x["mandante"], "visitante": x["visitante"], "gm": x["gm"], "gv": x["gv"], "pm": None,
                        "pv": None, "prorrogacao": False, "gol_de_ouro": False, "data": x["data"], "hora": None,
                        "rodada": None, "fase": x["fase"], "grupo": "", "estadio": x["estadio"], "cidade": x["cidade"],
                        "publico": x["publico"], "fonte": "Wikipédia", "fonte_id": x["fonte_id"], "autores": "",
                        "obs_fonte": "", "perna": None, "secao": "", "cartoes": [], "obs": [x["obs"]], "gols_texto": "",
                        "gols": [{"clube": c, "jogador": n, "minuto": mi, "acrescimo": None, "tipo": "normal",
                                  "fonte": "Wikipédia"} for c, n, mi in sorted(x["gols"], key=lambda g: g[2])]})
    jogos = liga + playoff
    # ESPN (2022/23 em diante); jogo da liga que o ogol não tem entra pela ESPN
    esp = F.espn(fim)
    if esp and esperados and len(liga) < esperados:
        tem = {(j["mandante"], j["visitante"]) for j in liga}
        for (m, v, d), e in esp.items():
            if (m, v) not in tem and grupos.get(m, "") == grupos.get(v, "") and m in clubes_tab and v in clubes_tab:
                novo = {"mandante": m, "visitante": v, "gm": int(e["gols_mandante"]), "gv": int(e["gols_visitante"]),
                        "pm": None, "pv": None, "prorrogacao": False, "gol_de_ouro": False, "data": d, "hora": None,
                        "rodada": None, "fase": "Liga", "grupo": "", "estadio": None, "publico": None, "fonte": "ESPN",
                        "fonte_id": f"espn:{e['id']}", "autores": "", "obs_fonte": "", "perna": None, "secao": "",
                        "gols": [], "cartoes": [], "obs": ["o ogol não tem este jogo: entra pela ESPN"]}
                liga.append(novo)
                jogos.append(novo)
                r["obs"].append(f"1 jogo que falta no ogol entrou pela ESPN ({m} x {v}, {d})")
    if esp:
        ok = dif = 0
        for j in jogos:
            e = next((esp[k] for d in (0, -1, 1) if (k := (j["mandante"], j["visitante"], dia(j["data"], d))) in esp), None)
            if e and j.get("awd"):
                j["cartoes"] = []
                continue
            if e:
                if (int(e["gols_mandante"]), int(e["gols_visitante"])) == (j["gm"], j["gv"]):
                    ok += 1
                    juntar_espn(j, e)
                else:
                    dif += 1
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ESPN "
                                     f"{e['gols_mandante']}-{e['gols_visitante']})")
        r["conf"]["ESPN"] = (ok, dif)
        r["gols_dif"] += [j["gols_dif"] for j in jogos if j.get("gols_dif")]
    # conferência dos placares com a outra fonte (RSSSF x ogol)
    if r["fonte_jogos"] == "ogol" and liga_r and len(liga_r) >= 0.9 * (esperados or 0):
        ok = 0
        for j in liga:
            x = idx_r.get((j["mandante"], j["visitante"]))
            if x:
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (RSSSF {x['gm']}-{x['gv']})")
        r["conf"]["RSSSF"] = (ok, len(liga) - ok)
    elif r["fonte_jogos"] == "RSSSF" and liga_o:
        idx_o = {(x["mandante"], x["visitante"]): x for x in liga_o}
        ok = 0
        for j in liga:
            x = idx_o.get((j["mandante"], j["visitante"]))
            if x:
                if (x["gm"], x["gv"]) == (j["gm"], j["gv"]):
                    ok += 1
                else:
                    r["difs"].append(f"{j['data']} {j['mandante']} {j['gm']}-{j['gv']} {j['visitante']} (ogol {x['gm']}-{x['gv']})")
        r["conf"]["ogol"] = (ok, len(liga) - ok)
    d228(jogos, liga_o, r)
    for j in liga:   # D-246: o dia com "?" na RSSSF; o jogo vem do ogol, que dá o dia (explicacoes.DATA_INCERTA)
        d = DATA_INCERTA.get((fim, j["mandante"], j["visitante"]))
        if d and j["fonte"] == "ogol" and j["data"]:
            j["obs"].append(f"data incerta (a página: {d[8:]}/{d[5:7]}?; dia do ogol, {j['data'][8:]}/{j['data'][5:7]}/{j['data'][:4]})")
    # tabela calculada x tabela da RSSSF
    if liga and pv and fim != 1976:
        calc = tabela(liga, pv)
        for x in base:
            if x.get("v") is None:
                continue
            c = calc.get(x["clube"])
            pub = {"jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"],
                   "gols_contra": x["gc"], "pontos": x["pontos"]}
            if pv and x.get("v") is not None:
                pub["pontos"] = pv * x["v"] + x["e"]   # o ajuste (punição/bônus) vai na classificação e na observação
            if not c or any(c[k] != v for k, v in pub.items()):
                r["difs"].append(f"tabela, {x['clube']}: RSSSF {pub}, jogos { {k: (c or {}).get(k) for k in pub} }")
    # classificação final
    camp, vice = of["campeao"], of["vice"]
    if fim in GRUPOS and fim != 1986:
        ordem = sorted(base, key=lambda x: (-(x["pontos"] or 0), -((x["gp"] or 0) - (x["gc"] or 0)), -(x["gp"] or 0)))
    else:
        ordem = base
    if camp:
        ordem = sorted(ordem, key=lambda x: (x["clube"] != camp, x["clube"] != vice))
    ordem_liga = [x["clube"] for x in ordem]   # a tabela publicada fica na ordem de antes (campeão e vice em cima)
    ordem, nota_po = ordem_playoff(ordem, playoff, camp, vice, pv)
    for i, x in enumerate(ordem, 1):
        ajuste = ""
        if pv and x.get("v") is not None and x["pontos"] != pv * x["v"] + x["e"]:
            ajuste = x["pontos"] - (pv * x["v"] + x["e"])
            r["obs"].append(f"{x['clube']}: {ajuste:+d} ponto(s) na tabela da RSSSF (punição ou bônus)")
        # RC5-600: "Relegated" na linha (não a "Relegation Playoff"), explicacoes.REBAIXADO e NAO_REBAIXADO
        reb = (bool(re.search(r"(?i)\brelegated\b", x["obs"] or "")) or x["clube"] in REBAIXADO.get(fim, {})) \
            and x["clube"] not in NAO_REBAIXADO.get(fim, {})
        sit = "campeao" if camp and x["clube"] == camp else "rebaixado" if reb else ""
        nota_reb = ("rebaixado: " + REBAIXADO[fim][x["clube"]] if x["clube"] in REBAIXADO.get(fim, {}) else
                    "não rebaixado: " + NAO_REBAIXADO[fim][x["clube"]] if x["clube"] in NAO_REBAIXADO.get(fim, {}) else "")
        r["clf"].append({"posicao": i, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"],
                         "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"],
                         "ajuste_pontos": ajuste, "situacao": sit, "fonte": "RSSSF (tabela da fase de liga)" +
                         ("; campeão e vice da lista oficial em cima" if camp else ""),
                         "observacao": "; ".join(o for o in ((f"grupo {grupos[x['clube']]}" if x["clube"] in grupos else ""),
                                                             nota_po.get(x["clube"], ""), x.get("nota_clube", ""), nota_reb,
                                                             NOTA_LINHA.get(fim, {}).get(x["clube"], "")) if o)})
        r["pub"].append({"fase": "Liga", "grupo": grupos.get(x["clube"], ""), "posicao": x["pos"], "nome_fonte": x["nome"],
                         "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"], "empates": x["e"], "derrotas": x["d"],
                         "gols_pro": x["gp"], "gols_contra": x["gc"], "pontos": x["pontos"], "fonte": f"RSSSF (sau{fim})"})
    r["pub"].sort(key=lambda x: ordem_liga.index(x["clube"]))
    if camp and camp not in clubes_tab:
        r["difs"].append(f"campeão {camp} não está na tabela da RSSSF")
    # fases
    if jogos or base:
        if fim in GRUPOS and fim != 1986:
            r["fases"].append(("Liga", "grupos", "pontos_corridos", 2))
        else:
            r["fases"].append(("Liga", "liga", "pontos_corridos", ""))
    for f in sorted({j["fase"] for j in playoff}, key=lambda f: ORDEM_FASE[f]):
        lst = [j for j in playoff if j["fase"] == f]
        pares = Counter(frozenset((j["mandante"], j["visitante"])) for j in lst)
        r["fases"].append((f, "mata_mata", "ida_volta" if max(pares.values()) >= 2 else "jogo_unico", ""))
    # o playoff confere o campeão oficial
    final = [j for j in playoff if j["fase"] == "Final"]
    if final and camp:
        fj = final[-1]
        venc = fj["mandante"] if (fj["gm"], fj["pm"] or 0) > (fj["gv"], fj["pv"] or 0) else fj["visitante"]
        if venc != camp:
            r["difs"].append(f"final da RSSSF: {fj['mandante']} {fj['gm']}-{fj['gv']} {fj['visitante']}, campeão oficial {camp}")
    elif camp and 1991 <= fim <= 2007:
        r["obs"].append("a RSSSF não tem o jogo da final; campeão e vice da lista oficial")
    if fim == 1976:
        r["obs"].append("temporada abandonada no meio (lista oficial: cancelada); jogos e tabela até a parada, sem campeão")
    r["art"] = F.rsssf_artilheiro(fim)
    r["jogos"] = jogos
    r["formato"] = formato(fim, len(clubes_tab), bool(playoff), r["fonte_jogos"])
    return r


def ordem_playoff(ordem: list[dict], playoff: list[dict], camp: str | None, vice: str | None,
                  pv: int | None = None) -> tuple[list[dict], dict]:
    """Regra comum da ordem (D-02, D-263, D-268; bloco de 30/12/2026): abaixo do campeão e do vice, primeiro a fase
    alcançada no playoff do título (a disputa do 3º lugar decide o 3º e o 4º; quem perdeu na 2ª fase da escadinha fica
    acima de quem perdeu na 1ª); entre os eliminados na mesma fase, a campanha toda (liga e playoff; sem isento, D-295,
    recado de 02/01/2027), e os que não foram ao playoff pela ordem da liga (a ordem da tabela da RSSSF no empate). O campeão e o vice não
    mudam (D-262). Devolve a ordem e a nota de cada clube que mudou de lugar."""
    if not playoff:
        return ordem, {}
    em = lambda f: {c for j in playoff if j["fase"] == f for c in (j["mandante"], j["visitante"])}  # noqa: E731
    final, seg, pri, semi = em("Final"), em("Segunda fase"), em("Primeira fase"), em("Semifinal")
    nivel, nota = {}, {}
    terceiro = [j for j in playoff if j["fase"] == "Disputa do 3º lugar"]
    if terceiro:
        j = terceiro[-1]
        v = j["mandante"] if (j["gm"], j["pm"] or 0) > (j["gv"], j["pv"] or 0) else j["visitante"]
        p = j["visitante"] if v == j["mandante"] else j["mandante"]
        nivel[v], nivel[p] = 4, 3
        nota[v] = f"3º pela disputa do 3º lugar (venceu o {p}; D-02)"
        nota[p] = f"4º pela disputa do 3º lugar (perdeu para o {v}; D-02)"
    for c in semi - final - set(nivel):
        nivel[c] = 2
        nota[c] = "eliminado na semifinal do playoff (fase alcançada, D-02; entre os eliminados, a campanha toda, D-295)"
    for c in seg - final:
        nivel[c] = 2
        nota[c] = "eliminado na 2ª fase do playoff, acima do eliminado na 1ª (fase alcançada, D-02)"
    for c in pri - seg - final:
        nivel[c] = 1
        nota[c] = "eliminado na 1ª fase do playoff (fase alcançada, D-02)"
    # D-295 (recado de 02/01/2027, RC5-597): sem isento, entre os eliminados na mesma fase do playoff vale a campanha
    # toda (a liga mais os jogos do playoff: pontos, saldo, gols pró); a ordem da liga só no empate completo. Os que não
    # foram ao playoff jogaram só a liga: fica a ordem dela.
    pv = pv or 2
    camp_po = defaultdict(lambda: [0, 0, 0])
    for j in playoff:
        for c, gp, gc in ((j["mandante"], j["gm"], j["gv"]), (j["visitante"], j["gv"], j["gm"])):
            camp_po[c][0] += pv if gp > gc else 1 if gp == gc else 0
            camp_po[c][1] += gp - gc
            camp_po[c][2] += gp

    def campanha(x: dict) -> tuple:
        if not nivel.get(x["clube"]) or x.get("v") is None:
            return (0, 0, 0)
        p = camp_po[x["clube"]]
        return (-((x["pontos"] or 0) + p[0]), -((x["gp"] or 0) - (x["gc"] or 0) + p[1]), -((x["gp"] or 0) + p[2]))
    topo = [x for x in ordem if x["clube"] in (camp, vice)]
    resto = [x for x in ordem if x["clube"] not in (camp, vice)]
    nova = topo + sorted(resto, key=lambda x: (-nivel.get(x["clube"], 0), campanha(x)))   # estável: a liga no empate
    antes = {x["clube"]: i for i, x in enumerate(ordem)}
    return nova, {x["clube"]: nota[x["clube"]] for i, x in enumerate(nova) if x["clube"] in nota and antes[x["clube"]] != i}


def tabs_1986(tabs: list[list[dict]]) -> list[dict]:
    """1985/86: a ordem final é a dos grupos finais (título 1-4, classificação 5-8, rebaixamento 9-12)."""
    finais = [x for t in tabs for x in t if re.search(r"(?i)pool", x["secao"])]
    return sorted(finais, key=lambda x: x["pos"])


def edicao_antiga(r: dict, of: dict, finais: list[dict], usadas: set) -> dict:
    fim, camp, vice = of["fim"], of["campeao"], of["vice"]
    r["fonte_jogos"] = "Copa do Rei (RSSSF), só a final"
    r["formato"] = "mata-mata (His Majesty's League)"
    if not camp:
        r["obs"].append(f"temporada {of['situacao']} (lista oficial)")
        r["fonte_jogos"] = "nenhuma"
        return r
    f = next((x for d in (1, 0) for x in finais if x["fim"] == fim - d and id(x) not in usadas
              and {x["campeao"], x["vice"]} == {camp, vice} and x["campeao"] == camp), None)
    if f:
        usadas.add(id(f))
        r["jogos"].append({"mandante": f["campeao"], "visitante": f["vice"], "gm": f["gm"], "gv": f["gv"], "pm": f["pm"],
                           "pv": f["pv"], "prorrogacao": f["pm"] is not None, "gol_de_ouro": False, "data": None, "hora": None,
                           "rodada": None, "fase": "Final", "grupo": "", "estadio": None, "publico": None,
                           "fonte": "RSSSF (Copa do Rei)", "fonte_id": "saucuphist", "autores": "", "gols": [], "cartoes": [],
                           "obs": [f"final da Copa do Rei {f['fim'] - 1}/{f['fim'] % 100:02d} na RSSSF (\"{f['linha']}\"); a "
                                   "federação conta esse torneio como o campeonato da época; mando de campo não informado "
                                   "(campeão como mandante)"]})
        r["fases"].append(("Final", "mata_mata", "jogo_unico", ""))
    else:
        r["obs"].append("a RSSSF não tem a final com esse par de clubes (só campeão e vice da lista oficial)")
    for i, c in enumerate((camp, vice), 1):
        if c:
            r["clf"].append({"posicao": i, "clube": c, "jogos": "", "vitorias": "", "empates": "", "derrotas": "", "gols_pro": "",
                             "gols_contra": "", "pontos": "", "ajuste_pontos": "", "situacao": "campeao" if i == 1 else "",
                             "fonte": "lista oficial (relatório da federação, 2025; Wikipédia)", "observacao": "vice" if i == 2 else ""})
    return r


def formato(fim: int, n: int, playoff: bool, fonte: str) -> str:
    if fim == 1975:
        return "dois grupos de 8 e final"
    if fim == 1982:
        return "dois grupos de 10 e playoff (semifinais, 3º lugar e final)"
    if fim == 1986:
        return "dois grupos de 6 e grupos finais (título, classificação, rebaixamento)"
    if fim == 1976:
        return f"pontos corridos ({n} clubes), abandonado"
    s = f"pontos corridos, {n} clubes"
    if playoff or 1991 <= fim <= 2007:
        s += "; playoff do título entre os 4 primeiros"
    return s


# ----------------------------------------------------------------------------------------------------- saída
def escrever(nome: str, campos: list[str], linhas: list[dict]) -> None:
    with (PACOTE / f"{nome}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        for l in linhas:
            w.writerow({k: ("" if l.get(k) is None else l.get(k)) for k in campos})


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    so = {int(a) for a in sys.argv[1:]}
    oficiais = [o for o in lista() if not so or o["fim"] in so]
    finais, usadas = F.copa_do_rei(), set()
    res = [edicao(o, finais, usadas) for o in oficiais]
    geral = Counter((g["clube"], g["jogador"]) for r in res for j in r["jogos"] for g in j["gols"])   # unificar_nomes
    for r in res:
        unificar_nomes(r["jogos"], geral, r["of"]["temporada"])   # RC5-343, RC5-608
    for cl, tot, anos in unificar_entre_temporadas(res):   # D-313
        print("grafias entre temporadas:", cl, tot, anos)
    ed_l, fa_l, pa_l, go_l, ca_l, cf_l, pu_l, ar_l, co_l = [], [], [], [], [], [], [], [], []
    usados, nomes_fonte = set(), defaultdict(lambda: defaultdict(set))
    en_art, ar_art = wiki_en_artilheiros(), wiki_ar_artilheiros()
    ar_diverge = sorted(f for f in ar_art if f in en_art and {g for *_, g in ar_art[f]} != {g for *_, g in en_art[f]})
    print("Wikipédias en e ar divergem no artilheiro em", ar_diverge, "(D-312)")
    for r in res:
        of, fim = r["of"], r["fim"]
        tp = of["temporada"]
        art_l, nota_art = artilheiro(r, en_art, ar_art, ar_diverge) if fim > 1974 else ([], "")   # D-324, RC5-656
        if nota_art:
            r["obs"].append(nota_art)
        ed_l.append({"temporada": tp, "ano_inicio": fim - 1, "ano_fim": fim, "nome_oficial": nome_oficial(fim),
                     "num_clubes": len(r["clf"]) if fim > 1974 else "", "pontos_vitoria": r["pv"] or "",
                     "formato": r["formato"], "campeao": of["campeao"] or "", "vice": of["vice"] or "",
                     "fontes": "lista oficial (federação, 2025)" + (f"; jogos: {r['fonte_jogos']}" if r["jogos"] else "") +
                               ("; tabela: RSSSF" if r["pub"] else ""),
                     "observacao": "; ".join(r["obs"])})
        for o, (f, tipo, serie, ng) in enumerate(r["fases"], 1):
            fa_l.append({"temporada": tp, "ordem": o, "fase": f, "tipo": tipo, "num_grupos": ng, "formato_serie": serie,
                         "criterio": "pontos, saldo de gols, gols pró" if tipo != "mata_mata" else
                                     "gols no agregado, pênaltis" if serie == "ida_volta" else "prorrogação e pênaltis"})
        gols_ed = autores = 0
        jogos = sorted(r["jogos"], key=lambda j: (ORDEM_FASE[j["fase"]], j["data"] or "", j.get("rodada") or 0))
        for n, j in enumerate(jogos, 1):
            pid = f"{fim}-{n:04d}"
            obs = list(j["obs"])
            if j["prorrogacao"] and not any(o.startswith("prorrogação") for o in obs):
                obs.append("prorrogação" + (" com gol de ouro" if j["gol_de_ouro"] else ""))
            if j["pm"] is not None:
                obs.append(f"{j['mandante'] if j['pm'] > j['pv'] else j['visitante']} venceu nos pênaltis por "
                           f"{max(j['pm'], j['pv'])}-{min(j['pm'], j['pv'])}")
            if j.get("perna"):
                obs.append("jogo de ida" if j["perna"] == 1 else "jogo de volta")
            pa_l.append({"id": pid, "temporada": tp, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"],
                         "data": j.get("data_saida", j["data"]), "hora": j["hora"], "mandante": j["mandante"],
                         "visitante": j["visitante"],
                         "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": j["pm"],
                         "penaltis_visitante": j["pv"], "resultado_especial": "awd" if j.get("awd") else "",
                         "estadio": j["estadio"], "cidade": j.get("cidade", ""),
                         "publico": j["publico"], "fonte": j["fonte"], "fonte_id": j["fonte_id"],
                         "gols_texto": j.get("gols_texto", ""), "observacao": "; ".join(obs)})
            usados |= {j["mandante"], j["visitante"]}
            gols_ed += j["gm"] + j["gv"]
            for g in j["gols"]:
                go_l.append(dict(g, partida_id=pid))
                autores += 1
            for c in j["cartoes"]:
                ca_l.append(dict(c, partida_id=pid, fonte="ESPN"))
        for c in r["clf"]:
            cf_l.append(dict(c, temporada=tp))
            usados.add(c["clube"])
        for p in r["pub"]:
            pu_l.append(dict(p, temporada=tp))
            nomes_fonte[p["clube"]]["rsssf"].add((p["nome_fonte"], fim))
        ar_l += art_l
        co_l.append({"temporada": tp, "jogos": len(jogos), "jogos_esperados": (r["esperados"] or "") if r["jogos"] else "",
                     "tabelas_conferidas": 1 if r["pub"] and r["jogos"] and r["fonte_jogos"] and fim != 1976 else 0,
                     "tabelas_divergentes": 1 if any(d.startswith("tabela") for d in r["difs"]) else 0, "gols": gols_ed,
                     "gols_com_autor": autores, "observacao": "; ".join(r["difs"][:3])})
    # nomes do ogol e da ESPN (escudos)
    for arq in sorted((DADOS / "ogol").glob("*.json")):
        fim = int(arq.stem)
        for o in json.loads(arq.read_text(encoding="utf-8")):
            for nm in (o["mandante"], o["visitante"]):
                if clube(nm):
                    nomes_fonte[clube(nm)]["ogol"].add((nm, fim))
    for arq in sorted((DADOS / "espn").glob("*.json")):
        fim = int(arq.stem[-4:])
        for e in json.loads(arq.read_text(encoding="utf-8")):
            for nm in (e["mandante"], e["visitante"]):
                if clube(nm):
                    nomes_fonte[clube(nm)]["espn"].add((nm, fim))
    cl_l = []
    for c in sorted(usados):
        cidade, prov = CLUBES[c]
        partes = []
        for fonte, s in sorted(nomes_fonte[c].items()):
            por = defaultdict(set)
            for nm, a in s:
                por[nm].add(a)
            for nm, anos in sorted(por.items(), key=lambda x: min(x[1])):
                partes.append(f"{fonte}:{nm}:{min(anos) if min(anos) == max(anos) else f'{min(anos)}-{max(anos)}'}")
        cl_l.append({"clube": c, "regiao": prov, "cidade": cidade, "pais": "KSA", "nomes_fonte": "|".join(partes)})
    (PACOTE / "competicao.json").write_text(json.dumps({
        "slug": "ksa-1", "nome": "Campeonato Saudita", "nome_curto": "Saudita", "tipo": "liga", "nivel": 1, "pais": "KSA",
        "pais_nome": "Arábia Saudita", "regiao": None, "confederacao": "AFC", "rotulo_painel": "Saudita",
        "menu_painel": "Arábia Saudita · 1ª divisão", "do_painel": "do Campeonato Saudita", "o_painel": "o Campeonato Saudita",
        "observacao": "His Majesty's League (1957/58-1973/74, mata-mata), Liga de Classificação (1974/75), Premier League "
                      "(1975/76-2006/07) e Pro League (2007/08 em diante), como o relatório oficial da federação (2025)"},
        ensure_ascii=False, indent=1), encoding="utf-8")
    escrever("paises", ["codigo", "nome", "confederacao"], [{"codigo": "KSA", "nome": "Arábia Saudita", "confederacao": "AFC"}])
    escrever("clubes", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], cl_l)
    escrever("edicoes", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "formato", "campeao",
                         "vice", "fontes", "observacao"], ed_l)
    escrever("fases", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    escrever("partidas", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    escrever("gols", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], go_l)
    escrever("cartoes", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], ca_l)
    escrever("classificacao_final", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cf_l)
    escrever("classificacao_rodada", ["temporada", "rodada", "clube", "posicao", "pontos", "jogos", "vitorias", "empates",
                                      "derrotas", "gols_pro", "gols_contra", "zona"], [])
    escrever("tabelas_publicadas", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias", "empates",
                                    "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], pu_l)
    escrever("artilheiros", ["temporada", "jogador", "clube", "gols", "fonte"], ar_l)
    escrever("conferencia", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    print(f"{len(ed_l)} edições, {len(pa_l)} jogos, {len(go_l)} gols com autor, {len(ca_l)} cartões, {len(cl_l)} clubes")
    for r in res:
        print(r["of"]["temporada"], "|", r["fonte_jogos"], "| jogos", len(r["jogos"]), "esp", r["esperados"], "| pv", r["pv"],
              "| conf", r["conf"], "| difs", len(r["difs"]), r["difs"][:2], "|", "; ".join(r["obs"])[:80])
    json.dump([{"temporada": r["of"]["temporada"], "difs": r["difs"], "obs": r["obs"], "conf": r["conf"], "gols_dif": r["gols_dif"],
                "fonte_jogos": r["fonte_jogos"], "formato": r["formato"], "tm": r.get("tm")} for r in res],
              open(PACOTE.parent / "conferencia_detalhe.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    import relatorio
    relatorio.main()


if __name__ == "__main__":
    main()
