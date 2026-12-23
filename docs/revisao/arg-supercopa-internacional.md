# Revisão: Supercopa Internacional (`arg-supercopa-internacional`)

Data: 23/12/2026 (1ª revisão; prefixo ARGSI). Agente dono: coleta América do Sul. Pacote revisado: commit `f85af3ff`
(`git log --oneline -1 -- data/coleta/arg-supercopa-internacional/pacote`). Ainda fora do banco e do site.

**Resumo.** 4 edições, 4 jogos (2022-2025): campeão, vice, data, placar, pênaltis, prorrogação e local batem com a
Wikipédia es (e 2022 com a ESPN). Achado: 1 baixo (local só na observação). Nenhuma pergunta.

## A. Edições e títulos
- 2022 Racing 2-1 Boca (20/01/2023, Al Ain); 2023 Talleres x River 0-0, prorrogação e pênaltis 3-2 (05/03/2025, Estadio
  General Pablo Rojas, "La Nueva Olla", Assunção); 2024 Vélez 2-0 Estudiantes (08/07/2025, Avellaneda); 2025 Rosario
  Central 3-1 Estudiantes (26/09/2026, Santiago del Estero): 4 de 4 com a es (página de cada edição e palmarés).
- Vice = o outro finalista nas 4. Em 2023 o River era o 1º da tabela e o campeão do Trofeo: jogou o 2º (Talleres), como na es.
- Ano da edição = ano do troféu, com a data real do jogo (2023 jogada em 2025): certo. Nenhuma edição sem jogo.
- Mando: em 2022 a es põe o Racing como local e a RSSSF e a ESPN o Boca (campo neutro): sem efeito.

## B. Classificação
- Campeão 1º e vice 2º nas 4. Ok.

## C. Jogos
- Local certo nas 4, mas só na observação → **ARGSI-001**.
- Varredura (`revisao/ARGCL/varredura_pacote.py`): nada. Teste de carga: OK nos dois (banco de teste apagado). Nenhum jogo em dobro com a arg-1 (pacote e banco; `revisao/ARGCL/duplica_arg1_saida.txt`).

## D. Gols e artilheiros
- Sem autores (a RSSSF não os traz). Não conferido.

## E. Clubes
- 7 clubes, nenhum novo: todos no banco com o mesmo nome, cidade e região, país ARG e jogos na arg-1; nenhum homônimo nos pacotes de outros países.

## F. Painel
- Não está no banco nem no site (https://clubeanalitico.pages.dev/dados/arg-supercopa-internacional.js devolve a página inicial).

## Fontes
- https://es.wikipedia.org/wiki/Supercopa_Internacional e Supercopa_Internacional_2022 a 2025; ESPN `arg.supercopa`.
