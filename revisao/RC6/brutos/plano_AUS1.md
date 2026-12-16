# Plano de correção: Campeonato Australiano (aus-1), 1ª revisão de 16/12/2026

A aus-1 não está no banco local nem no site: nada está no ar. Pela regra de 16/12, só entra no site depois dos altos.

## coleta-asia

### Antes de ir ao site (altos)
1. coleta/aus-1/importar.py classificacao() e tabela(): **AUS1-001** (D-02: ordem pela fase alcançada e números com a fase
   final somada, como a usa-1; 2002/03 com o Grupo do título pela D-74). Precisa da fase final completa (item 3).
2. coleta/aus-1/fontes.py wiki_tabela() / importar.py tabela_da_wiki(), ou a linha da aushist em ler_rsssf.py: **AUS1-002**
   (1994/95: 24 jogos, 4-2-1-0, Knights 70).

### Código que se repete (corrija antes da próxima liga; mesma família da tha-1 e da mas-1)
3. coleta/aus-1/ler_rsssf.py pagina(): **AUS1-003** (o "fora" depois de "Topscorers Regular Season" tira a fase final de
   1997/98, 1998/99 e 2000/01).
4. ler_rsssf.py _data() / mes_dia(): **AUS1-004** (datas "[11 Oct 96]") e **AUS1-032** (cabeçalho "[Oct 14,15]", RC5-129).
5. importar.py (troca de datas ogol x RSSSF): **AUS1-011** (data contra duas fontes não fica, nos dois sentidos).
6. importar.py classificacao() ("caiu" e "premier"): **AUS1-007** (rebaixados, linhas "Relegated:" da aushist),
   **AUS1-015** (Premier pelo 1º da tabela), **AUS1-009** (clube excluído no fim, regra RSA1-006).
7. ler_rsssf.py (tabela da aushist): **AUS1-006** (1990/91 Wollongong Makedonia colado no número).
8. explicacoes.py JOGO_CORRIGE / AWD: **AUS1-031** (10 mandos invertidos da RSSSF), **AUS1-012** (jogos dados de 1979 e 1987),
   **AUS1-017** (1983 APIA e West Adelaide).
9. importar.py (artilheiros.csv): **AUS1-005** (tirar a soma da fase final; 20 temporadas com duas fontes, D-75).
10. fontes.py ogol(): **AUS1-013** (hora em Brasília).

### Depois da decisão do Guilherme
11. AUS1-D1 (ozfootball): **AUS1-018** (2.259 jogos de 1984 a 1993/94 e 23 da fase final), datas que faltam (AUS1-004).
12. AUS1-D2 e AUS1-D3: **AUS1-021** a **AUS1-024** (coleta/aus-1/clubes_aus.py).

### No ritmo normal
13. **AUS1-008** (saídas), **AUS1-010** (motivo das punições), **AUS1-014** (1979 bônus), **AUS1-016** (formato de 1987 e
    fases pós-temporada), **AUS1-025** (KB United 1984), **AUS1-019**, **AUS1-020** e **AUS1-029** (só com 3ª fonte).

## banco-painel
- **AUS1-030** bandeira au.png (país novo AUS), na carga.
