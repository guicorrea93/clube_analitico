# Decisões para o Guilherme — QAT1 (qat-1, 1ª revisão, commit 084313d39, 26/12/2026)

### QAT1-D1 Artilheiro com o nome confirmado e o número de gols de uma fonte só: qual número fica?
- **Hoje:** o pacote usa o número da lista oficial da liga (qsl.qa) de 2008/09 em diante e o da soma dos gols com autor
  de 2002/03 a 2005/06. Em quatro temporadas o nome do artilheiro bate nas fontes, mas o número não:
  2011/12 Adriano 19 (qsl.qa) contra 18 na Wikipédia en (tabela do goalzz da última rodada) e 18 na soma do
  transfermarkt (373 de 373 gols); 2012/13 Sebastián Soria 20 (qsl.qa) contra 19 na en e 19 na soma (376 de 378);
  2004/05 Sonny Anderson 24 (soma) contra 20 na en; 2021/22 Michael Olunga 24 (qsl.qa) contra 25 na en (atualizada antes
  do fim) e 22 na soma (414 de 424).
- **Opções:**
  - A) fica o número da fonte de referência (a lista oficial do qsl.qa; a soma quando ela cobre 95% ou mais dos gols),
    com as outras fontes na observação (como já está em 2004/05);
  - B) fica o número em que duas fontes independentes concordam (2011/12 18, 2012/13 19), e o da lista oficial vai para
    a observação; onde nenhuma concorda (2004/05, 2021/22), A.
- **Prova:** https://en.wikipedia.org/wiki/2011%E2%80%9312_Qatar_Stars_League (Top scorers, goalzz, "As of April 13,
  2012": Adriano 18); https://en.wikipedia.org/wiki/2012%E2%80%9313_Qatar_Stars_League (goalzz, 18/04/2013: Soria 19);
  https://en.wikipedia.org/wiki/2021%E2%80%9322_Qatar_Stars_League (Olunga 25, "updated 2 March 2022"); qsl.qa no
  arquivo de cada temporada (data/coleta/qat-1/qsl/arquivo_2012.json, arquivo_2013.json, arquivo_2022.json); a soma em
  revisao/QAT1/gols.txt.
- **Recomendação:** A. A D-75 pede duas fontes para o artilheiro, e o nome tem duas ou três; a lista oficial da liga é a
  fonte mais próxima do dado (pode contar um gol que o transfermarkt e o goalzz deram a outro), e a diferença de 1 gol
  fica visível na observação.
- **Ids:** QAT1-010.
