"""Revisão THA1: nomes do Soccerway e do transfermarkt -> nome do pacote tha-1 (a identidade do pacote, para casar os
jogos; as diferenças de identidade estão nos achados, não aqui)."""
import re
SW = {'Air Force Central': 'Uthai Thani', 'Army United': 'Army United', 'Ayutthaya Utd': 'Ayutthaya United', 'BBCU': 'BBCU',
      'Bangkok Bank': 'Bangkok Bank', 'Bangkok Christian College FC': 'Bangkok Christian College', 'Bangkok Utd': 'Bangkok United',
      'Buriram': 'Buriram United', 'Chainat': 'Chainat Hornbill', 'Chiangmai FC': 'Chiangmai FC', 'Chiangmai Utd': 'Chiangmai United',
      'Chiangrai Utd': 'Chiangrai United', 'Chonburi': 'Chonburi', 'Customs Department': 'Customs United',
      'Kanchanaburi': 'Kanchanaburi Power', 'Khonkaen FC': 'Khon Kaen', 'Khonkaen Utd.': 'Khon Kaen United',
      'Krung Thai Bank': 'Krung Thai Bank', 'Lampang': 'Lampang', 'Lamphun Warrior': 'Lamphun Warriors',
      'Muang Thong Utd': 'Muangthong United', 'Nakhon Pathom': 'Nakhon Pathom United', 'Nakhon Ratchasima FC': 'Nakhon Ratchasima',
      'Nong Bua Pitchaya': 'Nongbua Pitchaya', 'PTT Rayong': 'PTT Rayong', 'Pathum United': 'BG Pathum United',
      'Police Tero': 'Police Tero', 'Police Utd': 'Police United', 'Port FC': 'Port', 'Prachuap': 'Prachuap',
      'RBAC FC': 'Bangkok Metropolitan Administration', 'Ratchaburi': 'Ratchaburi Mitr Phol', 'Rayong FC': 'Rayong',
      'Samut Prakan City': 'Samut Prakan City', 'Samut Songkhram': 'Samut Songkhram', 'Saraburi': 'Saraburi',
      'Sisaket': 'Sisaket', 'Songkhla United': 'Songkhla United', 'Sriracha': 'Sriracha', 'Sukhothai': 'Sukhothai',
      'Super Power FC': 'Super Power Samut Prakan', 'Suphanburi': 'Suphanburi', 'TOT': 'TOT', 'TTM Chiangmai': 'Thailand Tobacco Monopoly',
      'Thai Farmers Bank FC': 'Thai Farmers Bank', 'Thai Honda FC': 'Thai Honda', 'Thai Navy': 'Navy', 'Trat FC': 'Trat',
      'Ubon': 'Ubon UMT United', 'Uthai Thani': 'Uthai Thani'}
TM = {'Air Force United FC (1937-2019)': 'Uthai Thani', 'Army United (1916-2019)': 'Army United', 'Ayutthaya United': 'Ayutthaya United',
      'BEC Tero Sasana': 'Police Tero', 'BG Pathum United': 'BG Pathum United', 'Bangkok Glass FC': 'BG Pathum United',
      'Bangkok United': 'Bangkok United', 'Big Bang Chula United (1976-2017)': 'BBCU', 'Buriram United': 'Buriram United',
      'Chainat Hornbill FC': 'Chainat Hornbill', 'Chiangmai FC': 'Chiangmai FC', 'Chiangmai United': 'Chiangmai United',
      'Chiangrai United': 'Chiangrai United', 'Chonburi FC': 'Chonburi', 'Kanchanaburi Power FC': 'Kanchanaburi Power',
      'Khon Kaen United': 'Khon Kaen United', 'Lampang FC (2010-2025)': 'Lampang', 'Lamphun Warriors': 'Lamphun Warriors',
      'Muangthong United': 'Muangthong United', 'Nakhonpathom United': 'Nakhon Pathom United', 'Nakhonratchasima Mazda FC': 'Nakhon Ratchasima',
      'Navy FC': 'Navy', 'Nongbua Pitchaya FC': 'Nongbua Pitchaya', 'Osotspa Samut Prakan FC': 'Super Power Samut Prakan',
      'Osotspa Saraburi': 'Super Power Samut Prakan', 'PT Prachuap FC': 'Prachuap', 'PTT Rayong (1998-2019)': 'PTT Rayong',
      'Pattaya NNK United': 'Samut Prakan City', 'Pattaya United': 'Samut Prakan City', 'Police Tero FC': 'Police Tero',
      'Police United (1960-2017)': 'Police United', 'Port FC': 'Port', 'Ratchaburi FC': 'Ratchaburi Mitr Phol',
      'Ratchaburi Mitr Phol FC': 'Ratchaburi Mitr Phol', 'Rayong FC': 'Rayong', 'SCG Muangthong United': 'Muangthong United',
      'Samut Prakan City (1989 - 2025)': 'Samut Prakan City', 'Samutsongkhram FC': 'Samut Songkhram', 'Saraburi FC (2000-2015)': 'Saraburi',
      'Singha Chiangrai United': 'Chiangrai United', 'Singhtarua FC': 'Port', 'Sisaket FC (1999-2022)': 'Sisaket',
      'Songkhla United (2009-2017)': 'Songkhla United', 'Sukhothai FC': 'Sukhothai', 'Super Power Samut Prakan FC': 'Super Power Samut Prakan',
      'Suphanburi FC': 'Suphanburi', 'TOT SC (1954 - 2016)': 'TOT', 'Thai Honda FC (2000-2019)': 'Thai Honda', 'Trat FC': 'Trat',
      'True Bangkok United': 'Bangkok United', 'Ubon UMT United': 'Ubon UMT United', 'Uthai Thani FC': 'Uthai Thani'}
# no pacote o Sisaket é "Esan United" até 2013 e "Sisaket United" de 2014 em diante (THA1: achado de identidade)
def pacote_sisaket(nome, temporada):
    if nome != 'Sisaket':
        return nome
    return 'Esan United' if int(temporada[:4]) <= 2013 else 'Sisaket United'


def pacote_nome(nome, temporada):
    """Ajustes por temporada: o Soccerway chama o Sinthana de "BBCU" (até 2003/04) e o Rattana Bundit de "RBAC FC"
    (2001/02), e o pacote separa esses clubes (achados THA1)."""
    ano = int(temporada[:4])
    if nome == 'BBCU' and ano <= 2004:
        return 'Sinthana'
    if nome == 'Bangkok Metropolitan Administration' and ano == 2001:
        return 'Rattana Bundit'
    return pacote_sisaket(nome, temporada)
