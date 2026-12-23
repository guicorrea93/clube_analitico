"""Clubes do 3º nível argentino (arg-3): os da arg-2 (coleta/arg-2/clubes_arg2.py, que já inclui a arg-copa e a arg-1) mais
os que só jogaram a Primera B Metropolitana e as divisões de baixo. As regras daqui vêm antes e casam o nome inteiro, por
faixa de anos (como as da arg-2).

Times reservas: "II" e "[R]" (a arg-2 já trata: "<clube> (reservas)"); "III" (terceiro time do clube, nos anos antigos)
vira "<clube> (terceiro time)"; "A", "B", "C" entre aspas (o clube tinha vários times no mesmo nível) vira "<clube> (time A)".
Nome único no mundo (plano de coleta): cidade antes; conferido com todos os pacotes e o banco.
"""
from __future__ import annotations

import importlib.util
import re
from collections import ChainMap
import sys
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
from rsssf_sul import chave  # noqa: E402

# a arg-2 tem módulos com os mesmos nomes dos daqui (edicoes, explicacoes, ler_rsssf...): o clubes_arg2 entra pelo caminho
# do arquivo, e o que ele trouxer de outra pasta sai de sys.modules e do caminho
_spec = importlib.util.spec_from_file_location("clubes_arg2", _AQUI.parent / "arg-2" / "clubes_arg2.py")
clubes_arg2 = importlib.util.module_from_spec(_spec)
sys.modules["clubes_arg2"] = clubes_arg2
_spec.loader.exec_module(clubes_arg2)
for _p in list(sys.path):
    if Path(_p).name in ("arg-1", "arg-2", "arg-copa"):
        sys.path.remove(_p)
for _m in ("edicoes", "explicacoes", "ler_rsssf", "conferir", "outras_fontes", "campeoes_wiki"):
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
BA = "Buenos Aires"
CABA = ("Buenos Aires", "Ciudad de Buenos Aires")
_T = 2100
# nome de exibição -> (cidade, província)
CLUBES_3: dict[str, tuple[str, str]] = {
    "Fénix (Argentina)": ("Pilar", BA), "Atlético Campana": ("Campana", BA),
    # campeões dos anos sem jogos (só a lista da RSSSF)
    "Tigre Juniors": ("Tigre", BA), "Sportivo Avellaneda": ("Avellaneda", BA), "Oriente del Sud": SEM,
    "Bristol (Argentina)": CABA, "Libertad (Argentina)": SEM,
    # ARG3-004 (23/12/2026): o campeão de 1924 (Asociación) não é o Leandro N. Alem de General Rodríguez, fundado em 1925
    # (Wikipédia es do clube); a lista da es dá "Leandro N. Alem (M)", sem link: clube à parte, sem cidade até 2ª fonte
    "Leandro N. Alem (1924)": SEM,
    # ARG3-019: "Instituto Americano II" (1910) é o de Adrogué (a lista da Wikipédia es liga ao Instituto Americano de Adrogué)
    "Instituto Americano (reservas)": ("Adrogué", BA),
}
# (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano); a primeira que casa vale
REGRAS_3: list[tuple[str, str, int, int]] = [
    # homônimos que as regras da arg-1/arg-2 mandam para o clube errado: no 3º nível metropolitano são sempre estes
    (r"(ca |club atletico )?talleres( r ?e| rde| remedios de escalada| r de escalada)?", "Talleres de Remedios de Escalada", 1900, _T),
    (r"(ca |club atletico )?brown( a| adrogue)?", "Brown de Adrogué", 1986, _T),   # ("Brown (A)" = Adrogué; Arrecifes não jogou)
    (r"alte brown", "Almirante Brown", 1986, _T),
    (r"(a|club atletico argentino) de quilmes", "Argentino de Quilmes", 1900, _T),
    (r"(ca |club atletico )?estudiantes", "Estudiantes de Buenos Aires", 1986, _T),
    (r"central cordoba( r| ros| rosario)?", "Central Córdoba de Rosario", 1900, _T),
    # campeões dos anos sem jogos: o Tigre Juniors é outro clube (a lista da RSSSF conta o título à parte do Tigre)
    (r"tigre juniors", "Tigre Juniors", 1900, 1930),
    (r"sportivo avellaneda", "Sportivo Avellaneda", 1900, 1930),
    (r"oriente del sud", "Oriente del Sud", 1900, 1930),
    # ARG3-019 (23/12/2026): o "Nacional FC" campeão da Amateurs de 1922 é o Nacional de Adrogué (a lista da Wikipédia es dá
    # "Nacional (A)" com link para o Club Atlético Nacional (Adrogué); D-03: o nome de hoje)
    (r"nacional fc", "Nacional de Adrogué", 1919, 1926),
    # ARG3-005: "Villa Acassuso" (campeão da Amateurs de 1923) é o Sportivo Acassuso com o nome de época (Villa Acassuso
    # Football Club, fundado em 1922, Sportivo Acassuso de 1925 em diante: Wikipédia es do Club Atlético Acassuso; D-29 a 3)
    (r"villa acassuso", "Sportivo Acassuso", 1900, 1925),
    # ARG3-004: o "Leandro N. Alem" campeão de 1924 não é o de General Rodríguez (fundado em 1925)
    (r"l(eandro)? ?\.? ?n\.? alem", "Leandro N. Alem (1924)", 1900, 1924),
    (r"bristol", "Bristol (Argentina)", 1900, 1930),
    (r"libertad", "Libertad (Argentina)", 1900, 1930),
    # clubes que já estão na arg-1/arg-2 com outra grafia (as regras de lá valem só nos anos em que jogaram a 2ª divisão)
    (r"(club )?(asociacion civil |a civil |cs |club )?(club )?(sp(ortivo)?\.? )?italiano", "Deportivo Italiano", 1900, _T),
    (r"(club )?social espanol|(csd|cs|csdyc)( y cultural)? espanol( de la raac| dlra)?|club social deportivo y cultural "
     r"espanol de la republica argentina asociacion civil", "Deportivo Español", 1900, _T),
    (r"(ca |club atletico )?fenix", "Fénix (Argentina)", 1900, _T),
    (r"(club deportivo )?(cd )?uai urquiza|club deportivo universidad abierta interamericana urquiza", "UAI Urquiza", 1900, _T),
    (r"(ca |club atletico )?villa san carlos( y ?bpmm| y biblioteca popular mariano moreno)?", "Villa San Carlos", 1900, _T),
    (r"(csyc |csyd |club social y deportivo )?t(ristan)?\.? ?suarez( y bpdfs| y biblioteca popular domingo faustino sarmiento)?|"
     r"tristan", "Tristán Suárez", 1900, _T),
    (r"(club social y deportivo |csyd |csd )?merlo( asociacion civil| ac)?|dep(ortivo)?\.? merlo|dvo\.? merlo", "Deportivo Merlo", 1900, _T),
    (r"club atletico argentino de merlo( asociacion civil)?", "Argentino de Merlo", 1900, _T),
    (r"(club social y cultural |csyc |csc )?dep(ortivo)?\.? laferrere|laferrere", "Deportivo Laferrere", 1900, _T),
    (r"(club social y deportivo |csd |csyd )?liniers", "Social y Deportivo Liniers", 1990, _T),
    (r"(club social y deportivo |csd )?san martin( b| burzaco)?", "Social y Deportivo San Martín", 2020, _T),
    (r"(club social y deportivo |csd )flandria", "Flandria", 1900, _T),
    (r"(club atletico )?ferrocarril midland", "Ferrocarril Midland", 1900, _T),
    (r"(club atletico )?ituzaingo( asociacion civil)?", "Ituzaingó", 1900, _T),
    (r"canuelas( futbol club| fc)?", "Cañuelas", 1900, _T),
    (r"real pilar( futbol club)?( asociacion civil)?", "Real Pilar", 1900, _T),
    (r"(deportivo )?camioneros", "Camioneros", 1900, _T),
    (r"atletico campana", "Atlético Campana", 1900, _T),
    (r"berr?a+zategui", "Berazategui", 1900, _T),
    (r"lujan", "Luján", 1900, _T),
    (r"l(eandro)? ?\.? ?n\.? alem", "Leandro N. Alem", 1900, _T),
    (r"(gral\.? |general |dep\.? )?lamadrid", "General Lamadrid", 1900, _T),
    (r"(def(ensores)?\.? ?(de )?)cambaceres|cambaceres", "Defensores de Cambaceres", 1900, _T),
    (r"def(ensores)?\.? unidos( de zarate)?", "Defensores Unidos", 1900, _T),
    (r"(d|def|defensores)\.? ?(de )?belgr(ano)?|defensores( de)?", "Defensores de Belgrano", 1990, _T),
    (r"(alm\.? )?brown \(?adr(ogue)?\.?\)?|brown de adr(ogue)?|brown adr", "Brown de Adrogué", 1900, _T),
    (r"alm(irante)?\.? brown( m)?", "Almirante Brown", 1900, _T),
    (r"arg(entino)?\.? de qui?l?mes|argentino de q", "Argentino de Quilmes", 1900, _T),
    (r"argentino \(?ros(ario)?\)?", "Argentino de Rosario", 1900, _T),
    (r"(dvo\.? |dep(ortivo)?\.? )?armenio", "Deportivo Armenio", 1900, _T),
    (r"dvo\.? moron", "Deportivo Morón", 1900, _T),
]
# (ChainMap: os reservas que o clubes_arg2 acrescenta ao dicionário dele aparecem aqui também)
CLUBES = ChainMap(CLUBES_3, clubes_arg2.CLUBES)
assert all(e in CLUBES for _, e, _, _ in REGRAS_3), [e for _, e, _, _ in REGRAS_3 if e not in CLUBES]


def _regra(nome: str, ano: int) -> str | None:
    k = re.sub(r"\s+", " ", chave(nome)).strip()
    for rx, exib, a0, a1 in REGRAS_3:
        if a0 <= ano <= a1 and re.fullmatch(rx, k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    nome = nome.strip()
    if cidade and (x := _regra(f"{nome} {cidade}", ano)):
        return x
    sufixo = ""
    if m := re.match(r'^(.*?)\s+III(\s+["“]?[A-C]["”]?)?$', nome):   # "Racing Club III", 'Club de Estudiantes III "C"'
        nome, sufixo = m.group(1), " (terceiro time)"
    elif m := re.match(r'^(.*?)\s+["“]([A-C])["”]$', nome):   # 'Atlanta "A"': um dos times do clube no nível
        nome, sufixo = m.group(1), f" (time {m.group(2)})"
    elif (m := re.match(r"^(.*?)\s+II$", nome)) and _regra(m.group(1), ano):   # "II" de clube que só a arg-3 conhece
        nome, sufixo = m.group(1), " (reservas)"
    if sufixo:
        x = _regra(nome, ano) or clubes_arg2.clube(nome, ano)
        if x is None:
            return None
        x = f"{x}{sufixo}"
        CLUBES.setdefault(x, CLUBES.get(x[: -len(sufixo)], SEM))
        return x
    return _regra(nome, ano) or clubes_arg2.clube(nome, ano, cidade)
