"""Autores dos gols como a RSSSF escreve -> lista de gols por lado.

Formatos vistos nas páginas argentinas e uruguaias:
- "Denda, Quadri; L.Monti, Torres"                 (mandante; visitante)
- "Carignano, Graf - Villa (2), J. González"       (mandante - visitante)
- "11' J.L. Calderón - 7' R. Rojas (o.g.)"         (minuto antes do nome)
- "Pizzuti 35, 56, Tolosa 78"                      (minutos depois do nome)
- "Cano]     [Silva"                                (duas colunas, uma por lado)
- "Sava (2, 1 pen)", "Drago o/g", "Lagorio (pen)"  (quantidade, pênalti, gol contra)
O gol contra aparece do lado de quem ganhou o gol. Linha de árbitro e público ("Ref. X; tickets 6,900") não é autor.

Uso: separar(texto, gols_mandante, gols_visitante) -> ([gol], [gol]) ou None quando a soma não bate.
"""
from __future__ import annotations

import re

_CONTRA = re.compile(r"\(?\b(o\.?\s?g\.?|o/g|own goal|og|e\.?c\.?|autogol|en contra)\b\)?", re.I)
_PEN = re.compile(r"\(?\b(pen\.?|p\.?|pk|penalty|penal)\)?$", re.I)


# o mesmo jogador com outra grafia na página -> a grafia da lista de artilheiros (CIV1-015: o artilheiro de 2008)
MESMO_JOGADOR = {"Gohi Bi Cyriac": "Gohi Bi Zoro Cyriac", "Gogi Bi Zoro Cyriac": "Gohi Bi Zoro Cyriac"}


def publico(texto: str) -> int | None:
    m = re.search(r"(?:tickets|att(?:endance)?\.?|público|espectadores)\s*:?\s*~?([\d.,]{3,})", texto, re.I)
    return int(re.sub(r"\D", "", m.group(1))) if m else None


def eh_autores(texto: str) -> bool:
    return not re.match(r"^\s*(ref\.?|referee|árbitro)\b", texto, re.I) and not re.search(r"tickets|attendance", texto, re.I)


def _partes(lado: str) -> list[str]:
    """Separa por vírgula fora dos parênteses."""
    saida, nivel, atual = [], 0, ""
    for ch in lado:
        if ch == "(":
            nivel += 1
        elif ch == ")":
            nivel = max(0, nivel - 1)
        if ch == "," and nivel == 0:
            saida.append(atual)
            atual = ""
        else:
            atual += ch
    saida.append(atual)
    return [s.strip() for s in saida if s.strip()]


def _lado(lado: str) -> list[dict] | None:
    gols: list[dict] = []
    ultimo: dict | None = None
    for item in _partes(lado):
        item = item.strip(" .;")
        item = re.sub(r"\((\d)\s*/\s*(\d)\s*pen\.?\)", r"(\1, \2 pen)", item)   # "Aruna (2/1 pen.)": 2 gols, 1 de pênalti (CIV1-015)
        item = re.sub(r"\]\s*[A-Za-z][^\[\]\d]*$", "", item).strip()   # "57] result stood": a nota depois do "]" (RC5-080)
        if not item or re.fullmatch(r"later|\?+|date\s*\?|(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?|fev|abr|mai|ago|set|out|dez)\.?\s*\d{1,2}\s*\??(\s+or\s+.*)?", item, re.I):
            continue   # item que é só nota ("later", "date?", "Jun 30?", "Oct 4 or Nov ?"): sai, o resto vale
        item = re.sub(r"(\d)\s*(?:o\.g\.?|owngoal|own goal)$", r"\1og", item, flags=re.I)   # "71o.g", "82owngoal"
        item = re.sub(r"(\d)\s*epn$", r"\1pen", item)                    # "37epn"
        item = re.sub(r"~\s*(?=\d)", "", item)                            # "~45"
        item = re.sub(r"\s(\d+)\s*seconds?!?$", " 1", item, flags=re.I)  # "35 seconds!": 1º minuto
        item = re.sub(r"}$", "", item).strip()                             # "35}"
        item = re.sub(r"^(\d{1,3})\s*\(\d\s*pen\)$", r"\1 pen", item)   # "Biscotte 24, 37, 41 (2 pen)": gol de pênalti
        # páginas uruguaias: pênalti e gol contra grudados no minuto ("Cabrera 77pen", "Álvez 31og", "Carboni 14pen, 73pen")
        suf = None
        if (ms := re.fullmatch(r"(\d{1,3}(?:\+\d?)?)\s*(pen|og)\.?", item, re.I)) and ultimo:   # ("67 pen", "51Pen")
            g = dict(ultimo)
            g["minuto"], g["acrescimo"] = _minuto(ms.group(1))
            g["tipo"] = "penalti" if ms.group(2).lower() == "pen" else "contra"
            gols.append(g)
            continue
        if ms := re.search(r"\s(\d{1,3}(?:\+\d)?)(pen|og)$", item):
            item, suf = f"{item[:ms.start()]} {ms.group(1)}", ms.group(2)
        if re.fullmatch(r"\d{1,3}(\+\d?)?['m]?", item) and ultimo:   # "Pizzuti 35, 56": outro gol do mesmo jogador
            g = dict(ultimo)
            g["minuto"], g["acrescimo"] = _minuto(item)
            gols.append(g)
            continue
        minuto = acr = None
        m = re.match(r"^(\d{1,3})(?:\+(\d))?['m]\s*(.+)$", item)   # "11' Calderón"
        if m:
            minuto, acr, item = int(m.group(1)), int(m.group(2)) if m.group(2) else None, m.group(3)
        m = re.search(r"\s(\d{1,3})(?:\+(\d))?['m]?$", item)       # "Tolosa 78"
        if m and minuto is None:
            minuto, acr, item = int(m.group(1)), int(m.group(2)) if m.group(2) else None, item[:m.start()]
        tipo = "contra" if suf == "og" else "normal"
        if suf == "pen":
            item += " (pen)"
        if _CONTRA.search(item):
            tipo = "contra"
            item = _CONTRA.sub("", item)
        qtd, pens = 1, 0
        m = re.search(r"\((\d)(?:\s*,\s*(\d)?\s*(?:pen|p|pk)\.?)?\)", item)
        if m:
            qtd, pens = int(m.group(1)), int(m.group(2) or (1 if "pen" in m.group(0) and not m.group(2) else 0))
            item = item[:m.start()] + item[m.end():]
        if re.search(r"\((pen|p|pk|penalty)\.?\)", item, re.I):
            pens = qtd if qtd == 1 else max(pens, 1)
            item = re.sub(r"\((pen|p|pk|penalty)\.?\)", "", item, flags=re.I)
        nome = re.sub(r"\s+", " ", item).strip(" .-()")
        limpo = _limpa_jogador(nome)
        if limpo is None:
            return None
        nome, m2, a2, p2 = limpo
        nome = MESMO_JOGADOR.get(nome, nome)
        if m2 is not None and minuto is None:
            minuto, acr = m2, a2
        if p2 and pens == 0:
            pens = qtd
        if not nome or not re.search(r"[A-Za-zÀ-ÿ]{2}", nome) or len(nome) > 40:
            return None
        for k in range(qtd):
            g = {"jogador": nome, "minuto": minuto if qtd == 1 else None, "acrescimo": acr if qtd == 1 else None,
                 "tipo": tipo if tipo == "contra" else ("penalti" if k < pens else "normal")}
            gols.append(g)
        ultimo = {"jogador": nome, "tipo": "contra" if tipo == "contra" else "normal"}
    return gols


def _limpa_jogador(nome: str) -> tuple[str, int | None, int | None, bool] | None:
    """Nome do jogador sem o que a página cola nele: minuto e pênalti com espaço ("Regan Noble 90+1 pen", "Ricardo Katza
    43 pen"), placar parcial ("Prince Antwi 2-1"), data de cabeçalho ("May 18] Emmanuel Clottey"), aspas de apelido.
    (nome, minuto, acréscimo, pênalti); None quando não é nome (nota, "later", "?", "NB", "red card", só números): o jogo
    fica sem autores em vez de ganhar um autor falso."""
    nome = nome.replace("\xa0", " ").strip()
    # aspa do apelido fica quando tem par ('Mohamed Abdel Rahman "Henkesh"', '"Patou" Kabangu Mulota'); a sem par nas
    # pontas é sobra da página; nome todo entre aspas ('"Wael Gomaa"') perde as duas (RC5-079)
    if nome.count('"') % 2 or (nome.count('"') == 2 and nome.startswith('"') and nome.endswith('"')):
        nome = nome.strip('"')
    if nome.count("“") != nome.count("”"):
        nome = nome.strip("“”")
    nome = nome.rstrip(" .]}").strip()
    nome = re.sub(r"(?<=[A-Za-zÀ-ÿ.])(?=\d)", " ", nome)   # "Djabelkheir34", "Dob M.40"
    nome = re.sub(r"\s*\((?:\d(?:st|nd|rd|th) half|[^)]*\?)\)?", "", nome)   # "(2nd half)", "(Bobatu?)": nota do nome
    nome = re.sub(r"\s*\?$", "", nome)   # "Bena ?": a dúvida da página (depois do "(Bobatu?)")
    pen = False
    if (mp := re.search(r"\s*\((\d) ?pen\)$|\s+\(?(pen|p)\)?\.?$", nome, re.I)):   # "41 (2 pen)", "Love pen"
        pen, nome = True, nome[:mp.start()].strip()
    nome = re.sub(r"\(\s*(?=\d+'?\s*$)", " ", nome)   # "(81", "(77'" sem o fecha-parêntese
    if "]" in nome:
        # "May 18] Emmanuel Clottey": data de cabeçalho antes do nome (só com nome de mês: "Ouichaoui 63] result stood" não
        # é data); "Ouichaoui 63] result stood": nota depois do autor, sai (RC5-080)
        antes, depois = nome.rsplit("]", 1)
        nome = depois.strip() if re.fullmatch(r"\s*\[?(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?|fev|abr|mai|ago|set|out|dez)\.?\s*\d{1,2}\s*", antes, re.I) else antes.strip()
    if re.search(r"\b(later|NB|N\.B|red card|yellow|sent off|ineligible|invasion|abandon|awarded|missed)\b|[;?\[\]:]", nome,
                 re.I):
        return None
    nome = re.sub(r"\s+\d{1,2}-\d{1,2}$", "", nome)
    minuto = acr = None
    m = re.search(r"\s+(\d{1,3})(?:\+(\d{1,2})?)?\s*(?:'|’|min\b|m\b)?\s*(pen|pe|pk|p)?\.?$", nome, re.I)
    if m:
        minuto, acr, pen = int(m.group(1)), int(m.group(2)) if m.group(2) else None, pen or bool(m.group(3))
        nome = nome[:m.start()].strip()
    if not re.search(r"[A-Za-zÀ-ÿ]{2}", nome) or re.search(r"\d", nome):
        return None
    return nome, minuto, acr, pen


def _minuto(s: str) -> tuple[int | None, int | None]:
    m = re.match(r"(\d{1,3})(?:\+(\d))?", s)
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


def separar(texto: str, gm: int | None, gv: int | None) -> tuple[list[dict], list[dict]] | None:
    if gm is None or gv is None or not texto or not eh_autores(texto):
        return None
    t = _corta_nota(texto)
    if re.search(r"\]\s*\[", t):
        casa, fora = re.split(r"\]\s*\[", t, maxsplit=1)
    elif ";" in t:
        casa, fora = t.split(";", 1)
    elif re.search(r"\s[-–]\s", t):
        casa, fora = re.split(r"\s[-–]\s", t, maxsplit=1)
    elif gv == 0:
        casa, fora = t, ""
    elif gm == 0:
        casa, fora = "", t
    else:
        return None
    # lado só com autor desconhecido ("? (1st half)"): fica sem autor, o outro lado vale (RC5-080)
    sem_autor = lambda x: bool(re.fullmatch(r"\s*\?+\s*(?:\([^)]*\))?\s*", x))
    a = [] if sem_autor(casa) else _lado(casa.strip(" []")) if casa.strip(" []-") else []
    b = [] if sem_autor(fora) else _lado(fora.strip(" []")) if fora.strip(" []-") else []
    if a is None or b is None or (len(a) != gm and not sem_autor(casa)) or (len(b) != gv and not sem_autor(fora)):
        return None
    return a, b

def sem_nota(texto: str) -> str:
    """Texto dos autores sem a nota que a página cola depois do "]" ("Djelloul Ouhala 25, Nabil Hemani 45, 57]  result
    stood"): o gols_texto guardado quando os autores não fecham com o placar (RC5-080)."""
    return _corta_nota(texto)


def _corta_nota(texto: str) -> str:
    """Texto dos autores sem a nota que a página cola: o que vem depois do último "]" (sem data antes: "57] result stood",
    "38]   in 38' due to crowd trouble"), "due to ...", "result stood", "penalties: ...", o cartão vermelho ("; red card:
    ...", "; Calvin Motloung (JC) red card 88", "red cards: ..."), "; NB: ...", "; KACM's stoppage", "date?",
    "inferred results ..."; texto que é só nota ("date?", "later, inferred", "NB: ...") vira vazio. RC5-080."""
    t = texto.strip()
    i = t.rfind("]")
    if i >= 0 and "[" not in t[i:]:
        antes = re.split(r"[,;\[]", t[:i])[-1]
        if not re.fullmatch(r"\s*(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?|fev|abr|mai|ago|set|out|dez)\.?\s*\d{1,2}\s*", antes, re.I):
            t = t[:i]
    t = re.sub(r"[,;]?\s*\b(?:due to|result stood|revoked|abandoned|awarded)\b.*$", "", t, flags=re.I)
    t = re.sub(r"[,;]?\s*\batt(?:endance)?\.?\s*:?\s*~?[\d.,]{3,}\s*$", "", t, flags=re.I)   # "; att: 50,000" (público, CIV1-015)
    t = re.sub(r"\s+penalties\s*:.*$", "", t, flags=re.I)
    t = re.sub(r"(?:;\s*|\s+)(?:red cards?\s*:.*|[^;,\d]*\(\w{1,4}\)\s*red cards?\b.*)$", "", t, flags=re.I)
    t = re.sub(r";\s*(?:NB\b|N\.B\.|[^;]*\bstoppage\b).*$", "", t, flags=re.I)
    t = re.sub(r"(?:^|\s+)(?:date\s*\?\s*(?:\([^)]*\))?|inferred results?\b.*|later)$", "", t, flags=re.I)
    if re.match(r"\s*(?:NB\b|N\.B\.|red cards?\b)", t, re.I) or \
            re.fullmatch(r"[\s;,?]*(?:(?:later|date|unknown|inferred)\b[\s;,?]*)+", t, re.I):
        return ""   # só nota
    return t.strip()
