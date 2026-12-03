# Revisão: Argentino 2ª divisão (`arg-2`)

Revisão do grupo SAB, 4ª rodada, 03/12/2026. Pacote (b2412889) = banco = site (dados/arg-2.js igual ao local).

**Resumo:** 142 edições, 38.503 jogos, 204 clubes conferidos; campeões, vices e acessos batem com as fontes quase todos.
Três erros altos de clube e título: o Talleres de Remedios de Escalada (2024-25) e o Unión de Mar del Plata (2015) estão
juntados com os clubes da 1ª, e 1970 tem o campeão (D-26) e a tabela errados. O leitor da RSSSF erra o ano de 2.000 jogos.
Achados: 4 altos, 8 médios, 5 baixos (2 baixos são `nao-e-erro`). Ids ARG2-001 a ARG2-017 (SCRATCH/achados_SAB.csv).

## A. Edições e títulos
- **Conferido:** as 142 edições contra a lista da RSSSF (arg2champ), a lista da Wikipédia es "Primera B (Argentina)"
  (1934-1985) e "Primera B Nacional" (1986/87-2026), as páginas de temporada da es e as dos clubes.
- **Divisão certa em cada época:** sim (Segunda/Intermedia/Primera B até 1985, Nacional B desde 1986/87; a Primera B
  Metropolitana fica de fora depois de 1986, como diz o escopo).
- **Campeões:** 138 certos. Em dúvida: 1970 (ARG2-001, D-26), 2014 Zonas A e B (ARG2-011, D-28: es e en dizem "No hubo"),
  1899-1900 Banfield (ARG2-014, D-31) e 1906 reservas (D-32, pendência da coleta).
- **Vices:** 1948 tem vice sem campeão (ARG2-010); 1963, 1976 1º, 1982, 1983, 1999/00 seguem a fase decisiva da RSSSF e a
  es usa outro critério (ARG2-016, `nao-e-erro`).
- **Acessos e rebaixamentos (painel, pela arg-1 do ano seguinte):** 1937-2025 batem com a "Movilidad interdivisional" da es
  e com a lista da Primera Nacional (ARG2-015), fora ARG2-002, ARG2-003 e ARG2-005.
- **Falta:** a Primera Nacional 2026, já terminada (ARG2-013).

## B. Classificação
- **Conferido:** todas as edições (jogos da tabela x jogos do pacote; 1º com menos pontos que outros).
- **Achados:** ARG2-007 (alta): 1969, 2004/05, 2005/06 e 2006/07 usam a tabela de uma fase ou do Clausura (16 ou 19 jogos) e
  1970 põe o Ferro em 7º; contra a D-02 A. A promoção contra a 1ª está fora da tabela (fase "Desempate", plano 2.2):
  conferido nas 11 edições, ok.
- **Avisos do painel:** a arg-2 não tem mais aviso (corrigido em b2412889).

## C. Jogos
- **Amostra:** 4.045 jogos de 11 temporadas (1938, 1945, 1955, 1965, 1970, 1975, 1985, 1990/91, 2005/06, 2015, 2023)
  contra as páginas da Wikipédia es: 3.908 iguais, 25 placares e 104 datas diferentes, 7 jogos sem placar no pacote
  (ARG2-012; lista em revisao/SAB/arg2_amostra_es.txt). Os anos 1920 não têm resultados na es (1928) e 1995/96 e 2005/06 só
  têm as finais.
- **Datas:** 2.000 jogos com o ano errado e 1 data inválida (ARG2-004; lista em revisao/SAB/arg2_datas_ano_errado.txt).
- **Varredura:** 2 jogos duplicados no Reducido 2024 (ARG2-008) e 32 em 1996/97: as rodadas interzonais estão uma vez em
  cada grupo (ARG2-017). Os 190 "clube com 2 jogos no mesmo dia" vêm quase todos das datas erradas do ARG2-004 e das
  rodadas antigas sem data exata (1904-1905, 1931-1932).
- **Faltam jogos:** o grupo do rebaixamento de 1970 (ARG2-006).
- **ESPN:** 8.063 jogos ligados; 7 ligados ao jogo errado (ARG2-009).

## D. Gols e artilheiros
- 19 edições com artilheiro; soma dos gols com autor nunca maior que o placar (conferido no pacote). Não conferi a lista
  de artilheiros contra fonte externa (fora do tempo).

## E. Clubes
- **Duplicados e juntados:** clube em duas divisões ao mesmo tempo (revisao/SAB/duas_divisoes.py) e nomes parecidos
  (revisao/SAB/duplicados.py): Talleres (RE) 2024-25 no Talleres de Córdoba (ARG2-002) e Unión de Mar del Plata 2015 no
  Unión de Santa Fe (ARG2-003); Talleres (RE) 1939 como reservas (ARG2-005). Os outros cruzamentos de data são o ano
  errado do ARG2-004. Nenhum outro cadastro duplicado entre arg-1 e arg-2.
- **Pontos do recado da coleta (item 7):** "Nacional", "Liniers", "Rivadavia" da Amateurs, "Lomas", "Florida", "Bella
  Vista", "Albion" (1925-1934): sem fonte nova que confirme ou negue; 19 clubes sem cidade (os antigos). Gimnasia e San
  Martín das páginas anuais: nenhum caso em duas divisões ao mesmo tempo.
- **Escudos:** o Talleres (RE) de 2024-25 aparece com o escudo do Talleres (C) (vai junto com o ARG2-002). Folha de escudos
  não montada (já há PN4-007/CL4-001 para a chave do arquivo).

## F. Painel (site)
- Telas no site (Chrome sem janela): Resumo e Classificação 1970 (pódio Morón/Almirante Brown/Arsenal, sem o Ferro),
  Participantes 2024 (Talleres "caiu" e "subiu"), História/Pódio. O resto bate com o banco.

## Fontes
- https://www.rsssf.org/tablesa/arg2champ.html ; https://www.rsssf.org/tablesa/arg2-70.html ; arg2-39 ; arg2024
- https://es.wikipedia.org/wiki/Primera_B_(Argentina) ; https://es.wikipedia.org/wiki/Primera_B_Nacional
- https://es.wikipedia.org/wiki/Campeonato_de_Primera_Divisi%C3%B3n_B_1970_(Argentina) e as temporadas da amostra
- https://es.wikipedia.org/wiki/Campeonato_de_Primera_B_Nacional_2014 ; .../Club_Ferro_Carril_Oeste ; .../Club_Deportivo_Mor%C3%B3n

## Perguntas ao Guilherme
- D-26: 1970, campeão Ferro (rec.) ou Morón?
- D-28: 2014, sem campeão (rec.) ou Colón e Unión?
- D-31: Banfield 1899-1900 continua no CA Banfield (rec.)?
- D-32: 1906, reservas do Estudiantes (rec.) ou o time principal?
