# Revisão: 3º nível boliviano (`bol-3`, Copa Bolivia)

Revisor BOL3, 23/12/2026 (1ª revisão). Pacote `data/coleta/bol-3/pacote/` do commit 952a1422 ("Coleta 3º nível boliviano
(bol-3): 5 edições, 136 jogos"). Não está no banco local (`db/futebol.db` tem bol-1 e bol-2) nem no site
(`https://clubeanalitico.pages.dev/dados/bol-3.js` devolve a página inicial): sem telas. Teste de carga: OK nos dois (5
edições, 136 jogos, 6 clubes novos; aviso: 1 sem cidade, o Interfi); o banco de teste foi apagado.

**Resumo.** O que é: a Copa Bolivia (2012-2016) não é a Copa Simón Bolívar (essa é a bol-2) nem a liga do 3º nível: é o torneio
de promoção dos vices das 9 ligas departamentais (mais o vice do Interprovincial e convidados), que dava 3 vagas na Nacional B;
os campeões departamentais subiam direto. É do 3º nível, mas o "campeão" dela é o da copa de promoção (BOL3-007, texto; o
escopo A fica). Campeões, vices e acessos batem; os 34 placares de 2013 (RSSSF) são iguais aos da Wikipédia. Erros: o 3º lugar
de 2013 trocado, o Enrique Happ de 2012 (franquia comprada pelo Real Trópico) no cadastro do Enrique Happ de 1968, o ABB em
Sucre. 10 achados: 0 altos, 4 médios, 6 baixos (2 `nao-e-erro`); 2 perguntas ao Guilherme.

## O que é este 3º nível
- Wikipédia es "Campeonato Nacional B 2013-14 (Bolivia)": a Nacional B (2º nível, 2011/12-2015/16, "Campeonato Nacional B
  Simón Bolívar") juntava os campeões das 9 associações departamentais, o campeão do Interprovincial, os 3 primeiros da Copa
  Bolivia e os 2 rebaixados da Liga. Wikipédia es "Copa Bolivia de Ascenso": criada "para que los segundos de las asociaciones
  tuvieran una oportunidad más"; deixou de ser jogada em 2017. Em 2016, com o fim da Nacional B, as vagas eram na Copa Simón
  Bolívar 2016/17.
- Então o 3º nível da época são as ligas departamentais (Primera A) e o Interprovincial; a Copa Bolivia é um torneio nacional
  desse nível (como a Copa Perú da per-3). O escopo A (ok do Guilherme em 22/12) fica; só o texto da competição deve dizer isso
  (BOL3-007). Clube na bol-2 e na bol-3 no mesmo ano é normal (a Nacional B era refeita todo ano a partir das departamentais).
- **Fontes:** https://es.wikipedia.org/wiki/Campeonato_Nacional_B_2013-14_(Bolivia) ;
  https://es.wikipedia.org/wiki/Copa_Bolivia_(Segunda_Divisi%C3%B3n_de_Bolivia)

## Bloco A — edições e títulos
- **Conferido:** campeão e vice das 5 edições contra a lista do artigo es "Copa Bolivia de Ascenso" (fonte que a coleta não
  usou) e a RSSSF bolcuphist: 2012, 2013 e 2014 iguais (com o placar das finais e os pênaltis de 2012 e 2014). 2015 e 2016: a
  RSSSF dá campeão "declarado" (3º lugar e final cancelados) e o artigo es diz "sin campeón general" (BOL3-004, pergunta
  BOL3-D1).
- **Acessos** (bol-2 do pacote): os 3 primeiros de cada ano (4 em 2015, os 2 de cada série) estão na Nacional B ou na Copa
  Simón Bolívar seguinte; em 2016 o Aurora entrou por decisão da ANF (Los Tiempos, 17/09/2016: "Aurora... no clasifica"; depois a
  ANF incluiu Aurora, Always Ready e Ciclón).

## Bloco B — classificação
- **Conferido:** varredura (`revisao/CHI3/varredura_pacote.py bol-3`), D-02 (`revisao/CHI3/d02.py bol-3`), as 5 classificações
  contra os jogos, as tabelas e o 3º lugar.
- **Achado:** BOL3-001 (médio): 2013, o Calleja ganhou o 3º lugar (2-2, pênaltis 3-2) e subiu, mas está em 4º, abaixo do
  Destroyers; a "Disputa do 3º lugar" vem antes da Semifinal no fases.csv (2012-2014). Sem rebaixados: certo (copa de promoção).
- **Ok:** 2015 Royal Pari 1º pelo saldo (+13 x +12 do García Agreda), como a nota da RSSSF; o placar invertido de 2015 (Guaraní 3-1
  Ramiro Castillo) fecha as duas tabelas; 2016 o saldo da série de La Paz (Always Ready 11, Aurora 4) bate com o Los Tiempos.

## Bloco C — jogos
- **Amostra:** os 34 jogos de 2013 (fonte RSSSF) contra a página es da edição, lidos com o leitor da coleta
  (`revisao/BOL3/wiki_x_rsssf.py`): 34 placares iguais; as rodadas 3 a 5 do grupo B com 1 dia de diferença (BOL3-005). 2014: o
  3º lugar da RSSSF igual ao da página es (a final não está nela). 2012, 2014 e 2015 (grupos, fonte Wikipédia): sem 2ª fonte dos jogos (o
  Soccerway não tem a Copa Bolivia; só as tabelas da RSSSF, já usadas pela coleta). 2016: sem jogos; o Los Tiempos tem parte
  (BOL3-006, fonte nova).
- **Varredura:** nenhum clube contra ele mesmo, jogo repetido ou data fora do ano; 2015 Kivón e 23 de Marzo com 2 jogos em
  07/10 (BOL3-005); "Semifinal" como fase em inglês é falso positivo.

## Bloco D — gols e artilheiros
- Sem artilheiros no pacote e 2 gols com autor (2013): nada a conferir pela D-75.

## Bloco E — clubes
- **Conferido:** os 46 clubes contra o banco e os outros pacotes (`revisao/CHI3/clubes_x_banco.py bol-3 BOL`): nenhum homônimo
  de outro país ou cidade juntado; os 6 novos contra os parecidos do banco; o departamento de cada clube contra a lista de
  participantes da RSSSF de 2013.
- **Achados:** BOL3-002 (médio; Enrique Happ: o Real Trópico de Entre Ríos comprou a franquia da Escuela de Fútbol Enrique
  Happ em 2012; pela D-29 a (2) é outro clube; mexe na bol-1 e na bol-2, que já estão no banco), BOL3-003 (médio; ABB é de La
  Paz, como o BOL2-014 aberto), BOL3-010 (baixo; "Escara" de 2014 = "Deportivo Escara" da bol-2? pergunta BOL3-D2).
- **Ok:** "Universitario" pelo grupo (Pando 2012; Cochabamba e Beni 2013, como a RSSSF; Vinto 2016); San Joaquín de
  Guayaramerín à parte do San Joaquín Gota de Oro (a página es liga a "San Joaquín de Guayaramerín"; sem prova de que é o mesmo);
  Mariscal Sucre de Cobija; Stormers de Sucre; 31 de Octubre de 2013 é o de La Paz (RSSSF: "runners-up La Paz").

## Bloco F — painel e documentação
- Sem telas. BOL3-007 (baixo): o texto da competição não diz que os campeões departamentais subiam direto; 2016 como
  "mata-mata" sem fase no fases.csv.

## Defeitos que se repetem
- Ordem do pódio sem o jogo do 3º lugar e fase do 3º lugar antes da semifinal (BOL3-001): vale olhar nas outras copas e
  ligas com "Disputa do 3º lugar".
- Cidade do ABB herdada da bol-1 (BOL2-014): conserto no cadastro comum.

## O que não deu para conferir
- Os jogos de grupos de 2012, 2014 e 2015 (só a Wikipédia); os de 2016 (só tabelas; o Los Tiempos tem parte).

## Perguntas ao Guilherme
- **BOL3-D1:** 2015 e 2016 com campeão (Royal Pari e Destroyers, "declarados" pela RSSSF) como está (A, recomendado) ou sem
  campeão nem vice (B, como o artigo es)?
- **BOL3-D2:** o "Escara" de 2014 é o Deportivo Escara da bol-2? A) juntar (recomendado); B) separados.

Arquivos: `RC6/achados_BOL3.csv` e `RC6/decisoes_BOL3.md` no scratchpad da sessão; scripts e saídas em `revisao/BOL3/` (e os
comuns em `revisao/CHI3/`); páginas baixadas em `data/cache/revisao/BOL3/`; varredura e testes de carga em `RC6/BOL3/`.
