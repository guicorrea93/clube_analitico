# Coleta: Campeonato Tonganês (`tga-1`)

Gerado por `python coleta/tga-1/importar.py`. Pacote em `data/coleta/tga-1/pacote/`.

## Resumo

- 43 edições (1969/70 a 2025), 18 com jogos; 237 jogos, 1147 gols, 3 com autor.
- Escopo aprovado pelo Guilherme em 15/12/2026, depois de pesquisa a fundo (docstrings de `coleta/tga-1/edicoes.py` e `coleta/tga-1/clubes_tga.py`):
  - o campeonato de clubes da federação, de 1969/70 a 2025, uma edição por título da lista da RSSSF; fora os anos sem campeão conhecido (1972-73, 1976-77, 1979, 1992-93, 1995-97), os não disputados (2010, 2020, 2024) e 2026 (o título da "stage one" do Folaha, sem saber se há 2ª etapa);
  - 1971/72 (título dividido entre Kolofo'ou, Veitongo e Ngele'ia) e 1991 (campeão desconhecido, com 11 jogos): sem campeão, como a D-31; 1984-1991 é o campeonato de clubes de Tongatapu, contado como o título nacional;
  - 1994 só o campeão (a página só tem a final de uma copa); 2021 só a Premier League da 2ª etapa; 2022 com o placar da final do Oceania Football Center; 2025 só o campeão;
  - Lotoha'apai é um clube só ("Lotoha'apai United"), separado do Veitongo; os No.2 são clubes separados ("Kolofo'ou B"); "Marist (Tonga)" e "Satellite (Tonga)" com o país, por homônimos em outras ligas.
- Pontuação: 2 por vitória nas tabelas de 1970/71, 1984 e 1985; 3 desde 2002.

## Fontes

- **RSSSF** (`data/coleta/tga-1/rsssf/`, `baixar_rsssf.py`; páginas em `tablest/`): lista de campeões e páginas por temporada.
- **Wikipédia em inglês** (`data/coleta/tga-1/wikipedia/`, `baixar_wikipedia.py`): segunda fonte do campeão.
- **Oceania Football Center** (10/02/2023): o placar da final de 2022.
- O ogol ("Liga Tonga", id 2873) só tem o campeão, sem jogos nem tabela, e fica de fora.

## Correções e decisões

- `tonga2022`, linha 117: " bt " -> " 9-1 ": a final sem placar na RSSSF ("bt" = venceu) ganha o 9-1 do Oceania Football Center (ver CORRIGE).
- `plataforma / 2697596570`: provável placar dado: a RSSSF diz que o Fasi moe Afi desistiu antes de jogar, e a plataforma da federação dá os outros jogos dele como W.O. ("WBD") ou sem placar.
- `tonga90 / 19`: "awarded to Houmakelikao; 'Atenisi fielded 2 unregistered players": vitória dada ao Houmakelikao (o 'Atenisi usou 2 jogadores sem registro); em campo, 2-4.
- `tonga90 / 27`: "w/o": W.O. a favor do Muniao.
- `tonga03 / 41`: nota da página traduzida.
- `tonga03 / 51`: nota da página ("inferred") traduzida.
- `tonga09 / 17`: nota da página traduzida.
- `tonga2011 / 84`: o "~" do minuto aproximado entrava no nome do autor.
- `tonga2013 / 33`: nota da página traduzida.
- `tonga2014 / 22`: nota da página traduzida.
- `tonga2021 / 174`: nota da página traduzida.
- `tonga03 / 47`: descartado.
- `tonga03 / 63`: descartado.
- `tonga2021 / 207`: W.O. do Fahefa (que desistiu da liga): o jogo não foi disputado; a data da página (13/11) é a do bloco da rodada, o mesmo dia em que o Navutoka jogou com o Popua (7-3).
- `tonga2022 / 117`: a RSSSF só diz que o Veitongo venceu ("bt"); o placar, 9-1, é do Oceania Football Center (10/02/2023: "hammered Navutoka in the final match of the national league"), sem a data.
- 1998: 3º lugar Ma'ufanga: RSSSF (tonga98): "Top of Final Table", 3º lugar, sem os números.
- 2009: 3º lugar Manuka: RSSSF (tonga09): "Final Table", 3º lugar, sem os números.
- 1975: vice Navutoka: RSSSF (tonga75): "Top Final Table", 2º lugar, sem os números.
- 1980/81: vice Veitongo: RSSSF (tonga81): "Runner-up (senior division): Veitongo".
- 1990: vice Navutoka: RSSSF (tonga90): "Runner-up: Navutoka".
- 1998: vice Vaolongolongo: RSSSF (tonga98): "Top of Final Table", 2º lugar, sem os números.
- 2009: vice Lotoha'apai United: RSSSF (tonga09): "Final Table", 2º lugar, sem os números.
- 2021: vice Folaha: perdeu a final para o Veitongo ("Folaha lt Veitongo", sem placar na RSSSF).
- 2009: ordem final Marist (Tonga), Lotoha'apai United, Manuka, Ngele'ia, 'Ahau: ordem final pela RSSSF ("Final Table", sem os números).
- 2022: ordem final Veitongo, Navutoka, Folaha, Lotoha'apai United, Nukuhetulu, Lavengatonga, Fasi moe Afi: classificação final pela RSSSF ("Final Ranking", sem os números); o Popua, excluído depois de 3 W.O. seguidos, fica em último, como nas outras ligas (a "Final Ranking" da RSSSF tem só os 7 outros).
- 2023: ordem final Navutoka, Veitongo, Nukuhetulu, Folaha, Lavengatonga, Lotoha'apai United, Marist (Tonga): ordem da fase regular pela RSSSF ("Final Ranking", sem os números, salvo os do Navutoka: 14 jogos, 14 vitórias, 42 pontos).

## Divergências que ficam

- Nenhuma: todas as tabelas conferidas fecham com os jogos (as edições com parte dos jogos ficam sem conferência).

## Segunda fonte

- **Campeão:** a Wikipédia em inglês, em todas as edições (coluna Observação abaixo quando diverge).
- **Jogos e tabelas:** nenhuma; o ogol só tem o campeão, e nenhuma outra fonte achada tem os jogos antigos.

## Edição a edição

| Temporada | Formato | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Observação |
|---|---|---|---|---|---|---|---|---|
| 1969/70 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Kolofo'ou |  | o 1º campeonato (1970) |
| 1970/71 | jogos incompletos: pontos corridos; 2 pontos por vitória, 1 por empate e 0 por derrota | 13 | 13 | 32 | 0 | Kolofo'ou |  | Divisão A (Kalasi "A"), 12 clubes; jogos de 1 hora no Teufaiva Sportsground; a RSSSF dá as rodadas de 17 e 24/11/1970 como sábados (no calendário, terças-feiras): fica a data da página; a RSSSF só tem parte dos jogos |
| 1971/72 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Kolofo'ou e Veitongo / Ngele'ia |  | título dividido entre Kolofo'ou, Veitongo e Ngele'ia (RSSSF e Wikipédia): três campeões, sem vice (D-168); sem os jogos (a RSSSF tem jogos da temporada, mas sem separar as divisões); Wikipédia: dividido |
| 1974 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Kolofo'ou |  | só o campeão na RSSSF |
| 1975 | só o campeão e o vice (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Kolofo'ou | Navutoka | Class I (1ª divisão), 8 clubes; só o campeão e o vice na RSSSF |
| 1977/78 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Veitongo |  | começou em 17/12/1977, 7 clubes; a lista de campeões da RSSSF dá o título como de 1978; só o campeão na RSSSF |
| 1980/81 | só o campeão e o vice (sem jogos nem tabela) | 0 | 0 | 0 | 0 | 'Atenisi United | Veitongo | a RSSSF não sabe a que temporada o título se refere exatamente (dado em fevereiro de 1982 como de 1980 e da "última temporada"); só o campeão e o vice na RSSSF |
| 1982 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Ngele'ia |  | 13 clubes; jogos de 55 minutos aos sábados no Mala'e Pangai; só o campeão na RSSSF |
| 1983 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Ngele'ia |  | 13 clubes; só o campeão na RSSSF |
| 1984 | só a tabela final (sem jogos); 2 pontos por vitória | 0 | 0 | 0 | 0 | Ngele'ia | Navutoka | 1ª divisão (Class 1), 14 clubes, turno único; tabela publicada pelo Tonga Chronicle de 05/10/1984; só a tabela final, sem os gols |
| 1985 | só a tabela final (sem jogos); 2 pontos por vitória | 0 | 0 | 0 | 0 | Ngele'ia | Navutoka | 14 clubes, turno único; só a tabela final, sem os gols (com 2 derrotas a mais que vitórias) |
| 1986 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Ngele'ia |  | só o campeão na RSSSF |
| 1987 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Ngele'ia |  | só o campeão na RSSSF |
| 1988 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Ngele'ia |  | só o campeão na RSSSF |
| 1989 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Navutoka |  | só o campeão na RSSSF |
| 1990 | jogos incompletos: pontos corridos | 14 | 14 | 69 | 0 | Ngele'ia | Navutoka | a RSSSF só tem parte dos jogos |
| 1991 | jogos incompletos: pontos corridos | 10 | 10 | 35 | 0 | (desconhecido) |  | a RSSSF não sabe o campeão: a edição fica sem campeão; a RSSSF só tem parte dos jogos |
| 1994 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Navutoka |  | fica o campeão da lista da RSSSF e da Wikipédia; a página da RSSSF só tem a final da Coca-Cola Trophy (Navutoka 1-0 Ngele'ia), que é um torneio de copa; só o campeão na RSSSF |
| 1998 | só o campeão e o vice (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Lotoha'apai United | Vaolongolongo | 1ª divisão; só os 3 primeiros na RSSSF, sem os números |
| 1999 | jogos incompletos: final | 1 | 1 | 2 | 0 | Lotoha'apai United | Kolofo'ou | 1ª divisão, decidida numa final; só a final na RSSSF |
| 2000 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Lotoha'apai United |  | só o campeão na RSSSF |
| 2001 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Lotoha'apai United |  | só o campeão na RSSSF |
| 2002 | só a tabela final (sem jogos); 3 pontos por vitória | 0 | 0 | 0 | 0 | Lotoha'apai United | Navutoka | turno único (o campeão jogou 9 vezes: 10 clubes); a última rodada em agosto; só os 2 primeiros da tabela na RSSSF (o 2º sem os gols) |
| 2003 | jogos incompletos: pontos corridos (10 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 39 | 39 | 158 | 0 | Lotoha'apai United | Ngele'ia | 10 clubes, turno único; parada de 15/06 a 19/07 pelos Jogos do Pacífico Sul; nas rodadas de dois dias (3 e 4/05, 14 e 15/06) fica o 1º dia; a tabela é a da RSSSF (entre colchetes, os gols que o site da OFC dava); a RSSSF só tem parte dos jogos (falta a 6ª rodada e um jogo da 5ª) |
| 2004 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Lotoha'apai United |  | só o campeão na RSSSF |
| 2005 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Lotoha'apai United |  | só o campeão na RSSSF |
| 2006 | jogos incompletos: pontos corridos | 1 | 1 | 4 | 0 | Lotoha'apai United |  | Premiers Division; a RSSSF só tem parte dos jogos (1, da última rodada) |
| 2007 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Lotoha'apai United |  | só o campeão na RSSSF |
| 2008 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Lotoha'apai United |  | só o campeão na RSSSF |
| 2009 | jogos incompletos: pontos corridos | 2 | 2 | 6 | 0 | Marist (Tonga) | Lotoha'apai United | Premier Division, 5 clubes; começou em março; o título do Marist encerrou 11 anos seguidos do Lotoha'apai; a RSSSF só tem parte dos jogos (2, da 9ª rodada) e a ordem final, sem os números |
| 2010/11 | jogos incompletos: fase regular (7 clubes) + semifinais + 3º lugar + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 18 | 18 | 82 | 3 | Lotoha'apai United | Marist (Tonga) | fase regular (7 clubes) e mata-mata dos 4 primeiros; a final em 09/04/2011 no Tonga's Home of Football, 'Atele; a RSSSF só tem parte dos jogos (falta a 1ª rodada; a tabela é a dos jogos conhecidos) |
| 2011/12 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Lotoha'apai United |  | só o campeão na RSSSF |
| 2013 | pontos corridos (4 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 8 | 8 | 53 | 0 | Lotoha'apai United | Ha'amoko United | 4 clubes, turno e returno; as 2 últimas rodadas foram canceladas |
| 2013/14 | jogos incompletos: pontos corridos; 3 pontos por vitória, 1 por empate e 0 por derrota | 2 | 2 | 12 | 0 | Lotoha'apai United |  | 7 clubes; a RSSSF só tem parte dos jogos (2, da 5ª rodada) |
| 2015 | jogos incompletos: pontos corridos | 1 | 1 | 4 | 0 | Veitongo |  | 6 clubes; o começo, marcado para 21/03, foi adiado pelo mau tempo; a RSSSF só tem parte dos jogos (1) |
| 2016 | jogos incompletos: final | 1 | 1 | 10 | 0 | Veitongo | Marist (Tonga) | decidida numa final; só a final na RSSSF |
| 2017 | jogos incompletos: final | 1 | 1 | 3 | 0 | Veitongo | Ha'amoko United | decidida numa final; só a final na RSSSF |
| 2018 | jogos incompletos: final | 1 | 1 | 3 | 0 | Lotoha'apai United | Veitongo | decidida numa final; só a final na RSSSF |
| 2019 | jogos incompletos: pontos corridos (8 clubes); 3 pontos por vitória, 1 por empate e 0 por derrota | 22 | 22 | 115 | 0 | Veitongo | Lotoha'apai United | 8 clubes, três turnos; o Veitongo ganhou os 21 jogos; a RSSSF só tem parte dos jogos; a tabela final só com o saldo de gols |
| 2021 | jogos incompletos: fase regular (8 clubes) + quartas de final; 3 pontos por vitória, 1 por empate e 0 por derrota | 31 | 31 | 163 | 0 | Veitongo | Folaha | a Premier League da 2ª etapa: 8 clubes, turno único, e playoff de todos (o 1º direto às semifinais); o Fahefa desistiu depois do 1º jogo (o resto foi dado 0-3); fora a 1ª etapa (24 clubes de todas as divisões, que serviu para separar as divisões); o playoff só com o vencedor na RSSSF, salvo as quartas de final (sem placar nas semifinais, no 3º lugar e na final) |
| 2022 | jogos incompletos: fase regular (8 clubes) + quartas de final + final; 3 pontos por vitória, 1 por empate e 0 por derrota | 32 | 32 | 159 | 0 | Veitongo | Navutoka | fase regular (8 clubes, turno único; o Popua foi excluído depois de 3 W.O.) e mata-mata (o 1º direto às semifinais); faltam as semifinais na RSSSF; a final só com o vencedor (o placar vem do Oceania Football Center) |
| 2023 | jogos incompletos: semifinais + 3º lugar + final + fase regular; 3 pontos por vitória, 1 por empate e 0 por derrota | 40 | 40 | 237 | 0 | Veitongo | Navutoka | fase regular (7 clubes, turno e returno; o Fasi moe Afi desistiu antes de jogar) e mata-mata dos 4 primeiros; a fase regular com 36 jogos da plataforma de resultados da federação (Comet), incompleta (o Navutoka tem 9 dos 14; a RSSSF só dá a ordem e os números do 1º, o Navutoka: 14 vitórias em 14 jogos); os W.O. ("WBD") contra o Fasi moe Afi, que desistiu antes de jogar, ficam fora, menos o 3-0 do Lotoha'apai United, provável placar dado (revisão de 24/12/2026, RC5-169) |
| 2025 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | Nukuhetulu |  | fica o campeão da RSSSF e da Wikipédia; a federação fala em temporada "2024-25" e no título da "Senior Men's Division" da Major League; só o campeão na RSSSF |

## O que não deu para coletar

- Só o campeão: 1969/70, 1971/72 (dividido), 1974, 1975 e 1980/81 (com o vice), 1977/78, 1982, 1983, 1986-1989, 1994, 1998 (com o 2º e o 3º), 2000, 2001, 2004, 2005, 2007, 2008, 2011/12 e 2025.
- Só a tabela, sem os gols: 1984 e 1985; os 2 primeiros: 2002.
- Parte dos jogos: 1970/71, 1990, 1991, 2003, 2006, 2009, 2010/11, 2013/14, 2015 e 2019 (tabela só com o saldo); só a final: 1999, 2016-2018; 2021, 2022 e 2023 sem parte do mata-mata (sem placar na RSSSF) e 2023 sem os jogos da fase regular.
- Autores dos gols (só na final de 2010/11), artilheiros, cartões, estádio e público.
