# Campeonato Ugandense (1ª divisão) — coleta de dados

Gerado por `python coleta/uga-1/importar.py`. Pacote em `data/coleta/uga-1/pacote/`.

**Edições:** 59, de 1968/69 a 2025/26, como as "official championships" da lista de campeões da RSSSF (`oegchamp.html`): 57 campeões, e 1972 e 1973 sem campeão. Temporadas como as páginas: ano civil de 1969 a 2006 (fora 1968/69 e 2002/03), duas metades de 2006/07 em diante; a lista usa o ano do fim nesses anos (o "1968" é a 1968/69). Pesquisa de 22/12/2026, aprovada pelo Guilherme em 22/12.

**Decisões do Guilherme (22/12, opção A nas três):** antes de 1968 (a Kampala and District Football League e os títulos não oficiais de 1966 e 1967) fica de fora; 1972 e 1973 (anulados; algumas fontes dão o Simba) entram sem campeão, com a classificação na interrupção (só o topo); 2012/13 só com a liga oficial (FUFA Super League, KCCA campeão), sem a liga dos patrocinadores (Bell Uganda Super League).

**Pela RSSSF:** 1991 (KCC) e 2019/20 (Vipers), declarados campeões com a temporada parada depois de mais de 75% dos jogos.

**Fora do pacote:** antes de 1968, a liga da Bell de 2012/13, a 2026/27 (em andamento), as copas e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, sem vice; a página "Various Data 1925-1991", com as tabelas finais e alguns jogos de 1968/69 a 1991; as páginas de temporada de 1992 em diante: até 1999 quase só as tabelas, a temporada inteira de 2000 em diante); ogol (Uganda Premier League: os jogos de 2016/17 a 2025/26, para conferir data e placar); Wikipédia em francês (o palmarès, 2ª fonte do campeão: bate nos 57 anos) e em inglês (artilheiros) e as tabelas dos artigos de temporada (3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/uga-1/clubes_uga.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1968/69 | 8 | 4 (4) | 21 | 0 | 0 / 0 | Maroons FC | jogos incompletos (só os resultados que a página traz) |
| 1969 | 11 | 3 (3) | 15 | 0 | 0 / 0 | Maroons FC | jogos incompletos (só os resultados que a página traz) |
| 1970 | 11 | 0 (0) | 0 | 0 | 0 / 0 | Coffee SC | sem jogos (só a tabela final) |
| 1971 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Simba FC | sem jogos (só a tabela final) |
| 1972 | 2 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1974 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Express FC | sem jogos (só a tabela final) |
| 1975 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Express FC | sem jogos (só a tabela final) |
| 1976 | 12 | 0 (0) | 0 | 0 | 0 / 0 | KCCA FC | sem jogos (só a tabela final) |
| 1977 | 13 | 0 (0) | 0 | 0 | 0 / 0 | KCCA FC | sem jogos (só a tabela final) |
| 1978 | 15 | 0 (0) | 0 | 0 | 0 / 0 | Simba FC | sem jogos (só a classificação incompleta) |
| 1979 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Uganda Commercial Bank | sem jogos (só a tabela final) |
| 1980 | 16 | 1 (1) | 4 | 0 | 0 / 0 | Nile Breweries | jogos incompletos (só os resultados que a página traz) |
| 1981 | 17 | 0 (0) | 0 | 0 | 0 / 0 | KCCA FC | sem jogos (só a tabela final) |
| 1982 | 10 | 0 (0) | 0 | 0 | 0 / 0 | SC Villa | sem jogos (só a tabela final) |
| 1983 | 16 | 1 (1) | 2 | 0 | 0 / 0 | KCCA FC | jogos incompletos (só os resultados que a página traz) |
| 1984 | 16 | 1 (1) | 3 | 0 | 0 / 0 | SC Villa | jogos incompletos (só os resultados que a página traz) |
| 1985 | 14 | 0 (0) | 0 | 0 | 0 / 0 | KCCA FC | sem jogos (só a tabela final) |
| 1986 | 15 | 2 (2) | 13 | 0 | 0 / 0 | SC Villa | jogos incompletos (só os resultados que a página traz) |
| 1987 | 12 | 0 (0) | 0 | 0 | 0 / 0 | SC Villa | sem jogos (só a tabela final) |
| 1988 | 2 | 0 (0) | 0 | 0 | 0 / 0 | SC Villa | sem jogos (só a classificação incompleta) |
| 1989 | 12 | 1 (1) | 3 | 0 | 0 / 0 | SC Villa | jogos incompletos (só os resultados que a página traz) |
| 1990 | 11 | 0 (0) | 0 | 0 | 0 / 0 | SC Villa | sem jogos (só a tabela final) |
| 1991 | 12 | 0 (0) | 0 | 0 | 0 / 0 | KCCA FC | sem jogos (só a tabela final) |
| 1992 | 14 | 0 (0) | 0 | 0 | 0 / 0 | SC Villa | sem jogos (só a tabela final) |
| 1993 | 15 | 2 (2) | 8 | 0 | 0 / 0 | Express FC | jogos incompletos (só os resultados que a página traz) |
| 1994 | 14 | 0 (0) | 0 | 0 | 0 / 0 | SC Villa | sem jogos (só a tabela final) |
| 1995 | 15 | 0 (0) | 0 | 0 | 0 / 0 | Express FC | sem jogos (só a tabela final) |
| 1996 | 15 | 2 (2) | 4 | 0 | 0 / 0 | Express FC | jogos incompletos (só os resultados que a página traz) |
| 1997 | 16 | 93 (93) | 206 | 0 | 0 / 0 | KCCA FC | jogos incompletos (só os resultados que a página traz) |
| 1998 | 8 | 4 (4) | 8 | 0 | 0 / 0 | SC Villa | jogos incompletos (só os resultados que a página traz) |
| 1999 | 20 | 5 (5) | 16 | 0 | 0 / 0 | SC Villa | jogos incompletos (só os resultados que a página traz) |
| 2000 | 17 | 127 (127) | 285 | 0 | 0 / 0 | SC Villa | jogos incompletos (só os resultados que a página traz) |
| 2001 | 15 | 188 (188) | 480 | 0 | 0 / 0 | SC Villa | jogos incompletos (só os resultados que a página traz) |
| 2002 | 15 | 203 (203) | 467 | 0 | 0 / 0 | SC Villa | jogos incompletos (só os resultados que a página traz) |
| 2002/03 | 15 | 196 (196) | 448 | 0 | 0 / 0 | SC Villa | jogos incompletos (só os resultados que a página traz) |
| 2004 | 16 | 235 (237) | 515 | 256 | 0 / 1 | SC Villa | pontos corridos |
| 2005 | 15 | 83 (83) | 202 | 0 | 3 / 0 | Uganda Police FC | 3 grupos + grupo do rebaixamento + mata-mata |
| 2006 | 15 | 212 (212) | 417 | 0 | 1 / 0 | URA FC | pontos corridos |
| 2006/07 | 17 | 273 (273) | 567 | 0 | 1 / 0 | URA FC | pontos corridos |
| 2007/08 | 18 | 306 (306) | 638 | 456 | 1 / 0 | KCCA FC | pontos corridos |
| 2008/09 | 18 | 308 (308) | 645 | 260 | 1 / 0 | URA FC | pontos corridos |
| 2009/10 | 18 | 306 (306) | 628 | 280 | 0 / 1 | Vipers SC | pontos corridos |
| 2010/11 | 14 | 182 (182) | 319 | 118 | 1 / 0 | URA FC | pontos corridos |
| 2011/12 | 15 | 0 (0) | 0 | 0 | 0 / 0 | Express FC | sem jogos (só a tabela final) |
| 2012/13 | 16 | 240 (240) | 469 | 0 | 1 / 0 | KCCA FC | pontos corridos |
| 2013/14 | 16 | 243 (243) | 500 | 0 | 1 / 0 | KCCA FC | pontos corridos |
| 2014/15 | 16 | 240 (240) | 493 | 0 | 0 / 1 | Vipers SC | pontos corridos |
| 2015/16 | 16 | 240 (240) | 487 | 0 | 1 / 0 | KCCA FC | pontos corridos |
| 2016/17 | 16 | 240 (240) | 515 | 0 | 1 / 0 | KCCA FC | pontos corridos |
| 2017/18 | 16 | 240 (240) | 446 | 0 | 0 / 1 | Vipers SC | pontos corridos |
| 2018/19 | 16 | 240 (240) | 525 | 0 | 1 / 0 | KCCA FC | pontos corridos |
| 2019/20 | 16 | 200 (200) | 465 | 0 | 0 / 1 | Vipers SC | pontos corridos |
| 2020/21 | 16 | 215 (215) | 602 | 0 | 1 / 0 | Express FC | pontos corridos |
| 2021/22 | 16 | 241 (241) | 587 | 9 | 0 / 1 | Vipers SC | pontos corridos |
| 2022/23 | 15 | 210 (210) | 439 | 51 | 0 / 1 | Vipers SC | pontos corridos |
| 2023/24 | 16 | 226 (226) | 523 | 24 | 1 / 0 | SC Villa | pontos corridos |
| 2024/25 | 16 | 240 (240) | 518 | 0 | 1 / 0 | Vipers SC | pontos corridos |
| 2025/26 | 16 | 240 (240) | 505 | 0 | 0 / 1 | Vipers SC | pontos corridos |

## Conferência e correções, edição a edição

### 1968/69

- jogos incompletos (só os resultados que a página traz)
- a 1ª liga nacional, de novembro de 1968 a 1969 (a lista da RSSSF a dá como "1968"; a 1969 é outra edição)
- decidido fora de campo — Express FC Mbale FC (1968-11-26): Mbale dns; awarded 2-0; first ever awarded league match

### 1969

- jogos incompletos (só os resultados que a página traz)
- anulado — Maroons FC 16-0 Masindi (1969) (1969-07-12): later annulled after Masindi withdrew

### 1970

- a RSSSF só traz a tabela final

### 1971

- a RSSSF só traz a tabela final

### 1972

- A página só traz o topo da classificação na interrupção ("Standings at abandonment": 1. Army, 2. Lint Marketing Board); o Army é o Simba FC ("Army renamed Simba FC", 1975). Sem campeão (decisão do Guilherme, 22/12/2026).
- campeonato anulado ("both the 1972 and 1973 league championships were annulled"; algumas fontes dão o Simba como campeão, talvez por ter jogado a Copa dos Campeões da África com o título de 1971), sem campeão; a classificação é a da interrupção ("Standings at abandonment", só o topo; decisão do Guilherme, 22/12/2026)

### 1973

- A página só traz o líder na interrupção (Army, o Simba FC). O artilheiro da Wikipédia (Joy Ssebuliba, Lint, 17) não entra: a temporada não terminou. Sem campeão (decisão do Guilherme, 22/12/2026).
- campeonato anulado ("both the 1972 and 1973 league championships were annulled"; algumas fontes dão o Simba como campeão, talvez por ter jogado a Copa dos Campeões da África com o título de 1971), sem campeão; a classificação é a da interrupção ("Standings at abandonment", só o topo; decisão do Guilherme, 22/12/2026)

### 1974

- a RSSSF só traz a tabela final

### 1975

- a RSSSF só traz a tabela final

### 1976

- a RSSSF só traz a tabela final

### 1977

- a RSSSF só traz a tabela final; o Express Red Eagles foi excluído ("banned for allegedly being involving in anti-government activities", só voltou em 1979), sem a campanha na tabela

### 1978

- a RSSSF só traz a tabela final; nas linhas do Nytil FC e do Black Rhino as vitórias, empates e derrotas não somam os 28 jogos (ficam só os jogos e os pontos)

### 1979

- a RSSSF só traz a tabela final

### 1980

- jogos incompletos (só os resultados que a página traz)

### 1981

- a RSSSF só traz a tabela final

### 1982

- a RSSSF só traz a tabela final ("Super Ten"; falta um jogo, aparentemente não jogado)

### 1983

- jogos incompletos (só os resultados que a página traz)

### 1984

- jogos incompletos (só os resultados que a página traz)

### 1985

- a RSSSF só traz a tabela final

### 1986

- A linha do Buikwe foi consertada (15 empates para 5; ver CONSERTA_TEXTO): sem isso ela não era lida.
- jogos incompletos (só os resultados que a página traz)

### 1987

- a RSSSF só traz a tabela final

### 1988

- O site da FUFA dá a mesma tabela para 1988 e 1989 (a RSSSF a põe em 1989); para 1988 só o campeão (SC Villa) e o 2º (Express).
- a RSSSF só traz os dois primeiros (SC Villa e Express) e alguns dos outros participantes (Kampala City Council, Nsambya Old Timers, Coffee SC, Airlines, Nile Breweries, Tobacco, State House, UCI), sem ordem; o site da FUFA dá a mesma tabela em 1988 e 1989

### 1989

- jogos incompletos (só os resultados que a página traz)

### 1990

- a RSSSF só traz a tabela final, sem a linha de um clube (o 8º, segundo a página)

### 1991

- temporada não terminada: com mais de 75% dos jogos, a classificação na interrupção valeu como final e o líder, o KCC, foi declarado campeão

### 1992

- a RSSSF só traz a tabela final

### 1993

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final "as reported by FUFA"; a página traz uma tabela de agosto

### 1994

- a RSSSF só traz a tabela final "as reported by FUFA" (sem a linha de um clube)

### 1995

- a RSSSF só traz a tabela final

### 1996

- jogos incompletos (só os resultados que a página traz)

### 1997

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final (da revista African Soccer: "3 more wins than losses"); a página traz as rodadas até abril e a tabela depois de 12 rodadas
- abandonado/suspenso, sem valer — Express FC SC Villa (1997-04-27): abandoned at 1-1

### 1998

- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o mandante — SC Villa Express FC (s/d): abandoned at 1-1 in 85' and awarded to Villa

### 1999

- jogos incompletos (só os resultados que a página traz)
- o Umeme e o Idudi FC foram desclassificados durante a temporada, com os resultados anulados (não estão na tabela)

### 2000

- As marcas de data sem dia na linha de baixo do jogo ("Feb/Mar", "Mar", "Apr") saem da coluna dos autores (não são autores). Os jogos que faltam na página não têm outra fonte (pesquisa de 25/12/2026).
- jogos incompletos (só os resultados que a página traz)
- jogos do State House anulados: desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — Iganga Town Council 1-1 State House (2000-02-26): data entre 26/02/2000 e 27/02/2000 (a página dá só o intervalo); desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — Mbarara United 2-0 State House (s/d): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — SCOUL 2-0 State House (2000-03-30): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — KCCA FC 3-0 State House (2000-04-12): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — State House 5-2 UPDF Bombo (2000-04-14): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — State House 1-0 UTODA (2000-05-03): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- decidido fora de campo — Express FC SC Villa (2000-05-14): Express arrived late in Arua (where they played due to fan trouble vs Kakira); Villa were in time and awarded the match 0-2
- anulado — SC Villa 2-1 State House (2000-05-16): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — State House 2-1 Express FC (2000-06-10): 1-1?; desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — SC Villa 3-0 State House (2000-06-17): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — State House 1-5 KCCA FC (2000-08-03): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — Simba FC 2-0 State House (2000-08-09): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — Military Police 1-1 State House (2000-09-05): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — Express FC 1-1 State House (2000-09-20): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — Nile Breweries 4-1 State House (2000-09-24): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — Mbarara United 2-1 State House (2000-10-09): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)
- anulado — State House 1-2 Iganga Town Council (2000-10-12): desistiu com todos os resultados cancelados ("State House FC (Kampala) withdrew and all their results were cancelled"; a campanha até ali: 25 jogos, 19 pontos)

### 2001

- Duas linhas de data sem dia na linha de baixo do jogo ("[Mar/Apr ?]", depois de Iganga x Police, e "[tba]", depois de Military Police x SC Villa) eram lidas como autores de gol e saíram (e o "Apr" de SCOUL x Mbale Heroes, da coluna dos autores).
- O artilheiro (Hassan Mubiru, Express, 27) tem a 2ª fonte no Kawowo ("The legends: Uganda Super League top scorers since league inception", 16/04/2012, cópia do Internet Archive); a Wikipédia dá 24.
- Os jogos que faltam na página não têm outra fonte (pesquisa de 25/12/2026).
- jogos incompletos (só os resultados que a página traz)
- linha lida como jogo e descartada (clube não reconhecido): oeg01:70 «[reported as x but KCC won or not played]»
- linha lida como jogo e descartada (clube não reconhecido): oeg01:72 «[reported as x but KCC won or not played]»
- W.O./pontos para o visitante — Uganda Police FC Express FC (2001-04-08): lt
- abandonado/suspenso, sem valer — Horizon FC KCCA FC (2001-05-06): abd at 1-0 in 40' due to attacks against; data incerta
- W.O./pontos para o visitante — Uganda Police FC KCCA FC (2001-05-23): lt
- decidido fora de campo — Chicago FC Horizon FC (2001-08-17): awarded 2-0 to Chicago as Horizon appeared without uniforms
- decidido fora de campo — Iganga Town Council Rock Stars (2001-09-22): abandoned at 2-0 in 65' after Rock Star left the pitch, awarded 2-0
- decidido fora de campo — SC Villa KCCA FC (2001-10-06): abandoned at 1-0 in 70' after KCC refused to continue following fan trouble, awarded 2-0
- W.O./pontos para o visitante — Horizon FC Mbale Heroes (2001-10-13): lt
- W.O./pontos para o visitante — Masaka Local Council Iganga Town Council (2001-10-20): lt
- W.O./pontos para o mandante — Uganda Police FC Horizon FC (2001-10-24): bt

### 2002

- A pesquisa de 25/12/2026 não achou fonte segura para os jogos que faltam na página (entre eles 7 jogos sem placar conhecido): nada entra.
- jogos incompletos (só os resultados que a página traz)
- decidido fora de campo — Mbale Heroes KCCA FC (2002-03-17): awarded 0-2; abandoned at 1-2 in 70'
- decidido fora de campo — Kasese Town Council Mbarara United (2002-04-01): awarded 0-2, originally 1-1, ineligible player Kasese
- decidido fora de campo — Express FC Arua Garage (2002-04-23): awarded 2-0, originally 1-1
- decidido fora de campo — Kasese Town Council Nile FC/Military Police (2002-04-28): Nile/Mil.P. dns; awarded 2-0
- decidido fora de campo — SCOUL Express FC (2002-05-09): abandoned at 1-1, awarded 0-2
- decidido fora de campo — Mbale Heroes Express FC (2002-05-15): abandoned at 0-2 in 44', awarded 0-2
- decidido fora de campo — Mbarara United Kasese Town Council (2002-06-29): awarded 2-0, Kasese dns
- decidido fora de campo — Nile FC/Military Police Kasese Town Council (2002-07-03): awarded 2-0, Kasese dns
- decidido fora de campo — Arua Garage Maji FC (2002-07-10): abd at 0-1 in 21', awarded 0-2
- decidido fora de campo — Kasese Town Council Iganga Town Council (2002-07-21): awarded 0-2 to Iganga, originally 1-1, ineligible player
- decidido fora de campo — Nile FC/Military Police KCCA FC (2002-07-24): awarded 0-2, originally 2-0, ineligible player
- decidido fora de campo — Simba FC Kasese Town Council (s/d): inferred; apparently awarded a 0-2 loss against both
- decidido fora de campo — SC Villa Arua Garage (2002-09-27): awarded 2-0, Arua Garage dns
- decidido fora de campo — Uganda Police FC Arua Garage (2002-10-03): awarded 2-0, Arua Garage dns

### 2002/03

- Os jogos do Akol FC no returno foram anulados ("all matches Akol in 2nd half of season annulled"): ficam no pacote como anulados, com o placar original na observação; a tabela não os conta.
- Os jogos que faltam na página não têm outra fonte (pesquisa de 25/12/2026).
- jogos incompletos (só os resultados que a página traz)
- linha lida como jogo e descartada (clube não reconhecido): oeg03:427 «Villa to a x win) induced the bus driver and some players not»
- decidido fora de campo — Express FC Mbale Heroes (2002-12-28): awarded 2-0; Heroes dns
- anulado — Mbarara United 2-1 TOP TV (2003-01-05): also reported 2-0; to be annulled?
- decidido fora de campo — Mbarara United Akol FC (2003-03-23): awarded 2-0; Akol dns
- decidido fora de campo — Express FC Game Boys (2003-04-30): awarded 2-0; originally 1-1
- anulado — Mbale Heroes 3-0 Akol FC (2003-05-31): annulled; originally 3-0
- anulado — Akol FC 4-4 TOP TV (2003-06-04): annulled; originally 4-4
- anulado — Kinyara Sugar Works 2-0 Akol FC (2003-06-12): annulled; originally 2-0
- anulado — Akol FC 1-1 Game Boys (2003-06-15): annulled; originally 1-1
- anulado — Masaka Local Council 1-0 Akol FC (2003-06-19): annulled; originally 1-0
- W.O./pontos para o visitante — Game Boys TOP TV (2003-06-21): lt
- anulado — Uganda Police FC 7-0 Akol FC (2003-07-17): annulled; originally 7-0
- anulado — KCCA FC 5-0 Akol FC (2003-07-18): annulled; originally 5-0
- anulado — Akol FC 1-2 Simba FC (2003-07-27): annulled; originally 1-2
- anulado — Akol FC 1-0 Mbarara United (2003-07-30): annulled; originally 1-0
- decidido fora de campo — TOP TV Mbarara United (2003-08-05): awarded 2-0; Mbarara dns
- anulado — Akol FC 1-2 URA FC (2003-08-05): annulled, originally 1-2
- decidido fora de campo — Mbale Heroes Express FC (2003-08-16): awarded 0-2; abandoned at 0-0 in 85'
- anulado — Akol FC 0-2 Iganga Town Council (2003-08-17): annulled, originally 0-2
- decidido fora de campo — Masaka Local Council Game Boys (2003-08-20): awarded 2-0, Game Boys dns
- anulado — Akol FC 1-2 Express FC (2003-08-23): annulled, originally 1-2 FUFA president Obua, present at the game, had to draw his gun at one stage in order to have the match continued
- decidido fora de campo — URA FC Buikwe Red Stars (2003-08-25): awarded 2-0, Buikwe dns
- anulado — SC Villa 22-1 Akol FC (2003-08-27): annulled; originally 22-1;
- decidido fora de campo — Simba FC Mbarara United (2003-08-28): awarded 2-0; Mbarara dns
- não jogado — Buikwe Red Stars Akol FC (2003-08-28)
- decidido fora de campo — TOP TV Express FC (2003-09-04): awarded 0-2; abandoned at 0-2 in 1st half; TOP TV relegated

### 2004

- Moyo Town Council x Mityana UTODA (11/08) foi anulado ("annulled; was awarded 2-0 as Mityana dns"; ver CORRIGE): com isso a linha do Moyo fecha com a tabela (15 jogos, 0-0-15, 9-41).
- As linhas do Mityana UTODA, Mbale Heroes, Ruhinda FC e Old Timers FC ainda não fecham com a tabela (faltam 2 jogos na página e algum placar difere); a pesquisa de 25/12/2026 não achou fonte que feche: fica a tabela.
- Os artilheiros (David Kiwanuka, URA, e Robert Ssentongo, Simba, 10; a lista da RSSSF é de 11 de outubro) têm a 2ª fonte no Kawowo (16/04/2012, cópia do Internet Archive); a Wikipédia dá Osborn Mundia (Kinyara), 13.
- tabela publicada x jogos — oeg04:16: Mityana UTODA tabela [29, 10, 8, 11, 40, 39] jogos [28, 10, 8, 10, 39, 35] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — oeg04:16: Mbale Heroes tabela [29, 6, 11, 12, 20, 34] jogos [28, 5, 11, 12, 18, 34] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — oeg04:16: Ruhinda FC tabela [29, 7, 6, 16, 23, 54] jogos [29, 6, 6, 17, 21, 57] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — oeg04:16: Old Timers FC tabela [29, 3, 9, 17, 24, 53] jogos [27, 3, 9, 15, 24, 49] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- corrigido — Moyo Town Council x Mityana UTODA (2004-08-11): a vitória dada ao Moyo (2-0, "Mityana dns") foi anulada ("annulled; was awarded 2-0"); a tabela não conta o jogo (Moyo: 15 jogos, 0-0-15, 9-41)
- linha lida como jogo e descartada (clube não reconhecido): oeg04:561 «[lost 2 goals from x vs Moyo]»
- decidido fora de campo — Kinyara Sugar Works Mbale Heroes (2004-04-03): awarded 2-0, Heroes dns
- decidido fora de campo — Moyo Town Council Ggaba United (2004-04-11): awarded 0-2; originally 1-1; Moyo fielded
- decidido fora de campo — Moyo Town Council Kinyara Sugar Works (2004-05-16): in Masindi; Moyo dns; awarded 0-2
- decidido fora de campo — Moyo Town Council TOP TV (2004-05-23): originally 1-1 but apparently awarded 0-2
- anulado — Moyo Town Council 1-1 Express FC (2004-07-17): annulled
- anulado — Moyo Town Council 2-3 KCCA FC (2004-07-28): annulled
- anulado — SC Villa 7-0 Moyo Town Council (2004-08-04): annulled
- anulado — Kinyara Sugar Works 3-0 Moyo Town Council (2004-08-06): annulled
- anulado — Moyo Town Council Mityana UTODA (2004-08-11): annulled; was awarded 2-0 as Mityana dns
- anulado — Moyo Town Council 2-2 Masaka Local Council (2004-08-15): annulled
- anulado — TOP TV 3-0 Moyo Town Council (2004-08-20): annulled
- anulado — Ggaba United 5-1 Moyo Town Council (2004-08-22): annulled
- anulado — URA FC 5-1 Moyo Town Council (2004-08-24): annulled
- não jogado — Simba FC Moyo Town Council (2004-08-26): Moyo dns
- não jogado — Iganga Town Council Moyo Town Council (2004-09-02): Moyo dns
- abandonado/suspenso, sem valer — Ruhinda FC Old Timers FC (2004-09-19)
- decidido fora de campo — Masaka Local Council Iganga Town Council (2004-09-24): awarded 2-0, Iganga dns
- decidido fora de campo — Ruhinda FC Express FC (2004-10-13): awarded 0-2, Ruhinda dns
- decidido fora de campo — KCCA FC SC Villa (2004-10-16): awarded 2-0
- decidido fora de campo — Express FC Mityana UTODA (2004-10-17): awarded 0-2; Express dns, apparently in order to get TOP TV relegated by default
- decidido fora de campo — Express FC Mbale Heroes (2004-10-20): awarded 2-0, Heroes dns
- decidido fora de campo — Ruhinda FC Ggaba United (s/d): awarded 0-2, Ruhinda dns

### 2005

- decidido fora de campo — Victors FC Gulu United (2005-06-28): awarded 2-0; abandoned at 1-1 in 86' when Gulu walked off
- W.O./pontos para o mandante — Kampala United Kakira Sugar Works (2005-09-09): bt; inferred

### 2006

- Os 3 últimos jogos da página (Express 0-1 URA, 12/08; Victors 2-0 KB Lions, dado, 13/08; KB Lions 0-2 Kinyara, dado, sem data) ficavam de fora: a linha do Express x URA traz na coluna da direita o fim da nota do jogo de cima ("Tusker Cup]") e o leitor tomava o "Cup" pelo título da copa. O leitor foi consertado (ler_rsssf.fim_padrao) e a soma dos jogos fecha com a tabela.
- abandonado/suspenso, sem valer — KCCA FC SC Villa (2006-04-07): abandoned at 2-2 in 85'
- decidido fora de campo — Super Cubs Masaka Local Council (2006-05-02): awarded 0-2, Super Cubs had no boots
- abandonado/suspenso, sem valer — Victors FC Express FC (2006-07-07): abandoned at 1-1 just before half-time, referee attacked by spectator
- decidido fora de campo — Uganda Police FC Simba FC (2006-08-07): awarded 0-2, Police forfeit due to Tusker Cup
- decidido fora de campo — Uganda Police FC KCCA FC (2006-08-12): awarded 0-2, Police forfeit due to Tusker Cup
- decidido fora de campo — Victors FC KB Lions (2006-08-13): awarded 2-0, KB Lions dns
- decidido fora de campo — KB Lions Kinyara Sugar Works (s/d): awarded 0-2

### 2006/07

- Mbale Heroes x Kanoni Mukono United (12/07) não foi disputado (o Heroes conseguiu na justiça o bloqueio do estádio) e foi dado ao Kanoni Mukono United por 0-2 (ver CORRIGE): a soma dos jogos fecha com a tabela.
- corrigido — Mbale Heroes x Kanoni Mukono United (2007-07-12): jogo não disputado (o Mbale Heroes conseguiu na justiça o bloqueio do estádio) e dado ao Kanoni Mukono United por 0-2 ("awarded 0-2, Heroes obtained a court order"); a tabela conta o 0-2 nas linhas dos dois
- decidido fora de campo — URA FC Simba FC (2006-12-26): awarded 0-2; originally 2-0
- decidido fora de campo — SC Villa Masaka Local Council (2007-02-28): awarded 2-0, Masaka dns
- decidido fora de campo — Boroboro Tigers Masaka Local Council (2007-04-21): awarded 2-0, Masaka dns
- abandonado/suspenso, sem valer — Maji FC Masindi Town Council (2007-04-26): abandoned at 0-0 in 20'; due to rain, replay Jun 15
- decidido fora de campo — Boroboro Tigers Simba FC (2007-06-04): awarded 2-0; abandoned at 1-1 in 71', Simba walked off
- decidido fora de campo — URA FC Mbale Heroes (2007-06-26): awarded 2-0, Heroes dns
- decidido fora de campo — URA FC KCCA FC (2007-06-29): awarded 2-0, KCC dns
- decidido fora de campo — Mbale Heroes Kanoni Mukono United (2007-07-12): awarded 0-2, Heroes obtained a court order blocking the stadium

### 2007/08

- Os artilheiros (Bruno Olobo, Simba, e Brian Omwony, KCC, 15) têm a 2ª fonte no Kawowo (16/04/2012, cópia do Internet Archive); a Wikipédia dá os mesmos 15 gols, mas o Olobo no Police.
- decidido fora de campo — Victors FC SC Villa (2007-12-05): awarded 2-0; abandoned at 2-1 in injury time due to crowd trouble after a goal by Villa was disallowed
- decidido fora de campo — Iganga Town Council Ediofe Hills (2008-02-07): awarded 2-0; abandoned at 0-0 in 80'; Ediofe walked off after Iganga were awarded a penalty
- decidido fora de campo — Ediofe Hills Maroons FC (2008-04-09): awarded 0-2; originally 1-1

### 2008/09

- decidido fora de campo — Proline FC Vipers SC (2008-08-03): awarded 2-0; originally 0-1; Bunamwaya player Hakim Ssenkumba was suspended
- decidido fora de campo — Kinyara Sugar Works Vipers SC (2008-08-08): awarded 2-0; originally 1-2; Bunamwaya player Hakim Ssenkumba was suspended
- decidido fora de campo — Vipers SC Express FC (2008-08-29): awarded 2-0; abandoned at 0-0 in 36' due to crowd trouble
- abandonado/suspenso, sem valer — Iganga Town Council Proline FC (2008-08-29): abandoned at 0-1 due to rain
- abandonado/suspenso, sem valer — Maji FC Vipers SC (2009-02-04): abandoned at 1-0 in 24' due to rain
- decidido fora de campo — Proline FC Youfra FC (2009-02-08): awarded 2-0, Youfra dns
- decidido fora de campo — Maji FC Victors FC (2009-04-10): awarded 2-0
- decidido fora de campo — Iganga Town Council Youfra FC (2009-04-19): awarded 2-0, Youfra showed two hours late
- decidido fora de campo — Mbarara United Youfra FC (2009-05-31): awarded 2-0; abandoned at 1-0, Youfra walked off
- decidido fora de campo — Mbarara United Bugerere FC (2009-05-27): awarded 2-0, Bugerere dns

### 2009/10

- A tabela tira 3 gols por jogo em que o clube não foi ("3 points and 3 goals deducted for no show"): o SC Villa (6), o Arua Central (6) e o Boroboro Tigers (3); por isso os gols pró da tabela são menores que os dos jogos.
- Iganga Town Council x Victors (26/02) foi abandonado no 1-0 (o Victors saiu de campo) e dado ao Iganga por 3-0 (ver CORRIGE): as linhas dos dois fecham com a tabela.
- tabela publicada x jogos — oeg2010:26: SC Villa tabela [34, 12, 15, 7, 32, 27] jogos [34, 12, 15, 7, 38, 27] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — oeg2010:26: Boroboro Tigers tabela [34, 9, 13, 12, 29, 40] jogos [34, 9, 13, 12, 32, 40] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — oeg2010:26: Arua Municipal Council tabela [34, 5, 6, 23, 20, 72] jogos [34, 5, 6, 23, 26, 72] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- corrigido — Iganga Town Council x Victors FC (2010-02-26): jogo abandonado no 1-0 (o Victors saiu de campo) e dado ao Iganga Town Council por 3-0 ("awarded 3-0; abandoned at 1-0, Victors walked off"); a tabela conta o 3-0 nas linhas dos dois
- decidido fora de campo — URA FC Arua Municipal Council (2009-12-29): awarded 3-0, Arua dns
- decidido fora de campo — Iganga Town Council Victors FC (2010-02-26): awarded 3-0; abandoned at 1-0, Victors walked off
- decidido fora de campo — Masaka Local Council Arua Municipal Council (2010-04-10): awarded 3-0, Arua dns
- decidido fora de campo — URA FC Boroboro Tigers (2010-05-10): awarded 3-0, Boroboro dns
- decidido fora de campo — SC Villa CRO FC (2010-06-12): awarded 0-3, Villa dns

### 2010/11

- decidido fora de campo — Vipers SC Fire Masters (2010-12-17): awarded 0-3; originally 3-1 (1-0?), Bunamwaya used ineligible player
- decidido fora de campo — Uganda Police FC Gulu United (2011-03-01): awarded 2-0, Gulu dns

### 2011/12

- a RSSSF só traz a tabela final; o Fire Masters foi expulso por não ir a três jogos, com os resultados anulados (não está na tabela)

### 2012/13

- duas ligas em paralelo: a oficial (FUFA Super League, da federação e da FIFA, ganha pelo KCCA) e a dos patrocinadores (Bell Uganda Super League, ganha pelo Maroons, fora do pacote; decisão do Guilherme, 22/12/2026)
- decidido fora de campo — Simba FC URA FC (2013-02-01): awarded 0-3, Simba dns

### 2013/14

- abandonado/suspenso, sem valer — Vipers SC SC Villa (2013-11-05)
- abandonado/suspenso, sem valer — Masaka Local Council Uganda Police FC (2014-02-25): abandoned at 1-0 in 64', Masaka walked off
- não jogado — Masaka Local Council Uganda Police FC (2014-04-13): remaining 26'; jogo repetido (o primeiro foi suspenso)
- decidido fora de campo — Express FC Simba FC (2014-03-21): awarded 3-0; abandoned at 1-0 in 85', Simba walked off

### 2014/15

- A tabela soma 3 gols contra ao URA FC e ao Kiira Young pelo jogo da rodada 18 a que não foram ("3 points deducted and 3 goals against added for failure to honour fixtures in round 18"): por isso os gols contra da tabela são maiores que os dos jogos.
- tabela publicada x jogos — oeg2015:26: URA FC tabela [30, 15, 11, 4, 48, 30] jogos [30, 15, 11, 4, 48, 27] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — oeg2015:26: Kiira Young tabela [30, 9, 7, 14, 33, 39] jogos [30, 9, 7, 14, 33, 36] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- decidido fora de campo — SC Villa Express FC (2014-10-17): awarded 3-0; abandoned at 2-1 in 80' due to crowd trouble
- decidido fora de campo — Kiira Young SC Victoria University (2014-12-23): awarded 3-0; originally 1-1
- decidido fora de campo — Sadolin Paints SC Villa (2014-12-23): awarded 0-3; abandoned at 1-2 in 80' due to crowd trouble
- decidido fora de campo — Tooro United URA FC (2015-02-24): awarded 3-0, URA dns
- decidido fora de campo — Bright Stars Kiira Young (2015-02-24): awarded 3-0, Kira Young dns
- decidido fora de campo — Express FC SC Villa (2015-03-20): awarded 0-3; abandoned at 1-1 in 85' due to crowd trouble

### 2015/16

- sem ocorrências

### 2016/17

- ogol: 239 jogos casados (edição 102332 do ogol, 240 jogos)
- decidido fora de campo — JMC Hippos Express FC (2016-12-09): awarded 0-3; originally 1-0, JMC fielded ineligible players
- decidido fora de campo — Express FC JMC Hippos (2017-04-18): awarded 3-0, JMC dns
- decidido fora de campo — Express FC Proline FC (2017-05-09): awarded 0-3; abandoned at 0-2 in 47'
- decidido fora de campo — JMC Hippos Uganda Police FC (2017-05-16): awarded 0-3; abandoned at 1-0 in second half after policemen in charge of security disappeared

### 2017/18

- A tabela tira 2 gols pró do SC Villa (violência da torcida na rodada 3) e 1 do Kirinya-Jinja, hoje Busoga United (ofensas da comissão técnica ao árbitro na rodada 8) ("2 points and 2 goals deducted", "1 point and 1 goal deducted"): por isso os gols pró da tabela são menores que os dos jogos.
- ogol: 230 jogos casados (edição 125163 do ogol, 240 jogos)
- tabela publicada x jogos — oeg2018:38: SC Villa tabela [30, 16, 9, 5, 28, 12] jogos [30, 16, 9, 5, 30, 12] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — oeg2018:38: Busoga United tabela [30, 12, 8, 10, 30, 27] jogos [30, 12, 8, 10, 31, 27] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- data diferente no ogol — Tooro United x Bright Stars: RSSSF 2017-09-15, ogol 2017-09-19; fica a da RSSSF
- data diferente no ogol — Vipers SC x BUL FC: RSSSF 2017-09-15, ogol 2017-09-19; fica a da RSSSF
- data diferente no ogol — KCCA FC x Onduparaka FC: RSSSF 2017-09-19, ogol 2017-09-26; fica a da RSSSF
- data diferente no ogol — Maroons FC x URA FC: RSSSF 2017-09-19, ogol 2017-09-26; fica a da RSSSF
- data diferente no ogol — Mbarara City x Bright Stars: RSSSF 2017-09-19, ogol 2017-09-26; fica a da RSSSF
- data diferente no ogol — Tooro United x Masavu FC: RSSSF 2017-09-19, ogol 2017-09-26; fica a da RSSSF
- data diferente no ogol — Uganda Police FC x Proline FC: RSSSF 2017-09-22, ogol 2017-09-26; fica a da RSSSF
- data diferente no ogol — Busoga United x BUL FC: RSSSF 2017-09-22, ogol 2017-09-26; fica a da RSSSF
- data diferente no ogol — Bright Stars x Busoga United: RSSSF 2017-09-26, ogol 2017-10-03; fica a da RSSSF
- data diferente no ogol — Masavu FC x Vipers SC: RSSSF 2017-09-26, ogol 2017-10-03; fica a da RSSSF
- data diferente no ogol — Proline FC x Tooro United: RSSSF 2017-09-26, ogol 2017-10-03; fica a da RSSSF
- data diferente no ogol — BUL FC x UPDF FC: RSSSF 2017-09-27, ogol 2017-10-03; fica a da RSSSF
- data diferente no ogol — Express FC x Maroons FC: RSSSF 2017-09-27, ogol 2017-10-03; fica a da RSSSF
- data diferente no ogol — Onduparaka FC x Uganda Police FC: RSSSF 2017-09-27, ogol 2017-10-03; fica a da RSSSF
- data diferente no ogol — URA FC x KCCA FC: RSSSF 2017-09-27, ogol 2017-10-03; fica a da RSSSF
- data diferente no ogol — SC Villa x Mbarara City: RSSSF 2017-09-27, ogol 2017-10-03; fica a da RSSSF
- data diferente no ogol — BUL FC x KCCA FC: RSSSF 2017-10-14, ogol 2017-10-10; fica a da RSSSF
- data diferente no ogol — Onduparaka FC x Tooro United: RSSSF 2017-10-14, ogol 2017-10-10; fica a da RSSSF
- data diferente no ogol — Uganda Police FC x Vipers SC: RSSSF 2017-10-14, ogol 2017-10-10; fica a da RSSSF
- data diferente no ogol — SC Villa x UPDF FC: RSSSF 2017-10-14, ogol 2017-10-10; fica a da RSSSF
- data diferente no ogol — Mbarara City x Uganda Police FC: RSSSF 2017-10-21, ogol 2017-10-17; fica a da RSSSF
- data diferente no ogol — Onduparaka FC x Vipers SC: RSSSF 2017-10-28, ogol 2017-10-24; fica a da RSSSF
- data diferente no ogol — Proline FC x UPDF FC: RSSSF 2017-10-28, ogol 2017-10-24; fica a da RSSSF
- data diferente no ogol — SC Villa x KCCA FC: RSSSF 2017-10-28, ogol 2017-10-24; fica a da RSSSF
- data diferente no ogol — KCCA FC x Masavu FC: RSSSF 2017-11-04, ogol 2017-10-31; fica a da RSSSF
- data diferente no ogol — Busoga United x Tooro United: RSSSF 2017-11-04, ogol 2017-10-31; fica a da RSSSF
- data diferente no ogol — URA FC x SC Villa: RSSSF 2017-11-04, ogol 2017-10-31; fica a da RSSSF
- data diferente no ogol — Bright Stars x Masavu FC: RSSSF 2017-11-21, ogol 2017-11-28; fica a da RSSSF
- data diferente no ogol — BUL FC x Proline FC: RSSSF 2017-11-21, ogol 2017-11-28; fica a da RSSSF
- data diferente no ogol — Express FC x Uganda Police FC: RSSSF 2017-11-21, ogol 2017-11-28; fica a da RSSSF
- data diferente no ogol — KCCA FC x Vipers SC: RSSSF 2017-11-21, ogol 2017-11-28; fica a da RSSSF
- data diferente no ogol — Maroons FC x Mbarara City: RSSSF 2017-11-21, ogol 2017-11-28; fica a da RSSSF
- data diferente no ogol — UPDF FC x Busoga United: RSSSF 2017-11-21, ogol 2017-11-28; fica a da RSSSF
- data diferente no ogol — URA FC x Tooro United: RSSSF 2017-11-21, ogol 2017-11-28; fica a da RSSSF
- data diferente no ogol — SC Villa x Onduparaka FC: RSSSF 2017-11-21, ogol 2017-11-28; fica a da RSSSF
- data diferente no ogol — Busoga United x Maroons FC: RSSSF 2017-11-28, ogol 2017-12-05; fica a da RSSSF
- data diferente no ogol — Masavu FC x SC Villa: RSSSF 2017-11-28, ogol 2017-12-05; fica a da RSSSF
- data diferente no ogol — Mbarara City x KCCA FC: RSSSF 2017-11-28, ogol 2017-12-05; fica a da RSSSF
- data diferente no ogol — Onduparaka FC x UPDF FC: RSSSF 2017-11-28, ogol 2017-12-05; fica a da RSSSF
- data diferente no ogol — Uganda Police FC x BUL FC: RSSSF 2017-11-28, ogol 2017-12-05; fica a da RSSSF
- data diferente no ogol — Proline FC x Bright Stars: RSSSF 2017-11-28, ogol 2017-12-05; fica a da RSSSF
- data diferente no ogol — Tooro United x Express FC: RSSSF 2017-11-28, ogol 2017-12-05; fica a da RSSSF
- data diferente no ogol — Vipers SC x URA FC: RSSSF 2017-11-28, ogol 2017-12-05; fica a da RSSSF
- data diferente no ogol — Maroons FC x BUL FC: RSSSF 2017-12-22, ogol 2017-12-26; fica a da RSSSF
- data diferente no ogol — Mbarara City x Masavu FC: RSSSF 2017-12-22, ogol 2017-12-26; fica a da RSSSF
- data diferente no ogol — Tooro United x Uganda Police FC: RSSSF 2017-12-22, ogol 2017-12-26; fica a da RSSSF
- data diferente no ogol — UPDF FC x Bright Stars: RSSSF 2017-12-22, ogol 2017-12-26; fica a da RSSSF
- data diferente no ogol — URA FC x Onduparaka FC: RSSSF 2017-12-22, ogol 2017-12-26; fica a da RSSSF
- data diferente no ogol — BUL FC x URA FC: RSSSF 2018-02-10, ogol 2018-02-06; fica a da RSSSF
- data diferente no ogol — Masavu FC x UPDF FC: RSSSF 2018-02-10, ogol 2018-02-06; fica a da RSSSF
- data diferente no ogol — Onduparaka FC x Express FC: RSSSF 2018-02-10, ogol 2018-02-06; fica a da RSSSF
- data diferente no ogol — Uganda Police FC x Mbarara City: RSSSF 2018-02-10, ogol 2018-02-06; fica a da RSSSF
- data diferente no ogol — Proline FC x Busoga United: RSSSF 2018-02-10, ogol 2018-02-06; fica a da RSSSF
- data diferente no ogol — SC Villa x Maroons FC: RSSSF 2018-02-10, ogol 2018-02-06; fica a da RSSSF
- data diferente no ogol — Tooro United x Vipers SC: RSSSF 2018-02-10, ogol 2018-02-06; fica a da RSSSF
- data diferente no ogol — Proline FC x Maroons FC: RSSSF 2018-02-16, ogol 2018-02-20; fica a da RSSSF
- data diferente no ogol — SC Villa x URA FC: RSSSF 2018-02-28, ogol 2018-02-20; fica a da RSSSF
- data diferente no ogol — Masavu FC x KCCA FC: RSSSF 2018-02-28, ogol 2018-02-20; fica a da RSSSF
- data diferente no ogol — Maroons FC x KCCA FC: RSSSF 2018-04-12, ogol 2018-04-03; fica a da RSSSF
- data diferente no ogol — Bright Stars x Mbarara City: RSSSF 2018-04-21, ogol 2018-04-17; fica a da RSSSF
- data diferente no ogol — BUL FC x Busoga United: RSSSF 2018-04-21, ogol 2018-04-17; fica a da RSSSF
- data diferente no ogol — Busoga United x Bright Stars: RSSSF 2018-04-28, ogol 2018-04-24; fica a da RSSSF
- data diferente no ogol — Maroons FC x Express FC: RSSSF 2018-04-28, ogol 2018-04-24; fica a da RSSSF
- data diferente no ogol — Mbarara City x SC Villa: RSSSF 2018-04-28, ogol 2018-04-24; fica a da RSSSF
- decidido fora de campo — Masavu FC Uganda Police FC (2017-09-12): awarded 0-3, Masavu forfeited
- decidido fora de campo — UPDF FC BUL FC (2018-04-24): awarded 0-3; originally 1-0, UPDF fielded suspended player

### 2018/19

- ogol: 231 jogos casados (edição 133557 do ogol, 240 jogos)
- data diferente no ogol — Mbarara City x Express FC: RSSSF 2018-10-07, ogol 2018-09-28; fica a da RSSSF
- data diferente no ogol — Onduparaka FC x Ndejje University: RSSSF 2018-11-20, ogol 2018-11-13; fica a da RSSSF
- data diferente no ogol — Tooro United x SC Villa: RSSSF 2018-11-21, ogol 2018-11-13; fica a da RSSSF
- data diferente no ogol — Vipers SC x Paidha Black Angels: RSSSF 2018-11-23, ogol 2018-11-13; fica a da RSSSF
- data diferente no ogol — Ndejje University x Busoga United: RSSSF 2018-12-04, ogol 2018-11-30; fica a da RSSSF
- data diferente no ogol — URA FC x Tooro United: RSSSF 2018-12-04, ogol 2018-11-30; fica a da RSSSF
- data diferente no ogol — Bright Stars x Onduparaka FC: RSSSF 2019-02-02, ogol 2019-01-29; fica a da RSSSF
- data diferente no ogol — URA FC x SC Villa: RSSSF 2019-02-02, ogol 2019-01-29; fica a da RSSSF
- data diferente no ogol — SC Villa x Ndejje University: RSSSF 2019-04-16, ogol 2019-04-20; fica a da RSSSF
- data diferente no ogol — Busoga United x Paidha Black Angels: RSSSF 2019-04-16, ogol 2019-04-20; fica a da RSSSF

### 2019/20

- A tabela tira 3 gols pró do Uganda Police FC (33 para 30; não foi ao jogo da rodada 1) e 6 do Proline FC (24 para 18; não foi ao da rodada 3) ("3 points and 3 goals scored deducted for no show"): por isso os gols pró da tabela são menores que os dos jogos.
- temporada não terminada (pandemia): com mais de 75% dos jogos, o líder, o Vipers, foi declarado campeão
- ogol: 200 jogos casados (edição 160593 do ogol, 200 jogos)
- tabela publicada x jogos — oeg2020:26: Uganda Police FC tabela [25, 8, 4, 13, 30, 37] jogos [25, 8, 4, 13, 33, 37] — a Wikipédia traz [24, 7, 4, 13, 28, 36]
- tabela publicada x jogos — oeg2020:26: Proline FC tabela [25, 8, 4, 13, 18, 38] jogos [25, 8, 4, 13, 24, 38] — a Wikipédia traz [24, 8, 3, 13, 18, 38]
- decidido fora de campo — Onduparaka FC Uganda Police FC (2019-08-30): awarded 3-0, Police dns; Police 3 points and 3 goals scored deducted
- decidido fora de campo — Proline FC SC Villa (2019-09-07): awarded 0-3, Proline dns
- decidido fora de campo — Maroons FC Vipers SC (2019-11-22): awarded 0-3. originally 1-1
- decidido fora de campo — Tooro United Onduparaka FC (2020-01-07): awarded 0-3; Tooro failed to present sufficently many licensing issues
- decidido fora de campo — Kyetume FC Tooro United (2020-01-15): awarded 3-0, originally 1-1

### 2020/21

- ogol: 213 jogos casados (edição 165041 do ogol, 213 jogos)
- placar diferente no ogol — UPDF FC x SC Villa (2021-06-18): RSSSF 2-1, ogol 2-0; fica o da RSSSF
- abandonado/suspenso, sem valer — BUL FC Mbarara City (2021-05-08): abandoned at 1-1 in 59' due to rain
- abandonado/suspenso, sem valer — UPDF FC KCCA FC (2021-05-19): abandoned at 0-0 in 9' due to heavy rain

### 2021/22

- A tabela tira 2 gols pró do Onduparaka FC pelo jogo abandonado da rodada 13 ("2 points and 2 goals scored deducted"): por isso os gols pró da tabela são menores que os dos jogos.
- ogol: 240 jogos casados (edição 166150 do ogol, 240 jogos)
- tabela publicada x jogos — oeg2022:32: Onduparaka FC tabela [30, 10, 9, 11, 32, 37] jogos [30, 10, 9, 11, 34, 37] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- abandonado/suspenso, sem valer — Onduparaka FC KCCA FC (2021-12-27): abandoned at 2-2 in injury time due to crowd trouble following penalty award to KCCA
- decidido fora de campo — Tooro United Vipers SC (2022-03-11): awarded 0-3; originally 1-0, Tooro fielded suspended player

### 2022/23

- A tabela tira gols pró por confusão da torcida ("points and goals deducted"): 2 do Onduparaka FC (antes da temporada, pelo jogo de 06/05/2022 contra o Arua Hill), 2 do SC Villa (rodada 7) e 3 do Busoga United (rodada 8): por isso os gols pró da tabela são menores que os dos jogos.
- ogol: 210 jogos casados (edição 184043 do ogol, 210 jogos)
- tabela publicada x jogos — oeg2023:42: SC Villa tabela [28, 17, 3, 8, 27, 20] jogos [28, 17, 3, 8, 29, 20] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — oeg2023:42: Busoga United tabela [28, 9, 4, 15, 18, 40] jogos [28, 9, 4, 15, 21, 40] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — oeg2023:42: Onduparaka FC tabela [28, 5, 9, 14, 24, 38] jogos [28, 5, 9, 14, 26, 38] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- decidido fora de campo — Busoga United Express FC (2022-11-16): awarded 0-3; abandoned at 0-1 in 90' due to crowd trouble; Busoga had 3 points and 3 goals deducted

### 2023/24

- ogol: 225 jogos casados (edição 189526 do ogol, 240 jogos)
- placar diferente no ogol — Kitara FC x Mbarara City (2024-04-30): RSSSF 1-1, ogol 2-2; fica o da RSSSF
- abandonado/suspenso, sem valer — Arua Hill SC Entebbe UPPC (2023-10-19): abandoned at 0-0 after 10' due to heavy rain

### 2024/25

- ogol: 240 jogos casados (edição 189527 do ogol, 240 jogos)
- placar diferente no ogol — NEC FC x KCCA FC (2025-02-13): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- decidido fora de campo — Mbarara City KCCA FC (2025-01-07): awarded 3-0; originally 0-2, KCC fielded suspended player

### 2025/26

- A tabela tira 3 gols pró do Buhimba United Saints (16 para 13; não foi ao jogo da rodada 28: "3 points and 3 goals deducted because of their no show"): por isso os gols pró da tabela são menores que os dos jogos.
- ogol: 240 jogos casados (edição 205944 do ogol, 240 jogos)
- tabela publicada x jogos — oeg2026:32: Buhimba United Saints tabela [30, 4, 3, 23, 13, 66] jogos [30, 4, 3, 23, 16, 66] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- decidido fora de campo — Kitara FC Vipers SC (2025-10-04): awarded 3-0; Vipers dns because of dispute over new league format
- decidido fora de campo — Calvary FC SC Villa (2026-03-02): awarded 0-3; abandoned at 0-1 at half-time due to crowd trouble
- decidido fora de campo — NEC FC Buhimba United Saints (2026-05-13): awarded 3-0, Buhimba dns

