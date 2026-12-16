# Revisão: Campeonato Vicentino (`vin-1`)

Data: 16/12/2026 (1ª revisão). Revisor: grupo VIN1. São 19 achados com o prefixo `VIN1`: 2 altos, 6 médios, 7 baixos abertos e
4 `nao-e-erro`. Revisei o pacote do commit b4f244c8 (16/12, "Coleta CONCACAF: Campeonato Vicentino (vin-1), 19 edições"). O
banco local já tem a carga e é igual ao pacote: 19 edições, 768 jogos, 153 linhas de classificação e 228 gols com autor.
**A vin-1 não está no site**: https://clubeanalitico.pages.dev/dados/vin-1.js devolve a página inicial, e não há
`painel/dados/vin-1.js`. Nada desta revisão está no ar.

**Resumo.** Os jogos e quase todos os títulos estão certos:
- os 270 jogos que o ogol tem (2017, 2019/20 e 2022/23) têm placar e mando iguais. A coleta tinha baixado o ogol só para os escudos;
- os campeões batem com a Wikipédia en em 15 de 16 edições, e com o Searchlight em 2009/10, 2010/11, 2012, 2013/14, 2016 e 2024/25;
- as identidades que a coleta pediu para olhar têm prova.

Os problemas estão em cinco pontos:
- **2003/04 a 2005/06** (**VIN1-001**, alto). As três edições são um campeonato só, a 1ª National League (de nov/2004 a 2005),
  ganha pelo Hope. O título de 2004 é da Guinness National Club Championship, ganha pelo Samba. É o que o Searchlight da época
  mostra. O pacote tem 8 jogos repetidos e datas um ano antes;
- **rebaixados.** Faltam o Jugglers e o Prospect United em 2016 (**VIN1-002**, alto). É o defeito comum CUB1-002;
- **classificações de 2013/14 e 2016.** O 3º e o 4º de 2013/14 estão trocados. O 5º ao 10º de 2016 seguem a tabela de abril;
- **edições só com o campeão.** O ogol tem 77 jogos de 2014/15. O Searchlight dá o vice de 2012 e posições de 2010/11;
- **pequenos defeitos de código comum.** Há um "drw" fora do pacote, "bt/lt" gravados como W.O., uma nota de várias linhas,
  intervalos de datas e o artilheiro de 2010/11 tirado da contagem de 10 jogos.

## Pacote (números da ficha)
- Os números da ficha conferem com os CSVs: 19 edições (3 sem jogos), 768 jogos (749 com placar), 2.711 gols, 228 com autor, 34
  clubes, 17 rebaixados em 8 edições e 2 linhas de artilheiro. Em nenhum jogo os autores somam mais que o placar
  (`revisao/VIN1/clubes_e_gols.py`, saída `.txt`).
- Pacote x banco (`revisao/VIN1/pacote_banco_site.py`, saída `.txt`): são iguais em edições, campeão e vice, jogos (contando
  fase e grupo), classificação e gols. O país novo, VIN (CONCACAF), está no banco. Não há painel nem site para comparar.
- Varredura de tela adaptada ao pacote (`revisao/VIN1/varredura_pacote.py`, cópia do LCA1; saída `varredura.txt`). Não achou
  clube contra ele mesmo, jogo repetido na mesma data nem campeão fora do 1º lugar. Os avisos:
  - edições só com o campeão ou com classificação parcial (1961, 1998/99, 2003/04, 2004/05, 2010/11, 2012 e 2014/15): esperado;
  - 2013/14, com 5 clubes na classificação sem jogos: são os eliminados nas zonas, e a página só traz 2 jogos das zonas;
  - "mesmo mando repetido" em 2003/04: a página lista os jogos do System 3, sempre com ele à esquerda, e não diz o mando
    (**VIN1-001**). Em 2018/19 e 2019/20 o ogol tem os mesmos mandos, então o mando é nominal;
  - o System 3 tem 2 jogos em 05/02/2004 (**VIN1-001**).
- Textos da ficha (**VIN1-014**, baixa):
  - diz "No banco: ainda não";
  - diz que o campeão e o vice foram conferidos com a Wikipédia, mas a Wikipédia dá Samba em 2003-04;
  - o `outras_fontes.py` fala de Antígua.

## A. Edições e títulos
- As 19 edições são os 17 títulos da lista da RSSSF (`stvinchamp.html`) e mais 2007/08 e 2020/21, abandonados (escopo A aprovado
  em 16/12).
- **Campeões** (**VIN1-016**, `nao-e-erro`):
  - Wikipédia en (SVGFF Premier Division, lista desde 1998-99): 15 de 16 iguais. A diferença é 2003-04, em que ela dá Samba;
  - Searchlight: 2009/10, 2010/11, 2012, 2013/14, 2016 e 2024/25;
  - annsvg: 2026;
  - ogol: 2014/15 (o Super 8 dá o Hope);
  - 1961 (Eagles, "Verall Shield") só a RSSSF tem;
  - 2007/08 e 2020/21 estão sem campeão, sem vice e sem pódio (D-31), certo.
- **VIN1-001** (alto, decisão VIN1-D1), 2003/04 a 2005/06. O pacote segue a lista da RSSSF: Hope em 2003/04, Samba em 2004/05 e
  Hope em 2005/06. A imprensa da época conta outra história:
  - 30/04/2004 e 07/05/2004: o Samba ("Universal Mufflers Frenches/Samba") é "the 2004 Guinness National Football Club
    champions", depois de 1-0 no Hope na final, em Victoria Park;
  - 08/10/2004 e 05/11/2004: a nova National League começa em 06/11/2004 com Samba x Buccament, que é o único jogo da "2004/05".
    A Premiership tem 9 equipes, as mesmas da grade da "2005/06" da stvin06;
  - 25/02/2005: o Hope "won the Premiership of the inaugural National Football League", com 34 pontos em 14 jogos (31-7). A
    tabela da stvin06 dá 16 jogos, 40 pontos e 36-7. O System 3 é o 2º, e o Samba é chamado de "2004 National Club champions".

  Os jogos confirmam que é um campeonato só:
  - a linha do System 3 na stvin03 (16 10 2 4 27-17 32) é igual à da tabela da stvin06;
  - 7 dos primeiros jogos dele são os da grade (`revisao/VIN1/duplicados_2004.py`, saída `.txt`).

  O resultado no pacote:
  - 8 jogos repetidos entre as edições;
  - 16 datas um ano antes;
  - o título de 2004 na edição de 2004/05;
  - uma 2005/06 que, pela prova, é a temporada 2004/05.

  A recomendação é a opção A, nas três edições:
  - 2003/04 = Samba, com vice Hope e a final;
  - 2004/05 = Hope, com vice System 3, a tabela e os jogos;
  - 2005/06 sai.
- **Vices**, com 2ª fonte em 9 de 12:
  - Searchlight: 2009/10, 2013/14, 2016 e 2024/25;
  - soma dos jogos do ogol: 2017, 2019/20 e 2022/23;
  - Wikipédia en: 2018/19 (cópia da RSSSF);
  - Searchlight de 2005: 2005/06 (que é a 2004/05).

  O vice de 1998/99 só a RSSSF tem, e o de 2026 também (o annsvg só confirma o campeão). O de 2003/04 está no VIN1-001.
- **VIN1-006** (media), edições só com o campeão. O Searchlight dá o que falta:
  - 2012: o vice é o BESCO Pastures, empatado em 16 pontos e atrás pelo saldo, e o Layou é o 3º (15);
  - 2010/11: tabela de 12 clubes, com o System 3 em 4º (20 pontos), o Jebelle em 5º e o Pastures em 8º (12);
  - o rebaixado de 2012 (Carib Warriors) está só na stvin2014.
- **VIN1-005** (media, decisão VIN1-D2): a 2014/15 tem só o campeão, mas o cache do ogol da coleta tem 77 jogos:
  - as zonas: 49 de 56 jogos. Faltam os do K&R Strikers;
  - o Super 8 completo, em que o Hope tem 21 pontos e é o campeão;
  - recomendação: importar, como na D-139.

## B. Classificação
- **Tabelas contra a 2ª fonte:**
  - 2018/19 e 2019/20: 24 de 24 linhas iguais à Wikipédia en, que copia a RSSSF;
  - 2009/10: os 5 primeiros iguais ao Searchlight;
  - 2016: os 4 primeiros iguais;
  - 2024/25: os 3 primeiros iguais.
- **VIN1-004** (media), 2013/14. O Searchlight de 21/01/2014 dá "System 3 placed third with 13 points" e Camdonia em 4º com
  12. O pacote tem os dois trocados, porque ordena todos pelas tabelas das zonas. Pela D-02, do 3º para baixo vale o Super 8.
  - Faltam o Camdonia 8-2 Layou de 17/01/2014 e o placar de Jebelle 0-3 Avenues (19/01/2014, "lt" na página).
- **VIN1-003** (media), 2016: do 5º ao 10º vale a ordem final do Searchlight (Jebelle, Sion Hill, Avenues, Pastures, Greggs e SV
  United), e não a da tabela de abril.
- **VIN1-002** (alto), rebaixados de 2016:
  - a "Final Table" da página marca 4 rebaixados, mas só 2 estão no pacote;
  - faltam o Jugglers e o Prospect United, que estão em linhas sem números;
  - o Searchlight de 29/04/2016 também dá os 4.
- Os outros 17 rebaixados batem com a página, e nenhum joga a 1ª no ano seguinte. A ordem e os números das tabelas completas
  (2017 em diante) fecham com os jogos.
- **VIN1-012** (baixa): as semifinais de 1998/99 estão como "Primeira fase" de liga.
- **Código comum** (**VIN1-019**, `nao-e-erro`). A vin-1 herdou, com casos concretos:
  - a marca de rebaixado só pela linha (VIN1-002, CUB1-002);
  - o "drw" fora (VIN1-008, ATG1-006);
  - o "bt/lt" como W.O. (VIN1-009, LCA1-007);
  - a nota de várias linhas (VIN1-010, GUY1-003);
  - o intervalo de datas (VIN1-011, ATG1-013);
  - o mata-mata lido como liga (VIN1-012, GUY1-006/PUR1-012);
  - a ordem da fase final em 2013/14 (VIN1-004, parecido com DOM1-002/CUB1-003).

  Não herdou `rebaixados_do_ano()` (RC5-107 a 110, 114), `d02()` (RC5-111, 113) nem o "Finale" (GUY1-005).

## C. Jogos
- **Fonte nova: o ogol**, do cache da coleta (`revisao/VIN1/comparar_ogol_par.py`, saída `.txt`; **VIN1-017**, `nao-e-erro`):
  - 270 de 270 placares e mandos iguais;
  - as datas são iguais em 2022/23 (72 de 72);
  - em 2017 e 2019/20 o ogol dá a data da rodada, com até 35 dias de diferença. O Searchlight confirma a RSSSF em 2017: a
    Premiership terminou depois do Carnaval.
- **Por década:**
  - anos 1990 (3 jogos) e 2000 (104): sem 2ª fonte de placar. O Searchlight mostrou a troca de 2003/04 a 2005/06;
  - anos 2010 (389): 66 jogos conferidos (2017). Os 2 jogos de jan/2014 do Searchlight são os que faltam (VIN1-004);
  - anos 2020 (272): 204 conferidos (2019/20 e 2022/23).
- **VIN1-008** (media): o "Camdonia Chelsea drw Bequia United" de 09/03/2019 ficou fora. É um dos 5 jogos que faltam em 2018/19.
- **VIN1-009** (baixa): 10 "bt/lt" foram gravados como W.O.
- **VIN1-010** (baixa): a nota do SV United x Avenues de 2024/25 foi cortada, e o fim dela foi para o Jebelle x Hope.
- **VIN1-011** (baixa): os intervalos "[Nov 14,15]" (2009/10) e "[Jul 22-23?]" (2017) ficaram com o 1º dia, em 7 jogos. O
  replay de 2013/14 está sem data.

## D. Artilheiros
- **VIN1-007** (media): o único artilheiro do pacote é o de 2010/11 (3 gols), que é a contagem de 10 jogos (LCA1-003, ZAM1-012).
- Nenhuma temporada tem duas fontes que se conferem (D-75):
  - 2018/19: a lista da Wikipédia dá Cunningham com 24 gols, e o artigo dele dá 25;
  - Wikipédia en, só ela: 2019/20, 2020/21 e 2022/23;
  - Searchlight, só ele: 2009/10 e 2016.
- Autores de gols: 228, onde a RSSSF dá.

## E. Clubes
- Os 34 nomes não colidem com clubes de outros países (`revisao/VIN1/homonimos.py`, saída `.txt`). O Hotspurs leva o país,
  porque há um Hotspurs de Gana.
- Identidades da opção A, julgadas pela D-29 a e pelo caso Pas Hamedan (**VIN1-018**, `nao-e-erro`, todas com prova):
  - **North Leeward Predators** = Predators of Fitz Hughes = Predators = "North Leeward" de 2013/14:
    - na Wikipédia en, "Fitz Hughes Predators" redireciona para North Leeward Predators FC;
    - o Searchlight de 12/09/2014 chama de "Predators" a equipe que o ogol chama de "North Leeward FC", e o ogol usa esse mesmo
      cadastro para o campeão de 2024/25;
    - o ogol tem também um "Predators FC" em 2019/20. É erro do ogol: os dois cadastros são o mesmo clube;
  - **Parkside Rovers** = Parkside Rollers: "Rovers" aparece uma vez só, na stvin2014;
  - **Pepsi** = Sion Hill: stvin98 "Pepsi (Sion Hill)" e o Searchlight de 2006;
  - **BESCO Pastures** = Pastures United: o Searchlight de 2010 e de 2011 liga o título da 1ª divisão de 2009 aos dois nomes;
  - **a seleção sub-20** ("the National Under-20", Searchlight de 05/11/2004) é o clube à parte "SVG Under-20". O banco não tem
    seleções, então ela não se mistura com a seleção principal.
- **VIN1-013** (baixa): a fonte do Eagles de 1961 está como "wikipedia" no clubes.csv.
- Escudos e bandeira (**VIN1-015**, baixa, banco-painel): o banco tem 0 escudos e não há bandeira VIN. O escudo do North Leeward
  Predators tem dois cadastros no ogol e deve ser conferido.

## F. Painel
- Não se aplica: a vin-1 não está no site. Pela regra de 16/12, ela só entra depois dos dois altos (VIN1-001 e VIN1-002).

## Perguntas ao Guilherme
1. **VIN1-D1:** 2003/04 a 2005/06 pela imprensa?
   - 2003/04 = Samba, campeão da Guinness National Club Championship de 2004, com vice Hope;
   - 2004/05 = Hope, campeão da 1ª National League, com vice System 3 e os jogos e a tabela que hoje estão em 2005/06;
   - 2005/06 sai;
   - recomendação: A; VIN1-001.
2. **VIN1-D2:** importar os 77 jogos de 2014/15 do ogol, como na D-139? (rec.: A; VIN1-005)

Detalhes, opções e provas: entregas do grupo VIN1 (achados, decisões, fontes e plano) e `revisao/VIN1/`.

## Fontes
- RSSSF (base da coleta): https://www.rsssf.org/tabless/stvinchamp.html e stvin<ano>.html, nas páginas da coleta em
  `data/coleta/vin-1/rsssf/`. Também stvin07.html, baixada pela revisão.
- Searchlight (fonte nova; cache em `data/cache/revisao/VIN1/searchlight_*.html`, texto por `revisao/VIN1/searchlight.py`):
  - 2004: https://www.searchlight.vc/sports/2004/04/30/football-finals-tonight ;
    https://www.searchlight.vc/sports/2004/05/07/samba-snuffs-out-nemwil-hope/ ;
    https://www.searchlight.vc/sports/2004/07/30/restructuring-for-football ;
    https://www.searchlight.vc/sports/2004/10/08/national-football-league-reopens ;
    https://searchlight.vc/searchlight/sports/2004/11/05/national-league-swings-into-action ;
  - 2005 e 2006: https://www.searchlight.vc/sports/2005/02/25/nemwil-hope-back ;
    https://searchlight.vc/sports/2006/01/06/hope-and-system-3-in-finals ;
  - 2010 a 2014: https://www.searchlight.vc/sports/2010/02/26/svgff-dishes-out-awards ;
    https://www.searchlight.vc/sports/2011/04/12/avenues-takes-premier-division-football-title-again/ ;
    https://www.searchlight.vc/sports/2012/12/21/avenues-3peats-ncc-premier-division-football-title ;
    https://www.searchlight.vc/sports/2014/01/21/pastures-take-premier-division-football-title-avenues-dethroned ;
    https://www.searchlight.vc/sports/2014/09/12/national-football-club-championships-kick-off-this-weekend/ ;
    https://www.searchlight.vc/sports/2014/09/23/besco-pastures-redeemed-in-national-football-competition ;
  - 2016 a 2025: https://www.searchlight.vc/sports/2016/04/29/system-three-take-national-football-club-championships-premiership/ ;
    https://www.searchlight.vc/searchlight/sports/2017/06/30/north-leeward-predators-take-national-first-division-football-title/ ;
    https://searchlight.vc/searchlight/sports/2019/11/15/national-football-club-championships-season-kicks-off ;
    https://www.searchlight.vc/sports/2025/05/16/north-leeward-predators-grab-premiership-title-pocket-30000/.
- Wikipédia en: https://en.wikipedia.org/wiki/SVGFF_Premier_Division ; 2018–19 e 2019–20_SVGFF_Premier_Division ;
  Fitz_Hughes_Predators (redireciona para North_Leeward_Predators_FC). O cache está em `data/cache/revisao/VIN1/`.
- ogol, do cache da coleta (`data/cache/ogol-vin-1/*.json`): https://www.ogol.com.br/jogo/...
- annsvg: https://annsvg.com/index.php/2026/06/22/system-3-fc-crowned-inaugural-vincy-soccer-premier-league-champions/ (vi só o
  título, pela busca).
- Sem uso: iWitness News e The Vincentian. A busca levou ao Searchlight, que cobriu o que faltava.
