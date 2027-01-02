# Campeonato Quirguiz (`kgz-1`) — documentação

Gerado por `python coleta/comum-asia/documentar.py` a partir do pacote `data/coleta/kgz-1/pacote/`, do código `coleta/kgz-1/` e do relatório `docs/coleta/kgz-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 35, de 1992 a 2026; 0 sem jogos.
- **Jogos:** 4200 (4173 com placar); **gols:** 13731; **gols com autor:** 5205 (38%); **cartões:** 0.
- **Clubes:** 72; **artilheiros:** 27 edições com artilheiro (30 linhas, com empates).
- **Classificação final:** 35 edições; **tabelas publicadas guardadas para conferência:** 414 linhas.
- **No banco:** ainda não; **último commit do pacote:** 806ffd5f.
- **Observação da competição:** Top Liga / Premier League / Jogorku Liga, a liga nacional desde a independência, em 1992; o campeonato da RSS Quirguiz (1934 a 1991), um torneio regional sem os clubes das divisões soviéticas, não entra

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```

```

**Edições:** 35. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1992 a 2026, as 35 edições da liga desde a independência, da lista de campeões da RSSSF, `kyrgchamp.html`). Em fases, pelo `parte2.py`: 1995 (zonas A e B e segunda fase), 1998 (zonas Norte e Sul e fase final), 2003 (zonas Norte e Sul e grupo final), 2006 (grupos A e B e fase final), 2009 (fase regular e grupo do título) e 2013 e 2014 (primeira fase e grupos do título e do rebaixamento, com os pontos somados). Desempates do título numa fase própria: 1996, 2006, 2008 e 2009 (jogo de ouro) e 2005 (play-off). Campeão: a lista da RSSSF; o vice, da tabela. Títulos: Dordoi Bishkek 13, Alga Bishkek 5, Alay Osh 4, Dinamo Bishkek 3, Abdysh-Ata Kant 3, Kant-Oil Kant 2, Bars Issyk-Kul 2, Metallurg Kadamjay 1, Zhashtyk-Ak-Altyn Kara-Suu 1, Neftchi Kochkor-Ata 1.

**Fontes:** RSSSF (`data/coleta/kgz-1/rsssf/`, pasta `tablesk/`: uma página por temporada; de 1992 a 1996 a tabela de confrontos, sem datas; de 1997 em diante as rodadas, com a data de 1998 em diante quase sempre, e os autores de 1997 a 2009, em 2022 e em 2025 e 2026); ogol (competição "liga-quirguizistao", id 1528, jogos em 2010 a 2013 e de 2016 em diante; `data/coleta/kgz-1/ogol/` e `data/cache/ogol-kgz-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela e, em 2009, 2011 e de 2013 a 2025, a matriz de resultados; os artigos dos clubes, em `data/coleta/kgz-1/wikipedia/`).

**Clubes:** 72, todos do Quirguistão. Nome na grafia inglesa da Wikipédia (Dordoi, Alay, Abdysh-Ata), com a cidade quando o nome sozinho é genérico ou já existe em outro país (Neftchi Kochkor-Ata, Energetik Kara-Kul, Lokomotiv Jalal-Abad). Identidade pela regra D-29 a, pelos artigos dos clubes ("Name history"), pelas notas de troca de nome da RSSSF e pela contagem de títulos da RSSSF (motivos no `coleta/kgz-1/clubes_kgz.py`): Alga Bishkek = Alga-RIIF (1993, o time principal, campeão) = Alga-PVO = SKA-PVO = SKA-Shoro = Shoro-SKA, de 1992 a 2005; refundações, outro clube (decisão do Guilherme de 24/12/2026, com a nota nos dois): Alga (2010), recriado em 2010, e Ala-Too (2012), revivido como time B do Dordoi, ≠ Ala-Too Naryn (1992); o Alga (1993) é o segundo time do Alga em 1993; Dordoi Bishkek = Dordoy Naryn = Dordoy-Dinamo Naryn; Dinamo Bishkek = Dinamo-Oil = CAG-Dinamo-MVD = CAG-Dinamo = Erkin Farm = Dinamo-Polyot = Dinamo MVD (2012); Alay Osh = Alai Osh (1992 a 1995) ≠ Dinamo-UVD Osh (Dinamo Osh, Dinamo-Alay) ≠ SKA-Alay Osh (Alai Gulcha); Kyrgyzaltyn = KVT Khimik = KVT Dinamo = Bakay = Jayil Baatyr = Khimik = Kara-Balta; FC Jalal-Abad = Kokart = Dinamo Jalal-Abad = Dinamo KPK = Kambar-Ata; Shakhtyor Kyzyl-Kiya = Semetey; separados: Metallurg Kadamjay ≠ Semetey, OshMU ≠ Aldiyer Kurshab, Zhashtyk Osh ≠ Zhashtyk-Ak-Altyn, Lokomotiv Jalal-Abad ≠ FC Jalal-Abad.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; os W.O. da tabela de confrontos ("+:-") como 3-0, como as tabelas contam (menos na primeira fase de 1995, em que a tabela não conta os gols: o jogo fica sem placar, com o vencedor); a vitória dada sem gols ("awarded 0-0 win", 2026; "awarded a 0-0 loss", 2007) e o resultado sem placar ("bt", 1998, `vit_m`) ficam sem placar, com o vencedor na observação; a derrota dada aos dois (1994, 2004) fica sem placar. Jogos: a RSSSF, com o ogol completando o que falta (2018 e 2026, um jogo cada) e o mando do ogol onde a lista da RSSSF repete o mando do par (5 jogos, em 2012, 2024 e 2026). Correções com prova em `coleta/kgz-1/explicacoes.py`. Classificação: a tabela final da RSSSF, com o campeão em cima; nas temporadas em fases, a fase alcançada. Pontos por vitória tirados da tabela (2 até 1994, 3 desde 1995). Rebaixado: o marcado na tabela, conferido contra a temporada seguinte (quem caiu e ficou na 1ª divisão fica com a marca e a nota, D-319). Artilheiro só com duas fontes que batem no nome e nos gols (D-75): a soma dos gols com autor (ao menos 95% dos gols com autor) conferida com a Wikipédia ru ou o transfermarkt, ou as listas da RSSSF e da Wikipédia ru, ou as Wikipédias en e ru (D-312). Grafias do mesmo autor no mesmo clube e temporada juntas (acento, caixa, apóstrofo, hífen; o sobrenome sozinho com o nome do único com aquele sobrenome no clube).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 28.
- **Edições com alguma tabela divergente** (4; motivo no relatório, na edição): 1995, 1996, 1998, 2003.
- **Edições sem tabela para conferir** (3): 1999, 2000, 2001.
- **Edições com menos jogos que o esperado:** 1996 (133 de 132), 1999 (92 de 132), 2000 (70 de 132), 2001 (65 de 112), 2005 (87 de 86), 2006 (101 de 100), 2008 (73 de 72), 2009 (85 de 84).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 8 | 1313 | 0% | 0% | 30% | 0% | 0% | 0% | 25% | 0.0 |
| 2000s | 10 | 1103 | 78% | 0% | 68% | 0% | 0% | 15% | 65% | 0.0 |
| 2010s | 10 | 789 | 99% | 0% | 51% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 995 | 100% | 0% | 100% | 0% | 0% | 40% | 56% | 0.0 |

Árbitro: só onde a fonte tem (na J1, na observação de cada jogo). Estatísticas (chutes, faltas, escanteios) não são coletadas.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 12 clubes
- 1993: 17 clubes
- 1994: 14 clubes
- 1995: 16 clubes
- 1996: 12 clubes
- 1997: 10 clubes
- 1998: 20 clubes
- 1999 a 2000: 12 clubes
- 2001: 8 clubes
- 2002: 10 clubes
- 2003: 18 clubes
- 2004: 10 clubes
- 2005: 8 clubes
- 2006: 11 clubes
- 2007 a 2009: 9 clubes
- 2010 a 2011: 6 clubes
- 2012 a 2014: 8 clubes
- 2015: 6 clubes
- 2016: 7 clubes
- 2017: 6 clubes
- 2018 a 2021: 8 clubes
- 2022 a 2024: 10 clubes
- 2025: 14 clubes
- 2026: 16 clubes

**Pontos por vitória:**

- 1992 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1992 a 2009: Kyrgyzstan League <ano>
- 2010 a 2013: Premier League <ano>
- 2014 a 2024: Top Liga <ano>
- 2025 a 2026: Jogorku Liga <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1992: pontos corridos, 12 clubes
- 1993: pontos corridos, 17 clubes
- 1994: pontos corridos, 14 clubes
- 1995: primeira fase (2 grupos), segunda fase
- 1996: pontos corridos, 12 clubes, com desempate do título
- 1997: pontos corridos, 10 clubes
- 1998: primeira fase (2 grupos), fase final
- 1999 a 2000: pontos corridos, 12 clubes (jogos incompletos)
- 2001: pontos corridos, 8 clubes (jogos incompletos)
- 2002: pontos corridos, 10 clubes
- 2003: primeira fase (2 grupos), fase final
- 2004: pontos corridos, 10 clubes
- 2005: pontos corridos, 8 clubes, com desempate do título
- 2006: primeira fase (2 grupos), fase final, com desempate do título
- 2007: pontos corridos, 9 clubes
- 2008: pontos corridos, 9 clubes, com desempate do título
- 2009: fase regular, grupo do título, com desempate do título
- 2010 a 2011: pontos corridos, 6 clubes
- 2012: pontos corridos, 8 clubes
- 2013 a 2014: primeira fase, segunda fase (2 grupos) com os pontos da primeira
- 2015: pontos corridos, 6 clubes
- 2016: pontos corridos, 7 clubes
- 2017: pontos corridos, 6 clubes
- 2018 a 2021: pontos corridos, 8 clubes
- 2022 a 2024: pontos corridos, 10 clubes
- 2025: pontos corridos, 14 clubes
- 2026: pontos corridos, 16 clubes

**Fases e grupos de cada edição com mais de uma fase:**

- 1995: Primeira fase (grupos, 2 grupos); Segunda fase (liga)
- 1996: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 1998: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2003: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2005: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 2006: Primeira fase (grupos, 2 grupos); Fase final (liga); Desempate do título (mata_mata, jogo_unico)
- 2008: Liga (liga); Desempate do título (mata_mata, jogo_unico)
- 2009: Fase regular (liga); Grupo do título (liga); Desempate do título (mata_mata, jogo_unico)
- 2013: Primeira fase (liga); Segunda fase (grupos, 2 grupos)
- 2014: Primeira fase (liga); Segunda fase (grupos, 2 grupos)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 35 edições

**Observações das edições:**

- 1992: os jogos são os da tabela de confrontos da RSSSF (sem a data); os W.O. ("+:-") entram como 3-0, como a tabela final conta; o Semetei x Alai Osh (1-1) foi anulado (RSSSF: "Annuled results") e o W.O. ficou no lugar; 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1993: o Alga se dividiu em Alga e Alga-RIIF durante a temporada (RSSSF: "Alga Bishkek split in Alga and Alga-RIIF, only to be rejoint again in 1994"): os dois jogaram a liga; o Alga-RIIF, o time principal, foi o campeão e fica no Alga Bishkek, e o outro é o Alga (1993), 5º (decisão do Guilherme de 24/12/2026); 272 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1994: muitos jogos dados, sobretudo contra o Kokart e o Uchkun (RSSSF); a tabela final conta 3-0 nos W.O. (a RSSSF dá à parte os "real goals", sem eles, que são os da tabela da Wikipédia); o SKA Dostuk, o Ysyk-Kol e o Maksat desistiram antes do campeonato; a tabela da Wikipédia traz os "real goals" da RSSSF (sem os gols dos W.O.); fica a tabela principal da RSSSF, que conta 3-0 nos W.O. e fecha com os jogos; 182 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1995: na primeira fase, as tabelas das zonas não contam os gols dos W.O. ("+:-"): esses jogos ficam sem placar, com o vencedor; na segunda fase contam 3-0; a segunda fase não leva os pontos da primeira; na Zona B, a tabela de confrontos dá uma vitória a mais ao Alai Gulcha (o SKA-Alay) e uma a menos ao Dinamo Osh (1 gol de diferença para cada um): um dos dois jogos do par (Alai Gulcha 3-2 Dinamo Osh, Dinamo Osh 0-1 Alai Gulcha) deve ter o placar invertido, sem dizer qual; ficam os confrontos; classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as fases
- 1996: o título foi decidido no jogo de ouro (Metallurg 1-0 AiK), depois do empate em 56 pontos; o Metallurg Kadamjay era um clube novo, com 90% dos jogadores do Semetey (RSSSF); os W.O. entram como 3-0; a tabela de confrontos não fecha com a tabela final em 5 clubes (SKA-Alay, Rotor e Alga com uma vitória a mais, Neftchi com duas a menos e Dinamo-Manas-SKIF com uma a menos, e os gols de 2 a 5): casas trocadas, sem dizer quais; sem outra fonte (a Wikipédia só tem a tabela), ficam os confrontos; 132 jogo(s) só na tabela de confrontos da RSSSF (sem a data)
- 1997: os jogos sem a data; os autores só da 10ª rodada em diante
- 1998: o Dordoy-Zhashtyk-SKIF desistiu na Zona Norte depois de 5 jogos, e os jogos dele foram anulados (RSSSF: "withdrew; all results annulled"); na Zona Sul, os jogos dão ao Energetik uma vitória a menos, ao Aldiyer uma a mais e ao Svetotekhnika um empate no lugar de uma vitória, com os mesmos gols: resultados de jogos dados que a página não diz; ficam os jogos; classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as fases; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 8 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube
- 1999: a RSSSF só tem parte dos jogos (92 dos 132); o Energetik desistiu depois do 1º turno e perdeu por 0-3 os jogos restantes, e o Dinamo Jalal-Abad foi expulso ("awarded a 0-3 loss in their remaining matches"); o 3º lugar foi dividido entre o Zhashtyk e o Polyot ("sharing the 3rd place officially"); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube
- 2000: a RSSSF só tem parte dos jogos (70 dos 132), sem a data na maioria; o Polyot acabou depois da temporada; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube
- 2001: liga de 4 turnos; a RSSSF só tem parte dos jogos (65 dos 112); o Semetey desistiu depois do 1º jogo, e o registro dele foi anulado (fica fora da tabela); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube
- 2002: o Dinamo KPK Jalal-Abad desistiu antes do campeonato e voltou depois de 2 rodadas como FK Jalal-Abad; o Druzhba passou a se chamar Ak Bula Aravan durante a temporada; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 4 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube
- 2003: o Doma Ata Jalal-Abad desistiu na 3ª rodada da Zona Sul e fica fora da tabela; na Zona Sul, a tabela conta o Alay 0-0 Neftchi KPK como vitória do Alay por 3-0 (o Alay com 8 vitórias e 20-17, o Neftchi com 1 empate e 41 gols contra), provavelmente um jogo dado que a página não marca; na Zona Norte, 1 gol de diferença no Issyk-Kul (o Kol Tor), no Orto-Nur e no FC Talas (o Manas Ordo); ficam os jogos; classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as fases
- 2004: o Shoro desistiu depois de 2 turnos e o Neftchi depois de 3; os jogos restantes deles foram dados 0-3, e o Neftchi x Shoro do 3º turno, como derrota dos dois ("Awarded 0-3 both"); autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube
- 2005: o Al Fagir desistiu depois de 4 jogos e o Guardia RUOR depois de 13; o título foi decidido no play-off (Dordoy-Dinamo 1-1 Shoro-SKA, 4-2 nos pênaltis), depois do empate em 60 pontos; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 3 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube
- 2006: o Shakhtyor Kyzyl-Kiya desistiu antes da fase final; o título foi decidido no jogo de ouro (Dordoy-Dinamo 1-0 Abdish-Ata), depois do empate em 24 pontos; classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as fases
- 2007: o Aviator-AAL desistiu em agosto, e os jogos dele foram anulados ("having played fewer than half"); o Neftchi desistiu ou foi excluído em outubro, e os 5 jogos restantes dele foram dados como derrota sem gols ("awarded a 0-0 loss"): ficam sem placar, com o vencedor; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 1 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada); 14 com só o sobrenome, que fica com o nome do único com aquele sobrenome no clube
- 2008: o título foi decidido no jogo de ouro (Dordoy-Dinamo 1-0 Abdish-Ata), depois do empate em 39 pontos
- 2009: o título foi decidido no jogo de ouro entre o Dordoy-Dinamo e o Abdish-Ata, empatados em 11 pontos no grupo do título; classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números somam as fases; 6 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 6 sem data; 5 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2010: o Alay desistiu (fica fora da tabela), e o 3º turno previsto foi cancelado (RSSSF); o ogol troca os placares dos dois jogos entre o Abdysh-Ata e o Alga (5-0 em casa e 0-3 fora; a RSSSF dá 3-0 e 0-5, que fecham a tabela); a tabela da Wikipédia dá 43 gols pró ao Dordoy, e a da RSSSF 49 (que fecha); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; 4 jogo(s) da rodada de vários dias da RSSSF, com o intervalo na observação (D-228): 4 com o dia do ogol, dentro do intervalo (D-245)
- 2011: o Isik-Köl desistiu depois do 1º turno, e os jogos dele continuaram valendo ("their record remained valid"); a tabela da Wikipédia conta os 10 jogos restantes do Isik-Köl, que desistiu, como vitórias por 3-0 dos adversários (20 jogos por clube); a RSSSF só conta os jogos disputados ("their record remained valid"): fica a RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2012: o FC-95 era a seleção sub-17 (jogadores nascidos em 1995 ou depois); FC-95 x Dordoi Bishkek (2012-09-04): mando do ogol (a RSSSF repete o mando do outro jogo do par); Ala-Too (2012) x Alga (2010) (2012-10-12): mando do ogol (a RSSSF repete o mando do outro jogo do par); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; Kyrgyzaltyn x Abdysh-Ata Kant: data do ogol (2012-09-16; a RSSSF dá 2012-10-30); 7 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2013: o FC-95 e o FC-96, seleções de base, passaram a se chamar Issyk-Kol e Manas em 13 de maio; FC-95 x Alga (2010) (2013-05-18): mando do ogol (a RSSSF repete o mando do outro jogo do par); Ala-Too (2012) x Dordoi Bishkek (2013-05-22): mando do ogol (a RSSSF repete o mando do outro jogo do par); FC-95 x Ala-Too (2012) (2013-06-07): mando do ogol (a RSSSF repete o mando do outro jogo do par); KG United x Abdysh-Ata Kant (2013-06-11): mando do ogol (a RSSSF repete o mando do outro jogo do par); classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números são os da tabela final do grupo (com a primeira fase)
- 2014: classificação: a última fase primeiro, depois os eliminados nas fases de antes; entre os eliminados na mesma fase, pelos pontos dela (por jogo só entre grupos de tamanhos diferentes), depois o saldo e os gols pró (num grupo só, a ordem da tabela); os números são os da tabela final do grupo (com a primeira fase); 1 jogo(s) com o dia marcado como incerto na RSSSF ("?"; D-246): fica o dia, com a nota
- 2016: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2017: o ogol inverte os placares dos dois Kyrgyzaltyn (Kara-Balta) x Alga (1-2 e 1-2; a RSSSF dá 2-1 e 2-1, que fecham a tabela); a tabela da Wikipédia dá 15 gols contra ao Dordoy, e a da RSSSF 18; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2018: seis jogos do Alay tiveram a vitória dada ao adversário e depois revogada (RSSSF: "award of 0-0 win to ... revoked"): fica o placar de campo; 1 jogo(s) que a RSSSF não tem, pelo ogol: Kyrgyzaltyn 0-1 Alay Osh (2018-10-31); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2019: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2020: o Lider-Chempion desistiu em 22 de junho, depois de 1 jogo (fica fora da tabela, e o jogo foi anulado); depois da pausa, todos os jogos foram em Kant; a matriz da Wikipédia dá Abdysh-Ata 1-5 Neftchi em 1/10 e a tabela dela os números desse placar; a RSSSF e o ogol dão 0-0, que fecha a tabela da RSSSF; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2021: a tabela da Wikipédia tem outros números no Abdysh-Ata e no Alay; fica a da RSSSF, que fecha com os jogos; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2022: jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2023: a tabela da Wikipédia tem 1 gol de diferença no Ilbirs e no OshMU; fica a da RSSSF, que fecha com os jogos; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2024: a tabela da Wikipédia tem 1 gol a mais pró e contra no OshMU e no Kyrgyzaltyn; fica a da RSSSF, que fecha com os jogos; Talant x Dordoi Bishkek (2024-03-30): mando do ogol (a RSSSF repete o mando do outro jogo do par); Neftchi Kochkor-Ata x Dordoi Bishkek (2024-05-19): mando do ogol (a RSSSF repete o mando do outro jogo do par); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2025: a liga cresceu para 14 clubes, com 4 clubes novos (Bars, AsiaGoal, Bishkek City e FC Uzgen); a matriz de resultados da Wikipédia tem 24 casas com o placar invertido ou de outro jogo; a RSSSF e o ogol concordam em todos os 177 jogos casados; jogos pela RSSSF (fecha a tabela final); o ogol confere os placares
- 2026: a liga passou a se chamar Jogorku Liga (Higher League); 16 clubes; o Abdış-Ata x Bars de 9/5 (2-1 em campo) foi dado ao Bars sem gols (RSSSF: "Awarded 0-0 win to Bars, Abdış-Ata fielded a suspended player"), e a tabela da RSSSF conta a vitória sem os gols; a da Wikipédia conta 3-0; o ogol dá os dois Talant x Asia Talas com o mando trocado (o mesmo resultado); Muras United x Dordoi Bishkek (2026-04-15): mando do ogol (a RSSSF repete o mando do outro jogo do par); jogos pela RSSSF (fecha a tabela final); o ogol confere os placares; autores, grafias do mesmo jogador no mesmo clube juntas (os gols não mudam): 2 que só mudam por acento, caixa, espaço, apóstrofo ou hífen (fica a mais usada)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Dordoi Bishkek: 13
- Alga Bishkek: 5
- Alay Osh: 4
- Dinamo Bishkek: 3
- Abdysh-Ata Kant: 3
- Kant-Oil Kant: 2
- Bars Issyk-Kul: 2
- Metallurg Kadamjay: 1
- Zhashtyk-Ak-Altyn Kara-Suu: 1
- Neftchi Kochkor-Ata: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1992 | Alga Bishkek | Orto-Nur Sokuluk |
| 1993 | Alga Bishkek | Ak-Maral Tokmak |
| 1994 | Kant-Oil Kant | Shakhtyor Kyzyl-Kiya |
| 1995 | Kant-Oil Kant | RUOR-Guardia Bishkek |
| 1996 | Metallurg Kadamjay | RUOR-Guardia Bishkek |
| 1997 | Dinamo Bishkek | Alga Bishkek |
| 1998 | Dinamo Bishkek | Alga Bishkek |
| 1999 | Dinamo Bishkek | Alga Bishkek |
| 2000 | Alga Bishkek | Dinamo Bishkek |
| 2001 | Alga Bishkek | Zhashtyk-Ak-Altyn Kara-Suu |
| 2002 | Alga Bishkek | Zhashtyk-Ak-Altyn Kara-Suu |
| 2003 | Zhashtyk-Ak-Altyn Kara-Suu | Alga Bishkek |
| 2004 | Dordoi Bishkek | Alga Bishkek |
| 2005 | Dordoi Bishkek | Alga Bishkek |
| 2006 | Dordoi Bishkek | Abdysh-Ata Kant |
| 2007 | Dordoi Bishkek | Abdysh-Ata Kant |
| 2008 | Dordoi Bishkek | Abdysh-Ata Kant |
| 2009 | Dordoi Bishkek | Abdysh-Ata Kant |
| 2010 | Neftchi Kochkor-Ata | Dordoi Bishkek |
| 2011 | Dordoi Bishkek | Neftchi Kochkor-Ata |
| 2012 | Dordoi Bishkek | Alga (2010) |
| 2013 | Alay Osh | Dordoi Bishkek |
| 2014 | Dordoi Bishkek | Abdysh-Ata Kant |
| 2015 | Alay Osh | Dordoi Bishkek |
| 2016 | Alay Osh | Dordoi Bishkek |
| 2017 | Alay Osh | Abdysh-Ata Kant |
| 2018 | Dordoi Bishkek | Alay Osh |
| 2019 | Dordoi Bishkek | Alay Osh |
| 2020 | Dordoi Bishkek | Alga (2010) |
| 2021 | Dordoi Bishkek | Abdysh-Ata Kant |
| 2022 | Abdysh-Ata Kant | Alay Osh |
| 2023 | Abdysh-Ata Kant | Alay Osh |
| 2024 | Abdysh-Ata Kant | Dordoi Bishkek |
| 2025 | Bars Issyk-Kul | Muras United |
| 2026 | Bars Issyk-Kul | FC Uzgen |

**Rebaixados marcados na classificação:** 23 em 9 edições (só onde a tabela publicada marca a queda); quem mais caiu: Orto-Nur Sokuluk (2), Uchkun Kara-Suu (1), Shakhtyor Tash-Kumyr (1), Ak-Maral Tokmak (1), FC Nookat (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/kgz-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 5)

- **1996 · 1:** «METALLURG - AIK  1:0 (55' Farhat Haitbaev)» → «Metallurg - AiK  1:0 (Farhat Haitbaev'55)»: o jogo de ouro do título com o minuto antes do nome e os clubes em maiúsculas: no formato das outras linhas
- **1998 · 1:** «Dinamo S             awd Dinamo A              [awarded, bad conditions for referees' work]» → «Dinamo S             awd Dinamo A              [awarded 0-3, bad conditions for referees' work]»: o jogo dado sem o placar: a tabela da Zona Norte só fecha com a vitória do Dinamo Alamedin (o Dinamo Sokuluk fica com 1 vitória, 1 empate e 8-41, e o Alamedin com 4 vitórias e 19-24, como na tabela)
- **2007 · 1:** «Lokomotiv         awd Aviator-AAL            [awarded 0-0 win to Lokomotiv;
[Jun 27]                                      abandoned at 2-2 in 89' as
Zhashtik-Ak-Altin 2-2 Abdish-Ata              Aviator walked off; annulled]» → «Lokomotiv         awd Aviator-AAL            [awarded 0-0 win to Lokomotiv; abandoned at 2-2 in 89' as Aviator walked off; annulled]
[Jun 27]
Zhashtik-Ak-Altin 2-2 Abdish-Ata»: a nota do jogo anulado do Aviator-AAL continua na coluna da direita das duas linhas de baixo, e a leitura levava junto o Zhashtik-Ak-Altin 2-2 Abdish-Ata de 27/6 (com ele, os 144 jogos)
- **2003 · 1:** «Ak Bula 0-3 RUOR    [awraded]» → «Ak Bula 0-3 RUOR    [awarded]»: "awraded" no lugar de "awarded" (o jogo dado, como os outros da fase final com placar 3-0)
- **2008 · 1:** «Championship Playoff ("Golden Match") [stadion Spartak, Bishkek; Oct 26]» → «Golden Match [Oct 26]»: o título do jogo de ouro do título (no estádio Spartak, em Bishkek) passa da largura que a leitura aceita para título

### Linhas da tabela da RSSSF que não fecham com os jogos (e a prova) (`TABELA_RSSSF`, 14)

- **1994:** a tabela da Wikipédia traz os "real goals" da RSSSF (sem os gols dos W.O.); fica a tabela principal da RSSSF, que conta 3-0 nos W.O. e fecha com os jogos
- **1995:** na Zona B, a tabela de confrontos dá uma vitória a mais ao Alai Gulcha (o SKA-Alay) e uma a menos ao Dinamo Osh (1 gol de diferença para cada um): um dos dois jogos do par (Alai Gulcha 3-2 Dinamo Osh, Dinamo Osh 0-1 Alai Gulcha) deve ter o placar invertido, sem dizer qual; ficam os confrontos
- **1996:** a tabela de confrontos não fecha com a tabela final em 5 clubes (SKA-Alay, Rotor e Alga com uma vitória a mais, Neftchi com duas a menos e Dinamo-Manas-SKIF com uma a menos, e os gols de 2 a 5): casas trocadas, sem dizer quais; sem outra fonte (a Wikipédia só tem a tabela), ficam os confrontos
- **1998:** na Zona Sul, os jogos dão ao Energetik uma vitória a menos, ao Aldiyer uma a mais e ao Svetotekhnika um empate no lugar de uma vitória, com os mesmos gols: resultados de jogos dados que a página não diz; ficam os jogos
- **2003:** na Zona Sul, a tabela conta o Alay 0-0 Neftchi KPK como vitória do Alay por 3-0 (o Alay com 8 vitórias e 20-17, o Neftchi com 1 empate e 41 gols contra), provavelmente um jogo dado que a página não marca; na Zona Norte, 1 gol de diferença no Issyk-Kul (o Kol Tor), no Orto-Nur e no FC Talas (o Manas Ordo); ficam os jogos
- **2010:** o ogol troca os placares dos dois jogos entre o Abdysh-Ata e o Alga (5-0 em casa e 0-3 fora; a RSSSF dá 3-0 e 0-5, que fecham a tabela); a tabela da Wikipédia dá 43 gols pró ao Dordoy, e a da RSSSF 49 (que fecha)
- **2011:** a tabela da Wikipédia conta os 10 jogos restantes do Isik-Köl, que desistiu, como vitórias por 3-0 dos adversários (20 jogos por clube); a RSSSF só conta os jogos disputados ("their record remained valid"): fica a RSSSF
- **2017:** o ogol inverte os placares dos dois Kyrgyzaltyn (Kara-Balta) x Alga (1-2 e 1-2; a RSSSF dá 2-1 e 2-1, que fecham a tabela); a tabela da Wikipédia dá 15 gols contra ao Dordoy, e a da RSSSF 18
- **2020:** a matriz da Wikipédia dá Abdysh-Ata 1-5 Neftchi em 1/10 e a tabela dela os números desse placar; a RSSSF e o ogol dão 0-0, que fecha a tabela da RSSSF
- **2021:** a tabela da Wikipédia tem outros números no Abdysh-Ata e no Alay; fica a da RSSSF, que fecha com os jogos
- **2023:** a tabela da Wikipédia tem 1 gol de diferença no Ilbirs e no OshMU; fica a da RSSSF, que fecha com os jogos
- **2024:** a tabela da Wikipédia tem 1 gol a mais pró e contra no OshMU e no Kyrgyzaltyn; fica a da RSSSF, que fecha com os jogos
- **2025:** a matriz de resultados da Wikipédia tem 24 casas com o placar invertido ou de outro jogo; a RSSSF e o ogol concordam em todos os 177 jogos casados
- **2026:** o Abdış-Ata x Bars de 9/5 (2-1 em campo) foi dado ao Bars sem gols (RSSSF: "Awarded 0-0 win to Bars, Abdış-Ata fielded a suspended player"), e a tabela da RSSSF conta a vitória sem os gols; a da Wikipédia conta 3-0; o ogol dá os dois Talant x Asia Talas com o mando trocado (o mesmo resultado)

### Identidade dos clubes

Regras em `coleta/kgz-1/clubes_kgz.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da liga do Quirguistão (Top Liga / Premier League / Jogorku Liga): cada grafia de cada fonte
(RSSSF, ogol, Wikipédia, lista de campeões) aponta para um clube.

Nome de exibição: o nome do clube na grafia inglesa da Wikipédia (Dordoi, Alay, Abdysh-Ata, Neftchi), sem o "FC"/"FK"
(menos quando o nome é o da cidade: FC Jalal-Abad, FC Talas, FC Uzgen, FC Nookat, FC Toktogul), com a cidade quando o
nome sozinho é genérico ou já existe em outro país (Neftchi Kochkor-Ata: há o Neftchi Fergana do uzb-1; Energetik
Kara-Kul; Lokomotiv Jalal-Abad; Metallurg Kadamjay; Rotor Bishkek; Dinamo Bishkek; Asia Talas: há o Asia Euro United).
As grafias mudam de fonte para fonte: a RSSSF usa a transliteração russa até 2021 (Abdysh-Ata, Zhashtyk, Dordoy,
Kadamjay/Kadanjay) e o quirguiz em letras latinas de 2022 em diante (Abdış-Ata, Bişkek, Oş, Neftçi, KırgızAltın, Özgön);
as páginas abreviam os nomes nas rodadas ("Dinamo A-B", "Dinamo J-A", "Din-Man-SKIF", "Jashtyk AA"). A chave tira os
diacríticos (o "ı" vira "i"), a cidade entre parênteses e o "FC"/"FK".

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/kgz-1/wikipedia/clubes/, consulta de 23/12/2026: o "Name
history" de cada um e a contagem de temporadas na 1ª divisão do artigo da liga), pelas notas de troca de nome das
páginas da RSSSF ("Name changes before or during season", "renamed", "merged into") e pela contagem de títulos da
lista de campeões da RSSSF (kyrgchamp.html: "Dordoy Bishkek [includes Dordoy-Dinamo Naryn]", "Alga Bishkek [includes
SKA-PVO Bishkek]", "CAG-Dinamo Bishkek [includes Dinamo, CAG-Dinamo-MVD]", "Alga-RIIF Bishkek [split of Alga Bishkek;
rejoined in 1994]"):
- troca de nome, o mesmo clube:
  - Alga Bishkek = Alga-RIIF (1993, o time principal) = Alga-PVO (1996 e 1997) = SKA-PVO (1998 a 2003) = SKA-Shoro
    (2004) = Shoro-SKA (2005): o artigo "FC Alga Bishkek" (fundado em 1947 como Zenit Frunze) e a RSSSF ("includes
    SKA-PVO"); o Aviator-AAL de 2007 ("reformed as FC Aviator AAL") teve os jogos anulados e não entra. O Alga-RIIF de
    1993 é o Alga (decisão do Guilherme de 24/12/2026): a "История футбольных клубов" (lena-dvorkina.narod.ru,
    Kyrgyz.html, cópia do Archive de 2016) põe o título de 1993 na linha do clube de 1947 ("1993 Высшая лига (17) 1
    «Алга-РИИФ»") e diz "1994 — команды «Алга-РИИФ» и «Алга» вновь объединились"; a Wikipédia ru: "первая команда в
    том году называлась «Алга»-РИИФ"; o "Alga Bishkek" 5º de 1993 era o segundo time (o Alga (1993), abaixo). A volta
    de 2010 é outro clube (refundação, abaixo);
  - Dordoi Bishkek = Dordoy-Zhashtyk-SKIF (1998, jogos anulados) = Dordoy/Dordoi Naryn (1999 a 2003) = Dordoy-Dinamo
    Naryn (2004 a 2010; mandava os jogos em Bishkek) = Dordoy (Bishkek), de 2011 em diante (o artigo "FC Dordoi Bishkek":
    "1997: Founded as FC Dordoi Naryn ... 2004: Renamed FC Dordoi-Dynamo Naryn"; a RSSSF: 13 títulos);
  - Dinamo Bishkek = Dinamo-Oil (1996) = CAG-Dinamo-MVD (1998: "Dinamo Bishkek TO CAG-Dinamo-MVD") = CAG-Dinamo (1999)
    = Erkin Farm (2001) = Dinamo/Erkin Farm (2002) = Dinamo-Polyot (2003, com o Polyot) = Dinamo MVD (2012): o artigo
    "FC Dinamo MVD Bishkek" tem a linha toda e a Wikipédia conta 10 temporadas (1995 a 2003 e 2012); a RSSSF dá ao
    Erkin Farm a nota "actually, a completely new team was created" (o elenco novo; o clube, o mesmo). Confirmado em
    24/12/2026 pela "История футбольных клубов" (lena-dvorkina.narod.ru, Kyrgyz.html, cópia do Archive de 2016): o
    clube «Динамо-Полет» (Бишкек) 1995-2003 tem os nomes Dinamo, Dinamo-Oil, CAG-Dinamo-MVD, «Эркин Фарм» (2001) e
    Dinamo-Polet, e os títulos de 1997 a 1999 (a mesma fonte põe o «Динамо МВД» de 2012 num bloco à parte);
  - Alay Osh = Alai Osh (1992 a 1995) = Alay (de 2003 em diante): o artigo "FC Alay" (fundado em 1960) e a contagem de
    28 temporadas da Wikipédia (sem as do Dinamo-Alay, que ela conta para o Dinamo-UVD);
  - Dinamo-UVD Osh = Dinamo Osh (1995) = Dinamo-Alay Osh (1996 a 2001, a fusão com o Alai Osh, que fica com a história
    do Dinamo: o artigo "FC Dinamo-UVD Osh", "1993: Founded as FC Dinamo Osh. 1996: Merged with Alay Osh") = Dinamo UVD
    (2002 e 2003); a RSSSF de 1994 diz "Alay-Osh-Pirim renamed into Dinamo Osh", mas o Dinamo Osh é outro clube:
    confirmado em 24/12/2026 pela "История футбольных клубов" (lena-dvorkina.narod.ru, Kyrgyz.html, cópia do Archive de
    2016), que dá ao «Динамо-УВД» (Ош) jogos no campeonato desde 1993 e põe o «Алай-Ошпирим» (Гульча) de 1994 na linha
    do Alai Gulcha, que volta a se chamar «Алай» (Гульча) em 1995 (o mesmo ano do Dinamo Osh na 1ª divisão);
  - SKA-Alay Osh = Alai Gulcha (1992) = Alai Gulchu (1993) = Alai-Oshpirim Gulcha (1994) = Alai Gulcha (1995) = Alay
    Gul'cha (1996 e 1997) = SKA-Alay (1998): o artigo "FC SKA-Alay Osh";
  - Kyrgyzaltyn = KVT Khimik Kara-Balta (1992 a 1996) = KVT Dinamo (1997 a 2000) = Bakay (2001) = Jayil Baatyr (2003 a
    2005) = Khimik (2010) = Kara-Balta (2012, 2016 a 2023) = Kyrgyzaltyn (2024: "Kyrgyzaltyn Kara-Balta"; 2025 e 2026:
    "KırgızAltın"): o "Name history" do artigo "FC Kyrgyzaltyn";
  - FC Jalal-Abad = Kokart Dzhalalabad (1992 a 1995) = Jalal-Abad ("Kogart-Petrofak", 1996) = Dinamo Jalal-Abad (1997 e
    1999) = Jalal-Abad (1998) = Dinamo KPK Jalal-Abad (2000 e 2001; "Dinamo UVD" nas rodadas de 2000) = FK Jalal-Abad
    (2002) = Doma Ata (2003) = Kambar-Ata (2009): o artigo "FC Dzhalal-Abad" (fundado em 1969 como Stroitel);
  - Shakhtyor Kyzyl-Kiya = Semetei/Semetey Kyzyl-Kiya (1992 a 2000; Semetey-Dinamo em 1997) = FK Kyzyl-Kyya (2002) =
    Shakhtyor (2006): o artigo "FC Shakhtyor Kyzyl-Kiya";
  - Rotor Bishkek = Selmashevets Bishkek (1992 e 1993; "Selmashevets Bishkek and Instrumentalschik Bishkek merged into
    Rotor Bishkek", 1994: o artigo "FC Rotor Bishkek" continua o Selmashevets);
  - RUOR-Guardia Bishkek = AiK Issyk-Ata/AiK Bishkek (1995 a 1997) = National Guard-AiK / National Guard (1998) = SKNG
    Guardia (1999 e 2000) = RUOR Guardia / Guardia RUOR (2002 a 2005): o artigo "FC RUOR-Guardia Bishkek";
  - Orto-Nur Sokuluk = SKA Dostuk Sokuluk (1992 e 1993) = Dinamo Sokuluk (1998) = Orto Nur (2003);
  - Ak-Maral Tokmak = Spartak Tokmak (1992 e 1993; "Spartak Tokmak became Ak-Maral Tokmak");
  - Kant-Oil Kant = Han-Tengri Kant (1993; "Han-Tengri Kant became Kant-Oil Kant"; "Kant-Oli" é erro de digitação de
    1995);
  - Dinamo-Manas-SKIF Bishkek = Shumkar-SKIF (1993 e 1994) = Shumkar (1995) = Shumkar-Dastan (1996) = Dinamo-Manas-SKIF
    (2000);
  - Zhashtyk-Ak-Altyn Kara-Suu = Ak-Altyn Kara-Suu (1994 e 1995) = Zhashtyk-Ak-Altyn / Jashtyk Ak Altyn / Jashtik-Ak-
    Altin (de 1998 em diante): o artigo do clube ("1993: Founded as FC Aka-Atyn Kara-Suu ... 1998: Renamed FC Zhashtyk-
    Ak-Altyn Kara-Suu after merger with FC Zhashtyk Osh"; a fusão fica com a história do Ak-Altyn); o Zhashtyk Osh de 1997
    fica à parte;
  - Neftchi Kochkor-Ata = Neftchi-KRS (1998) = Neftchi KPK (2003);
  - FC Talas = Manas-Dinamo Talas (2000 a 2002) = Manas Ordo Talas (2003): o artigo "FC Talas"; o Namys-APK Talas de
    1992 é outro clube (o mesmo artigo manda ver "FC Namys-APK Talas");
  - Issyk-Kul Karakol = Ysyk-Kol Karakol (1993) = Issyk-Kul (2000) = Kol Tor (2003) = Isik-Köl (2011);
  - FC Uzgen = Kara-Shoro Ozgon (2002 e 2003) = Dostuk Özgön (2006) = FC Özgön (2025 e 2026): o artigo "FC Uzgen";
  - Sher Bishkek = Sher-Ak-Dan (2006); Abdysh-Ata-99 = Abdish-Ata-FShM (2007) = Abdish-Ata-91 (2008), o 2º time do
    Abdysh-Ata; Polyot Bishkek = Sverdlovsky ROVD SK (1998); Dordoi-Plaza = Plaza (2009; confirmado em 24/12/2026 pela
    Wikipédia em russo, "Дордой-Плаза": "2007-2008 — Дордой-Плаза. 2009 — Плаза", "в 2009 году клуб был переименован в
    «Плазу»"); Ak-Bula Aravan =
    Druzhba (2002: "Druzhba renamed Ak Bula Aravan during the season");
  - Kaganat = Akademija Osh (2018) = Akademija-Lider (2019): o artigo "FC Kaganat" ("founded in 2018 ... Akademija Osh
    was split into two clubs, FC Kaganat and FC Lider"); o Lider-Çempion de 2020 fica à parte;
  - KG United = FC-96 (2013, a seleção sub-17 de 1996) = Manas (de maio de 2013 a 2014, "representing Talas region"):
    o artigo "KG United"; FC-95 = Issyk-Kol (de maio de 2013: "FC-95 were renamed Issyk-Kol (representing Issyk-Kol
    region)"), a seleção de base de 1995, que não é o Issyk-Kul Karakol.
- refundação, outro clube (D-29 a 2; como o Kokand 1912 do uzb-1, D-135 a; decisão do Guilherme de 24/12/2026); o clube
  de depois se diz o mesmo, e a nota vai na classificação dos dois (explicacoes.NOTA_CLUBE):
  - Alga Bishkek (1992 a 2005) ≠ Alga (2010), de 2010 em diante: o clube foi dissolvido em 2006 e recriado em 2010 ("История
    футбольных клубов": "2006 — ... футбольный клуб был расформирован ... 2010 — футбольный клуб воссоздан"; Wikipédia
    ru: "После сезона 2005 года он прекратил существование ... В начале 2010 года клуб был возрождён под старым
    названием «Алга»"; en: "folded ... In 2010 the club was again reformed");
  - Ala-Too Naryn (1992) ≠ Ala-Too (2012), de 2012 a 2016: "disbanding at the end of the season ... revived in 2012 as a
    farm club to Dordoi Bishkek" (Wikipédia en) e "был расформирован ... В 2012 году «Ала-Тоо» снова был возрождён, на
    этот раз фактически как фарм-клуб «Дордоя»" (Wikipédia ru); o ogol chama o time de 2012 e 2013 de "FK Plaza".
- separados:
  - Alga (1993) ≠ Alga Bishkek: o segundo time do Alga em 1993, 5º ("Alga Bishkek split into Alga and Alga-RIIF"; a
    "История футбольных клубов" o põe num bloco à parte, «Алга» (1993), "создана в результате разделения команды
    «Алга»"; decisão do Guilherme de 24/12/2026);
  - Metallurg Kadamjay (1996) ≠ Semetey ("Metallurg ... is completely new club, but ... 90% of its players are former
    players of Semetey");
  - Lokomotiv Jalal-Abad (2007, fundado em 2007) ≠ FC Jalal-Abad; Zhashtyk Osh (1997) ≠ Zhashtyk-Ak-Altyn;
  - OshMU (OşMU-Aldiyer Kurşab, 2023 e 2024; OşMU (Oş), 2025 e 2026) ≠ Aldiyer Kurshab (1998, 2014 e 2016): a Universidade
    Estadual de Osh comprou o Aldiyer em 2022 e o levou para Osh (o artigo "FC OshSU-Aldier": fundado em 2022);
  - Shoro Bishkek (2003 e 2004; "merged to SKA-Shoro Bishkek in summer 2004") ≠ Alga; Muras-Sport (2006, o 2º time do
    Dordoy-Dinamo) ≠ Dordoi; Kant-77 (2007 a 2009) ≠ Kant-Oil; Bars (fundado em 2024, Karakol) ≠ Issyk-Kul; Muras United
    (2023), Talant (2020), Nur-Batken, Ilbirs (2018), AsiaGoal, Bishkek City, Asia Talas, FC Toktogul: clubes novos.
- seleções de base: Kyrgyzstan U-21 (2004 e 2005), Kyrgyzstan U-17 (2006), FC-95 (2012 e 2013) e KG United (2013 a 2015).
```

## 8. O que não deu para coletar

- **Fora do pacote:** o campeonato da RSS Quirguiz (1934 a 1991: um torneio regional, sem os clubes que jogavam as divisões soviéticas), a copa, a supercopa, a 2ª divisão (First League / Uluttuk Liga) e a repescagem.
- **Edições sem jogos:** 0 ().
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2010s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Estatísticas de jogo (chutes, faltas, escanteios): não coletadas.

## 9. Pendências e próximos passos

- Os autores dos gols faltam em 1992 a 1996, em 2003 (liga) e de 2010 a 2021, 2023 e 2024: a RSSSF não os publica. O ogol tem os jogos de 2010 a 2013 e de 2016 em diante, mas o calendário não traz autores; as fichas dos jogos do ogol ou o kpl.kg resolveriam.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/kgz-1.md`):

- KGZ1-001 (alta) B rebaixados a menos (torneio de acesso e descenso) — 2003: RSSSF kyrg03, "Zone A Promotion/Relegation Tournament" (tabela de 23/10): 1.Nashe Pivo 19, 2.Abdysh Ata Kant 13, 3.FK Shopokov 12, 4.Dinamo-Polyot Bishkek 11, 5.Olimpia-85 Bishkek 8, 6.Jayil Baatyr Kara-Balta 7, 7.FK Bis
- KGZ1-002 (baixa) B tirados da liga, sem nota — 1992: RSSSF kyrg92: "After the season, Ala-Too and Namys-APK were removed from the league, and replaced by Ysyk-Kol Karakol, Shumkar-SKIF Bishkek, Han-Tengri Kant, Shakhtyor Task-Kumyr, Maksat Belovodskoye, and Uchkun Kara-Suu
- KGZ1-003 (baixa) B rebaixado que ficou (D-269) — 1999: RSSSF kyrg99: "12.Dinamo Jalal-Abad ... Expelled and Relegated"; kyrg00: "9.Dinamo KPK Jalal-Abad". Caiu (e foi expulso) e voltou na temporada seguinte: pela D-269 a marca fica, com a nota (como a CAM1-003); a parte 3 da
- KGZ1-004 (baixa) D artilheiros de uma fonte só (D-75) — 2006; 2008; 2022; 2025; 2026: Wikipédia en (infobox das temporadas): nada em 2006, 2008, 2022, 2025 e 2026 (não confirma); em compensação dá o artilheiro de anos que o pacote não tem: 1992 Igor Sergeyev (a RSSSF kyrg92: "Igor Sergeev (SKA Dostuk) 26"
- KGZ1-005 (baixa) C datas de cabeçalho — 2013; 2020: RSSSF kyrg2013 põe os dois jogos do Abdysh-Ata sob "[Sep 21]" (a data é a do cabeçalho); transfermarkt (KG1L, saison_id 2019 = temporada 2020): os 4 jogos da 14ª rodada em 06/10/2020 (a RSSSF dá "Round 14 [Oct 8]"); nos 
- KGZ1-006 (baixa) D grafias do mesmo jogador — 1998 a 2026: a regra de juntar grafias no mesmo clube e temporada | SUGESTÃO: juntar os 4 pares; nos 48 "inicial + sobrenome", juntar só quando é o único do sobrenome no clube e temporada; lista em revisao/KGZ1/grafias.txt; mexer em:
- KGZ1-007 (baixa) E cidade de época (D-29 a 1) — 1999 a 2010: RSSSF kyrg04: "Dordoy-Dinamo relocated to Bishkek and play their home games there, though officially they are from Naryn because they are financed by Naryn Region governor"; D-29 a (1): a cidade de cada época na observaç

## 10. Arquivos e comandos

Código em `coleta/kgz-1/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ogol.py` | Baixa o calendário de cada edição da liga do Quirguistão no ogol ("liga-quirguizistao", id 1528, achada pela página |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da liga do Quirguistão para data/coleta/kgz-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês, para data/coleta/kgz-1/wikipedia/: |
| `campeoes.py` | Campeão de cada temporada da liga do Quirguistão pela lista da RSSSF (data/coleta/kgz-1/rsssf/kyrgchamp.html, de |
| `clubes_kgz.py` | Identidade dos clubes da liga do Quirguistão (Top Liga / Premier League / Jogorku Liga): cada grafia de cada fonte |
| `explicacoes.py` | Correções e casos especiais da liga do Quirguistão, com a prova de cada um. |
| `fontes.py` | Jogos e tabelas de cada fonte da liga do Quirguistão, já com o nome de exibição dos clubes (clubes_kgz.py). A |
| `importar.py` | Monta o pacote do Campeonato Quirguiz (kgz-1: Top Liga / Premier League / Jogorku Liga) em data/coleta/kgz-1/pacote/. |
| `ler_rsssf.py` | Lê as páginas da RSSSF da liga do Quirguistão (data/coleta/kgz-1/rsssf/, pasta tablesk/ da RSSSF; a temporada de |
| `parte2.py` | Temporadas da liga do Quirguistão em fases, pela página da RSSSF (o mesmo mecanismo do coleta/tkm-1/parte2.py, com os |
| `relatorio.py` | Escreve o relatório da coleta (docs/coleta/kgz-1.md) a partir do pacote e de data/coleta/kgz-1/conferencia_detalhe.json. |
| `wiki.py` | Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês |

- Fontes baixadas: `data/coleta/kgz-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-asia/`, do ogol em `data/cache/ogol-kgz-1/`.
- Pacote: `data/coleta/kgz-1/pacote/`; relatório: `docs/coleta/kgz-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/kgz-1/baixar_ogol.py
python coleta/kgz-1/baixar_rsssf.py
python coleta/kgz-1/baixar_wikipedia.py
python coleta/kgz-1/importar.py
python coleta/kgz-1/conferir.py [-v temporada]   # divergências
python coleta/comum-asia/testar_carga.py kgz-1 <scratchpad>
python coleta/comum-asia/documentar.py
```

