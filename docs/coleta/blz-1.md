# Campeonato Belizenho (liga nacional de Belize) — coleta de dados

Gerado por `python coleta/blz-1/importar.py`. Pacote em `data/coleta/blz-1/pacote/`.

**Edições:** 55, uma por título da liga nacional, como a lista de campeões da RSSSF (`belizechamp.html`, 53 títulos de 1991 ao Opening 2026/27, com o vice), e 2011 e 2020 Clausura, abandonados sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): de 2002/03 a 2004 a BPFL (a liga dissidente, com os clubes da liga nacional); 2021 Apertura e 2022 Clausura o FFB Top League, que substituiu a Premier League; de 2009 em diante o Fall/Opening é "AAAA Apertura" e o Spring/Closing "AAAA Clausura"; o "2006" da BPFL (agosto a dezembro) é "2006/07", como a página. Ficam de fora a liga de Belize City (1919/20 a 1978/79), a Inter-District (1952 a 1979/80), o torneio "A" da federação (2002/03 e 2003/04), as copas, a Super League of Belize (liga não filiada à federação, de 2006 a 2011; D-221 B) e o Clausura 2026/27, em andamento.

**Edições sem jogos (4) e com parte dos jogos (5):** 1991/92 a 1994/95 só o campeão (e o vice); 1991 e 1995/96 a 1997/98 com parte dos jogos.

**Fonte:** RSSSF (`data/coleta/blz-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/blz-1/clubes_blz.py` (Verdes = Real Verdes = Hankook Verdes; Belmopan Bandits = Internacional FC = Belmopan FC; Griga United = Dangriga Jaguars = Grigamandala; San Pedro Sea Hawks = Ambergris Turquoise...; decisões de 24/12/2026: Nizhee Corozal = La Victoria (D-222), Benque Viejo DC United = o Benque Viejo United de 2005/06 e 2006, com o de 2022 em diante à parte (D-223), Freedom Fighters = Toledo Ambassadors, que a RSSSF dá como "possibly" o mesmo (D-224)).

**Pontos:** 3 por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1991 | 3 | 3 (3) | 5 | 4 | 0 / 0 | Nizhee Corozal | lista de campeões da RSSSF (belizechamp.html) |
| 1991/92 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Nizhee Corozal | lista de campeões da RSSSF (belizechamp.html) |
| 1992/93 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Acros | lista de campeões da RSSSF (belizechamp.html) |
| 1993/94 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Nizhee Corozal | lista de campeões da RSSSF (belizechamp.html) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Acros | lista de campeões da RSSSF (belizechamp.html) |
| 1995/96 | 7 | 9 (9) | 25 | 0 | 0 / 0 | Juventus (Belize) | RSSSF (belize96) |
| 1996/97 | 5 | 5 (5) | 9 | 0 | 0 / 0 | Juventus (Belize) | lista de campeões da RSSSF (belizechamp.html) |
| 1997/98 | 6 | 15 (15) | 46 | 17 | 0 / 0 | Juventus (Belize) | lista de campeões da RSSSF (belizechamp.html) |
| 1998/99 | 10 | 104 (104) | 298 | 3 | 1 / 0 | Juventus (Belize) | RSSSF (belize99 + jogos da fase final) |
| 1999/00 | 10 | 122 (122) | 347 | 7 | 1 / 0 | Sagitún | RSSSF (belize00 + jogos da fase final) |
| 2000/01 | 12 | 164 (164) | 487 | 0 | 0 / 1 | Kulture Yabra | RSSSF (belize01 + jogos da fase final) |
| 2001/02 | 10 | 104 (104) | 301 | 0 | 2 / 0 | Kulture Yabra | RSSSF (belize02 + jogos da fase final) |
| 2002/03 | 8 | 70 (70) | 195 | 0 | 1 / 0 | Sagitún | RSSSF (belize03 + jogos da fase final) |
| 2003 | 8 | 68 (68) | 179 | 176 | 1 / 1 | Kulture Yabra | RSSSF (belize04 + jogos da fase final) |
| 2004 | 8 | 62 (62) | 146 | 88 | 1 / 0 | Sagitún | RSSSF (belize04a + jogos da fase final) |
| 2005 | 8 | 70 (70) | 167 | 126 | 1 / 0 | Juventus (Belize) | RSSSF (belize05 + jogos da fase final) |
| 2005/06 | 14 | 107 (107) | 274 | 159 | 1 / 1 | New Site Erei | RSSSF (belize06 + jogos da fase final) |
| 2006 | 10 | 64 (64) | 219 | 185 | 3 / 0 | New Site Erei | RSSSF (belize06a + jogos da fase final) |
| 2006/07 | 6 | 36 (36) | 111 | 100 | 1 / 0 | FC Belize | RSSSF (belize07 + jogos da fase final) |
| 2007 | 12 | 74 (74) | 200 | 200 | 2 / 0 | FC Belize | RSSSF (belize07a + jogos da fase final) |
| 2007/08 | 9 | 86 (86) | 253 | 246 | 2 / 0 | Verdes FC | RSSSF (belize08 + jogos da fase final) |
| 2008 | 10 | 64 (64) | 223 | 176 | 2 / 0 | Ilagulei | RSSSF (belize09 + jogos da fase final) |
| 2009 Clausura | 12 | 74 (74) | 225 | 197 | 2 / 0 | Nizhee Corozal | RSSSF (belize09a + jogos da fase final) |
| 2009 Apertura | 6 | 31 (31) | 68 | 53 | 1 / 0 | Belize Defence Force | RSSSF (belize09a + jogos da fase final) |
| 2010 Clausura | 8 | 64 (63) | 182 | 103 | 1 / 0 | Belize Defence Force | RSSSF (belize2010 + jogos da fase final) |
| 2010 Apertura | 8 | 64 (64) | 198 | 33 | 1 / 0 | Belize Defence Force | RSSSF (belize2010 + jogos da fase final) |
| 2011 Clausura | 4 | 17 (17) | 60 | 29 | 1 / 0 | None | RSSSF (belize2011) |
| 2012 Clausura | 12 | 6 (6) | 14 | 0 | 0 / 0 | Placencia Assassins | RSSSF (belize2012) |
| 2012 Apertura | 12 | 90 (90) | 243 | 3 | 2 / 0 | Belmopan Bandits | RSSSF (belize2012 + jogos da fase final) |
| 2013 Clausura | 8 | 62 (62) | 169 | 25 | 1 / 0 | Police United (Belize) | RSSSF (belize2013 + jogos da fase final) |
| 2013 Apertura | 7 | 48 (48) | 119 | 72 | 1 / 0 | Belmopan Bandits | RSSSF (belize2014 + jogos da fase final) |
| 2014 Clausura | 7 | 48 (48) | 103 | 48 | 1 / 0 | Belmopan Bandits | RSSSF (belize2014 + jogos da fase final) |
| 2014 Apertura | 9 | 50 (50) | 149 | 0 | 2 / 0 | Belmopan Bandits | RSSSF (belize2015 + jogos da fase final) |
| 2015 Clausura | 9 | 50 (50) | 147 | 0 | 2 / 0 | Verdes FC | RSSSF (belize2015 + jogos da fase final) |
| 2015 Apertura | 6 | 36 (36) | 111 | 11 | 1 / 0 | Police United (Belize) | RSSSF (belize2016 + jogos da fase final) |
| 2016 Clausura | 6 | 36 (36) | 100 | 30 | 1 / 0 | Belmopan Bandits | RSSSF (belize2016 + jogos da fase final) |
| 2016 Apertura | 9 | 78 (78) | 288 | 0 | 1 / 0 | Belmopan Bandits | RSSSF (belize2017 + jogos da fase final) |
| 2017 Clausura | 8 | 62 (62) | 190 | 0 | 1 / 0 | Belmopan Bandits | RSSSF (belize2017 + jogos da fase final) |
| 2017 Apertura | 8 | 62 (62) | 230 | 0 | 1 / 0 | Verdes FC | RSSSF (belize2018 + jogos da fase final) |
| 2018 Clausura | 8 | 65 (64) | 215 | 0 | 1 / 0 | Belmopan Bandits | RSSSF (belize2018 + jogos da fase final) |
| 2018 Apertura | 8 | 62 (62) | 228 | 6 | 1 / 0 | Belmopan Bandits | RSSSF (belize2019 + jogos da fase final) |
| 2019 Clausura | 8 | 62 (62) | 171 | 0 | 1 / 0 | San Pedro Pirates | RSSSF (belize2019 + jogos da fase final) |
| 2019 Apertura | 8 | 62 (62) | 216 | 0 | 1 / 0 | Verdes FC | RSSSF (belize2020 + jogos da fase final) |
| 2020 Clausura | 7 | 27 (27) | 81 | 0 | 0 / 0 | None | RSSSF (belize2020) |
| 2021 Apertura | 6 | 30 (30) | 100 | 0 | 1 / 0 | Verdes FC | RSSSF (belize2022) |
| 2022 Clausura | 6 | 30 (30) | 81 | 0 | 1 / 0 | Verdes FC | RSSSF (belize2022) |
| 2022 Apertura | 8 | 62 (62) | 153 | 0 | 1 / 0 | Altitude | RSSSF (belize2023 + jogos da fase final) |
| 2023 Clausura | 8 | 64 (62) | 193 | 0 | 1 / 0 | Verdes FC | RSSSF (belize2023 + jogos da fase final) |
| 2023 Apertura | 8 | 62 (62) | 212 | 0 | 1 / 0 | Altitude | RSSSF (belize2024 + jogos da fase final) |
| 2024 Clausura | 8 | 62 (62) | 193 | 0 | 1 / 0 | Port Layola | RSSSF (belize2024 + jogos da fase final) |
| 2024 Apertura | 6 | 36 (36) | 115 | 0 | 1 / 0 | Port Layola | RSSSF (belize2025 + jogos da fase final) |
| 2025 Clausura | 6 | 36 (36) | 116 | 0 | 1 / 0 | Verdes FC | RSSSF (belize2025 + jogos da fase final) |
| 2025 Apertura | 7 | 48 (48) | 175 | 0 | 1 / 0 | Verdes FC | RSSSF (belize2026 + jogos da fase final) |
| 2026 Clausura | 7 | 48 (48) | 181 | 0 | 1 / 0 | Verdes FC | RSSSF (belize2026 + jogos da fase final) |
| 2026 Apertura | 7 | 48 (47) | 218 | 0 | 1 / 0 | Verdes FC | RSSSF (belize2027 + jogos da fase final) |

## Conferência e correções, edição a edição

### 1991

- a 1ª temporada semiprofissional: a página tem só a semifinal e a final
- o La Victoria (hoje Nizhee Corozal, D-222) é campeão de 1991 (final com o Cemcol Milpros, 15/12/1991) e de 1991/92 (final com o Yabra SC), como a RSSSF (belizechamp e belize91: duas finais, com adversários diferentes); a Wikipédia en (Belize Premier Football League) tem um título só, "1991–92"; ficam as duas edições da RSSSF (BLZ1-009; falta conferir no Amandala de dez/1991 e de 1992)

### 1991/92

- o La Victoria campeão de 1991 e de 1991/92, como a RSSSF; a Wikipédia en conta um título só ("1991–92"): ver 1991 (BLZ1-009)
- só o campeão (lista da RSSSF, belizechamp.html): a RSSSF não tem os jogos desta temporada

### 1992/93

- só o campeão (lista da RSSSF, belizechamp.html): a RSSSF não tem os jogos desta temporada

### 1993/94

- só o campeão e o vice (lista da RSSSF, belizechamp.html): a RSSSF não tem os jogos desta temporada

### 1994/95

- só o campeão e o vice (lista da RSSSF, belizechamp.html): a RSSSF não tem os jogos desta temporada

### 1995/96

- vitória do mandante sem placar conhecido — Juventus (Belize) Acros (s/d)

### 1996/97

- vitória do mandante sem placar conhecido — Juventus (Belize) Nizhee Corozal (s/d)
- vitória do mandante sem placar conhecido — San Pedro Dolphins Juventud Benqueña (s/d)

### 1997/98

- a página tem só os jogos conhecidos do quadrangular e a final ("Championship Decider", melhor de três); a "Belize League Cup 1998", no fim da página, é uma copa e fica de fora

### 1998/99

- o empate sem placar "Southern U. drw Juventud (0-0?)" entra como empate sem placar conhecido ("emp"; a conferência conta o empate sem gols), e a tabela da página fecha com os jogos
- a página avisa que a sua tabela tem erros nos gols ("there is an obvious mistake in the goals against"): fica a tabela calculada pela página ("Overall Table"), que fecha com os jogos
- "La Victoria Dolphins" é o San Pedro Dolphins, que mudou para Corozal; "Midsouth FC" é o Sagitún da 1ª rodada (as notas da página)
- corrigido — Verdes FC x Juventud Benqueña (1998-09-06): pontos dados ao Juventud ("awarded to Juventud; originally 3-2")
- corrigido — San Pedro Dolphins x Acros (1998-09-13): pontos dados ao Acros ("awarded to Acros; originally 2-2")
- corrigido — Southern United (Belize) x Verdes FC (None): W.O. para o Southern United ("Verdes dns due to transport problems")
- corrigido — Juventus (Belize) x Southern United (Belize) (1999-01-10): W.O. para o Juventus ("Juventus won by default")
- W.O./pontos para o visitante — Verdes FC Juventud Benqueña (1998-09-06): awarded to Juventud; originally 3-2 but Verdes fielded ineligible player
- W.O./pontos para o visitante — San Pedro Dolphins Acros (1998-09-13): awarded to Acros; originally 2-2 but La Victoria fielded too many foreigners
- vitória do mandante sem placar conhecido — Griga United Southern United (Belize) (s/d)
- W.O./pontos para o mandante — Juventus (Belize) Acros (s/d): bt (4-1?)
- W.O./pontos para o visitante — Kulture Yabra San Pedro Dolphins (s/d): lt (0-4?)
- empate sem placar conhecido — Southern United (Belize) Juventud Benqueña (s/d): (0-0?)
- W.O./pontos para o visitante — Verdes FC Sagitún (s/d): lt (1-4?)
- vitória do mandante sem placar conhecido — Griga United Belmopan Bandits (s/d)
- W.O./pontos para o mandante — Southern United (Belize) Verdes FC (s/d): Verdes dns due to transport problems
- W.O./pontos para o mandante — Juventus (Belize) Southern United (Belize) (1999-01-10): Juventus won by default

### 1999/00

- o Belmopan Bandits tem dois jogos em 18/11/1999 na página (o adiado da 6ª rodada e o da 7ª): ficam as datas da página
- o quadrangular final ("Playoffs", 10 jogos por clube) dá 3 pontos à vitória no tempo normal, 2 na morte súbita e 1 nos pênaltis (a página); a final teve um 3º jogo ("Playoff [Jun 18]") depois de 2-0 e 0-2
- W.O./pontos para o visitante — Nizhee Corozal San Pedro Dolphins (2000-05-28): awarded to San Pedro; Victoria dns

### 2000/01

- a linha do Sagitún na tabela tem 22 jogos e 12-6-3 (21 jogos): com os 45 pontos, são 13 vitórias, como nos jogos
- tabela publicada x jogos — belize01:14: Sagitún tabela [22, 12, 6, 3, 41, 11] jogos [22, 13, 6, 3, 41, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- decidido fora de campo — Juventud Benqueña Belmopan Bandits (2000-11-19): awarded 0-3, originally 1-0
- decidido fora de campo — Griga United San Pedro Dolphins (s/d): awarded 3-0, Dolphins dns; data entre 07/04/2001 e 08/04/2001 (a página dá só o intervalo)

### 2001/02

- sem ocorrências

### 2002/03

- a BPFL ("BPFL Regent Challenge Champions Cup"), a liga dissidente, com os clubes da liga nacional; o torneio "A" da federação (campeão New Erei FC), no começo da página, fica de fora

### 2003

- a página chama a temporada de "2003/04"; a lista, de "2003"
- Jacintoville United x San Pedro Sea Hawks (o adiado da 1ª rodada) e o returno da 8ª rodada saem os dois em 31/08/2003 na página: ficam as datas da página
- a tabela da fase regular diverge dos jogos em um gol para Sagitún, Verdes e Griga United (nenhum jogo sozinho explica): ficam os jogos
- tabela publicada x jogos — belize04:16: Sagitún tabela [14, 6, 7, 1, 22, 9] jogos [14, 6, 7, 1, 21, 8] — a outra tabela publicada (belize04) fecha com os jogos: o erro é desta tabela
- tabela publicada x jogos — belize04:16: Verdes FC tabela [14, 5, 2, 7, 12, 23] jogos [14, 5, 2, 7, 13, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — belize04:16: Griga United tabela [14, 2, 4, 8, 14, 21] jogos [14, 2, 4, 8, 13, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2004

- os jogos do Hankook Verdes, que saiu da BPFL no meio do torneio, foram anulados ("their record is expunged")
- anulado — Belmopan Bandits 4-1 Verdes FC (2004-03-06): annulled
- anulado — Sagitún 1-1 Verdes FC (2004-03-13): annulled
- anulado — Calcutta Bulls 0-0 Verdes FC (2004-03-21): annulled
- anulado — San Pedro Sea Hawks 0-0 Verdes FC (2004-03-28): annulled
- anulado — Verdes FC 1-0 Griga United (2004-04-04): annulled
- anulado — Verdes FC 1-2 Juventus (Belize) (2004-04-10): annulled
- anulado — Verdes FC 2-5 Kulture Yabra (2004-04-18): annulled
- não jogado — Verdes FC Belmopan Bandits (2004-04-24)

### 2005

- corrigido — Kremandala x Calcutta Bulls (2005-04-17): vitória dada ao Calcutta Bulls ("awarded win to Bulls, originally 2-2"); a tabela da página conta o jogo sem gols
- vitória do visitante sem placar conhecido — Griga United Calcutta Bulls (2005-05-05)
- W.O./pontos para o visitante — Kremandala 2-2 Calcutta Bulls (2005-04-17): awarded win to Bulls, originally 2-2
- W.O./pontos para o mandante — Griga United Kulture Yabra (2005-04-24): awarded to Griga; Yabra dns

### 2005/06

- o Juventus desistiu e os jogos que faltavam foram dados aos adversários, sem gols na tabela
- a linha do FC Belize na tabela tem 12 jogos e 6-5-2 (13 jogos): o 13º é o jogo entre os grupos com o San Pedro Seahawks (0-0)
- um jogo com o adversário em dúvida na página ("San Pedro Seahawks (New Site Erei (?))"): fica o nome que a página dá primeiro, que fecha com as tabelas
- tabela publicada x jogos — belize06:19: FC Belize tabela [12, 6, 5, 2, 21, 10] jogos [13, 6, 5, 2, 21, 10] — sobram 1 jogo(s) do clube na página
- corrigido — Juventus (Belize) x Mango Creek FC (2005-10-10): o Juventus desistiu: pontos ao Mango Creek
- corrigido — New Site Erei x Juventus (Belize) (2005-10-16): o Juventus desistiu: pontos ao New Site Erei
- corrigido — Calcutta Bulls x Juventus (Belize) (2005-10-23): o Juventus desistiu: pontos ao Calcutta Bulls
- corrigido — San Pedro Sea Hawks x Juventus (Belize) (2005-10-30): o Juventus desistiu: pontos ao San Pedro Seahawks
- corrigido — Wagiya x Juventus (Belize) (2005-11-06): o Juventus desistiu: pontos ao Wagiya
- corrigido — Belmopan United x Juventus (Belize) (2005-11-13): o Juventus desistiu: pontos ao Belmopan United
- corrigido — Mango Creek FC x Juventus (Belize) (2005-11-27): o Juventus desistiu: pontos ao Mango Creek
- corrigido — New Site Erei x Juventus (Belize) (2005-12-04): o Juventus desistiu: pontos ao New Site Erei
- W.O./pontos para o visitante — Juventus (Belize) Mango Creek FC (2005-10-10): Juventus withdrew, awarded to Mango Creek
- W.O./pontos para o mandante — New Site Erei Juventus (Belize) (2005-10-16): Juventus withdrew, awarded to New Site Erei
- W.O./pontos para o mandante — Calcutta Bulls Juventus (Belize) (2005-10-23): Juventus withdrew, awarded to Calcutta Bulls
- W.O./pontos para o mandante — San Pedro Sea Hawks Juventus (Belize) (2005-10-30): Juventus withdrew, awarded to San Pedro Seahawks
- W.O./pontos para o mandante — Wagiya Juventus (Belize) (2005-11-06): Juventus withdrew, awarded to Wagiya
- W.O./pontos para o mandante — Belmopan United Juventus (Belize) (2005-11-13): Juventus withdrew, awarded to Belmopan United
- W.O./pontos para o mandante — Mango Creek FC Juventus (Belize) (2005-11-27): Juventus withdrew, awarded to Mango Creek FC
- W.O./pontos para o mandante — New Site Erei Juventus (Belize) (2005-12-04): Juventus withdrew, awarded to New Site Erei

### 2006

- sem ocorrências

### 2006/07

- a lista da RSSSF chama de "2006" (a BPFL de agosto a dezembro de 2006); aqui "2006/07", como a página (belize07), para não repetir o "2006" da National League

### 2007

- W.O./pontos para o visitante — Pickstock Lake Santel's (2007-04-29)

### 2007/08

- decidido fora de campo — San Pedro Dolphins Revolutionary Conquerors (2008-02-10): awarded 3-0, Conquerors dns

### 2008

- sem ocorrências

### 2009 Clausura

- sem ocorrências

### 2009 Apertura

- o Nizhee Corozal desistiu depois de 4 jogos, que foram anulados (a página: "record at withdrawal")
- corrigido — Nizhee Corozal x Verdes FC (2009-09-27): o Nizhee Corozal desistiu e os jogos dele foram anulados ("Verdes walked off at 1-0; result stood; annulled")
- anulado — Nizhee Corozal 1-0 Belize Defence Force (2009-08-30): annulled
- não jogado — Belize Defence Force Nizhee Corozal (2009-10-03): Nizhee withdrew
- anulado — FC Belize 0-2 Nizhee Corozal (2009-09-13): annulled
- anulado — Nizhee Corozal 2-0 Wagiya (2009-09-20): annulled
- anulado — Nizhee Corozal Verdes FC (2009-09-27): Verdes walked off at 1-0; result stood; annulled
- decidido fora de campo — Wagiya Verdes FC (2009-11-08): awarded 0-3, Wagiya forfeited for lack of police security

### 2010 Clausura

- decidido fora de campo — FC Belize Belmopan Blaze (2010-02-13): awarded 0-3; originally 2-1
- não jogado — San Pedro Sea Dogs Georgetown Ibayani (2010-04-28)
- decidido fora de campo — Georgetown Ibayani Shanaiah Corozal (2010-04-03): awarded 3-0; Shanaiah Corozal dns
- vitória do visitante sem placar conhecido — Freedom Fighters Georgetown Ibayani (2010-05-05)
- decidido fora de campo — Belize Defence Force FC Belize (2010-05-16): awarded 3-0; FC Belize walked off at 0-0

### 2010 Apertura

- o vice "Toledo Ambassadors" é o Freedom Fighters (D-224 A): a página diz "possibly new name for Paradise Freedom Fighters" (provável, não certo), e na Wikipédia en o nome redireciona para o Valley Pride Freedom Fighters
- decidido fora de campo — Verdes FC San Pedro Sea Dogs (2010-10-16): awarded 3-0, forfeit Sea Dogs
- decidido fora de campo — Belmopan Blaze San Pedro Sea Dogs (2010-11-27): awarded 3-0
- decidido fora de campo — San Pedro Sea Dogs Verdes FC (2010-12-05): awarded 0-3
- decidido fora de campo — San Pedro Sea Dogs San Felipe Barcelona (2010-12-12): awarded 0-3
- decidido fora de campo — Freedom Fighters San Pedro Sea Dogs (2010-12-19): awarded 3-0
- decidido fora de campo — San Pedro Sea Dogs Griga United (2010-12-23): awarded 0-3

### 2011 Clausura

- campeonato abandonado: a Belize Premier Football League saiu da federação e os jogos que faltavam não foram jogados (a página); sem campeão
- não jogado — FC Belize Belize Defence Force (2011-05-08)

### 2012 Clausura

- a página tem só as tabelas finais das duas zonas e os jogos dos playoffs: a classificação é a das tabelas, com o campeão e o vice da final no topo

### 2012 Apertura

- decidido fora de campo — San Pedro Sea Dogs Juventus (Belize) (2012-12-02): awarded 3-0, Juventus dns

### 2013 Clausura

- decidido fora de campo — Police United (Belize) Placencia Assassins (2013-03-28): awarded 3-0; originally 0-3

### 2013 Apertura

- sem ocorrências

### 2014 Clausura

- sem ocorrências

### 2014 Apertura

- decidido fora de campo — FC Belize Belmopan Bandits (2014-12-13): awarded 0-3, FC Belize dns

### 2015 Clausura

- decidido fora de campo — Police United (Belize) FC Belize (2015-04-08): awarded 3-0, FC Belize dns
- decidido fora de campo — Belmopan Bandits FC Belize (2015-04-11): awarded 3-0

### 2015 Apertura

- o FC Belize foi excluído antes de jogar ("excluded before playing a match"): fica fora da edição
- corrigido — Placencia Assassins x FC Belize (2015-08-23): o FC Belize foi excluído antes de jogar ("excluded before playing a match"): o jogo marcado não conta
- decidido fora de campo — Verdes FC Belmopan Bandits (2015-08-30): awarded 0-3; originally 6-1

### 2016 Clausura

- sem ocorrências

### 2016 Apertura

- decidido fora de campo — FC Belize Belmopan Bandits (2016-10-19): awarded 0-3, FC Belize dns

### 2017 Clausura

- sem ocorrências

### 2017 Apertura

- sem ocorrências

### 2018 Clausura

- a 2ª semifinal Verdes 3-0 BDF foi anulada (erro do árbitro num pênalti) e jogada de novo (0-0); a final que já tinha começado (Verdes 1-1 Belmopan Bandits) foi anulada e a de volta não foi jogada; a final que vale é BDF x Belmopan Bandits (a página: "Final (annulled)" e "Final")
- decidido fora de campo — Belize Defence Force Placencia Assassins (2018-04-01): awarded 3-0, Placencia forfeited
- não jogado — Wagiya San Pedro Pirates (2018-04-18): apparently cancelled due to irrelevance
- anulado — Verdes FC 3-0 Belize Defence Force (2018-04-29): annulled
- anulado — Verdes FC 1-1 Belmopan Bandits (2018-05-06): annulled
- não jogado — Belmopan Bandits Verdes FC (2018-05-12)

### 2018 Apertura

- sem ocorrências

### 2019 Clausura

- Police United 3-2 Wagiya "possibly awarded 3-0" (a página): fica o 3-2, que é o que a tabela conta

### 2019 Apertura

- decidido fora de campo — San Pedro Pirates Freedom Fighters (2019-10-26): awarded 3-0, Valley Pride dns

### 2020 Clausura

- campeonato abandonado (pandemia de covid-19; "no spring season champions declared"): a classificação é a tabela da parada ("Table at abandonment")
- decidido fora de campo — Placencia Assassins Belize Defence Force (2020-01-19): awarded 3-0, originally 2-3

### 2021 Apertura

- o FFB Top League, que substituiu a Premier League em 2021/22 (todos os jogos no estádio Isidoro Beaton, em Belmopan): campeão o 1º da tabela, sem final

### 2022 Clausura

- o FFB Top League (2º torneio de 2021/22): campeão o 1º da tabela, sem final; a tabela das duas temporadas juntas ("Overall Table") fica fora da conferência
- tabela belize2022:227 fora da conferência: tabela das duas temporadas do FFB Top League juntas ("Overall Table", 20 jogos)

### 2022 Apertura

- sem ocorrências

### 2023 Clausura

- decidido fora de campo — Verdes FC Port Layola (2023-01-29): awarded 3-0, Port Layola fielded ineligible player
- decidido fora de campo — San Pedro Pirates Belmopan Bandits (2023-03-18): awarded 3-0, Internacional dns
- abandonado/suspenso, sem valer — Port Layola Verdes FC (2023-03-19): abandoned at 0-0 at half-time due to heavy rain
- não jogado — San Pedro Pirates Verdes FC (2023-04-08): match not played as hosts failed to provide accommodation for all referees

### 2023 Apertura

- sem ocorrências

### 2024 Clausura

- sem ocorrências

### 2024 Apertura

- sem ocorrências

### 2025 Clausura

- sem ocorrências

### 2025 Apertura

- sem ocorrências

### 2026 Clausura

- sem ocorrências

### 2026 Apertura

- o Belmopan FC desistiu antes do torneio ("apparently withdrew"); Benque Viejo United x San Pedro Pirates não foi jogado ("remaining match declared void"): os dois ficam com 11 jogos
- não jogado — Benque Viejo United San Pedro Pirates (2026-08-02)

