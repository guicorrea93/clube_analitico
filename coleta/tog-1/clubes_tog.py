"""Identidade dos clubes do Togo: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("ASKO Kara", "Dynamic Togolais", "AC Semassi").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (togochamp.html) e pelas notas das páginas:
  AS OTR = AS Douane ("AS Douanes were renamed AS de l'Office Togolaise des Recettes", nota [*] de 2016/17; decisão do
  Guilherme, 23/12/2026); AC Barracuda = AS Togo-Port ("[*] AS Togo-Port were renamed AC Barracuda", 2023/24); Dynamic
  Togolais = Dyto ("[aka Dyto]"); ASKO Kara = Association Sportive de la Kozah ("ASKO =
  Association Sportive de la Kozah"); OC Agaza = Agaza OS = Omnisports Club Agaza; Gbohloé-Su = Gbohloé-Su des Lacs.
  2ª fonte (pesquisa de pendências de fonte de 25/12/2026): AC Barracuda = AS Togo-Port também no republicoftogo.com
  (02/07/2023); AS OTR = AS Douane também no site do OTR (18/09/2015). O Kakadlé ("Kakadlé FC (Défalé)", 2005/06) e o
  "Kakadl" das páginas recentes ("Kakadi" no ogol) são o mesmo clube, de Défalé (prefeitura de Doufelgou): identidade de
  confiança média.
- O Lomé 1 (o superclube da reforma de 1974, fusão de Etoile Filante, Modèle e Dynamic Togolais; depois Déma Club;
  desfeito em 1978) é um clube próprio, com os 3 títulos de 1974 a 1976 (decisão do Guilherme, 23/12/2026).
- Separados (sem nota que os ligue): o ASKO Kara (Association Sportive de la Kozah, 1976) e o ASC Kara (Association
  Sportive des Conducteurs de la Kozah, promovido em 2017/18); o Entente II (Lomé) e o Entente de Lomé.
- Nome repetido em outro país: o Etoile Filante leva a cidade ("Etoile Filante de Lomé"; há o de Koutiala no mli-1 e o
  de Ouagadougou em Burkina Faso).
- Nomes do ogol: "ASKO", "AS OTR", "Dyto", "Semassi", "Gbohloé-Su", "Unisport", "Koroki" e outros curtos. Os do
  Flashscore (2011/12) vão para o nome de exibição em flashscore.NOMES.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

LOM = ("Lomé", "Grand Lomé")
SOK = ("Sokodé", "Centrale")
KAR = ("Kara", "Kara")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são do Togo
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------------- Lomé
    ("Lomé 1", r"lome (?:1|i)$|lome un$|dema(?: club)?$", LOM, 1974, 1977),
    ("Etoile Filante de Lomé", r"(?:as )?e?toile filante(?: de| du)?(?: lome| togo)?$|etoile$", LOM, 1900, 2100),
    ("Modèle de Lomé", r"(?:ac |co |club omnisports )?modele(?: de)?(?: lome)?$", LOM, 1900, 2100),
    ("Dynamic Togolais", r"dynamic togolais(?: fc)?(?: de)?(?: lome)?$|dyto(?: fc)?(?: lome)?$|dymamic togolais$", LOM, 1900, 2100),
    ("OC Agaza", r"(?:oc |olympique club |omnisports club |oc omnisports )?agaza(?: os| omnisports?)?(?: de)?(?: lome)?$",
     LOM, 1900, 2100),
    ("ASFOSA", r"asfosa(?: lome)?$|as (?:de la )?foret sacree$", LOM, 1900, 2100),
    ("Entente II", r"entente (?:ii|2)(?: lome)?$", LOM, 1900, 2100),
    ("Aiglons de Lomé", r"aiglons(?: de)?(?: lome)?$", LOM, 1900, 2100),
    ("AS OTR", r"(?:as )?douanes?(?: de)?(?: lome)?$|as (?:des )?douanes?(?: lome)?$|association sportive (?:des )?douanes$|"
               r"(?:as )?otr(?: lome)?$|association sportive de l office togolaise? des recettes(?: lome)?$",
     LOM, 1900, 2100),
    ("FC La Semeuse", r"(?:fc )?(?:la )?semeuse(?: de)?(?: lome)?$", LOM, 1900, 2100),
    ("Togo Telecom", r"togo ?telecom(?: fc)?(?: lome)?$|telecom$", LOM, 1900, 2100),
    ("AC Merlan", r"(?:ac |athletic club )?merlan(?: de)?(?: lome)?$", LOM, 1900, 2100),
    ("AC Barracuda", r"(?:ac )?barracuda(?: de)?(?: lome)?$|(?:as |association sportive )?togo port(?: de)?(?: lome)?$",
     LOM, 1900, 2100),
    ("Dumas", r"dumas$", NADA, 1900, 2100),
    ("Léopards", r"leopards$", NADA, 1900, 2100),
    # ------------------------------------------------------------------------------------------- Maritime e Plateaux
    ("Gbohloé-Su", r"gbohloe ?(?:su|sue|ssou)(?: des lacs)?(?: fc)?(?: de)?(?: aneho)?$|ghohloe sue$|gbohloe$",
     ("Aného", "Maritime"), 1900, 2100),
    ("Kpetsu", r"kpetsu(?: de)?(?: tsevie)?$", ("Tsévié", "Maritime"), 1900, 2100),
    ("Espoir de Tsévié", r"espoir(?: fc)?(?: de)?(?: tsevie)?$", ("Tsévié", "Maritime"), 1900, 2100),
    ("Ifodjè", r"ifodje(?: de| d)?(?: atakpame)?$", ("Atakpamé", "Plateaux"), 1900, 2100),
    ("Gomido", r"gomid[oe](?: fc)?(?: de)?(?: kpalime| palime)?$", ("Kpalimé", "Plateaux"), 1900, 2100),
    ("Okiti", r"okiti(?: fc)?(?: de)?(?: badou)?$", ("Badou", "Plateaux"), 1900, 2100),
    ("Maranatha", r"maranatha(?: fc| football club)?(?: de)?(?: fiokpo)?(?: wome)?$", ("Fiokpo", "Plateaux"), 1900, 2100),
    ("Abou Ossé", r"abou ?[o0]sse(?: fc)?(?: de)?(?: anie)?$", ("Anié", "Plateaux"), 1900, 2100),
    ("Kotoko de Lavié", r"kotoko(?: fc)?(?: de)?(?: lavie)?$", ("Lavié", "Plateaux"), 1900, 2100),
    ("Anges de Notsè", r"(?:les )?anges(?: fc)?(?: de)?(?: notse)?$", ("Notsè", "Plateaux"), 1900, 2100),
    # ------------------------------------------------------------------------------------------------- Centrale
    ("AC Semassi", r"(?:ac )?s[ea]m+assi(?: fc)?(?: de)?(?: sokode)?$", SOK, 1900, 2100),
    ("Tchaoudjo AC", r"tchaoudjo(?: ac| athletic club)?(?: de)?(?: sokode)?$", SOK, 1900, 2100),
    ("Unisport de Sokodé", r"unisport(?: fc)?(?: de)?(?: sokode)?$", SOK, 1900, 2100),
    ("US Koroki", r"(?:us |union sportive )?koroki(?: metete)?(?: de)?(?: tchamba)?$", ("Tchamba", "Centrale"), 1900, 2100),
    ("Sara Sport", r"sara ?(?:sport|sports)?(?: fc)?(?: de)?(?: bafilo)?$", ("Bafilo", "Kara"), 1900, 2100),
    ("Dzahini", r"dzahini(?: fc)?(?: de)?(?: amou oblo)?$", ("Amou-Oblo", "Plateaux"), 1900, 2100),
    # ----------------------------------------------------------------------------------------------- Kara e Savanes
    ("ASKO Kara", r"asko(?: fc)?(?: de)?(?: lama)?(?: kara)?$|association sportive de la kozah$|as kozah$", KAR, 1900, 2100),
    ("ASC Kara", r"asc(?:k| kara)(?: de kara)?$|association sportive des conducteurs de la kozah$", KAR, 1900, 2100),
    ("Gbikinti de Bassar", r"gb(?:ikinti|itinki)(?: fc)?(?: de)?(?: bassar)?$", ("Bassar", "Kara"), 1900, 2100),
    ("Kakadlé", r"kakad(?:le?|i)(?: fc)?(?: de)?(?: defale| niamtougou| doufelgou)?$", ("Défalé", "Kara"), 1900, 2100),
    ("Doumbé", r"doumbe(?: fc)?(?: de)?(?: sansanne| sausanne| susanne| sansanne mango| sausanne moungo| sansanne moungo| "
               r"susanne moungo| mango)?$", ("Sansanné-Mango", "Savanes"), 1900, 2100),
    ("Foadan", r"foadan(?: fc| football club)?(?: de)?(?: dapaong| dapang| dapong| dapoang)?$", ("Dapaong", "Savanes"),
     1900, 2100),
    ("AS Binah", r"(?:as )?binah(?: fc)?(?: de)?(?: pagouda)?$", ("Pagouda", "Kara"), 1900, 2100),
    ("Agouwa", r"agouwa(?: de)?(?: koussountou)?$", ("Koussountou", "Centrale"), 1900, 2100),
    ("CDF Haknour", r"(?:cdf )?haknour(?: de)?(?: bafilo)?$", ("Bafilo", "Kara"), 1900, 2100),
    ("Tambo", r"tambo(?: fc)?(?: de)?(?: datcha)?$", ("Datcha", "Plateaux"), 1900, 2100),
    ("US Masséda", r"(?:us |union sportive )?(?:de )?masseda$", NADA, 1900, 2100),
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
    ("ASKO (Kara)", "Gomido (Kpalimé)") vale primeiro como parte do nome; sem regra assim, sai."""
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
