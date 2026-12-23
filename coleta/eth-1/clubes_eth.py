"""Identidade dos clubes da Etiópia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Saint George", "Ethiopian Coffee", "Hawassa City").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (ethichamp.html: "includes", "now called", "aka",
  "formerly"), pelas notas das páginas ("renamed", "former", "aka" nas tabelas) e pela decisão do Guilherme (23/12):
  Saint George = Brewery (os títulos de 1985, 1986 e 1990: "St. George [includes Brewery]"; decisão do Guilherme) = Kedus
  Giorgis; Mekelakeya = Army = Mechal = Ground Forces = Defence ("Mechal [includes Army; now called Mekelakeya]";
  "Mekelakeya aka Defence, formerly Mechal", 2005/06; "Ground Forces (Mechal)", 1984); Ethio Electric = Mebrat Hail =
  EELPA = EEPCO ("Mebrat Hail (aka EEPCO, formerly EELPA)"; "EELPA ... renamed EEPCO", 1999/00); Ethiopian Coffee =
  Ethio-Bunna = Ethiopian Bunna = Bunna Gebeya ("Ethio-Bunna (aka Coffee)"); Ethiopia Medhin = Insurance = Medhin
  ("Ethiopia Medhin [aka Insurance]"); Commercial Bank of Ethiopia = Banks = Bankoch = CBE ("Banks SC were renamed CBE SA",
  2010/11); Hawassa City = Awassa City = Awassa Kenema; Dire Dawa Railway = Medr Babur ("Medr Babur (Dire Dawa; aka
  Railway)"; "Dire Dawa Railway [aka Dire Dawa Medr Babur]", 1998/99); Dire Dawa Textiles = Dire Dawa Cherka Cherk;
  Kombolcha Textile = Kombelcha Cherka Cherk; Jimma Aba Jifar = Jimma City ("after promotion, Jimma City were renamed
  Jimma Aba Jifar", 2016/17); Midre Genet Shire = Suhul Shire ("Suhul Shire were renamed Midre Genet Shire", 2025/26);
  Nyala = Lideta Nyala; Sidama Coffee = Sidama Bunna; Fasil Kenema = Fasil City; Arba Minch City = Arba Minch Textile
  (promovido em 2010/11 como "Arba Minch Textile" e na 1ª divisão de 2011/12 como "Arba Minch City [aka Arba Minch
  Kenema]").
- Clubes da Eritreia (decisão do Guilherme, 23/12: país ERI, como a yug-1 com os da Sérvia e da Croácia; ainda não há
  pacote eri-1, que terá de usar os mesmos nomes de exibição): Asmara Brewery = Hamassien = GS Asmara = "Asmara" (1972)
  ("GS Asmara [includes Hamassien] [now in Eritrea]"; a Wikipédia en: "Asmara Brewery FC"); Embassoyra = Akale Guzay
  ("Embassoyra (Eritrea) [includes Akale Guzay] [now in Eritrea]"); Tele SC; Key Baher (aka Red Sea, o campeão de 1948:
  a NB da lista diz que era de Asmara).
- Juntados sem nota explícita, pela grafia e pela cidade (pendência para a revisão): o "Police" de 1984 com o Omedla (a
  lista de 1989 chama o clube de "Omedla Police"); o "Woldya City" de 2014/15 com o Woldia SC (2016/17 e 2017/18); o
  "Banks" de 1994 com o Commercial Bank of Ethiopia; o "Air Force" de 1984 com o Air Force de Debre Zeit.
- Separados: o Addis Abeba Police (2007/08) e o Omedla; o Cotton de Dire Dawa (os títulos de 1960 a 1983 e o "Cotton
  Company" de 1972) e o Dire Dawa Textiles (1997/98 a 1999/00); o Ethio-Cement (Dire Dawa) e o Addis Ababa Cement (1984);
  o Harar City (2000/01) e o Harar Beer; o Bahir Dar City e a Baher Dar University; o Sebeta City e o Meta Abo Brewery
  (Sebeta); o Jimma Aba Jifar e o Jimma Aba Coffee; o Welayta Dicha e o Wolayta Toussa (1997); o Ogaden Anbassa (Harar) e
  o Ambessa (1984).
- Nomes genéricos levam a cidade ou o país: "Air Force de Debre Zeit", "Fortitudo de Addis Abeba", "Cotton de Dire Dawa",
  "Southern Police de Hawassa", "Addis Abeba Police", "Textiles (Etiópia)" (o 3º de 1994, sem cidade na página).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

ADD = ("Addis Abeba", "Addis Abeba")
DIR = ("Dire Dawa", "Dire Dawa")
HAW = ("Hawassa", "Sidama")
ADA = ("Adama", "Oromia")
MEK = ("Mekelle", "Tigré")
ASM = ("Asmara", "Eritreia")
NADA = ("", "")
# "City", "Kenema", "Ketema", "Kanema" (cidade, em amárico: "Adama Kenema" = "Adama City")
_K = r"(?:city|kenema|ketema|kanema)"

# grafias que não são clube (notas lidas como nome)
EXATOS: dict[str, str] = {}
# país dos clubes que não são da Etiópia: os de Asmara e da Eritreia (decisão do Guilherme, 23/12/2026)
PAIS: dict[str, str] = {c: "ERI" for c in ("Asmara Brewery", "Embassoyra", "Tele SC", "Key Baher")}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------------- Addis Abeba
    ("Saint George", r"(?:saint|st) ?georges?(?: sa| fa| brewery)?$|kedus giorgis$|brewery$", ADD, 1900, 2100),
    ("Mekelakeya", r"army$|mechal$|metchal$|ground forces(?: mechal)?$|defen[cs]e(?: force)?$|mekelakeya$", ADD, 1900, 2100),
    ("Ethio Electric", r"mebrat(?: ha[iy]l(?: eepco)?)?$|eelpa$|eepco(?: electric fc)?$|ethio electric$|electric$", ADD, 1900, 2100),
    ("Ethiopian Coffee", r"(?:eth|ethio|ethiopian?)\s?(?:coffee|bunna)(?: coffee)?$|coffee$|bunna(?: gebeya)?$",
     ADD, 1900, 2100),
    ("Ethiopia Medhin", r"(?:ethiopian? )?medhin(?: fc)?$|(?:ethiopian )?insurance$", ADD, 1900, 2100),
    ("Commercial Bank of Ethiopia", r"banks?(?: sc| fc)?$|(?:eth|ethiopian) banks$|cbe(?: sa)?$|ethiopia nigd bank(?: cba sa)?$|"
                                    r"commercial banks? of ethiopia$|bankoch$", ADD, 1900, 2100),
    ("Dedebit", r"dedebit$", ADD, 1900, 2100),
    ("Nyala", r"(?:lideta )?nyala$", ADD, 1900, 2100),
    ("Omedla", r"omedla(?: police)?$|police$", ADD, 1900, 1990),
    ("Omedla", r"omedla$", ADD, 1990, 2100),
    ("Addis Abeba Police", r"addis ab[ae]ba police$", ADD, 1900, 2100),
    ("Addis Ababa City", rf"addis ab[ae]ba {_K}$", ADD, 1900, 2100),
    ("Ethiopian Water Works", r"(?:eth|ethiopian) water works$|weha serawoch$", ADD, 1900, 2100),
    ("Agricultural Marketing", r"agr(?:icultural)? marketing(?: fc)?$|ersha sebil$", ADD, 1900, 2100),
    ("Berhanena Selam", r"berhan[ei]na selam(?: fc)?$", ADD, 1900, 2100),
    ("BMME", r"bmme$|b m m e$|british military mission(?: bmme)?$", ADD, 1900, 2100),
    ("Fortitudo de Addis Abeba", r"fortitudo$", ADD, 1900, 2100),
    ("Ethiopian Airlines", r"airlines$", ADD, 1900, 2100),
    ("Addis Ababa Cement", r"addis ababa cement$", ADD, 1900, 2100),
    ("Addis Ababa University", r"addis ababa university$", ADD, 1900, 2100),
    ("EBCA", r"ebca$", ADD, 1900, 2100),
    ("MTSC", r"mtsc$", ADD, 1900, 2100),
    ("Ambessa", r"ambessa$", ADD, 1900, 2100),
    ("Tegl Fre", r"tegl fre$", ADD, 1900, 2100),
    ("Ermejachen", r"ermejachen$", ADD, 1900, 2100),
    ("Kolfe Keranio", r"kolfe keranio$", ADD, 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Dire Dawa
    ("Dire Dawa Railway", r"(?:dire dawa |dd )?(?:railways?|medr babur)$", DIR, 1900, 2100),
    ("Dire Dawa Textiles", r"(?:dire dawa|dd) textiles?$|dire dawa cherka cherk$|ddcc$", DIR, 1900, 2100),
    ("Dire Dawa City", rf"dire dawa(?: {_K})?$", DIR, 1900, 2100),
    ("Cotton de Dire Dawa", r"cotton(?: company| fc)?$", DIR, 1900, 2100),
    ("Ethio-Cement", r"ethio cement$", DIR, 1900, 2100),
    # ------------------------------------------------------------------------------------------------- Sidama e Sul
    ("Hawassa City", rf"(?:h?awassa)(?: c| {_K}(?: city)?)?$", HAW, 1900, 2100),
    ("Sidama Coffee", r"sidama (?:coffee|bunna)$", HAW, 1900, 2100),
    ("Southern Police de Hawassa", r"(?:southern|s|debub) police$", HAW, 1900, 2100),
    ("Arba Minch City", rf"arba ?minch(?: {_K}| textile| t)?$", ("Arba Minch", "Povos do Sul"), 1900, 2100),
    ("Welayta Dicha", r"w[eo]la[iy]?t?ta dicha$", ("Sodo", "Povos do Sul"), 1900, 2100),
    ("Wolayta Toussa", r"wolayta toussa$", ("Sodo", "Povos do Sul"), 1900, 2100),
    ("Hadiya Hossana", rf"hadiya hoss?ana(?: fc)?$|hoss?ana(?: {_K})?$", ("Hosaena", "Povos do Sul"), 1900, 2100),
    ("Wolkite City", rf"wolkite(?: {_K})?$", ("Wolkite", "Povos do Sul"), 1900, 2100),
    ("Hambericho Durame", r"hambericho(?: d| durame)?$", ("Durame", "Povos do Sul"), 1900, 2100),
    # ------------------------------------------------------------------------------------------------------ Oromia
    ("Adama City", rf"adama(?: c| {_K}| city oromiya)?$", ADA, 1900, 2100),
    ("Muger Cement", r"mu(?:g|gh)er(?: c| cements?| cemento)?$", ("Muger", "Oromia"), 1900, 2100),
    ("Wonji Sugar", r"wonji(?: s| sugar| seqwar)?$", ("Wonji", "Oromia"), 1900, 2100),
    ("Metehara Sugar", r"met[ae]hara(?: sugar| seqwar)?$", ("Metehara", "Oromia"), 1900, 2100),
    ("Fincha Sugar", r"finc?haa? sugar$", ("Fincha", "Oromia"), 1900, 2100),
    ("Paper and Pulp", r"paper(?: and pulp)?$", ADA, 1900, 2100),
    ("Sebeta City", rf"sebeta(?: {_K})?$", ("Sebeta", "Oromia"), 1900, 2100),
    ("Meta Abo Brewery", r"meta abo(?: brewery)?$", ("Sebeta", "Oromia"), 1900, 2100),
    ("Shashemene City", rf"shashemene {_K}$", ("Shashemene", "Oromia"), 1900, 2100),
    ("Air Force de Debre Zeit", r"air ?force$|ayer hayl$|nib$", ("Debre Zeit", "Oromia"), 1900, 2100),
    # (o ogol chama o Jimma Aba Coffee de 2016/17 de "Jimma Aba Jifar", com o código 229511 do Jimma Aba Jifar de 2017/18
    # em diante; a RSSSF e a Wikipédia en de 2016/17: "Jimma Aba Coffee", "Jimma Aba Buna")
    ("Jimma Aba Coffee", r"jimma aba jifar$", ("Jimma", "Oromia"), 2016, 2016),
    ("Jimma Aba Jifar", r"jimma aba jifar$|jimma city$", ("Jimma", "Oromia"), 1900, 2100),
    ("Jimma Aba Coffee", r"jimma aba (?:coffee|bunn?a)$", ("Jimma", "Oromia"), 1900, 2100),
    ("Gessete", r"gessete$", ("Jimma", "Oromia"), 1900, 2100),
    ("Legetafo Legedadi", r"legetafo legedadi$", ("Legetafo", "Oromia"), 1900, 2100),
    ("Negele Arsii", r"negele arsii?$", ("Negele Arsi", "Oromia"), 1900, 2100),
    ("Sheger City", rf"sheger {_K}$", ("Sheger", "Oromia"), 1900, 2100),
    # ----------------------------------------------------------------------------------------------- Harar e leste
    ("Harar Beer", r"harr?ar (?:beer|bira)(?: bot+ling(?: fc)?)?$|harar brewery$", ("Harar", "Harari"), 1900, 2100),
    ("Harar City", r"harr?ar(?: city)?$", ("Harar", "Harari"), 1900, 2100),
    ("Ogaden Anbassa", r"ogaden anbassa$", ("Harar", "Harari"), 1900, 2100),
    # ------------------------------------------------------------------------------------------------------- Amhara
    ("Bahir Dar City", rf"bahir dar {_K}$", ("Bahir Dar", "Amhara"), 1900, 2100),
    ("Baher Dar University", r"baher dar univ(?:ersity)?$", ("Bahir Dar", "Amhara"), 1900, 2100),
    ("Fasil Kenema", rf"fasil {_K}(?: fc)?$", ("Gondar", "Amhara"), 1900, 2100),
    ("Dashen Beer", r"dashen (?:beer|birra)(?: fc)?$", ("Gondar", "Amhara"), 1900, 2100),
    ("Kombolcha Textile", r"(?:kombolcha|k) textiles?$|kombelcha cherka cherk$|kcc$", ("Kombolcha", "Amhara"), 1900, 2100),
    ("Tikur Abay Transport", r"tikur abay(?: transport)?$|tikru abay$", ("Dessie", "Amhara"), 1900, 2100),
    ("Woldia SC", rf"wold[iy]a(?: sc| {_K})?$", ("Woldia", "Amhara"), 1900, 2100),
    ("Amhara Development Association", r"amhara development association$", ("", "Amhara"), 1900, 2100),
    # ------------------------------------------------------------------------------------------------------- Tigré
    ("Guna Trading", r"guna(?: t| tigray| trading(?: fc)?| nigd)?$", MEK, 1900, 2100),
    ("Trans Ethiopia", r"trans(?: e| eth| ethiopia)?$", MEK, 1900, 2100),
    ("Mekelle 70 Enderta", rf"mek[e]?l+e 70(?: enderta)?$|mekelle {_K}$", MEK, 1900, 2100),
    ("Midre Genet Shire", r"suhul shire$|midre genet shire$|shire endaselassie(?: fc)?$", ("Shire", "Tigré"), 1900, 2100),
    ("Welwalo Adigrat University", r"w[eo]lwalo(?: a univ| adigrat university| uni)$", ("Adigrat", "Tigré"), 1900, 2100),
    # ----------------------------------------------------------------------------------------------- sem cidade
    ("Textiles (Etiópia)", r"textiles$", NADA, 1994, 1994),
    # ------------------------------------------------------------------------------------- Eritreia (país ERI)
    ("Asmara Brewery", r"(?:asmara )?hamassien$|gs asmara$|asmara(?: brewery)?$", ASM, 1900, 2100),
    ("Embassoyra", r"embassoyra$|embassoria$|akale guzay$", ("", "Eritreia"), 1900, 2100),
    ("Tele SC", r"tele(?: sc)?$", ASM, 1900, 2100),
    ("Key Baher", r"key baher$|ke ay bahir$|red sea$", ASM, 1900, 2100),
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
    ("Awassa Kenema (Awassa)", "Guna Trading (Mekele, Tigray)") vale primeiro como parte do nome; sem regra assim, sai."""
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
    nome = re.sub(r"\s+(F\.?C\.?|S\.?C\.?|SA)$", "", nome)
    return _regra(chave(nome), ano)
