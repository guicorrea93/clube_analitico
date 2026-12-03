# Plano de correção — grupo SAA (bol-1, ven-1), 03/12/2026

Em ordem de prioridade (gravidade x tamanho x custo). As fontes de cada item estão no `achados_SAA.csv` e no `fontes_SAA.md`.

## coleta-sulamerica (agente 4)

### 1. Leitor comum: `coleta/comum-sulamerica/rsssf_sul.py`
Atinge várias ligas. Fazer antes da próxima liga da fase 3.
1. **BOL1-007:** `_DATA` / `achar_data`.
   - Problema: o mês por extenso com mais de 5 letras ("August 13") não é lido.
   - Correção: aceitar `[A-Za-z]{3,9}`, conferindo com `_mes`.
   - Depois: reimportar `bol-1` (400 jogos de 1995-1998). As páginas da `arg-1` (93 linhas), da `arg-2` (29) e da `chi-1` (4) também têm datas assim: conferir e reimportar.
2. **VEN1-003:** `_DATA_TITULO`.
   - Problema: o colchete da data que fecha na linha seguinte ("First Leg [May 6, Estadio...;") não é lido.
   - Efeito: finais do `ven-1` de 2006/07, 2007/08, 2009/10, 2020 e 2021.

### 2. Classificação final (D-02): `coleta/bol-1/importar.py` e `coleta/ven-1/importar.py`, `classificacao()`
1. **VEN1-001 (alta, NO AR), 2021:**
   - em `coleta/ven-1/edicoes.py`: fase própria para o "Hexagonal B" (hoje cai na "Final") e grupos da 1ª fase;
   - classificação: Hexagonal A em 1-6, Hexagonal B em 7-11.
2. **BOL1-001 (alta, NO AR), 1994:**
   - em `coleta/bol-1/edicoes.py` (`_TRECHOS['1994']`): fases "Final do Apertura" e "Desempate do rebaixamento";
   - classificação pela ordem do Championship Playoff e depois pela soma da edição;
   - tirar o Always Ready da classificação; deixar a data vazia onde a página não dá.
3. **VEN1-002 e BOL1-009 (alta):**
   - aplicar a D-02 nas temporadas com Apertura e Clausura e fase final: soma de todos os jogos; ordem: campeão, vice, última fase de liga, fase alcançada;
   - hoje `classificacao()` descarta as tabelas `acumulada` e fica com a de um torneio;
   - edições: `ven-1` 1997/98 a 2025 (cerca de 25) e `bol-1` 1990, 1993, 2002, 2010 Apertura, 2024.
4. **VEN1-005 (alta, NO AR):**
   - 1966: vice Portugués e a ordem da tabela da página do ano;
   - hoje o vice da lista de campeões é posto em 2º por cima da tabela;
   - tirar 1966 de `explicacoes.EXPLICACOES`.
5. **VEN1-012:** 1966, Litoral com 15 pts (e não 25): `CONSERTA_TEXTO` do venez66.

### 3. Edições e casamento com a ESPN: `coleta/bol-1/edicoes.py` e `coleta/bol-1/outras_fontes.py`
1. **BOL1-008:**
   - "2011/12 Adecuación" passa a "2011 Adecuación" (ano 2011);
   - "2016/17 Clausura" passa a "2017 Clausura" (ano 2017); e o "2016/17 Adecuación" a "2017 Apertura (Adecuación)", como a RSSSF;
   - refazer o casamento com a ESPN: 33 jogos estão ligados a eventos errados, com 46 cartões que não são deles.

### 4. Nomes de fase e vice: `coleta/bol-1/wikipedia_jogos.py` (`FASES`) e `coleta/bol-1/explicacoes.py`
1. **BOL1-002, BOL1-003 e BOL1-004:**
   - "Final" virou "Segunda fase" (1982) e "Fase única" (1987);
   - "Definición del subcampeonato", "desempate por el 2º lugar" e "desempate del descenso" viraram "Desempate do título" (1982, 1983, 1991);
   - 1989: o jogo do título está em "Primeira fase";
   - 1992 e 1995: nomes das finais da RSSSF.
2. **Vices, depois das decisões:**
   - BOL1-010 e BOL1-002: D-SAA-01;
   - BOL1-005 e BOL1-006: D-SAA-02.
3. **VEN1-004** (`coleta/ven-1/edicoes.py` e `ler_rsssf.py`): "Final do Apertura", "Final do Clausura" e "Final" em 2016-2019, 2024 e 2025; 2009/10 "Final".
4. **VEN1-006:** Adecuación 2015, depois da D-SAA-03.

### 5. Baixa prioridade
- VEN1-007 e BOL1-012: artilheiros divergentes (3ª fonte).
- VEN1-009: placar de 1986 (Marítimo x Estudiantes).
- VEN1-010: datas dos W.O. de 1973.
- BOL1-013: 63 placares divergentes da ESPN (`revisao/SAA/espn_diferencas_bol-1.txt`).

## banco-painel (agente 1)
1. **BOL1-011 e VEN1-008:** escudos que faltam (43 da Bolívia, 75 da Venezuela; lista em `revisao/SAA/escudos_faltando.txt`). Mexer em `baixar_escudos.py` (`PAGINAS`), com prioridade aos campeões.
2. Depois das correções da coleta: recarregar `bol-1` e `ven-1` e conferir as telas 1994 (Bolívia) e 2021, 2025 e 1966 (Venezuela).

## Parar a coleta?
- **Agente 4 (América do Sul):** sim, só para os itens 1 e 2.1 a 2.3 (leitor comum e regra da classificação) antes da próxima 2ª divisão (`par-2`). São defeitos sistemáticos que vão se repetir:
  - datas por extenso e colchete quebrado no `rsssf_sul.py`;
  - `classificacao()` descartando a tabela acumulada.

  O resto pode esperar a ordem do Guilherme.
