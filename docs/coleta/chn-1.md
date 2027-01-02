# Campeonato Chinês (1ª divisão) — coleta de dados

Gerado por `python coleta/chn-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/chn-1/pacote/`.

**Edições:** 67, de 1951 a 2026 (escopo aprovado pelo Guilherme em 16/12/2026, opção C, em duas partes). Parte 1:
a era profissional, de 1994 a 2026 (Jia-A League até 2003, Chinese Super League de 2004 em diante), pontos corridos em
turno e returno (vitória valendo 2 pontos em 1994), 2020 e 2021 (covid) com duas fases. Parte 2: as eras amadora e
semiprofissional, de 1951 a 1993 (`historico.py`): torneios em fases de 1951 a 1977 (grupos em cidades-sede, grupo final
e grupos de colocação), liga de 1978 em diante, com seleções de região e de província, unidades do exército, institutos
de esporte e a seleção B; anos sem campeonato não entram. Campeão: a lista da RSSSF (`chinachamp.html`); vice: a lista de
campeões da Wikipédia (1951 a 1986) ou o 2º da classificação. Sem campeão: 1966 e 1976 (não terminados), 1983 (Jogos
Nacionais: só os vencedores dos grupos norte e sul) e 2003 (título do Shanghai Shenhua cassado em 2013 por manipulação de
resultados). Títulos: Liaoning Whowin 8, Dalian Shide 8, Guangzhou FC 8, Beijing Guoan 6, Bayi 5, Shandong Taishan 5, Shanghai Port 4, Shanghai Shenhua 3, North East China 2, Tianjin Jinmen Tiger 2, Central Sports Institute 1, Beijing Youth B 1, Beijing Youth 1, Beijing Sports Institute 1, Yanbian Funde 1, Guangdong Hongyuan 1, China B 1, Shenzhen FC 1, Changchun Yatai 1, Jiangsu FC 1, Wuhan Three Towns 1, Dalian Yingbo 1.

**Fora do pacote:** a copa (FA Cup), a supercopa, a 2ª e a 3ª divisão (Jia-B, China League One e Two), a repescagem e o
jogo das estrelas (2006).

**Fontes:** ogol (competição "china-super-league", id 117: jogos de todas as temporadas menos 2002 e 2003; 1998 e 1999
sem as datas; `data/coleta/chn-1/ogol/` e `data/cache/ogol-chn-1/`); RSSSF (`data/coleta/chn-1/rsssf/`, pasta
`tablesc/`: uma página por temporada de 1990 a 2025, com a tabela e, menos em 2011 e 2025, os jogos, com os autores dos
gols de 2001 a 2010; `chinahist.html`, as tabelas de 1951 a 1989, com poucos jogos); Wikipédia em inglês (lista de campeões, artigos das temporadas com a tabela e, em várias, a matriz
de resultados, e os artigos dos clubes, em `data/coleta/chn-1/wikipedia/`). Pendências de fonte de 25/12/2026:
transfermarkt (rodadas, `baixar_tm_gols.py`, `data/coleta/chn-1/transfermarkt/` e `data/cache/tm-chn-1/`): os autores
dos gols de 3592 jogos de 1994 a 2026 (só onde o placar parcial sobe um gol por vez e termina no placar do pacote; de
1994 a 2001 o transfermarkt tem poucos lances; de 2002 a 2005 não tem os jogos); nome chinês na ordem chinesa
(`nomes_tm.py`); os placares conferem com os do pacote em todos os jogos casados, menos 2 (1999, Tianjin 4-1 Yanbian, e
2001, Guangzhou City 2-0 Bayi: fica o placar da RSSSF, que fecha a tabela);
zuqiuziliao.cn (中文足球资料大全, pelo Web Archive; `baixar_zuqiuziliao.py`, `ler_zuqiuziliao.py`,
`data/cache/zuqiuziliao-chn-1/`): os 1151 jogos de 1951 a 1988 dos quadros de resultados que fecham time a time com
uma tabela da RSSSF (turno único em sede: sem mando nem data; os resultados levados de uma fase para a outra entram uma
vez só).

**Clubes:** 133, todos da China. Nome atual (ou o último), na grafia da Wikipédia em inglês; de 1951 a 1993, os times
sem clube herdeiro com o nome da RSSSF (as seleções de província, as unidades do exército, os institutos, os times B e
de juventude). O time de antes de 1994 só é o clube de hoje quando o artigo dele tem o nome naquela época (Liaoning,
Tianjin, Shandong, Hubei, Jilin, Sichuan, Guangdong, Guangzhou, Dalian, Jiangsu, Shanghai, Beijing, Henan, August
1st/Army = Bayi); o Beijing Youth (campeão de 1963) é outro clube, à parte do Beijing Guoan (decisões do Guilherme de
24/12/2026). Homônimos com a cidade: Air Force de Beijing e Navy de Beijing. Os nomes de patrocínio
mudam quase todo ano; a identidade segue a regra D-29 a, pelos artigos dos clubes e pelo código do clube no ogol (motivos
no `coleta/chn-1/clubes_chn.py`): mudança de cidade é o mesmo clube (Beijing Chengfeng = Shanghai Pudong/International =
Xi'an e Shaanxi Chanba = Guizhou e Beijing Renhe; Guangzhou City = Shenyang Ginde = Changsha Ginde = Guangzhou R&F;
Chongqing Liangjiang Athletic = Wuhan Qianwei = Chongqing Lifan...); separados: Dalian Shide ≠ Dalian Professional ≠
Dalian Yingbo, Guangzhou FC ≠ Guangzhou City ≠ Guangzhou Matsunichi, Qingdao Hainiu ≠ Qingdao FC ≠ Qingdao West Coast.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado e o de campo na observação (2008: o Wuhan Guanggu,
excluído, com todos os jogos dados por 0-3; os que não foram jogados ficam sem data); jogo abandonado sem placar dado fica
de fora. Jogos: do ogol, com a RSSSF completando os que faltam; 2002 e 2003 (o ogol não tem) e 2020 e 2021 (o ogol não
separa as fases) pela RSSSF; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde a RSSSF e a matriz da
Wikipédia dão o mesmo placar e o ogol outro, fica o das duas; onde o ogol discorda de uma delas só, fica o placar que fecha
a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte, falta (1998 e 1999, com o mesmo placar) ou
põe um clube em dois jogos no dia; os autores e o público da RSSSF entram também nos jogos do ogol (mesmo placar).
Correções com prova em `coleta/chn-1/explicacoes.py`: mando, data e placar do ogol contra duas fontes (RSSSF,
transfermarkt, Soccerway; revisão de 16/12/2026). Hora: a de Pequim, passada da hora de Brasília do ogol (com o horário
de verão); vazia de 1994 a 1999, em 2005 e onde o ogol tem a hora padrão. Classificação: a tabela final da RSSSF (a da
Wikipédia em 2026, com as punições do início da temporada), com o campeão em cima; 2020 pelas disputas de colocação;
2021 pelas tabelas da segunda fase; empatados pelo confronto direto (2014). Rebaixado: o marcado na tabela ("Relegated",
"Demoted"; 2026 pela Wikipédia) e as quedas que a tabela final não marca (2000, 2003, 2021); quem caiu em campo e ficou na
liga pela desistência, dissolução ou exclusão de outro fica com a marca e a nota (D-319; 1992, o Guangdong Hongyuan,
anfitrião do torneio de 1993, fica sem a marca). Na observação de cada linha: o motivo das punições, as saídas da liga
(desfeito, fundido, excluído), os resultados cassados pela CFA em 2013 (D-157 A) e a cidade de cada época (D-29 a 1).
Artilheiro: a lista publicada onde duas fontes se conferem e a soma erra (2001, 2002, 2005, 2009; D-75 A); nas outras, a
soma dos gols com autor quando ao menos 95% dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (em 2020 e 2021, as dos grupos da primeira fase); a
tabela da RSSSF contra a da Wikipédia; os placares do ogol contra os da RSSSF e os que ficam contra a matriz da
Wikipédia.

**Edições sem jogos:** 19 (1957, 1958, 1964, 1965, 1966, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1989, 1990, 1991, 1992) (de 1951 a 1992 a RSSSF quase só tem as tabelas: entram a
classificação e as tabelas dos grupos; pontos com meio ponto de bônus, 1988, ficam vazios, com o valor na observação).
Os quadros do zuqiuziliao de ida e volta (1978, 1989, 1991, 1992) fecham com a tabela da RSSSF, mas não dizem o mando:
ficam fora. 1963: o 11º e o 12º (Shanghai e Bayi, sem ordem entre os dois) entram sem os números.

**D-228 (25/12/2026):** jogo com intervalo de datas na página fica sem data, com "data entre X e Y (a página dá só o
intervalo)" na observação. Nas páginas da RSSSF de 1990 a 2025, nenhum jogo da liga tem cabeçalho de vários dias (os que
há são da copa e da 2ª divisão, fora do pacote), e o ogol e o transfermarkt dão o dia de cada jogo; a nota vai nos 1167
jogos sem data dos torneios em sede de 1951 a 1988 (RSSSF e zuqiuziliao: "Held in Shanghai, February 25-March 5").

**Resumo:** 8099 jogos, 15957 gols com autor; sem cartões (nenhuma fonte acessível os tem; o transfermarkt só mostra os
vermelhos).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1951 | 8 | 28 | 136 | 0 | zuqiuziliao | North East China | East China |
| 1953 | 8 | 15 | 62 | 0 | RSSSF e zuqiuziliao | Bayi | East China |
| 1954 | 5 | 10 | 39 | 0 | zuqiuziliao | North East China | South Central China |
| 1955 | 11 | 4 | 7 | 0 | RSSSF | Central Sports Institute | Dalian Shipyards |
| 1956 | 10 | 29 | 79 | 0 | RSSSF e zuqiuziliao | Beijing Youth B | Shanghai Sports Institute |
| 1957 | 12 | 0 | 0 | 0 | nenhuma | Beijing Guoan | Tianjin Jinmen Tiger |
| 1958 | 12 | 0 | 0 | 0 | nenhuma | Beijing Guoan | Shenyang |
| 1960 | 24 | 162 | 423 | 0 | zuqiuziliao | Tianjin Jinmen Tiger | Liaoning Whowin |
| 1961 | 32 | 45 | 116 | 0 | zuqiuziliao | Shanghai Shenhua | Bayi |
| 1962 | 29 | 174 | 425 | 0 | zuqiuziliao | Shanghai Shenhua | Bayi |
| 1963 | 42 | 247 | 537 | 0 | zuqiuziliao | Beijing Youth | Liaoning Whowin |
| 1964 | 12 | 0 | 0 | 0 | nenhuma | Beijing Sports Institute | Shanghai Shenhua |
| 1965 | 12 | 0 | 0 | 0 | nenhuma | Yanbian Funde | Bayi |
| 1966 | 10 | 0 | 0 | 0 | nenhuma | — | — |
| 1973 | 41 | 21 | 60 | 0 | zuqiuziliao | Beijing Guoan | Shanghai Shenhua |
| 1974 | 45 | 78 | 243 | 0 | zuqiuziliao | Bayi | Tianjin Jinmen Tiger |
| 1976 | 36 | 109 | 277 | 0 | zuqiuziliao | — | — |
| 1977 | 40 | 215 | 531 | 0 | zuqiuziliao | Bayi | Beijing Guoan |
| 1978 | 16 | 0 | 0 | 0 | nenhuma | Liaoning Whowin | Bayi |
| 1979 | 16 | 0 | 0 | 0 | nenhuma | Guangdong Hongyuan | Liaoning Whowin |
| 1980 | 16 | 0 | 0 | 0 | nenhuma | Tianjin Jinmen Tiger | Liaoning Whowin |
| 1981 | 16 | 0 | 0 | 0 | nenhuma | Bayi | Shandong Taishan |
| 1982 | 16 | 0 | 0 | 0 | nenhuma | Beijing Guoan | Shandong Taishan |
| 1983 |  | 0 | 0 | 0 | nenhuma | — | — |
| 1984 | 16 | 0 | 0 | 0 | nenhuma | Beijing Guoan | Tianjin Jinmen Tiger |
| 1985 | 16 | 0 | 0 | 0 | nenhuma | Liaoning Whowin | Bayi |
| 1986 | 15 | 0 | 0 | 0 | nenhuma | Bayi | Wuhan Optics Valley |
| 1987 | 8 | 0 | 0 | 0 | nenhuma | Liaoning Whowin | Tianjin Jinmen Tiger |
| 1988 | 21 | 30 | 69 | 0 | zuqiuziliao | Liaoning Whowin | China B |
| 1989 | 8 | 0 | 0 | 0 | nenhuma | China B | Liaoning Whowin |
| 1990 | 8 | 0 | 0 | 0 | nenhuma | Liaoning Whowin | Bayi |
| 1991 | 8 | 0 | 0 | 0 | nenhuma | Liaoning Whowin | Shanghai Shenhua |
| 1992 | 8 | 0 | 0 | 0 | nenhuma | Liaoning Whowin | Guangzhou FC |
| 1993 | 8 | 40 | 104 | 0 | RSSSF | Liaoning Whowin | Guangdong Hongyuan |
| 1994 | 12 | 132 | 354 | 87 | ogol | Dalian Shide | Guangzhou FC |
| 1995 | 12 | 132 | 337 | 51 | ogol | Shanghai Shenhua | Beijing Guoan |
| 1996 | 12 | 132 | 292 | 52 | ogol | Dalian Shide | Shanghai Shenhua |
| 1997 | 12 | 132 | 303 | 58 | ogol | Dalian Shide | Shanghai Shenhua |
| 1998 | 14 | 182 | 437 | 66 | ogol | Dalian Shide | Shanghai Shenhua |
| 1999 | 14 | 182 | 428 | 51 | ogol | Shandong Taishan | Liaoning Whowin |
| 2000 | 14 | 182 | 445 | 61 | ogol | Dalian Shide | Shanghai Shenhua |
| 2001 | 14 | 182 | 474 | 459 | ogol | Dalian Shide | Shanghai Shenhua |
| 2002 | 15 | 210 | 549 | 538 | RSSSF | Dalian Shide | Shenzhen FC |
| 2003 | 15 | 210 | 546 | 546 | RSSSF | — | — |
| 2004 | 12 | 132 | 363 | 353 | ogol | Shenzhen FC | Shandong Taishan |
| 2005 | 14 | 182 | 466 | 466 | ogol | Dalian Shide | Shanghai Shenhua |
| 2006 | 15 | 210 | 496 | 496 | ogol | Shandong Taishan | Shanghai Shenhua |
| 2007 | 15 | 210 | 468 | 468 | ogol | Changchun Yatai | Beijing Guoan |
| 2008 | 16 | 240 | 609 | 513 | ogol | Shandong Taishan | Shanghai Shenhua |
| 2009 | 16 | 240 | 536 | 536 | ogol | Beijing Guoan | Changchun Yatai |
| 2010 | 16 | 240 | 581 | 581 | ogol | Shandong Taishan | Tianjin Jinmen Tiger |
| 2011 | 16 | 240 | 564 | 558 | ogol | Guangzhou FC | Beijing Guoan |
| 2012 | 16 | 240 | 630 | 626 | ogol | Guangzhou FC | Jiangsu FC |
| 2013 | 16 | 240 | 632 | 626 | ogol | Guangzhou FC | Shandong Taishan |
| 2014 | 16 | 240 | 659 | 656 | ogol | Guangzhou FC | Beijing Guoan |
| 2015 | 16 | 240 | 672 | 672 | ogol | Guangzhou FC | Shanghai Port |
| 2016 | 16 | 240 | 640 | 640 | ogol | Guangzhou FC | Jiangsu FC |
| 2017 | 16 | 240 | 732 | 732 | ogol | Guangzhou FC | Shanghai Port |
| 2018 | 16 | 240 | 768 | 768 | ogol | Shanghai Port | Guangzhou FC |
| 2019 | 16 | 240 | 741 | 741 | ogol | Guangzhou FC | Beijing Guoan |
| 2020 | 16 | 160 | 451 | 321 | RSSSF | Jiangsu FC | Guangzhou FC |
| 2021 | 16 | 176 | 447 | 447 | RSSSF | Shandong Taishan | Shanghai Port |
| 2022 | 18 | 306 | 875 | 848 | ogol | Wuhan Three Towns | Shandong Taishan |
| 2023 | 16 | 240 | 666 | 657 | ogol | Shanghai Port | Shandong Taishan |
| 2024 | 16 | 240 | 750 | 750 | ogol | Shanghai Port | Shanghai Shenhua |
| 2025 | 16 | 240 | 771 | 771 | ogol | Shanghai Port | Shanghai Shenhua |
| 2026 | 16 | 240 | 762 | 762 | ogol | Dalian Yingbo | Chengdu Rongcheng |

## Conferência e observações, edição a edição

### 1951

- Formato: pontos corridos, 8 clubes (jogos em parte).
- Jogos: zuqiuziliao.
- times de região e de indústria (Nordeste, Leste, Norte, Centro-Sul, Noroeste, Sudoeste, Exército e Ferrovias), em Tianjin, num turno só.
- 28 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 1 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1953

- Formato: torneio em fases, 8 clubes (jogos em parte).
- Jogos: RSSSF e zuqiuziliao.
- dois grupos de 4 em Xangai e a final (Exército 2-0 Nordeste); sem tabela de colocação: o campeão é o da lista de campeões da Wikipédia e o vice (East China) e o 3º (North East China) os do zuqiuziliao 1953a, pela decisão D-249 (a RSSSF e a lista en dão o North East China vice).
- 12 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 2 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1954

- Formato: pontos corridos, 5 clubes (jogos em parte).
- Jogos: zuqiuziliao.
- 10 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 1 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1955

- Formato: pontos corridos, 11 clubes (jogos em parte).
- Jogos: RSSSF.
- o Central Sports Institute e o Dalian Shipyards terminaram empatados e decidiram o título em jogo extra (1-1 e, na repetição, 2-0).

### 1956

- Formato: torneio em fases, 10 clubes (jogos em parte).
- Jogos: RSSSF e zuqiuziliao.
- dois grupos de 5 em Xi'an e jogos de colocação; a classificação é a "Final Placings" da RSSSF (só a ordem).
- 20 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 2 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1957

- Formato: pontos corridos, 12 clubes (só a tabela).
- Jogos: nenhuma.
- pontos 3-2-1: vitória 3, empate 2, derrota 1 (RSSSF chinahist: "NB: 3-2-1 points system"); a ordem é pela média de pontos por jogo (RSSSF: "Beijing and August 1st only played second round. Positions decided on points average").

### 1958

- Formato: pontos corridos, 12 clubes (só a tabela).
- Jogos: nenhuma.
- pontos 3-2-1: vitória 3, empate 2, derrota 1 (RSSSF chinahist: "NB: 3-2-1 points system").
- Bayi ("August 1st") jogou sem concorrer à colocação e fica fora da classificação.

### 1960

- Formato: torneio em fases, 24 clubes (jogos em parte).
- Jogos: zuqiuziliao.
- Beijing Sports Institute ("Beijing Sports I.") jogou sem concorrer à colocação e fica fora da classificação.
- 162 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 6 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1961

- Formato: torneio em fases, 32 clubes (jogos em parte).
- Jogos: zuqiuziliao.
- torneios em Changchun, Changsha e Xangai e o grupo final em Pequim e Tianjin (9 times); a classificação é a do grupo final e, abaixo, os 19 dos torneios de cidade (D-310, D-263): primeiro os eliminados no grupo do título de cada torneio, depois os do grupo de consolação; dentro de cada torneio, a posição da página; entre os torneios, os pontos por jogo da campanha toda (os grupos têm tamanhos diferentes), depois o saldo e os gols pró por jogo (ordem calculada: a página dá só a posição dentro de cada torneio); não havia 2ª divisão (RSSSF chinahist: "Division 2: Not played"), sem rebaixados; o Beijing Sports Institute B (seleção B) e o Hunan (anfitrião) jogaram sem concorrer à colocação ("did not play for position") e o Locomotive e o Shandong desistiram: ficam fora da classificação.
- 45 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 2 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1962

- Formato: torneio em fases, 29 clubes (jogos em parte).
- Jogos: zuqiuziliao.
- Beijing Sports Institute ("Beijing Sports Inst.") jogou sem concorrer à colocação e fica fora da classificação.
- 174 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 5 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1963

- Formato: torneio em fases, 42 clubes (jogos em parte).
- Jogos: zuqiuziliao.
- Beijing Sports Institute ("Beijing Sports Inst.") jogou sem concorrer à colocação e fica fora da classificação.
- 247 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 11 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1964

- Formato: pontos corridos, 12 clubes (só a tabela).
- Jogos: nenhuma.

### 1965

- Formato: pontos corridos, 12 clubes (só a tabela).
- Jogos: nenhuma.
- Beijing Sports Institute ("Beijing Sports I.") jogou sem concorrer à colocação e fica fora da classificação.
- Shanghai Shenhua ("Shanghai") jogou sem concorrer à colocação e fica fora da classificação.

### 1966

- Formato: pontos corridos, 10 clubes (só a tabela).
- Jogos: nenhuma.
- campeonato parado na primeira fase pela Revolução Cultural: a classificação é a tabela no momento da suspensão.
- sem campeão: campeonato parado na primeira fase pela Revolução Cultural (RSSSF: "not completed"; "tournament suspended during First Round because of Cultural Revolution").

### 1973

- Formato: torneio em fases, 41 clubes (jogos em parte).
- Jogos: zuqiuziliao.
- China national team ("National Team") jogou sem concorrer à colocação e fica fora da classificação.
- Bayi ("Army") jogou sem concorrer à colocação e fica fora da classificação.
- 21 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 1 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1974

- Formato: torneio em fases, 45 clubes (jogos em parte).
- Jogos: zuqiuziliao.
- 78 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 1 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1976

- Formato: torneio em fases, 36 clubes (jogos em parte).
- Jogos: zuqiuziliao.
- campeonato não terminado: só a primeira fase (quatro grupos), sem classificação.
- sem campeão: campeonato não terminado (RSSSF: "not finished"; só a primeira fase).
- 109 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 3 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1977

- Formato: torneio em fases, 40 clubes (jogos em parte).
- Jogos: zuqiuziliao.
- 215 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 11 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1978

- Formato: pontos corridos, 16 clubes (só a tabela).
- Jogos: nenhuma.

### 1979

- Formato: pontos corridos, 16 clubes (só a tabela).
- Jogos: nenhuma.

### 1980

- Formato: pontos corridos, 16 clubes (só a tabela).
- Jogos: nenhuma.

### 1981

- Formato: pontos corridos, 16 clubes (só a tabela).
- Jogos: nenhuma.

### 1982

- Formato: pontos corridos, 16 clubes (só a tabela).
- Jogos: nenhuma.
- todos os jogos decididos na prorrogação ou nos pênaltis; os gols pró e contra da tabela são só os dos 90 minutos (RSSSF chinahist: "All matches decided after extra time or penalties", "Goals for and against only for 90 minutes").

### 1983

- Formato: torneio em fases, 0 clubes (só a tabela).
- Jogos: nenhuma.
- sem campeão nacional (Jogos Nacionais): grupo norte (Tianjin) e grupo sul (Guangdong), sem classificação.
- sem campeão: sem campeão nacional por causa dos Jogos Nacionais: Tianjin venceu o grupo norte e Guangdong o grupo sul (RSSSF: "No Overall Champion because of National Games").

### 1984

- Formato: pontos corridos, 16 clubes (só a tabela).
- Jogos: nenhuma.

### 1985

- Formato: pontos corridos, 16 clubes (só a tabela).
- Jogos: nenhuma.

### 1986

- Formato: pontos corridos, 15 clubes (só a tabela).
- Jogos: nenhuma.

### 1987

- Formato: pontos corridos, 8 clubes (só a tabela).
- Jogos: nenhuma.
- a 1ª divisão dividida em Jia A e Jia B: o pacote tem a Jia A (o campeão sai dela).

### 1988

- Formato: torneio em fases, 21 clubes (jogos em parte).
- Jogos: zuqiuziliao.
- primeira fase com os 20 times da Jia A e da Jia B de 1987 e a China B; os 12 primeiros em dois grupos de 6; a classificação é a agregada da RSSSF (12 primeiros) e a ordem do 13º ao 21º.
- 30 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 2 tabela(s) da RSSSF; torneio em sede, sem mando nem data.

### 1989

- Formato: pontos corridos, 8 clubes (só a tabela).
- Jogos: nenhuma.
- a 1ª divisão dividida em Jia A e Jia B: o pacote tem a Jia A (a China B, a seleção B, campeã).

### 1990

- Formato: pontos corridos, 8 clubes (só a tabela).
- Jogos: nenhuma.

### 1991

- Formato: pontos corridos, 8 clubes (só a tabela).
- Jogos: nenhuma.

### 1992

- Formato: pontos corridos, 8 clubes (só a tabela).
- Jogos: nenhuma.

### 1993

- Formato: torneio em fases, 8 clubes (jogos em parte).
- Jogos: RSSSF.
- campeonato profissional experimental na província de Guangdong (de 31/12/1992 a 28/02/1993; RSSSF china93): dois grupos de 4 e a segunda fase com o grupo do título e o de consolação; o empate era decidido nos pênaltis.

### 1994

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- primeira temporada profissional (Jia-A); vitória valia 2 pontos.
- autores dos gols de 23 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 132 placares iguais, 0 diferentes.
- transfermarkt: 132 placares iguais, 0 diferentes.

### 1995

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- autores dos gols de 20 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 132 placares iguais, 0 diferentes.
- transfermarkt: 132 placares iguais, 0 diferentes.

### 1996

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- Shenzhen FC x Shanghai Shenhua (1996-09-08): corrigido: data do ogol (1996-09-08) errada: a RSSSF (china96) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1995) dão 10/09/1996 (CHN1-009).
- autores dos gols de 19 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 132 placares iguais, 0 diferentes.
- transfermarkt: 132 placares iguais, 0 diferentes.

### 1997

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- a tabela da RSSSF conta o Yanbian Funde 3-1 Bayi (Yanbian 23-23, Bayi 22-34); fica o 2-0 do ogol, do transfermarkt e da tabela da Wikipédia zh, e a classificação usa os gols dela (Yanbian 22-22, Bayi 21-33; CHN1-011).
- Yanbian Funde x Bayi (1997-11-30): corrigido: fica o 2-0 do ogol: o transfermarkt (gesamtspielplan CSL 1996, 30/11/1997 Yanbian 2:0 Bayi) e a tabela de 1997 da Wikipédia zh (中国足球甲级A组联赛: Yanbian 22-22, Bayi 21-33) fecham com ele; a RSSSF (china97) dá 3-1, e a tabela dela conta o 3-1 (CHN1-011).
- 11 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 18 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 130 placares iguais, 1 diferentes.
- transfermarkt: 131 placares iguais, 0 diferentes.
- Diferenças: 1997-11-30 Yanbian Funde 2-0 Bayi (RSSSF 3-1).

### 1998

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- 182 data(s) da RSSSF (o ogol não tem as datas da temporada).
- autores dos gols de 21 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 182 placares iguais, 0 diferentes.
- transfermarkt: 181 placares iguais, 0 diferentes.

### 1999

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Wuhan Optics Valley x Shandong Taishan (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 04/07/1999, e a RSSSF (china99) dá a rodada 13 na mesma data (CHN1-014).
- Liaoning Whowin x Dalian Shide (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014).
- Tianjin Jinmen Tiger x Shanghai Shenhua (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014).
- Beijing Guoan x Shenzhen FC (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014).
- Yanbian Funde x Guangzhou Matsunichi (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014).
- Sichuan First City x Guangzhou City (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014).
- Shandong Taishan x Qingdao Hainiu (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014).
- Wuhan Optics Valley x Chongqing Liangjiang Athletic (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014).
- Chongqing Liangjiang Athletic x Shandong Taishan (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 29/08/1999, e a RSSSF (china99) dá a rodada 20 na mesma data (CHN1-014); o placar fica 0-0 (ogol, RSSSF rodada 20 e transfermarkt, rodada 20: Vanguard Huandao 0:0 Shandong Luneng); o Chongqing 0-1 Shandong da rodada 13 da RSSSF é o Wuhan 0-1 Shandong (o transfermarkt dá Wuhan Hongtao 0:1 Shandong em 04/07/1999).
- Shandong Taishan x Wuhan Optics Valley (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 05/12/1999, e a RSSSF (china99) dá a rodada 26 na mesma data (CHN1-014).
- Tianjin Jinmen Tiger x Yanbian Funde: placar da RSSSF (o ogol dá 4-0).
- 172 data(s) da RSSSF (o ogol não tem as datas da temporada).
- autores dos gols de 19 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 173 placares iguais, 0 diferentes.
- transfermarkt: 181 placares iguais, 1 diferentes.
- Diferenças: 1999-07-29 Tianjin Jinmen Tiger 4-1 Yanbian Funde (transfermarkt 4-0).

### 2000

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- autores dos gols de 24 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 182 placares iguais, 0 diferentes.
- transfermarkt: 182 placares iguais, 0 diferentes.

### 2001

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Guangzhou City x Bayi: placar da RSSSF (o ogol dá 2-1).
- RSSSF: 180 placares iguais, 0 diferentes.
- transfermarkt: 181 placares iguais, 1 diferentes.
- Diferenças: 2001-03-25 Guangzhou City 2-0 Bayi (transfermarkt 2-1).
- Artilheiro: Hao Haidong (Dalian Shide), 16.

### 2002

- Formato: pontos corridos, 15 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (o ogol não tem os jogos da temporada).
- autores: 2 jogador(es) com 2 grafias no mesmo clube (apóstrofo, acento ou espaço) ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols não mudam).
- Artilheiro: Li Jinyu (Liaoning Whowin), 16.

### 2003

- Formato: pontos corridos, 15 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (o ogol não tem os jogos da temporada).
- sem campeão: título do Shanghai Shenhua cassado em fevereiro de 2013 por manipulação de resultados (RSSSF: "the 2003 title won by Shanghai Shenhua was revoked in February 2013 for match fixing"; a federação não deu o título a outro clube).
- autores: 1 jogador(es) com 2 grafias no mesmo clube (apóstrofo, acento ou espaço) ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols não mudam).
- Artilheiro: Ayew (Guangzhou City), 14; Martinez (Shanghai Shenhua), 14; Li Yi (Shenzhen FC), 14.

### 2004

- Formato: pontos corridos, 12 clubes.
- Jogos: ogol.
- 6 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- Dalian Shide: -6 ponto(s) na tabela (RSSSF; punição por sair de campo em protesto contra a arbitragem (Wikipédia en 2004: "deducted 6 points for walking off to protest the refereeing")).
- Beijing Guoan: -3 ponto(s) na tabela (RSSSF; punição por sair de campo em protesto contra a arbitragem (Wikipédia en 2004: "deducted 3 points for walking off to protest the refereeing")).
- RSSSF: 129 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Dalian Shide: 22 10-6-6 33-26 x 22 10-6-6 33-29.
- Artilheiro: Ayew (Beijing Chengfeng), 17.

### 2005

- Formato: pontos corridos, 14 clubes.
- Jogos: ogol.
- Beijing Chengfeng x Wuhan Optics Valley (2005-04-30): corrigido: mando invertido no ogol (Beijing Chengfeng x Wuhan Optics Valley): a RSSSF (china05, rodada 6: Wuhan Huanghelou 3-2 Shanghai International) dá o Wuhan em casa, e o returno (31/08) o Soccerway confirma com o Shanghai International em casa (CHN1-008).
- Sichuan First City x Beijing Chengfeng (2005-05-14): corrigido: mando invertido no ogol (Sichuan First City x Beijing Chengfeng): a RSSSF (china05, rodada 9: Shanghai International 1-1 Sichuan Guancheng) dá o Shanghai International em casa; o ogol põe o Sichuan em casa nos dois jogos do par, e o returno (17/09, Sichuan 1-3) o Soccerway confirma com o Sichuan em casa (CHN1-008).
- Wuhan Optics Valley x Beijing Chengfeng (2005-08-31): corrigido: mando invertido no ogol (Wuhan Optics Valley x Beijing Chengfeng): a RSSSF (china05, rodada 19: Shanghai International 0-0 Wuhan) e o Soccerway (31/08/2005 Beijing Renhe 0-0 Wuhan FC) dão o Shanghai International em casa (CHN1-008).
- Shenzhen FC x Dalian Shide (2005-09-11): corrigido: data do ogol (2005-09-11) errada: a RSSSF (china05, rodada 21) e o Soccerway (Round 21, 09/09/2005) dão 09/09/2005 (CHN1-009).
- 4 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- RSSSF: 182 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia, Qingdao Hainiu: 26 9-7-10 26-31 x 26 8-8-10 25-31; tabela RSSSF x Wikipédia, Guangzhou City: 26 4-6-16 19-43 x 26 4-7-15 19-43.
- Artilheiro: Jelic (Beijing Guoan), 21.

### 2006

- Formato: pontos corridos, 15 clubes.
- Jogos: ogol.
- autores dos gols de 1 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 210 placares iguais, 0 diferentes.
- transfermarkt: 210 placares iguais, 0 diferentes.
- Artilheiro: Li Jinyu (Shandong Taishan), 26.

### 2007

- Formato: pontos corridos, 15 clubes.
- Jogos: ogol.
- Zhejiang FC x Guangzhou City (2007-03-11): corrigido: mando invertido no ogol (Zhejiang FC x Guangzhou City): a RSSSF (china07, rodada 2: Changsha Ginde 3-2 Zhejiang) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Changsha Ginde em casa (CHN1-008).
- Shandong Taishan x Shanghai Shenhua (2007-03-11): corrigido: mando invertido no ogol (Shandong Taishan x Shanghai Shenhua): a RSSSF (china07, rodada 2: Shanghai Shenhua 1-0 Shandong Luneng) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Shenhua em casa (CHN1-008).
- Dalian Shide x Zhejiang FC (2007-04-11): corrigido: mando invertido no ogol (Dalian Shide x Zhejiang FC): a RSSSF (china07, rodada 28 [Nov 4]: Zhejiang 1-1 Dalian) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Zhejiang em casa em 04/11/2007; o ogol troca o dia e o mês (11/04) (CHN1-008).
- Zhejiang FC x Dalian Shide (2007-06-16): corrigido: mando invertido no ogol (Zhejiang FC x Dalian Shide): a RSSSF (china07, rodada 13: Dalian Shide 1-3 Zhejiang) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Dalian em casa (CHN1-008).
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 1 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- autores: 1 jogador(es) com 2 grafias no mesmo clube (apóstrofo, acento ou espaço) ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols não mudam).
- RSSSF: 210 placares iguais, 0 diferentes.
- transfermarkt: 210 placares iguais, 0 diferentes.
- Artilheiro: Li Jinyu (Shandong Taishan), 15.

### 2008

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Beijing Guoan x Dalian Shide (2008-09-07): corrigido: data do ogol (2008-09-07) errada: a RSSSF (china08, rodada 24) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2007) dão 26/10/2008; com a data do ogol o par jogava em dias seguidos (06 e 07/09) (CHN1-009).
- Chengdu Tiancheng x Tianjin Jinmen Tiger (2008-10-19): corrigido: data do ogol (2008-10-19) errada: a RSSSF (china08, rodada 21) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2007) dão 11/10/2008; com a data do ogol os dois clubes jogavam em dias seguidos (18 e 19/10) (CHN1-009).
- Changchun Yatai x Guangzhou FC (2008-10-19): corrigido: data do ogol (2008-10-19) errada: a RSSSF (china08, rodada 21) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2007) dão 11/10/2008; com a data do ogol os dois clubes jogavam em dias seguidos (18 e 19/10) (CHN1-009).
- Wuhan Optics Valley: o Wuhan Guanggu foi excluído da liga depois de brigar com a federação por uma suspensão de 8 jogos do Li Weifeng; todos os jogos dele, os jogados e os que faltavam, foram dados por 0-3 (RSSSF, china08: "all their matches (both those played and those till scheduled) are awarded 0-3 against them"; tabela 0-0-30, 0-90).
- Zhejiang FC x Guangzhou FC (2008-10-22): placar da RSSSF e da Wikipédia (o ogol dá 3-1).
- Qingdao Hainiu x Henan FC (2008-10-22): placar da RSSSF e da Wikipédia (o ogol dá 0-2).
- Guangzhou FC x Zhejiang FC (2008-05-17): placar da RSSSF e da Wikipédia (o ogol dá 0-0).
- Henan FC x Qingdao Hainiu (2008-05-18): placar da RSSSF e da Wikipédia (o ogol dá 0-0).
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- 3 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- RSSSF: 209 placares iguais, 0 diferentes.
- Wikipédia: 210 placares iguais, 0 diferentes.
- transfermarkt: 208 placares iguais, 0 diferentes.

### 2009

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Guangzhou City x Shandong Taishan (2009-06-28): corrigido: mando invertido no ogol (Guangzhou City x Shandong Taishan): a RSSSF (china09, rodada 13 [Jun 27]: Shandong 1-1 Changsha Ginde) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2008) dão o Shandong em casa em 27/06/2009 (CHN1-008).
- Shandong Taishan x Guangzhou City (2009-10-17): corrigido: mando invertido no ogol (Shandong Taishan x Guangzhou City): a RSSSF (china09, rodada 28: Changsha 1-1 Shandong) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2008) dão o Changsha Ginde em casa (CHN1-008).
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 1 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- Shenzhen FC: -3 ponto(s) na tabela (RSSSF; punição por jogar com o uniforme errado em casa contra o Shanghai Shenhua, com uma hora de atraso, em 30/08/2009 (Wikipédia en 2009)).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.
- transfermarkt: 237 placares iguais, 0 diferentes.
- Artilheiro: Barcos (Shenzhen FC), 17; Ramirez (Guangzhou FC), 17.

### 2010

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores: 1 jogador(es) com 2 grafias no mesmo clube (apóstrofo, acento ou espaço) ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols não mudam).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Riascos (Shanghai Shenhua), 20.

### 2011

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Changchun Yatai x Henan FC (2011-04-02): corrigido: mando invertido no ogol (Changchun Yatai x Henan FC): o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2010: 02/04/2011 Henan Jianye 0:1 Changchun) dá o Henan em casa, e a matriz de resultados da Wikipédia en (2011 Chinese Super League) dá Changchun 0-0 Henan, que é o jogo de 10/07; o ogol põe o Changchun em casa nos dois (CHN1-008).
- autores dos gols de 211 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- autores: 1 jogador(es) com 2 grafias no mesmo clube (apóstrofo, acento ou espaço) ficam com uma só, a mais usada na temporada ou nas temporadas seguidas no clube (D-313, os gols não mudam).
- Wikipédia: 240 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Muriqui (Guangzhou FC), 16.

### 2012

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 212 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Cristian Dănălache (Jiangsu FC), 23.

### 2013

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 225 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- Shanghai Shenhua: -6 ponto(s) na tabela (RSSSF; punição pela manipulação de resultados de 2003 (Wikipédia en 2013: "deducted 6 points each because of match-fixing scandal in 2003")).
- Tianjin Jinmen Tiger: -6 ponto(s) na tabela (RSSSF; punição pela manipulação de resultados de 2003 (Wikipédia en 2013: "deducted 6 points each because of match-fixing scandal in 2003")).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Elkeson (Guangzhou FC), 24.

### 2014

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- autores dos gols de 220 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- Zhejiang FC na frente do Changchun Yatai (empatados com 32 pontos; pelo confronto direto (1º critério da Super League) o Zhejiang fica na frente: Changchun 2-3 Zhejiang (20/07) e Zhejiang 1-1 Changchun (02/11), 4 pontos a 1; a Wikipédia en (2014 Chinese Super League) e o transfermarkt também põem o Zhejiang em 12º; a RSSSF inverte).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Elkeson (Guangzhou FC), 28.

### 2015

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 222 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 239 placares iguais, 1 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Diferenças: 2015-08-16 Liaoning Whowin 1-0 Guangzhou City (Wikipédia 0-0).
- Artilheiro: Aloísio (Shandong Taishan), 22.

### 2016

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- autores dos gols de 218 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 239 placares iguais, 1 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Diferenças: 2016-06-19 Changchun Yatai 0-2 Liaoning Whowin (Wikipédia 0-1).
- Artilheiro: Ricardo Goulart (Guangzhou FC), 19.

### 2017

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- autores dos gols de 225 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 240 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Eran Zahavi (Guangzhou City), 27.

### 2018

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Tianjin Tianhai x Guizhou FC (2018-08-26): corrigido: data do ogol (2018-08-26) errada: a RSSSF (china2018, rodada 20) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2017) dão 24/08/2018 (CHN1-009).
- 8 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 230 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 231 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Wu Lei (Shanghai Port), 27.

### 2019

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- autores dos gols de 232 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 232 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Eran Zahavi (Guangzhou City), 29.

### 2020

- Formato: 16 clubes: primeira fase em dois grupos de 8 e segunda fase em mata-mata de ida e volta (título e rebaixamento, com as disputas de colocação).
- Jogos: RSSSF.
- temporada da covid, em sede única: primeira fase em dois grupos de 8 (turno e returno) e segunda fase em mata-mata de ida e volta, o do título (1º a 8º) e o do rebaixamento (9º a 16º), com as disputas de colocação; a classificação sai das disputas; o Jiangsu Suning, campeão, foi desfeito em fevereiro de 2021.
- tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira).
- jogos pela RSSSF (o ogol tem os jogos, mas não separa as fases).
- autores dos gols de 105 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- classificação pelas disputas de colocação da segunda fase (é a classificação oficial: a RSSSF não dá a tabela final, e a ordem é igual à da "Final ranking" da Wikipédia en, 2020 Chinese Super League); o Shijiazhuang Ever Bright (16º) caiu, mas ficou na 1ª divisão de 2021 (já como Cangzhou Mighty Lions) porque o Jiangsu Suning foi desfeito.
- Wikipédia: 54 placares iguais, 0 diferentes.
- transfermarkt: 112 placares iguais, 0 diferentes.

### 2021

- Formato: 16 clubes: primeira fase em dois grupos de 8 e segunda fase em dois grupos de 8 (título e rebaixamento).
- Jogos: RSSSF.
- temporada da covid, terminada em janeiro de 2022 (RSSSF: "2021/22"): primeira fase em dois grupos de 8 e segunda fase em dois grupos de 8 (título e rebaixamento); a classificação é a das tabelas da segunda fase.
- jogos pela RSSSF (o ogol tem os jogos, mas não separa as fases).
- autores dos gols de 159 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- Wikipédia: 54 placares iguais, 0 diferentes.
- transfermarkt: 176 placares iguais, 0 diferentes.
- Artilheiro: Júnior Negrão (Changchun Yatai), 14.

### 2022

- Formato: pontos corridos, 18 clubes.
- Jogos: ogol.
- Tianjin Jinmen Tiger x Guangzhou City (2022-11-09): corrigido: data do ogol (2022-11-09) errada: a RSSSF (china2022, rodada 28) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2021) dão 30/11/2022; com a data do ogol o Guangzhou City jogava em dias seguidos (08 e 09/11) (CHN1-009).
- Shanghai Shenhua x Cangzhou Mighty Lions (2022-12-23): corrigido: o ogol inverte o mando (Shanghai Shenhua 3-0 Cangzhou); a RSSSF (china2022) e a matriz da Wikipédia dão Cangzhou 0-3 Shanghai Shenhua, e o Shenhua 1-2 Cangzhou é o outro jogo do par.
- 6 jogo(s) sem placar no ogol entraram pela RSSSF.
- 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube).
- autores dos gols de 277 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- Shanghai Shenhua: -6 ponto(s) na tabela (RSSSF; punição de 6 pontos (23/11/2022) por salários atrasados (RSSSF china2022: "points deducted due to unpaid salaries"; Wikipédia en 2022)).
- Wuhan Yangtze River: -9 ponto(s) na tabela (RSSSF; punições de 3 (05/11/2022) e 6 pontos (23/11/2022) por salários atrasados (RSSSF china2022: "points deducted due to unpaid salaries"; Wikipédia en 2022)).
- Hebei FC: -9 ponto(s) na tabela (RSSSF; punições de 3 (05/11/2022) e 6 pontos (23/11/2022) por salários atrasados (RSSSF china2022: "points deducted due to unpaid salaries"; Wikipédia en 2022)).
- RSSSF: 297 placares iguais, 0 diferentes.
- Wikipédia: 293 placares iguais, 0 diferentes.
- transfermarkt: 297 placares iguais, 0 diferentes.
- Artilheiro: Marcão (Wuhan Three Towns), 27.

### 2023

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Shandong Taishan x Chengdu Rongcheng (2023-08-08): placar da RSSSF e da Wikipédia (o ogol dá 2-2).
- Chengdu Rongcheng x Shandong Taishan (2023-05-10): placar da RSSSF e da Wikipédia (o ogol dá 1-0).
- autores dos gols de 224 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 238 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Léo Souza (Changchun Yatai), 19.

### 2024

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Shanghai Port x Qingdao Hainiu (2024-07-27): corrigido: data do ogol (2024-07-27) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024; com a data do ogol os dois clubes jogavam em dias seguidos (CHN1-009).
- Henan FC x Zhejiang FC (2024-08-24): corrigido: data do ogol (2024-08-24) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009).
- Shenzhen Peng City x Changchun Yatai (2024-08-24): corrigido: data do ogol (2024-08-24) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009).
- Nantong Zhiyun x Shandong Taishan (2024-08-24): corrigido: data do ogol (2024-08-24) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009).
- Qingdao West Coast x Meizhou Hakka (2024-08-25): corrigido: data do ogol (2024-08-25) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009).
- Beijing Guoan x Tianjin Jinmen Tiger (2024-08-25): corrigido: data do ogol (2024-08-25) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009).
- Wuhan Three Towns x Chengdu Rongcheng (2024-08-25): corrigido: data do ogol (2024-08-25) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 20/07/2024 (CHN1-009).
- 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite).
- autores dos gols de 224 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- RSSSF: 240 placares iguais, 0 diferentes.
- Wikipédia: 236 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Wu Lei (Shanghai Port), 34.

### 2025

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- Dalian Yingbo x Qingdao West Coast (2025-08-30): corrigido: data do ogol (2025-08-30) errada: o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2024) e o Soccerway (Round 23) dão 04/10/2025 (a RSSSF não tem os jogos de 2025) (CHN1-009).
- autores dos gols de 231 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- Wikipédia: 236 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Fabio Abreu (Beijing Guoan), 28.

### 2026

- Formato: pontos corridos, 16 clubes.
- Jogos: ogol.
- tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira).
- autores dos gols de 230 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote).
- Beijing Guoan: -5 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)).
- Shandong Taishan: -6 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)).
- Shanghai Port: -5 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)).
- Shanghai Shenhua: -10 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)).
- Zhejiang FC: -5 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)).
- Tianjin Jinmen Tiger: -10 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)).
- Henan FC: -6 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)).
- Wuhan Three Towns: -5 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)).
- Qingdao Hainiu: -7 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)).
- Wikipédia: 236 placares iguais, 0 diferentes.
- transfermarkt: 240 placares iguais, 0 diferentes.
- Artilheiro: Oscar Taty Maritu (Yunnan Yukun), 23.
