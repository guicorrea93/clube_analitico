"""RC6/T9: grava as 3 entregas (reconf_T9.csv, abertos_T9.csv, novos_T9.csv) na pasta SAIDA. Só leitura do resto.
Uso: python -I -X utf8 revisao/RC6/T9/saidas_T9.py SAIDA"""
import csv, os, sys
S = sys.argv[1]
R = [
    ("RC5-214", "corrigido", "82cbcee8: rotA usa o rótulo da EDS do ano olhado. Nas 161: 0 de 14.016 dicas com ano que não é rótulo de edição daquele ano; das 532 linhas de revisao/RC6/T8/dica_ano.txt, 529 mostram agora o rótulo certo e 3 (lby-1 2000) já não têm dica (rebaixados marcados pela recarga). Site (dump-dom): hai-1 2020/21 e 2025/26 Ouverture Violette 'em 2024 só tem jogos não disputados'; 3 clubes 'não jogou nenhuma série do banco em 2024'; hai-1 1988/89 'em 1990'; arg-2 1986/87 'em 1985'. Sobra o caso de ano com 2 rótulos (T9-N03). Prova: revisao/RC6/T9/dica_ano.txt"),
    ("RC5-215", "corrigido", "Site (dump-dom, 26/12): nenhum 'nullº' nas 22 telas. nca-1 Xilotepelt: Estreia '1988 Nicaraguense fora da classificação final (posição desconhecida)' e quadradinho 'Xilotepelt: fora da classificação final (posição desconhecida)'; sur-1 Xerxes e Producers idem (ex.: 'Santos de Nickerie: fora da classificação final (posição desconhecida)'). Melhor/Pior campanha e 'colocado' pulam a posição vazia (index.html posDe)"),
    ("RC5-216", "corrigido", "Site sdn-1: seletor '1974 (1) · Campeonato Sudanês (Shield)' e '1974 (2) · Campeonato Sudanês (Shield)'; regra do index (anoT + EDP.comp quando ano·nome se repete) dá 0 rótulos repetidos nas 161 (dica_ano.txt sem SELETOR-REPETIDO)"),
    ("RC5-217", "corrigido", "Carga 82cbcee8 grava num(posicao) (vazia só se o pacote vem vazio). Banco e site sur-1 1971: 1º Robinhood, 2º Transvaal, 3º Voorwaarts, 4º Coronie Boys, 5º Tuna, 6º M.V.V., 7º P.V.V., 8º Jai Hind, 9º Leo Victor, sem lista de 'fora'; pacote x banco x painel (posição) sem diferença nas 71 recargas/novas (revisao/RC6/T9/resumo_carga_*.csv)"),
    ("BOT1-013", "corrigido", "Banco: pais BOT nome 'Botsuana'; seletor e cabeçalho do site 'Botsuana' (catálogo do index.html 82cbcee8)"),
    ("GUI1-018", "corrigido", "painel/bandeiras/gn.png = flagcdn w320/gn.png (sha256 igual; Guiné vermelho-amarelo-verde); seletor e cabeçalho da gui-1 com bandeiras/gn.png; no ar igual ao git (revisao/RC6/T9/bandeiras.txt, site_hash.txt)"),
    ("LBY1-021", "corrigido", "ly.png = flagcdn w320/ly; lby-1 com bandeiras/ly.png no seletor e no cabeçalho"),
    ("CGO1-028", "corrigido", "cg.png = flagcdn w320/cg (Congo, não a cd da RD Congo); cgo-1 com bandeiras/cg.png"),
    ("ZAM1-027", "corrigido", "zm.png = flagcdn w320/zm; zam-1 no site com bandeiras/zm.png"),
    ("BOT1-014", "corrigido", "bw.png = flagcdn w320/bw; bot-1 com bandeiras/bw.png"),
    ("MTN1-020", "corrigido", "mr.png = flagcdn w320/mr; mtn-1 com bandeiras/mr.png"),
    ("SEN1-020", "corrigido", "sn.png = flagcdn w320/sn; sen-1 com bandeiras/sn.png"),
    ("CUB1-021", "corrigido", "cu.png = flagcdn w320/cu; cub-1 com 16 escudos (as 16 províncias, 16 de 55 clubes); só 'La Habana' tem escudo, o 'La Habana FC' de 1916 não"),
    ("ATG1-018", "corrigido", "ag.png = flagcdn w320/ag; atg-1 com 29 escudos (29 de 46 clubes)"),
    ("LCA1-016", "corrigido", "lc.png = flagcdn w320/lc; lca-1 com 19 escudos (19 de 52), entre eles o Platinum FC (desenho não comparado com o logo da Wikipédia en)"),
    ("VIN1-015", "corrigido", "vc.png = flagcdn w320/vc; vin-1 com 19 escudos (19 de 35); North Leeward Predators com o escudo do Predators"),
    ("GUY1-015", "corrigido", "gy.png = flagcdn w320/gy; guy-1 com bandeiras/gy.png; 18 escudos de 44 (os 18 do ogol pedidos)"),
    ("SKN1-013", "aberto", "bandeira kn.png certa (flagcdn w320/kn) no ar; escudos: 0 de 34 clubes"),
    ("GRN1-023", "aberto", "bandeira gd.png certa (flagcdn w320/gd) no ar; escudos: 0 de 35 clubes (o recado pedia 25 do ogol)"),
    ("BER1-023", "aberto", "bandeira bm.png certa (flagcdn w320/bm) no ar; escudos: 0 de 32 clubes (o recado pedia 20 do ogol)"),
    ("TGA1-004", "aberto", "bandeira to.png certa no ar (tga-1, tga-2, tga-copa); escudos: 0 de 46 clubes"),
    ("NCA1-008", "corrigido", "nca-1 recarregada pelo e0e2d069: site = git 82cbcee8 = pacote (0 diferenças em edições, campeão, vice, tabela, jogos, gols, artilheiros); 95 edições, 2026 Apertura com 98 jogos e campeão Real Estelí"),
    ("NCA1-010", "corrigido", "site nca-1 1997/98: GP, GC e SG com '—' nos 10 clubes (EDS.sgol)"),
    ("RC5-092", "corrigido", "520 linhas do banco com V/E/D e gols nulos nas 161 do site: todas no EDS.sgol ('—') ou linha parcial; ex.: nca-1 1997/98 no ar com '—'"),
    ("NZLC-019", "corrigido", "nzl-copa recarregada pelo fcad2ea4: banco e site = pacote (0 diferenças; 98 edições, 8.294 jogos com placar)"),
    ("GUY1-014", "corrigido", "guy-1 recarregada pelo e0e2d069: site = pacote (0 diferenças), nenhum grupo 'Final Table'"),
    ("ASA1-006", "corrigido", "site asa-1 2012 com a observação completa (saída do Vaitogi United e do Kiwi Soccers), igual ao pacote; já assim em a52259da"),
    ("MTN1-021", "corrigido", "site mtn-1 2024/25: Pódio 1º FC Nouadhibou, 2º Chemal FC; nota explica o Al-Hilal de Omdurman 1º como convidado ('champion d'honneur'); tabela na ordem da fonte"),
    ("RC5-104", "corrigido", "site sdn-1 História: 'Aviso: a contagem de títulos usada no Sudão ... difere da lista da RSSSF' (TX.aviso)"),
    ("RC5-105", "corrigido", "site sdn-1 História > Pódio por clube: selos '1974 1' e '1974 2' (inicial() tira os parênteses, regra de b8565d9f, vale para ita-1 e tur-1)"),
]
N = [
    ["T9-N01", "gui-1", "B classificação (pontos)", "2008/09", "Fello Star; Horoya AC; Ashanti GB e outros 11",
     "Site (82cbcee8): Classificação de 2008/09 com J, V, E, D e Pts somados dos 137 jogos do pacote (de 182): Fello Star 1º 48 pts (24 J), Horoya AC 2º 37, Ashanti GB 14, UC Kankan 17; as posições são as do pacote, os pontos não. Os 14 clubes têm pontos diferentes dos da fonte",
     "Pacote 541ed9fe4 (classificacao_final.csv): só posição e pontos (Fello Star 56, Horoya AC 52, Atlético Coléah 43, ASFAG 40 ... Milo FC de Kankan 24); edicoes.csv com formato 'pontos corridos' e observação vazia, sem 'jogos incompletos' (as outras edições incompletas, 1998 a 2008, têm). Como a edição não é 'incompleta', o gerador soma os jogos e larga os pontos da tabela | SUGESTÃO: marcar 2008/09 como 'jogos incompletos' (formato/observação), como 2008; aí a tabela sai a da fonte com os pontos oficiais (linha parcial); fonte: data/coleta/gui-1/pacote/ (541ed9fe4) e revisao/RC6/T9/resumo_carga_af.csv; mexer em: coleta/gui-1 (edicoes.csv)",
     "https://clubeanalitico.pages.dev/?c=gui-1#campeonato/classificacao/2008%2F09", "media", "coleta-africa", "aberto"],
    ["T9-N02", "msr-1", "F Estatísticas e curiosidades", "2002", "Royal Montserrat Police Force; Ideal SC",
     "Site (82cbcee8): História > Estatísticas e curiosidades, cartão 'Maior goleada fora de casa: 1 × 1 Royal Montserrat Police Force × Ideal SC · 2002' (um empate; a msr-1 tem 3 jogos e nenhuma vitória do visitante)",
     "painel/dados/msr-1.js CUR.jogos.fora = {gm 1, gv 1}; é a única das 161 com 'fora' sem vitória do visitante | SUGESTÃO: só escolher jogo com gv > gm para 'Maior goleada fora de casa' e tirar o cartão quando não houver; mexer em: gerar_dashboard_v2.py curiosidades() (fora)",
     "https://clubeanalitico.pages.dev/?c=msr-1#historia", "baixa", "banco-painel", "aberto"],
    ["T9-N03", "swe-1; tur-1; blz-1; col-2; tca-1; arg-1 e mais 27", "F Participantes: ano da dica em ano com duas edições (resto do RC5-214)", "swe-1 1923; col-2 1994; blz-1 2004 e 2005; e outras", "Djurgårdens IF; IF Heimer; Atlético Guadalajara de Buga e outros",
     "Site (82cbcee8): quando o ano olhado tem duas edições com rótulos diferentes, a dica usa o rótulo da 1ª EDS daquele ano: swe-1 1923 'No ano seguinte' — 'não jogou nenhuma série do banco em 1924/25' (o ano tem '1924/25' Allsvenskan e '1924' Svenska Mästerskapet; a edição seguinte é a de 1924); col-2 1994 'em 1995' (1995 e 1995/96); col-2 2021 '2021-I' para o ano todo. 157 dicas em 33 competições (revisao/RC6/T9/dica_ano.txt, rodapé)",
     "index.html rotAno: primeiro rótulo de cada ano | SUGESTÃO: quando o ano tem 2+ rótulos, mostrar o ano simples ('1924') ou o rótulo da edição que vem logo depois (foi) / logo antes (veio); mexer em: painel/index.html participantes(), rotAno/rotA",
     "revisao/RC6/T9/dica_ano.txt", "baixa", "banco-painel", "aberto"],
]
cab = None; ach = {}
with open("docs/revisao/achados.csv", encoding="utf-8") as f:
    rd = csv.reader(f); cab = next(rd)
    for l in rd: ach[l[0]] = l
os.makedirs(S, exist_ok=True)
with open(os.path.join(S, "reconf_T9.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"]); w.writerows(R)
with open(os.path.join(S, "abertos_T9.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(cab)
    for i, _, _ in R: w.writerow(ach[i])
with open(os.path.join(S, "novos_T9.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(cab); w.writerows(N)
from collections import Counter
print(len(R), Counter(x[1] for x in R), len(N), [i for i, _, _ in R if i not in ach])
