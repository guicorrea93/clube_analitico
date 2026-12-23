"""Revisão TGA1 (23/12/2026): grava os achados da 1ª revisão da tga-1 em SCRATCH/RC6/achados_TGA1.csv.
Uso (raiz): python -I revisao/TGA1/gera_csv.py <SCRATCH>"""
import csv, sys
SAIDA = sys.argv[1] + '/RC6/achados_TGA1.csv'
C = 'tga-1'
PLAT = 'https://www.fijifootball.com.fj/competition-list/'
L = [
    ('TGA1-001', 'B campeão / D-07', '1971/72', "Kolofo'ou, Veitongo, Ngele'ia",
     'edição sem campeão (como a D-31), sem jogos, com a observação do título dividido',
     "título dividido entre Kolofo'ou, Veitongo A e Ngele'ia (RSSSF tongachamp: \"(shared)\", e conta o título para os três: \"9 Ngele'ia [one title shared]\"; Wikipédia de: \"(geteilt)\"). A D-07 manda registrar o título dividido com co_campeao, como a coleta Oceania fez na sam-1 (1981) e na fij-copa (1997) | SUGESTÃO: decisão TGA1-D1 (rec.: campeao Kolofo'ou, co_campeao Veitongo e Ngele'ia, sem vice); fonte: https://www.rsssf.org/tablest/tongachamp.html ; mexer em: coleta/tga-1/edicoes.py (1971/72)",
     'https://www.rsssf.org/tablest/tongachamp.html ; https://de.wikipedia.org/wiki/Tonga_Major_League', 'media', 'coleta-oceania', 'aberto'),
    ('TGA1-002', 'C jogos (cobertura)', '2023', '',
     'só semifinais, 3º lugar e final (4 jogos); a fase regular só com a ordem da RSSSF',
     "a plataforma de resultados da TFA (Comet, no site da Fiji FA) tem a fase regular de 2023 (\"TFA Major League 2023 - Round Robin\"): 42 jogos marcados, 35 com placar (o Fasi mo e Afi aparece com W.O. nas primeiras rodadas); a ordem que sai deles (Navutoka 9 vitórias em 9) é a da RSSSF no topo. A final (Navutoka 1-3 Veitongo, 04/11) é igual | SUGESTÃO: importar os jogos com placar como \"jogos incompletos\" (D-78: conferir com a ordem da RSSSF; a tabela da RSSSF só tem os números do Navutoka); fonte: " + PLAT + "tfa-major-league-2023-round-robin-2697594947/ ; mexer em: coleta/tga-1/edicoes.py (2023) e um leitor da plataforma (modelo: coleta/fij-2/plataforma.py)",
     PLAT + 'tfa-major-league-2023-round-robin-2697594947/ ; ' + PLAT + 'tfa-major-league-2023-final-match-2700345769/', 'baixa', 'coleta-oceania', 'aberto'),
    ('TGA1-003', 'B classificação', '2022', 'Popua',
     "Popua em 8º (7 jogos, 0 pontos); a observação da ordem final diz \"o Popua, excluído, fica de fora\"",
     "RSSSF tonga2022: \"-.Popua 7 0 0 7 0-37 0\" e \"Popua were excluded after three successive forfeits\"; a \"Final Ranking\" tem só 7 clubes | SUGESTÃO: escolher uma das duas e alinhar o texto (o costume das outras ligas é o excluído em último, com a nota \"excluído\"); fonte: https://www.rsssf.org/tablest/tonga2022.html ; mexer em: coleta/tga-1/explicacoes.py (ORDEM_FINAL 2022)",
     'https://www.rsssf.org/tablest/tonga2022.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('TGA1-004', 'E escudos', 'todas', '',
     'nenhum dos 46 clubes tem escudo no banco nem no site (Pódio só com o círculo genérico)',
     'o ogol só tem o campeão ("Liga Tonga", 2873), e a coleta não baixou escudos | SUGESTÃO: buscar os escudos dos clubes da Major League (páginas de equipe do ogol, Wikipédia en dos clubes: Veitongo FC, Lotoha\'apai United, Nukuhetulu FC, Navutoka FC) e a bandeira de Tonga; mexer em: baixar_escudos.py',
     'https://clubeanalitico.pages.dev/?c=tga-1#historia/podio ; print SCRATCH/RC6/TGA1/podio.png', 'baixa', 'banco-painel', 'aberto'),
    ('TGA1-005', 'A campeões e vices', 'todas', '',
     '41 campeões (1971/72 e 1991 sem campeão) e 19 vices',
     "RSSSF tongachamp: 41 de 41; Wikipédia de: 40 de 41 (1989: Ngele'ia; a RSSSF e a Wikipédia fr dão Navutoka); Wikipédia fr (até 2022): igual salvo 1971/72 (só Veitongo). Fontes independentes: TFA (federação) para 2022 (Veitongo 9-1 Navutoka na final) e 2025 (Nukuhetulu campeão da Senior Men's Division); plataforma da TFA para 2023 (final Navutoka 1-3 Veitongo, 04/11/2023). Os vices de 1975-2009 só têm a RSSSF | SUGESTÃO: nada a mudar",
     'https://www.rsssf.org/tablest/tongachamp.html ; https://www.tongafootball.to/veitongo-football-club-retains-title-in-tfa-major-league-2022 ; https://www.tongafootball.to/clubs-honoured-at-tfa-challenge-cup-prize-giving-as-nukuhetulu-confirmed-for-ofc-champions-league-2026-qualifier', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('TGA1-006', 'C placar de uma fonte', '2022', 'Veitongo, Navutoka',
     'final Veitongo 9-1 Navutoka (Oceania Football Center), sem data',
     'a federação (TFA, notícia "Veitongo Football Club Retains Title in TFA Major League 2022", e a de 2023 "repeat Final against Navutoka") também dá 9-1, com o gol do Navutoka de Lui Muavesi. A página não abriu daqui (DNS); o texto veio do resumo da busca. A data da notícia é 28/01/2023 | SUGESTÃO: manter; citar a TFA na observação; a data do jogo segue desconhecida',
     'https://www.tongafootball.to/veitongo-football-club-retains-title-in-tfa-major-league-2022', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('TGA1-007', 'E identidade', 'todas', "Lotoha'apai United, Veitongo, Kolofo'ou",
     "Lotoha'apai United separado do Veitongo; Kolofo'ou No.1 = Kolofo'ou (No.2 = Kolofo'ou B)",
     "o Lotoha'apai e o Veitongo jogam a mesma liga em 2018, 2019, 2021, 2022 e 2023 (pacote e RSSSF): são dois clubes. A lista da RSSSF conta \"Kolofo'ou No.1\" (1969/70, 1970/71) e \"Kolofo'ou\" (1971/72, 1974, 1975) à parte, mas em 1970/71 o No.2 joga a mesma divisão: No.1 é o time principal. A lista diz \"20 Loto Ha'apai\" e \"15º título em 2008\", mas tem 16 anos com ele: o pacote segue os anos | SUGESTÃO: nada a mudar",
     'https://www.rsssf.org/tablest/tongachamp.html ; https://www.rsssf.org/tablest/tonga2011.html', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('TGA1-008', 'B rebaixados', 'todas', '',
     'nenhum rebaixado marcado',
     'nenhuma página de Tonga da RSSSF diz "relegated" na 1ª divisão (tonga09 fala do playoff do campeão da 2ª, Longoteme, sem resultado) | SUGESTÃO: nada a mudar',
     'https://www.rsssf.org/tablest/tonga09.html', 'baixa', 'coleta-oceania', 'nao-e-erro'),
]
with open(SAIDA, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao'])
    for r in L:
        w.writerow([r[0], C, *r[1:]])
print(SAIDA, len(L))
