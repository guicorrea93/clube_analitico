# Pedidos da coleta África

Recados do agente de coleta da África (países da CAF) para o agente 1 (banco e painel) e para o agente de revisão, e as
respostas deles. Guia do agente: `coleta/comum-africa/COMECE-AQUI.md`.

Cada competição terminada ganha, no fim deste arquivo, uma seção "Recado de fim de coleta — <slug> — <data>" com os 8
itens da seção 10 de `docs/agentes-internacionais-COMECE-AQUI.md`.

## Recado de fim de coleta — egy-1 — 23/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `egy-1` (Campeonato Egípcio, Egyptian Premier League), 73 edições de 1948/49 a 2025/26; 11.574
   jogos (6.408 da RSSSF, 5.166 do ogol; 11 decididos fora de campo, 1 interrompido); 24.475 gols, 3.068 com autor (13%:
   a RSSSF só traz autores de 1998/99 a 2006/07); 0 cartões; 74 clubes, todos novos; artilheiros de 58 edições
   (Wikipédia). Fontes: RSSSF (páginas por temporada), ogol (calendários de 1964/65 em diante), Wikipédia em inglês (lista
   de campeões e de artilheiros, tabela de cada temporada). A ESPN não tem a liga egípcia.
2. **Commits:** 06635c8 (23/11; sem push).
3. **Teste de carga:** `egy-1: 73 edições, 11574 jogos, 74 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `egy-1`; país novo **EGY (Egito, CAF)**, criado pelo `competicao.json` (o Egito foi às Copas de 1934, 1990 e
     2018; conferir se a bandeira já existe);
   - **6 edições sem campeão** (temporadas não terminadas: 1954/55, 1971/72, 1973/74, 1989/90, 2011/12, 2012/13), com
     `formato` "temporada não terminada" e o motivo na observação; 1954/55, 1971/72 e 1973/74 não têm jogos nem tabela;
   - **10 edições "sem jogos (só a tabela final)"** (1949/50 a 1961/62) e **5 com "jogos incompletos"** (1948/49, 1957/58,
     1962/63, 1963/64, 1975/76: a tabela e só a final ou o desempate do título);
   - pontos por vitória mudam: 2 até 1985/86, 3 de 1986/87 a 1989/90, 2 de 1990/91 a 1993/94, 3 desde 1994/95;
   - classificação com mais de uma tabela (1957/58, 1962/63, 1963/64, 1975/76, 2012/13, 2013/14, 2024/25, 2025/26): os do
     grupo do título (ou da final) primeiro, com os números dessa fase; em 1962/63 e 2013/14 as 4 primeiras linhas têm só os
     3 jogos do quadrangular final;
   - colunas vazias: `hora`, `cidade`, `publico`, cartões; `estadio` quase sempre vazio.
5. **Decisões tomadas:**
   - escopo: só a liga nacional (1948/49 em diante). O campeonato da U.I.S.S.E. (1913-1914) a federação não reconhece; a
     Liga do Cairo era regional (pesquisa pedida pelo Guilherme, registrada em `coleta/comum-africa/COMECE-AQUI.md`);
   - a temporada interrompida pela briga em Al-Ahly x Zamalek é a 1971/72 (jogo de 24/12/1971), e não a 1970/71 da RSSSF;
     a "2013" da RSSSF é a 2012/13;
   - divergência entre a tabela da RSSSF e os jogos: se a tabela da Wikipédia fecha com os jogos, a classificação usa os
     números dos jogos (erro de digitação da RSSSF, 8 edições); se confirma a RSSSF, o relatório aponta o jogo provável e
     nenhum placar é mudado;
   - jogos acrescentados à mão, com prova: Al-Ahly x Ismaily em 1990/91 (1-0) e 1993/94 (1-1), que faltam no ogol;
     Al-Masry 3-1 Al-Ahly (1/2/2012, Port Said), que o ogol marca como anulado e a tabela no abandono conta; os 9 jogos dos
     desempates de 1962/63 (tabela cruzada);
   - 2011/12: tirados 4 jogos 0-0 do ogol que nunca aconteceram (adiados) e o Zamalek x Ismaily interrompido fica sem valer;
   - nomes: hífen nos árabes; Al-Ahly puro; Al-Ittihad de Alexandria, Al-Ittihad de Suez, Al-Nasr do Cairo, El-Merreikh de
     Port Said; o mesmo clube com outro nome é um só (Farouk = Zamalek; Al-Assiouty = Pyramids; FC Masr = ZED; Future =
     Modern Sport; Ittihad Othman = Dina Farms; Al-Ma'aden = Goldy; Sawahel = Haras El-Hodoud; Itesalat = Telecom Egypt).
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - jogos de 1948/49 a 1963/64 (nenhuma fonte pública; as listas "Results Ahly" da RSSSF, só com os jogos do Al-Ahly e
     sem mando, ficaram de fora). Fonte que resolveria: o site do Dr. Tarek Said (drtareksaid.net, arquivado);
   - autores dos gols de 2007/08 em diante e cartões (o ogol tem, jogo a jogo, na página de cada partida);
   - 1992/93: um El-Merreikh x El-Minya que só a tabela da RSSSF conta (derrota para os dois).
7. **Onde a revisão deve olhar primeiro:** 1974/75 (a RSSSF troca Plastic e Suez); 1965/66 (o "Suez Club" do ogol é o
   Ittihad Suez só nesse ano); 2011/12 (correções do ogol); 1977/78, 1979/80, 1980/81, 1991/92 (Damanhour 0-0 Zamalek do
   ogol; a RSSSF e a Wikipédia indicam 1-2) e 2010/11 (divergências de 1 gol sem decisão); identidade do "Sohag" (2000/01 e
   2001/02 entraram como um clube só) e do Al-Shourta de 1975/76 (entrou como Ittihad El-Shorta).
8. **Próxima competição:** `mar-1` (Marrocos), depois da decisão do Guilherme sobre a era colonial.

## Recado de fim de coleta — mar-1 — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `mar-1` (Campeonato Marroquino, hoje Botola Pro), 110 edições de 1915/16 a 2025/26; 11.736 jogos
   (11.016 da RSSSF, 720 do ogol; 13 decididos fora de campo, 11 vitórias sem placar conhecido, 19 anulados, 3 interrompidos);
   25.105 gols, só 18 com autor (a RSSSF do Marrocos quase não traz autores); 0 cartões; 100 clubes, todos novos; artilheiros
   de 69 edições (Wikipédia). Fontes: RSSSF (páginas por temporada e tabelas de confrontos), ogol (2004/05 em diante),
   Wikipédia em inglês (lista de campeões com vice e artilheiro; tabela de cada temporada desde 2002/03). A ESPN não tem a
   liga marroquina.
2. **Commits:** 820bf5f (24/11; sem push).
3. **Teste de carga:** `mar-1: 110 edições, 11736 jogos, 100 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `mar-1`; país novo **MAR (Marrocos, CAF)**, criado pelo `competicao.json` (o Marrocos foi a várias Copas:
     conferir se a bandeira já existe);
   - **sistema de pontos 3-2-1** (vitória 3, empate 2, derrota 1) de 1933/34 a 1994/95; 3-1-0 desde 1995/96. O
     `edicoes.csv` só tem `pontos_vitoria` (3 nos dois casos): o sistema vai na `observacao` da edição, e o `ajuste_pontos` da
     classificação já usa o 3-2-1. Se o painel recalcula pontos por vitória e empate, vai errar nesses anos;
   - **40 edições "sem jogos"**: só o campeão (9 anos coloniais sem página), só o campeão e o vice (1970/71, 1973/74,
     1981/82), só a classificação incompleta (1915/16, 1949/50 a 1953/54, 1993/94; posição e às vezes jogos e pontos, com as
     colunas vazias) ou só a tabela final (a maioria de 1968/69 a 1994/95);
   - **14 edições com "jogos incompletos"** (era colonial: resultados conhecidos das ligas regionais e o mata-mata nacional);
   - jogos das tabelas de confrontos (1956/57 a 1967/68, 1980/81, 1989/90, 1990/91) **sem data e sem rodada**;
   - 1942/43 sem campeão (temporada não terminada); 1986/87: dois grupos e fase final (os 8 da fase final em cima).
5. **Decisões tomadas:**
   - escopo: entra a era colonial (1915/16 a 1954/55), porque a federação marroquina conta esses títulos (pesquisa pedida
     pelo Guilherme; o Guilherme aprovou em 24/11); fora a "Ligue libre" (liga paralela, 1946-1956) e 1955/56 (sem
     competição);
   - 1946/47: campeão USA Casablanca (página da temporada e Wikipédia); a lista de campeões da RSSSF põe a US Marocaine,
     3ª colocada (erro da lista);
   - 1959/60: os jogos do Hassania Agadir ficam anulados (desistiu depois do terremoto de Agadir; a tabela não os conta);
   - "A bt B" vira vitória sem placar (como no `ven-1`); "drw" (empate sem placar, 2 jogos de 1933/34) fica de fora;
   - nomes: Racing Casablanca = Racing AC = ADM Casablanca (como a RSSSF conta os títulos); US Casablanca = USA Casablanca;
     AS Salé = SA Salé = Sporting Salé; JS Massira = Forces Auxiliaires (mudou de Ben Slimane para El Ayoun, segundo a página
     de 1994/95); Olympique Casablanca (colonial) e Olympique de Casablanca (campeão de 1993/94) são clubes diferentes.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - jogos de 1968/69 a 1994/95 (fora 1980/81, 1989/90, 1990/91): a RSSSF só tem a tabela e o ogol só tem jogos de 2004/05
     em diante;
   - era colonial: 9 anos sem página e jogos incompletos nos outros. Fonte que resolveria: jornais da época (Le Petit
     Marocain, La Vigie Marocaine) na Gallica (BnF);
   - autores dos gols e cartões (o ogol tem, jogo a jogo, de 2004/05 em diante).
7. **Onde a revisão deve olhar primeiro:** as tabelas de confrontos (1956/57 a 1967/68, 1980/81, 1989/90): a ligação de
   cada linha da matriz ao clube é pela campanha, e vários resultados não batem com a tabela final da página (vitória e
   empate trocados com os mesmos gols); 1946/47 (campeão); 1959/60 (desempate e jogos anulados); 1999/00, 2003/04, 2008/09
   e 2010/11 (a Wikipédia confirma a tabela da RSSSF, e o relatório aponta o jogo provável); as fusões de clubes do item 5.
8. **Próxima competição:** `tun-1` (Tunísia), depois da decisão do Guilherme sobre a era colonial.

## Recado de fim de coleta — tun-1 — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `tun-1` (Campeonato Tunisiano, hoje Ligue Professionnelle 1), 109 edições de 1907 a 2025/26;
   8.092 jogos (7.852 da RSSSF, 240 do ogol; 39 decididos fora de campo com placar, 7 vitórias sem placar conhecido ou W.O.,
   5 abandonados, 1 não jogado); 17.062 gols, 771 com autor (quase só 2004/05 e 2010/11); 0 cartões; 74 clubes, todos novos;
   artilheiros de 71 edições (Wikipédia). Fontes: RSSSF (páginas por temporada, tabelas de confrontos e a lista de tabelas
   finais `tunhist.html`), ogol (base de 2025/26; conferência, rodada e data desde 2005/06), Wikipédia em inglês (listas de
   campeões e artilheiros, tabela e notas de cada temporada). A ESPN não tem a liga tunisiana.
2. **Commits:** 786998d (24/11; sem push; junto, o `edicoes.csv` do `mar-1` com os pontos por empate e derrota).
3. **Teste de carga:** `tun-1: 109 edições, 8092 jogos, 74 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `tun-1`; país novo **TUN (Tunísia, CAF)**, criado pelo `competicao.json` (a Tunísia foi a várias Copas:
     conferir se a bandeira já existe);
   - **quatro sistemas de pontos:** 3-2-1 (vitória, empate, derrota) até 1985/86, 4-2-1 de 1986/87 a 1991/92, 2-1-0 de
     1992/93 a 1994/95, 3-1-0 desde 1995/96, nas colunas `pontos_vitoria`, `pontos_empate` e `pontos_derrota` do
     `edicoes.csv` (recado do agente 1 de 24/11; vazias = 1 e 0). O mesmo commit preenche o `mar-1` (3-2-1 até 1994/95;
     só o `edicoes.csv` muda);
   - **55 edições "sem jogos"**: só o campeão (28: era colonial sem página e anos sem jogos na RSSSF) ou só a tabela final
     (27, de 1955/56 a 1995/96 fora os anos da tabela de confrontos);
   - **9 edições com "jogos incompletos"** (era colonial: só a final ou o mata-mata; 1949/50, só os resultados conhecidos);
   - jogos das tabelas de confrontos (1968/69, 1970/71, 1977/78, 1980/81, 1982/83, 1987/88 a 1995/96) **sem data e sem
     rodada**;
   - 1951/52 sem campeão (abandonado em janeiro de 1952; a tabela é a do abandono);
   - anos com 1ª fase em dois grupos e fase final (1998/99, 2012/13, 2016/17, 2021/22 a 2023/24): a fase final dá as
     primeiras posições; em 2012/13 e 2021/22 os jogos de classificação ("Seventh Place Match"...) dão a ordem do meio.
5. **Decisões tomadas:**
   - escopo: entra a era colonial, desde 1907 (USFSA até 1920/21, Liga da Tunísia de 1921/22 a 1954/55), porque a contagem
     oficial usada na Tunísia inclui esses títulos (o "34º título" do Espérance em 2024/25 e o "14º" do Club Africain em
     2025/26 só fecham com eles); o Guilherme autorizou decidir pela pesquisa (24/11). Fora os anos sem competição (1909/10,
     guerras mundiais, 1942/43, 1943/44);
   - 1909/10: a Wikipédia dá um título ao Racing Club de Tunis; a RSSSF diz que não houve campeonato: fica de fora;
   - resultados dados fora de campo com o placar oficial e o de campo na observação: 2006/07 (CS Hammam-Lif 2-0 US
     Monastir, jogador irregular) e três em 2025/26 (notas da Wikipédia; um deles, US Monastir x CS Sfaxien, o ogol traz sem
     placar, "DA"); células "awd" das tabelas de confrontos (4 jogos) entram como W.O., pela nota da página;
   - rebaixamentos fora da tabela: 2012/13 (ES Zarzis, jogo de 13º lugar), 2019/20 (CS Hammam-Lif nos "Barrages"; CS Chebba
     excluído), 2021/22 (o CAS manteve o CS Chebba; caíram ES Zarzis e CS Hammam-Lif no desempate do 16º lugar), 2023/24 (AS
     Marsa, desempate do rebaixamento);
   - nomes: Railway Sports de Sfax (colonial) = Sfax Railways Sports; US Ferryville = USM Bourguiba; Olympique Tunis = US
     Musulmane Olympique (mudou de nome em 1957); "ES" de 1949/50 = Espérance de Tunis.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - jogos de 1955/56 a 1995/96 fora os anos da tabela de confrontos: a RSSSF só tem a tabela e o ogol só tem jogos de
     2005/06 em diante;
   - era colonial: só 9 anos com jogos (a final ou o mata-mata). Fonte que resolveria: jornais da época (La Dépêche
     tunisienne, Le Petit Matin) na Gallica (BnF);
   - autores dos gols e cartões (o ogol tem, jogo a jogo, de 2005/06 em diante).
7. **Onde a revisão deve olhar primeiro:** as tabelas de confrontos que não fecham com a tabela final da página (um par de
   jogos em 1968/69, 1977/78, 1980/81, 1982/83, 1987/88 a 1990/91 e 1993/94; 1994/95 em 13 dos 14 clubes, erro da própria
   página); a ordem final de 2012/13 e 2021/22 (`ORDEM_FINAL`) e os rebaixamentos do item 5 (`SITUACAO_FIXA`); a ligação
   das linhas das matrizes com nomes aos clubes.
8. **Próxima competição:** `alg-1` (Argélia), depois da decisão do Guilherme sobre o escopo (era colonial).

## Recado de fim de coleta — alg-1 — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `alg-1` (Campeonato Argelino, hoje Ligue Professionnelle 1), 64 edições de 1962/63 a 2025/26;
   15.210 jogos, todos da RSSSF (110 decididos fora de campo, 7 não jogados, 5 abandonados); 33.855 gols, 3.829 com autor
   (quase só de 1997/98 a 2005/06); 0 cartões; 81 clubes, todos novos; artilheiros de 58 edições (Wikipédia). Fontes:
   RSSSF (página de cada temporada), ogol (1985/86 em diante: data, rodada e conferência; repete os placares da RSSSF),
   Wikipédia em inglês (lista de campeões com vice e artilheiro; tabela de toda temporada). A ESPN não tem a liga argelina.
2. **Commits:** b09bbaa (24/11; sem push).
3. **Teste de carga:** `alg-1: 64 edições, 15210 jogos, 81 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `alg-1`; país novo **ALG (Argélia, CAF)**, criado pelo `competicao.json` (a Argélia foi a várias Copas:
     conferir se a bandeira já existe);
   - **três sistemas de pontos**, nas colunas `pontos_vitoria`, `pontos_empate` e `pontos_derrota` do `edicoes.csv`:
     3-2-1 (vitória, empate, derrota) até 1985/86, 2-1-0 de 1986/87 a 1994/95, 3-1-0 desde 1995/96;
   - **1962/63 e 1963/64 com "jogos incompletos"** (ligas regionais de Argel, Orã e Constantine e a fase final); os quatro
     primeiros vêm da fase final;
   - **2019/20 "temporada interrompida (Covid-19)"**: campeão CR Belouizdad (declarado pela federação), sem rebaixamento;
   - 1997/98 e 1998/99: dois grupos e final (o campeão e o vice em cima, os outros pela posição no grupo).
5. **Decisões tomadas:**
   - escopo: só desde a independência (1962/63), como a RSSSF ("64 títulos; desde a independência"), a Wikipédia e a
     contagem dos clubes; a era colonial fica de fora (só ligas regionais; o Guilherme aprovou em 24/11);
   - nomes: o nome atual com a sigla francesa; os da reforma esportiva de 1977 a 1989 e os antigos são o mesmo clube (MP
     Alger = MC Alger; JE Tizi Ouzou e JS Kawkabi = JS Kabylie; EP Sétif e WR Sétif = ES Sétif; CM Belcourt = CR Belouizdad;
     NAR Alger e RS Kouba = RC Kouba; ASTO El Asnam, DNC Asnam, Chlef SO e AS Orléansville = ASO Chlef...); o USM Annaba
     até 1979 é o Hamra Annaba (o atual USM Annaba é de 1983); DNC Alger = OC Alger = JH Djazaïr;
   - placar só muda com outra fonte: dois jogos de 2025/26 pelo ogol (as tabelas da RSSSF e da Wikipédia só fecham com
     eles); cópias de rodada descartadas (1972/73) ou com os jogos verdadeiros faltando (1974/75 rodada 4, 1975/76
     rodada 18); "US Constantine" de 1996/97 = US Chaouia (erro de digitação);
   - 1997/98: ninguém caiu (a liga passou a dois grupos de 14), apesar dos desempates de rebaixamento.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - placares certos dos jogos que não fecham com a tabela de 1964/65 a 1998/99 (a lista de jogos da RSSSF erra em vários
     clubes por ano; o ogol copia a RSSSF). Fonte que resolveria: jornais argelinos da época (El Moudjahid) ou o arquivo
     da federação;
   - os jogos verdadeiros das rodadas copiadas (1974/75, 1975/76) e a 1ª fase regional de 1962/63;
   - autores dos gols fora de 1997/98 a 2005/06, e cartões.
7. **Onde a revisão deve olhar primeiro:** as divergências jogo x tabela de 1964/65 a 1998/99 (jogo provável no
   relatório `docs/coleta/alg-1.md`); os pares com o mando provavelmente trocado (o mesmo mandante x visitante duas vezes
   na temporada); a identidade dos clubes da reforma de 1977 (DNC Alger, WKF Collo, USM Aïn Beïda/ISM); 2009/10 (CA Bordj
   Bou Arréridj x MC Alger, "derrota para os dois", sem placar).
8. **Próxima competição:** `rsa-1` (África do Sul), depois da decisão do Guilherme sobre o escopo (NFL, NPSL, NSL, PSL e
   as ligas paralelas do apartheid).

## Recado de fim de coleta — rsa-1 — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `rsa-1` (Campeonato Sul-Africano: NPSL, NSL e Premier Soccer League), 55 edições de 1971 a
   2025/26; 8.108 jogos (7.868 da RSSSF, 240 do ogol; 8 decididos fora de campo, 31 não jogados ou anulados, 20
   abandonados); 18.432 gols, 4.721 com autor (sobretudo de 2002/03 a 2013/14); 0 cartões; 89 clubes, todos novos.
   Fontes: RSSSF (página de cada ano), ogol (jogos de 2005/06 em diante: base de 2025/26; data, rodada e conferência nos
   outros), Wikipédia em inglês (tabela de 48 temporadas). A ESPN não tem a liga.
2. **Commits:** b755594 (24/11; sem push).
3. **Teste de carga:** `rsa-1: 55 edições, 8108 jogos, 89 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `rsa-1`; país novo **RSA (África do Sul, CAF)**, criado pelo `competicao.json` (a África do Sul foi a
     várias Copas e sediou a de 2010: conferir se a bandeira já existe);
   - **temporadas no ano civil até 1995** ("1971" ... "1995") e no formato "1996/97" depois;
   - **dois sistemas de pontos**: 2-1-0 (vitória, empate, derrota) até 1994 e 3-1-0 desde 1995 (o `edicoes.csv` já diz;
     empate 1 e derrota 0 nos dois, então as colunas novas ficam vazias);
   - **22 edições "sem jogos"**: só a tabela final (18, de 1971 a 1995) ou só o campeão (1972, 1973, 1975 e 1977);
   - **4 edições com "jogos incompletos"** (1987, 1992, 1993 e 1996/97: só os jogos que a página traz);
   - 2024/25: o Royal AM foi excluído e os resultados dele anulados.
5. **Decisões tomadas:**
   - escopo: a linha NPSL (1971-1984), NSL (1985-1995) e PSL (desde 1996/97), como a RSSSF e a imprensa contam; fora as
     ligas separadas por raça do apartheid (NFL dos brancos, SASL/FPL), a NPSL paralela depois de 1985 e o torneio de
     transição de 1996 (o Guilherme aprovou em 24/11);
   - nomes: nome que já existe em outro país leva "(África do Sul)" (Santos, Rangers, Dynamos, Leeds United, Leicester
     City, Colchester United, Vasco da Gama); clube refundado com nome de um antigo leva o ano do antigo (Durban City
     (1959), Cape Town City (1962), Highlands Park (1959)); mesmo clube com outro nome é um só (Zulu Royals = AmaZulu;
     Pretoria City e Albany City = SuperSport United; Qwa Qwa Stars e Score Stars = Free State Stars; Ajax Cape Town =
     Cape Town Spurs; Silver Stars = Platinum Stars; Witbank Aces = Mpumalanga Black Aces; Benoni Premier United = Thanda
     Royal Zulu); clube que comprou a vaga de outro (Marumo Gallants, Royal AM, TS Galaxy, Siwelele) é um clube próprio;
   - quatro linhas de tabela com vitórias + empates + derrotas que não davam os jogos (1982, 1986, 1993) corrigidas pelos
     pontos; 2001/02 Ajax Cape Town x Orlando Pirates: 1-0 dado ao Ajax (nota da página);
   - rebaixamento pelos desempates de acesso marcado à mão (o 15º que perdeu o desempate, de 2004/05 a 2025/26); venda de
     vaga não é rebaixamento.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1971 a 1995 (a RSSSF só tem a tabela, fora parte de 1987, 1992 e 1993) e parte de 1996/97; o ogol só tem
     jogos de 2005/06 em diante. Fonte que resolveria: jornais sul-africanos (The World, Sowetan, Rand Daily Mail) ou o
     arquivo da PSL;
   - a tabela da NPSL de 1972, 1973, 1975 e 1977 (só o campeão);
   - autores dos gols fora de 2002/03 a 2013/14, artilheiros de quase todas as temporadas e cartões.
7. **Onde a revisão deve olhar primeiro:** a identidade dos clubes (vendas de vaga, fusões e trocas de nome no meio da
   temporada: 1993, 2007/08); os rebaixamentos marcados à mão; 1999/00 (a lista de jogos não fecha com a tabela em seis
   clubes; a Wikipédia confirma a tabela).
8. **Próxima competição:** `nga-1` (Nigéria), depois da decisão do Guilherme sobre o escopo.

## Recado de fim de coleta — nga-1 — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `nga-1` (Campeonato Nigeriano, hoje Nigeria Premier Football League), 55 edições de 1972 a
   2025/26; 8.906 jogos (7.766 da RSSSF, 1.140 do ogol; 51 decididos fora de campo, 10 W.O., 32 não jogados ou anulados,
   30 abandonados); 17.820 gols, só 73 com autor; 0 cartões; 82 clubes, todos novos. Fontes: RSSSF (página de cada ano),
   ogol (jogos de 2008/09 em diante: base de 2009/10 a 2011/12; data, rodada e conferência nos outros), Wikipédia em
   inglês (tabela das temporadas desde 2009/10). A ESPN não tem a liga.
2. **Commits:** bc5287a6 (24/11; no GitHub).
3. **Teste de carga:** `nga-1: 55 edições, 8906 jogos, 82 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `nga-1`; país novo **NGA (Nigéria, CAF)**, criado pelo `competicao.json` (a Nigéria foi a várias Copas:
     conferir se a bandeira já existe);
   - **temporadas que mudam de formato**: ano civil até 2007, 2007/08 a 2011/12, ano civil de 2013 a 2019, 2019/20 a
     2021/22, 2023 e 2023/24 em diante;
   - **pontos**: 2-1-0 (vitória, empate, derrota) até 1989; de 1990 a 1994, 3 por vitória, 2 por empate com gols e 1 por
     empate sem gols (o `edicoes.csv` dá 3-1-0 e o ponto a mais vai no `ajuste_pontos`); 3-1-0 desde 1995;
   - **26 edições "sem jogos"**: só o campeão (17: 1973 a 1988 e 1990) ou só a tabela final (9: 1972, 1989, 1991 a 1997);
   - **2 temporadas abandonadas sem campeão** (2018 e 2019/20) e **7 com "jogos incompletos"** (1998 a 2003 e 2007/08);
   - 2006, 2007, 2019 e 2023: dois grupos e fase final (a fase final dá as primeiras posições);
   - 2016: o Giwa FC foi expulso e os resultados dele anulados.
5. **Decisões tomadas:**
   - escopo: a liga nacional desde 1972, como a liga e a imprensa contam (o título de 2025/26 foi o "9º" do Enugu Rangers);
     fora a Amachree Gold Cup de 1971, que a RSSSF conta (o Guilherme aprovou em 24/11);
   - nomes: Enugu Rangers = Rangers International; Heartland = Iwuanyanwu Nationale; Dolphin = Eagle Cement; Shooting
     Stars = IICC = 3SC; Ifeanyi Ubah = Gabros International; ABS = Bukola Babes; Nigerian Ports Authority = NPA; NITEL
     Vasco = P&T Vasco da Gama; o Rivers United (fusão de Dolphin e Sharks em 2016) é um clube próprio;
   - correções: quatro linhas de tabela com vitórias + empates + derrotas que não davam os jogos (1992, 1994, 1996,
     2002), pelos pontos; 2005: a rodada 20 de julho anulada (jogada de novo em novembro) e um 0-2 dado e depois revogado;
     2006: um 0-3 dado (o leitor tinha lido "n/p"); 2023/24: um jogo válido que o leitor marcava como anulado (nota de
     outro jogo);
   - rebaixamento marcado onde a página diz (tabela ou nota: 1993, 1996).
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1972 a 1997 (a RSSSF só tem a tabela ou o campeão; sem páginas de 1980 a 1982) e parte dos de 1998 a
     2003, 2007/08 e 2019/20; o ogol só tem jogos de 2008/09 em diante. Fonte que resolveria: jornais nigerianos (Daily
     Times, The Guardian, Complete Sports) ou o arquivo da NPFL;
   - autores dos gols, artilheiros e cartões.
7. **Onde a revisão deve olhar primeiro:** 2009/10 a 2011/12 (os jogos do ogol não fecham com a tabela da RSSSF em vários
   clubes); as punições de pontos e gols (2023/24, 2024/25, 2025/26); a identidade dos clubes do item 5.
8. **Próxima competição:** `gha-1` (Gana), depois da decisão do Guilherme sobre o escopo.

## Recado de fim de coleta — gha-1 — 24/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `gha-1` (Campeonato Ganês, hoje Ghana Premier League), 65 edições de 1958 a 2025/26; 6.069 jogos
   (5.828 da RSSSF, 241 do ogol; 54 decididos fora de campo, 7 W.O., 17 abandonados, 6 não jogados); 12.631 gols, 294 com
   autor; 0 cartões; 137 clubes, todos novos. Fontes: RSSSF (lista de tabelas finais de 1958 a 1987 e página de cada
   ano), ogol (jogos de 2008/09 a 2010/11 e de 2015 em diante: base de 2010/11; data, rodada e conferência nos outros),
   Wikipédia em inglês (tabela de 16 temporadas). A ESPN não tem a liga.
2. **Commits:** cd02564c (25/11; sem push).
3. **Teste de carga:** `gha-1: 65 edições, 6069 jogos, 137 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `gha-1`; país novo **GHA (Gana, CAF)**, criado pelo `competicao.json` (Gana foi a várias Copas: conferir
     se a bandeira já existe);
   - **temporadas que mudam de formato** (ano civil, duas temporadas, de novo ano civil), como a lista da RSSSF;
   - **pontos**: 2-1-0 (vitória, empate, derrota) até 1993/94, fora 1989/90 (3 por vitória); 3-1-0 desde 1994/95;
   - **39 edições "sem jogos"**: só a tabela final (37: 1958 a 1987, 1990/91 a 1996/97 e 2011/12), só o campeão
     (1988/89) ou só a classificação incompleta (1989/90);
   - **2 temporadas abandonadas sem campeão** (2018 e 2019/20) e **2 com "jogos incompletos"** (1997/98 e 2006/07);
   - 2004/05: dois grupos e o jogo do título (Hearts of Oak 1-0 Asante Kotoko).
5. **Decisões tomadas:**
   - escopo: a liga nacional de 1958 a 2025/26, sem o campeonato não oficial de 1956 e sem a competição especial do
     Comitê de Normalização de 2019 (não foi liga; a RSSSF conta, a imprensa não) (o Guilherme aprovou em 24/11);
   - nomes: Ashanti Gold = Goldfields; Ebusua Dwarfs = Mysterious Dwarfs; Real Tamale United = RTU; Swedru All Blacks =
     Gamba All Blacks; Tano Bofoakwa = Bofoakwa; nomes que já existem em outros pacotes levam "(Gana)" (Mighty Jets,
     Highlanders, Aston Villa); os de Berekum levam a cidade (Berekum Arsenal, Berekum Chelsea);
   - correções: sete linhas de tabela com vitórias + empates + derrotas que não davam os jogos (1968 a 1981 e 2008/09),
     pelos pontos; 2003: os oito resultados dados que a tabela conta (a nota que os lista era lida como jogos); 2009/10:
     um jogo que falta na página, pelo ogol (a tabela só fecha com ele);
   - rebaixamento marcado onde a tabela ou a nota diz (2003 e 2004/05 à mão).
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1958 a 1996/97 (a RSSSF só tem a tabela) e parte dos de 1997/98 e 2006/07; 2011/12 a 2013/14 sem jogos no
     ogol (2011/12 fica só com a tabela). Fonte que resolveria: jornais ganeses (Daily Graphic) ou o arquivo da GFA;
   - a tabela de 1988/89 ("Final table missing") e a completa de 1989/90;
   - autores dos gols (quase nenhum), artilheiros e cartões.
7. **Onde a revisão deve olhar primeiro:** 2010/11 (os jogos do ogol não fecham com a tabela da RSSSF em sete clubes);
   2003 (resultados dados e descontos de pontos); a identidade dos clubes do item 5.
8. **Próxima competição:** `cmr-1` (Camarões), depois da decisão do Guilherme sobre o escopo.

## Recado de fim de coleta — cmr-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `cmr-1` (Campeonato Camaronês, hoje Elite One), 66 edições de 1961 a 2026; 6.804 jogos (6.679 da
   RSSSF, 125 do ogol; 62 decididos fora de campo, 11 W.O., 22 abandonados, 16 não jogados); 13.633 gols, 1.138 com autor
   (2004 e 2005); 0 cartões; 85 clubes, todos novos. Fontes: RSSSF (lista de campeões `kamchamp.html` e página de cada
   ano), ogol (jogos de 2005 em diante, fora 2013 a 2016: base de 2010/11; data, rodada e conferência nos outros),
   Wikipédia em inglês (tabela de 34 temporadas). A ESPN não tem a liga.
2. **Commits:** e7f2bfa8 (25/11; no GitHub).
3. **Teste de carga:** `cmr-1: 66 edições, 6804 jogos, 85 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `cmr-1`; país novo **CMR (Camarões, CAF)**, criado pelo `competicao.json` (Camarões foi a várias Copas:
     conferir se a bandeira já existe);
   - **temporadas que mudam de formato** (ano civil e duas temporadas se alternam), como a lista da RSSSF;
   - **pontos**: 2-1-0 (vitória, empate, derrota) até 1987/88 e de 1991 a 1994; 3-1-0 em 1988/89, 1989/90 e desde 1995;
   - **37 edições "sem jogos"**: só o campeão (21: 1961 a 1977/78, 1984/85, 1986/87 e 1992), só a classificação
     incompleta (8: 1978/79 a 1985/86, 1993 e 1996) ou só a tabela final (8: 1982/83, 1988/89 a 1991, 1994, 1995, 1997 e
     1998); **4 com "jogos incompletos"** (1987/88, 1999, 2000 e 2010/11);
   - 2019/20 abandonado (Covid-19) com o PWD Bamenda declarado campeão, sem rebaixamento; 2020/21 é a "Ligue 2021", da
     FECAFOOT (a liga da LFPC parou na 1ª rodada);
   - fases: 2004, 2019 e 2023/24 (grupos do título e do rebaixamento depois dos grupos), 2020/21 e 2022 (semifinais, 3º
     lugar e final), 2022/23 (fase final de quatro).
5. **Decisões tomadas:**
   - escopo: o campeonato nacional de 1961 a 2026, como a lista da RSSSF; "1960" e "1961" da lista são uma edição só
     ("1961"); fora o campeonato territorial da era colonial, as ligas do Camarões anglófono até 1972 e as copas (o
     Guilherme aprovou em 25/11);
   - nomes: os dois Aigle Royal são clubes diferentes (do Moungo, de Nkongsamba; da Menoua, de Dschang; "Aigle" sozinho
     até 2004 = Moungo, de 2005 a 2023 = Menoua); Djiko FC = Feutcheu FC ("Feutcheu FC were renamed Djiko FC"); nomes que
     já existem em outros pacotes levam "(Camarões)" (Botafogo, Santos);
   - correções: vitórias dadas sem gols ("awarded 0-0 win": 2009/10 e 2023/24) e resultados dados que a página marca
     "abd" ou "n/p" (2006 e 2007) entram como a tabela conta; 2000: a rodada 21 da página é cópia da 22 (descartada);
     2005: o 3-0 dado e depois revogado fica 1-2; 2024/25: um jogo válido anulado por nota da linha de cima; 2011/12 e
     2020/21: as datas de julho a outubro estavam no ano errado (as duas temporadas foram jogadas num ano só);
   - 2001: a classificação é a tabela oficial da FECAFOOT (a página traz também a dos resultados conhecidos);
   - rebaixamento à mão onde a nota diz: 2007 (Bamboutos, excluído), 2020/21 (ninguém caiu: a liga subiu para 25), 2022
     (Panthère, por manipulação, no lugar do Yaoundé II), 2022/23 (Eding Sport, no desempate) e 2026 (AS Fortuna, no
     desempate com a Elite Two).
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1961 a 1998 (a RSSSF só tem campeão, topo da tabela ou tabela) e parte dos de 1987/88, 1999 e 2000.
     Fonte que resolveria: jornais camaroneses (Cameroon Tribune) ou o arquivo da FECAFOOT;
   - 2010/11: os jogos do Union e do Caïman Douala (o ogol dá aos dois o mesmo nome e o mesmo id);
   - autores dos gols fora de 2004 e 2005, artilheiros (só desses dois anos) e cartões.
7. **Onde a revisão deve olhar primeiro:** 2001 (a tabela oficial não fecha com os jogos); 2000 (tabela "not checked with
   scores" e rodada copiada); 2014 (Douala AC x Coton Sport, derrota dada aos dois); 2015 (um placar entre Fovu e Canon);
   a identidade dos clubes do item 5.
8. **Próxima competição:** `civ-1` (Costa do Marfim), depois da decisão do Guilherme sobre o escopo.

## Recado de fim de coleta — tan-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `tan-1` (Campeonato Tanzaniano, hoje Ligi Kuu Tanzania Bara), 62 edições de 1965 a 2025/26;
   5.929 jogos (5.747 da RSSSF, 182 do ogol; 75 decididos fora de campo, 38 W.O., 14 abandonados, 56 não jogados ou
   anulados); 12.332 gols, 1.299 com autor; 0 cartões; 82 clubes, todos novos. Fontes: RSSSF (lista de campeões e
   página de cada ano), ogol (jogos de 2007/08 em diante: base de 2011/12; data, rodada e conferência nos outros),
   Wikipédia em inglês (tabela de 11 temporadas). A ESPN não tem a liga.
2. **Commit:** o deste recado (`Coleta Tanzânia (tan-1): 62 edições, 5.929 jogos`).
3. **Teste de carga:** `tan-1: 62 edições, 5929 jogos, 82 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `tan-1`; país novo **TAN (Tanzânia, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil até 2007, duas metades de 2007/08 em diante;
   - **pontos**: 2-1-0 (vitória, empate, derrota) até 1995; 3-1-0 desde 1995/96;
   - **32 edições "sem jogos"**: só o campeão (23: 1966 a 1982 e 1990 a 1995), só os primeiros colocados (3: 1965,
     1983, 1995/96) ou só a tabela final (6: 1985 a 1987, 1989, 1996/97, 1998); **8 com "jogos incompletos"** (1988 e
     2000 a 2006);
   - fases: 2000 a 2004 (grupos e fase final: "Super Eight", "Mainland Championship Playoff"); 2007 (mini-liga de
     transição: três grupos, o "Super Six" e a final, Simba x Young Africans nos pênaltis); desde 2021/22, o desempate
     do rebaixamento fora da tabela.
5. **Decisões tomadas:**
   - escopo: a liga do continente de 1965 a 2025/26, com o campeão do continente em todos os anos (a lista que a TFF e
     os clubes contam); fora a liga de Dar es Salaam (1921–1964), a "Union League" de 1982 a 2003 (com Zanzibar; é o
     campeão que a lista da RSSSF dá nesses anos), Zanzibar e as copas (o Guilherme aprovou em 25/11);
   - nomes: Simba = Sunderland; Young Africans = Yanga; Moro United = Kajumulo = Sigara (trocas registradas pela RSSSF);
     Kahama United = KJ82 Rangers; JKT Tanzania = JKT Ruvu; Tabora United = Kitayosce; Singida Fountain Gate = Singida
     Big Stars; o Singida Black Stars (ex-Ihefu, levado para Singida) é outro clube; os clubes do exército com número
     viram "KJ977 Meru Warriors", "KJ44 Karume Rangers";
   - correções: três linhas de tabela com vitórias + empates + derrotas que não davam os jogos (2001 e 2006, pelos
     pontos); resultados dados que a página marca como abandono (1999) ou deixa sem placar (2000); um "may yet be
     awarded" que a tabela conta como 1-1 (1999); clubes excluídos com os jogos anulados (2001: Kagera Stars; 2004:
     Reli Kigoma, Kariakoo e Pallsons);
   - classificação nos anos de fase final (2000 a 2004): a tabela da fase final dá as primeiras posições;
   - rebaixamento à mão onde a nota diz: 2000 (cancelado), 2001, 2002, 2004 ("seem to have been") e 2007.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1965 a 1998 (fora a matriz de 1984 e metade de 1988) e parte dos de 2000 a 2006. Fonte que
     resolveria: jornais tanzanianos (Daily News, Mwananchi) ou o arquivo da TFF;
   - as tabelas de 1966 a 1984 e de 1990 a 1995;
   - autores dos gols na maior parte dos anos, artilheiros e cartões.
7. **Onde a revisão deve olhar primeiro:** a identidade dos clubes do item 5 (Moro United, JKT Tanzania, Kahama
   United); 2004 (rebaixados incertos e "Super Eight" só até a 6ª rodada); 2011/12 (um gol de diferença em 4 clubes
   entre o ogol e a tabela).
8. **Próxima competição:** `ang-1` (Angola), depois da decisão do Guilherme sobre o escopo.

## Recado de fim de coleta — ang-1 — 25/11/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `ang-1` (Campeonato Angolano, o Girabola), 48 edições de 1979 a 2025/26; 6.488 jogos (todos da
   RSSSF; 82 decididos fora de campo, 12 abandonados, 78 não jogados ou anulados); 13.984 gols, 440 com autor; 0 cartões;
   93 clubes, todos novos. Fontes: RSSSF (lista de campeões e página de cada ano), ogol (jogos de 1999 em diante:
   conferência, rodada e data). A Wikipédia ficou para depois (a API recusou o download por excesso de pedidos). A ESPN
   não tem a liga.
2. **Commit:** o deste recado (`Coleta Angola (ang-1): 48 edições, 6.488 jogos`).
3. **Teste de carga:** `ang-1: 48 edições, 6488 jogos, 93 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `ang-1`; país novo **ANG (Angola, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil de 1979 a 2018, duas metades de 2018/19 em diante;
   - **pontos**: 2-1-0 (vitória, empate, derrota) até 1994; 3-1-0 desde 1995;
   - **17 edições "sem jogos"** (só a tabela final: 1981 a 1997) e **1 com "jogos incompletos"** (1998);
   - **2019/20 abandonado** (Covid-19), sem campeão;
   - 1979: quatro grupos de seis, fase final e final.
5. **Decisões tomadas:**
   - escopo: o Girabola de 1979 a 2025/26, como a federação o numera (2025/26 = "XLVIII Girabola") e os clubes contam;
     fora o Campeonato Provincial da era colonial (1941–1974; 1975 abandonado), a Taça e a Supertaça (o Guilherme
     aprovou em 25/11);
   - nomes: "1º de Agosto", "1º de Maio", "Petro de Luanda", "Benfica de Luanda" (os Benficas levam a cidade); "ASA de
     Luanda" (o "ASA" já é o de Arapiraca); Atlético do Namibe = Desportivo Sonangol do Namibe; Santa Rita do Namibe = GD
     Welwitschia (o Santa Rita de Cássia, do Uíge, é outro clube); Bravos do Maqui = Onze Bravos do Maqui;
   - correções: um jogo repetido em 1999 (descartado); clubes que desistiram ou foram excluídos com os jogos anulados
     (1998: Kabuscorp; 2018: JGM; 2019/20: 1º de Maio; 2022/23: Cuando Cubango); em 1998 a classificação é a tabela
     final (sem o Kabuscorp, que vem depois);
   - rebaixamento à mão onde a nota diz: 1998 (Kabuscorp, desclassificado) e 2009 (1º de Maio e Académica do Lobito, no
     desempate com a 2ª divisão, que ficou fora da edição).
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1981 a 1997 (a RSSSF só tem a tabela) e parte dos de 1998. Fonte que resolveria: o Jornal de Angola ou o
     arquivo da FAF;
   - a Wikipédia (terceira fonte): fica para quando a API liberar;
   - autores dos gols na maior parte dos anos, artilheiros e cartões.
7. **Onde a revisão deve olhar primeiro:** a identidade dos clubes do item 5 (Atlético do Namibe, Santa Rita do Namibe,
   "Progresso" sozinho como o do Sambizanga); 1980, 2000 e 2007 (um placar diferente da tabela em dois clubes).
8. **Próxima competição:** `cod-1` (RD Congo), depois da decisão do Guilherme sobre o escopo.

## Recado de fim de coleta — cod-1 — 02/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `cod-1` (Campeonato da RD Congo, ex-Zaire), 63 edições de 1964 a 2025/26; 4.451 jogos (todos da
   RSSSF; 400 decididos fora de campo, 17 W.O., 25 abandonados, 123 não jogados ou anulados); 9.978 gols, 640 com autor;
   0 cartões; 126 clubes, todos novos. Fontes: RSSSF (lista de campeões, com o vice e a final nos anos da copa, e página
   de cada ano), ogol (1964 e 2017/18 em diante: conferência, rodada e data), Wikipédia em inglês (tabela de 14
   temporadas). A ESPN não tem a liga.
   Junto vai a Wikipédia de Angola (`ang-1`, 43 temporadas, baixada em 02/12): resolveu a divergência de 2007 (erro de
   digitação da tabela da RSSSF); recarregar o `ang-1`.
2. **Commit:** o deste recado (`Coleta RD Congo (cod-1): 63 edições, 4.451 jogos`).
3. **Teste de carga:** `cod-1: 63 edições, 4451 jogos, 126 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `cod-1` (e recarregar o `ang-1`); país novo **COD (RD Congo, CAF)**, criado pelo `competicao.json`
     (conferir a bandeira);
   - **dois formatos na mesma competição**: a Coupe du Congo/Zaïre entre os campeões regionais (1964 a 1989 e 1992 a
     1997: mata-mata ou mini-grupo) e a LINAFOOT (1990, 1991 e 1998 em diante: grupos e fase final, ou liga);
   - **temporadas**: ano civil até 2005 (com 1967/68 e 1972/73), duas metades de 2005/06 a 2008/09, ano civil de 2010 a
     2013 e duas metades de 2013/14 em diante;
   - **pontos**: 2-1-0 (vitória, empate, derrota) até 1994; 3-1-0 desde 1995;
   - **21 edições "sem jogos"** (19 só com campeão e vice; 1965 e 1990 só com a classificação) e **2 com "jogos
     incompletos"** (1999 e 2001);
   - **3 sem campeão**: 1969 e 1970 (não terminados) e 2022/23 (abandonado).
5. **Decisões tomadas:**
   - escopo: o campeonato nacional de 1964 a 2025/26, como a lista da RSSSF, nos dois formatos (o Guilherme aprovou em
     02/12); fora as ligas coloniais, o torneio da ARSC (1958), a copa atual, as ligas regionais e as divisões de baixo;
   - nomes: TP Mazembe = TP Englebert; DC Motema Pembe = CS Imana (o Imana de Matadi, 2004 a 2006, é outro); AS Dragons
     = AS Bilima; US Tshinkunku = Union Saint-Gilloise; Tshipepele = FC Renaissance de Kananga; FC Tshisekedi Kasalu =
     FC Tshikas; o AS V. Club de Mbuji-Mayi separado do de Kinshasa; o FC e o OC Renaissance du Congo separados;
   - leitura: ida e volta escritas numa linha só viram dois jogos; o trecho do campeonato nacional é marcado em cada
     página (as páginas trazem ligas regionais e a copa); a última tabela da fase final abre a classificação;
   - 2019/20 abandonado pela Covid-19, com a tabela de 16/03 como final (TP Mazembe declarado campeão); 2020/21: vale a
     decisão do CAS que devolveu ao AS Vita Club três jogos (a classificação é a tabela depois dela); 2013: o TC Elima
     perdeu os 13 jogos no tribunal (um deles derrota para os dois).
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de quase toda a era da copa (21 edições só com campeão e vice ou com a classificação) e parte dos da
     LINAFOOT de 1998 a 2010. Fonte que resolveria: jornais de Kinshasa ou o arquivo da FECOFA/LINAFOOT;
   - rebaixados em muitos anos (a LINAFOOT mudou de formato quase todo ano);
   - autores dos gols na maior parte dos jogos, artilheiros e cartões.
7. **Onde a revisão deve olhar primeiro:** a identidade dos clubes do item 5 (sobretudo as linhagens dos anos 1960 e
   1970); 2013 (as linhas do OC Muungano e do DC Virunga contra o TC Elima); 2015/16 e 2017/18 (placares e jogos que
   faltam); a classificação dos anos de grupos e fase final.
8. **Próxima competição:** `sdn-1` (Sudão), depois da decisão do Guilherme sobre o escopo.

## Recado de fim de coleta — sdn-1 — 02/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `sdn-1` (Campeonato Sudanês), 61 edições de 1962 a 2026; 4.497 jogos (todos da RSSSF; 38
   decididos fora de campo, 5 não jogados, 2 abandonados); 10.162 gols, 21 com autor; 0 cartões; 53 clubes, todos
   novos. Fontes: RSSSF (lista de campeões, com o vice, e página de cada ano de 1992 em diante), ogol (2008 a 2010, 2017
   e 2018 em diante: conferência, rodada e data), Wikipédia em inglês (tabela de 15 temporadas e lista de campeões). A
   ESPN não tem a liga.
2. **Commit:** o deste recado (`Coleta Sudão (sdn-1): 61 edições, 4.497 jogos`).
3. **Teste de carga:** `sdn-1: 61 edições, 4497 jogos, 53 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `sdn-1`; país novo **SDN (Sudão, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **dois formatos na mesma competição**: o playoff entre os campeões provinciais (o "Shield", até o início dos anos
     1990) e a liga nacional depois (pontos corridos; grupos e fase final em 1999, 2018, 2018/19, 2025 e 2026);
   - **temporadas**: ano civil, menos 2018/19, 2019/20, 2020/21 e 2022/23; **dois campeonatos em 1974** ("1974 (1)" e
     "1974 (2)");
   - **pontos**: 3-1-0 em todas as tabelas (a primeira é de 1994); antes só há campeão e vice;
   - **35 edições "sem jogos"** (30 só com campeão e vice; 1992 a 1994 e 1998 com os primeiros colocados; 2001 com a
     tabela final) e **2 com "jogos incompletos"** (2002 e 2003);
   - **1 sem campeão**: 2022/23 (abandonado pela guerra).
5. **Decisões tomadas:**
   - escopo: o campeonato nacional de 1962 a 2026, como a lista da RSSSF (o Guilherme aprovou em 02/12); fora a "Super
     league" de 2024 (3 clubes e 2 jogos em Dar es Salaam, não oficial), a liga de Cartum, o jogo de 1934, a copa e as
     divisões de baixo;
   - nomes: árabes com hífen; "Al-Merreikh" é o de Omdurman; o de Omdurman é "Al-Hilal de Omdurman" (o "Al-Hilal" puro
     é o saudita); os outros Hilal, Merreikh e Ahli levam a cidade; Al-Khartoum = Khartoum-3; Al-Hilal de Port Sudan =
     Al-Hilal Al-Sahel; os times B de 2026 ("Al-Hilal de Omdurman II", "Al-Merreikh II") são clubes à parte;
   - **2026: o título vai para o Al-Hilal de Omdurman**, e não para o Al-Merreikh da RSSSF. O clássico de 10/06 (0-1 em
     campo) foi dado 2-0 ao Al-Merreikh em 13/07 (o Al-Hilal escalou 8 estrangeiros; o limite é 5); em novembro o comitê
     de recursos da federação anulou essa decisão. O ogol, a Wikipédia e as notícias dão o Al-Hilal; a RSSSF parou em
     julho. O Al-Merreikh recorreu ao CAS: se o CAS mudar o resultado, sai a correção (`explicacoes.py`) e o pacote volta
     ao Al-Merreikh;
   - 2018/19: os jogos anulados antes de 20/06 ficam de fora; o grupo do rebaixamento fecha a classificação em 2018 e
     2018/19; os rebaixados nos desempates de 2005, 2008 e 2009 vão marcados à mão.
   - Nada espera o Guilherme nesta liga, além de acompanhar o CAS (2026).
6. **O que não deu para coletar:**
   - os jogos de 1962 a 1998 (só campeão e vice, ou os primeiros colocados) e de 2001; parte dos de 2002 e 2003. Fonte
     que resolveria: jornais de Cartum ou o arquivo da federação;
   - o vice de 1962 a 2006 e o de 2025 só na RSSSF (a lista da Wikipédia não tem vice);
   - autores dos gols (só 21, em 2009), artilheiros e cartões.
7. **Onde a revisão deve olhar primeiro:** 2026 (decisão do CAS); a lista de campeões nos anos 1960 e 1970 e em 1988, em
   que a Wikipédia diverge da RSSSF; o Hay Al-Arab "(Omdurman)" das tabelas de 2008 a 2011 (tratado como o de Port
   Sudan); 2025 (três clubes com 14 pontos na fase final; o ogol não tem um jogo dado no tribunal).
8. **Próxima competição:** `mli-1` (Mali), depois da decisão do Guilherme sobre o escopo.

## Recado de fim de coleta — mli-1 — 02/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `mli-1` (Campeonato Maliano), 56 edições de 1966 a 2025/26; 4.554 jogos (todos da RSSSF; 53
   decididos fora de campo, 43 W.O. ou vitória sem placar, 9 abandonados, 75 não jogados ou anulados); 9.569 gols, 445
   com autor; 0 cartões; 52 clubes, todos novos. Fontes: RSSSF (lista de campeões, sem o vice, e página de cada ano),
   ogol (2008/09, 2009/10 e 2019/20 em diante: conferência, rodada e data), Wikipédia em inglês (tabela de 14
   temporadas e lista de campeões). A ESPN não tem a liga.
2. **Commit:** o deste recado (`Coleta Mali (mli-1): 56 edições, 4.554 jogos`).
3. **Teste de carga:** `mli-1: 56 edições, 4554 jogos, 52 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `mli-1`; país novo **MLI (Mali, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **dois períodos na mesma competição**: de 1966 a 1980 o campeonato entre os clubes de Bamako (só o campeão); desde
     1980/81 o Championnat National (pontos corridos; grupos e fase final, o "Carré d'As", em 2016, 2019/20 e 2021);
   - **temporadas**: ano civil até 1980; duas metades desde 1980/81, menos 2002, 2004, 2005, 2007, 2016, 2017 e 2021
     (jogadas num ano só, como a RSSSF as chama);
   - **pontos**: 3-2-1 (vitória, empate, derrota) em 1980/81; 2-1-0 até 1991/92; 3-1-0 depois;
   - **31 edições "sem jogos"** (23 só com o campeão; 6 com os primeiros colocados; 2010/11 e 2011/12 com a tabela
     final) e **3 com "jogos incompletos"** (1998/99 a 2000/01);
   - **2 sem campeão**: 1990/91 (anulado pelo golpe de Estado) e 2017 (abandonado).
5. **Decisões tomadas:**
   - escopo: o campeonato nacional de 1966 a 2025/26, como a lista da RSSSF (o Guilherme aprovou em 02/12); fora a era
     colonial, 1960 e 1964 (só numa fonte), 2026/27 (em andamento), a copa e a supercopa; a Wikipédia dá o AS Réal em
     1990/91 e o Stade Malien em 1993/94, e fica a RSSSF (anulado e sem liga);
   - nomes: o nome curto mais usado, com a sigla ("AS Réal", "Djoliba AC", "CO Bamako"); "Stade Malien" é o de Bamako e
     o de Sikasso é "Stade Malien de Sikasso"; ASKO = AS Korofina; CSK = Centre Salif Keita; COB = CO Bamako;
   - leitura: o apóstrofo saía com o jogo ("Jeanne d'Arc" como mandante); "awarded 0-0 win to X" é vitória sem gols;
     derrota para os dois em 2002 (boicote da rodada 4) e 2009/10 (rodada 14); 2014/15: os jogos do Djoliba, do CO
     Bamako, do Centre Salif Keita e do AS Avenir anulados (desclassificados); rebaixados por desempate em 1999/00 e
     pelo grupo do rebaixamento em 2019/20 marcados à mão.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1966 a 1997/98 (só o campeão, ou os primeiros colocados) e de 2010/11 e 2011/12; parte dos de 1998/99
     a 2000/01. Fonte que resolveria: jornais de Bamako (L'Essor) ou o arquivo da FEMAFOOT;
   - o vice de 1966 a 1997/98, menos os seis anos com os primeiros colocados (a lista não dá o vice);
   - autores dos gols fora de 2007/08 a 2009/10, artilheiros e cartões.
7. **Onde a revisão deve olhar primeiro:** a lista de campeões em 1980 (título do AS Réal "não confirmado"), 1990/91 e
   1993/94; 2009/10 (gols das derrotas para os dois e um jogo sem placar); 2023/24 (um placar que só a tabela indica);
   o "CESFA" de 2000/01 (clube desconhecido; jogo fora).
8. **Próxima competição:** `civ-1` (Costa do Marfim), depois da decisão do Guilherme sobre o escopo.

## Correções da revisão de 03/12 — blocos "Antes da próxima coleta" e "Errado no ar" — 09/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Plano: `docs/revisao/plano-coleta-africa.md`.

**Pedido ao banco:** recarregar as 13 ligas (`egy-1`, `mar-1`, `tun-1`, `alg-1`, `rsa-1`, `nga-1`, `gha-1`, `cmr-1`,
`tan-1`, `ang-1`, `cod-1`, `sdn-1`, `mli-1`). Teste de carga das 13 juntas numa cópia do banco: todas "-> OK" (a Nigéria
tem 1 jogo a menos: o playoff da 2ª divisão de 1998 saiu).

**Ids corrigidos:**
- Ano da data pela janela da temporada (`rsssf_africa.acerta_anos`, com a edição inteira): EGY1-001, MAR1-003, TUN1-001,
  ANG1-001 (Angola 1979 vai até 1980), SDN1-004 (Sudão 2000 vai até 2001; 2020/21 com o clássico em 2021-09-26),
  MLI1-002, RSA1-001 (retomada de 2019/20 em ago-set/2020), NGA1-004 (2 datas do ogol em 2009), COD1-005.
- Data com texto e rótulo antes da data (`data_com_texto`, `rotulo_com_data`; o cabeçalho vem antes da nota do jogo de
  cima): RSA1-009, TAN1-001, ANG1-002. Conferido por amostra: 2.416 cabeçalhos certos em Angola, 2.580 na Tanzânia e 2.698
  na África do Sul.
- Autores com lixo (`autores._limpa_jogador` nas 13 ligas): RSA1-008, EGY1-007. Nenhum autor com lixo nas 13.
- Campeão em duas fontes (`wiki_tabelas.campeoes()` nas 9 ligas que não tinham; o `importar.py` para com campeão não
  reconhecido): NGA1-003. Divergências que ficam, com explicação no relatório de cada liga: Tanzânia 1984–2002 (a
  Wikipédia dá o campeão da Union League, fora do escopo), RD Congo 1987 e 1994 (a RSSSF traz as finais), Marrocos 1919/20
  (D-46), Sudão anos 1960-70 e 1988 (já anotados). A África do Sul antes de 1996/97 não tem lista na Wikipédia en.
- Vice e tabela da página (`podio()` nas 12 ligas): MAR1-001 (1972/73 vice MAS Fès).
- Nome de clube com número na tabela: EGY1-002 (1977/78 Factory 36 13º, rebaixado).
- Errado no ar: MAR1-002 (1973/74 vice Raja Casablanca e tabela da Wikipédia fr, pela D-61, com aviso no formato e na
  observação), ALG1-001 (2019/20 pela média de pontos, vice MC Alger), ALG1-002 (1999/00 vice MO Constantine pelo confronto
  direto), GHA1-001 (1969 e 1970 com a Upper League na frente; vice de 1969 Susu Biribi), NGA1-001 (1985 New Nigerian
  Bank; 1995 e 1998 Shooting Stars; vice de 1995 Gombe United pela D-57 b, com a nota "tabela antes do fim"), NGA1-002
  (1998 com 18 clubes), EGY1-003 (1993/94 El-Merreikh 13º e rebaixado; o erro da RSSSF é nas vitórias, 3-14-9 dá os 20
  pontos de 2 por vitória, como os jogos e a Wikipédia en).
- D-31: nenhuma edição sem campeão tem vice no pacote das 13 ligas.

**Varreduras** (cópia do banco com as 13 ligas; a base é a mesma conta com os pacotes que estavam no GitHub):
- `revisao/tela/varredura.py`: 945 -> 756 achados. "Clube com 2 jogos no mesmo dia" 510 -> 321; "jogo repetido" 39 -> 8.
  Subiram "pódio x final" e "classificação x final" (3 -> 16): a varredura toma a última fase pela data, e agora os
  desempates do rebaixamento e os jogos de 3º lugar caem depois do fim da temporada, como devem. "Fase fora de ordem"
  (8 -> 13): a ordem em que a página lista as fases; os casos da RD Congo entram no COD1-003/004.
- `revisao/tela/datas_repetidas.py`: 115 -> 66 edições.
- `revisao/AFA/datas_fora.py`: sobram 4 temporadas que acabaram mesmo depois de agosto (Argélia 1991/92 e 1992/93 e
  Tunísia 2011/12 em setembro, com as datas do ogol; Tunísia 2021/22, o "16th Place Playoff" de outubro de 2022). Datas
  impossíveis da Argélia (ALG1-005) ficam para o bloco da Argélia.
- `revisao/AFC/datas_antes_r1.py`: 23, todos da RD Congo 2005/06 (COD1-003, bloco da RD Congo).
- Sudão 2025: o "[Jul 13, in Berber]" do SDN1-004 é da rodada 4; o Al-Hilal 0-0 Al-Ahli de Wad Medani é da rodada 3, em
  10/07, como está no pacote. Não é erro.

**Próximo:** as ligas, de cima para baixo no plano (Marrocos, Argélia, Egito, ...).

## Correções da revisão de 03/12 — Marrocos, Argélia, Egito e Tunísia — 09/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Plano: `docs/revisao/plano-coleta-africa.md`.

**Pedido ao banco:** recarregar as 13 ligas (`egy-1`, `mar-1`, `tun-1`, `alg-1`, `rsa-1`, `nga-1`, `gha-1`, `cmr-1`,
`tan-1`, `ang-1`, `cod-1`, `sdn-1`, `mli-1`): três regras novas do código comum mexem em datas e classificações de várias
ligas. Teste de carga das 13 juntas numa cópia do banco: todas "-> OK". Jogos a mais: Argélia +16 (1974/75 e 1975/76),
Tunísia +230 (1962/63 e 1986/87).

**Ids corrigidos:**
- Marrocos:
  - MAR1-007: 2000/01 com FAR Rabat 8º e IZ Khémisset 9º (`ORDEM_FINAL`).
  - MAR1-006: o desempate de 1946/47 já estava em 1947-05-25, pela regra do rótulo com data do bloco anterior.
  - MAR1-004 (D-46): fica a RSSSF (1919/20 US Marocaine; 1942/43 abandonado), com a divergência da Wikipédia explicada
    nas duas edições.
  - MAR1-005 (D-66 a): Racing Club Marocain = Racing Casablanca (1915/16, 1916/17, 1922/23; vice de 1922/23).
- Argélia:
  - ALG1-004: a linha trocada pelos números dos jogos vai para a posição dos pontos. É regra comum
    (`rsssf_africa.reposiciona_pelos_pontos`, nas 13 ligas).
    - Argélia 1967/68: Hamra Annaba 7º.
    - Argélia 1981/82: USM Alger 12º, empatada em 58 com a ASM Oran. A fr põe a USM em 11º; o critério de desempate da
      época não é certo, e ela fica depois das empatadas.
    - Tunísia 1990/91: CS Hammam-Lif 7º.
    - Camarões 2001: Unisport du Haut-Nkam 7º; Stade Bandjoun, 11º.
  - ALG1-005:
    - Data que não existe fica sem data, com o motivo na observação; o ogol preenche quando tem o jogo. É regra comum.
    - Argélia 1963/64: 7 jogos de "Nov 31" ficam sem data.
    - Argélia 2010/11: ES Sétif x MC Alger fica em 2010-12-31, a data do ogol.
    - Marrocos 1937/38: 4 jogos de 29/02/1938.
    - Argélia 1965/66: rodadas 4 e 5 sem data. A página repete o 3/10 da rodada 3; o ogol não tem a temporada.
  - ALG1-003 (D-61): os 16 jogos da Wikipédia fr (1974/75 e 1975/76), que cita o El-Moudjahid de 15/06/1991.
    - Entram sem data, na rodada que a página tem vaga.
    - A rodada e a data da fr ficam na observação. A data da fr punha os clubes jogando duas vezes no mesmo dia, porque a
      "rodada 3" da RSSSF é a 4ª da fr.
    - A coluna `fonte` dos 16 é "Wikipédia fr"; a edição tem aviso no formato.
- Egito:
  - EGY1-005: os 6 co-artilheiros (1948/49, 1976/77, 1993/94, 1994/95, 2008/09 e 2010/11). O leitor da lista da
    Wikipédia agora pega a linha de baixo do rowspan.
  - EGY1-008: dos 13 placares diferentes do transfermarkt, 5 são do par errado. Nas temporadas da RSSSF, o mesmo mando
    aparece duas vezes e os dois placares estão no pacote.
    - Em 2010/11 (só o ogol), a Wikipédia en (matriz de resultados) concorda com o transfermarkt e não com o ogol em 8
      jogos: Haras El-Hodoud x Wadi Degla, nos dois turnos, com o mando trocado; El-Gaish x Al-Mokawloon; Al-Ittihad x
      Al-Masry; ENPPI x Smouha; Al-Ittihad x Wadi Degla; e os visitantes trocados de dois jogos da rodada 17.
    - Esses 8 foram corrigidos, com o placar do ogol na observação.
    - 2010/11 agora fecha com a tabela, e a matriz inteira (238 jogos) é igual à Wikipédia.
- Tunísia:
  - TUN1-003: Tunísia 2007/08 já estava certa (bloco anterior).
    - Regra comum nova: nota que é só uma data ("Sporting Salé 2-3 Raja Casablanca [Apr 12]") é a data do jogo. Marrocos
      1999/00 fica com o jogo refeito em 2000-04-12.
    - A mesma regra deu a data certa a cerca de 330 jogos adiados das 13 ligas (páginas dos anos 1990, com a data de cada
      jogo entre colchetes).
    - Argélia 2004/05: o jogo refeito já estava em 2005-05-12, pelo cabeçalho "[May 12, replay]" (regra do bloco anterior).
  - TUN1-002 (D-61, a fr só onde cita fonte):
    - 1962/63: os 132 jogos da tabela de resultados da fr, que cita o kawarji.com. Sem data, com aviso no formato.
      - 4 clubes não fecham com a tabela final; o relatório indica o jogo provável.
      - O Avenir Musulman da tabela é o AS Marsa: a fr do clube dá "Avenir musulman" como nome anterior, então é a regra
        D-29 a (só mudou de nome). Junta as tabelas de 1959/60 a 1962/63.
    - 1986/87: os 98 resultados das rodadas 13 a 26 que a própria página da RSSSF traz (tun87, "Known results"), com data.
    - Ficam só com a tabela final, pela leitura estrita da D-61 (combinado com o Guilherme em 10/12): as outras
      temporadas em que a fr tem a tabela de resultados, mas a fonte não se confere.
      - De 1981/82 a 1985/86, a fr cita páginas da RSSSF que não existem: tun82, tun84, tun85 e tun86 dão 404.
      - 1955/56 e 1956/57 não citam fonte para os jogos.
      - De 1986/87, a fr cita a tun87, que só tem as rodadas 13 a 26.
- Nigéria 2000 (achado nas varreduras): a linha de jogo sem placar com data ("Jasper United  -  Rangers  [May 24]") era
  lida como rótulo, e a data passava para os jogos de baixo. Três jogos voltaram à data da rodada.

**Varreduras** (cópia do banco com as 13 ligas):
- `revisao/tela/varredura.py`: 756 -> 735 achados.
  - "Clube com 2 jogos no mesmo dia": 321 -> 303.
  - "Jogo repetido": 8 -> 7.
- `revisao/tela/datas_repetidas.py`: 66 -> 65 edições.
  - Saíram a Argélia 1965/66 e o Marrocos 1999/00.
  - Entrou a Argélia 1978/79, pela própria página: o MC Alger x NA Hussein Dey adiado tem "[Feb 2]", e o MC Alger joga a
    rodada 18 no mesmo 2 de fevereiro. Sem 3ª fonte, fica como a página dá.
- `revisao/AFA/datas_fora.py`: as mesmas 4 temporadas que acabaram mesmo depois de agosto (Argélia 1991/92 e 1992/93;
  Tunísia 2011/12 e 2021/22).
- `revisao/AFC/datas_antes_r1.py`: só a RD Congo 2005/06 (COD1-003, bloco da RD Congo).

**Próximo:** África do Sul (RSA1-007, 006, 005, 002/003/004), depois Camarões, RD Congo, Angola, Sudão, Mali e
Tanzânia.

## Correções da revisão de 03/12 — África do Sul — 10/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Plano: `docs/revisao/plano-coleta-africa.md`.

**Pedido ao banco:** recarregar as 13 ligas (`egy-1`, `mar-1`, `tun-1`, `alg-1`, `rsa-1`, `nga-1`, `gha-1`, `cmr-1`,
`tan-1`, `ang-1`, `cod-1`, `sdn-1`, `mli-1`): duas regras novas do código comum mexem em rodadas e classificações de
várias ligas. Teste de carga das 13 juntas numa cópia do banco: todas "-> OK".

**Ids corrigidos:**
- RSA1-007 (rodadas):
  - Regra comum nova: numa rodada o clube joga uma vez. Quando um clube aparece 3 vezes ou mais na mesma rodada, a página
    parou de numerar e listou o resto por data. A rodada vai até o primeiro clube repetido e o resto fica sem rodada; o
    ogol preenche quando tem. Com 2 vezes (jogo refeito) fica.
  - África do Sul 2003/04: a página só numera até a rodada 13; 138 jogos ficam sem rodada.
  - África do Sul 2005/06: a página só numera até a 3ª. A rodada do ogol não fecha (rodadas 11, 41, 60; 40 jogos na 11)
    e não vale; 219 jogos ficam sem rodada.
  - 2001/02, 2002/03 e 2004/05: a página só dá as datas. 2006/07: o ogol só tem a rodada de metade dos jogos. Ficam como
    estão, anotados nas pendências da liga.
  - A mesma regra soltou a rodada parada em outras ligas: 957 jogos ao todo.
    - Tanzânia (486: 2001, 2003 a 2007).
    - RD Congo (30: 1968, 2001, 2002).
    - Camarões 2022 (18).
    - Argélia (17: 1962/63, 2008/09).
    - Marrocos (13: 1932/33, 1933/34).
    - Nigéria (13: 2007, 2017).
    - Angola (5).
    - África do Sul 1987 e 1996/97 (18).
    - Conferido por amostra: Argélia 2008/09 rodada 15 (8 jogos e depois os atrasados do RC Kouba), Camarões 2022 grupo A
      rodada 22 (6 jogos e depois os atrasados), Marrocos 1933/34 rodada 14 (4 jogos e depois os desempates).
- RSA1-006 (clube excluído): regra comum. O clube com os resultados anulados (`ANULA_CLUBE`) fica no fim da
  classificação com 0 jogos, a fonte "fora da tabela publicada: resultados anulados" e o motivo na observação. Antes
  ficava como "calculada", sem explicação. Casos:
  - Royal AM 2024/25.
  - Hassania Agadir (Marrocos 1959/60).
  - Giwa (Nigéria 2016).
  - Kagera Stars (Tanzânia 2001); Kariakoo, Pallsons e Reli Kigoma (Tanzânia 2004).
  - Angola: Kabuscorp (1998), JGM (2018), 1º de Maio (2019/20), Cuando Cubango (2022/23).
  - Mali 2014/15: os 4 clubes desclassificados.
- RSA1-005: 2008/09, Platinum Stars 2-1 Moroka Swallows em 15/03/2009 (a página e o ogol repetem o mando do 1º turno; a
  matriz da Wikipédia en e o transfermarkt dão Platinum Stars 2-1 e 0-0 no 1º turno), com os autores na ordem certa.
- RSA1-002, 003, 004 (D-66 b):
  - Highlands Park (1959) só de 1978 a 1982.
  - Highlands Park (1990) em 1991 e 1992.
  - 1993: Welkom Eagles.
  - Fairway Stars (1991, 1992) = Free State Stars.
  - PUBS de 1990 = Rangers (África do Sul), separado do Pimville United Brothers de 1971-1974.

**Varreduras** (cópia do banco com as 13 ligas): `revisao/tela/varredura.py` 735 achados e
`revisao/tela/datas_repetidas.py` 65 edições, os mesmos do bloco anterior (nenhuma das duas olha rodadas).
`revisao/AFA/datas_fora.py`: as mesmas 4 temporadas. `revisao/AFC/datas_antes_r1.py`: só a RD Congo 2005/06 (COD1-003).

**Próximo:** Camarões (CMR1-002, 003, 004, 001), depois RD Congo, Angola, Sudão, Mali e Tanzânia.

## Correções da revisão de 03/12 — Camarões — 10/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Plano: `docs/revisao/plano-coleta-africa.md`.

**Pedido ao banco:** recarregar `cmr-1`. Teste de carga das 13 ligas juntas numa cópia do banco: todas "-> OK".

**Ids corrigidos:**
- CMR1-002: o leitor da lista de campeões agora lê o "[runners-up: ...]". Vices de 1975/76 (Racing Bafoussam), 1976/77
  (Caïman Douala) e também 1967 (Caïman Douala), com o formato "sem jogos (só o campeão e o vice)".
- CMR1-003: 2020/21 e 2022, a fase passa a ser "Disputa do 3º lugar" (mata-mata, jogo único), entre a semifinal e a
  final; antes era "Jogos de classificação", em 2º lugar.
- CMR1-004: sem mudança. Fica a data da RSSSF em Camarões 2017 e 2018 e na Nigéria 2008/09.
  - A única 3ª fonte achada dá a data da RSSSF: a Wikipédia en de 2017, Union Douala 3-3 YOSA em 22/03; o ogol dá 12/03.
  - O worldfootball.net recusa o acesso (402). A Wikipédia en de 2018 e a da Nigéria 2008-09 não têm os jogos.
  - Anotado nas pendências da liga.
- CMR1-001 (D-66 b): Botafogo de Buéa (2004) e Botafogo de Douala (2015-2016) são dois clubes. "(Buéa)" no nome diz qual
  é, como "(Moungo)" e "(Menoua)" no Aigle Royal.

**Varreduras** (cópia do banco com as 13 ligas):
- `revisao/tela/varredura.py`: 735 -> 733. Saíram as 2 "fase fora de ordem" de Camarões (2020/21 e 2022).
  - Os 2 "pódio x final" dessas temporadas ficam como falso positivo: a varredura toma a última fase pela data, que é a
    disputa do 3º lugar; o campeão e o vice são os da final.
  - Os vices novos (1967, 1975/76, 1976/77) entram em "na classificação sem jogar", como os campeões dessas edições
    sem jogos.
- `revisao/tela/datas_repetidas.py`: 65 edições, as mesmas.

**Próximo:** RD Congo (COD1-003, 004, 001, 002, 007, 009), depois Angola, Sudão, Mali e Tanzânia.

## Correções da revisão de 03/12 — RD Congo — 10/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Plano: `docs/revisao/plano-coleta-africa.md`.

**Pedido ao banco:** recarregar `cod-1`. Teste de carga das 13 ligas juntas numa cópia do banco: todas "-> OK". As
outras 12 ligas não mudaram com a regra nova de grupo (conferido jogo a jogo).

**Ids corrigidos:**
- COD1-003 (2005/06):
  - Os grupos A, B, C e 4 separados. O título "Group B (stade de la Kenya, Lubumbashi)" era longo demais para o padrão
    de grupo; agora o padrão comum aceita o local entre parênteses.
  - O "LINAFOOT Final Tournament 2006" é a "Fase final".
  - O trecho acaba antes do jogo da Uniffac e da liga de Kinshasa: o SC Cilu x AS Dragons saiu.
  - Todos os jogos em 2006 (de 08/01 a 19/09), e SC Cilu x DC Motema Pembe em 26/03 e 05/04.
  - A preliminar agora vem antes da 1ª fase: nível -1 das "Eliminatórias". Quem caiu nela fica abaixo de quem jogou a
    1ª fase, e a 1ª fase vai por posição no grupo e pontos. Isso também corrige a ordem em 2004, 2005 e 2006/07.
  - Os grupos também apareceram em 2006/07 (5 grupos) e 2008/09 (2ª fase em grupos A e B).
- COD1-004 (2010): Primeira fase em 6 grupos regionais (Kinshasa, Matadi, Mbuji-Mayi, Lubumbashi, Goma, Kisangani),
  Segunda fase em grupos A e B e Fase final. O trecho deixava os jogos da fase final no grupo B. Divergências com as
  tabelas: 2 -> 0.
- COD1-001 (2015/16 a 2017/18): grupos "Est", "Ouest" e "Centre-Sud" da "zone de développement" (antes "DE").
- COD1-002 (1998): o "Final Regional Qualification Tournament" é "Eliminatórias", antes da fase final (não "Final").
- 2007/08 (achado nas varreduras): o jogo de classificação de Katanga (02/12/2007) vai nas Eliminatórias, e a
  "Qualifying Round (Second Stage)" vira a Segunda fase, com 6 grupos (antes, misturada nas Eliminatórias).
- COD1-007 (1971): sem mudança. A página da temporada da RSSSF diz "Renaissance later renamed Tshipepele" (Kananga);
  só a Wikipédia fr da copa diz Kisangani. A explicação está no relatório.
- COD1-009 (artilheiros): entram 2003, 2006/07, 2007/08, 2013 e 2015/16, da lista da Wikipédia fr onde ela se confirma
  (a RSSSF dá o mesmo, ou a linha cita fonte).
  - O 2000 da fr (Bazilepo, Kin City, 19) é o artilheiro da liga de Kinshasa na página da RSSSF, não o do campeonato
    nacional: fica de fora.
  - 2004 e 2005: a RSSSF dá outro artilheiro.
  - As outras temporadas da fr não citam fonte.

**Varreduras** (cópia do banco com as 13 ligas):
- `revisao/tela/varredura.py`: 733 -> 727. Saíram o "Final com jogos demais" e o "classificação x fase final" de 1998;
  "fase fora de ordem" da RD Congo 6 -> 2.
- `revisao/tela/datas_repetidas.py`: 65 edições, as mesmas.
- `revisao/AFC/datas_antes_r1.py`: nenhum caso (a RD Congo 2005/06 saiu).
- `revisao/AFA/datas_fora.py`: as mesmas 4 temporadas.

**Próximo:** Angola (ANG1-007, 003 a 006, 008, 009), depois Sudão, Mali e Tanzânia.

## Correções da revisão de 03/12 — Angola — 10/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Plano: `docs/revisao/plano-coleta-africa.md`.

**Pedido ao banco:** recarregar `ang-1`. Teste de carga das 13 ligas juntas numa cópia do banco: todas "-> OK". Na carga,
5 cadastros antigos ficam sem jogo e são apagados: Desportivo da TAAG, Diabos Verdes, Leões de Luanda, Estrela Vermelha
e Mambroa do Huambo, que agora são o ASA de Luanda, o Sporting de Luanda e o Benfica do Huambo.

**Ids corrigidos:**
- ANG1-003, 004, 005 (D-66 c):
  - ASA de Luanda = Desportivo da TAAG (1979-1991; vice de 1980 e 1981).
  - Sporting de Luanda (Luanda, não Huambo) = Diabos Verdes (1979-1980) = Leões de Luanda (1981-1986).
  - Benfica do Huambo = Estrela Vermelha (1979) = Mambroa do Huambo (1980-1988).
  - Nenhum clube duplicado na mesma temporada.
- ANG1-006 (D-66 c): Desportivo da Chela e Benfica do Lubango ficam separados, sem mudança.
- ANG1-007: cidades de 1979 pela lista de participantes da RSSSF:
  - Vitória AC, Cuíto (Bié);
  - Luta, Cabinda;
  - Diabos Negros, Ndalatando (Cuanza Norte);
  - 14 de Abril, Luena (Moxico);
  - Construção e Habitação, Uíge.
- ANG1-008: os artilheiros das 47 temporadas (48 linhas: 2002 tem dois).
  - Fonte: a tabela "Títulos por edição" da Wikipédia pt (Girabola), conferida com os "Topscorer" das páginas da RSSSF.
  - Mesmo artilheiro e mesmos gols nas duas em 33 temporadas.
  - Onde diferem, vale a RSSSF:
    - 1996: César Caná 15 (pt 16).
    - 1998: Alberto Ferreira "Betinho" 14 (pt "Beto").
    - 2002: Flávio e Loló, 16 cada (pt só o Flávio).
    - 2003: André 12 (pt Mateus).
    - 2007: Manucho 15 (pt 14).
    - 2023/24: Benarfa 15 (pt 14).
    - 2025/26: Dagó 18 (pt 17).
  - Sem "Topscorer" na RSSSF, só a pt: 2009 (a RSSSF só até a rodada 13), 2010, 2013 a 2015, 2017, 2018 e 2018/19.
- ANG1-009 (1994): sem mudança. A ordem fica a da RSSSF (D-19, sem o regulamento), com a explicação no relatório.

**Varreduras** (cópia do banco com as 13 ligas): `revisao/tela/varredura.py` 727 e `revisao/tela/datas_repetidas.py`
65 edições, os mesmos números; só mudaram os nomes dos clubes juntados.

**Próximo:** Sudão (SDN1-002, 005, 006 e o aviso da D-44), depois Mali e Tanzânia.

## Correções da revisão de 03/12 — Sudão — 10/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Plano: `docs/revisao/plano-coleta-africa.md`.

**Pedido ao banco:** recarregar `sdn-1` e `cod-1` (só o texto do formato mudou na RD Congo). Teste de carga das 13 ligas
juntas numa cópia do banco: todas "-> OK".

**Ids corrigidos:**
- SDN1-002: vice de 1965, o Al-Shati de Atbara (clube novo, da lista de campeões da RSSSF).
- SDN1-005: 2009, Al-Ahli de Wad Medani 1-1 Hay Al-Arab e Al-Hilal de Kaduqli 3-2 Hay Al-Arab ficam com o placar da
  RSSSF, que fecha com a tabela da página. A observação diz que a Wikipédia en (e o ogol, no primeiro) dá 1-0 e 3-0.
- SDN1-006: nome das edições até 1991, "Campeonato Sudanês (Shield)", não mais em francês.
- SDN1-003 (D-44): fica a lista da RSSSF.
  - A observação da competição abre com o aviso: a contagem de títulos usada no Sudão (as Wikipédias en, fr e ar e a
    imprensa) difere nos anos 1960 e 1970 e em 1988.
  - 1988 tem a nota: as três Wikipédias dão o Al-Mawrada.
- SDN1-001 (D-28): 2026 fica com o Al-Hilal de Omdurman. Conferido em 10/12/2026: o Al-Merreikh anunciou o recurso ao
  CAS, mas não há decisão publicada. A pendência da liga diz para conferir de tempos em tempos.
- Achado no caminho (todas as ligas): a edição sem jogos com campeão e vice dizia "sem jogos (só o campeão)". Agora diz
  "sem jogos (só o campeão e o vice)" quando a edição tem vice: 22 edições do Sudão e 18 da RD Congo. Nas outras ligas
  não mudou nada.

**Varreduras** (cópia do banco com as 13 ligas): `revisao/tela/varredura.py` 727 e `revisao/tela/datas_repetidas.py`
65 edições, os mesmos números (o vice novo de 1965 entra em "na classificação sem jogar", como o campeão).

**Próximo:** Mali (MLI1-004, MLI1-003 pela D-45), depois Tanzânia.

## Correções da revisão de 03/12 — Mali e Tanzânia (fim do plano) — 10/12/2026

Para o agente 1 (banco e painel) e o agente de revisão. Plano: `docs/revisao/plano-coleta-africa.md`.

**Pedido ao banco:** recarregar `mli-1` e `tan-1`. Teste de carga das 13 ligas juntas numa cópia do banco: todas "-> OK"
(o Mali passa a 57 edições).

**Ids corrigidos:**
- MLI1-003 (D-45 B): 1993/94 entra como edição só com o campeão, o Stade Malien. A fonte do título fica na classificação
  e na observação da edição.
  - A RSSSF dá a temporada como não disputada (Copa Africana de 1994).
  - A página da FIFA (FIFA+, "The path of Stade Malien to the Ligue 1 Pro Orange 2024/25 title") chama o título de
    2024/25 de 24º do Stade Malien, empatado com o Djoliba. A página dá 503 para leitura direta; o texto foi conferido
    pelo índice da busca. A Wikipédia en também lista "2024–25 Stade Malien (24)".
  - Com 1993/94, o pacote conta 24 títulos do Stade Malien até 2024/25, como a FIFA.
  - 1990/91 continua sem campeão.
- MLI1-004: artilheiros das 9 temporadas em que a página da RSSSF traz o "Topscorer", logo depois da última rodada da
  liga: 1998/99, 2000/01, 2002, 2002/03, 2004, 2005, 2007, 2008/09 (dois empatados) e 2021/22.
- TAN1-002 (2001): o grupo de cada jogo sai das tabelas, porque a página troca o rótulo "Group A"/"Group B" em 21 jogos.
  - O clube fora das tabelas fica no grupo dos adversários. É o Kagera Stars, excluído, com os jogos anulados.
  - Pela mesma regra, os 38 jogos anulados dos três clubes excluídos de 2004 também ganharam o grupo.
  - Divergências com as tabelas: 0.
  - As rodadas paradas de 2001 já tinham saído no bloco da África do Sul (regra da rodada parada).
- TAN1-003: artilheiros onde a fonte se confere:
  - da RSSSF, 2005 (Semmy Kessy, 15) e 2008/09 (Boniface Ambani, 18, que a fr confirma);
  - da Wikipédia fr, onde a linha cita fonte (BeSoccer, wasomiajira): 2020/21 a 2023/24.
  - As outras linhas da fr ficam de fora. A fr de 2005 dá o Abdallah Juma (25), que a RSSSF dá como artilheiro só do
    Super Eight de 2003.
  - As listas da RSSSF de 2002 e 2003 são só da fase final, a de 2004 é parcial e a de 2007/08 não dá os gols.

**Varreduras** (cópia do banco com as 13 ligas):
- `revisao/tela/varredura.py`: 727 -> 728. O achado novo é a edição de 1993/94 do Mali em "na classificação sem jogar",
  como as outras edições só com o campeão.
- `revisao/tela/datas_repetidas.py`: 65 edições.
- `revisao/AFA/datas_fora.py`: as mesmas 4 temporadas.
- `revisao/AFC/datas_antes_r1.py`: nenhum caso.

**Plano da revisão de 03/12 concluído nas 13 ligas.**
- O que fica:
  - Sudão 2026: o CAS ainda não decidiu (D-28; conferir de tempos em tempos).
  - MLI1-001 é do painel (agente 1).
  - Os falsos positivos das varreduras explicados em cada bloco.
- Varredura de coerência ao longo do plano: 945 -> 728 achados.
- Próximo da coleta: `civ-1` (Costa do Marfim). O escopo foi proposto em 09/12 e ainda espera o ok do Guilherme.

## Reconferência da revisão (10/12) — consertos de antes de voltar a coletar — 11/12/2026

Para o agente de revisão e o agente 1. Parecer: `docs/revisao/reconferencia-2026-12-10.md` (seção 8).

**Pedido ao banco:** recarregar as 13 ligas (`egy-1`, `mar-1`, `tun-1`, `alg-1`, `rsa-1`, `nga-1`, `gha-1`, `cmr-1`,
`tan-1`, `ang-1`, `cod-1`, `sdn-1`, `mli-1`): as três correções são do código comum ou das 13 cópias de `autores.py`.
Teste de carga das 13 juntas numa cópia do banco: todas "-> OK".

**1. Datas** (`rsssf_africa.acerta_anos`):
- Regra nova `_rodadas_em_ordem`:
  - As rodadas andam para frente. A rodada cuja data do meio fica mais de 120 dias antes das rodadas de antes vai para
    o ano de fim, se lá fica em ordem.
  - A data do meio é a mediana de baixo, para os adiados não puxarem.
  - O jogo do ano de início que fica mais de 60 dias antes da própria rodada também vai, sem passar do fim da fase.
- Ano escrito no cabeçalho ("[Oct 18, 2020]"): fica (`Jogo.ano_fixo`).
- Corrigidos:
  - RC5-072 e EGY1-001: Egito 2019/20, 103 jogos; mais 3 adiados de 2018/19.
  - MAR1-003: Marrocos 2019/20, 61.
  - RC5-073 e TUN1-001: Tunísia 2010/11 (21), 2019/20 (63) e 1986/87 (7).
  - RC5-075: Sudão 2019/20, 70.
  - RC5-074: Argélia 1990/91 a 1992/93, 56.
  - RC5-085: Gana 2004/05, 90.
  - Fora da lista: Mali 2019/20, 11 jogos da retomada.
  - Quase todos os jogos movidos casaram com o ogol depois da troca, o que confirma o ano.
- Conferido que a regra não mexe em jogo antecipado (rsa 1999/00, 2014/15) nem em rodada com adiados (Argélia 1966/67).

**2. Autores** (as 13 cópias de `_limpa_jogador`/`_lado`/`separar` em `coleta/<slug>/autores.py`):
- RC5-079: a aspa do apelido fica quando tem par ('Mohamed Abdel Rahman "Henkesh"', '"Patou" Kabangu Mulota').
  Nenhum nome com aspa sem par nas 13 ligas.
- RC5-080, autores:
  - "Ouichaoui 63] result stood" era lido como data ("Ouichaoui" tem de 3 a 9 letras); agora só nome de mês fechado é
    data ("Marchala 49" também não é).
  - A nota colada no fim sai sem anular o jogo (`autores._corta_nota`: o que vem depois do "]", "due to", "result stood",
    cartão vermelho, "NB", "date?", "inferred").
  - Item que é só nota ("later", "date?") sai.
  - O lado só com autor desconhecido ("? (1st half)") fica sem autor, e o outro lado vale.
  - Grafias soltas: "Djabelkheir34", "71o.g", "82owngoal", "37epn", "~45", "35 seconds!", "Dob M.40".
  - Voltaram os autores dos jogos do parecer: MC Oran 0-3 OMR El Annasser, USM Annaba 4-1 CS Constantine, RC Kouba 3-3
    CA BBA, os de Angola 2005, AC Mbilingos 1-6 TP Mazembe (os 6 do visitante), AS Maniema Union 1-2 TP Mazembe e
    outros.
- RC5-080, lixo: nenhum "result stood", "revoked", "later", "date?" ou cartão como jogador nas 13 ligas.
- RC5-080, `gols_texto`: nenhum com texto de nota. Ele é gravado sem a nota (`autores.sem_nota`), e o que é só nota fica
  vazio.
- Os jogos que ainda aparecem como "sem autor" contra o pacote de 03/12 tinham lixo no lugar do autor: "later", "date?",
  "Jun 30?", "Oct 1-14?", "May 30] to pitch invasion...". Nenhum autor de verdade se perdeu.
  - Única exceção, Tunísia 2010/11 Olympique Béja 2-1 AS Marsa: o texto da página não separa mandante e visitante e fica
    só no `gols_texto`.

**3. Regressões pequenas:**
- RC5-081: África do Sul 1993, Welkom Eagles 20º "rebaixado". O `SITUACAO_FIXA` agora nomeia o Welkom Eagles.
- RC5-087: Tanzânia 2002, Bandari 2-0 Polisi Morogoro (dado), com a observação inteira.
  - Regra comum nova: a linha "[Jun 16]        Police players, awarded 2-0 to Bandari?]" é a data dos jogos de baixo e,
    na coluna da direita, o fim da nota do jogo de cima, que ficou com o "[" aberto.
  - A mesma regra completou cerca de 100 outras observações cortadas nas 13 ligas, por exemplo "Ferrovia fielded
    ineligible player" e "result stood".

**Varreduras** (cópia do banco com as 13 ligas):
- `revisao/tela/varredura.py`: 728 -> 686. "Clube com 2 jogos no mesmo dia": 303 -> 260.
- `revisao/tela/datas_repetidas.py`: 65 -> 61 edições. Saíram Egito, Marrocos, Sudão e Tunísia 2019/20.
- `revisao/AFC/datas_antes_r1.py`: nenhum caso.
- `revisao/AFA/datas_fora.py`: a Argélia de 1990/91 a 1992/93 termina em set-out do ano de fim, como o ogol, e a
  Tunísia 2011/12 e 2021/22 continuam.

**Achado no caminho (não corrigido, vai com o resto):** Gana 2008/09, Liberty Professionals 0-1 Ashanti Gold tem na
observação "Tema fielded ineligible player". É o meio da nota do jogo de cima (Tema Youth awd Eleven Wise), numa página
em duas colunas.

**Aviso ao agente 1 (15/12):** o `db/futebol.db` está com o arquivo de transação `futebol.db-journal` de 11/12 17:23 e só 2 competições na tabela `competicao`; parece uma reconstrução interrompida. Não mexi (o banco é só leitura para mim). O teste de carga e as varreduras deste bloco usaram uma cópia de 09/12 no scratchpad, e a documentação marcou "no banco" por essa cópia.

**Próximo:** o grupo "junto com a próxima liga" do parecer, com a `civ-1`:
- RC5-083 + TAN1-001 + RSA1-009;
- RC5-084, RC5-077, RC5-086, RC5-082, EGY1-008 (2000/01), NGA1-003, COD1-009, CMR1-004, RC5-076, RC5-078;
- a busca no archive.org das páginas da RSSSF que a fr cita para a Tunísia (TUN1-002).

## Recado de fim de coleta — civ-1 — 15/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `civ-1` (Campeonato Marfinense), 67 edições de 1960 a 2025/26; 5.007 jogos (todos da RSSSF; 26
   decididos fora de campo, 53 W.O. ou vitória sem placar, 33 empates sem placar, 13 abandonados); 10.372 gols, 218 com
   autor; 0 cartões; 58 clubes, todos novos; artilheiros em 15 temporadas. Fontes: RSSSF (lista de campeões, com o vice
   só em 1976; página de cada ano; lista de artilheiros de 1992 a 2004), Wikipédia em inglês (lista de campeões, de
   artilheiros e tabela das temporadas que têm artigo). O ogol e a ESPN não têm a liga.
2. **Commit:** o deste recado (`Coleta Costa do Marfim (civ-1): 67 edições, 5.007 jogos`).
3. **Teste de carga:** `civ-1: 67 edições, 5007 jogos, 58 clubes novos -> OK` (numa cópia do banco).
4. **Pedidos ao banco e ao painel:**
   - carregar o `civ-1`; **país novo: CIV (Costa do Marfim, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil até 2012, com três páginas de duas metades (1963/64, 1986/87 e 1987/88); duas metades de
     2012/13 em diante;
   - **pontos**: 3-2-1 (vitória, empate, derrota) até 1989; 2-1-0 de 1990 a 1994; 3-1-0 desde 1995;
   - **35 edições "sem jogos"** (28 só com o campeão, 1976 com o campeão e o vice, 6 só com a tabela: 1981, 1991, 1994,
     1995, 2011 e 2012) e **4 com "jogos incompletos"** (a final de 1963/64 e de 1984; 1986/87 só com a última rodada,
     e a classificação é a tabela de pontos da página; 1987/88 só com duas rodadas, e a classificação só tem o campeão);
   - **empate sem placar** ("drw", resultado especial **"emp"**, sem gols): 33 jogos aqui e 38 nas outras ligas
     (RC5-084, seção abaixo). O painel hoje mostra "sem placar" (o `SEM_PLACAR` do `painel/index.html` não tem "emp");
     se quiser, um rótulo "empate".
5. **Decisões tomadas:**
   - escopo: o campeonato nacional de 1960 a 2025/26, como a lista da RSSSF e a da Wikipédia (as 67 batem; o Guilherme
     aprovou em 15/12); fora 1956 e 1958 (era colonial), 2026/27 (em andamento), a copa, a supercopa e as divisões de
     baixo;
   - nomes: o nome mais usado no país, com a sigla ("ASEC Mimosas", "Africa Sports", "Stade d'Abidjan", "SOA", "AS
     Indenié"); USC Bassam = Onze Frères (campeão de 1960 e 1961); "San Pedro" até 2014 é o Séwé Sport, depois o FC
     San-Pédro; "Bouaké" até 2013 é o ASC Bouaké (o Alliance nos jogos de 1998) e depois o Bouaké FC;
   - **W.O. com dois placares** (regra da federação de 1998 a 2016: "2-0 to the winners and 0-5 against the losers"): o
     jogo fica com o placar do vencedor e a observação diz os 0-5; a tabela da RSSSF conta 0-5 para o perdedor, e a
     conferência também;
   - 1997 e 1999: os grupos da 1ª fase só têm pontos e saldo (ou só a ordem): a ordem dos clubes fora da "Super
     Division" é calculada; os rebaixados vêm da página; 2011 e 2012: o grupo do rebaixamento fecha a classificação;
   - artilheiros só onde duas fontes se conferem (como na Tanzânia): a lista da RSSSF ou a página da temporada e a
     Wikipédia; as outras linhas da Wikipédia (2006, 2010, 2012/13 em diante) ficaram de fora.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1960 a 1996 (fora as finais de 1963/64 e 1984 e três rodadas de 1986/87 e 1987/88) e os de 2011 e
     2012. Fonte que resolveria: o jornal Fraternité Matin (Abidjan) ou o arquivo da FIF;
   - o vice de 1960 a 1996, menos 1976 e os anos com tabela;
   - autores dos gols fora da fase final de 1999 e de 2008 (parte de 2009); cartões, nenhum.
7. **Onde a revisão deve olhar primeiro:** as divergências sem terceira fonte (1999 Korhogo x Bassam, 2000 SOA 4-4
   Alliance, 2003 ASEC x SOA, 2005 Stade e Stella; 2006, os 5 gols descontados do Africa); os W.O. com dois placares
   (1998, 2003, 2004, 2008, 2009, 2012/13, 2015/16); a ordem calculada de 1997 e 1999; os nomes dos jogadores com
   apóstrofo, que sai como espaço ("N Da Kouadio", como no mli-1).
8. **Próxima competição:** `lby-1` (Líbia), depois da decisão do Guilherme sobre o escopo.

## Reconferência da revisão (10/12) — grupo "junto com a próxima liga", parte 1 — 15/12/2026

Para o agente de revisão e o agente 1.

**Pedido ao banco:** recarregar as 13 ligas (`egy-1`, `mar-1`, `tun-1`, `alg-1`, `rsa-1`, `nga-1`, `gha-1`, `cmr-1`,
`tan-1`, `ang-1`, `cod-1`, `sdn-1`, `mli-1`) com a `civ-1`: as mudanças são do código comum ou das 14 cópias de
`conferir.py`/`importar.py`. Teste de carga das 14 numa cópia do banco: todas "-> OK".

**RC5-084 (empate sem placar):** "A drw B" (e "tie", "draw") entra como jogo, com o resultado especial **"emp"** e sem
gols; a conferência conta o empate (sem gols). 71 jogos nas 14 ligas: mar 2, nga 4, cmr 1, tan 16, cod 1, mli 14, civ 33.
Os exemplos do parecer entraram: mali00:83-86, tanz02:73, tanz03:386, maro34:47/48. O esquema do banco não restringe o
`resultado_especial`; o painel põe o jogo na aba Jogos, fora das contas (como os outros sem gols, D-36).

**Leitor comum (achado com a `civ-1`, vale para as 14):**
- nota em duas colunas: o resto da nota do jogo de cima também vem na linha do jogo de baixo, na de autores, num título
  ou sozinho bem recuado; antes ele virava nota do jogo errado (ex.: Costa do Marfim 2004, Sabé 0-0 Séwé virava 0-5).
  Completou umas 500 observações cortadas, acertou a data de ~40 jogos (o cabeçalho "[Jul 15]   failure; award of 0-3"
  era engolido pela nota) e alguns placares dados: nga 2002 (Ports 1-1 Enyimba voltou; Sharks 3-0 Gombe dado), cod 2003
  (Lupopo 3-0 St Luc, que estava como abandonado), cmr 2001 (Coton 3-0 Kumbo dado), alg 1998/99 (Boufarik 0-3 Tlemcen);
- "awarded 1-0 to X": a vitória é do clube nomeado (antes ia para o mandante);
- "against both" / "against them" (derrota para os dois) sai sem placar sozinho: ang 2000, cmr 2014 (antes 0-0, contado
  como empate), cod 2013, 2015/16, 2016/17, 2023/24, 2025/26;
- "refused to continue" não é "jogo continuado" (gha 1999: o Okwahu x Goldfields abandonado voltou, com o replay).
- Divergências com a tabela publicada só caíram: mar 107 → 103, alg 367 → 365, cmr 29 → 25, cod 23 → 22, mli 13 → 12;
  as outras, iguais.

**RC5-104 / D-44 (aviso 10 do agente 1):** a observação da edição de 1988 do `sdn-1` agora diz que as Wikipédias en,
fr e ar dão o Al-Mawrada (Al-Mourada) campeão e que vale a RSSSF (Al-Hilal de Omdurman, Al-Merreikh vice). Recarregar
o `sdn-1` (já está na lista acima).

**Ainda por fazer neste grupo:** RC5-083 + TAN1-001 + RSA1-009; RC5-077, RC5-086, RC5-082, EGY1-008, NGA1-003,
COD1-009, CMR1-004, RC5-076, RC5-078; a busca no archive.org para a Tunísia (TUN1-002).

## Reconferência da revisão (10/12) — grupo "junto com a próxima liga", parte 2 — 15/12/2026

Para o agente de revisão e o agente 1.

**Pedido ao banco:** recarregar `mar-1`, `tun-1`, `alg-1`, `rsa-1`, `nga-1`, `gha-1`, `cmr-1`, `tan-1`, `ang-1`, `cod-1`,
`mli-1` e `civ-1` (o `egy-1` e o `sdn-1` não mudaram de jogos). Teste de carga das 14 numa cópia do banco: ver abaixo.

**RC5-083 + TAN1-001 (cabeçalho sem dia):** "[later]", "[played later?]", "[dates unknown]", "[date?; postponed ...]",
"[no date available]", "[replay]", "[May ?]", "Postponed Matches", "Moved Matches [inferred, home/away unknown]",
"Inferred Results [home/away unclear; Apr/May]", "Second Replay [May ?]" e o título de mata-mata sem data ("Semifinals")
deixam os jogos de baixo sem data (antes herdavam a de cima; o ogol preenche quando tem). O que o cabeçalho diz além da
data ("postponed due to death Kwara coach", "inferred", "home/away not known") vai para a observação desses jogos. Nas 14
ligas: 172 jogos sem a data falsa (tan 75, rsa 36, nga 14, cod 12, mli 8, gha 7, mar 7, alg 6, ang 3, cmr 2, civ 1, tun
1); de quebra, 16 "autores" que eram o cabeçalho ("Played", "Moved Matches", "dates unknown", "May ?") saíram. A lista da
revisão (`revisao/RC5/AF2/rotulo_herda.txt`, 124 jogos) caiu para 6, que ficam: 3 da tan 2002 (sob "Round 5 [May
11-14]", o 1º dia do intervalo; o "Group D ... score stood?]" é o resto de uma nota) e 3 "[date?]" com a data do ogol (tan
2016/17, mli 2009/10). Na tan-1, os clubes com 2 ou mais jogos no mesmo dia caíram de 55 para 7 (com 3 ou mais, de 10 para
0).

**RSA1-009:** os 8 jogos que faltavam ("[data]" seguido da continuação da nota) já tinham a data certa com a parte 1
(nota em duas colunas): rsa 2006/07 Thanda 0-0 Swallows 17/09, nga 2004 Tornadoes 1-0 Plateau 06/06, nga 2007/08 Gombe
2-0 Wikki 20/04, gha 2001 Hearts 3-0 Ashanti Gold 12/09, cmr 2007 Canon 0-1 Astres 30/05, cmr 2007/08 Inter Lion 2-2
Fovu 23/03, cmr 2015 Astres 1-2 Bamboutos 25/03, cmr 2024/25 Union Douala 0-0 Fortuna 24/04.

**Achado novo (sem id): "A bt B [nota]".** O leitor de cada liga punha o "[bt]" depois da nota da linha e o jogo saía
como W.O., com a nota embaralhada ("W.O.: vitória do Alliance Bouaké ...; by 1 goal?]  [lt"). Agora a marca e a nota
ficam juntas e o jogo sai como "vitória ... sem placar conhecido (a página diz só quem venceu); by 1 goal?". 55 jogos em
7 ligas (civ 28, tan 9, gha 7, cmr 4, cod 4, mli 2, mar 1); o resultado especial continua o mesmo (`wo_m`/`wo_v`), muda
só a observação. O "V-D"/"D-V" do mli-1 (2000/01) entra igual.

Nenhum placar nem resultado especial mudou; as divergências com a tabela publicada ficaram iguais nas 14 ligas.

**Ainda por fazer neste grupo:** RC5-077, RC5-086, RC5-082, EGY1-008, NGA1-003, COD1-009, CMR1-004, RC5-076, RC5-078; a
busca no archive.org para a Tunísia (TUN1-002).

## Reconferência da revisão (10/12) — grupo "junto com a próxima liga", parte 3 — 15/12/2026

Para o agente de revisão e o agente 1.

**Pedido ao banco:** recarregar `egy-1`, `rsa-1`, `nga-1`, `ang-1`, `cod-1` e `sdn-1`. Teste de carga das 6 numa cópia
do banco: todas "-> OK".

- **RC5-077 (ang 2007):** a linha do Atlético do Namibe ("25  4  4 18", soma 26) é consertada no `CONSERTA_TEXTO`: 13º
  Atlético do Namibe rebaixado (linha da tabela), 14º Juventude do Moxico.
- **RC5-076:** `ano_fim` 1980 em Angola 1979 e 2001 no Sudão 2000 (a temporada continua "1979" e "2000"); nenhum jogo
  mudou.
- **RC5-082 (nga 1995):** observação da edição ("a RSSSF só traz a tabela de antes do fim da temporada; vice Gombe United
  pelo texto da RSSSF (decisão D-57 b)") e da linha do Gombe United.
- **RC5-086 (nga 2001):** a barragem de dezembro sai do pacote (como o NGA1-002): 3 jogos a menos, 16 clubes (o Bendel
  United sai), observação da edição explica. **A mais:** a página diz "Yobe Stars, Plateau United, Jasper and Jigawa
  Golden Stars will play next season on Division I": Jigawa, Plateau e Jasper deixam de estar "rebaixado" (a tabela diz
  "Relegated" antes da barragem); o Katsina continua rebaixado.
- **EGY1-008 (2000/01):** El-Qanah 0-1 Al-Mokawloon (15/09) e Dina Farms 0-1 Al-Masry (28/09) com o mando do ogol e do
  transfermarkt (a RSSSF repetia o mando da volta); a observação diz o que a RSSSF dava; os dois agora casam com o ogol.
  O Al-Ittihad x Sohag fica como na página, explicado no relatório: o ogol não tem os jogos do Sohag (o "Team" do ogol é
  outro clube) e o transfermarkt bloqueia o acesso daqui, então não deu para conferir o que a revisão viu.
- **NGA1-003 (rsa 1971-1995):** campeão conferido com o "Palmarès" da Wikipédia fr (coluna NPSL até 1984, NSL de 1985 a
  1995): 25 de 25 iguais; nenhuma edição com "Wikipédia: -". Achado: os artigos `en_1977` a `en_1988` guardados em
  `data/coleta/rsa-1/wikipedia/` são da liga australiana de mesmo nome (não são usados para nada).
- **RC5-078 (cod):** a 2ª mão da final de 2001 em 2001-10-30 ("[Lubumbashi, Oct 30]"); "[played before Jul 14]" (2002,
  TP Mazembe 0-1 Lupopo e Cilu bt Makinku) e "[Jul 24 - moved forward to a date before Jul 22]" (2003, Bankin 2-2
  Malekesa) deixam os jogos sem data, com o texto na observação. Fica: a 2ª mão de 2001 com a rodada 6 (a da 1ª fase).
- **TUN1-002 (archive.org):** nenhuma cópia de `tablest/tun82`, `tun84`, `tun85` e `tun86` (as páginas que a fr cita),
  nem no rsssf.org nem no rsssf.com; do rsssf.com só há `tun81`, `tun83` e `tun87` a `tun89`, que a coleta já tem. As
  edições seguem só com a tabela final (D-61 estrita).

Nenhuma divergência com a tabela publicada mudou nas 6 ligas.

**COD1-009:** o Guilherme decidiu em 16/12 manter os artilheiros só onde duas fontes se conferem (como na tan-1 e na
civ-1); as linhas da fr sem fonte citada ficam de fora. **Fica esperando:** CMR1-004 (3ª fonte
para as datas de cmr 2017/2018 e nga 2008/09: o footballdatabase.eu e o transfermarkt bloqueiam o acesso; a RSSSF bateu
com a Wikipédia en nos 2 jogos conferidos).

## Recado de fim de coleta — lby-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `lby-1` (Campeonato Líbio), 54 edições de 1963/64 a 2025/26 (51 com campeão e 3 não terminadas:
   1978/79, 2010/11, 2018/19); 5.859 jogos (5.543 da RSSSF, 316 do ogol em 2025/26; 49 decididos fora de campo, 2 com só
   o vencedor, 4 abandonados, 80 não jogados ou anulados); 12.958 gols, 3 jogos com autor; 0 cartões; 76 clubes, todos
   novos; nenhum artilheiro. Fontes: RSSSF (lista de campeões, sem vice; página de cada temporada), ogol (liga-libia:
   conferência de 2009/10 e de 2020/21 em diante; a base dos jogos de 2025/26), Wikipédia em inglês (lista de campeões e
   tabela de 49 temporadas, a terceira fonte).
2. **Commit:** o deste recado (`Coleta Líbia (lby-1): 54 edições, 5.859 jogos`).
3. **Teste de carga:** `lby-1: 54 edições, 5859 jogos, 76 clubes novos -> OK` (numa cópia do banco).
4. **Pedidos ao banco e ao painel:**
   - carregar o `lby-1`; **país novo: LBY (Líbia, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: duas metades, fora 1966/68 (uma edição de 1966 a 1968), 1987, 2000, 2016 e 2021 (ano civil);
   - **pontos**: 2-1-0 até 1985/86 e em 1992/93; 3-2-1 em 1987 e 1991/92; 3-1-0 desde 1993/94;
   - **6 edições "sem jogos"** (só o campeão: 1988/89, 1989/90, 1990/91, 1994/95, 1995/96, 1997/98), **5 com "jogos
     incompletos"** (1987/88 só com o campeão na classificação; 1993/94 e 1996/97 só com o jogo do título; 1998/99 só
     com a rodada 10; 2000 com parte das rodadas) e **3 não terminadas, sem campeão** (1978/79 sem jogos; 2010/11 só com
     a tabela no abandono; 2018/19 com os jogos até o abandono);
   - fases novas: "Hexagonal final" em 2024/25 (o playoff do título, 6 clubes, com rodadas, depois dos grupos da fase
     final; nível acima da fase final).
5. **Decisões tomadas:**
   - escopo: o campeonato nacional desde 1963/64, como a lista da RSSSF (aprovado pelo Guilherme em 16/12); os anos sem
     campeonato não são edição; fora os regionais de antes de 1963, a copa, a supercopa, as divisões de baixo e a liga da
     base aérea de Wheelus (1967/68, na mesma página de 1966/68);
   - 1978/79: sem campeão (RSSSF "not finished"); a Wikipédia dá o Darnes "after a vote by the LFF": fica na observação
     (decisão do Guilherme, 16/12, como a D-44);
   - nomes: a transliteração da RSSSF recente, com a cidade quando o nome se repete ("Al-Ahli de Trípoli", "Al-Ahli de
     Benghazi", "Al-Ittihad de Trípoli", "Al-Ittihad de Misrata"); "Al-Ahli" sozinho pela tabela do ano; Al-Shurta =
     Ittihad Al-Shurta = Polic; Al-Ittihad Al-Askari = Military Union (ogol);
   - 2007/08: a repescagem do 13º com três clubes da 2ª divisão fica fora (como o NGA1-002 e o RC5-086); 2005/06: o grupo
     de acesso e rebaixamento fica (10 clubes da 1ª divisão e 2 da 2ª, que entram na classificação);
   - 2025/26: os jogos vêm do ogol (a RSSSF só tem as tabelas e a final); 1992/93: os jogos vêm da tabela de confrontos.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos de 1988/89 a 1990/91, 1994/95 a 1997/98 e a maior parte de 1987/88, 1993/94,
   1996/97, 1998/99 e 2000 (fonte que resolveria: o arquivo da federação líbia ou jornais de Trípoli e Benghazi); o vice
   (a lista não tem; sai da tabela onde há); os autores dos gols (as páginas quase não trazem); cartões, nenhum.
7. **Onde a revisão deve olhar primeiro:** 1992/93 (a tabela de confrontos não fecha com a tabela final em nenhum clube);
   2025/26 (ogol x tabela da RSSSF: 5 jogos sem placar no ogol e alguns placares diferentes); as divergências pequenas
   de 1968/69, 1983/84, 2002/03 e 2003/04; o mando repetido na página em alguns pares (2000, 2003/04, 2008/09, 2017/18,
   2021/22); 2005/06 (os dois clubes da 2ª divisão na classificação); a identidade do Al-Bashaer (1982/83) x Al-Bashayer
   (2023/24), do Al-Wiffak de Benghazi (1998/99) x Al-Wifaq de Sabratha e do Al-Tahra (2001/02) x Al-Thahra (2021/22),
   que ficaram separados.
8. **Próxima competição:** `cgo-1` (Congo), depois da decisão do Guilherme sobre o escopo.

País novo: Líbia (LBY).

## Recado de fim de coleta — cgo-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `cgo-1` (Campeonato Congolês, Congo-Brazzaville), 53 edições de 1961 a 2025 (49 com campeão e 4
   sem campeão: 1994, 2014 e 2015 abandonados; 2025, o "ad hoc tournament" abandonado); 3.290 jogos (todos da RSSSF; 39
   decididos fora de campo, 16 W.O. ou vitória sem placar, 9 empates sem placar, 11 abandonados, 49 não jogados); 7.187
   gols, 114 jogos com autor; 0 cartões; 93 clubes, todos novos; nenhum artilheiro. Fontes: RSSSF (lista de campeões, com
   o vice e, de 1967 a 1977/78, o 3º; página de cada temporada de 1976 em diante), Wikipédia em inglês (lista de
   campeões, 52 de 53 iguais). O ogol não tem a liga.
2. **Commit:** o deste recado (`Coleta Congo (cgo-1): 53 edições, 3.290 jogos`).
3. **Teste de carga:** `cgo-1: 53 edições, 3290 jogos, 93 clubes novos -> OK` (numa cópia do banco).
4. **Pedidos ao banco e ao painel:**
   - carregar o `cgo-1`; **país novo: CGO (Congo, CAF)**, criado pelo `competicao.json` (conferir a bandeira e que não se
     confunda com a RD Congo, COD);
   - **temporadas**: ano civil, fora 1970/71, 1977/78, 1981/82, 1982/83, 2018/19, 2019/20, 2021/22, 2022/23 e 2023/24;
   - **20 edições "sem jogos"** (1961 a 1977/78 fora 1976 e 1995 a 1997: campeão e vice da lista, e o 3º de 1967 a
     1977/78; 1979 a 1991 fora 1982/83, 1988, 1989 e 1991: a classificação só com os pontos), **11 com "jogos
     incompletos"** (1982/83, 1988, 1989, 1991, 2000, 2002, 2003, 2008, 2009, 2011, 2012) e **4 sem campeão** (1994 sem
     jogos; 2014, 2015 e 2025 com os jogos até o abandono);
   - classificação "incompleta" de 1979 a 1991 (posição e pontos, sem vitórias e gols): o painel deve mostrar só o que há;
   - o clube "Etoile du Congo de Brazzaville" não é o "Etoile du Congo" da RD Congo (cod-1, Kinshasa).
5. **Decisões tomadas:**
   - escopo: o campeonato nacional desde a independência, como a lista da RSSSF (aprovado pelo Guilherme em 16/12); 2025
     (o "ad hoc tournament" abandonado, que substituiu o campeonato) entra como edição sem campeão, como 1994, 2014 e
     2015; fora o Moyen-Congo (1953 e 1958), o Stanley Pool, os regionais (a liga de Brazzaville, LIFOBRA, e as
     departamentais), a copa, a supercopa, as divisões de baixo e as repescagens;
   - 1994: o torneio de copa que a mesma página traz depois do abandono ("precise name and status not known") fica fora;
   - nomes: a RSSSF recente, com a cidade quando o nome se repete ("Inter Club de Brazzaville", "Inter Club de Dolisie",
     "AS Cheminots de Pointe-Noire", "AS Cheminots de Dolisie", "CARA" e "CARA de Djambala"); V.Club Mokanda = Victoria
     Club = Vita Club; CS La Mancha = Manchester; Tongo FC = FC Jambon;
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos de 1961 a 1991 (fora a final de 1976 e parte de 1982/83, 1988, 1989 e 1991) e
   de 1995 a 1997 (fonte que resolveria: o blog gabiotahotaho, citado pela RSSSF, o arquivo da FECOFOOT ou o jornal La
   Semaine Africaine); as vitórias, empates e gols da classificação de 1979 a 1991 (só os pontos); parte dos jogos de
   2000 a 2012; os autores dos gols fora das finais; cartões, nenhum.
7. **Onde a revisão deve olhar primeiro:** o trecho do campeonato em cada página (`edicoes._TRECHO`: as páginas misturam
   a liga de Brazzaville, as regionais, a copa e as repescagens); 2008 (só a fase nacional, de "Championnat National
   2008" em diante); a identidade do AS Kondzo x FC Kondzo e do Elecsport de Bouansa x de Nkayi, que ficaram separados;
   o "Olympic" sozinho (Nkayi em 2002 e 2003, Mouyondzi em 2008); o mando repetido de 2009, que é da própria página.
8. **Próxima competição:** `zam-1` (Zâmbia), depois da decisão do Guilherme sobre o escopo.

País novo: Congo (CGO).

## Recado de fim de coleta — zam-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `zam-1` (Campeonato Zambiano), 65 edições de 1962 a 2025/26, todas com campeão; 7.523 jogos (todos
   da RSSSF; 50 decididos fora de campo, 1 W.O., 5 empates sem placar, 16 abandonados, 12 não jogados); 15.418 gols,
   5.529 jogos com autor; 0 cartões; 72 clubes, todos novos; artilheiros em 20 temporadas (29 linhas, com os empates; contagem
   dos gols com autor, nas temporadas de 2003 em diante em que quase todos os gols têm autor). Fontes: RSSSF (lista de campeões, sem vice; página de cada
   temporada, fora 1992 e 1996), Wikipédia em inglês (campeões por clube, 65 de 65 iguais). O ogol não tem a liga.
2. **Commit:** o deste recado (`Coleta Zâmbia (zam-1): 65 edições, 7.523 jogos`).
3. **Teste de carga:** `zam-1: 65 edições, 7523 jogos, 72 clubes novos -> OK` (numa cópia do banco de 16/12, que já tem a
   civ-1, a lby-1 e a cgo-1).
4. **Pedidos ao banco e ao painel:**
   - carregar o `zam-1`; **país novo: ZAM (Zâmbia, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil de 1962 a 2019, duas metades de 2019/20 a 2025/26;
   - **pontos**: 2-1-0 até 1990; 3-1-0 desde 1991;
   - **21 edições "sem jogos"** (só o campeão, a tabela final ou a ordem dos primeiros: 1969, 1970, 1974, 1977 a 1979, 1983
     a 1996 e 1998, fora as que têm alguns jogos) e **19 com "jogos incompletos"** (1962 a 1982 com jogos, 1997, 1999,
     2000, 2001; 1972 com a tabela completa e parte dos jogos).
5. **Decisões tomadas:**
   - escopo: o campeonato nacional de 1962 a 2025/26, como a lista da RSSSF (aprovado pelo Guilherme em 16/12); fora a
     liga da Rodésia e Niassalândia de 1961 (interrompida), os regionais de antes de 1962, 2026/27 (em andamento), a copa,
     a supercopa e as divisões de baixo;
   - nomes: a RSSSF recente ("Nkana", "Zesco United", "Power Dynamos"); Nkana = Nkana Red Devils = Rhokana United; Green
     Buffaloes = Zambia Army (como a lista da RSSSF conta os títulos); o "Dynamos" de 1993 é o Power Dynamos;
   - 1999: a classificação é a "Last Table Known" (depois da última rodada) e os rebaixados vêm do texto da página;
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** a maior parte dos jogos de 1962 a 1998 (fora 1972) e as páginas de 1992 e 1996 (fonte
   que resolveria: o Times of Zambia, o Zambia Daily Mail ou o arquivo da FAZ); o vice dos anos sem tabela (a lista não
   tem); cartões, nenhum.
7. **Onde a revisão deve olhar primeiro:** 1999 (muitos jogos sem resultado; a classificação é a última tabela conhecida);
   2000 e 2001 (faltam 2 e 3 jogos; alguns placares não fecham com a tabela); 2006 (o Nkwazi por um gol); o mando repetido
   de 1972 e 1999, que é da própria página; City of Lusaka x Lusaka City Council (separados).
8. **Próxima competição:** `gui-1` (Guiné), depois da decisão do Guilherme sobre o escopo.

País novo: Zâmbia (ZAM).

## Recado de fim de coleta — gui-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `gui-1` (Campeonato Guineense), 55 edições de 1965 a 2025/26: 54 com campeão e 1997 (cancelado,
   sem campeão); 3.271 jogos (todos da RSSSF; 45 só com o vencedor, 23 decididos fora de campo, 20 empates sem placar,
   11 abandonados, 11 não jogados); 6.544 gols, 23 com autor; 0 cartões; 40 clubes, todos novos; artilheiros em 5
   temporadas (só os de duas fontes: a página da RSSSF e a Wikipédia, como no COD1-009). Fontes: RSSSF (lista de
   campeões, sem vice; páginas de 1968/69, 1987/88, 1992 e de 1998 em diante), Wikipédia em inglês (lista de campeões, 53
   casadas, 3 divergem; 6 artigos de temporada como 3ª fonte das tabelas). O ogol não tem a liga.
2. **Commit:** o deste recado (`Coleta Guiné (gui-1): 55 edições, 3.271 jogos`).
3. **Teste de carga:** `gui-1: 55 edições, 3271 jogos, 40 clubes novos -> OK` (numa cópia do banco de 16/12, que já tem a
   zam-1).
4. **Pedidos ao banco e ao painel:**
   - carregar o `gui-1`; **país novo: GUI (Guiné, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil até 2008 (fora 1967/68, 1968/69, 1987/88, 1999/00 e 2004/05, de duas metades, como as
     páginas), duas metades de 2008/09 em diante;
   - **pontos**: 2-1-0 até 1992; 3-1-0 desde 1998;
   - **25 edições "sem jogos"** (só o campeão: 1965 a 1996, fora 1968/69 e 1992, e 2004), 1992 só com a tabela final,
     1968/69 só com a final e **8 com "jogos incompletos"** (1998, 1999/00, 2001 a 2003, 2004/05, 2007, 2008);
   - nomes que já existiam no banco levam a cidade: "Satellite FC de Conakry" (o de Abidjan está na civ-1), "Milo FC de
     Kankan", "FC Renaissance de Conakry".
5. **Decisões tomadas:**
   - escopo: o campeonato nacional desde a independência, de 1965 a 2025/26, como a lista da RSSSF (aprovado pelo
     Guilherme em 16/12); fora o campeonato de antes da independência (1937 a 1957), os anos sem campeonato (1973 a 1977,
     1999), a copa, a supercopa e as divisões de baixo;
   - onde a Wikipédia diverge (1965, 1970, 1982; e os títulos de 1969 e 1973 a 1977, sem edição na RSSSF), vale a RSSSF,
     com nota (decisão do Guilherme, 16/12, como a D-44);
   - 2004: sem campeonato; o Fello Star (vencedor da copa) é o campeão pela federação, edição sem jogos (decisão do
     Guilherme, 16/12); 2019/20: abandonado depois da metade, o Horoya AC campeão pela federação (tabela do abandono);
   - identidade: Conakry II = Hafia FC, Conakry I = AS Kaloum Star (a lista da RSSSF); Conakry 2e arrondissement (1970)
     separado; CO Coyah = Académie SOAR (renomeado); Baraka SSG e AS Baraka Djoma separados (fusão de 2008);
   - 2008: o AS Kaloum Star foi excluído, com os jogos anulados (os 4 que a página marca "(?!)" também);
   - 6 consertos de texto com motivo (`CONSERTA_TEXTO`): 3 abandonados com o placar que valeu ou que foi dado, um "bt"
     trocado (2006, Kamsar x Soumba, pela tabela dos dois), uma alternativa da própria página ("or 0-1?", 2010/11) e uma
     nota partida em duas linhas (2008);
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos de 1965 a 1996 (só o campeão; a RSSSF não tem página) e a maior parte dos de
   1998 a 2008 (fonte que resolveria: o arquivo da FGF ou a imprensa de Conakry); o vice dos anos sem tabela; os
   autores dos gols (quase nenhum) e os cartões.
7. **Onde a revisão deve olhar primeiro:** 2006 (grupos + fase final, muitos jogos sem placar; a classificação abre com a
   tabela da fase final); 2008/09 (classificação só com os pontos; Espoir de Labé por 1 gol); 2009/10 (AS Baté Nafadji
   por 1 gol); 2017/18 (Hafia FC x Fello Star: a Wikipédia confirma a tabela); o mando repetido de 2012/13 a 2014/15, que
   é da página; 2004/05 e 2008 (os rebaixados ficam fora da classificação incompleta).
8. **Próxima competição:** `mtn-1` (Mauritânia), depois da decisão do Guilherme sobre o escopo.

País novo: Guiné (GUI).

## Recado de fim de coleta — mtn-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `mtn-1` (Campeonato Mauritano), 47 edições de 1976 a 2025/26, todas com campeão; 3.794 jogos
   (todos da RSSSF; 36 decididos fora de campo, 19 só com o vencedor, 15 empates sem placar, 7 não jogados, 5
   abandonados); 8.548 gols, 59 com autor; 0 cartões; 59 clubes, 57 novos (os outros dois são os convidados do Sudão de
   2024/25, que já estão no banco pela sdn-1); artilheiros em 8 temporadas (só os de duas fontes: a página da RSSSF e a
   Wikipédia, como no COD1-009). Fontes: RSSSF (lista de campeões, sem vice; páginas de 1988, 1990 a 1993, 1998, 1999 e
   de cada temporada de 2000 em diante), ogol ("Super D1": todos os jogos de 2017/18 a 2025/26, data e placar para
   conferir), Wikipédia (a lista de campeões do artigo "Super D1", 47 de 47 iguais; 9 artigos de temporada em inglês e 20
   em francês, 3ª fonte das tabelas).
2. **Commit:** o deste recado (`Coleta Mauritânia (mtn-1): 47 edições, 3.794 jogos`).
3. **Teste de carga:** `mtn-1: 47 edições, 3794 jogos, 57 clubes novos -> OK` (numa cópia do banco de 16/12, com a zam-1;
   o Al-Hilal de Omdurman e o Al-Merreikh caíram nos clubes da sdn-1, ids 7015 e 7022).
4. **Pedidos ao banco e ao painel:**
   - carregar o `mtn-1`; **país novo: MTN (Mauritânia, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **2024/25:** o Al-Hilal de Omdurman e o Al-Merreikh jogaram como convidados, fora da disputa do título: a
     classificação tem o **Al-Hilal em 1º sem situação** ("champion d'honneur", na observação) e o **campeão (FC
     Nouadhibou) em 2º**; o vice é o Chemal FC, 3º. O painel não pode tirar o campeão da posição 1: vale o `campeao` da
     edição e a situação "campeao" da classificação. Nos clubes do Sudão, a 2024/25 da mtn-1 aparece como competição
     deles (é uma liga de outro país);
   - **temporadas**: ano civil até 2005; duas metades de 2005/06 em diante, fora 2009 e 2010 (ano civil);
   - **pontos**: 2-1-0 até 1993; 3-1-0 desde 2000;
   - **20 edições "sem jogos"** (1976 a 1999: só o campeão, ou com a classificação incompleta em 1988, 1991, 1992 e 1993) e
     **5 com "jogos incompletos"** (2000 a 2004; 2001 só com o campeão; 2000, 2002 e 2004 com a classificação incompleta);
   - fases: 2005/06 (grupos + "Play-Off" e "Play-down"), 2013/14 e 2020/21 (grupos + grupos do título e do
     rebaixamento; em 2020/21 as tabelas finais somam os jogos da 1ª fase entre os clubes do grupo).
5. **Decisões tomadas:**
   - escopo: o campeonato nacional de 1976 a 2025/26, como a lista da RSSSF (aprovado pelo Guilherme em 16/12); fora a
     fase por regiões de 1973/74 a 1975 (campeão desconhecido), os anos sem campeonato (1980, 1989, 1996, 1997), a
     2026/27 (em andamento), a copa, a supercopa e as divisões de baixo;
   - 2024/25, opção A (decisão do Guilherme, 16/12): os jogos dos convidados entram e a tabela fica como a página;
   - identidade pelas notas das páginas: ASC SNIM = CF Cansado; FC Tevragh-Zeïne = FC Khaïry; Chemal FC = ASC Tidjikja =
     El Ahmedi; Nouakchott King's = ASC Zem-Zem = NASR de Sebkha; FC Ksar = ACS Ksar = ASC Sonader Ksar; ASC Police = ASC
     Corpus Police; AS Armée Nationale = AS Forces Armées (ASFA, pela lista de clubes de 1991 e 1992); separados (sem fonte
     que os junte): os cinco Trarza de Rosso, Amicale Douanes e AS Douanes, Ittihad Assaba e ASC Itihad de Sélibaby;
   - 3 consertos de texto com motivo (`CONSERTA_TEXTO`): "annulation revoked" (2010, o jogo vale), a linha do ASC
     Mauritel colada no número (2005/06) e a campanha entre parênteses do FC Ksar (2004);
   - ogol: os 13 jogos de 2017/18 com o clube "999999" (time desconhecido do ogol, nome partido) ficam de fora;
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos de 1976 a 1999 (só o campeão; a RSSSF não tem página da maioria dos anos) e
   parte dos de 2000 a 2004 (fonte que resolveria: o arquivo da FFRIM ou a imprensa de Nouakchott); o vice dos anos sem
   tabela; os autores dos gols (quase nenhum) e os cartões.
7. **Onde a revisão deve olhar primeiro:** 2024/25 (os convidados e o campeão em 2º); 2003 (as tabelas dos grupos são de
   antes do fim da 1ª fase); 2004 (a classificação é a tabela "on Oct 5", sem o ASC Gendrim e o Terrouzi FC, que
   desistiram); 2005 e 2005/06 (ASAC Concorde por 1 e 2 gols, tabelas "w/o some goals"); 2020/21 (tabelas finais com os
   jogos da 1ª fase); a identidade dos Trarza.
8. **Próxima competição:** `bot-1` (Botsuana), depois da decisão do Guilherme sobre o escopo.

País novo: Mauritânia (MTN).

## Recado de fim de coleta — bot-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `bot-1` (Campeonato Botsuanês), 51 edições de 1967 a 2025/26, todas com campeão; 5.568 jogos
   (RSSSF, e os 240 de 2011/12 do ogol; 31 decididos fora de campo, 14 só com o vencedor, 15 empates sem placar, 18
   abandonados, 7 não jogados); 14.515 gols, 359 com autor; 0 cartões; 51 clubes, todos novos; artilheiros em 4
   temporadas (só os de duas fontes: a página da RSSSF e a Wikipédia, como no COD1-009). Fontes: RSSSF (lista de
   campeões, sem vice; páginas de 1980 a 1999 em parte dos anos e de cada temporada de 1999/2000 em diante), ogol
   ("Botswana Premier League": todos os jogos de 2009/10 a 2025/26, data e placar para conferir; a base de 2011/12),
   Wikipédia (a lista de campeões do artigo "Botswana Premier League", 51 de 51 iguais, mas copiada da RSSSF; 13 artigos
   de temporada em inglês e 21 em francês, 3ª fonte das tabelas).
2. **Commit:** o deste recado (`Coleta Botswana (bot-1): 51 edições, 5.568 jogos`).
3. **Teste de carga:** `bot-1: 51 edições, 5568 jogos, 51 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `bot-1`; **país novo: BOT (Botswana, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil até 1999 e em 2003; duas metades de 1999/2000 em diante;
   - **pontos**: 2-1-0 até 1992; 3-1-0 desde 1993;
   - **24 edições "sem jogos"** (15 só com o campeão, 1980 e 1981 com o campeão e o vice, 1990, 1993 e 1994 com a
     classificação incompleta, 1988, 1992, 1997 e 1998 só com a tabela final) e **5 com "jogos incompletos"** (1999,
     1999/00, 2003, 2003/04, 2004/05);
   - **1994:** a classificação incompleta pula posições (1º, 2º, 3º, 11º e 12º, como a página): o painel não pode
     renumerar;
   - **desempates do título:** 2003 (Mogoditshane Fighters 2-1 Police XI, depois da mini liga) e 2015/16 (Township
     Rollers 5-1 Mochudi Centre Chiefs: o Chiefs terminou 1 ponto à frente na tabela);
   - nome que já existia no banco leva a cidade: "Black Lions de Gaborone" (o Black Lions da Jamaica está na jam-1).
5. **Decisões tomadas:**
   - escopo: o campeonato oficial de 1967 a 2025/26, como a lista da RSSSF (aprovado pelo Guilherme em 16/12); fora a
     liga da época colonial (1949 a 1977), os anos sem campeão conhecido (1966, 1968, 1971 a 1977), a 2020/21 (não teve
     campeonato), a 2026/27 (em andamento), as copas e as divisões de baixo;
   - decisões do Guilherme (16/12, opção A nas duas): a mini liga de transição de 1999 entra, com a nota da RSSSF ("this
     title may not be official"); 1967, 1969 e 1970 entram sem jogos;
   - 2003/04: a página só traz uma tabela "reportada", com 20 a 22 jogos por clube; o campeão (BDF XI) e o vice (Police
     XI) são os que ela dá abaixo; o Jwaneng Comets caiu na repescagem;
   - 2023/24: 12 jogos com derrota por 0-0 para os dois ("awarded 0-0 loss to both", rodadas 13 e 14 boicotadas);
   - identidade pelas notas das páginas: Extension Gunners = LCS Gunners = Lobtrans Gunners; Gilport Lions = BMC;
     Police XI = Wonder Sporting; Molepolole City Stars = Sharps Shooting Stars; MR Highlanders = BR Highlanders; Security
     Systems = Tsholofelo Rolling Boys; Union Flamengo Santos = Gabane Santos; Mochudi Centre Chiefs = Pitse Centre
     Chiefs; separados: Orapa Wanderers e Orapa United (fusão de 2012 = clube novo), Boteti e Mokgosi Young Fighters;
   - "Tafic lost 2-3" (2003, sem o adversário) fica de fora;
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos de 1967 a 1998 (só o campeão ou a tabela; a RSSSF não tem página da maioria
   dos anos) e parte dos de 1999 a 2004/05 (fonte que resolveria: o arquivo da BFA ou a imprensa de Gaborone, Mmegi e
   Daily News); o vice dos anos sem tabela; parte dos autores dos gols e os cartões.
7. **Onde a revisão deve olhar primeiro:** 2003/04 (a tabela reportada e o campeão em 1º pela página); 2011/12 (os jogos
   do ogol: seis clubes não fecham com a tabela da RSSSF por 1 a 4 gols); 1999/00 (placares incertos; a tabela final é a
   classificação); 2015/16 e 2003 (os desempates do título); 1994 (as posições puladas); a identidade dos clubes
   renomeados.
8. **Próxima competição:** `sen-1` (Senegal), depois da decisão do Guilherme sobre o escopo.

País novo: Botswana (BOT).

## Recado de fim de coleta — sen-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `sen-1` (Campeonato Senegalês), 64 edições de 1959/60 a 2025/26: 62 com campeão, 1965 (título
   não atribuído) e 2019/20 (abandonado, covid-19) sem campeão; 6.232 jogos (RSSSF, e os de 2010/11 e 2011/12 do ogol;
   137 só com o vencedor, 74 decididos fora de campo, 71 empates sem placar, 34 não jogados, 8 abandonados); 10.040
   gols, 326 com autor; 0 cartões; 62 clubes, todos novos; artilheiros em 4 temporadas (só os de duas fontes: a página
   da RSSSF e a Wikipédia, como no COD1-009). Fontes: RSSSF (lista de campeões, com o vice em três anos; páginas de
   1959/60, 1981, 1982, 1984 e de cada temporada de 1988/89 em diante, fora 1990), ogol ("Ligue 1": todos os jogos de
   2010/11 a 2025/26, data e placar para conferir; a base de 2010/11 e 2011/12), Wikipédia (a lista de campeões do
   artigo "Senegal Premier League", copiada da RSSSF; 28 artigos de temporada em inglês e 38 em francês, 3ª fonte das
   tabelas).
2. **Commit:** o deste recado (`Coleta Senegal (sen-1): 64 edições, 6.232 jogos`).
3. **Teste de carga:** `sen-1: 64 edições, 6232 jogos, 62 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `sen-1`; **país novo: SEN (Senegal, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **duas edições sem campeão** ("temporada não terminada"): 1965 (sem jogos nem classificação) e 2019/20 (com os jogos
     e a tabela do abandono);
   - **temporadas**: como as páginas (ano civil ou duas metades; a 1959/60 é a "1960" da lista, a 2021 é ano civil);
   - **pontos**: 3-2-1 em 1959/60; 2-1-0 até 1990/91; 3-1-0 desde 1991/92;
   - **27 edições "sem jogos"** (20 só com o campeão, 3 com o campeão e o vice, 1981 e 1990/91 com a tabela final,
     1982 e 1984 com a classificação incompleta) e **7 com "jogos incompletos"** (1988/89, 1991/92, 1992/93, 1993/94,
     1996, 1997, 1998);
   - fases: grupos e final ou fase final em 1993/94 a 1996, 2006, 2006/07, 2008 a 2010 e 2011/12;
   - nomes que já existiam no banco levam a cidade: "AS Douanes de Dakar" e "ASC Police de Dakar" (os da Mauritânia
     estão na mtn-1).
5. **Decisões tomadas:**
   - escopo: o campeonato nacional desde a independência, como a lista da RSSSF (aprovado pelo Guilherme em 16/12); fora
     o de antes da independência (1955/56 a 1958/59; decisão do Guilherme, como na Guiné), 1961 a 1963 (sem campeonato),
     a 2026/27, as copas e as divisões de baixo;
   - 1965 e 2019/20 entram sem campeão (decisão do Guilherme, 16/12); 1966: vale a RSSSF (Saint-Louisienne), com a
     nota de que a Wikipédia dá o Olympique de Thiès (como a D-44);
   - identidade pela lista de títulos e pelas notas das páginas: ASC Jaraaf = Diaraf = Foyer France; Sonacos = Suneor;
     Guédiawaye FC = GFC = Grand Yoff FC; US Ouakam = ESO; CSS Richard-Toll = Assur; o SEIB fica separado do Sonacos
     (os dois na liga de 1988/89, embora a RSSSF some os títulos); separados: Espoir de Saint-Louis e ASC La Linguère,
     Renaissance de Dakar e RS Yoff, Touré Kunda e Mbour Petite Côte;
   - 2006/07: o "Tournoi du CCPC" dos clubes rebeldes fica de fora; 9 jogos com 0-2 para os dois entram sem placar;
   - 1992/93: o Dial Diop SC desclassificado, com os jogos anulados; 2 consertos de texto com motivo (`CONSERTA_TEXTO`):
     a campanha do ETICS na tabela de 1996 e o "Doaunes" da final de 2008 (AS Douanes 2-1 Casa Sport);
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos de 1959/60 a 1988 (só o campeão; a RSSSF não tem página da maioria dos
   anos) e parte dos de 1988/89 a 1998 (fonte que resolveria: o arquivo da FSF ou a imprensa de Dakar, Le Soleil); o
   vice dos anos sem tabela; parte dos autores dos gols e os cartões.
7. **Onde a revisão deve olhar primeiro:** 2006/07 (os jogos de 0-2 para os dois e os clubes excluídos); 2011/12 (a fase
   final do ogol separada pela data); 1988/89 a 1998 (jogos incompletos e classificações só com os pontos); 2010/11 (os
   jogos do ogol contra a tabela da RSSSF); a identidade do SEIB e do Sonacos e a do US Ouakam e da ESO.
8. **Próxima competição:** `ken-1` (Quênia), depois da decisão do Guilherme sobre o escopo.

País novo: Senegal (SEN).

## Recado de fim de coleta — ken-1 — 16/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `ken-1` (Campeonato Queniano), 65 edições de 1961 a 2025/26: 62 com campeão, 1961 e 1971
   (abandonados) e 2021/22 (anulada) sem campeão; 8.789 jogos (todos da RSSSF; 155 decididos fora de campo, 146 não
   jogados, 47 abandonados, 17 só com o vencedor, 15 empates sem placar); 18.427 gols, 2.288 com autor; 0 cartões; 131
   clubes, todos novos; artilheiro só em 2008 (o único com duas fontes: a página da RSSSF e a Wikipédia, como no
   COD1-009). Fontes: RSSSF (lista de campeões, sem vice; páginas de quase todos os anos), ogol ("Kenya Premier League":
   todos os jogos de 2009 a 2025/26, data e placar para conferir), Wikipédia (a lista de campeões do artigo "Kenyan
   Premier League", copiada da RSSSF; artigos de temporada em inglês e em francês, 3ª fonte das tabelas).
2. **Commit:** o deste recado (`Coleta Quênia (ken-1): 65 edições, 8.789 jogos`).
3. **Teste de carga:** `ken-1: 65 edições, 8789 jogos, 131 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `ken-1`; **país novo: KEN (Quênia, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **três edições sem campeão** ("temporada não terminada"): 1961 e 1971 (sem jogos) e 2021/22 (com os jogos e a
     tabela; o Tusker FC terminou em 1º, mas a federação anulou a temporada);
   - **temporadas**: ano civil até 2018 (fora 1970/71 e 2002/03 a 2006/07), duas metades de 2018/19 em diante;
   - **17 edições "sem jogos"** (7 só com o campeão, 7 só com a tabela final, 3 com a classificação incompleta) e **23 com
     "jogos incompletos"** (a maior parte de 1965 a 2005/06);
   - **2003/04:** a classificação abre com o torneio de 8 clubes (Ulinzi Stars campeão, Tusker FC vice) e segue com a
     liga oficial; vários clubes da liga rebelde só aparecem no torneio;
   - **2002/03:** o Ulinzi Stars é o campeão e o Coast Stars o vice (a final refeita); o Nzoia Sugar e o Tusker FC, da
     primeira final (título cassado), ficam pela tabela dos grupos;
   - clubes excluídos com os jogos anulados ficam no fim, com o motivo (2003/04, 2006/07, 2019/20, 2020/21);
   - nomes que já existiam no banco levam a cidade ou o ano: "Bandari de Mombasa" (o da Tanzânia está na tan-1),
     "Caledonians de Nairobi" (arg-1), "Black Stars (1964)" e "Brazil (1965)" (jam-1).
5. **Decisões tomadas:**
   - escopo: o campeonato nacional, como a lista da RSSSF (aprovado pelo Guilherme em 16/12); fora 1962 (sem
     campeonato), a liga rebelde de 2003/04, a 2026/27, as copas e as divisões de baixo;
   - decisões do Guilherme (16/12, opção A nas duas): 1961, 1971 e 2021/22 sem campeão (a Wikipédia dá o Tusker em
     2021/22: vale a RSSSF); 2003/04 com a liga oficial (KFF/STC) e o torneio de 8 clubes, com o Ulinzi campeão;
   - pela RSSSF: 1969 (Nakuru All Stars; a Wikipédia: "not held") e 2002/03 (Ulinzi Stars);
   - identidade pela lista de títulos e pelas notas das páginas: AFC Leopards = Abaluhya; Tusker FC = Kenya Breweries;
     Re-Union = Luo United (o Luo Union, fundido no Re-Union, separado); Imara FC = Maragoli United; Benham = Gema;
     Kisumu Telkom = Kisumu Posta; Eldoret FC = Rivatex; Nairobi City Stars = World Hope = Kawangware; Karuturi Sports =
     Sher Agencies (o ogol: "Vegpro FC"); Ushuru FC = KRA; Mount Kenya United = Nakumatt; Wazito FC = o Muhoroni Youth de
     2023/24 (o de 2012 a 2022 é outro clube); o "Eldorado" da tabela de agosto de 1987 = Eldoret KCC;
   - 2006/07: a liga unificada sem os jogos do AFC Leopards e do Shabana da liga paralela; Kangemi United e Mumias Sugar
     com os jogos anulados;
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** boa parte dos jogos de 1963 a 2005/06 (a RSSSF não tem página de 1966, 1969, 1972 e
   1988 a 1991; fonte que resolveria: o arquivo da FKF ou a imprensa de Nairóbi, East African Standard e Nation); o vice
   dos anos sem tabela; parte dos autores dos gols e os cartões.
7. **Onde a revisão deve olhar primeiro:** 2003/04 e 2002/03 (as ligas paralelas e os títulos decididos fora da liga);
   2006/07 (a liga unificada e os anulados); 1977 (a tabela "patently absurd"); 1987 (o Eldorado); a identidade dos
   nomes que mudam de clube com o ano ("Police", "Eldoret", "Kisumu", "Muhoroni Youth"); 2001, 2014 e 2020/21 (diferenças
   pequenas).
8. **Próxima competição:** `uga-1` (Uganda), depois da decisão do Guilherme sobre o escopo.

País novo: Quênia (KEN).

## Recado de fim de coleta — uga-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `uga-1` (Campeonato Ugandense), 59 edições de 1968/69 a 2025/26: 57 com campeão, 1972 e 1973
   (anulados) sem campeão; 5.990 jogos (todos da RSSSF; 91 decididos fora de campo, 44 não jogados ou anulados, 16
   abandonados, 7 W.O.); 12.982 gols, 1.456 com autor; 0 cartões; 137 clubes, todos novos; artilheiros em 6 anos (os de
   duas fontes: a página da RSSSF e a Wikipédia en, como no COD1-009). Fontes: RSSSF (lista de campeões, sem vice; a
   página "Various Data 1925-1991" com as tabelas finais de 1968/69 a 1991; as páginas de temporada de 1992 em diante),
   ogol ("Uganda Premier League": todos os jogos de 2016/17 a 2025/26, data e placar para conferir), Wikipédia (o
   palmarès do artigo fr, que bate com a RSSSF nos 57 anos; a lista de artilheiros do artigo en; artigos de temporada em
   inglês e em francês, 3ª fonte das tabelas).
2. **Commit:** o deste recado (`Coleta Uganda (uga-1): 59 edições, 5.990 jogos`).
3. **Teste de carga:** `uga-1: 59 edições, 5990 jogos, 137 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `uga-1`; **país novo: UGA (Uganda, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **duas edições sem campeão** ("temporada não terminada"): 1972 e 1973, só com o topo da classificação na
     interrupção (1972: Army, que é o Simba FC, e Lint Marketing Board; 1973: Army);
   - **temporadas**: ano civil de 1969 a 2006, fora 1968/69 e 2002/03; duas metades de 2006/07 em diante. 2002 e
     2002/03, 2006 e 2006/07 são edições diferentes (a federação mudou o calendário duas vezes);
   - **2 pontos por vitória até 1993** (a tabela de 1993 dá 47 pontos ao Express com 20-7-1);
   - **19 edições "sem jogos"** (17 só com a tabela final, 2 com a classificação incompleta: 1978 e 1988) e **16 com
     "jogos incompletos"** (a maior parte de 1968/69 a 2002/03);
   - **1991 e 2019/20**: temporadas paradas com mais de 75% dos jogos; a federação declarou campeão o líder (KCC e
     Vipers), e a RSSSF conta;
   - **2005**: 3 grupos de 5, mata-mata do título (Uganda Police FC campeão) e grupo do rebaixamento;
   - clubes que saíram com os jogos anulados ficam no fim, com o motivo (State House em 2000); os jogos anulados do
     Akol FC no returno de 2002/03 ficam no pacote com o placar original na observação;
   - nomes que já existiam no banco levam a cidade: "Pamba de Lira" (o da Tanzânia está na tan-1) e "Uganda Police FC"
     (o Police FC de Trinidad, tri-1).
5. **Decisões tomadas:**
   - escopo: o campeonato nacional, como as "official championships" da lista da RSSSF (aprovado pelo Guilherme em
     22/12); fora a 2026/27, as copas e as divisões de baixo;
   - decisões do Guilherme (22/12, opção A nas três): antes de 1968 fora (a Kampala and District Football League e os
     títulos não oficiais de 1966 e 1967); 1972 e 1973 sem campeão, com a classificação da interrupção (algumas fontes dão
     o Simba); 2012/13 só com a liga oficial (FUFA Super League, KCCA campeão), sem a liga dos patrocinadores (Bell Uganda
     Super League, Maroons);
   - identidade pela lista de títulos ("includes ...") e pelas notas das páginas ("renamed", "aka", "formerly"): SC Villa
     = Nakivubo Boys = Nakivubo Villa; KCCA FC = Kampala City Council; Vipers SC = Bunamwaya; Simba FC = Army; Maroons FC
     = Prisons; Uganda Electricity Board = UCI = UEB = Umeme; Mbale Heroes = Dairy Heroes = Kiboga Young; AT Millers = UT
     Mills = Millers = Uganda Grain Milling; Maji FC = Water; SCOUL = Lugazi United; Proline FC = Nalubaale; UPDF FC = The
     Saints (o UPDF de Bombo de 2000, que jogou com o Simba, separado); Tooro United = Soana; Busoga United =
     Kirinya-Jinja SS; Entebbe UPPC = Gaddafi; Uganda Police FC = Police (Jinja); Kiira Young = "Kira Young";
   - o ogol troca nomes em três anos: "Black Angels" (2022/23) é o Blacks Power, "Police Jinja" (2023/24) é o Busoga
     United, "Entebbe Young" (2025/26) é o Entebbe UPPC (a RSSSF e a Wikipédia confirmam);
   - 1986: a linha do Buikwe consertada (15 empates para 5: os 21 pontos e os 28 jogos só fecham assim); 1978: as linhas
     do Nytil FC e do Black Rhino não fecham na página e ficam só com os jogos e os pontos;
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** quase todos os jogos de 1968/69 a 1999 (a RSSSF só tem as tabelas finais e alguns
   resultados; 1972, 1973 e 1988 nem a tabela inteira) e parte dos de 2000 a 2002/03; fonte que resolveria: o arquivo da
   FUFA ou a imprensa de Kampala (New Vision, The Monitor); o vice de 1972 e 1973; parte dos autores dos gols e os
   cartões.
7. **Onde a revisão deve olhar primeiro:** 1968/69 e 1969 (duas edições no mesmo ano, como na RSSSF); 1972, 1973 e
   1988 (só o topo); 1978 e 1986 (as linhas que não fecham); 1997 (a tabela final da African Soccer, com 3 vitórias a
   mais que derrotas); 2000 (o State House) e 2002/03 (o Akol); a identidade dos nomes que mudam de clube com o ano
   ("Masaka", "Mbarara", "Mbale", "Gulu United", "UPDF", "Lugazi"); 2004 e 2009/10 (gols tirados na tabela).
8. **Próxima competição:** `moz-1` (Moçambique), depois da decisão do Guilherme sobre o escopo.

País novo: Uganda (UGA).

## Recado de fim de coleta — moz-1 — 22/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `moz-1` (Campeonato Moçambicano), 49 edições de 1976 a 2026, todas com campeão; 5.164 jogos
   (todos da RSSSF; 25 decididos fora de campo, 18 só com o vencedor, 7 não jogados, 6 abandonados, 6 empates sem
   placar); 10.403 gols, 91 com autor; 0 cartões; 89 clubes, todos novos; artilheiros em 14 anos (os de duas fontes, como
   no COD1-009). Fontes: RSSSF (lista de campeões, sem vice; as páginas de temporada de 1976 a 2026: até 1998/99 as zonas
   e a fase final com parte dos jogos, a temporada inteira de 1999/00 em diante), ogol (Liga Moçambicana: todos os jogos
   de 1999/00 a 2026, para conferir), Wikipédia (a lista de campeões e vices do artigo pt, a de artilheiros do en, artigos
   de temporada como 3ª fonte).
2. **Commit:** o deste recado (`Coleta Moçambique (moz-1): 49 edições, 5.164 jogos`).
3. **Teste de carga:** `moz-1: 49 edições, 5164 jogos, 89 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `moz-1`; **país novo: MOZ (Moçambique, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil de 1976 a 1997, 1998/99, 1999/00 e 2000/01 em duas metades, ano civil de 2002 em diante;
     não há edição de 1975, 1998 nem 2020;
   - **2 pontos por vitória até 1994**, 3 de 1995 em diante;
   - de 1976 a 1999 a edição tem **zonas (grupos N, C e S) e fase final** (em liga ou em mata-mata); em 1995, segunda e
     terceira fases em grupos antes das semifinais;
   - **14 edições com "jogos incompletos"** e 1993 sem jogos (só as tabelas das zonas); classificação incompleta da
     página em 1982, 1983, 1984 e 1997 (sem os gols, ou só o topo); 1986 só com o campeão;
   - **2025**: parado em 18/12 com 158 dos 182 jogos, UD Songo campeão pela tabela da página;
   - **2021**: o play-off do rebaixamento não foi jogado (Textáfrica e Desportivo de Maputo desistiram e caíram).
5. **Decisões tomadas:** escopo e as três decisões do Guilherme (22/12, opção A); pela mesma regra, fora o torneio de
   classificação de 1999/00 e o play-off de acesso de 2006; identidade pelas notas das páginas ("now called", "ex-",
   "formerly", "new name of"): Costa do Sol = Sport Maputo e Benfica, Maxaquene = Sporting de Maputo, Sporting da Beira =
   Palmeiras da Beira, Sporting de Nampula = Namutequeliua, Muhaivire = Sport Nampula e Benfica, Liga Desportiva de Maputo
   = Liga Muçulmana, UD Songo = HCB Songo, AD Vilankulo = ENH; separados o Benfica de Nampula de 2000 e o Muhaivire, o
   Vilankulo FC e o ENH, o Migração da Beira e o da Namaacha, o Matchedje de Maputo e o de Mocuba; 1981 (o "Palmeiras" da
   Zona Norte é o de Quelimane); 1984 sem rebaixados (a nota da página); jogos repetidos de 1991, 1992 e 2013 pela tabela.
   Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** a maior parte dos jogos de 1976 a 1998/99 (a RSSSF só tem parte das zonas e da fase
   final; 1983, 1984, 1986, 1988, 1989 e 1990 quase nada); fonte que resolveria: o arquivo da Federação Moçambicana de
   Futebol ou a imprensa de Maputo (Notícias, Domingo); quase todos os autores dos gols e os cartões.
7. **Onde a revisão deve olhar primeiro:** 1976 (três jogos sem o nome do adversário); 1981 e 1989 (o pódio da página);
   1982 a 1984 e 1997 (classificações incompletas); 1992 (Ferroviário de Maputo x Maxaquene); 1995 (as fases); 2004 (a
   Wikipédia pt dá outro campeão); a identidade do Benfica de Nampula e do Muhaivire, do Vilankulo FC e do ENH; o FC
   Lichinga de 2002 a 2005 (o ogol o chama de "UP de Niassa").
8. **Próxima competição:** `tog-1` (Togo), depois da decisão do Guilherme sobre o escopo.

País novo: Moçambique (MOZ).

## Recado de fim de coleta — tog-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:**
   - `tog-1` (Campeonato Togolês): 56 edições de 1961 a 2025/26, 55 com campeão e 2000 sem campeão.
   - 3.593 jogos, todos da RSSSF: 94 decididos fora de campo, 17 abandonados, 3 não jogados e 1 só com o vencedor.
   - 6.757 gols, 5 com autor; 0 cartões.
   - 41 clubes, todos novos.
   - Artilheiros em 2 anos (os de duas fontes, como no COD1-009).
   - Fontes:
     - RSSSF: a lista de campeões, com o vice só em 1982, e as páginas de temporada de 1979 a 2025/26. De 1979 a 2000 há só tabelas, classificações incompletas ou o campeão; os jogos vão de 2001 em diante.
     - ogol (Campeonato do Togo): todos os jogos de 2017/18 a 2025/26, para conferir.
     - Wikipédia en: a lista de campeões e a de artilheiros, e os artigos de temporada como 3ª fonte.
2. **Commit:** o deste recado (`Coleta Togo (tog-1): 56 edições, 3.593 jogos`).
3. **Teste de carga:** `tog-1: 56 edições, 3593 jogos, 41 clubes novos -> OK` (numa cópia do banco base).
4. **Pedidos ao banco e ao painel:**
   - carregar o `tog-1`; **país novo: TOG (Togo, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: rótulos mistos, como na RSSSF:
     - ano civil de 1961 a 1980, 1980/81 e ano civil de 1982 a 2002 (a "1999" é a página 1998/99);
     - duas metades de 2003/04 a 2006/07;
     - 2009, 2011/12, 2013 e 2014;
     - duas metades de 2016/17 a 2019/20, 2021 (abril a junho) e duas metades de 2021/22 a 2025/26;
     - não há edição de 1963, 1977, 1991, 1998, 2008, 2010 nem 2015;
   - **2 pontos por vitória até 1993**, 3 de 1994 em diante;
   - **jogos só de 2001 em diante.** Antes:
     - tabela final em 1980/81, 1995 e 1997 (e em 2011/12);
     - classificação incompleta em 1983, 1984, 1988, 1989, 1990, 1992, 1993, 1994, 1996 e 2002, com os participantes sem posição depois, na ordem da página;
     - só o campeão (e o vice em 1979, 1980 e 1982) nos outros anos;
   - **formatos**:
     - 2001: dois grupos + Super Division;
     - 2004/05: quatro poules + "Second Stage";
     - 2021: duas poules + semifinais, 3º lugar e final;
     - 2021/22: duas poules + playoff de 6 em liga;
   - **2000**: sem campeão (a Super-Division não foi jogada), com as duas poules na interrupção;
   - **2019/20**: parado pela Covid depois da 20ª rodada, ASKO campeão pela tabela;
   - **2009**: o Maranatha campeão pelo CAS (os dois jogos dados aos adversários valem com o placar de campo).
5. **Decisões tomadas:**
   - O escopo e as decisões do Guilherme (23/12, opção A em todas):
     - a era colonial, 1963 e os anos sem competição ficam fora;
     - 2000 entra sem campeão;
     - o Lomé 1 é um clube próprio, com 3 títulos;
     - AS Douane = AS OTR;
     - os rótulos são os da RSSSF (1980/81 e 2021);
     - 1979 e 1980 entram com o campeão e o vice.
   - Pelas notas da RSSSF:
     - AC Barracuda = AS Togo-Port ("renamed", 2023/24; o título de 2016/17 vai para o AC Barracuda);
     - ASKO Kara e ASC Kara são separados;
     - o Etoile Filante leva a cidade (Etoile Filante de Lomé), porque há o do Mali.
   - Consertos:
     - 1997: a linha do Gbohloé-Su soma 21 jogos em 22, consertada para 9 derrotas pelos pontos e pela tabela;
     - 1984, 1988, 1992 e 1993 ficam sem vice (tabela antes do fim ou só participantes);
     - placares dados pela tabela em 2001, 2005/06, 2013 e 2014 (`CORRIGE`).
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - todos os jogos de 1961 a 2000 (só 2 de 2000) e a maior parte das tabelas antes de 2001;
   - parte da 1ª fase de 2001 e a 16ª rodada de 2002;
   - a tabela do playoff de 1999;
   - quase todos os autores dos gols e os cartões;
   - os pontos de 1992 e 1993.
   - Fonte que resolveria: o arquivo da Fédération Togolaise de Football ou a imprensa de Lomé (Togo-Presse).
7. **Onde a revisão deve olhar primeiro:**
   - 1997 (a linha consertada do Gbohloé-Su);
   - 2000 (a ordem das duas poules);
   - 2001 (a classificação pelas tabelas com saldo);
   - 2004/05 (o OC Agaza na poule A: a tabela dá 4-8, os jogos 4-9);
   - 2009 (os jogos do Maranatha e o CAS);
   - a identidade do AC Barracuda (AS Togo-Port) e do AS OTR (AS Douane);
   - as datas do ogol em 2017/18 e 2023/24 e os 0-0 do ogol em 2024/25.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Togo (TOG).

## Recado de fim de coleta — nig-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `nig-1` (Campeonato Nigerino), 56 edições de 1966 a 2025/26: 55 com campeão e 2019/20 sem
   campeão (abandonada e anulada pela Covid-19).
   - 3.808 jogos, todos da RSSSF: 82 decididos fora de campo, 18 W.O. sem placar, 16 só com o vencedor, 30 anulados
     (2004), 4 empates sem placar e 1 abandonado.
   - 8.152 gols, nenhum com autor; 0 cartões; 46 clubes, todos novos.
   - Nenhum artilheiro: nenhum ano tem duas fontes (COD1-009).
   - Fontes:
     - RSSSF: a lista de campeões, sem vice, e as páginas de 1988 a 2025/26. Até 2000 elas só têm tabelas, pontos ou a
       ordem dos primeiros; de 2001 em diante têm os jogos.
     - ogol (Campeonato do Níger): os 1.150 jogos de 2016/17 a 2022/23 (menos 2019/20), todos casados, para conferir.
     - Wikipédia: a lista de campeões do artigo en e o palmarès do fr (2ª fonte do campeão) e os artigos de temporada en
       de 2015/16 a 2018/19 (3ª fonte das tabelas).
2. **Commit:** o deste recado (`Coleta Níger (nig-1): 56 edições, 3.808 jogos`).
3. **Teste de carga:** `nig-1: 56 edições, 3808 jogos, 46 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `nig-1`. **País novo: NIG (Níger, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas:**
     - ano civil de 1966 a 1996, 1997/98 e ano civil de 1999 a 2004;
     - 2004/05, 2005/06 e 2006/07 em duas metades;
     - ano civil em 2008, 2009 e 2010, e duas metades de 2010/11 em diante;
     - **"2004" e "2004/05", "2010" e "2010/11" são edições diferentes**;
     - não há edição de 1972, 1979, 1995 nem 2002;
   - **pontos:**
     - 3-2-1 (vitória, empate, derrota) em 1991, 1992, 2001 e na 1ª fase de 2003, e 3-1-0 na fase final de 2003;
     - 2 por vitória até 1990 e no playoff de 1993 (só 1988 e 1989 têm tabela que confirma);
     - 3-1-0 no resto (de 1994 a 2000 a página não diz o sistema);
   - **28 edições sem jogos:** 22 só com o campeão, 5 com a classificação incompleta da página e 1993 com a tabela do
     playoff. **10 com "jogos incompletos"**. 2004/05 tem só os grupos da 1ª fase e o campeão (a fase final não está na
     página): fica sem vice;
   - de 2001 a 2010, a edição tem **1ª fase em grupos e fase final** (Super League, Super Division, Super Ligue, Super
     Huit, Carré d'As). 2004 tem semifinais, 3º lugar e final;
   - **2019/20:** sem campeão, com 138 jogos e a tabela da interrupção (20 rodadas), sem rebaixados;
   - **nome da época** no `nomes_fonte` (`epoca:`): Secteur 6 (Olympic FC, 1966 a 1970), Secteur 7 (Sahel SC, 1973) e
     AS-FNIS (AS GNN, 2001 a 2010).
5. **Decisões tomadas:**
   - O escopo e as decisões do Guilherme (23/12, opção A em todas):
     - fora a era colonial;
     - 2019/20 sem campeão;
     - Secteur 6 e Secteur 7 = Olympic FC e Sahel SC;
     - AS-FNIS = AS GNN;
     - o rótulo de 1988 é "1988";
     - os anos parciais com o que a página tem.
   - Pela mesma regra, ficam fora as repescagens com a 2ª divisão (2005/06 e de 2011/12 em diante).
   - Identidade pelas siglas e pela lista de títulos:
     - AS FAN = ASFAN;
     - US Gendarmerie Nationale = USGN;
     - ASN Nigelec = AS NIGELEC;
     - Alkali Nassara = Nassara AC;
     - Tagour Provincial Club = Tagour PC;
     - Soniantcha FC = AS Sonintcha;
     - Niima FC = Niima du Manga;
     - separados o Ader FC (Tahoua) e a JS Ader.
   - Nomes com a cidade, porque o nome já existe em outros países: AS Douanes de Niamey e AS Police de Niamey.
   - 2003: Sahel x Entente foi dado ao Entente, e Olympic x AS CBK (2-0) valeu.
   - 2004: Olympic, JS Ténéré e Entente foram desclassificados, com os jogos anulados.
   - 2006/07: o Espoir é o vice pela nota da página.
   - 2015/16: um jogo repetido na página sai.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - 1960 a 1965 (nada conhecido); 1966 a 1987 e 1990 (só o campeão); a maior parte de 1988 a 2000;
   - a 1ª fase de 2005/06 e a fase final de 2004/05;
   - rodadas inteiras de 2001, 2006/07, 2009 (5 rodadas da fase final), 2010, 2010/11 (rodadas 21 a 26) e 2012/13;
   - os autores dos gols, os cartões e os artilheiros (cada ano tem uma fonte só);
   - fonte que resolveria: o arquivo da FENIFOOT ou o jornal Le Sahel (Niamey).
7. **Onde a revisão deve olhar primeiro:**
   - 2006/07: o Espoir 2º pela nota da página, fora do topo da tabela da 28ª rodada;
   - 2010 e 2012/13: classificações montadas com tabelas de antes do fim;
   - 2004: a ordem do 5º lugar em diante (`ORDEM_FINAL`);
   - 1991: as três pontuações que a própria página põe em dúvida;
   - 2004/05: a linha do Dan Gourmou consertada (5 vitórias viraram 6);
   - 2003: os jogos dados fora de campo entram sem os gols do campo;
   - os sistemas de pontos antes de 2001;
   - o "AS Douanes (Tillabéry)" de 2004 e 2004/05, tratado como o de Niamey.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Níger (NIG).

## Recado de fim de coleta — swz-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `swz-1` (Campeonato Essuatiniano), 51 edições de 1971 a 2025/26, todas com campeão.
   - 4.322 jogos, todos da RSSSF: 25 decididos fora de campo, 3 só com o vencedor, 45 abandonados e 3 não jogados ou anulados.
   - 10.419 gols, 2.174 com autor; 0 cartões; 58 clubes, todos novos.
   - Artilheiros em 6 anos (os de duas fontes, como no COD1-009).
   - Fontes:
     - RSSSF: a lista de campeões, sem vice, e as páginas de temporada. Elas trazem a tabela final em 1971, 1972, 1992, 1996 e 2011/12, a tabela de confrontos em 1997, a tabela final e um jogo em 1998/99 e os jogos rodada a rodada de 1999/00 em diante.
     - ogol (Campeonato de Essuatini): os jogos de 2014/15 e de 2017/18 em diante, para conferir.
     - Wikipédia: a lista de campeões do artigo en (conferida com a fr e a pt), a de artilheiros do en e os artigos de temporada en e fr como 3ª fonte.
2. **Commit:** o deste recado (`Coleta Essuatíni (swz-1): 51 edições, 4.322 jogos`).
3. **Teste de carga:** `swz-1: 51 edições, 4322 jogos, 58 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `swz-1`; **país novo: SWZ (Essuatíni, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas:** ano civil de 1971 a 1997 (com a 1975/76) e duas metades de 1998/99 em diante. Não há edição de 1973, 1975, 1976 (é a 1975/76), 1978, 1979 nem 1998;
   - **2 pontos por vitória até 1993**, 3 de 1996 em diante (1994 e 1995 não têm tabela);
   - **23 edições sem jogos:** 18 só com o campeão (1974, 1975/76, 1977, 1980 a 1991, 1993, 1994 e 1995) e 5 só com a tabela final (1971, 1972, 1992, 1996 e 2011/12);
   - **1998/99** com a tabela final e um jogo só ("jogos incompletos");
   - **1997:** os 240 jogos da tabela de confrontos, sem data e sem rodada; a página não sabe o mando;
   - **2019/20:** abandonada pela Covid-19 depois de 18 das 26 rodadas, com o Young Buffaloes campeão declarado e a tabela da interrupção; ninguém caiu;
   - **2002/03:** título decidido no play-off ("Desempate do título": Manzini Wanderers 1-0 Mhlambanyatsi Rovers, 1/4/2003, data do ogol).
5. **Decisões tomadas:**
   - O escopo e as decisões do Guilherme (23/12, opção A em todas).
   - Pela regra das outras ligas, ficam fora os play-offs de acesso (2016/17, 2024/25, 2025/26). Os rebaixados de 2016/17 e 2024/25 vêm do resultado deles.
   - 2009/10 fica sem rebaixado: "eventually no clubs were relegated".
   - Identidade pelas notas da RSSSF ("renamed", "formerly", "reverted"):
     - Manzini Sundowns = Denver Sundowns; Eleven Men in Flight = XI Men in Flight; Ubombo Sugar = Illovo; Sidvwashini United = Seven Dreams; Umbelebele = Umbelebele/Jomo Cosmos; Mhlume Peacemakers (2019/20) = Matsapha United.
     - Fusão vira clube novo: Mhlume United e RSSC United; o Ubombo Flyers fica separado do Illovo.
     - Vaga vendida não é o mesmo clube: Nsingizini Hotspurs e Ezulwini United.
     - Nomes com a região: Hellenic (Mangwaneni), por causa do da rsa-1; Rangers (Shiselweni); Manchester United (Essuatíni).
   - Correções pela tabela:
     - 2002/03: a classificação é a tabela "based on known and inferred results", e a "Reported Final Table" fica fora, com os erros que a página marca.
     - 2006/07: o "awarded 2-0" é a favor do Manzini Sundowns.
     - 2016/17: vale o 0-1 de campo, e não o "possibly later awarded 0-3".
     - 1999/00: um jogo listado duas vezes.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - Os jogos de 1971 a 1996: de 1974 a 1991 só há o campeão, e 1975/76, 1993, 1994 e 1995 ficaram só com o campeão.
   - Os jogos de 1998/99, menos um, e os de 2011/12.
   - 7 jogos de 1999/00 e 8 de 2000/01.
   - Datas e mando de 1997.
   - Fonte que resolveria: o Times of Swaziland, o Swazi Observer ou o arquivo da EFA/PLS.
   - Os autores dos gols antes de 2003/04 e depois de 2010/11, e os cartões.
7. **Onde a revisão deve olhar primeiro:**
   - 1997: o mando desconhecido e os 3 resultados dados.
   - 1999/00 e 2000/01: as tabelas finais não fecham com os jogos, e a própria página avisa.
   - 2002/03: a tabela inferida no lugar da informada.
   - 2006/07: o 0-2 dado.
   - A identidade do Mbabane City de 1971, 1972 e 1992 (juntado ao Midas Mbabane City), do Callies de 1996 (Tambankulu Callies), do Buffaloes de 1996 (Young Buffaloes) e do Milling Hotspurs de 1971/72 (o mesmo de 2019 a 2021).
   - Os dois Peacemakers, separados.
   - O ogol: dá 0-0 em 35 jogos de 2024/25, põe a rodada de 23/12/2017 em 2018, troca o mando em 8 jogos e chama o Mhlume Peacemakers de "Mhlume United".
8. **Próxima competição:** a definir pelo agente da África.

País novo: Essuatíni (SWZ).

## Recado de fim de coleta — bfa-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `bfa-1` (Campeonato Burquinense), 64 edições de 1960/61 a 2025/26: 63 com campeão e a 2019/20
   sem campeão (abandonada pela Covid-19 depois de 24 de 30 rodadas). São 5.502 jogos, todos da RSSSF: 33 decididos fora
   de campo, 31 só com o vencedor, 8 empates sem placar, 6 abandonados e 3 não jogados. Há 10.282 gols, 189 com autor, e
   0 cartões. São 48 clubes, todos novos. Artilheiros em 7 anos (só os de duas fontes, como no COD1-009). Fontes:
   - RSSSF: a lista de campeões, sem vice, e as páginas de temporada. Até 1997 só o campeão, a tabela ou os
     participantes; 1997/98 com parte dos jogos; 1998/99 e 2000 com resultados sem placar; de 2001 em diante a temporada
     inteira.
   - ogol (Liga da Burkina Faso): 2.625 jogos casados de 2014/15 a 2025/26, para conferir.
   - Wikipédia: a lista de campeões do artigo en, o palmarès do fr, o "meilleur buteur" e as tabelas dos artigos fr de
     temporada como 3ª fonte.
2. **Commit:** o deste recado (`Coleta Burkina Faso (bfa-1): 64 edições, 5.502 jogos`).
3. **Teste de carga:** `bfa-1: 64 edições, 5502 jogos, 48 clubes novos -> OK` (numa cópia do banco).
4. **Pedidos ao banco e ao painel:**
   - carregar o `bfa-1`; **país novo: BFA (Burkina Faso, CAF)**, criado pelo `competicao.json` (conferir a bandeira; até
     agosto de 1984 o país se chamava Alto Volta);
   - **temporadas** com os rótulos das páginas da RSSSF, que misturam ano civil (1962 a 1988, 1994 a 1997, 2000, 2001,
     2002, 2007, 2013) e duas metades (1960/61, 1963/64, 1988/89 a 1992/93, 1997/98, 1998/99, 2002/03 a 2005/06,
     2007/08 a 2011/12, 2013/14 em diante). Não há edição de 1981, 1982 (sem campeonato) nem 2026/27;
   - **pontos:** 3 por vitória, 2 por empate e 1 por derrota de 1988/89 a 1992/93; 3-1-0 de 1994 em diante. Nos anos só
     com o campeão até 1988 fica o 2-1-0 (não há tabela);
   - **28 edições só com o campeão** (1960/61 a 1988, menos 1963/64 e 1984, e 1994 a 1997; nestas, num_clubes = 12, a
     lista de participantes). 1963/64 só com a ida da final. Classificação incompleta da página em 1984, 1988/89, 1991/92,
     1997/98 e 2000. Só a tabela final em 1989/90, 1990/91, 1992/93 e 2010/11. "Jogos incompletos" em 1997/98, 1998/99 e
     2000;
   - **2011/12** em duas fases: os grupos A e B (180 jogos sem data, das tabelas de confrontos) e a fase final ("Super
     Division", 8 clubes);
   - **2019/20** sem campeão nem rebaixados; a classificação é a tabela da interrupção;
   - **rebaixamentos pela cota de cidade** (o pior de Ouagadougou cai, de 2007 a 2009/10) e pelos play-offs com a 2ª
     divisão: estão no `SITUACAO_FIXA` (2000, 2001, 2005/06, 2007, 2007/08, 2008/09, 2009/10, 2025/26, com o Etoile
     Filante rebaixado no play-off).
5. **Decisões tomadas:**
   - o escopo e as oito decisões do Guilherme (23/12, opção A em todas);
   - pela mesma regra, ficam fora os play-offs de acesso e rebaixamento com a 2ª divisão, as tabelas por cidade (2007 a
     2008/09, tiradas da geral) e os jogos sem resultado na página ("---", "-", "ppd");
   - identidade pelas notas das páginas e pela lista. Um clube só em cada caso:
     - ASFA-Yennenga = Jeanne d'Arc;
     - US Forces Armées = ASFAN = USFAN = AS Forces Armées;
     - Rail Club du Kadiogo = ASRAN ("Founded in 1967 as ASFRAN. In 1989 was renamed to RC Kadiogo");
     - Bouloumpoukou FC = BPS;
     - US Comoé = USM Banfora ("USCO Union Sportive des Miniers de Banfora") = o "USC Ouagadougou" de 1998/99;
     - Bobo Sport = o "Bongo Sports" de 1997/98;
     - AS Koupèla = AS Kouritenga;
     - Commune FC = CF Ouagadougou;
     - Majestic SC de Pô = Majestic SC de Saponé;
     - Sanmatenga FC = SFC Kaya;
   - o JCB de 1997/98 é o JC Boulkiende; separados o Stade Yatenga e o US Yatenga (fusão) e o Espoirs de Sanmatenga;
   - nomes com a cidade, porque o mesmo nome já está em outros pacotes: AS Douanes de Ouagadougou (gab-1, mtn-1, nig-1) e
     AS Police de Ouagadougou (mli-1, nig-1);
   - jogos corrigidos no `CORRIGE`: 2005/06, 2009/10 e 2016/17, os decididos fora de campo, pela tabela;
   - **um ponto para o Guilherme saber:** a opção A de 2011/12 supunha os grupos sem jogos. A página tem as tabelas de
     confrontos dos dois grupos, e os 180 jogos entraram (as tabelas dos grupos fecham com eles).
6. **O que não deu para coletar:**
   - quase tudo de 1960/61 a 1997: só o campeão, a tabela ou os pontos;
   - a ida e a volta que faltam em 1963/64 e o jogo do "2-1 RC Kadiogo" que a lista põe ao lado do campeão de 1975;
   - 1997/98 quase inteira (a RSSSF tem 4 de 10 rodadas do torneio final e 1 de 14 das poules);
   - uns 45 jogos sem resultado em 1998/99 e 2000, e a tabela final de 2000 inteira;
   - o resultado do play-off de 2005/06;
   - quase todos os autores dos gols e os cartões.

   Fonte que resolveria: o arquivo da Fédération Burkinabè de Football ou a imprensa de Ouagadougou (Sidwaya,
   L'Observateur Paalga).
7. **Onde a revisão deve olhar primeiro:**
   - as identidades deduzidas: ASRAN = Rail Club du Kadiogo, "USC Ouagadougou" = US Comoé, "Bongo Sports" = Bobo Sport,
     USM Banfora = US Comoé, Majestic de Pô = de Saponé, SFC Kaya = Sanmatenga FC;
   - 1984, onde o 5º tem mais pontos que o campeão;
   - 2000, com a classificação incompleta e três clubes com 46 pontos;
   - 2004/05, com a linha do ASEC Koudougou que não fecha;
   - 2007/08, com as colunas de duas linhas trocadas (a classificação usa os jogos);
   - os jogos decididos fora de campo de 2009/10 e 2016/17;
   - 2011/12, com os jogos das tabelas de confrontos;
   - os rebaixamentos do `SITUACAO_FIXA`;
   - o ogol de 2025/26, que diverge em boa parte do returno.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Burkina Faso (BFA).

## Recado de fim de coleta — cpv-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `cpv-1` (Campeonato Cabo-Verdiano), 45 edições de 1976 a 2026, todas com campeão; 989 jogos
   (todos da RSSSF; 7 decididos fora de campo, 8 só com o vencedor, 1 W.O., 5 não jogados, 1 anulado, 3 abandonados, 4
   empates sem placar); 2.526 gols, 252 com autor; 0 cartões; 68 clubes, todos novos; artilheiros em 10 anos (os de duas
   fontes, como no COD1-009). Fontes: RSSSF (lista de campeões depois da independência, com o vice; a fase nacional das
   páginas de temporada de 1976 a 2026: até 1998 só parte dos jogos, às vezes só a final; 1977 sem página), ogol (Liga
   Cabo Verde: os jogos de 2009 a 2026, para conferir; 585 casados), Wikipédia (a lista de campeões e finalistas do artigo
   en, a de artilheiros do en, artigos de temporada en de 1999 a 2023 como 3ª fonte).
2. **Commit:** o deste recado (`Coleta Cabo Verde (cpv-1): 45 edições, 989 jogos`).
3. **Teste de carga:** `cpv-1: 45 edições, 989 jogos, 68 clubes novos -> OK` (numa cópia do banco base).
4. **Pedidos ao banco e ao painel:**
   - carregar o `cpv-1`; **país novo: CPV (Cabo Verde, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas em ano civil** (1976 ... 2026; a lista da RSSSF usa duas metades, "1975/76" = 1976); não há edição de
     1975, 1978, 1979, 1982, 1986, 2020 nem 2021;
   - **2 pontos por vitória até 1996**, 3 de 1997 em diante (1997 só tem mata-mata);
   - é só a **fase nacional** (o torneio entre os campeões das ilhas): até 1993 mata-mata (às vezes só a final), de 1994 a
     1999 grupos e final ou triangular final, 2001 e 2002 turno único, 2003 a 2016 dois grupos + semifinais e final, 2017
     a 2024 três grupos de 4, 2025 e 2026 grupo único de 6 rodadas (sem todos contra todos) + semifinais e final;
   - **17 edições com "jogos incompletos"** (1976 a 1997); 1977 sem jogos (só o campeão e o vice); 1995 sem vice (o
     triangular final só tem um resultado);
   - a coluna `regiao` dos clubes é a ilha;
   - 2003 (Cutelinho desclassificado na semifinal) e 2017 (Mindelense desclassificado na semifinal, W.O. para o
     Ultramarina): os jogos especiais estão no pacote com a observação.
5. **Decisões tomadas:** escopo e as decisões do Guilherme (23/12, opção A em todas): a era colonial fora, só a fase
   nacional, rótulo em ano civil, 1978 fora, 1976 a 1998 com os jogos que a RSSSF tem, 1993 com a 2ª mão da final
   abandonada (2-2) e a Académica do Sal campeã, quatro clubes distintos (Académica Operária, Sal-Rei FC, Académica do Sal,
   Académico do Aeroporto). Identidade pela ilha que a RSSSF põe entre colchetes; "Académica" sozinha pela tabela da
   página (1999 e 2000 a Operária, 2001 a do Sal); a "Académica [Santo Antão]" de 1997 = Académica do Porto Novo;
   Desportivo da Praia = GDC Praia; Desportivo Ribeira Brava = CD/GD Ribeira Brava; Os Sanjoanenses = "Sanjoanense"
   (2002); Juventude do Sal = "Juventude" (1976) = "FC Juventude" (2012); separados os dois Beira-Mar (Ribeira Grande,
   2006; Tarrafal, 2015) e os dois Benfica (Santa Cruz, 2011; Brava, 2026). Nomes com a cidade por colisão com outros
   pacotes: "Barreirense do Maio" (por-1) e "CS Marítimo do Porto Novo" (ven-1). 1976: o 0-3 da volta da final pela lista
   da RSSSF e pela Wikipédia en (a página só diz "lt"); 1994: as tabelas da página (depois da 2ª rodada) ficam fora e a
   classificação é calculada. Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** a maior parte dos jogos de 1976 a 1998 (a RSSSF só tem as finais ou parte das fases;
   1977 nenhum; as semifinais de 1988 e dois jogos de 1995 e três de 1996 sem resultado; as idas das finais de 1989 e
   1991); fonte que resolveria: o arquivo da Federação Cabo-Verdiana de Futebol (fcf.cv tem uma página por ano, com a
   final) ou a imprensa (Inforpress, A Semana, Expresso das Ilhas); quase todos os autores dos gols e os cartões.
7. **Onde a revisão deve olhar primeiro:** 1976 (o placar da volta da final, da lista); 1984 (um jogo sem resultado e
   três só com o vencedor); 1994 (classificação calculada); 1995 (triangular sem vice); 2003 (Batuque 1-1 Cutelinho: a
   tabela fecha com 0-0); 2010 (o ogol põe a "Académica Boa Vista" nos 7 jogos do Académico do Aeroporto); 2017 (a
   semifinal Ultramarina x Mindelense); a identidade das Académicas (Operária x Sal-Rei FC; do Sal x Académico do
   Aeroporto; a de Santo Antão de 1997), do Desportivo Ribeira Brava, de Os Sanjoanenses e da Juventude do Sal.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Cabo Verde (CPV).

## Recado de fim de coleta — ben-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `ben-1` (Campeonato Beninense), 49 edições de 1969 a 2025/26: 43 com campeão e 6 sem campeão (2004, 2008/09, 2010/11, 2014/15, 2016 e 2019/20, abandonadas ou invalidadas). São 5.708 jogos, todos da RSSSF:
   - 44 decididos fora de campo;
   - 60 vitórias dadas sem gols ("awarded 0-0 win") e 10 só com o vencedor;
   - 8 não jogados ou anulados, 10 abandonados e 4 empates sem placar.

   Há 10.726 gols, 5 com autor, e nenhum cartão. São 61 clubes, todos novos. Nenhum ano tem artilheiro, porque não há duas fontes (COD1-009). Fontes:
   - RSSSF: lista de campeões, sem vice. As páginas de temporada dão a ordem dos primeiros em 1982, 1996 e 1997, só a tabela em 1998, 2010/11 e 2011/12, e jogos em 1999 e de 2001/02 em diante.
   - ogol (Liga Benin): 3.598 jogos casados, de 2009/10, 2014/15 e de 2018/19 em diante, para conferir.
   - Wikipédia: as listas de campeões dos artigos en e fr e as tabelas dos artigos de temporada em francês, como 3ª fonte.
2. **Commit:** o deste recado (`Coleta Benin (ben-1): 49 edições, 5.708 jogos`).
3. **Teste de carga:** `ben-1: 49 edições, 5708 jogos, 61 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `ben-1`; **país novo: BEN (Benin, CAF)**, criado pelo `competicao.json` (conferir a bandeira). É o Daomé até 1975, e as edições de 1969 a 1974 levam o nome "Championnat National du Dahomey";
   - **temporadas** com rótulos mistos, como a RSSSF:
     - ano civil de 1969 a 1999 e em 2003, 2004, 2007, 2016, 2017 e 2021;
     - duas metades nas outras;
     - não há edição de 1975 a 1977, 1988, 2000 nem 2000/01;
   - **6 edições sem campeão**, com a tabela da interrupção ou da 1ª fase e sem rebaixados;
   - **de 1969 a 1997 só o campeão** (26 edições sem jogos). Em 1982, 1996 e 1997 há a ordem dos primeiros, sem números. 1998, 2010/11 e 2011/12 têm só a tabela;
   - **2001/02, 2003 e 2005/06**: 2 grupos e a "Super-Ligue" como fase final. Os 8 ou 10 da fase final só jogam contra os do outro grupo. Em 2005/06 há também o "Barrage", o grupo do rebaixamento;
   - **2007**: a classificação é a tabela oficial, **sem os gols** (só o saldo, na observação). As colunas gols_pro e gols_contra ficam vazias;
   - **2021 a 2023/24**: 4 zonas, depois a "Super Ligue Pro" (o título) e a "Super Ligue Suite" / "Ligue Pro Suite" (grupo do rebaixamento). Em 2021 e 2021/22 há uma final entre os dois primeiros de baixo ("Final da Super Ligue Suite", "Final da Ligue Pro Suite"), que **não é a final do título**;
   - **2024/25**: 2 zonas e a final em jogo único (Dadjè x Coton Sport, 1-1, Dadjè nos pênaltis).
5. **Decisões tomadas:**
   - **Escopo e as 9 decisões do Guilherme (23/12, opção A em todas):**
     - a era colonial fica de fora, e 2000 e 2000/01 também;
     - as abandonadas entram sem campeão;
     - 1999 (o "mini tournoi") é edição normal;
     - a temporada de janeiro a agosto de 2021 é "2021";
     - a Super-Ligue entra com a tabela oficial (a tabela somada da RSSSF fica fora da classificação);
     - os 2 jogos de maio de 2005 ficam de fora, e os jogos da Police em 2018/19 também;
     - 2007 com a tabela oficial;
     - o campeão de 2025/26 é o "AS Sobemap".
   - **Pela mesma regra da Police**, ficaram de fora os jogos do Vautours em 2005/06 (desistiu, resultados anulados) e os do JS Ouidah em 2024/25 (17 jogos, anulados no meio da temporada). **Isso o Guilherme pode querer confirmar.**
   - **Outras decisões:**
     - o "Barrage" de 2005/06 (só clubes da 1ª divisão) é o grupo do rebaixamento;
     - em 2007, Espoir e JAM sem rebaixamento ("eventually no clubs were relegated");
     - em 2014/15, dois jogos têm um resultado para cada lado ("result for JSA stood but awarded 0-1 loss against ASPAC").
   - **Identidade pelas notas das páginas** ("were renamed", "changed name to", "new name for"):
     - Adjidja FC = Forces Armées du Dahomey = Entente des Forces Armées;
     - JA Kétou = JS Pobè de 2003 a 2008/09 = JA Plateau = JA Cotonou;
     - Loto-Popo FC = Adjobi = ESAE;
     - AS Sobemap = USS Kraké até 2020;
     - Aïnonvi FC = Eternel = OFMAS-SAD;
     - Aziza FC = Royal FC = UPI-ONM;
     - Damissa = AS Tado; AS Takunnin = Entente FC; Coton Sport = Tanéka; Djèffa = Zazira;
     - Mambas Noirs = Donjo; Avrankou Omnisport = ASJA; USC = Cheminots; UAC = UNB;
     - AS Elite Sport de Godomey = Etoiles Filantes.
   - **Nomes distintos** por colisão com outros pacotes: "AS Police Républicaine" (a mli-1 tem "AS Police"), "Coton Sport de Ouidah" e "Abeilles de Parakou".
6. **O que não deu para coletar:**
   - os jogos e as tabelas de 1969 a 1997, de 1998, de 2010/11 e de 2011/12, e as tabelas completas de 1982, 1996 e 1997. Fonte que resolveria: o arquivo da Fédération Béninoise de Football ou a imprensa de Cotonou;
   - os gols da tabela oficial de 2007;
   - a ordem dos clubes de fora do playoff em 1996 e 1997;
   - os autores dos gols (só 5), os cartões e os artilheiros. A lista da Wikipédia en, de 2019/20 a 2023/24, não tem 2ª fonte.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade do JA Kétou: o JS Pobè de 2003 a 2008/09 foi para ele pela nota de 2010/11, e o JS Pobè de 2018/19 em diante ficou separado;
   - o USS Kraké novo (2024/25 em diante) separado do AS Sobemap. O ogol dá o código antigo ao clube novo;
   - o Cavaliers de Parakou (1998 a 2003) separado do AS Cavaliers de Nikki;
   - o AS Porto-Novo separado do AS Oussou Saka (a Wikipédia en liga os dois);
   - 2007, a tabela oficial sem gols;
   - 2005/06, com as tabelas "w/o some goals" e o Barrage;
   - 2013/14, com o JA Plateau e o Adjobi excluídos na 14ª rodada;
   - 2014/15, os resultados de cada lado;
   - as 3 divergências que ficam: 2001/02 (Soleil e Vautours), 2021 (Réal Sport) e 2024/25 (Coton Sport);
   - o ogol de 2023/24 e 2024/25, com uns 70 placares 0-0 que são o placar padrão dele.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Benin (BEN).

## Recado de fim de coleta — gab-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `gab-1` (Campeonato Gabonês), 47 edições de 1977/78 a 2026, 44 com campeão e 3 sem (1997, 2020 e 2022/23, abandonadas). São 3.588 jogos, todos da RSSSF: 95 decididos fora de campo, 21 só com o vencedor, 31 não jogados ou anulados, 11 abandonados e 7 empates sem placar. Há 8.317 gols, 79 com autor, e nenhum cartão. São 67 clubes, todos novos. Há artilheiros em 5 anos, os de duas fontes, como no COD1-009. Fontes:
   - RSSSF: a lista de campeões, com o vice só nas finais de 1978/79 a 1981/82, e as páginas de temporada de 1977/78 a 2026. Até 1983/84 vem a fase final; de 1984/85 a 2000, só a tabela ou parte dos jogos; de 2001 em diante, a temporada quase inteira, com lacunas.
   - ogol (Liga do Gabão): os jogos de 2013/14, 2016/17, 2018, 2019, 2020, 2022, 2024/25 e 2026, para conferir. São 765 casados.
   - Wikipédia: a lista de campeões e a de artilheiros do artigo en "National Foot 1", e 6 artigos de temporada como 3ª fonte.
2. **Commit:** o deste recado (`Coleta Gabão (gab-1): 47 edições, 3.588 jogos`).
3. **Teste de carga:** `gab-1: 47 edições, 3588 jogos, 67 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `gab-1`. **País novo: GAB (Gabão, CAF)**, criado pelo `competicao.json` (conferir a bandeira).
   - **Temporadas com os rótulos da RSSSF:**
     - duas metades de 1977/78 a 1991/92;
     - ano civil de 1993 a 2006;
     - duas metades de 2006/07 a 2013/14;
     - depois 2015, 2015/16, 2016/17, 2018, 2019, 2020, 2022, 2022/23, 2024/25 e 2026.
     - Não há edição de 1976/77, 1992, 2014, 2017, 2021, 2023 nem 2023/24.
     - A edição "2001" vai de novembro de 2000 a agosto de 2001 (`ano_inicio` 2000).
   - **Pontos:** 2 por vitória até 1991/92. Em 1993 e 1994, 3-2-1-0: o empate é decidido nos pênaltis, e as tabelas da página só trazem os pontos. Depois, 3-1-0.
   - **Formatos:**
     - de 1977/78 a 1983/84, fase final entre os campeões provinciais: um grupo, ou dois grupos com semifinais e final;
     - 2005: dois grupos e uma fase final;
     - 2018: 10 rodadas e um mata-mata de 4;
     - 2019: 4 grupos e uma fase final;
     - 2020 e 2022: 2 grupos (2022 com a fase final).
   - **Edições incompletas:**
     - jogos incompletos em 1987/88, 1988/89, 1991/92, 1993 a 2000 e 2009/10;
     - sem jogos (só a tabela) em 1984/85 a 1986/87, 1989/90, 1990/91, 2010/11 e 2011/12;
     - classificação incompleta da página em 1989/90, 1990/91, 1991/92, 1993 a 1995, 1997, 1998, 2000 e 2010/11.
   - **Sem campeão:**
     - 1997: só a ordem dos 3 primeiros;
     - 2020: as tabelas dos 2 grupos na interrupção;
     - 2022/23: a tabela na suspensão.
   - **1999:** o FC 105, campeão, fica em 1º, à frente do Pétrosport (1º na interrupção, "Petrosport dns").
   - **2008/09:** classificação pela tabela da LINAF, com as 5 derrotas de 0-3 do Mangasport e o placar de campo na observação.
   - **2016/17:** o Port-Gentil FC, excluído, fica em 14º, com os 13 jogos do 1º turno.
   - **1996:** o Wongosport, desclassificado com os resultados anulados, fica no fim, com zero jogos.
5. **Decisões tomadas:** escopo e as decisões do Guilherme (23/12, opção A em todas). Pela mesma regra, ficam fora os play-offs de acesso contra a 2ª divisão (1988/89, 2001) e as tabelas do meio da temporada.
   - **Identidade, pelas notas das páginas:**
     - FC 105 = ASMO;
     - JAC = AS OPRAG;
     - Mbilinga FC = Shellsport;
     - O'Mbilia Nzami = USM;
     - Delta Téléstar = Delta Sports FC = AS OPT = Gabon Télécom FC = En Avant Estuaire;
     - JS Libreville = Ndella Energie;
     - Stade Mandji = Royal FC;
     - Sogéa FC = Faucons FC;
     - AS Pélican = Lambaréné AC.
   - **Separados:** o AS Douanes e o JAC, o CF Mounana e o ASCM, o Stade Mandji e o Olympique de Mandji, o US Oyem e o Oyem AC. O AS Douanes leva o país no nome ("AS Douanes (Gabão)"), porque o da mtn-1 e o da nig-1 já existem.
   - **Correções pela página e pela tabela:**
     - 2001: uma linha da tabela do jornal com as derrotas erradas, e o "unk" que a página deduz como derrota para os dois;
     - 1999: os jogos do Stade d'Akébé digitados errados;
     - 2002: o W.O. revogado (vale o 0-0);
     - 2005: o jogo mandado repetir;
     - 2006: o W.O. do Munadji 76, que estava como "n/p";
     - 2016/17: o W.O. anulado do Port-Gentil FC.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos das ligas provinciais de 1977/78 a 1983/84;
   - quase todos os jogos de 1984/85 a 2000 (1984/85 a 1986/87, 1989/90 e 1990/91 sem nenhum jogo; 1993 a 1997 com quase nada);
   - os 26 jogos sem placar de 2009/10 e os de 2010/11 e 2011/12;
   - os gols que faltam em 6 jogos de 1999 ("0-" sem o placar do adversário);
   - a cidade do AS Douanes e do AS Lowe;
   - quase todos os autores dos gols e os cartões.

   Fonte que resolveria: o arquivo da FEGAFOOT ou da LINAF, ou o jornal L'Union.
7. **Onde a revisão deve olhar primeiro:**
   - 2001: as duas tabelas, a do jornal e a dos jogos deduzidos;
   - 2002 e 2006: as divergências que ficam;
   - 2008/09: a tabela da LINAF contra a da FEGAFOOT;
   - 1997, 1999, 2000 e 2003: campeão e classificação;
   - 1991/92: os pontos de bônus, que não fecham;
   - a identidade do Delta Téléstar (o AS OPT de 1986/87 até o En Avant Estuaire de 2009/10), do Vautour Club Mangoungou (o de 1977 e o de 2022) e do JS Libreville com o Ndella Energie;
   - o ogol de 2025/26, que junta o US Oyem e o Oyem AC.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Gabão (GAB).

## Recado de fim de coleta — com-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `com-1` (Campeonato Comorense): 34 edições de 1979/80 a 2025/26, todas com campeão (são os 34 títulos conhecidos da lista da RSSSF).
   - 89 jogos, todos da RSSSF: 2 decididos fora de campo, 1 não jogado e 3 decididos nos pênaltis.
   - 224 gols, 55 com autor; 0 cartões.
   - 24 clubes, todos novos.
   - Nenhum ano tem artilheiro. Não há lista da fase nacional, e a contagem dos gols com autor só daria empates de 1 gol.
   - Fontes:
     - RSSSF: a lista de campeões, com o vice só em 1992/93, e a fase nacional das páginas de temporada. De 1979/80 a 1998/99 não há página; de 2000/01 a 2005 as páginas só dão o campeão; 2006 tem só a final; de 2007 a 2025/26 estão todos os jogos.
     - ogol (Campeonato das Ilhas Comores): os 33 jogos de 2016 a 2022/23, para conferir. Todos casaram, sem mando trocado e sem placar diferente.
     - Wikipédia: a lista de campeões do artigo en e o palmarès do fr, como 2ª e 3ª fontes do campeão; os artigos de temporada en de 2016 a 2019, como 3ª fonte da tabela.
2. **Commit:** o deste recado (`Coleta Comores (com-1): 34 edições, 89 jogos`).
3. **Teste de carga:** `com-1: 34 edições, 89 jogos, 24 clubes novos -> OK` (numa cópia do banco base, com o `coleta/comum-africa/testar_carga.py`).
4. **Pedidos ao banco e ao painel:**
   - carregar o `com-1`; **país novo: COM (Comores, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas** com rótulos mistos, como na lista da RSSSF:
     - duas metades até 2003/04 (com buracos: só os anos com campeão conhecido);
     - ano civil de 2005 a 2019;
     - duas metades de 2019/20 a 2025/26 (as páginas dizem "Championnat des Comores 2020" ... "2026");
     - a 2019 (junho de 2019) e a 2019/20 (setembro de 2020) são edições diferentes;
     - nas edições de duas metades, as datas caem no ano do fim;
   - **13 edições sem jogos**, só com o campeão: de 1979/80 a 2005 (a 1992/93 também com o vice, o Faigaffe Club);
   - é só a **fase nacional**, o torneio entre os campeões das três ilhas:
     - 2006: só a final (edição incompleta);
     - 2007 e 2008: semifinais e final; em 2007 também a disputa do 3º lugar, dada ao Ngazi Sport;
     - de 2009 a 2018: turno e returno entre 3 clubes;
     - 2013: ida e volta entre 2 clubes (o Mwali não teve representante);
     - de 2019 a 2025/26: turno único entre 3 clubes;
   - **2018**: 3 pontos tirados do Fomboni FC e do Volcan Club (ajuste_pontos -3) e o desempate do título dado 0-3 ao Volcan;
   - 3 pontos por vitória em todas as edições; a coluna `regiao` dos clubes é a ilha (Ngazidja, Ndzuani ou Mwali).
5. **Decisões tomadas:** o escopo e as decisões do Guilherme (23/12, opção A em todas):
   - os anos "not known" ficam de fora, inclusive 1997/98 (a Wikipédia e o ogol dão a US Zilimadjou);
   - 2003/04: Belle Lumière, como na lista da RSSSF (a página como04, a Wikipédia en e o ogol dão o Elan Club);
   - 1992/93: US Zilimadjou, com a nota "unclear whether 1993 title was official";
   - 2005: só o campeão (Coin Nord), sem a "Coupe de Champions 2005";
   - só a fase nacional; a 1999/00 fica de fora;
   - 2006 entra com o único jogo, como incompleta;
   - 2018 entra com a dedução e com o desempate;
   - rótulos da RSSSF.

   Pela mesma regra, a disputa do 3º lugar de 2007 entra como W.O. para o Ngazi (`CORRIGE`); o 1-0 de campo fica na observação.

   Identidade:
   - Apache = Apaches Club; Komorozine = AS Komorozine = Comorozine; Djabal FC = Djabal Club = Tout Puissant Djabal; Fomboni Club = Fomboni FC; Ngazi Sport = Ngazi Sports;
   - o Etoile du Sud é de Foumbouni (Ngazidja), não do Fomboni (a Wikipédia en confunde os dois);
   - nomes genéricos ou repetidos levam a cidade, sem colisão hoje: Coin Nord de Mitsamiouli, Etoile du Sud de Foumbouni, Etoile d'Or de Mirontsy, Etoile du Centre de Salamani, Ngazi Sport de Mirontsy (há um Ngazi em Ngazidja), FCN Espoir de Nioumachoua, Ouragan Club de Bangoma, Belle Lumière de Djoiezi, Volcan Club de Moroni, Elan Club de Mitsoudjé, Apaches Club de Mitsamiouli, Komorozine de Domoni e Steal Nouvel de Sima.

   Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1979/80 a 2005: a RSSSF não tem página até 1998/99, e de 1999/00 a 2005 as páginas não trazem jogos da fase nacional (o torneio de 2003/04, em Moroni em julho de 2004, não tem resultados);
   - os outros jogos de 2006: o Elan Club, campeão de Ngazidja, é citado mas não aparece jogando;
   - os campeões de 13 temporadas ("not known");
   - o placar dado na disputa do 3º lugar de 2007;
   - quase todos os autores dos gols (55 de 224) e os cartões;
   - os estádios: vêm no cabeçalho da data e não foram lidos.

   Fonte que resolveria: o arquivo da Fédération de Football des Comores ou a imprensa (Al-Watwan).
7. **Onde a revisão deve olhar primeiro:**
   - 2003/04: o campeão (lista da RSSSF x página como04, Wikipédia en e ogol);
   - 1992/93: título talvez não oficial;
   - 2005: Coin Nord x "other sources: Elan Club or Chirazienne", e a Coupe de Champions;
   - 2007: o 3º lugar dado ao Ngazi;
   - 2008: o 3º e o 4º calculados (Fomboni e Ouragan); o Mwali, como sede, teve 2 clubes;
   - 2018: a dedução e o desempate;
   - 2013: só 2 clubes;
   - a identidade do Etoile du Sud de Foumbouni (a en liga "Étoile du Sud de Fomboni") e do Ngazi Sport de Mirontsy.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Comores (COM).

## Recado de fim de coleta — gam-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `gam-1` (Campeonato Gambiano), 60 edições de 1965/66 a 2025/26, 57 com campeão e 1988/89, 1990/91 e 2019/20 sem campeão; 3.604 jogos (todos da RSSSF; 54 só com o vencedor, 16 decididos fora de campo, 16 empates sem placar, 6 abandonados); 6.314 gols, 527 com autor; 0 cartões; 43 clubes, todos novos; artilheiros em nenhum ano (nenhum tem duas fontes, como pede o COD1-009). Fontes: RSSSF (a lista de campeões, sem vice, e as páginas de temporada: de 1965/66 a 1993/94 só o campeão; 1994/95 e 2012 só a tabela; 1995/96 e 1996/97 só os participantes; de 1997/98 a 2002/03 e em 2006, parte dos jogos; a temporada inteira em 2003/04, 2005, 2007 e de 2008 em diante), ogol (Campeonato da Gâmbia: os jogos de 2017/18 a 2025/26, menos a 2019/20, para conferir; 1.694 jogos casados), Wikipédia (a lista de campeões do artigo en como 2ª fonte, que bate nos 57; os artigos de temporada de 2003/04 a 2009 como 3ª fonte).
2. **Commit:** o deste recado (`Coleta Gâmbia (gam-1): 60 edições, 3.604 jogos`).
3. **Teste de carga:** `gam-1: 60 edições, 3604 jogos, 43 clubes novos -> OK` (numa cópia do banco base).
4. **Pedidos ao banco e ao painel:**
   - carregar o `gam-1`; **país novo: GAM (Gâmbia, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**, como a lista da RSSSF:
     - duas metades de 1965/66 a 2003/04;
     - ano civil de 2005 a 2014;
     - duas metades de 2014/15 a 2019/20;
     - 2021 (ano civil), 2021/22, 2023 (ano civil) e duas metades de 2023/24 a 2025/26;
     - 2014 e 2014/15, 2021 e 2021/22, 2023 e 2023/24 são edições diferentes;
     - não há edição de 1989/90, 2004/05, 2020 nem 2022;
   - **3 pontos por vitória** em todas as tabelas (a primeira é a de 1994/95);
   - **26 edições só com o campeão** (de 1965/66 a 1993/94);
   - **1988/89 e 1990/91 sem campeão e sem nenhum dado** (só a edição, com o motivo);
   - 1994/95 e 2012 só com a tabela final; 1995/96 e 1996/97 com o campeão e os outros participantes sem posição (na ordem da página);
   - **jogos incompletos de 1997/98 a 2002/03 e em 2006**, com a classificação incompleta da página. Em 1998/99, 1999/00, 2001/02 e 2002/03, parte das posições vem de uma tabela do meio da temporada: vale a posição, os campos numéricos ficam vazios e os números dessa tabela vão na observação;
   - **2019/20**: abandonada pela Covid-19 e anulada; sem campeão, com os 98 jogos e a tabela da interrupção (Real de Banjul em 1º);
   - **rebaixados no play-off com a 2ª divisão** (o play-off fica fora do pacote): GAMTEL em 2023, Wallidan em 2023/24 e Gambia Armed Forces em 2024/25.
5. **Decisões tomadas:**
   - O escopo e as decisões do Guilherme (23/12, opção A em todas):
     - a era colonial fica de fora;
     - 1988/89 e 1990/91 entram sem campeão; 1989/90 fica de fora;
     - 2019/20 entra sem campeão, com os jogos;
     - os rótulos são os da lista (1994/95, 1995/96, 2000/01, 2001/02 e 2010);
     - o play-off de acesso fica de fora;
     - o GPA é um clube só;
     - os anos parciais entram com o que a página tem.
   - Na coleta:
     - 2005 e 2007 vieram com os 90 jogos (alguns só com o vencedor) e as tabelas conferidas;
     - em 2003/04, a linha do Starlight foi consertada;
     - em 2000/01 e 2007, as vitórias dadas fora de campo sem placar ("awarded to ...") entram como vitória.
   - Identidade pelas notas das páginas:
     - Africell = Sait Matty ("changed name" em 2009; o nome de exibição é o último);
     - Adonis = Arrance; Real de Banjul = Benson and Hedges; Starlight Banjul = Starlight Gunners; Samger = Cherno Samba Academy;
     - separados: o Mass Sosseh e o Joggifans (1994/95); o Falcons de Abuko e o GPA.
   - Os nomes genéricos levam a cidade: Banjul Hawks, Starlight Banjul, Young Africans de Banjul (o da tan-1 é outro), Fortune de Farato, Falcons de Abuko, Elite United de Banjul, NPE de Sukuta e Interior de Serrekunda.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos e as tabelas de 1965/66 a 1996/97 (só o campeão, a tabela de 1994/95 e os participantes de 1995/96 e 1996/97);
   - a maior parte dos jogos de 1997/98 a 2002/03 e 9 jogos de 2006; os jogos de 2012 (só a tabela);
   - a tabela final de 1998/99 e 2002/03; o 4º lugar em diante em 1999/00; do 4º ao 7º em 2001/02;
   - o resultado do play-off de rebaixamento de 2025/26;
   - quase todos os autores dos gols, os cartões e os artilheiros (a Wikipédia dá 8 anos e a RSSSF não confirma nenhum).

   Fonte que resolveria: o arquivo da Gambia Football Federation ou a imprensa de Banjul (The Point, Foroyaa, Daily Observer).
7. **Onde a revisão deve olhar primeiro:**
   - 1995/96 a 1997/98: os participantes vêm na ordem da página, sem posição;
   - 1998/99, 1999/00, 2001/02 e 2002/03: posições tiradas de tabelas do meio da temporada;
   - 1999/00: os "Missing Matches", com o mando que a página diz não saber;
   - 2003/04: a linha do Starlight;
   - 2007: o Real x Wallidan dado ao Real;
   - 2009: o Sait Matty, que vira Africell;
   - o GPA de 1973 e o de 1996 como um clube só;
   - o ogol: datas um mês antes em 2023 e 2025/26, e o "Sporting Real FC" de 2021/22, que é o Elite United.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Gâmbia (GAM).

## Recado de fim de coleta — eqg-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `eqg-1` (Campeonato Equato-Guineense), 44 edições de 1979 a 2026: 43 com campeão e a 2019/20 sem (abandonada pela Covid-19); 1.529 jogos (1.527 da RSSSF e 2 do ogol; 23 decididos fora de campo, 20 só com o vencedor, 21 não jogados ou anulados, 13 empates sem placar, 1 abandonado); 3.807 gols, 3 com autor; 0 cartões; 74 clubes, todos novos; nenhum artilheiro (o único da RSSSF, o de 2014, não tem 2ª fonte; regra do COD1-009). Fontes: RSSSF (a lista de campeões, sem vice; as páginas de temporada de 1979 a 2026: até 2012 quase só o campeão, às vezes o vice, uma classificação incompleta ou poucos jogos; de 2013 em diante os grupos regionais e a liguilla, com os jogos completos ou quase em 2015, 2015/16, 2016/17, 2019/20, 2021/22, 2023/24 e 2024/25); ogol (Liga Guiné Equatorial: só as 15 partidas de cada liguilla de 2018/19, 2021/22 e 2023, para conferir; 45 casadas, sem mando trocado); Wikipédia en (a lista de campeões, 2ª fonte do campeão; não há artigos de temporada).
2. **Commit:** o deste recado (`Coleta Guiné Equatorial (eqg-1): 44 edições, 1.529 jogos`).
3. **Teste de carga:** `eqg-1: 44 edições, 1529 jogos, 74 clubes novos -> OK` (numa cópia do banco base; o banco de teste foi apagado).
4. **Pedidos ao banco e ao painel:**
   - carregar o `eqg-1`; **país novo: EQG (Guiné Equatorial, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil de 1979 a 2015; duas metades de 2015/16 a 2021/22 (a 2018/19 e a 2019/20 jogadas inteiras em 2019 e em 2020); "2023" em ano civil; 2023/24 e 2024/25 em duas metades; "2026" em ano civil (no papel a 2025/26). Não há edição de 1993, 1994, 1995 nem 2020/21;
   - **2 pontos por vitória em 1990** (a nota da página), 3 de 2000 em diante; nos outros anos antigos não há tabela;
   - de 2000 em diante a edição tem **dois grupos regionais ("Continental" e "Insular") e a fase final (a Liguilla Nacional)**; em 2015/16 também a "Segunda fase" (Top 4 em dois grupos), a semifinal e a final;
   - **até 2014 quase tudo incompleto:** 27 edições sem jogos (só o campeão; o vice em 1998, 1999 e 2017/18; classificação incompleta da página em 1990, 2001, 2002 e 2004; só as tabelas "reportadas" de 05/08 em 2017/18) e 13 com "jogos incompletos" (2000, 2003 a 2005, 2007, 2008, 2010 a 2014, 2018/19, 2023 e 2026). Nas incompletas o vice fica vazio quando a página não dá a ordem final nem os jogos completos da liguilla (`VICE_DA_TABELA` e `SEM_VICE` no `importar.py`);
   - **2019/20**: sem campeão, com as duas tabelas regionais da interrupção (132 jogos);
   - **2016/17**: os seis desclassificados depois da 2ª rodada (Akonanguí, Deportivo Mongomo, Dragón, Deportivo Ebenezer, The Panther e San Pablo de Nsork) ficam no fim, com os jogos anulados e a situação "rebaixado".
5. **Decisões tomadas:** escopo e as decisões do Guilherme (23/12, opção A em todas): a era colonial, 1993 a 1995 e 2020/21 fora; de 2000 em diante os grupos regionais e a liguilla; 2019/20 sem campeão; 1990 com a tabela insular e 1987 só com o campeão; 1997 Deportivo Mongomo; os rótulos da RSSSF. Pela mesma regra ficam fora os play-offs de acesso de 2015 e 2015/16 (com a 2ª divisão) e os "Known Results" de 2000 (outra competição). Identidade pelas notas das páginas: Sony de Elá Nguema = CD Elá Nguema = Deportivo Elá Nguema (1990), Diablo Rojo de Niefang = UD Estrella Roja ("changed name"), Futuro Kings = Estrellas del Futuro ("renamed"), Leones Vegetarianos = Vegetarianos FC, 15 de Agosto = Quince de Agosto (Akonibe), Fundación Bata = FC Bata. Ficam separados o Deportivo Mongomo e a AD Mongomo, a Estrella Roja de 1990 e a UD Estrella Roja, a Unión Vesper e o Inter Vesper, a Futuro Kings e a Estrella de Futuro. Nomes genéricos com cidade ou país ("Real Castel (Mongomo)", "Santa Rosa (Guiné Equatorial)", "Real Sociedad (Guiné Equatorial)"). Liguilla de 2023 completa com 2 jogos do ogol (`EXTRAS`) e ordenada pelos 15 jogos (`ORDEM_FINAL`); rebaixados que a tabela não marca em 2012, 2013, 2015, 2015/16, 2016/17 e 2017/18 (`SITUACAO_FIXA`). Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos de 1979 a 1999 (nenhum na RSSSF), quase todos de 2000 a 2012 e boa parte de 2013, 2014 e da 1ª fase de 2023 (Região Continental); a 1ª fase de 2017/18, 2018/19 e 2026 (só as tabelas finais ou "reportadas"); 7 jogos da liguilla de 2016/17 e a ordem final dela; a Região Continental de 1990; os campeões de 1993 a 1995; quase todos os autores dos gols e os cartões. Fonte que resolveria: o arquivo da FEGUIFUT (Federación Ecuatoguineana de Fútbol) ou a imprensa de Malabo (guineaecuatorialpress.com, Ahora EG).
7. **Onde a revisão deve olhar primeiro:** 2016/17 (Racing de Micomeseng x Real Bumudi: a tabela fecha com o placar invertido; a liguilla incompleta e sem vice); 2023 (a liguilla com os 2 jogos do ogol e a ordem calculada); 2010 (a tabela do play-off depois de 2 das 3 rodadas); 2005 (o jogo da "Final round" ficou como fase final, sem vice); 2015/16 (o Top 4 e o mata-mata); a cidade do Akonanguí (a RSSSF dá Malabo, Bata e Ebebiyin; ficou vazia) e a do Racing de Micomeseng (Bata, pela lista); o Real Rebola de 1979 ("apparently was dissolved") e o de 2017/18 em diante, que ficaram um só.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Guiné Equatorial (EQG).

## Recado de fim de coleta — mad-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `mad-1` (Campeonato Malgaxe), 62 edições de 1960 a 2025/26: 61 com campeão e a 2019/20 sem campeão.
   - **Jogos:** 2.119, todos da RSSSF:
     - 28 decididos fora de campo;
     - 19 W.O. (16 só com o vencedor);
     - 41 não jogados ou anulados;
     - 10 abandonados;
     - 4 empates sem placar.
   - **Gols:** 6.101, 96 com autor; 0 cartões.
   - **Clubes:** 228, todos novos.
   - **Artilheiro:** em 1 ano (2015, o único com duas fontes, como no COD1-009).
   - **Fontes:**
     - RSSSF: a lista de campeões, sem vice, e as páginas de temporada de 1998 a 2025/26, só com a fase nacional (de 1998 a 2001, só parte dos jogos);
     - ogol (Campeonato do Madagáscar): 443 jogos de 2014 a 2025/26, para conferir;
     - Wikipédia: a lista de campeões do artigo fr, como 2ª fonte; os artigos fr de temporada de 2010 em diante, como 3ª fonte; os artilheiros dos artigos en e fr.
2. **Commit:** o deste recado (`Coleta Madagascar (mad-1): 62 edições, 2.119 jogos`).
3. **Teste de carga:** `mad-1: 62 edições, 2119 jogos, 228 clubes novos -> OK` (numa cópia do banco de 16/12). O `carga_slugs.py` da raiz do scratchpad não existia mais; usei um equivalente meu, com a mesma lógica do `testar_carga.py`.
4. **Pedidos ao banco e ao painel:**
   - carregar o `mad-1`; **país novo: MAD (Madagascar, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas:** ano civil até 2019, depois 2019/20, 2021, 2021/22, 2022/23, 2024, 2024/25 e 2025/26. Não há edição de 1964 a 1966, 1976 nem 1984;
   - **1960 a 1997 só com o campeão** (34 edições sem jogos), e **1998 a 2001 com "jogos incompletos"**;
   - **de 2002 a 2019** a edição tem de duas a quatro fases de grupos e uma fase final (Poule des As) ou semifinais e final. A classificação vem da tabela da fase em que cada clube parou;
   - **de 2021 em diante**, conferências (grupos N e S) e playoff. Em 2021 o playoff é um quadrangular; em 2024 há um grupo do rebaixamento;
   - **2010 a 2012:** o empate ia aos pênaltis (2 pontos para quem ganhava a disputa, 1 para quem perdia). O ajuste de pontos da classificação é isso;
   - **2019/20:** sem campeão, com a tabela da interrupção;
   - **2002:** AS Adema 149-0 SOE (gols contra em protesto), que a tabela conta.
5. **Decisões tomadas:**
   - escopo e as decisões do Guilherme (23/12, opção A em todas);
   - identidade pelas notas das páginas ("renamed", "aka", "formerly", "merged"):
     - ASSM Elgeco Plus = AS Saint-Michel;
     - Disciples FC = CS-DFC;
     - FC Rouge = Inate FC Rouge;
     - Tanora Heranton'i Manakara = Tiavo Tem;
     - ASA Diana = ASA Nosy Be;
     - DCF Tôlanaro = DCF Fort Dauphin;
     - Olympique de Menabe = FC Grand Olympique;
     - AS Fortior = AS Fortior de la Côte Est;
   - fusão faz clube novo: CNaPS Sport, A Dato FC, Mama FCA, AS JET-Kintana FC e AS Avenir Sainte-Anne;
   - 2008: o Varatraza dos jogos do Carré d'As é o Voromaherin'Alaotra, pela tabela e pela 2ª fase;
   - 2005: o título é do USCA Foot, que ganhou por W.O. o desempate de 2006.

   Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1960 a 1997 (a RSSSF não tem página da fase nacional) e a maior parte dos de 1998 a 2001;
   - as tabelas da 1ª fase de 2005 e 2009;
   - o vice antes de 1998;
   - quase todos os autores dos gols, os cartões e os artilheiros (a RSSSF não dá artilheiro; só 2015 tem duas fontes).

   Fonte que resolveria: o arquivo da Fédération Malagasy de Football ou a imprensa de Antananarivo (Midi Madagasikara, L'Express de Madagascar, Les Nouvelles).
7. **Onde a revisão deve olhar primeiro:**
   - 1969 (a Wikipédia fr e a en dão o USCA Foot);
   - 1962 e 1963 (a dúvida da RSSSF);
   - COSFAP (1988) x COSFA (o ogol e a Wikipédia fr juntam os dois);
   - as identidades AS Fortior = Côte Est, Olympique de Menabe = FC Grand Olympique, AS Andry = RFM Mahasolo, AS JET Mada = RTS-Jet Mada, JSA Antalaha = o "Antalaha" de 1973 e o Racing Club de Nosy Be de 1967;
   - 2003 (os três Jirama e os 8 pontos do FC Jirama de Antsirabe);
   - 2005 (a final e a 1ª fase sem tabelas);
   - 2008 (o Carré d'As);
   - 2011 (Académie Ny Antsika);
   - o ogol, que chama a Disciples FC de "CNaPS Sport" de 2021/22 em diante.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Madagascar (MAD).

## Recado de fim de coleta — gnb-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `gnb-1` (Campeonato Bissau-Guineense), 50 edições de 1974/75 a 2025/26, 45 com campeão. Ficam sem campeão 1977/78 (anulada), 1995 (cancelada), 2011/12 (anulada depois da 1ª rodada), 2016 e 2019/20 (abandonadas).
   - **Jogos:** 6.471, todos da RSSSF. Desses, 258 foram decididos fora de campo (5 deles derrota dada aos dois), 121 só têm o vencedor, 10 são W.O. sem placar, 97 não foram jogados, 50 foram anulados (de clubes excluídos), 18 foram abandonados e 33 são empates sem placar.
   - **Gols:** 16.225, 51 com autor; 0 cartões.
   - **Clubes:** 41, todos novos.
   - **Artilheiros:** em 5 anos (os de duas fontes, como no COD1-009).
   - **Fontes:**
     - RSSSF: a lista de campeões, sem vice, e as páginas de temporada de 1974/75 a 2025/26; muitos anos só têm parte dos jogos.
     - ogol (Liga Guiné-Bissau): 1.499 jogos casados de 2014/15 a 2025/26, para conferir data e placar.
     - Wikipédia en: a lista de campeões (2ª fonte), a de artilheiros e cinco artigos de temporada como 3ª fonte.
2. **Commit:** o deste recado (`Coleta Guiné-Bissau (gnb-1): 50 edições, 6.471 jogos`).
3. **Teste de carga:** `gnb-1: 50 edições, 6471 jogos, 41 clubes novos -> OK` (numa cópia do banco).
4. **Pedidos ao banco e ao painel:**
   - **Carga:** carregar o `gnb-1`. **País novo: GNB (Guiné-Bissau, CAF)**, criado pelo `competicao.json` (conferir a bandeira). O nome é "Campeonato Bissau-Guineense", porque "Guineense" já é o `gui-1`.
   - **Temporadas:** os rótulos são mistos, como as páginas da RSSSF.
     - Em duas metades: de 1974/75 a 1991/92, de 2002/03 a 2011/12 e de 2016/17 em diante.
     - Em ano civil: 1993, de 1995 a 1998, 2000, 2002 e de 2013 a 2016.
     - 2002 e 2002/03 são edições diferentes, assim como 1993 e 1993/94.
     - Não há edição de 1999 nem de 2001.
   - **Pontos:** 2 por vitória até 1995 e 3 de 1996 em diante.
   - **Formatos:**
     - 1986/87: dois grupos de 8 e a final (decidida na prorrogação).
     - 1996: os 24 clubes em três grupos de 8 e o playoff do título sem placares; o pódio vem da página (`ORDEM_FINAL`).
     - 2020/21: duas séries de 7 e a final.
   - **Edições com pouca informação:**
     - 20 edições com "jogos incompletos".
     - Classificação incompleta da página em 1990/91, 1991/92, 1993, 1995, 2006/07, 2007/08, 2008/09 e 2010/11.
     - Só o campeão em 1988/89 e 1998.
     - Campeão e vice em 1997 e 2009/10.
   - **Clubes excluídos:** em 1993/94 (Ajuda), 2003/04 (UDIB e Bijagós) e 2010/11 (Canchungo), os jogos deles ficam com o resultado especial "n/p" e o motivo, fora da tabela.
5. **Decisões tomadas:**
   - O escopo e as decisões do Guilherme (23/12, opção A em todas).
   - Pela mesma regra da moz-1 (2006), o play-off de acesso de 2014 fica fora; o Mavegro aparece rebaixado.
   - Identidade pelas notas das listas de participantes: Sporting da Guiné-Bissau = Sporting Clube de Bissau; Mavegro = Ténis Clube de Bissau; Nuno Tristão de Bula = Bula FC; Estrela Negra de Bolama = Bombeiros de Bolama; Estrela Negra de Bissau = FARP; FC Quínara = FC Buba; FC Cuntum = Cavalos Brancos; Tigres de Fronteira = Tigres de São Domingos; Bijagós FC = Tubarões de Bubaque.
   - O Ingoré de 1995 a 1997 e a Académica de Ingoré ficam separados.
   - "[0-0 awarded; X dns]" é a vitória do adversário, sem gols.
   - "[0-3 awarded; both teams dns]" e "to both" são derrota dada aos dois.
   - As notas em duas colunas de 2003/04 vão pelo `CORRIGE`.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - A maior parte dos jogos de 1974/75 a 1997 e de 2006/07 a 2010/11; 1998 não tem nenhum dado.
   - Os gols dos 121 jogos só com o vencedor e dos 33 empates sem placar.
   - Quase todos os autores dos gols e os cartões.
   - Os jogos do ogol de 2019/20, 2023/24 e 2024/25, que o ogol não tem.
   - Fonte que resolveria: o arquivo da Federação de Futebol da Guiné-Bissau (FFGB) ou o jornal Nô Pintcha.
7. **Onde a revisão deve olhar primeiro:**
   - 1977/78 x 1978/79: a Wikipédia en e a pt trocam os dois anos.
   - 1977/78 e 1987/88: só fecham nos gols com os jogos "bt", "lt" e "drw".
   - 1979/80: faltam dois jogos na página.
   - 1981/82, 1985/86 e 2000: diferenças de gols.
   - 1996: a classificação pelos grupos e o playoff.
   - 1993 e 1995: classificações incompletas.
   - O "Buba" de 1996, ligado ao FC Quínara.
   - 2015: cinco jogos 0-0 da 26ª rodada só no ogol.
   - Os 4 jogos com o mando trocado no ogol (2020/21 e 2025/26).
8. **Próxima competição:** a definir pelo agente da África.

País novo: Guiné-Bissau (GNB).

## Recado de fim de coleta — rwa-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `rwa-1` (Campeonato Ruandês), 47 edições de 1969 a 2025/26, todas com campeão (os anos com campeão conhecido da lista da RSSSF); 4.239 jogos (todos da RSSSF; 28 só com o vencedor, 17 decididos fora de campo, 16 abandonados ou suspensos, 10 empates sem placar); 9.270 gols, 615 com autor; 0 cartões; 46 clubes, 44 novos (o Al-Hilal de Omdurman e o Al-Merreikh, convidados do Sudão em 2025/26, já estão no banco pela `sdn-1`); artilheiros em 6 anos (os de duas fontes, como no COD1-009). Fontes: RSSSF (lista de campeões, com o vice só em 1989/90, 1993 e na NB de 1992, 1998 e 1999; as páginas de temporada: o topo da tabela em 1980, 2000 e 2001, parte dos jogos de 2001 a 2005, a temporada inteira de 2006 em diante, menos a 2011/12, só com a tabela), ogol (Liga Ruanda: 2.131 dos 2.135 jogos de 2014/15 e de 2017/18 a 2025/26 casados, para conferir), Wikipédia (a lista de campeões do artigo fr e, para 1989/90, a do en; a lista de artilheiros do en; artigos de temporada do en como 3ª fonte).
2. **Commit:** o deste recado (`Coleta Ruanda (rwa-1): 47 edições, 4.239 jogos`).
3. **Teste de carga:** `rwa-1: 47 edições, 4239 jogos, 44 clubes novos -> OK` (numa cópia do banco de 16/12, com `coleta/comum-africa/testar_carga.py`).
4. **Pedidos ao banco e ao painel:**
   - carregar o `rwa-1`; **país novo: RWA (Ruanda, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas** como os rótulos da lista: ano civil em 1969, 1971, 1975, 1980, 1981, de 1983 a 1989, 1992, 1993 e de 1996 a 2006; duas metades em 1989/90, 1994/95 e de 2006/07 a 2025/26; **1989 e 1989/90 são edições diferentes**; não há edição de 1970, 1972 a 1974, 1976 a 1979, 1982, 1990-91 nem 1994;
   - **2 pontos por vitória até 1993**, 3 de 1994/95 em diante;
   - **22 edições sem jogos**: 14 só com o campeão, 5 com o campeão e o vice, 1980 e 2000 com o topo da tabela (classificação incompleta) e 2011/12 só com a tabela final; **2001 a 2005 com jogos incompletos** (classificação incompleta da página de 2001 a 2004; 2005 pela "Reported Final Table");
   - **2025/26**: o Al-Hilal de Omdurman e o Al-Merreikh (país SDN, os mesmos clubes da `sdn-1` e da `mtn-1`) ficam na tabela, o Al-Hilal em 1º, **sem situação**; campeão o APR FC (2º), vice o Rayon Sports (4º); 33 jogos dos dois sem rodada ("Additional Matches (outside of round schedule)");
   - **2020/21**: só a temporada refeita: 4 grupos de 4 + o play-off do título (1º ao 8º) e o do rebaixamento (9º ao 16º, fase "Grupo do rebaixamento");
   - **2019/20**: parada na 23ª rodada (Covid-19), APR campeão pela tabela.
5. **Decisões tomadas:** escopo e as sete decisões do Guilherme (23/12, opção A em todas): 2025/26 com os convidados e o APR campeão; 1989/90 separado, sem jogos; 1968 fora; 2020/21 sem os 16 jogos de dezembro de 2020; 2019/20 sem os 4 jogos anulados da 24ª rodada; 1969 a 1999 só com o campeão; 2005 com a "Reported Final Table". Identidade pelas notas das páginas ("now called", "renamed", "rebranded", "new name for"): Gicumbi FC = Zèbres de Byumba, Muhazi United = Rwamagana City, Umurabyo = Nyamata/Bugesera (2006/07), Gorilla FC = SEC Academy, Mukungwa FC = o "Muhungwa" da lista; separados o Umurabyo e o Bugesera FC de 2015/16, o Panthères Noires e o APR, o Les Citadins, o Kigali City FC e o AS Kigali, o Mukungwa e o Musanze, o Flash FC e o AS Muhanga. Nomes genéricos com o país ou a cidade (Police FC (Ruanda), Simba (Ruanda), Vision FC (Ruanda), Espoir FC de Rusizi etc.). 2020/21: o "possibly awarded 3-0" de AS Kigali x Etincelles fica 2-1 (a tabela do grupo conta o 2-1). Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** todos os jogos e tabelas de 1969 a 1999 (a RSSSF só tem o campeão; 1975 só em texto e 1980 só os três primeiros); a tabela completa de 2000 a 2004 (só o topo ou colunas incompletas); a maior parte dos jogos de 2001 a 2004 e 31 placares de 2005; todos os jogos de 2011/12; fonte que resolveria: o arquivo da FERWAFA ou a imprensa de Kigali (The New Times, Imvaho Nshya); quase todos os autores dos gols (só 2006/07 a 2010/11 e algumas rodadas de 2018/19, 2022/23 e 2023/24) e os cartões.
7. **Onde a revisão deve olhar primeiro:** o sistema de pontos antes de 1994/95 (só a tabela de 1980 confirma os 2 pontos); 2003 (as duas poules, a do rebaixamento só com o saldo e os pontos; Citadins bt APR com o mando incerto); 2004 (a linha "drw" repetida, tirada); 2005 (a soma dos jogos fecha com a tabela "based on known results" menos um gol contra de três clubes); 2020/21 (os grupos tirados das tabelas); 2024/25 (dois jogos suspensos e completados depois); a identidade do Umurabyo x Bugesera FC, do Les Citadins x Kigali City x AS Kigali e do Mukungwa x Musanze; o ogol: datas erradas em 2017/18 e 2018/19 e 0-0 de jogo sem resultado em 2023/24.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Ruanda (RWA).

## Recado de fim de coleta — zim-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `zim-1` (Campeonato Zimbabuense), 62 edições de 1962 a 2026, todas com campeão (18 da era da Rodésia, de 1962 a 1979, e 44 desde 1980); 6.611 jogos (todos da RSSSF; 41 decididos fora de campo, 8 não jogados, 6 abandonados, 1 só com o vencedor, 1 empate sem placar); 14.560 gols, 2.890 com autor; 0 cartões; 114 clubes, todos novos; artilheiros em 6 anos (os de duas fontes, como no COD1-009). Fontes: RSSSF (lista de campeões, sem vice; as páginas de temporada de 1962 a 2026: até 1998/99 só o campeão, o topo da tabela, a tabela final ou poucos jogos; 2000 e 2001 com parte dos jogos; a temporada inteira de 2002 em diante), ogol (Liga do Zimbabué: os jogos de 2008 a 2019 e de 2023 a 2026, para conferir; 4.296 casados), Wikipédia (a lista de campeões e vices do artigo en "List of Zimbabwean football champions", a de artilheiros do artigo da liga, artigos de temporada de 2012 em diante como 3ª fonte).
2. **Commit:** o deste recado (`Coleta Zimbábue (zim-1): 62 edições, 6.611 jogos`).
3. **Teste de carga:** `zim-1: 62 edições, 6611 jogos, 114 clubes novos -> OK` (numa cópia do banco).
4. **Pedidos ao banco e ao painel:**
   - carregar o `zim-1`; **país novo: ZIM (Zimbábue, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil, menos 1998/99 (agosto de 1998 a maio de 1999) e 2021/22 (novembro de 2021 a novembro de 2022); não há edição de 2020 (não disputado, pela Covid-19); a de 2000 tem o título "1999/2000" na página da RSSSF;
   - **era da Rodésia** (1962 a 1979) no mesmo campeonato, como a RSSSF e a Wikipédia contam os títulos;
   - **2 pontos por vitória até 1993**, 3 de 1994 em diante;
   - **1962, 1966, 1973 e 1979**: só a final (ou o playoff, 1966) entre os campeões das zonas ou das ligas; em 1973 também a tabela da Castle League, e o vice é o Highlanders, finalista;
   - **24 edições sem jogos** (14 só com o campeão, 1963 com o campeão e o vice, 3 só com a tabela final e 7 com a classificação incompleta da página, de 1984 a 1990) e **12 com "jogos incompletos"** (1973, 1976, 1980, 1983, 1991, 1994 a 1998/99, 2000 e 2001);
   - **1990**: CAPS United e Dynamos empatados em 2º na página (os dois na posição 2).
5. **Decisões tomadas:** escopo e as decisões do Guilherme (23/12, opção A em todas); pela mesma regra, fora os play-offs de acesso e o Madison Trophy 1999; identidade pelas notas das páginas ("renamed", "aka", "formerly known as", "later renamed"): Black Aces = Chibuku = Blue Line Aces, Arcadia United = Karls United, Mhangura = Mangula, Ziscosteel = Risco, Hwange = Wankie, Buymore = CAPS FC, Eiffel Flats = Eiffel Wildcats, Chiredzi FC = Hippo Valley, FC Platinum = Mimosa, Blue Rangers = Blue Ribbon, Gweru United = Gwelo United; separados o State House Tornados e o Tornadoes de 1988, o Wankie United de 1976 e o Hwange, e as franquias vendidas (Blackpool x Motor Action, Tanganda x Mutare United, Grain Tigers x Arcadia United, Eastern Lions x Bantu Rovers); nomes com a cidade por colisão ou nome genérico (Highlanders de Bulawayo, AmaZulu de Bulawayo, Dynamos de Harare, Black Aces de Harare, Blackpool de Harare, Black Mambas de Harare, Gunners de Harare, Shooting Stars de Harare, Eagles de Chitungwiza, Buffaloes de Mutare, Highway de Mutare, St Pauls de Musami) ou o país, sem cidade nas fontes (Bata, Happy Valley, Rio Tinto e Tornadoes "(Zimbábue)"); 2002 com o 2-0 dado ao Sporting Lions, como a tabela conta. Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos de 1962 a 1997 (só a final em 1962, 1966, 1973 e 1979; quase nada no resto), a maior parte dos de 1998/99 (77 de 240), parte dos de 2000 (296 de 380) e de 2001 (180 de 240); as tabelas de 1962 a 1970, 1972, 1974, 1975, 1977, 1978, 1981 e 1982; a cidade de alguns clubes antigos (Metal Box, Rio Tinto, Mashonaland United, Tornadoes, Rufaro Rovers, Mutanga, Sakubva) e de alguns recentes (Yadah Stars, Manica Diamonds, Cranborne Bullets, Arenel Movers, Agama FC, FC Hunters); fonte que resolveria: o arquivo da ZIFA ou da PSL, ou o The Herald e o Chronicle; a maior parte dos autores dos gols e os cartões.
7. **Onde a revisão deve olhar primeiro:** 1966 (St Pauls x Dynamos nas Wikipédias fr e pt); 1973 (o vice finalista e a tabela da Castle League); 1981 (a Wikipédia dá o Rio Tinto vice, sem 2ª fonte); 1983 a 1990 (as classificações incompletas); 2002 (o jogo dado ao Sporting Lions); a identidade do Black Aces com o Chibuku, do Eiffel Wildcats com o Eiffel Flats, do Buymore com o CAPS FC e do Black Rhinos de Mutare e de Harare; o ogol de 2008 (o Eastern Lions como "Bantu Rovers") e os 4 mandos invertidos (2009 e 2015).
8. **Próxima competição:** a definir pelo agente da África.

País novo: Zimbábue (ZIM).

## Recado de fim de coleta — nam-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `nam-1` (Campeonato Namibiano), 36 edições de 1985 a 2025/26, todas com campeão: 6 da NNSL (1985 a 1990, antes da independência) e 30 desde 1991. São 4.174 jogos, todos da RSSSF: 18 decididos fora de campo, 70 só com o vencedor, 18 abandonados, 16 empates sem placar e 5 não jogados. Há 11.204 gols, 543 com autor, e 0 cartões. São 54 clubes, todos novos. Os artilheiros entram em 4 anos, só os de duas fontes, como no COD1-009. Fontes:
   - RSSSF: a lista de campeões, sem vice, e as páginas de temporada de 1985 a 2025/26. De 1985 a 1996 há só a tabela final, a tabela parcial, a ordem ou o campeão e os participantes, mais 2 jogos de 1985 e o playoff do título de 1994. De 1997/98 a 2004/05 há parte dos jogos. De 2005/06 em diante a temporada vem inteira, menos 2011/12, que só tem a tabela.
   - ogol (Liga Namibiana): os jogos de 2012/13 a 2024/25, sem 2016/17 e 2023/24, para conferir; 1.650 casados.
   - Wikipédia: as listas de campeões do en ("Namibia Premier League" e "Namibia Premiership", com o vice de 2022/23 em diante) e do fr, a lista de artilheiros do en e os artigos de temporada en e fr como 3ª fonte.
2. **Commit:** o deste recado (`Coleta Namíbia (nam-1): 36 edições, 4.174 jogos`).
3. **Teste de carga:** `nam-1: 36 edições, 4174 jogos, 54 clubes novos -> OK` (numa cópia do banco).
4. **Pedidos ao banco e ao painel:**
   - carregar o `nam-1`; **país novo: NAM (Namíbia, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil de 1985 a 1996, depois 1997/98 (jul/1997 a jul/1998; a lista da RSSSF diz "1998"), 1999 e 2000 de ano civil e duas metades de 2001/02 em diante. Não há edição de 1997, 2000/01, 2016/17, 2019/20, 2020/21 nem 2021/22;
   - **NNSL (1985 a 1990)** no mesmo campeonato, como a contagem "including NNSL" da RSSSF;
   - **2 pontos por vitória até 1991**, 3 de 1992 em diante;
   - **11 edições sem jogos**: 6 só com a tabela final (1986, 1988, 1991, 1992, 1993 e 2011/12), 4 com a classificação incompleta da página (1987, 1989, 1995 e 1996) e 1990 só com o campeão;
   - **9 edições com "jogos incompletos"**: 1985 (2 jogos), 1994 (só o playoff do título) e de 1997/98 a 2004/05;
   - 1995 e 1996 trazem os participantes sem posição, com a observação na classificação e sem vice. Em 2001/02 a classificação é o "Final Ranking" da página: 1º a 4º, o Black Africa sem posição e os 4 rebaixados empatados em 13º;
   - **2018/19**: 15 clubes. Os jogos do Young African, que foi expulso e teve os resultados anulados, ficam de fora.
5. **Decisões tomadas:**
   - Escopo e decisões do Guilherme (23/12, opção A em todas).
   - Pela mesma regra, ficam fora os play-offs de acesso e rebaixamento (1990, 1991, 1992, 2004/05 e 2013/14), com os rebaixados por `SITUACAO_FIXA`.
   - Identidade pelas notas das páginas ("new name for", "apparently played as", "were renamed", "merged"): United Africa Tigers = Tigers = Mukorob Pelagic Tigers = Pepsi Tigers; Eleven Arrows = Black Arrows (1993 e 1994); FC Ongos = Tura Magic; Julinho Athletic = Julinho Sporting; Liverpool de Okahandja = "Liverpool/SKW" (2003/04).
   - Franquias vendidas são clubes separados, como no zim-1: o Bucks Buccaneers (2024/25 em diante, a vaga do Civics comprada pelo Orlando Pirates) e o Civics; o Ramblers e o UNAM.
   - O Nampol e o Khomas NAMPOL ficam separados.
   - Nomes com a cidade por colisão ou por serem genéricos: Orlando Pirates de Windhoek (rsa-1), Liverpool de Okahandja, Chelsea de Grootfontein, Benfica de Tsumeb, Young Ones de Windhoek, Young African de Gobabis, Ramblers de Windhoek e outros. Sem cidade, o país: Challengers (Namíbia), porque o lca-1 já tem um Challengers.
   - Correções pela fonte: 2008/09 (a linha do Chief Santos pela soma dos jogos e pelos pontos) e 2013/14 (o 2-0 dado e depois anulado).
   - Mando trocado em 5 jogos (2013/14 e 2014/15) em que a RSSSF repete o mando do turno e o ogol dá o outro.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos de 1985 a 1996 (só 2 em 1985 e os 4 do playoff de 1994), o playoff do título de 1990 ("no data available"), a tabela final de 1990 (só as dos grupos de 11/jul), as posições de 1995 e 1996, parte dos jogos de 1997/98 a 2004/05 (de 119 a 232 por temporada, alguns só com o vencedor) e os jogos de 2011/12. A cidade de alguns clubes antigos também falta (Hungry Lions, Sorrento Bucs, Explorer XI, Challengers). Fonte que resolveria: o arquivo da NFA, The Namibian, New Era ou Republikein. Também faltam quase todos os autores dos gols e os cartões.
7. **Onde a revisão deve olhar primeiro:**
   - as classificações incompletas de 1985, 1987, 1989, 2001/02, 1995 e 1996;
   - 1988, 1991 e 1993: tabelas que a própria página marca como inconsistentes ficam como publicadas;
   - a final de 1994, dada ao African Stars;
   - os confrontos com o mesmo mando nos dois turnos, sem 2ª fonte, de 1997/98 a 2005/06;
   - os 5 mandos corrigidos pelo ogol em 2013/14 e 2014/15;
   - a identidade do Bucks Buccaneers (franquia do Civics comprada pelo Orlando Pirates);
   - "Explorers Eleven Arrows" (1996), que ficou como o Eleven Arrows;
   - o Okahandja United, que o ogol chama de "Liverpool Okahandja" em 2018/19.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Namíbia (NAM).

## Recado de fim de coleta — mwi-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:**
   - `mwi-1` (Campeonato Malauiano): 42 edições de 1983 a 2025, todas com campeão (o National Playoff de 1983 a 1985 e a Super League de 1986 a 2025).
   - 4.898 jogos, todos da RSSSF: 36 decididos fora de campo, 22 só com o vencedor, 10 não jogados, 10 empates sem placar e 5 abandonados.
   - 11.611 gols, 451 com autor; 0 cartões.
   - 65 clubes, todos novos.
   - Artilheiros em 5 anos (os de duas fontes, como no COD1-009).
   - Fontes:
     - RSSSF: a lista de campeões, sem vice, e as páginas de temporada de 1983 a 2025. Até 1997/98 há só o campeão, os participantes ou uma tabela incompleta; de 1998/99 a 2006, a tabela final e parte dos jogos; a temporada inteira de 2007 em diante.
     - ogol (Liga do Maláui): os jogos de 2017 a 2025, sem 2022, para conferir; 1.677 casados.
     - Wikipédia en: a lista de campeões e vices e a de artilheiros do artigo "Super League of Malawi", e os artigos de temporada como 3ª fonte.
2. **Commit:** o deste recado (`Coleta Malawi (mwi-1): 42 edições, 4.898 jogos`).
3. **Teste de carga:** `mwi-1: 42 edições, 4898 jogos, 65 clubes novos -> OK` (numa cópia do banco).
4. **Pedidos ao banco e ao painel:**
   - carregar o `mwi-1`; **país novo: MWI (Malawi, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas** com os rótulos das páginas da RSSSF, mistos:
     - ano civil de 1983 a 1995, de 2014 a 2019 e de 2022 a 2025, e também 2004, 2006, 2007 e 2008 (a 2008 acabou em 04/01/2009);
     - duas metades de 1995/96 a 2002/03 e de 2009/10 a 2013/14, e a 2020/21 (novembro de 2020 a outubro de 2021);
     - a **2005/06 é a temporada de fevereiro a dezembro de 2005**;
     - não há edição de 2003, 2010, 2021 nem 2026;
   - **3 pontos por vitória** em todas as edições;
   - **1983 a 1985**: o "National Playoff" entre os 2 primeiros das ligas de Blantyre e de Lilongwe (em 1985 também do Norte), só com o campeão (1985 com os 2 primeiros);
   - **15 edições sem jogos**: 12 só com o campeão e 3 com a classificação incompleta da página (1985, 1992 e 1997/98). Outras **8 têm "jogos incompletos"**: 1986, 1998/99 (parte do 2º turno, pela matriz) e de 1999/00 a 2006 (2004 com a classificação incompleta, a ordem de 8 dos 14 clubes);
   - **1997/98**: o Mighty Wanderers (Telecom Wanderers) em 1º, como a lista, embora a tabela incompleta ponha o Bata Bullets na frente;
   - **2014**: a tabela já tira 9 pontos do Silver Strikers e 6 do Mighty Wanderers;
   - **2015**: o play-off do rebaixamento (março de 2016) entra como grupo do rebaixamento; o Airborne Rangers e o Dedza Young Soccer caem.
5. **Decisões tomadas:**
   - O escopo e as decisões do Guilherme (23/12, opção A em todas). Pela mesma regra, ficam fora os play-offs do rebaixamento contra os clubes das ligas regionais (1999/00, 2000/01 e 2001/02).
   - Identidade pelas notas das páginas ("renamed", "become", "formerly", "aka"):
     - Nyasa Big Bullets = Bata, Total Big, Bakili e Big Bullets;
     - Mighty Wanderers = Limbe Leaf, Telecom, MTL, Be Forward e Mighty Mukuru Wanderers;
     - MDC United = Berec Power Pack;
     - Michiru Castles = ACT Stars;
     - Dwangwa United = DWASCO; Nchalo United = Illovo; Eagle Strikers = Nkhata Bay Police;
     - Civil Service United = EPAC United = Pakeeza;
     - Mzuzu University = Mzuni = Mzuzu Warriors; Mzuzu City Hammers = Ekwendeni Hammers; Mzuzu United = Super Eagles;
     - FISD Wizards = Surestream Academy; Mlatho Mponela = Mponela United; Creck Sporting = Kawinga FC.
   - Sem nota da RSSSF, pela Wikipédia en: Mighty Tigers = ADMARC Tigers = Tigers FC = Azam Tigers; ESCOM United = Super ESCOM; Michiru Castles = Hardware Stars.
   - Separados: o CIVO United (1986 a 2016) e o Civil Service United (o EPAC renomeado em 2017, "in an apparent attempt to reestablish relegated CIVO United"); o Blantyre United (o ESCOM Reserves) e o ESCOM United; o Max Bullets e o Nyasa Big Bullets.
   - Nomes com a cidade, por colisão ou nome genérico: Red Lions de Zomba (o lbr-1 já tem "Red Lions FC"), Blue Eagles de Lilongwe, Blackpool de Lunzu, University FC de Blantyre e Civil Service United de Lilongwe.
   - Casos de jogos e de datas:
     - 2005/06: o CIVO x Bullets de 18/12 entra como derrota para os dois, como a tabela conta;
     - o ogol de 2024 casa o FOMO e o Creck Sporting pelo nome (no ogol eles vêm com o código "999999");
     - datas: nas temporadas que começam de abril a junho e acabam em fevereiro, a janela é própria (ver `precisa_comum`).
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1983 a 1997/98: só um de 1986; nada mais;
   - a maior parte dos de 1998/99 a 2006 (de 41 a 162 por temporada);
   - as tabelas de 1983, 1984, 1987 a 1991 e 1993 a 1996/97, e a tabela final completa de 2004;
   - a cidade de alguns clubes (Creck Sporting, Baka City, Kabwafu United, Sable Farming, Ekhaya, Max Bullets, WTC United, Spearhead);
   - fonte que resolveria: o arquivo da FAM ou da SULOM, ou o The Nation e o Daily Times;
   - quase todos os autores dos gols e os cartões.
7. **Onde a revisão deve olhar primeiro:**
   - 1983 e 1988 (o Berec Power Pack e o MDC United juntos, contra a contagem da lista da RSSSF);
   - 1987 (o CIVO United campeão sem tabela) e 1997/98 (o campeão abaixo na tabela incompleta);
   - 2004 (a classificação incompleta) e 2005/06 (a "final" dada como derrota para os dois);
   - 2015 (o play-off do rebaixamento);
   - a identidade:
     - do Mighty Tigers com o ADMARC Tigers, e do ESCOM United com o Super ESCOM;
     - do Michiru Castles com o Hardware Stars;
     - do Civil Service United com o EPAC United, separado do CIVO United;
     - do Eagle Strikers de 1997/98 com o de 2007;
   - o ogol de 2024 (12 placares 0-0 e 8 datas diferentes) e o de 2023 (o Mighty Wanderers no lugar do Mighty Tigers num jogo).
8. **Próxima competição:** a definir pelo agente da África.

País novo: Malawi (MWI).

## Recado de fim de coleta — sle-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `sle-1` (Campeonato Serra-Leonês), 38 edições de 1980 a 2025/26, com 37 campeões; a 2020 (2019/20, abandonada pela Covid-19) fica sem campeão.
   - **Jogos:** 2.384, todos da RSSSF, e 1.676 deles casados com o ogol. São 40 decididos fora de campo, 33 só com o vencedor, 12 abandonados, 7 empates sem placar e 3 não jogados.
   - **Gols:** 4.330, dos quais 172 com autor; 0 cartões.
   - **Clubes:** 43, todos novos.
   - **Artilheiros:** em 1 ano (2000/01, rótulo 2001), os de duas fontes, como no COD1-009.
   - **Fontes:**
     - RSSSF: a lista de campeões, sem vice, e as páginas de temporada. Até 2010 elas trazem parte dos jogos; de 1983 a 1999, quase só o campeão; a temporada inteira em 2011, 2014 e de 2019 em diante.
     - ogol (Liga da Serra Leoa): todos os jogos da 2019 e de 2021/22 a 2025/26, para conferir.
     - Wikipédia en: a lista de campeões (2ª fonte), a tabela do artigo da 2019 (3ª fonte) e a lista de artilheiros.
2. **Commit:** o deste recado (`Coleta Serra Leoa (sle-1): 38 edições, 2.384 jogos`).
3. **Teste de carga:** `sle-1: 38 edições, 2384 jogos, 43 clubes novos -> OK` (numa cópia do banco atual).
4. **Pedidos ao banco e ao painel:**
   - **Carga e país:** carregar o `sle-1`. **País novo: SLE (Serra Leoa, CAF)**, criado pelo `competicao.json` (conferir a bandeira).
   - **Temporadas:** os rótulos seguem a lista da RSSSF, em ano civil até 2020 e em duas metades de 2021/22 em diante.
     - Algumas edições de rótulo de um ano duraram duas metades: 1996, 2000, 2006, 2008, 2010, 2012 e 2020. O `ano_inicio` e o `ano_fim` mostram isso.
     - A 2001 é a Premier League de 2001, da página 2000/01; a 2009 tem os jogos de 2009, da página 2008/09.
     - Não há edição de 2002 a 2004, 2007 nem de 2015 a 2018.
   - **Pontos:** 2 por vitória até 1994, 3 de 1995 em diante.
   - **Formatos:**
     - 1980 a 1982 e 2005: mata-mata ou final.
     - 1992: dois grupos, e a fase final só com a ordem (`ORDEM_FINAL`).
     - 2000: os grupos de Freetown, a 2ª fase (eliminatórias) e a fase final em dois grupos.
   - **Edições com pouca informação:**
     - 8 com "jogos incompletos": 1980, 1981, 2000, 2001, 2005, 2006, 2008 e 2010.
     - 17 sem jogos:
       - só o campeão em 1983, 1985 a 1988, 1995 e 1997 a 1999;
       - campeão e vice em 1989;
       - classificação incompleta da página em 1984, 1990, 1991 e 1993 (e, nas edições com jogos, em 2006, 2008 e 2010);
       - só a tabela em 1994, 1996 e 2012.
   - **Sem vice:** a 2000 (não se conhece jogo entre os vencedores dos grupos) e a 2013 (a tabela é a de 22/09, e o título foi decidido no jogo de 20/10).
5. **Decisões tomadas:**
   - **Escopo:** o aprovado, com as decisões do Guilherme (23/12, opção A).
   - **Pelos precedentes:**
     - os grupos de qualificação de 2000/01 e o play-off deles ficam fora, como na moz-1 1999/00;
     - a Southern Province League de 1981 também fica fora.
   - **Identidade pelas notas das páginas:**
     - FC Kallon = Sierra Fisheries;
     - Bo Rangers = Kakua Rangers (a mesma temporada usa os dois nomes);
     - Wilberforce Strikers = Central Parade = Cenegal;
     - East End Tigers = Gem Stars;
     - Freetonians SLIFA = Mount Aureol SLIFA;
     - Bullom Stars = Lamboi;
     - Mount Aureol = Mount Aureol Strikers = Mount Aureol Galaxy;
     - "Kambul Eagles" é o Kamboi Eagles (erro de digitação);
     - em 1982, Port Loko District = Bai Bureh Warriors e Kenema District = Kamboi Eagles; o Bo District fica como Kakua Warriors.
   - **Freetown United = Freetown City:** pela Wikipédia en e pelo ogol; a RSSSF não liga os dois.
   - **Nomes com a cidade:** Real Republicans de Freetown e Ports Authority de Freetown. Young Professionals ganhou o país, "(Serra Leoa)".
   - **Jogos e datas:**
     - em 2009/10, quatro jogos escritos duas vezes com o mesmo placar saem (`CORRIGE`);
     - na 2019, o ogol tem as datas um ano depois, e elas são lidas com o ano corrigido;
     - na 2007/08 e na 2021/22, o ano anda com a ordem da página (`ANO_SEQUENCIAL`).
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - a maior parte dos jogos de 1980 a 2010;
   - quase todos os anos de 1983 a 1999 (só o campeão ou o topo);
   - a 2002/03 (um jogo, fora do escopo);
   - quase todos os autores dos gols e os cartões.

   Fonte que resolveria: o arquivo da Sierra Leone Football Association ou a imprensa de Freetown.
7. **Onde a revisão deve olhar primeiro:**
   - **1981:** "Maes" e "Kono", na disputa do 3º lugar, só com esse nome.
   - **1982:** o Kakua Warriors (seria o Kakua Rangers / Bo Rangers?).
   - **Freetown United = Freetown City:** a junção dos dois.
   - **1986 e 1995:** a Wikipédia dá outro campeão.
   - **Mando repetido:** a página põe o mesmo mandante duas vezes em 5 pares de 2008, 8 de 2010, 1 de 2013, 1 de 2019 e 2 de 2021/22.
   - **Classificações:** a de 2000 (os dois grupos da fase final emendados) e a de 2013 (a tabela de 22/09).
   - **Datas do ogol:** na 2021/22, o ogol põe o turno de 2021 em 2022.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Serra Leoa (SLE).

## Recado de fim de coleta — bdi-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `bdi-1` (Campeonato Burundiano), 62 edições de 1963 a 2025/26: 61 com campeão e 2003 sem (interrompido em agosto, "abandoned"). São 3.762 jogos, todos da RSSSF: 25 decididos fora de campo, 14 só com o vencedor, 7 abandonados, 4 empates sem placar e 2 não jogados. Há 9.023 gols, 2 com autor, e 0 cartões. São 65 clubes, todos novos. Artilheiro em 1 ano (2008, o único com duas fontes, como no COD1-009). Fontes:
   - RSSSF: a lista de campeões, com o vice só na nota [*2] do Vital'ô, e as páginas de temporada. De 1963 a 1996 não há página, só o campeão; de 1997 a 2009 há parte dos jogos e topos de tabela; de 2010 em diante, a temporada inteira.
   - ogol (Liga do Burundi): os jogos de 2017/18 a 2025/26 e 5 de 1999, para conferir. São 2.154 jogos casados.
   - Wikipédia: a lista de campeões do artigo en (e a do fr em 2024/25 e 2025/26), a de artilheiros do en, e os artigos de temporada en e fr como 3ª fonte da tabela.
2. **Commit:** o deste recado (`Coleta Burundi (bdi-1): 62 edições, 3.762 jogos`).
3. **Teste de carga:** `bdi-1: 62 edições, 3762 jogos, 65 clubes novos -> OK` (numa cópia do banco).
4. **Pedidos ao banco e ao painel:**
   - carregar o `bdi-1`. **País novo: BDI (Burundi, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas:**
     - ano civil de 1963 a 2010, sem 1973 e 1993;
     - duas metades de 2010/11 a 2025/26;
     - o 2010 (de 24/12/2009 a junho de 2010) e o 2010/11 são edições diferentes;
     - a 2026/27 fica de fora;
   - **2 pontos por vitória até 1994**, 3 de 1995 em diante. Não há tabela com números antes de 2001; vale a regra das ligas vizinhas;
   - **de 1963 a 1996 só o campeão** (e o vice Vital'ô nos 7 anos da nota [*2]);
   - **2003 sem campeão**, com os 7 jogos conhecidos (rodadas 1 e 11);
   - **de 2005 a 2007 só a fase nacional:**
     - 2005: a final;
     - 2006: as semifinais de ida e a final;
     - 2007: 2 grupos, semifinais e final;
   - **1997 a 2009 com "jogos incompletos"**, e classificação incompleta da página em 1998, 2000, 2001, 2004 e 2008 (só o topo);
   - **2009:** a classificação é a tabela da 22ª rodada (de 26), sem vice;
   - **1997:** sem vice;
   - **número de clubes pela página** quando a classificação só tem o topo: 2000, 2001, 2003, 2005, 2008 e 2009;
   - **2013/14:** um jogo não disputado (Les Guêpiers du Lac x Inter Star).
5. **Decisões tomadas:**
   - **Escopo** e as decisões do Guilherme (23/12, opção A em todas):
     - 1973 e 1993 ficam de fora; 2003 entra sem campeão;
     - de 2005 a 2007, só a fase nacional;
     - em 2001 e 2004, a liga de Bujumbura (o Interior de 2001 fica de fora);
     - os rótulos seguem as páginas da RSSSF;
     - Maniema = Maniema Fantastique, TP Bata = Vital'ô, LLB Académic = LLB S4A;
     - o vice vem da RSSSF onde houver.
   - **Identidade** pelas notas das páginas ("renamed", "merged into", "full name"):
     - Athlético Olympique = Athlético Academy = Athlético New Oil (fusão de 2021/22; o ogol usa o mesmo código);
     - LLB S4A = LLB Amasipiri;
     - Bujumbura City = Les Guêpiers du Lac;
     - Magara Star = Nyanza United;
     - Ngozi City (Muremera) = Olympic Muremera;
     - BG Green Maze = BG Green Farmers;
     - BS Dynamik = Burundi Sports Dynamic (o campeão de 1972), pela Wikipédia en.
   - **Separados:**
     - Inter FC e Inter Star;
     - o Espoir de 1969 e o Espoir de Gatumba;
     - o Le Messager de Ngozi e o de Bujumbura;
     - os dois Ngozi City (o ex-Olympic Muremera e o ex-Lumière, de 2024/25);
     - o Flambeau de l'Est e o Flambeau du Centre;
     - a Académie Tchité e Les Jeunes Athlétiques.
   - **Nomes genéricos levam a cidade** (Aigle Noir de Makamba, Royal FC de Muramvya, Santos de Cibitoke, Elite de Bujumbura, FC Touba de Bujumbura...). Não há colisão com os outros pacotes.
   - **Divergências que ficam explicadas no relatório:**
     - 2014/15: a derrota por 0-1 dada aos dois faz a tabela contar um gol contra a mais para o Inter Star e a Académie Tchité;
     - o mesmo mandante nos dois turnos em vários confrontos de 2008 a 2018/19;
     - o ogol troca o mando em 8 jogos e dá outra data em 47.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1963 a 1996 (a RSSSF não tem página);
   - a maior parte dos jogos de 1997 a 2009 e as classificações completas de 1998, 2000, 2001, 2004, 2008 e 2009;
   - o placar dos jogos "bt"/"lt" (em 1999 o ogol dá dois: ficaram fora, pela regra do placar da RSSSF);
   - quase todos os autores dos gols e os cartões.

   Fonte que resolveria: o arquivo da Fédération de Football du Burundi (FFB) ou a imprensa de Bujumbura (Le Renouveau, Iwacu).
7. **Onde a revisão deve olhar primeiro:**
   - 2009 (a tabela da 22ª rodada como classificação) e 2008 (só o topo de 4);
   - 2005 a 2007 (a fase nacional);
   - 1999 (os dois "bt" que o ogol dá com placar);
   - 2010 (22 confrontos com o mesmo mandante nos dois turnos, sem 2ª fonte);
   - 2014/15 (a derrota dada aos dois);
   - 2020/21 (Athlético x Aigle Noir: o ogol indica o mando trocado na página);
   - a regra de 2 pontos até 1994 (sem tabela que confirme);
   - as identidades: Athlético New Oil (fusão), BS Dynamik = campeão de 1972, Bujumbura City = Les Guêpiers ("apparently"), os dois Ngozi City (o ogol usa o mesmo código) e o Espoir de 1969 (a nota [*V] diz que o Vital'ô se chamou Espoir em 1971-72, mas a lista conta o título de 1969 à parte).
8. **Próxima competição:** a definir pelo agente da África.

País novo: Burundi (BDI).

## Recado de fim de coleta — lbr-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `lbr-1` (Campeonato Liberiano), 55 edições de 1963 a 2025/26, 52 com campeão e 3 sem (1969, 2003 e 2019/20). Tem 2.296 jogos, todos da RSSSF: 32 decididos fora de campo, 32 só com o vencedor, 4 W.O., 13 empates sem placar, 9 abandonados e 3 não jogados. São 5.805 gols, 408 com autor, e 0 cartões. São 75 clubes, todos novos. Há artilheiros em 2 anos (2018 e 2020/21), os de duas fontes, como no COD1-009. Fontes:
   - RSSSF: a lista de campeões, sem vice, e as páginas de temporada de 1969 a 2025/26. Até 2000/01 só há tabelas, classificações incompletas, participantes ou o campeão. De 2002 a 2016 há parte dos jogos. A temporada inteira vem de 2013/14 em diante, menos 2015 e 2016.
   - ogol (Liga Libéria): todos os jogos de 2013/14 a 2024/25, sem 2015, 2016 e 2019/20, para conferir. Foram 1.245 jogos casados.
   - Wikipédia en: a lista de campeões e a de artilheiros do artigo "LFA First Division", e os artigos de temporada como 3ª fonte.
2. **Commit:** o deste recado (`Coleta Libéria (lbr-1): 55 edições, 2.296 jogos`).
3. **Teste de carga:** `lbr-1: 55 edições, 2296 jogos, 75 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `lbr-1`; **país novo: LBR (Libéria, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas:**
     - ano civil até 2009; o "1999" é a página 1998/99 e o "2000/01" é a página 1999/2000;
     - depois vêm 2010/11, 2012, 2013, 2013/14, 2015, 2016, 2016/17, 2018 e 2019;
     - de 2019/20 em diante, sempre duas metades;
     - o "2013" (turno único do 1º semestre de 2013) e o 2013/14 são edições diferentes;
     - não há edição de 1956-62, 1968, 1970, 1971, 1975, 1977, 1982, 1990 nem 2026/27;
   - **2 pontos por vitória até 1989** (a soma da tabela de 1989 prova; antes, presumido). São 3 de 1992 em diante; em 1991 não há dados e ficou 3;
   - **de 1963 a 2000/01 quase não há jogos** (só os 2 de 1969 e os 2 de 2000/01):
     - 20 edições só com o campeão;
     - classificação incompleta da página em 1979, 1984, 1986, 1989, 1994, 1996 e 1999. Em 1984, 1986, 1994 e 1999 são os participantes, sem posição, com a observação;
     - 1992 e 1993 só com as tabelas;
   - **14 edições com "jogos incompletos"**: 2000/01, 2002, 2004 a 2009, 2010/11, 2013, 2015, 2016, e 1969 e 2003, que não terminaram. A classificação de 2010/11 é só o campeão;
   - **sem campeão:**
     - 1969, anulada, sem classificação;
     - 2003, abandonada pela guerra civil, com a tabela depois de 3 rodadas;
     - 2019/20, abandonada pela Covid-19, com a tabela da interrupção;
   - **2025/26:** sem os 28 jogos do Jubilee FC (incluído pela CAS e excluído depois da 24ª rodada); vale a tabela final de 14 clubes;
   - **finais entre os campeões dos grupos:** em 2015 em ida e volta e em 2018 em jogo único. Os play-offs do rebaixamento entre clubes da 1ª divisão entram (2015 e 2021/22).
5. **Decisões tomadas:**
   - O escopo e as decisões do Guilherme (23/12, opção A em todas).
   - Pela mesma regra:
     - em 2016 vale a tabela publicada, e a correção sugerida pela RSSSF fica fora;
     - em 2016/17 vale a tabela de 10/9, depois do W.O. dado ao LPRC Oilers;
     - em 2008 os W.O. entram com 2-0, pela nota da página;
     - os "awd" de 2009 sem placar dão a vitória a quem compareceu;
     - a linha do UMC Roots de 2009 foi corrigida: 12 empates fecham os jogos e os pontos da própria linha.
   - Identidade pelas notas das páginas ("renamed", "formerly", "known as"). Ficaram unidos:
     - LISCR FC e Barcelona;
     - Nimba United e Adorence FC;
     - Shoes FC e BUSA;
     - Red Lions FC e Fatu FC;
     - Ganta Black Stars e International Black Star;
     - Global Pharma e Borough FC;
     - FC Fassell, FC Kallon-Liberia e Muscat FC;
     - MC Breweries e Monrovia Breweries International;
     - USA Invaders, USA FC e United Soccer Ambassadors.
   - O FC Fassell de hoje e o FC Fassell de Sanniquellie (2012 a 2019) ficaram separados: os dois se enfrentaram na copa de 2019/20.
   - Ficaram unidos sem nota explícita (pendência): Roots FC e UMC Roots; Jubilee FC e PYC Jubilee.
   - Nomes repetidos ou genéricos:
     - com a cidade: "Cedar United de Monrovia" (há um na dma-1) e "Young Eagles de Monrovia";
     - com o país, porque as fontes não dão a cidade: "Exodus FC (Libéria)" (há um na dma-1), "Liverpool (Libéria)", "Olympic FC (Libéria)", "Alliance FC (Libéria)" e "St Anthony FC (Libéria)".
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - Todos os jogos de 1963 a 2000/01 (fora 4).
   - A maior parte das tabelas antigas: 20 anos só com o campeão.
   - Parte dos jogos de 2002 a 2016: os "---" e " - " sem resultado ficam de fora, e 2012 não tem nenhum jogo.
   - O ogol não tem jogos antes de 2013/14 nem em 2015, 2016, 2019/20 e 2025/26.
   - Quase todos os autores dos gols e os cartões.
   - Fonte que resolveria: o arquivo da Liberia Football Association ou a imprensa de Monrovia (Daily Observer, The New Dawn, FrontPage Africa).
7. **Onde a revisão deve olhar primeiro:**
   - 1986, 1994 e 1999: os participantes sem posição.
   - 1999: a liber00 marca o LPRC Oilers como "champions 98/99", e a Wikipédia também dá o LPRC Oilers.
   - 2002, 2007, 2008 e 2015: a classificação junta o topo da página com as tabelas da 1ª fase, a tabela da RSSSF com resultados inferidos ou a soma dos jogos.
   - 2021/22: o "awarded 3-0?" de Nimba United x LPRC Oilers. A tabela da RSSSF conta o 2-1 de campo; a Wikipédia conta o 3-0.
   - Identidade: Roots FC e UMC Roots; Jubilee FC e PYC Jubilee; os dois FC Fassell (a Wikipédia en trata como um clube só); MC Breweries e Monrovia Breweries International; o Monrovia Black Star com os "Black Stars" de 1989 a 1994 e o "L. Black Star" de 2010/11.
   - O ogol chama o Nimba FC de 2019 de "Nimba Kwadoe".
8. **Próxima competição:** a definir pelo agente da África.

País novo: Libéria (LBR).

## Recado de fim de coleta — eth-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `eth-1` (Campeonato Etíope), 80 edições de 1944 a 2025/26, 79 com campeão e 2019/20 sem campeão (anulada pela Covid-19); 5.175 jogos (todos da RSSSF; 19 decididos fora de campo, 19 só com o vencedor, 20 não jogados, 11 abandonados, 6 empates sem placar); 11.356 gols, 6 com autor; 0 cartões; 75 clubes, todos novos (71 da Etiópia e 4 da Eritreia); artilheiros em 4 anos (os de duas fontes, como no COD1-009). Fontes: RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1944 a 1997 só alguns jogos soltos, a tabela de 1984 e as classificações incompletas de 1972 e 1994; a temporada inteira de 1997/98 em diante, menos 2000/01, 2005/06 e 2007/08, incompletas, e 2010/11 e 2011/12, só com a tabela), ogol (Campeonato da Etiópia: os jogos de 2015/16 a 2018/19 e de 2020/21 a 2025/26 e as finais de 1953 e 1997, para conferir: 2.462 de 2.478 casados), Wikipédia (a lista de campeões do artigo en, a de artilheiros do en e do pt, artigos de temporada de 2008/09 a 2024/25 como 3ª fonte).
2. **Commit:** o deste recado (`Coleta Etiópia (eth-1): 80 edições, 5.175 jogos`).
3. **Teste de carga:** `eth-1: 80 edições, 5175 jogos, 75 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `eth-1`; **país novo: ETH (Etiópia, CAF)**, criado pelo `competicao.json` (conferir a bandeira); **também ERI (Eritreia, CAF)**, criado pelo `paises.csv` do pacote, para os 4 clubes de Asmara e da Eritreia (Asmara Brewery, Embassoyra, Tele SC e Key Baher; decisão do Guilherme): conferir a bandeira;
   - **temporadas**: ano civil de 1944 a 1997 (não há 1945, 1946 nem 1947) e duas metades de 1997/98 a 2025/26; o 1997 (o playoff) e o 1997/98 (a 1ª National League) são edições diferentes;
   - **2 pontos por vitória até 1993**, 3 de 1994 em diante;
   - **43 edições só com o campeão** (de 1948 a 1995); jogos incompletos em 1944, 1953, 1964, 1996 e 1997 (os poucos jogos dos playoffs), 2000/01, 2005/06 e 2007/08; só a tabela em 1984, 2010/11 e 2011/12; classificação incompleta da página em 1972 (só o saldo), 1994, 2000/01 (a tabela final, com uma linha que não soma), 2005/06 (só os 2 primeiros) e 2007/08 (25 clubes, só o saldo);
   - **2019/20** sem campeão (a tabela da interrupção, 17 rodadas); **1991, 1992 e 2006/07** abandonados, com o título dado pela federação (em 2006/07 o Hawassa City fica em 1º, acima do Saint George, que tinha mais pontos na interrupção);
   - **2024/25**: o Wolkite City, excluído depois de dois W.O., fica no fim da classificação com 0 jogos (os 18 jogos dele "não jogados").
5. **Decisões tomadas:** escopo e as decisões do Guilherme (23/12, opção A em todas); pela mesma regra, fora o play-off de acesso e rebaixamento de 2020/21 e os 3 clubes de Tigré sem jogos; identidade pelas notas da lista e das páginas ("includes", "now called", "aka", "renamed"): Saint George = Brewery, Mekelakeya = Army = Mechal = Defence, Ethio Electric = Mebrat Hail = EELPA = EEPCO, Ethiopian Coffee = Ethio-Bunna, Ethiopia Medhin = Insurance, Commercial Bank of Ethiopia = Banks, Dire Dawa Railway = Medr Babur, Jimma Aba Jifar = Jimma City, Midre Genet Shire = Suhul Shire, Arba Minch City = Arba Minch Textile; juntados sem nota explícita o Police de 1984 e o Omedla, o Woldya City e o Woldia SC; o 3º de 1994 ("Textiles") sem identidade, como "Textiles (Etiópia)"; 2004/05 completa (a pesquisa a dava como incompleta); 1944 com a final "BMME bt Fortitudo" (só o vencedor). Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos de 1944 a 1996 (só alguns soltos; de 1948 a 1995 quase só o campeão), parte de 2000/01, 2005/06 e 2007/08 e os jogos de 2010/11 e 2011/12; fonte que resolveria: o arquivo da Ethiopian Football Federation ou a imprensa de Addis Abeba (Ethiopian Herald, Addis Zemen); quase todos os autores dos gols e os cartões.
7. **Onde a revisão deve olhar primeiro:** 1999/00 (a tabela não fecha consigo mesma: 381 gols pró e 383 contra) e 2001/02 (Muger Cement e Ethiopia Medhin); 2006/07 (o jogo depois da tabela da interrupção e o campeão abaixo em pontos); 2000/01 (a linha do Wonji Sugar); 2010/11 e 2011/12 (a Wikipédia en difere em 6 e 10 linhas); a identidade do Police de 1984, do Woldya City, do Arba Minch Textile e do "Textiles" de 1994; o ogol, que chama o Jimma Aba Coffee de 2016/17 de "Jimma Aba Jifar" (o mesmo código 229511: cuidado com o escudo).
8. **Próxima competição:** a definir pelo agente da África.

País novo: Etiópia (ETH).

## Recado de fim de coleta — les-1 — 23/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `les-1` (Campeonato Lesotiano), 56 edições de 1970 a 2025/26, todas com campeão; 3.667 jogos
   (todos da RSSSF; 26 decididos fora de campo, 26 abandonados, 3 não jogados, 2 só com o vencedor); 8.237 gols, 3 com
   autor; 0 cartões; 55 clubes, todos novos; artilheiros em 4 anos (os de duas fontes, como no COD1-009). Fontes: RSSSF
   (lista de campeões, sem vice; as páginas de temporada: a tabela final em 1988, 1989, 1992, 1993 e 2011/12, parte dos
   jogos de 1999 a 2006/07, a temporada inteira de 2007/08 em diante), ogol (Campeonato do Lesoto: os jogos de 2017/18 a
   2025/26 e a final de 2000, para conferir; 1.661 casados), Wikipédia (a lista de campeões e a de artilheiros do artigo
   en, os artigos de temporada en e fr como 3ª fonte da tabela).
2. **Commit:** o deste recado (`Coleta Lesoto (les-1): 56 edições, 3.667 jogos`).
3. **Teste de carga:** `les-1: 56 edições, 3667 jogos, 55 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `les-1`; **país novo: LES (Lesoto, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil de 1970 a 1997, 1997/98 (a lista da RSSSF diz 1998), ano civil em 1999 e 2000, duas
     metades de 2000/01 a 2019/20, **2021/22 de dez/2020 a mai/2022** (ano_inicio 2020, ano_fim 2022; a Wikipédia en e o
     ogol dizem 2020/21) e duas metades de 2022/23 a 2025/26; não há edição 1998 nem 2020/21;
   - **2 pontos por vitória até 1993**, 3 de 1999 em diante (de 1994 a 1997/98 não há tabela; fica o 3);
   - **25 edições só com o campeão** (1970 a 1987, 1990, 1991, 1994 a 1997/98) e **5 só com a tabela final** (1988, 1989,
     1992, 1993 e 2011/12);
   - **9 edições com "jogos incompletos"** (1999 a 2006/07): a classificação só tem o campeão em 2001/02, 2003/04,
     2004/05 e 2005/06 (tabelas parciais, decisão do Guilherme) e só o topo em 1999, 2000, 2000/01 e 2002/03; em 2006/07
     a tabela final de 16 clubes com 37 jogos;
   - **1999**: a liga parcial e a fase final ("Championship Playoff", 6 jogos, que deu o título ao LDF); **2000**: só a
     final entre os vencedores dos grupos (LPS 3-1 LDF);
   - **2019/20**: abandonada pela Covid-19 com 129 jogos, Bantu campeão declarado, sem rebaixados;
   - **2017/18**: 13 clubes (o Sundawana foi expulso; os jogos dele estão fora do pacote).
5. **Decisões tomadas:** escopo e as decisões do Guilherme (23/12, opção A em todas); identidade pelas notas da RSSSF:
   Lesotho Defence Force = RLDF = LPF, Lesotho Correctional Services = LPS, Maseru Brothers = Maseru United, Sundawana =
   Mpharane Celtics, Likila United = Qalo; juntados sem nota explícita: LMPS = RLMP (1988 a 1993), Roma Rovers = NUL
   Rovers = Maseru Rovers, Mazenod Swallows = Maseru Swallows, Mphatlalatsane (Maseru e depois Leribe); separados o LMPS
   de Mafeteng (2006/07) e o Police (Maseru), campeão de 1972; o "Arsenal Maseru" do ogol de 2023/24 e 2024/25 é o ACE
   Maseru e o "Likila United" de 2023/24 é o Limkokwing University (os jogos batem); 1999 sem os cinco jogos repetidos de
   9 e 10/08; 2008/09 com a linha do Joy consertada pelos jogos (12-9-9); 2025/26 com o 6-1 do Lijabatho (a liga contou
   5-1, a tabela da RSSSF conta 6-1). Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos de 1970 a 1998 e a maior parte de 1999 a 2006/07 (a RSSSF só tem o campeão
   até 1987, tabelas em 4 anos e de 1 a 66 jogos por temporada de 1999 a 2006/07); os jogos de 2011/12; os vices de
   1970 a 1987, 1990, 1991, 1994 a 1997/98 e de 2001/02, 2003/04, 2004/05 e 2005/06; fonte que resolveria: o arquivo da
   Lesotho Football Association (LeFA) ou a imprensa de Maseru (Lesotho Times, Public Eye); quase todos os autores dos
   gols e os cartões.
7. **Onde a revisão deve olhar primeiro:** 1999 (a liga parcial, a linha "Leribe 1-1 Linare" e a rodada repetida de 9 e
   10/08); 2000, 2000/01 e 2002/03 (o topo da classificação); 2008/09 (a linha do Joy); 2009/10 (os 3 gols tirados do
   Roma Rovers); 1993 (a linha do Bantu, "mistake apparently with Bantu"); a identidade do LMPS e do RLMP, do Roma Rovers
   e do Maseru Rovers, do Mazenod Swallows e do Maseru Swallows e do Police de 1972; o ACE Maseru (o ogol o chama de
   "Arsenal Maseru", com o código do Arsenal: seria o mesmo clube?).
8. **Próxima competição:** a definir pelo agente da África.

País novo: Lesoto (LES).

## Recado de fim de coleta — cta-1 — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:**
   - `cta-1` (Campeonato Centro-Africano): 52 edições de 1968 a 2024/25, 49 com campeão; 1998, 2002 e 2019/20 sem campeão.
   - 1.041 jogos, todos da RSSSF: 35 só com o vencedor, 13 decididos fora de campo, 6 empates sem placar, 6 abandonados, 5 anulados, 2 não jogados e 1 W.O.
   - 2.862 gols, nenhum com autor; 0 cartões.
   - 37 clubes, todos novos e todos de Bangui.
   - Nenhum artilheiro: a RSSSF dá o de 2015/16, 2016/17 e 2017/18, mas sem 2ª fonte (COD1-009).
   - Fontes:
     - RSSSF: a lista de campeões, sem vice, e as páginas de temporada. De 1968 a 1992 quase só o campeão; a temporada inteira em 1993, 1993/94 (até a 21ª rodada), 2021/22 e 2024/25; parte dos jogos nos outros anos.
     - ogol (Campeonato da Rep. Centro Africana): só os 3 jogos da fase final de 2003, e 1 casado.
     - Wikipédia: a lista de campeões do artigo en, mais a do fr para a 2024/25; as tabelas dos artigos fr de 2010 e 2015/16, que copiam a RSSSF.
2. **Commit:** o deste recado (`Coleta República Centro-Africana (cta-1): 52 edições, 1.041 jogos`).
3. **Teste de carga:** `cta-1: 52 edições, 1041 jogos, 37 clubes novos -> OK` (numa cópia do banco base).
4. **Pedidos ao banco e ao painel:**
   - carregar o `cta-1`; **país novo: CTA (República Centro-Africana, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil de 1968 a 2012, mais a 1993/94, e duas metades de 2013/14 em diante, menos a 2016 (ano civil, entre a 2015/16 e a 2016/17);
     - não há edição de 1969, 1970, 1972, 1987, 2007, 2013 nem 2014/15;
     - a 1993 começou em 24/12/1992: os 6 jogos da 1ª rodada têm data de 1992;
   - **2 pontos por vitória até 1993/94**, 3 depois;
   - **classificação**:
     - 24 edições só com o campeão e 1998 sem nada;
     - o topo da tabela ou a ordem, às vezes só com os pontos, em 1981, 1982, 1984, 2000, 2004, 2006, 2011, 2013/14, 2016 e 2016/17;
     - só o campeão também em 1993/94, 2001, 2003, 2009, 2012 e 2018/19, onde a página só tem tabelas do meio da temporada ou poucos jogos;
     - 2011 tem só o 1º e o 8º, sem vice;
   - **formatos especiais**:
     - 1999: só o playoff final de 4 clubes;
     - 2003: dois grupos de 8 e uma fase final abandonada;
     - 2020/21: dois grupos de 10 e a "Final" Red Star x DFC8, em 3 jogos (ida, volta e desempate);
   - **2019/20**: abandonada pela Covid-19 e sem campeão; a classificação é a tabela de 7 de março, sem situação;
   - **tabelas que não fecham**, publicadas como estão:
     - 2015/16: as linhas do Olympique Réal e do Sporting Club de Bangui;
     - 2017/18: o Anges de Fatima com "[-3?]";
     - 2023/24: os gols.
5. **Decisões tomadas:**
   - O escopo e as decisões do Guilherme (24/12, opção A em todas):
     - de 2020/21 a 2023/24 entra a Ligue de Bangui; o Championnat National fica de fora;
     - 1998 e 2002 entram sem campeão;
     - 1969, 1970 e 1972 ficam de fora;
     - a Super Ligue 2025/26 espera a página da RSSSF;
     - rótulos 1993/94, 2018/19 e 2015/16;
     - 2020/21 com o playoff;
     - em 2003 e 2001 vale o campeão declarado;
     - a era colonial fica de fora.
   - Identidade pela RSSSF e pela decisão:
     - Olympique Réal = Réal Olympique Castel;
     - Stade Centrafricain = SCAF Tocages;
     - Sporting Club de Bangui = Publique Sportive Mouara = Sporting Moura;
     - FC FDS = FACA = Armée Centrafricaine;
     - Anges de Fatima = ASDR (os "Diables Rouges" de 1984);
     - Espoir Club de Bégoua = ECB.
   - Ficam separados: o Castel Foot e o Olympique Réal, o EFC5 e o ECB, o FC SOS e o SOS Pius Njawe, e o FCDN de 2001 e o FC FDS.
   - Por precedente:
     - as tabelas do meio da temporada não viram classificação;
     - 2003: o W.O. contra o ASCOM é trocado pelo jogo remarcado (`CORRIGE`);
     - 2013/14: o jogo mandado repetir fica anulado.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1968 a 1992 e de 1995 a 2012, que a RSSSF não tem ou só tem em parte;
   - o campeão de 1969, 1970, 1972, 1987 e 2007;
   - a Super Ligue 2025/26, que ainda não tem página;
   - os autores dos gols e os cartões;
   - fonte que resolveria: o arquivo da Fédération Centrafricaine de Football (FCF) ou a imprensa de Bangui (Radio Ndeke Luka, Centrafrique Presse).
7. **Onde a revisão deve olhar primeiro:**
   - 1993/94: as tabelas fecham com os jogos, mas a classificação fica só com o campeão;
   - 2003: os grupos da 8ª rodada vêm por `CORRIGE`; o ogol põe o Réal Comboni no lugar do Olympique Réal;
   - 2006: muitos "bt", "lt" e "drw";
   - 2020/21: o FC FDS 1-3 JS Boeing, que a tabela de resultados da RSSSF conta como 3-1; a ordem entre os dois grupos;
   - a identidade de alguns clubes:
     - o "Abeilles du Stade Centrafricain" de 1999 entrou como Stade Centrafricain;
     - o FCDN de 2001;
     - o SCB, que a copa de 2004 chama de "Sté C. Brasserie".
8. **Próxima competição:** a definir pelo agente da África.

País novo: República Centro-Africana (CTA).

## Recado de fim de coleta — ssd-1 — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `ssd-1` (Campeonato Sul-Sudanês), 10 edições de 2013 a 2025/26, todas com campeão; 493 jogos
   (todos da RSSSF; 1 decidido fora de campo, 4 só com o vencedor, 1 anulado e jogado de novo, 1 abandonado e jogado de
   novo); 1.681 gols, 7 com autor; 0 cartões; 49 clubes, todos novos; artilheiros em nenhum ano (a lista do artigo en da
   Premier League não tem 2ª fonte, como no COD1-009). Fontes: RSSSF (lista de campeões e vices; as páginas de temporada de
   2013 a 2025/26: até 2015 só parte dos jogos, o torneio inteiro de 2017 em diante), ogol (Campeonato Sudão do Sul: 62
   jogos casados, os de 2017, 2019 e 2023 e as finais de 2015 e 2018, para conferir), Wikipédia (a lista de campeões do
   artigo fr como 2ª fonte, as do en e do pt para comparar, a tabela do artigo en de 2024-25 como 3ª fonte).
2. **Commit:** o deste recado (`Coleta Sudão do Sul (ssd-1): 10 edições, 493 jogos`).
3. **Teste de carga:** `ssd-1: 10 edições, 493 jogos, 49 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `ssd-1`; **país novo: SSD (Sudão do Sul, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil de 2013 a 2025 e 2025/26 em duas metades. A 2025 foi de dez/2024 a mai/2025 (ano_inicio
     2024, como a "1996" da sle-1). Não há edição de 2016 nem de 2020 a 2022;
   - de 2013 a 2024 a edição é a **fase nacional entre campeões regionais**: grupos ou zonas e uma fase final (triangular
     em 2014, 2019, 2023 e 2024; final em jogo único em 2015, 2017 e 2018). Em 2018 há ainda os grupos A1 e A2, o
     desempate do A2 e a final do grupo A. A 2025 e a 2025/26 são **pontos corridos** com 14 clubes;
   - **3 edições com "jogos incompletos"**: 2013 (6 jogos), 2014 (22) e 2015 (só a final). Em 2013 e 2014 a classificação
     é calculada e não há vice;
   - os clubes de Abyei (área disputada com o Sudão) têm país SSD.
5. **Decisões tomadas:**
   - o escopo e as 8 decisões do Guilherme (24/12, opção A). Pela mesma regra, ficam fora o "South Sudan Tournament
     2013" (agosto e setembro) e a National League de 2026 (hoje a 2ª divisão);
   - identidade pelas notas e listas das páginas ("aka", a lista da MTN Cup de 2015) e pelo código do ogol: Tiger de
     Kuajok = Tiger United; Aweil United = 22 Brothers; Al-Salam de Wau = Salaam FC (Wau) de 2023; Al-Merikh de Renk de
     2017 = El-Merriekh (Renk) de 2023; Lizira Super Star = Super Star (Yei);
   - ficam separados o Aweil Star e o Aweil United, e o Al-Merikh de Abyei e o Abyei City (o ogol junta os dois pares);
     também o Olympic de Bentiu e o de Renk, e os Al-Malakia de Juba e de Torit;
   - 2018: o jogo extra de 19/10 fica fora;
   - 2025/26: Atlabara x Kator de 23/01 (dado 2-0, decisão anulada, jogo repetido) não vale.
   Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - a maior parte dos jogos de 2013 a 2015: 2013 com 6 resultados e sem final; 2014 com 4 jogos sem resultado e 3 só com
     o vencedor; 2015 só com a final;
   - as tabelas de 2013 e 2014;
   - Nile City x Al-Gadesia (2018) e Tiger x Aweil United (2019), sem resultado;
   - quase todos os autores dos gols, os cartões e os artilheiros (fonte única).
   Fonte que resolveria: a South Sudan Football Association ou a imprensa de Juba (Juba Monitor, Eye Radio, Radio Tamazuj).
7. **Onde a revisão deve olhar primeiro:**
   - 2013 e 2014: classificação calculada com poucos jogos;
   - 2015: final 3-1 na RSSSF e 1-0 no ogol e no texto da Wikipédia fr;
   - 2018: grupos A1 e A2, desempate, final do grupo A, e os pênaltis da final, 5-6 na RSSSF e 6-7 no ogol;
   - 2025/26: o jogo dado 2-0 ao Bentiu City, o anulado e o abandonado;
   - a identidade do Tiger de Kuajok (pela lista da MTN Cup), do Al-Salam de Wau de 2023, do Aweil United x Aweil Star e
     do Al-Merikh de Abyei x Abyei City.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Sudão do Sul (SSD).

## Recado de fim de coleta — mri-1 — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `mri-1` (Campeonato Mauriciano), 82 edições de 1935 a 2025/26: 80 com campeão (81 títulos, com 1957 dividido entre o FC Dodo e os Faucons) e 2019/20 e 2020/21 sem campeão (abandonadas pela Covid-19 e anuladas). São 2.767 jogos, todos da RSSSF: 15 decididos fora de campo, 2 só com o vencedor, 23 anulados ou não jogados (22 deles do Olympique de Moka em 2007/08) e 13 abandonados. Há 8.058 gols, 1.360 com autor (de 2006/07 a 2010 e o jogo de 1993/94), e 0 cartões. São 51 clubes, todos novos. Os artilheiros entram em 10 anos, só os de duas fontes, como no COD1-009. Fontes:
   - RSSSF: a lista de campeões (sem vice) e as páginas de temporada de 1982/83 a 2025/26. Até 1996/97 há só a tabela final ou o campeão, 1997/98 tem metade da 1ª fase, e de 1998/99 em diante há a temporada inteira, menos 2011 e 2011/12, que só têm a tabela;
   - ogol (Campeonato das Maurícias): os jogos de 2016/17 a 2025/26, sem a 2019/20, para conferir (794 jogos casados);
   - Wikipédia: a lista de campeões e a de artilheiros do artigo en "Mauritian Premier League", e os artigos de temporada en e fr como 3ª fonte da tabela.
2. **Commit:** o deste recado (`Coleta Maurício (mri-1): 82 edições, 2.767 jogos`).
3. **Teste de carga:** `mri-1: 82 edições, 2767 jogos, 51 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `mri-1`. **País novo: MRI (Maurício, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas:** ano civil de 1935 a 1976; duas metades de 1976/77 a 1998/99; 2001 (de novembro de 2000 a setembro de 2001, com `ano_inicio` 2000), 2002 e 2003; duas metades de 2003/04 a 2008/09; 2010 e 2011; duas metades de 2011/12 a 2022/23; 2024; 2024/25 e 2025/26. Não há edição de 1940, 1941, 1943, 1952, 1956, 1960, 1969, 1970, 2000 nem 2021/22;
   - **2 pontos por vitória até 1993/94**, 3 de 1994/95 em diante. Os pontos da tabela de 1994/95 não fecham com nenhum sistema: vão no `ajuste_pontos`, com a observação;
   - **1957, título dividido:** coluna `co_campeao` (Faucons), sem vice (D-07);
   - **46 edições só com o campeão** (`num_clubes` vazio), 8 só com a tabela final, e 1982/83 só com a ordem e os pontos. **3 edições com "jogos incompletos"**: 1985/86 e 1993/94 têm um jogo cada, e 1997/98 tem metade da 1ª fase, com o topo da classificação pela Super League dos 4 primeiros;
   - **2019/20 e 2020/21:** sem campeão, com a tabela da interrupção;
   - **2004/05 e 2005/06:** fase preliminar e "Fase final" (a Super League dos 8 primeiros);
   - **2007/08:** o Olympique de Moka fica no fim da classificação com 0 jogos, porque teve os resultados anulados.
5. **Decisões tomadas:**
   - o escopo e as decisões do Guilherme (24/12, opção A em todas);
   - pela regra da moz-1, ficam fora os play-offs de acesso e rebaixamento com clubes da 2ª divisão (1997/98, 2004/05, 2005/06 e 2014/15). Em 2004/05 o Sodnac e o AS Rivière du Rempart ficam como rebaixados por `SITUACAO_FIXA`;
   - identidade pela lista e pelas notas da RSSSF:
     - um clube só: Cadets Club = Hindu Cadets; Scouts Club = Muslim Scouts Club; US Beau-Bassin/Rose Hill, de antes e de depois de 2000; Maurice Espoir; Faucon Flacq SC = Faucon SC (Curepipe) de 1997/98 = Faucon Noir de 1995/96 e 1996/97 (a Wikipédia fr chama o de 1997/98 de Faucon Noir);
     - separados: os clubes refeitos na reorganização de 2000 e os de antes (Olympique de Moka x Sunrise Flacq United, Curepipe Starlight SC x Curepipe Cosmos e Curepipe SC, Grand Port United x Mahébourg United, AS Port-Louis 2000 x Roche Bois Boy Scouts e Entente RBBS/St. Martin); os Faucons de 1949 a 1958 e o Faucon Flacq SC; o La Cure Waves e o La Cure Sylvester SC;
   - nome com cidade ou país: Police Club de Port-Louis, Racing Club de Quatre Bornes, Young Tigers de Saint-Pierre, Étoile de l'Ouest de Bambous, Garrison (Maurício), Cadets United (Maurício) e Saint Martin (Maurício);
   - 2001: a classificação é a tabela divulgada ("Reported Table");
   - 2015/16: o 5-0 abandonado aos 67' valeu ("result apparently stood");
   - o "Stéphan Praxis" da RSSSF (2003/04 e 2004/05) é o Praxis Rabemananjara.

   Nada espera o Guilherme nesta liga. A junção do Faucon Noir fica para a revisão (item 7).
6. **O que não deu para coletar:**
   - os jogos e as tabelas de 1935 a 1981/82 e das temporadas sem página até 1993/94 (só o campeão);
   - vitórias, empates e gols de 1982/83;
   - os jogos de 1988/89 a 1996/97, de 2011 e de 2011/12 (só a tabela);
   - as rodadas 8 a 14 de 1997/98 e os gols da 14ª rodada da Super League de 2005/06;
   - quase todos os autores fora de 2006/07 a 2010, e os cartões;
   - os artilheiros de 2010 em diante, que só a Wikipédia tem.

   Fonte que resolveria: o arquivo da Mauritius Football Association ou a imprensa de Port Louis (L'Express, Le Mauricien).
7. **Onde a revisão deve olhar primeiro:**
   - 1994/95: os pontos da tabela não fecham;
   - 2001: as duas tabelas e os placares marcados com "?";
   - 2002, 2003, 2005/06 e 2006/07: divergências pequenas sem terceira fonte;
   - 1997/98: os números da classificação são os da 1ª fase;
   - a identidade na reorganização de 2000 e a do Faucon Flacq SC (Faucon Noir, Faucon SC de Curepipe), e os Faucons de 1949 a 1958, que a Wikipédia en liga ao Faucon Flacq SC;
   - 2024/25: o ogol dá o placar ao contrário em 5 jogos;
   - 2014/15: o artilheiro diverge.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Maurício (MRI).

## Recado de fim de coleta — cha-1 — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:**
   - `cha-1` (Campeonato Chadiano): 34 edições de 1961/62 a 2025/26, 32 com campeão e 2016 e 2017 sem campeão (abandonadas).
   - 393 jogos, todos da RSSSF: 14 decididos fora de campo, 4 não jogados e 3 só com o vencedor.
   - 1.224 gols, 7 com autor; 0 cartões.
   - 54 clubes, todos novos.
   - Artilheiros em nenhum ano: não há dois com duas fontes (COD1-009).
   - Fontes:
     - RSSSF: a lista de campeões, sem vice, e as páginas de temporada com a fase nacional (2009/10, 2013, 2014/15, 2016 a 2020, 2022, 2023 e 2025/26). De 1961/62 a 2008 só há o campeão.
     - ogol (Campeonato do Chade): os jogos de 2013 (a final) e de 2018 a 2023, para conferir.
     - Wikipédia: a lista de campeões do artigo en "Chad Premier League" e a do fr "Championnat du Tchad de football" (2ª e 3ª fontes do campeão: batem em 32 de 32), e os artigos de temporada como 3ª fonte da tabela.
2. **Commit:** o deste recado (`Coleta Chade (cha-1): 34 edições, 393 jogos`).
3. **Teste de carga:** `cha-1: 34 edições, 393 jogos, 54 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `cha-1`; **país novo: CHA (Chade, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: rótulos mistos, como a lista da RSSSF:
     - duas metades de 1961/62 a 2000/01 (1961/62, 1964/65, 1965/66, 1971/72, 1972/73 e 1987/88 a 2000/01);
     - ano civil de 2005 a 2008, 2009/10, 2013, 2014/15 (a LINAFOOT 2015, jogada em 2015), ano civil de 2016 a 2023 e 2025/26;
     - não há edição dos anos de campeão desconhecido nem dos não disputados (inclusive 2010, 2011, 2012, 2014, 2021, 2024 e 2025);
   - **23 edições só com o campeão** (1961/62 a 2008); 2009/10 com 2 jogos e 2013 só com a final ("jogos incompletos");
   - **2014/15**: 14 resultados conhecidos e a classificação final só com a posição e os pontos;
   - **2016 e 2017 sem campeão** (abandonadas): em 2016 a Zona de N'Djaména da 1ª fase; em 2017 as zonas e a fase final, com a tabela dos resultados conhecidos;
   - de 2018 a 2023, **dois grupos de 6 e a final** (em 2018 também semifinais e disputa do 3º lugar); a 2025/26 em pontos corridos;
   - **nomes com a cidade** ("Renaissance de N'Djaména", "Gazelle de Sarh", "AS CotonTchad de Moundou"): há muitos homônimos de cidades diferentes.
5. **Decisões tomadas:**
   - o escopo e as decisões do Guilherme (24/12, opção A em todas);
   - pela regra de 2020, a tabela do grupo B (depois da 4ª rodada) fica fora da conferência, e a classificação dos dois grupos sai pela posição no grupo e pelos pontos (`ORDEM_FINAL`); em 2018 o Tourbillon fica em 3º, pela disputa do 3º lugar;
   - em 2014/15, o "champions Sarh" é o AS Kokaga (a lista de participantes);
   - em 2017, o Gazelle (excluído no início da fase final) fica depois dos 11 da fase final;
   - identidade pela cidade e pela zona: AS Lycod de Doba = Lycot = Aslycod; Eléphant de Zakouma (d'Am-Timan = du Salamat); Scorpion de Faya (Bourkou = Borkou); AS Commune de Kélo = AS Mairie de Kélo ("aka"); AS Wadi-Fira = FC Wadi-Fira;
   - separados, com a cidade no nome: os Renaissance de N'Djaména, d'Abéché e de Moussoro; os AS CotonTchad de N'Djaména e de Moundou; os Gazelle de N'Djaména e de Sarh; os Aiglons de N'Djaména e de Hadjer-Lamis; os Foullah Edifice de N'Djaména e de Moussoro; os Elect-Sport de N'Djaména e de Bongor; os AS Santé d'Abéché e d'Amdjarass; os AS Mairie de Moussoro, de Binder e de Pala; os Espoir de Bongor e de Guéra.
   Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1961/62 a 2008 (a RSSSF só tem o campeão);
   - quase todos os de 2009/10, 2013 e 2014/15, e parte das zonas 2 e 3 e da fase final de 2017;
   - os 2 jogos sem resultado da 5ª rodada do grupo B de 2020 (o ogol dá 0-0, que parece marcador);
   - o resultado do play-off do rebaixamento de 2025/26 (Foullah Edifice de Moussoro);
   - quase todos os autores dos gols e os cartões.
   Fonte que resolveria: o arquivo da Fédération Tchadienne de Football Association (FTFA) ou a imprensa de N'Djaména (Tchadinfos, Le Progrès).
7. **Onde a revisão deve olhar primeiro:**
   - 2014/15: a classificação só com os pontos; a tabela da Wikipédia en não fecha (25 e 27 jogos num campeonato de 22 rodadas);
   - 2017: zonas, fase final e o Gazelle excluído;
   - 2020: o grupo B sem tabela final e a `ORDEM_FINAL`;
   - 2022: o ogol chama o Gazelle de Sarh e o Espoir de Guéra de "Gazelle FC" e "Espoir De Bongor" (regras de 2022 no `clubes_cha.py`);
   - a identidade dos AS CotonTchad (em 2017 o "AS Coton/Tchad" é o de Moundou) e dos homônimos;
   - os títulos antigos que a RSSSF diz serem talvez da liga de N'Djaména.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Chade (CHA).

## Recado de fim de coleta — eri-1 — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `eri-1` (Campeonato Eritreu), 25 edições de 1994/95 a 2025/26, todas com campeão; 338 jogos
   (todos da RSSSF; 4 só com o vencedor, 1 abandonado, 1 empate sem placar); 924 gols, 17 com autor; 0 cartões; 46
   clubes, todos novos na cópia do banco (2 deles já estão no `eth-1`, Key Baher e Asmara Brewery, com o mesmo nome de
   exibição e o país ERI); artilheiros em nenhum ano (nenhum com duas fontes, como no COD1-009). Fontes: RSSSF (lista de
   campeões, sem vice; as páginas de temporada: a temporada inteira só em 2004/05, tabelas e poucos jogos em 1995/96,
   1996/97, 2006/07, 2008, 2009 e 2018/19, e os torneios nacionais de 2024, 2025 e 2025/26), Wikipédia (a lista de
   campeões do artigo en, 2ª fonte do campeão; as listas fr e pt para conferir). O ogol não tem a liga, só a Taça da
   Eritrea.
2. **Commit:** o deste recado (`Coleta Eritreia (eri-1): 25 edições, 338 jogos`).
3. **Teste de carga:** `eri-1: 25 edições, 338 jogos, 46 clubes novos -> OK` (numa cópia do banco de 16/12, que não
   tem o `eth-1`; com o `eth-1` carregado antes, serão 44 clubes novos).
4. **Pedidos ao banco e ao painel:**
   - carregar o `eri-1` **depois do `eth-1`**; **país novo: ERI (Eritreia, CAF)**, pelo `competicao.json` (o `paises.csv`
     do `eth-1` cria o mesmo código com o mesmo nome; conferir a bandeira). Key Baher e Asmara Brewery são os mesmos clubes
     do `eth-1`: o pacote do país atualiza a cidade e a região (Asmara, Maekel);
   - **temporadas**: os rótulos são os das páginas da RSSSF. São duas metades de 1994/95 a 2004/05 (as de 1994/95 e de
     2001/02 a 2003/04 não têm página e foram deduzidas do ano final da lista). Depois vêm 2006, 2006/07 (jogos de maio a
     outubro de 2007), o ano civil de 2008 a 2014, 2018/19, 2023, 2024, 2025 e 2025/26 (o torneio de agosto e setembro de
     2026). Não há edição em 1994, de 2015 a 2018 nem de 2020 a 2022;
   - **3 pontos por vitória** em todas as edições;
   - **13 edições só com o campeão** (1994/95, 1997/98 a 1999/00, 2001/02 a 2003/04, 2006, 2010, 2011, 2013, 2014 e 2023)
     e **10 com "jogos incompletos"**. Em 2000/01 e 2012 a classificação é só o campeão (`SO_CAMPEAO`);
   - **classificação como a página traz**:
     - 1995/96 e 1996/97: tabelas só dos jogos conhecidos;
     - 2006/07 (jogos e pontos), 2009 (só o saldo), 2018/19 (só os pontos) e 2025 (só a posição): classificação
       incompleta;
     - 2008: a tabela final, com a linha do Al-Tahrir que não soma;
     - **sem vice** em 1995/96, 1996/97, 2006/07 e 2018/19, porque a tabela é do meio do campeonato;
     - `num_clubes` pelos participantes da página em 1997/98 a 2000/01, 2013 e 2024;
   - **2024, 2025 e 2025/26**: o Eritrean Club Championship (grupos ou liga, semifinais, 3º lugar e final). As finais
     de 2025 (0-0, 5-4) e de 2025/26 (empate sem placar, 4-3) foram decididas nos pênaltis.
5. **Decisões tomadas:**
   - o escopo e as 7 decisões do Guilherme (24/12, opção A);
   - identidade pelas notas "aka": Key Baher = Red Sea = Keih Bahri; Asmara Brewery = Brewery = Asmara Bira/Berra/Beer;
     Al-Tahrir = Police; Awet = Eritrea Shoe Factories; Food Factory = F.P.; Kinfi = Air Force = Haile Ayer; Mdlaw Megbi
     = Megbi; Al-Nasr de Keren = Alneser;
   - juntados pela grafia, sem nota: Edaga Hamus, Geza Banda (com o "Geza Banda Centro"), Akria e Akrai, Maitemenai, Adi
     Kieh, e o "Anseba" de 2025 e 2025/26 com o Anseba Sports Club (Keren);
   - separados: o Denden (Asmara) e o Denden de Keren; o "Asmara" (2004/05) e o Asmara Brewery;
   - nomes com a cidade ou o país: Al-Nasr de Keren, Al-Hilal (Eritreia), LaSalle (Eritreia), City Center de Asmara e
     Chemical de Asmara;
   - 2025: o 3º e o 4º saem do jogo do 3º lugar; 2025/26: o pódio sai do mata-mata (`ORDEM_FINAL`);
   - 1996/97: o jogo abandonado (`CORRIGE`); 2018/19: sem a data da notícia (`CONSERTA_TEXTO`); 2008: a tabela inteira
     pelo `parcial`.

   Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de quase todas as temporadas: só a 2004/05 está completa, e de 1994/95 a 2014 há quase só o campeão, fora
     1995/96, 1996/97, 2006/07 e 2008;
   - os vices de 1994/95 a 2003/04, 2006, 2010 a 2014 e 2023, e os das quatro edições sem vice;
   - os 2 jogos sem resultado de 2025/26 ("unk");
   - os anos sem campeão conhecido: 1994, 2015 a 2018 e 2020 a 2022;
   - os autores dos gols (só 3 jogos de 2025/26) e os cartões.

   Fonte que resolveria: o arquivo da Eritrean National Football Federation (ENFF) ou a imprensa de Asmara (Eritrea
   Profile, Haddas Eritrea, Shabait).
7. **Onde a revisão deve olhar primeiro:**
   - 2004/05: a tabela não fecha consigo mesma (516 gols pró e 515 contra), e 6 linhas diferem só nos gols;
   - 2008: a linha do Al-Tahrir tem 22 jogos e 21 resultados, a do Mdlaw Megbi tem 1 ponto a menos, e o "Ghedem" e o
     "Hintsa", adversários do Tesfa, estão fora da tabela;
   - 1995/96: o Awet tem 2 gols pró a mais na tabela;
   - a identidade do "Anseba" de 2025 e 2025/26, do "Asmara" de 2004/05, do Kinfi (Air Force) e do "Debub" e do
     "Gash-Barka" de 2025 (nomes de região, talvez seleções regionais);
   - os rótulos deduzidos: 1994/95, 2001/02, 2002/03 e 2003/04.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Eritreia (ERI).

## Recado de fim de coleta — stp-1 — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `stp-1` (Campeonato Santomense), 40 edições de 1975/76 a 2026, todas com campeão. São 41 jogos, todos da RSSSF: 40 das páginas de temporada e 1 da lista de campeões. Entre eles, nenhum decidido fora de campo, 1 abandonado com o resultado mantido (2009/10) e 2 decididos nos pênaltis (2004 e 2023). São 129 gols, 91 com autor; 0 cartões; 17 clubes, todos novos. Artilheiros em 12 anos, pela contagem dos gols com autor (só com 2 gols ou mais, como nas Comores). Fontes: RSSSF (a lista de campeões, com o placar da final e o vice; a fase nacional das páginas de temporada, que é a final, de 1979/80 a 2026); ogol (Liga São Tomé e Príncipe: as finais de 2013, 2016, 2018, 2019 e de 2021/22 a 2026, para conferir; 18 jogos casados); Wikipédia (a lista de campeões do artigo en, de 1977 a 2025, e o palmarès do fr para 2026: 2ª fonte do campeão).
2. **Commit:** o deste recado (`Coleta São Tomé e Príncipe (stp-1): 40 edições, 41 jogos`).
3. **Teste de carga:** `stp-1: 40 edições, 41 jogos, 17 clubes novos -> OK` (numa cópia do banco atual).
4. **Pedidos ao banco e ao painel:**
   - carregar o `stp-1`; **país novo: STP (São Tomé e Príncipe, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **a edição é só a fase nacional**, a final entre o campeão da ilha de São Tomé e o de Príncipe: jogo único até 2012 e ida e volta desde 2013. Não há tabela; a classificação tem 2 clubes, calculada com os jogos;
   - **temporadas**: duas metades de 1975/76 a 1994/95 e em 2002/03, 2006/07, 2009/10 e 2021/22; ano civil no resto (1996, 1998 a 2001, 2004, 2011 a 2019, 2023 a 2026). Não há edição em 1982/83, 1986/87, 1991/92, 1997, 2002, 2005, 2006, 2008 e 2020;
   - **2 pontos por vitória até 1994/95**, 3 de 1996 em diante (1996 e 1998 não têm tabela; fica o 3);
   - **13 edições só com o campeão** (1975/76, 1976/77, 1977/78, 1978/79, 1980/81, 1985/86, 1987/88, 1989/90, 1990/91, 1992/93, 1993/94, 1994/95 e 1996). Em 1978/79 e 1980/81 também o vice da lista;
   - **1998**: a final só está na lista da RSSSF; entra sem data e com o mando desconhecido (o campeão como mandante, com observação);
   - **2004**: a final foi jogada em 16/04/2005 (o ano está escrito na página), na edição rotulada 2004;
   - **2014**: o UDRA foi campeão pelo gol fora de casa (2-2 no agregado). **2023**: o 6 de Setembro foi campeão nos pênaltis (6-5), depois de dois 1-1. O painel não deve deduzir o campeão pelos pontos da classificação calculada, que nesses anos empata.
5. **Decisões tomadas:** o escopo e as decisões do Guilherme (24/12, opção A em todas):
   - a era colonial (1935 a 1974) fica de fora;
   - só a fase nacional, sem as ligas das ilhas;
   - 1975/76 (a edição experimental) entra, sem jogos;
   - 1997 ("not awarded") fica de fora;
   - as 13 edições sem final entram só com o campeão;
   - os rótulos seguem a RSSSF;
   - 2009/10 entra com o 3-1 da final abandonada aos 56' ("result stood"), como jogo normal com a nota;
   - 1998 entra com a final da lista, sem data.

   Identidade: um clube só para GD Sundy = FC Sundy = GD da Roça Sundy = Desportivo Sundy; FC Porto Real = Desportivo Porto Real Nova Geração (2014); Sport Operário e Benfica = Os Operários = Operário; Andorinha SC = Andorinhas SC; Bairros Unidos FC = Caixão Grande; Desportivo 6 de Setembro = Desportivo Militar 6 de Setembro; Agrosport = Monte Café (o nome do ogol). Para não confundir com clubes de outros países: "CD Guadalupe" (o Guadalupe da Costa Rica), "Santana FC" (o Santana do Amapá) e "Desportivo 1º de Maio" (o 1º de Maio de Angola).

   Leitura:
   - os autores com vírgula antes do minuto ("Lulu, 57, 87") e entre parênteses (2000) são lidos;
   - "June 45" (2023) é o jogador June aos 45': o `autores.py` da stp-1 só toma por data um dia até 31;
   - as escalações de 2026 saem do trecho.

   Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** a final de 13 edições (de 1975/76 a 1996 a RSSSF quase sempre só tem o campeão; em 1978/79 e 1980/81 só "bt", sem placar); a data e o mando da final de 1998; os autores dos gols de 38 dos 129 gols (as finais de 1981/82, 1984/85, 1998, 2002/03, 2006/07, 2009/10, 2018 e 2024 e a 1ª mão de 2023 vêm sem autores; em 2001 "[Kabagema]" para os dois gols da 1ª mão); os cartões. Fonte que resolveria: o arquivo da Federação Santomense de Futebol ou a imprensa de São Tomé.
7. **Onde a revisão deve olhar primeiro:**
   - 1975/76: só a RSSSF a conta; as Wikipédias começam em 1977;
   - 1992/93: a Wikipédia pt dá o Operários também em 1992, e a nota da RSSSF diz que algumas fontes dão o Praia Cruz em 1992 e em 1997;
   - 1998: o mando da final;
   - 2004: a data em 2005;
   - 2024: a 2ª mão é 23/10 na RSSSF e 26/10 no ogol;
   - a identidade do Desportivo Porto Real Nova Geração (2014) com o FC Porto Real;
   - os "artilheiros" pela contagem, que são os da final, não os da temporada.
8. **Próxima competição:** a definir pelo agente da África.

País novo: São Tomé e Príncipe (STP).

## Recado de fim de coleta — dji-1 — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `dji-1` (Campeonato Djibutiano), 36 edições de 1987 a 2025/26, todas com campeão; 1.421 jogos
   (todos da RSSSF; 5 decididos fora de campo, 9 só com o vencedor, 4 empates sem placar); 4.607 gols, 0 com autor; 0
   cartões; 48 clubes, todos novos; artilheiros em 3 anos (os de duas fontes, como no COD1-009). Fontes: RSSSF (lista de
   campeões, sem vice; as páginas de temporada de 1987, 1988, 1991 e de 2000/01 a 2025/26: até 2010/11 alguns jogos e o
   topo da tabela, a temporada inteira de 2011/12 em diante; de 1994 a 1999/00 não há página), ogol (Liga Jibuti: os
   jogos de 2013/14 e de 2017/18 a 2025/26, para conferir), Wikipédia (a lista de campeões e a de artilheiros do artigo
   en, artigos de temporada de 2015/16 a 2022/23 como 3ª fonte; as listas fr e pt para conferir o campeão).
2. **Commit:** o deste recado (`Coleta Djibuti (dji-1): 36 edições, 1.421 jogos`).
3. **Teste de carga:** `dji-1: 36 edições, 1421 jogos, 48 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `dji-1`; **país novo: DJI (Djibuti, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil em 1987, 1988, 1991, 1994, 1995 e 1996; duas metades de 1996/97 em diante ("1996" e
     "1996/97" são edições diferentes, como na RSSSF); não há edição de 1989, 1990, 1992 nem 1993 (não disputados);
   - **2 pontos por vitória até 1991**, 3 de 2000/01 em diante (de 1994 a 1999/00 não há tabela);
   - **1988 e 1994 a 1999/00 só com o campeão**; 1991 só com a tabela final; 1987 e de 2000/01 a 2009/10 com a
     **classificação incompleta da página** (o campeão, às vezes o topo da tabela, e os outros participantes, que a página
     só lista: ocupam as posições que sobram, com a observação "participante"); 2000/01 a 2007/08 e 2010/11 com "jogos
     incompletos";
   - **2022/23** com 9 clubes (a Police Nationale desistiu antes de começar);
   - **2024/25**: FC Arta x Garde Côtes como derrota para os dois, sem placar (o 1-2 de campo na observação), e -3
     pontos para o Garde Côtes; **2025/26**: três jogos dados 0-3 e -3 pontos para o AS Arta/Solar7 e a Garde Républicaine.
5. **Decisões tomadas:** escopo e as decisões do Guilherme (24/12, opção A em todas): campeões de 1996/97 (FAD), 1997/98
   (CDE) e 1999/00 (AS Boreh) pela RSSSF e pela Wikipédia en; CDE = AS Arta/Solar7 (CDE-Colas, CDE/Arta, Arta/SIHD);
   FNS = FNP = Police Nationale; o FC Arta (FC Arta/SIHD, de 2024/25) separado; a Super Ligue de 2017 a 2019 fora; o jogo
   combinado de 2024/25 como derrota para os dois. Pela mesma regra, identidade pelas notas das páginas: SID = Poste de
   Djibouti; Garde Républicaine = Guelleh Batal; Total = Jeunesse Espoir; AS Espérance Sportive Djibouti =
   Bahache/Université; ACS Hayableh = Académie CS/CNSS; Institut Saoudien = Institut/ETP; Fratacci = FC Barwaqo; ETS
   Bilal = M2I Bilal; SDC Group = Hôpital de Balbala; FC Kartileh = Al-Gamil = Kartileh DjibSat; EAD = EAD/FC Balbala =
   EAD/PK 12; separados o FC Kartileh e o AS Kartileh/UCIG, o Fratacci e o AS Barwaqo, o OCDE e o CDE, o ONED e o ONEAD.
   Nomes genéricos com "de Djibouti" (AS Port, Gendarmerie Nationale, Garde Républicaine, Force Nationale de Police,
   Aéroport, Total, Garde Côtes, Sheraton Hôtel, Q5). Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** quase tudo de 1987 a 2010/11 (de 1994 a 1999/00 a RSSSF não tem página; de 2000/01 a
   2007/08 só uns poucos jogos, muitos listados sem placar, e tabelas do meio da temporada; 2008/09 e 2009/10 só o topo
   da tabela); fonte que resolveria: o arquivo da Fédération Djiboutienne de Football ou o jornal La Nation; os autores
   dos gols e os cartões (as páginas não trazem); os artilheiros de 2018/19 a 2023/24, que só a Wikipédia dá.
7. **Onde a revisão deve olhar primeiro:** a identidade do Al-Gamil como FC Kartileh (2003/04 e 2004/05) e do "Kartileh FC
   (aka Sheraton Hôtel (?))" de 2007/08; o OCDE de 1991 (separado do CDE); o ONED e o ONEAD; o FC Kartileh e o AS
   Kartileh/UCIG; o SDC Group = Hôpital de Balbala; 2009/10 (o vice pela "Top Final (?) Table", com 17 jogos); 2001/02 a
   2005/06 (só o campeão e os participantes sem posição); o "Onead" do ogol em 2013/14 (é o Horizon Djibouti); as datas e
   os 0-0 do ogol em 2023/24.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Djibouti (DJI).

## Recado de fim de coleta — som-1 — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** `som-1` (Campeonato Somali), 48 edições de 1967 a 2025/26, todas com campeão; 1.313 jogos
   (todos da RSSSF; 6 não jogados ou anulados, 2 por W.O. ou só com o vencedor, 1 decidido fora de campo, 1 abandonado);
   3.990 gols, 4 com autor; 0 cartões; 33 clubes, todos novos; nenhum artilheiro (nenhum ano tem duas fontes, como pede
   o COD1-009). Fontes: RSSSF (a lista de campeões, sem vice; as páginas de temporada: 2003 só com a tabela final sem
   os gols, 2004/06 e de 2011 a 2025/26 com todos os jogos que a página traz), ogol (Liga Somália: 882 jogos casados
   em 2013/14, 2018, 2019, 2019/20, 2021, 2022 e de 2023/24 a 2025/26, para conferir), Wikipédia (a lista de campeões
   do artigo en "Somali First Division" como 2ª fonte do campeão; os artigos de temporada em francês como 3ª fonte das
   tabelas).
2. **Commit:** o deste recado (`Coleta Somália (som-1): 48 edições, 1.313 jogos`).
3. **Teste de carga:** `som-1: 48 edições, 1313 jogos, 33 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `som-1`; **país novo: SOM (Somália, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: os rótulos da lista da RSSSF. Ano civil de 1967 a 1971; duas metades de 1971/72 a 1980/81, sem a
     1974/75; ano civil de 1982 a 2003; **2004/06** é uma edição só (de setembro de 2004 a novembro de 2006); depois
     2007, 2009/10, 2011, 2012, de 2013/14 a 2016/17, 2018, 2019, 2019/20, 2021, 2022 e de 2023/24 a 2025/26. A "1971"
     e a "1971/72" são edições diferentes. Não há edição de 1961-66, 1974/75, 1991-93, 1996-97, 2008/09 nem 2026/27;
   - **2 pontos por vitória até 1994** (convenção, porque nesses anos só há o campeão) e 3 de 1995 em diante;
   - **32 edições só com o campeão** (de 1967 a 2002, 2007 e 2009/10). 2002 não teve liga "própria": o Elman é campeão
     pela vaga na Kagame Cup. 2003 só tem a classificação incompleta (pontos e campanha, sem os gols);
   - play-off do rebaixamento em 2011 e 2014/15 e **play-off do título em 2021** (W.O. a favor do Horseed, campeão; o
     Mogadishu City Club é o vice);
   - 2022: o Midnimo, o Raadsan e o Jeenyo desistiram (ficam no fim da classificação, com 0 jogos e o motivo).
     2004/06: o GASCO desistiu antes de jogar (mesmo tratamento).
5. **Decisões tomadas:**
   - escopo e decisões do Guilherme (24/12, opção A em todas): começa em 1967 (a era colonial e a tutela da ONU ficam de
     fora); 2002 só com o campeão; 2004/06 numa edição só; 2008/09 fora; 2003 só com a tabela e 2009/10 só com o campeão;
     Mogadishu City Club = Conis = Banaadir Telecom = Banaadir SC = Mogadishu Municipality; Heegan e Somali Police
     separados; o play-off de 2021 como W.O.;
   - pela regra de sempre, identidade pelas notas das páginas ("were renamed", "returned to their former denomination",
     "reverted to their former name", "aka"): Dekedda = Ports Authority = Ports FC; Sahafi Hotel = SITT Daallo = Sahafi
     FC; LLPP Jeenyo = Lavori Publici = Jeenyo United; Gasko = GASCO = Kesco; Badbaado = Muqdisho FC; Jazeera SC =
     Mogadishu United = KIGS SC. Ficam separados o Marine Club e o Dekedda, e o Dalsan e o Horseed;
   - decisão minha: o Madbacadda FC é o National Printing Agency, campeão de 1983. Base: o nome somali ("aka Madbacadda
     Qaranka"), o ogol e a Wikipédia en;
   - nomes com cidade ou país: Marine Club (Mogadíscio) e Alba (Somália);
   - consertos: as datas do ogol da 2024/25 (um ano antes) foram corrigidas só para casar os jogos; na página de
     2025/26, as datas da rodada 20 tinham "Feb" no lugar de "Jul".
   Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:** os jogos e as tabelas de 1967 a 2002, de 2007 e de 2009/10 (a RSSSF não tem página
   de 1967 a 2001; as de 2002, 2007 e 2009/10 só têm resultados soltos ou copas); os gols de 2003; o campeão de 1961-66,
   1974/75 e 2008/09 (para 2008/09, a en e o ogol dão o Banaadir, sem fonte); os vices de 1967 a 2002; os artilheiros
   (a en só tem 2023/24 e 2024/25, sem 2ª fonte); quase todos os autores dos gols, os cartões e a cidade de 11 clubes.
   Fontes que resolveriam: o arquivo da Somali Football Federation (SFF), a imprensa de Mogadíscio (Hiiraan Online,
   Goobjoog) ou o site footballsomalia.so.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade de três clubes: o Madbacadda (= National Printing Agency?), o Marine Club x o Dekedda (a RSSSF diz
     "related to Dekadaha?") e o Dalsan de 2003 ("[Horseed?]");
   - 2004/06: 38 jogos e a tabela final; a rodada 14 talvez não tenha sido jogada; datas com "?";
   - 2021: o play-off do título por W.O.;
   - 2022: as três desistências;
   - 2023/24: o ogol tem 29 placares diferentes no returno, vários impossíveis;
   - 2024/25: o ogol dá as datas um ano antes;
   - de 1999 a 2003: a RSSSF avisa que os títulos do Elman podem ser de 1997, 1999, 2001 e 2003.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Somália (SOM).

## Recado de fim de coleta — sey-1 — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:**
   - `sey-1` (Campeonato Seichelense): 46 edições de 1979 a 2025/26, 45 com campeão. Em 2002 o título foi dividido: o La Passe é o campeão e o Saint Michel United o co-campeão. A 2020/21 não tem campeão (abandonada).
   - 2.708 jogos, todos da RSSSF: 65 decididos fora de campo, 14 só com o vencedor, 13 abandonados, 5 empates sem placar e 4 não jogados.
   - 8.677 gols, 580 com autor; 0 cartões.
   - 44 clubes, todos novos.
   - Artilheiros em 2 anos, só os que têm duas fontes, como no COD1-009.
   - Fontes:
     - RSSSF: a lista de campeões, sem vice, e as páginas de temporada. De 1988 a 1995 só há tabelas; de 1997 em diante há jogos.
     - ogol (Liga Seicheles): 811 jogos casados, de 2010 a 2013, 2017, 2018, 2019/20 e das fases finais de 2021/22 e 2022/23, para conferir.
     - Wikipédia: a lista de campeões do artigo fr (conferida também com a en e a pt), os artigos fr de temporada como 3ª fonte e a lista de artilheiros do artigo en.
2. **Commit:** o deste recado (`Coleta Seicheles (sey-1): 46 edições, 2.708 jogos`).
3. **Teste de carga:** `sey-1: 46 edições, 2708 jogos, 44 clubes novos -> OK` (numa cópia do banco de 16/12).
4. **Pedidos ao banco e ao painel:**
   - carregar o `sey-1`; **país novo: SEY (Seicheles, CAF)**, criado pelo `competicao.json` (conferir a bandeira);
   - **temporadas**: ano civil de 1979 a 2018 e duas metades de 2019/20 a 2025/26; não há edição de 1976, 1993 nem 2019;
   - **2 pontos por vitória até 1994**, 3 de 1995 em diante;
   - **título dividido em 2002**: a coluna `co_campeao` do `edicoes.csv` traz o Saint Michel United, e a edição fica sem vice, como no D-07. É a primeira liga da África com essa coluna;
   - **17 edições sem jogos**:
     - 13 só com o campeão;
     - 1988, 1990 e 1995 com a classificação incompleta da página;
     - 1994 só com os 12 primeiros dos 21;
   - **6 edições com "jogos incompletos"**: 1997, 1998, 1999, 2001, 2003 e 2016;
   - **2009**: o "Championship Playoff" e o "Relegation Playoff" somam a metade dos pontos da fase regular; ela aparece no `ajuste_pontos`;
   - **de 2020/21 a 2022/23**: grupos Mahé e Inner-Island (nas partidas, o grupo vem por extenso: "Mahé", "Mahé 1", "Mahé 2", "Inner-Island"), fase final e playoffs de baixo. A 2020/21 entra sem campeão;
   - **2019/20**: 23 W.O. ficam sem data, porque a data de 30/06 é fictícia; o Victoria City, excluído, fica em 12º.
5. **Decisões tomadas:**
   - O escopo e as decisões do Guilherme (24/12, opção A em todas).
   - Pela regra da moz-1, o play-off de acesso fica fora em todos os anos.
   - Identidade pelas notas das páginas:
     - Super Magic Brothers = Seychelles Marketing Board = SMB;
     - Red Star Defence Forces = Defence Forces FC, separado do Red Star de Anse-aux-Pins;
     - Saint John Bosco = Bosco FC;
     - Saint Michel United = Saint Michel FC;
     - Light Stars = Lightstars;
     - Rivière Anglaise = English River.
   - Os times de distrito dos anos 1980 são o mesmo clube que os de mesmo nome depois de 1993. A exceção é o Mont Fleuri, separado por decisão.
   - Correções de resultado:
     - 2008: o St Michel x Foresters ("later awarded 2-0?") fica no 2-1, que é o placar com que a tabela fecha;
     - 2016: o Plaisance x St Michel "n/p" vale 0-2 pela tabela;
     - 1995 e 1997: as linhas de tabela que não fecham entram só com jogos, gols e pontos.
   - Nada espera o Guilherme nesta liga.
6. **O que não deu para coletar:**
   - os jogos de 1979 a 1996, que a RSSSF não tem;
   - a maior parte dos jogos de 1997 e 1998 e parte dos de 1999, 2001 e 2003;
   - 7 jogos de 2016 ("tba") e os 10 W.O. do Plaisance no returno, que a página dá só como folga, sem o mando;
   - os 9 últimos da "classification league" de 1994 e o 10º de 1990, que vem sem nome;
   - quase todos os autores dos gols (só 2008 a 2010 e uns jogos de 2017) e os cartões.

   Fonte que resolveria: o arquivo da Seychelles Football Federation ou o jornal Seychelles Nation.
7. **Onde a revisão deve olhar primeiro:**
   - 2000: Saint Louis x Ascot, com um gol a mais de cada lado na tabela;
   - 1994, 1995 e 1997: as tabelas que não fecham;
   - 2016;
   - os W.O. de 2019/20;
   - a ordem abaixo da fase final em 2021/22 e 2022/23;
   - a identidade dos times de distrito com os clubes (Plaisance, Bel Air, Anse Royale, Beau Vallon, Rivière Anglaise) e a do Red Star com o Red Star Defence Forces;
   - o ogol: troca o mando em 22 jogos de 2012 e 2013, não tem a 3ª rodada de 2012 e repete a 13ª de 2013.
8. **Próxima competição:** a definir pelo agente da África.

País novo: Seicheles (SEY).

## Correção — civ-1 (grupos de 2002, 2003 e 2020/21) — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** no `coleta/civ-1/ler_rsssf.py`, o ajuste `GRUPO_PELA_TABELA` (os jogos ficam com o grupo das
   tabelas) não agia: estava fora do laço dos jogos. Agora age em 2002, 2003 e 2020/21. Mudam só os grupos de 161
   jogos; edições, campeões, jogos, gols e classificações ficam iguais.
   - 2002: os jogos passam de "A"/"B" a "1"/"2", como as tabelas publicadas;
   - 2003: os 4 jogos do grupo B da 7ª rodada saem do grupo A (CIV1-011);
   - 2020/21: os jogos ficam nos grupos A e B; a 1ª fase passa a "grupos" (2) e o formato a "2 grupos + fase final"
     (CIV1-010).
2. **Commit:** o deste recado (`civ-1: grupos de 2002, 2003 e 2020/21 pela tabela (CIV1-010, CIV1-011)`).
3. **Teste de carga:** `civ-1: 67 edições, 5007 jogos, 0 clubes novos -> OK` (numa cópia do banco, que já tem a civ-1).
4. **Pedidos ao banco e ao painel:** recarregar a `civ-1`.
5. **Decisões tomadas:** nenhuma nova; é o que a revisão sugeriu.
6. **O que não deu para coletar:** nada novo.
7. **Onde a revisão deve olhar primeiro:** CIV1-010 e CIV1-011 (reconferir).
8. **Próxima competição:** nenhuma; seguem as pendências (parte 2: o código comum).

## Correção — código comum da África (32 ligas) — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** o leitor comum (`coleta/comum-africa/rsssf_africa.py`, `ogol.py`, `wikipedia.py`) ganhou as
   correções que os agentes do multiagente pediram (lista na seção 4 do `coleta/comum-africa/COMECE-AQUI.md`). As 54
   ligas foram regeradas; mudaram 32, sempre em poucos jogos:
   - **W.O. no lugar de "decidido fora de campo" sem placar** ("awarded to X"): bfa, com, gha, ken, les, mwi, nig, uga,
     zam (a tabela conta a vitória sem gols);
   - **decisão revogada:** vale o placar de campo (cmr 2015, ken 2004/05, sen 2023/24) ou "n/p" quando o jogo seria
     refeito (cmr 2005, ken 1998);
   - **"anulado" no jogo certo** (ken 2003/04 e 2006/07, tan 2001: era o jogo de baixo);
   - **datas:** jogos com dois dias possíveis ("[Nov 1 or 2]") ficam sem data, com o texto na observação (bot, cgo, les,
     mwi, nam, rwa, sey, swz, tan, uga, zim, dji); "Round ?" deixa os jogos sem rodada (cta, egy, eqg, gnb, gui, moz);
   - **grupos:** ben 2021 e 2021/22 (grupo "A-B" e "C-D" do rebaixamento, nos jogos e nas tabelas); lby 2025/26 (as
     tabelas da fase final deixam de ser da 1ª fase, e a classificação dos 12 da fase final segue a fase final);
   - **notas** que estavam nos autores passam para a observação (cgo, cmr, cod, mli, nga, sey, tan, uga).
2. **Commit:** o deste recado (`África: conserto do código comum (sugestões do multiagente), 32 ligas regeradas`).
3. **Teste de carga:** as 54 ligas juntas numa cópia do banco: OK.
4. **Pedidos ao banco e ao painel:** recarregar as 32 ligas: ben, bfa, bot, cgo, civ, cmr, cod, com, cta, dji, egy, eqg,
   gha, gnb, gui, ken, lby, les, mli, moz, mwi, nam, nga, nig, rwa, sen, sey, swz, tan, uga, zam, zim (todas `-1`).
5. **Decisões tomadas:** só regras de leitura; nenhuma decisão de escopo.
6. **O que não deu para coletar:** nada novo.
7. **Onde a revisão deve olhar primeiro:** a classificação de lby 2025/26 (LBY1-003); os W.O. novos; os jogos que
   perderam a data por ter dois dias possíveis.
8. **Próxima competição:** nenhuma; seguem as pendências (parte 3: os achados da revisão das 8 ligas revisadas).

## Correção — achados da revisão da África (13 ligas) e "vit_m" (51 ligas) — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** os achados abertos da revisão que são da coleta da África (186), por um multiagente de 9 agentes
   (pendências, parte 3, ordem do Guilherme de 24/12).
   - **Corrigidos ou já resolvidos (179):** CIV1-001 a 023 (menos o 013); LBY1-001 a 020; CGO1-001 a 027 (o 017 fica
     pela D-104 b; o 021 é o "vit_m"); ZAM1-001 a 028; GUI1-001 a 017 e 020; MTN1-001 a 022 (menos o 011; o 014 é o
     "vit_m"; 019 e 022 estavam certos); BOT1-001 a 017 (o 017 fica pela D-141 A); SEN1-001 a 027 (menos o 017; o 011 é o
     "vit_m"); EGY1-001, EGY1-008, RC5-123 (egy); RC5-085, RC5-121 (gha); RC5-080, RC5-122, RC5-124, COD1-009 (cod);
     RC5-080, RC5-122 (tun); RC5-125 (cmr).
   - **Sem fonte (4), ficam como estão:** CIV1-013, MTN1-011, SEN1-017, CMR1-004 (com nga-1).
   - **"vit_m"/"vit_v"** (CIV1-014, CGO1-021, GUI1-011, BOT1-012, MTN1-014, SEN1-011): a vitória sem placar conhecido
     ("A bt B") passa a "vit_m"/"vit_v" em todas as ligas da África que têm esses jogos (51 importar.py; a gui-1 e a bot-1 já
     faziam). Antes era "wo".
   - **Código comum:** o leitor de tabela lê a posição sem ponto e o número colado no nome (cgo-1 2011 e 2012: o Ajax de
     Ouenzé; mtn-1 2005: o ASC Mauritel; lby-1 1970/71; moz-1 1991 e 1994: tabelas de grupo).
   - **O que muda nos dados** (nenhum campeão muda; as listas completas estão nos relatórios `docs/coleta/<slug>.md`):
     - **vices:** civ 2000 (Africa Sports) e 1976 (Alliance Bouaké); cgo 2005 (sem vice, D-102 A); zam 1962 (City of
       Lusaka), 1963 e 1964 (Roan United), 1982 (Mufulira Blackpool), 1997 (Nkana) e 7 edições antigas sem vice; gui 1980,
       1982, 1983, 2001 e 2002 (vices novos); sen 1981 e 1982 (Sonacos);
     - **rebaixados:** entram em lby (17), cgo (16), bot (13), sen (8), gui (7), zam (4), mtn (4); saem de lby (8), civ
       (2), bot (1), mtn (1);
     - **classificações:** lby 1998/99 e 2005/06, civ 1993/1997/1999, bot 2003/04, sen 1993/94 (incompleta), gui 2004/05 e
       2007, zam 1997 e 1999, mtn 2004; e as posições dos eliminados pela D-02 (civ, lby, sen, gui, cgo);
     - **jogos novos do Soccerway:** civ 2011 e 2012 (211), cgo 2011 e 2012 (202), lby 2010/11 e 2025/26 (109);
     - **clubes juntados** (o banco apaga os cadastros que sobram): lby (4), zam (6), cgo (3), sen (3), mtn (2), civ (1);
     - **artilheiros novos** pela D-75: cgo (16), civ (6), lby (2).
2. **Commit:** o deste recado (`África: achados da revisão (13 ligas), vit_m e leitor de tabela`).
3. **Teste de carga:** as 54 ligas juntas numa cópia do banco: OK (os clubes juntados saem como "sem jogo ... apagados").
4. **Pedidos ao banco e ao painel:** recarregar as 48 ligas que mudaram (todas as da África menos gui, bot, egy e as que
   não têm jogo "bt": ver o git do commit); o painel já mostra "vit_m"/"vit_v". BOT1-013: o
   `futebol/carregar_pacotes.py` só renomeia o país quando o nome é igual ao código (o banco segue com "Botswana").
   GUI1-018: a bandeira da Guiné.
5. **Decisões tomadas:** as do `docs/revisao/decisoes-guilherme.md` citadas em cada achado; três confirmações ao
   Guilherme (1990 do Nico United no bot-1, os artilheiros de 2007/08 e 2009/10 da lby-1, os pontos de 2001 da cmr-1),
   com a opção A no pacote.
6. **O que não deu para coletar:** os 4 sem fonte acima.
7. **Onde a revisão deve olhar primeiro:** reconferir os 179; as posições pela D-02; os jogos do Soccerway (civ, cgo,
   lby); as linhas sem posição conhecida (bot 1993 e 1996, gui 2008).
8. **Próxima competição:** nenhuma; seguem as pendências (parte 4: as fontes de fora; parte 5: a 1ª revisão das 33 ligas
   novas).

## Pedido ao agente de revisão — África: 1ª revisão das 33 ligas novas e reconferência — 24/12/2026

Para o agente de revisão (e o agente 1).

1. **1ª revisão (nenhuma foi revisada ainda):** as 33 ligas da fase 1 coletadas de 16/12 a 24/12, que ainda não podem ir
   para o site: `ken-1`, `uga-1`, `moz-1`, `tog-1`, `nig-1`, `swz-1`, `bfa-1`, `cpv-1`, `ben-1`, `gab-1`, `com-1`, `gam-1`,
   `eqg-1`, `mad-1`, `gnb-1`, `rwa-1`, `zim-1`, `nam-1`, `mwi-1`, `sle-1`, `bdi-1`, `lbr-1`, `eth-1`, `les-1`, `cta-1`,
   `ssd-1`, `mri-1`, `cha-1`, `eri-1`, `stp-1`, `dji-1`, `som-1`, `sey-1`. O recado de fim de coleta de cada uma está neste
   arquivo, com o item 7 (onde olhar primeiro). Elas foram feitas com o mesmo código das 21 já revisadas: os defeitos
   que a revisão achou nelas (rebaixado faltando ou a mais, vice de tabela parcial, classificação calculada com 1 ou 2
   jogos) foram consertados nas 8 revisadas e podem estar também nas novas (uma conta rápida apontou rebaixados marcados
   a mais em ken-1, eqg-1, gab-1 e gnb-1).
2. **Reconferência dos consertos de 24/12** (pendências da África, ordem do Guilherme):
   - `be7e9542`: civ-1, grupos de 2002, 2003 e 2020/21 (CIV1-010, CIV1-011);
   - `1eb8e345`: código comum (rsssf_africa, ogol, wikipedia), 32 ligas regeradas;
   - `e7c6e094`: 179 achados das 13 ligas (a lista de ids está no recado "Correção — achados da revisão da África",
     logo acima), o "vit_m"/"vit_v" em 51 ligas e o leitor de tabela (cgo, mtn, lby, moz).
   A regressão é contra o pacote de antes de cada commit (o git mostra). Em todos, nenhum campeão mudou.
3. **Ficam abertos, sem fonte:** CIV1-013, MTN1-011, SEN1-017, CMR1-004 (cmr-1 e nga-1); o SDN1-001 (CAS do Sudão 2026,
   conferido de novo em 24/12: sem decisão).
4. **Do agente 1:** recarregar as ligas mudadas (48 no e7c6e094, 32 no 1eb8e345, a civ-1 no be7e9542); os escudos
   (EGY1-009, MAR1-008, ALG1-006, TUN1-004), o aviso do Sudão (RC5-104), a bandeira da Guiné (GUI1-018) e o nome do
   país no carregador (BOT1-013).
5. **Próximo da coleta da África:** as sugestões dos agentes ao código comum (COMECE-AQUI, item 13ap); a fase 2 (copas)
   só com a ordem do Guilherme.

## Correção — leitor comum da África, sugestões dos agentes (39 ligas) — 24/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** as sugestões que os agentes deixaram para o leitor comum (lista no `coleta/comum-africa/COMECE-AQUI.md`,
   seção 4, "Sugestões dos agentes"): "Week N" como rodada, "Championship Final" sem data, cabeçalhos de data sem dia
   ("[May 16-29]", "[between ... and ...]", "[before ...]", "[ppd]"), "[played Mar 18]" como data do jogo e "[played later]"
   sem data, a ordem dos eliminados pela D-02 (pontos entre tabelas, a ordem da página dentro da mesma tabela) e a nota em
   duas colunas que juntava autores e nota (RC5-122). As 54 ligas foram regeradas e conferidas contra o GitHub; mudam 39.
   - **vice:** só no ken-1, onde estava errado: 1997 Gor Mahia (era Shabana; a tabela da página se partia nas linhas
     "record unknown") e 2000 Oserian (era Mathare United; o minitorneio final "Championship Minileague" passou a ser a
     fase final, com as eliminatórias);
   - **rebaixados, campeões e tabelas publicadas:** nenhuma mudança (1.573 tabelas conferidas, 193 divergentes, como antes);
   - **posições dos eliminados** em várias edições (D-02); **rodadas** novas (rsa, lby, bot, ken: "Week"); **datas**: 167
     jogos (sem data quando a página não dá o dia; o ogol preenche quando tem; lby 1991/92: julho de 1992, não de 1991).
2. **Commit:** o deste recado (`África: sugestões dos agentes ao leitor comum (39 ligas regeradas)`).
3. **Teste de carga:** as 54 ligas juntas numa cópia do banco: OK.
4. **Pedidos ao banco e ao painel:** recarregar as 39 ligas que mudaram (o git do commit mostra a lista).
5. **Decisões tomadas:** só regras de leitura; a D-02 aplicada como o Guilherme respondeu.
6. **O que não deu para coletar:** nada novo.
7. **Onde a revisão deve olhar primeiro:** o ken-1 de 1997 e 2000; as posições pela D-02 nas edições com grupos.
8. **Próxima competição:** nenhuma; as pendências da África estão feitas, e a fase 2 (copas) espera a ordem do Guilherme.

## Correção — 3ª fonte para CIV1-013 e MTN1-011; CMR1-004, SEN1-017 e CAS do Sudão conferidos — 25/12/2026

Para o agente 1 (banco e painel) e o agente de revisão.

1. **O que foi feito:** a pedido do Guilherme (a revisão estava em outra tarefa), a busca de mais fontes para os achados que
   esperavam fonte de fora:
   - **CIV1-013 (civ-1):** imprensa marfinense (Fraternité Matin, sport-ivoire.ci, Xinhua no Abidjan.net, Le Kpakpato
     Sportif). A RSSSF está certa em 17 jogos e no mando de Issia x Stella de 2008 (o Soccerway inverte os dois). Corrigidos:
     2019/20 SOL FC 1-1 AS Tanda em 07/02/2020 (era 07/01); 2012/13, os 5 jogos da 12ª rodada em 27/01/2013 (era 26/01);
     2017/18 FC San-Pédro 3-2 Williamsville AC sem data (a RSSSF dá 11/04, mas as tabelas do Fraternité Matin mostram o
     jogo entre 17/04 e 30/05); 2024/25, 18ª rodada, Inova SCA 0-0 SOL FC (o mando do ISCA, pela imprensa local e pelo
     Soccerway; opção A do Guilherme). Ficam sem 3ª fonte: 2017/18 WAC x Bassam (10/05) e 10 jogos de 1 a 4 dias.
   - **MTN1-011 (mtn-1):** calendário da FFRIM (site antigo no Internet Archive e ffrim.org), canal FFRIM TV, Essirage e
     Maurifoot. Corrigidos: 2015/16 ASC Police 2-0 ASC Kédia (era 2-1); mandos de 2015/16 Garde 3-0 Toujounine e Garde
     2-1 Concorde, e de 2017/18 Teïssir 2-8 Tevragh-Zeïne, Chemal 2-0 Garde e Concorde 2-1 Teïssir. A RSSSF está certa nos
     outros 4 placares (2011/12 Chemal 4-1 Kédia e 5-0 Police; 2012/13 Police 0-4 Nouadhibou) e em 3 mandos. Sem fonte:
     2015/16 Ksar x Police (2-1 no FFRIM TV, 2-0 no Essirage), os outros mandos e as datas. O `revisao/MTN1/sw_x_pacote.txt`
     está desatualizado: 5 mandos já tinham sido corrigidos (MTN1-010).
   - **CMR1-004 (cmr-1, nga-1):** o Soccerway (2017, 2008/09) e o Betexplorer (2018) guardados no Internet Archive dão a data
     da RSSSF em 64 dos 73 jogos (os outros 9 sem fonte) e nenhuma a do ogol: nada a corrigir.
   - **SEN1-017 (sen-1):** nenhuma 2ª fonte (a Wikipédia fr copia a RSSSF e se contradiz; a RSSSF de 1989/90 e 1990/91 não
     diz): fica sem a marca de rebaixado.
   - **Sudão 2026 (sdn-1):** o CAS ainda não decidiu o recurso do Al-Merreikh (notícias até 11/11/2026): fica o Al-Hilal (D-28).
2. **Commit:** o deste recado (`África: 3ª fonte para CIV1-013 e MTN1-011 (civ-1, mtn-1)`).
3. **Teste de carga:** sdn-1, eth-1, civ-1 e mtn-1 numa cópia do banco: OK.
4. **Pedidos ao banco e ao painel:** recarregar a civ-1 e a mtn-1.
5. **Decisões tomadas:** o mando de Inova SCA x SOL FC (2024/25) pela imprensa local (opção A do Guilherme, 25/12).
6. **O que não deu para coletar:** os jogos sem 3ª fonte listados acima.
7. **Onde a revisão deve olhar primeiro:** a mtn-1 2015/16 (a tabela da RSSSF conta o 2-1 do Police x Kédia e passa a divergir
   em 1 tabela, explicado no relatório); o 2017/18 da civ-1 (San-Pédro x WAC sem data). Os achados CIV1-013, MTN1-011,
   CMR1-004 e SEN1-017 podem ser fechados ou atualizados no `achados.csv` com este recado.
8. **Próxima competição:** nenhuma; a fase 2 (copas) espera a ordem do Guilherme.

## Correção — revisão da África: estado dos 186 achados e a D-228 (43 ligas) — 25/12/2026

Para o agente de revisão e o agente 1 (banco e painel). Ordem do Guilherme de 25/12: só consertos da revisão.

1. **O que foi feito:**
   - **Os 26 altos** (CIV1-001, CIV1-002, LBY1-001 a 004, CGO1-001 a 004, ZAM1-001 a 005, GUI1-001, GUI1-002, BOT1-001 a
     003, BOT1-017, MTN1-001 a 003, SEN1-001, SEN1-002): todos tratados no `e7c6e094` (24/12) e conferidos de novo no
     pacote de hoje, cada um contra a fonte do achado:
     - CIV1-001: civ 2000, vice Africa Sports (2º), Sabé 3º;
     - CIV1-002: civ 2001, Toumodi FC e Réveil Club de Daloa sem a marca de rebaixado;
     - LBY1-001 e LBY1-002: lby, os 17 rebaixados com a marca e as 8 marcas a mais tiradas (2001/02 Al-Sawaed no lugar do
       Al-Swihli; 2004/05 só o Al-Nasr; 2009/10 nenhum; 2024/25 o Al-Wefaq com a nota "ficou");
     - LBY1-003: lby 1998/99, as posições 9 a 16 pelo "Relegation Playoff" (Al-Swihli 9º, Intilaq, Wiffak e Soukour
       rebaixados);
     - LBY1-004: lby 2005/06 sem os clubes da 2ª divisão (Al-Soukour, Al-Harati), os grupos do "Promotion/Relegation";
     - CGO1-001: cgo 2005 sem vice (D-102 A); CGO1-002: o Ajax de Ouenzé em 2011 (6º) e 2012 (16º); CGO1-003: os 16
       rebaixados com a marca; CGO1-004: cgo 2015 sem o Pigeon Vert e o TP Mystère (18 clubes);
     - ZAM1-001: 1963 e 1964 vice Roan United, 1982 Mufulira Blackpool, as outras sem vice; ZAM1-002: zam 1997 vice
       Nkana, os 4 rebaixados; ZAM1-003: zam 1999, Lusaka Tigers 10º; ZAM1-004: 1986 Konkola Blades e Kabwe United
       rebaixados, 1981 Roan United na nota da edição; ZAM1-005: 1962 vice City of Lusaka;
     - GUI1-001: os 7 rebaixados; GUI1-002: gui 2007, Soumba FC 15º e Sifo FC 16º (a posição da página);
     - BOT1-001: os rebaixados com a marca (1990 Nico United só na observação, opção A); BOT1-002: Notwane FC sem a
       marca; BOT1-003: bot 2003/04 só com o que a página diz (campeão, vice, repescagem);
     - MTN1-001: o ASC Mauritel em 7º em 2005; MTN1-002: 2004 Gendrim e Terrouzi rebaixados, 2020/21 FC Sahel
       rebaixado, 2005/06 Teyarett e Oasis d'Atar sem marca, com a nota (a página não diz quem caiu); MTN1-003: 2003
       Gendrim sem a marca;
     - SEN1-001: os 8 rebaixados; SEN1-002: sen 1993/94 só com o que a página diz (campeão, vice, os 4 rebaixados).
     O CGO1-002 e o MTN1-001 foram resolvidos pelo conserto do leitor de tabela que foi no próprio `e7c6e094`; nenhum alto
     dependeu do `1eb8e345`.
   - **Os médios e baixos (160):** tratados no `e7c6e094`, menos os 4 sem fonte, que foram ao `0f66d140` (3ª fonte, 25/12).
     Os 14 de identidade de clube conferidos de novo no pacote (CIV1-003 JS Bassam; CIV1-021 Gonfreville = Alliance
     Bouaké; ZAM1-013 a 018 e 020; SEN1-022 a 024) e o CIV1-017 (o motivo do -6 do Africa Sports em 2004).
   - **Não são erro** (seguem uma decisão respondida): CGO1-017 (D-104 b: Elecsport de Bouansa e de Nkayi separados);
     BOT1-017 (D-141: o título de 1999 com nota); MTN1-019 (D-148: separados nas quatro); MTN1-022 (D-147: a tabela da
     página com os convidados do Sudão).
   - **D-228 (regra comum, todas as 54 ligas, como o Guilherme mandou):** o jogo de um intervalo de datas da página fica sem
     data, com "data entre 16/08/2025 e 17/08/2025 (a página dá só o intervalo)" na observação; o dia do ogol (ou do
     Soccerway, na cgo-1) entra só dentro do intervalo; a correção à mão vale. 5.436 jogos com o "data entre ...", 5.143
     sem data e 293 com o dia do ogol ou do Soccerway. Antes, o intervalo de 2 dias ("[Aug 16-17]") ficava com o 1º dia.
2. **Commit:** o deste recado (`África: D-228, intervalo de datas sem data (43 ligas)`).
3. **Teste de carga:** as 54 ligas juntas numa cópia do banco: OK.
4. **Pedidos ao banco e ao painel:** recarregar as 43 ligas que mudaram (só o `partidas.csv`; o git do commit mostra a
   lista); o painel mostra o jogo sem data com a observação.
5. **Decisões tomadas:** a D-228 nas 54 (o Guilherme, 25/12: "aplicar nas 54", também nas 33 sem a 1ª revisão).
6. **O que não deu para coletar:** nada novo (os sem fonte estão no recado da 3ª fonte, acima).
7. **Onde a revisão deve olhar primeiro:** reconferir os 26 altos e fechar no `achados.csv` os 186 (os ids acima); a D-228
   nas ligas com mais jogos mudados (ken 948, sen 457, gnb 430, civ 358, nga 341, rsa 268, tog 188).
8. **Próxima competição:** nenhuma; a fase 2 (copas) espera a ordem do Guilherme.

## Ajuste — pendências de fonte, lote A (ken, uga, moz, tog, nig, swz, bfa, cpv) — 26/12/2026

Para o agente de revisão e o agente 1 (banco e painel). Ordem do Guilherme (25/12): os ajustes de fonte das 33 ligas sem a
1ª revisão antes dela.

1. **O que foi feito** (pesquisa de 25/12 por liga, aplicada em 26/12; detalhes nas PENDENCIAS de cada liga e nos relatórios
   `docs/coleta/<slug>.md`):
   - **ken-1:** 2014 Tusker x Muhoroni 2-0 para o Tusker (a decisão da FKF anulada pela KPL); 2006/07 o jogo repetido sai e
     os dois "later awarded?" ficam com o placar de campo (a FIFA anulou o tribunal da KFF); "Eldoret FC" de 1999-2000 = o
     Rivatex (antes ia para o Eldoret KCC); 1999 com 2 jogos do Daily Nation e a classificação pelas "Reported Standings"
     (Shabana 3º; campeão e vice iguais); 2002 Kisima Bombers 1-2 Nzoia (mando, Nation); 2003/04 o torneio de 8 clubes em
     setembro de 2004, fase própria; grupos de 2000 e 2002 pela tabela; notas em 2001, 2002, 2004/05 e 2020/21. 2000:
     Eldoret FC passa a rebaixado (a linha dele na página).
   - **uga-1:** 2006 com os 3 jogos que o leitor perdia; 2006/07 e 2009/10 com o placar dado; 2004 Moyo x Mityana anulado;
     artilheiros de 2001, 2004 e 2007/08 (Kawowo, 2012); Kiira Young em Kampala; 2 autores falsos de 2001 saem; notas dos
     gols descontados (NB das tabelas).
   - **moz-1:** 2025 encerrada pela LMF na 24ª rodada (A Bola); 1992 Ferroviário de Maputo 0-1 Maxaquene (versão de 2003
     da página); artilheiros de 2009, 2013 e 2021; 2004: a Wikipédia pt erra o campeão (o pacote certo); conferência das
     edições incompletas (1980, 1981, 1985, 1994, 1995).
   - **tog-1:** 2011/12 com os 240 jogos do Flashscore (decisão do Guilherme; 11 das 16 linhas da tabela fecham; a
     classificação é a tabela da RSSSF; 4 jogos com nota); 2016/17 confirmada pelo Flashscore; artilheiros de 2017/18,
     2021/22, 2022/23 e 2023/24 (togofoot).
   - **nig-1:** 2025/26 com a FENIFOOT como 2ª fonte; 2010/11 com a RFI (o topo; a 30ª rodada sem data, "data entre
     23/07/2011 e 24/07/2011"); 2006/07 com as posições da página e o ASAF Zinder com 27 jogos, sem pontos; identidades.
   - **swz-1:** 2011/12 com os 132 jogos do Soccerway (fecham 100%; 12 com mando incerto); artilheiros de 2021/22, 2023/24
     e 2025/26; o Soccerway como 2ª fonte de 2004/05 a 2025/26 (3 placares diferentes, fica a RSSSF).
   - **bfa-1:** 2025/26 com o gioscore como 2ª fonte (tabela idêntica; o ogol da temporada não é confiável); data de US
     Forces Armées x AS Sonabel 24/11/2025; artilheiros de 2003/04 (Ouédraogo e Kanté, 13; decisão do Guilherme).
   - **cpv-1:** a final de 1977 e a ida da final de 1991 (federação, fcf.cv); artilheiros de 2010, 2012, 2015 e 2018; o de
     2001 da Wikipédia é erro; a nota do vice de 2025 voltava a sumir (chave repetida): consertado.
   - **Campeão, vice e títulos:** nenhum muda.
2. **Commit:** o deste recado (`África: pendências de fonte, lote A (8 ligas)`).
3. **Teste de carga:** as 8 ligas (com sdn-1 e eth-1) numa cópia do banco: OK.
4. **Pedidos ao banco e ao painel:** nenhum agora (as 8 ainda esperam a 1ª revisão).
5. **Decisões tomadas:** as quatro do Guilherme de 26/12 (tog-1 2011/12; ken-1 Re-Union; ken-1 2001; bfa-1 2003/04).
6. **O que não deu para coletar:** nas PENDENCIAS de cada liga (temporadas antigas sem fonte; artilheiros de uma fonte só;
   ken-1 2006/07 com os jogos de set. a nov. de 2007 no ano de 2006, falta ajuste por linha).
7. **Onde a revisão deve olhar primeiro:** tog-1 2011/12 e swz-1 2011/12 (jogos novos); ken-1 1999 e 2003/04; nig-1
   2006/07.
8. **Prontas para a 1ª revisão:** uga-1, moz-1, tog-1, nig-1, swz-1, bfa-1, cpv-1. A ken-1 ainda não: falta o ano dos
   jogos de set. a nov. de 2007 (2006/07), que vai com os consertos do parecer de 26/12. Seguem os lotes B, C e D.

## Correção — parecer da revisão de 26/12 (RC5-220 a 240, CGO1-024, ZAM1-025, ZAM1-028) e regras D-245 a D-247 — 26/12/2026

Para o agente de revisão e o agente 1 (banco e painel).

1. **O que foi feito:**
   - **Código comum (rsssf_africa.py), 48 ligas regeradas:**
     - RC5-235 (rsa-1 1998/99): o "replayed Nov 4]" em duas colunas é do jogo de cima: Swallows 2-2 Cosmos em 04/11/1998
       (o replay, com a nota do abandono); AmaZulu 4-2 Santos com "data entre 24/10/1998 e 25/10/1998". A regra das duas
       colunas também tirou o 07/12 que o Dedza x Silver Strikers (mwi-1 2025) tinha ganho do "replayed Dec 7]" do
       Mighty Wanderers x Ekhaya (fica 05/11/2025).
     - RC5-236 (alg-1 1997/98): "Relegation Playoff Group B [Jun 18] !!" é lido: WA Boufarik 0-2 USM Blida em 18/06/1998.
     - RC5-237 (nga-1 2001): "[ca. Feb 14?]" e "[ca. Feb 4]": os 5 jogos sem data, com "data aproximada: ca. 14/02/2001 (a
       página)" (e ca. 04/02/2001); o "ca. Feb 4" deixa de ser lido como autor de gol do jogo de cima.
     - RC5-238: a nota dá o dia: tan-1 2002 Simba x Polisi Morogoro 25/05/2002 ("[May 25; by 1 goal]"); nga-1 2000 Sharks x
       Enyimba 14/06/2000 ("[replay June 14]"); tun-1 1998/99 os 5 com o dia e "data incerta" (D-246: "played later (Sep
       23?)", "Oct 14(?)"); também nam-1 2003/04, alg-1 1998/99 ("[Feb 15, first postponed ...]"), eth-1 e ang-1. Os 6
       de intervalo cru (bot-1 2000/01 2000-01-0077 a 0079 e os outros, rsa-1 2000/01 2000-01-0035, tan-1 2005 2005-0149) já
       estão com o "data entre ..." no pacote do 541ed9fe (D-228): nada a fazer. Na rsa-1 1996/97, 415 jogos ganham a data
       da nota "(Fri, 13/12/96)".
     - RC5-239 (ang-1 2000): Bravos do Maqui x FC Cabinda sem data, "played later; depois de 04/06/2000" (o ogol dá
       03/06, antes da rodada: não entra). A regra vale em todas: o dia do ogol num "played later" só depois da rodada.
     - RC5-240 (D-247): com grupos de tamanhos diferentes, pontos, saldo e gols pró por jogo: alg-1 1963/64 ES Sétif 34º ->
       7º; cod-1 2016/17 AS Dauphin Noir 15º -> 9º, DC Virunga 21º -> 20º; sdn-1 2025 Umm Mughad 17º -> 11º; e as outras
       (posições em 22 ligas; nenhum campeão, vice ou rebaixado muda).
     - D-246 (RC5-234): 450 jogos com o dia "?" da página ganham "data incerta" (cgo-1 15, zam-1 9, e as outras).
     - RC5-229 (civ-1 1998): sem o "; " sobrando (o resto da nota depois do local, e `junta_nota` no comum).
     - D-245: os 293 jogos com o dia do ogol ou do Soccerway dentro do intervalo ficam como estavam.
   - **Ligas:**
     - RC5-232 (zam-1): num_clubes vazio em 1969, 1970, 1974, 1977, 1983, 1988, 1989, 1990, 1992, 1996; 1978 = 14.
     - RC5-233 (cgo-1): num_clubes vazio em 1961, 1967 a 1977/78, 1994 (era 0), 1995 a 1998 e 2000.
     - RC5-234 (zam-1 1972): Mufulira Wanderers x Ndola United ("[Aug 12?]") sem data, com a nota (o Mufulira já joga
       em 12/08). Na página, só esse jogo fica debaixo do "[Aug 12?]"; o City of Lusaka x Green Buffaloes é do "[Aug 12]".
     - CGO1-024 (cgo-1): os 13 jogos com o mando invertido no Soccerway e os 94 com outra data ganham a nota ("o
       Soccerway dá ..."; fica a RSSSF); o fonte_id ganha o "soccerway:<id>".
     - ZAM1-025 (zam-1 2013): a nota "ordem da RSSSF" no Red Arrows e no Zanaco.
     - ZAM1-028: a ficha (seção 8) não fala mais da ESPN, em nenhuma liga da África (nenhuma usa a ESPN); a seção 10 lista
       as pastas de fonte que a liga tem.
     - RC5-220 (mtn-1 2019/20): JAHE El Mina 0-0 ASC Police em 02/11/2019 (mando invertido, pelo calendário da FFRIM); a
       FFRIM entra no motivo do MTN1-007. O Nouadhibou x Ksar segue com a nota.
     - RC5-221 (mtn-1): os 5 pares com o mesmo mandante nos dois turnos ganham a nota (o que a FFRIM e o Soccerway dizem);
       os jogos invertidos voltam a casar com o ogol (o jogo do ogol com o mando de antes, virado).
   - **Achados no caminho (já corrigidos):**
     - tog-1 2004/05 (decisão do Guilherme, 26/12): a classificação pela tabela final da 2ª fase: **vice Dynamic
       Togolais** (era AC Semassi; a regra apontava a linha do título e valiam as poules da 1ª fase). Campeão igual (AS OTR).
     - ken-1 2006/07: os jogos de set. a nov. de 2007 (a liga vai de set/2006 a nov/2007) saíam com o ano de 2006.
     - nga-1 2001: os jogos de nov. e dez. de 2000 ("Round 1 (2000)") saíam com o ano de 2001.
   - **RC5-230:** a "opção A" dos artilheiros da Líbia (lby-1, 24/12) é: ficam fora os de 2007/08 e 2009/10 (uma fonte
     só ou divergentes).
2. **Commit:** o deste recado (`África: parecer da revisão de 26/12 e regras D-245 a D-247`).
3. **Teste de carga:** as 54 ligas juntas numa cópia do banco: OK.
4. **Pedidos ao banco e ao painel:** recarregar as ligas que mudaram, depois da reconferência (o git do commit mostra a lista).
5. **Decisões tomadas:** D-245 a D-247 (do Guilherme, 26/12); tog-1 2004/05 (do Guilherme, 26/12).
6. **O que não deu:** nada do parecer (CIV1-013 e MTN1-011 em parte e SEN1-017 seguem com o motivo de 25/12).
7. **Onde a revisão deve olhar primeiro:** tog-1 2004/05 (vice); rsa-1 1996/97 (415 datas novas); as posições pela D-247;
   o "data incerta" (450 jogos).
8. **Próximo:** os lotes B, C e D das pendências de fonte das ligas sem a 1ª revisão.
