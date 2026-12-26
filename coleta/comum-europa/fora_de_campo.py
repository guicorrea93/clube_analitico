"""Resultado decidido fora de campo (W.O., vitória dada, derrota para os dois, jogo anulado) pela nota ou pela célula.

Revisão de 26/12/2026 (ARM1-006, AZE1-006, GEO1, KAZ1, BUL1, ALB1, ISR1, KVX1; UKR1-006): a nota da matriz da Wikipédia
("Match awarded.", "Walkover.", "Match rated as walkover due to the withdrawal of X", "[[Walkover|3–0]]") ficava só na
observação, sem a marca "awd" (aze-1 148, arm-1 26, geo-1 21, bul-1 18, alb-1 7, kaz-1 4, isr-1 3, kvx-1 2). As regras dos
importadores (FORA_DE_CAMPO de cada um) não pegavam todas as formas, e alguns caminhos do jogo nem passavam por elas.

Uso: em TODO jogo que leva uma nota (da matriz da Wikipédia, da RSSSF, do ogol) chame ler(nota); com a célula da matriz,
celula(texto) primeiro. O importador:
- tipo "awd": resultado_especial = "awd", os gols = o placar oficial (placar_oficial, ou a célula "3–0", ou o 3-0/0-3 que as
  tabelas contam), e o placar de campo, quando a nota o dá, vai para a observação: "W.O.: vitória dada ao X (nota da
  matriz da Wikipédia); em campo 3-2";
- tipo "derrota_dois": a derrota para os dois (pacote.py: `_derrota_dois` = True; gols vazios, o placar de campo na
  observação);
- tipo "anulado": "n/p" (o jogo não conta; sem gols), como o D-59 manda;
- tipo "interrompido": a nota só diz que o jogo parou ("abandoned at ... with X leading"): NÃO é W.O. por si; o
  importador decide pelas tabelas (se elas contam o placar de campo, fica o jogo normal com a nota);
- None: a nota não fala de resultado fora de campo (adiamento, troca de mando, punição de pontos).
A decisão final continua com as tabelas publicadas: se a tabela não fecha com o W.O., o importador explica (EXPLICACOES).

Decisões de tribunal e jogo extra (orientação no COMECE-AQUI e no guia de 26/12): o resultado mudado pelo tribunal
(CAS, comissão disciplinar) vai num dicionário TRIBUNAL do importador, com a data da decisão e a fonte, e fica "awd" com o
placar oficial (ou "derrota para os dois", UKR1-004); o jogo extra de desempate (título, rebaixamento: UKR1-003, AZE1-007)
entra como partida numa fase própria "Desempate" (fases.csv tipo mata_mata, jogo_unico), fora da classificação.
"""
from __future__ import annotations

import re

_P = r"(\d+)\s*[–:\-]\s*(\d+)"
# vitória dada fora de campo (W.O., "awarded", "rated", "technical", "+:-")
WO = re.compile(
    r"(?i)(match(?:es)? (?:was |were )?awarded|awarded (?:a |an |the )?(?:\d+\s*[–:\-]\s*\d+|walk ?-?over|w/o|win|victory|"
    r"scoreless|goalless|to\b|as a)|walk ?-?over|\bw/o\b|\[\[walkover|\{\{walkover|rated (?:as|with)|"
    r"(?:settled|scored|ended|evaluated|counted|registered|approved|resulted|turned) (?:\w+ ){0,3}(?:with|by|as|in|into) "
    r"(?:a |an |the )?(?:goalless|scoreless|\d+\s*[–:\-]\s*\d+|walkover|technical|victory|win)|goalless (?:win|victory)|"
    r"scoreless (?:win|victory|draw)|technical (?:defeat|win|result|loss|victor)|technical wins|forfeit|"
    r"(?:points?|result)s? (?:\w+ ){0,6}(?:were |was |have been |has been )?(?:awarded|credited|given) to|"
    r"did not (?:appear|show|travel|arrive)|failed to (?:appear|show|turn up)|went off the field|left the (?:field|pitch)|"
    r"lost all (?:its|their) matches|lost (?:its|their) matches|was determined to be the winner|"
    r"(?:were|was) (?:each )?rated (?:with )?(?:a )?\d+\s*[–:\-]\s*\d+|(?:converted|changed) (?:in)?to (?:a |an )?(?:\d+|technical)|"
    r"was scored \d+\s*[–:\-]\s*\d+|later changed|regulation win|by default|given (?:a |an )?(?:\d+\s*[–:\-]\s*\d+ )?"
    r"(?:win|victory)|did not enter the match|"
    r"техническ\w* (?:поражени|побед)|присужд|засчита\w* (?:техническ\w* )?(?:поражени|побед)|неявк|не явил|"
    r"технічн\w* (?:поразк|перемог)|зарахован\w* (?:технічн\w* )?(?:поразк|перемог))")
# derrota para os dois
DOIS = re.compile(r"(?i)(lost by both|against both|both teams (?:were )?(?:awarded|given|credited) (?:a |an )?(?:\d+\s*[–:\-]\s*\d+ )?"
                  r"(?:loss|defeat)|both (?:teams|sides) lost|derrota para os dois|обеим командам|обом командам|"
                  r"для обеих|для обох)")
# anulado (não conta)
ANULADO = re.compile(r"(?i)(annul|declared (?:null|void|invalid)|result (?:\(\d+\s*[–:\-]\s*\d+\) )?(?:was )?declared invalid|"
                     r"no points (?:were |was )?awarded|awarded no points|not counted|expunged|аннулир|анулюв)")
# a decisão foi desfeita (kaz 2008: "awarded 0-3 ... revoked"): fica o placar de campo
REVOGADO = re.compile(r"(?i)\b(revoked|overturned|reversed|cancel(?:l)?ed the (?:decision|award)|отмен|скасов)")
# só interrompido, sem decisão na nota
INTERROMPIDO = re.compile(r"(?i)(abandon|interrupt|suspended|stopped in the|прерван|перерван)")
# não é resultado fora de campo (adiamento, troca de data ou de mando)
NAO_E = re.compile(r"(?i)(originally scheduled|was postponed|rescheduled|moved to|played (?:at|in) [A-Z]|"
                   r"deducted|points? deduction)")

CAMPO = [re.compile(x, re.I) for x in (
    rf"originally (?:finished |ended |won )?(?:\w+ ){{0,3}}?{_P}",
    rf"original(?:ly)? (?:result|score)(?: was)?:?\s*{_P}",
    rf"\((?:on the (?:field|pitch) )?{_P}\)",
    rf"(?:on the (?:field|pitch)|in the field|em campo) {_P}",
    rf"abandoned (?:at|in|after) (?:the )?(?:\d+\w* minute )?(?:by the result |with (?:a |the score )?|at )?{_P}",
    rf"with (?:a |the )?score (?:of )?{_P}",
    rf"(?:leading|draw) {_P}",
    rf"в поле {_P}", rf"на полі {_P}", rf"на поле {_P}")]
OFICIAL = [re.compile(x, re.I) for x in (
    r"\[\[walkover\|(\d+)\s*[–:\-]\s*(\d+)\]\]", r"\{\{walkover\|(\d+)\s*[–:\-]\s*(\d+)",
    rf"awarded (?:a |an |the )?{_P}", rf"{_P} (?:w/o|walkover|win|victory|loss|defeat|forfeit|technical)",
    rf"(?:scored|rated|counted|registered|changed to|turned into a|with a) {_P}",
    rf"(?:with|by) (?:a )?(?:score of )?{_P}")]


def _placar(rxs, s: str):
    for rx in rxs:
        m = rx.search(s)
        if m:
            g = [x for x in m.groups() if x is not None]
            return int(g[0]), int(g[1])
    return None


def ler(nota: str | None) -> dict | None:
    """Lê a nota de um jogo e diz se o resultado saiu fora de campo.

    Devolve None (a nota não é de resultado fora de campo) ou {"tipo": "awd" | "derrota_dois" | "anulado" |
    "interrompido", "placar_oficial": (gm, gv) | None, "placar_campo": (gm, gv) | None, "texto": nota}. O placar oficial
    só sai quando a nota o escreve ("awarded 3–0", "[[Walkover|3–0]]", "a 0–3 w/o win"); sem ele, use a célula da
    matriz ou o 3-0 que as tabelas contam. "Goalless win" (a vitória sem gols das ligas antigas da Hungria e da Irlanda) é
    "awd" com placar oficial None: o importador grava como as tabelas (0-0 com a vitória, como o hun-1 já faz)."""
    s = (nota or "").strip()
    if not s:
        return None
    if REVOGADO.search(s):
        return None
    campo = _placar(CAMPO, s)
    if DOIS.search(s):
        return {"tipo": "derrota_dois", "placar_oficial": None, "placar_campo": campo, "texto": s}
    if WO.search(s) or re.fullmatch(r"(?i)walk ?-?over\.?|w\.?o\.?|awarded\.?|match awarded\.?", s):
        of = _placar(OFICIAL, s)
        if of and campo == of:
            campo = None
        return {"tipo": "awd", "placar_oficial": of, "placar_campo": campo, "texto": s}
    if ANULADO.search(s):
        return {"tipo": "anulado", "placar_oficial": None, "placar_campo": campo, "texto": s}
    if NAO_E.search(s):
        return None
    if INTERROMPIDO.search(s):
        return {"tipo": "interrompido", "placar_oficial": None, "placar_campo": campo, "texto": s}
    return None


def celula(texto: str | None) -> dict | None:
    """A célula da matriz de resultados (Wikipédia en ou ru) quando ela mesma marca o W.O.: "[[Walkover|3–0]]",
    "{{Walkover|0–3}}", "+:–" / "–:+" (vitória do mandante / do visitante, sem gols), "–:–" ou "-:-" (derrota para os dois),
    "w/o", "3–0 (w/o)". Devolve {"tipo": "awd" | "derrota_dois", "placar_oficial": (gm, gv) | None, "vence": "m" | "v" |
    None} ou None (célula de jogo normal ou vazia)."""
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>|\{\{(?:efn|refn|note|sfn)[^{}]*\}\}", "", texto or "", flags=re.S).strip()
    m = re.search(r"(?i)\[\[walk ?over\|(\d+)\s*[–:\-]\s*(\d+)\]\]|\{\{walk ?over\|(\d+)\s*[–:\-]\s*(\d+)", s)
    if m:
        g = [int(x) for x in m.groups() if x is not None]
        return {"tipo": "awd", "placar_oficial": (g[0], g[1]), "vence": "m" if g[0] > g[1] else "v" if g[1] > g[0] else None}
    if re.fullmatch(r"\+\s*[:/]\s*[–\-−]", s):
        return {"tipo": "awd", "placar_oficial": None, "vence": "m"}
    if re.fullmatch(r"[–\-−]\s*[:/]\s*\+", s):
        return {"tipo": "awd", "placar_oficial": None, "vence": "v"}
    if re.fullmatch(r"[–\-−]\s*[:/]\s*[–\-−]", s):
        return {"tipo": "derrota_dois", "placar_oficial": None, "vence": None}
    m = re.search(rf"(?i){_P}\s*\(?\s*(?:w/o|wo|awd|walkover|t\.?)\s*\)?$", s)
    if m:
        g = (int(m.group(1)), int(m.group(2)))
        return {"tipo": "awd", "placar_oficial": g, "vence": "m" if g[0] > g[1] else "v" if g[1] > g[0] else None}
    if re.fullmatch(r"(?i)w/o|wo|walkover", s):
        return {"tipo": "awd", "placar_oficial": None, "vence": None}
    return None


def observacao(r: dict, fonte: str = "nota da matriz da Wikipédia", vencedor: str | None = None) -> str:
    """O texto padrão da observação do jogo decidido fora de campo (o importador junta com a tradução da nota):
    "W.O.: vitória dada ao Neftçi (nota da matriz da Wikipédia); em campo 0-3"; "derrota para os dois (...)"; "jogo
    anulado (...)"."""
    campo = f"; em campo {r['placar_campo'][0]}-{r['placar_campo'][1]}" if r.get("placar_campo") else ""
    if r["tipo"] == "awd":
        return f"W.O.: vitória dada{f' ao {vencedor}' if vencedor else ''} ({fonte}){campo}"
    if r["tipo"] == "derrota_dois":
        return f"derrota para os dois ({fonte}){campo}"
    if r["tipo"] == "anulado":
        return f"jogo anulado ({fonte}){campo}"
    return f"jogo interrompido ({fonte}){campo}"
