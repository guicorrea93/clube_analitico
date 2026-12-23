"""Revisão ASA1 (23/12/2026): grava os achados da 1ª revisão da asa-1 em SCRATCH/RC6/achados_ASA1.csv.
Uso (raiz): python -I revisao/ASA1/gera_csv.py <SCRATCH>"""
import csv, sys
SAIDA = sys.argv[1] + '/RC6/achados_ASA1.csv'
C = 'asa-1'
PLAT = 'https://www.fijifootball.com.fj/competition-list/ffas-national-league-senior-men-{}/'
L = [
    ('ASA1-001', 'F aba História/Pódio e Por campeonato', '1997, 2000, 2005', '',
     'NO AR: o site mostra as edições 1997, 2000 e 2005 com o ano de início: Pódio com "1996" (Pago Eagles), "2004" (PanSa campeão, Konica Machine vice); seletor com duas edições "1999" (a 1999, Konica Machine, e a 2000, sem campeão). O pacote tem temporada "1997" com ano_inicio 1996, "2000" com 1999 e "2005" com 2004 (fora da regra do guia: temporada que cruza o ano = "1996/97")',
     'RSSSF amsamoa97 = "American Samoa 1996-97"; amsamoa00 = 1999/2000; amsamoa05 = 2004/05; a lista amsamoachamp e a Wikipédia en/de dão os títulos como 1997, 2000 e 2005 | SUGESTÃO: temporada "1996/97", "1999/2000" e "2004/05" (como a tga-1 faz com "1977/78"), com a observação "a 1997 da lista de campeões"; ou ano_inicio = ano_fim = 1997, 2000 e 2005; fonte: https://www.rsssf.org/tablesa/amsamoa97.html ; mexer em: coleta/asa-1/edicoes.py (EDICOES, tuplas 1997, 2000 e 2005). Alternativa no painel (banco-painel): gerar_dashboard_v2.py mostrar a temporada quando ela difere do ano_inicio',
     'https://clubeanalitico.pages.dev/?c=asa-1#historia/podio ; prints SCRATCH/RC6/ASA1/podio.png e res2000.png', 'alta', 'coleta-oceania', 'aberto'),
    ('ASA1-002', 'C jogos (cobertura)', '2025', '',
     'só a tabela final (0 jogos); formato "só a tabela final (sem jogos)"',
     'a plataforma de resultados da FFAS (Comet, no site da Fiji FA) tem os 110 jogos de 2025 com placar e data; os 108 que o script lê somam exatamente a tabela da RSSSF em 8 dos 11 clubes, e os 2 que faltam (PanSa 19-1 Lion Heart em 09/08; Tupulaga Fagasa 2-2 Green Bay em 09/08, sem número de jogo na página) fecham os outros 3 | SUGESTÃO: importar os 110 jogos (D-78/D-139: fonte nova conferida com a tabela), datas da plataforma; fonte: ' + PLAT.format('2025-2724890557') + ' ; mexer em: coleta/asa-1/edicoes.py (2025) e um leitor novo da plataforma (há um em coleta/fij-2/plataforma.py); conferência em revisao/ASA1/plataforma_tabela_2025.txt',
     PLAT.format('2025-2724890557'), 'media', 'coleta-oceania', 'aberto'),
    ('ASA1-003', 'C datas', '2021, 2023, 2024', '',
     '2021 Tafuna Jets x Black Roses (W.O.) em 16/12 e PanSa x Black Roses (W.O.) em 07/12; 2023 PanSa 8-1 Black Roses e Tafuna Jets x Ilaoa (W.O.) em 26/08, Green Bay 1-7 Taputimu e Ilaoa 3-1 Pago Youth em 09/10 ("[Oct 9?]" na RSSSF); 2024 Lion Heart 0-3 PanSa em 02/09',
     'a plataforma da FFAS dá 16/10/2021, 06/12/2021, 19/08/2023 (os dois da rodada 3), 10/10/2023 (os dois da rodada 11) e 31/08/2024. Nos outros jogos de 2021, 2022 e 2024 (307 de 310) e da fase regular de 2023 as datas batem; a 2ª fase de 2023 é outro caso (ASA1-004) | SUGESTÃO: 2023 rodada 11 em 10/10 (a RSSSF tem "?"); nos outros, manter a RSSSF e pôr a data da plataforma na observação; fonte: ' + PLAT.format('2023-2696840117') + ' ; mexer em: coleta/asa-1/explicacoes.py (CORRIGE); lista em revisao/ASA1/plataforma_<ano>.txt',
     PLAT.format('2021-1577197266') + ' ; ' + PLAT.format('2023-2696840117') + ' ; ' + PLAT.format('2024-2709462704'), 'baixa', 'coleta-oceania', 'aberto'),
    ('ASA1-004', 'B formato / C jogos', '2023', '',
     'fase regular (11 clubes, 10 jogos cada, 55 jogos) + grupo do título e grupo inferior (20 jogos), 75 jogos, como a RSSSF',
     'a plataforma da FFAS tem a 2ª metade como um returno de todos contra todos (tabela de 20 jogos por clube, a mesma do artigo "2023 FFAS Senior League" da Wikipédia en), mas repete placares em datas diferentes (Vaiala Tongan 1-6 Ilaoa, Taputimu 3-7 Lion Heart e PanSa 2-4 Royal Puma aparecem duas vezes) e põe os jogos do grupo do título até 09/12 (a Wikipédia diz que a liga acabou em 04/11). Os 55 jogos da fase regular batem em placar com a RSSSF. Campeão igual (Royal Puma) | SUGESTÃO: manter a RSSSF e anotar na observação da edição que a plataforma da federação mostra outro formato; fonte: ' + PLAT.format('2023-2696840117') + ' ; mexer em: coleta/asa-1/edicoes.py (observação de 2023)',
     PLAT.format('2023-2696840117') + ' ; https://en.wikipedia.org/wiki/2023_FFAS_Senior_League', 'baixa', 'coleta-oceania', 'aberto'),
    ('ASA1-005', 'B campeão / D-07', '2000', 'PanSa, Wild Wild West',
     'edição sem campeão (como a D-31), com 1 jogo; observação do título dividido',
     'título dividido entre PanSa e Wild Wild West (RSSSF amsamoachamp; Wikipédia en; Wikipédia de: "PanSa East FC und Wild Wild West (geteilt)"). A D-07 manda registrar o título dividido com co_campeao, e a própria coleta Oceania fez assim na sam-1 (1981, Vaivase-Tai + SCOPA) e na fij-copa (1997) | SUGESTÃO: decisão ASA1-D1 (rec.: campeao PanSa, co_campeao Wild Wild West, sem vice); fonte: https://www.rsssf.org/tablesa/amsamoachamp.html ; mexer em: coleta/asa-1/edicoes.py (2000)',
     'https://www.rsssf.org/tablesa/amsamoachamp.html ; https://de.wikipedia.org/wiki/FFAS_Senior_League', 'media', 'coleta-oceania', 'aberto'),
    ('ASA1-006', 'F banco/site', '2012', '',
     'banco local e site com a observação antiga de 2012 ("... ao playoff de rebaixamento (sem dados).")',
     'o pacote de d31a6580 (23/12) completou a observação com a saída do Vaitogi United e do Kiwi Soccers; o resto (958 jogos, 212 linhas de classificação, 9 gols) é igual no pacote, no banco e no site | SUGESTÃO: recarregar a asa-1 (o pedido já está no fim de docs/coleta/pedidos-oceania.md, "pontas pequenas"); mexer em: carga (futebol/carregar_pacotes.py) e publicação',
     'revisao/ASA1/pacote_banco_site.txt', 'baixa', 'banco-painel', 'aberto'),
    ('ASA1-007', 'B rebaixados', '2012', 'Vaitogi United, Kiwi Soccers, Pago Youth B',
     'nenhum rebaixado marcado em 2012; observação: Vaitogi (6º) e Kiwi (8º) "replaced" pelo FC SKBC e pelo Taputimu Youth; Pago Youth B (7º) ficou',
     'a federação (FFAS, 09/08/2013) diz: "FC SKBC was promoted to the top flight along with Taputimu Youth. They have replaced Vaitogi United and Kiwi Soccers in Division 1", sem dizer que caíram; a RSSSF 2012 só dá "Relegation Playoff" ao 7º e ao 8º, sem resultado. O pacote segue a fonte | SUGESTÃO: nada a mudar; fonte: https://www.ffas.as/archives-891',
     'https://www.ffas.as/archives-891 ; https://www.rsssf.org/tablesa/amsamoa2012.html', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('ASA1-008', 'A campeão duvidoso', '2003', 'Manumea',
     'campeão Manumea, com a observação do "assumed" da RSSSF',
     'a RSSSF das copas da Oceania de 2005 põe o "Manumea (AmS)" na fase preliminar do Campeonato de Clubes da OFC (contra o Auckland City, retirado pela OFC): é clube da Samoa Americana, e entrou como representante dela, o que apoia o título. Não há fonte com a tabela | SUGESTÃO: nada a mudar; pode citar a oceacup02 na observação; fonte: https://www.rsssf.org/tableso/oceacup02.html',
     'https://www.rsssf.org/tableso/oceacup02.html', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('ASA1-009', 'A campeões e vices', 'todas', '',
     '29 campeões e 20 vices',
     'Wikipédia de (lista): 29 de 29 iguais (2000 dividido); artigos de temporada da Wikipédia en: 23 de 23 com campeão no infobox iguais; plataforma da FFAS: 2023 e 2025 com o mesmo 1º e 2º; Sofascore 2025 (coleta). As Wikipédias copiam a RSSSF: 1976 (Tafuna Jets) e os anos até 2005 não têm fonte independente | SUGESTÃO: nada a mudar',
     'https://de.wikipedia.org/wiki/FFAS_Senior_League ; https://en.wikipedia.org/wiki/<ano>_FFAS_Senior_League ; revisao/ASA1/wiki_tabelas.txt', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('ASA1-010', 'B classificação', '2008-2023', '',
     'tabelas das fases (tabelas_publicadas) e classificação final',
     'Wikipédia en, artigos de temporada: 147 de 168 linhas de tabela iguais (V, E, D, GP, GC). As 21 diferentes: 2012 Pago Youth B 23-49 na Wikipédia (a RSSSF dá 23-47 e fecha: 246 gols pró e contra); 2014, 3 linhas zeradas de quem desistiu; 2015, tabela parcial da Wikipédia; 2023, a tabela de 20 jogos da plataforma (ASA1-004) | SUGESTÃO: nada a mudar',
     'revisao/ASA1/wiki_tabelas.txt', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('ASA1-011', 'C jogos (placares)', '2021-2024', '',
     '385 jogos (2021: 90; 2022: 110; 2023: 75; 2024: 110)',
     'plataforma da FFAS: os 385 casados; 383 placares iguais. Os 2 diferentes são de 05/11/2022: Ilaoa & To\'omata 3-1 PanSa e Pago Youth 4-1 Utulei Youth na plataforma; 2-1 e 4-0 na RSSSF, cuja tabela fecha com eles (Ilaoa 87-12) e o ogol (coleta) também. Mandos invertidos em 64 jogos (campo único, o Pago Park) | SUGESTÃO: manter a RSSSF; pôr o placar da plataforma na observação dos dois jogos de 2022; mexer em: coleta/asa-1/explicacoes.py',
     PLAT.format('2022-2248993317') + ' ; revisao/ASA1/plataforma_2022.txt', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('ASA1-012', 'D artilheiros', 'todas', '',
     'nenhum artilheiro',
     'a RSSSF não dá artilheiros da liga; a Wikipédia en de 2023 dá Gun Chul Kang (5), sem 2ª fonte: pela D-75, nenhum entra | SUGESTÃO: nada a mudar',
     'https://en.wikipedia.org/wiki/2023_FFAS_Senior_League', 'baixa', 'coleta-oceania', 'nao-e-erro'),
]
with open(SAIDA, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao'])
    for r in L:
        w.writerow([r[0], C, *r[1:]])
print(SAIDA, len(L))
