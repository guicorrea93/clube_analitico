# Revisão: Campeonato Chinês, parte 1 (`chn-1`, 1994 a 2026)

Data: 16/12/2026 (primeira revisão). Revisor: grupo CHN1. Achados com prefixo `CHN1`: 22 no total, 19 abertos (1 alto,
8 médios, 10 baixos) e 3 `nao-e-erro`. Coleta Ásia, commit eaf5088a (16/12). O pacote revisado é o desse commit. A coleta
já mexe na árvore de trabalho para a parte 2 (1951 a 1993), mas as linhas de 1994 a 2026 estão iguais às do commit.

**Resumo.**
- **Títulos e jogos:** os 33 campeões e os 32 vices batem com a Wikipédia zh e com as tabelas do transfermarkt. 2003 está
  sem campeão e sem vice (D-31 A), como na zh. Os placares batem com duas fontes novas: o transfermarkt (6.110 jogos, com 3
  placares diferentes) e o Soccerway (430 jogos de 2002 a 2005).
- **Erros sérios:** em 2026 os pontos estão sem as punições da CFA de janeiro de 2026 em 9 clubes (CHN1-001, alto): o
  leitor da Wikipédia não lê `startpoints`. Depois vêm os defeitos herdados da tha-1, mas-1, aus-1 e uzb-1:
  - 9 mandos invertidos do ogol (CHN1-008). São os "pares com ida e volta trocadas" de 2005 e 2007, que o transfermarkt, a
    RSSSF e o Soccerway resolvem;
  - 17 datas erradas (CHN1-009);
  - 5 rebaixados sem marca e um marcado a mais (CHN1-002 e 003).
  - Há também o jogo que falta em 2002 (CHN1-010), um placar de 1997 (CHN1-011), a ordem de 2014 (CHN1-006) e 4
    artilheiros (CHN1-012).
- **No ar:** nada. A `chn-1` não está no banco local nem em `painel/dados/`, e não está no site
  (`https://clubeanalitico.pages.dev/dados/chn-1.js` devolve a página inicial).

## Pacote (números da ficha)
- **Números:** 33 edições, 6.891 jogos, 18.445 gols (4.930 com autor, de 2001 a 2010), 47 clubes, 496 linhas de
  classificação, 512 de tabelas publicadas e 12 linhas de artilheiros. Conferem com os CSVs do commit.
- **Varredura de tela** adaptada ao pacote (`revisao/CHN1/varredura_pacote.py`, cópia da UZB1; ela lê o pacote do commit
  pelo `pac.py`; saída `varredura.txt`). Não achou clube contra ele mesmo, jogo repetido nem posição repetida. Avisos:
  - "mesmo mando repetido": 2002 Beijing Chengfeng x Harbin Guoli (CHN1-010); 2005 Sichuan x Beijing Chengfeng (o 1º turno
    está com o mando do ogol; a RSSSF dá o Shanghai International em casa; CHN1-008); 2007 (2 pares) e 2011
    (CHN1-008);
  - "pontos fora de ordem": em 2026 (CHN1-001) e em 2021 (a 2ª fase, esperado);
  - "autor suspeito": "Min Jin"/"Min Jing", que é um nome mesmo (falso alarme da palavra "min").
- **Varredura nova** `dias_seguidos.py`: 9 clubes com dois jogos em dias seguidos (2008, 2022, 2024), todos datas erradas
  (CHN1-009).
- **Nomes:** nenhum dos 47 colide com os 10.392 clubes do banco nem com os outros pacotes. País novo CHN (China, AFC); falta
  a bandeira (CHN1-018).
- Defeitos dos adendos que a `chn-1` **não** herdou: a D-02 (só 2020 e 2021 têm fases, e as duas estão certas); o
  cabeçalho de dois dias (a RSSSF da China dá um dia por cabeçalho). O "playoff" sem hífen (UZB1-001) está no código
  (`importar.py`, linha ~433), mas nenhuma tabela da 1ª divisão chinesa usa "play-off": não há caso concreto.

## A. Edições e títulos
- **Campeões e vices, 33/33 e 32/32:**
  - 1994 a 1998 pelas tabelas da Wikipédia zh "中国足球甲级A组联赛"; 1999 a 2002 pelas páginas zh das temporadas;
  - 2004 a 2026 pela zh "中国足球超级联赛" (seção 历届冠军, com campeão, vice e 3º);
  - de 1994 a 2001 e de 2006 a 2026, também pelas tabelas finais do transfermarkt (CHN1-020).
- **2003 sem campeão:** certo. A zh diz "冠军空缺" (título vago), e a CFA não deu o título a outro clube. Sem vice e sem
  pódio pela D-31 A (o Shanghai International, 2º, não vira vice). Na mesma decisão de 18/02/2013 a CFA cassou os
  resultados de outros 3 clubes em 2003 e de 2 em 1999 (CHN1-007, decisão CHN1-D2).
- **2026 Dalian Yingbo campeão** com 52 pontos, empatado com o Chengdu Rongcheng: zh, en e transfermarkt dão o mesmo.
- **Pontos por vitória:** 2 em 1994 e 3 depois (zh: "1995年 改用三分制"). O transfermarkt conta 3 em 1994 e troca o 3º e o
  4º; o erro é dele.

## B. Classificação
- **Amostra:**
  - transfermarkt: 408 linhas de 27 temporadas, 363 iguais (`revisao/CHN1/tabela_tm.txt`);
  - ordem da Wikipédia en: 31 temporadas, 29 iguais (`ordem_wiki.txt`);
  - tabelas zh de 1994 a 1999, 2001 e 2003.
  - As diferenças:
    - 1994: o transfermarkt conta 3 pontos por vitória;
    - 2026: CHN1-001;
    - os placares de 1997, 1999 e 2001: CHN1-011;
    - empatados em 2009, 2015, 2016 e 2024: o transfermarkt erra, e a en confirma o pacote;
    - 2006: a en inverte o 12º e o 13º, e o confronto direto dá a ordem do pacote;
    - 2014: o pacote erra (CHN1-006).
- **CHN1-001 (alta) 2026 sem as punições:**
  - Pontos com punição: Beijing Guoan 50 (não 55), Shandong 47, Shanghai Port 45, Shanghai Shenhua 40, Zhejiang 37,
    Tianjin 31, Henan 28, Wuhan Three Towns 22 e Qingdao Hainiu 15. Fontes: Wikipédia en (`startpoints_X`, nota da CFA de
    29/01/2026) e transfermarkt.
  - A ordem está certa; os números, não.
  - `wiki.py` lê `adjust_points` e não lê `startpoints`. É o mesmo tipo de erro da MAS1-002 e da AUS1-002 (tabela da
    Wikipédia lida pela metade).
- **CHN1-006 (média) 2014:** Zhejiang e Changchun têm 32 pontos. Pelo confronto direto (2-3 e 1-1: Zhejiang 4 x 1), o
  Zhejiang é o 12º, como dizem a en e o transfermarkt. O pacote seguiu a ordem da RSSSF.
- **CHN1-002 (média, herdado de THA1-015 / AUS1-007 / UZB1-012) 5 rebaixados sem marca:**
  - 2000 Xiamen Blue Lions e Yanbian Funde: a RSSSF só tem a linha tracejada; a zh de 2001 diz "降级球队";
  - 2003 Bayi e Harbin Guoli: o "Relegated" está na tabela da classificação combinada 2002-2003;
  - 2021 Qingdao FC: perdeu a repescagem.
  - Os outros 47 marcados batem com a lista zh "歷屆降級或取消資格的球隊" e com a RSSSF, menos o 2020 (CHN1-003).
- **CHN1-003 (média) readmitidos (D-18 d):**
  - 2020 Cangzhou ("Shijiazhuang Ever Bright", 16º) está marcado, mas ficou na liga com a dissolução do Jiangsu (en 2021:
    "reprieved"). O `importar.py` marca o 16º de 2020 fixo.
  - Faltam as notas de "caiu em campo e ficou" em 2003 Chongqing (comprou o registro do Yunnan Hongta), 2019 Shenzhen,
    2021 Dalian Professional e 2024 Meizhou.
- **CHN1-004 (baixa, herdado de THA1-016 / AUS1-008) saídas sem nota:**
  - 2003 Yunnan Hongta; 2006 Shanghai United, fundido ao Shenhua;
  - 2012 Dalian Shide; 2019 Tianjin Tianhai; 2020 Jiangsu (o campeão);
  - 2021 Chongqing e Qingdao FC; 2022 Guangzhou City, Wuhan Yangtze River e Hebei;
  - 2023 Dalian Professional e Shenzhen; 2024 Cangzhou.
- **CHN1-005 (baixa, herdado de THA1-017 / AUS1-010) punições sem motivo:** os 8 ajustes estão certos (o transfermarkt
  confere 2009, 2013 e 2022), mas o texto diz "punição ou bônus". Os motivos:
  - 2004: abandono de campo em protesto contra a arbitragem;
  - 2009: uniforme errado e uma hora de atraso;
  - 2013: manipulação de 2003;
  - 2022: salários atrasados.
- **CHN1-016 (baixa) 2008 Wuhan:** a linha (16º, 0-0-30, 0-90) está certa, mas sem observação (regra do RSA1-006 e do
  AUS1-009).
- **2020 e 2021 (D-02, D-74):** certos.
  - 2020: a ordem das disputas de colocação, com os 20 jogos de cada clube somados e os pontos vazios (a zh também não dá
    pontos);
  - 2021: os grupos da 2ª fase, com 22 jogos; a repescagem fica fora (plano 2.2).

## C. Jogos
- **transfermarkt** (fonte nova; `revisao/CHN1/comparar_tm.txt`): 6.110 jogos casados (1994-2001 e 2006-2026; em 2020 só
  a 1ª fase), 6.006 iguais em placar, mando e data. Há 3 placares diferentes, 7 mandos e 96 datas. Nas datas, a RSSSF
  (3ª opinião, `datas3.txt`) fica com o pacote em 53 e contra ele em 13.
- **Soccerway** (fonte nova; `comparar_sw.txt`): 430 jogos do 2º turno de 2002 a 2005, 420 iguais.
- **Amostra por década** (jogos conferidos com fonte que a coleta não usou):
  - 1990s: 892 de 892;
  - 2000s: 1.694 de 1.997 (faltam os 1ºs turnos de 2002 a 2005);
  - 2010s: 2.400 de 2.400;
  - 2020s: 1.554 de 1.602 (falta a 2ª fase de 2020).
  - Ao todo, 6.540 dos 6.891 jogos.
- **CHN1-008 (média, herdado de THA1-007 / AUS1-031) 9 mandos invertidos do ogol:**
  - 2005: os 2 jogos Beijing Chengfeng x Wuhan;
  - 2007: Shandong x Shenhua e Zhejiang x Guangzhou City (11/03) e os 2 Dalian x Zhejiang;
  - 2009: os 2 Guangzhou City x Shandong;
  - 2011: Changchun x Henan.
  - Mais 1 só com a RSSSF contra o ogol: 2005-05-14 Sichuan x Beijing Chengfeng (o par fica com o mesmo mandante duas
    vezes).
  - A coleta registrou 2005 e 2007 como "placares diferentes RSSSF x ogol que nenhuma 3ª fonte resolve". Não são placares:
    o ogol inverteu os mandos, e a RSSSF, o transfermarkt e o Soccerway concordam. Em 2007, o 1-1 "de 11/04" é o jogo de
    04/11 (dia e mês trocados).
- **CHN1-009 (média, herdado de THA1-009 / MAS1-007 / AUS1-011 / UZB1-006) 17 datas contra duas fontes:**
  - 1996: 1 jogo;
  - 2005: 1 jogo;
  - 2007: 1 jogo;
  - 2008: 3 jogos (um deles deixa o par Guoan x Dalian em dias seguidos);
  - 2009, 2018 e 2022: 1 jogo em cada;
  - 2024: a rodada 24 inteira (7 jogos);
  - 2025: 1 jogo.
  - A regra do "dia seguinte" só olha a RSSSF.
- **CHN1-010 (média) 2002:**
  - Falta o 210º jogo, Shanghai Zhongyuan (Beijing Chengfeng) 0-1 Dalian Shide, de 15/09: a RSSSF escreve
    "Shanghai Zhongyuan H," com vírgula, e o Soccerway confirma o jogo.
  - O par com o Harbin Guoli está com o mesmo mandante duas vezes.
- **CHN1-011 (média) 1997 Yanbian x Bayi:** o pacote tem 3-1, da RSSSF. O ogol, o transfermarkt e a tabela zh (Yanbian
  22-22, Bayi 21-33) dão 2-0.
  - Os outros casos de placar estão certos: em 1999 o 4-1 do Tianjin fecha a tabela zh, e em 2001 o 2-0 do Guangzhou City
    também.
- **CHN1-014 (baixa) 1999:** 10 jogos sem data. O transfermarkt tem as datas (fonte única).
- **CHN1-013 (baixa, herdado de THA1-012):** 5.617 jogos com a hora de Brasília (08:35 = 19:35 em Pequim). 1998 e 1999 têm
  "00:00", e de 1994 a 1997 vêm 19:00, 20:00 e 21:00, que é o padrão do ogol.
- **CHN1-015 (baixa) observação dos jogos dados:**
  - 2004: "3-0 em campo" e "0-3 em campo", mas os jogos foram abandonados com 1-1 e 2-2;
  - 2022: três W.O. aparecem com "3-0 em campo";
  - 1997: a observação traz o texto de outro jogo.
- **Os pontos que a coleta pediu:**
  - 2008: o Wuhan certo (30 jogos 0-3; o transfermarkt também);
  - os pares de 2008 e 2023 que a coleta corrigiu: certos (o transfermarkt confirma);
  - 2005 e 2007: CHN1-008;
  - 2020 e 2021: certos;
  - 2003 sem campeão: certo.

## D. Gols e artilheiros
- **CHN1-012 (média):** 4 das 12 linhas divergem da Wikipédia en e da zh:
  - 2001: Hao Haidong tem 16, e não 15;
  - 2002: Tiago e Li Jinyu têm 16. O pacote dá Li Jinyu com 14, sozinho; o "Tiago" está com dois nomes e falta o jogo do
    CHN1-010;
  - 2005: Jelić tem 21, e não 20;
  - 2009: Barcos marcou pelos dois clubes, e não só pelo Shenzhen.
- **Batem com a en ou a zh:** 2003, 2004, 2006, 2007, 2009 (Ramírez) e 2010.
- **Pela D-75:** 2008 e de 2011 a 2026 só a lista zh dos 金靴 (fonte única). O transfermarkt tem a lista de cada temporada
  (não conferida).
- **Gols com autor:** nunca passam do placar (varredura).

## E. Clubes
- **Conferidos (CHN1-021):** os 47 cadastros, pelos `nomes_fonte`, pelos artigos en que a coleta baixou e pela zh.
- **Linhagens certas pela D-29 a:**
  - Beijing Chengfeng: o clube que se mudou de Xangai a Xi'an, Guiyang e Pequim;
  - Chongqing Liangjiang: comprou o registro do Yunnan Hongta em 2003/04 e seguiu como Chongqing (D-29 a 4);
  - os três Dalian separados: Shide até 2012; Professional de 2009 (zh); Yingbo de 24/12/2021 (zh);
  - Shenhua ≠ Port; Shenzhen FC ≠ Peng City; Tianjin Teda = Jinmen Tiger; Shanghai United separado do Shenhua (fusão de
    2007); Cangzhou = Shijiazhuang.
  - Nada se parece com o Pas Hamedan ou com a D-90 (venda só da vaga).
- **CHN1-019 (decisão CHN1-D1) Guangzhou City:** mudou de dono junto com a cidade em 2011 (Mazamba, depois R&F). A zh dá a
  fundação em 1986 e conta a história junta. A recomendação é manter um clube só.
- **CHN1-017 (baixa) cidade de cada época:** falta a cidade de cada época (D-29 a 1). O Harbin Guoli aparece em Harbin, mas
  as 3 temporadas foram em Xi'an.
- **Escudos:** o pacote não tem (agente 1, na carga). Bandeira: CHN1-018.

## F. Painel
- Não há telas: a `chn-1` não está no site nem em `painel/dados/`. Quando entrar, conferir:
  - a classificação de 2026 depois do CHN1-001;
  - 2003 sem vice no Pódio;
  - 2020 (classificação sem pontos).

## Perguntas ao Guilherme
1. **CHN1-D1** O Guangzhou City (R&F, 2011-2022) é o Shenyang / Changsha Ginde (1986-2010)? Recomendação: A, um clube só.
   Foi a compra do clube inteiro, com o registro, e a zh dá a fundação em 1986. É diferente da D-90.
2. **CHN1-D2** Os clubes com os resultados cassados pela CFA em 18/02/2013 (1999: Shenyang Haishi e Guangzhou Songri; 2003:
   Shenhua, Sichuan, Tianjin e Shaanxi Guoli) ficam como? Recomendação: A, manter as posições, com a nota.

Detalhes, opções e provas estão nas entregas do grupo CHN1 no scratchpad da sessão (`RC6/achados_CHN1.csv`,
`RC6/decisoes_CHN1.md`, `RC6/fontes_CHN1.md`, `RC6/plano_CHN1.md`) e em `revisao/CHN1/`.

## Fontes
- **transfermarkt:** https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023 e
  https://www.transfermarkt.com/chinese-super-league/tabelle/wettbewerb/CSL/saison_id/2023 (saison_id N = temporada N+1).
- **Soccerway:** https://int.soccerway.com/china/super-league-2002/results/ (2002 a 2005, 2011, 2024, 2025).
- **Wikipédia zh:** https://zh.wikipedia.org/wiki/中国足球超级联赛 , https://zh.wikipedia.org/wiki/中国足球甲级A组联赛 ,
  https://zh.wikipedia.org/wiki/1999年中国足球甲A联赛 , https://zh.wikipedia.org/wiki/2001年中国足球甲级A组联赛 ,
  https://zh.wikipedia.org/wiki/2003年中国足球甲A联赛 , https://zh.wikipedia.org/wiki/广州城足球俱乐部 .
- **Wikipédia en** (artigos que a coleta baixou, lidos para o que ela não usou: startpoints, notas, repescagens,
  artilheiros): https://en.wikipedia.org/wiki/2026_Chinese_Super_League , https://en.wikipedia.org/wiki/2021_Chinese_Super_League ,
  https://en.wikipedia.org/wiki/2014_Chinese_Super_League .
- **RSSSF** (páginas da coleta, para ler as notas): https://www.rsssf.org/tablesc/china02.html , https://www.rsssf.org/tablesc/china03.html ,
  https://www.rsssf.org/tablesc/china04.html , https://www.rsssf.org/tablesc/china07.html , https://www.rsssf.org/tablesc/china2024.html .
