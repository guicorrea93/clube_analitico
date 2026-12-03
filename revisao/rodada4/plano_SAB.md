# Plano de correção — grupo SAB (arg-2, col-2, ecu-2, uru-2), 03/12/2026

Todos são da coleta América do Sul (agente 4). Ordem: gravidade x tamanho x custo. Decisões D-26 a D-32 em
decisoes_SAB.md. Depois de cada correção: importar.py, conferir.py, testar_carga, documentar.py e os scripts da revisão
(revisao/SAB/datas_ano_errado.py, duas_divisoes.py, sobe_desce.py, varredura.py) devem dar zero no que foi corrigido.

## coleta-sulamerica

### 1. Leitor comum `coleta/comum-sulamerica/rsssf_sul.py` (vale para todas as ligas; fazer antes da próxima coleta)
- **ARG2-004** (média, 2.000 jogos): `ler().fixa_data`: ano escrito numa data vale só para a linha; virada de ano uma vez e
  nunca além de `ano_fim`. Depois reimportar a arg-2 e rodar `datas_ano_errado.py` em todas as ligas (a arg-1 tem 328 jogos
  fora da temporada em 1922-1928, 1950, 1969, 1980, 1986-87: ver se é o mesmo defeito).
- **URU2-003** (baixa): reconhecer "[Mmm d, <estádio>]" como data.

### 2. `coleta/arg-2/clubes_arg2.py`
- **ARG2-002** (alta): "CA Talleres" / ESPN "Talleres de Remedios" 2024-2025 -> Talleres de Remedios de Escalada.
- **ARG2-003** (alta): "Club Atlético Unión" 2015 / ESPN "Unión (MDP)" -> clube novo "Unión de Mar del Plata".
- **ARG2-014** (baixa): só se a D-31 for B.

### 3. `coleta/arg-2/edicoes.py`
- **ARG2-001** (alta): campeão de 1970 conforme D-26 (rec.: Ferro, vice Almirante Brown).
- **ARG2-011** (média): 2014 conforme D-28 (rec.: sem campeão).
- **ARG2-006** (média): incluir o "Relegation Group" de arg2-70 (28 jogos) como "Grupo do rebaixamento".
- **ARG2-013** (baixa): edição 2026 (D-01). Fontes: RSSSF arg2026 quando sair, ESPN arg.2 2026, Wikipédia es.

### 4. `coleta/arg-2/importar.py`
- **ARG2-007** (alta): classificação calculada com todos os jogos em 1969, 1970, 2004/05, 2005/06, 2006/07 (D-02 A).
- **ARG2-010** (baixa): sem vice quando não há campeão (1948).
- **ARG2-004** (parte): o aviso "jogo adiado" só quando dia/mês diferem.

### 5. `coleta/arg-2/explicacoes.py` (CONSERTA_TEXTO / CORRIGE)
- **ARG2-005** (média): tirar o "[R]" do Talleres (RE) na tabela de arg2-39.
- **ARG2-008** (média): apagar as linhas repetidas do Reducido 2024 (Madryn x San Miguel, All Boys x Colón).
- **ARG2-017** (média): 1996/97, ler a rodada interzonal uma vez só (32 jogos duplicados; ou em edicoes.py).
- **ARG2-004** (parte): arg2-27 "[Jan 8, 1932]" -> 1928.
- **ARG2-012** (média): só depois de 3ª fonte (BDFA, jornais) para os 25 placares da lista revisao/SAB/arg2_amostra_es.txt.

### 6. `coleta/arg-2/outras_fontes.py`
- **ARG2-009** (média): `casar()`, 1º passo, exigir um lado reconhecido; limpar os 7 jogos e os nomes ESPN errados do
  clubes.csv (lista em revisao/SAB/arg2_espn_trocado.txt).

### 7. `coleta/ecu-2/importar.py` e `wiki_tabelas.py`
- **ECU2-001** (alta): classificação pela tabela acumulada (ou calculada com todos os jogos) em 2000, 2014-2018,
  2021-2024.
- **ECU2-002** (alta): vice de 2018 = América de Quito (sai junto com o ECU2-001).

### 8. `coleta/ecu-2/clubes_ecu2.py` e `edicoes.py`
- **ECU2-003** (alta): 1988 conforme D-30 (rec.: clube novo "9 de Octubre de Manta", campeão e 1º).
- **ECU2-004** (média): vices de 30 edições pela lista da RSSSF (ecua2champ), conferidos com a es.
- **ECU2-006** (baixa): cidades de 15 clubes (Wikipédia es).
- **ECU2-007** (baixa): edição 2026 (D-01).
- **ECU2-005** (média): 2009 Deportivo Azogues x Imbabura, só com 3ª fonte.

### 9. `coleta/uru-2/importar.py` (e `campeoes_wiki.py`)
- **URU2-001** (alta): vice = 2º da tabela anual em 2009/10-2025; o playoff do 3º acesso não reordena a tabela; usar o
  "segundo" da ficha da es como 2ª fonte do vice.
- **URU2-002** (baixa): 28 vices pela lista da Wikipédia es.

### 10. `coleta/uru-2/explicacoes.py`
- **URU2-004** (baixa): 2018 Cerro Largo x Tacuarembó, data 2018-10-06 e texto fora do gols_texto.
- **URU2-005** (média): 3 jogos, só com 3ª fonte.

### 11. `coleta/col-2/edicoes.py`, `explicacoes.py`, `wikipedia_jogos.py`, `clubes_col2.py`
- **COL2-001** (alta): 2025 conforme D-27 (rec.: 2025-I e 2025-II).
- **COL2-002** (média): vice de 2002 conforme D-29.
- **COL2-003** (baixa): 2026-I e 2026-II (D-01).
- **COL2-004** (baixa): nome do link da Wikipédia com "|" no nomes_fonte; cidades de 4 clubes.

## banco-painel
- Nada novo do grupo: o lado do painel já está em PN4-002 (pódio quando o campeão não é o 1º: ecu-2 1988), PN4-004 (ano
  seguinte fora de sincronia) e PN4-014 (jogos sem placar). Depois das correções acima, recarregar arg-2, col-2, ecu-2 e
  uru-2.
