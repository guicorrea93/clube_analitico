"""Clubes da liga do Nepal: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade.

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são a lista de
campeões da RSSSF (nepalchamp.html, de 04/07/2026), a lista de datas de fundação da RSSSF (nepalfound.html, de
11/12/2025), as notas das páginas de temporada ("[*1] Mahendra Police Club were renamed Nepal Police Club", 2010), os
artigos dos clubes na Wikipédia em inglês (wikipedia/clubes/) e a lista de campeões do artigo da liga (en_a_division.txt).
As regras foram conferidas casando a tabela da RSSSF com os jogos, e com a tabela da Wikipédia pelos números.

Os casos (decisões do agente pela D-29 a):
- Nepal Police Club = Mahendra Police Club (até 2006/07) = "Police Force" (1955/56 e 1956/57): "[*1] Mahendra Police Club
  were renamed Nepal Police Club" (RSSSF 2010); "Nepal Police Club (Kathmandu) [founded as Mahendra Police Club]", 1952
  (lista de fundação); a Wikipédia liga a "Police Force" ao artigo do Nepal Police F.C. e conta os 5 títulos do clube
  (1955/56, 1956/57, 2006/07 com "(3)", 2010 e 2011). A lista de campeões da RSSSF conta a "Police Force" à parte (2) e
  o Nepal Police Club com 3: fica o time da polícia num clube só, a confirmar. A Nepal Police Force, o time da polícia,
  já ganhava o Ram Janaki, o torneio que deu origem à liga, por volta de 1950 (RSSSF).
- Tribhuvan Army Club = Nepal Army Club (2011 a 2019/20) = "Army XI" (1957/58): "Nepal Army Club (Kathmandu) [founded as
  Army XI Club; later called Tribhuvan Army Club]", 1951 (lista de fundação); "[*] Nepal Army Club reverted to their former
  name Tribhuvan Army Club" (RSSSF 2021/22); a Wikipédia liga o "Army XI" ao artigo do Nepal Army F.C. A lista de campeões
  da RSSSF conta o Army XI à parte (1), mas só lista o nome da época. Confirmado em 24/12/2026: a lista de fundação diz
  com todas as letras que o Nepal Army Club foi "founded as Army XI Club" (troca de nome, D-29 a 3). "Tribhuwan Army
  Club" (2006/07) é grafia.
- Sankata Club = Sankata Boys Sports Club = Sankata Boys Club (os títulos de 1980, 1983 e 1985) = SBSC Sankata (1985) =
  Sankata Kathmandu Mall Club (2010, "[*2] Sankata Boys Sports Club were renamed Sankata Kathmandu Mall Club") = "Sankata
  Badge SC" (2000, a tabela; nos jogos, "Sankata"); hoje Sankata FC (Wikipédia).
- APF FC = Nepal Armed Police Force Club (2010, 2011) = Nepal Armed Police Force Team (2012/13, 2013/14) = Nepal APF =
  Armed Police Force (2006/07) = Gyanendra APF Team (2005/06, "[APF = Armed Police Force]"): o time da Polícia Armada,
  "Armed Police Force Club (Kathmandu)", 2001 (lista de fundação; a Wikipédia dá 24/10/2001).
- Himalayan Sherpa Club = Yeti Himalayan Sherpa Club (2011 a 2013/14; o "Yeti" é o patrocínio, a Yeti Airlines): fundado em
  25/09/2006 (lista de fundação e Wikipédia).
- Madhyapur Youth Association = Iceberg Madhayapur Youth Association (2012/13; "Iceberg" é o patrocínio), de Thimi
  (Bhaktapur).
- Bansbari Club = Mahindra Bansbari Club/FC (2011, 2012/13; "Mahindra" é o patrocínio) = "Bansbari" (2000): "Mahindra
  Bansbari Club (Kathmandu)", 1980 (lista de fundação).
- Three Star Club = Nabil Three Star Club (2010; "Nabil" é o banco patrocinador) = "Three Star (Patan)" (1997).
- Friends Club = NIB Friends Club (2010; "NIB = Nepal Investment Bank"). O Friends Union, campeão de 1967/68, é outro
  clube: o Friends Club é de 16/05/1972 (lista de fundação e Wikipédia).
- Jawalakhel Youth Club = Samsung Jawalakhel Youth Club (2010).
- Machhindra FC = Machhindra Club (2010, 2011).
- Mahabir Club = Mahavir Club (2004).
- Saraswati Youth Club = Saraswoti Youth Club/YC = Saraswoti Club (2011): de Koteshwor, Kathmandu, 1977.
- Naxal Yuwa Mandal = Naxal Youth Alliance = Naxal YA (2003) = Naxal Yuwa (1997) = "Naxal" (2000): "Naxal Yuba Mandal
  (Kathmandu)", 1975 (lista de fundação); "Youth Alliance" é a tradução de "Yuwa Mandal".
- Ranipokhari Corner Team = Rani Pokhari (RCT) = RCT = Ranipokhari CT. O Annapurna Club, campeão de 1977 e 1982, fica à
  parte: a RSSSF e a Wikipédia contam os títulos dele separados (Annapurna 2, Ranipokhari 5 ou 6); o artigo da Wikipédia
  do Ranipokhari diz "also known as Annapurna Club R.C.T. (after merge with Annapurna Club)", sem data e sem fonte (a
  confirmar). Em 1985 o Annapurna foi o 3º e o Ranipokhari não aparece entre os 4 primeiros.
- Manang Marshyangdi Club = Manang Marsyangdi = Manang Marsyandi: um clube só (de Kathmandu; a lista de clubes atuais da
  Wikipédia o põe em Pokhara, para onde se mudou).
- Brigade Boys Club ≠ Boys Sports Club: a lista de fundação diz "Brigade Boys Club (Lalitpur) [founded as Boys Sport
  Club]", de 1987, mas o Boys Sports Club (Kathmandu, 1979) jogou a A-Division de 1985 a 2003 enquanto o Brigade Boys
  jogava a B-Division (2000: 3º da B, com o Boys Sports na A): são dois clubes.
- Boudha FC: o de 2005/06 e o de 2011 a 2012/13 são o mesmo (o mesmo nome, de Kathmandu). A lista de fundação dá 2011,
  mas o clube já existia: confirmado em 24/12/2026 pelo The Himalayan Times de 14/12/2008 ("Boudha FC promoted": "Boudha
  Football Club got promoted to the upper Division", "Boudha are back into the top flight after three years").
- FC Khumaltar = Khumaltar Youth Club (2023; "known until 2023 as Khumaltar Youth Club", Wikipédia).
- Os excluídos de 2018/19 sem jogos (Far Western, Jagadamba Lumbini, Jhapa XI, Morang FC) ficam fora do pacote.
Nome de exibição: o nome atual sem o patrocínio, com o "Club" ou o "FC" quando faz parte do nome ("Three Star Club",
"Friends Club", "Machhindra FC"). Nenhum nome existe no banco nem nos outros pacotes (conferido em 23/12/2026).

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região (província), país).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, tuple[str, str, str]] = {
    "Annapurna Club": ("Kathmandu", "Bagmati", "NEP"),
    "APF FC": ("Kathmandu", "Bagmati", "NEP"),
    "Bansbari Club": ("Kathmandu", "Bagmati", "NEP"),
    "Bidya Byama": ("", "", "NEP"),
    "Boudha FC": ("Kathmandu", "Bagmati", "NEP"),
    "Boys Sports Club": ("Kathmandu", "Bagmati", "NEP"),
    "Boys Union Club": ("Kathmandu", "Bagmati", "NEP"),
    "Brigade Boys Club": ("Lalitpur", "Bagmati", "NEP"),
    "Church Boys United": ("Lalitpur", "Bagmati", "NEP"),
    "Chyasal Youth Club": ("Lalitpur", "Bagmati", "NEP"),
    "Deurali Club": ("", "", "NEP"),
    "FC Khumaltar": ("Lalitpur", "Bagmati", "NEP"),
    "Friends Club": ("Lalitpur", "Bagmati", "NEP"),
    "Friends Union": ("", "", "NEP"),
    "Himalayan Sherpa Club": ("Kathmandu", "Bagmati", "NEP"),
    "Jawalakhel Youth Club": ("Lalitpur", "Bagmati", "NEP"),
    "Kathmandu Club": ("Kathmandu", "Bagmati", "NEP"),
    "Koilapani Polestar Club": ("Koilapani", "", "NEP"),
    "Machhindra FC": ("Kathmandu", "Bagmati", "NEP"),
    "Madhyapur Youth Association": ("Thimi", "Bagmati", "NEP"),
    "Mahabir Club": ("Kathmandu", "Bagmati", "NEP"),
    "Manang Marshyangdi Club": ("Kathmandu", "Bagmati", "NEP"),
    "Naxal Yuwa Mandal": ("Kathmandu", "Bagmati", "NEP"),
    "Nepal Police Club": ("Kathmandu", "Bagmati", "NEP"),
    "New Road Team": ("Kathmandu", "Bagmati", "NEP"),
    "Ranipokhari Corner Team": ("Kathmandu", "Bagmati", "NEP"),
    "Sankata Club": ("Kathmandu", "Bagmati", "NEP"),
    "Saraswati Youth Club": ("Kathmandu", "Bagmati", "NEP"),
    "Satdobato Youth Club": ("Lalitpur", "Bagmati", "NEP"),
    "Sunakhari Athletic Club": ("", "", "NEP"),
    "Swayambhu Club": ("Kathmandu", "Bagmati", "NEP"),
    "Three Star Club": ("Lalitpur", "Bagmati", "NEP"),
    "Tribhuvan Army Club": ("Kathmandu", "Bagmati", "NEP"),
    "United Youth Club": ("Kathmandu", "Bagmati", "NEP"),
}

# chave (sem acento, sem "FC"/"Club", só letras e números) -> exibição; ou uma função da temporada
REGRAS: dict[str, object] = {
    "annapurna": "Annapurna Club",
    "apf": "APF FC", "nepalapf": "APF FC", "armedpoliceforce": "APF FC", "nepalarmedpoliceforce": "APF FC",
    "nepalarmedpoliceforceteam": "APF FC", "gyanendraapfteam": "APF FC", "apfteam": "APF FC", "nepalapfclub": "APF FC",
    "bansbari": "Bansbari Club", "mahindrabansbari": "Bansbari Club",
    "bidyabyama": "Bidya Byama",
    "boudha": "Boudha FC",
    "boyssports": "Boys Sports Club", "boyssc": "Boys Sports Club", "boyssportskathmandu": "Boys Sports Club",
    "boysunion": "Boys Union Club", "boysuc": "Boys Union Club", "boysunionkathmandu": "Boys Union Club",
    "brigadeboys": "Brigade Boys Club", "brigadeboyskathmandu": "Brigade Boys Club",
    "churchboysunited": "Church Boys United", "churchboys": "Church Boys United",
    "chyasalyouth": "Chyasal Youth Club", "chyasalyouthkathmandu": "Chyasal Youth Club", "chyasalyc": "Chyasal Youth Club",
    "deurali": "Deurali Club",
    "khumaltaryouth": "FC Khumaltar", "khumaltar": "FC Khumaltar",
    "friends": "Friends Club", "friendskathmandu": "Friends Club", "friendspatan": "Friends Club",
    "nibfriends": "Friends Club",
    "friendsunion": "Friends Union",
    "himalayansherpa": "Himalayan Sherpa Club", "yetihimalayansherpa": "Himalayan Sherpa Club",
    "himalayansherpakathmandu": "Himalayan Sherpa Club",
    "jawalakhelyouth": "Jawalakhel Youth Club", "jawalakhelyc": "Jawalakhel Youth Club", "jawalakhalyc": "Jawalakhel Youth Club",
    "jawalakhelyouthpatan": "Jawalakhel Youth Club", "jawalakhelyouthkathmandu": "Jawalakhel Youth Club",
    "samsungjawalakhelyouth": "Jawalakhel Youth Club", "jawalakhel": "Jawalakhel Youth Club",
    "kathmandu": "Kathmandu Club",
    "koilapanipolestar": "Koilapani Polestar Club",
    "machhindra": "Machhindra FC", "machhindrakathmandu": "Machhindra FC",
    "icebergmadhayapuryouthassociation": "Madhyapur Youth Association", "icebergmya": "Madhyapur Youth Association",
    "madhyapuryouthassociation": "Madhyapur Youth Association",
    "mahabir": "Mahabir Club", "mahavir": "Mahabir Club",
    "manangmarshyangdi": "Manang Marshyangdi Club", "manangmarsyangdi": "Manang Marshyangdi Club",
    "manangmarsyandi": "Manang Marshyangdi Club", "manangmarshyangdikathmandu": "Manang Marshyangdi Club",
    "manangmarsyangdikathmandu": "Manang Marshyangdi Club",
    "naxal": "Naxal Yuwa Mandal", "naxalya": "Naxal Yuwa Mandal", "naxalyouthalliance": "Naxal Yuwa Mandal",
    "naxalyuwa": "Naxal Yuwa Mandal", "naxalyuwamandal": "Naxal Yuwa Mandal", "naxalyuwakathmandu": "Naxal Yuwa Mandal",
    "nepalpolice": "Nepal Police Club", "nepalpolicekathmandu": "Nepal Police Club", "mahendrapolice": "Nepal Police Club",
    "mahendrapc": "Nepal Police Club", "policeforce": "Nepal Police Club",
    "newroadteam": "New Road Team", "nrt": "New Road Team", "newroadteamkathmandu": "New Road Team",
    "ranipokharicornerteam": "Ranipokhari Corner Team", "ranipokharicorner": "Ranipokhari Corner Team",
    "ranipokharict": "Ranipokhari Corner Team", "ranipokharircct": "Ranipokhari Corner Team", "rct": "Ranipokhari Corner Team",
    "ranipokharircts": "Ranipokhari Corner Team", "ranipokharirct": "Ranipokhari Corner Team",
    "ranipokharicornerteamkathmandu": "Ranipokhari Corner Team", "ranipokhari": "Ranipokhari Corner Team",
    "sankata": "Sankata Club", "sankatabadgesc": "Sankata Club", "sankataboys": "Sankata Club",
    "sankataboyssports": "Sankata Club", "sankatabsc": "Sankata Club", "sankatakathmandumall": "Sankata Club",
    "sbscsankata": "Sankata Club", "sankatakathmandu": "Sankata Club", "sankataboyskathmandu": "Sankata Club",
    "saraswati": "Saraswati Youth Club", "saraswatiyouth": "Saraswati Youth Club", "saraswoti": "Saraswati Youth Club",
    "saraswotiyouth": "Saraswati Youth Club", "saraswotiyc": "Saraswati Youth Club",
    "saraswatiyouthkathmandu": "Saraswati Youth Club",
    "satdobatoyouth": "Satdobato Youth Club",
    "sunakhariathletic": "Sunakhari Athletic Club",
    "swayambhu": "Swayambhu Club",
    "threestar": "Three Star Club", "nabilthreestar": "Three Star Club", "threestarpatan": "Three Star Club",
    "threestarkathmandu": "Three Star Club", "threestarlalitpur": "Three Star Club",
    "tribhuvanarmy": "Tribhuvan Army Club", "tribhuwanarmy": "Tribhuvan Army Club", "nepalarmy": "Tribhuvan Army Club",
    "nepalarmykathmandu": "Tribhuvan Army Club", "armyxi": "Tribhuvan Army Club", "tribhuvan": "Tribhuvan Army Club",
    "unitedyouth": "United Youth Club", "unitedyouthkathmandu": "United Youth Club",
    # as grafias do ogol
    "khumaltaryuba": "FC Khumaltar", "sankataboyssc": "Sankata Club", "sherpa": "Himalayan Sherpa Club",
    # as grafias da Wikipédia (2011: "Swoyambhu Club" e "United Club", o United Youth Club da RSSSF, 17º, 1-3-13)
    "swoyambhu": "Swayambhu Club", "united": lambda tp: "United Youth Club" if tp == "2011" else None,
}


def chave(nome: str) -> str:
    """A chave da grafia: sem acento, sem a cidade entre parênteses ("(Kathmandu)", "(Patan)", "(Kathmandu?)"), sem
    "FC" e "Club", só letras e números ("Manang Marsyangdi (Kathmandu)" -> "manangmarsyangdi")."""
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\((kathmandu|lalitpur|patan)\??\)", " ", s)
    s = re.sub(r"\b(f\.?\s?c\.?|club|football club)\b", " ", s)
    return re.sub(r"[^a-z0-9]", "", s)


def clube(nome: str, tp: str) -> str | None:
    r = REGRAS.get(chave(nome))
    if callable(r):
        r = r(tp)
    return r


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    faltam = {c for r in REGRAS.values() if isinstance(r, str) for c in [r]} - set(CLUBES)
    print("sem CLUBES:", faltam)
