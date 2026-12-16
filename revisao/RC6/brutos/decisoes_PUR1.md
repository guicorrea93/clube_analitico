# Decisões do Guilherme: 1ª revisão do Campeonato Porto-Riquenho (`pur-1`), 16/12/2026

Pacote do commit 2fd710ea. Relatório: `docs/revisao/pur-1.md`. As identidades e o escopo da "opção A" não estão em
`docs/revisao/decisoes-guilherme.md`. Julguei pela D-29 a e pela regra do Pas Hamedan: com prova de continuidade, um clube só;
sem prova, clubes separados.

### PUR1-D1 A temporada 2010 da PRSL é a Supercopa DirecTV? Importar os 31 jogos?
- **Hoje:** a edição 2010 tem só o campeão, River Plate Ponce. Não tem vice nem jogos. A observação diz que "a página p-rico2010 é
  da Supercopa DirecTV".
- **Opções:**
  - A) importar a p-rico2010 como a edição 2010. São 31 jogos: grupos A e B, semifinais, 3º lugar e a final River Plate 1-0 e 2-0
    Puerto Rico Islanders. O vice passa a ser o Puerto Rico Islanders, que entra como clube novo de Porto Rico.
  - B) deixar como está, só com o campeão.
- **Prova:** https://en.wikipedia.org/wiki/2010_Puerto_Rico_Soccer_League_season ("The 2010 Puerto Rico Soccer League season
  (officially known as the SúperCopa DirecTV 2010)"); https://es.wikipedia.org/wiki/Temporada_2010_de_la_PRSL (diz o mesmo);
  https://www.rsssf.org/tablesp/p-rico2010.html (os 31 jogos e as tabelas);
  https://en.wikipedia.org/wiki/List_of_Puerto_Rican_football_champions (2010: River Plate 3-0 no agregado sobre o Islanders).
- **Recomendação:** A. Duas Wikipédias dizem que a Supercopa foi a temporada da liga, e a página da RSSSF já está baixada.
- **Ids:** PUR1-001.

### PUR1-D2 Entram as edições de 1982 (Brujos de Guayama) e 1990 (Guayama Cruz Azul)?
- **Hoje:** não há edição de 1982 (a lista da RSSSF diz "not known") nem de 1990 (a lista não tem a linha). O escopo A segue a lista
  da RSSSF.
- **Opções:**
  - A) criar as edições 1982 e 1990, só com o campeão e uma observação com as fontes. Em 1994 fica só o Don Bosco, com uma nota de que
    a Wikipédia dá também o "Rafael Santiago".
  - B) manter a lista da RSSSF e pôr os dois títulos só na observação.
- **Prova:** https://futbolboricua.co/historia-clubes-pr/ (a fonte que a própria lista da RSSSF cita, com recortes do El Nuevo Día e
  do El Vocero) traz "1982 – Brujos de Guayama" e "1990 – Guayama Cruz Azul".
  https://en.wikipedia.org/wiki/List_of_Puerto_Rican_football_champions traz 1982 "Guayama FC" e 1990 "Cruz Azul (Guayama)".
  https://es.wikipedia.org/wiki/Liga_de_f%C3%BAtbol_de_Puerto_Rico traz "1990-91 Cruz Azul (Guayama)". O "Rafael Santiago" de
  1994 aparece só nas Wikipédias en e es.
- **Recomendação:** A. As duas edições têm duas ou três fontes que concordam, e a lista da RSSSF não tem a linha de 1990.
- **Ids:** PUR1-002.

### PUR1-D3 O San Juan FC (campeão de 1915 e 1920) é o Real San Juan FC (campeão de 1922, 1926 e 1936)?
- **Hoje:** são dois cadastros, "San Juan FC (1915–1920)" e "Real San Juan FC".
- **Opções:**
  - A) juntar num cadastro "Real San Juan FC", com "San Juan FC" como nome de época até 1920 (D-03). O clube fica com 5 títulos.
  - B) manter separados.
- **Prova:** https://futbolboricua.co/se-redescubre-el-edicto-real-del-real-san-juan/ publica o edito de 20/01/1921 do Palácio
  Real, que concede o título de Real à "Sociedad Deportiva San Juan Foot-Ball Club". https://futbolboricua.co/historia-clubes-pr/
  lista os 5 títulos num clube só.
- **Recomendação:** A. É só uma troca de nome na mesma cidade, a regra 3 da D-29 a.
- **Ids:** PUR1-003.

### PUR1-D4 Interguayamés, Atlético Guayamés e Brujos de Guayama são o Guayama FC?
- **Hoje:** Guayama tem quatro cadastros:
  - Interguayamés FC (1964);
  - Atlético Guayamés (1976 e 1977);
  - Brujos de Guayama (1983, 1985 e 1987);
  - Guayama FC (1971, 1974, 1991 e de 2012 em diante).
- **Opções:**
  - A) um cadastro só, "Guayama FC", com os nomes de época (D-03). Ficam 9 títulos, ou 11 com a PUR1-D2.
  - B) manter os quatro cadastros.
- **Prova:** https://futbolboricua.co/historia-clubes-pr/ (verbete "Guayama FC": "1964 – Interguayamés FC ... 1976 – Atlético
  Guayamés ... 1982 a 1987 – Brujos de Guayama, 1990 – Guayama Cruz Azul, 1991 – Guayama").
  https://en.wikipedia.org/wiki/Guayama_FC (fundado em 1959, apelido "Los Brujos": "won their first league title in the 1963/64
  season under the name of Interguayames FC"; a página erra o ano de 1981).
- **Recomendação:** A. São duas fontes, é a mesma cidade e só o nome muda (regra 3 da D-29 a).
- **Ids:** PUR1-004.

### PUR1-D5 Os Vaqueros de Bayamón (2005) são o Bayamón FC?
- **Hoje:** são dois cadastros. A regra do `clubes_pur.py` os separa sem dar prova.
- **Opções:**
  - A) juntar, com "Vaqueros de Bayamón" como nome de época em 2005.
  - B) manter separados.
- **Prova:** https://en.wikipedia.org/wiki/Bayam%C3%B3n_FC ("formed on May 15, 1999 ... Liga Mayor ... champions in the years 2000
  and 2002 ... inactive from 2006 to 2008"). Os campeões da Liga Mayor de 2000 e 2002 na lista da RSSSF são os "Vaqueros
  (Bayamón)". https://futbolboricua.co/historia-clubes-pr/ põe no Bayamón FC "2000 (Liga Mayor) Vaqueros Bayamón".
- **Recomendação:** A. O Bayamón-Lincoln, que jogou o torneio oficial até 2002, continua separado.
- **Ids:** PUR1-005.

### PUR1-D6 O "Guaynabo" do Apertura 2023 é o Guaynabo Gol (e não o Guaynabo FC)?
- **Hoje:** os 7 jogos e a linha da tabela estão no cadastro "Guaynabo FC", o clube do Clausura 2024 em diante.
- **Opções:**
  - A) passar para o "Guaynabo Gol", que já tem 2018/19, 2021 e 2022.
  - B) deixar no Guaynabo FC, como a tabela da RSSSF escreve.
- **Prova:** https://en.wikipedia.org/wiki/2023%E2%80%9324_Liga_Puerto_Rico_season põe o Guaynabo Gol SC no Apertura 2023 e o
  Guaynabo FC só no Clausura 2024. O ogol dá os 7 jogos ao Guaynabo Gol:
  https://www.ogol.com.br/jogo/2023-09-02-metropolitan-fa-guaynabo-gol/9745577 .
- **Recomendação:** A, com duas fontes contra uma.
- **Ids:** PUR1-006.

### PUR1-D7 O "Club de Fútbol (Maunabo)" de 2001/02 é o Leones de Maunabo?
- **Hoje:** está no cadastro do Leones de Maunabo. Os Leones são da Liga Mayor dissidente, onde foram campeões em 1997.
- **Opções:**
  - A) cadastro próprio, "CF Maunabo", em 2001/02.
  - B) deixar como está.
- **Prova:** https://www.rsssf.org/tablesp/p-rico02.html (a tabela de 2001/02 escreve "Club de Fútbol (Maunabo)");
  https://www.rsssf.org/tablesp/p-rico98.html ("Leones (Maunabo)" na Liga Mayor de 1998). Nenhuma fonte liga os dois.
- **Recomendação:** A. Sem prova de continuidade, os clubes ficam separados (regra do Pas Hamedan).
- **Ids:** PUR1-017.
