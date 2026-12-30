# Campeonato Turcomeno (`tkm-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/tkm-1/pacote/`, do código `coleta/tkm-1/` e do relatório `docs/coleta/tkm-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 34, de 1992 a 2026; 3 sem jogos.
- **Jogos:** 3740 (3664 com placar); **gols:** 11029; **gols com autor:** 2091 (19%); **cartões:** 0.
- **Clubes:** 33; **artilheiros:** 3 edições com artilheiro (3 linhas, com empates).
- **Classificação final:** 34 edições; **tabelas publicadas guardadas para conferência:** 340 linhas.
- **No banco:** ainda não; **último commit do pacote:** 4019502a.
- **Observação da competição:** Ýokary Liga (Türkmenistan 1. Toparlar), a liga nacional desde a independência, em 1992; o campeonato da RSS Turcomena (1937/38 a 1991), uma liga regional sem os clubes das divisões soviéticas, não entra

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 34. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, as 34 edições da Ýokary Liga desde a independência, da lista de campeões da RSSSF, `turkmchamp.html`). Não houve temporada 1997 nem 1999 separada (a liga passou para outono e primavera em 1997/98 e 1998/99 e voltou ao ano civil em 2000). Em fases: 1993 (primeira fase e os grupos do título e do rebaixamento) e 1997/98 (fase preliminar e campeonato), pelo `parte2.py`; 1995 e 1996 só com a tabela da fase final (que soma a primeira). Campeão: a lista da RSSSF; o vice, da tabela. Títulos: Altyn Asyr 8, Köpetdag 6, Nisa 4, Nebitçi 4, HTTU 4, Arkadag 4, FK Aşgabat 2, Şagadam 1, Ahal 1.

**Fontes:** RSSSF (`data/coleta/tkm-1/rsssf/`, pasta `tablest/`: uma página por temporada; de 1992 a 1994 a tabela de confrontos, sem datas; de 1996 a 1998/99 jogos soltos; de 2002 em diante as rodadas, com a data de 2002 e de 2004 em diante, e os autores de 2002 a 2007 e de 2025 e 2026); ogol (competição "liga-turcomenistao", id 1962, jogos de 2012 em diante, menos 2016; `data/coleta/tkm-1/ogol/` e `data/cache/ogol-tkm-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, em 2009 a 2011, 2013 a 2015 e de 2019 em diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/tkm-1/wikipedia/`); Soccerway (26/12/2026: os 90 jogos de 2010, `data/coleta/tkm-1/soccerway/`, só para o dia dos jogos de rodada com intervalo de datas; o arquivo dele começa em 2010; 30/12/2026: os 105 últimos jogos de 2022, para o dia incerto da D-246); Sport-Express de 20/08/1998 (a tabela final de 1997/98, `data/cache/se-tkm-1/`).

**Clubes:** 33, todos do Turcomenistão. Nome na grafia turcomena (Köpetdag, Nebitçi, Şagadam, Aşgabat), com a cidade quando o nome sozinho é genérico (Turan Daşoguz, Energetik Mary). Identidade pela regra D-29 a, pelos artigos dos clubes, pelas notas de troca de nome da RSSSF e pelo código do clube no ogol (motivos no `coleta/tkm-1/clubes_tkm.py`): Nebitçi = FC Balkan (2010 a 2018); Lebap = Exkavatorshchik-Lebap = Jeýhun = Garagum = Bagtyýarlyk = Bagtyýarlyk-Lebap; Turan Daşoguz = Zarya-MALS Dashkovuz = FK Daşoguz; Ahal = Akhal Akdashayak = Ahal Annau; HTTU = ITTU = Ýedigen; Asudalyk = Galkan; Büzmeýin = Sport Byuzmeyin = Bezmeyin; Pagtaçy Çärjew = Hlopkovik (confirmado em 24/12/2026); Balkan Nebit-Dag = Arlan = Shazada (1992, 1993 e o "Balkan" de 1997/98; decisão do Guilherme de 24/12/2026); separados: Khazar Türkmenbaşy (1992 e 1993) ≠ Şagadam (a RSSSF tem os dois em 1993, em divisões diferentes; decisão do Guilherme de 24/12/2026, com a nota nos dois), Dagdan e Köpetdag-2 (times B do Köpetdag), Balkan Nebit-Dag ≠ Nebitçi, Jeýhun Seýdi ≠ Lebap.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; de 2012 em diante a RSSSF dá os jogos dados sem gols ("awarded 0-0 win to X"), e a tabela conta a vitória sem os gols: o jogo fica sem placar, com o vencedor na observação; os W.O. da tabela de confrontos de 1992 e 1993 ("+:-") também; a derrota dada aos dois (2011) fica sem placar. Jogos: a RSSSF quando tem todos; o ogol em 2012 e 2015 (a RSSSF tem 143 e 179 dos jogos), com o placar e o mando da RSSSF onde ela fecha a tabela; a matriz da Wikipédia em 2011. Correções com prova em `coleta/tkm-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, a fase alcançada; 1997/98, a tabela final de 28 rodadas do Sport-Express de 20/08/1998 (D-285, decisão do Guilherme de 30/12/2026: o Dagdan, time B do Köpetdag, vice; o Nisa 3º; com a correção de digitação Şagadam 1-2-25). Pontos por vitória tirados da tabela (2 até 1994, 3 desde 1995). Rebaixado (revisão de 30/12/2026): o marcado na tabela ("Relegation play-off", com ou sem hífen, não conta), o "Relegated: X" de depois da tabela e o que outra fonte prova com a temporada seguinte confirmando (`explicacoes.REBAIXADO`); quem sai da liga sem rebaixamento fica com a nota do motivo, ou "sem fonte para o motivo". Artilheiro: a soma dos gols com autor quando ao menos 95% dos gols têm autor, ou a lista da página, sempre com a 2ª fonte que confere (D-75: a Wikipédia en em 2005, 2025 e 2026). D-246: o dia com "?" fica, com a nota; com o ogol e o Soccerway em dias diferentes, fica o da página. Datas (D-228, 25/12/2026): o jogo de rodada com intervalo de datas na RSSSF ("Round 4 [May 17,18]") fica sem data, com "data entre ... (a página dá só o intervalo)" na observação: 83 jogos (2008: 36, 2009: 38, 2010: 9), 75 sem data e 8 com o dia do Soccerway (2010: o mesmo mando e placar, dentro do intervalo).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 21.
- **Edições com alguma tabela divergente** (3; motivo no relatório, na edição): 1992, 2012, 2015.
- **Edições sem tabela para conferir** (10): 1995, 1996, 1997/98, 1998/99, 2000, 2001, 2002, 2004, 2006, 2008.
- **Edições com menos jogos que o esperado:** 1996 (4 de 127), 1997/98 (75 de 112), 1998/99 (52 de 144), 2002 (143 de 144), 2004 (121 de 180), 2006 (80 de 112), 2008 (85 de 110).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 7 | 561 | 0% | 0% | 21% | 0% | 0% | 0% | 6% | 0.0 |
| 2000s | 10 | 937 | 64% | 0% | 98% | 0% | 0% | 1% | 49% | 0.0 |
| 2010s | 10 | 1502 | 88% | 0% | 88% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 740 | 100% | 0% | 100% | 0% | 0% | 0% | 30% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 15 clubes
- 1993 a 1994: 10 clubes
- 1995: 6 clubes
- 1996: 8 clubes
- 1997/98: 11 clubes
- 1998/99: 9 clubes
- 2000: 11 clubes
- 2001 a 2002: 9 clubes
- 2003 a 2004: 10 clubes
- 2005: 9 clubes
- 2006 a 2007: 8 clubes
- 2008: 11 clubes
- 2009: 9 clubes
- 2010 a 2011: 10 clubes
- 2012: 9 clubes
- 2013 a 2016: 10 clubes
- 2017: 9 clubes
- 2018 a 2022: 8 clubes
- 2023 a 2024: 9 clubes
- 2025 a 2026: 8 clubes

**Pontos por vitória:**

- 1992 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1992 a 2026: Ýokary Liga <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1992: pontos corridos, 15 clubes
- 1993: primeira fase, segunda fase (2 grupos)
- 1994: pontos corridos, 10 clubes
- 1995: pontos corridos, 6 clubes (sem jogos: só a tabela final)
- 1996: pontos corridos, 8 clubes (jogos incompletos)
- 1997/98: fase preliminar, campeonato (jogos incompletos)
- 1998/99: pontos corridos, 9 clubes (jogos incompletos)
- 2000: pontos corridos, 11 clubes (sem jogos: só a tabela final)
- 2001: pontos corridos, 9 clubes (sem jogos: só a tabela final)
- 2002: pontos corridos, 9 clubes (jogos incompletos)
- 2003: pontos corridos, 10 clubes
- 2004: pontos corridos, 10 clubes (jogos incompletos)
- 2005: pontos corridos, 9 clubes
- 2006: pontos corridos, 8 clubes (jogos incompletos)
- 2007: pontos corridos, 8 clubes
- 2008: pontos corridos, 11 clubes (jogos incompletos)
- 2009: pontos corridos, 9 clubes
- 2010 a 2011: pontos corridos, 10 clubes
- 2012: pontos corridos, 9 clubes
- 2013 a 2016: pontos corridos, 10 clubes
- 2017: pontos corridos, 9 clubes
- 2018 a 2022: pontos corridos, 8 clubes
- 2023 a 2024: pontos corridos, 9 clubes
- 2025 a 2026: pontos corridos, 8 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1993: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 1997/98: Fase preliminar (liga); Campeonato (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 33 edições
- Sport-Express de 20/08/1998: 1 edições

**Observações das edições:**

- 1992: os W.O. da tabela de confrontos da RSSSF ("+:-" e "-:+") ficam sem placar, com o vencedor: a tabela final conta a vitória e não conta gols; a tabela de confrontos da RSSSF não fecha com a tabela final dela em 4 clubes, por 1 gol (3 no Nebitçi): o Nebitçi tem 96 gols pró na tabela e 93 nos confrontos, e o TSHT Aşgabat, o Lebap e o Umyt Baýramaly, 1 gol contra a mais na tabela (os três jogaram com o Nebitçi; três casas com 1 gol a menos para o Nebitçi, sem dizer quais); sem outra fonte (a tabela da Wikipédia é cópia da RSSSF, com o Büzmeýin 63-55 no lugar de 49-37), ficam os confrontos; 210 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1993: na classificação, o 5º (Turan Daşoguz, 23 pontos nas duas fases) fica acima do 6º (Balkan Nebit-Dag, 30): o 5º é o último do grupo do título e o 6º o primeiro do grupo do rebaixamento, como a RSSSF numera; classificação: o grupo do título (1º a 5º) e o do rebaixamento (6º a 10º), com os números das duas fases somados
- 1994: nenhum rebaixado (a liga cresceu: RSSSF, "No team relegated because of league expansion"); 90 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1995: a RSSSF e a Wikipédia só têm a tabela da segunda fase ("Second Stage Final Standings": 6 clubes, 32 jogos cada, com os da primeira fase somados); a primeira fase e os jogos não estão em nenhuma fonte
- 1996: campeonato não terminado: o Nisa foi aclamado campeão (RSSSF: "Championship not completely finished. Nisa were acclaimed champions"); a tabela é a da fase final dos 8 melhores, com os pontos da primeira fase somados (RSSSF: "8 best teams, 1st stage points count"); só os 4 jogos da 1ª rodada da fase final
- 1997/98: a classificação é a tabela final de 28 rodadas do Sport-Express de 20/08/1998 (D-285; TABELA_FINAL), e a RSSSF só tem a de 20 rodadas ("Final table unavailable"); a tabela da Wikipédia en (28 jogos por clube) é cópia do Sport-Express com o Nebitçi 43-38 e não fecha (100 vitórias para 99 derrotas, 386 gols pró para 376 contra); Fase preliminar: a RSSSF só tem os pontos (18 rodadas) e 5 jogos (a 15ª rodada); Campeonato: 70 dos 112 jogos na RSSSF; classificação: os 8 do campeonato pela tabela final dele (28 rodadas, do Sport-Express: a RSSSF só tem a tabela de 20 das 28 rodadas ("Final table unavailable"); a do Sport-Express é a continuação dela (nenhum número desce, e as 8 rodadas que faltam fecham: 29 vitórias e 29 derrotas, 119 gols pró e 119 contra; revisão de 30/12/2026, TKM1-004) e dá o Dagdan em 2º e o Nisa em 3º (do 4º ao 8º, a mesma ordem); as Wikipédias ru e en copiam o Sport-Express. Decisão do Guilherme de 30/12/2026 (D-285)), depois os eliminados na fase preliminar; vice: o Dagdan (time B do Köpetdag, clube à parte: D-51, D-69 a) pela tabela final de 28 rodadas do Sport-Express (D-285, decisão do Guilherme de 30/12/2026; TABELA_FINAL)
- 1998/99: a RSSSF só tem parte dos jogos ("Known scores", rodadas 7 a 9, 15 a 19 e 23 a 32 em parte) e vários resultados sem placar ("drw", "won", "lst" e as rodadas 20 a 22, 27 e 29 a 31 só com o resumo), que ficam de fora
- 2003: o Garagum foi suspenso depois do 2º turno, e todos os jogos dele no 3º e no 4º turnos foram dados 0-3 (RSSSF: "Garagum were suspended due to repeated failures to show up"); a RSSSF dá três dos quatro jogos entre Asudalyk e Şagadam com o Asudalyk em casa (o 3-0 dado da 6ª rodada, "for Shagadam's breach of regulations", o 0-2 da 15ª e o 2-2 da 33ª); um deve ter o mando trocado, sem dizer qual: fica como na RSSSF (a tabela fecha com os jogos)
- 2004: o Garagum Türkmenabat (o Lebap) desistiu antes do campeonato, por problemas financeiros (RSSSF)
- 2005: o Asudalyk desistiu antes do campeonato (RSSSF: "apparently withdrew")
- 2006: 3 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2007: 4 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2008: o Köpetdag desistiu antes do campeonato, por problemas financeiros; o Bagtyýarlyk (o Lebap, com o nome de julho em diante) desistiu no meio da temporada, e os jogos restantes dele foram dados 0-3 (RSSSF); a tabela da Wikipédia tem outros gols no FK Aşgabat (48-4) e no Şagadam (20-19); fica a da RSSSF; 36 jogo(s) de rodada com intervalo de datas na RSSSF (D-228): 36 sem data, com o intervalo na observação; 8 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2009: 38 jogo(s) de rodada com intervalo de datas na RSSSF (D-228): 38 sem data, com o intervalo na observação
- 2010: a tabela da Wikipédia dá 15 gols pró ao Şagadam, e a da RSSSF 12 (a da RSSSF fecha com os jogos); 1 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando); 9 jogo(s) de rodada com intervalo de datas na RSSSF (D-228): 1 sem data, com o intervalo na observação, e 8 com o dia do Soccerway, dentro do intervalo
- 2011: a RSSSF só tem a tabela, e o ogol não tem os jogos: os jogos são os das duas matrizes de resultados da Wikipédia (turnos 1 e 2, turnos 3 e 4), sem a data; FK Aşgabat x Altyn Asyr (7ª rodada) foi dado como derrota aos dois (RSSSF: "awarded a 0-0 loss to both"; Wikipédia: "Both credited with a forfeit"): fica sem placar; a RSSSF conta o FK Aşgabat x Altyn Asyr da 7ª rodada como derrota dos dois ("2 more losses than wins"), e a Wikipédia como empate com 1 ponto a menos para cada um: os pontos são os mesmos; fica a RSSSF
- 2012: a RSSSF dá o Şagadam x HTTU da 33ª rodada só com o vencedor ("Şagadam bt HTTU"; "[*] missing goals match rd 33"), e a tabela dela não conta os gols desse jogo: o jogo é o do ogol (1-0), com o qual o HTTU fica com 48-20 e o Şagadam com 43-39, como na tabela da Wikipédia; a tabela da Wikipédia tem outros gols no Lebap (30-69) e no FK Aşgabat (28-80); FK Aşgabat x Ahal (2012-04-10): corrigido: mando da RSSSF (Ahal 4-3 FK Aşgabat, 1ª rodada): o ogol dá FK Aşgabat 3-4 Ahal, e com ele o FK Aşgabat teria 3 dos 4 jogos do par em casa; com o da RSSSF, 2 em cada mando; Altyn Asyr x Ahal (2012-10-03): divergência: mando do ogol e do Soccerway (Altyn Asyr 2-2 Ahal); a RSSSF dá Ahal 2-2 Altyn Asyr (31ª rodada), e com o mando do ogol o Altyn Asyr fica com 3 dos 4 jogos do par em casa (os dois mandam os jogos em Aşgabat); Altyn Asyr x Şagadam: placar da RSSSF (o ogol dá 0-1); Şagadam x Lebap: placar da RSSSF (o ogol dá 1-1); HTTU x Nebitçi: placar da RSSSF (o ogol dá 1-3); Şagadam x Nebitçi: placar da RSSSF (o ogol dá 0-3); 67 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2013: a tabela da Wikipédia tem outros gols em 5 clubes (Nebitçi 86-25, Merw 52-37, Şagadam 44-54, Lebap 40-82, Talyp Sporty 22-108); fica a da RSSSF, que fecha com os jogos; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2014: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2015: a tabela da Wikipédia dá ao Ahal 16-10-10 e 67-54, e a da RSSSF 15-10-11 e 68-55; nos dois jogos em que a RSSSF fica sozinha (Ahal 0-1 Altyn Asyr em 24/6, do ogol e da matriz da Wikipédia en; Ahal 2-5 FK Aşgabat em 26/9, do ogol, da matriz e do Soccerway; revisão de 30/12/2026, TKM1-005), fica o placar da maioria: a tabela da RSSSF dá 1 gol a mais ao Ahal (pró e contra), 1 gol pró a mais ao Altyn Asyr e 1 gol contra a mais ao FK Aşgabat; a classificação fica a da RSSSF; Ahal x Altyn Asyr (2015-06-23): divergência: placar do ogol e da matriz da Wikipédia en (turnos 1 e 2: Ahal 0–1 Altyn Asyr); a RSSSF dá 0-2; a tabela da RSSSF (Ahal 68-55) fecha com os placares dela; com este, o Ahal fica com 67-54, como na tabela da Wikipédia; Ahal x FK Aşgabat (2015-09-25): divergência: placar do ogol, da matriz da Wikipédia en (turnos 3 e 4: Ahal 2–5 FK Aşgabat) e do Soccerway; a RSSSF dá 3-5; a tabela da RSSSF (Ahal 68-55) fecha com os placares dela; com este, o Ahal fica com 67-54, como na tabela da Wikipédia; Altyn Asyr x FK Aşgabat (2015-11-24): corrigido: placar da RSSSF e da matriz da Wikipédia en (turnos 3 e 4: Altyn Asyr 2–1 FK Aşgabat); o ogol e o Soccerway dão 3-1 (duas fontes contra duas: fica o da RSSSF, que fecha a tabela dela); Hazyna x Energetik Mary: placar da RSSSF (o ogol dá 4-1); 177 data(s) da RSSSF no lugar das do ogol (o dia seguinte nos jogos da noite)
- 2016: o HTTU, com o nome Ýedigen, desistiu depois da pausa do meio da temporada, e os jogos restantes dele foram dados como derrota sem gols (RSSSF: "withdrew after the mid-season break and had all remaining matches awarded technical losses against them"); a tabela da Wikipédia tem 35 jogos do Köpetdag (11-6-18) e 20 gols pró do Şagadam; fica a da RSSSF, que fecha com os jogos
- 2017: a tabela da Wikipédia tem 54 gols pró do Nebitçi e 89 contra do Turan Daşoguz; fica a da RSSSF, que fecha com os jogos; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2018: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2021: temporada curta (de outubro a dezembro, 14 rodadas); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 2 jogo(s) com o mando pela matriz da Wikipédia (a lista da RSSSF não diz o mando)
- 2022: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2023: o Arkadag, clube novo da cidade nova de Arkadag, manda os jogos em Aşgabat; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2024: o Energetik Mary desistiu ou foi excluído na metade da temporada, depois de 16 jogos, e fica na tabela sem posição (RSSSF: "-.", "withdrew or excluded at halfway stage"); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2025: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2026: a tabela da Wikipédia é de antes da última rodada (26 e 27 jogos por clube); fica a da RSSSF, que fecha com os jogos; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Altyn Asyr: 8
- Köpetdag: 6
- Nisa: 4
- Nebitçi: 4
- HTTU: 4
- Arkadag: 4
- FK Aşgabat: 2
- Şagadam: 1
- Ahal: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1992 | Köpetdag | Nebitçi |
| 1993 | Köpetdag | Büzmeýin |
| 1994 | Köpetdag | Nisa |
| 1995 | Köpetdag | Nisa |
| 1996 | Nisa | Köpetdag |
| 1997/98 | Köpetdag | Dagdan |
| 1998/99 | Nisa | Köpetdag |
| 2000 | Köpetdag | Nebitçi |
| 2001 | Nisa | Köpetdag |
| 2002 | Şagadam | Nisa |
| 2003 | Nisa | Nebitçi |
| 2004 | Nebitçi | Nisa |
| 2005 | HTTU | Gazçy Gazojak |
| 2006 | HTTU | Nebitçi |
| 2007 | FK Aşgabat | HTTU |
| 2008 | FK Aşgabat | HTTU |
| 2009 | HTTU | Nebitçi |
| 2010 | Nebitçi | Altyn Asyr |
| 2011 | Nebitçi | HTTU |
| 2012 | Nebitçi | Merw |
| 2013 | HTTU | Nebitçi |
| 2014 | Altyn Asyr | Ahal |
| 2015 | Altyn Asyr | Nebitçi |
| 2016 | Altyn Asyr | Nebitçi |
| 2017 | Altyn Asyr | Ahal |
| 2018 | Altyn Asyr | Ahal |
| 2019 | Altyn Asyr | Ahal |
| 2020 | Altyn Asyr | Ahal |
| 2021 | Altyn Asyr | Ahal |
| 2022 | Ahal | Altyn Asyr |
| 2023 | Arkadag | Altyn Asyr |
| 2024 | Arkadag | Ahal |
| 2025 | Arkadag | Ahal |
| 2026 | Arkadag | Altyn Asyr |

**Rebaixados marcados na classificação:** 9 em 5 edições (só onde a tabela publicada marca a queda); quem mais caiu: Talyp Sporty (2), Bereket Tejen (1), Jeýhun Seýdi (1), Arkaç Gyzylarbat (1), Umyt Baýramaly (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tkm-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **2003 · 1:** «Garagum   0-5 Misa» → «Garagum   0-5 Nisa»: "Misa" no lugar de "Nisa" (2ª volta: não há clube Misa; o Nisa é o único que falta jogar com o Garagum na rodada)
- **2006 · 1:** «Merw     awd Nebitçi           [awarded; Merw dns]» → «Merw     awd Nebitçi           [awarded 0-3; Merw dns]»: o jogo dado sem o placar (o Merw não compareceu): as páginas da RSSSF de 2002 a 2011 dão os jogos dados por 3-0 (a de 2005 conta os "AWARDED GOALS: 15" de 5 jogos), e o Nebitçi é o vencedor
- **2009 · 1:** «9.Bagtyýarlyk (Türkmenabat) 16   1  3 13   6-30   5» → «9.Bagtyýarlyk (Türkmenabat) 16   1  2 13   6-30   5»: a tabela da RSSSF dá ao Bagtyýarlyk (o Lebap) 1-3-13 em 16 jogos (17) e 5 pontos (1 vitória e 2 empates); os jogos da RSSSF e a tabela da Wikipédia dão 1-2-13

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 13)

- **1993:** na classificação, o 5º (Turan Daşoguz, 23 pontos nas duas fases) fica acima do 6º (Balkan Nebit-Dag, 30): o 5º é o último do grupo do título e o 6º o primeiro do grupo do rebaixamento, como a RSSSF numera
- **1992:** a tabela de confrontos da RSSSF não fecha com a tabela final dela em 4 clubes, por 1 gol (3 no Nebitçi): o Nebitçi tem 96 gols pró na tabela e 93 nos confrontos, e o TSHT Aşgabat, o Lebap e o Umyt Baýramaly, 1 gol contra a mais na tabela (os três jogaram com o Nebitçi; três casas com 1 gol a menos para o Nebitçi, sem dizer quais); sem outra fonte (a tabela da Wikipédia é cópia da RSSSF, com o Büzmeýin 63-55 no lugar de 49-37), ficam os confrontos
- **1997/98:** a classificação é a tabela final de 28 rodadas do Sport-Express de 20/08/1998 (D-285; TABELA_FINAL), e a RSSSF só tem a de 20 rodadas ("Final table unavailable"); a tabela da Wikipédia en (28 jogos por clube) é cópia do Sport-Express com o Nebitçi 43-38 e não fecha (100 vitórias para 99 derrotas, 386 gols pró para 376 contra)
- **2003:** a RSSSF dá três dos quatro jogos entre Asudalyk e Şagadam com o Asudalyk em casa (o 3-0 dado da 6ª rodada, "for Shagadam's breach of regulations", o 0-2 da 15ª e o 2-2 da 33ª); um deve ter o mando trocado, sem dizer qual: fica como na RSSSF (a tabela fecha com os jogos)
- **2008:** a tabela da Wikipédia tem outros gols no FK Aşgabat (48-4) e no Şagadam (20-19); fica a da RSSSF
- **2010:** a tabela da Wikipédia dá 15 gols pró ao Şagadam, e a da RSSSF 12 (a da RSSSF fecha com os jogos)
- **2011:** a RSSSF conta o FK Aşgabat x Altyn Asyr da 7ª rodada como derrota dos dois ("2 more losses than wins"), e a Wikipédia como empate com 1 ponto a menos para cada um: os pontos são os mesmos; fica a RSSSF
- **2012:** a RSSSF dá o Şagadam x HTTU da 33ª rodada só com o vencedor ("Şagadam bt HTTU"; "[*] missing goals match rd 33"), e a tabela dela não conta os gols desse jogo: o jogo é o do ogol (1-0), com o qual o HTTU fica com 48-20 e o Şagadam com 43-39, como na tabela da Wikipédia; a tabela da Wikipédia tem outros gols no Lebap (30-69) e no FK Aşgabat (28-80)
- **2013:** a tabela da Wikipédia tem outros gols em 5 clubes (Nebitçi 86-25, Merw 52-37, Şagadam 44-54, Lebap 40-82, Talyp Sporty 22-108); fica a da RSSSF, que fecha com os jogos
- **2015:** a tabela da Wikipédia dá ao Ahal 16-10-10 e 67-54, e a da RSSSF 15-10-11 e 68-55; nos dois jogos em que a RSSSF fica sozinha (Ahal 0-1 Altyn Asyr em 24/6, do ogol e da matriz da Wikipédia en; Ahal 2-5 FK Aşgabat em 26/9, do ogol, da matriz e do Soccerway; revisão de 30/12/2026, TKM1-005), fica o placar da maioria: a tabela da RSSSF dá 1 gol a mais ao Ahal (pró e contra), 1 gol pró a mais ao Altyn Asyr e 1 gol contra a mais ao FK Aşgabat; a classificação fica a da RSSSF
- **2016:** a tabela da Wikipédia tem 35 jogos do Köpetdag (11-6-18) e 20 gols pró do Şagadam; fica a da RSSSF, que fecha com os jogos
- **2017:** a tabela da Wikipédia tem 54 gols pró do Nebitçi e 89 contra do Turan Daşoguz; fica a da RSSSF, que fecha com os jogos
- **2026:** a tabela da Wikipédia é de antes da última rodada (26 e 27 jogos por clube); fica a da RSSSF, que fecha com os jogos

### Jogos do ogol com placar, mando ou data corrigidos, ou com divergência (com a prova) (`JOGO_CORRIGE`, 5)

- **2012 · 2012-04-10 · FK Aşgabat · Ahal:** [mandante = Ahal, visitante = FK Aşgabat, gm = 4, gv = 3] mando da RSSSF (Ahal 4-3 FK Aşgabat, 1ª rodada): o ogol dá FK Aşgabat 3-4 Ahal, e com ele o FK Aşgabat teria 3 dos 4 jogos do par em casa; com o da RSSSF, 2 em cada mando
- **2012 · 2012-10-03 · Altyn Asyr · Ahal:** [fixo = True] mando do ogol e do Soccerway (Altyn Asyr 2-2 Ahal); a RSSSF dá Ahal 2-2 Altyn Asyr (31ª rodada), e com o mando do ogol o Altyn Asyr fica com 3 dos 4 jogos do par em casa (os dois mandam os jogos em Aşgabat)
- **2015 · 2015-06-23 · Ahal · Altyn Asyr:** [fixo = True] placar do ogol e da matriz da Wikipédia en (turnos 1 e 2: Ahal 0–1 Altyn Asyr); a RSSSF dá 0-2; a tabela da RSSSF (Ahal 68-55) fecha com os placares dela; com este, o Ahal fica com 67-54, como na tabela da Wikipédia
- **2015 · 2015-09-25 · Ahal · FK Aşgabat:** [fixo = True] placar do ogol, da matriz da Wikipédia en (turnos 3 e 4: Ahal 2–5 FK Aşgabat) e do Soccerway; a RSSSF dá 3-5; a tabela da RSSSF (Ahal 68-55) fecha com os placares dela; com este, o Ahal fica com 67-54, como na tabela da Wikipédia
- **2015 · 2015-11-24 · Altyn Asyr · FK Aşgabat:** [gm = 2, gv = 1] placar da RSSSF e da matriz da Wikipédia en (turnos 3 e 4: Altyn Asyr 2–1 FK Aşgabat); o ogol e o Soccerway dão 3-1 (duas fontes contra duas: fica o da RSSSF, que fecha a tabela dela)

### Identidade dos clubes

Regras em `coleta/tkm-1/clubes_tkm.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga do Turcomenistão (Ýokary Liga): cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista
de campeões) aponta para um clube.

Nome de exibição: o nome do clube na grafia turcomena, com os diacríticos da Wikipédia e da RSSSF de 2006 em diante
(Köpetdag, Nebitçi, Şagadam, Aşgabat, Daşoguz) e sem o "FK"/"FC" (menos no FK Aşgabat, em que o nome é o da cidade), com
a cidade quando o nome sozinho é genérico ou já existe em outro país (Turan Daşoguz: há o Turan Tovuz do Azerbaijão;
Energetik Mary: há os Energetik de Mingəçevir e de Əli-Bayramlı), no padrão dos vizinhos ex-soviéticos (aze-1, uzb-1:
"Energetik Mingəçevir", "Neftchi Fergana"). As grafias mudam de fonte para fonte: a RSSSF usa a transliteração russa
até 2005 (Kopet-Dag Ashkhabad, Nebitchi Nebit-Dag, Shagadam Krasnovodsk, Jeykhun Charjou) e a turcomena depois (Köpetdag,
Nebitçi, Şagadam, com a cidade entre parênteses: "Nebitçi (Balkanabat)"); o ogol escreve sem diacríticos ("FK Sagadam",
"Nebitci FT", "Kopetdag FC"). A chave tira os diacríticos, a cidade entre parênteses e o "FK"/"FC"/"FT".

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/tkm-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas das
páginas da RSSSF ("Name changes before or during season", "renamed", "reverted to their former name"), pelo código do
clube no ogol e pelas tabelas dos artigos das temporadas (o artigo ligado a cada linha, casado com a tabela da RSSSF
pelos números):
- troca de nome, o mesmo clube:
  - Nebitçi = Nebitchi Nebit-Dag = Nebitçi Balkanabat (a cidade de Nebit-Dag passou a se chamar Balkanabat em 2000) =
    FC Balkan (de maio de 2010 a setembro de 2018: "In May 2010 the club changed its name to Balkan Balkanabat ... From
    September 2018 it again received the name Nebitchi") = Nebitçi de novo; o ogol tem o mesmo código (31452) para os
    dois nomes, e a lista de campeões da RSSSF conta um título só ("Balkan Balkanabat (includes Nebitçi Balkanabat)");
  - Köpetdag = Kopetdag Ashabad = Kopet-Dag Ashkhabad (o clube de 1947 das divisões soviéticas; desistiu em 2008 e voltou
    em 2016, "Köpetdag (Aşgabat) [P]");
  - Ahal = Akhal Akdashayak (1992; "disbanded" em 1993) = Akhal Ak-Dashayak (de volta em 1998/99) = Ahal Annau (2004 e
    2005) = Ahal (Ahalskaya oblast, Änew): o artigo "FC Ahal" conta a mesma história ("played in the top division of
    Turkmenistan in 1992, winning bronze ... the following year the team was disbanded. The returning season was 1998–99");
  - Merw = Merv Mary = FK Merv = FK Merw (o artigo "Merw Mary": "1990-until now – Merw Mary");
  - Turan Daşoguz = Zarya-MALS Dashkovuz (1992) = Dashkovuz Tashauz (1993) = Turan Tashauz/Dashhowuz (1994 a 2009) = FK
    Daşoguz (2010 a 2015: "Turan (Daşoguz) were renamed FK Daşoguz during the season") = Turan (2016 e 2017: "FK Daşoguz
    reverted to their former name Turan"); as notas da RSSSF de 1993, 1994, 2010 e 2016 e o artigo "FC Daşoguz";
  - Lebap = Lebap Chardzhou = Exkavatorshchik-Lebap (1996) = Jeykhun Charjou/Türkmenabat (de 1997/98 a 2001: "Lebap
    Charjou changed name to Jeykhun Charjou during the winter break") = Garagum Türkmenabat (2002 a 2004: "Jeykhun renamed
    Garagum"; desistiu em 2004) = Lebap (2008) = Bagtyýarlyk (de julho de 2008 a 2009) = Lebap (2010 a 2012:
    "Bagtyýarlyk reverted to their former name Lebap") = Bagtyýarlyk-Lebap (2013 e 2014); o artigo "FC Lebap" conta a
    linha inteira ("has taken part in the championship of Turkmenistan since 1992 ... From 1996 the club added
    Eskavatorshik to their name ... Jeyhun ... Since 2002, the club has been called Garagum ... did not participate in the
    championship of Turkmenistan until 2008 ... Bagtyyarlyk-Lebap"); ≠ Jeýhun Seýdi (1992, o clube de Seýdi);
  - Şagadam = Shagadam Krasnovodsk/Turkmenbashi (na 2ª divisão em 1993; na 1ª de 1994 em diante); o Khazar de 1992 e
    1993 é outro clube (separados, abaixo);
  - Balkan Nebit-Dag = Arlan Nebit-Dag (1992) = Shazada Nebit-Dag (1992 até 1/7/1993) = Balkan Nebit-Dag (de 1/7/1993 a
    1998; na 1ª divisão em 1992, 1993 e 1997/98, o "Balkan" da fase preliminar): decisão do Guilherme de 24/12/2026, pela
    "История футбольных клубов" (lena-dvorkina.narod.ru, Turkmen.html, cópia do Archive de 2016), que traz o bloco
    «Балкан» (Небит-Даг) 1992-1998 com os nomes «Арлан» (1992), «Шазада» (1992 até 01/07/1993) e «Балкан» (01/07/1993 a
    1998), e pela RSSSF de 1993 ("Arlan Nebit-Dag to Shazada Nebit-Dag to Balkan Nebit-Dag"); o "disappeared" da RSSSF
    de 1994 é a saída da 1ª divisão, e não o fim do clube; fica o último nome; não é o Nebitçi/FC Balkan, que a mesma
    fonte põe à parte (o bloco «Балкан» (Балканабад), o ex-Nebitchi);
  - Büzmeýin = Sport Byuzmeyin (1992) = Byuzmeyin (1993: "Sport Byuzmeyin to Byuzmeyin") = Bezmeyin/Bezmein (de 1995 a
    1997/98);
  - Nisa = Nissa Ashabad (1994, "apparently newly formed"; o artigo: "founded 1994") = Nisa-Çandybil (2006);
  - HTTU = ITTU Aşgabat (2004; "ITTU stands for International Turkish-Turkmen University") = HTTU Aşgabat ("Halkara
    Türkmen Türk Uniwersitedi") = Ýedigen (2016: "HTTU (Aşgabat) were renamed Ýedigen"; o artigo "FC HTTU", fundado em
    2003); fica o nome HTTU, o dos quatro títulos na lista de campeões da RSSSF e da Wikipédia;
  - Asudalyk = Galkan Ashgabat (2000 a 2002: "Galkan renamed Asudalyk; they represent the police");
  - Pagtaçy Çärjew = Khlopkovik/Hlopkovik Chardzhou (1994) = Pakhtachi Charjou (1996, "Pagatchi" na lista da 1ª rodada):
    "hlopkovik" (russo) e "pagtaçy" (turcomeno) são a mesma palavra ("cotonicultor"), na mesma cidade; confirmado em
    24/12/2026 pela "История футбольных клубов" (lena-dvorkina.narod.ru, Turkmen.html, cópia do Archive de 2016): um
    clube só, «Пахтачи» (Чарджоу) 1993-1996, com o nome «Хлопковик» em 1993 e 1994 e «Пахтачи» em 1996;
  - Babadaýhan = Gaiya Babadayhan (1993, na 2ª divisão; 1994: "Gaiya Babadayhan to Babadayhan");
  - Energetik Mary = Energetik (Mary) da RSSSF (2015 a 2024; o artigo "FC Energetik Mary": fundado em 2010 como Kuwwat,
    Mary GES em 2014, Energetik em 2015; as tabelas da Wikipédia de 2015 a 2018 ligam ao redirecionamento "FC Energetik
    Türkmenbaşy", que é o mesmo artigo: o clube fica na vila de Türkmenbaşy, na província de Mary).
- separados:
  - Dagdan ≠ Köpetdag ("Dagdan is in fact Kopet-Dag's B-team", 1997/98; jogou a 1ª divisão de 1997/98 a 2000) ≠
    Köpetdag-2 (o outro time do Köpetdag na fase preliminar de 1997/98, que tinha também o Dagdan);
  - Khazar Türkmenbaşy (Khazar Krasnovodsk em 1992, Khazar Turkmenbashi em 1993) ≠ Şagadam: decisão do Guilherme de
    24/12/2026. A RSSSF de 1993 (turkm93) tem no mesmo ano o "Khazar Turkmenbashi", 7º da 1ª divisão, e o "Shagadam
    Turkmenbashi", 7º da 2ª, com as trocas de nome separadas ("Khazar Krasnovodsk to Khazar Turkmenbashi" e "Shagadam
    Krasnovodsk to Shagadam Turkmenbashi"), e diz para 1994 que "Balkan, Khazar, Kolkozchi and TSHT disappeared, and
    were replaced by ... Shagadam Turkmenbashi (7th in the 1st division)"; a "История футбольных клубов" (Turkmen.html,
    cópia do Archive de 2016) traz dois clubes, o «Хазар» (Красноводск/Туркменбашы) de 1992 e 1993 e o «Шагадам»
    (Туркменбашы), com "1993 — ФК «Шагадам» впервые выступил в чемпионате". Dois times no mesmo ano não são troca de
    nome: o Shagadam ficou com a vaga, e não com o clube. Contra: as Wikipédias en ("Şagadam FK": "In 1992, until June,
    they were playing under the name Neftyanik and then – Hazar. In August 1993 the club was renamed Şagadam") e ru
    põem o Hazar na história do Şagadam, sem explicar os dois times de 1993; a nota vai na classificação dos dois
    (explicacoes.NOTA_CLUBE);
  - Balkan Nebit-Dag ≠ Nebitçi/FC Balkan;
  - Altyn Asyr (fundado em 2008), FK Aşgabat (2006), Talyp Sporty (2007), Gara Altyn (2008; em 2011 "was called Balkan in
    the first round"), Hazyna (2015, extinto em 2016) e Arkadag (fundado em 2023: "Arkadag are a newly founded club from
    the new city of Arkadag") são clubes novos, sem ligação com os antigos;
  - Jeýhun Seýdi (1992) ≠ Lebap; Ýalkym Gazojak (fase preliminar de 1997/98) ≠ Gazçy Gazojak (2003 a 2005), sem fonte que
    ligue os dois.
```

## 8. O que não deu para coletar

- **Fora do pacote:** o campeonato da RSS Turcomena (1937/38 a 1991: uma liga regional, sem os clubes que jogavam as divisões soviéticas), a copa, a supercopa, a copa da federação e a Birinji Liga (2ª divisão).
- **Edições sem jogos:** 3 (1995, 2000, 2001).
- **Edições sem jogos** (3): 1995, 2000, 2001.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Faltam jogos em 1995, 2000 e 2001 (só há a tabela final), em 1996 (4 de 127), 1997/98 (80, sem a tabela final), 1998/99 (52 de 144) e em 2002, 2004, 2006 e 2008 (143/144, 121/180, 80/112, 85/110). Procurados em 26/12/2026, sem achar os jogos: ogol (nada antes de 2012), Wikipédia ru (só tabelas; os confrontos de 1997/98 e 1998/99 são cópia da RSSSF), KLISF (fora do ar), footballfacts (sem a liga), transfermarkt (sem a liga) e Soccerway (só desde 2010). Resolveria a imprensa turcomena da época.
- 1992: a tabela de confrontos dá 3 gols a menos ao Nebitçi do que a tabela final (três casas com 1 gol a menos, sem saber quais). A tabela da Wikipédia ru (93-12) é a soma dos confrontos, sem fonte, e não decide. 2003: um dos três Asudalyk x Şagadam com o Asudalyk em casa deve ter o mando trocado. Resolveria um jornal da época ou o KLISF (fora do ar em 26/12/2026).
- Sem cartões em nenhuma temporada e sem autores de 2008 a 2024. A RSSSF não os dá. As fichas do ogol vêm sem autores e sem cartões (amostra de 18 fichas, de 2012 a 2024, em 26/12/2026). O transfermarkt não tem a liga. O Soccerway só dá o placar. Resolveria o site da federação ou a imprensa turcomena, jogo a jogo.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tkm-1.md`):

- TKM1-001 (alta) B rebaixados — 2002: A RSSSF dá "9.Akhal Ak-Dashayak ... Relegation play-off" ("no direct relegation, the bottom team to play promotion/relegation games with the first (very amateur) league winners") e o Ahal Ak-Dashayak joga 2003 (turkm03, 
- TKM1-002 (media) B rebaixados — 1997/98; 2006; 2010; 2014; 2015: 1997/98: a própria RSSSF, depois da tabela, "Relegated: Bezmeyin / Promoted: Akhal Ak-Dashayak and Turan Tashauz" (a Wikipédia ru pinta o Büzmeýin de vermelho). 2006, 2010, 2014, 2015: a Wikipédia en marca "R"/"relegated
- TKM1-003 (baixa) B saídas sem nota — 1992; 1993; 1994; 1996; 2000; 2003; 2005; 2008; 2011; 2016; 2017: RSSSF: 1992 Akhal "withdrew from the 1993 championship"; 1993 "Balkan, Khazar, Kolkozchi, and TSHT disappeared" (a Wikipédia en marca os 4 como "R"); 2017 Wikipédia en "Exceptionally there will be no relegation". Herdado
- TKM1-004 (alta) A vice / B classificação — 1997/98: Tabela final de 28 rodadas do Sport-Express de 20/08/1998: Köpetdag 75, Dagdan 64, Nisa 60, Nebitçi 41 (43-48), Lebap 29, Büzmeýin 26, Merw 24, Şagadam 5 (1-2-24: digitação, 1-2-25 fecha). Conferida pela revisão: cada li
- TKM1-005 (media) C placares — 2015: Fonte nova, Soccerway: Ahal 2-5 FK Aşgabat (26/09) e Altyn Asyr 3-1 FK Aşgabat (25/11), como o ogol. A matriz da Wikipédia en (que a coleta tem e não cita nessa correção) dá Ahal 0–1 Altyn Asyr no 1º turno e Ahal 2–5 FK 
- TKM1-006 (baixa) C datas (D-246) — 2007; 2008; 2022: D-246: "data incerta (a página: 09/12?)". A coleta já disse que a D-246 falta nestas ligas (bloco de regras comuns). | SUGESTÃO: nota da D-246 nos jogos desses cabeçalhos; fonte: https://www.rsssf.org/tablest/turkm2022.h
- TKM1-007 (baixa) D artilheiros (D-75) — 2005: D-75: artilheiro só com duas fontes que se conferem. Wikipédia en e ru de 2005 não têm a lista. | SUGESTÃO: tirar o artilheiro de 2005 (ou deixar com nota "só a RSSSF; a soma dos gols com autor dá 27") até uma 2ª fonte; 
- TKM1-008 (baixa) C mando — 2012: Soccerway (fonte nova) dá Altyn Asyr 2-2 Ahal em 03/10/2012, como o ogol: duas fontes contra a lista da RSSSF; o Altyn Asyr fica com 3 dos 4 jogos do par em casa (comum quando os dois jogam em Aşgabat). | SUGESTÃO: volta

## 10. Arquivos e comandos

Código em `coleta/tkm-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga do Turcomenistão no ogol ("liga-turcomenistao", id 1962) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Turcomenistão para data/coleta/tkm-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/tkm-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga do Turcomenistão pela lista da RSSSF (data/coleta/tkm-1/rsssf/turkmchamp.html, de |
| `clubes_tkm.py` | Identidade dos clubes da liga do Turcomenistão (Ýokary Liga): cada grafia de cada fonte (RSSSF, ogol, Wikipédia, lista |
| `explicacoes.py` | Correções e casos especiais da liga do Turcomenistão, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Turcomenistão, já com o nome de exibição dos clubes (clubes_tkm.py). A |
| `importar.py` | Monta o pacote do Campeonato Turcomeno (tkm-1, Ýokary Liga) em data/coleta/tkm-1/pacote/. Cópia adaptada do |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Turcomenistão (data/coleta/tkm-1/rsssf/, pasta tablest/ da RSSSF; a temporada de |
| `parte2.py` | Temporadas da liga do Turcomenistão em fases, pela página da RSSSF (o mesmo mecanismo do coleta/vie-1/parte2.py, com |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/tkm-1.md) a partir do pacote e de data/coleta/tkm-1/conferencia_detalhe.json. |
| `soccerway.py` | Soccerway (D-228, 26/12/2026): os jogos de 2010 da página de resultados |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/tkm-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-tkm-1/`.
- Pacote: `data/coleta/tkm-1/pacote/`; relatório: `docs/coleta/tkm-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tkm-1/baixar_ogol.py
python coleta/tkm-1/baixar_rsssf.py
python coleta/tkm-1/baixar_wikipedia.py
python coleta/tkm-1/importar.py
python coleta/tkm-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py tkm-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

