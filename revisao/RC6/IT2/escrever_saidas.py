"""IT2 (2ª reconferência do inventário, 30/12/2026): escreve reconf_IT2.csv e novos_IT2.csv em SCRATCH/RC6/.

Uso: python -I escrever_saidas.py <SCRATCH/RC6>
"""
import csv
import sys
from pathlib import Path

C = "cdedbc9c2"
RECONF = [
    ("RC5-522", "corrigido", f"{C}: camada 8 nova '2ªs divisões e copas principais de outra época' (D-298); as 2ªs nacionais e regionais extintas foram da camada 12 para a 8 (142 linhas com as 12 da COPA_EPOCA; ex. bel-nac-tweede-klasse, por-nac-segunda-divisao, as 4 ger-reg-regionalliga-*-1963-1974), antes das 3ª a 5ª ativas (9); nenhuma liga de divisão 2 nacional ou regional ficou na 13; regra no GUIA 2.1"),
    ("RC5-539", "corrigido", f"{C}: D-300 aplicada: INTERNACIONAL['CONCACAF'] com a classe 'continental' para Copa Centroamericana, Caribbean Cup e Caribbean Club Shield, agora CONCACAF 2-4 na camada 1; CONCACAF League na 2 (pos 6); CFU Club Championship, UNCAF, Leagues Cup e Ligue des Antilles ficam na 6 (outras entidades); GUIA 2.1 camada 1 cita a D-300"),
    ("RC5-546", "corrigido", f"{C}: camada 5 só com a liga de divisão 2 nacional/regional ou o topo vivo da subdivisão (TOPO_VIVO); as 12 2ªs de ilha (CPV x5, COM x3, ERI Maekel 2nd, STP, MLT Gozo, PLE Gaza) foram para a 9, logo depois da 1ª delas (ex. CAF 345 Santiago Sul x 357 a 2ª; UEFA 521 x 522); os 25 estaduais de 2ª do Brasil na 9 (CONMEBOL 92-116), depois dos 27 de 1ª (64-90), como no plano 1.2; NPL, Mali, Bósnia, Vanuatu, Guiana e Bangui (desde 2025) ficam na 5. Mas a regra tirou da 5 também a Série B (nacional): regressão em IT2-N01"),
    ("RC5-547", "corrigido", f"{C}: MUNDO em passos (D-297) por PASSO_MUNDO: camada 1 só Mundial, Intercontinental e Intercontinental da FIFA (MUNDO 1-3); camada 2 Copa Rio a Club Challenge (4-11); camada 6 as árabes, Outre-Mer, Pre-Libertadores e Brion (12-17); nome_camada próprio (CAMADAS_MUNDO), não mais 'continentais oficiais ativas'; GUIA 2 lista os 4 passos"),
    ("RC5-548", "corrigido", f"{C}: COPA_EPOCA com as 12 copas do achado (ZAM, SWZ, BEN, TAN, MWI, BDI, KSA, SGP x2, MLT, MEX x2), todas da camada 12 para a 8 (ex. CAF 322 zam-nac-independence-cup, AFC 200 ksa-nac-crown-prince-cup, CONCACAF 179 mex-nac-copa-tower); nas camadas 13 e 14 a copa não vai mais atrás das ligas (CAMADAS_DE_LIGA = 3, 5, 7, 9, 12). A lista ficou curta para a regra da D-298: IT2-N02"),
    ("RC5-549", "corrigido", f"{C}: ORDEM_MUNDO com as 17 linhas do MUNDO, a Club Challenge com as intercontinentais oficiais (MUNDO 11) e a Brion no fim (17); Octogonal logo depois da Copa Rio (5); avisos novos no montar (linha do MUNDO fora de ORDEM_MUNDO, COPA_EPOCA e CAMADA_A_MAO sem linha): refeita a ordem com o código do commit, nenhum aviso e 0 linhas diferentes"),
    ("RC5-535", "corrigido", f"{C}: GUIA 3 ('Sem fonte'): na CAF, 'início a confirmar' e 'período a confirmar na RSSSF' valem o mesmo que a nota 'sem fonte' (o inventário procurou e não achou; RC5-535). Foi a 2ª opção da sugestão"),
    ("RC5-542", "corrigido", f"{C}: GUIA 4 (liga de cidade) cita como exceção a Georgetown Football League Second Division (decisão 22 de concacaf-bloco2-decisoes.md) e diz que o corte vale para a liga de cidade, não para a associação regional; o COMECE-AQUI 3.4 também"),
    ("RC5-544", "corrigido", f"{C}: GUIA 5 com o 4º tipo de parte ('anos já coletados de uma linha partida ou grupo paralelo do mesmo pacote': o parte_de só aponta a linha do slug e o título é da própria linha; não contar títulos pelo parte_de); as obs de nzl-reg-northern-league, central-league e southern-league dizem 'o título é regional, mas os jogos de 2022 em diante estão no nzl-1'"),
    ("RC5-550", "corrigido", f"{C}: GUIA 3 (fim): com situacao intermitente, fim '?' quer dizer edições espaçadas sem saber se ainda existe (RC5-550); as 41 linhas ficam. Resta o GUIA 3 (situacao) dizer 'intermitente: existe (fim = atual)': IT2-N04"),
    ("RC5-551", "corrigido", f"{C}: COMECE-AQUI seção 1 com a exceção da D-278 (Euro Cup, Legends Cup), 3.1 com o nível histórico, 3.4 com Port Vila, Honiara, Luganville e Georgetown, seção 7 com 16 camadas (a menção a 15 ficou só no parágrafo histórico da revisão a fundo); comentário de COPA_PRINCIPAL em relacoes_inventario.py diz 'camada 4'"),
    ("RC5-552", "corrigido", f"{C}: GUIA 2.1 camada 4: 'Peru e Bolívia ficam sem copa nesta camada por decisão de 24/11 (plano, seção 3); as copas que tiveram (Copa Bicentenario, Copa Bolivia) já estão em pacote'"),
    ("RC5-553", "corrigido", f"{C}: COPA_PRINCIPAL.pop('LES'): o Lesoto fica sem copa na camada 4 (CAF camada 4 = 54) e les-nac-lesotho-independence-cup vai para a 13 (CAF 851), com o motivo no GUIA 2.1 camada 4 (Top 4 dos primeiros da liga, não copa aberta); a ABSA Cup da Zâmbia fica"),
    ("INVR-012", "aberto", f"é do Guilherme: docs/coleta/plano-de-coleta.md no {C} é ainda o do ba1cf5c6b (sem a D-279 e sem as camadas 1, 2 e o MUNDO). O GUIA 2 ('De que fase em diante a lista vale' e 'Quem coleta as camadas 1 e 2 e o MUNDO', com os 4 passos da D-297) basta no conteúdo; falta o plano, que 'vale acima de qualquer ordem', mandar os outros agentes a ele"),
    ("INVR-018", "corrigido", f"{C}: D-302: MARCAS['NEP'] sem a ANFA National League e CAMADA_A_MAO a põe na camada 10 (AFC 387), que é a de 'outros torneios nacionais ativos' na numeração de 16 camadas (a D-302 diz 'camada 9', a numeração antiga: IT2-N03); a obs diz coletar 2011/12 e 2015 e a de 2026 abandonada"),
    ("RC5-532", "corrigido", f"{C}: duvidas.md, 'Revisão a fundo': 'divisão = nível nacional nas 523 ligas estaduais e locais ... o número 326 estava errado, RC5-532', com a conta por país"),
]

HEAD = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
        "quem_corrige", "situacao"]
NOVOS = [
    ("IT2-N01", "nac-campeonato-brasileiro-serie-b", "ordem",
     f"ordem-de-importancia.csv ({C}): Campeonato Brasileiro Série B (nacional, divisao 2, 1971-atual, temos) na camada 9 '3ª a 5ª divisão, ligas regionais e estaduais ativas' (CONMEBOL 91, depois dos 27 estaduais de 1ª); no e7eb66540 estava na 5. Causa: montar_inventario.camada() exige x['pais'] != 'BRA' para a camada 5 em qualquer escopo. A tabela do ordem-de-importancia.md dá CONMEBOL camada 5 = 9 (só os outros 9 países)",
     "GUIA 2.1 camada 5: '2ª divisão nacional ativa ... O Brasil fica fora: os estaduais seguem a divisão do estado' (a exceção é dos estaduais); duvidas.md, 2ª reconferência: 'Os estaduais de 2ª do Brasil também' (não fala da Série B); a regra do TOPO_VIVO já deixa os estaduais de 2ª do Brasil fora da 5 (o topo de cada estado é divisao 1). Não muda a coleta (temos, e o Brasil segue o plano 1.2) | SUGESTÃO: tirar o 'pais != BRA' da camada 5 ou valer só para escopo estadual; a Série B volta à camada 5",
     "futebol/montar_inventario.py", "media"),
    ("IT2-N02", "inventario", "ordem",
     f"relacoes_inventario.py ({C}): COPA_EPOCA tem só as 12 copas do RC5-548. Ficam na camada 13 copas nacionais extintas que a própria observação dá como antecessora sem unificação da copa da camada 4: ber-nac-b-a-a-cup (CONCACAF 437), ber-nac-medal-competition (439) e ber-nac-b-f-a-cup (435) (a obs da ber-nac-bermuda-fa-cup diz 'antecessoras sem unificação: B.A.A. Cup, Medal Competition, B.F.A. Cup de 1936-1948'); mar-nac-coupe-du-maroc (CAF 756) e mar-nac-coupe-du-sultan (758) (a obs da Coupe du Trône: 'substituiu as copas da era colonial'); alg-nac-coupe-d-algerie-1957-1962 (760); cod-nac-coupe-de-l-arsc (773); mli-nac-coupe-du-soudan-francais (775); gui-nac-coupe-vadier (790); nig-nac-coupe-du-gouvernement-du-niger (806); gnb-nac-taca-da-guine (822); hai-nac-coupe-borno (CONCACAF 387); slv-nac-torneo-de-copa-de-el-salvador (393); aru-nac-koningin-juliana-beker (447); par-nac-torneo-republica (CONMEBOL 794, 'sucessora: Copa Paraguay'); den-nac-danmarkspokalturneringen (UEFA 1353); sui-nac-och-cup (1359). E as copas das RSS (rus-nac-kubok-rsfsr-po-futbolu UEFA 1425, AZE, ARM, KAZ, GEO, MDA, UZB, TKM, KGZ, TJK)",
     "D-298: 'a copa principal de cada época (lista à mão, como a COPA_PRINCIPAL) sobe para logo depois da camada 7'; GUIA 2.1 camada 8: 'a copa principal de cada época, antecessora sem unificação da copa da camada 4'. As linhas acima têm essa descrição na observação e caem 5 camadas (13 em vez de 8). Sem coleta duplicada | SUGESTÃO: passar pela COPA_EPOCA as copas nacionais extintas da camada 13 com 'antecessora' ou 'sucessora' da copa da camada 4 na observação e pôr as que foram a copa principal do país na época; as copas das RSS não, porque os clubes de cima jogavam a Copa da URSS, e escrever no GUIA que elas ficam na 13",
     "docs/inventario/competicoes.csv", "media"),
    ("IT2-N03", "inventario", "observação",
     f"GUIA-PARA-COLETA.md 2.1 ({C}): 'A ordem segue ... as decisões D-272 a D-277 ..., com as D-297 a D-302', com a tabela das 16 camadas. Os textos das decisões usam a numeração da época: D-274 'copa da camada 3' (hoje 4), D-277 'vão para a camada 4' (hoje 5) e 'logo depois da camada 4' (hoje 7), D-298 'nas camadas 12 e 13' (hoje 13 e 14), D-302 'na camada 9 (outros torneios nacionais)' (hoje 10)",
     "docs/revisao/decisoes-guilherme.md, D-274, D-277, D-298, D-302; o código e o guia seguem a intenção (a ANFA está na 10, a de outros torneios nacionais), mas quem conferir uma decisão contra a tabela vê a camada errada | SUGESTÃO: uma frase no GUIA 2.1: 'os números de camada das decisões são os da numeração do dia; a correspondência com a de hoje: ...'",
     "docs/revisao/decisoes-guilherme.md", "baixa"),
    ("IT2-N04", "inventario", "situação",
     f"GUIA-PARA-COLETA.md 3 ({C}): em 'situacao', 'intermitente: existe (fim = atual), mas teve anos sem edição'; em 'inicio e fim', 'com situacao = intermitente, fim = ? quer dizer que ... a fonte não diz se ela ainda existe (RC5-550)'. As 41 linhas intermitente com fim '?' ficam na ordem como não vivas (camadas 7: 5, 8: 3, 13: 11, 14: 17, 15: 4; e tri-nac-fa-trophy na 4)",
     "O mesmo guia dá duas definições | SUGESTÃO: na seção 'situacao', 'intermitente: teve anos sem edição; fim = atual quando existe, ou ? quando a fonte não diz (fim ?, a ordem a trata como extinta)'",
     "docs/inventario/GUIA-PARA-COLETA.md", "baixa"),
    ("IT2-N05", "inventario", "observação",
     f"GUIA-PARA-COLETA.md 2 e 2.1 ({C}): (a) 'O agente de cada confederação pula as camadas 1 e 2' e o passo 4 do agente continentais e mundo põe a camada 6 do MUNDO 'junto das camadas 6 ... das confederações, se o Guilherme mandar esse agente pegá-las': não diz quem coleta a camada 6 do MUNDO enquanto o Guilherme não mandar, nem que o agente da confederação deve pular a 6 quando mandar; (b) a camada 5 diz '2ª divisão nacional ativa', mas tem as 2ªs extintas dos países que não existem mais (DDR-Liga, Druga savezna liga, Pervaya liga SSSR, 2. československá liga, Krajské přebory: UEFA 5), como a camada 3 diz para a 1ª",
     "D-276 e D-297 (dono das camadas 1 e 2 e do MUNDO); plano, fase 1 (os países que não existem mais logo depois do sucessor) | SUGESTÃO: (a) 'a camada 6 das confederações é do agente da confederação até o Guilherme dizer outra coisa; a camada 6 do MUNDO espera o agente continentais e mundo'; (b) na camada 5, 'inclusive a dos países que não existem mais'",
     "docs/inventario/GUIA-PARA-COLETA.md", "baixa"),
]


def main() -> None:
    out = Path(sys.argv[1])
    with open(out / "reconf_IT2.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "situacao_nova", "nota"])
        w.writerows(RECONF)
    with open(out / "novos_IT2.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(HEAD)
        for i, comp, item, painel, fonte_diz, fonte, grav in NOVOS:
            w.writerow([i, comp, item, "", "", painel, fonte_diz, fonte, grav, "inventario", "aberto"])
    print(len(RECONF), len(NOVOS))


if __name__ == "__main__":
    main()
