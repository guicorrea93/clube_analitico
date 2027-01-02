# Campeonato Macaense (1ª divisão) — coleta de dados

Gerado por `python coleta/mac-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/mac-1/pacote/`.

**Edições:** 42. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1984/85 a 2026, os 41 títulos da lista de
campeões da RSSSF, `macaochamp.html`, "Number of Titles (41; since 1984/85)", mais 2020, não oficial). Decisões do
Guilherme: os 9 campeões soltos de antes de 1984 ficam fora; 2020 (a "Macau Cup - 1a Divisão", em turno único, na
covid-19) entra como edição não oficial (`oficial` = "não"), com o Benfica de Macau em 1º e os 45 jogos, sem contar como
título; as temporadas de ano único levam esse ano (2005, 2006, 2007, 2009 ... 2019; a lista escreve "2004/05" ... "2018/19"),
e ficam com dois anos só 1984/85 a 2003/04 e 2007/08; 1993/94 com o Negro Rubro campeão (a Wikipédia em português dá o Lam
Pak). Vice: o 2º da classificação (2003/04: a Wikipédia em português). Títulos: Lam Pak 8, Benfica de Macau 6, Monte Carlo 5, Must IPO 5, Hap Kuan 4, Ka I 3, Wa Seng 2, Artilheiros 2, Polícia de Segurança Pública 2, Sporting de Macau 1, Leng Ngan 1, Negro Rubro 1, Shao Jiang 1.

**Fora do pacote:** os campeões de 1948/49 a 1972/73; a copa (Taça da Associação de Futebol de Macau), o Torneio de
Abertura, a 2ª, a 3ª e a 4ª divisão, o futsal e os juniores (todos na mesma página da RSSSF de cada ano); a 2027.

**O que há por período:** de 1984/85 a 1998/99, só o campeão (a RSSSF não tem a página do ano); 1999/00 com a tabela final
(as vitórias, os empates e as derrotas só do campeão) e um jogo; 2000/01 com a tabela e os 54 jogos jogados; 2001/02 com
a tabela final e 34 dos 56 jogos (16 só com o vencedor ou o empate, tirados da tabela); 2002/03 com a tabela depois da 11ª
rodada, o topo da tabela final e 13 jogos; 2003/04 com a tabela de 14/03/2004 (10 de 14 rodadas) e 21 jogos, sem a
classificação final; de 2005 a 2026, todos os jogos. 2024 e 2025 com a fase regular (turno único de 10) e a fase final em
dois grupos de 5 (o do título e o do rebaixamento, em turno e returno, com os pontos levados) na mesma edição.

**Fontes:** RSSSF (`data/coleta/mac-1/rsssf/`, pasta `tablesm/`, de Hans Schöggl: uma página por ano, de 1999/00 em diante,
com a liga e o resto do futebol de Macau; a liga é lida só no trecho dela, `coleta/mac-1/edicoes.py`; autores dos gols em
2007/08, 2009 e parte de 2005 e 2011); ogol (competição "liga-de-elite-macau", id 940, jogos de 2007/08 em diante;
`data/coleta/mac-1/ogol/` e `data/cache/ogol-mac-1/`); Wikipédia em inglês (o artigo "Liga de Elite", com a lista de
campeões; as temporadas de 2009 a 2022 e de 2024, com a tabela, a matriz de resultados em 2009 a 2011, 2019 a 2022 e
2024 e as caixas de jogo em 2014, 2015, 2016 e 2018, com os autores de 2014; os artigos dos clubes) e em português (a lista
de campeões com o vice), em `data/coleta/mac-1/wikipedia/`.

**Clubes:** 44, todos de Macau (país MAC, novo no banco). Nome sem o patrocinador; "de Macau" nos nomes portugueses que
já existem no banco (Benfica de Macau, Sporting de Macau, FC Porto de Macau). Identidade pela regra D-29 a, pelas notas da
RSSSF, pela lista de campeões e pelos artigos dos clubes (motivos no `coleta/mac-1/clubes_mac.py`): Must IPO = Chao Pak
Kei; Ka I = Windsor Arch Ka I = Tak Chun Ka I; Serviços de Alfândega = Polícia Marítima e Fiscal; Artilheiros = Pau Peng;
Polícia de Segurança Pública = Polícia; as seleções de base de Macau (sub-18 em 2006, sub-19 em 2007, sub-21 em 2007/08,
sub-23 de 2009 a 2011) e o MFA Development (2012 a 2019) num clube só, o MFA Development.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (2007, o Keong Sai excluído; 2010, 2013 e 2025); os resultados só
com o vencedor ou o empate ("bt", "lt", "drw"; de 2001/02 a 2003/04 e os três de 2006 com "[*16] w/o goals", que quer
dizer "sem os gols", não W.O.) ficam sem placar, com resultado_especial vit_m, vit_v ou emp (código comum de 02/01/2027),
e a tabela os conta sem os gols; o jogo com só o intervalo ("[Dec 2,3]",
"[Feb 15-18]") fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228); o dia com "?" ("[Feb 8?]")
fica, com "data incerta (a página: 08/02?)" (D-246); o jogo sem a data exata ("[Dec]", "[dates?]") fica sem data, com o
texto na observação; o jogo completado depois do minuto em que parou (2014 e 2023) fica com a data do início e
"suspenso em ... e completado em ..." (D-259); a 9ª rodada de 2018 com as datas das caixas de jogo da Wikipédia (a
RSSSF erra o mês). Correções com prova em `coleta/mac-1/explicacoes.py`. As grafias do mesmo autor no mesmo clube e
temporada (acento, maiúscula, letra dobrada, variante da romanização) ficam juntas (`explicacoes.NOME_JOGADOR`).
Classificação: a tabela final da RSSSF; em 2024 e 2025, o grupo do título e depois o do rebaixamento; 2003/04 só com o
campeão e o vice; os rebaixados de 2002/03 sem posição; o rebaixado no campo que ficou pela desistência ou exclusão de
outro fica com a marca e a nota (D-319: 2007/08, 2013, 2017, 2024); o salvo pela ampliação fica sem (2005 Kuan Tai); os
pontos do Sporting em 2024 pela tabela da federação (12). 3 pontos por vitória. Artilheiro: só com duas fontes que se
conferem (D-75: a página da RSSSF e a Wikipédia en, 2001/02 e 2021).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (de cada fase e grupo); a tabela da RSSSF contra a da
Wikipédia; os placares da RSSSF contra os do ogol, da matriz (por mando) e das caixas de jogo da Wikipédia; a lista de
campeões contra as da Wikipédia em inglês e em português.

**Edições sem jogos:** 15 (1984/85, 1985/86, 1986/87, 1987/88, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1993/94, 1994/95, 1995/96, 1996/97, 1997/98, 1998/99).

**Resumo:** 1847 jogos, 692 gols com autor, 0 cartões.

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1984/85 | — | 0 | 0 | 0 | — | Wa Seng | — |
| 1985/86 | — | 0 | 0 | 0 | — | Hap Kuan | — |
| 1986/87 | — | 0 | 0 | 0 | — | Hap Kuan | — |
| 1987/88 | — | 0 | 0 | 0 | — | Wa Seng | — |
| 1988/89 | — | 0 | 0 | 0 | — | Hap Kuan | — |
| 1989/90 | — | 0 | 0 | 0 | — | Hap Kuan | — |
| 1990/91 | — | 0 | 0 | 0 | — | Sporting de Macau | — |
| 1991/92 | — | 0 | 0 | 0 | — | Lam Pak | — |
| 1992/93 | — | 0 | 0 | 0 | — | Leng Ngan | — |
| 1993/94 | — | 0 | 0 | 0 | — | Negro Rubro | — |
| 1994/95 | — | 0 | 0 | 0 | — | Artilheiros | — |
| 1995/96 | — | 0 | 0 | 0 | — | Artilheiros | — |
| 1996/97 | — | 0 | 0 | 0 | — | Lam Pak | — |
| 1997/98 | — | 0 | 0 | 0 | — | Lam Pak | — |
| 1998/99 | — | 0 | 0 | 0 | — | Lam Pak | — |
| 1999/00 | 7 | 1 | 6 | 0 | RSSSF | Polícia de Segurança Pública | Lam Pak |
| 2000/01 | 8 | 54 | 200 | 5 | RSSSF | Lam Pak | Autoridade Monetária |
| 2001/02 | 8 | 34 | 87 | 0 | RSSSF | Monte Carlo | Polícia de Segurança Pública |
| 2002/03 | 8 | 13 | 25 | 0 | RSSSF | Monte Carlo | Polícia de Segurança Pública |
| 2003/04 | 8 | 21 | 48 | 3 | RSSSF | Monte Carlo | Polícia de Segurança Pública |
| 2005 | 8 | 56 | 216 | 4 | RSSSF | Polícia de Segurança Pública | Lam Pak |
| 2006 | 10 | 90 | 361 | 0 | RSSSF | Lam Pak | Monte Carlo |
| 2007 | 10 | 90 | 368 | 0 | RSSSF | Lam Pak | Vong Chiu |
| 2007/08 | 8 | 56 | 202 | 166 | RSSSF | Monte Carlo | Lam Pak |
| 2009 | 8 | 56 | 216 | 124 | RSSSF | Lam Pak | Ka I |
| 2010 | 10 | 45 | 177 | 0 | RSSSF | Ka I | FC Porto de Macau |
| 2011 | 10 | 90 | 434 | 36 | RSSSF | Ka I | Monte Carlo |
| 2012 | 10 | 90 | 324 | 0 | RSSSF | Ka I | Monte Carlo |
| 2013 | 10 | 90 | 366 | 0 | RSSSF | Monte Carlo | Benfica de Macau |
| 2014 | 9 | 72 | 303 | 277 | RSSSF | Benfica de Macau | Sporting de Macau |
| 2015 | 10 | 90 | 367 | 27 | RSSSF | Benfica de Macau | Ka I |
| 2016 | 10 | 90 | 396 | 50 | RSSSF | Benfica de Macau | Ka I |
| 2017 | 10 | 90 | 378 | 0 | RSSSF | Benfica de Macau | Monte Carlo |
| 2018 | 10 | 90 | 463 | 0 | RSSSF | Benfica de Macau | Must IPO |
| 2019 | 10 | 90 | 363 | 0 | RSSSF | Must IPO | Ching Fung |
| 2020 (não oficial) | 10 | 45 | 242 | 0 | RSSSF | Benfica de Macau | Must IPO |
| 2021 | 10 | 90 | 393 | 0 | RSSSF | Must IPO | Benfica de Macau |
| 2022 | 9 | 72 | 344 | 0 | RSSSF | Must IPO | Monte Carlo |
| 2023 | 9 | 72 | 352 | 0 | RSSSF | Must IPO | Benfica de Macau |
| 2024 | 10 | 85 | 397 | 0 | RSSSF | Benfica de Macau | Must IPO |
| 2025 | 10 | 85 | 401 | 0 | RSSSF | Must IPO | Shao Jiang |
| 2026 | 10 | 90 | 478 | 0 | RSSSF | Shao Jiang | Must IPO |

## Conferência e observações, edição a edição

### 1984/85

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1985/86

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1986/87

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1987/88

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1988/89

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1989/90

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1990/91

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1991/92

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1992/93

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1993/94

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.
- a Wikipédia em português dá o Lam Pak como campeão de 1993/94 ("1994 Lam Pak"); a RSSSF e a Wikipédia em inglês dão o Negro Rubro, e o Lam Pak fica com 8 títulos na contagem da RSSSF (a do artigo do clube, 9, conta o de 1994): fica o Negro Rubro (decisão do Guilherme de 23/12/2026).

### 1994/95

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1995/96

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1996/97

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1997/98

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1998/99

- Formato: só o campeão (a RSSSF não tem a página do ano).
- Jogos: —.

### 1999/00

- Formato: pontos corridos, 7 clubes, turno e returno (só 1 jogo conhecido).
- Jogos: RSSSF.
- dados incompletos: a RSSSF só tem a tabela final (com as vitórias, os empates e as derrotas só do campeão) e o último jogo conhecido ("Known (last) result"); a primeira página da RSSSF depois dos campeões soltos.
- Diferenças: 1 jogos conhecidos de 42 (turno e returno de 7 clubes).

### 2000/01

- Formato: pontos corridos, 8 clubes, turno e returno.
- Jogos: RSSSF.
- os grupos A e B do começo da página da RSSSF, de setembro de 2000, são de uma copa ("apparently concerning some cup competition?") e ficam de fora; dois jogos não foram jogados ou não têm o resultado (Heng Tai x Autoridade Monetária e Heng Tai x Tim Iec, "-"): o Heng Tai fica com 12 jogos e o Autoridade Monetária e o Tim Iec com 13 na tabela; a RSSSF diz que os saldos dados são outros ("actual goal differences given: PMF 25-9, PSP 32-22 (cause confusion not clear)"); quatro jogos das rodadas 8 e 9 são "[inferred]" (tirados da tabela).
- a RSSSF dá o mesmo mandante nos dois jogos do par (Heng Tai x Polícia de Segurança Pública; Monte Carlo x Leng Ngan; Autoridade Monetária x Serviços de Alfândega); o mandante fica o da lista (sem outra fonte para o mando).
- Polícia de Segurança Pública: -3 ponto(s) na tabela da RSSSF (a RSSSF dá 20 pontos para 6-5-3 (23), sem nota; a mesma página diz que os saldos dados da Polícia são outros ("actual goal differences given: PSP 32-22 (cause confusion not clear)"); fica o número da RSSSF (a ordem não muda)).
- 22 jogo(s) com só o intervalo de datas na RSSSF ("[Dec 2,3]"): sem data, com a nota "data entre ..." (D-228).
- tabela da RSSSF (calculada dos jogos): 8 iguais, 0 diferentes.

### 2001/02

- Formato: pontos corridos, 8 clubes, turno e returno (só 34 jogos conhecidos).
- Jogos: RSSSF.
- dados incompletos: a RSSSF tem a tabela final e 34 dos 56 jogos, 16 deles só com o vencedor ou o empate ("bt", "lt", "drw"; quase todos "[inferred]", tirados da tabela), sem o placar; a tabela dá saldo +8 no total ("possible Heng Tai have 16-38").
- a RSSSF dá o mesmo mandante nos dois jogos do par (Heng Tai x Ip U); o mandante fica o da lista (sem outra fonte para o mando).
- 4 jogo(s) com só o intervalo de datas na RSSSF ("[Dec 2,3]"): sem data, com a nota "data entre ..." (D-228).
- Diferenças: 34 jogos conhecidos de 56 (turno e returno de 8 clubes).
- Artilheiro: Beto (Monte Carlo), 19.

### 2002/03

- Formato: pontos corridos, 8 clubes, turno e returno (só 13 jogos conhecidos).
- Jogos: RSSSF.
- dados incompletos: a RSSSF tem a tabela depois da 11ª rodada (só os pontos, e os números do 2º e do 3º), o topo da tabela final (os 2 primeiros) e 13 jogos; os rebaixados: Hoi Fan e Kuan Tai.
- 4 jogo(s) com só o intervalo de datas na RSSSF ("[Dec 2,3]"): sem data, com a nota "data entre ..." (D-228).
- 1 jogo(s) com o dia marcado como incerto na RSSSF ("[Apr 20?]"): fica o dia, com a nota (D-246).
- Diferenças: 13 jogos conhecidos de 56 (turno e returno de 8 clubes).

### 2003/04

- Formato: pontos corridos, 8 clubes, turno e returno (só 21 jogos conhecidos).
- Jogos: RSSSF.
- dados incompletos: a RSSSF tem a tabela de 14/03/2004 (depois da 10ª de 14 rodadas, sem os gols) e 21 jogos; "Monte Carlo won championship"; a liga parou quase todo o mês de janeiro; sem a tabela final, a classificação fica só com o campeão e o vice.
- a RSSSF dá o mesmo mandante nos dois jogos do par (Heng Tai x Lam Pak; Heng Tai x Vá Luen); o mandante fica o da lista (sem outra fonte para o mando).
- 12 jogo(s) com só o intervalo de datas na RSSSF ("[Dec 2,3]"): sem data, com a nota "data entre ..." (D-228).
- vice: a Wikipédia em português ("2004 Monte Carlo || Polícia"); a RSSSF só tem a tabela de 14/03/2004, com a Polícia em 2º, 7 pontos atrás do Monte Carlo, a 4 rodadas do fim (a confirmar).
- Diferenças: 21 jogos conhecidos de 56 (turno e returno de 8 clubes).

### 2005

- Formato: pontos corridos, 8 clubes, turno e returno.
- Jogos: RSSSF.
- o Kuan Tai, 7º, escapou da queda com o aumento da 1ª divisão para 10 clubes (com a seleção sub-18 de Macau).
- sem artilheiro (não há duas fontes que se conferem, D-75): a RSSSF (macao05) dá o Ka Li Man (Polícia) com 20 e a Wikipédia en (Liga de Elite, "Top Goalscorers") o Cheang Chon Man (Polícia) com 20; nada prova que sejam a mesma pessoa.
- a RSSSF dá o mesmo mandante nos dois jogos do par (Vá Luen x Kei Lun; Kuan Tai x Heng Tai); o mandante fica o da lista (sem outra fonte para o mando).
- tabela da RSSSF (calculada dos jogos): 8 iguais, 0 diferentes.

### 2006

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- a seleção sub-18 de Macau (MFA Development) entrou na 1ª divisão, sem poder cair, até os Jogos da Ásia Oriental de 2009.
- a tabela da RSSSF dá à Polícia de Segurança Pública 37 gols contra e à seleção sub-18 (MFA Development) 23 gols pró, um a mais que os jogos dela (os dois jogos do par: Polícia 2-0 sub-18 na 2ª rodada e sub-18 2-4 Polícia na 11ª): um dos dois placares tem um gol a menos na lista, sem como saber qual (não há outra fonte de 2006: o ogol começa em 2007/08 e a Wikipédia em 2009); ficam os jogos da RSSSF, e a tabela dela fica em tabelas_publicadas.
- 9 jogo(s) com só o intervalo de datas na RSSSF ("[Dec 2,3]"): sem data, com a nota "data entre ..." (D-228).
- 4 jogo(s) com o dia marcado como incerto na RSSSF ("[Apr 20?]"): fica o dia, com a nota (D-246).
- tabela da RSSSF (calculada dos jogos): 8 iguais, 2 diferentes.
- Diferenças: tabela, Liga, Polícia de Segurança Pública: RSSSF {'jogos': 18, 'vitorias': 6, 'empates': 3, 'derrotas': 9, 'gols_pro': 25, 'gols_contra': 37}, jogos {'jogos': 18, 'vitorias': 6, 'empates': 3, 'derrotas': 9, 'gols_pro': 25, 'gols_contra': 36}; tabela, Liga, MFA Development: RSSSF {'jogos': 18, 'vitorias': 2, 'empates': 2, 'derrotas': 14, 'gols_pro': 23, 'gols_contra': 51}, jogos {'jogos': 18, 'vitorias': 2, 'empates': 2, 'derrotas': 14, 'gols_pro': 22, 'gols_contra': 51}.

### 2007

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- o Keong Sai foi excluído depois de 8 jogos (2 deles sem jogadores suficientes) e os jogos que faltavam foram dados 0-3 contra ele ("remaining matches awarded 0-3 against them").
- a RSSSF dá o mesmo mandante nos dois jogos do par (MFA Development x Vá Luen); o mandante fica o da lista (sem outra fonte para o mando).
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.

### 2007/08

- Formato: pontos corridos, 8 clubes, turno e returno.
- Jogos: RSSSF.
- a seleção sub-21 de Macau (MFA Development) não caiu: o Monte Carlo e o Vá Luen foram excluídos da liga de 2009.
- correção na página da RSSSF: o fim da linha dos autores do Heng Tai 0-4 Vong Chiu (11ª rodada, 05/04/2008) foi parar na linha do jogo ("Heng Tai 0-4 Vong Chiu 42, Cheang Kin Man 77]" e, embaixo, "[Iu Hok Man 20, 39, Sin Ka Iu"): juntos, são os 4 gols do Vong Chiu.
- ogol: 56 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 8 iguais, 0 diferentes.

### 2009

- Formato: pontos corridos, 8 clubes, turno e returno.
- Jogos: RSSSF.
- o Monte Carlo (campeão de 2007/08) e o Vá Luen ficaram fora: excluídos pela federação por recusarem o campeonato de futebol de 7 (voltaram em 2010).
- a matriz de resultados da Wikipédia dá Hong Lok 3-4 Hoi Fan (a RSSSF e o ogol, 1-3 em 11/01) e Ka I 4-3 Vong Chiu (a RSSSF e o ogol, 2-1 em 28/02); a tabela da Wikipédia é igual à da RSSSF, que fecha com os jogos dela: erros da matriz.
- ogol: 56 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 8 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 0 diferentes.
- matriz da Wikipédia: 54 iguais, 2 diferentes.
- Diferenças: Hong Lok x Hoi Fan: matriz da Wikipédia 3-4, RSSSF 1-3; Ka I x Vong Chiu: matriz da Wikipédia 4-3, RSSSF 2-1.

### 2010

- Formato: pontos corridos, 10 clubes, turno único.
- Jogos: RSSSF.
- em turno único (10 clubes).
- o Ka I 3-0 Kuan Tai da 1ª rodada foi dado ("awarded 3-0, originally 1-1"); a matriz e a tabela da Wikipédia contam o 1-1 de campo (o Ka I com 7-2-0 e o Kuan Tai com 0-5-4); fica o placar dado, que fecha a tabela da RSSSF.
- o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF.
- ogol: 43 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 2 diferentes.
- matriz da Wikipédia: 44 iguais, 1 diferentes.
- Diferenças: 2010-05-13 Monte Carlo 1-1 FC Porto de Macau: o ogol dá o mando trocado (FC Porto de Macau 1-1 Monte Carlo); tabela RSSSF x Wikipédia, Liga, Ka I: 9 8-1-0 28-8 x 9 7-2-0 26-9; tabela RSSSF x Wikipédia, Liga, Kuan Tai: 9 0-4-5 11-28 x 9 0-5-4 12-26; Ka I x Kuan Tai: matriz da Wikipédia 1-1, RSSSF 3-0.

### 2011

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF.
- ogol: 89 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- matriz da Wikipédia: 90 iguais, 0 diferentes.
- Diferenças: 2011-06-09 MFA Development 0-0 Polícia de Segurança Pública: o ogol dá o mando trocado (Polícia de Segurança Pública 0-0 MFA Development).

### 2012

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- ogol: 89 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.

### 2013

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- ogol: 89 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.

### 2014

- Formato: pontos corridos, 9 clubes, turno e returno.
- Jogos: RSSSF.
- o Lam Pak, o Lam Ieng e o Kuan Tai saíram antes da temporada ("withdrew for financial reasons"): 9 clubes.
- autores dos gols de 65 jogo(s) pelas caixas de jogo da Wikipédia (277 gols).
- ogol: 72 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 9 iguais, 0 diferentes.
- tabela da Wikipédia: 9 iguais, 0 diferentes.
- caixas da Wikipédia: 72 iguais, 0 diferentes.
- Diferenças: ogol: 1 jogo(s) sem par na RSSSF (None Kei Lun 13-0 Polícia de Segurança Pública).

### 2015

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF.
- autores dos gols de 6 jogo(s) pelas caixas de jogo da Wikipédia (27 gols).
- ogol: 89 iguais, 1 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- caixas da Wikipédia: 90 iguais, 0 diferentes.
- Diferenças: 2015-04-04 Ka I 6-1 MFA Development (ogol 6-0).

### 2016

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF.
- rodada 10: a data das caixas de jogo da Wikipédia (a RSSSF dá "[Mar 20]" aos 5 jogos da 10ª rodada, o mesmo dia da 9ª; o ogol e as caixas de jogo da Wikipédia dão de 25 a 27/03/2016).
- autores dos gols de 11 jogo(s) pelas caixas de jogo da Wikipédia (50 gols).
- ogol: 87 iguais, 3 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- caixas da Wikipédia: 90 iguais, 0 diferentes.
- Diferenças: 2016-02-27 Polícia de Segurança Pública 2-4 Lai Chi (ogol 6-0); 2016-04-10 Chuac Lun 1-4 Ka I (ogol 0-4); 2016-05-28 Monte Carlo 10-1 Casa de Portugal (ogol 10-0).

### 2017

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- a tabela da Wikipédia dá ao Benfica de Macau 6 gols contra (7 na RSSSF) e à Polícia de Segurança Pública 16-49 (11-42 na RSSSF); a tabela da RSSSF fecha com os jogos dela, e o ogol dá os mesmos placares em 89 de 90 jogos: erros da Wikipédia.
- ogol: 89 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 2 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Liga, Benfica de Macau: 18 15-2-1 80-7 x 18 15-2-1 80-6; tabela RSSSF x Wikipédia, Liga, Polícia de Segurança Pública: 18 2-5-11 11-42 x 18 2-5-11 16-49.

### 2018

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- a caixa de jogo da Wikipédia de 05/05 dá Chao Pak Kei (Must IPO) 2-2 Hang Sai; a RSSSF e o ogol dão 10-0, que fecha a tabela da RSSSF e a da Wikipédia: erro da caixa.
- rodada 9: a data das caixas de jogo da Wikipédia (a RSSSF dá "[May 13]", "[May 14]" e "[Mar 15]" à 9ª rodada, entre a 8ª (6 a 8/04) e a 10ª (27 a 29/04): o mês está errado; as caixas de jogo da Wikipédia, com o relatório da federação (macaufa.com/pdf/2018/Match_info/League/result/First/<n>.pdf), dão 13, 14 e 15/04/2018, com os mesmos placares (o ogol põe a rodada em 14/04)).
- ogol: 90 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- caixas da Wikipédia: 89 iguais, 1 diferentes.
- Diferenças: 2018-05-05 Must IPO 10-0 Hang Sai (caixa da Wikipédia 2-2).

### 2019

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF.
- a RSSSF dá o mesmo mandante nos dois jogos do par (Tim Iec x Ching Fung); o mandante fica o da lista, e a matriz da Wikipédia dá o mesmo.
- ogol: 87 iguais, 1 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- matriz da Wikipédia: 89 iguais, 0 diferentes.
- Diferenças: 2019-05-15 Polícia de Segurança Pública 0-3 Monte Carlo (ogol 2-1); 2019-06-26 Tim Iec 2-5 Ching Fung: o ogol dá o mando trocado (Ching Fung 5-2 Tim Iec).

### 2020

- Formato: pontos corridos, 10 clubes, turno único.
- Jogos: RSSSF.
- edição não oficial: a "Macau Cup - 1a Divisão" (de 18/09 a 11/12/2020), em turno único, sem acesso nem queda, por causa da covid-19; a RSSSF diz que ela "apparently does not count as an official league championship and entry was not obligatory" e a lista de campeões dá "2019/20 not held"; a Wikipédia em inglês dá o Benfica de Macau como "(Unofficial)"; o Benfica ficou em 1º, empatado em pontos com o Chao Pak Kei (Must IPO) e à frente no saldo de gols; não conta como título (decisão do Guilherme de 23/12/2026).
- edição não oficial (a "Macau Cup - 1a Divisão", em turno único, de setembro a dezembro de 2020, por causa da covid-19), sem acesso nem queda; não conta como título.
- a matriz de resultados da Wikipédia dá Hang Sai 3-1 Sporting de Macau, e a tabela dela segue a matriz (Sporting 4-1-4, Hang Sai 4-0-5); a RSSSF e o ogol dão 1-3 (21/11/2020), que fecha a tabela da RSSSF: fica a RSSSF.
- ogol: 45 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- tabela da Wikipédia: 8 iguais, 2 diferentes.
- matriz da Wikipédia: 44 iguais, 1 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Liga, Sporting de Macau: 9 5-1-3 25-16 x 9 4-1-4 23-18; tabela RSSSF x Wikipédia, Liga, Hang Sai: 9 3-0-6 13-33 x 9 4-0-5 15-31; Hang Sai x Sporting de Macau: matriz da Wikipédia 3-1, RSSSF 1-3.

### 2021

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- ogol: 88 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- matriz da Wikipédia: 90 iguais, 0 diferentes.
- Artilheiro: Carlos Leonel Gois Fernandes (Benfica de Macau), 35.

### 2022

- Formato: pontos corridos, 9 clubes, turno e returno.
- Jogos: RSSSF.
- a Polícia de Segurança Pública desistiu sem jogar (os 3 primeiros jogos adiados; "withdrew or excluded"): 9 clubes.
- ogol: o ogol de 2022 troca o Benfica de Macau e o CFB Macau em todos os jogos (o "CFB Macau 6-0 Casa de Portugal" de 15/01 é o "Benfica 6-0 Casa de Portugal" da RSSSF); a RSSSF e a matriz de resultados da Wikipédia (72 de 72 casas iguais) dão os jogos com os clubes no lugar.
- ogol: 72 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 9 iguais, 0 diferentes.
- tabela da Wikipédia: 9 iguais, 0 diferentes.
- matriz da Wikipédia: 72 iguais, 0 diferentes.

### 2023

- Formato: pontos corridos, 9 clubes, turno e returno.
- Jogos: RSSSF.
- o CFB Macau desistiu ou foi excluído antes de jogar ("withdrew or excluded"): 9 clubes.
- ogol: 72 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 9 iguais, 0 diferentes.

### 2024

- Formato: fase regular em turno único (10 clubes) e fase final em dois grupos de 5 (o do título e o do rebaixamento), em turno e returno, com os pontos e os números da fase regular.
- Jogos: RSSSF.
- a fase regular em turno único (10 clubes) e a fase final em dois grupos de 5 (o do título e o do rebaixamento), em turno e returno, com os pontos e os números da fase regular; o Monte Carlo desistiu da temporada de 2025 e o Sporting de Macau ficou na 1ª divisão.
- o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF.
- jogo corrigido: o mando dos dois jogos do Benfica de Macau com o Must IPO (Chao Pak Kei) no grupo do título está trocado na RSSSF ("Chao Pak Kei 3-4 Benfica" em 16/06 e "Benfica 0-0 Chao Pak Kei" em 27/07): o ogol ("Benfica de Macau 4-3 Must IPO" em 16/06 e "Must IPO 0-0 Benfica de Macau" em 27/07) e a matriz do grupo do título na Wikipédia (Benfica 4-3 na linha do Benfica; 0-0 na do Must IPO, fonte Soccerway) dão o Benfica como mandante em 16/06; o placar de cada data é o mesmo nas três fontes, e a tabela não muda.
- Sporting de Macau: 12 pontos (3-3-11) pela tabela do grupo do rebaixamento da Wikipédia zh ("2024年澳門甲組足球聯賽", fonte: o PDF da federação, macaufa.com/uploads/ueditor/file/20240805/1722841139483099.pdf: 3-3-11, 23-54, sem ajuste) e pela Wikipédia en; os jogos dão 12; a RSSSF dá 9 pontos, sem nota (a ordem não muda).
- ogol: 83 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 20 iguais, 0 diferentes.
- tabela da Wikipédia: 10 iguais, 0 diferentes.
- matriz da Wikipédia: 85 iguais, 0 diferentes.
- Diferenças: 2024-06-30 Hang Sai 0-7 Benfica de Macau: o ogol dá o mando trocado (Benfica de Macau 7-0 Hang Sai); 2024-07-06 Ka I 1-8 Monte Carlo: o ogol dá o mando trocado (Monte Carlo 8-1 Ka I).

### 2025

- Formato: fase regular em turno único (10 clubes) e fase final em dois grupos de 5 (o do título e o do rebaixamento), em turno e returno, com os pontos e os números da fase regular.
- Jogos: RSSSF.
- a fase regular em turno único (10 clubes) e a fase final em dois grupos de 5 (o do título e o do rebaixamento), em turno e returno, com os pontos e os números da fase regular; o Chao Pak Kei passou a se chamar Must IPO.
- ogol: 84 iguais, 0 diferentes.
- tabela da RSSSF (calculada dos jogos): 20 iguais, 0 diferentes.

### 2026

- Formato: pontos corridos, 10 clubes, turno e returno.
- Jogos: RSSSF.
- o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a 2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e 2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF.
- ogol: 88 iguais, 2 diferentes.
- tabela da RSSSF (calculada dos jogos): 10 iguais, 0 diferentes.
- Diferenças: 2026-07-18 Artilheiros 4-4 Hang Sai (ogol 0-0); 2026-07-19 Benfica de Macau 10-0 Universidade de Macau (ogol 1-0).
