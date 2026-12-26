"""Grava SCRATCH/RC6/reconf_AF5.csv e novos_AF5.csv (reconferência de 25/12, civ-1 e lby-1)."""
import csv, os
S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
F = " banco/site: falta recarga"
R = [
("CIV1-001", "corrigido", "2000: vice Africa Sports (2º, obs. do desempate 2-2, 3-0 pên., 28/11), Sabé 3º; edicoes.vice = Africa Sports; fases: Primeira fase, Fase final, Desempate do 2º lugar (ordem 3). Alto: no ar: sim (o site ainda mostra vice Sabé Sports e 3º Africa)." + F),
("CIV1-002", "corrigido", "2001: Toumodi FC 11º e Réveil Daloa 12º sem a marca, obs. \"rebaixado em campo; ficou com o aumento da liga para 16 clubes em 2002\". Alto: no ar: sim (site: rebaixados de 2001 = Daloa e Toumodi)." + F),
("CIV1-003", "corrigido", "1997: clube JS Bassam (12º, rebaixado, jogos da 1ª fase); USC Bassam sem a 1997. D-76 aplicada: sim." + F),
("CIV1-004", "corrigido", "1999: 7º-20º com os pontos da página (Séwé 27, Daoukro 26, Alliance 20, Man 16, Indenié 16, Gagnoa 15, Daloa 13; grupo B só a posição), sem números calculados; 1997: Séwé 16, Daloa 13, eliminados por pontos (D-02)." + F),
("CIV1-005", "corrigido", "1999: formato \"jogos incompletos (faltam 9 jogos da 1ª fase)\"; conferencia 201 de 210 esperados." + F),
("CIV1-006", "corrigido", "mando invertido nos 14 jogos (1998 1, 1999 6, 2000 5, 2001 2) com obs. \"mando pela matriz de resultados da Wikipédia fr\"; e um 15º, 2000 Fase final r1 Satellite 1-0 Stade (era Stade 0-1 Satellite), que já estava no revisao/CIV1/comparar_frmatriz.txt (fr 1-0): mesma fonte, explicado." + F),
("CIV1-007", "corrigido", "1999 Super Division r10 (30/11): CO Korhogo 1-4 USC Bassam." + F),
("CIV1-008", "corrigido", "2023/24: SOL FC 3-0 AS Indenié (01/06/2024); SOL 9º 32-31, Korhogo 10º 31-31, Indenié 27-47." + F),
("CIV1-009", "corrigido", "1999 r10 CO Korhogo x Stella: resultado_especial abd, sem placar, obs. \"abandonado ou suspenso com 1-0; não vale na tabela\" (sem data pela D-228: rodada de 29-30/05)." + F),
("CIV1-010", "corrigido", "2020/21: 1ª fase tipo grupos, 2 grupos, jogos nos grupos A e B (42 mudaram); formato \"2 grupos + fase final\"." + F),
("CIV1-011", "corrigido", "2003: os 4 jogos da r7 no grupo B; 2002: jogos com grupo 1/2 como as tabelas (111 mudaram)." + F),
("CIV1-012", "corrigido", "1997: 18/03, 10/04, 21/05 e 04/06 pela nota; Africa x Sabé, Stade x Sabé e Stella x JS Bassam sem data (\"played later\"); 1999: SOA x Issia 03/06, Daoukro 0-2 Stade 19/08 com a nota do replay (saiu do Korhogo x Anyama), Daloa x Stade sem data; 2000 Africa x JCA sem data; 2001 r6 sem data com a nota do \"Mar 7-9\"." + F),
("CIV1-013", "aberto", "corrigidos pela 3ª fonte: 2019/20 SOL 1-1 Tanda em 07/02/2020; 2012/13 r12 (5 jogos) em 27/01/2013; 2017/18 San-Pédro 3-2 WAC sem data (nota do Fraternité Matin); 2024/25 r18 Inova SCA 0-0 SOL FC (mando do ISCA); 2008 Issia x Stella fica como a RSSSF. Falta 3ª fonte: 2017/18 WAC 2-2 Bassam (10/05) e 10 jogos de 1 a 4 dias (o pacote segue a RSSSF, como a sugestão; 10 min de busca sem achar). Atenção: o par Inova x SOL de 2024/25 fica com o ISCA mandante nos dois turnos (r3 18/12/2024 Inova 1-2 SOL e r18 16/02/2025); a 3ª fonte (sportschedule.tv, africasoccer.com) também dá \"ISCA 1-2 SOL\" em 18/12, então não parece erro, mas vale uma nota no jogo. A \"opção A do Guilherme\" (25/12) do mando do ISCA só está no recado (pedidos-africa.md, 25/12, item 5), no COMECE-AQUI e no explicacoes.py; NÃO está em docs/revisao/decisoes-guilherme.md (sem número D). no ar: sim (site com as datas e o mando antigos)."),
("CIV1-014", "corrigido", "1997 (22), 2001 (1) e 2002 (1) passam a vit_m/vit_v com \"vitória do X sem placar conhecido (a página diz só quem venceu)\", sem \"W.O.\"; o único \"wo\" que sobra (2002 JCA x Daloa) é \"awarded to Daloa; originally 3-1\" (decisão fora de campo de verdade)." + F),
("CIV1-015", "corrigido", "1999 Super Division: ASEC 5-0 e 6-0 Bassam e Sabé 1-4 ASEC com autores (Aruna com pênalti); Africa 1-0 ASEC com Fadel Kéita e público 50000; Oumé x Rio sem a nota do Gagnoa (que foi para o Gagnoa x Séwé, awd); apóstrofos mantidos (N'Da Kouadio...); só \"Gohi Bi Zoro Cyriac\" (10 gols)." + F),
("CIV1-016", "corrigido", "entram 2001 Bénie 20, 2016/17 Bancé 13, 2017/18 Togui 23, 2018/19 Sylla 13, 2022/23 Diby 14 (e 2015/16 Yessoh 17), fonte \"Wikipédia en e Wikipédia fr\"; sem o aviso de que a fr pode copiar a en; a lby-1 recusou en+fr em 2007/08 e 2009/10 (ver LBY1-019 e AF5-N02)." + F),
("CIV1-017", "corrigido", "2004: Africa Sports -6 com a obs. \"-6 pts por decisão da FIFA (salário não pago do ex-técnico suíço Christian Zermatten)\"." + F),
("CIV1-018", "corrigido", "2019/20: obs. \"interrompida em março de 2020 (Covid-19) depois de 20 das 26 rodadas ... título para o líder (L'Équipe, 26/06/2020 ...)\"." + F),
("CIV1-019", "corrigido", "D-02 aplicada: sim. 1998 Rio 10º antes de Indenié 11º; 2002 Daoukro 10º, Bouaflé 11º, Rio 12º, Daloa 13º; 2003 Bingerville 8º, Bouaflé 9º; 2020/21 Stella 10º, Bassam 11º." + F),
("CIV1-020", "corrigido", "1993: 16 clubes (1º ASEC; 2º-8º os da fase final e 9º-16º os eliminados, \"ordem desconhecida\", sem vice), formato \"sem jogos (só os participantes e o campeão)\"; 1987/88 segue só com o campeão (a lista dos 15 que \"jogaram nesta edição\" é do painel, D-38)." + F),
("CIV1-021", "corrigido", "1976: vice Alliance Bouaké, obs. \"nome na época: Gonfreville Alliance de Bouaké (D-77 a)\"; 1981 \"Bouaké\" 6º fica ASC Bouaké. D-77 aplicada: sim. O site ainda mostra o vice \"Gonfreville Alliance de Bouaké\"." + F),
("CIV1-022", "corrigido", "1998 Super Division: local na cidade/estádio (San-Pédro, Bouaké, Daloa; Abidjan, Stade Champroux/Félix Houphouët-Boigny) e obs. \"campo neutro\"; sobra cosmética: 6 obs. com \"; \" a mais (\"; data entre ...\", \"campo neutro; ; data entre ...\"), AF5-N01." + F),
("CIV1-023", "corrigido", "2011: 105 jogos e 2012: 106 jogos do Soccerway (fonte no jogo), formato \"jogos incompletos (...)\", obs. da edição cita a D-78. D-78 aplicada: sim." + F),
("LBY1-001", "corrigido", "os 17 com a marca: 1970/71 Dhahra; 1998/99 Intilaq, Wiffak, Soukour (Nasr sem marca, com a obs. do \"revoked\"); 2000 Hyad, Jadida, Ahli Benghazi; 2001/02 Sawaed; 2003/04 Charara; 2005/06 Wahda, Mustaqbal, Majd, Uruba, Swihli; 2006/07 Charara; 2017/18 Najma e Tersana; nenhum rebaixado joga a edição seguinte (varredura). Alto: no ar: sim (o site já mostra os rebaixados em \"Caíram\": nada em 1970/71, 1998/99 e 2000; 2001/02 com Swihli e sem Sawaed; 2005/06 com Harati...)." + F),
("LBY1-002", "corrigido", "sem a marca, com obs. \"rebaixado em campo; ficou ...\": 2001/02 Swihli; 2004/05 Ahli Trípoli, Swihli e Tahaddi (fica só o Nasr); 2009/10 Najma e Tahaddi; 2024/25 Dhahra e Wefaq de Ajdabiya. Alto: no ar: sim (site: rebaixados de 2004/05 com Ahli Trípoli, Swihli e Tahaddi; 2009/10 Najma e Tahaddi; 2024/25 Dhahra e Wefaq)." + F),
("LBY1-003", "corrigido", "1998/99: 9º Swihli 28, 10º Murooj 27, 11º Yarmouk 26, 12º Wahda 21, 13º Intilaq 17 R, 14º Wiffak 17 R, 15º Nasr 13 (revogado), 16º Soukour 0 R, com os números do \"Relegation Playoff\". Alto: no ar: sim (site: 9º Wahda, 10º Nasr ..., sem rebaixado)." + F),
("LBY1-004", "corrigido", "2005/06: 18 clubes, sem Al-Soukour e Al-Harati; 7º-11º Rafik, Charara, Hilal, Shat, Madina; 12º-16º Wahda, Uruba, Swihli, Mustaqbal, Majd (rebaixados); 17º Wifaq, 18º Dhahra. Alto: no ar: sim (site: Soukour 7º, Harati 14º, 20 clubes)." + F),
("LBY1-005", "corrigido", "2017/18: os 3 jogos do \"2018 CAF Competitions Playoff\" saíram (196 -> 193), formato sem \"mata-mata\", obs. da edição explica." + F),
("LBY1-006", "corrigido", "repescagens fora: 2003/04 com 182 jogos e 14 clubes (Al-Shat fora; Charara rebaixado com a obs. do play-off); 2009/10 com 182 jogos, 14 clubes, fase única; 2021/22 com 196 jogos e 20 clubes (Thahra e Wefaq fora); obs. nas edições." + F),
("LBY1-007", "corrigido", "1983/84: Al-Nasr 0-1 Al-Dhahra (20/04) e Al-Nasr 3-1 Darnes (19/06)." + F),
("LBY1-008", "corrigido", "2025/26: entram os 5 jogos do Soccerway (Soukour x Askari 09/04, Sadaqa x Soukour 14/04, Soukour x Anwar 19/04, Hilal x Soukour 24/04, Gharyan 0-2 Ittihad 26/04) e Al-Madina 0-1 Al-Ahli de Trípoli (14/05, obs. do Soccerway); 316 -> 321 jogos." + F),
("LBY1-009", "corrigido", "2025/26: grupos da 1ª fase pela tabela (35 jogos mudaram); nenhum clube em 2 grupos (10, 9, 9 e 8 clubes)." + F),
("LBY1-010", "corrigido", "2013/14: 1ª fase tipo grupos (2), 8 clubes no A e 8 no B, nenhum em dois grupos; formato \"2 grupos + fase final\"." + F),
("LBY1-011", "corrigido", "1970/71: tabela lida (11 linhas em tabelas_publicadas), Tahaddi 8º, Afriqi 9º, Dhahra 11º rebaixado; obs. da edição com os 3 que desistiram." + F),
("LBY1-012", "corrigido", "2008/09: Al-Shurta (13º, rebaixado) com obs. \"com o nome Al-Amen Al-Aam ...\"; o cadastro Al-Amen Al-Aam sumiu. D-87 a aplicada: sim." + F),
("LBY1-013", "corrigido", "2001/02: Al-Dhahra 11º com obs. \"na página como Al-Tahra [Tarhurah?] (D-87 b)\"; sem cadastro Al-Tahra. D-87 b aplicada: sim." + F),
("LBY1-014", "corrigido", "1982/83: Al-Bashayer (obs. \"na página como Al-Bashaer ... D-87 c\"); Wiffak de Benghazi separado; Al-Thahra saiu com a repescagem de 2021/22. D-87 c, d, e aplicada: sim." + F),
("LBY1-015", "corrigido", "2010/11: 104 jogos do Soccerway (24/10/2010 a 04/02/2011), formato \"temporada não terminada (jogos incompletos: 104 dos 119)\", obs. cita a D-88. D-88 aplicada: sim." + F),
("LBY1-016", "corrigido", "D-02 aplicada: sim: 1983/84 Madina 6º, Hilal 7º, Swihli 8º, Afriqi 9º, Shabab 12º, Kudos 13º; 2000 Murooj 9º; 2017/18 Khaleej 12º, Wahda 13º; 2021 Nasr 6º; 2021/22 Misrata 8º; 2022/23 Soukour 13º, Asarya 14º, Khums 15º; 2024/25 Tahaddi 12º. 1984/85 Madina 4º acima do Nasr 5º está certo: o Madina jogou a semifinal." + F),
("LBY1-017", "corrigido", "2000: final Al-Ahli de Trípoli 1-0 Al-Hilal sem data (era 12/05)." + F),
("LBY1-018", "corrigido", "2022/23: \"decidido fora de campo; awarded 0-2, Ahly B dns; in Monastir\" e \"... Ittihad dns; in Radès\"; 2024/25: \"Stadio Città di Meda, Meda\" sem o resto da outra coluna (o local fica na observação, não em cidade/estádio)." + F),
("LBY1-019", "corrigido", "entram 2003/04 Ahmad Saad 14 e 2008/09 Samir Al Wahaj 19 (RSSSF \"Topscorers\" + Wikipédia en, D-75); 2007/08 e 2009/10 ficam fora pela \"confirmação do Guilherme de 24/12, opção A\" (commit e7c6e094 e recado), que não está em decisoes-guilherme.md e não diz o que é a opção A (AF5-N02)." + F),
("LBY1-020", "corrigido", "obs. \"Soccerway: 1-3\" (2021 Abu Salim 2-3 Madina), \"Soccerway: 2-0\" (2021/22 Mahalla 2-1 Khums), \"Soccerway: 1-2\" (Ahli Benghazi 2-1 Akhdar), \"Soccerway e ogol: 2-0\" (2022/23 Swihli 2-1 Olympique); placares e mandos ficam da RSSSF, como a sugestão." + F),
]
N = [
("AF5-N01", "civ-1", "C observação (D-228)", "1998", "Super Division (6 jogos)",
 "pacote: 1998 Fase final, 6 obs. com separador sobrando: \"; data entre 15/08/1998 e 16/08/1998 (a página dá só o intervalo)\" (ASEC x Sabé, Africa x SOA), \"campo neutro; ; data entre ...\" (Bassam x Man, SOA x Man, Bassam x Sabé) e ASEC x Africa (17/10); no pacote de 16/12 não havia",
 "a nota de local vazia (CIV1-022) + o \"data entre\" da D-228 deixam \"; \" no começo ou \"; ;\" no meio (só na civ-1 1998; a lby-1 tem 0) | SUGESTÃO: juntar as partes sem a vazia (\"data entre ...\"; \"campo neutro; data entre ...\"); fonte: data/coleta/civ-1/pacote/partidas.csv; mexer em: coleta/comum-africa/rsssf_africa.py (Jogo.__setattr__ da nota: não juntar quando a nota é vazia ou só \"; \") ou coleta/civ-1/ler_rsssf.py (nota de local da Super Division de 1998)",
 "data/coleta/civ-1/pacote/partidas.csv", "baixa", "coleta-africa", "aberto"),
("AF5-N02", "lby-1", "D artilheiros (decisão sem registro)", "2007/08; 2009/10", "",
 "pacote: lby-1 sem artilheiro em 2007/08 e 2009/10 (\"confirmação do Guilherme de 24/12, opção A\", só no corpo do commit e7c6e094 e no recado de 24/12); civ-1 com 6 artilheiros só pela Wikipédia en + fr (2001, 2015/16, 2016/17, 2017/18, 2018/19, 2022/23)",
 "a decisão não está em docs/revisao/decisoes-guilherme.md e o recado não diz o que é a opção A; a regra parece diferente nas duas ligas: na lby-1 en+fr não bastaram, na civ-1 bastaram (CIV1-016) | SUGESTÃO: registrar a decisão (número D e o texto da opção A) e aplicar a mesma regra de \"duas fontes\" (D-75) nas duas ligas; fonte: docs/coleta/pedidos-africa.md (seção de 24/12, item 5) e git show e7c6e0946; mexer em: docs/revisao/decisoes-guilherme.md e, conforme a decisão, coleta/civ-1/importar.py (TOPS) ou coleta/lby-1/importar.py (ARTILHEIROS)",
 "docs/coleta/pedidos-africa.md", "baixa", "coleta-africa", "aberto"),
]
with open(os.path.join(S, "reconf_AF5.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"]); w.writerows(R)
with open(os.path.join(S, "novos_AF5.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    w.writerows(N)
ids = [r["id"] for r in csv.DictReader(open(os.path.join(S, "abertos_AF5.csv"), encoding="utf-8"))]
print(len(ids), len(R), set(ids) ^ {r[0] for r in R})
