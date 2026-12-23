"""Revisão BRAC1 (Acreano, bra-ac-1), 23/12/2026: grava SCRATCH/RC6/achados_BRAC1.csv com os achados da 1ª revisão.
Provas nos arquivos desta pasta (varredura.txt, comparar_bola.txt, comparar_ogol.txt, comparar_cdf.txt, penaltis.txt, awd.txt,
pares_extra.txt, d02_campanha.txt, clubes_banco.txt). Uso (raiz): python -I revisao/BRAC1/gera_csv.py <SCRATCH>"""
import csv, sys
from pathlib import Path

S = Path(sys.argv[1]) / 'RC6'
R = 'https://www.rsssfbrasil.com/tablesae/ac'
BOLA = 'https://www.bolanaarea.com/estaduais_ac_'
CDF = 'https://www.campeoesdofutebol.com.br/'
MC = 'https://namarcadacal.com.br/futebol-acreano-criacao-da-fad-43-titulos-disputados-e-muitos-clubes-e-craques/'
C = 'bra-ac-1'
A = [
    ('A títulos de 1919-1946 (antes da FAD)', '1919 a 1946 (24 edições)', 'Rio Branco-AC; Ypiranga-AC; AA Militar; Duque de Caxias-AC',
     '24 edições de 1919-1946 contadas como Campeonato Acreano com título (1919-1920 "Campeonato Riobranquense" com nota; LAET 1921-1946); o Rio Branco ganha 15 títulos nesse período',
     'Campeões do Futebol, pela revista oficial da federação ("Futebol Acreano em Revista", FFAC 2011): "A Federação de Futebol do Acre herdou a fundação de 24 de janeiro de 1947 [...]. Os títulos tidos como oficiais passam a valer a partir da disputa do campeonato realizado pela entidade no ano de 1947" (Rio Branco 34 títulos, contados de 1947); a lista da LAET fica numa página à parte ("Campeões da extinta Liga Acreana de Sports Terrestres e dos certames independentes"). O site da FFAC liga para o Na Marca da Cal, que conta "43 títulos disputados" pela FAD (1947-1988). A RSSSF e a Wikipédia contam desde 1919 (Rio Branco 49 na Wikipédia); o Futebol Nacional desde 1921. O escopo aprovado em 22/12 só tratou 1919-1920 | SUGESTÃO: decisão do Guilherme (BRAC1-D1); fonte: ' + CDF + 'acre.html, ' + CDF + 'acre_historia.html, ' + CDF + 'acre_laet.html, ' + MC + '; mexer em: coleta/bra-ac-1/edicoes.py (coluna oficial e observação, se for B)',
     CDF + 'acre.html; ' + CDF + 'acre_laet.html; ' + MC, 'alta', 'aberto'),
    ('A amador e profissional', '1919-1988; 1989-2026', '',
     'uma competição só; "era amadora (o profissionalismo começa em 1989)" na observação de cada edição de 1919-1988 e na da competição',
     'as três listas (RSSSF, Wikipédia "Fase Amadora"/"Fase Profissional", Futebol Nacional "1988: último campeonato amador") contam as duas eras juntas; o tratamento é o mesmo do Goiano (era amadora com nota) | SUGESTÃO: nada (a contagem de títulos de antes de 1947 é o BRAC1-001)',
     R + 'camp.htm; https://pt.wikipedia.org/wiki/Campeonato_Acriano_de_Futebol', 'baixa', 'nao-e-erro'),
    ('B punições e pontos de bônus', '2004; 2010; 1995', 'Atlético-AC; Plácido de Castro; Juventus-AC',
     'nenhum ajuste_pontos no pacote: 2004 Atlético com 17 pontos; 2010 Plácido de Castro com 17',
     'páginas: 2004 "[1] Six points deducted and a fine of 5,000 reais [...] for fielding an irregular player against Independência [May 5]" (1ª fase: Atlético 4 pontos); 2010 "[1] Lost 6 points for fielding a player irregularly" (tabela: 11); 1995 "Juventus and Atlético Acreano win two bonus points to the Final Phase". O recado da coleta chama a de 2004 de "erro da tabela" | SUGESTÃO: ajuste_pontos -6 (2004 Atlético, 2010 Plácido de Castro) e +2 (1995 Juventus e Atlético, na fase final); fonte: ' + R + '2004.htm, ' + R + '2010.htm, ' + R + '1995.htm; mexer em: coleta/bra-ac-1/importar.py (dicionário de ajustes)',
     R + '2004.htm; ' + R + '2010.htm; ' + R + '1995.htm', 'media', 'aberto'),
    ('B rebaixados que faltam', '2015; 2016; 2018; 2019; 2024; 2026', '',
     'rebaixados só em 2010-2013 (onde a tabela diz "Relegated")',
     'as páginas: 2015 "a pior equipe será rebaixada"; 2016 "bottom club is relegated"; 2018 "O pior time no somatório geral é rebaixado"; 2019 "Os 2 últimos colocados serão rebaixados"; 2024 "Os dois piores de cada grupo serão rebaixados" (e o Torneio de rebaixamento); 2026 "ADESG e São Francisco foram rebaixados". Em 2011-2013 o rebaixado volta no ano seguinte (fica como a página) | SUGESTÃO: situacao "rebaixado" de 2026 ADESG e São Francisco FC-AC e dos últimos de 2015, 2016, 2018, 2019 e 2024 pela tabela; fonte: ' + R + '2026.htm, ' + R + '2019.htm; mexer em: coleta/bra-ac-1/importar.py (rebaixados pela regra da página / dicionário à mão)',
     R + '2015.htm; ' + R + '2016.htm; ' + R + '2018.htm; ' + R + '2019.htm; ' + R + '2024.htm; ' + R + '2026.htm', 'alta', 'aberto'),
    ('C pênaltis não lidos', '1996; 2006', 'Juventus-AC; Rio Branco-AC; ADESG',
     '1996-07-07 Juventus 4-0 Rio Branco (2º Turno - Final) e 2006-04-23 Rio Branco 1-1 ADESG (1º Turno - Final, o ano do título da ADESG) sem os pênaltis',
     'páginas: "(pen.:4-3)" e "(pen. 7-8)"; o leitor só pega "[Pen x-y]"/"[pen. x-y?]" (17 jogos com pênaltis no pacote) | SUGESTÃO: pênaltis 4-3 e 7-8; fonte: ' + R + '1996.htm, ' + R + '2006.htm; mexer em: coleta/bra-ac-1/rsssf_ac1.py (pênaltis entre parênteses)',
     R + '1996.htm; ' + R + '2006.htm', 'media', 'aberto'),
    ('B desempate dentro da fase de liga', '2003', 'Rio Branco-AC; Vasco da Gama-AC',
     '2003-06-05 Rio Branco 1-0 Vasco da Gama na Primeira fase (2º jogo do par na fase de turno único)',
     'página: "Tie-breaking match [Jun 5] Rio Branco 1-0 Vasco da Gama / Rio Branco won the 1st stage" (plano 2.2: desempate fora da tabela) | SUGESTÃO: fase "Primeira fase - Desempate" (como 2001 "1º Turno - Desempate"); fonte: ' + R + '2003.htm; mexer em: coleta/bra-ac-1/rsssf_ac1.py (título "Tie-breaking match")',
     R + '2003.htm', 'media', 'aberto'),
    ('B ordem dos eliminados (D-02, RC5-014)', '1991; 1997; 2000; 2003; 2004; 2023', 'Vasco da Gama-AC; Independência; ADESG; Andirá-AC; Atlético-AC; Galvez EC',
     '1991 5º Vasco 4 pts, 6º Independência 6; 1997 4º ADESG 7 e 5º Andirá 3, 6º Atlético 12; 2000 3º Andirá 10, 4º Atlético 15; 2003 5º Andirá 6, 6º Independência 13 e 7º Atlético 9; 2004 3º Independência 16 e 4º Andirá 15, 5º Vasco 18 e 6º Atlético 17; 2023 3º Galvez 16, 4º Independência 18 (cada par parou na mesma fase)',
     'D-02: na mesma fase, pela campanha toda; o pacote ordena pelos "pontos da última fase" (o defeito RC5-014, ainda aberto); em 2004 a punição do Atlético (BRAC1-003) também conta. Lista em revisao/BRAC1/d02_campanha.txt | SUGESTÃO: reordenar pelos pontos da campanha; mexer em: o código comum da classificação calculada (RC5-014)',
     'docs/revisao/achados.csv (RC5-014); revisao/BRAC1/d02_campanha.txt', 'media', 'aberto'),
    ('D artilheiros', '1973; 1989; 1990; 2000; 2002; 2010; 2011; 2014; 2017; 2020; 2021; 2025', '',
     '1973: três "artilheiros" com 1 gol (contagem do único jogo da edição); 1989 Ivo 4; 1990 Gilmar 4; 2000 Marcelo 6; 2002 Tangará 7; 2010 Juliano César 12; 2011 Nílton Goiano 12; 2014 Gustavo 10; 2017 Marcelo Brás 10; 2020 Ciel 10; 2021 Digão 7; 2025 sem artilheiro (lista da RSSSF, uma fonte só)',
     'Bola na Área e Campeões do Futebol (revista da federação) concordam contra o pacote em 2010 (Juliano César 14), 2011 (Jô e Nilton Goiano, 11), 2014 (Gustavo 9) e 2017 (Marcelo Brás 11); só o CdF: 1989 Nilson do Carmo e Carlos César 4, 1990 Artur Duarte 6, 2000 Ricardo Tavares 8, 2002 Palmiro 8, 2020 Ciel e Daniego 9 (Bola: Ciel 10), 2021 Gabriel Moraes e Rodrigo Silva Lima 7 (Bola: Digão 7), 2025 Lucas Cassiano 8; bate nos outros 26 anos de 1989-2024 | SUGESTÃO: 2010, 2011, 2014 e 2017 pelas duas fontes; tirar 1973; nos 7 anos com uma fonte contra a outra, marcar fonte única ou seguir a D-75 (só com duas fontes); fonte: ' + CDF + 'acre_artilheiros.html e ' + BOLA + 'ranking.htm; mexer em: coleta/bra-ac-1/pacote.py (artilheiros; ARTILHEIRO_FORA)',
     CDF + 'acre_artilheiros.html; ' + BOLA + 'ranking.htm', 'media', 'aberto'),
    ('C placar contra duas fontes', '2008', 'Náuas; Plácido de Castro',
     '2008-05-25 Náuas 1-0 Plácido de Castro (Segunda fase)',
     'Bola na Área e ogol: Náuas 0x1 Plácido de Castro. Amostra: Bola 860 jogos casados (2002-2022), 852 placares e 832 datas iguais; das 8 diferenças, esta é a única em que o ogol concorda com o Bola (as outras ficam); Campeões do Futebol 1947 (20 jogos) e 2013: 25 de 26 | SUGESTÃO: 0-1 em placares_corrigidos.csv; fonte: https://www.ogol.com.br/jogo/2008-05-25-nauas-placido-de-castro/541847 e ' + BOLA + '2008.htm; mexer em: data/coleta/bra-ac-1/placares_corrigidos.csv',
     BOLA + '2008.htm; https://www.ogol.com.br/jogo/2008-05-25-nauas-placido-de-castro/541847', 'media', 'aberto'),
    ('A vice de 1951', '1951', 'Independência; América-AC',
     'vice Independência (Wikipédia e a tabela da página; o Futebol Nacional divide com o Boulevard)',
     'Campeões do Futebol (revista da federação) e Na Marca da Cal ("os dirigentes decidiram que o campeão da temporada seria o clube com maior número de pontos [...] O América ficou na segunda posição"): América | SUGESTÃO: decisão do Guilherme (BRAC1-D2); fonte: ' + MC + ' e ' + CDF + 'acre.html; mexer em: coleta/bra-ac-1/importar.py (VICES_MANUAIS)',
     MC + '; ' + CDF + 'acre.html', 'media', 'aberto'),
    ('A vices numa 4ª fonte', '1921; 1952; 2020', 'Acreano SC; Rio Branco-AC; Atlético-AC',
     '1921 Acreano SC; 1952 Rio Branco; 2020 Atlético',
     '1921: Campeões do Futebol Ypiranga (Wikipédia e a página: Acreano); 1952: Na Marca da Cal Rodoviário ("não consta a presença do Rio Branco na classificação"; Wikipédia, FN e CdF: Rio Branco); 2020: CdF Rio Branco (Wikipédia e Bola: Atlético). Campeões 97/97 (CdF), 98/98 (Wikipédia), 18/18 (Bola); vices 79/92, 81/97, 18/18 (as outras diferenças são grafia) | SUGESTÃO: manter (regra 2 de 3); 1952 com nota',
     CDF + 'acre.html; ' + MC + '; ' + BOLA + 'ranking.htm', 'baixa', 'nao-e-erro'),
    ('D autores com lixo', '1950; 2004; 2005; 2006; 2009; 2022', '',
     'caractere quebrado (U+FFFD) em 2004-2006: "Van�lson" (7), "Valcl�cio" (5), "Piti�" (6), "Bab�" (4), "Tat�", "M�ssimo", "Juscel�neo/OG", "W�nderson", "??"; "JoÃ£o Paulo" e "GessÃ©" (2022); "Bararu ?p", "Osvaldo ?p", "Andremedes ?p" (1950); "Marquinhos ?", "Lucas ?c" (2009); "?" em 7 gols',
     'o recado diz que ficaram com "?", mas no pacote está o caractere de substituição; o testar_carga só trava nome de CLUBE quebrado | SUGESTÃO: Vanílson, Valclécio, Pitiú, Babá, Tatá, Mássimo, Juscelíneo (gol contra no tipo), Wánderson (grafias da lista de artilheiros e do Bola na Área), João Paulo, Gessé; marcadores "?p"/"?c" para o tipo; mexer em: coleta/bra-ac-1/rsssf_ac1.py (grafias) e coleta/comum/testar_carga.py (travar U+FFFD e "Ã" também em gols.csv)',
     R + '2004.htm; ' + R + '2022.htm', 'baixa', 'aberto'),
    ('B nomes das fases (2 grupos + hexagonal)', '2022; 2023; 2024', '',
     '2022 "1º Turno" e "2º Turno"; 2023 "1º Turno" e "Segunda fase"; 2024 "1º Turno", "2º Turno" e "Torneio de rebaixamento"',
     'Wikipédia: "Hexagonal final" nos três anos (1ª fase em 2 grupos e hexagonal, sem final) | SUGESTÃO: "Primeira fase" e "Hexagonal final"; mexer em: coleta/bra-ac-1/importar.py (FASE_ANO / nomes do Futebol Nacional)',
     'https://pt.wikipedia.org/wiki/Campeonato_Acriano_de_Futebol', 'baixa', 'aberto'),
    ('E clubes', '', 'Rio Branco-AC; Atlético-AC; Juventus-AC; Independência; Plácido de Castro',
     'Rio Branco-AC, Atlético-AC, Juventus-AC, Independência, Plácido de Castro, Vasco da Gama-AC, ADESG, Galvez EC, SC Humaitá, Náuas, Andirá-AC e São Francisco FC-AC com o mesmo cadastro das Séries B-D e da Copa; 26 novos com -AC onde o nome já existe',
     'identidades coerentes com o banco (revisao/BRAC1/clubes_banco.txt); Atlético Clube Juventus separado do Atlético Acreano; ADESG = "S Guiomar" | SUGESTÃO: nada',
     'revisao/BRAC1/clubes_banco.txt', 'baixa', 'nao-e-erro'),
]
with open(S / 'achados_BRAC1.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao'])
    for i, (item, ed, cl, painel, fonte_diz, fonte, grav, sit) in enumerate(A, 1):
        w.writerow([f'BRAC1-{i:03d}', C, item, ed, cl, painel, fonte_diz, fonte, grav, 'coleta-brasil', sit])
print(len(A), 'achados')
