"""Cadastro dos clubes do campeonato iugoslavo (yug-1), 1923 a 1991/92.

Chave: o nome de exibição no painel, o título do artigo da Wikipédia (en) sem a sigla (FK, NK, HNK, SK, HŠK, JŠK, ŠK) e
sem o ano dos refundados ("Vojvodina", "Velež Mostar", "Concordia", "Jugoslavija", "Građanski Zagreb"). Os clubes que já
estão noutro cadastro ficam com a chave de lá: "Red Star Belgrade", "Partizan", "OFK Beograd", "Radnički Kragujevac"
(clubes_srb.py); "Dinamo Zagreb", "Hajduk Split", "Rijeka", "Osijek", "NK Zagreb", "Lokomotiva Zagreb", "Cibalia",
"RNK Split", "Varaždin", "Segesta" (clubes_cro.py); "Olimpija Ljubljana (1945)", "Maribor", "Nafta Lendava"
(clubes_svn.py). Ficam com a sigla ou o ano, para não confundir com outro clube: "Bačka 1901" (o "Bačka" do srb-1 é o de
Bačka Palanka), "ASK Primorje" (o "NK Primorje" e o "ND Primorje" do svn-1 são outros), "SK Ljubljana" (o "Ljubljana" do
svn-1 é outro), "SK Pobeda Skopje" (o de 1929; o link "Pobeda Skopje" vai para o Vardar). País: o de hoje (SRB, CRO,
SVN, BIH, MKD, MNE, KVX; ITA para o Ponziana de Trieste); YUG para as seleções do torneio de 1945.

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 22/12/2026, em data/coleta/yug-1/wikipedia/_redirecionamentos.json). Pelos
redirecionamentos, são o mesmo clube: BSK, Metalac Beograd e OFK Beograd; Pobeda Skopje (1946/47) e Vardar; Građanski Niš
e Radnički Niš; Sloga Novi Sad e Vojvodina; Proleter Osijek e Osijek; Kvarner e Rijeka; Odred e Olimpija; Borac Zagreb e
NK Zagreb; Dinamo Vinkovci e Cibalia; Somborski SK e Radnički Sombor; Slavija Varaždin e Varaždin; Galenika Zemun e Zemun.
O Građanski Zagreb (HŠK Građanski) e o HAŠK têm artigos próprios, separados do Dinamo Zagreb. O HAŠK das temporadas é
linkado ora como "HAŠK" (a sociedade), ora como "NK HAŠK" (o clube) e "HAŠK Mladost": o mesmo time, um clube só. O
"Priština" dos anos 1980 é o artigo "FC Prishtina" (chave "Prishtina"); o "FK Priština" do srb-1 (anos 1990) é outro
artigo. O "14. Oktobar" de 1946/47 é o Železničar Niš com outro nome (RSSSF: "renamed to 14. oktobar").

Links vermelhos e clubes só da RSSSF (as fases de grupos e de qualificação do entreguerras e o 1945/46): o nome da
RSSSF com a cidade ("Sparta Zemun", "Crnogorac Cetinje", "Građanski Osijek", "Hajduk Osijek"). O "Split" do
entreguerras é o RNK Split (o clube de 1912; clubes_cro.py faz o mesmo).

Nas fontes sem link: ALIAS (nome normalizado da RSSSF, com a cidade -> chave). Os nomes curtos das rodadas ("Radnički
N", "Crvena zvezda", "Proleter B") o importador acha entre os clubes da temporada.
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    # Sérvia
    "Red Star Belgrade": ["Belgrado", "SRB"], "Partizan": ["Belgrado", "SRB"], "OFK Beograd": ["Belgrado", "SRB"],
    "Vojvodina": ["Novi Sad", "SRB"], "Radnički Niš": ["Niš", "SRB"], "Radnički Kragujevac": ["Kragujevac", "SRB"],
    "Radnički Beograd": ["Belgrado", "SRB"], "Spartak Subotica": ["Subotica", "SRB"],
    "Proleter Zrenjanin": ["Zrenjanin", "SRB"], "Napredak Kruševac": ["Kruševac", "SRB"], "Rad": ["Belgrado", "SRB"],
    "Zemun": ["Belgrado", "SRB"], "Mačva Šabac": ["Šabac", "SRB"], "Borac Čačak": ["Čačak", "SRB"],
    "Bor": ["Bor", "SRB"], "Crvenka": ["Crvenka", "SRB"], "Novi Sad": ["Novi Sad", "SRB"],
    "Naša Krila Zemun": ["Belgrado", "SRB"], "Železničar Niš": ["Niš", "SRB"], "Jugoslavija": ["Belgrado", "SRB"],
    "BASK": ["Belgrado", "SRB"], "Jedinstvo Beograd": ["Belgrado", "SRB"], "Soko Beograd": ["Belgrado", "SRB"],
    "Sparta Zemun": ["Belgrado", "SRB"], "Bačka 1901": ["Subotica", "SRB"], "SAND Subotica": ["Subotica", "SRB"],
    "ŽAK Subotica": ["Subotica", "SRB"], "ŽAK Kikinda": ["Kikinda", "SRB"], "NAK Novi Sad": ["Novi Sad", "SRB"],
    "Radnički Sombor": ["Sombor", "SRB"], "Slavija Sombor": ["Sombor", "SRB"], "Tri Zvezde Apatin": ["Apatin", "SRB"],
    "Obilić Veliki Bečkerek": ["Zrenjanin", "SRB"], "ŽSK Veliki Bečkerek": ["Zrenjanin", "SRB"],
    "PSK Pančevo": ["Pančevo", "SRB"], "Sinđelić Niš": ["Niš", "SRB"], "Jedinstvo Smederevo": ["Smederevo", "SRB"],
    "Prishtina": ["Pristina", "KVX"], "Trepça": ["Mitrovica", "KVX"],
    # Croácia
    "Dinamo Zagreb": ["Zagreb", "CRO"], "Hajduk Split": ["Split", "CRO"], "Rijeka": ["Rijeka", "CRO"],
    "Osijek": ["Osijek", "CRO"], "NK Zagreb": ["Zagreb", "CRO"], "Lokomotiva Zagreb": ["Zagreb", "CRO"],
    "Cibalia": ["Vinkovci", "CRO"], "RNK Split": ["Split", "CRO"], "Varaždin": ["Varaždin", "CRO"],
    "Segesta": ["Sisak", "CRO"], "Trešnjevka": ["Zagreb", "CRO"], "Građanski Zagreb": ["Zagreb", "CRO"],
    "HAŠK": ["Zagreb", "CRO"], "Concordia": ["Zagreb", "CRO"], "Viktorija Zagreb": ["Zagreb", "CRO"],
    "Slavija Osijek": ["Osijek", "CRO"], "Hajduk Osijek": ["Osijek", "CRO"], "Građanski Osijek": ["Osijek", "CRO"],
    "Građanski Bjelovar": ["Bjelovar", "CRO"], "Bata Borovo": ["Borovo", "CRO"],
    # Eslovênia
    "Olimpija Ljubljana (1945)": ["Ljubljana", "SVN"], "Maribor": ["Maribor", "SVN"], "Nafta Lendava": ["Lendava", "SVN"],
    "Ilirija": ["Ljubljana", "SVN"], "ASK Primorje": ["Ljubljana", "SVN"], "SK Ljubljana": ["Ljubljana", "SVN"],
    "I. SSK Maribor": ["Maribor", "SVN"],
    # Bósnia e Herzegovina
    "Sarajevo": ["Sarajevo", "BIH"], "Željezničar Sarajevo": ["Sarajevo", "BIH"], "Velež Mostar": ["Mostar", "BIH"],
    "Sloboda Tuzla": ["Tuzla", "BIH"], "Čelik Zenica": ["Zenica", "BIH"], "Borac Banja Luka": ["Banja Luka", "BIH"],
    "Iskra Bugojno": ["Bugojno", "BIH"], "SAŠK Napredak": ["Sarajevo", "BIH"], "Slavija Sarajevo": ["Sarajevo", "BIH"],
    "Krajišnik Banja Luka": ["Banja Luka", "BIH"],
    # Macedônia do Norte
    "Vardar": ["Skopje", "MKD"], "Pelister": ["Bitola", "MKD"], "Rabotnički": ["Skopje", "MKD"], "Teteks": ["Tetovo", "MKD"],
    "Gragjanski Skopje": ["Skopje", "MKD"], "SSK Skopje": ["Skopje", "MKD"], "Jug Skopje": ["Skopje", "MKD"],
    "SK Pobeda Skopje": ["Skopje", "MKD"],
    # Montenegro
    "Budućnost Podgorica": ["Podgorica", "MNE"], "Sutjeska Nikšić": ["Nikšić", "MNE"], "Crnogorac Cetinje": ["Cetinje", "MNE"],
    # Itália (o Ponziana de Trieste, na liga de 1946/47 a 1948/49)
    "Ponziana": ["Trieste", "ITA"],
    # as seleções do torneio de 1945 (as seis repúblicas, a província da Vojvodina e o Exército)
    "Srbija": ["Belgrado", "YUG"], "Hrvatska": ["Zagreb", "YUG"], "Slovenija": ["Ljubljana", "YUG"],
    "Bosna i Hercegovina": ["Sarajevo", "YUG"], "Crna Gora": ["Cetinje", "YUG"], "Makedonija": ["Skopje", "YUG"],
    "Vojvodina (seleção)": ["Novi Sad", "YUG"], "Jugoslovenska armija": ["Belgrado", "YUG"],
}

# destino do link da Wikipédia (depois do redirecionamento) -> chave
LINKS = {
    "Red Star Belgrade": "Red Star Belgrade", "FK Partizan": "Partizan", "OFK Beograd": "OFK Beograd",
    "FK Vojvodina": "Vojvodina", "FK Radnički Niš": "Radnički Niš", "FK Radnički 1923": "Radnički Kragujevac",
    "FK Radnički Beograd": "Radnički Beograd", "FK Spartak Subotica": "Spartak Subotica",
    "FK Proleter Zrenjanin": "Proleter Zrenjanin", "FK Napredak Kruševac": "Napredak Kruševac", "FK Rad": "Rad",
    "FK Zemun": "Zemun", "FK Mačva Šabac": "Mačva Šabac", "FK Borac Čačak": "Borac Čačak", "FK Bor 1919": "Bor",
    "FK Crvenka": "Crvenka", "RFK Novi Sad 1921": "Novi Sad", "FK Naša Krila Zemun": "Naša Krila Zemun",
    "FK Železničar Niš": "Železničar Niš", "14. Oktobar Niš": "Železničar Niš", "SK Jugoslavija": "Jugoslavija",
    "FK BASK": "BASK", "SK Jedinstvo Beograd": "Jedinstvo Beograd", "FK Bačka 1901": "Bačka 1901",
    "SAND Subotica": "SAND Subotica", "ŽAK Subotica": "ŽAK Subotica", "FK ŽAK Kikinda": "ŽAK Kikinda",
    "NAK Novi Sad": "NAK Novi Sad", "FK Radnički Sombor": "Radnički Sombor", "FC Prishtina": "Prishtina",
    "KF Trepça": "Trepça", "Sparta Zemun": "Sparta Zemun",
    "GNK Dinamo Zagreb": "Dinamo Zagreb", "HNK Hajduk Split": "Hajduk Split", "HNK Rijeka": "Rijeka", "NK Osijek": "Osijek",
    "NK Zagreb": "NK Zagreb", "NK Lokomotiva Zagreb": "Lokomotiva Zagreb", "HNK Cibalia": "Cibalia", "RNK Split": "RNK Split",
    "NK Varaždin (1931–2015)": "Varaždin", "HNK Segesta": "Segesta", "NK Trešnjevka": "Trešnjevka",
    "HŠK Građanski Zagreb": "Građanski Zagreb", "HAŠK": "HAŠK", "NK HAŠK": "HAŠK", "Mladost (sports society)": "HAŠK",
    "HŠK Concordia": "Concordia", "JŠK Slavija Osijek": "Slavija Osijek", "Građanski Osijek": "Građanski Osijek",
    "NK Olimpija Ljubljana (1945–2005)": "Olimpija Ljubljana (1945)", "NK Maribor": "Maribor",
    "NK Nafta Lendava": "Nafta Lendava", "ND Ilirija 1911": "Ilirija", "ASK Primorje": "ASK Primorje",
    "SK Ljubljana": "SK Ljubljana", "NK Ljubljana": "SK Ljubljana", "Ljubljana": "SK Ljubljana",
    "FK Sarajevo": "Sarajevo", "FK Željezničar Sarajevo": "Željezničar Sarajevo", "FK Velež Mostar": "Velež Mostar",
    "FK Sloboda Tuzla": "Sloboda Tuzla", "NK Čelik Zenica": "Čelik Zenica", "FK Borac Banja Luka": "Borac Banja Luka",
    "NK Iskra Bugojno": "Iskra Bugojno", "NK SAŠK Napredak": "SAŠK Napredak", "FK Slavija Sarajevo": "Slavija Sarajevo",
    "ŠK Krajišnik Banja Luka": "Krajišnik Banja Luka",
    "FK Vardar": "Vardar", "FK Pelister": "Pelister", "FK Rabotnicki": "Rabotnički", "FK Teteks": "Teteks",
    "Gragjanski Skopje": "Gragjanski Skopje",
    "FK Budućnost Podgorica": "Budućnost Podgorica", "FK Sutjeska Nikšić": "Sutjeska Nikšić",
    "Crnogorac Cetinje": "Crnogorac Cetinje", "ASD Ponziana": "Ponziana",
}

# nome da RSSSF normalizado (com a cidade, como nas tabelas: "Hajduk (Split)" -> "hajduk split") -> chave
ALIAS: dict[str, str] = {
    "crvena zvezda beograd": "Red Star Belgrade", "crvena zvezda": "Red Star Belgrade", "c zvezda beograd": "Red Star Belgrade", "c zvezda": "Red Star Belgrade", "czvezda beograd": "Red Star Belgrade",
    "partizan beograd": "Partizan", "partizan": "Partizan", "ofk beograd": "OFK Beograd", "bsk beograd": "OFK Beograd",
    "bsk": "OFK Beograd", "metalac beograd": "OFK Beograd", "metalac": "OFK Beograd", "beograd": "OFK Beograd", "metalac b": "OFK Beograd",
    "vojvodina novi sad": "Vojvodina", "vojvodina": "Vojvodina", "sloga novi sad": "Vojvodina",
    "radnicki nis": "Radnički Niš", "gradjanski nis": "Radnički Niš", "radnicki kragujevac": "Radnički Kragujevac",
    "radnicki k": "Radnički Kragujevac", "radnicki beograd": "Radnički Beograd", "spartak subotica": "Spartak Subotica",
    "proleter zrenjanin": "Proleter Zrenjanin", "napredak krusevac": "Napredak Kruševac", "rad beograd": "Rad",
    "zemun": "Zemun", "galenika zemun": "Zemun", "macva sabac": "Mačva Šabac", "borac cacak": "Borac Čačak", "borac c": "Borac Čačak",
    "bor": "Bor", "crvenka": "Crvenka", "novi sad": "Novi Sad", "nasa krila zemun": "Naša Krila Zemun",
    "nasa krila": "Naša Krila Zemun", "zeleznicar nis": "Železničar Niš", "zeleznicar n": "Železničar Niš",
    "14 oktobar nis": "Železničar Niš", "jugoslavija beograd": "Jugoslavija", "jugoslavija beogr": "Jugoslavija",
    "jugoslavija": "Jugoslavija", "bask beograd": "BASK", "bask": "BASK", "jedinstvo beograd": "Jedinstvo Beograd",
    "jedinstvo": "Jedinstvo Beograd", "soko beograd": "Soko Beograd", "sparta zemun": "Sparta Zemun", "sparta": "Sparta Zemun",
    "backa subotica": "Bačka 1901", "sand subotica": "SAND Subotica", "zak subotica": "ŽAK Subotica",
    "zak velika kikinda": "ŽAK Kikinda", "zak kikinda": "ŽAK Kikinda", "nak novi sad": "NAK Novi Sad",
    "somborski sk": "Radnički Sombor", "slavija sombor": "Slavija Sombor", "tri zvezde apatin": "Tri Zvezde Apatin",
    "obilic vel beckerek": "Obilić Veliki Bečkerek", "obilic velbeckerek": "Obilić Veliki Bečkerek",
    "obilic veliki beckerek": "Obilić Veliki Bečkerek", "zsk veliki beckerek": "ŽSK Veliki Bečkerek",
    "psk pancevo": "PSK Pančevo", "sindjelic nis": "Sinđelić Niš", "jedinstvo smederevo": "Jedinstvo Smederevo",
    "jedinstvo s": "Jedinstvo Smederevo", "pristina": "Prishtina", "trepca kos mitrovica": "Trepča",
    "dinamo zagreb": "Dinamo Zagreb", "dinamo zg": "Dinamo Zagreb", "hajduk split": "Hajduk Split", "rijeka": "Rijeka", "kvarner rijeka": "Rijeka",
    "osijek": "Osijek", "proleter osijek": "Osijek", "nk zagreb": "NK Zagreb", "zagreb": "NK Zagreb",
    "lokomotiva zagreb": "Lokomotiva Zagreb", "dinamo vinkovci": "Cibalia", "split": "RNK Split", "rnk split": "RNK Split",
    "slavija varazdin": "Varaždin", "segesta sisak": "Segesta", "tresnjevka zagreb": "Trešnjevka",
    "gradjanski zagreb": "Građanski Zagreb", "ggradjanski osijek": "Građanski Osijek", "hask zagreb": "HAŠK", "hask": "HAŠK",
    "konkordija zagreb": "Concordia", "concordia zagreb": "Concordia", "konkordija": "Concordia",
    "viktorija zagreb": "Viktorija Zagreb", "slavija osijek": "Slavija Osijek", "hajduk osijek": "Hajduk Osijek",
    "gradjanski osijek": "Građanski Osijek", "gradjanski bjelovar": "Građanski Bjelovar", "bata borovo": "Bata Borovo",
    "bata": "Bata Borovo", "olimpija ljubljana": "Olimpija Ljubljana (1945)", "odred ljubljana": "Olimpija Ljubljana (1945)",
    "maribor": "Maribor", "nafta lendava": "Nafta Lendava", "nafta donja lendava": "Nafta Lendava",
    "ilirija ljubljana": "Ilirija", "primorje ljubljana": "ASK Primorje", "ljubljana": "SK Ljubljana",
    "i ssk maribor": "I. SSK Maribor",
    "sarajevo": "Sarajevo", "fk sarajevo": "Sarajevo", "zeljeznicar sarajevo": "Željezničar Sarajevo",
    "velez mostar": "Velež Mostar", "sloboda tuzla": "Sloboda Tuzla", "celik zenica": "Čelik Zenica",
    "borac banja luka": "Borac Banja Luka", "iskra bugojno": "Iskra Bugojno", "sask sarajevo": "SAŠK Napredak",
    "sask": "SAŠK Napredak", "slavija sarajevo": "Slavija Sarajevo", "krajisnik b luka": "Krajišnik Banja Luka",
    "krajisnik banja luka": "Krajišnik Banja Luka",
    "vardar skopje": "Vardar", "pobeda skopje": "Vardar", "pelister bitola": "Pelister", "rabotnicki skopje": "Rabotnički",
    "teteks tetovo": "Teteks", "gradjanski skoplje": "Gragjanski Skopje", "gradjanski skopje": "Gragjanski Skopje",
    "gragjanski skoplje": "Gragjanski Skopje", "ssk skoplje": "SSK Skopje", "ssk skopje": "SSK Skopje",
    "jug skoplje": "Jug Skopje", "buducnost titograd": "Budućnost Podgorica", "sutjeska niksic": "Sutjeska Nikšić",
    "crnogorac cetinje": "Crnogorac Cetinje", "poncijana trst": "Ponziana", "ponziana trieste": "Ponziana",
    "serbia": "Srbija", "croatia": "Hrvatska", "slovenia": "Slovenija", "bosnia and herzegovina": "Bosna i Hercegovina",
    "montenegro": "Crna Gora", "macedonia": "Makedonija", "yugoslav army": "Jugoslovenska armija",
}

# (sem refundados que precisem da temporada)
FAMILIAS: list[list[str]] = []


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    s = s.replace("đ", "dj").replace("Đ", "Dj")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_ALIAS = {_normal(k): v for k, v in ALIAS.items()}
_ALIAS.update({_normal(k): k for k in CLUBES if _normal(k) not in _ALIAS})


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return LINKS.get(a, a if a in CLUBES else None)


def esd(nome: str, temporada: str | None = None) -> str | None:
    """Nome da RSSSF ("Hajduk (Split)", "Crvena zvezda (Beograd)") -> chave; os nomes curtos ficam para o importador."""
    n = _normal(nome)
    if n in _ALIAS:
        return _ALIAS[n]
    n2 = re.sub(r"^(?:fk|nk|sk|ofk|hnk|gnk)\s+", "", n)
    return _ALIAS.get(n2)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return None


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
