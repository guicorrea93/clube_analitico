# Revisão: Campeonato Omanense (`oma-1`)

Data: 30/12/2026 (1ª revisão). Revisor: grupo OMA1. Revisei o pacote **do commit db3f88213** (26/12, "pendências de
fonte: datas e rodadas de 2010/11 e 2011/12 pelo Soccerway..."), lido por `git show`, e não o disco. O disco é igual ao
commit. A oma-1 não está no banco nem no site.

Achados com prefixo `OMA1`: 5 no total.
- 2 altos, 2 médios e 1 `nao-e-erro`.
- Nenhuma pergunta ao Guilherme.

**Resumo.**
- **O que está certo:**
  - os 50 campeões de 1976/77 a 2025/26 batem com a Wikipédia ar e a fr;
  - os 25 vices que a Wikipédia ar permite conferir batem;
  - jogos: 582 comparados com o Soccerway e o transfermarkt, com placar e mando iguais em todos;
  - os clubes estão certos.
- **Problemas:**
  - faltam 7 rebaixados em 6 temporadas, quase todos perdedores da repescagem (OMA1-001), e sobra 1 (OMA1-002);
  - o artilheiro de 1994/95 sai de um jogo só (OMA1-003);
  - grafias do mesmo jogador estão separadas (OMA1-004).
- **Para a coleta:** corrigir os 2 altos antes de subir para o site.

## A. Edições e títulos
- **Campeões (50):** de 1976/77 a 2025/26, todos batem com a lista da Wikipédia ar ("سجل الأبطال", que cita o goalzz) e
  com a da fr. 2020/21 está sem campeão nas duas (ar: "ألغي الدوري بعد مرور 10 جولات"), como no pacote (D-31: sem vice e
  sem rebaixado).
- **1975/76:** a decisão Fanja 4-0 Rowi está só na RSSSF. A ar e a fr começam em 1976/77 e dão 9 títulos ao Fanja. O
  escopo foi aprovado em 23/12 (opção A, lista da RSSSF), então não reabro.
- **Contagem por clube:** bate com a ar (Dhofar 11, Al-Nasr 5, Al-Seeb 5, Al-Oruba 4, Al-Nahda 4, Al-Suwaiq 4, Muscat 3
  "com os do Rowi", Sur 2, Ahli Sidab 1, Oman Club 1). O Fanja tem 10, pelo 1975/76.
- **Vices:** comparados com os 31 artigos de temporada da Wikipédia ar (`revisao/OMA1/comparar_arwiki.py`, saída `.txt`):
  - os 25 em que a ar tem tabela batem: 1987/88, 1991/92, de 1995/96 a 2000/01, de 2003/04 a 2005/06, de 2007/08 a
    2017/18, 2019/20, 2021/22 e 2022/23;
  - 2002/03: a ar troca os nomes do 1º e do 2º. Os números estão na mesma ordem do pacote, e a própria lista da ar dá o
    Muscat campeão;
  - 2023/24 e 2024/25: os 264 jogos são iguais aos do transfermarkt, então a tabela e o vice também.
- **Vices só da RSSSF:** os de 1982/83, 1984/85 e 1989/90 vêm da nota da lista da RSSSF. Não achei 2ª fonte.

## B. Classificação, rebaixados e acessos
- **Classificação x Wikipédia ar:** 327 linhas comparadas em 26 temporadas, 297 iguais. As 30 diferentes não são erro do
  pacote:
  - nomes em inglês nos links da ar;
  - a ar troca os nomes em 2002/03;
  - em 2010/11 a ar tem a tabela de janeiro (fonte Soccerway "update 23 January 2011");
  - em 2022/23 a ar põe o Bosher no lugar do Al-Bashaer.
- **Rebaixados:** conferi todas as temporadas com tabela pelas linhas "Relegated", "NB:" e "Promoted" da RSSSF e pela
  lista de quem sai de um ano para o outro (`revisao/KUW1/rebaixados_rsssf.py oma-1`, saída
  `revisao/OMA1/rebaixados_rsssf.txt`):
  - **OMA1-001 (alta):** faltam 7 rebaixados:
    - 2000/01 Muscat (Rowi) e Bosher ("Relegated: Rowi and Boshar");
    - os perdedores da repescagem: 2007/08 Al-Wahda de Sur, 2010/11 Muscat, 2012/13 Al-Tali'aa, 2015/16 Al-Musannah e
      2016/17 Al-Khaburah.

    O `importar.py` só lê o "Relegated" da linha da tabela. É o mesmo defeito da irq-1, da jor-1 e da UZB1-012.
  - **OMA1-002 (alta):** 2011/12, o Al-Musannah está marcado rebaixado, mas ficou pela ampliação a 14 clubes (RSSSF:
    "Salalah and Al-Masnaa regained their place"). Ele está no próprio pacote em 2012/13.
  - O resto bate, incluindo 2008/09, 2009/10, 2013/14 e 2014/15, em que o clube da repescagem ficou, e o Dhofar excluído
    em 2023/24.
- **2019/20:** o Fanja "Withdrew" (4º) depois da temporada. Está sem marca e com a nota. É desistência e não
  rebaixamento, então está certo.
- **1997/98:** a linha do Al-Oruba (16 jogos e 9-6-3) é impossível na própria RSSSF, e a coleta registrou isso
  (`SEM_AJUSTE`). Não achei outra fonte: é limite da fonte.
- **D-263:** só 1985/86 tem fases, e a ordem bate com a fase alcançada e os pontos. Não achei erro de ordem.

## C. Jogos e datas
- **Varredura:** `revisao/OMA1/varredura_pacote.py` (cópia do QAT1), saída `varredura.txt`. Só achou o que já se sabia:
  - edições sem jogos;
  - os 35 pares com mando repetido de 1998/99 a 2007/08 (sem 2ª fonte; a coleta registrou);
  - 2001/02 parcial;
  - a linha do Al-Oruba de 1997/98.

  Não há jogo repetido nem clube com 2 jogos no mesmo dia.
- **Placar, mando e data:** `revisao/OMA1/comparar_jogos.py` compara com o feed de resultados do Soccerway em 2014/15,
  2017/18 e 2019/20 (temporadas em que a coleta não o usou) e com o calendário do transfermarkt em 2023/24 e 2024/25:
  - 582 jogos casados;
  - placar 582/582 e mando 582/582;
  - data 575/582. As 7 diferentes são:
    - 3 de 1 dia em 2014/15;
    - 4 em 2023/24. Uma é o Dhofar 1-0 Oman Club, em 27/10/2023 na RSSSF e no ogol e em 05/11/2023 no transfermarkt,
      e as outras 3 são de 1 dia.

  Nenhuma pede correção.
- **Datas fora do lugar:** `revisao/OMA1/datas_rodada.py` não achou ano errado. Os jogos fora da mediana da rodada são
  adiados.
- **D-228:** os 15 jogos de 1996/97 e 1999/00 estão sem data e com "data entre ...". Os 12 de 1996/97 sem data e sem nota
  são das rodadas 18 e 19, que não têm data na página (certo). Os de 2010/11 e 2011/12 sem data são os da matriz que o
  Soccerway não cobre.
- **Sem conferência independente:** de 1996/97 a 2013/14 (fora 2010/11 e 2011/12, que a coleta já cruzou com o
  Soccerway), nenhuma fonte nova tem os jogos. O transfermarkt só tem a liga desde 2022/23, e o calendário do goalzz não
  está arquivado.

## D. Gols e artilheiros
- **Gols com autor (680, em 231 jogos):** a soma por clube é igual ao placar em todos, os minutos vão de 1 a 90, não há
  autor em jogo "awd" e não há byte de controle no nome.
- **OMA1-004 (média):** há 21 pares de grafias do mesmo jogador no mesmo clube e temporada
  (`revisao/OMA1/variantes_nomes.txt`), por exemplo Hmoud/Mahmoud/Hmood Khalfan (Al-Seeb, 1999/00).
- **OMA1-003 (média):** o único artilheiro do pacote é o de 1994/95, com 3 jogadores de 1 gol cada. Eles saem do
  desempate, o único jogo da edição no pacote ("3 de 3"). A regra dos 95% olha só os jogos que estão no pacote. É o mesmo
  defeito da JOR1-002.
- **Listas da RSSSF:** a RSSSF tem os artilheiros de 1991/92, 1995/96 e 1996/97, mas sem 2ª fonte. Pela D-75 ficam fora,
  e está certo.

## E. Clubes
- **Nomes:** os 40 clubes são todos de Omã, e nenhum nome coincide com clube do banco (comparado sem acento nem
  pontuação). Não há copa da AFC no banco para ligar.
- **Identidades (D-29 a, OMA1-005, `nao-e-erro`):**
  - Muscat = Rowi: a ar diz "تأسس ... 2004 بعد دمج ... روي ... البستان" e conta os títulos do Rowi para o Muscat;
  - Ahli Sidab = Al-Ahli: fusão de 18/04/2004, e a lista da ar dá 1981/82 ao Ahli Sidab;
  - Al-Nahda (fundado em 2003) está separado do Buraimi;
  - Salalah = Al-Hilal: a ar só dá a fundação, 1981. Não confirma nem desmente.
- **Grafias do ogol:** o ogol usa "Al-Shabab Seeb" para o Al-Seeb de 2019 a 2022. A coleta trata isso em
  `explicacoes.py` com prova, e está certo.

## F. Painel
A oma-1 não está no banco nem no site, então não há tela para conferir.

## Fontes
- Wikipédia ar: https://ar.wikipedia.org/wiki/الدوري_العماني e os 31 artigos de temporada ("الدوري العماني 1983–84" a
  "2022–23"). Clubes: نادي_مسقط, أهلي_سداب, نادي_صلالة, نادي_نزوى, نادي_النهضة_(عمان).
- Wikipédia fr: https://fr.wikipedia.org/wiki/Championnat_d%27Oman_de_football (palmarès).
- Soccerway: https://www.soccerway.com/oman/professional-league-2014-2015/results/ (também 2017-2018 e 2019-2020).
- transfermarkt: https://www.transfermarkt.com/oman-professional-league/gesamtspielplan/wettbewerb/OM1L/saison_id/2023
  (também 2022 e 2024).
- RSSSF (as páginas da coleta, só para as linhas de rebaixamento): https://www.rsssf.org/tableso/
- Cache em `data/cache/revisao/OMA1/`. Scripts e saídas em `revisao/OMA1/` (alguns usam os de `revisao/KUW1/`).
