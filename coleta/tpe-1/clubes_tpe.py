"""Identidade dos clubes da liga de Taipé Chinesa (Taiwan): cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de
campeões) aponta para um clube.

Nome de exibição: o nome do clube sem o patrocinador (Tatung, Taipower, Hang Yuan, AC Taipei, Tainan City, Taichung
Rock), na grafia da Wikipédia em inglês. Nenhum nome existe em outro país nem no banco (consulta de 23/12/2026; o
Jing-feng, de 24/12/2026). Os
nomes de patrocinador e de época ficam nos nomes_fonte do clubes.csv.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/tpe-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas da
RSSSF (as páginas de cada temporada e a lista de campeões, taiwanchamp.html) e pela passagem dos clubes de uma temporada
para a outra (quem fica, quem sobe):
- Tatung = Ta Tung = Taipei City Tatung = Taiwan Shihu / Leopard Cat (2022 a 2024/25; o artigo: "changed their name from
  Tatung FC to Leopard Cat ... In 2025, they changed their name back to Tatung FC"); de Taipei.
- Taipower = Taiwan Power Company = Tai Power = Kaohsiung County Taipower; de Fongshan (Kaohsiung).
- Flying Camel = Fei To (a RSSSF de 1994: "Fei To [aka Flying Camel]"; o artigo: 飛駝, da logística do Exército).
- Taipei City Bank = Taipei Bank = City Bank (2000/01; dissolvido em 1999/2000, o artigo).
- National Sports Training Center = Lu Kuang / Lukuang = Army (o time do Exército; 1983 a 1999 e 2005) = Fubon Financial
  em 2006 = Chateau Kenting em 2007 = NSTC (2008 a 2018). O artigo do NSTC: "Formerly known as the Lukuang football team
  or Taiwan Army football team"; "Naming Scheme: 2006: Fubon Financial Holding; 2007: Chateau Beach Resort Kenting;
  2008: National Sports Training Center"; o artigo da Enterprise Football League e o da temporada de 2006 dão o mesmo
  ("NSTC (as Fubon Financial)"); a RSSSF de 2008: "NSTC ... formerly known as Chateau Kenting, previously Taiwan Army,
  Lukuang". A RSSSF conta "Lu Kuang (Army)", "National Sports Training Center" e "Chateau Kenting" à parte no top-4.
- a seleção sub-23 (olímpica) de Taipé Chinesa jogou a Enterprise como China Steel (2006) e Fubon Financial (2007 e
  2008) (o artigo da seleção: "enters the Enterprise Football League with a different name every year: China Steel
  (2006), Fubon Financial (2007-2008)"; o da temporada de 2008: "Fubon Financial: Chinese Taipei National Under-23
  football team"). Decisão do Guilherme de 23/12/2026: ficam como clubes com o nome da época, com a nota (sem ligar à
  seleção): "China Steel" (2006) e "Fubon Financial" (2007 e 2008). O Fubon Financial de 2006 é o NSTC (acima).
- National Taiwan University of Sport (Taichung) = Taiwan Provincial College of Physical Education (1983) = Taiwan
  Athletic College (1985) = Taiwan PEC / Taiwan PE College / Taiwan College of P.E. (até 2005) = Molten Tso I (2008,
  "team of National Taiwan College of Physical Education", RSSSF) = Chia Cheng Hsin (Intercity de 2008, "new name for
  Molten Tso I") = Kaohsiung Yaoti (2009, "new name for Chia Cheng Hsin"; o campeão de 2009) = Hasus TSU (2010,
  "Kaohsiung Yaoti were renamed Hasus TSU") = TSU / Taiwan Sports University (2012 a 2018) = Taichung City (2013) =
  Taiwan University / Land Home NTUS (2019 a 2021). É o time da universidade (o mesmo nome mudou com a instituição:
  college provincial, NTCPE, NTUPES em 2008, NTUS em 2013). O Taichung City de 2013 é ela: o artigo do clube dá a
  campanha de 2013 como "Taichung City Dragon" (10-1-3, 44-14, os números da RSSSF), a TSU não aparece em 2013, e os seis
  primeiros de 2013 são os seis que ficam em 2014 (com a Taiwan Sports University no lugar do Taichung City). A RSSSF
  conta a "Taiwan College of Physical Education" à parte da "TSU [formerly Hasus, Kaohsiung Yaoti]" no top-4. Em 2024 o
  time passou a vaga da 2ª divisão ao Taichung Rock (outro clube).
- Tainan City = Taipei PEC (Taipei Physical Education College; 1983, "Taipei Athletic College" em 1985) = Hun Sing
  (2008, "team of Taipei Physical Education College") = Tainan County (2009, "Hun Sing were renamed Tainan County") =
  Taipei PEC asics (2010, "Tainan County were renamed Taipei PEC asics") = Taipei PEC Hung H (2011) = Tainan City (2012
  em diante) = Taiwan Steel (2019 em diante; "Tainan City TSG"; a RSSSF: "Taiwan Steel [aka TSG Tainan City; formerly
  Tainan City]"). Um clube só, com o nome de exibição Tainan City (decisão do Guilherme de 24/12/2026): a Wikipédia em
  chinês liga o "台南市" de 2012 ao 臺北市立體育學院 (o Taipei PEC) e o de 2013 ao 臺北市立大學 (a universidade que
  absorveu o PEC em 2013), com o mesmo técnico (Lo Chih-tsung, 羅智聰, o campeão de 2020 e 2021); o artigo zh do
  Taiwan Steel (臺南市台灣鋼鐵足球隊) dá o time de 2017 com base no do 臺北市立大學 e o patrocínio do 鴻鑫, o mesmo do
  "Hun Sing"/"南縣鴻鑫" de 2008 e do "北體鴻鑫" de 2011; o artigo en: "most of the players came from Tianmu Campus,
  University of Taipei", e o Taiwan Steel "acquired the club" em 2019 (a compra do clube, não da vaga); o ogol usa o
  mesmo código (89126) para o Tainan County de 2009 e o Tainan City de 2012 a 2026. Fica contra: o artigo en diz que o
  clube "was established" para a liga de 2017; a RSSSF conta o "Taipei PEC (Tainan County)" à parte no top-4. A cidade
  de cada época vai na observação da classificação (explicacoes.CIDADE_EPOCA, D-29 a 1): Taipei (1983 a 2007, e 2010 e
  2011, como Taipei PEC asics / Hung H, o "北體"), o condado de Tainan (2008 e 2009) e Tainan de 2012 em diante (o
  condado se juntou à cidade em dezembro de 2010).
- Jing-feng (1989, 1991 a 1993) é outro clube, separado do Ming Chuan University (decisão do Guilherme de 24/12/2026):
  a RSSSF tem dúvida ("apparently later called Ming Chuan", "renamed Ming Chuan?"), e a Wikipédia em chinês
  (銘傳大學足球隊) diz "男子隊成立於1992年": o time masculino do Ming Chuan não existia em 1989, quando o Jing-feng já
  jogava a 1ª divisão. Nenhuma fonte liga os dois; o nome chinês do Jing-feng não aparece. O Ming Chuan começa em 1994.
- Ming Chuan University = Bros (Enterprise de 2008: "team of Ming Chuan University", RSSSF; "Bros: Ming Chuan University
  football team", Wikipédia) = Taipei Bros / Taipei County Hanchuang (2009; "Taipei Bros were renamed Taipei County
  Hanchuang"; decisão do Guilherme de 24/12/2026): a Wikipédia em chinês liga o "悍創 Bros" de 2008 (sede em Guishan,
  Taoyuan, o campus do Ming Chuan) e o "北縣悍創" de 2009 ao 銘傳大學足球隊, e a Wikipédia en redireciona "Taipei County
  Hanchuang FC" para o artigo do Ming Chuan. Fica contra: a RSSSF de 2010 diz que o Ming Chuan foi "readmitted to the
  league after last entering in 2008", e o ogol dá códigos diferentes ao Taipei Bros de 2009 (32968) e ao Ming Chuan de
  2011 em diante (67953).
- Taipei County (2010): o time do condado, outro clube (a Wikipédia em chinês de 2010 dá o "台北縣" com outro técnico,
  蔡文漳; o do Ming Chuan é 高庸), que joga em 2010 ao lado do Ming Chuan.
- Hang Yuan = Air Source Development (2013) = Air Source Utilities (2014, 2015/16) = Fujen University (2016/17) = Hang
  Yuen FC (2018 em diante): o artigo, "The club was previously known as Air Source Development ... For the newly revamped
  2017 Taiwan Football Premier League, Air Source Development changed their name to Hang Yuan F.C. and enlisted the help
  of Fu Jen Catholic University" (航源 é Air Source); a RSSSF: "Hang Yuen FC [formerly Fujen University]". Confirmado em
  24/12/2026: a Wikipédia em chinês (航源足球隊) diz que desde 2017 o 航源 forma o "航源FC" junto com o time da
  universidade Fu Jen (o mesmo clube, com outro elenco), e o ogol usa o mesmo código (84158) para o Air Source de 2013 e
  2014 e o Hang Yuen de 2018 em diante. A nota da RSSSF de 2017 ("Air Source Utilities ceded (or returned) their place
  to Fujen Catholic University") fica contra, mas a própria RSSSF diz depois "Fujen University were renamed Hang Yuen FC".
- Taipei Red Lions = FC Taicheng (2018) = Taipei Red Lion (2019, 2020); Taipei Elite = Taipei Flight Skywalkers (2021) =
  Taipei Tianlong / Taipei Dragons (2023): outro clube ("formed in 2021 after the Zhanyi Group took over the license of
  Red Lions ... relaunch the club as a new entity"; a transferência da vaga, D-29 a). A RSSSF diz "Taipei Red Lion were
  renamed Taipei Flight Skywalkers".
- AC Taipei = Andy Chen Academy (a 2ª divisão, 2020 e 2021); Taichung Rock = Taichung Panshi (磐石, 2025/26); I-Shou
  University = E-United Group (2008, "based on team of I-Shou University"); Thunderbird = Lei Niao (雷鳥); Ilan Youth =
  I-Lain Youth (2000/01; a escola de Yilan); Taichung City (2015/16, que subiu pelo classificatório de 2015; não entrou em
  2016/17) é outro clube, separado da universidade.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, região, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "AC Taipei": ("Taipei", "Taipei", "TPE"),
    "CPC Corporation": ("", "", "TPE"),
    "Chiayi County": ("Chiayi", "Chiayi", "TPE"),
    "China Steel": ("", "", "TPE"),
    "Ching Wen": ("", "", "TPE"),
    "Chun Li": ("", "", "TPE"),
    "Flying Camel": ("Taipei", "Taipei", "TPE"),
    "Fubon Financial": ("", "", "TPE"),
    "Haisan": ("", "", "TPE"),
    "Hang Yuan": ("New Taipei", "New Taipei", "TPE"),
    "Hualien County": ("Hualien", "Hualien", "TPE"),
    "I-Shou University": ("Kaohsiung", "Kaohsiung", "TPE"),
    "Ilan Youth": ("Yilan", "Yilan", "TPE"),
    "Jing-feng": ("", "", "TPE"),
    "Kaohsiung City": ("Kaohsiung", "Kaohsiung", "TPE"),
    "Kun Shan": ("", "", "TPE"),
    "Maritime College": ("", "", "TPE"),
    "Ming Chuan University": ("Taoyuan", "Taoyuan", "TPE"),
    "National Sports Training Center": ("Tainan", "Tainan", "TPE"),
    "National Taiwan University of Sport": ("Taichung", "Taichung", "TPE"),
    "Royal Blues": ("Taipei", "Taipei", "TPE"),
    "San Chung": ("New Taipei", "New Taipei", "TPE"),
    "Taichung City": ("Taichung", "Taichung", "TPE"),
    "Taichung Futuro": ("Taichung", "Taichung", "TPE"),
    "Taichung Rock": ("Taichung", "Taichung", "TPE"),
    "Tainan City": ("Tainan", "Tainan", "TPE"),
    "Taipei City Bank": ("Taipei", "Taipei", "TPE"),
    "Taipei City Dragons": ("", "", "TPE"),
    "Taipei County": ("New Taipei", "New Taipei", "TPE"),
    "Taipei Elite": ("Taipei", "Taipei", "TPE"),
    "Taipei Red Lions": ("Taipei", "Taipei", "TPE"),
    "Taipei Vikings": ("Taipei", "Taipei", "TPE"),
    "Taipower": ("Kaohsiung", "Kaohsiung", "TPE"),
    "Tatung": ("Taipei", "Taipei", "TPE"),
    "Thunderbird": ("Kaohsiung", "Kaohsiung", "TPE"),
    "Wei Dan": ("", "", "TPE"),
    "Yilan County": ("Yilan", "Yilan", "TPE"),
}

# chave normalizada (sem acento, minúscula, sem pontuação, sem o "fc"/"football club" do fim)
REGRAS: list[tuple[str, str]] = [
    (r"^(taipower|tai power|taiwan power( company)?|(kaohsiung )?(county |cty )?taipower)$", "Taipower"),
    (r"^(ta ?tung|tatun|taipei (city )?(ta ?tung)|taiwan shihu|(taiwan )?leopard cat|tatung taiwan leopard cat)$", "Tatung"),
    (r"^(flying camel|fei to)$", "Flying Camel"),
    (r"^(taipei (city )?bank|city bank)$", "Taipei City Bank"),
    (r"^(lu ?kuang|army|lu kuang army|chateau( kenting)?|kenting chateau|nstc( football team)?|"
     r"(taiwan )?national sports training center( football team)?)$", "National Sports Training Center"),
    (r"^china steel$", "China Steel"),
    (r"^(lei niao( soccer club)?|thunder ?bird( soccer club)?)$", "Thunderbird"),
    (r"^(taipei (physical education|athletic) college|taipei pec( asics| hung h)?|taipei p ?e college|hun sing)$",
     "Tainan City"),
    (r"^taipei college$", "Tainan City"),   # o ogol de 2011 (o Taipei PEC)
    (r"^(taiwan (provincial )?(college of physical education|athletic college|pec|pe college|p ?e college|college of p ?e)|"
     r"national taiwan college of physical education|ntcpe|molten tso i|chia cheng hsin|kaohsiung (city )?(yaoti|yoedy)|"
     r"hasus( tsu)?|tsu|yoedy|taiwan sports univ(ersity)?|taiwan university|ntupes|land home ntus|ntus( opotech)?|"
     r"national taiwan university of (sport|physical education and sport))$", "National Taiwan University of Sport"),
    (r"^ching wen$", "Ching Wen"),
    (r"^kun shan$", "Kun Shan"),
    (r"^maritime college$", "Maritime College"),
    (r"^chun li$", "Chun Li"),
    (r"^haisan$", "Haisan"),
    (r"^wei dan$", "Wei Dan"),
    (r"^jing ?feng$", "Jing-feng"),
    (r"^(ming ?chuan( u| univ(ersity)?)?|mcu)$", "Ming Chuan University"),
    (r"^(ilan|i lain) youth$", "Ilan Youth"),
    (r"^san chung$", "San Chung"),
    (r"^(e united( group)?|i shou( univ(ersity)?)?)$", "I-Shou University"),
    (r"^kaohsiung (city|ct)$", "Kaohsiung City"),
    (r"^taipei (county )?hanchuang$", "Ming Chuan University"),   # 2009
    (r"^yilan county$", "Yilan County"),
    (r"^hualien( county)?$|^hwa lian tsao tien$", "Hualien County"),
    (r"^(tainan city( tsg)?|taiwan steel)$", "Tainan City"),
    (r"^(air source (development|utilities)|fujen university|hang yu[ae]n|new taipei hang yuan)$", "Hang Yuan"),
    (r"^(tc dragons|taipei city dragons)$", "Taipei City Dragons"),
    (r"^chiayi county$", "Chiayi County"),
    (r"^royal blues$", "Royal Blues"),
    (r"^(f ?c )?taicheng( lions)?$|^(taipei )?red lions?$", "Taipei Red Lions"),
    (r"^(taichung )?futuro$|^taichung futuro$", "Taichung Futuro"),
    (r"^((taiwan )?cpc( corporation)?|china petroleum corp)$", "CPC Corporation"),
    (r"^(taipei |zhanyi )?(fl|flight) skywalkers$|^zhanyi skywalkers$|^taipei (tianlong|dragons|elite( sc)?)$", "Taipei Elite"),
    (r"^(sunny bank )?ac taipei$|^andy chen academy$|^athletic club taipei$", "AC Taipei"),   # o transfermarkt
    (r"^(taipei|fc) vikings$", "Taipei Vikings"),
    (r"^taichung (panshi|rock)$", "Taichung Rock"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"['´`’]", "", s)
    s = re.sub(r"\([^)]*\)|\[[^\]]*\]", " ", s)   # "Lu Kuang (Army)", "Taipei PEC (Tainan County)": a nota
    s = re.sub(r"[\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\b(f ?c|football club|soccer club fc)$", "", s).strip()
    return re.sub(r"\s+", " ", s)


def _pela_temporada(k: str, tp: str | None) -> str | None:
    """As grafias que dependem da temporada."""
    if k in ("fubon", "fubon financial"):   # 2006: o NSTC; 2007 e 2008: a seleção sub-23
        return "National Sports Training Center" if tp == "2006" else "Fubon Financial"
    if k == "tainan county":   # 2009: o Taipei PEC (o Hun Sing com o nome do condado), hoje o Tainan City
        return "Tainan City" if tp == "2009" else None
    if k in ("taichung city", "taichung city dragon", "taichung"):   # 2013 e 2014: a universidade; 2015/16: outro clube
        return "Taichung City" if tp == "2015/16" else "National Taiwan University of Sport" if tp in ("2013", "2014") else None
    if k == "taipei county":   # 2009: o Taipei County Hanchuang (o Ming Chuan); 2010: o time do condado
        return "Ming Chuan University" if tp == "2009" else "Taipei County" if tp == "2010" else None
    if k in ("bros", "taipei bros"):   # 2008: o time do Ming Chuan; 2009: o Taipei County Hanchuang (o mesmo)
        return "Ming Chuan University" if tp in ("2008", "2009") else None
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


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    tp = sys.argv[1]
    for n in sys.argv[2:]:
        print(n, "->", chave(n), "->", clube(n, tp))
