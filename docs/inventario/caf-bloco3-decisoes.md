# Inventário: decisões das dúvidas da CAF, bloco 3 (30/12/2026)

Revisão das 133 dúvidas do bloco 3 da etapa 6 (CAF), feita por um workflow: em cada frente, um revisor decidiu as
dúvidas com fonte e um aplicador pôs as decisões no bruto da frente. O resumo está em `duvidas.md`, "Revisão das dúvidas
do bloco 3 da CAF".

# Frente: Cabo Verde, Guiné-Bissau e São Tomé e Príncipe (lusofonos.csv)

#### CAF, bloco 3: decisões das dúvidas da frente Cabo Verde, Guiné-Bissau e São Tomé e Príncipe (lusofonos.csv) (30/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf3-rev\lusofonos\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". As subdivisões de Cabo Verde (SV, ST, STS, STN, SA, SAN, PN, FG, SL, BV, MA, BR, SN) e de São Tomé e Príncipe (S, P) ficam como estão. Nenhuma sai: todas seguem com linhas.

As dúvidas da conferência sobre CPV e STP são as mesmas da frente. Por isso aparecem uma vez só: as Taças Regionais de STP na decisão 26, as ligas de ilha sem parte na decisão 1, as supertaças regionais nas decisões 2 a 13, Santiago e Santo Antão (ilha inteira x zonas) na decisão 17, os inícios das ligas de ilha nas decisões 14 a 19.

Conferi os outros brutos do bloco 3 (oeste3, central, austral2, grandes-lagos, chifre, indico), o caf.csv, os brutos dos blocos 1 e 2 da CAF, o afc.csv e o conmebol-mundo.csv. Nenhum tem linha de Cabo Verde, da Guiné-Bissau ou de São Tomé e Príncipe. Não há repetida.

Nenhuma decisão muda o nome de uma linha com slug. As três ligas com slug (Campeonato Nacional de Cabo Verde = cpv-1, Campeonato Nacional da Guiné-Bissau = gnb-1, Campeonato Nacional de São Tomé e Príncipe = stp-1) ficam com o nome. Só a cpv-1 muda, no início (decisão 20). Nenhuma linha vira PARTE.

A base é a lista dos campeões e das taças regionais de Cabo Verde da RSSSF (kaapvregchamp.html, atualizada em 12/11/2026), que a frente não usou. Usei também as páginas da RSSSF guardadas nos pacotes (data/coleta/cpv-1/rsssf, gnb-1/rsssf, stp-1/rsssf) e as listas de copas e de divisões de baixo da RSSSF. Só olhei período e existência, sem campeões.

##### Cabo Verde e São Tomé: ligas de ilha

1. MANTER | lusofonos.csv | as 11 ligas de ilha e de zona de 1ª divisão de Cabo Verde, o Campeonato Regional de Santiago, o Campeonato Regional de Santo Antão, o Campeonato Regional de São Tomé e o Campeonato Regional do Príncipe | Conferência (ligas de ilha como fase classificatória do nacional).
   - Ficam como linhas próprias, sem parte_de, pelo precedente dos regionais do Mali (bloco 1).
   - O título é da ilha ou da zona. O título nacional é o da fase final (cpv-1, stp-1).
   - Os pacotes cpv-1 e stp-1 só contam a fase nacional, sem as ligas das ilhas.
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

##### Cabo Verde: supertaças regionais (11 linhas novas)

Critério: pela seção 3, item 3, as copas e as supercopas de uma subdivisão que classifica para o nacional entram. Cabo Verde tem 11 zonas, que não são subdivisões numerosas. Por isso a supertaça de cada uma entra, com o nome no padrão das taças ("Supertaça Regional de ...") e o nome de homenagem na observação. Os Torneios de Abertura (pré-temporada) seguem fora. As Taças dos Campeões ficam fora (decisão 13).

2. NOVA | lusofonos.csv | Supertaça Regional de São Vicente | Frente (supertaças regionais).
   `CPV;estadual;SV;Supertaça Regional de São Vicente;;supercopa;2007;atual;intermitente;Supertaça de São Vicente / supercopa da ilha de São Vicente (ARSVF) / edições desde 2007, sem 2009, 2020 e 2021 (RSSSF), e em 2024/25 (RSSSF 2025/26) / a ilha tem ainda a Taça dos Campeões (2016) e o Torneio de Abertura, sem linha;https://www.rsssf.org/tablesk/kaapvregchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

3. NOVA | lusofonos.csv | Supertaça Regional de Santiago Sul | Frente (supertaças regionais).
   `CPV;estadual;STS;Supertaça Regional de Santiago Sul;;supercopa;2007;atual;intermitente;Supertaça Praia (RSSSF 2025/26) / supercopa da Zona Sul de Santiago (ARFSS) / edições em 2007, 2012, 2013, 2015 e de 2017 a 2019 (RSSSF), sem 2020 e 2021, e em 2024/25 (RSSSF 2025/26) / a zona tem ainda a Taça dos Campeões (campeões da 1ª e da 2ª divisão, 2016 e desde 2021/22) e o Torneio de Abertura, sem linha;https://www.rsssf.org/tablesk/kaapvregchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

4. NOVA | lusofonos.csv | Supertaça Regional de Santiago Norte | Frente (supertaças regionais).
   `CPV;estadual;STN;Supertaça Regional de Santiago Norte;;supercopa;2007;atual;intermitente;supercopa da Zona Norte de Santiago (Associação Regional de Futebol de Santiago Norte) / edições em 2007 e 2018/19 (RSSSF), sem 2019/20, e em 2024/25 (RSSSF 2025/26);https://www.rsssf.org/tablesk/kaapvregchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

5. NOVA | lusofonos.csv | Supertaça Regional de Santo Antão Norte | Frente (supertaças regionais).
   `CPV;estadual;SAN;Supertaça Regional de Santo Antão Norte;;supercopa;2010;atual;intermitente;Supertaça Nené / supercopa da Zona Norte de Santo Antão (ARFZNSA) / edições de 2010 a 2019 (RSSSF) / a de 2024/25 não foi marcada pela associação (RSSSF 2025/26) / a supercopa da ilha inteira (Supertaça Pelópidas Melo, 2015 e 2016) fica sem linha;https://www.rsssf.org/tablesk/kaapvregchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

6. NOVA | lusofonos.csv | Supertaça Regional de Porto Novo | Frente (supertaças regionais).
   `CPV;estadual;PN;Supertaça Regional de Porto Novo;;supercopa;2007;atual;intermitente;Supertaça Filipe de Bitú (Supertaça Filipe Gonçalves) / supercopa da Zona Sul de Santo Antão (ARFZSSA) / edições desde 2007, sem 2009, 2011 e 2020 (RSSSF), e a 14ª edição em 2024/25 (RSSSF 2025/26) / o Torneio de Abertura fica sem linha;https://www.rsssf.org/tablesk/kaapvregchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

7. NOVA | lusofonos.csv | Supertaça Regional do Fogo | Frente (supertaças regionais).
   `CPV;estadual;FG;Supertaça Regional do Fogo;;supercopa;2002;atual;intermitente;supercopa da ilha do Fogo (ARFF) / edições em 2002/03, 2007, de 2010 a 2012 e de 2017 a 2019 (RSSSF), sem 2020 e 2021, e em 2024/25 (RSSSF 2025/26) / a ilha tem ainda a Taça Inter-campeões Mário Djudju (campeões da 1ª e da 2ª divisão, desde 2016), sem linha;https://www.rsssf.org/tablesk/kaapvregchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

8. NOVA | lusofonos.csv | Supertaça Regional do Sal | Frente (supertaças regionais).
   `CPV;estadual;SL;Supertaça Regional do Sal;;supercopa;1999;atual;intermitente;Supertaça Sança Gomes / supercopa da ilha do Sal (ARFS) / edições desde 1999/00, com falhas de 2001 a 2007, em 2010 e em 2012 (RSSSF), e em 2024/25 (RSSSF 2025/26) / a ilha tem ainda a Champions Cup (Taça Pedro Brito, campeões da 1ª e da 2ª divisão, desde 2021/22) e o Torneio de Abertura, sem linha;https://www.rsssf.org/tablesk/kaapvregchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

9. NOVA | lusofonos.csv | Supertaça Regional da Boa Vista | Frente (supertaças regionais).
   `CPV;estadual;BV;Supertaça Regional da Boa Vista;;supercopa;2010;atual;intermitente;Supertaça Djó D'Liza, Dja Gode ou Zé Calutcha (RSSSF), Supertaça Saulo Soares em 2024/25 / supercopa da ilha da Boa Vista (ARFBV) / edições de 2010 a 2019, sem 2011, sem 2020 (RSSSF), e em 2024/25 (RSSSF 2025/26) / o Torneio de Abertura fica sem linha;https://www.rsssf.org/tablesk/kaapvregchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

10. NOVA | lusofonos.csv | Supertaça Regional do Maio | Frente (supertaças regionais).
   `CPV;estadual;MA;Supertaça Regional do Maio;;supercopa;2010;atual;intermitente;Supertaça Nênê na lista da RSSSF, Supertaça Djarmai na RSSSF 2025/26 / supercopa da ilha do Maio (ARMF) / edições em 2010, 2011, de 2013 a 2016, 2018 e 2019 (RSSSF), sem 2020, não jogada em 2025/26 / a ilha tem ainda a Taça dos Campeões (2016 a 2019), sem linha;https://www.rsssf.org/tablesk/kaapvregchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

11. NOVA | lusofonos.csv | Supertaça Regional da Brava | Frente (supertaças regionais).
   `CPV;estadual;BR;Supertaça Regional da Brava;;supercopa;2008;atual;intermitente;Supertaça Dja Braba / supercopa da ilha Brava (ARFB) / edições em 2008/09, de 2012 a 2014, 2016, 2018 e 2019 (RSSSF), sem 2020, e a de 2023/24 jogada em dezembro de 2025 (RSSSF 2025/26) / o Torneio de Abertura fica sem linha;https://www.rsssf.org/tablesk/kaapvregchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

12. NOVA | lusofonos.csv | Supertaça Regional de São Nicolau | Frente (supertaças regionais).
   `CPV;estadual;SN;Supertaça Regional de São Nicolau;;supercopa;2006;atual;intermitente;Supertaça Augusto Almeida / supercopa da ilha de São Nicolau (ARFSN) / edições de 2006 a 2019, sem 2009, sem 2020 (RSSSF), e em 2024/25 (RSSSF 2025/26) / o Torneio de Abertura fica sem linha;https://www.rsssf.org/tablesk/kaapvregchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

13. MANTER (fora) | lusofonos.csv | (Taça Independência "Inter-Ilhas" de 2013 e taças de campeões das ilhas) | Frente (Taça Independência e taças de campeões).
   - A Taça Independência de 2013 foi uma edição só, entre seleções das ilhas e a da diáspora dos EUA. É comemorativa e tem convidado: sai, como a Ghana Independence Cup (bloco 2).
   - As taças de campeões (Taça dos Campeões de São Vicente, de Santiago Sul e do Maio, Taça Inter-campeões do Fogo, Champions Cup do Sal) são um jogo entre os campeões da 1ª e da 2ª divisão da ilha, ao lado da supertaça. Não dão vaga e têm poucas edições. A supercopa da subdivisão que entra é a supertaça (decisões 2 a 12). Ficam fora, citadas na observação das supertaças.
   - A Taça Grupo Amantes Futebol Tarrafal (Santiago) é de um grupo de adeptos, não da associação: também fica fora.
   Fontes: https://www.rsssf.org/tablesk/kaapv2013.html e https://www.rsssf.org/tablesk/kaapvregchamp.html

##### Cabo Verde: inícios das ligas de ilha e das 2ª divisões

14. CORRIGE | lusofonos.csv | Campeonato Regional de São Vicente | Frente (inícios).
   - Campo inicio: 1938.
   - A en.wikipedia dá "founded in 1938" no texto (e c. 1930 no quadro). O 1º título não oficial de Cabo Verde, de 1938/39, é deste campeonato (RSSSF). A lista regional da RSSSF só começa em 1941.
   - Na observação, trocar "a en.wikipedia lista campeões desde 1936/37 e diz fundada em 1938" por "início pela fundação em 1938 (en.wikipedia, no texto) e pelo título não oficial de 1938/39 (RSSSF) / o quadro da en.wikipedia dá c. 1930 e lista campeões desde 1931/32, e a lista regional da RSSSF começa em 1941".
   Fonte: https://en.wikipedia.org/wiki/S%C3%A3o_Vicente_Premier_Division

15. CORRIGE | lusofonos.csv | Campeonato Regional do Fogo | Frente (inícios).
   - Campo inicio: 1950. A RSSSF diz que os campeões de 1950 a 1973 não são conhecidos e que o Vulcânicos ganhou vários títulos nesse período.
   - Na observação, trocar "a en.wikipedia dá c. 1950 no quadro e 1975 no texto, com torneios não oficiais antes: início a confirmar" por "início em 1950 pela RSSSF (campeões de 1950 a 1973 não conhecidos, 1ª edição com campeão conhecido em 1973/74) / a en.wikipedia dá c. 1950 no quadro e 1975 no texto".
   - Campo fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

16. CORRIGE | lusofonos.csv | Campeonato Regional da Boa Vista, Campeonato Regional da Brava e Campeonato Regional de São Nicolau | Frente (inícios).
   - Boa Vista: campo inicio 1977. Na observação, trocar "fundada por volta de 1978" por "1ª edição conhecida em 1977/78 (RSSSF)".
   - Brava: campo inicio 1982. Na observação, trocar "fundada por volta de 1980" por "1ª edição conhecida em 1982/83 (RSSSF), a en.wikipedia dá fundação por volta de 1980".
   - São Nicolau: campo inicio 1981. Na observação, trocar "formada nos anos 1980, campeões listados desde 1983" por "1ª edição conhecida em 1981 (RSSSF)".
   - Nas três, campo fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html
   - Ficam como estão: Sal (1960, a 1ª edição conhecida na RSSSF), Maio (1987, a 1987/88 não terminada), Santiago Norte e Sul (1999: a RSSSF dá o campeão da Zona Norte em 1999/00 e o jogo entre os campeões das zonas no mesmo ano), Santo Antão Norte e Sul (1997, a 1ª edição das zonas em 1997/98). No Sal, trocar "(a en.wikipedia também a põe em 1975)" por "(RSSSF), sem disputa de 1970 a 1975 (a en.wikipedia também a põe em 1975)".
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

17. MANTER e CORRIGE | lusofonos.csv | Campeonato Regional de Santiago e Campeonato Regional de Santo Antão | Frente e conferência (ilha inteira x zonas; inícios).
   - As ligas da ilha inteira seguem separadas das zonas, sem parte. São antecessoras sem unificação: as zonas têm associações próprias (ARFSS, a de Santiago Norte, ARFZNSA, ARFZSSA), e a RSSSF dá listas separadas ("Overall", "North Zone", "South Zone").
   - Santiago: campo inicio 1952 (a lista "Overall" da RSSSF começa em 1952). Na observação, trocar "liga da ilha de Santiago inteira," por "liga da ilha de Santiago inteira, 1ª edição conhecida em 1952 (RSSSF),". Campo fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html
   - Santo Antão: campo inicio 1982 (a lista "Overall" da RSSSF começa em 1982/83 e segue desde 1989). Na observação, trocar "1º campeão conhecido em 1988/89" por "1ª edição conhecida em 1982/83 e lista seguida desde 1989 (RSSSF), a en.wikipedia começa em 1988/89". Campo fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html
   - O fim das duas fica 2001 (a última edição é a de 2001/02, "not held since 2002").
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

18. CORRIGE | lusofonos.csv | Campeonato Regional de Santo Antão Norte - 2ª Divisão e Campeonato Regional do Maio - 2ª Divisão | Frente (2ª divisões que sumiram).
   - Santo Antão Norte: campo inicio 2012, campo fim 2018 (situacao intermitente fica). A RSSSF dá campeões de 2012/13 a 2018/19 e "not disputed" de 2019/20 a 2021/22. Na observação, trocar "desde 2013 (en.wikipedia, Football in Cape Verde) / a RSSSF dá a 1ª e a 2ª Divisão em 2013 e só o Campeonato Regional, sem divisões, em 2024/25 e 2025/26: a confirmar na RSSSF se ainda existe" por "edições de 2012/13 a 2018/19 e não disputada de 2019/20 a 2021/22 (RSSSF) / em 2024/25 e 2025/26 a RSSSF só dá o Campeonato Regional, de divisão única".
   - Maio: campo inicio 1990, campo fim 2019 (situacao intermitente fica). A RSSSF dá uma edição em 1990/91, nenhuma de 1991 a 2015, edições de 2015/16 a 2019/20 e nenhuma em 2020/21 e 2021/22. Na observação, trocar "criada em 2015 / a RSSSF dá só o Campeonato Regional, sem divisões, em 2025/26: a confirmar na RSSSF se ainda existe" por "uma edição em 1990/91 e de volta de 2015/16 a 2019/20, sem disputa em 2020/21 e 2021/22 (RSSSF) / em 2025/26 a RSSSF só dá o Campeonato Regional, de divisão única".
   - Nas duas, campo fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

19. CORRIGE | lusofonos.csv | Campeonato Regional de São Vicente - 2ª Divisão, Campeonato Regional do Fogo - 2ª Divisão e Campeonato Regional de Santiago Sul - 2ª Divisão | Achado da revisão (inícios pela lista regional da RSSSF).
   - São Vicente: campo inicio 2007 (1ª edição em 2007/08, RSSSF, a en.wikipedia diz criada em 2008).
   - Fogo: campo inicio 2006 (1ª edição em 2006/07, RSSSF). Na observação, trocar "a en.wikipedia dá 2008 (Football in Cape Verde) e meados dos anos 1990 (Fogo Island League): início a confirmar" por "1ª edição em 2006/07 (RSSSF) / a en.wikipedia dá 2008 (Football in Cape Verde) e meados dos anos 1990 (Fogo Island League)".
   - Santiago Sul: campo inicio 1987. Na observação, trocar "a en.wikipedia (Football in Cape Verde) dá a 2ª divisão desde cerca de 1995, ainda na liga da ilha inteira" por "a RSSSF lista campeões desde 1987, ainda na liga da ilha inteira, e a en.wikipedia (Football in Cape Verde) dá cerca de 1995".
   - Nas três, campo fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

##### Cabo Verde: Campeonato Nacional, taças e supertaças

20. CORRIGE | lusofonos.csv | Campeonato Nacional de Cabo Verde | Frente (início 1953 x 1952).
   - Campo inicio: 1952. A RSSSF rotula a 1ª edição oficial 1952/53, e a regra do guia usa o ano em que a temporada começa.
   - Na observação, trocar "era colonial oficial de 1952/53 a 1973/74" por "era colonial oficial de 1952/53 a 1973/74 (início pela regra do ano em que a temporada começa, a en.wikipedia dá 1953)".
   - A linha tem o slug cpv-1: o nome fica.
   Fonte: https://www.rsssf.org/tablesk/kaapvchamp.html

21. CORRIGE | lusofonos.csv | as 11 Taças Regionais de Cabo Verde | Frente (inícios a confirmar e inícios vazios).
   - Pelos inícios da lista regional da RSSSF, e com a supertaça agora em linha própria. Em todas, campo fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html
   - Taça Regional de São Vicente: inicio 2000. Observação nova: "Taça São Vicente / copa da ilha de São Vicente (ARSVF) / vencedores desde 2000/01 (RSSSF) / o vencedor vai à Taça Nacional / a supertaça tem linha própria (Supertaça Regional de São Vicente), o Torneio de Abertura fica fora".
   - Taça Regional de Santiago Sul: inicio 2007. Observação nova: "aka Taça do Município da Praia (RSSSF 2025/26, em 2013 a RSSSF as dá como duas copas) / copa da Zona Sul de Santiago (ARFSS) / vencedores desde 2007/08 (RSSSF) / a en.wikipedia cita uma copa de Santiago desde 1985, na ilha inteira, sem lista na RSSSF / o vencedor vai à Taça Nacional / a supertaça tem linha própria (Supertaça Regional de Santiago Sul), a Taça dos Campeões fica fora".
   - Taça Regional de Santiago Norte: inicio 2009, situacao intermitente. Observação nova: "copa da Zona Norte de Santiago / vencedores em 2009/10, 2012/13, 2018/19 e desde 2021/22, sem disputa de 2013 a 2018 e em 2020 e 2021 (RSSSF) / o vencedor vai à Taça Nacional / a supertaça tem linha própria (Supertaça Regional de Santiago Norte)".
   - Taça Regional de Santo Antão Norte: inicio 2004. Observação nova: "copa da Zona Norte de Santo Antão (ARFZNSA), Ribeira Grande Cup na en.wikipedia / vencedores desde 2004/05 (RSSSF) / o vencedor vai à Taça Nacional / a supertaça tem linha própria (Supertaça Regional de Santo Antão Norte), o Torneio de Abertura fica fora / a copa da ilha inteira (Inter-Regional Cup, 2015/16 e 2016) e a supercopa da ilha inteira (Supertaça Pelópidas Melo, 2015 e 2016), entre as duas zonas, ficam sem linha (RSSSF)".
   - Taça Regional de Porto Novo: inicio 1997. Observação nova: "Taça Porto Novo / copa da Zona Sul de Santo Antão (ARFZSSA) / vencedores desde 1997/98 (RSSSF) / o vencedor vai à Taça Nacional / a supertaça tem linha própria (Supertaça Regional de Porto Novo)".
   - Taça Regional do Fogo: inicio 1981. Observação nova: "Taça Fogo / Fogo Island Cup / copa da ilha do Fogo (ARFF) / uma edição em 1981/82 e vencedores desde 2001/02 (RSSSF) / o vencedor vai à Taça Nacional / a supertaça tem linha própria (Supertaça Regional do Fogo), a Taça Inter-campeões fica fora".
   - Taça Regional do Sal: inicio 1990. Observação nova: "Taça Dja D'Sal / Sal Island Cup / copa da ilha do Sal (ARFS) / uma edição em 1990 e vencedores desde 2000/01 (RSSSF) / o vencedor vai à Taça Nacional / a supertaça tem linha própria (Supertaça Regional do Sal), a Champions Cup fica fora".
   - Taça Regional da Boa Vista: inicio 2008. Observação nova: "Taça Bubista / copa da ilha da Boa Vista (ARFBV) / vencedores desde 2008/09 (RSSSF) / o vencedor vai à Taça Nacional / a supertaça tem linha própria (Supertaça Regional da Boa Vista), o Torneio de Abertura fica fora".
   - Taça Regional do Maio: inicio 2009. Observação nova: "Taça Djarmai (aka Taça Dock Luzia) / copa da ilha do Maio (ARMF) / vencedores desde 2009/10 (RSSSF) / o vencedor vai à Taça Nacional / a supertaça tem linha própria (Supertaça Regional do Maio), a Taça dos Campeões fica fora".
   - Taça Regional da Brava: inicio 2009. Observação nova: "Taça da Brava / copa da ilha Brava (ARFB) / vencedores desde 2009/10 (RSSSF) / o vencedor vai à Taça Nacional / a supertaça tem linha própria (Supertaça Regional da Brava), o Torneio de Abertura fica fora".
   - Taça Regional de São Nicolau: inicio 2005. Observação nova: "Taça São Nicolau / copa da ilha de São Nicolau (ARFSN) / vencedores desde 2005/06 (RSSSF) / o vencedor vai à Taça Nacional / a supertaça tem linha própria (Supertaça Regional de São Nicolau)".
   Fonte: https://www.rsssf.org/tablesk/kaapvregchamp.html

22. CORRIGE | lusofonos.csv | Supertaça de Cabo Verde | Achado da revisão (edições).
   - A lista de copas da RSSSF dá mais edições do que a linha diz: 2013, 2014, 2018/19, 2019/20 e de 2021/22 a 2024/25.
   - Campo fim: atual (situacao intermitente fica). Campo fonte: https://www.rsssf.org/tablesk/kaapvcuphist.html
   - Observação nova: "Super Taça de Cabo Verde / Cape Verdean Super Cup / da FCF / campeão nacional contra o vencedor da Taça Nacional / edições em 2013, 2014, 2018/19, 2019/20 e de 2021/22 a 2024/25, sem 2015 a 2017 e 2020/21 (RSSSF) / sem edição em 2025/26 (RSSSF)".
   Fonte: https://www.rsssf.org/tablesk/kaapvcuphist.html

##### Guiné-Bissau

23. MANTER e CORRIGE | lusofonos.csv | Campeonato Provincial da Guiné | Frente (nome da era colonial e Provincial Zone North).
   - O nome fica. A RSSSF diz "provincial championship", e a Guiné Portuguesa era a Província da Guiné. Não há nome oficial em português nas fontes.
   - A Provincial Zone North fica sem linha. Nas notas da RSSSF ela é a zona norte do próprio campeonato provincial: o campeão provincial era "também campeão da Zona Norte". É uma fase, e a lista não dá campeões das outras zonas.
   - Na observação, trocar "(provincial championship na RSSSF, nome em português a confirmar)" por "(provincial championship na RSSSF, sem nome oficial em português nas fontes) / a Provincial Zone North das notas da RSSSF (1960 a 1962, 1964 e 1965) é a zona norte deste campeonato, sem linha".
   Fonte: https://www.rsssf.org/tablesg/gbischamp.html

24. MANTER e CORRIGE | lusofonos.csv | Taça da Guiné | Frente (uma edição só).
   - Fica como está, com início e fim 1970. A lista de copas da RSSSF diz "organised at least once" e dá o vencedor de 1970/71, que foi à fase preliminar da Taça de Portugal. A nota (8) da lista de campeões, "won Provincial Cup", é a mesma edição.
   - Na observação, trocar "(a mesma edição, a confirmar)" por "(a mesma edição: as duas notas dão o mesmo vencedor) / o vencedor foi à fase preliminar da Taça de Portugal".
   Fonte: https://www.rsssf.org/tablesg/gbiscuphist.html

25. MANTER e CORRIGE | lusofonos.csv | Campeonato Nacional da 3.ª Divisão e Taça Nacional da Guiné-Bissau | Frente (3ª divisão e início da Taça).
   - 3ª divisão: fica nacional, com fim ? e intermitente. A RSSSF dá os títulos como "Third Level" do país, com clubes de várias regiões. Não há fonte de ligas regionais abaixo dela. Na observação, trocar "(RSSSF, títulos por região: Bissau, Cacheu, Oio, Bafatá, Gabú, Biombo)" por "(RSSSF, títulos por região: Biombo, Bafatá, Cacheu e Gabú)".
   - Taça Nacional: o início 1974 fica. A lista da RSSSF começa em 1974 e diz "since independence". A en.wikipedia dá 1976 no texto, mas a própria lista dela começa em 1974. A observação já cita a divergência.
   Fonte: https://rsssf.org/tablesg/gbislowchamp.html e https://www.rsssf.org/tablesg/gbiscuphist.html

##### São Tomé e Príncipe

26. SAI | lusofonos.csv | Taça Regional de São Tomé e Taça Regional do Príncipe | Frente e conferência (parte da Taça Nacional ou só na observação).
   - A RSSSF dá as duas como fases da própria Taça Nacional ("Taça Nacional", "São Tomé Island" e "Príncipe Island"). Os vencedores são os dois finalistas da Taça Nacional.
   - Não viram PARTE: o vencedor da fase da ilha não ganha o título da Taça Nacional. Saem como as fases provinciais da Taça de Angola (bloco 1, decisão 10). O nome "Taça Regional" não aparece nas fontes da RSSSF.
   - A nota vai para a Taça Nacional de São Tomé e Príncipe (decisão 27). As subdivisões S e P ficam: as ligas de ilha as usam.
   Fonte: https://www.rsssf.org/tabless/saotome2025.html

27. CORRIGE | lusofonos.csv | Taça Nacional de São Tomé e Príncipe | Decisão 26 e achado da revisão (início).
   - A lista de copas da RSSSF dá, sob o mesmo título "Taça Nacional", a copa da era colonial (edições conhecidas em 1960, 1967, 1970 e 1974, com clubes das duas ilhas) e a de depois da independência, desde 1979/80. A linha fica uma só, como o campeonato de Cabo Verde, que junta a era colonial.
   - Campo inicio: 1960. Campo fonte: https://www.rsssf.org/tabless/saotomecuphist.html
   - Observação nova: "Taça de São Tomé e Príncipe / Santomean Cup / da FSF / jogada primeiro em cada ilha: a fase de São Tomé (São Tomé Island Cup na en.wikipedia, própria desde 2001) e a do Príncipe (desde o início dos anos 1990) dão os dois finalistas, sem linha própria, como as fases provinciais da Taça de Angola / a RSSSF lista sob o mesmo título a copa da era colonial (edições conhecidas em 1960, 1967, 1970 e 1974) e conta 34 títulos desde a independência, a partir de 1979/80 / sem edição em 1980/81, 1982/83, 1986/87, 1997, 2002, 2008 e 2020, sem informação de 2004 a 2006, 2009 e 2010 numa edição só".
   Fonte: https://www.rsssf.org/tabless/saotomecuphist.html

28. MANTER | lusofonos.csv | Campeonato Nacional da Divisão de Honra | Frente (3ª divisão de São Tomé).
   - Fica estadual (uf S), divisao 3. A RSSSF a põe no "São Tomé Championship", como "Third Level (Campeonato Nacional da Divisão de Honra)", só com clubes da ilha de São Tomé. A lista de divisões de baixo também a dá como "São Tomé Island, Third Level", desde 2013.
   Fonte: https://www.rsssf.org/tabless/saotomelowchamp.html

29. MANTER e CORRIGE | lusofonos.csv | Campeonato Regional do Príncipe | Frente (início).
   - O início 1985 fica. A en.wikipedia diz "The first edition took place in 1985".
   - A RSSSF dá clubes do Príncipe na final nacional desde 1978/79, sem dizer como eram escolhidos.
   - Na observação, trocar "a RSSSF dá clubes do Príncipe na fase nacional já antes de 1985: início a confirmar" por "a RSSSF dá clubes do Príncipe na final nacional desde 1978/79, sem dizer como eram escolhidos: início pela 1ª edição da liga (en.wikipedia)".
   Fonte: https://en.wikipedia.org/wiki/Pr%C3%ADncipe_Island_League

30. MANTER (fora) | lusofonos.csv | (Taça 17 de Janeiro, Taça Armandinho, do Príncipe) | Frente.
   - Segue sem linha. É um torneio de janeiro, antes da liga, com nome de homenagem (15ª edição em 2025). A RSSSF a põe em "Other Cup Tournament", fora da Taça Nacional. Não dá vaga e não tem organizador conhecido: é como os Torneios de Abertura (pré-temporada), que saem.
   Fonte: https://www.rsssf.org/tabless/saotome2025.html

31. MANTER e CORRIGE | lusofonos.csv | Supertaça Nacional de São Tomé e Príncipe | Frente (fim).
   - O fim atual e o intermitente ficam. A edição de 2025 foi jogada em março de 2026, por isso não aparece na página de 2025/26.
   - Campo inicio: 1996 (a 1ª edição na lista da RSSSF). Campo fonte: https://www.rsssf.org/tabless/saotomecuphist.html
   - Observação nova: "Supertaça Nacional António Aguiar / São Tomé and Príncipe Super Cup / da FSF / campeão contra o vencedor da Taça Nacional / edições em 1996, 1997, 1999, 2000 e desde 2010, sem 2020 e 2021 (RSSSF) / a de 2019 jogada em 2022 e a de 2025 em março de 2026 / a en.wikipedia dá também uma edição em 1995".
   Fonte: https://www.rsssf.org/tabless/saotomecuphist.html

Total: 31 decisões, 11 linhas novas (as supertaças regionais de Cabo Verde), 2 linhas saem (as Taças Regionais de São Tomé e do Príncipe), nenhuma PARTE, nenhuma ABERTA.

# Frente: Burkina Faso, Benin, Gâmbia, Serra Leoa e Libéria (oeste3.csv)

#### CAF, bloco 3: decisões das dúvidas da frente Burkina Faso, Benin, Gâmbia, Serra Leoa e Libéria (oeste3.csv) (30/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf3-rev\oeste3\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A Coupe de l'Indépendance do Benin continua terminando em 2009.

A dúvida da conferência sobre a Coupe du Bénin está na decisão 6. A dúvida geral da conferência sobre as ligas regionais que são fase do nacional (BFA) está na decisão 4.

Conferi os outros brutos do bloco 3, os dos blocos 1 e 2 da CAF, o caf.csv, o afc.csv e o conmebol-mundo.csv. Nenhum tem linha de BFA, BEN, GAM, SLE ou LBR. Não há repetida.

Nenhuma decisão muda o nome de uma linha com slug. Na linha ben-1 (Championnat National du Bénin) só muda a observação. Nenhuma linha vira PARTE. Não há subdivisão nova.

Usei as páginas da RSSSF guardadas nos pacotes (data/coleta/<slug>/rsssf) e as listas de copas da RSSSF.

##### Burkina Faso

1. MANTER (fora) | oeste3.csv | (sem linha) torneios regionais de 1956/57 do Alto Volta | Frente.
   - A página da RSSSF só tem resultados soltos de mata-mata de outubro e novembro de 1956: um grupo em Ouagadougou e outro em Bobo-Dioulasso.
   - Não há tabela, final nem campeão. Nada mostra que houve um campeonato da colônia.
   - O pacote bfa-1 também deixa 1956/57 de fora. Fica sem linha, citado na observação da Ligue 1, como já está.
   Fonte: https://www.rsssf.org/tablesb/burkf57.html

2. MANTER (fora) | oeste3.csv | (sem linha) Super Coupe Craven A e Coupe Craven A Inter Provinces | Frente.
   - A Super Coupe Craven A não é a Supercoupe AJSB. A 8ª edição da AJSB foi jogada em 14 de outubro de 2000 ("Super Cup (8. ed.)"). A lista da AJSB tem essa final como a de 1999/00, e a seguinte como a de 2000/01.
   - A Craven A foi outro torneio: dezembro de 2000, 4 clubes e o nome do patrocinador.
   - A Inter Provinces (1999 e 2000) também é torneio de patrocinador. Junta clubes das províncias, sem vaga nem acesso.
   - As duas ficam fora. A Supercoupe AJSB fica como está: a edição de 4 clubes de 1997/98 já está na observação dela.
   Fonte: https://www.rsssf.org/tablesb/burkfsupcuphist.html

3. MANTER (fora) | oeste3.csv | (sem linha) Coupe de la Ligue du Centre, Coupe de l'Indépendance 2007, Coupe de l'Assemblée Nationale 2017 e Tournoi de la Solidarité 2011 | Frente.
   - Coupe de la Ligue du Centre: copa de uma liga que é só um nível baixo da pirâmide, sem vaga nacional. É o caso da Coupe de la Ligue Régionale des Savanes do Togo, que saiu no bloco 2. Fica citada na observação da linha regional (decisão 4).
   - Coupe de l'Indépendance 2007: "between regional league selections". Torneio de seleções, comemorativo.
   - Coupe de l'Assemblée Nationale 2017: "tournament for regions; first ever edition". Seleções regionais, edição única.
   - Tournoi de la Solidarité 2011: 8 clubes da Division 3 de Ouagadougou, sem critério de entrada. Torneio de convite.
   Fonte: https://www.rsssf.org/tablesb/burkf07.html

4. CORRIGE | oeste3.csv | Championnats des Ligues Régionales | Frente (uma linha para todas as regiões; sobreposição com a Division 3 em 2025/26) e conferência (ligas regionais que são fase do nacional, BFA).
   - Fica uma linha só, e não uma por região. As regiões mudaram em 2025 (de 13 para 17), e a RSSSF não tem os anos de cada liga. É a regra das revisões: um nível abaixo do topo regional entra com uma linha por nível.
   - Em 2025/26 a RSSSF diz "the third level consists of regional leagues, whose winners qualify for a promotion tournament". Desde 2025/26, então, as ligas regionais são a fase regional da Division 3, que tem linha própria. A linha termina em 2024/25, como a do Togo (bloco 2, decisão 1).
   - A RSSSF já dá "Regional Leagues (Fourth Level) 2008". O 4º nível vem pelo menos de 2008, e não de "cerca de 2014/15".
   - Sem parte_de: as ligas não dão título nacional.
   - Campos: fim `2024`; situacao `extinto`; divisao `2` (o nível mais alto que a linha teve, até 1999/2000).
   - Observação nova inteira: `os campeonatos das ligas regionais da FBF (as 13 regiões até 2024/25: Ligue du Centre ou Ligue Régionale du Centre de Football em Ouagadougou, Ligue des Hauts-Bassins em Bobo-Dioulasso, Boucle du Mouhoun, Cascades, Centre-Est, Centre-Nord, Centre-Ouest, Centre-Sud, Est, Nord, Plateau Central, Sahel, Sud-Ouest) / nível 2 até 1999/2000 (o campeão ia ao play-off nacional de acesso à 1ª divisão), 3 a partir de 2000/01 e 4 pelo menos desde 2008 ('Regional Leagues (Fourth Level) 2008' na RSSSF) até 2024/25, quando os campeões regionais jogavam a Division 3 / desde 2025/26, já com as regiões da reforma de 2025 (Bankui, Sourou, Djôrô, Liptako, Goulmou, Guiriko, Nakambé, Nando, Nazinon e outras), são a fase regional da 3ª divisão (linha Championnat National de Troisième Division: 'the third level consists of regional leagues'), por isso a linha termina em 2024 / sem parte_de: não dão título nacional / início pela 1ª edição conhecida na RSSSF (Ligue du Centre 1999/2000), a confirmar / as copas das ligas (Coupe de la Ligue du Centre, desde 2005 ou 2006) ficam fora: copa de liga que é só um nível baixo da pirâmide, sem vaga nacional`.
   Fonte: https://www.rsssf.org/tablesb/burkf2026.html (burkf08 e burkf2025 confirmam o 4º nível e a Division 3 dos campeões regionais)

5. MANTER | oeste3.csv | Coupe Excellence | Frente (organizador não conhecido).
   - A RSSSF dá os clubes pela posição: "Four best teams of Division II 2000/01" e "2001/02". Não há convidados nem promotor citado.
   - Fica pelo precedente da Royals Cup do Togo (bloco 2, decisão 5). A observação já diz que o organizador não é citado.
   Fonte: https://www.rsssf.org/tablesb/burkf02.html

##### Benin

6. NOVA | oeste3.csv | Coupe du Dahomey | Conferência (linha própria para a Coupe du Dahomey).
   - A RSSSF tem três listas em "National Cups":
     - Coupe du Dahomey: 1951/52, 1963, 1967/68 e 1972 a 1975, com a final de 1976 cancelada;
     - Coupe de l'Indépendance: desde 1960;
     - Coupe du Bénin: desde 2002.
   - A soma "Number of Known Wins (40; since 1960)" junta só a Coupe de l'Indépendance até 2001, a Coupe du Bénin de 2002 a 2013, a edição de 2014 e a de 2019. A Coupe du Dahomey fica fora dessa soma: os 3 títulos do ASSO são os de 1968, 1970 e 1972 da Coupe de l'Indépendance.
   - A Coupe du Dahomey correu em paralelo à Coupe de l'Indépendance de 1963 a 1976. Ela não é a mesma copa que a Coupe du Bénin de 2002, e entre as duas há 25 anos sem nada.
   - Linha: `BEN;nacional;;Coupe du Dahomey;;copa;1951;1976;extinto;copa do Daomé, a 1ª das três listas de 'National Cups' da RSSSF, separada da Coupe de l'Indépendance e da Coupe du Bénin / edições conhecidas em 1951/52 (era colonial, o Daomé na AOF), 1963, 1967/68 e de 1972 a 1975 / em 1976 a final foi cancelada (o finalista Police foi dissolvido) / organizador não citado / correu em paralelo à Coupe de l'Indépendance (linha própria), a copa que a RSSSF conta como nacional desde 1960, e fica fora da soma dos 40 vencedores dela / sem ligação com a Coupe du Bénin de 2002 (linha própria), sem unificação;https://www.rsssf.org/tablesb/benincuphist.html`
   Fonte: https://www.rsssf.org/tablesb/benincuphist.html

7. CORRIGE | oeste3.csv | Coupe du Bénin | Conferência (consequência da decisão 6).
   - Campo inicio: `2002` (era 1951).
   - Observação nova inteira: `Coupe Nationale du Bénin / Benin Cup (Wikipédia en) / FBF / copa nacional desde 2002, quando tomou o lugar da Coupe de l'Indépendance (linha própria, que a RSSSF diz ter servido de copa nacional até 2001), sem unificação oficial / as duas correram em paralelo de 2002 a 2009 / em 2014 unificada com a Coupe de l'Indépendance como Coupe de l'Indépendance et de la Fédération / a RSSSF soma numa lista só 40 vencedores conhecidos desde 1960 (Coupe de l'Indépendance de 1960 a 2001, Coupe du Bénin de 2002 a 2013, a edição de 2014 e a de 2019) / a Coupe du Dahomey (1951/52 e 1963 a 1976) é outra copa, com linha própria, fora dessa soma / 2005 e 2009 a 2010 sem dados / em 2013 jogada por seleções regionais / não jogada de 2015 a 2018 e desde 2020 (Wikipédia fr)`.
   - A linha não tem slug nem é pai de parte.
   Fonte: https://www.rsssf.org/tablesb/benincuphist.html

8. MANTER | oeste3.csv | Coupe du Bénin e Coupe de l'Indépendance | Frente (ligação confusa entre as duas).
   - Ficam em duas linhas, sem parte. De 2002 a 2009 as duas foram jogadas no mesmo ano, então não são a mesma copa.
   - A RSSSF somar as duas numa lista só não é unificação oficial. Uma é a antecessora e a outra a sucessora, cada uma com a sua linha, e a observação cita a outra (decisão 7).
   - A Wikipédia fr chama a final de 2012 de "Coupe de l'indépendance 2012". Isso não muda a decisão: na RSSSF ela é a Coupe du Bénin de 2012.
   Fonte: https://www.rsssf.org/tablesb/benincuphist.html

9. MANTER (fora) | oeste3.csv | (sem linha) Coupe de la Ligue de l'Atlantique, Coupe Carré d'As e Regional Cups de 2000/01 | Frente.
   - São copas de ligas regionais e departamentais que hoje são o 4º nível, sem vaga nacional. É o mesmo critério da decisão 3 e da Coupe de la Ligue Régionale des Savanes do Togo.
   - A observação da linha Championnats des Ligues Régionales et Départementales já diz que elas não foram listadas.
   Fonte: https://www.rsssf.org/tablesb/benin00.html

10. MANTER e CORRIGE | oeste3.csv | Championnat National du Bénin | Frente (nome da linha de divisão 1). O nome fica. A linha tem o slug ben-1.
   - O nome atual muda quase todo ano: Ligue de Football Pro du Bénin na RSSSF (desde 2020/21), Super Ligue Pro no título da Wikipédia fr e Ligue Pro na temporada 2025/26 ("la compétition qui s'appelle désormais Ligue Pro"). Nenhum deles vale para a história toda.
   - Championnat National du Bénin é o nome que a Wikipédia en dá em francês para a liga desde 1969. A lista do pacote cobre o mesmo período. O nome fica.
   - Na observação, trocar "Ligue de Football Pro du Bénin desde 2020/21 (a fase final se chama Super Ligue Pro)" por "Ligue de Football Pro du Bénin desde 2020/21 (a fase final se chama Super Ligue Pro) / Ligue Pro desde 2025/26 (Celtiis Ligue Pro, patrocínio), de novo em liga única de 18 clubes / Super Ligue Pro no título do artigo da Wikipédia fr".
   Fonte: https://fr.wikipedia.org/wiki/Championnat_du_B%C3%A9nin_de_football

##### Gâmbia

11. MANTER e CORRIGE | oeste3.csv | Bathurst League | Frente (escopo nacional e nome).
   - O escopo fica nacional. O caso é diferente da Lagos League, que é local: na Nigéria havia outras ligas de cidade, e uma liga nacional nova começou em 1972. Na Gâmbia, a liga de Bathurst era a única do território e continuou depois da independência como GFA League First Division.
   - A RSSSF põe as duas épocas numa lista só ("before independence" e "since independence"), mas conta só os títulos desde a independência. A linha da 2ª divisão já é nacional e vai de 1954 até hoje.
   - A linha continua separada da GFF League First Division pela regra da era colonial, como o Championnat du Dahomey e o Championnat du Togo (1934-1960).
   - O nome fica: "Bathurst League" é o único que a fonte dá (1940). A observação já diz que o nome de cada época é a confirmar.
   - Na observação, trocar "/ o pacote gam-1 não o conta / antecessora da GFF League First Division, sem unificação" por "/ o pacote gam-1 não o conta / escopo nacional, e não local como a Lagos League: era a única liga do território e continuou depois da independência como GFF League First Division (a RSSSF põe as duas épocas numa lista só, mas só conta os títulos desde a independência) / linha separada pela regra da era colonial, sem unificação".
   Fonte: https://www.rsssf.org/tablesg/gambchamp.html

12. MANTER (fora) e CORRIGE | oeste3.csv | GFF Super Cup | Frente (League Super Cup de 2003, SS Ceesay Trophy, knockouts regionais e nawettan).
   - A "League Super Cup" de 14 de dezembro de 2003 é a edição de 2003 da GFF Super Cup. A lista da RSSSF dá "2003 Wallidan 4-2 Armed Forces [played 14 Dec 2003]". Não ganha linha.
   - O SS Ceesay Trophy só aparece numa final de 1984. É troféu de edição única e fica fora.
   - Os knockouts regionais são copas de regiões que só são o 3º nível, e ficam fora pelo critério da decisão 3. As competições nawettan estão fora da pirâmide, como a linha GFF Third Division já diz.
   - Na observação da GFF Super Cup, trocar "/ não disputada em 2020, 2021 e 2023" por "/ não disputada em 2020, 2021 e 2023 / a 'League Super Cup' de 14 de dezembro de 2003 (página 2002/03 da RSSSF) é a edição de 2003 desta linha".
   Fonte: https://www.rsssf.org/tablesg/gambcuphist.html

13. CORRIGE | oeste3.csv | GFA President's Trophy | Frente (anos).
   - A 1ª edição está na página "Gambia 2002" da RSSSF ("[First edition]") e foi jogada em julho de 2002.
   - A 2ª foi em julho e agosto de 2003 (página 2002/03).
   - A 3ª "starts in October", na página 2003/04. Essa página vai até a Super Cup de 2 de janeiro de 2005, então o outubro é o de 2004.
   - Campo inicio: `2002` (era 2001). O fim 2004 fica.
   - Na observação, trocar "President's Cup (2001/02)" por "President's Cup (2002)".
   - Na observação, trocar "3 edições conhecidas (Wallidan venceu as duas primeiras, a 3ª começou em outubro de 2004, a confirmar)" por "3 edições conhecidas: julho de 2002 ('First edition' na página 2002 da RSSSF), julho e agosto de 2003 (página 2002/03) e a 3ª, que começou em outubro de 2004 (página 2003/04) / sem dados de edições depois".
   Fonte: https://www.rsssf.org/tablesg/gamb02.html

##### Serra Leoa

14. MANTER (fora) | oeste3.csv | (sem linha) Beresford-Stooke Cup | Frente.
   - A RSSSF a põe entre as copas da Western Area (1949 a 1954, com anos sem dados), mas não diz o organizador nem o formato.
   - A Western Area já tem a copa principal (Association Cup) e a copa da Division 1 (Stevenson's Cup). A Beresford-Stooke leva o nome do governador da época, e nenhuma fonte diz que fosse oficial. Fica fora.
   Fonte: https://www.rsssf.org/tabless/siercuphist.html

15. MANTER (fora) | oeste3.csv | (sem linha) Ernest Bai Koroma Trophy e Interregional Tournament 2023 | Frente.
   - Ernest Bai Koroma Trophy: "annual tournament named after Dr. Ernest Bai Koroma", jogado pelos clubes do Norte, com final em 25 de dezembro. A fonte não cita organizador oficial nem vaga. É copa de uma região que só é o 3º nível, e o nome é de homenagem.
   - Interregional Tournament 2023: edição única, com 4 clubes (semifinais e final em maio de 2023) e sem critério de entrada. Fica fora como torneio de convite.
   Fonte: https://www.rsssf.org/tabless/sier-ebktrophy.html

16. MANTER e CORRIGE | oeste3.csv | District Second Divisions | Frente (pouca base).
   - A base é maior do que a linha diz. A página 2023/24 da RSSSF tem "Second Division" em Kono, em Bombali e em Tonkolili, com clubes "promoted to Division 1" do distrito. Em Bo (2019), a Division Two tem play-off de acesso à Division One.
   - O 4º nível fica. A Division 3 de Kambia (5º nível) continua só na observação, sem dados.
   - Na observação, trocar "as segundas divisões dos distritos (Bo Division Two em 2019 e 2021, Kambia Second Division em 2021)" por "as segundas divisões dos distritos (Bo Division Two em 2019 e 2021, Kambia Second Division em 2021, Second Division de Kono, de Bombali e de Tonkolili em 2023/24), com acesso à Division One do distrito".
   - Na observação, trocar "4º nível, a confirmar" por "4º nível".
   Fonte: https://www.rsssf.org/tabless/sier2024.html

##### Libéria

17. MANTER (fora) | oeste3.csv | (sem linha) President's Cup, Who Owns the Land Tournament 2019, Coca-Cola Top 8 e torneios de paz e de caridade | Frente.
   - A President's Cup aparece na RSSSF em 2007, 2008, 2011, 2015, 2019 ("NB: first edition") e 2020/21. Não há lista de vencedores nem organizador. A nota "first edition" de 2019 mostra que não é uma série única.
   - O número de clubes muda (18 em 2015), e não há critério de entrada. Fica fora como torneio de convite.
   - Os outros também ficam fora: o Who Owns the Land junta clubes escolhidos de várias divisões, e a Coca-Cola Top 8 é de patrocinador.
   Fonte: https://www.rsssf.org/tablesl/liber2019.html

18. MANTER (fora) | oeste3.csv | (sem linha) liga de Monróvia antes de 1956 | Frente.
   - A RSSSF só cita os clubes pioneiros dos anos 1930, a fundação da LFA em 1936 e um jogo de 1945, "but the corresponding competition is not clear". Não há competição para listar.
   Fonte: https://www.rsssf.org/tablesl/liber56.html

19. MANTER | oeste3.csv | LFA First Division | Frente (início em 1956, pacote desde 1963).
   - Fica uma linha só, com início em 1956. É a mesma liga: a RSSSF diz "first official match Barrolle in LFA league" em 1956/57, e a lista de campeões começa com "1956-62 not known".
   - O pacote lbr-1 começa em 1963 só porque não há campeões conhecidos antes. A observação já diz isso.
   - A linha tem o slug lbr-1. Nada muda.
   Fonte: https://www.rsssf.org/tablesl/liberchamp.html

ABERTA: nenhuma.

# Frente: Gabão, Guiné Equatorial, República Centro-Africana e Chade (central.csv)

#### CAF, bloco 3: decisões das dúvidas da frente Gabão, Guiné Equatorial, República Centro-Africana e Chade (central.csv) (30/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf3-rev\central\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A Coupe de l'Indépendance segue como repetida da Coupe du Gabon. A decisão 6 só põe nos campos o que a junção já escreveu na observação.

As dúvidas da conferência sobre a Liga de la Región Insular e a Continental, a Liga Indígena e a European League, a Ligue de Bangui, a Deuxième Division de Bangui e a Coupe de la Ligue de N'Djaména são as mesmas da frente. Por isso aparecem uma vez só.

Conferi os outros brutos do bloco 3, os dos blocos 1 e 2 da CAF, o caf.csv, o afc.csv e o conmebol-mundo.csv. Só o caf.csv (Coupe de l'A.E.F.) e o cgo-cmr.csv (Championnat du Moyen-Congo) citam estes países. Nenhuma linha se repete.

Linhas com slug: National Foot 1 (gab-1), Liga Nacional de Fútbol de Guinea Ecuatorial (eqg-1), Super Ligue (cta-1) e Championnat National du Tchad (cha-1). Nenhuma muda de nome; na eqg-1 e na cta-1 só muda a observação. Nenhuma linha é pai de parte, e nenhuma vira PARTE.

Conferi que cada trecho a trocar aparece uma vez só na sua linha do bruto. Usei as páginas da RSSSF guardadas nos pacotes (data/coleta/<slug>/rsssf) e as listas de copas da RSSSF (gabcuphist, cafrcuphist, tsjacuphist).

##### Guiné Equatorial

1. REPETIDA | central.csv | Liga de la Región Insular e Liga de la Región Continental | Conferência (partes de confiança média) e frente (liga ou turno).
   - As duas saem. São os grupos da 1ª fase da própria Liga Nacional, não ligas à parte.
   - A RSSSF põe tudo sob o título "Liga Nacional de Fútbol": "First Stage | Liguilla Nacional", e dentro da 1ª fase "Región Insular | Región Continental" (2024/25). A página de 2000 diz "First Stage / Región Continental / Qualified to Liguilla Nacional".
   - A Wikipédia es diz "los 24 equipos se encuentran subdivididos en dos grupos". O pacote eqg-1 já as lê como grupos.
   - Nenhuma fonte dá um título regional próprio. Por isso o precedente dos regionais do Mali não vale aqui.
   - Fica a Liga Nacional de Fútbol de Guinea Ecuatorial (slug eqg-1; o nome não muda).
   - Na observação dela, trocar "desde 2000 em geral 1ª fase em duas ligas regionais (Liga de la Región Insular e Liga de la Región Continental, linhas próprias) e Liguilla Nacional que dá o título" por "desde 2000 em geral 1ª fase em dois grupos regionais (Región Insular e Región Continental, sem linha própria: são a 1ª fase da própria liga, 'First Stage' na RSSSF, e o pacote eqg-1 os lê como grupos) e Liguilla Nacional que dá o título / em 1987 a RSSSF só tem a tabela continental e em 1990 só a insular".
   Fonte: https://www.rsssf.org/tablese/eqguinea2025.html

2. CORRIGE | central.csv | Liga Indígena | Conferência e frente (escopo e ligação com a era colonial).
   - Fica como linha própria. A liga de locais e a de europeus eram separadas pelo regime colonial, e só em 1979 viraram uma liga única. Não é uma liga paralela a uma liga oficial mista. Vale a regra das ligas do apartheid, e não o precedente do CST da Líbia.
   - escopo: estadual. uf: I. A RSSSF de 1979 dá os clubes da liga indígena como "all from the capital Santa Isabel".
   - O id muda: de eqg-nac-liga-indigena para eqg-i-liga-indigena. A linha não tem slug nem é pai de parte.
   - Observação nova inteira: "native league, Liga Indigenas (RSSSF) / liga dos clubes locais da ilha de Fernando Póo (Bioko) na Guiné Espanhola e, depois da independência (1968), até 1978, separada da liga de europeus (European League, linha própria) / as duas ligas eram separadas pelo regime colonial: linha própria, como as ligas do apartheid / clubes de Santa Isabel (Malabo) e arredores (Rebola, Baney): a RSSSF de 1956/57 e a de 1979 dão os clubes como 'all from the capital Santa Isabel', por isso escopo da Região Insular (a RSSSF cita também o Atlético Ebebiyin, do continente, entre os participantes dos anos 1960, sem dizer de qual liga) / campeões conhecidos só de 1955/56, 1964 e 1968 / nos anos 1960 duas divisões, com uns 8 clubes no 1º nível (só o 1º aqui) / fim em 1978: a RSSSF diz que 1979 foi a 'first season (since 1956/57) in which there were no separate leagues for Europeans and for locals' / antes, o Campeonato de la Zona Insular (linha própria), sem ligação dada pela RSSSF / antecessora sem unificação da Liga Nacional: o projeto (eqg-1) e a RSSSF contam desde 1979".
   - fonte (campo): https://www.rsssf.org/tablese/eqguinea79.html
   Fonte: https://www.rsssf.org/tablese/eqguinea79.html

3. CORRIGE | central.csv | European League | Conferência (liga étnica?) e frente.
   - Fica, pelo mesmo motivo da decisão 2. O CST da Líbia saiu por ser a liga de uma comunidade, paralela à liga oficial da COT. Aqui as duas ligas eram separadas pela própria organização colonial, e se uniram na Primera División de 1979.
   - escopo: estadual. uf: I. Em 1956/57, "all clubs listed were from Santa Isabel".
   - O id muda: de eqg-nac-european-league para eqg-i-european-league. A linha não tem slug nem é pai de parte.
   - Observação nova inteira: "liga dos clubes europeus da Guiné Espanhola, separada da Liga Indígena (linha própria) até 1978, quando as duas se uniram na Primera División (RSSSF) / as duas ligas eram separadas pelo regime colonial, e esta não era paralela a uma liga oficial mista (ao contrário do CST da Líbia, que saiu): linha própria, como as ligas do apartheid / participantes conhecidos só de 1956/57, todos de Santa Isabel (Malabo): CD Juvenil, Barcelona Junior, CD Santa Isabel, CD Los Polos, CD Canarias, por isso escopo da Região Insular / nome em inglês da RSSSF e da Wikipédia en, sem nome espanhol conhecido / início pela 1ª edição conhecida (1956/57) / campeões desconhecidos / fim em 1978, pela nota da RSSSF de 1979 ('no separate leagues' pela 1ª vez desde 1956/57) / o projeto (eqg-1) não a conta".
   Fonte: https://www.rsssf.org/tablese/eqguinea57.html

4. MANTER e CORRIGE | central.csv | Campeonato de la Zona Insular | Conferência (pode ser repetida) e frente.
   - Fica separada da Liga Indígena. A RSSSF não tem lista única nem nota que ligue as duas: a lista de campeões começa na "native league" de 1955/56. É o critério das ligas coloniais: uma linha só quando uma fonte dá uma lista única.
   - O fim fica "?".
   - Na observação, trocar "participantes conhecidos de 1951/52 / depois, a liga de europeus e a Liga Indígena de Santa Isabel (linhas próprias): ligação e fim a confirmar na RSSSF" por "edições vistas na RSSSF: 1948/49 ('first ever edition') e 1951/52 (só os participantes) / em 1955/56 já havia a Liga Indígena e, desde 1956/57, a European League (linhas próprias), sem nota da RSSSF que as ligue a esta: ficam separadas / parte dos clubes de 1951/52 (La Cultural, Español, Isleño, Real Rebola Rojo) jogou depois a Liga Indígena / fim desconhecido".
   Fonte: https://www.rsssf.org/tablese/eqguinea52.html

5. MANTER (fora) | central.csv | (sem linha) Trofeo Teodoro Nguema Obiang Mangue, Trofeo Vino Casa, Copa del 3 de agosto | Frente.
   - O troféu TNO tem o nome de um patrono e as fontes não dão regra de vaga. O Vino Casa é de patrocínio. A Copa del 3 de agosto de 2016 é comemorativa. Ficam fora.
   - A liga de Annobón (2014) segue só na observação da Tercera División: um ano só, sem acesso conhecido.
   Fonte: https://www.rsssf.org/tablese/eqguinea2013.html

##### Gabão

6. CORRIGE | central.csv | Coupe du Gabon | Junção (repetida já decidida) e a própria linha.
   - A junção escreveu "fim 2013, situacao intermitente" na observação, mas os campos ficaram 1982 e extinto. A observação ainda diz "sucedida pela Coupe de l'Indépendance (linha própria)", e essa linha não existe mais.
   - fim: 2013. situacao: intermitente.
   - Observação nova inteira: "copa entre seleções provinciais ou clubes que representavam a sua província (RSSSF) / final no 17 de agosto (independência) / a de 1982 foi a 22ª edição, e o Estuaire ficou com o troféu depois do 3º título seguido / vencedores desconhecidos em 1961-63 e 1965-72 / continuada como Coupe de l'Indépendance (1983, 1984 e de 2003 a 2013, sem edição de 1985 a 2002, 2008 a 2011 desconhecidos, venceu a seleção sub-20 em 2012 e 2013): a RSSSF diz 'succeeded by the Coupe de l'Indépendance' e 'a continuation of the former Coupe du Gabon', e as duas eram jogadas por seleções provinciais ou clubes que representavam a sua província: uma linha só / não confundir com a Coupe du Gabon Interclubs (linha própria, de clubes)".
   Fonte: https://www.rsssf.org/tablesg/gabcuphist.html

7. CORRIGE | central.csv | Championnat de l'Estuaire | Frente (início).
   - A RSSSF põe a nota de 1958 sob o próprio título "Championnat de l'Estuaire": "1958 champions presumably were Abeilles, as they qualified for the Coupe d'Afrique Equatoriale Française 1958/59". É a mesma lista, então fica uma linha só.
   - inicio: 1958.
   - Na observação, trocar "lista da RSSSF de 1966/67 a 1976/77 (1974/75 e 1975/76 abandonadas), mas já existia antes (o campeão de 1958, presumivelmente o Abeilles, foi à Coupe de l'A.E.F.): início a confirmar na RSSSF" por "lista da RSSSF de 1966/67 a 1976/77 (1974/75 e 1975/76 abandonadas) / início pela 1ª edição conhecida, 1958 (RSSSF: 'the 1958 champions presumably were Abeilles', o clube que foi à Coupe de l'A.E.F. de 1958/59) / 1959 a 1965 e início real desconhecidos".
   Fonte: https://www.rsssf.org/tablesg/gabchamp.html

8. MANTER (fora) | central.csv | (sem linha) Mini-Championnat de 1977, Ligue des Champions de Woleu, Tournoi Interclubs de Port-Gentil, Tournois de la Libération | Frente.
   - O Mini-Championnat de 1977 foi jogado uma vez, e a RSSSF não sabe dizer o critério de entrada. Não deu título nacional.
   - Os outros são torneios de uma província ou comemorativos, sem acesso.
   Fonte: https://www.rsssf.org/tablesg/gab2019.html

##### República Centro-Africana

9. MANTER e CORRIGE | central.csv | Super Ligue | Frente (nome da linha do cta-1).
   - O nome fica "Super Ligue". Numa liga ativa vale o nome de hoje, e a RSSSF diz que em 2025/26 "a nationwide Super Ligue was introduced". A Wikipédia en dá à mesma liga os nomes "Ligue de Bangui" e "Super Ligue".
   - O nome "Championnat National" daria o mesmo id da linha do torneio de 2021 a 2024.
   - Na observação (slug cta-1; o nome não muda), trocar "a Ligue de Football de Bangui (2009-2024/25, linha própria, da qual o projeto conta a 1ª divisão)" por "a Ligue de Football de Bangui (linha própria, sem parte_de: o projeto conta a sua 1ª divisão de 2008 a 2024/25, 17 edições; antes, a RSSSF já chama o campeonato de 'Ligue de Bangui de Foot-ball?' em 2001 e de 'Championnat de la Ligue de Bangui' em 2008)".
   Fonte: https://www.rsssf.org/tablesc/cafr2025.html

10. CORRIGE | central.csv | Ligue de Football de Bangui | Conferência (a frase "parte da linha Super Ligue") e frente (nível de hoje e Coupe Touadéra).
    - Fica sem parte_de, pelo precedente do Distrito de Bamako e da Dhaka League: segue ativa, e o pacote não conta os anos de 1948 a 2007.
    - O pacote cta-1 conta 17 edições dela, de 2008 a 2024/25. A de 2008 já tem no pacote o nome "Ligue de Bangui". A de 2014/15 não foi disputada.
    - A divisao fica 2 (presumida). A RSSSF ainda não tem a página da Super Ligue de 2025/26.
    - Na observação, trocar "e de 2009 a 2024/25 a sua 1ª divisão é o campeonato nacional na contagem do projeto (parte da linha Super Ligue)" por "e de 2008 a 2024/25 a sua 1ª divisão é o campeonato nacional na contagem do projeto: o pacote cta-1 conta essas 17 edições na linha Super Ligue, e esta linha fica sem parte_de (segue ativa, e o pacote não conta os outros anos), como o Distrito de Bamako e a Dhaka League".
    - Na observação, trocar "abaixo: a Deuxième Division de Bangui (linha própria)" por "abaixo: a Deuxième Division de Bangui (linha própria) / a Coupe de la Ligue de Bangui (2004) e a Coupe Touadéra (2017-2024) ficam fora: copa de liga de cidade e torneio comemorativo".
    Fonte: https://www.rsssf.org/tablesc/cafrchamp.html

11. MANTER e CORRIGE | central.csv | Deuxième Division de la Ligue de Bangui | Conferência (2ª divisão de liga de cidade) e frente (nível).
    - Fica. É o 2º nível da liga de cidade que o pacote cta-1 conta como campeonato nacional (2008 a 2024/25). As páginas da RSSSF já mostram a "division 2" desse campeonato em 2001 e em 2008.
    - O precedente é a Dhaka Second Division League (BAN) e a Thimphu League B-Division (BHU), que entraram pelo mesmo motivo.
    - A Deuxième Division de N'Djaména segue fora. O pacote cha-1 não conta a liga de N'Djaména em nenhum ano (deixa 2010, 2011, 2012 e 2014 de fora), e lá vale a regra das ligas de cidade.
    - A divisao fica 3 (presumida, por causa da Super Ligue).
    - Na observação, trocar "/ início a confirmar" por "/ fica, como a Dhaka Second Division League e a Thimphu League B-Division: é o 2º nível da liga de cidade que o pacote cta-1 conta como campeonato nacional (2008 a 2024/25), com 'division 2' já nas páginas da RSSSF de 2001 e de 2008 / início a confirmar".
    Fonte: https://www.rsssf.org/tablesc/cafr08.html

12. MANTER (fora) | central.csv | (sem linha) Division 3 de Bangui | Frente.
    - A RSSSF só a cita uma vez, em 2009: "Division 1, Division 2 and Division 3 starts on Jan 24". Não há período nem acesso conhecido.
    - Fica só na observação da Deuxième Division, como já está.
    Fonte: https://www.rsssf.org/tablesc/cafr09.html

13. SAI | central.csv | Coupe Touadéra | Frente (comemorativa? é a mesma Coupe de la Ligue de Bangui?).
    - Em 2017 foi a "Coupe de la Ligue", com final em 21 de setembro: a copa da Ligue de Bangui, uma copa de liga de cidade.
    - De 2018 em diante passou a se chamar "Coupe de la Ligue (Coupe Président Faustin Archange Touadéra)". Em 2021 virou "Coupe de l'investiture du Président de la République", e em 2022 e 2024 "Coupe de l'investiture du professeur Archange Touadera".
    - São 8 clubes de Bangui num mata-mata de uma semana, com final perto de 30 de março, o aniversário da posse. A página de 2024 a põe em "Other Tournaments".
    - Sai por duas regras: é copa de liga de cidade e é torneio comemorativo. Ela não dava vaga na CAF (a vaga é da Coupe Nationale).
    - A nota vai na observação da Ligue de Football de Bangui (decisão 10).
    Fonte: https://www.rsssf.org/tablesc/cafr2018.html

14. MANTER (fora) | central.csv | (sem linha) Coupe SOGESCA, Tournoi Quadrangulaire, Coupe Couronne du Travail, 40th Francophone Anniversary Cup, Coupe de l'Unité de 2012, Tournoi Romain Sato, Coupe de la Paix, Ouaka Cup, Coupe de la Sous-ligue de Bambari | Frente.
    - São de patrocínio, comemorativos, de edição única ou de subdivisão.
    - O Tournoi Quadrangulaire de 2001 foi um torneio da federação "in order to designate clubs for African club cups", com uma edição só. Fica fora, como os play-offs de vaga.
    Fonte: https://www.rsssf.org/tablesc/cafr2018.html

##### Chade

15. MANTER e CORRIGE | central.csv | Coupe de la Ligue de N'Djaména | Conferência e frente (a Coupe du Chari-Baguirmi na mesma linha).
    - É a mesma copa. A página de 2003/04 dá a vaga continental aos "winners of the Coupe du Chari-Baguirmi" e chama a mesma copa de "Coupe de la Ligue du Chari-Baguirmi", a copa da liga da "Région de N'Djamena".
    - As listas não se chocam. A da Coupe du Chari Baguirmi tem 1994/95, 1995/96 e 1998/99. A da Coupe de la Ligue tem 1996, depois "1997-02" desconhecidos e de 2002/03 a 2014. A 1995/96 é a 1996, e a 1998/99 cai nos anos desconhecidos.
    - A linha fica, como exceção à regra das copas de liga de cidade: ela deu a vaga do país na Copa das Confederações da CAF nos anos sem Coupe du Tchad (2004 e 2010). A Mulford Cup de Lagos saiu porque não foi a copa principal do país.
    - Na observação, trocar "Coupe du Chari-Baguirmi (1994/95-1998/99, lista à parte na RSSSF)" por "Coupe du Chari-Baguirmi (1994/95, 1995/96 e 1998/99, lista à parte na RSSSF, mas a mesma copa: a página de 2003/04 a chama de 'Coupe du Chari-Baguirmi' e de 'Coupe de la Ligue du Chari-Baguirmi', e as listas não se chocam, pois a 1995/96 é a 1996 e a 1998/99 cai nos anos desconhecidos de 1997 a 2002)".
    - Na observação, trocar "quando a Coupe du Tchad não era disputada" por "quando a Coupe du Tchad não era disputada (fica, como exceção à regra das copas de liga de cidade: foi a copa de fato do país nesses anos)".
    Fonte: https://www.rsssf.org/tablest/tsja04.html

16. MANTER | central.csv | Coupe Présidentielle | Frente (organizador e relação com a Coupe du Tchad).
    - A lista da RSSSF dá 1960/61, de 1962/63 a 1965/66, e "1966-79" como desconhecidos. Não há nota de organizador.
    - Nada liga esta copa à Coupe du Tchad (desde 1969/70). Fica como está; o fim em 1979 veio da junção.
    Fonte: https://www.rsssf.org/tablest/tsjacuphist.html

17. CORRIGE | central.csv | Supercoupe du Tchad | Frente (a edição de 2012).
    - Em 2012 só houve as competições da Ligue de N'Djaména; por isso o pacote cha-1 deixa esse ano de fora.
    - A lista de copas da RSSSF só dá a de 2019 como Supercoupe du Tchad. A nota da RSSSF dá ao Gazelle "two Supercoupe de la Ligue titles", e o Gazelle jogou a de 2012. A de 2016 tem o título "Super Coupe (Ligue de N'Djamena)".
    - Os campos não mudam: a edição de 2008 segura o início.
    - Na observação, trocar "2012 (jogada em mar/2013, talvez a da Ligue de N'Djaména, a confirmar)" por "2012 (jogada em mar/2013, provavelmente a da Ligue de N'Djaména: naquele ano só houve as competições dessa liga, e a RSSSF dá ao Gazelle, que a jogou, dois títulos da 'Supercoupe de la Ligue')".
    Fonte: https://www.rsssf.org/tablest/tsja2012.html

18. MANTER (fora) | central.csv | (sem linha) Coupe NSKN, Coupe de Fort-Lamy, Coupe de l'Ambassade de l'URSS, Coupe de la Libération de l'Unité et des Martyrs, Coupe des Martyrs, Coupe de l'UNIR, Coupe de la Solidarité, Coupe Fair Play, Coupe du Centenaire de N'Djaména, Coupe SACCOGER, Coupe MUR, Tournoi de la Paix, Tournoi de Solidarité | Frente.
    - São de uma edição, de patrocínio, comemorativas, de partido ou de embaixada. A Coupe Fair Play só tem 1997/98 e 2001/02. Ficam fora.
    Fonte: https://www.rsssf.org/tablest/tsjacuphist.html

##### Internacionais

19. MANTER | caf.csv | Coupe de l'A.E.F. | Frente (nenhuma internacional nova).
    - A Coupe de l'A.E.F. e a Coupe UNIFFAC des clubs já estão no caf.csv. A Coupe UDEAC e a Coupe CEMAC são de seleções e ficam fora.
    Fonte: https://www.rsssf.org/tablesg/gabchamp.html

Nenhuma ficou ABERTA.

# Frente: Zimbábue, Namíbia, Malawi e Lesoto (austral2.csv)

#### CAF, bloco 3: decisões das dúvidas da frente Zimbábue, Namíbia, Malawi e Lesoto (austral2.csv) (30/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf3-rev\austral2\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção" (as ligas de cidade com BU, HA, KH e ER ficam).

As dúvidas da conferência sobre a OK Grand Challenge e a OK Woza Bhora e sobre os nomes de patrocinador são as mesmas da frente. Aparecem uma vez só (decisões 6 e 7).

Conferi os outros brutos do bloco 3, os dos blocos 1 e 2 da CAF (com caf.csv e austral.csv), o afc.csv e o conmebol-mundo.csv. Nenhum tem linha do Zimbábue, da Namíbia, do Malawi ou do Lesoto. A liga e a copa da Rodésia e Niassalândia de 1961 estão só em caf.csv, como dizem as observações. Não há repetida.

Nenhuma decisão muda o nome de uma linha com slug (Zimbabwe Premier Soccer League = zim-1, Namibia Premiership = nam-1, Super League of Malawi = mwi-1, Lesotho Premier League = les-1). Nenhuma linha da frente é pai de parte. Nenhuma vira PARTE.

Usei as páginas da RSSSF guardadas nos pacotes (data/coleta/zim-1, nam-1, mwi-1 e les-1, pasta rsssf) e as quatro listas de copas da RSSSF (zimbcuphist, namicuphist, malawcuphist, lesocuphist), baixadas uma vez. Cada trecho a trocar aparece uma vez só no bruto.

Critérios usados (os das revisões anteriores):
- torneio comemorativo sai, mesmo sendo da federação e com os clubes do topo (PRK na AFC, Togo e Gana no bloco 2 da CAF);
- pré-temporada sai;
- copa de patrocinador entra quando tem os clubes da 1ª divisão, sem convidados, mesmo sem organizador citado (Royals Cup de Gana, bloco 2); sem formato conhecido, fica fora;
- uma linha só quando a fonte dá uma lista só; antecessora ou sucessora sem unificação fica separada;
- código de subdivisão criado quando a liga junta várias de hoje (ZAM MID, Northern NSW, Iraq Central FA).

##### Zimbábue

1. SAI | austral2.csv | Independence Trophy | Frente (comemorativo com vaga por posição).
   - A RSSSF o chama de troféu "for the 'Uhuru Cup'", o jogo do Dia da Independência.
   - O mesmo troféu foi jogado entre seleções (1980, 1981 e 2018), em amistosos (1982, 1984), entre zonas (1985) e entre clubes nos outros anos. Em 2005 foi ampliado para 8 clubes "as part of Silver Jubilee celebrations".
   - É um torneio comemorativo. Ele sai mesmo com os primeiros da liga, como a Heroes Cup de Ruanda e o prêmio Mangyongdae da Coreia do Norte.
   - A Lesotho Independence Cup fica (decisão 24). Lá a copa é o "Top 4" da LeFA, e a edição de 1999 foi a fase final da liga.
   Fonte: https://www.rsssf.org/tablesz/zimbcuphist.html

2. MANTER | austral2.csv | Cup of Zimbabwe e Munhumutapa Challenge Cup | Frente (Chibuku Super Cup).
   - A RSSSF põe a Castle Cup, a ZIFA Unity Cup, a CBZ Cup, a Mbada Diamonds Cup e a Chibuku Super Cup numa lista só: é uma linha só.
   - A RSSSF diz que em 2026 "the Munhumutapa Challenge Cup was the main cup competition". Ela fica como linha própria.
   Fonte: https://www.rsssf.org/tablesz/zimbcuphist.html

3. MANTER (sem linha) e CORRIGE | austral2.csv | Cup of Zimbabwe | Frente (ZIFA Unity Cup antes de 2001).
   - A RSSSF só cita a "ZIFA Cup 1989" ("inaugural edition", final Dynamos 4-2 Highlanders) e a edição de 1992 ("Highlanders beat Dynamos 5-3 on aggregate").
   - Não há participantes, formato nem as edições de 1990 e 1991. As duas finais conhecidas são dos dois maiores clubes de Harare e Bulawayo. Pode ser um jogo especial. Sem formato, não ganha linha.
   - Na observação, trocar "/ a ZIFA Unity Cup teve edições antes, até 1992 (ZIFA Cup 1989), fora desta linha" por "/ a ZIFA Unity Cup teve edições antes, de 1989 (ZIFA Cup, 'inaugural edition') a 1992, fora desta linha e sem linha própria: só se conhecem as finais Dynamos x Highlanders de 1989 e 1992, sem formato nem participantes".
   Fonte: https://www.rsssf.org/tablesz/zimb89.html

4. MANTER e CORRIGE | austral2.csv | Bulawayo First League e Salisbury First League | Frente (liga ou copa).
   - A RSSSF lista os dois títulos entre as "Regional Rhodesian Cups until 1935". Mas o nome é o da divisão ("First League"), e a mesma página tem a Ben Wilson Cup "for Second League teams". Tudo indica o troféu da 1ª divisão de cada liga de cidade.
   - Ficam como ligas locais da era colonial, só a 1ª divisão, como a Lagos League. As copas das cidades saem (copa de liga de cidade sai).
   - As ligas africanas, como a de Bulawayo de 1941, seguem fora: não há lista nem período.
   - Bulawayo First League, na observação, trocar "(dados depois de 1935 desconhecidos)" por "(dados depois de 1935 desconhecidos) / a RSSSF a põe entre as 'Regional Rhodesian Cups until 1935', mas o nome e a Ben Wilson Cup ('for Second League teams') indicam o troféu da 1ª divisão (First League) da liga da cidade / as copas da cidade (MacGillivray Cup) ficam fora".
   - Salisbury First League, na observação, trocar "(dados depois de 1934 desconhecidos)" por "(dados depois de 1934 desconhecidos) / a RSSSF a põe entre as 'Regional Rhodesian Cups until 1935', mas o nome indica o troféu da 1ª divisão (First League) da liga da cidade / as copas da cidade (Vigne Cup, Salisbury Knock-out Cup, Tim Percy Challenge Cup) ficam fora".
   Fonte: https://www.rsssf.org/tablesz/zimbcuphist.html

5. MANTER | austral2.csv | Southern League | Frente (SZSL e Northern League de 1979).
   - A linha fica: o campeão jogou o título com o da Castle League em 1973 ("Champion of Champions Final") e com o da Northern League em 1979 ("Championship Final").
   - A South Zone Soccer League de 1977 foi formada pelo Highlanders ao sair da RNFL. É liga dissidente, sem reconhecimento: fica só na observação.
   - A Northern League só aparece em 1979, como a outra metade da disputa. Fica só na observação, como as zonas de 1966.
   Fonte: https://www.rsssf.org/tablesz/zimb79.html

6. CORRIGE | austral2.csv | OK Grand Challenge e OK Woza Bhora Cup | Conferência e frente (a mesma copa?).
   - Não é a mesma copa. A RSSSF tem duas listas, e a página de 2004 chama a OK Woza Bhora de "Inaugural edition". O patrocinador (a OK Zimbabwe) é o mesmo. Ficam duas linhas, sem unificação.
   - A OK Grand Challenge teve 4 clubes em 2002 e os 8 primeiros da liga de 2002 em 2003 ("first edition with 8 participants (top-8 league 2002) instead of 4").
   - A OK Woza Bhora de 2004 teve os 4 clubes mais votados pelo público. A de 2005 teve "all top flight clubs". Fica pela edição de 2005. A MTN Cup do Sudão do Sul, só com clubes votados, é outro caso: não teve edição com vaga esportiva.
   - OK Grand Challenge, observação nova, inteira: "OK Grand Challenge Soccer Cup (2002) / copa da OK Zimbabwe, rede de supermercados (patrocínio, o único nome conhecido) / 4 clubes em 2002 e os 8 primeiros da liga de 2002 em 2003 (RSSSF: 'first edition with 8 participants (top-8 league 2002) instead of 4') / 2002 e 2003 / a RSSSF a lista à parte da OK Woza Bhora Cup (linha própria), que ela chama de 'inaugural edition' em 2004: mesmo patrocinador, sem unificação".
   - OK Woza Bhora Cup, observação nova, inteira: "OK Woza Bhora (2004) / copa da OK Zimbabwe (patrocínio, o único nome conhecido) / em 2004 a 'inaugural edition' (RSSSF), com os 4 clubes mais votados pelo público / em 2005 com todos os clubes da 1ª divisão ('this year all top flight clubs enter') / 2004 e 2005 / sucessora da OK Grand Challenge (linha própria), do mesmo patrocinador, sem unificação: a RSSSF lista as duas à parte".
   Fonte: https://www.rsssf.org/tablesz/zimb04.html

7. MANTER | austral2.csv | Chibuku Cup, BP League Cup, Buddie Challenge Cup, Madison Trophy, BancABC Super Cup (ZIM); Mainstay Cup, FNB Cup (NAM); Castle Cup, Castle Challenge Cup, Chibuku Cup, Carlsberg Cup, BP Top 8 Cup, Airtel Top 8 Cup (MWI) | Conferência e frente (nomes de patrocinador).
   - Todos ficam com o nome. Em todas, a RSSSF só dá nomes de patrocinador, e a observação já diz "o único nome conhecido".
   - Todas têm clubes da 1ª divisão sem convidados, ou são copas abertas.
   - Seguem fora, sem linha, as copas do Zimbábue sem formato conhecido ou de exibição (Rothmans Shield, Natbrew Cup, BAT Rose Bowl, Nyore Nyore Shield, Cosmos Challenge Cup, Bob Super Cup, BAT Cup), as comemorativas (Africa Day Cup, Heroes Cup, Livingstone Memorial Trophy) e as Charity Shields NetOne, CG Msipa e ZNA.
   Fonte: https://www.rsssf.org/tablesz/zimbcuphist.html

8. CORRIGE | austral2.csv | Manicaland Province Division Two e Mashonaland East Province Division Two | Frente (fora das páginas consultadas).
   - A página de 2025 tem a "Manicaland Province Division 2B". A de 2008 lista clubes da "Division 2" de Manicaland e da "Division 3" de Mashonaland East.
   - Manicaland, na observação, trocar "/ não aparece nas páginas da RSSSF consultadas: a confirmar na RSSSF /" por "/ Manicaland Province Division 2B na RSSSF de 2025 e clubes da 'Division 2' da província em 2008 (zimb08) /".
   - Mashonaland East, na observação, trocar "/ em 2004 a RSSSF cita a Eastern Region Chitungwiza Division Two (3º nível) / a confirmar na RSSSF /" por "/ em 2004 a RSSSF cita a Eastern Region Chitungwiza Division Two (3º nível) e em 2008 clubes da 'Division 3' da província (zimb08) / o nome Division Two da província não aparece nas páginas da RSSSF /".
   - A Zimbabwe Division Three fica como está: não há fonte de um 5º nível.
   Fonte: https://www.rsssf.org/tablesz/zimb08.html

9. MANTER | austral2.csv | Bodle Cup e Metcalfe Cup | Frente (seleções).
   - São jogos entre seleções de províncias (Matabeleland x Mashonaland) e das duas maiores cidades. Entram com tipo selecoes, como as equipes de cidades das RSS (AFC, bloco 2).
   - A Lawley Cup segue fora: tinha a seleção de Beira, em Moçambique.
   Fonte: https://www.rsssf.org/tablesz/zimbcuphist.html

##### Namíbia

10. MANTER | austral2.csv | North League e Far North Football Association League | Conferência (uf NOR e FNO).
    - As duas juntam várias regiões de hoje (Outjo e Otjiwarongo; Tsumeb, Grootfontein e Rundu). Ficam com o código criado, já registrado em subdivisoes.csv, como a ZAM MID, a Northern NSW e a Iraq Central FA.
    - Ficam estaduais, porque a RSSSF as dá como ligas de uma área ("Far North FA League", "North").
    Fonte: https://www.rsssf.org/tablesn/nami89.html

11. MANTER | austral2.csv | Central Football Association League | Frente (a Central Football League de 1985 a 1989).
    - A RSSSF não diz qual das duas era a liga reconhecida. Ela diz só que 8 clubes "founding the NNSL, apparently the first nationwide league".
    - Em 1989 a Central League tinha outros clubes (African Blizzards, SWAPOL, Celtic), e os grandes de Windhoek estavam na NNSL. As duas disputaram a Mainstay Cup de 1985.
    - Os anos de 1985 a 1989 já estão na linha. Não pedem linha nova nem mudança.
    - A liga do Sul (3 clubes na Mainstay Cup de 1985) segue sem linha: não há edições nem período.
    Fonte: https://www.rsssf.org/tablesn/nami85.html

12. MANTER | austral2.csv | NFA Cup e Namibia Super Cup | Frente.
    - A Debmarine Namibia Cup é a NFA Cup com patrocínio (2017, 2018): uma linha só.
    - A Super Cup só tem a edição de 2014 na RSSSF. Fica: era o campeão da liga contra o da copa.
    Fonte: https://www.rsssf.org/tablesn/namicuphist.html

13. NOVA | austral2.csv | Sam Nujoma Cup | Frente (copas fora).
    - A RSSSF diz, em 2004, "competition for all 16 premier league teams" e, em 2005, "league cup style competition". Tem o nome do 1º presidente, sem ligação com uma data: é como a Presidential Cup do Malawi.
    - Entra pelo critério da Royals Cup (só clubes da 1ª divisão, sem convidados).
    - `NAM;nacional;;Sam Nujoma Cup;;copa;2004;2005;extinto;New Era Sam Nujoma Cup (New Era é um jornal, patrocínio) / com o nome do 1º presidente da Namíbia / copa com os 16 clubes da Premier League (RSSSF 2004: 'competition for all 16 premier league teams', 2005: 'league cup style competition') / 2004 e 2005 / organizador não citado na RSSSF / entra por ter só os clubes da 1ª divisão, sem convidados;https://www.rsssf.org/tablesn/nami05.html`
    Fonte: https://www.rsssf.org/tablesn/nami04.html

14. MANTER (fora) | austral2.csv | (sem linha) NPL Cup, MTC Christmas Cup, Windhoek Lager Christmas Cup, Metropolitan Champion of Champions Cup e as outras copas da frente | Frente.
    - A NPL Cup é "pre-season league cup" (RSSSF 2013), jogada em Windhoek em setembro. Pré-temporada sai.
    - A MTC Christmas Cup (2001 a 2004, "for 16 top level clubs") e a Windhoek Lager Christmas Cup (2000) são torneios de Natal. Saem como a Coupe de Noël (bloco 1): torneio festivo é comemorativo.
    - A Metropolitan Champion of Champions Cup (1986 a 1999, "aka Metropolitan Life Super Champ of Champs Cup") não tem formato nem organizador na RSSSF.
    - Seguem fora a Castle Classic Cup, a Windhoek Lager Cup, a JPS Cup, a Novel Ford Cup e a Metropolis Life Cup (sem formato), a Hansa Pilsener Cup (abaixo do topo), a Tückmantel e a Witbooi Cup (uma edição cada) e a Namibian Newspaper Cup (seleções de base).
    Fonte: https://www.rsssf.org/tablesn/namicuphist.html

15. MANTER | austral2.csv | Namibia First Division | Frente (início).
    - Fica 1990: o play-off de 1990/91 foi "contested between 9 top level clubs and 9 second level clubs". Já havia um 2º nível.
    - A data de 2006 da Wikipédia en é a dos streams. A observação já diz isso.
    - As Second Divisions regionais seguem sem início.
    Fonte: https://www.rsssf.org/tablesn/nami90.html

##### Malawi

16. MANTER | austral2.csv | Southern Region Football League, Central Region Football League e Northern Region Football League | Frente (uma linha só por região).
    - A RSSSF de 2004 escreve "Northern Region FL (formerly Mzuzu and District FL)" e "Southern Region FL (formerly Blantyre and District FL)". A troca de nome está na fonte, e a linha única fica.
    - O caso da Central Region é o mesmo, sem a nota. Fica pela continuidade.
    Fonte: https://www.rsssf.org/tablesm/malaw04.html

17. MANTER | austral2.csv | Kamuzu Cup | Frente (seleções até 1973, clubes desde 1974).
    - A RSSSF dá uma lista só ("Governors Trophy/Kamuzu Cup"), com a nota "Since 1974 the cup is played by club teams". Pelo precedente da AFC (a fonte não separa), fica numa linha.
    - O tipo copa fica pela fase de clubes. A observação já dá as duas fases.
    Fonte: https://www.rsssf.org/tablesm/malawcuphist.html

18. NOVA | austral2.csv | FISD Challenge Cup | Frente (copas fora).
    - A RSSSF a lista de 2016 a 2019. Em 2018 só com clubes da Super League ("only top level clubs"). Em 2019 teve fase preliminar com clubes das ligas regionais, e os da Super League entraram na 1ª fase.
    - Entra pelo critério da Carlsberg Cup e da Royals Cup.
    - `MWI;nacional;;FISD Challenge Cup;;copa;2016;2019;extinto;copa de patrocinador (FISD, a mesma sigla do clube FISD Wizards), o único nome conhecido / em 2018 só com os clubes da Super League ('only top level clubs') e em 2019 com fase preliminar para clubes das ligas regionais / 2016 a 2019 / organizador não citado na RSSSF / entra por ter os clubes da 1ª divisão, sem convidados;https://www.rsssf.org/tablesm/malaw2019.html`
    Fonte: https://www.rsssf.org/tablesm/malaw2018.html

19. NOVA | austral2.csv | Embassy Kings Cup | Frente (BAT Life Kings e Embassy Kings Cup).
    - A lista da RSSSF põe a edição de 2002 na "BAT Life Kings Cup", e a página de 2001/02 a chama de "Embassy Kings Cup 2002". É a mesma copa, com as duas marcas de cigarro da BAT.
    - Em 2002/03 foi "between 1st division teams".
    - A RSSSF chama a Embassy Kings Cup de "successor of BAT Sportsman Trophy and Life Kings Cup". O BAT Sportsman Trophy (1984 a 1995) não tem formato e segue fora.
    - `MWI;nacional;;Embassy Kings Cup;;copa;1999;2003;extinto;BAT Life Kings Cup (1999 a 2001) e Embassy Kings Cup (2002 e 2003) / Life e Embassy são marcas de cigarro da BAT (patrocínio), os únicos nomes conhecidos / a RSSSF põe a edição de 2002 como Life Kings na lista e como Embassy Kings Cup na página de 2001/02 / em 2002/03 entre os clubes da 1ª divisão ('between 1st division teams') / sucessora do BAT Sportsman Trophy (1984 a 1995, sem formato conhecido, fora), sem unificação / organizador não citado na RSSSF;https://www.rsssf.org/tablesm/malawcuphist.html`
    Fonte: https://www.rsssf.org/tablesm/malaw03.html

20. MANTER (fora) e CORRIGE | austral2.csv | (sem linha) Challenge 555 Cup, Chombe Tea Cup, BAT Trophy, BAT Sportsman Trophy, Tutulane Charity Cup e as copas coloniais; Castle Challenge Cup | Frente.
    - Seguem fora, sem formato nem organizador: a Challenge 555 Cup (1984 a 1997), a Chombe Tea Cup (1997 a 1999), o BAT Trophy (1969/70 a 1975/76) e o BAT Sportsman Trophy.
    - Seguem fora a Tutulane Charity Cup (2007, beneficente, edição única), a Oury, a Trataris e a Bruss Cup (contra clubes de Moçambique e da Rodésia, com seleções), a FAM Rough Diamonds (seleções regionais e o sub-20) e as copas de cidade da era colonial (Likuni, Kings, Abraham Shield, UTC Cup).
    - A Stanhope Cup e o Franklin Trophy da NFA ficam só na observação da Royle Cup.
    - Castle Challenge Cup, na observação, trocar "/ sem edição conhecida depois de 2023 (a confirmar na RSSSF)" por "/ sem edição depois de 2023: as páginas da RSSSF de 2024 e 2025 não a trazem".
    Fonte: https://www.rsssf.org/tablesm/malawcuphist.html

21. MANTER e CORRIGE | austral2.csv | FAM Charity Shield | Frente (formato).
    - Não é jogo de convite. A vaga vem da temporada anterior: 4 clubes em 2018 e 2019 (semifinais e final) e jogo único desde 2023, sempre com o campeão da Super League do ano anterior (Bullets em 2023 e 2024, Silver Strikers em 2025, Mighty Wanderers em 2026).
    - Na observação, trocar "/ formato a confirmar na RSSSF (campeões da liga e da copa)" por "/ jogo de abertura da temporada com o campeão da Super League do ano anterior: 4 clubes em 2018 e 2019 (semifinais e final) e jogo único desde 2023 (RSSSF)".
    Fonte: https://www.rsssf.org/tablesm/malaw2025.html

22. CORRIGE | austral2.csv | Charity Shield (MWI) | Conferência (2004 com todos os clubes).
    - Nenhuma das duas edições foi uma supercopa. Em 2004 foi um mata-mata com todos os clubes da Super League, em maio, no meio da liga ("between all Super League clubs"). Em 2006 foi um torneio dos 4 primeiros da liga de 2005/06.
    - Fica como copa, como as copas dos primeiros da liga (Top 8).
    - Campo tipo: `copa`.
    - Observação nova, inteira: "copa beneficente da Super League, sem o formato de supercopa: em 2004 em mata-mata com todos os clubes da Super League, em maio, no meio da liga (RSSSF: 'between all Super League clubs'), e em 2006 entre os 4 primeiros da liga 2005/06 / sem edição em 2005 / antes da FAM Charity Shield de 2016 (linha própria), sem unificação: a RSSSF lista as duas à parte".
    Fonte: https://www.rsssf.org/tablesm/malaw04.html

23. MANTER (sem linha) | austral2.csv | Regional Football League Division One | Frente (ligas distritais).
    - Não há fonte de que as ligas distritais sejam o 5º nível em toda parte. Ficam sem linha, citadas na observação.
    Fonte: https://www.rsssf.org/tablesm/malaw08.html

##### Lesoto

24. CORRIGE | austral2.csv | Lesotho Independence Cup | Conferência (1999 no pacote les-1).
    - A RSSSF de 1999 traz "Independence Cup [Oct 1999] (Championship Playoff)", um grupo dos 4 primeiros. O pacote les-1 a conta como a fase final da edição de 1999 (decisão do Guilherme de 23/12/2026).
    - Não vira parte: só essa edição conta para a liga.
    - Fica como copa, ao contrário do Independence Trophy do Zimbábue (decisão 1). A RSSSF a chama de "Independence Cup [aka Top 4]", e ela é a copa dos 4 primeiros da LeFA.
    - A lista da RSSSF (atualizada em julho de 2026) para em 2019, e as páginas de 2021/22 a 2025/26 não a trazem.
    - Na observação, trocar "/ sem edição conhecida depois de 2019 (a confirmar na RSSSF)" por "/ em 1999 a edição de outubro, um grupo dos 4 primeiros, foi o 'Championship Playoff' da liga (RSSSF): o pacote les-1 a conta como a fase final da edição de 1999 (decisão do Guilherme de 23/12/2026), sem parte_de, porque só essa edição conta para a liga / sem edição depois de 2019: a lista da RSSSF para em 2019 e as páginas de 2021/22 a 2025/26 não a trazem".
    Fonte: https://www.rsssf.org/tablesl/leso99.html

25. CORRIGE | austral2.csv | Lesotho Top 8 Cup | Frente (fim).
    - As páginas da RSSSF de 2021/22 a 2025/26 só trazem a A-Division Top 8.
    - Na observação, trocar "/ sem edição conhecida depois de 2020 (a confirmar na RSSSF)" por "/ sem edição depois de 2020: as páginas da RSSSF de 2021/22 a 2025/26 não a trazem".
    Fonte: https://www.rsssf.org/tablesl/leso2025.html

26. MANTER | austral2.csv | Sturrock Cup | Frente (1976 a 1984).
    - A Wikipédia en (artigo Lesotho Independence Cup) põe as edições de 1963 e de 1976 a 1984 sob o título "Sturrock Cup", antes da "Independence Cup (Top 4)". A RSSSF as dá sem título, logo depois da Stuart Cup, que é de escolas.
    - A linha fica com 1932 a 1984.
    Fonte: https://en.wikipedia.org/wiki/Lesotho_Independence_Cup

27. MANTER (sem linha) | austral2.csv | (LCS Cup, Top-4 Cup de 2001 e 2003, Buddie Top 4, Vodacom Soccer Spectacular, Smirnoff Super League Cup, Four Rivers Trading Trophy, Aspro Cup) | Frente.
    - A LCS Cup não está na RSSSF nem na Wikipédia. LCS é um clube.
    - Os Top-4 de 2001 e 2003 e o Buddie Top 4 de 2009 e 2010 não estão na lista de copas da RSSSF ("2001-04 not played"). Ficam fora.
    - Os outros são torneios de patrocinador sem formato. Ficam fora.
    Fonte: https://www.rsssf.org/tablesl/lesocuphist.html

28. MANTER | austral2.csv | Lesotho District Leagues, Lesotho A Division e Lesotho B Division | Frente.
    - As ligas distritais ficam numa linha regional: não há fonte dos 10 distritos, como as ligas provinciais do Irã.
    - A A Division e a B Division seguem sem início (existiam em 1988 e em 2005/06).
    Fonte: https://www.rsssf.org/tablesl/leso2020.html

Resumo: 28 decisões. 1 SAI (o Independence Trophy do Zimbábue, comemorativo). 3 NOVA (Sam Nujoma Cup da Namíbia, FISD Challenge Cup e Embassy Kings Cup do Malawi). 9 decisões com CORRIGE, em 12 linhas (observação; na Charity Shield do Malawi, também o tipo). Nenhuma ABERTA.

# Frente: Ruanda, Burundi e Sudão do Sul (grandes-lagos.csv)

#### CAF, bloco 3: decisões das dúvidas da frente Ruanda, Burundi e Sudão do Sul (grandes-lagos.csv) (30/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". As ligas de cidade do Sudão do Sul seguem com o código do estado (EC, NU).

A dúvida da conferência sobre o Championnat de Bujumbura é a mesma da frente (período): as duas estão na decisão 5. A das ligas de cidade do Sudão do Sul como fase classificatória está na decisão 13.

Conferi os outros brutos do bloco 3, o caf.csv, os dos blocos 1 e 2 da CAF, o afc.csv e o conmebol-mundo.csv. Não há repetida. O Championnat de l'Est (ang-cod.csv, pais CAF) é a era belga de Usumbura, antes de 1960, e não cruza com as linhas do Burundi. As Sudan Local Leagues (egy-sdn.csv) citam as ligas do sul só até 2011, e as linhas do Sudão do Sul começam em 2011.

Usei as páginas da RSSSF guardadas nos pacotes (data/coleta/rwa-1/rsssf, bdi-1/rsssf e ssd-1/rsssf), que são as mesmas do site, e mais três páginas abertas na web (burucuphist, rwan2019, en.wikipedia Rwanda Premier League).

Duas linhas têm slug: Rwanda Premier League (rwa-1) e Burundi Ligue A (bdi-1). Nas duas, só a observação muda; o nome fica. A South Sudan Premier League (ssd-1) não muda. Nenhuma linha vira PARTE. Os nomes que mudam (decisões 5 e 14 a 22) não têm slug nem são pai de parte, mas o id de cada uma muda.

##### Ruanda

1. CORRIGE | grandes-lagos.csv | Championnat du Ruanda | Frente (nome e se entra).
   - Entra, com o nome que já tem, como o Championnat du Togo (1934-1960): a RSSSF não dá nome oficial.
   - A RSSSF dá "National Championship 1945" (em duas zonas) e diz que a ASAR, fundada em 1947/48, "organised its first ever championship in 1948".
   - Fica separada da Rwanda Premier League. A RSSSF põe as duas na mesma lista, mas o organizador mudou (a ASAR na colônia, a FERWAFA desde 1972). Precedente: o Championnat du Togo.
   - Observação nova inteira: "nome descritivo: a RSSSF diz 'National Championship' em 1945 (zonas Norte e Sul) e, desde 1948, dá o campeonato da ASAR (Association Sportive au Ruanda, fundada em 1947/48, 'organised its first ever championship in 1948'), sem nome oficial / campeonato da era colonial belga no Ruanda (então parte do Ruanda-Urundi) / a lista da RSSSF tem as temporadas 1945, 1948, 1948/49, 1949/50, 1950-55, 1956, 1957-58 e 1959, todas com campeão desconhecido / a ASAR tinha 120 times em 1952 / antecessora da Rwanda Premier League sem unificação: a RSSSF põe as duas na mesma lista, mas o organizador mudou (a FERWAFA é de 1972), como no Championnat du Togo (1934-1960) / o pacote rwa-1 não a conta".
   Fonte: https://www.rsssf.org/tablesr/rwan48.html

2. MANTER e CORRIGE | grandes-lagos.csv | Rwanda Premier League | Frente (início 1960).
   - O início 1960 fica: a lista da RSSSF tem a linha "1960-68 unknown" logo depois das temporadas coloniais.
   - A Wikipédia en dá "Founded 1968" na infobox e "The league was formed in 1975" no texto. A RSSSF já cita a Première Division em 1970 ("Mukura Victory Sports promoted to Première Division"). O pacote começa em 1969, o 1º campeão conhecido.
   - Na observação, trocar "/ a RSSSF lista as temporadas de 1960 a 1968 com campeão desconhecido e o 1968 como Tournoi National (status unclear) /" por "/ início em 1960 pela lista da RSSSF, que tem as temporadas de 1960 a 1968 com campeão desconhecido e o 1968 como Tournoi National (status unclear) / a Wikipédia en dá fundação em 1968 (infobox) e 'formed in 1975' (texto) / a RSSSF já cita a Première Division em 1970 / o corte com a linha colonial segue a lista da RSSSF (a independência foi em 1962) /".
   - A linha tem o slug rwa-1: o nome fica.
   Fonte: https://www.rsssf.org/tablesr/rwanchamp.html

3. MANTER (fora) | grandes-lagos.csv | (sem linha) Heroes Cup | Frente.
   - Fica fora. A RSSSF diz "first ever edition; between top-4 of 2016/17 Premier League" (2018) e "second ever edition; between top-4 of 2017/18 Azam Premier League" (2019): um mini-torneio de 4 clubes no Dia dos Heróis (1º de fevereiro), em liga de 3 rodadas.
   - É torneio comemorativo, como a Ghana Independence Cup de 1958 (bloco 2). A vaga por posição não basta: a FUFA Super 8 também tinha vaga por posição e saiu (pré-temporada).
   Fonte: https://www.rsssf.org/tablesr/rwan2019.html

4. CORRIGE | grandes-lagos.csv | Championnat National de 2ème Division | Frente (início 2003).
   - inicio: 2003 passa a 2000. A RSSSF tem a "Second Division 2000" (Les Citadins campeão, Zebra FC vice, os dois promovidos).
   - Na observação, trocar "/ a 1ª temporada na RSSSF é a 2003 (a confirmar se havia antes) /" por "/ a 1ª temporada na RSSSF é a Second Division 2000 (2 promovidos) / a RSSSF já cita acesso à Première Division em 1970, sem dados da divisão de baixo: início antes de 2000 a confirmar /".
   Fonte: https://www.rsssf.org/tablesr/rwan00.html

##### Burundi

5. MANTER sem parte e CORRIGE | grandes-lagos.csv | Championnat de Bujumbura | Conferência (parte de confiança baixa) e frente (período).
   - Fica sem parte_de. Só parte dos anos conta como título nacional: o pacote bdi-1 conta 2001 e 2004 como a liga de Bujumbura, e de 2005 a 2007 a liga só classificava. Precedentes: a Dhaka First Division League e a Brunei Premier League (AFC, bloco 3) e a Lesotho Independence Cup (parte só num ano).
   - A RSSSF mostra que em 2003 o 1º nível também era só de Bujumbura: "there are 12 clubs at the first level, based in Bujumbura (Championnat à l'Association de Football de Bujumbura)". O pacote conta 2003 sem campeão.
   - nome: "Championnat de Bujumbura" passa a "Championnat de la Fédération de Football de Bujumbura", o título da RSSSF em 2004, 2005 e 2006. O id muda de bdi-bm-championnat-de-bujumbura para bdi-bm-championnat-de-la-federation-de-football-de-bujumbura. A linha não tem slug nem é pai de parte.
   - Início 2001 e fim 2007 ficam. Em 2007 a RSSSF dá o "Bujumbura Group" da Amstel Ligue. Desde 2008 a Ligue A é nacional, com 16 clubes, 8 deles de fora de Bujumbura.
   - Observação nova inteira: "Championnat de Bujumbura / Championnat à l'Association de Football de Bujumbura (2003) / Championnat de l'Association de Football de Bujumbura (2004) / Amstel League (2005 e 2006, patrocinador) / Ligue A de Bujumbura / liga de Bujumbura e arredores / foi o 1º nível nacional em 2001 ('League apparently restricted to (environs of) Bujumbura'), em 2003 (os 12 clubes do 1º nível eram de Bujumbura) e em 2004 ('presumably identical to national championship'): o pacote bdi-1 conta 2001 e 2004 como campeonato nacional, e 2003 sem campeão / de 2005 a 2007 classificava para a fase nacional do título (top-4 em 2005, campeão e vice em 2006, grupo Bujumbura da Amstel Ligue em 2007) / sem parte_de, porque só parte dos anos conta como título nacional (como a Dhaka First Division League) / de 1963 a 2000 todos os campeões nacionais são de Bujumbura, e a RSSSF não diz se o campeonato era a liga da cidade: início antes de 2001 a confirmar / fim em 2007: desde 2008 a Ligue A é nacional, com clubes do interior".
   Fonte: https://www.rsssf.org/tablesb/buru03.html

6. CORRIGE | grandes-lagos.csv | Burundi Ligue A | Consequência da decisão 5.
   - Na observação, trocar "Primus Ligue (patrocinador)" por "Primus Ligue e Amstel Ligue (2007 e 2008) (patrocinadores)".
   - Na observação, trocar "de 2005 a 2007 o título saiu de uma fase nacional entre os da liga de Bujumbura e os das províncias, e em 2001 e 2004 a liga de Bujumbura valeu como campeonato (linhas próprias)" por "de 2005 a 2007 o título saiu de uma fase nacional entre os da liga de Bujumbura e os das províncias (linhas Championnat de la Fédération de Football de Bujumbura e Championnat National pour équipes de l'Intérieur, sem parte_de) / em 2001 e 2004 a liga de Bujumbura valeu como campeonato (o pacote a conta), e em 2003 o 1º nível também era só de clubes de Bujumbura (RSSSF) / de 1963 a 2000 todos os campeões são de Bujumbura, sem dado sobre clubes das províncias / nacional com clubes do interior desde 2008 (Amstel Ligue, 16 clubes)".
   - A linha tem o slug bdi-1: o nome fica.
   Fonte: https://www.rsssf.org/tablesb/buru08.html

7. CORRIGE | grandes-lagos.csv | Championnat National pour équipes de l'Intérieur | Frente (período).
   - Início 2001 e fim 2007 ficam.
   - Na observação, trocar "/ fim a confirmar" por "/ na RSSSF em 2001, 2003 ('interior' national championship com 16 clubes), 2006 (campeão e vice na fase nacional) e 2007 (grupo Interieur da Amstel Ligue) / fim em 2007: desde 2008 os clubes do interior jogam a Ligue A e a Ligue B Intérieur".
   Fonte: https://www.rsssf.org/tablesb/buru07.html

8. CORRIGE | grandes-lagos.csv | Ligue B | Frente (início 2010).
   - inicio: 2010 passa a 2003. A RSSSF de 2003 tem o "Championnat National de 2ème Division (Ligue B)", com 12 clubes de Bujumbura.
   - Na observação, trocar "/ a 1ª temporada na RSSSF é a 2010" por "/ 1ª temporada na RSSSF em 2003 ('Championnat National de 2ème Division (Ligue B)', 12 clubes de Bujumbura), depois em 2005 (Ligue B da liga de Bujumbura, 8 clubes) e em 2008 (Ligue B Bujumbura e Ligue B Intérieur) / em 2001 já havia a Third Division A como 3º nível, sem dados do 2º".
   Fonte: https://www.rsssf.org/tablesb/buru03.html

9. MANTER e CORRIGE | grandes-lagos.csv | Troisième Division | Frente (linha regional única).
   - Fica uma linha regional só. Nenhuma fonte dá a lista das ligas provinciais e distritais.
   - Na observação, trocar "/ em 2001 havia a Third Division B como 4º nível" por "/ Third Division A (3º nível) de 2001 a 2003, com a Third Division B como 4º nível em 2001".
   Fonte: https://www.rsssf.org/tablesb/buru03.html

10. CORRIGE | grandes-lagos.csv | Quatrième Division de Bujumbura | Frente (período).
    - Fica (4º nível da pirâmide, só em Bujumbura, como as divisões de baixo de Brazzaville no bloco 2).
    - fim: 2012 passa a 2014. A RSSSF de 2014 tem a "4e Division" com 42 clubes em 4 grupos e 2 promovidos à 3e Division.
    - Na observação, trocar "/ período a confirmar (na RSSSF em 2001, 2010 e 2012)" por "/ na RSSSF em 2001, 2010, 2011, 2012 e 2014 (42 clubes em 4 grupos, 2 promovidos à 3e Division) / fim na última temporada vista na RSSSF, a confirmar se seguiu".
    Fonte: https://www.rsssf.org/tablesb/buru2014.html

11. MANTER separadas e CORRIGE | grandes-lagos.csv | Coupe du Burundi e Coupe du Président de la République | Frente (uma linha só ou duas).
    - Ficam duas linhas. A RSSSF diz "since 2011, the Coupe du Président de la République is the main cup tournament", ou seja, outra copa que passou a ser a principal. As duas coexistiram: a RSSSF tem a Coupe du Président de la République de 2005 e a Coupe du Burundi de 2007 (Zèbre e Musongati de Gitega nas quartas). A Wikipédia fr junta as duas sem dar fonte nem história.
    - Na observação da Coupe du Burundi, acrescentar no fim: " / a RSSSF tem jogos da Coupe du Burundi em 2007 (com clubes de Gitega) e uma Coupe du Président de la République em 2005: as duas coexistiram, por isso ficam em linhas separadas".
    - Na observação da Coupe du Président de la République, acrescentar no fim: " / a RSSSF tem uma Coupe du Président de la République em 2005 e a Coupe du Président Domitien Ndayizeye em 2004 (2 edições, a 1ª com o nome de Coupe de l'Unité), fora da lista de copas: a confirmar se são edições desta copa".
    Fonte: https://www.rsssf.org/tablesb/burucuphist.html

12. MANTER (fora) | grandes-lagos.csv | (sem linha) Coupe de l'Unité | Frente.
    - Fica fora. As edições de 2017, 2020 e 2021 são do Dia da Unidade (comemorativo), e a RSSSF não diz quem organizava nem como os clubes entravam.
    - A Coupe de l'Unité de 2004 teve uma seleção de cadetes ("Séléction des Cadets de la Zone Buyenzi") na final: convidado, não clube por classificação.
    Fonte: https://www.rsssf.org/tablesb/buru04.html

##### Sudão do Sul

13. MANTER sem parte | grandes-lagos.csv | as ligas locais do Sudão do Sul (decisões 14 a 28) | Conferência (fase classificatória do nacional).
    - Ficam sem parte_de, pelo precedente dos regionais do Mali: o título é da cidade, e o título nacional sai de outra fase (até 2024) ou de outra liga (desde 2025).
    - Ficam com divisao 3: desde 2026 o campeão vai à South Sudan National League, o 2º nível.
    Fonte: https://www.rsssf.org/tablesz/zsoed2026.html

Decisões 14 a 22 (frente, nomes "a confirmar"): as ligas são das associações de futebol locais, de cidade, e não do estado. A RSSSF dá os campeões pelo estado (regchamp), mas desde 2018 dá as ligas pela cidade: Juba League, Torit League, Wau League, Rumbek (RLFA) League, Bentiu (BLFA) League, Bor (BoLFA) League, Yambio (YLFA) League, Yei (YLFA) League ("Rumbek local league", "Yambio local league title"). A fase nacional de 2023 tinha 13 campeões regionais, um por cidade: Aweil, Bentiu, Bor, Malakal, Melut, Nasir, Raja, Renk, Rumbek, Torit, Wau, Yambio e Yei, mais Abyei. Vários estados têm mais de uma associação local: Lakes tem Rumbek, Yirol e Cueibet; Upper Nile tem Malakal, Melut, Renk e Nasir. Por isso cada linha "de estado" passa a ter o nome da cidade, com escopo local e o mesmo uf. Nenhuma tem slug ou é pai de parte; o id de cada uma muda.

14. CORRIGE | grandes-lagos.csv | Northern Bahr el Ghazal State League | Frente (nome).
    - nome: "Aweil League". escopo: estadual passa a local. uf BN fica.
    - Observação nova inteira: "Northern Bahr el Ghazal State League / Northern Bahr-el-Ghazal First Level (2011) e First Division (2013) na RSSSF / liga da associação de futebol local de Aweil / a RSSSF lista os campeões pelo estado (regchamp), todos de Aweil, e o estado tem outras associações locais com copa própria (Aweil East, Nyamlell) / o campeão ia à fase nacional do título até 2024 (nível 1 de fato) e desde 2026 vai à South Sudan National League (hoje 3º nível) / campeões na RSSSF em 2011 e de 2017 a 2019, e na fase nacional em 2023, 2024 e 2026 / nome pela cidade dos campeões, a confirmar / sem parte_de: o título é da cidade, como os regionais do Mali / último nível listado no Sudão do Sul".
    Fonte: https://www.rsssf.org/tablesz/zsoed2023.html

15. CORRIGE | grandes-lagos.csv | Warrap State League | Frente (nome).
    - nome: "Kuajok League". escopo: estadual passa a local. uf WR fica.
    - Observação nova inteira: "Warrap State League / Warrap na RSSSF (2012) / liga da associação de futebol local de Kuajok / a RSSSF lista os campeões pelo estado (regchamp), todos de Kuajok, e o estado tem outra associação com copa própria (Tonj) / o campeão ia à fase nacional do título até 2024 e desde 2026 vai à South Sudan National League (hoje 3º nível) / campeões na RSSSF de 2012 a 2019, e na fase nacional em 2024 e 2026 / nome pela cidade dos campeões, a confirmar / sem parte_de: o título é da cidade".
    Fonte: https://www.rsssf.org/tablesz/zsoed2026.html

16. CORRIGE | grandes-lagos.csv | Western Bahr el Ghazal State League | Frente (nome).
    - nome: "Wau League". escopo: estadual passa a local. uf BW fica.
    - Observação nova inteira: "Western Bahr el Ghazal State League / Wau League (2018) e Wau (WLFA) League (2023/24) na RSSSF / liga da associação de futebol local de Wau / em 2011 a RSSSF dá uma liga de Greater Bahr-el-Ghazal (10 clubes, campeão de Wau) / o campeão ia à fase nacional do título até 2024 e desde 2026 vai à South Sudan National League (hoje 3º nível) / campeões na RSSSF em 2011, 2013 e de 2017 a 2019, e na fase nacional em 2023, 2024 e 2026 / o estado tem outra liga local, a de Raja (linha própria) / sem parte_de: o título é da cidade".
    Fonte: https://www.rsssf.org/tablesz/zsoed2024.html

17. CORRIGE | grandes-lagos.csv | Lakes State League | Frente (nome).
    - nome: "Rumbek League". escopo: estadual passa a local. uf LK fica.
    - Observação nova inteira: "Lakes State League / Rumbek League e RLFA Division One (2022/23) e Rumbek (RLFA) League (2023/24) na RSSSF / liga da associação de futebol local de Rumbek / o estado tem outras associações com copa própria (Yirol, Cueibet) / o campeão ia à fase nacional do título até 2024 e desde 2026 vai à South Sudan National League (hoje 3º nível) / campeões na RSSSF de 2017 a 2019, e na fase nacional em 2023, 2024 e 2026 / sem parte_de: o título é da cidade".
    Fonte: https://www.rsssf.org/tablesz/zsoed2024.html

18. CORRIGE | grandes-lagos.csv | Abyei Area League | Frente (nome).
    - nome: "Abyei League". escopo: estadual passa a local. uf ABY fica.
    - Observação nova inteira: "Abyei Area League / liga da associação de futebol local de Abyei, na Área Administrativa de Abyei, disputada com o Sudão (clubes com país SSD no projeto) / o campeão ia à fase nacional do título até 2024 e desde 2026 vai à South Sudan National League (hoje 3º nível) / campeões na RSSSF em 2017 e 2019, e na fase nacional em 2023 e 2026 (em 2024 a liga não mandou o campeão) / sem parte_de: o título é da área".
    Fonte: https://www.rsssf.org/tablesz/zsoed2026.html

19. CORRIGE | grandes-lagos.csv | Eastern Equatoria State League | Frente (nome e início).
    - nome: "Torit League". escopo: estadual passa a local. uf EE fica.
    - inicio: 2018 passa a 2012. A RSSSF de 2012 tem jogos dos clubes de Torit na seção Eastern Equatoria (Imatong, Torit United).
    - Observação nova inteira: "Eastern Equatoria State League / Eastern Equatoria (2012 e 2013) e Torit League (2018 e 2021) na RSSSF / liga da associação de futebol local de Torit / o estado tem outras associações com copa própria (Nimule, Kapoeta) / o campeão ia à fase nacional do título até 2024 e desde 2026 vai à South Sudan National League (hoje 3º nível) / campeões na RSSSF em 2018 e 2019, e na fase nacional em 2023, 2024 e 2026 / em 2012 e 2013 só jogos soltos (em 2013 'unclear whether for championship or cup tournament'): início a confirmar / sem parte_de: o título é da cidade".
    Fonte: https://www.rsssf.org/tablesz/zsoed2012.html

20. CORRIGE | grandes-lagos.csv | Western Equatoria State League | Frente (nome e início).
    - nome: "Yambio League". escopo: estadual passa a local. uf EW fica.
    - inicio: 2017 passa a 2012. A RSSSF de 2012 tem a seção Western Equatoria ("Participants include: Villa FC (Yambio), Nile FC").
    - Observação nova inteira: "Western Equatoria State League / Western Equatoria (2012), Yambio League (2021) e Yambio (YLFA) League (2023/24) na RSSSF / liga da associação de futebol local de Yambio, com 1ª, 2ª e 3ª divisões em 2021 (só a 1ª entra) / o estado tem outras associações com copa própria (Maridi, Mundri) / o campeão ia à fase nacional do título até 2024 e desde 2026 vai à South Sudan National League (hoje 3º nível) / campeões na RSSSF de 2017 a 2019, e na fase nacional em 2023, 2024 e 2026 / sem parte_de: o título é da cidade".
    Fonte: https://www.rsssf.org/tablesz/zsoed2024.html

21. CORRIGE | grandes-lagos.csv | Jonglei State League | Frente (nome).
    - nome: "Bor League". escopo: estadual passa a local. uf JG fica.
    - Observação nova inteira: "Jonglei State League / Bor (BoLFA) League (Jonglei State) na RSSSF (2022/23 e 2023/24) / liga da associação de futebol local de Bor / o campeão ia à fase nacional do título até 2024 e desde 2026 vai à South Sudan National League (hoje 3º nível) / campeões na RSSSF de 2017 a 2019, e na fase nacional em 2023, 2024 e 2026 / sem parte_de: o título é da cidade".
    Fonte: https://www.rsssf.org/tablesz/zsoed2024.html

22. CORRIGE | grandes-lagos.csv | Unity State League | Frente (nome).
    - nome: "Bentiu League". escopo: estadual passa a local. uf UY fica.
    - Observação nova inteira: "Unity State League / Unity (2013) e Bentiu (BLFA) League (2022/23 e 2023/24) na RSSSF / liga da associação de futebol local de Bentiu / o campeão ia à fase nacional do título até 2024 (em 2013 'qualified for South Sudan main competitions') e desde 2026 vai à South Sudan National League (hoje 3º nível) / campeões na RSSSF em 2013 e 2019, e na fase nacional em 2023 e 2024 / sem parte_de: o título é da cidade".
    Fonte: https://www.rsssf.org/tablesz/zsoed2024.html

23. CORRIGE | grandes-lagos.csv | Juba League | Frente (nome) e início.
    - O nome fica (é o título da RSSSF desde 2018). inicio: 2012 passa a 2011. A RSSSF de 2011 tem a "Central Equatoria First Level" com os clubes de Juba (Atla-Bara, Merikh Juba, El-Nasir, El-Hilal).
    - Observação nova inteira: "Central Equatoria First Level (2011) e First Division (2012 e 2013) na RSSSF / liga da associação de futebol local de Juba (Central Equatoria), com 2ª divisão (fora do corte) / o campeão ia à fase nacional do título até 2024 e desde 2026 vai à South Sudan National League (hoje 3º nível) / campeões na RSSSF em 2012, 2013, 2018 e 2019, e na fase nacional em 2024 e 2026 / antes da independência (2011) as ligas do sul estavam nas Sudan Local Leagues (egy-sdn.csv) / sem parte_de: o título é da cidade".
    Fonte: https://www.rsssf.org/tablesz/zsoed2011.html

24. CORRIGE | grandes-lagos.csv | Yei League e Renk League | Frente (nome).
    - Os nomes ficam (são os da RSSSF).
    - Na observação da Yei League, trocar "/ nome a confirmar" por "/ Yei (YLFA) League na RSSSF (2023/24) / na fase nacional em 2023, 2024 e 2026".
    - Na observação da Renk League, trocar "/ nome a confirmar" por "/ nome como na RSSSF (regchamp) / na fase nacional em 2023, 2024 e 2026".
    Fonte: https://www.rsssf.org/tablesz/zsoed2024.html

25. CORRIGE | grandes-lagos.csv | Malakal League | Frente (nome e fim).
    - O nome fica. O fim ? fica: em 2024 a liga não mandou o campeão, e Malakal não está na National League de 2026.
    - Observação nova inteira: "liga da associação de futebol local de Malakal (Upper Nile) / o campeão ia à fase nacional do título em 2019 e ganhou vaga em 2023 (Althdamount FC, desistiu antes do sorteio) / em 2024 a liga não mandou o campeão / campeão na RSSSF em 2019 / nome como na RSSSF (regchamp) / sem parte_de: o título é da cidade".
    Fonte: https://www.rsssf.org/tablesz/zsoed2023.html

26. CORRIGE | grandes-lagos.csv | Malut League | Frente (nome e fim).
    - O nome fica. fim: ? passa a atual.
    - Observação nova inteira: "Melut League / liga da associação de futebol local de Malut ou Melut (Upper Nile; a RSSSF usa as duas grafias) / o campeão foi à fase nacional do título em 2019, 2023 (Imatong FC) e 2024 (Tahrir FC) e ganhou vaga na South Sudan National League de 2026, hoje 3º nível (Imatong FC, desistiu) / campeão na RSSSF em 2019 / nome como na RSSSF (regchamp) / sem parte_de: o título é da cidade".
    Fonte: https://www.rsssf.org/tablesz/zsoed2024.html

27. NOVA | grandes-lagos.csv | Nasir League | Consequência das decisões 14 a 22. A RSSSF dá o campeão de Nasir na fase nacional de 2023 ("Jikmir FC (Nasir) [did not enter]") e diz em 2024 que "the leagues of Abyei, Malakal, Nasir and Raja did not submit their champions".
    `SSD;local;NU;Nasir League;3;liga;2023;?;intermitente;liga da associação de futebol local de Nasir (Upper Nile) / o campeão ganhou vaga na fase nacional do título de 2023 (Jikmir FC, não entrou) / em 2024 a liga não mandou o campeão, e Nasir não está na South Sudan National League de 2026 / início pela 1ª menção na RSSSF, a confirmar / sem parte_de: o título é da cidade;https://www.rsssf.org/tablesz/zsoed2023.html`
    Fonte: https://www.rsssf.org/tablesz/zsoed2023.html

28. NOVA | grandes-lagos.csv | Raja League | Mesmo motivo da decisão 27. A RSSSF dá o campeão de Raja em 2023 ("Nahla FC (Raja) [did not enter]") e em 2026 (Amal Hora FC, entre os 13 campeões regionais da National League, desistiu).
    `SSD;local;BW;Raja League;3;liga;2023;atual;intermitente;liga da associação de futebol local de Raja (Western Bahr el Ghazal) / o campeão ganhou vaga na fase nacional do título de 2023 (Nahla FC, não entrou) e na South Sudan National League de 2026, hoje 3º nível (Amal Hora FC, desistiu) / em 2024 a liga não mandou o campeão / início pela 1ª menção na RSSSF, a confirmar / sem parte_de: o título é da cidade;https://www.rsssf.org/tablesz/zsoed2026.html`
    Fonte: https://www.rsssf.org/tablesz/zsoed2026.html

29. MANTER | grandes-lagos.csv | South Sudan National League | Frente (uso antigo do nome).
    - Fica a linha de divisão 2, com início em 2026. A RSSSF chama a de 2026 de "first edition; promotion playoff between 13 regional champions": é outra competição. A National League de 2023 e 2024 foi a fase nacional do título e já está na South Sudan Premier League (o pacote ssd-1 a conta).
    Fonte: https://www.rsssf.org/tablesz/zsoed2026.html

30. MANTER (fora) | grandes-lagos.csv | (sem linha) Independence Cup (2011 e 2013), MTN Cup (2015) e Governor's Cup de Lakes (2011) | Frente.
    - Ficam fora: a Independence Cup é comemorativa; a MTN Cup teve clubes escolhidos por voto do público (convite); a Governor's Cup é copa de um estado, sem vaga.
    Fonte: https://www.rsssf.org/tablesz/zsoedhonours.html

Ficaram ABERTA: 0.

# Frente: Etiópia, Eritreia, Djibuti e Somália (chifre.csv)

#### CAF, bloco 3: decisões das dúvidas da frente Etiópia, Eritreia, Djibuti e Somália (chifre.csv) (30/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf3-rev\chifre\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A Super Coupe de Djibouti continua começando em 1988.

As dúvidas da conferência sobre o Eritrean Championship (pais) e sobre a Maekel League (observação) são as mesmas da frente. Aparecem uma vez só (decisões 1 e 3).

Conferi os outros brutos do bloco 3, os dos blocos 1 e 2 da CAF, o caf.csv, o afc.csv e o conmebol-mundo.csv. Só o chifre.csv tem linhas da Etiópia, da Eritreia, do Djibuti e da Somália. Não há repetida.

Nenhuma decisão muda o nome de uma linha com slug (Ethiopian Premier League = eth-1, Eritrean Premier League = eri-1, Djibouti Premier League = dji-1, Somali First Division = som-1). Nenhuma vira PARTE.

Usei as páginas da RSSSF guardadas pelos pacotes (data/coleta/eth-1/rsssf, eri-1/rsssf, dji-1/rsssf e som-1/rsssf), que são as mesmas do site. Cada trecho a trocar aparece uma vez só no bruto.

##### Eritreia (era etíope e colonial)

1. CORRIGE | chifre.csv | Eritrean Championship | Conferência e frente (pais).
   - A competição é toda dentro da Eritreia de hoje. A RSSSF a põe na lista da Eritreia ("as part of Ethiopia"). O pacote eth-1 já dá país ERI aos clubes eritreus.
   - Precedente: os campeonatos das repúblicas soviéticas e a liga da província do Kosovo entram no país de hoje, com escopo nacional.
   - Não há linha do sul do Sudão no SDN: o precedente citado pela frente não existe.
   - Campos: pais ERI, escopo nacional, uf vazio, divisao 1 (o topo da província, que mandava o campeão aos playoffs do título etíope, como as outras ligas provinciais).
   - Observação nova, inteira: "campeonato da Eritreia dentro do futebol etíope, como território federado e depois província da Etiópia / os clubes eritreus entraram na federação etíope em 1953 ('In 1953, clubs were forced to join the Ethiopian FA', RSSSF erit50) / Eritrean championship de 1964 (campeão Tele, do Ethiopian Herald), Asmara (Province of Ethiopia) League de 1989 / a RSSSF lista títulos do GS Asmara de 1962/63 a 1973/74 'as part of Ethiopia' / o campeão ia aos playoffs do campeonato nacional etíope: os títulos nacionais dos clubes eritreus estão na Ethiopian Premier League (o pacote eth-1 já lhes dá país ERI) / entra no país de hoje, como os campeonatos das repúblicas soviéticas e a liga da província do Kosovo / antecessor: o Campionato Eritreo (1936-1950, linha própria), sem lista única / sem unificação com a Eritrean Premier League (desde 1994; o pacote eri-1 o deixa de fora) / o fim em 1991 é deduzido da independência de fato; a RSSSF diz que os clubes eritreus jogaram na estrutura etíope até a independência de 1993, a confirmar".
   - A subdivisão ETH ERT deixa de ser usada: sai do subdivisoes.csv.
   Fonte: https://www.rsssf.org/tablese/eritchamp.html

2. CORRIGE | chifre.csv | Campionato Eritreo | Conferência (mesma competição do Eritrean Championship?).
   - Ficam separados: antecessor e sucessor sem unificação.
   - Em 1950 os clubes locais criaram a sua federação e, em 1953, foram levados à federação etíope (RSSSF erit50). No fim dos anos 1950 vários clubes italianos foram dissolvidos (RSSSF eritfound).
   - A RSSSF põe os dois em seções separadas ("before independence" e "as part of Ethiopia"), sem lista contínua. O pacote eri-1 deixa os dois de fora.
   - Na observação, trocar "sem unificação com a Eritrean Premier League (o pacote eri-1 deixa de fora)" por "sucedido em 1953 pelo Eritrean Championship (linha própria), quando os clubes entraram na federação etíope: a RSSSF os põe em seções separadas ('before independence' e 'as part of Ethiopia'), sem lista única / sem unificação com a Eritrean Premier League (o pacote eri-1 deixa os dois de fora)".
   Fonte: https://www.rsssf.org/tablese/erit50.html

##### Eritreia (desde 1994)

3. CORRIGE | chifre.csv | Maekel League | Conferência e frente (duas linhas e observação).
   - As duas linhas ficam (Maekel League e Eritrean Premier League). Precedente: o Championnat du District de Bamako e a Dhaka First Division League. A liga segue ativa em outro papel: desde 2024 ela classifica para o Eritrean Club Championship.
   - O pacote eri-1 conta as edições dela de 1994/95 a 2023, menos 2006. A de 2004/05 entra: a RSSSF a chama de "National Championship (First Division)", mas só tem clubes de Asmara. A de 2006 fica de fora: o National Championship entre as regiões foi do Al-Nasr de Keren.
   - Na observação, trocar "o campeão dela foi o campeão nacional na maior parte dos anos de 1994 a 2023 (parte da Eritrean Premier League, linha própria)" por "o campeão dela foi o campeão nacional na maior parte dos anos de 1994 a 2023: o pacote eri-1 (slug da Eritrean Premier League) conta as edições dela de 1994/95 a 2023 como o campeonato nacional (com a de 2004/05, que a RSSSF chama de National Championship (First Division), só com clubes de Asmara; os anos só com o campeão da lista entram por ele), menos a de 2006 (o National Championship entre as regiões, do Al-Nasr de Keren) e os anos sem campeão conhecido / sem parte_de, porque segue ativa como fase regional (como o Championnat du District de Bamako e a Dhaka First Division League)".
   - O nome não muda. A linha não tem slug.
   Fonte: https://www.rsssf.org/tablese/eritchamp.html

4. MANTER | chifre.csv | Anseba Zone League, Debub Zone League, Northern Red Sea Zone League, Southern Red Sea Zone League, Gash-Barka Zone League | Frente (nomes genéricos).
   - A RSSSF só dá o nome da zona ("Anseba Zone", "South Zone", "North Red Sea Zone", "South Red Sea Zone", "Gash-Barka Zone"), sem nome de liga. Os nomes ficam como estão, e a observação já diz "nome oficial a confirmar".
   Fonte: https://www.rsssf.org/tablese/erit2026.html

5. MANTER | chifre.csv | Eritrean Cup | Frente (copa de 1995 e 1996).
   - A RSSSF a chama de "unclear competition (Cup or League Cup?)". Fica só na observação, como está.
   Fonte: https://www.rsssf.org/tablese/eritcuphist.html

6. MANTER | chifre.csv | Independence Cup | Frente (organizador).
   - É uma copa da Zona Central que se repete (2004/05, 2006, 2007 e 2026), entre os clubes da 1ª divisão (final de 2026: Denden e Adulis). Não é de edição única.
   - A RSSSF a põe entre as "Various Cup Tournaments (Central Zone)". O organizador segue a confirmar, como diz a observação.
   Fonte: https://www.rsssf.org/tablese/erit2026.html

7. SAI | chifre.csv | Asmara City Cup | Frente (organizador).
   - É a copa da cidade de Asmara ("City Cup" em 2026). Em 2026 teve times B (Al-Tahrir B) e de empresas (Segen Construction, Sawa Construction).
   - Não dá vaga nem título nacional. Pela regra, copa de liga de cidade sai (como a Mulford Cup de Lagos).
   - A Martyrs Cup (só para a 2ª divisão) segue fora.
   Fonte: https://www.rsssf.org/tablese/erit2026.html

8. MANTER | chifre.csv | (sem linha) | Frente (era colonial).
   - Seguem fora: a liga indígena com a Director's Cup (desde 1936), que é liga étnica separada (precedente do CST da Líbia); a Coppa Torino de 1949 (7 clubes, com 2 times britânicos, sem organizador conhecido); a copa de 1944 de nome incerto.
   - A Seconda Divisione Eritrea fica como está, com só 1937/38 e 1950 conhecidas.
   Fonte: https://www.rsssf.org/tablese/erit36.html

##### Etiópia

9. NOVA | chifre.csv | Ethiopian National League | Frente (Ethiopian League One numa linha só).
   - A linha se parte em duas. O antigo 2º nível (1985 a 2014/15) não é a mesma liga do 3º nível de hoje.
   - A página de 2014/15 não traz liga de baixo. Em 2015/16 aparece a Higher League no 2º nível, e o Muger Cement, rebaixado da Premier League em 2014/15, jogou o grupo A dela.
   - Só em 2016/17 aparece de novo uma "Ethiopia National League", com outro papel: "Third level league, played in 5 groups", com clubes menores (Weliso, Gambela, Bole).
   - A Higher League também não tem unificação conhecida com o antigo 2º nível. Por isso ele ganha linha própria, uma linha por nível, como nos outros níveis históricos.
   - Linha: `ETH;nacional;;Ethiopian National League;2;liga;1985;2014;extinto;o antigo 2º nível da EFF: Second Division (1985, campeão ETCA), First Division (2000/01 e 2001/02, Second Level na RSSSF), National League (de 2004/05 a 2014/15, em 5 zonas com 58 clubes em 2012/13, com torneio de acesso) / a continuidade entre esses nomes vem só do nível, a confirmar / em 2015/16 a Ethiopian Higher League (linha própria) tomou o lugar de 2º nível, com os rebaixados da Premier League de 2014/15, sem unificação conhecida / a Ethiopia National League de 3º nível que aparece em 2016/17 está na linha Ethiopian League One, sem ligação conhecida;https://www.rsssf.org/tablese/ethi2013.html`
   Fonte: https://www.rsssf.org/tablese/ethi2013.html

10. CORRIGE | chifre.csv | Ethiopian League One | Frente (continuidade).
    - Campo inicio: 2016.
    - Observação nova, inteira: "EFF League One / Ethiopian First League / Ethiopian League 1 (RSSSF 2024/25, em 4 grupos) / Ethiopia National League (RSSSF 2016/17, 'Third level league, played in 5 groups') / EFF / 3º nível desde 2016/17, com acesso à Ethiopian Higher League / início pela 1ª temporada na RSSSF, a confirmar se houve 3º nível em 2015/16 / o nome National League repete o do antigo 2º nível (linha Ethiopian National League, 1985 a 2014/15), sem ligação conhecida / abaixo, as ligas regionais (4º nível: Amhara Football League, Oromia Premier League e as das outras regiões), do 5º nível para baixo não há fonte".
    - Campo fonte: https://www.rsssf.org/tablese/ethi2017.html
    Fonte: https://www.rsssf.org/tablese/ethi2017.html

11. CORRIGE | chifre.csv | Ethiopian Higher League | Frente (início 2015 ou 2014).
    - O início 2015 fica. A página de 2014/15 não tem Higher League, e a de 2015/16 tem: os grupos A (norte e centro) e B (oeste, sul e leste).
    - Na observação, trocar "2º nível desde 2015/16 (1ª temporada na RSSSF, a confirmar se começou em 2014/15)" por "2º nível desde 2015/16 (1ª temporada na RSSSF: a página de 2014/15 não tem Higher League, e o Muger Cement, rebaixado da Premier League em 2014/15, jogou o grupo A de 2015/16)".
    - Na observação, trocar "tomou o lugar de 2º nível da National League (ver Ethiopian League One), sem unificação conhecida" por "tomou o lugar de 2º nível da National League (linha Ethiopian National League, 1985 a 2014/15), sem unificação conhecida".
    Fonte: https://www.rsssf.org/tablese/ethi2016.html

12. NOVA | chifre.csv | Kaffa Provincial Championship | Frente (ligas provinciais só onde há fonte).
    - O critério fica: entra só a província com fonte. Mas duas províncias têm fonte e ficaram fora: Kaffa (1964) e Wollega (1989).
    - Em 1964 o título foi "played between four regional champions from different Governorate-Generals", com o Gessete "[Jimma, Kaffa]".
    - Linha: `ETH;estadual;KAF;Kaffa Provincial Championship;1;liga;1964;?;extinto;campeonato da província (governo-geral) de Kaffa, capital Jimma / o campeão ia aos playoffs do campeonato nacional (em 1964 o Gessete de Jimma jogou a fase final entre 4 campeões regionais) / nome, início e fim a confirmar, só a edição de 1964 é conhecida;https://www.rsssf.org/tablese/ethi64.html`
    - Subdivisão nova: `ETH;KAF;Kaffa, antiga província;província`.
    Fonte: https://www.rsssf.org/tablese/ethi64.html

13. NOVA | chifre.csv | Wollega Provincial League | Frente (ligas provinciais só onde há fonte).
    - A página de 1989 traz a "Wollega Provincial Leagu[e]", com 6 clubes (Arjo, Nekempte e outros), ao lado das de Sidamo e de Arsi, que já entraram.
    - Linha: `ETH;estadual;WLG;Wollega Provincial League;1;liga;1989;?;extinto;Wollega Provincial League (RSSSF 1989) / liga da província de Wollega (capital Nekemte), que dava vaga nos playoffs do campeonato nacional (a confirmar) / outras edições a confirmar;https://www.rsssf.org/tablese/ethi89.html`
    - Subdivisão nova: `ETH;WLG;Wollega, antiga província;província`.
    - As outras províncias (Gojjam, Begemder, Wollo, Gamu-Gofa, Bale, Illubabor) seguem sem linha: não há fonte.
    Fonte: https://www.rsssf.org/tablese/ethi89.html

14. MANTER | chifre.csv | Amhara Football League e Oromia Premier League | Frente (4º nível).
    - Só essas duas aparecem na RSSSF de 2024/25. As das outras regiões seguem sem linha, sem fonte, como diz a observação da Amhara Football League.
    Fonte: https://www.rsssf.org/tablese/ethi2025.html

15. MANTER | chifre.csv | (sem linha) | Frente (copas e ligas fora).
    - Seguem fora: a Addis Ababa City Cup (com clubes convidados: em 2015 o Dashen Beer venceu como convidado e não levou o troféu), a Sidama Gofere Cup e a Tana Cup (convite ou pré-temporada).
    - Seguem fora a Union Cup de 2007 e a Run-Away League de 2007/08, dos clubes rebeldes: federação rival sem reconhecimento sai.
    Fonte: https://www.rsssf.org/tablese/ethicuphist.html

16. CORRIGE | chifre.csv | Prima Coppa Federale | Frente (alcance).
    - Foi jogada em liga por 5 clubes de Addis Abeba (Genio Civile, Littorio, Aeronautica, Moggio e Superaereo). Não era nacional.
    - Fica porque foi a única competição conhecida no país em 1937, antes das ligas regionais de 1938/39.
    - Campos: escopo estadual, uf AA.
    - Observação nova, inteira: "copa organizada na ocupação italiana em 1937, edição única (RSSSF: 'a Prima Coppa Federale was organised in 1937'), jogada em liga por 5 clubes de Addis Abeba (Genio Civile, Littorio, Aeronautica, Moggio e Superaereo) / a única competição conhecida no país em 1937, antes das ligas regionais de 1938/39 / organizador desconhecido / sem unificação com a Ethiopian Cup nem com o campeonato de Scioa (Addis Ababa League)".
    Fonte: https://www.rsssf.org/tablese/ethi38.html

##### Djibuti

17. MANTER | chifre.csv | (sem linha) | Frente (ligas regionais e Super Coupe de Tadjourah).
    - As ligas regionais (Ali Sabieh, Arta, Dikhil, Djibouti, Obock e Tadjourah) seguem fora. A RSSSF só dá os campeões, sem acesso à Division 3. Em 2019 o campeão de Djibouti foi o U17-FDF, um time de base. Amadora sem acesso sai.
    - A Super Coupe de Tadjourah de 2024 sai junto: é copa de uma liga regional que não entra.
    Fonte: https://www.rsssf.org/tablesd/dji2019.html

18. MANTER | chifre.csv | Super Ligue de Djibouti | Frente (tipo).
    - Fica como copa, sem divisão. Era uma fase de liga depois da temporada, entre os 5 primeiros ("between top-5 of league"), com título à parte. Não é divisão da pirâmide nem supercopa.
    Fonte: https://www.rsssf.org/tablesd/dji2019.html

19. MANTER | chifre.csv | Djibouti Premier League | Frente (era francesa).
    - Não há fonte de campeonato da Côte française des Somalis nem do TFAI, nem de liga antes de 1987. Não entra linha nova.
    Fonte: https://www.rsssf.org/tablesd/djichamp.html

##### Somália

20. MANTER | chifre.csv | (sem linha) | Frente (ligas dos estados).
    - Seguem fora: a Puntland League (2017), a liga de Jubbaland (2016/17), a Regional Football League 2016/17, a competição de distritos de Banaadir (2023) e o Football Tournament for Peace and Development (1987 e 2010). Não há fonte de acesso nem de título nacional. Amadora sem acesso sai.
    Fonte: https://www.rsssf.org/tabless/soma2017.html

21. MANTER | chifre.csv | (sem linha) | Frente (torneios fora).
    - Seguem fora a One Day Cup 2020 (comemorativa, de reabertura de estádio), a Koob Munaasabada/Independence Cup 2024 (4 clubes convidados) e a Eng Yariisow Cup 2023 (edição única). Comemorativa e convite saem.
    Fonte: https://www.rsssf.org/tabless/soma2024.html

22. CORRIGE | chifre.csv | Campionato della Somalia | Frente (continuidade entre os regimes).
    - Fica uma linha só. A RSSSF dá os três períodos numa lista só, sem quebra de nome, com os mesmos clubes de Mogadíscio. Ela só separa as seções "as Italian colony" (até 1946/47) e "as UN trust area" (de 1950/51 a 1959/60).
    - Na observação, trocar "(1952 a 1959/60) / houve 2ª divisão" por "(1952 a 1959/60) / a RSSSF dá os três períodos numa lista só, em duas seções ('as Italian colony', até 1946/47, e 'as UN trust area', de 1950/51 a 1959/60), sem dizer se o organizador mudou / houve 2ª divisão".
    Fonte: https://www.rsssf.org/tabless/somachamp.html

Ficaram ABERTA: 0.

# Frente: Comores, Madagascar, Maurício e Seicheles (indico.csv)

#### CAF, bloco 3: decisões das dúvidas da frente Comores, Madagascar, Maurício e Seicheles (indico.csv) (30/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf3-rev\indico\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". As subdivisões das Comores (G, A, M) e de Madagascar (as 22 regiões e as 6 faritany) ficam como estão.

As duas dúvidas da conferência desta frente aparecem uma vez só. A do 2º nível regional de Maurício está na decisão 12. A das ligas de ilha das Comores e das regionais de Madagascar está na decisão 1, junto com a da frente.

Conferi os outros brutos do bloco 3, os dos blocos 1 e 2 da CAF, o caf.csv, o afc.csv e o conmebol-mundo.csv. Nenhum repete uma linha das Comores, de Madagascar, de Maurício ou de Seicheles. A Coupe des clubs champions de l'océan Indien (caf.csv, pais CAF) é outra competição.

Nenhuma decisão muda o nome de uma linha. As quatro linhas com slug só mudam na observação: Championnat des Comores (com-1), Championnat National de Madagascar (mad-1), Mauritian Premier League (mri-1) e Seychelles Premier League (sey-1). Nenhuma linha vira PARTE.

Usei as páginas da RSSSF guardadas nos pacotes (data/coleta/com-1, mad-1, mri-1 e sey-1, pasta rsssf), que são as mesmas do site. Baixei também da RSSSF a comocuphist, a mauricuphist, a seycuphist e a rodri2025, e do site da MFA a página inicial, a da Super League e a da Intermediate League. Cada trecho a trocar foi conferido: aparece uma vez só na linha.

##### Comores e Madagascar: ligas de ilha e regionais

1. MANTER | indico.csv | Championnat de Ngazidja, Championnat de Ndzuani, Championnat de Mwali e as 22 linhas "Championnat Régional de ..." de Madagascar | Conferência (fase classificatória do nacional, sem parte).
   - Ficam sem parte_de, pelo precedente dos regionais do Mali: o título é da ilha ou da região.
   - Nas Comores, o pacote com-1 conta só a fase nacional. A lista da RSSSF põe os campeões das ilhas à parte ("Champions Comoros" e depois os das três ilhas).
   - Em Madagascar, desde 2020 o campeão regional vai à Ligue des Champions (2º nível). As ligas regionais são hoje um nível da pirâmide, não uma fase do título.
   - A divisao 1 das ligas de ilha das Comores fica, como as ligas de ilha de Cabo Verde (lusofonos.csv).
   Fonte: https://www.rsssf.org/tablesc/comochamp.html

##### Madagascar

2. CORRIGE | indico.csv | as 22 linhas "Championnat Régional de ..." (de Alaotra-Mangoro a Vatovavy-Fitovinany) | Frente (início 2005 a confirmar).
   - O início 2005 fica. A página de 2004 da RSSSF ainda traz as 6 ligas provinciais. A de 2005 diz "The number of regional leagues was increased from 6 (corresponding to 6 faritany) to 22" e já traz a ALFA Division 1 2005.
   - A lista de campeões regionais da RSSSF (madag-regchamp) começa em 2010 em quase todas.
   - Na observação das 22 linhas, trocar "criada quando as ligas passaram de 6 (províncias) a 22 (regiões), já em vigor em 2005 na RSSSF, ano exato a confirmar" por "criada em 2005, quando as ligas passaram de 6 (faritany) a 22 (regiões): a página de 2004 da RSSSF ainda tem as 6 ligas provinciais, e a de 2005 anuncia a mudança e traz a ALFA Division 1 2005 / campeões regionais na lista da RSSSF (madag-regchamp) quase todos desde 2010".
   - Na linha Championnat Régional de Vatovavy-Fitovinany, trocar também "segue como uma liga só depois da divisão da região em Vatovavy e Fitovinany (2021), a confirmar" por "segue como uma liga só depois da divisão da região em Vatovavy e Fitovinany (2021): a RSSSF dá um campeão de Vatovavy-Fitovinany em 2021 e ainda fala em 22 ligas regionais em 2021/22".
   Fonte: https://www.rsssf.org/tablesm/madag05.html

3. CORRIGE | indico.csv | Ligue d'Antsiranana, Ligue de Fianarantsoa, Ligue de Mahajanga, Ligue de Toamasina e Ligue de Toliara | Frente (as 6 ligas provinciais de antes de 2005).
   - As seis existiam: a página de 2004 da RSSSF traz os 3 primeiros de cada liga regional (Antanarivo, Fianarantsoa, Toamasina, Antsiranana, Mahajanga e Toliary) no playoff nacional.
   - A RSSSF as chama "Regional Championship of ..." ("Regional Championship of Toamasina" em 2000 e "Regional Championship of Fianarantsoa 2002"). Os nomes "Ligue de ..." ficam, com o da RSSSF na observação.
   - O início vai pela 1ª edição conhecida, como a Libyan First Division no bloco 2 (decisão 5). A liga é mais antiga, mas o ano não aparece em fonte.
   - Campo inicio: Ligue de Toamasina 2000; Ligue de Fianarantsoa 2002; Ligue d'Antsiranana, Ligue de Mahajanga e Ligue de Toliara 2004.
   - Na observação das cinco, trocar "(por volta de 2005)" por "(2005)".
   - Na Ligue d'Antsiranana, na de Mahajanga e na de Toliara, trocar "início e nome a confirmar" por "Regional Championship na RSSSF / início pela 1ª edição conhecida (2004, a página com os 3 primeiros de cada liga), a liga é mais antiga e o ano não aparece em fonte".
   - Na Ligue de Fianarantsoa, trocar "início e nome a confirmar" por "Regional Championship of Fianarantsoa na RSSSF / início pela 1ª edição conhecida (2002), a liga é mais antiga e o ano não aparece em fonte".
   - Na Ligue de Toamasina, trocar "início a confirmar" por "Regional Championship of Toamasina na RSSSF / início pela 1ª edição conhecida (2000), a liga é mais antiga e o ano não aparece em fonte".
   - Campo fonte das cinco: https://www.rsssf.org/tablesm/madag04.html
   - Na Ligue d'Antananarivo, trocar "dividida por volta de 2005" por "dividida em 2005 (RSSSF madag05)".
   Fonte: https://www.rsssf.org/tablesm/madag04.html

4. CORRIGE | indico.csv | Division 2 des ligues régionales | Frente (o 4º nível e as ligas de distrito).
   - A linha fica, como uma linha só para o nível (o precedente "uma linha por nível" dos níveis abaixo do topo regional).
   - A frente leu errado a de Atsinanana. Em 2021/22 a RSSSF escreve "Division 2 (highest regional level)": é o topo da região, a própria liga regional, e não o 4º nível.
   - O 2º nível regional aparece em duas regiões. Em Analamanga, a "Deuxième Division 2019" (Section Tana Ville), na página de 2019/20. Em Haute Matsiatra, a "Division B" (o campeão e o vice sobem à Première Division) em 2019 e a "Deuxième Division 2019".
   - As ligas de distrito (a RSSSF de 2021/22: "there are 114 districts") ficam sem linha. Nenhuma fonte diz que dão acesso à liga regional, nem em que nível ficam.
   - Campo inicio: 2019, pela 1ª edição conhecida.
   - Na observação, trocar "confirmadas na RSSSF a Division 2 da ALFA (Analamanga, 2018/19) e a de Atsinanana (2021/22), as outras a confirmar / abaixo ficam as ligas de distrito (District Leagues em Atsinanana, 2021/22, nível a confirmar), fora desta linha" por "confirmadas na RSSSF a Deuxième Division de Analamanga (2019, Section Tana Ville) e a de Haute Matsiatra (Division B em 2019, com acesso à Première Division regional), as outras a confirmar / início pela 1ª edição conhecida / a 'Division 2' de Atsinanana em 2021/22 é o topo da região (RSSSF: 'highest regional level'), não este nível / abaixo, as ligas de distrito (114 distritos, RSSSF 2021/22) ficam sem linha: nenhuma fonte diz que dão acesso".
   - Campo fonte: https://www.rsssf.org/tablesm/madag2020.html
   Fonte: https://www.rsssf.org/tablesm/madag2020.html

5. CORRIGE | indico.csv | Championnat National de Madagascar | Frente (início 1956, 1962 ou 1960).
   - O início 1956 fica. A lista da RSSSF abre o "National Championship" em 1956 (Ambatondrazaka Sport), e a lista de campeões da en.wikipedia também dá 1956.
   - O 1962 é a data de criação da fr.wikipedia, sem fonte. O 1960 do pacote vem da decisão do Guilherme de 23/12/2026: começar na independência.
   - Na observação, trocar "(a fr.wikipedia diz criado em 1962)" por "(a fr.wikipedia diz criado em 1962, sem fonte) / o pacote mad-1 começa em 1960, na independência (decisão do Guilherme de 23/12/2026): 1956 fica fora dele por ser da era colonial, e 1957 a 1959 por campeão desconhecido".
   - A linha tem o slug mad-1: só a observação muda, o nome fica.
   Fonte: https://www.rsssf.org/tablesm/madagchamp.html

6. CORRIGE | indico.csv | Coupe de Madagascar | Frente (início 1935).
   - O início 1935 fica. A RSSSF põe a linha "1935-38 Fortior Club de la Côte Ouest (Mahajanga)" na mesma lista da Coupe de Madagascar, antes de "1939-70 not known" e de 1971.
   - Na observação, trocar "a RSSSF dá o Fortior Club de la Côte Ouest como vencedor de 1935 a 1938 (era colonial)" por "a RSSSF põe na mesma lista a linha '1935-38 Fortior Club de la Côte Ouest (Mahajanga)' (era colonial), sem dizer se houve uma edição por ano: o início fica em 1935 por ela".
   Fonte: https://www.rsssf.org/tablesm/madagcuphist.html

##### Maurício

7. CORRIGE | indico.csv | Mauritian Premier League | Frente (o nome de 2026/27).
   - O nome fica. A RSSSF segue com "Premier League 2026/27" (atualizada em nov/2026), e Premier League é o nome mais conhecido.
   - O site da MFA já chama a liga de Super League ou National Super League (NSL) na temporada 2025/26 ("NSL 2025/26: La Cure Waves crowned champion").
   - Na observação, trocar "a en.wikipedia chama a temporada 2026/27 de National Super League (a confirmar)" por "Super League ou National Super League (NSL) no site da MFA desde 2025/26 ('NSL 2025/26: La Cure Waves crowned champion'), e assim a en.wikipedia chama a temporada 2026/27 / a RSSSF segue com Premier League em 2026/27".
   - A linha tem o slug mri-1: só a observação muda, o nome fica.
   Fonte: https://mauritiusfa.mu/men-super-league/

8. CORRIGE | indico.csv | Intermediate League | Frente (o lugar na pirâmide).
   - Fica no 4º nível. O site da MFA põe as ligas nesta ordem: Super League, National Division One, National Division Two, Intermediate League e Regional FA.
   - Na RSSSF de 2025/26, ela é uma liga de 12 clubes regionais, com 2 promovidos à National Division 2.
   - Antes, os clubes das ligas regionais subiam pela Inter Regional Competition, entre os campeões regionais (RSSSF 2022/23: "both finalists promoted"). Essa disputa de acesso não ganha linha.
   - Na observação, trocar "4º nível desde 2025/26, entre a National Division 2 e as ligas regionais, com acesso à National Division 2 / 1ª edição na RSSSF em 2025/26, a confirmar" por "4º nível desde 2025/26, entre a National Division 2 e as ligas regionais (o site da MFA põe nesta ordem: Super League, National Division One e Two, Intermediate League, Regional FA), com acesso à National Division 2 (2 promovidos em 2025/26) / 1ª edição em 2025/26 (RSSSF) / antes, o acesso das ligas regionais à National Division 2 era pela Inter Regional Competition, entre os campeões regionais (RSSSF 2022/23)".
   Fonte: https://www.rsssf.org/tablesm/mauri2026.html

9. CORRIGE | indico.csv | Mauritius Regional Leagues | Frente (uma linha regional).
   - A linha regional única fica (o precedente "uma linha por nível"). As associações não batem com os 9 distritos ISO: Beau Bassin-Rose Hill, Curepipe e Quatre Bornes são cidades de Plaines Wilhems.
   - O 5º nível desde 2025/26 está confirmado pela ordem do site da MFA (decisão 8).
   - O topo da região nem sempre se chama Division 1. Em Pamplemousses ele se chama Super League (2018/19), e em Port-Louis Premier League (2022/23).
   - Na observação, trocar "lista completa a confirmar" por "na RSSSF de 2022/23: Beau Bassin-Rose Hill, Black River, Curepipe, Flacq, Grand Port, Pamplemousses, Port-Louis, Quatre Bornes e Savanne, lista completa a confirmar".
   - Trocar "5º nível desde 2025/26, abaixo da Intermediate League (a confirmar)" por "5º nível desde 2025/26, abaixo da Intermediate League (site da MFA) / o acesso à National Division 2 era pela Inter Regional Competition, entre os campeões regionais (2022/23)".
   - Trocar "cada uma com Division 1 (Super League em Pamplemousses) e Division 2 (linha própria)" por "o topo de cada uma é a Division 1 (Super League em Pamplemousses, Premier League em Port-Louis), e o 2º nível regional está em linha própria".
   - Campo fonte: https://www.rsssf.org/tablesm/mauri2023.html
   Fonte: https://www.rsssf.org/tablesm/mauri2023.html

10. MANTER (fica fora) | indico.csv | sem linha: as competições de Rodrigues (Super League, RRFA Division 1 e 2, Rodrigues Day Cup, Independence Cup) | Frente.
    - Rodrigues tem liga à parte, sem acesso à pirâmide de Maurício. A RSSSF dá uma página própria à ilha (rodri2025).
    - A Rodrigues Day Cup só dá vaga na 1ª fase da MFA Cup. Pela regra do Guilherme (seção 3, item 6), vaga só nas fases abertas da copa nacional não basta.
    - A observação da Mauritius Regional Leagues já diz que Rodrigues tem liga à parte, fora da pirâmide.
    Fonte: https://www.rsssf.org/tablesr/rodri2025.html

11. MANTER (fica fora) | indico.csv | sem linha: Millennium Cup (1999/00) | Frente.
    - A RSSSF dá uma edição só, a de 1999/00 (AS de Vacoas-Phoenix 4-1 ASPL 2000), na temporada sem liga da reorganização de 2000.
    - Sai pelo precedente das copas comemorativas ou de edição única (bloco 2: a Ghana Independence Cup de 1958 e a copa das Savanes do Togo).
    Fonte: https://www.rsssf.org/tablesm/mauricuphist.html

12. CORRIGE | indico.csv | Mauritius Regional Leagues Division 2 | Conferência e frente (6º nível desde 2025/26).
    - A linha fica como nível histórico, com divisao 5. Ela foi o 5º nível pelo menos de 1997/98 (a 1ª temporada da RSSSF com 2º e 3º níveis nacionais) a 2024/25.
    - Segue o precedente da IV liiga da Estônia (5º nível de 1995 a 2012, hoje 6º, com divisao 5) e a regra da revisão: um nível hoje abaixo do 5º fica se foi o 5º ou mais alto numa época.
    - O 2º nível regional tem nomes diferentes: Division 2 na maioria, 2ème division em Flacq, Division 1 em Pamplemousses (abaixo da Super League) e em Port-Louis (abaixo da Premier League).
    - A pirâmide acaba nele. Só Port-Louis teve mais níveis (Division 2 e Division 3 em 2022/23, hoje o 7º e o 8º), fora do corte.
    - Campo observacao (texto novo inteiro): "o 2º nível das ligas regionais da MFA (Division 2 na maioria, 2ème division em Flacq, Division 1 em Pamplemousses e em Port-Louis, abaixo da Super League e da Premier League regionais), com acesso ao topo regional / 5º nível pelo menos de 1997/98 (a 1ª temporada da RSSSF com 2º e 3º níveis nacionais) a 2024/25 e 6º desde 2025/26, com a Intermediate League: fica como nível histórico, como a IV liiga da Estônia / início a confirmar / abaixo dele só Port-Louis teve mais níveis (Division 2 e Division 3 em 2022/23, hoje 7º e 8º), fora do corte: a pirâmide acaba aqui".
    - Campo fonte: https://www.rsssf.org/tablesm/mauri2023.html
    Fonte: https://www.rsssf.org/tablesm/mauri2023.html

##### Seicheles

13. CORRIGE | indico.csv | Seychelles Premier League | Frente (início 1941 ou 1979).
    - O início 1941 fica. A RSSSF abre a mesma lista de campeões com "the first edition, in 1941" e "1941-75 not known".
    - O 1979 da en.wikipedia é o ano do 1º campeão da lista contínua, que o pacote sey-1 segue. Antes disso só se conhece o de 1976, que a RSSSF não conta.
    - Na observação, trocar "a en.wikipedia diz criada em 1979" por "a en.wikipedia diz criada em 1979, o 1º ano da lista contínua de campeões (o início fica em 1941 pela RSSSF: 'the first edition, in 1941')".
    - A linha tem o slug sey-1: só a observação muda, o nome fica.
    Fonte: https://www.rsssf.org/tabless/seychamp.html

14. MANTER (fica fora) | indico.csv | sem linha: Inner Island League e as copas das Inner Islands (2010) | Frente.
    - Em 2010, a RSSSF dá só o campeão e o vice da Inner Island League (Beginners e Light Stars Youth) e as finais de três copas (Knock-out Cup, Patron's Cup e Land Marine Cup), com times "Youth".
    - Nenhuma fonte diz que ela dá acesso. Os clubes de Praslin já jogavam nas divisões nacionais: o Côte d'Or subiu da Division Two em 2010.
    - Sai pela regra das amadoras sem acesso. A mini-liga das ilhas de 2019 era parte da temporada de transição da liga nacional, não uma competição à parte.
    Fonte: https://www.rsssf.org/tabless/sey2010.html

15. MANTER (fica fora) | indico.csv | sem linha: Premier League Tournament (2025/26) | Frente.
    - A RSSSF escreve "novel pre-season tournament between top level clubs". A lista de copas diz que ele "can be seen as a successor of the league cup".
    - Sai pela regra da pré-temporada. A observação da Seychelles League Cup já cita o torneio como fora do corte.
    Fonte: https://www.rsssf.org/tabless/sey2026.html

##### Comores

16. CORRIGE | indico.csv | Coupe de la Ligue de Ngazidja, Coupe de la Ligue de Ndzuani e Coupe des Comores | Frente (a Coupe de Ngazidja de 2012).
    - A Coupe de Ngazidja de 2012 é a fase de Ngazidja da Coupe des Comores. A RSSSF a põe em "Regional Stage: Mwali | Ndzuani | Ngazidja", e o Enfants des Comores sai dela para a fase nacional. Fica sem linha própria, como as fases provinciais da Taça de Angola (bloco 1, decisão 10).
    - Na mesma página, a Coupe d'Anjouan de 2012 vem à parte da fase de Ndzuani. Pode ser a antecessora da Coupe de la Ligue de Ndzuani, mas não há fonte que ligue as duas.
    - Na Coupe de la Ligue de Ngazidja, trocar "a confirmar se a Coupe de Ngazidja de 2012 (RSSSF) é a mesma copa" por "a Coupe de Ngazidja de 2012 (RSSSF) não é esta copa: é a fase de Ngazidja da Coupe des Comores ('Regional Stage')".
    - Na Coupe de la Ligue de Ndzuani, trocar "edições na RSSSF em 2020 e 2023, início a confirmar" por "edições na RSSSF em 2020 e 2023, início a confirmar / a Coupe d'Anjouan de 2012 (RSSSF, à parte da fase de Ndzuani da Coupe des Comores) pode ser a mesma copa, a confirmar".
    - Na Coupe des Comores, trocar "fase regional em cada ilha e fase nacional" por "fase regional em cada ilha (a Coupe de Ngazidja de 2012 na RSSSF é a de Ngazidja) e fase nacional, as fases sem linha própria".
    Fonte: https://www.rsssf.org/tablesc/como2012.html

17. MANTER (fica fora) | indico.csv | sem linha: Coupe du Président de l'Île / Coupe du 3 Août (Anjouan, 2005), Coupe du Gouverneur d'Anjouan (2014), Coupe de l'UDA, Coupe de l'Union des Clubs de Moroni e os outros torneios das páginas da RSSSF | Frente.
    - São torneios comemorativos ou de convite. A Coupe du Gouverneur d'Anjouan de 2014 foi a "first ever edition", com 16 times escolhidos (10 de Ndzuani, 4 de Ngazidja e outros), e "also includes a basketball tournament".
    - Saem pelo precedente: torneio comemorativo e torneio com convidados ou de promotor saem, mesmo com organizador oficial.
    Fonte: https://www.rsssf.org/tablesc/como2014.html

18. MANTER (fica fora) | indico.csv | sem linha: Tournoi inter-régional (1998 a 2001) e Tournoi Comores (2000) | Frente.
    - A própria RSSSF escreve "status of below tournaments not clear (FC Mtsapéré and AS Rosador are from Mayotte, Fortior from Madagascar)".
    - Os vencedores e os finalistas conhecidos são de Mayotte e de Madagascar, e nenhum clube comorense aparece. Não há organizador conhecido (FFC, UFFOI ou CAF).
    - Sai como torneio de convite sem organizador oficial. Mayotte já fica de fora do inventário.
    Fonte: https://www.rsssf.org/tablesc/comocuphist.html

19. CORRIGE | indico.csv | Coupe de la Fédération | Frente (a Coupe de l'Unité na mesma linha).
    - A linha única fica, como faz a RSSSF. A página de 2013 diz "4th win in succession for Ngazidja; last held 2007 as Coupe de l'Unité".
    - Então a Coupe de l'Unité foi jogada até 2007, e não só em 2005.
    - O tipo selecoes fica: é um torneio entre as seleções das ilhas.
    - Na observação, trocar "edições conhecidas 2005 (Coupe de l'Unité), 2013, 2014 e 2015 (a 3ª como Coupe de la Fédération)" por "edições de 2005 a 2007 como Coupe de l'Unité (RSSSF 2013: 'last held 2007 as Coupe de l'Unité', com a 4ª vitória seguida de Ngazidja em 2013) e de 2013 a 2015 como Coupe de la Fédération".
    Fonte: https://www.rsssf.org/tablesc/como2013.html

ABERTA: nenhuma.
