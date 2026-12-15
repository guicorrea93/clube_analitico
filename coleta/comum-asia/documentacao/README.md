# Coleta Ásia — documentação

Gerado por `python coleta/comum-asia/documentar.py`. Uma ficha por competição, com tudo o que o pacote tem, como as edições foram definidas, fontes e regras, a conferência, a cobertura de cada campo década a década, o formato ao longo do tempo, campeões e vices, ajustes de pontos, todas as correções e decisões com o motivo, o que não deu para coletar e as pendências.

Regras de trabalho, ordem das pendências e como fazer uma competição nova: `coleta/comum-asia/COMECE-AQUI.md`. Recados ao agente do banco e respostas dele: `docs/coleta/pedidos-asia.md`. Achados da revisão: `docs/revisao/achados.csv` (`quem_corrige` = `coleta-asia`).

| Competição | Edições | Sem jogos | Jogos | Gols c/ autor | Cartões | Clubes | Edições ok / div. | No banco | Commit | Achados abertos | Ficha |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Campeonato Japonês | 61 (1965–2026) | 0 | 12390 | 28086 | 31790 | 41 | 58 / 3 | sim | 69852980 | 0 | [jpn-1](jpn-1.md) |
| Campeonato Sul-Coreano | 44 (1983–2026) | 0 | 7391 | 18559 | 25492 | 26 | 38 / 6 | sim | fd24e348 | 0 | [kor-1](kor-1.md) |
| Campeonato Saudita | 69 (1957/58–2025/26) | 12 | 5968 | 7362 | 4801 | 43 | 37 / 6 | sim | e0afcd3a | 0 | [ksa-1](ksa-1.md) |
| Campeonato dos Emirados Árabes Unidos | 53 (1973/74–2025/26) | 21 | 4581 | 3158 | 0 | 23 | 30 / 1 | não | e0afcd3a | 0 | [uae-1](uae-1.md) |
| Campeonato Iraniano | 44 (1970/71–2025/26) | 11 | 6754 | 2287 | 0 | 107 | 24 / 4 | sim | e0afcd3a | 2 | [irn-1](irn-1.md) |
| Campeonato Catariano | 62 (1963/64–2025/26) | 32 | 3606 | 1950 | 0 | 20 | 27 / 1 | não | — | 0 | [qat-1](qat-1.md) |

## Pendências de todas as competições

- **jpn-1:** JSL (1965 a 1991/92): os jogos vêm da tabela de confrontos da RSSSF, sem data, rodada nem autores dos gols (menos 1988/89, com rodada e data). Fonte que resolveria: o livro oficial 'Nihon Soccer League Zenshi' (1993), citado pela Wikipédia em japonês, ou jornais da época.
- **jpn-1:** 1966, 1971 e 1973: a tabela de confrontos da RSSSF não fecha com a tabela final por 1 a 4 gols num confronto (há duas células possíveis; explicado na edição). A mesma fonte acima resolveria.
- **jpn-1:** 1977 a 1979: os empates foram decididos nos pênaltis e a página não diz quem ganhou cada disputa.
- **jpn-1:** J1: a J.League não marca os gols de pênalti (ficam como 'normal') nem dá o nome de quem fez gol contra.
- **kor-1:** 23 jogos sem os autores dos gols (o boletim do portal não fecha com o placar; os autores que ele tem estão no gols_texto). Fonte que resolveria: as páginas 'NNNN년 K리그의 경기 결과' da Wikipédia em coreano (têm os autores de cada jogo; serviram para 1987 e 1990).
- **kor-1:** 197 estrangeiros de antes de 2013 com o nome romanizado do hangul (aproximação; a maioria só com cartões): sem nome em inglês no site oficial nem autor na RSSSF. Lista no relatório. Fonte que resolveria: a página de jogador do site da K League (não achei a chamada de dados) ou a Wikipédia em coreano.
- **kor-1:** Coreanos: grafia oficial em inglês do site da K League para quem jogou de 2013 em diante, romanização revisada para os outros (Park Yun-gi, e não Park Yoon-ki, como a Wikipédia escreve). Uns poucos cortes de sílaba esquisitos vêm da grafia do próprio site ("Jeewong").
- **kor-1:** 1997: a linha do Jeju United (Puchon SK) da RSSSF (18-35) não fecha com os jogos (19-36); a RSSSF não tem os jogos de 1997 e a Wikipédia em coreano não tem a tabela.
- **kor-1:** Artilheiro: a soma dos boletins fica 1 gol abaixo da lista oficial em 1984, 1993, 1997, 1999, 2005, 2006 e 2021 (gols em jogos sem autores; em 2005 a K League parece contar o playoff); em 2013, 2022 e 2023 a soma dá empate e a lista oficial desempata pelo número de jogos. Vale a lista oficial (Wikipédia).
- **kor-1:** 958 jogos de antes de 2013 sem rodada (o portal não dá; a rodada sai da ordem dos jogos de cada clube quando os dois batem); classificacao_rodada só de 2013 em diante.
- **kor-1:** Estádios: nome traduzido por regra do hangul do portal (cidade + tipo: 월드컵 World Cup Stadium, 종합 Sports Complex...); cidade dos jogos em branco. O Sangmu de 1985 fica sem cidade (time do Exército, sem sede).
- **kor-1:** 2026: entra quando acabar (em 24/11 faltavam 12 jogos).
- **ksa-1:** 1957/58 a 1973/74 (His Majesty's League): só campeão, vice e, quando a RSSSF tem o mesmo par, o jogo da final da Copa do Rei; sem os outros jogos nem a data. 1968/69 sem a final (o par oficial não está na lista da RSSSF). Fonte que resolveria: o relatório oficial da federação (2025), que não está publicado em detalhe.
- **ksa-1:** Sem os jogos da fase de liga em 1977/78-1979/80, 1981/82, 1984/85, 1985/86 e 1987/88-1996/97 (a RSSSF só tem a tabela; o ogol só tem jogos de 1999/00 em diante); 1977/78-1981/82 com tabela só de jogos e pontos, 1985/86 só a ordem. Fonte que resolveria: os jornais da época (Arab News, citado pela RSSSF) ou o arquivo antigo do Kooora (o site mudou e não mostra mais os anos antigos).
- **ksa-1:** Autores dos gols só onde a RSSSF tem (1974/75-2005/06, com falhas: 1997/98 sem nenhum, 2003/04 66%) e a ESPN (2022/23-2025/26, 98-100%); 2006/07-2021/22 sem autores nem cartões. Fonte que resolveria: as súmulas do site da Saudi Pro League ou o FBref/Transfermarkt.
- **ksa-1:** Placares diferentes entre a RSSSF e o ogol em uns 2 a 8 jogos por ano (listados em cada edição); ficou a fonte dos jogos do ano, conferida com a tabela da RSSSF. 1997/98, 2003/04, 2011/12: diferenças de 1 gol entre os jogos e a tabela da RSSSF.
- **ksa-1:** Datas: 36 jogos sem data (finais antigas e playoffs da RSSSF sem data).
- **uae-1:** 21 temporadas sem jogos (1974/75-1992/93, menos 1989/90, e 1994/95-1996/97): a RSSSF só tem a tabela, e em 1975/76-1982/83, 1984/85, 1986/87 e 1990/91 nem a página; o ogol só tem jogos de 2006/07 em diante. Nessas, só campeão e vice ou a tabela. Fonte que resolveria: o arquivo da federação ou da UAE Pro League, ou jornais da época.
- **uae-1:** 2004/05: a RSSSF tem 160 dos 182 jogos (o ogol não tem o ano); a tabela não é conferida.
- **uae-1:** Autores dos gols só onde a RSSSF tem (1997/98-2005/06); sem cartões, estádio e público (a ESPN não tem a liga). Fonte que resolveria: o site da UAE Pro League (uaeproleague.ae) ou o FBref.
- **uae-1:** Diferenças de 1 gol entre os jogos e a tabela da RSSSF em 1998/99 e 2010/11; placares do ogol que não batem com a RSSSF em 2008/09 e 2009/10 (a tabela fecha com o ogol): listados em cada edição.
- **irn-1:** 1973/74-1997/98 (17 temporadas) sem os jogos da fase de liga: a RSSSF só tem a tabela (1978/79 sem os gols; 1994/95 com 2 linhas sem vitórias, empates e derrotas) e o ogol só tem jogos de 2005/06 em diante. Nos anos de grupos e mata-mata (1970/71, 1971/72, 1989/90, 1992/93, 1994/95) só os jogos do mata-mata; a semifinal Pas Tehran x Tractor de 1992/93 sem placares. Fonte que resolveria: o arquivo da federação iraniana ou os jornais da época (Keyhan Varzeshi).
- **irn-1:** 2010/11 e 2011/12: a RSSSF não tem os jogos; com as correções do transfermarkt e da Wikipédia en, sobram 2 clubes com 1 gol de diferença em cada temporada (2010/11: Zob Ahan e Naft Tehran, cujos jogos batem nas 3 fontes); 2010/11 Rah Ahan x Shahrdari Tabriz com mando e placar diferentes nas 3 fontes. 1998/99: a tabela oficial não fecha com os resultados (a própria RSSSF avisa).
- **irn-1:** Autores dos gols só onde a RSSSF tem (1999/00 a 2005/06, completos em 2001/02, 2004/05 e 2005/06; 2002/03 com 11%); 2006/07 em diante sem autores nem cartões; público só em 1999/00 e 2000/01. Fonte que resolveria: o site da liga (iranleague.ir), o Varzesh3 ou o FBref.
- **irn-1:** Identidade: Foolad ≠ Jonoob Ahvaz e Damash Gilan ≠ Esteghlal Rasht pela vaga (os artigos da Wikipédia divergem entre si). Pas Hamedan da Local League de 1971/72 = o atual (decisão do Guilherme de 15/12/2026, D-29 a), pela Wikipédia fa (fundado em 1953); a Wikipédia en dá 2007 (quando recebeu a vaga do Pas Tehran): falta uma terceira fonte.
- **qat-1:** Identidade: o Al-Oruba, campeão não oficial de 1966/67 a 1970/71, fica separado do Qatar SC (decisão do Guilherme de 15/12/2026, D-29 a), como a RSSSF (títulos à parte) e o artigo do clube (a fusão com o Al-Nasour em 1972 fez um clube novo, o Al-Esteqlal); a Wikipédia en ("Qatar Stars League") dá os 5 títulos ao Qatar SC.
- **qat-1:** Só o campeão em 26 edições (1963/64 a 1978/79, 1980/81 a 1982/83, 1985/86 a 1990/91, 1992/93, 1994/95): a RSSSF não tem a página da temporada; 1979/80 só com o jogo de desempate do título; 1993/94 só com os dois primeiros. Sem os jogos também em 1983/84, 1984/85, 1991/92, 1995/96, 1997/98, 2010/11 e 2011/12 (estas duas vêm do ogol) e 1996/97 com 4 rodadas. Fonte que resolveria: o arquivo da federação (qfa.qa) ou o site da liga (qsl.qa).
- **qat-1:** Mando não confiável onde a RSSSF repete o mandante nos dois jogos do par (2001/02, 2002/03, 2003/04, 2006/07 e 1 confronto em outros anos; muitos clubes dividem estádio). 2003/04: 1 gol a mais do Al-Sadd contra o Al-Khor nos jogos da RSSSF (a tabela e a Wikipédia en dão 1 a menos). 2010/11: Al-Sadd x Al-Sailiya com a data errada no ogol (2 jogos dos dois clubes no mesmo dia).
- **qat-1:** Autores dos gols só onde a RSSSF tem (1996/97 em parte e 1999/00 a 2005/06); 2006/07 em diante sem autores nem cartões; o transfermarkt não foi baixado (as datas do ogol só são conferidas com a RSSSF). Os artilheiros que a RSSSF publica ("Topscorers") não foram lidos. Fonte que resolveria: o site da liga (qsl.qa) ou o FBref.

## Próximas competições

- Fase 1 do plano único (`docs/coleta/plano-de-coleta.md`): 1ª divisão de todas as federações da AFC, na ordem do ranking de clubes da AFC (foto de 25/11/2026, no `COMECE-AQUI.md`, seção 3). Próxima: Catar (`qat-1`), com o escopo antes. Como fazer: `COMECE-AQUI.md`, seção 4.
