# Campeonato Uzbeque (`uzb-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/uzb-1/pacote/`, do código `coleta/uzb-1/` e do relatório `docs/coleta/uzb-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 35, de 1992 a 2026; 0 sem jogos.
- **Jogos:** 7902 (7895 com placar); **gols:** 22618; **gols com autor:** 16264 (72%); **cartões:** 6095.
- **Clubes:** 42; **artilheiros:** 24 edições com artilheiro (27 linhas, com empates).
- **Classificação final:** 35 edições; **tabelas publicadas guardadas para conferência:** 551 linhas.
- **No banco:** sim; **último commit do pacote:** 9dc0a77c.
- **Observação da competição:** Oliy Liga (1992-2017) e Super Liga (2018 em diante); desde a independência (o campeonato da república soviética, de 1926 a 1991, não entra)

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 35, de 1992 a 2026 (escopo aprovado pelo Guilherme em 16/12/2026): Oliy Liga (1992-2017) e Super Liga (2018 em diante), desde a independência. Pontos corridos em turno e returno; 2018 com uma segunda fase em dois grupos (título e rebaixamento). Campeão: a lista da RSSSF (`oezchamp.html`); vice: o 2º da tabela. 1992: título dividido entre Pakhtakor e Neftchi (51 pontos cada): o Pakhtakor (1º da tabela, pelo saldo) em campeão, o Neftchi em co-campeão e o vice vazio (D-07). Títulos: Pakhtakor 16, Neftchi Fergana 6, Bunyodkor 5, Lokomotiv Tashkent 3, Dustlik 2, Navbahor Namangan 1, MHSK 1, Nasaf 1.

**Fontes:** RSSSF (`data/coleta/uzb-1/rsssf/`, pasta `tableso/`: uma página por temporada, `oez92.html` a `oez09.html` e `oez2010.html` em diante, de 2022 em diante em UTF-16; a lista de campeões, a de trocas de nome `oez-names.html` e a de datas de fundação `oezfound.html`; jogos de todas as temporadas menos 2011 e 2012, com autores dos gols e público em muitas); ogol (competição "liga-usbequistao", jogos de 2008 em diante: `data/coleta/uzb-1/ogol/` e `data/cache/ogol-uzb-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, em várias, a matriz de resultados, e os artigos dos clubes, em `data/coleta/uzb-1/wikipedia/`); fontes novas da 1ª revisão (16/12/2026), usadas nas correções de 24/12: Wikipédia em russo (artigos das temporadas, com a matriz de resultados, a lista de jogos, a tabela e os artilheiros, em `data/coleta/uzb-1/wikipedia/ru/`) e o calendário do transfermarkt (2007 a 2026, `data/coleta/uzb-1/transfermarkt/`, extraído das páginas de `data/cache/tm-uzb-1/`). Fontes novas das pendências de fonte de 25/12/2026: o site da liga (PFL, `pfl.uz`, API `api.pfl.uz/v1/web`: 2016 e 2018 a 2026, com estádio, público, hora de início, gols e cartões; `coleta/uzb-1/baixar_pfl.py`, resumo em `data/coleta/uzb-1/pfl/`, respostas em `data/cache/pfl-uzb-1/`); as rodadas do transfermarkt com os autores dos gols (2007 a 2026; `coleta/uzb-1/baixar_tm_gols.py`, `transfermarkt/gols_<ano - 1>.json`, páginas em `data/cache/tm-uzb-1/`); a lista de artilheiros da RSSSF (`rsssf/oeztops.html`) e as páginas de temporada do Bunyodkor e do Pakhtakor na Wikipédia en (`wikipedia/clubes/*_season.txt`: a data do Lokomotiv x Bunyodkor de 2017 e a conferência da hora do site, `coleta/uzb-1/conferir_hora.py`).

**Clubes:** 42, todos do Uzbequistão. Nome atual (ou o último), na grafia da Wikipédia em inglês, sem "FC"/"FK". Identidade pela regra D-29 a, pelos artigos dos clubes e pelas listas da RSSSF (motivos no `coleta/uzb-1/clubes_uzb.py`): trocas de nome (Buxoro = Nurafshon; Andijon = Navro'z; Dinamo Samarqand = Maroqand = Afrosiyob = Samarqand-Dinamo; Dustlik = Politotdel; Khorazm = Dinamo Urganch; Bunyodkor = Quruvchi; OKMK = O.T.M.K. = Olmaliq FK...); o "Paxtakor-79" de 1992 é o MHSK (o time do exército), não o Pakhtakor; o Kokand (Temiryo'lchi, 1992-2011) e o Kokand 1912 (revivido em 2012) são dois clubes (refundação; a nota vai na classificação dos dois). Decididos pelo Guilherme (D-135, 16/12): Kokand e Kokand 1912 separados; o Chirchiq FK (1992-1995) separado do Kimyogar Chirchiq (2000-2001); o Guliston de 2000 no Guliston (com a nota da RSSSF); Kimyogar Olmaliq separado do OKMK.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado (3-0; "+:-" sem placar também fica 3-0); em 2017 os jogos do Obod depois da desistência ("awarded 0-0 loss") ficam sem placar, com o vencedor na observação; jogo abandonado sem placar dado fica de fora. A liga nunca teve mata-mata (o da página é da copa). Jogos: da RSSSF até 2008, do ogol de 2009 em diante (2011 e 2012 só pelo ogol); o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; data do ogol x data da RSSSF: vale a que o transfermarkt confirma, e sem ele a da RSSSF quando a do ogol é a do dia seguinte ou põe um clube em dois jogos no dia; os autores e o público da RSSSF entram também nos jogos do ogol (mesmo placar). Em 1996, 1997, 1999, 2000 e 2001 os jogos que a RSSSF não tem vêm da matriz de resultados da Wikipédia ru, sem data (D-136). Rodada com cabeçalho de vários dias na RSSSF (1997 e 1998, inclusive o "[Sep 30, Oct 1]" da rodada 27 de 1997, achado em 25/12): o jogo fica sem data, com "data entre ..." na observação (D-228, 25/12/2026). Autores dos gols: os da RSSSF; nos jogos sem eles, os do site da liga (2016 e 2018 a 2026) e depois os do transfermarkt (2007 a 2026), só com o mesmo placar e quando os gols somam o placar lado a lado (no transfermarkt, passo a passo). Estádio, público e cartões: o site da liga, nos jogos de mesmo placar (o público da RSSSF fica onde já havia). Correções com prova em `coleta/uzb-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; em 2018, a dos dois grupos da segunda fase. Pontos por vitória tirados da tabela (2 até 1994, 3 de 1995 em diante). Rebaixado: "Relegated" na tabela da RSSSF; "Relegation Playoff" só quando o clube não está na edição seguinte; quem caiu em campo e ficou pela desistência, exclusão ou licença negada de outro fica com a marca e a nota (D-319); licença negada, desistências e exclusões com a nota da RSSSF. Artilheiro: a lista da RSSSF conferida com a Wikipédia ru (D-75) em 1995, 2000, 2004, 2005 e 2024, e em 2003 a lista de artilheiros da RSSSF (`oeztops`), a ru e a en (Idiatullin e Mirxoldirshoyev, 26; a página da temporada dá 25 e 21); em 2017 as Wikipédias ru e en (Bikmaev, 27; a soma do transfermarkt dá 26; RC5-316); nas outras, a soma dos gols com autor quando ao menos 95% dos gols têm autor, com a Wikipédia ru/en como 2ª fonte em 2009, 2010, 2013, 2014, 2015, 2019, 2020 e 2021 (explicacoes.SEGUNDA_FONTE; uma grafia só por jogador: Dragan Ćeran, Igor Sergeyev; RC5-318).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 31.
- **Edições com alguma tabela divergente** (4; motivo no relatório, na edição): 1995, 2000, 2001, 2005.
- **Edições sem tabela para conferir** (0): nenhuma.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 8 | 2018 | 82% | 0% | 96% | 0% | 0% | 36% | 41% | 0.0 |
| 2000s | 10 | 2490 | 92% | 0% | 99% | 0% | 0% | 49% | 70% | 0.0 |
| 2010s | 10 | 2004 | 100% | 14% | 100% | 10% | 0% | 9% | 95% | 0.4 |
| 2020s | 7 | 1390 | 100% | 82% | 100% | 96% | 0% | 87% | 100% | 3.8 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 17 clubes
- 1993 a 1996: 16 clubes
- 1997: 18 clubes
- 1998 a 1999: 16 clubes
- 2000: 20 clubes
- 2001: 18 clubes
- 2002 a 2003: 16 clubes
- 2004 a 2005: 14 clubes
- 2006 a 2009: 16 clubes
- 2010 a 2014: 14 clubes
- 2015 a 2017: 16 clubes
- 2018: 12 clubes
- 2019 a 2024: 14 clubes
- 2025 a 2026: 16 clubes

**Pontos por vitória:**

- 1992 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1992 a 2017: Oliy Liga <ano>
- 2018 a 2026: Super Liga <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1992: pontos corridos, 17 clubes
- 1993 a 1996: pontos corridos, 16 clubes
- 1997: pontos corridos, 18 clubes
- 1998 a 1999: pontos corridos, 16 clubes
- 2000: pontos corridos, 20 clubes
- 2001: pontos corridos, 18 clubes
- 2002 a 2003: pontos corridos, 16 clubes
- 2004 a 2005: pontos corridos, 14 clubes
- 2006 a 2009: pontos corridos, 16 clubes
- 2010 a 2014: pontos corridos, 14 clubes
- 2015 a 2017: pontos corridos, 16 clubes
- 2018: primeira fase em pontos corridos (12 clubes) e segunda fase em dois grupos de 6 (título e rebaixamento)
- 2019 a 2024: pontos corridos, 14 clubes
- 2025 a 2026: pontos corridos, 16 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 2018: Liga (liga); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 35 edições

**Observações das edições:**

- 1992: título dividido entre Pakhtakor e Neftchi Farg'ona, os dois com 51 pontos (RSSSF: "Champions" nos dois; sem jogo extra); o Pakhtakor fica em campeão por ser o 1º da tabela da RSSSF (saldo de gols) e o Neftchi em co-campeão (D-07); a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (10 jogos dados)
- 1994: a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (1 jogo dado, Orol 3-0 Guliston); Pakhtakor x Neftchi Fergana (1994-10-29): divergência: a matriz e a tabela da Wikipédia ru dão 1:1 (Neftchi 21-9-0); fica o 2-0 da RSSSF, com o qual os jogos fecham com a tabela dela, até uma 3ª fonte
- 1995: a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (13 jogos dados, 10 deles contra o Nurafshon; o Nurafshon fica com 3 gols contra a mais na tabela, um jogo dado contado com os gols); o Nurafshon 0-3 Neftchi dado (rodada 29) fica sem data (RSSSF_JOGO); os jogos com "[?]" na página ficam sem data; Bukhara x Neftchi Fergana (1995-10-28): corrigido: a RSSSF põe o Nurafshon 0-3 Neftchi dado (rodada 29) em 28/10, o mesmo dia do Neftchi 3-1 Politotdel (rodada 24, jogado depois): o Neftchi teria dois jogos no dia; o dia do jogo dado não é conhecido (a Wikipédia ru não tem as datas de 1995)
- 1996: 3 jogo(s) da matriz de resultados da Wikipédia ru, sem data (a RSSSF não tem; D-136): com eles a tabela dos jogos fecha com a da RSSSF nos 16 clubes
- 1997: a RSSSF não tem as rodadas 1 a 7 (a página começa na rodada 8) e o ogol não tem os jogos: os 64 jogos que faltam vêm da matriz de resultados da Wikipédia ru, sem data (D-136); Atlaschi: d = 26 na classificação (a RSSSF dá 6-2-25 em 34 jogos (soma 33); a tabela e a matriz de resultados da Wikipédia ru dão 26 derrotas (pontos e gols iguais)); Khorazm: d = 18 na classificação (a RSSSF dá 13-3-19 em 34 jogos (soma 35); 34 jogos e 42 pontos só fecham com 13-3-18, que é o que dá a matriz de resultados da Wikipédia ru (a tabela da ru repete o 19)); 64 jogo(s) da matriz de resultados da Wikipédia ru, sem data (a RSSSF não tem; D-136): as rodadas 1 a 7, que a página da RSSSF não tem; com eles a tabela dos jogos fecha com a da RSSSF nos 18 clubes (com as derrotas do Khorazm e do Atlaschi corrigidas, TABELA_CORRIGE)
- 1999: nenhum rebaixado (RSSSF oez99: "No teams were relegated"); a liga passou a 20 clubes em 2000; 1 jogo(s) da matriz de resultados da Wikipédia ru, sem data (a RSSSF não tem; D-136): com ele a tabela dos jogos fecha com a da RSSSF nos 16 clubes; grafias do mesmo jogador juntadas (RC5-611, D-313): Chichelnitsky -> Chichel'nitsky (1), G. Sharipov -> G.Sharipov (1), Shulga -> Shul'ga (1)
- 2000: página da RSSSF corrigida: "Sogdiana 3-2 Bukhoro [Alikulov" vira "Sogdiana 3-2 Zarafshon [Alikulov" (rodada 26: a RSSSF dá "Sogdiana 3-2 Bukhoro", o 3º Sogdiana x Bukhoro (os outros são 0-1 na rodada 16 e Bukhoro 3-2 Sogdiana na 23); o Kasymov, que marca no jogo, é do Zarafshon (rodadas 20, 24 e 30 da página) e a matriz de resultados da Wikipédia ru tem Sogdiana 3:2 Zarafshon); 10 jogo(s) da matriz de resultados da Wikipédia ru, sem data (a RSSSF não tem; D-136): com eles a tabela dos jogos fecha com a da RSSSF em pontos, vitórias, empates e derrotas nos 20 clubes; ficam 5 diferenças de 1 gol (Bukhara, Pakhtakor, Andijon, Khorazm e Kokand) entre a tabela da RSSSF e os jogos da própria RSSSF, que a matriz da Wikipédia ru também tem; grafias do mesmo jogador juntadas (RC5-611, D-313): Kel'dyyev -> Keldyyev (1)
- 2001: "Surkhon +:- Semurg" (vitória dada sem placar) fica 3-0; a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols; o Academia tem dois jogos na rodada 33 [Nov 7] (Academia 2-1 Pakhtakor e Bukhoro 0-2 Academia): o Bukhoro x Academia fica em 07/11 (a Wikipédia ru dá o mesmo dia) e o Academia x Pakhtakor, adiado da rodada 26, sem data (RSSSF_JOGO); página da RSSSF corrigida: "Zarafshon 0.2 Pakhtakor" vira "Zarafshon 0-2 Pakhtakor" (a RSSSF (oez01, rodada 17) escreve o placar com ponto ("0.2"); com 0-2 a tabela da RSSSF fecha para os dois clubes); página da RSSSF corrigida: "Semurg 0-2 Nawbahor / Traktor ???" vira "Traktor ???" (a RSSSF repete na rodada 2 o "Semurg 0-2 Nawbahor" da rodada 1 (a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt): um Angren 0:2 Navbahor só; o outro jogo do par é Navbahor 6:1 Angren, na rodada 36): a linha repetida sai); página da RSSSF corrigida: "Pakhtakor 3-1 Nawbahor" vira "Traktor 3-1 Nawbahor" (rodada 10: a RSSSF dá "Pakhtakor 3-1 Nawbahor", mas o Pakhtakor tem o "Turon ppd Pakhtakor" na mesma rodada e o Pakhtakor 2-1 Nawbahor na 34, e o Traktor não joga na rodada 10; a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Traktor 3:1 Navbahor); página da RSSSF corrigida: "Dustlik 3-4 Neftchi" vira "Dustlik 3-4 Nasaf" (rodada 34: a RSSSF dá "Dustlik 3-4 Neftchi", mas o Neftchi joga o "Academia 1-0 Neftchi" na mesma rodada e o Dustlik 2-1 Neftchi é da 19; a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Dustlik 3:4 Nasaf); página da RSSSF corrigida: "Zarafshon 3-2 Kimyogar" vira "Zarafshon 2-3 Kimyogar" (rodada 26: a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Zarafshon 2:3 Kimyogar, e a tabela da RSSSF fecha com 2-3 para os dois); página da RSSSF corrigida: "Dustlik 3-2 Turon" vira "Turon 4-3 Dustlik" (rodada 26: a RSSSF dá "Dustlik 3-2 Turon", o 2º Dustlik x Turon em casa (o 1º é o 4-1 da rodada 12); a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Orol 4:3 Dustlik, e com ele a tabela da RSSSF fecha para os dois); página da RSSSF corrigida: "Zarafshon 0-3 Nasaf" vira "Zarafshon 1-3 Nasaf" (rodada 6: a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Zarafshon 1:3 Nasaf (o Nasaf 3:0 Zarafshon é o do returno); com 1-3 a tabela da RSSSF fecha para o Zarafshon); Akademiya Tashkent x Pakhtakor (2001-11-07): corrigido: jogo adiado da rodada 26 [Sep 11] (RSSSF oez01: "Pakhtakor ppd Academia"), que a página põe na rodada 33 [Nov 7], com o Bukhoro 0-2 Academia no mesmo dia; a lista de jogos da Wikipédia ru 2001 dá o Bukhara 0:2 Akademiya em 07/11 e não tem este jogo: fica sem data (a página põe os dois em 07/11); 12 jogo(s) da matriz de resultados da Wikipédia ru, sem data (a RSSSF não tem; D-136): com eles e os jogos trocados corrigidos (CONSERTA_TEXTO) a tabela dos jogos fecha com a da RSSSF em 17 dos 18 clubes; o Nasaf fica com 80-45 (a RSSSF dá 82-47; a matriz da Wikipédia ru também dá 80-45)
- 2002: página da RSSSF corrigida: "Pakhtakor 6-0 Zarafshon" vira "Zarafshon 0-6 Pakhtakor" (rodada 9 (jogada depois): a RSSSF dá "Pakhtakor 6-0 Zarafshon" e "Pakhtakor 4-2 Zarafshon" na 22; a matriz de resultados da Wikipédia ru tem Zarafshon 0:6 Pakhtakor); página da RSSSF corrigida: "Qyzylqum 1-2 Qoqon" vira "Qoqon 2-1 Qyzylqum" (rodada 30: a RSSSF dá "Qyzylqum 1-2 Qoqon" e "Qyzylqum 3-0 Temiryulchi" na rodada 1; a matriz de resultados da Wikipédia ru tem Kokand 2:1 Qizilqum); Mash'al Mubarek x Zarafshon Navoiy (2002-04-06): divergência: a matriz e a tabela da Wikipédia ru dão 1:0; fica o 0-1 da RSSSF, com o qual os jogos fecham com a tabela dela, até uma 3ª fonte; Nasaf x Traktor Tashkent (2002-04-27): divergência: a matriz e a tabela da Wikipédia ru dão 3:0; fica o 2-0 da RSSSF, com o qual os jogos fecham com a tabela dela, até uma 3ª fonte; grafias do mesmo jogador juntadas (RC5-611, D-313): G.Ochkuliyev -> Gochkuliyev (1)
- 2004: Bukhara: -3 ponto(s) na tabela (RSSSF; 3 pontos tirados por não pagar a taxa de participação (RSSSF oez04: "3 points deducted for non-payment of participation fees"; Wikipédia ru 2004)); Surkhon Termez: -3 ponto(s) na tabela (RSSSF; 3 pontos tirados por não pagar a taxa de participação (RSSSF oez04: "3 points deducted for non-payment of participation fees"; Wikipédia ru 2004))
- 2005: a tabela da RSSSF tem 1 gol de diferença para Traktor, Navbahor, To'palang e Lokomotiv em relação aos jogos da própria RSSSF (a matriz de resultados da Wikipédia ru tem os mesmos jogos; fica a lista de jogos); página da RSSSF corrigida: "Mash'al 2-0 Metallurg" vira "Metallurg 0-2 Mash'al" (rodada 20: a RSSSF dá "Mash'al 2-0 Metallurg" e "Mash'al 3-1 Metallurg" na rodada 7; a matriz de resultados da Wikipédia ru tem Metallurg 0:2 Mash'al (os dois gols são do Mirjalol Qosimov, do Mash'al))
- 2006: grafias do mesmo jogador juntadas (RC5-611, D-313): Arif Mirzoýew -> Arif Mirzoyew (1), Witaliy Alekperow -> Witaliý Alekperow (6)
- 2008: 2 gol(s) com o nome do jogador na grafia da fonte principal da temporada (RSSSF), pelos jogos em que as duas fontes têm os gols; autores dos gols de 1 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo)
- 2009: Bunyodkor x Metallurg Bekabad: placar da RSSSF (o ogol dá 3-1); Shurtan Guzar x Lokomotiv Tashkent: placar da RSSSF (o ogol dá 2-2); Neftchi Fergana x Navbahor Namangan: placar da RSSSF (o ogol dá 1-0); Shurtan Guzar x Mash'al Mubarek: placar da RSSSF (o ogol dá 1-1); 1 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma); 113 gol(s) com o nome do jogador na grafia da fonte principal da temporada (RSSSF), pelos jogos em que as duas fontes têm os gols; autores dos gols de 59 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo)
- 2010: 12 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma); autores dos gols de 162 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo)
- 2011: Metallurg Bekabad x Bunyodkor (2011-03-20): corrigido: o ogol inverte o mando nos dois jogos do par (20/03 Metallurg 3-1 Bunyodkor e 22/10 Bunyodkor 1-2 Metallurg); o transfermarkt dá 20/03/2011 Bunyodkor 3-1 Metallurg e 23/10/2011 Metallurg 2-1 Bunyodkor, e as matrizes da Wikipédia en e ru têm Bunyodkor 3:1 e Metallurg 2:1; Qizilqum x Bunyodkor (2011-05-15): corrigido: o ogol e a matriz da Wikipédia en dão 1-3; o transfermarkt (15/05/2011) e a matriz da Wikipédia ru dão 1-4, e com 1-4 a tabela da RSSSF (Bunyodkor 51-14, Qizilqum 23-40) fecha com os jogos; Bunyodkor x Metallurg Bekabad (2011-10-22): corrigido: o ogol inverte o mando nos dois jogos do par (20/03 Metallurg 3-1 Bunyodkor e 22/10 Bunyodkor 1-2 Metallurg); o transfermarkt dá 20/03/2011 Bunyodkor 3-1 Metallurg e 23/10/2011 Metallurg 2-1 Bunyodkor, e as matrizes da Wikipédia en e ru têm Bunyodkor 3:1 e Metallurg 2:1; a data fica a do ogol (22/10: o transfermarkt dá 23/10, sem outra fonte); Neftchi Fergana x Dinamo Samarqand: placar da Wikipédia (o ogol dá 0-0); Andijon x Neftchi Fergana: placar da Wikipédia (o ogol dá 2-1); autores dos gols de 160 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo)
- 2012: Bukhara x Andijon (2012-11-17): corrigido: o ogol e as matrizes da Wikipédia en e ru dão 1-0; o transfermarkt (17/11/2012) e a lista de jogos da Wikipédia ru dão 2-0, e com 2-0 a tabela da RSSSF (Buxoro 25-31, Andijon 29-53) fecha com os jogos; autores dos gols de 168 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo)
- 2013: Metallurg Bekabad x Qizilqum: placar da RSSSF (o ogol dá 2-0); Sogdiana Jizzakh x Dinamo Samarqand: placar da RSSSF (o ogol dá 4-2); autores dos gols de 173 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo); gols com a grafia da Wikipédia en (RC5-318, RC5-348): Igor Sergeev -> Igor Sergeyev (5)
- 2014: nenhum rebaixado: a liga passou a 16 clubes em 2015 (RSSSF oez2014: "no clubs relegated as league was extended to 16 clubs for 2015"); autores dos gols de 165 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo); gols com a grafia da Wikipédia en (RC5-318, RC5-348): Igor Sergeev -> Igor Sergeyev (10)
- 2015: 2 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma); autores dos gols de 226 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo); gols com a grafia da Wikipédia en (RC5-318, RC5-348): Igor Sergeev -> Igor Sergeyev (24)
- 2016: 1 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma); autores dos gols de 200 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo); gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Ceran -> Dragan Ćeran (11), Igor Sergeev -> Igor Sergeyev (11); Shurtan Guzar: -3 ponto(s) na tabela (RSSSF; 3 pontos tirados, motivo não informado (RSSSF oez2016: "Sho'rtan 3 points deducted"; a Wikipédia ru também só diz "снято 3 очка"))
- 2017: Metallurg Bekabad x Lokomotiv Tashkent (2017-06-30): corrigido: o ogol inverte o mando (Metallurg 1-3 Lokomotiv); a RSSSF (rodada 3) dá Lokomotiv 3-1 Metallurg, e com o mando do ogol o par Metallurg x Lokomotiv jogaria duas vezes em casa e o outro nenhuma; Shurtan Guzar x Nasaf (2017-11-09): corrigido: o ogol inverte o mando (Sho'rtan 0-3 Nasaf); a RSSSF (rodada 28) dá Nasaf 3-0 Sho'rtan, e com o mando do ogol o par Sho'rtan x Nasaf jogaria duas vezes em casa e o outro nenhuma; Lokomotiv Tashkent x Bunyodkor (2017-12-04): corrigido: o ogol põe na rodada 30 o Lokomotiv 1-0 Bunyodkor de 04/12/2017, que é a final da copa (Wikipédia en, "2017 FC Bunyodkor season": final em 04/12, 1-0); o jogo da liga é o Lokomotiv 3-2 Bunyodkor de 25/11/2017 (RSSSF, rodada 30 [Nov 25], e a mesma página da Wikipédia en: 25/11, 14:00, Lokomotiv Stadium, 2.063 pagantes); o transfermarkt dá 26/11; 7 jogo(s) sem placar no ogol entraram pela RSSSF; Lokomotiv Tashkent x Qizilqum: placar da RSSSF (o ogol dá 5-0); Dinamo Samarqand x Mash'al Mubarek: placar da RSSSF (o ogol dá 0-1); 4 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma); autores dos gols de 219 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo); gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Ceran -> Dragan Ćeran (19), Igor Sergeev -> Igor Sergeyev (13)
- 2018: primeira fase em turno e returno (12 clubes, 22 rodadas) e segunda fase em dois grupos de 6 (título e rebaixamento), em turno e returno, com os jogos da primeira fase entre os 6 contando na tabela do grupo; a classificação é a das tabelas finais dos grupos (RSSSF); OKMK x Nasaf: placar da RSSSF (o ogol dá 2-1); 24 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma); 15 gol(s) com o nome do jogador na grafia da fonte principal da temporada (transfermarkt), pelos jogos em que as duas fontes têm os gols; site da liga (pfl.uz): 16 jogos com o mesmo placar (0 com outro); mesmo dia em 16 (em 0 o site dá outro dia), estádio em 16, público em 5, 61 cartões e os autores de 13 jogos; hora de início pelo site da liga (pfl.uz) em 119 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 9 em que os dois discordam, em 6 sem a hora do transfermarkt para conferir e em 1 com a hora do site fora de 12:00-23:00 (hora de lançamento do resultado); autores dos gols de 106 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo); gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Ceran -> Dragan Ćeran (3), Igor Sergeev -> Igor Sergeyev (1)
- 2019: Bunyodkor x Bukhara (2019-04-26): corrigido: o ogol inverte o mando (Bunyodkor 2-2 Buxoro); a RSSSF (rodada 6) dá Buxoro 2-2 Bunyodkor (como a matriz da Wikipédia), e com o mando do ogol o par Bunyodkor x Buxoro jogaria duas vezes em casa e o outro nenhuma; Kokand 1912 x Lokomotiv Tashkent (2019-05-02): corrigido: o ogol inverte o mando (Qo'qon 1912 2-2 Lokomotiv); a RSSSF (rodada 7) dá Lokomotiv 2-2 Qo'qon 1912 (como a matriz da Wikipédia), e com o mando do ogol o par Qo'qon 1912 x Lokomotiv jogaria duas vezes em casa e o outro nenhuma; Kokand 1912 x Nasaf (2019-05-18): corrigido: o ogol inverte o mando nos dois jogos do par (18/05 Qo'qon 1912 0-2 Nasaf e 27/08 Nasaf 1-0 Qo'qon 1912); a RSSSF, o transfermarkt e a lista de jogos da Wikipédia ru dão 18/05 Nasaf 2-0 Qo'qon 1912 e 27/08 Qo'qon 1912 1-0 Nasaf; Nasaf x Kokand 1912 (2019-08-27): corrigido: o ogol inverte o mando nos dois jogos do par (18/05 Qo'qon 1912 0-2 Nasaf e 27/08 Nasaf 1-0 Qo'qon 1912); a RSSSF, o transfermarkt e a lista de jogos da Wikipédia ru dão 18/05 Nasaf 2-0 Qo'qon 1912 e 27/08 Qo'qon 1912 1-0 Nasaf; Pakhtakor x Andijon: placar da RSSSF (o ogol dá 5-0); Bunyodkor x Bukhara: placar da RSSSF (o ogol dá 2-1); Andijon x Qizilqum: placar da RSSSF (o ogol dá 0-0); 7 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma); site da liga (pfl.uz): 182 jogos com o mesmo placar (0 com outro); mesmo dia em 179 (em 3 o site dá outro dia), estádio em 182, público em 182, 711 cartões e os autores de 166 jogos; hora de início pelo site da liga (pfl.uz) em 152 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 27 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir; gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (23), Igor Sergeev -> Igor Sergeyev (17); cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (4)
- 2020: 115 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma); 46 gol(s) com o nome do jogador na grafia da fonte principal da temporada (site da liga (pfl.uz)), pelos jogos em que as duas fontes têm os gols; site da liga (pfl.uz): 143 jogos com o mesmo placar (8 com outro); mesmo dia em 142 (em 1 o site dá outro dia), estádio em 143, público em 55, 572 cartões (3 repetido(s) no site fora: o mesmo jogador, cor e minuto) e os autores de 130 jogos; hora de início pelo site da liga (pfl.uz) em 128 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 11 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir e em 38 com a hora do site fora de 12:00-23:00 (hora de lançamento do resultado); autores dos gols de 36 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo); gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (20), Igor Sergeev -> Igor Sergeyev (16)
- 2021: 10 gol(s) com o nome do jogador na grafia da fonte principal da temporada (site da liga (pfl.uz)), pelos jogos em que as duas fontes têm os gols; site da liga (pfl.uz): 175 jogos com o mesmo placar (0 com outro); mesmo dia em 174 (em 1 o site dá outro dia), estádio em 173, público em 133, 832 cartões (5 repetido(s) no site fora: o mesmo jogador, cor e minuto) e os autores de 156 jogos; hora de início pelo site da liga (pfl.uz) em 150 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 24 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir; autores dos gols de 7 jogos pelo transfermarkt (só onde o placar dele é o do pacote e os gols contam o placar passo a passo); gols com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (16); cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (7); grafias do mesmo jogador juntadas (RC5-611, D-313): Abdulaziz Yusupov -> Abdul Aziz Yusupov (1)
- 2022: site da liga (pfl.uz): 181 jogos com o mesmo placar (0 com outro); mesmo dia em 178 (em 3 o site dá outro dia), estádio em 177, público em 0, 791 cartões (4 repetido(s) no site fora: o mesmo jogador, cor e minuto) e os autores de 1 jogos; hora de início pelo site da liga (pfl.uz) em 118 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 60 em que os dois discordam, em 1 sem a hora do transfermarkt para conferir; cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (1); grafias do mesmo jogador juntadas (RC5-611, D-313): Abdurauf Bo'riyev -> Abdurauf Boriyev (1), Aleksandar Ješić -> Aleksandar Jesic (1), G'olib G'aybullayev -> Golib Gaybullayev (1), G'ulom-Haydar G'ulomov -> Gulom Haydar Gulomov (1), Miroslav Markovic -> Miroslav Marković (2), Muhammadali G'iyosov -> Muhammadali G‘iyosov (2), Oliver Sarkic -> Oliver Šarkić (2), Ruben Sanchez -> Rubén Sánchez (1), Ulugbek Abdullayev -> Ulug'bek Abdullayev (1), Xurshid Giyosov -> Xurshid G'iyosov (2)
- 2023: 1 gol(s) com o nome do jogador na grafia da fonte principal da temporada (RSSSF), pelos jogos em que as duas fontes têm os gols; site da liga (pfl.uz): 182 jogos com o mesmo placar (0 com outro); mesmo dia em 182 (em 0 o site dá outro dia), estádio em 180, público em 0, 772 cartões (1 repetido(s) no site fora: o mesmo jogador, cor e minuto) e os autores de 1 jogos; hora de início pelo site da liga (pfl.uz) em 119 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 63 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir; cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (5); grafias do mesmo jogador juntadas (RC5-611, D-313): Abbos G'ulomov -> Abbos Gulomov (2), Fayzullobek Jumanqo‘ziyev -> Fayzullobek Jumanqo'ziyev (1), Filip Ivanović -> Filip Ivanovic (1), G'olib G'aybullayev -> Golib Gaybullayev (1), Humoyun Sherbo'tayev -> Humoyun Sherbotayev (1), Milan Marcic -> Milan Marčić (1), Muhammadali G'iyosov -> Muhammadali G‘iyosov (4), Rubén Sánchez -> Ruben Sanchez (4), Shahzodbek G'ofurbekov -> Shahzodbek Gofurbekov (1), Tarik Isić -> Tarik Isic (2), Ulug'bek Hoshimov -> Ulugbek Hoshimov (3), Xurshid Giyosov -> Xurshid G'iyosov (4)
- 2024: 1 jogo(s) sem placar no ogol entraram pela RSSSF; 1 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma); 53 gol(s) com o nome do jogador na grafia da fonte principal da temporada (RSSSF), pelos jogos em que as duas fontes têm os gols; site da liga (pfl.uz): 182 jogos com o mesmo placar (0 com outro); mesmo dia em 182 (em 0 o site dá outro dia), estádio em 182, público em 91, 714 cartões e os autores de 85 jogos; hora de início pelo site da liga (pfl.uz) em 169 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 13 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir; cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (3); grafias do mesmo jogador juntadas (RC5-611, D-313): Abbos G'ulomov -> Abbos Gulomov (2), Abduvohid Ne'matov -> Abduvohid Nematov (2), Damjan Krajišnik -> Damjan Krajisnik (2), Fayzullobek Jumanqo'ziyev -> Fayzullobek Jumanqo‘ziyev (1), Filip Ivanović -> Filip Ivanovic (2), Humoyun Sherbo'tayev -> Humoyun Sherbotayev (1), Ivan Bulatović -> Ivan Bulatovic (1), Marko Milickovic -> Marko Milićković (2), Miljan Skrbic -> Miljan Škrbić (1), Muhammad-Ali Abdurahmonov -> Muhammadali Abdurahmonov (5), Shahzodjon Nematjonov -> Shahzodjon Ne'matjonov (2), Ulug'bek Abdullayev -> Ulugbek Abdullayev (1), Ulug'bek Hoshimov -> Ulugbek Hoshimov (1), Vladimir Jovović -> Vladimir Jovovic (1), Xurshid Giyosov -> Xurshid G'iyosov (1), Zoran Petrović -> Zoran Petrovic (1)
- 2025: 7 data(s) da RSSSF no lugar das do ogol (a RSSSF e o transfermarkt dão a mesma); 2 gol(s) com o nome do jogador na grafia da fonte principal da temporada (RSSSF), pelos jogos em que as duas fontes têm os gols; site da liga (pfl.uz): 240 jogos com o mesmo placar (0 com outro); mesmo dia em 240 (em 0 o site dá outro dia), estádio em 240, público em 0, 804 cartões e os autores de 1 jogos; hora de início pelo site da liga (pfl.uz) em 221 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 19 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir; cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (3), Igor Sergeev -> Igor Sergeyev (1); grafias do mesmo jogador juntadas (RC5-611, D-313): Abbos Gulomov -> Abbos G'ulomov (2), Abdugafur Haydarov -> Abdug'afur Haydarov (2), Abdulvohid G'ulomov -> Abdulvohid Gulomov (2), Abubakr Rizo Turdialiyev -> Abubakr-Rizo Turdialiyev (1), Alen Masovic -> Alen Mašović (1), Boburbek Yo'ldoshev -> Boburbek Yoldoshev (1), Dominik Begic -> Dominik Begić (4), Ganisher Qodirov -> G'anisher Qodirov (1), Humoyun Sherbo'tayev -> Humoyun Sherbotayev (1), Ilhom Abdug'aniyev -> Ilhom Abduganiyev (1), Islom To'xtaxo'jayev -> Islom Toxtaxojayev (2), Luis Kaçorri -> Luis Kacorri (2), Martin Sroler -> Martin Šroler (2), Rubén Sánchez -> Ruben Sanchez (2), Stefan Čolović -> Stefan Colovic (2), Ulug'bek Abdullayev -> Ulugbek Abdullayev (1), Ulug'bek Xudayberdiyev -> Ulugbek Xudayberdiyev (1), Vladimir Jovovic -> Vladimir Jovović (1), Xurshid Giyosov -> Xurshid G'iyosov (1), Zoir Juraboyev -> Zoir Jūraboyev (1)
- 2026: 1 jogo(s) sem placar no ogol entraram pela RSSSF; site da liga (pfl.uz): 239 jogos com o mesmo placar (0 com outro); mesmo dia em 239 (em 0 o site dá outro dia), estádio em 238, público em 0, 838 cartões e os autores de 0 jogos; hora de início pelo site da liga (pfl.uz) em 239 jogos, onde o transfermarkt dá a mesma (D-251); sem hora em 0 em que os dois discordam, em 0 sem a hora do transfermarkt para conferir; cartões com a grafia da Wikipédia en (RC5-318, RC5-348): Dragan Cheran -> Dragan Ćeran (1); grafias do mesmo jogador juntadas (RC5-611, D-313): Abbos G'ulomov -> Abbos Gulomov (3), Abdugafur Haydarov -> Abdug'afur Haydarov (1), Abduvohid Ne'matov -> Abduvohid Nematov (1), Boburbek Yo'ldoshev -> Boburbek Yoldoshev (1), Dominik Begic -> Dominik Begić (3), Filip Ivanović -> Filip Ivanovic (3), Humoyun Sherbo'tayev -> Humoyun Sherbotayev (1), Muhammadali G'iyosov -> Muhammadali G‘iyosov (1), Nodirxon Ne'matxonov -> Nodirxon Nematxonov (1), Nurmuhammad Abdug'aniyev -> Nurmuhammad Abdug`aniyev (2), Shahzodjon Ne'matjonov -> Shahzodjon Nematjonov (1), Ulug'bek Abdullayev -> Ulugbek Abdullayev (1), Ulugbek Hoshimov -> Ulug'bek Hoshimov (2), Vladimir Jovovic -> Vladimir Jovović (4), Xurshid Giyosov -> Xurshid G'iyosov (3)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Pakhtakor: 16
- Neftchi Fergana: 6
- Bunyodkor: 5
- Lokomotiv Tashkent: 3
- Dustlik: 2
- Navbahor Namangan: 1
- MHSK: 1
- Nasaf: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1992 | Pakhtakor | — |
| 1993 | Neftchi Fergana | Pakhtakor |
| 1994 | Neftchi Fergana | Bukhara |
| 1995 | Neftchi Fergana | MHSK |
| 1996 | Navbahor Namangan | Neftchi Fergana |
| 1997 | MHSK | Neftchi Fergana |
| 1998 | Pakhtakor | Neftchi Fergana |
| 1999 | Dustlik | Neftchi Fergana |
| 2000 | Dustlik | Neftchi Fergana |
| 2001 | Neftchi Fergana | Pakhtakor |
| 2002 | Pakhtakor | Neftchi Fergana |
| 2003 | Pakhtakor | Neftchi Fergana |
| 2004 | Pakhtakor | Neftchi Fergana |
| 2005 | Pakhtakor | Mash'al Mubarek |
| 2006 | Pakhtakor | Neftchi Fergana |
| 2007 | Pakhtakor | Bunyodkor |
| 2008 | Bunyodkor | Pakhtakor |
| 2009 | Bunyodkor | Pakhtakor |
| 2010 | Bunyodkor | Pakhtakor |
| 2011 | Bunyodkor | Nasaf |
| 2012 | Pakhtakor | Bunyodkor |
| 2013 | Bunyodkor | Lokomotiv Tashkent |
| 2014 | Pakhtakor | Lokomotiv Tashkent |
| 2015 | Pakhtakor | Lokomotiv Tashkent |
| 2016 | Lokomotiv Tashkent | Bunyodkor |
| 2017 | Lokomotiv Tashkent | Nasaf |
| 2018 | Lokomotiv Tashkent | Pakhtakor |
| 2019 | Pakhtakor | Lokomotiv Tashkent |
| 2020 | Pakhtakor | Nasaf |
| 2021 | Pakhtakor | Sogdiana Jizzakh |
| 2022 | Pakhtakor | Navbahor Namangan |
| 2023 | Pakhtakor | Nasaf |
| 2024 | Nasaf | OKMK |
| 2025 | Neftchi Fergana | Pakhtakor |
| 2026 | Neftchi Fergana | Pakhtakor |

**Rebaixados marcados na classificação:** 67 em 31 edições (só onde a tabela publicada marca a queda); quem mais caiu: Dinamo Samarqand (7), Sogdiana Jizzakh (5), Guliston (4), Andijon (4), Bukhara (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2004: Bukhara -3
- 2004: Surkhon Termez -3
- 2016: Shurtan Guzar -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/uzb-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 11)

- **2001 · 1:** «Zarafshon       0.2     Pakhtakor» → «Zarafshon       0-2     Pakhtakor»: a RSSSF (oez01, rodada 17) escreve o placar com ponto ("0.2"); com 0-2 a tabela da RSSSF fecha para os dois clubes
- **2001 · 2:** «Semurg          0-2     Nawbahor 
Traktor         ???» → «Traktor         ???»: a RSSSF repete na rodada 2 o "Semurg 0-2 Nawbahor" da rodada 1 (a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt): um Angren 0:2 Navbahor só; o outro jogo do par é Navbahor 6:1 Angren, na rodada 36): a linha repetida sai
- **2001 · 3:** «Pakhtakor       3-1     Nawbahor» → «Traktor         3-1     Nawbahor»: rodada 10: a RSSSF dá "Pakhtakor 3-1 Nawbahor", mas o Pakhtakor tem o "Turon ppd Pakhtakor" na mesma rodada e o Pakhtakor 2-1 Nawbahor na 34, e o Traktor não joga na rodada 10; a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Traktor 3:1 Navbahor
- **2001 · 4:** «Dustlik         3-4     Neftchi» → «Dustlik         3-4     Nasaf»: rodada 34: a RSSSF dá "Dustlik 3-4 Neftchi", mas o Neftchi joga o "Academia 1-0 Neftchi" na mesma rodada e o Dustlik 2-1 Neftchi é da 19; a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Dustlik 3:4 Nasaf
- **2001 · 5:** «Zarafshon       3-2     Kimyogar» → «Zarafshon       2-3     Kimyogar»: rodada 26: a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Zarafshon 2:3 Kimyogar, e a tabela da RSSSF fecha com 2-3 para os dois
- **2001 · 6:** «Dustlik         3-2     Turon» → «Turon           4-3     Dustlik»: rodada 26: a RSSSF dá "Dustlik 3-2 Turon", o 2º Dustlik x Turon em casa (o 1º é o 4-1 da rodada 12); a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Orol 4:3 Dustlik, e com ele a tabela da RSSSF fecha para os dois
- **2001 · 7:** «Zarafshon       0-3     Nasaf» → «Zarafshon       1-3     Nasaf»: rodada 6: a matriz de resultados da Wikipédia ru (D-136; revisao/UZB1/caso2001.txt) tem Zarafshon 1:3 Nasaf (o Nasaf 3:0 Zarafshon é o do returno); com 1-3 a tabela da RSSSF fecha para o Zarafshon
- **2000 · 1:** «Sogdiana    3-2 Bukhoro     [Alikulov» → «Sogdiana    3-2 Zarafshon   [Alikulov»: rodada 26: a RSSSF dá "Sogdiana 3-2 Bukhoro", o 3º Sogdiana x Bukhoro (os outros são 0-1 na rodada 16 e Bukhoro 3-2 Sogdiana na 23); o Kasymov, que marca no jogo, é do Zarafshon (rodadas 20, 24 e 30 da página) e a matriz de resultados da Wikipédia ru tem Sogdiana 3:2 Zarafshon
- **2002 · 1:** «Pakhtakor   6-0 Zarafshon» → «Zarafshon   0-6 Pakhtakor»: rodada 9 (jogada depois): a RSSSF dá "Pakhtakor 6-0 Zarafshon" e "Pakhtakor 4-2 Zarafshon" na 22; a matriz de resultados da Wikipédia ru tem Zarafshon 0:6 Pakhtakor
- **2002 · 2:** «Qyzylqum    1-2 Qoqon» → «Qoqon       2-1 Qyzylqum»: rodada 30: a RSSSF dá "Qyzylqum 1-2 Qoqon" e "Qyzylqum 3-0 Temiryulchi" na rodada 1; a matriz de resultados da Wikipédia ru tem Kokand 2:1 Qizilqum
- **2005 · 1:** «Mash'al    2-0 Metallurg» → «Metallurg  0-2 Mash'al»: rodada 20: a RSSSF dá "Mash'al 2-0 Metallurg" e "Mash'al 3-1 Metallurg" na rodada 7; a matriz de resultados da Wikipédia ru tem Metallurg 0:2 Mash'al (os dois gols são do Mirjalol Qosimov, do Mash'al)

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 5)

- **1992:** a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (10 jogos dados)
- **1994:** a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (1 jogo dado, Orol 3-0 Guliston)
- **1995:** a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols (13 jogos dados, 10 deles contra o Nurafshon; o Nurafshon fica com 3 gols contra a mais na tabela, um jogo dado contado com os gols); o Nurafshon 0-3 Neftchi dado (rodada 29) fica sem data (RSSSF_JOGO); os jogos com "[?]" na página ficam sem data
- **2001:** "Surkhon +:- Semurg" (vitória dada sem placar) fica 3-0; a tabela da RSSSF conta os jogos dados (W.O., "awarded") sem os gols: o pacote fica com o placar dado (3-0) e a conferência da tabela conta esses jogos sem gols; o Academia tem dois jogos na rodada 33 [Nov 7] (Academia 2-1 Pakhtakor e Bukhoro 0-2 Academia): o Bukhoro x Academia fica em 07/11 (a Wikipédia ru dá o mesmo dia) e o Academia x Pakhtakor, adiado da rodada 26, sem data (RSSSF_JOGO)
- **2005:** a tabela da RSSSF tem 1 gol de diferença para Traktor, Navbahor, To'palang e Lokomotiv em relação aos jogos da própria RSSSF (a matriz de resultados da Wikipédia ru tem os mesmos jogos; fica a lista de jogos)

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 11)

- **2017 · 2017-06-30 · Metallurg Bekabad · Lokomotiv Tashkent:** [mandante = Lokomotiv Tashkent, visitante = Metallurg Bekabad, gm = 3, gv = 1] o ogol inverte o mando (Metallurg 1-3 Lokomotiv); a RSSSF (rodada 3) dá Lokomotiv 3-1 Metallurg, e com o mando do ogol o par Metallurg x Lokomotiv jogaria duas vezes em casa e o outro nenhuma
- **2017 · 2017-11-09 · Shurtan Guzar · Nasaf:** [mandante = Nasaf, visitante = Shurtan Guzar, gm = 3, gv = 0] o ogol inverte o mando (Sho'rtan 0-3 Nasaf); a RSSSF (rodada 28) dá Nasaf 3-0 Sho'rtan, e com o mando do ogol o par Sho'rtan x Nasaf jogaria duas vezes em casa e o outro nenhuma
- **2019 · 2019-04-26 · Bunyodkor · Bukhara:** [mandante = Bukhara, visitante = Bunyodkor] o ogol inverte o mando (Bunyodkor 2-2 Buxoro); a RSSSF (rodada 6) dá Buxoro 2-2 Bunyodkor (como a matriz da Wikipédia), e com o mando do ogol o par Bunyodkor x Buxoro jogaria duas vezes em casa e o outro nenhuma
- **2019 · 2019-05-02 · Kokand 1912 · Lokomotiv Tashkent:** [mandante = Lokomotiv Tashkent, visitante = Kokand 1912] o ogol inverte o mando (Qo'qon 1912 2-2 Lokomotiv); a RSSSF (rodada 7) dá Lokomotiv 2-2 Qo'qon 1912 (como a matriz da Wikipédia), e com o mando do ogol o par Qo'qon 1912 x Lokomotiv jogaria duas vezes em casa e o outro nenhuma
- **2011 · 2011-03-20 · Metallurg Bekabad · Bunyodkor:** [mandante = Bunyodkor, visitante = Metallurg Bekabad, gm = 3, gv = 1] o ogol inverte o mando nos dois jogos do par (20/03 Metallurg 3-1 Bunyodkor e 22/10 Bunyodkor 1-2 Metallurg); o transfermarkt dá 20/03/2011 Bunyodkor 3-1 Metallurg e 23/10/2011 Metallurg 2-1 Bunyodkor, e as matrizes da Wikipédia en e ru têm Bunyodkor 3:1 e Metallurg 2:1
- **2011 · 2011-10-22 · Bunyodkor · Metallurg Bekabad:** [mandante = Metallurg Bekabad, visitante = Bunyodkor, gm = 2, gv = 1] o ogol inverte o mando nos dois jogos do par (20/03 Metallurg 3-1 Bunyodkor e 22/10 Bunyodkor 1-2 Metallurg); o transfermarkt dá 20/03/2011 Bunyodkor 3-1 Metallurg e 23/10/2011 Metallurg 2-1 Bunyodkor, e as matrizes da Wikipédia en e ru têm Bunyodkor 3:1 e Metallurg 2:1; a data fica a do ogol (22/10: o transfermarkt dá 23/10, sem outra fonte)
- **2019 · 2019-05-18 · Kokand 1912 · Nasaf:** [mandante = Nasaf, visitante = Kokand 1912, gm = 2, gv = 0] o ogol inverte o mando nos dois jogos do par (18/05 Qo'qon 1912 0-2 Nasaf e 27/08 Nasaf 1-0 Qo'qon 1912); a RSSSF, o transfermarkt e a lista de jogos da Wikipédia ru dão 18/05 Nasaf 2-0 Qo'qon 1912 e 27/08 Qo'qon 1912 1-0 Nasaf
- **2019 · 2019-08-27 · Nasaf · Kokand 1912:** [mandante = Kokand 1912, visitante = Nasaf, gm = 1, gv = 0] o ogol inverte o mando nos dois jogos do par (18/05 Qo'qon 1912 0-2 Nasaf e 27/08 Nasaf 1-0 Qo'qon 1912); a RSSSF, o transfermarkt e a lista de jogos da Wikipédia ru dão 18/05 Nasaf 2-0 Qo'qon 1912 e 27/08 Qo'qon 1912 1-0 Nasaf
- **2011 · 2011-05-15 · Qizilqum · Bunyodkor:** [gm = 1, gv = 4] o ogol e a matriz da Wikipédia en dão 1-3; o transfermarkt (15/05/2011) e a matriz da Wikipédia ru dão 1-4, e com 1-4 a tabela da RSSSF (Bunyodkor 51-14, Qizilqum 23-40) fecha com os jogos
- **2012 · 2012-11-17 · Bukhara · Andijon:** [gm = 2, gv = 0] o ogol e as matrizes da Wikipédia en e ru dão 1-0; o transfermarkt (17/11/2012) e a lista de jogos da Wikipédia ru dão 2-0, e com 2-0 a tabela da RSSSF (Buxoro 25-31, Andijon 29-53) fecha com os jogos
- **2017 · 2017-12-04 · Lokomotiv Tashkent · Bunyodkor:** [gm = 3, gv = 2, data = 2017-11-25] o ogol põe na rodada 30 o Lokomotiv 1-0 Bunyodkor de 04/12/2017, que é a final da copa (Wikipédia en, "2017 FC Bunyodkor season": final em 04/12, 1-0); o jogo da liga é o Lokomotiv 3-2 Bunyodkor de 25/11/2017 (RSSSF, rodada 30 [Nov 25], e a mesma página da Wikipédia en: 25/11, 14:00, Lokomotiv Stadium, 2.063 pagantes); o transfermarkt dá 26/11

### Identidade dos clubes

Regras em `coleta/uzb-1/clubes_uzb.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga uzbeque: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem "FC" e
sem "FK". As grafias variam muito entre as fontes e as épocas (Paxtakor, Pakhtakor; Farg'ona, Fergana; Novbakhor,
Navbahor, Nawbahor; So'g'diyona, Sogdiana, Sugdiyona), e de 2023 em diante a RSSSF põe a cidade entre parênteses.

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; mudança de cidade é o mesmo clube, com a
cidade de cada época na observação; a compra da vaga e a refundação geram outro clube; a fusão só continua um clube
quando o novo fica com a história dele). Do agente, pelos artigos dos clubes na Wikipédia em inglês
(data/coleta/uzb-1/wikipedia/clubes/, consulta de 16/12/2026) e pelas listas da RSSSF de trocas de nome
(rsssf/oez-names.html) e de datas de fundação (rsssf/oezfound.html):
- troca de nome, o mesmo clube: Buxoro = Nurafshon (1989-1997); Andijon = Navro'z; Dinamo Samarqand = Maroqand (1992)
  = Dinamo (1993-1997) = Afrosiyob (1997) = FK Samarqand (1998-2000) = Samarqand-Dinamo (2000-2008); Do'stlik =
  Politotdel (1993-1995); Surxon = A.S.K. (1994-1996) = "Surxon-2011" da RSSSF (2019-2021; o artigo da Wikipédia é um
  só, de 1968 em diante); Xorazm = Dinamo Urganch (1993-1996); Kosonsoy = Kosonsoychi = Kushon (1993); Guliston =
  Shifokor (até 1994); Orol Nukus = Aral = Turon Nukus (2000-2001); Qizilqum = Progress; Metallurg Bekobod; Bunyodkor
  = Quruvchi (2005-2008, trocou de nome no meio de 2008); OKMK = AGMK = O.T.M.K. = Olmaliq FK (2009-2017); Angren =
  Semurg' (2000-2001); Shahrixon = Shahrixonchi;
- o "Paxtakor-79" de 1992 não é o Pakhtakor: é o time do exército (SKA Tashkent), que virou fazenda do Pakhtakor em
  1992 e jogou como MHSK de 1993 a 1998 (Wikipédia "MHSK Tashkent" e RSSSF: "M.X.S.K Toshkent 1992- PAXTAKOR-79");
- refundação, outro clube (D-135 a, 1ª revisão de 16/12/2026, UZB1-024): o Kokand (Temiryo'lchi Qo'qon de 1992 a
  2001, Qo'qon de 2002 a 2008, Bunyodkor-Kokand de 2009 a 2011), que "em 2010-2011 deixou de existir", e o Kokand 1912,
  "revivido" em 2012 (Wikipédia en "FC Kokand 1912" e ru "Коканд 1912": "сезоны 2010—2011 клуб пропустил, фактически
  перестав существовать. В 2012 году он был возрождён"). O clube atual se diz o mesmo (um artigo só, fundado em 1912):
  a nota vai na observação da classificação dos dois (NOTA_CLUBE);
- dois clubes de Chirchiq (D-135 b, UZB1-010): o Chirchiq FK de 1992 a 1995 (Wikipédia ru "Чирчик (футбольный клуб)":
  fundado em 1988 como Selmashevets, "Chirchiq" de 1990 a 1995, extinto em 1995, 12º da Oliy Liga em 1992) e o Kimyogar
  Chirchiq de 2000 e 2001 (ru "Кимёгар (футбольный клуб, Чирчик)": fundado em 1953 como Khimik, "Kimyogar" de 1992 a
  2008; em 1992 jogava a Segunda Liga, ao mesmo tempo que o Chirchiq FK jogava a Oliy Liga). Antes um clube só;
- separados: Kimyogar Olmaliq (1992) ≠ OKMK (D-135 d, UZB1-027: o Kimyogar de Olmaliq foi extinto em 1994 e o AGMK
  fundado em 2004 "como sucessor", Wikipédia ru; a RSSSF de 2007 dá "Olmaliq FK 1992- KIMYOGAR Olmaliq"; conferido em
  24/12/2026: "Кимёгар ... существовавший в 1990-1994 годах" e "АГМК был основан в 2004 году ... как преемник
  расформированных в 1994 и 1988 годах"; dez anos sem time: outro clube); Zarafshon
  Navoiy (1965) ≠ Qizilqum (Zarafshon, hoje em Navoiy); Yangiyer ≠ Guliston; Turon Yaypan (2017) ≠ Orol Nukus ("Turon"
  de 2000 e 2001); Uz-Dong-Joo ≠ Andijon;
- o "FK Guliston" de 2000 fica no Guliston (D-135 c, UZB1-025): a RSSSF de 1999 diz que o Yangiyer "mudou para Guliston
  e trocou de nome", mas as Wikipédias en e ru contam o ano no Guliston; a nota da RSSSF vai na observação da
  classificação de 2000 (explicacoes.OBS_LINHA).
```

## 8. O que não deu para coletar

- **Fora do pacote:** o campeonato da república soviética (1926 a 1991; os clubes grandes jogavam o campeonato da URSS), a copa, a supercopa, a 2ª e a 3ª divisão (Pro Liga, Birinchi Liga) e a repescagem contra a 2ª divisão.
- **Edições sem jogos:** 0 (). **Jogos sem data:** os 90 da matriz da Wikipédia ru (1996 3, 1997 64, 1999 1, 2000 10, 2001 12: os 11 que a RSSSF não tinha e o que ocupa o lugar da linha repetida da rodada 2), os 224 das rodadas de vários dias da RSSSF (D-228) e alguns da RSSSF ("[?]" em 1995, o jogo dado Nurafshon 0-3 Neftchi e o Academia 2-1 Pakhtakor de 2001, adiado, que a página põe no dia de outro jogo do Academia: RC5-319).
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- 314 jogos sem data: 90 da matriz da Wikipédia ru (1996 3, 1997 64, 1999 1, 2000 10, 2001 12; D-136) e 224 das rodadas de vários dias da RSSSF (1997 89, 1998 135; "data entre ...", D-228). Em 2000 ficam 5 diferenças de 1 gol entre a tabela da RSSSF e os jogos. O pfl.uz só começa em 2016, o transfermarkt em 2007 e o ogol em 2008. O Sport-Express não publica a liga, e o wildstat e o fbref bloqueiam (403). Falta um arquivo de jornal uzbeque da época.
- Sem a hora dos jogos. A do ogol não é a hora local e saiu (UZB1-020, decisão do Guilherme de 24/12). O site da liga (pfl.uz) tem a hora de 2018 a 2026, mas só cerca de 85% bate com as páginas dos clubes na Wikipédia en (conferir_hora.py), e há horas de lançamento em 2020. Espera a decisão do Guilherme.
- Sem 3ª fonte: os placares de 3 jogos em que a RSSSF e a ru divergem (UZB1-016: 1994 Pakhtakor x Neftchi, 2002 Mash'al x Zarafshon e Nasaf x Traktor) e a ordem da RSSSF nos empates sem o regulamento da época (UZB1-017). A Wikipédia en não tem a matriz desses anos, o transfermarkt e o pfl.uz não cobrem e o Sport-Express não publica a liga.
- Autores dos gols ainda faltam de 1994, 1995, 1997, 1998 e 2001 (nenhum), de 2003 (90 de 779), de partes de 1996, 1999, 2000 e 2002, de 71 gols de 2016 (o transfermarkt tem 0-0 provisório em 14 jogos) e da 2ª fase de 2018 (o transfermarkt só tem a 1ª fase). Sem cartões e estádio antes de 2018: o pfl.uz só tem 2018 a 2026, com só 16 jogos de 2018, e 2016 vazio. Fonte que resolveria: o FBref (403) ou um arquivo de jornal.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/uzb-1.md`):

- UZB1-016 (baixa) C placares sem 3ª fonte — 1994, 2002: Matriz e tabela da Wikipédia ru: 1:1, 1:0 e 3:0 (Neftchi 21-9-0 51 pts em 1994; em 2002 o Mash'al 8º e o Zarafshon 16º). Não muda título nem rebaixamento. | SUGESTÃO: manter (a RSSSF tem jogos e tabela coerentes) até uma
- UZB1-017 (baixa) B classificação (empates) — 2000, 2001, 2002, 2011, 2013, 2017: Wikipédia ru dá a ordem contrária nos 7 casos; nenhuma das duas segue sempre o saldo ou sempre o confronto direto (revisao/UZB1/empates.txt). Não muda título, vaga nem rebaixamento. | SUGESTÃO (D-19, regulamento da época
- RC5-611 (baixa) D autores (apóstrofo e acento) — 1999 a 2025: revisao/RC6/AS22/grafias.txt | SUGESTÃO: um nome por jogador no mesmo clube e temporada (sem apóstrofo e acento na comparação; a grafia mais usada); fonte: data/coleta/uzb-1/pacote/gols.csv ; mexer em: coleta/uzb-1 (NOME
- RC5-613 (baixa) D texto (observação) — 2019: partidas.csv do mesmo commit: 7 jogos de 2019 com 'data da RSSSF' | SUGESTÃO: recontar depois da D-259 (7); fonte: data/coleta/uzb-1/pacote/partidas.csv ; mexer em: coleta/uzb-1/importar.py (nota da edição)

## 10. Arquivos e comandos

Código em `coleta/uzb-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga uzbeque no ogol ("liga-usbequistao") para |
| `baixar_pfl.py` | Baixa os jogos da Superliga do site da liga (PFL, pfl.uz; API pública api.pfl.uz/v1/web) e grava um resumo por |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga uzbeque para data/coleta/uzb-1/rsssf/: a lista de campeões (oezchamp.html) e uma |
| `baixar_tm_gols.py` | Baixa as rodadas ("spieltag") da liga uzbeque no transfermarkt (UZ1) e tira de cada jogo os autores dos gols, para |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/uzb-1/wikipedia/: |
| `baixar_wikipedia_ru.py` | Baixa da Wikipédia em russo os artigos de temporada ("Чемпионат Узбекистана по футболу <ano>", 1992 a 2026) para |
| `campeoes.py` | Campeão de cada temporada da liga uzbeque pela lista da RSSSF (data/coleta/uzb-1/rsssf/oezchamp.html, parte "since |
| `clubes_uzb.py` | Identidade dos clubes da liga uzbeque: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `conferir_hora.py` | Confere a hora local do site da liga (pfl.uz, baixar_pfl.py) com a das páginas de temporada dos clubes na Wikipédia en |
| `explicacoes.py` | Correções e casos especiais da liga uzbeque, com a prova de cada um. |
| `extrair_tm_hora.py` | Hora de início dos jogos pelo calendário do transfermarkt (D-251, 26/12/2026: a hora do site da liga só onde o |
| `fontes.py` | Jogos e tabelas de cada fonte da liga uzbeque, já com o nome de exibição dos clubes (clubes_uzb.py). A temporada é o |
| `importar.py` | Monta o pacote do Campeonato Uzbeque (uzb-1) em data/coleta/uzb-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga uzbeque (data/coleta/uzb-1/rsssf/oezNN.html até 2009 e oezNNNN.html de 2010 em |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/uzb-1.md) a partir do pacote e de data/coleta/uzb-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |
| `wiki_ru.py` | Lê os artigos de temporada da Wikipédia em russo (data/coleta/uzb-1/wikipedia/ru/<ano>.txt, baixar_wikipedia_ru.py). |

- Fontes baixadas: `data/coleta/uzb-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-uzb-1/`.
- Pacote: `data/coleta/uzb-1/pacote/`; relatório: `docs/coleta/uzb-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/uzb-1/baixar_ogol.py
python coleta/uzb-1/baixar_pfl.py
python coleta/uzb-1/baixar_rsssf.py
python coleta/uzb-1/baixar_tm_gols.py
python coleta/uzb-1/baixar_wikipedia.py
python coleta/uzb-1/baixar_wikipedia_ru.py
python coleta/uzb-1/importar.py
python coleta/uzb-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py uzb-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

