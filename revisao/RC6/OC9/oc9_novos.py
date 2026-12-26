"""OC9: grava os achados novos (SCRATCH/RC6/novos_OC9.csv)."""
import csv
from pathlib import Path

SCRATCH = Path(r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub"
               r"\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6")
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
       "quem_corrige", "situacao"]
F = "https://tps.ftf.pf/games/"
L = [
    ["OC9-N01", "tah-1", "G autores (ligação FTF errada)", "2024/25", "AS Manu-Ura; AS Mira",
     "pacote: AS Manu-Ura 0-8 AS Mira de 2024-09-21 (rodada 1) com fonte_id '|ftf:17524' e os 8 autores desse jogo (Mairau, "
     "Tutavae...); o AS Mira 8-0 AS Manu-Ura de 2024-12-21 (rodada 10, rsssf:tahiti2025:148) ficou sem ftf e sem autores",
     "A página 17524 é o jogo de 21/12/2024, AS MIRA 8-0 AS MANU URA (rodada 10), não o de 21/09. O jogo de 21/09 é o 17478 "
     "(AS MANU URA 0-8 AS MIRA), cuja cronologia não fecha (um gol com placar '0 - 0'), por isso ficou fora do resumo e o "
     "casar() aceitou o único candidato restante: o mesmo par, com mando trocado e outra data. Páginas conferidas no cache "
     "e ao vivo em 26/12 (iguais). | SUGESTÃO: tirar os 8 gols e o '|ftf:17524' do jogo de 2024-09-21 e pôr no de "
     "2024-12-21; no código, casar contra todos os jogos da FTF (também os de cronologia que não fecha) e só depois "
     "descartar os sem gols, e exigir a mesma data quando o mando é trocado; fonte: " + F + "17524/ e " + F + "17478/; "
     "mexer em: coleta/comum-oceania/ftf_jogos.py casar() e ler/resumir",
     F + "17524/", "media", "coleta-oceania", "aberto"],
    ["OC9-N02", "varias (tah-1, tah-2)", "G autores (placar negativo na cronologia)",
     "tah-1 2018/19; tah-2 2016/17, 2019/20, 2022/23, 2025/26",
     "AS Tefana; AS Tiare Tahiti; AS Papenoo; AS Aorai; AS Mataiea; AS Papara; AS Vénus B; AS Arue; AS Tefana B",
     "pacote: 5 jogos com um gol no clube errado e um gol a menos: tah-1 2019-02-02 AS Tefana 2-2 AS Tiare Tahiti (Viritua "
     "Tiaiho 72' pelo Tiare Tahiti); tah-2 2016-10-01 AS Papenoo 0-4 AS Aorai (Milton Jean 24' pelo Aorai); 2020-03-07 AS "
     "Mataiea 10-2 AS Papara (Amaiterai Doom 16' pelo Papara); 2023-05-12 AS Mataiea 7-1 AS Vénus B (Marcel Paariotare 19' "
     "pelo Vénus B); 2025-12-12 AS Arue 3-0 AS Tefana B (Julien Declercq 42' pelo Arue)",
     "Nas 5 páginas o 1º gol da cronologia leva o placar a '-1 - 1' (ou '1 - -1'). O regex do placar em ler_jogo() não lê o "
     "'-1', o gol é pulado em silêncio e o gol seguinte (que só desfaz o -1) vira gol do outro lado; a cronologia 'fecha' e "
     "entra, contra a regra da coleta. O resumo da própria página põe esses autores no clube deles (Tiaiho no Tefana, Jean "
     "no Papenoo, Doom no Mataiea, Paariotare no Mataiea, Declercq no Tefana B, onde marcou 54 gols de 2021/22 a 2024/25). "
     "Páginas 8067 (tah-1), 3947, 10577, 14717, 20514 (tah-2). Também a ver: tah-2 2020-01-31 AS Tefana B 3-1 AS Papara "
     "(10342): a cronologia dá Noah Aussillous 15' ao Papara, o resumo da página o põe no Tefana. | SUGESTÃO: placar "
     "negativo (ou gol sem placar lido) = cronologia que não fecha: os 5 jogos ficam sem autores; fonte: " + F + "8067/; "
     "mexer em: coleta/comum-oceania/ftf_jogos.py ler_jogo() (regex '\\s(\\d+)\\s*-\\s*(\\d+)\\s' e o 'continue' quando não "
     "casa)",
     F + "8067/", "media", "coleta-oceania", "aberto"],
    ["OC9-N03", "tah-1", "C datas (ano errado)", "2020/21; 2021/22",
     "AS Vénus; AS Tefana; Central Sport; AS Olympic Mahina; AS Excelsior; AS Tamarii Punaruu; outros",
     "pacote: 2021/22 rodadas 21 e 22 (12 jogos) em 2021-07-08 a 2021-07-16 (ex.: AS Vénus 1-1 AS Tefana 2021-07-08), antes "
     "do 1º jogo da temporada (2021-11-05); 2020/21 Grupo do rebaixamento rodada 10 (3 jogos: AS Jeunes Tahitiens 4-0 AS "
     "Manu-Ura, AS Olympic Mahina 3-1 AS Excelsior 2020-07-02, AS Mataiea 2-1 AS Arue 2020-07-03), antes do início da "
     "temporada (a rodada 9 é de 2021-06-24/25). Já era assim em fcad2ea4 (não é do commit 6f89ec13)",
     "RSSSF tahiti2022 '[Jul 8]', '[Jul 9]', '[Jul 15]', '[Jul 16]' no fim da temporada e tahiti2021 '[Jul 2]', '[Jul 3]': o "
     "leitor põe julho no ano de início. As páginas da FTF ligadas agora dão 2022-07-08 a 2022-07-16 (13355, 13357 a 13363, "
     "13366) | SUGESTÃO: 2022-07-08/09/15/16 nos 12 jogos de 2021/22 e 2021-07-02/03 nos 3 de 2020/21 (e olhar a regra do "
     "ano das datas nas temporadas que terminam em julho); fonte: " + F + "13355/; mexer em: leitor de datas da tah-1 "
     "(rsssf_oce / coleta/tah-1/importar.py)",
     F + "13355/", "media", "coleta-oceania", "aberto"],
    ["OC9-N04", "varias (tah-1, tah-2, tah-copa)", "G autores (acréscimo perdido)", "2015/16 a 2025/26", "vários",
     "pacote: nenhum gol da FTF tem acréscimo (coluna vazia nos 9.725); 111 gols marcados nos acréscimos ficam só com 45 ou "
     "90 (tah-1 73, tah-2 21, tah-copa 17; ex.: tah-1 2015/16 FTF 90'+2' = minuto 90)",
     "A cronologia da FTF escreve \"90'+2'\" (o 2º apóstrofo como &#039;); o regex de ler_jogo() espera '90+2'' sem o "
     "apóstrofo do meio, então o grupo do acréscimo nunca casa. Lista em revisao/RC6/OC9/oc9_acrescimos_perdidos.csv. "
     "Cuidado: a FTF tem valores impossíveis (\"56'+93'\", \"45'+45'\") | SUGESTÃO: ler \"(\\d+)'?\\s*\\+\\s*(\\d+)\" e gravar "
     "o acréscimo (descartando acréscimo > 20); fonte: " + F + "2283/; mexer em: coleta/comum-oceania/ftf_jogos.py ler_jogo()",
     F + "2283/", "baixa", "coleta-oceania", "aberto"],
    ["OC9-N05", "varias (tah-1, tah-2, tah-copa)", "G autores (nomes)", "2015/16 a 2025/26", "vários",
     "pacote: lixo nos nomes da FTF: '(j)' em 9 nomes ('Alvin (j) Tehau' 33 gols, 'Lorenzo (j) Tehau' 24, 'Jean-yves (j) "
     "Paraue' 18, 'Manumea (j) Gitton', 'William (j) Rapae'...); hífen com espaços ('Rainui Alexis Tze - Yu' 113 gols, "
     "'Rehia - Wilfred Tetuanui', 'Manoarii Atapo - Tehei', 'Yann - GaËl Le Roy'); minúscula depois do hífen ('Jean-michel "
     "Teai', 'Jean-yves', 'Pierre-chanel Tata', 'Teriihaoa-hanere'...). Na tah-1 o mesmo jogador com duas grafias, RSSSF x "
     "FTF: 'Alvin Tehau' x 'Alvin (j) Tehau', 'Jean-Claude Chang Koei Chang' x 'Jean Claude Chang Koei Chang', 'Stéphane "
     "Gélima' x 'Stephane Gelima' (a FTF não tem acento)",
     "A FTF escreve 'Alvin (j) TEHAU', 'Rainui Alexis TZE - YU'; nome() só muda a caixa do que está em maiúsculas. Entre os "
     "nomes da FTF não achei o mesmo jogador escrito de dois jeitos (mesmas letras ou 1º e último nome iguais) | SUGESTÃO: "
     "em nome(): tirar '(j)' (ou guardar como 'Jr.' sem parêntese, a combinar), juntar ' - ' em '-', maiúscula depois do "
     "hífen; na tah-1 usar uma grafia só por jogador (a com acento); fonte: " + F + "8067/; mexer em: "
     "coleta/comum-oceania/ftf_jogos.py nome()",
     F + "8067/", "baixa", "coleta-oceania", "aberto"],
    ["OC9-N06", "tah-1", "G autores (falta, não declarada)", "2016/17 a 2023/24", "AS Olympic Mahina; Tahiti U-17; Tahiti U-19",
     "pacote: 93 jogos da FTF com cronologia que fecha (572 gols) ficaram sem ligação por nome que o tradutor não conhece: "
     "'AS OLYMPIC DE MAHINA' (41 jogos do AS Olympic Mahina, 252 gols: 2021/22 21, 2022/23 10, 2023/24 10), 'U17' (26 "
     "jogos do Tahiti U-17 em 2016/17, 152 gols) e 'TAHITI U19' (26 jogos do Tahiti U-19, 168 gols). O recado não lista "
     "essa falta",
     "clubes_copa.clube('AS OLYMPIC DE MAHINA'|'U17'|'TAHITI U19', ano) devolve None (testado), então casar() descarta. Os "
     "outros não ligados são legítimos: 3 jogos 'awd' e 16 da FTF sem jogo do pacote na mesma data (2019/20 adiados com "
     "0-0 da FTF). Lista: revisao/RC6/OC9/oc9_nao_ligados.py | SUGESTÃO: ensinar 'AS OLYMPIC DE MAHINA' (AS Olympic "
     "Mahina), 'U17' (Tahiti U-17) e 'TAHITI U19' (Tahiti U-19) ao tradutor e rodar de novo (+93 jogos com autores); "
     "fonte: " + F + "12125/ e " + F + "3896/; mexer em: coleta/tah-1/importar.py _clube_ftf() / coleta/tah-copa/clubes_copa.py",
     F + "3896/", "baixa", "coleta-oceania", "aberto"],
    ["OC9-N07", "varias (tah-1, tah-copa)", "C mando e datas (RSSSF x FTF)", "2015/16 a 2022/23", "vários",
     "pacote: 9 jogos ligados à FTF com o mando trocado em relação à FTF (tah-1: 2015-11-27 AS Aorai x AS Tefana, 2016-12-23 "
     "AS Arue x AS Manu-Ura, 2017-10-20 AS Taiarapu x Central Sport, 2018-01-19 Central Sport x AS Taiarapu e AS Aorai x AS "
     "Manu-Ura, 2020-10-24 AS Tefana x AS Taravao AC, 2021-02-19 AS Manu-Ura x AS Tefana; tah-copa: 2020-01-11 Central Sport "
     "x AS Mahitoa, 2020-02-19 AS Tiare Tahiti x AS Pirae) e 8 da tah-1 com data 1 a 3 dias diferente (2017-02-16 AS Pirae "
     "x AS Vénus: FTF 15/02; 2017-10-15 Taiarapu x Vénus: 14/10; 2018-02-03 Taiarapu x Pirae: 02/02; 2019-09-27 Vénus x "
     "Olympic Mahina: 28/09; 2020-10-16 JT x Taravao: 17/10; 2020-10-17 Olympic Mahina x Central: 18/10; 2020-10-17 "
     "Mataiea x Dragon: 20/10; 2022-11-20 Temanava x Tefana: 19/11). Já era assim antes do commit",
     "As páginas da FTF (organizador) dão o outro mando e as datas acima (mesmo par, mesmo placar, autores conferem); a "
     "RSSSF é a fonte do pacote | SUGESTÃO: conferir caso a caso e seguir a FTF (ou registrar a divergência na "
     "observação); fonte: " + F + "2532/ (e os ids no oc9_ftf_saida.txt); mexer em: coleta/tah-1/explicacoes.py, "
     "coleta/tah-copa (correções)",
     F + "2532/", "baixa", "coleta-oceania", "aberto"],
    ["OC9-N08", "nzl-1", "H artilheiros (motivo do não feito)", "1996/97; 2026", "Central United; Cashmere Technical",
     "pacote: artilheiros.csv só com 2000 (Commins Menapi 15, confere). O recado e o código dizem que 1996/97 não fecha "
     "porque 'a soma dá 12 também ao S Mack, que a lista não tem', e que de 2011/12 em diante 'só a Wikipédia; o Ultimate "
     "NZ Soccer não tem a lista'",
     "RSSSF nz97 'Top Scorers (Regular Season)' TEM 'S Mack Central United 12' (linha 412 em diante). O que não fecha em "
     "1996/97 é: T Laus 11 x 9 na soma, G Gray 8 x 7, G Whittington 7 x 6, S Nickson 7 x 'S Nixon' 6 (grafia diferente no "
     "gols.csv), e 7 gols sem autor (321 x 314); o não feito continua certo, o motivo escrito não. 2026: a página da "
     "Ultimate NZ Soccer no próprio cache da coleta (data/coleta/nzl-1/unzs/national_league_2026.htm) tem 'NATIONAL "
     "LEAGUE GOLDEN BOOT': Garbhan Coughlan (Cashmere Technical) 12, Echague, Mendoza e Osmancik 7, igual à Wikipédia "
     "(2026 National League, fase do título). Obs.: a lista da Wikipédia de 2000 cita a RSSSF (ref rsssf00), como a de "
     "2026 cita a UNZS | SUGESTÃO: corrigir o motivo de 1996/97 no recado, no importar.py e na ficha; 2026 pode entrar "
     "pela D-75 (UNZS + Wikipédia: Coughlan 12, com nota 'fase nacional'), se a regra da edição permitir; fonte: "
     "https://www.rsssf.org/tablesn/nz97.html e https://www.ultimatenzsoccer.com/Scoreboard/national_league.htm; mexer "
     "em: coleta/nzl-1/importar.py ARTILHEIROS e comentário, docs/coleta/pedidos-oceania.md",
     "https://www.rsssf.org/tablesn/nz97.html", "baixa", "coleta-oceania", "aberto"],
    ["OC9-N09", "varias (tah-1, tah-2)", "Z documentação (números)", "2015/16 a 2025/26", "",
     "recado de 25/12 (pedidos-oceania.md) e COMECE-AQUI.md: tah-1 '+4.310 gols com autor, 835 jogos'; tah-2 '+4.437 gols, "
     "860 jogos'",
     "pacote: tah-1 +4.316 linhas FTF em gols.csv (835 jogos com gol + 15 jogos 0-0 com '|ftf:'; 850 fonte_id mudados; a "
     "conferencia.csv soma +4.316); tah-2 +4.442 (860 jogos; conferencia +4.442); tah-copa confere (967 em 186 + 1 jogo "
     "0-0) | SUGESTÃO: 4.316 e 4.442 no recado, no COMECE-AQUI e nas fichas; fonte: data/coleta/tah-1/pacote/gols.csv; "
     "mexer em: docs/coleta/pedidos-oceania.md, coleta/comum-oceania/COMECE-AQUI.md",
     "data/coleta/tah-1/pacote/gols.csv", "baixa", "coleta-oceania", "aberto"],
]
SCRATCH.mkdir(parents=True, exist_ok=True)
with open(SCRATCH / "novos_OC9.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(CAB)
    w.writerows(L)
print(len(L), "achados gravados em", SCRATCH / "novos_OC9.csv")
