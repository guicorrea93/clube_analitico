"""Identidade dos clubes da 1ª divisão de Sint Maarten (lado holandês de São Martinho): cada grafia -> nome de exibição único
no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 23/12/2026 com a lista de campeões da RSSSF
(tabless/stmaartenchamp.html, em data/coleta/sxm-1/rsssf/) e as tabelas das páginas de temporada, que trazem o nome
completo ("Flames United SC", "FC Soualiga") e as notas ("[Politie Sport Vereniging]", "[aka Hot Spurs]"):
- PSV (Sint Maarten) = P.S.V. (Politie Sport Vereniging, campeão de 1975/76; não é o PSV de Eindhoven, ned-1);
- S.A.S. = "S.A.S. (Simpsonbay)"; Antillian Racing Club = A.R.C. (o nome da smn-1; jogou a liga de Saint-Martin de 1970 a pelo menos 1973,
  "hosting their matches in Cul de Sac", stmaartenchamp: a cidade é Cul de Sac, como na smn-1; SXM1-002);
  Shell (de Cul de Sac, como na smn-1) e Ennia (nomes de empresa: não juntar com clubes de mesmo nome das ilhas ABC) levam o
  país no nome;
- Flamingo (Saint-Martin): clube do lado francês que jogou a liga de 1975/76 (nota da página: "Flamingo were a club from
  Saint-Martin"); país SMN; não é o Flamingo de Bonaire (1956, na lista); fica à parte de um "Flamingo" da liga de
  Saint-Martin (smn-1, 2020/21) por falta de fonte que os ligue (45 anos de distância);
- C&D Connection = C&D = C&D FC Connection (campeão de 2005, 2005/06 e 2018/19); D&P Connection = D&P Connection FC é
  outro clube (campeão de 2006/07);
- Flames United = Flames United SC (Philipsburg); SCSA Eagles = scsa Eagles (social cultural sport association);
- Hot Spurs (Sint Maarten) = Hot Spurs = Hottspurs = Hott Spurs = FC Hott Spurs = "Veendam/Hot Spurs A" (2018/19, "aka Hot
  Spurs"; nos jogos "Veendam/Spurs A"); leva o país porque, sem espaço e caixa (D-35), é igual ao "Hotspurs" de Gana (gha-1,
  no banco), como o "Hotspurs (São Vicente)" da vin-1 (SXM1-001, revisão de 24/12); Veendam (Sint Maarten) = Veendam FC = "Veendam/Hot Spurs B" (2018/19, "aka Veendam"; "Veendam/Spurs
  B"): os dois times da parceria de 2018/19 ficam cada um com o seu clube, como a página diz;
- United Super Stars = United Super Stars FC = United Superstars (o "[N]" de 2024/25 é a volta à liga, o mesmo nome);
- 758 Boyz = 758 Boys; Oualichi = Oualichi SA; Soualiga = FC Soualiga; Young Strikers = Young Strikers FC; Reggae Lions =
  Reggae Lions FC; Funmakers (Sint Maarten) = Funmakers FC; Belvedere (Sint Maarten) = Belvedere FC; SXM Crew;
- NAGICO (National General Insurance Corporation): o vice de 2005/06 (a final da página);
- homônimo de clube do banco leva o país: PSV, Victory Boys (o de Curaçao, cuw-1), Veendam (ned-1 e cuw-1), Funmakers
  (sur-1), Belvedere (uru-1); Shell e Ennia também, por serem nomes de empresa.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "SXM")   # noqa: E731
_P = " (Sint Maarten)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "PSV" + _P: _N(), "S.A.S.": _N("Simpson Bay"), "Antillian Racing Club": _N("Cul de Sac"), "Shell" + _P: _N("Cul de Sac"), "Ennia" + _P: _N(),
    "Organized Youth": _N(), "Flamingo (Saint-Martin)": (None, None, "SMN"),
    "Victory Boys" + _P: _N(), "C&D Connection": _N(), "D&P Connection": _N("Philipsburg"), "NAGICO": _N(),
    "Flames United": _N("Philipsburg"), "Reggae Lions": _N(), "Funmakers" + _P: _N(), "Young Strikers": _N(),
    "Soualiga": _N(), "United Super Stars": _N(), "Hot Spurs" + _P: _N(), "Veendam" + _P: _N(), "758 Boyz": _N(),
    "Oualichi": _N(), "SCSA Eagles": _N(), "SXM Crew": _N(), "Belvedere" + _P: _N(),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"p ?s ?v", "PSV" + _P, 1900, 2100), (r"s ?a ?s", "S.A.S.", 1900, 2100), (r"a ?r ?c|antillian racing club", "Antillian Racing Club", 1900, 2100),
    (r"shell", "Shell" + _P, 1900, 2100), (r"ennia", "Ennia" + _P, 1900, 2100),
    (r"organi[sz]ed youth", "Organized Youth", 1900, 2100), (r"flamingo", "Flamingo (Saint-Martin)", 1900, 2100),
    (r"victory boys", "Victory Boys" + _P, 1900, 2100),
    (r"c ?d( fc)? connection|c ?d", "C&D Connection", 1900, 2100),
    (r"d ?p connection( fc)?", "D&P Connection", 1900, 2100), (r"nagico", "NAGICO", 1900, 2100),
    (r"flames united( sc)?|flames", "Flames United", 1900, 2100), (r"reggae lions( fc)?", "Reggae Lions", 1900, 2100),
    (r"funmakers( fc)?", "Funmakers" + _P, 1900, 2100), (r"young strikers( fc)?", "Young Strikers", 1900, 2100),
    (r"(fc )?soualiga", "Soualiga", 1900, 2100), (r"united super ?stars( fc)?", "United Super Stars", 1900, 2100),
    (r"veendam (hot )?spurs a", "Hot Spurs" + _P, 1900, 2100), (r"veendam (hot )?spurs b", "Veendam" + _P, 1900, 2100),
    (r"(fc )?hot+ ?spurs", "Hot Spurs" + _P, 1900, 2100), (r"veendam( fc)?", "Veendam" + _P, 1900, 2100),
    (r"758 boy[sz]", "758 Boyz", 1900, 2100), (r"oualichi( sa)?", "Oualichi", 1900, 2100),
    (r"scsa eagles", "SCSA Eagles", 1900, 2100), (r"sxm crew", "SXM Crew", 1900, 2100),
    (r"belvedere( fc)?", "Belvedere" + _P, 1900, 2100),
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
