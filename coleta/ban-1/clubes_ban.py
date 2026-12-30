"""Identidade dos clubes da liga de Bangladesh: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões)
aponta para um clube.

Nome de exibição: o nome do artigo da Wikipédia em inglês, sem o "Limited"/"Ltd." e sem o patrocinador ("Saif Power
Battery", "Citycell", "Grameenphone" ficam no nome da edição, não no do clube). Os clubes de mesmo nome em cidades
diferentes de Bangladesh levam a cidade: Abahani de Dhaka, Abahani de Chittagong e Abahani de Khulna; Mohammedan de
Dhaka e Mohammedan de Chittagong (o "Mohammedan SC" de Calcutá, na Índia, é outro clube). As fontes escrevem a cidade de
três jeitos: na frente ("Dhaka Abahani", a RSSSF nos jogos), entre parênteses ("Abahani Ltd. (Dhaka)", a RSSSF nas
tabelas de 2007 em diante) ou sem ela ("Abahani KC", a liga de Dhaka, onde só jogavam os de Dhaka). A chave tira os
pontos, os apóstrofos e o "SC"/"FC"/"KC"/"Ltd." do fim; a cidade entre parênteses fica (é o que separa os Abahani).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/ban-1/wikipedia/clubes/, consulta de 23/12/2026) e pela lista de
campeões da RSSSF (bangchamp.html), conferida casando a tabela da RSSSF com os jogos e com a tabela da Wikipédia:
- troca de nome, o mesmo clube:
  - Abahani de Dhaka = Abahani Krira Chakra (1972) = Abahani Ltd. (1989, virou empresa): o artigo, "founded as Abahani
    Krira Chakra ... through the re-organisation of Iqbal Sporting Club in 1972"; a RSSSF soma os títulos ("Abahani Ltd.
    (includes Abahani KC)"). O Iqbal SC só jogou a 2ª divisão (campeão em 1970) e não aparece aqui;
  - Dhanmondi SC = Dhanmondi Club (1962) = Lt. Sheikh Jamal Dhanmondi Club (renomeado em 2010, quando virou empresa)
    = Dhanmondi Sports Club (renomeado em 08/05/2026): o artigo, "founded 1962 (as Dhanmondi Club) ... 2010 (renamed as
    Lt. Sheikh Jamal Dhanmondi Club Limited) ... 2026 (renamed as Dhanmondi Sports Club)"; a RSSSF chama o campeão de
    2010/11, 2013/14 e 2015 de "Sheikh Jamal Dhanmondi Club";
  - Team BJMC = East Pakistan IDC (EPIDC, até 1971) = Bangladesh IDC (BIDC) / Bangladesh JIC (BJIC, 1971 a 1975) = BJMC
    (1975): o artigo, "formerly known as East Pakistan IDC prior to 1971 and Bangladesh JIC from 1971 until 1975, when
    the club was renamed as Team BJMC"; a RSSSF soma os 5 títulos ("BJMC [includes EPIDC, BIDC, BJIC]"; a Wikipédia liga
    o BIDC de 1973 ao Team BJMC). O clube parou de 1981 a 2010 e voltou com o mesmo nome: o mesmo clube (o artigo conta a
    história inteira);
  - Bangladesh Police = Police AC = East Pakistan Police: o artigo, "previously known as Bangladesh Police Athletic Club
    ... founded by the Bangladesh Police and formerly the East Pakistan Police", e a tabela de 1962 da Wikipédia liga o
    "Police" ao Bangladesh Police FC;
  - PWD SC = B.P.W.D. = "Public Works Department SC" (2025/26; o artigo "PWD Sports Club", 1954);
  - BG Press = Bengal Government Press = EBG Press = EGP Press (o artigo "BG Press S&RC", 1949);
  - Bangladesh Railway = East Bengal Railway = Pakistan Eastern Railway (P.E. Railway; o artigo "Bangladesh Railway
    S.A."); Border Guard Bangladesh = East Pakistan Rifles (EP Rifles; o artigo "Border Guard Bangladesh S.A.");
  - Adamjee SSC = Adamjee Jute Mills = Adamjee SCC; Fakirerpool YMC = Fakirerpool SC (a RSSSF: "Fakirerpool aka Young
    Men's Fakirerpool"; "YC Fakirerpool" em 2001); Mirpur Chalantika = Chalantika KC; BRTC SC = Road Transport
    Corporation; Bangladesh WAPDA = EPWAPDA; Muktijoddha Sangsad KC = Muktijoddha SKC; Azampur FC Uttara = AFC Uttara;
- 1948 (a lista dos participantes da RSSSF): o East Bengal Railway é o Bangladesh Railway; o Mahuttuli Club, o New
  East Bengal, o Tikatuli SC e o Dhaka Electric Supply só aparecem ali (clubes à parte, sem artigo);
- separados: os três Abahani e os dois Mohammedan (clubes de cidades diferentes, cada um com o seu artigo: o Abahani de
  Chittagong é de 1980); o Dhaka Wanderers ≠ o Wari Club; o Bangladesh Boys Club (1954) ≠ o Chattogram City.
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, região, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Abahani de Chittagong": ("Chittagong", "Chittagong", "BAN"),
    "Abahani de Dhaka": ("Dhaka", "Dhaka", "BAN"),
    "Abahani de Khulna": ("Khulna", "Khulna", "BAN"),
    "Adamjee SSC": ("Narayanganj", "Dhaka", "BAN"),
    "AFC Uttara": ("Dhaka", "Dhaka", "BAN"),
    "Agrani Bank SC": ("Dhaka", "Dhaka", "BAN"),
    "Arambagh KS": ("Dhaka", "Dhaka", "BAN"),
    "Azad SC": ("Dhaka", "Dhaka", "BAN"),
    "Badda Jagoroni Sangsad": ("Dhaka", "Dhaka", "BAN"),
    "Bangladesh Boys Club": ("Dhaka", "Dhaka", "BAN"),
    "Bangladesh Police": ("Dhaka", "Dhaka", "BAN"),
    "Bangladesh Railway": ("Dhaka", "Dhaka", "BAN"),
    "Bangladesh WAPDA": ("Dhaka", "Dhaka", "BAN"),
    "Bashundhara Kings": ("Dhaka", "Dhaka", "BAN"),
    "Beanibazar SC": ("Beanibazar", "Sylhet", "BAN"),
    "BG Press": ("Dhaka", "Dhaka", "BAN"),
    "Border Guard Bangladesh": ("Dhaka", "Dhaka", "BAN"),
    "Brothers Union": ("Dhaka", "Dhaka", "BAN"),
    "BRTC SC": ("Dhaka", "Dhaka", "BAN"),
    "Central Printing Press": ("Dhaka", "Dhaka", "BAN"),
    "DC Mills": ("Narayanganj", "Dhaka", "BAN"),
    "Dhaka Central Jail": ("Dhaka", "Dhaka", "BAN"),
    "Dhaka Electric Supply": ("Dhaka", "Dhaka", "BAN"),
    "Dhaka Wanderers": ("Dhaka", "Dhaka", "BAN"),
    "Dhanmondi SC": ("Dhaka", "Dhaka", "BAN"),
    "Dilkusha SC": ("Dhaka", "Dhaka", "BAN"),
    "Dipali Jubo Sangha": ("Dhaka", "Dhaka", "BAN"),
    "East End Club": ("Dhaka", "Dhaka", "BAN"),
    "EP Gymkhana": ("Dhaka", "Dhaka", "BAN"),
    "Eskaton Sabuj Sangha": ("Dhaka", "Dhaka", "BAN"),
    "Fakirerpool YMC": ("Dhaka", "Dhaka", "BAN"),
    "Farashganj SC": ("Dhaka", "Dhaka", "BAN"),
    "Feni SC": ("Feni", "Chittagong", "BAN"),
    "Fire Service AC": ("Dhaka", "Dhaka", "BAN"),
    "Fortis FC": ("Dhaka", "Dhaka", "BAN"),
    "Ispahani Club": ("Dhaka", "Dhaka", "BAN"),
    "Mahuttuli Club": ("Dhaka", "Dhaka", "BAN"),
    "Mirpur Chalantika": ("Dhaka", "Dhaka", "BAN"),
    "Mohammedan de Chittagong": ("Chittagong", "Chittagong", "BAN"),
    "Mohammedan de Dhaka": ("Dhaka", "Dhaka", "BAN"),
    "Muktijoddha Sangsad KC": ("Dhaka", "Dhaka", "BAN"),
    "New East Bengal": ("Dhaka", "Dhaka", "BAN"),
    "NoFeL SC": ("Noakhali", "Chittagong", "BAN"),
    "PWD SC": ("Dhaka", "Dhaka", "BAN"),
    "Rahmatganj MFS": ("Dhaka", "Dhaka", "BAN"),
    "Sadharan Bima CSC": ("Dhaka", "Dhaka", "BAN"),
    "Saif SC": ("Dhaka", "Dhaka", "BAN"),
    "Sheikh Russel KC": ("Dhaka", "Dhaka", "BAN"),
    "Suktara Jubo Sangsad": ("Narayanganj", "Dhaka", "BAN"),
    "Swadhinata KS": ("Dhaka", "Dhaka", "BAN"),
    "Team BJMC": ("Dhaka", "Dhaka", "BAN"),
    "Tikatuli SC": ("Dhaka", "Dhaka", "BAN"),
    "Uttar Baridhara": ("Dhaka", "Dhaka", "BAN"),
    "Victoria SC": ("Dhaka", "Dhaka", "BAN"),
    "Wari Club": ("Dhaka", "Dhaka", "BAN"),
}

# chave normalizada (sem acento, minúscula, sem pontos e apóstrofos, sem o "sc"/"fc"/"kc"/"ltd" do fim; a cidade entre
# parênteses vira " (cidade)")
REGRAS: list[tuple[str, str]] = [
    (r"^(chittagong|ctg|chattogram) abahani( limited)?$|^abahani chittagong$|^abahani( kc| limited)? \(chittagong\)$", "Abahani de Chittagong"),
    (r"^khulna abahani$|^abahani( kc| limited)? \(khulna\)$", "Abahani de Khulna"),
    (r"^(dhaka )?abahani( kc| ltd| limited| krira chakra| krika chakra)?( dhaka)?( \(dhaka\))?$", "Abahani de Dhaka"),
    (r"^chittagong mohammedan( sporting club)?$|^mohammedan( sporting club)? \(chittagong\)$", "Mohammedan de Chittagong"),
    (r"^(dhaka )?mohammedans?( sporting| sporting club| sc)?( dhaka)?( \(dhaka\))?$", "Mohammedan de Dhaka"),
    (r"^mukti\w*( (sangs?h?ad|skc|kc|ks))*( \(dhaka\))?$", "Muktijoddha Sangsad KC"),
    (r"^brothers?( union| united| u)?( \(dhaka\))?$", "Brothers Union"),
    (r"^sheikh russell?( \(dhaka\))?$", "Sheikh Russel KC"),
    (r"^(lt )?sheikh jamal( dhanmondi| dhanmondi club| dc)?( \(dhaka\))?$|^dhanmondi( club| sports club)?$", "Dhanmondi SC"),
    (r"^arambagh( ks| krira sangha)?( \(dhaka\))?$", "Arambagh KS"),
    (r"^rahma[tn]ganj( mfs)?( \(dhaka\))?$", "Rahmatganj MFS"),   # "Rahmanganj" (2000)
    (r"^farashganj( \(dhaka\))?$", "Farashganj SC"),
    (r"^feni( soccer club| soccer)?( \(feni\))?$", "Feni SC"),
    (r"^(team )?b ?j ?m ?c( \(dhaka\))?$|^(epidc|bidc|bjic|ep idc|east pakistan idc|bangladesh jic)$", "Team BJMC"),
    (r"^(uttar )?baridhara( club)?( \(dhaka\))?$", "Uttar Baridhara"),
    (r"^saif( sporting club)?( \(dhaka\))?$", "Saif SC"),
    (r"^bashundhara( kings)?( \(dhaka\)| \(nilphamari\))?$|^kings$", "Bashundhara Kings"),
    (r"^nofel( sporting club)?( \(noakhali\))?$", "NoFeL SC"),
    (r"^(bangladesh )?police( ac)?( \(dhaka\))?$", "Bangladesh Police"),
    (r"^swadhinata( krira sangha)?( \(dhaka\))?$", "Swadhinata KS"),
    (r"^fortis( \(dhaka\))?$", "Fortis FC"),
    (r"^(a?fc uttara|uttara|azampur( fc)?( uttara)?)( \(dhaka\))?$", "AFC Uttara"),
    (r"^(b )?p ?w ?d( se| sports club)?( \(dhaka\))?$|^public works (department|dept)( \(dhaka\))?$|^cnb$", "PWD SC"),
    (r"^(dhaka |dacca )?wanderers( club)?( \(dhaka\))?$", "Dhaka Wanderers"),
    (r"^victoria( sporting( club)?| u)?$", "Victoria SC"),
    (r"^wari( club)?( dhaka)?$", "Wari Club"),
    (r"^(b ?r ?t ?c|road transport corporation)( sports club)?$", "BRTC SC"),
    (r"^sadhara[nm] bima( csc)?$", "Sadharan Bima CSC"),
    (r"^east end( club)?$", "East End Club"),
    (r"^azad( sporting( club)?)?$", "Azad SC"),
    (r"^dilkusha$", "Dilkusha SC"),
    (r"^(bangladesh w ?a ?p ?d ?a|epwapda|ep wapda|wapda)$", "Bangladesh WAPDA"),
    (r"^a[rg]+ani bank$", "Agrani Bank SC"),
    (r"^adamjee( ss| sports club| jute mills)?$", "Adamjee SSC"),
    (r"^(y ?m ?c |yc )?fakirerpool( ymc| yc| young ?mans club| young mens club| youngmans club)?( \(dhaka\))?$", "Fakirerpool YMC"),
    (r"^(mirpur )?chalant\w*$", "Mirpur Chalantika"),
    (r"^eskaton( ss| sabuj sangha)?$", "Eskaton Sabuj Sangha"),
    (r"^bangladesh boys( club)?$", "Bangladesh Boys Club"),
    (r"^badd?h?a( js| jag[ao]r[ao]ni( s| sangsad)?)?$", "Badda Jagoroni Sangsad"),
    (r"^dipali( js| ju[bv][ao] sangha)?$", "Dipali Jubo Sangha"),
    (r"^(biyan[ai]bazar|beanibazar)( \(sylhet\))?$", "Beanibazar SC"),
    (r"^(narayanganj )?(shukhtara|suktara)( jubo sangsad| jubo sangshad| sangsad)?( \(narayanganj\))?$", "Suktara Jubo Sangsad"),
    (r"^(bengal government|e ?b ?g|e ?g ?p|e ?p ?g|bg|ep ?bg) press( s ?& ?rc)?$", "BG Press"),
    (r"^(east bengal|p ?e|pakistan eastern|pakistan ?eastern|eb|bangladesh) ?railways?( s ?a)?$", "Bangladesh Railway"),
    (r"^(east pakistan|ep|e ?p ?r) rifles$|^epr$|^border guard bangladesh( s ?a)?$", "Border Guard Bangladesh"),
    (r"^(dc|dhakeshwari cotton|dhakeswari cotton) mills$", "DC Mills"),
    (r"^central (printing press|station[ae]?ry|printing press (& )?station[ae]?ry( club)?)$|^printing stationa?ry$|^central printing station[ae]?ry$", "Central Printing Press"),
    (r"^fire service( ac)?$", "Fire Service AC"),
    (r"^ispahani( club)?$", "Ispahani Club"),
    (r"^(dacca |dhaka )?central jail( s ?a)?$", "Dhaka Central Jail"),
    (r"^(east pakistan|ep) gymkhana$", "EP Gymkhana"),
    (r"^mahuttuli( club)?$", "Mahuttuli Club"),
    (r"^new east bengal$", "New East Bengal"),
    (r"^tikatuli$", "Tikatuli SC"),
    (r"^dhaka electric supply$", "Dhaka Electric Supply"),
]


def chave(nome: str) -> str:
    s = re.sub(r"['´`’]", "", nome)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    cidade = ""
    m = re.search(r"\s*\(([^)]*)\)\s*$", s)
    if m:
        cidade, s = m.group(1).strip(), s[:m.start()]
    s = re.sub(r"[\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    for _ in range(2):   # "Abahani Ltd. SC", "Fortis FC Ltd."
        s = re.sub(r"\b(sc|fc|kc|ks|ltd|limited|csc|ssc|scc|s ?c|f ?c)$", "", s).strip()
    s = re.sub(r"\s+", " ", s)
    return s + (f" ({cidade})" if cidade else "")


def clube(nome: str, tp: str | None = None, artigo: str = "") -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp` (com o artigo da Wikipédia quando o nome sozinho não basta:
    "Mohammedan" é o de Dhaka, menos com o artigo do de Chittagong)."""
    if artigo and re.search(r"(?i)chittagong", artigo) and re.search(r"(?i)abahani|mohammedan", nome):
        return "Abahani de Chittagong" if re.search(r"(?i)abahani", nome) else "Mohammedan de Chittagong"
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
