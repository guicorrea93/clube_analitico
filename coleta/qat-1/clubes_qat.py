"""Identidade dos clubes da liga do Catar: cada grafia de cada fonte (RSSSF, ogol) aponta para um clube.

Nome de exibição: o nome atual do clube, na grafia da Wikipédia em inglês, com hífen (Al-Sadd, Al-Gharafa, Al-Wakrah);
homônimo de clube de outro país leva a cidade (Al-Ahli de Doha, Al-Arabi de Doha, Al-Oruba de Doha; regra dos nomes
árabes, coleta/comum-asia/COMECE-AQUI.md, seção 5).

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; a fusão só continua um clube quando o novo
fica com a história dele). Decisões do escopo (Guilherme, 02/12/2026): Al-Duhail = Lekhwiya = Al-Shorta (Lekhwiya em
2009, Al-Duhail em 2017 com o El Jaish, que fica separado); Al-Esteqlal = Qatar SC (1981); Al-Ittihad = Al-Gharafa
(2004). Do agente, pelos artigos dos clubes na Wikipédia em inglês (data/coleta/qat-1/wikipedia/clubes/, consulta de
15/12/2026):
- Al-Khor = Al-Taawun ("known as Al-Taawun" de 1964 até a troca de nome; a RSSSF escreve "Al Taawon [Khor]" em 1998/99);
- Al-Markhiya = Al-Ittifaq ("founded in 1995 as Al-Ittifaq, but was renamed to Al-Markhiya in 2004"; RSSSF 2002/03:
  "Al-Ittifaq [Markheya]");
- Al-Oruba ≠ Qatar SC (decisão do Guilherme de 15/12/2026, D-29 a): em 1972 o Al-Oruba e o Al-Nasour se juntaram
  num clube novo, o Al-Esteqlal, que não ficou com a história de nenhum dos dois (a RSSSF conta os 5 títulos não
  oficiais do Al-Oruba à parte dos do Qatar SC; a Wikipédia en, "Qatar Stars League", os dá ao Qatar SC).
  Confirmado em 24/12/2026 pela lista de fundações da RSSSF (tablesq/qatfound.html): o Al-Nasour "later renamed
  Al-Sharar and Nadi Qatar (Qatar SC); merged with Al-Orouba to form Al-Esteqlal in 1972", e o Al-Esteqlal
  "reverted to name of Qatar SC in 1981" (a linha que segue é a do Al-Nasour); o artigo en do Al-Oruba dá
  "dissolved 1972";
- Al-Maref: desfeito em 1966/67 (RSSSF qatchamp).
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, município)
CLUBES: dict[str, tuple[str, str]] = {
    "Al-Sadd": ("Doha", "Doha"),
    "Al-Rayyan": ("Al Rayyan", "Al Rayyan"),
    "Al-Arabi de Doha": ("Doha", "Doha"),
    "Al-Ahli de Doha": ("Doha", "Doha"),
    "Al-Gharafa": ("Al Rayyan", "Al Rayyan"),
    "Al-Wakrah": ("Al Wakrah", "Al Wakrah"),
    "Al-Khor": ("Al Khor", "Al Khor"),
    "Qatar SC": ("Doha", "Doha"),
    "Al-Duhail": ("Doha", "Doha"),
    "El Jaish": ("Doha", "Doha"),
    "Al-Sailiya": ("Doha", "Doha"),
    "Al-Kharaitiyat": ("Al Kharaitiyat", "Umm Salal"),
    "Umm Salal": ("Umm Salal", "Umm Salal"),
    "Al-Shamal": ("Madinat ash Shamal", "Al Shamal"),
    "Al-Shahania": ("Al-Shahaniya", "Al-Shahaniya"),
    "Al-Markhiya": ("Doha", "Doha"),
    "Muaither": ("Muaither", "Al Rayyan"),
    "Al-Mesaimeer": ("Mesaimeer", "Doha"),
    "Al-Oruba de Doha": ("Doha", "Doha"),
    "Al-Maref": ("Doha", "Doha"),
}

# (expressão sobre a chave da grafia, clube); a chave é sem acento, minúscula, sem "al"/"el" na frente
REGRAS: list[tuple[str, str]] = [
    (r"^(sadd?|saad)$", "Al-Sadd"),
    (r"^rayyan$", "Al-Rayyan"),
    (r"^arabi( sc)?$", "Al-Arabi de Doha"),
    (r"^ahl[iy]$", "Al-Ahli de Doha"),
    (r"^(gharr?afa|ittihad)$", "Al-Gharafa"),
    (r"^wakrah?$", "Al-Wakrah"),
    (r"^(khor|taaw[ou]n)$", "Al-Khor"),
    (r"^(qatar( sc| fc)?|esteqlal)$", "Qatar SC"),
    (r"^(duhail|lekhwiya)$", "Al-Duhail"),
    (r"^jaish( sc)?$", "El Jaish"),
    (r"^(s[ae]?iliya|sailiya)$", "Al-Sailiya"),
    (r"^(khritiyat|kharaitiyat)$", "Al-Kharaitiyat"),
    (r"^umm salal$", "Umm Salal"),
    (r"^shamal$", "Al-Shamal"),
    (r"^shahaniy?a$", "Al-Shahania"),
    (r"^(markh[ei]y[ia]|ittifaq)$", "Al-Markhiya"),
    (r"^(maitheer|muaither)( sc)?$", "Muaither"),
    (r"^(mseimeer|mesaimeer)$", "Al-Mesaimeer"),
    (r"^or[uo]ba$", "Al-Oruba de Doha"),
    (r"^maref$", "Al-Maref"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"[-().'/]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"^(al|el) ", "", s)


def clube(nome: str, fim: int | None = None) -> str | None:
    """Nome de exibição da grafia `nome` (`fim`, o ano em que a temporada termina, fica pela interface dos outros países)."""
    k = chave(nome)
    return next((c for rx, c in REGRAS if re.search(rx, k)), None)
