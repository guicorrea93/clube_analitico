# Revisão: Campeonato Singapuriano (`sgp-1`)

Data: 30/12/2026 (1ª revisão). Revisor: grupo SGP1 (lote 1 da Ásia, RC6). Revisei o pacote **do commit 825d66321**
(26/12, "pendências de fonte: tabelas do GIFFA (1976, 1987, 1993, 1995), 6.930 autores e 786 públicos do
transfermarkt, 2005 Home United 3-3 Balestier"), lido por `git show` e não do disco. O disco é igual ao commit. A liga
não está no banco nem no site.

Achados com prefixo `SGP1`: 9 no total.
- 4 altos, 2 médios, 2 baixos abertos e 1 `nao-e-erro`.
- Perguntas ao Guilherme: 2 (SGP1-D1, SGP1-D2).

**Resumo.**
- **O que está certo:**
  - os 51 campeões e os 46 vices batem com a lista da Wikipédia en;
  - as datas de 2003 a 2025/26: 2.963 de 2.972 iguais ao transfermarkt;
  - os artilheiros: 16 de 18 conferem nome e número;
  - a identidade dos clubes e a ligação com o banco (DPMM, Harimau Muda A, Singapore FA).
- **Problemas:**
  - 1 rebaixado pela repescagem falta, em 1991;
  - 1 rebaixamento anulado aparece marcado, em 1999;
  - faltam vices em 1987 (o título foi decidido numa final), 1988 e 1990;
  - 6 datas herdadas de cabeçalho da RSSSF.
- **Vice de 1988 (pergunta da coleta):** não achei 3ª fonte independente. A recomendação é A, com as confirmações
  parciais (SGP1-D1).

## A. Edições e títulos
**Campeões e vices.** `revisao/SGP1/campeoes_enlista.py` compara com a Wikipédia en "List of Singapore's domestic
football competitions winners", tabelas do 1º nível. A coleta usou a lista da RSSSF para os campeões e a Wikipédia
para os vices de 1975 a 1981.
- 51 de 51 campeões batem, menos 1995. Ali a en dá as Singapore Lions (a seleção), e vale a decisão do Guilherme de
  23/12 (Geylang); não reabro.
- 46 de 46 vices batem. A en tem 3 vices que o pacote não tem:
  - **SGP1-004 (alta):** 1987. A liga em turno único levou os 8 primeiros a um mata-mata "to determine the champions",
    e a final foi Tiong Bahru 2-1 Tampines Rovers (Straits Times de 26/03/1987, pela en "Singapore Football League").
    O pacote não tem vice; a lista da en dá o Police SA, 2º da 1ª fase. Decisão SGP1-D2, com a recomendação A: o
    Tampines, perdedor da final.
  - **SGP1-005 (alta):** 1988, Balestier United, e 1990, Jurong Town, pelas tabelas do GIFFA. Decisão SGP1-D1, abaixo.
- **SGP1-008 (baixa):** a observação de 1988 diz que a RSSSF não tem a página da temporada. A sing88.html existe, mas
  só traz a Presidents Cup.
- **Edições:** 1994 (Perth Kangaroos, convidado, campeão) e 1995 (seleção fora do título) seguem as decisões do
  escopo. Nenhuma edição foi abandonada (D-31).

**Vice de 1988: a 3ª fonte (pedido da tarefa).** Detalhes em `SCRATCH/RC6/decisoes_SGP1.md`.
- O que tentei:
  - RSSSF: sing88 só tem a copa;
  - Wikipédia en: artigos da liga e de 7 clubes, e a busca;
  - NewspaperSG: devolve a página vazia;
  - Web Archive: o artigo do Straits Times de 19/03/1988 só tem cópia com 403;
  - busca na web.
  Nenhuma dá o 2º lugar de 1988 sem passar pelo GIFFA.
- O que confirma o GIFFA por fora:
  - os 8 clubes, pelo Straits Times de 1987 citado na en;
  - o Geylang campeão, pela RSSSF e pelo Straits Times de 19/03/1988;
  - o Tampines Rovers rebaixado em 1988 (artigo do clube na en), que é o 8º e último da tabela.
- Recomendação: **A**, a tabela entra e o Balestier Khalsa fica com o vice. A tabela fecha por inteiro, como as 4 do
  GIFFA que já entraram. A alternativa é B com a D-266.

## B. Classificação, rebaixados e acessos
- **Tabelas:** a coleta já comparou a RSSSF com a Wikipédia en de 1997 a 2025/26 e os jogos com a tabela. Não achei
  fonte de tabela independente que acrescente algo (o transfermarkt calcula a dele pelos mesmos jogos). A amostra
  ficou nos rebaixados, nas datas e nos placares.
- **SGP1-001 (alta):** 1991, o Jurong Town perdeu a repescagem ("Promotion/Relegation Playoff ... Relegated: Jurong
  Town", RSSSF sing91) e não está marcado. Em `importar.py`, a regra "caiu" descarta a nota com "playoff". É o mesmo
  defeito do QAT1-001 e do VIE1-004.
- **SGP1-002 (alta):** 1999, o Hougang United (Marine Castle United) está marcado rebaixado, mas a RSSSF diz
  "Marine Castle United's relegation apparently annulled", e o clube jogou a 1ª divisão de 2000.
- **SGP1-003 (média):** nenhum rebaixado em 1985, 1992, 1994, 1976 e 1979. Em todos, o 9º e o 10º (ou o 7º e o 8º)
  saem da 1ª divisão no ano seguinte. A RSSSF não marca, mas há pistas:
  - 1985: a Wikipédia en dá o 1º e o 2º da 2ª divisão de 1985, que entram em 1986;
  - 1994: o Tampines, campeão da 2ª divisão, entra em 1995.
  Falta a prova de cada um.
- De 1996 em diante não há rebaixamento (a S.League é fechada), menos o 1999 acima. Está certo.
- **Ajustes de pontos** (2003 pênaltis, 2005 Sinchi -3, 2007 Woodlands -6, 2010 e 2011 -5): batem com as notas da
  RSSSF e da Wikipédia.

## C. Jogos e datas
- **Varredura:** `revisao/SGP1/varredura_pacote.py` (cópia do QAT1; saída em `varredura.txt`) achou:
  - "mesmo mando repetido" (1.071), que vem dos 3 e 4 turnos das temporadas de 2001 em diante (esperado);
  - "fase sem jogos" e "na classificação sem jogar" nas 20 edições só com a tabela (esperado);
  - 2014, um "pontos fora de ordem", que é a divisão em dois grupos (esperado).
  - Não achou clube com 2 jogos no dia nem jogo repetido.
- **Datas e placares contra o transfermarkt.** `revisao/SGP1/datas_tm.py` usa as rodadas guardadas pela coleta, que
  conferiu só as datas de 2011 e os placares. De 2003 a 2025/26:
  - 2.972 jogos casados, 2.963 com a mesma data;
  - placares: só os 3 de 2020 que a coleta já explica;
  - **SGP1-006 (média):** em 6 jogos, o transfermarkt e o ogol dão o dia seguinte: 2014-0007, 2019-0083/0084,
    2022-0083 e 2023-0098. Nos casos de 2019 e 2022, a página da RSSSF repete o cabeçalho "[Aug 13]" e "[Aug 20]";
  - em 2005 (2 jogos), só o transfermarkt discorda, e falta 3ª fonte;
  - no 2015-0020, o ogol confirma o pacote.

## D. Artilheiros
`revisao/SGP1/artilheiros_en.py` compara com os artigos das temporadas na Wikipédia en:
- 16 de 18 conferem o nome, e 13 conferem também o número. Em 2008, 2011 e 2012 a en dá só o nome ("Top Scorer
  Award").
- **SGP1-007 (baixa):** em 2003, a en dá Peres de Oliveira 37 e a soma dá 30; em 2002, a en dá 36 "all domestic
  competitions". Pela D-253 fica a soma (cobre 95% ou mais), com nota.

## E. Clubes
- **Banco (`revisao/SGP1/clubes_banco.py`):** juntam DPMM (8796, BRU), Harimau Muda A (8798, MAS) e Singapore FA
  (8832, SGP), com o mesmo país e a mesma cidade da mas-1. Está certo.
- **Warriors:** no banco só existe como nome antigo do Michau Warriors (RSA), em `clube_nome`. O carregador junta
  pelo nome e pelo país, então não junta (SGP1-009, `nao-e-erro`).
- **Identidade:** Lion City Sailors = Police; Tanjong Pagar = Tiong Bahru; Balestier Khalsa = Balestier United;
  Warriors = SAFSA. Bate com a lista da en, que dá os nomes de época em todos os anos. Os convidados estrangeiros
  têm o país deles.

## F. Painel
A liga não está no banco nem no site: não há tela para conferir.

## Perguntas ao Guilherme
- **SGP1-D1:** vice de 1988 (Balestier Khalsa) e de 1990 (Jurong FC) pelas tabelas do GIFFA? Recomendação: A.
- **SGP1-D2:** vice de 1987, o Tampines Rovers, perdedor da final que decidiu o título? Recomendação: A.

Detalhes em `SCRATCH/RC6/decisoes_SGP1.md`.

## Arquivos
`revisao/SGP1/`:
- `campeoes_enlista.py` (`.txt`), `datas_tm.py` (`.txt`), `artilheiros_en.py` (`.txt`);
- `clubes_banco.py`, `varredura_pacote.py` (`varredura.txt`), `baixar.py`, `gera_csv.py`.

O cache fica em `data/cache/revisao/SGP1/`: a Wikipédia en, a RSSSF sing88 e singchamp, e o CDX do Web Archive.
