# Campeonato Cabo-Verdiano (`cpv-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/cpv-1/pacote/`, do código `coleta/cpv-1/` e do relatório `docs/coleta/cpv-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 45, de 1976 a 2026; 0 sem jogos.
- **Jogos:** 992 (969 com placar); **gols:** 2530; **gols com autor:** 252 (10%); **cartões:** 0.
- **Clubes:** 68; **artilheiros:** 14 edições com artilheiro (14 linhas, com empates).
- **Classificação final:** 45 edições; **tabelas publicadas guardadas para conferência:** 305 linhas.
- **No banco:** ainda não; **último commit do pacote:** ccb16f587.
- **Observação da competição:** Campeonato nacional de Cabo Verde (a fase nacional, o torneio entre os campeões das ilhas) de 1976 a 2026, como a lista de campeões da RSSSF depois da independência e a federação: 45 campeões. A era colonial (1953 a 1974), 1975, 1978 (final não jogada), 1979, 1982, 1986 e 2020 e 2021 (canceladas) ficam de fora, e também os campeonatos das ilhas. Até 1998, só parte dos jogos (às vezes só a final).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional de Cabo Verde (cpv-1): de 1976 a 2026, como a lista de campeões da RSSSF depois da
independência (tablesk/kaapvchamp.html, "after independence") e a federação (fcf.cv/cn-senior-palmares).

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12/2026, opção A em todas as decisões): 45 edições, todas
com campeão.
- A era colonial (1952/53 a 1973/74, 16 títulos que a RSSSF chama de "official titles", só o campeão) fica de fora, como
  a federação ("A FCF reconhece apenas os palmarés a partir de 1976"); os títulos "unofficial" de 1938/39 a 1950 também.
- Só a fase nacional (o torneio entre os campeões das ilhas). Os campeonatos regionais das ilhas, a Taça Nacional, a
  Supertaça e os torneios ficam de fora.
- Rótulo em ano civil (1976 ... 2026): a fase nacional é jogada dentro de um ano (de abril a outubro), como a federação,
  o ogol, a Wikipédia en e a fr e as páginas da RSSSF até 2001; a lista da RSSSF usa duas metades ("1975/76" é a de
  1976).
- Ficam de fora: 1975, 1979, 1982 e 1986 (sem disputa); 1978 (a final nacional não foi jogada: "not awarded"); 2020 e
  2021 (canceladas sem jogos, Covid-19); 2026/27 (em andamento).
- De 1976 a 1998 a RSSSF tem só parte dos jogos (às vezes só a final): entra o que ela tem. Jogo sem placar ("---")
  fica de fora; "bt"/"lt" (só o vencedor) e "drw" (empate) entram sem placar.
- 1993: a 2ª mão da final (Boavista x Académica do Sal, 2-2) foi abandonada por invasão de campo: entra como abandonado;
  o título é da Académica do Sal.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (kaapv76 ... kaapv99, kaapv00 ... kaapv09, kaapv2010 ...
kaapv2026), recortada na seção "Campeonato Nacional" / "National Championship" (ler_rsssf.secao e FIM_SEMPRE: o fim é
o começo dos campeonatos das ilhas, da Taça ou de outro torneio). 1977 não tem página (404): a final vem da lista e da
federação (fcf.cv/1977/), como a ida da final de 1991 (explicacoes.EXTRAS). O ogol ("Liga Cabo Verde") tem os jogos de 2009 a 2026: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 45, de 1976 a 2026, como a lista de campeões da RSSSF depois da independência (`kaapvchamp.html`, "after independence": 45 títulos) e a federação (fcf.cv, palmarés desde 1976): todas com campeão. Rótulo em ano civil (a lista da RSSSF usa duas metades: "1975/76" é a de 1976). Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, com o vice; a fase nacional das páginas de temporada: de 1976 a 1998 só parte dos jogos, às vezes só a final; 1977 sem página; a lista de artilheiros, kaapvtops); ogol (Liga Cabo Verde: os jogos de 2009 a 2026, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; as tabelas dos artigos de temporada, 3ª fonte; a lista de artilheiros); a federação (fcf.cv/<ano>/, no Wayback de 07/2026: só a final, placar e cidade; pesquisa de 25/12): a final de 1977, a ida da final de 1991 e o placar da volta da final de 1976.

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; a ilha entre colchetes da RSSSF separa as Académicas e os outros nomes repetidos. Regras em `coleta/cpv-1/clubes_cpv.py`. Identidades confirmadas na pesquisa de 25/12: a "Académica [Santo Antão]" de 1997 = Académica do Porto Novo; Desportivo da Praia = GDC Praia; Desportivo Ribeira Brava = CD e GD Ribeira Brava; Os Sanjoanenses = "Sanjoanense" de 2002; Juventude do Sal (1976, 1999, 2012); a "Académica Boa Vista" do ogol em 2010 = Académico do Aeroporto.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória nos anos antigos). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 26.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2003.
- **Edições sem tabela para conferir** (18): 1976, 1977, 1980, 1981, 1983, 1984, 1985, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 2 | 8 | 75% | 0% | 0% | 0% | 25% | 0% | 0% | 0.0 |
| 1980s | 8 | 32 | 56% | 0% | 38% | 0% | 0% | 0% | 30% | 0.0 |
| 1990s | 10 | 75 | 45% | 0% | 83% | 0% | 1% | 0% | 8% | 0.0 |
| 2000s | 10 | 304 | 100% | 0% | 100% | 0% | 0% | 0% | 21% | 0.0 |
| 2010s | 10 | 374 | 100% | 0% | 99% | 0% | 0% | 0% | 3% | 0.0 |
| 2020s | 5 | 199 | 100% | 0% | 100% | 0% | 0% | 0% | 2% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1976: 4 clubes
- 1977 a 1981: 2 clubes
- 1983: 4 clubes
- 1984: 8 clubes
- 1985: 5 clubes
- 1987: 3 clubes
- 1988: 4 clubes
- 1989: 3 clubes
- 1990 a 1992: 2 clubes
- 1993: 3 clubes
- 1994 a 1995: 9 clubes
- 1996: 7 clubes
- 1997: 3 clubes
- 1998: 4 clubes
- 1999: 8 clubes
- 2000 a 2001: 7 clubes
- 2002: 9 clubes
- 2003 a 2004: 11 clubes
- 2005: 12 clubes
- 2006: 11 clubes
- 2007 a 2010: 12 clubes
- 2011: 11 clubes
- 2012 a 2024: 12 clubes
- 2025: 10 clubes
- 2026: 12 clubes

**Pontos por vitória:**

- 1976 a 1996: 2
- 1997 a 2026: 3

**Nome oficial:**

- 1976 a 2026: Campeonato Nacional

**Formato** (fases na ordem, do edicoes.csv):

- 1976: jogos incompletos (só os resultados que a página traz)
- 1977: jogos incompletos (só a final)
- 1980 a 1997: jogos incompletos (só os resultados que a página traz)
- 1998: fase final
- 1999 a 2000: 2 grupos + mata-mata
- 2001 a 2002: pontos corridos
- 2003 a 2016: 2 grupos + mata-mata
- 2017 a 2024: 3 grupos + mata-mata
- 2025 a 2026: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 1976: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1983: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1984: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1985: Eliminatórias (mata_mata, jogo_unico); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1987: Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 1988: Quartas de final (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1993: Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 1994: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 1995: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1996: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1997: Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 1999: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2000: Primeira fase (grupos, 2 grupos); Final (mata_mata, ida_volta)
- 2003: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2004: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2005: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2006: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2007: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2008: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2009: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2010: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2011: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2012: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2013: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2014: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2015: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2016: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2017: Primeira fase (grupos, 3 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, ida_volta)
- 2018: Primeira fase (grupos, 3 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2019: Primeira fase (grupos, 3 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2022: Primeira fase (grupos, 3 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2023: Primeira fase (grupos, 3 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2024: Primeira fase (grupos, 3 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2025: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2026: Primeira fase (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 29 edições
- calculada com os jogos que a página traz: 15 edições
- calculada com os jogos da lista de campeões da RSSSF e da federação: 1 edições

**Observações das edições:**

- 1977: a RSSSF não tem a página da temporada (kaapv77 dá 404): a final (CS Mindelense 2-0 Sporting da Praia no Mindelo, Sporting 2-0 Mindelense na Praia, 4-3 nos pênaltis para o Mindelense) vem da lista de campeões da RSSSF ("2-0 0-2 [4-3 pen]") e da federação (fcf.cv/1977/: o mando e a cidade), sem data
- 1980: a página só traz a final (jogo único)
- 1981: a página só traz a final (ida e volta)
- 1983: a página só traz as quartas de final da Académica Operária (o jogo abandonado e o replay), a semifinal e a final
- 1984: a 2ª mão da 1ª fase de Barreirense x Sporting da Praia vem sem resultado ("-") e fica de fora; os outros três jogos da volta só com o vencedor ("bt", "lt")
- 1985: a página só traz um jogo de cada fase do Sporting da Praia (preliminar, quartas, semifinal e final)
- 1987: a página só traz uma semifinal (só o vencedor, "bt") e a final
- 1988: as semifinais vêm sem resultado ("--- ---") e ficam de fora; a página traz as quartas de final do Boavista e a final
- 1989: a página só traz a semifinal (Académica do Mindelo x CS Mindelense); a final (Académica do Mindelo x SC Santa Maria, "bt" na lista) fica de fora, sem o mando nem o placar
- 1990: a página só traz a final (ida e volta)
- 1991: a página só traz a volta da final (1-0); a ida (Sporting da Praia 0-0 Desportivo Ribeira Brava, na Praia, sem data) vem da lista da RSSSF ("0-0 1-0") e da federação (fcf.cv/1991/, o mando)
- 1992: a página só traz a final (ida e volta)
- 1993: a página só traz uma semifinal e a final; a 2ª mão da final foi abandonada a 2-2 por invasão de campo ("match abandoned due to protests and pitch invasion after Zé di Letcha scored for 2-2"): entra como abandonada; o título é da Académica do Sal (RSSSF, federação, Wikipédia en, pt e fr)
- 1994: a 3ª rodada da 1ª fase só tem dois resultados ("Other known results") e a tabela da página é a depois da 2ª rodada
- 1995: a tabela dos grupos não tem os gols da 1ª rodada ("w/o goals rd 1"); dois jogos da fase final vêm sem resultado ("---") e ficam de fora
- 1996: três jogos da 2ª rodada da 1ª fase vêm sem resultado ("---") e ficam de fora
- 1997: a página só traz uma semifinal (ida e volta) e a final

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- CS Mindelense: 13
- Sporting da Praia: 10
- Boavista da Praia: 4
- FC Derby: 3
- GD Palmeira: 3
- Académica do Mindelo: 2
- CD Travadores: 2
- Botafogo de São Filipe: 1
- Académica Operária: 1
- Académica do Sal: 1
- GD Amarante: 1
- Onze Unidos: 1
- Académico do Aeroporto: 1
- Sal-Rei FC: 1
- Académica da Praia: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1976 | CS Mindelense | Botafogo de São Filipe |
| 1977 | CS Mindelense | Sporting da Praia |
| 1980 | Botafogo de São Filipe | CS Mindelense |
| 1981 | CS Mindelense | Botafogo de São Filipe |
| 1983 | Académica Operária | FC Derby |
| 1984 | FC Derby | Académica do Sal |
| 1985 | Sporting da Praia | SC Morabeza |
| 1987 | Boavista da Praia | SC Atlético |
| 1988 | CS Mindelense | Sporting da Praia |
| 1989 | Académica do Mindelo | SC Santa Maria |
| 1990 | CS Mindelense | Desportivo da Praia |
| 1991 | Sporting da Praia | Desportivo Ribeira Brava |
| 1992 | CS Mindelense | CD Travadores |
| 1993 | Académica do Sal | Boavista da Praia |
| 1994 | CD Travadores | SC Atlético |
| 1995 | Boavista da Praia | — |
| 1996 | CD Travadores | FC Ultramarina |
| 1997 | Sporting da Praia | CS Mindelense |
| 1998 | CS Mindelense | Sporting da Praia |
| 1999 | GD Amarante | Vulcânico do Fogo |
| 2000 | FC Derby | Académica Operária |
| 2001 | Onze Unidos | Académica do Sal |
| 2002 | Sporting da Praia | Batuque FC |
| 2003 | Académico do Aeroporto | FC Ultramarina |
| 2004 | Sal-Rei FC | Académica da Praia |
| 2005 | FC Derby | Sporting da Praia |
| 2006 | Sporting da Praia | Académico do Aeroporto |
| 2007 | Sporting da Praia | Académica do Mindelo |
| 2008 | Sporting da Praia | FC Derby |
| 2009 | Sporting da Praia | Académica da Praia |
| 2010 | Boavista da Praia | Sporting da Praia |
| 2011 | CS Mindelense | Sporting da Praia |
| 2012 | Sporting da Praia | SC Atlético |
| 2013 | CS Mindelense | Académica do Porto Novo |
| 2014 | CS Mindelense | Académica do Fogo |
| 2015 | CS Mindelense | FC Derby |
| 2016 | CS Mindelense | Académica do Porto Novo |
| 2017 | Sporting da Praia | FC Ultramarina |
| 2018 | Académica da Praia | CS Mindelense |
| 2019 | CS Mindelense | GD Oásis Atlântico |
| 2022 | Académica do Mindelo | GD Palmeira |
| 2023 | GD Palmeira | Académica do Mindelo |
| 2024 | Boavista da Praia | FC Derby |
| 2025 | GD Palmeira | Boavista da Praia |
| 2026 | GD Palmeira | CS Mindelense |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cpv-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **kaapv2017 · 203:** «[tba]» → «[date unknown]»: a data "[tba]" do jogo cancelado era lida como autores do jogo de cima

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 3)

- **1976 · kaapv76:37:** [vale o placar de campo, gm = 0, gv = 3, nota = , obs = placar da lista de campeões da RSSSF e da federação (a página só diz "lt")] a página só diz que o Botafogo perdeu ("lt"); o placar (0-3) vem da lista de campeões da RSSSF ("0-0 3-0") e da federação (fcf.cv/1976/: "Mindelense 3-0 Botafogo", em São Filipe); a Wikipédia en também ("0–0, 3–0"). A página põe o jogo na Cidade da Praia e a federação em São Filipe: sem cidade no pacote
- **2003 · kaapv03:140:** [oficial = (0, 3), nota = abandoned at 0-2 in 90' due to aggression towards referee; awarded 0-3 and Cutelinho disqualified] a nota continua na linha de baixo ("awarded 0-3 and Cutelinho disqualified"): 0-3 dado ao Ultramarina, abandonado a 0-2 aos 90'
- **2017 · kaapv2017:196:** [wo_m] o Mindelense não apareceu ("Mindelense dns; Mindelense disqualified"): W.O. para o Ultramarina, como o ogol ("WO")

### Jogos acrescentados à mão (a página traz em texto corrido) (`EXTRAS`, 3)

- **1977:** CS Mindelense 2-0 Sporting da Praia (Final, rsssf:kaapvchamp:51 fcf:1977 (https://fcf.cv/1977/)) 1ª mão da final, sem data: lista de campeões da RSSSF ("2-0 0-2") e federação (mando e cidade)
- **1977:** Sporting da Praia 2-0 CS Mindelense (Final, rsssf:kaapvchamp:51 fcf:1977 (https://fcf.cv/1977/)) 2ª mão da final, sem data: lista de campeões da RSSSF ("2-0 0-2 [4-3 pen]") e federação (mando, cidade e os pênaltis, 4-3 para o Mindelense); a Wikipédia pt também
- **1991:** Sporting da Praia 0-0 Desportivo Ribeira Brava (Final, rsssf:kaapvchamp:65 fcf:1991 (https://fcf.cv/1991/)) 1ª mão da final, sem data: lista de campeões da RSSSF ("0-0 1-0") e federação (mando e cidade)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **1994 · kaapv94:50:** tabela do grupo A depois da 2ª rodada (de 3): não é a final
- **1994 · kaapv94:55:** tabela do grupo B depois da 2ª rodada (de 5): não é a final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 33)

- **2025:** Vice: Boavista da Praia (a lista da RSSSF e a final da página: Boavista 0-0 GD Palmeira, 3-4 nos pênaltis); a Wikipédia en dá o Sporting da Praia ("3-4"): fica a RSSSF.
- **2025:** Placar diferente no ogol em 1 jogo (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da página.
- **1983:** Vice: FC Derby (a lista da RSSSF, a final da página, Académica Operária 2-0 Derby, e a federação); a Wikipédia en dá o CS Mindelense: fica a RSSSF.
- **1983:** Quartas de final: o 1º jogo da Académica Operária com o SC Morabeza foi abandonado na prorrogação, a 0-0, por falta de luz ("abd aet due poor light"); o replay (0-0) foi decidido nos pênaltis.
- **1995:** A fase final foi um triangular (Boavista da Praia, Académica Operária e Académica do Mindelo) com só um resultado conhecido (Boavista 1-0 Académica Operária): a página só diz "FC Boavista (Praia) won championship". Sem vice (a lista de campeões da RSSSF não tem); a ordem dos dois outros é a calculada.
- **2003:** Divergência que fica (sem fonte do jogo que a resolva): Batuque FC 1-1 Cutelinho FC (18/5) na página, e as linhas da tabela dos dois fecham com 0-0 (7-3 e 7-4 de gols, um a menos para cada); a Wikipédia en tem o mesmo 1-1 e a mesma tabela, e a tabela depois da 3ª rodada (a kaapv03 no Wayback de 05/06/2003, pesquisa de 25/12) também fecha com 0-0. Fica o placar da página: as três são tabelas, nenhuma é o resultado do jogo.
- **2003:** Semifinal Cutelinho FC x FC Ultramarina: abandonada a 0-2 aos 90' por agressão ao árbitro, 0-3 dado ao Ultramarina e o Cutelinho desclassificado; a volta não foi jogada ("n/p").
- **2008:** Duas notas de placar da própria RSSSF: Desportivo Ribeira Brava 1-0 CD Corôa "also reported 2-0" e Fiorentina 1-2 Solpontense "also reported 1-4"; ficam os placares da página, que fecham com a tabela.
- **2009:** Nota de placar da própria RSSSF: Académica Operária 0-1 Vulcânico do Fogo "also reported 0-4"; fica o placar da página, que fecha com a tabela.
- **2010:** Scorpion Vermelho 2-0 Barreirense: a página diz "also reported 4-0" e o ogol dá 4-0; fica o 2-0, que fecha com a tabela da RSSSF (7-8 de gols do Scorpion Vermelho) e com a da Wikipédia en.
- **2010:** SC Morabeza x Boavista da Praia: RSSSF 0-0, ogol 1-1; fica o da RSSSF, que fecha com a tabela (a da Wikipédia en também).
- **2010:** O ogol põe a Académica da Boa Vista ("Académica Boa Vista") nos 7 jogos do Académico do Aeroporto (o campeão do Sal; mesmas datas e mesmos placares, os 5 do grupo B e as duas semifinais com o Boavista): ficam sem par no ogol; fica a RSSSF, cujas tabelas e participantes dão o Académico do Aeroporto ("Académico do Aeroporto (Espargos) (champions Sal)"); a pesquisa de 25/12 confirmou que é ele.
- **2010:** Artilheiro: Fufuco (Boavista da Praia), 12 gols, pela lista de artilheiros da RSSSF (kaapvtops) e pelo Record de 10/07/2010 (https://www.record.pt/internacional/detalhe/boavista-da-praia-campeao-em-cabo-verde-451223); a Wikipédia en não tem o ano.
- **2014:** Placar diferente no ogol em 2 jogos (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da página e com as da Wikipédia en.
- **2015:** O ogol dá Académico do Aeroporto 2-1 Sporting da Brava em 06/03 (dia e mês trocados); a RSSSF, 03/06: o jogo fica sem par no ogol.
- **2015:** Artilheiro: Matxona (Boavista da Praia; "Matchona" na RSSSF), 6 gols, pela Wikipédia en e pela lista de artilheiros da RSSSF (kaapvtops); a página da temporada não tem o artilheiro da fase nacional.
- **2012:** Artilheiro: Gerson (SC Atlético), 13 gols, pela Wikipédia en e pela lista de artilheiros da RSSSF (kaapvtops); a página da temporada só tem os artilheiros das ilhas.
- **2018:** Artilheiro: Cholote (Académica do Porto Novo; "Xolote" na pesquisa), 7 gols, pela página da temporada (kaapv2018) e pela lista de artilheiros da RSSSF (kaapvtops; outro autor); a Wikipédia en não tem o ano.
- **2018:** Sporting da Praia x Vulcânico do Fogo, 4ª rodada do grupo C (28/4): a RSSSF põe o Sporting da Praia em casa (1-0); o Soccerway e o ogol, o Vulcânico do Fogo. Fica o mando da RSSSF (sem terceira fonte).
- **2001:** Artilheiro: nenhum. A Wikipédia en dá Di (Sporting da Praia), 9 gols, mas o Sporting da Praia não jogou a fase nacional de 2001 e a lista de artilheiros da RSSSF (kaapvtops) diz "not known": é erro da Wikipédia (os mesmos 9 gols do Di em 2002).
- **1976:** Final: a federação (fcf.cv/1976/) dá a 2ª mão, Mindelense 3-0 Botafogo, em São Filipe; a página da RSSSF, na Cidade da Praia. O placar (0-3, Botafogo em casa) é o da lista de campeões da RSSSF e o da federação.
- **1977:** Final pela lista de campeões da RSSSF ("2-0 0-2 [4-3 pen]") e pela federação (fcf.cv/1977/: o mando, a cidade e os pênaltis), sem data; a Wikipédia pt também. Classificação: o campeão e o vice da final.
- **1981:** A federação (fcf.cv/1981/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só tem o placar e a cidade da final, sem data).
- **1990:** A federação (fcf.cv/1990/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só tem o placar e a cidade da final, sem data).
- **1991:** Final: a ida (Sporting da Praia 0-0 Desportivo Ribeira Brava, na Praia, sem data) pela lista de campeões da RSSSF ("0-0 1-0") e pela federação (fcf.cv/1991/); a volta (1-0, 4/8) é a da página. Onde a federação diverge da página na final, fica a RSSSF.
- **1993:** A federação (fcf.cv/1993/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só tem o placar e a cidade da final, sem data).
- **1994:** A federação (fcf.cv/1994/) dá a final diferente da página da RSSSF; ficam os jogos da RSSSF (a federação só tem o placar e a cidade da final, sem data).
- **1994:** Classificação calculada (sem fonte: as tabelas da página são as da 2ª rodada).
- **1998:** A fase final é um quadrangular na RSSSF (a tabela da página, com 4 clubes); há fonte que a dá como triangular (pesquisa de 25/12). Fica a RSSSF.
- **2016:** Placar diferente no ogol em 1 jogo (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da página e com as da Wikipédia en.
- **2022:** Placar diferente no ogol em 1 jogo (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da página.
- **2024:** Placar diferente no ogol em 4 jogos (lista abaixo): fica o da RSSSF, que fecha com as tabelas dos grupos da página.
- **2017:** Semifinal FC Ultramarina x CS Mindelense: a ida (27/6) não foi jogada (o estádio estava fechado; o 0-3 dado ao Mindelense foi revogado no recurso); a volta (2/7, 0-2) foi anulada; no novo jogo (13/8) o Mindelense não apareceu e foi desclassificado (W.O. para o Ultramarina); a última volta foi cancelada.

### Identidade dos clubes

Regras em `coleta/cpv-1/clubes_cpv.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Cabo Verde: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("CS Mindelense", "Sporting da Praia", "Académico
  do Aeroporto").
- A RSSSF põe a ilha entre colchetes depois do nome ("Académica [Sal]", "CS Mindelense [São Vicente]"); o ler_rsssf a
  troca por parênteses e as regras usam a ilha: há uma Académica em quase toda ilha.
- As Académicas (decisão 7 do escopo, opção A: quatro clubes distintos, como a RSSSF, a federação e a Wikipédia pt):
  Académica Operária (Sal-Rei, Boa Vista; "Académica (Sal-Rei) [Boa Vista]", campeã de 1983; "Associação Académica e
  Operária da Boa Vista", "Académica da Boa Vista") é outro clube que o Sal-Rei FC (Sport Sal-Rei Clube, campeão de
  2004); a Académica do Sal (Espargos; "Académica (Espargos) [Sal]", campeã de 1993, "Associação Académica do Sal") é
  outro clube que o Académico do Aeroporto (Espargos; "Académico do Sal", "Académico [Sal]", campeão de 2003). E mais:
  Académica do Mindelo, da Praia, do Fogo (São Filipe), da Brava, da Calheta (Maio) e do Porto Novo (Santo Antão Sul; a
  "Académica [Santo Antão]" de 1997, antes da divisão da ilha em duas zonas, é ela, a única Académica de Santo Antão no
  campeonato).
- Os que mudaram de nome ou têm nome longo são um só: Desportivo da Praia = Grupo Desportivo e Cultural da Praia (1990;
  "Champions Santiago Sul: Grupo Desportivo e Cultural da Praia", 2016, que joga como "Desportivo da Praia"); Desportivo
  Ribeira Brava = CD Ribeira Brava = GD Ribeira Brava (São Nicolau); Os Sanjoanenses (Ribeira das Patas, Porto Novo) =
  "Sanjoanense [Santo Antão]" (2002); Vulcânico do Fogo = Vulcânicos (São Filipe); Juventude do Sal = "Juventude" (1976,
  campeão do Sal) = "FC Juventude" (2012, "champions Sal"); Juventude do Norte = Juventude Clube do Norte (João Galego,
  Boa Vista).
- Confirmadas na pesquisa de pendências de fonte (25/12/2026): a "Académica [Santo Antão]" de 1997 = Académica do Porto
  Novo; Desportivo da Praia = GDC Praia; Desportivo Ribeira Brava = CD e GD Ribeira Brava; Os Sanjoanenses =
  "Sanjoanense" de 2002; a Juventude do Sal (1976, 1999, 2012); a "Académica Boa Vista" do ogol em 2010 = Académico do
  Aeroporto.
- Separados (sem nota que os ligue): o Beira-Mar da Ribeira Grande (Santo Antão Norte, 2006) e o Beira-Mar do Tarrafal
  (Chão Bom, Santiago Norte, 2015); a Juventude do Sal e a Juventude da Furna (Brava, 2013); o Benfica de Santa Cruz
  (Santiago Norte, 2011) e o CD Benfica da Brava (Nossa Senhora do Monte, 2026).
- Nomes curtos que dependem da edição (Edicao.nomes no edicoes.py): "Académica" sozinha é a Académica Operária em 1999 e
  2000 e a Académica do Sal em 2001 (as tabelas das páginas dão a ilha); "Académico" sozinho é o Académico do Aeroporto;
  "Desportivo" sozinho (2005) é o Desportivo Estância Baixo (a tabela: "Desportivo Estância Baixo [Boa Vista]").
- Nomes do ogol: "Acad. Porto Novo", "Atl. São Nicolau", "Est. Amadores", "Ajax da Calheta" (o AJAC, 2017), "Académica do
  Maio" (a Académica da Calheta, 2014), "Varandinha do Tarrafal", "Sanjoanenses Porto Novo". Em 2010 o ogol põe a
  "Académica Boa Vista" nos jogos do Académico do Aeroporto: esses jogos ficam sem par (explicacoes.py).
- Nomes que outro pacote já usa para outro clube ganham a cidade ou a ilha: "Barreirense do Maio" (o Barreirense de
  Portugal, por-1) e "CS Marítimo do Porto Novo" (o Marítimo da Venezuela, ven-1).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial e os títulos não oficiais de 1938/39 a 1950, 1975, 1979, 1982 e 1986 (sem disputa), 1978, 2020 e 2021 (canceladas sem jogos), 2026/27 (em andamento), os campeonatos das ilhas, a Taça Nacional, a Supertaça e os torneios.
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1976 a 1997 pela fase nacional da página de cada temporada da RSSSF, com parte dos jogos: em vários anos só a final (1980, 1981, 1990, 1991, 1992), uma semifinal e a final (1987, 1993, 1997) ou poucos jogos (1983, 1985, 1988, 1989); 1977 sem página (só o campeão e o vice da lista); 1995 sem vice (o triangular final só tem um resultado). Fonte que resolveria: o arquivo da Federação Cabo-Verdiana de Futebol (fcf.cv) ou a imprensa (Inforpress, A Semana).
- Decisões do Guilherme (23/12, opção A em todas): a era colonial (1952/53 a 1973/74) fora; só a fase nacional, sem os campeonatos das ilhas; ano civil; 1978 (final não jogada) fora; 2020 e 2021 (canceladas) fora; 1993 com a 2ª mão da final abandonada e a Académica do Sal campeã; quatro clubes distintos (Académica Operária, Sal-Rei FC, Académica do Sal e Académico do Aeroporto).
- 2003 com uma divergência pequena (Batuque FC 1-1 Cutelinho FC: a tabela fecha com 0-0; a Wikipédia en copia os dois; sem terceira fonte); 1976 com o placar da volta da final (0-3) pela lista da RSSSF e pela Wikipédia en (a página só diz "lt"); 1994 com a classificação calculada (as tabelas da página são as da 2ª rodada).
- Artilheiros com duas fontes em 10 anos (COD1-009; 2001, 2012, 2015 e 2018 só numa fonte); autores dos gols só em uns 250 gols (2001, 2005 e finais); cartões, nenhum.
- 1977 sem página da RSSSF: a final (2-0 e 0-2, 4-3 nos pênaltis para o Mindelense) entrou pela lista de campeões da RSSSF e pela federação (fcf.cv/1977/: mando e cidade), sem data; a ida da final de 1991 (0-0) também, e a volta da final de 1976 (0-3) tem a fonte "lista RSSSF + FCF". Artilheiros com duas fontes em 14 anos (2012 e 2015 pela kaapvtops e pela Wikipédia en; 2010 pela kaapvtops e pelo Record; 2018 pela kaapv2018 e pela kaapvtops); o de 2001 da Wikipédia (Di) é erro e fica fora. Identidades confirmadas (pesquisa de 25/12): Académica [Santo Antão] 1997 = Académica do Porto Novo; Desportivo da Praia = GDC Praia; Desportivo Ribeira Brava = CD e GD; Os Sanjoanenses; Juventude do Sal; a "Académica Boa Vista" do ogol em 2010 = Académico do Aeroporto. O ogol troca o mando em 13 jogos (2010 a 2018): em 10 a Wikipédia en confirma a RSSSF; fica a RSSSF. Ainda sem fonte: 2003 Batuque 1-1 Cutelinho (as tabelas fecham com 0-0), 2018 Sporting x Vulcânico (28/4, mando), finais de 1981, 1990, 1991, 1993 e 1994 com a FCF divergente, 1994 calculada, 1995 sem vice.

## 10. Arquivos e comandos

Código em `coleta/cpv-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato nacional de Cabo Verde no ogol ("Liga Cabo Verde") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional de Cabo Verde para data/coleta/cpv-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato de Cabo Verde, em inglês ("Cape Verdean Football |
| `clubes_cpv.py` | Identidade dos clubes de Cabo Verde: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional de Cabo Verde (cpv-1): de 1976 a 2026, como a lista de campeões da RSSSF depois da |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional de Cabo Verde, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional de Cabo Verde e grava o pacote em data/coleta/cpv-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato nacional de Cabo Verde: o trecho da fase nacional ("Campeonato Nacional", |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py; o ogol tem os jogos de Cabo Verde de 2009 |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas dos artigos de temporada da Wikipédia em inglês (data/coleta/cpv-1/wikipedia/en_<temporada>.txt: "1999 Cape |

- Fontes baixadas: `data/coleta/cpv-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/cpv-1/pacote/`; relatório: `docs/coleta/cpv-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/cpv-1/baixar_ogol.py
python coleta/cpv-1/baixar_rsssf.py
python coleta/cpv-1/baixar_wikipedia.py
python coleta/cpv-1/importar.py
python coleta/cpv-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py cpv-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

