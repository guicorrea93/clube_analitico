# Decisões para o Guilherme — Campeonato Malaio (`mas-1`), 1ª revisão, 16/12/2026

Pacote do commit f3bef587 (coleta Ásia). A `mas-1` está no banco local e não está no site: nada disto está no ar.

### MAS1-D1 O "Air Force" de 1988 é o ATM (Armed Forces)?
- **Hoje:** "Royal Malaysian Air Force" (só 1988, 17º e último, 16 0 4 12 9-40 4) num cadastro à parte do ATM (Armed
  Forces, 1983-1987 e 2013-2015). A coleta deixou "a confirmar" (o ATM não joga em 1988).
- **Opções:**
  - A) juntar ao ATM, com o nome de época "Air Force" em 1988;
  - B) deixar separado, como hoje.
- **Prova:** o arquivo dimos dá o 17º de 1988 como "ATM", com os mesmos números
  (https://malaysiafootball-dimos.blogspot.com/2011/09/piala-malaysia-1988.html). A RSSSF chama de "Air Force" também
  o time de 1992 que o dimos chama de ATM: na Divisão 2, "Air Force 14 2 6 6 13-25 10" na RSSSF
  (https://www.rsssf.org/tablesm/malay92.html) e "ATM 14 2 6 6 13-25 10" no dimos
  (https://malaysiafootball-dimos.blogspot.com/2012/03/liga-semi-pro-1992.html). O dimos dá o ATM em 1989, 1990 e 1991
  (técnico Bill Asprey em 1991). Na Wikipédia en, o Royal Malaysian Air Force FC é clube filiado do ATM.
- **Recomendação:** A. É o mesmo lugar na liga (o time das Forças Armadas). Quando a RSSSF diz "Air Force", o dimos diz
  "ATM", com os mesmos números, em duas temporadas.
- **Ids:** MAS1-010.

### MAS1-D2 Kelantan Darul Naim = Kelantan The Real Warriors?
- **Hoje:** dois cadastros. "Kelantan Darul Naim" (Kelantan United em 2023, KDN em 2024/25) e "Kelantan The Real
  Warriors" (2025/26). A coleta separou os dois.
- **Opções:**
  - A) um clube só, com o nome de exibição "Kelantan The Real Warriors" e os nomes de época;
  - B) como está.
- **Prova:** o artigo en que a própria coleta baixou (`data/coleta/mas-1/wikipedia/clubes/Kelantan_The_Real_Warriors_F.C..txt`,
  igual ao `Kelantan_Darul_Naim_F.C..txt`) dá: "founded 2016 as MPKB-BRI UBeS FC, 2017 as Kelantan United FC, 2024 as
  Kelantan Darul Naim FC, 2025 as Kelantan The Real Warriors FC"
  (https://en.wikipedia.org/wiki/Kelantan_The_Real_Warriors_F.C.). O transfermarkt usa o mesmo clube (verein 77911) para
  os três nomes (https://www.transfermarkt.com/kelantan-united/startseite/verein/77911). A RSSSF diz "Kelantan United FC
  were renamed Kelantan Darul Naim FC" (https://www.rsssf.org/tablesm/malay2025.html).
- **Recomendação:** A. É troca de nome no mesmo clube (D-29 a 3): um fato, não uma escolha. O Kelantan FC (o antigo
  Kelantan FA, expulso em 2024) continua à parte.
- **Ids:** MAS1-009.

### MAS1-D3 Aceitar o arquivo malaysiafootball-dimos (blog) para preencher os jogos de 1986 a 1992?
- **Hoje:** não há jogos de 1982 a 1988 nem de 1990 a 1993. Em 1989 só há 25 jogos de 72. 1987 e 1991 só têm os pontos.
- **Opções:**
  - A) sim, com a fonte escrita e um aviso no `formato`, e só onde os jogos fecham com a tabela da RSSSF (como a D-61 C);
  - B) não: esperar o arquivo da FAM ou dos jornais.
- **Prova:** o blog tem resultado, data e estádio de cada jogo e a tabela completa de cada temporada: 1986, 1987 e 1988
  (Piala Malaysia, fase de liga), 1989 a 1992 (Liga Semi-Pro). Índice:
  https://malaysiafootball-dimos.blogspot.com/2007/10/malaysia-football-league-league.html ; a Wikipédia en cita o blog
  como fonte em 1990. Amostra da revisão (`revisao/MAS1/dimos.py`):
  - os pontos das tabelas do blog batem com a RSSSF em 1987 (17/17), 1988, 1989, 1991 e 1992;
  - os 72 jogos de 1989 refazem a tabela de 8 dos 9 clubes;
  - 23 dos 25 jogos de 1989 que o pacote já tem batem em data, mando e placar.
  - É um blog pessoal: há grafias soltas ("Terenganu", "Brunei D.S") e, em 1990, um jogo listado sem placar.
- **Recomendação:** A. Seria o único jeito de ter jogos dessas 7 temporadas. A conferência com a RSSSF segura os
  erros. O que não fechar fica de fora, com nota.
- **Ids:** MAS1-022, MAS1-019.
