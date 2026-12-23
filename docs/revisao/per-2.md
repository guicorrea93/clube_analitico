# Revisão: 2ª divisão peruana (`per-2`)

Revisor PER2, 23/12/2026 (1ª revisão). Pacote `data/coleta/per-2/pacote/` do commit `2c8553c8` ("Pendências da América do
Sul: identidade de clubes e os achados da arg-3"; antes `48e96788`, a coleta). 103 edições, 4.525 jogos, 147 clubes.

**Resumo.** Os campeões batem com a Wikipédia en em todas as edições que ela cobre (as diferenças são nomes de época e as
decisões já tomadas), e 829 de 832 placares de 6 temporadas (2009-2024) batem com o transfermarkt. Os erros sérios vêm
da classificação: tabelas antigas lidas pela metade (1930, 1933, 1995, 1997), W.O. sem placar em 2012, punições que nunca
entram na classificação calculada (o vice de 2011 cai daí) e o 2º de 2008 partido em dois clubes. 26 achados: 7 altos,
11 médios, 6 baixos e 2 `nao-e-erro`; 2 decisões para o Guilherme.

## Banco e site
- **Site:** não tem a per-2 (`https://clubeanalitico.pages.dev/dados/per-2.js` devolve a página inicial); nem
  `painel/dados/per-2.js`. Sem telas (bloco F). Nenhum alto está no ar.
- **Banco local** (`db/futebol.db`, competição 138, de 16/12): é o pacote antigo `48e96788`, igual em tudo (4.525 jogos por
  temporada + data + clubes + placar, 0 diferenças; 103 edições; a classificação tem 110 linhas a mais, o campeão e o vice
  que o carregador põe nas edições sem tabela). Script: `revisao/PER2/tres_versoes.py`.
- **Banco x pacote atual:** 868 jogos, 5 campeões/vices (2000, 2003, 2005, 2014, 2019), 42 linhas da classificação, 44 das
  tabelas, 311 gols e 4 cadastros mudam, e todas as mudanças vêm do `2c8553c8`: Coopsol em três (no banco, "Coopsol" é o
  cadastro de Trujillo e leva os dois Coopsol de Lima de 2000 a 2025; o campeão de 2000 é "Deportivo Aviación"), Cultural
  Santa Rosa = Los Chankas (2021 com 13 linhas no banco, 12 no pacote) e o UPAO de 2000 como Coopsol Trujillo. O
  `3a80a2e9` não mexe no pacote da per-2 (só no texto da ficha). A recarga pedida em 23/12 resolve: PER2-024.
- **Testes de carga:** OK nos dois (`coleta/comum-sulamerica/testar_carga.py` e `coleta/comum/testar_carga.py`; 3 clubes
  novos, 10 sem cidade, 2 cadastros antigos apagados). Bancos de teste apagados.

## Fontes usadas (diferentes das da coleta)
- **Wikipédia en:** "Liga 2 (Peru)" (campeão, vice e 3º de 1943 a 2026), "Peruvian Segunda División (1912–1925)",
  "Peruvian División Intermedia (1926–1940)", "Ligas Provinciales de Lima y Callao", "Ayacucho FC". Leitor
  `revisao/PER2/campeoes_en.py`.
- **Transfermarkt** (calendário `PER2`, saison_id N = temporada N+1): 2009, 2010, 2015, 2018, 2022 e 2024 (antes de 2009
  não há). Leitor `revisao/PER2/tm_x_pacote.py`.
- **RSSSF, partes que a coleta não leu:** as tabelas antigas (peru30, 33, 93-97) e as notas de rebaixamento das páginas
  anuais (`revisao/PER2/rebaixados_rsssf.py`); os autores de gol do próprio pacote para os artilheiros.
- **Wikipédia es:** só as fichas que a coleta já tinha (links dos clubes) e a página do Ayacucho FC.

## Bloco A — edições e títulos
- **Conferido:** campeão e vice das 103 edições contra a en (`SCRATCH/RC6/PER2/campeoes_en.txt`): 62 iguais nos dois; os
  campeões que diferem são nomes de época (ADO = Atlético Olímpico, González Prada, Total Clean = Total Chalaco, Aviación-FAP
  = Deportivo Coopsol) e as decisões (1949, 1986 e 1987 em duas edições; 1984 e 1985 Intermedia). A en não tem 1928-1940.
- **Vices errados:** 1995 Deportivo Yurimaguas em vez de Deportivo Zúñiga (PER2-001); 2008 Sport Águila em vez do Inti Gas
  (PER2-009, decisão D1); 2011 Sport Áncash em vez de Deportivo Coopsol (PER2-007); 2012 Los Caimanes em vez de Deportivo
  Coopsol (PER2-006). 2019 (Coopsol x Grau) está certo pela D-02 e pelo plano 2.2 (PER2-025, `nao-e-erro`).
- **Vices que faltam:** 1920, 1928 e 1929 estão na lista da RSSSF e se perderam (clube fora do cadastro ou grafia
  "Miraflors"): PER2-021; 1930: PER2-003. A en dá ainda vices de 1945, 1951, 1953, 1965-1967, 1984, 1985 e 1992 (fonte
  única: ficam como pista).
- **Outros:** os campeões de 2000 (Deportivo Coopsol, o Aviación FAP) e 2003 (Sport Coopsol) seguem as decisões de 23/12 e
  batem com a en ("Aviación-FAP", "Sport Coopsol"; a en ainda chama o vice de 2005 de "Aviación-Coopsol").

## Bloco B — classificação, rebaixados e acessos
- **Tabelas antigas (todas as 7):** 1983 e 1996 certas; 1993 e 1994 com 2 pontos por vitória gravados como 3, o que cria
  "punição" falsa em todas as 24 linhas (PER2-005); 1995 com 7 de 12 clubes, sem o campeão (PER2-001); 1997 com 9 de 14
  (PER2-004); 1933 com 1 linha de 18 (PER2-002); 1930 sem tabela (PER2-003).
- **Classificação calculada (1998-2026):** a D-02 está aplicada (fase alcançada, campeão e vice em cima; a "Liguilla de
  promoção" contra a Copa Perú e a promoção contra a 1ª ficam fora). Mas: as punições da tabela publicada nunca entram
  (ajuste 0 em todas; 28 linhas com ponto a menos em 9 temporadas, `SCRATCH/RC6/PER2/punicoes.txt`): PER2-008 (e o vice de 2011,
  PER2-007); o "Desempate do rebaixamento" entra na campanha (1998, 2011): PER2-014; os W.O. de 2012 ficam sem vencedor
  (PER2-006); a derrota dupla vira vitória do visitante (2011, 2013, 2024): PER2-012.
- **Clubes partidos numa temporada:** 2001 com 18 linhas para 16 clubes (Yurimaguas e Olímpico): PER2-010; 2008: PER2-009.
- **Rebaixados:** conferidos 1998-2026 contra as marcas da RSSSF (`SCRATCH/RC6/PER2/rebaixados_rsssf.txt`): faltam 1998
  Deportivo Zúñiga (regra no texto), 2007 Alfonso Ugarte e 2026 FC San Marcos (linhas "-." sem posição) e 2008 UTC
  (PER2-013); e os das tabelas antigas (1930, 1933, 1995, 1997). Os outros 25 anos batem (2019: o Sport Victoria desistiu, "Retired", sem marca).
- **Acessos:** os clubes da per-2 que aparecem na per-1 do ano seguinte batem com os "Promoted" da RSSSF (o painel marca
  o acesso pela 1ª do ano seguinte); 2003 Sport Coopsol não sobe (vaga vendida à San Martín, nota da coleta).

## Bloco C — jogos
- **Amostra (transfermarkt):** 832 jogos casados (2009: 132; 2010: 89 de 90; 2015: 132; 2018: 210 de 224; 2022: 156; 2024:
  113 de 193); placar igual em 829 (2010 Minero x Tecnológico 5-0 "also reported 6-0"; 2022 dois placares em que a RSSSF
  fecha a tabela: fica a RSSSF); data igual ou +1 dia (fuso) em 818. Achados: 2024 data herdada (PER2-019), 2010 mando
  trocado (PER2-020). Antes de 2009 não há fonte de jogos além da RSSSF (transfermarkt e Wikipédia es não têm).
- **Varredura** (`revisao/PER2/varredura_pacote.py`, saída `SCRATCH/RC6/PER2/varredura_saida.txt`): sem clube com 2
  jogos no mesmo dia, sem data fora do ano; "Semifinal" sai como inglês (falso positivo). Achados: 2011 clube contra ele
  mesmo (PER2-016); 2025 "Final" com 3 jogos e a ida da definição do 2º lugar perdida (PER2-015).
- **Datas:** 2011 inteira sem data (a página não tem); 1998 2 e 2000 1 sem data.

## Bloco D — gols e artilheiros
- Gols com autor nunca passam do placar. 7 autores com lixo no nome (PER2-023).
- Artilheiros: 4, só da Wikipédia es e sem clube; 2004 e 2005 conferem com os autores da RSSSF; 2006 diverge e 2000 não
  tem 2ª fonte (D-75): PER2-022.

## Bloco E — clubes
- Decisões de 23/12 aplicadas (Coopsol em três, Los Chankas, Alianza Unicachi e ADA Jaén com a per-3): PER2-026.
- Erros: Yurimaguas e Olímpico partidos em 2001 (PER2-010); Hijos x Deportivo Yurimaguas (PER2-011, decisão D2); UCV
  Moquegua = Deportivo Moquegua (PER2-017); a tabela de 2024 liga o UCV Moquegua ao César Vallejo de Trujillo (PER2-018).
- Nenhum nome da per-2 existe no banco ligado a outro país (`revisao/PER3/clubes_parecidos.py`).

## Bloco F — painel
- Não há: a per-2 não está no site nem em `painel/dados/`.

## Perguntas ao Guilherme
- **PER2-D1:** 2008: o vice é o Inti Gas (uma linha com os 27 jogos) ou o Sport Águila? Recomendação: Inti Gas.
- **PER2-D2:** Deportivo Yurimaguas (1992-1997) = Hijos de Yurimaguas? Recomendação: sim, um clube.
Texto completo: `decisoes_PER2.md` (scratchpad da revisão de 23/12, a juntar em `docs/revisao/decisoes-guilherme.md`).

## Onde o código comum precisa de conserto (vale para as outras ligas da coleta)
1. Classificação calculada sem as punições da tabela publicada (`importar.py`, ramo calculado, `'ajuste': 0`).
2. Leitor de tabela que para na 1ª linha que não casa (bônus decimal, "1O.", linha sem pontos, "Promoted" antes do
   separador, tabela sem gols).
3. Linhas "-." (sem posição) e regras de rebaixamento escritas no texto não viram "rebaixado".
4. W.O. com placar só entre colchetes ("awd ... [3-0]") e derrota dupla ("both awarded 0-3").
5. Notas "[n]" e linhas com prefixo estranho ("niv.") que somem ou vão para o jogo errado (também na per-3).
