"""Cadastro dos clubes húngaros (hun-1).

Chave: o nome de exibição no painel ("Ferencváros", "MTK", "Újpest", "Honvéd", "Vasas", "Győri ETO"), conferido nos
outros pacotes ("MAC" já é um clube do Paraná: aqui "Magyar AC"). O VSS Košice (1939/40, Kassa anexada) é o mesmo do
tch-1, de propósito. Os clubes das regiões anexadas na guerra (1938-1944) têm o país de hoje: Nagyváradi AC (Oradea) e
Kolozsvári AC (Cluj-Napoca), ROU; Újvidéki AC (Novi Sad), SRB; VSS Košice, SVK.

Identidade (09/12/2026): pelo alvo do link da Wikipédia em cada temporada (LINKS), seguindo os redirecionamentos. Pelos
links, são o mesmo clube: Kispest, Kispest-Honvéd e Budapest Honvéd; Videoton, Fehérvár e Vidi; MTK, Hungária, Bástya e
Vörös Lobogó; Dunaferr e Dunaújváros FC (1952); Salgótarjáni SE e Salgótarjáni BTC (o link "Salgótarján", à cidade,
também). Separados: Dunaújváros FC (1952) e Dunaújváros PASE (1998); Szegedi AK, Szegedi EAC e Szeged LC. O SZEOL
(Szegedi EOL, 1975/76-1976/77) é o Szegedi EAC (HUN1-005). Zugló (D-71): o VII. Kerületi SC (1920/21-1921/22, o artigo
"Turul FC") e o Zuglói AC (até a fusão de 1923, que continua o Zuglói AC) são dois cadastros; o Zuglói MADISZ de 1945 e
1945/46 é o Zuglói SE (na 1ª fase de 1945/46 o link vai ao Zuglói AC: corrigido no importador, LINK_TEMPORADA).
Correções aos links: o artigo do Dunaújváros PASE (1998), usado em 1969, 1977/78 e de 1998/99 a 2002/03, é o clube de
1952 (o PASE só jogou a 1ª divisão em 2014/15); o "MOGÜRT" de 1947/48 ligado à fábrica Ikarus na matriz é o FőTAXI da
tabela; "FC Nagykanizsa" e "Nagykanizsai Olajbányász" são o mesmo time em 1994/95 ("Nagykanizsa"). Szombathelyi AK,
Pécsi BTC e Nagykanizsai TE só aparecem na fase nacional da era amadora (RSSSF).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave), para o ogol, a RSSSF e a ESPN.
FAMILIAS: clubes que o ogol junta num código e a Wikipédia separa; o importador escolhe o membro que está nas tabelas.
"""
from __future__ import annotations

import re
import unicodedata

CLUBES = {
    # só na fase nacional da era amadora (RSSSF)
    'Szombathelyi AK': ['Szombathely', 'HUN'], 'Pécsi BTC': ['Pécs', 'HUN'], 'Nagykanizsai TE': ['Nagykanizsa', 'HUN'],
    'Balmazújváros': ['Balmazújváros', 'HUN'], '33 FC': ['Budapeste', 'HUN'], 'BAK': ['Budapeste', 'HUN'],
    'BEAC': ['Budapeste', 'HUN'], 'BKV Előre': ['Budapeste', 'HUN'], 'BTC': ['Budapeste', 'HUN'],
    'BVSC': ['Budapeste', 'HUN'], 'Budafok': ['Budapeste', 'HUN'], 'Budapesti SC': ['Budapeste', 'HUN'],
    'Csepel': ['Budapeste', 'HUN'], 'Duna SK': ['Budapeste', 'HUN'], 'Dózsa MaDISz': ['Budapeste', 'HUN'],
    'Elektromos': ['Budapeste', 'HUN'], 'Erzsébeti Spartacus': ['Budapeste', 'HUN'],
    'Erzsébeti TC': ['Budapeste', 'HUN'], 'Ferencváros': ['Budapeste', 'HUN'], 'FőTAXI': ['Budapeste', 'HUN'],
    'Fővárosi TK': ['Budapeste', 'HUN'], 'Gamma FC': ['Budapeste', 'HUN'], 'Ganz-MÁVAG': ['Budapeste', 'HUN'],
    'Herminamezei AC': ['Budapeste', 'HUN'], 'Honvéd': ['Budapeste', 'HUN'], 'III. Kerületi TVE': ['Budapeste', 'HUN'],
    'Kelenföldi Textil': ['Budapeste', 'HUN'], 'Kispesti Textil': ['Budapeste', 'HUN'],
    'Kőbányai Barátság': ['Budapeste', 'HUN'], 'Lampart': ['Budapeste', 'HUN'], 'MAFC': ['Budapeste', 'HUN'],
    'MTK': ['Budapeste', 'HUN'], 'Magyar AC': ['Budapeste', 'HUN'], 'MÁVAG': ['Budapeste', 'HUN'],
    'MÚE': ['Budapeste', 'HUN'], 'Nemzeti SC': ['Budapeste', 'HUN'], 'Phöbus': ['Budapeste', 'HUN'],
    'Postás': ['Budapeste', 'HUN'], 'REAC': ['Budapeste', 'HUN'], 'Soroksár': ['Budapeste', 'HUN'],
    'Szentlőrinci AC': ['Budapeste', 'HUN'], 'Szürketaxi': ['Budapeste', 'HUN'],
    'Terézvárosi TC': ['Budapeste', 'HUN'], 'Testvériség': ['Budapeste', 'HUN'], 'Tungsram': ['Budapeste', 'HUN'],
    'Typographia': ['Budapeste', 'HUN'], 'Törekvés': ['Budapeste', 'HUN'], 'VAC': ['Budapeste', 'HUN'],
    'VII. Kerületi SC': ['Budapeste', 'HUN'], 'Vasas': ['Budapeste', 'HUN'], 'Volán': ['Budapeste', 'HUN'],
    'Vörös Meteor': ['Budapeste', 'HUN'], 'Zuglói AC': ['Budapeste', 'HUN'], 'Zuglói SE': ['Budapeste', 'HUN'],
    'Újpest': ['Budapeste', 'HUN'], 'Újpesti MTE': ['Budapeste', 'HUN'], 'Újpesti Törekvés': ['Budapeste', 'HUN'],
    'Békéscsaba': ['Békéscsaba', 'HUN'], 'Kolozsvári AC': ['Cluj-Napoca', 'ROU'], 'Bocskai': ['Debrecen', 'HUN'],
    'Debrecen': ['Debrecen', 'HUN'], 'Dorog': ['Dorog', 'HUN'], 'Dunaújváros FC': ['Dunaújváros', 'HUN'],
    'Dunaújváros PASE': ['Dunaújváros', 'HUN'], 'Eger SE': ['Eger', 'HUN'], 'Egri FC': ['Eger', 'HUN'],
    'Puskás Akadémia': ['Felcsút', 'HUN'], 'Gyirmót': ['Győr', 'HUN'], 'Győri ETO': ['Győr', 'HUN'],
    'Gázszer': ['Gárdony', 'HUN'], 'Kaposvár': ['Kaposvár', 'HUN'], 'Somogy FC': ['Kaposvár', 'HUN'],
    'Kazincbarcika': ['Kazincbarcika', 'HUN'], 'Kecskemét': ['Kecskemét', 'HUN'], 'Kiskőrös': ['Kiskőrös', 'HUN'],
    'Kisvárda': ['Kisvárda', 'HUN'], 'Komló': ['Komló', 'HUN'], 'VSS Košice': ['Košice', 'SVK'],
    'Mezőkövesd': ['Mezőkövesd', 'HUN'], 'Diósgyőr': ['Miskolc', 'HUN'], 'Miskolci AK': ['Miskolc', 'HUN'],
    'Miskolci VSC': ['Miskolc', 'HUN'], 'Perecesi TK': ['Miskolc', 'HUN'], 'Nagykanizsa': ['Nagykanizsa', 'HUN'],
    'Újvidéki AC': ['Novi Sad', 'SRB'], 'Nyíregyháza': ['Nyíregyháza', 'HUN'],
    'Nagyváradi AC': ['Oradea', 'ROU'], 'Paks': ['Paks', 'HUN'], 'Pápa': ['Pápa', 'HUN'], 'PVSK': ['Pécs', 'HUN'],
    'Pécs-Baranya': ['Pécs', 'HUN'], 'Pécsi MFC': ['Pécs', 'HUN'], 'Salgótarján': ['Salgótarján', 'HUN'],
    'Siófok': ['Siófok', 'HUN'], 'SFAC Sopron': ['Sopron', 'HUN'], 'Sopron': ['Sopron', 'HUN'],
    'Szeged LC': ['Szeged', 'HUN'], 'Szegedi AK': ['Szeged', 'HUN'], 'Szegedi EAC': ['Szeged', 'HUN'],
    'Szegedi EOL': ['Szeged', 'HUN'], 'Szegedi Honvéd': ['Szeged', 'HUN'], 'Szegedi VSE': ['Szeged', 'HUN'],
    'Szolnoki Légierő': ['Szolnok', 'HUN'], 'Szolnoki MÁV': ['Szolnok', 'HUN'], 'Haladás': ['Szombathely', 'HUN'],
    'Sabaria': ['Szombathely', 'HUN'], 'MÁV Előre': ['Székesfehérvár', 'HUN'], 'Videoton': ['Székesfehérvár', 'HUN'],
    'Tatabánya': ['Tatabánya', 'HUN'], 'Tiszakécske': ['Tiszakécske', 'HUN'], 'Tokodi Üveggyár': ['Tokod', 'HUN'],
    'Veszprém': ['Veszprém', 'HUN'], 'Vác': ['Vác', 'HUN'], 'Zalaegerszeg': ['Zalaegerszeg', 'HUN'],
    'Ózd': ['Ózd', 'HUN'],
}

# alvo do link da Wikipédia (en) -> chave
LINKS = {
    '33 FC': '33 FC', 'Anger réti SFAC 1900 SE': 'SFAC Sopron', 'BFC Siófok': 'Siófok', 'BKV Előre SC': 'BKV Előre',
    'BSZKRT': 'BKV Előre', 'BVSC Budapest': 'BVSC', 'Balmazújvárosi FC': 'Balmazújváros', 'Bocskai FC': 'Bocskai',
    'Budafoki LC': 'Budafok', 'Budafoki MTE': 'Budafok', 'Budapest Honvéd FC': 'Honvéd',
    'Budapest Honvéd SE': 'Honvéd', 'Budapesti AK': 'BAK', 'Budapesti EAC': 'BEAC', 'Budapesti MÁVAG SK': 'MÁVAG',
    'Budapesti Postás SE': 'Postás', 'Budapesti SC': 'Budapesti SC', 'Budapesti TC': 'BTC', 'Budapesti VSC': 'BVSC',
    'Békéscsaba 1912 Elöre SE': 'Békéscsaba', 'Békéscsaba 1912 Előre': 'Békéscsaba',
    'Békéscsaba 1912 Előre SE': 'Békéscsaba', 'Bőripari DSE': 'Duna SK', 'Csepel SC': 'Csepel',
    'Debreceni VSC': 'Debrecen', 'Diósgyőri VTK': 'Diósgyőr', 'Dorogi AC': 'Dorog', 'Dorogi Bányász': 'Dorog',
    'Dorogi FC': 'Dorog', 'Dorogi Tárna': 'Dorog', 'Dunaferr FC': 'Dunaújváros FC', 'Dunaferr SE': 'Dunaújváros FC',
    'Dunakanyar-Vác FC': 'Vác', 'Dunaújváros FC (1952)': 'Dunaújváros FC', 'Dunaújváros FC (1998)': 'Dunaújváros FC',
    'Dunaújváros PASE': 'Dunaújváros PASE', 'Dózsa MaDISz TE': 'Dózsa MaDISz', 'EMDSZ Sopron LC': 'SFAC Sopron',
    'Eger SE': 'Eger SE', 'Egri Dózsa SC': 'Egri FC', 'Egri FC': 'Egri FC', 'Elektromos FC': 'Elektromos',
    'Erzsébeti Spartacus MTK LE': 'Erzsébeti Spartacus', 'Erzsébeti TC': 'Erzsébeti TC', 'FC Fehérvár': 'Videoton',
    'FC Sopron': 'Sopron', 'FC Tatabánya': 'Tatabánya', 'FC VSS Košice': 'VSS Košice', 'FC Újpest': 'Újpest',
    'Fehérvár FC': 'Videoton', 'Ferencváros TC': 'Ferencváros', 'Ferencvárosi TC': 'Ferencváros',
    'Ferencvárosi TC (football)': 'Ferencváros', 'FŐTAXI SC': 'FőTAXI', 'Fővárosi TK': 'Fővárosi TK',
    'Gamma FC': 'Gamma FC', 'Ganz-MÁVAG SE': 'Ganz-MÁVAG', 'Gyirmót FC Győr': 'Gyirmót', 'Gyirmót SE': 'Gyirmót',
    'Győri ETO FC': 'Győri ETO', 'Győri Vasas ETO': 'Győri ETO', 'Gázszer FC': 'Gázszer',
    'Herminamezei AC': 'Herminamezei AC', 'III. Kerületi TUE': 'III. Kerületi TVE',
    'III. Kerületi TVE': 'III. Kerületi TVE', 'Ikarus Bus': 'FőTAXI', 'Kaposvári Rákóczi FC': 'Kaposvár',
    'Kazincbarcikai SC': 'Kazincbarcika', 'Kecskeméti TE': 'Kecskemét',
    'Kelenföldi Textilgyár SE': 'Kelenföldi Textil', 'Kiskőrösi FC': 'Kiskőrös', 'Kispest Honvéd FC': 'Honvéd',
    'Kispesti Textil SE': 'Kispesti Textil', 'Kisvárda FC': 'Kisvárda', 'Kolozsvár AC': 'Kolozsvári AC',
    'Komlói Bányász SK': 'Komló', 'Kőbányai Barátság': 'Kőbányai Barátság', 'Lampart FC': 'Lampart',
    'Lombard-Pápa TFC': 'Pápa', 'MTK Budapest': 'MTK', 'MTK Budapest FC': 'MTK', 'MTK Hungária FC': 'MTK',
    'Magyar AC': 'Magyar AC', 'Magyar Úszó Egylet': 'MÚE', 'Mezőkövesd-Zsóry SE': 'Mezőkövesd',
    'Mezőkövesdi SE': 'Mezőkövesd', 'Miskolci AK': 'Miskolci AK', 'Miskolci VSC': 'Miskolci VSC',
    'Műegyetemi AFC': 'MAFC', 'Nagykanizsa FC': 'Nagykanizsa', 'Nagykanizsai Olajbányász': 'Nagykanizsa',
    'Nagykanizsai Olajbányász SE': 'Nagykanizsa', 'Nagyváradi AC': 'Nagyváradi AC', 'Nemzeti SC': 'Nemzeti SC',
    'Nyíregyháza Spartacus': 'Nyíregyháza', 'Nyíregyháza Spartacus FC': 'Nyíregyháza', 'Paksi FC': 'Paks',
    'Paksi SE': 'Paks', 'Perecesi TK': 'Perecesi TK', 'Phöbus FC': 'Phöbus', 'Puskás Akadémia FC': 'Puskás Akadémia',
    'Pápai FC': 'Pápa', 'Pécs-Baranya FC': 'Pécs-Baranya', 'Pécsi Dózsa SC': 'Pécsi MFC', 'Pécsi MFC': 'Pécsi MFC',
    'Pécsi Mecsek FC': 'Pécsi MFC', 'Pécsi Vasutas SK': 'PVSK', 'Pécsi_MFC': 'Pécsi MFC', 'Rákospalotai EAC': 'REAC',
    'SZEOL': 'Szegedi EAC', 'Sabaria FC': 'Sabaria', 'Salgótarján': 'Salgótarján', 'Salgótarjáni BTC': 'Salgótarján',
    'Salgótarjáni SE': 'Salgótarján', 'Siofoki Bányász': 'Siófok', 'Somogy FC': 'Somogy FC', 'Soroksár FC': 'Soroksár',
    'Szeged LC': 'Szeged LC', 'Szegedi AK': 'Szegedi AK', 'Szegedi EAC': 'Szegedi EAC', 'Szegedi EOL': 'Szegedi EAC',
    'Szegedi Egységes Oktatási Labdarúgó SC': 'Szegedi EAC', 'Szegedi Honvéd SE': 'Szegedi Honvéd',
    'Szegedi VSE': 'Szegedi VSE', 'Szentlőrinci AC': 'Szentlőrinci AC', 'Szolnoki Légierő SK': 'Szolnoki Légierő',
    'Szolnoki MÁV': 'Szolnoki MÁV', 'Szolnoki MÁV FC': 'Szolnoki MÁV', 'Szombathely Lokomotív': 'Haladás',
    'Szombathelyi Haladas': 'Haladás', 'Szombathelyi Haladás': 'Haladás', 'Szombathelyi Haladás VSE': 'Haladás',
    'Székesfehérvári MÁV Előre SC': 'MÁV Előre', 'Szürketaxi FC': 'Szürketaxi', 'Tatabánya FC': 'Tatabánya',
    'Tatabányai Bányász SC': 'Tatabánya', 'Tatabányai SC': 'Tatabánya', 'Terézvárosi TC': 'Terézvárosi TC',
    'Testvériség SE': 'Testvériség', 'Tiszakécske FC': 'Tiszakécske', 'Tokodi Üveggyári SC': 'Tokodi Üveggyár',
    'Tungsram SC': 'Tungsram', 'Turul FC': 'VII. Kerületi SC', 'Typographia SC': 'Typographia', 'Törekvés SE': 'Törekvés',
    'VII. Kerületi SC': 'VII. Kerületi SC', 'Vasas SC': 'Vasas', 'Veszprémi LC': 'Veszprém', 'Videoton FC': 'Videoton',
    'Videoton SC': 'Videoton', 'Vidi FC': 'Videoton', 'Volán FC': 'Volán', 'Vác FC': 'Vác', 'Vác-Újbuda LTC': 'Vác',
    'Váci Izzó': 'Vác', 'Vívó és Atlétikai Club': 'VAC', 'Vörös Meteor Egyetértés SK': 'Vörös Meteor',
    'Zalaegerszegi TE': 'Zalaegerszeg', 'Zuglói AC': 'Zuglói AC', 'Zuglói SE': 'Zuglói SE', 'Ózdi Kohasz': 'Ózd',
    'Ózdi Kohász SE': 'Ózd', 'Újpest FC': 'Újpest', 'Újpesti MTE': 'Újpesti MTE',
    'Újpesti Törekvés SE': 'Újpesti Törekvés', 'Újvidéki AC': 'Újvidéki AC',
}

# código do clube no ogol -> chave (quando o nome não basta)
OGOL: dict[str, str] = {"263757": "Nagykanizsa", "9296": "Dunaújváros FC", "69640": "Dunaújváros PASE",
                        "51945": "Sopron"}
# nome normalizado (sem acento, minúsculas) -> chave, para o ogol e a RSSSF (tabelas, campeões, artilheiros). Os mais
# específicos primeiro; os nomes de época que a RSSSF abrevia ("Bp.Kinizsi" = Ferencváros em 1951-1955, "Bp.Dózsa" =
# Újpest, "KAC" = Kispest = Honvéd, "Bp.Bástya" = MTK em 1951-1952, "Bástya" = Szegedi AK em 1926-1931)
PADROES: list[tuple[str, str]] = [
    (r"^(utse|ujpesti torekves)", "Újpesti Törekvés"), (r"^ujpesti mte", "Újpesti MTE"),
    (r"^(kistext|kispesti textil)", "Kispesti Textil"), (r"^szegedi h(on|\b)", "Szegedi Honvéd"),
    (r"gyirmot", "Gyirmót"), (r"palhalma|\bpase\b", "Dunaújváros PASE"),
    (r"^(ftc|ferencvaros|ferencvarosi|bp ?kinizsi)", "Ferencváros"),
    (r"^(mtk|m t k|hungaria|bp ?bastya|voros lobogo)", "MTK"), (r"^bastya$", "Szegedi AK"),
    (r"^(ute|ujpest|ujpesti (te|dozsa)|u ?dozsa|bp ?dozsa)", "Újpest"),
    (r"^(kac|kispest|bp ?honved|budapest(i)? honved|honved)", "Honvéd"),
    (r"^(bp )?vasas($| sc| dh| danubius| ilzer| smirnoff)|^vasas", "Vasas"),
    (r"^(eto|gyor|gyori|raba|eto fc gyor)", "Győri ETO"), (r"^(csepel|csepeli wmfc|wmfc csepel)", "Csepel"),
    (r"^(dvsc|dmvsc|debr(eceni?)?( mvsc| vsc| vasutas)|debreceni$)", "Debrecen"), (r"^bocskai", "Bocskai"),
    (r"^(dimavag|diosgyor)", "Diósgyőr"), (r"^dorog", "Dorog"),
    (r"^(dunaferr|dunaujvaros|sztalin)", "Dunaújváros FC"), (r"^eger( se)?$", "Eger SE"), (r"^egri", "Egri FC"),
    (r"^(e m t k|emtk|erzsebeti spartacus)", "Erzsébeti Spartacus"), (r"^etc$", "Erzsébeti TC"),
    (r"^(fehervar|videoton|vidi|mol vidi|parmalat)", "Videoton"), (r"^gamma", "Gamma FC"), (r"^ganz", "Ganz-MÁVAG"),
    (r"^mavag$", "MÁVAG"), (r"^hac$", "Herminamezei AC"),
    (r"^(haladas|szombathelyi haladas|sz ?helyi)", "Haladás"), (r"^iii\.? ?ker", "III. Kerületi TVE"),
    (r"^(kaposvar|kaposvari|rakoczi|nabi|gabona)", "Kaposvár"), (r"^kassai", "VSS Košice"),
    (r"^kazincbarcika", "Kazincbarcika"), (r"^kecskemet", "Kecskemét"), (r"^kolozsvar", "Kolozsvári AC"),
    (r"^nagyvarad", "Nagyváradi AC"), (r"^ujvidek", "Újvidéki AC"), (r"^komlo", "Komló"),
    (r"^(lombard (fc )?tatabanya|tatabanya)", "Tatabánya"), (r"^(lombard[- ]?papa|papa)", "Pápa"),
    (r"^(mac|mac magyar|magyar atletikai)", "Magyar AC"), (r"^(matav|soproni vse)", "Sopron"),
    (r"^emdsz", "SFAC Sopron"), (r"^mezokovesd", "Mezőkövesd"), (r"^nagykanizsa(i olajbanyasz)?$", "Nagykanizsa"),
    (r"^(nsc|nemzeti)$", "Nemzeti SC"), (r"^(nyiregyhaz|nyirseg|nyvsc)", "Nyíregyháza"), (r"^paks", "Paks"),
    (r"^(pecsi (dozsa|msc|mecsek|lokom)|pmsc|pecs$)", "Pécsi MFC"), (r"^pecsi vsk", "PVSK"),
    (r"^pereces", "Perecesi TK"), (r"^(rakospalotai|reac)", "REAC"), (r"^salgot", "Salgótarján"),
    (r"^siofok", "Siófok"), (r"^somogy", "Somogy FC"), (r"^szeac", "Szegedi EAC"), (r"^szeol", "Szegedi EAC"),
    (r"^szentlorinc", "Szentlőrinci AC"), (r"^szolnoki leg", "Szolnoki Légierő"), (r"^szolnok", "Szolnoki MÁV"),
    (r"^sz ?vari mav", "MÁV Előre"), (r"^taxisok", "Szürketaxi"), (r"^ttc$", "Terézvárosi TC"),
    (r"^tokod", "Tokodi Üveggyár"), (r"^(vac|vaci izzo|dunakanyar)", "Vác"), (r"^vm egye", "Vörös Meteor"),
    (r"^(zte|zalaegersz|zalahus)", "Zalaegerszeg"), (r"^ozd", "Ózd"), (r"^budafok", "Budafok"), (r"^bvsc", "BVSC"),
    (r"^(bszkrt|bp ?elore)", "BKV Előre"), (r"^bp ?postas", "Postás"), (r"^attila$", "Miskolci AK"),
    (r"^budai 33", "33 FC"), (r"^bekescsaba", "Békéscsaba"), (r"^balmazujvaros", "Balmazújváros"),
    (r"^stadler", "Kiskőrös"), (r"^kiskoros", "Kiskőrös"), (r"^fov ?tk", "Fővárosi TK"),
]
FAMILIAS: list[list[str]] = []


def _normal(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_PADROES = [(re.compile(p), c) for p, c in PADROES]
_SIGLAS = {"fc", "bfc", "sc", "se", "ac", "sk", "te", "tc", "fk", "lc", "vsc", "1."}


def link(alvo: str | None, nome: str | None = None) -> str | None:
    return LINKS.get((alvo or "").strip())


def esd(nome: str) -> str | None:
    if "/" in (nome or ""):   # dois clubes na mesma linha ("Pécsi MSC / Haladás VSE"): sem um clube só
        return None
    n = _normal(nome)
    sem = " ".join(w for w in n.split() if w not in _SIGLAS)
    for x in (n, sem):
        if x in _INDICE:
            return _INDICE[x]
    for p, c in _PADROES:
        if p.search(n) or p.search(sem):
            return None if c == "?" else c
    return None


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return OGOL.get(str(codigo))


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
