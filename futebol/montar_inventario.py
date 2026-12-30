"""Monta docs/inventario/inventario-<confederação>.html (e o índice inventario.html): a lista de todas as competições (masculino adulto) que existem ou existiram,
para ver o que o Clube Analítico já tem, o que falta e em que ordem buscar. Só a lista: nome, divisão, tipo, período e
fonte; a pesquisa de cada uma (edições, jogos) é trabalho dos agentes de coleta depois.

Fonte: docs/inventario/competicoes.csv (ponto-e-vírgula; uma linha por competição e divisão). Colunas próprias:
  - slug: liga a linha à competição do projeto; a situação sai sozinha dela:
      no site (LIBERADAS ou Série A/B), no banco (ainda não no site), coletada (pacote em data/coleta, fora do banco),
      falta (sem slug ou slug sem nada);
  - parte_de: id da competição de que esta é parte (turno, liga paralela, edição homologada, fase). Não é campeonato à
    parte: conta à parte nos totais, e relacao diz o que ela representa. Se já está no site dentro do pai, o slug é o do pai.
Os nomes das subdivisões (estado, província, departamento...) vêm de docs/inventario/subdivisoes.csv (pais;uf;nome;termo).

Fora do inventário (decisão do Guilherme, 23/12/2026): amistosos, torneios de convite e campeonatos amadores
(juntar_inventario.py já os tira).

Prioridade (para a ordem de coleta), de 1 a 7:
  1 ativas globais, intercontinentais, continentais e nacionais; 2 ativas internacionais e regionais, e a 1ª divisão dos
  estaduais; 3 as outras ativas (acesso, copas estaduais, locais); 4 extintas de alcance global a regional; 5 extintas
  estaduais e locais; 6 de times reservas; 7 partes de outras competições. Dentro de cada uma: alcance (do global ao
  local), tipo (liga antes de copa), divisão e anos de história (mais longa primeiro).

No topo, a escolha de confederação e de país (o Brasil abre primeiro); os totais seguem o recorte escolhido.

Uso: python -X utf8 futebol/montar_inventario.py
"""
import csv
import html
import json
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PASTA = ROOT / "docs" / "inventario"
sys.path.insert(0, str(ROOT))

# na ordem da página: o mundo, depois cada confederação (as continentais e os países pelo ranking do plano de coleta)
PAISES = {"MUNDO": "Mundo (globais e intercontinentais)", "CONMEBOL": "América do Sul (continentais e internacionais)",
          "BRA": "Brasil", "ARG": "Argentina", "COL": "Colômbia", "URU": "Uruguai", "ECU": "Equador", "PAR": "Paraguai",
          "VEN": "Venezuela", "CHI": "Chile", "PER": "Peru", "BOL": "Bolívia",
          # UEFA, pelo coeficiente de países (foto de 24/11/2026, coleta/comum-europa/COMECE-AQUI.md); os extintos logo depois
          # do sucessor
          "UEFA": "Europa (continentais e internacionais)",
          "ENG": "Inglaterra", "ITA": "Itália", "ESP": "Espanha", "GER": "Alemanha", "GDR": "Alemanha Oriental",
          "SAA": "Sarre", "FRA": "França", "POR": "Portugal", "BEL": "Bélgica", "NED": "Holanda", "TUR": "Turquia",
          "GRE": "Grécia", "CZE": "Tchéquia", "TCH": "Tchecoslováquia", "POL": "Polônia", "NOR": "Noruega",
          "DEN": "Dinamarca", "CYP": "Chipre", "SUI": "Suíça", "AUT": "Áustria", "HUN": "Hungria", "CRO": "Croácia",
          "SWE": "Suécia", "SCO": "Escócia", "ROU": "Romênia", "UKR": "Ucrânia", "AZE": "Azerbaijão", "ISR": "Israel",
          "SVN": "Eslovênia", "SVK": "Eslováquia", "BUL": "Bulgária", "SRB": "Sérvia", "YUG": "Iugoslávia",
          "RUS": "Rússia", "URS": "União Soviética", "ISL": "Islândia", "IRL": "Irlanda", "ARM": "Armênia",
          "LVA": "Letônia", "BIH": "Bósnia", "KVX": "Kosovo", "FIN": "Finlândia", "KAZ": "Cazaquistão",
          "LIE": "Liechtenstein", "MDA": "Moldávia", "FRO": "Ilhas Faroé", "ALB": "Albânia", "MKD": "Macedônia do Norte",
          "BLR": "Belarus", "LTU": "Lituânia", "GIB": "Gibraltar", "AND": "Andorra", "MLT": "Malta", "EST": "Estônia",
          "GEO": "Geórgia", "NIR": "Irlanda do Norte", "LUX": "Luxemburgo", "MNE": "Montenegro", "WAL": "País de Gales",
          "SMR": "San Marino",
          # OFC, pelo ranking FIFA de 18/11/2026 (coleta/comum-oceania/COMECE-AQUI.md); Tuvalu e Kiribati (fora da FIFA) no fim, e Niue e Palau (D-282, 30/12/2026) depois
          "OFC": "Oceania (continentais e internacionais)",
          "NZL": "Nova Zelândia", "SOL": "Ilhas Salomão", "FIJ": "Fiji", "NCL": "Nova Caledônia", "TAH": "Taiti",
          "VAN": "Vanuatu", "PNG": "Papua-Nova Guiné", "COK": "Ilhas Cook", "SAM": "Samoa", "ASA": "Samoa Americana",
          "TGA": "Tonga", "TUV": "Tuvalu", "KIR": "Kiribati", "NIU": "Niue", "PLW": "Palau",
          # CONCACAF, pelo ranking FIFA de 18/11/2026 (coleta/comum-concacaf/COMECE-AQUI.md, 3.1); as Antilhas Holandesas
          # (extintas em 2010) logo depois de Curaçao; as 6 de fora da FIFA no fim
          "CONCACAF": "América do Norte, Central e Caribe (continentais e internacionais)",
          "MEX": "México", "USA": "Estados Unidos", "CAN": "Canadá", "PAN": "Panamá", "CRC": "Costa Rica",
          "JAM": "Jamaica", "HON": "Honduras", "CUW": "Curaçao", "ANT": "Antilhas Holandesas", "HAI": "Haiti",
          "GUA": "Guatemala", "SLV": "El Salvador", "TRI": "Trinidad e Tobago", "SUR": "Suriname",
          "NCA": "Nicarágua", "DOM": "República Dominicana", "GUY": "Guiana", "SKN": "São Cristóvão e Névis",
          "PUR": "Porto Rico", "CUB": "Cuba", "LCA": "Santa Lúcia", "ATG": "Antígua e Barbuda",
          "VIN": "São Vicente e Granadinas", "GRN": "Granada", "BER": "Bermudas", "BRB": "Barbados",
          "MSR": "Montserrat", "BLZ": "Belize", "ARU": "Aruba", "DMA": "Dominica", "CAY": "Ilhas Cayman",
          "TCA": "Turks e Caicos", "VIR": "Ilhas Virgens Americanas", "BAH": "Bahamas",
          "VGB": "Ilhas Virgens Britânicas", "AIA": "Anguila", "GUF": "Guiana Francesa", "GLP": "Guadalupe",
          "MTQ": "Martinica", "SXM": "Sint Maarten", "SMN": "Saint-Martin", "BON": "Bonaire",
          # AFC, pelo ranking de clubes da AFC de 25/11/2026 (coleta/comum-asia/COMECE-AQUI.md, 3); as Marianas do Norte
          # (membro associado, sem ranking) no fim
          "AFC": "Ásia (continentais e internacionais)",
          "KSA": "Arábia Saudita", "JPN": "Japão", "KOR": "Coreia do Sul", "UAE": "Emirados Árabes Unidos", "IRN": "Irã",
          "QAT": "Catar", "THA": "Tailândia", "MAS": "Malásia", "AUS": "Austrália", "UZB": "Uzbequistão", "CHN": "China",
          "IRQ": "Iraque", "JOR": "Jordânia", "VIE": "Vietnã", "SGP": "Singapura", "IDN": "Indonésia", "CAM": "Camboja",
          "OMA": "Omã", "KUW": "Kuwait", "BHR": "Bahrein", "TKM": "Turcomenistão", "HKG": "Hong Kong", "LIB": "Líbano",
          "IND": "Índia", "KGZ": "Quirguistão", "TJK": "Tajiquistão", "BAN": "Bangladesh", "PHI": "Filipinas",
          "TPE": "Taipé Chinesa", "SYR": "Síria", "MYA": "Mianmar", "MNG": "Mongólia", "BHU": "Butão",
          "PRK": "Coreia do Norte", "MDV": "Maldivas", "PLE": "Palestina", "BRU": "Brunei", "LAO": "Laos", "MAC": "Macau",
          "AFG": "Afeganistão", "NEP": "Nepal", "TLS": "Timor-Leste", "SRI": "Sri Lanka", "YEM": "Iêmen",
          "PAK": "Paquistão", "GUM": "Guam", "NMI": "Ilhas Marianas do Norte",
          # CAF, pelo ranking de 5 anos da CAF 2026-27, com o ranking FIFA de 18/11/2026 nos empates e nos sem ponto
          # (coleta/comum-africa/COMECE-AQUI.md, 3); Zanzibar (membro associado) logo depois da Tanzânia
          "CAF": "África (continentais e internacionais)",
          "EGY": "Egito", "MAR": "Marrocos", "ALG": "Argélia", "RSA": "África do Sul", "TAN": "Tanzânia",
          "ZAN": "Zanzibar", "TUN": "Tunísia", "ANG": "Angola", "COD": "RD Congo", "SDN": "Sudão", "MLI": "Mali",
          "CIV": "Costa do Marfim", "NGA": "Nigéria", "LBY": "Líbia", "CGO": "Congo", "ZAM": "Zâmbia", "GHA": "Gana",
          "GUI": "Guiné", "MTN": "Mauritânia", "BOT": "Botsuana", "SEN": "Senegal", "CMR": "Camarões", "KEN": "Quênia",
          "UGA": "Uganda", "MOZ": "Moçambique", "TOG": "Togo", "NIG": "Níger", "SWZ": "Essuatíni", "BFA": "Burkina Faso",
          "CPV": "Cabo Verde", "BEN": "Benin", "GAB": "Gabão", "COM": "Comores", "GAM": "Gâmbia",
          "EQG": "Guiné Equatorial", "MAD": "Madagascar", "GNB": "Guiné-Bissau", "RWA": "Ruanda", "ZIM": "Zimbábue",
          "NAM": "Namíbia", "MWI": "Malawi", "SLE": "Serra Leoa", "BDI": "Burundi", "LBR": "Libéria", "ETH": "Etiópia",
          "LES": "Lesoto", "CTA": "República Centro-Africana", "SSD": "Sudão do Sul", "MRI": "Maurício", "CHA": "Chade",
          "ERI": "Eritreia", "STP": "São Tomé e Príncipe", "DJI": "Djibuti", "SOM": "Somália", "SEY": "Seicheles"}
# a preposição do título ("Províncias da Argentina", "Estados do Brasil", "Distritos de Portugal"); o padrão é "do"
PREPOSICAO = {"ARG": "da", "COL": "da", "VEN": "da", "BOL": "da",
              "ENG": "da", "ITA": "da", "ESP": "da", "GER": "da", "GDR": "da", "FRA": "da", "BEL": "da", "HOL": "da",
              "TUR": "da", "GRE": "da", "CZE": "da", "TCH": "da", "POL": "da", "NOR": "da", "DEN": "da", "SUI": "da",
              "AUT": "da", "HUN": "da", "CRO": "da", "SWE": "da", "SCO": "da", "ROU": "da", "UKR": "da", "SVN": "da",
              "SVK": "da", "BUL": "da", "SRB": "da", "YUG": "da", "RUS": "da", "URS": "da", "ISL": "da", "IRL": "da",
              "ARM": "da", "LVA": "da", "BIH": "da", "FIN": "da", "MDA": "da", "ALB": "da", "MKD": "da", "LTU": "da",
              "EST": "da", "GEO": "da", "NIR": "da", "NED": "da", "BLR": "de", "POR": "de", "ISR": "de", "KVX": "do",
              "CYP": "do", "AZE": "do", "KAZ": "do", "LIE": "de", "FRO": "das", "GIB": "de", "AND": "de", "MLT": "de",
              "LUX": "de", "MNE": "de", "WAL": "do", "SMR": "de", "SAA": "do",
              "NZL": "da", "SOL": "das", "FIJ": "de", "NCL": "da", "TAH": "do", "VAN": "de", "PNG": "de", "COK": "das",
              "SAM": "de", "ASA": "da", "TGA": "de", "TUV": "de", "KIR": "de", "NIU": "de", "PLW": "de",
              "USA": "dos", "CRC": "da", "JAM": "da", "HON": "de", "CUW": "de", "ANT": "das", "GUA": "da",
              "SLV": "de", "TRI": "de", "NCA": "da", "DOM": "da", "GUY": "da", "SKN": "de", "PUR": "de", "CUB": "de",
              "LCA": "de", "ATG": "de", "VIN": "de", "GRN": "de", "BER": "das", "BRB": "de", "MSR": "de",
              "BLZ": "de", "ARU": "de", "DMA": "da", "CAY": "das", "TCA": "de", "VIR": "das", "BAH": "das",
              "VGB": "das", "AIA": "de", "GUF": "da", "GLP": "de", "MTQ": "da", "SXM": "de", "SMN": "de",
              "BON": "de",
              "KSA": "da", "KOR": "da", "UAE": "dos", "THA": "da", "MAS": "da", "AUS": "da", "CHN": "da", "JOR": "da",
              "SGP": "de", "IDN": "da", "OMA": "de", "HKG": "de", "IND": "da", "BAN": "de", "PHI": "das", "TPE": "de",
              "SYR": "da", "MYA": "de", "MNG": "da", "PRK": "da", "MDV": "das", "PLE": "da", "BRU": "de", "MAC": "de",
              "TLS": "de", "GUM": "de", "NMI": "das",
              "MAR": "de", "ALG": "da", "RSA": "da", "TAN": "da", "ZAN": "de", "TUN": "da", "ANG": "de", "COD": "da",
              "CIV": "da", "NGA": "da", "LBY": "da", "ZAM": "da", "GHA": "de", "GUI": "da", "MTN": "da", "BOT": "de",
              "CMR": "de", "UGA": "de", "MOZ": "de", "SWZ": "de", "BFA": "de", "CPV": "de", "COM": "das", "GAM": "da",
              "EQG": "da", "MAD": "de", "GNB": "da", "RWA": "de", "NAM": "da", "SLE": "de", "LBR": "da", "ETH": "da",
              "CTA": "da", "MRI": "de", "ERI": "da", "STP": "de", "DJI": "de", "SOM": "da", "SEY": "das"}
CONFEDERACAO = {"MUNDO": "MUNDO", "CONMEBOL": "CONMEBOL", "BRA": "CONMEBOL", "ARG": "CONMEBOL", "COL": "CONMEBOL",
                "URU": "CONMEBOL", "ECU": "CONMEBOL", "PAR": "CONMEBOL", "VEN": "CONMEBOL", "CHI": "CONMEBOL",
                "PER": "CONMEBOL", "BOL": "CONMEBOL",
                **{p: "UEFA" for p in ("UEFA", "ENG", "ITA", "ESP", "GER", "GDR", "SAA", "FRA", "POR", "BEL", "NED", "TUR", "GRE", "CZE", "TCH", "POL", "NOR", "DEN", "CYP", "SUI", "AUT", "HUN", "CRO", "SWE", "SCO", "ROU", "UKR", "AZE", "ISR", "SVN", "SVK", "BUL", "SRB", "YUG", "RUS", "URS", "ISL", "IRL", "ARM", "LVA", "BIH", "KVX", "FIN", "KAZ", "LIE", "MDA", "FRO", "ALB", "MKD", "BLR", "LTU", "GIB", "AND", "MLT", "EST", "GEO", "NIR", "LUX", "MNE", "WAL", "SMR")},
                **{p: "OFC" for p in ("OFC", "NZL", "SOL", "FIJ", "NCL", "TAH", "VAN", "PNG", "COK", "SAM", "ASA", "TGA", "TUV", "KIR", "NIU", "PLW")},
                **{p: "CONCACAF" for p in ("CONCACAF", "MEX", "USA", "CAN", "PAN", "CRC", "JAM", "HON", "CUW", "ANT", "HAI", "GUA", "SLV", "TRI", "SUR", "NCA", "DOM", "GUY", "SKN", "PUR", "CUB", "LCA", "ATG", "VIN", "GRN", "BER", "BRB", "MSR", "BLZ", "ARU", "DMA", "CAY", "TCA", "VIR", "BAH", "VGB", "AIA", "GUF", "GLP", "MTQ", "SXM", "SMN", "BON")},
                **{p: "AFC" for p in ("AFC", "KSA", "JPN", "KOR", "UAE", "IRN", "QAT", "THA", "MAS", "AUS", "UZB", "CHN", "IRQ", "JOR", "VIE", "SGP", "IDN", "CAM", "OMA", "KUW", "BHR", "TKM", "HKG", "LIB", "IND", "KGZ", "TJK", "BAN", "PHI", "TPE", "SYR", "MYA", "MNG", "BHU", "PRK", "MDV", "PLE", "BRU", "LAO", "MAC", "AFG", "NEP", "TLS", "SRI", "YEM", "PAK", "GUM", "NMI")},
                **{p: "CAF" for p in ("CAF", "EGY", "MAR", "ALG", "RSA", "TAN", "ZAN", "TUN", "ANG", "COD", "SDN", "MLI", "CIV", "NGA", "LBY", "CGO", "ZAM", "GHA", "GUI", "MTN", "BOT", "SEN", "CMR", "KEN", "UGA", "MOZ", "TOG", "NIG", "SWZ", "BFA", "CPV", "BEN", "GAB", "COM", "GAM", "EQG", "MAD", "GNB", "RWA", "ZIM", "NAM", "MWI", "SLE", "BDI", "LBR", "ETH", "LES", "CTA", "SSD", "MRI", "CHA", "ERI", "STP", "DJI", "SOM", "SEY")}}
CONF_NOME = {"MUNDO": "Mundo", "CONMEBOL": "CONMEBOL (América do Sul)", "UEFA": "UEFA (Europa)", "CONCACAF": "CONCACAF (Américas do Norte e Central, Caribe)",
             "AFC": "AFC (Ásia)", "CAF": "CAF (África)", "OFC": "OFC (Oceania)"}
ESCOPOS = ["global", "intercontinental", "continental", "internacional", "nacional", "regional", "estadual", "local"]
ESCOPO_NOME = {"global": "Globais", "intercontinental": "Intercontinentais", "continental": "Continentais",
               "internacional": "Internacionais", "nacional": "Nacionais", "regional": "Regionais",
               "estadual": "Estaduais", "local": "Ligas de cidade"}
AMPLOS = ("global", "intercontinental", "continental", "nacional")
TIPOS = ["liga", "copa", "supercopa", "selecoes", "reservas", "turno"]
TIPO_NOME = {"liga": "liga", "copa": "copa", "supercopa": "supercopa", "selecoes": "seleções", "reservas": "reservas",
             "turno": "turno"}
SITUACAO = {"site": "no site", "banco": "no banco", "coletada": "coletada", "falta": "falta"}
NIVEIS = {1: "Ativas · globais, intercontinentais, continentais e nacionais",
          2: "Ativas · internacionais, regionais e a liga do topo dos estaduais",
          3: "Ativas · divisões de acesso, copas estaduais e ligas de cidade", 4: "Extintas de alcance amplo",
          5: "Extintas estaduais e locais", 6: "Times reservas",
          7: "Partes de outras competições (turnos, ligas paralelas, fases)"}
NIVEL_DICA = {1: "o topo do mundo, de cada continente e de cada país, e as copas nacionais que seguem vivas",
              2: "as copas internacionais e regionais vivas e a elite de cada estado ou província",
              3: "segunda divisão para baixo, as copas e supercopas estaduais e as ligas de cidade vivas",
              4: "o que já acabou mas valia para o mundo, um continente, um país ou uma região inteira",
              5: "divisões, copas e ligas de estados, províncias e cidades que acabaram",
              6: "campeonatos de times reservas (aspirantes, segundos quadros)",
              7: "não são campeonatos à parte: cada uma diz de qual faz parte e o que representa",
}
ANO = 2026


def situacoes() -> dict[str, str]:
    """slug -> site | banco | coletada."""
    import gerar_dashboard_v2 as g
    no_site = set(g.LIBERADAS) | set(g.COMPETICOES)
    no_banco = {s for (s,) in sqlite3.connect(g.DB).execute("SELECT slug FROM competicao")}
    coletadas = {json.loads(f.read_text(encoding="utf-8"))["slug"] for f in (ROOT / "data" / "coleta").glob("*/pacote/competicao.json")}
    saida = {s: "coletada" for s in coletadas}
    saida.update({s: "banco" for s in no_banco})
    saida.update({s: "site" for s in no_site if s in no_banco})
    return saida


def subdivisoes() -> tuple[dict, dict]:
    """(pais, uf) -> nome; pais -> termo mais usado (estado, província...)."""
    nomes, termos = {}, defaultdict(Counter)
    for x in csv.DictReader(open(PASTA / "subdivisoes.csv", encoding="utf-8"), delimiter=";"):
        nomes[(x["pais"], x["uf"])] = x["nome"]
        termos[x["pais"]][x["termo"]] += 1
    return nomes, {p: c.most_common(1)[0][0] for p, c in termos.items()}


def plural(termo: str) -> str:
    """"associação regional" -> "Associações regionais", "condado" -> "Condados" (palavra por palavra)."""
    def uma(w: str) -> str:
        if w in ("de", "do", "da", "dos", "das"):
            return w
        for fim, novo in (("ão", "ões"), ("al", "ais"), ("el", "éis"), ("il", "is"), ("ol", "óis")):
            if w.endswith(fim):
                return w[: -len(fim)] + novo
        return w + "s"
    t = " ".join(uma(w) for w in termo.split())
    return t[0].upper() + t[1:]


def anos(x: dict) -> int:
    i = int(x["inicio"]) if x["inicio"].isdigit() else None
    f = ANO if x["fim"] == "atual" else int(x["fim"]) if x["fim"].isdigit() else i
    return (f - i + 1) if i and f else 0


# divisão da liga ativa mais alta de cada subdivisão: a divisao é o nível nacional, então o topo de um estado pode ser 5 ou 6
TOPO: dict = {}


def arquivo(conf: str) -> str:
    """Uma página por confederação (inventario-uefa.html); inventario.html é o índice."""
    return f"inventario-{conf.lower()}.html"


def prioridade(x: dict) -> int:
    reservas = x["tipo"] == "reservas"
    if x["parte_de"]:
        return 7
    if reservas:
        return 6
    if x["fim"] == "atual":
        if x["escopo"] in AMPLOS:
            return 1
        return 2 if x["escopo"] in ("internacional", "regional") or (
            x["escopo"] == "estadual" and x["tipo"] == "liga" and x["divisao"] == TOPO.get((x["pais"], x["uf"]))) else 3
    return 4 if x["escopo"] in AMPLOS + ("internacional", "regional") or x["tipo"] == "selecoes" else 5


def ordem(x: dict):
    return (ESCOPOS.index(x["escopo"]) if x["escopo"] in ESCOPOS else 9, TIPOS.index(x["tipo"]) if x["tipo"] in TIPOS else 9,
            int(x["divisao"]) if x["divisao"].isdigit() else 99, -anos(x), x["nome"])


# ordem de importância (pedido do Guilherme de 30/12/2026; refeita com as decisões D-272 a D-279 da revisão de 30/12), nas fases
# do plano único de coleta (docs/coleta/plano-de-coleta.md, 1): 1ª divisão, copa nacional, 2ª divisão e o resto, com as
# continentais na frente (as extintas logo depois das ativas) e o histórico depois do que está vivo. Nas camadas de liga, o
# nível (divisão) vem primeiro e depois o ranking dos países (a ordem de PAISES): todos os 3ºs níveis antes dos 4ºs. Nas outras,
# o ranking dos países. A copa principal de cada país, a classe das internacionais, as marcas e a ordem do MUNDO são escolhas
# à mão, em relacoes_inventario.py (COPA_PRINCIPAL, INTERNACIONAL, MARCAS, ORDEM_MUNDO).
CAMADAS = {1: "continentais oficiais ativas", 2: "continentais oficiais extintas", 3: "1ª divisão nacional",
           4: "copa nacional principal", 5: "2ª divisão nacional", 6: "internacionais de zona",
           7: "1ªs divisões de outra época", 8: "2ªs divisões e copas principais de outra época",
           9: "3ª a 5ª divisão, ligas regionais e estaduais ativas",
           10: "outros torneios nacionais ativos (supercopa, copa da liga, outras copas) e internacionais menores",
           11: "copas regionais e estaduais ativas", 12: "ligas ativas do 6º nível para baixo (níveis históricos)",
           13: "históricas de alcance amplo (nacionais e regionais extintas)", 14: "históricas estaduais e locais",
           15: "seleções regionais", 16: "times reservas"}
# o MUNDO tem nomes próprios nas 3 camadas que usa (D-297: os passos do agente "continentais e mundo")
CAMADAS_MUNDO = {1: "mundiais e intercontinentais principais (passo 1, antes das camadas 1 das confederações)",
                 2: "outras intercontinentais oficiais (passo 3, com as camadas 2 das confederações)",
                 6: "intercontinentais e internacionais menores (passo 4, com as camadas 6 das confederações)"}
# nas camadas de liga a divisão vem antes do país; nas históricas (13 e 14) a copa não vai mais atrás das ligas (D-298)
CAMADAS_DE_LIGA = (3, 5, 7, 9, 12)
EXTINTOS = ("YUG", "URS", "TCH", "GDR", "SAA", "ANT")


def escolhas() -> tuple[dict, dict, dict, list]:
    """As escolhas à mão de relacoes_inventario.py: copa principal, classe das internacionais, marcas e a ordem do MUNDO."""
    sys.path.insert(0, str(ROOT / "futebol"))
    import relacoes_inventario as r
    # os passos do MUNDO, as copas de outra época e as camadas dadas à mão ficam em MAO
    MAO.update(passo=getattr(r, "PASSO_MUNDO", {}), epoca=getattr(r, "COPA_EPOCA", {}), camada=getattr(r, "CAMADA_A_MAO", {}))
    return (getattr(r, "COPA_PRINCIPAL", {}), getattr(r, "INTERNACIONAL", {}), getattr(r, "MARCAS", {}),
            getattr(r, "ORDEM_MUNDO", []))


MAO: dict = {}
# divisão mais alta viva de cada subdivisão (pais, escopo, uf), para a camada 5 (RC5-546)
TOPO_VIVO: dict = {}


def camada(x: dict, copa: dict, inter: dict) -> int:
    viva = x["fim"] == "atual" or x["pais"] in EXTINTOS
    if x["tipo"] == "reservas":   # pelo tipo, não pelo nome (RC5-528)
        return 16
    if x["tipo"] == "selecoes":
        return 15
    mao = MAO.get("camada", {}).get(x["pais"], {}).get((x["uf"], x["nome"]))
    if mao:
        return mao
    if x["pais"] == "MUNDO":   # o MUNDO em passos (D-297), na ordem de ORDEM_MUNDO dentro de cada um
        return MAO.get("passo", {}).get(x["nome"], 6)
    if x["escopo"] in ("global", "intercontinental", "continental"):
        return 1 if x["fim"] == "atual" else 2
    if x["escopo"] == "internacional":
        classe = inter.get(x["pais"], {}).get(x["nome"], "menor")
        if classe == "continental":   # as copas sub-regionais da própria confederação (D-300)
            return 1 if x["fim"] == "atual" else 2
        if classe == "zona":
            return 6
        return 10 if x["fim"] == "atual" else 13
    if (x["uf"], x["nome"]) == copa.get(x["pais"]):
        return 4
    if (x["uf"], x["nome"]) in MAO.get("epoca", {}).get(x["pais"], []):
        return 8   # a copa principal de outra época (D-298)
    if x["tipo"] == "liga" and x["divisao"] == "1" and x["escopo"] == "nacional" and (viva or x["pais"] in ("NIU", "PLW")):
        return 3   # Niue e Palau na cauda da camada das 1ªs divisões, mesmo extintas (D-282)
    # 2º nível nacional (RC5-546): a liga nacional ou regional de divisão 2 e, nas subdivisões, só a que é o topo da
    # subdivisão (as ligas paralelas que formam o 2º nível: NPL da Austrália, regionais do Mali, Bósnia); os estaduais do
    # Brasil ficam fora, porque seguem a divisão do estado (a Série B fica na 5: RC5-559)
    if x["tipo"] == "liga" and x["divisao"] == "2" and (x["escopo"] in ("nacional", "regional") or (
            x["pais"] != "BRA" and TOPO_VIVO.get((x["pais"], x["escopo"], x["uf"])) == 2)):
        if viva:
            return 5
        if x["escopo"] in ("nacional", "regional"):
            return 8   # as 2ªs divisões de outra época (D-298)
    if x["tipo"] == "liga" and x["divisao"] == "1" and not viva:
        return 7
    if x["fim"] == "atual":
        if x["tipo"] == "liga":
            return 9 if not x["divisao"].isdigit() or int(x["divisao"]) <= 5 else 12
        return 10 if x["escopo"] == "nacional" else 11
    return 13 if x["escopo"] in ("nacional", "regional") else 14


def escrever_ordem(linhas: list) -> Counter:
    """docs/inventario/ordem-de-importancia.csv: as competições (sem as partes, que vão com o pai) na ordem de importância,
    por confederação e, dentro dela, por país."""
    inteiras = [x for x in linhas if not x["parte_de"]]
    copa, inter, marcas, ordem_mundo = escolhas()
    chaves = {(x["pais"], x["uf"], x["nome"]) for x in inteiras}
    for pais, (uf, nome) in copa.items():
        if (pais, uf, nome) not in chaves:
            print(f"  AVISO COPA_PRINCIPAL sem linha: {pais} {uf} {nome}")
    for pais, d in marcas.items():
        for (uf, nome) in d:
            if (pais, uf, nome) not in chaves:
                print(f"  AVISO MARCAS sem linha: {pais} {uf} {nome}")
    for pais, d in inter.items():
        for nome in d:
            if (pais, "", nome) not in chaves:
                print(f"  AVISO INTERNACIONAL sem linha: {pais} {nome}")
    for nome in ordem_mundo:
        if ("MUNDO", "", nome) not in chaves:
            print(f"  AVISO ORDEM_MUNDO sem linha: {nome}")
    for pais, d in MAO.get("epoca", {}).items():
        for (uf, nome) in d:
            if (pais, uf, nome) not in chaves:
                print(f"  AVISO COPA_EPOCA sem linha: {pais} {uf} {nome}")
    for pais, d in MAO.get("camada", {}).items():
        for (uf, nome) in d:
            if (pais, uf, nome) not in chaves:
                print(f"  AVISO CAMADA_A_MAO sem linha: {pais} {uf} {nome}")
    for x in inteiras:
        if x["pais"] == "MUNDO" and x["nome"] not in ordem_mundo:
            print(f"  AVISO linha do MUNDO fora de ORDEM_MUNDO: {x['nome']}")
    TOPO_VIVO.clear()
    for x in inteiras:
        if x["tipo"] == "liga" and x["divisao"].isdigit() and (x["fim"] == "atual" or x["pais"] in EXTINTOS):
            k = (x["pais"], x["escopo"], x["uf"])
            TOPO_VIVO[k] = min(TOPO_VIVO.get(k, 99), int(x["divisao"]))
    for x in inteiras:
        x["camada"] = camada(x, copa, inter)
        x["marca"] = marcas.get(x["pais"], {}).get((x["uf"], x["nome"]), "")
    rank = {p: i for i, p in enumerate(PAISES)}
    mundo = {n: i for i, n in enumerate(ordem_mundo)}

    def chave_(x: dict):
        div = int(x["divisao"]) if x["camada"] in CAMADAS_DE_LIGA and x["divisao"].isdigit() else 99
        if x["camada"] == 7:   # as nacionais de outra época de todos os países antes das regionais, estaduais e locais
            div = ESCOPOS.index(x["escopo"]) if x["escopo"] in ESCOPOS else 9
        return (x["camada"], mundo.get(x["nome"], 999) if x["pais"] == "MUNDO" else 0, div, rank.get(x["pais"], 999),
                ESCOPOS.index(x["escopo"]) if x["escopo"] in ESCOPOS else 9, -anos(x), x["nome"])
    confs = sorted({x["conf"] for x in inteiras}, key=lambda c: min(rank.get(x["pais"], 999) for x in inteiras if x["conf"] == c))
    campos = ["conf", "pos_conf", "camada", "nome_camada", "marca", "pais", "pos_pais", "escopo", "uf", "nome", "divisao",
              "tipo", "inicio", "fim", "situacao", "coleta", "slug", "id", "fonte"]
    n = Counter()
    with open(PASTA / "ordem-de-importancia.csv", "w", encoding="utf-8", newline="") as s:
        w = csv.DictWriter(s, fieldnames=campos, delimiter=";", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for c in confs:
            no_pais = Counter()
            for i, x in enumerate(sorted((x for x in inteiras if x["conf"] == c), key=chave_), 1):
                no_pais[x["pais"]] += 1
                w.writerow({**x, "pos_conf": i, "nome_camada": (CAMADAS_MUNDO if c == "MUNDO" else CAMADAS)[x["camada"]], "pos_pais": no_pais[x["pais"]],
                            "coleta": "temos" if x["sit"] != "falta" else "falta"})
                n[(c, x["camada"], x["sit"] != "falta")] += 1
    return n


def main() -> None:
    linhas = list(csv.DictReader(open(PASTA / "competicoes.csv", encoding="utf-8"), delimiter=";"))
    por_id = {x["id"]: x for x in linhas}
    sub, termo_do_pais = subdivisoes()
    faltam_sub = sorted({(x["pais"], x["uf"]) for x in linhas if x["uf"] and (x["pais"], x["uf"]) not in sub})
    assert not faltam_sub, f"subdivisões fora de subdivisoes.csv: {faltam_sub}"
    sit = situacoes()
    for x in linhas:
        if x["escopo"] == "estadual" and x["tipo"] == "liga" and x["fim"] == "atual" and not x["parte_de"] \
                and x["divisao"].isdigit():
            k = (x["pais"], x["uf"])
            TOPO[k] = min(TOPO.get(k, x["divisao"]), x["divisao"], key=int)
    for x in linhas:
        x["sit"] = sit.get(x["slug"].strip(), "falta") if x["slug"].strip() else "falta"
        x["p"] = prioridade(x)
        x["conf"] = CONFEDERACAO.get(x["pais"], x["pais"])
    inteiras = [x for x in linhas if not x["parte_de"]]
    total = Counter(x["sit"] for x in inteiras)
    e = html.escape
    nome_pais = lambda p: PAISES.get(p, p)
    nome_sub = lambda x: sub.get((x["pais"], x["uf"]), x["uf"])

    def periodo(x: dict) -> str:
        i, f = x["inicio"].strip(), x["fim"].strip()
        f = "hoje" if f == "atual" else f
        return f"{i}–{f}" if i and f and f != i else i or ("até " + f if f else "")

    def onde(x: dict) -> str:
        return f"{nome_pais(x['pais'])} · {nome_sub(x)}" if x["uf"] else f"{nome_pais(x['pais'])} · {x['escopo']}"

    def linha(x: dict, com_onde: bool) -> str:
        div = f'<span class="div">{e(x["divisao"])}ª div.</span>' if x["divisao"].strip() else ""
        obs = f'<small>{e(x["observacao"])}</small>' if x["observacao"].strip() else ""
        pai = por_id.get(x["parte_de"])
        rel = (f'<small class="rel">↳ parte de <b>{e(pai["nome"])}</b>{" (" + e(nome_sub(pai)) + ")" if pai["uf"] else ""}: '
               f'{e(x["relacao"])}</small>') if pai else ""
        lugar = f'<span class="onde">{e(onde(x))}</span>' if com_onde else ""
        fonte = f'<a href="{e(x["fonte"])}" target="_blank" rel="noopener">fonte</a>' if x["fonte"].strip() else ""
        busca = " ".join((x["nome"], x["observacao"], x["relacao"], x["uf"], nome_sub(x) if x["uf"] else "", nome_pais(x["pais"]))).lower()
        return (f'<li class="c s-{x["sit"]}{" filho" if pai else ""}" data-sit="{x["sit"]}" data-tipo="{e(x["tipo"])}" '
                f'data-parte="{1 if pai else 0}" data-p="{x["p"]}" data-pais="{e(x["pais"])}" data-conf="{e(x["conf"])}" '
                f'data-busca="{e(busca)}">'
                f'<span class="sit">{SITUACAO[x["sit"]]}</span>'
                f'<span class="nome"><b>{e(x["nome"])}</b>{div}<span class="tipo t-{e(x["tipo"])}">{e(TIPO_NOME.get(x["tipo"], x["tipo"]))}</span>'
                f'<span class="pri p{x["p"]}" title="{e(NIVEIS[x["p"]])}">P{x["p"]}</span>{lugar}{rel}{obs}</span>'
                f'<span class="per">{e(periodo(x))}{" · extinta" if x["fim"] not in ("atual", "") else ""}</span>{fonte}</li>')

    def resumo(xs: list) -> str:
        ints = [x for x in xs if not x["parte_de"]]
        c = Counter(x["sit"] for x in ints)
        partes = len(xs) - len(ints)
        return (f'<span class="res">{len(ints)} · temos {len(ints) - c["falta"]} · falta {c["falta"]}'
                f'{f" · +{partes} partes" if partes else ""}</span>')

    def em_ordem(xs: list) -> list:
        """Na visão por local: cada parte logo abaixo da competição de que faz parte (quando ela está no grupo)."""
        ids = {x["id"] for x in xs}
        filhos = defaultdict(list)
        for x in xs:
            if x["parte_de"] in ids:
                filhos[x["parte_de"]].append(x)
        saida = []

        def com_filhos(x: dict) -> None:   # parte de parte (o Torneo Regional, do Nacional, da Primera) vem logo abaixo
            saida.append(x)
            for f in sorted(filhos[x["id"]], key=ordem):
                com_filhos(f)
        for x in sorted((x for x in xs if x["parte_de"] not in ids), key=ordem):
            com_filhos(x)
        return saida

    def montar(linhas: list, conf: str, confs: list) -> str:
        """A página de uma confederação: só as linhas dela; a escolha de confederação leva às outras páginas."""
        inteiras = [x for x in linhas if not x["parte_de"]]
        total = Counter(x["sit"] for x in inteiras)
        # visão por prioridade
        pri = []
        for n, nome in NIVEIS.items():
            xs = sorted((x for x in linhas if x["p"] == n), key=ordem)
            pri.append(f'<section class="nivel" data-n="{n}"><h2><span class="pri p{n}">P{n}</span> {e(nome)} {resumo(xs)}</h2>'
                       f'<p class="dica">{e(NIVEL_DICA[n])}</p><ul>' + "".join(linha(x, True) for x in xs) + "</ul></section>")

        # visão por local
        loc = []
        por_pais = defaultdict(list)
        for x in linhas:
            por_pais[x["pais"]].append(x)
        paises = sorted(por_pais, key=lambda p: (list(PAISES).index(p) if p in PAISES else 99, p))
        for pais in paises:
            xs = por_pais[pais]
            loc.append(f'<section class="pais" data-pais="{e(pais)}"><h2>{e(nome_pais(pais))} {resumo(xs)}</h2>')
            for esc_ in ESCOPOS:
                ys = [x for x in xs if x["escopo"] == esc_]
                if not ys:
                    continue
                titulo = ESCOPO_NOME[esc_]
                if esc_ == "estadual" and pais in termo_do_pais:
                    titulo = f'{plural(termo_do_pais[pais])} {PREPOSICAO.get(pais, "do")} {nome_pais(pais)}'
                loc.append(f'<h3>{e(titulo)} {resumo(ys)}</h3>')
                if esc_ in ("estadual", "local"):
                    por_uf = defaultdict(list)
                    for y in ys:
                        por_uf[y["uf"]].append(y)
                    for uf in sorted(por_uf, key=lambda u: sub.get((pais, u), u)):
                        loc.append(f'<details open><summary>{e(sub.get((pais, uf), uf))} {resumo(por_uf[uf])}</summary><ul>'
                                   + "".join(linha(z, False) for z in em_ordem(por_uf[uf])) + "</ul></details>")
                else:
                    loc.append("<ul>" + "".join(linha(y, False) for y in em_ordem(ys)) + "</ul>")
            loc.append("</section>")

        niveis_tot = Counter(x["p"] for x in linhas)
        faltam_nivel = Counter(x["p"] for x in linhas if x["sit"] == "falta")
        quadro = "".join(f'<tr><td><span class="pri p{n}">P{n}</span></td><td>{e(nome)}</td><td id="n{n}">{niveis_tot[n]}</td>'
                         f'<td id="f{n}">{faltam_nivel[n]}</td></tr>' for n, nome in NIVEIS.items())
        op_conf = "".join(f'<option value="{e(arquivo(c))}"{" selected" if c == conf else ""}>{e(CONF_NOME.get(c, c))}</option>'
                          for c in confs)
        op_pais = "".join(f'<option value="{e(p)}" data-conf="{e(CONFEDERACAO.get(p, p))}">{e(nome_pais(p))}</option>' for p in paises)
        pais0 = "BRA" if "BRA" in paises else ""   # a CONMEBOL abre no Brasil; as outras, em todos os países

        pagina = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Inventário · {e(CONF_NOME.get(conf, conf))}</title><style>
:root{{--bg:#f6f7f4;--card:#fff;--txt:#17201a;--sub:#5d6b62;--linha:#e2e7e1;--site:#15803d;--banco:#2563eb;--colet:#b45309;--falta:#b91c1c;--rel:#7c3aed}}
@media (prefers-color-scheme:dark){{:root{{--bg:#0d1511;--card:#131e18;--txt:#e7efe9;--sub:#93a59a;--linha:#22332a;--site:#4ade80;--banco:#60a5fa;--colet:#fbbf24;--falta:#f87171;--rel:#c4b5fd}}}}
*{{box-sizing:border-box}}[hidden]{{display:none!important}}body{{margin:0;font:14px/1.45 system-ui,-apple-system,Segoe UI,sans-serif;background:var(--bg);color:var(--txt)}}
main{{max-width:1000px;margin:0 auto;padding:20px max(16px,env(safe-area-inset-left))}}
h1{{font-size:22px;margin:0 0 4px}}p.sub{{color:var(--sub);margin:0 0 14px;max-width:75ch}}
.recorte{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}}
.recorte select,.filtros input{{font:inherit;padding:8px 10px;border:1px solid var(--linha);border-radius:8px;background:var(--card);color:var(--txt)}}
.recorte select{{flex:1 1 200px;max-width:100%}}
.filtros{{position:sticky;top:0;z-index:2;display:flex;flex-wrap:wrap;gap:8px;padding:10px 0;background:var(--bg)}}
.filtros input{{flex:1 1 220px}}
.filtros button{{font:inherit;font-size:13px;padding:7px 11px;border:1px solid var(--linha);border-radius:999px;background:var(--card);color:var(--txt);cursor:pointer}}
.filtros button.on{{border-color:currentColor;font-weight:700}}.filtros .sep{{width:1px;background:var(--linha)}}
.tot{{display:flex;flex-wrap:wrap;gap:14px;margin:4px 0 8px;color:var(--sub)}}.tot b{{color:var(--txt)}}
table.quadro{{border-collapse:collapse;margin:6px 0 4px;font-size:13px}}table.quadro td{{padding:3px 10px 3px 0;border-bottom:1px solid var(--linha)}}
table.quadro td:nth-child(n+3){{text-align:right;font-variant-numeric:tabular-nums}}table.quadro th{{text-align:left;font-size:11px;color:var(--sub);padding-right:10px}}
section.pais,section.nivel{{margin-top:22px}}h2{{font-size:18px;border-bottom:2px solid var(--linha);padding-bottom:4px;display:flex;flex-wrap:wrap;align-items:baseline;gap:6px}}
h3{{font-size:15px;margin:16px 0 6px}}.dica{{color:var(--sub);margin:-4px 0 6px;font-size:13px}}
.res{{font-size:12px;font-weight:600;color:var(--sub);margin-left:6px}}
details{{background:var(--card);border:1px solid var(--linha);border-radius:10px;margin:6px 0;padding:4px 10px}}summary{{cursor:pointer;font-weight:700;padding:4px 0}}
ul{{list-style:none;margin:0;padding:0}}
li.c{{display:grid;grid-template-columns:78px minmax(0,1fr) auto auto;gap:10px;align-items:baseline;padding:6px 2px;border-top:1px solid var(--linha)}}
li.c:first-child{{border-top:0}}li.filho{{padding-left:18px;opacity:.92}}
.sit{{font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:.04em}}
.s-site .sit{{color:var(--site)}}.s-banco .sit{{color:var(--banco)}}.s-coletada .sit{{color:var(--colet)}}.s-falta .sit{{color:var(--falta)}}
.nome b{{font-weight:650}}.nome small{{display:block;color:var(--sub);font-size:12px}}.nome small.rel{{color:var(--rel)}}
.div,.tipo,.onde{{font-size:11px;margin-left:6px;padding:1px 6px;border-radius:6px;border:1px solid var(--linha);color:var(--sub);white-space:nowrap}}
.t-turno{{border-style:dashed}}.onde{{border:0;padding:0}}
.pri{{display:inline-block;font-size:10.5px;font-weight:800;margin-left:6px;padding:1px 6px;border-radius:6px;color:#fff}}
h2 .pri,table .pri{{margin-left:0}}
.p1{{background:#b91c1c}}.p2{{background:#c2410c}}.p3{{background:#a16207}}.p4{{background:#4d7c0f}}.p5{{background:#0f766e}}
.p6{{background:#1d4ed8}}.p7{{background:#6d28d9}}
.per{{color:var(--sub);font-size:12.5px;white-space:nowrap}}a{{color:var(--banco);font-size:12px}}
@media (max-width:640px){{li.c{{grid-template-columns:62px minmax(0,1fr)}}.per,li.c a{{grid-column:2}}.onde{{white-space:normal}}}}
</style></head><body><main>
<h1>Inventário de competições · {e(CONF_NOME.get(conf, conf))}</h1>
<p class="sub">Masculino adulto: todas as competições que existem ou existiram, para ver o que o Clube Analítico já tem, o que falta e em que ordem buscar.
Sem amistosos, torneios de convite e campeonatos amadores. O que é parte de outra competição (turno, liga paralela, edição homologada)
aparece com <span style="color:var(--rel)">↳ parte de</span> e o que representa, e não conta como campeonato à parte.</p>
<div class="recorte"><select id="conf" aria-label="Confederação"><option value="inventario.html">Índice: todas as confederações</option>{op_conf}</select>
<select id="pais" aria-label="País"><option value="">Todos os países</option>{op_pais}</select></div>
<div class="tot"><span><b id="t-int">{len(inteiras)}</b> competições</span><span style="color:var(--site)"><b id="t-site">{total['site']}</b> no site</span>
<span style="color:var(--banco)"><b id="t-banco">{total['banco']}</b> no banco</span><span style="color:var(--colet)"><b id="t-coletada">{total['coletada']}</b> coletadas</span>
<span style="color:var(--falta)"><b id="t-falta">{total['falta']}</b> faltam</span><span style="color:var(--rel)"><b id="t-partes">{len(linhas) - len(inteiras)}</b> partes de outras</span></div>
<table class="quadro"><tr><th>Prioridade</th><th></th><th>linhas</th><th>faltam</th></tr>{quadro}</table>
<div class="filtros"><input id="q" type="search" placeholder="Buscar competição, estado ou província">
<button data-v="pri" class="on">Por prioridade</button><button data-v="loc">Por local</button><span class="sep"></span>
<button data-f="" class="on">Todas</button><button data-f="falta">Faltam</button><button data-f="temos">Já temos</button>
<button data-t="oficial">Sem partes</button></div>
<div id="v-pri">{''.join(pri)}</div><div id="v-loc" hidden>{''.join(loc)}</div>
</main><script>
const q = document.getElementById('q'), cs = document.getElementById('conf'), ps = document.getElementById('pais');
let f = '', t = '';
const guardar = (k, v) => {{ try {{ localStorage.setItem('inv-' + k, v); }} catch (_) {{}} }};
const lido = k => {{ try {{ return localStorage.getItem('inv-' + k); }} catch (_) {{ return null; }} }};
const noRecorte = el => !ps.value || el.dataset.pais === ps.value;
function res(lis) {{
  let ints = 0, falta = 0, partes = 0;
  lis.forEach(li => {{ if (li.dataset.parte === '1') partes++; else {{ ints++; if (li.dataset.sit === 'falta') falta++; }} }});
  return `${{ints}} · temos ${{ints - falta}} · falta ${{falta}}${{partes ? ' · +' + partes + ' partes' : ''}}`;
}}
function totais() {{
  const lis = [...document.querySelectorAll('#v-pri li.c')].filter(noRecorte), c = {{site: 0, banco: 0, coletada: 0, falta: 0}};
  let ints = 0, partes = 0; const n = {{}}, nf = {{}};
  lis.forEach(li => {{ const p = li.dataset.p; n[p] = (n[p] || 0) + 1; if (li.dataset.sit === 'falta') nf[p] = (nf[p] || 0) + 1;
    if (li.dataset.parte === '1') partes++; else {{ ints++; c[li.dataset.sit]++; }} }});
  document.getElementById('t-int').textContent = ints; document.getElementById('t-partes').textContent = partes;
  for (const k in c) document.getElementById('t-' + k).textContent = c[k];
  for (let p = 1; p <= 7; p++) {{ document.getElementById('n' + p).textContent = n[p] || 0; document.getElementById('f' + p).textContent = nf[p] || 0; }}
  document.querySelectorAll('section.nivel').forEach(s => {{
    s.querySelector('h2 .res').textContent = res([...s.querySelectorAll('li.c')].filter(noRecorte)); }});
}}
function filtrar() {{
  const s = q.value.trim().toLowerCase();
  document.querySelectorAll('li.c').forEach(li => {{
    const sit = li.dataset.sit, ok = noRecorte(li) && (!f || (f === 'falta' ? sit === 'falta' : sit !== 'falta'))
      && (!t || li.dataset.parte !== '1') && (!s || li.dataset.busca.includes(s));
    li.hidden = !ok;
  }});
  document.querySelectorAll('details, ul').forEach(d => {{ d.hidden = !d.querySelector('li.c:not([hidden])'); }});
  document.querySelectorAll('section.nivel, section.pais').forEach(d => {{ d.hidden = !d.querySelector('li.c:not([hidden])'); }});
  document.querySelectorAll('h3').forEach(h => {{ let n = h.nextElementSibling, vivo = false;
    while (n && n.tagName !== 'H3') {{ if (!n.hidden) vivo = true; n = n.nextElementSibling; }} h.hidden = !vivo; }});
}}
function recorte() {{ guardar('pais-{conf}', ps.value); totais(); filtrar(); }}
cs.onchange = () => {{ location.href = cs.value; }}; ps.onchange = recorte;
document.querySelectorAll('[data-v]').forEach(b => b.onclick = () => {{
  document.querySelectorAll('[data-v]').forEach(x => x.classList.toggle('on', x === b));
  document.getElementById('v-pri').hidden = b.dataset.v !== 'pri'; document.getElementById('v-loc').hidden = b.dataset.v !== 'loc'; }});
document.querySelectorAll('[data-f]').forEach(b => b.onclick = () => {{ f = b.dataset.f; document.querySelectorAll('[data-f]').forEach(x => x.classList.toggle('on', x === b)); filtrar(); }});
document.querySelector('[data-t]').onclick = ev => {{ t = t ? '' : 'oficial'; ev.target.classList.toggle('on', !!t); filtrar(); }};
q.oninput = filtrar;
// abre no país guardado desta página; na primeira vez, no Brasil (CONMEBOL) ou em todos os países
const p0 = lido('pais-{conf}');
cs.value = '{arquivo(conf)}';
ps.value = p0 !== null && [...ps.options].some(o => o.value === p0) ? p0 : '{pais0}';
recorte();
</script></body></html>
"""
        return pagina

    def indice(linhas: list, confs: list, por_conf: dict) -> str:
        """inventario.html: os totais de cada confederação, com o link da página dela."""
        def conta(xs: list) -> str:
            ints = [x for x in xs if not x["parte_de"]]
            c = Counter(x["sit"] for x in ints)
            return (f'<td>{len(ints)}</td><td class="s-site">{c["site"]}</td><td class="s-banco">{c["banco"]}</td>'
                    f'<td class="s-coletada">{c["coletada"]}</td><td class="s-falta">{c["falta"]}</td>'
                    f'<td class="rel">{len(xs) - len(ints)}</td>')
        npais = lambda xs: len({x["pais"] for x in xs if x["pais"] not in CONF_NOME})
        corpo = "".join(f'<tr><td><a href="{e(arquivo(c))}">{e(CONF_NOME.get(c, c))}</a></td><td>{npais(por_conf[c]) or ""}</td>'
                        f'{conta(por_conf[c])}</tr>' for c in confs)
        niv = Counter(x["p"] for x in linhas)
        fal = Counter(x["p"] for x in linhas if x["sit"] == "falta")
        quadro = "".join(f'<tr><td><span class="pri p{n}">P{n}</span></td><td>{e(nome)}</td><td>{niv[n]}</td><td>{fal[n]}</td></tr>'
                         for n, nome in NIVEIS.items())
        return f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Inventário de competições</title><style>
:root{{--bg:#f6f7f4;--card:#fff;--txt:#17201a;--sub:#5d6b62;--linha:#e2e7e1;--site:#15803d;--banco:#2563eb;--colet:#b45309;--falta:#b91c1c;--rel:#7c3aed}}
@media (prefers-color-scheme:dark){{:root{{--bg:#0d1511;--card:#131e18;--txt:#e7efe9;--sub:#93a59a;--linha:#22332a;--site:#4ade80;--banco:#60a5fa;--colet:#fbbf24;--falta:#f87171;--rel:#c4b5fd}}}}
*{{box-sizing:border-box}}body{{margin:0;font:14px/1.45 system-ui,-apple-system,Segoe UI,sans-serif;background:var(--bg);color:var(--txt)}}
main{{max-width:1000px;margin:0 auto;padding:20px max(16px,env(safe-area-inset-left))}}
h1{{font-size:22px;margin:0 0 4px}}h2{{font-size:17px;margin:22px 0 6px}}p.sub{{color:var(--sub);margin:0 0 14px;max-width:75ch}}
.rolar{{overflow-x:auto}}table{{border-collapse:collapse;font-size:14px;min-width:100%}}
td,th{{padding:6px 12px 6px 0;border-bottom:1px solid var(--linha);text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}}
td:first-child,th:first-child,td:nth-child(2):not(:only-child){{text-align:left}}th{{font-size:11px;color:var(--sub);font-weight:600}}
table.conf td:nth-child(2){{text-align:right}}a{{color:var(--banco);font-weight:650}}
.s-site{{color:var(--site)}}.s-banco{{color:var(--banco)}}.s-coletada{{color:var(--colet)}}.s-falta{{color:var(--falta)}}.rel{{color:var(--rel)}}
.pri{{display:inline-block;font-size:10.5px;font-weight:800;padding:1px 6px;border-radius:6px;color:#fff}}
.p1{{background:#b91c1c}}.p2{{background:#c2410c}}.p3{{background:#a16207}}.p4{{background:#4d7c0f}}.p5{{background:#0f766e}}
.p6{{background:#1d4ed8}}.p7{{background:#6d28d9}}table.niv td:nth-child(2){{text-align:left;white-space:normal}}
</style></head><body><main>
<h1>Inventário de competições</h1>
<p class="sub">Masculino adulto: todas as competições que existem ou existiram, para ver o que o Clube Analítico já tem, o que falta e em que ordem buscar.
Uma página por confederação; em cada uma, a escolha de país, as visões por prioridade e por local, os filtros e a busca.</p>
<h2>Confederações</h2>
<div class="rolar"><table class="conf"><tr><th>Página</th><th>países</th><th>competições</th><th>no site</th><th>no banco</th><th>coletadas</th>
<th>faltam</th><th>partes</th></tr>{corpo}<tr><td><b>Total</b></td><td></td>{conta(linhas)}</tr></table></div>
<h2>Prioridades (todas as confederações)</h2>
<div class="rolar"><table class="niv"><tr><th>Prioridade</th><th></th><th>linhas</th><th>faltam</th></tr>{quadro}</table></div>
</main></body></html>
"""

    por_conf = defaultdict(list)
    for x in linhas:
        por_conf[x["conf"]].append(x)
    confs = sorted(por_conf, key=lambda c: min(list(PAISES).index(x["pais"]) if x["pais"] in PAISES else 99 for x in por_conf[c]))
    tamanhos = {}
    for c in confs:
        (PASTA / arquivo(c)).write_text(montar(por_conf[c], c, confs), encoding="utf-8")
        tamanhos[c] = (PASTA / arquivo(c)).stat().st_size / 1e6
    (PASTA / "inventario.html").write_text(indice(linhas, confs, por_conf), encoding="utf-8")
    ordem_n = escrever_ordem(linhas)
    print("docs/inventario/ordem-de-importancia.csv:", sum(ordem_n.values()), "competições,",
          sum(v for (c, k, t), v in ordem_n.items() if t), "já coletadas")
    niveis_tot = Counter(x["p"] for x in linhas)
    print(f"docs/inventario/inventario.html (índice) e {len(confs)} páginas: {len(inteiras)} competições + "
          f"{len(linhas) - len(inteiras)} partes ({dict(total)}); prioridades {dict(sorted(niveis_tot.items()))}")
    for c in confs:
        print(f"  {arquivo(c)}: {len(por_conf[c])} linhas, {tamanhos[c]:.1f} MB")
        if tamanhos[c] > 5:
            print(f"  {arquivo(c)} passou de 5 MB: hora de dividir a confederação em partes (COMECE-AQUI, seção 5.4)")

if __name__ == "__main__":
    main()
