"""Identidade dos clubes da liga das Maldivas: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões)
aponta para um clube.

Nome de exibição: o nome do clube sem o patrocinador, o último que ele usou na 1ª divisão, por extenso quando o nome
curto já existe em outro país ou no banco ("Victory" é do Haiti, "Valencia" da Espanha, "Eagles" de São Vicente):
Victory Sports Club, Club Valencia, Club Eagles, Club Green Streets ("Green Street" é de Granada). Os times de ilha da
Minivan Championship (2017 e 2018) ficam com o código do atol na frente, como a RSSSF dá ("AA. Maalhos").

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/mdv-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas
das páginas da RSSSF e pela tabela histórica do artigo da liga ("Historical cumulative standings", que soma as campanhas
de cada clube de 2001 a 2016; os números conferidos com os das tabelas da RSSSF):
- troca de nome, o mesmo clube:
  - VB Addu FC = VB Sports (Club) (2006-2011) = IFC / Island FC (2001-2006) = New Lagoons (2000): o artigo ("VB Addu FC
    ... is the former VB Sports Club. The club was earlier known as Orchid Sports Club, New Lagoons, and Island Football
    Club"; "Orchid was later bought by the owners of Club Lagoons, which later was undertaken by a group of businessmen
    from Addu Atoll and renamed to Island Football Club. The team was changed to VB Sports Club in 2006"; sede em Malé);
    a RSSSF ("IFC changed name to VB Sports in October 2006"); a tabela histórica ("VB Addu FC statistics included VB
    Sports and Island FC results"). A troca de dono (o clube comprado, e não a vaga) não muda o clube (parte 3 da regra).
    O Club Lagoons (1982-1996, campeão de 1989), que a RSSSF de 2001 diz ter sido sucedido pelo IFC, é outro clube (o
    artigo: "relegated in 1996 ... the team never competed again") e não joga no escopo;
  - Thoddoo FC = Kalhaidhoo ZJ (2008, 2009): a RSSSF de 2010 ("Kalhaidhoo ZJ were renamed Thoddoo FC"; a vaga do
    Kalhaidhoo, 4º da repescagem de 2009, "top-4 qualified for Dhivehi League 2010"), o artigo (o apelido "Kalhaidhoo
    ZJ") e a tabela histórica ("Thoddoo FC statistics included the results of Kalhaidhoo ZJ"). A confirmar: Kalhaidhoo
    fica no atol Laamu e Thoddoo no Alif Alif; se foi a vaga que passou para um clube de Thoddoo, são dois clubes;
  - Maziya = Maaziya SRC = Maziya SR (o Maziya Sports and Recreation Club, Malé, 1996);
  - Victory Sports Club = Victory SC (Malé, 1971); o United Victory (1973), nascido como time de base do Victory e
    independente, é outro clube (o artigo);
  - Club Eagles = Eagles (o artigo: "formerly known as Eagles Malé");
  - TC Sports Club = Trust and Care (o artigo); BG Sports Club = BG Sports; Da Grande SC = Da Grande Amigos New
    Generation; Odi Sports Club = Masodi (o artigo: o nome mudou em 2024, fora do escopo); Club All Youth Linkage = AYL;
  - Foakaidhoo FC = Foakaidhoo EJ (2005) = Foakaidhoo ZJ (2006, 2007) = Sh. Foakaidhoo (2018, 2019/20): o artigo
    ("Foakaidhoo played first division football during the mid-2000s, before getting relegated"; o link dos times de
    2018 e 2019/20) e a tabela histórica (Foakaidhoo ZJ com 21 jogos = 7 + 7 + 7);
  - Nilandhoo SC = F. Nilandhoo (o artigo);
  - Veymandoo ZJ = Zuvanunge Jamiyya (Veymandoo) (2001) = Veymandoo (2002): a tabela histórica (17 jogos = 5 + 12);
  - Thinadhoo ZC = Thinadhoo (2002) = Thinadhoo ZC (2008): a tabela histórica ("Thinadhoo FC statistics included the
    results of Thinadhoo ZC"; 14 jogos = 7 + 7);
  - Mahibadhoo ZJ = Mahibadhoo ZG (2004) = Mahibadhoo ZJ (2006): a tabela histórica (14 jogos = 7 + 7; a confirmar, o
    "ZG" pode ser outro clube da ilha);
  - Hurriyya SC = Hurriya (Huraa); Guraidhoo ZJ = Guaidhoo ZJ (2003, erro de digitação).
- outros clubes:
  - Mahibadhoo SC (2014, 2015) ≠ Mahibadhoo ZJ: o artigo ("officially established in 2010 but, in previous
    incarnations, the club's history dates back to early 2000s": refundação, parte 2 da regra) e a tabela histórica
    (Mahibadhoo SC com 33 jogos, à parte);
  - Hiriyaa (Hinnavaru, 2005) ≠ Haspress Club (Hinnavaru, 2001): a tabela histórica (à parte);
  - os times de ilha da Minivan Championship (AA. Maalhos, DH. Kudahuvadhoo, SH. Milandhoo e GDH. Thinadhoo em 2017;
    B. Fehendhoo e TH. Thimarafushi em 2018) são as seleções das ilhas (a Wikipédia liga o artigo da ilha), à parte dos
    clubes da ilha que jogaram antes, menos os que têm o artigo de clube (Foakaidhoo FC, Nilandhoo SC). GDH. Thinadhoo ≠
    Thinadhoo ZC, confirmado em 24/12/2026 pela RSSSF: em 2017, "Zone 7: GDH. Thinadhoo [aka Thinadhoo Sports]"
    (maled2017.html); em 2008, o Thinadhoo Sports e o Thinadhoo Zuvaanunge Club disputam a mesma zona 7 (maled08.html:
    "Thinadhoo TIMFES 5-2 Thinadhoo Sports"; "Thinadhoo Zuvaanunge Club qualified automatically"): dois clubes;
  - New Radiant de 2025/26: o mesmo New Radiant (1979), que voltou da suspensão de 2019 na vaga do Super United Sports,
    falido (a RSSSF: "New Radiant SC replaced Super United Sports, who went bankrupt"); a vaga não muda o clube.

País: todos MDV.
"""
from __future__ import annotations

import re
import unicodedata

MALE = ("Malé", "Malé", "MDV")
# nome de exibição -> (cidade, região (atol), país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "AA. Maalhos": ("Maalhos", "Alif Alif", "MDV"),
    "B. Fehendhoo": ("Fehendhoo", "Baa", "MDV"),
    "BG Sports Club": MALE,
    "Buru Sports Club": MALE,
    "Club All Youth Linkage": MALE,
    "Club Eagles": MALE,
    "Club Green Streets": MALE,
    "Club Valencia": MALE,
    "DH. Kudahuvadhoo": ("Kudahuvadhoo", "Dhaalu", "MDV"),
    "DX Sports Club": ("Miladhoo", "Noonu", "MDV"),
    "Da Grande SC": MALE,
    "FVD Vilufushi": ("Vilufushi", "Thaa", "MDV"),
    "Foakaidhoo FC": ("Foakaidhoo", "Shaviyani", "MDV"),
    "GDH. Thinadhoo": ("Thinadhoo", "Gaafu Dhaalu", "MDV"),
    "Guraidhoo ZJ": ("Guraidhoo", "Kaafu", "MDV"),
    "Haspress Club": ("Hinnavaru", "Lhaviyani", "MDV"),
    "Hiriyaa": ("Hinnavaru", "Lhaviyani", "MDV"),
    "Hurriyya SC": ("Huraa", "Kaafu", "MDV"),
    "Kelaa YF": ("Kelaa", "Haa Alif", "MDV"),
    "Mahibadhoo SC": ("Mahibadhoo", "Alif Dhaal", "MDV"),
    "Mahibadhoo ZJ": ("Mahibadhoo", "Alif Dhaal", "MDV"),
    "Maziya": MALE,
    "New Radiant": MALE,
    "Nilandhoo SC": ("Nilandhoo", "Faafu", "MDV"),
    "Odi Sports Club": MALE,
    "Rasdhoo JU": ("Rasdhoo", "Alif Alif", "MDV"),
    "SH. Milandhoo": ("Milandhoo", "Shaviyani", "MDV"),
    "STELCO": MALE,
    "Super United Sports": MALE,
    "TC Sports Club": MALE,
    "TH. Thimarafushi": ("Thimarafushi", "Thaa", "MDV"),
    "Thinadhoo ZC": ("Thinadhoo", "Gaafu Dhaalu", "MDV"),
    "Thoddoo FC": ("Thoddoo", "Alif Alif", "MDV"),
    "United Victory": MALE,
    "VB Addu FC": MALE,
    "Veymandoo ZJ": ("Veymandoo", "Thaa", "MDV"),
    "Victory Sports Club": MALE,
    "Vyansa": ("Vilimalé", "Malé", "MDV"),
}
PAISES = {"MDV": ("Maldivas", "AFC")}

# chave normalizada (sem acento, minúscula, sem o "FC"/"SC"/"SRC"/"Club" do fim e o "Club" do começo; ., -, /, , e ' viram
# espaço; sem a ilha entre parênteses) -> clube
REGRAS: list[tuple[str, str]] = [
    (r"^aa maalhos$|^maalhos( alif alif atoll| ft)?$", "AA. Maalhos"),
    (r"^b fehendhoo$|^(baa )?fehendhoo$", "B. Fehendhoo"),
    (r"^(b ?g|bg sports)( sports)?$", "BG Sports Club"),
    (r"^buru( sports)?$", "Buru Sports Club"),
    (r"^(all youth linkage|ayl)$", "Club All Youth Linkage"),
    (r"^eagles( male)?$", "Club Eagles"),
    (r"^green streets?$", "Club Green Streets"),
    (r"^valencia$", "Club Valencia"),
    (r"^dh kudahuvadhoo$|^kudahuvadhoo( ft)?$", "DH. Kudahuvadhoo"),
    (r"^dx sports$|^dx$", "DX Sports Club"),
    (r"^da grande( amigos new generation)?( sports)?$", "Da Grande SC"),
    (r"^fvd$|^foundation for vilufushi development$", "FVD Vilufushi"),
    (r"^(sh |shaviyani )?foakaidhoo( ej| zj)?$", "Foakaidhoo FC"),
    (r"^gdh thinadhoo$|^thinadhoo gaafu dhaalu atoll$", "GDH. Thinadhoo"),
    (r"^gu?r?aidhoo( zj)?$", "Guraidhoo ZJ"),
    (r"^haspress$", "Haspress Club"),
    (r"^(b )?hiriyaa$", "Hiriyaa"),
    (r"^hurr?iy?ya$", "Hurriyya SC"),
    (r"^kelaa yf$", "Kelaa YF"),
    (r"^mahibadhoo( sports)?$", "Mahibadhoo SC"),
    (r"^mahibadhoo (zg|zj)$", "Mahibadhoo ZJ"),
    (r"^maa?zia?y?a( s ?r| s&r| s&rc| s & r| sports and recreation)?$", "Maziya"),
    (r"^new radiant( sports)?$", "New Radiant"),
    (r"^(f |faafu )?nilandhoo( sports)?$", "Nilandhoo SC"),
    (r"^(odi|masodi)( sports)?$", "Odi Sports Club"),
    (r"^rasdhoo ju$", "Rasdhoo JU"),
    (r"^sh milandhoo$|^milandhoo( shaviyani atoll)?$", "SH. Milandhoo"),
    (r"^stelco$", "STELCO"),
    (r"^super united( sports)?$|^sus$", "Super United Sports"),
    (r"^(tc|t c|trust and care)( sports)?$", "TC Sports Club"),
    (r"^th thimarafushi$|^(thaa )?thimarafushi$", "TH. Thimarafushi"),
    (r"^thinadhoo( zc)?$", "Thinadhoo ZC"),
    (r"^(thoddoo|kalhaidhoo( zj)?)$", "Thoddoo FC"),
    (r"^united victory$", "United Victory"),
    (r"^(new lagoons|ifc|island|vb( sports)?|vb addu)$", "VB Addu FC"),
    (r"^(zuvanunge jamiyya veymandoo|veymandoo( zj)?)$", "Veymandoo ZJ"),
    (r"^victory( sports)?$", "Victory Sports Club"),
    (r"^vyansa$", "Vyansa"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = s.replace("zuvanunge jamiyya (veymandoo)", "zuvanunge jamiyya veymandoo")
    s = re.sub(r"\(.*?\)", " ", s)   # a ilha: "Victory SC (Malé)", "Kelaa YF (Kelaa)"
    s = re.sub(r"[.\-/,']", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    for _ in range(2):
        s = re.sub(r"\s+(fc|f c|sc|s c|src|club|sports club)$", "", s)
    s = re.sub(r"^(club|fc)\s+", "", s)
    return s


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`. Dois nomes sem sufixo dependem da temporada: "Mahibadhoo" até
    2006 é o Mahibadhoo ZJ (os jogos de 2006 dão só "Mahibadhoo") e de 2010 em diante o Mahibadhoo SC; "Thinadhoo" até
    2008 é o Thinadhoo ZC e em 2017 (o ogol) o GDH. Thinadhoo."""
    k = chave(nome)
    if k == "mahibadhoo" and tp and int(tp[:4]) < 2010:
        return "Mahibadhoo ZJ"
    if k == "thinadhoo" and tp and int(tp[:4]) >= 2017:
        return "GDH. Thinadhoo"
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        print(n, "->", chave(n), "->", clube(n))
