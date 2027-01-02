# Revisão: Campeonato Norte-Coreano (`prk-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS25, prefixo PRK1. Revisei o pacote **do commit 33bc7e5a** (30/12, parte 3 das
pendências de fonte), lido por `git show` e não do disco. O disco é igual ao commit. A liga não está no banco nem no site.

Achados com prefixo `PRK1`: 4 no total.
- 2 médios abertos; 2 `nao-e-erro`.
- Pergunta ao Guilherme: nenhuma.

**Resumo.**
- **Certo:**
  - os 40 campeões (2019/20 abandonada) e os 18 vices;
  - os 2 jogos de 2014 da KCNA;
  - o artilheiro de 2021/22 (duas fontes, sem o número).
- **Errado:**
  - o rebaixamento ficou pela metade. Em 2013 o Myohyangsan cai pela mesma prova que pôs o Kalmaegi em 2018/19 (a Wikipédia),
    e não está marcado;
  - 8 rebaixados conhecidos de edições só com o pódio não aparecem em lugar nenhum.
- **Pode subir pelo 33bc7e5a?** Sim: os dois achados são de rebaixamento em notas e numa linha. Nenhum pódio muda. É a liga
  com menos dados do grupo: quase tudo é só o campeão.

## A. Edições e títulos
- **Campeões:** batem com a lista da RSSSF (nkorchamp) e com a da Wikipédia en (DPR Korea Premier Football League,
  "Performance by club": April 25 22 sem o 1984, Kigwancha 6, Pyongyang City 5, Amnokgang 3, Ryomyong 2, Hwaebul 1,
  Chadongcha 1).
- **Vices:** batem com a RSSSF. A Wikipédia dá o Kigwancha vice em 2011 e o Sobaeksu em 2022-23, mas o artigo da própria
  Wikipédia sobre 2011 dá o Sobaeksu 2º (4 pontos contra 2) e a lista dela também põe o Ryomyong em 2022-23. São erros da lista.
- **3º de 2021/22 e 2022/23:** a página da temporada e a lista de campeões da RSSSF trocam o Amnokgang e o Kigwancha. O
  pacote segue a página, com a nota. Está certo.
- **PRK1-003 (`nao-e-erro`):** a Wikipédia dá o Ryomyong campeão de 2020-21, citando um post de Facebook sobre o Mangyongdae
  Prize. Não é prova nova contra a decisão 1 ("apparently not contested").

## B. Classificação e rebaixados
A RSSSF não marca rebaixados nas tabelas completas (1995, 2012, 2013, 2017/18 a 2019/20). As marcas vêm das notas.
- **PRK1-001 (média):** 2013, o Myohyangsan (10º) está no infobox da Wikipédia ("relegated = Myohyangsan"). O `importar.py`
  o deixa de fora "com só a Wikipédia", mas o Kalmaegi de 2018/19 entrou com a mesma fonte única.
- **PRK1-002 (média):** rebaixados conhecidos em edições sem tabela:
  - pela RSSSF: 2021/22 Jebi ("apparently relegated") e 2022/23 Ponghwasan;
  - pela Wikipédia: 2009 Chadongcha e Wolmido (o único que está na observação), 2014 Ryongaksan, 2015 Chobyong, 2023/24
    Kyonggongopsong e 2024/25 Paekkumsan.
  - No mínimo, a nota; a linha sem posição depende do agente 1.
- 2018/19: o Kalmaegi (12º), e não o Kyonggongopsong (13º), pela Wikipédia ("relegated for unknown reasons"). A 2019/20 da
  RSSSF não o tem. Está certo.

**Ordem (D-247, D-263, D-268; RC5-597).** **PRK1-004 (`nao-e-erro`):** 2012 tem grupos de 8 e 9. Pontos por jogo entre os
eliminados dariam a mesma ordem. O 3º vem da disputa do 3º lugar. Nenhuma temporada tem isento.

## C. Jogos
- **Varredura:** `revisao/PRK1/varredura_pacote.py`, saída `varredura.txt`. Só "na classificação sem jogar" e "fase sem jogos"
  nas edições só com o pódio (esperado), e "pontos fora de ordem" em 2012 (mata-mata) e 2013 (pódio da "Top Final Table", D-74).
- **Amostra:** não há fonte independente dos jogos. O ogol não tem jogos, o Soccerway e o transfermarkt não têm a liga, e a
  Wikipédia e a RSSSF dividem a matriz de 2017/18.
- Os 2 jogos de 2014 têm a prova da KCNA no próprio texto ("Premier league football matches for the DPRK Championships").
- 2013: a coleta conferiu 31 dos 38 jogos com os boletins da KCNA no blog Chollima. Aceito.

## D. Gols e artilheiros
- Só 2021/22 (Choe Ju-song, Wikipédia e SPN, sem o número). Os de uma fonte só estão fora, com nota (D-75). Está certo.

## E. Clubes
- País novo (PRK). Nenhum clube no banco, nenhum homônimo nos outros pacotes.
- Sobaeksu, Ryomyong e Jebi ficam separados do April 25 (todos militares), como decidido.

## F. Painel
- Não se aplica: a liga não está no banco nem no site.

## Fechados por falta de prova (D-266)
- Aceitos: os 7 jogos que faltam em 2013, 2014 e 2016, as tabelas dos anos só com o campeão e o placar de 2017/18. As fontes
  tentadas (KCNA, KCNA Watch, Chollima, national-football-teams) são as que existem; o Soccerway e o transfermarkt não têm a
  liga.

## Arquivos
- Scripts: `revisao/PRK1/varredura_pacote.py` (e `varredura.txt`) e `baixar.py`.
- Usados também: `revisao/MNG1/tabelas_rsssf.py`, `clubes_banco.py` e `homonimos_pacotes.py`.
- Cache: `data/cache/revisao/PRK1/`.
