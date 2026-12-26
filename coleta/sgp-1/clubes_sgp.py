"""Identidade dos clubes da liga de Singapura: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões)
aponta para um clube.

Nome de exibição: o nome do clube sem o patrocinador ("BG Tampines Rovers" -> Tampines Rovers), o último que ele usou
na 1ª divisão. Os clubes do Brunei e da Malásia que já estão no banco ficam com o nome de lá (DPMM, Harimau Muda A,
Singapore FA). O Albirex Niigata (S) fica com esse nome, o de todas as temporadas do escopo, embora o clube tenha virado
"FC Jurong" (Albirex Jurong) a partir de 2026/27, fora do escopo (como o Bình Dương no vie-1); o Jurong FC (1975-2003)
é outro clube.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/sgp-1/wikipedia/clubes/, consulta de 23/12/2026), pela lista
de campeões da RSSSF (rsssf/singchamp.html) e pelas notas das páginas da RSSSF:
- troca de nome, o mesmo clube:
  - Warriors = Singapore Armed Forces (FC) (1996-2012) = SAFSA, a Singapore Armed Forces Sports Association (1975-1995):
    o artigo ("founded 1975 as SAFSA"; os títulos de 1978, 1981 e 1986 contados como dele) e a RSSSF ("Warriors
    (includes Singapore Armed Forces)", 14 títulos); trocou de nome em 20/01/2013; saiu da liga depois de 2019;
  - Geylang International = Geylang Internationals (1975) = Geylang United (1996-2012), que voltou ao nome antigo em
    2013 (o artigo; a RSSSF: "Geylang United (includes Geylang International)");
  - Lion City Sailors = Home United (1997-2019) = Police (1996) = Police SA, a Police Sports Association (1982-1995):
    o artigo ("Founded in 1945 as the Police Sports Association, the side was renamed Police FC ahead of the inaugural
    1996 S.League"; o título de 1985 contado como dele); a RSSSF diz "Police were renamed Home United for 1997" e o
    clube foi comprado pela Sea em 14/02/2020 e trocou o nome (parte 3 da regra: o mesmo clube). A dúvida: a lista
    da RSSSF conta o título de 1985 à parte ("Police SA") e o artigo da NFL diz que a Police SA amadora "remained after
    the professional club, Home United, was formed" (há uma Police SA na SFL de hoje). Confirmado em 26/12/2026 (ver
    abaixo);
  - Tanjong Pagar United = Tiong Bahru United (1996-1997) = Tiong Bahru CSC (1982-1995): o artigo ("founded 1974 as
    Tiong Bahru Constituency Sports Club", os títulos de 1983 e 1987 contados como dele) e a RSSSF ("Tiong Bahru United
    changed name to Tanjong Pagar United", "[aka Tiong Bahru]");
  - Balestier Khalsa = Balestier Central (1996-2002) = Balestier United (1989-1995): o artigo ("1975 as Balestier United
    Recreation Club, 1996 as Balestier Central, 2002 as Balestier Khalsa"); a fusão de 2002/03 com o Clementi Khalsa
    ficou com a história do Balestier (parte 4 da regra): o Clementi Khalsa (1999-2002) é outro clube;
  - Hougang United = Sengkang Punggol (2006-2010) = Sengkang Marine (2002-2003) = Marine Castle United (1999-2001;
    "Marine Club" na RSSSF de 1998): o artigo ("founded 1988 as Marine Castle United"; "Sengkang Marine merged with
    Paya Lebar-Punggol to form Sengkang Punggol", e o clube conta a história do Marine Castle): o Paya Lebar Punggol
    (2005) é outro clube;
  - Gombak United = Redhill Rangers (1992): o artigo ("founded 1960 as Redhill Rangers FC, 1998 as Gombak United");
  - Jurong FC = Jurong Town (1989-1994): o artigo ("founded as Jurong Town in 1975, renamed Jurong FC in 1997");
  - Woodlands Wellington = Wellington (o artigo; só da 1ª divisão desde 1996);
  - Super Reds = Korean Super Reds (a RSSSF: "renamed Super Reds FC on Aug 14, 2007"); Sinchi = Sinchi TV (2004);
    Young Lions = Young Lions U-23 (2003); Kaki Bukit SC = Kaki Bukit; Cairnhill = Cairnhill FC; Toa Payoh United =
    Toa Payoh (1985); Tyrwhitt Soccerites = Tyrwhitt (o atual Singapore Xin Hua Sports Club);
  - a seleção de Singapura de 1995 ("Singapore Lions", "i.e. Singapore national team") é o Singapore FA da coleta da
    Malásia (o mesmo time representativo da federação; o artigo "Singapore Lions" redireciona para o "Singapore FA");
- confirmação de 26/12/2026 (pendência de fonte; a pesquisa de 24/12 está em data/cache/ident-sgp-1/), sem mudança:
  a lista de datas de fundação da RSSSF (rsssf.org/tabless/singfound.html, Hans Schöggl, 19/03/2025; cópia em
  data/cache/ident-sgp-1/rsssf_singfound.html) põe os três na linha dos clubes atuais: "1945 Lion City Sailors (Bishan)
  [founded as Police FC; called Home United 1996-2020]" (1945 é o ano da Police Sports Association), "1975 Tanjong
  Pagar United FC [founded as Tiong Bahru Constituency SC]" e "1898 Balestier Khalsa FC [founded as Fathul Karib, 1975
  ---> Balestier United RC, 1996 ---> Balestier Central FC, 2002 merged with Clementi Khalsa FC]". A tabela de títulos
  da lista da Wikipédia ("List of Singapore's football leagues winners") conta igual: "Police SA / Home United / Lion
  City Sailors FC" com o título de 1985, "Tiong Bahru CSC / Tiong Bahru United / Tanjong Pagar United" com 1983 e 1987
  e "Fathul Karib / Balestier United (Balestier Khalsa)". Os clubes amadores que ficaram com os nomes antigos depois de
  1996 (Police SA, Tiong Bahru, Balestier United, nas notas da Wikipédia) são outros clubes, das divisões de baixo;
- separados: Sembawang Rangers (1996, "formed as merger between two NFL sides, Gibraltar Crescent and Sembawang Sports
  Club", fundado em 1996) ≠ Gibraltar Crescent (1991-1995) ≠ Sembawang SC (1982); Farrer Park United ≠ Farrer Park
  Dynamos; Changi CSC ≠ Changi United.
- das tabelas do fórum GIFFA (26/12/2026; extras.giffa_tabela): "Changi Constituency" = Changi CSC (CSC = Constituency
  Sports Club); "Ponggol Constituency" (1976) = Ponggol; Queenstown United, Jalan Besar e Pioneer Arsenal, clubes
  novos (só nas tabelas de 1976 e 1987).

País: o do clube; os convidados de fora entram com o país deles, como a RSSSF e os artigos os tratam ("Etoile FC
('France')", "a South Korean professional football club based in Yishun, Singapore", "a professional association
football club from China based in Taman Jurong", "satellite team of Japanese club Albirex Niigata"): Albirex Niigata
(S) JPN; Étoile FC FRA; Super Reds KOR; Sinchi, Liaoning Guangyuan, Dalian Shide Siwu e Beijing Guoan Talent CHN;
DPMM BRU; Harimau Muda A e B (as seleções de base da Malásia, com estádio na Malásia) MAS; Perth Kangaroos e Darwin
Cubs AUS. O Sporting Afrique (2006, jogadores de quatro países africanos) fica com SGP.
"""
from __future__ import annotations

import re
import unicodedata

SGP = ("Singapura", "Singapura", "SGP")
# nome de exibição -> (cidade, região, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Albirex Niigata (S)": ("Singapura", "Singapura", "JPN"),
    "Ayer Rajah Wanderers": SGP,
    "Balestier Khalsa": SGP,
    "Beijing Guoan Talent": ("Singapura", "Singapura", "CHN"),
    "Cairnhill": SGP,
    "Changi CSC": SGP,
    "Changi United": SGP,
    "Clementi Khalsa": SGP,
    "DPMM": ("Bandar Seri Begawan", "Brunei-Muara", "BRU"),
    "Dalian Shide Siwu": ("Singapura", "Singapura", "CHN"),
    "Darwin Cubs": ("Darwin", "Território do Norte", "AUS"),
    "Étoile FC": ("Singapura", "Singapura", "FRA"),
    "Farrer Park Dynamos": SGP,
    "Farrer Park United": SGP,
    "Geylang International": SGP,
    "Gibraltar Crescent": SGP,
    "Gombak United": SGP,
    "Harimau Muda A": ("Kuala Lumpur", "Kuala Lumpur", "MAS"),
    "Harimau Muda B": ("Pasir Gudang", "Johor", "MAS"),
    "Hougang United": SGP,
    "Jalan Besar": SGP,
    "Jubilee SA": SGP,
    "Jurong FC": SGP,
    "Kaki Bukit SC": SGP,
    "Liaoning Guangyuan": ("Singapura", "Singapura", "CHN"),
    "Lion City Sailors": SGP,
    "Paya Lebar Punggol": SGP,
    "Perth Kangaroos": ("Perth", "Austrália Ocidental", "AUS"),
    "Pioneer Arsenal": SGP,
    "Ponggol": SGP,
    "Queenstown United": SGP,
    "Sembawang Rangers": SGP,
    "Sembawang SC": SGP,
    "Sinchi": ("Singapura", "Singapura", "CHN"),
    "Singapore FA": SGP,
    "South Avenue": SGP,
    "Sporting Afrique": SGP,
    "Super Reds": ("Singapura", "Singapura", "KOR"),
    "Tampines Rovers": SGP,
    "Tanjong Pagar United": SGP,
    "Toa Payoh United": SGP,
    "Tyrwhitt Soccerites": SGP,
    "Warriors": SGP,
    "Woodlands Wellington": SGP,
    "Young Lions": SGP,
}
PAISES = {"SGP": ("Singapura", "AFC"), "JPN": ("Japão", "AFC"), "CHN": ("China", "AFC"), "KOR": ("Coreia do Sul", "AFC"),
          "BRU": ("Brunei", "AFC"), "MAS": ("Malásia", "AFC"), "AUS": ("Austrália", "AFC"), "FRA": ("França", "UEFA")}

# chave normalizada (sem acento, minúscula, sem o "FC" e o "SA"/"CSC"/"SC" do fim; ., -, /, , e ' viram espaço) -> clube
REGRAS: list[tuple[str, str]] = [
    (r"^albirex niigata( fc)?( s| singapore)?$", "Albirex Niigata (S)"),
    (r"^ayer rajah( wanderers)?$", "Ayer Rajah Wanderers"),
    (r"^balestier (khalsa|central|united)$", "Balestier Khalsa"),
    (r"^beijing (guoan( talent)?|g singapore)( singapore)?$", "Beijing Guoan Talent"),
    (r"^cairnhill$", "Cairnhill"),
    (r"^changi( constituency)?$", "Changi CSC"),   # "Changi CSC" (o "CSC" sai na chave); "Changi Constituency" (GIFFA)
    (r"^changi united$", "Changi United"),
    (r"^clementi khalsa$", "Clementi Khalsa"),
    (r"^(brunei )?dpmm$|^duli pengiran muda mahkota$", "DPMM"),
    (r"^dalian shide( siwu)?$", "Dalian Shide Siwu"),
    (r"^darwin cubs$", "Darwin Cubs"),
    (r"^etoile$", "Étoile FC"),
    (r"^farrer park dynamos$", "Farrer Park Dynamos"),
    (r"^farrer park united$", "Farrer Park United"),
    (r"^geyl[ae]n[gd] (international|internationals|united)$", "Geylang International"),
    (r"^gi?l?b?r?altar crescent$|^gilbraltar crescent$", "Gibraltar Crescent"),
    (r"^gombak( united)?$|^redhill rangers$", "Gombak United"),
    (r"^harimau muda( a)?$", "Harimau Muda A"),   # "Harimau Muda" na Wikipédia de 2012
    (r"^harimau muda b$", "Harimau Muda B"),
    (r"^(hougang (united|utd)|sengkang (marine|punggol)|marine castle( united)?|marine club)$", "Hougang United"),
    (r"^jalan besar$", "Jalan Besar"),
    (r"^jubilee$", "Jubilee SA"),
    (r"^jurong( town)?$", "Jurong FC"),
    (r"^kaki bukit$", "Kaki Bukit SC"),
    (r"^liaoning guangyuan$", "Liaoning Guangyuan"),
    (r"^(lion city sailors|home united|police|police sports association)$", "Lion City Sailors"),
    (r"^paya lebar punggol$", "Paya Lebar Punggol"),
    (r"^perth kangaroos$", "Perth Kangaroos"),
    (r"^pioneer arsenal$", "Pioneer Arsenal"),
    (r"^ponggol( constituency)?$", "Ponggol"),   # "Ponggol Constituency" (GIFFA, 1976)
    (r"^queenstown united$", "Queenstown United"),
    (r"^sembawang rangers$", "Sembawang Rangers"),
    (r"^sembawang$", "Sembawang SC"),
    (r"^sinchi( tv)?$", "Sinchi"),
    (r"^singapore (lions|fa)$", "Singapore FA"),
    (r"^south avenue$", "South Avenue"),
    (r"^sporting afrique$", "Sporting Afrique"),
    (r"^(korean |yishun )?super reds$", "Super Reds"),
    (r"^(bg )?tampines rovers$", "Tampines Rovers"),
    (r"^(tanj[ou]ng pa[gh]ar( united)?|t(iu?|ui)ong bahru( united)?)$", "Tanjong Pagar United"),
    (r"^toa payoh( united)?$", "Toa Payoh United"),
    (r"^tyrwhitt( s| soccerites)?$", "Tyrwhitt Soccerites"),
    (r"^(warriors|singapore armed forces|singapore a forces|safsa|armed forces)$", "Warriors"),
    (r"^woodlands wellington$", "Woodlands Wellington"),
    (r"^young lions( u 23| under 23)?$", "Young Lions"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\(s\)", " s ", s)   # "Albirex Niigata (S)"
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[.\-/,']", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+(fc|f c|sa|csc|sc)$", "", s)
    s = re.sub(r"^fc\s+", "", s)
    return s


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp` (em Singapura nenhuma regra depende da temporada)."""
    k = chave(nome)
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None
