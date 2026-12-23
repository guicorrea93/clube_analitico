# Revisão: Supercopa Argentina (`arg-supercopa`)

Data: 23/12/2026 (1ª revisão; prefixo ARGSC). Agente dono: coleta América do Sul. Pacote revisado: commit `f85af3ff`
(`git log --oneline -1 -- data/coleta/arg-supercopa/pacote`). Ainda fora do banco e do site.

**Resumo.** 12 edições, 12 jogos (2012-2019 e 2022-2025; 2020 e 2021 não disputadas, certo): campeão, vice, data, placar,
pênaltis, prorrogação e local das 12 finais batem com a Wikipédia es, e 10 com a ESPN. Achados: 3 baixos (o autor "PK
Sand", o local só na observação, artilheiros de fonte única pela D-75). Nenhuma pergunta.

## A. Edições e títulos
- As 12 finais contra a página de cada edição na Wikipédia es e a lista da en: campeão 12/12, vice (o outro finalista)
  12/12, data 12/12, placar 12/12; pênaltis de 2012 (3-4) e 2018 (6-5) certos; prorrogação só em 2025 (3-2, 2-2 nos 90
  min; "aet" na observação; ESPN `STATUS_FINAL_AET`).
- ESPN (liga `arg.supercopa`, `revisao/ARGSC/baixar_espn_dias.py`): 10 de 10 com par iguais em placar e data (2014-2025;
  2012 e 2013 não estão na ESPN); em 2014 a ESPN põe o Huracán como mandante (campo neutro, sem efeito).
- Ano da edição = ano do troféu: certo nas 12 (2013 jogada em 31/01/2014, 2019 em 04/03/2021, 2024 em 06/09/2025, 2025 em
  12/11/2026, com a data real no jogo). A RSSSF chama a de 2018 de "2017/2018"; o pacote usa 2018, como a es.
- Quem jogou: 2015 o San Lorenzo como vice da liga (o Boca ganhou as duas), 2014 o River pela Copa Campeonato, 2025 o
  Estudiantes pelo Trofeo de Campeones: como na es. Edições sem jogo: nenhuma (2020 e 2021 "not held" na en), por isso
  nenhum `fonte_titulo`.

## B. Classificação
- Campeão 1º e vice 2º nas 12. Ok.

## C. Jogos
- Local: os 12 batem com a es (Catamarca, La Punta, San Juan, Córdoba, La Plata, Mendoza 2x, Santiago del Estero 2x,
  Córdoba, Rosario, Córdoba), mas ficam só na observação, em formatos diferentes → **ARGSC-002**.
- Varredura (`revisao/ARGCL/varredura_pacote.py`): nada. Teste de carga: OK nos dois (banco de teste apagado). Nenhum jogo em dobro com a arg-1 (pacote e banco; `revisao/ARGCL/duplica_arg1_saida.txt`).

## D. Gols e artilheiros
- Autores em 2013, 2014, 2016 e 2017 (7 gols), conferidos com a es (nomes iguais; minuto com 1 de diferença em 3). "PK
  Sand" (2016) → **ARGSC-001**. Artilheiros de fonte única → **ARGSC-003** (D-75).

## E. Clubes
- 13 clubes, nenhum novo: todos no banco com o mesmo nome, cidade e região, país ARG e jogos na arg-1; nenhum homônimo nos pacotes de outros países.

## F. Painel
- Não está no banco nem no site (https://clubeanalitico.pages.dev/dados/arg-supercopa.js devolve a página inicial).

## Fontes
- https://es.wikipedia.org/wiki/Supercopa_Argentina e Supercopa_Argentina_2012 a 2025; https://en.wikipedia.org/wiki/Supercopa_Argentina ;
  ESPN https://site.api.espn.com/apis/site/v2/sports/soccer/arg.supercopa/scoreboard?dates=AAAAMMDD (cache em
  data/cache/revisao/ARGCL/espn/).
- Scripts: `revisao/ARGSC/` (trechos.py, partidos_wiki.py, baixar.py, baixar_espn_dias.py) e `revisao/ARGCL/`
  (comparar_espn_dias.py, gera_csv.py).
