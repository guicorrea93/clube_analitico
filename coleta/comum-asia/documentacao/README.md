# Coleta Ásia — documentação

Gerado por `python coleta/comum-asia/documentar.py`. Uma ficha por competição, com tudo o que o pacote tem, como as edições foram definidas, fontes e regras, a conferência, a cobertura de cada campo década a década, o formato ao longo do tempo, campeões e vices, ajustes de pontos, todas as correções e decisões com o motivo, o que não deu para coletar e as pendências.

Regras de trabalho, ordem das pendências e como fazer uma competição nova: `coleta/comum-asia/COMECE-AQUI.md`. Recados ao agente do banco e respostas dele: `docs/coleta/pedidos-asia.md`. Achados da revisão: `docs/revisao/achados.csv` (`quem_corrige` = `coleta-asia`).

| Competição | Edições | Sem jogos | Jogos | Gols c/ autor | Cartões | Clubes | Edições ok / div. | No banco | Commit | Achados abertos | Ficha |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Campeonato Japonês | 60 (1965–2025) | 0 | 12190 | 27554 | 31272 | 40 | 57 / 3 | não | 71d50064 | 2 | [jpn-1](jpn-1.md) |
| Campeonato Sul-Coreano | 43 (1983–2025) | 0 | 7163 | 17984 | 24627 | 25 | 37 / 6 | não | e04507f1 | 2 | [kor-1](kor-1.md) |
| Campeonato Saudita | 69 (1957/58–2025/26) | 12 | 5965 | 7344 | 4801 | 43 | 35 / 8 | não | 7dd2abb3 | 7 | [ksa-1](ksa-1.md) |
| Campeonato dos Emirados Árabes Unidos | 53 (1973/74–2025/26) | 21 | 4581 | 3158 | 0 | 23 | 30 / 1 | não | 7dd2abb3 | 6 | [uae-1](uae-1.md) |
| Campeonato Iraniano | 44 (1970/71–2025/26) | 11 | 6754 | 2287 | 0 | 108 | 24 / 4 | não | 7dd2abb3 | 8 | [irn-1](irn-1.md) |

## Pendências de todas as competições

- **jpn-1:** JSL (1965 a 1991/92): os jogos vêm da tabela de confrontos da RSSSF, sem data, rodada nem autores dos gols (menos 1988/89, com rodada e data). Fonte que resolveria: o livro oficial 'Nihon Soccer League Zenshi' (1993), citado pela Wikipédia em japonês, ou jornais da época.
- **jpn-1:** 1966, 1971 e 1973: a tabela de confrontos da RSSSF não fecha com a tabela final por 1 a 4 gols num confronto (há duas células possíveis; explicado na edição). A mesma fonte acima resolveria.
- **jpn-1:** 1977 a 1979: os empates foram decididos nos pênaltis e a página não diz quem ganhou cada disputa.
- **jpn-1:** J1: a J.League não marca os gols de pênalti (ficam como 'normal') nem dá o nome de quem fez gol contra.
- **jpn-1:** Artilheiro de 1986/87: a lista de campeões da Wikipédia dá 17 gols a Toshio Matsuura (NKK), a RSSSF dá 14; ficou o da Wikipédia. Fonte que resolveria: o livro oficial da JSL.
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
- **ksa-1:** Finais do playoff que a RSSSF não tem: 1994/95 e 1995/96 (campeão e vice da lista oficial).
- **ksa-1:** Autores dos gols só onde a RSSSF tem (1974/75-2005/06, com falhas: 1997/98 sem nenhum, 2003/04 66%) e a ESPN (2022/23-2025/26, 98-100%); 2006/07-2021/22 sem autores nem cartões. Fonte que resolveria: as súmulas do site da Saudi Pro League ou o FBref/Transfermarkt.
- **ksa-1:** Placares diferentes entre a RSSSF e o ogol em uns 2 a 8 jogos por ano (listados em cada edição); ficou a fonte dos jogos do ano, conferida com a tabela da RSSSF. 1997/98, 2003/04, 2011/12: diferenças de 1 gol entre os jogos e a tabela da RSSSF.
- **ksa-1:** Datas: 36 jogos sem data (finais antigas e playoffs da RSSSF sem data).
- **uae-1:** 21 temporadas sem jogos (1974/75-1992/93, menos 1989/90, e 1994/95-1996/97): a RSSSF só tem a tabela, e em 1975/76-1982/83, 1984/85, 1986/87 e 1990/91 nem a página; o ogol só tem jogos de 2006/07 em diante. Nessas, só campeão e vice ou a tabela. Fonte que resolveria: o arquivo da federação ou da UAE Pro League, ou jornais da época.
- **uae-1:** 2004/05: a RSSSF tem 160 dos 182 jogos (o ogol não tem o ano); a tabela não é conferida.
- **uae-1:** Autores dos gols só onde a RSSSF tem (1997/98-2005/06); sem cartões, estádio e público (a ESPN não tem a liga). Fonte que resolveria: o site da UAE Pro League (uaeproleague.ae) ou o FBref.
- **uae-1:** Diferenças de 1 gol entre os jogos e a tabela da RSSSF em 1998/99 e 2010/11; placares do ogol que não batem com a RSSSF em 2008/09 e 2009/10 (a tabela fecha com o ogol): listados em cada edição.
- **irn-1:** 1973/74-1997/98 (17 temporadas) sem os jogos da fase de liga: a RSSSF só tem a tabela (1978/79 sem os gols; 1994/95 com 2 linhas sem vitórias, empates e derrotas) e o ogol só tem jogos de 2005/06 em diante. Nos anos de grupos e mata-mata (1970/71, 1971/72, 1989/90, 1992/93, 1994/95) só os jogos do mata-mata; a semifinal Pas Tehran x Tractor de 1992/93 sem placares. Fonte que resolveria: o arquivo da federação iraniana ou os jornais da época (Keyhan Varzeshi).
- **irn-1:** 2010/11 e 2011/12: a RSSSF não tem os jogos, e os do ogol deixam 4 e 2 clubes com 1 gol de diferença na tabela; 1998/99: a tabela oficial não fecha com os resultados (a própria RSSSF avisa). 2025/26: o Esteghlal x Malavan (1-1 no ogol) parece ter sido dado por 3-0 (a tabela na parada só fecha assim), sem fonte.
- **irn-1:** Autores dos gols só onde a RSSSF tem (1999/00 a 2005/06, completos em 2001/02, 2004/05 e 2005/06; 2002/03 com 11%); 2006/07 em diante sem autores nem cartões; público só em 1999/00 e 2000/01. Fonte que resolveria: o site da liga (iranleague.ir), o Varzesh3 ou o FBref.
- **irn-1:** Identidade a confirmar com o Guilherme: o Paykan de 2008-2012 (Qazvin) e o de Qods (2013 em diante) ficam um clube só com o de Tehran (mesmo nome e dono; a regra pede outro clube na mudança de cidade); Foolad ≠ Jonoob Ahvaz e Damash Gilan ≠ Esteghlal Rasht pela vaga (os artigos da Wikipédia divergem entre si).

## Próximas competições

- Fase 1 do plano único (`docs/coleta/plano-de-coleta.md`): 1ª divisão de todas as federações da AFC, na ordem do ranking de clubes da AFC (foto de 25/11/2026, no `COMECE-AQUI.md`, seção 3). Próxima: Catar (`qat-1`), com o escopo antes. Como fazer: `COMECE-AQUI.md`, seção 4.
