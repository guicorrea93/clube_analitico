# Revisão: Copa Campeonato de Primera División (`arg-copa-campeonato`)

Data: 23/12/2026 (1ª revisão; prefixo ARGCC). Agente dono: coleta América do Sul. Pacote revisado: commit `f85af3ff`
(`git log --oneline -1 -- data/coleta/arg-copa-campeonato/pacote`). Ainda fora do banco e do site.

**Resumo.** 1 edição, 1 jogo: San Lorenzo 0-1 River Plate (24/05/2014, Juan Gilberto Funes, San Luis; Pezzella), campeão
River e vice San Lorenzo, conferidos com a Wikipédia es e en e com a ESPN. Achados: 2 baixos (o rótulo "2013/14" da edição
e o local sem cidade). Nenhuma pergunta.

## A. Edições e títulos
- Campeão, vice, data, placar e local batem com a es (Copa Campeonato (trofeo), palmarés), a en (Copa Campeonato) e a ESPN
  (cache da arg-1, 24/05/2014). A Superfinal de 2013 (Vélez), que a AFA conta como título de Primera, está na arg-1 e não
  aqui: certo (en: "since this edition the Superfinal was homologated as a domestic cup").
- Ano da edição: as duas Wikipédias chamam a edição de "2014"; o pacote usa "2013/14" com ano_inicio 2013 → **ARGCC-001**.

## B. Classificação
- River 1º, San Lorenzo 2º. Ok.

## C. Jogos
- Local só na observação e sem a cidade ("at Provincial Juan Gilberto Funes") → **ARGCC-002**.
- Varredura (`revisao/ARGCL/varredura_pacote.py`): nada. Teste de carga: OK nos dois (banco de teste apagado). Nenhum jogo em dobro com a arg-1 (pacote e banco; `revisao/ARGCL/duplica_arg1_saida.txt`).

## D. Gols e artilheiros
- Pezzella (72' na RSSSF, 73' na ESPN): duas fontes, D-75 cumprida.

## E. Clubes
- 2 clubes, nenhum novo: todos no banco com o mesmo nome, cidade e região, país ARG e jogos na arg-1; nenhum homônimo nos pacotes de outros países.

## F. Painel
- Não está no banco nem no site (https://clubeanalitico.pages.dev/dados/arg-copa-campeonato.js devolve a página inicial).

## Fontes
- https://es.wikipedia.org/wiki/Copa_Campeonato_(trofeo) ; https://en.wikipedia.org/wiki/Copa_Campeonato ; ESPN em
  data/coleta/arg-1/espn/arg1_2014.json.
