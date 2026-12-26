# Campeonato da RD Congo (1ª divisão) — coleta de dados

Gerado por `python coleta/cod-1/importar.py`. Pacote em `data/coleta/cod-1/pacote/`.

**Edições:** 63, de 1964 a 2025/26, como a lista de campeões da RSSSF (`zairechamp.html`), nos dois formatos que a RSSSF, o ogol e os clubes contam juntos: a Coupe du Congo/Zaïre entre os campeões regionais (1964 a 1989 e 1992 a 1997) e a liga nacional, a LINAFOOT (1990, 1991 e 1998 em diante). 1969 e 1970 (torneios não terminados) e 2022/23 (abandonado) ficam sem campeão. Pesquisa de 02/12/2026, aprovada pelo Guilherme.

**Fora do pacote:** as ligas da era colonial, o torneio da ARSC (1958), a copa nacional atual, as ligas regionais e provinciais (que as páginas trazem como classificação) e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, com o vice e a final nos anos da copa; páginas por ano de 1964 a 1974, 1984, 1988, 1990, 1994 e de 1997 em diante); ogol (1964 e 2017/18 em diante: conferência, rodada e data); Wikipédia em inglês (tabela das temporadas que têm artigo). A ESPN não tem a liga.

**Clubes:** o nome pelo qual o clube é conhecido (TP Mazembe, AS Vita Club, DC Motema Pembe...). Mesmo clube com outro nome na mesma cidade é um só (TP Mazembe = TP Englebert; DC Motema Pembe = CS Imana; AS Dragons = AS Bilima). Regras em `coleta/cod-1/clubes_cod.py`.

**Regras:** o placar é o da RSSSF. Ida e volta escritas numa linha só viram dois jogos. A classificação é a tabela publicada (ordem oficial e pontos); nos anos da copa, o campeão e o vice da lista vêm primeiro. Pontos 2-1-0 (vitória, empate, derrota) até 1994 e 3-1-0 desde 1995.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1964 | 2 | 1 (1) | 4 | 0 | 0 / 0 | DC Motema Pembe | mata-mata |
| 1965 | 3 | 0 (0) | 0 | 0 | 0 / 0 | AS Dragons | sem jogos (só a classificação incompleta) |
| 1966 | 9 | 15 (15) | 73 | 0 | 1 / 0 | TP Mazembe | mata-mata + fase final |
| 1967/68 | 7 | 10 (10) | 42 | 0 | 1 / 0 | TP Mazembe | mata-mata + fase final |
| 1968 | 13 | 23 (23) | 100 | 0 | 1 / 0 | FC Saint-Eloi Lupopo | mata-mata + fase final |
| 1969 | 2 | 2 (2) | 2 | 0 | 0 / 0 | — | temporada não terminada |
| 1970 | 4 | 3 (3) | 5 | 2 | 0 / 0 | — | temporada não terminada |
| 1971 | 2 | 2 (2) | 6 | 2 | 0 / 0 | AS Vita Club | mata-mata |
| 1972/73 | 2 | 2 (2) | 8 | 0 | 0 / 0 | AS Vita Club | mata-mata |
| 1973 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AS Vita Club | sem jogos (só o campeão e o vice) |
| 1974 | 4 | 6 (6) | 10 | 0 | 0 / 0 | DC Motema Pembe | mata-mata |
| 1975 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AS Vita Club | sem jogos (só o campeão e o vice) |
| 1976 | 2 | 0 (0) | 0 | 0 | 0 / 0 | TP Mazembe | sem jogos (só o campeão e o vice) |
| 1977 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AS Vita Club | sem jogos (só o campeão e o vice) |
| 1978 | 2 | 0 (0) | 0 | 0 | 0 / 0 | DC Motema Pembe | sem jogos (só o campeão e o vice) |
| 1979 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AS Dragons | sem jogos (só o campeão e o vice) |
| 1980 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AS Vita Club | sem jogos (só o campeão e o vice) |
| 1981 | 2 | 0 (0) | 0 | 0 | 0 / 0 | FC Saint-Eloi Lupopo | sem jogos (só o campeão e o vice) |
| 1982 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AS Dragons | sem jogos (só o campeão e o vice) |
| 1983 | 2 | 0 (0) | 0 | 0 | 0 / 0 | SM Sanga Balende | sem jogos (só o campeão e o vice) |
| 1984 | 8 | 13 (13) | 38 | 0 | 0 / 0 | AS Dragons | mata-mata |
| 1985 | 2 | 0 (0) | 0 | 0 | 0 / 0 | US Tshinkunku | sem jogos (só o campeão e o vice) |
| 1986 | 2 | 0 (0) | 0 | 0 | 0 / 0 | FC Saint-Eloi Lupopo | sem jogos (só o campeão e o vice) |
| 1987 | 2 | 0 (0) | 0 | 0 | 0 / 0 | DC Motema Pembe | sem jogos (só o campeão e o vice) |
| 1988 | 2 | 1 (1) | 1 | 1 | 0 / 0 | AS Vita Club | mata-mata |
| 1989 | 2 | 0 (0) | 0 | 0 | 0 / 0 | DC Motema Pembe | sem jogos (só o campeão e o vice) |
| 1990 | 16 | 0 (0) | 0 | 0 | 0 / 0 | FC Saint-Eloi Lupopo | sem jogos (só a classificação incompleta) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | SCOM Mikishi | sem jogos (só o campeão) |
| 1992 | 2 | 0 (0) | 0 | 0 | 0 / 0 | US Bilombe | sem jogos (só o campeão e o vice) |
| 1993 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AS Vita Club | sem jogos (só o campeão e o vice) |
| 1994 | 4 | 6 (6) | 21 | 0 | 0 / 0 | AS Vita Club | mata-mata |
| 1995 | 2 | 0 (0) | 0 | 0 | 0 / 0 | AS Bantous | sem jogos (só o campeão e o vice) |
| 1996 | 2 | 0 (0) | 0 | 0 | 0 / 0 | DC Motema Pembe | sem jogos (só o campeão e o vice) |
| 1997 | 4 | 6 (6) | 10 | 0 | 0 / 0 | AS Vita Club | mata-mata |
| 1998 | 15 | 22 (22) | 53 | 0 | 1 / 0 | DC Motema Pembe | mata-mata + fase final |
| 1999 | 6 | 5 (5) | 12 | 0 | 0 / 0 | DC Motema Pembe | jogos incompletos (parte da qualificação e o playoff final) |
| 2000 | 10 | 26 (26) | 48 | 0 | 2 / 0 | TP Mazembe | 3 grupos + fase final |
| 2001 | 10 | 36 (36) | 42 | 0 | 0 / 0 | TP Mazembe | jogos incompletos (a 1ª fase só com os resultados conhecidos) |
| 2002 | 6 | 30 (30) | 79 | 0 | 0 / 1 | FC Saint-Eloi Lupopo | fase final |
| 2003 | 10 | 48 (48) | 117 | 18 | 4 / 0 | AS Vita Club | pontos corridos |
| 2004 | 14 | 51 (51) | 157 | 94 | 8 / 1 | DC Motema Pembe | mata-mata + pontos corridos + fase final |
| 2005 | 20 | 56 (56) | 143 | 77 | 5 / 0 | DC Motema Pembe | mata-mata + pontos corridos + fase final |
| 2005/06 | 20 | 71 (71) | 190 | 57 | 5 / 0 | TP Mazembe | mata-mata + 4 grupos + fase final |
| 2006/07 | 20 | 73 (73) | 165 | 102 | 6 / 0 | TP Mazembe | mata-mata + 5 grupos + fase final |
| 2007/08 | 26 | 114 (114) | 295 | 137 | 7 / 0 | DC Motema Pembe | mata-mata + 6 grupos + fase final |
| 2008/09 | 29 | 90 (90) | 238 | 45 | 8 / 0 | TP Mazembe | 6 grupos + jogos de classificação + fase final + mata-mata |
| 2010 | 25 | 109 (109) | 281 | 108 | 9 / 0 | AS Vita Club | 6 grupos + 2 grupos + fase final |
| 2011 | 14 | 80 (80) | 180 | 0 | 3 / 1 | TP Mazembe | 2 grupos + fase final |
| 2012 | 14 | 182 (182) | 378 | 0 | 1 / 0 | TP Mazembe | pontos corridos |
| 2013 | 14 | 92 (92) | 231 | 0 | 0 / 1 | TP Mazembe | pontos corridos |
| 2013/14 | 16 | 124 (124) | 280 | 0 | 3 / 0 | TP Mazembe | 2 grupos + fase final |
| 2014/15 | 20 | 135 (135) | 273 | 0 | 3 / 0 | AS Vita Club | 2 grupos + fase final |
| 2015/16 | 28 | 286 (286) | 609 | 0 | 2 / 2 | TP Mazembe | 3 grupos + fase final |
| 2016/17 | 28 | 293 (293) | 646 | 0 | 4 / 0 | TP Mazembe | 3 grupos + fase final |
| 2017/18 | 28 | 361 (361) | 802 | 0 | 3 / 1 | AS Vita Club | 3 grupos + fase final |
| 2018/19 | 16 | 240 (240) | 546 | 0 | 1 / 0 | TP Mazembe | pontos corridos |
| 2019/20 | 16 | 177 (177) | 412 | 0 | 1 / 0 | TP Mazembe | pontos corridos |
| 2020/21 | 16 | 241 (241) | 487 | 0 | 1 / 0 | AS Vita Club | pontos corridos |
| 2021/22 | 20 | 191 (191) | 399 | 0 | 1 / 0 | TP Mazembe | pontos corridos |
| 2022/23 | 20 | 88 (88) | 186 | 0 | 1 / 0 | — | temporada não terminada |
| 2023/24 | 20 | 266 (266) | 636 | 0 | 4 / 1 | TP Mazembe | 2 grupos + grupos do título e do rebaixamento |
| 2024/25 | 25 | 386 (386) | 759 | 0 | 2 / 1 | Les Aigles du Congo | 2 grupos + fase final |
| 2025/26 | 31 | 488 (488) | 1000 | 0 | 3 / 1 | TP Mazembe | 2 grupos + fase final |

## Conferência e correções, edição a edição

### 1964

- ogol: 1 jogos casados (edição 90404 do ogol, 1 jogos)

### 1965

- a RSSSF só traz a ordem da fase final

### 1966

- sem ocorrências

### 1967/68

- W.O./pontos para o mandante — AS Dragons Diables Rouges de Mbanza-Ngungu (s/d): bt
- decidido fora de campo — TP Mazembe US Tshinkunku (s/d): awarded 5-0*, originally 4-1
- decidido fora de campo — TS Malekesa US Tshinkunku (s/d): awarded 5-0*, originally 5-5 aet

### 1968

- W.O./pontos para o mandante — Standard de Mbandaka FC IRSAC (s/d): bt

### 1969

- não terminado: a volta da final (TP Englebert x CS Imana) foi cancelada pelo Conselho Executivo Nacional e o título não foi dado
- não jogado — TP Mazembe DC Motema Pembe (s/d)

### 1970

- não terminado: o torneio final, anulado e jogado de novo em Kisangani, não acabou e o título não foi dado

### 1971

- Vice: FC Renaissance de Kananga (hoje Tshipepele), como a lista e a página da temporada da RSSSF (zaire71: "NB: Renaissance later renamed Tshipepele"). A Wikipédia fr (palmarès da Coupe du Congo) escreve "FC Renaissance (Kisangani)"; sem 3ª fonte, fica a RSSSF (COD1-007).

### 1972/73

- sem ocorrências

### 1973

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1974

- sem ocorrências

### 1975

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1976

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1977

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1978

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1979

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1980

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1981

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1982

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1983

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1984

- sem ocorrências

### 1985

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1986

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1987

- A Wikipédia dá o TP Mazembe campeão; a RSSSF traz a final, DC Motema Pembe 1-0 e 4-0 TP Mazembe. Fica a RSSSF.
- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)
- campeão diferente na Wikipédia: TP Mazembe (RSSSF: DC Motema Pembe)

### 1988

- sem ocorrências

### 1989

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1990

- a RSSSF só traz a tabela sem os gols

### 1991

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1992

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1993

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1994

- A Wikipédia dá o DC Motema Pembe campeão; a RSSSF traz a final, AS Vita Club 1-2 e 4-2 SM Sanga Balende. Fica a RSSSF.
- campeão diferente na Wikipédia: DC Motema Pembe (RSSSF: AS Vita Club)

### 1995

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1996

- a RSSSF só traz o campeão (e o vice e o placar da final, na lista de campeões)

### 1997

- sem ocorrências

### 1998

- sem ocorrências

### 1999

- jogos incompletos (parte da qualificação e o playoff final)

### 2000

- decidido fora de campo — AS Veti Club DC Motema Pembe (2000-06-27): awarded 0-2, originally 1-0
- decidido fora de campo — DC Motema Pembe AS Veti Club (s/d): awarded 2-0
- decidido fora de campo — TP Mazembe Racing Club de Kinshasa (2000) (2000-08-06): awarded 2-0, Raci withdrew
- decidido fora de campo — DC Motema Pembe Racing Club de Kinshasa (2000) (2000-08-13): awarded 2-0, Raci withdrew
- W.O./pontos para o mandante — SC Utexafrica US Tshinkunku (s/d): bt
- decidido fora de campo — FC Saint-Eloi Lupopo SM Sanga Balende (s/d): awarded 0-2
- decidido fora de campo — TP Mazembe DC Motema Pembe (s/d): awarded 2-0; abd at 0-0 when DCMP refused to continue following injury to Mwamba

### 2001

- jogos incompletos (a 1ª fase só com os resultados conhecidos)
- corrigido — FC Saint-Eloi Lupopo x DC Motema Pembe (2001-10-14): a nota da página (linhas 164 a 172) estava como autores dos gols
- abandonado/suspenso, sem valer — DC Motema Pembe FC Lumière (2001-06-19): abd at 1-0 in 76'; annulled?
- não jogado — AS Vita Club FC Lumière (2001-07-29)
- anulado — AS Ndombe 0-1 DC Motema Pembe (2001-07-03): temporarily annulled
- não jogado — AS Vita Club AS Ndombe (2001-07-19)
- anulado — DC Motema Pembe 1-0 IC Onatra (s/d): temporarily annulled
- não jogado — IC Onatra AS Vita Club (2001-08-05)
- não jogado — FC Lumière AS Vita Club (2001-09-02)
- decidido fora de campo — DC Motema Pembe AS Ndombe (2001-09-07): forfait Ndombe, awarded 2-0 (?)
- não jogado — AS Ndombe AS Vita Club (2001-09-09)
- não jogado — AS Vita Club IC Onatra (2001-09-16)
- não jogado — AS Saint-Luc SM Sanga Balende (2001-08-19)
- anulado — TP Mazembe 2-0 AS Bantous (2001-06-27): temporarily annulled
- não jogado — SM Sanga Balende AS Bantous (2001-08-05)
- anulado — TP Mazembe 0-0 FC Saint-Eloi Lupopo (2001-07-08): temporarily annulled
- não jogado — SM Sanga Balende FC Saint-Eloi Lupopo (2001-08-12)
- não jogado — SM Sanga Balende AS Saint-Luc (2001-09-09)
- não jogado — AS Bantous SM Sanga Balende (2001-09-02)
- não jogado — FC Saint-Eloi Lupopo SM Sanga Balende (2001-09-16)
- decidido fora de campo — FC Saint-Eloi Lupopo DC Motema Pembe (2001-10-14): the match was originally scheduled for Oct 14, but DCMP had asked for it to be postponed (without sending Lupopo a copy of the request); LINAFOOT (national league) granted the postponement but sent match officials to Lubumbashi for the match on Oct 14, who then noted that DCMP did not show; LINAFOOT set a new date of Oct 18 but were overruled by the Fécofa (national FA), who disqualified DCMP based on the reports (i.e. DCMP not showing) of the match officials of LINAFOOT in spite of the latter organisation having granted a postponement; Fécofa suspended the LINAFOOT organisation committee upon which the vice-president of LINAFOOT has appealed to the sports minister

### 2002

- tabela publicada x jogos — zaire02:54: TP Mazembe tabela [10, 7, 2, 1, 27, 5] jogos [10, 7, 2, 1, 25, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — zaire02:54: AS Saint-Luc tabela [10, 2, 2, 6, 3, 17] jogos [10, 2, 2, 6, 3, 15] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: AS Saint-Luc 0-1 TP Mazembe (2002-06-26, zaire02:68); com 0-3 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: TP Mazembe 2-0 AS Saint-Luc (2002-10-26, zaire02:129); com 4-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- W.O./pontos para o visitante — AS Makinku AS Saint-Luc (2002-06-16): lt
- decidido fora de campo — AS Saint-Luc SC Cilu (2002-07-10): awarded 0-2 on Jul 25, originally drawn
- W.O./pontos para o mandante — SC Cilu AS Makinku (s/d): bt; played before Jul 14
- W.O./pontos para o visitante — AS Makinku FC Saint-Eloi Lupopo (s/d): lt
- decidido fora de campo — AS Saint-Luc AS Makinku (2002-08-11): awarded 0-2 due to suspension St. Luc
- decidido fora de campo — AS Saint-Luc FC Saint-Eloi Lupopo (2002-08-18): awarded 0-2 due to suspension St. Luc
- W.O./pontos para o mandante — FC Saint-Eloi Lupopo SC Cilu (2002-09-01): bt
- W.O./pontos para o visitante — AS Makinku SC Cilu (2002-09-05): lt
- W.O./pontos para o mandante — AS Saint-Luc SC Cilu (2002-09-08): bt
- decidido fora de campo — TP Mazembe 4-0 AS Saint-Luc (2002-10-26): originally awarded 2-0 on Oct 23 as St. Luc dns but LINAFOOT ordered replay

### 2003

- W.O./pontos para o mandante — AS Saint-Luc SM Sanga Balende (2003-07-24): bt
- não jogado — AC Dynamique TS Malekesa (2003-07-13): forfait Dynamique due to transportation problems
- decidido fora de campo — SC Cilu TS Malekesa (2003-08-31): awarded 3-0; originally 0-0; Malekesa fielded ineligible player (Bakongolia)
- decidido fora de campo — TS Malekesa FC Saint-Eloi Lupopo (2003-09-17): at Kinshasa; awarded 0-3; originally 1-1; Malekesa fielded ineligible player (Bakongolia)
- decidido fora de campo — SC Cilu FC Saint-Eloi Lupopo (2003-09-21): awarded 3-0; originally 1-1; at the end of the
- decidido fora de campo — TS Malekesa AS Saint-Luc (2003-09-21): at Kinshasa; awarded 0-3; originally 2-3; Malekesa fielded ineligible player (Bakongolia)
- decidido fora de campo — TS Malekesa SC Cilu (2003-09-28): awarded 0-3; originally 2-1; Malekesa fielded ineligible player (Bakongolia)
- decidido fora de campo — OC Bukavu Dawa AS Saint-Luc (2003-10-01): awarded 3-0; St Luc did not show
- decidido fora de campo — FC Saint-Eloi Lupopo AS Saint-Luc (2003-10-26): awarded 3-0, St Luc suspended
- decidido fora de campo — TS Malekesa AS Vita Club (2003-10-12): awarded 0-3; originally 0-1; Malekesa fielded ineligible player (Bakongolia)
- decidido fora de campo — AS Saint-Luc SC Cilu (2003-10-19): awarded 0-3; data incerta
- decidido fora de campo — AS Saint-Luc AS Vita Club (2003-11-09): awarded 0-3
- W.O./pontos para o mandante — FC Saint-Eloi Lupopo TS Malekesa (2003-11-14): bt; awarded?
- W.O./pontos para o mandante — AS Saint-Luc TS Malekesa (2003-11-16): bt; awarded?

### 2004

- tabela publicada x jogos — zaire04:99: AS Vita Club de Mbuji-Mayi tabela [2, 0, 0, 2, 1, 5] jogos [0, 0, 0, 0, 0, 0] — faltam 2 jogo(s) do clube na fonte dos jogos
- não jogado — FC Saint-Eloi Lupopo Tshipepele (2004-05-30): Tshipepele dns
- decidido fora de campo — FC Saint-Eloi Lupopo AC Capaco (2004-08-03): awarded 2-0; abandoned at 1-1 (or 2-1) when referee first disallowed Lupopo's 2nd goal for off-side (scored after he had whistled) and then changed his mind (!) and gave the goal under protests of Capaco who walked off

### 2005

- W.O./pontos para o mandante — AS Ibanda Sport DC Virunga (2005-03-13): bt
- decidido fora de campo — US Tshinkunku DC Motema Pembe (2005-09-13): awarded 0-2, forfait Tshinkunku
- decidido fora de campo — US Tshinkunku DC Virunga (2005-09-23): awarded 0-2, forfait Tshinkunku
- decidido fora de campo — FC Saint-Eloi Lupopo US Tshinkunku (2005-09-25): awarded 2-0, forfait Tshinkunku

### 2005/06

- decidido fora de campo — FC Saint-Eloi Lupopo AS Bakolo Mboka (2006-01-15): awarded 3-0; Bakolo Mboka dns
- decidido fora de campo — FC Saint-Eloi Lupopo DC Virunga (2006-03-24): awarded 3-0, Virunga dns

### 2006/07

- corrigido — AS Kabasha x AS Vita Club (2007-05-13): nota em duas colunas: o autor Kabengele 34 (da coluna da esquerda) estava na observação (RC5-122)
- corrigido — AS Kabasha x DC Motema Pembe (2007-08-12): nota em duas colunas: o meio da nota ("to a delay with their flight; Kabasha") estava perdido (RC5-124)
- corrigido — AS Kabasha x DC Motema Pembe (2007-10-03): o jogo remarcado é de 3/10/2007 ("[Oct 3, in Lukala, closed doors]", na coluna da esquerda, entre as duas linhas do jogo); estava com a data de 12/08 (RC5-124)
- decidido fora de campo — AS Kabasha AS Vita Club (2007-05-13): awarded 0-3; originally 2-1, Kabasha fielded ineligible player Ikuku Ajiribonda
- não jogado — AS Kabasha DC Motema Pembe (2007-08-12): DCMP were late for the match in Aug 12 due to a delay with their flight; Kabasha refused to play on Aug 13
- não jogado — AS Kabasha DC Motema Pembe (2007-10-03): remarcado para 3/10/2007, em Lukala, com portões fechados; de novo não jogado

### 2007/08

- corrigido — AS Maniema Union x AS New Soger (2007-12-23): a nota da página estava como autores dos gols
- corrigido — AS New Soger x AS Maniema Union (2008-01-06): a nota da página estava como autores dos gols
- não jogado — AS Maniema Union AS New Soger (2007-12-23): stade Lumumba, Kindu; match cancelled; both clubs progress to second stage (qualifying round)
- decidido fora de campo — AS Veti Club AS Momekano (2008-01-06): stade Lumumba, Matadi
- não jogado — AS New Soger AS Maniema Union (2008-01-06): stade de la Kenya, Lubumbashi; match cancelled; both clubs progress to second stage (qualifying round)
- decidido fora de campo — AS Maniema Union AS New Soger (2008-04-13): awarded 0-3; originally 1-0, Maniema fielded ineligible player Kalume Banga
- decidido fora de campo — AS Veti Club AS Maniema Union (2008-06-15): awarded 3-0; originally 0-1, Maniema fielded suspended player
- decidido fora de campo — AS New Soger AS Maniema Union (2008-08-06): awarded 3-0, Maniema dns
- decidido fora de campo — TP Mazembe AS Maniema Union (2008-08-12): awarded 3-0, Maniema suspended
- decidido fora de campo — DC Motema Pembe AS Maniema Union (2008-08-24): awarded 3-0, Maniema suspended
- decidido fora de campo — SC Cilu DC Motema Pembe (2008-09-21): awarded 0-3; abandoned at 0-1 in 38' due to crowd trouble
- decidido fora de campo — AS Maniema Union AS Veti Club (2008-09-28): awarded 3-0; Veti dns because no flight was available

### 2008/09

- decidido fora de campo — AC Nkoy Bilombe OC Muungano (2009-01-26): Muungano disqualified due to colour clash
- decidido fora de campo — US Tshinkunku RC Saint-Clément (2009-02-08): awarded 0-3, originally 1-0
- decidido fora de campo — SM Sanga Balende AS Inter Forces (2009-02-08)
- decidido fora de campo — DC Virunga AC Nkoy Bilombe (2009-06-10): awarded 3-0, originally 0-2
- decidido fora de campo — DC Virunga AS Vita Club (2009-06-16): awarded 0-3; abandoned at 1-1 in injury time due to pitch invasion
- decidido fora de campo — DC Virunga AC Nkoy Bilombe (2009-06-20): awarded 3-0; Nkoy dns

### 2010

- não jogado — AS Bantous AS Saint-Luc (2010-01-27)
- não jogado — AS Saint-Luc FC Saint-Eloi Lupopo (2010-01-30)
- não jogado — JS Likasi AS Saint-Luc (2010-01-31)
- não jogado — FC Saint-Eloi Lupopo AS Saint-Luc (2010-02-02)
- não jogado — AS Saint-Luc AS Bantous (2010-02-04)
- não jogado — AS Saint-Luc JS Likasi (2010-02-07)
- não jogado — TS Malekesa TP CIOD (2010-01-24)
- não jogado — TP CIOD DC Virunga (2010-01-27)
- não jogado — OC Muungano TP CIOD (2010-01-30)
- não jogado — TP CIOD TS Malekesa (2010-01-31)
- não jogado — DC Virunga TP CIOD (2010-02-02)
- não jogado — TP CIOD OC Muungano (2010-02-04)
- abandonado/suspenso, sem valer — AS Kabasha AS Nika (2010-02-06): abandoned at 0-1 due to rain
- decidido fora de campo — AS Kabasha AS Nika (2010-02-07): awarded 0-3, Kabasha dns; jogo repetido (o primeiro foi suspenso)
- decidido fora de campo — AS Nika AS Vita Club (2010-04-09): awarded 0-3, originally 0-0; Nika used ineligible player
- decidido fora de campo — AS Nika TS Malekesa (2010-04-18): awarded 3-0, originally 0-0; Malekesa used ineligible players
- decidido fora de campo — AS Vita Club TS Malekesa (2010-05-23): awarded 3-0; abandoned at 3-0 in 87', Malekesa walked off
- decidido fora de campo — TC Elima TS Malekesa (2010-05-27): awarded 3-0, Malekesa suspended

### 2011

- tabela publicada x jogos — zaire2011:102: OC Bukavu Dawa tabela [4, 0, 3, 1, 3, 4] jogos [4, 1, 1, 2, 3, 4] — a Wikipédia traz [6, 3, 1, 2, 9, 4]
- decidido fora de campo — Racing Club Kinshasa TC Elima (2011-04-16): awarded 0-3; originally 1-0, RCK fielded ineligible player
- decidido fora de campo — TC Elima CS Don Bosco (2011-05-01): awarded 3-0; originally 0-1, Don Bosco fielded ineligible player
- decidido fora de campo — TS Malekesa DC Motema Pembe (2011-05-02): awarded 0-3; abandoned at 1-2 in 88'
- decidido fora de campo — TS Malekesa FC Saint-Eloi Lupopo (2011-07-06): awarded 0-3; abandoned at 0-2 in 85'
- decidido fora de campo — DC Motema Pembe TS Malekesa (2011-09-22): awarded 3-0, Malekesa suspended due to no show on Sep 14
- decidido fora de campo — AS Vita Club TS Malekesa (2011-09-14): awarded 3-0, Malekesa dns
- decidido fora de campo — Racing Club Kinshasa TS Malekesa (2011-09-24): awarded 3-0, Malekesa suspended due to no show on Sep 14
- decidido fora de campo — FC Saint-Eloi Lupopo AS Vita Club (2011-10-12): awarded 0-2; abandoned at 0-0 in 52' due to crowd trouble after penalty award to V. Club

### 2012

- decidido fora de campo — AS Saint-Luc FC Saint-Eloi Lupopo (2012-02-15): awarded 0-3
- decidido fora de campo — CS Makiso DC Motema Pembe (2012-03-14): awarded 0-3
- decidido fora de campo — TC Elima AS Vita Club (2012-04-29): awarded 0-3
- decidido fora de campo — CS Makiso AC Nkoy Bilombe (2012-04-01): awarded 3-0
- decidido fora de campo — SM Sanga Balende AC Nkoy Bilombe (2012-06-09): awarded 3-0; Nkoy dns
- decidido fora de campo — AS Vita Club AC Nkoy Bilombe (s/d): awarded 3-0; Nkoy suspended for no show Jun 9
- decidido fora de campo — OC Muungano CS Makiso (2012-06-09): awarded 3-0; Makiso dns
- decidido fora de campo — TC Elima AC Nkoy Bilombe (s/d): awarded 3-0; Nkoy suspended for no show Jun 9
- decidido fora de campo — DC Virunga DC Motema Pembe (2012-07-08): awarded 0-3; abandoned at 0-1 in 27'
- decidido fora de campo — TP Mazembe CS Makiso (2012-07-08): awarded 3-0; Makiso suspended for no show Jun 9
- decidido fora de campo — AC Nkoy Bilombe US Tshinkunku (2012-07-12): awarded 3-0; Tshinkunku dns
- decidido fora de campo — CS Makiso TP Molunge (2012-07-15): awarded 0-3; Makiso suspended for no show Jun 9
- decidido fora de campo — US Tshinkunku DC Motema Pembe (2012-07-15): awarded 0-3; Tshinkunku suspended for no show Jul 12}
- decidido fora de campo — DC Virunga US Tshinkunku (2012-08-05): awarded 3-0; Tshinkunku suspended for no show Jul 12}
- decidido fora de campo — TP Mazembe AS Saint-Luc (s/d): awarded 3-0
- decidido fora de campo — FC Saint-Eloi Lupopo TP Mazembe (2012-11-10): awarded 0-3, Lupopo showed with 5 players
- decidido fora de campo — US Tshinkunku AS Vita Club (2012-08-19): awarded 0-3; Tshinkunku forfeited
- decidido fora de campo — FC Saint-Eloi Lupopo AC Nkoy Bilombe (2012-09-13): awarded 3-0; Nkoy dns
- decidido fora de campo — TP Mazembe AS Vita Club (2012-11-18): awarded 3-0; AS V. Club dns
- decidido fora de campo — DC Virunga AS Vita Club (2012-09-16): awarded 0-3; abandoned at 0-1
- decidido fora de campo — AS Vutuka SM Sanga Balende (2012-09-23): awarded 0-3; abandoned at 0-2 in 81'
- decidido fora de campo — AC Nkoy Bilombe TC Elima (2012-09-23): awarded 0-3; Nkoy suspended for no show Sep 13
- decidido fora de campo — OC Muungano AS Vita Club (2012-09-30): awarded 0-3; abandoned at 0-1 in 62'
- decidido fora de campo — US Tshinkunku AC Nkoy Bilombe (2012-09-30): awarded 3-0; Nkoy suspended for no show Sep 13
- decidido fora de campo — CS Makiso US Tshinkunku (2012-10-08): awarded 3-0
- decidido fora de campo — DC Motema Pembe AC Nkoy Bilombe (2012-10-09): awarded 3-0
- decidido fora de campo — OC Muungano AS Vutuka (2012-10-14): awarded 3-0
- decidido fora de campo — AS Saint-Luc AC Nkoy Bilombe (2012-10-21): awarded 3-0
- decidido fora de campo — TP Molunge AS Vutuka (2012-10-21): awarded 3-0
- decidido fora de campo — US Tshinkunku OC Muungano (2012-10-21): awarded 0-3
- decidido fora de campo — DC Motema Pembe US Tshinkunku (2012-10-02): awarded 3-0
- decidido fora de campo — DC Virunga AS Vutuka (2012-10-08): awarded 3-0
- decidido fora de campo — CS Makiso AS Saint-Luc (2012-10-14): awarded 3-0
- decidido fora de campo — TP Mazembe AC Nkoy Bilombe (2012-10-17): awarded 3-0
- não jogado — AS Vita Club AS Vutuka (s/d)
- não jogado — DC Motema Pembe TC Elima (s/d)
- não jogado — FC Saint-Eloi Lupopo AS Saint-Luc (s/d)
- não jogado — OC Muungano AC Nkoy Bilombe (s/d)
- não jogado — SM Sanga Balende CS Makiso (s/d)
- não jogado — TP Molunge DC Virunga (s/d)
- não jogado — US Tshinkunku TP Mazembe (s/d)
- não jogado — AS Vutuka DC Motema Pembe (s/d)
- não jogado — CS Makiso AS Vita Club (s/d)
- não jogado — DC Virunga AS Saint-Luc (s/d)
- não jogado — AC Nkoy Bilombe SM Sanga Balende (s/d)
- não jogado — TC Elima TP Mazembe (s/d)
- não jogado — TP Molunge OC Muungano (s/d)
- não jogado — US Tshinkunku FC Saint-Eloi Lupopo (s/d)
- não jogado — AS Vita Club TC Elima (s/d)
- não jogado — AS Vutuka AC Nkoy Bilombe (s/d)
- não jogado — CS Makiso FC Saint-Eloi Lupopo (s/d)
- não jogado — OC Muungano DC Motema Pembe (s/d)
- não jogado — SM Sanga Balende DC Virunga (s/d)
- não jogado — TP Mazembe TP Molunge (s/d)
- não jogado — US Tshinkunku AS Saint-Luc (s/d)

### 2013

- O TC Elima perdeu no tribunal os 13 jogos ("had all 13 matches awarded 0-3 losses against them"); um deles foi derrota dada aos dois (TP Molunge x TC Elima). As linhas do OC Muungano e do DC Virunga não fecham com os jogos contra o Elima (a página não diz o motivo).
- tabela publicada x jogos — zaire2013:24: OC Muungano tabela [13, 3, 3, 7, 9, 17] jogos [13, 4, 3, 6, 12, 14] — a Wikipédia traz [13, 4, 3, 6, 12, 13]
- tabela publicada x jogos — zaire2013:24: TP Molunge tabela [13, 3, 0, 10, 11, 31] jogos [11, 3, 0, 8, 11, 25] — a Wikipédia traz [13, 4, 1, 8, 16, 27]
- tabela publicada x jogos — zaire2013:24: DC Virunga tabela [13, 2, 2, 9, 9, 29] jogos [12, 2, 2, 8, 9, 26] — a Wikipédia traz [13, 2, 3, 8, 10, 28]
- tabela publicada x jogos — zaire2013:24: TC Elima tabela [13, 0, 0, 13, 0, 39] jogos [12, 0, 0, 12, 0, 36] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- corrigido — None x None (None): nota sobre resultados dados lida como jogo ("TC Elima had all 13 matches awarded 0-3 losses against them")
- corrigido — TP Molunge x TC Elima (2013-03-31): "awarded 0-3 against both, originally 2-2": derrota para os dois (o leitor tinha lido vitória do TC Elima)
- corrigido — None x None (None): nota sobre resultados dados lida como jogo ("TC Elima had all 13 matches awarded 0-3 losses against them")
- decidido fora de campo — DC Motema Pembe TP Molunge (2013-03-20): awarded 3-0, originally 0-0; Molunge fielded ineligible player Dongo Karim
- decidido fora de campo — TC Elima AS Vita Club (2013-03-21): awarded 0-3; originally 0-1
- decidido fora de campo — AS Vita Club TP Molunge (2013-03-23): awarded 3-0, originally 2-0; Molunge fielded ineligible player Dongo Karim
- decidido fora de campo — TC Elima DC Motema Pembe (2013-03-23): awarded 0-3; originally 1-1
- decidido fora de campo — TP Molunge TC Elima (2013-03-31): derrota dada aos dois; 2-2 em campo
- decidido fora de campo — Rojolu SC TC Elima (2013-04-07): awarded 3-0; originally 2-0
- decidido fora de campo — US Tshinkunku FC Saint-Eloi Lupopo (2013-04-07): awarded 0-3; originally 1-1
- decidido fora de campo — TP Molunge DC Virunga (2013-04-10): awarded 0-3 against both; originally 2-2
- decidido fora de campo — TP Molunge CS Don Bosco (2013-04-14): awarded 0-3, originally 1-1; Molunge fielded ineligible player Dongo Karim
- decidido fora de campo — TC Elima CS Makiso (2013-04-18): awarded 0-3; originally 1-1
- decidido fora de campo — DC Virunga FC Saint-Eloi Lupopo (2013-04-21): awarded 0-3; abandoned at 0-2 in 78'
- decidido fora de campo — CS Don Bosco TC Elima (2013-04-25): awarded 3-0; originally 2-1
- decidido fora de campo — TC Elima US Tshinkunku (2013-04-30): awarded 0-3; originally 1-0
- decidido fora de campo — AS Dauphin Noir TP Molunge (2013-06-22): awarded 3-0 (inferred)
- decidido fora de campo — DC Virunga TC Elima (2013-05-04): awarded 3-0; originally 1-1
- abandonado/suspenso, sem valer — AS Vita Club US Tshinkunku (2013-05-05): abandoned at 0-0 in 53' due to bad weather
- decidido fora de campo — FC Saint-Eloi Lupopo TC Elima (2013-05-14): awarded 3-0; originally 1-0
- decidido fora de campo — TC Elima SM Sanga Balende (2013-05-19): awarded 0-3; originally 0-2
- decidido fora de campo — CS Don Bosco DC Virunga (2013-05-22): awarded 3-0, Virunga did not show
- decidido fora de campo — FC Saint-Eloi Lupopo OC Muungano (2013-05-26): awarded 0-3 loss to both clubs; abandoned after Muungano walked off after a home fan attempted to strangle their 'keeper
- decidido fora de campo — CS Makiso US Tshinkunku (2013-06-16): awarded 0-3 (inferred)
- decidido fora de campo — OC Muungano TC Elima (2013-05-06): awarded 3-0; originally 2-0
- decidido fora de campo — DC Motema Pembe US Tshinkunku (2013-05-30): awarded 3-0, Tshinkunku suspended
- decidido fora de campo — TC Elima AS Dauphin Noir (2013-06-05): awarded 0-3; originally 0-0
- decidido fora de campo — DC Virunga DC Motema Pembe (s/d): awarded 0-3, Virunga suspended
- decidido fora de campo — TP Molunge US Tshinkunku (s/d): awarded 3-0, Tshinkunku suspended
- decidido fora de campo — Rojolu SC US Tshinkunku (2013-05-28): awarded 3-0, Tshinkunku dns
- decidido fora de campo — CS Don Bosco CS Makiso (2013-06-09): awarded 3-0, Makiso dns
- decidido fora de campo — TC Elima TP Mazembe (2013-06-26): awarded 0-3; originally 0-0
- decidido fora de campo — DC Virunga AS Vita Club (s/d): awarded 0-3, Virunga suspended

### 2013/14

- linha lida como jogo e descartada (clube não reconhecido): zaire2014:141 «Apr 15) and had both awarded x losses against them»
- decidido fora de campo — AS Dauphin Noir FC MK Etanchéité (2014-04-07): awarded 3-0; MK Etanchéité dns
- decidido fora de campo — AS Nika AS Dauphin Noir (2014-02-22): awarded 0-3; originally 1-0, Nika fielded suspended player
- decidido fora de campo — CS Don Bosco FC MK Etanchéité (2014-04-15): awarded 3-0, MK Etanchéité suspended
- decidido fora de campo — AS Nika CS Don Bosco (2014-03-18): awarded 0-3; abandoned at 0-1 in 20' due to crowd trouble
- decidido fora de campo — FC Saint-Eloi Lupopo CS Makiso (2014-04-05): awarded 3-0, Makiso dns
- decidido fora de campo — TP Mazembe FC MK Etanchéité (2014-04-12): awarded 3-0, MK Etanchéité suspended
- decidido fora de campo — DC Motema Pembe SM Sanga Balende (2013-11-17): awarded 0-3; abandoned at 0-0 in 85' due to missiles being thrown
- decidido fora de campo — AS Vita Club DC Motema Pembe (2014-02-23): awarded 3-0; abandoned at 1-0 due to crowd trouble

### 2014/15

- decidido fora de campo — Lubumbashi Sport AC Capaco (2014-10-04): awarded 3-0, forfait Capaco
- decidido fora de campo — CS Don Bosco AS Dauphin Noir (2014-10-05): awarded 3-0, forfait Dauphin Noir
- decidido fora de campo — FC Saint-Eloi Lupopo AS Dauphin Noir (2014-10-17): awarded 3-0, forfait Dauphin Noir
- decidido fora de campo — TP Mazembe AC Capaco (2014-12-17): awarded 3-0, forfait Capaco
- decidido fora de campo — Lubumbashi Sport AS Dauphin Noir (2014-10-19): awarded 3-0, forfait Dauphin Noir
- decidido fora de campo — AC Capaco SM Sanga Balende (2014-11-07): awarded 0-3, forfait Capaco
- decidido fora de campo — AS Dauphin Noir OC Muungano (2014-11-09): awarded 0-3, forfait Dauphin Noir
- decidido fora de campo — AS Dauphin Noir AC Capaco (2014-11-16): awarded 3-0, forfait Capaco
- decidido fora de campo — CS Don Bosco AC Capaco (2014-11-23): awarded 3-0, forfait Capaco
- decidido fora de campo — US Tshinkunku AC Capaco (2014-11-30): awarded 3-0, forfait Capaco
- abandonado/suspenso, sem valer — FC Saint-Eloi Lupopo CS Don Bosco (2014-12-20): abandoned at 0-0 in 13' due to heavy rain
- decidido fora de campo — AC Capaco FC Saint-Eloi Lupopo (2014-12-07): awarded 0-3, forfait Capaco
- decidido fora de campo — AC Capaco AS Bantous (2014-12-14): awarded 0-3, forfait Capaco
- decidido fora de campo — Shark XI TC Elima (2014-10-04): awarded 3-0, forfait Elima
- decidido fora de campo — TC Elima CS Makiso (2014-12-14): awarded 3-0, forfait Makiso
- decidido fora de campo — Shark XI AS Nika (2014-12-04): awarded 3-0, forfait Nika
- decidido fora de campo — DC Motema Pembe JS Groupe Bazano (2015-03-11): awarded 0-3; abandoned at 0-2 at half-time
- decidido fora de campo — SM Sanga Balende AS Vita Club (2015-05-10): awarded 0-3; abandoned at 3-3 in injury time due to crowd trouble following goal by V.Club
- decidido fora de campo — DC Motema Pembe SM Sanga Balende (2015-04-12): awarded 0-3; abandoned at 0-1 in 85' due to crowd trouble

### 2015/16

- tabela publicada x jogos — zaire2016:34: OC Muungano tabela [14, 8, 2, 4, 23, 12] jogos [14, 8, 2, 4, 22, 12] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — zaire2016:34: AC Nkoy Bilombe tabela [13, 4, 3, 6, 6, 15] jogos [13, 4, 3, 6, 6, 14] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — zaire2016:34: CS Eldorado tabela [13, 3, 5, 5, 13, 14] jogos [12, 3, 5, 4, 13, 11] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — zaire2016:34: AS Nika tabela [12, 3, 3, 6, 9, 17] jogos [11, 3, 3, 5, 9, 14] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — zaire2016:424: US Tshinkunku tabela [17, 4, 2, 11, 6, 27] jogos [17, 4, 3, 10, 6, 27] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — zaire2016:424: AS Bantous tabela [17, 1, 5, 11, 6, 26] jogos [17, 1, 4, 12, 6, 26] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- provável jogo da diferença: OC Muungano 3-0 AC Nkoy Bilombe (2015-09-20, zaire2016:52); com 4-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- decidido fora de campo — AS Dauphin Noir AC Capaco (2015-09-20): awarded 3-0, originally 1-2
- decidido fora de campo — CS Makiso US Socozaki (2015-09-20): awarded 0-3, originally 2-2
- decidido fora de campo — OC Muungano 4-0 AC Nkoy Bilombe (2015-09-20): possibly awarded 3-0
- decidido fora de campo — AS Nika CS Eldorado (2015-09-20): awarded 0-3 against both, originally 1-0
- decidido fora de campo — AC Nkoy Bilombe CS Makiso (2015-09-27): awarded 3-0, Makiso dns
- decidido fora de campo — US Socozaki AS Dauphin Noir (2015-09-29): awarded 0-3, originally 1-1; Socozaki fielded four ineligible players
- decidido fora de campo — CS Makiso OC Muungano (2015-10-04): awarded 0-3, Makiso dns
- decidido fora de campo — CS Eldorado CS Makiso (2015-10-10): awarded 3-0, Makiso dns
- decidido fora de campo — AS Nika AS Dauphin Noir (2015-11-14): awarded 0-3; abandoned at 1-1 due to crowd trouble
- decidido fora de campo — US Socozaki AC Nkoy Bilombe (2015-12-26): awarded 3-0, forfait Nkoy
- decidido fora de campo — CS Eldorado AC Nkoy Bilombe (2015-12-20): awarded 3-0, Nkoy dns
- decidido fora de campo — Racing Club Kinshasa AS Vutuka (2015-09-19): awarded 3-0, originally 2-0
- decidido fora de campo — AS Vutuka AS Vita Club (2015-09-27): awarded 0-3; originally 1-1, Vutuka used ineligible player
- abandonado/suspenso, sem valer — Shark XI AS Vita Club (2015-10-03): abandoned at 0-0 in 87' due to crowd trouble
- decidido fora de campo — AS Vutuka Racing Club Kinshasa (2015-12-06): awarded 0-3, originally 0-0
- W.O./pontos para o visitante — AS Vutuka Rojolu SC (2016-01-12): lt
- decidido fora de campo — TC Elima AS Vita Club (2016-02-21): awarded 0-3, abandoned at 0-2 in 52' when Elima had only 6 players left
- decidido fora de campo — CS Don Bosco US Tshinkunku (2015-09-20): awarded 3-0, Tshinkunku dns
- decidido fora de campo — US Tshinkunku SM Sanga Balende (2015-10-11): awarded 0-3; abandoned at 0-1 in 86' due to crowd trouble
- W.O./pontos para o mandante — CS Don Bosco JS Groupe Bazano (2015-10-30): bt
- decidido fora de campo — TP Mazembe AS Bantous (2015-11-22): awarded 3-0, AS Bantous forfeited
- decidido fora de campo — AS Bantous FC Saint-Eloi Lupopo (2015-12-06): awarded 0-3
- decidido fora de campo — FC Saint-Eloi Lupopo US Tshinkunku (2015-12-10): awarded 3-0, Tshinkunku dns
- W.O./pontos para o mandante — Lubumbashi Sport AS Bantous (s/d): bt; possibly awarded
- decidido fora de campo — US Tshinkunku Lubumbashi Sport (2015-12-13): awarded 0-3, forfait Tshinkunku
- decidido fora de campo — JS Groupe Bazano AS Bantous (2015-12-16): awarded 3-0, forfait Bantous
- decidido fora de campo — SM Sanga Balende US Tshinkunku (2015-12-17): awarded 3-0, forfait Tshinkunku
- abandonado/suspenso, sem valer — Lubumbashi Sport CS Don Bosco (2015-12-24): abandoned at 0-0 due to heavy rain
- abandonado/suspenso, sem valer — AS Bantous US Tshinkunku (2015-12-27): abandoned at 0-0 at half-time due to heavy rain
- abandonado/suspenso, sem valer — FC Saint-Eloi Lupopo JS Groupe Bazano (2016-01-23): abandoned at 0-0 in 18' due to heavy rain
- decidido fora de campo — CS Don Bosco AS Bantous (2016-01-28): awarded 3-0, Bantous dns
- decidido fora de campo — OC Muungano DC Motema Pembe (2016-03-05): awarded 0-3; originally 2-0; Muungano fielded doubly registered player (Kabengele Ndikumana)
- decidido fora de campo — DC Motema Pembe AS Dauphin Noir (2016-03-10): awarded 0-3; originally 0-0, DCMP hooligans attacked assistant referee
- decidido fora de campo — TP Mazembe DC Motema Pembe (2016-05-01): awarded 3-0; originally 0-0; DCMP fielded a suspended player (Mukoko Amale)
- decidido fora de campo — DC Motema Pembe SM Sanga Balende (2016-03-31): awarded 0-3; originally 2-2; DCMP fielded suspended player (Blaise Lelo Mbele)
- decidido fora de campo — AS Dauphin Noir SM Sanga Balende (2016-04-14): awarded 0-3; originally 1-0; Dauphin Noir fielded ineligible player
- abandonado/suspenso, sem valer — DC Motema Pembe OC Muungano (2016-05-07): abandoned at 0-0 in 6' due to heavy rain
- decidido fora de campo — DC Motema Pembe TP Mazembe (2016-06-22): awarded 0-3; abandoned at 1-3 in 90' due to crowd trouble
- decidido fora de campo — FC Saint-Eloi Lupopo AS Vita Club (2016-06-01): awarded 0-3; originally 1-0; Lupopo fielded a player under false identity
- decidido fora de campo — TP Mazembe OC Muungano (2016-06-25): awarded 3-0; Muungano suspended due to to incidents in round 12
- decidido fora de campo — OC Muungano SM Sanga Balende (2016-06-12): awarded 0-3; abandoned at 0-0 in 15' when Muungano fans attacked referee
- decidido fora de campo — FC Saint-Eloi Lupopo OC Muungano (2016-06-28): awarded 3-0; Muungano dns
- decidido fora de campo — OC Muungano AS Vita Club (2016-06-19): awarded 0-3; Muungano suspended due to incidents round 12

### 2016/17

- decidido fora de campo — AS Nika AS Dauphin Noir (2016-09-27): awarded 0-3; originally 1-2; annulled
- decidido fora de campo — OC Muungano CS Makiso (2016-09-29): awarded 3-0, Makiso dns
- decidido fora de campo — OC Bukavu Dawa AC Capaco (2016-09-29): awarded 3-0, Capaco dns; annulled
- decidido fora de campo — AC Capaco OC Muungano (2016-10-01): awarded 0-3; originally 0-1; Capaco failed to pay fees; annulled
- decidido fora de campo — DC Virunga AS Nika (2016-10-02): awarded 3-0, Nika dns; annulled]
- decidido fora de campo — CS Makiso AS Dauphin Noir (2016-10-03): awarded 0-3; originally 1-2; Makiso failed to pay fees
- decidido fora de campo — AS Dauphin Noir AC Capaco (2016-10-08): awarded 3-0; originally 2-1; Capaco failed to pay fees; annulled
- decidido fora de campo — CS Makiso AS Nika (2016-10-09): awarded 0-3 against both; Nika dns; Makiso failed to pay fees; annulled
- anulado — AC Capaco 1-1 CS Makiso (2016-10-16): annulled
- decidido fora de campo — OC Bukavu Dawa AS Nika (2016-10-16): awarded 3-0, Nika dns; annulled
- decidido fora de campo — CS Makiso AC Nkoy Bilombe (2016-10-23): awarded 3-0, Nkoy Bilombe dns
- decidido fora de campo — AC Capaco AS Nika (2016-10-23): awarded 3-0, Nika dns; annulled
- decidido fora de campo — AC Nkoy Bilombe AC Capaco (2016-10-30): awarded 3-0, Capaco dns; annulled
- decidido fora de campo — AS Nika OC Muungano (2016-10-30): awarded 0-3, Nika dns; annulled
- decidido fora de campo — AC Capaco DC Virunga (2016-11-06): awarded 0-3, Capaco dns; annulled
- decidido fora de campo — AC Nkoy Bilombe AS Nika (2016-11-06): awarded 3-0, Nika dns; annulled
- anulado — OC Muungano 1-0 AC Capaco (2016-11-20): annulled
- não jogado — AS Nika DC Virunga (2016-11-20)
- decidido fora de campo — AC Capaco AS Dauphin Noir (2016-11-27): awarded 0-3, Capaco dns; annulled
- não jogado — CS Makiso AS Nika (2016-11-28)
- não jogado — CS Makiso AC Capaco (2016-12-04)
- não jogado — AS Nika OC Bukavu Dawa (2016-12-04)
- não jogado — AS Nika AC Capaco (2017-02-22)
- decidido fora de campo — CS Makiso DC Virunga (2017-02-16): awarded 3-0, Virunga dns
- não jogado — AC Capaco AC Nkoy Bilombe (2017-02-16)
- não jogado — OC Muungano AS Nika (2017-02-16)
- não jogado — DC Virunga AC Capaco (2017-02-27)
- não jogado — AS Nika AC Nkoy Bilombe (2017-02-27)
- decidido fora de campo — AC Nkoy Bilombe DC Virunga (2017-02-26): awarded 3-0, Virunga dns
- não jogado — AS Dauphin Noir AS Nika (2017-03-02)
- não jogado — AC Capaco OC Bukavu Dawa (2017-03-02)
- decidido fora de campo — AS Veti Club Racing Club Kinshasa (2016-11-06): awarded 0-3; Veti had changed venue of the match to Nsanda without notifying league
- decidido fora de campo — AS Dragons FC Renaissance du Congo (2016-11-10): awarded 0-3; abandoned at 0-1 in 87' due to crowd trouble
- decidido fora de campo — AS Ndombe FC Renaissance du Congo (2016-11-23): in Kinshasa; awarded 0-3, originally 0-0
- decidido fora de campo — AS Ndombe Rojolu SC (2017-03-01): awarded 3-0, Rojolu dns
- decidido fora de campo — FC Saint-Eloi Lupopo SM Sanga Balende (2016-10-01): awarded 0-3; abandoned at 0-1 at half-time after attack on Sanga Balende players
- decidido fora de campo — AS Simba TP Mazembe (2016-11-02): in Lubumbashi; awarded 0-3; originally 2-1, Simba fielded three ineligible players: Mujanayi Fabembi, Mpambani Makiadi and Mwanza Muzoyi
- decidido fora de campo — TP Mazembe AS Simba (2016-12-09): awarded 3-0; abandoned at 1-0 in 4' after Simba were left with 6 players (having started the match with 7)
- decidido fora de campo — AS Simba JS Groupe Bazano (2017-03-09): awarded 3-0, Bazano suspended following no show Mar 1
- decidido fora de campo — FC Océan Pacifique JS Groupe Bazano (2017-03-01): awarded 3-0, Bazano dns
- decidido fora de campo — AC Dibumba JS Groupe Bazano (2017-03-05): awarded 3-0, Bazano suspended following no show Mar 1
- abandonado/suspenso, sem valer — AS Vita Club FC Renaissance du Congo (2017-04-23): abandoned at 1-1 in 72' due to rain
- decidido fora de campo — DC Motema Pembe FC Renaissance du Congo (2017-05-08): awarded 3-0; Renaissance "fans" had stolen three of the four corner flags; Renaissance appealed the ruling
- decidido fora de campo — FC Renaissance du Congo OC Muungano (2017-06-29): awarded 0-3
- decidido fora de campo — FC Renaissance du Congo AS Vita Club (2017-06-23): awarded 0-3; originally 1-2, Renaissance punished for fan violence
- decidido fora de campo — CS Don Bosco FC Renaissance du Congo (2017-06-29): awarded 3-0
- decidido fora de campo — FC Renaissance du Congo DC Motema Pembe (2017-06-29): awarded 0-3

### 2017/18

- ogol: 50 jogos casados (edição 125366 do ogol, 132 jogos)
- tabela publicada x jogos — zaire2018:709: SM Sanga Balende tabela [22, 15, 4, 3, 42, 7] jogos [21, 14, 4, 3, 39, 7] — a Wikipédia traz [18, 8, 5, 5, 21, 14]
- tabela publicada x jogos — zaire2018:709: AS Maniema Union tabela [22, 10, 3, 9, 28, 25] jogos [21, 10, 3, 8, 28, 22] — a Wikipédia traz [14, 7, 5, 2, 24, 12]
- data diferente no ogol — AS Dauphin Noir x JS Groupe Bazano: RSSSF 2018-03-24, ogol 2018-03-17; fica a da RSSSF
- data diferente no ogol — CS Don Bosco x AS Dragons: RSSSF 2018-03-25, ogol 2018-03-17; fica a da RSSSF
- data diferente no ogol — FC Mont Bleu x DC Motema Pembe: RSSSF 2018-03-25, ogol 2018-03-17; fica a da RSSSF
- data diferente no ogol — JS Groupe Bazano x FC Saint-Eloi Lupopo: RSSSF 2018-04-01, ogol 2018-03-24; fica a da RSSSF
- data diferente no ogol — AS Dragons x SM Sanga Balende: RSSSF 2018-04-02, ogol 2018-03-24; fica a da RSSSF
- data diferente no ogol — TP Mazembe x CS Don Bosco: RSSSF 2018-04-02, ogol 2018-03-24; fica a da RSSSF
- data diferente no ogol — AS Vita Club x FC Mont Bleu: RSSSF 2018-04-02, ogol 2018-03-24; fica a da RSSSF
- data diferente no ogol — CS Don Bosco x FC Saint-Eloi Lupopo: RSSSF 2018-03-22, ogol 2018-03-31; fica a da RSSSF
- data diferente no ogol — DC Motema Pembe x JS Groupe Bazano: RSSSF 2018-04-10, ogol 2018-03-31; fica a da RSSSF
- data diferente no ogol — CS Don Bosco x AS Maniema Union: RSSSF 2018-04-15, ogol 2018-04-21; fica a da RSSSF
- data diferente no ogol — AS Dauphin Noir x SM Sanga Balende: RSSSF 2018-05-04, ogol 2018-05-12; fica a da RSSSF
- data diferente no ogol — FC Mont Bleu x AS Maniema Union: RSSSF 2018-05-16, ogol 2018-05-12; fica a da RSSSF
- data diferente no ogol — AC Rangers x FC Saint-Eloi Lupopo: RSSSF 2018-05-26, ogol 2018-05-19; fica a da RSSSF
- data diferente no ogol — JS Groupe Bazano x AS Dauphin Noir: RSSSF 2018-06-07, ogol 2018-06-02; fica a da RSSSF
- data diferente no ogol — FC Saint-Eloi Lupopo x JS Groupe Bazano: RSSSF 2018-05-30, ogol 2018-06-09; fica a da RSSSF
- data diferente no ogol — AS Vita Club x AS Dauphin Noir: RSSSF 2018-06-23, ogol 2018-06-16; fica a da RSSSF
- data diferente no ogol — TP Mazembe x SM Sanga Balende: RSSSF 2018-06-23, ogol 2018-06-16; fica a da RSSSF
- data diferente no ogol — AS Dragons x AS Maniema Union: RSSSF 2018-06-24, ogol 2018-06-16; fica a da RSSSF
- data diferente no ogol — JS Groupe Bazano x DC Motema Pembe: RSSSF 2018-06-24, ogol 2018-06-16; fica a da RSSSF
- data diferente no ogol — CS Don Bosco x SM Sanga Balende: RSSSF 2018-06-20, ogol 2018-06-30; fica a da RSSSF
- data diferente no ogol — TP Mazembe x FC Mont Bleu: RSSSF 2018-06-20, ogol 2018-06-30; fica a da RSSSF
- data diferente no ogol — AS Dragons x AS Dauphin Noir: RSSSF 2018-06-20, ogol 2018-06-30; fica a da RSSSF
- data diferente no ogol — FC Saint-Eloi Lupopo x AS Maniema Union: RSSSF 2018-06-21, ogol 2018-06-30; fica a da RSSSF
- data diferente no ogol — DC Motema Pembe x FC Saint-Eloi Lupopo: RSSSF 2018-07-12, ogol 2018-07-21; fica a da RSSSF
- decidido fora de campo — AS Dauphin Noir OC Muungano (2017-12-17): awarded 3-0; abandoned at 0-0 in 84' after Muungano players attacked referee who had awarded a penalty to Dauphin Noir
- decidido fora de campo — OC Muungano DC Virunga (2017-12-22): awarded 0-3; Muungano suspended because of incidents in round 5 against Dauphin Noir
- decidido fora de campo — FC Renaissance du Congo FC MK Etanchéité (2017-11-12): awarded 0-3; originally 1-0, Renaissance fielded ineligible players
- não jogado — Shark XI FC Nord Sport (2017-11-15): awarded 0-3
- decidido fora de campo — AC Rangers FC Renaissance du Congo (2017-11-22): awarded 3-0; originally 0-2, Renaissance fielded 3 ineligible players
- não jogado — AS Dragons Shark XI (2017-11-23): awarded 3-0
- decidido fora de campo — FC Renaissance du Congo TP Molunge (2017-11-18): awarded 0-3; originally 2-0, Renaissance fielded ineligible players
- não jogado — Shark XI FC MK Etanchéité (2017-11-26): awarded 0-3
- não jogado — AC Rangers Shark XI (2017-12-02): awarded 3-0
- não jogado — Shark XI TP Molunge (2017-12-05): awarded 0-3
- não jogado — AS Vita Club Shark XI (2017-12-17): awarded 3-0
- não jogado — Shark XI DC Motema Pembe (2017-12-21): awarded 0-3
- não jogado — Shark XI FC Renaissance du Congo (2017-12-30): awarded 0-3
- não jogado — Racing Club Kinshasa Shark XI (2018-01-09): awarded 3-0
- decidido fora de campo — TP Molunge FC Renaissance du Congo (2018-01-28): awarded 3-0, Renaissance dns
- decidido fora de campo — AS Dragons FC MK Etanchéité (2018-02-03): awarded 3-0, MK Etanchéité suspended
- decidido fora de campo — FC Renaissance du Congo AS Vita Club (2018-02-04): awarded 0-3, Renaissance suspended
- decidido fora de campo — DC Motema Pembe FC Renaissance du Congo (2018-02-09): awarded 3-0, Renaissance suspended
- decidido fora de campo — TP Molunge FC MK Etanchéité (2018-01-21): awarded 3-0, MK Etanchéité dns
- decidido fora de campo — DC Motema Pembe FC MK Etanchéité (2018-03-10): awarded 3-0, MK Etanchéité suspended
- decidido fora de campo — TP Mazembe FC Saint-Eloi Lupopo (2018-02-11): awarded 3-0; abandoned at 1-0 in 79' due to pitch invasion by Lupopo supporters
- decidido fora de campo — AS Maniema Union AS Dauphin Noir (2018-05-08): awarded 3-0, Dauphin Noir dns
- abandonado/suspenso, sem valer — AS Dauphin Noir AS Vita Club (2018-04-11): abandoned at 0-4 at half-time due to heavy rain
- abandonado/suspenso, sem valer — SM Sanga Balende TP Mazembe (2018-04-12): abandoned at 0-0 at half-time due to heavy rain
- decidido fora de campo — FC Mont Bleu AC Rangers (2018-05-13): awarded 3-0, Rangers dns
- decidido fora de campo — AS Maniema Union SM Sanga Balende (2018-04-30): awarded 0-3; abandoned at 0-1 in 90+2' due to pitch invasion
- decidido fora de campo — CS Don Bosco AS Dauphin Noir (2018-04-07): awarded 3-0, Dauphin Noir dns
- decidido fora de campo — FC Mont Bleu AS Dauphin Noir (2018-07-14): awarded 3-0, Dauphin Noir dns
- decidido fora de campo — AS Maniema Union AC Rangers (2018-06-07): awarded 3-0, Rangers dns
- decidido fora de campo — FC Mont Bleu AS Dragons (2018-06-10): awarded 3-0, Dragons dns
- não jogado — SM Sanga Balende AS Maniema Union (2018-07-14): awarded 3-0, Maniema dns
- decidido fora de campo — SM Sanga Balende FC Mont Bleu (2018-06-01): awarded 3-0; Mont Bleu dns as there were no flights from Kinshasa to Mbuji-Mayi
- decidido fora de campo — AS Maniema Union JS Groupe Bazano (2018-06-16): awarded 3-0, Bazano dns
- decidido fora de campo — AS Maniema Union FC Mont Bleu (2018-07-11): awarded 3-0, Mont Bleu dns

### 2018/19

- ogol: 238 jogos casados (edição 135654 do ogol, 240 jogos)
- placar diferente no ogol — TP Mazembe x DC Motema Pembe (2019-02-17): RSSSF 4-1, ogol 2-0; fica o da RSSSF
- W.O./pontos para o mandante — FC Mont Bleu AC Rangers (2019-01-04): bt; possibly awarded
- decidido fora de campo — FC Renaissance du Congo AS Vita Club (2018-12-08): awarded 0-3, Renaissance dns
- decidido fora de campo — AS Maniema Union AS Dragons (2018-09-23): awarded 3-0, Dragons dns
- decidido fora de campo — DC Motema Pembe OC Muungano (2018-09-28): awarded 3-0, Muungano dns
- decidido fora de campo — OC Muungano SM Sanga Balende (2018-10-05): awarded 0-3; originally 1-0, Muungano used ineligible players
- decidido fora de campo — AC Rangers OC Muungano (2018-11-21): awarded 3-0, Muungano dns
- decidido fora de campo — TP Mazembe JS Groupe Bazano (2018-11-11): awarded 3-0; originally 0-1, Bazano fielded ineligible player
- decidido fora de campo — OC Muungano AS Dragons (s/d): awarded 3-0
- decidido fora de campo — FC Renaissance du Congo FC Mont Bleu (2018-10-14): awarded 0-3, Renaissance dns
- decidido fora de campo — Lubumbashi Sport AS Dragons (2019-01-26): awarded 3-0, Dragons forfeited
- decidido fora de campo — TP Mazembe AC Rangers (2019-01-26): awarded 3-0; abandoned at 0-0 in 19' when Rangers were left with 6 players due to injury, having started the match with 7
- decidido fora de campo — OC Muungano AS Dauphin Noir (2019-01-27): awarded 0-3
- decidido fora de campo — OC Muungano AC Rangers (2019-03-03): awarded 0-3
- decidido fora de campo — JS Groupe Bazano OC Muungano (2019-02-03): awarded 3-0
- decidido fora de campo — OC Muungano FC Saint-Eloi Lupopo (2019-02-20): awarded 0-3
- decidido fora de campo — OC Muungano FC Mont Bleu (2019-02-14): awarded 0-3, Muungano dns
- decidido fora de campo — AS Vita Club AS Maniema Union (2019-02-28): awarded 3-0, Maniema dns
- decidido fora de campo — AS Maniema Union OC Muungano (2019-05-02): awarded 3-0
- decidido fora de campo — SM Sanga Balende OC Muungano (2019-04-10): awarded 3-0
- decidido fora de campo — FC Mont Bleu AS Dragons (2019-05-12): awarded 3-0, Dragons forfeited
- decidido fora de campo — OC Muungano DC Motema Pembe (2019-03-03): awarded 0-3
- decidido fora de campo — AS Maniema Union AS Dauphin Noir (2019-03-06): awarded 3-0, Dauphin Noir dns
- decidido fora de campo — TP Mazembe OC Muungano (2019-04-14): awarded 3-0
- decidido fora de campo — OC Muungano AS Vita Club (2019-04-03): awarded 0-3
- decidido fora de campo — AS Dragons OC Muungano (2019-04-06): awarded 3-0
- decidido fora de campo — AS Maniema Union FC Renaissance du Congo (2019-05-28): awarded 0-3, Maniema forfeited
- decidido fora de campo — Lubumbashi Sport OC Muungano (2019-04-06): awarded 3-0
- decidido fora de campo — FC Mont Bleu FC Renaissance du Congo (2019-05-31): awarded 3-0, Renaissance showed with 5 players
- decidido fora de campo — CS Don Bosco OC Muungano (2019-04-07): awarded 3-0
- decidido fora de campo — OC Muungano AS Nyuki (2019-04-14): awarded 0-3
- decidido fora de campo — AS Maniema Union AC Rangers (2019-05-01): awarded 3-0, Rangers dns
- decidido fora de campo — SM Sanga Balende AS Dauphin Noir (2019-05-28): awarded 3-0, Dauphin Noir dns
- decidido fora de campo — FC Renaissance du Congo OC Muungano (2019-05-28): awarded 3-0

### 2019/20

- abandonado em 13/05/2020 (Covid-19); a tabela de 16/03 é a final e o TP Mazembe foi declarado campeão
- ogol: 173 jogos casados (edição 159105 do ogol, 176 jogos)
- decidido fora de campo — AS Dauphin Noir AS Nyuki (2019-09-28): awarded 3-0, originally 1-2
- decidido fora de campo — FC Renaissance du Congo SM Sanga Balende (2019-09-02): awarded 0-3; originally 1-1
- decidido fora de campo — DC Motema Pembe OC Bukavu Dawa (2019-10-17): awarded 3-0, Bukavu Dawa dns
- decidido fora de campo — FC Saint-Eloi Lupopo FC Renaissance du Congo (2019-11-03): awarded 0-3, originally 1-0
- decidido fora de campo — AS Nyuki CS Don Bosco (2019-09-12): awarded 0-3, originally 1-1
- decidido fora de campo — OC Bukavu Dawa AS Maniema Union (2019-11-06): awarded 0-3, originally 0-0
- decidido fora de campo — OC Bukavu Dawa FC Saint-Eloi Lupopo (2019-09-12): awarded 0-3, originally 1-1
- decidido fora de campo — OC Bukavu Dawa AC Rangers (2019-09-15): awarded 0-3, originally 0-0
- decidido fora de campo — TP Mazembe AS Nyuki (2019-09-22): awarded 3-0, Nyuki dns
- decidido fora de campo — FC Saint-Eloi Lupopo SM Sanga Balende (2019-12-06): awarded 3-0, originally 1-1
- decidido fora de campo — FC Renaissance du Congo TP Mazembe (2019-12-21): awarded 0-3, originally 1-1
- decidido fora de campo — SM Sanga Balende AS Nyuki (2019-10-20): awarded 3-0, Nyuki dns
- decidido fora de campo — OC Bukavu Dawa Racing Club Kinshasa (2019-10-30): awarded 0-3, originally 1-1
- decidido fora de campo — AS Nyuki FC Saint-Eloi Lupopo (2019-09-08): awarded 0-3, originally 2-2
- decidido fora de campo — FC Renaissance du Congo DC Motema Pembe (2019-11-20): awarded 0-3, originally 1-1
- não jogado — JS Groupe Bazano AS Nyuki (2020-03-15): not played
- decidido fora de campo — OC Bukavu Dawa AS Nyuki (2020-01-30): awarded 3-0, originally 2-3
- decidido fora de campo — AS Maniema Union AS Dauphin Noir (2020-01-26): awarded 3-0, Dauphin Noir forfeited
- decidido fora de campo — AS Maniema Union AS Nyuki (2020-02-03): awarded 3-0, Nyuki forfeited
- decidido fora de campo — AS Nyuki SM Sanga Balende (2020-03-12): awarded 3-0, Sanga Balende dns

### 2020/21

- O CAS anulou em 8/10/2021 os três resultados dados contra o AS Vita Club (3-0 para os adversários): vale o placar de campo, e a classificação é a tabela final depois da decisão (o Vita campeão, invicto).
- ogol: 239 jogos casados (edição 159621 do ogol, 240 jogos)
- tabela zaire2021:455 fora da conferência: tabela de 30/06/2021, antes de o CAS anular os três resultados dados contra o AS Vita Club (8/10/2021)
- tabela zaire2021:507 fora da conferência: tabela publicada pela LINAFOOT em junho de 2022, que a RSSSF aponta como errada
- placar diferente no ogol — AS Vita Club x AS Dauphin Noir (2021-04-28): RSSSF 1-0, ogol 0-3; fica o da RSSSF
- placar diferente no ogol — FC Renaissance du Congo x AS Vita Club (2021-05-05): RSSSF 0-2, ogol 3-0; fica o da RSSSF
- placar diferente no ogol — CS Don Bosco x AS Vita Club (2021-05-12): RSSSF 0-1, ogol 3-0; fica o da RSSSF
- abandonado/suspenso, sem valer — Lubumbashi Sport FC Saint-Eloi Lupopo (2020-12-12): abandoned at 0-0 in 30' due to heavy rain
- decidido fora de campo — FC Saint-Eloi Lupopo AS Simba (2021-05-14): awarded 3-0, Simba dns
- decidido fora de campo — TP Mazembe AS Vita Club (2021-05-16): awarded 0-3; originally 3-1, TP Mazembe fielded suspended player
- decidido fora de campo — AS Dauphin Noir TP Mazembe (2021-05-20): awarded 0-3; originally 2-0, Dauphin Noir suspended for failure to play debts
- decidido fora de campo — AS Maniema Union DC Motema Pembe (2021-06-25): awarded 3-0, DCMP showed with 6 players
- decidido fora de campo — AS Dauphin Noir AC Rangers (2021-06-26): awarded 3-0, Rangers forfeited

### 2021/22

- ogol: 190 jogos casados (edição 159626 do ogol, 193 jogos)
- decidido fora de campo — AS Vita Club AS Maniema Union (2021-10-09): awarded 3-0, originally 2-1; Maniema fielded ineligible players
- decidido fora de campo — JS Kinshasa Racing Club Kinshasa (2021-10-26): awarded 0-3; originally 2-0; JSK used ineligible player
- decidido fora de campo — AS Vita Club JS Kinshasa (2021-11-04): awarded 3-0; originally 1-1; JSK used ineligible player
- decidido fora de campo — JS Kinshasa FC Saint-Eloi Lupopo (2021-11-11): awarded 0-3; originally 1-1; JSK used ineligible player
- decidido fora de campo — SM Sanga Balende AS Maniema Union (2021-11-21): awarded 0-3; originally 1-1; home fans attacked the referees after the match
- abandonado/suspenso, sem valer — Lubumbashi Sport AS Vita Club (2021-12-06): abandoned at 0-1 in 44' due to heavy rain
- decidido fora de campo — AC Rangers FC Renaissance du Congo (2021-12-26): awarded 3-0, Renaissance showed with two teams, both insisting to play
- decidido fora de campo — US Panda B52 US Tshinkunku (2022-01-20): awarded 3-0; Tshinkunku dns
- decidido fora de campo — JS Groupe Bazano Etoile du Kivu (2022-02-09): awarded 3-0; abandoned at 1-1 in 94', Etoile walked off
- decidido fora de campo — Lubumbashi Sport Racing Club Kinshasa (2022-05-29): awarded 3-0, RCK forfeited
- decidido fora de campo — AS Maniema Union AC Rangers (2022-06-19): awarded 3-0; abandoned at 0-0 in 5' when Rangers were left with six players, having started the match with seven
- decidido fora de campo — DC Motema Pembe TP Mazembe (2022-06-22): awarded 0-3, DCMP forfeited
- decidido fora de campo — Etoile du Kivu Racing Club Kinshasa (2022-06-28): awarded 3-0, RCK dns
- decidido fora de campo — AS Maniema Union CS Don Bosco (2022-06-29): awarded 3-0, Don Bosco forfeited
- decidido fora de campo — AS Maniema Union DC Motema Pembe (2022-07-02): awarded 3-0, DCMP dns

### 2022/23

- abandonado, sem campeão
- ogol: 82 jogos casados (edição 179118 do ogol, 192 jogos)
- não jogado — AS Maniema Union FC Renaissance du Congo (2022-10-09)
- não jogado — AS Dauphin Noir FC Renaissance du Congo (2022-10-13)
- não jogado — Etoile du Kivu FC Renaissance du Congo (2022-10-16)

### 2023/24

- ogol: 163 jogos casados (edição 179114 do ogol, 238 jogos)
- tabela publicada x jogos — zaire2024:227: DC Motema Pembe tabela [18, 6, 3, 9, 14, 27] jogos [17, 6, 3, 8, 14, 24] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — zaire2024:227: AC Kuya Sport tabela [18, 4, 4, 10, 11, 26] jogos [17, 4, 4, 9, 11, 23] — faltam 1 jogo(s) do clube na fonte dos jogos
- corrigido — None x None (2023-11-05): nota sobre resultados dados lida como jogo
- corrigido — AC Rangers x Les Aigles du Congo (2023-12-04): a nota da página (linhas 379 a 381) estava como autores dos gols
- corrigido — None x None (2024-01-24): nota sobre resultados dados lida como jogo
- placar diferente no ogol — FC Saint-Eloi Lupopo x JS Groupe Bazano (2023-12-03): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — FC Saint-Eloi Lupopo x US Panda B52 (2023-12-14): RSSSF 1-0, ogol 1-6; fica o da RSSSF
- placar diferente no ogol — CS Don Bosco x AS Simba (2023-12-16): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Lubumbashi Sport x FC Saint-Eloi Lupopo (2023-12-17): RSSSF 1-3, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — JS Groupe Bazano x Lubumbashi Sport (2023-12-27): RSSSF 1-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — CS Don Bosco x US Panda B52 (2024-01-04): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- data diferente no ogol — SM Sanga Balende x TP Mazembe: RSSSF 2024-01-13, ogol 2024-01-07; fica a da RSSSF
- placar diferente no ogol — AS Maniema Union x AS Dauphin Noir (2024-01-07): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — TP Mazembe x Blessing FC (2024-01-13): RSSSF 5-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — FC Saint-Eloi Lupopo x AS Maniema Union (2024-05-05): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Blessing FC x US Panda B52 (2024-05-10): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — JS Groupe Bazano x US Tshinkunku (2024-05-18): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- data diferente no ogol — AS Maniema Union x Lubumbashi Sport: RSSSF 2024-05-29, ogol 2024-05-22; fica a da RSSSF
- decidido fora de campo — SM Sanga Balende FC Saint-Eloi Lupopo (2023-08-31): awarded 0-3, Sanga Balende forfeited
- decidido fora de campo — US Tshinkunku Lubumbashi Sport (2023-09-07): awarded 0-3, Tshinkunku forfeited
- decidido fora de campo — SM Sanga Balende CS Don Bosco (2023-09-08): awarded 0-3, Sanga Balende forfeited
- decidido fora de campo — JS Groupe Bazano SM Sanga Balende (2023-09-24): awarded 0-3; originally 1-0
- decidido fora de campo — SM Sanga Balende US Panda B52 (2023-12-27): awarded 3-0, Panda dns
- decidido fora de campo — SM Sanga Balende JS Groupe Bazano (2024-01-13): awarded 3-0, Bazano dns not played
- não jogado — SM Sanga Balende TP Mazembe (2024-01-13)
- não jogado — TP Mazembe FC Saint-Eloi Lupopo (2024-01-13)
- decidido fora de campo — OC Renaissance du Congo AC Rangers (2023-08-24): awarded 3-0, Rangers forfeited
- decidido fora de campo — DC Motema Pembe AC Kuya Sport (2023-08-24): awarded 0-3 against both, both forfeited
- decidido fora de campo — DC Motema Pembe Les Aigles du Congo (2023-09-03): awarded 0-3; originally 1-0, DCMP used ineligible player
- decidido fora de campo — Céleste FC DC Motema Pembe (2023-09-08): awarded 3-0; originally 1-3, DCMP used ineligible player
- decidido fora de campo — AS Maniema Union AC Rangers (2023-09-10): awarded 3-0, Rangers forfeited
- decidido fora de campo — OC Renaissance du Congo DC Motema Pembe (2023-09-17): awarded 3-0; originally 1-1, DCMP used ineligible player
- decidido fora de campo — AS Maniema Union Etoile du Kivu (2023-10-19): awarded 3-0, Etoile du Kivu dns
- decidido fora de campo — AS Dauphin Noir AC Kuya Sport (2023-10-29): awarded 3-0, Kuya forfeited
- decidido fora de campo — Etoile du Kivu AC Rangers (2023-11-12): awarded 3-0, Rangers showed with 6 players
- decidido fora de campo — AC Rangers Les Aigles du Congo (2023-12-04): awarded 0-3; abandoned at 1-2 in 87'; match initially stopped by referee after 87' due to error in time keeping; after some minutes he wanted to restart the match for the remaining time but Rangers refused to continue
- decidido fora de campo — Etoile du Kivu AC Kuya Sport (2023-12-30): awarded 3-0, Kuya dns
- decidido fora de campo — AS Maniema Union AC Kuya Sport (2024-01-04): awarded 3-0, Kuya dns
- decidido fora de campo — AS Maniema Union Céleste FC (2024-01-10): awarded 3-0, Céleste dns
- decidido fora de campo — AS Dauphin Noir OC Renaissance du Congo (2024-01-17): awarded 3-0, Renaissance dns
- decidido fora de campo — DC Motema Pembe AS Vita Club (2024-01-24): awarded 0-3; abandoned at 0-0 in 42' due to crowd trouble
- decidido fora de campo — AS Dauphin Noir TP Mazembe (2024-03-10): awarded 0-3, originally 0-0
- decidido fora de campo — AS Dauphin Noir Les Aigles du Congo (2024-03-14): awarded 0-3, originally 1-0
- decidido fora de campo — AS Vita Club AS Dauphin Noir (2024-03-17): awarded 3-0, originally 4-1
- decidido fora de campo — Lubumbashi Sport TP Mazembe (2024-05-04): awarded 0-3, originally 0-0; Lubumbashi fielded ineligible player
- decidido fora de campo — TP Mazembe FC Saint-Eloi Lupopo (2024-05-22): awarded 3-0, originally 1-0
- decidido fora de campo — FC Saint-Eloi Lupopo AS Dauphin Noir (2024-05-12): awarded 3-0, Dauphin Noir dns
- decidido fora de campo — AS Maniema Union Lubumbashi Sport (2024-05-29): awarded 3-0, Lubumbashi dns
- decidido fora de campo — Etoile du Kivu AC Rangers (2024-05-21): awarded 0-3, Etoile dns

### 2024/25

- tabela publicada x jogos — zaire2025:379: AS Vita Club tabela [21, 7, 8, 6, 25, 18] jogos [20, 7, 8, 5, 25, 17] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — zaire2025:379: AF Anges Verts tabela [21, 7, 8, 6, 21, 21] jogos [20, 6, 8, 6, 20, 21] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- decidido fora de campo — AS Simba SM Sanga Balende (2024-10-05): awarded 3-0, Sanga Balende forfeited
- decidido fora de campo — Lubumbashi Sport JS Groupe Bazano (2024-10-06): awarded 3-0, Bazano forfeited
- decidido fora de campo — FC Tanganyika TP Mazembe (2024-10-15): awarded 0-3; originally 0-0
- decidido fora de campo — JS Groupe Bazano AS Simba (2024-10-15): awarded 3-0, Simba forfeited
- decidido fora de campo — FC Tanganyika CS Don Bosco (2024-12-01): awarded 3-0, Don Bosco forfeited
- decidido fora de campo — AS Simba FC Saint-Eloi Lupopo (2024-11-13): awarded 0-3; abandoned at 0-1 in 59' due to crowd trouble
- abandonado/suspenso, sem valer — TP Mazembe SM Sanga Balende (2024-11-20): abandoned at 0-0 in 32' due to rain
- decidido fora de campo — FC Tanganyika SM Sanga Balende (2025-03-05): awarded 3-0, Sanga Balende forfeited
- decidido fora de campo — SM Sanga Balende JS Groupe Bazano (2025-02-15): awarded 3-0, Bazano forfeited
- decidido fora de campo — FC Saint-Eloi Lupopo FC Tanganyika (2025-04-05): awarded 3-0, Tanganyika forfeited
- decidido fora de campo — SM Sanga Balende TP Mazembe (2025-04-13): awarded 3-0, Mazembe forfeited
- decidido fora de campo — FC Tanganyika US Tshinkunku (2025-03-30): awarded 3-0, Tshinkunku forfeited
- decidido fora de campo — AS Malole US Panda B52 (2025-04-01): awarded 3-0, Panda forfeited
- decidido fora de campo — SM Sanga Balende CS Don Bosco (2025-04-03): awarded 3-0, Don Bosco forfeited
- decidido fora de campo — AS Maniema Union OC Renaissance du Congo (2024-11-10): awarded 3-0, Renaissance forfeited
- não jogado — AS Maniema Union Etoile du Kivu (2024-12-28): cancelled
- não jogado — AS Maniema Union OC Bukavu Dawa (2024-12-22): cancelled
- decidido fora de campo — AS Maniema Union FC New Jak (2025-02-15): awarded 3-0, New Jak forfeited
- não jogado — OC Bukavu Dawa AS Vita Club (2025-02-16)
- não jogado — AC Rangers AS Dauphin Noir (2025-02-16)
- abandonado/suspenso, sem valer — AS Vita Club 0-1 AF Anges Verts (2025-02-23): result temporarily suspended due to incidents caused by Vita supporters
- não jogado — Etoile du Kivu Céleste FC (2025-02-23)
- não jogado — AS Dauphin Noir OC Bukavu Dawa (2025-02-23)
- não jogado — AF Anges Verts AS Dauphin Noir (2025-02-28)
- não jogado — AC Kuya Sport Etoile du Kivu (2025-02-28)
- não jogado — OC Bukavu Dawa OC Renaissance du Congo (2025-02-28)
- não jogado — AS Dauphin Noir FC New Jak (2025-03-06)
- não jogado — DC Motema Pembe OC Bukavu Dawa (2025-03-06)
- não jogado — Etoile du Kivu AC Rangers (2025-03-06)
- abandonado/suspenso, sem valer — Les Aigles du Congo AS Vita Club (2025-03-09): abandoned at 1-0 in 53' due to floodlight failure
- não jogado — OC Bukavu Dawa Etoile du Kivu (2025-03-19)
- não jogado — AS Maniema Union AS Dauphin Noir (2025-03-19)
- não jogado — AS Dauphin Noir Les Aigles du Congo (2025-04-06)
- não jogado — Céleste FC OC Bukavu Dawa (2025-04-06)
- não jogado — Etoile du Kivu AF Anges Verts (2025-04-06)
- não jogado — AS Vita Club AS Dauphin Noir (2025-04-13)
- não jogado — OC Bukavu Dawa AC Kuya Sport (2025-04-13)
- não jogado — FC New Jak Etoile du Kivu (2025-04-13)
- não jogado — Etoile du Kivu AS Maniema Union (2025-04-09)
- não jogado — AC Rangers OC Bukavu Dawa (2025-04-09)
- não jogado — AS Dauphin Noir OC Renaissance du Congo (2025-03-26)
- não jogado — Les Aigles du Congo Etoile du Kivu (2025-03-26)
- não jogado — DC Motema Pembe AS Dauphin Noir (2025-03-27)
- não jogado — Etoile du Kivu AS Vita Club (2025-03-27)
- não jogado — OC Bukavu Dawa AF Anges Verts (2025-03-27)
- decidido fora de campo — AS Maniema Union AC Rangers (2025-03-30): awarded 3-0, Rangers forfeited
- não jogado — AS Dauphin Noir Etoile du Kivu (2025-03-30)
- não jogado — FC New Jak OC Bukavu Dawa (2025-03-30)
- não jogado — Etoile du Kivu OC Renaissance du Congo (2025-04-13)
- não jogado — OC Bukavu Dawa AS Maniema Union (2025-04-13)
- não jogado — Céleste FC AS Dauphin Noir (2025-04-13)
- decidido fora de campo — AS Maniema Union AF Anges Verts (2025-04-06): awarded 3-0, Anges Verts forfeited
- não jogado — AS Dauphin Noir AC Kuya Sport (2025-04-13)
- não jogado — Les Aigles du Congo OC Bukavu Dawa (2025-04-13)
- não jogado — DC Motema Pembe Etoile du Kivu (2025-04-13)
- decidido fora de campo — Les Aigles du Congo AS Vita Club (2025-04-23): awarded 3-0; abandoned at 1-0 in 19' due to crowd trouble
- decidido fora de campo — AS Maniema Union TP Mazembe (2025-05-04): awarded 3-0; originally 0-1, Mazembe fielded ineligible player (Patrick Mwaungulu)
- decidido fora de campo — Les Aigles du Congo TP Mazembe (2025-04-30): awarded 3-0; originally 3-1, Mazembe fielded ineligible player (Patrick Mwaungulu)
- decidido fora de campo — CS Don Bosco AF Anges Verts (2025-06-03): awarded 3-0; Anges Verts dns
- decidido fora de campo — FC Tanganyika SM Sanga Balende (2025-06-21): awarded 3-0, Sanga Balende forfeited
- decidido fora de campo — DC Motema Pembe AS Simba (2025-06-21): awarded 3-0, Simba forfeited
- decidido fora de campo — AS Maniema Union DC Motema Pembe (2025-06-24): awarded 3-0; abandoned at 2-0 in 64' due to crowd trouble by DCMP "fans"
- decidido fora de campo — CS Don Bosco SM Sanga Balende (2025-06-24): awarded 3-0, Sanga Balende forfeited

### 2025/26

- ogol: 396 jogos casados (edição 216418 do ogol, 493 jogos)
- tabela publicada x jogos — zaire2026:32: TP Mazembe tabela [30, 23, 4, 3, 57, 12] jogos [29, 23, 4, 2, 57, 9] — a Wikipédia traz [27, 20, 4, 3, 50, 11]
- tabela publicada x jogos — zaire2026:32: FC Saint-Eloi Lupopo tabela [30, 19, 6, 5, 55, 27] jogos [29, 19, 6, 4, 55, 24] — a Wikipédia traz [27, 19, 6, 2, 52, 15]
- placar diferente no ogol — AS Malole x CS Manika (2025-11-29): RSSSF 0-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Blessing FC x AS Simba (2025-12-04): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Lubumbashi Sport x AS Simba (2025-12-14): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Dauphin Noir x FC Renaissance du Congo (2025-12-22): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Blessing FC x CS Manika (2025-12-31): RSSSF 0-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — FC Renaissance du Congo x FC New Jak (2026-01-03): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Lubumbashi Sport x AS Malole (2026-01-26): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Dauphin Noir x FC MK Etanchéité (2026-02-11): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- data diferente no ogol — TP Mazembe x US Panda B52: RSSSF 2026-03-11, ogol 2026-03-03; fica a da RSSSF
- data diferente no ogol — FC Tanganyika x JS Groupe Bazano: RSSSF 2026-03-15, ogol 2026-03-07; fica a da RSSSF
- placar diferente no ogol — AF Anges Verts x AC Rangers (2026-03-22): RSSSF 4-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Céleste FC x Etoile du Kivu (2026-03-29): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Lubumbashi Sport x US Panda B52 (2026-03-30): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Lubumbashi Sport x FC Tanganyika (2026-04-02): RSSSF 3-2, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — FC New Jak x OC Bukavu Dawa (2026-04-14): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- data diferente no ogol — FC New Jak x OC Bukavu Dawa: RSSSF 2026-04-14, ogol 2026-04-05; fica a da RSSSF
- data diferente no ogol — FC Renaissance du Congo x AS Dauphin Noir: RSSSF 2026-04-09, ogol 2026-04-05; fica a da RSSSF
- placar diferente no ogol — FC Saint-Eloi Lupopo x AS Malole (2026-04-06): RSSSF 4-3, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — FC Tanganyika x AS Saint-Luc (2026-04-11): RSSSF 2-2, ogol 0-0; fica o da RSSSF
- data diferente no ogol — FC Tanganyika x AS Saint-Luc: RSSSF 2026-04-11, ogol 2026-04-07; fica a da RSSSF
- decidido fora de campo — US Tshinkunku AS Malole (2025-10-22): awarded 0-3, Tshinkunku forfeited
- abandonado/suspenso, sem valer — FC Tshisekedi Kasalu SM Sanga Balende (2025-10-23): abandoned at 1-1 at half-time due to insufficient light
- decidido fora de campo — CS Manika FC Saint-Eloi Lupopo (2025-10-30): awarded 3-0; originally 0-1, Lupopo fielded ineligible player (Dramane Kambou)
- decidido fora de campo — TP Mazembe SM Sanga Balende (2025-11-07): awarded 3-0, Sanga Balende dns
- decidido fora de campo — US Tshinkunku FC Tanganyika (2025-11-15): awarded 3-0, Tanganyika had requested postponement, which initially had been granted; however, later the match was awarded to Tshinkunku
- decidido fora de campo — FC Tanganyika Blessing FC (2025-12-08): awarded 3-0; originally 0-0, Blessing fielded suspended player
- decidido fora de campo — AS Simba JS Groupe Bazano (2025-12-10): awarded 3-0, Bazano dns
- decidido fora de campo — CS Don Bosco US Tshinkunku (2025-12-31): awarded 3-0, Tshinkunku dns
- decidido fora de campo — FC Tanganyika US Panda B52 (2026-01-19): awarded 3-0, Panda forfeited
- decidido fora de campo — AS Simba FC Tanganyika (2026-02-19): awarded 0-3; originally 2-2, match was stopped for 10 minutes due to crowd trouble
- decidido fora de campo — AS Saint-Luc AS New Soger (2026-03-01): awarded 0-3; originally 1-0, Saint-Luc fielded two ineligible players
- decidido fora de campo — TP Mazembe FC Saint-Eloi Lupopo (2026-03-08): awarded 0-3 loss against both; abandoned at 0-0 at half-time due to crowd trouble
- abandonado/suspenso, sem valer — AS Saint-Luc CS Manika (2026-03-22): abandoned at 0-0 at half-time due to heavy rain
- abandonado/suspenso, sem valer — FC Saint-Eloi Lupopo CS Manika (2026-03-26): abandoned at 0-0 in 58' due to heavy rain
- decidido fora de campo — AS Malole Blessing FC (2026-04-15): awarded 3-0, Blessing forfeited
- decidido fora de campo — AS New Soger TP Mazembe (2026-04-15): awarded 0-3, New Soger showed with 5 players
- decidido fora de campo — CS Don Bosco FC Saint-Eloi Lupopo (2026-04-15): awarded 3-0, Lupopo forfeited
- decidido fora de campo — AF Anges Verts OC Bukavu Dawa (2025-10-22): awarded 3-0, Bukavu Dawa forfeited
- decidido fora de campo — Les Aigles du Congo FC MK Etanchéité (2025-10-22): awarded 3-0; originally 1-2, MK Etanchéité fielded suspended player
- não jogado — AC Rangers AS Martin Pêcheur (2025-10-23): annulled; Martin Pêcheur forfeited
- decidido fora de campo — AS Vita Club Etoile du Kivu (2025-10-23): awarded 3-0; originally 3-0
- decidido fora de campo — Céleste FC FC Renaissance du Congo (2025-10-23): awarded 3-0, FC Renaissance forfeited
- abandonado/suspenso, sem valer — AS Dauphin Noir OC Renaissance du Congo (2025-10-25): abandoned at 1-0 in 61'
- decidido fora de campo — Etoile du Kivu AF Anges Verts (2025-10-26): awarded 0-3; originally 3-2
- decidido fora de campo — OC Bukavu Dawa DC Motema Pembe (2025-10-26): awarded 0-3, Bukavu Dawa forfeited
- não jogado — AS Martin Pêcheur AS Vita Club (2025-10-26): annulled; Martin Pêcheur forfeited
- decidido fora de campo — FC Renaissance du Congo Les Aigles du Congo (2025-10-26): awarded 0-3; originally 1-1, FC Renaissance fielded suspended player
- não jogado — AF Anges Verts AS Martin Pêcheur (2025-10-31): annulled; Martin Pêcheur forfeited
- decidido fora de campo — DC Motema Pembe Etoile du Kivu (2025-10-31): awarded 3-0; originally 4-2
- decidido fora de campo — Etoile du Kivu Céleste FC (2025-11-04): awarded 0-3; originally 0-0
- decidido fora de campo — Etoile du Kivu FC MK Etanchéité (2025-12-15): awarded 3-0, MK Etanchéité dns
- abandonado/suspenso, sem valer — AS Vita Club OC Renaissance du Congo (2025-12-16): abandoned at 0-0 at half-time due to electriticy cut
- abandonado/suspenso, sem valer — Les Aigles du Congo FC Renaissance du Congo (2026-01-14): abandoned at 0-0 in 22' due to heavy rain
- decidido fora de campo — AS Maniema Union OC Renaissance du Congo (2026-02-28): awarded 3-0, OC Renaissance forfeited
- decidido fora de campo — Etoile du Kivu Les Aigles du Congo (2026-03-01): awarded 0-3; originally 2-2
- decidido fora de campo — AS Maniema Union FC New Jak (2026-03-04): awarded 3-0, New Jak forfeited
- decidido fora de campo — Etoile du Kivu FC Renaissance du Congo (2026-03-04): awarded 3-0, FC Renaissance forfeited
- decidido fora de campo — Etoile du Kivu OC Renaissance du Congo (2026-03-07): awarded 3-0, OC Renaissance forfeited
- decidido fora de campo — FC MK Etanchéité FC Renaissance du Congo (2026-03-13): awarded 0-3; originally 1-0
- decidido fora de campo — OC Bukavu Dawa 1-1 FC MK Etanchéité (2026-03-18): awarded 3-0; originally 1-1
- decidido fora de campo — Céleste FC FC MK Etanchéité (2026-03-26): awarded 3-0; originally 1-0
- abandonado/suspenso, sem valer — DC Motema Pembe AS Vita Club (2026-03-29): abandoned at 1-1 in 59' due to unplayable pitch
- decidido fora de campo — AC Rangers FC MK Etanchéité (2026-04-01): awarded 3-0; originally 0-1
- decidido fora de campo — AF Anges Verts FC MK Etanchéité (2026-04-04): awarded 3-0, FC MK Etanchéité excluded
- decidido fora de campo — FC MK Etanchéité Etoile du Kivu (2026-04-12): awarded 0-3, FC MK Etanchéité excluded
- decidido fora de campo — AS Dauphin Noir AC Rangers (2026-04-15): awarded 3-0, Rangers forfeited
- decidido fora de campo — AS Maniema Union FC MK Etanchéité (2026-04-15): awarded 3-0, FC MK Etanchéité excluded
- decidido fora de campo — AS Maniema Union DC Motema Pembe (2026-04-18): awarded 3-0, DC Motema Pembe forfeited
- decidido fora de campo — AS Vita Club Les Aigles du Congo (2026-05-21): in Kinshasa; awarded 0-3; abandoned at 1-1 in 89' due to crowd trouble

