"""Identidade dos clubes da Philippines Football League (phi-1): cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista
de campeões) aponta para um clube.

Nome de exibição: o último nome que o clube usou na PFL, sem o patrocinador e sem o "FC" ("Dynamic Herb Cebu FC" ->
Cebu FC, como o artigo da Wikipédia, "Cebu F.C.", "also known as Dynamic Herb Cebu FC for sponsorship reasons";
"Globe Green Archers United" -> Green Archers United). Exceções, com o motivo:
- Mendiola 1991: o nome de 2025/26, "Valenzuela PB-Mendiola", é a parceria de uma temporada com a cidade de Valenzuela
  (o artigo continua "Mendiola F.C. 1991" e dá o escudo "As Valenzuela PB-Mendiola (2025-2026)");
- Global Cebu: o nome oficial nas três temporadas da PFL (RSSSF 2019: "official name is Global Cebu FC due to licensing
  issues; however, the club refers to itself as Global Makati FC"); o artigo hoje é "Global Makati F.C.";
- Loyola (Filipinas): "Loyola" já é de um clube de outro país no banco; a cidade mudou (Manila até 2024, Victorias em
  2024/25), então o nome leva o país, como "Al-Nasr (Bahrein)" no bhr-1;
- Philippine Air Force e Philippine Army: os nomes oficiais (os artigos e a RSSSF), porque "Air Force" e "Army" já são
  de clubes de outros países no banco.

Identidade (regra D-29 a: (1) troca de nome ou mudança de cidade do mesmo clube = mesmo clube; (2) compra ou
transferência da vaga e refundação = outro clube; (3) a venda do clube que guarda a história é o mesmo clube; (4) a
fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos artigos dos clubes na Wikipédia
em inglês (data/coleta/phi-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas da RSSSF e pela lista de campeões
da RSSSF (rsssf/philchamp.html):
- United City = Ceres-Negros (2017 a 2019) = Ceres-La Salle (UFL, fora do escopo): o artigo ("From 2012 to 2020, the
  club was known as Ceres ... renamed Ceres-Negros in 2017"; "Yanson was forced to sell the club ... renamed United
  City") e a RSSSF ("Ceres-Negros FC were renamed United City FC", 2020; a lista conta os 4 títulos juntos). A venda de
  2020 levou o clube com a história e mudou a sede de Bacolod para Capas (regras 1 e 3). Saiu no meio de 2022/23 e
  antes de 2024/25;
- Kaya-Iloilo = Kaya FC Makati (2017) = Kaya FC (2018): o artigo ("Founded in 1996 as Kaya Futbol Club in Makati";
  mudou para Iloilo em 2018) e a RSSSF ("Kaya FC were renamed Kaya-Iloilo FC", 2019);
- Loyola (Filipinas) = FC Meralco Manila (2017) = Loyola FC (2024) = Loyola FC Victorias (2024/25): o artigo ("Founded
  as Loyola Agila Football Club in 2006, the club changed its name to Loyola Meralco Sparks in 2011 ... In 2017, the
  club changed its name to Meralco Manila ... In January 2018 ... renamed Loyola Football Club"; o artigo "F.C.
  Meralco Manila" redireciona para o "Loyola F.C."); a RSSSF de 2024/25: "Loyola had represented Manila in the 2024
  season";
- Global Cebu = Global (UFL) = Global Makati: o artigo ("In 2017, the club moved to Cebu City and renamed itself to
  Global Cebu F.C."); o "United Makati" de 2019, que não confirmou a participação na PFL, é o mesmo clube;
- Stallion Laguna = Stallion FC (UFL; "the club moved to the Biñan Football Stadium in Biñan, Laguna in 2016");
- Aguilas-UMak = Davao Aguilas (2017, 2018, 2024, 2024/25): o artigo ("It was formerly known as Davao Aguilas Football
  Club"; a pausa de 2019 a 2023 não refundou o clube: "the club resumed operations again in July 2020") e a RSSSF
  ("Davao Aguilas were renamed Aguilas-UMak", 2025/26; mudou para Makati);
- Mendiola 1991 = Mendiola FC 1991 = Valenzuela PB-Mendiola (2025/26; RSSSF: "Mendiola 1991 were renamed Valenzuela
  PB-Mendiola");
- Maharlika = Maharlika Manila (2020, 2022/23) = Maharlika Taguig (2024, 2024/25): a RSSSF ("Maharlika Manila FC were
  renamed Maharlika Taguig FC", 2024; "Maharlika Taguig were renamed Maharlika", 2025/26);
- Cebu FC = Dynamic Herb Cebu (o patrocinador; o artigo "Cebu F.C.");
- Green Archers United = Globe Green Archers United (2019, na Philippine Premier League, fora do escopo);
- JPV Marikina = JP Voltes (UFL): o artigo ("Japan Philippines Voltes Marikina Football Club, commonly known as JP
  Voltes");
- Don Bosco Garelli United = DB Garelli = Garelli United (ogol);
- separados: o Azkals Development Team (2020 e 2022/23, o time de base da federação; "-." na tabela de 2022/23) e o
  Philippine Youth National Team (2024/25, a seleção de base da federação que o artigo da temporada chama de "PFF
  Developmental Team"): a RSSSF diz que "it is yet to be confirmed whether Philippine Youth National Team is a
  continuation of the Azkals Development Team"; ficam dois clubes. Confirmado em 24/12/2026: o ADT era um clube
  (fundado em 2020, "managed similar to a professional club") que saiu da PFL em 23/05/2023; o artigo da temporada de
  2024/25 diz que a liga anunciou "the participation of the Philippine national youth team as the PFF Developmental
  Team, similar to the previous Azkals Development Team", e o artigo da seleção sub-20 diz que ela jogou a PFL de
  2024/25 como "PFF Youth National Team" (a seleção, e não o clube de 2020).

País: todos PHI (nenhum convidado de fora na PFL).
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, região, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Aguilas-UMak": ("Makati", "Metro Manila", "PHI"),
    "Azkals Development Team": ("Carmona", "Cavite", "PHI"),
    "Cebu FC": ("Cebu", "Cebu", "PHI"),
    "Don Bosco Garelli United": ("Makati", "Metro Manila", "PHI"),
    "Global Cebu": ("Cebu", "Cebu", "PHI"),
    "Green Archers United": ("Lipa", "Batangas", "PHI"),
    "Ilocos United": ("Vigan", "Ilocos Sur", "PHI"),
    "JPV Marikina": ("Marikina", "Metro Manila", "PHI"),
    "Kaya-Iloilo": ("Iloilo", "Iloilo", "PHI"),
    "Loyola (Filipinas)": ("Victorias", "Negros Occidental", "PHI"),
    "Maharlika": ("Taguig", "Metro Manila", "PHI"),
    "Manila Digger": ("Taguig", "Metro Manila", "PHI"),
    "Manila Montet": ("Manila", "Metro Manila", "PHI"),
    "Mendiola 1991": ("Valenzuela", "Metro Manila", "PHI"),
    "One Taguig": ("Taguig", "Metro Manila", "PHI"),
    "Philippine Air Force": ("Pasay", "Metro Manila", "PHI"),
    "Philippine Army": ("Taguig", "Metro Manila", "PHI"),
    "Philippine Youth National Team": ("Carmona", "Cavite", "PHI"),
    "Stallion Laguna": ("Biñan", "Laguna", "PHI"),
    "Tuloy": ("Muntinlupa", "Metro Manila", "PHI"),
    "United City": ("Capas", "Tarlac", "PHI"),
}
PAISES = {"PHI": ("Filipinas", "AFC")}

# chave normalizada (sem acento, minúscula, sem o "FC"/"F.C."; ., -, –, /, , e ' viram espaço) -> clube
REGRAS: list[tuple[str, str]] = [
    (r"^(davao )?aguilas( umak)?$", "Aguilas-UMak"),
    (r"^(azkals( development (team|club))?|adt|adc)$", "Azkals Development Team"),
    (r"^((dynamic herb|dh) )?cebu$", "Cebu FC"),
    (r"^(don bosco|db)? ?garelli( united)?$|^don bosco garelli united$", "Don Bosco Garelli United"),
    (r"^global( cebu| makati)?$", "Global Cebu"),
    (r"^(globe )?green archers( united)?$", "Green Archers United"),
    (r"^ilocos( united)?$", "Ilocos United"),
    (r"^(jpv|jp voltes)( marikina)?$", "JPV Marikina"),
    (r"^kaya( makati| iloilo)?$", "Kaya-Iloilo"),
    (r"^(meralco( manila)?|loyola( meralco sparks| victorias)?)$", "Loyola (Filipinas)"),
    (r"^maharlika( manila| taguig| taguig manila)?$", "Maharlika"),   # "Maharlika Taguig FC Manila FC" (transfermarkt)
    (r"^manila digger$", "Manila Digger"),
    (r"^manila montet$", "Manila Montet"),
    (r"^(valenzuela pb )?mendiola( 1991)?$", "Mendiola 1991"),
    (r"^(one taguig|city of taguig)$", "One Taguig"),
    (r"^(philippine )?air force$|^paf$", "Philippine Air Force"),
    (r"^(philippine )?army$", "Philippine Army"),
    (r"^(philippine (youth (national team|nt)|ynt)|pff (developmental|youth national) team|philippines u 20|"
     r"philippines national under 20 football team)$", "Philippine Youth National Team"),
    (r"^stallion( laguna)?$", "Stallion Laguna"),
    (r"^tuloy$", "Tuloy"),
    (r"^(united city|ceres( negros| la salle)?)$", "United City"),
]


def chave(nome: str) -> str:
    s = re.sub(r"[–—‐�]", "-", nome)   # o travessão da Wikipédia ("Ceres–Negros") antes de tirar os acentos
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\(.*?\)", " ", s)   # a cidade entre parênteses da RSSSF ("Kaya-Iloilo (Iloilo)")
    s = re.sub(r"[.\-/,'–]", " ", s)
    s = re.sub(r"\b(fc|f c)\b", " ", s)   # "FC Meralco Manila", "Mendiola FC 1991", "Kaya FC Makati"
    return re.sub(r"\s+", " ", s).strip()


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp` (na PFL nenhuma regra depende da temporada)."""
    k = chave(nome)
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        print(n, "->", chave(n), "->", clube(n))
