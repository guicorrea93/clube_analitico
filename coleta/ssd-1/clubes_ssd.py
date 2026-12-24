"""Identidade dos clubes do Sudão do Sul: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o da lista de campeões da RSSSF (zsoedhonours.html) ou o mais usado pelas páginas recentes, com a
  cidade quando o nome se repete no país ou em outro pacote: há Al-Hilal, Al-Merreikh e Al-Salam no Sudão (sdn-1), no
  Iraque, na Líbia; aqui são "Al-Hilal de Wau", "El-Merriekh de Bentiu", "Al-Salam de Wau". Os Salam/Salaam, Merikh,
  Malakia, Olympic, Tahrir e Imatong de cada cidade são clubes diferentes, e todos levam a cidade. Nomes genéricos
  (Young Stars, Villa United, Black Eagle, Dream) também levam a cidade, e o Volcano de Torit também (há um "Volcano" no
  ken-1).
- O mesmo clube com outra grafia ou outro nome é um só:
  Al-Malakia de Juba = "Malakia (Juba)" (2014) = "Malakia SC (Juba)" (2024 em diante; a Wikipédia en: "Malakia SSCC");
  Al-Hilal de Wau = "Hilal" (2013) = "Hilal FC (Wau)" (2018, 2019);
  Al-Salam de Wau = "Al-Salam (Wau)" (2017; a lista da RSSSF; a Wikipédia fr: "Wau Salaam FC") = "Salaam FC (Wau)" (2023;
  o ogol dá o mesmo código, 61113, em 2016/17 e em 2022/23);
  Al-Merikh de Renk = "Merikh FC (Renk)" (2017) = "El-Merriekh (Renk)" (2023; o ogol: o mesmo código, 230939);
  Al-Merikh de Juba = "Merikh FC (Juba)" (2018) = "Al-Merikh FC (Juba)" (a lista: o vice de 2018);
  Aweil United = "22 Brothers FC (Aweil)" (2018): "Aweil United FC (Aweil) [aka 22 Brothers FC]" (2019);
  Lizira Super Star = "Super Star FC (Yei)" (nos jogos de 2019; a tabela: "Lizira Super Star FC (Yei)");
  Tiger de Kuajok = "Tiger United (Kuajok)" (2014) = "Tiger FC (Kuajok)" (2017, 2019): a lista da MTN Cup de 2015
  (zsoed2015) traz os 10 clubes da Premier League de 2014 e chama este de "Tiger FC (Kwajok)";
  Olympic de Bentiu = "Olympic" (2013: "Olympic FC (Bentiu)" na lista de participantes; "Bentiu Olympic FC" na MTN Cup);
  Black Eagle de Wau = "Black Eagle (Wau) [aka Sogur Al-Aswad]" (2014);
  Salam de Aweil, de Kuajok, de Abyei e de Raja: "Salam" e "Salaam" com a mesma cidade (2013, 2014, 2018, 2024...).
- Separados (sem nota que os ligue): Al-Malakia de Juba e Al-Malakia de Torit (2019); Imatong de Torit (2013) e de Melut
  (2023); Tahrir de Yambio (2017) e de Melut (2024); Olympic de Bentiu (2013) e de Renk (2024 em diante); Aweil Star
  (2017) e Aweil United (2018, 2019; o ogol chama o Aweil United de 2019 de "Aweil Star", com o código do de 2017);
  Al-Merikh de Abyei (2017) e Abyei City (2019; o ogol chama o Merikh de 2017 de "Abyei City", com o código do de 2019);
  Salaam de Bor (2023) e os outros Salam.
- Nomes do ogol que dependem do ano: "Al-Malakia FC" em 2019 é o de Torit; "Aweil Star" em 2019 é o Aweil United;
  "Abyei City" em 2017 é o Al-Merikh de Abyei; "Al-Salam FC" é o de Wau; "Tahrir" em 2017 é o de Yambio; "Imatong FC" em
  2023 é o de Melut.
- Abyei (área disputada; "since 2008, the Abyei Area belongs, on an interim basis, to both the state of West Kurdufan
  (Sudan) and the state of Northern Bahr el-Ghazal"): os clubes de Abyei jogam a liga da federação do Sudão do Sul como
  campeões da região e ficam com o país SSD (decisão do Guilherme, 24/12/2026).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada (a 2025 começou em dezembro de 2024: ano 2024).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

JUB = ("Juba", "Equatória Central")
YEI = ("Yei", "Equatória Central")
TOR = ("Torit", "Equatória Oriental")
YAM = ("Yambio", "Equatória Ocidental")
BOR = ("Bor", "Jonglei")
WAU = ("Wau", "Bahr el-Ghazal Ocidental")
RAJ = ("Raja", "Bahr el-Ghazal Ocidental")
AWE = ("Aweil", "Bahr el-Ghazal do Norte")
KUA = ("Kuajok", "Warrap")
RUM = ("Rumbek", "Lagos")
BEN = ("Bentiu", "Unidade")
REN = ("Renk", "Alto Nilo")
MAL = ("Malakal", "Alto Nilo")
MEL = ("Melut", "Alto Nilo")
ABY = ("Abyei", "Abyei")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são do Sudão do Sul (nenhum: os de Abyei ficam com SSD)
PAIS: dict[str, str] = {}

_FC = r"(?: fc| sc| sscc)?"
_SAL = r"(?:al )?sala?am" + _FC   # "Salam", "Salaam", "Al-Salam", "Al-Salaam"
_MER = r"(?:al |el )?mer(?:ikh|r?ie?kh|reikh|riekh)" + _FC   # "Merikh", "Al-Merikh", "El-Merriekh", "Merreikh"

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------------------- Juba e Yei
    ("Atlabara", rf"atlabara{_FC}(?: juba)?$", JUB, 1900, 2100),
    ("Al-Malakia de Torit", rf"(?:al )?malakia{_FC} torit$", TOR, 1900, 2100),
    ("Al-Malakia de Torit", rf"(?:al )?malakia{_FC}$", TOR, 2019, 2019),   # (o ogol, sem a cidade, em 2019)
    ("Al-Malakia de Juba", rf"(?:al )?malakia{_FC}(?: juba)?$|al malakai$", JUB, 1900, 2100),
    ("Kator", rf"kator{_FC}(?: juba)?$", JUB, 1900, 2100),
    ("Jamus", rf"jamus{_FC}(?: juba)?$", JUB, 1900, 2100),
    ("Al-Merikh de Juba", rf"{_MER} juba$|merreikh juba$", JUB, 1900, 2100),
    ("Al-Merikh de Juba", rf"{_MER}$", JUB, 2018, 2018),   # (a Wikipédia pt: o vice de 2018, "Al Merreikh FC")
    ("Lizira Super Star", rf"(?:lizira )?super star{_FC}(?: yei)?$", YEI, 1900, 2100),
    ("Dream de Yei", rf"dreams?{_FC}(?: yei)?$", YEI, 1900, 2100),
    ("Lion Hunters", rf"lion hunters{_FC}(?: yei)?$", YEI, 1900, 2100),
    ("Yei Central", rf"yei central{_FC}(?: yei)?$", YEI, 1900, 2100),
    # -------------------------------------------------------------------------------------------------- Equatórias
    ("Young Stars de Torit", rf"young stars?{_FC}(?: torit)?$", TOR, 1900, 2100),
    ("Volcano de Torit", rf"volcano{_FC}(?: torit)?$", TOR, 1900, 2100),
    ("Imatong de Melut", rf"imatong{_FC} m[ae]lut$", MEL, 1900, 2100),
    ("Imatong de Torit", rf"imatong{_FC} torit$", TOR, 1900, 2100),
    ("Imatong de Torit", rf"imatong{_FC}$", TOR, 1900, 2015),
    ("Imatong de Melut", rf"imatong{_FC}$", MEL, 2016, 2100),
    ("Nile City", rf"nile city{_FC}(?: yambio)?$", YAM, 1900, 2100),
    ("Villa United de Yambio", rf"villa united{_FC}(?: yambio)?$", YAM, 1900, 2100),
    ("Tahrir de Yambio", rf"tahrir{_FC} yambio$", YAM, 1900, 2100),
    ("Tahrir de Yambio", rf"tahrir{_FC}$", YAM, 2017, 2017),   # (o ogol, sem a cidade, em 2016/17)
    ("Tahrir de Melut", rf"tahrir{_FC} m[ae]lut$", MEL, 1900, 2100),
    # ------------------------------------------------------------------------------------------------------- Bor
    ("Salaam de Bor", rf"{_SAL} bor$|bor salaam{_FC}$", BOR, 1900, 2100),
    ("Koryom", rf"koryom{_FC}(?: bor)?$", BOR, 1900, 2100),
    ("Kuch", rf"kuch{_FC}(?: bor)?$", BOR, 1900, 2100),
    ("Jonglei United", rf"jonglei united{_FC}(?: bor)?$", BOR, 1900, 2100),
    ("White Bull", rf"white bulls?{_FC}(?: bor)?$", BOR, 1900, 2100),
    # ------------------------------------------------------------------------------------------ Wau, Raja e Aweil
    ("Al-Hilal de Wau", rf"(?:al |el )?hilal{_FC}(?: wau)?$", WAU, 1900, 2100),
    ("Al-Salam de Wau", rf"{_SAL} wau$|wau salaam{_FC}$|al salam{_FC}$", WAU, 1900, 2100),
    ("Al-Ghazala", rf"(?:al )?ghazala?{_FC}(?: wau)?$", WAU, 1900, 2100),
    ("Black Eagle de Wau", rf"black eagles?{_FC}(?: wau)?$|sogur al aswad$", WAU, 1900, 2100),
    ("Salam de Raja", rf"{_SAL} raja$", RAJ, 1900, 2100),
    ("Salam de Aweil", rf"{_SAL} aweil$", AWE, 1900, 2100),
    ("Aweil United", rf"aweil united{_FC}(?: aweil)?$|twenty two brothers{_FC}(?: aweil)?$", AWE, 1900, 2100),
    ("Aweil United", rf"aweil stars?{_FC}(?: aweil)?$", AWE, 2019, 2019),   # (o ogol, em 2019)
    ("Aweil Star", rf"aweil stars?{_FC}(?: aweil)?$", AWE, 1900, 2100),
    ("Wajuma", rf"wajuma{_FC}(?: aweil)?$", AWE, 1900, 2100),
    ("Hai Toch", rf"hai toch{_FC}(?: aweil)?$", AWE, 1900, 2100),
    # ----------------------------------------------------------------------------------------- Kuajok e Rumbek
    ("Salam de Kuajok", rf"{_SAL} kuajok$", KUA, 1900, 2100),
    ("Tiger de Kuajok", rf"tiger(?: united)?{_FC}(?: kuajok| kwajok)?$", KUA, 1900, 2100),
    ("Holy Family", rf"holy family{_FC}(?: rumbek)?$", RUM, 1900, 2100),
    ("Zalan", rf"zalan{_FC}(?: rumbek)?$", RUM, 1900, 2100),
    ("Zalzal", rf"zalzal{_FC}(?: rumbek)?$", RUM, 1900, 2100),
    # ------------------------------------------------------------------------------------------- Unidade (Bentiu)
    ("Olympic de Bentiu", rf"(?:bentiu )?olympic{_FC} bentiu$|bentiu olympic{_FC}$", BEN, 1900, 2100),
    ("Olympic de Renk", rf"olympics?{_FC} renk$|olympic renk$", REN, 1900, 2100),
    ("Olympic de Bentiu", rf"olympic{_FC}$", BEN, 1900, 2019),
    ("Olympic de Renk", rf"olympics?{_FC}$", REN, 2020, 2100),
    ("El-Merriekh de Bentiu", rf"{_MER} bentiu$|el merriekh bentiu$", BEN, 1900, 2100),
    ("Bentiu City", rf"bentiu city{_FC}(?: bentiu)?$", BEN, 1900, 2100),
    # --------------------------------------------------------------------------------------------- Alto Nilo
    ("Al-Merikh de Renk", rf"{_MER} renk$|merreikh renk$", REN, 1900, 2100),
    ("Al-Gadesia", rf"al (?:gadesia|khadisia|gadishia){_FC}(?: renk)?$", REN, 1900, 2100),
    ("Sobat", rf"sobat{_FC}(?: malakal)?$", MAL, 1900, 2100),
    ("Gelb Alasid", rf"gelb alasid{_FC}(?: m[ae]lut)?$", MEL, 1900, 2100),
    # ------------------------------------------------------------------------------------------------------ Abyei
    ("Salam de Abyei", rf"{_SAL} abyei$", ABY, 1900, 2100),
    ("Al-Merikh de Abyei", rf"{_MER} abyeil?$", ABY, 1900, 2100),
    ("Al-Merikh de Abyei", rf"abyei city{_FC}(?: abyei)?$", ABY, 2017, 2017),   # (o ogol, em 2016/17)
    ("Abyei City", rf"abyei city{_FC}(?: abyei)?$", ABY, 1900, 2100),
    # (sem a cidade: o El-Merriekh de Bentiu, campeão de 2024 e 2025/26, nas listas da Wikipédia)
    ("El-Merriekh de Bentiu", rf"{_MER}$", BEN, 2023, 2100),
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
    ("Al-Hilal FC (Wau)", "Salam (Aweil)") vale primeiro como parte do nome; sem regra assim, sai."""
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
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
