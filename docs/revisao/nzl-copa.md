# Revisão: Chatham Cup (`nzl-copa`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo NZLC. São 21 achados com o prefixo `NZLC`: 3 altos, 9 médios e 7 baixos abertos,
mais 2 `nao-e-erro`. Revisei o pacote do commit cb2070ad (23/12, "Coleta Oceania: nzl-1 de 2026 e Waterside Canterbury =
Woolston (nzl-copa)"). Ele junta as três partes (e5a7c3af, 89b2c888 e 14a3c3a7) e as correções 88c708c3, 7371f691 e cb2070ad.

**Banco e site.** O banco local não tem só a parte 1: tem a Chatham Cup inteira (98 edições, 8.360 jogos), igual ao pacote de
16/12 (14a3c3a7). Faltam as correções de 22 e 23/12 (NZLC-019). **A nzl-copa não está no site**:
https://clubeanalitico.pages.dev/dados/nzl-copa.js devolve a página inicial e não há `painel/dados/nzl-copa.js`. Nada desta
revisão está no ar.

**Resumo.** Os títulos e a leitura das fontes estão certos:
- campeões e vices das 98 edições batem com três fontes que a coleta não usou para o campeão (Wikipédia en, fr e de);
- relendo as fontes linha a linha, os placares de 5.711 jogos batem com a RSSSF e os de 4.748 com a Wikipédia, sem nenhuma
  diferença sem explicação.

Os problemas estão na interpretação dos dados:
- **clubes:**
  - dois clubes de Wellington juntados em 1965-1967 (**NZLC-001**, alto);
  - homônimos de outras regiões juntados (NZLC-002);
  - nomes automáticos duplicados (NZLC-006);
- **W.O.:**
  - 30 W.O. gravados como vitória por 2-0 (NZLC-003);
  - um W.O. invertido em 1978 (NZLC-004);
- **1929:** um jogo regional ficou na fase "Final" (**NZLC-007**, alto);
- **1952:** título dividido tratado como "sem campeão" (**NZLC-008**, alto; pergunta ao Guilherme);
- **identidades antigas:** três casos com prova de continuidade (perguntas ao Guilherme).

## O que mudou desde a carga (banco x pacote)
Comparação em `revisao/NZLC/pacote_banco_site.py` (saída `.txt`). Os jogos são casados por temporada, fase, data, clubes e
placar. O banco é idêntico ao pacote de 14a3c3a7 (0 diferenças). Em relação ao pacote atual:
- **85 jogos mudaram, todos só de clube.** Nenhum placar, data ou fase mudou:
  - Courier Rangers: 26 jogos (1968, 1972-1981), antes no Christchurch Rangers (88c708c3);
  - FC Nelson: 28 jogos (2011-2026), antes no Nelson Suburbs, com 9 jogos dele contra ele mesmo (7371f691);
  - Woolston: 8 jogos de 1964-1968 (antes no Waterside Canterbury, cb2070ad) e 7 de 2002-2006 (antes no Woolston WMC);
  - Christchurch City (o da nzl-1): 5 jogos de 2000-2001, antes no Christchurch City AFC;
  - Red Sox Riverside: 5 jogos de 2002-2004, antes no "Red Sox";
  - Tauranga City: 3 jogos de 2000;
  - Queenstown Rovers: 3 jogos de 2009-2010.
- **Classificação:** 1.582 linhas diferentes. Em 88 mudam os números (os clubes acima); nas outras 1.494 só muda a posição, por
  causa do clube a mais.
- **Iguais:** campeões, vices, observações das edições e os 4.501 gols com autor.
- **Teste de carga** (`coleta/comum-oceania/testar_carga.py`, numa cópia do banco, apagada depois): `nzl-copa: 98 edições,
  8360 jogos, 2 clubes novos -> OK`. O carregador apaga 4 clubes sem jogo: Queenstown, Tauranga City United, Waterside
  Canterbury e Woolston WMC.

## A. Edições e títulos
- **98 edições**: 1923-2026, sem 1937, 1941-1944 e 2020, como na Wikipédia en, que dá o motivo de cada ausência.
- **Campeões e vices** (`revisao/NZLC/finais.py`, saída `finais.txt`). As fontes estão em `data/cache/revisao/NZLC/`:
  - campeões contra a lista da Wikipédia en "Chatham Cup": 98 de 98 iguais (1952 conta como dividido);
  - campeão e vice contra a Wikipédia fr (palmarès com placar, prorrogação e pênaltis): 97 de 97 iguais. As 9 diferenças do
    script são só grafia ("Tech Old Boys" = Christchurch Technical, "Thistle (Auckland)", "YMCA");
  - campeão e vice contra a Wikipédia de (tabela das finais até 2023): 94 de 94 iguais.
- **Placar da 1ª partida da final**, contra a Wikipédia fr: 93 de 94 iguais. Em 2005 a fr dá 5-1; a RSSSF e a de dão 2-1, como o
  pacote (NZLC-021). Em 1963 a de dá 4:1; a coleta já corrigiu para 3-1 com duas fontes.
- **Jogos repetidos da final** (1970; 1972, com dois; 1983, em 20/09, como na RSSSF): conferem. **Finais de ida e volta**
  (1986, 1987 e 1988, esta decidida pelos gols fora): conferem.
- **Pênaltis** (1990, 2001, 2006, 2007, 2017, 2018, 2023 e 2024): conferem.
- **Prorrogação:** todas as finais com "aet" na RSSSF nzcuphist estão marcadas, menos a de 1947 (**NZLC-012**). A de 2004 foi
  decidida por gol de ouro (asdet).
- **1952 (NZLC-008, pergunta NZLC-D2).** A edição está como "sem campeão (D-31)", mas todas as fontes dão a taça dividida entre o
  North Shore United e o Western. É o caso da D-07 (dois campeões), não o da D-31. A decisão de 16/12 está registrada no recado
  da parte 1 (item 5). Registrei como pergunta porque ela contraria a D-07.

## B. Classificação (pela fase alcançada, D-02)
A varredura de copa (`revisao/NZLC/varredura_copa.py`, saída `varredura.txt`) leu todas as edições:
- campeão em 1º e vice em 2º em todas;
- posições sem repetição nem buraco;
- ordem pela fase alcançada (D-02) e "alcançou:" igual à última fase jogada em todas as linhas;
- V+E+D = jogos;
- todos os clubes que jogaram estão na tabela;
- 1952 sem tabela (D-31, como foi decidido).

Os erros de classificação vêm dos jogos e dos clubes:
- **1929:** o Auckland Thistle e o Auckland YMCA aparecem em 3º e 4º como finalistas (NZLC-007);
- **1965:** o "Wellington United" ficou com a semifinal do Diamond (NZLC-001);
- **homônimos somados** (NZLC-002), **nomes duplicados** (NZLC-006) e o **W.O. invertido de 1978** (NZLC-004).

## C. Jogos
- **Números:** 8.360 jogos, 36.782 gols e 4.501 gols com autor, como na ficha. Nenhum jogo tem autores acima do placar.
- **Releitura das fontes** (`releitura_rsssf.py`, `releitura_wiki.py`). Cada jogo do pacote foi relido na linha da fonte que ele
  cita (`fonte_id`):
  - RSSSF: 5.711 iguais, 6 diferentes explicados na observação, 15 sem placar;
  - Wikipédia: 4.748 iguais, 13 explicados.

  Ou seja, a leitura e o casamento das três fontes estão certos. Não achei uma 4ª fonte de jogos em lote: o ogol não tem página
  da copa e o transfermarkt deu 404.
- **W.O. (NZLC-003).** Em 30 jogos a RSSSF dá "wbd"/"lbd"/"w/o" e o pacote tem uma vitória normal por 2-0 (3-0 em 2023), o
  registro convencional do Ultimate NZ Soccer: a RSSSF nz05 diz "recorded as a 2-0 win". Pela D-15/D-59, W.O. não tem gols.
  Um deles é o caso de 1969 do recado: a RSSSF e o UNZS falam do mesmo confronto, não de dois jogos (NZLC-021). A lista está em
  `revisao/NZLC/wo_como_placar.txt`.
- **1978 (NZLC-004).** O W.O. está invertido: o Courier Rangers é que usou o jogador irregular, e o jogo foi repetido (Mt
  Wellington 1-0).
- **Vencedor que não bate com a fase seguinte (NZLC-005):**
  - 1979: é o Porirua City, não o Porirua United;
  - 1987: "Massey University bt Red Sox", e o pacote dá 1-2;
  - 1989, 2000, 1964, 1972 e 1999: casos a conferir.
- **Decisões fora de campo sem "awd"** e 2013-0021 (os dois desclassificados) contado como vitória: NZLC-016.
- **Datas:**
  - quartas de 2023 em 2022 (**NZLC-013**, a Wikipédia erra o ano);
  - finais sem data em 2022, 2023 e 2024 ({{Start date}}), 1992 e 2015, e uns 10 jogos com dia e mês sem ano: NZLC-014;
  - nenhuma data mal formada, nenhum clube com 2 jogos no mesmo dia, nenhum jogo repetido igual.
- **Grupo de região herdado** nas fases nacionais: 266 jogos de 1979-2007 (NZLC-017).
- **Empates sem quem passou:** escanteios de 1962 e jogo repetido de 1976 (NZLC-018).
- **Partes 1 e 2, pelo recado:**
  - 1923, Oamaru Rangers 0-7 Seacliff: a Wikipédia cita o jornal e explica por que os registros da NZFA omitem o jogo (fica,
    NZLC-021);
  - as outras finais das ilhas que divergem já estão explicadas no relatório da coleta. Não reabri.

## D. Gols e autores
- Sem artilheiros (o pacote não tem), como diz a ficha.
- **Cartão lido como gol em 2023 (NZLC-015).** Os jogadores com {{yel}} entram no `gols_texto`. Como os nomes passam do placar,
  104 jogos de 2023 ficaram sem autores: são 103 gols com autor, contra 546 em 2021 e 539 em 2022.
- **1986:** o gol do Ferris está do lado errado na 1ª final.

## E. Clubes
- **Correções de 23/12 (NZLC-020, `nao-e-erro`):**
  - nenhum clube joga contra ele mesmo;
  - o FC Nelson está separado, com o jogo de 2014 "FC Nelson 0-3 Richmond Athletic" como na RSSSF nz2014;
  - Waterside Canterbury e Woolston WMC estão no Woolston (a Wikipédia "Cashmere Technical" confirma: "formed in 1951 as
    Waterside ... changed to Woolston Working Men's Club in 1969");
  - Christchurch City de 2000-2001, Queenstown Rovers, Red Sox Riverside e Tauranga City usam os nomes da nzl-1 e da nzl-2.
- **Identidades x nzl-1 e nzl-2** (`revisao/NZLC/identidades.py`, saída `.txt`): os clubes comuns às três têm o mesmo nome. As
  grafias diferentes que sobram estão só na copa (NZLC-006). Nenhum nome colide com clube de outro país no banco.
- **Clubes juntados:**
  - **NZLC-001, Diamond e Wellington United (1965-1967).** O conserto da parte 2 juntou dois clubes que jogavam ao mesmo
    tempo. Quem continua é a pergunta NZLC-D1;
  - **NZLC-002, homônimos de outras regiões:** Western Suburbs de Wanganui, Shamrock de Napier, Eastern Suburbs de Whangarei,
    Western de Taranaki, Central SC de Nelson e Central de Blenheim. O sufixo de região da fonte se perde em `limpa()`.
- **Nomes automáticos duplicados (NZLC-006):** "Western Subrubs", "Marist Palm. North", "Petone Wests", "Northern Heart" e
  "Island Bay United Marist" (a nota grudada no nome). Há mais seis prováveis.
- **Identidades antigas que a Wikipédia liga a clubes atuais** (o recado pediu para olhar). Ficaram separadas, mas há prova:
  - **NZLC-009:** o Hospital (1935) é o Western Suburbs, troca de nome em 1956 (pergunta NZLC-D3);
  - **NZLC-010:** a Tramurewa (1931) é o Manurewa, troca de nome em 1959, e a Tramways (1929) entrou na fusão (pergunta
    NZLC-D4);
  - **NZLC-011:** o FC Nelson (2011) assume o título de 1977 do Nelson United (pergunta NZLC-D5).
- **Fusões que não reabri** (D-29 a 4, sem prova de que a história foi assumida): Swifts e Waterside, que viraram o Waterside
  Karori; Woolston Technical (2007); Cashmere Technical (2012), que diz ter ganho a copa "também como Christchurch Technical Old
  Boys"; Mt Albert-Ponsonby; Bay Olympic; Three Kings United.
- **Escudos:** a copa não está no painel e não há folha de escudos. Fica para depois da carga.

## F. Painel
Não há tela para ver: a nzl-copa não está no site nem em `painel/dados/`.

## O que não deu para conferir
- datas e placares por uma 4ª fonte em lote (ogol e transfermarkt não têm a copa);
- os casos "a conferir" do NZLC-005 (precisam do Papers Past);
- autores contra outra fonte;
- escudos e telas (sem painel).

## Perguntas ao Guilherme
Em `decisoes_NZLC.md`:
- **NZLC-D1:** qual dos dois clubes de 1965-1967 continua como o Wellington United? Recomendo a linha do Diamond;
- **NZLC-D2:** 1952 tem dois campeões (D-07) ou nenhum? Recomendo dois;
- **NZLC-D3:** o Hospital é o Western Suburbs? Recomendo sim;
- **NZLC-D4:** a Tramways e a Tramurewa são o Manurewa? Recomendo pelo menos a Tramurewa;
- **NZLC-D5:** o FC Nelson continua o Nelson United? Recomendo sim; muda também a nzl-1 e a nzl-2.

## Fontes
- https://en.wikipedia.org/wiki/Chatham_Cup
- https://fr.wikipedia.org/wiki/Coupe_de_Nouvelle-Z%C3%A9lande_de_football
- https://de.wikipedia.org/wiki/Chatham_Cup
- Wikipédia en dos clubes: Wellington_United, Western_Suburbs_FC, Manurewa_AFC, FC_Nelson, Cashmere_Technical
- https://www.rsssf.org/tablesn/nzcuphist.html e as páginas nzAA da RSSSF (as da coleta, relidas)
- Ultimate NZ Soccer (as páginas da coleta, relidas)

Scripts em `revisao/NZLC/`: `baixar.py`, `pacote_banco_site.py`, `finais.py`, `varredura_copa.py`, `wo_rsssf.py`,
`releitura_rsssf.py`, `releitura_wiki.py`, `homonimos.py`, `identidades.py`, `procura.py`, `gera_csv.py`, com as saídas `.txt`.
