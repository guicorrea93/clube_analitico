# Revisão: Campeonato Botsuanês (`bot-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo BOT1. Achados com prefixo `BOT1`: 20 no total, sendo 4 altos, 3
médios, 10 baixos e 3 `nao-e-erro`. Coleta África, commit 1b976e58 (16/12, "Coleta Botswana (bot-1): 51 edições, 5.568
jogos"). O pacote de hoje é o do commit.

**Resumo.** Os 51 campeões são os da lista da RSSSF. Para 42 deles há uma 2ª fonte:
- as tabelas das Wikipédias fr e en (1992, 1997-1999 e de 2004/05 a 2025/26);
- o clube que representou o país na Copa ou na Liga dos Campeões da CAF (de 1981 a 2003).

As tabelas também batem: 511 de 544 linhas iguais às das Wikipédias, e todas as diferenças são explicadas. Dos jogos de
2010/11 a 2025/26, 1.596 de 1.600 placares batem com o Soccerway (fonte nova).

Os erros sérios estão em outros pontos:
- 14 rebaixados sem a marca (o LBY1-001, BOT1-001): os perdedores da repescagem de 2004/05 a 2010/11, o Police XI de
  2011/12 e os anos de tabela incompleta;
- o Notwane marcado como rebaixado em 2011/12, embora tenha sido reintegrado (BOT1-002);
- a tabela "reportada" de 2003/04, que vira classificação final com o rebaixado em 9º (BOT1-003);
- a dúvida sobre o título de 1999 (BOT1-D1).

A `bot-1` está no banco local (`db/futebol.db` de 16/12, 14:39; banco = pacote) e **não está no site**:
`/dados/bot-1.js` devolve a página inicial. Nada está no ar.

## Pacote, banco e site
- **O que tem:** 51 edições, 5.568 jogos (5.502 com placar), 14.515 gols, 359 gols com autor, 0 cartões, 51 clubes, 5
  linhas de artilheiros, 474 linhas de classificação e 480 de tabelas publicadas. Os números conferem com a ficha e com o
  recado.
- **Banco:** igual ao pacote em edições, pódio, classificação e jogos (`revisao/BOT1/pacote_x_banco.py`, 0 diferenças).
  `painel/dados/bot-1.js` não existe no local.
- **Varredura** adaptada ao pacote (`revisao/BOT1/varredura_pacote.py`, cópia da ZAM1; saída `varredura.txt`). Não há
  clube contra ele mesmo, data fora dos anos da edição, posição repetida ou V+E+D ≠ J. Os avisos que ela dá:
  - "clube 2 jogos no mesmo dia":
    - 1999 (16/05 e 05/06), 2000/01 (25/02) e 2004/05: cabeçalhos de data com texto (BOT1-006);
    - 2009/10, em 17/03: vem da página ("[Mar 17]" na rodada 25, sem 3ª fonte);
    - 2011/12, em 07/07: data do ogol (BOT1-008).
  - "mesmo mando repetido": 183 casos.
    - De 1999/00 a 2008/09 vêm da própria página, que não põe o mandante em ordem (ex.: 2005/06, "Gaborone U. 1-1 Rollers"
      e "Gaborone U. 2-3 Rollers").
    - De 2009/10 em diante são jogos abandonados e refeitos.
    - O Soccerway confirma o mando em 1.594 de 1.600 jogos.
  - "jogou e não está na classificação": a 2003, que tem só o topo da tabela (D-38).
  - "posições com buraco": 1994, que segue a página (certo).
- **Tabela pelos jogos** (`revisao/BOT1/jogos_x_tabela.py`): ela fecha com a classificação em 1999, 2000/01, 2001/02 e de
  2005/06 a 2025/26, fora 2011/12. Não fecha em:
  - 1999/00: jogos repetidos (BOT1-004);
  - 2003/04: a classificação é a tabela reportada e os jogos são os "known and inferred" da 2ª tabela da página;
  - 2004/05: faltam 19 jogos na página.
- **País novo BOT:** está no banco (pais 104, CAF), mas com o nome "Botswana" em vez de "Botsuana" (BOT1-013) e **sem
  bandeira** (BOT1-014).
- **Clubes:** nenhum dos 51 nomes colide com clube de outro país (D-35; `revisao/BOT1/clubes_colisao.py`). O "Black Lions de
  Gaborone" fica separado do Black Lions da jam-1.

## Pedidos da coleta (seção 7 do recado)
- **2003/04:** a tabela é "reportada", com os resultados conhecidos até 10 de maio. Não é a final. Com o campeão e o vice
  puxados para cima, o TASC (39 pts) fica em 3º e o Comets (rebaixado na repescagem) em 9º, acima de três clubes que
  ficaram (BOT1-003, pergunta BOT1-D2). O campeão BDF XI e o vice Police XI estão certos pela página.
- **2011/12:** o Soccerway tem os 105 jogos das rodadas 17 a 30, e os 105 placares são os do ogol. Isso inclui o
  Mogoditshane 2-1 Union Flamengo Santos de 07/07/2012, que a coleta tinha apontado como provável erro. A diferença com a
  tabela da RSSSF fica então no 1º turno, onde não há 3ª fonte. A tabela da Wikipédia fr é igual à do pacote.
  `nao-e-erro` (BOT1-019); falta só conferir duas datas (BOT1-008).
- **1999/00:** a classificação é a tabela final da página, que é o certo. Mas os jogos não fecham com a tabela por causa
  dos blocos "Other Matches", que repetem jogos das rodadas: o FC Satmos e o Comets ficam com 23 jogos (BOT1-004).
- **Desempates de 2015/16 e 2003:** estão certos pela página. Em 2015/16, "Centre Chiefs 1-5 Township Rollers ... NB:
  Township Rollers champions"; em 2003, "Championship Playoff Fighters 2-1 Police". As Wikipédias põem o Chiefs em 1º em
  2015/16 porque mostram a tabela sem o desempate. Ficam dois detalhes, a rodada herdada (BOT1-009) e o campo neutro de
  2015/16 (BOT1-008).
- **1994:** as posições 1, 2, 3, 11 e 12 são as da página e não foram renumeradas. Está certo (o GUI1-002 não foi herdado).
- **2023/24:** os 12 jogos "awarded 0-0 loss to both" estão gravados como "awd" sem placar, e as tabelas en e fr são iguais
  às do pacote. Está certo.
- **Identidades:** todas as junções e separações estão certas pela D-29 a (BOT1-020, ver E).
- **Decisões "do Guilherme, 16/12, opção A":** não há registro em `decisoes-guilherme.md` nem em `pedidos-africa.md`, só no
  COMECE-AQUI da coleta.
  - O escopo (lista da RSSSF, D-44 A) e as edições 1967, 1969 e 1970 só com o campeão: `nao-e-erro` (BOT1-018).
  - O título da mini liga de 1999: pergunta BOT1-D1 (BOT1-017).

## A. Edições e títulos
- **51 edições**, de 1967 a 2025/26: os 51 campeões da lista da RSSSF. Ficam fora 1966, 1968 e 1971-1977 (sem campeão
  conhecido) e a 2020/21 (não houve campeonato). Os rótulos (o "2000" da lista é a 1999/00) conferem com as páginas.
- **Campeões:** 51 de 51 iguais às Wikipédias en, fr, es, pt e de, mas as cinco copiam a RSSSF. Com fonte independente, 42
  de 51:
  - as tabelas das Wikipédias de 1992, 1997-1999 e de 2004/05 a 2025/26 (25 edições);
  - o representante do país na CAF de 1981 a 2003 (Wikipédia en, "19xx African Cup of Champions Clubs" e "CAF Champions
    League"), que confirma mais 17 títulos: Rollers 1980, BDF 1981, Rollers 1982-1984, GU 1986, Rollers 1987, BDF
    1988-1989, GU 1990, BDF 1991, Gunners 1993-1994, Rollers 1995, Notwane 1996, Mogoditshane 2000/01 e BDF 2001/02.

  Sem 2ª fonte ficam 1967, 1969, 1970, 1978, 1979, 1985, 1999/00, 2003 e 2003/04. A contagem (Rollers 16, GU 9, BDF
  7, Chiefs e Mogoditshane 4...) é igual à da RSSSF.
- **BOT1-017 (alta, pergunta BOT1-D1):** a mini liga de 1999. A RSSSF diz "this title may not be official". Em 2000, o país
  mandou à Liga dos Campeões da CAF o Notwane, campeão de 1998, e não o Mogoditshane.
- **Vices:** há 36 edições com vice. 25 batem com as tabelas das Wikipédias. As outras 11 vêm só da página da RSSSF: 1980,
  1981 (com a nota do Mmegi), 1988, 1990, 1993, 1994, 1999/00, 2000/01, 2001/02, 2003 e 2003/04. A es dá vices em 1995
  (Gunners) e 1996 (Chiefs) sem fonte (1996 é o 2º da tabela do meio da temporada), e o pacote não os usa, o que está
  certo.
- **BOT1-010 (baixa):** 3 pontos por vitória de 1993 a 1995, sem fonte. Os 29 pontos em 22 jogos de 1993 são número de 2
  por vitória.
- **BOT1-011 (baixa):** o num_clubes das edições parciais está errado. A 2003 tem 2, e foram 12. É o ZAM1-023.
- Nome oficial genérico ("Premier League" de 2003 a 2024/25). As páginas dão os patrocínios (St Louis, Mascom, Be Mobile),
  mas isso não é erro.

## B. Classificação
- **Amostra independente:** as tabelas das Wikipédias fr (2004/05 a 2025/26) e en (1992, 1997-1999, 2014/15 a 2025/26), 544
  linhas. 511 são iguais em posição, clube e números (`revisao/BOT1/wiki_x_pacote.txt`). As 33 diferentes:
  - 1992: a en conta 3 pontos por vitória (V, E e D iguais);
  - 2015/16: o desempate;
  - 2014/15 e 2015/16 na en: a en conta o placar de campo dos jogos decididos fora de campo, e a fr = pacote;
  - 2018/19 na en: falta a punição do GU, e a fr = pacote;
  - erros de digitação da fr: 2006/07, 2011/12, 2017/18, 2021/22, 2022/23 e 2023/24, com a en = pacote onde há en;
  - 2025/26 na en: um jogo, ver C.
- **BOT1-001 (alta):** 14 rebaixados sem a marca (é o LBY1-001).
  - Perdedores da repescagem: 2004/05 Union Flamengo Santos, 2005/06 e 2008/09 Mogoditshane Fighters, 2009/10 Killer
    Giants e 2010/11 Motlakase.
  - Rebaixado fora de campo: 2011/12 Police XI (não pagou a inscrição).
  - Abaixo da linha de corte: 1992 Comets, 2000/01 BMC e Satmos.
  - Nas classificações incompletas: 1990 Nico United, 1993 Fighters e Prisons, 1996 TASC e Boteti.

  A Wikipédia fr ("Tableau d'honneur") confirma os 6 de 2004/05 a 2011/12 e bate nas outras 15 temporadas
  (`revisao/BOT1/fr_relegues.txt`). Ver também `revisao/BOT1/rebaixados.txt`.
- **BOT1-002 (alta):** em 2011/12 o Notwane está marcado como rebaixado, mas foi reintegrado e jogou a 2012/13 (é o
  LBY1-002).
- **BOT1-003 (alta):** a 2003/04 com a tabela reportada (pergunta BOT1-D2).
- Defeitos conhecidos que a `bot-1` não herdou:
  - LBY1-004 e CGO1-004 (clube da 2ª divisão na tabela): as repescagens ficam fora;
  - CGO1-002, ZAM1-002/003 e CGO1-005: todas as tabelas completas têm 12 ou 16 linhas;
  - ZAM1-006 e GUI1-002: as parciais não são renumeradas;
  - CIV1-019: não há fases de grupo.
- **Punições** (seção 6 da ficha): ECCO 2005/06 -1, BDF 2013/14 -6, GU 2018/19 -3, e Notwane, Gunners e Molepolole em
  2019/20. Batem com as tabelas da fr.

## C. Jogos
- **Soccerway** (fonte nova): 2010/11 a 2025/26, o fim de cada temporada (`revisao/BOT1/sw_x_pacote.txt`).
  - 1.609 jogos, dos quais 1.600 casados, 1.596 com o mesmo placar e 1.585 com a mesma data.
  - Por década: 2010s, 1.061 jogos casados (de 1.070); 2020s, 539 (de 539).
  - Os 4 placares diferentes:
    - um jogo decidido fora de campo depois revogado (2015/16);
    - um jogo abandonado (2022/23);
    - 2010/11 UFS 5-3 Black Peril (o Soccerway e o ogol dão 5-2, mas a tabela da RSSSF e a fr fecham com 5-3);
    - 2025/26 Township Rollers 2-1 Police (o Soccerway e a en dão 2-0; a RSSSF, o ogol e a fr dão 2-1). Fica como está.
- **BOT1-005 (média):** os 8 jogos da rodada 28 de 2013/14 estão com 11 e 12/03, e são de abril. É erro de digitação da
  página, confirmado pelo Soccerway.
- **BOT1-006 (média):** cabeçalhos de data com texto. Em 1999, "[May 16-29; inferred ...]" dá a 8 jogos a data de 16/05 e
  os deixa sem a nota "inferred". Em 2000/01, "[between Feb 26 and Mar 9]", e em 2004/05, "[inferred, before Jun 28]". Os
  três passam a herdar a data de cima. É o RC5-083/LBY1-017.
- **BOT1-004 (média):** jogos repetidos dos blocos "Other Matches" em 1999/00 (5 confrontos com 3 jogos). Também há
  confrontos com 3 jogos em 2001/02 e 2004/05.
- **BOT1-007 (baixa):** 49 placares "inferred" pela RSSSF entram como jogos, com o aviso só na observação do jogo.
- **BOT1-008 (baixa):** 15 datas e 6 mandos diferentes do Soccerway; duas datas do ogol em 2011/12; o desempate de 2015/16
  foi em campo neutro.
- **BOT1-009 (baixa):** a rodada dos desempates é herdada (o CGO1-023).
- **BOT1-012 (baixa):** 14 "bt"/"lt" gravados como W.O. (o CIV1-014).
- **Antes de 2010/11 não há fonte independente dos jogos.** O Soccerway dá 404 de 2005/06 a 2009/10, e as Wikipédias não
  têm a grade de resultados. O que se conferiu foi a coerência com as tabelas da página (acima). 1990s: 195 jogos (1999 e
  1999/00); 2000s: 1.839 jogos, todos só da RSSSF (e do ogol em 2009/10, que a coleta já usou). É limite da fonte.
- **Defeitos comuns de hoje:**
  - CIV1-012 (data na nota): não herdado; a nota "Dec 12?" de 2004/05 é dúvida da página;
  - RC5-121 (ano errado): não, nenhuma data fica fora dos anos;
  - RC5-122 (nota em duas colunas): não. A nota de 2005/06 que continua na linha "[Apr 23] result stood" foi lida certo,
    com a data certa;
  - RC5-083/LBY1-017: sim (BOT1-006);
  - ZAM1-011 (jogo repetido): sim (BOT1-004).
- O Soccerway tem um jogo "Final" Notwane 4-6 Satmos em 10/06/2015 que a RSSSF não tem. Pode ser um desempate de
  rebaixamento. Não muda nada: o Notwane caiu e, pelo plano 2.2, a repescagem fica fora da tabela.

## D. Gols e artilheiros
- **Autores:** 359 gols com autor, em 2007/08, 2009/10, 2010/11, 2018/19 e 2023/24. Não há "tba" nem nome com algarismo
  (o GUI1-007 não foi herdado), nem jogo com mais autores do que gols. Não há fonte em lote para conferir os autores.
- **Artilheiros:** 2005/06, 2006/07, 2007/08 (dois empatados) e 2021/22 são todas as temporadas em que a RSSSF dá o
  artilheiro, conferidas com a en (D-75). Está certo.

## E. Clubes
- **51 cadastros**, conferidos pelos `nomes_fonte`, pelas notas das páginas ("renamed", "changed name", "merger", "bought
  the place") e pelos artigos de clubes da Wikipédia en.
- **BOT1-020 (`nao-e-erro`):** as junções estão certas:
  - Gunners = LCS = Lobtrans;
  - Gilport Lions = BMC;
  - MR = BR Highlanders;
  - Molepolole City Stars = Sharps Shooting Stars;
  - Security Systems = Tsholofelo Rolling Boys (o mesmo clube voltou ao nome antigo);
  - UFS = Gabane Santos;
  - Chiefs = Pitse Centre Chiefs;
  - Black Peril = Liverpool.

  As separações também estão certas:
  - Orapa United, fusão de 5 clubes em 2012, é clube novo pela D-29 a 4;
  - Boteti ≠ Mokgosi Young Fighters;
  - Masitaoka ≠ Mochudi Centre Chiefs, em 2024/25: o Chiefs comprou a vaga, e o Masitaoka seguiu na 1ª divisão;
  - o comprador já existia, então a D-29 a 2 ("time novo") não se aplica. O mesmo vale para o Extension Gunners, que
    comprou a vaga do Debswana Young Stars em 2024/25.
- **Police XI = Wonder Sporting:** a Wikipédia en diz "merged on 28 January 2014 with Botswana Police XI SC to Police XI
  FC". O clube resultante fica com a história do Police XI (título de 2006, 1ª divisão norte de 2024/25), então pela D-29 a
  4 é o mesmo clube. É diferente do Pas Hamedan e da D-90 (Uthai Thani), em que a vaga foi vendida e o time mudou de dono e
  de cidade. Falta só o nome de época, "Wonder Sporting", até 28/01/2014 (BOT1-016).
- **BOT1-015 (baixa):** o VTM FC (Gaborone) e o W/Chiefs (1988) estão sem cidade.
- **Escudos:** o pacote não tem (ficam com o agente 1, na carga).

## F. Painel (site)
- Não há telas: a `bot-1` não está no site nem em `painel/dados/`.
- **BOT1-014 (baixa, agente 1):** falta a bandeira `bw.png`.
- Pela regra de 16/12, a liga só entra na LIBERADAS depois de consertados os 4 altos.

## Perguntas ao Guilherme
1. **BOT1-D1:** 1999 (mini liga de transição). Manter o título do Mogoditshane com a nota (A, rec.) ou tratar a edição
   como não oficial pela D-10, sem título (B)? A prova nova é que em 2000 o país mandou o Notwane à Liga dos Campeões da
   CAF.
2. **BOT1-D2:** 2003/04 (tabela reportada). Classificação incompleta com BDF, Police e os dois da repescagem no fim (A,
   rec.), a ordem da página (B) ou como está (C)?

Detalhes, opções e provas estão nas entregas do grupo BOT1 no scratchpad da sessão (`RC6/achados_BOT1.csv`,
`RC6/decisoes_BOT1.md`, `RC6/fontes_BOT1.md`, `RC6/plano_BOT1.md`) e em `revisao/BOT1/`.

## Para a coleta África
A coleta pode seguir para a `sen-1`, mas antes deve consertar no código o que se repete:
- os rebaixados da repescagem e os rebaixados fora de campo (LBY1-001, BOT1-001) e os reintegrados (LBY1-002, BOT1-002).
  Na `bot-1` a Wikipédia fr ("Tableau d'honneur") dá a lista pronta;
- os cabeçalhos de data com intervalo ou texto em `rsssf_africa.data_com_texto` e `cabecalho_sem_dia` (BOT1-006);
- as tabelas "reportadas" ou do meio da temporada usadas como final (BOT1-003).

## Fontes
- RSSSF (páginas já baixadas pela coleta, para o texto e as notas): https://www.rsssf.org/tablesb/botschamp.html ,
  https://www.rsssf.org/tablesb/bots90.html , bots92, bots93, bots94, bots96, bots99, bots00, bots01, bots03, bots04, bots05,
  bots06, bots09, bots2010, bots2011, bots2012, bots2013, bots2014, bots2015, bots2016, bots2024, bots2025
- Soccerway: https://int.soccerway.com/botswana/premier-league-2013-2014/results/ (2010-2011 a 2025-2026)
- Wikipédia fr: https://fr.wikipedia.org/wiki/Championnat_du_Botswana_de_football_2004-2005 a
  https://fr.wikipedia.org/wiki/Championnat_du_Botswana_de_football_2025-2026
- Wikipédia en, temporadas: https://en.wikipedia.org/wiki/1992_Botswana_Premier_League , 1997, 1998, 1999 e
  https://en.wikipedia.org/wiki/2014%E2%80%9315_Botswana_Premier_League a 2025–26
- Wikipédia en, CAF: https://en.wikipedia.org/wiki/1981_African_Cup_of_Champions_Clubs a 1996 e
  https://en.wikipedia.org/wiki/2000_CAF_Champions_League a 2003
- Wikipédia en, clubes: https://en.wikipedia.org/wiki/Wonder_Sporting_Club , https://en.wikipedia.org/wiki/Botswana_Police_XI_SC ,
  https://en.wikipedia.org/wiki/Mochudi_Centre_Chiefs_SC , https://en.wikipedia.org/wiki/Security_Systems_F.C. ,
  https://en.wikipedia.org/wiki/Orapa_United_F.C. , https://en.wikipedia.org/wiki/Gilport_Lions_F.C.
- Wikipédia es, pt e de (listas de campeões, cópias da RSSSF): https://es.wikipedia.org/wiki/Liga_Premier_de_Botsuana
- Testados sem uso: transfermarkt (a busca acha os clubes, mas não a liga).
