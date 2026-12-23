"""Revisão SAM2 (23/12/2026): grava os achados da sam-2 em <SCRATCH>/RC6/achados_SAM2.csv.
Uso (raiz): python -I revisao/SAM2/gera_csv.py <pasta RC6 do scratchpad>"""
import csv, sys
S = sys.argv[1]
R = 'https://www.rsssf.org/tabless/'
FS = 'https://www.footballsamoa.ws/'
H = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao']
L = [
    ['SAM2-001', 'sam-2', 'A campeão (2020) e time B', '2020', 'Lupe ole Soaga B; USP; Lion of Judah; Faleasi\'u',
     'pacote: 2020 só com os 4 primeiros pelo Samoa Observer (1 Lupe ole Soaga B, 2 USP, 3 Lion of Judah, 4 Faleasi\'u); o "Lupe o le Soaga" lido como time B',
     'Segunda fonte, da federação: footballsamoa.ws, "Upolu Senior League a success" (05/12/2020): "First Division Men\'s 1st Place: Lupe o le Soaga, 2nd Place: USP, 3rd Place: Lion of Judah, 4th Place: Faleasi\'u SC"; a foto diz "Champions for Premier Women\'s, Premier Men\'s and First Division – 2020" (o Lupe o le Soaga ganhou as três), o que confirma a leitura de time B (o principal é o campeão da sam-1 de 2020). A mesma página dá o artilheiro (Fredly Nipiko, USP) sem o número de gols: fica na observação. O Lion of Judah 3º de 2020 é o mesmo da Premier de 2021 (Aele): a RSSSF samoa2021 (linha 43) o chama de "newly formed club", o que não contradiz um clube criado em 2020 | está certo',
     FS + 'upolu-senior-league-a-success/ ; https://www.samoaobserver.ws/category/sport/75329', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['SAM2-002', 'sam-2', 'A campeões (2ª fonte)', '2010/11; 2017', 'Vaimoso; Lupe ole Soaga B, Sogi, Moata\'a',
     'pacote: 2010/11 campeão Vaimoso; 2017 só os 3 primeiros (Lupe ole Soaga B, Sogi, Moata\'a)',
     'footballsamoa.ws (federação): "Vaimoso SC won the SamoaTel First Division" (17/03/2011, archives-153); "The Lupe o le Soaga team took home first place for first division Men\'s National League, Sogi Soccer Club in second place while Moata\'a in third spot" e "Lupe o le Soaga also topped the Premier Men\'s National League" (08/01/2018, faatoia-and-lupe-ole-soaga-dominate): os 3 de 2017 na mesma ordem e o time B confirmado. Com o Samoa Observer de 2018 (coleta), 4 das 12 edições com campeão têm 2ª fonte (2010/11, 2017, 2018, 2020); 1984, 2001, 2004, 2012/13, 2014/15, 2016, 2021 e 2022 só têm a RSSSF | está certo',
     FS + 'archives-153/ ; ' + FS + 'faatoia-and-lupe-ole-soaga-dominate/', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['SAM2-003', 'sam-2', 'B tabela de 2016', '2016', 'Togafuafua; Lepea; Vaitele-Uta B',
     'pacote: a "Reported Final Table" de 13 clubes, campeão Togafuafua pelo saldo (30 pontos, +30) sobre o Lepea (30, +15); o 17-5 do Vaitele-Uta B (2-3-7) com a nota "saldo absurdo"',
     'RSSSF samoa2016 (linhas 238-256): é a tabela divulgada, e a própria página avisa ("2 more losses than wins ... reported goal difference of Vaitele Uta SC B is absurd"); a soma dos empates também é ímpar (21). Sem jogos nem 2ª fonte para corrigir: fica como a fonte, com o aviso (D-44). O título não muda o acesso: Togafuafua e Lepea subiram os dois pelo playoff (linhas 225-226, "Promoted"), e os dois estão na sam-1 de 2017 | está certo (limite da fonte)',
     R + 'samoa2016.html', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['SAM2-004', 'sam-2', 'B tabela de 2014/15', '2014/15', 'Vaiusu',
     'pacote: a "Reported Table" de 12 clubes com 10 jogos cada como classificação final; campeão o Vaiusu',
     'RSSSF samoa2015 (linhas 186-200): a tabela tem 10 das 11 rodadas; o Vaiusu (28) tem 5 pontos sobre o Faatoia United (23) e já não pode ser alcançado; os dois foram ao torneio de acesso (linhas 163-179: o Vaiusu subiu, o Faatoia ficou) | está certo; a classificação é parcial e deve dizer isso na observação da edição (já diz "não fecha um turno")',
     R + 'samoa2015.html', 'baixa', 'coleta-oceania', 'nao-e-erro'],
    ['SAM2-005', 'sam-2', 'C datas (2 jogos no mesmo dia)', '2010/11', "Fa'atoia United; Kiwi B; Moata'a B; Lupe ole Soaga",
     'pacote: 6 clubes com 2 jogos no mesmo dia: Fa\'atoia United em 01/09/2010 (Vaiala 0-0 e x Lupe ole Soaga 0-0) e em 01/02/2011 (Adidas B 2-3 e One Way Wind 2-2); Kiwi B em 18/09/2010 (x Adidas B 1-5 e Leauvaa 1-4 Kiwi B); Moata\'a B em 03/02/2011 (2-3 Fa\'atoia e Kiwi B 8-1); Lupe ole Soaga em 02/02/2011 (6-1 Adidas B e Vaiala 0-3) e 07/02/2011 (Moata\'a B 1-7 e 5-2 One Way Wind)',
     'RSSSF samoa2011 (linhas 269-529): as datas são as da página, rodada a rodada (ex.: "Round 1 [Sep 1] Vaiala 0-0 Faatoia United" e "Round 2 [Sep 1] Faatoia United 0-0 Lupe o le Soaga"). Não há 2ª fonte dos jogos | SUGESTÃO: manter as datas e anotar nos jogos "a RSSSF põe este clube em dois jogos no mesmo dia; data duvidosa"; fonte: ' + R + 'samoa2011.html ; mexer em: coleta/sam-2/importar.py (observação dos jogos)',
     R + 'samoa2011.html', 'baixa', 'coleta-oceania', 'aberto'],
    ['SAM2-006', 'sam-2', 'E identidade e coerência com a sam-1', '1984 a 2023', '49 clubes',
     'pacote: times B e C à parte; "Moamoa Roosters" (2018) e "One Way Win" (2010/11) = One Way Wind; "YVAM" = YWAM; Marist Saint Joseph novo',
     'Nenhum clube está na sam-1 e na sam-2 na mesma temporada (revisao/TGA2/coerencia_sam-2.txt): os times principais de Lupe ole Soaga (2017, 2020), Kiwi, Vaitele-Uta, Vaimoso etc. estão na 1ª quando o B está na 2ª. Os nomes e as cidades dos 25 clubes em comum são os da sam-1. One Way Wind = Moamoa Roosters: RSSSF samoa2016 (linha 184) "One Way Wind (Moamoa) were renamed Moamoa Roosters". Quem sobe aparece na sam-1 do ano seguinte (Vaiusu 2016; Togafuafua e Lepea 2017; Moata\'a 2018; Fa\'atoia e Sogi 2019; USP e Lion of Judah 2021; Lepea e Moaula 2022; Moata\'a, Alamagoto, Lotopa e Togafuafua 2023) | está certo',
     R + 'samoa2016.html', 'baixa', 'coleta-oceania', 'nao-e-erro'],
]
with open(f'{S}/achados_SAM2.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f); w.writerow(H); w.writerows(L)
print(len(L), 'achados')
