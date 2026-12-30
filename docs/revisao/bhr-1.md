# Revisão: Campeonato Bareinita (`bhr-1`)

Data: 30/12/2026 (primeira revisão). Revisor: grupo BHR1, roteiro `revisao/RC6/brutos/brief-as-1a-30-12.md`. Achados com
prefixo `BHR1`: 7 no total, 0 altos, 2 médios, 3 baixos e 2 `nao-e-erro`. Coleta Ásia. O pacote revisado é o do commit
**`8e36434a8`** (26/12, lote 3 das pendências de fonte), lido com `git show`. O disco é igual ao commit.

**Resumo.**
- **Títulos:**
  - os 69 campeões de 1956/57 a 2024/25 batem com a lista da Wikipédia ar;
  - a ar liga o campeão de 1974/75 ("العربي") ao Al-Najma, como a linhagem da coleta;
  - campeão e vice batem com a tabela refeita dos jogos do Soccerway em 12 temporadas completas.
- **Jogos:** fonte nova, o Soccerway. De 2005/06 a 2025/26 bateram 1.836 jogos em placar e data. Nenhuma diferença tem 2ª
  fonte.
- **Erros:** os rebaixados. Há dois readmitidos marcados (1998/99 e 2005/06, BHR1-001) e cinco que caíram na repescagem sem
  marca (BHR1-002). Nenhum campeão nem vice errado.
- **No ar:** nada. A liga não está no banco nem no site.

## Pacote
- **Números:** 70 edições (41 sem jogos), 2.875 jogos, 25 clubes e 306 gols com autor. Conferem com o relatório da coleta.
- **Varredura:** `revisao/BHR1/varredura_pacote.py`, saída em `varredura.txt`.
  - 117 avisos de "mesmo mando repetido": é a ordem da lista da RSSSF, e quase tudo é no Estádio Nacional (BHR1-004);
  - "fase sem jogos" e "na classificação sem jogar" nas edições só com a tabela (1983/84, 1984/85, 1988/89, 1994/95,
    1995/96 e 1997/98);
  - "pontos fora de ordem" em 1999/00, que é a ordem pela fase alcançada e está certa.
- **Nomes:** nenhum dos 25 colide com o banco nem com outro pacote (`revisao/BHR1/nomes.py`). Não há copa da AFC no banco.

## A. Edições e títulos
- **Campeões, 69/69:** contra a Wikipédia ar, "قائمة الأبطال" (`revisao/BHR1/campeoes_ar.txt`). 2025/26 só tem a RSSSF.
  - A ar diz "الرفاع (7 باسم الرفاع الغربي)", o que confirma Al-Riffa = West Riffa.
  - O placar de títulos da ar não fecha com a própria lista (dá 1 título ao Manama Club): é erro da ar.
- **Vices:** pela tabela refeita dos jogos do Soccerway (`tabela_sw.txt`), iguais em 12 temporadas: 2005/06, 2009/10 e de
  2012/13 a 2021/22. Os vices de 1983/84 a 2004/05 só têm a RSSSF e a Wikipédia en, as fontes da coleta.
- **2001/02:** o título do Muharraq pelo saldo, empatado com o Al-Ahli em 46 pontos. A ar dá o mesmo campeão.
- **1974/75 (pendência "a confirmar" da coleta):** a lista ar também dá o título ao Al-Najma. BHR1-006, `nao-e-erro`.

## B. Classificação
- **Amostra:** as 12 tabelas refeitas com os jogos do Soccerway, 116 de 120 linhas iguais. As 4 diferentes vêm de 2
  placares que só o Soccerway tem.
- **Ordem (D-263/D-268):** em 1999/00 (pelo `parte2.py`) a ordem segue a fase alcançada e os pontos da fase, em grupos do
  mesmo tamanho. Em 1995/96 é só o quadrangular. Nenhum erro de ordem achado, e não abri achado de ordem.
- **BHR1-001 (médio):** readmitidos marcados "rebaixado". O conserto é tirar a marca e pôr nota (D-18 d, como o UZB1-011).
  - 1998/99 Al-Hilal (Al-Najma): joga 1999/00 na liga de 12;
  - 2005/06 Bahrain Club: a RSSSF diz "eventually Bahrain's relegation was annulled".
- **BHR1-002 (médio):** rebaixados sem marca. O leitor só marca "Relegated" (herdado de UZB1-012). Os casos:
  - 2003/04 Al-Sahel, abaixo da linha cheia;
  - 2004/05 Manama Club ("lost playoff against Malikiya");
  - 2006/07 Malkiya;
  - 2008/09 Al-Hidd ("Hadd relegated");
  - 2023/24 Al-Hidd.
- **BHR1-003 (baixo):** saídas sem nota: 2000/01 Qalali (a fusão no Al-Hidd) e os que desistiram de 2010/11, sem nota em
  2009/10.
- **Pontos sem explicação** (Qalali +1 em 1999/00, Al-Muharraq +4 em 2007/08): ficam como a RSSSF. Não achei fonte nova.

## C. Jogos
- **Soccerway, fonte nova** (`revisao/BHR1/comparar_sw.py`, `comparar_sw.txt`):
  - **iguais:** 1.741 jogos (2005/06 a 2024/25) e 95 em 2025/26, em placar e data;
  - **mando:** 59 com o mando trocado e o mesmo placar;
  - **diferenças:** 9 placares e 12 datas, todos só do Soccerway. Exemplos:
    - 2005/06: a rodada 9 está em outubro no Soccerway e é "[Dec 21-23]" na RSSSF, entre as rodadas de dezembro;
    - 200506-0082 Sitra 0-2 Al-Najma: a RSSSF lista os 2 autores.
  - BHR1-007, `nao-e-erro`.
- **BHR1-004 (baixo):** dos 59 mandos trocados, só 5 resolvem um par que hoje tem o mesmo mandante nos dois jogos
  (2014/15, 2015/16 e 2022/23). Os outros 54 são a ordem da lista, em par já equilibrado.
- **2010/11 e 2011/12:** os 55 e os 90 jogos que a coleta já tirou do Soccerway e do kooora. Sem achado.
- **2019/20 (retomada depois da covid):** os 90 jogos com a data igual à do Soccerway.
- **2025/26 pelo ogol:** 95 iguais no Soccerway. O jogo corrigido (Al-Khaldiya x Al-Najma) confere.
- **D-228:** os 82 jogos de 1998/99 com "data entre ...", no formato da regra.
- **D-246:** sem caso na liga. Os dias com "?" da RSSSF são da liga de empresas.

## D. Gols e artilheiros
- Nenhum artilheiro no pacote: nenhuma temporada tem 95% dos gols com autor.
- **BHR1-005 (baixo):** a Wikipédia ar tem a lista de artilheiros de 2003/04 a 2024/25. Com uma 2ª fonte, valeria pela
  D-75.

## E. Clubes
- **Identidades** (D-29 a) conferidas com a Wikipédia ar:
  - Al-Riffa = West Riffa;
  - Al-Najma = Al-Arabi de 1974/75;
  - East Riffa e Al-Riffa separados.
- **Nomes com o país entre parênteses:** "(Bahrein)" no Al-Nasr e no Al-Khaleej. Não há cidade em fonte nenhuma, e não abri
  achado.
- **País novo BHR:** falta a bandeira, pedido já feito ao agente 1.

## F. Painel
- A liga não está no banco nem em `painel/dados/`: não há tela para conferir.

## Perguntas ao Guilherme
- Nenhuma.

## Fontes
- RSSSF `tablesb/bah*.html`, cópia da coleta (só leitura).
- Wikipédia ar: https://ar.wikipedia.org/wiki/الدوري_البحريني_الممتاز , em `data/cache/revisao/BHR1/`.
- Soccerway: https://www.soccerway.com/bahrain/premier-league-2005-2006/results/ a 2025-2026. As de 2002/03 a 2004/05 dão
  404.
