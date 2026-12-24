# Campeonato Sul-Sudanês (`ssd-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/ssd-1/pacote/`, do código `coleta/ssd-1/` e do relatório `docs/coleta/ssd-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 10, de 2013 a 2025/26; 0 sem jogos.
- **Jogos:** 493 (487 com placar); **gols:** 1681; **gols com autor:** 7 (0%); **cartões:** 0.
- **Clubes:** 49; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 10 edições; **tabelas publicadas guardadas para conferência:** 91 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional do Sudão do Sul de 2013 a 2025/26, como a lista de campeões da RSSSF: 10 campeões. Até 2024, a fase nacional entre os campeões regionais (sem as ligas regionais); de 2025 em diante, a South Sudan Premier League. O torneio não oficial de 2011/12 e os anos sem campeonato nacional (2012, 2016, 2020 a 2022) ficam de fora. Em 2013, 2014 e 2015, só parte dos jogos (em 2015, só a final).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato do Sudão do Sul (ssd-1): de 2013 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (9/7/2011), como a lista da RSSSF
(tablesz/zsoedhonours.html, "Number of Titles (10)"): 10 edições, todas com campeão. Até 2024, a fase nacional entre os
campeões regionais ("Championship Tournament" em 2013, "Premier League" em 2014 e 2015, "Champions League" de 2017 a 2019,
"South Sudan National League" em 2023 e 2024); de 2025 em diante, a South Sudan Premier League (14 clubes em pontos
corridos), e a National League vira a 2ª divisão.
Decisões do Guilherme (24/12, opção A em todas):
- o torneio de 2011/12 (Al-Salam, Wau), "unofficial" para a RSSSF, fica de fora;
- 2020 (Champions League cancelada pela Covid-19 antes da fase nacional, sem jogo) fica de fora, como 2016 (cancelada
  antes de começar) e 2012, 2021 e 2022 (sem campeonato nacional); a 2026/27 está em andamento;
- de 2013 a 2024 entra só a fase nacional; as ligas regionais (Juba, Wau, Torit...) ficam de fora (como na cpv-1);
- 2024 entra com o El-Merriekh (Bentiu) campeão e os 24 jogos (a Wikipédia en diz "not held");
- a Premier League de dezembro de 2024 a maio de 2025 tem o rótulo "2025" (RSSSF), e a seguinte "2025/26";
- 2013, 2014 e 2015 entram com o campeão e os jogos que houver ("jogos incompletos");
- o jogo extra de 19/10/2018 (Merikh 3-0 Al-Gadesia, depois do grupo A-A) fica de fora (explicacoes.CORRIGE);
- os clubes de Abyei (área disputada com o Sudão) ficam com o país SSD.

Temporadas: ano civil de 2013 a 2025 (a de 2025 foi de 23/12/2024 a 31/05/2025: ano_inicio 2024, como a "1996" da
sle-1); 2025/26 em duas metades.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (zsoed2013 ... zsoed2026; o número é o ano em que a
temporada termina: zsoed2023 = "South Sudan 2022/23", com a National League de maio de 2023). trechos: [(página, linha
inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão (ler_rsssf.secao); linha final None: a copa
ou outra competição (ler_rsssf.FIM_SEMPRE). O ogol ("Campeonato Sudão do Sul") tem os jogos de 2017, 2019 e 2023 e as
finais de 2015 e 2018: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 10, de 2013 a 2025/26, como a lista de campeões da RSSSF (`zsoedhonours.html`, "Number of Titles (10)"): todas com campeão. Temporadas: ano civil de 2013 a 2025 (a de 2025 foi de dezembro de 2024 a maio de 2025) e 2025/26 em duas metades. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões e vices; as páginas de temporada: de 2013 a 2015 só parte dos jogos, de 2017 em diante o torneio inteiro); ogol (Campeonato Sudão do Sul: os jogos de 2017, 2019 e 2023 e as finais de 2015 e 2018, para conferir data e placar); Wikipédia (a lista de campeões do artigo fr, 2ª fonte do campeão; as do en e do pt; a tabela do artigo en de 2024-25, 3ª fonte).

**Clubes:** o nome da lista de campeões da RSSSF ou o mais usado pelas páginas, com a cidade quando o nome se repete; as grafias de cada clube são uma só (Salam/Salaam, Merikh/Merriekh, Malakia/Al-Malakia). Regras em `coleta/ssd-1/clubes_ssd.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); com grupos e fase final, o triangular final dá as primeiras posições e os outros vêm pela posição no grupo. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; jogo sem resultado na página (" - ") e a folga ("bye") ficam de fora.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 7.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (3): 2013, 2014, 2015.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 2010s | 6 | 85 | 100% | 0% | 27% | 0% | 0% | 0% | 3% | 0.0 |
| 2020s | 4 | 408 | 100% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 2013 a 2014: 10 clubes
- 2015: 2 clubes
- 2017 a 2018: 10 clubes
- 2019: 12 clubes
- 2023: 10 clubes
- 2024: 12 clubes
- 2025 a 2025/26: 14 clubes

**Pontos por vitória:**

- 2013 a 2025/26: 3

**Nome oficial:**

- 2013: Championship Tournament
- 2014 a 2015: Premier League
- 2017 a 2019: Champions League
- 2023 a 2024: South Sudan National League
- 2025 a 2025/26: South Sudan Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 2013 a 2015: jogos incompletos (só os resultados que a página traz)
- 2017: 2 grupos + mata-mata
- 2018: 3 grupos + desempate + mata-mata
- 2019 a 2024: 3 grupos + fase final
- 2025 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2014: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2017: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2018: Primeira fase (grupos, 3 grupos); Desempate do grupo A2 (mata_mata, jogo_unico); Final do grupo A (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2023: Primeira fase (grupos, 3 grupos); Fase final (liga)
- 2024: Primeira fase (grupos, 3 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 7 edições
- calculada com os jogos que a página traz: 3 edições

**Observações das edições:**

- 2013: torneio de novembro em Juba e Wau entre campeões das províncias ("reportedly 11 participants"; a página conhece 10); a página só traz 9 jogos, 6 com placar, e as notas "Olympic FC (Bentiu) qualified for next round" e "Atlabara FC (Juba) won tournament", sem tabela nem final; o "South Sudan Tournament 2013" de agosto e setembro (a vaga na Copa das Confederações) fica de fora
- 2014: 10 clubes em 2 zonas (Juba e Wau) e a fase final de 4 em Wau; a página traz 19 jogos com placar, 3 só com o vencedor ("bt") e 4 sem resultado, sem tabela
- 2015: 12 clubes em 2 zonas, em mata-mata de 19 a 31/12; a página só traz o placar da final (Atlabara 3-1 Al-Ghazala); as rodadas anteriores vêm sem resultado
- 2018: 10 campeões regionais: o grupo A (em Juba) partido em dois grupos de três, com um desempate no A-B e a final do grupo A; o grupo B em Rumbek; a final em Juba. A final (Merikh 1-1 Hilal, 5-6 nos pênaltis) foi dada ao Merikh por 2-0 em 24/10 (jogador sem registro), e o resultado de campo voltou a valer em 30/10
- 2019: 14 inscritos (12 jogaram: o Olympic de Bentiu não entrou e o Villa United de Yambio não chegou a Juba), 3 grupos e o triangular final em Wau
- 2023: 13 campeões regionais inscritos (10 jogaram), 3 grupos e o triangular final em Juba, em maio de 2023 (página zsoed2023, "South Sudan 2022/23")
- 2024: 12 campeões regionais, 3 grupos e o triangular final em Wau, em maio de 2024; os três primeiros de cada grupo (e o Nile City, melhor 4º) foram para a Premier League de 2025
- 2025: a primeira South Sudan Premier League, de 23/12/2024 a 31/05/2025, toda em Juba (página zsoed2025, "South Sudan 2024/25"); rótulo "2025" como na RSSSF (a Wikipédia en diz "2024–25")
- 2025/26: 14 clubes, de 14/09/2025 a 17/05/2026, todos os jogos em Juba

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Atlabara: 3
- El-Merriekh de Bentiu: 2
- Al-Malakia de Juba: 1
- Al-Salam de Wau: 1
- Al-Hilal de Wau: 1
- Salaam de Bor: 1
- Jamus: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 2013 | Atlabara | — |
| 2014 | Al-Malakia de Juba | — |
| 2015 | Atlabara | Al-Ghazala |
| 2017 | Al-Salam de Wau | Kator |
| 2018 | Al-Hilal de Wau | Al-Merikh de Juba |
| 2019 | Atlabara | Al-Hilal de Wau |
| 2023 | Salaam de Bor | El-Merriekh de Bentiu |
| 2024 | El-Merriekh de Bentiu | Al-Malakia de Juba |
| 2025 | Jamus | Kator |
| 2025/26 | El-Merriekh de Bentiu | Jamus |

**Rebaixados marcados na classificação:** 4 em 2 edições (só onde a tabela publicada marca a queda); quem mais caiu: Young Stars de Torit (1), Nile City (1), Bentiu City (1), Lion Hunters (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/ssd-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **zsoed2026 · 63:** «awd Kator» → «3-5 Kator»: o placar de campo ("originally 3-5") no lugar do "awd"; o 2-0 dado ao Bentiu City (o Kator escalou 6 estrangeiros) fica na nota
- **zsoed2026 · 222:** «ann Kator» → «1-2 Kator»: o placar de campo ("original score 1-2") no lugar do "ann" (o jogo foi anulado e jogado de novo em 16/5)
- **zsoed2017 · 124:** «Salah Abubakhar (pen) 1-1, Sammy Abuhrajfai 73; Alex Lomoro 0-1; half-time 1-1» → «Salah Abubakhar (pen), Sammy Abuhrajfai 73; Alex Lomoro»: o placar parcial depois de cada autor ("1-1", "0-1") e o "half-time 1-1" impediam a leitura dos autores (o Kator abriu o placar com Alex Lomoro, e o Al-Salam empatou de pênalti antes do intervalo)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 3)

- **2018 · zsoed2018:61:** [descartado] jogo extra de 19/10 depois do grupo A1 (Merikh 3-0 Al-Gadesia), que a RSSSF não sabe se foi oficial ou treino: fica de fora (decisão do Guilherme, 24/12); a tabela do grupo não o conta
- **2025/26 · zsoed2026:222:** [anulado, sem_oficial = True] jogo de 23/01 dado 2-0 ao Atlabara em 25/02, decisão anulada em 14/05 e jogo repetido em 16/05 ("award annulled May 14; replayed May 16"): vale a repetição
- **2025/26 · zsoed2026:224:** [vale o placar de campo] o "annulled May 14; replayed May 16" à direita da linha é o fim da nota do jogo de cima (Atlabara x Kator): este jogo vale

### Divergências entre fontes já explicadas (`EXPLICACOES`, 15)

- **2013:** O ogol tem a edição como "2012/13" (vencedor Atlabara), sem jogos.
- **2014:** O ogol tem a edição como "2013/14" (vencedor Al-Malakia), sem jogos.
- **2015:** Final Atlabara x Al-Ghazala: a RSSSF dá 3-1, na página (com os autores: Peter Osman 2 e Khamis; Natalie Michael) e na lista de campeões; o ogol e o texto do artigo da Wikipédia fr ("en remportant la finale du championnat 1-0 contre le Al Ghazala FC") dão 1-0. Fica a RSSSF (sem terceira fonte).
- **2017:** Final (26/11): a ordem dos gols da página é Alex Lomoro (0-1), Salah Abubakhar de pênalti (1-1, antes do intervalo) e Sammy Abuhrajfai aos 73' (2-1); os placares parciais saíram da linha dos autores (CONSERTA_TEXTO).
- **2017:** Kuch x Tahrir de Yambio (16/11): a página dá 1-3 e anota "also reported 1-2"; a tabela do grupo A fecha com o 1-3, que fica.
- **2017:** O ogol chama o Al-Merikh de Abyei de "Abyei City", com o código do Abyei City de 2019; a RSSSF dá "Merikh FC (Abyeil)", e os dois ficam separados (sem nota da RSSSF que os ligue).
- **2018:** Final Al-Merikh de Juba x Al-Hilal de Wau (23/10): 1-1 e 5-6 nos pênaltis na RSSSF (e 6-5 na lista de campeões, do lado do Al-Hilal); o ogol dá 6-7 nos pênaltis. Fica a RSSSF.
- **2018:** Os grupos "A-A" e "A-B" da página viram A1 e A2 (o leitor comum só aceita grupo de uma ou duas letras); o desempate do A2 (Young Stars de Torit 4-2 Lizira Super Star, empatados em tudo) e a final do grupo A (Al-Merikh de Juba 2-2 Young Stars, 4-1 nos pênaltis) são fases à parte.
- **2018:** A tabela do grupo A1 é a da página ("Table (missing result Oct 17)": Nile City x Al-Gadesia não tem resultado); a do grupo B não tem os gols de Salam de Kuajok x Zalan ("lt", 16/10).
- **2019:** O ogol tem Tiger de Kuajok 0-0 Aweil United em 30/05, que a RSSSF dá sem resultado (" - "); a tabela do grupo B da RSSSF não conta o jogo (Tiger e Aweil United com 3 jogos), e ele fica de fora (o ogol põe 0-0 em jogos sem resultado, como na com-1).
- **2019:** O ogol chama o Aweil United de "Aweil Star", com o código do Aweil Star de 2017; a RSSSF diz "Aweil United FC (Aweil) [aka 22 Brothers FC]", e o Aweil United fica separado do Aweil Star.
- **2024:** O ogol não tem a edição. A lista do artigo en "South Sudan National League" pula de 2023 para "2024/25 (Not held)"; a RSSSF (com os 24 jogos) e a Wikipédia fr dão o El-Merriekh de Bentiu (decisão do Guilherme, 24/12: a edição entra).
- **2025:** O ogol tem a edição como "2025/26" (208255, vencedor Jamus), sem jogos; não tem a 2024 nem a 2025/26 de verdade. A tabela do artigo en "2024–25 South Sudan Premier League" (que cita a RSSSF) é igual à da RSSSF.
- **2025/26:** A lista do artigo en "South Sudan National League" dá o "Super Stare FC Bor" em 2025/26: é a National League de 2026, hoje a 2ª divisão (a RSSSF dá o Super Star de Bor subindo para a Premier League); na 1ª divisão, a RSSSF, o en "South Sudan Premier League" e o fr dão o El-Merriekh de Bentiu. A tabela do artigo en da temporada parou em 11/03/2026 (20 rodadas) e não é usada.
- **2025/26:** Bentiu City x Kator (05/10): 3-5 em campo, dado 2-0 ao Bentiu City (o Kator escalou 6 estrangeiros); Koryom 0-3 Jamus (03/12): abandonado no 1º tempo com o Koryom com 6 jogadores, o placar valeu; Lion Hunters x Kator (18/03): abandonado pela chuva a 0-0 e jogado de novo em 19/03 (0-0).

### Identidade dos clubes

Regras em `coleta/ssd-1/clubes_ssd.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Sudão do Sul: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o da lista de campeões da RSSSF (zsoedhonours.html) ou o mais usado pelas páginas recentes, com a
  cidade quando o nome se repete no país ou em outro pacote: há Al-Hilal, Al-Merreikh e Al-Salam no Sudão (sdn-1), no
  Iraque, na Líbia; aqui são "Al-Hilal de Wau", "El-Merriekh de Bentiu", "Al-Salam de Wau". Os Salam/Salaam, Merikh,
  Malakia, Olympic, Tahrir e Imatong de cada cidade são clubes diferentes, e todos levam a cidade. Nomes genéricos
  (Young Stars, Villa United, Black Eagle, Dream) também levam a cidade, e o Volcano de Torit também (há um "Volcano" no
  ken-1).
- O mesmo clube com outra grafia ou outro nome é um só:
  Al-Malakia de Juba = "Malakia (Juba)" (2014) = "Malakia SC (Juba)" (2024 em diante; a Wikipédia en: "Malakia SSCC");
  Al-Hilal de Wau = "Hilal" (2013) = "Hilal FC (Wau)" (2018, 2019);
  Al-Salam de Wau = "Al-Salam (Wau)" (2017; a lista da RSSSF; a Wikipédia fr: "Wau Salaam FC") = "Salaam FC (Wau)" (2023;
  o ogol dá o mesmo código, 61113, em 2016/17 e em 2022/23);
  Al-Merikh de Renk = "Merikh FC (Renk)" (2017) = "El-Merriekh (Renk)" (2023; o ogol: o mesmo código, 230939);
  Al-Merikh de Juba = "Merikh FC (Juba)" (2018) = "Al-Merikh FC (Juba)" (a lista: o vice de 2018);
  Aweil United = "22 Brothers FC (Aweil)" (2018): "Aweil United FC (Aweil) [aka 22 Brothers FC]" (2019);
  Lizira Super Star = "Super Star FC (Yei)" (nos jogos de 2019; a tabela: "Lizira Super Star FC (Yei)");
  Tiger de Kuajok = "Tiger United (Kuajok)" (2014) = "Tiger FC (Kuajok)" (2017, 2019): a lista da MTN Cup de 2015
  (zsoed2015) traz os 10 clubes da Premier League de 2014 e chama este de "Tiger FC (Kwajok)";
  Olympic de Bentiu = "Olympic" (2013: "Olympic FC (Bentiu)" na lista de participantes; "Bentiu Olympic FC" na MTN Cup);
  Black Eagle de Wau = "Black Eagle (Wau) [aka Sogur Al-Aswad]" (2014);
  Salam de Aweil, de Kuajok, de Abyei e de Raja: "Salam" e "Salaam" com a mesma cidade (2013, 2014, 2018, 2024...).
- Separados (sem nota que os ligue): Al-Malakia de Juba e Al-Malakia de Torit (2019); Imatong de Torit (2013) e de Melut
  (2023); Tahrir de Yambio (2017) e de Melut (2024); Olympic de Bentiu (2013) e de Renk (2024 em diante); Aweil Star
  (2017) e Aweil United (2018, 2019; o ogol chama o Aweil United de 2019 de "Aweil Star", com o código do de 2017);
  Al-Merikh de Abyei (2017) e Abyei City (2019; o ogol chama o Merikh de 2017 de "Abyei City", com o código do de 2019);
  Salaam de Bor (2023) e os outros Salam.
- Nomes do ogol que dependem do ano: "Al-Malakia FC" em 2019 é o de Torit; "Aweil Star" em 2019 é o Aweil United;
  "Abyei City" em 2017 é o Al-Merikh de Abyei; "Al-Salam FC" é o de Wau; "Tahrir" em 2017 é o de Yambio; "Imatong FC" em
  2023 é o de Melut.
- Abyei (área disputada; "since 2008, the Abyei Area belongs, on an interim basis, to both the state of West Kurdufan
  (Sudan) and the state of Northern Bahr el-Ghazal"): os clubes de Abyei jogam a liga da federação do Sudão do Sul como
  campeões da região e ficam com o país SSD (decisão do Guilherme, 24/12/2026).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada (a 2025 começou em dezembro de 2024: ano 2024).
```

## 8. O que não deu para coletar

- **Fora do pacote:** 2011/12, 2012 (só as ligas regionais e a copa), 2016 (cancelada antes de começar), 2020, 2021 e 2022 (sem campeonato nacional), a 2026/27 (em andamento), as ligas regionais, o "South Sudan Tournament 2013" (agosto e setembro), a South Sudan Cup, a Super Cup, a Independence Cup, a MTN Cup e a National League de 2026 (a 2ª divisão).
- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 2013 a 2015 pela página de cada temporada da RSSSF, com só parte dos jogos. 2013: o torneio de novembro com 6 resultados, sem tabela nem final. 2014: 19 placares, 3 jogos só com o vencedor e 4 sem resultado, sem tabela. 2015: só a final; a chave de 12 clubes vem sem resultados. Em 2013 e 2014 a classificação é calculada e não há vice (`SEM_VICE`). Sem resultado também Nile City x Al-Gadesia (2018) e Tiger de Kuajok x Aweil United (2019). Fonte que resolveria: a South Sudan Football Association ou a imprensa de Juba (Juba Monitor, Eye Radio, Radio Tamazuj).
- Decisões do Guilherme (24/12, opção A em todas): o torneio de 2011/12 ("unofficial") fica fora; 2020 fica fora, como 2012, 2016, 2021 e 2022; entra só a fase nacional entre os campeões regionais; 2024 entra com o El-Merriekh de Bentiu e os 24 jogos; a Premier League de dez/2024 a mai/2025 é a "2025"; 2013 a 2015 entram com os jogos que houver; o jogo extra de 19/10/2018 fica fora; os clubes de Abyei ficam com o país SSD. Pela mesma regra, ficam fora o "South Sudan Tournament 2013" e a National League de 2026 (2ª divisão).
- Divergências que ficam (sem terceira fonte): a final de 2015 é 3-1 na RSSSF e 1-0 no ogol e no texto da Wikipédia fr; os pênaltis da final de 2018 são 5-6 na RSSSF e 6-7 no ogol. A Wikipédia pt diz que não houve campeonato em 2014; a en não tem a 2024 e dá o Super Star de Bor (campeão da National League, hoje 2ª divisão) em 2025/26.
- Artilheiros: nenhum. A lista "Top goalscorers" do artigo en da Premier League (2024-25 e 2025-26) não tem 2ª fonte (COD1-009). Autores dos gols só nas finais de 2015 e 2017 (7 gols); cartões, nenhum.
- Identidade a conferir: Tiger de Kuajok = Tiger United de 2014 (pela lista da MTN Cup de 2015); Al-Salam de Wau = Salaam FC (Wau) de 2023 (o mesmo código no ogol); Al-Merikh de Renk de 2017 = El-Merriekh (Renk) de 2023; Aweil United = 22 Brothers. Ficam separados, sem nota que os ligue: Olympic de Bentiu e Olympic de Renk; Al-Malakia de Juba e Al-Malakia de Torit; Imatong de Torit e de Melut; Tahrir de Yambio e de Melut. O ogol junta o Aweil Star (2017) com o Aweil United (2019) e o Al-Merikh de Abyei (2017) com o Abyei City (2019); aqui eles ficam separados. Em 2019 o ogol põe 0-0 num jogo sem resultado na RSSSF.

## 10. Arquivos e comandos

Código em `coleta/ssd-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato do Sudão do Sul no ogol ("Campeonato Sudão do Sul", competição 3455) |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato do Sudão do Sul para data/coleta/ssd-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos do campeonato do Sudão do Sul para data/coleta/ssd-1/wikipedia/: |
| `clubes_ssd.py` | Identidade dos clubes do Sudão do Sul: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato do Sudão do Sul (ssd-1): de 2013 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato do Sudão do Sul, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato do Sudão do Sul e grava o pacote em data/coleta/ssd-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato do Sudão do Sul: trechos das páginas da RSSSF (data/coleta/ssd-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol, no campeonato do Sudão do Sul (copiado da moz-1, que veio da chi-1, sem a ESPN). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Wikipédia do campeonato do Sudão do Sul (data/coleta/ssd-1/wikipedia/): |

- Fontes baixadas: `data/coleta/ssd-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-ssd-1/`.
- Pacote: `data/coleta/ssd-1/pacote/`; relatório: `docs/coleta/ssd-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/ssd-1/baixar_ogol.py
python coleta/ssd-1/baixar_rsssf.py
python coleta/ssd-1/baixar_wikipedia.py
python coleta/ssd-1/importar.py
python coleta/ssd-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py ssd-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

