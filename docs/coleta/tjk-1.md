# Campeonato Tajique (Higher League / Ligai Olii, 1ª divisão) — coleta de dados

Gerado por `python coleta/tjk-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/tjk-1/pacote/`.

**Edições:** 35. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, as 35 edições da Higher
League desde a independência, da lista de campeões da RSSSF, `tajichamp.html`). Decisões do Guilherme: 1995 com o Pamir
Dushanbe campeão (1º da tabela, como a lista da RSSSF e a Wikipédia; a página da temporada marca o Sitora, 3º); 2022 e
2023 com a fase regular e os grupos do título e do rebaixamento na mesma edição (campeão = 1º do grupo do título), pelo
`parte2.py`; 2000 (o Umed fora de concurso no lugar do Saddam Sarband), 2009 e 2013 (os resultados do Spitamen e do
Pandzhsher anulados) pela tabela final da RSSSF, com os jogos anulados fora e nota. Campeão: a lista da RSSSF; o vice,
da tabela. Títulos: Istiqlol 15, Regar-TadAZ 7, Vakhsh Bokhtar 3, Varzob Dushanbe 3, Pamir Dushanbe 2, Sitora Dushanbe 2, Ravshan Kulob 2, Dinamo Dushanbe 1.

**Fora do pacote:** o campeonato da RSS Tajique (1937 e de 1948 a 1991: uma liga regional, sem os clubes que jogavam as
divisões soviéticas), a copa, a supercopa, a copa da federação (FFT Cup), a copa da liga, a 2ª divisão (Liga Avval /
Pervaya Liga / Ligai Yakum) e a repescagem.

**Fontes:** RSSSF (`data/coleta/tjk-1/rsssf/`, pasta `tablest/`: uma página por temporada; de 1992 a 1996 só a tabela;
de 1997 a 2003 e em 2006 a tabela e parte dos jogos; 2004 e 2005 com os jogos todos, 2004 sem as datas; de 2007 em diante
os jogos com a data, menos 2011, só com a tabela; autores em parte de 2000, 2004, 2005, 2007 e 2008 e quase todos em
2022, 2025 e 2026); transfermarkt (súmulas de 2020, 2021, 2023 e 2024, com os gols e os cartões;
`data/coleta/tjk-1/transfermarkt/`); ogol (competição "liga-tajiquistao", jogos de 2011 em diante; `data/coleta/tjk-1/ogol/` e
`data/cache/ogol-tjk-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, em 2009, 2012 e de 2014 em
diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/tjk-1/wikipedia/`).

**Clubes:** 57, todos do Tajiquistão. Nome na grafia inglesa da Wikipédia, sem patrocinador, com a cidade quando o
nome sozinho é genérico ou já existe (Pakhtakor Proletarsk, Dinamo Dushanbe, CSKA Dushanbe, Zarafshon Panjakent).
Identidade pela regra D-29 a, pelos artigos dos clubes, pelas notas de troca de nome da RSSSF e pelas tabelas da
Wikipédia (motivos no `coleta/tjk-1/clubes_tjk.py`): Vakhsh Bokhtar = Stroitel = Nuri Vakhsh = Khatlon (2018 a 2023);
FK Khujand = Khodjent = Mekhnat Hojent; Ravshan Kulob = Ansol = Olimp-Ansol; Hosilot Farkhor = Khosilot Parkhar = SKA
Hatlon Farhor; Panjsher Balkh = SKA-Panjsher = Pyanjsher Kolkhozabad; Varzob = BDA; Parvoz = Aviator; Barkchi Hisor =
Energetik Dushanbe = Barki Tajik; CSKA Pamir Dushanbe = SKA Pamir = CSKA/SSKA/KMVA Pomir = KMVA; Hulbuk Vose = Khulbuk =
Ranjbar Vose (1993 a 1999); Istaravshan = Istravshan Ura-Tyube = FK Uroteppa (1992 a 2013); Saykhun Chkalovsk = Saikhun
Khodjent (1992, em Khujand), Parvoz (Chkalovsk em 2003) e Barkchi Hisor (Dushanbe até 2017), com a cidade de cada época
na observação. Refundações, outro clube (decisão do Guilherme de
24/12/2026, com a nota nos dois): Istaravshan (2017), que voltou depois da falência de 2013, e Hulbuk (2005), reativado
depois da dissolução de 1999. Separados: o Pamir Dushanbe de 1992 a 1995 (campeão em
1992 e 1995; dissolvido em 1996, e o CSKA Pamir foi recriado em 1997: refundação, outro clube; a Wikipédia dá os 2 títulos
ao CSKA Pamir; confirmado separado em 24/12/2026); o CSKA Dushanbe (SKA Dushanbe) ≠ CSKA Pamir; Daleron-Uroteppa ≠ Istaravshan; Lokomotiv
Dushanbe (1999, 2000) ≠ Lokomotiv-Pamir (2020); Dushanbe-83 ≠ Eskhata Khujand; Oriyono ≠ Dinamo Dushanbe.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; a derrota dada aos dois (1999, 2004 e 2012) fica sem
placar e conta derrota para os dois; os resultados sem placar da RSSSF ("bt.", "lt.", "drw"; 1998, 1999, 2004 e 2006)
entram com o vencedor (`vit_m`, `vit_v`) ou o empate (`emp`), sem os gols, e ficam no fim da temporada. Jogos: a RSSSF quando tem todos (fecha a tabela final); o ogol em 2011, a temporada
em que a RSSSF só tem a tabela. Correções com prova em `coleta/tjk-1/explicacoes.py`. Classificação: a tabela final da
RSSSF, com o campeão em cima; em 2022 e 2023, os grupos do título e do rebaixamento (com os pontos das duas fases). Pontos
por vitória tirados da tabela (2 até 1994, 3 desde 1995). Rebaixado: o marcado na tabela, conferido contra a temporada
seguinte e corrigido por prova (`explicacoes.REBAIXAMENTO`: 1995 Shukhrat sem a marca; 2009 Guardia e 2025 Hulbuk com ela; 1999
Lokomotiv e Vakhsh e 2008 CSKA Pamir com a marca, rebaixados no campo que ficaram pela saída de outros, D-319; as saídas
de 1998, 2003 e 2008 que não são queda no campo, com a nota). Artilheiro: a soma dos gols com autor quando ao menos 95% dos
gols têm autor e a temporada tem todos os jogos, só quando a lista da RSSSF ou a da Wikipédia confere (D-75); nas outras,
a lista quando duas fontes batem no nome e nos gols (RSSSF, Wikipédia en, Wikipédia ru; as duas Wikipédias contam como
duas, D-312; `explicacoes.ARTILHEIRO`). Grafias do mesmo jogador num nome só (`explicacoes.GRAFIA_AUTOR`: no mesmo clube e
temporada, e entre temporadas seguidas no mesmo clube, D-313, com a grafia do transfermarkt). Autores dos gols e cartões de 2020,
2021, 2023 e 2024 pelas súmulas do transfermarkt (`fontes.sumulas_tm`; as de 2017 a 2019 vêm sem os lances), casadas
pelo par e pelo placar.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol e os que ficam contra a matriz da Wikipédia.

**Edições sem jogos:** 5 (1992, 1993, 1994, 1995, 1996).

**Resumo:** 2960 jogos, 2641 gols com autor; cartões só de 2020, 2021, 2023 e 2024 (transfermarkt).

| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |
|---|---|---|---|---|---|---|---|
| 1992 | 12 | 0 | 0 | 0 | nenhuma | Pamir Dushanbe | Regar-TadAZ |
| 1993 | 16 | 0 | 0 | 0 | nenhuma | Sitora Dushanbe | Pamir Dushanbe |
| 1994 | 16 | 0 | 0 | 0 | nenhuma | Sitora Dushanbe | Pamir Dushanbe |
| 1995 | 15 | 0 | 0 | 0 | nenhuma | Pamir Dushanbe | Istaravshan |
| 1996 | 16 | 0 | 0 | 0 | nenhuma | Dinamo Dushanbe | Sitora Dushanbe |
| 1997 | 13 | 22 | 85 | 0 | RSSSF | Vakhsh Bokhtar | Hulbuk Vose |
| 1998 | 12 | 44 | 131 | 9 | RSSSF | Varzob Dushanbe | FK Khujand |
| 1999 | 12 | 80 | 252 | 0 | RSSSF | Varzob Dushanbe | Khuja Karim Gozimalik |
| 2000 | 10 | 75 | 311 | 261 | RSSSF | Varzob Dushanbe | Regar-TadAZ |
| 2001 | 10 | 5 | 19 | 19 | RSSSF | Regar-TadAZ | Panjsher Balkh |
| 2002 | 12 | 11 | 39 | 0 | RSSSF | Regar-TadAZ | FK Khujand |
| 2003 | 16 | 32 | 132 | 0 | RSSSF | Regar-TadAZ | FK Khujand |
| 2004 | 10 | 180 | 632 | 2 | RSSSF | Regar-TadAZ | Vakhsh Bokhtar |
| 2005 | 10 | 90 | 293 | 52 | RSSSF | Vakhsh Bokhtar | Regar-TadAZ |
| 2006 | 12 | 28 | 95 | 2 | RSSSF | Regar-TadAZ | Hima Dushanbe |
| 2007 | 11 | 110 | 372 | 115 | RSSSF | Regar-TadAZ | Parvoz Bobojon Ghafurov |
| 2008 | 11 | 220 | 685 | 32 | RSSSF | Regar-TadAZ | Parvoz Bobojon Ghafurov |
| 2009 | 10 | 90 | 296 | 0 | RSSSF | Vakhsh Bokhtar | Regar-TadAZ |
| 2010 | 9 | 144 | 429 | 0 | RSSSF | Istiqlol | Regar-TadAZ |
| 2011 | 11 | 220 | 742 | 0 | ogol | Istiqlol | Regar-TadAZ |
| 2012 | 13 | 156 | 507 | 0 | RSSSF | Ravshan Kulob | Regar-TadAZ |
| 2013 | 10 | 90 | 203 | 0 | RSSSF | Ravshan Kulob | Istiqlol |
| 2014 | 10 | 90 | 250 | 0 | RSSSF | Istiqlol | Khayr Vahdat |
| 2015 | 10 | 90 | 260 | 0 | RSSSF | Istiqlol | FK Khujand |
| 2016 | 10 | 90 | 301 | 0 | RSSSF | Istiqlol | Hosilot Farkhor |
| 2017 | 8 | 84 | 227 | 0 | RSSSF | Istiqlol | FK Khujand |
| 2018 | 8 | 84 | 219 | 0 | RSSSF | Istiqlol | FK Khujand |
| 2019 | 8 | 84 | 251 | 0 | RSSSF | Istiqlol | FK Khujand |
| 2020 | 10 | 90 | 278 | 263 | RSSSF | Istiqlol | FK Khujand |
| 2021 | 10 | 135 | 368 | 362 | RSSSF | Istiqlol | FK Khujand |
| 2022 | 10 | 110 | 274 | 270 | RSSSF | Istiqlol | Ravshan Kulob |
| 2023 | 10 | 110 | 268 | 262 | RSSSF | Istiqlol | Ravshan Kulob |
| 2024 | 12 | 132 | 339 | 339 | RSSSF | Istiqlol | FK Khujand |
| 2025 | 12 | 132 | 338 | 324 | RSSSF | Istiqlol | Vakhsh Bokhtar |
| 2026 | 12 | 132 | 329 | 329 | RSSSF | Istiqlol | Regar-TadAZ |

## Conferência e observações, edição a edição

### 1992

- Formato: pontos corridos, 12 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- o Khosilot Parkhar (o Hosilot Farkhor) e o Ravshan Kulyab (o Ravshan Kulob) desistiram no meio do campeonato, por razões políticas, depois de 10 jogos (RSSSF: "withdrew because of political reasons"; a guerra civil adiou o campeonato de outono e primavera planejado para 1992/93); a RSSSF só tem a tabela final.
- Artilheiro: Umed Alidodov (Pamir Dushanbe), 11.

### 1993

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- a RSSSF só tem a tabela final.
- a tabela da RSSSF dá 30 jogos ao Khulbuk Vose (o Hulbuk Vose), mas 7-6-15 somam 28, e a soma da tabela tem 2 vitórias a mais que derrotas (205 e 203): faltam 2 derrotas do Khulbuk, provavelmente dois jogos dados aos adversários; a Wikipédia dá 28 jogos com os mesmos números; fica a tabela da RSSSF como está.
- Diferenças: tabela RSSSF x Wikipédia, Hulbuk Vose: 30 7-6-15 38-72 x 28 7-6-15 38-72.

### 1994

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- dois pontos por vitória (RSSSF: "two points for win that year"); a RSSSF só tem a tabela final.

### 1995

- Formato: pontos corridos, 15 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- campeão: o Pamir Dushanbe (1º, 67 pontos), como a lista de campeões da RSSSF, a Wikipédia (o artigo da temporada e a lista de campeões) e a tabela; a página da temporada da RSSSF (taji95) põe "(champion)" no Sitora Dushanbe, que foi 3º (decisão do Guilherme de 23/12/2026); a RSSSF só tem a tabela final.
- Artilheiro: Zokir Berdikulov (Istaravshan), 42.

### 1996

- Formato: pontos corridos, 16 clubes (sem jogos: só a tabela final).
- Jogos: nenhuma.
- o Pamir Dushanbe deixou de existir (RSSSF: "does not exist anymore, all players moved to Uzbekistan"); o Dinamo Dushanbe, campeão, era um clube novo ("a completely new club based on the Department of the Interior"); a RSSSF só tem a tabela final.
- Artilheiro: Mukhiddin Izzatulloev (Ravshan Kulob), 35.

### 1997

- Formato: pontos corridos, 13 clubes (jogos incompletos).
- Jogos: RSSSF.
- o Pofanda (o Bofanda Dushanbe) e o Bokhtar Pyanj (o Bokhtar Panj) desistiram no 2º turno e tiveram todos os jogos dados aos adversários (RSSSF: "had all their matches awarded against them (including the head-to-head game)"); a RSSSF só tem 5 rodadas soltas.
- Artilheiro: Rustam Usmonov (Vakhsh Bokhtar), 20.

### 1998

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- o Bakhtiyer Pyanj (o Bokhtar Panj) foi desclassificado depois da 14ª rodada, por não pagar a taxa de inscrição (RSSSF); a RSSSF só tem parte dos jogos ("Only some results available"); o Khujand "bt" Vakhsh dos jogos adiados entra com o vencedor e sem os gols (regra comum de 02/01/2027).

### 1999

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem parte dos jogos ("Known results"); os 10 resultados sem placar das 14ª e 15ª rodadas ("bt.", "lt.") entram com o vencedor e sem os gols (regra comum de 02/01/2027).
- 5 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.
- Artilheiro: Oraz Nazarov (Varzob Dushanbe), 27.

### 2000

- Formato: pontos corridos, 10 clubes (jogos incompletos).
- Jogos: RSSSF.
- o Saddam Sarband foi retirado no fim do 2º turno, por não pagar uma multa, e o Umed Dushanbe entrou no lugar dele, fora de concurso ("hors-concours"), só nos 3º e 4º turnos (RSSSF: "Umed Dushanbe were admitted instead, though they play hors-concours"); a tabela final é a da RSSSF (decisão do Guilherme de 23/12/2026), com o Umed em 18 jogos e sem os do Saddam; a RSSSF só tem parte dos jogos ("Known results", das rodadas 19 a 36).
- Artilheiro: Mansur Khakimov (FK Khujand), 28.

### 2001

- Formato: pontos corridos, 10 clubes (jogos incompletos).
- Jogos: RSSSF.
- o Ravshan Kolob (o Ravshan Kulob) e o Lokomotiv Dushanbe desistiram antes do campeonato, por problemas financeiros, e foram trocados pelo Bofanda Dushanbe e pelo Poisk Dushanbe (RSSSF); a RSSSF só tem a 8ª rodada.
- Artilheiro: Pirmurad Burhanov (Regar-TadAZ), 19.

### 2002

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem as rodadas 16 e 17.
- Artilheiro: Dzhomikhon Mukhidinov (FK Khujand), 29.

### 2003

- Formato: pontos corridos, 16 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem as rodadas 1 a 4.
- Artilheiro: Osim Boboev (Regar-TadAZ), 38.

### 2004

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o Safarbek Karimov Gozimalik (o Khuja Karim Gozimalik) desistiu depois da 22ª rodada, e os jogos seguintes dele foram dados aos adversários; o FK Uroteppa (o Istaravshan) foi excluído depois da 31ª rodada, por faltar a dois jogos; o Aviator (o Parvoz) mudou de Chkalovsk para Bobojon Ghafurov no começo da temporada (RSSSF); a RSSSF tem os jogos por rodada, sem as datas, e 4 resultados sem placar, que entram com o resultado e sem os gols (regra comum de 02/01/2027; 16ª rodada: Aviator "drw" Vahsh; 32ª: Regar-TadAZ "bt." Hujand, CSKA "bt." Aviator, Danghara "lt." Vahsh; a tabela fecha nos jogos, vitórias, empates e derrotas); na 36ª, Uroteppa x Safarbek Karimov foi dado como derrota aos dois ("Awarded 0-3 against both"), sem placar.
- a tabela da RSSSF conta o Uroteppa x Safarbek Karimov da 36ª rodada (derrota dada aos dois, "Awarded 0-3 against both") com 3 gols contra cada um; o jogo fica sem placar (D-229), e a tabela dos jogos dá 3 gols contra a menos ao Istaravshan (62 x 65) e ao Khuja Karim Gozimalik (176 x 179); fica a tabela da RSSSF.
- 5 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 5 sem data.
- Diferenças: tabela, Istaravshan: RSSSF {'jogos': 36, 'vitorias': 11, 'empates': 8, 'derrotas': 17, 'gols_pro': 52, 'gols_contra': 65}, jogos {'jogos': 36, 'vitorias': 11, 'empates': 8, 'derrotas': 17, 'gols_pro': 52, 'gols_contra': 62}; tabela, Khuja Karim Gozimalik: RSSSF {'jogos': 36, 'vitorias': 0, 'empates': 1, 'derrotas': 35, 'gols_pro': 15, 'gols_contra': 179}, jogos {'jogos': 36, 'vitorias': 0, 'empates': 1, 'derrotas': 35, 'gols_pro': 15, 'gols_contra': 176}.
- Artilheiro: Sukhrob Khamidov (Regar-TadAZ), 33.

### 2005

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o BDA Dushanbe (o Varzob) e o FK Uroteppa (o Istaravshan) desistiram antes do campeonato (RSSSF).
- Artilheiro: Ahtam Hamrokulov (Vakhsh Bokhtar), 12; Nazir Rizomov (Vakhsh Bokhtar), 12.

### 2006

- Formato: pontos corridos, 12 clubes (jogos incompletos).
- Jogos: RSSSF.
- a RSSSF só tem parte dos jogos; o Regar-TadAZ "bt" CSKA de dezembro ("[Dec ?]") entra com o vencedor, sem os gols e sem a data (regra comum de 02/01/2027).
- 3 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 3 sem data.
- 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.
- Artilheiro: Fozil Sattorov (TojikTelecom Qurghonteppa), 20.

### 2007

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- o Hosilot Danghara desistiu antes do campeonato (RSSSF: "withdrew before start of championship"); 11 clubes, cada um com uma rodada de folga.
- 44 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 44 sem data.
- 20 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.
- Artilheiro: Sukhrob Hamidov (Hima Dushanbe), 21.

### 2008

- Formato: pontos corridos, 11 clubes.
- Jogos: RSSSF.
- o Hima Dushanbe desistiu antes da temporada; o CSKA Pamir e o Saroykamar desistiram em novembro, e os jogos restantes deles foram dados 0-3 contra eles (RSSSF).
- 3 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 3 sem data.
- 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.
- Artilheiro: Numonjon Hakimov (Parvoz Bobojon Ghafurov), 30.

### 2009

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o Spitamen Navkat desistiu depois do 1º turno, e os jogos restantes dele foram dados 0-3 contra ele (RSSSF: "all remaining matches are awarded 0-3 against them").
- Wikipédia: 80 placares iguais, 0 diferentes.
- Artilheiro: Numonjon Hakimov (Vakhsh Bokhtar), 15.

### 2010

- Formato: pontos corridos, 9 clubes.
- Jogos: RSSSF.
- 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota.
- Artilheiro: Yusuf Rabiev (Istiqlol), 30.

### 2011

- Formato: pontos corridos, 11 clubes.
- Jogos: ogol.
- a RSSSF só tem a tabela: os jogos são os do ogol (quatro turnos, 40 rodadas); o ogol põe dois jogos do mesmo clube no mesmo dia em três casos (CSKA Pamir em 26/5, Shodmon em 28/5 e em 13/11): datas erradas do ogol, sem outra fonte para corrigir.
- os jogos do ogol não fecham a tabela da RSSSF (igual à da Wikipédia) em 3 clubes: Barkchi Hisor (o Energetik) 79-63 nos jogos e 78-64 na tabela; Khayr Vahdat 16-3-21 e 59-63 x 17-3-20 e 61-59; CSKA Pamir 17-4-19 e 68-68 x 16-4-20 e 65-69; a busca dos placares mostra que a tabela fecha com o CSKA Pamir 3-0 Khayr de 19/10 como 0-1 e mais um jogo do Khayr com o Energetik trocado (três combinações possíveis), mas não há outra fonte com os jogos (a RSSSF só tem a tabela, a Wikipédia não tem a matriz): ficam os placares do ogol.
- Diferenças: tabela, Barkchi Hisor: RSSSF {'jogos': 40, 'vitorias': 21, 'empates': 3, 'derrotas': 16, 'gols_pro': 78, 'gols_contra': 64}, jogos {'jogos': 40, 'vitorias': 21, 'empates': 3, 'derrotas': 16, 'gols_pro': 79, 'gols_contra': 63}; tabela, Khayr Vahdat: RSSSF {'jogos': 40, 'vitorias': 17, 'empates': 3, 'derrotas': 20, 'gols_pro': 61, 'gols_contra': 59}, jogos {'jogos': 40, 'vitorias': 16, 'empates': 3, 'derrotas': 21, 'gols_pro': 59, 'gols_contra': 63}; tabela, CSKA Pamir Dushanbe: RSSSF {'jogos': 40, 'vitorias': 16, 'empates': 4, 'derrotas': 20, 'gols_pro': 65, 'gols_contra': 69}, jogos {'jogos': 40, 'vitorias': 17, 'empates': 4, 'derrotas': 19, 'gols_pro': 68, 'gols_contra': 68}.
- Artilheiro: Yusuf Rabiev (Istiqlol), 32.

### 2012

- Formato: pontos corridos, 13 clubes.
- Jogos: RSSSF.
- um jogo foi dado como derrota aos dois clubes (RSSSF: "2 more losses than wins as one match was awarded a 0-0 loss to both clubs").
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 152 placares iguais, 1 diferentes.
- Wikipédia: 153 placares iguais, 0 diferentes.
- Diferenças: 2012-07-28 Vakhsh Bokhtar 4-1 Guardia Dushanbe (ogol 1-0).
- Artilheiro: Dilshod Vasiev (Istiqlol), 24.

### 2013

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o Pandzhsher (o Panjsher Balkh) desistiu, e todos os resultados dele foram anulados (RSSSF: "withdrew; all results annulled"): os jogos anulados ficam fora da tabela e do pacote (decisão do Guilherme de 23/12/2026).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 89 placares iguais, 0 diferentes.

### 2014

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 83 placares iguais, 1 diferentes.
- Wikipédia: 84 placares iguais, 0 diferentes.
- Diferenças: 2014-08-23 Khayr Vahdat 2-3 Istiqlol (ogol 0-1).
- Artilheiro: Dilshod Vasiev (Istiqlol), 15.

### 2015

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a matriz da Wikipédia dá Daleron-Uroteppa 0-3 Khayr Vahdat (a RSSSF e o ogol, 3-0) e Khayr Vahdat 3-0 Barkchi Hisor (a RSSSF, 1-0); fica a RSSSF, que fecha a tabela.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 88 placares iguais, 1 diferentes.
- Wikipédia: 88 placares iguais, 2 diferentes.
- Diferenças: 2015-04-18 Parvoz Bobojon Ghafurov 0-3 FK Khujand (ogol 2-3); 2015-04-25 Daleron-Uroteppa 3-0 Khayr Vahdat (Wikipédia 0-3); 2015-09-26 Khayr Vahdat 1-0 Barkchi Hisor (Wikipédia 3-0).

### 2016

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- a matriz da Wikipédia dá Khayr Vahdat 0-0 Hosilot Farkhor (a RSSSF e o ogol, 1-1); fica a RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- ogol: 90 placares iguais, 0 diferentes.
- Wikipédia: 89 placares iguais, 1 diferentes.
- Diferenças: 2016-06-19 Khayr Vahdat 1-1 Hosilot Farkhor (Wikipédia 0-0).
- Artilheiro: Manuchekhr Dzhalilov (Istiqlol), 22.

### 2017

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- a tabela da Wikipédia dá ao Hosilot Farkhor 17-55 (a RSSSF, 16-52, que fecha com os jogos); o ogol dá Istiqlol 5-4 CSKA Pamir em 25/11 (a RSSSF e a matriz da Wikipédia, 2-0): fica a RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 83 placares iguais, 1 diferentes.
- Diferenças: 2017-11-25 Istiqlol 2-0 CSKA Pamir Dushanbe (ogol 5-4); tabela RSSSF x Wikipédia, Hosilot Farkhor: 21 4-3-14 16-52 x 21 4-3-14 17-55.

### 2018

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- o Vakhsh passou a se chamar Khatlon, quando a cidade de Qurghonteppa passou a se chamar Bokhtar; o Barki (o Barkchi) mudou de Dushanbe para Hisor (RSSSF).
- o ogol dá o outro mando, com o placar espelhado, em 5 jogos (Istiqlol x Regar-TadAZ em 1/4, Istiqlol x Kuktosh em 4/4, Vakhsh x Istiqlol em 19/8, Istiqlol x CSKA Pamir e Kuktosh x Regar-TadAZ em 7/11); a lista da RSSSF e as matrizes da Wikipédia (3 turnos, em duas matrizes) têm os mesmos jogos de cada mando, menos um (a matriz dá Istiqlol 3-1 Vakhsh; a RSSSF, Vakhsh 0-1 Istiqlol): fica a RSSSF, que fecha a tabela.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 79 placares iguais, 0 diferentes.

### 2019

- Formato: pontos corridos, 8 clubes.
- Jogos: RSSSF.
- a RSSSF e o ogol dão os três jogos entre Istiqlol e Vakhsh (Khatlon) na casa do Istiqlol (3-1, 5-0 e 2-2); a matriz da Wikipédia põe o 2-2 na casa do Vakhsh: fica a RSSSF, com o ogol.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 82 placares iguais, 0 diferentes.
- Artilheiro: Sheriddin Boboev (Istiqlol), 16.

### 2020

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- o ogol tem 7 placares diferentes da RSSSF, quase todos trocados entre os jogos do mesmo par (Istiqlol 7-0 Dushanbe-83 em 8/4 e Dushanbe-83 1-2 Istiqlol em 4/10 no ogol estão nas datas trocadas); fica a RSSSF, que fecha a tabela e bate com a matriz da Wikipédia nos 90 jogos.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols e cartões das súmulas do transfermarkt em 87 de 90 jogos (263 gols, 321 cartões); 3 jogo(s) sem súmula que feche com o placar.
- ogol: 83 placares iguais, 7 diferentes.
- Wikipédia: 90 placares iguais, 0 diferentes.
- Diferenças: 2020-04-08 Istiqlol 7-0 Dushanbe-83 (ogol 1-2); 2020-04-19 Istiqlol 2-2 Vakhsh Bokhtar (ogol 1-2); 2020-08-16 CSKA Pamir Dushanbe 1-5 Kuktosh Rudaki (ogol 2-1); 2020-09-20 Vakhsh Bokhtar 1-1 Istiqlol (ogol 2-2); 2020-09-30 Vakhsh Bokhtar 0-0 Lokomotiv-Pamir (ogol 1-1); 2020-09-30 Kuktosh Rudaki 1-1 Istiqlol (ogol 0-0); 2020-10-04 Dushanbe-83 1-2 Istiqlol (ogol 0-7).
- Artilheiro: Ilkhomdzhon Barotov (Istaravshan (2017)), 18.

### 2021

- Formato: pontos corridos, 10 clubes.
- Jogos: RSSSF.
- temporada em três turnos (27 rodadas).
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- autores dos gols e cartões das súmulas do transfermarkt em 134 de 135 jogos (362 gols, 626 cartões); 1 jogo(s) sem súmula que feche com o placar.
- ogol: 135 placares iguais, 0 diferentes.
- Artilheiro: Manuchekhr Dzhalilov (Istiqlol), 18.

### 2022

- Formato: fase regular em turno e returno (10 clubes), fase final em dois grupos (título, 5 clubes; rebaixamento, 5) em turno único, com os pontos da fase regular.
- Jogos: RSSSF.
- a tabela da fase regular da Wikipédia dá ao Ravshan Kulob 19-16 (a RSSSF, 20-17) e ao Ravshan Zafarobod 20-35 (a RSSSF, 19-34); a matriz dá Ravshan Kulob 3-0 Regar-TadAZ (a RSSSF, 2-0, com os dois autores); fica a RSSSF, que fecha as tabelas.
- classificação: o grupo do título (1º ao 5º) e o do rebaixamento (6º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- ogol: 110 placares iguais, 0 diferentes.
- Diferenças: tabela RSSSF x Wikipédia (fase regular), Ravshan Kulob: 18 7-7-4 20-17 x 18 7-7-4 19-16; tabela RSSSF x Wikipédia (fase regular), Ravshan Zafarobod: 18 4-7-7 19-34 x 18 4-7-7 20-35.
- Artilheiro: Manuchekhr Dzhalilov (Istiqlol), 16.

### 2023

- Formato: fase regular em turno e returno (10 clubes), fase final em dois grupos (título, 5 clubes; rebaixamento, 5) em turno único, com os pontos da fase regular.
- Jogos: RSSSF.
- classificação: o grupo do título (1º ao 5º) e o do rebaixamento (6º ao 10º), pelas tabelas finais da RSSSF, que somam os jogos da fase regular e os do grupo.
- autores dos gols e cartões das súmulas do transfermarkt em 107 de 110 jogos (262 gols, 439 cartões); 3 jogo(s) sem súmula que feche com o placar.
- ogol: 110 placares iguais, 0 diferentes.
- Artilheiro: Alisher Dzhalilov (Istiqlol), 13.

### 2024

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- o Khatlon voltou ao nome Vakhsh (RSSSF: "Xatlon reverted to their former name Vahsh").
- a tabela da Wikipédia dá ao Istiqlol 59-11 (a RSSSF, 62-11) e ao Eskhata 34-31 (a RSSSF, 34-34), e a matriz dá CSKA Pamir 5-0 Hosilot Farkhor (a RSSSF e o ogol, 1-1); fica a RSSSF, que fecha a tabela.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando).
- autores dos gols e cartões das súmulas do transfermarkt em 132 de 132 jogos (339 gols, 553 cartões).
- ogol: 132 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- Diferenças: 2024-10-21 CSKA Pamir Dushanbe 1-1 Hosilot Farkhor (Wikipédia 5-0); tabela RSSSF x Wikipédia, Istiqlol: 22 19-2-1 62-11 x 22 19-2-1 59-11; tabela RSSSF x Wikipédia, Eskhata Khujand: 22 10-5-7 34-34 x 22 10-5-7 34-31.
- Artilheiro: Manuchekhr Dzhalilov (Istiqlol), 17.

### 2025

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- a matriz da Wikipédia dá Regar-TadAZ 2-1 FK Khujand (a RSSSF e o ogol, 1-0, com o autor do gol); fica a RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 132 placares iguais, 0 diferentes.
- Wikipédia: 131 placares iguais, 1 diferentes.
- Diferenças: 2025-09-27 Regar-TadAZ 1-0 FK Khujand (Wikipédia 2-1).
- Artilheiro: Paul Komolafe (FK Khujand), 12.

### 2026

- Formato: pontos corridos, 12 clubes.
- Jogos: RSSSF.
- a Wikipédia põe o Ravshan Kulob em 6º, o Vakhsh em 7º e o Barkchi em 8º (os três com 30 pontos); a RSSSF os ordena pelo confronto direto (Vakhsh 7, Barkchi 5, Ravshan 4 pontos entre eles): fica a ordem da RSSSF.
- jogos pela RSSSF (fecha a tabela final); o ogol confere os placares.
- ogol: 132 placares iguais, 0 diferentes.
- Wikipédia: 132 placares iguais, 0 diferentes.
- Artilheiro: Muhammadjon Rahimov (Istiqlol), 12.
