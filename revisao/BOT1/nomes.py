"""Revisão BOT1: nome de outra fonte (Wikipédia, Soccerway) -> nome do pacote bot-1."""
import re
MAPA = {
    'bcl nico united': 'Nico United', 'nico united': 'Nico United', 'bdf xi': 'BDF XI', 'botswana defence force xi': 'BDF XI',
    'bmc': 'Gilport Lions', 'botswana meat commission': 'Gilport Lions', 'gilport lions': 'Gilport Lions',
    'br highlanders': 'MR Highlanders', 'botswana railways highlanders': 'MR Highlanders', 'mr highlanders': 'MR Highlanders',
    'black forest': 'Black Forest', 'black lions': 'Black Lions de Gaborone', 'black peril': 'Black Peril',
    'boteti young fighters': 'Boteti Young Fighters', 'calendar star': 'Calendar Stars', 'calendar stars': 'Calendar Stars',
    'centre chiefs': 'Mochudi Centre Chiefs', 'mochudi centre chiefs': 'Mochudi Centre Chiefs', 'mochudi': 'Mochudi Centre Chiefs',
    'chadibe': 'Chadibe FC', 'ecco city green': 'ECCO City Greens', 'ecco city greens': 'ECCO City Greens',
    'eleven angels': 'Eleven Angels', 'extension gunners': 'Extension Gunners', 'lcs extension gunners': 'Extension Gunners',
    'lcs gunners': 'Extension Gunners', 'lobtrans gunners': 'Extension Gunners', 'satmos': 'FC Satmos', 'fc satmos': 'FC Satmos',
    'gaborone united': 'Gaborone United', 'gaborone utd': 'Gaborone United', 'galaxy': 'Jwaneng Galaxy',
    'jwaneng galaxy': 'Jwaneng Galaxy', 'great north tigers': 'Great North Tigers', 'gn tigers': 'Great North Tigers',
    'green lovers': 'Green Lovers', 'holy ghost': 'Holy Ghost FC', 'jwaneng comets': 'Jwaneng Comets',
    'killer giants': 'Killer Giants', 'letlapeng': 'Letlapeng', 'mahalapye hotspurs': 'Mahalapye Hotspurs',
    'mahalapye united hotspurs': 'Mahalapye Hotspurs', 'masitaoka': 'Masitaoka FC', 'masitoaka': 'Masitaoka FC',
    'matebele': 'Matebele FC', 'miscellaneous': 'Miscellaneous', 'miscellanous': 'Miscellaneous',
    'mogoditshane fighters': 'Mogoditshane Fighters', 'mogoditshane': 'Mogoditshane Fighters',
    'mokgosi young fighters': 'Mokgosi Young Fighters', 'molepolole city stars': 'Molepolole City Stars',
    'molepolole': 'Molepolole City Stars', 'sharps shooting stars': 'Molepolole City Stars',
    'morupule wanderers': 'Morupule Wanderers', 'morupule': 'Morupule Wanderers', 'mosquito': 'Mosquito',
    'motlakase power dynamos': 'Motlakase Power Dynamos', 'naughty boys tlokweng': 'Naughty Boys', 'naughty boys': 'Naughty Boys',
    'notwane': 'Notwane FC', 'orapa united': 'Orapa United', 'orapa wanderers': 'Orapa Wanderers', 'police xi': 'Police XI',
    'prisons xi': 'Prisons XI', 'prisons xi gaborone': 'Prisons XI', 'sankoyo bush bucks': 'Sankoyo Bush Bucks',
    'santa green': 'Santa Green', 'security systems': 'Security Systems', 'sua flamingo': 'Sua Flamingoes',
    'sua flamingoes': 'Sua Flamingoes', 'tafic': 'TAFIC', 'tasc': 'TASC', 'township rollers': 'Township Rollers',
    'uf santos': 'Union Flamengo Santos', 'union flamengo santos': 'Union Flamengo Santos', 'uniao flamengo santos': 'Union Flamengo Santos',
    'flamingo santos': 'Union Flamengo Santos', 'vtm': 'VTM FC', 'wonder sporting gaborone': 'Police XI', 'wonder sporting': 'Police XI',
}


def chave(n):
    import unicodedata
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    n = re.sub(r'\bf\.c\.|\bs\.c\.', '', n)
    n = re.sub(r'\b(football club|fc|sc)\b', '', n)
    return re.sub(r'\s+', ' ', n).strip(' .')


def nome(n):
    return MAPA.get(chave(n), '?' + n)
