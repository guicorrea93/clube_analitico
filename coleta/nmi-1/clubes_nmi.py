"""Clubes da liga das Ilhas Marianas do Norte: o nome de exibição de cada grafia das fontes (RSSSF, Wikipédia, ogol).

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são as notas
da RSSSF ("[*1] Korean FA were renamed FC Arirang after round 1"), os artigos dos clubes e das temporadas na Wikipédia
em inglês (data/coleta/nmi-1/wikipedia/clubes/ e temporadas/) e o campeão de cada edição no ogol
(data/coleta/nmi-1/ogol/campeoes.json). As regras foram conferidas casando a tabela da RSSSF com os jogos e com a tabela
da Wikipédia pelos números (importar.py). Quase todos os clubes têm o nome do patrocinador (um bar, um hotel, uma
empresa): o nome do patrocinador é o nome do clube nas fontes, e só sai quando o clube trocou de nome (Tan Holdings ->
Latte).

Os casos:
- Inter Godfather's = Fiesta Inter Saipan (2006/07 a 2008 Spring; "Fiesta Inter", "Inter") = Inter-Godfather's (2008
  Fall): "The Inter Godfather's, previously known as Fiesta Inter Saipan ... based in Garapan" (Wikipedia, Inter
  Godfather's); a lista de campeões da RSSSF soma os dois ("incl. Fiesta Inter Saipan"); o ogol dá os títulos de 2007 a
  2010 ao "Inter Godfather's Saipan" (48641). A última campanha com o nome próprio é a 2015 Spring.
- Paire = Paire FC = Paire/Inter Godfather's (2016 Spring) = Paire/Inter (2016 Fall) = Paire/Hawaiian Rock (2017 Spring):
  o time conjunto do Paire com o Inter Godfather's ("Inter apparently renamed Hawaiian Rock") voltou a se chamar só
  Paire ("Paire/Hawaiian Rock renamed Paire", RSSSF 2017 Fall) e seguiu com a história do Paire: fica o Paire (D-29 a:
  a fusão continua o clube que ficou com a história). O Inter Godfather's para em 2015 Spring.
- Wild Bill's = Independents (2006/07, renomeado depois da 1ª rodada de 2007: "Independents were renamed Wild Bill's after
  round 1"; de novo Independents em 2008 Spring) = Independent FC / Independent Football Club (2009) = Will Bill's (2008
  Fall, erro de digitação) = Wild Bills = Wild Bill's Independents FC (2015 Spring) = Independent (2013/14). O artigo da
  Wikipédia é "IFC Wild Bills" (o logo diz "Wild Bill's Independents Futbol Club"); o ogol dá os títulos de 2012 a 2014
  ao "Wild Bills Independents Futbol Club" (98412). Fica "Wild Bill's", o nome dos 3 títulos na lista da RSSSF. O
  "Independents FC" da divisão B de 2011 e o "IFC/Thundercats" da divisão B de 2017 (fora do pacote) são outros times do
  mesmo grupo. O Young Guns de 2010 ("Independents Young Guns were only U-18 team") fica à parte.
- MP United = Marianas Pacific United = MP United A (2011; o MP United B jogou a divisão B) = MP United-PTI (2008 Fall) =
  Pacific Telecom (2007) = PTI Guardians (2006/07): "[*3] new name for PTI Guardians" (RSSSF 2007); "Pacific Telecom
  competing under the name MP United - PTI" (Wikipédia, 2008 Northern Mariana Championship); a Wikipédia de 2006/07
  liga "PTI Guardians" ao artigo do MP United. O "MP United 2" da MSL 2 (fora) é o time B.
- KFAS (Korean Football Association on Saipan) = Korean FA (2007, 1ª rodada; 2009; 2013/14) = FC Arirang / Arirang FC
  (2007 e 2008): "Korean FA were renamed FC Arirang after round 1" (2007) e "FC Arirang apparently were renamed Korean
  FA" (2009) = Korean Senior / Korea Senior (2010: "named Korean FA in the previous season", Wikipédia) = Korean
  Football Association (2011). O Korean FA Juniors (2009) = Korean Junior / Korea Junior (2010) é outro time (o dos
  jovens da associação), à parte. O Korean One de 2006/07 ("Korea One") fica à parte: nenhuma fonte o liga ao KFAS.
- Latte = Tan Holdings (2010 a 2023 Spring) = Tan Holdings FC: "The club was known as Tan Holdings FC because of a
  sponsorship by the Tan Holdings Corporation from its founding to August 2023 when it rebranded to its current name"
  (Wikipedia, Latte FC); "[*] Tan Holdings FC were renamed Latte FC" (RSSSF 2023 Fall); o ogol dá os títulos de 2016,
  2017 e 2020/21 ao "Latte Football Club" (98405). Nome de exibição sem o patrocinador: "Latte". O "[N]" da tabela de
  2026 marca a volta à MSL 1 (o Latte jogou a MSL 2 de 2025).
- Matansa = Matansa FC = Matansa Football Club (2009 em diante) = Eleven Tiger / Eleven Tiger FC (2021 Fall a 2023
  Fall): "In 2021, Matansa's first team began competing under the name Eleven Tiger FC ... In Spring 2024, the club
  began competing in the top-flight as Matansa FC" (Wikipedia, Matansa FC; o artigo "Eleven Tiger FC" redireciona para
  ele); "Eleven Tiger apparently was a (temporary) name for the first team of Matansa" (RSSSF 2021). Um clube só
  (decisão (4) do Guilherme de 23/12/2026); a RSSSF conta os títulos em separado ("Eleven Tiger 3", "Matansa 1"). O
  Matansa da divisão B de 2022 e 2023 e o "Matansa 2" da MSL 2 são o time B (fora do pacote).
- Kanoa = Kanoa FC = Kanoa Resort (divisão B de 2012 Fall): "Kanoa FC was founded in 2012 ... has participated in the
  Marianas Soccer League 1 since the 2013 fall season" (Wikipedia). O "Kanoa 2" da MSL 2 é o time B (fora).
- Teen Ayuyu = CNMI U-16 National Team (2017 Spring, "aka Teen Ayuyus") = U-18 National Team A / U18 NT A (2021 Spring e
  Fall) = NMI U18 (2021 Fall, o campeão "CNMI U-18" da lista): a seleção de base das Marianas, um clube só, como a RSSSF
  conta ("Teen Ayuyu (CNMI U-18) 2"; decisão (3) do Guilherme). "Team Ayuyu is made up of players in the CNMI's U-16 and
  U-18 training pool" (RSSSF 2017 Fall).
- All Blue (2019 Fall e 2020 Spring; "All Blue are the national U-19 team") fica à parte (decisão (3)); a Wikipédia liga
  os dois ao artigo da seleção sub-18 e dá a ele o título de 2021 Fall (na observação da edição).
- As outras seleções de base, com o nome da época (decisão (3)): Northern Mariana Islands U-18 B (o "U-18 National Team
  B" de 2021 Spring), Northern Mariana Islands U-17 ("NMI U17", "U-17 National Team", 2022), Northern Mariana Islands
  U-15 ("NMI U15 NT", "NMI U15 MNT", 2023 Fall), com o nome do país em inglês, como "Tahiti U-17" e "Kyrgyzstan U-17"
  no banco. O Marianas Development Team ("Men's Development Team", 2024 e 2026; "Men's Development Team 1", 2025) é o
  time de desenvolvimento da federação (o nome da Wikipédia: "Marianas Development Team"); o "Men's Development Team 2"
  de 2025 é o segundo time dele, à parte ("Marianas Development Team 2"). O 1 de 2025 = o de 2024 e 2026: a confirmar.
- The Old B Bank (2018 Fall a 2021 Spring) é outro clube que o Okadaya (2017 Fall e 2018 Spring): "The Old B Bank is a
  new team formed mostly out of former Okadaya players" (RSSSF 2018): time novo, não troca de nome (D-29 a).
- L&S/Kyung-Seung (de Sadog Tasi, campeão de 2006/07; "L&S/Kyung Seung", "L&S/Jyung Seung") e Onwell Manufacturing (de
  Susupe; "Onwell", "aka Thai Squad"), Real Mariana, Korean One, Alliance, Bangladeshi SC ("Bamgladeshi SC" é erro de
  digitação), Multinational FC, Ol' Aces, Remington, Young Guns, Baek Du San, SKY FC, Sun Palace, Okadaya, Winners &
  Pacific Eco., Victory FC, The One, Hana: um nome só nas fontes.
- Homônimos (o testar_carga recusa nome repetido): "Alliance" (Tanzânia) -> "Alliance (Saipan)"; "Hana FC" (Ilhas
  Salomão) -> "Hana (Saipan)"; "Victory" (Haiti) -> "Victory (Saipan)". Os outros nomes não existem no banco nem nos
  pacotes (consulta de 23/12/2026).
- Os clubes da divisão B/2 que aparecem só nos jogos entre as divisões (2013/14: Shirley's, Thundercats, Sun Palace,
  Women's National Team) ficam fora do pacote (importar.py); têm regra aqui só para o texto da observação.
Todos são de Saipan (região "Saipan", o município da ilha); a cidade é a da RSSSF quando ela diz (Garapan, Sadog Tasi,
Susupe).

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região, país).
"""
from __future__ import annotations

import re
import unicodedata

# exibição -> (cidade, região, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "All Blue": ("", "Saipan", "NMI"),
    "Alliance (Saipan)": ("", "Saipan", "NMI"),
    "Baek Du San": ("", "Saipan", "NMI"),
    "Bangladeshi SC": ("", "Saipan", "NMI"),
    "Hana (Saipan)": ("", "Saipan", "NMI"),
    "Inter Godfather's": ("Garapan", "Saipan", "NMI"),
    "KFAS": ("", "Saipan", "NMI"),
    "Kanoa": ("", "Saipan", "NMI"),
    "Korean FA Juniors": ("", "Saipan", "NMI"),
    "Korean One": ("", "Saipan", "NMI"),
    "L&S/Kyung-Seung": ("Sadog Tasi", "Saipan", "NMI"),
    "Latte": ("", "Saipan", "NMI"),
    "MP United": ("", "Saipan", "NMI"),
    "Marianas Development Team": ("", "Saipan", "NMI"),
    "Marianas Development Team 2": ("", "Saipan", "NMI"),
    "Matansa": ("", "Saipan", "NMI"),
    "Multinational FC": ("", "Saipan", "NMI"),
    "Northern Mariana Islands U-15": ("", "Saipan", "NMI"),
    "Northern Mariana Islands U-17": ("", "Saipan", "NMI"),
    "Northern Mariana Islands U-18 B": ("", "Saipan", "NMI"),
    "Okadaya": ("", "Saipan", "NMI"),
    "Ol' Aces": ("", "Saipan", "NMI"),
    "Onwell Manufacturing": ("Susupe", "Saipan", "NMI"),
    "Paire": ("", "Saipan", "NMI"),
    "Real Mariana": ("", "Saipan", "NMI"),
    "Remington": ("", "Saipan", "NMI"),
    "SKY FC": ("", "Saipan", "NMI"),
    "Sun Palace": ("", "Saipan", "NMI"),
    "Teen Ayuyu": ("", "Saipan", "NMI"),
    "The Old B Bank": ("", "Saipan", "NMI"),
    "The One": ("", "Saipan", "NMI"),
    "Victory (Saipan)": ("", "Saipan", "NMI"),
    "Wild Bill's": ("", "Saipan", "NMI"),
    "Winners & Pacific Eco.": ("", "Saipan", "NMI"),
    "Young Guns": ("", "Saipan", "NMI"),
}
# os da divisão B/2 que só aparecem nos jogos entre as divisões (fora do pacote)
FORA = {"Shirley's", "Thundercats", "Women's National Team"}

REGRAS: dict[str, str] = {
    "allblue": "All Blue",
    "alliance": "Alliance (Saipan)",
    "baekdusan": "Baek Du San",
    "bangladeshi": "Bangladeshi SC", "bamgladeshi": "Bangladeshi SC",
    "hana": "Hana (Saipan)",
    "intergodfathers": "Inter Godfather's", "inter": "Inter Godfather's", "fiestainter": "Inter Godfather's",
    "fiestaintersaipan": "Inter Godfather's", "intergodfatherssaipan": "Inter Godfather's",
    "kfas": "KFAS", "koreanfa": "KFAS", "arirang": "KFAS", "koreanfootballassociation": "KFAS",
    "koreanfootballassociationonsaipan": "KFAS", "koreansenior": "KFAS", "koreasenior": "KFAS",
    "kanoa": "Kanoa", "kanoaresort": "Kanoa",
    "koreanfajuniors": "Korean FA Juniors", "koreanjunior": "Korean FA Juniors", "koreajunior": "Korean FA Juniors",
    "koreanone": "Korean One", "koreaone": "Korean One",
    "lskyungseung": "L&S/Kyung-Seung", "lsjyungseung": "L&S/Kyung-Seung",
    "latte": "Latte", "tanholdings": "Latte",
    "mpunited": "MP United", "mpuniteda": "MP United", "mpunitedpti": "MP United", "marianaspacificunited": "MP United",
    "pacifictelecom": "MP United", "ptiguardians": "MP United",
    "mensdevelopmentteam": "Marianas Development Team", "mensdevelopment1": "Marianas Development Team",
    "mensdevelopmentteam1": "Marianas Development Team", "marianasdevelopmentteam": "Marianas Development Team",
    "marianasdevelopmentteam1": "Marianas Development Team",
    "mensdevelopment2": "Marianas Development Team 2", "mensdevelopmentteam2": "Marianas Development Team 2",
    "marianasdevelopmentteam2": "Marianas Development Team 2",
    "matansa": "Matansa", "eleventiger": "Matansa",
    "multinational": "Multinational FC",
    "nmiu15nt": "Northern Mariana Islands U-15", "nmiu15mnt": "Northern Mariana Islands U-15",
    "nmiu17": "Northern Mariana Islands U-17", "u17nationalteam": "Northern Mariana Islands U-17",
    "u18nationalteamb": "Northern Mariana Islands U-18 B", "u18ntb": "Northern Mariana Islands U-18 B",
    "okadaya": "Okadaya",
    "olaces": "Ol' Aces",
    "onwell": "Onwell Manufacturing", "onwellmanufacturing": "Onwell Manufacturing",
    "paire": "Paire", "paireinter": "Paire", "paireintergodfathers": "Paire", "pairehawaiianrock": "Paire",
    "realmariana": "Real Mariana",
    "remington": "Remington",
    "sky": "SKY FC",
    "sunpalace": "Sun Palace",
    "teenayuyu": "Teen Ayuyu", "cnmiu16nationalteam": "Teen Ayuyu", "u18nationalteama": "Teen Ayuyu",
    "u18nta": "Teen Ayuyu", "nmiu18": "Teen Ayuyu", "cnmiu18": "Teen Ayuyu",
    "theoldbbank": "The Old B Bank", "oldbbank": "The Old B Bank",
    "theone": "The One",
    "victory": "Victory (Saipan)",
    "wildbills": "Wild Bill's", "wildbill": "Wild Bill's", "willbills": "Wild Bill's", "wildbillsindependents": "Wild Bill's",
    "ifcwildbills": "Wild Bill's", "independents": "Wild Bill's", "independent": "Wild Bill's",
    "wildbillsindependentsfutbol": "Wild Bill's",
    "winnerspacificeco": "Winners & Pacific Eco.",
    "youngguns": "Young Guns",
    # divisão B/2 (fora do pacote)
    "shirleys": "Shirley's", "thundercats": "Thundercats", "womensnationalteam": "Women's National Team",
}


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\([^)]*\)|\{\{[^}]*\|([^}]*)\}\}", lambda m: m.group(1) or " ", s)   # "(NMI U-19)", "{{nobr|...}}"
    s = re.sub(r"\b(f\.?c\.?|s\.?c\.?|football club|futbol club|club)\b", " ", s)
    return re.sub(r"[^a-z0-9]", "", s)


def clube(nome: str, tp: str = "") -> str | None:
    return REGRAS.get(chave(nome))


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    exib = set(REGRAS.values()) - FORA
    print("sem CLUBES:", exib - set(CLUBES), "| sem regra:", set(CLUBES) - exib)
