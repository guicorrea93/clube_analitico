# Campeonato Birmanês (`mya-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/mya-1/pacote/`, do código `coleta/mya-1/` e do relatório `docs/coleta/mya-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 30, de 1995/96 a 2025/26; 9 sem jogos.
- **Jogos:** 2192 (2192 com placar); **gols:** 6627; **gols com autor:** 4052 (61%); **cartões:** 0.
- **Clubes:** 45; **artilheiros:** 4 edições com artilheiro (5 linhas, com empates).
- **Classificação final:** 24 edições; **tabelas publicadas guardadas para conferência:** 301 linhas.
- **No banco:** sim; **último commit do pacote:** 05cf28f9.
- **Observação da competição:** a Premier League de Rangum (1995/96 a 2008/09, liga dos clubes dos ministérios, a 1ª divisão do país) e a Myanmar National League (2009/10 em diante, profissional); 2021 não foi disputada (o golpe militar); de 1995/96 a 2001/02 e em 2006/07 só o campeão

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 30. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1995/96 a 2025/26, as 30 edições da lista de campeões da RSSSF, `myanchamp.html`, "Number of Titles (30, since 1995/96)"): a Premier League de Rangum (1995/96 a 2008/09, 14 edições, a liga dos clubes dos ministérios, que a Wikipédia chama de "the top division of football in Myanmar from 1996 to 2009") e a Myanmar National League (2009/10 em diante, 16 edições, profissional). Campeão: a lista da RSSSF (a mesma da Wikipédia); vice: o 2º da tabela. Títulos: Finance and Revenue 11, Shan United 7, Yangon United 5, Yadanarbon 4, Ministry of Commerce (Mianmar) 2, Yangon City Development Committee 1.

**Fontes:** RSSSF (`data/coleta/mya-1/rsssf/`, pasta `tablesm/`: as páginas de temporada que a lista de campeões liga e a das datas de fundação dos clubes, `myanfound.html`; a tabela e as rodadas com a data; sem autores na MNL); ogol (competição "liga-myanmar", jogos de 2010 em diante; os rótulos "2009", "2024" e "2025" são as temporadas 2009/10, 2023 e 2024/25, `baixar_ogol.ROTULO`; `data/coleta/mya-1/ogol/` e `data/cache/ogol-mya-1/`); Wikipédia em inglês (os artigos da liga e da Myanmar Premier League; os artigos das temporadas da MNL: a tabela, a matriz de resultados e as caixas de jogo, "football box", com os autores dos gols, o estádio e o público, de 2013 em diante; os artigos dos clubes, em `data/coleta/mya-1/wikipedia/clubes/`). Os artigos das temporadas da Premier League (2000, 2003 a 2008) copiam a tabela da RSSSF e não são lidos.

**Clubes:** 45. Nome sem o patrocinador e sem o "FC"; na Premier League, o nome do ministério por extenso ("Ministry of Energy"; a RSSSF usa também "Energy", "MOE"); "(Mianmar)" quando o nome já é de um clube de outro país (Ministry of Commerce, Ministry of Transport, Royal FC); o exército é "Tatmadaw". Identidade pela regra D-29 a (motivos no `coleta/mya-1/clubes_mya.py`): Shan United = Kanbawza (levado de Yangon para Taunggyi em 2009, com os 7 títulos juntos, como a RSSSF e a Wikipédia contam); Yangon United = Air Bagan (fundado em 2007 como Air Bagan); Finance and Revenue = Customs; Ayeyawady United = Delta United; Hantharwady United = Okkthar United; Rakhine United = Rakhapura United; Magwe = Magway; Chinland = GFA; Sagaing United = Mahar United; Dagon Star United = Dagon; City Yangon = Horizon; Yangon City Development Committee = YCDC = "Municipal" (2002/03 e 2003/04); Ministry of Communications, Posts and Telegraphs = "MAPT" (a RSSSF pergunta "Municipal?", mas o YCDC está na mesma tabela); Myanmar Railways = MRT; Ruby Dragon = Padamya Naga. Clubes à parte: Myawady (2009, do Ministério da Defesa) ≠ Tatmadaw ≠ Mawyawadi (2012); Banner ≠ Myanmar Railways (a RSSSF diz "renamed or merged into MRT" em 2006, mas os dois estão na tabela de 2005/06); Yarmanya United (2024) ≠ Southern Myanmar.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2017: os 5 jogos que faltavam ao Nay Pyi Taw, que abandonou a liga, e o GFA x Yadanarbon); os jogos anulados ficam de fora (2020). Jogos: a RSSSF (com a data); o ogol em 2011 e 2012 (a RSSSF só tem a tabela). Correções com prova em `coleta/mya-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima. 3 pontos por vitória em todas as edições com tabela. Autores dos gols: as caixas de jogo da Wikipédia (2013 em diante; só nos jogos com o mesmo placar e com o autor de todos os gols) e a RSSSF (2002/03 e 2008/09, poucos jogos). Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 17.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (13): 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2001/02, 2002/03, 2003/04, 2004/05, 2006/07, 2007/08, 2008/09.
- **Edições com menos jogos que o esperado:** 2002/03 (42 de 91), 2003/04 (7 de 120), 2004/05 (41 de 120).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 5 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 10 | 268 | 100% | 0% | 66% | 0% | 0% | 0% | 4% | 0.0 |
| 2010s | 10 | 1348 | 100% | 0% | 100% | 65% | 0% | 0% | 57% | 0.0 |
| 2020s | 5 | 576 | 100% | 0% | 99% | 97% | 0% | 0% | 94% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1995/96 a 1998/99:  clubes
- 1999/00: 12 clubes
- 2000/01 a 2001/02:  clubes
- 2002/03: 14 clubes
- 2003/04 a 2005/06: 16 clubes
- 2006/07 a 2008/09: 14 clubes
- 2009/10: 8 clubes
- 2010: 11 clubes
- 2011: 12 clubes
- 2012: 14 clubes
- 2013 a 2019: 12 clubes
- 2020 a 2022: 10 clubes
- 2023 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1995/96 a 1998/99: 
- 1999/00: 3
- 2000/01 a 2001/02: 
- 2002/03 a 2005/06: 3
- 2006/07: 
- 2007/08 a 2025/26: 3

**Nome oficial:**

- 1995/96 a 2008/09: Myanmar Premier League <ano>
- 2009/10 a 2025/26: Myanmar National League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1995/96 a 1998/99: pontos corridos (sem a tabela: só o campeão)
- 1999/00: pontos corridos, 12 clubes (sem jogos: só a tabela final)
- 2000/01 a 2001/02: pontos corridos (sem a tabela: só o campeão)
- 2002/03: pontos corridos, 14 clubes (jogos incompletos)
- 2003/04 a 2004/05: pontos corridos, 16 clubes (jogos incompletos)
- 2005/06: pontos corridos, 16 clubes
- 2006/07: pontos corridos, 14 clubes (só a lista dos clubes e o campeão)
- 2007/08: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 2008/09: pontos corridos, 14 clubes (só a tabela de março, a ordem dos 5 primeiros da tabela final e 2 jogos)
- 2009/10: pontos corridos, 8 clubes
- 2010: pontos corridos, 11 clubes
- 2011: pontos corridos, 12 clubes
- 2012: pontos corridos, 14 clubes
- 2013 a 2019: pontos corridos, 12 clubes
- 2020 a 2022: pontos corridos, 10 clubes
- 2023 a 2025/26: pontos corridos, 12 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 24 edições

**Observações das edições:**

- 1995/96: a RSSSF e a Wikipédia ("1996") só têm o campeão
- 1996/97: a RSSSF e a Wikipédia ("1997") só têm o campeão
- 1997/98: a RSSSF e a Wikipédia ("1998") só têm o campeão ("Champions 1998: Yangon City Development")
- 1998/99: a RSSSF e a Wikipédia ("1999") só têm o campeão
- 1999/00: a RSSSF só tem a tabela final, sem os jogos (Wikipédia: "2000", a mesma tabela)
- 2000/01: a RSSSF e a Wikipédia ("2001") só têm o campeão
- 2001/02: a RSSSF só tem o campeão ("Champions 2002") e um jogo da fase eliminatória ("Final match of elimination round": Ministry of Finance and Revenue 3-2 Ministry of Forestry), que fica fora; a Wikipédia ("2002") só tem o campeão
- 2002/03: a RSSSF tem a tabela final e 44 dos 91 jogos ("Known Results"), alguns com os autores; os 2 jogos do "Infantry", que não está na tabela, ficam fora (fontes.FORA_DA_TABELA); a Wikipédia ("2003") copia a tabela
- 2003/04: a RSSSF tem a tabela final e só 7 jogos (a Wikipédia, "2004", copia a tabela)
- 2004/05: turno único com 16 clubes: a RSSSF tem a tabela de 15 (o Padamya Naga, = Ruby Dragon, sem os números: "?"; a nota "12 more wins than losses, overall goal difference 48" diz que ele teve 12 derrotas a mais que vitórias e saldo de -48) e 41 dos 120 jogos, de março a maio de 2005; os jogos de junho e julho de 2004 da página ficam fora ("2004 matches probably not part of season", fontes.ANTES); a Wikipédia ("2005") copia a tabela
- 2005/06: turno único com 16 clubes, todos os 120 jogos com a data e a rodada (RSSSF); a Wikipédia ("2006") copia a tabela
- 2006/07: a RSSSF só tem os 14 participantes e o campeão ("Champions: Finance and Revenue [aka Customs]"); a lista dos participantes marca o Kanbawza com "(champions)", que não bate com a lista de campeões da RSSSF nem com a Wikipédia ("2007": Finance and Revenue); o Ministry of Electric Power e o Ministry of Communications, Post and Telephone caíram
- 2007/08: a tabela da RSSSF é incoerente e entra como publicada (decisão do Guilherme de 23/12/2026): os clubes têm de 9 a 13 jogos, o total de jogos é ímpar (151 participações), e a própria RSSSF avisa "1 more win than loss; odd number of matches; total goal difference +1"; o Ministry of Commerce aparece com 5 pontos a menos ("[-5]"); o campeão é o Finance and Revenue, como na lista de campeões; Ministry of Commerce (Mianmar): -5 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2008/09: a RSSSF só tem a tabela de março (8 rodadas, "Table (Mar)", em tabelas_publicadas, com o Air Bagan com "[-3?]"), a ordem dos 5 primeiros da tabela final ("Top Final Table": a classificação) e 2 jogos da 1ª rodada; a Wikipédia ("2009") só tem o campeão
- 2009/10: primeira temporada da Myanmar National League (a liga profissional, de setembro de 2009 a janeiro de 2010); a lista da RSSSF põe o mesmo clube na frente nos dois jogos de 20 dos 28 pares, e não há outra fonte do mando (o ogol não tem os jogos; a Wikipédia não tem a matriz): fica o mando da lista
- 2010: a lista da RSSSF e o ogol põem o mesmo clube na frente nos dois jogos de 12 pares (11 no ogol, os mesmos), e a Wikipédia não tem a matriz: fica o mando da lista; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2011: a RSSSF só tem a tabela final; os jogos são os do ogol (o ogol põe o Yangon United em casa nos dois jogos com o Ayeyawady United, 29/05 e 28/09; sem outra fonte do mando)
- 2012: a RSSSF só tem a tabela final; os jogos são os do ogol
- 2013: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 117 jogo(s) pelas caixas de jogo do artigo da Wikipédia (333 gols)
- 2014: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); autores dos gols de 108 jogo(s) pelas caixas de jogo do artigo da Wikipédia (353 gols); correção na página da RSSSF: rodada 20 (14/09/2014): a RSSSF dá "GFA 0-1 Magwe", o mesmo mando e o mesmo placar do jogo da rodada 8 (23/03); a caixa de jogo da Wikipédia e o ogol dão Magwe 1-0 GFA, e a tabela da RSSSF fecha igual
- 2015: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 42 jogo(s) pelas caixas de jogo do artigo da Wikipédia (152 gols)
- 2016: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 114 jogo(s) pelas caixas de jogo do artigo da Wikipédia (339 gols)
- 2017: o Nay Pyi Taw abandonou a liga no 2º turno: os 5 jogos que faltavam dele foram dados ao adversário por 3-0 (RSSSF: "awarded 0-3, Nay Pyi Taw forfeited"); o GFA x Yadanarbon também foi dado (0-3); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 108 jogo(s) pelas caixas de jogo do artigo da Wikipédia (306 gols); autor homônimo: as caixas da Wikipédia escrevem "Nyi Nyi Aung(2)" para separar dois jogadores de mesmo nome; fica "Nyi Nyi Aung (Hantharwady, n. 2)"
- 2018: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); autores dos gols de 123 jogo(s) pelas caixas de jogo do artigo da Wikipédia (387 gols); artilheiro: a soma dos gols com autor (387 de 392; caixas de jogo da Wikipédia en) dá Joseph Mpande (18), a Golden Boot da Wikipédia en (Myanmar National League), Joseph Mpande (18), e o transfermarkt, Joseph Mpande, Sekou Sylla (17); sem duas fontes independentes iguais, fica de fora (D-75)
- 2019: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 117 jogo(s) pelas caixas de jogo do artigo da Wikipédia (372 gols); autor homônimo: as caixas da Wikipédia escrevem "Nyi Nyi Aung(2)" para separar dois jogadores de mesmo nome; fica "Nyi Nyi Aung (Hantharwady, n. 2)"
- 2020: a liga parou de 24/03 a 21/08/2020 pela covid-19; na parada, o Chin United e o Zwekapin United desistiram e os jogos deles foram anulados (RSSSF: "withdrew; all results annulled", 21 jogos): a tabela válida tem 10 clubes e 90 jogos, e o Shan United é o campeão (decisão do Guilherme de 23/12/2026); os jogos anulados ficam fora; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 84 jogo(s) pelas caixas de jogo do artigo da Wikipédia (275 gols); autor homônimo: as caixas da Wikipédia escrevem "Aung Moe Htwe(2)" para separar dois jogadores de mesmo nome; fica "Aung Moe Htwe (Hantharwady, n. 2)"; artilheiro: a soma dos gols com autor (275 de 284; caixas de jogo da Wikipédia en) dá Patrick Edubat, Success (14), a Golden Boot da Wikipédia en (Myanmar National League), Raphael Success (16), e o transfermarkt não tem a lista completa; sem duas fontes independentes iguais, fica de fora (D-75)
- 2022: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 80 jogo(s) pelas caixas de jogo do artigo da Wikipédia (264 gols); autor homônimo: as caixas da Wikipédia escrevem "Aung Moe Htwe(1)" para separar dois jogadores de mesmo nome; fica "Aung Moe Htwe (Hantharwady, n. 1)"
- 2023: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 116 jogo(s) pelas caixas de jogo do artigo da Wikipédia (397 gols)
- 2024/25: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores dos gols de 115 jogo(s) pelas caixas de jogo do artigo da Wikipédia (416 gols)
- 2025/26: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); autores dos gols de 110 jogo(s) pelas caixas de jogo do artigo da Wikipédia (423 gols)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Finance and Revenue: 11
- Shan United: 7
- Yangon United: 5
- Yadanarbon: 4
- Ministry of Commerce (Mianmar): 2
- Yangon City Development Committee: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1995/96 | Finance and Revenue | — |
| 1996/97 | Finance and Revenue | — |
| 1997/98 | Yangon City Development Committee | — |
| 1998/99 | Finance and Revenue | — |
| 1999/00 | Finance and Revenue | Ministry of Home Affairs |
| 2000/01 | Ministry of Commerce (Mianmar) | — |
| 2001/02 | Finance and Revenue | — |
| 2002/03 | Finance and Revenue | Ministry of Commerce (Mianmar) |
| 2003/04 | Finance and Revenue | Ministry of Energy |
| 2004/05 | Finance and Revenue | Ministry of Commerce (Mianmar) |
| 2005/06 | Finance and Revenue | Ministry of Commerce (Mianmar) |
| 2006/07 | Finance and Revenue | — |
| 2007/08 | Finance and Revenue | Shan United |
| 2008/09 | Ministry of Commerce (Mianmar) | Finance and Revenue |
| 2009/10 | Yadanarbon | Ayeyawady United |
| 2010 | Yadanarbon | Zeyar Shwe Myay |
| 2011 | Yangon United | Ayeyawady United |
| 2012 | Yangon United | Shan United |
| 2013 | Yangon United | Nay Pyi Taw |
| 2014 | Yadanarbon | Yangon United |
| 2015 | Yangon United | Yadanarbon |
| 2016 | Yadanarbon | Yangon United |
| 2017 | Shan United | Yangon United |
| 2018 | Yangon United | Shan United |
| 2019 | Shan United | Ayeyawady United |
| 2020 | Shan United | Hantharwady United |
| 2022 | Shan United | Yangon United |
| 2023 | Shan United | Yangon United |
| 2024/25 | Shan United | Yangon United |
| 2025/26 | Shan United | Yangon United |

**Rebaixados marcados na classificação:** 27 em 14 edições (só onde a tabela publicada marca a queda); quem mais caiu: Chinland (4), Rakhine United (3), Southern Myanmar (3), Ministry of Electric Power (2), Chin United (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2007/08: Ministry of Commerce (Mianmar) -5

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mya-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **2014 · 1:** «2-1 Nay Pyi Taw          
GFA                  0-1 Magwe» → «2-1 Nay Pyi Taw          
Magwe                1-0 GFA»: rodada 20 (14/09/2014): a RSSSF dá "GFA 0-1 Magwe", o mesmo mando e o mesmo placar do jogo da rodada 8 (23/03); a caixa de jogo da Wikipédia e o ogol dão Magwe 1-0 GFA, e a tabela da RSSSF fecha igual

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 1)

- **2007/08:** a tabela da RSSSF é incoerente e entra como publicada (decisão do Guilherme de 23/12/2026): os clubes têm de 9 a 13 jogos, o total de jogos é ímpar (151 participações), e a própria RSSSF avisa "1 more win than loss; odd number of matches; total goal difference +1"; o Ministry of Commerce aparece com 5 pontos a menos ("[-5]"); o campeão é o Finance and Revenue, como na lista de campeões

### Identidade dos clubes

Regras em `coleta/mya-1/clubes_mya.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga de Mianmar: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube sem o patrocinador e sem o "FC", na grafia da RSSSF ou do artigo da Wikipédia em inglês
(Yadanarbon, Shan United, Yangon United, Hantharwady United...). Na Premier League de Rangum (1995/96 a 2008/09) quase
todos os clubes são de ministérios e órgãos do governo, com o nome do ministério por extenso ("Ministry of Energy"; a
RSSSF usa também o nome curto e a sigla: "Energy", "MOE", "Yaynan (= Energy)"). Com "(Mianmar)" quando o nome já é de um
clube de outro país no banco ou nos pacotes: Ministry of Commerce (Mianmar) (há um no Camboja), Ministry of Transport
(Mianmar) ("Transport" é da Irlanda) e Royal FC (Mianmar) (Burkina Faso). O exército é "Tatmadaw" (a RSSSF: "Tatmadaw (=
Army)"; "Army" já é de Gana).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pela lista
de datas de fundação da RSSSF (rsssf/myanfound.html, de 12/10/2023: "2003 Shan United FC (Taunggyi) [founded as Kanbazwa
FC (Taunggyi)]"), pelas notas das páginas da RSSSF ("Okkthar United were renamed Hantharwady United"), pelos artigos dos
clubes na Wikipédia em inglês (data/coleta/mya-1/wikipedia/clubes/, consulta de 23/12/2026) e pelas tabelas casadas
pelos números (RSSSF x jogos x Wikipédia):
- troca de nome, o mesmo clube:
  - Shan United = Kanbawza (KBZ): fundado em 2003 como Kanbawza, em Yangon, e levado para Taunggyi na criação da MNL
    (2009), com o mesmo dono; renomeado em 2015. A RSSSF e a Wikipédia contam os 7 títulos juntos ("formerly known as
    Kanbawza"); a mudança de cidade foi do próprio clube, sem venda de vaga;
  - Yangon United = Air Bagan: o clube foi fundado em 18/07/2007 como Air Bagan (a empresa aérea do mesmo dono) e
    renomeado em 2009 (RSSSF myanfound; Wikipédia: "founded 2007 as Air Bagan, 2009 as Yangon United"); o Air Bagan jogou
    a Premier League de 2008/09;
  - Finance and Revenue = Ministry of Finance and Revenue = Customs ("Custom", "F&R"): a lista de campeões da RSSSF diz
    "[aka Customs]", e a tabela de 2003/04 chama de "Custom" o clube que os jogos chamam de "Finance & Revenue" (hoje
    Mountain Lion, pela RSSSF myanfound: "founded as Ministry of Finance and Revenue", 1924);
  - Ayeyawady United = Delta United ("Delta Utdta United" na tabela de 2010 da RSSSF, nome estropiado, como ela avisa);
  - Hantharwady United = Okkthar United ("Okkthar Utdthar United" em 2010; RSSSF 2012: "Okkthar United were renamed
    Hantharwady United");
  - Rakhine United = Rakhapura United (RSSSF 2013: "Rakhapura United were renamed Rakhine United");
  - Magwe = Magway (renomeado em 2012); Zwekapin United = Zwegabin United (grafia);
  - Chinland = GFA (Gospel for Asia): a RSSSF de 2018 diz "GFA remained at top level (under new name Chinland FC)" e a
    de 2022 e 2023 volta a dizer "GFA"; um artigo só na Wikipédia;
  - Sagaing United = Mahar United (RSSSF 2017: "Promoted: ... Sagaing United (as Mahar United)"; um artigo só);
  - Dagon Star United = Dagon (um artigo só na Wikipédia; "Dagon FC (Yangon)" de 2009 na RSSSF myanfound);
  - City Yangon = Horizon (RSSSF myanfound: "City Yangon FC [founded as Horizon FC (Yangon)]");
  - Yangon City Development Committee = YCDC = "Municipal" (2002/03 e 2003/04: a tabela tem "Municipal" e os jogos,
    "YCDC" e "Development Committee", sem repetir adversário) = "YC Development Committee";
  - Ministry of Communications, Posts and Telegraphs = "MAPT" (2004/05 e 2005/06; a RSSSF pergunta "Municipal?", mas o
    YCDC está na mesma tabela) = "Post(s) and Telegraph(s)" (2008/09) = "Ministry of Communications, Post and Telephone"
    (participantes de 2006/07);
  - Myanmar Railways = Ministry of Railways (1999/00) = Ministry of Rail Transportation (MRT) = Myanmar Railway;
  - Ruby Dragon = Padamya Naga ("Padamyar Nagar", o nome em birmanês; RSSSF: "Ruby Dragon are also known as Padamyar
    Nagar");
  - Ministry of Agriculture and Irrigation = Agriculture = "A&I" (RSSSF: "[Agriculture?]"; o nome por extenso de 1999/00
    e de 2008/09, "Agricultures Irrigation");
  - Ministry of Commerce = "Commerce and Trade" = "Trade" = "Commerce-A" = "Comn";
  - Ministry of Electric Power = "Electricity" = "Electric Power"; Ministry of Mines = "Mine" = "Mines Ministry";
  - Tatmadaw = Army = "Army (A)" (o "Army (B)" da 2ª divisão é o segundo time).
- clubes à parte:
  - Myawady (2009, Naypyidaw, do Ministério da Defesa) não é o Tatmadaw da Premier League nem o Mawyawadi (2012, Lashio,
    a MNL de 2012): nenhuma fonte liga os três, e as datas de fundação são diferentes. Myawady x Mawyawadi confirmado
    em 24/12/2026: os nomes em birmanês são outros (မြဝတီ x မောရဝတီ, nos artigos da Wikipédia), e a RSSSF myanfound
    lista os dois à parte ("2009 Myawady FC (Naypyitaw)", "2012 Mawyawadi FC (Lashio)"). Myawady x Tatmadaw: sem fonte;
    uma versão antiga do artigo da Wikipédia (até 25/08/2025, tirada por falta de fonte) dizia "They started as Ministry
    of Defence Football Club ... In 2009, the club had changed its name to Myawady F.C." (o Ministry of Defence é outro
    clube no pacote, não o Tatmadaw);
  - Banner: a RSSSF diz em 2006 "Banner were renamed or merged into MRT"; o Myanmar Railways (MRT) já estava na mesma
    tabela de 2005/06, então ficam dois clubes (a fusão não continua o Banner; sem fonte em 24/12/2026: só a nota da
    RSSSF de 2006/07);
  - Yarmanya United (fundado em 2024, no Yamanya Stadium de Mawlamyine) não é o Southern Myanmar (2009), que jogava no
    mesmo estádio: outro dono e outra fundação;
  - Royal FC (1999/00) e Royal Eleven (2007/08): nenhuma fonte liga os dois.
- o "Infantry" dos jogos de 2002/03 não está na tabela final (14 clubes, sem ele): os dois jogos dele ficam fora
  (fontes.FORA_DA_TABELA).

País: todos MYA.
```

## 8. O que não deu para coletar

- **Edições sem jogos:** 9 (1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2001/02, 2006/07, 2007/08).
- **Edições sem jogos** (9): 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2000/01, 2001/02, 2006/07, 2007/08.
- **Décadas com menos da metade dos gols com autor:** 2000s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- nenhuma

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/mya-1.md`):

- MYA1-001 (media) D autores (grafias) — 2013 a 2025/26: as caixas de jogo da Wikipédia escrevem o mesmo jogador de vários jeitos; a regra da coleta e a D-313 juntam as grafias no mesmo clube e temporada. Muda a soma: em 2023 o Bello juntado dá 13, o mesmo da "Golden Boot" da 
- MYA1-002 (baixa) D artilheiros — 2017; 2019; 2025/26: a "Golden Boot" da Wikipédia en e a lista de artilheiros do transfermarkt (torschuetzenliste MYA1, fonte que a coleta não usou) dão o mesmo: 2017 Keith Martu Nah (Ayeyawady) e Christopher Chizoba (Shan United), 15 (trans
- MYA1-003 (baixa) D autores (homônimos) — 2017; 2019; 2020; 2022: as caixas da Wikipédia escrevem "Nyi Nyi Aung(2)" / "Nyi Nyi Aung2" para separar dois jogadores de mesmo nome; o "(1)" de 2022 não tem par no mesmo jogo e pode ser o jogador sem número. Separar está certo, mas o "(2)" nã

## 10. Arquivos e comandos

Código em `coleta/mya-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga de Mianmar no ogol ("liga-myanmar"; o ogol junta a MNL numa competição só, |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga de Mianmar para data/coleta/mya-1/rsssf/: a lista de campeões (myanchamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/mya-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga de Mianmar pela lista da RSSSF (data/coleta/mya-1/rsssf/myanchamp.html, de |
| `clubes_mya.py` | Identidade dos clubes da liga de Mianmar: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `explicacoes.py` | Correções com prova e explicações da liga de Mianmar (mya-1), usadas pelo ler_rsssf.py, pelo fontes.py e pelo |
| `fontes.py` | Jogos e tabelas de cada fonte da liga de Mianmar, já com o nome de exibição dos clubes (clubes_mya.py). A temporada |
| `importar.py` | Monta o pacote do Campeonato Birmanês (mya-1) em data/coleta/mya-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga de Mianmar (data/coleta/mya-1/rsssf/, pasta tablesm/ da RSSSF; a temporada de cada |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/mya-1.md) a partir do pacote e de data/coleta/mya-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final, matriz de resultados e caixas de jogo dos artigos de temporada da MNL na Wikipédia em inglês |

- Fontes baixadas: `data/coleta/mya-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-mya-1/`.
- Pacote: `data/coleta/mya-1/pacote/`; relatório: `docs/coleta/mya-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/mya-1/baixar_ogol.py
python coleta/mya-1/baixar_rsssf.py
python coleta/mya-1/baixar_wikipedia.py
python coleta/mya-1/importar.py
python coleta/mya-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py mya-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

