"""Jogos de cada edição da Chatham Cup, das fontes juntas.

1923-1964 (parte 1): os jogos vêm da Wikipédia em inglês (wikipedia_cc.jogos), um por {{football box}}. A fase sai da
nota do jogo ("North Island Final", "Canterbury Final", "1949 Chatham Cup Final") e, sem nota, do título da seção
("Quarter-finals", "Fourth round", "Auckland Qualifiers"):
- "Final" (da copa) -> Final; "North/South Island Final", "Island finals" -> Semifinal; "North/South Island semi-final",
  "Zone finals", "Quarter-finals", "Last eight" -> Quartas de final; "Last 16" -> Oitavas de final; "Last 32" -> Fase de
  32; "First round" a "Fifth round" -> 1ª a 5ª fase;
- as eliminatórias das federações regionais ("Auckland Qualifiers", "Wellington Final", "Results" sem nota) -> Fase
  regional (o grupo é a federação, quando a página diz).
O Ultimate NZ Soccer (finais e finais das ilhas) e a RSSSF (lista de finais) conferem a final e as semifinais
(conferir.py).

Uso como biblioteca: ler(edicao) -> [J]; uso direto: python coleta/nzl-copa/ler.py ano
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import wikipedia_cc  # noqa: E402
from clubes_copa import clube  # noqa: E402

REGIONAL = "Fase regional"
FASES = [REGIONAL, "Fase preliminar", "1ª fase", "2ª fase", "3ª fase", "4ª fase", "5ª fase", "6ª fase", "Fase de 32",
         "Oitavas de final", "Quartas de final", "Semifinal", "Final"]
ORDINAIS = {"first": "1ª fase", "second": "2ª fase", "third": "3ª fase", "fourth": "4ª fase", "fifth": "5ª fase"}


@dataclass
class J:
    ano: int
    fonte: str
    ref: str                      # "wikipedia:1923:linha" (o lugar na fonte)
    fase: str
    grupo: str
    mandante: str
    visitante: str
    gm: int | None
    gv: int | None
    data: str | None = None
    especial: str = ""           # wo_m, wo_v, abd
    prorrogacao: bool = False
    pen_m: int | None = None
    pen_v: int | None = None
    estadio: str | None = None
    cidade: str | None = None
    publico: int | None = None
    arbitro: str | None = None
    gols_m: list = field(default_factory=list)
    gols_v: list = field(default_factory=list)
    nota: str = ""
    nome_m: str = ""
    nome_v: str = ""
    alvo_m: str | None = None
    alvo_v: str | None = None
    correcao: str = ""


def fase(secao: str, nota: str) -> tuple[str, str]:
    """(fase, grupo) pela nota do jogo e, sem nota que diga, pelo título da seção."""
    n = re.sub(r"\s+", " ", nota or "").strip()
    s = re.sub(r"\s+", " ", secao or "").strip()
    if re.search(r"(north|south) island semi[- ]?finals?", n, re.I):
        return "Quartas de final", ""
    if re.search(r"(north|south) island final", n, re.I):
        return "Semifinal", ""
    # "Final quarter of match played under floodlights" (1929) não é a final (revisão de 23/12, NZLC-007)
    if re.search(r"^(\d{4} )?(chatham cup )?final( replay)?\b(?! quarter)|chatham cup final", n, re.I):
        return "Final", ""
    if re.search(r"\b(final|qualifier)s?\b(?! quarter)", n, re.I):   # "Canterbury Final", "Wairarapa/Manawatu Final", "Otago Final Replay"
        return REGIONAL, re.sub(r"\s*\b(final|qualifiers?)\b.*$", "", n, flags=re.I).strip()
    if re.fullmatch(r"(\d{4} )?final", s, re.I):
        return "Final", ""
    if re.search(r"island semi|^(north|south) island semi", s, re.I):
        return "Quartas de final", ""
    if re.search(r"semi|island finals?", s, re.I):
        return "Semifinal", ""
    if re.search(r"quarter|last eight|zone finals", s, re.I):
        return "Quartas de final", ""
    if re.search(r"last 16", s, re.I):
        return "Oitavas de final", ""
    if re.search(r"last 32", s, re.I):
        return "Fase de 32", ""
    if (m := re.match(r"(first|second|third|fourth|fifth) round", s, re.I)):
        return ORDINAIS[m.group(1).lower()], ""
    if (m := re.match(r"(.*?)\s*(qualifiers?|final)\s*$", s, re.I)):
        return REGIONAL, m.group(1).strip()
    return REGIONAL, ""


def _especial(j: dict) -> str:
    t = f"{j['texto']} {j['nota']}"
    if re.search(r"abandon", t, re.I):
        return "abd"
    if j["wo"] or re.search(r"by default|defaulted|walkover", t, re.I):
        m = re.search(r"(.+?)\s+(?:won|win) by default", j["nota"], re.I)
        venc = m.group(1).strip() if m else ""
        if venc and (venc.lower() in j["visitante"].lower() or j["visitante"].lower().startswith(venc.lower()) or
                     venc.lower() in (j["alvo_v"] or "").lower()):
            return "wo_v"
        if venc and (venc.lower() in j["mandante"].lower() or j["mandante"].lower().startswith(venc.lower()) or
                     venc.lower() in (j["alvo_m"] or "").lower()):
            return "wo_m"
        return "wo?"
    return ""


def ler_wikipedia(ano: int) -> list[J]:
    out = []
    for j in wikipedia_cc.jogos(ano):
        if not j["mandante"] or not j["visitante"]:
            continue   # caixa vazia (1962)
        # a fase pelo rótulo do jogo ("event"); sem ele, pela nota do placar ("Western won by default North Island Final")
        f, g = fase(j["secao"], j["evento"] or j["nota"])
        esp = _especial(j)
        if j["gm"] is None and not esp:
            continue   # sem placar ("? – ?", "Postponed"): fica de fora, em "não deu para coletar"
        # a nota perde o que já está na fase ou no resultado: "X won by default", "Replay" e o rótulo da fase no fim
        # ("Canterbury Final", "North Island Final", "1927 Final", "Otago Final Replay")
        partes = []
        for txt in (j["nota_placar"], j["evento"]) if (j["nota_placar"] or j["evento"]) else (j["nota"],):
            txt = re.sub(r"\b[\w.]+ (win|won) by default\b|\bwon by default\b", "", txt, flags=re.I)
            txt = re.sub(r"(?:^|\s)(?:[A-Z][\w'.-]*(?:[ /&-]+[A-Z(][\w'.()-]*)*\s+)?(?:Final|Qualifiers?|Semi[- ]?Finals?|"
                         r"semi final|final)(?:\s+Replay)?\s*$|^\s*Replay\s*$|^\s*replayed\s*$", "", txt.strip()).strip(" *;,.")
            txt = re.sub(r"^\d{4}$|^(north|south) island final \(replay\)$|^canterbury semi-final$", "", txt, flags=re.I)
            if txt:
                partes.append(txt)
        nota = "; ".join(partes)
        g = re.sub(r"\s+semi-?(final)?$", "", g, flags=re.I).strip()   # "Canterbury Semi", "Canterbury semi-"
        x = J(ano, "wikipedia", f"wikipedia:{ano}:{j['linha']}", f, g, j["mandante"], j["visitante"], j["gm"], j["gv"],
              j["data"], esp, j["aet"], j["pen_m"], j["pen_v"], j["estadio"], j["cidade"], j["publico"], j["arbitro"],
              j["gols_m"], j["gols_v"], nota, j["mandante"], j["visitante"], j["alvo_m"], j["alvo_v"])
        out.append(x)
    return out


def nomes(js: list[J], ano: int) -> set[str]:
    """Troca os nomes da fonte pelos de exibição; devolve os que não resolveram."""
    falta = set()
    for j in js:
        for campo, alvo in (("mandante", j.alvo_m), ("visitante", j.alvo_v)):
            n = clube(getattr(j, campo), ano, alvo)
            if n is None:
                falta.add(getattr(j, campo))
            else:
                setattr(j, campo, n)
    return falta


def ler(ano: int) -> tuple[list[J], set[str]]:
    from explicacoes import CORRIGE, EXTRAS
    if ano >= 1965:   # partes 2 e 3: as três fontes juntas (ler_moderno.py)
        import ler_moderno
        js, falta = ler_moderno.juntar(ano)
    else:
        js = ler_wikipedia(ano)
        falta = nomes(js, ano)
    out = []
    for j in js:
        c = CORRIGE.get(j.ref, ...)
        if c is None:
            continue
        if c is not ...:
            for campo, valor in c[0].items():
                setattr(j, campo, valor)
            j.correcao = c[1]
        out.append(j)
    for x in EXTRAS.get(ano, []):   # jogos que a Wikipédia não tem, de outra fonte (com o motivo)
        j = J(ano, x["fonte"], x["ref"], x["fase"], x.get("grupo", ""), x["mandante"], x["visitante"], x["gm"], x["gv"],
              x.get("data"), x.get("especial", ""), x.get("prorrogacao", False), x.get("pen_m"), x.get("pen_v"),
              x.get("estadio"), x.get("cidade"), nota=x.get("nota", ""), nome_m=x["mandante"], nome_v=x["visitante"],
              correcao=x["motivo"], gols_m=x.get("gols_m", []), gols_v=x.get("gols_v", []))
        falta |= nomes([j], ano)
        out.append(j)
    ordem = {f: k for k, f in enumerate(FASES)}
    out.sort(key=lambda j: (ordem[j.fase], j.data or "9999", j.ref))
    return out, falta


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    for a in sys.argv[1:]:
        js, falta = ler(int(a))
        for j in js:
            print(j.fase, j.grupo, "|", j.data, j.mandante, j.gm, j.gv, j.visitante, j.especial, "aet" if j.prorrogacao else "",
                  "|", j.nota, "|", j.ref)
        if falta:
            print("SEM CLUBE:", falta)


if __name__ == "__main__":
    main()
