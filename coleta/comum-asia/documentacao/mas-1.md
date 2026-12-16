# Campeonato Malaio (`mas-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/mas-1/pacote/`, do código `coleta/mas-1/` e do relatório `docs/coleta/mas-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 44, de 1982 a 2025/26; 13 sem jogos.
- **Jogos:** 3880 (3880 com placar); **gols:** 11275; **gols com autor:** 1596 (14%); **cartões:** 0.
- **Clubes:** 44; **artilheiros:** 4 edições com artilheiro (6 linhas, com empates).
- **Classificação final:** 44 edições; **tabelas publicadas guardadas para conferência:** 550 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Liga Malaysia (1982-1988), Liga Semi-Pro Divisyen 1 (1989-1993), Liga Perdana (1994-1997), Liga Perdana 1 (1998-2003) e Malaysia Super League (2004 em diante)

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 44, de 1982 a 2025/26 (escopo aprovado pelo Guilherme em 16/12/2026): Liga Malaysia (1982-1988, a fase de classificação da Malaysia Cup), Liga Semi-Pro Divisyen 1 (1989-1993), Liga Perdana (1994-1997), Liga Perdana 1 (1998-2003) e Malaysia Super League (2004 em diante; 2005/06 a 2007/08 de dois anos, 2024/25 e 2025/26 também). Campeão, vice e 3º: a lista da RSSSF (`malaychamp.html`). 2020 interrompida pela covid. Títulos: Johor Darul Ta'zim 12, Selangor 6, Sri Pahang 5, Penang 3, Kedah Darul Aman 3, Singapore FA 2, Kuala Lumpur City 2, Perak 2, Kelantan 2, Melaka United 1, Johor FA 1, Sabah 1, Sarawak 1, Perlis 1, Negeri Sembilan 1, Lions XII 1.

**Fontes:** RSSSF (`data/coleta/mas-1/rsssf/`, pasta `tablesm/`: uma página por temporada, ver `ARQUIVO` no `ler_rsssf.py`; tabelas de todas, com só os pontos em 1987, 1990 e 1991 e só os 3 primeiros em 1982; jogos de 1989 (25 conhecidos), 1994, 1995 e 1996 em parte, de 1997 a 2010 e de 2013 em diante; autores dos gols em vários anos antigos); ogol (competição "liga-malaia", jogos de 2009, 2010 e de 2013 a 2024/25: `data/coleta/mas-1/ogol/` e `data/cache/ogol-mas-1/`); Wikipédia em inglês (artigos das temporadas de 1989 em diante, com a tabela e a matriz de resultados, e os artigos dos clubes, em `data/coleta/mas-1/wikipedia/`). A ESPN não tem a liga; o transfermarkt não foi baixado.

**Clubes:** 44, com o país (Singapore FA e Lions XII, de Singapura; Brunei FA e DPMM, do Brunei). Nome atual (ou o último), sem "FC"; os times estaduais com o nome do estado. Identidade pela regra D-29 a, pelos artigos dos clubes (motivos no `coleta/mas-1/clubes_mas.py`): a privatização dos times estaduais (2020-2021) é troca de nome (Kuala Lumpur City = Federal Territory; Sri Pahang = Pahang FA; Kedah Darul Aman = Kedah FA...); Johor Darul Ta'zim = Johor FC ≠ Johor FA (campeão de 1991); separados: Kelantan ≠ Kelantan Darul Naim, Sarawak ≠ Sarawak United, Melaka United ≠ Melaka FC ≠ Melaka Telekom, Brunei FA ≠ DPMM, Singapore FA ≠ Lions XII.

**Regras:** placar oficial; jogo decidido fora de campo (`awd`) com o placar dado e o de campo na observação; jogo abandonado sem placar dado fica de fora. A liga nunca teve mata-mata: o da página é da Malaysia Cup. Jogos: da RSSSF onde o ogol não tem, do ogol nos outros anos; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde o ogol discorda da RSSSF ou da matriz da Wikipédia, fica o placar que fecha a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte ou põe um clube em dois jogos no dia. Correções com prova em `coleta/mas-1/explicacoes.py`. Classificação: a tabela final da RSSSF (a da Wikipédia em 1989, 1990 e 1993, quando a RSSSF só tem os pontos), com o campeão e o vice em cima. Pontos por vitória tirados da tabela (1999: o empate decidido nos pênaltis vale 2 ou 1). Rebaixado: o marcado na tabela da RSSSF. Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 26.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2001.
- **Edições sem tabela para conferir** (17): 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 2011, 2012.
- **Edições com menos jogos que o esperado:** 1989 (25 de 72), 1994 (8 de 223), 1995 (7 de 210), 1996 (130 de 210).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 8 | 25 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 577 | 93% | 0% | 93% | 0% | 0% | 0% | 6% | 0.0 |
| 2000s | 10 | 1348 | 100% | 8% | 100% | 0% | 0% | 0% | 38% | 0.0 |
| 2010s | 10 | 1106 | 100% | 88% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 824 | 100% | 81% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1982: 3 clubes
- 1983 a 1986: 16 clubes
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
- 1984 a 1985: 3
- 1986 a 1987: 
- 1988 a 1990: 3
- 1991: 
- 1992: 2
- 1993 a 1994: 3
- 1995: 
- 1996 a 1998: 3
- 1999: 
- 2000 a 2025/26: 3

**Nome oficial:**

- 1982 a 1988: Liga Malaysia <ano>
- 1989 a 1993: Liga Semi-Pro Divisyen 1 <ano>
- 1994 a 1997: Liga Perdana <ano>
- 1998 a 2003: Liga Perdana 1 <ano>
- 2004 a 2025/26: Malaysia Super League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1982: pontos corridos, 3 clubes (sem jogos: só a tabela final)
- 1983 a 1986: pontos corridos, 16 clubes (sem jogos: só a tabela final)
- 1987 a 1988: pontos corridos, 17 clubes (sem jogos: só a tabela final)
- 1989: pontos corridos, 9 clubes (jogos incompletos)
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
- 2009 a 2010: pontos corridos, 14 clubes
- 2011 a 2012: pontos corridos, 14 clubes (sem jogos: só a tabela final)
- 2013 a 2019: pontos corridos, 12 clubes
- 2020: pontos corridos, 12 clubes (interrompida; jogos até a parada)
- 2021 a 2022: pontos corridos, 12 clubes
- 2023: pontos corridos, 14 clubes
- 2024/25 a 2025/26: pontos corridos, 13 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- nenhuma

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 41 edições
- Wikipédia: 3 edições

**Observações das edições:**

- 1982: a liga era a fase de classificação da Malaysia Cup; a RSSSF só dá os 3 primeiros e os classificados (4º a 8º) e não tem os jogos
- 1989: tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)
- 1990: tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)
- 1993: tabela da Wikipédia (a RSSSF só tem os pontos ou não tem a tabela inteira)
- 1994: a tabela da RSSSF é a de 13/08/1994, com 27 ou 28 jogos de 30 (a temporada não tinha acabado); o campeão é o da lista (Singapore FA)
- 1999: o empate era decidido nos pênaltis, com um ponto a mais para quem ganhava (2 por empate com vitória nos pênaltis, 1 por empate com derrota); a tabela da RSSSF separa os dois empates ("2/ 3")
- 2009: UPB-MyTeam x Kuala Muda Naza: placar da RSSSF (o ogol dá 1-2); 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2010: 7 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube)
- 2015: Sime Darby x PDRM: placar da RSSSF (o ogol dá 1-3)
- 2016: 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2017: Kelantan x Kedah Darul Aman: placar da RSSSF (o ogol dá 1-0); Kedah Darul Aman x Johor Darul Ta'zim: placar da RSSSF (o ogol dá 0-2); 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); T-Team: -3 ponto(s) na tabela (RSSSF; punição ou bônus); Kelantan: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2018: PKNS x Kelantan: placar da RSSSF (o ogol dá 4-1); 2 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite); 1 data(s) da RSSSF no lugar das do ogol (jogo adiado que o ogol põe no dia de outro jogo do clube)
- 2019: PKNP x Perak: placar da RSSSF (o ogol dá 0-0); 9 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2020: temporada interrompida pela covid: 11 rodadas de 22, com a tabela do dia como final (Johor Darul Ta'zim campeão); Melaka United: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2021: 1 jogo(s) sem placar no ogol entraram pela RSSSF; Melaka United: -3 ponto(s) na tabela (RSSSF; punição ou bônus)
- 2022: 1 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2023: 1 jogo(s) sem placar no ogol entraram pela RSSSF
- 2024/25: 1 jogo(s) sem placar no ogol entraram pela RSSSF; Kuala Lumpur City: -6 ponto(s) na tabela (RSSSF; punição ou bônus); Kedah Darul Aman: -3 ponto(s) na tabela (RSSSF; punição ou bônus)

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

**Rebaixados marcados na classificação:** 43 em 22 edições (só onde a tabela publicada marca a queda); quem mais caiu: Selangor (3), Terengganu (3), Kuala Lumpur City (3), Negeri Sembilan (3), PDRM (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2017: T-Team -3
- 2017: Kelantan -3
- 2020: Melaka United -3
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
  ≠ Johor FA, o time estadual campeão de 1991 ("Johor"), que hoje é o Johor Darul Ta'zim II;
- separados: Kelantan ≠ Kelantan Darul Naim (= Kelantan United, de 2016) ≠ Kelantan The Real Warriors; Sarawak (o
  time da federação, desfeito em 2021) ≠ Sarawak United (comprado pela federação em 2019) ≠ Kuching City; Melaka United
  ≠ Melaka FC (2022) ≠ Melaka Telekom; Brunei FA (o time da federação do Brunei) ≠ DPMM (que "replaced the Brunei
  representative team" em 2005); Singapore FA (até 1994) ≠ Lions XII (2012-2015); T-Team ≠ Terengganu; PKNS ≠ Selangor;
  PKNP ≠ Perak; Petaling Jaya City (= MIFA, 2004) ≠ Selangor MPPJ;
- a confirmar: o "Air Force" de 1988 (a Força Aérea; o Armed Forces não joga nesse ano) fica separado do ATM.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1979 a 1981 (a liga era a fase de classificação da Malaysia Cup, sem campeão), a Malaysia Cup, a FA Cup, a Charity Shield, a 2ª divisão (Premier League) e a 3ª (FAM League), os campeonatos estaduais e a repescagem.
- **Edições sem jogos:** 13 (1982, 1983, 1984, 1985, 1986, 1987, 1988, 1990, 1991, 1992, 1993, 2011, 2012).
- **Edições sem jogos** (13): 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1990, 1991, 1992, 1993, 2011, 2012.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Sem os jogos de 1982 a 1988 (a RSSSF só tem as tabelas da liga, que era a fase de classificação da Malaysia Cup), de 1990 a 1993 e em 2011 e 2012 (nem a RSSSF nem o ogol têm); 1989, 1994, 1995 e 1996 com parte dos jogos; 1982 só com os 3 primeiros; 1987 e 1991 só com os pontos; 1994 com a tabela de 13/08 (27 ou 28 jogos de 30). Fonte que resolveria: o arquivo da FAM (fam.org.my), o New Straits Times (arquivo) ou o Utusan.
- Tabelas que não fecham com os jogos da RSSSF (2001) e diferenças com a matriz da Wikipédia (2005: 28 placares, provavelmente o mando trocado em um dos dois), listadas em cada edição.
- Identidade a confirmar: o "Air Force" de 1988 (a Força Aérea) fica separado do ATM (Armed Forces), que não joga nesse ano; o Johor FA (campeão de 1991) é hoje o Johor Darul Ta'zim II, o time B do JDT.
- Autores dos gols só nos jogos da RSSSF que os têm; sem cartões, estádio e público; o transfermarkt não foi baixado. Fonte que resolveria: o site da Malaysian Football League (malaysianfootballleague.com) ou o FBref.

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
| `fontes.py` | Jogos e tabelas de cada fonte da liga malaia, já com o nome de exibição dos clubes (clubes_mas.py). A temporada é a |
| `importar.py` | Monta o pacote do Campeonato Malaio (mas-1) em data/coleta/mas-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga malaia (data/coleta/mas-1/rsssf/malayNN.html até 2009 e malayNNNN.html de 2010 em |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/mas-1.md) a partir do pacote e de data/coleta/mas-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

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

