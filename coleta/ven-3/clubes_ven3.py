"""Clubes do 3º nível venezuelano (ven-3): os da ven-2 (coleta/ven-2/clubes_ven2.py, que já inclui a ven-copa e a ven-1) mais
os que só jogaram o 3º nível (Aspirantes, Segunda División B, Tercera División). As regras daqui vêm antes e casam o nome
inteiro, por faixa de anos.

Times reservas de clubes da 1ª ("Deportivo Táchira B", "Caracas FC B") entram como clube à parte, "<clube> (reservas)",
como na ven-2. Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Venezuela)"; conferido com todos os
pacotes e o banco.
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

# a ven-2 tem módulos com os mesmos nomes dos daqui: o clubes_ven2 entra pelo caminho do arquivo; a limpeza de módulos dele
# tiraria os daqui em importação (guardados e devolvidos)
_MODS = ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "wiki_tabelas", "conferir", "autores", "campeoes_wiki")
_daqui = {m: sys.modules[m] for m in _MODS if m in sys.modules}
_spec = importlib.util.spec_from_file_location("clubes_ven2", _AQUI.parent / "ven-2" / "clubes_ven2.py")
clubes_ven2 = importlib.util.module_from_spec(_spec)
sys.modules["clubes_ven2"] = clubes_ven2
_spec.loader.exec_module(clubes_ven2)
sys.modules.update(_daqui)
for _p in list(sys.path):
    if Path(_p).name in ("ven-1", "ven-2", "ven-copa"):
        sys.path.remove(_p)
for _m in _MODS:
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
# nome de exibição -> (cidade, estado)
CC = ("Caracas", "Distrito Capital")
# cidade e estado: listas de clubes e tabelas da RSSSF ("Peñalver FC (Puerto Ordaz, Bolívar)", "[Maturín]") e tabelas de
# participantes da Wikipédia em espanhol
CLUBES_3: dict[str, tuple[str, str]] = {
    # Aspirantes (RSSSF 2004/05 e 2005/06)
    "Academia Maracay": ("Maracay", "Aragua"), "Atlético Canarios": ("San Carlos", "Cojedes"),
    "Deportivo Chilingo": ("Tovar", "Mérida"), "Deportivo Colonia de Ocumare": ("Ocumare del Tuy", "Miranda"),
    "Deportivo La Fría": ("La Fría", "Táchira"), "IUTP (Acarigua)": ("Acarigua", "Portuguesa"),
    "Unión Liga Municipal": ("Valera", "Trujillo"), "OD Cachimbos": ("Los Teques", "Miranda"),
    "Los Castores FC": ("San Antonio de los Altos", "Miranda"), "Magallanes FC (Venezuela)": CC,
    "Club Paracotos": ("Paracotos", "Miranda"), "Peñalver FC": ("Puerto Ordaz", "Bolívar"),
    "Sur del Lago FC": ("El Chivo", "Zulia"), "Cenfemaca FC": ("Santa Bárbara", "Zulia"), "Cojedes FC": ("San Carlos", "Cojedes"),
    "Colonia Caribe": ("Maiquetía", "Vargas"), "Deportivo Génesis": ("Charallave", "Miranda"),
    "Deportivo Padre Noguera": ("Abejales", "Táchira"), "Estudiantes de Guárico": ("San Juan de los Morros", "Guárico"),
    "IUTEP FC": ("Acarigua", "Portuguesa"), "La Pica FC": ("Maracay", "Aragua"), "Limenor FC": CC,
    "Máximo Viloria": ("Barquisimeto", "Lara"), "Santo Tomás de Villanueva": CC,
    "Universidad Simón Rodríguez": ("El Vigía", "Mérida"), "Universidad de Carabobo": ("Valencia", "Carabobo"),
    "Urpiano Figuera FC": ("Anaco", "Anzoátegui"),
    # Segunda B (RSSSF 2006/07-2010/11; Wikipédia 2011/12)
    "Universitario de Monagas": ("Maturín", "Monagas"), "Atlético Córdoba (Venezuela)": ("Santa Ana", "Táchira"),
    "Marineros de Margarita": ("Porlamar", "Nueva Esparta"), "Deportivo Madeirense": CC,
    "Alianza Zuliana": ("Maracaibo", "Zulia"), "Atlético Sucre CF": ("Los Teques", "Miranda"),
    "CS Italo Valencia": ("Valencia", "Carabobo"), "Casa Portuguesa de Aragua": ("Maracay", "Aragua"),
    "Leander de Miranda": ("Los Teques", "Miranda"), "Ortiz FC": ("Ortiz", "Guárico"),
    "PDVSA Morichal": ("Maturín", "Monagas"), "UD Guajira": ("Maracaibo", "Zulia"),
    "Unión Atlético Zamora": ("Santa Bárbara", "Barinas"), "Valencia SC (Venezuela)": ("Valencia", "Carabobo"),
    # Tercera (Wikipédia 2012/13 em diante)
    "40 FC": SEM, "Academia Los Teques": ("Los Teques", "Miranda"), "Atlético Chivacoa": ("Chivacoa", "Yaracuy"),
    "Atlético La Fría": ("La Fría", "Táchira"), "CF Bejuma": ("Bejuma", "Carabobo"), "Casa D'Italia (Maracaibo)": ("Maracaibo", "Zulia"),
    "Centro Hispano de Aragua": ("Maracay", "Aragua"), "Deportivo El Vigía": ("El Vigía", "Mérida"),
    "EF Seguridad Ciudadana": SEM, "FA San Camilo": ("El Nula", "Apure"), "Internacional de Maracaibo": ("Maracaibo", "Zulia"),
    "Lanceros de Zamora": ("Villa de Cura", "Aragua"), "Libertad Socialista": ("San José de Guanipa", "Anzoátegui"),
    "Maniceros FC": SEM, "Somos Escuque": ("Escuque", "Trujillo"), "Unión Atlético Alto Apure": ("Guasdualito", "Apure"),
    "Unión Atlético Monay": ("Monay", "Trujillo"), "UD Sabaneta": ("Sabaneta", "Barinas"),
    "Victorianos FC": ("La Victoria", "Aragua"), "AF Guanare": ("Guanare", "Portuguesa"),
    "Atlético Bolívar (Venezuela)": ("Ciudad Bolívar", "Bolívar"), "Atlético Libertador": ("Tocuyito", "Carabobo"),
    "CF Gilberto Amaya": ("Mérida", "Mérida"), "Deportivo Paraguaná": ("Punto Fijo", "Falcón"),
    "Estudiantes de Aragua": ("Maracay", "Aragua"), "Fundación Pájaro Vera": SEM, "Fundación UDC": ("", "Nueva Esparta"),
    "Fundación Valencia FC": ("Valencia", "Carabobo"), "Hermandad Gallega de Caracas": CC, "Junidense FC": ("Rubio", "Táchira"),
    "Orinoco SC": SEM, "Politáchira": ("Táriba", "Táchira"), "REDI Colón": ("Colón", "Táchira"), "Semilleros FC": SEM,
    "Soto Rosa FC": ("Mérida", "Mérida"), "Sucre FC (Venezuela)": ("Cumaná", "Sucre"), "Talentos Carabobo": ("Morón", "Carabobo"),
    "Talentos Táchira": ("", "Táchira"), "Yaddiel Sport": ("Guasipati", "Bolívar"), "Atlético Mérida": ("Mérida", "Mérida"),
    "Atlético Palavecino": ("", "Lara"), "Baruta FC": ("Baruta", "Miranda"), "Deportivo Upata": ("Upata", "Bolívar"),
    "FANB FC": SEM, "FC Academia Élite": ("Mérida", "Mérida"), "FC San Fernando (Venezuela)": ("San Fernando de Apure", "Apure"),
    "Fiorentina Margarita": ("", "Nueva Esparta"), "Fundación San Antonio SC": ("San Antonio del Táchira", "Táchira"),
    "Madeira Club Lara": ("Cabudare", "Lara"), "Shantonella FC": SEM, "Tovar FC": ("Tovar", "Mérida"),
    "Yaritagua FC": ("Yaritagua", "Yaracuy"), "AD El Nula": ("El Nula", "Apure"), "Atlético Los Andes": ("Mérida", "Mérida"),
    "Deportivo Andes": ("Mérida", "Mérida"), 
    "Iutenses FC": ("San Cristóbal", "Táchira"), "Libertad SFC": ("El Tigre", "Anzoátegui"),
    "Perijaneros FC": ("Machiques", "Zulia"), "Próceres FC": ("Barinas", "Barinas"),
    "Academia José Antonio Páez": ("Barinas", "Barinas"), "Atlético Rey": ("Santa Bárbara del Zulia", "Zulia"),
    "Hermanos Hernández": SEM, "Cafetaleros de Biscucuy": ("Biscucuy", "Portuguesa"), "Chorrerón FC": ("Guanta", "Anzoátegui"),
    "Deportivo Nueva Esparta": ("", "Nueva Esparta"), "EF Profesor Mejía": ("Maturín", "Monagas"), "Ilusión Naranja": SEM,
    "Pacairigua SC": ("Guatire", "Miranda"), "Universitarios de Barinas": ("Barinas", "Barinas"),
    "Academia Nuevo Horizonte": CC, "Agua Dulce FC": ("Barinitas", "Barinas"), "Alianza Monay": ("Pampán", "Trujillo"),
    "Amazonas FC (Venezuela)": ("Puerto Ayacucho", "Amazonas"), "Atlético de Roscio": SEM, "Catia FC": CC,
    "Deportivo Coromotano": ("Guanare", "Portuguesa"), "Deportivo Socopó": ("Socopó", "Barinas"), "FC El Piñal": ("El Piñal", "Táchira"),
    "Lanceros de Ospino": ("Ospino", "Portuguesa"), "Real Vigía": ("El Vigía", "Mérida"),
    "San Félix FC": ("San Félix", "Bolívar"), "San Lorenzo FC (Venezuela)": SEM, "Sulmona FC": ("Maturín", "Monagas"),
    "Guárico FC": ("", "Guárico"), "JGD FC": SEM,
    "Minet FC": ("Barinas", "Barinas"), "Parcell FC": SEM, "Tumeremo FC": ("Tumeremo", "Bolívar"),
    "Valera Country Club": ("Valera", "Trujillo"), "Villa Bruzual FC": ("Villa Bruzual", "Portuguesa"), "El Guamo FC": SEM,
    # VEN3-008, VEN3-009, VEN3-010 (24/12/2026): homônimos de clubes do banco sem prova de continuidade (caso Pas Hamedan):
    # cadastro à parte. O UD Lara de 2012 renasceu com o nome do clube de 1985, que em 1996 virou o Nacional Táchira (San
    # Cristóbal; Wikipédia es "Unión Deportiva Lara"); o "Atl. Zulia" de Lagunillas do Aspirantes 2005/06 não tem ligação
    # com o Atlético Zulia de Maracaibo (1996-1998, o ex-Unicol); o "Dep. Valera"/"Unión Deportivo Valera" de 2005-2007
    # aparece 25 anos depois da UD Valera vice da 2ª divisão de 1980
    "Unión Deportiva Lara (2012)": ("Barquisimeto", "Lara"), "Atlético Zulia (2005)": ("Lagunillas", "Zulia"),
    "Deportivo Valera": ("Valera", "Trujillo"),
    # Pellícanos: o "Pellicano de Vargas Fútbol Club" da Wikipédia es, de Maiquetía (Vargas; a RSSSF dá La Guaira e jogos em
    # Catia La Mar)
    "Pellícanos FC": ("Maiquetía", "Vargas"),
    "Funda UAM": SEM, "EF Jesús Yendis": SEM, "Academia Deportiva César Maita": SEM, "Academia HG Sport": SEM,
    }
# RC5-564 (revisão de 30/12/2026): um nome só com a ven-copa para o mesmo clube. "Cenfemaca FC" (RSSSF "CENFEMACA FC" em 2007
# na ven-3 e na ven-copa, "CENFEMECA FC" só em 2005; Wikipédia es "Cenfemaca Fútbol Club", de Santa Bárbara del Zulia), o
# nome da ven-copa (era "Cenfemeca FC" aqui). Atlético Córdoba (Venezuela), Marineros de Margarita e Pacairigua SC ficam com
# o nome daqui, e a ven-copa passou a usá-lo (coleta/ven-copa/clubes_copa.py)
REGRAS_3: list[tuple[str, str, int, int]] = [
    # 2004/05: o "Aragua de Maturín" da RSSSF é a UD Aragua de Maturín (Monagas), não o Aragua FC (Maracay)
    (r"(ud |union deportivo )?aragua de maturin( fc)?", "UD Aragua de Maturín", 0, _T),
    (r"ucv aragua( fc)?", "UCV Aragua", 0, _T),
    # o Caracas FC sempre jogou a 1ª divisão: no 3º nível, "Caracas" e "Caracas FC" sem o "B" são o time B
    (r"caracas( fc)?", "Caracas FC (reservas)", 0, _T),
    (r"academia maracay( fc)?", "Academia Maracay", 0, _T), (r"atletico canarios?( fc)?", "Atlético Canarios", 0, _T),
    (r"(deportivo )?chilingo( fc)?", "Deportivo Chilingo", 0, _T), (r"(colegio )?ibero ?americano( fc)?", "Iberoamericano FC", 0, _T),
    (r"(deportivo )?colonia( fc)?", "Deportivo Colonia de Ocumare", 0, _T), (r"colonia caribe", "Colonia Caribe", 0, _T),
    (r"(dep|deportivo|cd|club deportivo) la fria", "Deportivo La Fría", 0, _T), (r"atletico la fria( fc)?", "Atlético La Fría", 0, _T),
    (r"iutp", "IUTP (Acarigua)", 0, _T), (r"iutep( fc)?", "IUTEP FC", 0, _T),
    (r"(union )?liga municipal|ul municipal", "Unión Liga Municipal", 0, _T),
    (r"(od |od los |los )?cachimbos( fc)?", "OD Cachimbos", 0, _T), (r"los castores( fc)?", "Los Castores FC", 0, _T),
    (r"magallanes( fc)?", "Magallanes FC (Venezuela)", 0, _T), (r"(club )?paracotos( fc)?", "Club Paracotos", 0, _T),
    (r"penalver( fc)?", "Peñalver FC", 0, _T), (r"san cristobal( fc)?", "FA San Cristóbal", 0, _T),
    (r"sur del? lago( fc)?", "Sur del Lago FC", 0, _T), (r"atl(etico)? el pinal( fc)?", "Atlético El Piñal", 0, 2014),
    (r"(fc )?el pinal", "FC El Piñal", 2015, _T), (r"atl(etico)? zulia", "Atlético Zulia (2005)", 2005, 2005),
    (r"(ca|c a|club atletico) tachira", "Club Atlético Táchira", 0, _T), (r"cenfem[ae]ca( fc)?", "Cenfemaca FC", 0, _T),
    (r"cojedes( fc)?", "Cojedes FC", 0, _T), (r"(dep|deportivo) genesis", "Deportivo Génesis", 0, _T),
    (r"(dep|deportivo) padre noguera", "Deportivo Padre Noguera", 0, _T),
    (r"(dep|deportivo|dvo|union deportivo) valera", "Deportivo Valera", 0, _T),
    (r"(escuela|academia) emeritense( fc)?", "Academia Emeritense", 0, _T),
    (r"estudiantes de guarico( fc)?", "Estudiantes de Guárico", 0, _T), (r"la pica( fc)?", "La Pica FC", 0, _T),
    (r"limenor( fc)?", "Limenor FC", 0, _T), (r"maximo viloria", "Máximo Viloria", 0, _T),
    (r"(atletico )?pdvsa ?gas( fc)?", "Atlético PDVSA Gas", 0, _T),
    (r"(santo|sto) tomas de villanueva", "Santo Tomás de Villanueva", 0, _T),
    (r"univ(ersidad)? simon rodriguez", "Universidad Simón Rodríguez", 0, _T),
    (r"universidad de carabobo", "Universidad de Carabobo", 0, _T), (r"urpiano figuera( fc)?", "Urpiano Figuera FC", 0, _T),
    (r"dvo gulima", "Deportivo Gulima", 0, _T), (r"universitario( de monagas)?", "Universitario de Monagas", 0, _T),
    (r"atletico cojedes( fc)?", "Atlético Cojedes", 0, _T), (r"atl(etico)? cord(ob|ov)a( fc)?", "Atlético Córdoba (Venezuela)", 0, _T),
    (r"atletico orinoco( fc)?", "Atlético Orinoco", 0, _T), (r"orinoco( fc)?", "Orinoco FC", 0, 2012),
    (r"orinoco (sc|sport club)", "Orinoco SC", 0, _T),
    (r"marineros( de margarita)?( fc)?", "Marineros de Margarita", 0, _T),
    (r"(u a|ua|union atletico) falcon( fc)?", "Unión Atlético Falcón", 0, _T),
    (r"(ua|union atletico) lagunillas( fc)?", "Unión Atlético Lagunillas", 0, _T),
    (r"arroceros?( de calabozo)?", "Arroceros de Calabozo", 0, _T),
    (r"c a l h( fc)?|calh( fc)?|(club atletico |ca )lopez hernandez", "CALH FC", 0, _T),
    (r"deportivo apure( fc)?", "Deportivo Apure", 0, _T), (r"deportivo (madeirense|madereinse)", "Deportivo Madeirense", 0, _T),
    (r"deportivo penarol( fc)?", "Deportivo Peñarol", 0, _T), (r"(escuela club|sport club|sc) guarani", "SC Guaraní (Venezuela)", 0, _T),
    (r"alianza zuliana( fc)?", "Alianza Zuliana", 0, _T), (r"atletico sucre( cf)?", "Atlético Sucre CF", 0, _T),
    (r"cs italo valencia", "CS Italo Valencia", 0, _T), (r"casa portuguesa( de)?( aragua)?( fc)?", "Casa Portuguesa de Aragua", 0, _T),
    (r"estudiantes del? caroni( fc)?", "Estudiantes de Caroní", 0, _T), (r"leander de miranda( fc)?", "Leander de Miranda", 0, _T),
    (r"ortiz( fc)?", "Ortiz FC", 0, _T), (r"pdvsa morichal( fc)?", "PDVSA Morichal", 0, _T),
    (r"(ud|union deportivo) guajira", "UD Guajira", 0, _T), (r"(ua|union atletico) zamora", "Unión Atlético Zamora", 0, _T),
    (r"valencia sc", "Valencia SC (Venezuela)", 0, _T),
    # VEN3-017: "Fundación Valencia FC" (Wikipédia es 2013/14), o nome da fonte; o sufixo "(Venezuela)" é para homônimos de
    # outro país, e os dois Valencia são de Valencia (Carabobo)
    (r"(fundacion )?valencia fc", "Fundación Valencia FC", 2012, _T),
    (r"40( fc)?", "40 FC", 0, _T), (r"academia los teques", "Academia Los Teques", 0, _T),
    (r"(atletico|ca) chivacoa", "Atlético Chivacoa", 0, _T), (r"cf bejuma", "CF Bejuma", 0, _T),
    (r"casa d ?italia( fc)?( maracaibo)?", "Casa D'Italia (Maracaibo)", 0, _T),
    (r"centro hispano( fc| aragua)?|ch de maracay|chv aragua", "Centro Hispano de Aragua", 0, _T),
    (r"(deportivo|fd) el vigia", "Deportivo El Vigía", 0, _T), (r"diamantes de guayana( fc)?", "Diamantes de Guayana", 0, _T),
    (r"ef seguridad ciudadana", "EF Seguridad Ciudadana", 0, _T), (r"fa san camilo( fc| f c)?", "FA San Camilo", 0, _T),
    (r"internacional de maracaibo( fc)?", "Internacional de Maracaibo", 0, _T), (r"la trinidad( fc)?", "La Trinidad (Venezuela)", 0, _T),
    (r"lanceros de zamora( fc)?", "Lanceros de Zamora", 0, _T), (r"libertad socialista( fc)?", "Libertad Socialista", 0, _T),
    (r"maniceros( fc)?", "Maniceros FC", 0, _T), (r"somos escuque( fc)?", "Somos Escuque", 0, _T),
    (r"(ua|union atletico) alto apure", "Unión Atlético Alto Apure", 0, _T), (r"(ua|union atletico) monay", "Unión Atlético Monay", 0, _T),
    (r"(ud|union deportivo|union deportiva) lara", "Unión Deportiva Lara (2012)", 0, _T), (r"ud sabaneta", "UD Sabaneta", 0, _T),
    (r"victorianos( fc)?", "Victorianos FC", 0, _T), (r"af guanare", "AF Guanare", 0, _T),
    (r"atletico bolivar( fc)?", "Atlético Bolívar (Venezuela)", 0, _T), (r"atletico libertador( fc)?", "Atlético Libertador", 0, _T),
    (r"cf gilberto amaya", "CF Gilberto Amaya", 0, _T), (r"deportivo paraguana", "Deportivo Paraguaná", 0, _T),
    (r"estudiantes de aragua( fc| cf)?", "Estudiantes de Aragua", 0, _T), (r"fundacion pajaro vera", "Fundación Pájaro Vera", 0, _T),
    (r"(fundacion )?udca? margarita( cf| fc)?|fundacion udc", "Fundación UDC", 0, _T),
    (r"(hg|hdad|hermandad) (de )?gallega( fc| de venezuela)? (de )?(caracas|ccs)|hg de caracas", "Hermandad Gallega de Caracas", 0, _T),
    (r"(hg|hdad|hermandad)( gallega)? (de )?valencia", "Hermandad Gallega", 0, _T),
    (r"junidense( fc)?", "Junidense FC", 0, _T), (r"policia del tachira( fc)?|politachira( fc)?", "Politáchira", 0, _T),
    (r"potros de barinas( fc)?", "Potros de Barinas", 0, _T), (r"r e d i colon|redi colon", "REDI Colón", 0, _T),
    (r"semilleros( fc)?", "Semilleros FC", 0, _T), (r"soto rosa( fc)?", "Soto Rosa FC", 0, _T),
    (r"sucre( fc)?", "Sucre FC (Venezuela)", 0, _T), (r"talentos carabobo( fc)?", "Talentos Carabobo", 0, _T),
    (r"talentos tachira( fc)?", "Talentos Táchira", 0, _T), (r"yaddiel sport( fc)?", "Yaddiel Sport", 0, _T),
    (r"atletico merida( fc)?", "Atlético Mérida", 0, _T), (r"atletico palavecino", "Atlético Palavecino", 0, _T),
    (r"baruta( fc)?", "Baruta FC", 0, _T), (r"deportivo upata( fc)?", "Deportivo Upata", 0, _T), (r"fanb( fc)?", "FANB FC", 0, _T),
    (r"(fc )?academia elite", "FC Academia Élite", 0, _T), (r"fc san fernando", "FC San Fernando (Venezuela)", 0, _T),
    (r"fiorentina margarita( fc)?", "Fiorentina Margarita", 0, _T),
    (r"fundacion san antonio( sc| s c)?", "Fundación San Antonio SC", 0, _T), (r"madeira club lara", "Madeira Club Lara", 0, _T),
    (r"shann?tonella( fc)?", "Shantonella FC", 0, _T), (r"tovar( fc)?", "Tovar FC", 0, _T), (r"yaritagua( fc)?", "Yaritagua FC", 0, _T),
    (r"loteria (del|de) tachira( f c| fc)?", "Lotería del Táchira", 0, _T),
    (r"(ad|academia|atletico) el nula", "AD El Nula", 0, _T), (r"atletico los andes", "Atlético Los Andes", 0, _T),
    (r"deportivo andes( fc)?", "Deportivo Andes", 0, _T), (r"(fd )?talentos del sur", "Talentos del Sur", 0, _T),
    (r"iutenses( fc)?", "Iutenses FC", 0, _T), (r"libertad sfc", "Libertad SFC", 0, _T),
    (r"minasoro( fc| futbol club)?", "Minasoro", 0, _T), (r"perijaneros( fc)?", "Perijaneros FC", 0, _T),
    (r"proceres( fc| futbol club)?", "Próceres FC", 0, _T),
    (r"academia jap|jose antonio paez", "Academia José Antonio Páez", 0, _T), (r"arrocero de calabozo", "Arroceros de Calabozo", 0, _T),
    (r"atletico (el )?fur+e?i?al|atletico fur+eal", "Atlético Furrial", 0, _T), (r"atletico rey", "Atlético Rey", 0, _T),
    (r"(cd )?hermanos hernandez", "Hermanos Hernández", 0, _T), (r"cafetaleros de biscucuy", "Cafetaleros de Biscucuy", 0, _T),
    (r"chorreron( fc)?", "Chorrerón FC", 0, _T), (r"dvo nueva esparta", "Deportivo Nueva Esparta", 0, _T),
    (r"(ef|escuela( de futbol)?) profesor mejias?", "EF Profesor Mejía", 0, _T),   # RC5-402: "Escuela Profesor Mejías" (es_2018)
    (r"ilusion naranja( fc)?", "Ilusión Naranja", 0, _T),
    (r"pacairigua( sc)?", "Pacairigua SC", 0, _T), (r"univ(ersitarios|ers)? de barinas( fc)?", "Universitarios de Barinas", 0, _T),
    (r"(acd|academia) nuevo horizonte", "Academia Nuevo Horizonte", 0, _T), (r"(cd )?agua dulce( fc)?", "Agua Dulce FC", 0, _T),
    (r"alianza monay( fc)?", "Alianza Monay", 0, _T), (r"amazonas( fc)?", "Amazonas FC (Venezuela)", 0, _T),
    (r"(club )?(atletico|ca) portuguesa", "Atlético Portuguesa", 2000, _T), (r"atletico de roscio", "Atlético de Roscio", 0, _T),
    (r"catia( fc)?", "Catia FC", 0, _T), (r"deportivo coromotano( fc)?", "Deportivo Coromotano", 0, _T),
    (r"deportivo socopo", "Deportivo Socopó", 0, _T), (r"guanare sc", "Atlético Guanare", 0, _T),
    (r"lanceros de ospino( fc)?", "Lanceros de Ospino", 0, _T), (r"pell?icanos?( fc)?", "Pellícanos FC", 0, _T),
    (r"real vigia( fc)?", "Real Vigía", 0, _T), (r"san felix( fc)?", "San Félix FC", 0, _T),
    (r"san lorenzo( fc)?", "San Lorenzo FC (Venezuela)", 0, _T), (r"sulmona( fc)?", "Sulmona FC", 0, _T),
    # VEN3-007 (24/12/2026): a "Fundación Lara Deportiva" campeã de 2019 é o Barquisimeto SC (ex-Academia Rey; Wikipédia es
    # "Barquisimeto Sport Club": "inició su equipo sénior en 2019, en la Tercera División, ... bajo el nombre de Fundación Lara
    # Deportiva. En su primer año, conquistó el título"): troca de nome, um clube só (D-29 a)
    (r"fundacion lara( deportiva)?", "Barquisimeto SC", 0, _T), (r"guarico( fc)?", "Guárico FC", 0, _T),
    (r"jgd( fc)?", "JGD FC", 0, _T), (r"minet( fc)?( barinas)?", "Minet FC", 0, _T), (r"parcell( fc)?", "Parcell FC", 0, _T),
    (r"tumeremo( fc)?", "Tumeremo FC", 0, _T), (r"valera country club", "Valera Country Club", 0, _T),
    (r"villa bruzual( fc)?", "Villa Bruzual FC", 0, _T), (r"el guamo( fc)?", "El Guamo FC", 0, _T), (r"funda uam", "Funda UAM", 0, _T),
    (r"(ef )?jesus yendis( fc)?", "EF Jesús Yendis", 0, _T), (r"(academia deportiva )?cesar maita", "Academia Deportiva César Maita", 0, _T),
    (r"(academia )?hg sport", "Academia HG Sport", 0, _T), (r"yaracuyanos( fc| futbol club)?", "Yaracuyanos", 0, _T),
]
CLUBES = ChainMap(CLUBES_3, clubes_ven2.CLUBES)
# times principais escritos sem o "B" numa temporada em que o time principal jogava a 1ª ou a 2ª divisão (edicoes._RESERVAS)
for _x in ("Monagas SC", "Zulia FC", "Yaracuy FC", "Deportivo La Guaira", "Metropolitanos", "Carabobo FC",
           "Deportivo Anzoátegui", "Universidad Central", "Trujillanos", "Caracas FC"):
    CLUBES_3.setdefault(f"{_x} (reservas)", CLUBES[_x])
assert all(e in CLUBES for _, e, _, _ in REGRAS_3), [e for _, e, _, _ in REGRAS_3 if e not in CLUBES]
_RESERVA = clubes_ven2._RESERVA


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    limpo = re.sub(r"\{\{.*$", "", nome).strip()
    limpo = re.sub(r"\s*\[[^\]]*\]$", "", limpo).strip()
    limpo = limpo.strip("|").split("|")[-1].strip()
    limpo = re.sub(r"\s*\((?:C|[*#\s]+)\)|[*#]+$", "", limpo).strip()
    if m := _RESERVA.match(limpo):
        x = clube(m.group(1), ano)
        # VEN3-016 (24/12/2026): o "Lara FC B" de 2009/10 é o time B do CD Lara (a UCLA FC, que entrou na fusão dos clubes
        # larenses de 2009, "pasó a llamarse Lara FC B": Wikipédia es "Segunda División B de Venezuela 2009-10"); em 2010/11
        # a RSSSF já o chama "CD Lara B"
        if x == "Lara FC" and 2009 <= ano <= 2010:
            x = "Deportivo Lara"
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
    return clubes_ven2.clube(limpo, ano)
