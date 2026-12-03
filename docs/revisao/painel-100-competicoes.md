# Painel nas 100 competições — revisão PN4 (03/12/2026)

**Resumo.** Abri 1.621 telas do site (100 competições, 14 a 29 por competição) e conferi os 100 arquivos de dados: o site é igual ao
local, não há 404 nem imagem quebrada, e só 2 telas dão erro de JavaScript. Mas há 2 erros altos visíveis (medalhas do Suriname deslocadas
uma edição; campeão oficial fora da tabela mostrado como 1º no Por campeonato) e 6 médios do painel (Por clube que quebra em 803 clubes,
"subiu/caiu" com "—" na Série A 2025, "nullº", tabelas só com J tratadas como 0 V 0 E 0 D, jogos sem placar fora da lista). 18 achados
abertos (2 altos, 6 médios, 10 baixos) e 3 conferências `nao-e-erro`, ids PN4-001 a PN4-021.

Achados em `SCRATCH/achados_PN4.csv`; saídas brutas em `revisao/PN4/`; prints em `SCRATCH/PN4/telas/`.

## 1. Varredura de telas no site

**Como.** `revisao/PN4/varrer_telas.py` (Playwright com o Chrome instalado, sem janela, perfil próprio em `SCRATCH/PN4/chrome-perfil`)
abre https://clubeanalitico.pages.dev e, por competição: História (Pódio, Corrida, Curiosidades), Por campeonato (Resumo, Classificação,
Participantes, Jogos, Artilharia) da 1ª edição com jogos e da última, mais as edições especiais (mesmo ano, pendências do
avisos-do-painel.md) e Por clube (Resumo) do clube com mais títulos e dos clubes suspeitos. Em cada tela: erro de JavaScript, resposta
≥ 400, imagem quebrada, aba vazia, "undefined/NaN/null/Infinity" no texto e print. Resultado por tela em `revisao/PN4/telas_saida.csv`;
por competição em `revisao/PN4/resumo_por_competicao.csv`. Olhei com a ferramenta de imagem: as 100 telas de Pódio e as 100 de Corrida
(em quadros de 8), e ~30 telas avulsas (Participantes, Classificação, Por clube).

**Resultado.**
- Dados do site = dados locais nas 100 (sha256 de `dados/<slug>.js`); `index.html` do site = local (VERSAO c4d7b6b7c4).
- Nenhum 404, nenhuma imagem quebrada, nenhuma aba vazia de verdade.
- Erro de JavaScript em 2 telas, que são a ponta de um defeito maior: **PN4-003** (Por clube quebra em todo clube com participação e
  nenhum jogo no banco: 803 clubes em 56 competições; usa-1 101, gha-1 76, bra-sp-2 72, nor-1 47, uru-1 35...). O Fall River Marksmen
  (usa-1) e o Independencia (uru-1) abrem com a tela vazia.
- "nullº", "NaN" e "null" em 92 telas de 23 competições: **PN4-005**.
- Bandeiras: as 69 olhadas uma a uma, certas. Nomes em inglês: só nomes de fase do bra-rj-1 e do tur-1 (**PN4-012**, **PN4-013**) e
  nomes oficiais de época em inglês decididos antes (EN-015, ex.: "Belgian First Division A").
- "Títulos por estado": não há "?" em nenhuma das 100 (conferido nos dados, `revisao/PN4/titulos_por_estado.txt`); o rótulo "estado"
  aparece em 60 ligas estrangeiras (**PN4-015**) e o Chile tem a mesma região com dois nomes (**PN4-016**).
- Números estranhos: pontos do painel = pontos do banco em todas as linhas comparáveis (0 diferenças); J/V/E/D/GP/GC do painel = banco
  (`revisao/PN4/tabela_painel_x_banco.txt`). Pontos negativos (8) são punições do pacote (ex.: Alki Larnaca 2013/14 −39). Mas as tabelas
  que só têm J e pontos aparecem como 0 V 0 E 0 D e entram nos destaques (**PN4-006**: "Pior campanha do Olimpia: 0,0% em 1911").
- Telas de liga em copa: copa mostra "Fases" no lugar de pontos e não tem lanterna nem corrida (ok); o texto de divisão é estranho nas
  estrangeiras ("Da Colombiano 2ª div.", "Caíram para a Uruguaio 2ª div."): **PN4-009**. "De 1948 a hoje" na Alemanha Oriental e na
  Tchecoslováquia: **PN4-010**.
- Escudos trocados: o painel liga escudo ao clube pelo nome sem acento, e 5 pares de clubes diferentes dividem o mesmo arquivo
  (**PN4-007**: o Olimpia do Paraguai está com o escudo e a cor do Olímpia-SP). Escudos novos do ogol: amostra de 160 dos 1.651 novos
  desde 22/11, 158 certos; 30 pares do `ogol_auto.json` com o mesmo id de equipe, quase todos linhagem; a Sanjoanense brasileira está
  com o escudo da portuguesa (**PN4-008**).
- Já conhecido e não refeito: no celular a página fica mais larga que a tela (pendência do agente 1).

## 2. Mudanças do agente 1 desde 22/11

| Mudança | Resultado |
|---|---|
| Edições do mesmo ano na ordem do pacote (6c776b2a) | **Certa** (PN4-019): Clausura antes do Apertura no México e América Central, Ouverture antes de Clôture no Haiti, Apertura antes de Finalización na Colômbia, no seletor, nas setas e na Corrida (que soma por ano). O rótulo repete ("2024" "2024" no Pódio; "2011 2011" nos selos do Olimpia): **PN4-011**. |
| Campeão oficial fora do 1º (87153fbb, Polônia 1951) | Funciona quando o campeão está na tabela (pol-1 1951, bra-mg-1 1956 dividido). Quando não está (uae-1 1982/83, 1985/86, 1989/90; ecu-2 1988), o pódio do Por campeonato mostra o 1º da tabela: **PN4-002 (alta)**. Ao montar a lista de campeões, uma edição sem classificação some e desloca as medalhas do sur-1: **PN4-001 (alta)**. |
| País criado só com o código ganha nome e confederação (add24eb5) | **Certa**: os 76 países do banco têm nome e confederação (PN4-021). |
| Escudos novos do ogol | 158/160 certos na amostra; colisões em PN4-007 e PN4-008. |
| "Quem subiu e quem caiu" com a 2ª divisão no banco (col, ecu, uru, arg) | **Certo nas 14 amostras** contra a Wikipédia es (PN4-020). Defeito quando as divisões estão fora de sincronia: a tabela inteira com "—" e sem os cartões de rebaixados (Série A 2025, Série B 2025, arg-2 2025, arg-1 2019/20 e 2021, col-1 1996/97 e 1998): **PN4-004**. Texto das divisões estrangeiras: PN4-009. |
| NOMES_EXIBICAO esvaziada (63c69c08) | **Certa**: o banco já tem os nomes com acento; nenhum nome de clube se repete entre países; o "Nautico" do Suriname ficou separado do Náutico (e sem escudo, o que está certo). Mas o mesmo problema volta pelo nome do arquivo de escudo (PN4-007). |

## 3. Jogos sem placar (limite conhecido)

**Medida** (`revisao/PN4/jogos_sem_placar.txt`, banco só leitura): 2.949 jogos sem placar em 75 competições ficam fora do painel:

| Tipo | Jogos | O que é |
|---|---|---|
| `wo` sem gols | 931 | W.O. (a tabela conta a vitória) |
| `awd` sem gols | 502 | decidido no tribunal |
| `wo_m`, `wo_v` | 8 | W.O. de um lado |
| `n/p` | 1.041 | não disputado (cancelado, "dns") |
| `abd` | 467 | abandonado, não vale |

Mais afetadas: arg-1 709 (96 edições), arg-2 356, cod-1 160, mli-1 142, sur-1 115 (incluídas as vitórias "bt" sem placar), tan-1 112,
uru-1 97, ang-1 90, nga-1 72, bra-pe-1 72, mex-1 66, bra-mg-1 63, hai-1 60. O alg-1 tem 14 (7 não disputados em 1979/80, 2 tribunal,
5 abandonados). Além disso, a **observação** de 57.901 jogos (placar de campo, motivo do W.O., "jogo anulado") nunca chega ao painel.
As tabelas estão certas (vêm do pacote); o que não bate é a lista de jogos e o Por clube.

**Recomendação: vira correção, prioridade média** (**PN4-014**, depois de PN4-001, 002, 003 e 004):
- aba Jogos: os decididos (wo, awd, wo_m, wo_v) com "W.O." no lugar do placar e o vencedor destacado; os não disputados e abandonados
  numa linha cinza ("não disputado", "abandonado: não vale");
- a observação como dica (ícone "i") no jogo, na aba Jogos da edição e do clube;
- cartão Jogos: "1.234 disputados + 12 W.O.";
- resumo, duelo, goleadas, mando e totais do clube continuam só com jogos com placar (o duelo já pula placar nulo);
- decisão do Guilherme: PN4-D1 (o que mostrar e se o W.O. conta nos totais do clube).

## 4. Pendências do avisos-do-painel.md: a resposta do painel

Regra geral proposta (PN4-018 e PN4-D3): o clube que jogou e não está na classificação sai da tabela e vai para uma linha embaixo
("Jogaram nesta edição, fora da classificação final: ..."), com nota automática "Classificação parcial" quando a edição tem esses clubes;
lanterna, destaques e Participantes deixam de contá-los (hoje dão "nullº", PN4-005). Repescagem, promoção e desempate seguem sendo da
coleta (fase "Desempate", que o painel já tira da tabela e mostra só em Jogos). Os revisores de cada competição dizem se é erro do pacote
ou limite da fonte.

| Competição | Caso | O painel deveria |
|---|---|---|
| ecu-2 1988 | campeão Delfín (RSSSF), 1º da tabela 9 de Octubre; o Delfín nem está na tabela (6 clubes, um grupo) | PN4-002: pódio só com o campeão oficial e o vice, sem cores na tabela, nota "a tabela é de uma fase". Hoje mostra 9 de Octubre em ouro. |
| uae-1 1982/83 | tabela de 1 linha (Sharjah 1º); campeão Al-Wasl | PN4-002 (idem). Hoje: Sharjah em ouro, "Pontos por vitória: null", destaques com 0. |
| uae-1 1985/86 | Sharjah 1º; campeão Al-Nasr e vice Al-Wasl fora da tabela; pontos estranhos | PN4-002 + PN4-006 (linhas só com J: mostrar "—"). Hoje: pódio "0V·0E·0D". |
| uae-1 1989/90 | título no desempate (Al-Shabab x Al-Wasl), mas o Al-Shabab não está na tabela de 13 | PN4-002 (o mesmo caso: o avisos diz "esperado", mas a tela mostra o Al-Wasl em ouro). O revisor do uae-1 vê se falta uma linha na tabela. |
| cuw-1 | S.U.B.T. em 11 temporadas (repescagem); 1980; 2023/24 (7 clubes) | repescagem: fase "Desempate" na coleta; 1980 e 2023/24: linha à parte + "Classificação parcial". |
| sur-1 | 35 edições com tabela parcial; 2025/26 só o Transvaal | linha à parte + "Classificação parcial" (o pacote já marca "jogos incompletos"); 1929 sem tabela nenhuma: PN4-001 (não pode deslocar as medalhas). |
| tri-1 | 1998 (11 clubes), W Connection em 7 temporadas, 1976 FC Phoenix 2023 a 2025/26 | 1998: parcial; W Connection e Phoenix parecem playoff/promoção: "Desempate" na coleta; até lá, linha à parte. |
| jam-1, hai-1, cok-1, van-1, tah-1 | temporadas com só parte da liga | linha à parte + "Classificação parcial". |
| sam-1 | muitas edições "jogos incompletos"; 2024 (mata-mata?) | parcial; se 2024 for mata-mata depois da liga, a fase entra na edição (não "Desempate"), e o painel mostra a classificação só da liga com a nota. |
| can-1 | 1987, 1988, 2019, 2020 (Inter Toronto) | 2020: a tabela tem 7 dos 8 clubes (falta o York9/Inter Toronto); linha à parte + parcial. Nome diferente entre jogos e tabela: coleta. |
| crc-1, gua-1, slv-1 | clubes da 2ª divisão em anos de promoção | "Desempate" (repescagem) na coleta; até lá, linha à parte. |
| pan-1 | Sporting San Miguelito em 7 torneios | parece nome diferente entre jogos e tabela (coleta); até lá, linha à parte. |
| mex-1 1921/22 | Tigres (1918) | clube que abandonou: a coleta põe no fim da tabela com a nota; o painel mostra a nota. |
| irn-1 1970/71, 1971/72 | grupos da 1ª fase fora da tabela final | a tabela é da fase final: nota "classificação da fase final"; os clubes dos grupos na linha à parte. |
| bel-1 2016/17 a 2018/19 | play-off da Liga Europa com clubes da 2ª divisão | "Desempate"/fase à parte na coleta; o painel já tira da tabela quando a fase começa por "Desempate". |
| arg-1 1912 Asociación | Estudiantes, Gimnasia BA, Porteño | clubes que saíram para a FAF: coleta põe no fim com nota; painel mostra a nota. |

## 5. Varredura de tela (varredura.py e datas_repetidas.py) nas 100

Cópias com as 100 competições em `revisao/PN4/varredura.py` e `revisao/PN4/datas_repetidas.py`; saída completa em
`revisao/PN4/varredura_saida.txt` (9.535 linhas) e `revisao/PN4/datas_repetidas_saida.txt` (1.040 edições). É a visão geral para os
revisores de cada grupo compararem; não virou achado PN4 (cada revisor decide na sua competição).

| Tipo | Linhas | Onde mais |
|---|---|---|
| clube 2 jogos no mesmo dia | 4.593 | gdr-1 479, sc-1 291, hon-1 282, pr-1 268, gua-1 251, slv-1 208, mg-1 204 (ida e volta com a mesma data da fonte) |
| na classificação sem jogar | 1.167 | edições "só tabela" (esperado) |
| 'Grupo Grupo' | 579 | estaduais, Séries B e C, ita-1, ger-1 |
| jogo repetido | 361 | pr-1 82, arg-2 34, bol-1 29, rj-1 26, crc-1 18 |
| fase fora de ordem (datas) | 248 | — |
| pódio x final / classificação x final | 169 / 161 | arg-2 27, uru-2 16, png-1 14, ita-1 14, col-2 13 |
| semifinalista fora do top 4 | 128 | — |
| jogou e não está na classificação | 91 | sur-1 39, cuw-1 16, tri-1 12 (= avisos do agente 1) |
| Final com jogos demais | 71 | usa-1 21, jam-1 13, crc-1 9 |
| fase em inglês | 31 | tah-1 18, mex-1 14, tur-1 8, ncl-1 6 (muitos são "Liguilla", "Play-off", "Hexagonal": aceitáveis) |
| posição repetida | 19 | bra-sp-2 14, bol-1 5 |
| clube contra ele mesmo | 12 | aut-1 8 (SVS Linz 1960/61 a 1963/64), ven-copa 3, cyp-1 2, col-1 1, bra-rj-1 1 |
| campeão não é 1º | 3 | uae-1 3 (PN4-002) |

`datas_repetidas`: mex-1 67, hon-1 52, gua-1 52, slv-1 49, pan-1 45, crc-1 44 edições com clube em 2 jogos no mesmo dia (ida e volta
das finais com a mesma data na fonte, ex.: hon-1 1996/97 Quartas de final em 06/04/1997, dia de rodada da Primeira fase).

Checagem automática dos dados do painel: `revisao/PN4/checar_dados.py` (saída em `checar_dados_saida.txt` e `checar_dados_resumo.csv`).

## Perguntas ao Guilherme

1. **PN4-D1** Jogos sem placar: mostrar os W.O. e decididos no tribunal (e os não disputados/abandonados) na aba Jogos? O W.O. conta nos
   totais do clube? (Recomendo: mostrar todos, com a observação como dica; totais só com placar.)
2. **PN4-D2** Campeão oficial fora da tabela: pódio só com o campeão e o vice oficiais e nota? (Recomendo sim.)
3. **PN4-D3** Clubes fora da classificação: tirar da tabela e listar embaixo com "Classificação parcial"? (Recomendo sim.)
4. **PN4-D4** "Títulos por estado" nas estrangeiras vira "Títulos por região"? (Recomendo sim.)
5. **PN4-D5** Escudo da linhagem (ogol) para clubes que o plano separa (compra de vaga, mudança de cidade)? (Recomendo escudo próprio ou
   nenhum nesses casos.)

Detalhes e provas em `SCRATCH/decisoes_PN4.md`; ordem de correção em `SCRATCH/plano_PN4.md`.

## Arquivos

- `revisao/PN4/varrer_telas.py`, `olhar_tela.py`: telas do site (Playwright). Saída: `telas_saida.csv`, `telas_site_x_local.json`,
  `resumo_por_competicao.csv`.
- `revisao/PN4/checar_dados.py`, `carregar.py`: checagem dos 100 `painel/dados/*.js`. Saída: `checar_dados_saida.txt`,
  `checar_dados_resumo.csv`, `tabela_painel_x_banco.txt`, `titulos_por_estado.txt`, `escudos_colisao.txt`, `jogos_sem_placar.txt`.
- `revisao/PN4/varredura.py`, `datas_repetidas.py` (cópias com as 100) e as saídas.
- Fontes baixadas: `data/cache/revisao/PN4/` (Wikipédia es: Equador 2019 e 2023, Uruguai 2019, 2023 e 2024).
