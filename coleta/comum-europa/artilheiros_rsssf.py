"""Leitor comum das listas de artilheiros da RSSSF (<pais>tops.html), robusto aos nomes longos.

Revisão de 26/12/2026 (URS1-004, RUS1-006): os leitores da urs-1 (ussrtops) e da rus-1 (rustops) exigiam 2 espaços entre o
jogador e o clube; com o nome longo a lista só tem um ("1968     Georgii(Givi) Gavasheli Dinamo Tbilisi", "2004    Aleksandr
Kerzhakov Zenit"), a linha se perdia e o grupo de empatados de 1967 levava o artilheiro de 1968 (Abduraimov 22 com o
Mustygin 19), e 2004 ficava sem artilheiro. A mesma regra (`\\s{2,}`) está em outros leitores de lista em colunas (cro,
gdr, ger, gre, tur, isr, lux, fin...).

Como o leitor divide jogador e clube (nesta ordem):
  1. parênteses: "Sergei Bragin (Norma)  18", "Yaghmuryan  (Ararat Yerevan)  38" (o código de país "(AZE)" não é clube);
  2. 2 espaços ou mais: "Oleg Blokhin            Dinamo Kiev   18  30";
  3. a COLUNA do clube na lista: o lugar onde o clube começa nas outras linhas (a moda); a linha com um espaço só se divide
     ali quando há um espaço antes ("Georgii(Givi) Gavasheli Dinamo Tbilisi");
  4. " - " ("MANNO Miltiades  -  Budapesti FC") e ", " ("Filip Johansson, IFK Göteborg") sem os casos acima;
  5. e_clube(texto) (opcional, do importador: o cadastro reconhece o texto como clube): o primeiro corte em que o lado
     direito é clube.
Os gols são o 1º número depois do clube (os jogos, o 2º; a média "1.042" fica de fora). Nas listas em que os empatados vêm
em linhas seguidas e os gols só na última (ussrtops), os gols valem para o grupo todo.

Uso: linhas = ler(texto, inicio="=====", fim="------------------") ->
     [{"rotulo": "1968", "jogador": "Georgii(Givi) Gavasheli", "clube": "Dinamo Tbilisi", "gols": 22, "jogos": 38,
       "como": "coluna", "linha": "..."}]
O rótulo é o da página ("1936(sp)", "2011-12", "1992/93"): o importador o converte na temporada dele. A D-75 continua
valendo: o artilheiro só entra com 2 fontes que se conferem (URS1-005, ARM1-007).
"""
from __future__ import annotations

import re
from collections import Counter
from typing import Callable

ROTULO = r"\d{4}(?:\s?[-/]\s?\d{2,4})?(?:\s?\((?:sp|f|a|s|spring|autumn|fall)\))?"


def _corte_texto(texto: str, inicio, fim) -> str:
    if inicio:
        m = re.search(inicio, texto) if not isinstance(inicio, str) or any(c in inicio for c in "^$[(\\") else None
        i = m.end() if m else texto.find(inicio)
        if i >= 0:
            texto = texto[i + (0 if m else len(inicio)):]
    if fim:
        m = re.search(fim, texto) if not isinstance(fim, str) or any(c in fim for c in "^$[(\\") else None
        j = m.start() if m else texto.find(fim)
        if j >= 0:
            texto = texto[:j]
    return texto


def _numeros(resto: str) -> tuple[str, int | None, int | None]:
    """(jogador e clube, gols, jogos) de "Oleg Blokhin   Dinamo Kiev   18  30"; sem número no fim, gols None. Aceita
    "18 goals", "21 goals / 14 rounds", "35 (24)", a média "1.042" e um texto curto no fim ("golden shoe")."""
    s = resto.rstrip()
    m = re.match(r"^(?P<corpo>.*?\S)\s+(?P<gols>\d{1,3})(?:\s*goals?)?(?:\s*/\s*\d+\s*rounds?)?"
                 r"(?:\s+\(?(?P<jogos>\d{1,3})\)?)?(?:\s+\d+[.,]\d+)?(?:\s+[A-Za-z][A-Za-z ().]{0,30})?\s*$", s)
    if not m:
        return s, None, None
    return m.group("corpo"), int(m.group("gols")), int(m.group("jogos")) if m.group("jogos") else None


def ler(texto: str, inicio=None, fim=None, rotulo: str = ROTULO, e_clube: Callable[[str], object] | None = None) -> list[dict]:
    """As linhas da lista de artilheiros (ver o docstring do módulo). `inicio`/`fim`: texto ou regex que delimitam a
    lista (o cabeçalho "=====" e o "------" do fim, na ussrtops; "Season" e "Palmares" na rustops)."""
    txt = _corte_texto(texto.replace("\r", "").replace("\t", "    "), inicio, fim)
    brutas = []
    rot_atual = None
    for l in txt.split("\n"):
        if not l.strip():
            continue
        m = re.match(rf"^(\s*)({rotulo})\s*[:.]?\s+(\S.*)$", l)
        if m:
            rot_atual = re.sub(r"\s", "", m.group(2))
            col0 = len(l) - len(l.lstrip()) + len(m.group(2))
            brutas.append({"rotulo": rot_atual, "novo": True, "linha": l, "ini": l.index(m.group(3), col0),
                           "resto": m.group(3)})
        elif rot_atual and re.match(r"^\s{3,}\S", l) and not re.match(r"^\s*[*=\-]{3,}", l):
            brutas.append({"rotulo": rot_atual, "novo": False, "linha": l, "ini": len(l) - len(l.lstrip()),
                           "resto": l.strip()})
    # a coluna do clube: onde o clube começa nas linhas que se dividem por 2+ espaços (sem parênteses)
    cols = Counter()
    for b in brutas:
        corpo, _, _ = _numeros(b["resto"])
        if "(" in corpo:
            continue
        g = re.search(r"\S(\s{2,})(\S)", corpo)
        if g:
            cols[b["ini"] + g.start(2)] += 1
    col_clube = cols.most_common(1)[0][0] if cols else None
    res = []
    for b in brutas:
        corpo, gols, jogos = _numeros(b["resto"])
        jogador = clube = como = None
        pm = re.match(r"^(?P<j>.*?)\s*\((?P<c>[^()]*)\)\s*(?P<d>.*)$", corpo)
        if pm and re.fullmatch(r"[A-Z]{3}|[A-Z][a-z]{2}\.", pm.group("c")) and pm.group("d"):   # "(AZE)", "(Bol.)": país
            corpo = f"{pm.group('j')}  {pm.group('d')}"
            pm = None
        if pm and not pm.group("d").strip():
            jogador, clube, como = pm.group("j"), pm.group("c"), "parenteses"
        if como is None:
            g = re.search(r"\S(\s{2,})(\S)", corpo)
            if g:
                jogador, clube, como = corpo[:g.start(1)], corpo[g.start(2):], "espacos"
        if como is None and col_clube is not None:
            k = col_clube - b["ini"]
            if 0 < k < len(corpo) and corpo[k - 1] == " " and corpo[k] != " ":
                jogador, clube, como = corpo[:k], corpo[k:], "coluna"
        if como is None:
            t = re.split(r"\s+-\s+", corpo, maxsplit=1)
            if len(t) == 2:
                jogador, clube, como = t[0], t[1], "traco"
        if como is None and ", " in corpo:
            jogador, clube, como = *corpo.split(", ", 1), "virgula"
        if como is None and e_clube:
            espacos = [m.start() for m in re.finditer(" ", corpo)]
            for k in espacos:
                if e_clube(corpo[k + 1:].strip()):
                    jogador, clube, como = corpo[:k], corpo[k + 1:], "e_clube"
                    break
        if como is None:
            jogador = corpo
        res.append({"rotulo": b["rotulo"], "novo": b["novo"], "jogador": (jogador or "").strip(" -,"),
                    "clube": (clube or "").strip(" -,") or None, "gols": gols, "jogos": jogos, "como": como,
                    "linha": b["linha"].rstrip()})
    # os gols do grupo de empatados (só na última linha do rótulo: ussrtops)
    grupo: list[dict] = []
    for x in res + [{"rotulo": None, "novo": True}]:
        if x.get("novo") and grupo:
            com = [y["gols"] for y in grupo if y["gols"] is not None]
            if com and len(set(com)) == 1:
                for y in grupo:
                    if y["gols"] is None:
                        y["gols"], y["jogos"] = com[0], y["jogos"] or next(z["jogos"] for z in grupo if z["gols"] is not None)
            grupo = []
        if x.get("rotulo") is not None:
            grupo.append(x)
    for x in res:
        x.pop("novo", None)
    return res
