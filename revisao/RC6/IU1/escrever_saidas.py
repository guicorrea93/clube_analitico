"""IU1 (3ª reconferência do inventário, commit 75a286c18, 30/12/2026): escreve reconf_IU1.csv e novos_IU1.csv.

Uso: python -I escrever_saidas.py <pasta SCRATCH/RC6>
"""
import csv
import sys
from pathlib import Path

C = "75a286c18"

RECONF = [
    ("RC5-554", "corrigido",
     f"{C}: parte bol-l-primera-a-de-la-asociacion-de-futbol-de-la-paz-1950-1957 (1950-1957, slug bol-1, parte_de "
     "bol-nac-division-profesional-del-futbol-boliviano) e linha da lista bol-l-...-desde-1958 (1958-atual, divisao 3, "
     "camada 9, CONMEBOL 148). O pacote bol-1 tem 1950-1953 (Campeonato de La Paz) e 1954-1957 (Torneo Integrado), e de "
     "1958 em diante o Torneo Nacional: nenhum ano coletado duas vezes, nenhum perdido (1914-1949 na linha da camada 7). "
     "Os ids antigos (-1950-1953, -desde-1954) não aparecem em nenhum arquivo fora da revisão. Resto de texto: IU1-N02"),
    ("RC5-555", "corrigido",
     f"{C}: eri-ma-maekel-league-2006 começa a observação com 'não é a edição 2006/07 do eri-1 (Central Region "
     "Championship - National Championship, Al-Tahrir, a de 2007 da RSSSF): esta é a liga de janeiro a maio de 2006, "
     "campeão Adulis (RSSSF erit06)'"),
    ("RC5-556", "corrigido",
     f"{C}: per-nac-copa-peru-1967-2005 divisao 3 (no competicoes e na ordem); a camada não mudou (13)"),
    ("RC5-557", "corrigido",
     f"{C}: ban-dha-dhaka-first-division-league-1915-1946 (1915-1946, camada 14, AFC 531), observação '1947 sem "
     "edição, ano da partição'; a linha (1993-2006) cita o nome novo; o id antigo (-1915-1947) não aparece em nenhum arquivo"),
    ("RC5-558", "corrigido",
     f"{C}: GUIA 3 tem 'O período no nome segue a fonte ... Os anos que valem são inicio e fim' e, com fim atual, "
     "'(desde AAAA)'. As 8 partes trocaram de id (ncl-ile/lif/mar/ouv ...-desde-AAAA, nzl-reg-central/southern-league-"
     "desde-2022, nzl-reg-nrfl-championship-desde-2021, nzl-nsn-nelson-bays-premiership-league-desde-2023): parte_de, "
     "slug e relação iguais; nenhum parte_de, observação, relação, brutos, página, recado-coleta-oceania.md (que passou "
     "a 'Championnat de Lifou (desde 2022)') ou documento de coleta cita um id ou nome antigo. Nenhuma linha com fim "
     "atual tem mais período fechado no nome. Sobre 2021 da Central e Southern: IU1-N03"),
    ("RC5-559", "corrigido",
     f"{C}: montar_inventario.camada() exige pais != BRA só no ramo do TOPO_VIVO; nac-campeonato-brasileiro-serie-b na "
     "camada 5 (CONMEBOL 31). Comparando a camada de cada linha no cdedbc9c2 e no 75a286c18, nenhuma outra linha do "
     "Brasil mudou de camada (a camada 9 da CONMEBOL passou de 604 a 603, 39 a 38 'temos'). A ordem refeita com o "
     "código do commit dá as 4.786 linhas iguais"),
    ("RC5-560", "corrigido",
     f"{C}: as 26 copas novas da COPA_EPOCA (BER 3, MAR 2, ALG, COD, MLI, GUI, NIG, GNB, UGA, HAI, SLV 2, ARU 2, JAM, "
     "PAR 2, DEN, SUI, POR, AUS 2, PHI) passaram da camada 13 para a 8 (38 copas no total); todas extintas, todas com "
     "'antecessora', 'sucessora', 'substituída' ou 'copa nacional antes' da copa da camada 4 na observação. As copas "
     "das RSS e a SASF Cup ficaram na 13, com o motivo no GUIA 2.1 (camada 8) e no duvidas.md. A lista não está "
     "completa (outras copas com a mesma descrição seguem na 13): IU1-N01; a Copa República (1964-1966): IU1-N05"),
    ("RC5-561", "corrigido",
     f"{C}: GUIA 2.1 'Números de camada nas decisões': D-274 copa da camada 3 = hoje 4, D-277 camada 4 = 5 e 'logo "
     "depois da 4' = 7, D-298 12 e 13 = 13 e 14, D-302 9 = 10, conferidos contra as tabelas do fc675a484 (11 camadas), "
     "do e7eb66540 (15) e do cdedbc9c2 (16). Faltam outras citações da numeração de 11 (D-274 camada 6, D-275, "
     "D-282): IU1-N04"),
    ("RC5-562", "corrigido",
     f"{C}: GUIA 3, 'situacao': 'intermitente: teve anos sem edição ... fim = atual quando existe, ou ? quando a fonte "
     "não diz ... a ordem a trata como extinta'; o item 'fim' remete a ele. Nenhuma outra definição no guia, no "
     "COMECE-AQUI nem no ordem-de-importancia.md"),
    ("RC5-563", "corrigido",
     f"{C}: GUIA 2 tem 'A camada 6 (RC5-563)': a das confederações é do agente da confederação até o Guilherme dizer "
     "outra coisa, a do MUNDO espera o agente continentais e mundo, e se passar, o da confederação pula a 6; GUIA 2.1 "
     "camada 5 com 'inclusive a dos países que não existem mais (DDR-Liga, Druga savezna liga, Pervaya liga SSSR, 2. "
     "československá liga)'. Sem contradição com a D-276, a D-297 e o plano"),
]

PREFIXO = "competicoes.csv e ordem-de-importancia.csv (75a286c18): "
NOVOS = [
    ("IU1-N01", "inventario", "ordem",
     PREFIXO + "seguem na camada 13 copas nacionais extintas que a observação (a delas ou a da copa da camada 4) dá "
     "como antecessora sem unificação ou como a copa principal do país na época, o critério da COPA_EPOCA (D-298, "
     "RC5-560). Fortes: chi-nac-campeonato-de-apertura-de-chile (CONMEBOL 801; 'precursor da Copa Chile', e a obs da "
     "Copa Chile 'precursor Campeonato de Apertura'); chn-nac-chinese-fa-cup-1956-1992 (AFC 446; mesma copa, sem "
     "unificação, citada na obs da Chinese FA Cup); kor-nac-all-joseon-football-championship (AFC 427) e "
     "kor-nac-korean-national-football-championship (421; 'a principal competição da Coreia até a liga profissional'), "
     "que a obs da Korea Cup dá como antecessoras sem unificação (com a kor-nac-president-s-cup-national-football-"
     "tournament, 420, paralela); tpe-nac-ctfa-cup (489) e tpe-nac-chung-cheng-cup (490), 'as antigas copas da "
     "federação' na obs da Taiwan President FA Cup; vgb-nac-terry-evans-knockout-cup (CONCACAF 460; a obs da BVIFA "
     "FA Cup diz 'antecessora sem unificação: Terry Evans Knockout Cup'); cuw-nac-koningin-wilhelmina-wisselbeker "
     "(392) e cuw-nac-koningin-juliana-wisselbeker (391), as copas de Curaçao iguais às de Aruba que entraram; "
     "nam-nac-mainstay-cup (CAF 833; 'antes da NFA Cup, sem unificação', clubes de todas as ligas); zim-nac-austen-cup "
     "(823; 'antes da Castle Cup (Cup of Zimbabwe), sem unificação'); cmr-nac-coupe-du-cameroun-1941-1959 (801; a copa "
     "colonial, como a Coupe Vadier e a do Soudan Français, que entraram); can-nac-challenge-trophy (CONCACAF 380; 'o "
     "principal título nacional do país até 1962'). A ver: esp-nac-copa-de-la-coronacion (UEFA 1278; 'tido como "
     "antecessor da Copa del Rey'), aut-nac-niederosterreichischer-cup-1915-1918 (1361; 'raiz do ÖFB-Cup'), "
     "fra-nac-coupe-de-france-du-cfi (1316), ken-nac-girouard-cup (CAF 802; 'a copa da colônia'), "
     "mtq-nac-coupe-theolade (CONCACAF 465; 'a copa da ilha antes da Coupe de la Martinique'), "
     "nca-nac-copa-de-nicaragua (414), tca-nac-tcifa-fa-cup (458), ncl-nac-coupe-gillespie (OFC 161, marca sem fonte). "
     "E as copas das repúblicas iugoslavas (svn-nac-pokal-slovenije-republiski-pokal, mkd-nac-kup-na-sr-makedonija, "
     "mne-nac-republicki-kup-crne-gore, kvx-nac-kupa-e-krahines-se-kosoves) ficam na 13 pelo mesmo motivo das RSS, "
     "mas o guia só fala das soviéticas",
     "D-298 e GUIA 2.1 camada 8 ('a copa principal de cada época, antecessora sem unificação da copa da camada 4'); "
     "RC5-560 ('as copas nacionais extintas da camada 13 com antecessora ou sucessora da copa da camada 4 na "
     "observação'). As fortes caem 5 camadas (13 em vez de 8). Sem coleta duplicada | SUGESTÃO: pôr as fortes na "
     "COPA_EPOCA (a Korea President's Cup só se o Guilherme quiser as duas paralelas); decidir as 'a ver' pela "
     "observação; no GUIA 2.1, 'as copas das repúblicas soviéticas e iugoslavas ficam na camada 13'",
     "docs/inventario/competicoes.csv", "media"),
    ("IU1-N02", "bol-l-primera-a-de-la-asociacion-de-futbol-de-la-paz-desde-1958", "observação",
     PREFIXO + "as linhas bol-l-primera-a-de-la-asociacion-de-futbol-de-la-paz-1914-1949 e -desde-1958 começam certas "
     "('1950-1957 no bol-1 (Torneo Profesional e Torneo Integrado)'), mas o resto da observação ficou da versão "
     "anterior: 'nível mais alto do país até 1953' e 'as edições de 1950 a 1953 (Torneo Profesional da AFLP) contam "
     "como campeonato boliviano e estão na División Profesional (pacote bol-1)'",
     "data/coleta/bol-1/pacote/edicoes.csv (75a286c18): Torneo Integrado 1954 a 1957 no bol-1, como diz o 1º trecho "
     "e a parte (1950-1957). Não muda a coleta (inicio 1958), mas a mesma observação dá dois fins | SUGESTÃO: trocar "
     "nas duas linhas por 'as edições de 1950 a 1957 (Torneo Profesional da AFLP e Torneo Integrado) contam como "
     "campeonato boliviano e estão no bol-1' e 'nível mais alto do país até 1957'",
     "https://www.rsssf.org/tablesb/bolchamp.html", "baixa"),
    ("IU1-N03", "nzl-reg-central-league-desde-2022", "datas",
     PREFIXO + "as partes nzl-reg-central-league-desde-2022 e nzl-reg-southern-league-desde-2022 (parte_de "
     "nzl-nac-new-zealand-national-league, slug nzl-1) têm inicio 2022, e a relação diz '2021 entra no nzl-1 como "
     "edição só com a fase regional (D-304)'; a observação da nzl-reg-northern-league ainda diz '2021 ... o nzl-1 não "
     "tem a temporada' e 'nzl-1 de 2022 em diante'",
     "data/coleta/nzl-1/pacote (75a286c18, já no cdedbc9c2, commit 11475f125): edição 2021 'National League 2021', "
     "fase regional com os grupos Central League (90 jogos), Northern League (112) e Southern League (28). Os anos de "
     "2021 já estão no pacote, e nenhuma linha da lista os tem (as linhas Central e Southern League são de 1968-1969): "
     "sem coleta duplicada | SUGESTÃO: as duas partes passam a '(desde 2021)', inicio 2021 (como a NRFL Championship "
     "(desde 2021)), e a observação da Northern League diz 'nzl-1 de 2021 em diante (2021 só a fase regional, sem "
     "campeão, D-304)'",
     "https://en.wikipedia.org/wiki/New_Zealand_National_League", "baixa"),
    ("IU1-N04", "inventario", "observação",
     "GUIA-PARA-COLETA.md 2.1 (75a286c18), 'Números de camada nas decisões': para a numeração de 11 camadas só dá "
     "'3 = copa principal (hoje 4)', '4 = hoje 5' e 'logo depois da 4 = hoje 7'. Ficam sem correspondência as outras "
     "citações dessa numeração: D-274 'as outras copas vão para a camada 6' (hoje 10), D-275 'as continentais "
     "extintas vão para a camada 1' (hoje 2) e 'saem da camada 1 para a 6' (hoje 10), D-282 'na cauda da camada 2' "
     "(Niue e Palau: hoje 3)",
     "docs/revisao/decisoes-guilherme.md D-274, D-275, D-282; tabelas do ordem-de-importancia.md no fc675a484 (11 "
     "camadas) e no 75a286c18 (16). Quem conferir a D-282 lê 'camada 2' (hoje as continentais extintas) | SUGESTÃO: "
     "uma linha com a tabela inteira da numeração de 11: 1 = hoje 1 e 2; 2 = 3; 3 = 4; 4 = 5; 5 = 9; 6 = 10; 7 = 11; "
     "8 = 13; 9 = 14; 10 = 15; 11 = 16",
     "docs/inventario/GUIA-PARA-COLETA.md", "baixa"),
    ("IU1-N05", "par-nac-copa-republica-1964-1966", "ordem",
     PREFIXO + "par-nac-copa-republica-1964-1966 entrou na COPA_EPOCA (camada 8, CONMEBOL 66); a observação diz "
     "'campeão metropolitano contra o campeão do Interligas em 1964 e 1966' e 'antecessora do Torneo República'",
     "GUIA 2.1 camada 4 e 8: a copa principal é a copa nacional da federação aberta à 1ª divisão. Um jogo entre os "
     "dois campeões é uma decisão do tipo supercopa, não a copa principal do país, e é antecessora da antecessora "
     "(Torneo República) da Copa Paraguay | SUGESTÃO: tirar da COPA_EPOCA (volta à 13) ou, se ficar, dizer o motivo "
     "na observação",
     "https://es.wikipedia.org/wiki/Torneo_República", "baixa"),
]


def main() -> None:
    pasta = Path(sys.argv[1])
    with open(pasta / "reconf_IU1.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "situacao_nova", "nota"])
        w.writerows(RECONF)
    with open(pasta / "novos_IU1.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                    "gravidade", "quem_corrige", "situacao"])
        for i, comp, item, painel, fonte_diz, fonte, grav in NOVOS:
            w.writerow([i, comp, item, "", "", painel, fonte_diz, fonte, grav, "inventario", "aberto"])
    print(len(RECONF), "reconf;", len(NOVOS), "novos")


if __name__ == "__main__":
    main()
