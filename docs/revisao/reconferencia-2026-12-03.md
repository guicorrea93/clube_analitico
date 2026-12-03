# Reconferência da 3ª rodada (03/12/2026)

Os 406 achados que estavam abertos em 22/11 foram conferidos de novo, no pacote, no banco e no site:
- **261 estão corrigidos**, 136 continuam abertos e 9 não eram erro;
- 21 dos abertos são de gravidade alta, e quase todos aparecem no site;
- as correções criaram 25 achados novos (RC4-001 a RC4-025): regressões e casos novos.

O agente 1 quase não mexeu nos seus achados: são 60 abertos e só 6 corrigidos.

O trabalho foi feito em 5 grupos (G1 a G5). As notas de cada id estão na coluna `o_que_a_fonte_diz` do `achados.csv` e nos
arquivos `revisao/RC4/` (scripts) e `revisao/RC4/G1` a `G5`.

**Convenção:** o site não mostra datas, observações nem a marca de rebaixado. Um achado só de data, depois de corrigido,
fica "no ar: n/a".

## 1. Por competição (corrigido / aberto / não é erro)

| Grupo | Competição | Corrigido | Aberto | Não é erro |
|---|---|---|---|---|
| G1 | Séries A e B (agente 1) | 1 | 28 | 0 |
| G1 | Séries C e D e Copa do Brasil | 13 | 9 | 1 |
| G2 | bra-sp-1 | 34 | 6 | 2 |
| G2 | bra-sp-2 | 24 | 4 | 1 |
| G3 | eng-1 e esp-1 | 9 | 8 | 1 |
| G3 | ita-1 | 16 | 2 | 0 |
| G3 | ger-1 | 12 | 2 | 1 |
| G3 | fra-1 | 19 | 3 | 0 |
| G3 | por-1 | 15 | 3 | 0 |
| G4 | arg-1 | 29 | 12 | 2 |
| G4 | uru-1 | 14 | 10 | 1 |
| G4 | par-1 | 20 | 9 | 0 |
| G5 | chi-1 | 16 | 11 | 0 |
| G5 | col-1 | 11 | 13 | 0 |
| G5 | per-1 | 15 | 9 | 0 |
| G5 | ecu-1 | 13 | 7 | 0 |

Por agente dono:

| Agente | Corrigido | Aberto | Não é erro |
|---|---|---|---|
| coleta Brasil | 70 | 13 | 4 |
| coleta Europa | 69 | 8 | 2 |
| coleta América do Sul | 116 | 55 | 3 |
| banco e painel | 6 | 60 | 0 |

## 2. Altos que continuam abertos (21)

| Id | O que falta | No ar |
|---|---|---|
| A2-009 | Os acessos falsos de 1950, 1979, 2001 e 2002 já saíram do pacote. O site ainda os mostra, porque o bra-sp-1 lista esses clubes como participantes (RC4-014). | sim |
| UY-006 | 2003 e 2008/09 ainda com a tabela de um torneio só | sim |
| AR-005 | 2008/09 Apertura: ordem dos empatados (D-19) | sim |
| AR-010 | 1912 Asociación: jogos de 4 clubes que saíram continuam | sim |
| AR-012 | 1895: a tabela não conta os W.O. | sim |
| AR-013 | 1896: jogo repetido (22 jogos, eram 20) | sim |
| PY-003 | 1919, 1925 e 1944 com tabela cortada | sim |
| PY-004 | 1989 sem a tabela final de 12 clubes | sim |
| CO-001 | 1989 (sem campeão) com vice no site (painel: RC4-025) | sim |
| CO-002 | ordem dentro dos quadrangulares (D-02 parcial) | sim |
| CO-004 | 1966 com 350 de 364 jogos | sim |
| CO-006 | faltam jogos em 1986 e 1988 | sim |
| CO-007 | Finalización 2021 sem os rebaixados | não |
| EC-001 | 1988: LDU de Quito em 6º (RC4-023) | sim |
| EC-003 | 2012: 3º e 4º trocados | sim |
| EC-004 | falta o Deportivo Quevedo (2005 Apertura) | não |
| PE-003 | 1979 perdeu a marca do León de Huánuco | não |
| CH-005 | 1969 e 1970 sem os bônus do Nacional | sim |
| CH-007 | 1985: 2 jogos errados (falta 3ª fonte) | sim |
| CH-009 | 1997 Apertura com a tabela anual (RC4-021) | sim |
| CH-010 | faltam 53 quedas de 1955 a 1996 | não |

## 3. Regressões e achados novos (RC4-001 a RC4-025)

**Os mais importantes:**
- **RC4-004 (alta, no ar):** vices errados no Italiano antigo, que entrou pela D-05. 1901: Genoa; 1902: Milan; 1921/22 CCI: Fortitudo; 1923/24: Savoia.
- **RC4-005:** o Italiano de 1900 a 1928/29 tem o mando invertido no jogo de volta, em cerca de 2.400 jogos.
- **RC4-002:** o col-1 perdeu 118 jogos: a Finalización de 1988 e o grupo A da Copa de la Paz de 1984.
- **RC4-001:** na Copa do Brasil 2001, 10 jogos de volta foram para a data da ida. O erro veio da lista da própria revisão (QC-006).
- **RC4-018, RC4-019 e RC4-025:** o painel mostra vice quando a edição não tem campeão nem vice no banco. Casos:
  - uru-1: 1923 FUF, 1924 FUF, 1926, 1947 e 1948;
  - ita-1: 1926/27;
  - ger-1: 1903/04 e 1921/22;
  - col-1: 1989.
- **RC4-014:** clubes da A2 que só jogaram repescagem entram como participantes do bra-sp-1. Isso mantém o A2-009 no ar.
- **RC4-021 a RC4-023:** pioraram desde 22/11 o chi-1 1997 Apertura e 2011 Apertura e o ecu-1 1988.

**Os outros:**
- RC4-003: datas herdadas no col-1;
- RC4-006 a RC4-008: Italiano antigo;
- RC4-009: ordem das fases no bra-sp-1;
- RC4-010: Final do Regional no per-1;
- RC4-011 e RC4-012: Série C 1987;
- RC4-013: observações em inglês na A2;
- RC4-015 e RC4-016: grafias de jogadores e nomes de artilheiros;
- RC4-017: observação do fra-1 1992/93;
- RC4-020: a recarga não apaga sobras;
- RC4-024: o escudo do Green Cross é uma cópia do escudo do Deportes Temuco.

## 4. Decisões D-01 a D-25: foram aplicadas?

| Decisão | Aplicada? | Observação |
|---|---|---|
| D-01 | sim | Paulista 2026 e Aperturas 2026 da Argentina e do Paraguai |
| D-02 | parcial | certa no Chile, no Peru, no Equador e na Série C; na Colômbia a ordem dentro dos quadrangulares segue a campanha (CO-002); pioraram chi-1 1997 e 2011 e ecu-1 1988 |
| D-03 | parcial | o cadastro tem o nome da época; as telas não mostram (esp-1 "Atlético Aviación"; "Red Bull Brasil") |
| D-04 | sim | a: notas da Relegation (a tela não mostra); b: spareggi como "Desempate"; c: play-offs fora da A2 |
| D-05 | sim, com erros | a Itália de 1898 a 1929 entrou (RC4-004 a RC4-008); gdr-1 existe; regionais não entraram |
| D-06 | sim | Peru 1912-1921 com ordem e participantes; faltam os pontos (PE-019) |
| D-07 | sim | 1973 com dois campeões; 1891 só o Saint Andrew's; 1967 e 1968 como estavam |
| D-08 | sim | Sport campeão de 1987, com nota; o Módulo Amarelo (SA-031) não foi importado |
| D-09 | sim | Uruguai 1923, 1924 e 1926 sem campeão; Paulista 1933 e 1934 só da APEA; Copa de Oro 1936 mantida. O site ainda mostra vice nesses anos do Uruguai (RC4-019) |
| D-10 | parcial | Série C 1987 e 2000 como não oficiais, com aviso e sem título; a Série B continua com 44 edições (SB-026) |
| D-11 | sim | aviso de 2016 no site |
| D-12 | **não** | Série A 1986 ainda sem os grupos E a H (SA-016) |
| D-13 | parcial | placares mantidos; falta o aviso na Série B 1971, Grupo A |
| D-14 | sim | Copa do Brasil 1999 com a preliminar |
| D-15 | parcial | Paulista sim (W.O. sem gols); Série D 2014 ainda com 515 gols (RC-005) |
| D-16 | sim | o "Paulistinha" não entrou |
| D-17 | parcial | b e c sim (Bokšić 23; Shepherd 26 com a divergência anotada); a parcial; d não (Chile 1968 e 1998) |
| D-18 | parcial | c e d sim; a e b sem a observação (Equador 1970-1981; Pereira 1996/97) |
| D-19 | sim | Itália, Espanha 1960/61, Portugal 2005/06 e Alemanha 1979/80; falta o arg-1 2008/09 Apertura (AR-005) |
| D-20 | parcial | a e b sim (Porto 75; Braga x Benfica derrota para os dois); c não (El Nacional x Delfín 2025 continua "n/p") |
| D-21 | **não** | Pescara e Siena ainda contam como estreantes em 1945/46 (IT-011) |
| D-22 | parcial | a, b e d sim; c: 1947 sem vice no banco, mas o site mostra o Peñarol (RC4-019) |
| D-23 | sim | Catanduvense separado; AA São Bento e CA Paulista juntados; São José como decidido |
| D-24 | parcial | a, c e d sim; b sem a nota (FR-013) |
| D-25 | parcial | a, b, c, d, f, g e h sim; e não (o "Olímpia" brasileiro não virou "Olímpia-SP": PY-017) |

Achados criados pelas decisões: SC-029 e TL-005 corrigidos; SB-026 e SA-031 abertos.
