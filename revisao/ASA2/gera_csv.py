"""Revisão ASA2 (23/12/2026): grava os achados da asa-2 em <SCRATCH>/RC6/achados_ASA2.csv.
Uso (raiz): python -I revisao/ASA2/gera_csv.py <pasta RC6 do scratchpad>"""
import csv, sys
S = sys.argv[1]
R = 'https://www.rsssf.org/tablesa/'
H = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao']
L = [
    ['ASA2-001', 'asa-2', 'A campeões e vices (2ª fonte)', '2012 a 2015', '4 edições',
     'pacote: campeões FC SKBC (2012), PanSa (2013), Ilaoa & To\'omata (2014), Pago Youth (2015); vices Taputimu Youth, Vaiala Tongan, Atu\'u Broncos, Black Roses',
     'Os 4 campeões têm 2ª fonte: 2012, OFC (oceaniafootball.com/archives-7797, 02/10/2013: "SKBC ... the Division 2 title for 2012"); 2013, Samoa News ("PanSa crowned champions of FFAS National League D2", samoanews.com/node/77809; a página respondeu 429, só o título foi lido); 2014, FFAS (ffas.as/archives-801, 11/11/2014: Ilaoa & To\'omata 9-1-0, Atu\'u Broncos 2º no saldo sobre o Vaitogi, ambos com 17 pontos; Black Roses 4º, Green Bay 5º, Vaiala Tongan B 6º: a classificação inteira do pacote); 2015, FFAS (ffas.as/archives-765, 24/01/2016: "Pago Youth ... edged Black Roses with 12 points to 10"; Vaitogi United e Tafuna Jets "ousted after racking up two forfeited losses"). O 2012 também bate com a tabela parcial da Samoa News de 17/11/2012 (SKBC 33, Taputimu 28, PanSa 27: uma rodada antes dos 36, 31 e 30 finais) | está certo',
     'https://www.ffas.as/archives-801 ; https://www.ffas.as/archives-765 ; https://www.oceaniafootball.com/archives-7797', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['ASA2-002', 'asa-2', 'B classificação 2015 (a dúvida do recado)', '2015', 'Pago Youth; Black Roses',
     'pacote: 1 Pago Youth 12 pontos, 2 Black Roses 10, 3 Green Bay, 4 Vaitogi United e 5 Tafuna Jets (excluídos)',
     'RSSSF amsamoa2015 (linhas 139-145) e FFAS (archives-765): "edged Black Roses with 12 points to 10". Os 12 pontos do Pago Youth não contradizem a derrota de 07/11 para o Black Roses: a 2ª metade do turno (depois da 4ª rodada) não tem jogos na RSSSF, e a FFAS confirma os números | está certo',
     R + 'amsamoa2015.html ; https://www.ffas.as/archives-765', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['ASA2-003', 'asa-2', 'C W.O. (bt/lt)', '2015', 'Black Roses x Pago Youth (07/11/2015)',
     'pacote: "Black Roses bt Pago Youth" gravado com resultado_especial "wo" (a tela mostra W.O.)',
     'RSSSF amsamoa2015 (linha 137): "Black Roses bt Pago Youth [Cup Match; Black Roses win Cup]"; FFAS (archives-765): o Black Roses "wrested the Division 2 FFAS National Cup away from Pago Youth" em 07/11: jogo disputado, placar desconhecido. É o CIV1-014/LCA1-007. O outro "wo" de 2015 (Vaitogi United lt Green Bay, 21/10) pode ser W.O. de verdade: o Vaitogi foi excluído "after two forfeits" | SUGESTÃO: o código de "vitória sem placar conhecido" do conserto do CIV1-014 (não "wo") no jogo de 07/11; no de 21/10, manter "wo" com a nota "provável W.O. (o Vaitogi foi excluído depois de dois W.O.)"; fonte: ' + R + 'amsamoa2015.html ; mexer em: coleta/asa-2/importar.py (bt/lt -> "wo")',
     R + 'amsamoa2015.html ; https://www.ffas.as/archives-765', 'baixa', 'coleta-oceania', 'aberto'],
    ['ASA2-004', 'asa-2', 'B excluídos na classificação (regra)', '2015', 'Vaitogi United; Tafuna Jets',
     'pacote: os dois excluídos em 4º e 5º, com a nota; os jogos do Tafuna Jets foram anulados ("n/p") e não contam',
     'RSSSF amsamoa2015 (linhas 143-145): "-.Vaitogi United excluded after two forfeits", "-.Tafuna Jets excluded after two forfeits", sem posição. Na sam-2 de 2021 a mesma coleta deixou os excluídos com resultados anulados fora da classificação (num_clubes 9, "só na tabela publicada, sem posição"); aqui o Tafuna Jets, com os jogos anulados, ganhou o 5º lugar. Duas regras para o mesmo caso | SUGESTÃO: a mesma regra nas duas: excluído com resultados anulados fica fora da classificação (como a sam-2 2021) ou entra no fim com a nota (como aqui e a sam-2 2018); fonte: ' + R + 'amsamoa2015.html ; mexer em: coleta/asa-2/importar.py (classificação de 2015) e/ou coleta/sam-2/importar.py (2021)',
     R + 'amsamoa2015.html', 'baixa', 'coleta-oceania', 'aberto'],
    ['ASA2-005', 'asa-2', 'A coerência com a asa-1', '2012 a 2015', 'Black Roses (2013)',
     'pacote: o Black Roses está na asa-1 de 2013 (7º) e na asa-2 de 2013 (só no "Desempate da promoção", 1-3 para o Vaiala Tongan, data aproximada 14/12)',
     'É o escopo aprovado (o playoff de 2013 como fase da asa-2, fora da tabela): não é o mesmo clube em duas divisões. RSSSF amsamoa2013 (linhas 99-104): "[Dec 14?]" e "Vaiala Tongan promoted, Black Roses relegated"; a data com "?" segue o conserto do FIJ1-002 (data com "data aproximada"). Fora isso, nenhum clube nas duas no mesmo ano; nomes e cidades dos 13 clubes iguais aos da asa-1. Quem sobe está na asa-1 do ano seguinte (SKBC e Taputimu 2013, PanSa e Vaiala Tongan 2014, Ilaoa & To\'omata 2015) e o Black Roses (rebaixado na asa-1 2013) joga a asa-2 2014. O achado da coleta sobre a asa-1 (Vaitogi United 6º da Divisão 1 de 2012 e na Divisão 2 de 2013) não é desta competição | está certo',
     R + 'amsamoa2013.html', 'baixa', 'coleta-oceania', 'nao-e-erro'],
]
with open(f'{S}/achados_ASA2.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(H); w.writerows(L)
print(len(L), 'achados')
