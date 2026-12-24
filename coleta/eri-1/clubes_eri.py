"""Identidade dos clubes da Eritreia: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Adulis", "Al-Tahrir", "Denden", "Tesfa").
- Os clubes eritreus que já estão no eth-1 (os campeões etíopes de Asmara, com país ERI; decisão do Guilherme, 23/12)
  usam o MESMO nome de exibição de lá: "Key Baher" e "Asmara Brewery" (o Tele SC e o Embassoyra não aparecem depois da
  independência).
- Os que mudaram de nome são um só, pelas notas da RSSSF ("aka" nas tabelas e na lista de campeões) e pela decisão do
  Guilherme (24/12, decisão 6, opção A):
  Key Baher = Red Sea FC = Keiyh Bahri = Keih Bahri ("Red Sea FC (Asmara) [aka Keiyh Bahri FC]", 2006 e 2006/07; "Red Sea
  aka Keih-Bahri Club", 2024; a lista etíope da RSSSF: "Key Baher (Asmara; aka Red Sea)"); Asmara Brewery = Brewery =
  Asmara Bira = Asmara Berra = Asmara Beer ("Asmara Bira [aka Brewery or Asmara Beer]", a contagem de títulos da lista;
  "Asmara Berra (Brewery)", 2008; eritfound: "Asmara Birra [founded as Hamassien]"); Al-Tahrir = Police ("[aka Police]",
  1995/96); Awet = Eritrea Shoe Factories ("[aka Eritrea Shoe Factories]", 1995/96; "AWET aka Eritrea Shoes Factory",
  1996/97); Food Factory = F.P. ("F.P. (aka Food Factory)", 2000/01); Kinfi = Air Force = Airforce = Haile Ayer ("Air
  Force [aka Haile Ayer]", 2004/05; "[aka Haile Ayer, Kinfi]", 2006/07; "Kinfi" na tabela de 2008); Mdlaw Megbi = Megbi =
  Megbie; Al-Nasr de Keren = Alneser ("Alneser (Keren) [aka Al-Nasr]", 2006; eritfound: "Al Nasser FC (Keren)").
- Juntados pela grafia (sem nota que os ligue; pendência para a revisão): Edaga Hamus = Edagahmus = Edagahamus; Geza
  Banda = Geza-Banda = Ghezabanda = "Geza Banda Centro" (2006, 2ª divisão); Akria = Akrai; Maitemenai = Maitemanai =
  Maitemenay; Adi Kieh = Adikieh (2024); o "Anseba" do Eritrean Club Championship de 2025 e 2026 (o campeão da zona de
  Anseba) com o Anseba Sports Club (Keren), campeão de 2003.
- Separados: o Denden (de Asmara, do Ministério da Defesa: "Denden represents the Ministry of Defense") e o Denden de
  Keren (2024: "Denden (Asmara) 5-0 Denden (Keren)"); o "Asmara" (2004/05) e o Asmara Brewery (os dois na tabela de
  2004/05); o "Ghedem" e o "Hintsa" de 2008 (adversários do Tesfa que não estão na tabela final) com o nome que a página
  dá.
- Nomes genéricos levam a cidade ou o país: "Al-Nasr de Keren" (há Al-Nasr na Líbia, no Bahrein, na Síria...), "Al-Hilal
  (Eritreia)" (o da zona de Anseba; há Al-Hilal na Arábia Saudita, no Sudão, na Líbia...), "LaSalle (Eritreia)" (há o
  Lasalle de Aruba), "City Center de Asmara" e "Chemical de Asmara".
- Regiões (as seis zonas da Eritreia): Maekel (Asmara), Anseba (Keren), Debub, Gash-Barka, Mar Vermelho Setentrional e
  Mar Vermelho Meridional. Os clubes das ligas da Zona Central (Zoba Maekel) são de Asmara.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

ASM = ("Asmara", "Maekel")
KER = ("Keren", "Anseba")
ANS = ("", "Anseba")
DEB = ("", "Debub")
GBK = ("", "Gash-Barka")
MVS = ("", "Mar Vermelho Setentrional")
MVM = ("", "Mar Vermelho Meridional")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("[?]", "?")}
# país dos clubes que não são da Eritreia (nenhum)
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------- Maekel (Asmara): os do eth-1
    ("Key Baher", r"red sea(?: fc| club)?(?: asmara)?$|key baher$|kei(?:y?h)? ?bahri?(?: fc| club)?$", ASM, 1900, 2100),
    ("Asmara Brewery", r"(?:asm[ae]ra )?(?:brewery|bira|birra|berra|beer)(?: brewery)?$|(?:asmara )?hamassien$",
     ASM, 1900, 2100),
    # ----------------------------------------------------------------------------------------- Maekel (Asmara)
    ("Adulis", r"adulis(?: club| sc)?$", ASM, 1900, 2100),
    ("Al-Tahrir", r"(?:fc )?al ?tahrir(?: fc)?$", ASM, 1900, 2100),
    ("Denden de Keren", r"denden keren$", KER, 1900, 2100),
    ("Denden", r"denden(?: fc)?(?: asmara)?$", ASM, 1900, 2100),
    ("Tesfa", r"te(?:sf|fs)a(?: fc)?$", ASM, 1900, 2100),   # ("Tefsa FC", 2004/05, rodada 19: erro de digitação)
    ("Hintsa", r"hintsa(?: fc)?(?: asmara)?$", ASM, 1900, 2100),
    ("Kinfi", r"air ?force$|haile ayer$|kinfi(?: fc)?$", ASM, 1900, 2100),
    ("Awet", r"awet$|(?:eritrea |asmara )?shoes? factor(?:y|ies)$", ASM, 1900, 2100),
    ("Food Factory", r"food factory$|f p$", ASM, 1900, 2100),
    ("Lalimba", r"lalimba$", ASM, 1900, 2100),
    ("Beilul", r"beilul$", ASM, 1900, 2100),
    ("Chemical de Asmara", r"chemical$", ASM, 1900, 2100),
    ("Dahlak", r"dahlak$", ASM, 1900, 2100),
    ("Berhan", r"berhan$", ASM, 1900, 2100),
    ("Haben", r"haben$", ASM, 1900, 2100),
    ("CH-Star", r"ch star$", ASM, 1900, 2100),
    ("Mdlaw Megbi", r"(?:mdlaw )?megbie?(?: asmara)?$", ASM, 1900, 2100),
    ("Edaga Hamus", r"edaga ?ha?mus$", ASM, 1900, 2100),
    ("Asmara", r"asmara$", ASM, 1900, 2100),
    ("Mai Anbessa", r"mai a[nm]b?b?ess?a$", ASM, 1900, 2100),
    ("Bet Mokha", r"bet mo(?:kha|qua)$", ASM, 1900, 2100),
    ("Eretro German", r"eretro german$", ASM, 1900, 2100),
    ("Geza Banda", r"g(?:h)?eza ?banda(?: centro)?$", ASM, 1900, 2100),
    ("Akria", r"akr(?:ia|ai)(?: fc)?$", ASM, 1900, 2100),
    ("City Center de Asmara", r"city cent(?:er|re)(?: fc)?$", ASM, 1900, 2100),
    ("Ghedem", r"ghe?dem$", ASM, 1900, 2100),
    ("Maitemenai", r"mai ?tem[ae]na[iy](?: fc)?$", ASM, 1900, 2100),
    ("Sembel Construction", r"sembel construction$", ASM, 1900, 2100),
    ("Segen Construction", r"segen construction$", ASM, 1900, 2100),
    ("Paradiso", r"paradiso(?: fc)?$", ASM, 1900, 2100),
    # --------------------------------------------------------------------------------------------- Anseba (Keren)
    ("Al-Nasr de Keren", r"(?:fc )?(?:al ?nas+e?r|alneser)(?: fc)?(?: keren)?$", KER, 1900, 2100),
    ("Anseba", r"anseba(?: sports club| sc| s c)?(?: keren)?$", KER, 1900, 2100),
    ("Al-Hilal (Eritreia)", r"al ?hilal$", ANS, 1900, 2100),
    ("LaSalle (Eritreia)", r"la ?salle$", ANS, 1900, 2100),
    # ------------------------------------------------------------------------------------------------------ Debub
    ("Mendefera", r"mendefera$", ("Mendefera", "Debub"), 1900, 2100),
    ("Adi Kieh", r"adi ?kieh$|adi keyh$", ("Adi Keyh", "Debub"), 1900, 2100),
    ("Senafe", r"senafe$", ("Senafe", "Debub"), 1900, 2100),
    ("Debub", r"debub$", DEB, 1900, 2100),
    # ------------------------------------------------------------------------------------------------- Gash-Barka
    ("Barentu", r"barentu$", ("Barentu", "Gash-Barka"), 1900, 2100),
    ("Agordat", r"agordat$", ("Agordat", "Gash-Barka"), 1900, 2100),
    ("Gash-Barka", r"gash barka$", GBK, 1900, 2100),
    # ------------------------------------------------------------------------- Mar Vermelho Setentrional e Meridional
    ("Afabet", r"afabet$", ("Afabet", "Mar Vermelho Setentrional"), 1900, 2100),
    ("Nakfa", r"nakfa$", ("Nakfa", "Mar Vermelho Setentrional"), 1900, 2100),
    ("Cemento", r"cemento$", MVS, 1900, 2100),
    ("Dankalia", r"dankalia$", MVM, 1900, 2100),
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
    ("Denden (Keren)", "Red Sea FC (Asmara)") vale primeiro como parte do nome; sem regra assim, sai."""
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
    nome = re.sub(r"\s+(FC|SC|C|Fc)$", "", nome)
    return _regra(chave(nome), ano)
