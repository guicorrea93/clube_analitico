"""Identidade dos clubes da liga de Mianmar: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube sem o patrocinador e sem o "FC", na grafia da RSSSF ou do artigo da Wikipédia em inglês
(Yadanarbon, Shan United, Yangon United, Hantharwady United...). Na Premier League de Rangum (1995/96 a 2008/09) quase
todos os clubes são de ministérios e órgãos do governo, com o nome do ministério por extenso ("Ministry of Energy"; a
RSSSF usa também o nome curto e a sigla: "Energy", "MOE", "Yaynan (= Energy)"). Com "(Mianmar)" quando o nome já é de um
clube de outro país no banco ou nos pacotes: Ministry of Commerce (Mianmar) (há um no Camboja), Ministry of Transport
(Mianmar) ("Transport" é da Irlanda) e Royal FC (Mianmar) (Burkina Faso). O exército é "Tatmadaw" (a RSSSF: "Tatmadaw (=
Army)"; "Army" já é de Gana).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pela lista
de datas de fundação da RSSSF (rsssf/myanfound.html, de 12/10/2023: "2003 Shan United FC (Taunggyi) [founded as Kanbazwa
FC (Taunggyi)]"), pelas notas das páginas da RSSSF ("Okkthar United were renamed Hantharwady United"), pelos artigos dos
clubes na Wikipédia em inglês (data/coleta/mya-1/wikipedia/clubes/, consulta de 23/12/2026) e pelas tabelas casadas
pelos números (RSSSF x jogos x Wikipédia):
- troca de nome, o mesmo clube:
  - Shan United = Kanbawza (KBZ): fundado em 2003 como Kanbawza, em Yangon, e levado para Taunggyi na criação da MNL
    (2009), com o mesmo dono; renomeado em 2015. A RSSSF e a Wikipédia contam os 7 títulos juntos ("formerly known as
    Kanbawza"); a mudança de cidade foi do próprio clube, sem venda de vaga;
  - Yangon United = Air Bagan: o clube foi fundado em 18/07/2007 como Air Bagan (a empresa aérea do mesmo dono) e
    renomeado em 2009 (RSSSF myanfound; Wikipédia: "founded 2007 as Air Bagan, 2009 as Yangon United"); o Air Bagan jogou
    a Premier League de 2008/09;
  - Finance and Revenue = Ministry of Finance and Revenue = Customs ("Custom", "F&R"): a lista de campeões da RSSSF diz
    "[aka Customs]", e a tabela de 2003/04 chama de "Custom" o clube que os jogos chamam de "Finance & Revenue" (hoje
    Mountain Lion, pela RSSSF myanfound: "founded as Ministry of Finance and Revenue", 1924);
  - Ayeyawady United = Delta United ("Delta Utdta United" na tabela de 2010 da RSSSF, nome estropiado, como ela avisa);
  - Hantharwady United = Okkthar United ("Okkthar Utdthar United" em 2010; RSSSF 2012: "Okkthar United were renamed
    Hantharwady United");
  - Rakhine United = Rakhapura United (RSSSF 2013: "Rakhapura United were renamed Rakhine United");
  - Magwe = Magway (renomeado em 2012); Zwekapin United = Zwegabin United (grafia);
  - Chinland = GFA (Gospel for Asia): a RSSSF de 2018 diz "GFA remained at top level (under new name Chinland FC)" e a
    de 2022 e 2023 volta a dizer "GFA"; um artigo só na Wikipédia;
  - Sagaing United = Mahar United (RSSSF 2017: "Promoted: ... Sagaing United (as Mahar United)"; um artigo só);
  - Dagon Star United = Dagon (um artigo só na Wikipédia; "Dagon FC (Yangon)" de 2009 na RSSSF myanfound);
  - City Yangon = Horizon (RSSSF myanfound: "City Yangon FC [founded as Horizon FC (Yangon)]");
  - Yangon City Development Committee = YCDC = "Municipal" (2002/03 e 2003/04: a tabela tem "Municipal" e os jogos,
    "YCDC" e "Development Committee", sem repetir adversário) = "YC Development Committee";
  - Ministry of Communications, Posts and Telegraphs = "MAPT" (2004/05 e 2005/06; a RSSSF pergunta "Municipal?", mas o
    YCDC está na mesma tabela) = "Post(s) and Telegraph(s)" (2008/09) = "Ministry of Communications, Post and Telephone"
    (participantes de 2006/07);
  - Myanmar Railways = Ministry of Railways (1999/00) = Ministry of Rail Transportation (MRT) = Myanmar Railway;
  - Ruby Dragon = Padamya Naga ("Padamyar Nagar", o nome em birmanês; RSSSF: "Ruby Dragon are also known as Padamyar
    Nagar");
  - Ministry of Agriculture and Irrigation = Agriculture = "A&I" (RSSSF: "[Agriculture?]"; o nome por extenso de 1999/00
    e de 2008/09, "Agricultures Irrigation");
  - Ministry of Commerce = "Commerce and Trade" = "Trade" = "Commerce-A" = "Comn";
  - Ministry of Electric Power = "Electricity" = "Electric Power"; Ministry of Mines = "Mine" = "Mines Ministry";
  - Tatmadaw = Army = "Army (A)" (o "Army (B)" da 2ª divisão é o segundo time).
- clubes à parte:
  - Myawady (2009, Naypyidaw, do Ministério da Defesa) não é o Tatmadaw da Premier League nem o Mawyawadi (2012, Lashio,
    a MNL de 2012): nenhuma fonte liga os três, e as datas de fundação são diferentes. Myawady x Mawyawadi confirmado
    em 24/12/2026: os nomes em birmanês são outros (မြဝတီ x မောရဝတီ, nos artigos da Wikipédia), e a RSSSF myanfound
    lista os dois à parte ("2009 Myawady FC (Naypyitaw)", "2012 Mawyawadi FC (Lashio)"). Myawady x Tatmadaw: sem fonte;
    uma versão antiga do artigo da Wikipédia (até 25/08/2025, tirada por falta de fonte) dizia "They started as Ministry
    of Defence Football Club ... In 2009, the club had changed its name to Myawady F.C." (o Ministry of Defence é outro
    clube no pacote, não o Tatmadaw);
  - Banner: a RSSSF diz em 2006 "Banner were renamed or merged into MRT"; o Myanmar Railways (MRT) já estava na mesma
    tabela de 2005/06, então ficam dois clubes (a fusão não continua o Banner; sem fonte em 24/12/2026: só a nota da
    RSSSF de 2006/07);
  - Yarmanya United (fundado em 2024, no Yamanya Stadium de Mawlamyine) não é o Southern Myanmar (2009), que jogava no
    mesmo estádio: outro dono e outra fundação;
  - Royal FC (1999/00) e Royal Eleven (2007/08): nenhuma fonte liga os dois.
- o "Infantry" dos jogos de 2002/03 não está na tabela final (14 clubes, sem ele): os dois jogos dele ficam fora
  (fontes.FORA_DA_TABELA).

País: todos MYA.
"""
from __future__ import annotations

import re
import unicodedata

YGN = ("Yangon", "Yangon", "MYA")
CLUBES: dict[str, tuple[str, str, str]] = {
    # Premier League de Rangum (1995/96 a 2008/09): os clubes dos ministérios, todos em Yangon
    "Finance and Revenue": YGN, "Ministry of Commerce (Mianmar)": YGN, "Ministry of Energy": YGN,
    "Ministry of Home Affairs": YGN, "Ministry of Defence": YGN, "Ministry of Forestry": YGN,
    "Ministry of Construction": YGN, "Ministry of Agriculture and Irrigation": YGN,
    "Yangon City Development Committee": YGN, "Myanmar Railways": YGN, "Tatmadaw": YGN, "Royal FC (Mianmar)": YGN,
    "Banner": YGN, "Ministry of Transport (Mianmar)": YGN, "Ministry of Electric Power": YGN, "Ruby Dragon": YGN,
    "Malikha": YGN, "Ministry of Mines": YGN, "Ministry of Communications, Posts and Telegraphs": YGN, "Soon Ye": YGN,
    "Royal Eleven": YGN,
    # MNL (2009/10 em diante)
    "Shan United": ("Taunggyi", "Shan", "MYA"), "Yangon United": YGN, "Yadanarbon": ("Mandalay", "Mandalay", "MYA"),
    "Ayeyawady United": ("Pathein", "Ayeyarwady", "MYA"), "Hantharwady United": YGN,
    "Zeyar Shwe Myay": ("Monywa", "Sagaing", "MYA"), "Magwe": ("Magway", "Magway", "MYA"),
    "Southern Myanmar": ("Mawlamyine", "Mon", "MYA"), "Manaw Myay": ("Myitkyina", "Kachin", "MYA"),
    "Nay Pyi Taw": ("Naypyidaw", "Naypyidaw", "MYA"), "Zwekapin United": ("Hpa-An", "Kayin", "MYA"),
    "Rakhine United": ("Sittwe", "Rakhine", "MYA"), "Mawyawadi": ("Lashio", "Shan", "MYA"), "Chin United": YGN,
    "Chinland": ("Hakha", "Chin", "MYA"), "City Yangon": YGN, "Myawady": ("Naypyidaw", "Naypyidaw", "MYA"),
    "Sagaing United": ("Monywa", "Sagaing", "MYA"), "Dagon Star United": YGN, "ISPE": ("Mandalay", "Mandalay", "MYA"),
    "Kachin United": ("Myitkyina", "Kachin", "MYA"), "Dagon Port": YGN, "Thitsar Arman": YGN,
    "Yarmanya United": ("Mawlamyine", "Mon", "MYA"),
}

# (regex na chave, clube, primeira e última temporada em que a regra vale)
REGRAS: list[tuple[str, str, str, str]] = [
    (r"^((ministry of )?finance (and )?revenue( ministry)?|f and r|customs?|custom department)$", "Finance and Revenue", "", ""),
    (r"^((ministry of )?commerce( and trade| a)?|(ministry of )?trade|comn|comm)$", "Ministry of Commerce (Mianmar)", "", ""),
    (r"^((ministry of )?energy( ministry)?|moe|yaynan( energy)?)$", "Ministry of Energy", "", ""),
    (r"^((ministry of )?home( affairs?)?( a)?)$", "Ministry of Home Affairs", "", ""),
    (r"^((ministry of )?defen[cs]e( service)?)$", "Ministry of Defence", "", ""),
    (r"^((ministry of )?forest(ry)?)$", "Ministry of Forestry", "", ""),
    (r"^((ministry of )?construction|cons)$", "Ministry of Construction", "", ""),
    (r"^((ministry of )?agricultures?( and)? (irrigation|i)|agriculture|a and i)$", "Ministry of Agriculture and Irrigation", "", ""),
    (r"^(yangon city development( committee)?|ycdc|yc development committee|development committee)$",
     "Yangon City Development Committee", "", ""),
    (r"^municipal$", "Yangon City Development Committee", "2002/03", "2003/04"),
    (r"^((ministry of )?rail(ways?| transportation)|mrt|myanmar railways?)$", "Myanmar Railways", "", ""),
    (r"^(army|army ?a|tatmadaw( army)?)$", "Tatmadaw", "", ""),
    (r"^royal fc$", "Royal FC (Mianmar)", "", ""),
    (r"^royal eleven$", "Royal Eleven", "", ""),
    (r"^banner( team)?$", "Banner", "", ""),
    (r"^((ministry of )?transport( a)?)$", "Ministry of Transport (Mianmar)", "", ""),
    (r"^((ministry of )?electric(ity| power))$", "Ministry of Electric Power", "", ""),
    (r"^(ruby dragon|padamya?r? naga?r?( ruby dragon)?)$", "Ruby Dragon", "", ""),
    (r"^malikha$", "Malikha", "", ""),
    (r"^((ministry of )?mines?( ministry)?)$", "Ministry of Mines", "", ""),
    (r"^(mapt( municipal)?|posts? and teleg(raph|ram)s?|ministry of communications posts? and tele(graphs?|phone))$",
     "Ministry of Communications, Posts and Telegraphs", "", ""),
    (r"^soon ye$", "Soon Ye", "", ""),
    # MNL
    (r"^(kanbawza|kbz|shan united)( fc)?$", "Shan United", "", ""),
    (r"^(air bagan|yangon united)( fc)?$", "Yangon United", "", ""),
    (r"^yadana?r?bon( fc| united)?$", "Yadanarbon", "", ""),
    (r"^(delta (united|utdta united)|ay[ae]+y?[ae]?r?w[ae]*w?[ae]*d[ae]*y united|ayeyawady united)( fc)?$", "Ayeyawady United", "", ""),
    (r"^(okkt?ha?r? (united|utdthar united)|h[a-z]*w[a-z]*d[a-z]* (united|untied))( fc)?$", "Hantharwady United", "", ""),
    (r"^(ze?a?ya?r? ?shwe ?mya?y|zeyashwemye)( fc)?$", "Zeyar Shwe Myay", "", ""),
    (r"^magw(e|ay)( fc)?$", "Magwe", "", ""),
    (r"^southern myanmar( united)?( fc)?$", "Southern Myanmar", "", ""),
    (r"^(manaw ?mya?y|manawmye)( fc)?$", "Manaw Myay", "", ""),
    (r"^(nay ?pyi ?[td]aw|naypyidaw)( fc)?$", "Nay Pyi Taw", "", ""),
    (r"^zwe(ka|ga|a?ga)[bp]in united( fc)?$", "Zwekapin United", "", ""),
    (r"^(rakhapura|ra(kh|k|h)i?n(i?e)?)( united| untied)?( fc)?$", "Rakhine United", "", ""),
    (r"^mawyawadi( fc)?$", "Mawyawadi", "", ""),
    (r"^chin united( fc)?$", "Chin United", "", ""),
    (r"^(gfa|gfas|g f a|chinland|gospel for asia)( fc)?$", "Chinland", "", ""),
    (r"^(horizon|city yangon)( fc)?$", "City Yangon", "", ""),
    (r"^myawady( fc)?$", "Myawady", "", ""),
    (r"^(sagaing|saging|mahar) united( fc)?$", "Sagaing United", "", ""),
    (r"^dagon( stars?( united)?)?( fc)?$", "Dagon Star United", "", ""),
    (r"^(ispe|i s p e)( fc)?$", "ISPE", "", ""),
    (r"^kachin united( fc)?$", "Kachin United", "", ""),
    (r"^dagon port( fc)?$", "Dagon Port", "", ""),
    (r"^thi[tr]sar arman( fc)?$", "Thitsar Arman", "", ""),
    (r"^ya?r?manya united( fc)?$", "Yarmanya United", "", ""),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = s.replace("&nbsp;", " ").replace("&", " and ")
    s = re.sub(r"\(\s*=\s*", "(", s)   # "Padamya Naga (= Ruby Dragon)", "Yaynan (= Energy)"
    s = re.sub(r"[\"'`.?]", "", s)
    s = re.sub(r"[-/,()]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\s+f ?c$", " fc", s)   # "F.C." e "FC"
    s = re.sub(r" utd$", " united", s)   # "Yarmanya Utd" (ogol)
    return s


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    for rx, c, de, ate in REGRAS:
        if de and (tp is None or not de <= tp <= ate):
            continue
        if re.search(rx, k):
            return c
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    tp = sys.argv[1] if sys.argv[1:] and re.fullmatch(r"\d{4}(/\d{2})?", sys.argv[1]) else None
    for n in sys.argv[2 if tp else 1:]:
        print(n, "->", chave(n), "->", clube(n, tp))
