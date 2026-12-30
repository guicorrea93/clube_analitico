"""Clubes do 3º nível peruano (per-3): os da per-2 (coleta/per-2/clubes_per2.py, que já inclui a per-1) mais os que só
jogaram o 3º nível (a Copa Perú de 2006 a 2024 e a Liga 3). As regras daqui vêm antes e casam o nome inteiro, por faixa de
anos.

Times reservas de clubes da 1ª ("Sport Huancayo \"B\"") entram como clube à parte, "<clube> (reservas)", como na per-2.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Peru)"; conferido com todos os pacotes e o banco.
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

# a per-2 tem módulos com os mesmos nomes dos daqui: o clubes_per2 entra pelo caminho do arquivo; a limpeza de módulos dele
# tiraria os daqui em importação (guardados e devolvidos)
_MODS = ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "wiki_tabelas", "conferir", "autores", "campeoes_wiki")
_daqui = {m: sys.modules[m] for m in _MODS if m in sys.modules}
_spec = importlib.util.spec_from_file_location("clubes_per2", _AQUI.parent / "per-2" / "clubes_per2.py")
clubes_per2 = importlib.util.module_from_spec(_spec)
sys.modules["clubes_per2"] = clubes_per2
_spec.loader.exec_module(clubes_per2)
sys.modules.update(_daqui)
for _p in list(sys.path):
    if Path(_p).name in ("per-1", "per-2"):
        sys.path.remove(_p)
for _m in _MODS:
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
# nome de exibição -> (cidade, estado)
# nome de exibição -> (cidade, departamento): a cidade entre parênteses nas tabelas da RSSSF (as da Etapa Nacional, mesmo
# as que ficam fora pela opção B) ou na ficha da Wikipédia; sem nenhuma das duas, fica vazia.
# Identidade (decisões da coleta, 22/12/2026):
# - "Miguel Grau" e "Miguel Grau de Deportes" (Abancay) não são o Atlético Grau (Piura); os "Dep. Municipal <cidade>" não
#   são o Deportivo Municipal (Lima): cada um é o clube da sua cidade. Em 2024 o "Deportivo Municipal" da Wikipédia é o
#   de Vice ou o Pangoa (o link de cada jogo; explicacoes.CORRIGE);
# - "Diablos Rojos de Huancavelica" não é o Diablos Rojos (Juliaca); "Sport Boys Tocache", "Sporting Cristal Tumbes",
#   "Universitario de Trujillo" e "Universitario UNAP" (Puno) não são os clubes de Lima e Callao;
# - "ADT de Moyobamba" (2023) é o AD Tahuishco (Moyobamba), não o ADT (Tarma); "Asoc. Deportiva Tarma" é o ADT;
# - "U.N.A.P." de 2009 é a Universidad Nacional de la Amazonía Peruana (Iquitos), não o Universitario UNAP (Puno);
# - "Credicoop" de 2012 é o Deportivo Credicoop (Tacna, Wikipédia), não o Credicoop San Cristóbal nem o San Román;
# - "Construcción Civil" de 2015 é o de José Leonardo Ortiz (Lambayeque); o de 2024 e 2025, o de Huánuco (o Ucayali FC);
# - UD Ascensión: um clube só (Huancavelica, Wikipédia de 2024), embora a RSSSF ponha "(Abancay)" em 2018 e 2019;
# - "Centro Social" (2024) é o Centro Social Pariacoto ("CS Pariacoto", Liga 3);
# - os Maristas de Huacho (CSD, CD, "Maristas Huacho", "Deportivo Maristas") são um clube só;
# - os "Binacional" da escola municipal (E.M., Esc. Municipal) são o Binacional; "Estudiantil C.N.I." é o CNI (per-2);
# - mudanças de nome da Liga 3 2026 (notas da RSSSF): Construcción Civil (Huánuco) virou Ucayali FC (AD Ucayali, Pucallpa);
#   Juventud Alfa, Valle Sagrado FC; Alto Rendimiento JVM, Corazón de León (Alto Rendimiento); FCR San Antonio, Sporting
#   Company (San Antonio): um clube só em cada caso, com o nome de 2026;
# - "Pacífico F.C." (2011) é o Pacífico FC; "CD Alfredo Salinas" é o Alfredo Salinas; "Sport Chavelines Juniors" é o Sport
#   Chavelines (per-2);
# - (decisões do Guilherme, 23/12/2026: um clube só, com o nome atual) "Alianza Porvenir Unicachi" (vice de 2010) é o
#   Alianza Unicachi (Puno) da per-2 e do Torneo del Inca; "ADA de Jaén" (2006, campeão de 2023) é o ADA Jaén da per-2;
#   o Cultural Santa Rosa (Andahuaylas, 2015) é o Los Chankas e o "Deportivo Coopsol" de 2026 é o Deportivo Coopsol
#   (Lima): regras da per-2.
# - (parecer da revisão de 23/12/2026, parte 2b) o Molinos El Pirata (José Leonardo Ortiz, campeão de 2018) é o Pirata FC
#   da per-1 (2019) e da per-2 (2020 em diante): fundado em 2015 como Molinos El Pirata, renomeado (Wikipédia en "Pirata
#   FC"; PER3-001; D-29 a 3, o nome atual); o "Sport Pizarro" de 2007 (vice de Tumbes; caiu nas oitavas diante do Sport
#   Vallejo, 2-2 e 0-1) é o Sporting Pizarro (Tumbes), que joga o grupo A da mesma página com esse nome (RSSSF copaperu07;
#   Wikipédia es "Club Sporting Pizarro"; PER3-007, PERTI-004);
# - "Sporting Cristal Tumbes" (2014) e "Deportivo Cristal (Tumbes)" (2015) são um clube só, o Cristal Tumbes (Club Social
#   Cultural Deportivo Cristal Tumbes, fundado em 1980/81 no bairro El Milagro): a Wikipédia en "Cristal Tumbes" põe o
#   clube na Etapa Nacional de 2014 (eliminado pelo La Bocana) e de 2015 (eliminado pela Academia Cantolao), e a La
#   República (11/12/2024, "¿Qué pasó con Cristal Tumbes?") conta a campanha de 2015 com os mesmos jogos da RSSSF
#   (Hualgayoc, Sport Áncash e Cantolao, 3-2 no agregado); a Wikipédia es "Copa Perú 2015" o chama de "Cristal Tumbes"
#   (PER3-008, parte 3b do parecer de 23/12/2026).
CLUBES_3: dict[str, tuple[str, str]] = {
    "AD Comerciantes (Loreto)": ("", "Loreto"), "Amigos Siempre Amigos": ("Chancay", "Lima"),
    "Académicos Alfred Nobel": SEM, "AD Huamantanga": ("Apata", "Junín"), "AD Tahuishco": ("Moyobamba", "San Martín"),
    "Aipsa": ("Paramonga", "Lima"), "AJI de Calca": ("Calca", "Cusco"),
    "Alianza Pisco": ("Pisco", "Ica"),
    "Alianza Zorritos": ("Zorritos", "Tumbes"),
    "Amazon Callao": ("Callao", "Callao"), "Andahuaylas FC": ("Andahuaylas", "Apurímac"),
    "APNE Los Tucos": ("Oyotún", "Lambayeque"), "Athletico Maldonado": ("Puerto Maldonado", "Madre de Dios"),
    "Atlético Bruces": ("Nuevo Chimbote", "Áncash"), "Atlético Pucallpa": ("Manantay", "Ucayali"),
    "Atlético Verdún": ("San José", ""), "Aurora Chancayllo": ("Chancay", "Lima"),
    "Bagua Grande FC": ("Bagua Grande", "Amazonas"),
    "Bella Durmiente": ("Tingo María", "Huánuco"), "CESA": ("San Agustín de Cajas", "Junín"),
    "Carlos Orellana": ("La Tinguiña", "Ica"), "ANBA Perú": ("Juliaca", "Puno"), "CSD Maristas": ("Huacho", "Lima"),
    "Nihue Rao": ("", "San Martín"), "Centro Social Pariacoto": ("Pariacoto", "Áncash"),
    "Colegio Comercio 64": ("Pucallpa", "Ucayali"), "Comercial Aguas Verdes": ("Aguas Verdes", "Tumbes"),
    "Construcción Civil (José Leonardo Ortiz)": ("José Leonardo Ortiz", "Lambayeque"),
    "Cooperativa Bolognesi": SEM,
    "Corazón de León": ("Puerto Maldonado", "Madre de Dios"), "Corazón Micaelino": SEM, "Deportivo Credicoop": ("Tacna", "Tacna"),
    "Credicoop San Cristóbal": ("Samegua", "Moquegua"), "Credicoop San Román": ("Juliaca", "Puno"),
    "Cultural Géminis": ("Lima", "Lima"), "Cultural Rosario": ("Celendín", "Cajamarca"),
    "Cultural Tarapacá": ("Huánuco", "Huánuco"), "Cultural Volante": ("Bambamarca", "Cajamarca"),
    "Deportivo Municipal Pangoa": ("Pangoa", "Junín"), "José María Arguedas": ("Andahuaylas", "Apurímac"),
    "Defensor Cubillas": ("Yauri", "Cusco"), "Defensor Laure Sur": ("Chancay", "Lima"), "Defensor Porvenir": SEM,
    "Defensor San José": ("Tumbes", "Tumbes"), "Defensor Zarumilla": ("Ica", "Ica"),
    "Deportivo Independiente Miraflores": ("Lima", "Lima"),
    "Deportivo Las Américas": ("Ica", "Ica"), "Deportivo Las Palmas": ("Chota", "Cajamarca"),
    "Racing Club de Huamachuco": ("Huamachuco", "La Libertad"), "Racing Club de Ambo": ("Ambo", "Huánuco"),
    "Cristal Tumbes": ("Tumbes", "Tumbes"),
    "Deportivo Delusa": ("Casma", "Áncash"), "Deportivo Educación (Abancay)": ("Abancay", "Apurímac"),
    "Deportivo El Inca": ("Chao", "La Libertad"), "Deportivo Enersur": ("Ilo", "Moquegua"),
    "Deportivo Ferrocarril (Zarumilla)": ("Zarumilla", "Tumbes"), "Deportivo Huracán (Peru)": SEM,
    "Deportivo Ingeniería": SEM, "Deportivo Lute": ("Chiclayo", "Lambayeque"),
    "Deportivo Maldonado de Puerto Maldonado": ("Puerto Maldonado", "Madre de Dios"), "Deportivo Manaos": ("Requena", "Loreto"),
    "Deportivo Ucrania": ("Nueva Cajamarca", "San Martín"), "Deportivo UNH": ("Huancavelica", "Huancavelica"),
    "Deportivo Venus": ("Huacho", "Lima"), "Deportivo Verdecocha": ("La Unión", "Huánuco"),
    "Deportivo Vianney": ("Huancavelica", "Huancavelica"), "Deportivo Volante": ("Bambamarca", "Cajamarca"),
    "Dolce Bretaña": SEM, "Ecosem Pasco": ("Cerro de Pasco", "Pasco"), "EGB Tacna Heroica": ("Alto de la Alianza", "Tacna"),
    "Escuela JTR": ("Huancayo", "Junín"), "Escuela Municipal de Tournavista": ("Tournavista", "Huánuco"),
    "Estrella Azul (Ventanilla)": ("Ventanilla", "Callao"), "FC San Cristóbal (Samegua)": ("Samegua", "Moquegua"),
    "FC SIEN": ("", "Puno"), "FC Retamoso": ("Abancay", "Apurímac"), "Sporting Company": ("Arequipa", "Arequipa"),
    "Franciscano San Román": ("Juliaca", "Puno"), "Froebel Deportes": SEM,
    "Futuro Majes": ("Majes", "Arequipa"), "Independiente Aguas Verdes": ("Aguas Verdes", "Tumbes"),
    "Independiente Huachog": SEM, "Independiente San Felipe": ("Carabayllo", "Lima"), "Íntimos Cable Visión": SEM,
    "Jesús del Valle": SEM, "Joe Gutiérrez": ("Ica", "Ica"), "José Chiroque Cielo": ("Zarumilla", "Tumbes"),
    "Juventud América (Peru)": SEM, "Juventud Barranco": ("Lima", "Lima"),
    "Juventud Barrio Nuevo": ("Ocucaje", "Ica"), "Juventud Bellavista": SEM, "Juventud Cautivo": ("Piura", "Piura"),
    "Juventud Huracán (Supe)": ("Supe", "Lima"), "Juventud Palmeiras": ("Mi Perú", "Callao"),
    "Juventud Santo Domingo": ("Nasca", "Ica"), "Juventud Ticlacayán": ("Ticlacayán", "Pasco"),
    "Juventus FC (Huamachuco)": ("Huamachuco", "La Libertad"), "Kola San Martín": ("Punchana", "Loreto"),
    "La Colina FC": ("El Pedregal", "Arequipa"), "La Rural": SEM, "Leoncio Prado (Pampas de Hospital)": ("Pampas de Hospital", "Tumbes"),
    "Los Ángeles Negros": SEM, "Los Audaces de Mayapo": ("Huanta", "Ayacucho"),
    "Los Libertadores (San Clemente)": ("San Clemente", "Ica"), "Los Tigres (Loreto)": ("", "Loreto"),
    "Minsa FBC": ("Puerto Maldonado", "Madre de Dios"),
    "Municipal de Acoria": ("Acoria", "Huancavelica"),
    "Municipal de Mazamari": ("Mazamari", "Junín"), "Municipal de Santillana": ("Santillana", "Ayacucho"),
    "Nacional FBC (Mollendo)": ("Mollendo", "Arequipa"), "Nacional La Joya": ("La Joya", "Arequipa"),
    "Nuevo San Cristóbal": ("Kimbiri", "Cusco"), "Nuevo Unión Tarapoto": ("Tarapoto", "San Martín"),
    "Olimpia FC (Peru)": SEM, "Óscar Benavides": SEM, "Patriotas FC": ("Tacna", "Tacna"),
    "Paz Soldán FBC": ("Aucallama", "Lima"), "Player Villafuerte": ("Huanta", "Ayacucho"), "Policial Santa Rosa": SEM,
    "Rauker FC": ("Pucallpa", "Ucayali"), "Real Atlético Nueva": SEM,
    "Real Sociedad Chugay": ("Chugay", "La Libertad"),
    "Renovación Pacífico": ("Negritos", "Piura"), "Saetas de Oro": ("Arequipa", "Arequipa"),
    "San Andrés de Runtu": ("San Marcos", "Cajamarca"), "San Francisco de Asís (Loreto)": ("", "Loreto"),
    "San Ignacio (Peru)": SEM, "San José (Tumbes)": ("Tumbes", "Tumbes"), "Santa Rosa (Ucayali)": ("Pucallpa", "Ucayali"),
    "Senati FC": SEM, "Señor de Mayo": ("Ambo", "Huánuco"), "Social El Olivo": ("Abancay", "Apurímac"),
    "Sociedad Tiro 28": SEM, "Somos Olímpico": ("Lima", "Lima"),
    "Sport Bolognesi": ("Zarumilla", "Tumbes"), "Sport Cáceres": ("Jesús Nazareno", "Ayacucho"),
    "Sport Chorrillos": ("Querecotillo", "Piura"), "Sport Estrella": ("Piura", "Piura"),
    "Sport Huamanga": ("Ayacucho", "Ayacucho"), "Sport Huanta": ("Huanta", "Ayacucho"), "Sport La Vid": ("Concepción", ""),
    "Sport Marino": ("Ica", "Ica"), "Sport Vallejo": SEM, "Sporting Pizarro": ("Tumbes", "Tumbes"),
    "Sportivo Cariocos": SEM, "Star Áncash": ("", "Áncash"), "Trilce Internacional": ("Huancayo", "Junín"),
    "UD Ascensión": ("Huancavelica", "Huancavelica"), "UNAP (Iquitos)": ("Iquitos", "Loreto"),
    "Ucayali FC": ("Pucallpa", "Ucayali"), "UD Chulucanas": ("Chulucanas", "Piura"),
    "UD Parachique": ("Sechura", "Piura"), "UD Tacna Libre": ("Tacna", "Tacna"),
    "Unión Alfonso Ugarte": ("Tacna", "Tacna"), "Unión Alto Huarca": ("", "Cusco"),
    "Unión Bambamarca": ("Bambamarca", "Cajamarca"), "Unión Fuerza Minera": ("Putina", "Puno"),
    "Unión Juventud (Peru)": SEM, "Unión Pichanaki": ("Pichanaki", "Junín"), "Unión San Martín (Pisco)": ("Pisco", "Ica"),
    "Unión Santo Domingo": ("Chachapoyas", "Amazonas"),
    "Unión Soratira": SEM, "Universidad Andina": SEM, "Universidad Nacional de Ucayali": ("Pucallpa", "Ucayali"),
    "Valle Sagrado FC": ("Pisac", "Cusco"), "Viargoca FC": SEM, "Virgen de la Natividad": ("Tacna", "Tacna"),
    "VRAEM FC": SEM, "Sport Boys de Tocache": ("Tocache", "San Martín"),
    "Universitario de Trujillo": ("Trujillo", "La Libertad"), "Universitario UNAP": ("Puno", "Puno"),
    "Miguel Grau (Abancay)": ("Abancay", "Apurímac"), "Diablos Rojos de Huancavelica": ("Huancavelica", "Huancavelica"),
    "Deportivo Municipal Kimbiri": ("Kimbiri", "Cusco"), "Deportivo Municipal Yanahuanca": ("Yanahuanca", "Pasco"),
    "Deportivo Municipal Agomarca": ("Cerro de Pasco", "Pasco"), "Deportivo Municipal Jazán": ("Jazán", "Amazonas"),
    "Deportivo Municipal de Huamanga": ("Ayacucho", "Ayacucho"), "Deportivo Municipal de Vice": ("Vice", "Piura"), "Juan Aurich Pastor": SEM, "Bellavista FC (Peru)": SEM,
}
REGRAS_3: list[tuple[str, str, int, int]] = [
    (r"a d comerciantes", "AD Comerciantes (Loreto)", 0, _T),
    (r"a ?s ?a f(b)?c|amigos siempre amigos( fc)?", "Amigos Siempre Amigos", 0, _T),
    (r"academicos alfred nobel", "Académicos Alfred Nobel", 0, _T), (r"ad huamantanga", "AD Huamantanga", 0, _T),
    (r"ad tahuishco|adt de moyobamba", "AD Tahuishco", 0, _T),
    (r"ada de jaen|asociacion deportiva agropecuaria|asoc dep agropecuaria|ad agropecuaria jaen", "ADA Jaén", 0, _T),
    (r"ad tarma", "ADT", 0, _T), (r"universidad tecnica", "UTC", 2012, 2012),   # nomes da lista de campeões
    (r"aipsa( fbc)?", "Aipsa", 0, _T), (r"aji de calca", "AJI de Calca", 0, _T), (r"alianza pisco", "Alianza Pisco", 0, _T),
    (r"alianza porvenir unicachi", "Alianza Unicachi", 0, _T), (r"alianza zorritos", "Alianza Zorritos", 0, _T),
    (r"alto rendimiento( jvm)?", "Corazón de León", 0, _T), (r"amazon callao( fc)?", "Amazon Callao", 0, _T),
    (r"andahuaylas fc", "Andahuaylas FC", 0, _T), (r"apne los tucos", "APNE Los Tucos", 0, _T),
    (r"asoc deportiva tarma", "ADT", 0, _T), (r"athletico maldonado", "Athletico Maldonado", 0, _T),
    (r"atletico bruces", "Atlético Bruces", 0, _T), (r"atletico pucallpa", "Atlético Pucallpa", 0, _T),
    (r"atletico verdun", "Atlético Verdún", 0, _T), (r"aurora chancayllo", "Aurora Chancayllo", 0, _T),
    (r"bagua grande fc", "Bagua Grande FC", 0, _T),
    (r"bella durmiente", "Bella Durmiente", 0, _T),
    (r"c e s a|cesa", "CESA", 0, _T), (r"carlos orellana", "Carlos Orellana", 0, _T),
    (r"cd alfredo salinas", "Alfredo Salinas", 0, _T), (r"cd anba peru|anba peru", "ANBA Perú", 0, _T),
    (r"(cs?d |deportivo )?maristas( huacho)?", "CSD Maristas", 0, _T), (r"(cd )?nihue rao", "Nihue Rao", 0, _T),
    (r"c(entro )?s(ocial)?( pariacoto)?|centro social", "Centro Social Pariacoto", 2024, _T),
    (r"cs pariacoto", "Centro Social Pariacoto", 0, _T),
    (r"colegio comercio (no? )?64", "Colegio Comercio 64", 0, _T), (r"pacifico f ?c", "Pacífico FC", 0, _T),
    (r"comercial aguas verdes", "Comercial Aguas Verdes", 0, _T),
    (r"construccion civil", "Construcción Civil (José Leonardo Ortiz)", 0, 2019),
    (r"construccion civil", "Ucayali FC", 2020, _T),
    (r"cooperativa bolognesi", "Cooperativa Bolognesi", 0, _T), (r"corazon de leon( a ?r)?", "Corazón de León", 0, _T),
    (r"corazon micaelino", "Corazón Micaelino", 0, _T), (r"(deportivo )?credicoop", "Deportivo Credicoop", 0, 2013),
    (r"credicoop san cristobal", "Credicoop San Cristóbal", 0, _T), (r"credicoop san roman", "Credicoop San Román", 0, _T),
    (r"cultural geminis", "Cultural Géminis", 0, _T), (r"(cultural )?rosario", "Cultural Rosario", 2022, 2022),
    (r"cultural tarapaca", "Cultural Tarapacá", 0, _T), (r"cultural volante", "Cultural Volante", 0, _T),
    (r"(d|dep|deportivo) municipal pangoa", "Deportivo Municipal Pangoa", 0, _T),
    (r"(def )?jose m(aria)? arguedas|defensor jose maria arguedas", "José María Arguedas", 0, _T),
    (r"defensor cubillas", "Defensor Cubillas", 0, _T), (r"defensor laure sur", "Defensor Laure Sur", 0, _T),
    (r"defensor porvenir", "Defensor Porvenir", 0, _T), (r"defensor san jose", "Defensor San José", 0, _T),
    (r"defensor zarumilla", "Defensor Zarumilla", 0, _T),
    (r"(dep|deportivo) ?indep(endiente)? miraflores", "Deportivo Independiente Miraflores", 0, _T),
    (r"dep las americas", "Deportivo Las Américas", 0, _T), (r"(dep )?las palmas( chota)?", "Deportivo Las Palmas", 0, _T),
    (r"(dep )?racing club( huamachuco)?", "Racing Club de Huamachuco", 0, _T),
    (r"racing club ambo", "Racing Club de Ambo", 0, _T),
    (r"deportivo cristal( tumbes)?", "Cristal Tumbes", 0, _T), (r"deportivo delusa", "Deportivo Delusa", 0, _T),
    (r"deportivo eduacion abancay|deportivo educacion( abancay)?", "Deportivo Educación (Abancay)", 0, _T),
    (r"deportivo el inca", "Deportivo El Inca", 0, _T), (r"deportivo enersur", "Deportivo Enersur", 0, _T),
    (r"deportivo ferrocarril", "Deportivo Ferrocarril (Zarumilla)", 0, _T),
    (r"deportivo huracan", "Deportivo Huracán (Peru)", 0, _T), (r"deportivo ingenieria", "Deportivo Ingeniería", 0, _T),
    (r"deportivo lute", "Deportivo Lute", 0, _T), (r"deportivo maldonado", "Deportivo Maldonado de Puerto Maldonado", 0, _T),
    (r"deportivo manaos", "Deportivo Manaos", 0, _T), (r"deportivo ucrania", "Deportivo Ucrania", 0, _T),
    (r"deportivo unh", "Deportivo UNH", 0, _T), (r"deportivo venus", "Deportivo Venus", 0, _T),
    (r"deportivo verdecocha", "Deportivo Verdecocha", 0, _T), (r"deportivo vianney", "Deportivo Vianney", 0, _T),
    (r"deportivo volante", "Deportivo Volante", 0, _T), (r"dolce bretana( fc)?", "Dolce Bretaña", 0, _T),
    (r"e ?m binacional|esc(uela)? municipal binacional", "Binacional", 0, _T), (r"ecosem( pasco)?", "Ecosem Pasco", 0, _T),
    (r"egb tacna heroica", "EGB Tacna Heroica", 0, _T), (r"escuela jtr", "Escuela JTR", 0, _T),
    (r"escuela municipal de tournavista", "Escuela Municipal de Tournavista", 0, _T),
    (r"estrella azul", "Estrella Azul (Ventanilla)", 0, _T), (r"estudiantil c n i", "CNI", 0, _T),
    (r"f ?c san cristobal", "FC San Cristóbal (Samegua)", 0, _T), (r"f ?c sien", "FC SIEN", 0, _T),
    (r"fc retamoso", "FC Retamoso", 0, _T), (r"(fc )?sporting company( s a)?", "Sporting Company", 0, _T),
    (r"fcr san antonio", "Sporting Company", 0, _T), (r"franciscano san roman", "Franciscano San Román", 0, _T),
    (r"froebel deportes( club)?", "Froebel Deportes", 0, _T), (r"futuro majes", "Futuro Majes", 0, _T),
    (r"independiente aguas verdes", "Independiente Aguas Verdes", 0, _T),
    (r"independiente huachog", "Independiente Huachog", 0, _T),
    (r"indep(endiente)? san felipe", "Independiente San Felipe", 0, _T),
    (r"intimos cable vision", "Íntimos Cable Visión", 0, _T), (r"j ?c mariategui|jose c mariategui", "José Carlos Mariátegui", 0, _T),
    (r"jesus del valle", "Jesús del Valle", 0, _T), (r"joe gutierrez", "Joe Gutiérrez", 0, _T),
    (r"jose chiroque cielo", "José Chiroque Cielo", 0, _T), (r"juventud alfa( fc)?", "Valle Sagrado FC", 0, _T),
    (r"juventud america", "Juventud América (Peru)", 0, _T), (r"juventud barranco", "Juventud Barranco", 0, _T),
    (r"juventud barrio nuevo", "Juventud Barrio Nuevo", 0, _T), (r"juventud bellavista", "Juventud Bellavista", 0, _T),
    (r"juventud cautivo", "Juventud Cautivo", 0, _T), (r"juventud huracan", "Juventud Huracán (Supe)", 0, _T),
    (r"juventud palmeiras", "Juventud Palmeiras", 0, _T),
    (r"juventud (s|sto|santo) domingo", "Juventud Santo Domingo", 0, _T),
    (r"juventud ticlacayan", "Juventud Ticlacayán", 0, _T), (r"juventus fc", "Juventus FC (Huamachuco)", 0, _T),
    (r"kola san martin", "Kola San Martín", 0, _T), (r"la colina fc", "La Colina FC", 0, _T),
    (r"la rural", "La Rural", 0, _T), (r"leoncio prado", "Leoncio Prado (Pampas de Hospital)", 0, _T),
    (r"los angeles negros", "Los Ángeles Negros", 0, _T), (r"los audaces de mayapo", "Los Audaces de Mayapo", 0, _T),
    (r"los libertadores", "Los Libertadores (San Clemente)", 0, _T), (r"los tigres", "Los Tigres (Loreto)", 2011, 2011),
    (r"minsa fbc", "Minsa FBC", 0, _T), (r"molinos el pirata", "Pirata FC", 0, _T),
    (r"municipal de acoria", "Municipal de Acoria", 0, _T),
    (r"municipal de mazamari", "Municipal de Mazamari", 0, _T),
    (r"municipal de santillana", "Municipal de Santillana", 0, _T), (r"nacional fbc", "Nacional FBC (Mollendo)", 0, _T),
    (r"nacional la joya", "Nacional La Joya", 0, _T), (r"nuevo san cristobal", "Nuevo San Cristóbal", 0, _T),
    (r"nuevo union tarapoto", "Nuevo Unión Tarapoto", 0, _T), (r"olimpia fc", "Olimpia FC (Peru)", 0, _T),
    (r"oscar benavides", "Óscar Benavides", 0, _T), (r"patriotas fc", "Patriotas FC", 0, _T),
    (r"paz soldan fbc", "Paz Soldán FBC", 0, _T), (r"player villafuerte|villafuerte player", "Player Villafuerte", 0, _T),
    (r"policial santa rosa", "Policial Santa Rosa", 0, _T), (r"rauker fc", "Rauker FC", 0, _T),
    (r"real atletico nueva", "Real Atlético Nueva", 0, _T),
    (r"real sociedad chugay", "Real Sociedad Chugay", 0, _T),
    (r"renovacion pacifico", "Renovación Pacífico", 0, _T), (r"saetas de oro", "Saetas de Oro", 0, _T),
    (r"san andres de runtu", "San Andrés de Runtu", 0, _T),
    (r"san francisco de asis", "San Francisco de Asís (Loreto)", 0, _T), (r"san ignacio", "San Ignacio (Peru)", 0, _T),
    (r"san jose", "San José (Tumbes)", 2016, 2016), (r"santa rosa", "Santa Rosa (Ucayali)", 2014, 2014),
    (r"senati fc", "Senati FC", 0, _T), (r"senor de mayo", "Señor de Mayo", 0, _T),
    (r"social el olivo", "Social El Olivo", 0, _T),
    (r"sociedad tiro n 28|sociedad tiro 28", "Sociedad Tiro 28", 0, _T), (r"somos olimpico", "Somos Olímpico", 0, _T),
    (r"sport bolognesi", "Sport Bolognesi", 0, _T), (r"sport caceres", "Sport Cáceres", 0, _T),
    (r"sport chavelines juniors", "Sport Chavelines", 0, _T), (r"sport chorrillos", "Sport Chorrillos", 0, _T),
    (r"sport estrella", "Sport Estrella", 0, _T), (r"sport huamanga", "Sport Huamanga", 0, _T),
    (r"sport huanta", "Sport Huanta", 0, _T), (r"sport la vid( fc)?", "Sport La Vid", 0, _T),
    (r"sport marino", "Sport Marino", 0, _T), (r"sport pizarro", "Sporting Pizarro", 0, _T),
    (r"sport vallejo", "Sport Vallejo", 0, _T), (r"sporting pizarro", "Sporting Pizarro", 0, _T),
    (r"sportivo cariocos", "Sportivo Cariocos", 0, _T), (r"star ancash", "Star Áncash", 0, _T),
    (r"trilce internacional", "Trilce Internacional", 0, _T),
    (r"u ?d ascension|union dep(ortivo)? ascension|uda", "UD Ascensión", 0, _T),   # "UDA": Wikipédia, Liga 3 2026
    (r"u n a p", "UNAP (Iquitos)", 2009, 2009),
    (r"ucayali fc", "Ucayali FC", 0, _T), (r"ud chulucanas", "UD Chulucanas", 0, _T),
    (r"ud parachique", "UD Parachique", 0, _T), (r"ud tacna libre", "UD Tacna Libre", 0, _T),
    (r"union alfonso ugarte", "Unión Alfonso Ugarte", 0, _T), (r"union alto huarca", "Unión Alto Huarca", 0, _T),
    (r"union bambamarca", "Unión Bambamarca", 0, _T), (r"union fuerza minera", "Unión Fuerza Minera", 0, _T),
    (r"union juventud", "Unión Juventud (Peru)", 0, _T), (r"union pichanaki", "Unión Pichanaki", 0, _T),
    (r"union san martin", "Unión San Martín (Pisco)", 0, _T), (r"union santo domingo", "Unión Santo Domingo", 0, _T),
    (r"union soratira", "Unión Soratira", 0, _T),
    (r"universidad andina", "Universidad Andina", 0, _T),
    (r"universidad nacional de ucayali", "Universidad Nacional de Ucayali", 0, _T),
    (r"valle sagrado fc", "Valle Sagrado FC", 0, _T), (r"viargoca fc", "Viargoca FC", 0, _T),
    (r"virgen de la natividad", "Virgen de la Natividad", 0, _T), (r"vraem fc", "VRAEM FC", 0, _T),
    (r"sport boys tocache", "Sport Boys de Tocache", 0, _T), (r"(sporting )?cristal tumbes", "Cristal Tumbes", 0, _T),
    (r"universitario de tru(j)?illo", "Universitario de Trujillo", 0, _T),
    (r"universitario unap", "Universitario UNAP", 0, _T),
    (r"miguel grau( de deportes)?", "Miguel Grau (Abancay)", 0, _T),
    (r"diablos rojos (de )?huanc(avelica)?", "Diablos Rojos de Huancavelica", 0, _T),
    (r"dep(ortivo)? municipal kimbiri", "Deportivo Municipal Kimbiri", 0, _T),
    (r"dep(ortivo)? municipal yanahuanca", "Deportivo Municipal Yanahuanca", 0, _T),
    (r"(d|dep|deportivo) municipal agomarca", "Deportivo Municipal Agomarca", 0, _T),
    (r"dep(ortivo)? municipal jazan", "Deportivo Municipal Jazán", 0, _T),
    (r"deportivo municipal de huamanga", "Deportivo Municipal de Huamanga", 0, _T),
    (r"juan aurich pastor", "Juan Aurich Pastor", 0, _T), (r"bellavista fc", "Bellavista FC (Peru)", 0, _T),
    # a Tabla Acumulada da Liga 3 2025 (D-263 e D-74, RC5-463): "UCV II", "Universitario II" (o "II" é o time reserva),
    # "Deportivo Municipal (P)" (o de Pangoa)
    (r"ucv", "César Vallejo", 2025, _T), (r"deportivo municipal p", "Deportivo Municipal Pangoa", 2025, _T),
]
CLUBES = ChainMap(CLUBES_3, clubes_per2.CLUBES)
assert all(e in CLUBES for _, e, _, _ in REGRAS_3), [e for _, e, _, _ in REGRAS_3 if e not in CLUBES]
_RESERVA = clubes_per2._RESERVA


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    limpo = re.sub(r"\{\{.*$", "", nome).strip()
    limpo = re.sub(r"\s*\[[^\]]*\]$", "", limpo).strip()
    limpo = limpo.strip("|").split("|")[-1].strip()
    limpo = re.sub(r"\s*\((?:C|[*#\s]+)\)|[*#]+$", "", limpo).strip()
    limpo = re.sub(r"[\"“”]B[\"“”]", '"B"', limpo)   # aspas trocadas ('Sporting Cristal "B”', 2026)
    if (m := _RESERVA.match(limpo)) or (ano >= 2025 and (m := re.match(r"^(.*\S)\s+II$", limpo))):   # "UCV II" (2025)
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
    return clubes_per2.clube(limpo, ano)
