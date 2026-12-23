"""Identidade dos clubes da liga da Mongólia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome atual do clube, sem patrocinador e sem "FC" (Erchim, Khangarid, Khoromkhon, SP Falcons,
Central Stallions, Brera Ilch, Anduud City...), na grafia do artigo da Wikipédia em inglês ou, sem artigo, na da RSSSF.
O "FC" fica no FC Ulaanbaatar, que é o nome do clube e o separa do Ulaanbaatar City e do time da universidade. Nenhum
nome se repete no banco nem nos outros pacotes (conferido em 23/12/2026); o Hunters fica sem a cidade porque nenhum outro
clube do banco tem esse nome.

As grafias mudam muito: a RSSSF translitera o mongol de vários jeitos (Mazaalai, Mazaalainuud, Mazaalaynuud;
Ordiin-Od, Odriin-Od, Udriin Od; Soëmbyn e Soyombiin Barsuud; Khoromkon) e o patrocinador entra e sai do nome (Khaan
Khuns-Erchim, Bulgan SP Falcons, Bishrelt Khoromkhon, Bayanzurkh Sporting Ilch). A chave tira os acentos, as aspas, o
"FC" do fim e os hífens.

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelas
notas da RSSSF (lista de campeões mongchamp.html e as páginas das temporadas) e pelos artigos dos clubes na Wikipédia em
inglês (data/coleta/mng-1/wikipedia/clubes/, consulta de 23/12/2026), conferidas casando a tabela da RSSSF com os jogos
e com a tabela da Wikipédia pelos números:
- Erchim = Khaan Khuns-Erchim = Erchim FC: em 2020 o Erchim se fundiu com o Khaan Khuns Titem e o clube novo ficou com a
  história do Erchim (a RSSSF conta 13 títulos do "Khaan Khuns-Erchim FC (Ulaanbaatar) [includes Erchim]"; o artigo do
  Khaan Khuns Titem: "merged with Erchim FC for the 2020 season"; a RSSSF de 2024/25: "Khaan Khuns-Erchim FC were renamed
  Erchim FC"). O Khaan Khuns Titem (2008, ex-Black Morgan, na liga em 2019) é outro clube.
- Ulaanbaataryn Unaganuud = Ulaanbaatar University = Ulaanbaatar DS (UBDES, "Ulaanbaatar Deed Surguul'") = Ulaanbaatar IS
  = "UB College" (2007) = "Ulaanbaatar" (2006, "team from Ulaanbaatar University"): o time da universidade, com nomes
  diferentes (a RSSSF de 2009: "Ulaanbaatar DS (aka UBDES) = Ulaanbaatar University"; a lista: "Ulaanbaatar University
  [aka Ulaanbatar DS]"; o artigo "FC UBU": "Ulaanbaataryn Unaganuud ... also known as UBU FC ... the university team",
  campeão de 2009). Não é o FC Ulaanbaatar (fundado em 2010) nem o Ulaanbaatar City.
- Ulaanbaatar City (2016) comprou a vaga do Khangarid City (hoje Khaan Khuns Titem; o artigo: "purchasing the Mongolian
  Premier League license of Khangarid City FC"): clube novo; o Khangarid City não jogou a 1ª divisão.
- SP Falcons = Selenge Press = Bulgan SP Falcons (2003; a RSSSF de 2019: "Selenge Press FC were renamed SP Falcons"). O BCH
  Lions (2018) saiu do Selenge Press e é outro clube.
- Ulaanbaataryn Mazaalaynuud = Mazaalai = Ulaanbator Mazaalai (2004) = Mazaalainuud (1998; "Mazaalai (or Mazaalaj) means
  bear").
- Khoromkhon = Bishrelt Khoromkhon (patrocínio, 2024/25; o artigo: o clube começou como "Heiniken" em 2000).
- Central Stallions = Tuv Buganuud (2018) = Tuv Azarganuud-Tuv Buganuud = Tuv Azarganuud (o artigo do Central Stallions: o
  clube trocou de nome; a fusão com o Tuv Azarganuud em 2022/23 continuou o Tuv Buganuud, com os jogos dele na tabela).
- Brera Ilch = Erdenes Ilch = Bayanzurkh Sporting Ilch (2020; troca de nome, o artigo do Brera Ilch).
- Anduud City = Goyo (2013; "The club was named Goyo FC until the 2018 season").
- Sumida-Gepro = Gepro (2013; a fusão com o FC Sumida em 2020 manteve a história do Gepro, o artigo do Sumida-Gepro conta
  as temporadas desde 2016).
- New Mongol Bayangol = Bayangol FC = SM Bayangol (2013). O Bajangol do pódio de 1999 e 2000 é outro clube (sem ligação).
- Khovdyn Khuleguud = Khovd = Khovd Club = Khovd Broncos (de Khovd, 2018; o artigo: "also known as Khovdyn Khuleguud ...
  or Khovd Broncos"). O Khovd Western é outro clube.
- Hunters = Hunters Mongolia (patrocínio, 2024/25).
- Khuch (o time da polícia, "aka Dynamo Ulan Bator - police team") = "Strength" (Public Security Sports Association), o vice
  de 1987: "khuch" é "força" em mongol, e os dois são o clube da segurança pública.
- Khudulmur = "Labour Ulan Bator", o 3º de 1985 ("[aka Khudulmur]"; "Khudulmur ('Labour')").
- Darkhan: o campeão de 1968 (3º em 1970 e 1974), o "Darchan" do pódio de 2002 e o Darkhan de 2005 e 2006 ("town in
  northern Mongolia"): o time da cidade de Darkhan, com o mesmo nome (a confirmar; nenhuma fonte diz se é o mesmo). O
  "Friendship Darkhan" de 1985 é outro (o time da base militar soviética).
- Zamchin: o campeão de 1978 (vice em 1974; "Railwaymen") e o de 2006 (Ulaanbaatar): o mesmo nome na mesma cidade (a
  confirmar).
- Udriin Od = Ordiin-Od (2003) = Odriin-Od (2004): grafias do mesmo nome ("Өдрийн од") (a confirmar).
- Separados, sem ligação conhecida: ITR Bank (1997) e ITI Bank-Bars (1999); Selenge CBB (1997) e SP Falcons (2003);
  Erdenet Ninj (1997) e Khangarid; os clubes antigos (Soyol, Aldar, Tengeriin Bugnuud, Ajilchin, Sükhbaatar, October
  District, Idsskh) e os de hoje.
"""
from __future__ import annotations

import re
import unicodedata

UB = ("Ulaanbaatar", "Ulaanbaatar")
# nome de exibição -> (cidade, região (aimag), país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Ajilchin": ("", "", "MNG"),
    "Aldar": UB + ("MNG",),
    "Anduud City": UB + ("MNG",),
    "Arvis": UB + ("MNG",),
    "Athletic 220": UB + ("MNG",),
    "BCH Lions": UB + ("MNG",),
    "Baganuur": ("Baganuur", "Ulaanbaatar", "MNG"),
    "Bajangol": ("", "", "MNG"),
    "Bavarians": UB + ("MNG",),
    "Biznesijn Cengeruud": ("", "", "MNG"),
    "Brera Ilch": UB + ("MNG",),
    "Central Stallions": ("", "Töv", "MNG"),
    "Cowboys": UB + ("MNG",),
    "Darkhan": ("Darkhan", "Darkhan-Uul", "MNG"),
    "Delger": ("Delger", "Govi-Altai", "MNG"),
    "Deren": UB + ("MNG",),
    "Dinozavr": ("", "", "MNG"),
    "Erchim": UB + ("MNG",),
    "Erdenet Ninj": ("Erdenet", "Orkhon", "MNG"),
    "FC Ulaanbaatar": UB + ("MNG",),
    "Friendship Darkhan": ("Darkhan", "Darkhan-Uul", "MNG"),
    "HET": ("", "", "MNG"),
    "Hunters": UB + ("MNG",),
    "Hurmastyn Ezed": ("", "", "MNG"),
    "ITI Bank-Bars": ("", "", "MNG"),
    "ITR Bank": ("", "", "MNG"),
    "Idsskh": ("", "", "MNG"),
    "Khaan Khuns Titem": UB + ("MNG",),
    "Khangarid": ("Erdenet", "Orkhon", "MNG"),
    "Kharaatsai": UB + ("MNG",),
    "Khasiin Khulguud": UB + ("MNG",),
    "Khoromkhon": UB + ("MNG",),
    "Khovd Western": ("", "", "MNG"),
    "Khovdyn Khuleguud": ("Khovd", "Khovd", "MNG"),
    "Khuch": UB + ("MNG",),
    "Khudulmur": UB + ("MNG",),
    "Khötöl": ("Khötöl", "Selenge", "MNG"),
    "Mon-Uran": UB + ("MNG",),
    "New Mongol Bayangol": UB + ("MNG",),
    "October District": UB + ("MNG",),
    "SP Falcons": UB + ("MNG",),
    "Selenge CBB": ("", "", "MNG"),
    "Sonor": ("", "", "MNG"),
    "Soyol": ("", "", "MNG"),
    "Soyombiin Barsuud": UB + ("MNG",),
    "Sumida-Gepro": UB + ("MNG",),
    "Sükhbaatar": UB + ("MNG",),
    "Tasyn Suudal": ("", "", "MNG"),
    "Tengeriin Bugnuud": ("", "", "MNG"),
    "UB United": UB + ("MNG",),
    "Udriin Od": UB + ("MNG",),
    "Ulaanbaatar City": UB + ("MNG",),
    "Ulaanbaataryn Mazaalaynuud": UB + ("MNG",),
    "Ulaanbaataryn Unaganuud": UB + ("MNG",),
    "Ulaangom City": ("Ulaangom", "Uvs", "MNG"),
    "Zamchin": UB + ("MNG",),
    "Zamyn-Üüd": ("Zamyn-Üüd", "Dornogovi", "MNG"),
}

# chave normalizada (sem acento, minúscula, sem aspas, sem o "fc" do fim, hífen como espaço)
REGRAS: list[tuple[str, str]] = [
    (r"^(erchim|khaan khuns ?erchim)( ulaanbaatar)?$", "Erchim"),
    (r"^khaan khuns titem$", "Khaan Khuns Titem"),
    (r"^khangarid( erdenet)?$", "Khangarid"),
    (r"^(bishrelt )?khoromkh?on( ulaanbaatar)?$", "Khoromkhon"),
    (r"^(khas(ii|y)n )?khul?e?guud$", "Khasiin Khulguud"),
    (r"^((ulaanbaatar(yi|yn)?|ulaanbator|ub) )?mazaala(i|j|inuud|ynuud)$", "Ulaanbaataryn Mazaalaynuud"),
    (r"^(ulaanbaatar (university|univ|college|ds|is)|ub (college|university)|((ulaanb?aa?tar(yi|yn)|ub) )?unaganuud|"
     r"(fc )?ubu)$", "Ulaanbaataryn Unaganuud"),
    (r"^(f ?c ulaanbaatar|ulaanbaatar fc)$", "FC Ulaanbaatar"),
    (r"^ulaanbaatar city$", "Ulaanbaatar City"),
    (r"^(selenge press( falcons)?|((bulgan )?sp )?falcons)$", "SP Falcons"),
    (r"^kharaatsai$", "Kharaatsai"),
    (r"^(darkhan|darchan)( uul)?$", "Darkhan"),
    (r"^friendship darkhan$", "Friendship Darkhan"),
    (r"^zamchin( railwaymen)?$", "Zamchin"),
    (r"^(khudulmur|labour( ulan bator)?)$", "Khudulmur"),
    (r"^tengeriin bugnuud( bat ulzii)?$", "Tengeriin Bugnuud"),
    (r"^aldar( army sports( club)?)?$", "Aldar"),
    (r"^(khuch( police sports( club)?)?|strength|(strength )?public security sports association)$", "Khuch"),
    (r"^soyol$", "Soyol"),
    (r"^ajilchin( hilchin)?$", "Ajilchin"),
    (r"^(sukhbaatar|sukhbataar|suhbaator|sukhe bator)( ulaanbaatar| district)?$", "Sükhbaatar"),
    (r"^october district( ulan bator)?$", "October District"),
    (r"^idsskh( mongolian all university team)?$", "Idsskh"),
    (r"^delger$", "Delger"),
    (r"^iti bank bars( aka chots)?$", "ITI Bank-Bars"),
    (r"^itr bank$", "ITR Bank"),
    (r"^(biznesijn cengeruud|business)$", "Biznesijn Cengeruud"),
    (r"^tasyn suudal$", "Tasyn Suudal"),
    (r"^dinozavr$", "Dinozavr"),
    (r"^bajangol$", "Bajangol"),
    (r"^sonor$", "Sonor"),
    (r"^mon uran$", "Mon-Uran"),
    (r"^(udriin|ordiin|odriin) ?od$", "Udriin Od"),
    (r"^hurmastyn ezed$", "Hurmastyn Ezed"),
    (r"^het$", "HET"),
    (r"^erdenet ninj$", "Erdenet Ninj"),
    (r"^selenge cbb$", "Selenge CBB"),
    (r"^(ub|ulaanbaatar|ulaanbator) united$", "UB United"),
    (r"^bagan(oo|uu)r$", "Baganuur"),
    (r"^kh?otol$", "Khötöl"),
    (r"^zam[iy]n uud$", "Zamyn-Üüd"),
    (r"^cowboys$", "Cowboys"),
    (r"^deren$", "Deren"),
    (r"^so(e|yo)mb(yn|iin) baa?rsuud$", "Soyombiin Barsuud"),
    (r"^((sm|nm|new mongol|shine mongol) )?baya?n?gol$", "New Mongol Bayangol"),
    (r"^(fc )?athletic 220$", "Athletic 220"),
    (r"^(goyoo?|anduud city)( club)?$", "Anduud City"),
    (r"^arvis$", "Arvis"),
    (r"^(fc )?(sumida )?gepro$", "Sumida-Gepro"),
    (r"^(bch )?lions$", "BCH Lions"),
    (r"^(khovd( club| broncos)?|khovdyn khuleguud)$", "Khovdyn Khuleguud"),
    (r"^(khovd )?western$", "Khovd Western"),
    (r"^(tuv (buganuud|azarganuud)( tuv buganuud)?|central stallions)$", "Central Stallions"),
    (r"^((erdenes|bayanzurkh sp(orting)?|brera) ilch|bayanzurkh sp(orting)?)$", "Brera Ilch"),
    (r"^bavarians$", "Bavarians"),
    (r"^hunters( mongolia)?$", "Hunters"),
    (r"^ulaangom city$", "Ulaangom City"),
]


def chave(nome: str) -> str:
    s = re.sub(r"['´`’\"“”]", "", nome)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\[[^\]]*\]", "", s)                         # "Ajilchin [Hilchin?]"
    s = re.sub(r"\s*\((ulaanbaatar|ulan[ -]bator|erdenet)\)", "", s)   # a cidade: "Erchim (Ulaanbaatar)"
    s = re.sub(r"[()]", " ", s)                                 # "Aldar (Army Sports Club)"
    s = re.sub(r"[\-/.,?]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"\b(fc|f c|club)$", "", s).strip()
    return re.sub(r"\s+", " ", s)


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    if k == "ulaanbaatar":   # 2006: o time da universidade ("team from Ulaanbaatar University"); depois, o FC Ulaanbaatar
        return "Ulaanbaataryn Unaganuud" if tp and tp < "2010" else "FC Ulaanbaatar"
    if k == "khangarid city":   # o ogol pode chamar assim o Khaan Khuns Titem
        return "Khaan Khuns Titem"
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        print(n, "->", chave(n), "->", clube(n))
