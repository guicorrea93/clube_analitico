# Revisão do inventário, grupo INVU2 (UEFA 29 em diante, continentais da UEFA, URS, YUG, TCH, GDR, SAA): perguntas ao Guilherme (30/12/2026)

Base: `git show origin/main:docs/inventario/...` (faebb1870). Achados em `achados_INVU2.csv`, na mesma pasta.

### INVU2-D1 2ª divisão formada por ligas paralelas: camada 4 ou não?

- **Hoje:** o `montar_inventario.camada()` só põe na camada 4 (2ª divisão, fase 3 do plano) a liga de escopo `nacional`. Por isso três 2ºs níveis nacionais ficam fora dela:
  - Gales: Cymru North e Cymru South (escopo regional, camada 5);
  - Bósnia: Prva liga FBiH e Prva liga Republike Srpske (escopo estadual, camada 5);
  - Tchecoslováquia de 1977 a 1993: ČNFL e SNFL (escopo estadual, camada 9, depois das ligas de cidade).
- **Opção A:** camada 4 para as linhas de `divisao` 2 que juntas são o 2º nível nacional (lista fixa no montador, ou uma marca na linha). O escopo regional ou estadual continua como está.
- **Opção B:** fica como está. Essas ligas vão para a fase 4, e a TCH para o fim da lista.
- **Prova:** https://en.wikipedia.org/wiki/Cymru_Leagues (as duas ligas são o 2º nível da FAW); https://bs.wikipedia.org/wiki/Prva_liga_FBiH; https://cs.wikipedia.org/wiki/Česká_národní_fotbalová_liga (2º nível de 1977 a 1993, depois da 2. liga federal, que acabou em 1977).
- **Recomendação:** A. O plano manda fazer todas as 2ªs divisões na fase 3, e estas são as 2ªs divisões desses países.
- **Ids:** wal-reg-cymru-north, wal-reg-cymru-south, bih-bih-prva-liga-federacije-bosne-i-hercegovine, bih-srp-prva-liga-republike-srpske, tch-csr-ceska-narodni-fotbalova-liga, tch-ssr-slovenska-narodna-futbalova-liga (achados INVU2-006 a 008).

### INVU2-D2 Liivimaa karikas na camada 1 (5ª da UEFA)

- **Hoje:** a Livonia Cup (o campeão da Estônia x o da Letônia) está na camada 1, porque toda internacional ativa vai para lá. Ela vem logo depois da Conference League e antes de todas as 1ªs divisões.
- **Opção A:** as supercopas internacionais de dois países vão para a camada 6, junto das supercopas nacionais (8 quando extintas, como a Atlantic Cup e o Superpohár tcheco-eslovaco).
- **Opção B:** fica na camada 1.
- **Prova:** https://en.wikipedia.org/wiki/Livonia_Cup. Ela é intermitente: sem edição em 2006, 2007, 2009, 2010, 2012 a 2017, 2019 a 2022 e 2025. É jogada no inverno, em ginásio coberto (Skonto Hall). A página a põe em "Friendly association football tournaments in Estonia/Latvia" e marca a lista de vencedores como "dubious". A existência dela já foi decidida (europa-bloco5-decisoes.md, decisão 1, MANTER), e isso não muda.
- **Recomendação:** A.
- **Ids:** uefa-int-liivimaa-karikas (INVU2-010).

### INVU2-D3 Campeonato de Liechtenstein (1934-1937) na fase 1?

- **Hoje:** está na camada 8. O plano diz que Liechtenstein "pula a fase 1" porque não tem liga própria hoje. A Ehrenliga do Sarre, também extinta, está na camada 2, porque o Sarre é país extinto.
- **Opção A:** camada 2 (fase 1), como a do Sarre. É o único campeonato nacional do país, com 4 edições oficiais do LFV.
- **Opção B:** fica na camada 8.
- **Prova:** https://en.wikipedia.org/wiki/Liechtenstein_Football_Championship
- **Recomendação:** A. São só 4 edições, e com ela a fase 1 fica completa para os 55 países.
- **Ids:** lie-nac-liechtensteiner-fussballmeisterschaft (INVU2-009).

### INVU2-D4 Copa oficial da liga jogada na pré-temporada: entra ou sai?

- **Hoje:** a seção 4 do guia tira os "torneios de pré-temporada, de inverno ... mesmo da federação". Por essa regra saíram a Virslīgas Ziemas kauss (bloco 4, decisão 12), a Carlsberg Cup dinamarquesa (bloco 2, decisão 28) e a Euro Cup de Malta (bloco 5, decisão 6). Ficaram, com "pré-temporada" escrito na própria observação, estas quatro:
  - a Liigacup da Finlândia;
  - a Deildabikarinn da Islândia;
  - a FAI Super Cup da Irlanda (1998-2001);
  - a Carlsberg Cup da Irlanda do Norte (1972-1973).
- **Opção A:** fica a copa oficial, da federação ou da liga, com os clubes por direito (todos os da divisão, ou os classificados por posição), mesmo jogada antes da liga. Sai o torneio de treino sem título oficial. A regra vai escrita na seção 4 do guia. Por ela, a Euro Cup maltesa voltaria (ela era da MFA, com os classificados às copas da UEFA).
- **Opção B:** sai tudo o que é de pré-temporada. Saem as quatro.
- **Prova:** https://en.wikipedia.org/wiki/Finnish_League_Cup; https://rsssf.org/tablesi/iersupcuphist.html; europa-bloco5-decisoes.md, decisão 6 (Euro Cup).
- **Recomendação:** A, com a frase nova no guia. A Liigacup e a Deildabikarinn são as copas da liga oficiais dos dois países.
- **Ids:** fin-nac-liigacup, isl-nac-deildabikarinn, irl-nac-fai-super-cup, nir-nac-carlsberg-cup (INVU2-012 e 013).

### INVU2-D5 "intermitente" numa competição que acabou

- **Hoje:** 280 linhas do inventário (42 da minha parte) têm situacao "intermitente" e fim diferente de "atual". Exemplos: a Kubok SSSR, a Druga savezna liga, a Mitropa e a Gold Cup norte-irlandesa. O guia (seção 3) diz que "intermitente" é a que "existe, mas teve anos sem edição", e que "extinto" é a que "acabou".
- **Opção A:** extinto sempre que o fim não é "atual", com as lacunas na observação.
- **Opção B:** mudar o guia: "intermitente" também vale para uma extinta que teve anos sem edição.
- **Prova:** docs/inventario/GUIA-PARA-COLETA.md, seção 3, `situacao`.
- **Recomendação:** A. Não muda a ordem: o camada() olha o fim, não a situação.
- **Ids:** a lista está em INVU2-020.
