# Decisões pedidas pelo BR36 (reconferência Brasil dfaa0825b, 02/01/2027)

### BR36-D1 PE 2002 (RC5-642): os pontos da "última fase" desempatam quando ela é só um turno?

**Hoje (dfaa0825b, igual ao site):** a chave da ordem (coleta/bra-*-1/importar.py, classificacao(), chave()) desempata os
clubes com os mesmos pontos na campanha pelos pontos da última fase do clube ANTES das vitórias (-pts_ultima antes de
-x[1]; regra do RC5-480, MA 1974). No PE 2002 os dois "estágios" (First Stage e Second Stage) são turnos: os 10 clubes
jogam os dois, e o vencedor de cada um vai à final; no pacote eles são "Primeira fase" e "Segunda fase". Central, AGA e
Intercontinental têm 22 pontos e 5 vitórias: o pacote põe 4º Intercontinental (12 pontos no 2º estágio), 5º AGA (11),
6º Central (10). A página e o saldo (D-263: "vitórias, depois saldo") dão 4º Central (+2), 5º AGA (+1), 6º
Intercontinental (-4).

**Opções:**
- **A)** A regra do RC5-480 fica, mas só quando a última fase é uma fase de verdade (entram só alguns clubes da fase
  anterior, ou ela se divide em grupos por nível: MA 1974 Third Stage com 4 de 6; CE 1948 Grupo A; MT 1979 Fase final).
  Quando a "última fase" é uma liga só, com os mesmos clubes da anterior (um turno ou estágio), ela não desempata: vale
  vitórias, saldo, gols pró (D-263). PE 2002: Central 4º, AGA 5º, Intercontinental 6º, como a página. Pela varredura
  aproximada (revisao/RC6/BR36/chave_rc5480.py), mudam 21 pares vizinhos em 19 edições (GO 1977, 1994; MA 1974 5º/6º,
  2013; MG 1953, 1978, 1990; PA 1986; PE 2002, 2004; PR 1974, 1984, 1998; RN 2017 4º/5º; RO 2017; RS 1986; SC 2001,
  2013; SE 1997 7º/8º), **nenhum pódio**.
- **B)** O desempate oficial (vitórias, saldo, gols pró) antes dos pontos da última fase em todas as edições (a D-263
  ao pé da letra). Mudam cerca de 50 pares, e **3 terceiros que a revisão já conferiu pela página**: CE 1948
  (Ferroviário-CE -> Fortaleza; a página: Grupo A 2.Ferroviário 7, 3.Fortaleza 5), MA 1974 (Sampaio Corrêa ->
  Ferroviário-MA; Third Stage 2.Sampaio 3, 4.Ferroviário 2; RC5-480) e MT 1979 (Dom Bosco-MT -> União-MT).
- **C)** Como está: Intercontinental 4º (contra a página).

**Prova:** https://rsssfbrasil.com/tablesfq/pe2002.htm ("Overall table (both stages)": 4.Central 18 5 7 6 24-22 22,
5.AGA 18 5 7 6 20-19 22, 6.Intercontinental 18 5 7 6 26-30 22; os dois estágios com os 10 clubes);
https://rsssfbrasil.com/tablesfq/ma1974.htm (o Third Stage só com 4 clubes); https://rsssfbrasil.com/tablesae/ce1948.htm
(a Segunda fase em Grupo A e Grupo B). A lista dos pares: revisao/RC6/BR36/chave_rc5480.txt (os marcados "ESTÁGIO" são
os da opção A).

**Recomendação:** A. Ela conserta o PE 2002 sem desfazer os três terceiros já conferidos (CE 1948, MA 1974, MT 1979) e
segue a ideia da D-02: a última fase ordena quem parou nela, mas um turno não é fase.

**Ids:** RC5-642, RC5-480.

### BR36-D2 RS 1939 e RO 1984: no desempate da D-321, a derrota por W.O. vale como saldo 0?

**Hoje (dfaa0825b):** com isento no nível e as fases comuns só de mata-mata (D-292), a D-321 desempata pelas vitórias e
pelo saldo nessas fases. O W.O. fica sem gols (D-59), então quem perdeu por W.O. tem saldo 0 e passa à frente de quem
perdeu em campo:
- RS 1939, semifinal: o Novo Hamburgo desistiu (W.O. para o Riograndense) e o Gaúcho perdeu 1-2 para o Grêmio
  Santanense. Os dois têm 0 V; no saldo, 0 contra -1: **3º Novo Hamburgo** (1 J, 0 p), 4º Gaúcho (7 J, 9 p). O site e o
  518a58421 têm o Gaúcho 3º (pela campanha).
- RO 1984, Segunda fase: Vera Cruz (Ji-Paraná) empatou 1-1 e perdeu por W.O. para o Ypiranga; a União Cacoalense perdeu
  0-1 e empatou 1-1. Os dois têm 1 p e 0 V; no saldo, 0 contra -1: 6º Vera Cruz, 7º União Cacoalense (o 518a58421: União
  Cacoalense 6º).

**Opções:**
- **A)** No desempate da D-321, a derrota por W.O. (o clube que não jogou ou desistiu) fica atrás da derrota em campo:
  no saldo, ela conta como a pior derrota da fase. O placar do W.O. continua sem gols (D-59). Resultado: RS 1939 Gaúcho
  3º e Novo Hamburgo 4º, como o site; RO 1984 União Cacoalense 6º e Vera Cruz 7º, como o site.
- **B)** Como está: o saldo 0 do W.O. vale. RS 1939 Novo Hamburgo 3º (muda o pódio no ar); RO 1984 Vera Cruz 6º.

**Prova:** https://rsssfbrasil.com/tablesr/rs1939.htm ("10 Dec 1939 Gaúcho 1-2 Grêmio Santanense"; "07 Jan 1940
Riograndense 1-WO Novo Hamburgo (1)"; "(1) O Novo Hamburgo desistiu da competição"); Futebol Nacional RO 1984
(https://futebolnacional.com.br/siteapp/controller.jsp?module=championship&code=B5019F6493197D4E9A4890C51100D57E&lang=pt-br:
"2ª Fase 18/11/1984 Ypiranga WO-0 Vera Cruz").

**Recomendação:** A. O saldo 0 é só a forma do pacote guardar o W.O., não um placar. Um clube que desistiu não deve
ganhar o desempate de quem jogou e perdeu. Nas mudanças de ordem do dfaa0825b, só estes dois casos dependem disso
(revisao/RC6/BR36/trocas_wo.txt).

**Ids:** BR36-N03, D-321, D-59, D-292.
