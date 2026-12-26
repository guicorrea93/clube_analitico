"""Datas de jogo do transfermarkt e da RSSSF para o ukr-1 (revisão de 26/12/2026, UKR1-005 e UKR1-008; regra comum
datas.data_por_fontes).

O ogol dá a data da RODADA ao jogo adiado ou antecipado (1995/96 Nyva Ternopil x Dynamo Kyiv em 06/08/1995, jogado em
16/11). Quando o transfermarkt e a RSSSF dão os dois o mesmo outro dia, fica o deles (o importador chama
datas.data_por_fontes). O jogo que o ogol não tem (os anulados do Arsenal Kyiv em 2013/14) fica com a data do transfermarkt.

- transfermarkt: o calendário (gesamtspielplan) de cada temporada em data/coleta/ukr-1/transfermarkt/cal/<saison>.html
  (as páginas que a revisão UKR1 baixou em 25/12/2026, reduzidas aos jogos; saison_id = o ano de início; 1991 = a
  primavera de 1992; o tm não tem 1992/93). Os nomes do tm viram chaves por transfermarkt.votar_nomes (as palavras do
  nome e, depois, os jogos), conferidos pelo casamento: só vale o jogo do mesmo par com o mesmo placar.
- RSSSF: a página da temporada (data/coleta/ukr-1/rsssf/oekrYY.html), do 1º "Final Table" até a tabela seguinte que não é
  da 1ª divisão (a 2ª divisão e a copa vêm depois). Data PRÓPRIA do jogo (a única que vale como fonte na data_por_fontes):
  o colchete no fim da linha ("[November 16]") ou o cabeçalho de um dia só ("[Jul 7]", "Round 2 [Jul 17]", "Round 1,
  played on July 25th."). O cabeçalho de vários dias ("[Jul 19-20]") é intervalo e não dá a data; o dia com "?" também
  não. Os nomes (curtos e em várias transliterações: "Metalurh Z", "Nyva T", "Zorja Luhans'k") viram chaves pelo
  cadastro (clubes.esd) e, sem ele, pelo único clube da temporada cujo nome começa igual.
"""
from __future__ import annotations

import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
import intervalos  # noqa: E402
import transfermarkt  # noqa: E402

TM = AQUI.parent.parent / "data" / "coleta" / "ukr-1" / "transfermarkt" / "cal"
URL_TM = "https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/UKR1/saison_id/{saison}"


def saison_tm(t: str) -> int | None:
    """1992 -> 1991 (a primavera de 1992 é a edição 1991 do tm); 1992/93 -> None (o tm não tem); 1993/94 -> 1993."""
    if t == "1992":
        return 1991
    if t == "1992/93":
        return None
    return int(t[:4])


def calendario_tm(t: str) -> list[dict]:
    s = saison_tm(t)
    arq = TM / f"{s}.html"
    if s is None or not arq.exists():
        return []
    return transfermarkt.calendario(arq.read_text(encoding="utf-8"))


def nomes_tm(cal: list[dict], jogos: list[dict]) -> dict[str, str]:
    """Nome do tm -> chave, pela votação comum; jogos com m, v, gm, gv."""
    return {n: k for n, (k, _) in transfermarkt.votar_nomes(cal, jogos).items()}


# ------------------------------------------------------------------ RSSSF
_JOGO_1 = re.compile(r"^\s*(?P<m>[^\[\]\d:]*[^\s\[\]\d:])\s+-\s+(?P<v>[^\[\]\d:]*[^\s\[\]\d:])\s+(?P<a>\d+)\s*:\s*(?P<b>\d+)")
_JOGO_2 = re.compile(r"^\s*(?P<m>[^\[\]\d]*?[^\s\d\[\]])\s+(?P<a>\d+)\s*-\s*(?P<b>\d+)\s+(?P<v>[^\[\]\(\d\s][^\[\]\(]*?)\s*"
                     r"(?:\(|\[|Att|$)")
_PLAYED = re.compile(r"(?i)played on\s+([A-Za-z]{3,9})\s+(\d{1,2})")
_MESES = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}
_FIM_SECAO = re.compile(r"(?im)^\s*(?:final tables?|table at abandonment|table)\s*:?\s*$")


def _normal(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", " ", re.sub(r"['’`ʼ]", "", s))).strip()


def _nomes_tabela(texto: str, p: int) -> list[str]:
    return re.findall(r"(?m)^\s*\d+\.\s*(\S.*?)\s{2,}\d+\s", texto[p:p + 4000])[:8]


def secao_primeira(texto: str, e_da_liga) -> str:
    """Da 1ª tabela ("Final Table:", "Table at abandonment:") até a tabela seguinte cujos clubes não são da 1ª divisão (a
    2ª divisão) ou que repete a 1ª (a página repete a tabela da liga no fim da seção), o que vier primeiro;
    e_da_liga(nome) diz se o nome é de um clube da temporada. Na repetição seguida de outra tabela só com clubes da liga
    (os grupos do título e de rebaixamento, de 2016/17 a 2019/20), a seção continua."""
    tabs = [m.start() for m in _FIM_SECAO.finditer(texto)]
    if not tabs:
        return texto
    ini = tabs[0]
    primeira = _nomes_tabela(texto, ini)

    def da_liga(linhas):
        return bool(linhas) and sum(1 for n in linhas if e_da_liga(n)) * 2 >= len(linhas)
    for k, p in enumerate(tabs[1:], 1):
        linhas = _nomes_tabela(texto, p)
        if linhas and not da_liga(linhas):
            return texto[ini:p]
        if linhas == primeira:
            depois = [_nomes_tabela(texto, q) for q in tabs[k + 1:k + 2]]
            if not (depois and depois[0] != primeira and da_liga(depois[0])
                    and all(e_da_liga(n) for n in depois[0])):
                return texto[ini:p]
    return texto[ini:]


def _dia(mes: str, dia: str, ano_inicio: int, ano_civil: bool) -> str | None:
    m = _MESES.get(mes[:3].lower())
    if not m:
        return None
    try:
        return date(ano_inicio if ano_civil or m >= 7 else ano_inicio + 1, m, int(dia)).isoformat()
    except ValueError:
        return None


def jogos_rsssf(texto: str, ano_inicio: int, ano_civil: bool = False) -> list[dict]:
    """Os jogos da seção, na ordem da página: {"m", "v" (nomes da página), "gm", "gv", "data" (a data própria: o colchete
    da linha ou o cabeçalho de um dia só; None no intervalo e no dia com "?"), "linha"}."""
    res, atual = [], None
    for l in texto.split("\n"):
        l = l.replace("\t", " ")
        jm = None if re.match(r"^\s*-?\d+\.", l) else (_JOGO_1.match(l) or _JOGO_2.match(l))
        if jm:
            fim = l[jm.end():]
            iv = intervalos.ler(fim, ano_inicio, ano_civil)
            propria = iv["ini"] if iv and iv["tipo"] == "dia" and not iv["incerto"] else None
            if iv and not propria:   # colchete de intervalo ou com "?" na linha: sem data própria
                d = None
            else:
                d = propria or atual
            res.append({"m": jm.group("m").strip(), "v": jm.group("v").strip(), "gm": int(jm.group("a")),
                        "gv": int(jm.group("b")), "data": d, "linha": l.strip()})
            continue
        pl = _PLAYED.search(l)
        if pl:
            atual = _dia(pl.group(1), pl.group(2), ano_inicio, ano_civil)
            continue
        iv = intervalos.ler(l, ano_inicio, ano_civil)
        rodada = re.match(r"(?i)^\s*(round|tour|matchday)\s+\d+", l)
        if iv:
            atual = iv["ini"] if iv["tipo"] == "dia" and not iv["incerto"] else None
        elif rodada:   # rodada sem data: não herda a da anterior
            atual = None
    return res


def resolver_nomes(nomes: list[str], chaves: set[str], esd) -> dict[str, str]:
    """Nome da página -> chave da temporada: o cadastro (esd) quando dá uma chave da temporada; senão, a única chave cujo
    nome normalizado começa pelo nome da página (sem a abreviatura final: "Metalurh Z" -> "metalurh z..."), ou cujas
    palavras começam pelas da página ("Nyva T" -> "nyva ternopil")."""
    res = {}
    norm_ch = {c: _normal(c).split() for c in chaves}
    for n in nomes:
        c = esd(n)
        if c in chaves:
            res[n] = c
            continue
        p = _normal(n).split()
        if not p:
            continue
        cand = [c for c, w in norm_ch.items() if len(w) >= len(p) and all(w[i].startswith(p[i][:max(1, min(len(p[i]), 5))])
                                                                           for i in range(len(p)))]
        if len(cand) == 1:
            res[n] = cand[0]
    return res


def chave(m: str, v: str, gm: int, gv: int, mando: bool = True) -> tuple | frozenset:
    """O jogo pelo mandante, o visitante e o placar; sem o mando (mando=False), pelo par e os gols de cada clube: a data
    não depende do mando (em 1998/99 a RSSSF e o transfermarkt dão mandos diferentes ao Dynamo 2-1 Shakhtar de
    29/11/1998)."""
    return (m, v, gm, gv) if mando else frozenset(((m, gm), (v, gv)))


def datas_das_fontes(t: str, jogos: list[dict], esd, texto_rs: str | None, ano_inicio: int, ano_civil: bool = False,
                     tm_nomes: dict | None = None, apelidos_rs: dict | None = None) -> tuple[list, dict]:
    """A data do transfermarkt e a da RSSSF (data própria) de cada jogo de `jogos` (dicts com m, v, gm, gv; o jogo
    anulado passa o placar de campo). Casamento: o mesmo mandante, visitante e placar; sem ele, o mesmo par com os mesmos
    gols de cada clube (o mando trocado numa das fontes). Só vale o jogo único (no pacote e na fonte) pela chave usada.
    Devolve ([(data_tm, data_rsssf)] na ordem de `jogos`, resumo)."""
    ap = apelidos_rs or {}
    chaves_t = {c for j in jogos for c in (j["m"], j["v"])}
    validos = [j for j in jogos if j["gm"] is not None]
    conta = {md: Counter(chave(j["m"], j["v"], j["gm"], j["gv"], md) for j in validos) for md in (True, False)}
    idx_rs = {True: defaultdict(list), False: defaultdict(list)}
    sem_rs: list = []
    if texto_rs:
        sec = secao_primeira(texto_rs, lambda n: esd(n) in chaves_t or ap.get(_normal(n)) in chaves_t)
        rs = jogos_rsssf(sec, ano_inicio, ano_civil)
        nomes = sorted({x[k] for x in rs for k in ("m", "v")})
        mapa = {n: ap[_normal(n)] for n in nomes if ap.get(_normal(n)) in chaves_t}
        mapa.update(resolver_nomes([n for n in nomes if n not in mapa], chaves_t, esd))
        sem_rs = [n for n in nomes if n not in mapa]
        for x in rs:
            a, b = mapa.get(x["m"]), mapa.get(x["v"])
            if a and b and a != b:
                for md in (True, False):
                    idx_rs[md][chave(a, b, x["gm"], x["gv"], md)].append(x["data"])
    cal = calendario_tm(t)
    nm = nomes_tm(cal, validos) if cal else {}
    nm.update(tm_nomes or {})
    idx_tm = {True: defaultdict(list), False: defaultdict(list)}
    for x in cal:
        a, b = nm.get(x["m"]), nm.get(x["v"])
        if a and b and a != b:
            for md in (True, False):
                idx_tm[md][chave(a, b, x["gm"], x["gv"], md)].append(x["data"])

    def achar(idx, j):
        for md in (True, False):
            k = chave(j["m"], j["v"], j["gm"], j["gv"], md)
            if len(idx[md].get(k, [])) == 1 and conta[md][k] == 1:
                return idx[md][k][0]
            if idx[md].get(k):   # (achou com o mando, mas não é único: não tenta sem o mando)
                return None
        return None
    res = [(achar(idx_tm, j), achar(idx_rs, j)) if j["gm"] is not None else (None, None) for j in jogos]
    resumo = {"tm": len(cal), "tm_casados": sum(1 for a, _ in res if a), "rsssf_com_data": sum(1 for _, b in res if b),
              "rsssf_sem_nome": sem_rs, "tm_sem_nome": sorted({x[k] for x in cal for k in ("m", "v")} - set(nm))}
    return res, resumo
