# Revisão: Campeonato Granadino (`grn-1`)

Data: 24/12/2026 (1ª revisão). Revisor: grupo GRN1. São 17 achados com o prefixo `GRN1`: 3 altos, 5 médios e 4 baixos abertos, e
5 `nao-e-erro`. Revisei o pacote do commit 56be6d25 (23/12, "Coleta CONCACAF: pendências da revisão (reconferência de 15/12 e adendos
de 16/12)"; o anterior é o cce1f03a, da coleta). **A grn-1 não está no banco nem no site**: não há competição `grn-1` em
`db/futebol.db`, nem o país GRN, nem `painel/dados/grn-1.js`, e https://clubeanalitico.pages.dev/dados/grn-1.js devolve a página
inicial. Nada desta revisão está no ar.

**Resumo.** Os títulos, as tabelas e os placares estão certos:
- os 30 campeões são os da lista da RSSSF, e as 3 diferenças com a Wikipédia en estão certas no pacote (1996, 2010, 2019/20);
- 51 de 51 linhas iguais às tabelas da Wikipédia en (2014 a 2018/19);
- 768 de 773 placares iguais ao ogol (2008 a 2021/22), que a coleta baixou e só usou para os escudos.

Os problemas estão nos **rebaixados** (faltam 8 e sobra 1: GRN1-001 e GRN1-002, altos), no **ano das datas de 2021/22** (40 jogos um
ano depois, GRN1-003) e nos defeitos comuns de sempre: empates "drw" fora (GRN1-004), a 2016 com fases fora da D-02 (GRN1-005),
artilheiro com duas fontes que falta (GRN1-007) e o homônimo Honved/Honvéd (GRN1-008). Uma pergunta ao Guilherme: o título de 2016
(GRN1-D1).

## Pacote (números da ficha)
- A ficha confere com os CSVs: 35 edições (10 sem jogos), 1.635 jogos (1.602 com placar), 35 clubes, 0 gols com autor, 0
  artilheiros, 36 rebaixados em 17 edições.
- Varredura de tela adaptada ao pacote (`revisao/GRN1/varredura_pacote.py`, cópia da LCA1; saída em `SCRATCH/RC6/GRN1/varredura.txt`):
  - não há clube contra ele mesmo, jogo repetido, clube com 2 jogos no mesmo dia, posição repetida nem campeão fora do 1º;
  - "na classificação sem jogar" e "num_clubes x classificação" nas 9 edições só com o campeão e em 1986/2001 (só a tabela): esperado;
  - 2002 (5 jogos da 1ª rodada, classificação só com o campeão) e 2009 (3 jogos, sem tabela): esperado, como diz o recado;
  - "data fora dos anos da edição" em 2010: 3 jogos de janeiro de 2011 (**GRN1-011**, baixa);
  - 9 pares com o mesmo mando repetido (1999, 2003, 2005, 2015, 2016, 2017/18): estão assim na RSSSF, e o ogol repete os de 2016.
- Linhas de jogo da RSSSF que somem (`revisao/GRN1/cc_linhas.py`, lê as páginas com o `texto()` da coleta): 25 linhas no trecho da 1ª
  divisão. 18 são "-" (sem resultado) e 1 "ppd", certas fora. Ficam 6 "drw" (**GRN1-004**). O "abd" de 2013 é o jogo que depois foi
  dado (awd). Os "bt"/"lt" entram como "wo" com a observação "vitória do X sem placar conhecido" (os 6).

## A. Edições e títulos
- 35 edições: os 30 títulos da lista (`grenadachamp.html`) e as 5 sem campeão com página (2004, 2009, 2010, 2016, 2019/20), como o
  escopo A de 16/12. Sem edição os "not known" (o `grenada83` só tem a lista dos clubes da Division One, sem campeão).
- Campeões contra a Wikipédia en (https://en.wikipedia.org/wiki/GFA_Premier_League, "Previous winners"): 24 de 27 iguais nos anos que
  ela tem (ela não tem 1962, 1975/76 e 1982, só a RSSSF). As 3 diferenças estão certas no pacote (**GRN1-013**, `nao-e-erro`):
  - 1996: a en diz Barba Super Stars, mas o Barba foi o campeão da liga regional de Carriacou de 1996 ("Barba Super Stars were last
    season's champions", `grenada97`, seção "Carriacou Regional League"). A pista do recado ("[or Barba Super Stars ?]") se resolve
    pelo QPR;
  - 2010: a en diz Paradise, e a página da temporada diz "no champions were declared but prize money was distributed on league
    position" (`grenada2010`);
  - 2019/20: a en diz Hurricanes, que ganhou a GFA Club Championship, fora pelo escopo A.
- Vices: 2011 a 2015, 2017/18 e 2018/19 iguais ao 2º das tabelas da en e às páginas dos clubes (Paradise "runners-up" 2011, 2012,
  2013, 2015, 2017). Os de 1986 a 2008 só a RSSSF tem. A página en do QPR dá o QPR vice em 2001, mas a tabela final de `grenada01` dá
  o Hurricane em 2º com 22 pontos (o pacote está com a tabela).
- Edições sem campeão (D-31): as 5 estão sem vice e sem pódio.
- **2016 (GRN1-006, alta, GRN1-D1):** a página da temporada na en e a do Hard Rock dão o título ao Hard Rock "by default" (a final não
  foi jogada, porque Paradise e Mount Rich não jogaram a semifinal). A RSSSF e a lista da en deixam sem dono. Recomendo manter sem
  título, com a frase da en na observação.
- 2025: a en e o FIFA+ chamam a temporada de "2025-26", mas os jogos vão de maio a dezembro de 2025. Fica "2025", como a lista.

## B. Classificação, rebaixados e acessos
- Wikipédia en (páginas de temporada), com `revisao/GRN1/cc_wiki_tabelas.py`: **51 de 51 linhas iguais** em 2014, 2015, 2016,
  2017/18 e 2018/19 (**GRN1-014**, `nao-e-erro`). A de 2018/19 vem do Soccerway, as outras copiam a RSSSF.
- Rebaixados pela presença na edição seguinte (`revisao/GRN1/sobe_desce.py`) e pelas notas das páginas:
  - **GRN1-001 (alta): faltam 8.** 1999 Hurricanes ("apparently Hurricane were relegated"); 2000 Paradise (8º, na 2ª divisão em
    2001) e Hard Rock (perdeu a repescagem: "Eagles bt Hard Rock"); 2002 Eagles Super Strikers ("Relegated: Eagles Super Strikers
    FC", mas a classificação só tem o campeão); 2006 Morne Jaloux, 2007 Hard Rock e 2012 Chantimelle, os três perdedores da
    repescagem; 2023/24 Happy Hill, excluído no meio, com "[R]" na 2ª divisão de 2024/25. O Sunsetters, também excluído, não aparece
    em lugar nenhum depois e fica sem a marca. O código só marca o "Relegated" da linha ou de uma nota com o nome. O perdedor da
    repescagem escrito como "lost ... playoff" ou "A bt B" não marca. É o defeito do ATG1-001 em outra forma;
  - **GRN1-002 (alta): sobra 1.** Em 2021/22 o SAB Spartans está como rebaixado, e ele joga a 2023/24. A marca vem da "Original Final
    Table", que a coleta tirou da conferência (TABELAS_FORA). Na "Final Table" que vale, ele é 8º sem marca;
  - certos: 1999 (3), 2003 (SAFL depois da repescagem, Carenage), 2005, 2006 Springs, 2007 Police, 2008, 2011 (Ball Dogs depois da
    repescagem), 2012 Police e Boca, 2013, 2014 (os 3), 2015, 2016 (Fontenoy na repescagem), 2017/18, 2018/19, 2021/22 Chantimelle e
    Eagles, 2024/25 e 2025. As repescagens ganhas ("both remain at former level": 2013, 2015, 2017/18; 2008 Chantimelle) não
    marcam;
  - nenhum dos 36 marcados joga a 1ª no ano seguinte, salvo o SAB Spartans (GRN1-002) e o Eagles de 2018/19, que volta em 2021/22
    depois da 2019/20 abandonada.
- Acessos: a 1ª divisão não tem marca de acesso no pacote. Os clubes que entram a cada ano batem com os "Promoted" das páginas
  (2002 Hard Rock; 2003 Ball Dogs e St. John's; 2005 Eagles e Police; 2006 Chantimelle e South Stars; 2007 Willis Youths e Ball
  Dogs; 2011 Boca e Police; 2012 Happy Hill, Ball Dogs e Five Stars; 2013 Mount Rich e St. John's; 2014 Chantimelle, Boca e New
  Hampshire; 2015 Mount Rich e Gouyave; 2016 TAMCC, SAB e Eagles, com o GBSS reintegrado; 2017/18 Camerhogne e Happy Hill; 2023/24
  Shamrock e Fontenoy; 2024/25 St. David's e North Stars).
- **D-02 (GRN1-005, media):** 2016 é a única edição com fases. A classificação é só a fase regular, e a semifinal fica fora dos
  números (Hard Rock 20 J 14-3-3, St. John's 20 J 9-6-5). A ordem do topo depende da GRN1-D1.
- **GRN1-010 (baixa):** a 2019/20 tem 2 clubes na classificação, e a página tem a "Table at abandonment" com os 8.
- Punições: não há ajuste de pontos. A 2021/22 usa a "Final Table" de depois dos 3 jogos dados contra o Chantimelle, como manda a
  coleta, e ela fecha. Em 2023/24, Happy Hill e Sunsetters ficam no fim, com os jogos do 2º turno anulados, como a página.
- 2018/19 Eagles x Happy Hill ("awarded as a 0-0 loss to both"): awd 0-0, sem vencedor, com a classificação da página. Está certo
  (**GRN1-017**, `nao-e-erro`).

## C. Jogos e datas
- Fonte nova: o **ogol**, do cache da coleta (`data/cache/ogol-grn-1/`, 92 arquivos, de 2007 a 2026), com
  `revisao/GRN1/cc_ogol.py <slug> [tolerância]` (saídas em `SCRATCH/RC6/GRN1/cc_ogol*.txt`):
  - ±1 dia: 773 jogos casados e **768 placares iguais** (2008, 2011 a 2018/19, 2021/22). As 5 diferenças: 3 abandonados ou anulados de
    2017/18, explicados, e 2 em que a tabela da RSSSF fecha com o pacote (2011 Chantimelle 6-0 South Stars, ogol 2-1; 2013 Hurricanes
    3-0 Eagles, ogol 2-0) (**GRN1-015**, `nao-e-erro`);
  - grade de resultados da en 2018/19 (Soccerway): 72 de 74 iguais (as 2 diferenças são "awd");
  - por década: anos 1990 (36 jogos) e 2000 a 2007 (cerca de 330) sem 2ª fonte, só a RSSSF; 2008 e anos 2010: 680 conferidos; anos
    2020: 49 da 2021/22. O ogol não tem 2023/24, 2024/25 nem 2025.
- **GRN1-003 (media):** em 2021/22, 40 jogos das rodadas 2, 3, 4, 5, 6, 8, 10 e 11 estão em 2022, um ano depois. A data está no título
  ("Round 2 [May 15]") sem o ano, e o conserto da coleta só pôs o ano nas datas em linha própria. O ogol tem os 40 em 2021, com os
  mesmos placares.
- Datas do ogol: nas temporadas antigas o ogol erra o dia (91 de 773 com ±1), e em 2017/18 ele dá outra ordem de rodadas. Não serve
  para corrigir a data, só para o ano da 2021/22, em que a diferença é de 365 dias exatos.
- **Efeitos de 56be6d25 (GRN1-016, `nao-e-erro`)** (`revisao/GRN1/cc_regressao.py grn-1 cce1f03a`): só a rodada 17 de 2005
  ("[Oct 29,30]") mudou. Os 5 jogos ficaram sem data, com "data entre 29/10/2005 e 30/10/2005". Os outros intervalos das páginas
  são da 2ª divisão ou das copas, ou foram trocados à mão pela coleta (1999). Nenhum rebaixado mudou, e não há frase negada nas
  páginas da 1ª divisão.
- **GRN1-012 (baixa):** o "Known result" de 1995 (QPR 1-0 Eagles, "just before Oct 18") não entrou.

## D. Artilheiros
- **GRN1-007 (media):** o 2005 tem duas fontes que se conferem (D-75): Nigel Bishop (GBSS), 15, na RSSSF (`grenada05`, "Topscorers") e
  na en. Os de 2018/19, 2021/22 e 2023/24 só a en tem.
- Autores de gols: as páginas não dão.

## E. Clubes
- Nomes contra o banco e os outros pacotes (`revisao/GRN1/clubes_e_gols.py`, chave sem acento, caixa e pontuação):
  - **GRN1-008 (media):** "Honved" (o vice de 1986, que segue ativo) tem a mesma chave do "Honvéd" húngaro do banco. Sugestão: "Honved
    (Granada)";
  - **GRN1-009 (baixa):** "Hard Rock FC" tem a mesma chave do "Hardrock FC" do pacote zim-1 (nenhum dos dois está no banco);
  - os homônimos já levam o país: Boca Juniors, Police e Shamrock (Granada). Paradise FC (GRN) e Paradise (GUY) têm nomes diferentes.
- Identidades conferidas com a en e as páginas: Hurricanes SC = Carib Hurricane ("formerly known as Carib Hurricane FC"); QPR = Queens
  Park Rangers FC 1969 (fundado em 1969); SAFL = St. Andrew's Football League (o 1998 e o 1999); GBSS = Grenada Boys Secondary School
  (= "Demerara" de 1999); Carenage FC = Carenage United; Paradise FC = ASOMS Paradise. Os nomes de 1986 (Honved, Uprising Roots, Ball
  Wizzards) são os da fonte. Não achei clube de outra ilha na liga.
- Escudos e bandeira: a liga não está no banco. O recado pede a bandeira GRN e os escudos pelo ogol (25 clubes) ao agente 1.

## F. Painel
- Não se aplica: a grn-1 não está no banco nem no site. Pela regra de 16/12, ela só entra no site depois da 1ª revisão e dos altos
  (GRN1-001, 002 e 006).

## Perguntas ao Guilherme
1. **GRN1-D1:** 2016 fica sem título, com a frase da Wikipédia en ("by default, Hard Rock") na observação, ou o Hard Rock é campeão e
   o St. John's vice? (rec.: A, sem título; GRN1-006, GRN1-005)

Detalhes, opções e provas: `SCRATCH/RC6/decisoes_GRN1.md` e `SCRATCH/RC6/achados_GRN1.csv`.

## Fontes
- RSSSF (base da coleta): https://www.rsssf.org/tablesg/grenadachamp.html e as páginas `grenadaAA`/`grenadaAAAA.html`, guardadas pela
  coleta em `data/coleta/grn-1/rsssf/`. Os números de linha "l." citados são as linhas do arquivo HTML.
- Wikipédia en: https://en.wikipedia.org/wiki/GFA_Premier_League ; as temporadas de 2014, 2015, 2016, 2017-18, 2018-19 e 2019-20 ; as
  páginas de Paradise FC International, Hurricanes SC, Queens Park Rangers SC, Hard Rock FC e St. John's SC. O cache está em
  `data/cache/revisao/GRN1/`.
- ogol, do cache da coleta: `data/cache/ogol-grn-1/*.json` (https://www.ogol.com.br/jogo/...).
- Testadas sem resultado: o site da GFA (https://www.grenadafa.com/, sem histórico nem tabelas antigas); NOW Grenada, The New Today e
  Grenada Sports (nenhuma notícia de 2016 nem de 1996 na busca); o FIFA+ só tem vídeos de 2025.

## Junção do 2º revisor (24/12/2026)
A grn-1 teve dois revisores ao mesmo tempo, porque o grupo foi relançado por engano. Este relatório e os achados GRN1-001 a 017 são
do 1º revisor. O 2º revisor juntou ao `SCRATCH/RC6/achados_GRN1.csv` só o que não repete: os ids GRN1-018 a 026, com
`revisao/GRN1/juntar.py`. As versões de antes da junção estão em `SCRATCH/RC6/GRN1/achados_GRN1_antes_da_juncao.csv` e
`grn-1_antes_da_juncao.md`. A lista completa do 2º revisor (GRN1-101 a 124) está em `SCRATCH/RC6/achados_GRN1_rev2.csv` e o texto
dele em `SCRATCH/RC6/GRN1/grn-1_rev2.md`. As decisões não mudaram: a GRN1-D1 recomenda a opção A, e o 2º revisor concorda.

**O que se confirmou de forma independente.** O 2º revisor chegou aos mesmos achados:
- os rebaixados que faltam (GRN1-001) e o SAB Spartans a mais (GRN1-002);
- as 40 datas de 2021/22 (GRN1-003);
- os 6 "drw" (GRN1-004);
- o Honved (GRN1-008) e o Hard Rock da zim-1 (GRN1-009). Para ele, o GRN1-009 é médio;
- a 2019/20 (GRN1-010) e 1995 (GRN1-012);
- os efeitos de 56be6d25 (GRN1-016) e o 1996 "Barba Super Stars" (GRN1-013).

**Achados novos:**
- **GRN1-018** (media): 2014, "[Apr 24]" é erro de digitação da página. Dois jogos ficaram antes do início da temporada
  (31/05/2014); o ogol dá 24/08/2014.
- **GRN1-019** (media): 2018/19, Eagles x Happy Hill ("loss to both") está gravado com gols 0 e 0, e isso vira empate na tela. A
  cay-1 2018/19 (Tigers x North Side) e a guf-1 gravam esse caso sem gols. Assim o GRN1-017 (`nao-e-erro`) deve ser revisto. O
  "originally 5-4" foi para o jogo seguinte.
- **GRN1-020** (baixa): nota de várias linhas no jogo errado, em 5 casos (2005, 2016, 2018/19 duas vezes, 2023/24). O conserto de
  56be6d25 não cobre a nota que continua à direita do jogo seguinte.
- **GRN1-021** (baixa): datas com "?" ficaram vazias, e o ogol as dá: 2013, dois jogos em 04/08; 2016, em 17/08, igual à página.
- **GRN1-022** (baixa): Green Street e Seven Seas Rock City estão com a fonte "wikipedia" no clubes.csv; a ficha diz que conferiu
  com a Wikipédia; o docstring do outras_fontes.py fala de Antígua.
- **GRN1-023** (baixa, banco-painel): bandeira GRN e escudos.
- **`nao-e-erro`:**
  - **GRN1-024:** o soccerway, fonte nova, tem 441 jogos (2007, 2010, 2023/24, 2024/25 e 2025): 419 placares iguais e 1 diferença
    de verdade, 2025 St. John's 1-1 Hard Rock (o soccerway dá 0-0). Com o ogol, 1.360 de 1.635 jogos têm 2ª fonte. O achado traz a
    amostra de datas por década.
  - **GRN1-025:** punição ao Chantimelle em 2021/22.
  - **GRN1-026:** identidades e homônimos, com os 35 nomes contra o banco e todos os pacotes (32.089 nomes).

**Onde os dois revisores divergem:**
- o GRN1-017 contra o GRN1-019 (acima);
- o GRN1-005 (2016 pela D-02). O 2º revisor acha defensável deixar a fase regular, porque a final foi cancelada e não há campeão.

O artilheiro de 2005 (GRN1-007) está certo: o grenada05 tem "Topscorers: 15 Nigel Bishop". O 2º revisor não tinha visto.

**Fontes novas do 2º revisor:**
- soccerway: https://ca.soccerway.com/grenada/premier-division-<temporada>/results/, lido por `revisao/GRN1/soccerway.py`;
- ogol, páginas das edições com o campeão: https://www.ogol.com.br/edicao/-/<id>;
- NOW Grenada:
  - https://nowgrenada.com/2025/03/over-340000-in-prize-monies-awarded-to-clubs-by-gfa/ (2024/25: Paradise 1º, St John's 2º);
  - https://nowgrenada.com/2013/10/lime-paradise-edges-closer-capture-premier-league-title/.

Os scripts do 2º revisor estão em `revisao/GRN1/`: `homonimos.py`, `rebaixados.py`, `comparar_ogol.py`, `soccerway.py`,
`wiki_tabelas.py`, `datas.py` e `gera_csv.py`. As saídas ficam nos `.txt` de mesmo nome.
