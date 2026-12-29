"""Grava SCRATCH/RC6/novos_BR11.csv (achados novos da reconferência BR11, 29/12/2026)."""
import csv
import os

S = os.environ["S"]
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
       "quem_corrige", "situacao"]
L = [
    ("BR11-N01", "bra-rn-1", "B punição verdadeira que sumiu (regressão do RC5-270, 6121ddd97)", "1950", "ABC",
     "pacote: 1950 ABC 1º com 19 pts (13 j, 8 V, 3 E), ajuste 0, igual ao Santa Cruz (19); em dfd9b513: 20 pts, ajuste +1; "
     "o jogo 1950-0035 ABC 2-2 União de Parnamirim (30/11/1950) segue 2-2, sem W.O.",
     "A página rn1950 diz: 'o ABC entrou com recurso requerendo os pontos da partida contra o União (30/11)... O União de "
     "Parnamirim não aceitou jogar novamente e o ABC ganhou os pontos do jogo, ficando à frente do Santa Cruz e ficou com o "
     "título'; a Classificação dá ABC 20 e Santa Cruz 19. O +1 era verdadeiro e decide o título; a regra nova só aceita "
     "'perdeu N pontos'/'bônus' escritos e não lê 'ganhou os pontos do jogo' | SUGESTÃO: 1950-0035 como W.O. do ABC "
     "(vitória sem gols, D-15, placar de campo 2-2 na nota) ou AJUSTE_MANUAL +1 do ABC com a nota da página; ABC 20, "
     "Santa Cruz 19; fonte: https://rsssfbrasil.com/tablesr/rn1950.htm (cache data/coleta/bra-rn-1/rsssfbrasil/rn1950.htm); "
     "mexer em: coleta/bra-rn-1 (resultado fora de campo de 1950) ou coleta/comum/punicoes.py",
     "https://rsssfbrasil.com/tablesr/rn1950.htm", "media", "coleta-brasil", "aberto"),
    ("BR11-N02", "bra-ba-1", "B punição provável que sumiu (RC5-270, 6121ddd97)", "1951", "Guarany-BA",
     "pacote: 1951 Guarany-BA 6º com 12 pts (18 j, 4 V, 4 E), ajuste 0; em dfd9b513: 10 pts, ajuste -2",
     "Na página ba1951 o Guarany tem 2 pontos a menos em DUAS tabelas: a 'Classificação Parcial' depois de 12 jogos "
     "(12 2 3 7, 5 pts; os jogos dão 7) e a 'Classificação Final' (18 4 4 10, 10 pts; os jogos dão 12); depois de 6 jogos "
     "fecha (0 1 5, 1 pt). Não é a conta da geral (como SP 2008): o -2 aparece entre a 7ª e a 12ª rodada e se mantém; a "
     "página não escreve o motivo | SUGESTÃO: conferir numa 2ª fonte (jornal, Futebol Nacional não tem 1951); se "
     "confirmado, AJUSTE_MANUAL -2 com nota; até lá, nota na edição; fonte: https://rsssfbrasil.com/tablesae/ba1951.htm "
     "(cache data/coleta/bra-ba-1/rsssfbrasil/ba1951.htm); mexer em: coleta/bra-ba-1 (AJUSTE_MANUAL) ou "
     "coleta/comum/punicoes.py (a diferença que já aparece em tabela parcial da mesma fase)",
     "https://rsssfbrasil.com/tablesae/ba1951.htm", "baixa", "coleta-brasil", "aberto"),
    ("BR11-N03", "bra-rs-1", "B punição pelo texto de outro clube (sobrou depois do RC5-270)", "1989",
     "Passo Fundo; Inter de Santa Maria",
     "pacote: 1989 Passo Fundo ajuste -1 (23 pts; log 'classificação geral da página: Passo Fundo -1 (3 pontos com 1 V e "
     "2 E)'); Inter de Santa Maria ajuste 0 (20 pts, rebaixado); igual a dfd9b513",
     "O texto que libera o -1 é o '*Inter(sm) are punished with 5 pts reduced' (página inteira); a linha lida é a do "
     "'Quadrangular First Stage' (P J V ... com colunas de pênaltis: o Passo Fundo tem 1 V e 2 D, não 2 E), e a página dá "
     "ao Passo Fundo 1 ponto de bonificação ('Passo Fundo Have 1pt'). A punição escrita (Inter-SM -5) não está no pacote | "
     "SUGESTÃO: Passo Fundo sem o -1 (e o +1 de bonificação, se a tabela fechar); Inter de Santa Maria -5 com a nota da "
     "página; o texto de desconto só vale para o clube que ele cita; fonte: https://rsssfbrasil.com/tablesr/rs1989.htm "
     "(cache data/coleta/bra-rs-1/rsssfbrasil/rs1989.htm); mexer em: coleta/comum/punicoes.py (das_tabelas: DESCONTO/BONUS "
     "procurados na página inteira) ou AJUSTE_MANUAL do RS 1989",
     "https://rsssfbrasil.com/tablesr/rs1989.htm", "media", "coleta-brasil", "aberto"),
    ("BR11-N04", "bra-mt-1", "C datas (clube com 2 jogos no dia, novo no lote 1)", "1997", "Mixto",
     "pacote: 1997-0020 Mixto 2-2 Barra do Garças foi de 1997-05-04 para 1997-05-06 (lote 1, BRRN1-008, 'Moved Match "
     "[May 6]'); no mesmo dia 1997-0021 Sorriso EC 3-1 Mixto (rodada 6): Mixto com 2 jogos em 06/05 (antes era o Barra "
     "do Garças com 2 jogos em 04/05)",
     "A página mt1997 dá 'Moved Match [May 6] Mixto 2-2 Barra-Garcas' e 'Round 6 [May 6] Sorriso 3-1 Mixto': uma das duas "
     "datas está errada na página | SUGESTÃO: conferir no Futebol Nacional ou ogol a data do jogo adiado (ou da rodada 6) "
     "e, sem 2ª fonte, nota no jogo; fonte: https://rsssfbrasil.com/tablesfq/mt1997.htm (cache "
     "data/coleta/bra-mt-1/rsssfbrasil/mt1997.htm); mexer em: data/coleta/bra-mt-1/datas_corrigidas.csv",
     "https://rsssfbrasil.com/tablesfq/mt1997.htm", "baixa", "coleta-brasil", "aberto"),
    ("BR11-N05", "bra-pr-1", "C W.O. com placar (D-59)", "2022", "FC Cascavel; Rio Branco-PR",
     "pacote: 2022-0002 FC Cascavel 3-0 Rio Branco-PR (22/01/2022), resultado_especial vazio, observação nova 'WO' "
     "(lote 3, leitor comum: a nota vai para a observação sem mexer no placar)",
     "A página pr2022 escreve 'FC Cascavel 3-0 Rio Branco (WO)'; pela D-59 (A) o W.O. dos estaduais fica sem gols, vitória "
     "'awd' (D-15) | SUGESTÃO: 2022-0002 sem gols, 'awd' do FC Cascavel, nota 'W.O. (3-0 na página)'; o leitor comum "
     "reconhecer '(WO)' no fim da linha; fonte: https://rsssfbrasil.com/tablesfq/pr2022.htm (cache "
     "data/coleta/bra-pr-1/rsssfbrasil/pr2022.htm); mexer em: coleta/comum/rsssf.py (nota de resultado no fim do jogo)",
     "https://rsssfbrasil.com/tablesfq/pr2022.htm", "baixa", "coleta-brasil", "aberto"),
    ("BR11-N06", "bra-sp-2; bra-serie-c", "A ano_fim (regra do af0111b3c só nos estaduais)",
     "A2 1948-1956, 1958, 1959, 1962-1964, 1967, 1978, 1986; Série C 1987 Branco", "",
     "pacote: A2 com ano_fim = ano_inicio em 17 edições cujo último jogo é do ano seguinte (ex.: 1948 jogos "
     "1948-12-19..1949-02-13, ano_fim 1948; 1986 até 1987-02-14); Série C 1987 Branco ano_fim 1987, jogos até 1988-01-31",
     "Nos 27 estaduais o af0111b3c (BRMA1-012) pôs o ano_fim no ano do último jogo (conferi as 18 ligas do grupo: todos "
     "os estaduais fecham); a A2 e a Série C ficaram fora, e o painel mostra a edição como de um ano só | SUGESTÃO: a mesma "
     "regra (ano_fim = ano do último jogo) na A2 e na Série C; fonte: os próprios partidas.csv; mexer em: "
     "coleta/bra-sp-2/pacote.py e coleta/bra-serie-c/pacote.py (edicoes)",
     "data/coleta/bra-sp-2/pacote/partidas.csv", "baixa", "coleta-brasil", "aberto"),
]
with open(S + r"\RC6\novos_BR11.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(CAB)
    w.writerows(L)
print(len(L))
