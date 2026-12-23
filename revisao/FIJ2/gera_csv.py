"""Revisão FIJ2 (23/12/2026): grava SCRATCH/RC6/achados_FIJ2.csv (1ª revisão da fij-2). Uso (raiz): python -I revisao/FIJ2/gera_csv.py"""
import csv
import os

SCRATCH = os.path.expandvars(r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub"
                             r"\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6")
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
       "quem_corrige", "situacao"]
C = "fij-2"
ROWS = [
    ["FIJ2-001", C, "A coerência com a fij-1", "1985-2026", "",
     "Pacote: nenhum clube na fij-2 e na fij-1 na mesma temporada; os 9 clubes que estão nas duas têm nome, cidade e região iguais.",
     "revisao/FIJ2/coerencia_divisoes.txt: os campeões de 2014 a 2025 estão todos na fij-1 do ano seguinte, e os de 2003 a 2009 e "
     "2013 não estão (perderam a repescagem ou não houve acesso, como diz a observação). Os 12 que caíram da fij-1 em 1998, 2013-2015, "
     "2018-2020 e 2022-2025 estão na fij-2 do ano seguinte. | SUGESTÃO: nada a mudar.",
     "pacotes fij-2 e fij-1", "baixa", "coleta-oceania", "nao-e-erro"],
    ["FIJ2-002", C, "A campeões e vices", "2014-2026", "",
     "Campeão/vice de 2014 a 2026 (2018 Nasinu sem vice; 2021 Tailevu Naitasiri sem final).",
     "Wikipédia en, 'Fiji Senior League' > Previous winners (vencedores das zonas): os 12 anos com final ou playoff batem com campeão e "
     "vice (2019: Navua campeão, o Lami é o 2º do quadrangular). 2018: o playoff existiu (FIJ2-003) e o Nasinu subiu. 2021: a lista "
     "não tem o ano; a nota da RSSSF (fiji2021, 'Nasinu were promoted as the top level was extended to 10 clubs') e o 'Promoted' "
     "sustentam o campeão sem final. | SUGESTÃO: nada a mudar.",
     "https://en.wikipedia.org/wiki/Fiji_Senior_League ; https://www.rsssf.org/tablesf/fiji2021.html", "baixa", "coleta-oceania", "nao-e-erro"],
    ["FIJ2-003", C, "A 2018 (playoff)", "2018", "Nasinu, Lami, Savusavu",
     "Observação: 'a final (se houve) não é conhecida'; só o campeão (Nasinu).",
     "Fiji Village de 13/08/2018: o playoff foi um triangular em ida e volta entre Nasinu, Lami e Savusavu; Nasinu 1-0 Savusavu (Ganilau "
     "Park) e Nasinu 1-0 Lami. Fiji Village de 21/08/2018: 'a draw or a win sends Nasinu into the Premier competition'; a FBC dá "
     "o 1-1 com o Lami em Nausori, que deu o acesso. | SUGESTÃO: na observação de 2018, o triangular e os 3 jogos conhecidos (sem "
     "criar vice: a ordem do Lami e do Savusavu não é conhecida); fonte: as duas matérias; mexer em: coleta/fij-2/importar.py "
     "(EDICOES, texto de 2018).",
     "https://www.fijivillage.com/news/Nasinu-closer-to-getting-back-into-Premier-soccer-competition-5rks92/ ; "
     "https://fijivillage.com/sport/Lami-soccer-playing-for-spot-in-Premier-competition-when-they-face-Nasinu-s29kr5", "baixa",
     "coleta-oceania", "aberto"],
    ["FIJ2-004", C, "B acesso", "2021", "Nasinu",
     "Classificação de 2021 só com o campeão (Tailevu Naitasiri). O Nasinu, que também subiu, não está na classificação, e a aba "
     "Participantes só vai mostrar o Tailevu Naitasiri em 'Subiram para a 1ª divisão'.",
     "RSSSF fiji2021: 'Nasinu were promoted as the top level was extended to 10 clubs for 2022'; o Nasinu está na fij-1 de 2022. | "
     "SUGESTÃO: deixar como está (D-31: edição sem final tem só o campeão) e só citar o Nasinu na observação, como já faz. Pôr a "
     "linha com a situação 'acesso' ligaria o 'tem_acesso' de gerar_dashboard_v2.py para a fij-2 inteira e esconderia os vices que "
     "subiram (ver TAH2-001). Mexer em: nada agora.",
     "https://www.rsssf.org/tablesf/fiji2021.html", "baixa", "coleta-oceania", "aberto"],
    ["FIJ2-005", C, "C W.O. tirados da tabela", "2019, 2020, 2025", "",
     "5 jogos 'awd' com o placar da tabela e o de campo na observação: 2019 Bua 3-2 Seaqaqa (vale 0-3) e Tailevu Naitasiri 0-1 "
     "Tailevu North (vale 3-0); 2020 Rakiraki 2-3 Tavua (vale 3-0); 2025 Nadogo 2-3 Dreketi (vale 0-0) e Seaqaqa 1-1 Taveuni (vale 3-0).",
     "A tabela que a própria plataforma da federação publica no mesmo HTML dos jogos (cache data/coleta/fij-2/plataforma/) conta os 4 "
     "da plataforma como o pacote, linha a linha (revisao/FIJ2/tabelas_plataforma.txt: 2019 Vanua Levu, 2020 Viti Levu e 2025 Vanua Levu "
     "fecham com os 'awd', e não fecham com o placar de campo). Três têm o motivo na plataforma ('Forfeit' 2x; 'Dreketi FC had filled in "
     "a ineligible player... Nadogo fielded an unregistered player'). O Seaqaqa x Taveuni não tem motivo, mas a tabela oficial dá 3-0. O "
     "de 2019 em Viti Levu: a matriz da Wikipédia dá 0-1, a tabela da mesma página e a da RSSSF contam 3-0 para o Tailevu Naitasiri "
     "(V+1, D-1, GP+3, GC-1). | SUGESTÃO: manter os 5 (ver FIJ2-006 para o texto).",
     "https://www.fijifootball.com.fj/competition-list/men-senior-league-2025-vanua-levu-zone-2714914657/ ; "
     "https://en.wikipedia.org/wiki/2019_Fiji_Senior_League", "baixa", "coleta-oceania", "nao-e-erro"],
    ["FIJ2-006", C, "C texto do W.O.", "2019, 2025", "Tailevu Naitasiri x Tailevu North; Seaqaqa x Taveuni",
     "Observação 'decidido fora de campo; placar em campo ...' nos dois jogos em que nenhuma fonte diz que houve decisão fora de campo.",
     "Só a tabela conta 3-0; a plataforma (2025) e a matriz da Wikipédia (2019) dão o placar de campo sem nota. Em 2019 pode ser também "
     "erro de digitação da matriz. | SUGESTÃO: 'placar da tabela oficial (3-0), motivo não publicado; placar no jogo: ...'; mexer em: "
     "coleta/fij-2/importar.py (a lista dos 5 'awd' deduzidos da tabela).",
     "https://en.wikipedia.org/wiki/2019_Fiji_Senior_League ; plataforma 2025-vanua-levu Match 30", "baixa", "coleta-oceania", "aberto"],
    ["FIJ2-007", C, "B tabela x jogos", "2026", "Rakiraki, Tailevu North, Savusavu, Nadogo, Bua",
     "Ficam os placares dos jogos; 5 linhas das zonas não fecham com a tabela publicada.",
     "A tabela da plataforma, a da RSSSF e a da Wikipédia en 2026 são iguais entre si, e a matriz da Wikipédia é igual aos jogos da "
     "plataforma (comparar_wiki.txt: 98 de 98 jogos de 2026 iguais). Não há uma 3ª fonte para os jogos. A escolha da coleta (jogos + "
     "lista de artilheiros da plataforma) é defensável, e a divergência está na conferencia.csv. | SUGESTÃO: nada a mudar.",
     "https://en.wikipedia.org/wiki/2026_Fiji_Senior_League", "baixa", "coleta-oceania", "nao-e-erro"],
    ["FIJ2-008", C, "E identidade de 2003", "2003", "Tailevu Naitasiri; Tailevu North",
     "'Naitasiri' = Tailevu Naitasiri e 'Tailevu' = Tailevu North.",
     "A mesma página (fiji03) tem, na Southern Forest McIlwain Cup de 2003, o 'Naitasiri' (Poule 1) e o 'Tailevu' (Poule 2) como dois "
     "times diferentes; no IDC do mesmo ano, o 2º nível tem 'Tailevu/Naitasiri'; e o jogo de 12/11 da Senior Division é 'Lami - "
     "Tailevu Naitasiri'. Não existe outro clube 'Naitasiri' na fij-1 nem na fij-2. | SUGESTÃO: nada a mudar.",
     "https://www.rsssf.org/tablesf/fiji03.html (Southern Forest McIlwain Cup e Senior Division)", "baixa", "coleta-oceania", "nao-e-erro"],
    ["FIJ2-009", C, "C placares x 2ª fonte", "2019, 2020, 2024, 2026", "",
     "Jogos das zonas (plataforma) e quadrangular de 2019 (RSSSF).",
     "Matrizes da Wikipédia en (2020, 2024 e 2026): 96 de 98 jogos iguais. Os 2 que não batem: 2020 Rakiraki x Tavua (a Wikipédia dá "
     "2-2, que é o placar do intervalo na plataforma) e 2020 Savusavu 0-1 Seaqaqa (1-1 na Wikipédia; a tabela da plataforma fecha com "
     "0-1). Quadrangular de 2019: 10 de 12 iguais; os dois Navua x Lami estão com o mando trocado na Wikipédia (Navua 8-0 Lami e Lami "
     "0-1 Navua, contra Navua 1-0 Lami e Lami 0-8 Navua na RSSSF), sem 3ª fonte. Finais de 2020, 2024, 2025 e 2026: iguais à Wikipédia. "
     "| SUGESTÃO: nada a mudar.",
     "https://en.wikipedia.org/wiki/2020_Fiji_Senior_League ; https://en.wikipedia.org/wiki/2024_Fiji_Senior_League", "baixa",
     "coleta-oceania", "nao-e-erro"],
    ["FIJ2-010", C, "C data com '?'", "2023", "Taveuni",
     "Nadogo 1-0 Taveuni em 24/06/2023 ('data aproximada'). O Taveuni joga 2 vezes no mesmo dia (também Dreketi 0-0 Taveuni).",
     "RSSSF fiji2023: 'Round 5 [Jun 24?]', com o '?'. A rodada 4 também é de 24/06, sem '?'. | SUGESTÃO: deixar a data vazia, com "
     "'RSSSF: [Jun 24?]' na observação, como nos jogos de 1999 ('Sep ?'); fonte: fiji2023; mexer em: o leitor de datas com '?' "
     "(rsssf_oce._linha_de_data, FIJ1-002/RC5-048).",
     "https://www.rsssf.org/tablesf/fiji2023.html", "baixa", "coleta-oceania", "aberto"],
    ["FIJ2-011", C, "D artilheiros", "2020, 2024, 2026", "",
     "Sem artilheiros (a coleta deixou para depois).",
     "A lista de artilheiros das zonas da plataforma e a Wikipédia en fecham em 2026: Henry Rabuka (Dreketi), Lisala Bonatoba (Seaqaqa), "
     "Ratu Dau (Tavua) e Sahil Naresh (Lami), 6 gols cada ('Play-off goals don't count'). A Wikipédia também tem 2020 (Mohammed Zaid, "
     "Bua, 11, 'updated match 4 October 2020', não é a lista final) e 2024 (Malakai Tiwa, Tavua, 8). | SUGESTÃO: artilheiros de 2026 "
     "(e de 2024, se a plataforma bater), com as duas fontes (D-75); mexer em: coleta/fij-2/importar.py e plataforma.py.",
     "https://en.wikipedia.org/wiki/2026_Fiji_Senior_League", "baixa", "coleta-oceania", "aberto"],
]
with open(os.path.join(SCRATCH, "achados_FIJ2.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(CAB)
    w.writerows(ROWS)
print(len(ROWS), "linhas")
