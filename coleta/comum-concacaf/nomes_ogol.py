"""Nomes do ogol dos clubes de um pacote, para o clubes.csv (revisão de 03/12/2026, item 9 de "Antes da próxima coleta";
CL4-035): o baixar_escudos.py --ogol do agente 1 liga o nome do ogol ao clube por "ogol:<nome>:<anos>" em nomes_fonte e
tira o escudo do calendário guardado em data/cache/ogol-<slug>/ (baixar_ogol.py).

O nome é o que o calendário põe na imagem do clube (o mesmo que o baixar_escudos.py lê); o ano é o do arquivo
(calendario_<ano>_...). Só entram clubes que já estão no pacote, pela regra de nomes da liga (clube(nome, ano)).

Uso como biblioteca, no importar.py, antes de gravar o clubes.csv:
    nomes_ogol.acrescentar(SLUG, clube, usados, nomes_fonte)
Uso avulso (nomes do ogol que a regra da liga não reconhece): python coleta/comum-concacaf/nomes_ogol.py <slug>
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
_IMG = re.compile(r'<img alt="([^"]+)" title="[^"]*" src="/img_icon/\d+x\d+/(logos/equipas/[^"]+)"')


def nomes_por_ano(slug: str) -> dict[str, set[int]]:
    """nome no ogol -> anos (do arquivo de calendário) em que aparece."""
    saida: dict[str, set[int]] = defaultdict(set)
    pasta = RAIZ / "data" / "cache" / f"ogol-{slug}"
    if not pasta.exists():
        return saida
    for f in pasta.glob("calendario_*.html"):
        ano = int(f.name.split("_")[1])
        for nome, _ in _IMG.findall(f.read_text(encoding="utf-8", errors="replace")):
            saida[nome.strip()].add(ano)
    return saida


# nome do ogol -> nome que a regra da liga reconhece (grafias que as variantes abaixo não resolvem; conferidos em 09/12/2026)
APELIDOS = {
    "pan-1": {"San Miguelito": "Sporting SM", "CA Independiente": "C.A.I"},
    # crc-1 (10/12/2026): o Guadalupe se chama "S. Miguel Guadalupe" no ogol em 2017 e 2018 (os anos em que o do pacote
    # jogou sem nome do ogol)
    "crc-1": {"Municipal Grecia": "Grecia", "Municipal Santa Ana": "Santa Ana", "S. Miguel Guadalupe": "Guadalupe"},
    # gua-1 (10/12/2026): "Halcones FC" no ogol de 2009 a 2014 = o Peñarol La Mesilla (Halcones La Mesilla), que jogou
    # esses anos sem nome do ogol
    "gua-1": {"Halcones FC": "Halcones La Mesilla", "Xinabajul Huehue": "Xinabajul"},
    # slv-1 (10/12/2026): conferidos com os clubes do pacote nos mesmos anos
    "slv-1": {"CD Vencedor": "El Vencedor", "Inter Santa Tecla": "Inter FA", "Platense Municipal": "Platense"},
    # mex-1 (10/12/2026): conferidos com os clubes do pacote nos mesmos anos
    "mex-1": {"At. Celaya": "Atlético Celaya", "Deportivo Irapuato": "Irapuato", "Reboceros": "La Piedad"},
    "usa-1": {"New York": "MetroStars"},   # 1996-1998: o NY/NJ MetroStars (hoje New York Red Bulls)
    "sur-1": {"Nishaan 42": "Nishan Forty-Two", "Surinaams Leger": "SNL", "Bintang Lair": "Bintang Lahir",
              "Botopasie": "Botopasi", "Excelsior Meerzorg": "Excelsior"},
    # nca-1 (15/12/2026): conferidos com os clubes do pacote nos mesmos anos (2013, 2020)
    "nca-1": {"Chinandega-ISA": "Chinandega FC", "Junior Managua": "Junior", "Juventus Managua": "Juventus"},
    # República Dominicana: o ogol chama o Jarabacoa FC de "Don Bosco" de 2023 em diante (Don Bosco Jarabacoa) e o Atlético
    # San Cristóbal (2015 em diante) quase sempre de "San Cristobal FC"
    # (o "Don Bosco" do ogol, página 237269, não é mais apelido do Jarabacoa FC: pela D-81 o Don Bosco Jarabacoa é outro
    # clube; DOM1-018, 23/12/2026)
    "dom-1": {"San Cristobal FC": "Atlético San Cristóbal", "At. San Francisco": "Atlético San Francisco",
              "Univ. O&M Santo Domingo": "Universidad OyM"},
    "guy-1": {"Sunburst Camptown": "Camptown"},   # o nome do patrocinador (Elite League 2026)
    "pur-1": {"Caribe": "Caribe Soccer", "Edusoccer": "DS Edusoccer", "PR Surf": "Puerto Rico Surf SC"},
    "cub-1": {"CF Granma": "Granma"},
    # lca-1 (16/12/2026): o ogol chama o Platinum FC (campeão de 2018, 2019 e 2021) de "FC Platinum Babonneau"; a RSSSF o põe
    # em Vieux Fort North (a cidade fica a da RSSSF; a revisão confere)
    "lca-1": {"Allez S&CC": "Allez", "Challengers Soufrière": "Challengers", "FC Platinum Babonneau": "Platinum FC"},
    # atg-1 (16/12/2026): o ogol chama de "Goldsmitty Celtic" o Goldsmitty/Smitty (2009/10, 2010/11) e o Celtics de 2012/13 (a
    # RSSSF não liga os dois: a revisão confere); "Aston Villa Lions" é o Aston Villa (2018/19 em diante)
    "atg-1": {"Aston Villa Lions": "Aston Villa", "Bluejay FC": "Blue Jays", "Goldsmitty Celtic": "Smitty",
              "Pigotts Bullets": "Bullets", "Urlings Golden Stars": "Urlings"},
    "grn-1": {"Boca Juniors St. Patrick": "Boca Juniors", "QPR Grenada": "Queens Park Rangers", "St. Johns": "St. John's Sports"},
    "ber-1": {"Paget Lions CC": "Paget Lions", "Wanderers Bermuda": "BAA Wanderers"},   # 2018/19: o BAA Wanderers
    "brb-1": {"Empire Club": "Empire", "Kick Start FC": "Kickstart Rush", "Pinelands United": "Pinelands",
              "Porey Springs United": "Porey Springs", "S. Johns Sonnets": "St John Sonnets", "St. Andrews Lions": "St. Andrew Lions"},
    "blz-1": {"Belize Def. Force": "Belize Defence Force", "Paradise/Freed. Fighters": "Freedom Fighters"},
    # 22/12/2026 (multiagente): GB = RC Grand Bazaar Dublanc; Sam Martin é um dos nomes do Pointe Michel FC
    "dma-1": {"DS Football Club": "DS FC", "GB Dublanc": "Dublanc FC", "Mahaut Soca": "Mahaut Soca Strikers",
              "Portsmouth Bombers FC": "Bombers", "Sagicor South East Utd": "South East FC", "Sam Martin": "Pointe Michel"},
    "tca-1": {"Gran Turk United": "Grand Turk United FC"},
    "bah-1": {"University of Bahamas": "University of the Bahamas FC"},
    # 23/12/2026 (territórios): o "Entente Lucéenne" (2021/22) fica sem clube, nada o liga a um clube do pacote
    "mtq-1": {"L´Assaut Saint-Pierre": "Assaut Saint-Pierre", "Monnérot": "UJ Monnérot", "Morne Esses": "AS Morne-des-Esses",
              "Olympique du Marin": "Olympique Marin", "Trénelle": "CO Trénelle"},
    # 23/12/2026: AOJ = AO Javouhey (Mana, de 2005 em diante); ficam sem clube os de 2025/26 (fora do escopo). O "AS Moulienne"
    # (AS Le Moule) e o "USR Sainte-Rose" (USR) de Guadalupe casam pelas regras de clubes_glp.py (24/12, GLP1-006)
    "guf-1": {"AO Javouhey de Mana": "AOJ Mana", "Loyola Omnisports": "Loyola OC", "Ol. de Cayenne": "Olympique de Cayenne"},
    "glp-1": {"ASC Juventus Sainte-Anne": "Juventus (Guadalupe)", "ASC Red Star": "Red Star (Guadalupe)",
              "CS Capesterre": "CS Capesterrien", "Dynamo Le Moule": "Dynamo", "Siroco Les Abymes": "Siroco",
              "Solidarité Scolaire CS": "Solidarité Scolaire"},
    "tri-1": {"Mapau": "Ma Pau", "Prisons Services FC": "Prison Service", "La Horquetta Sa": "La Horquetta Rangers"},
}


def _variantes(slug: str, nome: str) -> list[str]:
    """O nome do ogol e as formas sem o prefixo ("SV Broki", "SCVS Takdier Boys", "Dep. Petapa"), sem o sufixo ("... FC") e sem a cidade
    ("Triomphe De Liancourt")."""
    vs = [APELIDOS.get(slug, {}).get(nome, nome), nome]
    sem = re.sub(r"^(SV|SCVS|RKSV|CSD|CA|AS|FC|CD|SC|Dep\.)\s+", "", nome)   # "Dep. Marquense" (Guatemala)
    sem = re.sub(r"\s+(FC|SC|AC|Sa|FA)$", "", sem)
    vs += [sem, re.sub(r"\s+[Dd]e\s+\S.*$", "", sem)]
    return list(dict.fromkeys(vs))


def acrescentar(slug: str, clube, usados: set[str], nomes_fonte: dict) -> list[str]:
    """Acrescenta "ogol:<nome>" com os anos em nomes_fonte[clube]; devolve os nomes do ogol que não viraram clube do pacote."""
    fora = []
    for nome, anos in sorted(nomes_por_ano(slug).items()):
        achou = False
        for ano in sorted(anos):
            c = None
            for v in _variantes(slug, nome):
                try:
                    c = clube(v, ano)
                except Exception:
                    c = None
                if c and c in usados:
                    break
            if c and c in usados:
                nomes_fonte[c][f"ogol:{nome}"].append(ano)
                achou = True
        if not achou:
            fora.append(nome)
    return fora


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    slug = sys.argv[1]
    sys.path[:0] = [str(RAIZ / "coleta" / slug), str(Path(__file__).resolve().parent)]
    import csv
    import importlib
    mod = next(m for m in (f"clubes_{slug[:3]}",) if (RAIZ / "coleta" / slug / f"{m}.py").exists())
    clube = importlib.import_module(mod).clube
    usados = {r["clube"] for r in csv.DictReader(open(RAIZ / "data" / "coleta" / slug / "pacote" / "clubes.csv", encoding="utf-8"))}
    nf: dict = defaultdict(lambda: defaultdict(list))
    fora = acrescentar(slug, clube, usados, nf)
    print(f"{slug}: {len(nf)} clubes do pacote com nome no ogol (de {len(usados)}); {len(fora)} nomes do ogol sem clube")
    for c in sorted(nf):
        print(f"   {c}: {', '.join(sorted(nf[c]))}")
    for n in fora:
        print(f"   SEM CLUBE  {n}  {sorted(nomes_por_ano(slug)[n])}")


if __name__ == "__main__":
    main()
