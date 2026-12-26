# Campeonato Islandês (`isl-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/isl-1/pacote/` e do importador `coleta/isl-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/isl-1.md`.

## 1. O que temos

- **Edições:** 115, de 1912 a 2026.
- **Jogos:** 6538; **gols:** 20527; **gols com autor:** 10215 (50%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 32; **artilheiros:** 71 temporadas com artilheiro (375 linhas, com empates).
- **Classificação final:** 115 temporadas; **rodada a rodada:** 70 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1824 linhas, de 223 tabelas.
- **Observação da competição:** A 1ª divisão da Islândia desde 1912: a Úrvalsdeild (a "Besta deild karla" desde 2022). Até 1954, todos os jogos em Reykjavík; 1913 e 1914 com um só inscrito (o Fram, campeão sem jogos); 1929 em eliminatória; 2020 interrompido pela covid.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero: "liga-islandesa"): base dos jogos em 1955, 1956 e desde 1970, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as outras edições vêm vazias); calendários em `data/cache/ogol-isl-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1912 a 1954 e de 1957 a 1969; depois, conferência jogo a jogo), as tabelas (ordem oficial, punições, notas), as fichas dos desempates e da final de 1953 e os {{OneLegResult}} de 1929;
- RSSSF: a ijshist.html (as tabelas de 1912 a 1998, os desempates e os jogos de 1929), a página de cada temporada desde 1955 (tablesi/ijs55.html a ijs2026.html: as tabelas desde 1999, os jogos rodada a rodada com a data e os autores dos gols, de 1982 a 2010 e desde 2019; nos anos sem o ogol, a rodada, a data e o 3º placar dos jogos da matriz; nos do ogol, voto na conferência), a lista de campeões (ijschamp.html) e a de artilheiros (ijstops.html).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira. Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (até 1954 não havia 2ª divisão: ninguém caiu). Pontos: 2 por vitória até 1983, 3 desde 1984. Os desempates depois da tabela entre clubes da 1ª divisão (título, rebaixamento, vaga europeia) ficam na fase "Desempate", fora dos números da liga.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 118 tabelas, confronto direto em 0, número de vitórias em 2, média de pontos por jogo em 1).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 211 tabelas fecham com os jogos e 31 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1913, 1914, 1918, 1924, 1925, 1929, 1934, 1936, 1943, 1953, 1960, 1961, 1962, 1967, 1979, 1996.
- Temporadas com alguma tabela divergente: 1912, 1918, 1924, 1925, 1934, 1936, 1942, 1943, 1950, 1960, 1961, 1962, 1967, 1979, 1982, 1996, 1999, 2000, 2001.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1910s | 26 | 4% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1920s | 57 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1930s | 69 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1940s | 92 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1950s | 138 | 67% | 0% | 54% | 0% | 0% | 0% | 0% | 1% | 0.0 |
| 1960s | 318 | 100% | 0% | 98% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 684 | 100% | 0% | 91% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 901 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 68% | 0.0 |
| 1990s | 900 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 48% | 0.0 |
| 2000s | 984 | 100% | 51% | 100% | 0% | 0% | 0% | 0% | 98% | 0.0 |
| 2010s | 1320 | 100% | 98% | 100% | 0% | 0% | 0% | 0% | 21% | 0.0 |
| 2020s | 1049 | 100% | 100% | 86% | 0% | 0% | 0% | 0% | 98% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1913 a 1914: 1 clubes
- 1912 a 1917: 3 clubes
- 1918 a 1919: 4 clubes
- 1920 a 1922: 3 clubes
- 1923 a 1925: 4 clubes
- 1926: 5 clubes
- 1927: 4 clubes
- 1928: 3 clubes
- 1929: 6 clubes
- 1930: 5 clubes
- 1931: 4 clubes
- 1932: 5 clubes
- 1933: 4 clubes
- 1934: 5 clubes
- 1935 a 1936: 4 clubes
- 1937: 3 clubes
- 1938 a 1940: 4 clubes
- 1941 a 1943: 5 clubes
- 1944 a 1945: 4 clubes
- 1946: 6 clubes
- 1947: 5 clubes
- 1948: 4 clubes
- 1949 a 1952: 5 clubes
- 1953 a 1968: 6 clubes
- 1969: 7 clubes
- 1970 a 1975: 8 clubes
- 1976: 9 clubes
- 1977 a 2007: 10 clubes
- 2008 a 2026: 12 clubes

**Pontos por vitória:**

- 1913 a 1983: 2
- 1984 a 2026: 3

**Nome oficial:**

- 1913 a 1954: Íslandsmót
- 1955 a 1996: 1. deild
- 1997 a 2021: Úrvalsdeild
- 2022 a 2026: Besta deild karla

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1912: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1916: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1926: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1929: Eliminatória (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1942: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1949: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1953: Primeira fase (grupos, pontos_corridos); Final (mata_mata, jogo_unico)
- 1957: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1958: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1962: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1964: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1965: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1966: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1967: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1970: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1971: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1972: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1974: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1979: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 1980: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2022: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2023: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2024: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2025: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2026: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 109 temporadas
- jogo único; empate, jogo extra: 21 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 10 temporadas
- pontos, número de vitórias, saldo de gols: 2 temporadas
- média de pontos por jogo (temporada interrompida), saldo de gols: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1913: o Fram foi o único inscrito e ficou com o título sem jogar (RSSSF, ijshist.html: "Fram Reykjavík only participant"; a Wikipédia não tem artigo da temporada, o título redireciona para o da liga)
- 1914: o Fram foi o único inscrito e ficou com o título sem jogar (RSSSF, ijshist.html: "Fram Reykjavík only participant"; a Wikipédia não tem artigo da temporada, o título redireciona para o da liga)

## 6. Campeões, rebaixados e punições

**Títulos:**

- KR: 27
- Valur: 23
- Fram: 18
- ÍA: 18
- Víkingur Reykjavík: 9
- FH: 8
- Keflavík: 4
- ÍBV: 3
- Breiðablik: 3
- KA: 1
- Stjarnan: 1

**Rebaixamentos:** 119 no total; quem mais caiu: Þróttur Reykjavík (12), Víkingur Reykjavík (9), Keflavík (7), Breiðablik (7), ÍBV (7).

**Punições em pontos:**

- nenhuma

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/isl-1/importar.py`; cada uma também aparece no relatório, na temporada.

- nenhuma

## 8. O que não deu para coletar

- **Datas de 1912 a 1954:** a RSSSF só tem as tabelas e a Wikipédia, a matriz (sem datas), fora os desempates e a final de 1953 com ficha.
- **Jogos dos grupos de 1953:** só as tabelas (Wikipédia e RSSSF).
- **Autores dos gols:** só de 1982 a 2010 e desde 2019 (as rodadas da RSSSF) e nas fichas da Wikipédia; não há de 1912 a 1981 nem de 2011 a 2018 (a RSSSF dessas temporadas não os traz).
- **Cartões:** a ESPN e o football-data não têm a liga.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1912 a 1954 (a RSSSF só tem as tabelas e a Wikipédia, a matriz), fora os desempates com ficha e a final de 1953; de 1957 a 1969 as datas vêm só da RSSSF (o ogol não tem os jogos). Autores dos gols só de 1982 a 1991, em 1995, 1997, de 1999 a 2010 e desde 2019 (as rodadas da RSSSF) e nas fichas da Wikipédia (1953 e 1965); sem cartões (a ESPN e o football-data não têm a liga).
- 10 temporadas da matriz (1918, 1924, 1925, 1934, 1936, 1943, 1960, 1961, 1962 e 1967) não fecham com as tabelas (de 1 a 3 gols, com a Wikipédia e a RSSSF de acordo entre si): ficam os números publicados. 1953: só as tabelas dos grupos (sem os jogos), mais a final.
- 8 casos de clube com 2 jogos no mesmo dia, com as fontes de acordo (1957, 1959, 1961 e 1969 só na RSSSF; 1974 e 1981 no ogol e na RSSSF). Desempates de 1966 e 1979: a página da temporada da RSSSF e a ijshist dão placares diferentes (fica a página da temporada, que tem as datas).
- Fora do escopo (decisão do Guilherme, 22/12/2026): as barragens com a 2ª divisão (1968, 1969, 1975 e 1976) e 2027.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol em 1955, 1956 e desde 1970, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF (voto, datas e autores dos gols); de 1957 a 1969, a matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF (casar_rsssf, com a troca conjunta, o jogo na outra casa do par e virar_turno_unico até 1958); até 1954, a matriz sem datas. 2 pontos até 1983, 3 desde 1984; as tabelas da RSSSF pela ijshist até 1998 e pelas páginas de temporada depois (leitor coleta/isl-1/rsssf_isl.py, com os formatos de 1996 e 1997).
- Especiais: 1913 e 1914 só com o campeão (o Fram, único inscrito: SEM_JOGOS); 1929 em eliminatória de duas derrotas (eliminatoria_1929); 1953 em dois grupos, só com as tabelas, e a final (grupos_1953); 2020 interrompido, com a ordem pela média de pontos (critério "ppj") e com o rebaixamento (INTERROMPIDA_COM_QUEDA); desde 2022, o grupo do título e o de rebaixamento, com os pontos da fase regular. 21 desempates depois da tabela (desempates; 1912 com o 3-1 da RSSSF e a nota do 3-2 da Wikipédia; o "Finale" de 1916 entra). Até 1954 ninguém caiu: não havia 2ª divisão (SEM_2A).
- ogol corrigido: o KA x Vestri da 14ª rodada de 2024 (cópia da 3ª; pela RSSSF, Vestri 0-2 KA) e 6 datas de jogos adiados pela RSSSF (1971, 1976, três em 1984 e 1988: resolver_mesmo_dia). Ordem oficial pela RSSSF em 1968 (Valur em 3º) e 1988 (Keflavík em 7º). Identidade 1 (22/12/2026): 32 clubes, com os links ao clube poliesportivo e ao futebol masculino juntos; ÍB Akureyri, ÍBH e ÍBÍ à parte; o Leiftur no KF, com o nome da época; os links ao KA com o nome "ÍBA" (1965 a 1968 e 1970) são o ÍB Akureyri; em 1930, a linha do ÍBV com o link do KA (LINK_TEMPORADA).
- D-228 e D-245 (25 e 26/12/2026): os 59 jogos das rodadas de vários dias da RSSSF em 1997 (29) e 1998 (30) ('Round 9 [Jul 6,7]', 'Round 8 [Jul 1,2,3]') ficam com o dia do ogol, todos dentro do intervalo, com 'data entre ... (a página dá só o intervalo; dia do ogol)'. 1993: os 9 jogos em casa do Þór Akureyri com 19:00 no ogol (a meia-noite da Europa Central vista de Brasília; 22:00 na Islândia) ficam sem hora. É a hora desconhecida do ogol, os outros 81 jogos do ano não têm hora e não há outra fonte para conferir; a PE-55 não se aplica.

## 10. Arquivos

- Código: `coleta/isl-1/` (`edicoes.py`, `baixar.py`, `importar.py`, leitor da RSSSF); cadastro dos clubes em `coleta/comum-europa/clubes_isl.py`.
- Fontes baixadas: `data/coleta/isl-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-isl-1/`.
- Pacote: `data/coleta/isl-1/pacote/`; relatório: `docs/coleta/isl-1.md`.
- Refazer do zero: `python coleta/isl-1/baixar.py ...` (ver o docstring), `python coleta/isl-1/importar.py`, `python coleta/comum-europa/testar_carga.py isl-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

