"""Revisão SKN1 (24/12/2026, 1ª revisão da skn-1, pacote 56be6d25): grava SCRATCH/RC6/achados_SKN1.csv (e uma cópia
achados_SKN1_cc.csv, porque outros revisores escrevem na mesma pasta). Uso (raiz): python -X utf8 -I revisao/SKN1/cc_gera_csv.py <SCRATCH/RC6>"""
import csv, os, sys
OUT = sys.argv[1]
CAB = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
R = 'https://www.rsssf.org/tabless/'
A = [
 ('B classificação (D-02)', '2002/03; 2004/05; 2005/06; 2010/11; 2012/13; 2015/16; 2023; 2019/20; 2021/22',
  'Garden Hotspurs; Cayon Rockets; Newtown United; Conaree; Village Superstars; St. Paul\'s United; United Old Road Jets; St. Peter\'s',
  'Pacote (não está no site): do 3º para baixo a ordem é a dos pontos de TODOS os jogos (ou a da 1ª fase nas edições incompletas), não a da fase final: '
  '2002/03 3 Cayon 4 Garden; 2004/05 3 Newtown 4 Garden; 2005/06 3 Newtown 4 Conaree 5 Garden Hotspurs; 2010/11 3 Newtown 4 Conaree; 2012/13 3 Garden 4 Village; '
  '2015/16 3 Newtown 4 St. Paul\'s; 2023 3 Cayon 4 UORJ; 2019/20 4 Conaree 5 St. Peter\'s 6 Garden; 2021/22 4 Cayon 5 Village 6 St. Peter\'s. O 3º do pódio está errado em 7 edições.',
  'Tabelas finais da fase final na página (Final Four / Super Six): 2002/03 3 Garden Hotspurs 1 pt 0-3, 4 Cayon 1 pt 2-6 (stkitts03 l.173); 2004/05 3 Garden 3 pts, 4 Newtown 3 (stkitts05 l.108); '
  '2005/06 o SKNOC pôs o Garden Hotspurs no Final Four no lugar do Conaree ("Garden Hotspurs should enter the Final Four instead of Conaree United", l.238-242): 3 Garden 3, 4 Newtown 1 (l.260); '
  '2010/11 3 Conaree 1 pt 3-5, 4 Newtown 1 pt 2-4 (l.443); 2012/13 3 Village 3, 4 Garden 2 (l.259); 2015/16 3 St. Pauls 4, 4 Newtown 1 (l.329); '
  '2019/20 3 Cayon 8, 4 Garden 7, 5 St. Peters 5, 6 Conaree 2 (l.332); 2021/22 3 Garden 8, 4 Village 5, 5 St. Peters 5, 6 Cayon 3 (l.326); 2023 3 UORJ 8, 4 Cayon 7, 5 Conaree 6, 6 Newtown 1 (l.346). '
  'D-02/D-32: "campeão e vice; depois a última fase de liga" (como VIN1-004, DOM1-002). | SUGESTÃO: do 3º para baixo a ordem da tabela da fase final (acima), depois os demais pela 1ª fase; '
  '2005/06: 1 Village, 2 St. Paul\'s, 3 Garden Hotspurs, 4 Newtown, 5 Conaree, 6 St. Peter\'s, 7 Cayon. Causa: ler_rsssf.py (l.388) cria toda Tabela com fase "" e o tabelas_publicadas.csv grava a do Final Four como '
  '"Primeira fase"; classificacao_comum.d02() só usa tabela com fase, e cai na ordem por pontos; nas edições incompletas (2002/03, 2004/05, 2005/06) importar.classificacao nem chama a d02. '
  'Nas edições que hoje dão certo é coincidência (pontos totais na mesma ordem). mexer em: coleta/skn-1/ler_rsssf.py (fase da tabela da fase final) e coleta/skn-1/importar.py (classificacao: D-02 também nas incompletas); '
  'conferir as outras ligas que copiaram o leitor (Tabela com fase "").',
  R + 'stkitts03.html ; stkitts05.html ; stkitts06.html ; stkitts2011.html ; stkitts2013.html ; stkitts2016.html ; stkitts2020.html ; stkitts2021.html ; stkitts2023.html', 'alta', 'coleta-concacaf', 'aberto'),
 ('B rebaixados (frase desfeita)', '2011/12', 'Cayon Rockets; Mantab',
  'Cayon Rockets (8º) e Mantab (9º) marcados rebaixados; os dois jogam 2012/13 (Cayon cai de novo em 2012/13).',
  'stkitts2012 l.40-43: "8.Cayon FC ... Relegated", "9.Mantab FC ... Relegated" e logo abaixo "NB: Cayon and Mantab were eventually retained for the top level"; stkitts2013 tem os dois na tabela de 2012/13. '
  '| SUGESTÃO: tirar a marca dos dois, com a nota "mantidos na 1ª divisão (eventually retained)"; mexer em: coleta/comum-concacaf/classificacao_comum.py (_REL_NEGADO sem "retained"; vale para as 41 ligas) ou NAO_REBAIXADOS de coleta/skn-1/importar.py.',
  R + 'stkitts2012.html ; ' + R + 'stkitts2013.html', 'alta', 'coleta-concacaf', 'aberto'),
 ('B rebaixados (frase da página)', '1999; 2001/02', "St. Peter's (1999); Blackburns, St. Peter's (2001/02)",
  'Nenhum rebaixado em 1999 e 2001/02 (as duas classificações só têm campeão e vice).',
  'stkitts00 l.12 (abertura de 2000/01): "Relegated to First Division: St. Peter\'s FC" (o St. Peter\'s não joga 2000/01); stkitts02 l.78: "Relegated: Blackburns FC and St. Peter\'s FC": o St. Peter\'s não joga 2002/03 e volta em 2003/04 como campeão da Division 1 ("Champions and Promoted: St. Peter\'s FC", stkitts03 l.226); '
  'o Blackburns, porém, joga a 1ª divisão de 2002/03 (stkitts03 l.25, 7º), sem nota de que foi mantido. '
  'Mesmo caso do LCA1-001 (rebaixado fora da classificação parcial). | SUGESTÃO: St. Peter\'s rebaixado em 1999 e em 2001/02; o Blackburns de 2001/02 sem a marca, com a nota "a página dá rebaixado, mas jogou 2002/03 na 1ª divisão". Pela D-134 (lca-1 2016), entram na lista de baixo (D-38) com a marca de rebaixado, ou na observação da edição enquanto o esquema exigir posição '
  '(pedido já feito ao agente 1 em 23/12); mexer em: REBAIXADOS_OUTRAS_FONTES de coleta/skn-1/importar.py (a frase "Relegated:" em linha à parte e a da página seguinte não são lidas por classificacao_comum.rebaixados_do_ano).',
  R + 'stkitts00.html ; ' + R + 'stkitts02.html', 'alta', 'coleta-concacaf', 'aberto'),
 ('B rebaixados (sem frase)', '2008/09; 2006/07', 'St. Thomas Trinity Strikers (2008/09); Cayon Rockets (2006/07)',
  '2008/09: St. Thomas 10º sem marca (Cayon, Parsons e Lodge, 11º a 13º, marcados); 2006/07: nenhum rebaixado (Cayon 9º e último).',
  '2008/09: na tabela da Super League a linha de corte está entre o 9º e o 10º (stkitts09 l.159-161), e o St. Thomas joga a Division One 2009/10 ("St. Thomas Strikers promoted", stkitts2010 l.743). '
  '2006/07: Wikipédia en Cayon Rockets: "They were relegated from the Saint Kitts Premier Division in 2006/07"; o Cayon não joga 2007/08 e volta em 2008/09; a RSSSF não escreve. '
  '| SUGESTÃO: marcar os dois com a nota da prova (2008/09 pela linha da tabela e a Division One do ano seguinte; 2006/07 pela Wikipédia en); mexer em: REBAIXADOS_OUTRAS_FONTES de coleta/skn-1/importar.py.',
  R + 'stkitts09.html ; ' + R + 'stkitts2010.html ; https://en.wikipedia.org/wiki/Cayon_Rockets', 'media', 'coleta-concacaf', 'aberto'),
 ('B classificação parcial', '2001/02', 'Garden Hotspurs; Blackburns',
  'Classificação com 2 linhas: 1 Cayon Rockets (sem números), 2 Garden Hotspurs com 3 J 3-0-0 10-2 9 pts; num_clubes 6; St. Peter\'s, Newtown, St. Paul\'s e Village jogaram e estão fora.',
  'stkitts02 l.31: "1.Garden Hotspurs 3 3 0 0 10- 2 9" é a tabela depois da 3ª rodada, não a final; a Premier Division tinha 7 clubes (Blackburns, rebaixado, não tem jogo na página). '
  '| SUGESTÃO: vice sem números (sem_campanha, como o campeão), com a nota "a página só dá o topo depois de 3 rodadas"; num_clubes 7; os 4 que jogaram vão para a lista D-38; mexer em: coleta/skn-1/importar.py (classificacao, edição incompleta).',
  R + 'stkitts02.html', 'media', 'coleta-concacaf', 'aberto'),
 ('C jogos (pré-temporada)', '2001/02', 'Cayon Rockets; Garden Hotspurs',
  'Cayon Rockets 1-1 Garden Hotspurs, 23/09/2001, na "Primeira fase" (fase de liga).',
  'stkitts02 l.18-19: "Pre-Season Match ? [Sep 23]" (jogo de pré-temporada, antes da Round 1). | SUGESTÃO: tirar o jogo (CORRIGE com descartar); mexer em: coleta/skn-1/explicacoes.py (CORRIGE) ou ler_rsssf.py (seção "Pre-Season").',
  R + 'stkitts02.html', 'media', 'coleta-concacaf', 'aberto'),
 ('C datas (cabeçalho na coluna da nota)', '2008/09; 2019/20', 'Conaree; Garden Hotspurs; Village Superstars; St. Thomas Trinity Strikers; Cayon Rockets; St. Peter\'s; Challengers United; Parsons United',
  '2008/09: Conaree 2-2 Garden Hotspurs e Village 3-0 St. Thomas com 14/05/2009; Challengers United 3-0 Parsons United como vitória normal e observação "not played; May 16]   apparently awarded". '
  '2019/20: Cayon Rockets 1-0 St. Peter\'s com 24/11/2019; o Newtown x Saddlers tem "...Nov 26]   award may be revoked" na observação.',
  'Na página, a linha do cabeçalho de data tem também o fim da nota do jogo de cima, na coluna da direita: stkitts09 l.266-267 "Challengers United 3-0 Parsons [not played;" / "[May 16]   apparently awarded]"; '
  'stkitts2020 l.55-56 "Newtown United awd Saddlers United [awarded 0-3; originally 4-3;" / "[Nov 26]   award may be revoked]". A SKNFA (sknfa.com, evento da Premier League 2019/20) dá o Cayon x St. Peters em 26/11/2019. '
  '| SUGESTÃO: 16/05/2009 nos dois jogos de 2008/09 e 26/11/2019 no Cayon x St. Peter\'s; Challengers x Parsons como "awd" 3-0 com "não disputado; aparentemente dado ao Challengers"; observações sem o texto da data; '
  'mexer em: coleta/comum-concacaf/rsssf_concacaf.py (nota da coluna da direita que continua na linha da data: separar a data antes de juntar a nota) ou CONSERTA_TEXTO de coleta/skn-1/explicacoes.py.',
  R + 'stkitts09.html ; ' + R + 'stkitts2020.html ; https://sknfa.com/wp-json/sportspress/v2/events?leagues=19', 'media', 'coleta-concacaf', 'aberto'),
 ('C observações (nota cortada)', '1996; 1997; 2008/09; 2010/11; 2013/14; 2025', 'Newtown United; Cayon Rockets; Challengers United; St. Paul\'s United; Village Superstars; Security Forces United',
  'Observação vazia ou cortada: 1996 Newtown 1-1 Cayon (vazia); 1997 Cayon 5-0 Newtown ("...due to suspension of"); 2008/09 05/07 Challengers x St. Thomas abd ("abandoned at 2-0 in 69\';"); '
  '2010/11 12/06 St. Paul\'s 1-0 Newtown ("abandoned at 1-0 in 70\';"); 2013/14 06/05 Village awd Newtown ("awarded 3-0, jersey"); 2025 13/07 Security Forces awd Sandy Point ("awarded 0-3, Security Forces").',
  'Notas de 2 a 3 linhas na página: stkitts96 l.13-16 ("Cayon had beaten Newtown in the first half of the season; red card for Mickey Dunrod..."); stkitts97 l.14-16 ("...later points awarded to Cayon anyway"); '
  'stkitts09 l.399-400 ("St Thomas walked off"); stkitts2011 l.438-439 ("Newtown walked off"); stkitts2014 ("clash; Newtown held responsible"); stkitts2025 l.197-198 ("forfeited"). '
  'É a nota na coluna da direita, feita só na liga em cub-1 e vin-1 (recado de 23/12, item 4). | SUGESTÃO: observação inteira; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (_nota_em_coluna no comum) ou CONSERTA_TEXTO de coleta/skn-1/explicacoes.py. '
  'Achado de varredura: revisao/SKN1/cc_notas.py.',
  R + 'stkitts96.html ; stkitts97.html ; stkitts09.html ; stkitts2011.html ; stkitts2014.html ; stkitts2025.html', 'baixa', 'coleta-concacaf', 'aberto'),
 ('C rodadas e texto', '2001/02', 'Garden Hotspurs; Cayon Rockets',
  '2001/02: os jogos de 23 e 24/02/2002 com rodada 3 (herdada da "Round 3 [Nov 11]"); no Final Four os jogos da "Round 1" com rodada 3; observação "Rockets" no Garden Hotspurs 0-2 Cayon Rockets.',
  'stkitts02 l.28-38 e l.53-59: os jogos de fevereiro vêm depois de uma tabela parcial, sem rodada; o Final Four tem "Round 1" e "Round 2"; a linha é "Garden Hotspurs 0-2 Cayon  Rockets" (dois espaços). '
  '| SUGESTÃO: rodada vazia nos jogos de fevereiro, rodada 1 nos dois do Round 1, observação vazia; mexer em: coleta/skn-1/explicacoes.py (CONSERTA_TEXTO: "Cayon  Rockets") e ler_rsssf.py (rodada herdada).',
  R + 'stkitts02.html', 'baixa', 'coleta-concacaf', 'aberto'),
 ('A nome oficial', '1951/52 a 2025/26', '',
  'nome_oficial "SKNFA Premier League <ano>" em todas as 50 edições.',
  'A liga se chamou Premier Division (RSSSF 1999 a 2007/08), SKNFA Digicel Super League (2008/09 a 2018/19: títulos das páginas stkitts09 a stkitts2019; Wikipédia en "2015–16 SKNFA Super League", '
  '"previously SKNFA Digicel Super League") e SKNFA Premier League (2019/20 em diante; de 1951/52 a 1998 o nome não é conhecido). | SUGESTÃO: nome por época, sem o patrocinador ("Premier Division", "Super League", "Premier League"); mexer em: coleta/skn-1/edicoes.py (_nome).',
  'https://en.wikipedia.org/wiki/SKNFA_Premier_League ; ' + R + 'stkitts09.html', 'baixa', 'coleta-concacaf', 'aberto'),
 ('E clubes (identidade)', '2012/13 a 2016/17; 2017/18 a 2023', 'SPD United; Saddlers United',
  'Dois clubes: "SPD United" (2012/13 a 2016/17) e "Saddlers United" (2017/18 a 2023), separados "sem fonte de continuidade" (clubes_skn.py).',
  'Wikipédia en (artigo "SPD United FC"): "Saddlers United Football Club (formerly known as SPD United FC)"; a SKNFA chama os dois de "Fast Cash SPD United" (2015/16, 2016/17) e "Fast Cash Saddlers United" (2017/18 em diante), o mesmo patrocinador; '
  'a RSSSF: "SPD = Saddler Parsons and Dieppe Bay" (stkitts2011 l.484). Em 2016/17 o SPD (8º) não cai (caem UORJ e Sandy Point) e some em 2017/18, quando entra o Saddlers United. '
  '| SUGESTÃO: decisão SKN1-D1 (rec.: A, um clube só "Saddlers United", com "SPD United" como nome de época e a fusão de 2010 na observação; o Saddlers FC de 2000/01 fica à parte); mexer em: coleta/skn-1/clubes_skn.py (REGRAS).',
  'https://en.wikipedia.org/wiki/SPD_United_FC ; https://sknfa.com/wp-json/sportspress/v2/events?leagues=19 ; ' + R + 'stkitts2011.html', 'media', 'coleta-concacaf', 'aberto'),
 ('C placares (2ª fonte)', '2015/16; 2016/17; 2017/18; 2021/22; 2024', 'Conaree; Cayon Rockets; Village Superstars; United Old Road Jets; Saddlers United; St. Paul\'s United; St. Peter\'s; Bath United; Trafalgar Southstars; Newtown United',
  'Placar da RSSSF em 7 jogos: 11/10/2015 Conaree 4-0 Cayon; 25/09/2016 Village 1-2 UORJ; 14/04/2018 Saddlers 2-1 St. Paul\'s; 01/05/2018 Saddlers 0-1 St. Peter\'s; 05/03/2021 Saddlers 4-0 Bath; 04/04/2021 UORJ 12-0 Trafalgar; 14/07/2024 UORJ 3-0 Newtown.',
  'SKNFA (sknfa.com, eventos da Premier League): 4-2; UORJ 1-2 Village (o vencedor muda); 1-0; 3-0; 5-0; 11-0; 3-1. Nos outros 1.098 dos 1.107 jogos casados (2015/16 a 2025/26) o placar é igual (revisao/SKN1/cc_sknfa.py). '
  '| SUGESTÃO: manter a RSSSF até uma 3ª fonte (a página não tem os autores desses jogos) e pôr a divergência na observação; mexer em: coleta/skn-1/explicacoes.py.',
  'https://sknfa.com/wp-json/sportspress/v2/events?leagues=19 ; ' + R + 'stkitts2016.html ; stkitts2017.html ; stkitts2018.html ; stkitts2021.html ; stkitts2024.html', 'baixa', 'coleta-concacaf', 'aberto'),
 ('E escudos e bandeira', '', '(34 clubes)',
  'Banco: país SKN sem bandeira em painel/bandeiras e nenhum dos 34 clubes com escudo.',
  'O ogol não tem a liga; a SKNFA (sknfa.com/team/<clube>/) tem o escudo de cada clube atual e a Wikipédia en tem os de Cayon Rockets, SPD/Saddlers United, St. Peters, UORJ, St. Thomas e Village Superstars. '
  '| SUGESTÃO: baixar a bandeira e os escudos dessas fontes antes de publicar; mexer em: painel/bandeiras e baixar_escudos.py.',
  'https://sknfa.com/ ; https://en.wikipedia.org/wiki/Cayon_Rockets', 'baixa', 'banco-painel', 'aberto'),
 ('A campeões, vices e finais', '1951/52 a 2025/26', '',
  '50 campeões; 25 finais (1999 em diante) com os placares da série.',
  'Wikipédia en (SKNFA Premier League, "Previous winners"): 50 de 50 campeões iguais (1952 = 1951/52; 2018/19 "abandoned" e 2020/21 "not held" sem edição, como no pacote); os placares das 25 séries finais batem com a lista da RSSSF (stkittschamp); '
  'na SKNFA, os jogos das finais de 2015/16 em diante também. A RSSSF conta "49 since 1963" e deixa o Rovers de 1951/52 fora da contagem, mas o lista; a Wikipédia conta 50 (Rovers 1). '
  'A 1ª divisão nacional é a liga de São Cristóvão (a Wikipédia en: "the Saint Kitts top division"; os clubes de Névis jogam nela desde 2015/16); a liga de Névis é regional, fora como no escopo A. | SUGESTÃO: nada.',
  'https://en.wikipedia.org/wiki/SKNFA_Premier_League ; ' + R + 'stkittschamp.html', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
 ('C jogos e datas (SKNFA)', '2015/16 a 2025/26', '',
  '1.107 jogos casados com a SKNFA (temporada + clubes + data a até 3 dias).',
  'SKNFA (sportspress, ligas Premier League, Super Six, Final 4 e Best of 3): 1.098 placares iguais (os 7 do outro achado e 2 que não são divergência: a final de 17/06/2016 que a SKNFA dá pelos pênaltis e um espaço), 1.088 datas iguais; '
  'das 19 datas diferentes, 1 é erro do pacote (2019/20, achado das datas) e 18 são de 1 a 3 dias sem padrão (a RSSSF tem os cabeçalhos por dia). Os jogos do Super Six e da final de 2019/20 em novembro e dezembro de 2020 (CONSERTA_TEXTO) estão nessas datas na SKNFA. '
  'O mando difere em 98 (estádio neutro: Warner Park). | SUGESTÃO: nada.',
  'https://sknfa.com/wp-json/sportspress/v2/events?leagues=19', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
 ('B rebaixados e identidades conferidos', '2017/18; 2004/05; 2005/06', 'St. Thomas Trinity Strikers; Saddlers United; Cayon Rockets',
  '2017/18: St. Thomas (8º) rebaixado e Saddlers United (9º) não; 2004/05 e 2005/06 como a página; Cayon FC = Cayon Rockets; Strikers = St. Thomas Trinity Strikers.',
  'A Wikipédia en 2017–18 marca o Saddlers e não o St. Thomas, mas o Saddlers joga 2018/19 e o St. Thomas não (stkitts2019 l.26-37): a RSSSF está certa ("NB: it is not clear why..."). 2004/05: "Strikers relegated" depois do playoff; 2005/06: playoff cancelado e os 4 admitidos (stkitts06 l.286). '
  'A SKNFA chama de "FLOW 4G Cayon Rockets" o clube que a RSSSF chama de "Cayon FC" em 2015/16 a 2017/18, e a Wikipédia dá ao Cayon Rockets os títulos de 2015/16 e 2016/17; a Wikipédia en: "St. Thomas Strikers FC (a.k.a. St. Thomas/Trinity Strikers)". '
  'Varredura do pacote: só o Cayon com 2 jogos em 28/03/2007 (da página, explicado); gols com autor x placar sem problema (906 gols). | SUGESTÃO: nada.',
  'https://en.wikipedia.org/wiki/2017%E2%80%9318_SKNFA_Premier_League ; ' + R + 'stkitts2019.html ; https://en.wikipedia.org/wiki/St_Thomas_Strikers_FC', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
]
lin = []
for k, a in enumerate(A, 1):
    lin.append(dict(zip(CAB, [f'SKN1-{k:03d}', 'skn-1'] + list(a))))
for nome in ('achados_SKN1.csv', 'achados_SKN1_cc.csv'):
    with open(os.path.join(OUT, nome), 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, CAB); w.writeheader(); w.writerows(lin)
print(len(lin), 'achados')
