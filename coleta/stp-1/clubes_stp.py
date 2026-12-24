"""Identidade dos clubes de São Tomé e Príncipe: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Vitória Riboque", "Sporting Praia Cruz", "UDRA").
- A RSSSF põe a ilha entre colchetes ou parênteses depois do nome ("Inter Bom-Bom [São Tomé]", "Operários (Príncipe)");
  o ler_rsssf troca os colchetes por parênteses e o clube() tira os parênteses do fim quando a regra não os usa. A região
  é a ilha (São Tomé ou Príncipe).
- Os que mudaram de nome ou têm vários nomes são um só (decisão 9 do escopo, opção A; a lista da RSSSF soma os títulos
  sob um nome só):
  - GD Sundy = Futebol Clube Sundy (1978/79, 1979/80) = Grupo Desportivo da Roça Sundy = Desportivo (de) Sundy = FC
    Sundy ("NB: FC Sundy aka Desportivo da Roça Sundy", 2009/10) = Sundy Futebol Clube;
  - FC Porto Real = Futebol Clube Porto Real = Desportivo Porto Real = Desportivo Porto Real Nova Geração (2014, o
    campeão de Príncipe; a lista chama esse mesmo vice de "FC Porto Real");
  - Sport Operário e Benfica = Os Operários = Grupo Desportivo "Os Operários" = Operários (do Príncipe) = Operário =
    Desportivo Operários (a lista soma os 6 títulos, de 1989/90 a 2025, sob "Sport Operário e Benfica");
  - Andorinha SC = Andorinha Sport Club = Andorinhas Sport Clube (o campeão de 1983/84 na lista; Ponta Mina);
  - Bairros Unidos FC = Bairros Unidos FC (Caixão Grande) = Caixão Grande (a Wikipédia en, 1996);
  - Desportivo 6 de Setembro = Desportivo Militar 6 de Setembro (1987/88, 2026) = 6 de Setembro;
  - Agrosport = Agrosport (Monte-Café) = Agro-Sport = Monte Café (o nome do ogol);
  - Inter Bombom = Inter FC de Bombom = Inter Bom-Bom = Inter FC (Bom Bom);
  - UDRA = União Desportiva Rei Amador; UDESCAI = União Desportiva Sardinha (e) Caça de Água Izé; UDAPB = União
    Desportiva Aeroporto, Picão e Belo Monte.
- O "Grupo Desportivo dos Operários" de São Tomé (a liga da ilha de São Tomé em 1981/82 e 1983/84) é outro clube que o
  Sport Operário e Benfica de Príncipe; não joga a fase nacional.
- Nomes do ogol: "Sp. Praia Cruz", "Sp. do Príncipe", "Monte Café" (o Agrosport), "Operários", "GD 1º de Maio",
  "6 De Setembro".
- Nomes que outro pacote já usa para outro clube ganham uma forma distinta: "CD Guadalupe" (o Guadalupe da Costa Rica,
  crc-1), "Santana FC" (o Santana do Amapá, bra-ap-1), "Desportivo 1º de Maio" (o 1º de Maio de Angola, ang-1).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

# (cidade, ilha)
STO = ("São Tomé", "São Tomé")
SAN = ("Santo António", "Príncipe")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são de São Tomé e Príncipe
PAIS: dict[str, str] = {}

# ilha no fim da chave, opcional
_I = r"(?: (?:sao tome|s tome|principe))?"

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------------------- São Tomé
    ("Vitória Riboque", rf"(?:vitoria(?: futebol club[e]?| fc)?(?: d[eo])? riboque(?: futebol clube)?|vitoria fc riboque|"
                        rf"v riboque|vitoria(?: fc)?|riboque){_I}$", STO, 1900, 2100),
    ("Sporting Praia Cruz", rf"(?:sporting(?: club[e]?)?(?: d[ae])? (?:praia|p) ?cruz|sc praia cruz|sporting pc|"
                            rf"praia cruz|sporting club praia cruz|sp praia cruz){_I}$", STO, 1900, 2100),
    ("CD Guadalupe", rf"(?:clube desportivo(?: de)? guadalupe|cd(?: de)? guadalupe|desportivo(?: de)? guadalupe|"
                     rf"desp guadalupe|gd guadalupe|guadalupe){_I}$", ("Guadalupe", "São Tomé"), 1900, 2100),
    ("Andorinha SC", rf"(?:andorinhas?(?: sport club[e]?| sc)?(?: ponta mina)?){_I}$", ("Ponta Mina", "São Tomé"),
     1900, 2100),
    ("Desportivo 6 de Setembro", rf"(?:desportivo militar 6 de setembro|desportivo 6 de setembro|desp 6 setembro|"
                                 rf"6 de setembro(?: praia)?|6 setembro){_I}$", STO, 1900, 2100),
    ("Santana FC", rf"(?:santana(?: futebol clube| fc)?){_I}$", ("Santana", "São Tomé"), 1900, 2100),
    ("Inter Bombom", rf"(?:inter(?: fc)?(?: de)? bom ?bom|inter fc bom bom){_I}$", ("Bombom", "São Tomé"), 1900, 2100),
    ("Bairros Unidos FC", rf"(?:bairros unidos(?: futebol clube| fc)?(?: caixao grande)?|caixao grande(?: football club)?)"
                          rf"{_I}$", ("Caixão Grande", "São Tomé"), 1900, 2100),
    ("UDESCAI", rf"(?:udescai|uniao desportiva sardinha(?: e)? caca de agua ize){_I}$", ("Água Izé", "São Tomé"),
     1900, 2100),
    ("UDRA", rf"(?:udra(?: uniao desportiva rei amador)?|uniao desportiva rei amador|rei amador){_I}$",
     ("São João dos Angolares", "São Tomé"), 1900, 2100),
    ("Agrosport", rf"(?:agro ?sport(?: monte cafe)?|monte cafe){_I}$", ("Monte Café", "São Tomé"), 1900, 2100),
    # ------------------------------------------------------------------------------------------------- Príncipe
    ("GD Sundy", rf"(?:(?:grupo desportivo|gd|fc|futebol clube|desportivo)(?: da roca| de| da)? sundy|sundy(?: futebol clube"
                 rf"| fc)?){_I}$", ("Sundy", "Príncipe"), 1900, 2100),
    ("FC Porto Real", rf"(?:(?:futebol clube|fc|desportivo) porto real(?: nova geracao)?|porto real){_I}$",
     ("Porto Real", "Príncipe"), 1900, 2100),
    ("Sport Operário e Benfica", rf"(?:sport operario e benfica|(?:grupo desportivo |gd |desportivo )?(?:os )?operarios?"
                                 rf"(?: do principe)?){_I}$", SAN, 1900, 2100),
    ("Sporting do Príncipe", rf"(?:sporting(?: clube| club)?(?: do)? principe|sc principe|sp do principe){_I}$", SAN, 1900, 2100),
    ("Desportivo 1º de Maio", rf"(?:(?:clube )?desportivo 1 ?o de maio|desportivo primeiro de maio|(?:gd )?1 ?o de maio)"
                              rf"{_I}$", ("Nova Estrela", "Príncipe"), 1900, 2100),
    ("UDAPB", rf"(?:udapb|uniao desportiva(?: do)? aeroporto picao(?: paciencia)? e belo ?monte){_I}$",
     ("Picão", "Príncipe"), 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). Os parênteses do fim
    (a cidade e a ilha: "Bairros Unidos FC (Caixão Grande) (São Tomé)") valem primeiro como parte do nome; sem regra
    assim, saem."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    return _regra(chave(nome), ano)
