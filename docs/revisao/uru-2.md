# Revisão: Uruguaio 2ª divisão (`uru-2`)

Revisão do grupo SAB, 4ª rodada, 03/12/2026. Pacote (4df9fced) = banco = site (dados/uru-2.js igual ao local).

**Resumo:** 119 edições, 6.108 jogos, 69 clubes; campeões e acessos batem com a Wikipédia es e com a uru-1 do banco, e a
amostra de jogos bate quase toda. O erro alto é o vice de 2009/10 a 2025: o pacote põe o clube do playoff do 3º acesso em
2º e empurra o 2º da tabela para baixo (2022: La Luz em 6º). Achados: 1 alto, 1 médio, 4 baixos (1 `nao-e-erro`). Ids
URU2-001 a URU2-006.

## A. Edições e títulos
- **Conferido:** campeões e vices de 1942-2025 contra a lista "Títulos de Liga por año" da Wikipédia es (script
  revisao/SAB/uru2_es_lista.py) e a RSSSF (uru2champ, só campeões); antes de 1942 o pacote usa as listas da es (mesma
  fonte, não há outra).
- **Divisão certa:** Segunda (1903-1914), Intermedia (1915-1941), Liga Amateur (1932-1934) e Primera B/Segunda Profesional
  (1942-2025), como o escopo aprovado.
- **Campeões:** todos iguais (URU2-006, `nao-e-erro`).
- **Vices:** 2009/10-2025 errados (URU2-001, alta; precedente D-22 d); 28 vices de 1961-2008/09 faltam e estão na es
  (URU2-002); 1953, 1960, 1970 e 1998 diferem da es por critério (o pacote usa o 2º acesso/desempate): não registrado.
- **Acessos:** 1942-2025 batem com a uru-1 do banco (revisao/SAB/sobe_desce.py); 1999-2004 sem tabela (limite de fonte).
- **2026:** fica para quando a uru-1 tiver 2026 (decisão do escopo; não reabri).

## B. Classificação
- **Conferido:** todas as edições com tabela. Fora o URU2-001, os jogos da tabela batem com os do pacote (diferenças de 1992,
  1995 e 1996 já explicadas pela coleta). Desempates e promoção contra a 1ª estão em fases "Desempate" (1970, 1996-1998:
  ok, a varredura mostra esses clubes da 1ª como "jogou e não está na classificação").
- **Avisos do painel:** nenhum para a uru-2.

## C. Jogos
- **Amostra:** 10 temporadas da base RSSSF contra a Wikipédia es (1943, 1947, 1950, 1953, 1955, 1993, 2014/15, 2019,
  2022, 2024): 1.173 jogos casados, 1.169 iguais (1993: o mando do 2º turno é ambíguo nas duas fontes). Diferenças sem
  3ª fonte: URU2-005. 1960 e 1970 vêm só da es (sem conferência possível); 1956-1992 quase sem jogos em fonte nenhuma.
- **Datas:** nenhum jogo fora da temporada; final da Competencia de 2022 e 2023 com a data da rodada anterior (URU2-003);
  jogo suspenso de 2018 com a data errada da continuação (URU2-004).
- **Decididos fora de campo:** 7 "awd" sem placar (ex.: 2022 Central Español x Atenas, "win awarded"): seguem a página
  (sem placar oficial publicado); o painel não os mostra (PN4-014, do agente 1).

## D. Gols e artilheiros
- 7.607 gols com autor; soma por jogo nunca maior que o placar. Artilheiros não conferidos.

## E. Clubes
- **Duplicados:** nenhum entre uru-1 e uru-2 (fora os jogos da promoção, em "Desempate"). Pontos do recado: Bahía, San Carlos
  e Wilson (Montevideo presumido) sem fonte nova; Huracán Buceo (1969-1995) e Huracán de Paso de la Arena (1984-1993,
  2010-2017) separados pelo nome da RSSSF ("Huracán del Paso de la Arena"): ok.
- **Escudos:** 25 de 69 com escudo; o Independencia (1913-1915) com o escudo do Independência-AC já está no CL4-004.

## F. Painel (site)
- Telas: Jogos 2022 e História/Pódio. Sem erro de tela além do vice (URU2-001).

## Fontes
- https://es.wikipedia.org/wiki/Segunda_Divisi%C3%B3n_Profesional_de_Uruguay#T%C3%ADtulos_de_Liga_por_a%C3%B1o
- https://www.rsssf.org/tablesu/uru2champ.html ; https://www.rsssf.org/tablesu/uru2022.html ; uru2023 ; uru2018
- páginas de temporada da es ("Campeonato Uruguayo de Primera División B <ano>", "Campeonato Uruguayo de Segunda División <ano>")

## Perguntas ao Guilherme
- Nenhuma nova (o URU2-001 segue o precedente D-22 d).
