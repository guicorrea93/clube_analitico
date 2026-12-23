"""Revisão TUV1 (23/12/2026): grava os achados da 1ª revisão da tuv-1 em SCRATCH/RC6/achados_TUV1.csv.
Uso (raiz): python -I revisao/TUV1/gera_csv.py <SCRATCH>"""
import csv, sys
SAIDA = sys.argv[1] + '/RC6/achados_TUV1.csv'
C = 'tuv-1'
R = 'https://www.rsssf.org/tablest/'
L = [
    ('TUV1-001', 'F aviso de edição incompleta', '2005, 2006, 2019, 2021, 2022, 2026', '',
     'formato termina em "(jogos incompletos)", ex.: "pontos corridos (turno único); 3 pontos por vitória (jogos incompletos)"',
     'o plano de coleta manda o formato COMEÇAR por "jogos incompletos"; o painel só marca a edição como incompleta com formato LIKE \'jogos incompletos%\' (gerar_dashboard_v2.py, coluna incompleta): as 6 edições entrariam sem o aviso, e 2022 (3 jogos) mostraria uma tabela calculada de 3 jogos | SUGESTÃO: formato "jogos incompletos: pontos corridos (turno único); 3 pontos por vitória" (e "jogos incompletos: dois grupos e final (só a final)" em 2006); fonte: docs/coleta/plano-de-coleta.md ("Fonte fraca"); mexer em: coleta/tuv-1/importar.py (linhas 186-188, montagem do formato)',
     'docs/coleta/plano-de-coleta.md ; gerar_dashboard_v2.py linha 236', 'media', 'coleta-oceania', 'aberto'),
    ('TUV1-002', 'D artilheiros (D-75)', '2019', 'Tofaga',
     'nenhum artilheiro',
     'RSSSF tuvalu2019 ("Topscorers: 15 James Lepaio (Tofaga A1) ...") e Wikipédia en ("Top goalscorers by season": 2019 James Lepaio, Tofaga, 15): duas fontes que se conferem (como o LCA1-002). A de 2020 da Wikipédia (Hosea Sente, Nauti, 8) é a da NBT Cup na página da RSSSF, não a da liga: não entra | SUGESTÃO: artilheiros.csv 2019: James Lepaio, Tofaga, 15, "RSSSF; Wikipédia"; fonte: ' + R + 'tuvalu2019.html ; mexer em: coleta/tuv-1/importar.py (artilheiros.csv hoje é gravado vazio, linha 207)',
     R + 'tuvalu2019.html ; https://en.wikipedia.org/wiki/Tuvalu_A-Division', 'media', 'coleta-oceania', 'aberto'),
    ('TUV1-003', 'C W.O. que não houve', '2006, 2022, 2026', '',
     '10 jogos com resultado_especial "wo" sem placar: final de 2006 (Lakena United x Tamanuku), 2 de 2022 e 7 de 2026',
     'a RSSSF diz só "bt" (venceu, placar desconhecido); não houve W.O. (é o CIV1-014 / LCA1-007). A tga-1 deixa esses jogos de fora e a kir-1 também os grava como W.O.: a Oceania trata o "bt" de dois jeitos | SUGESTÃO: um código próprio de "vitória sem placar conhecido" (pedido ao banco-painel) ou, até lá, o mesmo tratamento nas ligas; fonte: ' + R + 'tuvalu2026.html ; mexer em: coleta/tuv-1/importar.py (troca de "bt"/"lt") e coleta/comum-oceania/rsssf_oce.py',
     R + 'tuvalu2026.html ; ' + R + 'tuvalu2022.html ; ' + R + 'tuvalu06.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('TUV1-004', 'C observação', '2012', 'Vaoloa',
     '5 jogos com a observação "W.O.: o ? não compareceu; placar dado 3-0"',
     'o clube que faltou é o Nui/Vaoloa nos 5 (o placar dado é sempre contra ele) | SUGESTÃO: "W.O.: o Vaoloa não compareceu"; mexer em: coleta/tuv-1/importar.py, linha 145 (o nome da nota não é casado)',
     R + 'tuvalu2012.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('TUV1-005', 'A campeões sem 2ª fonte', '2017, 2018', 'Manu Laeva, Tuvalu (seleção)',
     '2017 Manu Laeva; 2018 "Tuvalu (seleção)", com a observação da dúvida',
     'só a lista da RSSSF. A página de 2017 só tem os Tuvalu Games (Manu Laeva 1-0 Nauti) e a de 2018 só a Independence Cup (Manu Laeva); a de 2015 só jogos em Auckland e a de 2016 a NBT Cup e os Mini Games. A Wikipédia en (2018: Manu Laeva) cita só a RSSSF; a de (2018: a seleção) copia a lista. A seleção de Tuvalu joga mesmo as competições de clubes ("Tuvalu NFT" na NBT Cup 2023, tuvalu2023), o que torna a lista possível. Escopo de 22/12 aprovado (pedidos-oceania, tuv-1, item 5) | SUGESTÃO: nada a mudar; não há 2ª fonte',
     R + 'tuvaluchamp.html ; ' + R + 'tuvalu2017.html ; ' + R + 'tuvalu2018.html ; ' + R + 'tuvalu2023.html ; https://en.wikipedia.org/wiki/2018_Tuvalu_A-Division', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('TUV1-006', 'A campeões', 'todas', '',
     '35 campeões',
     'RSSSF tuvaluchamp: 35 de 35; Wikipédia en: 34 de 35 (2018); Wikipédia de: 35 de 35; Wikipédia fr: 2001-2017 iguais (2018 em branco na lista; a contagem dá 2018 ao Manu Laeva). Todas copiam a RSSSF: não há fonte independente para nenhum ano | SUGESTÃO: nada a mudar',
     R + 'tuvaluchamp.html ; https://de.wikipedia.org/wiki/Tuvalu_A-Division', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('TUV1-007', 'E identidade (atóis)', '2005, 2006, 2026', '',
     'Funafuti = Nauti, Nanumea = Lakena United, Vaitupu = Tofaga, Nukufetau = Tamanuku, Nanumaga = Ha\'apai United, Nui = Vaoloa; Destroyer (2026) = Niutao',
     'a tabela de clubes da Wikipédia en liga cada clube à sua ilha; a RSSSF escreve "[aka Nanumea]", "[aka Nanumaga]" e "Destroyer [aka Niutao]" (tuvalu2026) e "[Nui]" ao lado do Vaoloa (tuvalu2020); o campeão de 2005 da lista (Nauti) é o "Funafuti A" da página | SUGESTÃO: nada a mudar',
     R + 'tuvalu2026.html ; ' + R + 'tuvalu2020.html ; https://en.wikipedia.org/wiki/Tuvalu_A-Division', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('TUV1-008', 'B tabelas', '2011-2014, 2020, 2023', '',
     'tabelas publicadas e classificação',
     'a soma dos jogos do pacote fecha com as tabelas da RSSSF em todas as edições completas; em 2005, 2019, 2021 e 2026 a tabela é a da fonte (jogos incompletos), como diz a observação. Não há 2ª fonte para as tabelas | SUGESTÃO: nada a mudar',
     'revisao/TUV1/soma_tabelas.txt', 'baixa', 'coleta-oceania', 'nao-e-erro'),
]
with open(SAIDA, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao'])
    for r in L:
        w.writerow([r[0], C, *r[1:]])
print(SAIDA, len(L))
