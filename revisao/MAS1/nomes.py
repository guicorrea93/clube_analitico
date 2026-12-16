"""Revisão MAS1: nomes do transfermarkt e do Soccerway -> nome do pacote mas-1 (a identidade do pacote, para casar os
jogos; as diferenças de identidade estão nos achados, não aqui)."""
TM = {'Brunei DPMM FC': 'DPMM', 'FA Pahang': 'Sri Pahang', 'FA Penang': 'Penang', 'FA Selangor': 'Selangor',
      'FELDA United FC': 'Felda United', 'Immigration FC': 'Imigresen', "Johor Darul Ta'zim": "Johor Darul Ta'zim",
      'Johor FA': 'Johor FA', 'Johor FC': "Johor Darul Ta'zim", 'Kedah Darul Aman FC': 'Kedah Darul Aman',
      'Kedah FA': 'Kedah Darul Aman', 'Kelantan Darul Naim': 'Kelantan Darul Naim', 'Kelantan FA': 'Kelantan',
      'Kelantan FC': 'Kelantan', 'Kelantan The Real Warriors': 'Kelantan The Real Warriors',
      'Kelantan United': 'Kelantan Darul Naim', 'Kuala Lumpur City FC': 'Kuala Lumpur City',
      'Kuala Lumpur FA': 'Kuala Lumpur City', 'Kuala Muda Naza': 'Kuala Muda Naza', 'Kuching City': 'Kuching City',
      'MPPJ Selangor': 'Selangor MPPJ', 'Malaysian Armed Forces FA': 'ATM', 'Melaka FA': 'Melaka United',
      'Melaka FC': 'Melaka FC', 'Melaka United FC': 'Melaka United', 'Melaka United SA': 'Melaka United',
      'Negeri Sembilan FA': 'Negeri Sembilan', 'Negeri Sembilan FC': 'Negeri Sembilan',
      'Negeri Sembilan Naza': 'Negeri Sembilan', 'PBDKT T-Team FC': 'T-Team', 'PDRM FA': 'PDRM', 'PDRM FC': 'PDRM',
      'PKNP FC': 'PKNP', 'PKNS FC': 'PKNS', 'Penang FC': 'Penang', 'Perak FA': 'Perak', 'Perak FC (- 2025)': 'Perak',
      'Perak TBG': 'Perak', 'Perlis FA': 'Perlis', 'Petaling Jaya City FC': 'Petaling Jaya City', 'Plus FC': 'Plus FC',
      'Sabah FA': 'Sabah', 'Sabah FC': 'Sabah', 'Sarawak FA': 'Sarawak', 'Sarawak United (- 2023)': 'Sarawak United',
      'Selangor FC': 'Selangor', 'Selangor Public Bank FC': 'Public Bank', 'Sime Darby FC': 'Sime Darby',
      'Singapore LionsXII': 'Lions XII', 'Sri Pahang FC': 'Sri Pahang', 'Telekom Malaysia FC': 'Melaka Telekom',
      'Telekom Melaka Football Club': 'Melaka Telekom', 'Terengganu FA': 'Terengganu', 'Terengganu FC': 'Terengganu',
      'UPB-MyTeam FC': 'UPB-MyTeam', 'UiTM FC': 'UiTM'}


def tp_tm(s):
    """saison_id do transfermarkt -> temporada do pacote."""
    s = int(s)
    esp = {2005: '2005/06', 2006: '2006/07', 2007: '2007/08', 2008: '2009', 2024: '2024/25', 2025: '2025/26'}
    return esp.get(s, str(s + 1))


# Soccerway: "DPMM" de 2000 é o time da federação do Brunei (Brunei FA no pacote); "Johor DT II" até 2001 é o Johor FA;
# "Johor DT" de 2002 em diante, o Johor FC (JDT). Times B ("Perak 2", "Selangor 2", "Terengganu 2") são PKNP, PKNS e T-Team.
SW = {'DPMM': 'Brunei FA', 'Johor DT II': 'Johor FA', 'Johor DT': "Johor Darul Ta'zim", 'Kuala Lumpur City': 'Kuala Lumpur City',
      'Negeri Sembilan': 'Negeri Sembilan', 'Penang': 'Penang', 'Perak': 'Perak', 'Perlis': 'Perlis', 'Sabah': 'Sabah',
      'Sarawak FA': 'Sarawak', 'Selangor': 'Selangor', 'Sri Pahang': 'Sri Pahang', 'Terengganu': 'Terengganu',
      'Kelantan': 'Kelantan', 'Melaka United': 'Melaka United', 'NS Chempaka': 'NS Chempaka', 'Felda Utd.': 'Felda United',
      'Kedah': 'Kedah Darul Aman', 'Malaysia U21': 'Harimau Muda A', 'Terengganu 2': 'T-Team', 'Perak 2': 'PKNP',
      'Selangor 2': 'PKNS', 'Petaling Jaya CFC': 'Petaling Jaya City'}


def tp_sw(r):
    """rótulo do Soccerway (2019, 2024-2025) -> temporada do pacote."""
    if '-' in r:
        a, b = r.split('-')
        return f'{a}/{b[2:]}'
    return r
