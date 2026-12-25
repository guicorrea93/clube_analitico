"""Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com
o "80 pen" de Honduras e as grafias da Nicarágua: "81’", "77}", "7 pen", "(1st half", "; half-time 0-1").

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


def publico(texto: str) -> int | None:
    m = re.search(r"(?:tickets|att(?:endance)?\.?|público|espectadores)\s*:?\s*~?([\d.,]{3,})", texto, re.I)
    return int(re.sub(r"\D", "", m.group(1))) if m else None


def eh_autores(texto: str) -> bool:
    # notas da página numa linha própria ("[NB: home/away not sure]", "[date?]", "[dates unknown]"; RC5-070): não são os autores
    return (not re.match(r"^\s*\[?\s*(ref\.?\b|referee\b|árbitro\b|NB:|dates?\s*(\?|unknown))", texto, re.I)
            and not re.search(r"tickets|attendance|qualified|best losers|replay|withdrew|played later", texto, re.I))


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


def _lado(lado: str, contagem: bool = False) -> list[dict] | None:
    """contagem: o número depois do nome é a quantidade de gols, não o minuto (Barbados 2001: "Kirk Cox 4, Troy Callender" =
    4 gols do Kirk Cox e 1 do Troy Callender; BRB1-013)."""
    gols: list[dict] = []
    ultimo: dict | None = None
    for item in _partes(lado):
        item = item.strip(" .;")
        # Barbados (BRB1-013): o autor não conhecido ("?", "? 10", "? 5og", "one scorer not known") é gol sem autor; o placar
        # no lugar do minuto, sozinho depois de outro gol ("Dwayne Standford 50, 3-1", "Jamal Chandler 3-0, 4-0"), é outro
        # gol do mesmo jogador, sem minuto
        if re.fullmatch(r"\d{1,2}-\d{1,2}", item) and ultimo:
            gols.append({**ultimo, "minuto": None, "acrescimo": None})
            continue
        item = re.sub(r"^(\?)\s+\d{1,2}-\d{1,2}$", r"?", item)   # "? 0-6": o placar no lugar do minuto
        if re.fullmatch(r"(\?|one scorer (not )?(known|unknown))(\s+\d{1,3}(\+\d{1,2})?)?\s*(pen|og)?", item, re.I):
            mm = re.search(r"\s(\d{1,3})(?:\+(\d{1,2}))?\s*(pen|og)?$", item)
            gols.append({"jogador": "", "minuto": int(mm.group(1)) if mm else None, "acrescimo": None,
                         "tipo": "contra" if item.endswith("og") else "penalti" if item.endswith("pen") else "normal"})
            ultimo = None
            continue
        if contagem and (mc := re.fullmatch(r"(.*[A-Za-zÀ-ÿ].*?)\s+(\d)", item)):
            nome = re.sub(r"\s+", " ", mc.group(1)).strip()
            gols += [{"jogador": nome, "minuto": None, "acrescimo": None, "tipo": "normal"} for _ in range(int(mc.group(2)))]
            ultimo = {"jogador": nome, "tipo": "normal"}
            continue
        # RC5-070 (a limpeza do PAN1-006): placar parcial no lugar do minuto ("Garvin Grant 1-1": o gol fica sem minuto); minuto
        # aproximado ("Ricardo Charles ~60"); acréscimo sem número ("Kevin Lamey 90+", "Collie Hercules 90+pen": fica 90);
        # dúvida no nome ("Fabian Taylor ?", "Fabian Dawkins (Newton Sterling?) 67": fica o primeiro); "Andre Allen 31s"
        item = re.sub(r"\s\d{1,2}-\d{1,2}$", "", item)
        # Nicarágua: apóstrofo curvo ("81’"), chave no lugar do parêntese ("77}"), "7 pen", "(1st half"
        item = item.replace("’", "'").replace("}", "").strip()
        item = re.sub(r"\s*\((1st|2nd|first|second) half\)?$", "", item)
        item = re.sub(r"\s\d{1,2}-\d{1,2}$", "", item)   # Porto Rico: placar parcial antes do "(2nd half)" ("Rizzo 1-1 (2nd half)")
        # Cuba: apóstrofo ou crase antes do minuto ("Oliver Matos '64", "Hensi Muñoz `53"), "tba" depois ("Linares '90 tba"),
        # "p" de pênalti ("Carrazana 31p") e o minuto colado no nome ("Osmany Montero75")
        item = re.sub(r"\s+tba$", "", item)
        item = re.sub(r"\s['`´](\d)", r" \1", item)
        item = re.sub(r"(\d)p$", r"\1pen", item)
        item = re.sub(r"([a-zà-ÿ])(\d{1,3})$", r"\1 \2", item)
        item = re.sub(r"(\d{1,3}) pen$", r"\1pen", item)
        item = re.sub(r"\s~(\d{1,3})$", r" \1", item)
        item = re.sub(r"^~(?=\d)", "", item)   # República Dominicana: minuto aproximado sozinho ("Ambriorix 66pen, ~85pen")
        item = re.sub(r"(\d)\+(?=(pen|og)?$)", r"\1", item)
        item = re.sub(r"\s*\([^()]*\?\)", "", item)
        item = re.sub(r"\s+\?$", "", item)
        item = re.sub(r"(\d)s$", r"\1", item)
        # páginas uruguaias: pênalti e gol contra grudados no minuto ("Cabrera 77pen", "Álvez 31og", "Carboni 14pen, 73pen")
        suf = None
        if (ms := re.fullmatch(r"(\d{1,3}(?:\+\d{1,2})?)(pen|og)", item)) and ultimo:
            g = dict(ultimo)
            g["minuto"], g["acrescimo"] = _minuto(ms.group(1))
            g["tipo"] = "penalti" if ms.group(2) == "pen" else "contra"
            gols.append(g)
            continue
        if ms := re.search(r"\s(\d{1,3}(?:\+\d{1,2})?)(pen|og)$", item):
            item, suf = f"{item[:ms.start()]} {ms.group(1)}", ms.group(2)
        if re.fullmatch(r"\d{1,3}(\+\d{1,2})?['m]?", item) and ultimo:   # "Pizzuti 35, 56": outro gol do mesmo jogador
            g = dict(ultimo)
            g["minuto"], g["acrescimo"] = _minuto(item)
            gols.append(g)
            continue
        minuto = acr = None
        m = re.match(r"^(\d{1,3})(?:\+(\d{1,2}))?['m]\s*(.+)$", item)   # "11' Calderón"
        if m:
            minuto, acr, item = int(m.group(1)), int(m.group(2)) if m.group(2) else None, m.group(3)
        m = re.search(r"\s(\d{1,3})(?:\+(\d{1,2}))?['m]?$", item)       # "Tolosa 78"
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
        if not nome and tipo == "contra":   # "own goal 49", "og 23": gol contra sem o nome de quem fez (BRB1-013)
            gols.append({"jogador": "", "minuto": minuto, "acrescimo": acr, "tipo": "contra"})
            ultimo = None
            continue
        if not nome or not re.search(r"[A-Za-zÀ-ÿ]{2}", nome) or len(nome) > 40:
            return None
        for k in range(qtd):
            g = {"jogador": nome, "minuto": minuto if qtd == 1 else None, "acrescimo": acr if qtd == 1 else None,
                 "tipo": tipo if tipo == "contra" else ("penalti" if k < pens else "normal")}
            gols.append(g)
        ultimo = {"jogador": nome, "tipo": "contra" if tipo == "contra" else "normal"}
    return gols


def _minuto(s: str) -> tuple[int | None, int | None]:
    m = re.match(r"(\d{1,3})(?:\+(\d{1,2}))?", s)
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


def separar(texto: str, gm: int | None, gv: int | None) -> tuple[list[dict], list[dict]] | None:
    if gm is None or gv is None or not texto or not eh_autores(texto):
        return None
    t = texto.strip()
    # Nicarágua: "; half-time 0-1" e a lista dos pênaltis ("penalties: ...") depois dos autores
    t = re.sub(r"\s*;?\s*half-?time\s+\d{1,2}-\d{1,2}\s*$", "", t)
    t = re.sub(r"\s*\]?\s*\[?\s*penalties:.*$", "", t)
    if re.search(r"\]\s*\[", t):
        casa, fora = re.split(r"\]\s*\[", t, maxsplit=1)
    elif ";" in t:
        casa, fora = t.split(";", 1)
    elif t.count(":") == 1 and re.search(r"[A-Za-zÀ-ÿ]:\s", t):   # dois-pontos no lugar do ";" ("Mario Harte: Gregory Goodridge, ..."; BRB1-013)
        casa, fora = t.split(":", 1)
    elif re.search(r"\s[-–]\s", t):
        casa, fora = re.split(r"\s[-–]\s", t, maxsplit=1)
    elif gv == 0:
        casa, fora = t, ""
    elif gm == 0:
        casa, fora = "", t
    else:
        return None
    for contagem in (False, True):   # o número depois do nome é o minuto; se a soma não bate, a quantidade de gols (2001)
        a = _lado(casa.strip(" []"), contagem) if casa.strip(" []-") else []
        b = _lado(fora.strip(" []"), contagem) if fora.strip(" []-") else []
        if a is not None and b is not None and len(a) == gm and len(b) == gv:
            return a, b
    return None
