"""Clubes do 3º nível chileno (chi-3): os da chi-2 (coleta/chi-2/clubes_chi2.py, que já inclui a chi-copa e a chi-1) mais os
que só jogaram o 3º nível (Tercera División, Segunda División Profesional). As regras daqui vêm antes e casam o nome
inteiro, por faixa de anos.

Times reservas de clubes da 1ª ("Colo-Colo B") entram como clube à parte, "<clube> (reservas)", como na chi-2. Nome único no
mundo (plano de coleta): cidade antes; sem cidade, "(Chile)"; conferido com todos os pacotes e o banco.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from collections import ChainMap
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
from rsssf_sul import chave  # noqa: E402

# a chi-2 tem módulos com os mesmos nomes dos daqui: o clubes_chi2 entra pelo caminho do arquivo; a limpeza de módulos dele
# tiraria os daqui em importação (guardados e devolvidos)
_MODS = ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "wiki_tabelas", "conferir", "autores", "campeoes_wiki")
_daqui = {m: sys.modules[m] for m in _MODS if m in sys.modules}
_spec = importlib.util.spec_from_file_location("clubes_chi2", _AQUI.parent / "chi-2" / "clubes_chi2.py")
clubes_chi2 = importlib.util.module_from_spec(_spec)
sys.modules["clubes_chi2"] = clubes_chi2
_spec.loader.exec_module(clubes_chi2)
sys.modules.update(_daqui)
for _p in list(sys.path):
    if Path(_p).name in ("chi-1", "chi-2", "chi-copa"):
        sys.path.remove(_p)
for _m in _MODS:
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
# nome de exibição -> (cidade, estado)
RM, OH, VA, MA, BB = "Metropolitana de Santiago", "O'Higgins", "Valparaíso", "Maule", "Biobío"
# nome de exibição -> (cidade, região): cidade das tabelas da RSSSF ("(Maipú)", "[Colbún]") e das tabelas de participantes
# da Wikipédia em espanhol. Pelas notas da RSSSF e pelos links da Wikipédia: o Atlético Caupolicán virou o Deportes Rengo
# (1984); "Unión Comercio" (1981-1982) linka ao Deportes Santa Cruz; "Deportes Los Náuticos" (1991), ao Naval de
# Talcahuano; "Frutilinares" (1993), ao Deportes Linares; "Real Valdivia" (1993), ao Deportes Valdivia
CLUBES_3: dict[str, tuple[str, str]] = {
    "Atlético Molina": ("Molina", MA), "Cultural Doñihue": ("Doñihue", OH), "Grand Prix (Chile)": ("Maipú", RM),
    "Liceo de Curicó": ("Curicó", MA), "Deportes Maipo": ("Buin", RM), "Deportes Parral": ("Parral", MA),
    "Deportivo Peumo": ("Peumo", OH), "Talca Nacional": ("San Clemente", MA), "Deportes Teno": ("Teno", MA),
    "Unión Llay-Llay": ("Llay-Llay", VA), "Comercio de Llay-Llay": ("Llay-Llay", VA), "Campos de Batalla": ("Maipú", RM),
    "Textil Tomé": ("Tomé", BB), "Deportes Puente Alto": ("Puente Alto", RM), "Municipal Talagante": ("Talagante", RM),
    "Sportivo Cartagena": ("Cartagena", VA), "Chilectra": ("Santiago", RM), "Juventud Chépica": ("Chépica", OH),
    "San Antonio Atlético": ("San Antonio", VA), "Goodyear (Chile)": ("Maipú", RM), "Juventud Ferro": ("Chimbarongo", OH),
    "Juventud O'Higgins": ("Curacaví", RM), "Deportes Gasco": ("Estación Central", RM),
    "Estudiantes de Quilpué": ("Quilpué", VA), "Deportes LAN Chile": ("Cerrillos", RM),
    "Municipal Las Condes": ("Las Condes", RM), "Comercial Temuco": ("Temuco", "Araucanía"),
    "Deportes La Unión": ("La Unión", "Los Ríos"), "Deportes Rahue": ("Osorno", "Los Lagos"),
    "Compañía de Teléfonos": ("Pedro Aguirre Cerda", RM), "Unión Veterana": ("Peumo", OH),
    "Cóndor de San Antonio": ("San Antonio", VA), "Provincial Valdivia": ("Valdivia", "Los Ríos"),
    "Universitario de Temuco": ("Temuco", "Araucanía"), "Chiprodal": ("Graneros", OH),
    "Deportivo Flecha de La Ligua": ("La Ligua", VA), "Mulchén Unido": ("Mulchén", BB), "Cultural Orocoipo": ("", ""),
    "Unión Municipal La Florida": ("La Florida", RM),
    "Universidad San Sebastián": ("Concepción", BB), "Valle del Elqui": ("Vicuña", "Coquimbo"),
    "Deportes Las Ánimas": ("Valdivia", "Los Ríos"), "Deportes La Ligua": ("La Ligua", VA), "Deportes Lota": ("Lota", BB),
    "Deportes San Bernardo": ("San Bernardo", RM), "Estrella de Chile": ("", ""), "Hosanna de La Pintana": ("La Pintana", RM),
    "Regional Valdivia": ("Valdivia", "Los Ríos"), "Unión Comercial (Chile)": ("", ""), "UDE Temuco": ("Temuco", "Araucanía"),
    "CTI (Chile)": ("", ""), "Deportes San Clemente": ("San Clemente", MA), "Municipal Limache": ("Limache", VA),
    "Unión San Vicente de Tagua Tagua": ("San Vicente de Tagua Tagua", OH), "Sol (Chile)": ("", ""), "Manuela Figueroa": ("", ""),
    "Municipal Nogales": ("El Melón", VA), "Academia Santa Inés": ("", ""), "Cristo Salva CV": ("Santiago", RM),
    "Los Cóndores (Colbún)": ("Colbún", MA), "Selección Palestina (Chile)": ("Santiago", RM), "Universidad UNIACC": ("Santiago", RM),
    "Luis Musrri": ("Mallarauco", RM), "Municipal Ñuñoa": ("Ñuñoa", RM), "Rengo Unido": ("Rengo", OH),
    "Santa Fe (Recoleta)": ("Recoleta", RM), "Unión Flor Star": ("Puchuncaví", VA),
    "Deportes Pehuenche": ("San Clemente", MA), "Deportes Brasil (Putaendo)": ("Putaendo", VA), "Deportivo Arellano": ("Santiago", RM),
    "Instituto Nacional (Chile)": ("Santiago", RM), "Cooferro": ("Mejillones", "Antofagasta"),
    "Deportes Arauco": ("Arauco", BB), "Graneros Unido": ("Graneros", OH), "Municipal Alto Hospicio": ("Alto Hospicio", "Tarapacá"),
    "Rayos del Pacífico": ("Algarrobo", VA), "Universidad Arturo Prat": ("Iquique", "Tarapacá"),
    "Universidad de Tarapacá": ("Arica", "Arica y Parinacota"), "Provincial Temuco": ("Temuco", "Araucanía"),
    "Deportivo Maipo Quilicura": ("Quilicura", RM), "Atlético Colina": ("Colina", RM),
    # CHI3-014 (25/12/2026): o U.D. Ferroviarios de Victoria (Araucanía), do grupo Sul de 2000 e 2001 (RSSSF chile00:1350,
    # "U.D. Ferroviarios - Victoria"; chile01: "Ferroviarios (V)"), à parte do Ferroviarios de Santiago (grupo Norte de 2000)
    "Ferroviarios de Victoria": ("Victoria", "Araucanía"),
    # CHI3-006 (parte 3b, 25/12/2026): o "Arturo Prat" da Tercera de 1995 a 1998 é o C.D. Arturo Prat de Hualañé (Maule),
    # que subiu da Cuarta em 1994 (RSSSF chile94:910, "PROMOTED TO 3 DIVISION: Luis Matte Larrain, Arturo Prat"; es_1995,
    # "[[Club Deportivo Arturo Prat (Hualañé)|Arturo Prat]]"; es_1995 a es_1998, "Arturo Prat de Hualañe", [[Hualañé]]) e caiu
    # em 1998 (ficha es_1998, "descendidos"); joga o grupo Colchagua/Centro-Sul, não o do extremo sul. Antes caía no Arturo
    # Prat de Punta Arenas da chi-copa (Magallanes), outro clube
    "Arturo Prat de Hualañé": ("Hualañé", MA),
    # CHI3-005 (parte 3b): clubes das tabelas de 1997 e 1998 (só pontos na RSSSF, que a classificação lê desde a parte 3b);
    # cidade pelas tabelas de participantes de es_1997 e es_1998 (nenhum no banco nem nos pacotes)
    "Malloco Atlético": ("Malloco", RM), "Arsenal de Recoleta": ("Recoleta", RM), "Deportivo Polpaico": ("Polpaico", RM),
    "Juventud 2000": ("Curicó", MA),
}
# D-Los Andes (Guilherme, 26/12/2026, opção A): o "Deportes Los Andes" da Tercera de 1993 a 1997 é o Trasandino de Los
# Andes com o nome da época (es_1998, nota da tabela de participantes: "Deportes Los Andes cambió su nombre a Trasandino de
# Los Andes"): um cadastro só, o Trasandino da chi-1; os nomes de cada época ficam no nomes_fonte do clubes.csv
REGRAS_3: list[tuple[str, str, int, int]] = [
    # times da 1ª divisão escritos sem o "B" na Tercera (1999-2001: "Colo Colo Junior", "Stgo. Wanderers", "U. Católica",
    # "O'Higgins", no mesmo ano em que o time principal jogava a 1ª, conferido no pacote da chi-1): são os times B
    (r"colo colo( junior| j)?", "Colo Colo (reservas)", 1981, 2011),
    (r"(stgo|santiago|s) wanders?|(stgo|santiago|s) wanderers", "Santiago Wanderers (reservas)", 1981, 2011),
    (r"(u|univ|universidad) catolica", "Universidad Católica (reservas)", 1981, 2011),
    (r"o ?higgins", "O'Higgins (reservas)", 1981, 2011),
    (r"atletico caupolican", "Deportes Rengo", 0, _T), (r"atletico molina", "Atlético Molina", 0, _T),
    (r"cultural donihue", "Cultural Doñihue", 0, _T), (r"grand prix", "Grand Prix (Chile)", 0, _T),
    (r"liceo", "Liceo de Curicó", 1980, 1983), (r"lautaro", "Lautaro de Buin", 0, _T),
    (r"(deportes |deportivo )?maipo", "Deportes Maipo", 0, _T), (r"(deportes )?parral", "Deportes Parral", 0, _T),
    (r"(deportivo )?peumo", "Deportivo Peumo", 0, _T), (r"talca nacional", "Talca Nacional", 0, _T),
    (r"(deportes )?teno", "Deportes Teno", 0, _T), (r"union comercio", "Deportes Santa Cruz", 0, _T),
    (r"union llay llay", "Unión Llay-Llay", 0, _T), (r"comercio( de)? llay llay", "Comercio de Llay-Llay", 0, _T),
    (r"campos de batalla", "Campos de Batalla", 0, _T),
    (r"(deportes )?con ?con nationa?l( s a| sa)?|deportes con ?con( s a| sa)?", "Concón Nacional", 0, _T),
    (r"textil tome", "Textil Tomé", 0, _T), (r"deportes puente alto", "Deportes Puente Alto", 0, _T),
    (r"municipal talagante", "Municipal Talagante", 0, _T), (r"sportivo cartagena", "Sportivo Cartagena", 0, _T),
    (r"chilectra", "Chilectra", 0, _T), (r"juventud chepica", "Juventud Chépica", 0, _T),
    (r"san antonio atletico", "San Antonio Atlético", 0, _T), (r"(deportes )?good ?year", "Goodyear (Chile)", 0, _T),
    (r"juventud ferro", "Juventud Ferro", 0, _T), (r"jue?ventud o ?higgins", "Juventud O'Higgins", 0, _T),
    (r"deportes gasco", "Deportes Gasco", 0, _T), (r"estudiantes de quilpue", "Estudiantes de Quilpué", 0, _T),
    (r"deportes lan chile", "Deportes LAN Chile", 0, _T), (r"municipal las condes", "Municipal Las Condes", 0, _T),
    (r"(lo |deportes )?barnechea", "Deportes Barnechea", 0, _T), (r"comercial temuco", "Comercial Temuco", 0, _T),
    (r"deportes la union", "Deportes La Unión", 0, _T), (r"deportes rahue", "Deportes Rahue", 0, _T),
    (r"(cia|compania) de telefonos", "Compañía de Teléfonos", 0, _T), (r"union veterana", "Unión Veterana", 0, _T),
    (r"condor san antonio", "Cóndor de San Antonio", 0, _T), (r"deportes los nauticos", "Naval de Talcahuano", 0, _T),
    (r"provincial valdivia", "Provincial Valdivia", 0, _T), (r"real valdivia", "Deportes Valdivia", 0, _T),
    (r"universitario de temuco", "Universitario de Temuco", 0, _T), (r"chiprodal", "Chiprodal", 0, _T),
    (r"deportivo flecha", "Deportivo Flecha de La Ligua", 1980, _T), (r"mulchen unido", "Mulchén Unido", 0, _T),
    (r"cultural orocoipo", "Cultural Orocoipo", 0, _T), (r"(deportes )?los andes", "Trasandino", 0, _T),
    (r"frutilinares", "Deportes Linares", 0, _T), (r"union municipal la florida", "Unión Municipal La Florida", 0, _T),
    (r"(universidad|union) san sebastian", "Universidad San Sebastián", 0, _T),
    (r"(vicuna|valle del) elqui", "Valle del Elqui", 0, _T), (r"(deportes )?las animas( valdivia)?", "Deportes Las Ánimas", 0, _T),
    (r"deportes la ligua", "Deportes La Ligua", 0, _T), (r"deportes lota", "Deportes Lota", 0, _T),
    (r"(deportes san bernardo|san bernardo deportes)", "Deportes San Bernardo", 0, _T),
    (r"estrella de chile", "Estrella de Chile", 0, _T), (r"hoss?ann?a", "Hosanna de La Pintana", 0, _T), (r"(reg|regional) valdivia", "Regional Valdivia", 0, _T),
    (r"(santa|sta) maria( de)? los angeles|santa maria", "Unión Santa María", 0, _T),
    (r"(union|u) comercial", "Unión Comercial (Chile)", 0, _T), (r"ude temuco", "UDE Temuco", 0, _T),
    (r"green cross", "UDE Temuco", 1990, 2010),   # RSSSF 2000: "UDE Temuco [aka Green Cross]"
    (r"c ?t ?i", "CTI (Chile)", 0, _T), (r"constitucion", "Constitución Unido", 1990, _T),
    (r"(deportes )?iberia", "Iberia", 0, _T), (r"(deportes )?s ?an clemente|deportes s clemente", "Deportes San Clemente", 0, _T),
    (r"ferrovarios v|u d ferroviarios|ferroviarios v", "Ferroviarios de Victoria", 1999, 2002),   # CHI3-014
    (r"ferrovarios", "Ferroviarios", 0, _T),   # (o "Ferrovarios" do grupo Norte de 2000 é o de Santiago)
    (r"tricolor( de)? paine", "Tricolor Municipal", 0, _T),   # 1993, ficha "descendidos": o Tricolor Municipal de Paine
    (r"municipal limache", "Municipal Limache", 0, _T), (r"(union )?san vicente", "Unión San Vicente de Tagua Tagua", 0, _T),
    (r"sol( s a| sa)?", "Sol (Chile)", 0, _T), (r"lota schwager", "Lota Schwager", 0, _T),
    (r"(manuela|m) figueroa", "Manuela Figueroa", 0, _T),
    (r"(manicipal|municipal) noga?ll?es( melon)?", "Municipal Nogales", 0, _T),
    # D-200 A (23/12/2026; CHI3-015): o Unión Santa Cruz (1983-1997 e 2001-2002) é o Deportes Santa Cruz
    (r"santa cruz", "Deportes Santa Cruz", 1990, 2007), (r"academia santa ines", "Academia Santa Inés", 0, _T),
    (r"colchagua( c d| cd)?", "Colchagua", 0, _T), (r"cristo salva( c v| cv)?", "Cristo Salva CV", 0, _T),
    (r"malleco", "Malleco Unido", 0, _T), (r"los condores", "Los Cóndores (Colbún)", 0, _T),
    (r"provi?n?cial curico unido", "Curicó Unido", 0, _T), (r"seleccion( de)? palestina", "Selección Palestina (Chile)", 0, _T),
    (r"(universidad )?uniacc", "Universidad UNIACC", 0, _T), (r"consi?titucion unido|consitucion unido", "Constitución Unido", 0, _T),
    (r"luis musrri", "Luis Musrri", 0, _T), (r"(municipal|cm|corporacion municipal|corporacion mpal) nunoa", "Municipal Ñuñoa", 0, _T),
    (r"rengo unido", "Rengo Unido", 0, _T), (r"santa fe", "Santa Fe (Recoleta)", 0, _T),
    (r"union flor star", "Unión Flor Star", 0, _T), (r"(deportes |deportes internacional )?pehuenche", "Deportes Pehuenche", 0, _T),
    (r"(deportes|deportivo) brasil", "Deportes Brasil (Putaendo)", 0, _T), (r"(deportes |deportivo )?arellano", "Deportivo Arellano", 0, _T),
    (r"ins?tituto nacional", "Instituto Nacional (Chile)", 0, _T), (r"cooferro", "Cooferro", 0, _T),
    (r"(deportes|deportivo) arauco", "Deportes Arauco", 0, _T), (r"(deportes|deportivo) ormazabal", "Deportivo Ormazábal", 0, _T),
    (r"graneros? unido", "Graneros Unido", 0, _T), (r"municipal alto hospicio", "Municipal Alto Hospicio", 0, _T),
    (r"rayos? del pacifico", "Rayos del Pacífico", 0, _T), (r"(universidad|u) arturo prat", "Universidad Arturo Prat", 0, _T),
    # CHI3-006 (parte 3b): 1990-2002, o de Hualañé; 2005-2008, o "Arturo Prat" da zona Norte da RSSSF (chile07:3154-3199,
    # com Alto Hospicio, Tocopilla e San Marcos) é a Universidad Arturo Prat de Iquique, 2º do grupo Norte na mesma página
    (r"arturo prat( de)?( hualane)?", "Arturo Prat de Hualañé", 1990, 2002), (r"arturo prat", "Universidad Arturo Prat", 2005, 2008),
    # CHI3-005 (parte 3b): grafias curtas das tabelas de 1997 e 1998 da RSSSF (es_1997 e es_1998: "Unión Municipal de La
    # Florida", "Universidad San Sebastián", "Deportes Lota" de Coronel, "Arsenal" de Recoleta, "Deportivo Polpaico")
    (r"union municipal( de)?( la florida)?", "Unión Municipal La Florida", 1990, 2002),
    (r"san sebastian", "Universidad San Sebastián", 1990, 2002), (r"lota", "Deportes Lota", 1990, 2002),
    (r"malloco atletico", "Malloco Atlético", 0, _T), (r"arsenal( de recoleta)?", "Arsenal de Recoleta", 1990, 2002),
    (r"(deportivo |deportes )?polpaico", "Deportivo Polpaico", 0, _T), (r"juventud 2000", "Juventud 2000", 0, _T),
    # o "San Bernardo Unido" das tabelas de 1997 e 1998 da RSSSF é o Deportes San Bernardo (es_1996 a es_1998: "Deportes San
    # Bernardo", o mesmo clube que sobe em 1996); o San Bernardo Unido da chi-copa (2022) é outro, mais novo
    (r"san bernardo unido", "Deportes San Bernardo", 1990, 2002),
    (r"(universidad|u)( de)? tarapaca", "Universidad de Tarapacá", 0, _T), (r"cabildo agc", "AGC Provincial", 0, _T),
    (r"municipal pozo almonte", "Municipal Pozo Almonte", 0, _T), (r"provincial temuco", "Provincial Temuco", 0, _T),
    (r"equipo penalolen", "Peñalolén", 0, _T), (r"d?deportivo maipo quilicura", "Deportivo Maipo Quilicura", 0, _T),
    (r"(deportes )?(la )?pintana", "Municipal La Pintana", 2010, _T), (r"ind(ependiente)? cauquenes", "Independiente de Cauquenes", 0, _T),
    (r"atletico colina", "Atlético Colina", 0, _T), (r"(santiago|stgo) wanders?", "Santiago Wanderers", 0, _T),
    (r"general velasquez", "General Velásquez", 0, _T), (r"municipal la pintana", "Municipal La Pintana", 0, _T),
    (r"curico unido", "Curicó Unido", 0, _T), (r"san antonio( unido)?", "San Antonio Unido", 0, _T),
    (r"quintero unido", "Quintero Unido", 0, _T), (r"malleco unido", "Malleco Unido", 0, _T),
    (r"deportes copiapo( s a| sa)?|(deportivo )?copiapo( s a| sa)?", "Deportes Copiapó", 0, _T),
]
CLUBES = ChainMap(CLUBES_3, clubes_chi2.CLUBES)
for _x in ("Colo Colo", "Santiago Wanderers", "Universidad Católica", "O'Higgins"):
    CLUBES_3.setdefault(f"{_x} (reservas)", CLUBES[_x])
assert all(e in CLUBES for _, e, _, _ in REGRAS_3), [e for _, e, _, _ in REGRAS_3 if e not in CLUBES]
_RESERVA = clubes_chi2._RESERVA


# abreviações da RSSSF, palavra a palavra na chave ("Dep. Maipo", "Mun. Las Condes", "G. Velásquez", "Curicó U", "L. Schwager")
_ABREV = {"dep": "deportes", "dvo": "deportivo", "mun": "municipal", "munic": "municipal", "mpal": "municipal",
          "m": "municipal", "prov": "provincial", "reg": "regional", "g": "general", "gen": "general", "gral": "general",
          "stgo": "santiago", "sta": "santa", "univ": "universidad", "juv": "juventud", "l": "lota", "v": "valle"}


def _expande(k: str) -> list[str]:
    """Chaves alternativas: as abreviações por extenso; "U" no fim = "Unido"; no começo, "Unión" ou "Universidad"."""
    w = k.split()
    if not w:
        return []
    w = [_ABREV.get(x, x) for x in w]
    if len(w) > 1 and w[-1] == "u":
        w[-1] = "unido"
    if w[-1] in ("sa",) or w[-2:] == ["s", "a"]:
        w = w[:-2] if w[-2:] == ["s", "a"] else w[:-1]
    saida = [" ".join(w)]
    if w and w[0] == "u":
        saida = [" ".join(["union"] + w[1:]), " ".join(["universidad"] + w[1:])]
    return saida


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    limpo = re.sub(r"\{\{.*$", "", nome).strip()
    limpo = re.sub(r"\s*\[[^\]]*\]$", "", limpo).strip()
    limpo = limpo.strip("|").split("|")[-1].strip()
    limpo = re.sub(r"\s*\((?:C|[*#\s]+)\)|[*#+´]+$", "", limpo).strip()
    limpo = re.sub(r"\s+[*#+]+\s*$", "", limpo).strip()
    if m := _RESERVA.match(limpo):
        x = clube(m.group(1), ano)
        if x is None:
            return None
        x = x if x.endswith(" (reservas)") else f"{x} (reservas)"
        CLUBES_3.setdefault(x, CLUBES.get(x[: -len(" (reservas)")], SEM))
        return x
    sem_cidade = re.sub(r"\s*\([^)]*\)$", "", limpo).strip()
    for k in dict.fromkeys((re.sub(r"\s+", " ", chave(limpo)).strip(), re.sub(r"\s+", " ", chave(sem_cidade)).strip())):
        k = re.sub(r" ([fsc]) c$", r" \1c", k)
        for rx, exib, a0, a1 in REGRAS_3:
            if a0 <= ano <= a1 and re.fullmatch(rx, k):
                return exib
    x = clubes_chi2.clube(limpo, ano)
    if x:
        return x
    # chi-3: a mesma busca com as abreviações por extenso
    for k0 in _expande(re.sub(r"\s+", " ", chave(sem_cidade)).strip()):
        for rx, exib, a0, a1 in REGRAS_3:
            if a0 <= ano <= a1 and re.fullmatch(rx, k0):
                return exib
        if x := clubes_chi2.clube(k0, ano):
            return x
    return None
