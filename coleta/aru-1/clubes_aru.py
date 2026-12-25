"""Identidade dos clubes da 1ª divisão de Aruba: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesa/arubachamp.html, em data/coleta/aru-1/rsssf/: "Number of Wins" dá o nome e o bairro de cada campeão) e as tabelas
das páginas de 2003/04 em diante, que trazem o nome completo e o bairro ("SV Britannia [Piedra Plat, Paradera]"):
- Racing Club Aruba (Solito, Oranjestad) = R.C.A. = RCA = RCA Solito = SV Racing Club Aruba (a lista: "R.C.A. = Racing Club
  Aruba"); o Arsenal de 1947 a 1953/54 entrou no R.C.A. em 1954 ("as Arsenal merged into R.C.A. before the start of the new
  season"): fica como clube à parte, Arsenal (Aruba);
- Deportivo Nacional (Palm Beach, Noord) = Nacional = Dep. Nacional = Deportivo Nacionaal = Nacionaal (não é o Nacional do
  Uruguai);
- Estrella (Papilon, Santa Cruz) = SV Estrella = Estrella Santa Cruz = Santa Cruz Estrella = "Estrellas" (2008/09, num jogo
  de Nacional; o Estrellas de Bonaire não joga em Aruba);
- Juventud Tanki Leendert = Juventud TL = JTL = J.T.L. = Juv TL = Tanki Leendert (1999 a 2001);
- Independiente Caravel (Angochi, Santa Cruz) = Caravel = Caraval = Indep. Caravel = Deportivo Independiente Caravel =
  "Independiente Corovel" (1999, erro de digitação); o Independiente Porto Caravel (2018/19 em diante, fusão do FC Porto com o
  Independiente Caravel) fica à parte, e "Caravel" sozinho de 2018 em diante é ele;
- Riverplate (Madiki, Oranjestad) = River Plate (2008/09) = SV Riverplate; Sportboys = Sport Boys = SV Sportboys; Bubali = Bubali
  S.C.; Tropical = Tropical S.C.; Brazil Juniors = Brazil Jrs.; Aruba Juniors = Aruba Jrs.; San Nicolas Juniors = San Nicolaas
  Juniors = San Nicolas Jrs.; CD Rooi Afo = C.D.R.A.; San Luis Deportivo = San Luis Dep.; Atletico Santa Fe = Santa Fe; SC
  United = United; Atlantico Deportivo = Atlantico; Lasalle = La Salle (1964/65; o mesmo nome, presumido); Lago FC (1930/31) =
  Lago (1933/34; não é o futebol da refinaria de Lago);
- separados por falta de fonte que os ligue: Jong San Nicolas (1990, 1991) e San Nicolas Juniors; FC San Nicolas ("San
  Nicolas", 2014/15 e 2015/16) e os dois; o Arsenal de 1990 e 1991 (SV Arsenal) e o Arsenal que entrou no R.C.A. em 1954;
- homônimo de clube do banco leva o país: Estrella, Deportivo Nacional, Hollandia, Trappers, Republiek, Jong Holland,
  Volharding, Velocitas, Atomic, Lasalle, Universal, Estudiantes, Sporting e os dois Arsenal (Aruba); e, pela D-35 (nome
  único sem acento, caixa, pontuação e espaço; ARU1-003, revisão de 24/12), Riverplate (= River Plate da Argentina), Sportboys
  (= Sport Boys do Peru) e Pan Am (= Panam de Saint-Martin) (Aruba); os de Curaçao e Bonaire
  com o mesmo nome (Hollandia, Trappers, Republiek, Jong Holland, Volharding, Velocitas) são outros clubes.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "ARU")   # noqa: E731
_P = " (Aruba)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Racing Club Aruba": _N("Oranjestad"), "Dakota": _N("Oranjestad"), "Estrella" + _P: _N("Santa Cruz"),
    "Britannia": _N("Paradera"), "Deportivo Nacional" + _P: _N("Noord"), "Aruba Juniors": _N("Oranjestad"),
    "Hollandia" + _P: _N("Oranjestad"), "Riverplate" + _P: _N("Oranjestad"), "Bubali": _N("Noord"), "La Fama": _N("Savaneta"),
    "Lago FC": _N(), "San Luis Deportivo": _N("Savaneta"), "S.C.A.": _N(), "San Nicolas Juniors": _N("San Nicolaas"),
    "Trappers" + _P: _N(), "Tropical": _N("Tanki Leendert"), "Jong Aruba": _N("Noord"), "Sportboys" + _P: _N("Santa Cruz"),
    "Juventud Tanki Leendert": _N("Noord"), "Independiente Caravel": _N("Santa Cruz"),
    "Independiente Porto Caravel": _N("Santa Cruz"), "Brazil Juniors": _N(), "CD Rooi Afo": _N("Paradera"),
    "Arsenal" + _P: _N(), "SV Arsenal" + _P: _N(), "Volharding" + _P: _N(), "Jong Holland" + _P: _N(),
    "Velocitas" + _P: _N(), "Valeria": _N(), "Republiek" + _P: _N(), "Standard (Aruba)": _N(), "Pan Am" + _P: _N(),
    "Atomic" + _P: _N(), "Lasalle" + _P: _N(), "R.C.N.": _N(), "Jong Santa Cruz": _N("Santa Cruz"),
    "Juventud Millonarios": _N(), "Atlantico Deportivo": _N(), "Universal" + _P: _N(), "Jong San Nicolas": _N("San Nicolaas"),
    "Estudiantes" + _P: _N(), "Caiquetio": _N(), "Sporting" + _P: _N("Paradera"), "FC San Nicolas": _N("San Nicolaas"),
    "Atletico Santa Fe": _N(), "SC United": _N(), "Unistars": _N(), "Real Koyari": _N(), "Trupial": _N(),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(sv )?(r ?c ?a|racing club aruba)( solito)?( oranjestad)?", "Racing Club Aruba", 1900, 2100),
    (r"(sv )?dakota( oranjestad)?", "Dakota", 1900, 2100),
    (r"(sv )?(santa cruz )?estrellas?( santa cruz)?", "Estrella" + _P, 1900, 2100),
    (r"(sv )?brit?tann?ia", "Britannia", 1900, 2100),
    (r"(sv )?((dep|deportivo) )?nacion(a|aa)l( noord)?", "Deportivo Nacional" + _P, 1900, 2100),
    (r"aruba (juniors|jrs)", "Aruba Juniors", 1900, 2100), (r"hollandia", "Hollandia" + _P, 1900, 2100),
    (r"(sv )?(madiki )?river ?plate( oranjestad)?", "Riverplate" + _P, 1900, 2100),
    (r"(sv )?bubali( s ?c| sv)?", "Bubali", 1900, 2100), (r"(sv )?la fama", "La Fama", 1900, 2100),
    (r"lago( fc)?", "Lago FC", 1900, 2100), (r"san luis( dep| deportivo)?|sld", "San Luis Deportivo", 1900, 2100),
    (r"s ?c ?a", "S.C.A.", 1900, 2100),
    (r"san nicola+s (juniors|jrs|jr|j)", "San Nicolas Juniors", 1900, 2100), (r"trappers", "Trappers" + _P, 1900, 2100),
    (r"tropica+l( s ?c)?", "Tropical", 1900, 2100), (r"(sv )?jong aruba", "Jong Aruba", 1900, 2100),
    (r"(sv )?sport ?boys", "Sportboys" + _P, 1900, 2100),
    (r"(sv )?(juventud |juv )?(tanki leendert|tl)|j ?t ?l", "Juventud Tanki Leendert", 1900, 2100),
    (r"(sv )?independiente porto caravel", "Independiente Porto Caravel", 1900, 2100),
    (r"(sv )?((deportivo )?(independiente|indep) )?(caravel|caraval|corovel)", "Independiente Porto Caravel", 2018, 2100),
    (r"(sv )?((deportivo )?(independiente|indep) )?(caravel|caraval|corovel)", "Independiente Caravel", 1900, 2017),
    (r"(sv )?brazil (juniors|jrs)", "Brazil Juniors", 1900, 2100),
    (r"(sv )?(c ?d ?r ?a|cd rooi afo|c d rooi afo)", "CD Rooi Afo", 1900, 2100),
    (r"arsenal", "Arsenal" + _P, 1900, 1960), (r"(sv )?arsenal", "SV Arsenal" + _P, 1961, 2100),
    (r"volharding", "Volharding" + _P, 1900, 2100), (r"jong holland", "Jong Holland" + _P, 1900, 2100),
    (r"velocitas", "Velocitas" + _P, 1900, 2100), (r"valeria", "Valeria", 1900, 2100),
    (r"republiek", "Republiek" + _P, 1900, 2100), (r"standard", "Standard (Aruba)", 1900, 2100),
    (r"pan ?am( sa)?", "Pan Am" + _P, 1900, 2100), (r"atomic", "Atomic" + _P, 1900, 2100),
    (r"la ?salle", "Lasalle" + _P, 1900, 2100), (r"r ?c ?n", "R.C.N.", 1900, 2100),
    (r"jong santa cruz", "Jong Santa Cruz", 1900, 2100), (r"juv(entud)? millonarios", "Juventud Millonarios", 1900, 2100),
    (r"atlantico( deportivo)?", "Atlantico Deportivo", 1900, 2100), (r"universal", "Universal" + _P, 1900, 2100),
    (r"jong san nicola+s", "Jong San Nicolas", 1900, 2100), (r"(sv )?estudiantes", "Estudiantes" + _P, 1900, 2100),
    (r"(sv )?caiquetio", "Caiquetio", 1900, 2100), (r"(sv )?sporting", "Sporting" + _P, 1900, 2100),
    (r"(fc )?san nicola+s", "FC San Nicolas", 2008, 2100),
    (r"(sv )?(atletico )?santa fe", "Atletico Santa Fe", 1900, 2100), (r"(sc )?united", "SC United", 2015, 2100),
    (r"(sv )?unistars", "Unistars", 1900, 2100), (r"(sv )?real koyari", "Real Koyari", 1900, 2100),
    (r"trupia+l", "Trupial", 1900, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]|^-\.")   # bairro ou dúvida entre parênteses; "-." de clube sem posição na tabela


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
