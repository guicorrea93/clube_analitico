# Revisão: Knockout Championship das Ilhas Salomão (`sol-copa`)

Data: 23/12/2026 (1ª revisão, RC6). Revisor: grupo SOLC. Pacote do commit fd6bf7f1 ("Coleta Oceania: Knockout Championship das
Ilhas Salomão (sol-copa)"). Achados `SOLC`: 1 baixo aberto e 1 `nao-e-erro`.

**Resumo.** Pacote certo. As 2 edições (2011 e 2012) e os 24 jogos batem com a RSSSF. A final e as semifinais de 2011 batem com duas
notícias da OFC que a coleta não usou. Os 8 clubes são os da sol-1, com o mesmo nome e a mesma cidade. Só falta uma observação: em
2012 o KOSSA passou pelos gols fora, e o jogo não diz isso (SOLC-001). **A competição não está no site.** O banco local tem a copa
igual ao pacote.

## Pacote, banco e site
- O pacote bate com a ficha: 2 edições, 24 jogos (todos com data), 113 gols, 8 clubes e 16 linhas de classificação.
- Pacote x banco (`revisao/FIJC/pacote_banco.py sol-copa`): edições, campeões, vices e os 24 jogos são iguais.
- Site: https://clubeanalitico.pages.dev/dados/sol-copa.js devolve a página inicial, e não há `painel/dados/sol-copa.js`. Nada está
  no ar.
- Varredura de copa no pacote (`revisao/FIJC/varredura_copa.py sol-copa sol-1`; saída em SCRATCH/RC6/SOLC/varredura.txt): nenhum
  aviso. Cada vencedor joga a fase seguinte e nenhum perdedor segue. A classificação segue a fase alcançada (D-02), com o vencedor
  do 3º lugar em 3º. Não há clube com 2 jogos no mesmo dia nem jogo repetido.
- Datas x cabeçalhos da RSSSF (`revisao/TAHC/datas_cabecalho.py sol-copa`): 24 de 24 iguais.

## A. Edições, finais e fases
- 2011: final Solomon Warriors 1-1 Koloale em 05/06, com prorrogação e 4-2 nos pênaltis. A OFC de 07/06/2011 confirma: "Sunday's
  championship final", 1-1 depois da prorrogação, Warriors nos pênaltis
  (https://www.oceaniafootball.com/archives-12103). As semifinais também batem: Warriors 5-1 Western United na quinta, 02/06, e
  Koloale 2-0 KOSSA "a day earlier", segundo a OFC de 03/06/2011 (https://oceaniafootball.com/archives-12307). Ver **SOLC-002**
  (`nao-e-erro`).
- 2012: final Solomon Warriors 2-0 Western United em 12/08, com 3º lugar Real Kakamora. Isso está na RSSSF e na OFC 15187, as duas
  usadas pela coleta. Não achei 3ª fonte: as páginas da federação (siff.com.sb) dão 404.
- Quartas em ida e volta:
  - 2011, Western United x Malaita Kingz (2-2 e 0-0): passou o Western United, pelos gols fora;
  - 2012, Real Kakamora x Malaita Kingz (4-0 e 1-4): passou o Kakamora, no agregado;
  - 2012, KOSSA x Koloale (4-1 fora e 0-3, 4-4 no agregado): passou o KOSSA, pelos gols fora, mas sem observação (**SOLC-001**).
- O item 7 do recado já foi decidido pelo Guilherme: a Solomon Cup fica fora (escopo de 16/12). Não reabri.

## B. Classificação
- As 16 linhas fecham com a soma dos jogos e seguem a D-02.

## E. Clubes
- Os 8 clubes estão na `sol-1` com o mesmo nome, região e cidade.

## O que não deu para conferir
- A final de 2012 e as quartas dos dois anos com uma fonte fora da coleta.
- Autores dos gols: não foram coletados.

## Perguntas ao Guilherme
- Nenhuma.

Fontes: https://www.rsssf.org/tabless/solom2011.html ; https://www.rsssf.org/tabless/solom2012.html ;
https://www.oceaniafootball.com/archives-12103 ; https://oceaniafootball.com/archives-12307. Scripts: `revisao/FIJC/` (comuns às
quatro copas: varredura_copa.py, pacote_banco.py, gera_csv.py) e `revisao/TAHC/datas_cabecalho.py`.
