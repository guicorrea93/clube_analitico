# Plano de correção: cub-1 (1ª revisão, 16/12/2026)

## coleta-concacaf
1. Código comum (junto com os consertos da caixa de 15/12 e o GUY1-003, antes da lca-1):
   - coleta/comum-concacaf/rsssf_concacaf.py: notas de várias linhas que continuam na linha do jogo de baixo (CUB1-006); linha de tabela com posição "=8." (CUB1-001).
   - classificacao_comum.rebaixados_do_ano: coluna "Ascenso", perdedor do "Relegation Playoff" e frases "relegated" das notas (CUB1-002; LBY1-001).
2. coleta/cub-1/importar.py:
   - NIVEL_FASE: fases do Clausura acima do Apertura e Repescagem abaixo do Clausura (CUB1-003, alto);
   - classificacao() de 1999/00 a 2003: números das tabelas publicadas, com os pontos dos pênaltis (CUB1-005, alto);
   - artilheiros só com duas fontes (CUB1-013).
3. coleta/cub-1/explicacoes.py: 3º de 2002/03 (CUB1-004, alto); rebaixados de 1980, 1982 e 2009/10 (CUB1-002, alto, depois da CUB1-D5); W.O. com o vencedor da nota (CUB1-007); explicações de 2003 e 2004/05 refeitas (CUB1-006).
4. coleta/cub-1/edicoes.py: 3 pontos por vitória em 1998 (CUB1-008); 1912 e 1948 com a página (CUB1-018); notas de 1913-1918 e 1930 (CUB1-017).
5. coleta/cub-1/ler_rsssf.py: grupos (CUB1-009), nomes de fase (CUB1-010), VICES_PAGINA (CUB1-011), coluna Third da lista (CUB1-012).
6. coleta/cub-1/clubes_cub.py: as decisões CUB1-D1 a D3 (CUB1-014 a 016).
7. Baixos: CUB1-019 (autores.py), CUB1-020 (documentar.py).
Fontes novas: Wikipédia es e en (artilheiros, vices de 1912 e 1925), RSSSF cubatops.html, ogol (cache) para conferir os jogos de 2014 a 2025.

## banco-painel
- CUB1-021: bandeira de Cuba e os 16 escudos (o do FC La Habana não vai para o La Habana FC de 1916). A cub-1 não está no site; pela regra de 16/12, só entra depois dos altos CUB1-001 a 005.
