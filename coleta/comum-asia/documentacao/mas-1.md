# Campeonato Malaio (`mas-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/mas-1/pacote/`, do código `coleta/mas-1/` e do relatório `docs/coleta/mas-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 44, de 1982 a 2025/26; 10 sem jogos.
- **Jogos:** 4427 (4427 com placar); **gols:** 12736; **gols com autor:** 6741 (53%); **cartões:** 0.
- **Clubes:** 42; **artilheiros:** 17 edições com artilheiro (18 linhas, com empates).
- **Classificação final:** 44 edições; **tabelas publicadas guardadas para conferência:** 550 linhas.
- **No banco:** sim; **último commit do pacote:** 52999cf7.
- **Observação da competição:** Liga Malaysia (1982-1988), Liga Semi-Pro Divisyen 1 (1989-1993), Liga Perdana (1994-1997), Liga Perdana 1 (1998-2003) e Malaysia Super League (2004 em diante)

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 44, de 1982 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026): Liga Malaysia (1982-1988, a fase de classificação da Malaysia Cup), Liga Semi-Pro Divisyen 1 (1989-1993), Liga Perdana (1994-1997), Liga Perdana 1 (1998-2003) e Malaysia Super League (2004 em diante; 2005/06 a 2007/08 de dois anos, 2024/25 e 2025/26 também). Campeão, vice e 3º: a lista da RSSSF (`malaychamp.html`). 2020 interrompida pela covid. Títulos: Johor Darul Ta'zim 12, Selangor 6, Sri Pahang 5, Penang 3, Kedah Darul Aman 3, Singapore FA 2, Kuala Lumpur City 2, Perak 2, Kelantan 2, Melaka United 1, Johor FA 1, Sabah 1, Sarawak 1, Perlis 1, Negeri Sembilan 1, Lions XII 1.

**Fontes:** RSSSF (`data/coleta/mas-1/rsssf/`, pasta `tablesm/`: uma página por temporada, ver `ARQUIVO` no `ler_rsssf.py`; tabelas de todas, com só os pontos em 1987, 1989, 1990, 1991 e 1993 e só os 3 primeiros em 1982; jogos de 1989 (25 conhecidos), 1994, 1995 e 1996 em parte, de 1997 a 2010 e de 2013 em diante; autores dos gols em vários anos antigos); ogol (competição "liga-malaia", jogos de 2009, 2010 e de 2013 a 2024/25: `data/coleta/mas-1/ogol/` e `data/cache/ogol-mas-1/`; a hora passada do horário de Brasília para o da Malásia); Wikipédia em inglês (artigos das temporadas de 1989 em diante, com a tabela e a matriz de resultados, e os artigos dos clubes, em `data/coleta/mas-1/wikipedia/`); arquivo malaysiafootball-dimos (blog, `data/coleta/mas-1/dimos/`, `ler_dimos.py`): os jogos de 1987 e 1989 e a tabela de 1987, só onde fecham com a RSSSF (decisão D-98). Da revisão de 16/12/2026: o transfermarkt (datas de 15 jogos do ogol e os artilheiros de 2017 a 2022, `data/cache/tmart-mas-1/`), o Soccerway (o placar de 2001 e 3 datas de 2017 e 2019, `data/cache/sw-mas-1/`) e a Wikipédia em malaio (artilheiros). A ESPN não tem a liga. Das pendências de fonte de 25/12/2026 (`coleta/mas-1/extras.py`): o transfermarkt por rodada (`tm_rodadas.py`, 2016 a 2025/26: autores dos gols e público; `data/coleta/mas-1/transfermarkt/`, páginas em `data/cache/tm-mas-1/`), a Wikipédia em malaio (`wiki_ms.py`, `data/coleta/mas-1/wikipedia/ms/`: as caixas de jogo de 2009, 2012, 2016, 2017, 2024/25 e 2025/26, com autores e público, e as matrizes de resultados de 2011 e 2012) e o Soccerway (`soccerway.py`, data e rodada de 2011 e 2012). Com elas entram os 182 jogos de 2011 e os 182 de 2012 (as matrizes da en e da ms, com o calendário do transfermarkt e as caixas da ms em 2012 e o Soccerway em 2011), que refazem a tabela da RSSSF nos 14 clubes (o critério da D-98); 2011 tem 69 jogos sem data (rodadas 1 a 10, sem fonte com a data).

**Clubes:** 42, com o país (Singapore FA e Lions XII, de Singapura; Brunei FA e DPMM, do Brunei). Nome atual (ou o último), sem "FC"; os times estaduais com o nome do estado. Identidade pela regra D-29 a, pelos artigos dos clubes (motivos no `coleta/mas-1/clubes_mas.py`): a privatização dos times estaduais (2020-2021) é troca de nome (Kuala Lumpur City = Federal Territory; Sri Pahang = Pahang FA; Kedah Darul Aman = Kedah FA...); Johor Darul Ta'zim = Johor FC ≠ Johor FA (campeão de 1991); Kelantan The Real Warriors = Kelantan Darul Naim = Kelantan United (D-97); o "Air Force" de 1988 é o ATM (D-96); separados: Kelantan ≠ Kelantan The Real Warriors, Sarawak ≠ Sarawak United, Melaka United ≠ Melaka FC ≠ Melaka Telekom, Brunei FA ≠ DPMM, Singapore FA ≠ Lions XII.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; jogo abandonado sem placar dado fica de fora. A liga nunca teve mata-mata: o da página é da Malaysia Cup. Jogos: da RSSSF onde o ogol não tem, do ogol nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou põe um clube em dois jogos no dia. Jogo de rodada com vários dias na RSSSF ("[Apr 5,6]", "[Jul 24-26]", "[23/24.03]"; 40 de 1997, 35 de 1998 e 5 de 1999, sem outra fonte com o dia): sem data, com "data entre ... (a página dá só o intervalo)" na observação (D-228, 25/12/2026; o 1º dia só ordena os jogos, e os ids não mudam). Jogo suspenso e completado depois do minuto em que parou (3: 2023 e 2024/25): um jogo só, com o placar final, a data do início e a nota "suspenso em ... e completado em ..." (D-259; a data do fim só ordena os jogos). Autores dos gols das fontes novas só no jogo de mesmo placar e com os gols somando o placar, lado a lado; o público só onde o pacote não tinha. Correções com prova em `coleta/mas-1/explicacoes.py`. Classificação: a tabela final da RSSSF; quando ela só tem os pontos, as vitórias, empates, derrotas e gols da Wikipédia (1989, 1990 e 1993) ou do arquivo dimos (1987), com os pontos, a ordem e as notas da RSSSF; o campeão e o vice em cima. Pontos por vitória tirados da tabela, ou da época quando a tabela não tem vitórias (2 em 1983 e de 1990 a 1992; 1999: o empate decidido nos pênaltis vale 2 ou 1). Rebaixado: o marcado na tabela da RSSSF e, fora do padrão (repescagem, play-off, divisão da liga em 1989, queda que a RSSSF não marca), o que a fonte chama de queda, com o motivo na observação (D-18); quem caiu em campo e ficou pela desistência de outro (2009, Sri Pahang) fica com a marca e a nota (D-319); as saídas sem queda (desistência, licença negada, expulsão) com a nota da fonte. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor (menos onde há autores das caixas da Wikipédia ms, que dão o mesmo jogador com dois nomes); onde duas fontes dão o mesmo jogador e os mesmos gols (D-75), fica o delas.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 31.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (13): 1982, 1983, 1984, 1985, 1986, 1988, 1990, 1991, 1992, 1993, 1994, 1995, 1996.
- **Edições com menos jogos que o esperado:** 1994 (8 de 223), 1995 (7 de 210), 1996 (130 de 210).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 8 | 208 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 577 | 79% | 0% | 93% | 0% | 0% | 0% | 6% | 0.0 |
| 2000s | 10 | 1348 | 100% | 8% | 100% | 0% | 0% | 0% | 51% | 0.0 |
| 2010s | 10 | 1470 | 95% | 78% | 95% | 0% | 0% | 31% | 51% | 0.0 |
| 2020s | 6 | 824 | 100% | 80% | 100% | 0% | 0% | 63% | 100% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1982 a 1986: 16 clubes
- 1987 a 1988: 17 clubes
- 1989: 9 clubes
- 1990 a 1993: 10 clubes
- 1994: 16 clubes
- 1995 a 1997: 15 clubes
- 1998: 12 clubes
- 1999: 10 clubes
- 2000 a 2001: 12 clubes
- 2002: 14 clubes
- 2003: 13 clubes
- 2004 a 2005/06: 8 clubes
- 2006/07 a 2007/08: 13 clubes
- 2009 a 2012: 14 clubes
- 2013 a 2022: 12 clubes
- 2023: 14 clubes
- 2024/25 a 2025/26: 13 clubes

**Pontos por vitória:**

- 1982: 
- 1983: 2
- 1984 a 1989: 3
- 1990 a 1992: 2
- 1993 a 2025/26: 3

**Nome oficial:**

- 1982 a 1988: Liga Malaysia <ano>
- 1989 a 1993: Liga Semi-Pro Divisyen 1 <ano>
- 1994 a 1997: Liga Perdana <ano>
- 1998 a 2003: Liga Perdana 1 <ano>
- 2004 a 2025/26: Malaysia Super League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1982 a 1986: pontos corridos, 16 clubes (sem jogos: só a tabela final)
- 1987: pontos corridos, 17 clubes (jogos do arquivo malaysiafootball-dimos, um blog, conferidos com a tabela da RSSSF)
- 1988: pontos corridos, 17 clubes (sem jogos: só a tabela final)
- 1989: pontos corridos, 9 clubes (jogos do arquivo malaysiafootball-dimos, um blog, conferidos com a tabela da RSSSF)
- 1990 a 1993: pontos corridos, 10 clubes (sem jogos: só a tabela final)
- 1994: pontos corridos, 16 clubes (jogos incompletos)
- 1995 a 1996: pontos corridos, 15 clubes (jogos incompletos)
- 1997: pontos corridos, 15 clubes
- 1998: pontos corridos, 12 clubes
- 1999: pontos corridos, 10 clubes
- 2000 a 2001: pontos corridos, 12 clubes
- 2002: pontos corridos, 14 clubes
- 2003: pontos corridos, 13 clubes
- 2004 a 2005/06: pontos corridos, 8 clubes
- 2006/07 a 2007/08: pontos corridos, 13 clubes
- 2009 a 2012: pontos corridos, 14 clubes
- 2013 a 2019: pontos corridos, 12 clubes
- 2020: pontos corridos, 12 clubes (interrompida; jogos até a parada)
- 2021 a 2022: pontos corridos, 12 clubes
- 2023: pontos corridos, 14 clubes
- 2024/25 a 2025/26: pontos corridos, 13 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 40 edições
- RSSSF e Wikipédia: 3 edições
- RSSSF e arquivo dimos: 1 edições

**Observações das edições:**

- 1982: a liga era a fase de classificação da Malaysia Cup; a RSSSF só dá os 3 primeiros e os classificados (4º a 8º) e não tem os jogos; 16 participantes: a RSSSF dá a ordem dos 3 primeiros e, sem ordem, os 5 que ficaram do 4º ao 8º (Malacca, Pahang, Perlis, Sabah e Terengganu) e os outros 8
- 1985: o Melaka foi suspenso no meio da temporada e os resultados dele foram anulados (RSSSF malay85); a tabela tem os outros 16
- 1986: o Sabah desistiu em 18/03/1986, com 12 jogos feitos, e os resultados dele foram anulados (arquivo malaysiafootball-dimos, Piala Malaysia 1986); a tabela da RSSSF tem os outros 16; a tabela do arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/11/piala-malaysia-1986.html) fica de fora: os pontos ou os clubes diferem dos da RSSSF (decisão D-98); o arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/11/piala-malaysia-1986.html) tem 138 jogos da fase de liga (de 120), que refazem a tabela de 2 dos 16 clubes: ficam de fora (decisão D-98: o blog só onde fecha com a tabela)
- 1987: tabela com os pontos e a ordem da RSSSF e as vitórias, empates, derrotas e gols do arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/10/piala-malaysia-1987.html; blog, conferido com os pontos da RSSSF: decisão D-98); jogos do arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/10/piala-malaysia-1987.html; blog, decisão D-98): os 136 jogos refazem a tabela de todos os 17 clubes
- 1988: o arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/09/piala-malaysia-1988.html) tem 135 jogos da fase de liga (de 136), que refazem a tabela de 14 dos 17 clubes: ficam de fora (decisão D-98: o blog só onde fecha com a tabela)
- 1989: tabela com os pontos e a ordem da RSSSF e as vitórias, empates, derrotas e gols da Wikipédia en (a RSSSF só tem os pontos); Kelantan: a Wikipédia en (e a tabela do arquivo malaysiafootball-dimos) dá 26 gols contra ao Kelantan; com 26 a soma dos gols contra (203) passa a dos gols pró (202) em 1, e os 72 jogos do dimos dão 25; jogos do arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/10/liga-semi-pro-1989.html; blog, decisão D-98): os 72 jogos refazem a tabela de todos os 9 clubes; 23 dos 25 jogos conhecidos da RSSSF iguais no arquivo dimos (data, mando e placar); 2 diferente(s): fica o do dimos, com o qual a tabela fecha
- 1990: tabela com os pontos e a ordem da RSSSF (malay90) e as vitórias, empates, derrotas e gols da Wikipédia en; em 1990 a vitória valia 2 pontos (RSSSF, Wikipédia ms e arquivo malaysiafootball-dimos: Selangor 25, Singapore 25); o módulo da Wikipédia somava 3; tabela com os pontos e a ordem da RSSSF e as vitórias, empates, derrotas e gols da Wikipédia en (a RSSSF só tem os pontos); o arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/10/liga-semi-pro-1990.html) tem 88 jogos da fase de liga (de 90), que refazem a tabela de 7 dos 10 clubes: ficam de fora (decisão D-98: o blog só onde fecha com a tabela)
- 1991: a tabela do arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/12/liga-semi-pro-1991.html) fica de fora: ela não fecha por dentro (gols pró 239 e contra 245, vitórias 65 e derrotas 70) (decisão D-98); o arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2011/12/liga-semi-pro-1991.html) tem 88 jogos da fase de liga, que refazem a tabela de 5 dos 10 clubes: ficam de fora (decisão D-98: o blog só onde fecha com a tabela)
- 1992: o arquivo malaysiafootball-dimos (https://malaysiafootball-dimos.blogspot.com/2012/03/liga-semi-pro-1992.html) tem 91 jogos da fase de liga (de 90), que refazem a tabela de 7 dos 10 clubes: ficam de fora (decisão D-98: o blog só onde fecha com a tabela)
- 1993: tabela com os pontos e a ordem da RSSSF e as vitórias, empates, derrotas e gols da Wikipédia en (a RSSSF só tem os pontos); Perak: a Wikipédia en dá 3 gols pró ao Perak (erro de digitação): com 23 a soma dos gols pró da tabela (261) fecha com a dos gols contra
- 1994: a tabela da RSSSF é a de 13/08/1994, com 27 ou 28 jogos de 30 (a temporada não tinha acabado); o campeão é o da lista (Singapore FA)
- 1997: Brunei FA x Kelantan (1997-08-09): corrigido: a RSSSF (malay97) dá o Brunei FA em casa nos dois jogos do par; o arquivo dimos dá Kelantan 0-1 Brunei FA (Stadium Sultan Muhammad IV, Kota Bharu), com a mesma data e o mesmo placar; Selangor x Perak (1997-09-02): corrigido: a RSSSF (malay97) dá o Selangor em casa nos dois jogos do par; o arquivo dimos dá Perak 2-1 Selangor (Stadium Perak, Ipoh), com a mesma data e o mesmo placar; autores: 1 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (1 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam); 40 jogos de rodada com vários dias na RSSSF ("[Apr 5,6]", "[23/24.03]") ficam sem data, com "data entre ..." na observação (D-228); nenhuma outra fonte dá o dia
- 1998: Brunei FA x Olympic 2000 (1998-04-04): corrigido: a RSSSF (malay98) dá o Brunei FA em casa nos dois jogos do par; o arquivo dimos dá Olympic 2000 0-0 Brunei FA (Stadium Merdeka, Kuala Lumpur), com a mesma data e o mesmo placar; Brunei FA x Negeri Sembilan (1998-05-09): corrigido: a RSSSF (malay98) dá o Brunei FA em casa nos dois jogos do par; o arquivo dimos dá Negeri Sembilan 1-1 Brunei FA (Stadium Tuanku Abdul Rahman, Paroi), com a mesma data e o mesmo placar; 35 jogos de rodada com vários dias na RSSSF ("[Apr 5,6]", "[23/24.03]") ficam sem data, com "data entre ..." na observação (D-228); nenhuma outra fonte dá o dia
- 1999: o empate era decidido nos pênaltis, com um ponto a mais para quem ganhava (2 por empate com vitória nos pênaltis, 1 por empate com derrota); a tabela da RSSSF separa os dois empates ("2/ 3"); 5 jogos de rodada com vários dias na RSSSF ("[Apr 5,6]", "[23/24.03]") ficam sem data, com "data entre ..." na observação (D-228); nenhuma outra fonte dá o dia
- 2001: Melaka United x Kelantan (2001-07-14): corrigido: a lista de jogos da RSSSF (malay01) dá 1-1; o Soccerway dá 2-1, e com ele a tabela da RSSSF e a da Wikipédia en fecham para os dois clubes
- 2002: autores: 1 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (os gols não mudam)
- 2003: autores: 5 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (1 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam)
- 2005: a matriz de resultados da Wikipédia en tem uma célula por mando, e a temporada teve 3 turnos: em 28 jogos a célula é o placar de outro jogo do mesmo par (antes listados como diferenças); autores: 1 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (1 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam); o calendário do transfermarkt (saison 2004) dá 84 dos 84 jogos com a mesma data, o mesmo mando e o mesmo placar da RSSSF
- 2009: Kelantan x Plus FC (2009-01-03): corrigido: a RSSSF (malay09) e o transfermarkt dão 26/05/2009; o ogol dá 03/01/2009; UPB-MyTeam x Kuala Muda Naza: placar da RSSSF (o ogol dá 1-2); 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 162 jogos e público de 6 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2009; 172 placares iguais, 4 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar); autores: 11 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (5 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam)
- 2010: Selangor x Penang (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010; Negeri Sembilan x Perak (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010; Kuala Lumpur City x Kelantan (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010; Plus FC x Kedah Darul Aman (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010; Sri Pahang x Perlis (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010; Terengganu x Johor FA (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010; Johor Darul Ta'zim x T-Team (2010-07-20): corrigido: a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010; 7 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube)
- 2011: jogos de 2011 pelas fontes novas (as matrizes de resultados da Wikipédia en e ms e o Soccerway (rodadas 7 e 11 a 26)): os 182 refazem a tabela da RSSSF dos 14 clubes (critério da D-98; pendência de fonte de 25/12/2026); 1 placar(es) com uma fonte contra; 0 datas com duas fontes iguais, 113 com uma, 69 sem data
- 2012: jogos de 2012 pelas fontes novas (as matrizes de resultados da Wikipédia en e ms, as caixas de jogo da ms (data, hora e placar) e o calendário do transfermarkt (saison 2011)): os 182 refazem a tabela da RSSSF dos 14 clubes (critério da D-98; pendência de fonte de 25/12/2026); 7 placar(es) com uma fonte contra; 179 datas com duas fontes iguais, 3 com uma, 0 sem data; 18 data(s) com uma fonte contra; autores dos gols de 171 jogos e público de 69 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2012; 182 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar); autores: 8 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (5 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam)
- 2013: Perak 7º e PKNS 8º, pelos pontos (29 e 28) e pela Wikipédia en; a RSSSF inverte os dois
- 2015: Sime Darby x PDRM: placar da RSSSF (o ogol dá 1-3)
- 2016: 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 11 jogos e público de 0 pelo transfermarkt (páginas de rodada, saison_id 2015; 132 placares iguais, 0 diferentes); em 112 os gols da página não somam o placar; autores dos gols de 111 jogos e público de 122 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2016; 131 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar); autores: 19 jogador(es) com 2 ou 3 grafias no mesmo clube ficam com uma só, a mais usada na temporada (10 com o nome da lista de artilheiros ou do artigo da Wikipédia que prova que é o mesmo jogador, ou o da temporada vizinha no mesmo clube, D-313) (os gols não mudam)
- 2017: Kelantan x Melaka United (2017-01-21): corrigido: a RSSSF (malay2017) e o transfermarkt dão 21/02/2017; o ogol dá 21/01/2017; Kelantan x Johor Darul Ta'zim (2017-04-21): corrigido: a RSSSF (malay2017) e o transfermarkt dão 12/04/2017; o ogol dá 21/04/2017; PKNS x Kedah Darul Aman (2017-05-09): corrigido: o ogol, o transfermarkt e o Soccerway (int.soccerway.com, super-league-2017) dão 09/05/2017; a RSSSF (malay2017) dá 10/05/2017: fica a data das três; Sarawak x Selangor (2017-05-09): corrigido: o ogol, o transfermarkt e o Soccerway (int.soccerway.com, super-league-2017) dão 09/05/2017; a RSSSF (malay2017) dá 10/05/2017: fica a data das três; Kedah Darul Aman x Johor Darul Ta'zim (2017-11-04): corrigido: a RSSSF (malay2017) e o transfermarkt dão 28/10/2017; o ogol dá 04/11/2017; o ogol dá 0-2 nesse dia, placar de outro jogo; fica o da RSSSF e do transfermarkt (0-0), com o qual a tabela da RSSSF fecha; Kelantan x Kedah Darul Aman: placar da RSSSF (o ogol dá 1-0); autores dos gols de 125 jogos e público de 129 pelo transfermarkt (páginas de rodada, saison_id 2016; 132 placares iguais, 0 diferentes); autores dos gols de 0 jogos e público de 1 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2017; 131 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar); T-Team: -3 ponto(s) na tabela (RSSSF; punição ou bônus); Kelantan: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2018: PKNS x Kelantan (2018-03-17): corrigido: a RSSSF (malay2018) e o transfermarkt dão 09/03/2018; o ogol dá 17/03/2018; o ogol dá 4-1 nesse dia, placar de outro jogo; fica o da RSSSF e do transfermarkt (1-0), com o qual a tabela da RSSSF fecha; 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube); autores dos gols de 127 jogos e público de 10 pelo transfermarkt (páginas de rodada, saison_id 2017; 132 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar)
- 2019: Johor Darul Ta'zim x PKNS (2019-04-20): corrigido: o ogol, o transfermarkt e o Soccerway (int.soccerway.com, super-league-2019) dão 20/04/2019; a RSSSF (malay2019) dá 19/04/2019: fica a data das três; PKNP x Perak (2019-04-30): corrigido: a RSSSF (malay2019), o transfermarkt e o Soccerway dão 27/04/2019; o ogol dá 30/04/2019; o ogol dá 0-0 nesse dia, placar de outro jogo; fica o da RSSSF e do transfermarkt (0-4), com o qual a tabela da RSSSF fecha; Petaling Jaya City x Perak (2019-06-16): corrigido: a RSSSF (malay2019), o transfermarkt e o Soccerway dão 14/06/2019; o ogol dá 16/06/2019; Johor Darul Ta'zim x Petaling Jaya City (2019-07-10): corrigido: a RSSSF (malay2019), o transfermarkt e o Soccerway dão 16/07/2019; o ogol dá 10/07/2019; 8 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 125 jogos e público de 127 pelo transfermarkt (páginas de rodada, saison_id 2018; 132 placares iguais, 0 diferentes); em 3 os gols da página não somam o placar (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar)
- 2020: temporada interrompida pela covid: 11 rodadas de 22, com a tabela do dia como final (Johor Darul Ta'zim campeão); autores dos gols de 62 jogos e público de 1 pelo transfermarkt (páginas de rodada, saison_id 2019; 66 placares iguais, 0 diferentes); em 1 os gols da página não somam o placar (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar); Melaka United: -3 ponto(s) na tabela (RSSSF; punição ou bônus); PDRM: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2021: 1 jogo(s) sem placar no ogol entraram pela RSSSF; autores dos gols de 124 jogos e público de 0 pelo transfermarkt (páginas de rodada, saison_id 2020; 132 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar); Melaka United: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2022: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); autores dos gols de 124 jogos e público de 132 pelo transfermarkt (páginas de rodada, saison_id 2021; 132 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar)
- 2023: artilheiro pela Wikipédia en (lista da MFL) e pela Wikipédia ms: Ayron del Valle 23 (D-75); a soma dos autores do transfermarkt (625 de 625 gols) e a lista do transfermarkt dão 22; 1 jogo(s) sem placar no ogol entraram pela RSSSF; autores dos gols de 175 jogos e público de 182 pelo transfermarkt (páginas de rodada, saison_id 2022; 182 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar)
- 2024/25: 1 jogo(s) sem placar no ogol entraram pela RSSSF; autores dos gols de 150 jogos e público de 155 pelo transfermarkt (páginas de rodada, saison_id 2024; 156 placares iguais, 0 diferentes); autores dos gols de 0 jogos e público de 0 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2024-25; 155 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar); Kuala Lumpur City: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Kedah Darul Aman: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2025/26: autores dos gols de 149 jogos e público de 50 pelo transfermarkt (páginas de rodada, saison_id 2025; 156 placares iguais, 0 diferentes); autores dos gols de 0 jogos e público de 0 pelas caixas de jogo da Wikipédia ms (Liga Super Malaysia 2025-26; 155 placares iguais, 0 diferentes) (pendência de fonte de 25/12/2026: só nos jogos com os gols somando o placar)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Johor Darul Ta'zim: 12
- Selangor: 6
- Sri Pahang: 5
- Penang: 3
- Kedah Darul Aman: 3
- Singapore FA: 2
- Kuala Lumpur City: 2
- Perak: 2
- Kelantan: 2
- Melaka United: 1
- Johor FA: 1
- Sabah: 1
- Sarawak: 1
- Perlis: 1
- Negeri Sembilan: 1
- Lions XII: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1982 | Penang | Kuala Lumpur City |
| 1983 | Melaka United | Penang |
| 1984 | Selangor | Sri Pahang |
| 1985 | Singapore FA | Johor FA |
| 1986 | Kuala Lumpur City | Singapore FA |
| 1987 | Sri Pahang | Kuala Lumpur City |
| 1988 | Kuala Lumpur City | Singapore FA |
| 1989 | Selangor | Kuala Lumpur City |
| 1990 | Selangor | Singapore FA |
| 1991 | Johor FA | Sri Pahang |
| 1992 | Sri Pahang | Terengganu |
| 1993 | Kedah Darul Aman | Sarawak |
| 1994 | Singapore FA | Kedah Darul Aman |
| 1995 | Sri Pahang | Selangor |
| 1996 | Sabah | Kedah Darul Aman |
| 1997 | Sarawak | Kedah Darul Aman |
| 1998 | Penang | Sri Pahang |
| 1999 | Sri Pahang | Penang |
| 2000 | Selangor | Penang |
| 2001 | Penang | Terengganu |
| 2002 | Perak | Selangor |
| 2003 | Perak | Kedah Darul Aman |
| 2004 | Sri Pahang | Public Bank |
| 2005 | Perlis | Sri Pahang |
| 2005/06 | Negeri Sembilan | Melaka Telekom |
| 2006/07 | Kedah Darul Aman | Perak |
| 2007/08 | Kedah Darul Aman | Negeri Sembilan |
| 2009 | Selangor | Perlis |
| 2010 | Selangor | Kelantan |
| 2011 | Kelantan | Terengganu |
| 2012 | Kelantan | Lions XII |
| 2013 | Lions XII | Selangor |
| 2014 | Johor Darul Ta'zim | Selangor |
| 2015 | Johor Darul Ta'zim | Sri Pahang |
| 2016 | Johor Darul Ta'zim | Felda United |
| 2017 | Johor Darul Ta'zim | Sri Pahang |
| 2018 | Johor Darul Ta'zim | Perak |
| 2019 | Johor Darul Ta'zim | Sri Pahang |
| 2020 | Johor Darul Ta'zim | Kedah Darul Aman |
| 2021 | Johor Darul Ta'zim | Kedah Darul Aman |
| 2022 | Johor Darul Ta'zim | Terengganu |
| 2023 | Johor Darul Ta'zim | Selangor |
| 2024/25 | Johor Darul Ta'zim | Selangor |
| 2025/26 | Johor Darul Ta'zim | Kuching City |

**Rebaixados marcados na classificação:** 71 em 29 edições (só onde a tabela publicada marca a queda); quem mais caiu: Sabah (5), Kelantan (5), Sarawak (5), Negeri Sembilan (4), Terengganu (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2017: T-Team -3
- 2017: Kelantan -3
- 2020: Melaka United -3
- 2020: PDRM -3
- 2021: Melaka United -3
- 2024/25: Kuala Lumpur City -6
- 2024/25: Kedah Darul Aman -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/mas-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 4)

- **1998 · 1:** «Semifinals [Mar 25 and 29]
Johor       0-1 1-1 Olympic 2000
Penang      4-2 0-1 Kelantan» → «»: o torneio de classificação para a liga de 1998 ("Qualifying Tournament 1998") vem antes da tabela na página da RSSSF (malay98): os jogos dele não são da liga
- **1998 · 2:** «12.Olympic 2000   22» → «12.Olympic-2000   22»: o "2000" do nome do Olympic 2000 (a seleção olímpica) era lido como o número de jogos
- **1982 · 1:** «1.Penang  [champions]» → «1.Penang»: a nota "[champions]" na linha do Penang (malay82) impedia a leitura da linha
- **1988 · 1:** «7.Johor             16   6  8  2  32-14  36» → «7.Johor             16   6  8  2  32-14  26»: a RSSSF (malay88) dá 36 pontos ao Johor, mas 6 vitórias e 8 empates dão 26, e a linha está entre o Sarawak (27) e o Selangor (25): erro de digitação

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 1)

- **1990:** tabela com os pontos e a ordem da RSSSF (malay90) e as vitórias, empates, derrotas e gols da Wikipédia en; em 1990 a vitória valia 2 pontos (RSSSF, Wikipédia ms e arquivo malaysiafootball-dimos: Selangor 25, Singapore 25); o módulo da Wikipédia somava 3

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 23)

- **2009 · 2009-01-03 · Kelantan · Plus FC:** [data = 2009-05-26] a RSSSF (malay09) e o transfermarkt dão 26/05/2009; o ogol dá 03/01/2009
- **2010 · 2010-07-20 · Selangor · Penang:** [data = 2010-07-17] a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010
- **2010 · 2010-07-20 · Negeri Sembilan · Perak:** [data = 2010-07-17] a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010
- **2010 · 2010-07-20 · Kuala Lumpur City · Kelantan:** [data = 2010-07-17] a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010
- **2010 · 2010-07-20 · Plus FC · Kedah Darul Aman:** [data = 2010-07-17] a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010
- **2010 · 2010-07-20 · Sri Pahang · Perlis:** [data = 2010-07-17] a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010
- **2010 · 2010-07-20 · Terengganu · Johor FA:** [data = 2010-07-17] a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010
- **2010 · 2010-07-20 · Johor Darul Ta'zim · T-Team:** [data = 2010-07-17] a RSSSF (malay2010) e o transfermarkt dão 17/07/2010 (a rodada inteira); o ogol dá 20/07/2010
- **2017 · 2017-01-21 · Kelantan · Melaka United:** [data = 2017-02-21] a RSSSF (malay2017) e o transfermarkt dão 21/02/2017; o ogol dá 21/01/2017
- **2017 · 2017-04-21 · Kelantan · Johor Darul Ta'zim:** [data = 2017-04-12] a RSSSF (malay2017) e o transfermarkt dão 12/04/2017; o ogol dá 21/04/2017
- **2017 · 2017-11-04 · Kedah Darul Aman · Johor Darul Ta'zim:** [data = 2017-10-28, gm = 0, gv = 0] a RSSSF (malay2017) e o transfermarkt dão 28/10/2017; o ogol dá 04/11/2017; o ogol dá 0-2 nesse dia, placar de outro jogo; fica o da RSSSF e do transfermarkt (0-0), com o qual a tabela da RSSSF fecha
- **2018 · 2018-03-17 · PKNS · Kelantan:** [data = 2018-03-09, gm = 1, gv = 0] a RSSSF (malay2018) e o transfermarkt dão 09/03/2018; o ogol dá 17/03/2018; o ogol dá 4-1 nesse dia, placar de outro jogo; fica o da RSSSF e do transfermarkt (1-0), com o qual a tabela da RSSSF fecha
- **2019 · 2019-04-30 · PKNP · Perak:** [data = 2019-04-27, gm = 0, gv = 4] a RSSSF (malay2019), o transfermarkt e o Soccerway dão 27/04/2019; o ogol dá 30/04/2019; o ogol dá 0-0 nesse dia, placar de outro jogo; fica o da RSSSF e do transfermarkt (0-4), com o qual a tabela da RSSSF fecha
- **2019 · 2019-06-16 · Petaling Jaya City · Perak:** [data = 2019-06-14] a RSSSF (malay2019), o transfermarkt e o Soccerway dão 14/06/2019; o ogol dá 16/06/2019
- **2019 · 2019-07-10 · Johor Darul Ta'zim · Petaling Jaya City:** [data = 2019-07-16] a RSSSF (malay2019), o transfermarkt e o Soccerway dão 16/07/2019; o ogol dá 10/07/2019
- **2017 · 2017-05-09 · Sarawak · Selangor:** [data = 2017-05-09] o ogol, o transfermarkt e o Soccerway (int.soccerway.com, super-league-2017) dão 09/05/2017; a RSSSF (malay2017) dá 10/05/2017: fica a data das três
- **2017 · 2017-05-09 · PKNS · Kedah Darul Aman:** [data = 2017-05-09] o ogol, o transfermarkt e o Soccerway (int.soccerway.com, super-league-2017) dão 09/05/2017; a RSSSF (malay2017) dá 10/05/2017: fica a data das três
- **2019 · 2019-04-20 · Johor Darul Ta'zim · PKNS:** [data = 2019-04-20] o ogol, o transfermarkt e o Soccerway (int.soccerway.com, super-league-2019) dão 20/04/2019; a RSSSF (malay2019) dá 19/04/2019: fica a data das três
- **1997 · 1997-08-09 · Brunei FA · Kelantan:** [mandante = Kelantan, visitante = Brunei FA, gm = 0, gv = 1] a RSSSF (malay97) dá o Brunei FA em casa nos dois jogos do par; o arquivo dimos dá Kelantan 0-1 Brunei FA (Stadium Sultan Muhammad IV, Kota Bharu), com a mesma data e o mesmo placar
- **1997 · 1997-09-02 · Selangor · Perak:** [mandante = Perak, visitante = Selangor, gm = 2, gv = 1] a RSSSF (malay97) dá o Selangor em casa nos dois jogos do par; o arquivo dimos dá Perak 2-1 Selangor (Stadium Perak, Ipoh), com a mesma data e o mesmo placar
- **1998 · 1998-04-04 · Brunei FA · Olympic 2000:** [mandante = Olympic 2000, visitante = Brunei FA, gm = 0, gv = 0] a RSSSF (malay98) dá o Brunei FA em casa nos dois jogos do par; o arquivo dimos dá Olympic 2000 0-0 Brunei FA (Stadium Merdeka, Kuala Lumpur), com a mesma data e o mesmo placar
- **1998 · 1998-05-09 · Brunei FA · Negeri Sembilan:** [mandante = Negeri Sembilan, visitante = Brunei FA, gm = 1, gv = 1] a RSSSF (malay98) dá o Brunei FA em casa nos dois jogos do par; o arquivo dimos dá Negeri Sembilan 1-1 Brunei FA (Stadium Tuanku Abdul Rahman, Paroi), com a mesma data e o mesmo placar
- **2001 · 2001-07-14 · Melaka United · Kelantan:** [gm = 2, gv = 1] a lista de jogos da RSSSF (malay01) dá 1-1; o Soccerway dá 2-1, e com ele a tabela da RSSSF e a da Wikipédia en fecham para os dois clubes

### Jogos do ogol corrigidos (com a prova) (`OGOL_CORRIGE`, 5)

- **2019 · Selangor 2:** [clube = PKNS] na edição de 2019 do ogol (132 jogos) faltam, ante a tabela da RSSSF (malay2019), o PKNS FC e o Petaling Jaya City, e sobram "Selangor 2" e "PJ Rangers", com os mesmos jogos
- **2019 · PJ Rangers:** [clube = Petaling Jaya City] na edição de 2019 do ogol (132 jogos) faltam, ante a tabela da RSSSF (malay2019), o PKNS FC e o Petaling Jaya City, e sobram "Selangor 2" e "PJ Rangers", com os mesmos jogos
- **2021 · PBAPP FC:** [clube = Penang] na edição de 2021 do ogol falta, ante a tabela da RSSSF (malay2021), o Penang FC, e sobra "PBAPP FC" (clube da 2ª divisão), com os jogos do Penang
- **2022 · PBAPP FC:** [clube = Penang] na edição de 2022 do ogol falta, ante a tabela da RSSSF (malay2022), o Penang FC, e sobra "PBAPP FC" (clube da 2ª divisão), com os jogos do Penang
- **2022 · Sarawak FA:** [clube = Sarawak United] na edição de 2022 do ogol falta, ante a tabela da RSSSF (malay2022), o Sarawak United, e sobra "Sarawak FA", desfeito em 2021, com os jogos dele

### Identidade dos clubes

Regras em `coleta/mas-1/clubes_mas.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga malaia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem "FC" e
sem patrocinador; os times estaduais levam o nome do estado (Selangor, Perak, Sabah). Os de outro país entram com o
país dele: Singapore FA e Lions XII (SGP), Brunei FA e DPMM (BRU).

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; a compra da vaga e a refundação geram
outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos artigos dos clubes
na Wikipédia em inglês (data/coleta/mas-1/wikipedia/clubes/, consulta de 16/12/2026):
- a privatização dos times das federações estaduais (2020-2021) é troca de nome: Kuala Lumpur City = Federal Territory
  (1974) = Kuala Lumpur FA; Selangor = Selangor FA; Sri Pahang = Pahang FA; Kedah Darul Aman = Kedah FA; Penang =
  Penang FA (Pulau Pinang; "Pulau Pinang E&O" em 2005/06, com o patrocinador); Perak = Perak FA; Sabah = Sabah FA;
  Negeri Sembilan = Negeri Sembilan FA ("NAZA" em 2005/06); Terengganu = Terengganu FA; Melaka United = Malacca FA
  (desfeito em 2022); Kelantan = Kelantan FA (desfeito em 2024); ATM = Armed Forces;
- Johor Darul Ta'zim = Johor FC = PKENJ ("founded in 1972 as PKENJ FC, renamed Johor FC in 1996", nome atual em 2013)
  ≠ Johor FA, o time estadual campeão de 1991 ("Johor"), que hoje é o Johor Darul Ta'zim II (conferido em 24/12/2026:
  a en do JDT II, "Origins as Johor FA (1955–2013)", "claimed the top-flight league title in 1991", "the historic Johor
  FA state team was rebranded as Johor Darul Ta'zim II F.C." em 2014, e "Club's names: 1955–2006 Johor Football
  Association ... 2014–present Johor Darul Ta'zim II"; a en do JDT não conta o título de 1991 e fala do "former Johor
  FA" que ganhou a dobradinha);
- separados: Kelantan ≠ Kelantan The Real Warriors (= Kelantan United, de 2016, = Kelantan Darul Naim, 2024; juntos
  pela decisão D-97 de 16/12/2026, MAS1-009: o artigo en "founded 2016 as MPKB-BRI UBeS FC, 2017 as Kelantan United
  FC, 2024 as Kelantan Darul Naim FC, 2025 as Kelantan The Real Warriors FC", o transfermarkt com um clube só, verein
  77911, e a RSSSF "Kelantan United FC were renamed Kelantan Darul Naim FC"); Sarawak (o
  time da federação, desfeito em 2021) ≠ Sarawak United (comprado pela federação em 2019) ≠ Kuching City; Melaka United
  ≠ Melaka FC (2022) ≠ Melaka Telekom; Brunei FA (o time da federação do Brunei) ≠ DPMM (que "replaced the Brunei
  representative team" em 2005); Singapore FA (até 1994) ≠ Lions XII (2012-2015); T-Team ≠ Terengganu; PKNS ≠ Selangor;
  PKNP ≠ Perak; Petaling Jaya City (= MIFA, 2004) ≠ Selangor MPPJ;
- o "Air Force" de 1988 é o ATM, com o nome da época (decisão D-96 de 16/12/2026, MAS1-010: o arquivo
  malaysiafootball-dimos chama o 17º de 1988 de "ATM", com os mesmos números, e a RSSSF chama de "Air Force" também o
  time da 2ª divisão de 1992 que o dimos dá como ATM).
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1979 a 1981 (a liga era a fase de classificação da Malaysia Cup, sem campeão), a Malaysia Cup, a FA Cup, a Charity Shield, a 2ª divisão (Premier League) e a 3ª (FAM League), os campeonatos estaduais e a repescagem.
- **Edições sem jogos:** 10 (1982, 1983, 1984, 1985, 1986, 1988, 1990, 1991, 1992, 1993).
- **Edições sem jogos** (10): 1982, 1983, 1984, 1985, 1986, 1988, 1990, 1991, 1992, 1993.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Sem os jogos de 1982 a 1986, 1988 e 1990 a 1993: a RSSSF só tem as tabelas, e o arquivo dimos (1986, 1988, 1990 a 1992) não fecha com a tabela da RSSSF e fica fora (D-98). 1994, 1995 e 1996 com parte dos jogos; 1982 só com os 3 primeiros; 1991 só com os pontos. 2011 tem 69 jogos sem data (rodadas 1 a 10: as matrizes da Wikipédia não têm data, e o Soccerway só tem as rodadas 7 e 11 a 26). Fonte que resolveria: o arquivo da FAM (fam.org.my), o New Straits Times (arquivo) ou o Utusan.
- Os mandos repetidos de 1997 e 1998 (4 pares, MAS1-018) só têm a RSSSF. Fonte que resolveria: um arquivo de jornal da época (New Straits Times, Utusan) ou da federação do Brunei. O artilheiro de 2023 vem da soma dos autores do transfermarkt (22); a Wikipédia ms dá 23.
- Sem autores de 1982 a 2008 fora dos jogos da RSSSF que os têm, e de 2010, 2011, 2013, 2014 e 2015 (o transfermarkt não tem o "Course of play" antes de 2016, e a Wikipédia ms só tem as caixas de 2009, 2012 e 2016 em diante; a de 2015 só tem 36, com sobrenomes); 2009 com 514 de 544. Sem cartões (o transfermarkt por rodada só tem as expulsões) e sem estádio (as caixas da ms escrevem o mesmo estádio de vários jeitos). Fonte que resolveria: o site da Malaysian Football League (malaysianfootballleague.com) ou o FBref.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/mas-1.md`):

- RC5-612 (baixa) D autores (grafias que sobraram) — 1997, 2002, 2003, 2009, 2025/26: revisao/RC6/AS22/grafias.txt; fora dos 27 pares do RC5-352 | SUGESTÃO: juntar o Saufi Sa'adi (só o apóstrofo) e os outros só com prova, como no RC5-352; fonte: https://ms.wikipedia.org/wiki/Liga_Super_Malaysia_2009 ; mex

## 10. Arquivos e comandos

Código em `coleta/mas-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga malaia no ogol ("liga-malaia") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga malaia para data/coleta/mas-1/rsssf/: a lista de campeões (malaychamp.html) e uma |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/mas-1/wikipedia/: |
| `campeoes.py` | Campeão, vice e 3º de cada temporada da liga malaia pela lista da RSSSF (data/coleta/mas-1/rsssf/malaychamp.html, |
| `clubes_mas.py` | Identidade dos clubes da liga malaia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube. |
| `explicacoes.py` | Correções e casos especiais da liga malaia, com a prova de cada um. |
| `extras.py` | Pendências de fonte de 25/12/2026: o que entra no pacote das fontes novas (transfermarkt por rodada, Wikipédia em |
| `fontes.py` | Jogos e tabelas de cada fonte da liga malaia, já com o nome de exibição dos clubes (clubes_mas.py). A temporada é a |
| `importar.py` | Monta o pacote do Campeonato Malaio (mas-1) em data/coleta/mas-1/pacote/. |
| `ler_dimos.py` | Lê os jogos da fase de liga das páginas do arquivo malaysiafootball-dimos (blog com o resultado, a data e o estádio de |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga malaia (data/coleta/mas-1/rsssf/malayNN.html até 2009 e malayNNNN.html de 2010 em |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/mas-1.md) a partir do pacote e de data/coleta/mas-1/conferencia_detalhe.json. |
| `soccerway.py` | Jogos do feed embutido na página de resultados do Soccerway (formato Flashscore: ~AA÷id ¬AD÷hora unix ¬ER÷rodada |
| `tm_rodadas.py` | Autores dos gols e público pelas páginas de rodada ("spieltag") do transfermarkt (pendências de fonte, 25/12/2026). |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |
| `wiki_ms.py` | Caixas de jogo ("footballbox") e matriz de resultados ("fb r") dos artigos de temporada da Wikipédia em malaio |

- Fontes baixadas: `data/coleta/mas-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-mas-1/`.
- Pacote: `data/coleta/mas-1/pacote/`; relatório: `docs/coleta/mas-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/mas-1/baixar_ogol.py
python coleta/mas-1/baixar_rsssf.py
python coleta/mas-1/baixar_wikipedia.py
python coleta/mas-1/importar.py
python coleta/mas-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py mas-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

