"""Intervalo de datas nas rodadas da RSSSF (D-228, D-245 e D-246, regras comuns do Guilherme de 25 e 26/12/2026).

A página da temporada às vezes dá só os dias da rodada, não o de cada jogo: "Round 3 [Aug 13-15]", "[Nov 20,21]" solto
na margem, "[Apr 30, May 1]". As regras (os textos são os do módulo comum coleta/comum-europa/intervalos.py):
- D-228: sem outra fonte, o jogo sob intervalo fica SEM DATA, com "data entre 20 e 21/11 (a página dá só o intervalo)";
- D-245 (26/12/2026): quando uma fonte independente (o ogol) dá o dia do jogo dentro do intervalo, fica esse dia, com
  "data entre 20 e 21/11 (a página dá só o intervalo; dia do ogol)". Substitui a PE-58 de 25/12 (o ogol que põe a rodada
  num dia só deixava os jogos sem data): pela D-245 o dia do ogol volta, com a nota;
- o dia da fonte FORA do intervalo: quando a fonte põe a rodada toda nesse dia, o jogo fica sem data, com "data entre ...
  (a página dá só o intervalo); o ogol dá 06/11/1998, fora dele" (comum.decidir); quando ela dá dias diferentes, o dia
  fica (como antes, sem decisão que o tire), com "...; o ogol dá 01/10/1999, fora dele, e fica";
- D-246 (26/12/2026): o dia marcado "?" na página ("Round 18 [May 14?]", "[Sep 20?]") vale para o jogo sem data de outra
  fonte, com "data incerta (a página: 14/05?)"; se o dia põe um clube com 2 jogos no mesmo dia, o jogo fica sem data.

A mesma cópia está em coleta/svn-1, bih-1, kvx-1 e alb-1 (as ligas da coleta Europa com intervalo nas rodadas da
RSSSF). Uso: blocos(texto, ano0, ini, fim) lê os blocos de intervalo (e de dia incerto) do trecho da liga; aplicar(jogos,
blocos, nomes, fonte) casa os jogos do bloco com os do pacote (a mesma rodada e o mesmo par; o placar desempata) e aplica
as regras.
"""
from __future__ import annotations

import importlib.util
import re
from collections import Counter
from datetime import date
from pathlib import Path

_ESPEC = importlib.util.spec_from_file_location(
    "intervalos_comum", Path(__file__).resolve().parent.parent / "comum-europa" / "intervalos.py")
comum = importlib.util.module_from_spec(_ESPEC)
_ESPEC.loader.exec_module(comum)

MESES = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}
_M = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?"
# "[Nov 20,21]", "[Oct 2-4]", "[Mar 25,26,28]", "[Sep 30, Oct 1]", "[Oct 30-Nov 1]" (o "and" de duas datas é de ida e
# volta da copa, e fica de fora: a liga não o usa)
INTERVALO = re.compile(rf"\[\s*({_M})\s*(\d{{1,2}})((?:\s*[-,]\s*(?:{_M}\s*)?\d{{1,2}})+)\s*\]")
DATA_1 = re.compile(rf"^\[\s*({_M})\s*(\d{{1,2}})\s*\]$")
# linha de jogo na margem: "Velenje      2-0 Dravograd", "Besa  2–0 Getoari", "Olimpik  - Travnik  1-1" e as sem placar
JOGO = re.compile(r"^(\S.*?)\s+(?:(\d+)\s*[-–:]\s*(\d+)|n/p|awd|abd)\s+(\S.*?)\s*(?:\[(.*?)\]?)?\s*$")
JOGO_TRACO = re.compile(r"^(\S.*?)\s+-\s+(\S.*?)\s+(\d+)\s*[-:]\s*(\d+)\b\s*(?:\[(.*?)\]?)?\s*$")


def _mes(s: str) -> int | None:
    return MESES.get(s[:3].lower())


def _dia(ano0: int, mes: int, dia: int) -> str | None:
    try:
        return date(ano0 + (1 if mes < 7 else 0), mes, dia).isoformat()
    except ValueError:
        return None


def intervalo_de(s: str, ano0: int) -> tuple[str, str] | None:
    """(Sem uso desde 26/12/2026: os cabeçalhos são lidos por comum.ler.) (1º dia, último dia) do intervalo entre colchetes em `s`; o ano é o da temporada de julho em diante e o seguinte
    antes de julho. None se não houver intervalo ou se um dia não existir."""
    m = INTERVALO.search(s)
    if not m:
        return None
    m1 = m2 = _mes(m.group(1))
    dias = re.findall(rf"(?:({_M})\s*)?(\d{{1,2}})", m.group(3))
    for palavra, _ in dias:
        if palavra:
            m2 = _mes(palavra)
    d1, d2 = _dia(ano0, m1, int(m.group(2))), _dia(ano0, m2, int(dias[-1][1]))
    return (d1, d2) if d1 and d2 and d1 < d2 else None


def _iv(iv) -> dict:
    """O intervalo no formato do módulo comum (o par (1º dia, último dia) desta cópia, ou o dicionário de comum.ler)."""
    if isinstance(iv, dict):
        return iv
    return {"tipo": "intervalo", "ini": iv[0], "fim": iv[1], "dias": [iv[0], iv[1]], "incerto": False, "texto": ""}


def dias_intervalo(iv) -> str:
    """"20 e 21/11"; se atravessa o mês, "30/11 e 01/12" (comum.dias_intervalo)."""
    iv = _iv(iv)
    return comum.dias_intervalo(iv["ini"], iv["fim"])


def texto_intervalo(iv) -> str:
    """D-228: "data entre 20 e 21/11 (a página dá só o intervalo)" (comum.nota_d228)."""
    return comum.nota_d228(_iv(iv))


def _cabecalho(txt: str, ano0: int) -> dict | None:
    """O colchete de data do cabeçalho pelo leitor comum: o intervalo, as alternativas ("[Mar 9 or 16]") ou o dia
    incerto ("[May 14?]"); None para o dia certo e o que não é só data ("[Apr 29,30 - ppd to May 3?]")."""
    iv = comum.ler(txt, ano0)
    if iv is None or (iv["tipo"] == "dia" and not iv["incerto"]):
        return None
    return iv


def _limpo(s: str) -> str:
    return re.split(r"\s{2,}|\t", s.strip())[0].strip(" -")


def blocos(texto: str, ano0: int, ini: str | None = None, fim: str | None = None) -> list[dict]:
    """Os blocos de intervalo do trecho da liga (da linha que casa `ini`, ou do começo, até a que casa `fim`): [{"rodada",
    "iv", "cabecalho", "jogos": [{"a", "b", "gm", "gv", "data"}]}]. O cabeçalho começa na margem: "Round 3 [Aug 13-15]" ou
    "[Nov 20,21]" sozinho (a linha recuada entre colchetes é a dos autores dos gols). O bloco acaba no próximo cabeçalho
    de rodada ou de data. "data" é o dia próprio que a linha do jogo traz ("[Aug 7]" no fim), quando traz."""
    res, rodada, bloco, dentro = [], None, None, ini is None
    for l in texto.split("\n"):
        st = l.strip()
        if not st:
            continue
        if not dentro:
            dentro = bool(re.search(ini, l))
            continue
        if fim and re.search(fim, l):
            break
        if l[:1].isspace():
            continue   # (autores dos gols e continuação de nota)
        m = re.match(r"(?i)^round\s+(\d+|\?)\s*(.*)$", st)
        if m:   # ("Round ?": a rodada que a página não numera)
            rodada = int(m.group(1)) if m.group(1).isdigit() else None
            iv = _cabecalho(m.group(2), ano0) if m.group(2).startswith("[") else None
            bloco = {"rodada": rodada, "iv": iv, "cabecalho": st, "jogos": []} if iv else None
            if bloco:
                res.append(bloco)
            continue
        if re.match(rf"^\[\s*{_M}\s*\d", st):   # (também "[Nov 3?]", o dia incerto: bloco da D-246)
            iv = _cabecalho(st, ano0) if re.fullmatch(r"\[[^\[\]]*\]", st) else None
            bloco = {"rodada": rodada, "iv": iv, "cabecalho": st, "jogos": []} if iv else None
            if bloco:
                res.append(bloco)
            continue
        if bloco is None:
            continue
        if re.search(r"\d+\s+\d+\s+\d+\s+\d+\s+\d+\s*[-:]\s*\d+", st) or re.match(r"^-?\d+\.", st):
            bloco = None   # (linha de tabela: acabou a rodada)
            continue
        m = JOGO_TRACO.match(st)
        if m:
            a, b, gm, gv, nota = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        else:
            m = JOGO.match(st)
            if not m:
                if not re.search(r"\d", st) and len(st) <= 70 and not re.match(r"^[-=_ ]+$", st):
                    bloco = None   # (título de seção)
                continue
            a, gm, gv, b, nota = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        d = None
        md = DATA_1.match(f"[{(nota or '').split(',')[0].strip()}]") if nota else None
        if md:
            d = _dia(ano0, _mes(md.group(1)), int(md.group(2)))
        bloco["jogos"].append({"a": _limpo(a), "b": _limpo(b), "gm": int(gm) if gm else None,
                               "gv": int(gv) if gv else None, "data": d})
    return [b for b in res if b["jogos"]]


def _junta(obs: str | None, txt: str) -> str:
    return "; ".join(x for x in (obs, txt) if x)


def aplicar(jogos: list[dict], bls: list[dict], nomes, fonte: str = "ogol", chave_obs: str = "obs") -> tuple[Counter, list]:
    """Casa os jogos de cada bloco com os do pacote (`jogos`: dicts com "m", "v", "gm", "gv", "rodada", "data", "hora" e a
    observação em `chave_obs`) e aplica a D-228, a D-245 e a D-246. `nomes(nome_da_rssf)` devolve o conjunto de chaves de
    clube possíveis. Devolve (contagem, jogos da RSSSF sem par). Só perde a data o jogo cuja fonte põe a rodada toda num dia
    FORA do intervalo (não é o dia do jogo: comum.decidir); ele guarda a de antes em "_data_ord" (para a ordem). O da D-246
    ganha o dia incerto da página."""
    n, sem_par, usados = Counter(), [], set()
    for bl in bls:
        lst = []
        for g in bl["jogos"]:
            if g["data"]:
                n["com o dia na própria linha"] += 1
                continue
            A, B = nomes(g["a"]), nomes(g["b"])

            def cand(m_, v_, placar):
                c_ = [j for j in jogos if id(j) not in usados and (bl["rodada"] is None or j.get("rodada") == bl["rodada"])
                      and j["m"] in m_ and j["v"] in v_]
                if g["gm"] is None:   # (o jogo sem placar na página, "abd" ou "n/p", só casa com o sem placar no pacote)
                    return [j for j in c_ if j["gm"] is None or j.get("especial")]
                if len(c_) > 1:
                    c_ = [j for j in c_ if (j["gm"], j["gv"]) == placar] or c_
                return c_
            c = cand(A, B, (g["gm"], g["gv"]))
            if not c and g["gm"] is not None:   # (o mando ao contrário na página, com o mesmo placar visto de cada clube)
                c = [j for j in cand(B, A, (g["gv"], g["gm"])) if (j["gm"], j["gv"]) == (g["gv"], g["gm"])]
            if len(c) != 1 and g["gm"] is None:
                n["sem placar na página, sem par no pacote (abandonado e jogado de novo)"] += 1
                continue
            if len(c) != 1:
                sem_par.append(f"rodada {bl['rodada']} {bl['cabecalho']}: {g['a']} x {g['b']} ({len(c)} candidatos)")
                continue
            usados.add(id(c[0]))
            lst.append(c[0])
        iv = _iv(bl["iv"])
        com_data = [j for j in lst if j.get("data")]
        rodada_toda = len(com_data) > 1 and len({j["data"] for j in com_data}) == 1
        for j in lst:
            if iv["tipo"] == "dia":   # D-246: o dia incerto da página, só no jogo que nenhuma fonte data
                n["sob dia incerto"] += 1
                if j.get("data"):
                    n["dia incerto, com a data de outra fonte"] += 1
                    continue
                dia, nota = iv["ini"], comum.nota_d246(iv["ini"])
                outro = sorted({c for x in jogos if x is not j and x.get("data") == dia
                                for c in (x["m"], x["v"]) if c in (j["m"], j["v"])})
                if outro:
                    j[chave_obs] = _junta(j.get(chave_obs), f"{nota}; fica sem data: o {outro[0]} tem outro jogo nesse dia")
                    n["dia incerto, sem data (clube com 2 jogos no dia)"] += 1
                    continue
                j["data"], j["_dia_incerto"] = dia, True   # (a ordem e o id ficam os do jogo sem data)
                j[chave_obs] = _junta(j.get(chave_obs), nota)
                n["D-246"] += 1
                continue
            n["sob intervalo"] += 1
            if not j.get("data"):
                j[chave_obs] = _junta(j.get(chave_obs), comum.nota_d228(iv))
                n["sem data"] += 1
                continue
            data, nota = comum.decidir(iv, j["data"], fonte)
            if data:   # D-245: o dia da fonte dentro do intervalo
                j[chave_obs] = _junta(j.get(chave_obs), nota)
                n["data exata de outra fonte"] += 1
                n["D-245"] += 1
            elif rodada_toda:   # fora do intervalo e a rodada num dia só: não é o dia do jogo (comum.decidir), sem data
                j[chave_obs] = _junta(j.get(chave_obs), nota)
                j["_data_ord"], j["data"], j["hora"] = j["data"], None, None
                n["sem data"] += 1
                n["sem data (a rodada num dia só, fora do intervalo)"] += 1
            else:   # fora do intervalo, com dias diferentes na rodada: fica a data da fonte (como até 25/12), com a nota
                d = date.fromisoformat(j["data"])
                j[chave_obs] = _junta(j.get(chave_obs), f"{comum.nota_d228(iv)}; o {fonte} dá {d:%d/%m/%Y}, fora dele, "
                                                        f"e fica")
                n["data exata de outra fonte"] += 1
                n["fora do intervalo"] += 1
    return n, sem_par
