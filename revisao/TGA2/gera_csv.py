"""Revisão TGA2 (23/12/2026): grava os achados da tga-2 em <SCRATCH>/RC6/achados_TGA2.csv.
Uso (raiz): python -I revisao/TGA2/gera_csv.py <pasta RC6 do scratchpad>"""
import csv, sys
S = sys.argv[1]
R = 'https://www.rsssf.org/tablest/'
H = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao']
L = [
    ['TGA2-001', 'tga-2', 'C W.O. (bt/lt) na final', '2021', "Nukuhetulu x Ha'amoko United (final, 18/12/2021); Longolongo x Ha'amoko United e Marist (Tonga) x Nukuhetulu (semifinais, 11/12)",
     'pacote: a final e as duas semifinais da Division II de 2021 gravadas com resultado_especial "wo" (vitória sem placar): na tela o título sai de um W.O.',
     'RSSSF tonga2021 (linhas 354-362): "Longolongo lt Ha\'amoko", "Marist lt Nukuhetulu", "Final [Dec 18] Nukuhetulu bt Ha\'amoko": jogos disputados com placar desconhecido, não W.O. (os W.O. da mesma página vêm escritos "awd" ou "w/o" com "forfeited", linhas 299, 303, 331 e 350). É o CIV1-014/LCA1-007, aqui na final | SUGESTÃO: o código de "vitória sem placar conhecido" do conserto do CIV1-014 (não "wo"), com a observação "placar desconhecido (a RSSSF diz só quem venceu)"; fonte: ' + R + 'tonga2021.html ; mexer em: coleta/tga-2/importar.py (linhas 181 e 264-265, d["esp"] = "wo")',
     R + 'tonga2021.html', 'media', 'coleta-oceania', 'aberto'],
    ['TGA2-002', 'tga-2', 'E cidades que faltam', '2019; 2021', "Fua'amotu; Longolongo",
     'pacote (clubes.csv): Fua\'amotu e Longolongo sem cidade',
     'RSSSF tonga2019 (linhas 125-136, tabela de participantes): "Fua\'amotu - Fua\'amotu - Tatakamotonga - Tongatapu"; "Longolongo - Nuku\'alofa (City) - Kolomotu\'a". O Ahonohou e os dois Houmakelikao ficam sem vila na própria página | SUGESTÃO: cidade "Fua\'amotu" e "Nuku\'alofa"; fonte: ' + R + 'tonga2019.html ; mexer em: o dicionário de cidades dos clubes da tga-2 em coleta/tga-2/importar.py',
     R + 'tonga2019.html', 'baixa', 'coleta-oceania', 'aberto'],
    ['TGA2-003', 'tga-2', 'E times B de 2010/11 e Veitongo', '2010/11', "Ha'amoko United B; Kolofo'ou B; Longoteme B; Manuka B; Veitongo",
     'pacote: os 4 clubes da First Division com o mesmo nome de um clube da Premier Division da mesma temporada viraram "B"; o Veitongo campeão é o clube da vila, separado do Lotoha\'apai United',
     'RSSSF tonga2011: a Premier Division 2010/11 (linhas 19-85) tem Ha\'amoko, Kolofo\'ou, Longoteme e Manuka, e a First Division (linhas 126-149) também ("Popua 8-0 Kolofo\'ou", "Longoteme 1-0 Ha\'amoko", "Lapaha 5-2 Manuka"): um clube não joga duas divisões, então os da 2ª são os segundos times. Tonga tem o costume: em 2009 Ha\'amoko e Longoteme jogaram a First e a Second Division ao mesmo tempo (tonga09, linhas 61-63 e 80-81), e em 2019 a RSSSF escreve "(2nd)". Veitongo x Lotoha\'apai: na Challenge Cup 2011 os dois jogam a mesma rodada, em grupos diferentes ("Veitongo 5-2 \'Ahau" e "Loto Ha\'apai 14-0 Va\'epopoa", linhas 103-106), e o Lotoha\'apai jogava a Premier de 2010/11. Sem 2ª fonte fora da RSSSF | está certo',
     R + 'tonga2011.html ; ' + R + 'tonga09.html', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['TGA2-004', 'tga-2', "E Warlords = Ngele'ia", '2013/14', "Ngele'ia",
     'pacote: "Warlord"/"Warlords" da Division 1 de 2013/14 = Ngele\'ia (da tga-1)',
     'RSSSF tonga2021: "Ngelei\'a Warlords" (linhas 32 e 86) e "Ngele\'ia Warlord" (linha 464): o apelido é do Ngele\'ia | está certo',
     R + 'tonga2021.html ; ' + R + 'tonga2014.html', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['TGA2-005', 'tga-2', 'E os dois Houmakelikao e o Hihifo Young Stars', '2019; 2021', 'Houmakelikao Steelers; Houmakelikao Zion; Hihifo Young Stars',
     'pacote: "Houmakelikao Steeler(s)" e "Houmakelikao Zion" são dois clubes novos, separados entre si e do Houmakelikao (tga-1 1990-91 e tga-2 2010/11); "Hihifo Young Stars" separado do Hihifo Gents (= Fahefa)',
     'RSSSF tonga2019 (linhas 130-131 e 155): os dois Houmakelikao jogam a mesma Division I de 2019 e se enfrentam nas quartas ("Houmakelikao Steeler 3-1 Houmakelikao Zion"): são dois times; nenhuma fonte diz qual deles (se algum) continua o Houmakelikao antigo, e a busca não achou nada além da RSSSF e da OFC: separados pelo caso Pas Hamedan. RSSSF tonga2021 (linhas 122 e 125): "Hihifo Gents 2-0 Ha\'amoko" e "Hihifo Young Stars awd Nukuhetulu" na mesma rodada da Stage I: dois times | está certo (sem 2ª fonte)',
     R + 'tonga2019.html ; ' + R + 'tonga2021.html', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['TGA2-006', 'tga-2', 'B tabela de 2019 e D-02', '2019', '10 clubes',
     'pacote: classificação de 2019 pela fase alcançada (Nukuhetulu, \'Ahau; semifinalistas Houmakelikao Steelers e Longoteme B; os 4 das quartas; os 2 de fora), com V/E/D/pontos da fase regular e o saldo na observação',
     'RSSSF tonga2019 (linhas 138-165): a "Reported Final Table" só tem o saldo, com 81 vitórias para 82 derrotas, 17 empates e saldo total -6 (a página avisa); a ordem do pacote segue a D-02 e o playoff (quartas, semifinais, final 2-1). Nukuhetulu campeão e \'Ahau vice batem com o Oceania Football Center (04/12/2019). A Wikipédia en ("Nukuhetulu FC") diz que o clube estreou em 2020: está errada, a RSSSF e a OFC têm 2019 | está certo (limite da fonte)',
     R + 'tonga2019.html ; https://oceaniafootballcenter.org/2019/12/04/tonga-football-season-champions-are-defined/', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['TGA2-007', 'tga-2', 'A coerência com a tga-1', '2009 a 2023', '35 clubes',
     'pacote: nenhum clube na tga-1 e na tga-2 na mesma temporada, fora o Popua (tga-1 2013 e tga-2 2013/14)',
     'O Popua é 4º e último da tga-1 de 2013 (temporada de calendário, RSSSF tonga2013 linha 23) e joga a Division 1 de 2013/14, que começou em out/2013 (tonga2014): temporadas seguidas, não a mesma. Os 17 clubes em comum têm o nome e a cidade da tga-1. O Nukuhetulu sobe em 2019 e volta a jogar a 2ª em 2021 porque a Stage I de 2021 redistribuiu as divisões (tonga2021, linhas 22 e 127-131: perdeu nas oitavas, "Hihifo Young Stars awd Nukuhetulu"); sobe de novo e está na tga-1 de 2022 | está certo',
     R + 'tonga2021.html ; ' + R + 'tonga2013.html', 'baixa', 'coleta-oceania', 'nao-e-erro'],
]
with open(f'{S}/achados_TGA2.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(H); w.writerows(L)
print(len(L), 'achados')
