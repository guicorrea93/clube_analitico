# Campeonato Afegão (1ª divisão) — coleta de dados

Gerado por `python coleta/afg-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/afg-1/pacote/`.

**Edições:** 37. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista inteira de campeões da RSSSF
(`afghchamp.html`, de Hans Schöggl e Neil Morrison, atualizada em 12/11/2026), em três blocos: a liga da cidade de Cabul
(a "Kabul City League", a 1ª divisão de fato de 1946 a 2011, só nos 22 anos com campeão conhecido), a Afghan Premier
League (2012 a 2020, as 8 franquias regionais) e a Afghanistan Champions League (2021 em diante). Títulos: Ariana de Cabul 10, Shaheen Asmayee 5, Ordu de Cabul 4, Toofan Harirod 3, National Guard 2, Feruzi 2, Sorkh Poshan 2, Attack Energy 2, Abu Muslim 2, Karlappan 1, Maiwand de Cabul 1, Seramiasht 1, Big Bear 1, De Spin Ghar Bazan 1.

Decisões do Guilherme (23/12/2026): (1) a liga de Cabul conta, nos anos conhecidos, só com o campeão; (2) 1997/98 com o
Maiwand CSC campeão (RSSSF), sem edição de 1999 a 2002; a pretensão do Pamir aos títulos de 1997 a 2001 (pela
Wikipédia) fica na observação; (3) os anos desconhecidos (1956 a 1982, 1985 a 1994, 1996, 1999 a 2002) e os não
disputados (2008 e 2023) sem edição; (4) 2021 com o Sorkh Poshan campeão e o Istiqlal vice (Wikipédia), com os 5 jogos
com placar e os 3 sem placar na observação; (5) os rótulos da RSSSF ("2024/25", de dezembro de 2024 a janeiro de 2025;
"2025", novembro e dezembro de 2025, a "2025–26" da Wikipédia); (6) 2026 entra (Sorkh Poshan campeão, última rodada em
16/11/2026); (7) a liga de Cabul de 2012 em diante fica fora (já regional). Do agente: os 9 jogos anulados do MGM Khadim
(2024/25) e o jogo anulado de 2013 (Shaheen 3-1 Oqaban, jogado de novo) ficam fora; na APL a classificação segue o
mata-mata e depois a fase de grupos; o mando dos jogos de volta das semifinais de 2013 vem do ogol (a RSSSF repete o
mandante da ida; `explicacoes.JOGO_CORRIGE`).

O que há em cada período: só o campeão em 18 edições (1946 a 1955, 1983, 1995, 1997/98, 2003 a 2005, 2009 e 2011);
só o pódio em 1984 (13 clubes); o campeão e 1 jogo em 2006; a tabela final sem os jogos em 2007 (a Kabul Premier League,
12 clubes); o campeão e 2 jogos em 2010; a APL inteira (2012 a 2020: dois grupos de 4 em turno único, semifinais em jogo
único em 2012 e de 2018 a 2020 e em ida e volta de 2013 a 2017, disputa do 3º lugar até 2017, final); a ACL de 2021 com
o campeão, o vice e 5 jogos; a ACL de 2022 a 2026 com a tabela e todos os jogos (turno único até 2025, dois turnos em
2026).

**Fora do pacote:** a liga de Cabul de 2012 em diante (regional) e a B-League de Cabul; o Inter-zone Soccer Trophy, a
National Unity Cup (Herat, 2008) e os torneios regionais e provinciais; a repescagem e as ligas zonais de acesso à
Champions League (2024 e 2024/25); as copas; o "Kabul Tournament" de 2005 (torneio de seleção).

**Fontes:** RSSSF (`data/coleta/afg-1/rsssf/`, pasta `tablesa/`: a lista de campeões, as 20 páginas de temporada que ela
liga e as 5 que só as páginas ligam; a temporada sai do título: `afgh2025.html` é a 2024/25, `afgh2026.html` a 2025 e
`afgh2026b.html` a 2026); ogol (competição "liga-afeganistao", id 2291, jogos de 2012 a 2020 e de 2022; sem 2021 nem de
2024 em diante; em 2016 e 2017 só o mata-mata; `data/coleta/afg-1/ogol/` e `data/cache/ogol-afg-1/`); Wikipédia em
inglês (artigos das temporadas, com a tabela de 2007, de 2012 a 2020, de 2022 e de 2024 a 2025, as caixas de jogo de
2012 a 2018 (em 2016 e 2017 só o mata-mata), de 2020, de 2022 e de 2024, com autores em parte de 2012, 2014, 2015, 2020 e
2024, e a matriz de 2024/25; o artigo da liga com a lista de campeões e vices da ACL; os artigos dos clubes, em
`data/coleta/afg-1/wikipedia/clubes/`). 2021 e 2026 não têm artigo.

**Clubes:** 48, todos do Afeganistão (país novo: AFG). Nome sem "FC"/"Club" e sem patrocinador; com a cidade quando o
nome já existe no banco ou em outro clube da liga (Ariana de Cabul, Ordu de Cabul, Pamir de Cabul, Pas de Cabul, Maiwand
de Cabul, Maiwand de Helmand, Arman de Cabul, Jawanan de Laghman). Identidade pela regra D-29 a (motivos no
`coleta/afg-1/clubes_afg.py`): Feruzi = Kabul Bank FC; Ordu de Cabul = Urdo (2006); Seramiasht = Red Crescent Society
(2003) = Sarmiyasht (2007); Maiwand de Cabul = Maiwand CSC; Shiva = Shiwa (1984; a confirmar); Sorkh Poshan = Sorkh
Poshan Khafi; Maiwand de Helmand = Esmat Laghmani (2021); Toofan Herat = Sarrafan (à parte do Toofan Harirod da APL; a
confirmar); Ariana Khost à parte do Ariana de Cabul; Khadim = MGM Khadim; Wahidy = Jawanan Wahidy; Jawanan Perozi =
Perozi Kabul. As 8 franquias da APL (2012) não têm ligação com os clubes de Cabul nem com os da ACL.

**Regras:** placar oficial; jogos anulados fora (2013: 1; 2024/25: 9); resultados sem placar ("-", 2021) fora dos jogos,
na observação; prorrogação e pênaltis do mata-mata da APL ("[aet, 7-8 pen]"). Jogos: a RSSSF (com a data; a 2024/25 de
dezembro a janeiro; o dia com "?" fica, com "data incerta (a página: 25/03?)", D-246). Todos os jogos da APL e da ACL de 2025 e 2026 em Cabul (o mandante é só a designação; a RSSSF e o
ogol trocam o mando de alguns jogos). Classificação: a tabela final da RSSSF (2007 e ACL); na APL, o mata-mata e depois
os eliminados na fase de grupos pelos pontos dela, saldo e gols pró (D-263), com os números da fase de grupos (sem
disputa do 3º, os semifinalistas pela campanha toda, D-295); em 1984 o pódio; nas outras da liga de Cabul e em 2021 o
campeão (e o vice), com os rebaixados de 2021 sem posição. Pontos por vitória: 3. Artilheiro: só com duas fontes que se
conferem (D-75): nenhum (ver `explicacoes.SEM_ARTILHEIRO`). As grafias do mesmo autor no mesmo clube e temporada ficam
juntas (`explicacoes.NOME_JOGADOR`).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com os jogos inteiros: os grupos
da APL e a ACL de 2022 a 2026); a tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol, das
caixas de jogo e da matriz da Wikipédia (o jogo com o mando trocado à parte).

**Edições sem jogos:** 20 (1946, 1947, 1948, 1949, 1950, 1951, 1952, 1953, 1954, 1955, 1983, 1984, 1995, 1997/98, 2003, 2004, 2005, 2007, 2009, 2011).

**Resumo:** 481 jogos, 221 gols com autor (2012: 13, 2014: 33, 2015: 34, 2018: 1, 2020: 43, 2024: 97); sem cartões (nenhuma fonte os tem).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1946 |  | 0 | 0 | 0 | nenhuma | Ariana de Cabul | — |
| 1947 |  | 0 | 0 | 0 | nenhuma | Ariana de Cabul | — |
| 1948 |  | 0 | 0 | 0 | nenhuma | Ariana de Cabul | — |
| 1949 |  | 0 | 0 | 0 | nenhuma | Ariana de Cabul | — |
| 1950 |  | 0 | 0 | 0 | nenhuma | Ariana de Cabul | — |
| 1951 |  | 0 | 0 | 0 | nenhuma | Ariana de Cabul | — |
| 1952 |  | 0 | 0 | 0 | nenhuma | Ariana de Cabul | — |
| 1953 |  | 0 | 0 | 0 | nenhuma | Ariana de Cabul | — |
| 1954 |  | 0 | 0 | 0 | nenhuma | Ariana de Cabul | — |
| 1955 |  | 0 | 0 | 0 | nenhuma | Ariana de Cabul | — |
| 1983 |  | 0 | 0 | 0 | nenhuma | National Guard | — |
| 1984 | 13 | 0 | 0 | 0 | nenhuma | National Guard | Shiva |
| 1995 |  | 0 | 0 | 0 | nenhuma | Karlappan | — |
| 1997/98 |  | 0 | 0 | 0 | nenhuma | Maiwand de Cabul | — |
| 2003 |  | 0 | 0 | 0 | nenhuma | Seramiasht | — |
| 2004 |  | 0 | 0 | 0 | nenhuma | Ordu de Cabul | — |
| 2005 |  | 0 | 0 | 0 | nenhuma | Ordu de Cabul | — |
| 2006 |  | 1 | 6 | 0 | RSSSF | Ordu de Cabul | — |
| 2007 | 12 | 0 | 0 | 0 | nenhuma | Ordu de Cabul | Feruzi |
| 2009 |  | 0 | 0 | 0 | nenhuma | Feruzi | — |
| 2010 |  | 2 | 11 | 0 | RSSSF | Feruzi | — |
| 2011 |  | 0 | 0 | 0 | nenhuma | Big Bear | — |
| 2012 | 8 | 16 | 61 | 13 | RSSSF | Toofan Harirod | Simorgh Alborz |
| 2013 | 8 | 18 | 62 | 0 | RSSSF | Shaheen Asmayee | Simorgh Alborz |
| 2014 | 8 | 18 | 69 | 33 | RSSSF | Shaheen Asmayee | Oqaban Hindukush |
| 2015 | 8 | 18 | 51 | 34 | RSSSF | De Spin Ghar Bazan | Shaheen Asmayee |
| 2016 | 8 | 18 | 54 | 0 | RSSSF | Shaheen Asmayee | De Maiwand Atalan |
| 2017 | 8 | 18 | 58 | 0 | RSSSF | Shaheen Asmayee | De Maiwand Atalan |
| 2018 | 8 | 15 | 37 | 1 | RSSSF | Toofan Harirod | Shaheen Asmayee |
| 2019 | 8 | 15 | 45 | 0 | RSSSF | Toofan Harirod | Shaheen Asmayee |
| 2020 | 8 | 15 | 43 | 43 | RSSSF | Shaheen Asmayee | Simorgh Alborz |
| 2021 | 12 | 5 | 19 | 0 | RSSSF | Sorkh Poshan | Istiqlal |
| 2022 | 12 | 66 | 311 | 0 | RSSSF | Attack Energy | Abu Muslim |
| 2024 | 12 | 66 | 260 | 97 | RSSSF | Attack Energy | Sorkh Poshan |
| 2024/25 | 11 | 55 | 154 | 0 | RSSSF | Abu Muslim | Attack Energy |
| 2025 | 10 | 45 | 137 | 0 | RSSSF | Abu Muslim | Sorkh Poshan |
| 2026 | 10 | 90 | 290 | 0 | RSSSF | Sorkh Poshan | Abu Muslim |

## Conferência e observações, edição a edição

### 1946

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- a liga da cidade de Cabul ("Kabul City League", 12 clubes), criada em 1946, a primeira liga de clubes do país; só o campeão (lista da RSSSF, de fonte secundária: [Grü 07]).

### 1947

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1948

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1949

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1950

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1951

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1952

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1953

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1954

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.

### 1955

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão; de 1956 a 1982 não há campeão conhecido ("temporarily no championship played but resumed in 1970/71", RSSSF) e não há edição.

### 1983

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista da RSSSF).

### 1984

- Formato: pontos corridos, 13 clubes (só os 3 primeiros).
- Jogos: nenhuma.
- "1984 Championship", no estádio nacional, de 27 de maio ao fim de junho, com 13 clubes ("a mixture of state organizations and 'free' clubs"); a RSSSF só tem os 3 primeiros (fonte: Kabul New Times); de 1985 a 1994 não há campeão conhecido e não há edição.

### 1995

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão ("Champions 1995: Karlappan", RSSSF); 1996 não tem campeão conhecido e não tem edição.

### 1997/98

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão: o Maiwand CSC ("1376 (1997/98) Maiwand CSC won Kabul City League", RSSSF, dos dados do próprio clube).
- a RSSSF anota que "Pamir Kabul FC claim to have won 5 consecutive titles between 1997 and 2001" (wikipedia page on Pamir Kabul FC): de 1999 a 2002 não há campeão conhecido ("not known") e não há edição; fica o Maiwand CSC, da RSSSF.

### 2003

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão: o "Red Crescent Society" da RSSSF é o Seramiasht (o clube do Crescente Vermelho afegão; "In 2003, the team won the Kabul A Division Football League", Wikipédia).

### 2004

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão (lista da RSSSF; o artigo do Ordu na Wikipédia conta os títulos de 2004, 2005 e 2006).

### 2005

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão; a página da RSSSF de 2005 só tem o "Kabul Tournament", um torneio de seleção ("trials for picking a new Kabul football team"), que não entra.

### 2006

- Formato: primeira fase em 2 grupos (só o campeão e 1 jogo).
- Jogos: RSSSF.
- a "Kabul League" em dois grupos; a RSSSF só tem um jogo do grupo B e o topo dos grupos em 25 de junho (grupo A: Urdo, Sanayi, Shoa; grupo B: Kabul Bank, Maiwand, Solh) e o campeão ("Champions: Ordu (presumably identical to Urdo)").

### 2007

- Formato: pontos corridos, 12 clubes, turno único (só a tabela final, sem os jogos).
- Jogos: nenhuma.
- a Kabul Premier League, criada pela federação com os 12 melhores clubes da A-Division de Cabul; início em 7 de junho, todos os jogos no Ghazi Stadium; a RSSSF tem a tabela final (fonte: AFF), sem os jogos; ela anota "2 more losses than wins; apparently one match awarded against both clubs" (47 vitórias e 49 derrotas); 2008 não foi disputada e não tem edição.
- Tabela da Wikipédia: 12 linhas iguais às da RSSSF, 0 diferentes.

### 2009

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão; a RSSSF só tem o topo da tabela em 8 de julho (Kabul Bank FC: 5 jogos, 5 vitórias, 15 pontos).

### 2010

- Formato: pontos corridos (só o campeão e 2 jogos).
- Jogos: RSSSF.
- o Kabul "A" League; a RSSSF só tem 2 jogos do campeão (rodadas 1 e 2); a lista de campeões dá "Feruzi FC [formerly Kabul Bank FC]".

### 2011

- Formato: pontos corridos (sem a tabela: só o campeão).
- Jogos: nenhuma.
- só o campeão; a página da RSSSF de 2011 não tem a liga de Cabul (só o Inter-zone Soccer Trophy e torneios regionais); de 2012 em diante a liga de Cabul é regional e fica fora (a 1ª divisão é a Afghan Premier League).

### 2012

- Formato: primeira fase (2 grupos de 4, turno único), semifinais em jogo único, disputa do 3º lugar, final.
- Jogos: RSSSF.
- primeira Afghan Premier League ("Roshan Afghan Premier League"), com as 8 franquias regionais criadas para ela (os jogadores escolhidos num programa de televisão, "Maidan-e-Sabz"); todos os jogos no estádio da federação, em Cabul.
- autores dos gols de 2 jogo(s) pelas caixas de jogo da Wikipédia (13 gols).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos.
- Grupo 1: De Maiwand Atalan à frente de De Spin Ghar Bazan com os mesmos 7 pontos (pelo saldo de gols).
- Grupo 2: Oqaban Hindukush à frente de Mawjhai Amu com 1 ponto cada (pelo saldo de gols).
- sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2012 Afghan Premier League, quadro: Hamidullah Karimi, 9); nenhuma 2ª fonte.
- ogol: 15 jogos; 14 placares iguais, 0 diferentes, 1 com o mando trocado, 1 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Tabela da Wikipédia: 8 linhas iguais às da RSSSF, 0 diferentes.
- Caixas de jogo da Wikipédia: 15 placares iguais, 0 diferentes.

### 2013

- Formato: primeira fase (2 grupos de 4, turno único), semifinais em ida e volta, disputa do 3º lugar, final.
- Jogos: RSSSF.
- o Shaheen Asmayee 3-1 Oqaban Hindukush de 23/08 foi anulado ("annulled as both clubs fielded ineligible players") e jogado de novo em 23/09 (1-1): fica só o jogo de novo.
- a tabela da Wikipédia dá 0-2-1 ao Mawjhai Amu no grupo 1 (com 1 ponto: a soma não fecha) e 8-2 de gols ao Oqaban Hindukush no grupo 2; a RSSSF dá 0-1-2 e 8-3, que os jogos confirmam (Simorgh 2-2 Mawjhai, Toofan 3-0 Mawjhai, Mawjhai 1-2 Spinghar; Shaheen 1-1 Oqaban, Maiwand 1-2 Oqaban, Abasin 1-5 Oqaban); o ogol dá Simorgh Alborz 12-0 Mawjhai Amu (29/08; a RSSSF e a caixa da Wikipédia 2-2, que fecha a tabela) e só tem o Shaheen 3-1 Oqaban anulado de 23/08, sem o jogo de novo de 23/09; fica a RSSSF.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos.
- Grupo 2: Oqaban Hindukush à frente de Shaheen Asmayee com os mesmos 7 pontos (pelo saldo de gols).
- fora dos jogos (anulado): 2013-08-23 Shaheen Asmayee 3-1 Oqaban Hindukush (RSSSF: "annulled as both clubs fielded ineligible players").
- correção na página da RSSSF: grupo 1: a tabela dá "4." ao De Spinghar Bazan (3 pontos) e "3." ao Mawjhai Amu (1 ponto), nessa ordem; pelos pontos e pela Wikipédia o De Spinghar Bazan é o 3º e o Mawjhai Amu o 4º.
- correção na página da RSSSF: grupo 1: a outra metade da troca das posições.
- sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2013 Afghan Premier League, quadro: Hamidullah Karimi e Hashmatullah Barakzai, 7 cada); nenhuma 2ª fonte.
- ogol: 18 jogos; 16 placares iguais, 1 diferentes, 0 com o mando trocado, 1 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Tabela da Wikipédia: 6 linhas iguais às da RSSSF, 2 diferentes.
- Caixas de jogo da Wikipédia: 16 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Mawjhai Amu: (3, 0, 1, 2, 3, 7) x (3, 0, 2, 1, 3, 7); tabela RSSSF x Wikipédia, Oqaban Hindukush: (3, 2, 1, 0, 8, 3) x (3, 2, 1, 0, 8, 2); 2013-08-29 Simorgh Alborz 2-2 Mawjhai Amu (ogol 12-0).

### 2014

- Formato: primeira fase (2 grupos de 4, turno único), semifinais em ida e volta, disputa do 3º lugar, final.
- Jogos: RSSSF.
- a caixa de jogo e a tabela da Wikipédia dão Toofan Harirod 0-2 De Maiwand Atalan (11/09); a RSSSF e o ogol dão 0-1, que fecha a tabela da RSSSF; a Wikipédia também dá 10 gols sofridos ao Mawjhai Amu (a RSSSF 9, que os jogos confirmam: Oqaban 5-2, Shaheen 4-2 e 2-0 no Abasin); fica a RSSSF.
- autores dos gols de 7 jogo(s) pelas caixas de jogo da Wikipédia (33 gols).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos.
- sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2014 Afghan Premier League, quadro: M. Riza Rizayee, 6); nenhuma 2ª fonte.
- ogol: 19 jogos; 17 placares iguais, 0 diferentes, 0 com o mando trocado, 1 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Tabela da Wikipédia: 5 linhas iguais às da RSSSF, 3 diferentes.
- Caixas de jogo da Wikipédia: 17 placares iguais, 1 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Mawjhai Amu: (3, 1, 0, 2, 6, 9) x (3, 1, 0, 2, 6, 10); tabela RSSSF x Wikipédia, De Maiwand Atalan: (3, 2, 0, 1, 4, 2) x (3, 2, 0, 1, 5, 2); tabela RSSSF x Wikipédia, Toofan Harirod: (3, 1, 1, 1, 4, 3) x (3, 1, 1, 1, 4, 4); 2014-09-11 Toofan Harirod 0-1 De Maiwand Atalan (caixa da Wikipédia 0-2).

### 2015

- Formato: primeira fase (2 grupos de 4, turno único), semifinais em ida e volta, disputa do 3º lugar, final.
- Jogos: RSSSF.
- a tabela da Wikipédia dá 2-1-0 ao Mawjhai Amu e 1-1-2 em 3 jogos ao Oqaban Hindukush no grupo A, e 2 pontos ao Simorgh Alborz (1-0-2) no grupo B (as somas não fecham); a RSSSF dá 1-1-1, 1-1-1 e 3 pontos, que os jogos (os mesmos 18 placares no ogol e nas caixas da Wikipédia) confirmam; fica a RSSSF.
- autores dos gols de 13 jogo(s) pelas caixas de jogo da Wikipédia (34 gols).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos.
- Grupo A: Mawjhai Amu à frente de Oqaban Hindukush com os mesmos 4 pontos (pelo saldo de gols).
- Grupo B: De Maiwand Atalan à frente de Toofan Harirod com os mesmos 4 pontos (pelo saldo de gols).
- sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2015 Afghan Premier League, quadro: Mustafa Afshar, 5); nenhuma 2ª fonte.
- ogol: 18 jogos; 18 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 1 datas diferentes.
- Tabela da Wikipédia: 6 linhas iguais às da RSSSF, 2 diferentes.
- Caixas de jogo da Wikipédia: 18 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Mawjhai Amu: (3, 1, 1, 1, 3, 3) x (3, 2, 1, 0, 3, 3); tabela RSSSF x Wikipédia, Oqaban Hindukush: (3, 1, 1, 1, 2, 3) x (3, 1, 1, 2, 2, 3).

### 2016

- Formato: primeira fase (2 grupos de 4, turno único), semifinais em ida e volta, disputa do 3º lugar, final.
- Jogos: RSSSF.
- grupo A: De Maiwand Atalan, Shaheen Asmayee e Toofan Harirod com 6 pontos; "De Maiwand Atalan second thanks to head-to-head tie-breaker" (RSSSF).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos.
- Grupo A: Shaheen Asmayee à frente de De Maiwand Atalan com os mesmos 6 pontos (pelo saldo de gols).
- Grupo A: De Maiwand Atalan à frente de Toofan Harirod com os mesmos 6 pontos.
- Grupo B: Simorgh Alborz à frente de Oqaban Hindukush com os mesmos 4 pontos (pelo saldo de gols).
- ogol: 6 jogos; 6 placares iguais, 0 diferentes, 0 com o mando trocado, 12 jogos da RSSSF sem par no ogol; 1 datas diferentes.
- Tabela da Wikipédia: 8 linhas iguais às da RSSSF, 0 diferentes.
- Caixas de jogo da Wikipédia: 6 placares iguais, 0 diferentes.

### 2017

- Formato: primeira fase (2 grupos de 4, turno único), semifinais em ida e volta, disputa do 3º lugar, final.
- Jogos: RSSSF.
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos.
- Grupo A: Shaheen Asmayee à frente de De Spin Ghar Bazan com os mesmos 6 pontos (pelos gols pró).
- Grupo A: Oqaban Hindukush à frente de Mawjhai Amu com os mesmos 3 pontos (pelo saldo de gols).
- ogol: 5 jogos; 4 placares iguais, 0 diferentes, 1 com o mando trocado, 13 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Tabela da Wikipédia: 8 linhas iguais às da RSSSF, 0 diferentes.
- Caixas de jogo da Wikipédia: 6 placares iguais, 0 diferentes.

### 2018

- Formato: primeira fase (2 grupos de 4, turno único), semifinais em jogo único, final.
- Jogos: RSSSF.
- sem disputa do 3º lugar: os semifinalistas eliminados ficam em 3º e 4º pela campanha toda (a fase de grupos e a semifinal; D-295: pontos, saldo, gols pró).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos.
- ogol: 15 jogos; 15 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Tabela da Wikipédia: 8 linhas iguais às da RSSSF, 0 diferentes.
- Caixas de jogo da Wikipédia: 15 placares iguais, 0 diferentes.

### 2019

- Formato: primeira fase (2 grupos de 4, turno único), semifinais em jogo único, final.
- Jogos: RSSSF.
- sem disputa do 3º lugar: os semifinalistas eliminados ficam em 3º e 4º pela campanha toda (a fase de grupos e a semifinal; D-295: pontos, saldo, gols pró).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos.
- Grupo 1: Mawjhai Amu à frente de De Maiwand Atalan com 1 ponto cada (pelo saldo de gols).
- ogol: 15 jogos; 14 placares iguais, 0 diferentes, 1 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Tabela da Wikipédia: 8 linhas iguais às da RSSSF, 0 diferentes.

### 2020

- Formato: primeira fase (2 grupos de 4, turno único), semifinais em jogo único, final.
- Jogos: RSSSF.
- a última Afghan Premier League ("discontinued after 2020", RSSSF).
- autores dos gols de 14 jogo(s) pelas caixas de jogo da Wikipédia (42 gols).
- sem disputa do 3º lugar: os semifinalistas eliminados ficam em 3º e 4º pela campanha toda (a fase de grupos e a semifinal; D-295: pontos, saldo, gols pró).
- classificação: campeão e vice pela final, 3º e 4º pela disputa do 3º lugar (ou pela campanha toda), depois os eliminados na fase de grupos (os 3ºs e os 4ºs) pelos pontos, saldo e gols pró da fase; os números são os da fase de grupos.
- Grupo B: De Maiwand Atalan à frente de Oqaban Hindukush com os mesmos 2 pontos (pelo saldo de gols).
- sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2020 Afghan Premier League, quadro: Javid Mirzad e Mostafa Rezaei, 3 cada); nenhuma 2ª fonte.
- ogol: 15 jogos; 15 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Tabela da Wikipédia: 8 linhas iguais às da RSSSF, 0 diferentes.
- Caixas de jogo da Wikipédia: 15 placares iguais, 0 diferentes.

### 2021

- Formato: pontos corridos, 12 clubes (só o campeão, o vice e 5 jogos).
- Jogos: RSSSF.
- primeira Afghanistan Champions League, de 23 de março a 20 de agosto, em Cabul, Balkh e Herat, com 12 clubes de 6 zonas (Atalan Club, Jabal Siraj, Jawanan, Istiqlal, Sorkh Poshan, Esmat Laghmani, Abu Muslim, Mawj Sahel, Aino Mina, Khadim FC, Wahidy, Khurasan FC); a RSSSF só tem 8 jogos (5 com placar) e o campeão (Sorkh Poshan, "aka Red Army"); o vice (Istiqlal) é o da lista da Wikipédia; rebaixados: Jabal Siraj e Jawanan (Laghman); a classificação só tem o campeão e o vice.
- sem placar na RSSSF, fora dos jogos: Istiqlal x Jabal Siraj (2021-03-28).
- sem placar na RSSSF, fora dos jogos: Mawj Sahel x Wahidy (2021-04-04).
- sem placar na RSSSF, fora dos jogos: Maiwand de Helmand x Sorkh Poshan (2021-04-14).

### 2022

- Formato: pontos corridos, 12 clubes, turno único.
- Jogos: RSSSF.
- o Esmat Laghmani de 2021 joga como Maiwand FC ("apparently renamed", RSSSF).
- Mawj Sahel à frente de Maiwand de Helmand com os mesmos 17 pontos (pelo saldo de gols).
- Sorkh Poshan à frente de Istiqlal com os mesmos 12 pontos (pelo saldo de gols).
- ogol: 66 jogos; 66 placares iguais, 0 diferentes, 0 com o mando trocado, 0 jogos da RSSSF sem par no ogol; 0 datas diferentes.
- Tabela da Wikipédia: 12 linhas iguais às da RSSSF, 0 diferentes.
- Caixas de jogo da Wikipédia: 64 placares iguais, 0 diferentes.

### 2024

- Formato: pontos corridos, 12 clubes, turno único.
- Jogos: RSSSF.
- autores dos gols de 30 jogo(s) pelas caixas de jogo da Wikipédia (97 gols).
- Sarsabz Yashlar à frente de Istiqlal com os mesmos 15 pontos (pelo saldo de gols).
- Tabela da Wikipédia: 12 linhas iguais às da RSSSF, 0 diferentes.
- Caixas de jogo da Wikipédia: 66 placares iguais, 0 diferentes.

### 2024/25

- Formato: pontos corridos, 11 clubes, turno único.
- Jogos: RSSSF.
- de 6 de dezembro de 2024 a 7 de janeiro de 2025; o MGM Khadim foi excluído depois da 9ª rodada ("failing to show for their match in round 10") e todos os seus resultados foram anulados (RSSSF: "all their results were annulled"): os 9 jogos dele ficam fora e a tabela tem 11 clubes com 10 jogos cada; o Khadim tinha 9 jogos, 0-4-5, 8-20, 4 pontos; a Wikipédia conta que o Attack Energy acusou o Abu Muslim de combinar o 8-0 contra o Adalat (os dois clubes do mesmo dono), a federação manteve o título e o Attack Energy se dissolveu em janeiro de 2025.
- a matriz de resultados da Wikipédia (de um turno, com cada par numa casa só) dá 1-2 no Jawanan Perozi x Abu Muslim de 30/12 (a RSSSF 2-3) e põe o Adalat 2-3 Khurasan de 07/01 na casa do Khurasan; a tabela da Wikipédia é igual à da RSSSF, que fecha com os jogos da RSSSF; fica a RSSSF.
- 9 jogos anulados fora dos jogos: 2024-12-07 Khadim 1-3 Abu Muslim; 2024-12-09 Sorkh Poshan 0-0 Khadim; 2024-12-12 Khadim 0-3 Mawj Sahel; 2024-12-15 Istiqlal 3-3 Khadim; 2024-12-19 Khadim 0-1 Khurasan; 2024-12-22 Sarsabz Yashlar 1-1 Khadim; 2024-12-26 Khadim 2-2 Toofan Herat; 2024-12-29 Khadim 1-2 Aino Mina; 2025-01-01 Khadim 0-5 Adalat.
- Abu Muslim à frente de Attack Energy com os mesmos 28 pontos (pelo saldo de gols).
- Toofan Herat à frente de Khurasan com os mesmos 12 pontos (pelo saldo de gols).
- Aino Mina à frente de Jawanan Perozi com os mesmos 8 pontos (pelo saldo de gols).
- sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2024–25 Afghanistan Champions League, quadro: Farhad Alizada, Sorkh Poshan, 18); nenhuma 2ª fonte.
- Tabela da Wikipédia: 11 linhas iguais às da RSSSF, 0 diferentes.
- Matriz de resultados da Wikipédia: 52 de 54 casas iguais.
- Diferenças: 2024-12-30 Jawanan Perozi 2-3 Abu Muslim (matriz da Wikipédia 1-2); 2025-01-07 Adalat 2-3 Khurasan (matriz da Wikipédia 3-2).

### 2025

- Formato: pontos corridos, 10 clubes, turno único.
- Jogos: RSSSF.
- todos os jogos em Cabul, de 22 de novembro a 18 de dezembro de 2025 (a "2025–26" da Wikipédia); "Arman FC were admitted for unknown reasons, whereas three clubs which had qualified to enter did not: Attack Energy FC (Herat), Mawj Sahel (Takhar) and promoted side Piruzi (Kunduz)" (RSSSF).
- a tabela da Wikipédia dá 10-11 de gols ao Khurasan (a RSSSF 9-10, que os 9 jogos da RSSSF confirmam); fica a RSSSF.
- Istiqlal à frente de Sarsabz Yashlar com os mesmos 8 pontos (pelo confronto direto, RSSSF: "[3-1]" e "[1-3]").
- sem artilheiro (não há duas fontes que se conferem, D-75): só a Wikipédia (2025 Afghanistan Champions League, quadro: Farhad Alizada, Abu Muslim, 9); nenhuma 2ª fonte.
- Tabela da Wikipédia: 9 linhas iguais às da RSSSF, 1 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Khurasan: (9, 3, 3, 3, 9, 10) x (9, 3, 3, 3, 10, 11).

### 2026

- Formato: pontos corridos, 10 clubes, dois turnos.
- Jogos: RSSSF.
- dois turnos, de 10 de setembro a 16 de novembro, no estádio da federação, em Cabul; o Sarrafan joga como Toofan Herat ("Sarrafan were renamed Toofan Herat", RSSSF).
- Arman de Cabul à frente de Ariana Khost com os mesmos 25 pontos (o confronto direto empatado, RSSSF: "[2 1 0 1 3-3 3]" para os dois, e à frente pelo saldo de gols).
