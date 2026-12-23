"""Cadastro dos clubes andorranos (and-1).

Chave: o nome de exibição no painel, o título do artigo da Wikipédia (em inglês) sem a sigla (FC, CE, UE, CF, FS):
"Principat" (CE Principat), "Encamp" (FC Encamp), "Sant Julià" (UE Sant Julià), "Lusitanos" (FC Lusitanos), "Rànger's"
(FC Rànger's), "Engordany" (UE Engordany), "Ordino", "Carroi", "Pas de la Casa", "Esperança d'Andorra", "La Massana" (FS
La Massana). Ficam com a sigla o FC Santa Coloma e o UE Santa Coloma (sem ela, os dois seriam "Santa Coloma"). Os artigos
sem sigla no começo ficam inteiros ("Inter Club d'Escaldes", "Atlètic Club d'Escaldes", "Sporting Club d'Escaldes",
"Penya Encarnada d'Andorra", "Constel·lació Esportiva", "Casa Estrella del Benfica"). País: AND.

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia, seguindo os redirecionamentos
(consulta de 23/12/2026, data/coleta/and-1/wikipedia/_redirecionamentos.json) e os links das tabelas das temporadas:
- os nomes de patrocínio dos anos 1990 e 2000 são os clubes a que as tabelas da Wikipédia de cada temporada os ligam,
  casados com as tabelas da RSSSF pelos números (V-E-D, gols e pontos iguais): Don Pernil e Pidasa = FC Santa Coloma;
  Charlot, Don Denis, Fustes del Pas, Gestions JR e "Principat Inter Tra" (1995/96) = CE Principat; Matecosa = UE Sant
  Julià; Construccions Modernes, "Constr. Modern" (1995/96), "Constr.M. Inter d'Escaldes" e "CM Inter" = Inter Club
  d'Escaldes (o artigo: o "CM" da Construccions Modernes ficou no escudo até 2019); Encamp Dicoansa e Gran Valira = FC
  Encamp; "Pizzeria Venècia" e "Const. Buiques" = FC Rànger's; "La Posa" = FC Lusitanos; Escale = UE Santa Coloma; "SE
  Casa del Benfica" (2007/08) e "Bar La Fira d'Andorra FC Casa Benfica" (2010/11) = Casa Estrella del Benfica;
- 1997/98, os nomes só de patrocínio da RSSSF: a tabela da Wikipédia dá os clubes, e a linha da RSSSF casa pelos números
  com a da Wikipédia: Joieries Aurum = FC Engolasters, Cava Benito = CE Benito, Magatzems Lima = Deportivo La Massana,
  Assegurances Doval = Gimnàstic Valira; "FC Andorra" = Veterans d'Andorra (abaixo);
- o Sporting Engordany ("S. Engordany", 1995/96 a 1997/98) é o Sporting Club d'Escaldes: o artigo ("Founded as Sporting
  Club d'Engordany in 1977 ... was renamed in 1998"), o redirecionamento "Sporting Club d'Engordany" e os links de
  1996/97 e 1997/98. A RSSSF (ando99.html) anota o Sporting d'Escaldes de 1998/99 como "formerly Spordany Juvenil"; mas o
  Spordany Juvenil e o Sporting Engordany jogaram juntos em 1995/96 e 1996/97 (dois clubes), e a Wikipédia liga o
  Spordany Juvenil a outro artigo (link vermelho): fica separado;
- o Francfurt Cerni (1998/99) e o "FC Cerni" (2002/03) são a UE Extremenya: "Francfurt Cerni" redireciona para ela, e o
  artigo diz "founded in 1998 as CE Cerni";
- o "Veterans d'Andorra" de 1996/97 (o "FC Andorra" da RSSSF em 1997/98) fica com chave própria: as tabelas da
  Wikipédia o ligam ao artigo FC Andorra (o clube que joga na liga espanhola), com o rótulo "Veterans Andorra", mas o
  artigo não fala dele nem da liga andorrana; era o time de veteranos (decisão a confirmar com o Guilherme);
- links vermelhos, com a chave pelo título do link: Aldosa (FC Aldosa; o "Montanbaldosa" de 1995/96, sem link, com o
  código "ALD" na tabela da Wikipédia e o 4º lugar antes do 5º do Aldosa em 1996/97), Benito (CE Benito), Engolasters (FC
  Engolasters), Gimnàstic Valira, Les Bons (UE Les Bons), Deportivo La Massana e Spordany Juvenil; sem link nenhum:
  Construccions Emprim (1995/96);
- o FC Santa Coloma e o UE Santa Coloma, o Deportivo La Massana e o FS La Massana, e o Atlètic, o Inter e o Sporting de
  Escaldes são clubes diferentes.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave, com a faixa de temporadas
quando o mesmo nome curto é de clubes diferentes: o "Engordany" das rodadas da RSSSF é o Sporting até 1997/98 e a UE
Engordany depois; o "Santa Coloma", o FC até 2007/08).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "FC Santa Coloma": ["Santa Coloma", "AND"], "UE Santa Coloma": ["Santa Coloma", "AND"],
    "Principat": ["Andorra la Vella", "AND"], "Encamp": ["Encamp", "AND"], "Sant Julià": ["Sant Julià de Lòria", "AND"],
    "Inter Club d'Escaldes": ["Escaldes-Engordany", "AND"], "Atlètic Club d'Escaldes": ["Escaldes-Engordany", "AND"],
    "Sporting Club d'Escaldes": ["Escaldes-Engordany", "AND"], "Engordany": ["Escaldes-Engordany", "AND"],
    "Lusitanos": ["Andorra la Vella", "AND"], "Rànger's": ["Andorra la Vella", "AND"],
    "Constel·lació Esportiva": ["Andorra la Vella", "AND"], "Ordino": ["Ordino", "AND"],
    "Carroi": ["Andorra la Vella", "AND"], "Penya Encarnada d'Andorra": ["Andorra la Vella", "AND"],
    "Pas de la Casa": ["Pas de la Casa", "AND"], "Esperança d'Andorra": ["Andorra la Vella", "AND"],
    "Atlètic Amèrica": [None, "AND"], "Jenlai": ["Escaldes-Engordany", "AND"], "La Massana": ["La Massana", "AND"],
    "Casa Estrella del Benfica": ["La Massana", "AND"], "Extremenya": [None, "AND"],
    "Deportivo La Massana": ["La Massana", "AND"], "Aldosa": ["La Massana", "AND"],
    "Benito": ["Sant Julià de Lòria", "AND"], "Engolasters": ["Escaldes-Engordany", "AND"], "Les Bons": ["Encamp", "AND"],
    "Gimnàstic Valira": [None, "AND"], "Spordany Juvenil": [None, "AND"], "Construccions Emprim": [None, "AND"],
    "Veterans d'Andorra": [None, "AND"],
    # (só em 2026/27, a temporada depois do escopo: para saber quem caiu em 2025/26)
    "Casa de Portugal": [None, "AND"],
}

# nome de exibição diferente da chave (nenhum: os nomes não se repetem noutro país)
EXIBICAO: dict[str, str] = {}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "FC Santa Coloma": "FC Santa Coloma", "UE Santa Coloma": "UE Santa Coloma", "CE Principat": "Principat",
    "FC Encamp": "Encamp", "UE Sant Julià": "Sant Julià", "Inter Club d'Escaldes": "Inter Club d'Escaldes",
    "Atlètic Club d'Escaldes": "Atlètic Club d'Escaldes", "Sporting Club d'Escaldes": "Sporting Club d'Escaldes",
    "Sporting Club d'Engordany": "Sporting Club d'Escaldes", "UE Engordany": "Engordany", "FC Lusitanos": "Lusitanos",
    "FC Lusitans": "Lusitanos", "FC Rànger's": "Rànger's", "Constel·lació Esportiva": "Constel·lació Esportiva",
    "FC Ordino": "Ordino", "CE Carroi": "Carroi", "Penya Encarnada d'Andorra": "Penya Encarnada d'Andorra",
    "FC Pas de la Casa": "Pas de la Casa", "CF Esperança d'Andorra": "Esperança d'Andorra",
    "CF Atlètic Amèrica": "Atlètic Amèrica", "CE Jenlai": "Jenlai", "FS La Massana": "La Massana",
    "Casa Estrella del Benfica": "Casa Estrella del Benfica", "UE Extremenya": "Extremenya", "Francfurt Cerni": "Extremenya",
    "Deportivo La Massana": "Deportivo La Massana", "FC Aldosa": "Aldosa", "CE Benito": "Benito",
    "FC Engolasters": "Engolasters", "UE Les Bons": "Les Bons", "Gimnàstic Valira": "Gimnàstic Valira",
    "Spordany Juvenil": "Spordany Juvenil",
    # (o "Veterans Andorra" de 1996/97 e 1997/98, ligado ao artigo FC Andorra: chave própria, ver a docstring)
    "FC Andorra": "Veterans d'Andorra",
}

# código do ogol -> chave (preenchido pelos calendários; desde 2008/09)
OGOL: dict[str, str] = {
    "1030": "FC Santa Coloma", "20793": "UE Santa Coloma", "104723": "Carroi", "104724": "Atlètic Amèrica",
    "104725": "Pas de la Casa", "104726": "Sporting Club d'Escaldes", "1743": "Sant Julià", "1744": "Rànger's",
    "1748": "Inter Club d'Escaldes", "1749": "Engordany", "274705": "Esperança d'Andorra", "49816": "La Massana",
    "5280": "Atlètic Club d'Escaldes", "85586": "Ordino", "90597": "Penya Encarnada d'Andorra",
    "366690": "Casa de Portugal",
}

# nome normalizado (o da RSSSF e o do ogol sem código) -> chave; com a faixa de temporadas (ano de início) quando o nome
# curto é de clubes diferentes em épocas diferentes
PADROES: list[tuple] = [
    (r"^(pidasa |don pernil )?(fc )?santa coloma$", 0, 2007, "FC Santa Coloma"),
    (r"^(s|sta) coloma$", 0, 2007, "FC Santa Coloma"),
    (r"^(pidasa |don pernil )?fc santa coloma$", 0, 9999, "FC Santa Coloma"),
    (r"^(escale )?ue santa coloma$", 0, 9999, "UE Santa Coloma"),
    (r"^(charlot |don denis |fustes del pas |gestions jr )?(ce )?principat( inter tra)?$|^principal$", 0, 9999, "Principat"),
    (r"^(gran valira )?(fc )?encamp( dicoansa| d)?$", 0, 9999, "Encamp"),
    (r"^(matecosa |e |elements )?(u ?e ?)?sant julia$", 0, 9999, "Sant Julià"),
    (r"^(construccions modernes|construccions m|constr modernes|constr modern|constr ?m|cm)( inter)?( club)?( d ?escaldes| escaldes)?$|"
     r"^inter( club)?( d ?escaldes| escaldes)?$|^construccions( mod)?$", 0, 9999, "Inter Club d'Escaldes"),
    (r"^atletic( club| ce)?( d ?escaldes)?$", 2004, 9999, "Atlètic Club d'Escaldes"),
    (r"^(s |sporting )?engordany$|^sporting club d ?engordany$", 0, 1997, "Sporting Club d'Escaldes"),
    (r"^sporting( club)?( d ?escaldes| escaldes)?$", 1998, 9999, "Sporting Club d'Escaldes"),
    (r"^(ue )?engordany$", 1998, 9999, "Engordany"),
    (r"^(constr la posa )?(fc )?lusitan[so]s?( la posa)?$", 0, 9999, "Lusitanos"),
    (r"^(const buiques )?(fc )?r[a]?nger ?s( fc)?( pizzeria venecia)?( venecia)?$", 0, 9999, "Rànger's"),
    (r"^constel ?lacio( esportiva)?$|^constelacio( esportiva)?$", 0, 9999, "Constel·lació Esportiva"),
    (r"^(fc )?ordino$", 0, 9999, "Ordino"),
    (r"^(ce )?carroi$", 0, 9999, "Carroi"),
    (r"^(fc )?penya( encarnada)?( d ?andorra)?$", 0, 9999, "Penya Encarnada d'Andorra"),
    (r"^(fc )?pas de la casa$", 0, 9999, "Pas de la Casa"),
    (r"^(cf )?esperanca( d ?andorra)?$", 0, 9999, "Esperança d'Andorra"),
    (r"^(cf )?atletic america$", 0, 9999, "Atlètic Amèrica"),
    (r"^(ce )?jenlai$", 0, 9999, "Jenlai"),
    (r"^(fs )?la massana$", 2005, 9999, "La Massana"),
    (r"^(se |fc |bar la fira d ?andorra fc )?casa (estrella )?(del )?benfica$|^benfica$", 0, 9999,
     "Casa Estrella del Benfica"),
    (r"^(ue )?extremenya$|^(francfurt |frankfurt |fc |ce )?cerni$|^francfurt$|^francgurt cerni$", 0, 9999, "Extremenya"),
    (r"^(deportivo|deportiva|dep) (la )?massana$|^(la )?massana$|^magatzems lima$", 0, 2004, "Deportivo La Massana"),
    (r"^(fc )?(montanb)?aldosa$", 0, 9999, "Aldosa"),
    (r"^(ce |cava )?benito$", 0, 9999, "Benito"),
    (r"^(fc )?engolasters$|^joieries aurum$", 0, 9999, "Engolasters"),
    (r"^(ue )?les bons$", 0, 9999, "Les Bons"),
    (r"^gimnastic( valira)?$|^(gimn )?valira$|^assegurances doval$", 0, 9999, "Gimnàstic Valira"),
    (r"^spordany( juvenil)?$", 0, 9999, "Spordany Juvenil"),
    (r"^(costr|constr|construccions) emprim$", 0, 9999, "Construccions Emprim"),
    (r"^veterans( d ?andorra)?$|^fc andorra$", 1996, 1997, "Veterans d'Andorra"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def _ano(t: str | None) -> int | None:
    return int(t[:4]) if t and t[:4].isdigit() else None


def por_temporada(c: str | None, t: str | None) -> str | None:
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ´.·]", " ", s or "")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE and a != "FC Andorra"})
_PADROES = [(re.compile(p), a, b, c) for p, a, b, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return LINKS.get(a, a if a in CLUBES else None)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    ano = _ano(temporada)
    # (primeiro os padrões com faixa de temporadas: "Engordany" é o Sporting até 1997/98)
    c = next((y for pp, a, b, y in _PADROES if (a, b) != (0, 9999) and ano is not None and a <= ano <= b
              and pp.search(n)), None)
    c = c or _INDICE.get(n)
    if c is None:
        for pp, a, b, y in _PADROES:
            if (ano is None or a <= ano <= b) and pp.search(n):
                c = y
                break
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return EXIBICAO.get(chave_clube, chave_clube)
