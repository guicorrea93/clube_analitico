"""Clubes da 2ª divisão boliviana (bol-2): as regras daqui vêm antes das da 1ª divisão (coleta/bol-1/clubes_bol.py), que
valem para os clubes que já estão nela. Casam o nome inteiro, por faixa de anos: primeiro com o que vem entre parênteses
("Universitario (Tarija)", "Municipal Potosí (Potosí)", a cidade ou o departamento da RSSSF), depois sem ele.

A Copa Simón Bolívar junta os campeões departamentais: muitos clubes de nome igual em departamentos diferentes
("Universitario", "Municipal", "Libertad", "Primero de Mayo", "Stormers"). Quando a página escreve só o nome, o leitor põe
o departamento pelo grupo ou pela fase (CONTEXTO, abaixo) ou pela nota da tabela ("[Tarija]"). As regras da bol-1 casam
por prefixo e mandavam esses nomes para o clube da 1ª divisão ("Municipal Braniff" -> Municipal de La Paz): as daqui
cobrem todos eles.

Times reservas de clubes da 1ª ("Bolívar B") entram como clube à parte, "<clube> (reservas)", como nas outras 2ªs
divisões. Nome único no mundo (plano de coleta): cidade antes; sem cidade, o departamento; conferido com todos os pacotes
e o banco. Cidade e departamento: as tabelas de clubes das páginas da Wikipédia em espanhol (2011/12 em diante) e as
notas da RSSSF ("(Beni)", "[Tarija]"); sem fonte para a cidade, só o departamento.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(_AQUI.parent / "bol-1"))
import clubes_bol  # noqa: E402
from rsssf_sul import chave  # noqa: E402

# a pasta da bol-1 no sys.path: os nomes de módulo (edicoes, explicacoes, ler_rsssf...) coincidem com os da bol-2; sai
while str(_AQUI.parent / "bol-1") in sys.path:
    sys.path.remove(str(_AQUI.parent / "bol-1"))
for _m in ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "conferir", "autores"):
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
BE, PA, LP, OR, CB, CH, PT, TJ, SC = ("Beni", "Pando", "La Paz", "Oruro", "Cochabamba", "Chuquisaca", "Potosí", "Tarija",
                                      "Santa Cruz")
_SCZ = "Santa Cruz de la Sierra"
# nome de exibição -> (cidade, departamento)
CLUBES_2: dict[str, tuple[str, str]] = {
    # Beni
    "Primero de Mayo de Trinidad": ("Trinidad", BE), "Municipal de Beni": ("Trinidad", BE),
    "PSJ La Palmera": ("Trinidad", BE), "Huracán de Trinidad": ("Trinidad", BE), "Perequije": ("", BE),
    "Pedro Marbán": ("", BE), "Alianza Beni": ("Trinidad", BE), "Germán Busch": ("", BE),
    "The Strongest Guayaramerín": ("Guayaramerín", BE), "Atlético del Beni": ("", BE), "Deportivo A y B": ("", BE),
    "Deportivo Kivón": ("Trinidad", BE), "San Lorenzo del Beni": ("Trinidad", BE), "Los Almendros": ("Riberalta", BE),
    "San Joaquín Gota de Oro": ("Guayaramerín", BE), "3 de Febrero de Riberalta": ("Riberalta", BE),
    "Atlético San Borja": ("San Borja", BE), "Naval Mamoré": ("", BE), "Deportivo Bor": ("", BE), "Villa Real Sociedad": ("", BE),
    # Pando
    "Cobija FC": ("Cobija", PA), "Oriente Agropecuario": ("", PA), "Porvenir de Cobija": ("Cobija", PA),
    "Escuela Félix Antequera": ("Cobija", PA), "Veracruz de Cobija": ("Cobija", PA), "Paraíso de Pando": ("", PA),
    "27 de Mayo de Pando": ("", PA), "Miraflores de Cobija": ("Cobija", PA), "Mariscal Sucre de Cobija": ("Cobija", PA),
    "Moto Club de Cobija": ("Cobija", PA), "Real Mapajo": ("Cobija", PA), "Libertad de Cobija": ("Cobija", PA),
    "Chaco FC Pando": ("Cobija", PA), "Gatty Ribeiro": ("Cobija", PA), "Municipalidad de Porvenir": ("Porvenir", PA),
    "Astros de Pando": ("", PA), "Filadelfia de Pando": ("", PA), "Deportivo El Sena": ("El Sena", PA),
    "Noroeste Santa Nelly": ("", PA), "Vendaval Porvenir": ("Porvenir", PA),
    # La Paz
    "Deportivo Zuraca": ("La Paz", LP), "Atlético González": ("La Paz", LP), "Fraternidad Tigres": ("La Paz", LP),
    "Deportivo FATIC": ("El Alto", LP), "Hiska Nacional": ("La Paz", LP), "Huayna Potosí Palcoco": ("Pucarani", LP),
    "Virgen de Chijipata": ("Laja", LP), "Achocalla": ("Achocalla", LP), "GAM Sica Sica": ("Sica Sica", LP),
    "Municipal Pucarani": ("Pucarani", LP), "Sporting Coroico": ("Coroico", LP), "Liga Deportiva El Tejar": ("La Paz", LP),
    "26 de Febrero": ("", LP), "Torrez El Alto": ("El Alto", LP), "Ingenio Fútbol": ("", LP),
    "Ramiro Castillo": ("El Alto", LP),
    # Oruro
    "Estudiantes Frontanilla": ("Oruro", OR), "Atlético La Joya": ("", OR), "Deportivo Huachacalla": ("Huachacalla", OR),
    "Deportivo Cristal": ("Oruro", OR), "Empresa Minera Huanuni": ("Huanuni", OR), "Deportivo Escara": ("Escara", OR),
    "San José es Oruro": ("Caracollo", OR),   # BOL2-013: 2021, não é o Club San José da 1ª divisão
    "SUR-CAR": ("Oruro", OR), "Deportivo Shalón": ("Oruro", OR), "AMDECAR": ("Soracachi", OR),
    "Cooperativa Minera Poopó": ("Poopó", OR), "AFIZ": ("", OR), "22 de Octubre de Caracollo": ("Caracollo", OR),
    "Guadalajara Qaqachaka": ("", OR), "Deportivo Kala": ("Oruro", OR), "Municipal Bolívar Antequera": ("Antequera", OR),
    "Unión Huayllamarca": ("Huayllamarca", OR),
    # Cochabamba
    # BOL3-002 (23/12/2026): a Escuela de Fútbol Enrique Happ é da cidade de Cochabamba (Wikipédia em espanhol; Copa Simón
    # Bolívar 1989, 1991 e 1992); o Real Trópico de Entre Ríos comprou a franquia em 2012 (Copa Bolivia 2012) e jogou com o
    # nome "Enrique Happ" (2012/13: "ahora tiene su sede en Entre Ríos"; 2023 e 2024: "Enrique Happ del Trópico"): outro
    # clube pela D-29 a 2
    "Enrique Happ": ("Cochabamba", CB), "Real Trópico": ("Entre Ríos", CB), "Atlético Independiente de Cochabamba": ("Cochabamba", CB), "Esparta": ("Cochabamba", CB),
    "Cala Cala": ("Cochabamba", CB), "Real Cochabamba": ("Cochabamba", CB), "Universitario de Cochabamba": ("Cochabamba", CB),
    "Nueva Cliza": ("Cliza", CB), "Municipal Tiquipaya": ("Tiquipaya", CB), "Cochabamba FC": ("Cochabamba", CB),
    "Real Mizque": ("Mizque", CB), "Israel University": ("Cochabamba", CB), "Pasión Celeste": ("Cochabamba", CB),
    "Arauco Prado": ("Cochabamba", CB), "Millonarios de Cochabamba": ("", CB), "Amanecer": ("", CB),
    "Olympic de Cochabamba": ("", CB), "Mi Llajta": ("", CB), "Deportivo Tigres": ("", CB),
    # Chuquisaca
    "Fancesa": ("Sucre", CH), "Guaraní de Sucre": ("Sucre", CH), "Juventud Sucrense": ("Sucre", CH),
    "Deportivo Alemán de Chuquisaca": ("Villa Serrano", CH), "Atlético Sucre": ("Sucre", CH), "Nacional Sucre": ("Sucre", CH),
    "Mojocoya FC": ("Mojocoya", CH), "Morro Municipal": ("Sucre", CH), "Real Candúa": ("Monteagudo", CH),
    "Real Monteagudo": ("Monteagudo", CH), "Independiente de Camargo": ("Camargo", CH),
    "Atlético La U de Padilla": ("Padilla", CH), "Atlético Juniors de Yotala": ("Yotala", CH),
    "Flamengo de Sucre": ("Sucre", CH), "Tomina Lions": ("Tomina", CH), "Impacto Deportivo": ("", CH),
    "Kh'arapanzas": ("", CH),
    # Potosí
    "Municipal de Potosí": ("Potosí", PT), "Stormers San Lorenzo": ("Catavi", PT), "Rosario Central de Llallagua": ("Llallagua", PT),
    "Sol Radiante": ("Llallagua", PT), "23 de Marzo": ("Llallagua", PT), "Huracán de Tupiza": ("Tupiza", PT),
    "América de Villazón": ("Villazón", PT), "Atlético Real Villazón": ("Villazón", PT), "Deportivo Cervecería": ("Potosí", PT),
    "Río San Juan Humi": ("", PT), "Luis Pavía": ("", PT), "Highland Players": ("", PT),
    "Atlético Minero Amayapampa": ("Amayapampa", PT), "Juan Aurich de Potosí": ("", PT), "Mineros Potosí": ("Potosí", PT),
    "Emilio Alave": ("Potosí", PT), "Ferrocarril Palmeiras": ("Potosí", PT), "Interfi": ("", PT),
    "Chocorosi": ("", PT),
    # Tarija
    "Universitario de Tarija": ("Tarija", TJ), "García Agreda": ("Tarija", TJ), "Royal Obrero": ("", TJ), "Entel": ("", TJ),
    "Atlético Bermejo": ("Bermejo", TJ), "Comercio Bermejo": ("Bermejo", TJ), "Real Charcas Petrolero": ("", TJ),
    "Municipalidad de Yacuiba": ("Yacuiba", TJ), "Olimpia Chaco Petrolero": ("", TJ), "Quebracho": ("Villa Montes", TJ),
    "Chapaquito Nacional SENAC": ("Tarija", TJ), "Nacional La Pampa": ("", TJ), "Deportivo Fortaleza": ("Yacuiba", TJ),
    "Municipal de Tarija": ("Tarija", TJ), "Pumas Chapacos": ("", TJ), "Bilbao Rioja": ("", TJ),
    "San Martín de Yacuiba": ("Yacuiba", TJ), "Unión Tarija": ("Tarija", TJ), "Avilés Industrial": ("Tarija", TJ),
    "Juventud Unida de Yacuiba": ("Yacuiba", TJ),
    # Santa Cruz
    "Libertad de Santa Cruz": (_SCZ, SC), "Municipal Braniff": (_SCZ, SC), "Deportivo Cooper": (_SCZ, SC),
    "Universidad Cruceña": (_SCZ, SC), "Calleja": (_SCZ, SC), "Real América": ("Warnes", SC), "Torre Fuerte": (_SCZ, SC),
    "Ciudad Nueva Santa Cruz": ("Warnes", SC), "Deportivo Nueva Santa Cruz": ("", SC), "24 de Septiembre": (_SCZ, SC),
    "River 66": ("San Julián", SC), "Argentinos Juniors de Santa Cruz": (_SCZ, SC), "Atlético Warnes": ("Warnes", SC),
    "Satélite Norte": ("Warnes", SC), "El Torno FC": ("El Torno", SC), "Integración del Norte San Juan": ("", SC),
    "Virginia USC": ("", SC), "Esperanza de Santa Cruz": ("", SC), "Los Ángeles de Cotoca": ("Cotoca", SC),
    "Deportivo JUVA": ("", ""), "Academia FC de Santa Cruz": ("", SC), "Atlético Juniors de Santa Cruz": ("", SC), "Ferroviario de Santa Cruz": (_SCZ, SC),
    "JV Mariscal": ("", ""),
}
_U = r"univ(ersitario|ersitário)?\.?( de| del)?"
# (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano); a primeira que casa vale. A chave pode trazer
# o que vinha entre parênteses ("universitario tarija")
REGRAS_2: list[tuple[str, str, int, int]] = [
    # Universitarios: o departamento no nome ou entre parênteses (a sigla da universidade também: UAP, UAB, USFX)
    (rf"{_U} (beni|trinidad|b|uab)", "Universitario de Beni", 1900, _T),
    (rf"{_U} (pando|pd|uap)", "Universitario de Pando", 1900, _T),
    (r"universitario p", "Universitario de Pando", 2009, 2009),   # 2009: "Universitario-P" no grupo C (Beni e Pando)
    (rf"{_U} (tarija|t)", "Universitario de Tarija", 1900, _T),
    (rf"{_U} (cochabamba|c|san simon)", "Universitario de Cochabamba", 1900, _T),
    (rf"{_U} (potosi|pt)", "Universitario de Potosí", 1900, _T),
    (rf"{_U} vinto", "Universitario de Vinto", 1900, _T),
    (rf"{_U} (sucre|usfx|s f x ch|sfxch|san francisco xavier|chuquisaca)", "Universitario de Sucre", 1900, _T),
    (r"universidad( santa cruz| sc| grm| cruc?[ez]?ena)?", "Universidad Cruceña", 1980, _T),   # (o vice de 1996, "Universidad")
    (r"universidad catolica", "Universidad Católica (Bolívia)", 1980, _T),   # vice de 1992, sem cidade na lista
    (r"(atletico )?univ(ersidad)?( de| la)? (u )?padilla|atletico la u de padilla", "Atlético La U de Padilla", 2000, _T),
    # Municipales
    (r"municipal (la paz)", "Municipal de La Paz", 1900, _T),
    (r"municipal( potosi)? potosi|municipal potosi", "Municipal de Potosí", 1900, _T),
    (r"municipal braniff( (santa|sabta) cruz)?", "Municipal Braniff", 1900, _T),
    (r"municipal beni|municipal (de )?beni", "Municipal de Beni", 1900, _T),
    (r"(municipal|mpal) real mamore", "Real Mamoré", 1900, _T),
    (r"(deportivo )?(municipal|mun)( de)? tarija|municipal tarija", "Municipal de Tarija", 1900, _T),
    (r"(club )?((municipal|mun) )?tiquipaya( f ?c)?", "Municipal Tiquipaya", 1900, _T),
    (r"municipal colcapirhua|colcapirhua", "Municipal Colcapirhua", 1900, _T),
    (r"deportivo municipal", "Municipal de Tarija", 2023, 2023),   # 2023: o "Deportivo Municipal" do grupo 9 (Tarija)
    (r"(municipal|deportivo|c d|cd) pucarani|pucarani", "Municipal Pucarani", 1900, _T),
    (r"(club deportivo )?municipal challapata", "Municipal Challapata", 1900, _T),
    (r"(mun|municipal) bolivar antequera", "Municipal Bolívar Antequera", 1900, _T),
    (r"municipalidad( de)? yacuiba|municipalidad", "Municipalidad de Yacuiba", 2011, _T),
    (r"municipalidad( de)? porvenir", "Municipalidad de Porvenir", 1900, _T),
    (r"(club atletico )?morro municipal", "Morro Municipal", 1900, _T),
    # Primero de Mayo (na 2ª divisão, o de Trinidad)
    (r"(primero|primeiro|1o?|1º) de mayo( f ?c| beni)?", "Primero de Mayo de Trinidad", 1998, _T),
    # Libertad
    (r"libertad (santa cruz)", "Libertad de Santa Cruz", 1900, _T),
    (r"libertad( f ?c)? pando|libertad f c pando", "Libertad de Cobija", 1900, _T),
    (r"libertad( f ?c)? quillacollo", "Libertad de Quillacollo", 1900, _T),
    (r"(fc )?libertad( f ?c| futbol club)?( gran mamore| gm)?|libertad gm", "Libertad Gran Mamoré", 2002, _T),
    # Stormers
    (r"stormers( sc| sporting club)?( sucre| chuquisaca)?|stormer s sporting club", "Stormers", 1900, _T),
    (r"(club )?stormers( |-)?(sl|s lor|san lorenzo)( potosi)?", "Stormers San Lorenzo", 1900, _T),
    # Independiente (o de Cochabamba de 2001 a 2005 é o Atlético Independiente; CONTEXTO)
    (r"(atl(etico)? )?independiente (cochabamba|cbba)|atletico independiente|atl independiente( cbba)?", "Atlético Independiente de Cochabamba", 1900, _T),
    (r"(c a |fp )?ind(ependiente)?\.? ?unificada", "Independiente Unificada", 1900, _T),
    # 2023: "Independiente Recreo" na Wikipédia, "Independiente de Camargo" na RSSSF e na tabela de clubes (mesma campanha)
    (r"independiente( de)? car?margo|independiente recreo", "Independiente de Camargo", 1900, _T),
    (r"(club )?independiente petrolero|indep petrolero", "Independiente Petrolero", 1900, _T),
    # Nacional
    (r"nacional( potosi)?( potosi)?", "Nacional Potosí", 1998, 2012),
    (r"(c a |atletico )?nacional sucre|atletico nacional", "Nacional Sucre", 2013, _T),
    (r"nacional la pampa", "Nacional La Pampa", 1900, _T),
    (r"(club )?(chapaquito( feliz)? )?nacional senac", "Chapaquito Nacional SENAC", 1900, _T),
    # Chaco, Petrolero
    (r"chaco f ?c pando", "Chaco FC Pando", 1900, _T),
    (r"chaco f ?c", "Chaco FC Pando", 2025, _T),   # 2025: "Chaco FC" do grupo D (a Wikipédia: Pando)
    (r"(o |olimpia )chaco petrolero|petrolero olimpia", "Olimpia Chaco Petrolero", 1900, _T),
    (r"(cd )?petrolero( yacuiba)?", "Petrolero de Yacuiba", 2001, _T),
    (r"r(eal)? charcas( petrolero)?", "Real Charcas Petrolero", 1900, _T),
    # outros clubes de nome comum
    (r"the strongest guayaramerin", "The Strongest Guayaramerín", 1900, _T),
    (r"(club deportivo )?blooming de guayaramerin", "Blooming de Guayaramerín", 1900, _T),
    (r"(fc )?flamengo( de)?( sucre)?|f c flamengo", "Flamengo de Sucre", 1900, _T),
    (r"real america( santa cruz)?", "Real América", 1900, _T),
    (r"(cd )?real santa cruz", "Real Santa Cruz", 1900, _T),
    (r"cooper( santa cruz)?|deportivo cooper( santa cruz)?", "Deportivo Cooper", 1900, _T),
    (r"(gv|g v) san jose|gualberto villarroel( cd)? san jose", "Gualberto Villarroel", 1900, _T),
    # BOL2-013: em 2021 o Club San José jogava a 1ª divisão; o "San José (Oruro)" da Copa Simón Bolívar é o de Caracollo
    (r"san jose( es)?( oruro)?( caracollo)?", "San José es Oruro", 2021, 2021),
    (r"cobija( fc)?( cobija)?", "Cobija FC", 1900, _T),
    (r"porvenir( cobija)?", "Porvenir de Cobija", 1990, 2010),
    (r"vendaval porvenir", "Vendaval Porvenir", 1900, _T),
    (r"(escuela felix )?antequera( cobija)?", "Escuela Félix Antequera", 1990, 2010),
    (r"veracruz( cobija)?", "Veracruz de Cobija", 1900, _T),
    (r"paraiso", "Paraíso de Pando", 1900, _T),
    (r"27 de mayo", "27 de Mayo de Pando", 1900, _T),
    (r"miraflores( pando)?", "Miraflores de Cobija", 1900, _T),
    (r"(club deportivo )?mariscal sucre", "Mariscal Sucre de Cobija", 1900, _T),
    (r"mariscal brown", "Mariscal Braun", 1900, _T),   # 2008: erro de digitação na RSSSF
    (r"vaca diaz", "Vaca Díez", 1900, _T),   # 2007: erro de digitação na RSSSF
    (r"(equipo deportivo )?moto club", "Moto Club de Cobija", 1900, _T),
    (r"real mapajo", "Real Mapajo", 1900, _T),
    (r"gatty ribeiro", "Gatty Ribeiro", 1900, _T),
    (r"astros de pando", "Astros de Pando", 1900, _T),
    (r"(c d )?filadelfia", "Filadelfia de Pando", 1900, _T),
    (r"(deportivo )?el sena|sena", "Deportivo El Sena", 1900, _T),
    (r"noroeste santa nelly", "Noroeste Santa Nelly", 1900, _T),
    (r"oriente agropecuario", "Oriente Agropecuario", 1900, _T),
    # Beni
    (r"(psj|p s j|proyecto( san jose)?)( la palmera)?( trinidad)?|la palmera", "PSJ La Palmera", 1900, _T),
    (r"huracan( trinidad)?", "Huracán de Trinidad", 1990, 2010),
    (r"perequije( beni)?", "Perequije", 1900, _T),
    (r"pedro marban( beni)?", "Pedro Marbán", 1900, _T),
    (r"alianza beni( f ?c| futbol club)?", "Alianza Beni", 1900, _T),
    (r"german busch", "Germán Busch", 1900, _T),
    (r"atletico del beni", "Atlético del Beni", 1900, _T),
    (r"deportivo a y b", "Deportivo A y B", 1900, _T),
    (r"(c ?d |deportivo |depertivo |club deportivo )?kiv ?o?n", "Deportivo Kivón", 1900, _T),   # ("Kiv?n", 2021)
    (r"san lorenzo( del)?( beni)?( f ?c)?", "San Lorenzo del Beni", 1900, _T),
    (r"(club deportivo )?los almendros", "Los Almendros", 1900, _T),
    (r"(club deportivo )?san joaquin gota de oro", "San Joaquín Gota de Oro", 1900, _T),
    (r"(deportivo )?3 der? febrero( futbol club)?", "3 de Febrero de Riberalta", 1900, _T),
    (r"atletico san borja", "Atlético San Borja", 1900, _T),
    (r"naval mamore", "Naval Mamoré", 1900, _T),   # vice de 1990
    (r"deportivo bor", "Deportivo Bor", 1900, _T),
    (r"villa real sociedad", "Villa Real Sociedad", 1900, _T),
    # La Paz
    (r"(dep(ortivo)? )?zuraca", "Deportivo Zuraca", 1900, _T),
    (r"atletico gonzalez( la paz)?", "Atlético González", 1900, _T),
    (r"fraternidad tigres", "Fraternidad Tigres", 1900, _T),
    (r"(club )?(deportivo )?fatic", "Deportivo FATIC", 1900, _T),
    (r"hiska nacional", "Hiska Nacional", 1900, _T),
    (r"huayna potosi palcoco", "Huayna Potosí Palcoco", 1900, _T),
    (r"(club deportivo )?virg[ie]n de chijipata", "Virgen de Chijipata", 1900, _T),
    (r"(club )?achocalla", "Achocalla", 1900, _T),
    (r"gam sica sica|club gobierno autonomo municipal gam sica sica", "GAM Sica Sica", 1900, _T),
    (r"sporting coroico", "Sporting Coroico", 1900, _T),
    (r"(ld|liga deportiva) el tejar", "Liga Deportiva El Tejar", 1900, _T),
    (r"26 de febrero", "26 de Febrero", 1900, _T),
    (r"torrez el alto", "Torrez El Alto", 1900, _T),
    (r"ingenio( futbol)?", "Ingenio Fútbol", 1900, _T),
    (r"ramiro castillo", "Ramiro Castillo", 1900, _T),
    (r"ac[ae]demia fc", "Academia FC de Santa Cruz", 1900, _T),   # 2021: grupo H (Santa Cruz)
    (r"a b b|academia del balompie boliviano( abb)?", "ABB", 1900, _T),
    # 2010: "31 de Octubre-Huanuni [Oruro]" na tabela e "31 de Octubre" nos jogos; em 2009, "31 de Octubre [La Paz]".
    # D-130 A (BOL2-015, decisão de 16/12/2026): o de 2010 é o "31 de Octubre de Oruro" (de Huanuni, o da bol-1 de 1975),
    # separado do Empresa Minera Huanuni (refundado em 2012, D-29 a 2) e do 31 de Octubre de La Paz (RSSSF bol2010:1189,
    # "[Oruro]"; Wikipédia es 2010, que liga o clube ao artigo do Empresa Minera Huanuni: "hasta el año 2012 conocido bajo
    # el nombre de 31 de Octubre")
    (r"31 de octubre( huanuni)?", "31 de Octubre de Oruro", 2010, 2010),
    # Oruro
    (r"estudiantes frontanilla( oruro)?", "Estudiantes Frontanilla", 1900, _T),
    (r"atletico la joya", "Atlético La Joya", 1900, _T),
    (r"(deportivo )?huachacalla", "Deportivo Huachacalla", 1900, _T),
    (r"(deportivo|dvo) cristal( oruro)?", "Deportivo Cristal", 1900, _T),
    (r"(club )?(empresa minera|e ?m) huanuni|huanuni", "Empresa Minera Huanuni", 1900, _T),
    (r"deportivo escara", "Deportivo Escara", 1900, _T),
    (r"(club deportivo )?sur car", "SUR-CAR", 1900, _T),
    (r"(club )?(deportivo )?shal[oó]n", "Deportivo Shalón", 1900, _T),
    (r"amdecar|club asociacion municipal deportiva de caracollito amdecar", "AMDECAR", 1900, _T),
    (r"cooperativa minera poopo", "Cooperativa Minera Poopó", 1900, _T),
    (r"afiz", "AFIZ", 1900, _T),
    (r"(f ?c )?22 de octubre( caracollo)?", "22 de Octubre de Caracollo", 1900, _T),
    (r"(c ?d )?guadalajara( qaq(acacha)?)?", "Guadalajara Qaqachaka", 1900, _T),
    (r"deportivo kala", "Deportivo Kala", 1900, _T),
    (r"(cd |cdt |club deportivo totora cdt )?totora real oruro", "Real Oruro", 1900, _T),
    (r"union huayllamarca|huayllamarca", "Unión Huayllamarca", 1900, _T),
    # Cochabamba
    (r"(escuela de futbol )?enri(que|co) happ( del tropico)?( cochabamba)?", "Enrique Happ", 1900, 2011),
    (r"(escuela de futbol )?enri(que|co) happ( del tropico| real tropico)?( cochabamba| entre rios)?|real tropico",
     "Real Trópico", 2012, _T),
    (r"esparta", "Esparta", 1900, _T),
    (r"cala cala( cochabamba)?", "Cala Cala", 1900, _T),
    (r"real cochabamba", "Real Cochabamba", 1900, _T),
    (r"(club deportivo cultural )?nueva cliza( cochabamba)?", "Nueva Cliza", 1900, _T),
    (r"cochabamba( f ?c| futbol club)?", "Cochabamba FC", 2000, _T),
    (r"(club deportivo )?real mizque", "Real Mizque", 1900, _T),
    (r"israel university", "Israel University", 1900, _T),
    (r"pasion celeste", "Pasión Celeste", 1900, _T),
    (r"(club )?arauco prado", "Arauco Prado", 1900, _T),
    (r"mill?i?onarios", "Millonarios de Cochabamba", 1900, _T),
    (r"amanecer", "Amanecer", 1900, _T),
    (r"olympic", "Olympic de Cochabamba", 1900, _T),
    (r"mi llajta( f ?c)?", "Mi Llajta", 1900, _T),
    (r"deportivo tigres( f ?c)?", "Deportivo Tigres", 1900, _T),
    (r"deportivo bata( de quillacollo)?", "Bata", 1900, _T),
    (r"atletico palmflor", "Palmaflor", 1900, _T),   # 2019: erro de digitação
    # Chuquisaca
    (r"(deportivo |academia deportiva )?fancesa( sucre| chuquisaca)?", "Fancesa", 1900, _T),
    (r"francesa", "Fancesa", 2011, _T),   # 2013/14: "Francesa" na tabela da Wikipédia
    (r"guarani( sucre)?", "Guaraní de Sucre", 1900, _T),
    (r"juve(ntud)? sucrense( sucre)?", "Juventud Sucrense", 1900, _T),
    (r"(dep(ortivo)? )?aleman", "Deportivo Alemán de Chuquisaca", 1900, _T),
    (r"atletico sucre", "Atlético Sucre", 1900, _T),
    (r"mojo[cd]oya( fc| futbol club)?", "Mojocoya FC", 1900, _T),
    (r"(club deportivo de futbol )?real candua", "Real Candúa", 1900, _T),
    (r"(club deportivo )?real monteagudo", "Real Monteagudo", 1900, _T),
    (r"atletico juniors( yotala)?", "Atlético Juniors de Yotala", 2025, _T),
    (r"atletico juniors", "Atlético Juniors de Santa Cruz", 1900, 2024),   # 2024: grupo 8 (Santa Cruz)
    (r"(f ?c )?tomina lions", "Tomina Lions", 1900, _T),
    (r"impacto deportivo( cid)?", "Impacto Deportivo", 1900, _T),
    (r"kh ?arapanzas", "Kh'arapanzas", 1900, _T),
    # Potosí
    (r"(10 de noviembre )?wilst(ermann)? ?coop(erativas)?|10 de noviembre( w ?c| wilstermann cooperativas)?", "Wilstermann Cooperativas", 1900, _T),
    (r"(club )?(atl(etico)? )?(nac(ional)? )?rosi?ario ce(n|nr)tral", "Rosario Central de Llallagua", 1900, _T),
    (r"(club )?sol radiante( de llallagua)?", "Sol Radiante", 1900, _T),
    (r"(club deportivo cultural )?23 de marzo", "23 de Marzo", 1900, _T),
    (r"hurac[aá]n de tupiza", "Huracán de Tupiza", 1900, _T),
    (r"(club atletico )?america de villazon", "América de Villazón", 1900, _T),
    (r"atletico real villazon( potosi)?", "Atlético Real Villazón", 1900, _T),
    (r"(club )?(deportivo|dep) cerveceria( nacional potosi)?", "Deportivo Cervecería", 1900, _T),
    (r"rio san juan humi", "Río San Juan Humi", 1900, _T),
    (r"luis pavia", "Luis Pavía", 1900, _T),
    (r"highland players", "Highland Players", 1900, _T),
    (r"atletico minero amayapampa", "Atlético Minero Amayapampa", 1900, _T),
    (r"(f ?c )?juan aurich", "Juan Aurich de Potosí", 1900, _T),
    (r"mineros potosi", "Mineros Potosí", 1900, _T),
    (r"emilio alave", "Emilio Alave", 1900, _T),
    (r"(club deportivo )?ferrocarril palmeiras", "Ferrocarril Palmeiras", 1900, _T),
    (r"interfi", "Interfi", 1900, _T),
    (r"chocorosi", "Chocorosi", 1900, _T),
    # Tarija
    (r"(club deportivo )?(teniente coronel rodolfo )?garcia agreda( tarija)?", "García Agreda", 1900, _T),
    (r"royal obrero", "Royal Obrero", 1900, _T),
    (r"(villa imperial )?entel", "Entel", 1900, _T),
    (r"(club )?(deportivo )?at?(l|e)?[eé]?tico bermejo|bermejo|atetico bermejo", "Atlético Bermejo", 1900, _T),
    (r"comercio bermejo( futbol club)?( f c)?", "Comercio Bermejo", 1900, _T),
    (r"(club )?quebracho( municipal)?", "Quebracho", 1900, _T),
    (r"(club deportivo )?fortaleza|deportivo fortaleza", "Deportivo Fortaleza", 1900, _T),
    (r"pumas chapacos", "Pumas Chapacos", 1900, _T),
    (r"bilbao rioja", "Bilbao Rioja", 1900, _T),
    (r"san martin( de)?( yacuiba)?", "San Martín de Yacuiba", 1900, _T),
    (r"union tarija", "Unión Tarija", 1900, _T),
    (r"atletico ciclon", "Ciclón", 1900, _T),
    (r"aviles industrial( f ?c)?", "Avilés Industrial", 1900, _T),
    (r"juventud unida( de yacuiba)?", "Juventud Unida de Yacuiba", 1900, _T),
    # Santa Cruz
    (r"calleja?s?( santa cruz)?", "Calleja", 1900, _T),
    (r"(club deportivo )?torre fuerte", "Torre Fuerte", 1900, _T),
    (r"ciudad n(ueva)?( s ?c| santa cruz| s c)?( academia| ac)?( f ?c| futbol club)?", "Ciudad Nueva Santa Cruz", 1900, _T),
    (r"(c ?d |dep(ortivo)? )?nueva (santa cruz|sc)", "Deportivo Nueva Santa Cruz", 1900, _T),
    (r"(club deportivo )?24 de septiembre", "24 de Septiembre", 1900, _T),
    (r"river 66|deportivo river 66", "River 66", 1900, _T),
    (r"(club deportivo )?argentinos juniors", "Argentinos Juniors de Santa Cruz", 1900, _T),
    (r"(club deportivo cultural )?atletico warnes", "Atlético Warnes", 1900, _T),
    (r"satelite norte( f ?c| futbol club)?", "Satélite Norte", 1900, _T),
    (r"el torno( f ?c)?", "El Torno FC", 1900, _T),
    (r"(i ?n |integracion del norte )?san juan( f ?c)?", "Integración del Norte San Juan", 2020, _T),
    (r"virginia u ?s ?c", "Virginia USC", 1900, _T),
    (r"esperanza", "Esperanza de Santa Cruz", 2020, _T),
    (r"los angeles( f ?c)?( cotoca)?", "Los Ángeles de Cotoca", 1900, _T),
    (r"(club deportivo cultural juvenil valencia )?(deportivo )?juva", "Deportivo JUVA", 1900, _T),
    (r"(club deportivo )?ferroviario", "Ferroviario de Santa Cruz", 2020, 2020),   # 2020: o do grupo H (Santa Cruz)
    (r"jv mariscal", "JV Mariscal", 1900, _T),
]
CLUBES_2["Libertad de Quillacollo"] = ("Quillacollo", CB)
CLUBES_2["Municipal Challapata"] = ("Challapata", OR)
# BOL2-018 (25/12/2026): o vice de 1992 é do departamento de La Paz (Wikipédia es, "Copa Simón Bolívar (ascenso)", lista de
# campeões: a bandeira do "Departamento de La Paz"); a cidade fica em branco até uma 2ª fonte
CLUBES_2["Universidad Católica (Bolívia)"] = ("", LP)
CLUBES_2["Municipal Colcapirhua"] = ("Colcapirhua", CB)
CLUBES_2["Blooming de Guayaramerín"] = ("Guayaramerín", BE)
CLUBES = {**clubes_bol.CLUBES, **CLUBES_2}
assert all(e in CLUBES for _, e, _, _ in REGRAS_2), [e for _, e, _, _ in REGRAS_2 if e not in CLUBES]

# nomes genéricos que a página escreve sem o departamento: (temporada, grupo ou fase ou "*") -> {grafia: grafia com o
# departamento entre parênteses}; o leitor (ler_rsssf) troca nos jogos e nas tabelas antes de tudo
CONTEXTO: dict[tuple[str, str], dict[str, str]] = {
    ("2001", "1"): {"Universitario": "Universitario (Beni)", "Libertad": "Libertad (Santa Cruz)"},
    ("2001", "2"): {"Universitario": "Universitario (Tarija)", "Independiente": "Independiente (Cochabamba)"},
    ("2001", "3"): {"Universitario": "Universitario (Potosí)", "Municipal": "Municipal Potosí (Potosí)"},
    ("2002", "*"): {"Universitario": "Universitario (Beni)", "Independiente": "Independiente (Cochabamba)"},
    ("2002", "Desempate da promoção (contra a 1ª divisão)"): {"Independiente": "Independiente Petrolero"},
    ("2003", "A"): {"Independiente": "Independiente (Cochabamba)"},
    ("2003", "C"): {"Universitario": "Universitario (Beni)"},
    ("2004", "A"): {"Independiente": "Independiente (Cochabamba)"},
    ("2004", "C"): {"Universitario": "Universitario (Beni)"},
    ("2005", "A"): {"Independiente": "Independiente (Cochabamba)"},
    ("2005", "C"): {"Universitario": "Universitario (Beni)", "Universitário": "Universitario (Beni)",
                    "Municipal": "Municipal (Beni)"},
    ("2005", "*"): {"Universitario": "Universitario (Sucre)", "Independiente": "Independiente (Cochabamba)"},
    ("2006", "B"): {"Universitario": "Universitario (Tarija)", "Municipal": "Municipal Potosí (Potosí)"},
    ("2008", "B"): {"Universitario": "Universitario (Tarija)"},
    ("2009", "A"): {"Universitario": "Universitario (Cochabamba)"},
    ("2009", "B"): {"Universitario": "Universitario (Potosí)", "Independiente": "Independiente Petrolero"},
    ("2011/12", "*"): {"Universitario": "Universitario (Beni)"},
    ("2022", "6"): {"Libertad FC": "Libertad FC (Pando)"},
    ("2025", "*"): {"Libertad FC": "Libertad FC (Pando)", "Libertad F. C.": "Libertad F. C. (Pando)"},
}


def contexto(temporada: str, chave_ctx: str, nome: str) -> str:
    """Grafia com o departamento para um nome genérico ("Universitario" no grupo 1 de 2001 -> "Universitario (Beni)")."""
    for k in (chave_ctx, "*"):
        if nome in CONTEXTO.get((temporada, k), {}):
            return CONTEXTO[(temporada, k)][nome]
    return nome


# (sem "II": o "Juan Pablo II" não é reserva; com as aspas tipográficas, "Sport Huancayo “B”", 2026)
_RESERVA = re.compile(r"^(.*?\S)\s+(?:\"B\"|'B'|“B”|B)$")


def _regra(k: str, ano: int) -> str | None:
    k = re.sub(r" ([fsc]) c\b", r" \1c", k)   # "F. C.", "S. C.", "C. F." juntos
    for rx, exib, a0, a1 in REGRAS_2:
        if a0 <= ano <= a1 and re.fullmatch(rx, k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    nome = re.sub(r"\{\{.*$", "", nome).strip()
    nome = re.sub(r"\s*\[[^\]]*\]$", "", nome).strip()   # notas grudadas no nome
    nome = nome.split("|")[-1].strip()   # link inteiro da Wikipédia: vale o texto mostrado
    nome = nome.replace("�", "?")   # 2021: "Kiv�n" (letra perdida na página da RSSSF)
    sem = re.sub(r"\s*\([^)]*\)$|\*+$", "", nome).strip()   # cidade da RSSSF ("Cobija FC (Cobija)") e chamada
    for n in dict.fromkeys((nome, sem)):   # com o que vem entre parênteses, depois sem ("Deportivo A y B" não é reserva)
        if achado := _regra(re.sub(r"\s+", " ", chave(n)).strip(), ano):
            return achado
    if m := _RESERVA.match(sem):   # "Bolívar B": reservas
        x = clube(m.group(1), ano)
        if x is None:
            return None
        x = x if x.endswith(" (reservas)") else f"{x} (reservas)"
        CLUBES.setdefault(x, CLUBES.get(x[: -len(" (reservas)")], SEM))
        return x
    return clubes_bol.clube(sem, ano)
