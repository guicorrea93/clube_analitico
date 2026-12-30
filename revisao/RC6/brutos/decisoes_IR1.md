# Reconferência do inventário, grupo IR1 (UEFA): pergunta ao Guilherme (30/12/2026)

Base: `git show e7eb66540:docs/inventario/...`. Os achados novos estão em `novos_IR1.csv`, na mesma pasta.

### IR1-D1 2ªs divisões nacionais extintas: camada 12 ou logo depois da 7?

- **Hoje:** as 2ªs divisões extintas de países que existem hoje ficam na camada 12, a das históricas. Elas vêm depois das 3ª a 5ª divisões ativas, das copas regionais e das ligas do 6º nível. Exemplos:
  - a Tweede Klasse belga (2º nível de 1909 a 2016);
  - a Segunda Divisão portuguesa (2º nível de 1938 a 1990);
  - a Beta Ethniki grega (1962-2019);
  - a Division Two escocesa (1893-1974);
  - as Regionalligen alemãs (1963-1974).
- **Quantas são:** 100 de escopo nacional no inventário: UEFA 30 (mais 20 regionais), AFC 27, CONCACAF 21, CAF 14, CONMEBOL 5 e OFC 3.
- **Opção A:** uma faixa logo depois da camada 7, antes das 3ª a 5ª divisões ativas. Entram as linhas de `divisao` 2 extintas de escopo nacional e as regionais que juntas formavam o 2º nível. É o mesmo tratamento que a D-277 deu às 1ªs divisões de outra época.
- **Opção B:** fica como está, na camada 12.
- **Prova:**
  - docs/coleta/plano-de-coleta.md, seção 1: a fase 3 diz só "2ªs divisões", sem separar a época.
  - A D-277 já pôs na camada 5 a 2ª divisão paralela da Tchecoslováquia de 1977-1993, que também é extinta.
  - Achado IR1-N01.
- **Recomendação:** A. Com B, o pacote `<pais>-2` da fase 3 fica muito tempo sem a parte antiga da história do 2º nível do país (no caso da Bélgica, 1909-2016). A regra vale para todas as confederações: o IR5 precisa ver junto.
- **Ids:** IR1-N01 (bel-nac-tweede-klasse, por-nac-segunda-divisao, gre-nac-football-league, sco-nac-scottish-football-league-division-two, ger-reg-regionalliga-*-1963-1974...).
