"""Identidade dos clubes da 1ª divisão de Belize: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesb/belizechamp.html, em data/coleta/blz-1/rsssf/), as notas de troca de nome das páginas das temporadas e os diretórios
de clubes de 2007 e 2008 (belize07a, belize08). Os nomes de patrocinador saem ("Acros", "Hankook", "Builders Hardware",
"Esso", "Pepsi", "Suga Boys", "Benny's", "Print Belize", "Jumex"...):
- Verdes: Real Verdes (Benque Viejo; "aka Leslie's Verdes") = Acros Real Verdes (2001/02) = Hankook Real Verdes = Hankook
  Verdes (de volta a San Ignacio, 2004) = Hankook Verdes United = Verdes (a lista conta o título de 2007/08 do Hankook Verdes
  como "Verdes (San Ignacio)"; o diretório de 2008: "Founded: 1976");
- Belmopan Bandits = Builders Bandits = Builders Hardware Bandits = Bandits = Internacional FC (2023: "Belmopan Bandits
  changed name to Internacional FC") = Belmopan FC (de novembro de 2024: "Belmopan Bandits were renamed Belmopan FC");
  "Belmopan" sozinho (1998/99, 1999/00, 2025 em diante) é ele;
- Juventus (Orange Walk) = Juventus Caribbean = Juventus Pepsi = Juventus Esso = Juventus Stars = Suga Boys Juventus (o
  diretório de 2008 chama o "Suga Boys Juventus" das tabelas de "Juventus [Orange Walk]", "Founded: 1978");
- Kulture Yabra = Yabra SC = Yabra Tropical = Yabra Kulture = Benny's Kulture Yabra (a lista: "Yabra SC were founded 1983,
  later renamed Yabra Tropical, and since 1999/00 Kulture Yabra");
- Acros (Belize City) = Acros Carib = Acros Crystal = Acros Bombers = Acros Brown Bombers = Bombers (2001/02); o Acros Real
  Verdes (2001/02 a 2003) é o Verdes e o Acros Lake (2006/07) é outro clube;
- Nizhee Corozal (Corozal; 2008 a 2009 Apertura) = La Victoria (1991 a 2002/03) = Corozal FC = FC Corozal = Corozál
  Victory = Victory = Victoria (as notas: "Corozal FC has become La Victoria (Corozal)", "Corozal FC are also known as La
  Victoria", "La Victoria were renamed Corozál Victory"); La Victoria e Nizhee juntos pela D-222 A (24/12/2026; BLZ1-003): a
  lista de fundações da RSSSF ("1985 Nishee Corozal FC (Corozal Town) [founded as La Victoria FC]") e a Wikipédia en
  (Nizhee Corozal: "founded as La Victoria FC in 1985"; títulos "1991–92, 1993–94 as La Victoria FC, 2009"); nome de
  exibição "Nizhee Corozal", La Victoria como nome de época (nomes_fonte);
- Sagitún = Sagitun = Midsouth FC (1998/99: "Midsouth FC is former Corozal FC, loaned out for a year. After one round they were
  renamed Sagitún"; a lista conta os títulos do Sagitún à parte dos do La Victoria, e os dois jogam juntos de 1999/00 em
  diante);
- La Victoria Dolphins (1998/99) é o San Pedro Dolphins ("San Pedro Dolphins had problems with their home field, so they have
  moved to Corozal and will be known as La Victoria Dolphins"): em 1998/99 "La Victoria" sozinho é ele;
- Griga United (Dangriga) = Dangriga Jaguars = Jaguars = Grigamandala = Griga Tropical = Print Belize Griga (as notas de
  1999/00, 2000/01, 2001/02 e 2005);
- San Pedro Sea Hawks = San Pedro Turquoise = Ambergris Turquoise = Turquoise = San Pedro FC (2001/02 a 2005: "Ambergris
  Turquoise become San Pedro FC", "San Pedro Turquoise FC were renamed San Pedro Sea Hawks");
- San Pedro Dolphins = Dolphins = FC San Pedro ("FC San Pedro changed name to Dolphins", 1997/98); até 1999/00 "San Pedro"
  sozinho é ele, de 2001/02 em diante é o San Pedro Sea Hawks;
- Juventud Benqueña = Juventud = "JuBe-Santa Elena"; New Site Erei = New Erei; Georgetown Ibayani; Freedom
  Fighters = Paradise Freedom Fighters = FF Valley Pride = Valley Pride ("Freedom Fighters were renamed FF Valley Pride");
  Altitude = Altitude Assassins (separado do Placencia Assassins: "Altitude Assassins were renamed Altitude upon the
  readmission of Placencia Assassins"); Belmopan Blaze = BRC Blaze; Pickstock Lake = Lake I ("formerly: Lake 1", "Formed:
  March 2007"); Kremandala = Kremandala Lake United = Kremandala Penta (2005 a 2006);
- Toledo Ambassadors (vice de 2010 Apertura) = Freedom Fighters (D-224 A, 24/12/2026; BLZ1-005): a página de 2010/11 diz
  "Toledo Ambassadors (possibly new name for Paradise Freedom Fighters)" ("possibly": a ligação é provável, não certa), e na
  Wikipédia en "Toledo Ambassadors" redireciona para Valley Pride Freedom Fighters (Punta Gorda, distrito de Toledo);
- Benque Viejo DC United (2008) = o Benque Viejo United de 2005/06 e 2006 (D-223 A, 24/12/2026; BLZ1-004: Wikipédia en,
  Benque D.C. United, "founded in July, 2004 as Benque Viejo Del Carmen UNITED ... During the 2005–06 season ... and in 2008
  they played in the Super League"); o Benque Viejo United de 2022 Apertura em diante (com a licença do Police United) fica
  à parte, sem prova de continuidade (a lista de fundações da RSSSF dá ainda "1990 Benque DC United [founded as Benque FC]");
- separados por falta de fonte que os ligue: Placencia Pirates (2005/06 e 2006) e Placencia Assassins; Police United
  (Belmopan) e CD Benque Police;
- a lista de fundações da RSSSF (belizefound.html) diz outra coisa em três casos, e ficam as notas diretas das páginas de
  temporada (BLZ1-012): ela dá "1982 San Pedro Dolphins FC [founded as San Pedro Turquoise]" (as páginas: "San Pedro
  Turquoise FC were renamed San Pedro Sea Hawks"), "1992 Corozal Victory FC (Independence Village) [founded as Sagitun FC]"
  (as páginas: "La Victoria were renamed Corozál Victory"; Sagitún e La Victoria jogam juntos de 1999/00 a 2002/03) e
  "1974 Kulture Yabra SC [founded on Nov 16 as Yabra FC; dissolved 2004]" (a belizechamp: "Yabra SC were founded 1983"; o
  Kulture Yabra joga 2005);
- homônimo de clube do banco leva o país: Juventus, Lazio, Southern United, Police United e Boca FC (Belize).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "BLZ")   # noqa: E731
_P = " (Belize)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Verdes FC": _N("San Ignacio"), "Belmopan Bandits": _N("Belmopan"), "Juventus" + _P: _N("Orange Walk"),
    "Kulture Yabra": _N("Belize City"), "Acros": _N("Belize City"), "Sagitún": _N("Independence"),
    "Griga United": _N("Dangriga"), "San Pedro Sea Hawks": _N("San Pedro"), "San Pedro Dolphins": _N("San Pedro"),
    "Juventud Benqueña": _N("Benque Viejo del Carmen"), "Southern United" + _P: _N("Punta Gorda"), "Cemcol Milpros": _N(),
    "Metro Stars": _N("Belize City"), "Lazio" + _P: _N("Guinea Grass"), "Jacintoville United": _N("Punta Gorda"),
    "Calcutta Bulls": _N("Calcutta"), "Cayo Avengers": _N(), "Kremandala": _N(), "New Site Erei": _N("Dangriga"),
    "Wagiya": _N("Dangriga"), "FC Belize": _N("Belize City"), "Placencia Pirates": _N("Placencia"),
    "Benque Viejo United": _N("Benque Viejo del Carmen"), "Mango Creek FC": _N("Mango Creek"), "Boca FC" + _P: _N("Independence"),
    "Belmopan United": _N("Belmopan"), "Alpha Glitters": _N("Orange Walk"), "Acros Lake": _N(), "Tex Mar Boys": _N("Independence"),
    "Toledo United": _N(), "Revolutionary Conquerors": _N("Dangriga"), "Santel's": _N("Santa Elena"),
    "Costa del Sol Nairi's": _N("San Pedro"), "Pickstock Lake": _N("Belize City"), "Belize Defence Force": _N("Belize City"),
    "Georgetown Ibayani": _N(), "Ilagulei": _N("Dangriga"), "Nizhee Corozal": _N("Corozal"),
    "Benque Viejo DC United": _N("Benque Viejo del Carmen"), "San Pedro Bullsharks": _N("San Pedro"), "Alliance Scorpions": _N(),
    "Tafari": _N(), "Freedom Fighters": _N(), "San Pedro Sea Dogs": _N("San Pedro"),
    "Belmopan Blaze": _N("Belmopan"), "Shanaiah Corozal": _N("Corozal"), "San Felipe Barcelona": _N("San Felipe"),
    "Police United" + _P: _N("Belmopan"), "Placencia Assassins": _N("Placencia"), "San Ignacio United": _N("San Ignacio"),
    "World FC": _N(), "RG City Boys United": _N("Belize City"), "Orange Walk FC": _N("Orange Walk"),
    "San Pedro Pirates": _N("San Pedro"), "Altitude": _N("Independence"), "Caesar Ridge": _N(), "Garden City": _N(),
    "Port Layola": _N("Belize City"), "Progresso": _N("Progresso"), "CD Benque Police": _N("Benque Viejo del Carmen"),
    "Napoles": _N(),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(acros |hankook |leslie ?s )?(real )?verdes( united| utd)?|hankook verdes( united| utd)?", "Verdes FC", 1950, 2100),
    (r"(builders( hardware)? |belmopan )?bandits|belmopan( fc)?|internacional( fc)?", "Belmopan Bandits", 1950, 2100),
    (r"(suga boys )?juventus( caribbean| pepsi| esso| stars| sprite)?", "Juventus" + _P, 1950, 2100),
    (r"(benny ?s )?(kulture |kultre )?yabra( sc| tropical| kulture| k| guinness)?", "Kulture Yabra", 1950, 2100),
    (r"acros", "Acros Lake", 2006, 2006),   # 2006/07: "Acros" sozinho num jogo é o Acros Lake (o Acros saiu em 2001/02)
    (r"acros( carib| crystal| duurly ?s| bombers| brown bombers)?|bombers", "Acros", 1950, 2100),
    (r"la victoria dolphins", "San Pedro Dolphins", 1950, 2100), (r"(la )?victoria", "San Pedro Dolphins", 1998, 1998),
    (r"(la )?victoria|corozal victory|victory|(fc )?corozal( fc)?", "Nizhee Corozal", 1950, 2100),   # D-222 A
    (r"sagit[uú]n|midsouth( fc)?", "Sagitún", 1950, 2100),
    (r"(dangriga )?jaguar(e)?s|dangriga|grigamandala|griga (t|tr|trop|triopical|tropical|u|united)|(print belize )?griga( united)?|print belize",
     "Griga United", 1950, 2100),
    (r"(san pedro |ambergris )?turquois(e)?( fc)?|ambergris( t)?|san pedro sea ?hawks|san pedro sea hawks", "San Pedro Sea Hawks", 1950, 2100),
    (r"(fc |san pedro )?dolphins", "San Pedro Dolphins", 1950, 2100),
    (r"(fc )?san pedro( fc)?", "San Pedro Dolphins", 1950, 2000),
    (r"san pedro( fc)?", "San Pedro Sea Hawks", 2001, 2100),
    (r"juventud( benque(ñ|n)a| b)?", "Juventud Benqueña", 1950, 2100),
    (r"southern (u|utd|united)", "Southern United" + _P, 1950, 2100), (r"cemcol milpros", "Cemcol Milpros", 1950, 2100),
    (r"metro stars", "Metro Stars", 1950, 2100), (r"lazio( jumex)?( fc)?", "Lazio" + _P, 1950, 2100),
    (r"jacintoville( united)?", "Jacintoville United", 1950, 2100), (r"calcutta (bulls|united)", "Calcutta Bulls", 1950, 2100),
    (r"cayo avengers", "Cayo Avengers", 1950, 2100),
    (r"krem(a|e)ndal(a|e)( lake( united)?| penta)?", "Kremandala", 1950, 2100),
    (r"new (site )?er(ei|ie)", "New Site Erei", 1950, 2100), (r"wagiya", "Wagiya", 1950, 2100),
    (r"(fc|football club) belize", "FC Belize", 1950, 2100), (r"placencia pirates", "Placencia Pirates", 1950, 2100),
    (r"benque viejo united", "Benque Viejo DC United", 1950, 2010),   # D-223 A: o de 2005/06 e 2006 é o DC United de 2008
    (r"benque viejo united", "Benque Viejo United", 2011, 2100), (r"mango creek( fc)?", "Mango Creek FC", 1950, 2100),
    (r"boca( fc)?", "Boca FC" + _P, 1950, 2100), (r"belmopan united", "Belmopan United", 1950, 2100),
    (r"alpha( glitters)?", "Alpha Glitters", 1950, 2100), (r"acros lake", "Acros Lake", 1950, 2100),
    (r"tex ?mar boys", "Tex Mar Boys", 1950, 2100), (r"toledo united", "Toledo United", 1950, 2100),
    (r"revolutionary conquerors", "Revolutionary Conquerors", 1950, 2100), (r"santel ?s", "Santel's", 1950, 2100),
    (r"costa del sol nairi ?s", "Costa del Sol Nairi's", 1950, 2100),
    (r"(pickstock )?lake( i| 1)?|pickstock lake", "Pickstock Lake", 1950, 2100),
    (r"belize defence force|bdf", "Belize Defence Force", 1950, 2100),
    (r"george ?town ibayani", "Georgetown Ibayani", 1950, 2100), (r"ilagulei", "Ilagulei", 1950, 2100),
    (r"nizhee corozal", "Nizhee Corozal", 1950, 2100), (r"benque( viejo)? dc united", "Benque Viejo DC United", 1950, 2100),
    (r"san pedro bull ?sharks", "San Pedro Bullsharks", 1950, 2100), (r"(alliance )?scorpions", "Alliance Scorpions", 1950, 2100),
    (r"tafari", "Tafari", 1950, 2100),
    (r"(paradise )?freedom fighters|(ff )?valley pride|toledo ambassadors", "Freedom Fighters", 1950, 2100),   # D-224 A
    (r"san pedro sea ?dogs", "San Pedro Sea Dogs", 1950, 2100),
    (r"(brc|belmopan) blaze", "Belmopan Blaze", 1950, 2100), (r"shanaiah corozal", "Shanaiah Corozal", 1950, 2100),
    (r"san felipe barcelona", "San Felipe Barcelona", 1950, 2100), (r"police united", "Police United" + _P, 1950, 2100),
    (r"placencia assassins", "Placencia Assassins", 1950, 2100), (r"san ignacio united", "San Ignacio United", 1950, 2100),
    (r"world fc", "World FC", 1950, 2100), (r"(rg )?city boys united", "RG City Boys United", 1950, 2100),
    (r"orange walk( fc)?", "Orange Walk FC", 1950, 2100), (r"san pedro pirates", "San Pedro Pirates", 1950, 2100),
    (r"altitude( assassins)?", "Altitude", 1950, 2100), (r"caesar ridge", "Caesar Ridge", 1950, 2100),
    (r"garden city", "Garden City", 1950, 2100), (r"port layola", "Port Layola", 1950, 2100),
    (r"progresso( fc)?", "Progresso", 1950, 2100), (r"cd benque police", "CD Benque Police", 1950, 2100),
    (r"napoles( fc)?", "Napoles", 1950, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]|^-\.")   # cidade ou dúvida entre parênteses; "-." de clube sem posição na tabela


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
