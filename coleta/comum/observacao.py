"""Observação dos jogos em português, a partir das notas da RSSSF (revisão SD-009 e CB-015), e pênaltis que só
estão na nota (revisão CB-008).

Uso: obs_pt(texto) -> texto limpo; penaltis_da_nota(texto, mandante, visitante) -> (pen_mandante, pen_visitante) ou None.
"""
from __future__ import annotations

import re
import unicodedata

MESES_EN = {m: i for i, m in enumerate("january february march april may june july august september october november december".split(), 1)}


def _chave(s: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()).strip()


def penaltis_da_nota(nota: str, mandante: str, visitante: str) -> tuple[int, int] | None:
    """Pênaltis escritos só na nota: "Pen 5-4" / "pen. 3-2" / "[pen 4-3]" (mandante-visitante) e "Rio Negro 4-3 on pen" /
    "5-3 pen" (placar do vencedor, quando ele é nomeado; sem nome, mandante-visitante)."""
    t = nota or ""
    m = re.search(r"(?:^|[\[\s;(])(?P<quem>[^\[\];()]*?)\s*(?P<a>\d+)\s*-\s*(?P<b>\d+)\s*on pen", t, re.I)
    if m:
        a, b, quem = int(m["a"]), int(m["b"]), _chave(m["quem"])
        if quem and (quem in _chave(visitante) or _chave(visitante)[:5] in quem):
            return min(a, b), max(a, b)
        if quem and (quem in _chave(mandante) or _chave(mandante)[:5] in quem):
            return max(a, b), min(a, b)
        return a, b
    m = re.search(r"\bpen(?:alties|\.)?\s*:?\s*(\d+)\s*-\s*(\d+)|(\d+)\s*-\s*(\d+)\s*pen\b", t, re.I)
    if m:
        a, b = (m[1], m[2]) if m[1] else (m[3], m[4])
        return int(a), int(b)
    return None


def penaltis_nomeados(nota: str, mandante: str, visitante: str) -> tuple[int, int] | None:
    """Pênaltis com os nomes dos clubes: "Pen Santos 3-1 Botafogo", "Penâltis: Gr. Novorizontino 5x4 São Paulo" (Paulista
    2018 e 2024; RC5-021) -> (mandante, visitante). Só quando os dois nomes casam com os clubes do jogo."""
    m = re.search(r"\bpen\w*\.?:?\s+(?P<a>[^\d;\]]+?)\s+(?P<ga>\d{1,2})\s*[-x]\s*(?P<gb>\d{1,2})\s+(?P<b>[^\d;\]]+)", nota or "", re.I)
    if not m:
        return None
    a, b, km, kv = _chave(m["a"]), _chave(m["b"]), _chave(mandante), _chave(visitante)
    casa = lambda x, k: bool(x) and bool(k) and (x in k or k in x or x.split()[-1] in k.split())
    if casa(a, km) and casa(b, kv):
        return int(m["ga"]), int(m["gb"])
    if casa(a, kv) and casa(b, km):
        return int(m["gb"]), int(m["ga"])
    return None


# notas da RSSSF que seguiam em inglês (achado QC-007): regex do pedaço inteiro -> português
TRADUCOES: list[tuple[str, str]] = [
    (r"2nd match in (.+)", r"2º jogo em \1"),
    (r"walkover awarded (\d+-\d+)", r"W.O. (resultado \1)"),
    (r"awarded (\d+-\d+)", r"resultado \1 dado no tribunal"),
    (r"originally (\d+-\d+), awarded (\d+-\d+)\s*\(ineligible (.+?) player (.+)\)",
     r"resultado \2 dado no tribunal (o jogo terminou \1; o \3 escalou jogador irregular, \4)"),
    (r"originally (\d+-\d+), awarded (\d+-\d+)", r"resultado \2 dado no tribunal (o jogo terminou \1)"),
    # a nota vem quebrada entre duas colunas da página: "... after River's had 2 players sent off and 3 alleging injuries"
    (r"abandoned at 73' after River's had 2", "encerrado aos 73 min: o River ficou com 2 expulsos e 3 alegando contusão"),
    (r"abandoned after 5 players\s+from (.+) were sent off", r"encerrado depois de 5 expulsões do \1"),
    (r"1st leg abandoned at (\d+)', result stood", r"jogo de ida encerrado aos \1 min; resultado mantido"),
    (r"(.+) forfeited, awarded (\d+-\d+)", r"W.O. do \1 (resultado \2)"),
    (r"abandoned at (\d+)' \((.+) with less than 7 players\), (.+) winning (\d+-\d+)",
     r"encerrado aos \1 min (\2 com menos de 7 jogadores), com o \3 vencendo por \4"),
    (r"abandoned at (\d+), (\d+-\d+) result stood", r"encerrado aos \1 min; resultado \2 mantido"),
    (r"2nd leg abd at (\d+-\d+) to (.+) in (\d+)'", r"jogo de volta encerrado aos \3 min com \1 para o \2"),
    # Paulista A2 (o mesmo tradutor)
    (r"abandoned at (\d+-\d+) due to pitch invasion, awarded (\d+-\d+)",
     r"encerrado com \1 por invasão de campo; resultado \2 dado no tribunal"),
    (r"awarded (\d+-\d+), originally (\d+-\d+)", r"resultado \1 dado no tribunal (o jogo terminou \2)"),
    # "points awarded to Rio Negro in Sep 13" e "Caiçara fielded five irregular players" (Piauiense 1961; RC5-368)
    (r"points awarded to (.+?) in (jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.? (\d{1,2})",
     lambda m: f"pontos dados ao {m[1]} em {int(m[3]):02d}/"
               f"{'jan feb mar apr may jun jul aug sep oct nov dec'.split().index(m[2].lower()[:3]) + 1:02d}"),
    (r"points awarded to (.+)", r"pontos dados ao \1"),
    # a frase inteira, antes da troca de "fielded" (o começo seguia em inglês: "o Alecrim won the points because América
    # escalou um jogador irregular", RN 1944, PB 1934, MA 1998; RC5-434)
    (r"(.+?) won the points (?:because|as|since) (.+?) fielded (?:an?|one) (?:irregular|ineligible) player",
     r"pontos dados ao \1: o \2 escalou um jogador irregular"),
    (r"replayed (?:on )?(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.? (\d{1,2})(?:st|nd|rd|th)?",
     lambda m: f"jogo refeito em {int(m[2]):02d}/"
               f"{'jan feb mar apr may jun jul aug sep oct nov dec'.split().index(m[1].lower()[:3]) + 1:02d}"),
    (r"originally (\d+-\d+),? but (.+?) fielded (?:an?|one) (?:irregular|ineligible) player",
     r"o jogo terminou \1, mas o \2 escalou um jogador irregular"),
    (r"(.+?) fielded (an?|one|two|three|four|five|six|\d+) (?:irregular|ineligible) players?",
     lambda m: f"o {m[1]} escalou {dict(a='um', an='um', one='um', two='dois', three='três', four='quatro', five='cinco', six='seis').get(m[2].lower(), m[2])} "
               f"jogador{'' if m[2].lower() in ('a', 'an', 'one', '1') else 'es'} irregular{'' if m[2].lower() in ('a', 'an', 'one', '1') else 'es'}"),
    (r"match interrupted at (\d+) minutes", r"jogo interrompido aos \1 min"),
    (r"interrupted at (\d+) minutes", r"interrompido aos \1 min"),
    # "orginally" (sic) e o "Round 3" de outra linha colado na nota (A2 1985; RC4-013)
    (r"victory awarded to (.+?), or(?:i)?ginally (\d+-\d+), (.+?) used an (?:Round \d+ )?ineligible player",
     r"vitória dada ao \1 no tribunal (o jogo terminou \2; o \3 escalou jogador irregular)"),
    (r"match suspended", "jogo suspenso"),
    (r"suspended at (\d+)'", r"suspenso aos \1 min"),
    (r"result apparently stood", "resultado aparentemente mantido"),
    # Mineiro (bra-mg-1)
    (r"W\.O\.: victory awarded to (.+)", r"W.O.: vitória do \1"),
    (r"victory awarded to (.+)", r"vitória dada ao \1"),
    (r"(.+) gave away the points", r"\1 abriu mão dos pontos"),
    (r"(.+) did not attend the match", r"\1 não compareceu"),
    (r"Match rescheduled sine-die, but not played", "jogo adiado sem data e não disputado"),
    (r"postponed from (\w+ \d+) due to rain", r"adiado de \1 por causa da chuva"),
    (r"postponed from (\w+ \d+)", r"adiado de \1"),
    (r"continuation of the match suspended in (\w+ \d+)", r"continuação do jogo suspenso em \1"),
    (r"Match interrupted due to rain and completed in (\w+ \d+)", r"jogo interrompido pela chuva e concluído em \1"),
    (r"match suspended at minute (\d+)'\. Crowd invaded the pitch and (.+) players abandoned the match",
     r"jogo suspenso aos \1 min: a torcida invadiu o campo e os jogadores do \2 abandonaram o jogo"),
    (r"1st league match ever at (.+)'s new ground", r"primeiro jogo do campeonato no novo campo do \1"),
    (r"First club's match at (.+) Stadium", r"primeiro jogo de clubes no estádio \1"),
    (r"at (.+?) [Ss]tadium", r"no estádio \1"),
    (r"played at ([A-ZÀ-Ý].*)", r"local: \1"),
    (r"at ([A-ZÀ-Ý][^\s,;]*(?:[ /][A-ZÀ-Ý][^\s,;]*)*)", r"local: \1"),
]


def limpar_gols_texto(texto: str) -> str:
    """Autores dos gols sem as notas de rodapé que a página cola no último jogo do bloco ("[c] 2nd match played in Porto
    Alegre", "(*) ALL Baré players...", "- The 6 bye clubs..."; achado QC-007): fica só o colchete dos autores."""
    t = (texto or "").strip()
    if re.match(r"^\[[a-z*]\]", t):   # só a nota, sem autores
        return ""
    # data no lugar dos autores ("[Sep 19]", "[Feb 04 and 11]"): o resto é a nota de outra coluna da página (C 2001, Copa 1998)
    # (só os meses: "[Tom 40]" é o autor do gol, Copa 2018)
    if re.match(r"^\[(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{1,2}(?: and \d{1,2})?\]", t):
        return ""
    t = t.replace("(own goal)", "(contra)")
    t = re.sub(r"\s+GRUPO [A-Z]\d+\b.*$", "", t)   # título do grupo seguinte colado no último jogo (D 2015)
    # rodapé numerado ("[3] Played in Belém-PA.", D 2011), coluna de nota colada depois de muitos espaços (C 2003) e
    # colchete com frase em inglês ("[Paraná and América-RN qualified ...]", "[Aparecidense was expelled ...]") (QC-007)
    m = (re.search(r"\s(?:\[[a-z*]\]|\[\d+\]|\(\*\)|- [A-Z])|\s{6,}", t)
         or re.search(r"\s*\[[^\]]*\b(?:qualified|were|was|result stood|expelled)\b", t))
    if m:
        t = t[:m.start()].strip()
        if t.startswith("[") and t.count("[") > t.count("]"):
            t += "]"
    return t


# colchete que é nota, não autores: "[played in Osasco]", "[match interrupted ...]", "[Santos and Guarani qualified ...]",
# "[Penal: 1-4]", "[Pen Santos 3-1 Botafogo]", "[Mar 16]" (Paulista e A2; RC5-021)
_NOTA = re.compile(r"^(?:played |match |pen\w*\b|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) \d{1,2}$)|"
                   r"\b(?:qualified|wins due|due to|abandoned|interrupted|postponed|posteponed)\b", re.I)
# outro jogo colado depois dos autores: nome, dois espaços ou mais e o placar ("Mogi Mirim           3-3  Atlético Sorocaba")
_JOGO_COLADO = re.compile(r"\)?\s+[A-ZÀ-Ý][^\[\];\d]*?\s{2,}\d+-\d+\s")   # o nome do clube não tem número; o do autor tem o minuto


def separar_notas(texto: str) -> tuple[str, str]:
    """gols_texto da RSSSF -> (autores, notas). A página cola no colchete dos autores as notas do jogo e, quando o "(own
    goal" fica sem o ")", o jogo da linha seguinte; no fim do bloco, a tabela ou a rodada seguinte. Os autores ficam (o
    "(own goal" vira "(contra)"); as notas vão para a observação; o resto sai (RC5-021)."""
    t = (texto or "").strip().replace("(own goal]", "(contra)]").replace("(own goal)", "(contra)")
    if t.startswith("[*]"):   # rodapé da página com a tabela final colada (Paulista 1940)
        return "", ""
    autores, notas, resto = [], [], t
    while resto:
        resto = resto.lstrip()
        if resto.startswith("["):
            fim = resto.find("]")
            dentro, depois = (resto[1:fim], resto[fim + 1:]) if fim > 0 else (resto[1:], "")
            if re.fullmatch(r"\d", dentro.strip()):   # chamada de rodapé "[1]": a nota vem depois, fora do colchete
                nota = re.split(r"\s+(?:Match|The)\s", depois.strip())[0]   # a tradução inglesa que vem em seguida sai
                notas.append(nota.strip())
                break
            m = _JOGO_COLADO.search(dentro) or re.search(r"\s+Round \d+\b", dentro)
            if m:   # o colchete não fechou: o jogo seguinte entrou nele
                dentro, depois = dentro[:m.start()], ""
            (notas if _NOTA.search(dentro.strip()) else autores).append(dentro.strip())
            resto = depois
        else:
            if re.search(r"\bpostep?oned\b|posteponed", resto, re.I):
                notas.append("jogo adiado")
            elif re.search(r"\brematch\b", resto, re.I):
                notas.append("jogo refeito")
            break   # texto fora de colchete depois dos autores: outro jogo, a rodada seguinte
    # o ")" no lugar do "]" (Paulista 2018: "[Baralhas (ITU) 16 1T e Rodrygo 45 2T)") sai
    autores = [a[:-1].rstrip() if a.endswith(")") and a.count(")") > a.count("(") else a for a in autores]
    autores = [re.sub(r"(\d'?) and (\d)", r"\1 e \2", a) for a in autores if a]
    notas = [n for n in notas if n and not re.fullmatch(r"[A-Z][a-z]{2} \d{1,2}", n)]   # a data solta do jogo adiado sai
    return " ".join(f"[{a}]" for a in autores), "; ".join(notas)


def _cortar(texto: str) -> list[str]:
    """A nota em pedaços: em ";", "] [", "] (" e "]", menos o ";" de dentro de um parêntese fechado ("placar desconhecido:
    vitória do CSA (a página diz só quem venceu; conta como vitória sem gols, como o W.O.)" ficava sem o ")": o último
    pedaço perdia o parêntese de sobra; RC5-380)."""
    dentro: set[int] = set()
    pilha: list[int] = []
    for i, ch in enumerate(texto):
        if ch == "(":
            pilha.append(i)
        elif ch == ")" and pilha:
            a = pilha.pop()
            dentro.update(range(a + 1, i))
    protegido = "".join("\x00" if ch == ";" and i in dentro else ch for i, ch in enumerate(texto))
    return [x.replace("\x00", ";") for x in re.split(r";|\]\s*\[|\]\s+\(|\]", protegido)]


def obs_pt(texto: str) -> str:
    """Nota crua da RSSSF -> observação em português. Os pênaltis saem (estão nos campos próprios); números soltos saem."""
    partes = []
    pedacos = _cortar(texto or "")
    tem_wo = any(x.strip(" [").startswith("W.O.") for x in pedacos)
    for p in pedacos:
        p = p.strip(" []")
        while p.startswith("(") and p.count("(") > p.count(")"):
            p = p[1:].strip()
        while p.endswith(")") and p.count(")") > p.count("("):
            p = p[:-1].strip()
        if p.startswith("(") and p.endswith(")"):
            p = p[1:-1].strip()
        if not p or re.fullmatch(r"\d+", p):
            continue
        # data solta ("Feb 3", 1999) e nota de campeonato que não é do jogo ("São Paulo lost 5 points due to...", 1996)
        if re.fullmatch(r"[A-Z][a-z]{2}\.? \d{1,2}", p) or re.search(r"\blost \d+ points\b", p, re.I):
            continue
        if re.search(r"\bpen(?:alties)?\.?\s*:?\s*\d+\s*-\s*\d+|\d+\s*-\s*\d+\s*(?:on )?pen(?:alties)?\b", p, re.I):
            continue
        if tem_wo and re.fullmatch(r"awd\s+\d+-\d+", p, re.I):   # o W.O. já explica
            continue
        p = re.sub(r"^Pro\s+(\d+-\d+)$", r"prorrogação \1", p)
        p = re.sub(r"^played in (.+)$", r"jogo em \1", p, flags=re.I)
        p = re.sub(r"^played at (.+?) stadium$", r"jogo no estádio \1", p, flags=re.I)
        p = re.sub(r"^(.+?) qualified on away goals$", r"\1 classificado pelo gol fora de casa", p, flags=re.I)
        p = re.sub(r"^awd\s+(\d+-\d+)$", r"resultado dado no tribunal (\1)", p, flags=re.I)
        m = re.match(r"^Concluded on (\w+) (\d{1,2}), (\d{4})$", p, re.I)
        if m and m[1].lower() in MESES_EN:
            p = f"concluído em {int(m[2]):02d}/{MESES_EN[m[1].lower()]:02d}/{m[3]}"
        for padrao, troca in TRADUCOES:
            if re.fullmatch(padrao, p, re.I):
                p = re.sub(padrao, troca, p, flags=re.I)
                break
        # parêntese da página dentro de outro ("(O Vasco cedeu os pontos ... (A Pacotinha, 22/10/1921, pg 2))", MA 1921):
        # a leitura perde o último ")"; fecha o que ficou aberto (RC5-380)
        p += ")" * max(0, p.count("(") - p.count(")"))
        if p not in partes:
            partes.append(p)
    return "; ".join(partes)
