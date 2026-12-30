# Perguntas ao Guilherme: inventário da CONMEBOL (grupo INVS, 30/12/2026)

### INVS-D1 Nível (divisao) das ligas estaduais e locais fora do Brasil

- **Hoje:** na CONMEBOL, fora do Brasil, as ligas estaduais e locais levam o nível da própria liga: as 237 ligas argentinas, as 195 da UFI, as 25 Etapas Departamentales do Peru e as 22 Segundas Categorías provinciais do Equador têm divisao 1, e a Bolívia tem 1/2/3. Como a camada 5 ordena pelo nível, essas ~500 linhas ficam nas posições 34 a 586 da lista da CONMEBOL, à frente das 3ªs divisões nacionais (Torneo Federal A na 600, Primera B Nacional paraguaia, Tercera A chilena).
- **Opção A:** divisao = nível nacional, como manda o guia (seção 3) e como fazem a UEFA e a CAF. Só o Brasil continua com o nível do estado. Gerar a ordem de novo.
- **Opção B:** manter o nível local e mudar a regra da camada 5 na CONMEBOL: as nacionais primeiro, depois as estaduais.
- **Prova:** GUIA-PARA-COLETA.md, seção 3 ("Ligas regionais e estaduais também levam o nível nacional"); as próprias observações ("5º nível desde 2025", "fase provincial da Segunda Categoría (4º nível)", "hoje 3º nível"); https://es.wikipedia.org/wiki/Sistema_de_ligas_de_fútbol_de_Paraguay
- **Recomendação:** A.
- **Ids:** INVS-027, INVS-039.

### INVS-D2 As 237 ligas locais argentinas e as 195 da UFI

- **Hoje:** uma linha por liga, todas na camada 5. A entrada delas já foi decidida (rodada 4, item 2: MANTER). Quase nenhuma tem fonte de jogos: 167 das 195 da UFI e 42 das argentinas não têm nem o ano.
- **Opção A:** ficam as linhas, mas marcadas "sem fonte / conjunto", fora dos lotes da coleta até você decidir liga por liga.
- **Opção B:** viram linhas de conjunto (uma por federação departamental ou provincial, como manda a seção 6 do guia, que fala em ~25 linhas por nível), com as ligas listadas na observação.
- **Prova:** GUIA-PARA-COLETA.md, seção 6; rodada4-decisoes-arg.md, item 40 ("Sin datos"); https://es.wikipedia.org/wiki/Anexo:Ligas_regionales_de_fútbol_en_Paraguay
- **Recomendação:** A agora, para não travar a coleta, e B quando a coleta chegar a elas.
- **Ids:** INVS-037.

### INVS-D3 Pacote por nível x linha por competição

- **Hoje:** os pacotes `<pais>-2` e `<pais>-3` juntam o 2º e o 3º nível de cada época, com o torneio que era o nível naquela época. O inventário lista cada competição pela linhagem própria. Assim, linhas marcadas "falta" já têm parte dos anos coletada em outro slug: a Primera C argentina (1900-1985 no arg-3), a Primera C paraguaia (1939-1996 no par-3), a Tercera A chilena (1981-2011 no chi-3), a Copa Perú (2006-2024 no per-3), a Segunda B e o Aspirantes venezuelanos (no ven-3), a Serie B e a DIVHA chilenas (no chi-2), a Intermedia argentina e a peruana (no arg-2, arg-3 e per-2).
- **Opção A:** o inventário marca a era que já está no pacote como parte (parte_de + o slug do pacote, com o período na relacao), e a linha segue na lista só com os anos de fora.
- **Opção B:** os pacotes se refazem pela linhagem da competição.
- **Prova:** os edicoes.csv dos pacotes (ex.: data/coleta/arg-3/pacote/edicoes.csv, par-3, chi-3, per-3); https://es.wikipedia.org/wiki/Tercera_División_A_de_Chile ("fue la tercera categoría de Chile hasta 2011"); https://es.wikipedia.org/wiki/Primera_División_C_(Paraguay)
- **Recomendação:** A. É regra nova para todas as confederações, e o guia (seção 5) precisa de uma linha sobre isso.
- **Ids:** INVS-015 a INVS-025, INVS-029, INVS-030.

### INVS-D4 Trofeo de Campeones de la Superliga (2019)

- **Hoje:** é linha própria ("antecessora sem unificação", rodada4-decisoes-arg.md, item 15), mas o pacote arg-trofeo-campeones já tem a edição de 2019 (Racing x Tigre). Na Copa de la Superliga, a coleta fez o contrário: um pacote próprio (arg-copa-superliga), separado da Copa de la Liga.
- **Opção A:** a linha vira parte do Trofeo de Campeones de la LPF, com o slug arg-trofeo-campeones.
- **Opção B:** o pacote tira a de 2019, e ela vira um pacote próprio quando for coletada.
- **Prova:** data/coleta/arg-trofeo-campeones/pacote/edicoes.csv; https://es.wikipedia.org/wiki/Trofeo_de_Campeones_de_la_Liga_Profesional (a numeração começa em 2020)
- **Recomendação:** B, para seguir a decisão 15 e o par Copa de la Superliga / Copa de la Liga. Se for para mexer menos, A.
- **Ids:** INVS-014.
