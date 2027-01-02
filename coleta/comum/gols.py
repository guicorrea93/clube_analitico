"""Lê os autores dos gols que a RSSSF escreve logo abaixo de cada jogo.

Formatos: "[Rafael Costa 58',80'p, Edcarlos 81'og; Caíque Sílvio 47']" (mandante antes do ";"),
"[Valmir (2), Ivan (p); Edvaldo, Alberi (2)]" (quantidade entre parênteses, sem minuto),
"[Hélio(2) e Santos]", "[N: Nivaldo(2) e Leo]" (só um lado, com a inicial do clube). O gol contra fica
no lado de quem se beneficiou (como a RSSSF e a ESPN escrevem). Só vale a leitura cujo total de gols de
cada lado bate com o placar; o resto fica só como texto no jogo.

Copiado de serie_b/gols.py.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ITEM = re.compile(r"^(?P<nome>[^\d(]+?)\s*(?P<resto>(?:\(?\s*\d.*|\(.*)?)$")


# marcas depois do minuto: og (contra), p/pen/pk (pênalti), f (falta), c (cabeça, só informativa) — "45+3c", "14f", "21p"
MINUTO = re.compile(r"(\d{1,3})\s*'?\s*(?:\+\s*(\d{1,2})\s*'?)?\s*(og|o\.g\.|pen|pk|p|f|c)?(?![a-z\d])", re.I)


def _minutos(resto: str, nome: str) -> list[dict]:
    """Gols de um jogador a partir do que vem depois do nome: "58',80'p", "81'og", "45+1'", "43" ou "(2)"."""
    gols = []
    qtd = re.search(r"\(\s*(\d)\s*\)", resto)
    resto_sem = re.sub(r"\(\s*\d\s*\)|\([12]H\)|\(\s*(?:p|og|pen|pk|contra)\s*\)", " ", resto, flags=re.I)
    geral = resto.lower()
    contra_geral = bool(re.search(r"\(\s*(?:og|contra)\s*\)|\bcontra\b", geral))
    penal_geral = bool(re.search(r"\(\s*(?:p|pen|pk)\s*\)", geral))
    achados = [m for m in MINUTO.finditer(resto_sem) if m.group(1)]
    if achados:
        for m in achados:
            marca = (m.group(3) or "").lower()
            tipo = ("contra" if marca.startswith("o") or contra_geral else "penalti" if marca.startswith("p") or penal_geral
                    else "falta" if marca == "f" else "normal")
            gols.append({"jogador": nome, "minuto": int(m.group(1)), "acrescimo": int(m.group(2)) if m.group(2) else None, "tipo": tipo})
    else:
        for _ in range(int(qtd.group(1)) if qtd else 1):
            gols.append({"jogador": nome, "minuto": None, "acrescimo": None, "tipo": "contra" if contra_geral else "penalti" if penal_geral else "normal"})
    return gols


def _lado(texto: str) -> list[dict] | None:
    gols: list[dict] = []
    ultimo_nome = None
    faltam = 0   # gols do "(n)" ainda sem minuto ("Andremedes (2) ?p, ?p")
    for parte in re.split(r",|\s+e\s+|\s+and\s+|\s+&\s+", texto):
        parte = parte.strip().strip(".")
        # o "] - 2nd leg" da linha de ida e volta colado no último nome ("Lelé] -", Série C 2003; RC5-731)
        parte = re.sub(r"\]\s*-?\s*(?:\d\w*\s+leg\b.*)?$", "", parte, flags=re.I).strip()
        # o resultado dos pênaltis colado no nome ("PK: 6-5 Alef Manga", Copa do Brasil 2023; já nas colunas do jogo; RC5-634)
        parte = re.sub(r"^PK:\s*\d+\s*-\s*\d+\s*", "", parte, flags=re.I)
        if not parte:
            continue
        if re.match(r"^\d", parte):   # "Marcos Dener 8', 45', 62'": minuto do mesmo jogador
            if not ultimo_nome:
                return None
            gols += _minutos(parte, ultimo_nome)
            continue
        # gol contra escrito no nome ("Acrinelson/OG"): era gravado como gol normal (revisão de 23/12, item 9)
        contra = False
        # (também o "og" solto depois do nome: "Marco Antônio og (2)", Capixaba 2012, BRES1-008)
        # (e "[og] Israel" na frente do nome, Série C 2021-2022, RC5-570; "Patric 'og" e "Arouca-og", PR 2013 e SE 2015, RC5-634)
        # (e "Naldo og 7'", com o minuto depois, RJ 2012)
        if mo := re.search(r"\s*/\s*o\.?g\.?(?=[\s\d']|$)|\s+og(?=\s*(?:\(\s*\d\s*\))?\s*$)|\s+og(?=\s+\d)|\s*\[\s*o\.?g\.?\s*\]\s*|"
                           r"\s*['\-]\s*og(?=[\s\d']|$)", parte, re.I):
            parte, contra = (parte[:mo.start()] + " " + parte[mo.end():]).strip(), True
        # parêntese solto no fim do nome ("Marcelo Cabeção)", Capixaba 2003)
        if parte.endswith(")") and parte.count(")") > parte.count("("):
            parte = parte[:-1].strip()
        # ... e o pênalti ("Nando/PEN", "Esquerdinha [pen]", Piauiense 2002-2004): também era gol normal (BRPI1-013)
        penal = False
        # (e "João Marcelo/PEN(2)", com o número colado: CE 2002, RC5-731)
        if mpn := re.search(r"\s*(?:/\s*pen|\[\s*pen\s*\])(?=[\s\d'(]|$)|\s+pen\.?$", parte, re.I):   # e "Willian pen"
            parte, penal = (parte[:mpn.start()] + " " + parte[mpn.end():]).strip(), True
        elif mpn := re.search(r"\s+p$", parte):   # "Alcimar p", sem minuto (Piauiense 2004; só o "p" minúsculo; RC5-443)
            parte, penal = parte[:mpn.start()].strip(), True
        # minuto desconhecido ("Bararu ?p", "Zé Rebite ??", "?'", "??p", "Azevedo ?f"): o "?" ia para o nome; sozinho, o
        # autor é desconhecido e fica vazio (revisão de 23/12, item 9)
        if mq := re.match(r"^(?P<nome>.*?)(?:^|\s+)\?+'?\s*(?P<marca>og|pen|pk|p|f|c)?$", parte, re.I):
            nome, marca = mq["nome"].strip(), (mq["marca"] or "").lower()
            # "Josa(2) ?, 80" (Acreano 2009, RC5-265): o "(2)" diz quantos gols, os minutos vêm depois; sai do nome. O "?" sozinho
            # logo depois ("Andremedes (2) ?p, ?p", Futebol Nacional 1950) é o outro gol dele
            if mn := re.search(r"\s*\(\s*(\d)\s*\)$", nome):
                nome, faltam = nome[:mn.start()].strip(), int(mn[1]) - 1
            elif not nome and faltam > 0 and ultimo_nome:
                nome, faltam = ultimo_nome, faltam - 1
            else:
                faltam = 0
            if len(nome) > 40:
                return None
            tipo = ("contra" if contra or marca == "og" else "penalti" if penal or marca.startswith("p") else "falta"
                    if marca == "f" else "normal")
            gols.append({"jogador": nome, "minuto": None, "acrescimo": None, "tipo": tipo})
            ultimo_nome = nome or None
            continue
        m = ITEM.match(parte)
        if not m:
            return None
        nome, resto = m["nome"].strip(), m["resto"] or ""
        # ... e o "?" que sobra no nome antes do minuto ou da marca ("? 3'", "?? 52'", "? (p)", "Marquinhos ? (og)", "Ivan ?/")
        nome = re.sub(r"(?:^|\s+)\?+\s*/?$", "", nome).strip()
        if (not nome and not re.match(r"^\s*\?", parte)) or len(nome) > 40:
            return None
        ultimo_nome = nome
        novos = _minutos(resto, nome)
        if contra or penal:
            for g in novos:
                g["tipo"] = "contra" if contra else "penalti"
        gols += novos
    for g in gols:
        if g["jogador"] and "�" in g["jogador"]:
            g["jogador"] = _NOMES_AUTORES.get(g["jogador"], g["jogador"])
            g["jogador"] = _ACENTOS_AUTORES_RE.sub(lambda m: _ACENTOS_AUTORES.get(m[0], m[0]), g["jogador"])
    return gols


# as letras acentuadas que a página perdeu nos nomes dos autores (o caractere de substituição gravado nela; "?" aqui), só
# os de uma leitura só (RJ 2003-2004, GO 2001, BA 2003-2004; RC5-429, como o BRAC1-012 e o RC5-364); os de duas leituras
# pelo Futebol Nacional dos mesmos jogos (Téo, Cacá, Núbio, Nélson Bertolazzi, Clésio do GO 2001; Alê, Edílson, Éverton
# Oréquio do RJ 2003; Arivélton do BA 2004; o N?lson pelo nome inteiro, que sozinho é Nélson ou Nílson)
_ACENTOS_AUTORES = {k.replace("?", "�"): v for k, v in (
    ("Adem?lson", "Ademílson"), ("Andr?", "André"), ("Ant?nio", "Antônio"), ("Aur?lio", "Aurélio"), ("Cad?o", "Cadão"),
    ("C?sar", "César"), ("Fabr?cio", "Fabrício"), ("Fl?vio", "Flávio"), ("F?bio", "Fábio"), ("Josaf?", "Josafá"),
    ("Jo?lson", "Joélson"), ("Jo?o", "João"), ("Leandr?o", "Leandrão"), ("L?o", "Léo"), ("M?rcio", "Márcio"),
    ("Ping?im", "Pingüim"), ("Ram?n", "Ramón"), ("Rog?rio", "Rogério"), ("Rom?rio", "Romário"), ("S?rgio", "Sérgio"),
    ("Z?", "Zé"), ("?nderson", "Ánderson"), ("?ndio", "Índio"), ("?verton", "Éverton"), ("Ara?jo", "Araújo"),
    ("Bugr?o", "Bugrão"), ("Cl?ber", "Cléber"), ("Cl?udio", "Cláudio"), ("Corr?a", "Corrêa"), ("Crici?ma", "Criciúma"),
    ("Den?lson", "Denílson"), ("Edm?lson", "Edmílson"), ("Eus?bio", "Eusébio"), ("Fernand?o", "Fernandão"),
    ("Gen?lson", "Genílson"), ("J?lio", "Júlio"), ("J?nior", "Júnior"), ("Marab?", "Marabá"), ("Maur?cio", "Maurício"),
    ("Mois?s", "Moisés"), ("M?rio", "Mário"), ("Os?ias", "Oséias"), ("Rodrig?o", "Rodrigão"), ("R?bson", "Róbson"),
    ("S?lvio", "Sílvio"), ("T?lio", "Túlio"), ("?der", "Éder"), ("?gor", "Ígor"), ("?merson", "Émerson"),
    ("Ben?cio", "Benício"), ("Bra?na", "Braúna"), ("Faf?", "Fafá"), ("Jos?", "José"), ("Jo?ozinho", "Joãozinho"),
    ("J?nio", "Júnio"), ("Kl?ber", "Kléber"), ("Nic?cio", "Nicácio"), ("N?dson", "Nádson"),
    ("T?o", "Téo"), ("Cac?", "Cacá"), ("N?bio", "Núbio"), ("Cl?sio", "Clésio"), ("Al?", "Alê"), ("Ed?lson", "Edílson"),
    ("Or?quio", "Oréquio"), ("Ariv?lton", "Arivélton"),
)}
_NOMES_AUTORES = {k.replace("?", "�"): v for k, v in (("N?lson Bertolazzi", "Nélson Bertolazzi"),)}
_ACENTOS_AUTORES_RE = re.compile(r"[\w�]*�[\w�]*")


def ler(texto: str, gm: int | None, gv: int | None, mandante: str = "", visitante: str = "") -> list[dict] | None:
    """[{lado: 'mandante'|'visitante', jogador, minuto, acrescimo, tipo}] ou None se a leitura não fecha com o placar."""
    if gm is None or gv is None or not texto:
        return None
    t = texto.strip()
    t = re.sub(r"^\[|\]\s*\*?$", "", t).replace("][", ";").replace("] [", ";")
    t = re.sub(r"\]\s*\[", ";", t).strip()
    if ";" in t:
        a, b = t.split(";", 1)
        ga, gb = _lado(a), _lado(b)
    else:
        m = re.match(r"^([A-Za-zÀ-ú.]{1,6}):\s*(.*)$", t)   # "N: Nivaldo(2)" - só um lado, com a inicial
        corpo = m.group(2) if m else t
        g = _lado(corpo)
        if g is None:
            return None
        if m:
            ini = m.group(1).lower().rstrip(".")
            lado_m = mandante.lower().startswith(ini) and not visitante.lower().startswith(ini)
            lado_v = visitante.lower().startswith(ini) and not mandante.lower().startswith(ini)
            if lado_m == lado_v:
                return None
            ga, gb = (g, []) if lado_m else ([], g)
        elif gv == 0:
            ga, gb = g, []
        elif gm == 0:
            ga, gb = [], g
        else:
            return None
    if ga is None or gb is None or len(ga) != gm or len(gb) != gv:
        return None
    return [{"lado": "mandante", **x} for x in ga] + [{"lado": "visitante", **x} for x in gb]


ITEM_PLANILHA = re.compile(r"^(?P<og>\[og\]\s*)?(?P<nome>.+?)\s+(?P<min>\d{1,3})(?:\+(?P<ac>\d{1,2}))?'\s*\((?P<t>[12])ºT\)$", re.I)


def ler_planilha(texto: str, gm: int | None, gv: int | None) -> list[dict] | None:
    """Autores no formato das páginas em planilha (Série C 2013-2015, 2020, 2023):
    "Mimica 7' (2ºT), Tiago 10' (2ºT) |  Baiano 13' (1ºT)" (mandante | visitante; minuto do tempo, "(2ºT)" soma 45)
    e "[og]  Julio Terceiro 3' (1ºT)" (gol contra, já no lado de quem ganhou o gol). Só vale se fechar com o placar."""
    if gm is None or gv is None:
        return None
    t = re.sub(r'"\s*$', "", texto or "").strip()
    if not t:
        return [] if gm == gv == 0 else None
    partes = [p.strip() for p in t.split("|")]
    if len(partes) == 1:   # um lado só: é o do time que marcou
        if gm and gv:
            return None
        partes = [partes[0], ""] if gm else ["", partes[0]]
    if len(partes) != 2:
        return None
    saida = []
    for lado, parte in zip(("mandante", "visitante"), partes):
        for item in [x.strip() for x in parte.split(",") if x.strip()]:
            m = ITEM_PLANILHA.match(item)
            if not m:
                return None
            minuto = int(m["min"]) + (45 if m["t"] == "2" else 0)
            ac = int(m["ac"]) if m["ac"] else None
            saida.append({"lado": lado, "jogador": re.sub(r"\s+", " ", m["nome"]).strip(), "minuto": minuto,
                          "acrescimo": ac, "tipo": "contra" if m["og"] else "normal"})
    if sum(g["lado"] == "mandante" for g in saida) != gm or sum(g["lado"] == "visitante" for g in saida) != gv:
        return None
    return saida
