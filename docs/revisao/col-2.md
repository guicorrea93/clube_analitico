# Revisão: Colombiano 2ª divisão (`col-2`)

Revisão do grupo SAB, 4ª rodada, 03/12/2026. Pacote (e1f4948c) = banco = site (dados/col-2.js igual ao local).

**Resumo:** 37 edições, 8.260 jogos, 89 clubes; campeões e acessos de 1991-2024 batem com a lista homologada pela Dimayor
(Wikipédia es) e com o anexo de ascensos. O erro principal é 2025: a Dimayor teve dois campeões (Jaguares e Cúcuta) e o
pacote tem um (D-27). Achados: 1 alto, 1 médio, 3 baixos (1 `nao-e-erro`). Ids COL2-001 a COL2-005.

## A. Edições e títulos
- **Conferido:** as 37 edições contra a lista da Wikipédia es "Categoría Primera B" (campeão, placar das finais, vice) e a
  da RSSSF (col2champ).
- **Divisão certa:** sim (Primera B desde 1991; antes não houve 2ª nacional).
- **Campeões:** 36 de 37 certos; 2025 tem dois campeões pela Dimayor (COL2-001, D-27).
- **Vices:** iguais à lista es fora 2002 (COL2-002, D-29) e 2025 (cai com a D-27). 1999 "Itagüí FC" e 2006 "La Equidad"
  são o Deportivo Antioquia e o Internacional de Bogotá pela identidade da coleta (ok).
- **Acessos e rebaixamentos:** 1991-2025 batem com o "Anexo:Ascensos y descensos de la Categoría Primera A" (COL2-005);
  2020-2021 (sem acesso em 2020, dois em 2021-I e 2021-II) também.
- **Faltam:** 2026-I (Envigado) e 2026-II (Quindío), já terminados (COL2-003).

## B. Classificação
- **Conferido:** todas as edições (jogos da tabela x pacote; 1º com menos pontos que outros). Sem tabela de uma fase só.
  Os casos "1º com menos pontos" (1991, 1996/97, 2017, 2021-II) são títulos decididos em final (ok).
- **Promoção contra a 1ª e final extra de 2021:** fase "Desempate", fora da tabela (ok; a varredura mostra os clubes da 1ª
  como "jogou e não está na classificação" em 2006-2014, esperado).
- **Avisos do painel:** nenhum para a col-2.

## C. Jogos
- **Amostra:** 2003 (207 jogos da Wikipédia es contra a fase regular da RSSSF/es: 199 iguais, 8 sem par de nome), 2009
  (48: 47 iguais; Unión Magdalena x Águilas Doradas, es 1-0, pacote 1-1) e 2010 (348: 306 iguais; o resto é o casamento de
  nomes "Rionegro"/"Itagüí" do script, não verificado). 
- **Não deu:** nos anos 1990 e de 2011 a 2025 a base é a própria Wikipédia es e a RSSSF só tem tabelas (col2018 conferida:
  só tabelas e final); sem ESPN e sem ogol. Conferência possível só por tabela (a coleta já fez).
- **Datas:** nenhum jogo fora da temporada (datas_ano_errado.py); 1 jogo longe da rodada (2020 Barranquilla FC x Bogotá
  FC, rodada 5 em 22/09: retomada da pandemia, ok).
- **Varredura:** "Final com jogos demais" em 1996/97 (2 jogos, 4 clubes: são os dois jogos conhecidos dos playoffs,
  "Further results unknown", já explicado pela coleta).

## D. Gols e artilheiros
- 614 gols com autor (3%); 1 edição com artilheiro. Não conferido.

## E. Clubes
- **Duplicados:** nenhum entre col-1 e col-2 (nenhum clube nas duas divisões ao mesmo tempo, fora os da promoção, que é
  "Desempate"). Identidades do recado (Academia Bogotana = Girardot FC; Itagüí FC e Florida Soccer = Deportivo Antioquia;
  Unión Soacha = Pumas de Casanare; Independiente Popayán = Dimerco Popayán; Atlético Buenaventura x Unicosta separados):
  seguem a Wikipédia es, sem prova nova contra.
- **Cadastro:** nomes_fonte com o link inteiro da Wikipédia ("Deportivo Unicosta|Deportivo Antioquia") e 4 clubes sem
  cidade (COL2-004).

## F. Painel (site)
- Telas: Resumo 2025 (pódio Jaguares/Cúcuta/Patriotas) e Participantes 2020. Sem erro de tela.

## Fontes
- https://es.wikipedia.org/wiki/Categor%C3%ADa_Primera_B ; https://es.wikipedia.org/wiki/Primera_B_2025_(Colombia)
- https://es.wikipedia.org/wiki/Anexo:Ascensos_y_descensos_de_la_Categor%C3%ADa_Primera_A
- https://www.rsssf.org/tablesc/col2champ.html ; https://www.rsssf.org/tablesc/col2018.html

## Perguntas ao Guilherme
- D-27: 2025 com duas edições, 2025-I Jaguares e 2025-II Cúcuta (rec.), como 2021?
- D-29: vice de 2002, Alianza Petrolera (rec.) ou Deportes Tolima B?
