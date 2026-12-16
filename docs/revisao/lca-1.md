# Revisão: Campeonato Santa-Lucense (`lca-1`)

Data: 16/12/2026 (1ª revisão). Revisor: grupo LCA1. Achados com prefixo `LCA1`: 20 no total, sendo 1 alto, 5 médios, 10 baixos
abertos e 4 `nao-e-erro`. Revisei o pacote do commit d131a004 (16/12, "Coleta CONCACAF: Campeonato Santa-Lucense (lca-1), 26
edições"). O banco local já tem a carga, igual ao pacote: 26 edições, 538 jogos, 161 linhas de classificação e 155 gols com autor.
**A lca-1 não está no site**: https://clubeanalitico.pages.dev/dados/lca-1.js devolve a página inicial, e não há
`painel/dados/lca-1.js`. Nada desta revisão está no ar.

**Resumo.** Os títulos e os jogos estão certos:
- os 25 campeões batem com a Wikipédia en e os 21 que o ogol mostra também. 2020 está sem campeão, como as duas fontes;
- os 200 jogos que o ogol tem (2006/07 e de 2018 a 2023) têm placar e mando iguais. A coleta tinha baixado o ogol só para os escudos;
- das identidades que a coleta pediu para olhar, as quatro têm prova: Northern United, GSYO, Elite Challengers = Challengers e NYAH
  separado de Nyabinghi.

Os problemas estão em cinco pontos:
- **rebaixados.** Faltam os 4 da linha "Relegated: ..." de 2010 e 2016, que estão fora da classificação parcial. É o defeito
  comum CUB1-002;
- **artilheiros.** O de 2021 tem duas fontes e não entrou. O de 2017 é a contagem de 2 jogos;
- **clubes.** O "Orion" colide com o Orión da Costa Rica. No Platinum, duas fontes dizem Babonneau e quatro dizem Vieux Fort;
- **jogos repetidos.** Em 2003/04 há provavelmente 3 jogos repetidos;
- **pequenos defeitos de leitura.** "bt/lt" foi gravado como W.O., há rodadas herdadas e o texto do ajuste de pontos fala de
  pênaltis.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs: 26 edições (5 sem jogos), 538 jogos (521 com placar), 1.706 gols, 155 com autor, 52
  clubes, 21 rebaixados em 6 edições, 1 linha de artilheiro e 0 cartões. Em nenhum jogo os autores somam mais ou menos que o placar
  (`revisao/LCA1/clubes_e_gols.py`, cópia do GUY1; saída `.txt`).
- Pacote x banco (`revisao/LCA1/pacote_banco_site.py`, saída `.txt`): são iguais em edições, jogos (contando fase e grupo),
  classificação e gols. Não há painel nem site para comparar. O país LCA (CONCACAF) já está no banco.
- Varredura de tela adaptada ao pacote (`revisao/LCA1/varredura_pacote.py`, cópia do GUY1; saída `revisao/LCA1/varredura.txt`). Não
  achou clube contra ele mesmo, jogo repetido na mesma data, clube com 2 jogos no dia, campeão fora do 1º lugar nem posição
  repetida. Os avisos que deu:
  - edições só com o campeão ou com a classificação parcial (1998, 2002, 2003/04, 2004/05, 2007/08 a 2009, 2011, 2012 e 2016): é o
    esperado. Em 2010 e 2016, porém, a parcial esconde os rebaixados (**LCA1-001**);
  - "pontos fora de ordem" em 2000 e 2005/06: é a fase alcançada (D-02), está certo;
  - "mesmo mando duas vezes" em 2003/04: é a página repetindo jogos (**LCA1-005**). Em 2005/06, 2011, 2012 e 2013 é a ordem da
    página, sem 2ª fonte para resolver. Em 2013, o Northern United x Pioneers aparece em 24/02 (3-1) e em 28/02 (2-1).

## A. Edições e títulos
- As 26 edições são os 25 títulos da lista da RSSSF (`stluciachamp.html`) e mais 2020, como no escopo A aprovado em 16/12.
- Campeões contra a 2ª fonte (**LCA1-017**, `nao-e-erro`):
  - Wikipédia en (SLFA First Division, "Champions"): 25 de 25 iguais, e 2020 "abandoned due to the COVID-19 pandemic";
  - ogol: 21 de 21 iguais, pelo vencedor que a página de cada edição mostra (1997 a 2017, menos 2007 e 2015; script
    `revisao/LCA1/ogol_vencedores.py`, saída `.txt`).
- Os pontos que a coleta pediu para olhar:
  - 1998: a Wikipédia dá "Rovers United (? VSADC?)", e o artigo do VSADC conta o título de 1998. O pacote segue a lista e anota que
    "outra fonte dá o VSADC". Está certo;
  - 2015 = President's Cup: a Wikipédia en também dá o Young Roots, citando a St. Lucia News Online de 15/12/2015;
  - 2020 sem campeão, sem vice e sem pódio (D-31): está certo.
- Vices com 2ª fonte: 7 de 16.
  - 2006/07: a final GYSO 2-1 Challengers, de 25/02/2007, está no ogol;
  - 2016: a Wikipédia dá os 3 primeiros;
  - 2018 e 2019: tabela da Wikipédia;
  - 2021 a 2023: os jogos do ogol fecham com a tabela.
  Os vices de 1997, 1999, 2000, 2001, 2005/06, 2010, 2011, 2013, 2015 e 2017 só a RSSSF tem. A matéria do The Voice sobre o título de
  2016 não traz a tabela.

## B. Classificação
- Tabelas contra a 2ª fonte: 2018 e 2019 (Wikipédia en, 18 linhas) são iguais. Os 3 primeiros de 2016 também. A tabela da
  Wikipédia de 2011 não serve: tem só 6 rodadas e trechos copiados da liga cubana ("Villa Clara").
- D-02, ajustes e rebaixados marcados (**LCA1-020**, `nao-e-erro`):
  - a D-02 foi conferida nas 7 edições com mata-mata. O 3º lugar sai do jogo do 3º lugar em 1997, 2001, 2006/07 e 2010, com os
    pênaltis da página. Em 2000 e 2005/06 vêm os semifinalistas e depois os eliminados nas quartas, pelos pontos. Em 2015 vale a
    ordem final da página;
  - o empate com gols valendo 2 pontos em 2000 e 2005/06 fecha com a conta V/E/D. O -14 do VSADC em 2022 é o "deducted all points"
    da página;
  - os 21 rebaixados marcados têm "Relegated" na tabela da página.
- **LCA1-001** (alta): faltam 4 rebaixados, que a página dá na linha "Relegated: ...":
  - 2010: Roots Alley Ballers e GSYO;
  - 2016: Ciceron Seagulls e Rovers United.
  Eles estão fora da classificação parcial (2010 tem só os semifinalistas; 2016, só os 3 primeiros), e nenhum joga a edição
  seguinte. Decisão LCA1-D2.
- **LCA1-013** (baixa), 2017:
  - o 3º lugar é dividido (" .Ti Rocher" e " .VSADC"), mas o pacote dá 3º e 4º;
  - o Young Roots está abaixo da linha de corte e não joga 2018, mas a página não escreve "Relegated": fica sem marca e ganha uma
    nota.
- **LCA1-014** (baixa): em 2002, o único jogo é do "Group B" das "Qualifying Rounds" e está na "Fase única" de liga.
- **LCA1-009** (baixa): o texto do ajuste de 2000 e 2005/06 diz "pontos dos pênaltis nos empates (HON1-005)", mas na verdade o
  empate com gols vale 2 pontos. A edição 2003/04 diz "(a classificação é a tabela publicada)", mas só tem o campeão.
- **Código comum.** A lca-1 herdou, com casos concretos, a falta de rebaixado lido de frase (CUB1-002/LBY1-001, no LCA1-001) e o
  "bt/lt" gravado como W.O. (CIV1-014, no LCA1-007). Não aparecem:
  - os defeitos de `rebaixados_do_ano()` (RC5-107 a 110, 114): o GMC United de 2022 ("escaped relegation") e os "Relegated" da 2ª
    divisão não foram marcados;
  - o de `d02()` (RC5-111, 113): não há fase "Desempate";
  - o de NIVEL_FASE (DOM1-002, CUB1-003): o "Disputa do 5º ao 8º lugar" de 2015 segue a ordem da página;
  - a nota de várias linhas (GUY1-003, CUB1-006): a única da liga é a da pontuação de 1999;
  - o "Finale" (GUY1-005) e o mata-mata lido como liga (GUY1-006, PUR1-012).

## C. Jogos
- Fontes novas:
  - **ogol** (cache da coleta, `revisao/LCA1/comparar_ogol.py`, saídas `comparar_ogol.txt` e `comparar_ogol_60dias.txt`; **LCA1-018**,
    `nao-e-erro`): 200 jogos casados (a final de 2006/07 e todos os de 2018, 2019, 2021, 2022 e 2023), com 200 placares e mandos
    iguais. As datas batem em 176. Nas outras 24, o ogol usa a data da rodada, e a RSSSF a do jogo adiado (2019, "[Apr 28]");
  - **Wikipédia en** (2011 Saint Lucia Gold Division): 19 jogos das rodadas 1 a 5 com o mesmo placar. Em 2 deles a data tem 1 dia
    de diferença (**LCA1-011**).
- Por década:
  - anos 1990 (5 jogos) e 2000 (222 jogos): sem 2ª fonte, além da final de 2006/07. O ogol não tem jogos de 1997 a 2005;
  - anos 2010: 19 jogos de 2011 (Wikipédia) e 73 de 2018 e 2019 (ogol);
  - anos 2020: 126 jogos (ogol). Faltam os 8 de 2020, que o ogol não tem.
- **LCA1-005** (media): em 2003/04, o bloco "[Dec ?]" repete jogos já listados:
  - Northern United 4-0 Nyabinghi e Orion 3-0 Pakis, que já estão em 29/11;
  - o 1-1 entre Pioneers e VSADC aparece três vezes.
  A recomendação é tirar as duas cópias idênticas e anotar a dúvida no 1-1.
- **LCA1-007** (baixa): 8 vitórias sem placar ("bt/lt") foram gravadas como W.O. (2000, 2003/04 e 2011). É o CIV1-014.
- **LCA1-008** (baixa): em 2016, "Platinum n/p Ciceron [Ciceron dns]" deveria ser W.O. a favor do Platinum (como no GUY1-004).
- **LCA1-010** (baixa): a rodada foi herdada do bloco anterior em 13 jogos: depois do "Round ? [Sep 11]" de 2011 e depois do
  "Round 2" de 2016.
- **LCA1-012** (baixa): a RSSSF põe dois jogos de 2016 em 14/12, mas a Wikipédia diz que a temporada terminou em 08/12, e dá o
  Platinum 3-0 RV Juniors nesse dia. A recomendação é manter a RSSSF até uma 3ª fonte.

## D. Artilheiros
- **LCA1-002** (media), D-75:
  - 2021 tem duas fontes que se conferem: Sherwin Simon (Northern United), 7 gols, na RSSSF e na Wikipédia en. Não entrou;
  - 2018 não tem: a RSSSF dá Peltier 6 e Phillip 6, e a Wikipédia dá Peltier 7 e Phillip 6;
  - as outras temporadas da Wikipédia (2007/08 a 2011, 2019, 2022 e 2023) só têm essa fonte.
- **LCA1-003** (media): o artilheiro de 2017 (Teran John, 3 gols) é a "contagem dos gols com autor" de uma página que tem só 2 jogos
  da temporada. A regra dos 95% não olha se a edição está completa.
- Autores de gols: só onde a RSSSF dá (155 gols, em 40 jogos, nenhum incompleto).

## E. Clubes
- Dos 52 nomes, só um colide no banco: **LCA1-004** (media). O "Orion" (Gros Islet) e o "Orión" da crc-1 têm a mesma chave sem
  acento (D-35), e deveria ser "Orion (Santa Lúcia)". Os homônimos Northern United, Police e Juventus já levam o país.
- Identidades da opção A, julgadas pela D-29 a e pelo caso Pas Hamedan (**LCA1-019**, `nao-e-erro`, todas com prova):
  - Northern United = Northern United All Stars: a Wikipédia en, em "Titles by club", põe os três títulos nele;
  - GSYO = GYSO = Anse Chastanet GYSO = Ghetto Stars: lista da Wikipédia e RSSSF stlucia05, "GSYO = Ghetto Stars Youth
    Organization";
  - Elite Challengers = Challengers: na Wikipédia en, "Elite Challengers" redireciona para "Challengers FC" (Soufrière);
  - RV Juniors = Roseau Valley Juniors: a Wikipédia diz "Roseau Valley Juniors or more commonly, R.V. Juniors";
  - NYAH separado de Nyabinghi: a lista de fundações da RSSSF tem "Nyabinghai (Marchand)" de 1998 e "NYAH FC (Castries)" de 2005, e
    os dois jogaram a President's Cup de 2023 (The Voice);
  - VSADC = VSDAC: é erro de digitação.
- **LCA1-006** (media), o Platinum: as fontes discordam.
  - Pelo clube de Vieux Fort: a lista de campeões da RSSSF ("Vieux Fort North"), a RSSSF de 2015 (Southern Zone), a Wikipédia en e
    o The Voice de 2017 (competição de Vieux Fort South);
  - pelo clube de Babonneau: a lista de fundações da RSSSF ("2005 Platinum FC (Babonneau)") e o ogol (fundação 2005, Babonneau).
    Mas o ogol põe nessa equipe os jogos do campeão de Vieux Fort.
  Recomendação: manter separados (decisão LCA1-D1).
- **LCA1-015** (baixa): faltam as cidades de 8 clubes, que a lista de fundações da RSSSF, a stlucia2019 e a lista de clubes da
  Wikipédia dão.
- Escudos e bandeira: **LCA1-016** (baixa, banco-painel). O banco não tem nenhum escudo da LCA nem a bandeira. O escudo do Platinum
  FC no ogol é o da equipe que junta os dois Platinum, e deve ser conferido antes de usar.

## F. Painel
- Não se aplica: a lca-1 não está no site. Pela regra de 16/12, ela só deve entrar depois do LCA1-001.

## Perguntas ao Guilherme
1. **LCA1-D1** O Platinum FC campeão de 2018, 2019 e 2021 (Vieux Fort) é o "FC Platinum" de Babonneau de 2005/06? (rec.: A,
   manter separados, com a divergência na observação; LCA1-006)
2. **LCA1-D2** Como marcar os rebaixados de 2010 (Roots Alley Ballers e GSYO) e de 2016 (Ciceron Seagulls e Rovers United), que
   estão fora da classificação parcial? (rec.: A. Em 2010, completar pela D-02, com do 5º ao 8º pela tabela de 23/08. Em 2016, os
   dois entram na lista embaixo da D-38, com a marca de rebaixado; LCA1-001)

Detalhes, opções e provas: entregas do grupo LCA1 (achados, fontes, decisões e plano) e `revisao/LCA1/`.

## Fontes
- RSSSF (base da coleta): https://www.rsssf.org/tabless/stluciachamp.html e stlucia<ano>.html (as páginas da coleta estão em
  `data/coleta/lca-1/rsssf/`). Fonte nova: https://www.rsssf.org/tabless/stluciafound.html.
- Wikipédia en:
  - temporadas: https://en.wikipedia.org/wiki/SLFA_First_Division ; 2011_Saint_Lucia_Gold_Division ; 2016, 2017, 2018 e
    2019_SLFA_First_Division;
  - clubes: Platinum_FC, Northern_United_All_Stars, Challengers_FC, R.V._Juniors e List_of_football_clubs_in_Saint_Lucia.
  O cache está em `data/cache/revisao/LCA1/`.
- ogol (cache da coleta, `data/cache/ogol-lca-1/`): https://www.ogol.com.br/jogo/<data>-<clubes>/<id> ;
  https://www.ogol.com.br/equipe/fc-platinum-babonneau/29125.
- The Voice:
  - https://thevoiceslu.com/?p=114408 (22/04/2023);
  - https://thevoiceslu.com/2023/05/dcyo-to-play-faith-united-in-presidents-cup-finals/ ;
  - https://thevoiceslu.com/2017/07/platinum-fc-wins-o-b-sadoo-football-competition/ ;
  - https://thevoiceslu.com/2016/12/survivals-mabouya-champions/.
- Sem uso: o web.archive, que não abre daqui (matérias da SLFA e da St. Lucia Sports Online de 2016 e 2017).
