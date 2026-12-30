# Reconferência do inventário (e7eb66540), IR4: CONCACAF, OFC e MUNDO: perguntas ao Guilherme (30/12/2026)

### IR4-D1 Nova Zelândia, 2021: as ligas regionais vão para que pacote?

- **Hoje:** o inventário (no e7eb66540) escreve nas linhas Northern, Central e Southern League e nas partes de 2022 em diante: "2021 ... lacuna de pacote, ajuste do nzl-1 ou do nzl-2 (decisão da revisão)".
  - Em 2021 as três ligas foram jogadas (a Northern encurtada, campeão Auckland City; a Central, Wellington Olympic; a Southern, Cashmere Technical).
  - A fase nacional foi cancelada, e o nzl-1 não tem a temporada.
  - A edicoes.csv do nzl-2 de 2021 diz "a Northern e a Central League ficam na nzl-1".
- **Opção A:** ajuste do nzl-1. A edição 2021 entra só com a fase regional e sem campeão nacional, como as de 2022 a 2026, em que a fase regional é a 1ª fase do nzl-1.
- **Opção B:** ajuste do nzl-2, que tem as ligas regionais de 1970 a 2020.
- **Prova:** https://en.wikipedia.org/wiki/2021_New_Zealand_National_League (a temporada tem "regional phase", e a fase de campeonato foi cancelada). O próprio nzl-2 diz que, desde 2021, essas ligas ficam no nzl-1.
- **Recomendação: A.** É o modelo do projeto desde 2021 e o que o nzl-2 já diz. Fica a nota "edição sem campeão: fase nacional cancelada". A coleta da Oceania faz quando o ajuste for liberado.
- **Ids:** INVO-017 (e INVO-001, INVO-002, INVO-014).

### IR4-D2 Nova Caledônia: o Championnat des Îles de 2001 a 2011

- **Hoje:** no e7eb66540, ncl-ile-championnat-des-iles cobre só 2001-2011. É parte_de ncl-nac-super-ligue, sem slug: a fase das ilhas que dava a vaga na disputa do título (a fase nacional até 2001 e o playoff com o campeão da Grande Terre de 2002 a 2011). A relação diz "ajuste do ncl-1, ou fora, a revisão decide".
- **Opção A:** ajuste do ncl-1. Os jogos da fase das ilhas entram como fase classificatória das edições de 2001 a 2011, como a fase regional do nzl-1.
- **Opção B:** fica fora. O ncl-1 conta só a fase final, e a linha fica como parte "fase classificatória, não coletada", como as ligas de ilha das Bahamas e das Ilhas Virgens Americanas (GUIA seção 5).
- **Prova:** a relação da linha e a observação do ncl-nac-super-ligue ("até 2001 só a fase nacional entre os campeões das regiões e províncias, 2002-2011 liga da Grande Terre + playoff com o campeão das ilhas"). RSSSF: https://www.rsssf.org/tablesn/newcal2022.html.
- **Recomendação: B.** É o tratamento de todas as outras fases classificatórias de ilha. Assim o ncl-1 de 2002 a 2011 tem a liga da Grande Terre e o playoff, e não fica com uma fase a mais só nesses anos. A relação passa a dizer "fora, decidido".
- **Ids:** INVO-016.

### IR4-D3 CONCACAF: as copas sub-regionais da própria CONCACAF são continentais ou de zona?

- **Hoje:** no e7eb66540, a CONCACAF League (2017-2022), "organizada pela CONCACAF como seu 2º torneio continental", está na camada 2 (continentais extintas). As sucessoras dela estão na camada 6 (internacionais de zona), atrás das 2ªs divisões:
  - a Copa Centroamericana de Concacaf (2023-);
  - a Concacaf Caribbean Cup (2023-);
  - a Caribbean Club Shield (2018-).

  As três também são da CONCACAF (o Shield até 2023) e dão vaga na Champions Cup.
- **Opção A:** as quatro como continentais oficiais. As ativas vão para a camada 1, depois da Champions Cup; a CONCACAF League fica na 2.
- **Opção B:** as quatro como de zona (camada 6), com a CONCACAF League junto das outras.
- **Prova:** as observações das quatro linhas no competicoes.csv; https://en.wikipedia.org/wiki/CONCACAF_Caribbean_Cup e https://en.wikipedia.org/wiki/CONCACAF_Central_American_Cup (organizadas pela CONCACAF).
- **Recomendação: A.** O organizador é a confederação, e a sua regra é a continental antes da nacional. A D-275 deixou na camada 6 as de outras entidades (CECAFA, Golfo, UNAF...). Isso também mantém a CONCACAF League onde está.
  - A Leagues Cup (MLS e Liga MX, organizada pelas ligas) e a CFU Club Championship (da CFU) ficam de zona.
  - A Campeones Cup fica na camada 9.
- **Ids:** IR4-N02.
