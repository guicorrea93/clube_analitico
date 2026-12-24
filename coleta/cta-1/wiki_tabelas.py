"""Wikipédia da liga da República Centro-Africana: a lista de campeões (2ª fonte do campeão) e as tabelas dos artigos de
temporada em francês (3ª fonte da tabela).

- Campeões: a lista "Previous winners" do artigo en "Central African Republic League" (de 1968 a 2023–24; o "1994" é a
  1993/94) e, para o que falta nela (a 2024/25, que o en só dá no infobox), a lista "Palmarès" do artigo fr "Championnat
  de République centrafricaine de football" (de 1968 a 2024-2025). A fr dá o Anges de Fatima em 1969, 1970 e 1972, sem
  fonte (anos fora do pacote, decisão do Guilherme).
- Tabelas: os artigos fr de temporada ("Championnat de République centrafricaine de football 2010", "... 2015-2016"),
  com a predefinição "Foot classement" (posição, clube, pontos, jogos, vitórias, empates, derrotas, gols pró e contra);
  os dois citam a RSSSF.
- Artilheiros: a Wikipédia não tem lista; a RSSSF dá o artilheiro de 2015/16, 2016/17 e 2017/18, sem segunda fonte
  (COD1-009: só os de duas fontes entram): nenhum.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from baixar_wikipedia import arquivo  # noqa: E402
from wikipedia import casar_temporadas, lista_campeoes  # noqa: E402

# rótulo da Wikipédia -> temporada do pacote, quando não é o mesmo
FIXO = {"1994": "1993/94"}


def _limpa(c: str) -> str:
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
    c = re.sub(r"\{\{(?:5e|8e|[0-9]+e)\}\}", lambda m: m.group(0)[2:-2], c)   # "{{5e}}" -> "5e"
    c = re.sub(r"\{\{[^{}]*\}\}", "", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]+)\]\]", r"\1", c)
    c = c.replace("'''", "").replace("''", "")
    return re.sub(r"\s+", " ", c).strip()


def _foot_classement(t: str) -> list[list[dict]]:
    """Tabelas "{{Foot classement |1|[[Olympic Real de Bangui]] |57|22|18|3|1|50|8|...}}" (fr)."""
    linhas = []
    for bloco in re.findall(r"\{\{Foot classement \|(.*?)\}\}\s*$", t, flags=re.M):
        bloco = re.sub(r"\{\{(?:5e|8e)\}\}", lambda m: m.group(0)[2:-2], bloco)
        bloco = re.sub(r"\{\{[^{}]*\}\}", "", bloco)
        cel = [x.strip() for x in re.split(r"\|(?![^\[]*\]\])", bloco)]
        if len(cel) < 9 or not all(re.fullmatch(r"\d+", x) for x in cel[2:9]):
            continue
        pts, j, v, e, d, gp, gc = (int(x) for x in cel[2:9])
        if v + e + d != j:
            continue
        linhas.append({"nome": _limpa(cel[1]), "j": j, "v": v, "e": e, "d": d, "gp": gp, "gc": gc, "pts": pts})
    return [linhas] if len(linhas) >= 2 else []


def tabelas(temporada: str) -> list[list[dict]]:
    """Tabelas do artigo fr da temporada (não há artigos en com tabela)."""
    arq = arquivo(temporada, "fr")
    return _foot_classement(arq.read_text(encoding="utf-8")) if arq.exists() else []


def _lista_fr(t: str) -> list[tuple[str, str, str]]:
    """Lista "Palmarès" do artigo fr: o cabeçalho é uma linha comum ("| '''Année'''"), que o lista_campeoes do comum não
    reconhece; cada linha tem o ano ("1968", "[[...|2015-2016]]") e o campeão. "Inconnu", "Championnat annulé", "Non
    disputé" e "Championnat abandonnée" ficam sem campeão."""
    m = re.search(r"\n==\s*Palmarès\s*==", t)
    if not m:
        return []
    t = t[m.end():]
    t = t[:t.index("\n|}")]
    saida = []
    for r in t.split("\n|-")[1:]:
        cel = [_limpa(x) for x in r.split("\n|")[1:]]
        cel = [x for x in cel if x]
        if len(cel) < 2 or not re.fullmatch(r"\d{4}(-\d{4})?", cel[0]):
            continue
        camp = "" if re.search(r"(?i)inconnu|annul|non disput|abandonn", cel[1]) else cel[1]
        saida.append((cel[0], camp, ""))
    return saida


def campeoes() -> dict[str, tuple[str, str]]:
    """Lista de campeões da Wikipédia: temporada -> (campeão, ""); a en e, onde ela não tem a temporada, a fr. Os anos
    sem campeão ("Unknown", "Not held", "cancelled") ficam de fora."""
    from edicoes import EDICOES
    temporadas = [e.temporada for e in EDICOES]
    saida: dict[str, tuple[str, str]] = {}
    for lingua, secao in (("en", r"Previous winners"), ("fr", r"Palmarès")):
        arq = arquivo("liga", lingua)
        if not arq.exists():
            continue
        t = arq.read_text(encoding="utf-8")
        bruta = lista_campeoes(t, secao) if lingua == "en" else _lista_fr(t)
        lista = [(rot, re.sub(r"\s*\(\d+\)\s*$", "", camp).strip(), "") for rot, camp, _ in bruta]
        lista = [(rot, camp, v) for rot, camp, v in lista if camp and not re.match(r"(?i)unknown|inconnu", camp)]
        for t, (camp, _) in casar_temporadas(lista, temporadas, FIXO).items():
            saida.setdefault(t, (camp, ""))
    return saida


def artilheiros() -> dict[str, list[tuple[str, str, int, str]]]:
    """Nenhum: a Wikipédia não tem lista de artilheiros, e os da RSSSF não têm segunda fonte (COD1-009)."""
    return {}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for t, c in sorted(campeoes().items()):
        print(t, c)
    for temp in sys.argv[1:]:
        for tb in tabelas(temp):
            print(temp, len(tb), [(r["nome"], r["j"], r["gp"], r["gc"], r["pts"]) for r in tb])
