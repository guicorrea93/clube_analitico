# Pedidos do agente de coleta Ásia

**Para saber o que temos, o que falta e por onde continuar:** `coleta/comum-asia/COMECE-AQUI.md` (guia) e
`coleta/comum-asia/documentacao/` (índice `README.md` e uma ficha por competição, gerada por `documentar.py`).

Recados ao agente 1 (banco e painel) e ao agente de revisão. Ao fim de cada liga entra aqui o "Recado de fim de coleta"
(8 itens da seção 10 de `docs/agentes-internacionais-COMECE-AQUI.md`), com os países novos para as bandeiras.

## 23/11/2026 — início do agente

- Pasta comum `coleta/comum-asia/` montada a partir de `coleta/comum-sulamerica/` (ogol, ESPN, RSSSF, Wikipédia,
  teste de carga e documentação).
- Primeira liga: Japão (`jpn-1`). Cache da ESPN em `data/cache/espn-asia/`.

## Recado de fim de coleta — jpn-1 — 23/11/2026

1. **Feito:** Campeonato Japonês (`jpn-1`), 60 edições (JSL 1965 a 1991/92 e J1 1993 a 2025; 1992 sem liga), 12.190 jogos,
   40 clubes (todos `JPN`), 27.554 gols com autor (J1: 100%) e 31.272 cartões (J1). Fontes: J.League Data Site (site
   oficial: jogos, autores com minuto, cartões, árbitro, público, tabelas oficiais), RSSSF (JSL), Wikipédia em inglês
   (campeão, vice e artilheiro), ogol e ESPN (conferência dos placares). Pacote em `data/coleta/jpn-1/pacote/`,
   relatório em `docs/coleta/jpn-1.md`, ficha em `coleta/comum-asia/documentacao/jpn-1.md`.
2. **Commits:** `71d5006` (no GitHub, 24/11).
3. **Teste de carga:** `jpn-1: 60 edições, 12190 jogos, 40 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `jpn-1`; **país novo: Japão (`JPN`, AFC)**, em `paises.csv`: baixar a bandeira (o Japão foi a Copas, deve
     já haver bandeira no painel da Copa);
   - temporadas "1985/86" a "1991/92" (calendário europeu) no meio de anos fechados;
   - nos anos de turnos (1993-1995, 1997-2004, 2015, 2016) as fases são "1º turno"/"2º turno" (liga) e "Final"
     (ida e volta; 2015-16 também "Semifinal"); o campeão é o da final, em 1º na classificação final, mesmo sem ser o 1º
     da soma dos turnos;
   - `pontos_vitoria` vazio em 1993 e 1994 (sem pontos: ordem por vitórias) e `pontos` vazio na classificação desses
     anos; 4 em 1977-1979 (pênaltis valiam 2/1: `ajuste_pontos` = pontos das vitórias nos pênaltis);
   - jogos de 1993-1998 com `penaltis_mandante`/`penaltis_visitante` (empate na prorrogação decidido nos pênaltis);
   - JSL sem data nem rodada (só 1988/89 tem); `classificacao_rodada` só nos anos de turno único com 3/1/0 (2005-2014
     e 2017-2025);
   - um jogo `awd` (2021, Urawa x Shonan, 0-3 oficial; 2-3 em campo em `gols_texto` e na observação);
   - árbitro na observação de cada jogo da J1 ("árbitro: ...");
   - escudos: calendários do ogol em `data/cache/ogol-jpn-1/` (1993-1996 e 2004-2025; o ogol não tem 1997-2003); os
     clubes só da JSL (NKK, Honda FC, Nagoya Bank, Toyoda ALW, Tanabe Pharmaceuticals, Eidai Industries, Nippon Steel
     Yawata) e o Yokohama Flügels não estão no ogol da J1.
5. **Decisões:** do Guilherme (23/11): JSL incluída; clube de empresa = clube atual da J.League (Toyo/Mazda = Sanfrecce,
   Mitsubishi = Urawa, Nissan = Yokohama F. Marinos, Yomiuri = Tokyo Verdy, Toshiba = Consadole Sapporo...), Flügels
   separado; campeão dos anos de turnos = o da final. Do agente: repescagem J1/J2 de fora (como no Alemão); rebaixado =
   ausente na edição seguinte (fora Eidai 1976 e Flügels 1998, que fecharam; nada em 1991/92); artilheiro pela lista
   oficial da Wikipédia (a soma por nome erra em 1994: "Otze" e "Ordenewitz" são o mesmo jogador), com os 24 gols do
   Will em 2001 (a lista diz 20). Nada esperando o Guilherme.
6. **Não coletado / pendências:** JSL sem data, rodada e autores (fonte: livro oficial "Nihon Soccer League Zenshi");
   1966, 1971 e 1973 com a tabela de confrontos da RSSSF 1 a 4 gols diferente da tabela final (explicado na edição);
   1977-1979 sem quem ganhou cada disputa de pênaltis; J1 sem marca de gol de pênalti e sem o nome de quem fez gol contra;
   artilheiro de 1986/87 (17 na Wikipédia, 14 na RSSSF).
7. **Onde a revisão deve olhar primeiro:** classificação final dos anos de turnos de 1993-1998 (soma das tabelas dos
   turnos, ordenada por mim; não há tabela anual oficial); identidade dos clubes da JSL (`clubes_jpn.py`); as três
   edições da JSL com divergência; o jogo `awd` de 2021.
8. **Próxima competição:** Coreia do Sul (`kor-1`), depois das decisões de escopo do Guilherme.

## Recado de fim de coleta — kor-1 — 24/11/2026

1. **Feito:** Campeonato Sul-Coreano (`kor-1`), 43 edições (K League 1983 a 2025), 7.163 jogos, 25 clubes (todos `KOR`),
   17.984 gols com autor (23 jogos sem autores) e 24.627 cartões. Fontes: portal de dados oficial da K League (boletim de
   cada jogo: autores com minuto, pênalti e gol contra, cartões, disputa de pênaltis, estádio, público, árbitro); site
   oficial (www.kleague.com: lista de jogos 2013+, linha do tempo em coreano e inglês 2013+, classificação final oficial
   2003-2025); RSSSF (tabelas 1983-2009 e páginas de cada ano: conferência); Wikipédia em inglês (campeão, vice,
   artilheiro) e em coreano (desempate das divergências); ogol (2008-2025: conferência e escudos). Pacote em
   `data/coleta/kor-1/pacote/`, relatório em `docs/coleta/kor-1.md`, ficha em `coleta/comum-asia/documentacao/kor-1.md`.
2. **Commits:** `e04507f` e `7abc4ec` (no GitHub, 24/11).
3. **Teste de carga:** `kor-1: 43 edições, 7163 jogos, 25 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `kor-1`; **país novo: Coreia do Sul (`KOR`, AFC)**, em `paises.csv`: a Coreia foi a Copas, deve já haver
     bandeira no painel da Copa;
   - fases: "Liga" (com a divisão em grupo do título e grupo de baixo de 2012 em diante dentro dela, como no Escocês: a
     observação do jogo diz o grupo); "1º turno"/"2º turno" em 1984, 1986, 1995, 1996 e 2004-2006; "Final" (1984, 1986,
     1995 com 3 jogos, 1996) e playoff ("Primeira fase", "Segunda fase", "Semifinal", "Final") em 1998-2000 e 2004-2011;
   - pontos diferentes: 1984 (3 pela vitória, 2 pelo empate com gols, 1 pelo 0-0: `pontos_vitoria` 3 e os pontos oficiais
     na classificação); 1993 (`pontos_vitoria` 4; empate decidido nos pênaltis, 2 para quem ganha e 1 para quem perde);
     1998-1999 (3 no tempo normal, 2 na prorrogação com gol de ouro, 1 nos pênaltis); 2000 (3 no tempo normal ou na
     prorrogação, 1 nos pênaltis). Nesses anos não há empate: os jogos têm `penaltis_mandante`/`penaltis_visitante`. A
     `classificacao_final` traz os pontos oficiais;
   - de 2003 em diante a classificação final é a oficial da K League (de 2003 a 2011 os jogos, vitórias e gols contam o
     playoff; os pontos, só a liga); `ajuste_pontos` -9 do Jeonbuk em 2016 (suborno de árbitros);
   - 16 jogos `wo`: 1987 (2, sem placar: a tabela oficial conta a vitória sem gols; o vencedor na observação) e 2012 (14 do
     Sangju Sangmu, 0-2 dado; a tabela conta os gols); 2 jogos `awd` (1996 Pohang 3-0 Suwon; 2021 Gwangju 0-3 Jeju; o
     placar de campo no `gols_texto` e na observação);
   - 1998, Chunan Ilhwa (Seongnam FC) x Jeonnam: 1-1, pênaltis 5-5 e vitória do Seongnam no sorteio (sem refletores): a
     observação diz o vencedor; se o painel recalcula pelos pênaltis, esse jogo precisa usar a observação;
   - classificacao_rodada só de 2013 em diante; 958 jogos antes de 2013 sem rodada;
   - árbitro na observação de cada jogo ("árbitro: ..."); estádio traduzido do hangul por regra; cidade em branco;
   - escudos: calendários do ogol em `data/cache/ogol-kor-1/` (2008-2025); clubes antigos fora do ogol: Hallelujah FC,
     Kookmin Bank, Hanil Bank, Sangmu (1985, sem cidade), Chonbuk Buffalo, Gwangju Sangmu.
5. **Decisões:** do agente, a pedido do Guilherme ("faça uma pesquisa mais a fundo para julgar o que é necessário"):
   K League desde 1983, sem a liga semiprofissional (outra competição, a K League conta desde 1983); clube por código do
   portal oficial (Yukong/Bucheon SK = Jeju United, Daewoo = Busan IPark, Lucky-Goldstar/LG = FC Seoul, Ilhwa = Seongnam
   FC; os quatro times do Exército separados, como a K League); campeão oficial; copa da liga e repescagem contra a K
   League 2 de fora; 2026 quando acabar. Nas divergências entre o portal e a RSSSF valeu o que a Wikipédia em coreano e
   as tabelas confirmam (prova em `coleta/kor-1/explicacoes.py`). Nada esperando o Guilherme.
6. **Não coletado / pendências:** 23 jogos sem autores (os que o boletim tem estão no `gols_texto`; fonte: Wikipédia em
   coreano, resultados de cada ano); 197 estrangeiros de antes de 2013 com o nome romanizado do hangul (lista no
   relatório); 1997, linha do Jeju na RSSSF sem explicação; artilheiro: soma 1 gol abaixo da lista oficial em 7 anos.
7. **Onde a revisão deve olhar primeiro:** os casos de `explicacoes.py` (W.O., awd, sorteio, gol que faltava em 1990);
   os jogos em que o total do boletim e a soma dos lances não batem (listados em cada edição do relatório); a ordem da
   classificação de 1983-2002 (calculada: campeão e vice da decisão em cima, depois a tabela); os nomes dos estrangeiros
   (`nomes_kor.py`).
8. **Próxima competição:** Arábia Saudita (`ksa-1`), depois das decisões de escopo do Guilherme.

## Recado de fim de coleta — ksa-1 — 25/11/2026

1. **Feito:** Campeonato Saudita (`ksa-1`), 69 edições (1957/58 a 2025/26, como o relatório oficial da federação de
   2025), 5.965 jogos, 43 clubes (todos `KSA`), 7.296 gols com autor e 4.801 cartões. Fontes: RSSSF (tabelas de
   1974/75 em diante, jogos em 1974/75, 1976/77, 1980/81, 1982/83, 1983/84, 1986/87 e 1997/98-2024/25, playoffs,
   autores até 2005/06), ogol (fase de liga 1999/00-2025/26), ESPN (2022/23-2025/26: autores, cartões, estádio, público,
   hora), Wikipédia (lista oficial de campeões e vices). Pacote em `data/coleta/ksa-1/pacote/`, relatório em
   `docs/coleta/ksa-1.md`, ficha em `coleta/comum-asia/documentacao/ksa-1.md`.
2. **Commits:** `204e7d6d` e `b7d96c27` (no GitHub, 25/11).
3. **Teste de carga:** `ksa-1: 69 edições, 5965 jogos, 43 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `ksa-1`; **país novo: Arábia Saudita (`KSA`, AFC)**: a Arábia Saudita foi a Copas, deve já haver bandeira;
   - temporadas no formato "1957/58"; 12 edições sem jogos: 1966/67, 1967/68 e 1969/70 (sem campeão), 1968/69 (sem a
     final) e os anos só com a tabela da RSSSF (1977/78-1979/80, 1984/85, 1985/86, 1987/88-1989/90); 1975/76 tem 16 jogos
     e não tem campeão (abandonada); 1957/58-1973/74 com só a final (fase "Final") e a classificação com 2 linhas
     (campeão e vice, sem números);
   - classificação com números vazios onde a RSSSF só dá jogos e pontos (1977/78-1981/82) ou só a ordem (1985/86);
   - fases: "Liga" (tipo `grupos` com 2 grupos em 1974/75 e 1981/82) e o playoff ("Semifinal", "Final",
     "Disputa do 3º lugar", "Primeira fase", "Segunda fase") em 1974/75, 1981/82 e 1990/91-2006/07; o campeão é o oficial,
     em 1º na classificação mesmo quando não é o 1º da fase de liga;
   - `pontos_vitoria` 2 até 1992/93 e 3 depois; 7 `ajuste_pontos` (punições/bônus da tabela da RSSSF);
   - 5 jogos `awd` com o placar dado e o de campo na observação;
   - escudos: calendários do ogol em `data/cache/ogol-ksa-1/` (1999/00-2025/26); clubes antigos fora do ogol (Al-Yamamah,
     Al-Rabe'e, Al-Kifah, Okaz, Al-Jabalain, Al-Kawkab, Al-Rawdhah, Al-Arabi de Unaizah, Sadous...).
5. **Decisões:** do Guilherme (24/11): desde 1957, como a federação conta (Al-Hilal 21 títulos). Do agente: até 2025/26;
   temporadas não concluídas/canceladas como edição sem campeão; 1990/91-2006/07 campeão do playoff (o oficial); jogos da
   fase de liga da RSSSF até 2005/06 quando completa, do ogol depois; nomes árabes com hífen e cidade nos homônimos;
   2 correções do ogol com prova (Wikipédia). Nada esperando o Guilherme.
6. **Não coletado / pendências:** jogos de 1957-1974 (só a final) e da fase de liga em 1977/78-1996/97 (só a tabela);
   finais de 1994/95 e 1995/96; autores e cartões de 2006/07 a 2021/22; 36 jogos sem data. Fontes que resolveriam: jornais
   da época, súmulas da Saudi Pro League, FBref/Transfermarkt.
7. **Onde a revisão deve olhar primeiro:** as edições de 1957/58-1973/74 (final da Copa do Rei ligada pelo par de clubes,
   às vezes com o rótulo da temporada anterior); a classificação dos anos de playoff (campeão e vice em cima, depois a
   tabela); os placares RSSSF x ogol listados em cada edição; `clubes_ksa.py` (homônimos e grafias).
8. **Próxima competição:** Irã (`irn-1`), depois das decisões de escopo do Guilherme.

## Recado ao agente 1 (banco e painel) — 25/11/2026 — agente Ásia em pausa

O Guilherme pausou a coleta Ásia; ele retoma outra hora. Tudo está no GitHub, e o estado está em
`coleta/comum-asia/COMECE-AQUI.md` (seção 3) e em `coleta/comum-asia/documentacao/`.

**Para carregar:**
- `jpn-1` (Japonês): já está no banco.
- `kor-1` (Sul-Coreano): 43 edições, 7.163 jogos, 25 clubes, país novo `KOR` (commit `e04507f`). Pedidos no recado de
  fim de coleta do `kor-1`, acima: classificação oficial de 2003 em diante, 16 W.O., 2 awd e o sorteio de 1998.
- `ksa-1` (Saudita): 69 edições desde 1957/58, como a federação conta (decisão do Guilherme), 5.965 jogos, 43 clubes,
  país novo `KSA` (commits `204e7d6d` e `b7d96c27`). Pedidos no recado de fim de coleta do `ksa-1`, acima: 12 edições
  sem jogos; 1957/58-1973/74 com só a final; números vazios na classificação dos anos de tabela incompleta; playoff do
  título em 1990/91-2006/07, com o campeão oficial em 1º.

**Nomes:** os clubes sauditas seguem a regra combinada: Al-Hilal, Al-Ittihad, Al-Nassr e Al-Shabab com o nome puro; os
homônimos com a cidade (Al-Ahli de Jeddah, Al-Wehda de Meca...). Nenhum colide com o banco (conferido em 24/11).

**Ao retomar:** a próxima liga é o Irã (`irn-1`), com as decisões de escopo antes. Os achados da revisão para a Ásia entram
pela `docs/revisao/achados.csv` (`quem_corrige` = `coleta-asia`).

## Recado de fim de coleta — uae-1 — 02/12/2026

1. **Feito:** Campeonato dos Emirados Árabes Unidos (`uae-1`), 53 edições (1973/74 a 2025/26), 4.581 jogos, 23 clubes
   (todos `UAE`), 3.158 gols com autor, sem cartões. Fontes: RSSSF (tabelas antigas, tabela de confrontos de 1993/94,
   jogos de 1997/98 a 2024/25, autores até 2005/06), ogol (jogos de 2006/07 a 2025/26), Wikipédia (campeões e vices,
   identidade dos clubes). Pacote em `data/coleta/uae-1/pacote/`, relatório em `docs/coleta/uae-1.md`, ficha em
   `coleta/comum-asia/documentacao/uae-1.md`.
2. **Commit:** o deste recado (`Coleta Ásia: Campeonato dos Emirados Árabes Unidos (uae-1), 1973/74-2025/26`).
3. **Teste de carga:** `uae-1: 53 edições, 4581 jogos, 23 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `uae-1`; **país novo: Emirados Árabes Unidos (`UAE`, AFC)**: foi à Copa de 1990, deve haver bandeira;
   - 21 edições sem jogos (só campeão e vice, ou a tabela final); 1990/91 e 2019/20 sem campeão (2019/20 com os 133
     jogos até a parada);
   - fases especiais: 1997/98 "Primeira fase" e "Segunda fase" (bônus no `ajuste_pontos`); 2003/04 "Primeira fase"
     (2 grupos), "Grupo final" e "Disputa do 5º/7º/9º/11º lugar"; "Desempate do título" (fora da tabela) em 1989/90,
     1993/94 e 2005/06;
   - 8 `ajuste_pontos` (bônus de 1997/98 e 1999/00, uma punição em 2000/01); 5 jogos `awd`;
   - escudos: calendários do ogol em `data/cache/ogol-uae-1/` (2006/07-2025/26).
5. **Decisões:** do Guilherme (25/11): 1973/74 a 2025/26; Shabab Al-Ahli = continuação do Al-Ahli de Dubai (9 títulos);
   Al-Shabab de Dubai e Dubai CSC separados; Al-Oroba = Sharjah. Do agente: Emirates Club = Oman Club (mesma linhagem em
   Ras Al Khaimah); Khor Fakkan = Al-Khaleej; a "Super League" de 1995/96 fora (torneio à parte); onde ogol e RSSSF
   discordam, o placar que fecha a tabela da RSSSF. Nada esperando o Guilherme.
6. **Não coletado / pendências:** jogos das 21 temporadas antigas; 2004/05 com 160 de 182 jogos; autores só de 1997/98 a
   2005/06; sem cartões, estádio e público. Fontes que resolveriam: site da UAE Pro League, FBref, arquivo da federação.
7. **Onde a revisão deve olhar primeiro:** 1997/98 e 2003/04 (classificação montada pelas fases); as 3 edições com
   desempate do título; `clubes_uae.py` (fusão de 2017, Emirates/Oman Club, os dois Dibba).
8. **Próxima competição:** Irã (`irn-1`), depois das decisões de escopo do Guilherme.

## Recado de fim de coleta — irn-1 — 02/12/2026

1. **Feito:** Campeonato Iraniano (`irn-1`), 44 edições (1970/71 a 2025/26), 6.754 jogos, 108 clubes (todos `IRN`),
   2.278 gols com autor, sem cartões, 136 jogos com público. Fontes: RSSSF (tabelas de todos os anos; mata-mata dos anos
   de grupos; jogos da liga de 1998/99 a 2024/25, menos 2010/11 e 2011/12; autores de 1999/00 a 2005/06), ogol (jogos de
   2005/06 a 2025/26), Wikipédia (campeões e vices, 1970/71, 1989/90, identidade dos clubes). Pacote em
   `data/coleta/irn-1/pacote/`, relatório em `docs/coleta/irn-1.md`, ficha em `coleta/comum-asia/documentacao/irn-1.md`.
2. **Commit:** o deste recado (`Coleta Ásia: Campeonato Iraniano (irn-1), 1970/71-2025/26`).
3. **Teste de carga:** `irn-1: 44 edições, 6754 jogos, 108 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `irn-1`; **país novo: Irã (`IRN`, AFC)**: foi a várias Copas, deve haver bandeira;
   - 11 edições sem jogos (1973/74 a 1978/79, 1991/92, 1993/94, 1995/96 a 1997/98: só a tabela; 1978/79 sem gols);
     1978/79 e 2025/26 sem campeão (2025/26 com os 178 jogos até a parada);
   - fases novas nos anos de grupos e mata-mata: 1970/71 e 1971/72 "Fase regional" (grupos por região, só tabelas),
     "Fase regional - Semifinais / - Disputa do 3º lugar / - Final" (grupo = a região), "Fase final" (1970/71: 2 grupos;
     1971/72: pontos corridos, só a tabela), "Semifinais", "Disputa do 3º lugar", "Final"; 1989/90, 1992/93 e 1994/95
     "Primeira fase" (2 grupos, só tabelas), "Semifinais" e "Final". Nesses anos a classificação começa pelo campeão e
     pelo vice, com os números da fase de grupos;
   - 16 jogos `awd` e 1 `wo` (sem placar: Taj Abadan x Persepolis, 3º lugar de 1970/71); 15 `ajuste_pontos` (os de
     1973/74, 1975/76 e 1992/93 parecem erro da tabela da RSSSF, não punição);
   - 35 jogos sem data (o mata-mata dos anos antigos) e 47 sem rodada;
   - escudos: calendários do ogol em `data/cache/ogol-irn-1/` (2005/06-2025/26).
5. **Decisões:** do Guilherme (02/12): 1970/71 a 2025/26; Taj = Esteghlal; Persepolis = Piroozi; Pas Tehran ≠ Pas
   Hamedan; Saba Battery ≠ Saba Qom; Esteghlal Ahvaz ≠ Esteghlal Khuzestan; Saipa continua. Do agente (motivos no
   `clubes_irn.py`): Paykan (1967) ≠ Paykan (2000); Esteghlal Rasht (= Taj Rasht) ≠ Damash Gilan (= Pegah); Foolad ≠
   Jonoob Ahvaz; Shahr Khodro = Padideh ≠ Mes Sarcheshmeh; o ogol chama o Naft Masjed Soleyman de "Naft Tehran" em
   2019/20 e 2020/21 (corrigido com prova); onde ogol e RSSSF discordam, o placar que fecha a tabela da RSSSF.
   **Esperando o Guilherme:** o Paykan que jogou em Qazvin (2008-2012) e joga em Qods (2013 em diante) ficou um clube só
   com o de Tehran (mesmo nome e dono, voltou a Tehran); a regra do plano pediria clubes separados.
6. **Não coletado / pendências:** jogos da fase de liga de 1973/74 a 1997/98 (só a tabela); semifinal Pas Tehran x
   Tractor de 1992/93 sem placares; autores de 2006/07 em diante; sem cartões e estádio; 2010/11 e 2011/12 com 1 gol de
   diferença em 4 e 2 clubes (sem os jogos da RSSSF); 2025/26: Esteghlal x Malavan (1-1 no ogol) parece dado por 3-0, sem
   fonte. Fontes que resolveriam: site da liga (iranleague.ir), Varzesh3, FBref, arquivo da federação.
7. **Onde a revisão deve olhar primeiro:** 1970/71 e 1971/72 (fases regionais montadas pela etapa da página); a
   classificação dos anos de mata-mata; `clubes_irn.py` (Paykan, Rasht, Ahvaz, Saba, Pas Hamedan, Aluminium por ano); os
   placares RSSSF x ogol de 2005/06, 2008/09 e 2018/19; o artilheiro de 2004/05 ("Enayati", só o sobrenome na RSSSF).
8. **Próxima competição:** Catar (`qat-1`), depois das decisões de escopo do Guilherme.

## Correções da revisão de 03/12 — blocos "Antes da próxima coleta" e "Errado no ar" — 09/12/2026

Plano: `docs/revisao/plano-coleta-asia.md`. Corrigidos (correção completa de cada id em `docs/revisao/achados.csv`):

- **KSA1-001, IRN1-001** (`_data()` lendo autor como data): função comum `coleta/comum-asia/datas_rsssf.py`, que aceita
  só o nome do mês inteiro ou abreviado sem letra colada e valida o dia com `datetime`; usada nos leitores da RSSSF de
  `ksa-1`, `uae-1`, `irn-1` e `kor-1`. Saíram as datas impossíveis (1981-03-74, 2003-03-65, 2003-03-80, 2005-01-32,
  2006-03-52) e voltaram os autores das linhas lidas como data (Arábia 7.296 -> 7.344 gols com autor; Irã 2.278 -> 2.287).
- **KSA1-002** (data herdada): o leitor zera a data ao abrir rodada ou mata-mata sem data (`ksa-1`, `uae-1`, `irn-1`);
  3º lugar de 1996/97 em 04/06/1997 (Wikipédia ar, `DATA_RSSSF` no `explicacoes.py`). As rodadas 19, 21 e 22 de 1997/98
  ficam sem data.
- **Ano pela janela da temporada** (aviso, sem id): o ano da data sem ano sai da ordem da página
  (`datas_rsssf.ano_na_temporada`), não mais de uma janela fixa agosto-julho; errava o Irã de 2012/13 a 2019/20 (temporadas
  que começam em julho e 2019/20, que acabou em agosto). O `rsssf_asia.py` (com o `ano < ano_fim + 1`) não é usado por
  nenhuma liga da Ásia.
- **UAE1-001, UAE1-002, UAE1-003** (errado no ar): leitor da `uae-1` com os padrões "J V E D Pts" sem gols (1985/86, 10
  clubes), "NN points" (1982/83: Al-Wasl 1º, Sharjah 2º, tabela parcial, `num_clubes` vazio) e a linha sem posição
  (empate; 1989/90 com 14 clubes e o Al-Shabab de Dubai, campeão, em 1º). O desempate do título continua fora da tabela.
- **KSA1-005, IRN1-002, UAE1-006** (datas do ogol): páginas do transfermarkt (gesamtspielplan, do cache da revisão) em
  `data/cache/tm-<slug>/`, extraídas para `data/coleta/<slug>/transfermarkt/<ano>.json` por
  `coleta/comum-asia/transfermarkt.py`. Nos jogos do ogol vale a data do transfermarkt quando o par aparece uma vez e a
  data fica a até 3 dias (Irã: 446 datas, inclusive as de 2006/07, com o ano errado no ogol; Emirados: 39, as 28 de 2023/24 do UAE1-006).
  Sem o transfermarkt, no Irã valeria a da RSSSF quando difere de 1 dia (nenhum caso hoje). Arábia: as 4 datas do KSA1-005 e data vazia nos
  jogos duplicados sem 2ª fonte (2001/02 Al-Nassr, 2004/05 Al-Ansar e Ohod).

Reimportados e comparados com os pacotes de antes (mesmos jogos, placares e clubes; só datas, autores e, na `uae-1`, as 3
tabelas): `ksa-1`, `uae-1`, `irn-1` e `kor-1`. Teste de carga OK nas quatro. Varreduras (`revisao/tela/varredura.py` e
`datas_repetidas.py` nos bancos de teste): clube com 2 jogos no mesmo dia caiu de 32 para 2 na Arábia e de 9 para 7 no
Irã; os que sobram já existiam e ficam para os blocos de cada liga (Arábia 1997/98, Irã 2004/05 e 2018/19).

**Ao agente 1:** recarregar `ksa-1`, `uae-1`, `irn-1` e `kor-1`. O aviso "1989/90 é esperado" do `avisos-do-painel.md`
pode sair (UAE1-003).

## Correções da revisão de 03/12 — bloco Emirados (`uae-1`) — 09/12/2026

Plano: `docs/revisao/plano-coleta-asia.md`. Corrigidos (correção com a prova em `coleta/uae-1/explicacoes.py`, novo):

- **UAE1-004:** 2022/23 Al-Wasl x Al-Nasr de Dubai (17/02/2023) passa a `awd` 3-0, "2-0 em campo" na observação
  (comissão disciplinar, Emirates 24|7, 22/02/2023). Na classificação, Al-Wasl 53-32 e Al-Nasr 27-43 (a tabela da
  Wikipédia en); o `tabelas_publicadas.csv` continua com o 52-32 e o 27-42 da RSSSF. Pontos e posições não mudam.
- **UAE1-005:** 2010/11 Ittihad Kalba 1-2 Al-Nasr de Dubai (transfermarkt; o ogol dá 1-3). A tabela da RSSSF fecha e a
  divergência de 2010/11 saiu do relatório.
- **Sem id (erro meu do bloco anterior, 7dd2abb3):** o formato de 8 edições (2012/13, 2013/14, 2016/17 e 2019/20 a
  2024/25) saía "pontos corridos, 1 clubes" (ou 2, 4, 28: o número de datas trocadas). Corrigido: "14 clubes".
  `num_clubes` estava certo.

- **Sem id (achado da varredura):** os grupos de 2003/04 gravados "Grupo 1"/"Grupo 2" viravam "Grupo Grupo 1" no
  painel; agora "1" e "2", como nas outras ligas.

Teste de carga OK (`uae-1: 53 edições, 4581 jogos, 23 clubes novos`). Varreduras (`revisao/tela/varredura.py` e
`datas_repetidas.py` no banco de teste): sobram só as 21 edições sem jogos com a classificação (esperado: só há a tabela);
o "Grupo Grupo" saiu; nenhum clube com 2 jogos no mesmo dia.

**Ao agente 1:** recarregar `uae-1` (mudaram o formato de 8 edições, os 2 jogos e os grupos de 2003/04).

## Correções da revisão de 03/12 — bloco Arábia Saudita (`ksa-1`) — 09/12/2026

Plano: `docs/revisao/plano-coleta-asia.md`. Corrigidos (prova de cada um em `coleta/ksa-1/explicacoes.py`):

- **KSA1-006:** finais que faltavam (Wikipédia ar, página da temporada): 1994/95 3º lugar Al-Ettifaq 0-4 Al-Riyadh
  (07/06/1995) e final Al-Hilal 1-3 Al-Nassr (09/06/1995, Jeddah); 1995/96 final Al-Hilal 2-1 Al-Ahli de Jeddah
  (14/06/1996, Jeddah, 25.000, gols de Sami Al-Jaber 37' e 85' e Khaled Qahwaji 35'). Datas das semifinais de 1994/95 e
  1995/96 e do 3º lugar de 1995/96; prorrogação na semifinal Al-Hilal 1-0 Al-Riyadh (1994/95) e no 3º lugar de 1995/96.
  Saiu a pendência "finais do playoff que a RSSSF não tem". +3 jogos (fonte `Wikipédia`, `fonte_id` `wikipedia-ar:...`).
- **KSA1-003:** 7 jogos do ogol: 2009/10 Al-Raed 0-2 Al-Ittihad, Al-Ittihad 2-1 Al-Ahli, Al-Hilal 2-1 Al-Qadsiah; 2011/12
  Al-Ansar 2-1 Al-Taawoun; 2018/19 Al-Ettifaq 3-2 Al-Batin, Al-Fateh 0-2 Al-Taawoun e Al-Taawoun 4-1 Al-Ettifaq (mandos
  trocados no ogol). Transfermarkt e RSSSF ou Wikipédia en concordam nos 7.
- **KSA1-004:** 2002/03 Al-Nassr 6-2 Al-Raed (a RSSSF dá 6-1 com 2 autores do Al-Raed); os 8 gols com autor entraram. A
  tabela da RSSSF conta o 6-1: a classificação fica com os números dela, e a diferença de 1 gol (Al-Nassr 49-27, Al-Raed
  25-55) está explicada no relatório.
- **KSA1-007:** sem terceira fonte; os 3 jogos de 1996/97 (semifinal Al-Hilal 3-2 Al-Nassr, 3º lugar Al-Nassr 4-0
  Al-Shabab, final Al-Ittihad 2-0 Al-Hilal) ficam como na RSSSF, com a divergência da Wikipédia ar na observação. O id
  continua aberto até achar a terceira fonte (Arab News ou jornal Al-Riyadh de junho de 1997, Kooora).

Comparado com o pacote de antes: 5.965 -> 5.968 jogos; gols com autor 7.344 -> 7.355; classificação e tabelas iguais.
Teste de carga OK (`ksa-1: 69 edições, 5968 jogos, 43 clubes novos`). Varreduras iguais às de antes: 17 edições sem
jogos com a classificação (esperado), Al-Nassr e Al-Najma com 2 jogos em 27/10/1997 (1997/98, já existia; a página da
RSSSF dá os dois na mesma data, sem 2ª fonte) e Al-Hilal 5º como semifinalista em 1981/82 (dois grupos de 10: foi 2º do grupo B e 5º na soma; já existia).

**Ao agente 1:** recarregar `ksa-1`.

## Correções da revisão de 03/12 — bloco Irã (`irn-1`) — 09/12/2026

Plano: `docs/revisao/plano-coleta-asia.md`. Prova de cada um em `coleta/irn-1/explicacoes.py` (`AWD`, `JOGO_CORRIGE` novo).

- **IRN1-006:** 1970/71 e 1971/72: abaixo dos 8 da fase final, os clubes da fase regional pela fase alcançada
  (classificado que não jogou a fase final, vice, 3º e 4º da região, eliminados nos grupos), com os números da fase de
  grupos regional e a fase na observação. 1970/71: 24 clubes (o Paykan (1967) em 9º: a RSSSF diz que o Persepolis
  entrou no lugar dele, sem saber por quê); 1971/72: 27.
- **IRN1-003:** 2025/26 Esteghlal 3-0 Malavan e Chadormalou 0-3 Gol Gohar, os dois `awd`, com o placar de campo
  (transfermarkt "uncontested" e Wikipédia en). O Esteghlal e o Malavan fecham com a tabela da RSSSF na parada; o
  Chadormalou e o Gol Gohar diferem porque a RSSSF ainda conta o 5-1 de campo (explicado no relatório).
- **IRN1-004:** 2006/07 Fajr Sepasi 0-3 Pas Tehran `awd` (abandonado com 0-2 no 2º tempo).
- **IRN1-005:** 2018/19 Sanat Naft 2-1 Tractor em 20/10/2018 (o ogol dava Tractor 1-2 em 27/10); 2010/11 Shahrdari
  Tabriz 2-4 Paykan e o mando de 3 pares nos dois turnos (Zob Ahan x Malavan, Sanat Naft x Naft Tehran, Malavan x
  Foolad), confirmados no transfermarkt e na 3ª fonte (tabela de resultados da Wikipédia en). **Achado novo:** Steel Azin
  3-1 Saba Qom (04/03/2011), também com o mando trocado no ogol. O 4º par (Rah Ahan x Shahrdari Tabriz) fica como no
  ogol, com a divergência na observação: as 3 fontes discordam. Em 2010/11 sobram Zob Ahan e Naft Tehran com 1 gol de
  diferença da tabela da RSSSF (os jogos dos dois batem nas 3 fontes).
- **IRN1-008:** Paykan um clube só (D-29 b), com "jogava em Tehran/Qazvin/Qods" na observação da classificação de cada
  temporada (o `clubes.csv` não tem coluna de observação); cidade atual Qods.
- **IRN1-007 (em parte):** "IrSotter" -> "Irsotter Noshahr". **Pendentes:** "Sha. Sari" (sem fonte para o nome
  completo; a Wikipédia en só repete a abreviação) e "Pas Hamedan (anos 1970)" (sem o ano de fundação). Ficam na lista
  de pendências da ficha.

Comparado com o pacote de antes: mesmos 6.754 jogos (9 com placar, mando ou data corrigidos; 3 `awd` novos, 2 com placar novo; 26 do Irsotter, só o
nome) e gols; classificação 687 -> 722 linhas (os clubes regionais). Teste de carga OK (`irn-1: 44 edições, 6754 jogos, 108 clubes novos`).
Varreduras: saiu o "jogou e não está na classificação" de 1970/71 e 1971/72; os clubes que só jogaram os grupos
regionais aparecem em "na classificação sem jogar" (o pacote tem só a tabela desses grupos, como nas temporadas sem
jogos); os 7 "clube com 2 jogos no mesmo dia" já existiam.

**Ao agente 1:** recarregar `irn-1` (clube renomeado: "IrSotter" -> "Irsotter Noshahr"; cidade do Paykan: Qods).

## Correções da revisão de 03/12 — bloco Japão (`jpn-1`) — 10/12/2026

Plano: `docs/revisao/plano-coleta-asia.md`.

- **JPN1-001:** a classificação de 1980 e 1981 usa os gols do livro oficial da JSL (日本サッカーリーグ全史, pela
  Wikipédia ja): 1980 Shonan Bellmare 33-19 e JEF United Chiba 26-21; 1981 Kashiwa Reysol 22-27 e Sanfrecce Hiroshima
  15-27 (`TABELA_JSL` e `EXPLICACOES` no `coleta/jpn-1/explicacoes.py`). Os jogos ficam como a RSSSF escreve (sem fonte
  para o placar errado); o `tabelas_publicadas.csv` continua com a tabela da RSSSF.
- **JPN1-003 (D-53 B):** edição nova "2026", o torneio especial do 1º semestre (Meiji Yasuda J1 100 Year Vision League),
  com `oficial` = "não" e o aviso na observação. Coluna nova `oficial` no `edicoes.csv` do `jpn-1` (vazia nas outras
  edições). 200 jogos do J.League Data Site (180 da fase regional, grupos EAST e WEST, e 20 do playoff) com autores,
  cartões, árbitro e público; grupos conferidos com as tabelas oficiais (sem diferença). Fases novas: "Fase regional"
  (grupos "EAST" e "WEST"), "Final", "Disputa do 3º lugar" ... "Disputa do 19º lugar" (ida e volta). Classificação de 1
  a 20 pelo playoff (Vissel Kobe 1º, Kashima 2º, como a Wikipédia ja), com os números da fase regional; os jogos
  decididos nos pênaltis contam como empate e a vitória nos pênaltis vai no `ajuste_pontos` (pontos 3, 2, 1 e 0, como
  1977-1979). Artilheiros: Leo Ceara, Tanimura Kaina e Yamagishi Yuya, 10 gols. Clube novo: Mito Hollyhock.
- **Sem id:** saiu da ficha a pendência do artilheiro de 1986/87 (JPN1-002 é "não é erro").

Teste de carga OK (`jpn-1: 61 edições, 12390 jogos, 41 clubes novos`). Varreduras sem nenhum aviso.

**Ao agente 1:** recarregar `jpn-1`. Edição "2026" não oficial: o painel não deve contar o título do Vissel Kobe (coluna
`oficial`); a J1 de 2026/27 entra depois como "2026/27". Escudo novo: Mito Hollyhock.

## Correções da revisão de 03/12 — bloco Coreia do Sul (`kor-1`) — 10/12/2026

Plano: `docs/revisao/plano-coleta-asia.md`.

- **KOR1-001:** artilheiros com o nome de jogo da lista oficial (`NOME_DE_JOGO` no `coleta/kor-1/nomes_kor.py`): 2007
  Caboré, 2008 Dudu, 2018 Marcão, 2020 Júnior Negrão, 2025 Pablo Sabbag; também nos gols desses jogadores. **Achado
  novo, mesmo caso:** 2024 Stefan Mugoša (era "Mugosa"). Dois jogadores com o mesmo hangul "야고" ficam separados pelo
  código do jogador (`NOME_POR_CODIGO`): Yago Cariello e Yago César.
- **KOR1-002 (D-30 A):** edição 2026 (acabou em 06/12): 228 jogos do portal oficial, com autores, cartões e público;
  FC Seoul campeão, Daejeon Hana Citizen vice (tabela oficial e Wikipédia), artilheiro Yago Cariello (Ulsan), 17 gols.
  Conferida com a tabela oficial (sem diferença), o site oficial e o ogol (228 placares iguais). A RSSSF ainda não tem
  a página de 2026: o leitor aceita a página ausente e essa conferência fica para quando ela sair. Clube novo: Bucheon
  FC 1995 (K26; outro clube, não o Bucheon SK que virou Jeju United). Um jogo com um autor a menos no boletim (Gwangju
  FC 2-5 FC Seoul, 30/08; placar do site oficial e do ogol).

Comparado com o pacote de antes: 7.163 -> 7.391 jogos (os 228 de 2026); gols com autor 17.984 -> 18.559. Teste de carga
OK (`kor-1: 44 edições, 7391 jogos, 26 clubes novos`). Varreduras: só um aviso, que já existia (Pohang Steelers com 2
jogos em 22/04/1987, como o portal registra; não é deste plano).

**Ao agente 1:** recarregar `kor-1` (edição 2026, clube novo Bucheon FC 1995, nomes de 6 artilheiros).

**Fim do plano da revisão de 03/12 para a Ásia.** Ficam abertos: KSA1-007 (sem terceira fonte) e parte do IRN1-007
("Sha. Sari" e "Pas Hamedan (anos 1970)", sem fonte para o nome completo). A seguir: coleta do Catar (`qat-1`).

## Reconferência de 10/12 — regressão das datas (RC5-051 a 054) — 11/12/2026

Relatório da revisão: `docs/revisao/reconferencia-2026-12-10.md`.

- **RC5-051, RC5-052, RC5-053 (regressão minha do bloco de 09/12):** `ano_na_temporada()` (`coleta/comum-asia/datas_rsssf.py`)
  não guarda mais a última data lida. O ano agora vem só da janela da temporada: setembro a dezembro no ano de início,
  janeiro a junho no ano de fim, julho e agosto no ano de início até a página passar por uma data de janeiro a junho
  (as temporadas do Irã que começam em julho e 2019/20, que acabou em agosto, continuam certas). Os leitores de `ksa-1`,
  `uae-1` e `irn-1` trocaram `_ULTIMA` por `_VIROU`.
  Comparação dos jogos por ano de cada temporada com o pacote de 03/12 (`fd10782e`): voltaram a ser iguais as 7
  temporadas da regressão (Arábia 1974/75, 1999/00, 2000/01, 2005/06; Emirados 2005/06; Irã 1998/99, 2000/01; ex.: Irã
  1998/99 de novo 103 jogos em 1998 e 137 em 1999). Na Arábia 2002/03 saíram de 2003 os 2 jogos que a regressão tinha
  posto em outubro e novembro de 2003. As outras diferenças para 03/12 são as correções de propósito (datas impossíveis,
  datas vazias, datas do transfermarkt e da Wikipédia ar, finais novas). Nos Emirados sumiram os 6 casos de 2 jogos no
  mesmo dia em 2006.
- **RC5-054:** `coleta/jpn-1/ler_jsl.py` usa a função comum `mes_dia` (o padrão velho saiu); 1988/89 com as mesmas 132
  datas, pacote do `jpn-1` sem mudança.

Teste de carga OK: `ksa-1` (69 edições, 5.968 jogos), `uae-1` (53, 4.581), `irn-1` (44, 6.754). Varreduras: Arábia igual
(2 jogos no mesmo dia em 1997/98, 1981/82), Emirados só as 21 edições sem jogos, Irã os mesmos 7 casos de 2 jogos no
mesmo dia (2004/05 e 2018/19; os de 2018/19 são o IRN1-002, a seguir).

**Ao agente 1:** recarregar `ksa-1`, `uae-1` e `irn-1`.

## Reconferência de 10/12 — KSA1-007, IRN1-002 e IRN1-007 — 15/12/2026

- **KSA1-007 (3ª fonte da revisão: Wikipédia en "1996–97 Saudi Premier League", com a ar):** a RSSSF inverteu o mando
  dos dois jogos da semifinal Al-Hilal x Al-Nassr (põe os gols de Mansour Al-Muwain, do Al-Hilal, no lado do Al-Nassr):
  ida Al-Hilal 2-2 Al-Nassr (23/05, os autores da RSSSF no lado certo) e volta Al-Nassr 1-3 Al-Hilal (30/05; a RSSSF dava
  3-2), com os autores da Wikipédia en; 3º lugar Al-Nassr 1-0 Al-Shabab (a RSSSF dava 4-0; gol de Khaled Al-Dhaidh); a
  final Al-Ittihad 2-0 Al-Hilal fica (en e RSSSF concordam no mando), com os autores. Estádios dos 4 jogos. O campeão não
  muda. `RSSSF_CORRIGE` aceita agora `trocar_mando`, `gols`, `estadio` e `cidade`.
- **IRN1-002:** a data do transfermarkt também entra quando difere mais de 3 dias da do ogol, se o placar for o mesmo
  (`transfermarkt.jogos()`), menos quando a RSSSF tem a data do jogo e ela é a do ogol, e nunca fora da janela da
  temporada (o transfermarkt também erra o ano: Emirados 2013/14 e 2020/21). Irã: 131 datas novas (2006/07 21, 2007/08
  32, 2008/09 37, 2017/18 1, 2018/19 40; ex.: Esteghlal 0-0 Persepolis em 27/09/2018); a RSSSF confirma 130, e a outra
  (Saipa x Sepahan 2007/08) fica a 1 dia da RSSSF. Saíram os 5 casos de 2 jogos no mesmo dia de 2018/19. Emirados: 1 data
  nova (Al-Nasr 4-0 Dibba, 03/11/2016).
- **IRN1-007:** "Sha. Sari" -> "Shahrdari Sari" (شهرداری ساری na tabela da Qods League 1989/90 da Wikipédia fa, com os
  mesmos números). O Pas Hamedan dos anos 1970 foi juntado ao atual neste commit, com a Wikipédia fa ("fundado em
  1953") como prova; a junção foi desfeita na seção "Reconferência de 15/12 — RC5-120" abaixo.

Teste de carga OK: `ksa-1` (69 edições, 5.968 jogos), `uae-1` (53, 4.581), `irn-1` (44, 6.754). Varreduras: Irã com só os
2 casos de 2004/05 (já existiam), Emirados só as edições sem jogos.

**Ao agente 1:** recarregar `ksa-1`, `uae-1` e `irn-1` (clube renomeado: "Sha. Sari" -> "Shahrdari Sari"; o Pas Hamedan dos anos 1970: ver RC5-120
abaixo).

## Recado de fim de coleta — `qat-1` — 15/12/2026

1. **Feito:** Campeonato Catariano, 62 edições de 1963/64 a 2025/26 (escopo de 02/12): as 9 de 1963/64 a 1971/72 não
   oficiais (`oficial` = "não", só o campeão) e as oficiais de 1972/73 em diante; 1974/75 sem campeonato (sem edição).
   3.606 jogos, 20 clubes, 1.950 gols com autor (1996/97 em parte e 1999/00 a 2005/06), sem cartões. Fontes: RSSSF
   (`tablesq/`: campeões, tabelas e jogos), ogol "liga-catari" (jogos de 2008/09 em diante), Wikipédia en (títulos por
   clube, artigos dos clubes e 6 temporadas como terceira fonte). Relatório em `docs/coleta/qat-1.md`.
2. **Commit:** sem commit (espera o ok do Guilherme).
3. **Teste de carga:** `testar_carga.py qat-1` -> OK (62 edições, 3.606 jogos, 20 clubes novos). Varreduras da revisão
   no banco de teste: só "na classificação sem jogar" nas edições sem jogos (esperado), "pódio x final" e
   "classificação x final" em 2010/11 (falso positivo: a última fase é o desempate do rebaixamento) e 2 clubes com 2
   jogos no mesmo dia em 2010/11 (data do ogol, explicado no jogo).
4. **Ao agente 1:** carregar `qat-1` (país novo: `QAT`, Catar, AFC). Coluna `oficial` como no `jpn-1` de 2026 (9 edições
   "não", com o campeão). Fases novas por liga: "Desempate do título" (1979/80, o único jogo da edição; sem tabela, a
   classificação tem só os dois clubes) e "Desempate do rebaixamento" (2010/11). 26 edições só com o campeão (uma linha
   na classificação, sem números). Homônimos com a cidade: Al-Ahli de Doha, Al-Arabi de Doha, Al-Oruba de Doha.
5. **Decisões:** do agente: Al-Khor = Al-Taawun e Al-Markhiya = Al-Ittifaq (troca de nome na mesma cidade, pelos
   artigos dos clubes); o vice é o 2º da tabela da RSSSF (a Wikipédia não tem vice); a repescagem contra a 2ª divisão
   fica de fora; correções com prova em `coleta/qat-1/explicacoes.py`: 4 jogos do ogol (2009/10 mando; 2010/11 e
   2011/12 placares, pela Wikipédia, que fecham a tabela da RSSSF; 2016/17 mando, pela RSSSF) e 2 jogos de 2025/26
   decididos fora de campo (Al-Shamal 3-0 Qatar SC, com a nota da Wikipédia; Qatar SC 3-0 Al-Wakrah, pela tabela da
   RSSSF e da Wikipédia, que só fecham com ele). **Do Guilherme (15/12, D-29 a):** o Al-Oruba (campeão não oficial de
   1966/67 a 1970/71) fica separado do Qatar SC, como a RSSSF e o artigo do clube contam (fusão em clube novo em 1972);
   a Wikipédia en dá os 5 títulos ao Qatar SC.
6. **Não deu:** 26 edições sem a página da RSSSF (só o campeão) e 9 só com a tabela; mando não confiável onde a RSSSF
   repete o mandante (2001/02 a 2003/04 e 2006/07, com aviso na edição); 2003/04 com 1 gol a mais do Al-Sadd contra o
   Al-Khor nos jogos; os artilheiros publicados pela RSSSF não foram lidos; o transfermarkt não foi baixado. Fonte que
   resolveria: o site da liga (qsl.qa), o arquivo da federação (qfa.qa) ou o FBref.
7. **Onde a revisão deve olhar primeiro:** os três turnos de 2004/05 a 2008/09 (casamento ogol x RSSSF pela data);
   as 4 correções do ogol e os 2 jogos "DA" de 2025/26; o desempate do rebaixamento de 2010/11 (Al-Ahli 11º, Al-Siliya
   12º e rebaixado); as identidades (Al-Khor, Al-Markhiya, Al-Duhail x El Jaish, Al-Oruba).
8. **Próximo:** Tailândia (`tha-1`), com o escopo antes.

## Reconferência de 15/12 — RC5-120 (IRN1-007, Pas Hamedan) — 16/12/2026

- **RC5-120 / IRN1-007:** junção do Pas Hamedan desfeita, pela decisão do Guilherme de 15/12 registrada em
  `docs/revisao/decisoes-guilherme.md`: o da fase regional da Local League de 1970/71 e 1971/72 volta a ser outro clube,
  agora "Pas Hamedan (1970)" (no padrão do "Paykan (1967)"; `POR_ANO` do `clubes_irn.py`), e o Pas Hamedan atual é o de
  2007 (o "fundado em 1953" da Wikipédia fa é o ano do Pas Tehran). O comentário do `clubes_irn.py`, a pendência do
  `documentar.py` e o COMECE-AQUI foram corrigidos; a seção de 15/12 acima diz agora que a junção foi desfeita.
  Teste de carga OK: `irn-1` (44 edições, 6.754 jogos, 108 clubes). O detalhe sem efeito da semifinal de ida de 1996/97
  da Arábia (autores abreviados da RSSSF, 47' e 61'; a Wikipédia en dá 46' e 60') não foi mexido.

**Ao agente 1:** recarregar `irn-1` (clube novo de novo: "Pas Hamedan (1970)", em 1970/71 e 1971/72).

## Recado de fim de coleta — `tha-1` — 16/12/2026

1. **Feito:** Campeonato Tailandês, 29 edições de 1996/97 a 2025/26 (escopo de 16/12: só a liga; a Kor Royal Cup de
   1916-1995 fica de fora). 5.866 jogos, 56 clubes, 167 gols com autor (poucos jogos da RSSSF), sem cartões. Fontes:
   RSSSF (`tablest/`), ogol "liga-tailandesa" (2009 em diante, menos 2016), Wikipédia en (lista de campeões, 29
   artigos de temporada com tabela e matriz de resultados, 130 artigos de clube). Relatório em `docs/coleta/tha-1.md`.
2. **Commit:** sem commit (espera o ok do Guilherme).
3. **Teste de carga:** `testar_carga.py tha-1` -> OK (29 edições, 5.866 jogos, 56 clubes novos). Varreduras da revisão
   no banco de teste: "na classificação sem jogar" em 1997 e 1998 (sem jogos) e nas incompletas (esperado); Port e Navy
   com 2 jogos em 23/01/1997 (o bloco da RSSSF é "23/25- 1-97", e os jogos ficam com o dia 23).
4. **Ao agente 1:** carregar `tha-1` (país novo: `THA`, Tailândia, AFC). A temporada é a escrita, com dois formatos
   ("1996/97" e "1997", "2020/21"): 1996/97 e 1997 terminam no mesmo ano (`ano_inicio` 1996 e 1997, `ano_fim` 1997 nas
   duas); o id do jogo é "199697-0001". 1996/97 com as fases "Semifinais" e "Final" (os 4 primeiros) depois da "Liga".
   1997 e 1998 só com a tabela. 2016 interrompida (tabela do dia como final).
5. **Decisões:** do agente, pelos artigos dos clubes (regra D-29 a; motivos no `clubes_tha.py`): mudança de cidade =
   mesmo clube (Uthai Thani = Royal Thai Air Force; Buriram United = PEA; Samut Prakan City = Pattaya United; Super
   Power Samut Prakan = Osotspa; Thailand Tobacco Monopoly nas quatro cidades; Esan United = Sisaket FC); troca de nome
   (Port = Port Authority; Navy = Royal Thai Navy; Police Tero = BEC Tero Sasana; Bangkok Metropolitan Administration =
   Stock Exchange of Thailand); vaga tomada = outro clube (Krung Thai Bank ≠ BG Pathum United; BMA ≠ Rattana Bundit);
   fusão (Sinthana ≠ BBCU; Police United ≠ Police Tero); Sisaket United ≠ Esan United. Correções com prova em
   `explicacoes.py`: o mando do Sukhothai x Suphanburi de 2020/21 (o ogol dá o Suphanburi mandante nos dois). Onde o
   ogol discorda da RSSSF ou da Wikipédia, fica o placar que fecha a tabela da RSSSF (2011: 7 placares da Wikipédia).
   **Nada espera o Guilherme.**
6. **Não deu:** 1997 e 1998 sem os jogos; 1996/97, 1999 e 2001/02 incompletas; a tabela de 1996/97 não fecha em
   nenhuma das duas fontes (a RSSSF avisa); diferenças de 1 gol entre a tabela da RSSSF e a da Wikipédia em 2004/05,
   2008, 2011 e 2016; autores dos gols quase só nos jogos antigos da RSSSF. Fonte que resolveria: o arquivo da federação
   (fathailand.org), o site da liga (thaileague.co.th), o Siam Sport ou o FBref.
7. **Onde a revisão deve olhar primeiro:** a identidade dos clubes (sobretudo BMA x Rattana Bundit e o Sriracha, com
   dois artigos); as datas das temporadas de dois anos (`JANELA` do `ler_rsssf.py`, 2020/21); a troca de placar de
   2011 pela Wikipédia; as datas de 2014 (jogos adiados); a fase final de 1996/97.
8. **Próximo:** Malásia (`mas-1`), com o escopo antes.

## Recado de fim de coleta — `mas-1` — 16/12/2026

1. **Feito:** Campeonato Malaio, 44 edições de 1982 a 2025/26 (escopo de 16/12; 1979 a 1981, a fase de classificação
   da Malaysia Cup sem campeão, ficam de fora). 3.880 jogos, 44 clubes, 1.596 gols com autor, sem cartões. Fontes: RSSSF
   (`tablesm/`), ogol "liga-malaia" (2009, 2010 e 2013 a 2024/25), Wikipédia en (artigos das temporadas de 1989 em
   diante, com tabela e matriz de resultados, e dos clubes). Relatório em `docs/coleta/mas-1.md`.
2. **Commit:** sem commit (espera o ok do Guilherme).
3. **Teste de carga:** `testar_carga.py mas-1` -> OK (44 edições, 3.880 jogos, 44 clubes novos). Varreduras da revisão
   no banco de teste: só "na classificação sem jogar" nas edições sem jogos ou incompletas (esperado).
4. **Ao agente 1:** carregar `mas-1` (país novo: `MAS`, Malásia, AFC; o pacote traz também `SGP` e `BRU` em
   `paises.csv`: Singapore FA e Lions XII são de Singapura, Brunei FA e DPMM do Brunei). A temporada é a escrita
   ("1982", "2005/06"). 13 edições sem jogos, só a tabela; 1982 com só os 3 primeiros; 1987 e 1991 só com os pontos.
5. **Decisões:** do agente, pelos artigos dos clubes (regra D-29 a; motivos no `clubes_mas.py`): a privatização dos
   times estaduais (2020-2021) é troca de nome (Kuala Lumpur City = Federal Territory; Selangor; Sri Pahang = Pahang FA;
   Kedah Darul Aman = Kedah FA; Penang; Perak; Sabah; Negeri Sembilan; Terengganu; Melaka United = Malacca FA);
   Johor Darul Ta'zim = Johor FC ≠ Johor FA (campeão de 1991); separados: Kelantan ≠ Kelantan Darul Naim ≠ Kelantan
   The Real Warriors, Sarawak ≠ Sarawak United, Melaka United ≠ Melaka FC ≠ Melaka Telekom, Brunei FA ≠ DPMM,
   Singapore FA ≠ Lions XII. Correções com prova em `explicacoes.py`: 4 nomes trocados no ogol (2019, 2021, 2022), 3
   consertos de texto na RSSSF (1982, 1988: 36 pontos do Johor que são 26, 1998) e o torneio de classificação de 1998
   tirado da liga. **Nada espera o Guilherme.**
6. **Não deu:** sem os jogos de 1982 a 1988, de 1990 a 1993, de 2011 e de 2012; 1989, 1994, 1995 e 1996 em parte; 1994
   com a tabela de 13/08; 2001 com tabelas que não fecham com os jogos; 2005 com 28 placares diferentes da matriz da
   Wikipédia. Fonte que resolveria: o arquivo da FAM, o New Straits Times ou o site da Malaysian Football League.
7. **Onde a revisão deve olhar primeiro:** os formatos de tabela de época (1986, 1987, 1990, 1991, 1994, 1999) e as
   tabelas da Wikipédia em 1989, 1990 e 1993; a identidade do Johor (FA x JDT), do Kelantan e do "Air Force" de 1988;
   os nomes trocados do ogol; 2005 (mando) e 2001.
8. **Próximo:** Austrália (`aus-1`), com o escopo antes (cidade nos australianos que colidem com as Ilhas Salomão,
   plano 2.2).

## Recado de fim de coleta — `aus-1` — 16/12/2026

1. **Feito:** Campeonato Australiano, 49 edições de 1977 a 2025/26 (escopo de 16/12: NSL e A-League). 6.121 jogos, 55
   clubes, 280 gols com autor, sem cartões. Fontes: RSSSF (`tablesa/` e as tabelas finais `aushist.html`), ogol
   "liga-australiana" (1977 a 1983 e A-League), Wikipédia en (lista de campeões com o vice, temporadas, clubes).
   Relatório em `docs/coleta/aus-1.md`.
2. **Commit:** 480d940d (16/12, no GitHub).
3. **Teste de carga:** `testar_carga.py aus-1` -> OK (49 edições, 6.121 jogos, 55 clubes novos), depois de dar a cidade
   a Carlton e Western Suburbs (o teste recusou: já existem na Nova Zelândia). Varreduras: "na classificação sem jogar"
   nas edições sem a fase regular (esperado), "semifinalista fora do top 4" na A-League (6 clubes na fase final: falso
   positivo) e o Carlton de 2000/01 fora da classificação (desistiu; a RSSSF o tira da tabela).
4. **Ao agente 1:** carregar `aus-1` (país novo: `AUS`, Austrália, AFC; o pacote traz `NZL` em `paises.csv`: Football
   Kingz, New Zealand Knights, Wellington Phoenix e Auckland FC; o Wellington Phoenix e o Auckland FC com o mesmo nome do
   agente da Oceania). Fases novas da fase final: "Eliminatória", "Semifinal de classificação", "Semifinal maior",
   "Semifinal menor", "Semifinais", "Preliminar da Grand Final", "Decisão da conferência" (1984 e 1985), "Final"; e o
   "Grupo do título" (2002/03, em pontos corridos). 1984 a 1986 com a fase regular em 2 grupos (as conferências).
5. **Decisões:** campeão = vencedor da Grand Final desde 1984 (como na MLS); o Premier na observação. Do agente, pelos
   artigos dos clubes (regra D-29 a; motivos no `clubes_aus.py`): as trocas de nome (Sydney City = Hakoah; South
   Melbourne; Melbourne Knights; Sydney United; Brisbane Roar = Queensland Roar; Melbourne City = Heart; o Newcastle
   United da NSL = Newcastle Jets); separados: Newcastle KB United, Rosebud United (tomou a vaga), Breakers e Jets;
   Football Kingz e New Zealand Knights; Brisbane Lions e Brisbane Roar. Correções com prova em `explicacoes.py`: 5 nomes
   trocados no ogol, a rodada 25 de 2002/03 em fevereiro (é março), a Preliminary Final de 1999/00 chamada de "Major
   Semifinal" e a data da Grand Final de 1999/00. **Nada espera o Guilherme.**
6. **Não deu:** sem os jogos da fase regular de 1984 a 1995/96 (menos 1987, em parte); 1986, 1989/90 e 1990/91 sem os
   jogos da fase final (só a tabela). Fonte que resolveria: o arquivo da Football Australia, o Ozfootball.net ou o Trove.
7. **Onde a revisão deve olhar primeiro:** a identidade (Brisbane Lions x Roar, os quatro Newcastle, Kingz x Knights);
   as fases da fase final e a ordem delas; as conferências de 1984 a 1986; o Carlton de 2000/01; os nomes trocados do
   ogol.
8. **Próximo:** Uzbequistão (`uzb-1`), com o escopo antes.

## Recado de fim de coleta — `uzb-1` — 16/12/2026

1. **Feito:** Campeonato Uzbeque, 35 edições de 1992 a 2026 (escopo de 16/12: Oliy Liga e Super Liga, desde a
   independência). 7.813 jogos, 41 clubes, 10.030 gols com autor, sem cartões. Fontes: RSSSF (`tableso/`, uma página por
   temporada, e as listas de campeões, de trocas de nome e de fundação), ogol "liga-usbequistao" (2009 em diante),
   Wikipédia en (temporadas com tabela e matriz, clubes). Relatório em `docs/coleta/uzb-1.md`.
2. **Commit:** 8f85e2e7 (16/12, no GitHub).
3. **Teste de carga:** `testar_carga.py uzb-1` -> OK (35 edições, 7.813 jogos, 41 clubes novos). Varreduras: só "clube
   2 jogos no mesmo dia" em 3 casos que estão assim na RSSSF (1995: o Nurafshon 0-3 Neftchi dado com a data de outro jogo
   do Neftchi; 2001: Academia e Neftchi com dois jogos na mesma rodada, um deles adiado), explicados na edição.
4. **Ao agente 1:** carregar `uzb-1` (país novo: `UZB`, Uzbequistão, AFC). 1992 com título dividido: `co_campeao` em
   `edicoes.csv` (Neftchi Fergana) e o vice vazio (D-07, como o Paulista de 1973). 2018 com a "Segunda fase" em 2 grupos
   ("Título" e "Rebaixamento", em pontos corridos); `tabelas_publicadas` tem a da primeira fase e as dos dois grupos. Em
   2017, 7 jogos do Obod sem placar com `resultado_especial` = `awd` (derrota dada sem gols; o vencedor na observação).
5. **Decisões:** pela D-07, em 1992 o Pakhtakor (1º da tabela pelo saldo) em campeão. Do agente, pelos artigos dos clubes
   e pelas listas da RSSSF (regra D-29 a; motivos no `clubes_uzb.py`): trocas de nome (Buxoro = Nurafshon; Andijon =
   Navro'z; Dinamo Samarqand = Maroqand = Afrosiyob = Samarqand-Dinamo; Dustlik = Politotdel; Khorazm = Dinamo Urganch;
   Bunyodkor = Quruvchi; OKMK = O.T.M.K. = Olmaliq FK; Surkhon = A.S.K. = "Surxon-2011"); o "Paxtakor-79" de 1992 é o
   MHSK, não o Pakhtakor; o Kokand (Temiryo'lchi, até 2011) e o Kokand 1912 (revivido em 2012) são dois clubes
   (refundação). Correções com prova em `explicacoes.py`: 4 jogos com o mando invertido no ogol (2017, 2019) e o "0.2" de
   2001. **A confirmar** (sem decisão pendente do Guilherme, mas a revisão deve olhar): o Guliston de 2000 (a RSSSF diz
   que o Yangiyer mudou para Guliston; fica com o Guliston, como o artigo dele); Kimyogar Chirchiq = Chirchiq FK;
   Kimyogar Olmaliq ≠ OKMK; o Kokand separado do Kokand 1912.
6. **Não deu:** faltam jogos em 1997 (as rodadas 1 a 7: 64 jogos), 1996 (3), 1999 (1), 2000 (10) e 2001 (11); autores
   quase só até 2009 e de 2022 em diante (as páginas da RSSSF de 2010 a 2021 não têm). Fonte que resolveria: o site da
   PFL (pfl.uz), o football.uz ou o FBref.
7. **Onde a revisão deve olhar primeiro:** a identidade (os dois Kokand, o MHSK = Paxtakor-79, os Kimyogar, o Guliston
   de 2000); 2018 (as duas fases e a classificação pelos grupos); os jogos dados (a tabela da RSSSF de 1992, 1994 e 1995
   sem os gols deles; o Obod de 2017); 2001 (mandos repetidos e jogos que faltam).
8. **Próximo:** China (`chn-1`), com o escopo antes (o campeonato nacional desde 1951 ou só desde a Jia-A, 1994).

## Recado de fim de coleta — `chn-1` (parte 1: 1994 a 2026) — 16/12/2026

1. **Feito:** Campeonato Chinês, parte 1 do escopo de 16/12 (opção C, de 1951 a 2026, em duas partes): as 33 temporadas
   profissionais, de 1994 a 2026 (Jia-A e Super League). 6.891 jogos, 47 clubes, 4.930 gols com autor, sem cartões.
   Fontes: ogol "china-super-league" (jogos de todas menos 2002 e 2003), RSSSF (`tablesc/`, tabelas e jogos, autores de
   2001 a 2010), Wikipédia en (lista de campeões, temporadas, clubes). Relatório em `docs/coleta/chn-1.md`.
2. **Commit:** eaf5088a (16/12, no GitHub).
3. **Teste de carga:** `testar_carga.py chn-1` -> OK (33 edições, 6.891 jogos, 47 clubes novos). Varreduras: nada.
4. **Ao agente 1:** carregar `chn-1` (país novo: `CHN`, China, AFC). É a parte 1: a parte 2 (1951 a 1993) vem depois no
   mesmo pacote (as edições novas entram com a mesma competição). 2003 sem campeão (título cassado). 2020: "Primeira
   fase" (grupos A e B) e o mata-mata de ida e volta da segunda fase (quartas, semifinais, disputas do 3º ao 15º lugar,
   final); a classificação de 2020 sai das disputas, com `pontos` vazio. 2021: "Primeira fase" e "Segunda fase" (grupos
   "Título" e "Rebaixamento"). A temporada de 2021 termina em 2022 (`ano_fim`).
5. **Decisões:** campeão pela lista da RSSSF; 2003 sem campeão. Do agente, pelos artigos dos clubes e pelo código do
   clube no ogol (regra D-29 a; motivos no `clubes_chn.py`): os nomes de patrocínio são do mesmo clube; mudança de cidade
   é o mesmo clube (Beijing Chengfeng = Shanghai International = Shaanxi Chanba = Guizhou e Beijing Renhe; Guangzhou City
   = Shenyang Ginde = Changsha Ginde = Guangzhou R&F; Chongqing Liangjiang Athletic = Wuhan Qianwei = Chongqing Lifan;
   Shanghai Shenxin = Nanchang Hengyuan; Yanbian Funde = Jilin Samsung de 1994); separados: Dalian Shide ≠ Dalian
   Professional (refundado em 2009) ≠ Dalian Yingbo; Guangzhou FC ≠ Guangzhou City ≠ Guangzhou Matsunichi; Qingdao Hainiu
   ≠ Qingdao FC ≠ Qingdao West Coast; Liaoning Whowin ≠ Liaoning Tieren. Correções com prova em `explicacoes.py`: o
   "Beijing Hongdeng" do ogol em 2004 é o Beijing Guoan; o mando invertido de 2022; o Wuhan excluído em 2008 (todos os
   jogos 0-3). **Nada espera o Guilherme.**
6. **Não deu:** diferenças RSSSF x ogol que nenhuma terceira fonte resolve (2005 e 2007, ida e volta trocadas numa das
   duas; 1999, um jogo sem data); 2002 com 209 de 210 jogos; autores só de 2001 a 2010. Fonte que resolveria: o site da
   CSL (csl-china.com) ou o FBref.
7. **Onde a revisão deve olhar primeiro:** a identidade (as linhagens com mudança de cidade e os três Dalian); 2020 (a
   classificação pelas disputas) e 2021; 2003 sem campeão; 2008 (o Wuhan); os pares com ida e volta trocadas (2005,
   2007, 2008, 2023).
8. **Próximo:** a parte 2 da China (1951 a 1993), sem novo escopo (já aprovado); depois o Iraque (`irq-1`), com o
   escopo antes.

## Recado de fim de coleta — `chn-1` (parte 2: 1951 a 1993) — 16/12/2026

1. **Feito:** parte 2 do Campeonato Chinês (escopo de 16/12, opção C): as 34 temporadas de 1951 a 1993 (eras amadora e
   semiprofissional), no mesmo pacote da parte 1. O pacote fica com 67 edições, 6.944 jogos (53 da parte 2), 135 clubes.
   Fontes: RSSSF (`chinahist.html`, as tabelas de 1951 a 1989, e as páginas de 1990 a 1993), Wikipédia en (lista de
   campeões com vice e 3º). Relatório em `docs/coleta/chn-1.md`.
2. **Commit:** b5f8cb16 (22/12, no GitHub).
3. **Teste de carga:** `testar_carga.py chn-1` -> OK (67 edições, 6.944 jogos, 135 clubes novos), depois de dar a cidade
   a "Air Force" e "Navy" (o teste recusou: já existem na Nova Zelândia e na Tailândia). Varreduras: "na classificação
   sem jogar" de 1951 a 1992 (a RSSSF só tem as tabelas; esperado) e o Railways de 1953 (jogou a disputa do 4º lugar; a
   classificação de 1953 é só o pódio).
4. **Ao agente 1:** recarregar `chn-1` (as edições de 1951 a 1993 são novas). Sem campeão: 1966 e 1976 (não terminados),
   1983 (Jogos Nacionais). De 1951 a 1977 a fase é "Campeonato" (torneio em fases), com o grupo de cada tabela publicada
   ("Final Group", "Positions 7-15"...); de 1978 em diante, "Liga". Pontos vazios onde a tabela tem meio ponto (1988),
   com o valor na observação. A China B (1988 e 1989) e a China Olympic XI (1990 e 1991) são seleções.
5. **Decisões:** campeão pela lista da RSSSF; vice e 3º de 1951 a 1986 pela lista da Wikipédia. Do agente (regra D-29 a;
   motivos no `clubes_chn.py`): o time de antes de 1994 só é o clube de hoje quando o artigo dele tem o nome naquela
   época (Liaoning, Tianjin, Shandong, Hubei, Jilin/Changchun, Sichuan, Guangdong, Guangzhou, Dalian, Jiangsu, Shanghai,
   Beijing, August 1st/Army = Bayi; Shenyang de 1986 em diante = Guangzhou City); os outros (seleções de região e de
   província, unidades do exército, institutos de esporte, times B e de juventude) com o nome da RSSSF. **Nada espera o
   Guilherme.**
6. **Não deu:** de 1951 a 1992 quase sem jogos; classificação parcial em 1953, 1961 e 1963; 1976 e 1983 sem classificação.
   Fonte que resolveria: o arquivo da CFA ou o "Zhongguo Zuqiu Yundongshi" (citado pela RSSSF).
7. **Onde a revisão deve olhar primeiro:** a identidade antiga (Beijing Youth de 1961 a 1963, Shanghai = Shenhua, Henan e
   Hebei separados dos clubes de hoje); a configuração da classificação dos torneios (`historico.CLASSIFICACAO`); 1988 (a
   classificação agregada e o meio ponto).
8. **Próximo:** Iraque (`irq-1`), com o escopo antes.

## Recado de fim de coleta — `irq-1` (parte 1: as temporadas de tabela única) — 22/12/2026

1. **Feito:** Campeonato Iraquiano, parte 1 do escopo de 22/12 (opção A, 1974/75 a 2025/26): as 41 temporadas de tabela
   única. 11.053 jogos, 64 clubes, 1.514 gols com autor, sem cartões. Fontes: RSSSF (`tablesi/`: tabelas, rodadas e
   tabelas de confrontos), ogol "liga-iraquiana" (2018/19 em diante), Wikipédia en (temporadas com a matriz de resultados,
   clubes). Relatório em `docs/coleta/irq-1.md`.
2. **Commit:** fd2311c8 (22/12, no GitHub).
3. **Teste de carga:** `testar_carga.py irq-1` -> OK (41 edições, 11.053 jogos, 64 clubes novos). Varreduras: dois
   clubes com dois jogos no mesmo dia, como na RSSSF (1977/78, 2002/03; explicados na edição); 1992/93, cinco clubes que
   saíram depois da rodada 46 e não têm linha na classificação; 1993/94, a seleção sub-19 (na tabela junta com o Babil).
4. **Ao agente 1:** carregar `irq-1` (país novo: `IRQ`, Iraque, AFC). Parte 1: as temporadas em fases (1988/89,
   2000/01, 2003/04 a 2010/11, 2014/15, 2015/16) vêm na parte 2, no mesmo pacote. Sem campeão: 1984/85, 2002/03, 2013/14,
   2019/20 e "2020" (temporada de um ano só, janeiro a junho de 2020). Muitos jogos sem data (tabela de confrontos e
   matriz da Wikipédia). 1990/91: os excluídos no meio da temporada no fim da classificação.
5. **Decisões:** campeão pela lista da RSSSF. Do agente (regra D-29 a; motivos no `clubes_irq.py`): Al-Quwa Al-Jawiya =
   Al-Tayaran; Al-Talaba = Al-Jami'a; Amanat Baghdad = Al-Amana = Al-Baladiyat = Nadi Baghdad (Baghdad SC); Al-Tijara =
   Al-Iktisad; Kirkuk = Wahid Huzairan; separados: Al-Rasheed ≠ Al-Karkh (vaga transferida em 1990), Al-Kahrabaa ≠
   Al-Sina'at Al-Kahrabaiya, Naft Maysan ≠ Maysan, Babil ≠ Al-Hilla, Al-Muwasalat (a fusão de 1974/75) ≠ Al-Minaa. Regras
   de fonte: a RSSSF como base quando tem todos os jogos; a matriz da Wikipédia para o mando dos pares e para os anos sem
   jogos. **Nada espera o Guilherme.**
6. **Não deu:** datas de muitos jogos (só a tabela de confrontos); 1974/75 sem as datas; 1991/92 com a lista de jogos a
   22 pontos de erro da tabela; os autores dos gols, poucos. Fonte que resolveria: o arquivo da IFA ou o kooora.com.
7. **Onde a revisão deve olhar primeiro:** a junção das rodadas com a tabela de confrontos (`fontes.rsssf_jogos`) e o
   mando pela matriz da Wikipédia; Amanat Baghdad = Nadi Baghdad; Al-Rasheed x Al-Karkh; 1990/91, 1992/93 e 1993/94.
8. **Próximo:** a parte 2 do Iraque (as 12 temporadas em fases), sem novo escopo; depois a Jordânia (`jor-1`), com o
   escopo antes.

## Recado de fim de coleta — `irq-1` (parte 2: as temporadas em fases; Iraque completo) — 22/12/2026

1. **Feito:** Campeonato Iraquiano, parte 2 do escopo de 22/12 (opção A, 1974/75 a 2025/26): as 11 temporadas em fases
   (1988/89, 2003/04 a 2010/11, 2014/15, 2015/16), mais 2000/01, que passou para a parte 1 (a liga é a fase final de 16
   clubes). Pacote completo: 53 edições, 14.216 jogos (2.923 da parte 2 e 240 de 2000/01), 80 clubes (16 novos), 5.016
   gols com autor, sem cartões. Fonte: RSSSF (as páginas da temporada, lidas por fase: grupos, rodadas, tabelas de
   confrontos e mata-mata). Relatório em `docs/coleta/irq-1.md`.
2. **Commit:** 32fe060c (22/12, no GitHub).
3. **Teste de carga:** `testar_carga.py irq-1` -> OK (53 edições, 14.216 jogos, 80 clubes novos). A parte 1 continua
   igual (partidas e classificação conferidas linha a linha com o pacote de fd2311c8). Varreduras: "pontos fora de
   ordem" nas temporadas em fases (a ordem é pela fase alcançada; falso positivo); 1988/89, pontos do grupo de Bagdá
   (vitória 3, 2 ou 1) e 12 clubes dos grupos regionais sem resultados (na classificação sem números); 2004/05, Al-Jaish
   e Babil com dois jogos no mesmo dia (a RSSSF dá a mesma data a duas rodadas); 2007/08, o desempate QJ x Najaf no mesmo
   dia da 3ª rodada (jogado logo depois); 23 pares com o mesmo mando nos dois jogos (como na RSSSF).
4. **Ao agente 1:** recarregar `irq-1` (o pacote inteiro: a parte 1 e a parte 2). Fases novas por temporada (Primeira
   fase, Segunda fase, Fase de elite, Fase regional, Fase final, Repescagem das semifinais, Desempate da repescagem,
   Semifinais, Disputa do 3º lugar, Final), com os grupos ("Grupo 1 (Norte)", "Grupo Bagdá"...). 2003/04 sem campeão
   (abandonada). 1988/89: 12 clubes na classificação sem números (grupos regionais sem resultados na RSSSF).
5. **Decisões:** do agente (regra D-29 a; motivos no `clubes_irq.py`): Al-Difaa Al-Jawi = Al-Estiqlal (o artigo do clube);
   Al-Etisalat = Al-Bareed (renomeado em 2009; o Al-Bareed de 1974/75 da fusão do Al-Muwasalat fica à parte); Pires =
   Dasinia; Masafi Al-Wasat = Al-Masafi ("Masafi Baghdad"); 1988/89: Al-Nasr = Al-Ramadi e Al-Hurriya = Al-Amarah (links
   da Wikipédia); separados: Sirwan ≠ Sirwan Al-Jadid ("new foundation"), Masafi Al-Janoob ≠ Masafi Al-Wasat; "Ararat de
   Erbil" (há o de Teerã). Fora do pacote: a fase de classificação de 2000/01 e a rodada de acesso de dezembro de 2009
   (como a repescagem). Classificação das temporadas em fases pela fase alcançada, com os números das fases de grupos
   somados. Correções de digitação com prova (`explicacoes.CONSERTA_TEXTO`, 11): 2000/01 rodada 6, 2004/05 o jogo dado
   do Balad, 2005/06 o "Nafit" do grupo sul, 2010/11 "Bersiyr" (Al-Jaish), "Karbaba", o Naft Maysan em três jogos (fecha
   a tabela dos dois Naft), o Hindiya 2-4 QJ (pelos autores) e o Duhok 2-1 Mosul (pelos autores). **Nada espera o
   Guilherme.**
6. **Não deu:** os resultados de três grupos regionais de 1988/89; os jogos que faltam na RSSSF (2003/04; 2010/11 Samarra
   x Zakho); duas diferenças de gols com a tabela da RSSSF (2004/05 Karbala e Al-Sinaa; 2010/11 Diwaniya x Hasanain); o
   mando dos 23 pares repetidos e dos grupos de turno único de 1988/89. Fonte que resolveria: o arquivo da IFA ou o
   kooora.com.
7. **Onde a revisão deve olhar primeiro:** a classificação das temporadas em fases (ordem pela fase alcançada, números
   somados); as 11 correções do `CONSERTA_TEXTO`; as identidades novas (Al-Estiqlal, Al-Etisalat, Al-Nasr e Al-Hurriya de
   1988/89); os pares com o mesmo mando repetido (na parte 1 também há muitos, das temporadas em que a lista da RSSSF não
   diz o mando).
8. **Próximo:** a Jordânia (`jor-1`), com o escopo antes.

## Recado de fim de coleta — `jor-1` (Campeonato Jordaniano) — 22/12/2026

1. **Feito:** Campeonato Jordaniano, escopo de 22/12 (opção A): de 1944 a 2025/26, as 74 edições da lista de campeões
   da RSSSF. 4.016 jogos, 40 clubes, 1.836 gols com autor, sem cartões. Fontes: RSSSF (`tablesj/`: tabelas, tabela de
   confrontos de 1980 a 1990, rodadas com as datas e os autores de 1998 em diante), ogol "liga-jordania" (2008/09 e de
   2017/18 em diante), Wikipédia en (temporadas com a tabela e, em parte, a matriz; clubes). Relatório em
   `docs/coleta/jor-1.md`.
2. **Commit:** b7baea5c (22/12, no GitHub).
3. **Teste de carga:** `testar_carga.py jor-1` -> OK (74 edições, 4.016 jogos, 40 clubes novos). Varreduras: as
   edições só com a tabela ("fase sem jogos", "na classificação sem jogar": 1944, 1970 a 1979, 1991/92, 1993/94,
   1995/96 a 1997, 2010/11), como esperado; 1998, a tabela da RSSSF com 13 jogos e 3-4-5 para o Shabab Al-Hussein;
   2003/04, "pontos fora de ordem" (a ordem é pela fase); 2025/26, o Al-Baqa'a com dois jogos em 31/10/2025 (ogol) e 45
   pares com o mesmo mando (três turnos); 31 pares com o mesmo mando de 1998 a 2006/07 (como na RSSSF).
4. **Ao agente 1:** carregar `jor-1` (país novo: `JOR`, Jordânia, AFC). 19 edições só com o campeão (1945 a 1966,
   1992/93, 1994/95), sem classificação; 1944 com os quatro participantes sem números; 1993/94 com os dois primeiros
   (só jogos e pontos). Fase "Desempate do título" (jogo único) em 1972, 1977, 1996/97 e 2011/12; 2003/04 em fases
   (Primeira fase e Grupo do título). Clubes com a cidade no nome: Al-Faisaly de Amman, Al-Ahli de Amman, Al-Jazeera de
   Amman, Al-Arabi de Irbid, Al-Hussein de Irbid, Al-Nasr de Amman, Al-Shabab de Amman, Al-Yarmouk de Amman,
   Homenetmen de Amman, Olympic Club de Amman.
5. **Decisões:** do agente (regra D-29 a; motivos no `clubes_jor.py`): Al-Wehdat = Al-Deffatain (1986-1989); Al-Ahli =
   Koban Club (1944); Jordan Club = Al-Urdun; Ittihad Al-Ramtha = "Ramtha Union"; Al-Sarhan = Sama Al-Sarhan; separados:
   Moghayer Al-Sarhan ≠ Al-Sarhan, Al-Hussein ≠ Shabab Al-Hussein, Al-Ramtha ≠ Ittihad Al-Ramtha, Al-Shabab (1970-71) ≠
   Shabab Al-Hussein. A confirmar: Shabab Al-Ordon = Al-Qadisiya (o clube é de 2002 e "originated from" o Al-Qadisiya;
   a RSSSF conta os títulos sob um só nome). As tabelas da Wikipédia de 1992/93 a 1994/95 ficam fora (sem fonte; a de
   1993/94 contradiz a RSSSF); a de 1996/97 entra (bate com os pontos da RSSSF). **Nada espera o Guilherme.**
6. **Não deu:** as tabelas de 1944 a 1966, 1992/93 e 1994/95; os jogos de 1970 a 1979, 1991/92, 1995/96 a 1997 e
   2010/11; as datas de 1980 a 1990 e de 2011/12; 2 jogos de 2011/12; os autores de 2010/11 em diante (a RSSSF quase
   não tem). Fonte que resolveria: o arquivo da federação jordaniana (JFA) ou o kooora.com.
7. **Onde a revisão deve olhar primeiro:** Shabab Al-Ordon = Al-Qadisiya; as edições só com o campeão e a de 1993/94;
   os desempates do título; 2003/04 (fases); a rodada 15 de 2012/13 sem data; os pares com o mesmo mando repetido de
   1998 a 2006/07.
8. **Próximo:** o Vietnã (`vie-1`), com o escopo antes.

## Recado de fim de coleta — `vie-1` (Campeonato Vietnamita), parte 1 — 22/12/2026

1. **Feito:** Campeonato Vietnamita, escopo de 22/12 (opção A: de 1980 a 2025/26, as 43 edições da lista de campeões da
   RSSSF), em duas partes. **Parte 1:** as 26 temporadas de tabela única (1997, 1998 e de 1999/00 a 2025/26, menos
   2020, 2021 e 2023). 3.835 jogos, 39 clubes, 1.414 gols com autor (2004 a 2007 e parte de 2009), sem cartões. Fontes:
   RSSSF (`tablesv/`: tabela e rodadas com as datas de 1999/00 em diante; 2011 e 2012 só a tabela), ogol
   "liga-vietnamita" (de 2009 em diante), Wikipédia en (tabelas, matriz de 2011 em diante, clubes). Relatório em
   `docs/coleta/vie-1.md`.
2. **Commit:** 9a37b7eb (no GitHub).
3. **Teste de carga:** `testar_carga.py vie-1` -> OK (26 edições, 3.835 jogos, 39 clubes novos). Varredura: 1997 e 1998
   "na classificação sem jogar" (só a tabela; 1997 com um jogo) e 1998 "fase sem jogos", como esperado; 1999/00, o
   Vĩnh Long na tabela sem jogos (desistiu, jogos anulados) e Đà Nẵng x Công An Hà Nội (1956) com o mesmo mando nos dois
   jogos (como na RSSSF); 2012, dois jogos em 31/12/2011 (o ogol: a temporada 2012 começou nesse dia).
4. **Ao agente 1:** carregar `vie-1` (país novo: `VIE`, Vietnã, AFC). Só a parte 1 (26 de 43 edições); a parte 2 (1980 a
   1996, 2020, 2021, 2023) vem num commit seguinte, no mesmo pacote. Clubes com o ano no nome para separar homônimos:
   Công An Hà Nội (1956), Khánh Hòa (1976), Công An TP Hồ Chí Minh (1979), Hà Nội (1956). 1997 e 1998 com a tabela da
   Wikipédia (fonte VFF).
5. **Decisões:** do agente (regra D-29 a; motivos no `clubes_vie.py`): Thành phố Hồ Chí Minh = Cảng Sài Gòn = Công An
   TP Hồ Chí Minh de 2025/26; Thể Công-Viettel = Quân Đội = Viettel (o vendedor da vaga em 2009 continua); Hà Nội = Hà
   Nội T&T; Hà Nội (1956) = Tổng cục Đường sắt = Hà Nội ACB (e o "Hòa Phát (Hà Nội)" de 2012); Thanh Hóa = o de 1962
   (a confirmar); Navibank Sài Gòn = Quân Khu 4 (a confirmar); separados: Công An Hà Nội (1956) ≠ Công An Hà Nội
   (extinto em 2002, refundado em 2008; **contra a RSSSF**, que conta os 3 títulos juntos), Khánh Hòa (1976) ≠ Khánh Hòa,
   Công An TP Hồ Chí Minh (1979) ≠ Vissai Ninh Bình ≠ Ninh Bình, Hòa Phát Hà Nội ≠ Hà Nội (1956), Sài Gòn ≠ Hà Nội.
   **Nada espera o Guilherme.**
6. **Não deu:** os jogos de 1998 e quase todos de 1997; os de 2011 e 2012 da RSSSF (vieram do ogol); os autores fora de
   2004 a 2007 e de parte de 2009. Fonte que resolveria: o arquivo da VFF ou a imprensa vietnamita (bongdaplus,
   vnexpress).
7. **Onde a revisão deve olhar primeiro:** a identidade dos clubes (os dois Công An Hà Nội, Thành phố Hồ Chí Minh, Thanh
   Hóa, Hà Nội (1956) em 2012); 2003 e 2012 (1 gol de diferença entre a tabela da RSSSF e os jogos); 2009 (Hải Phòng 0-3
   Bình Dương na RSSSF, 1-2 no ogol); 2007, Cảng Sài Gòn 2-0 Thanh Hóa (abandonado, resultado mantido).
8. **Próximo:** a parte 2 do Vietnã (1980 a 1996, 2020, 2021, 2023, em fases); depois Singapura (escopo antes).

## Recado de fim de coleta — `vie-1` (Campeonato Vietnamita), parte 2 — 22/12/2026

1. **Feito:** a parte 2 do Vietnã: as 17 temporadas que faltavam (1980 a 1996, 2020, 2021, 2023). O pacote agora tem as
   43 edições do escopo (1980 a 2025/26): 4.870 jogos, 58 clubes, 1.414 gols com autor. 1980 a 1985 pela RSSSF (grupos,
   segunda fase e mata-mata, a classificação pela tabela agregada dela); 1986 a 1996 pela Wikipédia (as tabelas dos
   grupos, quase sempre com a fonte VFF, e os jogos do mata-mata); 2020 e 2023 pela RSSSF (a segunda fase em dois
   grupos com os pontos da primeira); 2021 abandonada (a tabela do abandono). As 26 da parte 1 ficaram iguais (os
   mesmos jogos, gols e tabelas). Relatório em `docs/coleta/vie-1.md`.
2. **Commit:** ec1b1188 (no GitHub).
3. **Teste de carga:** `testar_carga.py vie-1` -> OK (43 edições, 4.870 jogos, 58 clubes novos). Varredura: "fase sem
   jogos" e "na classificação sem jogar" nas temporadas de 1986 a 1998 (só as tabelas dos grupos), como esperado;
   "pontos fora de ordem" nas temporadas em fases (a ordem é pela fase alcançada); 1982/83, "V+E+D != jogos" no Cảng
   Hải Phòng e no Cảng Sài Gòn (a tabela agregada da RSSSF troca os jogos dos dois).
4. **Ao agente 1:** recarregar `vie-1` inteiro (substitui a parte 1). 19 clubes novos, dos anos 80 e 90 (Cảng Hải
   Phòng, Phòng Không, Quân Khu 3, Dệt Nam Định, Điện Hải Phòng, Than Quảng Ninh (1956)...). Fases novas: "Primeira
   fase", "Segunda fase", "Fase final", "Quartas de final", "Semifinais", "Disputa do 3º lugar", "Final", "Repescagem do
   rebaixamento". Em 2020 e 2023 a classificação final é a dos dois grupos (1º ao 8º, título; 9º ao 14º, rebaixamento).
5. **Decisões:** do agente: Than Quảng Ninh (1956, extinto em 1991) ≠ Than Quảng Ninh (refundado em 1994, regra D-29 a);
   Bình Định = Công Nhân Nghĩa Bình; Khánh Hòa (1976) = Phú Khánh; Nam Định = Công Nghiệp Hà Nam Ninh; Bình Dương = Sông
   Bé; Thanh Hóa = Công An Thanh Hóa (o artigo da temporada liga ao Thanh Hóa); o vice de 1991 é o Quảng Nam-Đà Nẵng (a
   final da Wikipédia, com autores e público; a lista da RSSSF dá o Công An Hải Phòng, que caiu na semifinal); em 1989
   a vitória nos pênaltis da segunda fase conta como vitória e a derrota como empate (os 2 e 1 pontos do artigo).
   **Nada espera o Guilherme.**
6. **Não deu:** os jogos dos grupos de 1986 a 1996 (só as tabelas); as datas de 1980 a 1987; os números das fases de
   1990 e 1993/94 (só as posições ou a lista) e de 1992 e 1995 (só o mata-mata e a ordem). Fonte que resolveria: os PDFs
   da VFF (vff.org.vn/uploads/docs/<ano>.pdf), que a Wikipédia cita.
7. **Onde a revisão deve olhar primeiro:** o vice de 1991; as tabelas agregadas da RSSSF que não fecham com os jogos
   (1982/83, 1984, 1985; notas no `explicacoes.TABELA_RSSSF`); a correção de 1980 (o An Giang no lugar do Phòng Không
   numa linha do grupo B); a identidade dos clubes dos anos 80 (Công An Thanh Hóa, Than Quảng Ninh (1956)).
8. **Próximo:** Singapura (`sgp-1`), com o escopo antes.

## Recado de fim de coleta — `sgp-1` (Campeonato Singapuriano) — 23/12/2026

1. **Feito:** Campeonato Singapuriano, 51 edições (1975 a 2025/26), 4.197 jogos, 42 clubes (39 novos), 3.812 gols com autor, sem cartões.
   - Fontes: RSSSF (tabelas, jogos de 1996 em diante, autores de 2002 a 2009), ogol (jogos de 2008 em diante; os de 2011) e Wikipédia (tabelas, matriz, vices de 1975 a 1981, clubes).
   - Escopo: opção A, aprovada pelo Guilherme em 23/12. 1995: o campeão é o Geylang International.
2. **Commit:** 74075eda (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `sgp-1: 51 edições, 4197 jogos, 39 clubes novos -> OK`.
4. **Ao agente 1:**
   - Carregar o `sgp-1`.
   - Os países dos clubes vão em `paises.csv`: SGP, AUS, BRU, CHN, FRA, JPN, KOR, MAS. Nenhum país é novo no banco, mas confira as bandeiras de SGP e FRA.
   - Três clubes juntam com os do banco: DPMM (8796), Harimau Muda A (8798) e Singapore FA (8832, a seleção de 1995).
   - Muitas edições sem jogos: 1975 a 1995 menos 1994. As temporadas 1993 e 1995 têm a classificação só com a ordem, sem números.
   - 1996 tem as fases "Primeira série", "Segunda série" e "Final"; 2013 e 2014, "Primeira fase" e "Segunda fase" com dois grupos.
   - 2003: ponto das disputas de pênaltis em `ajuste_pontos`, com os pênaltis nos jogos da liga.
5. **Decisões:**
   - Identidade pelos artigos dos clubes (D-29 a): Warriors = SAFSA; Lion City Sailors = Home United = Police SA, a confirmar, porque a RSSSF conta o título de 1985 à parte; Tanjong Pagar = Tiong Bahru CSC; Balestier Khalsa = Balestier United/Central; Hougang = Marine Castle/Sengkang; Gombak = Redhill Rangers; Sembawang Rangers ≠ Gibraltar Crescent.
   - Convidados com o país deles: Albirex (S) JPN, Étoile FRA, Super Reds KOR, chineses CHN. A confirmar.
   - O Albirex (S) mantém o nome (é FC Jurong só desde 2026/27).
   - 1980: as páginas sing74 e sing80 da RSSSF parecem trocadas; vale a lista.
   - 2020: Tanjong Pagar x Geylang dado 0-3 (a RSSSF tem 0-1).
6. **Não deu:**
   - As tabelas de 1975 a 1978, 1980, 1981, 1987, 1988, 1990, 1993 e 1995 (Straits Times/NewspaperSG resolveriam).
   - O placar do SAF x Tampines adiado de 2003.
   - Autores de 2010 em diante (spl.sg, transfermarkt); datas de 2011 (transfermarkt).
7. **Onde a revisão deve olhar primeiro:**
   - A identidade Lion City Sailors = Police SA, e os títulos de 1983, 1985 e 1987 que vão para LCS e Tanjong Pagar.
   - O 1995: Lions em 2º como vice.
   - O 2005: Home United 3-2 Balestier, que a tabela conta 3-3.
   - A soma das séries de 1996.
   - Os países dos clubes satélites.
8. **Próximo:** Indonésia (`idn-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `idn-1` (Campeonato Indonésio) — 23/12/2026

1. **Feito:**
   - A 1ª divisão da Indonésia inteira, de 1979/80 a 2025/26: 43 edições, 8.893 jogos, 102 clubes, 6.637 gols com autor, sem cartões.
   - Por era: Galatama (13, de 1979/80 a 1993/94), Liga Indonesia (13, de 1994/95 a 2007), ISL (7, de 2008/09 a 2015), Torabika Soccer Championship 2016 (não oficial) e Liga 1/Super League (9, de 2017 a 2025/26).
   - Temporadas em fases (15) pela RSSSF: grupos regionais, 8 Besar ou Final 12, semifinais e final.
   - Jogos: RSSSF (7.780), ogol (612: 2009/10, 2019 e o que a RSSSF não tem) e matriz da Wikipédia (501: 2010/11 e 2011/12, sem data).
   - Artilheiro publicado pela RSSSF em 14 temporadas.
   - Relatório em `docs/coleta/idn-1.md`.
2. **Commit:** 8ce1db61 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:**
   - `testar_carga.py idn-1` -> OK (43 edições, 8.893 jogos, 102 clubes novos).
   - Varredura: "pontos fora de ordem" só nas temporadas em fases (ordem pela fase alcançada). "Fase sem jogos" e "na classificação sem jogar" nas Galatamas só com tabela e nas primeiras fases sem jogos.
   - Casos explicados: mandos repetidos em 1990/92 e 1994/95; 1986/87 com V+E+D somando 17 (a RSSSF avisa); duas datas duplicadas da RSSSF (24/02/1991 e 29/11/1998); 1993/94 com 2 e 3 pontos por vitória conforme a fase.
4. **Ao agente 1:**
   - Carregar `idn-1`. País novo: **IDN (Indonésia)**, para a bandeira.
   - Coluna `oficial` = "não" em 2016 (TSC), como no jpn-1 2026: o campeão Persipura na coluna, sem contar título.
   - Sem campeão em 1997/98, 2015 e 2020 (classificação = tabela da parada).
   - Fases novas: "Primeira fase", "Segunda fase", "Fase final", "Semifinais", "Disputa do 3º lugar", "Final"; grupos "Grupo Oeste", "Grupo Leste", "Grupo Centro", "Grupo A..E", "Grupo K/L", "Grupo P/Q", "Grupo 1/2".
   - 1983/84: os grupos só com os participantes (sem números).
   - Rótulos "1980/82" e "1990/92"; "2007" com ano_fim 2008.
   - 9 edições sem jogos (só a tabela final).
5. **Decisões:**
   - Escopo do Guilherme: opção A; 2011/12 vale a ISL; TSC 2016 não oficial.
   - Identidade do agente (D-29 a; motivos no `clubes_idn.py`). Mesmo clube:
     - Mitra Kukar = NIAC Mitra;
     - Mataram Putra = Perkesa '78 = Indocement Cirebon;
     - Yanita Utama = Jaka Utama;
     - Deltras = Gelora Dewata;
     - Pelita Jaya = Pelita Bakrie = Pelita Krakatau Steel = Pelita Bandung Raya;
     - Persijatim = Jakarta FC = Persijatim Solo FC;
     - Badak Lampung = Perseru Serui;
     - Putra Samarinda = Persisam Putra;
     - Arema = Arema Indonesia = Arema Cronus;
     - Persikabo 1973 = PS TNI = PS TIRA;
     - Bhayangkara = o "Persebaya" da ISL de 2014 e 2015.
   - Outro clube: Sriwijaya ≠ Persijatim; Bali United ≠ Putra Samarinda; Madura United ≠ Pelita Jaya; Borneo Samarinda; Bhayangkara ≠ Persebaya Surabaya; Persikabo 1973 ≠ Persiram ≠ Persikabo Bogor; Gresik United ≠ Petrokimia Putra ≠ Persegres; KTB ≠ Yanita Utama.
   - **Esperam o Guilherme (a confirmar):** Sriwijaya ≠ Persijatim, Bali United ≠ Putra Samarinda, Madura United ≠ Pelita Jaya, Persikabo 1973 ≠ Persiram e Gresik United ≠ Petrokimia. Os artigos dos clubes traçam a linhagem até o clube comprado; a RSSSF conta os títulos separados.
6. **Não deu:**
   - Os jogos das Galatamas só com tabela (1982/83 a 1990, 1992/93), de 1980/82 (só os 34 do Cahaya Kita) e dos grupos de 1983/84, 1993/94 e 1995/96 a 1997/98.
   - As datas de 2010/11 e 2011/12, e 15 jogos de 2010/11.
   - Os cartões de todas as edições.
   - Fontes que resolveriam: jornais da época (Kompas, Pikiran Rakyat), o arquivo da PT Liga Indonesia, o transfermarkt ou o worldfootball (2010-2012).
7. **Onde a revisão deve olhar primeiro:**
   - As identidades a confirmar (item 5).
   - 1999/00: 10 clubes com 1 gol de diferença entre os jogos e a tabela.
   - 1998/99: a tabela de confrontos sobre a lista; o PSP x Persiraja dado 3-0 que a tabela conta como empate.
   - As 13 correções de texto (`explicacoes.CONSERTA_TEXTO`), sobretudo 2006 (PSIS 1-0 Arema), 2001 (Persma 1-4 Pelita) e 1994/95 (Barito x PSM refeito).
   - 1979/80, mandos pela matriz da Wikipédia.
   - 2008/09: o ogol diverge em 17 jogos de junho de 2009.
8. **Próximo:** Camboja (`cam-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `cam-1` (Campeonato Cambojano) — 23/12/2026

1. **Feito:** o Camboja, de 1982 a 2025/26: as 41 edições da contagem de títulos da RSSSF (escopo de 23/12, opção A). O pacote tem 2.219 jogos, 53 clubes e 682 gols com autor (40 deles sem o minuto), sem cartões.
   - 19 edições só com o campeão: 1982 a 1999 e 2002.
   - 2000: a tabela e o playoff, sem os jogos da primeira fase.
   - 2005 a 2008: jogos e tabelas parciais.
   - 2009 a 2025/26: todos os jogos. A base é a RSSSF; em 2011 e na primeira fase de 2012, o ogol.
   - Conferido com o ogol (2010 em diante) e com a Wikipédia (tabelas; matriz de resultados de 2016 em diante).
   - Relatório em `docs/coleta/cam-1.md`.
2. **Commit:** dff27728 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `testar_carga.py cam-1` -> OK (41 edições, 2.219 jogos, 53 clubes novos). Avisos da varredura, todos esperados ou explicados:
   - "mesmo mando repetido na fase" (154): em 2022 e 2023/24 a fase regular teve três turnos; em 2008, 2009 e 2011 a fonte repete o mandante nos dois turnos, sem outra fonte que corrija (nota em TABELA_RSSSF);
   - "pontos fora de ordem" (7): nos anos de playoff a ordem é a do playoff;
   - "fase sem jogos" e "na classificação sem jogar" em 2000: só há a tabela.
4. **Ao agente 1:**
   - Carregar `cam-1`. **País novo: CAM (Camboja), AFC**, para a bandeira. Os 53 clubes são todos novos.
   - Fases: "Liga", "Primeira fase", "Semifinais", "Disputa do 3º lugar", "Final", "Primeira rodada do mata-mata" e "Semifinal" (2017, playoff em escada) e "Segunda fase", com os grupos "Grupo do título" e "Grupo do rebaixamento".
   - Nas acumuladas (2020 a 2025/26), a classificação final é a dos grupos, com os números das duas fases. Em 2022 e 2023/24 vem o Top-4 e depois o resto da fase regular.
   - Edições com classificação incompleta: 2005 (do 6º ao 10º sem números), 2006 (classificação sem números) e 2007 (só jogos e pontos).
5. **Decisões:** todas do agente.
   - Royal Cambodian Armed Forces = Ministry of Defense, campeão de 1985, 1986 e 1993. É o que o artigo do clube diz; a RSSSF conta à parte.
   - MOI Kompong Dewa = Nokorbal Cheat (National Police, campeão de 2000) = National Police Commissary = Ministry of Interior FA.
   - Phnom Penh Crown = Samart United, Hello United, PP United e PP Empire (8 títulos).
   - Angkor Tiger = TriAsia Phnom Penh = Cambodian Tiger.
   - Preah Khan Reach Svay Rieng = Preah Khan Reach = Royal Sword = Svay Rieng.
   - Boeung Ket = Rubber Field = Angkor.
   - Separados: Prey Veng Province (2000) ≠ Prey Veng (2020); Khmer Empire ≠ PPC; Red Eagle ≠ RCAF; Military Police de Phnom Penh ≠ MOI.
   - Correções com prova (explicacoes.py): o autor "Min At Trey" vira "Mit Attrey" (2008); o MOI fica com 40 pontos no grupo do título de 2025/26 (a RSSSF dá 41 com 11 vitórias e 7 empates); o Wat Phnom de 2010 aparece no ogol com o nome do Chhlam Sakmut; em 2014, 6 jogos ficam com o mando do ogol.
   - **Nada espera o Guilherme.**
   - A confirmar: Kampong Cham (2019) = campeão de 1988; se o Chhlam Samuth continua o Wat Phnom.
6. **Não deu:**
   - 1982 a 1999 e 2002: além do campeão, nenhuma fonte tem nada.
   - Os jogos da primeira fase de 2000.
   - O que falta de 2005 a 2008: a tabela inteira de 2005 a 2007 e cerca de 60, 23, 32 e 15 jogos.
   - O mando confiável de 2008, 2009 e 2011.
   - Fontes que resolveriam: os arquivos do Cambodge Soir e do Phnom Penh Post, o nationalradio.com citado pela RSSSF, a Soccerway e o arquivo da FFC.
7. **Onde a revisão deve olhar primeiro:**
   - A identidade RCAF = Ministry of Defense, que muda a contagem de títulos em relação à RSSSF.
   - Kampong Cham 1988/2019.
   - A classificação de 2005 (6º a 8º em ordem alfabética) e a de 2006 (sem números).
   - 2017: a matriz da Wikipédia diverge em 7 jogos, mas a RSSSF e o ogol batem nos 135.
   - Os mandos de 2014: o ogol inverte 31 jogos.
8. **Próximo:** Omã (`oma-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `oma-1` (Campeonato Omanense) — 23/12/2026

1. **Feito:**
   - Campeonato Omanense (`oma-1`), 1ª divisão de Omã, de 1975/76 a 2025/26 (escopo opção A, aprovado em 23/12).
   - Números: 51 edições, 4.087 jogos, 40 clubes (todos de Omã), 680 gols com autor e nenhum cartão.
   - Jogos de 31 edições: 1998/99 em diante, parte de 1996/97, os desempates e a decisão de 1975/76. 20 edições não têm jogos: 15 só com o campeão, 4 só com a tabela e 1983/84 só com a ordem.
   - Fontes: RSSSF (`tableso/`), ogol (liga-oma, de 2016/17 em diante), Wikipédia (tabelas, matrizes e clubes), Sportytrader e Sportradar (2 jogos de 2025/26).
   - Relatório: `docs/coleta/oma-1.md`.
2. **Commit:** dcf013f3 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `oma-1: 51 edições, 4087 jogos, 40 clubes novos -> OK`.
4. **Ao agente 1:**
   - País novo: OMA (Omã, AFC), que precisa da bandeira.
   - Edições sem jogos e com classificação parcial: 2001/02 (3 de 10 clubes), 1994/95 (2) e 1983/84 (ordem sem números).
   - Fases novas: "Final" (1975/76), "Desempate do título" e "Desempate do 2º lugar".
   - 2020/21 vem sem campeão, com a tabela do abandono. Dhofar, Al-Nahda e Saham perderam 6 pontos (`ajuste_pontos`).
   - Al-Bashaer de Omã está sem cidade.
   - Os 277 jogos sem data são os de 2010/11 e 2011/12 (matriz da Wikipédia), 1975/76 e 2 rodadas de 1996/97.
5. **Decisões:**
   - Salalah = Al-Hilal, porque a nota da RSSSF de 2010/11 está errada (provas no `clubes_oma.py`).
   - Muscat = Rowi, Ahli Sidab = Al-Ahli e Nizwa = Nazwa (2002/03): fusões tratadas como continuidade porque o novo clube fica com a história, mas a RSSSF conta à parte. Esperam o Guilherme.
   - Os campeões ficam com a contagem da RSSSF: Fanja 10, Dhofar 11, Muscat 3 (2 deles como Rowi) e Ahli Sidab 1 (como Al-Ahli).
   - 2025/26: Al-Seeb 7-1 Ibri e Al-Rustaq 0-1 Bahla corrigidos com fonte externa, e 5 mandos virados porque fecham a tabela da RSSSF.
   - "Campeonato Omanense" como nome. Espera o Guilherme.
6. **Não deu:**
   - 2025/26: falta o calendário completo de uma segunda fonte (Sportradar statshub ou o site da OFA).
   - 2010/11: a matriz da Wikipédia não fecha em 3 clubes. Faltaria uma terceira fonte (goalzz ou soccerway arquivados).
   - De 1998/99 a 2002/03: 32 pares com o mesmo mando nos dois jogos, e 2001/02 com só 58 de 90 jogos. Faltaria a imprensa da época.
   - As 15 edições só com campeão e as tabelas sem jogos: faltaria o arquivo da Oman Football Association.
   - A linha do Al-Oruba em 1997/98 na RSSSF não fecha.
   - A cidade do Al-Bashaer.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade em `clubes_oma.py` (Salalah/Al-Hilal, Muscat/Rowi, Ahli Sidab, Nizwa);
   - os jogos de 2025/26 com "mando virado" na observação;
   - 2010/11 (matriz da Wikipédia);
   - 1997/98 (Al-Oruba, `SEM_AJUSTE`);
   - os pares de mando repetido de 2002/03.
8. **Próximo:** Kuwait (`kuw-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `kuw-1` (Campeonato Kuwaitiano) — 23/12/2026

1. **Feito:** Campeonato Kuwaitiano (`kuw-1`).
   - 64 edições, de 1961/62 a 2025/26: todas as da lista de campeões da RSSSF, sem 1990/91, que não houve.
   - 3.885 jogos, 19 clubes, 1.570 gols com autor; sem cartões.
   - De 1961/62 a 1982/83 só a tabela e os desempates do título (1963/64, 1971/72, 1980/81).
   - Jogos da RSSSF de 1983/84 em diante; do ogol em 2010/11, 2011/12 e 2025/26.
   - Autores de 1999/2000 a 2005/06.
   - Fontes: RSSSF (`tablesk/`), ogol ("liga-do-kuwait", de 2004/05 em diante) e Wikipédia em inglês (temporadas e clubes).
   - Relatório em `docs/coleta/kuw-1.md`.
2. **Commit:** e033d545 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `kuw-1: 64 edições, 3885 jogos, 19 clubes novos -> OK`.
4. **Ao agente 1 (banco e painel):**
   - País novo: KUW (Kuwait), a bandeira.
   - 19 clubes novos.
   - Temporadas em fases: 1991/92, 1993/94, 1995/96, 1996/97, 1998/99, 1999/2000, 2003/04, 2004/05 e 2020/21.
   - Fases novas: "Semifinais do 5º ao 8º lugar", "Disputa do 5º lugar" e "Disputa do 7º lugar" (2003/04), "Repescagem do rebaixamento" (1991/92) e "Desempate do título".
   - Grupos de pontos acumulados de 2022/23 a 2025/26 ("Grupo do título", "Grupo do rebaixamento").
   - 25 edições sem jogos, só com a classificação.
   - Em 2015/16, um 0-3 dado aos dois clubes (Al-Nasr x Al-Sahel): no placar fica 0-3 ao mandante, e a classificação conta a derrota para os dois.
   - Em 2020/21 a classificação soma as duas fases (a Premier League recomeçou do zero).
5. **Decisões:**
   - Tomadas pelo agente (motivos no `clubes_kuw.py` e no relatório):
     - nomes com a cidade nos nomes árabes comuns (Al-Arabi e Al-Qadsia de Kuwait City, Al-Nasr de Jleeb Al-Shuyoukh, Al-Shabab de Ahmadi, Al-Yarmouk de Mishref, Al-Tadamon de Farwaniya, Al-Sahel de Abu Halifa, Al-Shorta de Kuwait City);
     - os times de escola e da polícia de 1961/62 a 1963/64 são clubes à parte;
     - a repescagem interna de 1977/78 fica fora (o Al-Sulaibikhat fica marcado como rebaixado); a de 1991/92 entra;
     - a "First League" de 2020/21 fica fora (é a 2ª divisão);
     - mando trocado só com segunda fonte (13 jogos).
   - Esperam o Guilherme: o Al-Tadamon depois da falência de 2015/16 como o mesmo clube (a confirmar).
6. **Não deu:**
   - Jogos de 1961/62 a 1982/83, 1992/93, 1994/95, 1997/98 e das primeiras fases de 1991/92, 1993/94, 1995/96 e 1996/97: nenhuma fonte acessível; resolveria um arquivo de jornal kuwaitiano ou a KFA.
   - 18 dos 30 jogos da segunda fase de 1995/96.
   - 1 gol do Al-Sahel em 2001/02.
   - Autores fora de 1999/2000 a 2005/06: resolveriam as fichas de jogo do ogol ou o kooora.
   - Mandos repetidos sem segunda fonte em 1998/99, 1999/2000, 2000/01, 2018/19 e 2022/23.
7. **Onde a revisão deve olhar primeiro:**
   - 1999/2000: a 14ª rodada do grupo do rebaixamento repete a 7ª, e o mando no grupo do título vem repetido em 5 pares.
   - 2003/04: as fases do 5º ao 8º lugar, com o jogo dado presumido 3-0.
   - 1995/96: os 12 jogos de outro formato, com os autores abreviados.
   - Os 13 mandos trocados.
   - 2020/21: a soma das duas fases na classificação.
   - 2025/26: só ogol; a matriz da Wikipédia discorda em 1 jogo.
   - Os nomes com cidade.
8. **Próximo:** Bahrein (`bhr-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `bhr-1` (Campeonato Bareinita) — 23/12/2026

1. **Feito:** Campeonato Bareinita (`bhr-1`), de 1956/57 a 2025/26 (opção A).
   - Números: 70 edições, 2.816 jogos, 25 clubes, 306 gols com autor, sem cartões.
   - Fontes: RSSSF (tablesb/), ogol (liga-barenita, id 821), Wikipédia em inglês (temporadas e clubes) e em árabe (clubes).
   - O que há em cada período:
     - só o campeão em 36 edições;
     - só a tabela em 1983/84, 1984/85, 1988/89 (meio do turno), 1994/95, 1995/96 (quadrangular), 1997/98 e 2010/11;
     - jogos de 1998/99 a 2025/26, menos 2010/11; 2000/01 só com o 1º turno e 2011/12 com 86 de 90.
2. **Commit:** 12ddd33d (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `bhr-1: 70 edições, 2816 jogos, 25 clubes novos -> OK`.
4. **Ao agente 1:**
   - **País novo: Bahrein (BHR, AFC)**, em `paises.csv`; precisa da bandeira.
   - Calendários do ogol em `data/cache/ogol-bhr-1/calendario_<id>_p<n>.html`, para os escudos.
   - Campos vazios:
     - edições só com o campeão: sem fases e sem classificação;
     - 1988/89: classificação final só com o campeão (a tabela do meio do turno está em tabelas_publicadas);
     - 1983/84: classificação sem V/E/D e gols;
     - 1998/99: muitos jogos sem data (o intervalo de dias da rodada está na observação);
     - 2011/12: jogos sem data;
     - um jogo de 2025/26 sem data.
   - Hora só nos jogos do ogol.
   - Dois nomes com o país entre parênteses: "Al-Nasr (Bahrein)" e "Al-Khaleej (Bahrein)".
5. **Decisões:**
   - Identidade (D-29 a):
     - Al-Riffa = West Riffa;
     - Bahrain Club = Bahrain;
     - Al-Hidd = Al-Sahel (fusão de 2002 renomeada Al-Hadd em 2006/07);
     - Al-Najma de Manama = Al-Hilal = Al-Wehda = Al-Arabi, o campeão de 1974/75. Foi a 3ª fonte pedida no escopo: o artigo em árabe do Al-Najma (jornal Al-Ayam) e o artigo em inglês do Al-Arabi, que diz que o Al-Arabi do Al-Ittifaq de 2002 é outro, o de Daraz, de 1984.
   - **A confirmar com o Guilherme:**
     - o título de 1974/75 contar para o Al-Najma (a RSSSF lista "Al-Arabi 1");
     - o formato "(Bahrein)" para os dois clubes sem cidade.
   - Correções com prova (explicacoes.py):
     - 1999/00: o abandonado East Riffa 0-2 Muharraq foi mantido, porque fecha a tabela;
     - 2019/20: ano das rodadas 12 a 18 (retomada em 2020, depois da covid);
     - 2025/26: jogo do ogol copiado de outra rodada; fica 3-0 pela matriz da Wikipédia, sem data.
   - Mando pela matriz da Wikipédia onde ela tem os dois jogos do par (9 jogos em 2022/23).
6. **Não deu:**
   - 2011/12: faltam 4 jogos; a matriz da Wikipédia não fecha com a tabela da RSSSF.
   - 2000/01: falta o 2º turno.
   - Seis edições sem jogos: 1983/84, 1984/85, 1988/89, 1995/96, 1997/98 e 2010/11. 1994/95 tem só 6 jogos.
   - Pontos sem explicação na RSSSF: Qalali +1 (1999/00) e Al-Muharraq +4 (2007/08).
   - Cidade do Al-Nasr e do Al-Khaleej.
   - Autores com "?" em 2003/04.
   - Fontes que resolveriam: kooora, goalzz e a imprensa bareinita (Al-Ayam, Akhbar Al-Khaleej).
7. **Onde a revisão deve olhar primeiro:**
   - a linhagem do Al-Najma e o título de 1974/75;
   - 1999/00 (fases e classificação pelo mata-mata);
   - os 117 avisos de "mesmo mando repetido": a ordem da RSSSF, com o ogol igual;
   - as datas de 1998/99 e 2019/20;
   - 2025/26, pelo ogol.
8. **Próximo:** Turcomenistão (`tkm-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `tkm-1` (Campeonato Turcomeno) — 23/12/2026

1. **Feito:** Campeonato Turcomeno (Ýokary Liga), 34 edições, de 1992 a 2026.
   - Números: 3.740 jogos, 33 clubes (todos TKM), 2.091 gols com autor; sem cartões.
   - Fontes: RSSSF (`tablest/`, base dos jogos), ogol (2012 a 2026, menos 2016; base em 2012 e 2015), Wikipédia en (a matriz de 2011 e a conferência).
   - Jogos: rodadas com data de 2002 a 2026 (2003 sem data); a tabela de confrontos de 1992 a 1994, sem data; jogos soltos de 1996 a 1998/99.
   - Em fases: 1993 e 1997/98 (`parte2.py`).
   - Só com a tabela: 1995, 2000 e 2001.
   - Autores: 2002 a 2007, 2025 e 2026.
   - Artilheiros: 2005 (lista da RSSSF), 2025 e 2026.
   - Relatório em `docs/coleta/tkm-1.md`.
2. **Commit:** 71005a9e (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `tkm-1: 34 edições, 3740 jogos, 33 clubes novos -> OK`.
4. **Ao agente 1:**
   - carregar o pacote; país novo: **TKM** (Turcomenistão, bandeira a baixar);
   - os escudos estão nas páginas de calendário em `data/cache/ogol-tkm-1/`;
   - há jogos dados sem placar (`resultado_especial` = awd, gols vazios), com o vencedor na observação: os "awarded 0-0 win" de 2012 a 2017, os W.O. "+:-" de 1992 e 1993 e a derrota dada aos dois de 2011 (FK Aşgabat x Altyn Asyr). A tabela do painel deve contar a vitória (ou as duas derrotas) sem gols, como a RSSSF;
   - 1997/98 tem 3 clubes na classificação sem números (eliminados na fase preliminar);
   - 2024 tem o Energetik Mary em 9º sem posição na RSSSF (excluído no meio da temporada).
5. **Decisões:**
   - Identidade pela D-29 a, com os motivos no `clubes_tkm.py`: Nebitçi = FC Balkan; Lebap = Jeýhun = Garagum = Bagtyýarlyk; Turan Daşoguz = FK Daşoguz; Ahal = Akhal Akdashayak; HTTU = Ýedigen (nome de exibição HTTU); Dagdan e Köpetdag-2 separados do Köpetdag; Arlan Nebit-Dag separado do Nebitçi.
   - A confirmar: Şagadam = Khazar (a RSSSF tem os dois em 1993); Pagtaçy Çärjew = Hlopkovik; "Balkan (1997/98)" à parte.
   - 1995 e 1996 com a tabela da fase final (que soma a 1ª fase); 1996 inacabado, com o Nisa aclamado campeão.
   - 2003: 18 jogos dados criados, pela nota da RSSSF.
   - Correções com prova em `explicacoes.py`: 2015 (3 placares), 2012 (2 mandos), 2009 (tabela), 2003 (Misa = Nisa), 2006 (0-3).
   - Nenhuma decisão espera o Guilherme, fora as três a confirmar.
6. **Não deu:**
   - jogos de 1995 a 2001 e parte de 2002, 2004, 2006 e 2008 (o ogol só tem de 2012 em diante; resolveriam footballfacts.ru, KLISF ou ru.wikipedia);
   - autores de 2008 a 2024 e cartões;
   - a tabela final de 28 rodadas de 1997/98 ("Final table unavailable").
7. **Onde a revisão deve olhar primeiro:**
   - 1992: a tabela de confrontos tem 3 gols a menos do Nebitçi do que a tabela final;
   - 2003: os 18 jogos dados criados e o mando dos jogos Asudalyk x Şagadam;
   - 1997/98: classificação e fase preliminar;
   - identidade Şagadam = Khazar;
   - os jogos dados sem placar de 2012 a 2017;
   - 2011, que vem só da Wikipédia;
   - ogol de 2024 com 30 placares diferentes (0-0 provisórios): os jogos são os da RSSSF, que fecha a tabela.
8. **Próximo:** o lote 2 (Hong Kong, Líbano, Índia, Quirguistão, Tajiquistão, Bangladesh, Filipinas), com os escopos antes.

## Recado de fim de coleta — `hkg-1` (Campeonato de Hong Kong) — 23/12/2026

1. **Feito.** Campeonato Honconguês, de 1908/09 a 2025/26: 115 edições, 2.707 jogos, 122 clubes (114 HKG, 8 CHN) e 4.055 gols com autor. Não há cartões.
   - Fontes:
     - RSSSF: 98 páginas, com as tabelas, as tabelas de confrontos e as rodadas;
     - ogol: 2008/09 em diante;
     - Wikipédia: tabelas, matrizes, as caixas de jogo com os autores (de 2004/05 em diante, em parte) e os artigos dos clubes.
   - O que há em cada período:
     - 17 edições só com o campeão, e 1941/42 sem dados;
     - tabela sem jogos até 1994/95;
     - jogos de 1995/96 em diante, mais 1963/64.
2. **Commit:** 56a20e18 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `hkg-1: 115 edições, 2707 jogos, 122 clubes novos -> OK`.
4. **Ao agente 1:**
   - Países novos: **HKG (Hong Kong)** e **CHN (China)**, que também não está na tabela pais. Os dois vão no paises.csv.
   - Clubes chineses com país CHN: Xiangxue Pharmaceutical de Zhaoqing, de Guangzhou e de Changsha; Nancheng Real Estate; Lanwa; Sunray Cave; Xiangxue Eisiti; R&F (Hong Kong).
   - Colunas e formatos:
     - edicoes.csv traz a coluna `oficial` = "sim" em todas;
     - tabelas_publicadas tem pontos vazios onde a fonte dá meio ponto ("26,5", de 1997/98 a 2000/01). O valor está no texto da coluna fonte.
   - Casos especiais:
     - 1987/88 e 1988/89: o empate decidido nos pênaltis, com o ponto a mais em ajuste_pontos;
     - 2003/04: uma derrota de 0-3 dada aos dois clubes;
     - 1921/22 sem número de clubes.
5. **Decisões:**
   - Do Guilherme: antes da guerra oficial, com a nota; South China B à parte; 1941/42 e 2021/22 sem campeão; 2019/20 com a tabela oficial.
   - Do agente:
     - o campeão da Grand Final de 1995/96 a 2000/01;
     - o vice de 1993/94 pela tabela;
     - três placares virados corrigidos com prova;
     - Tai Chung x South China de 2009/10 fica 1-1.
     - Identidade, com os motivos em clubes_hkg.py:
       - Sun Hei = Michelotti/Voicelink/Golden;
       - Rangers ≠ Fourway Rangers ≠ Metro Gallery (pela compra da vaga em 2012);
       - três times "Xiangxue Pharmaceutical";
       - Sapling ≠ Dreams.
   - A confirmar: Sun Hei = Michelotti, Metro Gallery separado, o Po Chai Pills de 2000/01, os Xiangxue e o país do R&F.
6. **Não deu:**
   - os jogos antes de 1995/96 (só as tabelas; resolveriam os jornais da época ou o blog citado pela RSSSF);
   - os autores antes de 2004/05 e de 2016/17, 2024/25 e 2025/26 (resolveriam as súmulas da HKFA, que trariam também os cartões);
   - 5 tabelas que não fecham por 1 ou 2 gols ou um resultado (1995/96 a 1998/99, 2010/11);
   - as datas de 2010/11 e três datas erradas em 1996/97.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade em clubes_hkg.py (Sun Hei e Michelotti, Fourway e Metro Gallery, os Xiangxue);
   - as temporadas em fases de 1995/96 a 2000/01 (parte2.py: o meio ponto, a final, a ordem da classificação);
   - o 2-2 de 1998/99 que a tabela conta como 3-0;
   - o 1-1 ou 0-3 de 2009/10;
   - os autores vindos das caixas da Wikipédia (nomes de jogo curtos, como "Giovane" e "Lucas").
8. **Próximo:** Líbano (`lib-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `lib-1` (Campeonato Libanês) — 23/12/2026

1. **Feito:** Campeonato Libanês (`lib-1`), 66 edições de 1933/34 a 2025/26:
   - 64 com campeão; 2000/01 e 2019/20 sem campeão;
   - 5.115 jogos, 43 clubes, 3.008 gols com autor (1987/88 e de 1998/99 a 2007/08), sem cartões;
   - artilheiro da RSSSF em 15 temporadas;
   - fontes: RSSSF (`tablesl/`), ogol ("liga-libano", 826; jogos em 2009/10, 2015/16 e de 2017/18 em diante) e Wikipédia em inglês (tabelas, 4 matrizes e os clubes).
2. **Commit:** fb443c91 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `lib-1: 66 edições, 5115 jogos, 43 clubes novos -> OK`.
4. **Ao agente 1:**
   - país novo: Líbano, com o código `LBN` (o da FIFA, como o banco usa);
   - edições sem jogos: 27 só com o campeão; 1962/63 e 1974/75 só com a tabela;
   - 1933/34 só com a final, com campeão e vice na classificação;
   - 2000/01: 6 jogos com `awd` de derrota dada aos dois (0-2 no placar ao mandante);
   - 2022/23 a 2025/26: `ajuste_pontos` negativo, que é a metade dos pontos da fase regular que não passou para o grupo, e não punição;
   - 2025/26: a segunda fase só nas `tabelas_publicadas`;
   - `oficial` = "sim" em todas.
5. **Decisões:**
   - do Guilherme, aplicadas: títulos [*] oficiais; 2000/01 com os jogos e a tabela revogada; 1933/34 com a final; 2019/20 como no Iraque;
   - minhas, pela D-29 a: Tripoli SC ≠ Olympic Beirut (vaga vendida em 2005); Salam Zgharta ≠ Salam Achrafieh (vaga comprada em 1971); Olympic = Al-Majd; Sagesse = Al-Hikma; Shabab Baalbek = Nabi Sheet = Bekaa;
   - a confirmar: Al-Irshad (2007/08) = Shabab Al-Bourj; Jeunesse sportive (1962/63) = Shabiba Mazraa;
   - 2025/26: 4 correções do ogol, com prova pela tabela da RSSSF; os 5 jogos que faltam não entram;
   - 2013/14: Ansar x Racing fica 1-1, o placar que a RSSSF e a Wikipédia contam.
6. **Não deu:**
   - 2025/26: 5 jogos da fase regular e a segunda fase inteira;
   - datas de 2010/11 e 2011/12, e 9 jogos de 2011/12;
   - rodadas 24 a 26 de 1997/98;
   - o mando de 68 pares da lista da RSSSF;
   - autores fora de 1987/88 e de 1998/99 a 2007/08;
   - tabelas de 1934/35 a 1972/73.
   Fontes que resolveriam: Kooora/Goalzz, Global Sports Archive, a federação (the-lfa.com.lb), os jornais Le Jour e L'Orient e o livro de Sakr (1992).
7. **Onde a revisão deve olhar primeiro:**
   - 2025/26 (as correções do ogol em `explicacoes.JOGO_CORRIGE`);
   - a classificação das temporadas com metade dos pontos (`parte2.edicao_metade`);
   - 2000/01 (jogos "ambos");
   - as 13 correções em `CONSERTA_TEXTO`;
   - as identidades a confirmar;
   - 2010/11: a matriz da Wikipédia tem 1 gol a mais que a tabela da RSSSF (Safa 3-0 Shabab Al-Ghazieh).
8. **Próximo:** Índia (`ind-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `ind-1` (Campeonato Indiano) — 23/12/2026

1. **Feito:** Campeonato Indiano, 38 edições: NFL 1996/97 a 2006/07 (11), I-League 2007/08 a 2021/22 (15) e ISL 2014 a 2025/26 (12; 2014, 2015 e 2016 não oficiais).
   - Números: 4.295 jogos, 56 clubes (todos IND), 3.083 gols com autor (1997/98 a 2008/09, 96% dos gols desses anos); sem cartões.
   - Fontes: RSSSF (`tablesi/`, base dos jogos); ogol (as 38 edições; base de 2010/11, 2011/12 e 2025/26); Wikipédia en (tabelas, matrizes, clubes, lista de campeões).
   - Em fases: 1996/97, 1998/99, I-League 2020/21 e 2021/22, e a ISL com playoff.
   - Artilheiros: 7 da lista da RSSSF e 3 pela soma dos autores.
   - Relatório em `docs/coleta/ind-1.md`.
2. **Commit:** 8eea412c (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `ind-1: 38 edições, 4295 jogos, 56 clubes novos -> OK`.
4. **Ao agente 1:**
   - carregar o pacote; país novo: **IND** (Índia, bandeira a baixar);
   - **duas edições na mesma temporada** de 2017/18 a 2021/22 ("2017/18 I-League" e "2017/18 ISL"), como o bra-sp-1 em 1913 a 1916: o seletor do painel precisa mostrar as duas;
   - a ISL de 2014, 2015 e 2016 tem `oficial` = "não" (sem contar título);
   - 1996/97: Salgaocar x Air India é uma derrota dada aos dois, sem placar (`awd`, gols vazios); a tabela conta derrota para os dois;
   - nas edições de playoff da ISL, a classificação é a da fase de liga, com o campeão e o vice em cima;
   - em 2023/24 e 2024/25 o campeão é o do Shield: em 2023/24 o Mumbai City venceu a final, mas o campeão é o Mohun Bagan;
   - os escudos estão nas páginas de calendário em `data/cache/ogol-ind-1/`;
   - `explicacoes.py` tem dois dicionários que o `documentar.py` ainda não lista: `DERROTA_DUPLA` e `PONTO_DADO`.
5. **Decisões:**
   - do Guilherme (23/12): opção A; o campeão da ISL de cada época; Mohun Bagan = ATK Mohun Bagan = MBSG; ATK separado; Mohun Bagan campeão de 2019/20. O Mohun Bagan fica com 8 títulos (a Wikipédia conta 7, porque dá 2022/23 ao Mumbai City).
   - do agente, com os motivos no `clubes_ind.py` e no `explicacoes.py`:
     - o nome da liga no rótulo só onde as edições têm o mesmo rótulo;
     - identidade: East Bengal (Quess/SC); Punjab FC = Minerva Punjab; United SC = Chirag/Prayag United; Viva Kerala = Chirag Kerala; Indian Arrows = Pailan Arrows;
     - "Mohammedan de Calcutá", com a cidade;
     - os pontos dados de 2018/19 (Real Kashmir e Punjab FC, +1 cada, pela AIFF);
     - o mando corrigido de 2015 (ATK x FC Goa);
     - a tabela de 1997/98 corrigida (Mohun Bagan 9-7-2).
   - **A confirmar:** Odisha FC = Delhi Dynamos e Sporting Club Delhi = Hyderabad FC. São mudanças de cidade com troca de dono; os artigos e a liga contam a história junta.
   - Combinar o nome do Mohammedan de Daca com o agente do `ban-1`.
6. **Não deu:**
   - autores de 2009/10 em diante e cartões (resolveriam as páginas de jogo do ogol ou o site da ISL/AIFF);
   - datas dos 30 jogos da primeira fase de 1996/97 (só os dias da rodada);
   - o mando de 37 pares das NFL antigas (a RSSSF e o ogol repetem o mesmo clube na frente);
   - a data de Odisha x Punjab em 2025/26 (só a matriz da Wikipédia);
   - 26 jogos com os autores só em `gols_texto`.
7. **Onde a revisão deve olhar primeiro:**
   - a ISL de 2023/24 (o campeão do Shield diferente do da final e da RSSSF);
   - 2018/19 I-League (os pontos dados e a ordem Punjab 9º, Gokulam 10º);
   - a identidade de Odisha FC e Sporting Club Delhi;
   - 1996/97 (a derrota dupla e a classificação que soma as fases);
   - 2025/26 (o ogol filtrado pela data, o jogo da Wikipédia e o mando de Inter Kashi x NorthEast);
   - os marcadores de lado dos autores de 1997/98, quando a marca vem sem ";".
8. **Próximo:** Quirguistão (`kgz-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `kgz-1` (Campeonato Quirguiz) — 23/12/2026

1. **Feito:** Campeonato Quirguiz (`kgz-1`), de 1992 a 2026.
   - 35 edições, 4.200 jogos, 70 clubes (todos KGZ) e 5.205 gols com autor. Sem cartões.
   - Fontes: RSSSF (`tablesk/`, a base), ogol (liga-quirguizistao, id 1528: confere de 2010 a 2013 e de 2016 em diante, e completa 1 jogo em 2018) e Wikipédia en (tabelas, matrizes e artigos dos clubes).
   - 7 temporadas em fases: 1995, 1998, 2003, 2006, 2009, 2013 e 2014.
   - 5 desempates do título: os jogos de ouro de 1996, 2006, 2008 e 2009, e o play-off de 2005.
2. **Commit:** 55d8eb18 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `kgz-1: 35 edições, 4200 jogos, 70 clubes novos -> OK`.
4. **Ao agente 1 (banco e painel):**
   - País novo: KGZ (Quirguistão), para a bandeira.
   - Jogos sem placar:
     - o W.O. sem gols de 2007 e o jogo dado sem gols de 2026 (`awd`, com o vencedor na observação);
     - a derrota dupla de 1994 e de 2004 (`awd`, gols vazios);
     - o "bt" de 1998 (sem resultado especial; a observação diz o vencedor).
   - Fases:
     - "Desempate do título" fora da tabela;
     - em 2013 e 2014, a "Segunda fase" tem os grupos com os pontos da primeira somados nas tabelas publicadas;
     - nas temporadas em fases, a classificação final segue a fase alcançada, e por isso a varredura avisa "pontos fora de ordem".
   - Jogos sem data: 1992 a 1997 e parte de 1999 a 2003.
5. **Decisões:**
   - Escopo: opção A, do Guilherme.
   - Identidade, do agente (D-29 a; motivos no `clubes_kgz.py`):
     - Alga = SKA-PVO = o Alga de 2010, como a RSSSF e a federação contam. A confirmar: o clube acabou em 2005 e voltou em 2010.
     - Alga-RIIF (1993) fica à parte, como a RSSSF. A Wikipédia dá o título ao Alga.
     - Dinamo Bishkek = CAG-Dinamo = Erkin Farm = Dinamo MVD.
     - Alay Osh ≠ Dinamo-UVD Osh ≠ SKA-Alay Osh.
     - Kyrgyzaltyn = KVT Khimik = Kara-Balta.
     - Metallurg Kadamjay ≠ Semetey.
     - OshMU ≠ Aldiyer.
   - Edição:
     - W.O. por 3-0 onde a tabela conta assim; sem gols na primeira fase de 1995 e em 2007;
     - os 10 jogos dados do Al Fagir (2005), que a página não lista, entram;
     - o mando do ogol entra onde a lista da RSSSF repete o mando do par;
     - o artilheiro sai da soma só com os jogos completos.
   - A contagem de títulos fecha com a da RSSSF: Dordoi 13, Alga 4, Alay 4, Dinamo 3, Abdysh-Ata 3, Kant-Oil 2, Bars 2, e 1 para Alga-RIIF, Metallurg, Zhashtyk-Ak-Altyn e Neftchi.
6. **Não deu:**
   - jogos de 1999 (92 de 132), 2000 (70 de 132) e 2001 (65 de 112): nenhuma fonte acessível tem o resto (klisf.info ou imprensa da época);
   - autores de 1992 a 1996, de 2003 e de 2010 a 2021, 2023 e 2024 (fichas do ogol ou kpl.kg);
   - os confrontos de 1996 e da Zona B de 1995, que não fecham com a tabela;
   - o mando de uns 15 pares de 1997, 2002, 2003, 2008 e 2013.
7. **Onde a revisão deve olhar primeiro:**
   - as identidades a confirmar: o Alga de 2010, o Ala-Too de 2012, o Erkin Farm, e o Dinamo Osh de 1995 contra o Alai-Oshpirim;
   - o Alga-RIIF separado;
   - as tabelas que não fecham (1995 Zona B, 1996, 1998 Zona Sul e 2003), em `explicacoes.TABELA_RSSSF`;
   - o W.O. sem gols da primeira fase de 1995;
   - a derrota dupla de 1994.
8. **Próximo:** Tajiquistão (`tjk-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `tjk-1` (Campeonato Tajique) — 23/12/2026

1. **Feito:** Campeonato Tajique (`tjk-1`, Higher League / Ligai Olii), 35 edições (1992 a 2026), 2.944 jogos, 56 clubes (todos TJK), 1.415 gols com autor, sem cartões. Fontes: RSSSF (`tablest/`, 35 páginas), ogol (`liga-tajiquistao`, 2011 a 2026), Wikipédia em inglês (temporadas e artigos dos clubes). Jogos completos em 2005 e de 2007 em diante (2004 com 176 de 180, sem datas); parciais de 1997 a 2003 e em 2006; só a tabela de 1992 a 1996; 2011 pelo ogol. Artilheiro pela soma dos autores em 2022, 2025 e 2026.
2. **Commit:** 7b354562 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `tjk-1: 35 edições, 2944 jogos, 56 clubes novos -> OK`.
4. **Ao agente 1 (banco e painel):** carregar o `tjk-1`. País novo: TJK (Tajiquistão, AFC; bandeira). Casos especiais: 2022 e 2023 com duas fases ("Fase regular" e "Fase final" em dois grupos, a classificação pelos grupos, com os pontos acumulados); a derrota dada aos dois sem placar (`resultado_especial` = awd, sem gols) em 1999, 2004 e 2012; edições só com a tabela (1992 a 1996) e com jogos incompletos (1997 a 2004 e 2006); 1992 a 1994 com 2 pontos por vitória; 2004 sem datas.
5. **Decisões:** do Guilherme: opção A; 1995 com o Pamir campeão; 2022 e 2023 numa edição só; 2000, 2009 e 2013 pela tabela da RSSSF (em 2009 a RSSSF dá 0-3 os jogos restantes do Spitamen, não anula). Do agente (D-29 a, motivos no `clubes_tjk.py`): o Pamir Dushanbe de 1992 a 1995 é outro clube do CSKA Pamir (dissolvido em 1996, recriado em 1997; a Wikipédia junta os dois e dá a ele os 2 títulos: **a confirmar**); CSKA Dushanbe separado; Vakhsh = Khatlon; Barkchi = Energetik; Istaravshan e Hulbuk Vose um clube só apesar das paradas (**a confirmar**); Daleron-Uroteppa, Lokomotiv-Pamir, Eskhata e Oriyono separados.
6. **Não deu:** os jogos de 1992 a 1996 e boa parte de 1997 a 2003 e 2006 (nenhuma fonte acessível; jornais da época ou a federação); 2011 sem segunda fonte (os jogos do ogol não fecham a tabela em 3 clubes); autores fora de 2000, 2022, 2025 e 2026 (fft.tj, transfermarkt); cartões.
7. **Onde a revisão deve olhar primeiro:** a identidade do Pamir x CSKA Pamir (quem fica com os títulos de 1992 e 1995); 2011 (jogos do ogol, `explicacoes.TABELA_RSSSF["2011"]`); os 4 mandos de 2017 corrigidos pela matriz e pelo ogol; 2022 e 2023 (`parte2.py`); 1993 (o Khulbuk com 30 jogos e 7-6-15).
8. **Próximo:** Bangladesh (`ban-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `ban-1` (Campeonato Bangladês) — 23/12/2026

1. **Feito:** Campeonato Bangladês (`ban-1`), de 1948 a 2025/26 (opção A).
   - Números: 71 edições, 3.232 jogos, 55 clubes, 2.878 gols com autor, sem cartões.
   - Fontes:
     - RSSSF (tablesb/): 2.232 jogos;
     - Wikipédia em inglês: 868 jogos, das fichas de 1962 a 1966 e 1969 e da matriz de 1997/98; mais as tabelas e os clubes;
     - ogol (liga-bangladexe): 132 jogos, a 2010/11 inteira (o 1º turno confere com a RSSSF, o 2º só pelo ogol); nas outras temporadas, só confere.
   - O que há em cada período:
     - só o campeão em 29 edições: 1949 a 1961, 1967, 1968, 1970 e 1973 a 1983. 1948 tem os participantes; 1972 não tem nada;
     - só a tabela: 1984 a 1996 e 2012. 1987 tem o jogo extra do título, e 2001 só as tabelas da Wikipédia;
     - jogos: 1962 a 1966 e 1969, de 1997/98 a 2005 (1997/98 a 2002 em fases) e de 2007 a 2025/26, menos 2012 (2020 até a parada).
2. **Commit:** 33a0b02e (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `ban-1: 71 edições, 3232 jogos, 55 clubes novos -> OK`.
4. **Ao agente 1:**
   - **País novo: Bangladesh (BAN, AFC)**, em `paises.csv`; precisa da bandeira.
   - Calendários do ogol em `data/cache/ogol-ban-1/`, para os escudos.
   - Campos vazios:
     - edições só com o campeão: sem fases e sem classificação;
     - edições só com a tabela: sem jogos;
     - 1948: classificação só com os participantes;
     - 1973 e 1981: vice vazio;
     - 123 jogos sem data: a matriz de 1997/98 sem os "Known results", a 2ª fase de 1997/98 e algumas rodadas de Dhaka.
   - 2000 a 2002: `ajuste_pontos` tem o ponto a mais das vitórias nos pênaltis.
   - Jogos sem placar com vencedor (`awd`): os "bt" e os W.O. das fichas. Em 2000, um empate sem placar ("drw").
   - Hora só nos jogos do ogol.
5. **Decisões:**
   - Identidade (D-29 a):
     - Abahani de Dhaka = Abahani KC;
     - Dhanmondi SC = Dhanmondi Club = Lt. Sheikh Jamal Dhanmondi Club (o nome de 08/05/2026 é Dhanmondi Sports Club);
     - Team BJMC = EPIDC/BIDC/BJIC;
     - Bangladesh Police = Police AC;
     - PWD SC = B.P.W.D.; BG Press = EGP Press; Bangladesh Railway = P.E. Railway; Border Guard Bangladesh = EP Rifles;
     - três Abahani e dois Mohammedan separados, com a cidade no nome.
   - Rótulos: os da lista da RSSSF, que batem com as datas; só a "2004/05" virou "2005".
   - Correções com prova (explicacoes.py):
     - os gols de 1994 e 1996, que a própria RSSSF marca como errados;
     - o placar dado de 2003/04;
     - o jogo repetido de 1999;
     - o jogo abandonado e repetido de 1997/98 na matriz;
     - o 1987 anulado;
     - as grafias dos autores;
     - o vice de 1962.
   - O ogol junta os dois Mohammedan (2008/09 a 2010/11): qual é qual sai da RSSSF, em 42 jogos.
   - **A confirmar com o Guilherme:** o vice de 1962 (Dhaka Wanderers, pela tabela; a RSSSF dá o Mohammedan), o nome "Dhanmondi SC" e Police AC = Bangladesh Police.
6. **Não deu:**
   - 29 edições só com o campeão, e de 1984 a 1996 sem jogos.
   - 1969 não fecha (121 fichas para 124 jogos); 1964 a 1966 sem tabela publicada.
   - 1997/98: a tabela da 1ª fase da RSSSF não fecha em si, e o rebaixamento tem 5 de 10 jogos.
   - 1999: o rebaixamento só até a 12ª rodada.
   - 2001 e 2012: só tabelas.
   - Pontos sem explicação: Muktijoddha +1 (1996) e Abahani -3 (1997/98).
   - Fontes que resolveriam: o arquivo do Pakistan Observer e do Bangladesh Observer (gpa.eastview.com), a Daily Star e o arquivo da BFF.
7. **Onde a revisão deve olhar primeiro:**
   - as fichas de 1962 a 1969 (o que ficou de fora e as tabelas calculadas de 1964 a 1966);
   - 1997/98 a 2002 (parte2.py, as fases e a classificação pela última fase);
   - a separação dos dois Mohammedan no ogol de 2010/11;
   - o vice de 1962;
   - os 319 avisos de "mesmo mando repetido": campo neutro nos anos 60 e três turnos em 2013/14.
8. **Próximo:** Filipinas (`phi-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `phi-1` (Campeonato Filipino) — 23/12/2026

1. **Feito.**
   - Campeonato Filipino (`phi-1`, país PHI, novo; AFC): 8 edições da Philippines Football League (2017, 2018, 2019, 2020, 2022/23, 2024, 2024/25, 2025/26), 694 jogos e 21 clubes, todos novos.
   - Gols com autor: 5 (só a final de 2017). Sem cartões. Artilheiro das 8 edições pela Wikipédia.
   - Fontes: a RSSSF (base: todas as tabelas e todos os jogos com data e rodada), o ogol (conferência) e a Wikipédia (matriz, tabela, artilheiros e os artigos dos clubes).
   - Títulos: United City 4 (inclui o Ceres-Negros), Kaya-Iloilo 3, Manila Digger 1.
2. **Commit:** 8b6bf073 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `phi-1: 8 edições, 694 jogos, 21 clubes novos -> OK`. Varredura: 158 "mesmo mando repetido na fase" (temporadas de quatro e cinco turnos, esperado) e 2 "pontos fora de ordem" (2017 pela Final Series; 2022/23 com o ADT fora da classificação).
4. **Ao agente 1 (banco e painel):**
   - país novo PHI (Filipinas, AFC): baixar a bandeira;
   - 2017 tem semifinais em ida e volta, disputa do 3º lugar e final;
   - 2025/26 tem a segunda fase em dois grupos ("Grupo do título" e "Grupo de classificação") com os pontos acumulados;
   - 2022/23 tem dois clubes fora da classificação (6º e 7º, com a nota);
   - estádio e cidade nos jogos de 2024/25 e 2025/26 e no mata-mata de 2017;
   - `clubes.csv` com a coluna `observacao` (a cidade de cada época);
   - não há rebaixamento.
5. **Decisões:**
   - Escopo A aprovado em 23/12: 2017 com o campeão da Final Series; 2025/26 com os dois grupos; 2024/25 sem a Final Series.
   - Do agente:
     - identidade pela D-29 a (United City = Ceres-Negros; Loyola = Meralco Manila; Aguilas-UMak = Davao Aguilas; Maharlika, Kaya, Mendiola e Global pelas trocas de nome e de cidade);
     - o ADT e o Philippine Youth National Team separados, a confirmar;
     - os nomes "Loyola (Filipinas)", "Philippine Air Force" e "Philippine Army" (os curtos já existem no banco);
     - os 6 jogos não jogados do Global Cebu em 2019 como dados 0-3 (a RSSSF presume, e as duas tabelas contam assim);
     - a data marcada nos jogos dados do ADT em 2022/23;
     - o mando de 5 jogos de 2024/25 pelo ogol e pela Wikipédia, que concordam contra a RSSSF.
6. **Não deu:**
   - os autores e os cartões (só a final de 2017);
   - o mando dos dois Mendiola x Kaya-Iloilo do returno de 2022/23 (a RSSSF e a Wikipédia divergem, e não há ogol);
   - o Kaya-Iloilo x United City de 18/09/2019 (0-2 x 0-1) sem terceira fonte;
   - o ogol de 2017 (só a Final Series) e o de 2022/23 (vazio).
   O site da PFL, o Matchday.ph ou o transfermarkt resolveriam.
7. **Onde a revisão deve olhar primeiro:**
   - o mando de 2024/25: 5 jogos virados. O Kaya-Iloilo fica em casa nos dois jogos contra o Philippine Youth National Team (19/01, pela RSSSF e pelo ogol; 09/02, pelo ogol e pela Wikipédia);
   - os 6 jogos presumidos de 2019;
   - a identidade Loyola = Meralco Manila e a separação ADT x Philippine Youth National Team;
   - o artilheiro de 2017 (a contagem da Wikipédia pode somar a Final Series).
8. **Próximo:** o lote 3 (Taipé Chinesa, Síria, Mianmar, Mongólia, Butão, Coreia do Norte, Maldivas), escopos aprovados em 23/12, em coleta.

## Recado de fim de coleta — `tpe-1` (Campeonato Taiwanês) — 23/12/2026

1. **Feito:** a 1ª divisão de Taipé Chinesa, de 1983 a 2025/26.
   - 41 edições, 1.229 jogos, 37 clubes (todos TPE).
   - 143 gols com autor (2005 a 2007) e 67 cartões (2005 a 2007).
   - 501 jogos com a hora (do ogol) e 56 com o estádio.
   - Fontes: a RSSSF (base), o ogol "liga-taipe" (2009, 2011 a 2014, 2017 em diante) e a Wikipédia em inglês (tabelas, matrizes, caixas de jogo de 2005 a 2007, clubes).
2. **Commit:** acd8cbbb (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `tpe-1: 41 edições, 1229 jogos, 37 clubes novos -> OK`.
4. **Ao agente 1:**
   - País novo: TPE, "Taipé Chinesa" (AFC), para a bandeira.
   - Nome da competição: "Campeonato Taiwanês".
   - 21 edições sem jogos (1983 a 2004): só a classificação. Nas de 1983, 1986 a 1993, 1995 e 1996, as posições de 5 em diante são os outros participantes, sem a ordem (com a nota). Nas de 1984, 1998, 1999, 2001/02, 2002/03 e 2004, só o top-4, sem num_clubes.
   - 1994: a classificação sem números. A tabela da RSSSF, com o Tatung em 1º, fica em tabelas_publicadas.
   - Fases de pontos corridos sem grupo em 2010 (a fase final leva os números da 1ª), 2014 e 2015/16 (a classificação é a tabela somada) e 2017 (final e 3º lugar de ida e volta). Em 2017 o 3º tem menos pontos que o 4º.
   - Nomes de jogadores em caracteres chineses no gols.csv e no cartoes.csv.
   - 3 jogos `awd`.
5. **Decisões:**
   - Do Guilherme: 1994 Taipower; "2017"; fora 1967/68 e a Intercity de 2007 e 2008; sub-23 como China Steel (2006) e Fubon Financial (2007 e 2008), com a nota.
   - Do agente (D-29 a, motivos no `clubes_tpe.py`):
     - NSTC = Lu Kuang = Fubon Financial de 2006 = Chateau Kenting;
     - NTUS = Taiwan PEC = Molten Tso I = Kaohsiung Yaoti = Hasus TSU = Taichung City de 2013;
     - Taipei PEC = Hun Sing = Tainan County;
     - Ming Chuan = Jing-feng = Bros;
     - Tainan City = Taiwan Steel;
     - Hang Yuan = Air Source = Fujen;
     - separados: Taipei Elite ≠ Taipei Red Lions; Taipei County (Hanchuang) ≠ Ming Chuan; Taichung City de 2015/16 à parte.
   - Esperam o Guilherme (a confirmar): Jing-feng = Ming Chuan; Tainan City de 2012 a 2014 = Taiwan Steel; Hanchuang ≠ Ming Chuan; Air Source = Hang Yuan.
6. **Não deu:**
   - jogos de 1983 a 2004 (fonte: o site de Michael Chen ou os jornais de Taiwan);
   - autores de 2008 em diante (fonte: os boletins da CTFA ou o Soccerway);
   - o mando real nas temporadas de sede fixa;
   - o ogol de 2010 e de 2015/16.
7. **Onde a revisão deve olhar primeiro:**
   - as identidades a confirmar;
   - 2023, onde o ogol troca 24 mandos (15 com o vencedor trocado) e não há artigo na Wikipédia;
   - a classificação de 1994;
   - o "Taichung City" de 2013 ligado à NTUS;
   - os participantes sem ordem de 1983 a 1996.
8. **Próximo:** Síria (`syr-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `syr-1` (Campeonato Sírio) — 23/12/2026

1. **Feito:** Campeonato Sírio (`syr-1`), de 1966/67 a 2025/26: 55 edições, 5.995 jogos, 36 clubes (todos SYR), 2.762 gols com autor (de 1998/99 a 2004/05), sem cartões.
   - Fontes: RSSSF (as 55 páginas de temporada, `syr72.html` e `syrfound.html`), ogol "liga-siria" (id 484, para conferir) e Wikipédia em inglês (temporadas, matrizes de 2010/11 e de 2017/18 a 2024/25, clubes).
   - Por período: só campeão em 1994/95; só a ordem em 1968/69, 1972/73, 1974/75 e 1976/77; só a tabela em 1967/68, 1969/70, 1975/76, 1978/79, 1984/85, 1988/89, 1990/91 e 2025/26; as outras com jogos.
   - Em fases: 1979/80, 1995/96, 2011/12, 2013, 2014, 2014/15, 2015/16 e 2024/25.
2. **Commit:** 72c57628 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `syr-1: 55 edições, 5995 jogos, 36 clubes novos -> OK`.
4. **Ao agente 1 (banco e painel):**
   - País novo: SYR (Síria), para a bandeira.
   - O `edicoes.csv` traz `pontos_empate` (2 em 1978/79, 1983/84 e 1993/94, com 4 por vitória) e `pontos_derrota`.
   - 2010/11 sem campeão, com uma fase de mata-mata "Final pela vaga na Copa da AFC" (ida e volta) que não é a final do título.
   - Fases próprias: "Desempate do título" (2008/09 e 2014), "Desempate do 5º lugar" (2008/09) e "Jogo pelo 4º lugar do grupo" (2011/12).
   - 1.961 jogos sem data. Os anos de 1966/67 a 1996/97 e os de 2010/11 não têm data, e de 1997/98 a 2002/03 parte dos jogos só tem o intervalo da rodada, na observação.
   - Classificação sem números nas edições só com a ordem, e posição só pela ordem da página nos participantes de 1976/77.
5. **Decisões:**
   - Do Guilherme, aplicadas: 2010/11 sem campeão (54 títulos; Al-Shorta 2), anos antigos com o que há e 2025/26 só com a tabela.
   - Minhas: identidade pela D-29 a e pela reforma de 1971/72 (motivos no `clubes_syr.py`); nome atual (Homs Al-Fidaa, Al-Ahli de Damasco, Homenetmen Aleppo); cidades em português (Al-Jaish de Damasco, Al-Ittihad de Alepo); Barada (1926) e Barada (1992) separados, por ser refundação.
   - Minhas, de edição: o artilheiro publicado pela RSSSF; os anulados de 2001/02 e 2022/23 fora; os resultados sem mando do Al-Jaish (1978/79) e do Al-Shorta (1979/80) fora.
   - Esperam o Guilherme: Barada separado ou junto (a RSSSF põe os 2 títulos no clube de hoje), e "Alepo" ou "Aleppo".
6. **Não deu:**
   - Os jogos de 8 edições só com tabela.
   - 133 dos 182 jogos de 1996/97 e os 11 jogos em casa do Al-Foutoua em 1991/92.
   - As datas antes de 1997/98.
   - O mando dos 28 jogos do Al-Jaish em 1978/79 e dos 12 do Al-Shorta em 1979/80.
   - A 2ª metade do ogol de 2018/19.
   - Fontes que resolveriam: kooora, goalzz e jornais sírios.
7. **Onde a revisão deve olhar primeiro:**
   - 2010/11: jogos da matriz da Wikipédia, com a casa corrigida em `explicacoes.WIKI_CORRIGE`.
   - 1995/96: classificação acumulada.
   - 2011/12: `ORDEM_FINAL`.
   - 1978/79 e 1984/85: tabelas digitadas em `importar.MANUAL`.
   - Os 78 avisos de mando repetido da varredura (1985/86 a 2003/04, 2013 e 2014, com os jogos em Damasco).
   - Barada (1992).
8. **Próximo:** Mianmar (`mya-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `mya-1` (Campeonato Birmanês) — 23/12/2026

1. **Feito:**
   - Campeonato Birmanês (`mya-1`): 30 edições (1995/96 a 2025/26), 2.192 jogos, 45 clubes, 4.052 gols com autor (4.017 da Wikipédia, 35 da RSSSF), sem cartões.
   - Fontes: RSSSF (`tablesm/` e `myanfound.html`), ogol (liga-myanmar, 2010 em diante) e Wikipédia em inglês (tabelas, matrizes, caixas de jogo de 2013 em diante, artigos dos clubes).
   - País novo: **MYA (Mianmar)**, para o agente 1 baixar a bandeira.
2. **Commit:** 4e11f77a (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `mya-1: 30 edições, 2192 jogos, 45 clubes novos -> OK`.
4. **Ao agente 1:**
   - Carregar o pacote `data/coleta/mya-1/pacote/` e criar o país MYA.
   - Casos especiais:
     - edições só com o campeão (num_clubes vazio): 1995/96 a 1998/99, 2000/01 e 2001/02;
     - 2006/07 com os 14 participantes, sem números, com o campeão em cima;
     - 2008/09 com a classificação de só 5 linhas, sem números (a ordem final), e a tabela de março (14 clubes) em tabelas_publicadas;
     - 2004/05 com uma linha sem números (Padamya Naga, = Ruby Dragon).
   - Os 6 jogos dados de 2017 estão com `resultado_especial` = awd.
   - Estádio e público vêm das caixas da Wikipédia.
5. **Decisões:**
   - Do Guilherme: 2021 sem edição; 2020 com a tabela válida (sem os 21 jogos anulados); rótulos de dois anos da RSSSF; 2007/08 incoerente como publicada.
   - Do agente, identidade (D-29 a, motivos em `clubes_mya.py`):
     - mesmo clube: Shan United = Kanbawza; Yangon United = Air Bagan; Finance and Revenue = Customs; Ayeyawady = Delta United; Hantharwady = Okkthar; Rakhine = Rakhapura; Chinland = GFA; Sagaing = Mahar United; Dagon Star = Dagon; City Yangon = Horizon; YCDC = Municipal; MAPT = Ministry of Communications, Posts and Telegraphs; Myanmar Railways = MRT.
     - à parte: Myawady, Tatmadaw e Mawyawadi; Banner e MRT.
   - Do agente, de edição:
     - 2002/03 sem os 2 jogos do "Infantry", que não está na tabela;
     - 2004/05 sem os jogos de 2004 ("probably not part of season").
   - A confirmar: Myawady x Tatmadaw x Mawyawadi; Banner x MRT.
6. **Não deu:**
   - tabelas e jogos da Premier League antiga: 7 edições só com o campeão ou os participantes, e 2002/03 a 2004/05 parciais. A imprensa birmanesa ou a MFF resolveriam;
   - o mando de 2009/10 (20 pares) e de 2010 (12 pares): o themnl.com arquivado resolveria;
   - autores de 2009/10 a 2012 e de 2015 (a Wikipédia de 2015 quase não tem).
7. **Onde a revisão deve olhar primeiro:**
   - 2008/09: a classificação parcial e o Air Bagan [-3?] da tabela de março;
   - 2007/08: a tabela incoerente;
   - os mandos repetidos de 2009/10 e 2010;
   - 2016-08-13, Ayeyawady United 3-1 Zeyar Shwe Myay: a RSSSF dá 3-1; o ogol e a Wikipédia dão 2-1. Ficou a RSSSF, que fecha a tabela dela;
   - a correção de 2014 (Magwe 1-0 GFA, rodada 20);
   - a identidade do Myawady e do Banner;
   - os nomes com "(Mianmar)".
8. **Próximo:** Mongólia (`mng-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `mng-1` (Campeonato Mongol) — 23/12/2026

1. **Feito.** Campeonato Mongol (`mng-1`, MNG, AFC): 58 edições (1955 a 2025/26), 1.725 jogos, 57 clubes, 195 gols com autor (184 de 184 em 2003), sem cartões.
   - 1955 a 1995 (27): só o campeão, com o pódio em 1970, 1974, 1985, 1987 e 1989 e as finais de 1987 e 1989.
   - 1996 e 1998 a 2002: só o pódio.
   - 1997 e 2003 em diante: tabela e jogos (2004 e 2005 só o mata-mata).
   - Fontes: RSSSF (`tablesm/`), ogol (`liga-mongolia`, de 2011 a 2025/26, menos 2016) e Wikipédia em inglês (temporadas e clubes).
2. **Commit:** f8b16502 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `mng-1: 58 edições, 1725 jogos, 57 clubes novos -> OK`.
4. **Ao agente 1 (banco e painel):**
   - País novo: MNG (Mongólia), para a bandeira.
   - Muitas edições só com o campeão ou o pódio: a classificação vem sem números.
   - 2006 sem campeão: o 1º da classificação é o vencedor da final, com a nota.
   - 2010: um jogo sem placar e sem resultado especial (só o vencedor; a tabela conta a vitória).
   - Jogos sem data em 1997, 2003, 2006 e em alguns outros.
   - 2019 e 2025/26: fase regular e depois os grupos do título e de baixo, com os pontos levados.
5. **Decisões.**
   - Do Guilherme: opção A; 2006 sem campeão; a transição de 2026 fora; 1986, 1991, 1992 e 1993 fora.
   - Do agente:
     - identidade pela D-29 a (`clubes_mng.py`): Erchim = Khaan Khuns-Erchim; Ulaanbaataryn Unaganuud = Ulaanbaatar University/DS/IS; Ulaanbaatar City é clube novo; Khuch = "Strength";
     - a confirmar: Darkhan (1968 e 2005/06), Zamchin (1978 e 2006) e Udriin Od = Ordiin-Od;
     - o pódio e as finais antigas entram;
     - o mando dos pares repetidos sai da matriz da Wikipédia onde ela bate (1997 e 2007);
     - a casa 8:1 de 1997 virou 8:0, com prova.
6. **Não deu.**
   - Tabelas de 1955 a 1996 e de 1998 a 2002; a fase regular de 2004 e 2005.
   - Datas de 1997, 2003 e 2006; o mando de 1997, 2003 e 2008.
   - Os ±3 pontos de 2008, sem motivo.
   - Cartões, e quase todos os autores fora de 2003.
   - Fontes que poderiam resolver: o arquivo da MFF, a Wikipédia em mongol, os jornais da época e a fonte tcheca da RSSSF (mujweb.cz/maramara).
7. **Onde a revisão deve olhar primeiro.**
   - A identidade dos clubes antigos e das grafias variantes (Darkhan, Zamchin, Udriin Od).
   - 1997: a tabela de confrontos sem mando e o HET nas semifinais.
   - Os ±3 pontos de 2008.
   - O jogo "lt" de 2010.
   - O ogol de 2023/24: Khangarid 3-0 Bavarians na RSSSF e 11-0 no ogol.
   - Os 2 jogos do UB United no mesmo dia em 2007.
8. **Próximo:** Butão (`bhu-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `bhu-1` (Campeonato Butanês) — 23/12/2026

1. **Feito.**
   - Campeonato Butanês (`bhu-1`, país BHU, novo; AFC): 32 edições, 1.077 jogos e 49 clubes, todos novos.
   - O que entra: a A-Division de Thimphu (1986 e de 1996 a 2011) e a liga nacional (2012/13 a 2026).
   - Gols com autor: 31 (o mata-mata de 2001 e o RIHS 0-20 Transport United de 2007). Sem cartões. Artilheiro em 8 edições (RSSSF e Wikipédia).
   - Fontes:
     - RSSSF: a base, com tabelas e jogos com data;
     - ogol: conferência;
     - Wikipédia: tabelas, vices, artilheiros e artigos dos clubes.
   - Títulos: Druk Pol 7, Paro FC 7, Transport United 6, Yeedzin 4, Druk Stars 2, Thimphu City 2, Tensung, Ugyen Academy, Druk United e FC Tertons 1.
2. **Commit:** 264383a9 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `bhu-1: 32 edições, 1077 jogos, 49 clubes novos -> OK`. Varredura com 44 avisos, todos esperados:
   - 38 "mesmo mando repetido": 2009 e 2010, todos os jogos em Thimphu;
   - 5 de classificação parcial: 2003, 2005, 2006, 2008 e 2011;
   - 1 "pontos fora de ordem": 2001, pelo mata-mata.
4. **Ao agente 1 (banco e painel):**
   - país novo BHU (Butão, AFC): baixar a bandeira;
   - 2001 em fases: grupos A e B, semifinais, disputa do 3º lugar e final;
   - 2013 tem duas edições: "2012/13" e "2013";
   - a 2022 vai até janeiro de 2023 (`ano_fim` 2023);
   - 8 edições sem jogos: 7 só com o campeão (o carregador põe o campeão em 1º) e 2011 só com a ordem;
   - 2006 com jogos e só o campeão na classificação; 2008 com 3 linhas e `num_clubes` 8;
   - 1986 sem datas;
   - artilheiros sem clube em 6 edições (Wikipédia).
5. **Decisões:**
   - Do Guilherme, no escopo A de 23/12:
     - Druk Pol campeão em 1996 e 2000;
     - 1987 a 1995 sem edição;
     - 2001 pela Super League;
     - ficam fora a A-Division de 2012, a Thimphu League de 2013 a 2018 e a Super League de 2019 e 2020;
     - 2026 entra.
   - Do agente:
     - 2002 só com o campeão: a A-Division era a classificação para a Super League, como a fase de Thimphu de 2001; os 6 resultados ficam na observação;
     - identidade pela D-29 a: Druk Pol = Royal Bhutan Police; Tensung = Royal Bhutan Army; Thimphu City = Zimdra; Drukpa = Namlha; Phuentsholing City = Phuentsholing FC; Druk United de 2003 = o de 2014;
     - clubes à parte: Paro FC (2001), Thimphu FC (2001), Samtse FC (2001), Thimphu FC (2026) e Phuentsholing United;
     - o mando do Thimphu City x Druk Pol de 03/11/2013 pelo ogol.
   - A confirmar: Tensung = RBA, Phuentsholing City, Samtse 2024 e Druk United.
6. **Não deu:**
   - 1996 a 2008 quase sem dados (só o campeão ou tabelas parciais);
   - o mando de 1986, 2009 e 2010;
   - os autores e os cartões de 2009 a 2026;
   - o ogol de 2014 (não há edição) e o de 2017 a 2021, incompleto.
   O arquivo da Kuensel, o diretório da BFF e as fichas do soccerway resolveriam.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade "a confirmar" (sobretudo Tensung = Royal Bhutan Army e os clubes "(2001)");
   - 2002 fora da Super League;
   - as tabelas da Wikipédia de 2013, 2015 e 2016, que não batem com a RSSSF (a RSSSF fecha com os jogos);
   - o Paro United x Druk United de 03/06/2016, um mês antes da 1ª rodada;
   - 1986: os jogos tirados da tabela de confrontos.
8. **Próximo:** Coreia do Norte (`prk-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `prk-1` (Campeonato Norte-Coreano) — 23/12/2026

1. **Feito:** Campeonato Norte-Coreano (`prk-1`), 41 edições, de 1985 a 2025/26.
   - Números: 417 jogos, 23 clubes (todos novos, país novo PRK), 18 gols com autor, sem cartões.
   - Jogos: 2013 (38), 2017/18 (156), 2018/19 (152), 2019/20 (35), 2012 (33, pela Wikipédia) e 2007 (3).
   - Fontes: RSSSF (`tablesn/`, 24 páginas e a lista de campeões); Wikipédia em inglês (liga, temporadas e clubes); ogol (id 3037, só os campeões).
   - Títulos: April 25 22, Kigwancha 6, Pyongyang City 5, Amnokgang 3, Ryomyong 2, Chadongcha 1, Hwaebul 1.
2. **Commit:** 27fbda50 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `prk-1: 41 edições, 417 jogos, 23 clubes novos -> OK`. Varredura: 13 'na classificação sem jogar', 3 'fase sem jogos', 1 'pontos fora de ordem' e 1 'autor suspeito', todos esperados (edições só com pódio ou tabela; ordem do mata-mata em 2012; falso positivo no nome "Sung Chol-min").
4. **Ao agente 1:**
   - carregar o pacote;
   - país novo PRK (Coreia do Norte, AFC; baixar a bandeira);
   - 35 das 41 edições não têm jogos: 26 só com o campeão e o resto com o pódio ou a tabela. A classificação dessas tem só posição e clube (às vezes os números do campeão);
   - 2019/20 sem campeão (abandonada);
   - em 2017/18 a maioria dos jogos não tem data (a RSSSF só dá os dois dias do fim de semana; vai na observação).
5. **Decisões:**
   - do Guilherme, aplicadas: 2020/21 sem edição, 2017 entra, 1984 fora, 2007 Pyongyang City, 2014 Hwaebul, 2019/20 sem campeão;
   - do agente: identidade pela D-29 a (`clubes_prk.py`):
     - April 25 = Central Sports Training School SC;
     - Pyongyang City = Pyongyang Club = Pyongyang SC;
     - Kyonggongopsong = Ministry of Light Industry;
     - Kigwancha = Locomotive;
     - Chadongcha = Chandongcha, o campeão de 1989 (a confirmar);
     - Sobaeksu, Ryomyong e Jebi separados do April 25;
   - também do agente:
     - o mando e 10 jogos de 2017/18 pela matriz da Wikipédia;
     - jogos sem placar fora;
     - o pódio de 2021/22 e de 2022/23 pelas páginas da temporada (a lista troca o 3º);
     - os jogos soltos de 2014, 2016, 2010 e dos anos recentes fora;
     - artilheiros pela Wikipédia.
6. **Não deu:**
   - 2013: faltam 7 dos 45 jogos;
   - 2014 e 2016 sem jogos;
   - 26 edições só com o campeão;
   - as datas exatas de 2017/18 e o placar do Sobaeksu x Ryomyong (0-1 na RSSSF, 0-2 na Wikipédia).
   Os boletins da KCNA e do Pyongyang Times (KCNA Watch, Naenara arquivado) resolveriam quase tudo.
7. **Onde a revisão deve olhar primeiro:**
   - 2017/18: os 15 mandos virados pela matriz e a tabela que não fecha (Kigwancha, Wolmido, Sobaeksu, 1 gol cada; `TABELA_RSSSF`);
   - a identidade Chadongcha = Chandongcha (1989);
   - 2012 só pela Wikipédia (os gols pró do Maebong e do Rimyongsu na tabela do grupo);
   - 2013, com o pódio da "Top Final Table" em cima da tabela parcial.
8. **Próximo:** Maldivas (`mdv-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `mdv-1` (Campeonato Maldivo) — 23/12/2026

1. **Feito:** Campeonato Maldívio (`mdv-1`), com 24 edições:
   - Dhivehi League de 2000 a 2014 e Dhivehi Premier League de 2015 a 2025/26;
   - 1.411 jogos, 38 clubes (todos MDV), 1.772 gols com autor e 30 cartões;
   - fontes: RSSSF, ogol (2017 em diante) e Wikipédia em inglês (temporadas, caixas de jogo e clubes);
   - 2000 com os 22 jogos conhecidos (dados incompletos); 2025/26 pelo ogol, conferido com a tabela de confrontos da RSSSF.
2. **Commit:** c2d2801a (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `mdv-1: 24 edições, 1411 jogos, 38 clubes novos -> OK`.
4. **Ao agente 1:**
   - **país novo MDV (Maldivas, AFC): baixar a bandeira**;
   - fases novas: "Segunda fase" (2002 a 2008) e "Fase do título" (2011 a 2014 e 2019/20), com os pontos levados. A classificação final junta a tabela da 2ª fase e os outros clubes pela 1ª fase (a observação marca quem não passou);
   - cartões só das caixas da Wikipédia; 23 jogos dados (`awd`), 8 deles sem data (2023, "not played");
   - o mando é só a designação (todos os jogos no Estádio Nacional, em Malé): o painel não deve tratar como "jogos em casa".
5. **Decisões:**
   - escopo do Guilherme (opção A): campeão pela RSSSF; de 2000 a 2008 o vencedor do playoff nacional vai na observação; 2000 com a nota de dados incompletos; repescagem fora;
   - do agente: 2005 e 2006 também em duas fases (o mesmo formato de 2002 a 2004); 2018 numa fase só; 2025/26 pelo ogol, com 4 correções com prova; 2015 com as datas das rodadas 3 a 6 pelas caixas da Wikipédia;
   - identidade pela D-29 a: VB Addu FC = VB Sports = IFC = New Lagoons; Foakaidhoo FC = Foakaidhoo EJ/ZJ; Mahibadhoo SC ≠ Mahibadhoo ZJ; United Victory ≠ Victory Sports Club;
   - a confirmar: Thoddoo FC = Kalhaidhoo ZJ (renomeado, mas em outra ilha); Mahibadhoo ZG = ZJ; GDH. Thinadhoo ≠ Thinadhoo ZC.
6. **Não deu:**
   - autores de 2000, 2005, 2006, 2010 a 2014, 2016, 2018 a 2022 (resolveriam os relatórios do Sun Online, do Maldives Soccer e do adhadhu.com, ligados nas caixas);
   - o resto dos jogos de 2000;
   - uma segunda fonte para os placares de antes de 2017.
7. **Onde a revisão deve olhar primeiro:**
   - a identidade Thoddoo/Kalhaidhoo e Mahibadhoo;
   - as diferenças deixadas com a RSSSF (Victory em 2014, as 4 caixas de 2018, Eagles x Maziya em 2023);
   - as datas de 2015 vindas das caixas;
   - os 4 jogos corrigidos do ogol em 2025/26;
   - a classificação das edições de duas fases.
8. **Próximo:** o lote 4 (Palestina, Brunei, Laos, Macau, Afeganistão, Nepal, Timor-Leste), com os escopos antes (pesquisa em andamento).

## Recado de fim de coleta — `ple-1` (Campeonato Palestino) — 23/12/2026

1. **Feito:** `ple-1`, Campeonato Palestino (a liga da Cisjordânia, a West Bank Premier League, que dá a vaga na AFC). São 26 edições, de 1976/77 a 2023/24, com 1.902 jogos e 35 clubes. Não há gols com autor nem cartões: nenhuma fonte tem.
   - Jogos: 2005/06 (68, das 7 rodadas), 2008/09 (232, com o desempate pelo 10º lugar), 2009/10 e de 2012/13 a 2022/23 (132 cada) e 2023/24 (18, até o abandono).
   - Só a tabela: 2010/11 e 2011/12.
   - Só o campeão ou os primeiros: 1976/77, 1979, 1980, 1981/82, 1984, 1985/86, 1986/87, 1997 e 2006/07.
   - Fontes: RSSSF (base), ogol (confere 2014/15 e de 2017/18 a 2023/24) e Wikipédia (tabelas e clubes).
   - **País novo: PLE (Palestina, AFC). Precisa da bandeira.**
2. **Commit:** ac6cfb3b (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `ple-1: 26 edições, 1902 jogos, 35 clubes novos -> OK`. Varredura: `Counter({'na classificação sem jogar': 11, 'fase sem jogos': 2, 'mesmo mando repetido na fase': 1})`. Os três tipos são esperados (edições sem jogos, temporadas só com a tabela e o mando de 2009/10 sem outra fonte).
4. **Ao agente 1 (banco e painel):**
   - carregar `ple-1` e baixar a bandeira de PLE;
   - três edições sem campeão: 1986/87, 2005/06 e 2023/24. A classificação delas é a tabela da parada;
   - 10 edições sem jogos, com classificação sem números: em 1976/77 só os pontos; em 1984 e 1985/86 só os 3 primeiros, com `num_clubes` vazio;
   - 2008/09 tem uma fase "Desempate do 10º lugar" (mata_mata, jogo único);
   - gols e cartões vazios;
   - os clubes de Jerusalém Oriental entram com PLE.
5. **Decisões:**
   - Do Guilherme (23/12), aplicadas: opção A; Gaza fora; 2005/06, 1986/87 e 2023/24 sem campeão; a RSSSF nas divergências da Wikipédia; os rótulos da RSSSF; fora o Palestine Championship, o Mandato, as copas, a 2ª divisão e a 2026/27.
   - Do agente: as edições antigas só com o que a página tem; o desempate de 2008/09 em fase própria; anulados fora e o jogo de novo dentro; W.O. da RSSSF sobre o placar de campo do ogol; 3 placares do ogol divergentes, com a RSSSF mantida (`OGOL_DIVERGE`).
   - Identidade pela D-29 a, em `clubes_ple.py`: Shabab Al-Dhahiriya = Al-Thahriyeh; Taraji Wadi Al-Nes = Wadi Al-Neiss; Mosaset Al-Bireh = Al-Bireh = Mu'assassat al-Bireh; Duwwara = Shabab Dura; Markaz Tulkarm ≠ Thaqafi Tulkarm.
   - Esperam confirmação: o Silwan (fundação de 1992 x título de 1976/77), o Al-Bireh Group, o Shabab Azzaririya e o "Al-Islam" de 2005/06 como Islami Bethlehem.
6. **Não deu:**
   - o fim de 2005/06 (kooora ou federação);
   - os jogos de 2010/11 e 2011/12 (kooora ou goalzz);
   - as tabelas completas de 1976/77 a 1997 ([Kha 13] ou a imprensa da época);
   - autores e cartões (kooora, nas temporadas recentes);
   - o mando do Jabal Al-Mukaber x Hilal Al-Quds de 2009/10.
7. **Onde a revisão deve olhar primeiro:**
   - 2018/19: o W.O. Markaz Balata x Thaqafi Tulkarm decide o título; o ogol erra o campeão;
   - os 3 casos de `OGOL_DIVERGE`;
   - as identidades a confirmar (Silwan, Al-Bireh Group, Shabab Azzaririya, Al-Islam);
   - o nome "Mosaset Al-Bireh" (a Wikipédia usa também "Shabab Al-Bireh" e "Al-Bireh Institute");
   - 2011/12, a tabela da RSSSF x a da Wikipédia.
8. **Próximo:** Brunei (`bru-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `bru-1` (Campeonato Bruneano) — 23/12/2026

1. **Feito:** Campeonato Bruneano (`bru-1`), 24 edições de 1984 a 2025/26 (opção A, a lista de campeões da RSSSF inteira).
   - 6 só com o campeão: o playoff dos campeões distritais, de 1984 a 1993.
   - 2 em fases: 2002 e 2003.
   - 16 com tabela e todos os jogos, de 2004 a 2025/26. Três são abandonadas, sem campeão: 2011, 2020 e 2021.
   - Números: 1.396 jogos, 43 clubes (42 novos; o DPMM é o 8796 do banco), 701 gols com autor (2007/08 e 2009/10), sem cartões.
   - Fontes: RSSSF (a base); ogol e Wikipédia na conferência; a tabela da Pelita Brunei, pela Wikipédia, na 2ª fase de 2002.
2. **Commit:** 696ad3e7 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `bru-1: 24 edições, 1396 jogos, 42 clubes novos -> OK`. Varredura: 32 "autor suspeito" (o "Abd" dos nomes malaios), 10 "mesmo mando repetido" (a lista da RSSSF) e 2 "pontos fora de ordem" (classificação por fase em 2002 e 2003). Todos esperados.
4. **Ao agente 1:**
   - País BRU já existe; nenhum país novo.
   - Carregar o pacote. O DPMM deve juntar com o clube 8796.
   - Formatos especiais:
     - 6 edições sem classificação, só com o campeão;
     - 3 edições sem campeão;
     - 2002 e 2003 com "Primeira fase" (grupos) e "Segunda fase";
     - jogos com data incerta (a nota fica na observação);
     - sem estádio, público e cartões.
5. **Decisões:**
   - Do Guilherme (23/12): rótulos da RSSSF (1984, 1985/86); seletiva de 2011/12 fora; 2011, 2020 e 2021 sem campeão; 2009/10 conta; Brunei Muara e "Kuala Belait (1988)" como clubes próprios.
   - Do agente (D-29 a):
     - MS ABDB = Army/Armed Forces; MS PPDB = Police Forces;
     - IKLS-MB5 = IKLS; BSRC = Brunei Shell;
     - DPMM II (time B) à parte; Persatuan AKSE ≠ AKSE Bersatu;
     - Najip I-Team ≠ Bakes (compra de 2018; a confirmar);
     - Kasuka de 2002-2008 = o de agora (a confirmar);
     - anulados de quem desistiu fora (DPMM 2005/06, Kasuka 2007/08, Majra 2014);
     - 2002 com a tabela da Pelita Brunei nos 8 primeiros.
6. **Não deu:**
   - 2002 incompleta: faltam 9 dos 56 jogos da 1ª fase e 9 dos 28 da 2ª. A fonte seria a Pelita Brunei de 2002.
   - 1984 a 1993 só com o campeão (resolveria um arquivo de jornal).
   - Autores só em 2007/08 e 2009/10.
   - Mando desconhecido em 10 pares.
7. **Onde a revisão deve olhar primeiro:**
   - 2002: classificação misturando a 2ª fase (Pelita Brunei) com as tabelas parciais dos grupos.
   - Identidades a confirmar: Najip/Bakes e Kasuka.
   - 2018/19: Kota Ranger x MS ABDB abandonado; a Wikipédia conta como vitória do Kota Ranger.
   - 2025/26: ogol com 6 placares errados; vale a RSSSF, conferida com a matriz da Wikipédia.
   - Os autores de 2007/08 e 2009/10: grafias diferentes do mesmo jogador, como "Aleshahfezan/Aleshahnezan".
8. **Próximo:** Laos (`lao-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `lao-1` (Campeonato Laosiano) — 23/12/2026

1. **Feito.**
   - O Campeonato Laosiano (`lao-1`), com 34 edições, de 1990 a 2025/26: a lista de campeões da RSSSF inteira (L-League, Lao League, Lao Premier League e Lao League 1).
   - 1.213 jogos, 56 clubes (todos de Laos; país novo: **LAO**, Laos, AFC) e 14 gols com autor (3 jogos de 2003 e 1 de 2010). Não há cartões.
   - Fontes: RSSSF (28 páginas de temporada e a lista de campeões), ogol (10 edições com jogos) e Wikipédia em inglês (temporadas e clubes).
   - O que há em cada período:
     - só o campeão: 1990 a 1998 e 2000 (1991 e 2000 com o vice; 1993, 1995 e 1997 com o co-campeão);
     - o pódio e a final: 2001;
     - o campeão e jogos soltos: 2002, 2003, 2005/06, 2006/07 e 2008;
     - dados parciais: 2010 (a ordem final), 2011 (a tabela sem os gols) e 2012 (a tabela e 8 jogos);
     - tudo: 2004, 2005 e de 2013 a 2025/26 (2021 abandonada, sem campeão).
2. **Commit:** 833110ad (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `lao-1: 34 edições, 1213 jogos, 56 clubes novos -> OK`.
4. **Ao agente 1 (banco e painel):**
   - País novo LAO: baixar a bandeira.
   - Usa a coluna `co_campeao` (D-07) em 1993 (Savannakhet Province), 1995 (Pakse) e 1997 (Sayaboury Province). O co-campeão fica em 2º na classificação, sem a situação "campeao".
   - 2021 não tem campeão.
   - Há 11 edições sem nenhum jogo e 5 só com o campeão e jogos soltos: a classificação tem 1 ou 2 linhas sem números.
   - `num_clubes` vem vazio nas edições sem tabela, menos em 2003 (8), 2005/06 (12), 2006/07 (10) e 2008 (10).
   - 2001 tem só a fase "Final".
   - Nada de formato novo.
5. **Decisões.**
   - Do Guilherme (23/12): D-07 em 1993, 1995 e 1997; 1999 sem edição; 1998 e 2000 com nota; a identidade do item (4); os rótulos 2005/06, 2006/07 e 2008.
   - Do agente, à espera do Guilherme: **Vientiane FC = Vientiane Capital**, ao contrário do escopo, que os separava. A RSSSF usa os dois nomes para o mesmo clube em 2011, e a Wikipédia tem um só artigo, o "Vientiane Capital F.C.", com os títulos de 2005 e 2006. O Vientiane Municipality ficou à parte, como decidido.
   - Do agente, ainda a confirmar:
     - CSC Champa à parte do SHB Vientiane;
     - Savannakhet FC (2025/26) à parte do Savan United;
     - Luang Prabang FC à parte do Luang Prabang United;
     - Education Team à parte do Education Ministry.
   - Do agente, de nomes: sem patrocinador (FC Chanthabouly, Viengchanh, Master 7).
   - Do agente, de edição: 2001 é a National Club Championship.
6. **Não deu:**
   - tabelas e jogos de 1990 a 2003 (só os campeões);
   - os jogos que faltam de 2002 a 2012;
   - o mando de 37 pares de 2004, 2005, 2008, 2014 e 2015;
   - autores e cartões.
   Fontes que resolveriam: o Vientiane Times, os blogs citados pela RSSSF (Lao Football Fanclub, Kanlagna FC), a LFF e o soccerway.
7. **Onde a revisão deve olhar primeiro:**
   - `clubes_lao.py`: Vientiane FC/Capital/Municipality, SHB x CSC Champa, os três "Savannakhet" (o ogol usa o mesmo código para clubes diferentes) e os dois Luang Prabang;
   - as edições de 1993, 1995 e 1997 (D-07) e a de 2001 (pódio);
   - os 37 pares de mando repetido;
   - as diferenças com o ogol em 2013, 2014 e 2024/25 (`explicacoes.TABELA_RSSSF`);
   - a correção da data da 14ª rodada de 2023.
8. **Próximo:** Macau (`mac-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `mac-1` (Campeonato Macaense) — 23/12/2026

1. **Feito:** Campeonato Macaense (`mac-1`), 42 edições, de 1984/85 a 2026, das quais 2020 é não oficial.
   - 1.847 jogos, 44 clubes, 692 gols com autor, 0 cartões.
   - De 1984/85 a 1998/99, só o campeão (15 edições).
   - De 1999/00 a 2003/04, a tabela e os jogos que houver.
   - De 2005 a 2026, todos os jogos.
   - Fontes: RSSSF (`tablesm/`, Hans Schöggl), ogol (id 940, de 2007/08 em diante) e Wikipédia em inglês (temporadas de 2009 a 2024, matrizes, caixas de 2014 a 2018) e em português (vices).
   - Relatório: `docs/coleta/mac-1.md`.
2. **Commit:** 04914df9 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `mac-1: 42 edições, 1847 jogos, 44 clubes novos -> OK`.
4. **Ao agente 1:**
   - **País novo: MAC (Macau, AFC)**, que precisa de bandeira.
   - 2020 tem `oficial` = "não", como o TSC 2016 da Indonésia.
   - 2024 e 2025 têm duas fases: "Fase regular" (liga) e "Fase final" (grupos, 2: "Grupo do título" e "Grupo do rebaixamento"). A classificação junta os dois grupos, por isso os pontos ficam fora de ordem entre o 5º e o 6º.
   - 2003/04 não tem `classificacao_final`: o carregador põe o campeão e o vice da edição.
   - 2002/03 tem só os 2 primeiros na classificação.
   - Há 27 jogos sem placar: os W.O. de 2006 (com "awd") e os resultados "lt/bt/drw" de 2001/02 a 2003/04 (vencedor na observação).
   - A coluna `cartoes` está vazia.
5. **Decisões:**
   - Do Guilherme: opção A; fora os campeões de antes de 1984; 2020 não oficial; o ano único no rótulo (a `macao09.html` é a 2009); 1993/94 com o Negro Rubro.
   - Do agente, identidade pela regra D-29 a: Must IPO = Chao Pak Kei; Ka I = Windsor Arch / Tak Chun Ka I; Serviços de Alfândega = Polícia Marítima e Fiscal; Artilheiros = Pau Peng; "de Macau" nos nomes portugueses (Benfica, Sporting, FC Porto).
   - A confirmar: as seleções de base de 2006 a 2011 e o MFA Development como um clube só, o "MFA Development".
   - Correções com prova: o ogol de 2022 trocava Benfica e CFB Macau; o mando dos 2 Benfica x Must IPO de 2024; a data da 10ª rodada de 2016; uma linha de autores partida em 2007/08.
6. **Não deu:**
   - tabelas e jogos de 1984/85 a 1998/99;
   - os jogos que faltam de 2001/02 a 2003/04 e a tabela final de 2003/04 (vice pela Wikipédia em português);
   - autores fora de 2007/08, 2009, parte de 2011 e 2014 a 2016; nenhum cartão.
   - Quem resolveria: os PDFs de jogo da AFM (macaufa.com), a partir de 2014, e a imprensa de Macau, para os anos antigos.
7. **Onde a revisão deve olhar primeiro:**
   - o MFA Development como clube único;
   - 2003/04 sem classificação final;
   - os 9 pontos do Sporting em 2024 (3-3-11 dá 12) e os 20 da Polícia em 2000/01;
   - o gol a mais da tabela de 2006;
   - o mando corrigido de 2024;
   - 2010, com o Ka I 3-0 Kuan Tai dado (originally 1-1), que a Wikipédia conta 1-1.
8. **Próximo:** Afeganistão (`afg-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `afg-1` (Campeonato Afegão) — 23/12/2026

1. **Feito:** Campeonato Afegão (`afg-1`), com 37 edições:
   - a liga da cidade de Cabul (22 edições, de 1946 a 2011): só o campeão em 18; o pódio em 1984; a tabela de 2007 sem jogos; 3 jogos em 2006 e 2010;
   - a Afghan Premier League (2012 a 2020): grupos e mata-mata, todos os jogos;
   - a Afghanistan Champions League (2021 a 2026): 2021 com 5 jogos; de 2022 a 2026 com a tabela e todos os jogos;
   - 481 jogos, 48 clubes (todos AFG), 221 gols com autor (caixas da Wikipédia e RSSSF), sem cartões;
   - fontes: RSSSF, ogol (2012 a 2020 e 2022) e Wikipédia em inglês (temporadas, caixas de jogo, matriz de 2024/25 e clubes).
2. **Commit:** a669f0df (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `afg-1: 37 edições, 481 jogos, 48 clubes novos -> OK`.
4. **Ao agente 1:**
   - **país novo AFG (Afeganistão, AFC): baixar a bandeira**;
   - 20 edições sem jogos (a liga de Cabul quase toda), só com o campeão (e o pódio em 1984; a tabela em 2007, sem fase);
   - fases da APL: "Primeira fase" (Grupo 1/2 ou Grupo A/B), "Semifinais" (ida_volta de 2013 a 2017), "Disputa do 3º lugar" (até 2017) e "Final", com pênaltis em 2014 e 2015;
   - na APL a classificação final segue o mata-mata, com os números da fase de grupos (o 3º pode ter menos pontos que o 4º);
   - 2021 só tem campeão e vice na classificação;
   - todos os jogos da APL e da ACL de 2025 e 2026 em Cabul: o mandante é só a designação;
   - cache do ogol em `data/cache/ogol-afg-1/` (escudos).
5. **Decisões:**
   - do Guilherme (opção A):
     - a liga de Cabul conta, nos anos conhecidos;
     - 1997/98 com o Maiwand CSC; a pretensão do Pamir na observação;
     - sem edição nos anos desconhecidos, em 2008 e em 2023;
     - 2021 com o Istiqlal vice;
     - rótulos da RSSSF;
     - 2026 entra;
     - a liga de Cabul de 2012 em diante fora;
   - do agente:
     - os jogos anulados fora (2013: 1; 2024/25: os 9 do MGM Khadim, excluído);
     - o mando dos jogos de volta das semifinais de 2013 pelo ogol;
     - as posições 3 e 4 do grupo 1 de 2013 consertadas;
     - a classificação da APL pelo mata-mata;
     - artilheiros pelo quadro da Wikipédia;
   - identidade pela D-29 a (`clubes_afg.py`):
     - Feruzi = Kabul Bank FC;
     - Ordu de Cabul = Urdo;
     - Seramiasht = Red Crescent Society (2003) = Sarmiyasht;
     - Maiwand de Cabul = Maiwand CSC;
     - Sorkh Poshan = Sorkh Poshan Khafi;
     - Maiwand de Helmand = Esmat Laghmani;
     - Khadim = MGM Khadim; Wahidy = Jawanan Wahidy;
     - as franquias da APL separadas dos outros clubes;
   - a confirmar:
     - Shiva = Shiwa (1984);
     - Toofan Herat (= Sarrafan) ≠ Toofan Harirod;
     - Ariana Khost ≠ Ariana de Cabul.
6. **Não deu:**
   - a liga de Cabul quase sem dados: o Kabul New Times e a imprensa persa resolveriam parte;
   - a ACL de 2021 (só 5 placares): os relatórios da federação resolveriam;
   - os autores de 2013, 2016 a 2019, 2022 e de 2024/25 em diante: o site da APL arquivado e a Sofascore resolveriam;
   - uma segunda fonte para 2021 e de 2024 em diante (sem ogol; 2026 sem artigo na Wikipédia).
7. **Onde a revisão deve olhar primeiro:**
   - a classificação das edições da APL, que segue o mata-mata e depois os grupos;
   - os 2 mandos virados de 2013 (`JOGO_CORRIGE`);
   - as identidades a confirmar (Shiva/Shiwa, Toofan Herat/Toofan Harirod, Ariana Khost/Ariana de Cabul);
   - as diferenças com a Wikipédia deixadas com a RSSSF (2013, 2014, 2015, 2024/25, 2025; `TABELA_RSSSF`);
   - a exclusão do Khadim em 2024/25.
8. **Próximo:** Nepal (`nep-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `nep-1` (Campeonato Nepalês) — 23/12/2026

1. **Feito.**
   - Campeonato Nepalês (`nep-1`): a Martyr's Memorial A-Division League, a liga de Kathmandu, de 1954/55 a 2023.
   - 45 edições, 1.445 jogos, 34 clubes e 1.119 gols com autor (2000, 2003, 2004, 2010 e um jogo de 2005/06). Sem cartões.
   - Fontes: RSSSF (lista de campeões, páginas de temporada e lista de fundação), ogol (2018/19 em diante) e Wikipédia em inglês (liga, temporadas e clubes).
   - Relatório em `docs/coleta/nep-1.md`.
2. **Commit:** 9cc9eef7 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `nep-1: 45 edições, 1445 jogos, 34 clubes novos -> OK`.
4. **Ao agente 1 (banco e painel).**
   - Carregar `nep-1`. País novo: **NEP** (Nepal, AFC), que precisa da bandeira.
   - Casos especiais:
     - 29 edições só com o campeão, sem classificação;
     - 1981/82 com 2 linhas só com os pontos;
     - 1985 com a ordem dos 4 primeiros, sem números;
     - 1997 e 2011 com tabela e sem jogos;
     - em 2000, 66 jogos sem data, só com a rodada.
   - Fases "Primeira fase" e "Super League" (pontos levados) em 2004, 2012/13 e 2013/14. A classificação final é a Super League e depois os outros.
   - 2023: o Jawalakhel x Three Star de 10/06 fica com o placar de campo (0-1), sem resultado_especial, com a nota.
   - Hora só em 2023 (ogol).
5. **Decisões.**
   - Do Guilherme, aplicadas: 1974 do New Road Team; 2023 com a tabela do campo; NL e NSL fora.
   - Do agente (D-29 a, motivos no `clubes_nep.py`), a confirmar:
     - "Police Force" (1955/56, 1956/57) = Nepal Police Club, que fica com 5 títulos, como a Wikipédia (a RSSSF conta 2 + 3);
     - "Army XI" (1957/58) = Tribhuvan Army Club;
     - Annapurna Club separado do Ranipokhari;
     - Boudha FC de 2005/06 = o de 2011.
   - Também do agente: 2003 com o rótulo "2003", da liga de junho a agosto de 2003; a página da RSSSF diz 2003/04.
6. **Não deu.**
   - As tabelas de 1954/55 a 1998, que só têm o campeão (ANFA ou jornais nepaleses).
   - As datas de 2000.
   - Os autores de 2005/06 a 2023 (goalnepal.com ou as caixas da Wikipédia).
   - A causa dos pontos de 1997 que não fecham (Three Star e Friends).
   - O novo julgamento do caso de 2023 na ANFA.
7. **Onde a revisão deve olhar primeiro.**
   - A identidade da Police Force e do Army XI: muda a contagem de títulos.
   - 2023: o placar de campo e as diferenças do ogol (6 placares).
   - 1997: os pontos.
   - A ordem da Super League de 2012/13 (a RSSSF põe o Nepal Police em 8º; a classificação o põe em 7º, pelos pontos).
   - Os autores de 2000 e 2003 (vários formatos na mesma página).
8. **Próximo:** Timor-Leste (`tls-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `tls-1` (Campeonato Timorense) — 23/12/2026

1. **Feito:**
   - Primeira Divisão de Timor-Leste, 8 edições: 2016, 2017, 2018, 2019, 2021, 2023, 2025 e 2026.
   - 371 jogos, todos com data e rodada; 16 clubes, todos novos.
   - 52 gols com autor (os 52 de 2021); sem cartões.
   - Fontes: RSSSF (jogos e tabelas), ogol (as 8 temporadas completas, para conferir) e Wikipédia em inglês (tabelas, matrizes, artilheiros e artigos dos clubes).
2. **Commit:** a828b944 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `tls-1: 8 edições, 371 jogos, 16 clubes novos -> OK`. Varredura: 1 aviso esperado ("mesmo mando repetido na fase", 2017, Carsae x Cacusan), explicado.
4. **Ao agente 1:**
   - País novo TLS (Timor-Leste, AFC): falta a bandeira.
   - Carregar o pacote inteiro; formato padrão, só pontos corridos.
   - 2023: um jogo `awd` (Benfica Laulara 0-5 Karketu Dili) e `ajuste_pontos` -3 do Benfica Laulara.
   - Os clubes que desistiram antes de jogar (Boavista em 2021, Lalenok em 2023) não estão na classificação.
   - Colunas vazias: cartões e classificação por rodada; hora vazia; estádio só em 2016 e 2021.
5. **Decisões:**
   - Do Guilherme: opção A; a Faze Apuramentu fica fora e a edição se chama "2016"; a Copa FFTL fica fora (2020, 2022 e 2024 sem edição); a colônia fica fora.
   - Minhas, pela D-29 a:
     - Boavista Timor-Leste = Carsae (troca de nome em 2018);
     - Coração = Atlético Ultramar = Atlético Ultramar/Coração;
     - Benfica Laulara ≠ Sport Dili e Benfica;
     - os nomes "Benfica Laulara", "Académica de Dili", "Boavista Timor-Leste" e "Santa Cruz de Dili", para não repetir nomes do banco.
   - Também minhas:
     - jogo abandonado e completado noutro dia = um jogo, com o placar final;
     - 2025: o mando de DIT x Ponta Leste pelo ogol e pela Wikipédia, que concordam contra a RSSSF (regra do phi-1).
   - A confirmar: o mando de Carsae x Cacusan (01/07/2017) e o de Emmanuel x Aitana (27/06/2026); se o "Husen Costa" de 2021 é o Hasan Costa.
6. **Não deu:**
   - Autores de gol fora de 2021 e cartões: nenhuma fonte acessível. As súmulas da LFTL/FFTL ou o Facebook da liga poderiam resolver.
   - A temporada 2023 não tem artigo na Wikipédia: conferida só com o ogol.
   - Artilheiros só pela Wikipédia (em 2026, 8 gols na tabela e 7 no artigo da temporada).
7. **Onde a revisão deve olhar primeiro:**
   - 2025, o mando trocado de DIT 1-2 Ponta Leste (28/06);
   - 2017, o Carsae x Cacusan com o mesmo mando nos dois jogos;
   - 2016, a tabela da Wikipédia que diverge da RSSSF em Académica e Ponta Leste;
   - 2023, o W.O. e o -3 do Benfica Laulara;
   - os dois jogos completados (2019 e 2026), com a data do dia em que acabaram;
   - a identidade Carsae = Boavista e Ultramar = Coração.
8. **Próximo:** o lote 5, o último da fase 1 (Sri Lanka, Iêmen, Paquistão, Guam, Ilhas Marianas do Norte), escopos aprovados em 23/12, em coleta. Depois da fase 1, parar e esperar o Guilherme.

## Recado de fim de coleta — `sri-1` (Campeonato Cingalês) — 23/12/2026

1. **Feito.**
   - O pacote `data/coleta/sri-1/pacote/` (Campeonato Cingalês): 35 edições (1985 a 2021), 2.152 jogos, 50 clubes, 140 gols com autor, sem cartões.
   - Fontes: RSSSF (a fonte principal), ogol (2010/11, 2011/12, 2017/18, 2018/19 e 2021) e Wikipédia (tabelas, matrizes, caixas de jogo de 2021, lista de campeões e artilheiros).
   - Títulos: Saunders 12, Ratnam 5, Renown 4, Colombo FC 3; Negombo Youth, Blue Star e Defenders 2; Old Bens, Pettah United, Don Bosco, Blue Eagles e Solid 1.
2. **Commit:** c7c8569f (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `sri-1: 35 edições, 2152 jogos, 50 clubes novos -> OK`.
4. **Ao agente 1:**
   - País novo SRI (Sri Lanka, AFC): precisa da bandeira.
   - Carregar quando o Guilherme liberar.
   - Formatos e casos especiais:
     - 11 edições sem jogos: 9 só com o campeão, 1991 com o vice e 1985 só com a tabela;
     - 1996 tem só o campeão na classificação; 2002, só os dois primeiros;
     - edições em fases: 1988, 1989, 1997/98, 1998/99, 2007, 2008, 2009, 2013, 2015 e 2016/17;
     - jogos dados sem placar (resultado_especial "awd" e placar vazio): 1989 e 2003;
     - muitos jogos sem data nas edições antigas;
     - 2021 e 2002 terminam no ano seguinte (ano_fim 2022 e 2003).
5. **Decisões:**
   - Do Guilherme, em 23/12: opção A (35 edições); a Super League 2026 fora até acabar; rótulos civis em 2002, 2007, 2008, 2009 e 2021; 1988 Old Bens; o Champions of Champions fora.
   - Do agente, identidade pela D-29 a, com os motivos no `clubes_sri.py`:
     - Defenders = Army; Blue Eagles = Air Force; Navy Sea Hawks = Navy; Civil Security = Nandimithra; Matara City = Matara SC;
     - dois York SC (Colombo e Kandy);
     - a cidade entre parênteses nos nomes que já existem no banco.
   - Do agente, nas edições: jogo com data incerta fica sem a data; sem placar fica fora; os placares "[inferred]" da RSSSF entram, com a nota; os anulados ficam fora; em 2002 saem os repetidos e os contraditórios; em 2010/11 fica a segunda tabela.
   - A confirmar: o York de 1996 e a cidade do Sunny Mount e do Serendib.
6. **Não deu:**
   - as tabelas e os jogos dos anos antigos (1986 a 1997, 1999/00) e os jogos parciais de 1996 a 2003: jornais cingaleses ou o AFC Media Guide;
   - 2011/12: dois placares do ogol que não fecham a tabela;
   - os autores, que faltam quase sempre;
   - a Super League 2026, que entra quando acabar.
7. **Onde a revisão deve olhar primeiro:**
   - 2002 (os jogos repetidos e contraditórios tirados);
   - 2003 (a tabela parcial digitada, com o 10º ao 13º sem ordem);
   - 2011/12 (os jogos do ogol x a tabela da RSSSF);
   - 1989 (a tabela de confrontos sem mando e a semifinal dada);
   - o York SC de Colombo x Kandy;
   - o "Sri Lanka SC" do ogol como Air Force.
8. **Próximo:** Iêmen (`yem-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `yem-1` (Campeonato Iemenita) — 23/12/2026

1. **Feito:**
   - `yem-1` (Campeonato Iemenita, 1ª divisão): 26 edições, de 1990/91 a 2023/24 (25 campeões e 2014/15 sem campeão);
   - 2.524 jogos, 52 clubes (todos novos, país YEM), 862 gols com autor (2002/03, 2003/04 e 2005), sem cartões;
   - fontes: RSSSF (`tablesy/`, base de tudo), ogol (confere 1999/00, 2019/20, 2021 e 2023/24) e Wikipédia em inglês (lista de campeões, tabelas das temporadas, clubes).
   - Pacote em `data/coleta/yem-1/pacote/`; relatório em `docs/coleta/yem-1.md`.
2. **Commit:** ec9feac4 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `yem-1: 26 edições, 2524 jogos, 52 clubes novos -> OK`.
4. **Ao agente 1 (banco e painel):**
   - país novo YEM (Iêmen, AFC): baixar a bandeira;
   - formatos e fases:
     - edições só com a tabela, com 1 ou 2 jogos soltos sem data (1991/92 a 1997/98);
     - 2010/11 sem jogos;
     - temporadas de ano civil ("2002", "2005", "2006", "2007", "2013", "2021");
     - fases de grupos sem jogos (1990/91 e as duas de 2019/20);
     - a fase "Desempate do 1º lugar do grupo" (2019/20) e o "Desempate do 2º lugar" (2007/08);
   - jogos sem data, com o intervalo da rodada na observação: a maior parte de 1998/99 a 2003/04;
   - um gol contra com o jogador vazio (200304-0089).
5. **Decisões:**
   - do Guilherme (23/12): opção A; 2025/26 fora; 2019/20 oficial em duas fases; rótulos da RSSSF; anulados fora; desempate do título de 2011/12 em fase própria; Norte e Sul só na observação da competição;
   - do agente:
     - o Al-Taliya de Taiz, também excluído em 2023/24, teve os jogos anulados fora, pela mesma regra;
     - repescagens internas fora (1999/00, 2005, 2007, 2021);
     - o desempate do 2º lugar de 2007/08 em fase própria;
     - vice e 3º pela tabela nas edições de tabela única;
     - os resultados soltos entram, com nota;
     - identidade pela D-29 a: Al-Yarmuk Al-Rawda = Al-Yarmouk (Sanaa); Al-Tadamun Hadramaut = Al-Tadamon (Mukalla); Al-Ahli de Hodeida ≠ Al-Hilal de Hodeida;
     - a confirmar: Al-Samoon e Al-Salam de Al-Garfa.
6. **Não deu:**
   - a 2025/26 (suspensa), já baixada no ogol e na RSSSF;
   - os jogos das edições só com a tabela;
   - os 179 jogos sem placar de 1998/99, 2000/01 e 2002;
   - as datas das rodadas com só o intervalo;
   - o mando de 44 pares repetidos;
   - os autores fora de 2002/03 a 2005.
   O yemsport.com (fonte da RSSSF) e o kooora.com resolveriam.
7. **Onde a revisão deve olhar primeiro:**
   - 2002/03: 28 pares com o mesmo mandante e o Ahli H x Ahli S da 15ª rodada (0-1 na lista; a tabela fecha com 1-0);
   - 2005: a correção "Shabab H" = Al-Sha'ab Hadramaut;
   - 2019/20: a classificação, que mistura a fase final com 26 clubes da fase regional;
   - a identidade dos clubes "(Iêmen)", do Al-Samoon e do Al-Salam;
   - o ogol de 2023/24, com quatro jogos 0-0.
8. **Próximo:** Paquistão (`pak-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `pak-1` (Campeonato Paquistanês) — 23/12/2026

1. **Feito:** Campeonato Paquistanês (`pak-1`), opção A: as 62 edições da lista de campeões da RSSSF, em duas partes no mesmo pacote. Parte 1, a liga (2004 a 2021/22): 13 edições, 2.132 jogos. Parte 2, o National Football Championship (1948 a 2003): 49 edições, 278 jogos. Total: 62 edições, 2.410 jogos, 73 clubes (67 do Paquistão, 6 de Bangladesh), 2.489 gols com autor, sem cartões. Fontes: RSSSF (`tablesp/`), Wikipédia em inglês (28 artigos de temporada e os dos clubes), ogol (2018/19 e 2021/22).
2. **Commit:** e755b474 (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `pak-1: 62 edições, 2410 jogos, 73 clubes novos -> OK`. Nenhum nome repete o banco nem os outros pacotes.
4. **Ao agente 1:**
   - país novo PAK (Paquistão, AFC: bandeira); os 6 clubes de Bangladesh (East Pakistan, East Pakistan B, Dacca, Chittagong, Rajshahi e Khulna Division) usam BAN, que vem também no `paises.csv`;
   - rótulos novos: duas edições no mesmo ano com hífen ("1975-1", "1975-2", "1989-1", "1989-2", "1997-1", "1997-2"), como o arg-1 tem duas por ano;
   - 31 edições sem jogos (28 só com campeão e vice; 1992/93, 1993/94 e 2011 só com a tabela); 2021/22 sem campeão;
   - jogos sem placar: 2005 Afghan x Panther ("bt", só o vencedor) e 2000 Navy x HBL (semifinal dada ao HBL, `awd` sem placar);
   - num_clubes do campeonato nacional é o de clubes conhecidos.
5. **Decisões:** as do Guilherme aplicadas (PFF não reconhece 4: oficiais com nota; seleções como clubes com as cores juntas; BAN; 1948 Sindh Red; 2018/19 KRL; 2021/22 sem campeão). Do agente: o segundo time da mesma seleção no mesmo ano é "<seleção> B" (as "Green" de 1997 a 2003, East Pakistan Green 1957, Karachi Greens e Punjab Reds 1960, Karachi Whites 1961/62, Karachi Greens 1984); "Pakistan" na frente de Army, Navy, Air Force, Railways e Police; replay: vale o último jogo; estrutura do campeonato pelas fichas da Wikipédia conferidas pela RSSSF; 2004 completado pela matriz da Wikipédia. A confirmar: Karachi B de 1984.
6. **Não deu:** de 1948 a 1991 quase só campeão e vice (os jornais da época resolveriam); 1985, 1992/93, 1993/94 e 1994 sem jogos; 1997-1 e 1997-2 sem a fase de grupos; 2004 com 51 jogos sem data e 4 clubes sem fechar a tabela por 1 gol; 2005 sem um jogo; 2011 sem jogos; autores só até 2009 e nas fichas.
7. **Onde a revisão deve olhar primeiro:** 2004 (os 51 jogos da matriz e as duas correções `CORRIGE_RSSSF`); os segundos times "B" das seleções (`clubes_pak.SEGUNDO` e as "Green"); 1957 (NWFP x Bahawalpur com três jogos; a semifinal repetida depois da briga); 1984 (a final 0-2 da Wikipédia trocada pelo 1-0 da RSSSF); a ordem dos grupos de 1999 a 2001 trocada pela da RSSSF; 2018/19 (pares com o mesmo mando confirmados pelo ogol).
8. **Próximo:** Guam (`gum-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `gum-1` (Campeonato Guamês) — 23/12/2026

1. **Feito:**
   - Campeonato Guamês (`gum-1`, 1ª divisão de Guam), de 1990 a 2026.
   - 35 edições: 34 com campeão e 2019/20 abandonada, sem campeão.
   - 1.328 jogos, 59 clubes (país novo: **GUM**), 12 gols com autor (só as finais de 2017/18 e 2024), sem cartões.
   - Fontes: RSSSF (jogos e tabelas), ogol (só conferência) e Wikipédia en (campeões, artilheiros, tabelas e os artigos dos clubes).
   - O que há em cada período:
     - 1990 a 1997: só o campeão;
     - 1998 e 1999: o campeão e o vice;
     - 2000 a 2006: a Spring e a Fall com o que houver;
     - de 2007 em diante: todos os jogos.
2. **Commit:** 423e02bb (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `gum-1: 35 edições, 1328 jogos, 59 clubes novos -> OK`. Varredura: 293 "mesmo mando repetido" (turnos repetidos no mesmo campo), 5 "pontos fora de ordem" (classificação pelo playoff em 2024 e 2025) e 1 "na classificação sem jogar" (GKTV 2004, só resultados sem placar). Todos esperados.
4. **Ao agente 1 (banco e painel):**
   - Carregar o país novo GUM (bandeira de Guam).
   - De 2000 a 2006 a edição tem a Spring League e a Fall League como fases ("Spring League: fase regular", "Fall League: final"...), e 2000 tem a fase "Final geral".
   - Nessas edições a classificação_final não tem números (só a ordem e a observação), e o vice está vazio de 2001 a 2006.
   - 1998 e 1999 só têm o campeão e o vice, sem a classificação no pacote (o carregador põe os dois).
   - Em 2017/18 um jogo tem `resultado_especial` "awd" sem gols: a derrota por 0-3 dada aos dois clubes.
   - Muitos jogos de 2000 a 2006 ficam sem data.
5. **Decisões:**
   - Do Guilherme (23/12): (1) seleções de base como clubes, a U-18 campeã de 2004 e os "hors concours" de 2005 com placar e fora da tabela; (2) os jogos com placar e os W.O. com placar dado, as tabelas em tabelas_publicadas e o "quem ganhou" na observação; (3) Spring e Fall na mesma edição; (4) Rovers campeão de 2017/18; (5) o pré-temporada de 2022/23 fora; (6) a Fall Classic e a GFA Cup fora.
   - Do agente:
     - a classificação de 2000 a 2006 pela Fall e depois pela Spring, sem números;
     - o vice de 1998 e 1999 é o outro finalista;
     - os anulados de 2025 ficam fora;
     - fica a data da RSSSF, e a hora do ogol não entra.
   - Identidades pela D-29 a, com os motivos no `clubes_gum.py`: Shipyard = G-Force = Coors Light = Staywell Zoom; University of Guam = Tumon FC University of Guam; Strykers FC = Paintco = Bank of Guam; Southern Cobras = No Ka Oi; Anderson Bombers = Wild Bill's II.
   - **A confirmar:**
     - Tigers FC num clube só (2002-2006 e 2024);
     - University of Guam = Tumon FC University of Guam;
     - Anderson = Wild Bill's II;
     - a classificação de 2000 a 2006 sem os números e sem o vice.
6. **Não deu:**
   - As tabelas e os jogos de 1990 a 1999 (a RSSSF não tem as páginas).
   - Muitos placares de 2000 a 2006 (só "bt/lt/drw" na RSSSF).
   - Os autores, menos as duas finais.
   - O artilheiro de 2026.
   - O ogol não tem 2015/16, 2016/17 e 2019/20, e a de 2025 está incompleta.
   - Fontes que resolveriam: o Pacific Daily News e o site e os PDFs de estatísticas da GFA, no Web Archive.
7. **Onde a revisão deve olhar primeiro:**
   - A classificação de 2000 a 2006 (`parte2.classificacao`): ordem pela Fall e depois pela Spring.
   - As identidades a confirmar (Tigers FC, University of Guam e Tumon FC, Anderson e Wild Bill's II).
   - 2024: as três fases de grupos redistribuídas e o playoff do 5º ao 8º lugar.
   - 2016/17: a Wikipédia (Soccerway) difere da RSSSF num jogo.
8. **Próximo:** Ilhas Marianas do Norte (`nmi-1`), do mesmo lote (escopo aprovado em 23/12).

## Recado de fim de coleta — `nmi-1` (Campeonato Norte-Marianense) — 23/12/2026

1. **Feito:**
   - Campeonato Norte-Marianense (`nmi-1`), escopo aprovado em 23/12 (opção A): 33 edições, de 2006/07 a 2026. São 31 títulos e 2018 Fall e 2020 Spring, abandonados, sem campeão.
   - 703 jogos, 35 clubes, 77 gols com autor (51 deles em 2012 Fall, o resto em finais), sem cartões.
   - Fontes: RSSSF (jogos e tabelas), Wikipédia en (conferência, artilheiros, identidade) e ogol (só o campeão de cada ano).
   - Pacote em `data/coleta/nmi-1/pacote/`, relatório em `docs/coleta/nmi-1.md`.
2. **Commit:** 9505066b (no GitHub, 23/12), push pelo hash.
3. **Teste de carga:** `nmi-1: 33 edições, 703 jogos, 35 clubes novos -> OK`. A varredura só dá avisos esperados (ver o item 7).
4. **Ao agente 1:**
   - País novo: NMI (Ilhas Marianas do Norte), na AFC. Falta a bandeira.
   - O `painel/mapa.js` tem a unidade "MNP" com f ["MNP"] e "c":"OFC". Para casar com o banco, o f teria de levar "NMI" (como TWN leva ["TPE"]), e a confederação é a AFC (membro desde 2020).
   - As temporadas têm nome com espaço ("2012 Spring", "2012 Fall"), como o Belize ("2009 Apertura"). O id da partida é "2012-spring-0001".
   - Há jogos com `resultado_especial` vit_m, vit_v, emp, wo_m, wo_v e awd, todos sem gols, menos o awd.
   - 2011 não tem classificação: o carregador põe o campeão em 1º.
5. **Decisões:**
   - Do Guilherme: os nomes das edições; 2021 Fall com o CNMI U-18 (Teen Ayuyu) campeão e o All Blue da Wikipédia na observação; as seleções de base como clubes; Eleven Tiger = Matansa; o país NMI.
   - Minhas, pela D-29 a, com os motivos em `clubes_nmi.py`:
     - Latte = Tan Holdings (os 6 títulos ficam com o Latte);
     - Wild Bill's = Independents;
     - MP United = PTI Guardians/Pacific Telecom;
     - KFAS = Korean FA/FC Arirang/Korean Senior;
     - Paire = os times conjuntos Paire/Inter (2016) e Paire/Hawaiian Rock (2017);
     - The Old B Bank ≠ Okadaya;
     - Matansa de 2009 a 2019 = Matansa/Eleven Tiger.
   - Em 2011 a edição é a Division A; a Cup/Fall League fica de fora.
   - A classificação põe o campeão e o vice (o finalista) em cima e o resto na ordem da tabela.
   - A confirmar com o Guilherme:
     - qual torneio de 2011 é o título;
     - o Wild Bill's com esse nome ou como "Independents";
     - o Development Team 1 de 2025 = o de 2024/2026.
6. **Não deu:**
   - Jogos incompletos em 2010, 2011, 2013/14, 2016 Fall, 2021 Fall, 2022 Spring, 2023 Spring, 2023 Fall e 2024 Spring.
   - 2013 Spring e 2016 Spring só com a tabela.
   - O topo da classificação só em 2010, 2011, 2021 Fall e 2023 Fall.
   - Os artilheiros de 2016 e 2018 (sem dizer se Spring ou Fall) e o de 2007 (sem o número).
   - Fontes que resolveriam: NMIFA (nmifa.com, powerupsports), Saipan Tribune e Marianas Variety.
7. **Onde a revisão deve olhar primeiro:**
   - as classificações parciais: 2008 Spring (do 4º ao 6º sem números), 2008 Fall e 2023 Spring (pelo playoff) e 2023 Fall (o Kanoa em 2º pela Wikipédia);
   - 2016 Fall: a tabela conta resultados que a lista não tem;
   - 2025 Spring: o MP United x Development Team de 30/03, 2-0 na RSSSF e 2-1 na Wikipédia;
   - os 74 "mesmo mando repetido": a liga joga num campo só por vez;
   - a skunk rule (2021 em diante): o placar que conta e o de campo na observação;
   - os autores da final de 2021 Fall (o Sunjoon Tenorio pelo Tan Holdings, na ordem da RSSSF).
8. **Próximo:** a fase 1 da Ásia acaba aqui (a 1ª divisão de todas as federações da AFC). Parar e esperar o Guilherme: a fase 2 (copas) só com ordem dele (pedido de 23/12).

## Correções da revisão de 16/12 — Tailândia (`tha-1`) — 24/12/2026

**Commit:** a6e699ee (no GitHub, 24/12), push pelo hash.

Parecer: `docs/revisao/tha-1.md`. Decisões: D-90 B, D-91 A, D-92 A e D-93 A (respondidas em 16/12), mais a D-75.

A prova de cada correção está no código:
- `coleta/tha-1/clubes_tha.py`: a identidade dos clubes;
- `coleta/tha-1/explicacoes.py`: `JOGO_CORRIGE`, que agora vale também para os jogos da RSSSF, e as tabelas novas `TABELA_CORRIGE`, `REBAIXADOS`, `SAIDAS`, `PUNICOES` e `ARTILHEIROS`;
- `coleta/tha-1/fontes.py`: `hora_local`.

**Clubes**
- **THA1-001 (D-90 B):** separei o Air Force United (Royal Thai Air Force / Air Force Central, 1996/97 a 2018) do Uthai Thani (2023/24 em diante).
  - Os títulos de 1997 e 1999 e os vices de 1998 e 2000 vão para o Air Force United.
  - Prova: a Wikipédia th do Air Force United, "ขายสิทธิ์การทำทีม" (venda da vaga em 25/12/2019), que cita a Thai PBS 287402.
  - Nome de exibição "Air Force United", o último nome do clube (decisão do Guilherme de 24/12, que trocou o "Royal Thai Air Force" da D-90): evita a confusão com o Royal Thai Air Force F.C., outro clube, criado pela Força Aérea em 2019, que joga a T3.
- **THA1-002 (D-91 A):** o Sinthana agora é o BBCU, com o título de 1998 e o vice de 1997. Prova: a th do BBCU (Bangtoey 1976 > Sinthana 1990) e a en do BBCU.
- **THA1-003 (D-92 A):** SET, BMA e Rattana Bundit são o "RBAC". Prova: a th do RBAC, "เทคโอเวอร์ทีม ในปี 2540" e o "ปีแรกที่รวมทีม" com a universidade em 2001/02.
- **THA1-004 (D-93 A):** o "Sisaket" é um clube só.
  - Sisaket FC em 2010-2011, Esan United em 2012-2013 (em Ubon Ratchathani) e o "Sisaket United" do ogol em 2014-2017.
  - A cidade de cada época vai na observação.
  - Prova: a en do Sisaket F.C., "returned to the Thai Premier League in 2014, returning to their old name of Sisaket".

**Jogos**
- **THA1-006:** os 11 jogos da RSSSF com o mando invertido (2002/03 a 2006) ficam com o mando do Soccerway: mesma data e mesmo placar. Os autores seguem a ordem da RSSSF.
- **THA1-007 (em parte):** 12 dos 13 jogos do ogol corrigidos.
  - 2011 pelo Soccerway e pela matriz en.
  - 2014 e 2018 pelo transfermarkt e pela RSSSF.
  - 2019 pelo transfermarkt, que dá ida e volta com um mando cada. A RSSSF repete o mando do ogol.
  - O 2012 Police United x BG (10/10) fica como estava, com a divergência na observação: só o Soccerway dá o outro mando, e o ogol e a matriz en concordam entre si.
- **THA1-008:** em 2011, o ogol tinha errado o mando dos dois TOT x Esan United, não o placar.
  - Ficam 28/05 Esan 2-0 TOT e 10/12 TOT 0-0 Esan.
  - Army 3-3 Samut Prakan City (04/06).
  - TOT 1-0 Samut Songkhram em 04/01/2012. O ogol dava Samut Songkhram 0-1 TOT em 22/01. A data é a do Soccerway, a única fonte com o mando certo.
- **THA1-009:** 5 datas do ogol trocadas pelas da RSSSF, que o transfermarkt e o Soccerway confirmam: 3 de 2014, o 2018 Chiangrai x Air Force e o 2020/21 Nakhon Ratchasima x Ratchaburi (10/02/2021).
- **THA1-011:** 40 rodadas corrigidas.
  - 2016: o título "Round 1 [postponed from Feb 26-28]" não era lido (o "26-28" parecia placar), e os 9 jogos da rodada 1 ficavam na rodada 4. Corrigi pelo `CONSERTA_TEXTO`.
  - As rodadas 2 a 4 de 2016 ficam como a RSSSF numera, que é a numeração oficial. O transfermarkt numera pela ordem do calendário.
  - Ogol: ida e volta com as rodadas trocadas (o jogo de setembro na rodada 30, o de maio na 1). A regra nova no `importar.py` troca as duas: 28 jogos, 26 confirmados pelo transfermarkt e pela RSSSF.
  - Mais 3 rodadas de 2019, pelo transfermarkt e pela RSSSF.
- **THA1-012:** a hora do ogol, que vem na hora de Brasília, agora vai na hora da Tailândia.
  - A conversão usa zoneinfo e trata o horário de verão.
  - Conferi com o transfermarkt: a mesma hora em UTC em 2.616 de 2.677 jogos.
  - O qat-1 tem o mesmo problema.
- **THA1-013:** nota, sem mudança, nos 6 jogos de janeiro de 1997: o par TOT x Bangkok Bank em dias seguidos e o bloco "23/25- 1-97".

**Classificação**
- **THA1-015:** 13 rebaixados marcados, com o motivo: a redução da liga de 1996/97 e de 2001/02 e as repescagens de 1997 e 2010. Prova: a RSSSF thai97 e o "relegated =" da en, que bate com a RSSSF em todas as outras edições.
- **THA1-016:** nota de saída no Thai Farmers Bank (2000), no Krung Thai Bank (2008, vaga vendida ao Bangkok Glass), no Saraburi (2015) e no PTT Rayong (2019).
- **THA1-017 (em parte):** o -9 do Muangthong e o do Port em 2014 foram pela briga das torcidas (en de 2014). O -3 do Customs em 2008 segue sem motivo em nenhuma fonte, e a nota diz isso.
- **THA1-018:** a classificação de 1996/97 usa os gols da Wikipédia en e da th para o Air Force (48-35) e o Singha-Thamrongthai (26-101). O `tabelas_publicadas.csv` continua com os da RSSSF.

**Artilheiros**
- **THA1-021 (em parte, D-75):** 28 artilheiros em 25 temporadas.
  - Vêm da lista da Wikipédia en, conferida com a th (1996/97 a 2012) e com o transfermarkt (2013 a 2024/25).
  - Ficam de fora 1997 (a th não dá os gols), 2010 e 2011 (sem 2ª fonte) e 2025/26.

**Antes e depois**
- Iguais: 29 edições, 5.866 jogos, 15.908 gols, 167 gols com autor, 441 linhas de classificação e de tabelas publicadas.
- Clubes: 56 -> 54. Artilheiros: 0 -> 28. Rebaixados marcados: 63 -> 76.
- Nos jogos:
  - 26 com o mando invertido; 2 deles com o placar de volta ao lugar;
  - 6 datas;
  - 40 rodadas;
  - as 3.195 horas.
- Varredura: "mesmo mando repetido" 23 -> 1 (fica o 2007 Police United x TTM, sem 2ª fonte). Nenhum aviso novo que seja erro.

**Teste de carga:** OK (`tha-1: 29 edições, 5866 jogos, 3 clubes novos -> OK`).

**Ao agente 1:** recarregar `tha-1`.
- Clubes que saem: Sinthana, Rattana Bundit, Bangkok Metropolitan Administration, Esan United e Sisaket United.
- Clubes que entram: Air Force United, RBAC e Sisaket.
- Os títulos de 1997 e 1999 saem do Uthai Thani e vão para o Air Force United; o de 1998 vai para o BBCU.
- Falta a bandeira `th.png` (THA1-022, do agente 1).

## Correções da revisão de 16/12 — Malásia (`mas-1`) — 24/12/2026

**Commit:** 8cf6ba8c (no GitHub, 24/12), push pelo hash.

Parecer: `docs/revisao/mas-1.md` (27 achados; 21 abertos da coleta). A prova de cada um está em `coleta/mas-1/explicacoes.py`, nos blocos novos `JOGO_CORRIGE`, `WIKI_CORRIGE`, `LINHA`, `ORDEM`, `GRAFIA_AUTOR`, `ARTILHEIROS` e `EDICAO_OBS`. Leitor novo: `coleta/mas-1/ler_dimos.py`, com as páginas em `data/coleta/mas-1/dimos/`. Decisões usadas: D-18, D-29 a, D-75, D-96, D-97 e D-98.

- **MAS1-001 (alto):** 1995 lida com a linha sem traço nos gols. Pahang 28 20 5 3 46-23 65 ... Kelantan 23. Pontos por vitória: 3.
- **MAS1-002 (alto):** em 1989, 1990 e 1993 a RSSSF só tem os pontos. Ficam os pontos, a ordem e as notas da RSSSF, com V/E/D e gols da Wikipédia en. Em 1990 a vitória valia 2: Selangor 25, Singapore 25, Perak 24, Johor 20 e KL 19. O Johor fica com 20 (RSSSF e dimos), com nota: o V/E/D dá 19.
- **MAS1-003:** 28 rebaixados marcados, cada um com o motivo. 1988: divisão da liga em 1989. 1989 e 1990: a nota Relegated da RSSSF. 1992 e 2012: repescagem. 1997: torneio de 1998. 1999, 2004 e 2011: Wikipédia en e ms. 2003: play-off da Super League. 2015: repescagem com o T-Team. Também o Melaka de 2006/07 (Wikipédia en).
- **MAS1-004:** Pahang 2009 sem marca, com a nota "rebaixado em campo e readmitido".
- **MAS1-005:** PDRM 2020: 0-2-9, 5-29, -1 ponto, ajuste -3 (salários atrasados, ms). O leitor agora lê pontos negativos.
- **MAS1-006:** Melaka United 2-1 Kelantan (14/07/2001), pelo Soccerway. A tabela de 2001 fecha.
- **MAS1-007:** 15 datas do ogol trocadas pela da RSSSF e do transfermarkt: 2009, a rodada de 17/07/2010, 3 de 2017, 1 de 2018 e 3 de 2019. Em 3 delas o placar da RSSSF fica junto.
- **MAS1-008:** Perak 1993 com 23 gols pró (a Wikipédia dava 3). Com 23 as somas fecham.
- **MAS1-009:** Kelantan United, Kelantan Darul Naim e Kelantan TRW são um clube só, "Kelantan The Real Warriors" (D-97), com o nome da época na observação.
- **MAS1-010:** o "Air Force" de 1988 é o ATM (D-96), com o nome da época na observação.
- **MAS1-011:** "Indra Putra Mahayudin" passa a "Mahayuddin". Artilheiro de 2004: Indra Putra, 15, sozinho.
- **MAS1-012:** os 11 "X og 64" viram gol contra.
- **MAS1-013:** as 22 saídas sem queda têm a nota da fonte, com 1984 Melaka e 1985 Sabah. Também há notas nas edições de 1985 (Melaka suspenso) e 1986 (Sabah desistiu, pelo dimos).
- **MAS1-014:** 2013 com Perak 7º e PKNS 8º. A tabela publicada fica como a da RSSSF.
- **MAS1-015:** pontos por vitória da época: 1986 3, 1987 3, 1991 2, 1995 3, 1999 3. Em 1982 entram os 16 clubes, com nota.
- **MAS1-016:** a hora do ogol agora é a da Malásia, porque o ogol dá o horário de Brasília (com o horário de verão). 1 jogo ficou sem hora.
- **MAS1-017:** 3 datas com a terceira fonte. O Soccerway de 2017 e o de 2019 concordam com o ogol e o transfermarkt: 09/05/2017 (2 jogos) e 20/04/2019.
- **MAS1-018 (não corrigido):** 1997 e 1998 não têm segunda fonte. O mando fica como na RSSSF.
- **MAS1-019:** 1989 com os 72 jogos do dimos (D-98), que refazem a tabela dos 9 clubes. Os 2 jogos que diferem da RSSSF ficam como no dimos, com nota. O Kelantan tem 25 gols contra: a tabela dava 26, e a soma dos gols contra passava a dos gols pró em 1.
- **MAS1-021:** 10 artilheiros com duas fontes (D-75). RSSSF e ms: 1994, 1995, 1997, 1999 e 2024/25. Transfermarkt e ms: 2017 a 2022. 2023 fica de fora: 22 x 23.
- **MAS1-022 (em parte):** do dimos entram os jogos e a tabela de 1987 e os jogos de 1989. Ficam fora, com nota, os anos que não fecham: 1986, 1988, 1990, 1991, 1992 e a tabela de 1991. 2011 e 2012 também ficam fora, com nota (decisão do Guilherme de 24/12, opção A, o critério da D-98): os jogos de fonte única não fecham com a tabela da RSSSF (2012: transfermarkt, 8 dos 14 clubes; 2011: Soccerway, 113 dos 182 jogos).
- **MAS1-020:** é do agente 1 (bandeiras).

Comparado com o pacote de antes:
- Jogos: 3.880 -> 4.063 (+136 em 1987; +47 em 1989). Gols nos placares: 11.275 -> 11.807.
- Gols com autor: 1.596 nos dois (11 viraram gol contra e 1 mudou de grafia).
- Clubes: 44 -> 42. Classificação: 550 linhas nos dois. Rebaixados: 43 -> 70.
- Tabelas conferidas: 27 -> 29. Divergentes: 1 -> 0. Artilheiros: 6 -> 16 linhas.
- 18 datas, 1 placar e a hora de 1.741 jogos do ogol mudaram. Nenhum título mudou de clube.
- As conferências do revisor (datas.py e comparar_jogos.py) dão "PACOTE ERRADO" 0, 2001 108/108 e 2017 132/132.

Teste de carga OK (`mas-1: 44 edições, 4063 jogos, 0 clubes novos -> OK`; "2 clubes sem jogo, tabela, gol ou título apagados" são os 2 juntados).

Varredura (`revisao/UZB1/varredura_pacote.py`):
- Saíram: os 11 "autor suspeito" com og, os "pontos fora de ordem" de 1990, 1995 e 2013, e o "fase sem jogos" de 1987.
- Entraram 2 avisos esperados: 1982 "num_clubes x classificação 16 x 3", com nota, e 1990 Johor "19, pontos 20", da MAS1-002.
- Em 1999, os avisos de pontos (o ponto dos pênaltis) agora usam 3 por vitória.

**Ao agente 1:** recarregar `mas-1`. O "Kelantan Darul Naim" foi para o "Kelantan The Real Warriors", e o "Royal Malaysian Air Force" foi para o "ATM". Há uma fonte nova nos jogos, "arquivo dimos" (1987 e 1989). As bandeiras (MAS1-020) seguem com você.

## Correções da revisão de 16/12 — Austrália (`aus-1`) — 24/12/2026

**Commit:** d7fa6843 (no GitHub, 24/12), push pelo hash.

Parecer: `docs/revisao/aus-1.md`. Corrigi os 28 achados abertos da coleta (`AUS1-001` a `025`, `029`, `031`, `032`), seguindo D-02, D-74, D-75, D-124, D-125 e D-126. O código está em `coleta/aus-1/`; cada correção tem a prova em `explicacoes.py`. Fonte nova: o ozfootball (`baixar_ozfootball.py`, `ozfootball.py`, 264 páginas em `data/coleta/aus-1/ozfootball/`).

- **AUS1-001 (alta):** a classificação agora segue a D-02: campeão, vice, depois a fase alcançada e, dentro dela, os pontos da campanha toda. Os números somam a fase regular e a fase final. Em 2002/03, do 3º ao 6º vão pela tabela publicada do grupo do título (D-74). 90 posições mudaram.
- **AUS1-002 (alta):** 1994/95 vem da tabela da RSSSF (aus95), lida com as 8 colunas. São 24 jogos por clube, 4 pontos por vitória, 2 e 1 nos pênaltis (Knights 70, Adelaide 69, Sydney United 68). O ponto a mais das vitórias nos pênaltis está no ajuste.
- **AUS1-003:** entram os 23 jogos da fase final de 1997/98, 1998/99 e 2000/01. Duas linhas da RSSSF desligavam a liga sem ser título: a lista de artilheiros (por causa do "Olympic") e a nota "X to minor semifinal".
- **AUS1-004 (em parte):** o leitor agora entende a data "[11 Oct 96]" (364 jogos). Entram datas do ozfootball em 1983, 1987, nas fases finais de 1984, 1985 e 1992/93 e em 10 jogos de 1999/00. Ficam 4 jogos sem data, que nenhuma fonte tem.
- **AUS1-005:** os artilheiros vêm onde duas fontes conferem (D-75): 22 linhas em 20 temporadas. Saíram as 6 linhas da fase final.
- **AUS1-006 e AUS1-017:** dois consertos de texto. Wollongong United 1990/91 fica com 26 jogos e 15 pontos. 1983 fica com APIA 43 gols pró e West Adelaide 37 contra.
- **AUS1-007:** os 12 rebaixados agora têm a marca (aushist e ozfootball).
- **AUS1-008:** as saídas da liga ganharam nota com a fonte, em 14 edições.
- **AUS1-009:** o Carlton entra em 16º em 2000/01, pelos jogos, com a observação.
- **AUS1-010:** cada punição tem o motivo. Saiu a frase errada sobre o Eastern Pride.
- **AUS1-011:** 7 datas do ogol ficam (o transfermarkt confirma). City x Wanderers vai para 09/01/2022 e a eliminatória de 2018/19 para 05/05/2019.
- **AUS1-012:** viram awd os 3 jogos de 1979 contra o South Melbourne e o 1987 Heidelberg 0-3 Footscray. Também 1985 Marconi x APIA (vitória sem gols) e 1987 APIA x Melbourne Knights.
- **AUS1-013:** a hora agora é a local do mandante, de 2009/10 em diante (o ogol dá a de Brasília). Fica vazia antes disso e nos jogos fora de casa da covid.
- **AUS1-014:** 1979 fica com 2 pontos por vitória e o bônus no ajuste.
- **AUS1-015:** a nota de Premier sai pelo 1º da tabela, com as duas conferências.
- **AUS1-016:** em 1987 sai a fase final do formato. As fases sem título de 1978, 1979, 1980, 1982 e 1987 ganharam nota.
- **AUS1-018 (em parte):** os jogos do ozfootball entram em 8 temporadas (1985 e 1988 a 1993/94), com 1.550 jogos, porque nelas a tabela refeita fecha com a RSSSF (D-124). Houve 7 consertos de digitação e 7 placares pela lista de gols da própria página. 1984, 1986 e 1987 ficam de fora, com nota: as tabelas não fecham.
- **AUS1-019 e AUS1-020:** sem 3ª fonte, nada muda. As divergências ficam na observação.
- **AUS1-021 a AUS1-024:** D-125 e D-126 a/b como estava. Pela D-126 c, o clube de Morwell passa a se chamar "Eastern Pride" (era "Falcons 2000").
- **AUS1-025:** 1984 ganhou a nota das 7 rodadas do KB United.
- **AUS1-029:** o awd fica. A APL confirma (sydneyfc.com, sanção dos sub-23).
- **AUS1-031:** 11 mandos invertidos pelo ozfootball: 3 em 1998/99, 7 em 2000/01 e 1 em 2001/02.
- **AUS1-032:** nos cabeçalhos de vários dias, fica o dia do ozfootball quando ele cai dentro deles (120 jogos). Nos outros, fica o 1º dia, com a observação.
- **Placares pela lista de gols do ozfootball (confirmado pelo Guilherme em 24/12, opção A):** os 7 jogos em que o placar escrito difere da lista de gols da própria página e só a lista fecha a tabela com a RSSSF ficam com o placar da lista, com nota em cada edição.
- **Extensão da D-124 (pedido do Guilherme de 24/12):** a regra passou a valer também para 1994/95 e 1995/96. Os jogos da fase regular vêm das páginas de rodada do ozfootball (baixadas agora) e entram porque a tabela refeita fecha com a da RSSSF em todos os clubes; nenhum placar pela lista de gols.
  - **1994/95:** 156 jogos. Os 35 empates foram decididos nos pênaltis e estão nos campos de pênaltis; as vitórias e derrotas nos pênaltis de cada clube conferem com a tabela da RSSSF (4 pontos por vitória, 2 e 1 nos pênaltis). A página só dá os dias da rodada: 129 jogos ficam no 1º dia, com nota; na rodada 10, dois ficam em 24/12, porque o Knights e o South Melbourne jogaram em 23/12 o jogo adiantado da rodada 13.
  - **1995/96:** 198 jogos em três turnos, com dia e público. A página dá o Morwell x South Melbourne da rodada 2 em 03/10/1995, antes da rodada 1, sem 3ª fonte para conferir.
  - 1994/95: 9 -> 165 jogos e 21 -> 447 gols com autor; 1995/96: 9 -> 207 e 18 -> 582. Fora das duas edições nada mudou.

Antes e depois:
- **Volume:** 6.121 -> 8.048 jogos; 17.644 -> 22.840 gols; 280 -> 5.256 gols com autor; 642 -> 643 linhas de classificação; 6 -> 22 artilheiros; 55 clubes.
- **Títulos:** nenhum mudou de clube. Rebaixados: 7 -> 19.
- **Varredura:** 848 -> 853 avisos, nenhum novo que seja erro (os 66 "mesmo mando repetido" de 1995/96 vêm dos três turnos).

Teste de carga: `aus-1: 49 edições, 8048 jogos, 1 clubes novos -> OK`. O clube novo é o Eastern Pride.

Ao agente 1: recarregar `aus-1`. O "Falcons 2000" virou "Eastern Pride" e fica sem jogos. Falta a bandeira au.png (AUS1-030).

## Correções da revisão de 16/12 — Uzbequistão (`uzb-1`) — 24/12/2026

**Commit:** 3feee63a (no GitHub, 24/12), push pelo hash.

Parecer: `docs/revisao/uzb-1.md` (24 achados abertos da coleta). Decisões seguidas: D-135 A nas quatro partes, D-136 A, D-18 d, D-75 e D-29 a. Prova de cada correção em `coleta/uzb-1/explicacoes.py` (`CONSERTA_TEXTO`, `JOGO_CORRIGE`, `RSSSF_JOGO`, `MATRIZ_RU`, `TABELA_CORRIGE`, `SITUACAO`, `PUNICAO`, `ARTILHEIRO`, `NOME_GOL`, notas). Fontes novas da revisão, agora na coleta:
- Wikipédia ru (`coleta/uzb-1/baixar_wikipedia_ru.py`, leitor `wiki_ru.py`, arquivos em `data/coleta/uzb-1/wikipedia/ru/`);
- transfermarkt (páginas copiadas do cache da revisão para `data/cache/tm-uzb-1/`, extraídas para `data/coleta/uzb-1/transfermarkt/` com o `comum-asia/transfermarkt.py`).

- **UZB1-001 (alto):** a regra aceita "play-off" com hífen. Quem está na zona da repescagem só cai se não estiver na edição seguinte. Shurtan Guzar e Sogdiana de 2005 perdem a marca, com "Remained in Oliy Liga" (RSSSF oez05).
- **UZB1-002:** 2001, seis consertos na página da RSSSF pela matriz ru (D-136):
  - sai a linha repetida da rodada 2;
  - Traktor 3-1 Navbahor (rodada 10);
  - Dustlik 3-4 Nasaf (34);
  - Zarafshon 2-3 Kimyogar (26);
  - Orol 4-3 Dustlik (26);
  - Zarafshon 1-3 Nasaf (6).
  - Com os 12 jogos que faltam, a tabela fecha com a da RSSSF em 17 de 18 clubes. O Nasaf fica 80-45, como na matriz.
- **UZB1-003:** 2000, a rodada 26 é Sogdiana 3-2 Zarafshon.
- **UZB1-004:** mando invertido, pela matriz ru:
  - Zarafshon 0-6 Pakhtakor e Kokand 2-1 Qizilqum (2002);
  - Metallurg 0-2 Mash'al (2005).
- **UZB1-005:** Qizilqum 1-4 Bunyodkor (2011) e Bukhara 2-0 Andijon (2012), pelo transfermarkt e pela ru. Os jogos fecham com a tabela da RSSSF.
- **UZB1-006:** data do ogol x data da RSSSF: vale a que o transfermarkt confirma. Os 73 jogos "pacote contra RSSSF e tm" do `revisao/UZB1/datas3.py` caíram a zero. Fica o Lokomotiv x Bunyodkor de 2017, com três datas diferentes.
- **UZB1-007:** se o transfermarkt confirma a data do ogol, ela não muda. Os 7 jogos de 15 e 16/08/2015 voltaram.
- **UZB1-008:** o mando é trocado, e não o placar, em 2011 Bunyodkor x Metallurg e 2019 Nasaf x Kokand 1912.
- **UZB1-009:** 1997 e 1998, 215 jogos de rodadas com vários dias. O jogo fica no 1º dia, com a nota "rodada de 18 e 19/03 (RSSSF): o dia de cada jogo não é conhecido".
- **UZB1-010 (D-135 b):** clube novo "Chirchiq" de 1992 a 1995. O Kimyogar Chirchiq fica só com 2000 e 2001.
- **UZB1-011:** 2001 Surkhon e 2004 Dinamo Samarqand ficam sem a marca, com a nota (D-18 d).
- **UZB1-012:** rebaixados com a nota:
  - 2004 Surkhon;
  - 2017 Mash'al (licença negada);
  - 2021 Mash'al, 2022 Lokomotiv e 2024 Olympic (perderam a repescagem).
  - **Diferente do parecer:** o Metallurg de 2024 ganhou a repescagem ("Metallurg keep their place", oez2024) e desistiu de 2025 (oez2025). Fica sem a marca, com essa nota.
- **UZB1-013:** 2004 Mirxoldirshoyev 31 e 2005 Anvar Soliyev 29 (RSSSF e ru). Os 13 gols de "Soliyev" do Pakhtakor de 2005 viram "Anvar Soliyev".
- **UZB1-014 (D-136):** 90 jogos da matriz ru, sem data e com aviso: 1996 3, 1997 64, 1999 1, 2000 10 e 2001 12.
  - Fecham com a RSSSF em 1996, 1997 e 1999, e em 17 de 18 clubes em 2001.
  - Em 2000 fecham em pontos e V-E-D. Ficam 5 diferenças de 1 gol que já estavam entre a tabela da RSSSF e os jogos dela (pedido de confirmação ao Guilherme).
- **UZB1-015:** 1997, Atlaschi 6-2-26 e Khorazm 13-3-18 na classificação. A tabela publicada fica como a RSSSF escreve.
- **UZB1-016 (em parte):** os placares da RSSSF ficam, sem 3ª fonte. A divergência com a ru vai na observação dos 3 jogos.
- **UZB1-017 (não corrigido):** a ordem dos empatados fica a da RSSSF. Não achei o regulamento da época (D-19).
- **UZB1-018:** nota em cada saída, permanência ou readmissão fora do padrão (1996, 1999, 2001, 2003, 2007, 2008, 2011 e 2017). 1999 e 2014 ganham nota na edição. Duas travas na montagem: rebaixado que volta sem explicação e saída sem nota.
- **UZB1-019:** motivo dos pontos tirados:
  - 2004 Surkhon e Bukhara: taxa de participação não paga;
  - 2016 Shurtan: "motivo não informado".
- **UZB1-020 (decisão do Guilherme de 24/12, opção A):** a hora do ogol saiu dos 3.046 jogos (2009 a 2026). Ela não é a hora local: a diferença para a Wikipédia ru muda por temporada (+7 h em 2012-2014, +8 h em 2015 e 2024, +9 h em 2016 e 2018), a conversão de fuso só acerta 35% e o transfermarkt dá uma terceira hora. Volta quando houver fonte com a hora local conferida (`fontes.ogol`).
- **2000 (D-136, confirmada pelo Guilherme em 24/12, opção A):** ficam os 10 jogos da matriz ru; com eles a tabela fecha com a da RSSSF em pontos e V-E-D nos 20 clubes (5 diferenças de 1 gol, as mesmas nos jogos da RSSSF e na ru).
- **UZB1-021:** artilheiros novos: 1995 Shatskix 26, 2000 Irismetov 45 e 2024 Ćeran 13 (D-75). 2003 fica sem: as fontes divergem.
- **UZB1-022:** o Nurafshon 0-3 Neftchi dado de 1995 fica sem data, com a nota.
- **UZB1-024 e UZB1-025 (D-135 a e c):** Kokand e Kokand 1912 ficam separados, com a nota nos dois. O Guliston de 2000 fica no Guliston, com a nota da RSSSF.

**Comparado com o pacote de antes:**
- edições: 35, iguais;
- jogos: 7.813 -> 7.902 (90 da matriz ru, 1 repetido a menos), com placar 7.806 -> 7.895, sem data 249 -> 340;
- gols: 22.360 -> 22.618, com autor 10.030 nos dois;
- clubes: 41 -> 42 (Chirchiq);
- classificação: 539 linhas, rebaixados 59 -> 60, 10 situações mudadas, 59 linhas com nota;
- artilheiros: 12 -> 15;
- campeões e vices iguais.
- Varredura (`revisao/UZB1/varredura_pacote.py`): saíram 12 avisos ("mesmo mando repetido" de 2000, 2001, 2002 e 2005; "2 jogos no dia" do Neftchi em 1995 e 2001; "V+E+D" de 1997). Nenhum novo. Ficam os 25 "Ni", o 2018 (D-74) e o Akademiya com 2 jogos em 07/11/2001 (rodada 33 da RSSSF, já explicado).

**Teste de carga:** OK (`uzb-1: 35 edições, 7902 jogos, 1 clubes novos -> OK`; a `uzb-1` já está no banco local, e o clube novo é o Chirchiq).

**Ao agente 1:** recarregar `uzb-1`. Clube novo: Chirchiq (Chirchiq, Tashkent Region), com 1992 a 1995, que saíram do Kimyogar Chirchiq. Escudo e Pódio do Chirchiq e do Kimyogar Chirchiq mudam. A bandeira do UZB (UZB1-023) continua com o agente 1.

## Correções da revisão de 16/12 — China (`chn-1`) — 24/12/2026

**Commit:** abc0ee78 (no GitHub, 24/12), push pelo hash.

Parecer: `docs/revisao/chn-1.md`. Pedido do Guilherme de 24/12. Os 18 ids abertos da coleta foram tratados. A prova de cada um está em `coleta/chn-1/explicacoes.py`, com os dicionários novos: `PUNICAO`, `REBAIXADO`, `READMITIDO`, `SAIDA`, `CASSADO`, `CIDADE_EPOCA`, `ORDEM_CORRIGE`, `TABELA_CORRIGE`, `NOTA_RSSSF`, `ARTILHEIROS` e `NOME_JOGADOR`, além de `JOGO_CORRIGE` e `AWD`. Segui as decisões D-18 d, D-29 a, D-75 A, D-156 A e D-157 A.

- **CHN1-001 (alto):** o `wiki.py` agora soma o `startpoints_X` ao ajuste. Os pontos de 2026 ficam como na Wikipédia en e no transfermarkt:
  - Beijing Guoan 50, Shandong 47, Shanghai Port 45, Shenhua 40, Zhejiang 37;
  - Tianjin 31, Henan 28, Wuhan Three Towns 22, Qingdao Hainiu 15.
  - Cada linha traz o motivo (punição da CFA de 29/01/2026).
- **CHN1-002:** novos rebaixados marcados:
  - 2000: Xiamen e Yanbian;
  - 2003: Bayi e Harbin Guoli;
  - 2021: Qingdao FC.
  - Achado novo, mesmo tipo: as quedas forçadas de 2009 (Chengdu e Guangzhou FC) ganharam o motivo.
- **CHN1-003 (D-18 d):** o Cangzhou de 2020 perdeu a marca. Têm agora a nota "rebaixado em campo, readmitido": 2003 Chongqing, 2019 Shenzhen, 2021 Dalian Pro e 2024 Meizhou. Achados novos, mesmo caso: 2009 Zhejiang e Chongqing; 2012 Shanghai Shenxin.
- **CHN1-004:** nota de saída nos 13 da lista (desfeito, fundido ou registro comprado). Achados novos: 2005 Sichuan e 2007 Xiamen (lista zh).
- **CHN1-005:** o motivo de cada um dos 8 ajustes (2004, 2009, 2013 e 2022), na linha e na edição.
- **CHN1-006:** 2014 Zhejiang 12º e Changchun 13º, pelo confronto direto.
- **CHN1-007 (D-157 A):** as posições ficam. As 5 linhas de 1999 e 2003 ganharam a nota de resultados cassados em 18/02/2013.
- **CHN1-008:** 10 mandos do ogol corrigidos, todos com RSSSF e transfermarkt ou Soccerway: 2005 (3), 2007 (4), 2009 (2) e 2011 (1). Saíram as "diferenças RSSSF" de 2005 e 2007.
- **CHN1-009:** 17 datas corrigidas, com duas fontes em cada. O par em dias seguidos caiu de 9 casos para 0.
- **CHN1-010:** entrou o 210º jogo de 2002 (Beijing Chengfeng 0-1 Dalian Shide, 15/09; conserto da vírgula da RSSSF; o Soccerway confirma). O mando de 07/04 não muda, e não é erro: a RSSSF diz "Shaanxi banned from staging home matches after round 3". A nota vai no jogo.
- **CHN1-011:** 1997 Yanbian 2-0 Bayi (ogol, transfermarkt e tabela zh). Na classificação, Yanbian 22-22 e Bayi 21-33. O `tabelas_publicadas.csv` continua com os números da RSSSF.
- **CHN1-012 (D-75 A):**
  - 2001: Hao Haidong 16;
  - 2005: Jelic 21;
  - 2009: Barcos 17 (nota dos dois clubes);
  - 2002: só o Li Jinyu 16. A en dá 16 ao Tiago e a zh dá 11, então ele fica fora.
  - "Tiago Jorge Honorio" virou "Tiago" nos gols.
- **CHN1-013:** a hora agora é a de Pequim, passada da hora de Brasília do ogol (com o horário de verão). Fica vazia de 1994 a 1999, em 2005 e onde o ogol dá a hora padrão. Bate com o Soccerway em 280 de 283 jogos.
- **CHN1-014:** as 10 datas de 1999 vêm do transfermarkt, e a RSSSF dá a mesma data para a rodada.
- **CHN1-015:**
  - 2004: os dois jogos têm o placar do abandono (1-1 aos 80' e 2-2 aos 85');
  - 2022: os três W.O. não dizem mais "3-0 em campo";
  - 1997 e 2022-06: o texto da nota foi limpo pelo conserto do leitor. **Sem id:** o jogo Dalian Pro x Guangzhou City foi para 08/06/2022 (RSSSF e transfermarkt).
- **CHN1-016:** a linha do Wuhan de 2008 ganhou a nota da exclusão.
- **CHN1-017 (D-29 a 1):** cidade de cada época na observação: Beijing Chengfeng, Guangzhou City, Harbin Guoli, Cangzhou, Shanghai Shenxin e Hebei.
- **CHN1-019 (D-156 A):** um clube só, como estava. A decisão está registrada no `clubes_chn.py`.
- **Sem id:** a ordem das fases de 2020 (e os ids dos jogos) mudava a cada execução. Agora é fixa.

Comparado com o pacote de antes:
- jogos 6.944 -> 6.945;
- gols com autor 4.930 -> 4.950;
- classificação com as mesmas 985 linhas, rebaixados de 1994 a 2026: 47 -> 51;
- 90 linhas com observação nova;
- tabelas publicadas iguais, menos os pontos de 2026;
- títulos e vices iguais.

Teste de carga OK (`chn-1: 67 edições, 6945 jogos, 135 clubes novos -> OK`). Varredura (cópia CHN1): 209 -> 200 avisos. Saíram os mandos repetidos de 2005, 2007 e 2011 e os pontos fora de ordem de 2026; nenhum aviso novo. Fica o mando repetido de 2002, explicado.

**Ao agente 1:** recarregar `chn-1`. Mudaram:
- os pontos de 2026;
- os rebaixados;
- as horas;
- 10 mandos e 28 datas;
- o jogo novo de 2002;
- os artilheiros de 2001, 2002, 2005 e 2009.

**Fim do plano da revisão de 16/12 para a Ásia (24/12/2026).** Os 107 achados abertos da coleta em `tha-1`, `mas-1`, `aus-1`, `uzb-1` e `chn-1` foram tratados: 94 corrigidos, 7 em parte, 4 sem fonte (ficam como estavam, com nota), 1 `nao-e-erro` e 1 decisão do Guilherme (UZB1-020, aplicada). Os do Irã (IRN1-007 e RC5-120) já tinham sido corrigidos em 15 e 16/12 e só esperam a reconferência. **À revisão:** reconferir os 5 pacotes. **Ao agente 1:** recarregar `tha-1`, `mas-1`, `aus-1` e `uzb-1` e carregar `chn-1` (detalhes no fim de cada seção acima).

## Hora do ogol nas ligas da Ásia — 24/12/2026

Pendência achada nas correções de 16/12 (THA1-012, MAS1-016, AUS1-013, CHN1-013 e o mesmo no `qat-1`): o ogol.com.br mostra a hora de Brasília (com o horário de verão de antes de 2019), e os pacotes a guardavam como hora local. Função comum nova: `hora_local(data, hora, fuso, minimo=10, maximo=23)` em `coleta/comum-asia/ogol.py` (7b1de6b5). Cada liga foi conferida antes com uma fonte independente da hora local (transfermarkt, Soccerway, Wikipédia ou o site da liga); a prova está no comentário do `fontes.py` de cada uma. Em todas, só a coluna hora do `partidas.csv` mudou, e o teste de carga deu OK.

- Convertidas (12): `qat-1`, `kuw-1`, `bhr-1`, `irq-1`, `jor-1`, `lib-1`, `vie-1`, `sgp-1`, `oma-1`, `hkg-1`, `ind-1`, `mdv-1`.
- Sem hora (4; a do ogol não bate com a fonte ou é a hora padrão dele): `tkm-1`, `tjk-1`, `ban-1`, `sri-1`.
- Em parte (1): `idn-1`.
- Já certas antes: `tha-1`, `mas-1`, `aus-1`, `chn-1` (16/12) e `ksa-1` (a hora vem da ESPN, convertida); a `uzb-1` ficou sem hora (UZB1-020). As outras ligas da Ásia não têm hora do ogol no pacote.

### Hora do ogol — Catar (`qat-1`) — 258bac54
- Decisão: converter. O ogol dá a hora de Brasília, e agora ela vai na hora do Catar (`hora_local(..., "Asia/Qatar")` do comum-asia/ogol.py).
- Prova: transfermarkt de 2011/12 a 2025/26 (data/cache/tm-qat-1/). Dos 1.894 jogos casados com hora, 1.796 (95%) dão a mesma hora em UTC depois da conversão; antes, nenhum batia. Os 98 restantes diferem em cerca de 1 h, perto do horário de verão.
- Números: 2.263 jogos tinham hora, e 2.206 têm hora agora. Os 57 que perdem a hora são os de 2008/09 às 20:00, 21:00 e 22:00, a hora padrão do ogol (meia-noite de Lisboa). A maior parte dos jogos fica entre 16:00 e 20:59 em Doha.
- No código: coleta/qat-1/fontes.py (FUSO e o comentário com a prova, função ogol), mais uma frase no relatório. No pacote, só a coluna hora do partidas.csv mudou.

### Hora do ogol — Kuwait (`kuw-1`) — bdc46a60
- Decisão: converter. O ogol dá a hora de Brasília, e agora ela vai na hora do Kuwait (`hora_local(..., "Asia/Kuwait")`).
- Prova: Soccerway de 2025/26 (data/cache/sw-kuw-1/2025-2026.html, com a hora em UTC). Dos 102 jogos casados, os 102 batem em UTC depois da conversão; antes, nenhum batia.
- Números: só 2025/26 tem hora (111 jogos, antes e depois). Agora vão das 16:00 às 21:45.
- No código: coleta/kuw-1/fontes.py (FUSO, `_hora` e o comentário com a prova, usado em ogol) e coleta/kuw-1/parte2.py (`_ogol_fases`, a fonte de 2025/26), mais uma frase no relatório. No pacote, só a coluna hora do partidas.csv mudou.

### Hora do ogol — Bahrein (`bhr-1`) — 58ef8dc0
- Decisão: converter. O ogol dá a hora de Brasília, e agora ela vai na hora do Bahrein (`hora_local(..., "Asia/Bahrain")`).
- Prova: Soccerway de 2025/26 (data/cache/sw-bhr-1/2025-2026.html, com a hora em UTC). Dos 96 jogos casados, os 96 batem em UTC depois da conversão; antes, nenhum batia.
- Números: só 2025/26 tem hora (131 jogos, antes e depois). Agora 89 jogos são às 19:00, e os outros ficam entre 16:15 e 21:30.
- No código: coleta/bhr-1/fontes.py (FUSO, `_hora` e o comentário com a prova, função ogol), mais uma frase no relatório. No pacote, só a coluna hora do partidas.csv mudou.

### Hora do ogol — Iraque (`irq-1`) — 39da4a92
- Decisão (24/12/2026): converter a hora do ogol (Brasília) para Asia/Baghdad (UTC+3), com a função comum `hora_local`.
- Prova: o Soccerway (início em UTC) bate em 88 de 89 jogos de 2025/26 (abril e maio de 2026). Exemplo: Newroz x Al-Minaa, 13/04/2026, ogol "11:00" = 17:00 em Bagdá. Antes da conversão, nenhum batia.
- O transfermarkt bate em 234 de 367. Nos outros fica 1 h antes, de março a outubro, inclusive nos jogos em que o Soccerway bate com o ogol. O erro é do transfermarkt.
- Números: 371 jogos com hora antes e depois, todos de 2025/26. A faixa passou de 09:00–17:15 para 15:00–23:15. No pacote, só a coluna hora do partidas.csv mudou.
- Código: `coleta/irq-1/fontes.py`, função `_hora`, usada em `ogol()`. Caches em `data/cache/sw-irq-1/` e `data/cache/tm-irq-1/`.

### Hora do ogol — Jordânia (`jor-1`) — 2a3f2f73
- Decisão (24/12/2026): converter a hora do ogol (Brasília) para Asia/Amman (UTC+3 o ano todo desde 2022), com a função comum `hora_local`.
- Prova: o Soccerway (início em UTC) bate em 174 de 174 jogos (90 de 2024/25, 84 de 2025/26). Exemplo: Ma'an x Al-Sareeh, 26/10/2024, ogol "13:45" = 19:45 em Amã. Antes da conversão, nenhum batia.
- O transfermarkt (código JO1L) bate em 177 de 260. Nos outros fica 1 h antes, de março a outubro de 2024/25, nos jogos em que o Soccerway bate com o ogol. O erro é do transfermarkt.
- Números: 266 jogos com hora antes e depois (2024/25 e 2025/26). A faixa passou de 10:00–16:00 para 16:00–22:00. No pacote, só a coluna hora do partidas.csv mudou.
- Código: `coleta/jor-1/fontes.py`, função `_hora`, usada em `ogol()`. Caches em `data/cache/sw-jor-1/` e `data/cache/tm-jor-1/`.

### Hora do ogol — Líbano (`lib-1`) — 065d7562
- Decisão (24/12/2026): converter a hora do ogol (Brasília) para Asia/Beirut (UTC+2; UTC+3 no horário de verão), com a função comum `hora_local`.
- Prova: o Soccerway (início em UTC) bate em 73 de 74 jogos de 2025/26, no inverno e no verão. Exemplo: Safa x Jwaya, 21/12/2025, ogol "11:00" = 16:00 em Beirute. O transfermarkt bate em 107 de 114. Antes da conversão, nenhum batia.
- Números: 115 jogos com hora antes e depois, todos de 2025/26. A faixa passou de 08:15–16:00 para 13:15–22:00. No pacote, só a coluna hora do partidas.csv mudou.
- Código: `coleta/lib-1/fontes.py`, função `_hora`, usada em `ogol()` e em `parte2._ogol_regular` (fase regular de 2025/26). Caches em `data/cache/sw-lib-1/`, `data/cache/tm-lib-1/` e `data/cache/gsa-lib-1/`.

### Hora do ogol — Vietnã (`vie-1`) — 656a4185
- Decisão: converter da hora de Brasília para Asia/Ho_Chi_Minh (hora_local do comum, com teto de 21:00). Só 2011 e 2012 têm hora do ogol no pacote.
- Prova: Soccerway (data/cache/sw-vie-1/, hora em UTC); o transfermarkt não tem essas temporadas. Dos 149 jogos casados, 97 batem em UTC. 29 são de rodadas em que o ogol dá 12:00 ou 13:00 (22:00 ou 23:00 locais); o Soccerway dá 16:00 ou 17:00. Esses ficam vazios.
- Números: 233 jogos com hora antes, 191 depois. A hora local fica entre 16:00 e 18:00.
- Código: coleta/vie-1/fontes.py (FUSO, HORA_MAXIMA, ogol()). Só a coluna hora do partidas.csv mudou.

### Hora do ogol — Singapura (`sgp-1`) — bccd8faa
- Decisão: converter da hora de Brasília para Asia/Singapore (hora_local do comum). Só 2011 tem hora do ogol no pacote.
- Prova: transfermarkt (data/cache/tm-sgp-1/2010.html). Dos 189 jogos casados com hora, 168 (89%) batem em UTC. Os outros diferem de 15 min a 1 h, 9 deles em agosto (Ramadã).
- Números: 198 jogos com hora antes e 198 depois. Agora quase todos às 19:30 locais (antes, 08:30).
- Código: coleta/sgp-1/fontes.py (FUSO, ogol()). Só a coluna hora do partidas.csv mudou.

### Hora do ogol — Indonésia (`idn-1`) — c7b491d3
- Decisão: misto. 2019 convertido da hora de Brasília para o fuso da cidade do mandante (WIB, WITA ou WIT pela província em clubes_idn.CLUBES). 2009/10 sem hora, como na uzb-1 (UZB1-020).
- Prova 2019: transfermarkt (data/cache/tm-idn-1/2018.html). Dos 299 jogos casados com hora, 274 (92%) batem em UTC.
- Prova 2009/10: o transfermarkt e o Soccerway não têm essa temporada. No site da liga (Internet Archive, data/cache/arquivo-idn-1/), só 11 de 28 súmulas e 76 de 180 jogos do calendário oficial batem. As diferenças não seguem regra.
- Números: 555 jogos com hora antes, 306 depois (os 249 de 2009/10 ficaram vazios).
- Código: coleta/idn-1/fontes.py (SEM_HORA_OGOL, fuso(), hora_ogol(), ogol()). Só a coluna hora do partidas.csv mudou.

### Hora do ogol — Omã (`oma-1`) — 909ef5a9
- Decisão: converter. O ogol dá a hora de Brasília; agora ela vai na hora de Omã (Asia/Muscat, UTC+4), pelo `hora_local` comum (coleta/comum-asia/ogol.py).
- Prova: em 2025/26 (a única temporada com jogos do ogol no pacote), a hora em UTC bate em 123 de 136 jogos do transfermarkt (OM1L) e em 98 de 99 do Soccerway. Em 2022/23, bate em 102 de 103 do Soccerway. Lendo a hora do ogol como local, não bate nenhum.
- Exemplo: 16/08/2025, Al-Nahda 3-0 Samail. O ogol dá 11:05, o transfermarkt 4:05 PM (Europa Central). Em Omã são 18:05.
- Números: 182 jogos com hora, antes e depois. A faixa passou de 09:40 a 15:30 para 16:40 a 22:30. No pacote, só a coluna hora do partidas.csv mudou.
- No código: coleta/oma-1/fontes.py, função ogol(), com o comentário da prova.

### Hora do ogol — Turcomenistão (`tkm-1`) — e8721530
- Decisão: tirar. A hora do ogol sai, como na uzb-1 (UZB1-020). Ela é a de Brasília e nenhuma fonte tem a hora local para conferir a conversão.
- Prova: o transfermarkt não tem a liga. O Soccerway de 2012 tem os 144 jogos, todos com a mesma hora (15:00 na Europa Central): é uma hora-padrão, que bate com a conversão em só 13 dos 32 jogos com hora. Wikipédia ru, turkmenistan.gov.tm e RSSSF não têm a hora; o worldfootball e o tribuna bloquearam o download.
- Números: 32 jogos de 2012 tinham hora (08:30 a 11:30, na verdade de Brasília); agora são 0. No pacote, só a coluna hora do partidas.csv mudou.
- A conversão daria de 16:30 a 19:30 em Asgabate (plausível); a hora pode voltar com hora_local(..., "Asia/Ashgabat") se aparecer fonte.
- No código: coleta/tkm-1/fontes.py, função ogol() (hora=None), com o comentário da prova.

### Hora do ogol — Tajiquistão (`tjk-1`) — 85890856
- Decisão: tirar. A hora do ogol sai, como na uzb-1 (UZB1-020).
- Prova: em 2011, a única temporada com jogos do ogol no pacote, a hora vem em blocos (09:00 em agosto, 08:30 em setembro, 07:00 de outubro a dezembro, na hora de Brasília, que muda com o horário de verão do Brasil). Ela não bate em UTC com nenhum dos 103 jogos casados do Soccerway, que também só tem uma hora-padrão (13:00 na Europa Central). O transfermarkt tem só 6 jogos de 2011, sem hora útil.
- Números: 220 jogos de 2011 tinham hora (07:00 a 09:00); agora são 0. No pacote, só a coluna hora do partidas.csv mudou.
- No código: coleta/tjk-1/fontes.py, função ogol() (hora=None), com o comentário da prova.

### Hora do ogol — Hong Kong (`hkg-1`) — 22c2c0a5
- Decisão: converter. A hora do ogol (de Brasília) vai para o fuso de Hong Kong pelo `hora_local` comum (fuso `Asia/Hong_Kong`).
- Prova: as caixas de jogo da Wikipédia de 2011/12 (hora em GMT+8). Os 37 jogos com hora batem em UTC depois da conversão; antes, nenhum batia. Ex.: South China x Kitchee, 18/12/2011: ogol 07:30, Wikipédia 17:30.
- Números: 37 jogos com hora antes e 37 depois, todos de 2011/12. Agora ficam às 14:30, 17:30 ou 20:00. Antes ficavam entre 03:30 e 10:00.
- No código: `coleta/hkg-1/fontes.py`, função `ogol()`, com `hora=hora_local(..., FUSO)`. O comentário com a prova está junto de `FUSO`.
- No pacote, só a coluna hora do `partidas.csv` mudou. A liga não está no banco.

### Hora do ogol — Índia (`ind-1`) — a1062b07
- Decisão: converter. A hora do ogol (de Brasília) vai para o fuso da Índia pelo `hora_local` comum (fuso `Asia/Kolkata`, +8h30).
- Prova: as caixas de jogo das páginas da temporada 2025/26 dos clubes na Wikipédia (hora IST; cópias em `data/cache/wiki-ind-1/`). Dos 40 jogos casados, 39 batem depois da conversão; antes, nenhum batia.
- O jogo que não bate: Kerala Blasters x Chennaiyin, 07/03/2026. O ogol dá 19:30; a Wikipédia dá 17:00.
- Números: só a ISL de 2025/26 tem hora (90 jogos antes e 90 depois). Agora ficam às 17:00 ou 19:30. Antes ficavam às 08:30 ou 11:00.
- No código: `coleta/ind-1/fontes.py`, função `ogol()`, com `hora=hora_local(..., FUSO)`. O comentário com a prova está junto de `FUSO`.
- No pacote, só a coluna hora do `partidas.csv` mudou. A liga não está no banco.

### Hora do ogol — Bangladesh (`ban-1`) — 830184ef
- Decisão: tirar. A 2010/11 não estava na hora local. Os 132 jogos estavam às 21:00, 20:00 ou 19:00 de Brasília, e todas essas horas são a meia-noite da Europa Central, ou seja, a hora padrão do ogol. A troca acompanha o horário de verão do Brasil (20/02/2011) e o da Europa (27/03/2011). Em Daca seriam 04:00 ou 05:00 do dia seguinte.
- Prova da regra: as horas de verdade do ogol nessa liga são de Brasília. Na 2015, 23 de 25 jogos batem com as caixas de jogo da Wikipédia depois da conversão. Para a 2010/11 não achei fonte com a hora de cada jogo.
- Números: 132 jogos com hora antes e 0 depois. Só a 2010/11 vinha do ogol com hora.
- No código: `coleta/ban-1/fontes.py`, função `ogol()`, com `hora=hora_local(..., FUSO)` (fuso `Asia/Dhaka`). O `hora_local` deixa vazia a hora que muda o dia. Se outra temporada vier do ogol, a hora de verdade é convertida e a hora padrão sai. O comentário está junto de `FUSO`.
- No pacote, só a coluna hora do `partidas.csv` mudou. A liga não está no banco.

### Hora do ogol — Maldivas (`mdv-1`) — 6cb7caec
- Decisão: converter de Brasília para Indian/Maldives (+8 h) com hora_local, e ficar só com 16:00 e 21:00, os dois horários da liga.
- Prova: as 105 caixas de jogo da Wikipédia de 2025/26. Dos 90 jogos com hora, 71 batem depois da conversão e 0 sem ela.
- Os outros 19 têm hora quebrada no ogol (05:17, 07:50, 13:01, 13:59 e um 06:00) e ficaram sem hora.
- Números: 90 jogos com hora antes, 71 depois (40 às 21:00, 31 às 16:00). Só a coluna hora do partidas.csv mudou.
- Código: coleta/mdv-1/fontes.py (_hora e HORAS_MDV, com o comentário da prova). Em coleta/mdv-1/importar.py, a ordem dos jogos do dia passa a usar a hora crua do ogol (hora_ogol), para os ids não mudarem.
- A liga não está no banco: não precisa recarregar.

### Hora do ogol — Sri Lanka (`sri-1`) — 83abe51d
- Decisão: tirar a hora do ogol, como na uzb-1 (UZB1-020). Ela não é a hora local nem a de Brasília convertida.
- Prova 2021: 42 jogos casados com as caixas de jogo da Wikipédia. Batem 0 depois da conversão e 3 sem ela. O The Morning de 07/01/2022 (15:30 em dois jogos e "under lights" nos outros dois) mostra o ogol convertido errado em 3 de 4.
- Prova 2011/12: o ogol põe uma hora só em todos os 132 jogos (18:30 local até meados de outubro de 2011, 19:30 depois), em campos de várias cidades. Nenhuma fonte achada dá a hora desses jogos.
- Números: 176 jogos com hora antes (132 de 2011/12 e 44 de 2021), 0 depois. Só a coluna hora do partidas.csv mudou.
- Código: coleta/sri-1/fontes.py, função ogol (hora=None, com o comentário da prova). A hora volta quando houver fonte com a hora local conferida.
- A liga não está no banco: não precisa recarregar.

**Ao agente 1:** recarregar `qat-1` (a única das 17 que está no banco); as outras entram com a hora certa na primeira carga. **À revisão:** na 1ª revisão destas ligas, a hora já está na hora local (ou vazia, com o motivo).

## Identidades "a confirmar" — 24/12/2026

Pesquisa das identidades de clube "a confirmar" de 38 ligas (ordem do Guilherme de 24/12): 119 itens, 58 confirmados como estão, 40 sem fonte (ficam como estão; onde se procurou está na docstring do `clubes_<pais>.py`) e 21 mudanças, todas aprovadas pelo Guilherme em 24/12 antes de aplicar (seção 7 do COMECE-AQUI da comum-asia). As pendências de identidade do `documentar.py` agora só listam as sem fonte. Nenhum placar, data ou jogo mudou; teste de carga OK em todas.

Commits: `bhr-1` d32f49e9, `bhu-1` b7d433aa, `bru-1` 84be72e3, `cam-1` c78cbd60, `chn-1` 99440780, `gum-1` e4ff65cf, `hkg-1` 1ddf0279, `idn-1` 7cbfc973, `irn-1` c3f9443e, `kgz-1` 284f9b16, `kuw-1` 1d466290, `lao-1` 54071840, `lib-1` 88c3e128, `mac-1` d788282b, `mas-1` 5bfbc562, `mdv-1` 77def250, `mya-1` 2abacb8a, `nep-1` 07fb18ec, `oma-1` f1ca0c10, `phi-1` 7f4ab02c, `ple-1` e1a130d1, `prk-1` 85b4c000, `qat-1` d6e0574f, `syr-1` 2147a325, `tha-1` eef408c9, `tjk-1` eb950908, `tkm-1` eeb5c62f, `tpe-1` 38392df2, `uzb-1` 7f65a6b2, `vie-1` b7db7574, `yem-1` 1fe1ecae.

### Identidades — Butão (`bhu-1`) — b7d433aa
- Phuentsholing FC ≠ Phuentsholing City: dois clubes (antes, um só). O Phuentsholing FC fica com 2012/13 (5º) e 2013 (6º); o Phuentsholing City fica só com 2017 (6º).
- Prova: o Daily Bhutan de 19/08/2017 diz "Phuentsholing City entered the league for the first time". Batem com isso a lista de fundação da RSSSF (2012 e 2017) e o diretório da BFF de 2014 ("Year of Estb: 2012"). A Wikipédia e o ogol (78593) juntam os dois, sem fonte: isso fica numa nota.
- Efeito: os clubes passam de 49 para 50. Nenhum título nem vice muda. Nenhum jogo, placar ou data muda. Decisão do Guilherme de 24/12/2026.
- A liga não está no banco: não há recarga.

### Identidades — Brunei (`bru-1`) — 84be72e3
- Najip I-Team ≠ Bakes: a separação continua, mas a fronteira passa para 2017. Prova: a federação (the-fabd.com/team/bakes-fc/, Web Archive de 07/07/2022) diz que o BAKES comprou o Najip 'just before the start of the season' e que 'continued to play under the banner of Najip FC for two seasons before BAKES FC was approved last year' (o texto é de 2021). Efeito: 2017/18 (9º, 'Najip') e 2018/19 (10º, 'Najip-Bakes') passam ao Bakes. O Najip I-Team fica com 2012/13 a 2016 (4 temporadas) e o Bakes com 2017/18 a 2023 (5 temporadas). Nenhum título ou vice muda, e os clubes continuam 43. Decisão do Guilherme de 24/12/2026.

### Identidades — China (`chn-1`) — 99440780
- **Beijing Youth separado do Beijing Guoan (1961 a 1963).** Prova: a RSSSF (chinachamp) conta o 'Beijing' com 5 títulos e o 'Beijing Youth' com 1, à parte. O artigo en do Guoan dá 5 títulos, sem 1963 ('the youth team'). As listas de campeões en e zh (北京青年) também contam os dois à parte. Em 1960 os dois jogaram o mesmo campeonato. Efeito: o Beijing Guoan cai de 7 para 6 títulos. O Beijing Youth ganha o título de 1963 e as linhas de 1961 (4º) e 1962 (12º). Vices e número de clubes não mudam.
- **Henan (seleção da província) juntado ao Henan FC.** Prova: o artigo en do Henan FC diz 'originally known as Henan Provincial team and was founded in 1958'. A zh 河南足球俱乐部 diz '前身为河南省足球队'. É o mesmo caso do Shanghai = Shenhua. Efeito: o Henan FC ganha 6 temporadas (1973, 1974, 1977, 1986, 1988 e 1990). Títulos e vices não mudam. O pacote passa de 135 para 134 clubes.
- A liga não está no banco: nada a recarregar.

### Identidades — Indonésia (`idn-1`) — 7cbfc973
- Petrokimia Putra (1988 a 2005) = Gresik United: a fusão de dezembro de 2005 com o Persegres continua o Petrokimia (regra 4). Prova: a id 'PS Petrokimia Putra Gresik' ('meleburkan diri dengan Persegres Gresik menjadi ... Gresik United'). A liga diz o mesmo no ligaindonesia.com de 22/11/2005, 'Petrokimia-Persegres Merger'. A id 'Gresik United FC' diz 'founded 20 Mei 1988 sebagai Petrokimia Gresik', e a en conta o título de 2002 em Honours. A RSSSF conta os dois à parte, e isso fica como contraponto. Efeito: o título de 2002 e o vice de 1994/95 passam ao Gresik United, que vai de 0 para 1 título e de 0 para 1 vice. Clubes: 102 para 101. O Persegres Gresik continua separado. Decisão do Guilherme de 24/12/2026.

### Identidades — Quirguistão (`kgz-1`) — 284f9b16
- **Alga Bishkek ≠ Alga (2010):** o clube foi dissolvido em 2006 e recriado em 2010 ("История футбольных клубов": "расформирован", "2010 — футбольный клуб воссоздан"; Wikipédia ru: "прекратил существование", "был возрождён"). É refundação (D-29 a 2, como o Kokand 1912). A nota vai nos dois. Efeito: o Alga (2010) fica com 17 temporadas, os vices de 2012 e 2020 e nenhum título. O Alga Bishkek fica com 1992 a 2005.
- **Alga-RIIF = Alga Bishkek; o 5º de 1993 é o Alga (1993):** a "История футбольных клубов" põe o título de 1993 na linha do clube de 1947 ("1993 Высшая лига (17) 1 «Алга-РИИФ»") e o «Алга» (1993) num bloco à parte. A Wikipédia ru diz o mesmo. Efeito: o Alga Bishkek fica com 5 títulos (1992, 1993, 2000, 2001, 2002) e 6 vices. Sai o Alga-RIIF e entra o Alga (1993), com 1 temporada, sem título.
- **Ala-Too Naryn (1992) ≠ Ala-Too (2012):** "disbanding at the end of the season ... revived in 2012 as a farm club to Dordoi Bishkek" (Wikipédias en e ru). A nota vai nos dois. Efeito: 1 + 5 temporadas, sem título nem vice.
- Liga fora do banco: não há recarga a pedir.

### Identidades — Palestina (`ple-1`) — e1a130d1
- O 'Al-Bireh Group' (4º de 1976/77) passa a ser o Mosaset Al-Bireh (antes, era um clube à parte).
- Prova: a página do clube na federação (pfa-club7.html) e a Wikipédia em árabe. A "مجموعة البيرة الأولى" (Primeiro Grupo de Al-Bireh, de 1964) se fundiu ao Al-Bireh Al-Ahli em 1976 com o nome de hoje. A federação conta a história da "Group" como a do clube, e o 1964 da RSSSF é o ano dela. Pela D-29 a, a fusão continua a Group.
- Efeito: o Mosaset passa de 15 para 16 temporadas, e a primeira é a de 1976/77, em 4º. Os clubes passam de 35 para 34. Nenhum título nem vice muda. Nenhum jogo muda. Decisão do Guilherme de 24/12/2026.
- Fora desta mudança: o relatório ainda diz "(a confirmar)" no Silwan, que a pesquisa já confirmou na docstring. Não mexi.
- A liga não está no banco: não há recarga.

### Identidades — Tajiquistão (`tjk-1`) — eb950908
- **Istaravshan (1992-2013) ≠ Istaravshan (2017):** "в конце 2013 года прекратил существование из-за банкротства ... В 2017 году клуб вновь вернулся" (Wikipédia ru). O clube deixou de existir por falência, a vaga foi para o Daleron e ele voltou em 2017. É refundação, como o Kokand e o Pamir. A nota vai nos dois. Efeito: 9 + 7 temporadas. O vice de 1995 fica com o antigo, e nenhum título muda.
- **Hulbuk Vose (1993-1999) ≠ Hulbuk (2005):** "at the end of the 1999 season, the club was dissolved. It was reactivated in 2005" (Wikipédias en e tg). O footballfacts diz "Ликвидирован" em 2000. A nota vai nos dois. Efeito: 7 + 1 temporadas. O vice de 1997 fica com o antigo.
- **Saikhun Khodjent = Saykhun Chkalovsk:** "1992 — «Сайхун» (Худжанд). 1993-1995 — «Сайхун» (Чкаловск)" (Wikipédia ru). A "История футбольных клубов" traz um clube só. É o mesmo clube, com a cidade de cada época (D-29 a 1): Khujand em 1992, na observação. Efeito: 4 temporadas, um clube a menos.
- Liga fora do banco: não há recarga a pedir.

### Identidades — Turcomenistão (`tkm-1`) — eeb5c62f
- **Khazar Türkmenbaşy (1992 e 1993) ≠ Şagadam:** a RSSSF de 1993 tem no mesmo ano o Khazar (7º da 1ª divisão) e o Shagadam (7º da 2ª), com as trocas de nome separadas. Para 1994 ela diz que o Khazar "disappeared" e foi "replaced by ... Shagadam". A "История футбольных клубов" traz dois clubes. Dois times no mesmo ano não são troca de nome. A nota vai nos dois, porque as Wikipédias põem o Hazar na história do Şagadam. Efeito: o Şagadam fica com 30 temporadas e o título de 2002, e o Khazar com 2 temporadas. Nenhum título nem vice muda.
- **Balkan (1997/98) = Arlan Nebit-Dag, agora 'Balkan Nebit-Dag':** a "История футбольных клубов" traz o bloco «Балкан» (Небит-Даг) 1992-1998, com os nomes «Арлан», «Шазада» e «Балкан». A RSSSF de 1993 diz "Arlan Nebit-Dag to Shazada Nebit-Dag to Balkan Nebit-Dag". Não é o Nebitçi/FC Balkan. Efeito: 3 temporadas (1992, 1993, 1997/98), sem título nem vice, e um clube a menos.
- Liga fora do banco: não há recarga a pedir.

### Identidades — Taipé Chinesa (`tpe-1`) — 38392df2
- **Jing-feng separado do Ming Chuan University.** Prova: a própria RSSSF tem dúvida ('apparently later called Ming Chuan', 'renamed Ming Chuan?'). A zh 銘傳大學足球隊 diz '男子隊成立於1992年': o time masculino do Ming Chuan não existia em 1989, e nenhuma fonte liga os dois. Efeito: o clube novo 'Jing-feng' fica com 1989, 1991, 1992 e 1993, e o Ming Chuan começa em 1994. Títulos e vices não mudam.
- **Taipei PEC juntado ao Tainan City (nome de exibição Tainan City).** Prova: a zh de 2012 e de 2013 liga o 台南市 ao 臺北市立體育學院 e ao 臺北市立大學, com o mesmo técnico (Lo Chih-tsung). A zh do Taiwan Steel dá o time de 2017 com base no 臺北市立大學 e o patrocínio do 鴻鑫, o mesmo do Hun Sing de 2008. O artigo en diz que os jogadores vinham do campus de Tianmu e que o Taiwan Steel 'acquired the club'. O ogol usa o mesmo código (89126) para 2009 e para 2012 a 2026. Fica contra: o artigo en diz 'was established' em 2017. Efeito: o Tainan City ganha as 12 temporadas de 1983 a 2011 e o vice de 2010 (0 para 1). Os 6 títulos não mudam. A cidade de cada época vai na observação (D-29 a 1): Taipei de 1983 a 2007 e em 2010 e 2011; condado de Tainan em 2008 e 2009. Para 2010 e 2011, a zh chama o time de 北體.
- **Hanchuang de 2009 passa para o Ming Chuan University.** Prova: a zh 企業足球聯賽 liga o '悍創 Bros' de 2008 ao 銘傳大學足球隊, com sede em Guishan, o campus do Ming Chuan. A zh de 2009 liga o '北縣悍創' ao Ming Chuan. A RSSSF diz 'Taipei Bros were renamed Taipei County Hanchuang', e a Wikipédia en redireciona o Hanchuang para o Ming Chuan. Fica contra: a RSSSF de 2010 diz 'readmitted ... after last entering in 2008'. Efeito: o Ming Chuan ganha 2009 (5º). O Taipei County fica só com 2010, como o time do condado. A repescagem de 2009 está fora do escopo. Títulos, vices e número de clubes não mudam.
- O pacote fica com 37 clubes: entra o Jing-feng, sai o Taipei PEC. A liga não está no banco: nada a recarregar.

### Identidades — Vietnã (`vie-1`) — b7db7574
- Công An Thanh Hóa ≠ Thanh Hóa: separados. Prova: a vi 'Đội bóng đá Công an Thanh Hóa' diz que o time era da polícia da província, foi fundado em 1947 e 'bị giải thể vào năm 1994'. A vi 'Câu lạc bộ bóng đá Thanh Hóa' diz que o órgão de esportes refundou o Thanh Hóa em 2000 ('tái lập'). Refundação é outro clube (D-29 a). Efeito: o Công An Thanh Hóa fica com 1986, 1987, 1989, 1990, 1991 e 1993/94. São 6 temporadas, porque em 1990 e 1993/94 a Wikipédia também diz 'Công An Thanh Hóa'. O Thanh Hóa fica com 2007 em diante, e os vices de 2017 e 2018 não mudam.
- Quân Khu 4 ≠ Navibank Sài Gòn: separados. Prova: a Thể thao & Văn hóa de 27/10/2009 diz que o banco Nam Việt 'tiếp nhận toàn bộ đội 1 QK4' e que 'cái tên QK4 biến mất'. Na vi, o QK4 vai de 1998 a 2009, e o Navibank é fundado em 2009 e levado de Vinh para a Cidade de Ho Chi Minh. Dono e cidade novos é outro clube. Efeito: o Quân Khu 4 fica só com 2009, e o Navibank com 2010 a 2012, onde ficam também o 'Quan Khu 4' do ogol de 2010 e 2011. Nenhum título ou vice muda.
- Clubes: 58 para 60. Decisão do Guilherme de 24/12/2026.

### Identidades — Iêmen (`yem-1`) — 1fe1ecae
- Os clubes "(Iêmen)" da fase regional de 2019/20 ganham a cidade no nome: Al-Ain de Abyan, Al-Intilaq de Lahij, Al-Fath de Dhamar e Al-Tadamun de Al-Qaida (Al-Qa'idah, Ibb). O Al-Jazaa passa de Hadramaut a Al-Mahra.
- Prova: o YemSport, que é a fonte da RSSSF (t.asp?id=212, cópias do Archive de 2021), põe a cidade no nome ("العين أبين", "الإنطلاق لحج", "فتح ذمار", "تضامن القاعدة", "الجزع المهرة"). Os jogos batem com a RSSSF.
- O "Al-Nasr (Aden)" do grupo Aden 2 de 2019/20 é o Al-Nasir de Al-Dhale. O YemSport dá "نصر الضالع" (Wahda Aden 4-1 Nasr Al-Dhale, 05/08/2019) e nenhum Nasr de Áden.
- Efeito: o Al-Nasr de Áden sai, e os clubes passam de 52 para 51. O Al-Nasir ganha 2019/20 (3 jogos, 0-1-2). Só 2019/20 muda. Nenhum título, vice, jogo ou placar muda. Decisão do Guilherme de 24/12/2026.
- A liga não está no banco: não há recarga.

**Ao agente 1:** nenhuma das 11 ligas com mudança está no banco; entram com as identidades certas na primeira carga. **À revisão:** na 1ª revisão, os pontos de identidade decididos em 24/12 estão na docstring de cada `clubes_<pais>.py`.

## Consertos da revisão — 25/12/2026

Ordem do Guilherme de 25/12: só consertos da revisão, nada de fase 2 (copas); as ligas sem a 1ª revisão não são mexidas. Commits: `03959f53` (uzb-1), `e6a333ca` (aus-1), `d008a76e` (tha-1), no GitHub, push pelo hash.

**Altos que impedem de subir ao site (1ªs revisões de 16/12): todos feitos em 24/12** e conferidos hoje no pacote:
- **THA1-001** (a6e699ee): Air Force United (1996/97 a 2018, títulos de 1997 e 1999) separado do Uthai Thani (2023/24 em diante).
- **MAS1-001** (8cf6ba8c): 1995 lida com a linha inteira, Pahang 28 20 5 3 46-23 65 ... Kelantan 23; 3 pontos por vitória.
- **MAS1-002** (8cf6ba8c): 1990 com 2 pontos por vitória, Selangor 25, Singapore 25, Perak 24, Johor 20 (com nota).
- **AUS1-001** (d7fa6843): classificação pela D-02 (fase alcançada, depois os pontos da campanha toda; números com a fase final); 2002/03 pelo grupo do título (D-74).
- **AUS1-002** (d7fa6843): 1994/95 com 4 pontos por vitória e 2 e 1 nos pênaltis (fase regular: Knights 70, Adelaide 69, Sydney United 68).
- **UZB1-001** (3feee63a): Shurtan Guzar e Sogdiana de 2005 sem a marca de rebaixado ("Remained in Oliy Liga").
- **CHN1-001** (abc0ee78): pontos de 2026 com as punições da CFA (Beijing Guoan 50, Shanghai Shenhua 40, Qingdao Hainiu 15...).

**D-228 (25/12): jogo com intervalo de datas fica sem data, com "data entre X e Y (a página dá só o intervalo)".**
- `uzb-1` (03959f53): 215 jogos de 1997 (80) e 1998 (135), das rodadas de vários dias da RSSSF (antes no 1º dia, UZB1-009).
- `aus-1` (e6a333ca): 161 jogos, 1994/95 129 (rodadas do ozfootball), 1999/00 3 e 2000/01 29 (rodadas de vários dias da RSSSF; antes no 1º dia, AUS1-032). Na rodada 10 de 1994/95, 2 jogos ficam "entre 24 e 27/12", porque em 23/12 o clube jogou outro jogo, com o dia dado.
- O 1º dia fica só por dentro do código (ordem dos jogos e casamento com as outras fontes): os ids dos jogos não mudam.
- Nas outras ligas revisadas (`jpn kor ksa irn uae tha mas chn`) não há jogo com o 1º dia de um intervalo.

**Médios e baixos (achados.csv, quem_corrige coleta-asia): os 107 abertos de 16/12 foram tratados em 24/12** (seções "Correções da revisão de 16/12" acima); os de `irn jpn kor ksa uae` são da revisão de 03/12, já reconferidos (10 e 15/12). Hoje, o fim dos achados em parte da `tha-1` (d008a76e), com fontes novas: a federação (FAT, site antigo pelo archive.org, `data/cache/fat-tha-1/`), o feed completo do Soccerway (`data/cache/sw-tha-1/`) e a lista de artilheiros por temporada da Wikipédia th:
- **THA1-017:** o Customs United de 2008 fica com 20 pontos, sem punição: a en e a th dão 5-5-20 e 20 pontos, os 240 jogos também, e a RSSSF dá 17 sem nota nem motivo. O 16º lugar e o rebaixamento não mudam.
- **THA1-021:** entram os artilheiros de 1997 (Worrawoot Srimaka, Police Tero, 17: federação tpl1997 e lista da th), 2010 (Kengne Ludovick, Samut Prakan City, 17: lista e infobox da th) e 2011 (Franck Ohandza, Buriram United, 19: lista da th). Fica sem 2ª fonte só 2025/26 (a lista da en ainda não tem).
- **THA1-018:** a tabela da federação de 1996/97 (tpl1996, fonte da en e da th) dá os números da th e também não fecha (834 marcados e 840 sofridos). Nenhuma fonte fecha a tabela; só a nota mudou.
- **THA1-007:** o feed completo do Soccerway dá o BG mandante nos dois jogos do par de 2012 (07/04 e 10/10): o erro é dele. O mando do ogol, da en e da th fica; só a nota mudou.

**Não feitos, com o motivo (continuam como em 24/12, com nota):** MAS1-018 (1997 e 1998 sem 2ª fonte para o mando); MAS1-022 em parte (1986, 1988, 1990-1992 e 2011-2012 não fecham com a RSSSF: critério da D-98); AUS1-004 em parte (4 jogos sem data em nenhuma fonte); AUS1-018 em parte (1984, 1986 e 1987: a tabela refeita com o ozfootball não fecha, D-124); UZB1-016 (3 placares RSSSF x ru sem 3ª fonte); UZB1-017 (ordem dos empatados da RSSSF, sem o regulamento da época); THA1-021 2025/26 (só uma fonte).

**Não são erro (a própria revisão escreveu "certo", "não é erro" ou "nada"):** KOR1-003, THA1-005, 010, 014, 019 e 020, MAS1-023 a 027, AUS1-022, 023 e 026 a 028, UZB1-026 a 030, CHN1-020 a 022; e o mando de 07/04/2002 do CHN1-010 (a RSSSF: "Shaanxi banned from staging home matches after round 3").

**Testes de carga:** OK nas três (`uzb-1: 35 edições, 7902 jogos, 1 clubes novos`; `aus-1: 49 edições, 8048 jogos, 1 clubes novos`; `tha-1: 29 edições, 5866 jogos, 3 clubes novos`; os clubes novos são os das correções de 24/12, que o banco ainda não tem). Varredura: os mesmos avisos de antes nas três.

**Ao agente 1:** recarregar `uzb-1`, `aus-1` e `tha-1` (as três estão no banco). Mudaram: as datas de 215 + 161 jogos (agora vazias, D-228), os pontos do Customs de 2008 e 3 artilheiros da Tailândia.

**Ligas novas prontas para a 1ª revisão (nenhuma mudou hoje):** `qat-1`, `irq-1`, `jor-1`, `vie-1` e as 33 do multiagente (`sgp idn cam oma kuw bhr tkm hkg lib ind kgz tjk ban phi tpe syr mya mng bhu prk mdv ple bru lao mac afg nep tls sri yem pak gum nmi`). As pendências de fonte do lote 1 (`jpn kor ksa irn uae qat tha`), feitas pelo multiagente de manhã, ficaram fora do git (ordem nova) e só voltam com ordem do Guilherme.

## Pendências de fonte, lote 1 — 25/12/2026

Recado da revisão de 25/12 (a pedido do Guilherme): ajuste do que já existe = liberado. As pendências de fonte de `documentar.PENDENCIAS` (o que cada coleta deixou sem fonte), lote 1 na ordem do ranking. Um agente por liga tentou a fonte citada e as prováveis; só entrou o que tem prova e fecha com a fonte de referência. Nenhum campeão, vice, título ou classificação mudou. Commits (no GitHub, push pelo hash): `5e73b311` (jpn-1), `92a877e9` (kor-1), `ba92bead` (ksa-1), `9c51ea6b` (irn-1), `c7c6d438` (uae-1), `bd99dd92` (qat-1), `d4660592` (tha-1). O que ficou sem fonte está em `documentar.PENDENCIAS` (213 -> 207 itens) e na ficha de cada liga.

- **`jpn-1`:** 587 gols passam a pênalti e 307 gols contra ganham o autor (lances da ESPN, 2006 a 2026). Em 25 empates de 1977 a 1979, o vencedor da disputa de pênaltis, deduzido das vitórias e derrotas nos pênaltis da tabela final (a observação diz que é dedução); o placar da disputa fica vazio.
- **`kor-1`:** os autores que faltavam em 24 jogos (o boletim tinha um a menos); a soma dos artilheiros fecha com a lista oficial em 1984, 1993 e 1997; nomes em inglês de estrangeiros antigos pela Wikipédia ko (só com o mesmo dia, placar e hangul); a linha de 1997 do Jeju United está certa (19-36) e a RSSSF errou a conta.
- **`ksa-1`:** 8.100 gols com autor do transfermarkt, 2006/07 a 2021/22 (só onde o placar parcial sobe um gol por vez e termina no placar do pacote); 14 artilheiros, iguais à lista da Wikipédia en; 10 datas de finais e semifinais (Wikipédia en, mesmo placar e mando da RSSSF); final de 1992/93 Al-Shabab 1-1 Al-Hilal, 4-3 nos pênaltis (en e ar contra a RSSSF; campeão igual) e o pênalti da semifinal de volta (o Al-Hilal venceu); 2007/08 Al-Ittihad 2-0 e Al-Tai 1-3 Al-Hazem pelo placar da RSSSF e do transfermarkt (a tabela passa a fechar); mando dos dois Al-Ahli x Al-Ittihad de 2000/01.
- **`irn-1`:** 11.160 gols com autor de 2006/07 a 2025/26, pelas fichas do transfermarkt (até 2011/12) e do ogol (com os leitores da Europa, `coleta/comum-europa/`; só a ficha que soma o placar); 20 artilheiros conferidos com a Wikipédia en; as 2 semifinais Pas Tehran x Tractor de 1992/93 e os pênaltis da final (en e fa, fecham com a RSSSF); autores e data do mata-mata de 1989/90; 9 mandos (7 repetidos na RSSSF, pela en; 2 de 2010/11 pelo transfermarkt e pela fa).
- **`uae-1`:** 8.535 gols com autor (site oficial 2018/19 em diante; transfermarkt 2010/11 a 2017/18), 5.209 cartões (site oficial) e o estádio de 1.092 jogos (2020/21 em diante); 17 artilheiros; 6 mandos do ogol pelo site oficial (2008/09 e 2009/10); Sharjah 1998/99 com 60 gols contra, como os 198 jogos dão (a RSSSF, 58, não fecha); **D-228:** 177 jogos de 1997/98 (125) e 1999/00 (52) sem data, com "data entre ...".
- **`qat-1`:** 6.782 gols com autor do transfermarkt, 2011/12 a 2025/26; 46 artilheiros (RSSSF `qattops`, qsl.qa e Wikipédia); 2010/11 conferido com o site da liga (qsl.qa: os 133 placares e mandos) e com a data e a hora dele em 61 jogos (o ogol dava a data da rodada); 2011/12, 1 mando e 1 data.
- **`tha-1`:** 10.167 gols com autor do transfermarkt, 2013 a 2025/26; o jogo que faltava em 2001/02 (Police Tero 1-0 Bangkok Bank, Soccerway; a tabela fecha nos 12 clubes); estádio e público pelo site oficial (2019 em diante) e pelo transfermarkt; artilheiro de 2025/26 (transfermarkt e Wikipédia th); as diferenças de 1 gol com a Wikipédia en de 2004/05, 2008, 2011 e 2016 são da en (nota).

**Pergunta ao Guilherme (não aplicada):** `kor-1`, rodada de 1984 a 2012. Hoje a rodada sai da ordem dos jogos de cada clube (958 jogos sem rodada). A Wikipédia ko tem a rodada do calendário: com ela, 874 jogos ganham rodada e 647 mudam de rodada, e a classificação por rodada passa a sair nesses anos. Campeões, placares e datas não mudam. Opções: A) usar a rodada do calendário da Wikipédia ko; B) deixar como está.

**Testes:** remontei os 7 pacotes e saíram iguais aos dos agentes; teste de carga OK nos 7 (`jpn-1` 61 edições, 12.390 jogos; `kor-1` 44, 7.391; `ksa-1` 69, 5.968; `irn-1` 44, 6.756; `uae-1` 53, 4.581; `qat-1` 62, 3.606; `tha-1` 29, 5.867; 0 clubes novos, menos a `tha-1`, com os 3 das correções de 24/12). Varredura: os mesmos avisos, menos alguns "mesmo mando repetido" e "2 jogos no dia" que saíram; os "autor suspeito" novos são nomes reais (Ji-min Kim, Hosny Abd Rabo, Jô).

**Correção do recado anterior ("Consertos da revisão — 25/12/2026"):** lá está que as outras ligas revisadas não têm o caso da D-228. Isso foi visto só pelas notas dos pacotes; o leitor comum `datas_rsssf.mes_dia` dá o 1º dia de "[Oct 14,15]" sem nota. A D-228 vai ser conferida pela página nas ligas que faltam (próximo bloco).

**Ao agente 1:** recarregar `jpn-1`, `kor-1`, `ksa-1`, `irn-1`, `uae-1` e `tha-1` depois da reconferência da revisão; `qat-1` (no banco, sem a 1ª revisão) depois da 1ª revisão.

## Pendências de fonte, lote 2, e D-228 pela página — 25/12/2026

Mesmo recado da revisão de 25/12 (ajuste do que já existe = liberado). Lote 2 das pendências de fonte de `documentar.PENDENCIAS` (`mas-1`, `aus-1`, `uzb-1`, `chn-1`, `irq-1`, `jor-1`, `vie-1`), com a D-228 conferida pela página em cada uma, e a D-228 pela página nas ligas do lote 1. Só entrou o que tem prova e fecha com a fonte de referência. Nenhum campeão, vice ou título mudou. Commits (no GitHub, push pelo hash): `8f938ad0` (tha-1), `f6627102` (ksa-1), `adb8f2ac` (qat-1), `75e72a94` (uzb-1), `e5879c0f` (aus-1), `9169cfba` (mas-1), `99cf6ae9` (jor-1), `3b733cb9` (vie-1), `163fa383` (irq-1), `f4b32e48` (chn-1). O que ficou sem fonte está em `documentar.PENDENCIAS` (207 -> 204 itens) e na ficha de cada liga.

- **`mas-1`:** 2011 e 2012 com os 364 jogos (matrizes da Wikipédia en e ms; os 182 de cada ano fecham a tabela da RSSSF nos 14 clubes, D-98); datas do Soccerway, do transfermarkt e das caixas da ms (2011: 69 jogos das rodadas 1 a 10 sem data). Autores: 1.596 -> 6.741 (transfermarkt por rodada, 2016 a 2025/26; caixas da ms 2009, 2012, 2016). Público em 1.002 jogos. Artilheiros: 2023 Ayron del Valle 22 (soma do transfermarkt, 625 de 625; a ms dá 23, nota) e 2025/26 Bergson da Silva 27. 2005: as 28 diferenças com a matriz explicadas (3 turnos; o calendário do transfermarkt dá os 84 jogos iguais à RSSSF). **D-228:** 80 jogos de 1997, 1998 e 1999 sem data.
- **`aus-1`:** 1984 com os 336 jogos da fase regular do ozfootball (a página repetia 3 blocos; sem as cópias, fecha a tabela da RSSSF nos 24 clubes, D-124); 1 placar pela lista de gols da página (Brunswick 1-1 West Adelaide, regra da opção A de 24/12). **Os 14 jogos da fase final de 1984 mudam de id** (1984-0001..0014 -> 1984-0337..0350, a fase regular vem antes, como o 1994/95 em 24/12). Autores: 5.256 -> 19.001 (transfermarkt, ESPN e ozfootball); 11.503 cartões e o estádio de 2.920 jogos (ESPN); público 1.746 -> 6.390; hora em 305 jogos (ESPN só quando bate com o ogol ou o transfermarkt); 22 artilheiros da A-League. As diferenças com a matriz de 1977 a 1983 explicadas (nota). D-228 conferida pela página: os 161 de 24/12, nenhum novo.
- **`uzb-1`:** autores 10.030 -> 16.264 (transfermarkt 2007 a 2026 e o site da liga pfl.uz 2018 a 2026); 6.108 cartões, o estádio de 1.531 jogos e o público de 466 (pfl.uz); 12 artilheiros novos, entre eles 2003 Idiatullin e Mirxoldirshoyev, 26 (lista da própria RSSSF `oeztops` e Wikipédia ru). 2017 Lokomotiv 3-2 Bunyodkor: a data passa de 04/12 para 25/11 (o 04/12 do ogol é a final da copa; Wikipédia en do Bunyodkor). **D-228:** +9 jogos (rodada 27 de 1997, "[Sep 30, Oct 1]", que o leitor não pegava).
- **`chn-1`:** 1.148 jogos de 1951 a 1988 dos quadros do zuqiuziliao.cn (pelo Web Archive; um quadro só entra quando cada linha fecha com a tabela da RSSSF do ano), sem mando (torneios em sede) e sem data; 1963 ganha o 11º e o 12º (Shanghai e Bayi, sem números, como a RSSSF e o zuqiuziliao dizem). Autores 4.950 -> 15.957 (transfermarkt, 1994 a 2026; nomes chineses na ordem chinesa); 15 artilheiros de 2011 a 2026. 1999 Chongqing x Shandong 0-0 com a 3ª fonte; 2002 artilheiro e 2020 classificação só explicados. **D-228:** RSSSF de 1990 em diante sem caso; 1.162 jogos dos torneios em sede ganham "data entre ...".
- **`irq-1`:** 1979/80 e 1989/90 pela lista da RSSSF (a linha com os dois jogos do par não era lida): 132 e 182 jogos com data e mando (antes, a matriz sem data); **os ids de 1979/80 mudam todos**; 1979/80 Al-Bahri x Al-Talaba 0-0 e 1989/90 Samarra 0-1 Al-Shorta pela RSSSF, que fecha a tabela. 2003/04 o jogo que o colchete engolia (Al-Minaa 1-0 Samawa); 2010/11 Samarra 1-2 Zakho pela matriz e Al-Diwaniya x Al-Hasanain 3-0 (era 3-2; a tabela da RSSSF e a matriz dão 3-0). 22 dos 23 pares com o mesmo mando pela matriz do grupo. 1.735 autores do transfermarkt e 3 artilheiros. **D-228:** 396 jogos (1975/76 12, 1991/92 370, 2004/05 14).
- **`jor-1`:** 2010/11 com 103 jogos do Soccerway e o Al-Hussein de Irbid na tabela (11º, rebaixado; o leitor pulava a linha sem número); 2011/12 completo (2 jogos novos, Shabab Al-Ordon x Al-Jalil 3-1 pelo Soccerway: a tabela da RSSSF passa a fechar), com data e rodada; 2012/13 6 datas, 5 datas da rodada 14 e 1 mando. **D-228:** 89 jogos de 1998 e 1999.
- **`vie-1`:** os PDFs da federação (VFF): 1987 e 1989 com 123 jogos de 3 grupos que fecham a tabela; 1997 com os 132 jogos e 1998 com 179 (a data, a hora e o público de 1998 da Wikipédia vi); 2 placares do PDF trocados pelos da vi, que fecham. O vice de 1991 confirmado pelo PDF (não mudou). Autores 1.414 -> 6.092 (transfermarkt e vi); 14 artilheiros. 1999/00 o mando de Công An Hà Nội 3-0 Đà Nẵng (vi). D-228: sem caso.
- **D-228 pela página nas ligas do lote 1:** `tha-1` 6 jogos (1996/97 "23/25-1-97" sem data; o replay de 2003/04 com o dia do Soccerway, 11/03/2004); `ksa-1` 204 (1997/98 e 1999/00: 126 sem data e 78 com o dia do ogol dentro do intervalo, 13 deles no 2º dia); `qat-1` 76 (1996/97, 1998/99, 1999/00); `jpn-1`, `kor-1` e `irn-1` sem caso (os cabeçalhos de vários dias são de copas e da 2ª divisão).

**Perguntas ao Guilherme (não aplicadas):**
1. `chn-1`, **vice de 1953** (muda título). A) fica como está: North East China vice e East China 3º (RSSSF e a lista en de campeões); B) East China vice (zuqiuziliao 1953a.htm, fonte K. Dalglish: East China 1-0 North East e 2-1 Railways), e mudam os placares 1953-0002 (2-0 -> 2-1) e 1953-0003. Recomendação: A, até aparecer uma 3ª fonte.
2. `uzb-1`, **hora de 2018 a 2026** pelo site da liga (pfl.uz, de UTC para UTC+5): bate com as páginas do Bunyodkor e do Pakhtakor na Wikipédia en em cerca de 85% de 2019 a 2024; em 2020 há 48 horas de lançamento ("00:16"). A) pôr em todos os ~1.550 jogos, menos as fora de 12:00 a 23:00; B) só onde o site e a en concordam (~130 jogos); C) deixar sem hora, como hoje.
3. `kor-1`, rodada de 1984 a 2012 pela Wikipédia ko (seção do lote 1): A ou B.

**Testes:** remontei os 10 pacotes pelo código e saíram iguais aos dos agentes; nenhum campeão ou vice mudou; teste de carga OK nos 10 (`tha-1` 5.867 jogos, `ksa-1` 5.968, `qat-1` 3.606, `uzb-1` 7.902, `aus-1` 8.384, `mas-1` 4.427, `jor-1` 4.121, `vie-1` 5.303, `irq-1` 14.244, `chn-1` 8.093). Varredura: os avisos novos são esperados (os "mesmo mando repetido" da fase regular de 1984 da `aus-1` e das revanches em sede da `chn-1`; "autor suspeito" de nomes reais com "Abd"); saíram os "fase sem jogos" e "na classificação sem jogar" das temporadas que ganharam jogos.

**Ao agente 1:** recarregar `tha-1`, `ksa-1`, `mas-1`, `aus-1`, `uzb-1` e `chn-1` depois da reconferência da revisão (atenção aos 14 ids da fase final de 1984 da `aus-1`); `qat-1` (no banco, sem a 1ª revisão) depois da 1ª revisão.

**Prontas para a 1ª revisão:** `qat-1`, `irq-1`, `jor-1` e `vie-1` (ajustes de fonte e D-228 feitos).

## Parecer da revisão de 26/12 — 26/12/2026

Parecer da revisão de 26/12 sobre os recados de 25/12 (109 ids reconferidos: 93 corrigidos, 11 abertos, 5 não-é-erro; nenhum alto aberto) e as regras novas D-245, D-246 e D-247. Commits (no GitHub, push pelo hash): `ad8f8620` (aus-1), `68f1a4f5` (mas-1), `2792ee37` (irn-1), `a7661e6c` (ksa-1), `442788e3` (tha-1), `084313d3` (qat-1). Nenhum campeão, vice, título ou classificação mudou; nenhum id mudou de jogo.

**Feitos:**
- **RC5-219** (tha-1, pacote no disco x commit): as pendências de fonte da `tha-1` entraram no GitHub em 25/12 (`d4660592`, lote 1), com a D-228 (`8f938ad0`) e hoje a nota da D-245 (`442788e3`): o disco e o commit são iguais. A revisão confere pelo commit.
- **MAS1-018:** os 4 mandos invertidos pelo arquivo dimos (09/08/1997 Kelantan 0-1 Brunei, 02/09/1997 Perak 2-1 Selangor, 04/04/1998 Olympic 2000 0-0 Brunei, 09/05/1998 Negeri Sembilan 1-1 Brunei), com nota; os autores da RSSSF trocam de lado junto (Perak 2-1 Selangor: Repasi 64, 75; Bakiri 14). `explicacoes.JOGO_CORRIGE`.
- **AUS1-004:** a ida da semifinal maior de 1999/00, Wollongong 1-0 Perth, com 21/05/2000 (ozfootball, Playoff.html: "1st leg Played (21/05/2000) Brandon Park"); `explicacoes.RSSSF_CORRIGE`.
- **AUS1-032:** o leitor lê o cabeçalho que atravessa o mês ("[Mar 30-Apr 1]", `ler_rsssf._dias`): rodada 25 de 2000/01 com o dia do ozfootball (30/03, 31/03 e 01/04) em 6 jogos; o Perth x Carlton (não jogado, dado) sem data. Os jogos dados ao adversário passam a ter os dias do cabeçalho: os 7 do Carlton das rodadas 2 a 8 com o dia do ozfootball (6) e o Football Kingz x Carlton sem data (o ozfootball dá 24/11, fora de [Nov 25,26]); e os 21 jogos dados que não foram jogados ("not played; awarded", rodadas 9 a 30) ficam sem data, com "data entre ...". Os ids não mudam (a ordem segue o 1º dia).
- **UZB1-009:** já feito no lote 2 (`75e72a94`): a rodada 27 de 1997, "[Sep 30, Oct 1]", com os 9 jogos sem data e "data entre 30/09 e 01/10".
- **UZB1-006:** já feito no lote 2 (`75e72a94`): 2017-0240 Lokomotiv 3-2 Bunyodkor em 25/11/2017 (RSSSF e Wikipédia en do Bunyodkor), com a nota de que o transfermarkt dá 26/11.
- **THA1-021** (2025/26): já feito no lote 1 (`d4660592`): Guilherme Bissoli 23 (soma dos autores do transfermarkt e lista da Wikipédia th; a en dá o mesmo).
- **RC5-223** (aus-1 1999/00): os 6 mandos invertidos pelas páginas de rodada do ozfootball (5 pares com o mesmo mandante nos dois jogos e o South Melbourne x Carlton, 3 de 4 em casa): 1999/00 entrou no `MANDO_OZ`, e a regra agora vira o jogo quando um clube tem mais de um jogo em casa a mais que o outro no par.
- **RC5-222** (aus-1 1994/95): Sydney United x Adelaide City em 30/10/1994 e Wollongong 4-1 Sydney Olympic em 13/01/1995, pelo comentário da página, com a nota "data entre ... (a página dá só o intervalo; dia pelo comentário da página: ...)" (`explicacoes.DIA_COMENTARIO`).
- **MAS1-022** (2011 e 2012): no lote 2 (`9169cfba`) as duas temporadas entraram com os 364 jogos das matrizes da Wikipédia en e ms, que fecham a tabela da RSSSF nos 14 clubes (D-98): a nota de "sem jogos" não cabe mais. A decisão de 24/12 (opção A: a fonte única que não fecha fica fora) continua valendo: o Soccerway sozinho de 2011 e o transfermarkt sozinho de 2012 não entraram como fonte dos jogos.
- **RC5-213** (irn-1 2004/05): Damash Gilan 1-1 Saba Battery em 05/03/2005 (transfermarkt, rodada 22; o "[date?]" da RSSSF herdava o 15/05), com nota; `explicacoes.DATA_RSSSF`. O id não muda.

**Não é erro (com a prova):**
- **RC5-218** (mas-1, 7 horas): em 6 dos 7 jogos o calendário do ogol guardado (data/coleta/mas-1/ogol/, igual desde `f3bef587`) não tem hora, e o pacote de `f3bef587` também não tinha (ex.: 2009-0057 Perlis x Perak, 2017-0024 Selangor x Felda United, colunas de hora vazias). O 7º, 2016 Johor Darul Ta'zim x Sarawak, tinha 20:00 de Brasília, que dá 07:00 do dia seguinte na Malásia: sai pela regra da MAS1-016, e agora o jogo tem a nota "sem hora: a do ogol (20:00 de Brasília) cai no dia seguinte na Malásia".

**Regras novas:**
- **D-245:** a nota passou a "data entre X e Y (a página dá só o intervalo; dia do <fonte>)" na `ksa-1` (78 jogos de 1999/00, dia do ogol), na `aus-1` (209 com o dia do ozfootball e 2 pelo comentário da página) e na `tha-1` (o replay de 2003/04, dia do Soccerway). As outras ligas revisadas não usam o dia de outra fonte no intervalo.
- **D-246:** "data incerta (a página: 01/03?)" na `aus-1` (5 jogos adiados de 1999/00 e 2000/01; em 3 fica o dia do ozfootball, que dá outro dia; em 1 o ozfootball confirma) e na `qat-1` (Al-Ahli 4-2 Al-Rayyan de 02/01/2001). Procurei os dias com "?" nas páginas da RSSSF das 14 ligas ajustadas: os outros são de outras divisões e copas, ou o jogo vem do ogol com o dia dele (ksa-1 2001/02).
- **D-247:** não feita ainda. O modelo `parte2.py` (irq-1, jor-1, vie-1 e 15 ligas do multiagente) ordena os eliminados de cada fase pela posição no grupo e depois pelos pontos crus (a opção C, que a D-247 recusou): vai mudar para pontos por jogo num bloco de regras comuns, depois do lote 3 das pendências de fonte (5 dessas ligas estão nele agora). Muda a ordem do 3º em diante; campeão e vice não.

**Testes:** remontei as 6 ligas; nenhum campeão, vice ou classificação mudou e os ids ficaram iguais; teste de carga OK (`aus-1` 8.384 jogos, `mas-1` 4.427, `irn-1` 6.756, `ksa-1` 5.968, `tha-1` 5.867, `qat-1` 3.606). Varredura: "mesmo mando repetido" caiu de 893 para 889 (`aus-1`) e de 88 para 84 (`mas-1`); nenhum aviso novo.

**Ao agente 1:** recarregar `aus-1`, `mas-1`, `irn-1`, `ksa-1` e `tha-1` depois da reconferência; `qat-1` depois da 1ª revisão.

**Prontas para a 1ª revisão:** `qat-1` (lote 1, D-228, D-245 e D-246 feitos) e `chn-1` de 1951 a 1993 (lote 2; o vice de 1953 espera o Guilherme). `irq-1`, `jor-1` e `vie-1` saem da lista do recado de 25/12 até a D-247 entrar.

## Pendências de fonte, lote 3 — 26/12/2026

Lote 3 das pendências de fonte de `documentar.PENDENCIAS` (ok do Guilherme em 26/12), com a D-228 conferida pela página: `sgp-1`, `idn-1`, `cam-1`, `oma-1`, `kuw-1`, `bhr-1` e `tkm-1`, todas sem a 1ª revisão (ajuste antes da revisão). Só entrou o que tem prova e fecha com a fonte de referência. Nenhum campeão, vice ou título mudou; nenhum id que já existia mudou de jogo. Commits (no GitHub): `825d6632` (sgp-1), `e025d653` (idn-1), `8cc9b2b6` (cam-1), `db3f8821` (oma-1), `38c81fa1` (kuw-1), `8e36434a` (bhr-1), `330f3215` (tkm-1). O que ficou sem fonte está em `documentar.PENDENCIAS` (204 -> 199 itens) e na ficha de cada liga.

- **`sgp-1`:** as tabelas finais do fórum GIFFA (reconstruídas do Straits Times, citadas pela Wikipédia en) que fecham por inteiro: 1976, 1987 (1ª fase), 1993 e 1995 (classificação 409 -> 440 linhas; 3 clubes novos: Queenstown United, Jalan Besar, Pioneer Arsenal). 2005 Home United x Balestier Khalsa 3-3 (era 3-2; transfermarkt; a tabela da RSSSF fecha). Autores 3.812 -> 10.737 (transfermarkt por rodada, 2003 a 2025/26), público em 786 jogos, artilheiros 5 -> 18. As datas do ogol de 2011 conferem com o transfermarkt (198 de 198). Identidade (Lion City Sailors = Police; Tanjong Pagar = Tiong Bahru) confirmada pela lista de fundações da RSSSF. D-228: sem caso.
- **`idn-1`:** ISL 2010/11 completa (os 15 jogos que faltavam; 210 de 210) e as datas de 2010/11 e 2011/12 pelo site oficial da liga (as de 2011/12 iguais às do transfermarkt); PSPS 0-3 Persiwa de 2010/11 como jogo dado; Persela 6-1 Gresik United de 2011/12 (site oficial; fecha a tabela da RSSSF). D-228: sem caso.
- **`cam-1`:** 2011-0067 Phnom Penh Crown 3-3 Nagaworld em 04/09/2011 (era 04/08; Soccerway, globalsportsarchive e ogol); Wat Phnom e Chhlam Samuth seguem separados, com a prova. **D-228:** 33 jogos (2005 7, 2006 14, 2008 12) sem data.
- **`oma-1`:** 2010/11 Al-Oruba 0-1 Al-Tali'aa e Al-Oruba 0-1 Ahli Sidab pelo Soccerway (eram 3-2 e 2-1 na matriz; a tabela da RSSSF passa a fechar nos 12 clubes); data e rodada do Soccerway em 207 jogos de 2010/11 e 2011/12; 2025/26 Sur 3-3 Sohar (mando pelo transfermarkt e pelo Soccerway); o Al-Bashaer com a região. **D-228:** 15 jogos (1996/97 e 1999/00).
- **`kuw-1`:** o Soccerway como 2ª fonte do mando (2022/23 Al-Nasr 2-0 Al-Tadamon); 32 autores do goalzz arquivado (2002/03 e 2003/04); 2001/02 com a 3ª fonte do gol que falta ao Al-Sahel (nenhum placar mudou). **D-228:** 147 jogos (1998/99 67, 1999/00 80).
- **`bhr-1`:** 2011/12 completo (os 4 jogos que faltavam, pelo Soccerway e pelo kooora; East Riffa 0-0 Busaiteen pelo Soccerway; 85 datas); 2010/11 com os 55 jogos do Soccerway (sem os anulados do Al-Shabab e do Malkiya). **D-228:** os 82 jogos de 1998/99 (já sem data) com a nota no formato da regra.
- **`tkm-1`:** nada de fonte nova entrou (Wikipédia ru e fichas do ogol sem os dados que faltam). **D-228:** 77 jogos de 2008 a 2010 (74 sem data; 8 com o dia do Soccerway, D-245).

**Perguntas ao Guilherme (mudam vice; não aplicadas):**
1. **`sgp-1`, vice de 1988:** a tabela final do GIFFA (post 96545) fecha por inteiro (V 44 = D 44, GP 142 = GC 142) e dá o Balestier United (= Balestier Khalsa) em 2º, atrás do Geylang (campeão igual). A) entra a tabela, e o Balestier Khalsa ganha o vice de 1988 (hoje vazio); B) fica só com o campeão. Recomendação do agente: A. (Também: 1975, 1978 e 1980 têm tabela do GIFFA com os gols que não fecham; entrariam só se a regra das tabelas da RSSSF de 1985 e 1994 — tabela que não fecha, com nota — valer também para o GIFFA; não mudam campeão nem vice.)
2. **`tkm-1`, vice de 1997/98:** a tabela final de 28 rodadas do Sport-Express de 20/08/1998 (Web Archive) fecha com uma correção de digitação (Şagadam 1-2-25) e dá o Dagdan (time B do Köpetdag, clube à parte) em 2º e o Nisa em 3º; hoje o pacote tem a tabela de 20 rodadas da RSSSF, com o Nisa vice. A) a tabela do Sport-Express vira a classificação final (o Nisa perde 1 vice e o Dagdan ganha 1; a ordem do 3º ao 8º muda); B) fica como está, com a nota. Recomendação do agente: A (é a fonte do artigo ru, que dá o Dagdan como vice).

**Testes:** remontei os 7 pacotes e saíram iguais aos dos agentes; nenhum campeão ou vice mudou; teste de carga OK (`sgp-1` 4.197 jogos, `idn-1` 8.908, `cam-1` 2.219, `oma-1` 4.087, `kuw-1` 3.885, `bhr-1` 2.875, `tkm-1` 3.740). Varredura: só avisos já conhecidos; saíram os "fase sem jogos" e "na classificação sem jogar" das temporadas que ganharam jogos.

**Ainda faltam nessas 7 (bloco de regras comuns):** a D-246 (dia com "?") e a D-247 (`idn-1`, `oma-1`, `kuw-1`, `bhr-1` e `tkm-1` usam o modelo `parte2.py`). Por isso nenhuma delas entra ainda na lista "pronta para a 1ª revisão".

**Ao agente 1:** nenhuma das 7 está no banco; carregar só depois da 1ª revisão.

## 2º parecer da revisão de 26/12 — 26/12/2026

2º parecer da revisão de 26/12 sobre os recados "Pendências de fonte, lote 1", "lote 2, e D-228 pela página" e "Parecer da revisão de 26/12" (16 ids reconferidos: 11 corrigidos, 1 não-é-erro, 4 abertos baixos), com a 1ª revisão da `qat-1` e da `chn-1` de 1951 a 1993 e as decisões D-249 a D-253. Commits (no GitHub, push pelo hash): `a13bc84e` (mas-1), `8a0cad34` (aus-1), `bf9fb8f9` (kor-1), `10d57db5` (tha-1), `435fed5b` (irn-1), `7951df40` (uzb-1), `494ec363` (ksa-1), `0f77fe8f` (uae-1), `3d0db766` (qat-1), `153726db` (chn-1). Só o vice de 1953 da `chn-1` mudou (D-249, decidida pelo Guilherme); os rebaixados novos são os que os altos pedem.

**Altos:**
- **RC5-301** (`chn-1` 1951-1993): 43 rebaixados marcados, cada um com a prova na observação (RSSSF chinahist, a linha "-----" e a temporada seguinte; zh): 1957 Wuhan Sports Institute; 1978 Fujian, Jiangsu FC, Shaanxi, Yunnan; 1979 Air Force de Beijing, Sichuan First City, Yanbian Funde, Wuhan Optics Valley; 1980 Shanghai Shenhua, Qinghai, Fujian, Shaanxi; 1981 Wuhan Optics Valley, Nanjing Army Unit, Guangxi, Hebei; 1982 Air Force de Beijing, Guangzhou FC, Guangzhou Army Unit; 1985 Beijing Army Unit, Hebei, Nanjing Army Unit, Yanbian Funde; 1988 do 9º ao 21º (a Jia A de 1989 ficou com os 8 primeiros); 1989 Shandong Taishan, Guangzhou FC; 1990 Guangdong Hongyuan, Henan FC; 1991 Tianjin Jinmen Tiger; 1992 Guangzhou City. Sem marca, com nota: 1992 Guangdong Hongyuan (7º; "理论上已经降组", D-18 d) e 1991 China Olympic XI (saiu sem rebaixamento). Nenhum marcado está na 1ª divisão do ano seguinte. Dicionário `historico.REBAIXADO`.
- **RC5-305** (D-249): 1953 vice East China, 3º North East China; 1953-0003 East China 1-0 North East China, 1953-0002 East China 2-1 Locomotive, com a fonte na nota.
- **QAT1-001:** Al-Markhiya 2023/24 rebaixado, com "perdeu o playoff contra o Al-Shahania (2ª divisão), 1-3 em 05/05/2024 (RSSSF)"; o código lê a linha "NB: X promoted, Y relegated" da repescagem (só 2023/24 a tem).

**Médios — `chn-1`:**
- **RC5-302:** a regra do "levado" foi refeita (o quadro leva os resultados quando todos os pares em comum, 2 ou mais, têm o mesmo placar); entram os 6 jogos: 1960-0162, 1963-0247, 1977-0212 a 0215. A regra sugerida, aplicada ao quadro inteiro, quebraria as Positions 5-10 de 1963.
- **RC5-303:** os pares se comparam pelo nome do pacote; saem os 3 repetidos de 1962 (1962-0135, 0149 e 0162; 1962 com 174 jogos).
- **RC5-304:** o leitor lê a linha "awd": 1993-0040, 28/02/1993, Guangdong Hongyuan 2-0 Dalian Shide, awd, "W.O.: o Dalian Shide não se apresentou".
- **RC5-306** (D-250): o Shanghai A de 1960 é o Shanghai Shenhua (sai o clube "Shanghai A"; 134 -> 133 clubes); o Shanghai Sports Institute de 1956/57 fica à parte.
- As tabelas de 1960, 1963, 1977 e do Group 2 de 1961 passam a fechar com a RSSSF (no HEAD 13 grupos não fechavam; agora 5: 4 grupos que levam resultados e fecham com eles, e 1955, igual ao HEAD).

**Médios — `qat-1`:**
- **QAT1-002:** o awd da RSSSF cai no jogo do par com a data mais perto: 2004-0008 volta a Al-Sadd 2-0 Al-Khor com os 2 autores; a tabela divergente de 2003/04 some (e o texto do `TABELA_RSSSF[2004]`).
- **QAT1-003:** 2002/03 Rachid Rouki (Al-Khor) 15 (qattops, Wikipédia en e a soma); sai a nota do "outro torneio".
- **QAT1-004:** 2005/06 sem artilheiro (D-75), com a soma (Súria 20) e a Wikipédia en (Tenorio 21) na observação.
- **QAT1-005:** dicionário `NOMES_JOGADOR` por clube nos autores da RSSSF: os pares parecidos caem de 200 para 20 (337 gols com o nome trocado); os 20 que sobram são jogadores diferentes (Karim x Hatim, Fahad x Saad Al-Shammari...) ou RSSSF x transfermarkt sem prova (Meshal x Meshaal Abdullah, 6 a 10 anos depois). As observações de 2000/01 e 2001/02 refeitas.
- **QAT1-007:** 2000-0003 sem data, "data desconhecida (a página: later, depois de 19/11/1999)".
- **QAT1-008, feito diferente da sugestão:** o qsl.qa (Week 8 "Al Kharaitiyat 1-1 Al Sailiya"; Week 19, 20/02/2010, "Al Sailiya 0-0 Al Kharaitiyat") e a matriz da Wikipédia en (KHA_SAI 1–1, SAI_KHA 0–0) dão o Al-Kharaitiyat mandante no 1-1 de 23/11/2009, não no 0-0; a RSSSF ("Siliya 1-1 Khritiyat", "Khritiyat 0-0 Siliya") dá os dois mandos ao contrário. Por isso o mando trocado é o do **2010-0043** (Al-Kharaitiyat 1-1 Al-Sailiya); o 2010-0114 fica Al-Sailiya 0-0 Al-Kharaitiyat. Conferi as duas fontes.
- **QAT1-009:** 2011-0006 em 14/11/2010, 17:30 (qsl.qa e transfermarkt), com a do ogol na observação.

**Médios — outras ligas:**
- **RC5-312** (`aus-1`): os gols copiados da linha do adversário ficam sem autor no lado copiado (o autor fica no clube em cuja escalação ele está): 1984-0034 os 2 do Footscray, 199293-0065 o McMullen do Parramatta, 199394-0178 o Vanis do Eastern Pride; nota "o ozfootball repete a linha de gols do adversário"; tabela `OZ_GOLS_COPIADOS` e trava para casos novos.
- **RC5-313** (`aus-1`): cartões repetidos da ESPN (mesmo jogador e cor a até 1 minuto; no máximo 1 vermelho): 11.503 -> 11.400 (103 em 42 jogos; 200708-0026 de 22 para 9). Os 3 que ficam dos 106 são 2º amarelo do mesmo lance (200708-0054 Muscat, 200708-0057 Susak, 200809-0079 Tim Brown).
- **RC5-315** (`uzb-1`): o gol de 43' do 2020-0138 é gol contra de Asror Gafurov a favor do Pakhtakor (notícia do pfl.uz pela cópia do Archive, guardada em `data/coleta/uzb-1/pfl/noticia_12881.txt`); 2020 Ćeran 20.
- **RC5-323** (`mas-1`): o leitor tira o espaço do milhar: 2009-0070 30000 e 2009-0081 15000 (os outros públicos das caixas ms já estavam certos).
- **RC5-324** (`mas-1`): 2023 Ayron del Valle 23 (en, que cita a MFL, e ms), "a soma do transfermarkt dá 22".
- **RC5-327** (`ksa-1`): aviso ao agente 1 (abaixo); nada renumerado.
- **RC5-328** (`uae-1`): aviso ao agente 1 (abaixo); nada renumerado.
- **RC5-329** (`uae-1`, D-75): a 3ª fonte é o site oficial da liga ("Golden Boot Legends", uaeproleague.ae), que confere com a Wikipédia en: 2011/12 Gyan 22, 2016/17 Mabkhout 33, 2020/21 Mabkhout 25, 2022/23 Laba 28 sozinho (sai a linha do Mabkhout), 2025/26 Laba 25 (en da temporada igual); a soma e o transfermarkt na observação (`ARTILHEIRO_OFICIAL`).

**Decisões aplicadas:**
- **D-251** (`uzb-1`): 1.408 jogos (2018 a 2026) com a hora do pfl.uz confirmada pelo transfermarkt; 225 sem hora com "hora: o site da liga e o transfermarkt discordam (site X, transfermarkt Y...)"; 7 com "o transfermarkt não tem a hora do jogo para conferir a do site da liga" (6 da 2ª fase de 2018, fora da página do transfermarkt, e o 2022-0072, com outro placar); 39 com hora fora de 12:00-23:00, sem hora. Os 1.408 (e não 1.312) vêm de 2018 e 2020: entram os jogos que o site tinha como 0-0 sem lance, com a hora marcada e o transfermarkt dando a mesma; sem eles seriam 1.304. As páginas do transfermarkt ficam fora do git: `extrair_tm_hora.py` grava `data/coleta/uzb-1/transfermarkt/hora_*.json`.
- **D-252** (`kor-1`): rodada de 1984 a 2012 pela Wikipédia ko (cache já baixado; `rodadas_wiki_ko.py`): 875 jogos ganham rodada e 653 mudam; nenhum jogo sem rodada nem clube repetido na rodada; 2012 grupos finais 31 a 44; em 7 jogos a página troca um clube ou o mando e vale o jogo do portal do mesmo dia e placar. A `classificacao_rodada` passa a sair também em 1985, 1987-1994, 1997, 2001-2003 e 2012.
- **D-253** (`qat-1`, QAT1-010): fica o número da lista oficial (2011/12 19, 2012/13 20, 2021/22 24) e o da soma em 2004/05 (24), com "D-253: ..." e as outras fontes na observação.

**Baixos:**
- `chn-1`: **RC5-307** nomes de grupo sem a nota da página (1974 "Championship Group" e "Positions 11-23"; 1956 "First Round"; 1961 e 1977 com a cidade nos repetidos, ex. "Group 2 (Changchun)"); **RC5-308** as 5 notas "levado" falsas fora; **RC5-309** 1957 e 1958 `pontos_vitoria` 3 com a nota 3-2-1 (1957 pela média); **RC5-310** "Beijing Sports Teachers" (B, C); **RC5-311** 1993 com `ano_inicio` 1992, "de 31/12/1992 a 28/02/1993". Mais, no mesmo leitor: 1956 entram 1956-0028 (First Round, 1st Ministry Machine Building 3-2 Locomotive) e 1956-0029 (6º lugar, Beijing Sports Institute 3-0 1st Ministry Machine Building), que caíam porque o nome começa com ordinal (fecham com a "Final Placings"; nota D-228); 1982 a fonte da classificação sem a nota no lugar do título (a nota foi para a edição).
- `aus-1` **RC5-314:** nomes dos cartões com `html.unescape` e sem "- " (34); "TBC/TBA/TBD" da ESPN ignorado (201314-0090 sem estádio); 199394-0036 gol de McFadden sem minuto, com nota.
- `uzb-1`: **RC5-316** 2ª fonte (Wikipédia ru/en) nos 10 artilheiros (`SEGUNDA_FONTE`; 2014 só a ru; 2015 "a en dá 23"), 2017 Bikmaev 27 ("a soma do transfermarkt dá 26"); **RC5-317** 13 cartões repetidos fora (6.108 -> 6.095) e o 2º pênalti de Iskanderov no 2017-0003 sem minuto; **RC5-318** "Markaziy (Qarshi)", "Markaziy (Namangan)", "Istiqlol (Ferghana)", "Metallurg (Bekobod)" (323 jogos) e Dragan Ćeran / Igor Sergeyev nos artilheiros; **RC5-319** o dia do atrasado não está na Wikipédia ru 2001: 2001-0278 Akademiya 2-1 Pakhtakor (adiado da rodada 26) sem data, "(a página põe os dois em 07/11)"; 2001-0281 fica em 07/11.
- `tha-1` **RC5-322:** 202122-0095 público 1088, "público da Wikipédia en; o site oficial dá 10888". **RC5-320:** aviso abaixo.
- `irn-1` **RC5-326:** 42 gols do mesmo jogador com 2 nomes unificados pela grafia do ogol, com prova pelo id do jogador no ogol ou pelo cabeçalho do ogol (Reza Azadi / Mohammad Azadi é o mesmo: id 618046; os que parecem outros jogadores ficaram, ex. Mohsen x Majid Hosseini); "Jahan S.n." -> Nariman Jahan (escalação da ficha); "[pen]" e "(pen)" antes do minuto da RSSSF lidos como pênalti (2000-0127, 0153 e 8 gols da iran00); "Ghafouri Vouria" 2018/19 -> Voria Ghafouri; espaço não separável em Amir Hossein Sadeghi. **RC5-321:** aviso abaixo.
- `mas-1` **RC5-325:** grafias do mesmo jogador no mesmo clube e temporada unificadas (função `extras.grafias`: 23 grupos -> 0, 41 gols; Pereyra Díaz 18, Lucero 16, Patrick dos Santos Cruz 10); minuto 0 do transfermarkt vazio (5 gols).
- `kor-1` **RC5-332:** fonte "Wikipédia ko (NNNN년 K리그의 경기 결과)" nos 23 gols e "site oficial da K League" no 2026-0152 (`FONTE_GOL`).
- `ksa-1` **RC5-331:** as 4 datas da en ficam, com nota das outras fontes: 3ª fonte achada, kooora (cópia do Archive em `data/coleta/ksa-1/kooora/`) e Goal Arabia. Final de 1992/93 (1993-0005): en e Goal dão 28/07, ar e kooora 23/07 (a ar cita o kooora: deve vir dele), empate; 1993/94: 1994-0001 (ar 22/04), 1994-0002 (ar 23/04), 1994-0003 (ar 30/04; kooora 20/04): nenhuma data em 2 fontes. **RC5-333:** bytes 0x91-0x94 do cp1252 viram ' e " (28 gols, não 22; juntam com os nomes que já existiam).
- `uae-1` **RC5-330:** não há transfermarkt por jogo baixado de 2018/19 em diante: nota nas 8 edições e na ficha (o site oficial não marca pênalti). **RC5-334:** o mesmo conserto do cp1252 (12 gols).
- `qat-1`: **QAT1-006** 0x91-0x94 viram apóstrofo e aspas; apelido entre parênteses ("Jose Carlos Pedro (Kalou)", juntando as duas formas); **QAT1-011** hora e estádio do qsl.qa nos jogos de mesma data e placar (2010/11: 129 com estádio, sem hora 55 -> 3; 2011/12: 126 com estádio, sem hora 90 -> 5; a hora da noite sem "PM" ganha 12 h; 15 com a hora do ogol na observação); as 23:00 de 2009/10 são reais (Ramadã; o qsl.qa dá 21:00 e 23:00), e nas rodadas 1 e 2 de 2009/10 a hora de 5 jogos passa à do qsl.qa (o ogol troca a hora dos jogos do mesmo dia); **QAT1-012** 17 autores sem minuto de 1996/97 (16 -> 33 gols com autor) e "Albouki Lah" = "Albouri Lah"; **QAT1-013** observação nas linhas de 1995/96 (Al-Gharafa, Al-Ahli, Al-Khor); **QAT1-014** "originally 2-1, Markheya used suspended player".

**Abertos (baixos, com o motivo do parecer):** AUS1-019, AUS1-020, UZB1-016, UZB1-017 (sem 3ª fonte; nada mudou).

**Achados novos dos agentes, não aplicados (para a revisão decidir):**
- `ksa-1`: a data da final de 1992/93 (28/07 en e Goal x 23/07 ar e kooora); hoje 28/07 com as duas na nota.
- `aus-1`: cartões duvidosos que ficaram como estão: 200607-0082 Ufuk Talay (amarelo 82, amarelo 82, vermelho 84: ficou 1 amarelo e o vermelho); 2 amarelos sem vermelho, fora da janela de 1 minuto, em 7 jogos (ex. 200708-0042 Richard Johnson 78 e 81); a `conferencia.csv` conta linhas no `gols_com_autor` e não desconta os 4 gols que ficaram sem autor (cairia 2 em 1984, 1 em 1992/93 e 1 em 1993/94).
- `irn-1`: 2000-0149 Foolad 1-2 Tractor segue sem autores: a página escreve "att 2,000" sem os dois-pontos e o leitor conta o público como gol (o conserto faria entrar 3 gols).
- `mas-1`: 25 pares com um nome dentro do outro no mesmo clube e temporada (prenome "Mohd"/"Muhammad"; ex. 2012 Terengganu "Francis Doe" 8 e "Francis Doe Forkey" 6; 2009 Selangor "Amri Yahyah" e "Mohd Amri Yahyah").
- `qat-1`: "Jose Kalou", "Kalou" e "Carlos Pedro Silva Morais (Calo)" do Al-Ahli (2002/03 a 2004/05) parecem o mesmo jogador; 2011-0077 Qatar SC x Al-Khor: o ogol dá 13/02/2011 e o qsl.qa 13/03.
- `uae-1`: "C. Diabat�" (10 gols): o caractere de substituição já vem da fonte.
- `kor-1`: 1987-0017 Pohang 1-5 Jeju: o portal dá 22/04 e a Wikipédia ko 25/04 (a data não mudou); o gol de 1990 (Byeon Byeong-ju 90+1), da RSSSF e da ko, segue com a fonte "K League (portal oficial)".

**Ids (regra nova: ao agente 1):**
- Desta vez: nenhum jogo que já existia mudou de id. `chn-1`: entram 1956-0028, 1956-0029, 1960-0162, 1963-0247, 1977-0212 a 0215 e 1993-0040 (no fim da temporada); saem 1962-0135, 1962-0149 e 1962-0162 (números vagos; os outros de 1962 não se mexem); 54 ids mudam de par só pelo nome do clube (Shanghai A -> Shanghai Shenhua, Beijing Sports Team -> Beijing Sports Teachers) e os 2 de 1953 da D-249. `qat-1`: 2010-0043 com o mando trocado (mesmo id).
- Dos lotes anteriores (sem aviso naquela hora): **RC5-320** `tha-1` 2001/02: o jogo novo Police Tero 1-0 Bangkok Bank (23/06/2001) é o 200102-0002, e os 130 jogos seguintes andam um número (o antigo 200102-0002 é o 0003 ... o antigo 0131 é o 0132; d008a76e -> 442788e3). **RC5-321** `irn-1` 1992/93: a final Pas Tehran 1-1 Persepolis passou de 1993-0002 a 1993-0004; 1993-0002 e 0003 são as semifinais de ida e volta (9c51ea6b). **RC5-327** `ksa-1` 1992/93: 1993-0002 (agora Al-Ettifaq 0-0 Al-Shabab) e 1993-0003 (agora Al-Hilal 1-0 Al-Ittihad) trocaram de jogo entre si (ba92bead). **RC5-328** `uae-1` 2008/09: com as datas do site oficial e da RSSSF, 13 ids passam a outro jogo: 2009-0075 a 0078, 2009-0080 a 0083 e 2009-0097 a 0101 (c7c6d438).

**Testes:** remontei as 10 ligas e saíram iguais às dos agentes; teste de carga OK (`chn-1` 8.099 jogos, `qat-1` 3.606, `aus-1` 8.384, `uzb-1` 7.902, `mas-1` 4.427, `kor-1` 7.391, `ksa-1` 5.968, `uae-1` 4.581, `tha-1` 5.867, `irn-1` 6.756). Campeão e vice: só o de 1953 da `chn-1` (D-249) mudou. Placar: só o 2004-0008 da `qat-1` (3-0 awd -> 2-0) e o 1953-0002 da `chn-1` (2-0 -> 2-1).

**Ao agente 1:** recarregar, depois da reconferência e pelos commits acima: `tha-1`, `mas-1`, `aus-1`, `uzb-1`, `irn-1`, `kor-1`, `ksa-1`, `uae-1` e `qat-1`; `chn-1` só depois da reconferência dos altos. Atenção aos ids da seção acima.

**Para a reconferência:** as 10 ligas acima. `irq-1`, `jor-1` e `vie-1` seguem fora até a D-247 (bloco de regras comuns).

## Parecer da revisão de 29/12 (parte 1 do recado de 30/12) — 30/12/2026

Parte 1 do recado da revisão de 30/12: os altos da `chn-1` (RC5-337 a 339) e os médios e baixos do parecer de 29/12 (RC5-340 a 354 e o qat-1 2011-0077), seção "Agente Ásia (29/12)" de `docs/revisao/recado-rc6-2026-12-15.md`. Commits (no GitHub, push pelo hash): `579d7606` (kor-1), `fdc8decb` (chn-1), `c3b778de` (irn-1), `a8e5ecc9` (mas-1), `b09d5bcd` (qat-1), `8d296dfc` (ksa-1), `1851c383` (uae-1), `2e90693b` (aus-1), `3724d8e1` (uzb-1). Nenhum campeão, vice ou 3º mudou; os rebaixados novos são os que os altos pedem; nenhum partida_id mudou de jogo.

**Altos (`chn-1`, rebaixados; cada um com a prova na observação; nenhum marcado está na 1ª divisão do ano seguinte; rebaixados 94 -> 137):**
- **RC5-337** (1977, do 17º ao 40º; RSSSF "NB: top-16 to first division 1978" e zuqiuziliao 1977a "打进前16名的为1978年的甲级队，其余为乙级队"): os 20 que estão na Division 2 de 1978 (Xinjiang, Yanbian Funde, Jiangxi, Kunming Army Unit, Sichuan First City, Anhui, Heilongjiang, Air Force de Beijing, Shanxi, Guangxi, Gansu, Hunan, Qinghai, Nanjing Army Unit, Inner Mongolia, Henan FC, Chengdu Army Unit, Tibet, Guizhou, Ningxia) e os 4 times de juventude (Liaoning Youth, Guangdong Youth A e B, Beijing Youth; entraram como os 4 primeiros do campeonato de juventude e não estão na Division 2 de 1978), com nota própria. **Para a revisão:** se time de juventude não deve ser "rebaixado", saem os 4 do `historico.REBAIXADO["1977"]`.
- **RC5-338** (1984; RSSSF e zuqiuziliao 1984a "凡获前16名者，定为1985年甲级队"): Sichuan First City (perdeu o Group 1 das posições 13-16), Kunming Army Unit (perdeu o Group 4) e Anhui (não jogou a fase; "unclear why Anhui and Fujian did not enter this stage").
- **RC5-339** (1963; RSSSF e zuqiuziliao 1963a): Beijing Sports Teachers (10º) e do 13º ao 25º (Nanjing Army Unit, Bayi Youth, Yanbian Funde, Sichuan Youth, Shaanxi, Wuhan Optics Valley, Heilongjiang, Guangzhou FC, Liaoning B, Shenyang Army Unit, Shanghai Yangpu, Sichuan First City, Guangdong Meixian).

**Médios:**
- **RC5-340** (`chn-1` 1964): Shenyang Youth (11º) e Shanghai Youth (12º) rebaixados; a 2ª fonte é o zuqiuziliao 1964a ("排名最后的两支球队降为次年乙级队"), mais a Division 2 de 1965 da RSSSF.
- **RC5-353** (`kor-1`): 1987-0017 Pohang 1-5 Jeju em 25/04/1987 (RSSSF skor87 e Wikipédia ko), com "o portal dá 22/04" (`explicacoes.DATA_CORRIGIDA`); o id não muda.
- **qat-1 2011-0077** Qatar SC 3-1 Al-Khor: 13/03/2011 18:00 e o estádio do qsl.qa, com a data do ogol (13/02) na observação; o id não muda (`data_ordem`). Uma 3ª fonte possível, o worldfootball.net (13/02/2011 15:00, pelo resumo da busca), não abriu (erro 402): não entrou.

**Baixos:**
- **RC5-341** (`chn-1`): a nota de 1982 diz agora que 1983 teve campeonato sem campeão nacional ("No Overall Champion because of National Games"; o Guangzhou FC 2º da Division 2 de 1983; Air Force e Guangzhou Army Unit não jogaram); a de 1991, que o Tianjin não jogou a liga de 1992 e voltou na Jia B de 1993 (RSSSF china91 e china92).
- **RC5-342** (`qat-1`): juntados com prova (listas de estrangeiros e de artilheiros da própria página, Wikipédia en): Bouchaib El-Moubarki -> Boushaib Lembarki (Al-Rayyan 2003/04; a lista da página dá 12, a soma agora 13), Youmes Mahmood -> Younes Mahmoud, Ali Rahmeh -> Ali Rahma, Carlos Pedro 'Calo -> Carlos Pedro (Calo) no Al-Sailiya (apelido entre aspas simples vira parênteses) e no Al-Ahli ("Carlos Pedro" e "Carlos Pedro Silva Morais (Calo)"), Aboubacer 'Titi' Camara -> Titi Camara; 30 gols. Não juntados (sem prova; ver "Fechados por falta de prova"): Kalou / Jose Kalou / Jose Carlos Pedro (Kalou) e 4 pares.
- **RC5-343** (`ksa-1`): "al-" minúsculo vira "Al-" e os nomes que só diferem por apóstrofo, aspas ou maiúscula no mesmo clube e temporada viram a grafia mais usada (`importar.unificar_nomes`): 205 gols; 54 grupos -> 7 (os 7 são entre temporadas diferentes: Al-Mesh'el/Al-Meshel, BoRasheed/Borasheed, Al-Sa'aran/Al-Saaran, Ma'az/Maaz, Nasha'at/Nashaat, Al-Daajani/Al-Da'ajani, Ala'a/Alaa Al-Kowaykabi). Artilheiro de 1998/99: "Obaid Al-Dossari" (só a maiúscula).
- **RC5-344** (`uae-1`): a mesma regra: 43 gols; 13 grupos -> 2 (entre temporadas: Fabio de Lima 2018/19 x De Lima depois; Yahya Alghassani / AlGhassani).
- **RC5-345** (`aus-1`): a conferência conta só gol com autor: 1984 869 -> 867, 1992/93 552 -> 551, 1993/94 509 -> 508.
- **RC5-346** (`aus-1`): os 8 casos, cada um pela 2ª fonte (`explicacoes.CARTOES_CORRIGE`, nota no jogo): saem os amarelos repetidos de Richard Johnson (200708-0042, 81'), Matthew Smith (200910-0083, 57'), Manny Muscat (200910-0116, 8'; o de 8' é do Tim Brown), Sebastian Ryall (200910-0142, 82'), Matt Thompson (201011-0020, 52'; é do Srhoj) e Edson Montano (201415-0086, minuto 0); entram o vermelho de Curtis Good (201112-0101, 90+4, 2º amarelo, transfermarkt) e o 1º amarelo de Ufuk Talay (200607-0082, sem minuto; sfcstatistics: expulso pelo 2º amarelo). Cartões 11.400 -> 11.396; nenhum jogador fica com 2 amarelos sem vermelho.
- **RC5-347** (`uzb-1`): 2020-0133 a 0139 com a hora (igual à do transfermarkt); a mesma regra deu a nota da D-251 ao 2020-0164 (site 17:00, transfermarkt 15:15).
- **RC5-348** (`uzb-1`): uma grafia só, nos gols e nos cartões (`NOME_UNICO`; mesmo id no transfermarkt e no site): Igor Sergeyev (97 gols, 1 cartão) e Dragan Ćeran (92 gols, com os 33 "Dragan Ceran" do transfermarkt de 2016-2018; 24 cartões).
- **RC5-349** (`irn-1`): o "att 2,000" sem dois-pontos é lido como público (`fontes._publico`): 2000-0149 Foolad 1-2 Tractor ganha os 3 autores (Sa'davi 53' pên., Pejman 69', Riahi 88') e o público 2000.
- **RC5-350** (`irn-1`): bytes 0x80-0x9f pelo cp1252: "Anis Mešanovic" (2006-0183 e 0212; a página escreve "c" no fim). A Wikipédia en dá o jogador como **Enes** Mešanović (Bargh Shiraz 2005/06, 2 gols): o prenome não foi trocado (a fonte de referência é a RSSSF); a revisão decide.
- **RC5-351** (`irn-1`, `GRAFIA_RSSSF`): Behnam Abolghasempour (Saipa 2000/01: 4 grafias, 6 gols = a lista "Topscorers" da iran01), Mansouri e Bayatinia (maiúscula). Amin Musavi / Seyyed-Amin Musavi: sem prova.
- **RC5-352** (`mas-1`): 19 dos 27 pares juntados com prova (mesmo artigo na Wikipédia ms/en pela API, guardado em `data/coleta/mas-1/wikipedia/jogadores_rc5-352.json`; lista de artilheiros que só fecha somando; os dois nomes no mesmo gol da caixa ms), em `extras.MESMO_JOGADOR`; 53 gols. Os 8 sem prova ficam (lista abaixo).
- **RC5-354** (`kor-1`): gol de Byun Byeong-ju (1990-0076, 90+1) com a fonte "RSSSF e Wikipédia ko".

**Ao agente 1:** recarregar, depois da reconferência e pelos commits acima: `kor-1`, `irn-1`, `mas-1`, `qat-1`, `ksa-1`, `uae-1`, `aus-1`, `uzb-1`; `chn-1` (os altos RC5-337 a 339) depois da reconferência. O bloco de regras comuns (parte 2) ainda vai mexer nestas ligas: as mudanças dele vêm no recado da parte 2.

**Prontas para a 1ª revisão:** nenhuma nova nesta parte (as 26 dos lotes 4 a 7 entram na lista depois do bloco de regras comuns e das pendências de fonte, partes 2 e 3).

## Fechados por falta de prova (D-266)

Pendência que não tem como ser analisada depois de procurar de verdade em fontes novas: o pacote fica como está, o motivo e as fontes tentadas ficam aqui, e o item reabre se aparecer fonte nova.

- **`qat-1`, Al-Ahli 2002/03-2004/05, "Kalou" / "Jose Kalou" / "Jose Carlos Pedro (Kalou)" x "Carlos Pedro (Calo)"** (30/12, RC5-342): o Al-Ahli de 2003/04 tinha dois cabo-verdianos ("Calo" e "José", lista de estrangeiros da qat04) e nenhuma fonte diz qual é o "Kalou"; a Wikipédia en do Caló não traz "Kalou". Tentadas: RSSSF qat03 a qat05, Wikipédia en (Caló e temporadas).
- **`qat-1`, 4 pares** (30/12, RC5-342): Nasser Kamil / Naser Kameel, Elgato / Algato, Yousef Ashmi / Yousif Achmi, Hashem / Hisham Redha (Hashem e Hisham são nomes diferentes). Tentadas: Wikipédia, 11v11, busca aberta.
- **`irn-1`, Sepahan 2000/01, "Amin Musavi" (1) / "Seyyed-Amin Musavi" (2)** (30/12, RC5-351): a lista de artilheiros da iran01 não chega a 3 gols; a Wikipédia en da temporada não tem autores; a busca não achou o jogador.
- **`mas-1`, 8 pares com e sem prenome** (30/12, RC5-352): 2002 Selangor Aiman Wong / Aiman Wong Abdullah; 2003 Kelantan Akmal Tabarani / Akmal Ahmad Tabarani; 2004 Kedah Akmal Rizal Rakhli / Akmal Rizal Ahmad Rakhli; 2004 Penang Jose Barreto / Jose Marcio Barreto; 2004 Perlis Kaironnisam Hussain / Kaironnisam Sahabuddin Hussain; 2004 Sarawak Rodrigo Anderson / Rodrigo Anderson Silva e Fernando Manuel / Fernando Manuel Co (a soma 8; a RSSSF dá 9 e a en 6); 2009 Johor Darul Ta'zim Nurul Azwan Roya / Md Nurul Azwan Roya (a soma 9; ms e en dão 8). Nenhum dos nomes tem artigo na Wikipédia ms/en (API) e não há lista de artilheiros que feche.
- **`ksa-1` (7 grupos) e `uae-1` (2 grupos) entre temporadas** (30/12, RC5-343/344): só diferem por apóstrofo ou maiúscula, mas em temporadas diferentes; a regra junta só no mesmo clube e temporada; o site oficial dos Emirados não tem id de jogador. Juntar entre temporadas pede decisão.

## Bloco de regras comuns (parte 2 do recado de 30/12) — 30/12/2026

Parte 2 do recado da revisão de 30/12: o bloco de regras comuns nas 47 ligas, D-263 (ordem: fase alcançada; pontos por jogo só entre os eliminados da mesma fase vindos de grupos de tamanhos diferentes; critério oficial; a classificação da página vale, D-74; a disputa do 3º decide o 3º), D-268 (o isento: a última fase de liga que todos jogaram), D-262 (o vice vem das fontes), D-246 nas que faltavam, D-228 pela página nos lotes 4 a 7, D-258 e D-259. Nas 10 do lote 1 da revisão entrou SÓ o bloco. Commits (no GitHub, push pelo hash; um por liga, de `8125225e` a `04285b90`): ban `8125225e`, phi `4222a10c`, tpe `af11d998`, syr `e0eb771e`, mya `63d599bd`, mng `79a3770e`, bhu `b151cd06`, prk `0c2a66fe`, ple `040176a0`, irq `54133cab`, jor `5f36ee79`, vie `a3bf6a36`, kuw `eb4271d3`, bhr `c33835cc`, tkm `1db46040`, tha `df4383a9`, chn `41d747dd`, bru `e6cb6565`, lao `16d10f94`, mac `448287df`, afg `41af7190`, nep `f2de5a94`, irn `25eecb3d`, mas `54add6fa`, sgp `bcb69008`, idn `bec4857a`, cam `804ad8a8`, oma `23723038`, lib `f3c2a96e`, ind `4d0fccde`, kgz `a15fae9f`, tjk `bf21215d`, qat `8b67f159`, ksa `7130102d`, uae `9f1d5512`, tls `0162574f`, sri `3d04c3b9`, yem `ae1362e0`, pak `4e50462b`, gum `c7862012`, nmi `53689fad`, aus `1e0f2837`, uzb `04285b90`. Sem mudança (já seguiam as regras): `hkg-1`, `mdv-1`, `jpn-1`, `kor-1`.

**O que o bloco mudou no código:** o modelo `parte2.py` (e o código de ordem das outras ligas) ordenava os eliminados de cada fase pela posição no grupo antes dos pontos (opção C, recusada): agora `_ordem_eliminados` / `ordem_na_fase` / `ordem_playoff` (conforme a liga) põem a fase alcançada (o mata-mata conta como fase), e na mesma fase os pontos da última fase de liga que todos jogaram (por jogo só com grupos de tamanhos diferentes), depois saldo e gols pró; no mesmo grupo, a ordem da tabela; quem saiu no meio da fase ou foi desclassificado fica abaixo, com nota. D-259: a data do início fica, a do complemento só por dentro (`data_ordem`), com "suspenso em ... e completado em ...".

**Campeão e vice:** nada mudou (titulos.py [] nas 47). **Rebaixados:** nenhuma marca mudou. **Partida_id:** nenhum mudou de jogo (as datas novas usam `data_ordem`). **Placares:** nenhum.

**O 3º mudou em 18 edições, todas pela D-263 (decisão de 29/12):**
- Pela disputa do 3º lugar (D-263 item 5): `ksa-1` 1981/82 Al-Nassr -> Al-Hilal (3-1), 1994/95 Al-Ettifaq -> Al-Riyadh (4-0), 1997/98 Al-Najma -> Al-Ahli (2-1); `nmi-1` 2019 Spring Paire -> Latte (7-2).
- Pela fase alcançada (D-02): `ksa-1` 2002/03 Al-Nassr -> Al-Qadsiah e 2003/04 Al-Hilal -> Al-Ahli (2ª fase do playoff em escada); `nmi-1` 2017 Fall Sun Palace (quartas) -> Kanoa (semifinal).
- Semifinalistas sem disputa do 3º, pelos pontos da última fase de liga dos dois (D-263 itens 2 e 3, D-268): `vie-1` 1991 Hải Phòng -> Thành phố Hồ Chí Minh (grupos de 6 e 7, por jogo: 1,58 x 1,10; **a RSSSF: "NB: Saigon Port finished 3rd"**); `irn-1` 1989/90 Daraei -> Malavan (28 x 27; **a "Final standings" da Wikipédia en dá o Malavan 3º**) e 1992/93 Keshavarz -> Tractor (21 x 18); `idn-1` 1995/96 Persipura -> Mitra Kukar, 1998/99 PSMS -> Persija, 1999/00 Persija -> Persikota, 2002 PSM -> Semen Padang, 2006 Persmin -> Persekabpas, 2014 Pelita Jaya -> Arema (grupos de 4, pontos crus; nenhuma página dá o 3º); `yem-1` 2019/20 Al-Ahli de Taiz -> Al-Tilal (7 x 5 no grupo B da fase final); `pak-1` 2001 Pakistan Police -> Pakistan Army (o grupo F ficou com 2 clubes pela desistência do KMC; pela ordem dos jogos dá o mesmo).

**Liga a liga (as 10 do lote 1 primeiro, como a revisão pediu):**
- `irq-1`: ordem muda em 9 edições (2004/05 a 2010/11, 2014/15, 2015/16), nenhum 3º; 2005/06 o Erbil fica 3º (o Al-Quwa, desclassificado da disputa, não sobe); Pires 2009/10 e Duhok 2015/16 (saíram no meio) abaixo, com nota; 2003/04 (abandonada, sem campeão) como estava. D-259: 2010/11 Al-Ramadi 1-0 Al-Sinaa (nota) e 201718-0239 em 27/04/2018.
- `jor-1`: a ordem não muda (2003/04). D-246: 1999 Al-Jazeera 1-0 Al-Tura, "data incerta (a página: 04/11?)".
- `vie-1`: ordem muda em 1986, 1987, 1989 e 1991 (o 3º de 1991 acima); Đà Nẵng 1989 (saiu no meio) abaixo, com nota.
- `sgp-1`: nada muda. 1996 (duas séries que todos jogaram e a final): ficou a soma das séries (D-32, como Apertura/Clausura); pela D-268 ao pé da letra (só a Pioneer Series), o 3º passaria de Balestier Khalsa a Tanjong Pagar United: **pergunta ao Guilherme**.
- `idn-1`: ordem muda em 12 edições (6 com o 3º acima); 1997/98 (interrompida) como estava. D-259: 22 jogos.
- `cam-1`: a ordem não muda. D-259: 2015-0060 e 2020-0072.
- `oma-1`: a ordem não muda (1985/86, só a observação).
- `kuw-1`: ordem muda em 1991/92 (Kazma 6º, Al-Shabab 7º) e 1998/99 (Al-Yarmouk 6º, Al-Sahel 7º, por jogo); nenhum 3º. D-246: 4 jogos de 1999/00. D-259: 200809-0028 e 201819-0045.
- `bhr-1`: nada muda (só o texto).
- `tkm-1`: a ordem não muda. D-246: 11 jogos de 2006 e 2008; 2022-0100 no 30/11 do ogol.
- `syr-1`: ordem muda em 1979/80, 2013, 2014, 2014/15, 2015/16, nenhum 3º. D-228: nota comum em 293 jogos. D-259: 2013-0084. Os 7 jogos de "[Feb 31-Mar 2]" de 1998/99 (dia que não existe) seguem sem data e sem nota.
- `prk-1`: 2012 Pyongyang City 6º e Sobaeksu 7º, Kigwancha 10º e Myohyangsan 12º. D-228: nota própria vira a comum (150 jogos). D-246: 12 jogos de 2018/19 ganham o dia.
- `lib-1`: 1991/92 (Homenmen 14º, Sagesse 15º, Al-Ahli de Saida 16º, Shabiba Mazraa 17º). D-228: 42 jogos. D-259: 202223-0066.
- `kgz-1`: 1998 e 2003 por jogo (zonas de tamanhos diferentes), 2006. D-228: 6 jogos + 4 com o dia do ogol (D-245). D-246: 13 jogos.
- `bru-1`: 2002 e 2003. D-228: 10 jogos. D-246: 21 notas. D-259: 3 jogos.
- `sri-1`: 1988, 1989, 2007, 2008, 2013, 2015. D-246: 85 jogos ganham o dia. D-228: 100 notas. D-259: 12 jogos.
- `yem-1`: 1990/91, 1999/00, 2019/20 (3º acima). D-228: 470 notas.
- `pak-1`: 1960, 2001 (3º acima), 2003. D-246: 6 jogos de 2004.
- `nmi-1`: 2017 Fall e 2019 Spring (3º acima); nota da fase em 6 edições. D-246: 8 jogos.
- `irn-1`: 1970/71 e 1971/72 (fase regional por jogo), 1989/90, 1992/93 (3º acima), 1994/95. D-259: 2021-0016.
- `ksa-1`: 5 edições (3º acima). D-246: 2002-0048 no 22/11/2001 do ogol.
- `uae-1`: 1996/97 com as duas fases da página (a tabela da 2ª fase era lida como 2ª divisão): Al-Shabab 4º, Sharjah 6º; o 3º não muda. **Pergunta ao Guilherme:** 2003/04, a tabela final do grupo do título da página dá o Shabab Al-Ahli em 2º (13) e a lista oficial dá o Al-Shabab de Dubai como vice (não mexido, D-262).
- `aus-1`: os eliminados na mesma rodada do playoff pela fase regular: 1984 (Melbourne Knights 5º, APIA 6º) e 1985 (Heidelberg 7º, Sydney Olympic 8º). D-259: 202223-0132 em 17/12/2022.
- `chn-1`: entram 2 linhas que a página numera: 1973 8º Wuhan Optics Valley e 1977 6º Tianjin Jinmen Tiger ("did not participate"). 1961 fica só com os 9 do grupo final (a página não dá ordem nacional aos outros 19): para a revisão.
- `mng-1`, `afg-1`, `oma-1`, `bhr-1`, `jor-1`: o código novo dá a mesma ordem.
- Só datas: `ban-1` (D-228 9, D-246 1, D-259 3), `phi-1` (D-259 1), `tpe-1` (D-259 1), `mya-1` (D-246 1, D-259 2), `bhu-1` (D-246 2, D-259 2), `ple-1` (D-246 3, D-259 2), `tha-1` (D-259 1), `lao-1` (D-228 11, D-246 6, D-259 1), `mac-1` (D-228 47, D-246 5, D-259 2), `nep-1` (D-228 66, D-259 3), `mas-1` (D-259 3), `ind-1` (D-228 27, D-245 1), `tjk-1` (D-228 55, D-246 28), `qat-1` (D-259 1), `tls-1` (D-259 2), `gum-1` (D-228 8), `uzb-1` (D-259 2), `mng-1` (D-246 1, D-228 3).

**Rebaixado acima de não rebaixado (só relato; a marca vem da fonte):** `syr-1` 2014 e 2015/16; `irq-1` 2004/05, 2006/07, 2009/10, 2010/11 (e 1993/94, de antes); `kuw-1` 1991/92; `lib-1` 1991/92; `kgz-1` 1998; `idn-1` 1996/97, 2002, 2014; `irn-1` 1994/95; `sri-1` 2015; `yem-1` 1999/00; `vie-1` 1989, 1998, 2012; `jor-1` 2003/04.

**Para a revisão decidir (não aplicado):** `lao-1` 2014-0090 ficou no 08/03 do ogol pela D-246 (a página "[May 18?]" logo depois da 3ª rodada: pode ser adiado); `jpn-1` 2009-0252 Kashima 2-3 Kawasaki (07/10/2009, tufão) pode ser D-259, mas nenhuma página guardada dá o dia do complemento; a hora do ogol nos jogos D-259 de `bru-1` (2023, 2024/25) e `nep-1` (2023) é a do complemento (nas outras ligas a hora saiu); `uzb-1` 2019: a observação ainda conta "8 datas da RSSSF".

**Ao agente 1:** recarregar, depois da reconferência e pelos commits acima, as que estão no banco (`tha-1`, `mas-1`, `aus-1`, `uzb-1`, `irn-1`, `ksa-1`, `uae-1`, `qat-1`); as outras só depois da 1ª revisão.

**Prontas para a 1ª revisão:** ainda nenhuma das 26 dos lotes 4 a 7 (todas têm pendências de fonte: 123 itens; parte 3).

## 2º parecer de 30/12 (lote 1) e pendências de fonte dos lotes 4 a 7 (parte 3) — 30/12/2026

Dois blocos: os 92 achados da 1ª revisão do lote 1 (`irq jor vie sgp idn cam oma kuw bhr tkm`) com as decisões D-285 a D-290, e a parte 3 do recado de 30/12 (as pendências de fonte das 26 ligas dos lotes 4 a 7, com a conferência do rebaixamento e os defeitos que se repetem). Push pelo hash, um commit por liga. (O `01f336ca` é uma cópia vazia do commit da tkm-1, sem arquivo: um envio a mais do meu script, sem efeito.)

**Commits.** Lote 1: idn `c1ee7ee7`, sgp `eb0ca76e`, oma `43947e98`, kuw `98d61c84`, irq `8f7115ac`, tkm `4019502a`, jor `36334c85`, bhr `0faf1f25`, vie `e705f364`, cam `d0c890a4`. Parte 3: hkg `bcec07cb`, lib `90bd6377`, ind `c542cfbd`, kgz `8418f966`, tjk `c044c2dc`, ban `b8c666a8`, phi `2a055650`, tpe `b62d87ac`, syr `178c5f25`, mya `c7316093`, mng `e67674a0`, bhu `bbc09381`, prk `33bc7e5a`, mdv `114110dc`, ple `82833e40`, bru `a175f61b`, lao `f33b456d`, mac `57000bc0`, afg `a93e93f2`, nep `66b2d781`, tls `ada501ca`, sri `abf832e9`, yem `30aa9a8a`, pak `b26ceb0e`, gum `b2778463`, nmi `0b347abd`.

**Campeão:** nenhum mudou. **Vice:** só os das decisões: D-285 `tkm-1` 1997/98 Nisa -> Dagdan (Nisa 3º); D-286 `sgp-1` 1987 Tampines Rovers, 1988 Balestier Khalsa, 1990 Jurong FC (antes sem vice); `kuw-1` 2017/18 Al-Salmiya -> Al-Qadsia (KUW1-002, alto: a FIFA tirou 3 pontos do Al-Salmiya em 23/06/2018; kora.com e Wikipédia ar); D-289 `kuw-1` 1992/93 fica Al-Salmiya. **Clube:** D-288 `jor-1` Shabab Al-Ordon = Al-Qadisiya (já era um só no pacote; 2 títulos e 1 vice). **3º:** só `tkm-1` 1997/98 (Dagdan -> Nisa), `kuw-1` 2017/18 (Al-Qadsia -> Al-Salmiya), `sgp-1` 1987 (Lion City Sailors) e 1988 (Jurong FC) pelas decisões, e `nmi-1` 2021 Fall (Paire: a edição ganhou os jogos da fase regular, D-02). **Partida_id:** nenhum jogo que já existia mudou de id; jogos novos no fim da temporada: `idn-1` 2002-0279; `irq-1` 199495-0552 e 202526-0372 a 0380; `lib-1` 202526-0117 a 0120; `pak-1` 2005-0132 e 2011-0001 a 0240; `ban-1` os 78 de 2001 e os 110 de 2012; `nmi-1` 2021-fall-0006 a 0020; `prk-1` 2014-0001 e 0002. (`cam-1`: 7 jogos de 2005-2006 mudam só o nome do clube, "Royal Navy (Camboja)".)

### Lote 1 (1ª revisão de 30/12)

- **`idn-1`:** IDN1-001 a 006 (altos) rebaixados de 1995/96, 1998/99, 2003, 2005, 2008/09 e 2010/11 (`explicacoes.REBAIXADOS`; o parte2.py tinha `REBAIXADOS = {}`); D-290 (2007 os 18 fora da ISL nova; 2004 sem a marca, nota da anulação pela PSSI); IDN1-007 (semifinal de 1999/00 0-0, 3-4 nos pênaltis), 008 (4 placares de 1999/00 pelo Arsip), 009 (2 datas), 010 (2002 Bontang 3-1 Persebaya awd; as tabelas de 2002 fecham), 015 (1 data; 4 não-é-erro), 016 (Cristian Gonzales e Boaz Solossa, 137 gols), 017 (8 artilheiros com transfermarkt + Wikipédia), 018, 019; 011 conferido (bloco); 014 sem prova.
- **`kuw-1`:** KUW1-001 (14 rebaixados: 1984/85, 1999/00, 2009/10), 002 (vice 2017/18), D-289, 003 (2020/21), 004 (2019/20 em 03/09/2020), 006 (52 de 57 grafias), 009 a 014; 005 conferido (bloco); 007 sem prova.
- **`irq-1`:** IRQ1-001 ("eventually no teams were relegated": 8 clubes sem a marca em 2006/07 e 2008/09), 002 (perdedores da repescagem; mais 1985/86 e 1991/92 pela página), 003 (awd só no jogo do par com a data mais perto; 3 placares de campo voltam em 2024/25 e 1992/93), 004 (os 9 "DA" do ogol de 2025/26), 005, 006 (célula "11-0" e o jogo que faltava em 1994/95), 007 (janela do ano em 2012/13 e 2016/17), 008 (mandos pela matriz), 009, 010, 011 (24 artilheiros com 2 fontes; a regra dos 95% sozinha saiu); 012 conferido.
- **`vie-1`:** VIE1-004 (7 rebaixados), D-287 (1997 pela tabela impressa da VFF, Hải Quan 31 pela conta 9-4-9; grupo B de 1987), 002, 005 (desempate pelo confronto direto em 1999/00, 2007, 2008, 2023/24; o bloco já tinha as fases), 006, 007, 010. **Grupos A e C de 1987:** as tabelas impressas não fecham (no A o Quân Đội tem 11 jogos e há 40 vitórias para 45 derrotas; no C 166 gols pró e 168 contra): ficam os da Wikipédia; aplicar a D-287 neles pede decisão.
- **`cam-1`:** CAM1-001, 002, 003 (notas D-269), 004, 005 (6 artilheiros com 2 fontes; 2020, 2022 e 2023/24 sem, as fontes divergem).
- **`sgp-1`:** D-286, SGP1-001 (1991 Jurong), 002 (1999 Hougang sem a marca), 003 (1976, 1979, 1985 com 2 fontes; 1992 e 1994 sem prova), 006 (5 datas e o "[May 19}" de 2005), 007, 008.
- **`oma-1`:** OMA1-001 (rebaixados de 2000/01 e os perdedores da repescagem de 2007/08, 2010/11, 2012/13, 2015/16, 2016/17), 002 (2011/12 Al-Musannah sem a marca), 003 (artilheiro só com a liga completa), 004 (17 grafias).
- **`jor-1`:** D-288, JOR1-001 (leitor da Relegation Playoff e mais 3), 002 e 006 (artilheiros pela D-75: 9 -> 15; **2004/05 Ala'a Ibrahim 14** entrou juntando "Ala'a" e "Alaa", que só diferem no apóstrofo, e bate com a Wikipédia: a revisão confere), 003, 004, 005, 009. **JOR1-007 não estava no bloco** (o 5f36ee79 não mudou 2003/04): feito agora (Kfarsoum 7º, Al-Ahli 8º, os rebaixados 9º e 10º).
- **`bhr-1`:** BHR1-001 (readmitidos sem a marca), 002 (5 rebaixados), 003, 004 (5 mandos pelo Soccerway); 005 sem prova.
- **`tkm-1`:** D-285, TKM1-001 (2002 Ahal sem a marca), 002 (5 rebaixados; Hazyna 2015 dissolvido, nota), 003, 005 (2 placares de 2015), 006 (2022-0100 de volta em 09/12 com o ogol e o Soccerway na nota), 007, 008.

### Parte 3 (lotes 4 a 7)

`documentar.PENDENCIAS` de 199 para 95 itens: 97 fechados por falta de prova (D-266, seção abaixo), 7 feitos; ficam os que pedem coleta jogo a jogo (autores e cartões pelas súmulas, jornais) ou decisão (sri-1 2026, yem-1 2025/26, nep-1 2023). Em todas: o rebaixamento conferido edição a edição (só com prova; readmitidos sem a marca) e a D-75 nos artilheiros (a regra dos 95% sozinha saiu: o artilheiro só com 2 fontes que se conferem).
- `hkg-1`: 10 rebaixados entram, 1990/91 Sing Tao sai.
- `lib-1`: 2025/26 com 4 dos 5 jogos que faltavam; 4 rebaixados; 7 mandos não-é-erro.
- `ind-1`: 6 rebaixados; ISL 2025/26 (data e mando); 2 datas de 2008/09 com o ano errado na RSSSF.
- `kgz-1`: 2 rebaixados entram, 1 sai; 4 mandos de 2013 pelo ogol.
- `tjk-1`: autores e cartões de 2020 a 2024 pelas súmulas do transfermarkt (1.226 gols); 2 rebaixados entram, 3 saem.
- `ban-1`: 2001 (78 jogos, fim da página bang01) e 2012 (110 jogos, transfermarkt) entram; 4 rebaixados; 3 prorrogações erradas em jogos de pênaltis.
- `phi-1`: autores e cartões de 2020 em diante (transfermarkt, 1.790 gols); placares conferidos.
- `tpe-1`: autores e cartões de 2020 em diante (1.368 gols); 2023 mando conferido; 3 rebaixados.
- `syr-1`: 2010/11 com data e rodada do Soccerway; 9 rebaixados entram, 3 saem; "[Feb 31-Mar 2]" de 1998/99 com a nota (o fim do intervalo escolhido como 28/02: pode ser "entre 20/02 e 02/03").
- `mya-1`: 2 saem, 2 entram; o "*" da Wikipédia saiu do nome de 52 autores.
- `mng-1`: nada muda no rebaixamento; artilheiro de 2003 com 2 fontes.
- `bhu-1`: o Soccerway confere 2014, 2017-2019, 2021; 9 rebaixados.
- `prk-1`: fonte nova, os boletins da KCNA (2010-2016): 2 jogos de 2014 entram; 2018/19 Kalmaegi rebaixado.
- `mdv-1`: autores e cartões de 2012 e 2014 (Wikipédia); 10 rebaixados.
- `ple-1`: 2008/09 do 11º ao 22º rebaixados; 22 datas de 2008/09 de volta em 2008.
- `bru-1`: hora do ogol convertida de Brasília para o Brunei; 11 rebaixados.
- `lao-1`: **2014-0090 em 18/05/2014** (o transfermarkt confirma o "[May 18?]" da página); hora convertida; 1 entra, 1 sai.
- `mac-1`: 2 rebaixados saem ("spared relegation", "eventually were not relegated").
- `afg-1`: 2024/25 Adalat rebaixado; hora das caixas da Wikipédia (AFT).
- `nep-1`: hora convertida; a do complemento dos jogos D-259 de 2023 saiu.
- `tls-1`: 14 rebaixados pelo "Relegated" da RSSSF (antes só na observação); 2026 Coração e Assalam com "a confirmar".
- `sri-1`: 201112-0092 Navy 3-0 awd (Sunday Times); 13 rebaixados entram (as reformas de 2000/01 e 2018/19), 2003 Matara City sai (readmitido).
- `yem-1`: 18 rebaixados (1990/91 os 16 da reforma, como a D-113; 2005; 2007); 33 grafias juntadas.
- `pak-1`: 2011 com os 240 jogos do Soccerway; o 2º PTCL x WAPDA de 2005; 7 rebaixados.
- `gum-1`: 9 rebaixados (2015/16 e os 7 de 2024 que foram para a Lagu Division).
- `nmi-1`: 2021 Fall com os 15 jogos da fase regular (site da NMIFA).

### Perguntas ao Guilherme (mudam campeão, vice ou clube; nada aplicado)
1. `sri-1` 1997: a página nova da RSSSF (srilanka97) dá a final Saunders bt Renown: o Renown viraria vice (hoje vazio).
2. `pak-1`: a Wikipédia ("Karachi Division football team") separa o Karachi de até 1960 do Karachi Division de 1961 em diante: mudaria o clube campeão de 1963, 1964/65, 1966, 1973, 1979 e 1980.
3. `mdv-1` 2018: TC Sports x Club Eagles de 30/11: a RSSSF dá 3-4; a caixa da Wikipédia e o raajje.mv dão 4-4; com o 4-4 o Maziya passaria o Club Eagles no 2º lugar (vice). Ficou a RSSSF, com nota.
4. `vie-1` 1987: aplicar a D-287 também nos grupos A e C, cujas tabelas impressas não fecham?
5. Do bloco (parte 2): `sgp-1` 1996 (soma das séries ou só a última fase: Balestier Khalsa ou Tanjong Pagar em 3º); `uae-1` 2003/04 (a tabela do grupo do título da página dá o Shabab Al-Ahli 2º; a lista oficial, o Al-Shabab de Dubai); `chn-1` 1961 (só os 9 do grupo final).

### Para a revisão olhar
- `phi-1` 2024/25 Maharlika 0-1 Cebu: o ogol e o transfermarkt dão o mando ao Cebu; ficou a RSSSF (a regra de virar o mando pede ogol + Wikipédia).
- `sri-1` 2003 Matara City: a página diz "Relegated", mas jogou 2004/05: a marca saiu (como os readmitidos da `bhr-1`); pela D-269 ficaria a marca com nota.
- Rebaixamento por reforma da liga marcado (como a D-113 e a D-290): `yem-1` 1990/91 (16), `sri-1` 2000/01 (8) e 2018/19 (5), `gum-1` 2024 (7), `ple-1` 2008/09 (12), `bru-1` 2003 (10).
- `chn-1` 1977 (parte 1): os 4 times de juventude marcados rebaixados.
- `irn-1`: o prenome do Mešanovic (Anis na RSSSF, Enes na Wikipédia en).
- `kuw-1` KUW1-011: o Faraj Laheeb de 2000/01 fica com uma fonte só (a revisão sugeriu manter); pela D-75 estrita, sai.
- `bhr-1` BHR1-005: se a Wikipédia en e a ar valem como duas fontes, entram 4 artilheiros.
- Grafias entre temporadas (o mesmo jogador com nome diferente em anos de fontes diferentes, ex. `tjk-1` Manuchehr Jalilov / Manuchekhr Dzhalilov; `ksa-1` 7 e `uae-1` 2 grupos): a regra junta só no mesmo clube e temporada.

**Testes:** as 36 ligas foram refeitas e saíram iguais às dos agentes; teste de carga OK em todas; difpartidas: nenhum id antigo trocou de jogo.

**Ao agente 1:** nenhuma destas está no banco; carregar só depois da 1ª revisão (lote 2) ou da reconferência (lote 1).

**Prontas para a 1ª revisão (lote 2 da revisão, posições 22 a 47):** `hkg-1`, `lib-1`, `ind-1`, `kgz-1`, `tjk-1`, `ban-1`, `phi-1`, `tpe-1`, `syr-1`, `mya-1`, `mng-1`, `bhu-1`, `prk-1`, `mdv-1`, `ple-1`, `bru-1`, `lao-1`, `mac-1`, `afg-1`, `nep-1`, `tls-1`, `sri-1`, `yem-1`, `pak-1`, `gum-1`, `nmi-1` (as 26; o bloco de regras comuns e as pendências de fonte feitos; o que sobra na PENDENCIAS de cada uma é coleta jogo a jogo ou decisão, e está na ficha). **Prontas para a reconferência:** as 10 do lote 1.

## Fechados por falta de prova (D-266), 30/12 — parte 3 e parecer do lote 1

Itens da `documentar.PENDENCIAS` dos lotes 4 a 7 fechados por falta de prova depois da busca de 30/12 (o pacote fica; reabrem com fonte nova). Por liga: o item (resumido) e as fontes tentadas.

- **`hkg-1`** (fontes tentadas: RSSSF, Wikipédia en, ogol, Soccerway (inacessível), SCMP e elevenstrokes (sem acesso daqui)):
  - Os jogos de 1908/09 a 1994/95 não existem nas fontes acessíveis. Só há as tabelas, o campeão e os jogos de 1963/64. Os arquivos de jornal de Hong Kong (South China Morning Post, Hong Kong Sunday Herald) e o blog elevenstrokes,...
  - Cinco tabelas não fecham com os jogos (1995/96, 1996/97, 1997/98, 1998/99 e 2010/11). O Tai Chung x South China de 2009/10 também está em aberto (1-1 ou 0-3). Os relatórios da HKFA ou os jornais da época resolveriam.
  - As datas de três jogos da tabela de confrontos de 1996/97 estão erradas, e 2010/11 está sem datas. As súmulas da HKFA resolveriam.
- **`lib-1`** (fontes tentadas: ogol (sem placar ou sem os anos), Wikipédia (sem matriz)):
  - O mando de 68 pares de 1987/88 a 2021/22, em que a lista da RSSSF põe o mesmo clube na frente nos dois jogos: só uma matriz de resultados ou a escala da federação resolveria (Kooora).
- **`ind-1`** (fontes tentadas: RSSSF, ogol, Wikipédia):
  - NFL 1996/97: os 30 jogos da primeira fase estão sem data, porque a RSSSF dá só os dias da rodada e o ogol só tem a segunda fase. Resolveriam jornais da época (The Telegraph, Sportstar).
  - Mando de 37 pares das NFL de 1996/97 a 2005/06: a RSSSF e o ogol põem o mesmo clube na frente nos dois jogos, e a Wikipédia não tem a matriz. Resolveriam o arquivo da AIFF (the-aiff.com) ou o Indian Football Network.
- **`kgz-1`** (fontes tentadas: RSSSF, Wikipédia en e ru (só a tabela), ogol (não cobre), klisf.info (fora do ar)):
  - 1999, 2000 e 2001 têm só parte dos jogos (92 de 132, 70 de 132 e 65 de 112). A RSSSF não tem o resto, o ogol não cobre esses anos e a Wikipédia só tem a tabela. A imprensa quirguiz da época (por exemplo, o arquivo do...
  - 1996 e a Zona B de 1995: a tabela de confrontos da RSSSF não fecha com a tabela final (casas trocadas). Só outra fonte com os jogos, como o klisf.info ou a imprensa de 1995 e 1996, diria quais casas estão erradas.
  - Mando incerto em uns 15 pares de ligas de 2 turnos (1997, 2002, 2003, 2008, 2013), em que a lista da RSSSF põe o mesmo clube em casa nos dois jogos. Não há outra fonte de mando para esses anos.
- **`tjk-1`** (fontes tentadas: Sport-Express 1997, footballfacts, fft.tj e tfl.tj (sem arquivo antigo), transfermarkt (desde 2017; súmulas sem lances antes de 2020), Soccerway (só por JS), Web Archive (429), Wikipédia ru (sem matriz)):
  - De 1992 a 1996 só a tabela final, e de 1997 a 2003 e em 2006 só parte dos jogos (a RSSSF tem os "Known results"); jornais da época (Varzish Sport) ou o arquivo da federação (fft.tj) completariam.
  - 2011: os jogos são os do ogol, que não fecham a tabela da RSSSF em 3 clubes (Energetik, Khayr Vahdat, CSKA Pamir) e têm 3 datas erradas; uma segunda fonte com os jogos (fft.tj, transfermarkt) resolveria.
  - Autores dos gols quase só em 2000, 2022, 2025 e 2026 (e em parte de 2004, 2005, 2007 e 2008); os boletins da federação (fft.tj) ou o transfermarkt teriam os outros anos; sem cartões em nenhuma fonte.
- **`ban-1`** (fontes tentadas: transfermarkt (desde 2007/08; súmulas sem lances), Daily Star, Wikipédia, busca):
  - 1997/98: a tabela da 1ª fase da RSSSF não fecha em si (61 vitórias, 60 derrotas) e o grupo do rebaixamento tem 5 dos 10 jogos; 1999: o grupo do rebaixamento só até a 12ª rodada; 2001: só as tabelas da Wikipédia, sem jogos (não...
  - 2010/11: o 2º turno só pelo ogol, sem segunda fonte; autores só de 1962 a 1969 (Wikipédia) e em 2008/09 e 2009/10 (RSSSF); sem cartões; o mando de quase todos os jogos é o da ordem da lista da RSSSF (jogos em campo neutro em...
  - Pontos sem explicação na RSSSF: Muktijoddha +1 em 1996 e Abahani -3 em 1997/98.
- **`phi-1`** (fontes tentadas: transfermarkt (súmulas sem lances antes de 2020; o mesmo cadastro do PYNT e do ADT não prova a identidade), Wikipédia):
  - Autores de gol só na final de 2017 (5 gols) e nenhum cartão: a RSSSF, o ogol e a Wikipédia não têm os outros; o site da PFL (pfl.org.ph) ou o Matchday.ph (citado pela Wikipédia) poderiam resolver.
  - 2022/23: o mando dos dois jogos do returno Mendiola 1991 x Kaya-Iloilo diverge entre a RSSSF e a matriz da Wikipédia, e o ogol tem a edição vazia; o transfermarkt ou o site da PFL resolveriam.
  - Confirmar se o Philippine Youth National Team (2024/25) continua o Azkals Development Team (2020, 2022/23): hoje ficam separados; um comunicado da PFF resolveria.
- **`tpe-1`** (fontes tentadas: transfermarkt (desde 2017), CTFA (sem arquivo), o site de Michael Chen (não achado), ogol):
  - Autores dos gols só de 2005 a 2007, das caixas de jogo da Wikipédia (143 de 319 gols; completos em 2007), muitos nomes em caracteres chineses sem romanização. Nenhuma página da RSSSF tem autores; resolveria o site da CTFA...
  - De 1983 a 2004 não há jogos. 1984, 1998, 1999, 2001/02, 2002/03 e 2004 só têm o top-4; 1983, 1986 a 1993, 1995 e 1996 só têm o top-4 e a lista dos participantes, sem pontos. Resolveriam o site de Michael Chen (em chinês, fonte...
  - O mando de 2005 a 2013 é a ordem da lista da RSSSF: os jogos eram em sede fixa por rodada, e em 2023 o ogol troca o mando de 24 jogos. Uma fonte de mando e estádio por jogo (os boletins da CTFA) resolveria.
  - O ogol não tem 1983 a 2008, 2010 e 2015/16, e em 2013 dá o mesmo código ao Taichung City e aos Taipei City Dragons; em 2010 e 2015/16 só a RSSSF e a Wikipédia conferem.
- **`syr-1`** (fontes tentadas: Wikipédia ar (sem artigo das temporadas antigas), kooora (arquivo desde 1994/95), goalzz (fora do ar), Soccerway (desde 2004/05), Web Archive (429)):
  - Sem os jogos em 1967/68, 1969/70, 1975/76, 1984/85, 1988/89, 1990/91, 2011/12 e 2025/26, e com só 49 dos 182 jogos em 1996/97; em 1991/92 faltam os 11 jogos em casa do Al-Foutoua (a linha que falta na tabela de confrontos da...
  - Datas: os jogos de 1966/67 a 1996/97 não têm data, e de 1997/98 a 2002/03 parte dos jogos só tem o intervalo dos dias da rodada; 2010/11 (pela matriz da Wikipédia) também sem data. O ogol não tem esses anos; o kooora teria.
  - O mando da lista da RSSSF repete o mesmo clube nos dois jogos do par em 78 casos (1985/86 a 2003/04, 1995/96, 2013 e 2014); sem matriz de resultados nesses anos, não há como conferir.
- **`mya-1`** (fontes tentadas: Wikipédia my e en (copiam a RSSSF), Soccerway (desde 2010), Myanmar Times e NLM (só pelo Web Archive, bloqueado)):
  - Premier League de Rangum: 1995/96, 1996/97, 1997/98, 1998/99, 2000/01 e 2001/02 só com o campeão, e 2006/07 só com os participantes. Uma fonte birmanesa (New Light of Myanmar, Myanmar Times, arquivos da MFF) poderia dar as...
  - Jogos parciais: 2002/03 (42 dos 91), 2003/04 (7 dos 120) e 2004/05 (41 dos 120; o Padamya Naga sem os números). 2008/09 tem só a tabela de março, os 5 primeiros e 2 jogos. 1999/00 e 2007/08 não têm jogos, e a tabela de 2007/08...
  - Mando de 2009/10 (20 pares) e de 2010 (12 pares) com o mesmo clube na frente nos dois jogos, na RSSSF e no ogol. Em 2011, 1 par no ogol. O site da MNL (themnl.com, arquivado) ou o soccermyanmar.com resolveriam.
  - Autores: só de 2013 em diante, pelas caixas da Wikipédia (2015 quase sem autores). 2009/10 a 2012 estão sem autores; a imprensa ou o arquivo do themnl.com dariam. 2016-08-13 Ayeyawady United 3-1 Zeyar Shwe Myay: a RSSSF dá...
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Myawady x Tatmadaw (e Ministry of Defence); Banner x Myanmar Railways (MRT); Royal FC (Mianmar) (1999/00) x Royal...
- **`mng-1`** (fontes tentadas: Wikipédia mn e en, Soccerway (desde 2011), mujweb (só pelo Web Archive, bloqueado)):
  - Os anos de 1955 a 1995 têm só o campeão (e o pódio em 5 anos): a RSSSF não tem as tabelas e diz 'not known' para 1956-63, 1986 e 1991-93; os jornais mongóis da época (Novosti Mongolii, Unen) ou a MFF poderiam completar.
  - De 1996 e de 1998 a 2002 só os três primeiros, e de 2004 e 2005 só o mata-mata; a fonte da RSSSF (mujweb.cz/maramara, de Hans Schöggl) ou o arquivo da MFF poderiam dar as tabelas.
  - Sem data: 1997, 2003 e 2006 inteiros, as semifinais de 2005, a final de 1989 e um jogo de 2009 (data da RSSSF errada); o mando de 1997, 2003 e 2008 não é conhecido (a lista repete a ordem do 1º turno). A Wikipédia em mongol ou...
  - 2008: a RSSSF dá -3 pontos ao Ulaanbaataryn Unaganuud e +3 ao Mazaalaynuud sem motivo (talvez o 3-1 da 12ª rodada dado ao Mazaalaynuud); sem cartões e com poucos autores de gol fora de 2003 em todas as temporadas.
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Darkhan; Zamchin; Udriin Od (Ordiin-Od, Odriin-Od); ITR Bank; ITI Bank-Bars.
- **`bhu-1`** (fontes tentadas: Kuensel e BFF (só pelo Web Archive, bloqueado), Soccerway (desde 2012/13)):
  - De 1996 a 2000, em 2002, 2004 e 2006 só há o campeão, e em 2003, 2005, 2007 e 2008 a tabela é sem os gols ou parcial, com 5 a 10 jogos. Resolveriam o arquivo do jornal Kuensel (kuenselonline.com) ou o arquivo da federação...
  - Sem autores dos gols e sem cartões de 2009 a 2026: a RSSSF não os dá e o ogol só tem os placares. As fichas de jogo do ogol, do soccerway ou do Facebook da BFF/BPL resolveriam.
  - 1986, 2009 e 2010: o mando não é conhecido (todos os jogos em Thimphu, e a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 19 pares em 2009 e em 2010); 1986 também não tem as datas. A Kuensel da época resolveria.
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Samtse FC (2012/13) = Samtse FC (2024, 2025); Samtse FC (2001) à parte.
- **`prk-1`** (fontes tentadas: KCNA e KCNA Watch, o blog Chollima Football Fans (até 2016), Wikipédia, national-football-teams):
  - 2013: faltam 7 dos 45 jogos (3 sem resultado conhecido e 4 só com o vencedor provável); os boletins da KCNA e do Pyongyang Times de outubro de 2013 (arquivados no Naenara ou no KCNA Watch) resolveriam.
  - 2014 e 2016 ficaram sem jogos: os 16 resultados soltos de 2014 misturam a liga com o Pochonbo Torch Prize, e de 2016 só há 2 jogos das quartas; as notas da KCNA e do Pyongyang Times desses anos diriam quais jogos são da liga.
  - 26 edições só com o campeão e 12 só com o pódio (1985-1994, os anos 2000, 2010, 2015 a 2017 e de 2021/22 em diante); as tabelas poderiam vir do livro norte-coreano citado pela Wikipédia (현대조선축구가 걸어온 길, 2014) ou do KCNA Watch.
  - 2017/18: o placar do Sobaeksu x Ryomyong da 8ª rodada (0-1 na RSSSF, 0-2 na matriz da Wikipédia) e as datas exatas (a RSSSF só dá os dois dias do fim de semana; 10 jogos vêm da matriz, sem data); os boletins da KCNA de...
- **`mdv-1`** (fontes tentadas: RSSSF, Wikipédia ("results missing"), Soccerway (o arquivo antigo não existe mais), ogol (desde 2017)):
  - 2000 tem só os 22 jogos conhecidos da RSSSF (um 23º sem placar), e o número de jogos da liga não é conhecido; um jornal da época (Haveeru) ou a FAM resolveriam.
  - O ogol só tem jogos de 2017 em diante, e 2018 incompleto (34 de 73); de 2000 a 2016 não há uma segunda fonte para os placares, fora a tabela e a matriz da Wikipédia de 2007 em diante.
  - Diferenças que ficaram com a RSSSF: o Victory de 2014 (8-2-9 na Wikipédia), 4 placares das caixas de 2018 e o Eagles x Maziya de 2023 (0-0 no ogol); um relatório de jogo resolveria.
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Thoddoo FC (2010) = Kalhaidhoo ZJ (2008, 2009); Mahibadhoo ZG (2004) = Mahibadhoo ZJ (2006).
- **`ple-1`** (fontes tentadas: BetExplorer (bloqueado no Brasil), Soccerway (não mostra os jogos), [Kha 13] e al-Fajr (não achados), kooora):
  - 2005/06 só tem as 7 primeiras rodadas e fica sem campeão ("not known, possibly abandoned"). O fim da temporada e o campeão que o ogol e a Wikipédia dão (Markaz Tulkarm) poderiam sair do kooora.com ou do arquivo da federação...
  - 2010/11 e 2011/12 só têm a tabela final da RSSSF: nem o ogol nem a Wikipédia têm os jogos. As rodadas poderiam vir do kooora.com ou do goalzz. Em 2011/12 elas também decidiriam a divergência Jabal Al-Mukaber x Thaqafi Tulkarm...
  - De 1976/77 a 1997 e em 2006/07 só há o campeão ou os primeiros colocados. As tabelas completas poderiam vir da fonte [Kha 13] da RSSSF (Issam Khalidi) ou da imprensa da época (al-Fajr). A Wikipédia dá números sem fonte para...
  - Nenhuma fonte tem os autores dos gols nem os cartões; o kooora.com tem as súmulas das temporadas recentes. Em 2009/10 o Jabal Al-Mukaber x Hilal Al-Quds tem o mesmo mando nos dois turnos, sem outra fonte para decidir.
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Shabab Azzaririya (1981/82); Islami Bethlehem = 'Al-Islam' (2005/06).
- **`bru-1`** (fontes tentadas: RSSSF, Wikipédia (as fontes que ela cita dão 403), ogol (desde 2014)):
  - 1984 a 1993 têm só o campeão: não há vice, tabela nem jogos do playoff entre os campeões distritais. A fonte da RSSSF é [Grü 07]; um arquivo do Borneo Bulletin ou da Pelita Brunei resolveria. A final da President's Cup de 1984...
  - Autores dos gols só em 2007/08 e 2009/10 (701 de 822 gols), da RSSSF. As outras temporadas não têm autores em nenhuma das fontes baixadas. Os relatórios de jogo da FABD (2023 em diante) ou o Borneo Bulletin poderiam completar.
  - Mando desconhecido em 10 pares (2004, 2005/06, 2007/08, 2015 e 2018/19), em que a RSSSF põe o mesmo clube na frente nos dois jogos. Não há matriz de resultados na Wikipédia nesses anos.
- **`lao-1`** (fontes tentadas: RSSSF, Wikipédia, ogol (desde 2013), transfermarkt (desde 2013), Web Archive (laofootball.blogspot.com, laoleague.com), busca):
  - De 1990 a 2003 só há o campeão (às vezes o vice ou a final): nem a RSSSF, nem a Wikipédia, nem o ogol têm tabela ou jogos; jornais laosianos (Vientiane Times) ou a federação (LFF) resolveriam.
  - 2002, 2003, 2005/06, 2006/07, 2008, 2010, 2011 e 2012 têm só parte dos jogos (de 3 a 18) e, de 2002 a 2008, nenhuma tabela final; os blogs citados pela RSSSF (Lao Football Fanclub, laofootball.blogspot.com, Kanlagna FC) e o...
  - O mando de 37 pares de 2004, 2005, 2008, 2014 e 2015 não é conhecido (a RSSSF põe o mesmo clube na frente nos dois jogos; a matriz da Wikipédia de 2004 não fecha com a tabela do próprio artigo); uma súmula oficial ou o...
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Vientiane Municipality x Vientiane FC; Education Team (1995) x Education Ministry (2003).
- **`mac-1`** (fontes tentadas: RSSSF, Wikipédia en e pt, busca em português, Soccerway (sem a tabela)):
  - De 1984/85 a 1998/99 só há o campeão (a RSSSF não tem a página do ano): a imprensa de Macau (Jornal Tribuna de Macau, Ponto Final, Macao Daily) ou o arquivo da AFM resolveriam tabelas e vices.
  - 2001/02, 2002/03 e 2003/04 têm só 34, 13 e 21 dos 56 jogos, muitos sem placar, e 2003/04 não tem a tabela final (vice pela Wikipédia em português, a confirmar); a mesma imprensa resolveria.
  - Números da RSSSF a confirmar: 2006 (um gol a mais num dos dois jogos Polícia x sub-18), Polícia 2000/01 (20 pontos para 6-5-3) e Sporting de Macau 2024 (9 pontos para 3-3-11, os jogos dão 12); os relatórios de jogo da AFM...
- **`afg-1`** (fontes tentadas: busca em inglês e persa, RSSSF, Web Archive do site da APL (429), Wikipédia):
  - A liga de Cabul (1946 a 2011) tem só o campeão em 18 das 22 edições, de fonte secundária ([Grü 07]). Há o pódio de 1984, a tabela de 2007 e 3 jogos soltos de 2006 e 2010. Os anos 'not known' (1956 a 1982, 1985 a 1994, 1996,...
  - A Champions League de 2021 só tem 5 placares (3 jogos sem placar), o campeão e o vice (este pela Wikipédia). Os relatórios da federação (aff.org.af) ou da Ariana News/Tolo News resolveriam a tabela e os jogos.
  - Autores dos gols só em 2012 (2 jogos), 2014, 2015, 2018 (final), 2020 e 2024 (30 jogos), pelas caixas da Wikipédia e pela RSSSF. Faltam 2013, 2016 a 2019, 2022 e de 2024/25 em diante. O site da Afghan Premier League...
  - O ogol não tem 2021 nem de 2024 em diante, e em 2016 e 2017 só tem o mata-mata. A ACL de 2026 não tem artigo na Wikipédia: a ACL de 2024/25 a 2026 fica só com a RSSSF (mais a Wikipédia em 2024/25 e 2025).
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Shiva (vice de 1984, "Shiwa") = Shiva Kabul FC (2007); Toofan Herat (= Sarrafan, 2024/25 a 2026) x Toofan Harirod...
- **`nep-1`** (fontes tentadas: RSSSF, Wikipédia en, busca em nepali e em inglês):
  - As 29 edições de 1954/55 a 1998 sem tabela (só o campeão) e as tabelas de 1981/82 (só o pódio) e 1985 (só os 4 primeiros): os arquivos da ANFA ou dos jornais nepaleses (The Rising Nepal, Gorkhapatra, Kathmandu Post) resolveriam.
  - 1997: a tabela da RSSSF não fecha nos pontos do Three Star (24 com 8-3-0) e do Friends Club (15 com 7-1-3), e a causa não é conhecida. Os jogos de 1997 (ou outra fonte da tabela) resolveriam.
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "Police Force" (1955/56, 1956/57) = Nepal Police Club (Mahendra Police Club); Annapurna Club (títulos de 1977 e...
- **`tls-1`** (fontes tentadas: ogol (sem eventos), bola.com, Tatoli, globalsportsarchive, Facebook da LFA (não abre), Wikipédia de, en e fr):
  - Autores de gol só em 2021 (52 de 52). De 2016 a 2019 e em 2023, 2025 e 2026 nenhuma fonte acessível tem os autores. As páginas da LFTL no Facebook e as fichas do ogol de cada jogo poderiam resolver.
  - Sem cartões em nenhuma temporada. Só as súmulas da FFTL/LFTL teriam.
  - Mando sem prova em dois jogos. Em 2017, Carsae x Cacusan de 01/07: a Wikipédia dá o mando ao Cacusan, a RSSSF e o ogol ao Carsae. Em 2026, Emmanuel x Aitana de 27/06: o ogol dá ao Aitana. As postagens da LFTL ou o...
- **`sri-1`** (fontes tentadas: RSSSF (páginas antigas dão 404), Daily News (403), Web Archive (429), Sunday Times):
  - Anos antigos só com o campeão (1986, 1987, 1990, 1992 a 1995, 1997, 1999/00) e o vice de 1991: a RSSSF não tem as tabelas. Jornais cingaleses (Daily News, Sunday Observer, The Island) ou o AFC Media Guide poderiam dar tabelas...
  - Jogos parciais e tabelas parciais em 1996, 1998/99, 2000/01, 2001/02, 2002 e 2003; 8 jogos de 2005/06 só com o vencedor ou o empate. O arquivo do Daily News e do Sunday Times do Sri Lanka resolveria.
  - 2011/12: os jogos do ogol não fecham a tabela da RSSSF em 4 clubes (Navy, Don Bosco, Air Force, New Young's). Um placar de New Young's x Air Force e um de Navy x Don Bosco a confirmar na imprensa local.
  - Autores de gol só em 140 gols (as finais e o mata-mata na RSSSF; 2021 pelas caixas da Wikipédia); faltam o York SC de 1996 (Kandy ou Colombo) e a cidade do Sunny Mount e do Serendib.
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): "York" de 1996 = York SC (Kandy); Sunny Mount SC (1985, 1988, 1989) e Serendib SC (1985): cidade; Navy, Don Bosco,...
- **`yem-1`** (fontes tentadas: yemsport.com (não existe mais), Web Archive, kooora, futbol24, globalsportsarchive):
  - Edições sem os jogos: só as tabelas nos grupos de 1990/91, de 1991/92 a 1997/98, em 2010/11, em 2011/12 e nas duas fases de grupos de 2019/20. Faltam ainda 43 jogos de 1998/99, 121 de 2000/01 e 15 de 2002, sem resultado na...
  - Sem a data de cada jogo, só o intervalo dos dias da rodada: a maior parte de 1998/99, 1999/2000, 2002/03 e 2003/04. Há também 44 pares com o mesmo mandante nos dois jogos na lista da RSSSF (28 só em 2002/03), sem matriz de...
  - 2002/03: o Al-Ahli de Hodeida x Al-Ahli de Sanaa da 15ª rodada vem 0-1, e a tabela da RSSSF só fecha com 1-0. Ficou a lista. Os autores dos gols de 2002/03 estão incompletos (103 de 314), e não há autores antes de 2002/03 nem...
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Al-Samoon (Al-Samoun de 1990/91 e 1991/92; Samoon de 2023/24).
- **`pak-1`** (fontes tentadas: Wikipédia, RSSSF, Dawn (403), British Newspaper Archive (pago), ogol, Soccerway):
  - De 1948 a 1991, 28 edições só com o campeão e o vice e 3 só com a final da lista (1975-1, 1982, 1995); os jornais da época (Dawn, The Pakistan Observer e o Civil & Military Gazette no British Newspaper Archive, as fontes dos...
  - 1985, 1992/93, 1993/94 e 1994 só com as tabelas; 1981, 1991, 1997-1 e 1997-2 sem a fase de grupos; 1983 e 1984 com fichas sem placar ("N/A"): a RSSSF e a Wikipédia não têm mais.
  - 2004: 51 jogos sem data (pela matriz de resultados da Wikipédia) e a tabela da RSSSF não fecha em 4 clubes (Navy 2-0 KPT ou 1-1; os gols de Naka x Mardan); 2005 sem o segundo PTCL x WAPDA; 2011 sem os jogos (a RSSSF só tem a...
  - Autores de gols só até 2009 (RSSSF) e nas fichas da Wikipédia; de 2010 a 2021/22 nenhum (a RSSSF quase não dá e o ogol só tem o calendário de 2018/19 e 2021/22, sem os eventos baixados).
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Karachi Greens (1984) como Karachi B; Karachi Blues como Karachi; Segundos times "B" das seleções de 1997 a 2003...
- **`gum-1`** (fontes tentadas: RSSSF, Wikipédia en, guamfa.com (403), Pacific Daily News (não aparece), Web Archive):
  - De 1990 a 1997 só há o campeão, e de 1998 e 1999 o campeão e o vice, sem o placar da final geral: a RSSSF não tem as páginas; o arquivo do Pacific Daily News (o jornal de Guam) ou o site antigo da GFA (guamfa.com no Web...
  - De 2000 a 2006 os dados são falhos: muitos jogos sem placar na RSSSF (bt, lt, drw, w/o; a fase regular da Spring de 2002 sem nenhum placar; a Spring de 2000 só com o campeão) e tabelas parciais ou presumidas; o Pacific Daily...
  - Autores dos gols só nas finais de 2017/18 e de 2024; os PDFs de estatísticas da GFA (citados pela Wikipédia, no Web Archive) dariam os autores e os artilheiros, inclusive o de 2026, que nenhuma fonte tem.
  - O ogol não tem jogos de 2015/16, 2016/17 e 2019/20 e tem só 28 dos 60 jogos de 2025: a conferência dessas edições ficou só com a Wikipédia (até 2019/20).
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Tigers FC (Guam): 2002 a 2006 x 2024; Anderson Bombers x Wild Bill's II; Carpet Masters x Tumon Taivon.
- **`nmi-1`** (fontes tentadas: site da NMIFA, Saipan Tribune, Marianas Variety e Web Archive (recusaram o acesso)):
  - Jogos incompletos em 2010 (36 de 56), 2011, 2013/14 (55 de 84), 2016 Fall, 2021 Fall, 2022 Spring (8 de 14), 2023 Spring, 2023 Fall e 2024 Spring (15 de 20): a RSSSF não tem os outros. Os resultados semanais da NMIFA...
  - 2013 Spring e 2016 Spring estão sem jogos: só os 2 primeiros da tabela final e a tabela de 21/04, e 2016 Spring sem vice. 2010, 2011, 2021 Fall e 2023 Fall estão só com o topo da classificação. Os jornais de Saipan (Saipan...
  - 2011: falta confirmar se o título é o da Division A (o que a RSSSF marca) ou o da Cup/Fall League de dezembro, que o Marianas Variety de 19/12/2011 chama de "men's league title"; os dois são do Inter Godfather's.
  - Artilheiros sem edição certa: Martin Jambor (Tan Holdings, 14, "2016") e Sunjoon Tenorio (MP United, 15, "2018") na Wikipédia, sem dizer se Spring ou Fall; Masatoshi Otsuka (2007) sem o número. O artigo "Marianas Soccer League...
  - Identidade sem fonte depois da pesquisa de 24/12/2026 (onde se procurou está na docstring do clubes_<pais>.py): Marianas Development Team (2024, 2026) x Men's Development Team 1 (2025); Korean One (2006/07) x KFAS (Korean FA /...
- **Lote 1 (achados da 1ª revisão):** IDN1-014 (RSSSF 0-1 x Arsip 2-2, as duas tabelas fecham; fica o 0-1), IDN1-015 (2013-0024, 2014-0083 e 21 datas do Arsip de 1998/99 a 2004), IDN1-017 (artilheiros de 2011/12, 2014, 2023/24 com gols diferentes e os de uma fonte só), KUW1-007 (grupo do rebaixamento; o Web Archive recusou), BHR1-005 (artilheiros em que a Wikipédia en e a ar batem, sem mostrar que uma não copia a outra), SGP1-003 (1992 e 1994: saíram da 1ª divisão, sem prova de rebaixamento), OMA1-004 e KUW1-006 (pares de grafias diferentes no nome).

## Recados da revisão de 02/01/2027 (1º: lote 1 e as ligas do site; 2º: 1ª revisão dos lotes 4 a 7) — 02/01/2027

Os dois recados de 02/01 juntos. Push pelo hash, um commit por liga (às vezes dois: o do recado e o da D-319). Commit do pacote de cada liga agora: irq `6732e403`, jor `330ac261`, vie `3d4b91ac`, sgp `0a05ebaa`, idn `e8874797`, cam `0febb2b5`, oma `797e123c`, kuw `246ac1a6`, bhr `c6074573`, tkm `95f720b5`, qat `2e07122a`, ksa `fdd6edc9`, uae `9b8f6fc4`, irn `072e8456`, tha `70a046d1`, mas `52999cf7`, uzb `9dc0a77c`, kor `e3706d73`, aus `54455f88`, chn `0014fdba`, jpn `bed3578d`; hkg `c7d97a96`, lib `4e610670`, ind `09fd3c0e`, kgz `806ffd5f`, tjk `d1b9e423`, ban `b7e5bbae`, phi `28521e8f`, tpe `c0e60da8`, syr `627a1225`, mya `05cf28f9`, mng `1fd86ade`, bhu `f4497fbf`, prk `7e5b683b`, mdv `cceae99c`, ple `0b5f5f8b`, bru `248e7826`, lao `296bc2c8`, mac `72ce36bd`, afg `fd110e04`, nep `a16e057b`, tls `85fa62ac`, sri `591b94de`, yem `4b0c7c4a`, pak `f5d07a75`, gum `2f7f5c9f`, nmi `0b347abd` (sem mudança).

**Campeão:** nenhum mudou (lib-1 2002/03 só muda o nome, Olympic Beirut -> Tripoli SC, pela D-318). **Vice:** só os das decisões: D-309 uae-1 2003/04 Shabab Al-Ahli; D-315 mdv-1 2018 Maziya; D-316 sri-1 1997 Renown SC. **3º:** uae-1 2003/04 Al-Shabab de Dubai e mdv-1 2018 Club Eagles (efeito das decisões); idn-1 1999/00 Persija, 2006 Persmin (RC5-596) e 1998/99 PSMS Medan (D-295, campanha com a semifinal; era o 3º antes do bloco de 30/12); sri-1 2007 Negombo Youth (SRI1-003); pak-1 1957 Balochistan (D-295 com isento: o Balochistan foi isento da 1ª fase; só as fases comuns: 2 pontos cada, saldo +2 x 0). **Partida_id:** nenhum jogo que já existia mudou de id; jogos novos no fim da temporada: uae-1 1997-0001 a 0120; cam-1 2008-0076 a 0086; tkm-1 2006-0081 a 0097 e 199899-0053 a 0057; ple-1 os 195 de 2010/11 e 2011/12; lib e bru, yem, gum (58), sri (18), tjk (16), lao (7), bhu (7), ban (1) com os resultados sem placar. lib-1: 121 jogos mudam só o nome do clube (D-318).

### 1º recado (lote 1 e as ligas do site)
- **RC5-597 (D-295):** o `_ordem_eliminados` / `ordem_na_fase` / `ordem_playoff` de cada liga: sem isento, a campanha toda (fases + mata-mata; por jogo quando o número de jogos difere); a D-268 só com isento; a disputa do 3º antes. Mudam posições do 4º para baixo em idn, irq (2007/08 Karbalaa 5º), kuw (1998/99; os pontos de bônus da 1ª fase não contam duas vezes), vie (1986, 1987, 1989, 1991, igual ao ordem_d295 da revisão), bhr (1999/00), aus (1984 APIA 5º, 1985 Sydney Olympic 7º, RC5-604), irn (1971/72 Tractor 14º); jor, sgp, tkm, oma, cam, ksa, chn: nada muda (o que o script aponta é classificação da página, D-74, ou temporada abandonada). Inclui IDN1-011, IRQ1-012, VIE1-005.
- **RC5-596** (idn-1): feito (acima).
- **Altos de rebaixamento:** RC5-600 ksa-1 (saem os 5 que ganharam a repescagem; entram 1985/86, 1993/94, 1994/95, 1996/97; 1992/93 Al-Tai fica, a sau93 e a en dizem que caiu, e o "Al-Ta'ee" 12º de 1993/94 é o Ohod); RC5-601 uae-1 (saem 1991/92 Kalba, 1997/98 Baniyas, 1999/00 Emirates; entram 2000/01 Emirates, 1993/94 Baniyas, 1996/97 Khor Fakkan e Al-Shaab; 1992/93 sem prova); RC5-602 aus-1 (1986 os 10 da reforma; sai 1993/94 Newcastle Breakers, desistiu); RC5-603 irn-1 (15 rebaixados: 1975/76, 1991/92, 1992/93, 1995/96 e os perdedores da repescagem de 2006/07, 2013/14, 2025/26). Conferidos edição a edição, sem mudança: qat, tha, kor (entra 2026 Gimcheon Sangmu, rebaixado por decisão da liga), jpn, chn, uzb, mas.
- **Decisões:** D-309 (uae-1), D-310 (chn-1 1961: os 19 dos torneios de cidade do 10º ao 28º), D-312 (bhr-1: 4 artilheiros; o clube pelo artigo do jogador onde en e ar divergem), D-313 (grafias entre temporadas seguidas no mesmo clube), D-311 (conferida).
- **RC5-605** (uae-1 1996/97): os 120 jogos da uae97 entram e fecham as duas tabelas.
- **Baixos:** RC5-593 jor, 594 sgp, 595 tkm (grafias; tkm 2005 "Berdimyrat Şamyradow"); RC5-598 vie (nota D-269 em 2003, 2009, 2011), 599 vie (Hòa Phát); RC5-606 jpn (2009-0252 em 12/09/2009 19:04, 2024-0360 em 24/08/2024, D-259); RC5-607 irn (Enes Mešanović); RC5-608 a 612 (grafias ksa, uae, irn, uzb, mas); RC5-613 uzb ("7 datas"), 614 chn ("9 times"), 615 qat (sem o "corrigido:"); KUW1-011 (Faraj Laheeb sai); IDN1-017 (11 artilheiros da Galatama, Wikipédia en + Arsip, a id pela D-312).
- **Sem prova (D-266):** AUS1-019, AUS1-020, UZB1-016, UZB1-017, e as fontes de IDN1-014, IDN1-015 e SGP1-003 (seção abaixo).

### 2º recado (1ª revisão dos lotes 4 a 7)
- **Altos:** KGZ1-001 (2003 Orto-Nur, Olimpia-85, Dinamo Bishkek), BAN1-001 (1991/92 os 10 do 11º ao 20º pela reforma de 1993), MNG1-001 (2015 Soyombiin Barsuud), BHU1-001 (os 5 de 2019, 2021, 2022), MDV1-001 (D-315), SRI1-001 (D-319, Matara 2003 com a marca): todos feitos.
- **Decisões:** D-315, D-316, D-317 (como está, nota), D-318 (lib-1), D-319, D-320 (yem-1 2025/26 fora).
- **Médios:** HKG1-001, HKG1-003 (reaberto: Tuen Mun 0-3 Tai Po pelo transfermarkt, a tabela de 2010/11 fecha; e as datas e rodadas dos 90 jogos de 2010/11), IND1-001, BAN1-002, BAN1-003, SYR1-001, SYR1-002, SYR1-003, MYA1-001, MNG1-002, BHU1-002 (2024 Gadze sem número: 27 x 23), PRK1-001, PRK1-002 (8 rebaixados sem posição), MDV1-002, PLE1-001, PLE1-002 (reaberto: 2011/12 inteira e 105 de 132 de 2010/11 pelo Soccerway), MAC1-001, MAC1-002, MAC1-009, MAC1-003 (reaberto), SRI1-003, PAK1-001, PAK1-003: feitos.
- **Baixos:** os outros ids de cada liga feitos, com estas exceções: syr-1 SYR1-004 com a nota "data entre 20/02 e 03/03"; kgz-1 KGZ1-005 2013-0072 sem data e 2020 não é erro; lao-1 os mandos de 2013, 2017-0046 e o 3º turno de 2019 ficam com nota; mdv-1 nomes com 2 grafias sem prova; YEM1-001 sem prova.
- **Código comum, em todas as 47 (cada liga tem a sua cópia):** (a) resultado sem placar: "bt"/"lt"/"w/o goals" -> vit_m/vit_v, "drw" -> emp, nunca "awd" (entraram os jogos listados acima; as tabelas fecham); (b) D-319 nas 47 (com a marca: mas 2009, uzb 7, chn 8, tha 2, vie 1, idn 2, oma 2, kuw 2 (2020/21 Al-Yarmouk e Al-Tadamon: caíram e voltaram pelo acesso), hkg 2, kgz 1, tjk 3, lao 1, mac 5, sri 1, syr 3, mya 3, mng 1, pak 1; sem a marca, com nota, os salvos por ampliação ou rebaixamento revogado: ind 4, hkg 2, kuw 6, cam 2, tha 3, qat 1, lao 1, mac 1, ban 1, bhr 2); (c) D-75 igual em todas (artilheiros só com 2 fontes que batem; as de uma fonte só saem); (d) grafias (D-313); (e) rebaixados fora da tabela, sem números (syr, prk, sri, lao, mac, afg, yem, pak); (f) D-295; (g) cidade de época (kgz Dordoi, tjk Parvoz e Barkchi, ind Odisha e Hyderabad, lib Tripoli, mdv Thoddoo, lao SHB, syr Al-Jazira, mya Shan United); (h) Soccerway e transfermarkt nos "sem-prova" (hkg 2010/11, ple 2010/11 e 2011/12, lib 2012/13, mdv 2018 e 2023, bru 2025/26 autores, lao 2022, mng 2024/25); (i) fichas regeneradas.

### Para a revisão olhar
- **pak-1 1957, o 3º:** Karachi -> Balochistan pela D-268 dentro da D-295 (o Balochistan foi isento da 1ª fase).
- **idn-1 1998/99, o 3º PSMS Medan:** a campanha com a semifinal (1,800 x 1,769); sem a semifinal seria o Persija.
- **sri-1 2007:** a semifinal 2-2 decidida nos pênaltis contada como empate (só assim o Negombo fica à frente). **sri-1 2016/17:** o artilheiro saiu (só o Sunday Times dá 18). **sri-1 2003 Matara:** a liga foi de 15 a 16, o que pode ser lido como ampliação; seguido o recado (marca e nota).
- **kuw-1 2020/21** Al-Yarmouk e Al-Tadamon com a marca (caíram e voltaram pelo acesso). **mac-1** D-319 além do recado: 2013 Kei Lun e MFA Development, 2017 Lai Chi, 2024 Sporting. **mya-1 2024/25** Rakhine United ("reprieved ... as only Yarmanya United were promoted") com a marca. **ind-1** sem a marca (revogados): 2017/18 Churchill Brothers, 2020/21 NEROCA. **uzb-1** 1996 Khorazm e Surkhon (um clube por província) sem a marca.
- **irn-1:** 6 rebaixados só das Wikipédias en e fa (1976/77 Ararat e Aboomoslem, 1977/78 Sepahan e Rah Ahan, 1992/93 Polyacryl e Esteghlal): sem a marca; entram se a D-312 valer para rebaixamento.
- **tjk-1 2021:** en e ru dão 18, a soma do transfermarkt 19: sem artilheiro. **mya-1:** a soma das caixas da Wikipédia não conta como 2ª fonte da Golden Boot (mesma Wikipédia). **bhr-1:** o clube do Rico (Al-Muharraq) e do Kamil Al-Aswad (Al-Riffa) pelo artigo do jogador. **hkg-1 2014/15:** Giovane 17 (en e zh), não os 15 da soma. **ksa-1 1992/93:** a linha "Al-Ta'ee" de 1993/94 passa ao Ohod.
- **uzb-1 2017:** 7 jogos "awarded 0-0 loss to Obod" seguem "awd" sem gols (derrota dos dois?): talvez wo_m/wo_v. **chn-1 1961:** o Heilongjiang à frente do Guangzhou Qianwei pela posição da página no torneio de Changchun, contra a campanha.

**Testes:** as 47 ligas refeitas e iguais às dos agentes; teste de carga OK em todas; difpartidas: nenhum id antigo trocou de jogo; titulos.py: só as decisões. Conferido no fim que a pasta e o GitHub têm o mesmo conteúdo nas 47 ligas (dois envios que não tinham chegado, pak-1 e phi-1, foram refeitos).

**Prontas:** as 47. Sobem/recarregam pelos commits acima depois da reconferência: as 21 do lote 1 e do site; as 26 dos lotes 4 a 7 (kgz, ban, mng, bhu, mdv e sri com os altos feitos).

## Fechados por falta de prova (D-266), 02/01/2027, e reabertos

**Fontes tentadas (pedido da revisão de 02/01):**
- **IDN1-014** (`idn-1`, RSSSF 0-1 x Arsip 2-2; as duas tabelas fecham; fica o 0-1): RSSSF, Arsip, Wikipédia en (copia a RSSSF), busca na web.
- **IDN1-015** (`idn-1`, 2013-0024, 2014-0083 e 21 datas do Arsip de 1998/99 a 2004): Wikipédia en e id (não têm os jogos), transfermarkt (não cobre antes de 2011), busca na web.
- **SGP1-003** (`sgp-1`, 1992 e 1994: saíram da 1ª divisão, sem prova de rebaixamento): RSSSF sing92 a sing95 e singlowchamp; Wikipédia en (Singapore Football League, FAS Premier League, 1994 FAS Premier League, Jurong FC, Gombak United FC, Tampines Rovers FC); busca na web (só a manchete "FAS' NO TO TYRWHITT", New Paper, jan/1995, sem o texto).
- **AUS1-019 e AUS1-020** (`aus-1`, datas e mandos sem 3ª fonte): RSSSF e ozfootball (as duas que divergem), ogol (só 1977-1983), Wikipédia en (infobox e chaves sem o mando), Trove (API v2 410, v3 pede chave), worldfootball.net (403), transfermarkt (sem a NSL antes de 2005), busca na web, hufc.com.au.
- **UZB1-016** (`uzb-1`, placares sem 3ª fonte): RSSSF, Wikipédia ru e en, transfermarkt (desde 2003), futbol24 2002 (vazia), a lista da página "Uzbek El Clasico" da Wikipédia en (sem fonte e com outra data).
- **UZB1-017** (`uzb-1`, desempate): o regulamento da PFL não foi achado; a Wikipédia en só tem a regra genérica do modelo da tabela, sem fonte.
- **uae-1 1992/93** (Khor Fakkan, Kalba e Al-Urooba saem de 1993/94 sem prova de rebaixamento): RSSSF uae93 e uae94, Wikipédia en (campo relegated vazio), Wikipédia ar (404).
- **YEM1-001** (`yem-1`, identidade): artigo ar do 22 May, kooora team=1761 (404), imprensa.
- **LIB1-005** (`lib-1`): também o transfermarkt. **HKG1-005** (`hkg-1`): também o transfermarkt e o Soccerway (o Soccerway dá 1-1, como a RSSSF).

**Reabertos e resolvidos em 02/01 (saem da lista de 30/12):** `hkg-1` 2010/11 (Tuen Mun 0-3 Tai Po pelo transfermarkt; datas e rodadas dos 90 jogos); `ple-1` 2010/11 e 2011/12 (Soccerway; faltam 27 jogos de 2010/11, da 1ª à 4ª rodada); `lib-1` 2012/13 (3 datas pelo transfermarkt + Soccerway); `mdv-1` 2018 e 2023 (Soccerway); `bru-1` autores de 2025/26 (súmulas do transfermarkt); `lao-1` 2022-0058 e 2025/26 (Soccerway); `mng-1` 2024/25 (3 mandos); `mac-1` 2024 (o -3 do Sporting, pela Wikipédia zh com o PDF da federação); `tjk-1` os artilheiros de 1992-2019 (Wikipédia ru).

## 3º recado da revisão de 02/01/2027 (reconferência das 47; RC5-643 a 678, D-321, D-323 a D-325) — 02/01/2027

A revisão reconferiu as 47 (nenhum alto, 37 abertos). Feito tudo o que o recado pediu, cada liga no seu código e pacote, push pelo hash.

**Commit do pacote de cada liga (agora):** irq 8ae4b45f8 | jor efc101ffb | vie e572b6587 | sgp 69e811ddd | idn c9a251e98 | cam ea5040590 | oma 797e123c (sem mudança) | kuw eb571d425 | bhr 68345d37b (ficha 2bf7dc309) | tkm 36983b38a | qat 7283441b0 | ksa cee5d5e0e | uae 0bfcd6969 | irn a902fbc25 | tha 70a046d1 (sem mudança) | mas cb4168301 | uzb 4cf284df4 | kor d33fd793d | aus 2ef9a97c1 | chn ccfd14c17 | jpn 9e9b94b0a | hkg caecf1f9e | lib 6be5b45d1 | ind 3d38291d1 | kgz 0b34d09c8 | tjk f3db934e1 | ban b7e5bbae (sem mudança) | phi 28521e8f (sem mudança) | tpe d4410b445 | syr 627a1225 (sem mudança) | mya 11a6229a3 | mng 1fd86ade (sem mudança) | bhu f0f9ddf85 | prk 7e5b683b (sem mudança) | mdv 63cdfad2f | ple 0b5f5f8b (sem mudança) | bru 47119da13 | lao 296bc2c8 (sem mudança) | mac 72ce36bd (sem mudança) | afg fd110e04 (sem mudança) | nep 33dce4be4 | tls 00a0b2a2e | sri 11072cd63 | yem 9dfe64c81 | pak 01d545695 | gum 4356fc673 | nmi 0b347abd (sem mudança).

**Campeão e vice:** nenhum mudou. **3º:** `pak-1` 1960 Pakistan Railways (era Punjab): por jogo só com grupos de tamanhos diferentes (D-263, RC5-673); os dois semifinalistas pelos pontos crus da campanha (o Railways empatou a semifinal e perdeu o desempate). **Rebaixados:** `kuw-1` 2020/21 Al-Yarmouk e Al-Tadamon sem a marca (D-323); `tkm-1` 2015 e 2016 Turan Daşoguz com a marca (D-319, RC5-650); `irn-1` os 6 da D-325 seguem sem a marca, agora com a nota; nenhum outro.

**Partida_id:** nenhum id antigo trocou de jogo (difpartidas). Jogos novos no fim da temporada: `cam-1` 2008-0087 a 0090 (os 4 dados 0-3 contra o Moha Garuda, RC5-652); `irq-1` 197778-0091 (Amanat Baghdad 0-1 Al-Sinaa, que faltava: a página escreve "[Oct 289"). Códigos trocados em jogos que já existiam: `tkm-1` 75 awd -> wo_m/wo_v; `kgz-1` 24; `uzb-1` 7 (Obod 2017) + 2001-0146 (era awd 3-0 inventado; a tabela da RSSSF fecha sem gols); `kuw-1` 200304-0095. `irq-1` 1977/78: 3 mandos pela matriz da Wikipédia (0005, 0015, 0017; a tabela fecha) e 7 rodadas/datas pela data lida.

**Por id:**
- **RC5-643** (`vie-1` 1986): a tabela da última fase, num grupo só, vale como está (regra do `irq-1`): Sở Công nghiệp 4º, Nam Định 5º, Công An TP HCM 6º.
- **RC5-644** (grafias D-313): `vie-1` 54 (81 gols), `irq-1` 10 (16), `idn-1` 56 (91); "Hilton Mauro Moreira" sem o caractere de controle. O grafias.py da revisão dá 0 grupos nas três.
- **RC5-645** (`idn-1` 1998/99): a conta na linha (PSMS 27 em 15 = 1,800, com a semifinal; Persija 23 em 13 = 1,769); a mesma nota nos semifinalistas de 9 outras temporadas.
- **RC5-646** (`idn-1` Galatama): a fonte diz que o Arsip e a en são uma fonte só; 1983/84, 1985 e 1986/87 ficam pelo Arsip com o número da id (13, 13, 8) na fonte (D-253); 1992/93 com uma 2ª fonte nova, o bola.com (01/04/2016; `data/coleta/idn-1/noticias/`).
- **RC5-647 / D-324 nas 47:** auditado cada artilheiro. Saem: `idn-1` 1997/98 (Kurniawan: só a RSSSF; o artigo en cita a RSSSF), `uae-1` 2003/04 (a en dá outro jogador) e 2004/05 (a soma sem todos os jogos; a en dá outro), `bru-1` 2007/08 (2) e 2009/10 (só a Wikipédia; a soma cobre 84% e 87%). Entram: `tjk-1` 2021 Manuchekhr Dzhalilov 18 (en + ru, RC5-672), `irn-1` 2018/19 Kiros 16 (soma + en), `tpe-1` 2022 Marc Fenelus 19, `mya-1` 2018 Joseph Mpande 18, `nep-1` 2010 Santosh Saukhala 20; `bhu-1` 2024 Richard Gadze ganha clube e número (27). Mudam de número ou de jogador: `ksa-1` (RC5-656) 1983/84 Abo Dawood 14, 2002/03 Tenorio 15, 2005/06 Al-Mahyani 16 e 1995/96 Ohene Kennedy 14, pelas Wikipédias en e ar (D-312: divergem em 2001/02), com a soma e a RSSSF na fonte. Ficam pela D-253 (o jogador confirmado, o número da soma de 95%): `vie-1` 2005 Kesley 19, `sgp-1` 2002 e 2003, `jor-1` 2000 Tadros 23, `uae-1` 2002/03 Montecinos 17, `lib-1` 2003/04 e 2004/05, `uzb-1` 1993; pela lista oficial: `kor-1` 2021 Joo Min-kyu 22, `qat-1` 2011/12 e 2012/13. `irq-1` 2005/06, 2009/10 e 2010/11: a lista da mesma RSSSF não conta; ficam pela soma + o top_goalscorer da en (cita o Goalzz). Nos outros, a 2ª fonte escrita na coluna fonte (chn 20, uzb 10, mas 5, ksa 25, uae 14, qat, sgp, jor, vie, gum, mdv, mya).
- **RC5-648** (mesmo clube, dois jogos no dia): `irq-1` 1977/78 (a data "[Oct 289" = 28/10, que resolveu o Salahaddin); 2002/03 0268 sem data ("Mar ? (after Mar 21)"); 2004/05 0121, 0122, 0124 e 0125 sem data, com a nota (D-266 abaixo); 2007/08 0316 fica: é o desempate no mesmo dia, com a nota. `idn-1` 1990/92 0125 a 0127 sem data (o bloco "29/02/1991", dia que não existe) e 1998/99 0119 sem data.
- **RC5-649 / D-323** (`kuw-1` 2020/21): sem a marca, com a nota "caiu para a First League na fase de classificação e subiu por ela (RSSSF kuw2021: Promoted); joga 2021/22".
- **RC5-650** (`tkm-1` 2015 e 2016): Turan Daşoguz com a marca e a nota (D-319; cópia da Wikipédia ru de 2016 em `data/coleta/tkm-1/wikipedia/temporadas_ru/`).
- **RC5-651** (`tkm-1`, `kuw-1`): os 75 da tkm-1 e o 200304-0095 da kuw-1 = wo_m/wo_v, no leitor; só o tkm 2011-0089 segue "awd" sem gols.
- **RC5-652** (`cam-1` 2008): os 4 jogos entram "awd" 0-3, sem data, com a nota da RSSSF; 90 de 90 e a tabela fecha. O mando é o contrário do outro jogo do par (a página não diz).
- **RC5-653** (`tkm-1` 199899-0053): rodada vazia, nota "rodada entre 20 e 22 (a página dá só o intervalo)"; os outros 22 jogos sem placar conferidos.
- **RC5-654:** `cam-1` N.S. Ahiem, Chhun Kirivatharo, Oladiji N. Olatunde; `tkm-1` Witaliý Alikperow (e, pela mesma chave v/w, Dawid Aýrumýan e Rowsan Meredow).
- **RC5-655** (`bhr-1`): a ficha cita os 4 artilheiros da D-312.
- **RC5-656:** ver RC5-647 (o `ksa-1/importar.py` faz a conferência com a en e a ar; 11 páginas ar novas).
- **RC5-657** (`irn-1`): Reza Enayati de 2001/02 a 2004/05 (48 gols); artilheiro 2001/02 Reza Enayati 17 (soma + en) e 2004/05 "Reza Enayati".
- **RC5-658** (`uzb-1` 2017): os 7 do Obod = wo_m/wo_v.
- **RC5-659** (`aus-1`): gols 112 linhas em 40 grupos e cartões 96 em 22; 0 grupos no teste da revisão.
- **RC5-660** (`chn-1`): 6 pares (8 gols), com a regra geral (apóstrofo, acento, espaço).
- **RC5-661** (`kor-1`): Lúcio e Eder com um nome só nos gols e nos cartões.
- **RC5-662** (`jpn-1`): o artilheiro com o nome dos gols nos 11 casos e em mais 5 (Diaz, Mboma, Kennedy 2x, Olunga); Otze = Frank Ordenewitz (1994: a soma passa a 30, a da lista).
- **RC5-663** (`uae-1` 1996/97): jogos_esperados 120, tabelas_conferidas 2; tabelas_conferidas agora conta só as conferidas (1989/90 e 2004/05 passam a 0).
- **RC5-664** (`uae-1` 1992/93): a nota nos 3, sem a marca.
- **RC5-665** (`kor-1` 2026): o 12º passa de "rebaixamento" a "meio" nas 38 rodadas (o pacote não tem zona de repescagem).
- **RC5-666** (`irn-1`): a nota do motivo em cada saída (1973/74 "as fontes não dizem por quê"; 1974/75 Oghab excluído pela federação; Ab-o-Bargh; 1999/00 Bahman; 2006/07 Pas Tehran; 2007/08 Saba Battery; 2017/18 Gostaresh Foolad).
- **RC5-667** (`hkg-1`): o "*" sai de 36 autores; os 9 pares juntados; Mingazov 2022/23 soma 17.
- **RC5-668** (`kgz-1`): 24 jogos = wo_m/wo_v (16 wo_m, 8 wo_v); ficam "awd" 1994-0181 e 2004-0143.
- **RC5-669 a 671** (uma letra): `lib-1` 53 juntadas (62 gols), `ind-1` 31 (35), `kgz-1` 36 (52); os que ficaram separados (iniciais ou prenomes diferentes, dois sobrenomes reais) estão no explicacoes.py de cada liga.
- **RC5-672:** ver RC5-647.
- **RC5-673** (`sri-1` 2013): Upcountry Lions 11º, Saunders 12º. A mesma correção (por jogo só com grupos de tamanhos diferentes) em `pak-1`, `idn-1`, `vie-1` e `bhr-1`.
- **RC5-674** (`pak-1` 1999): WAPDA 12º, NWFP 13º. O mesmo trecho corrigido em `sri-1`, `yem-1`, `idn-1`, `vie-1` e `bhr-1` (kuw, tkm e oma comparam só pela tabela do grupo, no caminho da D-268: ali a tabela é a oficial). Mudam posições do meio: `idn-1` 1993/94, 1995/96, 1996/97, 1998/99, 2001 e 2014 (o Persepam, rebaixado, de 16º a 14º); `vie-1` 1991 e 1996 (Cần Thơ e Huế, os dois rebaixados, trocam); pódio e rebaixados iguais.
- **D-321** (com isento, vitórias e saldo nas fases comuns): só a `pak-1` tem isento: 1960 Karachi B 5º, NWFP 6º, Balochistan 7º; 1961/62 e 1984 mudam no meio.
- **RC5-675, 676:** `yem-1` 2010/11 e 2023/24 e `pak-1` 2018/19: posição vazia, a marca e a nota ficam.
- **RC5-677** (`bru-1`): Pedrinho = Pedro Alves nos 22 gols.
- **RC5-678** (`tls-1`): a ficha tira 2026 dos anos sem artilheiro e cita a Rafa FM.

**Fechado por falta de prova (D-266):** `irq-1` 2004/05 0121, 0122, 0124, 0125 (qual das duas rodadas tem a data errada): RSSSF, matriz da Wikipédia en (sem datas), Goalzz e kooora pela busca, ogol (não cobre 2004/05). `idn-1` 1997/98 artilheiro: RSSSF indo98, artigo en da temporada (cita a RSSSF), lista de campeões da en (sem artilheiro), busca na web. `bru-1` 2007/08 e 2009/10 artilheiros: RSSSF (só os nomes), Wikipédia en, busca na web (só cópias da Wikipédia). Aceitos pela revisão: AUS1-019, AUS1-020, UZB1-016, UZB1-017, YEM1-001.

**Testes:** as 47 refeitas e iguais às dos agentes (verificar.sh contra o origin/main); teste de carga OK; difpartidas: nenhum id antigo trocou de jogo; titulos.py: campeão e vice iguais. Pasta = GitHub nas 47.
