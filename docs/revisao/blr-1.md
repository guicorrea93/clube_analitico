# Revisão: Campeonato Bielorrusso (`blr-1`)

Data: 25/12/2026 (1ª revisão). Revisor: grupo BLR1. Achados com o prefixo `BLR1` (8: 0 alto, 2 médios, 4 baixos e 2
`nao-e-erro`). Pacote do commit 3890fc58 ("Coleta Europa: hora local nas 58 ligas (PE-T1)"). A blr-1 **não está no banco
local** nem no site (https://clubeanalitico.pages.dev/dados/blr-1.js devolve a página inicial).

**Resumo.** Os 35 campeões e os 35 vices batem com a Wikipédia russa. Os placares estão quase perfeitos: 7.346 de 7.350
jogos iguais aos do transfermarkt. As tabelas, os rebaixamentos, os desempates de 2002 e 2004, a 2022 sem campeão e os 6
pontos do Belshina em 2013 estão certos. Os achados são de datas e de nomes: 64 datas do ogol desmentidas pelo
transfermarkt e pela RSSSF juntos (38 delas em 2025), nenhum nome da época, e o clube de Mogilev em dois cadastros. O
transfermarkt tem as datas de 1992 a 1998, que a ficha diz não existirem.

## Pacote, banco e site
- Números da ficha conferidos com os CSVs: 36 edições, 7.713 jogos (6.106 com data), 45 clubes, 10.753 gols com autor, 38
  linhas de artilheiro.
- Banco: a liga ainda não foi carregada. Site: também não está. O bloco F não se aplica.
- Teste de carga (`coleta/comum/testar_carga.py blr-1`, numa cópia no scratchpad, apagada em seguida): "blr-1: 36 edições,
  7713 jogos, 45 clubes novos -> OK".
- Varredura adaptada ao pacote (`revisao/BLR1/varredura_pacote.py`, saída em `varredura.txt`):
  - "mesmo mando repetido" em 2010 a 2012: são os três turnos (normal);
  - "pontos fora de ordem" em 2013 e 2014: é o grupo de rebaixamento (normal);
  - "fase fora de ordem" em 2013: já explicado pela coleta.
  Nenhum clube com 2 jogos no mesmo dia, nenhum jogo repetido, nenhuma data fora da temporada. As temporadas que cruzam o
  ano (1992/93 a 1994/95) não têm datas no pacote (BLR1-002).

## A. Edições e títulos
- 36 edições: a primavera de 1992, 1992/93 a 1994/95, o outono de transição de 1995 e o ano civil de 1996 a 2026. Pontos: 2
  por vitória até 1994/95 e 3 desde o outono de 1995, como as tabelas.
- Os campeões e os vices foram conferidos com o quadro das 35 páginas de temporada da Wikipédia ru, fonte que a coleta não
  usou (`revisao/BLR1/comparar_ruwiki.py`, saída em `comparar_ruwiki.txt`): todos iguais (**BLR1-007**, `nao-e-erro`).
  - 2022: sem campeão e sem vice, como a ru ("не определён") e a D-31.
  - 2026: a ru não tem a página. A tabela recalculada com os jogos do transfermarkt dá o mesmo: ML Vitebsk 68, Dinamo Minsk
    67.
- Desempates: o do título de 2002 (BATE 1-0 Neman, prorrogação) e o do rebaixamento de 2004 (Lokomotiv Vitebsk 1-4 MTZ-RIPO)
  estão na fase "Desempate", com a ordem certa na classificação (BATE 1º, Partizan 14º e Vitebsk 15º), como na RSSSF.

## B. Classificação
- 37 tabelas da ru casadas pelos números com a classificação final: 26 idênticas. As outras 11 são diferenças da ru, que a
  RSSSF não confirma (**BLR1-008**, `nao-e-erro`):
  - gols: 1995 FC Bobruisk, 2014 BATE, 2023 BATE e Shakhtyor;
  - 2020: a ru não conta o W.O. Slutsk x Smolevichi;
  - 2022: a ru conta o 4-1 de campo;
  - 1998: a ru mostra o Dinamo-93 anulado;
  - 2019: a ru põe o Neman em 9º e o Minsk em 10º; a RSSSF e a en dão o Minsk em 9º, como o pacote.
- Punições (2002, 2013, 2017, 2023, 2024, 2025): os pontos batem com as tabelas da ru (e com a RSSSF em 2023 e 2024). Em
  2013, o Belshina tem 47 pontos (6 a menos), como a RSSSF e a ru.
- Rebaixados (`revisao/BLR1/rebaixados_rsssf.txt`, contra as marcas e as notas das tabelas da RSSSF): todos certos. Isso
  inclui:
  - 1997: ninguém caiu ("no teams were relegated");
  - 2004: o Torpedo Minsk acabou, e a queda foi decidida no desempate;
  - 2011: o Vitebsk caiu no play-off;
  - 2012: o Partizan desistiu, e ninguém caiu;
  - 2017 e 2018: Krumkachy e Luch;
  - 2019 e 2021: as desistências do Torpedo Minsk e do Sputnik;
  - 2024: o Shakhtyor caiu em campo.
  O Dnepr de 2018 (16º) está como "não caiu" pela fusão com o Luch. A RSSSF confirma que o clube de Mogilev ficou ("thus
  enabling the Mahilyou club to remain at the top level"). A identidade é a pergunta BLR1-D1.

## C. Jogos
- Transfermarkt (fonte nova; `revisao/UKR1/comparar_tm.py blr-1`, saída em `revisao/BLR1/comparar_tm.txt`): 7.350 jogos
  casados, todas as temporadas menos a 1994/95, que o tm não tem. 7.346 placares iguais. Os 4 diferentes:
  - 1992 Starye Dorogi 2-0 Rechitsa: o tm dá 0-0, mas o 2-0 é o que fecha com as tabelas (erro do tm);
  - 2022: a derrota para os dois;
  - 2006 Partizan x Neman: os dois jogos do par (abaixo).
- **BLR1-001** (média) datas (`revisao/UKR1/desempate_rsssf.py blr-1`, saída em `revisao/BLR1/desempate_rsssf.txt`, lista em
  `revisao/BLR1/datas_erradas.txt`): 64 datas do ogol que o tm e a RSSSF desmentem com a mesma outra data.
  - 21 têm 2 dias ou mais de diferença (2008, 2016, 2024 e 15 em 2025) e 43 têm 1 dia (23 em 2025).
  - Em 2015, o BATE x Belshina tem as datas dos dois jogos trocadas.
  - O importador já lê as rodadas da RSSSF, mas só as usa para desfazer dois jogos no mesmo dia.
  - Nos casos de 2+ dias, a RSSSF fica com o pacote 9 vezes, e aí quem erra é o tm.
- **BLR1-002** (baixa, fonte nova) o tm tem as datas dos 1.336 jogos sem data de 1992 a 1998, menos 1994/95. Nas 106 datas
  da RSSSF que o pacote já tem nesses anos, o tm bate em 89.
- **BLR1-006** (baixa) 2006 Partizan x Neman: o ogol e a matriz en dão um mando, e o tm e a RSSSF dão o outro (com as
  datas), nos dois jogos. A tabela não muda. Precisa de uma 4ª fonte.
- Os W.O. e os resultados de tribunal (1992/93, 2004, 2007 a 2009, 2016, 2019, 2020, 2021 e 2023): o tm dá os mesmos
  placares em todos, menos a derrota para os dois de 2022. Os 15 anulados do Dinamo-93 (1998) ficam fora, como a tabela
  oficial; o tm os tem.
- Amostra por década: a comparação com o tm cobre todos os jogos de 35 das 36 temporadas.

## D. Gols e artilheiros
- Os 35 artilheiros da RSSSF foram comparados com o "Бомбардир" das páginas da ru (`revisao/BLR1/artilheiros.txt`): 32 iguais.
  **BLR1-003** (baixa):
  - em 1992/93, a ru dá também Miroslav Romashchenko (19 gols);
  - em 1999, a ru dá 22 gols a Stripeikis, e a RSSSF 21;
  - 2026 está sem artilheiro.
  Os três pedem uma 3ª fonte (D-75).
- Gols com autor: 10.753, nos anos em que a RSSSF tem as rodadas com os autores. Em nenhum dos 5.565 pares de jogo e clube
  com autor há mais autores que gols.

## E. Clubes
- Nome único (`revisao/UKR1/nomes_unicos.py`, saída em `revisao/UKR1/nomes_unicos.txt`): nenhum dos 45 nomes colide com
  clube de outro país no banco ou nos pacotes.
- Continuidade com a urs-1: o Dinamo Minsk, o único bielorrusso da liga soviética, tem a mesma chave nos dois pacotes e o
  país BLR.
- Separações da coleta, conferidas com a ru: Dinamo-93 x Dinamo Minsk; FC Bobruisk (Traktor, Fandok) x Belshina (Shinnik);
  FC Vitebsk (KIM, Dvina, Lokomotiv-96) x Lokomotiv Vitebsk (1986) x Maxline. Estão certas.
- **BLR1-004** (baixa) o EPOCAS do importador está vazio, e por isso não há nenhum nome da época (D-03): KIM, MPKC,
  MTZ-RIPO, Zvezda-BGU e Energetik-BGU, Dnepr-Transmash, Shinnik, Granit, Rukh, Vedrich... A ukr-1 tem 13.
- **BLR1-005** (média) o clube de Mogilev está em dois cadastros: "Dnepr Mogilev" até 2018 e de novo em 2022, 2024 e 2026, e
  "Dnyapro Mogilev" só em 2019. Pergunta BLR1-D1.
- Escudos: não conferidos (a liga não está no painel).

## F. Painel
- Não se aplica: a blr-1 não está no banco nem no site.

## Perguntas ao Guilherme
1. **BLR1-D1** O clube de Mogilev (Dnepr até 2018, Dnyapro em 2019, Dnepr desde 2022) vira um cadastro só, pela D-29 a 4 e
   pela RSSSF (rec.)? Ou fica como hoje (2019 à parte), ou em três cadastros, como a Wikipédia ru?

As opções e as provas estão em `RC6/decisoes_BLR1.md` e os achados em `RC6/achados_BLR1.csv`, no scratchpad da sessão. Os
scripts e as saídas estão em `revisao/BLR1/`; os scripts comuns aos dois grupos estão em `revisao/UKR1/`.

## Fontes
- Wikipédia ru: https://ru.wikipedia.org/wiki/Чемпионат_Белоруссии_по_футболу_2019 (e as outras temporadas; "1992/1993";
  sem página de 2026).
- transfermarkt: https://www.transfermarkt.com/vysheyshaya-liga/gesamtspielplan/wettbewerb/WER1/saison_id/<ano> (1991 = 1992,
  1992 = 1992/93, 1993 = 1993/94, 1994 = outono de 1995, desde 1995 = ano + 1; sem 1994/95).
- RSSSF (as páginas da coleta, usadas para as datas das rodadas e as notas das tabelas):
  https://www.rsssf.org/tablesw/witr2018.html, witr2025.html e witrtops.html.
