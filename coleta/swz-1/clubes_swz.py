"""Identidade dos clubes de Essuatíni: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Mbabane Highlanders", "Royal Leopards",
  "Manzini Sundowns"); as formas curtas das páginas ("Highlanders", "Wanderers", "D Sundowns", "XI MiF", "Happy Stars",
  1999/00; os nomes cortados em 10 letras da tabela de confrontos de 1997, "Mbabane Sw", "Midas MbaC") e os erros de
  digitação ("Mbababe Highlanders", "Mbanane Swallows", "Mblambanyatsi Rovers", "Monemi Pirates") vão para o mesmo clube.
- Os que mudaram de nome são um só, pelas notas da RSSSF:
  Manzini Sundowns = Denver Sundowns ("Denver Sundowns were renamed Manzini Sundowns", 2005/06; "Manzini Sundowns
  reverted to their former name Denver Sundowns", 2019/20; "Denver Sundowns were renamed Manzini Sundowns", 2025/26; a
  lista de campeões: "Denver Sundowns (Manzini) [renamed Manzini Sundowns in 2005]");
  Eleven Men in Flight = XI Men in Flight (o CK Survivors das divisões de baixo: "formerly Eleven Men in Flight");
  Umbelebele = Umbelebele FC = Umbelebele/Jomo Cosmos; Ubombo Sugar = Illovo FC ("Illovo were renamed Ubombo Sugar",
  2025/26); Sidvwashini United = Seven Dreams ("Seven Dreams were renamed Sidvwashini United", 2024/25); Tambankulu
  Callies (o "Callies" de 1996, rebaixado: o mesmo apelido); Royal Leopards = Leopards (1992); Young Buffaloes =
  Buffaloes (1996 e as formas curtas de 1999/00); Midas Mbabane City = Mbabane City (1971, 1972, 1992) = Midas City =
  Mbabane Midas City; Bhunya Black Aces = Bhunya Aces (1972); Masibini Red Lions = Red Lions (2012/13 em diante); Rangers
  (Shiselweni) = Rangers FC ("formerly known as Izigi Zendoda"); Vovovo = Vovovo FC (Motshane); Milling Hotspurs (1971,
  1972 e 2019/20 a 2021/22: o mesmo nome, sem nota que os separe).
- Fusões viram clube novo (como no ken-1): o Mhlume FC e o Peacemakers (Mhlume) se fundiram depois de 1992 no Mhlume
  United (= Mhlume FP United, 1996 e 1997), que em 2005 se fundiu com o Simunye FC no RSSC United ("Mhlume United and
  Simunye FC merged into RSSC United FC"); o Illovo saiu de uma fusão com o Ubombo Flyers ("formed in 2001 or 2002 out of
  a merger involving Ubombo Flyers"): o Ubombo Flyers (1996, 1997) fica à parte.
- Separados (decisão do Guilherme, 23/12, opção A): o Peacemakers (Mhlume), campeão de 1981 e fundido em 1992, e o Mhlume
  Peacemakers de 2019/20 e 2020/21, que é o Matsapha United de 2017/18 e 2018/19 com outro nome ("Matsapha United were
  bought by Mhlume Peacemakers"; "Matsapha United were renamed Mhlume Peacemakers"). Pela regra de 2019 em diante,
  "Mhlume Peacemakers" é o novo; o de 1992 é o "Peacemakers (Mhlume)" (o nome da lista de campeões).
- Vaga vendida não é o mesmo clube: o Nsingizini Hotspurs (comprou a vaga do Vovovo, 2022/23) e o Ezulwini United
  (comprou a do Tambuti, 2023/24) ficam à parte. O Hub Sundowns fica à parte do Manzini Sundowns (a fusão de 2005 só foi
  falada: os dois jogam juntos a liga de 2009/10 e 2010/11). O Black Swallows (Pigg's Peak) não é o Mbabane Swallows; o
  Hhohho Red Lions (1971, 1972) não é o Masibini Red Lions; o Mbabane Citizens (2018/19) não é o Midas Mbabane City.
- Nomes que se repetem em outros países ficam com o país, a região ou o bairro: "Manchester United (Essuatíni)",
  "Rangers (Shiselweni)", "Hellenic (Mangwaneni)" (o Hellenic da rsa-1 é o da Cidade do Cabo).
- Conferidos com o Soccerway (pesquisa de pendências de fonte de 25/12/2026): Umbelebele = Umbelebele Jomo Cosmos;
  Eleven Men in Flight = XI Men in Flight; Ubombo Sugar = Illovo; Manzini Sundowns = Denver Sundowns (coerente com as
  notas da RSSSF). O Soccerway separa o Seven Dreams do Sidvwashini United: fica a RSSSF ("renamed"). O "Manchester
  United (Essuatíni)" de 2008/09 é o "Mshingishingini" do Soccerway: só nota (o nome continua o da RSSSF, sem
  localidade). As grafias do Soccerway na 2011/12 ("Tambankulu", "Red Lions", "Hellenic") vão pelo soccerway.NOMES.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

MBA = ("Mbabane", "Hhohho")
PPK = ("Pigg's Peak", "Hhohho")
MZN = ("Manzini", "Manzini")
MAT = ("Matsapha", "Manzini")
MHL = ("Mhlume", "Lubombo")
SIM = ("Simunye", "Lubombo")
BBD = ("Big Bend", "Lubombo")
TAM = ("Tambankulu", "Lubombo")
NADA = ("", "")

# grafias que não são clube: ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são de Essuatíni
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------------- Hhohho
    ("Mbabane Highlanders", r"(?:mbabane|mbababe|mbanane) hi(?:ghlanders)?$|highlanders$", MBA, 1900, 2100),
    ("Mbabane Swallows", r"(?:mbabane|mbanane) sw(?:allows)?$|swallows$", MBA, 1900, 2100),
    ("Midas Mbabane City", r"(?:midas )?(?:mbabane )?(?:midas )?city$|midas mbac$|mbabane c$", MBA, 1900, 2100),
    ("Mbabane Citizens", r"mbabane citizens$", MBA, 1900, 2100),
    ("C&M Eagles", r"c m eagles$", MBA, 1900, 2100),
    # (o Hellenic da África do Sul está na rsa-1: este fica com o bairro, "Hellenic FC (Mangwaneni)"; é o ex-Moneni City
    # Stars, vendido ao Hellenic em 2008)
    ("Hellenic (Mangwaneni)", r"hellenic(?: fc)?$", ("Mangwaneni", "Hhohho"), 1900, 2100),
    ("Sidvwashini United", r"sidv?washini united$|seven dreams$", ("Sidvwashini", "Hhohho"), 1900, 2100),
    ("Ezulwini United", r"ezulwini united$", ("Ezulwini", "Hhohho"), 1900, 2100),
    ("Vovovo", r"vovovo(?: fc)?$", ("Motshane", "Hhohho"), 1900, 2100),
    ("Malanti Chiefs", r"malanti chiefs$", PPK, 1900, 2100),
    ("Black Swallows", r"(?:pp )?black swallows$", PPK, 1900, 2100),
    ("Hhohho Red Lions", r"hhohho red lions$", ("", "Hhohho"), 1900, 2100),
    # --------------------------------------------------------------------------------------------------- Manzini
    ("Manzini Wanderers", r"(?:manzini )?w(?:ander|d)(?:ers)?$|manzini wd$", MZN, 1900, 2100),
    ("Moneni Pirates", r"mone[nm]i pir(?:ates)?$|pirates$", MZN, 1900, 2100),
    ("Manzini Sundowns", r"(?:manzini|denver|d) sun(?:downs)?$", MZN, 1900, 2100),
    ("Hub Sundowns", r"hub sundowns$", MZN, 1900, 2100),
    ("Manzini Sea Birds", r"(?:manzini )?sea ?birds$", MZN, 1900, 2100),
    ("Bad Boys", r"bad boys$", ("Fairview", "Manzini"), 1900, 2100),
    ("Milling Hotspurs", r"milling hotspurs$", MZN, 1900, 2100),
    ("Green Mamba", r"green mamb(?:a)?(?: fc)?$|mambas?$", MAT, 1900, 2100),
    ("Young Buffaloes", r"(?:young )?buffaloes$", MAT, 1900, 2100),
    ("Matsapha United", r"matsapha united$", MAT, 1900, 2100),
    ("Mhlambanyatsi Rovers", r"(?:mhlambanya(?:tsi)?|mblambanyatsi) rovers$|mhlambanya$|rovers$",
     ("Mhlambanyatsi", "Manzini"), 1900, 2100),
    ("Bhunya Black Aces", r"bhunya (?:black )?aces$|black aces$", ("Bhunya", "Manzini"), 1900, 2100),
    # (o campeão de 1977: "Juventus (Kwaluseni)" na lista da RSSSF, "Juventus Kvaluseni" na Wikipédia)
    ("Juventus Kwaluseni", r"juventus(?: k[wv]aluseni)?$", ("Kwaluseni", "Manzini"), 1900, 2100),
    # --------------------------------------------------------------------------------------------------- Lubombo
    ("Eleven Men in Flight", r"(?:eleven|xi|xii) (?:men|man|mif)(?: in flight)?$|eleven mif$|xi mif$",
     ("Siteki", "Lubombo"), 1900, 2100),
    # (o Peacemakers fundido em 1992 e o Mhlume Peacemakers de 2019/20, ex-Matsapha United: decisão do Guilherme)
    ("Peacemakers (Mhlume)", r"(?:mhlume )?peacemakers$", MHL, 1900, 1992),
    # (o ogol chama o Mhlume Peacemakers de 2019/20 e 2020/21 de "Mhlume United", código 109030; o Matsapha United de
    # 2018/19 tem outro, 210850; o pacote segue a RSSSF: "Matsapha United were renamed Mhlume Peacemakers")
    ("Mhlume Peacemakers", r"mhlume peacemakers$|mhlume united$", MHL, 2019, 2100),
    ("Mhlume FC", r"mhlume(?: fc)?$", MHL, 1900, 1992),
    ("Mhlume United", r"mhlume (?:fp )?(?:united|utd)(?: fc)?$|mfp united$",
     MHL, 1993, 2004),
    ("RSSC United", r"rssc united(?: fc)?$", MHL, 1900, 2100),
    ("Mhlume Highlanders", r"mhlume highlanders$", MHL, 1900, 2100),
    ("Umbelebele", r"umbelebele(?: fc)?(?: jomo cosmos| cosmos)?$|umb$", MHL, 1900, 2100),
    ("Simunye FC", r"simunye(?: fc)?$", SIM, 1900, 2100),
    ("Royal Leopards", r"(?:royal )?leop(?:ards)?$", SIM, 1900, 2100),
    ("Ubombo Sugar", r"ubombo sugar$|illovo(?: fc)?$", BBD, 1900, 2100),
    ("Ubombo Flyers", r"ubombo fly(?:ers)?(?: fc)?$|flyers$", BBD, 1900, 2100),
    ("Pastor Limited", r"pastor limited(?: fc)?$", BBD, 1900, 2100),
    ("Tambankulu Callies", r"(?:tambankulu )?callies$", TAM, 1900, 2100),
    ("Tabankulu Celtics", r"ta[m]?bankulu celtics$", TAM, 1900, 2100),
    ("Tambuti", r"tambuti(?: fc)?$", NADA, 1900, 2100),
    ("Masibini Red Lions", r"(?:masibini )?red lions$", ("Masibini", ""), 1900, 2100),
    # ------------------------------------------------------------------------------------------------ Shiselweni
    ("Nsingizini Hotspurs", r"nsingizini hotspurs$", ("Hluti", "Shiselweni"), 1900, 2100),
    ("Gege Happy Stars", r"(?:gege )?happy stars$", ("Gege", "Shiselweni"), 1900, 2100),
    ("Lavumisa FC", r"lavumisa(?: fc)?$", ("Lavumisa", "Shiselweni"), 1900, 2100),
    ("Rangers (Shiselweni)", r"rangers(?: fc)?$", ("", "Shiselweni"), 2019, 2100),
    # -------------------------------------------------------------------------------------- região não conhecida
    ("Nkomazi Sundowns", r"nkoma?n?zi sundowns$|n sundowns$", NADA, 1900, 2100),
    ("Delta Stars", r"delta(?: stars)?$", NADA, 1900, 2100),
    ("Usushwana Rhinos", r"usushwana(?: rhinos)?$", NADA, 1900, 2100),
    ("Manchester United (Essuatíni)", r"manchester united$", NADA, 1900, 2100),
    ("Tinyosi", r"tinyosi(?: fc)?$", NADA, 1900, 2100),
    ("Madlenya", r"madlenya(?: fc)?$", NADA, 1900, 2100),
    ("Sisonkhe", r"sisonkhe(?: fc)?$", NADA, 1900, 2100),
    ("Amawele", r"amawele(?: fc)?$", NADA, 1900, 2100),
    ("Golden Eagles", r"golden eagles$", NADA, 1900, 2100),
    ("Home Sparrows", r"home sparrows$", NADA, 1900, 2100),
    ("Swazi Rail Hawks", r"(?:swazi )?rail hawks$", NADA, 1900, 2100),
    ("Dribbling Wizards", r"dribbling wizards$|wizards$", NADA, 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("Royal Leopards (Simunye)", "Rangers FC (Shiselweni)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
