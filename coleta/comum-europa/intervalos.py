"""Datas da RSSSF entre colchetes: o dia, o intervalo, as alternativas e o dia incerto, com as notas das regras D-228, D-245
e D-246 (versão comum da Europa, 26/12/2026).

Hoje há cópias com textos diferentes em svn, bih, kvx e alb (intervalos.py), and, smr (rsssf_smr), srb, swe, hun, cro, cze
(rsssf_cze.texto_intervalo), wal, nir e fro: "data entre 9 e 10/06" e "data entre 09 e 10/08", com e sem a parte "(a página
dá só o intervalo)". O texto padrão é o daqui (o da maioria e o da decisão):

  D-228 (intervalo sem outra fonte):     sem data, "data entre 20 e 21/11 (a página dá só o intervalo)"
  D-245 (o dia de uma fonte independente dentro do intervalo: ogol, Soccerway, transfermarkt, ESPN):
                                         fica o dia, "data entre 20 e 21/11 (a página dá só o intervalo; dia do ogol)"
  D-246 (dia marcado "?" na página):     fica o dia, "data incerta (a página: 28/10?)"
Formas do intervalo na nota: no mesmo mês "20 e 21/11" (o dia sem zero à esquerda); atravessando o mês "30/11 e 01/12";
atravessando o ano "31/12/1995 e 01/01/1996". Com "?" no intervalo, a nota diz: "(a página dá só o intervalo, com "?")".
Com duas datas soltas ("[Mar 9 or 16]"): sem data, "data 9 ou 16/03 (a página dá as duas)" (é a D-228 para datas que não
são seguidas); com o dia de uma fonte numa delas, fica esse dia (D-245), "data 9 ou 16/03 (a página dá as duas; dia do ogol)".

Formatos lidos (o mês em inglês, abreviado ou não; o dia antes ou depois do mês):
  "[Oct 2-4]", "[Nov 20,21]", "[Mar 25,26,28]", "[Jul 31, Aug 1]", "[Sep 30, Oct 1]", "[Nov 29-Dec 1]", "[Mar 31-Apr 3?]",
  "[Nov 5/6]", "[Mar 9 or 16]", "[Oct 28?]", "[Oct 28]", "[13 Jul]", "[13-14 Jul]", "[30 Nov-1 Dec]".
O ano sai da temporada: de julho em diante, o ano de início; antes de julho, o seguinte (ano_civil=True: o próprio ano).

Uso:
  iv = ler("Round 9 [Oct 2-4]", 1999)            -> {"tipo": "intervalo", "ini": "1999-10-02", "fim": "1999-10-04", ...}
  data, nota = decidir(iv, dia_fonte="1999-10-03", fonte="ogol")   -> ("1999-10-03", "data entre 2 e 4/10 (...; dia do ogol)")
  data, nota = decidir(iv)                        -> (None, "data entre 2 e 4/10 (a página dá só o intervalo)")
  decidir(iv, dia_fonte=..., rodada_num_dia=True) -> (None, D-228 + "; o ogol põe ... o dia da rodada") quando a fonte
      põe todos os jogos do intervalo num dia só (é o dia da rodada, não o do jogo: RC5-129, CZE1-002).
"""
from __future__ import annotations

import re
from datetime import date

MESES = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}
_M = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|"
      r"Nov(?:ember)?|Dec(?:ember)?)\.?(?![a-z])")
_D = r"(?:[12]?\d|3[01])(?!\d)"
# só a data no colchete ("[Oct 2-4]", "[Jul 31, Aug 1]", "[13 Jul]"); "and" é ida e volta da copa e fica de fora, como o
# ano ("[Sep 14, 1919]") e o texto ("[Maracchi 19, Di Massimo 28]": autores dos gols)
_EXPR_MD = re.compile(rf"(?i)^{_M}\s*{_D}(?:\s*(?:[-–,/]|or)\s*(?:{_M}\s*)?{_D})*$")
_EXPR_DM = re.compile(rf"(?i)^{_D}(?:\s*[-–,/]\s*{_D})*\s+{_M}(?:\s*[-–,]\s*{_D}(?:\s*[-–,/]\s*{_D})*\s+{_M})*$")
_COLCHETE = re.compile(r"\[([^\[\]]{2,40})\]")


def _mes(s: str) -> int | None:
    return MESES.get((s or "")[:3].lower())


def _dia(ano_inicio: int, mes: int, dia: int, ano_civil: bool) -> str | None:
    ano = ano_inicio if ano_civil or mes >= 7 else ano_inicio + 1
    try:
        return date(ano, mes, dia).isoformat()
    except ValueError:
        return None


def _partes(s: str) -> list[tuple[int | None, int]] | None:
    """"Oct 2-4" -> [(10, 2), (None, 4)] (mês, dia) com os separadores lidos à parte; aceita o dia antes do mês."""
    s = s.strip().rstrip("?").strip()
    if _EXPR_DM.match(s):
        # "13 Jul", "13-14 Jul", "30 Nov-1 Dec": troca para "Jul 13", "Jul 13-14", "Nov 30-Dec 1"
        blocos = re.findall(rf"(?i)((?:\d{{1,2}}\s*[-–,/]\s*)*\d{{1,2}})\s+({_M})", s)
        s = "-".join(f"{m} {d}" for d, m in blocos)
    if not _EXPR_MD.match(s):
        return None
    res, mes = [], None
    for m in re.finditer(rf"(?i)({_M})?\s*(\d{{1,2}})", s):
        if m.group(1):
            mes = _mes(m.group(1))
            if mes is None:
                return None
        res.append((mes, int(m.group(2))))
    return res or None


def ler(texto: str, ano_inicio: int, ano_civil: bool = False) -> dict | None:
    """O 1º colchete de data em `texto` ("Round 3 [Aug 13-15]", "[Nov 20,21]", "[Oct 28?]"). Devolve None (sem data
    legível) ou {"tipo": "dia" | "intervalo" | "alternativas", "ini", "fim" (ISO), "dias": [ISO, ...] (os dias escritos;
    no intervalo com traço, só as pontas), "incerto": bool ("?" no colchete), "texto": o colchete}."""
    for m in _COLCHETE.finditer(texto or ""):
        bruto = m.group(1).strip()
        incerto = "?" in bruto
        corpo = bruto.replace("?", "").strip()
        alt = re.split(r"(?i)\s+or\s+", corpo)
        if len(alt) == 2:   # "[Mar 9 or 16]", "[Mar 30 or Apr 6]"
            p1 = _partes(alt[0])
            p2 = _partes(alt[1] if re.match(rf"(?i)^{_M}", alt[1]) or not p1 else f"{_mes_nome(p1[0][0])} {alt[1]}")
            if not p1 or not p2:
                continue
            d = [_dia(ano_inicio, p1[0][0], p1[0][1], ano_civil), _dia(ano_inicio, p2[0][0], p2[0][1], ano_civil)]
            if None in d:
                continue
            return {"tipo": "alternativas", "ini": min(d), "fim": max(d), "dias": sorted(d), "incerto": incerto,
                    "texto": m.group(0)}
        p = _partes(corpo)
        if not p:
            continue
        mes = p[0][0]
        dias = []
        for mm, dd in p:
            mes = mm or mes
            dias.append(_dia(ano_inicio, mes, dd, ano_civil))
        if None in dias:
            continue
        if len(dias) == 1:
            return {"tipo": "dia", "ini": dias[0], "fim": dias[0], "dias": dias, "incerto": incerto, "texto": m.group(0)}
        ini, fim = dias[0], dias[-1]
        if ini >= fim:
            continue
        return {"tipo": "intervalo", "ini": ini, "fim": fim, "dias": dias, "incerto": incerto, "texto": m.group(0)}
    return None


def _mes_nome(mes: int) -> str:
    return "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[mes - 1]


def dias_intervalo(ini: str, fim: str) -> str:
    """"20 e 21/11"; atravessando o mês, "30/11 e 01/12"; atravessando o ano, "31/12/1995 e 01/01/1996"."""
    a, b = date.fromisoformat(ini), date.fromisoformat(fim)
    if a.year != b.year:
        return f"{a:%d/%m/%Y} e {b:%d/%m/%Y}"
    if a.month != b.month:
        return f"{a:%d/%m} e {b:%d/%m}"
    return f"{a.day} e {b.day}/{b.month:02d}"


def _dias_alternativas(dias: list[str]) -> str:
    a, b = date.fromisoformat(dias[0]), date.fromisoformat(dias[-1])
    if a.year != b.year:
        return f"{a:%d/%m/%Y} ou {b:%d/%m/%Y}"
    if a.month != b.month:
        return f"{a:%d/%m} ou {b:%d/%m}"
    return f"{a.day} ou {b.day}/{b.month:02d}"


def nota_d228(iv: dict) -> str:
    """Intervalo sem outra fonte: "data entre 20 e 21/11 (a página dá só o intervalo)"."""
    if iv["tipo"] == "alternativas":
        return f"data {_dias_alternativas(iv['dias'])} (a página dá as duas)"
    extra = ', com "?"' if iv.get("incerto") else ""
    return f"data entre {dias_intervalo(iv['ini'], iv['fim'])} (a página dá só o intervalo{extra})"


def nota_d245(iv: dict, fonte: str) -> str:
    """O dia de uma fonte independente dentro do intervalo: "data entre 20 e 21/11 (a página dá só o intervalo; dia do
    ogol)"."""
    if iv["tipo"] == "alternativas":
        return f"data {_dias_alternativas(iv['dias'])} (a página dá as duas; dia do {fonte})"
    extra = ', com "?"' if iv.get("incerto") else ""
    return f"data entre {dias_intervalo(iv['ini'], iv['fim'])} (a página dá só o intervalo{extra}; dia do {fonte})"


def nota_d246(dia: str) -> str:
    """Dia marcado "?" na página: "data incerta (a página: 28/10?)"."""
    d = date.fromisoformat(dia)
    return f"data incerta (a página: {d:%d/%m}?)"


def decidir(iv: dict | None, dia_fonte: str | None = None, fonte: str = "ogol", rodada_num_dia: bool = False,
            n_rodada: int | None = None) -> tuple[str | None, str | None]:
    """(data que fica, nota) pelas regras D-228, D-245 e D-246.

    iv: o resultado de ler(); dia_fonte: o dia que uma fonte independente dá ao jogo (ogol, Soccerway, transfermarkt,
    ESPN); rodada_num_dia: a fonte põe todos os jogos do intervalo num dia só (n_rodada jogos): esse é o dia da rodada,
    não o do jogo, e não vale como prova (RC5-129).
    - dia certo: (o dia, None) — se a fonte der outro dia, quem decide é o importador (data por 2 fontes, datas.py);
    - dia incerto (D-246): (o dia, "data incerta (a página: 28/10?)");
    - intervalo ou alternativas com o dia da fonte dentro (D-245): (o dia da fonte, nota D-245);
    - com o dia da fonte fora do intervalo: (None, nota D-228 + "; o <fonte> dá DD/MM/AAAA, fora dele");
    - sem fonte (D-228): (None, nota D-228)."""
    if iv is None:
        return dia_fonte, None
    if iv["tipo"] == "dia":
        return iv["ini"], (nota_d246(iv["ini"]) if iv["incerto"] else None)
    base = nota_d228(iv)
    if not dia_fonte:
        return None, base
    d = date.fromisoformat(dia_fonte)
    if rodada_num_dia:
        n = f"os {n_rodada} jogos" if n_rodada else "os jogos"
        return None, f"{base}; o {fonte} põe {n} do intervalo em {d:%d/%m/%Y}, o dia da rodada"
    dentro = dia_fonte in iv["dias"] if iv["tipo"] == "alternativas" else iv["ini"] <= dia_fonte <= iv["fim"]
    if dentro:
        return dia_fonte, nota_d245(iv, fonte)
    return None, f"{base}; o {fonte} dá {d:%d/%m/%Y}, fora dele"
