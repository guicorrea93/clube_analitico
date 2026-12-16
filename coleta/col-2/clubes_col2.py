"""Clubes da Primera B colombiana (col-2): as regras daqui vêm antes das da Copa Colombia (coleta/col-copa/clubes_copa.py) e da
1ª divisão (coleta/col-1/clubes_col.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de anos.

Times reservas de clubes da 1ª (a Primera B de 2002 teve os de Millonarios, Junior, Medellín, Tolima e outros) entram como
clube à parte, "<clube> (reservas)", como na 2ª divisão argentina.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Colômbia)"; conferido com todos os pacotes e o banco.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(_AQUI.parent / "col-copa"))
import clubes_copa  # noqa: E402
from rsssf_sul import chave  # noqa: E402

# clubes_copa põe as pastas da col-1 e da col-copa no sys.path: os nomes de módulo (edicoes, explicacoes, ler_rsssf...)
# coincidem com os da col-2; tira as duas depois do import
for _p in [str(_AQUI.parent / "col-1"), str(_AQUI.parent / "col-copa")]:
    while _p in sys.path:
        sys.path.remove(_p)
for _m in ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "conferir", "autores"):
    _mod = sys.modules.get(_m)
    if _mod is not None and str(_AQUI) not in str(getattr(_mod, "__file__", "")):
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
VALLE = "Valle del Cauca"
# nome de exibição -> (cidade, departamento). Identidade pela Wikipédia em espanhol: o mesmo artigo é o mesmo clube, salvo
# quando o artigo diz que o clube desapareceu ou foi fundado de novo (venda de ficha = clube novo): Academia Bogotana virou
# Girardot FC (1995/96); Bello FC = Atlético Bello; Itagüí FC e Florida Soccer = Deportivo Antioquia; Unión Soacha = Pumas
# de Casanare; Independiente Popayán (1995-1997) = Dimerco Popayán (2002-2004); Depor FC = Atlético FC de Cali (o artigo é
# um só; a col-copa ainda os separa: pendência anotada); Deportivo Rionegro = Leones FC (como na col-copa); Lanceros Fair
# Play = Lanceros Boyacá; Chicó FC (2001-2003) = Boyacá Chicó. Separados: Deportivo Soledad (2000, desapareceu) e
# Atlético Barranquilla (2001-2002); Atlético Popayán (1999) e Unión Meta (fundado em 2000); Johann FC (2003-2004) e
# Barranquilla FC (fundado em 2005); El Cóndor e Bogotá FC (fundado em 2003); Atlético Córdoba de Cereté (1996-1999) e Córdoba FC.
CLUBES_2: dict[str, tuple[str, str]] = {
    "Alianza Llanos": ("Villavicencio", "Meta"), "Atlético Bello": ("Bello", "Antioquia"),
    "Deportivo Antioquia": ("Itagüí", "Antioquia"), "Industrial Itagüí": ("Itagüí", "Antioquia"),
    "El Cóndor": ("Bogotá", "Bogotá D.C."), "Chía FC": ("Chía", "Cundinamarca"),
    "Deportivo Armenia": ("Armenia", "Quindío"), "Deportes Dinastía": ("Riosucio", "Caldas"),
    "Atlético Buenaventura": ("Buenaventura", VALLE), "Expreso Palmira": ("Palmira", VALLE),
    # 2026 (COL2-003): o Independiente Yumbo (a ficha do Atlético Huila, que saiu de Neiva) mudou para Palmira em julho com o
    # nome Independiente Valle del Cauca: um clube só, com o nome atual; o Inter de Palmira é outro
    "Independiente Valle del Cauca": ("Palmira", VALLE), "Inter de Palmira": ("Palmira", VALLE),
    "Escuela Carlos Sarmiento Lora": ("Tuluá", VALLE), "Univalle FC": ("Cali", VALLE),
    "River Plate de Buga": ("Buga", VALLE), "Cartago FC": ("Cartago", VALLE),
    "Atlético Guadalajara de Buga": ("Buga", VALLE),
    "Dimerco Popayán": ("Popayán", "Cauca"), "Atlético Popayán": ("Popayán", "Cauca"),
    "Unión Meta": ("Villavicencio", "Meta"), "Pumas de Casanare": ("Yopal", "Casanare"),
    "Deportivo Soledad": ("Soledad", "Atlántico"), "Atlético Barranquilla": ("Barranquilla", "Atlántico"),
    "Johann FC": ("Barranquilla", "Atlántico"), "Real Sincelejo": ("Sincelejo", "Sucre"),
    "Atlético Córdoba de Cereté": ("Cereté", "Córdoba"), "Lanceros Boyacá": ("Tunja", "Boyacá"),
    "Cooperamos Tolima": ("Ibagué", "Tolima"), "Real Floridablanca": ("Floridablanca", "Santander"),
    "Santa Rosa de Cabal FC": ("Santa Rosa de Cabal", "Risaralda"), "Fiorentina de Florencia": ("Florencia", "Caquetá"),
    "Deportivo El Cerrito": ("El Cerrito", VALLE),
}
_REGRAS_CRUAS: list[tuple[str, str, int, int]] = [
    (r"independiente (yumbo|valle del cauca|valle)", "Independiente Valle del Cauca", 2026, _T),
    (r"inter( de)? palmira", "Inter de Palmira", 2026, _T),
    # nomes que a Wikipédia deixa com o link inteiro ("Deportivo Unicosta|Deportivo Antioquia"): vale o texto mostrado
    (r"(a|alianza)\.? ?llanos|llanos", "Alianza Llanos", 0, _T), (r"alianza", "Alianza Llanos", 1991, 1991),
    (r"(a|al|alianza)\.? ?petro(lera|elra)?( \(?barrancabermeja\)?)?|alianza p|petrolera|alianza", "Alianza FC", 0, _T),
    (r"academia( bogotana)?", "Girardot FC", 1991, 1995),
    (r"(atl(etico)?\.? )?bello( f\.? ?c\.?| futbol club)?", "Atlético Bello", 0, _T),
    (r"(d|dep|deportivo)\.? ?antioqu[ií]a|antioquia|florida soccer club( \(?medellin\)?)?", "Deportivo Antioquia", 0, _T),
    (r"itagu[ií]( f\.? ?c\.?)?", "Deportivo Antioquia", 1998, 2004), (r"industrial itagu[ií]", "Industrial Itagüí", 0, _T),
    (r"(cd |club deportivo |deportivo )?el c[oó]ndor|c[oó]ndor( real bogota)?", "El Cóndor", 0, _T),
    (r"(chia|club)( fair play(a)?)?( fc)?|fair play|chia fc", "Chía FC", 0, _T),
    (r"(club |deportivo )?armenia", "Deportivo Armenia", 0, _T), (r"(deportes |deportivo )?dinastia( de riosucio)?", "Deportes Dinastía", 0, _T),
    (r"(atletico )?buenaventura", "Atlético Buenaventura", 0, _T),
    (r"(club )?itagu[ií]", "Industrial Itagüí", 1992, 1993), (r"(deportivo )?samarios", "Deportivo Samarios", 0, _T),
    (r"(real )?floridablanca( fc)?", "Real Floridablanca", 0, _T), (r"ferroclub pereira", "Deportivo Pereira", 1998, 1998),
    (r"universidad del valle|univalle( fc)?", "Univalle FC", 0, _T),
    (r"deportivo antioquia florida soccer", "Deportivo Antioquia", 0, _T),
    (r"expreso palmira( fc)?|palmira( fc)?", "Expreso Palmira", 0, 2002),
    (r"palmira( fc)?", "Deportes Palmira", 2003, _T),
    (r"(club deportivo )?(esc(uela)?\.? )?(de futbol )?(carlos |c\.? )?sarmiento( lora)?", "Escuela Carlos Sarmiento Lora", 0, _T),
    (r"univalle( fc)?", "Univalle FC", 0, _T), (r"river( plate)?", "River Plate de Buga", 0, _T),
    (r"cartago( f\.? ?c\.?)?", "Cartago FC", 0, _T), (r"(atletico )?guadalajara( de buga)?", "Atlético Guadalajara de Buga", 0, _T),
    (r"(i\.? |independiente |dimerco )?popay[aá]n|dimerco( real)? popayan", "Dimerco Popayán", 0, 1998),
    (r"atletico popayan|popayan", "Atlético Popayán", 1999, 1999),
    (r"(i\.? |independiente |dimerco )?popay[aá]n|dimerco( real)? popayan", "Dimerco Popayán", 2000, 2004),
    (r"union meta", "Unión Meta", 0, _T), (r"union soacha|soacha", "Pumas de Casanare", 2000, 2002),
    (r"(los )?pumas( de casanare)?( \(?yopal\)?)?", "Pumas de Casanare", 0, _T),
    (r"(cd )?soledad", "Deportivo Soledad", 0, _T), (r"atl(et)?\.? ?barranquilla|barranquilla", "Atlético Barranquilla", 2001, 2002),
    (r"joh+an+( f\.? ?c\.?)?", "Johann FC", 0, _T), (r"real since(le|l)jo|sincelejo", "Real Sincelejo", 0, 2006),
    (r"(atl(etico)?\.? )?cordoba( \(?colombia\)?)?", "Atlético Córdoba de Cereté", 1996, 1999),
    (r"cordoba( fc)?( \(?monteria\)?)?", "Córdoba FC", 2006, 2008),
    (r"lanc[eé]ros( b| boyac[aá]| de boyac[aá]| fair play)?|boyaca", "Lanceros Boyacá", 0, 2001),
    (r"coop(eramos)?\.? tolima|cooperamos", "Cooperamos Tolima", 0, _T), (r"real floridablanca", "Real Floridablanca", 0, _T),
    (r"risaralda( ferroclub)?|(santa rosa( de cabal)?( fc)?|ferroclub)", "Santa Rosa de Cabal FC", 0, 1997),
    (r"fiorentina( de florencia)?", "Fiorentina de Florencia", 0, _T),
    (r"(cd |deportivo )?el cerrito|cerrito", "Deportivo El Cerrito", 0, _T),
    # clubes que já estão na col-1 ou na col-copa
    (r"(dep\.? |d |deportivo |dvo\.? |corporacion de futbol deportivo )?(rionegro|deoportivo rionegro|deporitvo rionegro)",
     "Leones FC", 0, _T), (r"deo?por(it)?vo rionegro", "Leones FC", 0, _T),
    (r"depor( aguablanca| fc| f\.? ?c\.?)?( \(?(cartago|jamundi)\)?| aguablanca( \(?cali\)?)?)?", "Atlético FC de Cali", 0, _T),
    (r"(manpower |bogota )?chic[oó]( fc)?( bogota)?", "Boyacá Chicó", 2001, 2004),
    (r"(boyaca )?patriotas( f\.? ?c\.?)?( \(?tunja\)?)?", "Patriotas Boyacá", 0, _T),
    (r"(cd |seguros )?la equidad", "Internacional de Bogotá", 0, _T),
    (r"academi[aá]( fc)?( \(?bogota\)?)?", "Academia FC", 2003, _T),
    (r"girardot( f\.? ?c\.?| futbol club)?", "Girardot FC", 0, 2009),
    (r"bajo cauca( fc)?( \(?caucasia\)?)?", "Bajo Cauca FC", 0, _T),
    (r"bar+an+quilla( fc)?", "Barranquilla FC", 2005, _T),
    (r"expreso( rojo)?( \(?(cartagena|fusagasuga|zipaquira)\)?| cartagena| sincelejo)?", "Expreso Rojo", 0, _T),
    (r"bogota( fc)?", "Bogotá FC", 2004, _T), (r"valledupar( fc)?", "Valledupar FC", 0, _T),
    (r"real santander( cd)?( \(?(bucaramanga|floridablanca)\)?)?", "Real Santander", 0, _T),
    (r"atletico de la sabana( \(?sincelejo\)?)?", "Atlético de la Sabana", 0, _T),
    (r"centauros villavicencio( \(?popayan\)?)?", "Centauros Villavicencio", 0, _T),
    (r"(atletico )?juventud( girardot| soacha)?", "Juventud Soacha", 0, _T),
    (r"real soacha cundinamarca", "Real Cundinamarca", 0, _T), (r"internacional( f\.? ?c\.?)?", "Internacional de Palmira", 2024, _T),
    (r"llaneros( f\.? ?c\.?)?( \(?villavicencio\)?)?", "Llaneros FC", 0, _T),
    (r"unia?u?t[oó]noma( fc)?( \(?sabanalarga\)?)?|uniatonoma", "Uniautónoma", 0, _T),
    (r"universitario( de)? popayan", "Universitario de Popayán", 0, _T), (r"sucre fc( \(?sincelejo\)?)?", "Sucre FC", 0, _T),
    (r"pacifico( fc)?( \(?buenaventura\)?)?", "Pacífico de Buenaventura", 0, _T), (r"cotulua", "Cortuluá", 0, _T),
    (r"itagu[ií]( f\.? ?c\.?)?", "Águilas Doradas", 2005, _T),
]
# (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano); a primeira que casa vale
REGRAS_2: list[tuple[str, str, int, int]] = _REGRAS_CRUAS
# 2002: a Primera B foi jogada junto com o Torneo Nacional de Reservas; os times B dos clubes da 1ª entram como reservas
RESERVAS_2002 = {"América de Cali", "Deportivo Cali", "Atlético Huila", "Junior de Barranquilla", "Independiente Medellín",
                 "Millonarios", "Atlético Nacional", "Once Caldas", "Deportivo Pereira", "Independiente Santa Fe", "Deportes Tolima",
                 "Cortuluá", "Real Cartagena"}
CLUBES = {**clubes_copa.CLUBES, **CLUBES_2}
assert all(e in CLUBES for _, e, _, _ in REGRAS_2), [e for _, e, _, _ in REGRAS_2 if e not in CLUBES]


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    nome = re.sub(r"\{\{.*$", "", nome).strip()
    nome = re.sub(r"\s*\((\d+(\.\d+)?|\d+,\d+) ?BP\)|\s*\[[^\]]*\]$", "", nome).strip()   # bônus e notas grudados no nome
    nome = nome.split("|")[-1].strip()   # link inteiro da Wikipédia: vale o texto mostrado
    if ano == 2002 and re.search(r"\bB$", nome):   # "Tolima B", "Atlético Nacional B": reservas
        x = clube(nome[:-1].strip(), ano)
        return x if x is None or x.endswith(" (reservas)") else f"{x} (reservas)"
    k = re.sub(r"\s+", " ", chave(nome)).strip()
    k = re.sub(r" f c\b", " fc", re.sub(r" futbol club$", " fc", k))   # "F. C.", "Fútbol Club"
    x = None
    for rx, exib, a0, a1 in REGRAS_2:
        if a0 <= ano <= a1 and re.fullmatch(rx, k):
            x = exib
            break
    else:
        x = clubes_copa.clube(nome, ano)
    if ano == 2002 and x in RESERVAS_2002:
        x = f"{x} (reservas)"
        CLUBES.setdefault(x, CLUBES.get(x[: -len(" (reservas)")], SEM))
    return x
