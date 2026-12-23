"""Revisão KIR1 (23/12/2026): grava os achados da 1ª revisão da kir-1 em SCRATCH/RC6/achados_KIR1.csv.
Uso (raiz): python -I revisao/KIR1/gera_csv.py <SCRATCH>"""
import csv, sys
SAIDA = sys.argv[1] + '/RC6/achados_KIR1.csv'
C = 'kir-1'
R = 'https://www.rsssf.org/tablesk/'
L = [
    ('KIR1-001', 'B classificação / C W.O.', '2006, 2017, 2023, 2025', 'Abemama, Butaritari, Maiana, Kiritimati, Makin, Nikunau, Kawai ae Boou, Tarawaitea, SB II, Nooto',
     '5 jogos "awd" sem placar, sem vencedor e sem observação: 2006 Makin x Nikunau; 2017 3º lugar Abemama x Butaritari; 2023 Maiana x Kiritimati; 2025 Kawai ae Boou x Tarawaitea e Nooto x SB II. A classificação calculada conta o jogo como derrota dos dois: em 2017 o Butaritari fica em 3º e o Abemama em 4º; em 2023 o Maiana tem 3 derrotas em vez de 2',
     'a RSSSF dá o vencedor e às vezes o placar dado: kiri2017 "Abemama w/o Butaritari [Butaritari dns]" (o Abemama é o 3º); kiri06 "Makin w/o Nikunau" (a tabela do grupo conta a vitória do Makin); kiri2023 "Maiana awd Kiritimati [awarded 3-0, Kiritimati forfeited]" (tabela: Maiana 17-6); kiri2025 "Kawai ae Boou awd Tarawaitea [awarded 2-0, Tarawaieta dns]" e "Nooto awd SB II [awarded 0-2, Nooto dns]" (tabelas fecham com o 2-0). O leitor comum faz do "w/o" um "awd" sem lado (armadilha já anotada para Tonga 1990) | SUGESTÃO: W.O. com o vencedor (2006, 2017) e "awd" com o placar dado 3-0 / 2-0 / 0-2 e a nota (2023, 2025); 2017: Abemama 3º, Butaritari 4º; fonte: ' + R + 'kiri2017.html ; mexer em: coleta/kir-1/importar.py (CORRIGE por jogo, ou ler "[awarded X-Y]" e "w/o" no laço de jogos, linhas 112-130) e, para todas as ligas, coleta/comum-oceania/rsssf_oce.py (_ESPECIAL: "w/o" sem vencedor)',
     R + 'kiri2017.html ; ' + R + 'kiri06.html ; ' + R + 'kiri2023.html ; ' + R + 'kiri2025.html ; revisao/KIR1/soma_tabelas.txt', 'alta', 'coleta-oceania', 'aberto'),
    ('KIR1-002', 'C jogos que faltam', '2006', 'Tarawa Urban Council, Tabiteuea South, Betio Town Council, Teraina',
     '70 jogos; faltam os 2 maiores placares: grupo A Tarawa Urban Council 19-2 Tabiteuea South (31/08) e grupo B Betio Town Council 26-4 Teraina (31/08). As classificações do TUC, do BTC, do Tabiteuea South e do Teraina ficam com 1 jogo a menos',
     'kiri06: "Tarawa Urban Council 1 19-2 (!)   Tabiteuea South" e "Betio Town Council     26-4 (!)   Teraina"; as tabelas dos grupos contam os dois jogos (TUC 1 42-5; BTC 41-11; Tabiteuea South 7-42; Teraina 8-48). O "(!)" depois do placar faz o leitor comum perder a linha | SUGESTÃO: tirar o "(!)" antes da leitura (como o "bt"/"lt" já é trocado) e conferir de novo as tabelas de 2006; fonte: ' + R + 'kiri06.html ; mexer em: coleta/kir-1/importar.py (trocas do trecho, linhas 104-107) ou coleta/comum-oceania/rsssf_oce.py (_JOGO)',
     R + 'kiri06.html ; revisao/KIR1/soma_tabelas.txt', 'media', 'coleta-oceania', 'aberto'),
    ('KIR1-003', 'C jogo repetido', '2006', 'Makin, Nikunau',
     'Makin 9-1 Nikunau (02/09) na "Fase de grupos", sem grupo e sem observação, além do W.O. de 31/08; o Makin fica com 6 jogos de grupo (8 no total) e o Nikunau com 6',
     'kiri06 põe o jogo num bloco à parte, "\"Rematches\" [Sep 2]"; a tabela final do grupo C (Makin 5 4 0 1 22-7) não conta o 9-1 | SUGESTÃO: fase própria que comece por "Desempate" (fora da tabela, regra 2.2 do plano) ou só na observação, com o texto "jogo repetido depois do W.O."; fonte: ' + R + 'kiri06.html ; mexer em: coleta/kir-1/importar.py (FASES / TRECHOS 2006)',
     R + 'kiri06.html', 'media', 'coleta-oceania', 'aberto'),
    ('KIR1-004', 'B classificação incompleta', '2010, 2019', '',
     '2010: 16 clubes na classificação (só os do mata-mata); 2019: 8 (só os das quartas). Faltam os eliminados nos grupos: 6 em 2010 (Tamana, Kuria, Tabiteuea South, Abaiang, Banaba, Teraina) e 15 em 2019. As tabelas publicadas de 2010 têm 8 de 22 linhas',
     'kiri2010 tem as tabelas finais dos 4 grupos com os 22 times (V, E, D e pontos; algumas linhas sem os gols: o leitor comum não lê linha sem gols); kiri2019 lista os 23 participantes dos 4 grupos (sem placares) | SUGESTÃO: 2010: ler as linhas sem gols (como ler._SEM_GOLS da asa-1) e pôr os 6 eliminados abaixo, pela D-02; 2019: os 15 eliminados na lista embaixo, sem números (D-38/D-44), ou nota na edição; fonte: ' + R + 'kiri2010.html ; mexer em: coleta/kir-1/importar.py (tabelas e classificação)',
     R + 'kiri2010.html ; ' + R + 'kiri2019.html', 'media', 'coleta-oceania', 'aberto'),
    ('KIR1-005', 'F aviso de edição incompleta', '2010, 2019', '',
     'formato "grupos e mata-mata (jogos incompletos)"',
     'o painel só marca a edição como incompleta com formato que COMEÇA por "jogos incompletos" (gerar_dashboard_v2.py, coluna incompleta; plano de coleta, "Fonte fraca") | SUGESTÃO: "jogos incompletos: grupos e mata-mata"; mexer em: coleta/kir-1/importar.py (linha 202)',
     'docs/coleta/plano-de-coleta.md ; gerar_dashboard_v2.py linha 236', 'media', 'coleta-oceania', 'aberto'),
    ('KIR1-006', 'E identidade 2025 / decisão', '2025', 'Tarawa Urban Council, DJ Joren Trading, Marakei, Nonouti, Keangini Makin',
     'o "TUC" / "Teinainano Urban Council FC [Goodlife II]" de 2025 está junto com o Tarawa Urban Council das edições de seleções (1996-2023); "Marakei FC" e "Nonouti FC" de 2025 juntos com as seleções das ilhas; "Keangini Makin" separado do Makin; o campeão DJ Joren Trading é outro clube',
     'kiri2025: "NB: both finalists from Tarawa atoll; DJ Joren Trading = Tarawa Urban Council = TUC; SB Rainbow = Betio Town Council = BTC"; o DJ Joren é o "formerly Lyke It", clube de Tarawa; o Teinainano Urban Council FC é um time de patrocinador (Goodlife II) no mesmo grupo. A junção do TUC de 2025 foi decisão do agente (pedidos-oceania, kir-1, item 5, "Novas, do agente"), não do Guilherme | SUGESTÃO: decisão KIR1-D1 (rec.: em 2025 todos os times são clubes novos: "Teinainano Urban Council FC" à parte, "Marakei FC" e "Nonouti FC" à parte, como o Keangini Makin); fonte: ' + R + 'kiri2025.html ; mexer em: coleta/kir-1/importar.py (mapa de nomes de 2025)',
     R + 'kiri2025.html', 'media', 'coleta-oceania', 'aberto'),
    ('KIR1-007', 'B pontuação', '1984, 2010, 2019', '',
     'pontos_vitoria vazio em 2010 e 2019 (a classificação tem 3 por vitória: Makin 3-1-0 = 10)',
     'as tabelas de kiri2010 usam 3-1-0 (Marakei 4 1 0 = 13); as outras edições com jogos têm 3 no pacote | SUGESTÃO: pontos_vitoria 3 em 2010 e 2019 (1984 só a final: pode ficar vazio); mexer em: coleta/kir-1/importar.py (edicoes.csv)',
     R + 'kiri2010.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('KIR1-008', 'C data herdada', '2013', 'Betio Town Council, Arorae',
     '3º lugar Betio Town Council x Arorae em 03/10/2013, o dia das semifinais: os dois clubes com 2 jogos no mesmo dia',
     'kiri2013: "Semifinals [Oct 3]" e depois "Third Place Match" sem data; a final é "[Oct 5]" | SUGESTÃO: 3º lugar sem data, com "data desconhecida (entre 03 e 05/10)" na observação; mexer em: coleta/kir-1/importar.py (CORRIGE do jogo) ou o leitor comum (título de fase sem data herda a data do bloco anterior)',
     R + 'kiri2013.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('KIR1-009', 'C W.O. que não houve', '2006, 2013', 'Tarawa Urban Council 2, Butaritari, Betio Town Council, Arorae',
     'os dois 3º lugares "bt" gravados como "wo" sem placar',
     'kiri06 "Tarawa Urban Council 2  bt  Butaritari"; kiri2013 "Betio Town Council  bt  Arorae": vitória sem placar, não W.O. (CIV1-014, LCA1-007; o mesmo na tuv-1) | SUGESTÃO: o mesmo tratamento do TUV1-003; mexer em: coleta/kir-1/importar.py (linhas 104-106)',
     R + 'kiri06.html ; ' + R + 'kiri2013.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('KIR1-010', 'C notas perdidas', '2004, 2013, 2019, 2025', '',
     'sem observação: 2004 Tabiteuea South 1-1 North Tarawa; 2013 final Makin 4-0 Butaritari; 2019 Nonouti 2-2 Makin (quartas); 2025 Eita Boys 4-3 Bairiki e SB Rainbow 6-0 Kawai ae Boou. E tabelas_publicadas sem grupo em 2006, 2013, 2017, 2023 e 2025, e sem as linhas de nome com número (2004 "Arorae 1" e "Arorae 2"; 2006 "Tarawa Urban Council 1" e "2")',
     'a RSSSF diz: 2004 "[by default]"; 2013 "[result inferred from footage]"; 2019 "[Makin on pen]" (o jogo fica empatado sem quem passou); 2025 "[as reported on match sheet; included as 5-3 in reported standings]" e "...as 7-0..." | SUGESTÃO: levar as notas para a observação (2019: "Makin nos pênaltis") e gravar o grupo e as linhas com número nas tabelas publicadas (armadilha "nome com número" do COMECE-AQUI); mexer em: coleta/kir-1/importar.py',
     R + 'kiri04.html ; ' + R + 'kiri2013.html ; ' + R + 'kiri2019.html ; ' + R + 'kiri2025.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('KIR1-011', 'A campeão 2025', '2025', 'DJ Joren Trading',
     'campeão DJ Joren Trading, vice SB Rainbow, com a observação de que a RSSSF os conta como TUC e BTC',
     'a lista da RSSSF (kirichamp: "2025 Tarawa Urban Council 3-2 Betio Town Council") e a Wikipédia de (copia: TUC) dão o TUC. Não achei 2ª fonte independente (federação, imprensa). A escolha do DJ Joren é do escopo aprovado em 22/12 (pedidos-oceania, kir-1, item 5); sem prova nova, fica | SUGESTÃO: nada a mudar; ver KIR1-006 (o TUC de 2025)',
     R + 'kirichamp.html ; https://de.wikipedia.org/wiki/Kiribati_National_Championship', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('KIR1-012', 'A campeão 2014', '2014', 'Kiritimati',
     '2014 fora (campeão desconhecido)',
     'a Wikipédia en e de dão o Christmas (Kiritimati) campeão, sem fonte; a RSSSF kiri2014 mostra o Kiritimati no "Pool E (Line Group) ... NB: separate tournament" e o mata-mata "between group winners Pool A-D", sem resultados: o Christmas nem estava no mata-mata | SUGESTÃO: nada a mudar',
     R + 'kiri2014.html ; https://en.wikipedia.org/wiki/Kiribati_National_Championship', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('KIR1-013', 'A vices da Wikipédia', '1987-2009, 2023', '',
     'vices e placares de 1987-2009 só na observação; vice de 2023 Nonouti',
     'os vices da Wikipédia en não têm fonte (cita só a kiri2010) e não há 2ª fonte; onde dá para conferir ela erra: põe o TUC vice em 2023, mas kiri2023 tem "Final [Nov 25] BTC 3-2 Nonouti" e o TUC no 3º lugar | SUGESTÃO: nada a mudar',
     R + 'kiri2023.html ; https://en.wikipedia.org/wiki/Kiribati_National_Championship', 'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('KIR1-014', 'A edições / D artilheiros', '2026; 2004, 2006', '',
     'sem edição de 2026; sem artilheiros',
     'a KIFF Pro League 2026 ainda não tem campeão (só deve entrar entre fevereiro e maio de 2027): o pacote não a tem, certo. Artilheiros: kiri04 (Atiino Baraniko, BTC, 15) e kiri06 (Bebe Tureiaa, BTC, sem número) só na RSSSF: pela D-75 não entram | SUGESTÃO: nada a mudar',
     R + 'kiri04.html ; ' + R + 'kiri06.html', 'baixa', 'coleta-oceania', 'nao-e-erro'),
]
with open(SAIDA, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao'])
    for r in L:
        w.writerow([r[0], C, *r[1:]])
print(SAIDA, len(L))
