# Revisão: Segunda Divisão Samoano-Americana (`asa-2`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo ASA2. Achados com prefixo `ASA2`: 5 no total, sendo 2 baixos abertos e 3
`nao-e-erro`. Revisei o pacote do commit 0c2fd677 (23/12, "Coleta Oceania: fase 3, sete segundas divisões").
**A asa-2 não está no banco local nem no site**: https://clubeanalitico.pages.dev/dados/asa-2.js devolve a página inicial, e
não há `painel/dados/asa-2.js`. O teste de carga deu "asa-2: 4 edições, 102 jogos, 0 clubes novos -> OK".

**Resumo.** Os 4 campeões têm 2ª fonte fora da RSSSF (FFAS, OFC e Samoa News). A FFAS confirma a classificação inteira de
2014 e os 12 x 10 pontos de 2015, que era a dúvida do recado. Ficam dois defeitos pequenos:
- o jogo de 07/11/2015 aparece como W.O., mas foi jogado;
- a regra para os clubes excluídos com resultados anulados não é a mesma da sam-2.

## Pacote (números da ficha)
- Os números conferem: 4 edições, 102 jogos, 448 gols e 13 clubes (todos da asa-1). Não há autores, cartões nem
  artilheiros.
- Varredura (`revisao/ASA2/varredura_pacote.py`, saída `varredura.txt`):
  - "mesmo mando repetido" em 2012: a página repete o mando no returno, e não há fonte de mando;
  - 2013, "jogou e não está na classificação: Black Roses": é o playoff de acesso, que fica fora da tabela pela regra do
    "Desempate". Está certo.

## A. Edições e títulos
- **ASA2-001** (`nao-e-erro`), 2ª fonte:
  - 2012, FC SKBC: OFC, "the Division 2 title for 2012";
  - 2013, PanSa: título da Samoa News ("PanSa crowned champions of FFAS National League D2"). A página respondeu 429 e só o
    título foi lido;
  - 2014, Ilaoa & To'omata: FFAS, com a classificação inteira. O Atu'u Broncos fica em 2º no saldo sobre o Vaitogi, os dois
    com 17 pontos, e a ordem do 4º ao 6º também é a mesma;
  - 2015, Pago Youth: FFAS, "edged Black Roses with 12 points to 10".
  Os vices de 2014 e 2015 também batem. O de 2012 confere com a tabela da Samoa News de 17/11/2012, uma rodada antes do fim.
- **ASA2-005** (`nao-e-erro`), coerência com a asa-1:
  - o Black Roses só aparece nas duas em 2013, pelo playoff, que é fase da asa-2 pelo escopo aprovado;
  - quem sobe está na asa-1 do ano seguinte, e o rebaixado de 2013 joga a asa-2 de 2014;
  - os nomes e as cidades são os da asa-1.
  A data "[Dec 14?]" do playoff ficou com "data aproximada", como no conserto do FIJ1-002.

## B. Classificação
- 2012 e 2013: as tabelas finais fecham com os jogos.
- 2014: a classificação bate com a FFAS. A FFAS ainda dá o saldo do 2º (22-20), que o pacote não tem. É detalhe e não
  virou achado.
- **ASA2-002** (`nao-e-erro`), 2015. Os 12 pontos do Pago Youth não contradizem a derrota de 07/11: a 2ª metade da temporada
  não tem jogos na RSSSF, e a FFAS confirma os números.
- **ASA2-004** (baixa), 2015. O Tafuna Jets, com os jogos anulados, ficou em 5º. Na sam-2 de 2021, a mesma coleta deixou fora
  da classificação os excluídos com resultados anulados. Falta escolher uma regra só.

## C. Jogos
- Não há 2ª fonte dos jogos: o ogol (753) só tem a 1ª divisão, e a Wikipédia não tem os jogos. As notícias da FFAS e da
  Samoa News cobrem rodadas soltas, e não as conferi jogo a jogo.
- **ASA2-003** (baixa): "Black Roses bt Pago Youth" (07/11/2015) foi gravado como W.O. A FFAS diz que o Black Roses
  "wrested the Division 2 FFAS National Cup away from Pago Youth" nesse dia, ou seja, o jogo foi disputado. O "lt" de
  21/10 (Vaitogi x Green Bay) provavelmente é W.O. de verdade.
- Os "n/p" de 2015 (item 7 do recado) estão certos: os 4 jogos do Tafuna Jets ficam anulados, e a tabela da página não os
  conta.

## D. Artilheiros
- Não há na RSSSF. A FFAS dá só o MVP de 2015.

## E. Clubes
- Os 13 clubes e o Vaiala Tongan B são os da asa-1. O "B" de 2014 é coerente, porque o Vaiala Tongan principal jogava a
  Divisão 1. Não há colisões no banco.

## F. Painel
- Não se aplica: não está no banco nem no site.

## O que não deu para conferir
- O playoff de 2012, as rodadas 7 a 9 de 2014 e a 2ª metade de 2015: nenhuma fonte tem.
- A tabela final completa de 2013 numa 2ª fonte.

## Perguntas ao Guilherme
Nenhuma.

## Fontes
- RSSSF, a base da coleta: https://www.rsssf.org/tablesa/amsamoa2012.html a amsamoa2015.html.
- FFAS, a fonte nova:
  - https://www.ffas.as/archives-801 (2014);
  - https://www.ffas.as/archives-765 (2015).
- OFC: https://www.oceaniafootball.com/archives-7797
- Samoa News: https://samoanews.com/node/77809
- Wikipédia en: https://en.wikipedia.org/wiki/2013_FFAS_Senior_League (só a Divisão 1).
