# Revisão: Campeonato das Ilhas Virgens Britânicas (`vgb-1`)

Data: 24/12/2026 (1ª revisão). Grupo VGB1. Pacote revisado: `56be6d25` (23/12). **Não está no banco local nem no site.**

**Resumo.** Os 16 campeões batem com a Wikipédia en. O ogol, que a coleta usou só para os escudos, confere 600 de 612 jogos
de 2017/18 a 2025/26. As duas dúvidas de clube do recado têm resposta: o Wolues é de Tortola e o "Rhe Vibe CT105" é o Positive
FC. São 4 achados: 2 baixos e 2 `nao-e-erro`.

## Pacote
- Os números são os da ficha: 16 edições, 1.034 jogos (1.013 com placar), 18 clubes e 618 gols com autor.
- Teste de carga: `vgb-1: 16 edições, 1034 jogos, 18 clubes novos -> OK`.
- Regressão: o `56be6d25` deixou 6 jogos sem data, com "data entre ...".
- Pontos: as 152 linhas fecham, inclusive o -6 do Sugar Boys em 2012/13 ("walking off in the Terry Evans Knockout Cup final").
- Varredura (`revisao/VGB1/varredura.txt`): só os 5 casos do recado.

## A. Edições e títulos (VGB1-003, `nao-e-erro`)
- Wikipédia en: 16 de 16 iguais.
- A final de 2012/13 (Islanders 3-2 One Love) bate com o Virgin Islands News Online, que a en cita.

## B. Classificação
- Os 6 rebaixados de 2012/13 são os da página ("bottom-3 of both groups relegated").
- 2009/10, 2014/15 e 2015/16 vão pela fase alcançada (D-02).
- Quem saiu e fica em último com os resultados valendo (Sea Argo, One Caribbean, Positive) está como a página.

## C. Jogos (VGB1-004, `nao-e-erro`)
- ogol (`revisao/VGB1/comparar_ogol.txt`): 600 de 612 iguais. 2017/18, 2019/20, 2021, 2021/22 e 2022/23 batem jogo a jogo.
- Das 9 diferenças, 5 são 0-0 do ogol (placar não lançado).
- As outras 4 são de 2024/25 e 2025/26. Não há 3ª fonte, e o pacote segue a página.
- Nesses dois anos o ogol troca o mando de 52 jogos.

## D. Artilheiros
- Nenhum no pacote.
- A Wikipédia en tem 2009–10 (a RSSSF, a mesma fonte) e 2021–22 a 2024–25. Pela D-75, só com uma 2ª fonte.

## E. Clubes
- **VGB1-001** (baixa): o Wolues FC está com a ilha em branco. Duas fontes dizem Tortola, contra uma:
  - a Wikipédia en: "based in Road Town";
  - a brmaagd09: "[from Tortola]".
  - Se é o antigo VP Wolves, continua sem fonte.
- **VGB1-002** (baixa): o "Rhe Vibe CT105" do ogol (17 jogos de 2022/23) é o Positive FC: mesmas datas, adversários e placares.
- Homônimos:
  - Lion Heart e Haitian Stars levam "(Ilhas Virgens Britânicas)";
  - "Islanders FC" fica sem sufixo, porque o de Guam já tem o dele.
- País novo VGB, sem bandeira (agente 1).

## F. Painel
- Não se aplica.

## Fontes
- RSSSF: https://www.rsssf.org/tablesb/brmaagdchamp.html , brmaagd09, brmaagd2013 e brmaagd2025.
- Wikipédia:
  - https://en.wikipedia.org/wiki/BVIFA_National_Football_League ;
  - https://en.wikipedia.org/wiki/Wolues_FC .
- ogol: cache da coleta em `data/cache/ogol-vgb-1/`.
