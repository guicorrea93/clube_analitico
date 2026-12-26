# Campeonato Moçambicano (`moz-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/moz-1/pacote/`, do código `coleta/moz-1/` e do relatório `docs/coleta/moz-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 49, de 1976 a 2026; 2 sem jogos.
- **Jogos:** 5164 (5127 com placar); **gols:** 10403; **gols com autor:** 91 (1%); **cartões:** 0.
- **Clubes:** 89; **artilheiros:** 17 edições com artilheiro (17 linhas, com empates).
- **Classificação final:** 49 edições; **tabelas publicadas guardadas para conferência:** 533 linhas.
- **No banco:** ainda não; **último commit do pacote:** ccb16f587.
- **Observação da competição:** Campeonato nacional de Moçambique (Campeonato Nacional, Liga Moçambicana, Moçambola) de 1976 a 2026, como a lista de campeões da RSSSF: 49 campeões. A era colonial (1955 a 1974), a mini-liga não oficial de 1998 e 2020 (cancelado antes da 1ª rodada) ficam de fora. Até 1999, a fase de zonas e a fase final (sem os campeonatos provinciais).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional de Moçambique (moz-1): de 1976 a 2026, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 22/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde a independência (Campeonato Nacional, Liga Moçambicana, Moçambola), como a lista da RSSSF
(tablesm/mozchamp.html, "Championships (49)") e a Wikipédia pt ("49 (1976-2026)"): 49 edições, todas com campeão.
Decisões do Guilherme (22/12, opção A nas três):
- a era colonial (os campeonatos de Lourenço Marques e o "Moçambique Colonial", 1955 a 1974) fica de fora;
- 1998 (a mini-liga ganha pelo Costa do Sol, "not an official championship") e 2020 (cancelado pela Covid-19 antes da 1ª
  rodada) ficam de fora; 1975 não teve campeonato;
- de 1976 a 1999, entram a fase de zonas (Zona Norte, Centro e Sul) e a fase final, como a RSSSF põe o "Campeonato
  Nacional"; os campeonatos provinciais (que só classificavam para as zonas) ficam de fora.
Ficam de fora as copas, a 2ª divisão e os torneios regionais. Em 1999/00, o "Qualifying Tournament" (as séries das zonas
que davam 6 vagas na liga de 12, com os 6 da fase final de 1998/99 já dentro) fica de fora: é a classificação para a
liga, como a 2ª divisão.

Temporadas: ano civil de 1976 a 1997; 1998/99, 1999/00 e 2000/01 em duas metades; ano civil de novo de 2002 em diante.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (moz76 ... moz99, moz00 ... moz09, moz2010 ...
moz2026). trechos: [(página, linha inicial, linha final)], na ordem das fases (a de 1991 e as de 1993 a 1996 trazem a fase
final antes das zonas); linha inicial 0: logo depois do título da 1ª divisão ("Campeonato Nacional da 1ª Divisão",
"Moçambola"); linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Liga Moçambicana") tem os jogos de
1999/00 em diante: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 49, de 1976 a 2026, como a lista de campeões da RSSSF (`mozchamp.html`, "Championships (49)") e a Wikipédia pt ("49 (1976-2026)"): todas com campeão. Temporadas: ano civil de 1976 a 1997, 1998/99, 1999/00 e 2000/01 em duas metades, ano civil de 2002 em diante. Pesquisa de 22/12/2026, aprovada pelo Guilherme em 22/12.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1976 a 1998/99 as zonas e a fase final, com parte dos jogos e das tabelas; a temporada inteira de 1999/00 em diante); ogol (Liga Moçambicana: os jogos de 1999/00 a 2026, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão, e as tabelas dos artigos de temporada, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/moz-1/clubes_moz.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória nos anos antigos). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 37.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 1992.
- **Edições sem tabela para conferir** (11): 1976, 1982, 1983, 1984, 1986, 1988, 1989, 1990, 1993, 1996, 1997.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 4 | 122 | 41% | 0% | 75% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 286 | 52% | 0% | 94% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 442 | 90% | 0% | 98% | 0% | 0% | 0% | 4% | 0.0 |
| 2000s | 9 | 1341 | 100% | 0% | 100% | 0% | 0% | 0% | 2% | 0.0 |
| 2010s | 10 | 2054 | 100% | 0% | 100% | 0% | 1% | 0% | 0% | 0.0 |
| 2020s | 6 | 919 | 100% | 0% | 100% | 1% | 4% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1976: 7 clubes
- 1977 a 1978: 10 clubes
- 1979: 16 clubes
- 1980: 11 clubes
- 1981: 19 clubes
- 1982: 8 clubes
- 1983: 4 clubes
- 1984: 6 clubes
- 1985: 15 clubes
- 1986: 1 clubes
- 1987: 16 clubes
- 1988 a 1990: 12 clubes
- 1991: 16 clubes
- 1992: 8 clubes
- 1993: 18 clubes
- 1994: 25 clubes
- 1995: 27 clubes
- 1996: 6 clubes
- 1997: 4 clubes
- 1998/99: 6 clubes
- 1999/00 a 2006: 12 clubes
- 2007 a 2015: 14 clubes
- 2016 a 2019: 16 clubes
- 2021: 14 clubes
- 2022 a 2024: 12 clubes
- 2025 a 2026: 14 clubes

**Pontos por vitória:**

- 1976 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1976 a 2000/01: Campeonato Nacional
- 2002 a 2004: Liga Moçambicana de Futebol
- 2005 a 2026: Moçambola

**Formato** (fases na ordem, do edicoes.csv):

- 1976: jogos incompletos (só os resultados que a página traz)
- 1977 a 1978: 3 grupos + fase final
- 1979: 2 grupos + fase final
- 1980 a 1985: jogos incompletos (só os resultados que a página traz)
- 1986: 
- 1987: 4 grupos + fase final
- 1988 a 1990: jogos incompletos (só os resultados que a página traz)
- 1991: 4 grupos + fase final
- 1992: pontos corridos
- 1993: sem jogos (só a tabela final)
- 1994 a 1997: jogos incompletos (só os resultados que a página traz)
- 1998/99: fase final
- 1999/00 a 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1976: Primeira fase (grupos, 2 grupos); Jogos de classificação (liga); Fase final (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 1977: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1978: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1979: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 1980: Primeira fase (liga); Fase final (liga)
- 1981: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1985: Primeira fase (liga); Fase final (liga)
- 1987: Primeira fase (grupos, 4 grupos); Fase final (liga)
- 1991: Primeira fase (grupos, 4 grupos); Fase final (liga)
- 1994: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 1995: Primeira fase (grupos, 3 grupos); Segunda fase (liga); Terceira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 43 edições
- calculada com os jogos que a página traz: 5 edições
- lista de campeões da RSSSF: 1 edições

**Observações das edições:**

- 1976: três jogos da fase de zonas ficam de fora: a página não dá o nome do adversário ("Nampula champions", "Manica e Sofala runners-up", "Inhambane champions")
- 1980: a página só traz a ordem da Zona Norte (sem jogos nem números) e os jogos da Zona Sul e da fase final
- 1981: a fase final só tem 5 resultados e a classificação só os três primeiros (Têxtil do Púnguè, Maxaquene e Ferroviário de Maputo) e o último (Palmeiras de Quelimane)
- 1982: a classificação é a tabela final da página, sem os gols
- 1983: a página só traz os quatro primeiros da tabela final (Desportivo de Maputo, Estrela Vermelha de Maputo, Ferroviário de Maputo e Maxaquene) e os rebaixados (Têxtil do Púnguè, AD Pemba e Muhaivire)
- 1984: a página só traz o 1º, o 2º e do 9º ao 12º da tabela final; diz "relegated" nos três últimos, mas a nota de baixo diz "no relegations and no promotions" (a temporada seguinte foi por zonas)
- 1986: a página só traz o campeão (Maxaquene): "Preliminary stage: No data"
- 1988: a página só traz alguns jogos, o campeão (Desportivo de Maputo), o vice (Costa do Sol) e os rebaixados (Maragra, Estrela Vermelha de Pemba e Nova Aliança)
- 1989: a página só traz alguns jogos e os três primeiros ("Ferroviário do Maputo won championship. Desportivo do Maputo runners up. Maxaquene third position.")
- 1990: a página só traz as cinco primeiras rodadas (e a tabela depois delas) de um campeonato de 22, e o campeão (Matchedje de Maputo)
- 1993: a RSSSF só traz as tabelas da Zona Norte e da Zona Sul (a Zona Centro: "No infos") e o campeão e o vice da fase final (Costa do Sol e Ferroviário de Maputo)
- 1996: a fase final só tem as duas primeiras rodadas e um jogo da 5ª; o campeão (Ferroviário de Maputo) e o vice (Têxtil do Púnguè) vêm da página; das zonas, só os classificados
- 1997: a classificação é a tabela final da fase final, sem os gols; a página não traz as zonas
- 1998/99: a fase de zonas (o "Zonal Qualification Tournament") só traz os participantes e os classificados, sem jogos
- 1999/00: o "Qualifying Tournament" (as séries que davam 6 vagas na liga de 12) fica de fora: é a classificação para a liga; os outros 6 vieram da fase final de 1998/99
- 2006: o play-off de acesso (o Estrela Vermelha de Maputo, 11º, e os vices das zonas da 2ª divisão: Atlético Muçulmano, Textáfrica e Desportivo de Nacala) fica de fora; o Estrela Vermelha ganhou e ficou na 1ª divisão
- 2021: o play-off do rebaixamento (o 12º, o 13º e o 14º) não foi jogado: o Textáfrica e o Desportivo de Maputo desistiram e caíram, e a federação manteve o Matchedje de Mocuba
- 2024: ninguém caiu: o Textáfrica, último, ficou na 1ª divisão com a saída do Brera Tchumene ("Textáfrica were initially relegated but later reprieved due to the withdrawal of Brera Tchumene")
- 2025: temporada encerrada pela LMF em 18 de dezembro, depois da 24ª rodada de 26, por falta de dinheiro ("championship stopped on Dec 18 for financial reasons; remaining matches not played"; A Bola, 19/12/2025), com 158 dos 182 jogos; a tabela da página é a final, com o UD Songo campeão e o Textáfrica, o Desportivo de Nacala e o Desportivo da Matola rebaixados

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Costa do Sol: 10
- Ferroviário de Maputo: 10
- Desportivo de Maputo: 6
- Maxaquene: 5
- Liga Desportiva de Maputo: 4
- UD Songo: 4
- Black Bulls: 3
- Matchedje de Maputo: 2
- Ferroviário da Beira: 2
- Textáfrica: 1
- Têxtil do Púnguè: 1
- Ferroviário de Nampula: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1976 | Textáfrica | Desportivo de Maputo |
| 1977 | Desportivo de Maputo | Textáfrica |
| 1978 | Desportivo de Maputo | Costa do Sol |
| 1979 | Costa do Sol | Maxaquene |
| 1980 | Costa do Sol | Textáfrica |
| 1981 | Têxtil do Púnguè | Maxaquene |
| 1982 | Ferroviário de Maputo | Maxaquene |
| 1983 | Desportivo de Maputo | Estrela Vermelha de Maputo |
| 1984 | Maxaquene | Desportivo de Maputo |
| 1985 | Maxaquene | Nova Aliança |
| 1986 | Maxaquene | — |
| 1987 | Matchedje de Maputo | Maxaquene |
| 1988 | Desportivo de Maputo | Costa do Sol |
| 1989 | Ferroviário de Maputo | Desportivo de Maputo |
| 1990 | Matchedje de Maputo | Costa do Sol |
| 1991 | Costa do Sol | Ferroviário de Maputo |
| 1992 | Costa do Sol | Ferroviário de Maputo |
| 1993 | Costa do Sol | Ferroviário de Maputo |
| 1994 | Costa do Sol | Maxaquene |
| 1995 | Desportivo de Maputo | Ferroviário de Maputo |
| 1996 | Ferroviário de Maputo | Têxtil do Púnguè |
| 1997 | Ferroviário de Maputo | Costa do Sol |
| 1998/99 | Ferroviário de Maputo | Costa do Sol |
| 1999/00 | Costa do Sol | Ferroviário de Maputo |
| 2000/01 | Costa do Sol | Ferroviário de Maputo |
| 2002 | Ferroviário de Maputo | Maxaquene |
| 2003 | Maxaquene | Costa do Sol |
| 2004 | Ferroviário de Nampula | Desportivo de Maputo |
| 2005 | Ferroviário de Maputo | Costa do Sol |
| 2006 | Desportivo de Maputo | Ferroviário de Maputo |
| 2007 | Costa do Sol | Desportivo de Maputo |
| 2008 | Ferroviário de Maputo | Atlético Muçulmano da Matola |
| 2009 | Ferroviário de Maputo | Desportivo de Maputo |
| 2010 | Liga Desportiva de Maputo | Maxaquene |
| 2011 | Liga Desportiva de Maputo | Maxaquene |
| 2012 | Maxaquene | Ferroviário da Beira |
| 2013 | Liga Desportiva de Maputo | Ferroviário da Beira |
| 2014 | Liga Desportiva de Maputo | Ferroviário de Nampula |
| 2015 | Ferroviário de Maputo | Costa do Sol |
| 2016 | Ferroviário da Beira | UD Songo |
| 2017 | UD Songo | Costa do Sol |
| 2018 | UD Songo | Ferroviário de Maputo |
| 2019 | Costa do Sol | UD Songo |
| 2021 | Black Bulls | Ferroviário da Beira |
| 2022 | UD Songo | Black Bulls |
| 2023 | Ferroviário da Beira | Black Bulls |
| 2024 | Black Bulls | UD Songo |
| 2025 | UD Songo | Black Bulls |
| 2026 | Black Bulls | Costa do Sol |

**Rebaixados marcados na classificação:** 72 em 25 edições (só onde a tabela publicada marca a queda); quem mais caiu: Textáfrica (5), Chingale de Tete (5), Ferroviário de Pemba (5), Ferroviário de Nacala (4), Têxtil do Púnguè (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/moz-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 9)

- **moz84 · 95:** «relegated» → «»: a nota da página diz "no relegations and no promotions" (a temporada seguinte foi por zonas)
- **moz84 · 96:** «relegated» → «»: a nota da página diz "no relegations and no promotions" (a temporada seguinte foi por zonas)
- **moz84 · 97:** «relegated» → «»: a nota da página diz "no relegations and no promotions" (a temporada seguinte foi por zonas)
- **moz76 · 50:** «0-2* Desportivo de Maputo          [* aet]» → «0-2  Desportivo de Maputo»: o asterisco da prorrogação da volta ("0-2*", "[* aet]") impedia a leitura da linha
- **moz81 · 62:** «Palmeiras» → «Palmeiras Quelimane»: na Zona Norte o "Palmeiras" é o de Quelimane (a tabela da zona; o da Beira joga a Zona Centro)
- **moz81 · 67:** «Palmeiras» → «Palmeiras Quelimane»: na Zona Norte o "Palmeiras" é o de Quelimane (a tabela da zona; o da Beira joga a Zona Centro)
- **moz81 · 74:** «Palmeiras» → «Palmeiras Quelimane»: na Zona Norte o "Palmeiras" é o de Quelimane (a tabela da zona; o da Beira joga a Zona Centro)
- **moz81 · 79:** «Palmeiras» → «Palmeiras Quelimane»: na Zona Norte o "Palmeiras" é o de Quelimane (a tabela da zona; o da Beira joga a Zona Centro)
- **moz81 · 82:** «Palmeiras» → «Palmeiras Quelimane»: na Zona Norte o "Palmeiras" é o de Quelimane (a tabela da zona; o da Beira joga a Zona Centro)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 4)

- **1991 · moz91:31:** [anulado] jogo mandado repetir por erro do árbitro ("to replay"); a repetição de 3/11 é a que vale (a tabela conta 6 jogos)
- **1992 · moz92:61:** [abandonado] abandonado pela chuva ("abd due to rain") e repetido em 5/7 (a tabela conta 14 jogos de cada clube)
- **1992 · moz92:58:** [gm = 0, gv = 1] a versão de 2003 da página da RSSSF dá a vitória do Maxaquene ("Ferr. Maputo lt Maxaquene"; a de hoje, "1-0" numa rodada "[inferred]"); 0-1, o placar mínimo, faz as linhas dos dois clubes fecharem com a tabela (o placar exato não é conhecido)
- **2013 · moz2013:96:** [vale o placar de campo] a nota diz "to be annulled and replayed", mas o jogo valeu: a tabela conta o 1-0 nas linhas dos dois clubes, e o ogol tem o mesmo 1-0

### Tabelas da página que não são da edição (`TABELAS_FORA`, 3)

- **1990 · moz90:82:** tabela depois da 5ª rodada (de 22): não é a final
- **1995 · moz95:251:** tabela da Zona Sul depois da 2ª rodada: não é a final
- **1996 · moz96:34:** tabela da fase final depois da 2ª rodada (de 5): não é a final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 19)

- **1976:** Semifinal Académica de Maputo x Desportivo de Maputo: a volta (0-2) foi na prorrogação ("[* aet]"); a marca saiu da linha para que ela fosse lida (ver CONSERTA_TEXTO).
- **1992:** Ferroviário de Maputo x Maxaquene da 5ª rodada ("[inferred]" na página): a página de hoje dá 1-0, a versão de 2003 dá a vitória do Maxaquene ("lt"); entra 0-1, o placar mínimo, que faz as linhas dos dois clubes fecharem com a tabela (ver CORRIGE; pesquisa de 25/12). Divergência que fica (sem terceira fonte): faltam 2 gols contra do Conseng e sobram 2 do Desportivo de Maputo.
- **1992:** Rebaixados: a versão de 2003 da página marcava o Chingale de Tete e o Conseng como "Relegated"; a de hoje tirou a marca. Sem outra fonte, ficam sem rebaixamento.
- **2004:** A lista da Wikipédia pt dá o Ferroviário de Maputo campeão (vice: Desportivo de Maputo); a RSSSF e a Wikipédia en dão o Ferroviário de Nampula: fica a RSSSF. A Wikipédia pt erra: o ogol (os 132 jogos) também dá o Ferroviário de Nampula em 1º (44 pontos), o Desportivo de Maputo em 2º (42) e o Ferroviário de Maputo em 3º (35), e o Ferroviário de Nampula jogou a Liga dos Campeões da CAF de 2005 como campeão (pesquisa de 25/12). É o único título do Ferroviário de Nampula (não o primeiro de um clube de fora de Maputo: o Textáfrica, de Chimoio, ganhou em 1976 e o Têxtil do Púnguè, da Beira, em 1981).
- **2009:** Artilheiro: Jerry Sitoe (Ferroviário de Maputo), 16 gols, pela lista de artilheiros da RSSSF (moztops.html) e pela Wikipédia en (a página da temporada da RSSSF não dá artilheiro).
- **2010:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 4 jogos (os dois turnos do Ferroviário de Pemba com o Ferroviário da Beira e com o Desportivo de Maputo); fica o mando da RSSSF.
- **2010:** Artilheiro fora do pacote: a lista da RSSSF (moztops.html) e a Wikipédia en dão Jerry Sitoe (Ferroviário de Maputo) com 16 gols, os mesmos números de 2009, e a pesquisa de 25/12 não achou outra fonte (confiança baixa).
- **2012:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 14 jogos (os dois turnos de seis confrontos do Ferroviário de Pemba e de Liga Desportiva x Incomáti); fica o mando da RSSSF.
- **2013:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Liga Desportiva de Maputo x Matchedje de Maputo, nos dois turnos); fica o mando da RSSSF.
- **2013:** Artilheiro: Sonito (Liga Desportiva de Maputo, "ex Liga Muçulmana" na lista), 18 gols, pela lista de artilheiros da RSSSF (moztops.html) e pelo Jornal Domingo ("revalidou o título de melhor marcador do Moçambola, desta vez abanando as redes adversárias por 18 vezes em 25 encontros", "o dianteiro da Liga Muçulmana"; jornaldomingo.co.mz, "Treinadores escolheram Rúben como melhor de 2013").
- **2015:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Maxaquene x AD Vilankulo); fica o mando da RSSSF.
- **2016:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (UD Songo x Maxaquene, nos dois turnos); fica o mando da RSSSF.
- **2017:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Maxaquene x UP Lichinga, nos dois turnos); fica o mando da RSSSF.
- **2021:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Liga Desportiva de Maputo x Costa do Sol); fica o mando da RSSSF.
- **2021:** Artilheiro: Ejaita Ifoni (Black Bulls), 17 gols, pela RSSSF (a página da temporada, "17 Ejaita (Black Bulls)", e a lista moztops.html) e pelo artigo do jogador na Wikipédia en ("top scorer in the 2020–21 Moçambola, with seventeen goals in fourteen games"; a pesquisa de 25/12 achou o mesmo na imprensa portuguesa, invictadeazulebranco.pt); a lista de artilheiros do artigo da liga na Wikipédia en dá 15.
- **2022:** Artilheiro fora do pacote: as fontes não fecham no número de gols do Isac de Carvalho (Ferroviário de Nampula): RSSSF 12, O País 11, Record 10 (a Wikipédia en: Lau King e Isac, 9; pesquisa de 25/12).
- **2023:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Ferroviário de Lichinga x Baía de Pemba); fica o mando da RSSSF.
- **2025:** Temporada encerrada pela Liga Moçambicana de Futebol (LMF) depois da 24ª rodada de 26 ("Realizaram-se apenas 24 das 26 jornadas previstas"; A Bola, 19/12/2025, "Moçambola 2025 termina mais cedo devido a dificuldades financeiras"): a LMF confirmou o UD Songo campeão e a descida do Textáfrica, do Desportivo de Nacala e do Desportivo da Matola, os três "Relegated" da tabela da RSSSF. Os 24 jogos que faltam não foram jogados (o ogol: 24 jogos "ANU", e os 4 "DA" são os 4 decididos fora de campo, que a RSSSF dá como "awarded").
- **2026:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Ferroviário de Lichinga x AD Vilankulo); fica o mando da RSSSF.

### Identidade dos clubes

Regras em `coleta/moz-1/clubes_moz.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Moçambique: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Costa do Sol", "Ferroviário de Maputo",
  "UD Songo").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (mozchamp.html: "formerly ...") e pelas notas das
  páginas ("now called", "ex-", "new name of"):
  Costa do Sol = Sport Maputo e Benfica = Benfica Maputo ("ex-Sport Maputo e Benfica (now called Clube de Desportos Costa
  do Sol)", 1979; a Wikipédia pt: o nome atual desde 1978); Maxaquene = Sporting Clube de Maputo ("ex-Sporting Clube de
  Maputo (now called Clube de Desportos da Maxaquene)", 1979); Desportivo de Maputo = Grupo Desportivo de Maputo; Liga
  Desportiva de Maputo = Liga Muçulmana ("formerly Liga Desportiva Muçulmana de Maputo"; a Wikipédia pt: o nome novo em
  2014); UD Songo = HCB Songo = Desportivo HCB ("new name of Grupo Desportivo da Hidroeléctrica de Cahora Bassa (Songo)",
  2016); Sporting da Beira = Palmeiras da Beira ("ex-Sporting Clube da Beira (now called Palmeiras da Beira)", 1979; a
  Wikipédia pt: "Em 1978, transformou-se no Palmeiras da Beira" e "re-fundado em 2009 como Sporting Clube da Beira");
  Sporting de Nampula = Namutequeliua ("ex-Sporting Clube de Nampula (now called Namutequeliua de Nampula)", 1979;
  "Namatuqueliua (ex-Sporting) Nampula", 1993); Muhaivire de Nampula = Sport Nampula e Benfica ("ex-Sport Nampula e
  Benfica (now called Muhaivire)", 1979); AD Vilankulo = ENH de Vilankulo, com a troca de nome em 2021 (a RSSSF de 2021:
  "ENH changed name to Associação Desportiva Vilanculo during the season"; o ogol: "ENH de Vilankulos" até 2019 e "AD
  Vilankulo" de 2021 em diante; a Wikipédia pt diz 2020, ano sem campeonato; pesquisa de 25/12); Matchedje de
  Lichinga = Matchedje Niassa; Têxtil do Púnguè =
  GDC Têxtil Púnguè; Cecil de Luabo = CESSEL de Luabo.
- Separados (sem nota que os ligue): o Benfica de Nampula promovido em 2000 e o Muhaivire (ex-Benfica de Nampula, até
  1995); o Vilankulo FC (2010 a 2013) e o ENH (2015 em diante; em 2014 os dois aparecem no campeonato de Inhambane); o
  Migração da Beira (1998/99 e 1999/00) e o Migração da Namaacha (promovido em 2001); o Matchedje de Maputo e o de Mocuba
  (2021 e 2022); os Ferroviários, Estrelas Vermelhas, Matchedjes, Palmeiras, Benficas e Desportivos de cada cidade; o
  Desportivo de Xai-Xai (1993) e o Desportivo de Gaza (1995).
- Nomes do ogol: "LDM de Maputo" e "Liga Desp. Maputo" (a Liga Desportiva de Maputo), "ENH de Vilankulos", "CD Niassa"
  (o Desportivo de Niassa), "1º Maio Quelimane"; "UP de Niassa (Lichinga)" de 2002 a 2005 é o FC Lichinga da RSSSF (o
  ogol usa o código do UP Lichinga de 2017).
- Nomes curtos que dependem do ano: "Palmeiras" é o da Beira (em 1981, na Zona Norte, o de Quelimane: CONSERTA_TEXTO);
  "Estrela Vermelha" é o de Maputo (em 2013 e 2014, o da Beira); "Matchedje" é o de Maputo; "Primeiro de Maio" é o de
  Maputo até 1995 e o de Quelimane de 2015 em diante; "Migração" é o da Beira até 2000 e o da Namaacha depois;
  "Ferroviário" e "Desportivo" sozinhos (1980, 1985, Maputo) são os de Maputo.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial, 1975 (sem campeonato), 1998, 2020, os campeonatos provinciais, o torneio de classificação de 1999/00 (as séries que davam 6 vagas na liga de 12), a Taça Nacional, a Supertaça e a 2ª divisão.
- **Edições sem jogos** (2): 1986, 1993.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1976 a 1998/99 pela página de cada temporada da RSSSF: as zonas e a fase final com parte dos jogos; em vários anos só a tabela final sem os gols (1982, 1997), só o topo (1983, 1984) ou só o campeão (1986); 1993 só com as tabelas da Zona Norte e da Zona Sul; 1988, 1989 e 1990 com alguns jogos e o pódio da página. Fonte que resolveria: o arquivo da Federação Moçambicana de Futebol, o Notícias ou o Domingo.
- Decisões do Guilherme (22/12, opção A nas três): a era colonial (1955 a 1974) fora; 1998 (a mini-liga não oficial) e 2020 (cancelado antes da 1ª rodada) fora; de 1976 a 1999 as zonas e a fase final, sem os campeonatos provinciais. Fora também o torneio de classificação de 1999/00 e o play-off de acesso de 2006.
- 1992 com divergências pequenas (sem terceira fonte); 2025 parado em 18/12 com 158 dos 182 jogos (UD Songo campeão pela tabela da página). A lista da Wikipédia pt dá outro campeão em 2004 (Ferroviário de Maputo; a RSSSF e a Wikipédia en: Ferroviário de Nampula).
- Artilheiros com duas fontes em 14 anos (COD1-009; 2012, 2021 e 2022 divergem); autores dos gols só em uns poucos jogos (1999/00 e alguns outros); cartões, nenhum.
- Identidade a conferir: Costa do Sol = Sport Maputo e Benfica; Maxaquene = Sporting de Maputo; Sporting da Beira = Palmeiras da Beira; Sporting de Nampula = Namutequeliua; Muhaivire = Sport Nampula e Benfica (o Benfica de Nampula de 2000 separado); Liga Desportiva de Maputo = Liga Muçulmana; UD Songo = HCB Songo; AD Vilankulo = ENH (o Vilankulo FC de 2010 a 2013 separado); Migração da Beira x Migração da Namaacha; Matchedje de Maputo x Matchedje de Mocuba. O ogol chama o FC Lichinga de 2002 a 2005 de "UP de Niassa" e troca o mando em 28 jogos de 2010 a 2026.
- Pesquisa de pendências de fonte (25/12) aplicada em 26/12: 2025 fechada como temporada encerrada pela LMF (A Bola); 2004 com o texto corrigido (a Wikipédia pt erra o campeão); 1992 Ferroviário de Maputo x Maxaquene corrigido para 0-1 pela versão de 2003 da RSSSF; artilheiros de 2009, 2013 e 2021 com 2 fontes; troca de nome do AD Vilankulo em 2021. Edições incompletas passam a contar as tabelas que fecham com os jogos (1980: 2 conferidas). Continuam abertos, sem fonte que feche: artilheiro de 2010 e de 2022, rebaixados de 1992 (Chingale e Conseng), os 2 gols do Desportivo de Maputo e do Conseng em 1992, o clube do artilheiro de 2012 e o Migração.

## 10. Arquivos e comandos

Código em `coleta/moz-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato de Moçambique no ogol ("Liga Moçambicana") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional de Moçambique para data/coleta/moz-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Moçambique, em inglês ("Moçambola") e em português |
| `clubes_moz.py` | Identidade dos clubes de Moçambique: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional de Moçambique (moz-1): de 1976 a 2026, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional de Moçambique, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional de Moçambique e grava o pacote em data/coleta/moz-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/moz-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/moz-1/wikipedia/en_<temporada>.txt; sem ele, o |

- Fontes baixadas: `data/coleta/moz-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/moz-1/pacote/`; relatório: `docs/coleta/moz-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/moz-1/baixar_ogol.py
python coleta/moz-1/baixar_rsssf.py
python coleta/moz-1/baixar_wikipedia.py
python coleta/moz-1/importar.py
python coleta/moz-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py moz-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

