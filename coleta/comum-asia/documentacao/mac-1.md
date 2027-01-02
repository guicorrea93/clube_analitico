# Campeonato Macaense (`mac-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/mac-1/pacote/`, do código `coleta/mac-1/` e do relatório `docs/coleta/mac-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 42, de 1984/85 a 2026; 15 sem jogos.
- **Jogos:** 1847 (1820 com placar); **gols:** 7958; **gols com autor:** 692 (9%); **cartões:** 0.
- **Clubes:** 44; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 42 edições; **tabelas publicadas guardadas para conferência:** 272 linhas.
- **No banco:** sim; **último commit do pacote:** 72ce36bd.
- **Observação da competição:** a 1ª divisão de Macau desde 1984/85, como a contagem de títulos da RSSSF (Campeonato da 1ª Divisão do Futebol; Liga de Elite desde 2017); de 1984/85 a 1998/99 só o campeão; 2020 não oficial (a Macau Cup, na covid-19); os campeões soltos de antes de 1984 não entram

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
As fases de cada edição da liga de Macau e o trecho da página da RSSSF de cada uma.

A página da RSSSF de cada ano traz todo o futebol de Macau: a 1ª divisão, a copa (Taça da Associação de Futebol de
Macau, antes "Cup", "Macao Cup", "'Bolinha'"), o Torneio de Abertura, a 2ª, a 3ª e a 4ª divisão, o futsal e os juniores.
A liga é lida só no trecho de cada fase: do título "ini" até o título "fim" (regex no começo da linha, sem contar as
linhas com "|"); "n" é a ocorrência do "ini" na página (2 quando o título aparece antes no índice do começo da página,
de 2010 em diante).

Tipos de fase:
- "liga": pontos corridos; a tabela final é a última do trecho;
- "acumulada": a fase final em dois grupos (o "Championship Playoff" e o "Relegation Playoff" de 5 clubes cada, em
  turno e returno), com os pontos e os números da fase regular levados (a tabela da RSSSF de cada grupo soma as duas
  fases: 17 jogos = 9 + 8). Só em 2024 e 2025.

Edições com a página da RSSSF (de 1999/00 em diante; de 1984/85 a 1998/99 não há página e a edição só tem o campeão):
- tabela única: 1999/00 a 2023 e 2026 (2000/01 sem os grupos A e B do começo, que a própria RSSSF dá como "apparently
  concerning some cup competition?");
- fase regular e fase final em dois grupos, com os pontos levados: 2024 e 2025.
```

**Edições:** 42. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1984/85 a 2026, os 41 títulos da lista de campeões da RSSSF, `macaochamp.html`, "Number of Titles (41; since 1984/85)", mais 2020, não oficial). Decisões do Guilherme: os 9 campeões soltos de antes de 1984 ficam fora; 2020 (a "Macau Cup - 1a Divisão", em turno único, na covid-19) entra como edição não oficial (`oficial` = "não"), com o Benfica de Macau em 1º e os 45 jogos, sem contar como título; as temporadas de ano único levam esse ano (2005, 2006, 2007, 2009 ... 2019; a lista escreve "2004/05" ... "2018/19"), e ficam com dois anos só 1984/85 a 2003/04 e 2007/08; 1993/94 com o Negro Rubro campeão (a Wikipédia em português dá o Lam Pak). Vice: o 2º da classificação (2003/04: a Wikipédia em português). Títulos: Lam Pak 8, Benfica de Macau 6, Monte Carlo 5, Must IPO 5, Hap Kuan 4, Ka I 3, Wa Seng 2, Artilheiros 2, Polícia de Segurança Pública 2, Sporting de Macau 1, Leng Ngan 1, Negro Rubro 1, Shao Jiang 1.

**Fontes:** RSSSF (`data/coleta/mac-1/rsssf/`, pasta `tablesm/`, de Hans Schöggl: uma página por ano, de 1999/00 em diante, com a liga e o resto do futebol de Macau; a liga é lida só no trecho dela, `coleta/mac-1/edicoes.py`; autores dos gols em 2007/08, 2009 e parte de 2005 e 2011); ogol (competição "liga-de-elite-macau", id 940, jogos de 2007/08 em diante; `data/coleta/mac-1/ogol/` e `data/cache/ogol-mac-1/`); Wikipédia em inglês (o artigo "Liga de Elite", com a lista de campeões; as temporadas de 2009 a 2022 e de 2024, com a tabela, a matriz de resultados em 2009 a 2011, 2019 a 2022 e 2024 e as caixas de jogo em 2014, 2015, 2016 e 2018, com os autores de 2014; os artigos dos clubes) e em português (a lista de campeões com o vice), em `data/coleta/mac-1/wikipedia/`.

**Clubes:** 44, todos de Macau (país MAC, novo no banco). Nome sem o patrocinador; "de Macau" nos nomes portugueses que já existem no banco (Benfica de Macau, Sporting de Macau, FC Porto de Macau). Identidade pela regra D-29 a, pelas notas da RSSSF, pela lista de campeões e pelos artigos dos clubes (motivos no `coleta/mac-1/clubes_mac.py`): Must IPO = Chao Pak Kei; Ka I = Windsor Arch Ka I = Tak Chun Ka I; Serviços de Alfândega = Polícia Marítima e Fiscal; Artilheiros = Pau Peng; Polícia de Segurança Pública = Polícia; as seleções de base de Macau (sub-18 em 2006, sub-19 em 2007, sub-21 em 2007/08, sub-23 de 2009 a 2011) e o MFA Development (2012 a 2019) num clube só, o MFA Development.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2007, o Keong Sai excluído; 2010, 2013 e 2025); os resultados só com o vencedor ou o empate ("bt", "lt", "drw"; de 2001/02 a 2003/04 e os três de 2006 com "[*16] w/o goals", que quer dizer "sem os gols", não W.O.) ficam sem placar, com resultado_especial vit_m, vit_v ou emp (código comum de 02/01/2027), e a tabela os conta sem os gols; o jogo com só o intervalo ("[Dec 2,3]", "[Feb 15-18]") fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228); o dia com "?" ("[Feb 8?]") fica, com "data incerta (a página: 08/02?)" (D-246); o jogo sem a data exata ("[Dec]", "[dates?]") fica sem data, com o texto na observação; o jogo completado depois do minuto em que parou (2014 e 2023) fica com a data do início e "suspenso em ... e completado em ..." (D-259); a 9ª rodada de 2018 com as datas das caixas de jogo da Wikipédia (a RSSSF erra o mês). Correções com prova em `coleta/mac-1/explicacoes.py`. As grafias do mesmo autor no mesmo clube e temporada (acento, maiúscula, letra dobrada, variante da romanização) ficam juntas (`explicacoes.NOME_JOGADOR`). Classificação: a tabela final da RSSSF; em 2024 e 2025, o grupo do título e depois o do rebaixamento; 2003/04 só com o campeão e o vice; os rebaixados de 2002/03 sem posição; o rebaixado no campo que ficou pela desistência ou exclusão de outro fica com a marca e a nota (D-319: 2007/08, 2013, 2017, 2024); o salvo pela ampliação fica sem (2005 Kuan Tai); os pontos do Sporting em 2024 pela tabela da federação (12). 3 pontos por vitória. Artilheiro: só com duas fontes que se conferem (D-75: a página da RSSSF e a Wikipédia en, 2001/02 e 2021).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 22.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2006.
- **Edições sem tabela para conferir** (19): 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99, 1999/00, 2001/02, 2002/03, 2003/04.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 6 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 1 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 9 | 470 | 70% | 0% | 97% | 0% | 0% | 0% | 17% | 0.0 |
| 2010s | 10 | 837 | 100% | 0% | 100% | 0% | 0% | 0% | 11% | 0.0 |
| 2020s | 7 | 539 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1984/85 a 1998/99:  clubes
- 1999/00: 7 clubes
- 2000/01 a 2005: 8 clubes
- 2006 a 2007: 10 clubes
- 2007/08 a 2009: 8 clubes
- 2010 a 2013: 10 clubes
- 2014: 9 clubes
- 2015 a 2021: 10 clubes
- 2022 a 2023: 9 clubes
- 2024 a 2026: 10 clubes

**Pontos por vitória:**

- 1984/85 a 1998/99: 
- 1999/00 a 2026: 3

**Nome oficial:**

- 1984/85 a 2016: Campeonato da 1ª Divisão do Futebol <ano>
- 2017 a 2019: Liga de Elite <ano>
- 2020: Macau Cup - 1ª Divisão <ano>
- 2021 a 2026: Liga de Elite <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1984/85 a 1998/99: só o campeão (a RSSSF não tem a página do ano)
- 1999/00: pontos corridos, 7 clubes, turno e returno (só 1 jogo conhecido)
- 2000/01: pontos corridos, 8 clubes, turno e returno
- 2001/02: pontos corridos, 8 clubes, turno e returno (só 34 jogos conhecidos)
- 2002/03: pontos corridos, 8 clubes, turno e returno (só 13 jogos conhecidos)
- 2003/04: pontos corridos, 8 clubes, turno e returno (só 21 jogos conhecidos)
- 2005: pontos corridos, 8 clubes, turno e returno
- 2006 a 2007: pontos corridos, 10 clubes, turno e returno
- 2007/08 a 2009: pontos corridos, 8 clubes, turno e returno
- 2010: pontos corridos, 10 clubes, turno único
- 2011 a 2013: pontos corridos, 10 clubes, turno e returno
- 2014: pontos corridos, 9 clubes, turno e returno
- 2015 a 2019: pontos corridos, 10 clubes, turno e returno
- 2020: pontos corridos, 10 clubes, turno único
- 2021: pontos corridos, 10 clubes, turno e returno
- 2022 a 2023: pontos corridos, 9 clubes, turno e returno
- 2024 a 2025: fase regular em turno único (10 clubes) e fase final em dois grupos de 5 (o do título e o do rebaixamento), em turno e returno, com os pontos e os números da fase regular
- 2026: pontos corridos, 10 clubes, turno e returno

**Fases e grupos de cada edição com mais de uma fase:**

- 2024: Fase regular (liga); Fase final (grupos, 2 grupos)
- 2025: Fase regular (liga); Fase final (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 42 edições

**Observações das edições:**

- 1993/94: a Wikipédia em português dá o Lam Pak como campeão de 1993/94 ("1994 Lam Pak"); a RSSSF e a Wikipédia em inglês dão o Negro Rubro, e o Lam Pak fica com 8 títulos na contagem da RSSSF (a do artigo do clube, 9, conta o de 1994): fica o Negro Rubro (decisão do Guilherme de 23/12/2026)
- 1999/00: dados incompletos: a RSSSF só tem a tabela final (com as vitórias, os empates e as derrotas só do campeão) e o último jogo conhecido ("Known (last) result"); a primeira página da RSSSF depois dos campeões soltos
- 2000/01: os grupos A e B do começo da página da RSSSF, de setembro de 2000, são de uma copa ("apparently concerning some cup competition?") e ficam de fora; dois jogos não foram jogados ou não têm o resultado (Heng Tai x Autoridade Monetária e Heng Tai x Tim Iec, "-"): o Heng Tai fica com 12 jogos e o Autoridade Monetária e o Tim Iec com 13 na tabela; a RSSSF diz que os saldos dados são outros ("actual goal differences given: PMF 25-9, PSP 32-22 (cause confusion not clear)"); quatro jogos das rodadas 8 e 9 são "[inferred]" (tirados da tabela); a RSSSF dá o mesmo mandante nos dois jogos do par (Heng Tai x Polícia de Segurança Pública; Monte Carlo x Leng Ngan; Autoridade Monetária x Serviços de Alfândega); o mandante fica o da lista (sem outra fonte para o mando); Polícia de Segurança Pública: -3 ponto(s) na tabela da RSSSF (a RSSSF dá 20 pontos para 6-5-3 (23), sem nota; a mesma página diz que os saldos dados da Polícia são outros ("actual goal differences given: PSP 32-22 (cause confusion not clear)"); fica o número da RSSSF (a ordem não muda)); 22 jogo(s) com só o intervalo de datas na RSSSF ("[Dec 2,3]"): sem data, com a nota "data entre ..." (D-228)
- 2001/02: dados incompletos: a RSSSF tem a tabela final e 34 dos 56 jogos, 16 deles só com o vencedor ou o empate ("bt", "lt", "drw"; quase todos "[inferred]", tirados da tabela), sem o placar; a tabela dá saldo +8 no total ("possible Heng Tai have 16-38"); a RSSSF dá o mesmo mandante nos dois jogos do par (Heng Tai x Ip U); o mandante fica o da lista (sem outra fonte para o mando); 4 jogo(s) com só o intervalo de datas na RSSSF ("[Dec 2,3]"): sem data, com a nota "data entre ..." (D-228)
- 2002/03: dados incompletos: a RSSSF tem a tabela depois da 11ª rodada (só os pontos, e os números do 2º e do 3º), o topo da tabela final (os 2 primeiros) e 13 jogos; os rebaixados: Hoi Fan e Kuan Tai; 4 jogo(s) com só o intervalo de datas na RSSSF ("[Dec 2,3]"): sem data, com a nota "data entre ..." (D-228); 1 jogo(s) com o dia marcado como incerto na RSSSF ("[Apr 20?]"): fica o dia, com a nota (D-246)
- 2003/04: dados incompletos: a RSSSF tem a tabela de 14/03/2004 (depois da 10ª de 14 rodadas, sem os gols) e 21 jogos; "Monte Carlo won championship"; a liga parou quase todo o mês de janeiro; sem a tabela final, a classificação fica só com o campeão e o vice; a RSSSF dá o mesmo mandante nos dois jogos do par (Heng Tai x Lam Pak; Heng Tai x Vá Luen); o mandante fica o da lista (sem outra fonte para o mando); 12 jogo(s) com só o intervalo de datas na RSSSF ("[Dec 2,3]"): sem data, com a nota "data entre ..." (D-228); vice: a Wikipédia em português ("2004 Monte Carlo || Polícia"); a RSSSF só tem a tabela de 14/03/2004, com a Polícia em 2º, 7 pontos atrás do Monte Carlo, a 4 rodadas do fim (a confirmar)
- 2005: o Kuan Tai, 7º, escapou da queda com o aumento da 1ª divisão para 10 clubes (com a seleção sub-18 de Macau); sem artilheiro (não há duas fontes que se conferem, D-75): a RSSSF (macao05) dá o Ka Li Man (Polícia) com 20 e a Wikipédia en (Liga de Elite, "Top Goalscorers") o Cheang Chon Man (Polícia) com 20; nada prova que sejam a mesma pessoa; a RSSSF dá o mesmo mandante nos dois jogos do par (Vá Luen x Kei Lun; Kuan Tai x Heng Tai); o mandante fica o da lista (sem outra fonte para o mando)
- 2006: a seleção sub-18 de Macau (MFA Development) entrou na 1ª divisão, sem poder cair, até os Jogos da Ásia Oriental de 2009; a tabela da RSSSF dá à Polícia de Segurança Pública 37 gols contra e à seleção sub-18 (MFA Development) 23 gols pró, um a mais que os jogos dela (os dois jogos do par: Polícia 2-0 sub-18 na 2ª rodada e sub-18 2-4 Polícia na 11ª): um dos dois placares tem um gol a menos na lista, sem como saber qual (não há outra fonte de 2006: o ogol começa em 2007/08 e a Wikipédia em 2009); ficam os jogos da RSSSF, e a tabela dela fica em tabelas_publicadas; 9 jogo(s) com só o intervalo de datas na RSSSF ("[Dec 2,3]"): sem data, com a nota "data entre ..." (D-228); 4 jogo(s) com o dia marcado como incerto na RSSSF ("[Apr 20?]"): fica o dia, com a nota (D-246)
- 2007: o Keong Sai foi excluído depois de 8 jogos (2 deles sem jogadores suficientes) e os jogos que faltavam foram dados 0-3 contra ele ("remaining matches awarded 0-3 against them"); a RSSSF dá o mesmo mandante nos dois jogos do par (MFA Development x Vá Luen); o mandante fica o da lista (sem outra fonte para o mando)
- 2007/08: a seleção sub-21 de Macau (MFA Development) não caiu: o Monte Carlo e o Vá Luen foram excluídos da liga de 2009; correção na página da RSSSF: o fim da linha dos autores do Heng Tai 0-4 Vong Chiu (11ª rodada, 05/04/2008) foi parar na linha do jogo ("Heng Tai 0-4 Vong Chiu 42, Cheang Kin Man 77]" e, embaixo, "[Iu Hok Man 20, 39, Sin Ka Iu"): juntos, são os 4 gols do Vong Chiu; grafias do mesmo autor juntadas (mesmo clube e temporada): Allison Brito = Alison Brito (Monte Carlo); Iou Hok Man = Iu Hok Man (Vong Chiu); Kong Cheng Ho = Kong Ching Ho (Monte Carlo)
- 2009: o Monte Carlo (campeão de 2007/08) e o Vá Luen ficaram fora: excluídos pela federação por recusarem o campeonato de futebol de 7 (voltaram em 2010); a matriz de resultados da Wikipédia dá Hong Lok 3-4 Hoi Fan (a RSSSF e o ogol, 1-3 em 11/01) e Ka I 4-3 Vong Chiu (a RSSSF e o ogol, 2-1 em 28/02); a tabela da Wikipédia é igual à da RSSSF, que fecha com os jogos dela: erros da matriz; grafias do mesmo autor juntadas (mesmo clube e temporada): Iun Chong Fai = Iun Cheong Fai (Lam Pak)
- 2010: em turno único (10 clubes); o Ka I 3-0 Kuan Tai da 1ª rodada foi dado ("awarded 3-0, originally 1-1"); a matriz e a tabela da Wikipédia contam o 1-1 de campo (o Ka I com 7-2-0 e o Kuan Tai com 0-5-4); fica o placar dado, que fecha a tabela da RSSSF; o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF
- 2011: o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF
- 2014: o Lam Pak, o Lam Ieng e o Kuan Tai saíram antes da temporada ("withdrew for financial reasons"): 9 clubes; autores dos gols de 65 jogo(s) pelas caixas de jogo da Wikipédia (277 gols); grafias do mesmo autor juntadas (mesmo clube e temporada): Adilson Sousa da Silva = Adilson Sousa Da Silva (Ka I); Cheong Kin Cheong = Cheong Kin Chong (Must IPO); Francisco Falcao de Marins = Francisco Falcão de Marins (Monte Carlo); Gustavo Roberto Xavier de Oliveira = Gustavo Roberto Xavier De Oliveira (Ka I); Julio Cesár Tavares de Souza = Júlio César Tavares de Souza (Monte Carlo); Kim Young-Bin = Kim Young-bin (Ka I); Luis Carlos Pereira Ferreira = Luís Carlos Pereira Ferreira (Sporting de Macau); Mayckol Savinio = Mayckol Savino (Must IPO)
- 2015: o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF; autores dos gols de 6 jogo(s) pelas caixas de jogo da Wikipédia (27 gols)
- 2016: o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF; rodada 10: a data das caixas de jogo da Wikipédia (a RSSSF dá "[Mar 20]" aos 5 jogos da 10ª rodada, o mesmo dia da 9ª; o ogol e as caixas de jogo da Wikipédia dão de 25 a 27/03/2016); autores dos gols de 11 jogo(s) pelas caixas de jogo da Wikipédia (50 gols)
- 2017: a tabela da Wikipédia dá ao Benfica de Macau 6 gols contra (7 na RSSSF) e à Polícia de Segurança Pública 16-49 (11-42 na RSSSF); a tabela da RSSSF fecha com os jogos dela, e o ogol dá os mesmos placares em 89 de 90 jogos: erros da Wikipédia
- 2018: a caixa de jogo da Wikipédia de 05/05 dá Chao Pak Kei (Must IPO) 2-2 Hang Sai; a RSSSF e o ogol dão 10-0, que fecha a tabela da RSSSF e a da Wikipédia: erro da caixa; rodada 9: a data das caixas de jogo da Wikipédia (a RSSSF dá "[May 13]", "[May 14]" e "[Mar 15]" à 9ª rodada, entre a 8ª (6 a 8/04) e a 10ª (27 a 29/04): o mês está errado; as caixas de jogo da Wikipédia, com o relatório da federação (macaufa.com/pdf/2018/Match_info/League/result/First/<n>.pdf), dão 13, 14 e 15/04/2018, com os mesmos placares (o ogol põe a rodada em 14/04))
- 2019: o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF; a RSSSF dá o mesmo mandante nos dois jogos do par (Tim Iec x Ching Fung); o mandante fica o da lista, e a matriz da Wikipédia dá o mesmo
- 2020: edição não oficial: a "Macau Cup - 1a Divisão" (de 18/09 a 11/12/2020), em turno único, sem acesso nem queda, por causa da covid-19; a RSSSF diz que ela "apparently does not count as an official league championship and entry was not obligatory" e a lista de campeões dá "2019/20 not held"; a Wikipédia em inglês dá o Benfica de Macau como "(Unofficial)"; o Benfica ficou em 1º, empatado em pontos com o Chao Pak Kei (Must IPO) e à frente no saldo de gols; não conta como título (decisão do Guilherme de 23/12/2026); edição não oficial (a "Macau Cup - 1a Divisão", em turno único, de setembro a dezembro de 2020, por causa da covid-19), sem acesso nem queda; não conta como título; a matriz de resultados da Wikipédia dá Hang Sai 3-1 Sporting de Macau, e a tabela dela segue a matriz (Sporting 4-1-4, Hang Sai 4-0-5); a RSSSF e o ogol dão 1-3 (21/11/2020), que fecha a tabela da RSSSF: fica a RSSSF
- 2022: a Polícia de Segurança Pública desistiu sem jogar (os 3 primeiros jogos adiados; "withdrew or excluded"): 9 clubes; ogol: o ogol de 2022 troca o Benfica de Macau e o CFB Macau em todos os jogos (o "CFB Macau 6-0 Casa de Portugal" de 15/01 é o "Benfica 6-0 Casa de Portugal" da RSSSF); a RSSSF e a matriz de resultados da Wikipédia (72 de 72 casas iguais) dão os jogos com os clubes no lugar
- 2023: o CFB Macau desistiu ou foi excluído antes de jogar ("withdrew or excluded"): 9 clubes
- 2024: a fase regular em turno único (10 clubes) e a fase final em dois grupos de 5 (o do título e o do rebaixamento), em turno e returno, com os pontos e os números da fase regular; o Monte Carlo desistiu da temporada de 2025 e o Sporting de Macau ficou na 1ª divisão; o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF; jogo corrigido: o mando dos dois jogos do Benfica de Macau com o Must IPO (Chao Pak Kei) no grupo do título está trocado na RSSSF ("Chao Pak Kei 3-4 Benfica" em 16/06 e "Benfica 0-0 Chao Pak Kei" em 27/07): o ogol ("Benfica de Macau 4-3 Must IPO" em 16/06 e "Must IPO 0-0 Benfica de Macau" em 27/07) e a matriz do grupo do título na Wikipédia (Benfica 4-3 na linha do Benfica; 0-0 na do Must IPO, fonte Soccerway) dão o Benfica como mandante em 16/06; o placar de cada data é o mesmo nas três fontes, e a tabela não muda; Sporting de Macau: 12 pontos (3-3-11) pela tabela do grupo do rebaixamento da Wikipédia zh ("2024年澳門甲組足球聯賽", fonte: o PDF da federação, macaufa.com/uploads/ueditor/file/20240805/1722841139483099.pdf: 3-3-11, 23-54, sem ajuste) e pela Wikipédia en; os jogos dão 12; a RSSSF dá 9 pontos, sem nota (a ordem não muda)
- 2025: a fase regular em turno único (10 clubes) e a fase final em dois grupos de 5 (o do título e o do rebaixamento), em turno e returno, com os pontos e os números da fase regular; o Chao Pak Kei passou a se chamar Must IPO
- 2026: o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Lam Pak: 8
- Benfica de Macau: 7
- Monte Carlo: 5
- Must IPO: 5
- Hap Kuan: 4
- Ka I: 3
- Wa Seng: 2
- Artilheiros: 2
- Polícia de Segurança Pública: 2
- Sporting de Macau: 1
- Leng Ngan: 1
- Negro Rubro: 1
- Shao Jiang: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1984/85 | Wa Seng | — |
| 1985/86 | Hap Kuan | — |
| 1986/87 | Hap Kuan | — |
| 1987/88 | Wa Seng | — |
| 1988/89 | Hap Kuan | — |
| 1989/90 | Hap Kuan | — |
| 1990/91 | Sporting de Macau | — |
| 1991/92 | Lam Pak | — |
| 1992/93 | Leng Ngan | — |
| 1993/94 | Negro Rubro | — |
| 1994/95 | Artilheiros | — |
| 1995/96 | Artilheiros | — |
| 1996/97 | Lam Pak | — |
| 1997/98 | Lam Pak | — |
| 1998/99 | Lam Pak | — |
| 1999/00 | Polícia de Segurança Pública | Lam Pak |
| 2000/01 | Lam Pak | Autoridade Monetária |
| 2001/02 | Monte Carlo | Polícia de Segurança Pública |
| 2002/03 | Monte Carlo | Polícia de Segurança Pública |
| 2003/04 | Monte Carlo | Polícia de Segurança Pública |
| 2005 | Polícia de Segurança Pública | Lam Pak |
| 2006 | Lam Pak | Monte Carlo |
| 2007 | Lam Pak | Vong Chiu |
| 2007/08 | Monte Carlo | Lam Pak |
| 2009 | Lam Pak | Ka I |
| 2010 | Ka I | FC Porto de Macau |
| 2011 | Ka I | Monte Carlo |
| 2012 | Ka I | Monte Carlo |
| 2013 | Monte Carlo | Benfica de Macau |
| 2014 | Benfica de Macau | Sporting de Macau |
| 2015 | Benfica de Macau | Ka I |
| 2016 | Benfica de Macau | Ka I |
| 2017 | Benfica de Macau | Monte Carlo |
| 2018 | Benfica de Macau | Must IPO |
| 2019 | Must IPO | Ching Fung |
| 2020 | Benfica de Macau | Must IPO |
| 2021 | Must IPO | Benfica de Macau |
| 2022 | Must IPO | Monte Carlo |
| 2023 | Must IPO | Benfica de Macau |
| 2024 | Benfica de Macau | Must IPO |
| 2025 | Must IPO | Shao Jiang |
| 2026 | Shao Jiang | Must IPO |

**Rebaixados marcados na classificação:** 44 em 25 edições (só onde a tabela publicada marca a queda); quem mais caiu: MFA Development (5), Hoi Fan (3), Kuan Tai (3), Kei Lun (3), Ip U (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2000/01: Polícia de Segurança Pública -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mac-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **2007/08 · 1:** «Heng Tai      0-4 Vong Chiu 42, Cheang Kin Man 77]
  [Iu Hok Man 20, 39, Sin Ka Iu» → «Heng Tai      0-4 Vong Chiu
  [Iu Hok Man 20, 39, Sin Ka Iu 42, Cheang Kin Man 77]»: o fim da linha dos autores do Heng Tai 0-4 Vong Chiu (11ª rodada, 05/04/2008) foi parar na linha do jogo ("Heng Tai 0-4 Vong Chiu 42, Cheang Kin Man 77]" e, embaixo, "[Iu Hok Man 20, 39, Sin Ka Iu"): juntos, são os 4 gols do Vong Chiu

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 7)

- **2006:** a tabela da RSSSF dá à Polícia de Segurança Pública 37 gols contra e à seleção sub-18 (MFA Development) 23 gols pró, um a mais que os jogos dela (os dois jogos do par: Polícia 2-0 sub-18 na 2ª rodada e sub-18 2-4 Polícia na 11ª): um dos dois placares tem um gol a menos na lista, sem como saber qual (não há outra fonte de 2006: o ogol começa em 2007/08 e a Wikipédia em 2009); ficam os jogos da RSSSF, e a tabela dela fica em tabelas_publicadas
- **2009:** a matriz de resultados da Wikipédia dá Hong Lok 3-4 Hoi Fan (a RSSSF e o ogol, 1-3 em 11/01) e Ka I 4-3 Vong Chiu (a RSSSF e o ogol, 2-1 em 28/02); a tabela da Wikipédia é igual à da RSSSF, que fecha com os jogos dela: erros da matriz
- **2010:** o Ka I 3-0 Kuan Tai da 1ª rodada foi dado ("awarded 3-0, originally 1-1"); a matriz e a tabela da Wikipédia contam o 1-1 de campo (o Ka I com 7-2-0 e o Kuan Tai com 0-5-4); fica o placar dado, que fecha a tabela da RSSSF
- **2017:** a tabela da Wikipédia dá ao Benfica de Macau 6 gols contra (7 na RSSSF) e à Polícia de Segurança Pública 16-49 (11-42 na RSSSF); a tabela da RSSSF fecha com os jogos dela, e o ogol dá os mesmos placares em 89 de 90 jogos: erros da Wikipédia
- **2018:** a caixa de jogo da Wikipédia de 05/05 dá Chao Pak Kei (Must IPO) 2-2 Hang Sai; a RSSSF e o ogol dão 10-0, que fecha a tabela da RSSSF e a da Wikipédia: erro da caixa
- **2020:** a matriz de resultados da Wikipédia dá Hang Sai 3-1 Sporting de Macau, e a tabela dela segue a matriz (Sporting 4-1-4, Hang Sai 4-0-5); a RSSSF e o ogol dão 1-3 (21/11/2020), que fecha a tabela da RSSSF: fica a RSSSF
- **ogol:** o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 2)

- **2024 · 2024-06-16 · Must IPO · Benfica de Macau:** [mandante = Benfica de Macau, visitante = Must IPO, gm = 4, gv = 3] o mando dos dois jogos do Benfica de Macau com o Must IPO (Chao Pak Kei) no grupo do título está trocado na RSSSF ("Chao Pak Kei 3-4 Benfica" em 16/06 e "Benfica 0-0 Chao Pak Kei" em 27/07): o ogol ("Benfica de Macau 4-3 Must IPO" em 16/06 e "Must IPO 0-0 Benfica de Macau" em 27/07) e a matriz do grupo do título na Wikipédia (Benfica 4-3 na linha do Benfica; 0-0 na do Must IPO, fonte Soccerway) dão o Benfica como mandante em 16/06; o placar de cada data é o mesmo nas três fontes, e a tabela não muda
- **2024 · 2024-07-27 · Benfica de Macau · Must IPO:** [mandante = Must IPO, visitante = Benfica de Macau, gm = 0, gv = 0] o mando dos dois jogos do Benfica de Macau com o Must IPO (Chao Pak Kei) no grupo do título está trocado na RSSSF ("Chao Pak Kei 3-4 Benfica" em 16/06 e "Benfica 0-0 Chao Pak Kei" em 27/07): o ogol ("Benfica de Macau 4-3 Must IPO" em 16/06 e "Must IPO 0-0 Benfica de Macau" em 27/07) e a matriz do grupo do título na Wikipédia (Benfica 4-3 na linha do Benfica; 0-0 na do Must IPO, fonte Soccerway) dão o Benfica como mandante em 16/06; o placar de cada data é o mesmo nas três fontes, e a tabela não muda

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 2)

- **2022 · CFB Macau:** [clube = Benfica de Macau] o ogol de 2022 troca o Benfica de Macau e o CFB Macau em todos os jogos (o "CFB Macau 6-0 Casa de Portugal" de 15/01 é o "Benfica 6-0 Casa de Portugal" da RSSSF); a RSSSF e a matriz de resultados da Wikipédia (72 de 72 casas iguais) dão os jogos com os clubes no lugar
- **2022 · Benfica de Macau:** [clube = CFB Macau] o ogol de 2022 troca o Benfica de Macau e o CFB Macau em todos os jogos (o "CFB Macau 6-0 Casa de Portugal" de 15/01 é o "Benfica 6-0 Casa de Portugal" da RSSSF); a RSSSF e a matriz de resultados da Wikipédia (72 de 72 casas iguais) dão os jogos com os clubes no lugar

### Identidade dos clubes

Regras em `coleta/mac-1/clubes_mac.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga de Macau: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta
para um clube.

Nome de exibição: o nome do clube sem o patrocinador, o último que ele usou na 1ª divisão, curto como a RSSSF e o ogol
dão. Os nomes portugueses que já existem no banco levam "de Macau": Benfica de Macau (a "Casa do Sport Lisboa e
Benfica", o Benfica é de Portugal), Sporting de Macau (o "Sporting Clube de Macau", o Sporting é de Portugal) e FC Porto
de Macau (a "Casa do Futebol Clube do Porto"). Os outros nomes não existem no banco nem nos pacotes das outras ligas
(conferido em 23/12/2026).

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelas
notas das páginas da RSSSF, pela lista de campeões da RSSSF ("Number of Titles"), pelos artigos dos clubes na Wikipédia
em inglês (data/coleta/mac-1/wikipedia/clubes/, consulta de 23/12/2026) e pelos números das tabelas (RSSSF x jogos x
Wikipédia):
- troca de nome, o mesmo clube:
  - Must IPO = Chao Pak Kei (2013 a 2024; "CPK", "MUST CPK"): a RSSSF de 2025 ("(Must) Chao Pak Kei changed name to Must
    IPO") e a lista de campeões ("Must IPO [includes Chao Pak Kei]", 5 títulos); o artigo ("established as Chao Pak Kei
    FC ... in 2008"); o nome de exibição é o atual;
  - Ka I = Windsor Arch Ka I (2009 a 2015; "W.A. Ka I") = Tak Chun Ka I (2016 a 2018): a RSSSF ("promoted club Ka I were
    renamed Windsor Arch Ka I", 2009; "Windsor Arch Ka I were renamed Tak Chun Ka I", 2016), a lista de campeões ("Ka I
    (temporarily called Windsor Arch Ka I and Tak Chun Ka I)") e o artigo ("As of 2018 season the club became known again
    as Ka I");
  - Serviços de Alfândega = Polícia Marítima e Fiscal (1999/00 e 2000/01; "P.M. Fiscal", "Polícia MF"): a RSSSF de
    2001/02 ("Polícia Marítima e Fiscal changed name to CD dos Serviços de Alfândega"; a polícia marítima virou os
    Serviços de Alfândega em 2001); "Serviços" e "Alfândega" nas rodadas;
  - Artilheiros = Pau Peng (a RSSSF: "club also known as Pau Peng", 2009 a 2011) = Grupo Desportivo Artilheiros (2026):
    o artigo ("formed in 1982 in the Taipa area ... two first division titles ... 1994/95 and 1995/96"), o mesmo nome e
    a mesma cidade;
  - Polícia de Segurança Pública = Polícia (1999/00, 2005) = Polícia SP = GD da Polícia de Segurança Pública = PSP Macau
    (ogol): a RSSSF ("full name: Polícia de Segurança Pública (their first title since 1973)", 1999/00) e o artigo
    ("Macau Championship: 4 ... 1949, 1973, 2000, 2005");
  - Benfica de Macau = Casa do Sport Lisboa e Benfica (em Macau) = Benfica (2012 em diante): o artigo ("founded on 17
    October 1951, as the House No. 232 of S.L. Benfica"); o "Sport Macau e Benfica" dos anos 1950 fica fora do escopo;
  - FC Porto de Macau = FC Porto (2010) = Casa do Futebol Clube do Porto (2011, 2012) = Casa do FC Porto (ogol): o artigo
    (fundado em 2006, "Casa do Futebol Clube do Porto de Macao");
  - Monte Carlo = M Carlo = (Clube) Grupo Desportivo Monte Carlo (fundado em 1984, o artigo);
  - Autoridade Monetária = Autoridade Monetária e Cambial = Autoridade (M) (o clube da AMCM, o banco central de Macau);
  - Vong Chiu = Dynasty/Vong Chiu (o ogol, 2007/08 e 2009);
  - Ching Fung = Cheng Fung (Fong) FC (a Wikipédia); Chiba = Macau Chiba (o ogol e o artigo: "previously also been
    named Chiba Sport and Ivo Chiba"); G. Universe = Gorilla of the Universe (o ogol e o artigo); Universidade de Macau
    = University of Macau; Gala = Gala FC; Lai Chi = Lai Chi (football); Hoi Fan = Clube de Natação Hoi Fan; CFB Macau =
    C.F.B. Macau; Toi Seng = Toi San (o ogol de 2023, os mesmos jogos); Vá Luen = Va Luen.
- seleções de base, um clube só (MFA Development): Macao U-18 (2006), Macao U-19 (2007), Macao U-21 (2007/08), Macao
  U-23 (2009 a 2011) e MFA Development (Team) (2012 a 2019; "Macau S23" no ogol de 2019). Do agente: é o time da
  federação (Macau Football Association Development, o artigo: "run by the Macau Football Association and only fields
  under-23 players", criado em 2005), na mesma vaga da 1ª divisão desde 2006 ("Macao U-18 team to enter first division up
  to 2009 when the team is to take part in the 5th East Asian Games", a RSSSF de 2006; "Macao U-23 [*1] aka MFA
  Development Team", a de 2011); a geração subiu de categoria a cada ano (sub-18, sub-19, sub-21, sub-23), e o ogol dá um
  time só ("MFA Development", de 2007/08 a 2017). Confirmado em 24/12/2026 pela Wikipédia em chinês (澳門發展隊, "由澳門足球
  總會建立", criado pela federação): a tabela de temporadas do clube começa em 2008 com os números do Macao U-21 da RSSSF
  de 2007/08 (7º, 14 jogos, 4-1-9, 20-35, 13 pontos) e segue com o Macao U-23 de 2009 (3º, 24 pontos) e de 2010 e 2011;
  2006 e 2007 ficam pela nota da RSSSF de 2006 (o mesmo time até os Jogos da Ásia Oriental de 2009).
- os campeões de 1984/85 a 1998/99 que não jogam de 1999/00 em diante (Wa Seng, Hap Kuan, Negro Rubro) entram só com o
  nome da lista; o Leng Ngan, campeão de 1992/93, é o mesmo Leng Ngan da 1ª divisão de 2000/01 (o mesmo nome; a RSSSF
  de 1999/00 o dá promovido da 2ª divisão). Confirmado em 24/12/2026 pela Wikipédia em chinês (凌雁足球會): o clube de
  Macau que existe hoje (na liga de reservas de 2023) é o que "曾在1993年奪得甲組聯賽的冠軍頭銜" (foi campeão em 1993).

País: todos MAC (o código da FIFA).
```

## 8. O que não deu para coletar

- **Fora do pacote:** os campeões de 1948/49 a 1972/73; a copa (Taça da Associação de Futebol de Macau), o Torneio de Abertura, a 2ª, a 3ª e a 4ª divisão, o futsal e os juniores (todos na mesma página da RSSSF de cada ano); a 2027.
- **Edições sem jogos:** 15 (1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99).
- **Edições sem jogos** (15): 1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Autores e cartões: só em 2007/08, 2009, parte de 2005 e 2011 (RSSSF) e nas caixas de 2014 a 2016; os PDFs da AFM existem (baixado o de 2014/1), mas o texto sai embaralhado por coluna.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/mac-1.md`):

- MAC1-001 (media) C jogos sem placar sem código — 2001/02; 2002/03; 2003/04: RSSSF macao02, macao03, macao04 ("bt", "lt", "drw", "[inferred]"). A regra das outras coletas (RC5-084) e da nmi-1: "bt"/"lt" = vit_m/vit_v, "drw" = emp; sem o código o painel mostra o jogo sem resultado nenhum (painel/i
- MAC1-002 (media) C W.O. que é vitória sem gols ("w/o goals") — 2006: RSSSF macao06: os jogos são "Kin Chong lt Vá Luen", "Macao U-18 lt Vá Luen" e "Heng Tai bt Kuan Tai", e a nota "[*16] w/o goals rd 16" quer dizer "sem os gols" (a tabela conta o resultado sem o placar), não walkover: é o
- MAC1-009 (media) C datas (rodada com o mês errado na RSSSF) — 2018: RSSSF macao2018, 9ª rodada: "[May 13]", "[May 14]", "[Mar 15]", entre a 8ª (6 a 8/04) e a 10ª (27 a 29/04): o mês está errado. As caixas de jogo da Wikipédia en 2018 (cada uma com o relatório da federação, macaufa.com/pd
- MAC1-003 (media) B ajuste de pontos sem causa (fechado por falta de prova, D-266) — 2024: Wikipédia zh "2024年澳門甲組足球聯賽" (tabela do grupo do rebaixamento, fonte: o PDF da federação, macaufa.com/uploads/ueditor/file/20240805/1722841139483099.pdf): Sporting 3-3-11, 23-54, sem adjust_points (12 pontos); a Wikipédi
- MAC1-004 (baixa) B classificação vazia (texto x pacote) — 2003/04: RSSSF macao04 ("Monte Carlo won championship"; a tabela de 14/03 dá a Polícia em 2º); Wikipédia pt (vice Polícia) | SUGESTÃO: duas linhas sem números (1 Monte Carlo campeão; 2 Polícia de Segurança Pública, vice, com a no
- MAC1-005 (baixa) B rebaixados só na observação (classificação parcial) — 2002/03: RSSSF macao03: "Relegated: Hoi Fan and Kuan Tai" | SUGESTÃO: como a LAO1-002 (linha com situacao=rebaixado sem números, se o formato aceitar), ou deixar como limite; fonte: https://www.rsssf.org/tablesm/macao03.html ; me
- MAC1-006 (baixa) B rebaixados readmitidos (D-18 d x D-269) — 2005; 2007/08: RSSSF macao05 ("Kuan Tai later spared relegation due to extension top level to 10") e macao08 ("Macao U-21 eventually were not relegated as Monte Carlo and Vá Luen were excluded"): caíram na tabela e ficaram. Pela D-269 

## 10. Arquivos e comandos

Código em `coleta/mac-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa a liga de Macau no ogol ("liga-de-elite-macau", id 940; as edições com o nome "liga-de-elite-de-macau-AAAA" ou |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga de Macau para data/coleta/mac-1/rsssf/: a lista de campeões (macaochamp.html) e |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/mac-1/wikipedia/: |
| `campeoes.py` | Campeão de cada edição da liga de Macau pela lista da RSSSF (data/coleta/mac-1/rsssf/macaochamp.html, de Hans |
| `clubes_mac.py` | Identidade dos clubes da liga de Macau: cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista de campeões) aponta |
| `edicoes.py` | As fases de cada edição da liga de Macau e o trecho da página da RSSSF de cada uma. |
| `explicacoes.py` | Correções e casos especiais da liga de Macau, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga de Macau, já com o nome de exibição dos clubes (clubes_mac.py). A temporada é a |
| `importar.py` | Monta o pacote do Campeonato Macaense (mac-1) em data/coleta/mac-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga de Macau (data/coleta/mac-1/rsssf/, pasta tablesm/ da RSSSF, autor Hans Schöggl; a |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/mac-1.md) a partir do pacote e de data/coleta/mac-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final, matriz de resultados e caixas de jogo dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/mac-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-mac-1/`.
- Pacote: `data/coleta/mac-1/pacote/`; relatório: `docs/coleta/mac-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/mac-1/baixar_ogol.py
python coleta/mac-1/baixar_rsssf.py
python coleta/mac-1/baixar_wikipedia.py
python coleta/mac-1/importar.py
python coleta/mac-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py mac-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

