# Campeonato Burquinense (`bfa-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/bfa-1/pacote/`, do código `coleta/bfa-1/` e do relatório `docs/coleta/bfa-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 64, de 1960/61 a 2025/26; 35 sem jogos.
- **Jogos:** 5502 (5450 com placar); **gols:** 10280; **gols com autor:** 189 (2%); **cartões:** 0.
- **Clubes:** 48; **artilheiros:** 8 edições com artilheiro (10 linhas, com empates).
- **Classificação final:** 64 edições; **tabelas publicadas guardadas para conferência:** 450 linhas.
- **No banco:** ainda não; **último commit do pacote:** 541ed9fe4.
- **Observação da competição:** Campeonato nacional de Burkina Faso (Alto Volta até 1984; Championnat National, Première Division, Ligue 1) de 1960/61 a 2025/26, como a lista de campeões da RSSSF: 63 campeões e a 2019/20, abandonada pela Covid-19, sem campeão. 1981 e 1982 não tiveram campeonato; a era colonial (1956/57) fica de fora. Até 1997 quase só o campeão (e a tabela de alguns anos).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional de Burkina Faso (bfa-1): de 1960/61 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o campeonato nacional
desde a independência (Alto Volta até agosto de 1984; Championnat National de 1ère Division, Première Division, Ligue 1),
como a lista da RSSSF (tablesb/burkfchamp.html, "Number of Championships (63)") e as Wikipédias en ("Ligue 1 (Burkina
Faso)") e fr ("Championnat du Burkina Faso de football"): 64 edições, 63 com campeão e a 2019/20 sem campeão.
Decisões do Guilherme (23/12, opção A em todas):
- começa em 1960/61, a primeira edição da lista; a 1956/57 (torneios regionais de Ouagadougou e de Bobo-Dioulasso, da
  era colonial) fica de fora; 1981 e 1982 não tiveram campeonato; a 2026/27, em andamento, fica de fora;
- rótulos pela temporada real das páginas da RSSSF (como no Senegal), misturando ano civil e duas metades;
- a 2019/20 (abandonada pela Covid-19 em 4 de maio de 2020, depois de 24 de 30 rodadas) entra sem campeão, com os jogos e
  a tabela da interrupção;
- os anos só com campeão (1962 a 1988 e 1994 a 1997) entram sem jogos; 1963/64 com a ida da final; 1984, 1988/89 e
  1991/92 com a classificação incompleta da página; 1989/90, 1990/91 e 1992/93 com a tabela final;
- 1997/98, 1998/99 e 2000 com o que a RSSSF tem (jogos com placar, os só com o vencedor, e a tabela);
- 2011/12 em duas fases: os dois grupos regionais e a "Super Division" (fase final de 8);
- USFA = ASFAN = USFAN e ASFA-Yennenga = Jeanne d'Arc (um clube só, como a RSSSF e as Wikipédias);
- a RSSSF é a fonte dos jogos; o ogol confere de 2014/15 a 2025/26 (menos a 2019/20, sem jogos no ogol).
Ficam de fora a Coupe du Faso, a Supercoupe, a Coupe des Leaders, a 2ª e a 3ª divisões e os play-offs de acesso.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (burkf61, burkf64, burkf84, burkf89 ... burkf99,
burkf00 ... burkf09, burkf2010 ... burkf2026; a de 1995 é burkfcup95). trechos: [(página, linha inicial, linha final)];
linha inicial 0: logo depois do título da 1ª divisão ("Championnat National de 1ère Division", "Championnat National
Première Division", "Ligue 1"); linha final None: a copa ou outra competição (FIM_PADRAO). O ogol ("Liga da Burkina
Faso") tem os jogos de 2014/15 em diante (menos a 2019/20): 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 64, de 1960/61 a 2025/26, como a lista de campeões da RSSSF (`burkfchamp.html`, "Number of Championships (63)") e as Wikipédias en e fr: 63 com campeão e a 2019/20 sem campeão (abandonada pela Covid-19). Temporadas pela página de cada ano da RSSSF, misturando ano civil (1962 a 1988, 1994 a 1997, 2000, 2001, 2002, 2007, 2013) e duas metades (1960/61, 1963/64, 1988/89 a 1992/93, 1997/98, 1998/99, 2002/03 a 2005/06, 2007/08 a 2011/12, 2013/14 em diante). Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: até 1997 só o campeão, a tabela ou a lista de participantes; 1997/98 com parte dos jogos; a temporada inteira de 1998/99 em diante, com resultados sem placar em 1998/99 e 2000); ogol (Liga da Burkina Faso: os jogos de 2014/15 a 2025/26, menos a 2019/20, para conferir data e placar); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão, o palmarès do fr, e as tabelas dos artigos de temporada en e fr, 3ª fonte); gioscore (2ª fonte da 2025/26, conferido à mão na pesquisa de fontes de 25/12/2026: o ogol dessa temporada não é confiável).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/bfa-1/clubes_bfa.py`. Identidades conferidas na pesquisa de fontes de 25/12/2026: confirmadas o Majestic SC de Pô = o de Saponé (Burkina24, 11/12/2017) e o AS Kouritenga = AS Koupèla; com confiança média, ASFA-Yennenga = Jeanne d'Arc e USFA = ASFAN; a dúvida JC Boulkiende x Jeunesse Club (1997/98) fica para a revisão.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 3 pontos por vitória, 2 por empate e 1 por derrota de 1988/89 a 1992/93). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols); jogo sem resultado na página ("---", "-", "ppd") fica de fora.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 23.
- **Edições com alguma tabela divergente** (2; motivo no relatório, na edição): 2004/05, 2007/08.
- **Edições sem tabela para conferir** (39): 1960/61, 1962, 1963, 1963/64, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1983, 1984, 1985, 1986, 1987, 1988, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1994, 1995, 1996, 1997, 1997/98, 1998/99, 2000, 2010/11.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 9 | 1 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 9 | 136 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 11 | 1746 | 94% | 0% | 100% | 0% | 0% | 0% | 5% | 0.0 |
| 2010s | 10 | 2111 | 91% | 0% | 91% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1508 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1960/61 a 1963: 1 clubes
- 1963/64: 2 clubes
- 1965 a 1983: 1 clubes
- 1984: 5 clubes
- 1985 a 1988: 1 clubes
- 1988/89 a 1989/90: 14 clubes
- 1990/91 a 1997: 12 clubes
- 1997/98: 16 clubes
- 1998/99 a 2003/04: 12 clubes
- 2004/05 a 2010/11: 14 clubes
- 2011/12: 20 clubes
- 2013 a 2019/20: 16 clubes
- 2020/21: 18 clubes
- 2021/22 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1960/61 a 1988: 2
- 1988/89 a 2025/26: 3

**Nome oficial:**

- 1960/61 a 1998/99: Championnat National
- 2000 a 2008/09: Championnat National de 1ère Division
- 2009/10 a 2022/23: Championnat National Première Division
- 2023/24 a 2025/26: Ligue 1

**Formato** (fases na ordem, do edicoes.csv):

- 1960/61 a 1963: sem jogos (só o campeão)
- 1963/64: jogos incompletos (só a ida da final; a volta: "Result not known")
- 1965 a 1983: sem jogos (só o campeão)
- 1984: sem jogos (só a classificação incompleta)
- 1985 a 1988: sem jogos (só o campeão)
- 1988/89: sem jogos (só a classificação incompleta)
- 1989/90 a 1990/91: sem jogos (só a tabela final)
- 1991/92: sem jogos (só a classificação incompleta)
- 1992/93: sem jogos (só a tabela final)
- 1994 a 1997: sem jogos (só o campeão)
- 1997/98 a 2000: jogos incompletos (só os resultados que a página traz)
- 2001 a 2009/10: pontos corridos
- 2010/11: sem jogos (só a tabela final)
- 2011/12: 2 grupos + fase final
- 2013 a 2018/19: pontos corridos
- 2019/20: temporada não terminada
- 2020/21 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1997/98: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2011/12: Primeira fase (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 35 edições
- lista de campeões da RSSSF: 28 edições
- calculada com os jogos que a página traz: 1 edições

**Observações das edições:**

- 1960/61: a RSSSF só traz o campeão (ASF Bobo-Dioulasso) e seis participantes de Bobo-Dioulasso (ASFB, Bobo Sport, USFRAN, Jeunesse Club, Modèle e RCB); a Wikipédia en chama a edição de "1961"
- 1962: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1963: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1963/64: a RSSSF só traz a ida da final (a volta: "Result not known") e o campeão (USFRAN)
- 1965: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1966: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1967: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1968: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1969: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1970: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1971: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1972: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1973: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1974: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1975: a RSSSF só traz o campeão, com o placar "2-1 RC Kadiogo" ao lado (a lista não diz que jogo é esse: fica de fora)
- 1976: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1977: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1978: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1979: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1980: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1983: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1984: a RSSSF só traz os pontos dos cinco primeiros ("Top Final Table"), e o 5º (Bobo Sport) aparece com 28, mais que o campeão (ASFAN, 24): a ordem é a da página; em agosto de 1984 o Alto Volta passou a chamar-se Burkina Faso
- 1985: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1986: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1987: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1988: a RSSSF só traz o campeão (a lista de campeões; não há página da temporada)
- 1988/89: a RSSSF só traz os jogos e os pontos de cada clube (sem vitórias, empates, derrotas e gols); pontos 3-2-1 (vitória, empate, derrota)
- 1989/90: a RSSSF só traz a tabela final, sem os jogos; pontos 3-2-1 (vitória, empate, derrota)
- 1990/91: a RSSSF só traz a tabela final, sem os jogos; o ASF Bobo-Dioulasso, último, ficou na 1ª divisão ("Apparently, ASFB were allowed to remain in the first division"); pontos 3-2-1 (vitória, empate, derrota)
- 1991/92: a RSSSF só traz os jogos e os pontos de cada clube (e o saldo dos dois primeiros, empatados com 53: Etoile Filante +26, ASFA-Yennenga +22); pontos 3-2-1 (vitória, empate, derrota)
- 1992/93: a RSSSF só traz a tabela final, sem os jogos; pontos 3-2-1 (vitória, empate, derrota)
- 1994: a RSSSF só traz os 12 participantes e o campeão, sem tabela nem jogos; rebaixados: USFRAN, Espérance de Ouagadougou e Bobo Sport
- 1995: a RSSSF só traz os 12 participantes e o campeão, sem tabela nem jogos; rebaixados: Jeunesse Club de Bobo-Dioulasso e FC Boulgou
- 1996: a RSSSF só traz os 12 participantes e o campeão, sem tabela nem jogos; o RC Kadiogo em 5º; rebaixados: Stade Yatenga e USFRAN
- 1997: a RSSSF só traz os 12 participantes e o campeão, sem tabela nem jogos; o RC Kadiogo em 5º; os rebaixados não são conhecidos ("may have included AS Maya")
- 1997/98: a RSSSF só traz a 9ª rodada das duas poules (de 14) e as rodadas 3, 6, 7 e 8 do torneio final de 6 (de 10), as tabelas depois delas, só com os pontos, e o topo da tabela final (1. USFA, 2. Etoile Filante); a lista e a Wikipédia en chamam o campeão de USFAN
- 1998/99: a página tem as 22 rodadas, mas uns 20 jogos sem resultado ("---", adiados) e uns poucos só com o vencedor; a classificação é a tabela final da página
- 2000: a página tem as 22 rodadas, mas uns 25 jogos sem resultado ("-") ou só com o vencedor; a tabela final da página está incompleta (sem os números do 5º ao 7º e do 12º), e a classificação é ela; a tabela depois da 19ª rodada é completa
- 2001: a temporada foi de dezembro de 2000 a junho de 2001 (a RSSSF a chama de 2001)
- 2010/11: a RSSSF só traz a tabela final, sem os jogos; ninguém caiu ("no relegation as championship is extended to 20 clubs (in 2 groups of 10)")
- 2011/12: os grupos A (com os clubes de Ouagadougou) e B (com os de Bobo-Dioulasso) da primeira fase só com a tabela de confrontos (sem datas nem rodadas); a fase final ("Super Division") com os 4 primeiros de cada grupo, em turno e returno
- 2019/20: temporada abandonada pela Covid-19 depois de 24 de 30 rodadas, sem campeão nem rebaixados ("league abandoned on 4 May; no champions declared and no clubs relegated"; a federação anulou o campeonato em 5/5/2020, pela Wikipédia fr); a classificação é a tabela da interrupção

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Étoile Filante de Ouagadougou: 13
- ASFA-Yennenga: 13
- US Forces Armées: 7
- Silures: 7
- RC Bobo-Dioulasso: 4
- Rail Club du Kadiogo: 4
- ASF Bobo-Dioulasso: 3
- USFRAN: 3
- Rahimo FC: 3
- US Ouagadougou: 2
- AS Douanes de Ouagadougou: 2
- Commune FC: 1
- AS Sonabel: 1
- Sem campeão: 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1960/61 | ASF Bobo-Dioulasso | — |
| 1962 | Étoile Filante de Ouagadougou | — |
| 1963 | USFRAN | — |
| 1963/64 | USFRAN | Étoile Filante de Ouagadougou |
| 1965 | Étoile Filante de Ouagadougou | — |
| 1966 | ASF Bobo-Dioulasso | — |
| 1967 | US Ouagadougou | — |
| 1968 | USFRAN | — |
| 1969 | US Forces Armées | — |
| 1970 | US Forces Armées | — |
| 1971 | US Forces Armées | — |
| 1972 | RC Bobo-Dioulasso | — |
| 1973 | ASFA-Yennenga | — |
| 1974 | Silures | — |
| 1975 | Silures | — |
| 1976 | Silures | — |
| 1977 | Silures | — |
| 1978 | Silures | — |
| 1979 | Silures | — |
| 1980 | Silures | — |
| 1983 | US Ouagadougou | — |
| 1984 | US Forces Armées | RC Bobo-Dioulasso |
| 1985 | Étoile Filante de Ouagadougou | — |
| 1986 | Étoile Filante de Ouagadougou | — |
| 1987 | US Forces Armées | — |
| 1988 | Étoile Filante de Ouagadougou | — |
| 1988/89 | ASFA-Yennenga | Étoile Filante de Ouagadougou |
| 1989/90 | Étoile Filante de Ouagadougou | ASFA-Yennenga |
| 1990/91 | Étoile Filante de Ouagadougou | US Cheminots |
| 1991/92 | Étoile Filante de Ouagadougou | ASFA-Yennenga |
| 1992/93 | Étoile Filante de Ouagadougou | RC Bobo-Dioulasso |
| 1994 | Étoile Filante de Ouagadougou | — |
| 1995 | ASFA-Yennenga | — |
| 1996 | RC Bobo-Dioulasso | — |
| 1997 | RC Bobo-Dioulasso | — |
| 1997/98 | US Forces Armées | Étoile Filante de Ouagadougou |
| 1998/99 | ASFA-Yennenga | Étoile Filante de Ouagadougou |
| 2000 | US Forces Armées | Étoile Filante de Ouagadougou |
| 2001 | Étoile Filante de Ouagadougou | ASFA-Yennenga |
| 2002 | ASFA-Yennenga | US Forces Armées |
| 2002/03 | ASFA-Yennenga | US Ouagadougou |
| 2003/04 | ASFA-Yennenga | US Ouagadougou |
| 2004/05 | Rail Club du Kadiogo | US Ouagadougou |
| 2005/06 | ASFA-Yennenga | Rail Club du Kadiogo |
| 2007 | Commune FC | Étoile Filante de Ouagadougou |
| 2007/08 | Étoile Filante de Ouagadougou | US Ouagadougou |
| 2008/09 | ASFA-Yennenga | Étoile Filante de Ouagadougou |
| 2009/10 | ASFA-Yennenga | Étoile Filante de Ouagadougou |
| 2010/11 | ASFA-Yennenga | US Ouagadougou |
| 2011/12 | ASFA-Yennenga | AS Sonabel |
| 2013 | ASFA-Yennenga | Santos FC |
| 2013/14 | Étoile Filante de Ouagadougou | US Forces Armées |
| 2014/15 | RC Bobo-Dioulasso | Étoile Filante de Ouagadougou |
| 2015/16 | Rail Club du Kadiogo | US Ouagadougou |
| 2016/17 | Rail Club du Kadiogo | Étoile Filante de Ouagadougou |
| 2017/18 | ASF Bobo-Dioulasso | Rail Club du Kadiogo |
| 2018/19 | Rahimo FC | Salitas FC |
| 2019/20 | — | — |
| 2020/21 | AS Sonabel | AS Douanes de Ouagadougou |
| 2021/22 | Rail Club du Kadiogo | Majestic SC |
| 2022/23 | AS Douanes de Ouagadougou | Salitas FC |
| 2023/24 | AS Douanes de Ouagadougou | Majestic SC |
| 2024/25 | Rahimo FC | US Forces Armées |
| 2025/26 | Rahimo FC | US Forces Armées |

**Rebaixados marcados na classificação:** 64 em 30 edições (só onde a tabela publicada marca a queda); quem mais caiu: Kiko FC (4), Jeunesse Club de Bobo-Dioulasso (4), ASEC Koudougou (4), Boulgou FC (3), Sanmatenga FC (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1998/99: Santos FC -1
- 1998/99: RC Bobo-Dioulasso +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/bfa-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **burkf64 · 17:** «USFRAN  (Bobo-Dioulasso)» → «USFRAN (Bobo-Dioulasso)»: os dois espaços entre o nome e a cidade faziam a cidade virar o nome do mandante
- **burkf05 · 27:** «SONABEL26» → «SONABEL 26»: faltava o espaço entre o nome e os jogos na linha da tabela
- **burkf05 · 336:** «SONABEL26» → «SONABEL 26»: faltava o espaço entre o nome e os jogos na linha da tabela

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 4)

- **2005/06 · burkf06:289:** [oficial = (1, 0)] jogo abandonado pelos jogadores do Etoile Filante no 0-0, aos 90+3', e dado ao ASFA-Yennenga por 1-0 (a tabela conta o 1-0 nas linhas dos dois)
- **2009/10 · burkf2010:299:** [oficial = (2, 0)] jogo dado ao US Comoé por 2-0 ("apparently awarded; reported 0-2": o 0-2 é o do campo); a tabela conta o 2-0 nas linhas dos dois
- **2016/17 · burkf2017:349:** [wo_v, gm = 1, gv = 0] vitória dada ao Santos FC com o placar do campo (1-0 para o RC Bobo-Dioulasso) mantido ("awarded as win to Santos but original score of 1-0 apparently stood"); a tabela conta assim
- **2025/26 · burkf2026:179:** [data = 2025-11-24] data de 23/11/2025 (a do "[Nov 23]" da página) trocada por 24/11/2025, a do ogol e a do gioscore (pesquisa de fontes de 25/12/2026)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 10)

- **2000 · burkf00:168:** tabela depois da 19ª rodada (de 22): não é a final
- **2000 · burkf00:207:** linha da tabela final incompleta (a classificação é a tabela final da página, lida inteira)
- **2000 · burkf00:209:** linha da tabela final incompleta (a classificação é a tabela final da página, lida inteira)
- **2007 · burkf07:357:** tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral; a linha do 5º vem com vírgula ("5,AS de la SONABEL")
- **2007 · burkf07:362:** tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral
- **2007 · burkf07:373:** tabela só com os clubes de fora de Ouagadougou ("Rest-Table"), tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral
- **2007/08 · burkf08:72:** tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral
- **2007/08 · burkf08:397:** tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral (repetida no fim da página)
- **2008/09 · burkf09:78:** tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral; nela o Rail Club du Kadiogo tem 11-12-3, 21-13 e 45 pontos, e na geral 10-13-3, 20-13 e 43, como os jogos
- **2008/09 · burkf09:414:** tabela só com os clubes de Ouagadougou, tirada da tabela geral, para a cota de rebaixamento por cidade ("the worst club from Ouagadougou is also relegated"): fica a tabela geral (repetida no fim da página)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 42)

- **1988/89:** O "ASRAN (Ouagadougou)" é o Rail Club du Kadiogo ("Founded in 1967 as ASFRAN. In 1989 was renamed to RC Kadiogo", páginas de 2007/08 e 2008/09); a página diz que o ASRAN e o USFRAN não entraram em 1989/90 e dá o Rail Club Kadiogo como promovido: a revisão deve conferir a identidade.
- **1989/90:** O "BPS Bouloumpoukou" é o Bouloumpoukou FC ("BPS later known as BPFC"). A tabela não fecha nos gols ("NB: total goal difference -7", da própria página).
- **1990/91:** O "AS Forces Armees Ouagadougou (ASFA)", 10º e rebaixado, é o US Forces Armées (o ASFA-Yennenga é o 5º). A tabela não fecha nos gols por 1 ("NB: total GD -1", da própria página).
- **1997/98:** O campeão é o USFA (o "Top Final Table": 1. USFA, 2. Etoile Filante); a lista e a Wikipédia en dizem USFAN, o mesmo clube ("USFA [includes ASFAN and USFAN]"). Na poule B, o "Bongo Sports (Bobo-Dioulasso)" da tabela ("Bongo" nos jogos) é o Bobo Sport e o "JC Boulkiende (Koudougou)" é o "JCB" dos jogos; na poule A, "UFSA" é o USFA (ver clubes_bfa.py). Dois jogos do torneio final empatados foram decididos nos pênaltis ("ASFB won on pen", "USFA 6-5 on pen"): ficam como empate.
- **1997/98:** O vice (Etoile Filante) é deduzido pela vaga na Copa da CAF: a versão de 2003 da página dizia "Apparently USFA won the title and Etoile Filante qualified for the CAF Cup (so finished second)", e a página da Copa da CAF de 1999 da RSSSF (afcup99) tem o Etoile Filante; não há tabela final completa que o confirme.
- **1997/98:** Para a revisão: o "JC Boulkiende (Koudougou)" da poule B ("JCB" nos jogos) pode ser o Jeunesse Club de Bobo-Dioulasso, o "JCB" dos outros anos; nenhuma fonte achada na pesquisa de 25/12/2026 decide (fica o JC Boulkiende, como a tabela da página).
- **1997/98:** Pesquisa de fontes de 25/12/2026: nenhuma fonte com os jogos que faltam (só a 9ª rodada das poules e quatro rodadas do torneio final); fica como está.
- **1998/99:** O "USC Ouagadougou" da tabela ("USCO" nos jogos) é o US Comoé: os 12 de 2000 são os de 1998/99 sem o Boulgou (rebaixado) e com o US Ouagadougou (promovido), e a tabela de 2000 dá "US de la Comoé (Banfora) [USCO]". O play-off de rebaixamento do Jeunesse Club com o Olympic de Pô ("JCB bt Pô"; o JCB ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- **1998/99:** Pesquisa de fontes de 25/12/2026: a página não fecha (jogos sem resultado ou só com o vencedor) e nenhuma fonte traz os jogos que faltam; a classificação continua a tabela final da página; fica como está.
- **2000:** A Wikipédia fr chama o campeão de USFAN (o mesmo USFA). O play-off de acesso do US Comoé (11º) com o Olympic de Pô ("Olympic won 2nd leg and promotion") fica de fora (com clubes da 2ª divisão, como o acesso). O US Comoé e o Jeunesse Club (12º) caíram (nenhum dos dois está na 2001).
- **2000:** Pesquisa de fontes de 25/12/2026: a página não fecha (jogos sem resultado ou só com o vencedor, tabela final incompleta) e nenhuma fonte traz os jogos que faltam; a classificação continua a tabela final da página; fica como está.
- **2001:** O play-off de rebaixamento do ASEC Koudougou (11º; o ASECK ficou: está na 2002) fica de fora (com clubes da 2ª divisão, como o acesso).
- **2002:** O play-off de acesso do US Comoé (11º) com o AS Sonabel ("USCO remained in 1st division") fica de fora (com clubes da 2ª divisão, como o acesso).
- **2002/03:** O play-off de acesso do US Comoé (11º) com o Olympic Nahouri (o acesso do Olympic foi anulado num protesto do USCO, que ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- **2003/04:** O play-off de acesso do US Comoé (11º) com o ASEC Koudougou (três jogos; o USCO ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- **2003/04:** Artilheiros (decisão do Guilherme, 26/12/2026): os dois da RSSSF (burkf04 e burkftops: "Hyacinthe Hermann P. Ouédraogo (USO) and Mamadou Kanté (ASFA-Y) 13 goals"). A 2ª fonte (national-football-teams) confirma o Ouédraogo, do US Ouagadougou, e os 13 gols; o Kanté, com 13, está também na caixa do artigo fr da temporada, que dá o Jonathan Pitroipa no lugar do Ouédraogo.
- **2004/05:** Divergência que fica: a linha do ASEC Koudougou na tabela tem 41 gols contra e a soma dos jogos dá 39; todas as outras linhas fecham com os jogos, e a tabela não fecha nos gols (406 pró, 408 contra): erro na linha da tabela da RSSSF (a Wikipédia fr a copia). O play-off da cota de Bobo-Dioulasso (Jeunesse Club x AS Maya, três jogos; o JCB ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- **2004/05:** Pesquisa de fontes de 25/12/2026: nenhuma fonte dos jogos além da RSSSF para achar o jogo dos 2 gols contra do ASEC Koudougou; fica como está.
- **2005/06:** O USFRAN (13º) foi ao play-off da cota de Bobo-Dioulasso, que não está na página, e jogou a 2ª divisão em 2007 ("USFRAN won the second level promotion playoff"): rebaixado.
- **2007:** A página diz que outras fontes dão 32 pontos ao Santos e 23 ao US Comoé; a tabela da página (33 e 22) fecha com os jogos: fica ela. O Santos, 8º dos clubes de Ouagadougou, caiu direto pela cota da cidade; o ASEC Koudougou, último, também. O play-off da cota de Bobo-Dioulasso (Bobo Sport x USFRAN; o Bobo Sport ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- **2007/08:** As linhas do US Forces Armées (9-9-8, 35 pontos) e do Rail Club du Kadiogo (7-10-9, 32) não fecham com os próprios pontos; os jogos dão 9-8-9 e 7-11-8, que fecham com os 35 e os 32: erro nas colunas da tabela (a classificação usa os números dos jogos). O AS Sonabel, pior dos clubes de Ouagadougou, caiu pela cota da cidade. O play-off da cota de Bobo-Dioulasso (Jeunesse Club x Bobo Sport; o Bobo Sport ficou) fica de fora (com clubes da 2ª divisão, como o acesso).
- **2007/08:** Pesquisa de fontes de 25/12/2026: nenhuma outra tabela da temporada para conferir as colunas do US Forces Armées e do Rail Club du Kadiogo; fica como está.
- **2008/09:** O US Ouagadougou, pior dos clubes de Ouagadougou, caiu pela cota da cidade, e o Commune FC perdeu o play-off de Ouagadougou ("AS Sonabel promoted, CF Ouagadougou relegated"). O play-off de Ouagadougou (Commune FC x AS Sonabel) fica de fora (com clubes da 2ª divisão, como o acesso).
- **2009/10:** US Comoé x Etoile Filante (15/5/2010) foi dado ao US Comoé por 2-0 (o 0-2 foi o do campo): ver CORRIGE. O Rail Club du Kadiogo, pior dos clubes de Ouagadougou (5º), perdeu o play-off da cidade ("USO promoted, RCK relegated"), que fica de fora.
- **2011/12:** A decisão do Guilherme (opção A) supunha os grupos regionais só com a tabela; a página traz também a tabela de confrontos de cada grupo, e os 180 jogos entram (sem datas nem rodadas; as tabelas dos dois grupos fecham com eles). A tabela de confrontos da Super Division repete os jogos das rodadas, que valem.
- **2016/17:** RC Bobo-Dioulasso x Santos FC (19/5/2017): vitória dada ao Santos, com os gols do campo (1-0 para o RC Bobo) mantidos, como a tabela conta: ver CORRIGE. O ogol dá outro placar em dois jogos (Rahimo x ASFA-Yennenga e Majestic x US Forces Armées, o resultado oposto); a tabela da RSSSF fecha com os da RSSSF: fica a RSSSF.
- **2016/17:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (AJEB x Majestic SC); fica o mando da RSSSF.
- **2014/15:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Majestic SC x Rail Club du Kadiogo e Etoile Filante x US Ouagadougou, que o ogol chama de "Ouagadougou"); fica o mando da RSSSF.
- **2014/15:** O ogol dá a AS Sonabel x KOZAF (1-0) a data 28/12/2015, um ano depois da da RSSSF (28/12/2014): o jogo fica sem par no ogol.
- **2015/16:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (os dois turnos de US Forces Armées x Majestic SC); fica o mando da RSSSF.
- **2015/16:** O ogol dá como adiados ("ADI", 14/5/2016) três jogos que a RSSSF tem, com placar, em 25/5/2016 (Bouloumpoukou x RC Bobo-Dioulasso, Majestic x AS Sonabel e US Comoé x Rail Club du Kadiogo): fica a RSSSF.
- **2018/19:** O ogol dá outra data, de 11 dias a dois meses antes, a seis jogos do Salitas FC (as datas marcadas de jogos adiados): fica a data da RSSSF.
- **2021/22:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 13 jogos (quase todos do turno, de outubro de 2021 a janeiro de 2022); fica o mando da RSSSF.
- **2021/22:** O ogol tem outro placar em seis jogos da última rodada (21/5/2022); a tabela da RSSSF fecha com os placares da RSSSF: fica a RSSSF.
- **2022/23:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 3 jogos (da última rodada); fica o mando da RSSSF.
- **2022/23:** Em cinco jogos da última rodada (31/3 a 2/4/2023) o ogol troca os dois clubes e deixa o placar na mesma ordem (o resultado fica o oposto); a tabela da RSSSF fecha com os jogos da RSSSF: fica a RSSSF.
- **2023/24:** O ogol dá outra data, cerca de um mês antes, a onze jogos (as datas marcadas de jogos adiados) e 0-0 a dois jogos de fevereiro de 2024 que a RSSSF tem com outro placar; a tabela da RSSSF fecha com os jogos da RSSSF: fica a RSSSF.
- **2024/25:** O ogol tem outro placar em sete jogos (seis deles 0-0 em novembro de 2024, provavelmente sem o resultado); a tabela da RSSSF fecha com os jogos da RSSSF: fica a RSSSF.
- **2020/21:** O jogo ASF Bobo-Dioulasso x Salitas FC foi dado como derrota por 0-3 para os dois ("neither club showed"): a tabela conta um jogo, uma derrota e 3 gols contra para cada um ("NB: two more losses than wins and overall goal difference -6").
- **2025/26:** O Etoile Filante (14º) perdeu o play-off de rebaixamento para o US Comoé, da 2ª divisão, e caiu; o AS Sonabel (13º) ganhou o dele. O play-off (Etoile Filante x US Comoé e AS Sonabel x KOZAF) fica de fora (com clubes da 2ª divisão, como o acesso).
- **2025/26:** O ogol desta temporada não serve de 2ª fonte para boa parte do returno: só 189 dos 240 jogos casam; o ogol troca o mando em 6 jogos, troca os dois clubes deixando o placar na mesma ordem em 16 (o resultado fica o oposto) e tem outros jogos ou outros placares nos demais; a tabela da RSSSF fecha com os jogos da RSSSF: fica a RSSSF. O ogol de 2025/26 não é confiável.
- **2025/26:** 2ª fonte desta temporada: o gioscore (gioscore.com, Burkina Faso Premier League, season=26540; pesquisa de fontes de 25/12/2026), conferido à mão: a tabela final é idêntica à da RSSSF nas 16 linhas e 232 dos 235 jogos são iguais. Das diferenças, US Forces Armées x AS Sonabel (rodada 10) passa a 24/11/2025, a data do ogol e do gioscore (ver CORRIGE); ASFA-Yennenga x ASF Bobo-Dioulasso fica em 25/10 (RSSSF e ogol; o gioscore dá 24/10).

### Identidade dos clubes

Regras em `coleta/bfa-1/clubes_bfa.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Burkina Faso: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("ASFA-Yennenga", "Rail Club du Kadiogo", "US
  Forces Armées"). As páginas usam muito as siglas ("EFO", "ASFA/Y", "USFA", "RCK", "RCB", "ASFB", "USCO", "JCB").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (burkfchamp.html: "[includes Jeanne d'Arc]",
  "[includes ASFAN and USFAN]"; decisão do Guilherme, 23/12/2026) e pelas notas das páginas:
  ASFA-Yennenga = Jeanne d'Arc ("Founded in 1947 as Jeanne d'Arc. Later renamed to ASFA-Yennenga", 2007/08); US Forces
  Armées = ASFAN = USFAN = AS Forces Armées ("Older names ASFAV, ASFAN, ASFAP and USFAN", 2007/08); Rail Club du Kadiogo
  = ASRAN ("Founded in 1967 as ASFRAN. In 1989 was renamed to RC Kadiogo", 2007/08: o "ASRAN (Ouagadougou)" de 1988/89
  é o clube da Régie Abidjan-Niger, a ferrovia, de Ouagadougou; a página de 1988/89 diz que o ASRAN não entrou em
  1989/90 e dá o Rail Club Kadiogo como promovido); Bouloumpoukou FC = BPS ("BPS later known as BPFC", 1989/90); US
  Comoé = USM Banfora ("USCO  Union Sportive des Miniers de Banfora", 2002); AS Koupèla = AS Kouritenga ("AS Koupèla
  aka AS Kourittenga", 2009/10); Commune FC = CF Ouagadougou ("CFO"); Majestic SC de Pô = Majestic SC (Saponé) (o mesmo
  nome, em temporadas seguidas; a página não diz da mudança).
- Identidades conferidas na pesquisa de fontes de 25/12/2026: confirmadas o Majestic SC de Pô = o de Saponé (Burkina24,
  11/12/2017) e o AS Kouritenga = AS Koupèla; com confiança média, ASFA-Yennenga = Jeanne d'Arc e USFA = ASFAN.
- Siglas que dependem do ano: "JCB" é o JC Boulkiende (Koudougou) em 1997/98 (a tabela da poule B) e o Jeunesse Club de
  Bobo-Dioulasso nos outros anos (o de 1997/98 pode ser o Jeunesse Club: fica para a revisão, ver explicacoes.py); o "USC Ouagadougou" de 1998/99 (sigla USCO nos jogos) é o US Comoé (os 12 de 2000 são
  os de 1998/99 sem o Boulgou, rebaixado, e com o USO, promovido; em 2000 a tabela dá "US de la Comoé (Banfora)
  [USCO]"); o "Bongo Sports (Bobo-Dioulasso)" de 1997/98 é o Bobo Sport (não há outro clube com o nome; a copa da mesma
  página: "Bobo Sports (Dioulasso)"); "UFSA" (1997/98) é o USFA digitado errado; "ASFA" sozinho, entre parênteses
  ("AS Forces Armees Ouagadougou (ASFA)", 1990/91), é o USFA (o ASFA-Yennenga é a linha de cima).
- Nomes com a cidade (o mesmo nome já está em outro pacote): AS Douanes de Ouagadougou (há AS Douanes no gab-1, no
  mtn-1 e no nig-1) e AS Police de Ouagadougou (no mli-1 e no nig-1); Étoile Filante de Ouagadougou é o nome oficial (o
  Étoile Filante de Lomé é do Togo).
- Separados (sem nota que os ligue): o Stade Yatenga (até 1996) e o US Yatenga ("Merger between Stade Yatenga and a
  smaller team", 2007/08: clube novo, de 1997/98 em diante); o Espoirs de Sanmatenga (1988/89 e 1989/90) e o Sanmatenga
  FC (o "SFC Kaya" de 1991/92 e de 2004/05 em diante); o Olympic du Nahouri (Pô) e o Majestic SC.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a 1956/57, 1981 e 1982 (sem campeonato), a 2026/27 (em andamento), a Coupe du Faso, a Supercoupe, a Coupe des Leaders, a 2ª e a 3ª divisões e os play-offs de acesso e de rebaixamento com os clubes da 2ª divisão (inclusive os de cota de Ouagadougou e de Bobo-Dioulasso, de 2004/05 a 2009/10).
- **Edições sem jogos** (35): 1960/61, 1962, 1963, 1965, 1966, 1967, 1968, 1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1983, 1984, 1985, 1986, 1987, 1988, 1988/89, 1989/90, 1990/91, 1991/92, 1992/93, 1994, 1995, 1996, 1997, 2010/11.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1960/61 a 1997 pela lista de campeões e pelas poucas páginas da RSSSF: só o campeão em 28 edições; a tabela final em 1989/90, 1990/91 e 1992/93; só os pontos em 1984 (o 5º com mais pontos que o campeão), 1988/89 e 1991/92; 1963/64 só com a ida da final. 1997/98 com 20 jogos e o topo da tabela final; 1998/99 e 2000 com uns 45 jogos sem resultado e a tabela final de 2000 incompleta. Fonte que resolveria: o arquivo da Fédération Burkinabè de Football, o Sidwaya ou L'Observateur Paalga.
- Decisões do Guilherme (23/12, opção A em todas): 1956/57 fora; rótulos pela temporada real da RSSSF; 2019/20 sem campeão, com a tabela da interrupção; os anos só com o campeão sem jogos; 1997/98, 1998/99 e 2000 com o que a RSSSF tem; 2011/12 com os grupos e a Super Division (os grupos entraram com os jogos das tabelas de confrontos, que a pesquisa não tinha visto); USFA = ASFAN = USFAN e ASFA-Yennenga = Jeanne d'Arc. Fora os play-offs com a 2ª divisão e as tabelas por cidade (2007 a 2008/09).
- 2004/05 com uma linha da tabela que não fecha (ASEC Koudougou, 2 gols contra a mais; a tabela não fecha nos gols); 2007/08 com as colunas de duas linhas trocadas (os pontos fecham com os jogos, e a classificação usa os jogos). Os rebaixamentos pela cota de cidade e pelos play-offs estão no SITUACAO_FIXA (o do USFRAN em 2005/06 sai da página de 2007). O ogol de 2025/26 diverge em boa parte do returno; o de 2021/22 e o de 2022/23 trocam o mando ou os clubes em jogos do turno e da última rodada.
- Artilheiros com duas fontes em 7 anos (a RSSSF e a caixa do artigo fr; COD1-009; 2003/04 diverge); autores dos gols só em uns poucos jogos (2007/08 a 2009/10); cartões, nenhum.
- Identidade a conferir: ASFA-Yennenga = Jeanne d'Arc; US Forces Armées = ASFAN = USFAN = AS Forces Armées; Rail Club du Kadiogo = ASRAN (1988/89); Bouloumpoukou FC = BPS; US Comoé = USM Banfora = o "USC Ouagadougou" de 1998/99; Bobo Sport = o "Bongo Sports" de 1997/98; o JCB de 1997/98 é o JC Boulkiende; AS Koupèla = AS Kouritenga; Commune FC = CF Ouagadougou; Majestic SC de Pô = Majestic SC de Saponé; Sanmatenga FC = SFC Kaya (o Espoirs de Sanmatenga separado); Stade Yatenga x US Yatenga (fusão, separados). Nomes com a cidade: AS Douanes de Ouagadougou e AS Police de Ouagadougou.
- Pesquisa de fontes de 25/12/2026 aplicada em 26/12: 2025/26 com o gioscore como 2ª fonte (tabela idêntica, 232 de 235 jogos; o ogol da temporada não é confiável) e a data de US Forces Armées x AS Sonabel (rodada 10) corrigida para 24/11/2025; artilheiros de 2003/04 (Ouédraogo e Kanté, 13) pela decisão do Guilherme. Pista: o gioscore tem de 2016/17 a 2024/25 (conferir em outra rodada); os artilheiros da burkftops.html só têm a RSSSF e não entram (COD1-009). Para a revisão: o "JC Boulkiende" de 1997/98 pode ser o Jeunesse Club de Bobo-Dioulasso; vice de 1997/98 deduzido pela vaga na Copa da CAF. Sem fonte (fica como está): jogos que faltam de 1997/98 a 2000 (páginas que não fecham), a linha do ASEC Koudougou em 2004/05 e as colunas da tabela de 2007/08.

## 10. Arquivos e comandos

Código em `coleta/bfa-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato de Burkina Faso no ogol ("Liga da Burkina Faso") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional de Burkina Faso para data/coleta/bfa-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Burkina Faso, em inglês ("Ligue 1 (Burkina Faso)") e em |
| `clubes_bfa.py` | Identidade dos clubes de Burkina Faso: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional de Burkina Faso (bfa-1): de 1960/61 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional de Burkina Faso, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional de Burkina Faso e grava o pacote em data/coleta/bfa-1/pacote/ e o relatório |
| `ler_rsssf.py` | Lê os jogos de cada edição de Burkina Faso: trechos das páginas da RSSSF (data/coleta/bfa-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol, 2ª fonte da liga de Burkina Faso (copiado de coleta/moz-1/outras_fontes.py). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/bfa-1/wikipedia/en_<temporada>.txt; sem tabela nele, |

- Fontes baixadas: `data/coleta/bfa-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/bfa-1/pacote/`; relatório: `docs/coleta/bfa-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/bfa-1/baixar_ogol.py
python coleta/bfa-1/baixar_rsssf.py
python coleta/bfa-1/baixar_wikipedia.py
python coleta/bfa-1/importar.py
python coleta/bfa-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py bfa-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

