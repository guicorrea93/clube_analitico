# Perguntas ao Guilherme: inventário da CAF (grupo INVF, 30/12/2026)

### INVF-D1 Linha "falta" com anos que já estão no pacote do campeonato nacional

**Hoje:** algumas ligas de cidade ou de região (e uma copa) foram, em parte dos anos, o próprio campeonato nacional que o
pacote `<pais>-1` já tem. O inventário deixou cada uma numa linha só, sem `parte_de`, com o período inteiro e
`coleta = falta`; só a observação diz que anos o pacote conta (o mesmo modelo da Dhaka First Division League, na AFC). O
agente de coleta que pegar a linha pela lista vai coletar de novo esses anos. Casos na CAF:
1. **Coupe du Congo** (RDC, camada 3, posição 68): 1964-1989 e 1992-1997 já estão no cod-1 (32 edições "Championnat
   national (Coupe du Congo/Zaïre)").
2. **Ligas de cidade ou de região:** Maekel League (Eritreia, 1994-2023 no eri-1), Ligue de Bangui (2008-2024/25 no
   cta-1, e antes disso de fato a mesma liga), District de Bamako (1966-1979 no mli-1), liga de Bujumbura (2001 e 2004 no
   bdi-1). Também: a Independence Cup do Lesoto de 1999 é a fase final do les-1 de 1999.
3. **Jogo que vale por duas competições:** a Cairo League e a Alexandria League de 1948 a 1953 (os jogos entre clubes da
   zona contavam também para a liga egípcia, egy-1).

**Opções:**
- **A.** Partir a linha: uma **parte** (`parte_de` o campeonato nacional, `slug` do pacote, `relacao` com os anos) para os
  anos já contados, e a linha própria só com os outros anos (inicio e fim ajustados). É o que a seção 5 do guia já diz
  ("a parte já está no pacote do pai: nada a fazer"). No caso 3, a linha de zona fica com a nota "1948-1953: ligar aos
  jogos do egy-1, sem copiar".
- **B.** Manter uma linha e pôr no `ordem-de-importancia.csv` uma coluna nova (por exemplo `anos_no_pacote`, com
  "1964-1989, 1992-1997: cod-1") que o agente de coleta respeita.
- **C.** Deixar como está: o agente lê a observação.

**Prova:** RSSSF https://www.rsssf.org/tablesz/zairecuphist.html, https://www.rsssf.org/tablese/eritchamp.html,
https://www.rsssf.org/tablesc/cafrchamp.html, https://www.rsssf.org/tablesm/malichamp.html,
https://www.rsssf.org/tablesb/buruchamp.html, https://www.rsssf.org/tablesl/lesocuphist.html,
https://www.rsssf.org/tablese/egychamp.html; e os `edicoes.csv` dos pacotes cod-1, eri-1, cta-1, mli-1, bdi-1, les-1 e
egy-1 (nome_oficial e jogos por temporada, em INVF-001 a INVF-008).

**Recomendação:** A. Ela usa o que o guia já tem (partes com slug), não precisa de coluna nova e tira a dúvida do agente de
coleta. Urgente para a Coupe du Congo, que está na camada 3. A mesma regra serve para a Dhaka First Division League e a
Brunei Premier League (AFC), se o Guilherme quiser uma regra só.

**Ids:** cod-nac-coupe-du-congo, eri-ma-maekel-league, cta-bgf-ligue-de-football-de-bangui,
mli-bko-championnat-du-district-de-bamako, bdi-bm-championnat-de-la-federation-de-football-de-bujumbura,
les-nac-lesotho-independence-cup, egy-c-cairo-league, egy-alx-alexandria-league (achados INVF-001 a INVF-008).

### INVF-D2 Copa nacional principal "intermitente" com fim no passado (camada 3 vazia)

**Hoje:** a camada 3 pega a copa `<pais>-copa` ou "a mais antiga ativa". As copas principais de Benin (até 2019), Guiné
(até 2019), Gabão (até 2020), Chade (até 2023) e Eritreia (até 2013) estão com situacao "intermitente" e fim fixo, e por
isso caem na camada 8 (históricas): esses 5 países ficam sem copa na camada 3. No Lesoto, como a Independence Cup acabou
em 2019, a camada 3 ficou com a A-Division Top 8 Cup, que é a copa dos clubes da 2ª divisão.

**Opções:**
- **A.** Conferir cada uma: a que teve edição recente (a Coupe du Tchad de 2023) fica com fim "atual" e vai à camada 3; as
  outras viram "extinto" com o fim da última edição. A A-Division Top 8 Cup do Lesoto sai da camada 3 (camada 6).
- **B.** Regra no montador: a copa principal de cada país é a de edição mais recente, mesmo intermitente ou parada, e vai
  sempre à camada 3.

**Prova:** https://www.rsssf.org/tablest/tsjacuphist.html (Coupe du Tchad 2023), https://www.rsssf.org/tablesb/benincuphist.html
(Coupe du Bénin 2019, "2020 not played"), https://www.rsssf.org/tablesg/guineacuphist.html,
https://www.rsssf.org/tablesl/lesocuphist.html ("A-Division Top 8 Cup. NB: for second level clubs").

**Recomendação:** A, que segue a definição de "intermitente" do guia (existe, mas não todo ano) e não põe na frente uma
copa parada há anos.

**Ids:** cha-nac-coupe-du-tchad, ben-nac-coupe-du-benin, gui-nac-coupe-de-guinee, gab-nac-coupe-du-gabon-interclubs,
eri-nac-eritrean-cup, les-nac-a-division-top-8-cup (achados INVF-010 e INVF-011).

### INVF-D3 Campeonato colonial de Cabo Verde (1952/53 a 1973/74)

**Hoje:** a era colonial está só dentro da linha do Campeonato Nacional de Cabo Verde (inicio 1952, coleta = temos). O
pacote cpv-1 começa em 1976, porque o Guilherme decidiu em 23/12 deixar a era colonial fora do pacote. Com a linha como
"temos", a coleta nunca vai pegar esses 16 campeonatos. Em Angola, Moçambique, Guiné-Bissau, Ruanda e Mali o campeonato
colonial tem linha própria na camada 8.

**Opções:**
- **A.** Linha própria "Campeonato de Cabo Verde (1952-1974)" (nacional, divisão 1, extinto, camada 8), com a nota de que
  o cpv-1 não a conta, e a linha atual com inicio 1976.
- **B.** Deixar como está: a decisão de 23/12 tira a era colonial do projeto inteiro, não só do pacote.

**Prova:** https://www.rsssf.org/tablesk/kaapvchamp.html ("61 official championships (16 before independence, 45
since)"; 1952/53 Académica 2-0 Vitória ... 1973/74 Travadores 2-1 Castilho).

**Recomendação:** A, como nos outros países lusófonos. A decisão de 23/12 continua valendo para o pacote cpv-1.

**Ids:** cpv-nac-campeonato-nacional-de-cabo-verde (achado INVF-009).
