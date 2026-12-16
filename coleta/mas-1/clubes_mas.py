"""Identidade dos clubes da liga malaia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem "FC" e
sem patrocinador; os times estaduais levam o nome do estado (Selangor, Perak, Sabah). Os de outro país entram com o
país dele: Singapore FA e Lions XII (SGP), Brunei FA e DPMM (BRU).

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; a compra da vaga e a refundação geram
outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos artigos dos clubes
na Wikipédia em inglês (data/coleta/mas-1/wikipedia/clubes/, consulta de 16/12/2026):
- a privatização dos times das federações estaduais (2020-2021) é troca de nome: Kuala Lumpur City = Federal Territory
  (1974) = Kuala Lumpur FA; Selangor = Selangor FA; Sri Pahang = Pahang FA; Kedah Darul Aman = Kedah FA; Penang =
  Penang FA (Pulau Pinang; "Pulau Pinang E&O" em 2005/06, com o patrocinador); Perak = Perak FA; Sabah = Sabah FA;
  Negeri Sembilan = Negeri Sembilan FA ("NAZA" em 2005/06); Terengganu = Terengganu FA; Melaka United = Malacca FA
  (desfeito em 2022); Kelantan = Kelantan FA (desfeito em 2024); ATM = Armed Forces;
- Johor Darul Ta'zim = Johor FC = PKENJ ("founded in 1972 as PKENJ FC, renamed Johor FC in 1996", nome atual em 2013)
  ≠ Johor FA, o time estadual campeão de 1991 ("Johor"), que hoje é o Johor Darul Ta'zim II;
- separados: Kelantan ≠ Kelantan Darul Naim (= Kelantan United, de 2016) ≠ Kelantan The Real Warriors; Sarawak (o
  time da federação, desfeito em 2021) ≠ Sarawak United (comprado pela federação em 2019) ≠ Kuching City; Melaka United
  ≠ Melaka FC (2022) ≠ Melaka Telekom; Brunei FA (o time da federação do Brunei) ≠ DPMM (que "replaced the Brunei
  representative team" em 2005); Singapore FA (até 1994) ≠ Lions XII (2012-2015); T-Team ≠ Terengganu; PKNS ≠ Selangor;
  PKNP ≠ Perak; Petaling Jaya City (= MIFA, 2004) ≠ Selangor MPPJ;
- a confirmar: o "Air Force" de 1988 (a Força Aérea; o Armed Forces não joga nesse ano) fica separado do ATM.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, estado, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "ATM": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
    "Brunei FA": ("Bandar Seri Begawan", "Brunei-Muara", "BRU"),
    "DPMM": ("Bandar Seri Begawan", "Brunei-Muara", "BRU"),
    "Felda United": ("Jengka", "Pahang", "MAS"),
    "Harimau Muda A": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
    "Imigresen": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
    "Johor Darul Ta'zim": ("Johor Bahru", "Johor", "MAS"),
    "Johor FA": ("Johor Bahru", "Johor", "MAS"),
    "Kedah Darul Aman": ("Alor Setar", "Kedah", "MAS"),
    "Kelantan": ("Kota Bharu", "Kelantan", "MAS"),
    "Kelantan Darul Naim": ("Kota Bharu", "Kelantan", "MAS"),
    "Kelantan The Real Warriors": ("Kota Bharu", "Kelantan", "MAS"),
    "Kuala Lumpur City": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
    "Kuala Muda Naza": ("Sungai Petani", "Kedah", "MAS"),
    "Kuching City": ("Kuching", "Sarawak", "MAS"),
    "Lions XII": ("Singapura", "Singapura", "SGP"),
    "Melaka FC": ("Malacca City", "Malacca", "MAS"),
    "Melaka Telekom": ("Malacca City", "Malacca", "MAS"),
    "Melaka United": ("Malacca City", "Malacca", "MAS"),
    "Negeri Sembilan": ("Seremban", "Negeri Sembilan", "MAS"),
    "NS Chempaka": ("Seremban", "Negeri Sembilan", "MAS"),
    "Olympic 2000": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
    "PBAPP": ("George Town", "Penang", "MAS"),
    "PDRM": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
    "Penang": ("George Town", "Penang", "MAS"),
    "Perak": ("Ipoh", "Perak", "MAS"),
    "Perlis": ("Kangar", "Perlis", "MAS"),
    "Petaling Jaya City": ("Petaling Jaya", "Selangor", "MAS"),
    "PKNP": ("Ipoh", "Perak", "MAS"),
    "PKNS": ("Shah Alam", "Selangor", "MAS"),
    "Plus FC": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
    "Public Bank": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
    "Royal Malaysian Air Force": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
    "Sabah": ("Kota Kinabalu", "Sabah", "MAS"),
    "Sarawak": ("Kuching", "Sarawak", "MAS"),
    "Sarawak United": ("Kuching", "Sarawak", "MAS"),
    "Selangor": ("Shah Alam", "Selangor", "MAS"),
    "Selangor MPPJ": ("Petaling Jaya", "Selangor", "MAS"),
    "Sime Darby": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
    "Singapore FA": ("Singapura", "Singapura", "SGP"),
    "Sri Pahang": ("Kuantan", "Pahang", "MAS"),
    "T-Team": ("Kuala Terengganu", "Terengganu", "MAS"),
    "Terengganu": ("Kuala Terengganu", "Terengganu", "MAS"),
    "UiTM": ("Shah Alam", "Selangor", "MAS"),
    "UPB-MyTeam": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
}

# (expressão sobre a chave da grafia, clube); a chave é sem acento, minúscula, sem pontuação, sem a sigla da RSSSF entre
# parênteses ("JOHOR  (Joh)") e sem "fa"/"fc" no fim
REGRAS: list[tuple[str, str]] = [
    (r"^(atm|armed forces)$", "ATM"),
    (r"^air force$", "Royal Malaysian Air Force"),
    (r"^brunei( ds)?$", "Brunei FA"),
    (r"^((brunei )?dpmm( brunei)?)$", "DPMM"),
    (r"^felda united$", "Felda United"),
    (r"^harimau muda a$", "Harimau Muda A"),
    (r"^(imigresen|immigration)$", "Imigresen"),
    (r"^(darul ta ?zim|johor darul ta ?zim|johor)( fc)?$", None),   # resolvido em clube() (Johor x Johor FC)
    (r"^kedah( darul aman)?$", "Kedah Darul Aman"),
    (r"^kelantan$", "Kelantan"),
    (r"^kelantan (united|darul naim)$", "Kelantan Darul Naim"),
    (r"^kelantan (trw|the real warriors)$", "Kelantan The Real Warriors"),
    (r"^(federal te?re?ritory|wilayah perseketuan|kl|k lumpur|kuala l|kuala lumpur( city)?)$", "Kuala Lumpur City"),
    (r"^kuala muda( naza)?$", "Kuala Muda Naza"),
    (r"^kuching city$", "Kuching City"),
    (r"^((singapore )?lions ?xii)$", "Lions XII"),
    (r"^(malacca|melaka)( united)?$", "Melaka United"),
    (r"^(me(l|le)a?ka telekom|tm( melaka)?)$", "Melaka Telekom"),
    (r"^(n sembilan|negri( s| sem| sembilan)?|negeri sem(b|bilan)?)( naza)?$", "Negeri Sembilan"),
    (r"^ns chempaka$", "NS Chempaka"),
    (r"^olympic( 2000)?$", "Olympic 2000"),
    (r"^pbapp$", "PBAPP"),
    (r"^pdrm$", "PDRM"),
    (r"^(penang|pulau pinang)( e&o)?$", "Penang"),
    (r"^perak( ii)?$", "Perak"),
    (r"^perlis$", "Perlis"),
    (r"^(petaling jaya( city)?|pj rangers|pj city)$", "Petaling Jaya City"),
    (r"^pknp$", "PKNP"),
    (r"^pkns$", "PKNS"),
    (r"^(kl )?plus$", "Plus FC"),
    (r"^(selangor )?public bank$", "Public Bank"),
    (r"^sabah$", "Sabah"),
    (r"^sarawak$", "Sarawak"),
    (r"^sarawak united$", "Sarawak United"),
    (r"^selangor$", "Selangor"),
    (r"^(selangor )?mppj$", "Selangor MPPJ"),
    (r"^sime darby$", "Sime Darby"),
    (r"^singapo?u?ra?e?$", "Singapore FA"),
    (r"^(sri )?pahaa?ng$", "Sri Pahang"),
    (r"^(pbdkt )?t ?team$", "T-Team"),   # "T–Team" (travessão some na normalização)
    (r"^t?rengganu|^terengganu$", "Terengganu"),
    (r"^uitm$", "UiTM"),
    (r"^(upb )?myteam$|^upb myteam$", "UPB-MyTeam"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s{2,}\([a-z]{2,3}\)$", "", s)               # "JOHOR  (Joh)": a sigla da RSSSF
    s = re.sub(r"\s*\([^)]*\)$", "", s)                         # "(Kuala Lumpur)": a cidade
    s = s.replace("-", " ").replace("/", " ").replace("'", " ").replace("–", " ")
    s = re.sub(r"[.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\bfc ", "", s)                                 # "UPB FC MyTeam"
    s = re.sub(r" (fa|fc)$", "", s)
    s = re.sub(r"^johore$", "johor", s)
    return s.replace("ta zim", "tazim")


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` (`tp`, a temporada, fica pela interface das outras ligas)."""
    original = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    k = chave(nome)
    if re.fullmatch(r"(darul tazim|johor darul tazim|johor dt)", k):
        return "Johor Darul Ta'zim"
    if re.search(r"\bmelaka\s+fc\b", original):   # o clube de 2022; o "Melaka" de antes é o time da federação
        return "Melaka FC"
    if k == "johor":   # "Johor FC" é o JDT; "Johor" e "Johor FA", o time da federação
        return "Johor Darul Ta'zim" if re.search(r"johor\s+fc\b", original) else "Johor FA"
    for rx, c in REGRAS:
        if c and re.search(rx, k):
            return c
    return None
