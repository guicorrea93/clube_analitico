"""Identidade dos clubes sudaneses: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- nomes árabes com hífen (combinado com o agente da Ásia); o nome puro fica com o clube mais conhecido no Brasil:
  "Al-Hilal" já é o saudita, então o de Omdurman é "Al-Hilal de Omdurman"; "Al-Merreikh" é o de Omdurman (o único
  conhecido); os outros Hilal, Merreikh e Ahli levam a cidade ("Al-Ahli de Cartum", "Al-Merreikh de Kosti");
- as páginas abreviam pela cidade ("Hilal O", "Hilal PS", "Merreikh Ko", "Ahli WM"): cada abreviação na regra do clube;
- o mesmo clube com outro nome, na mesma cidade, é um só, com o nome atual:
  - Al-Khartoum = Khartoum-3 (Cartum); Al-Hilal de Port Sudan = Al-Hilal Al-Sahel; Al-Merreikh de Port Sudan = Merreikh
    Al-Thagher; Al-Merreikh de El Obeid = Al-Merreikh Abyadh; Al-Nil de Hasahisa = Al-Nil de Wad Medani (o "El Neel"
    da Gezira); Al-Merghani = Al-Mirghani (Kassala);
- Hay Al-Arab: um clube só (Port Sudan); as tabelas de 2008 a 2011 o dão como "(Omdurman)" (a conferir);
- "Ahli" sozinho em 2006 é o de Atbara (o único na tabela);
- os times B de 2026 ("Al-Hilal II", "Al-Merreikh II") são clubes à parte.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

OMD = ("Omdurman", "Cartum")
KHA = ("Cartum", "Cartum")
PS = ("Port Sudan", "Mar Vermelho")
ATB = ("Atbara", "Nilo")
WM = ("Wad Medani", "Gezira")
KAS = ("Kassala", "Kassala")

# nome de exibição -> regex (sobre a chave do nome, sem a cidade do fim entre parênteses), cidade e região, anos
_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("Al-Hilal de Omdurman II", r"(al )?hilal (ii( omdurman)?|om ii)$", OMD, 1900, 2100),
    ("Al-Merreikh II", r"(al )?m[ei]rr?[ei]+kh (ii( omdurman)?|om ii)$", OMD, 1900, 2100),
    ("Al-Hilal de Port Sudan", r"(al )?hilal( al sahel)?( p| ps| port so?ud[ao]n)$|(al )?hilal al sahel$", PS, 1900, 2100),
    ("Al-Hilal de Kaduqli", r"(al )?hilal (kd|kaduqli)$", ("Kaduqli", "Cordofão do Sul"), 1900, 2100),
    ("Al-Hilal de Kaduqli", r"(al )?hilal k$", ("Kaduqli", "Cordofão do Sul"), 2008, 2016),
    ("Al-Hilal de Karima", r"(al )?hilal (ka|karima)$", ("Karima", "Norte"), 1900, 2100),
    ("Al-Hilal de Al-Fasher", r"(al )?hilal (f|fa|al fasher)$", ("Al-Fasher", "Darfur do Norte"), 1900, 2100),
    ("Al-Hilal de El Obeid", r"(al )?hilal (ob|obayed)$", ("El Obeid", "Cordofão do Norte"), 1900, 2100),
    ("Al-Hilal de Hasahisa", r"(al )?hilal (h|hasahisa)$", ("Hasahisa", "Gezira"), 1900, 2100),
    ("Al-Hilal de Al-Manaqil", r"(al )?hilal (mq|al manaqil)$", ("Al-Manaqil", "Gezira"), 1900, 2100),
    ("Al-Hilal de Omdurman", r"(al )?hilal( o| om| omdurman)?$", OMD, 1900, 2100),
    ("Al-Merreikh de Port Sudan", r"(al )?m[ei]rr?[ei]+kh( p| ps| port sudan| al thagher| t)$", PS, 1900, 2100),
    ("Al-Merreikh de El Obeid", r"(al )?m[ei]rr?[ei]+kh( a| abyadh| ob| obayed)$", ("El Obeid", "Cordofão do Norte"), 1900,
     2100),
    ("Al-Merreikh de Hasahisa", r"(al )?m[ei]rr?[ei]+kh( h| hasahisa)$", ("Hasahisa", "Gezira"), 1900, 2100),
    ("Al-Merreikh de Al-Fasher", r"(al )?m[ei]rr?[ei]+kh( f| fa| al fasher)$", ("Al-Fasher", "Darfur do Norte"), 1900, 2100),
    ("Al-Merreikh de Kosti", r"(al )?m[ei]rr?[ei]+kh( k| ko| kosti)$", ("Kosti", "Nilo Branco"), 1900, 2100),
    ("Al-Merreikh de Nyala", r"(al )?m[ei]rr?[ei]+kh( n| ny| nyala)$", ("Nyala", "Darfur do Sul"), 1900, 2100),
    ("Al-Merreikh", r"(al )?m[ei]rr?[ei]+kh( o| om| omdurman)?$", OMD, 1900, 2100),
    ("Al-Ahli de Cartum", r"(al )?ahl[iy]( k| kh| khartoum)$", KHA, 1900, 2100),
    ("Al-Ahli de Wad Medani", r"(al )?ahl[iy]( w| wm| wad m[ae]dani)$", WM, 1900, 2100),
    ("Al-Ahli de Atbara", r"(al )?ahl[iy]( a| at| atbara)$", ATB, 1900, 2100),
    ("Al-Ahli de Atbara", r"(al )?ahl[iy]$", ATB, 2006, 2006),
    ("Al-Ahli de Shendi", r"(al )?ahl[iy]( s| sh| shandi)$", ("Shendi", "Nilo"), 1900, 2100),
    ("Al-Ahli de Merowe", r"(al )?ahl[iy]( m| mw| merowe)$", ("Merowe", "Norte"), 1900, 2100),
    ("Al-Ittihad de Wad Medani", r"(al )?ittihad( wm| wad m[ae]dani)?$", WM, 1900, 2100),
    ("Al-Amal de Atbara", r"(al )?amal( atbara)?$", ATB, 1900, 2100),
    ("Al-Amir de Cartum", r"(al )?amir( khartoum)?$", KHA, 1900, 2100),
    ("Al-Fajr de El Obeid", r"(al )?fajr( obayed)?$", ("El Obeid", "Cordofão do Norte"), 1900, 2100),
    ("Al-Falah de Atbara", r"(al )?falah( atbara)?$", ATB, 1900, 2100),
    ("Al-Mawrada", r"(al )?m[ao][wu]?rada( sc)?( omdurman)?$", OMD, 1900, 2100),
    ("Al-Merghani", r"(al )?m[ei]rghani( kass?ala)?$", KAS, 1900, 2100),
    ("Al-Nil de Shendi", r"(al )?nil shandi$", ("Shendi", "Nilo"), 1900, 2100),
    ("Al-Nil de Shendi", r"(al )?nil$", ("Shendi", "Nilo"), 2016, 2016),
    ("Al-Nil de Hasahisa", r"(al )?nil( hasahisa| wad medani)?$", ("Hasahisa", "Gezira"), 1900, 2100),
    ("Al-Nsor", r"(al )?nsor( khartoum)?$", KHA, 1900, 2100),
    ("Al-Rabta de Kosti", r"(al )?rabta( kosti)?$", ("Kosti", "Nilo Branco"), 1900, 2100),
    ("Al-Saham", r"(al )?saham( ad damir)?$", ("Ad-Damir", "Nilo"), 1900, 2100),
    ("Al-Shimali de Atbara", r"(al )?shimali( atbara)?$", ATB, 1900, 2100),
    ("Al-Shati de Atbara", r"(al )?shati( atbara)?$", ATB, 1900, 2100),   # vice de 1965 (soedchamp; SDN1-002)
    ("Al-Shorta Al-Qadarif", r"(al )?shorta( al)? qadarif( kassala)?$", ("Al-Qadarif", "Al-Qadarif"), 1900, 2100),
    ("Al-Taqadom", r"(al )?taqadom( port sudan)?$", PS, 1900, 2100),
    ("Al-Zamala", r"(al )?zamala( umm rawaba)?$", ("Umm Ruwaba", "Cordofão do Norte"), 1900, 2100),
    ("Burri", r"burri( khartoum)?$", KHA, 1900, 2100),
    ("Hay Al-Arab", r"ha[iy] al arab( port sudan| omdurman)?$", PS, 1900, 2100),
    ("Hay Al-Wadi", r"hay al wadi( nyala)?$", ("Nyala", "Darfur do Sul"), 1900, 2100),
    ("Haidub", r"haidub( en nahud)?$", ("En-Nahud", "Cordofão do Oeste"), 1900, 2100),
    ("Jazeerat Al-Feel", r"jazeerat( al feel)?$", WM, 1900, 2100),
    ("Al-Khartoum", r"(al )?k(h)?a?r?thoum( ?3| khartoum)?( khartoum)?$|khartoum( 3)?$", KHA, 1900, 2100),
    ("Kober", r"kober( khartoum)?$", KHA, 1900, 2100),
    ("Shambat", r"shambat( khartoum bahri)?$", ("Cartum do Norte", "Cartum"), 1900, 2100),
    ("Taka", r"taka( kass?ala)?$", KAS, 1900, 2100),
    ("Triea Al-Biga", r"triea( al biga)?$", ("Port Sudan", "Mar Vermelho"), 1900, 2100),
    ("Tuti", r"tuti( khartoum)?$", KHA, 1900, 2100),
    ("Umm Mughad", r"umm mughad( al kamlin)?$", ("Al-Kamlin", "Gezira"), 1900, 2100),
    ("Wad Hashim", r"wad hashim( sannar)?$", ("Sennar", "Sennar"), 1900, 2100),
    ("Wad Nobawi", r"wad nobawi( nobawi)?$", OMD, 1900, 2100),
    ("Zuma", r"zuma( khartoum)?$", KHA, 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rx + r"(?:\b|$)", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("Al-Hilal (Port Sudan)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"[*]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s+(FC|SC)$", "", nome)
    return _regra(chave(nome), ano)
