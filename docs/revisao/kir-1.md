# Revisão: Campeonato Kiribatiano, o Te Runga (`kir-1`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo KIR1. Achados com prefixo `KIR1`: 14 no total, sendo 1 alto, 5 médios e 4 baixos
abertos e 4 `nao-e-erro`. Revisei o pacote do commit 823027d5 (22/12, "Coleta Oceania: Te Runga de Kiribati (kir-1); fase 1
concluída"). **A kir-1 não está no banco nem no site**: https://clubeanalitico.pages.dev/dados/kir-1.js devolve a página
inicial, e o país KIR não está no banco. Nada está no ar.

**Resumo.**
- **O que bate:** os campeões e as finais batem com a RSSSF; as Wikipédias a copiam, e não há fonte independente.
- **O que a coleta pediu para olhar:**
  - 2025 (DJ Joren Trading): é o escopo aprovado, e não há prova nova. Mas a junção do TUC de 2025 com o TUC histórico foi
    decisão do agente e contradiz a nota da própria RSSSF (pergunta KIR1-D1);
  - 2014 fora: está certo, porque a RSSSF mostra que o Christmas nem estava no mata-mata;
  - os vices da Wikipédia: sem fonte, e ela erra onde dá para conferir (2023);
  - a KIFF Pro League 2026: não está no pacote, certo.
- **Os problemas são de leitura da página:**
  - **W.O. sem vencedor (alto):** o "w/o" e o "awd" sem placar viram derrota dos dois e invertem o 3º lugar de 2017;
  - **jogos:** 2 jogos de 2006 somem por causa do "(!)", e há um jogo repetido de 2006 contado no grupo;
  - **classificação:** faltam os eliminados nos grupos em 2010 e 2019;
  - **forma:** o aviso de "jogos incompletos" está no lugar errado, e há notas perdidas.

## Pacote
- Números conferidos com os CSVs: 17 edições (8 só com o campeão), 431 jogos, 2.021 gols, 50 times, nenhum artilheiro nem cartão.
- Teste de carga, rodado de novo hoje: "17 edições, 431 jogos, 50 clubes novos -> OK" (`SCRATCH/RC6/KIR1/testar_carga.log`).
- Varredura adaptada ao pacote (`revisao/KIR1/varredura_pacote.py`; saída `varredura.txt`):
  - 2010 e 2019, "pontos != V*pv+E": é o pontos_vitoria vazio (**KIR1-007**);
  - 2013, BTC e Arorae com 2 jogos em 03/10: data herdada (**KIR1-008**);
  - 2004, Onotoa x Marakei duas vezes: o anulado ("n/p") e o jogo de novo, certo;
  - 2006, Makin x Nikunau duas vezes: o W.O. e o "rematch" (**KIR1-003**);
  - os "pontos fora de ordem": são a fase alcançada (D-02).
- Soma dos jogos x tabelas publicadas (`revisao/KIR1/soma_tabelas.py`; saída `soma_tabelas.txt`): fecham em 2004, 2013 e 2017.
  Não fecham em 2006 (KIR1-002, KIR1-003), 2023 e 2025 (KIR1-001).

## A. Edições e títulos
- As 17 edições são as da lista kirichamp. Fora 2014 e os anos sem torneio, como no escopo.
- Campeões:
  - RSSSF: 17 de 17, salvo 2025, que é a escolha do escopo (**KIR1-011**, `nao-e-erro`);
  - Wikipédia de (lista até 2025): 16 de 17 (2025: TUC, copiando a RSSSF);
  - Wikipédia en (até 2023): 16 de 16;
  - Wikipédia fr: desatualizada e diferente em quase tudo (1998 South Tarawa, 1999 Bank of Kiribati, 2001 Arorae), sem fonte.
    Não serve.
  Não achei fonte independente: nem a federação nem a imprensa local aparecem na busca.
- **2025** (o que a coleta pediu): a lista da RSSSF dá "Tarawa Urban Council 3-2 Betio Town Council", e a página kiri2025 diz
  "DJ Joren Trading = Tarawa Urban Council = TUC; SB Rainbow = Betio Town Council = BTC". O escopo de 22/12 ficou com o DJ Joren
  como clube, e isso está registrado (pedidos-oceania, item 5). O que não foi decidido por ele é a identidade dos outros
  times de 2025 (**KIR1-006**, médio, decisão KIR1-D1):
  - o "TUC" / "Teinainano Urban Council FC [Goodlife II]" do Pool D foi juntado ao Tarawa Urban Council das seleções;
  - o "Marakei FC" e o "Nonouti FC" foram juntados às seleções das ilhas, mas o "Keangini Makin" ficou à parte.
- **2014** (**KIR1-012**, `nao-e-erro`): a Wikipédia dá o Christmas. A kiri2014 tem o Kiritimati no "Pool E (Line Group) ...
  separate tournament", e o mata-mata é "between group winners Pool A-D". O Christmas não podia ser campeão.
- **Vices da Wikipédia de 1987-2009** (**KIR1-013**, `nao-e-erro`): não têm fonte e ficam só na observação, certo. Onde dá para
  conferir, a Wikipédia erra: dá o TUC vice de 2023, mas a final foi "BTC 3-2 Nonouti" e o TUC ganhou o 3º lugar.
- **KIFF Pro League 2026** (**KIR1-014**, `nao-e-erro`): sem campeão (a 2ª fase não tem data), e o pacote não tem 2026. Ela só
  deve entrar quando tiver campeão (fevereiro a maio de 2027).

## B. Classificação
- **KIR1-001** (alto): 5 jogos "awd" sem placar, sem vencedor e sem nota. A classificação calculada conta os 5 como derrota
  dos dois:
  - 2017, 3º lugar "Abemama w/o Butaritari [Butaritari dns]": o Abemama é o 3º, e o pacote põe o Butaritari em 3º e o
    Abemama em 4º;
  - 2006 Makin w/o Nikunau; 2023 Maiana awd Kiritimati ("awarded 3-0"); 2025 Kawai ae Boou awd Tarawaitea ("awarded 2-0") e
    Nooto awd SB II ("awarded 0-2"). As tabelas da RSSSF contam esses placares.
  A causa está no leitor comum: o "w/o" vira "awd" sem lado (a armadilha já anotada para Tonga 1990).
- **KIR1-004** (médio):
  - 2010: a classificação tem só os 16 do mata-mata. Faltam os 6 eliminados nos grupos (Tamana, Kuria, Tabiteuea South,
    Abaiang, Banaba e Teraina), que estão nas tabelas da kiri2010. As linhas sem gols não são lidas, e as tabelas publicadas
    têm 8 de 22 linhas;
  - 2019: só os 8 das quartas, de 23 participantes listados.
- **KIR1-005** (médio): o formato de 2010 e 2019 termina em "(jogos incompletos)". O painel só marca a edição como incompleta
  se o formato começar por "jogos incompletos".
- **KIR1-007** (baixo): pontos_vitoria vazio em 2010 e 2019 (as tabelas são 3-1-0).
- D-02: nos mata-matas, o 3º lugar sai do jogo do 3º lugar em 2004, 2006, 2013 e 2023 (em 2017, não: KIR1-001). Em 2010 e
  2019 o jogo do 3º lugar não tem resultado, e valem os pontos.

## C. Jogos e datas
- **KIR1-002** (médio): em 2006 faltam "Tarawa Urban Council 1 19-2 (!) Tabiteuea South" e "Betio Town Council 26-4 (!)
  Teraina". O "(!)" quebra a leitura da linha. São as duas maiores goleadas da liga, e as tabelas dos grupos A e B não fecham
  sem elas. Na Oceania, só a kiri06 tem esse caso.
- **KIR1-003** (médio): o "Rematches [Sep 2] Makin 9-1 Nikunau" de 2006 entrou na fase de grupos, sem grupo, e conta na
  classificação. A tabela da RSSSF não o conta.
- **KIR1-008** (baixo): o 3º lugar de 2013 herdou a data das semifinais (03/10).
- **KIR1-009** (baixo): os 3º lugares "bt" de 2006 e 2013 viraram "wo" (CIV1-014; o mesmo que o TUV1-003).
- **KIR1-010** (baixo): notas da página perdidas:
  - 2004 "[by default]";
  - 2013 "[result inferred from footage]";
  - 2019 "[Makin on pen]": o empate das quartas fica sem quem passou;
  - 2025 "[as reported on match sheet; included as 5-3 / 7-0 in reported standings]".
  As tabelas publicadas não têm grupo em 2006, 2013, 2017, 2023 e 2025, nem as linhas "Arorae 1/2" (2004) e "Tarawa Urban
  Council 1/2" (2006).
- Não há 2ª fonte para os jogos. A plataforma Comet do site da Fiji FA não tem Kiribati, e a busca não achou notícias da
  federação.

## D. Artilheiros
- Só a RSSSF dá: 2004 Atiino Baraniko (BTC), 15; 2006 Bebe Tureiaa (BTC), sem número. Pela D-75 não entram (KIR1-014).

## E. Clubes
- 50 times. Nenhum colide com clube de outro país (`revisao/KIR1/homonimos.py kir-1`).
- "Christmas" = Kiritimati e "Buratitari" = Butaritari, certo. Os segundos times ("Tarawa Urban Council 2", "Arorae 2") estão à
  parte.
- 2025: ver KIR1-006. Os times de 2025 não têm cidade nem região; os nomes da página trazem a vila ("Borotiam (Abaiang)").

## F. Painel
- Não se aplica: a kir-1 não está no site. Pela regra de 16/12, ela só deve entrar depois do KIR1-001. Para a carga: país
  novo KIR (falta a bandeira).

## Perguntas ao Guilherme
1. **KIR1-D1** Kiribati 2025: os times de clubes (o TUC "Goodlife II", o Marakei FC e o Nonouti FC) ficam à parte das seleções
   das ilhas? (rec.: A, todos à parte, como o Keangini Makin e o DJ Joren; KIR1-006)

Detalhes e provas: `SCRATCH/RC6/achados_KIR1.csv`, `SCRATCH/RC6/decisoes_KIR1.md` e `revisao/KIR1/`.

## Fontes
- RSSSF (base): https://www.rsssf.org/tablesk/kirichamp.html e kiri<ano> (cópias em `data/coleta/kir-1/rsssf/`).
- Wikipédia:
  - https://en.wikipedia.org/wiki/Kiribati_National_Championship ;
  - https://de.wikipedia.org/wiki/Kiribati_National_Championship ;
  - https://fr.wikipedia.org/wiki/Championnat_des_Kiribati_de_football.
  Cache em `data/cache/revisao/KIR1/`.
- Sem resultado: buscas por notícias do Te Runga de 2025 (KIFF, imprensa local).
