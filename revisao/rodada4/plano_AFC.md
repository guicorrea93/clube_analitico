# Plano de correção — grupo AFC (tan-1, ang-1, cod-1, sdn-1, mli-1) — 03/12/2026

Ordem: gravidade x tamanho x custo. Ids em docs/revisao/achados.csv (depois de juntados) e no SCRATCH/achados_AFC.csv.

## coleta-africa

### 0. Antes do civ-1: leitor comum (erro sistemático, vai se repetir)
`coleta/comum-africa/rsssf_africa.py` (e o `ler_rsssf.py` de cada liga), depois reimportar as 5 ligas e comparar os pacotes:
1. `_linha_de_data()`: aceitar cabeçalho com texto depois da data ("[Mar 26, Lukala]", "[Jun 30 (postponed ...)]",
   "[May 9; inferred]", "[Jul 13, in Berber]") e com rótulo antes ("First leg [Mar 2]", "Final [Mar 23, Estádio ...]",
   "Third Place Match [Sep 3, ...]"). Ids: TAN1-001, ANG1-001, ANG1-002, COD1-003, COD1-005, SDN1-004.
2. `ler().fixa_data()`: ano pela janela da temporada (como `coleta/alg-1/ler_rsssf.py _acerta_anos`): jogo antes do
   1º jogo da temporada vai para o ano seguinte. ~200 jogos: ang-1 1979 (72 + 5), cod-1 2005/06 (4), 2006/07 (6),
   2007/08 (12), sdn-1 2000 (55), 2020/21 (5), mli-1 1999/00 (13), 2007/08 (4), 2013/14 (19), 2014/15 (9).
   Ids: ANG1-001, COD1-005, SDN1-004, MLI1-002. Teste: `python -I revisao/AFC/datas_antes_r1.py` deve dar 0
   (fora os grupos de março do cod-1 2005/06, que somem com o COD1-003).

### 1. Títulos (esperam o Guilherme)
- SDN1-001 (D-AFC-01): `coleta/sdn-1/explicacoes.py` (CORRIGE do clássico de 2026-06-10) — só se o CAS mudar.
- MLI1-003 (D-AFC-04): `coleta/mli-1/edicoes.py` (1993/94; 1990/91).
- SDN1-003 (D-AFC-02): `coleta/sdn-1/edicoes.py` (observação da competição; 1988).

### 2. Estrutura das edições do cod-1 (`coleta/cod-1/edicoes.py`, `ler_rsssf.py`)
- COD1-001: zonas 2015/16 a 2017/18 ("zone de développement X" vira grupo "DE").
- COD1-003: 2005/06 (grupos + torneio final juntos; jogo da Uniffac; datas).
- COD1-004: 2010 (Qualifying Phase e Second Group Phase na mesma fase).
- COD1-002: 1998 ("Final Regional Qualification Tournament" lido como "Final").
- Teste: `python -I revisao/AFC/varredura.py` sem "Final com jogos demais" e sem grupo com mais clubes que a tabela.

### 3. Identidade e cidades de clubes do ang-1 (`coleta/ang-1/clubes_ang.py`)
- ANG1-003 a ANG1-006 (D-AFC-03): juntar as linhagens aprovadas.
- ANG1-007: cidades de 1979 (Vitória AC, Luta, Diabos Negros, 14 de Abril, Construção e Habitação, Diabos Verdes).

### 4. Dados menores
- SDN1-002: vice de 1965 (Al-Shati de Atbara) em `coleta/sdn-1/clubes_sdn.py`.
- TAN1-002: grupos e rodadas de 2001 em `coleta/tan-1/edicoes.py` / `ler_rsssf.py`.
- SDN1-005: nota nos dois jogos de 2009 (`coleta/sdn-1/explicacoes.py`).
- ANG1-009: ordem de 1994, só com prova do regulamento.
- COD1-007: vice de 1971 (cidade), só com terceira fonte.
- SDN1-006: nome das edições até 1998 (`coleta/sdn-1/edicoes.py`).

### 5. Artilheiros (lacuna com fonte acessível)
- ANG1-008 (Wikipédia pt + RSSSF, todas as edições), COD1-009 (fr + RSSSF, 2000-2014/15), TAN1-003, MLI1-004:
  `coleta/<slug>/importar.py` (artilheiros.csv).

## banco-painel (`gerar_dashboard_v2.py`)
- COD1-006: vice e pódio em edição sem campeão (ang-1 2019/20; cod-1 1969, 1970, 2022/23; sdn-1 2022/23; mli-1 2017);
  junto com RC4-018 e RC4-025.
- MLI1-001: edição 1990/91 some (junto com BRASC1-008).

## Fontes novas a usar
- Wikipédia pt "Girabola" (vice, 3º, artilheiro de todas as edições).
- Matrizes dos artigos de temporada da Wikipédia en (segunda leitura de placar: Angola, Tanzânia, Sudão).
- Wikipédia fr da Coupe du Congo (vices e finais 1964-1997) e da LINAFOOT (artilheiros).
