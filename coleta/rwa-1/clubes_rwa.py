"""Identidade dos clubes de Ruanda: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("APR FC", "Rayon Sports", "Kiyovu Sports",
  "Mukura Victory Sports"); a cidade é a de hoje (Huye é a antiga Butare, Rubavu a Gisenyi, Musanze a Ruhengeri,
  Muhanga a Gitarama, Ngoma a Kibungo, Rusizi a Cyangugu, Karongi a Kibuye, Nyamagabe a Gikongoro, Gicumbi a Byumba).
- Os que mudaram de nome são um só, pelas notas das páginas da RSSSF:
  Gicumbi FC = Zèbres FC de Byumba ("Zebra FC (Byumba) ... [now called Gicumbi FC]", 2000); Umurabyo de Rwamagana =
  Nyamata FC = Bugesera ("Nyamata FC were renamed and relocated and play 2007 as Umuraybo (Rwamagana)", 2006; "[*] new
  name for Bugesera", 2006/07); Muhazi United = Rwamagana City FC ("Rwamagana City FC rebranded to Muhazi United FC",
  2023/24; o ogol ainda o chama de "Rwamagana City FC" em 2023/24 e 2024/25); Gorilla FC = SEC Academy ("SEC Academy renamed Gorilla FC", 2019/20); Mukungwa FC (o
  "Muhungwa (Ruhengeri)" da lista de campeões de 1988 e 1989; "Mukungwa" nas páginas e nas Wikipédias).
- Separados (sem nota que os ligue): o Umurabyo (2006/07) e o Bugesera FC (de 2015/16 em diante); o Panthères Noires
  (o clube do exército antes do genocídio) e o APR FC (o de depois: a NB da lista de campeões); o Les Citadins (2001 a
  2003), o Kigali City FC (2004 e 2005) e o AS Kigali (de 2006 em diante); o Mukungwa FC e o Musanze FC (em 2006 os dois
  jogam a 2ª divisão em grupos diferentes); o Flash FC de Gitarama (até 2006) e o AS Muhanga (de 2010/11 em diante).
- Nomes curtos que dependem do ano: "Kigali" e "Kigali FC" são o Kigali City FC em 2004 e 2005 e o AS Kigali de 2006 em
  diante.
- Nomes genéricos levam a cidade ou o país (outros pacotes, e as outras ligas da África coletadas ao mesmo tempo, têm
  clubes com o mesmo nome): Police FC (Ruanda), Espoir FC de Rusizi, Simba (Ruanda), Military Police (Ruanda), Heroes
  FC (Ruanda), Vision FC (Ruanda), Sunrise FC (Ruanda; de Nyagatare, em 2024/25 em Rwamagana), La Jeunesse de Kigali,
  Renaissance de Kigali, Léopard FC de Kigali, Espérance de Kigali, Etoile de l'Est de Ngoma, Flash FC de Gitarama.
- Convidados de fora (2025/26): o Al-Hilal e o Al-Merreikh de Omdurman levam o nome e o país do pacote do Sudão (sdn-1),
  para serem o mesmo clube: "Al-Hilal de Omdurman" e "Al-Merreikh".

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

KGL = ("Kigali", "Kigali")
HUY = ("Huye", "Sul")
NYZ = ("Nyanza", "Sul")
MUH = ("Muhanga", "Sul")
NMG = ("Nyamagabe", "Sul")
RUB = ("Rubavu", "Oeste")
RUS = ("Rusizi", "Oeste")
KAR = ("Karongi", "Oeste")
RTS = ("Rutsiro", "Oeste")
MUS = ("Musanze", "Norte")
GIC = ("Gicumbi", "Norte")
NGO = ("Ngoma", "Leste")
RWM = ("Rwamagana", "Leste")
BUG = ("Nyamata", "Leste")
NYG = ("Nyagatare", "Leste")
KIR = ("Kirehe", "Leste")
OMD = ("Omdurman", "Cartum")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são de Ruanda (os convidados sudaneses de 2025/26)
PAIS: dict[str, str] = {"Al-Hilal de Omdurman": "SDN", "Al-Merreikh": "SDN"}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------------- Kigali
    ("APR FC", r"(?:armee patriotique rwandaise )?apr(?: fc| f c| football club)?(?: kigali| army team)?$|"
               r"armee patriotique rwandaise(?: fc| football club)?(?: kigali)?$", KGL, 1994, 2100),
    ("Panthères Noires", r"pantheres? noire?s?(?: kigali)?$", KGL, 1900, 1993),
    ("Kiyovu Sports", r"(?:sc )?kiyovu(?: sports?)?(?: association)?(?: kigali)?$", KGL, 1900, 2100),
    ("AS Kigali", r"(?:as |association sportive de )?kigali(?: fc)?$", KGL, 2006, 2100),
    ("Kigali City FC", r"kigali(?: city)?(?: fc)?$", KGL, 1900, 2005),
    ("Les Citadins", r"(?:les )?citadins(?: kigali)?$", KGL, 1900, 2100),
    ("ATRACO FC", r"atraco(?: f ?c)?(?: kigali)?$", KGL, 1900, 2100),
    ("Electrogaz", r"electrogaz(?: fc)?(?: kigali)?$", KGL, 1900, 2100),
    ("KIST", r"kist(?: fc)?(?: kigali)?$", KGL, 1900, 2100),
    ("La Jeunesse de Kigali", r"(?:la )?jeun+esse(?: fc)?(?: kigali| nyamirambo)?$", KGL, 1900, 2100),
    ("Renaissance de Kigali", r"(?:la )?renaissance(?: fc)?(?: kigali)?$", KGL, 1900, 2100),
    ("Léopard FC de Kigali", r"leopards?(?: fc)?(?: kigali)?$", KGL, 1900, 2100),
    ("Espérance de Kigali", r"esperance(?: fc)?(?: kigali)?$", KGL, 1900, 2100),
    ("Isonga FC", r"isonga(?: fc)?(?: kigali)?$", KGL, 1900, 2100),
    ("Gasogi United", r"gasogi(?: united)?(?: fc)?$", KGL, 1900, 2100),
    ("Gorilla FC", r"(?:gorilla|sec academy)(?: fc)?(?: kigali)?$", KGL, 1900, 2100),
    ("Police FC (Ruanda)", r"police(?: fc)?(?: kibungo| kigali)?$", KGL, 1900, 2100),
    ("Military Police (Ruanda)", r"military(?: police)?(?: football club| fc)?$", NADA, 1900, 2100),
    ("Heroes FC (Ruanda)", r"heroes(?: fc)?$", NADA, 1900, 2100),
    ("Vision FC (Ruanda)", r"vision(?: jn| jeunesse nouvelle)?(?: fc)?(?: gisenyi)?$", RUB, 1900, 2100),
    ("Miroplast FC", r"miroplast(?: fc)?$", NADA, 1900, 2100),
    ("Simba (Ruanda)", r"simba(?: fc)?$", NADA, 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Sul
    ("Rayon Sports", r"rayon(?: sports?)?(?: f ?c)?(?: kigali| nyanza| butare)?$", NYZ, 1900, 2100),
    ("Mukura Victory Sports", r"mukura(?: victory)?(?: sports?)?(?: vs| vc| fc)?(?: butare| kigali| huye)?$", HUY,
     1900, 2100),
    ("Nyanza FC", r"nyanza(?: fc)?(?: butare)?$", NYZ, 1900, 2100),
    ("Flash FC de Gitarama", r"flash(?: fc)?(?: gitarama)?$", MUH, 1900, 2100),
    ("AS Muhanga", r"(?:as )?muhanga(?: gitarama)?$", MUH, 1900, 2100),
    ("Amagaju FC", r"amagaju(?: fc)?(?: gikongoro| nyamagabe)?$", NMG, 1900, 2100),
    ("Pepinières FC", r"pepinieres?(?: fc)?(?: kinikira)?$", NADA, 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Oeste
    ("Marines FC", r"(?:fc )?marines?(?: fc)?(?: gisenyi)?$", RUB, 1900, 2100),
    ("Etincelles FC", r"etinc[ie]lles(?: fc)?(?: gisenyi)?$", RUB, 1900, 2100),
    ("Espoir FC de Rusizi", r"espoir(?: fc)?(?: cyangugu| rusizi)?$", RUS, 1900, 2100),
    ("Kibuye FC", r"kibuye(?: fc)?$", KAR, 1900, 2100),
    ("Rutsiro FC", r"rutsiro(?: fc)?$", RTS, 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Norte
    ("Mukungwa FC", r"mu[kh]ungwa(?: fc)?(?: ruhengeri)?$", MUS, 1900, 2100),
    ("Musanze FC", r"musanze(?: fc)?(?: ruhengeri)?$", MUS, 1900, 2100),
    ("Intare FC", r"intare(?: fc)?(?: ruhengeri)?(?: butare)?$", NADA, 1900, 2100),
    ("Gicumbi FC", r"gicumbi(?: fc)?$|(?:zebres?|zebra)(?: fc)?(?: de)?(?: byumba)?(?: butare)?$", GIC, 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Leste
    ("Etoile de l'Est de Ngoma", r"etoile de l ?est(?: fc)?(?: kibungo)?$", NGO, 1900, 2100),
    ("Umurabyo de Rwamagana", r"umura(?:yb|by)o(?: rwamagana)?$", RWM, 1900, 2100),
    ("Muhazi United", r"muhazi united(?: fc)?$|rwamagana city(?: fc)?$", RWM, 1900, 2100),
    ("Bugesera FC", r"bugesera(?: fc)?$", BUG, 2010, 2100),
    ("Sunrise FC (Ruanda)", r"sunrise(?: fc)?(?: rwamagana| nyagatare)?$", NYG, 1900, 2100),
    ("Kirehe FC", r"kirehe(?: fc)?$", KIR, 1900, 2100),
    # ------------------------------------------------------------------------ convidados do Sudão (2025/26), como a sdn-1
    ("Al-Hilal de Omdurman", r"al hilal(?: omdurman)?$|al hilal f ?c$", OMD, 1900, 2100),
    ("Al-Merreikh", r"al merr?eikh(?: omdurman)?$|al merrikh(?: omdurman)?$", OMD, 1900, 2100),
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
    ("Rayon Sports (Nyanza)", "Police FC (Kibungo)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\bF\.C\.?", "FC", nome)   # "Mukungwa F.C.", "APR F.C." (a Wikipédia fr)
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
