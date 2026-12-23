# Campeonato Bissau-Guineense (`gnb-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/gnb-1/pacote/`, do código `coleta/gnb-1/` e do relatório `docs/coleta/gnb-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 50, de 1974/75 a 2025/26; 2 sem jogos.
- **Jogos:** 6471 (6137 com placar); **gols:** 16225; **gols com autor:** 51 (0%); **cartões:** 0.
- **Clubes:** 41; **artilheiros:** 5 edições com artilheiro (5 linhas, com empates).
- **Classificação final:** 50 edições; **tabelas publicadas guardadas para conferência:** 992 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional da Guiné-Bissau (Campeonato Nacional da 1ª Divisão, I Divisão) de 1974/75 a 2025/26, como a lista de campeões da RSSSF desde a independência: 45 campeões em 50 edições. Ficam sem campeão 1977/78 (anulada), 1995 (cancelada), 2011/12 (anulada depois da 1ª rodada), 2016 e 2019/20 (abandonadas); 1998 só tem o campeão dado pela federação. A era colonial (1960 a 1972), 1999 e 2001 (sem competição) ficam de fora. Até 1997 e de 2006/07 a 2010/11, muitos anos só com parte dos jogos.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Guiné-Bissau (gnb-1): de 1974/75 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (Campeonato Nacional da 1ª Divisão, I
Divisão), como a lista da RSSSF (tablesg/gbischamp.html, "Championships (45; since independence)"): 50 edições, 45 com
campeão. Decisões do Guilherme (23/12, opção A):
- a era colonial (1960 a 1972, os campeonatos provinciais dos Balantas) fica de fora;
- 1977/78 entra sem campeão (anulada em 24/07/1978 pelo Conselho Superior dos Desportos), com a tabela completa; 1978/79
  com o Benfica campeão (as páginas da RSSSF e a Wikipédia fr; a en e a pt trocam os dois anos);
- 2011/12 (anulada depois da 1ª rodada) entra sem campeão, com os 5 jogos e a tabela;
- 1998 (abandonada pela guerra civil; a federação deu o título ao Sporting) entra só com o campeão;
- 1995 (cancelada depois de 17 das 26 rodadas) entra sem campeão, com os jogos e o topo da tabela da interrupção;
- os rótulos são os das páginas da RSSSF (mistos: duas metades, e ano civil em 1993, 1995 a 1998, 2000, 2002 e 2013 a
  2016); 2002 e 2002/03 são edições diferentes;
- 1996: uma edição só, com os 3 grupos (as tabelas oficiais da FFGB) e o playoff do título (sem placares; Mansabá);
- jogos de clubes excluídos: segue a tabela final da RSSSF (os jogos anulados saem da tabela e ficam com nota).
Ficam de fora 1999 e 2001 (sem competição), 2026/27 (em andamento), as copas, a 2ª e a 3ª divisões e os torneios.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (gbis75 ... gbis97, gbis00 ... gbis09, gbis2010 ...
gbis2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão
("Campeonato Nacional da 1ª Divisão", "Campeonato Nacional", "I Divisão"); linha final None: a copa ou outra competição
(FIM_PADRAO). O ogol ("Liga Guiné-Bissau") tem os jogos de 2014/15 em diante (a "2015" da RSSSF): 2ª fonte (data e
placar), casado em outras_fontes.
```

**Edições:** 50, de 1974/75 a 2025/26, como a lista de campeões da RSSSF (`gbischamp.html`, "Championships (45; since independence)"): 45 com campeão. Rótulos como as páginas da RSSSF (mistos: duas metades de 1974/75 a 1991/92, de 2002/03 a 2011/12 e de 2016/17 em diante; ano civil em 1993, de 1995 a 1998, 2000, 2002 e de 2013 a 2016). Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada, com jogos e tabelas; muitos anos só com parte dos jogos); ogol (Liga Guiné-Bissau: os jogos de 2014/15 em diante, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; as tabelas de cinco artigos de temporada, 3ª fonte; os artilheiros com duas fontes).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente, com a cidade; os que mudaram de nome são um só, pelas notas da lista de participantes das páginas. Regras em `coleta/gnb-1/clubes_gnb.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória nos anos antigos). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 20.
- **Edições com alguma tabela divergente** (8; motivo no relatório, na edição): 1977/78, 1979/80, 1981/82, 1982/83, 1985/86, 1987/88, 2000, 2021/22.
- **Edições sem tabela para conferir** (22): 1974/75, 1976/77, 1978/79, 1980/81, 1983/84, 1984/85, 1986/87, 1988/89, 1989/90, 1990/91, 1991/92, 1993, 1993/94, 1995, 1996, 1997, 1998, 2006/07, 2007/08, 2008/09, 2009/10, 2010/11.
- **Edições com menos jogos que o esperado:** 1979/80 (242 de 244).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 6 | 1168 | 93% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 1646 | 97% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 8 | 546 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 739 | 100% | 0% | 100% | 0% | 0% | 0% | 2% | 0.0 |
| 2010s | 10 | 1085 | 99% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1287 | 100% | 0% | 100% | 1% | 1% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1974/75: 13 clubes
- 1975/76: 14 clubes
- 1976/77 a 1979/80: 16 clubes
- 1980/81: 14 clubes
- 1981/82 a 1986/87: 16 clubes
- 1987/88: 10 clubes
- 1988/89: 1 clubes
- 1989/90: 12 clubes
- 1990/91: 2 clubes
- 1991/92: 12 clubes
- 1993: 5 clubes
- 1993/94: 14 clubes
- 1995: 6 clubes
- 1996: 24 clubes
- 1997: 2 clubes
- 1998: 1 clubes
- 2000 a 2002: 10 clubes
- 2002/03 a 2005/06: 12 clubes
- 2006/07: 2 clubes
- 2007/08: 4 clubes
- 2008/09: 1 clubes
- 2009/10: 2 clubes
- 2010/11 a 2014: 10 clubes
- 2015 a 2020/21: 14 clubes
- 2021/22 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1974/75 a 1995: 2
- 1996 a 2025/26: 3

**Nome oficial:**

- 1974/75 a 2008/09: Campeonato Nacional da 1ª Divisão
- 2009/10 a 2025/26: I Divisão

**Formato** (fases na ordem, do edicoes.csv):

- 1974/75: jogos incompletos (só os resultados que a página traz)
- 1975/76: pontos corridos
- 1976/77: jogos incompletos (só os resultados que a página traz)
- 1977/78: temporada não terminada
- 1978/79: jogos incompletos (só os resultados que a página traz)
- 1979/80: pontos corridos
- 1980/81: jogos incompletos (só os resultados que a página traz)
- 1981/82 a 1982/83: pontos corridos
- 1983/84 a 1984/85: jogos incompletos (só os resultados que a página traz)
- 1985/86: pontos corridos
- 1986/87: jogos incompletos (só os resultados que a página traz)
- 1987/88: pontos corridos
- 1988/89 a 1993/94: jogos incompletos (só os resultados que a página traz)
- 1995: temporada não terminada (jogos incompletos (só os resultados que a página traz))
- 1996 a 1997: jogos incompletos (só os resultados que a página traz)
- 1998: sem jogos (só o campeão)
- 2000 a 2005/06: pontos corridos
- 2006/07 a 2008/09: jogos incompletos (só os resultados que a página traz)
- 2009/10: sem jogos (só o campeão e o vice)
- 2010/11: jogos incompletos (só os resultados que a página traz)
- 2011/12: temporada não terminada
- 2013 a 2015: pontos corridos
- 2016: temporada não terminada
- 2016/17 a 2018/19: pontos corridos
- 2019/20: temporada não terminada
- 2020/21: 2 grupos + mata-mata
- 2021/22 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1986/87: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2020/21: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 46 edições
- lista de campeões da RSSSF: 4 edições

**Observações das edições:**

- 1974/75: a página traz 98 dos 156 jogos; a classificação é a tabela final da página
- 1976/77: a página traz parte dos jogos (rodadas com "-" no lugar do placar); a classificação é a tabela final
- 1977/78: anulada em 24/07/1978 pelo Conselho Superior dos Desportos (a lista da RSSSF: "not awarded due to conflict between Benfica and FFGB"); a tabela é a da anulação ("Superior Sports Council, in the meeting of Jul 24 decided annul the championship"), com o Benfica de Bissau em 1º no desempate com a UDIB
- 1978/79: a página traz parte dos jogos; a classificação é a tabela final
- 1980/81: a página traz parte dos jogos; a classificação é a tabela final
- 1983/84: a página traz parte dos jogos; a classificação é a tabela final
- 1984/85: a página traz parte dos jogos; a classificação é a tabela final
- 1986/87: dois grupos de 8 (as tabelas finais dos grupos) e a final entre os vencedores (Sporting de Bafatá 3-2 Benfica de Bissau, na prorrogação); a página traz parte dos jogos dos grupos
- 1988/89: a página só traz parte dos jogos e o campeão (Benfica de Bissau); a última tabela completa é a da 20ª rodada (só os pontos); o FC Tombali, o FC Quínara e o Atlético de Bissorã foram desclassificados ("did not accept rules of the Guinea Bissau Federation") e caíram com o Estrela Negra de Bolama
- 1989/90: a página traz parte dos jogos; a classificação é a tabela final
- 1990/91: a página só traz duas rodadas (a 19ª e a 22ª) e os dois primeiros da tabela final (Sporting da Guiné-Bissau e Benfica de Bissau), sem os gols
- 1991/92: a página traz parte dos jogos; a classificação é a tabela final da página, só com jogos e pontos
- 1993: a página traz parte dos jogos e, da tabela final, só os três primeiros (Portos de Bissau, Sporting da Guiné-Bissau e Desportivo de Gabú), o 16º (Atlético de Bissorã) e o FC Tombali, desclassificado depois de dois W.O.; o Quínara, promovido, não jogou
- 1993/94: a página traz parte dos jogos; a classificação é a tabela final; o Ajuda Sport Clube foi desclassificado em 08/05/1994 ("did not show for 2 championship games and 1 cup game")
- 1995: cancelada pela FFGB em 20/05/1995 depois de 17 das 26 rodadas, por falta de dinheiro e pela briga entre o Benfica e a federação ("not awarded"); a página traz parte dos jogos de 17 rodadas, a tabela completa depois da 6ª rodada e só os seis primeiros depois da 17ª (a classificação da interrupção, decisão do Guilherme)
- 1996: os 24 clubes da federação em três grupos de 8 (as tabelas oficiais da FFGB de 23/05, com alguns jogos não disputados) e o playoff do título entre os vencedores, sem placares na página ("Mansabá won championship. Benfica was 2nd and Mavegro was 3rd")
- 1997: a página só traz as duas primeiras rodadas, a tabela depois delas e o campeão (Sporting da Guiné-Bissau) e o vice (Portos de Bissau)
- 1998: o campeonato foi abandonado pela guerra civil, e a federação deu o título ao Sporting ("the 1998 competition was abandoned due to civil war; the FA awarded the championship to Sporting"); a RSSSF não tem página da temporada
- 2006/07: a página traz parte dos jogos e, da tabela final, só os dois primeiros, com os pontos
- 2007/08: a página só traz a 1ª rodada e dois jogos da 22ª, e os quatro primeiros da tabela final, com os pontos
- 2008/09: a página só traz dois jogos e o campeão (Os Balantas de Mansôa, 36 pontos em 18 jogos); a última tabela completa é a da 14ª rodada
- 2009/10: a página só traz o campeão (Benfica de Bissau), o vice (FC Canchungo) e os rebaixados
- 2010/11: a página traz poucos placares (a maioria das rodadas com "-"); a classificação é a tabela final, só com jogos e pontos; o FC Canchungo foi desclassificado ("Canchungo abd at 72'; Canchungo disqualified") e os jogos dele saíram da tabela
- 2011/12: anulada depois da 1ª rodada ("Championship annulled"; a lista da RSSSF: "no competition due to financial problems")
- 2014: o play-off de acesso (a UDIB e o Mavegro, 9º e 10º, contra o Desportivo de Mansabá e os Tigres de Fronteira, da 2ª divisão) fica de fora: a UDIB ficou e o Mavegro caiu ("Tigres promoted, Mavegro relegated"); cinco jogos não foram disputados (17 jogos por clube)
- 2016: abandonada depois de 7 rodadas: suspensa e cancelada em 06/05/2016 por falta de dinheiro (a lista da RSSSF: "abandoned")
- 2019/20: suspensa em 19/03/2020 depois de 13 das 26 rodadas e abandonada pela Covid-19 (a lista da RSSSF: "abandoned")

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Benfica de Bissau: 15
- Sporting da Guiné-Bissau: 14
- Os Balantas de Mansôa: 4
- UDIB: 4
- Sporting de Bafatá: 2
- FC Canchungo: 2
- Portos de Bissau: 1
- ADR Mansabá: 1
- Atlético de Bissorã: 1
- Nuno Tristão de Bula: 1
- Sem campeão: 1977/78, 1995, 2011/12, 2016, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1974/75 | Os Balantas de Mansôa | UDIB |
| 1975/76 | UDIB | Sporting da Guiné-Bissau |
| 1976/77 | Benfica de Bissau | UDIB |
| 1977/78 | — | — |
| 1978/79 | Benfica de Bissau | Sporting da Guiné-Bissau |
| 1979/80 | Benfica de Bissau | UDIB |
| 1980/81 | Benfica de Bissau | UDIB |
| 1981/82 | Benfica de Bissau | UDIB |
| 1982/83 | Sporting da Guiné-Bissau | Benfica de Bissau |
| 1983/84 | Sporting da Guiné-Bissau | UDIB |
| 1984/85 | UDIB | Sporting da Guiné-Bissau |
| 1985/86 | Sporting da Guiné-Bissau | Benfica de Bissau |
| 1986/87 | Sporting de Bafatá | Benfica de Bissau |
| 1987/88 | Benfica de Bissau | UDIB |
| 1988/89 | Benfica de Bissau | — |
| 1989/90 | Benfica de Bissau | Sporting da Guiné-Bissau |
| 1990/91 | Sporting da Guiné-Bissau | Benfica de Bissau |
| 1991/92 | Sporting da Guiné-Bissau | UDIB |
| 1993 | Portos de Bissau | Sporting da Guiné-Bissau |
| 1993/94 | Sporting da Guiné-Bissau | Portos de Bissau |
| 1995 | — | — |
| 1996 | ADR Mansabá | Benfica de Bissau |
| 1997 | Sporting da Guiné-Bissau | Portos de Bissau |
| 1998 | Sporting da Guiné-Bissau | — |
| 2000 | Sporting da Guiné-Bissau | Benfica de Bissau |
| 2002 | Sporting da Guiné-Bissau | Portos de Bissau |
| 2002/03 | UDIB | Sporting da Guiné-Bissau |
| 2003/04 | Sporting da Guiné-Bissau | Benfica de Bissau |
| 2004/05 | Sporting da Guiné-Bissau | Atlético de Bissorã |
| 2005/06 | Os Balantas de Mansôa | Mavegro FC |
| 2006/07 | Sporting da Guiné-Bissau | Os Balantas de Mansôa |
| 2007/08 | Sporting de Bafatá | Mavegro FC |
| 2008/09 | Os Balantas de Mansôa | — |
| 2009/10 | Benfica de Bissau | FC Canchungo |
| 2010/11 | Atlético de Bissorã | Os Balantas de Mansôa |
| 2011/12 | — | — |
| 2013 | Os Balantas de Mansôa | Sporting da Guiné-Bissau |
| 2014 | Nuno Tristão de Bula | Benfica de Bissau |
| 2015 | Benfica de Bissau | Sporting da Guiné-Bissau |
| 2016 | — | — |
| 2016/17 | Benfica de Bissau | Nuno Tristão de Bula |
| 2017/18 | Benfica de Bissau | UDIB |
| 2018/19 | UDIB | Nuno Tristão de Bula |
| 2019/20 | — | — |
| 2020/21 | Sporting da Guiné-Bissau | Benfica de Bissau |
| 2021/22 | Benfica de Bissau | Sporting da Guiné-Bissau |
| 2022/23 | FC Canchungo | Benfica de Bissau |
| 2023/24 | Benfica de Bissau | FC Canchungo |
| 2024/25 | Benfica de Bissau | UDIB |
| 2025/26 | FC Canchungo | Portos de Bissau |

**Rebaixados marcados na classificação:** 73 em 27 edições (só onde a tabela publicada marca a queda); quem mais caiu: Atlético de Bissorã (6), FC Canchungo (5), Nuno Tristão de Bula (5), Sporting de Bafatá (4), FC Quínara (4).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/gnb-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 13)

- **1976/77 · gbis77:370:** [wo_m] abandonado com 2-2 aos 45' pelo Buba e dado ao Ténis Clube ("2-2 45' abd Buba; awarded"), sem placar dado na página
- **1979/80 · gbis80:360:** [wo_v] vitória dada ao Benfica de Bissau ("0-0 (?) awarded to Benfica Bissau"), sem placar dado na página
- **1979/80 · gbis80:390:** [anulado] abandonado aos 88' e o resultado revogado ("result stood; later revoked"); vale a repetição de 11/06 (1-0)
- **1979/80 · gbis80:398:** [descartado] a página escreve duas vezes o mesmo jogo na 24ª rodada ("EN Bissau 0-1 Desp. Gabú", linhas 393 e 398): fica um
- **1986/87 · gbis87:328:** [gm = 3, gv = 2] final decidida na prorrogação: 1-1 nos 90 minutos e 3-2 no fim ("[3-2 aet]"); fica o placar final
- **2000 · gbis00:109:** [oficial = (0, 3)] não jogado e dado ao Desportivo de Farim por 3-0 ("3-0; Awarded to Farim"); a tabela conta a vitória
- **2000 · gbis00:149:** [oficial = (3, 0)] dado ao Mavegro por 3-0 (jogador irregular do Mansabá; em campo, 1-2); a tabela conta a vitória do Mavegro
- **2003/04 · gbis04:38:** [vale o placar de campo] a nota "annulled after exclusion" na coluna da direita é a continuação da do jogo de cima (UDIB x Sporting, dado ao Sporting e anulado), não deste; o jogo valeu (a tabela final o conta)
- **2003/04 · gbis04:53:** [vale o placar de campo] a nota "annulled after exclusion" na coluna da direita é a continuação da do jogo de cima (UDIB x Benfica, dado ao Benfica e anulado), não deste; o jogo valeu (a tabela final o conta)
- **2003/04 · gbis04:176:** [vale o placar de campo] a nota "annulled after exclusion" na coluna da direita é a continuação da do jogo de cima (Estrela Negra de Bolama x Bijagós, dado ao Estrela Negra e anulado), não deste; o jogo valeu (a tabela final o conta)
- **2005/06 · gbis06:144:** [oficial = (3, 0)] não jogado e dado ao Estrela Negra de Bolama por 3-0 (o Flamengo não apareceu); a tabela conta a vitória
- **2005/06 · gbis06:221:** [oficial = None] a vitória dada ao Mavegro (0-3) foi revogada ("later revoked"): vale o 0-0 de campo, como na tabela
- **2008/09 · gbis09:35:** [oficial = (3, 0)] abandonado aos 60' e dado aos Balantas por 3-0 (o FC Canchungo ainda perdeu 3 pontos)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 9)

- **1977/78 · gbis78:359:** tabela do meio do campeonato (20 a 23 jogos por clube): não é a final
- **1979/80 · gbis80:429:** tabela de 18/05 (26 jogos por clube, de 30): não é a final
- **1985/86 · gbis86:395:** tabela do meio do campeonato (16 a 19 jogos por clube): não é a final
- **1985/86 · gbis86:542:** tabela do meio do campeonato (21 a 26 jogos por clube): não é a final
- **1987/88 · gbis88:198:** tabela do meio do campeonato (12 e 13 jogos por clube, de 18): não é a final
- **1986/87 · gbis87:151:** tabela do grupo A depois da 7ª rodada: não é a final
- **1986/87 · gbis87:163:** tabela do grupo B depois da 7ª rodada: não é a final
- **1986/87 · gbis87:244:** tabela do grupo A depois da 12ª rodada: não é a final
- **1986/87 · gbis87:256:** tabela do grupo B depois da 12ª rodada: não é a final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 15)

- **1977/78:** Campeão: a lista da RSSSF ("1978 - not awarded") e a página da temporada (a anulação de 24/07) deixam a 1977/78 sem campeão; a Wikipédia en e a pt dão o "1978" ao Benfica e o "1979" como "title not given", o contrário da RSSSF (decisão do Guilherme, opção A: fica a RSSSF, com a Wikipédia fr).
- **1977/78:** Divergências que ficam (sem terceira fonte): a página dá só o vencedor em 15 jogos ("bt", "lt") e só o empate em 4 ("drw"), sem os gols; daí vêm as diferenças de gols de todas as linhas (68 gols a menos na soma dos jogos). Vitórias, empates e derrotas fecham, menos no Estrela Negra de Bissau e nos Balantas: a tabela tem uma vitória do Estrela Negra onde a página tem empate (o 2-2 de 20/05 entre os dois fecha com a tabela se tiver sido vitória do Estrela Negra).
- **1978/79:** Campeão: o Benfica de Bissau, como a lista e a página da RSSSF ("champions" na tabela final) e a Wikipédia fr; a Wikipédia en e a pt dão esta temporada como "title not given" (trocam 1978 e 1979).
- **1979/80:** Divergências que ficam (sem terceira fonte): faltam na página dois jogos que a tabela conta (Os Balantas de Mansôa x Ajuda Sport Clube, abandonado aos 70', e FC Quínara x FC Tombali, sem árbitros: "-" no lugar do placar); o Sporting de Bafatá x Benfica de Bissau foi dado ao Benfica sem placar; o resto são diferenças de gols, e o Mavegro tem na tabela uma derrota a mais e uma vitória a menos (com 6 gols de diferença) que os jogos da página.
- **1981/82:** A tabela conta 0-3 contra os dois clubes no jogo dado como derrota aos dois (Atlético de Bissorã x FC Quínara, "0-3 awarded; both teams dns"); o pacote o guarda sem placar (resultado especial "awd"), e por isso cada um dos dois fica com 3 gols contra a menos na soma dos jogos.
- **1981/82:** Divergências que ficam (sem terceira fonte): as outras linhas só diferem nos gols, de 1 a 3 por clube, com vitórias, empates e derrotas iguais; a soma dos gols pró e contra da tabela não fecha com a dos jogos em nenhum placar só.
- **1982/83:** A tabela conta 0-3 contra os dois clubes no jogo dado como derrota aos dois (Desportivo de Gabú x FC Tombali, "0-3 awarded; both teams dns"); o pacote o guarda sem placar (resultado especial "awd"), e por isso cada um dos dois fica com 3 gols contra a menos na soma dos jogos.
- **1985/86:** A tabela conta 0-3 contra os dois clubes no jogo dado como derrota aos dois (FC Canchungo x Estrela Negra de Bolama, "0-3 awarded; both teams dns", e FC Tombali x Desportivo de Farim, "0-3 awarded to both"); o pacote o guarda sem placar (resultado especial "awd"), e por isso cada um dos dois fica com 3 gols contra a menos na soma dos jogos.
- **1985/86:** A tabela dá 3 gols pró a mais ao Nuno Tristão de Bula (44, os jogos somam 41) sem gols contra a mais em outro clube: a soma dos gols pró da tabela passa a dos gols contra (erro da tabela; os "prováveis jogos da diferença" acima não se confirmam).
- **1987/88:** Divergências que ficam (sem terceira fonte): a página dá só o vencedor em 32 jogos ("bt", "lt") e só o empate em 5 ("drw"), sem os gols ("Table (w/o some goals)"); vitórias, empates e derrotas de todos os clubes fecham com a tabela, e só os gols ficam diferentes.
- **2000:** A tabela ("w/o goals round 16") dá 28 gols pró ao Sporting da Guiné-Bissau, e os jogos somam 26; a soma dos gols pró da tabela (216) passa a dos gols contra (214): erro da tabela, ou gols dos jogos sem placar (a página dá só o vencedor em 4 jogos e só o empate em 1).
- **2015:** O ogol tem cinco jogos da 26ª rodada (02/08/2015, todos 0-0: FC Cuntum x Tigres de Fronteira, Lagartos de Bambadinca x UDIB, Portos de Bissau x Sporting de Bafatá, FC Canchungo x Estrela Negra de Bolama e Bijagós FC x Estrela Negra de Bissau) que a RSSSF dá como não disputados ("-" no lugar do placar; a tabela final dá 25 jogos a esses clubes): ficam de fora. O ogol põe às vezes a data prevista da rodada, semanas antes da data da RSSSF ("data diferente no ogol"): fica a da RSSSF.
- **2020/21:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Portos de Bissau x Sporting da Guiné-Bissau, 09/04/2021); fica o mando da RSSSF.
- **2021/22:** A tabela conta 0-3 contra os dois clubes no jogo dado como derrota aos dois (Os Balantas de Mansôa x Massaf SC de Cacine, "awarded 0-3 against both"); o pacote o guarda sem placar (resultado especial "awd"), e por isso cada um dos dois fica com 3 gols contra a menos na soma dos jogos.
- **2025/26:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 3 jogos (Portos de Bissau x Sporting da Guiné-Bissau, Massaf SC de Cacine x Desportivo de Gabú e FC Cuntum x FC Canchungo); fica o mando da RSSSF.

### Identidade dos clubes

Regras em `coleta/gnb-1/clubes_gnb.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Guiné-Bissau: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente, com a cidade ("Benfica de Bissau", "Sporting de
  Bafatá", "Os Balantas de Mansôa"); os nomes genéricos levam a cidade mesmo sem colisão hoje com outro país.
- Os que mudaram de nome são um só, pelas notas da lista de participantes das páginas da RSSSF:
  Sporting da Guiné-Bissau = Sporting Clube de Bissau ("later renamed Sporting Clube da Guiné-Bissau"); Mavegro FC =
  Ténis Clube de Bissau ("On Dec 13, 1994 renamed Mavegro Futebol Clube"; nas divisões de baixo, de 2021/22 em diante,
  joga como "Fidjus di Bideras - Ténis Clube de Bissau"); Nuno Tristão de Bula = Bula FC ("On 18/12/2007 Bula Futebol
  Clube renamed Nuno Tristão FC which was its original name"); Estrela Negra de Bolama = Bombeiros Voluntários de Bolama
  ("later renamed Club de Regatas de Estrela Negra de Bolama"); Estrela Negra de Bissau = FARP ("FARP ... later renamed
  Grupo Desportivo, Recreativo e Cultural Estrela Negra de Bissau"); FC Quínara = FC Buba ("older name Futebol Clube de
  Buba"); Desportivo de Gabú = CDR Gabú (Clube Desportivo e Recreativo de Gabú); FC Cuntum = Cavalos Brancos de Cuntum
  ("Futebol Clube Cavalos Brancos de Cuntum"); Tigres de Fronteira = Tigres de São Domingos ("Tigres de Fronteira, São
  Domingos"); Bijagós FC = Tubarões de Bubaque ("Bijagós Futebol Clube [aka Tubarões]", Bubaque); Os Arados de Nhacra =
  Desportivo Arados de Nhacra.
- Separados (sem nota que os ligue): o Ingoré de 1995 a 1997 e a Académica de Ingoré (2011/12 a 2013); os Tubarões de
  Canhabaque e os de Darsalame (das divisões de baixo) e o Bijagós FC de Bubaque.
- Nomes curtos das páginas antigas (1990/91 a 1997, 2002 e 2010/11): "Sporting" é o Sporting de Bissau (o de Bafatá é
  "Sp. Bafatá" ou "Bafatá"); "Benfica" o de Bissau; "Estrela Negra" sozinho, o de Bissau; "Atlético" e "Bissorã", o
  Atlético de Bissorã; "Porto" é o Portos de Bissau.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial, 1999 e 2001 (sem competição), 2026/27 (em andamento), a Taça Nacional, a Supertaça, a 2ª e a 3ª divisões, os campeonatos provinciais e os torneios.
- **Edições sem jogos** (2): 1998, 2009/10.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1974/75 a 1997 e 2006/07 a 2010/11 pela página de cada temporada da RSSSF, muitos anos só com parte dos jogos (20 edições com "jogos incompletos"). Classificação incompleta da página em 1990/91, 1991/92, 1993, 1995, 2006/07, 2007/08, 2008/09 e 2010/11. Só o campeão em 1988/89 e 1998; campeão e vice em 1997 e 2009/10. 1996 tem os três grupos e o playoff do título, sem placares. Fonte que resolveria: o arquivo da Federação de Futebol da Guiné-Bissau (FFGB) ou o jornal Nô Pintcha.
- Decisões do Guilherme (23/12, opção A em todas): a era colonial (1960 a 1972) fica fora. 1977/78 fica sem campeão (anulada) e 1978/79 com o Benfica (a Wikipédia en e a pt trocam os dois anos). 2011/12 entra sem campeão, com os 5 jogos; 1998 só com o campeão; 1995 com o topo da tabela da interrupção; 1996 numa edição só. Os jogos dos clubes excluídos (1993/94, 2003/04, 2010/11) saem da tabela. Fora também o play-off de acesso de 2014.
- Jogos sem os gols: 121 só com o vencedor ("bt", "lt") e 33 empates sem placar ("drw"). Por causa deles, as tabelas de 1977/78 e 1987/88 só fecham em vitórias, empates e derrotas. Em 1979/80 faltam dois jogos que a página não traz. 1981/82, 1985/86 e 2000 têm diferenças pequenas de gols, sem terceira fonte. As 5 derrotas dadas aos dois clubes entram sem placar, e as tabelas contam 0-3 para cada um.
- O ogol só tem os jogos de 2014/15, de 2016/17 a 2018/19, de 2020/21 a 2022/23 e de 2025/26 (2019/20, 2023/24 e 2024/25 sem jogos). Quase não há autores de gol (51) e não há nenhum cartão. Artilheiros só em 5 anos (os de duas fontes, RSSSF e Wikipédia en).

## 10. Arquivos e comandos

Código em `coleta/gnb-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato da Guiné-Bissau no ogol ("Liga Guiné-Bissau") para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da Guiné-Bissau para data/coleta/gnb-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Guiné-Bissau, em inglês e em português ("Campeonato |
| `clubes_gnb.py` | Identidade dos clubes da Guiné-Bissau: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional da Guiné-Bissau (gnb-1): de 1974/75 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional da Guiné-Bissau, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da Guiné-Bissau e grava o pacote em data/coleta/gnb-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato da Guiné-Bissau: trechos das páginas da RSSSF (data/coleta/gnb-1/rsssf/) com |
| `outras_fontes.py` | Casa os jogos da RSSSF do campeonato da Guiné-Bissau com o ogol (o mesmo casamento das outras ligas da África). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Wikipédia do campeonato da Guiné-Bissau (data/coleta/gnb-1/wikipedia/): a lista de campeões do artigo da liga em |

- Fontes baixadas: `data/coleta/gnb-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-gnb-1/`.
- Pacote: `data/coleta/gnb-1/pacote/`; relatório: `docs/coleta/gnb-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/gnb-1/baixar_ogol.py
python coleta/gnb-1/baixar_rsssf.py
python coleta/gnb-1/baixar_wikipedia.py
python coleta/gnb-1/importar.py
python coleta/gnb-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py gnb-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

