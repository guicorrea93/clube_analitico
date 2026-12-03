# Revisão — Campeonato Carioca (`bra-rj-1`)

Data: 03/12/2026 (4ª rodada, grupo BRA). Revisor: subagente BRA. Nada foi corrigido.

**Resumo.** Os 129 campeões estão certos (FN e Wikipédia pt), mas 15 vices estão errados e no ar (1915-2025), porque a
classificação calculada põe no 2º lugar clubes de fases que o importador não conhece (repescagem, rebaixamento, Série B) e
ordena a fase final pela soma das fases. Os jogos batem 95% com o Futebol Nacional; sobram duplicados (1952, 1953, 1984,
1996), datas impossíveis (2019-2020) e fases misturadas nos anos de Taça Guanabara/Taça Rio. 19 achados: 3 altos, 10
médios, 6 baixos.

Fonte independente: Futebol Nacional (FN), todas as edições baixadas e casadas jogo a jogo
(`revisao/BRA/fn_jogos_bra-rj-1.json`, `fn_comparar_bra-rj-1.txt`, `fn_diferencas_bra-rj-1.csv`). Site = arquivo local
(md5 igual em 03/12).

## A. Edições e títulos
- Conferido: as 129 edições (1906-2026, ligas rivais 1912, 1924, 1933-1937; 1979 e 1979 Especial) contra o resumo do FN e
  o quadro de títulos da Wikipédia pt. Campeões: 129 certos (1907 dividido Fluminense/Botafogo e 1937 FMD São Cristóvão
  como a FERJ). Títulos: Flamengo 40, Fluminense 33, Vasco 24, Botafogo 21 (com 1907), como a Wikipédia.
- Vices: 15 errados — **BRARJ1-001** (1915, 1921, 1922, 1923, 1955, 1972, 1974, 1975, 1983, 1998, 2013, 2017, 2018,
  2020, 2025); 1933 AMEA em dúvida (**BRARJ1-016**).
- As ligas de subúrbio da LMDT (1925-1934) do FN ficaram fora, como a FERJ (não é erro).
- Fontes: FN resumo (https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=CAF3DECC099DB1D10A15062E5DA29A786A90237F8126E74F62C2B9ACAE780838&state=RJ&country=BR);
  https://pt.wikipedia.org/wiki/Campeonato_Carioca_de_Futebol (quadro de títulos por clube).

## B. Classificação final
- **BRARJ1-002** (alta): fase fora de `ORDEM` vale alcance 50 em `importar.classificacao()` — 2017 tem Cabofriense 2º e
  Carapebus 3º (quadrangular de descenso) e o finalista Fluminense em 6º (print: SCRATCH/BRA/rj_2017_class.png); 1915 Rio
  Cricket 2º (Prova Eliminatória); 1921 "Final" = decisão do último lugar da Série B; 1922-1923 clubes da Série B acima do
  2º da Série A; 1998.
- **BRARJ1-003** (alta): fase final em triangular ordenada pela soma da campanha, não pela fase (D-02): 1955, 1972, 1974,
  1975, 1983.
- Rebaixados (55) não conferidos um a um (a tela não mostra a marca).

## C. Jogos
- Total: banco 14.144, FN 14.149. Iguais (data e placar) 13.458 (95%); placar diferente 164; data diferente 379; sem par
  148/143. Por década (iguais/FN): 1900s 80/105, 1910s 560/619, 1920s 1047/1075, 1930s 1116/1138, 1940s 1064/1065, 1950s
  1214/1312, 1960s 1154/1158, 1970s 1588/1616, 1980s 1427/1504, 1990s 1453/1678, 2000s 1028/1064, 2010s 1183/1226, 2020s
  544/589.
- Achados: **BRARJ1-004** fases misturadas 2017-2026; **-005** datas impossíveis (2019-02-29; ano errado em 2019 e 2020);
  **-006** duplicados sem data (1952, 1953, 1984, 1991); **-007** dois jogos no mesmo dia (14 edições, 28 jogos);
  **-008** 1996 com 28 jogos a mais; **-009** 164 placares; **-010** W.O. de 1906 com gols; **-011** W.O. de 1928 (Syrio e
  Libanez); **-012** jogos que faltam (1912 AFRJ, 1980, 1995); **-013** Bangu x Bangu (1991); **-014** datas +1 dia
  (2025-2026, ogol).
- Varredura de tela (cópia em `revisao/BRA/varredura.py`): saída em `revisao/BRA/varredura_saida.txt`.

## D. Gols e artilheiros
- 119 edições com artilheiro: 115 batem com o FN; 4 diferem em 1 gol (**BRARJ1-017**). Autores dos gols não conferidos
  (8% dos gols; pendência conhecida).

## E. Clubes e escudos
- 83 clubes, folha de escudos completa (SCRATCH/BRA/escudos_bra-rj-1.png): nenhum escudo trocado; 7 sem escudo.
- Mesmo cadastro das Séries A-D e Copa para os 29 que estão lá (Volta Redonda, Americano-RJ, Bangu...). Nenhum homônimo
  juntado. Nomes e cidades a acertar: **BRARJ1-018**.

## F. Painel
- Prints no site: Classificação 2017 (erro visível), Pódio. Fases em inglês e fora de ordem: **BRARJ1-015**; "Grupo C" em
  liga única: **BRARJ1-019**. O celular mais largo que a tela já é conhecido (não registrado de novo).

## Seção 7 da ficha (amostra das correções da coleta)
- 1907 dividido (FERJ 1996), 1937 FMD (São Cristóvão), desempate de 1921 (2-1 na prorrogação), séries de subúrbio
  1928-1930 fora e consolação 2009-2012 fora: as cinco batem com o FN e a Wikipédia pt.

## Perguntas ao Guilherme
- Nenhuma decisão nova no Carioca. Os vices têm duas fontes iguais (correção, não decisão).
