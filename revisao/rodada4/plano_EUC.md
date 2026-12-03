# Plano de correção — grupo EUC (gdr-1, tch-1, cze-1, pol-1), 03/12/2026

Ordem por prioridade (gravidade x tamanho x custo). Todos com prova e SUGESTÃO no achados_EUC.csv.

## coleta-europa

### coleta/pol-1/importar.py
1. **POL1-001 (alta, no ar)** — 1952: ordem do 3º ao 12º (mesma posição de grupo: primeiro o grupo do campeão). Custo: 1 linha no ramo `t == "1952"`. Fonte: pl wiki 1952.
2. **POL1-002 (média)** — 1993/94: usar a tabela da I liga da polhist; `casar_rs`/`melhor_rs` sem casamento só pela posição; apagar os 20 apelidos falsos (`clubes_pol.py`/nomes_fonte). **Fazer antes da pol-2.**
3. **POL1-003 (média)** + **POL1-004 (baixa)** — 90minut.pl: datas de 1962/63 a 2005/06 (conferir 1 temporada com uma 3ª fonte antes) e datas/hora/público de 1927 a 1962 (`baixar.py` 90minut; casar par + placar). Custo: ~75 páginas, em lote.
4. **POL1-007, POL1-006 (baixa)** — 3º dividido em 1922 e 1923; 4 artilheiros a conferir no 90minut.

### coleta/gdr-1/rsssf_gdr.py e importar.py
1. **GDR1-001 (média)** — regex `DATA` e zerar a data a cada "ROUND N" (~375 jogos; tira 479 avisos de "2 jogos no mesmo dia"). Custo: baixo, reimportar.
2. **GDR1-002 (média, no ar)** — Aue 1967/68 (22), FC Berlin 1990/91 (22), Wismut Gera 1966/67 (12), ajuste 0. Fonte: de wiki.
3. **GDR1-003 (média)** — 5 jogos de desempate (1949/50, 1950/51, 1952/53, 1983/84) em fase "Desempate…".
4. **GDR1-007, GDR1-008 (baixa)** — 2 jogos "awd" (1949/50, 1953/54), SG Friedrichstadt sem "rebaixado", Weißenfels artilheiro 1951/52.

### coleta/comum-europa/clubes_ger.py e clubes_gdr.py (depois das decisões)
1. **GDR1-004 (média)** — SG Planitz num cadastro só (D-EUC-02).
2. **GDR1-005, GDR1-006, GDR1-009 (baixa)** — só se o Guilherme decidir mudar (D-EUC-03, 01, 04).

### coleta/cze-1/importar.py e rsssf_cze.py
1. **CZE1-001 (média, no ar)** — `pontos_vitoria` 2 em 1993/94 (linha ~506).
2. **CZE1-002 (média)** — datas da RSSSF (já baixada) de 1993/94 a 2008/09.
3. **CZE1-003, CZE1-004 (baixa)** — 4 jogos "awd"; 2 artilheiros a conferir.

### coleta/tch-1/importar.py
1. **TCH1-001 (média)** — desempate 1961/62 (Sparta 2-0 Žilina) e casamento das linhas da RSSSF pelos números.
2. **TCH1-002 (baixa)** — artilheiros da cs wiki (uma página).

## banco-painel
1. **TCH1-003 (baixa)** — escudos dos 48 clubes sem escudo do tch-1 (eslovacos primeiro), `baixar_escudos.py` PAGINAS.
2. **POL1-005 (baixa)** — mostrar a observação da edição no Pódio quando o campeão não é o 1º (pol-1 1951), como já faz no "Sem campeão".

## Parar a coleta Europa?
Não. Os erros são por liga (leitor da RDA, 1 linha fixa no cze-1, ordem de 1952, tabela errada de 1993/94). Único cuidado sistemático: **o casamento de tabelas pela posição gravando apelidos** (pol-1 1993/94, tch-1 1961/62) — vale revisar `casar_rs` e o casamento do tch-1 antes da próxima liga e antes das 2ªs divisões; e **as datas do ogol nos anos 1960-2000** (cze-1 e pol-1) — conferir com outra fonte nas próximas ligas que usam o ogol como base.
