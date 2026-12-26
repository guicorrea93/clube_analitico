"""RC6 (AS9): grava SCRATCH/RC6/reconf_AS9.csv (só o cabeçalho: a entrada veio vazia) e SCRATCH/RC6/novos_AS9.csv.
Uso: python -I revisao/RC6/AS9/gravar_saidas.py <SCRATCH>
"""
import csv, os, sys

S = os.path.join(sys.argv[1], "RC6")
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
       "quem_corrige", "situacao"]
NOVOS = [
    ["AS9-N01", "ksa-1", "C jogos (ids que mudaram de jogo)", "1992/93", "Al-Hilal; Al-Ittihad; Al-Ettifaq; Al-Shabab",
     "pacote a7661e6c0 (mudou em ba92bead): 1993-0002 era Al-Hilal 1-0 Al-Ittihad (pên. 3-4) e agora é Al-Ettifaq 0-0 Al-Shabab "
     "(09/07/1993); 1993-0003 era Al-Ettifaq 0-0 Al-Shabab e agora é Al-Hilal 1-0 Al-Ittihad (pên. 4-3, 15/07/1993). Os dados "
     "novos estão certos (Wikipédia en e ar: 08, 09, 15 e 16/07; Al-Hilal 4-3 nos pênaltis), mas o recado do lote 1 não diz que "
     "os ids mudaram (o parecer de 26/12 diz 'nenhum id mudou de jogo' só para os commits de 26/12).",
     "Os ids passaram a seguir a ordem das datas novas. | SUGESTÃO: avisar o agente 1 no recado (os 2 ids de 1992/93 trocam de "
     "jogo, como a aus-1 1984) ou manter os ids antigos; fonte: git diff e0afcd3af a7661e6c0 -- data/coleta/ksa-1/pacote/partidas.csv; "
     "mexer em: docs/coleta/pedidos-asia.md (recado) ou coleta/ksa-1/importar.py (ordem dos ids)",
     "https://ar.wikipedia.org/wiki/الدوري_السعودي_الممتاز_1992–93", "media", "coleta-asia", "aberto"],
    ["AS9-N02", "uae-1", "C jogos (datas e ids mudados sem recado)", "2008/09", "",
     "pacote c7c6d4385: cerca de 30 datas de 2008/09 mudam do ogol para a do site oficial e da RSSSF (nota 'data do site oficial e "
     "da RSSSF (o ogol dá ...)', 1 a 3 dias), e com elas 13 ids passam a outro jogo (2009-0075 a 0078, 0080 a 0083, 0097 a 0101; "
     "ex.: 2009-0075 era Al-Nasr de Dubai 1-3 Al-Shaab e agora é Al-Wahda de Abu Dhabi 1-3 Al-Wasl). O recado do lote 1 só fala "
     "dos 6 mandos do ogol.",
     "As datas novas conferem com a página uae09 da RSSSF (rodada 1 [Sep 19]/[Sep 20], 13 [Feb 20]/[Feb 21], 14 [Feb 28]/[Mar 1], "
     "17 [Apr 17]/[Apr 18]): a mudança é boa; falta o aviso. | SUGESTÃO: pôr no recado as datas de 2008/09 e os 13 ids que mudam de "
     "jogo (atenção do agente 1 na recarga) ou manter os ids antigos; fonte: https://www.rsssf.org/tablesu/uae09.html "
     "(data/coleta/uae-1/rsssf/uae09.html); mexer em: docs/coleta/pedidos-asia.md e coleta/uae-1/importar.py",
     "https://www.rsssf.org/tablesu/uae09.html", "media", "coleta-asia", "aberto"],
    ["AS9-N03", "uae-1", "E artilheiros (D-75: duas fontes)", "2011/12; 2016/17; 2020/21; 2022/23; 2025/26",
     "Al-Ain; Al-Jazira",
     "pacote c7c6d4385 artilheiros.csv (fonte 'soma dos gols com autor'): 2011/12 Asamoah Gyan 19 (431 de 449 gols com autor); "
     "2016/17 Ali Mabkhout 31 (571 de 571); 2020/21 Ali Mabkhout 24 (564 de 567); 2022/23 Ali Mabkhout 27 e Laba Kodjo 27 "
     "(548 de 551); 2025/26 Laba Kodjo 25 (só a soma).",
     "A lista 'Top scorers by season' da Wikipédia en (UAE Pro League, com o Soccerway como referência) dá 2011/12 Gyan 22, "
     "2016/17 Mabkhout 33, 2020/21 Mabkhout 25, 2022/23 Kodjo Laba 28 (sozinho) e não tem 2025/26: as duas fontes não se conferem "
     "(D-75); os outros 12 artilheiros novos batem com a en. | SUGESTÃO: tirar os 5 (ou 6 linhas) do artilheiros.csv até uma 3ª "
     "fonte (Soccerway, transfermarkt 'torschuetzenliste'); fonte: https://en.wikipedia.org/wiki/UAE_Pro_League#Top_scorers_by_season; "
     "mexer em: coleta/uae-1/importar.py (artilheiros pela soma só quando a en confere)",
     "https://en.wikipedia.org/wiki/UAE_Pro_League", "media", "coleta-asia", "aberto"],
    ["AS9-N04", "uae-1", "D autores (pênalti)", "2018/19 a 2025/26", "",
     "pacote c7c6d4385: os 4.372 gols do site oficial (2018/19 a 2025/26) são todos 'normal' ou 'contra': 0 pênaltis em 8 "
     "temporadas; nos anos do transfermarkt (2010/11 a 2017/18) são 36 a 68 pênaltis por temporada.",
     "O leitor (coleta/uae-1/baixar_uaepl.py, linha_do_tempo) aceita 'Penalty goal', mas o site não marca o pênalti (nenhum em "
     "data/coleta/uae-1/uaepl/*.json): o pênalti vira gol normal. | SUGESTÃO: marcar o pênalti por outra fonte (transfermarkt por "
     "rodada, como 2010-2018) ou dizer na ficha que de 2018/19 em diante o tipo do gol não tem pênalti; fonte: "
     "https://www.uaeproleague.ae (linha do tempo dos jogos); mexer em: coleta/uae-1/importar.py",
     "https://www.uaeproleague.ae", "baixa", "coleta-asia", "aberto"],
    ["AS9-N05", "ksa-1", "B datas (finais)", "1992/93; 1993/94", "Al-Shabab; Al-Hilal; Al-Nassr; Al-Riyadh",
     "pacote a7661e6c0 (datas novas pela Wikipédia en): final 1992/93 Al-Shabab 1-1 Al-Hilal em 28/07/1993; 1993/94 semifinais "
     "21/04 (Al-Hilal 0-1 Al-Nassr) e 22/04/1994 (Al-Riyadh 3-1 Al-Shabab), final 29/04/1994 (Al-Nassr 1-0 Al-Riyadh).",
     "A Wikipédia ar dá 23/07/1993 para a final de 1992/93 e 22/04, 23/04 e 30/04/1994 em 1993/94 (as outras 4 datas novas, as "
     "semifinais de 1992/93 e 2001/02, batem); nenhuma das duas cita fonte para o dia. | SUGESTÃO: nota 'a Wikipédia ar dá ...' "
     "nos 4 jogos ou tirar a data até uma 3ª fonte (jornal Al Riyadh, kooora); fonte: "
     "https://ar.wikipedia.org/wiki/الدوري_السعودي_الممتاز_1993–94; mexer em: coleta/ksa-1/explicacoes.py",
     "https://ar.wikipedia.org/wiki/الدوري_السعودي_الممتاز_1992–93", "baixa", "coleta-asia", "aberto"],
    ["AS9-N06", "kor-1", "D autores (fonte do gol)", "1984 a 2002; 2026", "",
     "pacote 92a877e96 gols.csv: os 24 gols novos (um por jogo, ex.: 1984-0016 Kim Yong-se 90+1, 2026-0152 Lee Seung-mo 45+8) têm "
     "fonte 'K League (portal oficial)', mas vêm da Wikipédia ko (23) e da linha do tempo do site oficial/OSEN (2026-0152), como diz "
     "a observação do jogo.",
     "A RSSSF confere os de 1991, 1993, 1995, 1996, 1997, 1999, 2001 e 2002 (ex.: skor97 'Kim Pan-Geun 45+', 'Oleg Elyshev 90'); os 6 "
     "de 1984 a 1990 só têm a ko. | SUGESTÃO: fonte 'Wikipédia ko (NNNN년 K리그의 경기 결과)' nesses 23 gols e 'site oficial da K "
     "League' no de 2026; fonte: https://ko.wikipedia.org/wiki/1997년_K리그의_경기_결과; mexer em: coleta/kor-1/importar.py",
     "https://www.rsssf.org/tabless/skor97.html", "baixa", "coleta-asia", "aberto"],
    ["AS9-N07", "ksa-1", "D nomes de jogadores com caractere quebrado", "2002/03 a 2005/06", "",
     "pacote a7661e6c0 gols.csv (igual à base e ao site): 22 gols com caractere de controle no nome: 'Ala\\x92a Al-Kowaykabi', "
     "'Modi N\\x92Gay', 'Saeed Al-Wada\\x92ani', 'Marcelo Tavarez \\x93Camacho\\x94', 'Dia\\x92a Haroun'...",
     "O apóstrofo e as aspas do cp1252 (’ “ ”) lidos como latin-1. | SUGESTÃO: 'Ala’a Al-Kowaykabi', 'Modi N’Gay', 'Marcelo Tavarez "
     "\"Camacho\"' (decodificar a fonte como cp1252 ou trocar \\x92 por ’ e \\x93/\\x94 por aspas); fonte: revisao/RC6/AS9/varredura.txt; "
     "mexer em: coleta/ksa-1/ler_rsssf.py (leitura da página)",
     "https://www.rsssf.org/tabless/sau05.html", "baixa", "coleta-asia", "aberto"],
    ["AS9-N08", "uae-1", "D nomes de jogadores com caractere quebrado", "2002/03 a 2004/05", "",
     "pacote c7c6d4385 gols.csv (igual à base e ao site): 10 gols com caractere de controle no nome: 'Simba N\\x92Diaye', 'Ahmed "
     "Dia\\x92a', 'Omar Al-Jala\\x92a', 'Ma\\x92atouq Saeed', 'Abdulrahim Juma\\x92a', 'Abdulsalam Juma\\x92a'.",
     "O apóstrofo do cp1252 lido como latin-1. | SUGESTÃO: 'Simba N’Diaye', 'Ahmed Dia’a'... (decodificar como cp1252); fonte: "
     "revisao/RC6/AS9/varredura.txt; mexer em: coleta/uae-1/ler_rsssf.py",
     "https://www.rsssf.org/tablesu/uae05.html", "baixa", "coleta-asia", "aberto"],
]


def main():
    with open(os.path.join(S, "reconf_AS9.csv"), "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerow(["id", "situacao_nova", "nota"])
    with open(os.path.join(S, "novos_AS9.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(CAB)
        w.writerows(NOVOS)
    print("ok", len(NOVOS))


if __name__ == "__main__":
    main()
