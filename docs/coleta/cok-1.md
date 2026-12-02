# Coleta: Campeonato Cookense (`cok-1`)

Gerado por `python coleta/cok-1/importar.py`. Pacote em `data/coleta/cok-1/pacote/`.

## Resumo

- 53 edições (1950 a 2026), 28 com jogos; 817 jogos, 3679 gols, 0 com autor.
- Escopo aprovado pelo Guilherme em 02/12/2026, depois de pesquisa a fundo (docstrings de `coleta/cok-1/edicoes.py` e `coleta/cok-1/clubes_cok.py`):
  - a Round Cup, a liga de clubes de Rarotonga, a única liga masculina que a federação reconhece; fora as ligas das outras ilhas, o campeonato de distritos e ilhas de 2018, a 2ª divisão, a liga feminina e a pré-temporada;
  - 1950 a 2026, com 1950-1991 não oficiais (`oficial` = "não"); anos sem campeão conhecido não entram;
  - 1999 = Avatiu (RSSSF, artigo da temporada na Wikipédia e ogol; a lista da federação e a da Wikipédia dão Tupapa Maraerenga); 1992, 1993 e 1997 pela versão principal da RSSSF.
- Pontuação: 3 por vitória, 1 por empate (1984: 2 por vitória, pela tabela).

## Fontes

- **RSSSF** (`data/coleta/cok-1/rsssf/`, `baixar_rsssf.py`): lista de campeões e páginas por temporada.
- **Wikipédia em inglês** (`data/coleta/cok-1/wikipedia/`, `baixar_wikipedia.py`): segunda fonte do campeão.
- **ogol** (`data/coleta/cok-1/ogol/`, cache em `data/cache/ogol-cok-1/`, `baixar_ogol.py`): datas e a grafia dos times para os escudos (2009 a 2026, sem 2016 e 2023).

## Correções e decisões

- `cook2012 / 62`: 1-5 em campo, mas a vitória foi dada ao Arorangi (o Nikao usou jogador irregular); a tabela conta a vitória para o Arorangi e os gols de campo.
- `cook2013 / 48`: abandonado aos 20' (chuva forte) e jogado de novo.
- tabela `cook03`, linha 51, fora da conferência: tabela de 07/11/2002, antes do fim da liga (não dá a classificação final).
- tabela `cook06a`, linha 62, fora da conferência: tabela de 2006 "based on known results" (faltam jogos; não dá a classificação final).
- tabela `cook08`, linha 42, fora da conferência: tabela do começo de 2008 ("probably missing round 2"; não dá a classificação final).

## Divergências que ficam

- **2026:** 8 jogos estão na página só como vitória ou derrota, sem placar ("bt", "lt"), e ficam de fora dos jogos; a tabela é a "Reported Final Table" (oficial), que os conta, e a própria página avisa que o saldo total dá +1 (pelos resultados conhecidos, o Avatiu sofreu 25 gols, e não 24).

## Edição a edição

| Temporada | Oficial | Formato | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Observação |
|---|---|---|---|---|---|---|---|---|---|
| 1950 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1971 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1972 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1973 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1974 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1975 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1976 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1977 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1978 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1979 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1980 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Avatiu |  | só o campeão na RSSSF |
| 1981 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1982 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1983 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Titikaveka |  | só o campeão na RSSSF |
| 1984 | não | jogos incompletos: fase regular (7 clubes) + semifinais + final; 2 pontos por vitória, 1 por empate e 0 por derrota | 3 | 3 | 14 | 0 | Titikaveka | Puaikura | liga dos 7 clubes e mata-mata dos 4 primeiros; o campeão saiu da final; a RSSSF só tem a tabela da liga e o mata-mata |
| 1985 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Puaikura |  | só o campeão na RSSSF |
| 1987 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Puaikura |  | só o campeão na RSSSF |
| 1991 | não | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Avatiu |  | só o campeão na RSSSF |
| 1992 | sim | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Tupapa Maraerenga |  | só o campeão na RSSSF |
| 1993 | sim | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Avatiu |  | só o campeão na RSSSF |
| 1994 | sim | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Avatiu |  | só o campeão na RSSSF |
| 1995 | sim | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | PTC Coconuts |  | só o campeão na RSSSF |
| 1996 | sim | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Avatiu |  | só o campeão na RSSSF |
| 1997 | sim | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Tupapa Maraerenga |  | só o campeão na RSSSF |
| 1998/99 | sim | jogos incompletos: pontos corridos (5 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 4 | 4 | 14 | 0 | Tupapa Maraerenga | Avatiu | 5 clubes, turno único (jogos em janeiro de 1999); a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada) |
| 1999 | sim | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Avatiu | Nikao Sokattak | vice Nikao Sokattak; Wikipédia: Tupapa Maraerenga |
| 2000 | sim | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 9 | 9 | 32 | 0 | Nikao Sokattak |  | jogaram também os times B de Nikao, Avatiu e Arorangi; a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada) |
| 2001 | sim | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 6 | 6 | 22 | 0 | Tupapa Maraerenga |  | a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada) |
| 2002 | sim | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 1 | 1 | 4 | 0 | Tupapa Maraerenga |  | "Edgewater Resort Cup" (patrocínio); a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada) |
| 2003 | sim | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Tupapa Maraerenga |  | só o campeão na RSSSF |
| 2004 | sim | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 23 | 23 | 125 | 0 | Nikao Sokattak |  | a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada) |
| 2005 | sim | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 1 | 1 | 3 | 0 | Nikao Sokattak |  | a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada) |
| 2006 | sim | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 15 | 15 | 67 | 0 | Nikao Sokattak |  | a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada) |
| 2007 | sim | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 6 | 6 | 31 | 0 | Tupapa Maraerenga |  | a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada) |
| 2008 | sim | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 12 | 12 | 57 | 0 | Nikao Sokattak |  | a RSSSF só tem parte dos jogos (e tabelas parciais ou do meio da temporada) |
| 2009 | sim | pontos corridos (7 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 21 | 21 | 77 | 0 | Nikao Sokattak | Tupapa Maraerenga | turno único (temporada começou tarde) |
| 2010 | sim | pontos corridos (7 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 42 | 42 | 232 | 0 | Tupapa Maraerenga | Nikao Sokattak |  |
| 2011 | sim | pontos corridos (7 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 42 | 42 | 162 | 0 | Tupapa Maraerenga | Nikao Sokattak |  |
| 2012 | sim | pontos corridos (7 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 42 | 42 | 184 | 0 | Tupapa Maraerenga | Nikao Sokattak |  |
| 2013 | sim | pontos corridos (7 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 43 | 43 | 257 | 0 | Puaikura | Tupapa Maraerenga |  |
| 2014 | sim | pontos corridos (7 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 42 | 42 | 208 | 0 | Tupapa Maraerenga | Puaikura |  |
| 2015 | sim | pontos corridos (7 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 42 | 42 | 162 | 0 | Tupapa Maraerenga | Titikaveka |  |
| 2016 | sim | pontos corridos (7 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 42 | 42 | 187 | 0 | Puaikura | Tupapa Maraerenga |  |
| 2017 | sim | pontos corridos (7 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 41 | 41 | 186 | 0 | Tupapa Maraerenga | Nikao Sokattak |  |
| 2018 | sim | pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 45 | 45 | 179 | 0 | Tupapa Maraerenga | Nikao Sokattak |  |
| 2019 | sim | pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 45 | 45 | 211 | 0 | Tupapa Maraerenga | Nikao Sokattak |  |
| 2020 | sim | pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 45 | 45 | 196 | 0 | Tupapa Maraerenga | Nikao Sokattak |  |
| 2021 | sim | pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 45 | 45 | 155 | 0 | Nikao Sokattak | Tupapa Maraerenga |  |
| 2022 | sim | pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 30 | 30 | 144 | 0 | Tupapa Maraerenga | Nikao Sokattak |  |
| 2023 | sim | pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 43 | 43 | 158 | 0 | Tupapa Maraerenga | Nikao Sokattak |  |
| 2024 | sim | pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 45 | 45 | 181 | 0 | Tupapa Maraerenga | Matavera |  |
| 2025 | sim | pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 45 | 45 | 215 | 0 | Tupapa Maraerenga | Nikao Sokattak |  |
| 2026 | sim | pontos corridos (6 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 37 | 45 | 216 | 0 | Nikao Sokattak | Tupapa Maraerenga |  |

## O que não deu para coletar

- 1950-1997 (menos 1984), 1999 e 2003: só o campeão; 1998/99 a 2008: só parte dos jogos.
- Jogos sem placar na página (2017, 2023, 2026).
- Autores dos gols (poucos), artilheiros, cartões, estádio e público.
