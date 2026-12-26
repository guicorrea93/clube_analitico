# Campeonato Moçambicano (1ª divisão) — coleta de dados

Gerado por `python coleta/moz-1/importar.py`. Pacote em `data/coleta/moz-1/pacote/`.

**Edições:** 49, de 1976 a 2026, como a lista de campeões da RSSSF (`mozchamp.html`, "Championships (49)") e a Wikipédia pt ("49 (1976-2026)"): todas com campeão. Temporadas: ano civil de 1976 a 1997, 1998/99, 1999/00 e 2000/01 em duas metades, ano civil de 2002 em diante. Pesquisa de 22/12/2026, aprovada pelo Guilherme em 22/12.

**Decisões do Guilherme (22/12, opção A nas três):** a era colonial (1955 a 1974) fica de fora; 1998 (a mini-liga do Costa do Sol, "not an official championship") e 2020 (cancelado pela Covid-19 antes da 1ª rodada) ficam de fora; de 1976 a 1999 entram a fase de zonas e a fase final, sem os campeonatos provinciais.

**Fora do pacote:** a era colonial, 1975 (sem campeonato), 1998, 2020, os campeonatos provinciais, o torneio de classificação de 1999/00 (as séries que davam 6 vagas na liga de 12), a Taça Nacional, a Supertaça e a 2ª divisão.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1976 a 1998/99 as zonas e a fase final, com parte dos jogos e das tabelas; a temporada inteira de 1999/00 em diante); ogol (Liga Moçambicana: os jogos de 1999/00 a 2026, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão, e as tabelas dos artigos de temporada, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/moz-1/clubes_moz.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória nos anos antigos). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1976 | 7 | 10 (10) | 26 | 0 | 0 / 0 | Textáfrica | jogos incompletos (só os resultados que a página traz) |
| 1977 | 10 | 20 (20) | 92 | 0 | 1 / 0 | Desportivo de Maputo | 3 grupos + fase final |
| 1978 | 10 | 21 (21) | 74 | 0 | 1 / 0 | Desportivo de Maputo | 3 grupos + fase final |
| 1979 | 16 | 71 (71) | 250 | 0 | 3 / 0 | Costa do Sol | 2 grupos + fase final |
| 1980 | 11 | 71 (71) | 181 | 0 | 2 / 0 | Costa do Sol | jogos incompletos (só os resultados que a página traz) |
| 1981 | 19 | 56 (56) | 151 | 0 | 3 / 0 | Têxtil do Púnguè | jogos incompletos (só os resultados que a página traz) |
| 1982 | 8 | 35 (35) | 74 | 0 | 0 / 0 | Ferroviário de Maputo | jogos incompletos (só os resultados que a página traz) |
| 1983 | 4 | 17 (17) | 60 | 0 | 0 / 0 | Desportivo de Maputo | jogos incompletos (só os resultados que a página traz) |
| 1984 | 6 | 24 (24) | 59 | 0 | 0 / 0 | Maxaquene | jogos incompletos (só os resultados que a página traz) |
| 1985 | 15 | 12 (12) | 52 | 0 | 1 / 0 | Maxaquene | jogos incompletos (só os resultados que a página traz) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Maxaquene |  |
| 1987 | 16 | 36 (36) | 128 | 0 | 5 / 0 | Matchedje de Maputo | 4 grupos + fase final |
| 1988 | 12 | 11 (11) | 24 | 0 | 0 / 0 | Desportivo de Maputo | jogos incompletos (só os resultados que a página traz) |
| 1989 | 12 | 24 (24) | 58 | 0 | 0 / 0 | Ferroviário de Maputo | jogos incompletos (só os resultados que a página traz) |
| 1990 | 12 | 31 (31) | 64 | 0 | 0 / 0 | Matchedje de Maputo | jogos incompletos (só os resultados que a página traz) |
| 1991 | 16 | 37 (37) | 91 | 0 | 5 / 0 | Costa do Sol | 4 grupos + fase final |
| 1992 | 8 | 57 (57) | 110 | 0 | 0 / 1 | Costa do Sol | pontos corridos |
| 1993 | 18 | 0 (0) | 0 | 0 | 0 / 0 | Costa do Sol | sem jogos (só a tabela final) |
| 1994 | 25 | 96 (96) | 205 | 0 | 1 / 0 | Costa do Sol | jogos incompletos (só os resultados que a página traz) |
| 1995 | 27 | 47 (47) | 97 | 0 | 1 / 0 | Desportivo de Maputo | jogos incompletos (só os resultados que a página traz) |
| 1996 | 6 | 7 (7) | 16 | 0 | 0 / 0 | Ferroviário de Maputo | jogos incompletos (só os resultados que a página traz) |
| 1997 | 4 | 6 (6) | 3 | 0 | 0 / 0 | Ferroviário de Maputo | jogos incompletos (só os resultados que a página traz) |
| 1998/99 | 6 | 30 (30) | 88 | 0 | 1 / 0 | Ferroviário de Maputo | fase final |
| 1999/00 | 12 | 131 (131) | 292 | 43 | 1 / 0 | Costa do Sol | pontos corridos |
| 2000/01 | 12 | 133 (133) | 268 | 18 | 1 / 0 | Costa do Sol | pontos corridos |
| 2002 | 12 | 132 (132) | 325 | 0 | 1 / 0 | Ferroviário de Maputo | pontos corridos |
| 2003 | 12 | 132 (132) | 267 | 0 | 1 / 0 | Maxaquene | pontos corridos |
| 2004 | 12 | 132 (132) | 226 | 0 | 1 / 0 | Ferroviário de Nampula | pontos corridos |
| 2005 | 12 | 132 (132) | 228 | 17 | 1 / 0 | Ferroviário de Maputo | pontos corridos |
| 2006 | 12 | 132 (132) | 194 | 13 | 1 / 0 | Desportivo de Maputo | pontos corridos |
| 2007 | 14 | 184 (184) | 295 | 0 | 1 / 0 | Costa do Sol | pontos corridos |
| 2008 | 14 | 182 (182) | 326 | 0 | 1 / 0 | Ferroviário de Maputo | pontos corridos |
| 2009 | 14 | 182 (182) | 306 | 0 | 1 / 0 | Ferroviário de Maputo | pontos corridos |
| 2010 | 14 | 182 (182) | 341 | 0 | 1 / 0 | Liga Desportiva de Maputo | pontos corridos |
| 2011 | 14 | 183 (183) | 379 | 0 | 1 / 0 | Liga Desportiva de Maputo | pontos corridos |
| 2012 | 14 | 182 (182) | 303 | 0 | 1 / 0 | Maxaquene | pontos corridos |
| 2013 | 14 | 183 (183) | 341 | 0 | 1 / 0 | Liga Desportiva de Maputo | pontos corridos |
| 2014 | 14 | 182 (182) | 362 | 0 | 1 / 0 | Liga Desportiva de Maputo | pontos corridos |
| 2015 | 14 | 182 (182) | 295 | 0 | 1 / 0 | Ferroviário de Maputo | pontos corridos |
| 2016 | 16 | 240 (240) | 456 | 0 | 1 / 0 | Ferroviário da Beira | pontos corridos |
| 2017 | 16 | 240 (240) | 448 | 0 | 1 / 0 | UD Songo | pontos corridos |
| 2018 | 16 | 240 (240) | 460 | 0 | 1 / 0 | UD Songo | pontos corridos |
| 2019 | 16 | 240 (240) | 511 | 0 | 1 / 0 | Costa do Sol | pontos corridos |
| 2021 | 14 | 182 (182) | 370 | 0 | 1 / 0 | Black Bulls | pontos corridos |
| 2022 | 12 | 132 (132) | 277 | 0 | 1 / 0 | UD Songo | pontos corridos |
| 2023 | 12 | 133 (133) | 271 | 0 | 1 / 0 | Ferroviário da Beira | pontos corridos |
| 2024 | 12 | 132 (132) | 298 | 0 | 1 / 0 | Black Bulls | pontos corridos |
| 2025 | 14 | 158 (158) | 332 | 0 | 1 / 0 | UD Songo | pontos corridos |
| 2026 | 14 | 182 (182) | 329 | 0 | 1 / 0 | Black Bulls | pontos corridos |

## Conferência e correções, edição a edição

### 1976

- Semifinal Académica de Maputo x Desportivo de Maputo: a volta (0-2) foi na prorrogação ("[* aet]"); a marca saiu da linha para que ela fosse lida (ver CONSERTA_TEXTO).
- jogos incompletos (só os resultados que a página traz)
- três jogos da fase de zonas ficam de fora: a página não dá o nome do adversário ("Nampula champions", "Manica e Sofala runners-up", "Inhambane champions")
- linha lida como jogo e descartada (clube não reconhecido): moz76:31 «AD Pemba x Nampula champions»
- linha lida como jogo e descartada (clube não reconhecido): moz76:35 «Desportivo de Tete x Manica e Sofala runners-up»
- linha lida como jogo e descartada (clube não reconhecido): moz76:38 «Desportivo de Maputo x Inhambane champions»
- W.O./pontos para o mandante — Textáfrica Cecil de Luabo (s/d): bt
- W.O./pontos para o mandante — AD Pemba Desportivo de Tete (s/d): bt

### 1977

- sem ocorrências

### 1978

- abandonado/suspenso, sem valer — Desportivo de Maputo Sporting da Beira (1978-10-25): 1-0; referee Arnaldo ended match at 83'; to replay

### 1979

- sem ocorrências

### 1980

- jogos incompletos (só os resultados que a página traz)
- a página só traz a ordem da Zona Norte (sem jogos nem números) e os jogos da Zona Sul e da fase final

### 1981

- jogos incompletos (só os resultados que a página traz)
- a fase final só tem 5 resultados e a classificação só os três primeiros (Têxtil do Púnguè, Maxaquene e Ferroviário de Maputo) e o último (Palmeiras de Quelimane)

### 1982

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final da página, sem os gols
- W.O./pontos para o mandante — Estrela Vermelha de Maputo Muhaivire de Nampula (1982-09-05): bt
- W.O./pontos para o mandante — Textáfrica Têxtil do Púnguè (1982-10-17): bt
- W.O./pontos para o mandante — Maxaquene Ferroviário de Maputo (1982-10-17): bt
- W.O./pontos para o visitante — Sporting da Beira Estrela Vermelha de Maputo (1982-10-17): lt
- W.O./pontos para o mandante — Desportivo de Maputo Muhaivire de Nampula (1982-10-17): bt

### 1983

- jogos incompletos (só os resultados que a página traz)
- a página só traz os quatro primeiros da tabela final (Desportivo de Maputo, Estrela Vermelha de Maputo, Ferroviário de Maputo e Maxaquene) e os rebaixados (Têxtil do Púnguè, AD Pemba e Muhaivire)

### 1984

- jogos incompletos (só os resultados que a página traz)
- a página só traz o 1º, o 2º e do 9º ao 12º da tabela final; diz "relegated" nos três últimos, mas a nota de baixo diz "no relegations and no promotions" (a temporada seguinte foi por zonas)

### 1985

- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o mandante — Nova Aliança Sporting de Nampula (s/d): bt

### 1986

- a página só traz o campeão (Maxaquene): "Preliminary stage: No data"

### 1987

- decidido fora de campo — Ferroviário da Beira Maxaquene (1987-10-07): awarded 2-0, Maxaquene fielded inelegible player; originally 0-1

### 1988

- jogos incompletos (só os resultados que a página traz)
- a página só traz alguns jogos, o campeão (Desportivo de Maputo), o vice (Costa do Sol) e os rebaixados (Maragra, Estrela Vermelha de Pemba e Nova Aliança)

### 1989

- jogos incompletos (só os resultados que a página traz)
- a página só traz alguns jogos e os três primeiros ("Ferroviário do Maputo won championship. Desportivo do Maputo runners up. Maxaquene third position.")

### 1990

- jogos incompletos (só os resultados que a página traz)
- a página só traz as cinco primeiras rodadas (e a tabela depois delas) de um campeonato de 22, e o campeão (Matchedje de Maputo)
- tabela moz90:82 fora da conferência: tabela depois da 5ª rodada (de 22): não é a final
- W.O./pontos para o visitante — Estrela Vermelha de Quelimane Sporting da Beira (1990-04-10): lt
- W.O./pontos para o visitante — Matchedje de Maputo Desportivo de Maputo (1990-05-02): lt
- W.O./pontos para o visitante — AD Pemba Costa do Sol (s/d): lt

### 1991

- corrigido — Clube de Gaza x Costa do Sol (1991-10-20): jogo mandado repetir por erro do árbitro ("to replay"); a repetição de 3/11 é a que vale (a tabela conta 6 jogos)
- W.O./pontos para o visitante — Têxtil do Púnguè Matchedje de Lichinga (1991-09-22): lt
- W.O./pontos para o visitante — Palmeiras de Quelimane Ferroviário de Maputo (1991-09-22): lt
- não jogado — AD Pemba Ferroviário de Nampula (1991-09-22): AD Pemba dns due financial reasons
- não jogado — Matchedje de Maputo AD Pemba (1991-09-25): AD Pemba dns due financial reasons
- não jogado — AD Pemba Clube de Gaza (1991-09-29): AD Pemba dns due financial reasons
- anulado — Clube de Gaza 1-1 Costa do Sol (1991-10-20): referee s error; to replay
- W.O./pontos para o visitante — Clube de Gaza Ferroviário de Maputo (1991-10-27): lt
- W.O./pontos para o mandante — Costa do Sol Chingale de Tete (1991-10-27): bt

### 1992

- Ferroviário de Maputo x Maxaquene da 5ª rodada ("[inferred]" na página): a página de hoje dá 1-0, a versão de 2003 dá a vitória do Maxaquene ("lt"); entra 0-1, o placar mínimo, que faz as linhas dos dois clubes fecharem com a tabela (ver CORRIGE; pesquisa de 25/12). Divergência que fica (sem terceira fonte): faltam 2 gols contra do Conseng e sobram 2 do Desportivo de Maputo.
- Rebaixados: a versão de 2003 da página marcava o Chingale de Tete e o Conseng como "Relegated"; a de hoje tirou a marca. Sem outra fonte, ficam sem rebaixamento.
- tabela publicada x jogos — moz92:18: Desportivo de Maputo tabela [14, 7, 1, 6, 14, 6] jogos [14, 7, 1, 6, 14, 8] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — moz92:18: Conseng tabela [14, 1, 1, 12, 5, 28] jogos [14, 1, 1, 12, 5, 26] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- corrigido — Ferroviário de Maputo x Maxaquene (None): a versão de 2003 da página da RSSSF dá a vitória do Maxaquene ("Ferr. Maputo lt Maxaquene"; a de hoje, "1-0" numa rodada "[inferred]"); 0-1, o placar mínimo, faz as linhas dos dois clubes fecharem com a tabela (o placar exato não é conhecido)
- corrigido — Clube de Gaza x Desportivo de Maputo (1992-06-14): abandonado pela chuva ("abd due to rain") e repetido em 5/7 (a tabela conta 14 jogos de cada clube)
- abandonado/suspenso, sem valer — Clube de Gaza 0-1 Desportivo de Maputo (1992-06-14): 0-1; abd due to rain

### 1993

- a RSSSF só traz as tabelas da Zona Norte e da Zona Sul (a Zona Centro: "No infos") e o campeão e o vice da fase final (Costa do Sol e Ferroviário de Maputo)

### 1994

- jogos incompletos (só os resultados que a página traz)

### 1995

- jogos incompletos (só os resultados que a página traz)
- tabela moz95:251 fora da conferência: tabela da Zona Sul depois da 2ª rodada: não é a final
- W.O./pontos para o mandante — Ferroviário de Maputo Têxtil do Púnguè (s/d): bt
- W.O./pontos para o mandante — Desportivo de Maputo Têxtil do Púnguè (s/d): bt
- abandonado/suspenso, sem valer — Maxaquene Ferroviário de Maputo (1995-10-18): 1-1, abd 85' due light

### 1996

- jogos incompletos (só os resultados que a página traz)
- a fase final só tem as duas primeiras rodadas e um jogo da 5ª; o campeão (Ferroviário de Maputo) e o vice (Têxtil do Púnguè) vêm da página; das zonas, só os classificados
- tabela moz96:34 fora da conferência: tabela da fase final depois da 2ª rodada (de 5): não é a final

### 1997

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final da fase final, sem os gols; a página não traz as zonas
- W.O./pontos para o mandante — Ferroviário de Maputo Costa do Sol (s/d): bt

### 1998/99

- a fase de zonas (o "Zonal Qualification Tournament") só traz os participantes e os classificados, sem jogos

### 1999/00

- o "Qualifying Tournament" (as séries que davam 6 vagas na liga de 12) fica de fora: é a classificação para a liga; os outros 6 vieram da fase final de 1998/99
- ogol: 129 jogos casados (edição 121717 do ogol, 132 jogos)

### 2000/01

- ogol: 131 jogos casados (edição 121723 do ogol, 132 jogos)
- abandonado/suspenso, sem valer — Chingale de Tete Costa do Sol (2001-02-04): abandoned at 0-0 in 75' due to rain

### 2002

- ogol: 132 jogos casados (edição 121724 do ogol, 132 jogos)
- decidido fora de campo — Ferroviário de Maputo Maxaquene (2002-05-19): awarded 2-0; originally 0-2 but Maxquene fielded ineligible player
- decidido fora de campo — FC Lichinga Maxaquene (2002-06-02): awarded 0-2; originally 0-0
- decidido fora de campo — Maxaquene Migração da Namaacha (2002-06-08): awarded 2-0; Migração dns due to a players' strike

### 2003

- ogol: 131 jogos casados (edição 121729 do ogol, 132 jogos)
- decidido fora de campo — Ferroviário de Nampula Maxaquene (2003-11-30): awarded 0-3, originally 0-0; Nampula fielded suspended player Daniel Manjate

### 2004

- A lista da Wikipédia pt dá o Ferroviário de Maputo campeão (vice: Desportivo de Maputo); a RSSSF e a Wikipédia en dão o Ferroviário de Nampula: fica a RSSSF. A Wikipédia pt erra: o ogol (os 132 jogos) também dá o Ferroviário de Nampula em 1º (44 pontos), o Desportivo de Maputo em 2º (42) e o Ferroviário de Maputo em 3º (35), e o Ferroviário de Nampula jogou a Liga dos Campeões da CAF de 2005 como campeão (pesquisa de 25/12). É o único título do Ferroviário de Nampula (não o primeiro de um clube de fora de Maputo: o Textáfrica, de Chimoio, ganhou em 1976 e o Têxtil do Púnguè, da Beira, em 1981).
- ogol: 132 jogos casados (edição 121732 do ogol, 132 jogos)
- campeão diferente na Wikipédia: Ferroviário de Maputo (RSSSF: Ferroviário de Nampula)

### 2005

- ogol: 132 jogos casados (edição 121733 do ogol, 132 jogos)

### 2006

- o play-off de acesso (o Estrela Vermelha de Maputo, 11º, e os vices das zonas da 2ª divisão: Atlético Muçulmano, Textáfrica e Desportivo de Nacala) fica de fora; o Estrela Vermelha ganhou e ficou na 1ª divisão
- ogol: 132 jogos casados (edição 28354 do ogol, 132 jogos)
- data diferente no ogol — Académica de Maputo x Ferroviário de Maputo: RSSSF 2006-07-22, ogol 2006-07-12; fica a da RSSSF
- data diferente no ogol — Estrela Vermelha de Maputo x Benfica de Quelimane: RSSSF 2006-07-22, ogol 2006-07-12; fica a da RSSSF
- data diferente no ogol — Sporting de Nampula x Maxaquene: RSSSF 2006-07-23, ogol 2006-07-13; fica a da RSSSF
- data diferente no ogol — Ferroviário da Beira x Desportivo de Maputo: RSSSF 2006-07-23, ogol 2006-07-13; fica a da RSSSF
- data diferente no ogol — Costa do Sol x Têxtil do Púnguè: RSSSF 2006-07-23, ogol 2006-07-13; fica a da RSSSF
- data diferente no ogol — Chingale de Tete x Ferroviário de Nampula: RSSSF 2006-07-23, ogol 2006-07-13; fica a da RSSSF
- placar diferente no ogol — Benfica de Quelimane x Ferroviário de Nampula (2006-09-24): RSSSF 3-1, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Ferroviário da Beira x Sporting de Nampula (2006-10-15): RSSSF 2-1, ogol 0-1; fica o da RSSSF

### 2007

- ogol: 182 jogos casados (edição 28353 do ogol, 182 jogos)
- não jogado — Chingale de Tete Maxaquene (2007-04-03): Maxaquene dns
- não jogado — Chingale de Tete Maxaquene (2007-04-04): Chingale dns
- decidido fora de campo — Maxaquene Benfica de Quelimane (2007-06-30): awarded 0-3, originally 1-1; Maxaquene fielded ineligible player
- decidido fora de campo — Têxtil do Púnguè Maxaquene (2007-10-06): awarded 0-3, originally 0-0; Têxtil fielded ineligible player

### 2008

- ogol: 181 jogos casados (edição 5990 do ogol, 182 jogos)
- data diferente no ogol — Costa do Sol x Maxaquene: RSSSF 2008-04-01, ogol 2008-03-23; fica a da RSSSF
- data diferente no ogol — Ferroviário de Maputo x Ferroviário da Beira: RSSSF 2008-06-04, ogol 2008-06-08; fica a da RSSSF
- data diferente no ogol — Benfica de Macúti x Desportivo de Maputo: RSSSF 2008-06-25, ogol 2008-06-29; fica a da RSSSF

### 2009

- Artilheiro: Jerry Sitoe (Ferroviário de Maputo), 16 gols, pela lista de artilheiros da RSSSF (moztops.html) e pela Wikipédia en (a página da temporada da RSSSF não dá artilheiro).
- ogol: 182 jogos casados (edição 5976 do ogol, 182 jogos)
- data diferente no ogol — Chingale de Tete x Ferroviário de Maputo: RSSSF 2009-06-24, ogol 2009-06-28; fica a da RSSSF
- placar diferente no ogol — Ferroviário de Nacala x UD Songo (2009-11-08): RSSSF 1-0, ogol 2-1; fica o da RSSSF
- decidido fora de campo — Costa do Sol Matchedje de Maputo (2009-07-11): awarded 0-3; originally 0-0, Costa do Sol used ineligible player

### 2010

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 4 jogos (os dois turnos do Ferroviário de Pemba com o Ferroviário da Beira e com o Desportivo de Maputo); fica o mando da RSSSF.
- Artilheiro fora do pacote: a lista da RSSSF (moztops.html) e a Wikipédia en dão Jerry Sitoe (Ferroviário de Maputo) com 16 gols, os mesmos números de 2009, e a pesquisa de 25/12 não achou outra fonte (confiança baixa).
- ogol: 178 jogos casados (edição 15124 do ogol, 182 jogos)
- placar diferente no ogol — Desportivo de Maputo x Sporting da Beira (2010-05-26): RSSSF 2-1, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Ferroviário de Pemba x UD Songo (2010-06-20): RSSSF 1-2, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Atlético Muçulmano da Matola x Ferroviário de Pemba (2010-06-27): RSSSF 0-1, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Vilankulo FC x Ferroviário de Maputo (2010-07-17): RSSSF 1-2, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Sporting da Beira x Desportivo de Maputo (2010-10-03): RSSSF 0-0, ogol 1-0; fica o da RSSSF

### 2011

- ogol: 182 jogos casados (edição 21053 do ogol, 182 jogos)
- placar diferente no ogol — Costa do Sol x Desportivo de Maputo (2011-04-02): RSSSF 2-1, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Incomáti de Xinavane x Sporting da Beira (2011-05-22): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Atlético Muçulmano da Matola x Sporting da Beira (2011-07-17): RSSSF 3-0, ogol 2-0; fica o da RSSSF
- decidido fora de campo — UD Songo Ferroviário da Beira (2011-04-17): awarded 3-0; Ferr. Beira dns
- abandonado/suspenso, sem valer — Ferroviário da Beira Incomáti de Xinavane (2011-07-17): abd at 0-0 in half time due croud violence; to play 2nd half
- decidido fora de campo — Liga Desportiva de Maputo Incomáti de Xinavane (2011-08-07): awarded 0-3; originnally 2-0; Liga Muçulmana fielded inilegible player

### 2012

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 14 jogos (os dois turnos de seis confrontos do Ferroviário de Pemba e de Liga Desportiva x Incomáti); fica o mando da RSSSF.
- ogol: 168 jogos casados (edição 42207 do ogol, 182 jogos)
- placar diferente no ogol — Ferroviário de Pemba x Liga Desportiva de Maputo (2012-08-12): RSSSF 0-3, ogol 3-0; fica o da RSSSF
- decidido fora de campo — Vilankulo FC Desportivo de Maputo (2012-08-12): awarded 3-0; abd at 0-0 in 88'; Desp. Maputo players do not leave the penalty point

### 2013

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Liga Desportiva de Maputo x Matchedje de Maputo, nos dois turnos); fica o mando da RSSSF.
- Artilheiro: Sonito (Liga Desportiva de Maputo, "ex Liga Muçulmana" na lista), 18 gols, pela lista de artilheiros da RSSSF (moztops.html) e pelo Jornal Domingo ("revalidou o título de melhor marcador do Moçambola, desta vez abanando as redes adversárias por 18 vezes em 25 encontros", "o dianteiro da Liga Muçulmana"; jornaldomingo.co.mz, "Treinadores escolheram Rúben como melhor de 2013").
- ogol: 180 jogos casados (edição 57403 do ogol, 182 jogos)
- corrigido — Desportivo de Nacala x Ferroviário de Maputo (2013-04-21): a nota diz "to be annulled and replayed", mas o jogo valeu: a tabela conta o 1-0 nas linhas dos dois clubes, e o ogol tem o mesmo 1-0
- decidido fora de campo — Costa do Sol Vilankulo FC (2013-04-20): awarded 3-0; Vilankulo FC dns
- decidido fora de campo — Liga Desportiva de Maputo Maxaquene (2013-06-30): awarded 0-3; originally 3-1, Liga fielded ineligible player
- abandonado/suspenso, sem valer — Vilankulo FC Estrela Vermelha da Beira (2013-04-27): abandoned at 0-0 in 25' when Estrela Vermelha coach attacked the referee

### 2014

- ogol: 176 jogos casados (edição 68886 do ogol, 182 jogos)
- data diferente no ogol — UD Songo x Maxaquene: RSSSF 2014-05-25, ogol 2014-06-04; fica a da RSSSF
- data diferente no ogol — Têxtil do Púnguè x Desportivo de Nacala: RSSSF 2014-05-25, ogol 2014-06-04; fica a da RSSSF
- data diferente no ogol — Ferroviário de Quelimane x Têxtil do Púnguè: RSSSF 2014-06-01, ogol 2014-06-11; fica a da RSSSF
- data diferente no ogol — Ferroviário de Maputo x UD Songo: RSSSF 2014-06-01, ogol 2014-06-11; fica a da RSSSF
- placar diferente no ogol — Ferroviário de Maputo x Clube de Chibuto (2014-09-21): RSSSF 3-0, ogol 3-1; fica o da RSSSF
- placar diferente no ogol — Costa do Sol x Ferroviário de Maputo (2014-10-19): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Clube de Chibuto x Ferroviário de Quelimane (2014-10-26): RSSSF 1-0, ogol 0-0; fica o da RSSSF

### 2015

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Maxaquene x AD Vilankulo); fica o mando da RSSSF.
- ogol: 180 jogos casados (edição 80177 do ogol, 182 jogos)
- placar diferente no ogol — Clube de Chibuto x AD Vilankulo (2015-08-09): RSSSF 3-1, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Ferroviário da Beira x Clube de Chibuto (2015-09-30): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- decidido fora de campo — Ferroviário de Quelimane Liga Desportiva de Maputo (2015-05-10): awarded 0-5; abandoned at 0-1 in 88'

### 2016

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (UD Songo x Maxaquene, nos dois turnos); fica o mando da RSSSF.
- ogol: 230 jogos casados (edição 96207 do ogol, 240 jogos)
- placar diferente no ogol — Primeiro de Maio de Quelimane x Liga Desportiva de Maputo (2016-04-10): RSSSF 1-2, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — UD Songo x Chingale de Tete (2016-08-28): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- decidido fora de campo — Desportivo de Niassa Ferroviário de Maputo (2016-05-25): awarded 0-3; Niassa suspended for failing to pay salaries for more than two months
- decidido fora de campo — Desportivo de Niassa Ferroviário de Nampula (2016-09-25): awarded 0-3

### 2017

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Maxaquene x UP Lichinga, nos dois turnos); fica o mando da RSSSF.
- ogol: 237 jogos casados (edição 104436 do ogol, 240 jogos)
- placar diferente no ogol — Clube de Chibuto x Ferroviário da Beira (2017-04-16): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — UP Lichinga x AD Vilankulo (2017-07-30): RSSSF 0-0, ogol 1-1; fica o da RSSSF

### 2018

- ogol: 239 jogos casados (edição 122116 do ogol, 240 jogos)
- placar diferente no ogol — Clube de Chibuto x Ferroviário da Beira (2018-07-29): RSSSF 2-0, ogol 1-0; fica o da RSSSF

### 2019

- ogol: 239 jogos casados (edição 132551 do ogol, 240 jogos)
- decidido fora de campo — Desportivo de Nacala Incomáti de Xinavane (2019-06-09): awarded 3-0; Incomáti dns
- decidido fora de campo — Clube de Chibuto Ferroviário de Nacala (2019-09-29): awarded 3-0; originally 1-1, Ferroviário de Nacala fielded ineligible player

### 2021

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Liga Desportiva de Maputo x Costa do Sol); fica o mando da RSSSF.
- Artilheiro: Ejaita Ifoni (Black Bulls), 17 gols, pela RSSSF (a página da temporada, "17 Ejaita (Black Bulls)", e a lista moztops.html) e pelo artigo do jogador na Wikipédia en ("top scorer in the 2020–21 Moçambola, with seventeen goals in fourteen games"; a pesquisa de 25/12 achou o mesmo na imprensa portuguesa, invictadeazulebranco.pt); a lista de artilheiros do artigo da liga na Wikipédia en dá 15.
- o play-off do rebaixamento (o 12º, o 13º e o 14º) não foi jogado: o Textáfrica e o Desportivo de Maputo desistiram e caíram, e a federação manteve o Matchedje de Mocuba
- ogol: 181 jogos casados (edição 149866 do ogol, 182 jogos)
- decidido fora de campo — Incomáti de Xinavane AD Vilankulo (2021-09-17): awarded 3-0; originally 1-1, Vilanculo fielded ineligible player

### 2022

- Artilheiro fora do pacote: as fontes não fecham no número de gols do Isac de Carvalho (Ferroviário de Nampula): RSSSF 12, O País 11, Record 10 (a Wikipédia en: Lau King e Isac, 9; pesquisa de 25/12).
- ogol: 132 jogos casados (edição 164242 do ogol, 132 jogos)
- placar diferente no ogol — AD Vilankulo x Matchedje de Mocuba (2022-12-04): RSSSF 3-2, ogol 3-1; fica o da RSSSF
- decidido fora de campo — UD Songo Liga Desportiva de Maputo (2022-10-09): awarded 3-0, Liga dns
- decidido fora de campo — Black Bulls Ferroviário de Nampula (2022-11-20): awarded 0-3; originally 2-2, Black Bulls used too many foreign players

### 2023

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Ferroviário de Lichinga x Baía de Pemba); fica o mando da RSSSF.
- ogol: 131 jogos casados (edição 173720 do ogol, 132 jogos)
- anulado — AD Vilankulo 4-2 Ferroviário de Lichinga (2023-08-20): annulled; match was played at Alto Makhassa ground, rejected by the FMF, and without official referees

### 2024

- ninguém caiu: o Textáfrica, último, ficou na 1ª divisão com a saída do Brera Tchumene ("Textáfrica were initially relegated but later reprieved due to the withdrawal of Brera Tchumene")
- ogol: 132 jogos casados (edição 185904 do ogol, 132 jogos)

### 2025

- Temporada encerrada pela Liga Moçambicana de Futebol (LMF) depois da 24ª rodada de 26 ("Realizaram-se apenas 24 das 26 jornadas previstas"; A Bola, 19/12/2025, "Moçambola 2025 termina mais cedo devido a dificuldades financeiras"): a LMF confirmou o UD Songo campeão e a descida do Textáfrica, do Desportivo de Nacala e do Desportivo da Matola, os três "Relegated" da tabela da RSSSF. Os 24 jogos que faltam não foram jogados (o ogol: 24 jogos "ANU", e os 4 "DA" são os 4 decididos fora de campo, que a RSSSF dá como "awarded").
- temporada encerrada pela LMF em 18 de dezembro, depois da 24ª rodada de 26, por falta de dinheiro ("championship stopped on Dec 18 for financial reasons; remaining matches not played"; A Bola, 19/12/2025), com 158 dos 182 jogos; a tabela da página é a final, com o UD Songo campeão e o Textáfrica, o Desportivo de Nacala e o Desportivo da Matola rebaixados
- ogol: 158 jogos casados (edição 197853 do ogol, 182 jogos)
- decidido fora de campo — Desportivo de Nacala Chingale de Tete (2025-09-13): awarded 3-0 (on Dec 18); Chingale had no alternative equipment
- decidido fora de campo — Desportivo da Matola Ferroviário de Lichinga (2025-10-02): awarded 0-3; Matola dns
- decidido fora de campo — Black Bulls Desportivo da Matola (2025-10-05): awarded 3-0; Matola dns
- decidido fora de campo — Baía de Pemba Ferroviário de Nacala (2025-09-23): awarded 3-0; abandoned at 1-1 in injury time following penalty award to Baía de Pemba which Ferroviário Nacala prevented from being taken

### 2026

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Ferroviário de Lichinga x AD Vilankulo); fica o mando da RSSSF.
- ogol: 181 jogos casados (edição 217690 do ogol, 182 jogos)

