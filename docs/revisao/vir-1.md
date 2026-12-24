# Revisão: Campeonato Virginense Americano (`vir-1`)

Data: 24/12/2026 (1ª revisão). Grupo VIR1. Pacote revisado: `970f7a5d` (22/12). **Não está no banco local nem no site.**

**Resumo.** É uma liga de dado mínimo: quase todas as edições são o quadrangular final, com 4 jogos.
- Os 18 campeões e vices batem com a Wikipédia en, que é cópia da RSSSF. A exceção é a temporada do 1º título.
- O defeito real é o artilheiro pela contagem de gols de 4 jogos (**VIR1-001**, médio).
- São 3 achados: 1 médio, 1 baixo e 1 `nao-e-erro`.

## Pacote
- 19 edições, 150 jogos (132 com placar e 15 "n/p" da 2019/20), 18 clubes, 74 gols com autor e 5 linhas de artilheiro. O
  recado fala em "1 artilheiro"; as outras 4 linhas vêm da contagem.
- Teste de carga: `vir-1: 19 edições, 150 jogos, 18 clubes novos -> OK`.
- Varredura (`revisao/VIR1/varredura.txt`): só aparece a 1997/98, que não tem jogos.
- Pontos: as 79 linhas completas fecham.

## A. Edições e títulos
- Campeões e vices (VIR1-003, `nao-e-erro`): 18 de 18 iguais aos da Wikipédia en (USVISF Premier League). A en cita a RSSSF,
  então é a mesma linhagem.
- **VIR1-002** (baixa): o 1º título (MI Roc Masters, vice Helenites) está em 1997/98. A lista marca "1997/98?", e a en o põe em
  1998–99, com 1997–98 "not played". A observação da edição não diz que a temporada é incerta.
- 2019/20 está sem campeão e sem vice (D-31).

## B. Classificação
- A tabela de 2018/19 bate com a da Wikipédia en em 5 de 8 linhas. As outras 3 diferenças não são erro:
  - uma é nome: Prankton United = Prankton;
  - as outras duas vêm do W.O. Rovers x Raymix. O pacote grava esse jogo sem placar, e a classificação conta os 3 gols da página.

## C. Jogos
- Sem 2ª fonte: o ogol não tem a liga, e a Wikipédia só tem a tabela de 2018/19.
- Os "bt" (3º lugar de 2006/07) estão como W.O., com a observação. É o caso LCA1-007, que está com o agente 1.

## D. Artilheiros
- **VIR1-001** (médio): três edições têm artilheiro pela contagem dos gols com autor, e cada uma tem só 4 jogos (ou 2). A regra
  do PAN1-007 pede 10 jogos ou mais, e a D-75 pede duas fontes.
  - 2008/09: Charlery, 3 gols;
  - 2013/14: Daniel, 2 gols;
  - 2015/16: Rogers e Smith, 3 gols cada.
- 2018/19, Bascome com 30 gols: só a RSSSF tem. A Wikipédia en deixa o artilheiro em branco.

## E. Clubes
- Homônimos com o país:
  - "Rovers (Ilhas Virgens Americanas)";
  - "Haitian Stars (Ilhas Virgens Americanas)", diferente do das Ilhas Virgens Britânicas (vgb-1).
- Nenhuma colisão pela D-35.
- O recado pede para olhar estes casos. Não achei fonte nova para nenhum:
  - o Positive Vibes Victory, que pode ser a fusão;
  - Haitian Stars x Haitian Victory;
  - o "[1-4?]" de 2004/05.
- País novo: VIR (Ilhas Virgens Americanas). Não tem bandeira (é do agente 1).

## F. Painel
- Não se aplica.

## Fontes
- RSSSF: https://www.rsssf.org/tablesu/usamaagdchamp.html
- Wikipédia en, em cache em `data/cache/revisao/VIR1/`:
  - https://en.wikipedia.org/wiki/USVISF_Premier_League ;
  - https://en.wikipedia.org/wiki/2018%E2%80%9319_U.S._Virgin_Islands_Premier_League .
