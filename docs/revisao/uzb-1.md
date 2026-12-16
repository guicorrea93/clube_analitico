# Revisão: Campeonato Uzbeque (`uzb-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo UZB1. Achados com prefixo `UZB1` (30: 1 alto, 13 médios, 11 baixos,
5 `nao-e-erro`). Coleta Ásia, commit 8f85e2e7 (16/12). O pacote revisado é o desse commit, sem mudança depois.

**Resumo.**
- **Títulos e jogos:** os 35 campeões, vices e 3ºs batem com a Wikipédia ru (34) e com a tabela dos jogos do transfermarkt
  (2026). Dos 7.806 placares, 7.733 batem com duas fontes novas: a matriz de resultados da Wikipédia ru (1992-2026) e o
  calendário do transfermarkt (2007-2026).
- **Erros sérios:** 2005 tem dois rebaixados que ficaram na liga (UZB1-001, o "play-off" com hífen). Depois vêm 2001 com
  jogos trocados da RSSSF (UZB1-002), 85 datas erradas (UZB1-006 a 008, o defeito da tha-1, da mas-1 e da aus-1),
  rebaixados sem marca ou marcados a mais (UZB1-011 e 012), o Chirchiq FK juntado ao Kimyogar Chirchiq (UZB1-010) e os
  artilheiros de 2004 e 2005 (UZB1-013). A matriz ru tem os 89 jogos que faltam e fecha com a RSSSF (UZB1-014, decisão D2).
- **No ar:** nada. A `uzb-1` não está no banco local nem em `painel/dados/`, e não está no site
  (`https://clubeanalitico.pages.dev/dados/uzb-1.js` devolve a página inicial).

## Pacote (números da ficha)
- **Números:** 35 edições, 7.813 jogos (7.806 com placar), 22.360 gols (10.030 com autor), 41 clubes, 539 linhas de
  classificação, 551 de tabelas publicadas, 12 de artilheiros. Conferem com os CSVs.
- **Varredura de tela** adaptada ao pacote (`revisao/UZB1/varredura_pacote.py`, cópia da AUS1; saída `varredura.txt`).
  Nenhum clube contra ele mesmo, jogo repetido ou posição repetida. Avisos:
  - "mesmo mando repetido": 2000 Sogdiana x Bukhara (UZB1-003), 2001 quatro pares (UZB1-002), 2002 dois e 2005 um
    (UZB1-004);
  - "clube 2 jogos no mesmo dia": 1995 Neftchi (UZB1-022) e 2001 Akademiya e Neftchi (UZB1-002);
  - "V+E+D != jogos": 1997 Khorazm e Atlaschi (UZB1-015);
  - "pontos fora de ordem": 2018, que segue as tabelas dos grupos (D-74, UZB1-028, `nao-e-erro`);
  - "autor suspeito": 25 gols de "Ni", jogador do Neftchi que a RSSSF escreve assim (não é erro).
- **Nomes:** nenhum dos 41 colide com o banco nem com outro pacote (`revisao/UZB1/nomes.py`). País novo UZB; falta a
  bandeira (UZB1-023).

## A. Edições e títulos
- **Campeões, vices e 3ºs, 35/35:** Wikipédia ru, lista "Все победители и призёры" (1992 a 2025, 34/34); 2026 pela tabela
  dos 240 jogos do transfermarkt (Neftchi 65, saldo +40; Pakhtakor 65, +24; Navbahor 61). Saída em
  `revisao/UZB1/campeoes.txt` (UZB1-026, `nao-e-erro`).
- **1992:** título dividido (Pakhtakor e Neftchi, 51 pontos), vice vazio. A ru confirma: "победителями стали сразу 2
  клуба ... Серебряные медали не вручались" (D-07).
- **Pontos por vitória:** 2 de 1992 a 1994 e 3 de 1995 em diante: certo (as tabelas da ru fecham assim).
- **2018:** a classificação pelas tabelas dos dois grupos da segunda fase (20 jogos: os 10 da primeira fase entre os 6 e
  os 10 da segunda) é a que a ru publica, "с учётом золотых очков". É a D-74 (UZB1-028, `nao-e-erro`).

## B. Classificação
- **Amostra:** as tabelas finais da Wikipédia ru de 1992 a 2025 (522 linhas; a de 2026 só tem 11 rodadas): 490 iguais à
  do pacote (`revisao/UZB1/comparar_ru.txt`). E a tabela refeita dos jogos do transfermarkt de 2007 a 2026 (294 linhas):
  264 iguais (`tabela_tm.txt`; as 30 diferentes são erros do transfermarkt). As diferenças com a ru:
  - 13 linhas de ordem entre empatados em 2000, 2001, 2002, 2011, 2013 e 2017 (UZB1-017, baixa, sem regra clara);
  - 1997 Atlaschi e Khorazm (UZB1-015);
  - 1994 e 2002, um jogo cada que a ru dá diferente da RSSSF (UZB1-016, sem 3ª fonte);
  - 2014, 2015, 2016, 2019 e 2022: erros da ru (o transfermarkt fica com o pacote).
- **UZB1-001 (alta) 2005:** Shurtan Guzar e Sogdiana estão marcados como rebaixados, mas jogaram a repescagem e ficaram:
  "Remained in Oliy Liga" (RSSSF), e os dois estão em 2006. O leitor tira a marca quando a linha diz "playoff", e em 2005 a
  RSSSF escreve "play-off".
- **UZB1-011 (média) readmitidos marcados:** 2001 Surkhon (voltou em 2002 no lugar do Academia, "presumably as the best
  relegated club") e 2004 Samarqand-Dinamo (jogou 2005). Pela D-18 d: sem marca, com nota (como a MAS1-004).
- **UZB1-012 (média, herdado de THA1-015 e MAS1-003) rebaixados sem marca:**
  - 2021 Mash'al Mubarek, 2022 Lokomotiv Tashkent, 2024 Olympic Tashkent e Metallurg Bekabad: "Relegation Playoff" na RSSSF
    e fora no ano seguinte;
  - 2004 Surkhon (12º, depois na 2ª divisão com "[-]");
  - 2017 Mash'al (licença negada; a ru diz "Выбывание").
  - Lista de entradas e saídas: `revisao/UZB1/rebaixados.txt`.
- **UZB1-018 (baixa, herdado de THA1-016 e MAS1-013) saídas e readmissões sem nota:**
  - 1996 Mash'al; 2001 Akademiya; 2003 Kokand e Dustlik (excluídos por dívida); 2007 Traktor e To'palang (desistiram);
    2017 Obod (desistiu na rodada 23);
  - readmitidos sem nota: 2007 Metallurg, 2008 Bukhara, 2011 Qizilqum;
  - anos sem queda (1999, 2014): falta a nota.
- **UZB1-019 (baixa, herdado de THA1-017 e AUS1-010) punições sem motivo:** 2004 Surkhon e Bukhara -3 (taxa de participação
  não paga, RSSSF); 2016 Shurtan -3 (nenhuma fonte diz o motivo). As três estão certas.
- **Tabelas da Wikipédia lidas errado (AUS1-002, MAS1-002):** não herdado. As 35 classificações vêm da RSSSF.
- **D-02 (AUS1-001):** não se aplica. A liga nunca teve fase final; 2018 segue a D-74.

## C. Jogos
- **Amostra por década** (placares do pacote conferidos com a matriz ru e o transfermarkt; `revisao/UZB1/amostra.txt`):
  - 1990s: 1.949 de 1.950;
  - 2000s: 2.455 de 2.469;
  - 2010s: 1.939 de 1.997;
  - 2020s: 1.390 de 1.390.
  - O resto são os achados abaixo, o 0:0 provisório do transfermarkt em 2016 e erros da ru.
- **transfermarkt** (fonte nova, 2007 a 2026; `comparar_tm.txt`): 4.053 jogos casados, 3.919 iguais em placar e data. Nenhum
  mando diferente.
- **Correções da coleta (amostra de 11):** todas confirmadas (`explicacoes.py`):
  - o "0.2" de 2001 (ru 0:2);
  - os 4 placares da RSSSF de 2009 (ru e transfermarkt);
  - os 4 mandos de 2017 e 2019 (transfermarkt);
  - 2 dos 4 placares da Wikipédia em 2011. Os outros 2 são o UZB1-008.
- **UZB1-002 (média) 2001:** a tabela refeita dos jogos do pacote fecha com a da RSSSF em só 4 de 18 clubes. A matriz ru
  fecha em 17 e mostra os erros da página da RSSSF (`caso2001.txt`):
  - rodada 2 "Angren 0-2 Navbahor" repete a rodada 1;
  - rodada 10 "Pakhtakor 3-1 Navbahor" é Traktor 3-1 Navbahor (o Pakhtakor tem jogo adiado na mesma rodada);
  - rodada 34 "Dustlik 3-4 Neftchi" é Dustlik 3-4 Nasaf;
  - rodada 26: Zarafshon 2-3 Kimyogar, e não 3-2;
  - mais 2 jogos sem par e 15 que faltam.
- **UZB1-003 (média) 2000:** a rodada 26 "Sogdiana 3-2 Bukhoro" é Sogdiana 3-2 Zarafshon. Prova: a matriz ru, e o gol de
  Kasymov, que é do Zarafshon. O pacote fica com três Sogdiana x Bukhara.
- **UZB1-004 (média, herdado de THA1-006 e AUS1-031) mando da RSSSF:** 3 jogos com o mando invertido (2002 Zarafshon 0-6
  Pakhtakor, 2002 Kokand 2-1 Qizilqum, 2005 Metallurg 0-2 Mash'al). A matriz ru dá o outro mando com o mesmo placar.
- **UZB1-005 (média):**
  - 2011 Qizilqum 1-4 Bunyodkor (o pacote tem 1-3): transfermarkt, matriz ru e a tabela da RSSSF;
  - 2012 Bukhara 2-0 Andijon (o pacote tem 1-0): transfermarkt, lista ru e a tabela da RSSSF.
  - O pacote ficou com o ogol e a Wikipédia en. Com a correção, os jogos fecham com a classificação.
- **UZB1-006 (média, herdado de THA1-009 e MAS1-007):** 74 datas do ogol contra a RSSSF e o transfermarkt, que concordam
  entre si (`datas_erradas.txt`, parte A):
  - 2020: 47 jogos, com o ogol pondo o 1º dia da rodada em todos;
  - 2018: 10; 2010: 4; 2019: 4;
  - 2025: 4, um deles em 30/12, fora da temporada;
  - 2017: 3; 2016: 1; 2024: 1.
  - Em 4 deles a coleta trocou o placar do ogol pelo da RSSSF e deixou a data, que é de outro jogo.
- **UZB1-007 (média, herdado de AUS1-011):** em 2015, a coleta pôs a data da RSSSF em 7 jogos, mas o ogol, o
  transfermarkt e a ru concordam na outra.
- **UZB1-008 (média):** em 2011 (Bunyodkor x Metallurg) e 2019 (Nasaf x Kokand 1912), o ogol inverte o mando nos dois
  turnos. A coleta trocou os placares em vez do mando, e as datas ficaram trocadas.
- **UZB1-009 (média, herdado de RC5-129 e AUS1-032):** em 1997 e 1998, 28 rodadas com cabeçalho de 2 ou 3 dias ("[Mar
  18,19]") têm todos os jogos no 1º dia.
- **UZB1-014 (média, decisão UZB1-D2) jogos que faltam:** 3 em 1996, 64 em 1997, 1 em 1999, 10 em 2000 e 11 em 2001. Estão
  todos na matriz ru, sem data. Com eles, a tabela fecha com a RSSSF (`ru_matriz_tabela.txt`).
- **Jogos dados (item do recado):** certos (UZB1-029, `nao-e-erro`):
  - 1992, 1994 e 1995: 3-0 "awd" como na RSSSF ("3-0 [awarded]"), e as tabelas da RSSSF e da ru contam sem os gols
    (D-15);
  - 2017: os 7 do Obod sem placar ("awarded 0-0 loss"). O transfermarkt põe 3-0.
- **2018 (item do recado):** os 192 jogos (132 + 60) e as duas fases estão certos; as datas de 10 jogos da primeira fase
  estão no UZB1-006.
- **UZB1-020 (baixa, herdado de THA1-012):** a hora do ogol está no horário de Brasília em 3.046 jogos. A ru dá a hora
  local, 7 ou 8 horas depois.
- **UZB1-022 (baixa, limite da fonte):** em 1995, o Nurafshon 0-3 Neftchi dado está com a data de outro jogo do Neftchi.

## D. Gols e artilheiros
- **Conferidos:** as 12 linhas contra a lista "Top Scorers" da RSSSF e a caixa e a tabela "Бомбардиры" da ru. O
  transfermarkt confirma a ordem de 2022, 2025 e 2026.
  - Certos: 1992, 1993, 2006, 2007, 2008, 2022, 2023, 2025 e 2026.
- **UZB1-013 (média):**
  - 2004: Mirxoldirshoyev tem 31 gols (RSSSF e ru), não 29;
  - 2005: Anvar Soliyev tem 29, não 16. A soma separou "Soliyev" (13) de "Anvar Soliyev" (16).
- **UZB1-021 (baixa):** dá para pôr o artilheiro em mais três edições (D-75, RSSSF e ru):
  - 1995: Shatskikh, 26;
  - 2000: Irismetov, 45;
  - 2024: Ćeran, 13.
  - 2003 diverge (RSSSF 25, ru 26).

## E. Clubes
- **Conferidos:** os 41 cadastros, pelos `nomes_fonte`, pelos artigos dos clubes na ru e pelos nomes da RSSSF
  (`oez-names`).
- **Certos (UZB1-027, `nao-e-erro`):**
  - o "Paxtakor-79" de 1992 é o MHSK (ru: "1992 Пахтакор-79");
  - Kimyogar Olmaliq é separado do OKMK: extinto em 1994, e o AGMK foi fundado em 2004 "как преемник";
  - o Surkhon é o "Surxon-2011", um clube só desde 1968;
  - o Orol é o Turon Nukus;
  - Dustlik = Politotdel e Bunyodkor = Quruvchi.
- **UZB1-010 (média, decisão UZB1-D1 b):** "Kimyogar Chirchiq" junta dois clubes. A ru separa o Chirchiq FK (1988-1995, ex
  Selmashevets, 12º em 1992) e o Kimyogar Chirchiq (1953-2009, ex Khimik), que em 1992 jogava a Segunda Liga.
- **UZB1-024 (baixa, decisão UZB1-D1 a) Kokand x Kokand 1912:** separados pela refundação ("перестав существовать ... В 2012
  году он был возрождён"). As três fontes contam uma história só, e o nome "Qo'qon 1912" já é de 2002. A recomendação é
  deixar como está, com nota.
- **UZB1-025 (baixa, decisão UZB1-D1 c) Guliston 2000:** a RSSSF diz que o Yangiyer mudou para Guliston e trocou de nome;
  as Wikipédias en e ru contam o ano no Guliston. A recomendação é deixar como está, com nota.
- **Escudos:** o pacote não tem (agente 1, na carga). Bandeira: UZB1-023.

## F. Painel
- Não há telas: a `uzb-1` não está no site nem em `painel/dados/`. Quando entrar, conferir:
  - a classificação de 2005 e 2018;
  - as datas de 2020;
  - o Pódio do Kokand e do Chirchiq depois da UZB1-D1.

## Defeitos da mesma coleta (adendos da tha-1, mas-1 e aus-1)
- **Herdados, com casos na uzb-1:**
  - datas do ogol contra duas fontes: UZB1-006 e UZB1-007;
  - mando invertido: UZB1-004 (RSSSF) e UZB1-008 (ogol corrigido pelo placar);
  - hora de Brasília: UZB1-020;
  - rebaixados e saídas sem marca: UZB1-012 e UZB1-018;
  - punições sem motivo: UZB1-019;
  - cabeçalho de dois dias: UZB1-009.
- **Não herdados:**
  - a D-02 (não há fase final);
  - a tabela da Wikipédia sem colunas ou com pontos de outra época (todas vêm da RSSSF).
- **Novo e sistemático:** o "play-off" com hífen (UZB1-001). A coleta deve trocar a regra no código comum das ligas
  seguintes (chn-1).

## Perguntas ao Guilherme
1. **UZB1-D1** Identidade:
   - a) Kokand (1992-2003) e Kokand 1912 (2015-2026): separados, como está (A)?
   - b) separar o Chirchiq FK (1992-1995) do Kimyogar Chirchiq (2000-2001) (A)?
   - c) o Guliston de 2000 fica no Guliston, como está (A)?
   - d) Kimyogar Olmaliq separado do OKMK, como está (A)?
2. **UZB1-D2** Aceitar a matriz de resultados da Wikipédia ru para os 89 jogos que faltam (1996, 1997, 1999, 2000, 2001,
   sem data) e para consertar 2001? Recomendação: A, só onde a tabela fecha com a da RSSSF, com aviso (como a D-98).

Detalhes, opções e provas estão nas entregas do grupo UZB1 no scratchpad da sessão (`RC6/achados_UZB1.csv`,
`RC6/decisoes_UZB1.md`, `RC6/fontes_UZB1.md`, `RC6/plano_UZB1.md`) e em `revisao/UZB1/`.

## Fontes
- **Wikipédia ru:**
  - artigos de temporada: https://ru.wikipedia.org/wiki/Чемпионат_Узбекистана_по_футболу_1992 a ..._2026 (tabela, matriz,
    lista de jogos, artilheiros);
  - lista de campeões: https://ru.wikipedia.org/wiki/Чемпионат_Узбекистана_по_футболу ;
  - clubes: https://ru.wikipedia.org/wiki/Коканд_1912_(футбольный_клуб) , https://ru.wikipedia.org/wiki/Чирчик_(футбольный_клуб) ,
    https://ru.wikipedia.org/wiki/Кимёгар_(футбольный_клуб,_Чирчик) , https://ru.wikipedia.org/wiki/АГМК_(футбольный_клуб) ,
    https://ru.wikipedia.org/wiki/МХСК_(футбольный_клуб) , https://ru.wikipedia.org/wiki/Гулистан_(футбольный_клуб) .
- **transfermarkt:** https://www.transfermarkt.com/super-league/gesamtspielplan/wettbewerb/UZ1/saison_id/2019 (saison_id N =
  temporada N+1); artilheiros em .../torschuetzenliste/wettbewerb/UZ1/saison_id/2025 .
- **RSSSF** (páginas da coleta, para ler as notas): https://www.rsssf.org/tableso/oez99.html , oez00.html , oez01.html ,
  oez02.html , oez04.html , oez05.html , oez2017.html , oez2021.html , oez2022.html , oez2024.html , oez-names.html .
- **Wikipédia en** (artigo que a coleta baixou, lido para a fusão): https://en.wikipedia.org/wiki/FK_Guliston .
