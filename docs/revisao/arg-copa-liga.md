# Revisão: Copa da Liga Argentina (`arg-copa-liga`)

Data: 23/12/2026 (1ª revisão; prefixo ARGCL). Agente dono: coleta América do Sul. Pacote revisado: commit `b536583e`
(`git log --oneline -1 -- data/coleta/arg-copa-liga/pacote`). Ainda fora do banco e do site.

**Resumo.** 7 edições e 980 jogos: os 6 campeões e os 6 vices certos, 2020 da Superliga sem campeão nem vice (D-31), e os
980 jogos conferidos com uma fonte que a coleta não usou (ESPN ou Wikipédia en/es): placares 980 de 980 iguais. O defeito
grande é de data: 47 jogos da Copa Maradona 2020 (inclusive a final) com o ano errado (2021-12, 2022-01, 2022-12), pelo
leitor comum de datas das copas. Achados: 4 médios, 3 baixos e 1 `nao-e-erro`; nenhum alto. Uma pergunta ao Guilherme
(ARGCL-D1: a Copa de la Superliga junto ou à parte).

## A. Edições e títulos
- As 7 edições (2019, 2020 Superliga, 2020, 2021 a 2024) contra a Wikipédia es e en (listas de campeões e páginas de cada
  edição): campeão 6 de 6, vice 6 de 6, placar da final 6 de 6 (pênaltis de 2020 e 2024 nos campos próprios; prorrogação
  só na final de 2024, como na en). 2020 da Superliga: abandonada depois da 1ª rodada, sem campeão e sem vice (en
  "Cancelled"; D-31 cumprida: ninguém com `vice`).
- 3º e 4º (perdedores das semifinais): 2019 e 2021-2024 batem com a en.
- 2025 sem copa da liga: certo (a es chama a de 2024 de "quinta y última edición").
- A copa da liga não duplica a arg-1: 0 dos 980 jogos têm par (mesmos clubes, até 1 dia) na arg-1 do pacote ou do banco;
  a arg-1 deixa as copas da liga de fora, como a es e a en (já registrado em arg-1.md) → **ARGCL-008** (`nao-e-erro`).
- Escopo: as duas Wikipédias e a Liga contam a Copa de la Liga Profesional só de 2020 a 2024; a Copa de la Superliga é
  outro troféu → pergunta **ARGCL-D1**.

## B. Classificação
- Calculada por fase alcançada e pontos da campanha (D-02): amostra 2019, 2020 e 2024 conferida linha a linha; os "pontos
  fora de ordem" da varredura (16) são todos de fase alcançada. Em 2020, os da fase do campeão ficam acima dos da fase de
  complementação e da final dela, como o recado diz.
- 2023: as tabelas dos grupos da RSSSF (com colunas de desempate) não são lidas; conferi à parte: 28 de 28 linhas fecham
  com os jogos (`revisao/ARGCL/tabelas_2023_saida.txt`). Mas por isso a 1ª fase de 2023 ficou como mata-mata no
  `fases.csv` e a edição como "mata-mata" → **ARGCL-003**.
- Interzonais de 2021-2024 sem grupo: certo no pacote (o jogo é entre zonas), mas a tabela do grupo precisa deles (14
  jogos por clube) → **ARGCL-007** (para conferir na carga).

## C. Jogos
- 980 jogos, todos da RSSSF. Conferidos todos, cada um com uma fonte independente:
  - 2021-2024 (785): ESPN, liga `arg.copa_lpf` (baixada nos dias dos jogos, `revisao/ARGCL/baixar_espn_dias.py`): 782
    iguais em placar, pênaltis e data; 2 com a data um dia antes (**ARGCL-004**, a es confirma a ESPN); 1 suspenso e
    completado depois (**ARGCL-006**).
  - 2020 Copa Maradona (134): ESPN do cache da arg-1 (a coleta da copa não o usou): 134 placares iguais; 87 datas certas e
    47 com o ano errado → **ARGCL-001** (lista em `revisao/ARGCL/datas_2020_saida.txt`).
  - 2019 (49): Wikipédia en (Football box de todos os jogos): 49 de 49 em placar, data e pênaltis.
  - 2020 Superliga (12): Wikipédia es: 12 placares iguais; River x Atlético Tucumán foi W.O. e está como jogo disputado
    (**ARGCL-002**); Aldosivi x Racing com 14/03 (RSSSF) e 15/03 (es), sem 3ª fonte (a ESPN não tem essa copa): não
    registrado.
  - Mata-mata de 2020-2024 contra a en: 30 de 30 (as duas finais de 2020 só batem com o ano trocado).
- Local: estádio e cidade só na observação, com a letra da província → **ARGCL-005** (mesmo defeito da ARG3-022).
- Varredura (`revisao/ARGCL/varredura_pacote.py`, cópia da HUN1): 38 "data fora dos anos da edição" (= ARGCL-001), "fase
  fora de ordem" e "pódio x final" em 2020 (efeito da data errada e do nome "Final de complementação", esperado); nenhum
  jogo repetido, nenhum clube com 2 jogos no mesmo dia dentro do pacote (com o banco: San Lorenzo e Talleres em
  12/12/2021, efeito do ARGCL-001).
- Teste de carga: OK nos dois (`coleta/comum-sulamerica/testar_carga.py` e `coleta/comum/testar_carga.py`; banco de teste
  apagado). O teste comum não pega o ARGCL-001 porque aceita datas até ano_fim + 1.

## D. Gols e artilheiros
- Sem autores (a seção da copa na RSSSF não os traz; limite de fonte dito no recado). Não conferido.

## E. Clubes
- 34 clubes, nenhum novo: todos no banco com o mesmo nome, cidade e região, país ARG e jogos na arg-1. Nenhum homônimo nos
  pacotes de outros países.

## F. Painel
- Não está no banco nem no site (https://clubeanalitico.pages.dev/dados/arg-copa-liga.js devolve a página inicial). Para a
  carga: **ARGCL-007** (2020 Superliga sem campeão com "1º colocado", como na ARGCOPA-002; tabela dos grupos com os
  interzonais).

## Fontes
- https://es.wikipedia.org/wiki/Copa_de_la_Liga_Profesional e as páginas de cada edição (Copa_de_la_Superliga_2019,
  Copa_de_la_Superliga_2020, Copa_de_la_Liga_Profesional_2020 a 2024); https://en.wikipedia.org/wiki/Copa_de_la_Liga_Profesional
  e 2019_Copa_de_la_Superliga ... 2024_Copa_de_la_Liga_Profesional;
- ESPN: https://site.api.espn.com/apis/site/v2/sports/soccer/arg.copa_lpf/scoreboard?dates=AAAAMMDD (cache em
  data/cache/revisao/ARGCL/espn/) e data/coleta/arg-1/espn/ (2020/21);
- RSSSF (a da coleta, para ver a linha): https://www.rsssf.org/tablesa/arg2019.html a arg2024.html.
- Scripts: `revisao/ARGCL/` (espn.py, comparar_espn_dias.py, comparar_en.py, datas_2020.py, tabelas_2023.py,
  duplica_arg1.py, varredura_pacote.py, gera_csv.py).

## Perguntas ao Guilherme
- **ARGCL-D1:** a Copa de la Superliga (2019 Tigre; 2020 sem campeão) fica junto com a Copa de la Liga Profesional, como no
  escopo A, ou vira competição à parte, como a opção B das supercopas? Recomendação: à parte (B).
