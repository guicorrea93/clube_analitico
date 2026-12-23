"""Revisão TAH2 (23/12/2026): grava SCRATCH/RC6/achados_TAH2.csv (1ª revisão da tah-2). Uso (raiz): python -I revisao/TAH2/gera_csv.py"""
import csv
import os

SCRATCH = (r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub"
           r"\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6")
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
       "quem_corrige", "situacao"]
C = "tah-2"
ROWS = [
    ["TAH2-001", C, "B acesso", "1970-2024/25 (17 casos)",
     "AS Vaiete 1970; Central Sport 1999/00 e 2009/10; AS Fei Pi 2001/02; AS Vairao 2005/06; AS Jeunes Tahitiens 2006/07 e 2024/25; "
     "AS Excelsior 2007/08 e 2012/13; AS Aorai 2014/15; AS Arue 2015/16, 2017/18 e 2019/20; AS Olympic Mahina 2018/19; AS Mataiea "
     "2019/20; AS Tamarii Temanava 2020/21; AS Papenoo 2022/23",
     "A classificação marca 'acesso' em 10 linhas, mas os 17 clubes ao lado subiram e estão como 'vice' (16) ou sem situação (Mataiea, "
     "4º em 2019/20). Como a tah-2 tem 'acesso', gerar_dashboard_v2.py liga o 'tem_acesso' da competição inteira e passa a mostrar "
     "como 'subiu' só o campeão e quem tem 'acesso' (e.ac): esses 17 somem de 'Subiram para a 1ª divisão', e nos anos de Tefana B "
     "campeão (2014/15, 2015/16, 2022/23, 2024/25) a aba não mostra nenhum promovido.",
     "Todos estão na tah-1 da temporada seguinte (revisao/TAH2/acesso_sem_marca.txt), e a observação de cada edição diz que subiram. "
     "Wikipédia fr (temporadas da Ligue 1, 'Promu de Division 2'): Aorai 2015/16, Arue e Olympic Mahina 2016/17, Arue e Jeunes "
     "Tahitiens 2018/19, Olympic Mahina e Taravao AC 2019/20, Excelsior, Arue e Mataiea 2020/21, Tamarii Punaruu e Temanava 2021/22, "
     "Papenoo 2023/24. | SUGESTÃO: situação 'acesso' nos 17 (como a bra-sp-2 faz com o 2º que sobe; o vice continua na edicoes.csv), e "
     "o Mataiea na observação de 2019/20; mexer em: coleta/tah-2/importar.py (onde marca 'acesso' só para o 3º/4º). Para o painel, "
     "calcular o tem_acesso por edição (gerar_dashboard_v2.py, bloco 'quem subiu').",
     "https://fr.wikipedia.org/wiki/Championnat_de_Polyn%C3%A9sie_fran%C3%A7aise_de_football_2020-2021 (e 2014-2015 a 2022-2023)",
     "alta", "coleta-oceania", "aberto"],
    ["TAH2-002", C, "E identidade (tah-1, tah-copa)", "2020/21-2025/26", "AS Pueu / AS Taravao AC",
     "A tah-2 grava o 'AS PUEU' da FTF de 2015/16 como AS Taravao AC, mas a tah-1 (no ar) e a tah-copa têm o 'AS Pueu' de 2020/21 em "
     "diante como outro clube. O 'AS Pueu' entra na tah-1 de 2020/21 sem ter subido, no lugar do Taravao AC, que não caiu em 2019/20.",
     "RSSSF tahiti2021: '[*] AS Taravao AC were renamed AS Pueu'. Wikipédia en 2020-21 Tahiti Ligue 1: 'Taravao AC changed name to "
     "AS Pueu'. Wikipédia fr 2020-2021: 'AS Taravao AC est renommé AS Pueu'. A regra da tah-2 está certa. | SUGESTÃO: um clube só "
     "(D-29: outro nome, mesmo clube), com 'AS Pueu' como nome de época de 2020 em diante; o 'Pueu' de 1969/70 e 1970 da tah-copa fica "
     "à parte (sem prova); mexer em: coleta/tah-1/clubes_tah.py (regra '^pueu$' de 2020 em diante -> AS Taravao AC, ou o nome escolhido) "
     "e o mapa de clubes da tah-copa.",
     "https://www.rsssf.org/tablest/tahiti2021.html ; https://en.wikipedia.org/wiki/2020%E2%80%9321_Tahiti_Ligue_1", "media",
     "coleta-oceania", "aberto"],
    ["TAH2-003", C, "C jogos da FTF", "2015/16, 2016/17", "",
     "108 + 84 jogos do calendário da FTF; regras novas: AS PUEU = AS Taravao AC (2015/16); TEFANA e TAIARAPU FC = AS Tefana B e AS "
     "Taiarapu B (2016/17).",
     "Recalculei as tabelas pelos jogos do pacote (revisao/TAH2/fecha_tabela.py): 17 de 17 linhas iguais à da RSSSF (J, V, E, D, GP, GC), "
     "com os 4 W.O. em 3-0. As 3 regras de clube estão certas: o Taravao AC virou AS Pueu (TAH2-002) e está na tabela da RSSSF de "
     "2015/16 com os números do AS PUEU; em 2016/17 o AS Tefana (1º) e o AS Taiarapu FC (5º) jogam a Division 1, e a tabela da Division 2 "
     "da RSSSF escreve 'AS Tefana B' e 'AS Taiarapu FC B'. | SUGESTÃO: nada a mudar.",
     "https://www.rsssf.org/tablest/tahiti2016.html ; https://www.rsssf.org/tablest/tahiti2017.html", "baixa", "coleta-oceania",
     "nao-e-erro"],
    ["TAH2-004", C, "A Tefana B campeão", "2014/15, 2015/16, 2022/23, 2024/25", "AS Tefana B",
     "Campeão o AS Tefana B, 1º e sem direito ao acesso; o promovido na observação.",
     "É o escopo aprovado em 23/12 (pesquisa-fase3, 'o 1º da tabela final mesmo quando é time B inelegível'). RSSSF 2015/16: 'Tefana B "
     "not eligible for promotion'; Wikipédia en (Tahiti Ligue 2, 'Recent champions'): '2015–16: AS Tefana B'. Os promovidos desses "
     "anos batem com a Wikipédia fr: Aorai (2014/15), Arue e Olympic Mahina (2015/16), Papenoo (2022/23); 2024/25 (Jeunes Tahitiens) só "
     "pela tah-1 de 2025/26. Em 2014/15 a Wikipédia en dá o Temanava, que é de Mooréa (fora). Defeito: ver TAH2-001. | SUGESTÃO: nada "
     "a mudar no campeão.",
     "https://www.rsssf.org/tablest/tahiti2016.html ; https://en.wikipedia.org/wiki/Tahiti_Ligue_2", "baixa", "coleta-oceania", "nao-e-erro"],
    ["TAH2-005", C, "A coerência com a tah-1", "1965-2025/26", "",
     "Clubes da 2ª (sem as fases mistas: playoff de acesso, play-down, play-in, barragens) x tah-1 da mesma temporada.",
     "revisao/TAH2/coerencia_divisoes.txt: nenhum clube nas duas na mesma temporada; todo time B da 2ª tem o principal na 1ª ou é "
     "um B de clube da 2ª; os que entram na tah-1 vêm da tah-2, salvo os de Mooréa, as seleções de base e o AS Pueu (TAH2-002). Os 13 "
     "times B (Dragon, Excelsior, Manu-Ura, Mataiea, Olympic Mahina, Pirae, Taiarapu, Tamarii Punaruu, Tefana, Vénus, Central Sport) "
     "têm a mesma cidade do principal. | SUGESTÃO: nada a mudar.",
     "pacotes tah-2 e tah-1", "baixa", "coleta-oceania", "nao-e-erro"],
]
with open(os.path.join(SCRATCH, "achados_TAH2.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(CAB)
    w.writerows(ROWS)
print(len(ROWS), "linhas")
