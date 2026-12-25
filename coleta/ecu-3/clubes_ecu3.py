"""Clubes do 3º nível equatoriano (ecu-3): os da ecu-2 (coleta/ecu-2/clubes_ecu2.py, que já inclui a ecu-copa e a ecu-1) mais
os que só jogaram a Segunda Categoría. As regras daqui vêm antes e casam o nome inteiro, por faixa de anos.

Identidades: pelo artigo linkado nas páginas da Wikipédia em espanhol (2011-2026) e pela cidade e província das listas de
clubes da RSSSF (2004-2010). Os clubes da Copa Ecuador (ecu-copa) valem aqui em todos os anos (lá, só de 2018 em diante).
Atlético Zamora (2022) é o La Castellana; Cimarrón Furia Verde (2023) é o 22 de Julio; Independiente de Pindal (2019) é o
Libertad FC (Libertad de Loja); Emanuel (2021) é o Brasilia de Quinindé; Cuniburo é o Vinotinto (como na ecu-1);
Independiente José Terán é o Independiente del Valle.

Nome único no mundo (plano de coleta): cidade antes; sem cidade, a província ou "(Equador)"; conferido com todos os pacotes e
o banco.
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

# a ecu-2 tem módulos com os mesmos nomes dos daqui: o clubes_ecu2 entra pelo caminho do arquivo; a limpeza de módulos dele
# tiraria os daqui em importação (guardados e devolvidos)
_MODS = ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "wiki_tabelas", "conferir", "autores", "campeoes_wiki")
_daqui = {m: sys.modules[m] for m in _MODS if m in sys.modules}
_spec = importlib.util.spec_from_file_location("clubes_ecu2", _AQUI.parent / "ecu-2" / "clubes_ecu2.py")
clubes_ecu2 = importlib.util.module_from_spec(_spec)
sys.modules["clubes_ecu2"] = clubes_ecu2
_spec.loader.exec_module(clubes_ecu2)
sys.modules.update(_daqui)
for _p in list(sys.path):
    if Path(_p).name in ("ecu-1", "ecu-2", "ecu-copa"):
        sys.path.remove(_p)
for _m in _MODS:
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]
clubes_copa = sys.modules["clubes_copa"]

SEM = ("", "")
_T = 2100
SD = ("Santo Domingo", "Santo Domingo de los Tsáchilas")
# nome de exibição -> (cidade, província)
CLUBES_3: dict[str, tuple[str, str]] = {
    # RSSSF 2002-2010 (cidade e província das listas de clubes dos Zonales)
    "Academia Alfaro Moreno": ("Guayaquil", "Guayas"), "AD Amigos": ("La Troncal", "Cañar"), "Alecus": ("Saquisilí", "Cotopaxi"),
    "Alianza del Pailón": ("San Lorenzo", "Esmeraldas"), "Atlético Daule": ("Daule", "Guayas"),
    "Atlético Guayaquil": ("Guayaquil", "Guayas"), "Atlético Universitario (Riobamba)": ("Riobamba", "Chimborazo"),
    "Atlético Valencia de Atacames": ("Atacames", "Esmeraldas"), "Bahía Juvenil": ("Puyo", "Pastaza"),
    "Búfalos de Loja": ("Loja", "Loja"), "Caribe Junior": ("Nueva Loja", "Sucumbíos"),
    "Carlos Borbor Reyes": ("Salinas", "Santa Elena"), "Ciudad de Pedernales": ("Pedernales", "Manabí"),
    "Club Chimborazo": ("Riobamba", "Chimborazo"), "Colegio LDU de Quito": ("Quito", "Pichincha"),
    "Consejo Provincial": ("Nueva Loja", "Sucumbíos"), "Cooperativa Amazonas": ("Puyo", "Pastaza"),
    "Cumandá": ("Puyo", "Pastaza"), "Deportivo Biblián": ("Biblián", "Cañar"), "Deportivo Cevallos": ("Cevallos", "Tungurahua"),
    "Deportivo Libertad (Equador)": SEM, "Deportivo Macas": ("Macas", "Morona Santiago"),
    "Deportivo Otavalo": ("Otavalo", "Imbabura"), "Deportivo Patate": ("Patate", "Tungurahua"),
    "Deportivo Puyo": ("Puyo", "Pastaza"), "Deportivo Sucúa": ("Sucúa", "Morona Santiago"), "Emikos": ("Azogues", "Cañar"),
    "Fedeguayas": ("Guayaquil", "Guayas"), "Flamengo de Latacunga": ("Latacunga", "Cotopaxi"),
    "Gremio de Echeandía": ("Echeandía", "Bolívar"), "Halley Jipijapa": ("Jipijapa", "Manabí"),
    "Huracán (Bolívar)": ("", "Bolívar"), "Huracán de Esmeraldas": ("Esmeraldas", "Esmeraldas"), "Ibarra FC": ("Ibarra", "Imbabura"),
    "JVC FC": ("Loja", "Loja"), "Juventud Minera": ("Las Naves", "Bolívar"), "LD Juvenil de Macas": ("Macas", "Morona Santiago"),
    "LDE La Maná": ("La Maná", "Cotopaxi"), "LDU de Quevedo": ("Quevedo", "Los Ríos"), "Liga Politécnica": ("Riobamba", "Chimborazo"),
    "Los Dragones": SD, "Manuel J. Calle": ("La Troncal", "Cañar"), "Mocache": ("Mocache", "Los Ríos"),
    "Municipal de Santo Domingo": SD, "Paladín S": ("Durán", "Guayas"), "Pastaza Moto Club": ("Puyo", "Pastaza"),
    "Pelileo SC": ("Pelileo", "Tungurahua"), "Politécnico de Manabí": ("Calceta", "Manabí"),
    "Racing Junior (Equador)": ("Nueva Loja", "Sucumbíos"), "Ramón Barba Naranjo": ("Latacunga", "Cotopaxi"),
    "River FC de Guaranda": ("Guaranda", "Bolívar"), "Río Chimbo": ("Chimbo", "Bolívar"), "Rocafuerte SC": ("Esmeraldas", "Esmeraldas"),
    "San Felipe de Riobamba": ("Riobamba", "Chimborazo"), "Santa Rosa FC (Equador)": ("Santa Rosa", "El Oro"),
    "Saragoza": ("Catamayo", "Loja"), "Segundo Hoyos Jácome": ("Valencia", "Los Ríos"), "Sport Bilbao": ("Anconcito", "Santa Elena"),
    "Star Club": ("Riobamba", "Chimborazo"), "Talleres de Santo Domingo": SD, "Tecni Club": ("Cuenca", "Azuay"),
    "Teodoro Gómez de la Torre": ("Ibarra", "Imbabura"), "Técnico Shell": ("Shell", "Pastaza"), "Tácito Ortiz": ("Esmeraldas", "Esmeraldas"),
    "UT Loja": ("Loja", "Loja"), "Uniban": ("La Troncal", "Cañar"), "Venecia de Babahoyo": ("Babahoyo", "Los Ríos"),
    "Libertad de Ambato": ("Ambato", "Tungurahua"), "Milagro SC": ("Milagro", "Guayas"),
    "Deportivo del Valle de Portoviejo": ("Portoviejo", "Manabí"),
    "Atlético San Pedro de Riobamba": ("Riobamba", "Chimborazo"), "Zamora Huayco": ("Loja", "Loja"), "25 de Agosto (Equador)": ("La Troncal", "Cañar"), "Malta Shungo": ("", "Napo"),
    "New Star (Equador)": ("", "Napo"), "Abuelos FC": ("", "Orellana"), "Estrellas de Orellana": ("", "Orellana"),
    # Wikipédia 2011-2026 (província pela bandeira; cidade só quando o artigo ou a página dá)
    "11 de Mayo": ("", "Manabí"), "2 de Marzo de Atuntaqui": ("Atuntaqui", "Imbabura"), "3 de Julio": SD,
    "5 de Agosto (Equador)": ("", "Esmeraldas"), "5 de Julio (Equador)": SEM, "Academia Manuel Suquilanda": SEM,
    "Aeropuerto (Equador)": SEM, "Africando": ("", "Santa Elena"), "Astillero": ("", "Guayas"), "Atacames SC": ("Atacames", "Esmeraldas"),
    "Atenas (Equador)": ("", "Azuay"), "Atlético Azogues": ("Azogues", "Cañar"), "Atlético El Conde": ("", "Bolívar"),
    "Atlético Espartanos": ("", "Santa Elena"), "Atlético Huaca": ("Huaca", "Carchi"), "Atlético Ibarra": ("Ibarra", "Imbabura"),
    "Atlético JBG": ("", "Guayas"), "Atlético Kin": ("", "Cotopaxi"), "Atlético Manabí": ("", "Manabí"),
    "Atlético Mineiro de Huaquillas": ("Huaquillas", "El Oro"), "Atlético Saquisilí": ("Saquisilí", "Cotopaxi"),
    "Atlético Tulcán": ("Tulcán", "Carchi"), "Atlético Wahlex": ("", "Guayas"), "Aviced": ("", "Azuay"),
    "Azogues SC": ("Azogues", "Cañar"), "Baldor Bermeo Cabrera": ("", "Azuay"), "Bolívar (Tungurahua)": ("", "Tungurahua"),
    "Cantera del Jubones": ("", "El Oro"), "Cantera Orense": ("Machala", "El Oro"), "Canteros Aliados": SEM,
    "Cañar FC": ("Cañar", "Cañar"), "Che Faraón": SEM, "Chivos": ("", "Imbabura"), "Ciudad Canela": ("", "Pastaza"),
    "Ciudad de Loja": ("Loja", "Loja"), "Ciudad de Tulcán": ("Tulcán", "Carchi"), "Ciudad de Yantzaza": ("Yantzaza", "Zamora Chinchipe"),
    "Ciudad de Zamora": ("Zamora", "Zamora Chinchipe"), "Ciudadelas del Norte": ("", "Cañar"), "Club 3E": SEM,
    "Cobras (Equador)": ("", "Santa Elena"), "Colorados Jaipadida": SD, "Corinthians (Equador)": ("", "Los Ríos"),
    "Cruz del Vado": ("", "Azuay"), "Cuenca FC": ("Cuenca", "Azuay"), "D' León": ("", "Cañar"), "Da Encarnação": ("", "Pichincha"),
    "Daquilema": ("", "Chimborazo"), "Deportivo Colón (Manabí)": ("", "Manabí"), "Deportivo Echeandía": ("Echeandía", "Bolívar"),
    "Deportivo Guano": ("Guano", "Chimborazo"), "Deportivo Bolívar": ("", "Bolívar"), "Deportivo Meridiano": ("", "Pichincha"),
    "Deportivo Oriental": ("", "Sucumbíos"), "Deportivo Oriente (Equador)": SEM, "Deportivo Quinindé": ("Quinindé", "Esmeraldas"),
    "Deportivo San Gabriel": ("San Gabriel", "Carchi"), "Deportivo Sarayaku": ("Sarayaku", "Pastaza"), "El Guayacán": SEM,
    "El Recreo": SEM, "El Volante": SEM, "Equipo de Cristo": SEM, "Esmeraldas FC": ("Esmeraldas", "Esmeraldas"),
    "Estrella Roja (Equador)": ("", "Azuay"), "Estudiantes del Cenepa": SEM, "Exapromo Costa": ("", "Manabí"),
    "Ferrocarril Oeste (Equador)": ("", "Santa Elena"), "Fijalán": ("", "Manabí"), "Firesystem": ("", "Cotopaxi"),
    "Galácticos (Equador)": SEM, "Geinco": SEM, "Gloria (Equador)": SEM, "Gloria Saltos": ("", "Guayas"), "Golden Boys (Equador)": SEM,
    "Grupo Alcívar": SEM, "Guaranda FC": ("Guaranda", "Bolívar"), "Huancavilca": ("", "Santa Elena"),
    "Independiente Salinas": SEM, "Independiente San Pedro": SEM, "Italia FC (Equador)": SEM, "Jipijapa FC": ("Jipijapa", "Manabí"),
    "Joga Bonito Z": ("", "El Oro"), "Juvenil Sevilla": SEM, "Juventud FC (Equador)": SEM,
    "La Concordia SC": ("La Concordia", "Santo Domingo de los Tsáchilas"), "La Provincia Verde": ("", "Esmeraldas"),
    "La Tebaida (Equador)": SEM, "La Troncal Unida": ("La Troncal", "Cañar"), "Latacunga City": ("Latacunga", "Cotopaxi"),
    "LDE Primero de Mayo": ("Yantzaza", "Zamora Chinchipe"), "LDU de El Carmen": ("El Carmen", "Manabí"), "León Carr": SEM,
    "Lobos Máster": SEM, "Loja FC": ("Loja", "Loja"), "Loja Federal": ("Loja", "Loja"), "Los Ases": SEM, "Los Loros": SEM,
    "Magaly Masson": ("", "Manabí"), "Malecón (Equador)": ("", "Manabí"), "Manchester FC (Equador)": SEM, "Milagro FC": ("Milagro", "Guayas"),
    "Montry": ("", "Los Ríos"), "Municipal Sucúa": ("Sucúa", "Morona Santiago"), "Nazareno": ("", "Pastaza"), "Nazaret": SEM,
    "New Porto": ("", "Manabí"), "New SanFra": ("", "Chimborazo"), "Newell's Old Boys (Equador)": SEM, "Nápoli (Equador)": SEM,
    "Oriental de Tulcán": ("Tulcán", "Carchi"), "Otavalo FC": ("Otavalo", "Imbabura"), "Pacífico FC (Equador)": ("", "Santa Elena"),
    "Parma FC (Equador)": SEM, "Pastaza SC": ("", "Pastaza"), "Patrón Mejía": ("", "Pichincha"), "Penipe SC": ("Penipe", "Chimborazo"),
    "Pilahuin Tío": ("Pilahuín", "Tungurahua"), "Puerto Valle": ("", "Pastaza"), "Real Puerto Quito": ("Puerto Quito", "Pichincha"),
    "Reina del Pindal": SEM, "Río Amarillo": SEM, "Sacha Petrolero": ("", "Orellana"), "Sagrado Corazón (Equador)": ("", "Esmeraldas"),
    "Salinas Internacional": SEM, "San Luis de Guaranda": ("Guaranda", "Bolívar"), "San Luis del Valle": ("", "Cotopaxi"),
    "San Pedro del Pongo": ("", "Azuay"), "San Rafael (Equador)": SEM, "San Rafael de Santo Domingo": SD,
    "Sancor (Equador)": SD, "Sangay": ("", "Morona Santiago"), "Santa Ana FC (Equador)": ("", "Manabí"),
    "Santa Elena SC": ("", "Santa Elena"), "Santa Fe (Equador)": ("", "Imbabura"), "Santiago de Píllaro": ("Píllaro", "Tungurahua"),
    "Señor Montúfar": ("", "Pichincha"), "Sonorama": ("Riobamba", "Chimborazo"), "Sport Villarreal": SEM, "Sporting Bolívar": SEM,
    "Sporting Club Ecuador": ("", "Santa Elena"), "SRP Mera": ("Mera", "Pastaza"), "Super Campeones": SEM,
    "Triunfo City": ("", "Cañar"), "Udinense (Equador)": ("", "Cañar"), "UIDE": ("Quito", "Pichincha"),
    "Universitario (Manabí)": ("", "Manabí"), "Valle de Quijos": ("", "Napo"), "Yukias": SEM, "Ñucanchik Pura": SEM,
    "Aeropuerto": SEM,
    # ECU3-002, 005, 006, 007, 023 e La Cantera (24/12/2026): homônimos separados pelo artigo linkado na Wikipédia es
    # (wikipedia_jogos.PELO_LINK) e pela bandeira de província da página
    "Patria (Los Ríos)": ("", "Los Ríos"),            # Club Social, Cultural y Deportivo Patria (2025, 2026)
    "Brasilia (Cotopaxi)": ("", "Cotopaxi"),          # Club Deportivo Brasilia (2014); o de Quinindé é o CSCD Brasilia
    "La Cantera (Imbabura)": ("", "Imbabura"),        # La Cantera Fútbol Club (2024)
    "Primero de Mayo (Bolívar)": ("", "Bolívar"),     # Club Social, Cultural y Deportivo Primero de Mayo (2013, 2018)
    # o "La Cantera" do banco (Copa Ecuador 2024 e 2025) é o La Cantera de Pastaza; o "Primero de Mayo" do banco (Copa
    # Ecuador 2022) é o Club Deportivo Primero de Mayo de Yantzaza. A "LDE Primero de Mayo" (Liga Deportiva Estudiantil, também de
    # Yantzaza, 2012-2015) fica à parte: são dois artigos diferentes na Wikipédia es (os dois sem página própria) e nada prova
    # que um virou o outro (ECU3-023)
    "La Cantera": ("", "Pastaza"), "Primero de Mayo": ("Yantzaza", "Zamora Chinchipe"),
}
del CLUBES_3["Aeropuerto"]
_C = r"(club social y deportivo|club deportivo|club|c ?s ?c ?d|c ?s ?d|c ?c ?d|c ?d|c ?j|c ?a|s ?d)"
# (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano); a primeira que casa vale. O prefixo de tipo de
# clube ("CD", "CSD", "CSCD", "Club") sai antes (_regra tenta com e sem ele)
REGRAS_3: list[tuple[str, str, int, int]] = [
    # nomes dados pelo artigo linkado (wikipedia_jogos.PELO_LINK, 24/12/2026): casam antes das regras gerais
    (r"patria los rios", "Patria (Los Ríos)", 0, _T), (r"brasilia cotopaxi", "Brasilia (Cotopaxi)", 0, _T),
    (r"la cantera imbabura", "La Cantera (Imbabura)", 0, _T), (r"primero de mayo bolivar", "Primero de Mayo (Bolívar)", 0, _T),
    # ECU3-007: o "Deportivo Santo Domingo" da Wikipédia (2021-2026) é sempre o Club Deportivo Santo Domingo; a Sociedad
    # Deportivo Santo Domingo (que em 2026 joga a ecu-2) é outro clube
    (r"deportivo santo domingo", "Deportivo Santo Domingo", 2011, _T),
    # clubes que já estão nos pacotes do Equador (grafias da RSSSF e da Wikipédia)
    (r"aguilas", "Águilas (Equador)", 0, _T), (r"anaconda( fc)?", "Anaconda", 0, _T),
    (r"deportivo coca|dep coca", "Deportivo Coca", 0, _T), (r"(deportivo )?morona", "Deportivo Morona", 0, _T),
    (r"huaquillas( fc)?", "Huaquillas", 0, _T), (r"la union", "La Unión (Equador)", 0, _T), (r"mineros", "Mineros (Equador)", 0, _T),
    (r"san antonio", "San Antonio (Equador)", 2011, _T), (r"san francisco", "San Francisco (Equador)", 2011, _T),
    (r"toreros( fc)?", "Toreros (Equador)", 0, _T), (r"(cscd )?unibolivar", "Unibolívar", 0, _T),
    (r"(v )?vargas torres", "Vargas Torres", 0, _T), (r"cuniburo( fc)?( cayambe)?", "Vinotinto", 0, _T),
    (r"santos fc", "Santos de El Guabo", 0, _T), (r"(deportivo|dvo|deprtivo) quevedo", "Deportivo Quevedo", 0, _T),
    (r"imababura sc|deportivo imbabura", "Imbabura", 0, _T), (r"independ(iente)? jos.? ter.?n", "Independiente del Valle", 0, _T),
    (r"tungurahua ?sc", "Tungurahua SC", 0, _T), (r"ldu cuenca|liga dep universitaria de cuenca", "LDU de Cuenca", 0, _T),
    (r"u ?t de cotopaxi", "UT Cotopaxi", 0, _T), (r"(u t|universidad tecnica) equinoccial( quito)?", "UT Equinoccial", 0, _T),
    (r"atl audaz", "Atlético Audaz", 0, _T), (r"deportivo la troncal", "La Troncal", 0, _T),
    (r"deportivo municipal", "Municipal Cañar", 2003, 2003), (r"atletico river plate", "River Plate de Manta", 2004, 2004),
    (r"estudiantes", "Estudiantes de Cuenca", 0, _T), (r"c s patria", "Patria", 0, _T), (r"colon fc", "Colón de Portoviejo", 0, _T),
    (r"atletico zamora", "La Castellana", 2022, 2022), (r"cimarron furia verde", "22 de Julio", 2023, 2023),
    (r"independiente de pindal", "Libertad de Loja", 2019, 2019), (r"emanuel", "Brasilia (Equador)", 2021, 2021),
    (r"tumbaco av25", "AV25", 0, _T), (r"udj de quininde", "UD Juvenil", 0, _T), (r"deportivo santa elena", "Santa Elena Sumpa", 0, _T),
    (r"universitario", "Universitario de Píllaro", 2016, _T), (r"1 de mayo", "Primero de Mayo", 0, _T),
    (r"alianza", "Alianza de Guano", 2011, _T), (r"santo domingo", "Sociedad Deportivo Santo Domingo", 2006, 2006),
    (r"(atletico )?san pedro", "Atlético San Pedro de Riobamba", 2009, 2009), (r"cotopaxi", "Deportivo Cotopaxi", 2002, 2010), (r"chicos malos", "Chicos Malos", 0, _T), (r"duros del balon", "Duros del Balón", 0, _T), (r"insutec", "Insutec", 0, _T),
    (r"san camilo", "San Camilo", 0, _T), (r"union manabita", "Unión Manabita", 0, _T), (r"filanbanco", "Filanbanco", 0, _T),
    (r"alianza cotopaxi", "Alianza Cotopaxi", 0, _T), (r"atletico portoviejo", "Atlético Portoviejo", 0, _T),
    # grafias da lista de campeões e vices da RSSSF (ecua2champ.html, parte do 3º nível)
    (r"libertad de ambato", "Libertad de Ambato", 0, _T), (r"u ?d valdez", "UD Valdez", 0, _T),
    (r"milagro sporting club|milagro sc", "Milagro SC", 0, 2010), (r"deportivo del valle portoviejo", "Deportivo del Valle de Portoviejo", 0, _T),
    (r"(cscd )?brasilia( quininde)?", "Brasilia (Equador)", 0, _T), (r"rocafuerte futbol club", "Rocafuerte FC", 0, _T),
    (r"river plate( guayaquil)?", "Guayaquil City", 2008, 2010), (r"colon futbol club", "Colón de Portoviejo", 0, _T),
    (r"puerto quito", "Atlético Santo Domingo", 2016, 2017), (r"chacaritas( sc)?( pelileo)?", "Chacaritas", 0, _T),
    (r"san antonio fc", "San Antonio (Equador)", 2011, _T), (r"22 de julio( fc)?( esmeraldas)?", "22 de Julio", 0, _T),
    (r"atletico vinotinto", "Atlético Vinotinto", 0, _T),
    # RSSSF 2002-2010
    (r"(academia )?alfaro moreno", "Academia Alfaro Moreno", 0, _T), (r"ad amigos|asociacion de deportistas amigos", "AD Amigos", 0, _T),
    (r"alecus", "Alecus", 0, _T), (r"alianza del pailon", "Alianza del Pailón", 0, _T), (r"atletico daule", "Atlético Daule", 0, _T),
    (r"atletico guayaquil", "Atlético Guayaquil", 0, _T),
    (r"(a|atl|atletico) universitario", "Atlético Universitario (Riobamba)", 0, 2010),
    (r"valencia", "Atlético Valencia de Atacames", 2007, 2007), (r"bahia juvenil", "Bahía Juvenil", 0, _T),
    (r"bufalos", "Búfalos de Loja", 0, _T), (r"caribe (jr|junior)", "Caribe Junior", 0, _T),
    (r"(cj )?carlos borbor reyes", "Carlos Borbor Reyes", 0, _T), (r"ciudad de pedernales", "Ciudad de Pedernales", 0, _T),
    (r"chimborazo", "Club Chimborazo", 2007, 2010), (r"colegio de liga", "Colegio LDU de Quito", 0, _T),
    (r"consejo provincial", "Consejo Provincial", 0, _T), (r"coop(erativa)? amazonas", "Cooperativa Amazonas", 0, _T),
    (r"cumanda( puyo)?", "Cumandá", 0, _T), (r"deportivo biblian", "Deportivo Biblián", 0, _T),
    (r"(deportivo )?cevallos", "Deportivo Cevallos", 0, _T), (r"deportivo libertad", "Deportivo Libertad (Equador)", 2003, 2003),
    (r"macas|dep macas", "Deportivo Macas", 0, _T), (r"deportivo otavalo", "Deportivo Otavalo", 0, _T),
    (r"deportivo patate", "Deportivo Patate", 0, _T), (r"(deportivo|dvo) puyo", "Deportivo Puyo", 0, _T),
    (r"(deportivo )?sucua", "Deportivo Sucúa", 0, _T), (r"d azogues emikos|emikos", "Emikos", 0, _T),
    (r"(cscd )?fedeguayas", "Fedeguayas", 0, _T), (r"flamengo", "Flamengo de Latacunga", 0, _T),
    (r"gremio", "Gremio de Echeandía", 0, _T), (r"halley jipijapa", "Halley Jipijapa", 0, _T),
    (r"deportivo huracan", "Huracán (Bolívar)", 0, _T), (r"huracan( sc)?", "Huracán de Esmeraldas", 0, 2010),
    (r"ibarra fc", "Ibarra FC", 0, 2010), (r"jvc fc", "JVC FC", 0, _T), (r"juventud minera", "Juventud Minera", 0, _T),
    (r"l d juvenil|l d j macas|ldj macas|liga deportiva juvenil", "LD Juvenil de Macas", 0, _T),
    (r"ld estudiantil|l d e la mana", "LDE La Maná", 0, _T), (r"ldu de quevedo|ldu quev", "LDU de Quevedo", 0, _T),
    (r"liga politecnica", "Liga Politécnica", 0, _T), (r"los dragones", "Los Dragones", 0, _T),
    (r"manuel j calle", "Manuel J. Calle", 0, _T), (r"(deportivo )?mocache", "Mocache", 0, _T),
    (r"municipal", "Municipal de Santo Domingo", 2009, 2009), (r"paladin s", "Paladín S", 0, _T),
    (r"pastaza moto club", "Pastaza Moto Club", 0, _T), (r"(v )?pelileo( sc)?", "Pelileo SC", 0, _T),
    # ECU3-005: "Politécnico de Manabí" em qualquer ano; o "Politécnico" solto é ele só em 2005-2010 (RSSSF); na Wikipédia
    # (2023, 2025, 2026) o artigo linkado decide (PELO_LINK)
    (r"(l )?politecnico( de)? manabi", "Politécnico de Manabí", 0, _T), (r"politecnico", "Politécnico de Manabí", 2005, 2010),
    (r"racing junior", "Racing Junior (Equador)", 0, _T), (r"ramon barba naranjo", "Ramón Barba Naranjo", 0, _T),
    (r"river fc", "River FC de Guaranda", 2007, 2007), (r"(deportivo )?rio chimbo", "Río Chimbo", 0, _T),
    (r"rocafuerte sc", "Rocafuerte SC", 0, _T), (r"san felipe", "San Felipe de Riobamba", 0, 2010),
    (r"santa rosa( fc)?", "Santa Rosa FC (Equador)", 0, _T), (r"sarago[sz]a", "Saragoza", 0, _T),
    (r"segundo hoyos( jacome)?", "Segundo Hoyos Jácome", 0, _T), (r"sport bilbao( sv)?", "Sport Bilbao", 0, _T),
    (r"star club( riobamba)?", "Star Club", 0, _T), (r"(deportivo )?talleres", "Talleres de Santo Domingo", 0, _T),
    (r"tecni club", "Tecni Club", 0, _T), (r"teodoro gomez( de la torre)?( fc)?", "Teodoro Gómez de la Torre", 0, _T),
    (r"tecnico shell", "Técnico Shell", 0, _T), (r"tacito ortiz", "Tácito Ortiz", 0, _T),
    (r"ut loja|u ?t de loja|utp de loja|univ tecnica particular de loja|universidad tecnica( particular)? de loja", "UT Loja", 0, _T),
    (r"uniban", "Uniban", 0, _T), (r"venecia", "Venecia de Babahoyo", 0, _T), (r"zamora huayco( fc| sc)?", "Zamora Huayco", 0, _T),
    (r"2[45] de agosto", "25 de Agosto (Equador)", 2007, 2007),   # 2007: "Manuel J. Calle 0-3 24 de Agosto" é o 25 de Agosto
    (r"malta shungo", "Malta Shungo", 0, _T), (r"new star", "New Star (Equador)", 0, _T), (r"abuelos( fc)?", "Abuelos FC", 0, _T),
    (r"estrellas de orellana", "Estrellas de Orellana", 0, _T),
    # Wikipédia 2011-2026
    (r"11 de mayo", "11 de Mayo", 0, _T), (r"2 de marzo", "2 de Marzo de Atuntaqui", 0, _T), (r"3 de julio", "3 de Julio", 0, _T),
    (r"5 de agosto", "5 de Agosto (Equador)", 0, _T), (r"5 de julio", "5 de Julio (Equador)", 0, _T),
    (r"academia (m s|manuel suquilanda)", "Academia Manuel Suquilanda", 0, _T), (r"aeropuerto", "Aeropuerto (Equador)", 0, _T),
    (r"africando", "Africando", 0, _T), (r"astillero", "Astillero", 0, _T), (r"atacames( sc)?", "Atacames SC", 0, _T),
    (r"atenas( fc)?", "Atenas (Equador)", 0, _T), (r"atletico azogues", "Atlético Azogues", 0, _T),
    (r"atletico el conde", "Atlético El Conde", 0, _T), (r"atletico espartanos", "Atlético Espartanos", 0, _T),
    (r"atletico huaca", "Atlético Huaca", 0, _T), (r"atletico ibarra", "Atlético Ibarra", 0, _T), (r"atletico jbg", "Atlético JBG", 0, _T),
    (r"atletico kin", "Atlético Kin", 0, _T), (r"atletico manabi", "Atlético Manabí", 0, _T),
    (r"atletico mineiro", "Atlético Mineiro de Huaquillas", 0, _T), (r"atlet(ico)? saquisili", "Atlético Saquisilí", 0, _T),
    (r"atletico tulcan", "Atlético Tulcán", 0, _T), (r"atletico wahlex", "Atlético Wahlex", 0, _T), (r"aviced", "Aviced", 0, _T),
    (r"azogues( sc)?", "Azogues SC", 0, _T), (r"baldor bermeo cabrera", "Baldor Bermeo Cabrera", 0, _T),
    (r"bolivar", "Bolívar (Tungurahua)", 2011, _T), (r"cantera del jubones", "Cantera del Jubones", 0, _T),
    (r"cantera orense", "Cantera Orense", 0, _T), (r"canteros aliados", "Canteros Aliados", 0, _T), (r"canar( fc)?", "Cañar FC", 0, _T),
    (r"che faraon", "Che Faraón", 0, _T), (r"chivos", "Chivos", 0, _T), (r"ciudad canela", "Ciudad Canela", 0, _T),
    (r"ciudad de loja", "Ciudad de Loja", 0, _T), (r"ciudad de tulcan", "Ciudad de Tulcán", 0, _T),
    (r"ciudad de yantzaza", "Ciudad de Yantzaza", 0, _T), (r"ciudad de zamora", "Ciudad de Zamora", 0, _T),
    (r"ciudadelas del norte", "Ciudadelas del Norte", 0, _T), (r"club 3e", "Club 3E", 0, _T), (r"cobras", "Cobras (Equador)", 0, _T),
    (r"colorados( jaipadida)?", "Colorados Jaipadida", 0, _T), (r"corinthians", "Corinthians (Equador)", 0, _T),
    (r"cruz del vado", "Cruz del Vado", 0, _T), (r"cuenca", "Cuenca FC", 2011, _T), (r"d leon", "D' León", 0, _T),
    (r"da encarnacao", "Da Encarnação", 0, _T), (r"daquilema", "Daquilema", 0, _T), (r"dep oriente", "Deportivo Oriente (Equador)", 0, _T),
    (r"(v )?deportivo bolivar", "Deportivo Bolívar", 0, _T), (r"deportivo colon", "Deportivo Colón (Manabí)", 0, _T),
    (r"deportivo echeandia", "Deportivo Echeandía", 0, _T), (r"deportivo guano", "Deportivo Guano", 0, _T),
    (r"deportivo meridiano", "Deportivo Meridiano", 0, _T), (r"deportivo oriental", "Oriental de Tulcán", 2014, 2014),
    (r"deportivo oriental", "Deportivo Oriental", 0, _T), (r"deportivo quininde", "Deportivo Quinindé", 0, _T),
    (r"deportivo san gabriel", "Deportivo San Gabriel", 0, _T), (r"deportivo sarayaku", "Deportivo Sarayaku", 0, _T),
    (r"ecuador", "Sporting Club Ecuador", 2011, _T), (r"el guayacan", "El Guayacán", 0, _T), (r"el recreo", "El Recreo", 0, _T),
    (r"el volante", "El Volante", 0, _T), (r"equipo de cristo", "Equipo de Cristo", 0, _T), (r"esmeraldas( fc)?", "Esmeraldas FC", 2019, 2019), (r"esmeraldas fc", "Esmeraldas FC", 0, _T),
    (r"estrella roja", "Estrella Roja (Equador)", 0, _T), (r"estudiantes del cenepa", "Estudiantes del Cenepa", 0, _T),
    (r"exapromo costa", "Exapromo Costa", 0, _T), (r"ferrocarril oeste", "Ferrocarril Oeste (Equador)", 0, _T),
    (r"fijalan", "Fijalán", 0, _T), (r"firesystem", "Firesystem", 0, _T), (r"galacticos", "Galácticos (Equador)", 0, _T),
    (r"geinco", "Geinco", 0, _T), (r"gloria saltos", "Gloria Saltos", 0, _T), (r"gloria", "Gloria (Equador)", 2011, _T),
    (r"golden boys", "Golden Boys (Equador)", 0, _T), (r"grupo alcivar", "Grupo Alcívar", 0, _T), (r"guaranda( fc)?", "Guaranda FC", 0, _T),
    (r"huancavilca", "Huancavilca", 0, _T), (r"independiente salinas", "Independiente Salinas", 0, _T),
    (r"independiente san pedro", "Independiente San Pedro", 0, _T), (r"italia( fc)?", "Italia FC (Equador)", 0, _T),
    (r"jipijapa( fc)?", "Jipijapa FC", 0, _T), (r"joga bonito z", "Joga Bonito Z", 0, _T), (r"juvenil sevilla", "Juvenil Sevilla", 0, _T),
    (r"juventud", "Juventud FC (Equador)", 2011, _T), (r"la cantera de pastaza", "La Cantera", 0, _T),
    (r"la concordia", "La Concordia SC", 0, _T), (r"la provincia verde", "La Provincia Verde", 0, _T),
    (r"la tebaida", "La Tebaida (Equador)", 0, _T), (r"la troncal unida", "La Troncal Unida", 0, _T),
    (r"latacunga city", "Latacunga City", 0, _T), (r"l d e 1 de mayo", "LDE Primero de Mayo", 0, _T),
    (r"liga de el carmen", "LDU de El Carmen", 0, _T), (r"leon carr", "León Carr", 0, _T), (r"lobos master", "Lobos Máster", 0, _T),
    (r"loja fc", "Loja FC", 0, _T), (r"loja federal", "Loja Federal", 0, _T), (r"los ases", "Los Ases", 0, _T),
    (r"los loros", "Los Loros", 0, _T), (r"magaly masson", "Magaly Masson", 0, _T), (r"malecon", "Malecón (Equador)", 0, _T),
    (r"manchester( fc)?", "Manchester FC (Equador)", 0, _T), (r"milagro", "Milagro FC", 2011, _T), (r"montry", "Montry", 0, _T),
    (r"municipal sucua", "Municipal Sucúa", 0, _T), (r"nazareno", "Nazareno", 0, _T), (r"nazaret", "Nazaret", 0, _T),
    (r"new porto", "New Porto", 0, _T), (r"new sanfra", "New SanFra", 0, _T), (r"newell ?s old boys", "Newell's Old Boys (Equador)", 0, _T),
    (r"napoli", "Nápoli (Equador)", 0, _T), (r"otavalo( fc)?", "Otavalo FC", 2019, 2019), (r"otavalo fc", "Otavalo FC", 0, _T), (r"pacifico", "Pacífico FC (Equador)", 2011, _T),
    (r"parma( fc)?", "Parma FC (Equador)", 0, _T), (r"pastaza", "Pastaza SC", 2011, _T), (r"patron mejia", "Patrón Mejía", 0, _T),
    (r"penipe( sc)?", "Penipe SC", 0, _T), (r"pilahuin tio", "Pilahuin Tío", 0, _T), (r"puerto valle", "Puerto Valle", 0, _T),
    (r"real puerto quito", "Real Puerto Quito", 0, _T), (r"reina del pindal", "Reina del Pindal", 0, _T),
    (r"rio amarillo", "Río Amarillo", 0, _T), (r"sacha petrolero", "Sacha Petrolero", 0, _T),
    (r"sagrado corazon", "Sagrado Corazón (Equador)", 0, _T), (r"salinas internacional", "Salinas Internacional", 0, _T),
    (r"san luis del valle", "San Luis del Valle", 0, _T), (r"san luis", "San Luis de Guaranda", 0, _T),
    (r"san pedro del pongo", "San Pedro del Pongo", 0, _T), (r"san rafael", "San Rafael (Equador)", 0, 2017),
    (r"san rafael", "San Rafael de Santo Domingo", 2018, _T), (r"sancor", "Sancor (Equador)", 0, _T), (r"sangay", "Sangay", 0, _T),
    (r"santa ana", "Santa Ana FC (Equador)", 0, _T), (r"santa elena", "Santa Elena SC", 2011, _T), (r"santa fe", "Santa Fe (Equador)", 0, _T),
    (r"santiago de pillaro", "Santiago de Píllaro", 0, _T), (r"senor montufar", "Señor Montúfar", 0, _T),
    (r"sonorama( sc)?", "Sonorama", 0, _T), (r"sport villarreal", "Sport Villarreal", 0, _T), (r"sporting bolivar", "Sporting Bolívar", 0, _T),
    (r"srp mera", "SRP Mera", 0, _T), (r"super campeones", "Super Campeones", 0, _T), (r"triunfo city", "Triunfo City", 0, _T),
    (r"udinense", "Udinense (Equador)", 0, _T), (r"u i d e", "UIDE", 0, _T), (r"universitario", "Universitario (Manabí)", 2011, 2015),
    (r"valle de quijos", "Valle de Quijos", 0, _T), (r"yukias", "Yukias", 0, _T), (r"nucanchik pura", "Ñucanchik Pura", 0, _T),
]
# (ChainMap: os reservas que o clubes_ecu2 acrescenta ao dicionário dele aparecem aqui também)
CLUBES = ChainMap(CLUBES_3, clubes_ecu2.CLUBES)
assert all(e in CLUBES for _, e, _, _ in REGRAS_3), [e for _, e, _, _ in REGRAS_3 if e not in CLUBES]


def _regra(nome: str, ano: int) -> str | None:
    k = re.sub(r"\s+", " ", chave(nome)).strip()
    k = re.sub(r"\b([fsc]) c\b", r"\1c", k)   # "F. C.", "S. C." juntos
    for kk in (k, re.sub(rf"^{_C} ", "", k)):
        for rx, exib, a0, a1 in REGRAS_3:
            if a0 <= ano <= a1 and re.fullmatch(rx, kk):
                return exib
    return None


def _copa(nome: str) -> str | None:
    """Os clubes da Copa Ecuador em qualquer ano (lá as regras valem de 2018 em diante)."""
    k = re.sub(r"\s+", " ", chave(nome)).strip()
    return next((exib for rx, exib in clubes_copa.REGRAS_COPA if re.fullmatch(rx, k)), None)


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    nome = re.sub(r"\{\{.*$", "", nome).replace("&nbsp;", " ").strip()
    if cidade and (x := _regra(f"{nome} {cidade}", ano)):
        return x
    sem_par = re.sub(r"\s*\([^)]*\)\s*$", "", nome)   # RSSSF 2008: a cidade entre parênteses ("Rocafuerte FC (Guayaquil)")
    return _regra(nome, ano) or _regra(sem_par, ano) or clubes_ecu2.clube(nome, ano, cidade) \
        or clubes_ecu2.clube(sem_par, ano, cidade) or _copa(sem_par)
