"""Cadastro comum de clubes das coletas: código do clube no ogol -> nome de exibição, UF e cidade.

Garante que o mesmo clube tenha o mesmo nome em todos os pacotes (Série C, Série D, estaduais...).
Fica em data/coleta/comum/clubes_ogol.json. Cada coleta lê o cadastro antes de dar nome a um clube e,
ao gravar o pacote, acrescenta os clubes novos.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ARQUIVO = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "comum" / "clubes_ogol.json"


# grafias de cidade da ficha do ogol que a regra de cidade_pt não resolve (achado CL-028)
CIDADE_GRAFIA = {"Divinopolis": "Divinópolis", "Alegre - Espirito Santo": "Alegre", "Rio de janeiro": "Rio de Janeiro"}


def cidade_pt(cidade: str | None) -> str | None:
    """Cidade como se escreve em português: "de/do/da/dos/das" minúsculos no meio do nome ("Limoeiro Do Norte" ->
    "Limoeiro do Norte"; a ficha do ogol põe maiúscula) e as grafias de CIDADE_GRAFIA (achado CL-028)."""
    if not cidade:
        return cidade
    cidade = re.sub(r"(?<=\s)(De|Do|Da|Dos|Das)(?=\s)", lambda m: m.group(1).lower(), cidade.strip())
    return CIDADE_GRAFIA.get(cidade, cidade)


# ficha do ogol corrigida para todas as coletas: código -> (campos certos, motivo) (achado CL-028)
FICHA_COMUM: dict[str, tuple[dict, str]] = {
    # um cadastro só para o Dom Pedro e o Real Brasília, com o nome de hoje (BRDF1-009); os jogos do 115301 vão para o 3228
    # (CORRIGE_OGOL do DF, da Série D e da Copa)
    "3228": ({"clube": "Real Brasília"}, "D-187 A: o Real Brasília (ogol 115301, desde 2016) é o EC Dom Pedro II (ogol 3228, 1996-2012), o mesmo clube (Wikipédia pt: fundado em 1996 como Dom Pedro II, Dom Pedro Bandeirante em 2009, Real Brasília em 2016)"),
    # nomes da ficha do ogol abreviados ou com "De" maiúsculo (BRAMG1-009)
    "236797": ({"clube": "13 de Maio"}, "13 de Maio, de Frutal: a ficha do ogol escreve \"13 De Maio\" (BRAMG1-009)"),
    "3127": ({"clube": "Atlético Três Corações"}, "Atlético de Três Corações (RSSSF: \"Atlético-TC\"): a ficha do ogol abrevia "
                                                 "\"Atl. Três Corações\" (BRAMG1-009)"),
    "3361": ({"clube": "Nacional de Muriaé"}, "Nacional Atlético Clube, de Muriaé: a ficha do ogol abrevia \"Nacional Atl. "
                                             "Muriaé\" (BRAMG1-009)"),
    # Mineiro 1921: clubes do torneio eliminatório da Liga Mineira, de Belo Horizonte (mg1921, como o Christovam Colombo e
    # o Progresso)
    "rs-hellenico": ({"cidade": "Belo Horizonte"}, "Hellênico Athletico Club, do torneio eliminatório da Liga Mineira de 1921 "
                                                  "(clubes de Belo Horizonte; BRAMG1-009)"),
    "rs-ipanema": ({"cidade": "Belo Horizonte"}, "Ipanema Foot Ball Club, do torneio eliminatório da Liga Mineira de 1921 "
                                                "(clubes de Belo Horizonte; BRAMG1-009)"),
    "rs-mt1-3o-distrito": ({"cidade": "Várzea Grande"}, "3º Distrito Esporte Clube, de Várzea Grande (mt1942: \"3° DISTRITO "
                                                       "Esporte Clube (Várzea Grande)\")"),
    "3293": ({"cidade": "Paraíso do Tocantins"}, "Paraíso (ogol 3293): o município é Paraíso do Tocantins, como o Intercap, o Atlético Cerrado e o Paraíso EC (BRTO1-006)"),
    "3272": ({"uf": "DF", "cidade": "Guará"}, "Botafogo-DF (ex-Esportivo Guará): sediado no Guará (DF) nos anos em que jogou "
                                              "(2007-2010; Bola n@ Área: 'Botafogo (DF)'); só depois foi para Novo Gama (GO)"),
    "94274": ({"cidade": "Água Boa"}, "AA Araguaia (2014, substituta do Barra do Garças FC): Água Boa (MT), não Cuiabá"),
    "15721": ({"cidade": "Boa Vista"}, "GAS (Grêmio Atlético Sampaio): fundado (1965) e sediado em Boa Vista; representou "
                                       "Caracaraí em 2018-2022 (parceria de 2017, Folha BV 13/01/2019; volta à capital em "
                                       "2023, ge 23/01/2023), sempre jogando em Boa Vista; a ficha do ogol diz Caracaraí "
                                       "(pesquisa de 23/12/2026, decisão do Guilherme)"),
    "3362": ({"cidade": "Boa Vista"}, "Náutico-RR: fundado (1962) e sediado em Boa Vista; representou Caracaraí em "
                                      "2012-2015, jogando em casa em Boa Vista (RSSSF; ogol 2012; Série D 2015 no Ribeirão); a "
                                      "ficha do ogol diz Caracaraí (pesquisa de 23/12/2026, decisão do Guilherme)"),
    "44231": ({"cidade": "Nova Serrana"}, "Nacional Esporte Clube Ltda, de Nova Serrana (RSSSF, Mineiro 2012); a ficha do ogol "
                                          "diz Muriaé, a cidade do Nacional Atlético Clube, outro clube"),
    "86201": ({"uf": "MG", "cidade": "Belo Horizonte"},
              "Grêmio Ludopédio Calafate, de Belo Horizonte (Mineiro 1932 AMEG); a ficha do ogol é a do Grêmio Calafate de "
              "Rio Branco (AC)"),
    "39780": ({"cidade": "Curitiba"}, "EC Água Verde: a ficha do ogol escreve a cidade \"Curitiba. PR\""),
    "3103": ({"cidade": "Bacabal"}, "Americano FC (Maranhense): a ficha do ogol dá São Luís; os cabeçalhos da RSSSF de 1986 a "
                                   "2017 dão \"Americano Futebol Clube (Bacabal)\", também nos anos em que o ogol tem os jogos"),
    "35176": ({"cidade": "Anchieta"}, "Espírito Santo FC: fundado em Anchieta (ES) em 2006 e lá na Série D de 2016-2018; a "
                                      "ficha do ogol dá Alegre, a cidade do Rive AC, que comprou o clube em 2026 (Wikipédia pt, "
                                      "Rive Atlético Clube; RC5-091)"),
    # Gaúcho: clubes só da RSSSF, com a cidade do cabeçalho de participantes da página (BRARS1-010, CL4-018)
    "rs-rs1-botafogo": ({"cidade": "São Gabriel"}, "Botafogo de São Gabriel (rs1936, \"Zona Fronteira: Botafogo (São Gabriel)\")"),
    "rs-rs1-lajeado": ({"cidade": "Lajeado"}, "AE Lajeado (rs1975, \"LAJEADO Associação de Esportes (Lajeado)\"; o FN também o "
                                              "separa do Lajeadense)"),
    "rs-rs1-gen-osorio-rio-grande": ({"cidade": "Rio Grande"}, "General Osório, de Rio Grande (rs1925)"),
    "rs-rs1-general-osorio": ({"cidade": "Jaguarão"}, "Grêmio Sportivo General Osório, de Jaguarão (rs1935): não é o de Rio Grande"),
    # Paranaense: clubes só da RSSSF (BRAPR1-009, CL4-013, CL4-019)
    "rs-pr1-monte-alegre": ({"cidade": "Telêmaco Borba"}, "Clube Atlético Monte Alegre (CAMA), de Telêmaco Borba (Wikipédia)"),
    "rs-pr1-campo-mourao": ({"cidade": "Campo Mourão"}, "Sport Club Campo Mourão (rs1990: \"Sport Club Campo Mourão (Campo Mourão)\")"),
    "rs-pr1-bela-vista": ({"cidade": "Curitiba"}, "Bela Vista Football Club, de Curitiba (rs1916)"),
    # Goiano: clubes só da RSSSF, com a cidade dos participantes da página (BRAGO1-005, BRAGO1-006, CL4-021, CL4-038)
    "rs-go1-abg": ({"cidade": "Goiânia"}, "Associação Bancária de Goiás, depois CA Independente (go1948)"),
    "rs-go1-independente": ({"cidade": "Goiás"}, "Independente EC, da cidade de Goiás (go1974)"),
    "rs-go1-botafogo-ba": ({"cidade": "Buriti Alegre"}, "Botafogo FC, de Buriti Alegre (go1962 e go1964)"),
    "rs-go1-sao-luis": ({"cidade": "São Luís de Montes Belos"}, "São Luís FC, de São Luís de Montes Belos (go1964 e go1970)"),
    "rs-go1-botafogo-de-goiania": ({"cidade": "Goiânia"}, "Botafogo FC, de Goiânia (go1948)"),
    # Paraense: o Internacional FBC de 1913 (pa1913: "Internacional Foot-Ball Club (Belém)"; CL4-020)
    "rs-pa1-internacional": ({"cidade": "Belém"}, "Internacional FBC, de Belém (pa1913)"),
    # cidades dos clubes renomeados com a cidade por extenso (04/12/2026)
    'rs-rs1-15-de-novembro-d-pedrito': ({"cidade": 'Dom Pedrito'}, "página da RSSSF"),
    'rs-rs1-brasil-julio-de-castilhos': ({"cidade": 'Júlio de Castilhos'}, "página da RSSSF"),
    'rs-rs1-cruzeiro-do-sul-jaguarao': ({"cidade": 'Jaguarão'}, "página da RSSSF"),
    'rs-rs1-gremio-e-7o-ri-sm': ({"cidade": 'Santa Maria'}, "página da RSSSF"),
    'rs-rs1-juventude-gup': ({"cidade": 'Guaporé'}, "página da RSSSF"),
    'rs-rs1-rio-branco-stv': ({"cidade": 'Santa Vitória do Palmar'}, "página da RSSSF"),
    'rs-rs1-tabajara-erechim': ({"cidade": 'Erechim'}, "página da RSSSF"),
    'rs-go1-sao-luis-g': ({"cidade": 'Goiânia'}, "página da RSSSF"),
    'rs-petropolitano-f-c': ({"cidade": 'Petrópolis'}, "página da RSSSF"),
    "3493": ({"uf": "SC", "cidade": "Tijucas"}, "Tiradentes EC, de Tijucas: a ficha do ogol não traz a UF e escreve a cidade "
                                               "\"Tijucas - Santa Catarina\""),
}
# cidade dos clubes que estavam sem cidade, pelo cabeçalho de participantes das páginas da RSSSF Brasil (CL4-022):
# data/coleta/comum/cidades_rsssf.csv (código, clube, coleta, cidade, anos, fonte); a lista acima vale antes
CIDADES_RSSSF = ARQUIVO.parent / "cidades_rsssf.csv"
if CIDADES_RSSSF.exists():
    import csv
    for _r in csv.DictReader(open(CIDADES_RSSSF, encoding="utf-8")):
        FICHA_COMUM.setdefault(_r["codigo"], ({"cidade": _r["cidade"]}, f"{_r['fonte']}, {_r['coleta']} {_r['anos']}"))


def corrigir_ficha(f: dict) -> dict:
    """Aplica FICHA_COMUM e a grafia da cidade (cidade_pt) a uma ficha do ogol (com "id")."""
    f.update(FICHA_COMUM.get(str(f.get("id")), ({}, ""))[0])
    f["cidade"] = cidade_pt(f.get("cidade"))
    return f


def ler() -> dict[str, dict]:
    return json.loads(ARQUIVO.read_text(encoding="utf-8")) if ARQUIVO.exists() else {}


def acrescentar(clubes: dict[str, dict], slug: str) -> None:
    """clubes: código -> {clube, uf, cidade}. Não troca o nome de quem já está no cadastro."""
    reg = ler()
    for i, c in clubes.items():
        atual = reg.setdefault(i, {"clube": c["clube"], "uf": c.get("uf"), "cidade": c.get("cidade"), "competicoes": []})
        atual.update(FICHA_COMUM.get(i, ({}, ""))[0])
        atual["cidade"] = cidade_pt(atual.get("cidade"))
        if slug not in atual["competicoes"]:
            atual["competicoes"].append(slug)
    ARQUIVO.parent.mkdir(parents=True, exist_ok=True)
    ARQUIVO.write_text(json.dumps(dict(sorted(reg.items())), ensure_ascii=False, indent=1), encoding="utf-8")
