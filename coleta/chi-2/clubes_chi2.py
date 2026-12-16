"""Clubes da 2ª divisão chilena (chi-2): as regras daqui vêm antes das da Copa Chile (coleta/chi-copa/clubes_copa.py) e da 1ª
divisão (coleta/chi-1/clubes_chi.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de anos.

Times reservas de clubes da 1ª ("Magallanes B", campeão da Serie B de 1941) entram como clube à parte, "<clube> (reservas)",
como na 2ª divisão argentina, colombiana e venezuelana.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Chile)"; conferido com todos os pacotes e o banco.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(_AQUI.parent / "chi-copa"))
import clubes_copa  # noqa: E402
from rsssf_sul import chave  # noqa: E402

# clubes_copa põe a pasta da chi-1 no sys.path: os nomes de módulo (edicoes, explicacoes, ler_rsssf...) coincidem com os da
# chi-2; tira as duas depois do import
for _p in [str(_AQUI.parent / "chi-1"), str(_AQUI.parent / "chi-copa")]:
    while _p in sys.path:
        sys.path.remove(_p)
for _m in ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "conferir", "autores"):
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
# nome de exibição -> (cidade, região): clubes que só jogaram a 2ª divisão (identidade e cidade pelo artigo da Wikipédia em
# espanhol ligado nas páginas das temporadas). Pelos links da Wikipédia: "Deportes Talcahuano" (1996-2003) é o Naval de
# Talcahuano (18 dos 23 links vão ao artigo do Naval); "Talagante Ferro" (1980-1982) é o Ferroviarios; "Iberia-Puente Alto"
# e "Iberia Biobío" são o Iberia (como na chi-copa); "Ñuble Unido" (1983) é o Ñublense (nota da RSSSF); "O'Higgins
# Braden" (1954) é o O'Higgins (a lista da RSSSF soma os títulos); "Mun. Iquique", o Deportes Iquique (como na chi-1).
CLUBES_2: dict[str, tuple[str, str]] = {
    "América de Rancagua": ("Rancagua", "O'Higgins"), "Instituto O'Higgins": ("Rancagua", "O'Higgins"),
    "La Cruz FC": ("La Cruz", "Valparaíso"), "Maestranza Central": ("San Bernardo", "Metropolitana"),
    "Super Lo Miranda": ("Lo Miranda", "O'Higgins"), "Deportes Laja": ("Laja", "Biobío"),
    "Deportes Victoria": ("Victoria", "Araucanía"), "Iván Mayo": SEM,   # (cidade sem fonte)
    # campeões e vices da Serie B e da DIVHA (lista da RSSSF): "Bernardo O'Higgins (Santiago)"; o Deportivo Flecha e o
    # Walter Müller jogaram a liga de Santiago (página de 1940 e de 1949 da RSSSF)
    "Deportivo Flecha": ("Santiago", "Metropolitana"), "Bernardo O'Higgins": ("Santiago", "Metropolitana"),
    "Walter Müller": ("Santiago", "Metropolitana"),
}
# (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano); a primeira que casa vale
REGRAS_2: list[tuple[str, str, int, int]] = [
    (r"america", "América de Rancagua", 1950, 1960), (r"instituto o ?higgins", "Instituto O'Higgins", 0, _T),
    (r"la cruz", "La Cruz FC", 1950, 1960), (r"(san bernardo |maestranza )central", "Maestranza Central", 0, _T),
    (r"s[uú]per lo miranda", "Super Lo Miranda", 0, _T), (r"(deportes )?laja", "Deportes Laja", 0, _T),
    (r"(deportes )?victoria", "Deportes Victoria", 1980, _T),
    (r"(a |dep |deportes )?(fernandez|fdez) vial", "Fernández Vial", 0, _T),
    (r"(dep|deportes?) arica", "San Marcos de Arica", 1975, _T),
    (r"(dep|deportes) colchagua", "Colchagua", 0, _T), (r"(dep|deportes) linares|linares", "Deportes Linares", 1955, _T),
    (r"(dep|deportes|derportes) talcahuano|talcahuano", "Naval de Talcahuano", 1990, _T),
    (r"deportivo puerto montt", "Deportes Puerto Montt", 0, _T), (r"deportivo serena", "Deportes La Serena", 0, _T),
    (r"iberia( biobio|-puente alto| puente alto)", "Iberia", 0, _T), (r"(la|union la) calera", "Unión La Calera", 0, _T),
    (r"mun iquique", "Deportes Iquique", 0, _T), (r"o ?higgins braden", "O'Higgins", 0, _T),
    (r"ovalle", "Deportes Ovalle", 1960, 1970), (r"provicial osorno", "Provincial Osorno", 0, _T),
    (r"recoleta", "Deportes Recoleta", 2015, _T), (r"santa cruz", "Deportes Santa Cruz", 2008, _T),
    (r"reg atacama", "Regional Atacama", 0, _T), (r"soinca bata melipilla", "Soinca Bata", 0, _T),
    (r"talagante ferro", "Ferroviarios", 0, _T), (r"temuco", "Deportes Temuco", 1960, 1970),
    (r"ute", "Universidad Técnica del Estado", 0, _T), (r"valparaiso ferrov", "Valparaíso Ferroviario", 0, _T),
    (r"nuble unido", "Ñublense", 0, _T), (r"ivan mayo", "Iván Mayo", 0, _T),
    (r"(deportivo )?flecha", "Deportivo Flecha", 0, 1950), (r"bernardo o ?higgins", "Bernardo O'Higgins", 0, 1950),
    (r"walter muller", "Walter Müller", 0, 1960),
]
CLUBES = {**clubes_copa.CLUBES, **CLUBES_2}
assert all(e in CLUBES for _, e, _, _ in REGRAS_2), [e for _, e, _, _ in REGRAS_2 if e not in CLUBES]

_RESERVA = re.compile(r"^(.*?\S)\s+(?:\"B\"|'B'|B|II)$")


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    nome = re.sub(r"\{\{.*$", "", nome).strip()
    nome = re.sub(r"\s*\[[^\]]*\]$", "", nome).strip()   # notas grudadas no nome
    nome = nome.split("|")[-1].strip()   # link inteiro da Wikipédia: vale o texto mostrado
    nome = re.sub(r"\s*\([^)]*\)$|\*+$", "", nome).strip()   # cidade da RSSSF ("Everton (Viña del Mar)") e chamada
    if m := _RESERVA.match(nome):   # "Magallanes B": reservas
        x = clube(m.group(1), ano)
        if x is None:
            return None
        x = x if x.endswith(" (reservas)") else f"{x} (reservas)"
        CLUBES.setdefault(x, CLUBES.get(x[: -len(" (reservas)")], SEM))
        return x
    k = re.sub(r"\s+", " ", chave(nome)).strip()
    k = re.sub(r" ([fsc]) c$", r" \1c", k)   # "F. C.", "S. C.", "C. F." juntos
    for rx, exib, a0, a1 in REGRAS_2:
        if a0 <= ano <= a1 and re.fullmatch(rx, k):
            return exib
    return clubes_copa.clube(nome, ano)
