# Revisão: Campeonato Turco-Caicense (`tca-1`)

Data: 24/12/2026 (1ª revisão). Grupo TCA1. Pacote revisado: `970f7a5d` (22/12, "as 8 últimas do ranking"). **Não está no banco
local nem no site.**

**Resumo.**
- Os 27 campeões batem com a Wikipédia en.
- O ogol, que a coleta usou só para os escudos, confere 375 de 397 jogos; as diferenças são do ogol ou do casamento por data.
- A pergunta que o recado deixou, sobre a Academy, tem prova nova do ogol, mas a recomendação é manter como está (**TCA1-001**,
  decisão TCA1-D1).
- 5 achados: 1 médio, 2 baixos e 2 `nao-e-erro`.

## Pacote
- Números iguais aos da ficha: 27 edições, 885 jogos (855 com placar), 45 clubes, 21 gols com autor.
- Teste de carga:
  - o comum dá **TRAVADO** por "jogo em dobro": HAB FC x SWA Sharks FC em 07/04/2012, nos dois mandos (**TCA1-002**);
  - o da CONCACAF dá `tca-1: 27 edições, 885 jogos, 45 clubes novos -> OK`.
- Pontos: as 158 linhas fecham, inclusive o -3 do Master Hammer em 2002/03 e o +1 do SWA em 2001, que são os da página.
- Varredura (`revisao/TCA1/varredura.txt`): os 22 casos do recado. Entre eles a Micro Soccer League de 2001, o Grand Turk United
  com 2 jogos por visita em 2016 e as disputas de colocação no dia da final.

## A. Edições e títulos (TCA1-004, `nao-e-erro`)
- Wikipédia en: 27 de 27 iguais.
- A tabela da en liga o Caribbean All Stars ao artigo do Tropic All Stars, mas o artigo não fala dele. Sem prova, os dois ficam
  separados.
- O artigo "KPMG United FC" confirma que o PWC Athletic é o mesmo clube ("renamed PWC Athletic in 2006").
- 2020/21 não teve campeonato (está fora); 2019/20 tem o SWA Sharks declarado campeão.

## C. Jogos
- ogol (`revisao/TCA1/comparar_ogol.txt`): 375 de 397 iguais, de 2010/11 a 2025/26. As diferenças:
  - em 2010/11 o ogol põe os jogos de janeiro de 2011 em janeiro de 2010; com a data certa os placares batem;
  - em 2025/26 há 7, três delas com 0-0 do ogol (placar não lançado);
  - nas outras temporadas, 1 por edição.
- **TCA1-002** (baixa): os dois jogos HAB x SWA de 07/04/2012 existem. Eram dois tempos de 45 minutos, e o HAB perdeu os dois
  por W.O. O pacote deve mantê-los; a trava do teste comum precisa de uma exceção.
- **TCA1-003** (baixa): faltam no clubes.csv os nomes do ogol "Hab" e "Pedagogue" (2012) e "Small World" (2017), para os escudos.

## D. Artilheiros
- Nenhum no pacote; só há 21 gols com autor.

## E. Clubes
- **TCA1-001** (médio, decisão TCA1-D1): o ogol tem dois clubes em 2018 e 2019, o "AFC Academy" (id 62325) e o "Academy Eagles"
  (id 224537, novo em 2018). De 2021/22 em diante joga só o 224537.
  - O pacote põe 2021/22 a 2025/26 no cadastro do AFC Academy/Jaguars. É como a RSSSF conta ("includes AFC Academy, Academy
    Jaguars") e a Wikipédia en também.
  - O nome do ogol "Academy Eagles" está nos dois cadastros, e o escudo iria para os dois.
  - Recomendação: B (como está), tirando o nome duplicado.
- Homônimo pela D-35: só o Police FC, que já leva "(Turks e Caicos)".
- Provo Haitian Stars, Masters x RMC Master Hammer e os All Stars: sem fonte nova.
- País novo TCA (Turks e Caicos), sem bandeira (agente 1).

## F. Painel
- Não se aplica.

## Perguntas ao Guilherme
1. **TCA1-D1:** o Academy Eagles de 2021/22 em diante é o antigo AFC Academy? (rec.: B, como está; TCA1-001)

## Fontes
- RSSSF: https://www.rsssf.org/tablest/turkscaicoschamp.html , turkscaicos2012.
- Wikipédia (`data/cache/revisao/TCA1/`):
  - https://en.wikipedia.org/wiki/Provo_Premier_League ;
  - https://en.wikipedia.org/wiki/Tropic_All_Stars ;
  - https://en.wikipedia.org/wiki/AFC_Academy ;
  - https://en.wikipedia.org/wiki/KPMG_United_FC .
- ogol: cache da coleta em `data/cache/ogol-tca-1/`, por exemplo
  https://www.ogol.com.br/edicao/liga-ilhas-turcas-e-caicos-2021-22/181741 .
