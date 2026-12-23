"""Identidade dos clubes da 1ª divisão da Índia (NFL, I-League e ISL): cada grafia de cada fonte (RSSSF, ogol, Wikipédia,
lista de campeões) aponta para um clube.

Nome de exibição: o nome do clube na Wikipédia em inglês, sem o patrocinador ("McDowell Mohun Bagan", "Kingfisher East
Bengal", "Quess East Bengal", "Emami East Bengal", "Roundglass Punjab" ficam sem a marca) e sem o "FC"/"SC" quando o nome
continua claro ("Mohun Bagan", "East Bengal", "Dempo", "Salgaocar", "Kerala Blasters", "Mumbai City"); com o "FC" quando
o nome sozinho é só o lugar ("Bengaluru FC", "Odisha FC", "Jamshedpur FC", "Punjab FC", "Pune FC", "Mumbai FC", "Aizawl
FC", "FC Goa", "FC Kochin"). O Mohammedan de Calcutá leva a cidade: o Mohammedan de Daca (Bangladesh) é outro clube
(a coleta do ban-1 corre em paralelo). Calcutta virou Kolkata em 2001 e Bangalore virou Bengaluru em 2014: a cidade fica
com o nome de hoje.

Identidade (regra D-29 a: 1. mudança de cidade do mesmo clube = o mesmo clube; 2. compra de vaga ou franquia que cria
um time novo, e refundação = outro clube; 3. troca só de nome ou de sociedade na mesma cidade = o mesmo clube; 4. fusão
= continuação quando o resultante assume a história de um dos dois). Pelos artigos dos clubes na Wikipédia em inglês
(data/coleta/ind-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas da RSSSF e pelas tabelas das temporadas:
- Mohun Bagan = Mohun Bagan AC = ATK Mohun Bagan (2020-2023) = Mohun Bagan Super Giant (desde 2023): decisão do
  Guilherme de 23/12/2026 (D-29 a 4). Em 2020 o dono do ATK (RPSG) comprou 80% do futebol do Mohun Bagan AC e criou o
  ATK Mohun Bagan; o artigo "Mohun Bagan Super Giant" conta a história desde 1889 ("Founded on 15 August 1889") e o
  clube voltou ao nome Mohun Bagan em 2023: o resultante fica com a história do Mohun Bagan;
- ATK = Atlético de Kolkata (2014-2017; ATK de 2017 a 2020): clube separado, encerrado em 2020 (o artigo "ATK (football
  club)": "was an Indian professional football club", com os 3 títulos da ISL de 2014, 2016 e 2019/20);
- troca de nome ou de dono, o mesmo clube: East Bengal = East Bengal Club = Quess East Bengal = SC East Bengal = East
  Bengal FC (os investidores mudaram, o clube de 1920 é o mesmo); JCT = JCT Mills; Mahindra United = Mahindra &
  Mahindra; Punjab FC = Minerva Punjab (comprado pela Roundglass em 2020, "Roundglass Punjab FC", Punjab FC em 2023; o
  artigo: "completed the acquisition of the I-League club Minerva Punjab, rebranding it"); United SC = Chirag United =
  Prayag United (Kolkata; o artigo "United Sports Club", fundado em 1927); Viva Kerala = Chirag Kerala (o artigo "Viva
  Kerala Football Club (also known as Chirag United Club Kerala)"); Fransa-Pax = Fransa FC; Air India = Air-India FC;
  Gokulam Kerala = Gokulam FC (2017/18); ITI = Indian Telephone Industries; Hindustan Aeronautics = HAL;
- mudança de cidade do mesmo clube (D-29 a 1): Odisha FC = Delhi Dynamos (de Nova Délhi para Bhubaneswar em 2019, a
  mesma empresa; o artigo: "since being founded as Delhi Dynamos in 2014"); Sporting Club Delhi = Hyderabad FC (de
  Hyderabad para Nova Délhi em 2025, "the club rebranded as Sporting Club Delhi, and relocated"; o artigo conta a
  história desde 2019, com o título da ISL de 2021/22); Indian Arrows = AIFF XI = Pailan Arrows (o time de formação da
  federação: Nova Délhi, Calcutá em 2011/12 e 2012/13, depois Goa e Bhubaneswar; o artigo: "formerly known as Pailan
  Arrows", fundado em 2010 como AIFF XI);
- outro clube: FC Pune City (2014-2019, encerrado) ≠ Sporting Club Delhi (o Hyderabad FC foi uma franquia nova de 2019,
  "founded on 27 August 2019"); Pune FC (2007-2015) ≠ FC Pune City; Mumbai FC ≠ Mumbai City; Chennai City FC ≠
  Chennaiyin FC; Viva Kerala ≠ United SC (dois "Chirag United" no ogol, ids 29089 e 27202).
Os nomes ambíguos dependem da liga e da temporada (_pela_temporada): no ogol, o ATK da ISL de 2014 a 2019/20 aparece
como "Mohun Bagan Super Giant" (o ogol junta os dois).
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, estado, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Air India": ("Mumbai", "Maharashtra", "IND"),
    "Aizawl FC": ("Aizawl", "Mizoram", "IND"),
    "ATK": ("Kolkata", "Bengala Ocidental", "IND"),
    "Bengaluru FC": ("Bengaluru", "Karnataka", "IND"),
    "Bharat FC": ("Pune", "Maharashtra", "IND"),
    "Border Security Force": ("Jalandhar", "Punjab", "IND"),
    "Chennai City FC": ("Chennai", "Tamil Nadu", "IND"),
    "Chennaiyin FC": ("Chennai", "Tamil Nadu", "IND"),
    "Churchill Brothers": ("Margao", "Goa", "IND"),
    "Dempo": ("Panaji", "Goa", "IND"),
    "DSK Shivajians": ("Pune", "Maharashtra", "IND"),
    "East Bengal": ("Kolkata", "Bengala Ocidental", "IND"),
    "FC Goa": ("Margao", "Goa", "IND"),
    "FC Kochin": ("Kochi", "Kerala", "IND"),
    "FC Pune City": ("Pune", "Maharashtra", "IND"),
    "Fransa-Pax": ("Nagoa", "Goa", "IND"),
    "Gokulam Kerala FC": ("Kozhikode", "Kerala", "IND"),
    "Hindustan Aeronautics": ("Bengaluru", "Karnataka", "IND"),
    "ITI": ("Bengaluru", "Karnataka", "IND"),
    "Indian Arrows": ("Nova Délhi", "Délhi", "IND"),
    "Indian Bank": ("Chennai", "Tamil Nadu", "IND"),
    "Inter Kashi": ("Varanasi", "Uttar Pradesh", "IND"),
    "JCT": ("Phagwara", "Punjab", "IND"),
    "Jamshedpur FC": ("Jamshedpur", "Jharkhand", "IND"),
    "Kenkre FC": ("Mumbai", "Maharashtra", "IND"),
    "Kerala Blasters": ("Kochi", "Kerala", "IND"),
    "Kerala Police": ("Thiruvananthapuram", "Kerala", "IND"),
    "Mahindra United": ("Mumbai", "Maharashtra", "IND"),
    "Mohammedan de Calcutá": ("Kolkata", "Bengala Ocidental", "IND"),
    "Mohun Bagan": ("Kolkata", "Bengala Ocidental", "IND"),
    "Mumbai City": ("Mumbai", "Maharashtra", "IND"),
    "Mumbai FC": ("Mumbai", "Maharashtra", "IND"),
    "NEROCA": ("Imphal", "Manipur", "IND"),
    "NorthEast United": ("Guwahati", "Assam", "IND"),
    "ONGC": ("Mumbai", "Maharashtra", "IND"),
    "Odisha FC": ("Bhubaneswar", "Odisha", "IND"),
    "Pune FC": ("Pune", "Maharashtra", "IND"),
    "Punjab FC": ("Mohali", "Punjab", "IND"),
    "Punjab Police": ("Jalandhar", "Punjab", "IND"),
    "Rajasthan United": ("Jaipur", "Rajasthan", "IND"),
    "Rangdajied United": ("Shillong", "Meghalaya", "IND"),
    "Real Kashmir": ("Srinagar", "Jammu e Caxemira", "IND"),
    "Royal Wahingdoh": ("Shillong", "Meghalaya", "IND"),
    "Salgaocar": ("Vasco da Gama", "Goa", "IND"),
    "Shillong Lajong": ("Shillong", "Meghalaya", "IND"),
    "Sporting Club Delhi": ("Nova Délhi", "Délhi", "IND"),
    "Sporting Clube de Goa": ("Panaji", "Goa", "IND"),
    "Sreenidi Deccan": ("Visakhapatnam", "Andhra Pradesh", "IND"),
    "State Bank of Travancore": ("Thiruvananthapuram", "Kerala", "IND"),
    "Sudeva Delhi": ("Nova Délhi", "Délhi", "IND"),
    "TRAU": ("Imphal", "Manipur", "IND"),
    "Tollygunge Agragami": ("Kolkata", "Bengala Ocidental", "IND"),
    "United SC": ("Kolkata", "Bengala Ocidental", "IND"),
    "United Sikkim": ("Gangtok", "Sikkim", "IND"),
    "Vasco Sports Club": ("Vasco da Gama", "Goa", "IND"),
    "Viva Kerala": ("Kochi", "Kerala", "IND"),
}

# chave normalizada (sem acento, minúscula, sem pontuação, sem "fc"/"sc"/"club"/"ac" no fim)
REGRAS: list[tuple[str, str]] = [
    (r"^air ?india$", "Air India"),
    (r"^aizawl$", "Aizawl FC"),
    (r"^(atletico de kolkata|atk)$", "ATK"),
    (r"^(atk mohun bagan|mohun bagan( sg| super giant| ac)?|mohun bagan football)$", "Mohun Bagan"),
    (r"^bengaluru$", "Bengaluru FC"),
    (r"^bharat$", "Bharat FC"),
    (r"^(border security force|bsf)$", "Border Security Force"),
    (r"^chennai city$", "Chennai City FC"),
    (r"^chennaiyin$", "Chennaiyin FC"),
    (r"^churchill( b| br| brothers?( goa)?)?$", "Churchill Brothers"),
    (r"^(delhi dynamos|odisha)$", "Odisha FC"),
    (r"^dempo( sports)?$", "Dempo"),
    (r"^dsk shivajians$", "DSK Shivajians"),
    (r"^(quess |sc |emami )?east bengal( club)?$", "East Bengal"),
    (r"^goa$", "FC Goa"),
    (r"^(fc )?kochin$", "FC Kochin"),
    (r"^pune city$", "FC Pune City"),
    (r"^fransa( pax)?( football)?$", "Fransa-Pax"),
    (r"^gokulam( kerala)?$", "Gokulam Kerala FC"),
    (r"^(hindustan aeronautics( limited| ltd)?|hal)$", "Hindustan Aeronautics"),
    (r"^(hyderabad|sporting delhi|sporting club delhi|sc delhi)$", "Sporting Club Delhi"),
    (r"^(indian|pailan|aiff) arrows$|^aiff xi$", "Indian Arrows"),
    (r"^indian bank$", "Indian Bank"),
    (r"^(iti|indian telephone ind(ustries)?)$", "ITI"),
    (r"^inter kashi$", "Inter Kashi"),
    (r"^jamshedpur$", "Jamshedpur FC"),
    (r"^jct( mills| football| phagwara)?$", "JCT"),
    (r"^kenkre$", "Kenkre FC"),
    (r"^kerala blasters$", "Kerala Blasters"),
    (r"^kerala police$", "Kerala Police"),
    (r"^mahindras?( ?& ?mahindra| united)?$", "Mahindra United"),
    (r"^(minerva|roundglass)? ?punjab$|^minerva punjab$", "Punjab FC"),
    (r"^mohammedan( sp| sporting)?$", "Mohammedan de Calcutá"),
    (r"^mumbai city$", "Mumbai City"),
    (r"^mumbai( football)?$", "Mumbai FC"),
    (r"^neroca$", "NEROCA"),
    (r"^northeast united$", "NorthEast United"),
    (r"^ongc$", "ONGC"),
    (r"^pune$", "Pune FC"),
    (r"^punjab police$", "Punjab Police"),
    (r"^rajasthan united$", "Rajasthan United"),
    (r"^rangdajied united$", "Rangdajied United"),
    (r"^real kashmir$", "Real Kashmir"),
    (r"^royal wahingdoh$", "Royal Wahingdoh"),
    (r"^salgaocar( sports)?$", "Salgaocar"),
    (r"^shillong lajong$", "Shillong Lajong"),
    (r"^(sporting clube de goa|sporting goa|goa sporting)$|^sc goa$", "Sporting Clube de Goa"),
    (r"^sreenidi( deccan)?$", "Sreenidi Deccan"),
    (r"^(st|state) bank of travancore$|^travancore$", "State Bank of Travancore"),
    (r"^sudeva delhi$", "Sudeva Delhi"),
    (r"^trau$", "TRAU"),
    (r"^tolly(gu|u)nge( agragami)?$", "Tollygunge Agragami"),   # "Tollyunge" (erro da RSSSF, 2000/01)
    (r"^(chirag united( sports)?|prayag united|united sports|united)$", "United SC"),
    (r"^(chirag kerala|viva kerala|chirag united (club )?kerala)$", "Viva Kerala"),
    (r"^united sikkim$", "United Sikkim"),
    (r"^vasco( sports)?$", "Vasco Sports Club"),
]
# id do clube no ogol que decide sozinho (dois clubes com o mesmo nome no ogol)
OGOL_ID: dict[str, str] = {"29089": "Viva Kerala", "27202": "United SC"}


def chave(nome: str) -> str:
    s = re.sub(r"['´`’]", "", nome)
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)$", "", s)                         # "(Kolkata)"
    s = re.sub(r"[\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^fc (?!kochin|goa|pune)", "", s)                # "FC Indian Bank" (ogol)
    for _ in range(2):
        s = re.sub(r"\b(fc|sc|ac|club|sports club|football club|s c|f c)$", "", s).strip()
    s = re.sub(r"^fc (goa|pune city)$", r"\1", s)
    return re.sub(r"\s+", " ", s)


def _pela_temporada(c: str, tp: str | None) -> str:
    # o ogol junta o ATK e o Mohun Bagan: na ISL até 2019/20, "Mohun Bagan Super Giant" é o ATK
    if tp and c == "Mohun Bagan" and _isl(tp) and int(tp[:4]) < 2020:
        return "ATK"
    return c


def _isl(tp: str) -> bool:
    return tp in ("2014", "2015", "2016") or tp.endswith("ISL") or int(tp[:4]) >= 2022


def clube(nome: str, tp: str | None = None, ogol_id: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp` (o rótulo da edição: "2017/18 ISL", "2014", "1999/00")."""
    if ogol_id and str(ogol_id) in OGOL_ID:
        return OGOL_ID[str(ogol_id)]
    k = chave(nome)
    for rx, c in REGRAS:
        if re.search(rx, k):
            return _pela_temporada(c, tp)
    return None


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for n in sys.argv[1:]:
        print(n, "->", chave(n), "->", clube(n))
