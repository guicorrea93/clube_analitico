"""Clubes da liga do Brunei: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade.

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são as notas da
RSSSF ("[*1] MS PDB were renamed MS PPDB"), os artigos dos clubes na Wikipédia em inglês (data/coleta/bru-1/wikipedia/
clubes/) e o código do clube no ogol. As regras foram conferidas casando a tabela da RSSSF com os jogos e com a tabela da
Wikipédia pelos números (importar.py).

Os casos:
- MS ABDB = Brunei Armed Forces FC (2002) = Army (jogos de 2002) = Armed Forces (2003) = ABDB (Tutong) (2004, 2005/06)
  = "MS ABDB (Angkata Bersenjata Diraja Brunei)", o campeão de 1984: "ABDB = Angkatan Bersenjata Diraja Brunei (aka
  Armed Forces)" (RSSSF); o artigo da Wikipédia "Royal Brunei Armed Forces Sports Council" é o do mesmo time, e a tabela
  de 2002 da Wikipédia liga "Brunei Armed Forces FC" a ele. É o time das Forças Armadas.
- MS PPDB = MS PDB = PDB = Police Forces (2002) = Police: "MS PDB were renamed MS PPDB" (RSSSF 2021); "The Police Force
  Football Team were a founding member of the 2002 B-League" (Wikipedia, MS PPDB). O time da polícia (Gadong).
- DPMM = DPMM FC = DPMM FC (Jerudong): o clube 8796 do banco (o mesmo nome do mas-1 e do sgp-1). Jogou a liga do Brunei
  de 2002 a 2005/06 (desistiu em 2005/06 ao entrar na liga da Malásia; os jogos foram anulados) e em 2021.
- DPMM II = DPMM FC B (2020) = DPMM B = DPMM FC II (2024/25): o segundo time do DPMM ("established as a junior feeder
  team named Mahkota United" em 2002, Wikipedia, DPMM FC II; o "Makhota FC [junior feeder side of DMPP FC]" da RSSSF
  de 2002). Clube à parte do DPMM, como os times B. O ogol chama os dois de "DPMM FC" (13959): pela temporada.
- Indera = Indera FC = Indera SC: "formerly Kilat FC and Indera Football Association" (Wikipedia), de Kilanas.
- Wijaya = Wijaya United (2002, 2003) = Wijaya FC; "Wiyaya" (2003) é erro de digitação da RSSSF.
- Kota Ranger = Kota Rangers (2002) = "Kota Ranger FC", campeão de 1987 e de 1993: "formerly Perkota" e "having won two
  national championship playoffs ... in 1987 and 1993" (Wikipedia).
- Kasuka: o de 2002 a 2007/08 e o de 2016 em diante são o mesmo clube ("founded in 1993", "Reformation (2014-present)":
  o artigo da Wikipédia conta uma história só, de Kampong Sungai Kedayan). O ogol dá outro código (227139) ao de agora,
  mas não tem os jogos de antes. Confirmado em 24/12/2026 pelo perfil do clube na federação (the-fabd.com/team/kasuka-fc,
  no Web Archive de 10/12/2022): "Kasuka FC was established in 1993 ... remained in Brunei's top flight until the
  2007-08 season. They reformed in 2014 and made their way back into the Brunei Super League in 2016"; a FABD conta uma
  história só (a volta à atividade, sem clube novo). A RSSSF põe "(Tutong)" de 2004 a 2007/08 e "(Brunei-Muara
  district)" em 2002.
- Najip I-Team = Najip FC = Najip (2012/13 a 2016). Bakes (2017/18 em diante; "Najip" em 2017/18 e "Najip-Bakes FC" em
  2018/19) é outro clube: o BAKES FC (fundado em 2005 como PSUT-KHEDN, do Ministério do Interior) comprou o Najip
  ("an offer to purchase Najip FC ... taking on 40% of the players. The acquisition made it possible for BAKES to join
  the Super League"; "the name change was not approved until 2020", Wikipedia, BAKES FC): compra da vaga = outro clube
  (D-29 a). A RSSSF diz só "Najip I-Team were renamed Najip-Bakes" e "Najip-Bakes were renamed Bakes"; o ogol dá outro
  código ao Bakes (258650 contra 98650). A compra foi em 2017, antes de 2017/18: a federação (the-fabd.com/team/
  bakes-fc/, no Web Archive de 07/07/2022) diz que o dono do BAKES "was offered to buy Najip FC ... they voted to buy it
  over", "it paved the way for BAKES FC to enter the Super League ... just before the start of the season. They
  continued to play under the banner of Najip FC for two seasons before BAKES FC was approved last year" (texto de 2021):
  2017/18 e 2018/19 são do Bakes, com o nome Najip (decisão do Guilherme de 24/12/2026).
- IKLS-MB5 = IKLS = IKLS FC: "IKLS were renamed IKLS-MB5" (RSSSF 2020), depois da fusão com o Mulaut Ban 5 FC em 2017 (o
  clube ficou com a história do IKLS, Wikipedia). O Mulaut FC de 2002 e 2003 é outro clube.
- Majra United = Majra FC = Majra (2007/08 a 2014).
- LLRC = LLRC FT = Liang Lumut Recreation Club (Lumut, Belait).
- BSRC = BSRC FT = Brunei Shell FC: "founded in 2004 and originally known as Brunei Shell FT ... renamed as BSRC FT in
  2011" (Wikipedia, BSRC FC), de Panaga, Seria.
- Kuala Belait FC = Kuala Belait FT (2020) = KB: "Kuala Belait FT were renamed Kuala Belait FC" (RSSSF 2021), fundado em
  2019 (Wikipedia). O "Kuala Belait" campeão de 1988 fica à parte, "Kuala Belait (1988)" (decisão do Guilherme de
  23/12/2026: o campeão do distrito de Belait no playoff dos campeões distritais, que a Wikipédia liga sem fonte ao
  Kuala Belait FC, fundado 31 anos depois).
- Brunei Muara, o campeão de 1985/86 ("Daerah Brunei" na Wikipédia): o representante do distrito de Brunei-Muara no
  playoff, clube à parte (decisão do Guilherme de 23/12/2026).
- Muara Stars, o campeão de 1989 ("Muara Stars FC").
- Persatuan AKSE (2003, "AKSE") e AKSE Bersatu (2023 em diante) são clubes diferentes: o AKSE Bersatu "was founded in
  2012 from the merging of two Brunei-Muara district clubs, namely Persatuan AKSE ... and Setia Bersatu" (Wikipedia): a
  fusão fez um clube novo (D-29 a).
- Panchor Murai = Pancur Murai FC ("under the name MPK Pancur Murai", Wikipedia).
- Bandaran KB = Bandaran (Kuala Belait); IBM Bukok = Ikatan Belia Mukim Bukok = Bukok = Bokok = IBM Bokok (Temburong);
  Mengellela = Mengelella; NBT = NBT FC (Berakas); Lun Bawang = "Kun Bawang" (erro de digitação da RSSSF de 2003);
  KKSJ Penjara = Penjara (o time do Departamento de Prisões).
- Tabuan Muda: a seleção sub-21/sub-23 do Brunei (2015 a 2017/18 e 2020), como clube do Brunei (o Harimau Muda da
  Malásia no sgp-1 fez o mesmo).
Nomes de exibição sem o "FC"/"SC"/"FT", com o nome mais novo do clube (o antigo fica no nomes_fonte); o "DPMM" como o
banco.

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região (distrito), país).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, tuple[str, str, str]] = {
    "AH United": ("", "Brunei-Muara", "BRU"),
    "AKSE Bersatu": ("Kampong Setia", "Brunei-Muara", "BRU"),
    "AM Gunners": ("", "Brunei-Muara", "BRU"),
    "BSRC": ("Seria", "Belait", "BRU"),
    "Bakes": ("Bandar Seri Begawan", "Brunei-Muara", "BRU"),
    "Bandaran KB": ("Kuala Belait", "Belait", "BRU"),
    "Brunei Muara": ("", "Brunei-Muara", "BRU"),
    "DPMM": ("Bandar Seri Begawan", "Brunei-Muara", "BRU"),
    "DPMM II": ("Jerudong", "Brunei-Muara", "BRU"),
    "Hawa": ("", "", "BRU"),
    "IBM Bukok": ("Bokok", "Temburong", "BRU"),
    "IKLS-MB5": ("Bandar Seri Begawan", "Brunei-Muara", "BRU"),
    "Indera": ("Kilanas", "Brunei-Muara", "BRU"),
    "Jerudong": ("Jerudong", "Brunei-Muara", "BRU"),
    "KKSJ Penjara": ("", "", "BRU"),
    "Kamudi": ("", "Tutong", "BRU"),
    "Kasuka": ("Bandar Seri Begawan", "Brunei-Muara", "BRU"),
    "Kilanas": ("Kilanas", "Brunei-Muara", "BRU"),
    "Kota Ranger": ("Bandar Seri Begawan", "Brunei-Muara", "BRU"),
    "Kuala Belait (1988)": ("Kuala Belait", "Belait", "BRU"),
    "Kuala Belait FC": ("Kuala Belait", "Belait", "BRU"),
    "LLRC": ("Lumut", "Belait", "BRU"),
    "Lun Bawang": ("Batu Apoi", "Temburong", "BRU"),
    "MS ABDB": ("Tutong", "Tutong", "BRU"),
    "MS PPDB": ("Gadong", "Brunei-Muara", "BRU"),
    "Majra United": ("", "Brunei-Muara", "BRU"),
    "March United": ("Tutong", "Tutong", "BRU"),
    "Mengellela": ("", "Belait", "BRU"),
    "Menglait": ("Bandar Seri Begawan", "Brunei-Muara", "BRU"),
    "Muara Stars": ("Muara", "Brunei-Muara", "BRU"),
    "Mulaut": ("Mulaut", "Brunei-Muara", "BRU"),
    "NBT": ("Berakas", "Brunei-Muara", "BRU"),
    "Najip I-Team": ("", "Brunei-Muara", "BRU"),
    "Panchor Murai": ("Pancur Murai", "Brunei-Muara", "BRU"),
    "Persatuan AKSE": ("Kampong Setia", "Brunei-Muara", "BRU"),
    "Pesaka": ("", "Tutong", "BRU"),
    "QAF": ("Bandar Seri Begawan", "Brunei-Muara", "BRU"),
    "Rimba Star": ("Rimba", "Brunei-Muara", "BRU"),
    "Sabina": ("", "", "BRU"),
    "Sengkurong": ("Sengkurong", "Brunei-Muara", "BRU"),
    "Setia Perdana": ("Kampong Setia", "Brunei-Muara", "BRU"),
    "Tabuan Muda": ("", "", "BRU"),
    "Wijaya": ("Bandar Seri Begawan", "Brunei-Muara", "BRU"),
}

# chave (sem acento, sem "FC"/"SC"/"FT"/"Club", sem o que está entre parênteses, só letras e números) -> exibição; ou
# uma função da temporada
REGRAS: dict[str, object] = {
    "ahunited": "AH United",
    "aksebersatu": "AKSE Bersatu",
    "amgunners": "AM Gunners",
    "bsrc": "BSRC", "bruneishell": "BSRC",
    "bakes": "Bakes",
    "bandaran": "Bandaran KB", "bandarankb": "Bandaran KB",
    "bruneimuara": "Brunei Muara",
    "dpmmb": "DPMM II", "dpmmii": "DPMM II",
    "hawa": "Hawa",
    "ibmbokok": "IBM Bukok", "ibmbukok": "IBM Bukok", "ikatanbeliamukimbukok": "IBM Bukok", "bukok": "IBM Bukok",
    "bokok": "IBM Bukok",
    "ikls": "IKLS-MB5", "iklsmb5": "IKLS-MB5",
    "indera": "Indera",
    "jerudong": "Jerudong",
    "kksjpenjara": "KKSJ Penjara", "penjara": "KKSJ Penjara",
    "kamudi": "Kamudi",
    "kasuka": "Kasuka",
    "kilanas": "Kilanas",
    "kotaranger": "Kota Ranger", "kotarangers": "Kota Ranger",
    "kb": "Kuala Belait FC",
    "llrc": "LLRC", "liangl": "LLRC",
    "lunbawang": "Lun Bawang", "kunbawang": "Lun Bawang",
    "msabdb": "MS ABDB", "abdb": "MS ABDB", "adbd": "MS ABDB", "army": "MS ABDB", "armedforces": "MS ABDB",
    "bruneiarmedforces": "MS ABDB",
    "mspdb": "MS PPDB", "msppdb": "MS PPDB", "pdb": "MS PPDB", "ppdb": "MS PPDB", "police": "MS PPDB",
    "policeforces": "MS PPDB",
    "majra": "Majra United", "majraunited": "Majra United",
    "marchunited": "March United",
    "mengellela": "Mengellela", "mengelella": "Mengellela",
    "menglait": "Menglait",
    "muarastars": "Muara Stars",
    "mulaut": "Mulaut",
    "nbt": "NBT",
    "najipbakes": "Bakes",
    "panchormurai": "Panchor Murai", "pancurmurai": "Panchor Murai",
    "persatuanakse": "Persatuan AKSE",
    "pesaka": "Pesaka",
    "qaf": "QAF",
    "rimbastar": "Rimba Star",
    "sabina": "Sabina",
    "sengkurong": "Sengkurong",
    "setiaperdana": "Setia Perdana",
    "tabuanmuda": "Tabuan Muda", "tabuan": "Tabuan Muda", "tabuanu21": "Tabuan Muda",
    "wijaya": "Wijaya", "wijayaunited": "Wijaya", "wiyaya": "Wijaya",
    # os títulos dos artigos da Wikipédia que aparecem nas tabelas das temporadas
    "klianas": "Kilanas", "royalbruneipoliceforcesportscouncil": "MS PPDB",
    "royalbruneiarmedforcessportscouncil": "MS ABDB", "bruneinationalunder21footballteam": "Tabuan Muda",
    "bruneiprisonsdepartment": "KKSJ Penjara",
    # os nomes que dependem da temporada
    "dpmm": lambda tp: "DPMM II" if tp in ("2020", "2024/25") else "DPMM",   # o ogol chama o time B de "DPMM FC"
    "kualabelait": lambda tp: "Kuala Belait (1988)" if tp == "1988" else "Kuala Belait FC",
    "akse": lambda tp: "Persatuan AKSE" if tp < "2012" else "AKSE Bersatu",
    # o BAKES comprou o Najip em 2017 e jogou 2017/18 e 2018/19 com o nome dele (decisão do Guilherme de 24/12/2026)
    "najip": lambda tp: "Bakes" if tp >= "2017" else "Najip I-Team",
    "najipiteam": lambda tp: "Bakes" if tp >= "2017" else "Najip I-Team",
}


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\([^)]*\)", " ", s)   # "DPMM FC (Jerudong)", "MS ABDB (Angkata Bersenjata Diraja Brunei)"
    s = re.sub(r"\b(f\.?\s?c\.?|s\.?c\.?|ft|club|football club)\b", " ", s)
    s = re.sub(r"[^a-z0-9]", "", s)
    if s.startswith("liangl"):   # "Liang Lumut Recreation(al) Club"
        return "liangl"
    if s == "bruneishellrecreation":
        return "bsrc"
    return s


def clube(nome: str, tp: str) -> str | None:
    r = REGRAS.get(chave(nome))
    if callable(r):
        r = r(tp)
    return r


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    exib = {r for r in REGRAS.values() if isinstance(r, str)} | {"DPMM", "DPMM II", "Kuala Belait (1988)",
                                                                  "Kuala Belait FC", "Persatuan AKSE", "AKSE Bersatu",
                                                                  "Najip I-Team", "Bakes"}
    print("sem CLUBES:", exib - set(CLUBES), "| sem regra:", set(CLUBES) - exib)
