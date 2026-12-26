# Campeonato Cabo-Verdiano (1ª divisão) — coleta de dados

Gerado por `python coleta/cpv-1/importar.py`. Pacote em `data/coleta/cpv-1/pacote/`.

**Edições:** 45, de 1976 a 2026, como a lista de campeões da RSSSF depois da independência (`kaapvchamp.html`, "after independence": 45 títulos) e a federação (fcf.cv, palmarés desde 1976): todas com campeão. Rótulo em ano civil (a lista da RSSSF usa duas metades: "1975/76" é a de 1976). Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Decisões do Guilherme (23/12, opção A em todas):** a era colonial (1952/53 a 1973/74) fica de fora; só a fase nacional (o torneio entre os campeões das ilhas), sem os campeonatos das ilhas; rótulo em ano civil; 1978 (final nacional não jogada, "not awarded") fica de fora; de 1976 a 1998 entram os jogos que a RSSSF tem; 1993: a 2ª mão da final, abandonada a 2-2, entra como abandonada, com a Académica do Sal campeã; Académica Operária, Sal-Rei FC, Académica do Sal e Académico do Aeroporto são quatro clubes.

**Fora do pacote:** a era colonial e os títulos não oficiais de 1938/39 a 1950, 1975, 1979, 1982 e 1986 (sem disputa), 1978, 2020 e 2021 (canceladas sem jogos), 2026/27 (em andamento), os campeonatos das ilhas, a Taça Nacional, a Supertaça e os torneios.

**Fontes:** RSSSF (lista de campeões, com o vice; a fase nacional das páginas de temporada: de 1976 a 1998 só parte dos jogos, às vezes só a final; 1977 sem página; a lista de artilheiros, kaapvtops); ogol (Liga Cabo Verde: os jogos de 2009 a 2026, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; as tabelas dos artigos de temporada, 3ª fonte; a lista de artilheiros); a federação (fcf.cv/<ano>/, no Wayback de 07/2026: só a final, placar e cidade; pesquisa de 25/12): a final de 1977, a ida da final de 1991 e o placar da volta da final de 1976.

**Mando:** o ogol troca o mandante e o visitante em 13 jogos de 2010 a 2018; em 10 deles a Wikipédia en confirma o mando da RSSSF (pesquisa de 25/12). Em todos fica o mando da RSSSF.

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; a ilha entre colchetes da RSSSF separa as Académicas e os outros nomes repetidos. Regras em `coleta/cpv-1/clubes_cpv.py`. Identidades confirmadas na pesquisa de 25/12: a "Académica [Santo Antão]" de 1997 = Académica do Porto Novo; Desportivo da Praia = GDC Praia; Desportivo Ribeira Brava = CD e GD Ribeira Brava; Os Sanjoanenses = "Sanjoanense" de 2002; Juventude do Sal (1976, 1999, 2012); a "Académica Boa Vista" do ogol em 2010 = Académico do Aeroporto.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória nos anos antigos). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1976 | 4 | 6 (6) | 9 | 0 | 0 / 0 | CS Mindelense | jogos incompletos (só os resultados que a página traz) |
| 1977 | 2 | 2 (2) | 4 | 0 | 0 / 0 | CS Mindelense | jogos incompletos (só a final) |
| 1980 | 2 | 1 (1) | 3 | 3 | 0 / 0 | Botafogo de São Filipe | jogos incompletos (só os resultados que a página traz) |
| 1981 | 2 | 2 (2) | 2 | 2 | 0 / 0 | CS Mindelense | jogos incompletos (só os resultados que a página traz) |
| 1983 | 4 | 4 (4) | 3 | 2 | 0 / 0 | Académica Operária | jogos incompletos (só os resultados que a página traz) |
| 1984 | 8 | 12 (12) | 17 | 0 | 0 / 0 | FC Derby | jogos incompletos (só os resultados que a página traz) |
| 1985 | 5 | 4 (4) | 10 | 2 | 0 / 0 | Sporting da Praia | jogos incompletos (só os resultados que a página traz) |
| 1987 | 3 | 3 (3) | 4 | 4 | 0 / 0 | Boavista da Praia | jogos incompletos (só os resultados que a página traz) |
| 1988 | 4 | 4 (4) | 5 | 1 | 0 / 0 | CS Mindelense | jogos incompletos (só os resultados que a página traz) |
| 1989 | 3 | 2 (2) | 2 | 0 | 0 / 0 | Académica do Mindelo | jogos incompletos (só os resultados que a página traz) |
| 1990 | 2 | 2 (2) | 4 | 1 | 0 / 0 | CS Mindelense | jogos incompletos (só os resultados que a página traz) |
| 1991 | 2 | 2 (2) | 1 | 1 | 0 / 0 | Sporting da Praia | jogos incompletos (só os resultados que a página traz) |
| 1992 | 2 | 2 (2) | 2 | 2 | 0 / 0 | CS Mindelense | jogos incompletos (só os resultados que a página traz) |
| 1993 | 3 | 3 (3) | 3 | 3 | 0 / 0 | Académica do Sal | jogos incompletos (só os resultados que a página traz) |
| 1994 | 9 | 14 (14) | 40 | 5 | 0 / 0 | CD Travadores | jogos incompletos (só os resultados que a página traz) |
| 1995 | 9 | 10 (10) | 15 | 0 | 0 / 0 | Boavista da Praia | jogos incompletos (só os resultados que a página traz) |
| 1996 | 7 | 6 (6) | 13 | 0 | 0 / 0 | CD Travadores | jogos incompletos (só os resultados que a página traz) |
| 1997 | 3 | 4 (4) | 6 | 2 | 0 / 0 | Sporting da Praia | jogos incompletos (só os resultados que a página traz) |
| 1998 | 4 | 6 (6) | 20 | 0 | 1 / 0 | CS Mindelense | fase final |
| 1999 | 8 | 26 (26) | 63 | 0 | 2 / 0 | GD Amarante | 2 grupos + mata-mata |
| 2000 | 7 | 10 (10) | 19 | 3 | 2 / 0 | FC Derby | 2 grupos + mata-mata |
| 2001 | 7 | 21 (21) | 55 | 29 | 1 / 0 | Onze Unidos | pontos corridos |
| 2002 | 9 | 36 (36) | 117 | 0 | 1 / 0 | Sporting da Praia | pontos corridos |
| 2003 | 11 | 31 (31) | 78 | 9 | 1 / 1 | Académico do Aeroporto | 2 grupos + mata-mata |
| 2004 | 11 | 31 (31) | 93 | 5 | 2 / 0 | Sal-Rei FC | 2 grupos + mata-mata |
| 2005 | 12 | 36 (36) | 146 | 124 | 2 / 0 | FC Derby | 2 grupos + mata-mata |
| 2006 | 11 | 31 (31) | 90 | 5 | 2 / 0 | Sporting da Praia | 2 grupos + mata-mata |
| 2007 | 12 | 36 (36) | 93 | 2 | 2 / 0 | Sporting da Praia | 2 grupos + mata-mata |
| 2008 | 12 | 36 (36) | 106 | 4 | 2 / 0 | Sporting da Praia | 2 grupos + mata-mata |
| 2009 | 12 | 36 (36) | 96 | 4 | 2 / 0 | Sporting da Praia | 2 grupos + mata-mata |
| 2010 | 12 | 36 (36) | 109 | 9 | 2 / 0 | Boavista da Praia | 2 grupos + mata-mata |
| 2011 | 11 | 31 (31) | 83 | 1 | 2 / 0 | CS Mindelense | 2 grupos + mata-mata |
| 2012 | 12 | 36 (36) | 111 | 0 | 2 / 0 | Sporting da Praia | 2 grupos + mata-mata |
| 2013 | 12 | 36 (36) | 77 | 0 | 2 / 0 | CS Mindelense | 2 grupos + mata-mata |
| 2014 | 12 | 37 (37) | 73 | 3 | 2 / 0 | CS Mindelense | 2 grupos + mata-mata |
| 2015 | 12 | 36 (36) | 108 | 0 | 2 / 0 | CS Mindelense | 2 grupos + mata-mata |
| 2016 | 12 | 36 (36) | 88 | 2 | 2 / 0 | CS Mindelense | 2 grupos + mata-mata |
| 2017 | 12 | 44 (44) | 97 | 8 | 3 / 0 | Sporting da Praia | 3 grupos + mata-mata |
| 2018 | 12 | 41 (41) | 82 | 2 | 3 / 0 | Académica da Praia | 3 grupos + mata-mata |
| 2019 | 12 | 41 (41) | 97 | 4 | 3 / 0 | CS Mindelense | 3 grupos + mata-mata |
| 2022 | 12 | 41 (41) | 90 | 1 | 3 / 0 | Académica do Mindelo | 3 grupos + mata-mata |
| 2023 | 12 | 41 (41) | 109 | 2 | 3 / 0 | GD Palmeira | 3 grupos + mata-mata |
| 2024 | 12 | 41 (41) | 106 | 3 | 3 / 0 | Boavista da Praia | 3 grupos + mata-mata |
| 2025 | 10 | 35 (35) | 76 | 0 | 1 / 0 | GD Palmeira | pontos corridos + mata-mata |
| 2026 | 12 | 41 (41) | 105 | 4 | 1 / 0 | GD Palmeira | pontos corridos + mata-mata |

## Conferência e correções, edição a edição

### 1976

- Final: a federação (fcf.cv/1976/) dá a 2ª mão, Mindelense 3-0 Botafogo, em São Filipe; a página da RSSSF, na Cidade da Praia. O placar (0-3, Botafogo em casa) é o da lista de campeões da RSSSF e o da federação.
- jogos incompletos (só os resultados que a página traz)
- corrigido — Botafogo de São Filipe x CS Mindelense (1976-07-04): a página só diz que o Botafogo perdeu ("lt"); o placar (0-3) vem da lista de campeões da RSSSF ("0-0 3-0") e da federação (fcf.cv/1976/: "Mindelense 3-0 Botafogo", em São Filipe); a Wikipédia en também ("0–0, 3–0"). A página põe o jogo na Cidade da Praia e a federação em São Filipe: sem cidade no pacote

### 1977

- Final pela lista de campeões da RSSSF ("2-0 0-2 [4-3 pen]") e pela federação (fcf.cv/1977/: o mando, a cidade e os pênaltis), sem data; a Wikipédia pt também. Classificação: o campeão e o vice da final.
- jogos incompletos (só a final)
- a RSSSF não tem a página da temporada (kaapv77 dá 404): a final (CS Mindelense 2-0 Sporting da Praia no Mindelo, Sporting 2-0 Mindelense na Praia, 4-3 nos pênaltis para o Mindelense) vem da lista de campeões da RSSSF ("2-0 0-2 [4-3 pen]") e da federação (fcf.cv/1977/: o mando e a cidade), sem data
- jogo acrescentado à mão — CS Mindelense 2-0 Sporting da Praia: 1ª mão da final, sem data: lista de campeões da RSSSF ("2-0 0-2") e federação (mando e cidade)
- jogo acrescentado à mão — Sporting da Praia 2-0 CS Mindelense: 2ª mão da final, sem data: lista de campeões da RSSSF ("2-0 0-2 [4-3 pen]") e federação (mando, cidade e os pênaltis, 4-3 para o Mindelense); a Wikipédia pt também

### 1980

- jogos incompletos (só os resultados que a página traz)
- a página só traz a final (jogo único)

### 1981

- A federação (fcf.cv/1981/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só tem o placar e a cidade da final, sem data).
- jogos incompletos (só os resultados que a página traz)
- a página só traz a final (ida e volta)

### 1983

- Vice: FC Derby (a lista da RSSSF, a final da página, Académica Operária 2-0 Derby, e a federação); a Wikipédia en dá o CS Mindelense: fica a RSSSF.
- Quartas de final: o 1º jogo da Académica Operária com o SC Morabeza foi abandonado na prorrogação, a 0-0, por falta de luz ("abd aet due poor light"); o replay (0-0) foi decidido nos pênaltis.
- jogos incompletos (só os resultados que a página traz)
- a página só traz as quartas de final da Académica Operária (o jogo abandonado e o replay), a semifinal e a final
- abandonado/suspenso, sem valer — Académica Operária 0-0 SC Morabeza (s/d): 0-0, abd aet due poor light

### 1984

- jogos incompletos (só os resultados que a página traz)
- a 2ª mão da 1ª fase de Barreirense x Sporting da Praia vem sem resultado ("-") e fica de fora; os outros três jogos da volta só com o vencedor ("bt", "lt")
- W.O./pontos para o mandante — SC Morabeza Académica do Fogo (1984-07-08): bt
- W.O./pontos para o visitante — Sporting do Porto Novo FC Derby (1984-07-08): lt
- W.O./pontos para o mandante — Académica do Sal Sal-Rei FC (1984-07-08): bt

### 1985

- jogos incompletos (só os resultados que a página traz)
- a página só traz um jogo de cada fase do Sporting da Praia (preliminar, quartas, semifinal e final)

### 1987

- jogos incompletos (só os resultados que a página traz)
- a página só traz uma semifinal (só o vencedor, "bt") e a final
- W.O./pontos para o mandante — SC Atlético FC Derby (s/d): bt

### 1988

- jogos incompletos (só os resultados que a página traz)
- as semifinais vêm sem resultado ("--- ---") e ficam de fora; a página traz as quartas de final do Boavista e a final

### 1989

- jogos incompletos (só os resultados que a página traz)
- a página só traz a semifinal (Académica do Mindelo x CS Mindelense); a final (Académica do Mindelo x SC Santa Maria, "bt" na lista) fica de fora, sem o mando nem o placar

### 1990

- A federação (fcf.cv/1990/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só tem o placar e a cidade da final, sem data).
- jogos incompletos (só os resultados que a página traz)
- a página só traz a final (ida e volta)

### 1991

- Final: a ida (Sporting da Praia 0-0 Desportivo Ribeira Brava, na Praia, sem data) pela lista de campeões da RSSSF ("0-0 1-0") e pela federação (fcf.cv/1991/); a volta (1-0, 4/8) é a da página. Onde a federação diverge da página na final, fica a RSSSF.
- jogos incompletos (só os resultados que a página traz)
- a página só traz a volta da final (1-0); a ida (Sporting da Praia 0-0 Desportivo Ribeira Brava, na Praia, sem data) vem da lista da RSSSF ("0-0 1-0") e da federação (fcf.cv/1991/, o mando)
- jogo acrescentado à mão — Sporting da Praia 0-0 Desportivo Ribeira Brava: 1ª mão da final, sem data: lista de campeões da RSSSF ("0-0 1-0") e federação (mando e cidade)

### 1992

- jogos incompletos (só os resultados que a página traz)
- a página só traz a final (ida e volta)

### 1993

- A federação (fcf.cv/1993/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só tem o placar e a cidade da final, sem data).
- jogos incompletos (só os resultados que a página traz)
- a página só traz uma semifinal e a final; a 2ª mão da final foi abandonada a 2-2 por invasão de campo ("match abandoned due to protests and pitch invasion after Zé di Letcha scored for 2-2"): entra como abandonada; o título é da Académica do Sal (RSSSF, federação, Wikipédia en, pt e fr)
- abandonado/suspenso, sem valer — Boavista da Praia 2-2 Académica do Sal (1993-07-19): 2-2 abd

### 1994

- A federação (fcf.cv/1994/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só tem o placar e a cidade da final, sem data).
- Classificação calculada (sem fonte: as tabelas da página são as da 2ª rodada).
- jogos incompletos (só os resultados que a página traz)
- a 3ª rodada da 1ª fase só tem dois resultados ("Other known results") e a tabela da página é a depois da 2ª rodada
- tabela kaapv94:50 fora da conferência: tabela do grupo A depois da 2ª rodada (de 3): não é a final
- tabela kaapv94:55 fora da conferência: tabela do grupo B depois da 2ª rodada (de 5): não é a final

### 1995

- A fase final foi um triangular (Boavista da Praia, Académica Operária e Académica do Mindelo) com só um resultado conhecido (Boavista 1-0 Académica Operária): a página só diz "FC Boavista (Praia) won championship". Sem vice (a lista de campeões da RSSSF não tem); a ordem dos dois outros é a calculada.
- jogos incompletos (só os resultados que a página traz)
- a tabela dos grupos não tem os gols da 1ª rodada ("w/o goals rd 1"); dois jogos da fase final vêm sem resultado ("---") e ficam de fora
- W.O./pontos para o visitante — SC Atlético Académica do Mindelo (1995-06-04): lt

### 1996

- jogos incompletos (só os resultados que a página traz)
- três jogos da 2ª rodada da 1ª fase vêm sem resultado ("---") e ficam de fora

### 1997

- jogos incompletos (só os resultados que a página traz)
- a página só traz uma semifinal (ida e volta) e a final

### 1998

- A fase final é um quadrangular na RSSSF (a tabela da página, com 4 clubes); há fonte que a dá como triangular (pesquisa de 25/12). Fica a RSSSF.

### 1999

- W.O./pontos para o visitante — FC Ultramarina GD Amarante (s/d): lt
- W.O./pontos para o mandante — Académica Operária Nô Pintcha (s/d): bt
- W.O./pontos para o mandante — Onze Unidos Vulcânico do Fogo (s/d): bt

### 2000

- sem ocorrências

### 2001

- Artilheiro: nenhum. A Wikipédia en dá Di (Sporting da Praia), 9 gols, mas o Sporting da Praia não jogou a fase nacional de 2001 e a lista de artilheiros da RSSSF (kaapvtops) diz "not known": é erro da Wikipédia (os mesmos 9 gols do Di em 2002).

### 2002

- decidido fora de campo — Académico do Aeroporto Académica da Brava (2002-07-06): awarded 3-0; Académica dns

### 2003

- Divergência que fica (sem fonte do jogo que a resolva): Batuque FC 1-1 Cutelinho FC (18/5) na página, e as linhas da tabela dos dois fecham com 0-0 (7-3 e 7-4 de gols, um a menos para cada); a Wikipédia en tem o mesmo 1-1 e a mesma tabela, e a tabela depois da 3ª rodada (a kaapv03 no Wayback de 05/06/2003, pesquisa de 25/12) também fecha com 0-0. Fica o placar da página: as três são tabelas, nenhuma é o resultado do jogo.
- Semifinal Cutelinho FC x FC Ultramarina: abandonada a 0-2 aos 90' por agressão ao árbitro, 0-3 dado ao Ultramarina e o Cutelinho desclassificado; a volta não foi jogada ("n/p").
- tabela publicada x jogos — kaapv03:48: Cutelinho FC tabela [5, 3, 2, 0, 7, 3] jogos [5, 3, 2, 0, 8, 4] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — kaapv03:48: Batuque FC tabela [5, 3, 1, 1, 7, 4] jogos [5, 3, 1, 1, 8, 5] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- provável jogo da diferença: Batuque FC 1-1 Cutelinho FC (2003-05-18, kaapv03:66); com 0-0 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- corrigido — Cutelinho FC x FC Ultramarina (2003-07-12): a nota continua na linha de baixo ("awarded 0-3 and Cutelinho disqualified"): 0-3 dado ao Ultramarina, abandonado a 0-2 aos 90'
- decidido fora de campo — Cutelinho FC FC Ultramarina (2003-07-12): abandoned at 0-2 in 90' due to aggression towards referee; awarded 0-3 and Cutelinho disqualified
- não jogado — FC Ultramarina Cutelinho FC (2003-07-19)

### 2004

- sem ocorrências

### 2005

- não jogado — Flor Jovem da Calheta Paulense (2005-06-19)
- decidido fora de campo — Onze Unidos SC Morabeza (2005-06-18): awarded 3-0; Morabeza dns

### 2006

- sem ocorrências

### 2007

- sem ocorrências

### 2008

- Duas notas de placar da própria RSSSF: Desportivo Ribeira Brava 1-0 CD Corôa "also reported 2-0" e Fiorentina 1-2 Solpontense "also reported 1-4"; ficam os placares da página, que fecham com a tabela.
- decidido fora de campo — Sporting da Praia Académica do Fogo (2008-06-28): awarded 3-0, originally 0-1, Acad. Fogo fielded suspended player

### 2009

- Nota de placar da própria RSSSF: Académica Operária 0-1 Vulcânico do Fogo "also reported 0-4"; fica o placar da página, que fecha com a tabela.
- ogol: 36 jogos casados (edição 11075 do ogol, 36 jogos)

### 2010

- Scorpion Vermelho 2-0 Barreirense: a página diz "also reported 4-0" e o ogol dá 4-0; fica o 2-0, que fecha com a tabela da RSSSF (7-8 de gols do Scorpion Vermelho) e com a da Wikipédia en.
- SC Morabeza x Boavista da Praia: RSSSF 0-0, ogol 1-1; fica o da RSSSF, que fecha com a tabela (a da Wikipédia en também).
- O ogol põe a Académica da Boa Vista ("Académica Boa Vista") nos 7 jogos do Académico do Aeroporto (o campeão do Sal; mesmas datas e mesmos placares, os 5 do grupo B e as duas semifinais com o Boavista): ficam sem par no ogol; fica a RSSSF, cujas tabelas e participantes dão o Académico do Aeroporto ("Académico do Aeroporto (Espargos) (champions Sal)"); a pesquisa de 25/12 confirmou que é ele.
- Artilheiro: Fufuco (Boavista da Praia), 12 gols, pela lista de artilheiros da RSSSF (kaapvtops) e pelo Record de 10/07/2010 (https://www.record.pt/internacional/detalhe/boavista-da-praia-campeao-em-cabo-verde-451223); a Wikipédia en não tem o ano.
- O ogol troca o mandante e o visitante (mesma data, placar espelhado) em 1 jogo (Sporting da Boa Vista x Desportivo Ribeira Brava (2010-05-08)); fica o mando da RSSSF.
- ogol: 28 jogos casados (edição 15084 do ogol, 36 jogos)
- placar diferente no ogol — SC Morabeza x Boavista da Praia (2010-05-09): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Scorpion Vermelho x Barreirense do Maio (2010-05-22): RSSSF 2-0, ogol 4-0; fica o da RSSSF
- decidido fora de campo — Desportivo Ribeira Brava Barreirense do Maio (2010-06-05): awarded loss against both

### 2011

- ogol: 31 jogos casados (edição 22640 do ogol, 31 jogos)
- não jogado — Vulcânico do Fogo Sal-Rei FC (2011-06-11): cancelled

### 2012

- Artilheiro: Gerson (SC Atlético), 13 gols, pela Wikipédia en e pela lista de artilheiros da RSSSF (kaapvtops); a página da temporada só tem os artilheiros das ilhas.
- O ogol troca o mandante e o visitante (mesma data, placar espelhado) em 1 jogo (Académica do Fogo x Sporting da Praia (2012-05-19)); fica o mando da RSSSF.
- ogol: 35 jogos casados (edição 46717 do ogol, 36 jogos)
- decidido fora de campo — Paulense Académico 83 (2012-05-26): awarded 3-0; Académico 83 dns

### 2013

- ogol: 36 jogos casados (edição 57181 do ogol, 36 jogos)

### 2014

- Placar diferente no ogol em 2 jogos (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da página e com as da Wikipédia en.
- ogol: 36 jogos casados (edição 69774 do ogol, 36 jogos)
- placar diferente no ogol — Académica do Porto Novo x Sporting da Praia (2014-04-06): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Académica do Fogo x Académica Operária (2014-04-12): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- abandonado/suspenso, sem valer — Grémio Nhagar 0-0 Académica do Porto Novo (2014-04-19): 0-0, abd at half time due no police

### 2015

- O ogol dá Académico do Aeroporto 2-1 Sporting da Brava em 06/03 (dia e mês trocados); a RSSSF, 03/06: o jogo fica sem par no ogol.
- Artilheiro: Matxona (Boavista da Praia; "Matchona" na RSSSF), 6 gols, pela Wikipédia en e pela lista de artilheiros da RSSSF (kaapvtops); a página da temporada não tem o artilheiro da fase nacional.
- O ogol troca o mandante e o visitante (mesma data, placar espelhado) em 3 jogos (CS Mindelense x Boavista da Praia (2015-06-06); CS Mindelense x FC Derby (2015-07-04); FC Derby x CS Mindelense (2015-07-11)); fica o mando da RSSSF.
- ogol: 32 jogos casados (edição 82722 do ogol, 36 jogos)

### 2016

- Placar diferente no ogol em 1 jogo (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da página e com as da Wikipédia en.
- O ogol troca o mandante e o visitante (mesma data, placar espelhado) em 2 jogos (GD Varandinha x CS Mindelense (2016-06-18); CS Mindelense x GD Varandinha (2016-06-25)); fica o mando da RSSSF.
- ogol: 34 jogos casados (edição 97565 do ogol, 36 jogos)
- placar diferente no ogol — Sinagoga FC x Sporting da Brava (2016-05-15): RSSSF 2-3, ogol 1-3; fica o da RSSSF

### 2017

- Semifinal FC Ultramarina x CS Mindelense: a ida (27/6) não foi jogada (o estádio estava fechado; o 0-3 dado ao Mindelense foi revogado no recurso); a volta (2/7, 0-2) foi anulada; no novo jogo (13/8) o Mindelense não apareceu e foi desclassificado (W.O. para o Ultramarina); a última volta foi cancelada.
- ogol: 42 jogos casados (edição 105549 do ogol, 42 jogos)
- corrigido — FC Ultramarina x CS Mindelense (2017-08-13): o Mindelense não apareceu ("Mindelense dns; Mindelense disqualified"): W.O. para o Ultramarina, como o ogol ("WO")
- não jogado — FC Ultramarina CS Mindelense (2017-06-27): awarded 0-3; not played as stadium was locked and no keys were available; award revoked on appeal
- W.O./pontos para o mandante — FC Ultramarina CS Mindelense (2017-08-13): Mindelense dns; Mindelense disqualified
- anulado — CS Mindelense 0-2 FC Ultramarina (2017-07-02): annulled
- não jogado — CS Mindelense FC Ultramarina (s/d): cancelled due to disqualification Mindelense

### 2018

- Artilheiro: Cholote (Académica do Porto Novo; "Xolote" na pesquisa), 7 gols, pela página da temporada (kaapv2018) e pela lista de artilheiros da RSSSF (kaapvtops; outro autor); a Wikipédia en não tem o ano.
- Sporting da Praia x Vulcânico do Fogo, 4ª rodada do grupo C (28/4): a RSSSF põe o Sporting da Praia em casa (1-0); o Soccerway e o ogol, o Vulcânico do Fogo. Fica o mando da RSSSF (sem terceira fonte).
- O ogol troca o mandante e o visitante (mesma data, placar espelhado) em 6 jogos (Académica do Porto Novo x Académica da Praia (2018-04-14); Vulcânico do Fogo x Sporting da Praia (2018-04-22); Sporting da Praia x Vulcânico do Fogo (2018-04-28); Os Foguetões x Académica da Praia (2018-05-20); Académica da Praia x Os Foguetões (2018-05-27); CS Mindelense x Académica da Praia (2018-06-02)); fica o mando da RSSSF.
- ogol: 35 jogos casados (edição 123197 do ogol, 41 jogos)

### 2019

- ogol: 41 jogos casados (edição 132967 do ogol, 41 jogos)
- decidido fora de campo — Académica do Porto Novo CS Mindelense (2019-04-06): awarded 0-3; originally 0-0, Académica fielded two ineligible players

### 2022

- Placar diferente no ogol em 1 jogo (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da página.
- ogol: 41 jogos casados (edição 163892 do ogol, 41 jogos)
- placar diferente no ogol — CS Mindelense x Académica do Mindelo (2022-06-11): RSSSF 0-2, ogol 0-1; fica o da RSSSF

### 2023

- ogol: 41 jogos casados (edição 173815 do ogol, 41 jogos)

### 2024

- Placar diferente no ogol em 4 jogos (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da página.
- ogol: 41 jogos casados (edição 186069 do ogol, 41 jogos)
- placar diferente no ogol — Académica do Fogo x Juventude do Norte (2024-05-04): RSSSF 6-1, ogol 6-2; fica o da RSSSF
- placar diferente no ogol — Boavista da Praia x FC Derby (2024-05-04): RSSSF 2-0, ogol 3-0; fica o da RSSSF
- placar diferente no ogol — Académico do Aeroporto x Rosariense (2024-05-05): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Rosariense x Académico do Aeroporto (2024-06-15): RSSSF 1-0, ogol 0-0; fica o da RSSSF

### 2025

- Vice: Boavista da Praia (a lista da RSSSF e a final da página: Boavista 0-0 GD Palmeira, 3-4 nos pênaltis); a Wikipédia en dá o Sporting da Praia ("3-4"): fica a RSSSF.
- Placar diferente no ogol em 1 jogo (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da página.
- ogol: 35 jogos casados (edição 197237 do ogol, 35 jogos)
- placar diferente no ogol — Botafogo de São Filipe x Paulense (2025-05-24): RSSSF 0-1, ogol 0-2; fica o da RSSSF

### 2026

- ogol: 41 jogos casados (edição 207866 do ogol, 41 jogos)

