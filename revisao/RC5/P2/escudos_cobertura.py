"""Cobertura de escudos no painel (index.html ESCUDOS x PART de cada competição) e clubes citados nos achados."""
from comum import *
import hashlib

E = escudos()

CITADOS = {
    'uru-1': ['Deportivo Colonia', 'Independencia', 'River Plate de Montevideo', 'Huracán Buceo', 'Paysandú Bella Vista',
              'Frontera Rivera', 'Basáñez', 'Miramar', 'Miramar Misiones', 'Colón', 'Universal', 'River Plate FC', 'Rentistas', 'Villa Española'],
    'arg-1': ['Gimnasia de Jujuy', 'San Martín de Mendoza', 'Gimnasia de Mendoza', 'Central Norte', 'Kimberley', 'Juventud Antoniana',
              'Altos Hornos Zapla', 'Cipolletti', 'Estudiantes de Río Cuarto', 'Huracán de Comodoro Rivadavia', 'Lomas', 'Belgrano Athletic', 'Dock Sud'],
    'esp-1': ['CD Málaga', 'AD Almería', 'Málaga', 'Almería'],
    'col-1': ['Huracán de Medellín', 'Atlético Manizales', 'Centauros Villavicencio', 'Deportivo Barranquilla', 'Deportivo Samarios', 'Leones FC',
              'Libertad de Barranquilla', 'Oro Negro', 'Unicosta'],
    'par-1': ['Presidente Hayes', 'Sport Colombia', 'Atlético Colegiales', 'Cerro Corá', 'Atlántida', 'Universal de Encarnación', 'Silvio Pettirossi',
              'Deportivo Humaitá', 'Deportivo Boquerón', '8 de Diciembre', 'Fernando de la Mora', 'Guaraní de Coronel Oviedo', 'Cerro Porteño PF',
              'Cerro Porteño de Ciudad del Este', 'Ovetense', 'Capitán Figari', '12 de Octubre', 'Olimpia'],
    'ecu-1': ['Everest', 'Espoli', 'Filanbanco', 'Valdez SC', 'Patria', 'Manta Sport', 'Deportivo Quevedo', 'LDU de Loja', 'Audaz Octubrino',
              'Politécnico', 'Green Cross', 'Deportivo Azogues'],
    'per-1': ['Atlético Chalaco', 'Mariscal Sucre', 'Unión Huaral', 'Sport Progreso', 'Defensor Lima', 'Deportivo San Agustín', 'Centro Iqueño',
              'Lima Cricket', 'Coronel Bolognesi', 'CNI', 'Ciclista Lima', 'Sporting Tabaco'],
    'chi-1': ['Carlos Walker', 'Deportivo Alemán', 'Ferroviarios', 'Iberia', 'Santiago FC'],
    'bol-1': ['Chaco Petrolero', 'Municipal de La Paz', 'Litoral de La Paz', 'Universitario de La Paz', '31 de Octubre', 'Litoral de Cochabamba',
              'La Paz FC', 'Ciclón', 'Unión Central', 'Real Mamoré', 'Iberoamericana', 'Mariscal Braun', 'Stormers', 'Independiente Unificada'],
    'ven-1': ['Deportivo Galicia', 'Deportivo Portugués', 'CS Marítimo', 'Unión SC', 'Dos Caminos', 'Loyola', 'La Salle', 'Centro Atlético',
              'Deportivo Venezuela', 'Universidad de Los Andes', 'Minervén', 'Atlético Zulia', 'Nacional Táchira', 'Unión Atlético Maracaibo',
              'Lara FC', 'Valencia FC', 'UD Canarias', 'Atlético San Cristóbal', 'Falcón FC'],
    'tur-1': ['Eskişehirspor', 'Eskişehir Demirspor', 'Adalet', 'Alibeyköy Spor', 'Şekerspor', 'Ankaraspor'],
    'gre-1': ['AO Kerkyra', 'PAE Kerkyra', 'Pierikos', 'Panegialios', 'Fostiras', 'Korinthos', 'Vyzas Megara', 'Omonia Nicosia', 'EPA Larnaca'],
    'cyp-1': ['EPA Larnaca', 'Pezoporikos Larnaca', 'Pezoporikos', 'APOP Paphos', 'Çetinkaya', 'Evagoras Paphos', 'Evagoras', 'AYMA', 'ASIL Lysi'],
    'nor-1': ['Sandefjord BK', 'Sandefjord', 'Sandefjord Fotball', 'Sparta Sarpsborg', 'Asker', 'Årstad', 'Fram Larvik', 'Freidig'],
    'den-1': ['KB', 'Nykøbing FC', 'B 1913', 'Randers Freja', 'Skovshoved', 'Østerbro BK', 'Brønshøj'],
    'sui-1': ['Old Boys Basel', 'Étoile-Sporting', 'Brühl St. Gallen', 'Anglo-American Zürich', 'Anglo-American'],
    'aut-1': ['Nicholson Viena', 'FC Wien', 'Reichsbahn Viena', 'Ostbahn XI', 'Libertas Viena', 'FC Ostmark', 'Wiener Neustädter SC (1908)', 'Red Bull Salzburg'],
    'ned-1': ['HVV Den Haag', 'RAP Amsterdam', 'Koninklijke HFC', 'HBS Den Haag', 'Be Quick Groningen', 'Velocitas', 'Quick Den Haag', 'Stormvogels',
              'RCH Heemstede', 'Limburgia'],
    'sco-1': ['Clydebank (1914)', 'Cowlairs', 'Port Glasgow Athletic'],
    'bel-1': ['Racing Club de Bruxelles', 'Racing Gent', 'Léopold Club', 'Lyra', 'Athletic & Running Club', 'Excelsior SC', 'Uccle Sport',
              'La Forestoise', 'Tubantia', 'Tienen', 'US Tournai', 'Stade Leuven', 'Racing Tournai'],
    'tch-1': ['Slovan Bratislava', 'Spartak Trnava', 'Inter Bratislava', 'Tatran Prešov', 'Žilina', 'Lokomotíva Košice', 'VSS Košice', 'Nitra', 'TTS Trenčín'],
    'hon-1': ['Broncos', 'Hispano', 'Real Maya', 'Atlético Indio', 'Atlético Olanchano', 'Sula', 'Independiente de Honduras', 'Federal', 'Troya',
              'Atlético Español de Honduras'],
    'crc-1': ['Santos de Guápiles', 'Gimnástica Española', 'Orión', 'La Libertad', 'Municipal Puntarenas', 'Ramonense', 'Limonense', 'Brujas de Escazú',
              'Turrialba', 'Barrio México'],
    'gua-1': ['Tipografía Nacional', 'Juventud Retalteca', 'Escuintla', 'Jalapa', 'Galcasa', 'Izabal JC', 'IRCA', 'Tally Juca', 'Finanzas', 'Amatitlán'],
    'slv-1': ['Once Municipal', 'Juventud Olímpica', 'ADET', 'Vista Hermosa', 'Sonsonate FC', 'San Salvador FC', 'Atlante de El Salvador', 'Santa Anita',
              'Once Lobos', 'Quequeisque'],
    'egy-1': ['Al-Ittihad de Suez', 'Al-Nasr Lel Taadin', 'Assiut Cement', 'Bahareya', 'Belqas', 'Goldy', 'Maleyat Kafr El-Zayat', 'Suez Petrol', 'Teram', 'Younan'],
    'mar-1': ['US Marocaine', 'Olympique de Casablanca', 'RS Settat', 'EJS Casablanca', 'USA Casablanca', 'Stade Marocain', 'Olympique Marocain',
              'SA Marrakech', 'US Sidi Kacem', 'TAS Casablanca', 'USD Meknès', 'US Fès'],
    'alg-1': ['Hamra Annaba', 'OM Saint-Eugène', 'SCM Oran', 'RCG Oran', 'DNC Alger'],
    'tun-1': ['Sfax Railways Sports', 'Racing Club de Tunis', 'Stade Gaulois', 'US Tunisienne', 'Italia de Tunis', 'CO Transports', 'Stade Soussien',
              'Sporting Club de Tunis', 'Sporting de Ferryville', 'Avant-Garde', 'Savoia', 'CS Gabésien', 'AS Rejiche', 'Jendouba Sport'],
    'rsa-1': ['Durban Bush Bucks', 'Durban City', 'Highlands Park', 'Lusitano', 'Manning Rangers', 'Rangers'],
    'nga-1': ['BCC Lions', 'Julius Berger', 'Leventis United', 'Mighty Jets', 'Racca Rovers', 'Stationery Stores', 'Udoji United'],
    'gha-1': ['Eleven Wise', 'Real Republicans'],
    'cmr-1': ['Diamant Yaoundé', 'Léopard Douala', 'Oryx Douala'],
    'usa-1': ['New York Cosmos', 'Tampa Bay Rowdies', 'Chicago Sting', 'Tampa Bay Mutiny', 'Miami Fusion'],
    'mex-1': ['Real Club España', 'Asturias', 'Zacatepec', 'Oro', 'Marte', 'Tampico', 'Tampico Madero', 'Atlético Celaya', 'Toros Neza', 'Correcaminos',
              'Atlético Potosino', 'Laguna', 'Reforma'],
    'nzl-1': ['Mount Wellington', 'Waitakere City', 'North Shore United', 'Wellington United', 'Central United', 'Gisborne City', 'Blockhouse Bay', 'Manurewa'],
    'tah-1': ['AS Fei Pi', 'AS Arue', 'AS PTT'],
    'ncl-1': ['Gaïtcha FC', 'JS Traput', 'AS Poum', 'Impassible', 'PLGC', 'AS Frégate'],
    'png-1': ['Kula'],
    'sol-1': ['Central Realas', 'Kula FC'],
    'van-1': ['Spirit 11', 'Spirit 08', 'Uripiv', 'Torba United'],
    'sam-1': ['Alafua', 'SCOPA', 'Titavi', 'Sinamoga', 'Cruz Azul', 'Central United', 'Moaula United'],
    'cok-1': [], 'fij-1': [],
}

ESPERADO = {  # cobertura informada no achado (sem escudo / total)
    'uru-1': '47/81', 'arg-1': '114/170', 'col-1': '8 citados', 'par-1': '16/43', 'ecu-1': '36/63', 'per-1': '114/147',
    'chi-1': '5/53', 'bol-1': '43/70', 'ven-1': '75/108', 'gre-1': '16', 'cyp-1': '12/46', 'nor-1': '76/128', 'den-1': '39/72',
    'sui-1': '22/65', 'aut-1': '3', 'ned-1': '34/93', 'sco-1': '2', 'bel-1': '20/81', 'tch-1': '48/66', 'hon-1': '36/55',
    'crc-1': '40/59', 'gua-1': '40/68', 'slv-1': '45/71', 'egy-1': '10/74', 'mar-1': '67/100', 'alg-1': '25/81', 'tun-1': '44/74',
    'rsa-1': '53/89', 'nga-1': '34/82', 'gha-1': '95/137', 'cmr-1': '39/85', 'usa-1': '103/134', 'mex-1': '64/92',
    'nzl-1': '57/101', 'tah-1': '20/35', 'ncl-1': '41/63', 'png-1': '40/78', 'sol-1': '31/62', 'van-1': '53/75', 'sam-1': '22/41',
    'cok-1': '4/11', 'fij-1': '3/17', 'tur-1': '-',
}


def md5(arq):
    p = os.path.join(RAIZ, 'painel', arq)
    if not os.path.exists(p):
        return 'FALTA-ARQ'
    return hashlib.md5(open(p, 'rb').read()).hexdigest()[:8]


for slug, cit in CITADOS.items():
    cl, sem = sem_escudo(slug)
    print(f'## {slug}: sem escudo {len(sem)}/{len(cl)} (achado: {ESPERADO.get(slug)})')
    for c in cit:
        if c not in cl:
            # procurar parecido
            par = [x for x in cl if c.lower().split()[0] in x.lower()]
            print(f'   {c}: NÃO está no painel; parecidos: {par[:5]}')
        else:
            a = E.get(c)
            print(f'   {c}: {a + " " + md5(a) if a else "SEM ESCUDO"}')
    if slug in ('uru-1', 'per-1', 'ven-1', 'bol-1', 'ecu-1', 'par-1', 'col-1', 'chi-1', 'cyp-1', 'tch-1', 'egy-1', 'alg-1', 'sco-1', 'aut-1', 'gre-1', 'sui-1', 'den-1', 'bel-1', 'ned-1'):
        print('   sem escudo:', '; '.join(sem))
