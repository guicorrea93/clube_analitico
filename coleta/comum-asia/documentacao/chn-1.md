# Campeonato Chinês (`chn-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/chn-1/pacote/`, do código `coleta/chn-1/` e do relatório `docs/coleta/chn-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 67, de 1951 a 2026; 19 sem jogos.
- **Jogos:** 8093 (8093 com placar); **gols:** 21544; **gols com autor:** 15957 (74%); **cartões:** 0.
- **Clubes:** 134; **artilheiros:** 24 edições com artilheiro (27 linhas, com empates).
- **Classificação final:** 65 edições; **tabelas publicadas guardadas para conferência:** 1386 linhas.
- **No banco:** ainda não; **último commit do pacote:** f4b32e48.
- **Observação da competição:** Jia-A League (1994-2003) e Chinese Super League (2004 em diante); de 1951 a 1993 (amador e semiprofissional) na parte 2

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 67, de 1951 a 2026 (escopo aprovado pelo Guilherme em 16/12/2026, opção C, em duas partes). Parte 1: a era profissional, de 1994 a 2026 (Jia-A League até 2003, Chinese Super League de 2004 em diante), pontos corridos em turno e returno (vitória valendo 2 pontos em 1994), 2020 e 2021 (covid) com duas fases. Parte 2: as eras amadora e semiprofissional, de 1951 a 1993 (`historico.py`): torneios em fases de 1951 a 1977 (grupos em cidades-sede, grupo final e grupos de colocação), liga de 1978 em diante, com seleções de região e de província, unidades do exército, institutos de esporte e a seleção B; anos sem campeonato não entram. Campeão: a lista da RSSSF (`chinachamp.html`); vice: a lista de campeões da Wikipédia (1951 a 1986) ou o 2º da classificação. Sem campeão: 1966 e 1976 (não terminados), 1983 (Jogos Nacionais: só os vencedores dos grupos norte e sul) e 2003 (título do Shanghai Shenhua cassado em 2013 por manipulação de resultados). Títulos: Liaoning Whowin 8, Dalian Shide 8, Guangzhou FC 8, Beijing Guoan 6, Bayi 5, Shandong Taishan 5, Shanghai Port 4, Shanghai Shenhua 3, North East China 2, Tianjin Jinmen Tiger 2, Central Sports Institute 1, Beijing Youth B 1, Beijing Youth 1, Beijing Sports Institute 1, Yanbian Funde 1, Guangdong Hongyuan 1, China B 1, Shenzhen FC 1, Changchun Yatai 1, Jiangsu FC 1, Wuhan Three Towns 1, Dalian Yingbo 1.

**Fontes:** ogol (competição "china-super-league", id 117: jogos de todas as temporadas menos 2002 e 2003; 1998 e 1999 sem as datas; `data/coleta/chn-1/ogol/` e `data/cache/ogol-chn-1/`); RSSSF (`data/coleta/chn-1/rsssf/`, pasta `tablesc/`: uma página por temporada de 1990 a 2025, com a tabela e, menos em 2011 e 2025, os jogos, com os autores dos gols de 2001 a 2010; `chinahist.html`, as tabelas de 1951 a 1989, com poucos jogos); Wikipédia em inglês (lista de campeões, artigos das temporadas com a tabela e, em várias, a matriz de resultados, e os artigos dos clubes, em `data/coleta/chn-1/wikipedia/`). Pendências de fonte de 25/12/2026: transfermarkt (rodadas, `baixar_tm_gols.py`, `data/coleta/chn-1/transfermarkt/` e `data/cache/tm-chn-1/`): os autores dos gols de 3592 jogos de 1994 a 2026 (só onde o placar parcial sobe um gol por vez e termina no placar do pacote; de 1994 a 2001 o transfermarkt tem poucos lances; de 2002 a 2005 não tem os jogos); nome chinês na ordem chinesa (`nomes_tm.py`); os placares conferem com os do pacote em todos os jogos casados, menos 2 (1999, Tianjin 4-1 Yanbian, e 2001, Guangzhou City 2-0 Bayi: fica o placar da RSSSF, que fecha a tabela); zuqiuziliao.cn (中文足球资料大全, pelo Web Archive; `baixar_zuqiuziliao.py`, `ler_zuqiuziliao.py`, `data/cache/zuqiuziliao-chn-1/`): os 1148 jogos de 1951 a 1988 dos quadros de resultados que fecham time a time com uma tabela da RSSSF (turno único em sede: sem mando nem data; os resultados levados de uma fase para a outra entram uma vez só).

**Clubes:** 134, todos da China. Nome atual (ou o último), na grafia da Wikipédia em inglês; de 1951 a 1993, os times sem clube herdeiro com o nome da RSSSF (as seleções de província, as unidades do exército, os institutos, os times B e de juventude). O time de antes de 1994 só é o clube de hoje quando o artigo dele tem o nome naquela época (Liaoning, Tianjin, Shandong, Hubei, Jilin, Sichuan, Guangdong, Guangzhou, Dalian, Jiangsu, Shanghai, Beijing, Henan, August 1st/Army = Bayi); o Beijing Youth (campeão de 1963) é outro clube, à parte do Beijing Guoan (decisões do Guilherme de 24/12/2026). Homônimos com a cidade: Air Force de Beijing e Navy de Beijing. Os nomes de patrocínio mudam quase todo ano; a identidade segue a regra D-29 a, pelos artigos dos clubes e pelo código do clube no ogol (motivos no `coleta/chn-1/clubes_chn.py`): mudança de cidade é o mesmo clube (Beijing Chengfeng = Shanghai Pudong/International = Xi'an e Shaanxi Chanba = Guizhou e Beijing Renhe; Guangzhou City = Shenyang Ginde = Changsha Ginde = Guangzhou R&F; Chongqing Liangjiang Athletic = Wuhan Qianwei = Chongqing Lifan...); separados: Dalian Shide ≠ Dalian Professional ≠ Dalian Yingbo, Guangzhou FC ≠ Guangzhou City ≠ Guangzhou Matsunichi, Qingdao Hainiu ≠ Qingdao FC ≠ Qingdao West Coast.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado e o de campo na observação (2008: o Wuhan Guanggu, excluído, com todos os jogos dados por 0-3; os que não foram jogados ficam sem data); jogo abandonado sem placar dado fica de fora. Jogos: do ogol, com a RSSSF completando os que faltam; 2002 e 2003 (o ogol não tem) e 2020 e 2021 (o ogol não separa as fases) pela RSSSF; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde a RSSSF e a matriz da Wikipédia dão o mesmo placar e o ogol outro, fica o das duas; onde o ogol discorda de uma delas só, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte, falta (1998 e 1999, com o mesmo placar) ou põe um clube em dois jogos no dia; os autores e o público da RSSSF entram também nos jogos do ogol (mesmo placar). Correções com prova em `coleta/chn-1/explicacoes.py`: mando, data e placar do ogol contra duas fontes (RSSSF, transfermarkt, Soccerway; revisão de 16/12/2026). Hora: a de Pequim, passada da hora de Brasília do ogol (com o horário de verão); vazia de 1994 a 1999, em 2005 e onde o ogol tem a hora padrão. Classificação: a tabela final da RSSSF (a da Wikipédia em 2026, com as punições do início da temporada), com o campeão em cima; 2020 pelas disputas de colocação; 2021 pelas tabelas da segunda fase; empatados pelo confronto direto (2014). Rebaixado: o marcado na tabela ("Relegated", "Demoted"; 2026 pela Wikipédia) e as quedas que a tabela final não marca (2000, 2003, 2021); quem caiu em campo e ficou na liga fica sem a marca, com a nota (D-18 d). Na observação de cada linha: o motivo das punições, as saídas da liga (desfeito, fundido, excluído), os resultados cassados pela CFA em 2013 (D-157 A) e a cidade de cada época (D-29 a 1). Artilheiro: a lista publicada onde duas fontes se conferem e a soma erra (2001, 2002, 2005, 2009; D-75 A); nas outras, a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 33.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (34): 1951, 1953, 1954, 1955, 1956, 1957, 1958, 1960, 1961, 1962, 1963, 1964, 1965, 1966, 1973, 1974, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1950s | 7 | 84 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1960s | 7 | 629 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 6 | 419 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 30 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 931 | 100% | 2% | 96% | 0% | 0% | 0% | 16% | 0.0 |
| 2000s | 10 | 1998 | 99% | 48% | 100% | 0% | 0% | 9% | 90% | 0.0 |
| 2010s | 10 | 2400 | 100% | 95% | 100% | 0% | 0% | 0% | 100% | 0.0 |
| 2020s | 7 | 1602 | 100% | 78% | 48% | 0% | 0% | 0% | 96% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1951 a 1953: 8 clubes
- 1954: 5 clubes
- 1955: 11 clubes
- 1956: 10 clubes
- 1957 a 1958: 12 clubes
- 1960: 25 clubes
- 1961: 32 clubes
- 1962: 29 clubes
- 1963: 42 clubes
- 1964 a 1965: 12 clubes
- 1966: 10 clubes
- 1973: 41 clubes
- 1974: 45 clubes
- 1976: 36 clubes
- 1977: 40 clubes
- 1978 a 1982: 16 clubes
- 1983:  clubes
- 1984 a 1985: 16 clubes
- 1986: 15 clubes
- 1987: 8 clubes
- 1988: 21 clubes
- 1989 a 1993: 8 clubes
- 1994 a 1997: 12 clubes
- 1998 a 2001: 14 clubes
- 2002 a 2003: 15 clubes
- 2004: 12 clubes
- 2005: 14 clubes
- 2006 a 2007: 15 clubes
- 2008 a 2021: 16 clubes
- 2022: 18 clubes
- 2023 a 2026: 16 clubes

**Pontos por vitória:**

- 1951 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1951 a 2003: Jia-A League <ano>
- 2004 a 2026: Chinese Super League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1951: pontos corridos, 8 clubes (jogos em parte)
- 1953: torneio em fases, 8 clubes (jogos em parte)
- 1954: pontos corridos, 5 clubes (jogos em parte)
- 1955: pontos corridos, 11 clubes (jogos em parte)
- 1956: torneio em fases, 10 clubes (jogos em parte)
- 1957 a 1958: pontos corridos, 12 clubes (só a tabela)
- 1960: torneio em fases, 25 clubes (jogos em parte)
- 1961: torneio em fases, 32 clubes (jogos em parte)
- 1962: torneio em fases, 29 clubes (jogos em parte)
- 1963: torneio em fases, 42 clubes (jogos em parte)
- 1964 a 1965: pontos corridos, 12 clubes (só a tabela)
- 1966: pontos corridos, 10 clubes (só a tabela)
- 1973: torneio em fases, 41 clubes (jogos em parte)
- 1974: torneio em fases, 45 clubes (jogos em parte)
- 1976: torneio em fases, 36 clubes (jogos em parte)
- 1977: torneio em fases, 40 clubes (jogos em parte)
- 1978 a 1982: pontos corridos, 16 clubes (só a tabela)
- 1983: torneio em fases, 0 clubes (só a tabela)
- 1984 a 1985: pontos corridos, 16 clubes (só a tabela)
- 1986: pontos corridos, 15 clubes (só a tabela)
- 1987: pontos corridos, 8 clubes (só a tabela)
- 1988: torneio em fases, 21 clubes (jogos em parte)
- 1989 a 1992: pontos corridos, 8 clubes (só a tabela)
- 1993: torneio em fases, 8 clubes (jogos em parte)
- 1994 a 1997: pontos corridos, 12 clubes
- 1998 a 2001: pontos corridos, 14 clubes
- 2002 a 2003: pontos corridos, 15 clubes
- 2004: pontos corridos, 12 clubes
- 2005: pontos corridos, 14 clubes
- 2006 a 2007: pontos corridos, 15 clubes
- 2008 a 2019: pontos corridos, 16 clubes
- 2020: 16 clubes: primeira fase em dois grupos de 8 e segunda fase em mata-mata de ida e volta (título e rebaixamento, com as disputas de colocação)
- 2021: 16 clubes: primeira fase em dois grupos de 8 e segunda fase em dois grupos de 8 (título e rebaixamento)
- 2022: pontos corridos, 18 clubes
- 2023 a 2026: pontos corridos, 16 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 2020: Primeira fase (grupos, 2 grupos); Quartas de final (mata_mata, ida_volta); Quartas de final do rebaixamento (mata_mata, ida_volta); Semifinais do 5º ao 8º lugar (mata_mata, ida_volta); Semifinais do 9º ao 12º lugar (mata_mata, ida_volta); Semifinais (mata_mata, ida_volta); Semifinais do 13º ao 16º lugar (mata_mata, ida_volta); Disputa do 7º lugar (mata_mata, ida_volta); Disputa do 5º lugar (mata_mata, ida_volta); Disputa do 13º lugar (mata_mata, ida_volta); Disputa do 11º lugar (mata_mata, ida_volta); Disputa do 9º lugar (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, ida_volta); Disputa do 15º lugar (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2021: Primeira fase (grupos, 2 grupos); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 62 edições
- Wikipédia: 2 edições
- calculada: disputas de colocação da segunda fase: 1 edições

**Observações das edições:**

- 1951: times de região e de indústria (Nordeste, Leste, Norte, Centro-Sul, Noroeste, Sudoeste, Exército e Ferrovias), em Tianjin, num turno só; 28 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 1 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1953: dois grupos de 4 em Xangai e a final (Exército 2-0 Nordeste); sem tabela de colocação: o pódio é o da lista de campeões da Wikipédia; 12 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 2 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1954: 10 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 1 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1955: o Central Sports Institute e o Dalian Shipyards terminaram empatados e decidiram o título em jogo extra (1-1 e, na repetição, 2-0)
- 1956: dois grupos de 5 em Xi'an e jogos de colocação; a classificação é a "Final Placings" da RSSSF (só a ordem); 20 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 2 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1958: Bayi ("August 1st") jogou sem concorrer à colocação e fica fora da classificação
- 1960: Beijing Sports Institute ("Beijing Sports I.") jogou sem concorrer à colocação e fica fora da classificação; 161 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 6 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1961: torneios em Changchun, Changsha e Xangai e o grupo final em Pequim e Tianjin; a classificação é só a do grupo final (8 times); 45 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 2 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1962: Beijing Sports Institute ("Beijing Sports Inst.") jogou sem concorrer à colocação e fica fora da classificação; 177 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 5 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1963: Beijing Sports Institute ("Beijing Sports Inst.") jogou sem concorrer à colocação e fica fora da classificação; 246 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 11 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1965: Beijing Sports Institute ("Beijing Sports I.") jogou sem concorrer à colocação e fica fora da classificação; Shanghai Shenhua ("Shanghai") jogou sem concorrer à colocação e fica fora da classificação
- 1966: campeonato parado na primeira fase pela Revolução Cultural: a classificação é a tabela no momento da suspensão; sem campeão: campeonato parado na primeira fase pela Revolução Cultural (RSSSF: "not completed"; "tournament suspended during First Round because of Cultural Revolution")
- 1973: China national team ("National Team") jogou sem concorrer à colocação e fica fora da classificação; Bayi ("Army") jogou sem concorrer à colocação e fica fora da classificação; 21 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 1 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1974: 78 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 1 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1976: campeonato não terminado: só a primeira fase (quatro grupos), sem classificação; sem campeão: campeonato não terminado (RSSSF: "not finished"; só a primeira fase); 109 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 3 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1977: 211 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 11 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1983: sem campeão nacional (Jogos Nacionais): grupo norte (Tianjin) e grupo sul (Guangdong), sem classificação; sem campeão: sem campeão nacional por causa dos Jogos Nacionais: Tianjin venceu o grupo norte e Guangdong o grupo sul (RSSSF: "No Overall Champion because of National Games")
- 1987: a 1ª divisão dividida em Jia A e Jia B: o pacote tem a Jia A (o campeão sai dela)
- 1988: primeira fase com os 20 times da Jia A e da Jia B de 1987 e a China B; os 12 primeiros em dois grupos de 6; a classificação é a agregada da RSSSF (12 primeiros) e a ordem do 13º ao 21º; 30 jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time com 2 tabela(s) da RSSSF; torneio em sede, sem mando nem data
- 1989: a 1ª divisão dividida em Jia A e Jia B: o pacote tem a Jia A (a China B, a seleção B, campeã)
- 1993: campeonato profissional experimental na província de Guangdong (dezembro de 1992 a março de 1993): dois grupos de 4 e a segunda fase com o grupo do título e o de consolação; o empate era decidido nos pênaltis
- 1994: primeira temporada profissional (Jia-A); vitória valia 2 pontos; autores dos gols de 23 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 1995: autores dos gols de 20 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 1996: Shenzhen FC x Shanghai Shenhua (1996-09-08): corrigido: data do ogol (1996-09-08) errada: a RSSSF (china96) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1995) dão 10/09/1996 (CHN1-009); autores dos gols de 19 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 1997: a tabela da RSSSF conta o Yanbian Funde 3-1 Bayi (Yanbian 23-23, Bayi 22-34); fica o 2-0 do ogol, do transfermarkt e da tabela da Wikipédia zh, e a classificação usa os gols dela (Yanbian 22-22, Bayi 21-33; CHN1-011); Yanbian Funde x Bayi (1997-11-30): corrigido: fica o 2-0 do ogol: o transfermarkt (gesamtspielplan CSL 1996, 30/11/1997 Yanbian 2:0 Bayi) e a tabela de 1997 da Wikipédia zh (中国足球甲级A组联赛: Yanbian 22-22, Bayi 21-33) fecham com ele; a RSSSF (china97) dá 3-1, e a tabela dela conta o 3-1 (CHN1-011); 11 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 18 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 1998: 182 data(s) da RSSSF (o ogol não tem as datas da temporada); autores dos gols de 21 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 1999: Wuhan Optics Valley x Shandong Taishan (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 04/07/1999, e a RSSSF (china99) dá a rodada 13 na mesma data (CHN1-014); Liaoning Whowin x Dalian Shide (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014); Tianjin Jinmen Tiger x Shanghai Shenhua (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014); Beijing Guoan x Shenzhen FC (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014); Yanbian Funde x Guangzhou Matsunichi (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014); Sichuan First City x Guangzhou City (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014); Shandong Taishan x Qingdao Hainiu (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014); Wuhan Optics Valley x Chongqing Liangjiang Athletic (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014); Chongqing Liangjiang Athletic x Shandong Taishan (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 29/08/1999, e a RSSSF (china99) dá a rodada 20 na mesma data (CHN1-014); o placar fica 0-0 (ogol, RSSSF rodada 20 e transfermarkt, rodada 20: Vanguard Huandao 0:0 Shandong Luneng); o Chongqing 0-1 Shandong da rodada 13 da RSSSF é o Wuhan 0-1 Shandong (o transfermarkt dá Wuhan Hongtao 0:1 Shandong em 04/07/1999); Shandong Taishan x Wuhan Optics Valley (sem data): corrigido: o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 05/12/1999, e a RSSSF (china99) dá a rodada 26 na mesma data (CHN1-014); Tianjin Jinmen Tiger x Yanbian Funde: placar da RSSSF (o ogol dá 4-0); 172 data(s) da RSSSF (o ogol não tem as datas da temporada); autores dos gols de 19 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2000: autores dos gols de 24 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2001: Guangzhou City x Bayi: placar da RSSSF (o ogol dá 2-1)
- 2002: jogos pela RSSSF (o ogol não tem os jogos da temporada)
- 2003: jogos pela RSSSF (o ogol não tem os jogos da temporada); sem campeão: título do Shanghai Shenhua cassado em fevereiro de 2013 por manipulação de resultados (RSSSF: "the 2003 title won by Shanghai Shenhua was revoked in February 2013 for match fixing"; a federação não deu o título a outro clube)
- 2004: 6 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); Dalian Shide: -6 ponto(s) na tabela (RSSSF; punição por sair de campo em protesto contra a arbitragem (Wikipédia en 2004: "deducted 6 points for walking off to protest the refereeing")); Beijing Guoan: -3 ponto(s) na tabela (RSSSF; punição por sair de campo em protesto contra a arbitragem (Wikipédia en 2004: "deducted 3 points for walking off to protest the refereeing"))
- 2005: Beijing Chengfeng x Wuhan Optics Valley (2005-04-30): corrigido: mando invertido no ogol (Beijing Chengfeng x Wuhan Optics Valley): a RSSSF (china05, rodada 6: Wuhan Huanghelou 3-2 Shanghai International) dá o Wuhan em casa, e o returno (31/08) o Soccerway confirma com o Shanghai International em casa (CHN1-008); Sichuan First City x Beijing Chengfeng (2005-05-14): corrigido: mando invertido no ogol (Sichuan First City x Beijing Chengfeng): a RSSSF (china05, rodada 9: Shanghai International 1-1 Sichuan Guancheng) dá o Shanghai International em casa; o ogol põe o Sichuan em casa nos dois jogos do par, e o returno (17/09, Sichuan 1-3) o Soccerway confirma com o Sichuan em casa (CHN1-008); Wuhan Optics Valley x Beijing Chengfeng (2005-08-31): corrigido: mando invertido no ogol (Wuhan Optics Valley x Beijing Chengfeng): a RSSSF (china05, rodada 19: Shanghai International 0-0 Wuhan) e o Soccerway (31/08/2005 Beijing Renhe 0-0 Wuhan FC) dão o Shanghai International em casa (CHN1-008); Shenzhen FC x Dalian Shide (2005-09-11): corrigido: data do ogol (2005-09-11) errada: a RSSSF (china05, rodada 21) e o Soccerway (Round 21, 09/09/2005) dão 09/09/2005 (CHN1-009); 4 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2006: autores dos gols de 1 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2007: Zhejiang FC x Guangzhou City (2007-03-11): corrigido: mando invertido no ogol (Zhejiang FC x Guangzhou City): a RSSSF (china07, rodada 2: Changsha Ginde 3-2 Zhejiang) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Changsha Ginde em casa (CHN1-008); Shandong Taishan x Shanghai Shenhua (2007-03-11): corrigido: mando invertido no ogol (Shandong Taishan x Shanghai Shenhua): a RSSSF (china07, rodada 2: Shanghai Shenhua 1-0 Shandong Luneng) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Shenhua em casa (CHN1-008); Dalian Shide x Zhejiang FC (2007-04-11): corrigido: mando invertido no ogol (Dalian Shide x Zhejiang FC): a RSSSF (china07, rodada 28 [Nov 4]: Zhejiang 1-1 Dalian) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Zhejiang em casa em 04/11/2007; o ogol troca o dia e o mês (11/04) (CHN1-008); Zhejiang FC x Dalian Shide (2007-06-16): corrigido: mando invertido no ogol (Zhejiang FC x Dalian Shide): a RSSSF (china07, rodada 13: Dalian Shide 1-3 Zhejiang) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Dalian em casa (CHN1-008); 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 1 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2008: Beijing Guoan x Dalian Shide (2008-09-07): corrigido: data do ogol (2008-09-07) errada: a RSSSF (china08, rodada 24) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2007) dão 26/10/2008; com a data do ogol o par jogava em dias seguidos (06 e 07/09) (CHN1-009); Chengdu Tiancheng x Tianjin Jinmen Tiger (2008-10-19): corrigido: data do ogol (2008-10-19) errada: a RSSSF (china08, rodada 21) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2007) dão 11/10/2008; com a data do ogol os dois clubes jogavam em dias seguidos (18 e 19/10) (CHN1-009); Changchun Yatai x Guangzhou FC (2008-10-19): corrigido: data do ogol (2008-10-19) errada: a RSSSF (china08, rodada 21) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2007) dão 11/10/2008; com a data do ogol os dois clubes jogavam em dias seguidos (18 e 19/10) (CHN1-009); Wuhan Optics Valley: o Wuhan Guanggu foi excluído da liga depois de brigar com a federação por uma suspensão de 8 jogos do Li Weifeng; todos os jogos dele, os jogados e os que faltavam, foram dados por 0-3 (RSSSF, china08: "all their matches (both those played and those till scheduled) are awarded 0-3 against them"; tabela 0-0-30, 0-90); Zhejiang FC x Guangzhou FC (2008-10-22): placar da RSSSF e da Wikipédia (o ogol dá 3-1); Qingdao Hainiu x Henan FC (2008-10-22): placar da RSSSF e da Wikipédia (o ogol dá 0-2); Guangzhou FC x Zhejiang FC (2008-05-17): placar da RSSSF e da Wikipédia (o ogol dá 0-0); Henan FC x Qingdao Hainiu (2008-05-18): placar da RSSSF e da Wikipédia (o ogol dá 0-0); 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); 3 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube)
- 2009: Guangzhou City x Shandong Taishan (2009-06-28): corrigido: mando invertido no ogol (Guangzhou City x Shandong Taishan): a RSSSF (china09, rodada 13 [Jun 27]: Shandong 1-1 Changsha Ginde) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2008) dão o Shandong em casa em 27/06/2009 (CHN1-008); Shandong Taishan x Guangzhou City (2009-10-17): corrigido: mando invertido no ogol (Shandong Taishan x Guangzhou City): a RSSSF (china09, rodada 28: Changsha 1-1 Shandong) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2008) dão o Changsha Ginde em casa (CHN1-008); 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 1 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote); Shenzhen FC: -3 ponto(s) na tabela (RSSSF; punição por jogar com o uniforme errado em casa contra o Shanghai Shenhua, com uma hora de atraso, em 30/08/2009 (Wikipédia en 2009))
- 2010: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2011: Changchun Yatai x Henan FC (2011-04-02): corrigido: mando invertido no ogol (Changchun Yatai x Henan FC): o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2010: 02/04/2011 Henan Jianye 0:1 Changchun) dá o Henan em casa, e a matriz de resultados da Wikipédia en (2011 Chinese Super League) dá Changchun 0-0 Henan, que é o jogo de 10/07; o ogol põe o Changchun em casa nos dois (CHN1-008); autores dos gols de 211 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2012: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 212 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2013: 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 225 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote); Shanghai Shenhua: -6 ponto(s) na tabela (RSSSF; punição pela manipulação de resultados de 2003 (Wikipédia en 2013: "deducted 6 points each because of match-fixing scandal in 2003")); Tianjin Jinmen Tiger: -6 ponto(s) na tabela (RSSSF; punição pela manipulação de resultados de 2003 (Wikipédia en 2013: "deducted 6 points each because of match-fixing scandal in 2003"))
- 2014: autores dos gols de 220 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote); Zhejiang FC na frente do Changchun Yatai (empatados com 32 pontos; pelo confronto direto (1º critério da Super League) o Zhejiang fica na frente: Changchun 2-3 Zhejiang (20/07) e Zhejiang 1-1 Changchun (02/11), 4 pontos a 1; a Wikipédia en (2014 Chinese Super League) e o transfermarkt também põem o Zhejiang em 12º; a RSSSF inverte)
- 2015: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 222 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2016: autores dos gols de 218 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2017: autores dos gols de 225 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2018: Tianjin Tianhai x Guizhou FC (2018-08-26): corrigido: data do ogol (2018-08-26) errada: a RSSSF (china2018, rodada 20) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2017) dão 24/08/2018 (CHN1-009); 8 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 230 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2019: autores dos gols de 232 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2020: temporada da covid, em sede única: primeira fase em dois grupos de 8 (turno e returno) e segunda fase em mata-mata de ida e volta, o do título (1º a 8º) e o do rebaixamento (9º a 16º), com as disputas de colocação; a classificação sai das disputas; o Jiangsu Suning, campeão, foi desfeito em fevereiro de 2021; tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira); jogos pela RSSSF (o ogol tem os jogos, mas não separa as fases); autores dos gols de 105 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote); classificação pelas disputas de colocação da segunda fase (é a classificação oficial: a RSSSF não dá a tabela final, e a ordem é igual à da "Final ranking" da Wikipédia en, 2020 Chinese Super League); o Shijiazhuang Ever Bright (16º) caiu, mas ficou na 1ª divisão de 2021 (já como Cangzhou Mighty Lions) porque o Jiangsu Suning foi desfeito
- 2021: temporada da covid, terminada em janeiro de 2022 (RSSSF: "2021/22"): primeira fase em dois grupos de 8 e segunda fase em dois grupos de 8 (título e rebaixamento); a classificação é a das tabelas da segunda fase; jogos pela RSSSF (o ogol tem os jogos, mas não separa as fases); autores dos gols de 159 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2022: Tianjin Jinmen Tiger x Guangzhou City (2022-11-09): corrigido: data do ogol (2022-11-09) errada: a RSSSF (china2022, rodada 28) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2021) dão 30/11/2022; com a data do ogol o Guangzhou City jogava em dias seguidos (08 e 09/11) (CHN1-009); Shanghai Shenhua x Cangzhou Mighty Lions (2022-12-23): corrigido: o ogol inverte o mando (Shanghai Shenhua 3-0 Cangzhou); a RSSSF (china2022) e a matriz da Wikipédia dão Cangzhou 0-3 Shanghai Shenhua, e o Shenhua 1-2 Cangzhou é o outro jogo do par; 6 jogo(s) sem placar no ogol entraram pela RSSSF; 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube); autores dos gols de 277 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote); Shanghai Shenhua: -6 ponto(s) na tabela (RSSSF; punição de 6 pontos (23/11/2022) por salários atrasados (RSSSF china2022: "points deducted due to unpaid salaries"; Wikipédia en 2022)); Wuhan Yangtze River: -9 ponto(s) na tabela (RSSSF; punições de 3 (05/11/2022) e 6 pontos (23/11/2022) por salários atrasados (RSSSF china2022: "points deducted due to unpaid salaries"; Wikipédia en 2022)); Hebei FC: -9 ponto(s) na tabela (RSSSF; punições de 3 (05/11/2022) e 6 pontos (23/11/2022) por salários atrasados (RSSSF china2022: "points deducted due to unpaid salaries"; Wikipédia en 2022))
- 2023: Shandong Taishan x Chengdu Rongcheng (2023-08-08): placar da RSSSF e da Wikipédia (o ogol dá 2-2); Chengdu Rongcheng x Shandong Taishan (2023-05-10): placar da RSSSF e da Wikipédia (o ogol dá 1-0); autores dos gols de 224 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2024: Shanghai Port x Qingdao Hainiu (2024-07-27): corrigido: data do ogol (2024-07-27) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024; com a data do ogol os dois clubes jogavam em dias seguidos (CHN1-009); Henan FC x Zhejiang FC (2024-08-24): corrigido: data do ogol (2024-08-24) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009); Shenzhen Peng City x Changchun Yatai (2024-08-24): corrigido: data do ogol (2024-08-24) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009); Nantong Zhiyun x Shandong Taishan (2024-08-24): corrigido: data do ogol (2024-08-24) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009); Qingdao West Coast x Meizhou Hakka (2024-08-25): corrigido: data do ogol (2024-08-25) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009); Beijing Guoan x Tianjin Jinmen Tiger (2024-08-25): corrigido: data do ogol (2024-08-25) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009); Wuhan Three Towns x Chengdu Rongcheng (2024-08-25): corrigido: data do ogol (2024-08-25) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 20/07/2024 (CHN1-009); 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 224 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2025: Dalian Yingbo x Qingdao West Coast (2025-08-30): corrigido: data do ogol (2025-08-30) errada: o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2024) e o Soccerway (Round 23) dão 04/10/2025 (a RSSSF não tem os jogos de 2025) (CHN1-009); autores dos gols de 231 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote)
- 2026: tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira); autores dos gols de 230 jogo(s) pelo transfermarkt (rodadas; só onde o placar parcial sobe um gol por vez e termina no placar do pacote); Beijing Guoan: -5 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)); Shandong Taishan: -6 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)); Shanghai Port: -5 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)); Shanghai Shenhua: -10 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)); Zhejiang FC: -5 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)); Tianjin Jinmen Tiger: -10 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)); Henan FC: -6 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)); Wuhan Three Towns: -5 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos)); Qingdao Hainiu: -7 ponto(s) na tabela (Wikipédia; punição da CFA de 29/01/2026 por manipulação de resultados ("violation of sports ethics ... improper transactions"), descontada no início da temporada (Wikipédia en, 2026 Chinese Super League, startpoints; https://www.thecfa.cn/cftz/20260129/37309.html; o transfermarkt dá os mesmos pontos))

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Liaoning Whowin: 8
- Dalian Shide: 8
- Guangzhou FC: 8
- Beijing Guoan: 6
- Bayi: 5
- Shandong Taishan: 5
- Shanghai Port: 4
- Shanghai Shenhua: 3
- North East China: 2
- Tianjin Jinmen Tiger: 2
- Central Sports Institute: 1
- Beijing Youth B: 1
- Beijing Youth: 1
- Beijing Sports Institute: 1
- Yanbian Funde: 1
- Guangdong Hongyuan: 1
- China B: 1
- Shenzhen FC: 1
- Changchun Yatai: 1
- Jiangsu FC: 1
- Wuhan Three Towns: 1
- Dalian Yingbo: 1
- Sem campeão: 1966, 1976, 1983, 2003

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1951 | North East China | East China |
| 1953 | Bayi | North East China |
| 1954 | North East China | South Central China |
| 1955 | Central Sports Institute | Dalian Shipyards |
| 1956 | Beijing Youth B | Shanghai Sports Institute |
| 1957 | Beijing Guoan | Tianjin Jinmen Tiger |
| 1958 | Beijing Guoan | Shenyang |
| 1960 | Tianjin Jinmen Tiger | Liaoning Whowin |
| 1961 | Shanghai Shenhua | Bayi |
| 1962 | Shanghai Shenhua | Bayi |
| 1963 | Beijing Youth | Liaoning Whowin |
| 1964 | Beijing Sports Institute | Shanghai Shenhua |
| 1965 | Yanbian Funde | Bayi |
| 1966 | — | — |
| 1973 | Beijing Guoan | Shanghai Shenhua |
| 1974 | Bayi | Tianjin Jinmen Tiger |
| 1976 | — | — |
| 1977 | Bayi | Beijing Guoan |
| 1978 | Liaoning Whowin | Bayi |
| 1979 | Guangdong Hongyuan | Liaoning Whowin |
| 1980 | Tianjin Jinmen Tiger | Liaoning Whowin |
| 1981 | Bayi | Shandong Taishan |
| 1982 | Beijing Guoan | Shandong Taishan |
| 1983 | — | — |
| 1984 | Beijing Guoan | Tianjin Jinmen Tiger |
| 1985 | Liaoning Whowin | Bayi |
| 1986 | Bayi | Wuhan Optics Valley |
| 1987 | Liaoning Whowin | Tianjin Jinmen Tiger |
| 1988 | Liaoning Whowin | China B |
| 1989 | China B | Liaoning Whowin |
| 1990 | Liaoning Whowin | Bayi |
| 1991 | Liaoning Whowin | Shanghai Shenhua |
| 1992 | Liaoning Whowin | Guangzhou FC |
| 1993 | Liaoning Whowin | Guangdong Hongyuan |
| 1994 | Dalian Shide | Guangzhou FC |
| 1995 | Shanghai Shenhua | Beijing Guoan |
| 1996 | Dalian Shide | Shanghai Shenhua |
| 1997 | Dalian Shide | Shanghai Shenhua |
| 1998 | Dalian Shide | Shanghai Shenhua |
| 1999 | Shandong Taishan | Liaoning Whowin |
| 2000 | Dalian Shide | Shanghai Shenhua |
| 2001 | Dalian Shide | Shanghai Shenhua |
| 2002 | Dalian Shide | Shenzhen FC |
| 2003 | — | — |
| 2004 | Shenzhen FC | Shandong Taishan |
| 2005 | Dalian Shide | Shanghai Shenhua |
| 2006 | Shandong Taishan | Shanghai Shenhua |
| 2007 | Changchun Yatai | Beijing Guoan |
| 2008 | Shandong Taishan | Shanghai Shenhua |
| 2009 | Beijing Guoan | Changchun Yatai |
| 2010 | Shandong Taishan | Tianjin Jinmen Tiger |
| 2011 | Guangzhou FC | Beijing Guoan |
| 2012 | Guangzhou FC | Jiangsu FC |
| 2013 | Guangzhou FC | Shandong Taishan |
| 2014 | Guangzhou FC | Beijing Guoan |
| 2015 | Guangzhou FC | Shanghai Port |
| 2016 | Guangzhou FC | Jiangsu FC |
| 2017 | Guangzhou FC | Shanghai Port |
| 2018 | Shanghai Port | Guangzhou FC |
| 2019 | Guangzhou FC | Beijing Guoan |
| 2020 | Jiangsu FC | Guangzhou FC |
| 2021 | Shandong Taishan | Shanghai Port |
| 2022 | Wuhan Three Towns | Shandong Taishan |
| 2023 | Shanghai Port | Shandong Taishan |
| 2024 | Shanghai Port | Shanghai Shenhua |
| 2025 | Shanghai Port | Shanghai Shenhua |
| 2026 | Dalian Yingbo | Chengdu Rongcheng |

**Rebaixados marcados na classificação:** 51 em 28 edições (só onde a tabela publicada marca a queda); quem mais caiu: Qingdao Hainiu (3), Liaoning Whowin (3), Shenzhen FC (3), Guangzhou FC (3), Guangzhou City (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2004: Dalian Shide -6
- 2004: Beijing Guoan -3
- 2009: Shenzhen FC -3
- 2013: Shanghai Shenhua -6
- 2013: Tianjin Jinmen Tiger -6
- 2022: Shanghai Shenhua -6
- 2022: Wuhan Yangtze River -9
- 2022: Hebei FC -9
- 2026: Beijing Guoan -5
- 2026: Shandong Taishan -6
- 2026: Shanghai Port -5
- 2026: Shanghai Shenhua -10
- 2026: Zhejiang FC -5
- 2026: Tianjin Jinmen Tiger -10
- 2026: Henan FC -6
- 2026: Wuhan Three Towns -5
- 2026: Qingdao Hainiu -7

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/chn-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **2002 · 1:** «Shanghai Zhongyuan H,    0-1» → «Shanghai Zhongyuan H.    0-1»: a RSSSF (china02, rodada 22) escreve "Shanghai Zhongyuan H," com vírgula; sem o conserto falta o Shanghai Zhongyuan Huili 0-1 Dalian Shide (15/09/2002), que o Soccerway confirma (Round 22, Beijing Renhe 0-1 Dalian Shide) e que a tabela da RSSSF já conta (CHN1-010)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 1)

- **1997:** a tabela da RSSSF conta o Yanbian Funde 3-1 Bayi (Yanbian 23-23, Bayi 22-34); fica o 2-0 do ogol, do transfermarkt e da tabela da Wikipédia zh, e a classificação usa os gols dela (Yanbian 22-22, Bayi 21-33; CHN1-011)

### Jogos decididos fora de campo (placar oficial; o de campo no gols_texto) (`AWD`, 2)

- **2004 · Guangzhou City · Beijing Guoan:** [gm = 3, gv = 0, campo = (1, 1)] abandonado com 1-1 aos 80': o Beijing saiu de campo em protesto contra a arbitragem (RSSSF china04: "Beijing walked off at 1-1 in 80'"; Wikipédia en 2004 Chinese Super League) (CHN1-015)
- **2004 · Dalian Shide · Guangzhou City:** [gm = 0, gv = 3, campo = (2, 2)] abandonado com 2-2 aos 85': o Dalian saiu de campo em protesto contra a arbitragem (RSSSF china04: "Dalian walked off at 2-2 in 85'"; Wikipédia en 2004 Chinese Super League) (CHN1-015)

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 37)

- **2022 · 2022-12-23 · Shanghai Shenhua · Cangzhou Mighty Lions:** [mandante = Cangzhou Mighty Lions, visitante = Shanghai Shenhua, gm = 0, gv = 3] o ogol inverte o mando (Shanghai Shenhua 3-0 Cangzhou); a RSSSF (china2022) e a matriz da Wikipédia dão Cangzhou 0-3 Shanghai Shenhua, e o Shenhua 1-2 Cangzhou é o outro jogo do par
- **1997 · 1997-11-30 · Yanbian Funde · Bayi:** [gm = 2, gv = 0] fica o 2-0 do ogol: o transfermarkt (gesamtspielplan CSL 1996, 30/11/1997 Yanbian 2:0 Bayi) e a tabela de 1997 da Wikipédia zh (中国足球甲级A组联赛: Yanbian 22-22, Bayi 21-33) fecham com ele; a RSSSF (china97) dá 3-1, e a tabela dela conta o 3-1 (CHN1-011)
- **2005 · 2005-04-30 · Beijing Chengfeng · Wuhan Optics Valley:** [mandante = Wuhan Optics Valley, visitante = Beijing Chengfeng, gm = 3, gv = 2] mando invertido no ogol (Beijing Chengfeng x Wuhan Optics Valley): a RSSSF (china05, rodada 6: Wuhan Huanghelou 3-2 Shanghai International) dá o Wuhan em casa, e o returno (31/08) o Soccerway confirma com o Shanghai International em casa (CHN1-008)
- **2005 · 2005-08-31 · Wuhan Optics Valley · Beijing Chengfeng:** [mandante = Beijing Chengfeng, visitante = Wuhan Optics Valley, gm = 0, gv = 0] mando invertido no ogol (Wuhan Optics Valley x Beijing Chengfeng): a RSSSF (china05, rodada 19: Shanghai International 0-0 Wuhan) e o Soccerway (31/08/2005 Beijing Renhe 0-0 Wuhan FC) dão o Shanghai International em casa (CHN1-008)
- **2005 · 2005-05-14 · Sichuan First City · Beijing Chengfeng:** [mandante = Beijing Chengfeng, visitante = Sichuan First City, gm = 1, gv = 1] mando invertido no ogol (Sichuan First City x Beijing Chengfeng): a RSSSF (china05, rodada 9: Shanghai International 1-1 Sichuan Guancheng) dá o Shanghai International em casa; o ogol põe o Sichuan em casa nos dois jogos do par, e o returno (17/09, Sichuan 1-3) o Soccerway confirma com o Sichuan em casa (CHN1-008)
- **2007 · 2007-03-11 · Shandong Taishan · Shanghai Shenhua:** [mandante = Shanghai Shenhua, visitante = Shandong Taishan, gm = 1, gv = 0] mando invertido no ogol (Shandong Taishan x Shanghai Shenhua): a RSSSF (china07, rodada 2: Shanghai Shenhua 1-0 Shandong Luneng) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Shenhua em casa (CHN1-008)
- **2007 · 2007-03-11 · Zhejiang FC · Guangzhou City:** [mandante = Guangzhou City, visitante = Zhejiang FC, gm = 3, gv = 2] mando invertido no ogol (Zhejiang FC x Guangzhou City): a RSSSF (china07, rodada 2: Changsha Ginde 3-2 Zhejiang) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Changsha Ginde em casa (CHN1-008)
- **2007 · 2007-06-16 · Zhejiang FC · Dalian Shide:** [mandante = Dalian Shide, visitante = Zhejiang FC, gm = 1, gv = 3] mando invertido no ogol (Zhejiang FC x Dalian Shide): a RSSSF (china07, rodada 13: Dalian Shide 1-3 Zhejiang) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Dalian em casa (CHN1-008)
- **2007 · 2007-04-11 · Dalian Shide · Zhejiang FC:** [mandante = Zhejiang FC, visitante = Dalian Shide, gm = 1, gv = 1, data = 2007-11-04] mando invertido no ogol (Dalian Shide x Zhejiang FC): a RSSSF (china07, rodada 28 [Nov 4]: Zhejiang 1-1 Dalian) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2006) dão o Zhejiang em casa em 04/11/2007; o ogol troca o dia e o mês (11/04) (CHN1-008)
- **2009 · 2009-06-28 · Guangzhou City · Shandong Taishan:** [mandante = Shandong Taishan, visitante = Guangzhou City, gm = 1, gv = 1, data = 2009-06-27] mando invertido no ogol (Guangzhou City x Shandong Taishan): a RSSSF (china09, rodada 13 [Jun 27]: Shandong 1-1 Changsha Ginde) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2008) dão o Shandong em casa em 27/06/2009 (CHN1-008)
- **2009 · 2009-10-17 · Shandong Taishan · Guangzhou City:** [mandante = Guangzhou City, visitante = Shandong Taishan, gm = 1, gv = 1] mando invertido no ogol (Shandong Taishan x Guangzhou City): a RSSSF (china09, rodada 28: Changsha 1-1 Shandong) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2008) dão o Changsha Ginde em casa (CHN1-008)
- **2011 · 2011-04-02 · Changchun Yatai · Henan FC:** [mandante = Henan FC, visitante = Changchun Yatai, gm = 0, gv = 1] mando invertido no ogol (Changchun Yatai x Henan FC): o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2010: 02/04/2011 Henan Jianye 0:1 Changchun) dá o Henan em casa, e a matriz de resultados da Wikipédia en (2011 Chinese Super League) dá Changchun 0-0 Henan, que é o jogo de 10/07; o ogol põe o Changchun em casa nos dois (CHN1-008)
- **1996 · 1996-09-08 · Shenzhen FC · Shanghai Shenhua:** [data = 1996-09-10] data do ogol (1996-09-08) errada: a RSSSF (china96) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1995) dão 10/09/1996 (CHN1-009)
- **2005 · 2005-09-11 · Shenzhen FC · Dalian Shide:** [data = 2005-09-09] data do ogol (2005-09-11) errada: a RSSSF (china05, rodada 21) e o Soccerway (Round 21, 09/09/2005) dão 09/09/2005 (CHN1-009)
- **2008 · 2008-09-07 · Beijing Guoan · Dalian Shide:** [data = 2008-10-26] data do ogol (2008-09-07) errada: a RSSSF (china08, rodada 24) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2007) dão 26/10/2008; com a data do ogol o par jogava em dias seguidos (06 e 07/09) (CHN1-009)
- **2008 · 2008-10-19 · Changchun Yatai · Guangzhou FC:** [data = 2008-10-11] data do ogol (2008-10-19) errada: a RSSSF (china08, rodada 21) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2007) dão 11/10/2008; com a data do ogol os dois clubes jogavam em dias seguidos (18 e 19/10) (CHN1-009)
- **2008 · 2008-10-19 · Chengdu Tiancheng · Tianjin Jinmen Tiger:** [data = 2008-10-11] data do ogol (2008-10-19) errada: a RSSSF (china08, rodada 21) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2007) dão 11/10/2008; com a data do ogol os dois clubes jogavam em dias seguidos (18 e 19/10) (CHN1-009)
- **2018 · 2018-08-26 · Tianjin Tianhai · Guizhou FC:** [data = 2018-08-24] data do ogol (2018-08-26) errada: a RSSSF (china2018, rodada 20) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2017) dão 24/08/2018 (CHN1-009)
- **2022 · 2022-11-09 · Tianjin Jinmen Tiger · Guangzhou City:** [data = 2022-11-30] data do ogol (2022-11-09) errada: a RSSSF (china2022, rodada 28) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2021) dão 30/11/2022; com a data do ogol o Guangzhou City jogava em dias seguidos (08 e 09/11) (CHN1-009)
- **2024 · 2024-08-25 · Wuhan Three Towns · Chengdu Rongcheng:** [data = 2024-07-20] data do ogol (2024-08-25) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 20/07/2024 (CHN1-009)
- **2024 · 2024-08-24 · Henan FC · Zhejiang FC:** [data = 2024-07-21] data do ogol (2024-08-24) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009)
- **2024 · 2024-08-24 · Nantong Zhiyun · Shandong Taishan:** [data = 2024-07-21] data do ogol (2024-08-24) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009)
- **2024 · 2024-08-24 · Shenzhen Peng City · Changchun Yatai:** [data = 2024-07-21] data do ogol (2024-08-24) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009)
- **2024 · 2024-08-25 · Beijing Guoan · Tianjin Jinmen Tiger:** [data = 2024-07-21] data do ogol (2024-08-25) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009)
- **2024 · 2024-08-25 · Qingdao West Coast · Meizhou Hakka:** [data = 2024-07-21] data do ogol (2024-08-25) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024 (CHN1-009)
- **2024 · 2024-07-27 · Shanghai Port · Qingdao Hainiu:** [data = 2024-07-21] data do ogol (2024-07-27) errada: a rodada 24 inteira: a RSSSF (china2024) e o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2023) dão 21/07/2024; com a data do ogol os dois clubes jogavam em dias seguidos (CHN1-009)
- **2025 · 2025-08-30 · Dalian Yingbo · Qingdao West Coast:** [data = 2025-10-04] data do ogol (2025-08-30) errada: o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/2024) e o Soccerway (Round 23) dão 04/10/2025 (a RSSSF não tem os jogos de 2025) (CHN1-009)
- **1999 · None · Wuhan Optics Valley · Shandong Taishan:** [data = 1999-07-04] o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 04/07/1999, e a RSSSF (china99) dá a rodada 13 na mesma data (CHN1-014)
- **1999 · None · Sichuan First City · Guangzhou City:** [data = 1999-07-18] o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014)
- **1999 · None · Liaoning Whowin · Dalian Shide:** [data = 1999-07-18] o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014)
- **1999 · None · Yanbian Funde · Guangzhou Matsunichi:** [data = 1999-07-18] o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014)
- **1999 · None · Shandong Taishan · Qingdao Hainiu:** [data = 1999-07-18] o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014)
- **1999 · None · Wuhan Optics Valley · Chongqing Liangjiang Athletic:** [data = 1999-07-18] o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014)
- **1999 · None · Beijing Guoan · Shenzhen FC:** [data = 1999-07-18] o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014)
- **1999 · None · Tianjin Jinmen Tiger · Shanghai Shenhua:** [data = 1999-07-18] o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 18/07/1999, e a RSSSF (china99) dá a rodada 14 na mesma data (CHN1-014)
- **1999 · None · Chongqing Liangjiang Athletic · Shandong Taishan:** [data = 1999-08-29] o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 29/08/1999, e a RSSSF (china99) dá a rodada 20 na mesma data (CHN1-014); o placar fica 0-0 (ogol, RSSSF rodada 20 e transfermarkt, rodada 20: Vanguard Huandao 0:0 Shandong Luneng); o Chongqing 0-1 Shandong da rodada 13 da RSSSF é o Wuhan 0-1 Shandong (o transfermarkt dá Wuhan Hongtao 0:1 Shandong em 04/07/1999)
- **1999 · None · Shandong Taishan · Wuhan Optics Valley:** [data = 1999-12-05] o ogol não tem a data; o transfermarkt (https://www.transfermarkt.com/chinese-super-league/gesamtspielplan/wettbewerb/CSL/saison_id/1998) dá 05/12/1999, e a RSSSF (china99) dá a rodada 26 na mesma data (CHN1-014)

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 1)

- **2004 · Beijing Hongdeng:** [clube = Beijing Guoan] o ogol põe o "Beijing Hongdeng" na Super League de 2004; quem jogou foi o Beijing Guoan ("Beijing Hyundai Cars" na tabela da RSSSF, china04), que falta na edição do ogol

### Identidade dos clubes

Regras em `coleta/chn-1/clubes_chn.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga chinesa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem "F.C."
quando o nome tem outra palavra ("Beijing Guoan"; "Shenzhen FC", "Henan FC" e "Zhejiang FC" ficam com o FC, como no
artigo). Os nomes de patrocínio mudam quase todo ano (Dalian Wanda, Dalian Shide, Dalian Haichang; Shandong Taishan,
Shandong Luneng; Liaoning Far East, Fushun, Bird, Zhongshun, Zhongyu, Hongyun, Whowin...): todos apontam para o clube.

Identidade (regra D-29 a: troca de nome ou de patrocínio é o mesmo clube; mudança de cidade é o mesmo clube, com a
cidade de cada época na observação; a compra da vaga e a refundação geram outro clube). Do agente, pelos artigos dos
clubes na Wikipédia em inglês (data/coleta/chn-1/wikipedia/clubes/, consulta de 16/12/2026, com as listas de nomes de
cada um) e pelo código do clube no ogol (o mesmo código passa por todos os nomes):
- mudança de cidade, o mesmo clube: Beijing Chengfeng = Shanghai Pudong (1995) = Shanghai Zhongyuan Huili = Shanghai
  International (2003) = Xi'an Chanba (2006) = Shaanxi Chanba/Baorong/Zhongxin/Renhe = Guizhou Renhe (2012) = Beijing
  Renhe (2016; desfeito em 2021); Guangzhou City = Shenyang Liuyao/Haishi/Ginde = Changsha Ginde (2007) = Guangzhou R&F
  (2011; a compra de 2011, pela Mazamba e depois pela R&F, foi do clube inteiro, com o registro: um clube só, decisão
  D-156 A do Guilherme, 16/12/2026, CHN1-019); a cidade de cada época vai na observação da classificação
  (explicacoes.CIDADE_EPOCA, D-29 a 1); Chongqing Liangjiang Athletic = Wuhan Qianwei = Qianwei Huandao = Chongqing Longxin/Lifan/Qiche/SWM/Dangdai;
  Shanghai Shenxin = Nanchang Bayi Hengyuan = Nanchang Hengyuan; Shanghai United = Zhuhai/Shanghai Zobon (2005);
  Harbin Guoli = Shaanxi Guoli; Yanbian Funde = Jilin Samsung (1994) = Yanbian Hyundai/Aodong = Jilin Aodong; o
  Liaoning foi "Beijing Sanyuan" no fim de 2003 (RSSSF, china03: "Liaoning were renamed Beijing Sanyuan");
- troca de nome, o mesmo clube: Guangzhou FC = Guangzhou Apollo = Xiangxue = Pharmaceutical = Evergrande (desfeito em
  2025); Shanghai Port = Shanghai East Asia = SIPG; Shandong Taishan = Jinan Taishan = Shandong Luneng; Tianjin Jinmen
  Tiger = Tianjin FC/Samsung/Lifei = Tianjin TEDA; Shenzhen FC = Feiyada = Ping'an = Jianlibao = Kingway = Shangqingyin
  = Xiangxue = Ruby (desfeito em 2024); Zhejiang FC = Zhejiang Greentown/Lucheng = Hangzhou Greentown; Henan FC =
  Henan (a seleção da província, 1973 a 1990) = Henan Construction/Jianye/Siwu = Henan Songshan Longmen; Jiangsu FC = Jiangsu Maint = Sainty = Suning (desfeito em
  2021); Sichuan First City = Sichuan Quanxing = Dahe = Guancheng; Wuhan Optics Valley = Wuhan Yaqi/Hongtao K/
  Hongjinlong/Huanghelou/Guanggu; Wuhan Yangtze River = Wuhan Zall = Wuhan FC; Qingdao Hainiu = Etsong Hainiu =
  Qingdao Beer/Hademen/Beilaite/Zhongneng/Jonoon; Cangzhou Mighty Lions = Shijiazhuang Yongchang/Ever Bright; Tianjin
  Tianhai = Tianjin Quanjian; Guizhou FC = Guizhou Hengfeng (Zhicheng); Dalian Shide = Dalian Wanda = Haichang; Dalian
  Professional = Dalian Aerbin = Yifang = Pro; Bayi = August 1st = Army August 1st (Zhenbang, Xiangtan); Chengdu
  Tiancheng = Chengdu Blades; Xiamen Blue Lions = Xiamen Xiaxin = Lanshi; Yunnan Hongta; Guangzhou Matsunichi =
  Guangzhou Songri;
- separados: Dalian Shide (desfeito em 2012) ≠ Dalian Professional (refundado em 2009 pelo Aerbin) ≠ Dalian Yingbo
  (2021); Guangzhou FC ≠ Guangzhou City ≠ Guangzhou Matsunichi; Guangdong Hongyuan (desfeito em 2001; vendeu a vaga)
  separado do resto; Shanghai Shenhua ≠ Shanghai Port ≠ Shanghai Shenxin ≠ Shanghai United ≠ Beijing Chengfeng; Qingdao
  Hainiu ≠ Qingdao FC (Huanghai, 2013-2022) ≠ Qingdao West Coast; Liaoning Whowin (desfeito em 2020) ≠ Liaoning
  Tieren; Wuhan Optics Valley ≠ Wuhan Yangtze River ≠ Wuhan Three Towns; Chongqing Liangjiang Athletic ≠ Chongqing
  Tonglianglong; Tianjin Jinmen Tiger ≠ Tianjin Tianhai;
- grafias erradas da RSSSF: "Guangzhou Xiangxue" (2008, rodada 30) é o Shenzhen Xiangxue; "Shangdong", "Sichuang",
  "Shenznen", "Yabian", "Chongqing Ligan/Lijun Xinganjue", "Liaoning Hunyong" (Hongyun), "Shanghai Zhongyuan H.".
```

## 8. O que não deu para coletar

- **Fora do pacote:** a copa (FA Cup), a supercopa, a 2ª e a 3ª divisão (Jia-B, China League One e Two), a repescagem e o jogo das estrelas (2006).
- **Edições sem jogos:** 19 (1957, 1958, 1964, 1965, 1966, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1989, 1990, 1991, 1992) (de 1951 a 1992 a RSSSF quase só tem as tabelas: entram a classificação e as tabelas dos grupos; pontos com meio ponto de bônus, 1988, ficam vazios, com o valor na observação). Os quadros do zuqiuziliao de ida e volta (1978, 1989, 1991, 1992) fecham com a tabela da RSSSF, mas não dizem o mando: ficam fora. 1963: o 11º e o 12º (Shanghai e Bayi, sem ordem entre os dois) entram sem os números.
- **Edições sem jogos** (19): 1957, 1958, 1964, 1965, 1966, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1989, 1990, 1991, 1992.
- **Décadas com menos da metade dos gols com autor:** 1950s, 1960s, 1970s, 1980s, 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1950s, 1960s, 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- De 1951 a 1992 faltam jogos: 1955, 1957, 1958, 1964 a 1966, 1978 a 1987 e 1989 a 1992. Os quadros do zuqiuziliao não fecham com a RSSSF ou não existem, e os de ida e volta (1978, 1989, 1991, 1992) fecham, mas não dizem o mando. Faltam também os autores dos gols do zuqiuziliao, que estão nas células sem o lado. A classificação de 1953 continua só com o pódio. As de 1961 (do 10º em diante), 1976 e 1983 não existem como ranking nacional: o zuqiuziliao também só dá a posição em cada sede. Divergências que não apliquei: 1953 (vice, ver a proposta) e 1955, onde o zuqiuziliao põe o East China SI em 5º (1:0 no desempate) e a RSSSF põe o North East SI (1-1 e 1-0 na repetição). Fonte que resolveria: o arquivo da CFA ou o Zhongguo Zuqiu Yundongshi.
- Autores dos gols: de 1994 a 2000 há poucos lances no transfermarkt (só 51 a 87 gols com autor por temporada). De 2002 a 2005 o transfermarkt não tem os jogos. Em 2008 faltam 96 gols, e em 2020 faltam os 48 jogos da segunda fase (o transfermarkt só tem a primeira). Os artilheiros de 1994 a 2000, 2008 e 2020 ficam sem soma. Cartões: o transfermarkt só mostra os vermelhos, e ficaram fora (como no ksa-1). Estádio: sem fonte. Fonte que resolveria: o site da CSL (csl-china.com, fora do ar), o sina.com.cn ou o FBref.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/chn-1.md`):

- CHN1-001 (alta) B classificação (pontos) — 2026: Wikipédia en 2026 Chinese Super League: startpoints BJG -5, HEN -6, QDH -7, SDT -6, SHP -5, SHS -10, TJT -10, WTT -5, ZHJ -5 ("points deducted for violation of sports ethics ... improper transactions", nota da CFA de 29/
- CHN1-002 (media) B rebaixados sem marca (herdado de THA1-015 / MAS1-003 / AUS1-007 / UZB1-012) — 2000, 2003, 2021: RSSSF china00 (linha tracejada antes do 13º) e Wikipédia zh 2001年中国足球甲A联赛 ("降级球队: 厦门厦新, 吉林敖东"); RSSSF china03 ("Chongqing Lifan Xinganjue ... Relegated / Army August 1st Xiangtan ... Relegated / Shaanxi Lijun Guoli ... R
- CHN1-003 (media) B rebaixado em campo e readmitido (D-18 d) — 2020 (marca a mais); 2003, 2019, 2021, 2024 (nota): Wikipédia en 2021 ("Cangzhou Mighty Lions were reprieved from relegation after finishing bottom in the previous season due to the dissolution of Jiangsu"); Wikipédia zh 中国足球超级联赛 (Shijiazhuang não aparece entre os rebaixa
- CHN1-004 (baixa) B saídas sem nota (herdado de THA1-016 / MAS1-013 / AUS1-008) — várias: Wikipédia zh 中国足球超级联赛, "歷屆降級或取消資格的球隊" (notas 2 e 5: "并入上海申花", "因赛季末解散而取消资格"); RSSSF china2019, china2022 ("Dissolved"), china2024 | SUGESTÃO: observação por clube na classificação ("desfeito depois da temporada", "fundid
- CHN1-005 (baixa) B punições sem motivo (herdado de THA1-017 / AUS1-010) — 2004, 2009, 2013, 2022: Wikipédia en: 2004 "Beijing Hyundai were deducted 3 points for walking off to protest the refereeing" / Dalian Shide -6 pelo mesmo motivo; 2009 "Shenzhen were docked 3 points for wearing the wrong kits ... one-hour delay
- CHN1-006 (media) B classificação (ordem de empatados) — 2014: Confronto direto no próprio pacote: Changchun 2-3 Zhejiang (20/07) e Zhejiang 1-1 Changchun (02/11): Zhejiang 4 pontos x 1 (1º critério da CSL); Wikipédia en 2014 (team12=HZ, team13=CC) e transfermarkt (tabela final) põe
- CHN1-007 (baixa) B campanhas cassadas em 2013 (nota) — 1999, 2003: Wikipédia zh 1999年中国足球甲A联赛 e 2003年中国足球甲A联赛, notas da tabela: "中国足协2013年2月18日收回...俱乐部...全部奖项" (fonte: Sina, 18/02/2013, http://slide.sports.sina.com.cn/n/slide_2_789_42024.html) | SUGESTÃO: manter as posições (como a RSSS
- CHN1-008 (media) C mando invertido do ogol (herdado de THA1-007 / AUS1-031) — 2005, 2007, 2009, 2011: RSSSF china05 (Round 6 [Apr 30] Wuhan Huanghelou 3-2 Shanghai International; Round 19 [Aug 31] Shanghai International 0-0 Wuhan) + Soccerway 2005 (31/08 Beijing Renhe 0-0 Wuhan); RSSSF china07 (Round 2 [Mar 11] Shanghai 
- CHN1-009 (media) C datas contra duas fontes (herdado de THA1-009 / MAS1-007 / AUS1-011 / UZB1-006) — 1996, 2005, 2007, 2008, 2009, 2018, 2022, 2024, 2025: RSSSF + transfermarkt (13 jogos), RSSSF + Soccerway (2005), RSSSF + transfermarkt (2007 Round 28 [Nov 4]; 2009 Round 13 [Jun 27]), transfermarkt + Soccerway (2025, Round 23 em 04/10) | SUGESTÃO: 1996-09-10; 2005-09-09; 2
- CHN1-010 (media) C jogo que falta e mando (RSSSF) — 2002: RSSSF china02 ("Shanghai Zhongyuan H,	0-1	Dalian Shide"); Soccerway 2002 (Round 22, 15/09/2002 Beijing Renhe 0-1 Dalian Shide; e 28/08/2002 Beijing Renhe 2-0 Shaanxi Guoli, Round 19) | SUGESTÃO: incluir 2002-09-15 Beijin
- CHN1-011 (media) C placar (RSSSF x 3 fontes) — 1997: ogol, transfermarkt (30/11/1997 Yanbian 2:0 Bayi) e a tabela da Wikipédia zh (中国足球甲级A组联赛, 1997: 延边敖东 22-22, 八一 21-33; o pacote tem 23-23 e 22-34) dão 2-0 | SUGESTÃO: 2-0, e na classificação de 1997 Yanbian Funde 22-22 e 
- CHN1-012 (media) D artilheiros (D-75) — 2001, 2002, 2005, 2009: Wikipédia zh 2001年中国足球甲A联赛 (射手榜 e 金靴奖: 郝海东 16); Wikipédia en 2002 (Top scorers: Tiago, Shenzhen Ping'an, e Li Jinyu, Liaoning Bird, 16); Wikipédia en 2005 e zh 中国足球超级联赛 (金靴: Jelić 21); en 2009 e zh ("Hernán Barcos, Shang
- CHN1-013 (baixa) C hora (herdado de THA1-012 / MAS1-016 / AUS1-013) — 1994 a 2026: Wikipédia en 2021 e 2026 (jogos às 15:30 e 19:35 UTC+8); ogol (fuso de Brasília) | SUGESTÃO: hora local = hora do ogol + 11 h (conferir os meses do horário de verão de Brasília, até 2018, em que a diferença é 10 h); vazi
- CHN1-014 (baixa) C datas que faltam — 1999: transfermarkt 1999: 04/07/1999, 18/07/1999 (os 7), 29/08/1999 e 05/12/1999 | SUGESTÃO: essas datas, com aviso de fonte única (ou conferir no zh/Sina antes); fonte: https://www.transfermarkt.com/chinese-super-league/gesam
- CHN1-015 (baixa) C observação de jogos dados — 1997, 2004, 2022: RSSSF china04 ("Beijing walked off at 1-1 in 80'"; "Dalian walked off at 2-2 in 85'"); RSSSF china2022 (Round 33 [Dec 27]: "awd ... [awarded 3-0]", sem placar de campo); RSSSF china97 ("Qianwei awarded 3-0; originally 1-
- CHN1-016 (baixa) B clube excluído (regra do RSA1-006 / AUS1-009) — 2008: RSSSF china08 ("all their matches ... are awarded 0-3 against them"); Wikipédia zh 中国足球超级联赛, nota 3 ("因退出联赛被中国足协取消资格，不能参加甲级联赛"); transfermarkt 2008 (30 jogos 3-0/0-3) | SUGESTÃO: observação na linha: "excluído em setembr
- CHN1-017 (baixa) E cidade de cada época (D-29 a 1) — -: Wikipédia en (artigos dos clubes baixados pela coleta: Beijing_Chengfeng_F.C., Guangzhou_City_F.C., Harbin_Guoli_F.C. "Founded ... as Shaanxi National Power F.C. in Xi'an") e RSSSF (cidade entre parênteses) | SUGESTÃO: c
- CHN1-019 (baixa) E identidade dos clubes (decisão CHN1-D1) — 1994-2022: Wikipédia zh 广州城足球俱乐部 (成立: 1986 沈阳足球队; 1995 职业化改制; 2011-06-25 迁往广州); Wikipédia en Guangzhou City F.C. (infobox "founded 2011", mas o texto conta a história desde 1986: "The club was bought by ... Guangzhou R&F who moved 

## 10. Arquivos e comandos

Código em `coleta/chn-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga chinesa no ogol ("china-super-league", id 117) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga chinesa para data/coleta/chn-1/rsssf/: a lista de campeões (chinachamp.html), a |
| `baixar_tm_gols.py` | Baixa as rodadas ("spieltag") da liga chinesa no transfermarkt (CSL) e tira de cada jogo os autores dos gols, para |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/chn-1/wikipedia/: |
| `baixar_zuqiuziliao.py` | Baixa do Web Archive as páginas da 1ª divisão chinesa do 中文足球资料大全 (zuqiuziliao.cn, "Chinese football data", |
| `campeoes.py` | Campeão de cada temporada da liga chinesa pela lista da RSSSF (data/coleta/chn-1/rsssf/chinachamp.html: "1994 |
| `clubes_chn.py` | Identidade dos clubes da liga chinesa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga chinesa, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga chinesa, já com o nome de exibição dos clubes (clubes_chn.py). A temporada é o |
| `historico.py` | Edições de 1951 a 1993 da liga chinesa (parte 2 do escopo de 16/12/2026), no formato das de 1994 em diante |
| `importar.py` | Monta o pacote do Campeonato Chinês (chn-1) em data/coleta/chn-1/pacote/. |
| `ler_hist.py` | Lê as temporadas de 1951 a 1993 da liga chinesa na RSSSF (parte 2 do escopo de 16/12/2026): de 1951 a 1989 a página |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga chinesa (data/coleta/chn-1/rsssf/chinaNN.html até 2009 e chinaNNNN.html de 2010 em |
| `ler_zuqiuziliao.py` | Lê os quadros de resultados (战绩表) das páginas do zuqiuziliao.cn (Web Archive; baixar_zuqiuziliao.py), de 1951 a |
| `nomes_tm.py` | Nome dos jogadores chineses do transfermarkt na ordem chinesa (sobrenome primeiro), como a RSSSF e a Wikipédia |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/chn-1.md) a partir do pacote e de data/coleta/chn-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/chn-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-chn-1/`.
- Pacote: `data/coleta/chn-1/pacote/`; relatório: `docs/coleta/chn-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/chn-1/baixar_ogol.py
python coleta/chn-1/baixar_rsssf.py
python coleta/chn-1/baixar_tm_gols.py
python coleta/chn-1/baixar_wikipedia.py
python coleta/chn-1/baixar_zuqiuziliao.py
python coleta/chn-1/importar.py
python coleta/chn-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py chn-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

