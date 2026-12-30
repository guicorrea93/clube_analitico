"""Identidade dos clubes da liga cambojana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome atual do clube, sem o patrocinador ("Tiffy Army", "Metfone") e sem o "FC"; os times de
província dos anos 2000 com "Province" (Kandal Province, Siem Reap Province), como a Wikipédia os chama; os nomes em
khmer da página de 2000 da RSSSF ("Sala Vekvoeun Yothes" = Military Training School, "Nokorbal Krung Phnom Penh" =
Phnom Penh Police) ficam como estão, com a tradução da RSSSF no relatório. "Military Police" já é de um clube de
Uganda no banco: aqui fica "Military Police de Phnom Penh". Pelo mesmo motivo, "Royal Navy" (o nome de fonte do Royal
Navy de Auckland no banco; a hkg-1 usa "Royal Navy (Hong Kong)") fica "Royal Navy (Camboja)" (revisão de 30/12/2026,
CAM1-004).

Identidade (regra D-29 a: (1) mudança de cidade do mesmo clube = mesmo clube; (2) compra de vaga ou de franquia que
cria time novo, e refundação = outro clube; (3) troca só de nome ou de sociedade na mesma cidade = mesmo clube; (4) fusão
= continuação quando o clube resultante assume a história de um dos dois). Do agente, pelos artigos dos clubes na
Wikipédia em inglês (data/coleta/cam-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas da RSSSF e pela lista de
campeões da RSSSF (rsssf/cambodchamp.html, que conta os títulos juntos onde diz "includes"):
- Phnom Penh Crown = Samart United (2002) = Hello United (2004-2005) = Phnom Penh United (2006; o clube foi vendido
  inteiro a Rithy Samnang, que trocou o nome: regra 3) = Phnom Penh Empire (2007-2008; fusão com o "Empire", em que o
  Phnom Penh United fica com a história: regra 4) = Phnom Penh Crown (2009); a RSSSF conta os 8 títulos juntos. O
  Khmer Empire de 2006 fica separado (é o outro lado da fusão);
- Nagaworld = Naga Corp = Nagacorp = Naga Resort (2005); a RSSSF conta os 3 títulos juntos;
- Khemara Keila = Khemara = Khemera = Kheimara/Khemara Keyla (1997-2011, extinto; a RSSSF: "Khemera Keila are the same as
  Khemera"); o "Khemara" de 2000 é o mesmo (o artigo da temporada liga a ele);
- Royal Cambodian Armed Forces = Ministry of Defense (1982; campeão de 1985, 1986 e 1993) = Kang Yothipoi Khemara
  Phumin (2000, "= Royal Cambodian Armed Forces") = RCAF/"Army" (2005-2007) = National Defense Ministry (2008-2019) =
  Tiffy Army (2020-2025, patrocínio) = RCAF (2025/26). O artigo do clube: "Originally founded in 1982 as Ministry of
  Defence, the team changed its name to Royal Cambodian Armed Forces ... in 1993 and renamed again in 2008"; a RSSSF
  conta os 3 títulos do Ministry of Defense à parte (pelo nome). Conferido em 24/12/2026: a lista de campeões da
  Wikipédia khmer ("លីគកំពូលកម្ពុជា") liga os títulos de 1985, 1986 e 1993 ("ក្រសួងការពារជាតិ F.C.") ao artigo do
  clube ("កម្ពុជាអាមី F.C.", o Tiffy Army), e esse artigo conta o título de 1993 como dele. O Red Eagle de 2007
  ("team from National Defense Ministry", RSSSF) é outro time;
- Preah Khan Reach Svay Rieng = Preah Khan Reach (1997, Phnom Penh) = Royal Sword (2007-2010) = Svay Rieng (2013-2015);
  em maio de 2013 o clube se mudou para Svay Rieng (regra 1; a RSSSF conta os 5 títulos juntos, com o de 2013);
- Boeung Ket = Boeung Ket Rubber Field (2008, Kampong Cham) = Boeung Ket Angkor (2015); mudou para Kandal em 2018 e para
  Phnom Penh em 2019 (regra 1; a RSSSF conta os 4 títulos juntos);
- MOI Kompong Dewa = Nokorbal Cheat (2000; RSSSF: "National Police (=Nokorbal Cheat)") = National Police Commissary /
  Police Commissary (2011-2021) = Ministry of Interior FA (2024/25) = MOI Kompong Dewa (2025/26, nova direção e mudança
  para Sihanoukville; regras 1 e 3). O artigo do clube: "Historically known as the National Police, the club changed its
  name to the Ministry of Interior FA in 2024 ... renamed again in 2025, to MOI Kompong Dewa"; o "National Police
  Commissary FC" da Wikipédia redireciona para ele. O Nokorbal Krung Phnom Penh (Phnom Penh Police, 2000) é outro;
- Angkor Tiger = TriAsia Phnom Penh (2012) = Cambodian Tiger (2015, o clube vendido a Akihiro Kato; regra 3) = Angkor
  Tiger (2018); mudou para Siem Reap em 2017 (regra 1). O ogol chama de "Cambodia Tiger" na 2023/24;
- Build Bright United = Build Bright University (até 2007; RSSSF: "were renamed"); extinto em 2016;
- Post Tel = Intry Kraham Post (RSSSF: "renamed Post-Tel FC early August 2008") = Post Tel Club (2009);
- Wat Phnom = Spark FC (RSSSF: "Wat Phnom formerly known as Spark"). Wat Phnom ≠ Chhlam Samuth (confirmado em
  26/12/2026, sem mudança): a RSSSF de 2010 dá o Wat Phnom "Relegated" (9º) e o Chhlam Samuth entra em 2011; o
  globalsportsarchive tem os dois com códigos diferentes (Wat Phnom 14223 em 2009 e 2010, Chhlam Samuth 14220 em 2011);
  a Wikipédia (Say Piseth) dá o jogador no Chhlam Samuth de 2008 a 2010, emprestado ao Wat Phnom em 2010. O nome
  "Chhlam Sakmut" que o ogol e o Soccerway dão ao Wat Phnom de 2010 é erro deles (explicacoes.OGOL_CORRIGE);
- Chhma Khmao = Intry Bopear (RSSSF: "promoted side Intry Bopear were renamed Chhma Khmao");
- Asia Euro United = Asia Euro University (2013-2014; o clube da universidade; "Asia Europe University" no ogol);
- Western Phnom Penh = Western University (até 2014) = "Sparta" (ogol 2015; o artigo: "formerly known as Western Uni.
  before January 2015 and Sparta Phnom Penh");
- Électricité du Cambodge = EDC FC ("EDL FC" no ogol), extinto em 2023;
- Bati Academy = Bati Academy U-18 = "National Sports Academy" (ogol 2020): o time sub-18 da federação;
- Royal Navy (Camboja) = Kangtorp Choeung Tek (2000; RSSSF: "= Navy");
- Siem Reap Province: o "Siem Reap" de 2000 e o de 2005 (o time da província);
- Kampong Cham (2019) = Kampong Cham Province (campeão de 1988): a lista de campeões da Wikipédia liga o título de 1988
  ao Kampong Cham FC (a confirmar: os dois são o time da província; "Klœ̆b Băltoăt Khétt Kâmpóng Cham", o clube da
  província, convidado pela FFC em 2019). Sem fonte depois das pesquisas de 24/12 e 26/12/2026: o artigo do clube (sem
  fundação nem história), a Wikipédia khmer (só a lista de campeões, que cita o globalsportsarchive), o
  globalsportsarchive (campeões só de 2007 em diante), o cncc-football.com e o cambodianfootball.com no Web Archive
  (data/cache/ident-cam-1/) e a RSSSF (só "Kampong Cham Province" na lista e o "Kompong Cham" da Division A1 de 2009);
- separados: Prey Veng Province (2000, o time da província) ≠ Prey Veng (fundado em 2020, extinto em 2024); Khmer
  Empire ≠ Phnom Penh Crown; Red Eagle ≠ Royal Cambodian Armed Forces; Military Police de Phnom Penh ≠ MOI Kompong Dewa
  (a Gendarmaria; o redirecionamento da Wikipédia para o artigo do MOI não tem texto que ligue os dois).
Os campeões de 1982 a 1999 com nome de ministério ou de órgão (Ministry of Commerce, Ministry of Health, Ministry of
Transports, Department of Municipal Constructions, Civil Aviation, Body Guards Club, Royal Dolphins) não têm ligação
provada com os clubes de hoje: um cadastro cada.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, província, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Albirex Niigata Phnom Penh": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Angkor Tiger": ("Siem Reap", "Siem Reap", "CAM"),
    "Asia Euro United": ("Ta Khmau", "Kandal", "CAM"),
    "Baksey Chamkrong": ("Siem Reap", "Siem Reap", "CAM"),
    "Bati Academy": ("Bati", "Takeo", "CAM"),
    "Body Guards Club": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Boeung Ket": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Build Bright United": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Chhlam Samuth": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Chhma Khmao": ("Svay Rieng", "Svay Rieng", "CAM"),
    "Civil Aviation": ("Phnom Penh", "Phnom Penh", "CAM"),
    "CMAC United": ("Kampong Chhnang", "Kampong Chhnang", "CAM"),
    "Department of Municipal Constructions": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Électricité du Cambodge": ("Phnom Penh", "Phnom Penh", "CAM"),
    "General Logistics": ("Phnom Penh", "Phnom Penh", "CAM"),
    "ISI Dangkor Senchey": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Kampong Cham": ("Kampong Cham", "Kampong Cham", "CAM"),
    "Kampot Province": ("Kampot", "Kampot", "CAM"),
    "Kandal Province": ("Ta Khmau", "Kandal", "CAM"),
    "Keila Rith": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Khemara Keila": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Khmer Empire": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Kirivong Sok Sen Chey": ("Kirivong", "Takeo", "CAM"),
    "Koh Kong Province": ("Koh Kong", "Koh Kong", "CAM"),
    "Life Sihanoukville": ("Sihanoukville", "Preah Sihanouk", "CAM"),
    "Lion Squad": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Military Police de Phnom Penh": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Ministry of Commerce": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Ministry of Health": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Ministry of Transports": ("Phnom Penh", "Phnom Penh", "CAM"),
    "MOI Kompong Dewa": ("Sihanoukville", "Preah Sihanouk", "CAM"),
    "Moha Garuda": ("Kratié", "Kratié", "CAM"),
    "Nagaworld": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Nokorbal Krung Phnom Penh": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Phnom Penh Crown": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Phuchung Neak": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Post Tel": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Preah Khan Reach Svay Rieng": ("Svay Rieng", "Svay Rieng", "CAM"),
    "Prek Pra Keila": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Prey Veng": ("Prey Veng", "Prey Veng", "CAM"),
    "Prey Veng Province": ("Prey Veng", "Prey Veng", "CAM"),
    "Red Eagle": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Rithy Sen": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Royal Cambodian Armed Forces": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Royal Dolphins": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Royal Navy (Camboja)": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Sala Vekvoeun Yothes": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Senate Secretariat": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Siem Reap Province": ("Siem Reap", "Siem Reap", "CAM"),
    "Soltilo Angkor": ("Siem Reap", "Siem Reap", "CAM"),
    "Visakha": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Wat Phnom": ("Phnom Penh", "Phnom Penh", "CAM"),
    "Western Phnom Penh": ("Phnom Penh", "Phnom Penh", "CAM"),
}

# chave normalizada (sem acento, minúscula, sem o "FC", sem o que vem entre parênteses; ., -, /, , e ' viram espaço)
# -> clube; as que dependem da temporada ficam em _pela_temporada
REGRAS: list[tuple[str, str]] = [
    (r"^(phnom penh crown|phnom penh empire|phnom penh emp|phnom empire|phnom phen empire|phnomh? penh united|"
     r"phnom penh united|hello united|hello u|samart united|smart united)$", "Phnom Penh Crown"),
    (r"^(naga ?world|naga ?corp|naga resort)$", "Nagaworld"),
    (r"^(khemara|khemera|khemara keila|khemera keila|kheimara keila|khemara keyla|khemara kheila)$", "Khemara Keila"),
    (r"^(royal cambodian armed forces?|rcaf|army|tiffy army|army|ministry of (national )?defen[cs]e|"
     r"(national )?defen[cs]e ministry|national defen[cs]e|kang yothipoi( khemara phumin| kp)?)$",
     "Royal Cambodian Armed Forces"),
    (r"^(preah khan reach( svay rieng)?|preah khan|pkr svay rieng|svay rieng|royal sword)$", "Preah Khan Reach Svay Rieng"),
    (r"^boeung ket( rubber field| angkor)?$", "Boeung Ket"),
    (r"^(nokorbal cheat|(national )?police commissary|national police|ministry of interior( fa)?|"
     r"moi k[ao]mpong dewa)$", "MOI Kompong Dewa"),
    (r"^(triasia( phnom penh)?|cambodian? tiger|angkor tiger)$", "Angkor Tiger"),
    (r"^(build bright( united| university| u)?|bild bright united)$", "Build Bright United"),
    (r"^(intry kraham post|post tel( club)?)$", "Post Tel"),
    (r"^(spark|wat phnom)$", "Wat Phnom"),
    (r"^(chhma khmao|chmma kmao|intry bopear)$", "Chhma Khmao"),
    (r"^asia euro(pe)? (united|university)$", "Asia Euro United"),
    (r"^(western (university|phnom penh)|sparta (cambodia|phnom penh))$", "Western Phnom Penh"),
    (r"^(electricite (de|du) cambodge|edc|edl)$", "Électricité du Cambodge"),
    (r"^(bati (academy|youth)( u 18)?|national sports academy)$", "Bati Academy"),
    (r"^(kangtorp choeung tek|royal navy)$", "Royal Navy (Camboja)"),
    (r"^(siem reap|seam reap|siem reap province)$", "Siem Reap Province"),
    (r"^kampong cham( province)?$", "Kampong Cham"),
    (r"^(kirivong sok sen chey|kirivong sok)$", "Kirivong Sok Sen Chey"),
    (r"^(life sihanoukville|life fc sihanoukville|life)$", "Life Sihanoukville"),
    (r"^isi dangkor senchey$", "ISI Dangkor Senchey"),
    (r"^visakha$", "Visakha"),
    (r"^soltilo angkor$", "Soltilo Angkor"),
    (r"^(cmac( united)?)$", "CMAC United"),
    (r"^albirex niigata( pp| phnom penh)?$", "Albirex Niigata Phnom Penh"),
    (r"^senate (general )?secretariat$", "Senate Secretariat"),
    (r"^(chhlam (samuth|sakmut))$", "Chhlam Samuth"),
    (r"^(rithy|rithi) sen$", "Rithy Sen"),
    (r"^prek pra( keila)?$", "Prek Pra Keila"),
    (r"^(phuchung|phu chung|puchung) neak$", "Phuchung Neak"),
    (r"^moha garuda$", "Moha Garuda"),
    (r"^red eagle$", "Red Eagle"),
    (r"^lion (squad|fc)$|^lion$", "Lion Squad"),
    (r"^baksey cham ?krong$", "Baksey Chamkrong"),
    (r"^(general logistics?|army division of logistics)$", "General Logistics"),
    (r"^military police$", "Military Police de Phnom Penh"),
    (r"^(kandal)( province)?$", "Kandal Province"),
    (r"^(koh kong)( province)?$", "Koh Kong Province"),
    (r"^(kampot)( province)?$", "Kampot Province"),
    (r"^(keila|kelia) rith$", "Keila Rith"),
    (r"^khmer empire$", "Khmer Empire"),
    (r"^sala vekvoeun yothes$", "Sala Vekvoeun Yothes"),
    (r"^nokorbal krung phnom penh$", "Nokorbal Krung Phnom Penh"),
    # os campeões de 1982 a 1999 (só a lista de campeões)
    (r"^ministry of commerce$", "Ministry of Commerce"),
    (r"^ministry of health$", "Ministry of Health"),
    (r"^ministry of transports?$", "Ministry of Transports"),
    (r"^(dept|department) of municipal constructions$", "Department of Municipal Constructions"),
    (r"^civil aviation$", "Civil Aviation"),
    (r"^body guards club$", "Body Guards Club"),
    (r"^royal dolphins$", "Royal Dolphins"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)\s*", " ", s)   # "Chhma Khmao (Svay Rieng)", "Albirex Niigata (PP)"
    s = re.sub(r"[.\-/,']", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+(fc|f c)$", "", s)
    s = re.sub(r"^(fc|f c)\s+", "", s)
    return s


def _pela_temporada(k: str, tp: str | None) -> str | None:
    tp = tp or ""
    if k in ("prey veng", "prey veng province"):   # o time da província em 2000; o Prey Veng FC (2020) de 2021 em diante
        return "Prey Veng Province" if tp < "2020" else "Prey Veng"
    return None


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    c = _pela_temporada(k, tp)
    if c:
        return c
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None
