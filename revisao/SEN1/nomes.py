"""Revisão SEN1: nome do Soccerway -> nome do pacote sen-1 (o "Mbour Petite Cote" de 2010/11 a 2013/14 é o Touré Kunda)."""
MAPA = {
    'AJEL': 'AJEL de Rufisque', 'AS Camberene': 'AS Cambérène', 'ASC HLM': 'ASC HLM', "ASC Jeanne d'Arc": "ASC Jeanne d'Arc",
    'ASC Yakaar': 'ASC Yakaar', 'ASEC Ndiambour': 'ASEC Ndiambour', 'Assur': 'CSS Richard-Toll', 'Casa': 'Casa Sports',
    'DUC': 'DUC', 'Dahra': 'ASC Dahra', 'Dakar SC': 'Dakar Sacré-Cœur', 'Diambars': 'Diambars', 'Douanes': 'AS Douanes de Dakar',
    'Excellence': 'CNEPS Excellence', 'Generation F.': 'Génération Foot', 'Guediawaye': 'Guédiawaye FC', 'Jamono Fatick': 'Jamono Fatick',
    'Jaraaf': 'ASC Jaraaf', 'Linguere': 'ASC La Linguère', 'Mbour': 'Stade de Mbour', 'Mbour Petite Cote': 'Mbour Petite Côte',
    'Niary Tally': 'ASC Niary Tally', 'Olympique Ngor': 'Olympique de Ngor', 'Oslo Football Academy': 'Oslo FA', 'Ouakam': 'US Ouakam',
    'Pikine': 'AS Pikine', 'Port de Dakar': 'Port Autonome', 'Sonacos': 'Sonacos', 'Teungueth': 'Teungueth FC', 'US Goree': 'US Gorée',
    'Wally Daan': 'Wally Daan', 'Yeggo': 'ASC Yeggo',
}


def nome(n, temporada=''):
    if n == 'Mbour Petite Cote' and temporada in ('2010/11', '2011/12', '2013', '2013/14'):
        return 'Touré Kunda'
    return MAPA.get(n, '?' + n)
