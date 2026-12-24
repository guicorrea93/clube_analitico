"""Identidade dos clubes da Promotion d'Honneur da Nova Caledônia (ncl-2): os da Coupe de Calédonie (ncl-copa, que já
inclui os da ncl-1; coleta/ncl-copa/clubes_copa.py, carregado com importlib) e os que só jogam a PH (EXTRA).

Ordem: ANTES (regras que vêm antes da copa, por grafia e ano), depois a copa, depois REGRAS. Decisões do agente
(23/12/2026), sem fonte que ligue os clubes:
- "AS Wet" e "AS Wetr" da PH Sud até 2010 = "AS Wet" (a separação da ncl-copa: zona Sul x Lifou; a RSSSF de 2007/08
  escreve "AS Wet [aka AS Wetr]" e a de 2009-2010 "AS Wetr"); de 2013 em diante o AS Wetr é o de Lifou (Super Ligue até
  2023, PH Sud em 2026). Pela D-171 (23/12/2026), um clube só: "AS Wetr", da Grande Terre;
- "AS Auteuil" de 2007/08 (um jogo) = FC Auteuil (o mesmo time no mesmo grupo; a tabela só tem o FC Auteuil); o AS
  Auteuil até 2005/06 e o FC Auteuil de 2007/08 em diante ficam separados, como na ncl-1;
- "FC Thuahaïck" (2008/09-2010) separado do "SC Thuahaïck" da copa (2004-2005): nenhuma fonte liga os dois;
- "Frégate Nakety" (PH Nord 2026) é outro clube que o AS Frégate (Nouméa) e o AS Nakéty da copa;
- "UF Païta" (2004/05) separado do AS Païta, do Païta FC e do US Païta 2000;
- "AS Lito" (Îles 2014) e "FC Lito Gaitcha" (Lifou 2022) = "FC Lito" (a tribo de Lito, em Lifou; a copa de 2022 escreve
  "FC Lito"); separado do ASC Gaïca (que jogou a PH Sud de 2022 no mesmo ano);
- "Sporting Ponérihouen" (2002) = SC Ponérihouen; "Olympique Nea" (2017) = Olympique Nouméa; "AS Tonnerre Tchami" (2017)
  = Tonnerre de Tchamba; "Trio Sport Kejëny" = Trio Kedeigne; "ASS Etoile de Banoutr" = Étoile de Banoutr; "UJ Wedrumel"
  = USJ Wédrumel; "SJB Hnathalo" = Saint Jean-Baptiste Nathalo; "Inter Bounaca" = Inter Bounatcha; "ES Nengone" (Maré
  2026) à parte do "CS Nengone" da copa (D-173, 23/12/2026: nenhuma fonte liga os dois; "ES" costuma ser "Entente Sportive");
  o "FC Thuahaïck" fica à parte do "SC Thuahaïck" (D-172); "Central" (Maré 2026) e "Central
  Sport" (Maré 2022) = "Central Sport de la Roche" (o nome completo, que a RSSSF dá em 2016; "Central Sport" já é um
  clube do Taiti no banco); "USPC" = US Pénélo-Cuaden; "ASC Emo" = AS Emo Bélep; "FC Mahamate" (2017) = AS Mahamaté
  (2004/05); "FC Bourail" separado do "AC Bourail" e do "CS Bourail" (3º nível);
- "OC Hmeleck" da PH de Lifou (2022) é outro clube que o "CO/OC Hmeleck Nouméa" da PH Sud do mesmo ano (o da copa):
  "OC Hmeleck (Lifou)". (Conferido em 23/12/2026: a ncl-copa está certa; o jogo da fase de Lifou de 2022 fica nas
  eliminatórias, fora do escopo da copa, e os jogos do OC Hmeleck na copa, 2022 e 2026, são do de Nouméa);
- "AS Weneky" (Ouvéa 2026) = o "Wénéki" da copa (2000; a tribo de Wénéki, em Ouvéa);
- "ES Maré" (PH Grande Terre 2014) = ES Maréenne (a copa já junta as duas grafias em 2012-2013);
- "ESN" (PH Sud 2002/03-2004/05) é outro clube que o "Entente du Sud" ("ES Sud", "E. Sud", PH Sud 2002): em 2009 os dois
  jogam divisões diferentes no mesmo ano; "Thio" em 2002 é o AC Thio (o da tabela), depois o Thio Sport; "Gélima"
  em 2002 é o Entente Gélima, depois o US Gélima;
- times B ("Horizon Patho 2", Maré 2026) são clubes à parte;
- "CMO La Foa 2" (PH Sud 2002/03, um jogo com o AS Wet) = CMO La Foa: é o jogo do CMO na rodada (a tabela só tem o CMO).

Uso: clube(nome, ano) -> nome de exibição (ou None). ano = ano de início da temporada.
"""
from __future__ import annotations

import importlib.util
import re
from pathlib import Path

AQUI = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("clubes_copa", AQUI.parent / "ncl-copa" / "clubes_copa.py")
clubes_copa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_copa)
chave = clubes_copa.chave

S, N, IL = "Sud", "Nord", "Îles Loyauté"
EXTRA: dict[str, tuple[str, str]] = {
    "AS Diahot-Bondé": ("Ouégoa", N), "AS Mahamaté": ("", N), "AS Méhoué": ("Kouaoua", N), "AS Paouta": ("", N),
    "FC Méa": ("Kouaoua", N), "ESN": ("Nouméa", S), "UF Païta": ("Païta", S),
    "ES Nengone": ("Maré", IL), "SC Gohapin": ("Poya", N), "ASL Nickel Népoui": ("Poya", N), "Ravel'sport": ("Nouméa", S), "FC Thuahaïck": ("", S),
    "Kanala Sports": ("Canala", N), "Iaai Nord": ("", S), "Entente Nord Kwengnii": ("", S), "AS Xaracuu": ("", S),
    "JS Kongouma": ("", N), "AS Pwaola": ("", N), "SC Iaai Dumbéa": ("Dumbéa", S), "RC Ouitchambo": ("", S),
    "FC Lito": ("Lifou", IL), "JS Xépénéhé": ("Lifou", IL), "Frégate Nakéty": ("Canala", N), "JS Diahot": ("Ouégoa", N),
    "FC Bourail": ("Bourail", S), "Central Sport de la Roche": ("Maré", IL), "Horizon Patho 2": ("Maré", IL),
    "AS Perruche": ("Ouvéa", IL), "OC Hmeleck (Lifou)": ("Lifou", IL),
}
CLUBES = {**clubes_copa.CLUBES, **EXTRA}

# (regex sobre chave(nome limpo), nome, ano inicial, ano final); vêm antes da copa
ANTES: list[tuple[str, str, int, int]] = [
    (r"^(as )?wetr?$", "AS Wetr", 1900, 2012),   # D-171: o AS Wet é o AS Wetr, da Grande Terre
    (r"^(as |fc )?auteuil$", "FC Auteuil", 2007, 2100),
    (r"^(fc )?thuahaick$", "FC Thuahaïck", 2008, 2100),
    (r"^fregate nakety$", "Frégate Nakéty", 1900, 2100),
    (r"^uf paita$", "UF Païta", 1900, 2100),
    (r"^(as |fc )?lito( gaitcha| gaica)?$", "FC Lito", 1900, 2100),
    (r"^(sporting|sc|asc) ponerihouen$|^ponerihouen$", "SC Ponérihouen", 1900, 2100),
    (r"^olympique( nea| noumea)?$", "Olympique Nouméa", 1900, 2100),
    (r"^(as )?tonnerre( de)? tcham(i|ba)$", "Tonnerre de Tchamba", 1900, 2100),
    (r"^trio( sports?)?( kejeny| kedeigne)?$", "Trio Kedeigne", 1900, 2100),
    (r"^(ass )?etoile( de)? banoutr$|^etoile$", "Étoile de Banoutr", 1900, 2100),
    (r"^(uj|usj) wedrumel$", "USJ Wédrumel", 1900, 2100),
    (r"^sjb h?nathalo$", "Saint Jean-Baptiste Nathalo", 1900, 2100),
    (r"^inter boun?a(tc|c)ha?$|^inter bunaca$", "Inter Bounatcha", 1900, 2100),
    (r"^cs nengone$", "CS Nengone", 1900, 2100),
    (r"^es nengone$", "ES Nengone", 1900, 2100),   # D-173: o "ES Nengone" da PH Maré (2026) à parte do CS Nengone da copa
    (r"^central( sport)?( de la roche)?$", "Central Sport de la Roche", 1900, 2100),
    (r"^uspc$", "US Pénélo-Cuaden", 1900, 2100),
    (r"^asc emo$", "AS Emo Bélep", 1900, 2100),
    (r"^horizon patho (2|ii)$", "Horizon Patho 2", 1900, 2100),
    (r"^cmo la foa( 2)?$|^cmolf$|^la foa$", "CMO La Foa", 1900, 2100),
    (r"^(as )?diahot bonde$", "AS Diahot-Bondé", 1900, 2100),
    (r"^js diahot$", "JS Diahot", 1900, 2100),
    (r"^(as |fc )?mahamate$", "AS Mahamaté", 1900, 2100),
    (r"^(as )?mehoue$", "AS Méhoué", 1900, 2100),
    (r"^(as |js )?paouta$", "AS Paouta", 1900, 2100),
    (r"^(fc )?mea$", "FC Méa", 1900, 2100),
    (r"^(as )?temala ouelisse$", "AS Témala-Ouélisse", 1900, 2100),
    (r"^(sc )?go[hp]a[hp]in$", "SC Gohapin", 1900, 2100),
    (r"^asln? nickel nepoui$|^asln nepoui$", "ASL Nickel Népoui", 1900, 2100),
    (r"^(ao |aom )?nepoui$", "AO Népoui", 1900, 2100),
    (r"^ravel ?sport$|^ravel sport$", "Ravel'sport", 1900, 2100),
    (r"^kanala sports?$", "Kanala Sports", 1900, 2100),
    (r"^iaai nord$", "Iaai Nord", 1900, 2100),
    (r"^entente nord kwengnii$", "Entente Nord Kwengnii", 1900, 2100),
    (r"^(as )?xaracuu$", "AS Xaracuu", 1900, 2100),
    (r"^js kongouma$", "JS Kongouma", 1900, 2100),
    (r"^as pwaola$", "AS Pwaola", 1900, 2100),
    (r"^sc iaai dumbea$", "SC Iaai Dumbéa", 1900, 2100),
    (r"^rc ouitchambo$", "RC Ouitchambo", 1900, 2100),
    (r"^js xepenehe$", "JS Xépénéhé", 1900, 2100),
    (r"^fc bourail$", "FC Bourail", 1900, 2100),
    (r"^(as )?perruche$", "AS Perruche", 1900, 2100),
    (r"^(gs |goeland )?oundjo$|^goeland oundjo$", "Goéland Sport Oundjo", 1900, 2100),
    (r"^(js )?tieta( sport)?( voh)?$|^tieta sport$", "JS Tiéta", 1900, 2100),
    (r"^(rs|rc) koumac$|^koumac$", "RS Koumac", 1900, 2100),
    (r"^(st|saint) ?\.? ?louis$|^ca st louis$|^ca saint louis$", "CA Saint-Louis", 1900, 2100),
    (r"^(fc )?gaitcha( fcn| fc)?$", "Gaïtcha FC", 1900, 2100),
    (r"^(js )?ouvea$", "JS Ouvéa", 1900, 2100),
    (r"^(js )?mare$", "JS Maré", 1900, 2100),
    (r"^(cs )?traput$", "CS Traput", 1900, 2100),
    (r"^(js )?amoa$", "JS Amoa", 1900, 2100),
    (r"^(asc )?boulouparis$", "ASC Boulouparis", 1900, 2100),
    (r"^(as )?(paita)$", "AS Païta", 1900, 2100),
    (r"^us paita( 2000)?$", "US Païta 2000", 1900, 2100),
    (r"^(fc )?b[eé]l[eé]p( mont dore| md)?$|^fc belep du mont dore$", "FC Bélep", 1900, 2100),
    (r"^(as )?goa$", "AS Goa", 1900, 2100),
    (r"^(co )?main noire( tibarama)?$", "CO Main Noire", 1900, 2100),
    (r"^(es )?houailou( poro)?$", "ES Houaïlou", 1900, 2100),
    (r"^(acb )?poya( kradji)?$", "ACB Poya", 1900, 2100),
    (r"^(sc )?xwasu( nakety)?$", "SC Xwasu", 1900, 2100),
    (r"^(us )?gelima( canala)?( sport)?$", "US Gélima", 1900, 2100),
    (r"^(entente|e) gelima( canala)?$", "Entente Gélima", 1900, 2100),
    (r"^(as )?grand nord( koumac)?$", "AS Grand Nord", 1900, 2100),
    (r"^(js )?baco$", "JS Baco", 1900, 2100),
    (r"^(fc )?koh$", "FC Koh", 1900, 2100),
    (r"^(asln )?kouaoua$", "ASLN Kouaoua", 1900, 2100),
    (r"^(cs )?nekoue$", "CS Nékoué", 1900, 2100),
    (r"^(as )?poum$", "AS Poum", 1900, 2100),
    (r"^(racing( club)?( de)?|rc) poindimie$|^poindimie$", "RC Poindimié", 1900, 2100),
    (r"^(hienghene|hiengene)( sports?| port| sp)?$", "Hienghène Sport", 1900, 2100),
    (r"^(stade |st )?koniambo$", "Stade Koniambo", 1900, 2100),
    (r"^voh sports?$|^voh$", "Voh Sport", 1900, 2100),
    (r"^(as )?kunie$", "AS Kunié", 1900, 2100),
    (r"^(as )?l(o|s)?ssi$", "AS Lössi", 1900, 2100),
    (r"^tiga( sports?)?( tokanod)?$", "AS Tiga Sport", 1900, 2100),
    (r"^usc( noumea)?$", "USC Nouméa", 1900, 2100),
    (r"^(js )?ny$", "JS Ny", 1900, 2100),
    (r"^mouli sports?$", "AS Mouli", 1900, 2100),
    (r"^(oc |co )?hmeleck( noumea)?$", "OC Hmeleck", 1900, 2100),
    (r"^(as )?watiwe$", "AS Watiwe", 1900, 2100),
    (r"^vook olympique( voh)?$", "Vook Olympique", 1900, 2100),
    (r"^(as )?weneky$", "Wénéki", 1900, 2100),
    (r"^drehu ac$", "Drehu AC", 1900, 2100),
    (r"^(as )?ponoz$", "AS Ponoz", 1900, 2100),
    (r"^bethel( sports?)?$", "Béthel Sport", 1900, 2100),
    (r"^(as )?qanono( sports?)?$", "AS Qanono", 1900, 2100),
    (r"^(es )?wacaele$", "ES Wacaélé", 1900, 2100),
    (r"^(as )?kirikitr$", "AS Kirikitr", 1900, 2100),
    (r"^waguelilo( kapital)?$", "Waguelilo Kapital", 1900, 2100),
    (r"^paita fc$", "Païta FC", 1900, 2100),
    (r"^ajs koinde$", "AJS Koindé", 1900, 2100),
    (r"^us yate$", "US Yaté", 1900, 2100),
    (r"^asc gaica$|^gaica$", "ASC Gaïca", 1900, 2100),
    (r"^essor dumbea$", "Essor Dumbéa", 1900, 2100),
    (r"^dumbea( fc)?$", "Dumbéa FC", 1900, 2100),
    (r"^horizon patho$", "AS Horizon Patho", 1900, 2100),
    (r"^(as )?wetr$", "AS Wetr", 2013, 2100),
]
_NOMES = {chave(n): n for n in EXTRA}
grupo_lifou = [False]   # o importador liga durante a PH de Lifou (o "OC Hmeleck" de lá é outro que o de Nouméa)


def limpa(nome: str) -> str:
    n = re.sub(r"\s*\[[^\]]*\]", "", nome).strip()
    cidades = "Voh|Poro|Kradji|Nakéty|Canala|Koumac|Tokanod|Montravel|Mont-Dore|Nouméa|Tibarama|Pouembout"
    n = re.sub(r"\s*\((?:" + cidades + r")\)\s*$", "", n)
    return n.strip()


def clube(nome: str, ano: int, temporada: str = "") -> str | None:
    n = limpa(nome)
    k = chave(n)
    if k == "gelima":   # 2002: o Entente Gélima (o único Gélima da tabela); depois, o US Gélima
        return "Entente Gélima" if temporada == "2002" else "US Gélima"
    if k in ("oc hmeleck", "co hmeleck") and grupo_lifou[0]:
        return "OC Hmeleck (Lifou)"
    if re.match(r"^(esn|es sud|e sud|entente (du )?sud|entente sud)$", k):
        # "ESN" e "ES Sud"/"Entente du Sud" são dois clubes: em 2002 a PH Sud tem o Entente du Sud ("ES Sud", "E. Sud");
        # de 2002/03 em diante o "ESN" (que a RSSSF nunca escreve por extenso)
        return "Entente du Sud" if k != "esn" else "ESN"
    if re.match(r"^(ac )?thio$|^(as )?thio sports?$", k):
        return "AC Thio" if temporada == "2002" else "Thio Sport"
    for rx, ex, a0, a1 in ANTES:
        if ex and a0 <= ano <= a1 and re.match(rx, k):
            return ex
    if k in _NOMES:
        return _NOMES[k]
    return clubes_copa.clube(n, ano)
