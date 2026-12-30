### SA17-D1 per-3 (Copa Perú, 2015 a 2018): a D-268 (isento) vale quando as fases em comum são só mata-mata?

- **Hoje:** na fase nacional da Copa Perú, parte dos clubes joga a Repescagem e parte entra direto nas oitavas. Entre os
  eliminados na mesma fase, a ordem é pelos números crus da campanha toda, então quem jogou a Repescagem (2 jogos a mais)
  fica acima de quem estava isento. Exemplo, 2017, eliminados nas oitavas: 9º Alfonso Ugarte, 10º Carlos Stein, 11º Sport
  La Vid, 12º Juan Aurich Pastor (todos da Repescagem, 4 J), depois 13º Independiente Aguas Verdes (isento, 2 J, 3 pts).
  A D-268 diz "pelos pontos da última fase de liga que todos jogaram"; aqui não há fase de liga em comum (oitavas e
  quartas são mata-mata), por isso a regra não se aplica ao pé da letra. É a ordem do c91955e24 e do site (RC5-463).
- **Opção A:** estender a D-268: entre os eliminados na mesma fase, contam só os jogos das fases que todos jogaram (sem
  a Repescagem). Muda 2 faixas por edição em 2015, 2016, 2017 e 2018 (posições 5 a 8 e 9 a 16). Exemplo, 2017: 9º Alfonso
  Ugarte, 10º Aguas Verdes, 11º Juan Aurich Pastor, 12º Laure Sur, 13º Sport La Vid, 14º Carlos Stein. Pódio e
  rebaixados não mudam.
- **Opção B:** ficar como está (números crus): a D-268 vale só com fase de liga em comum.
- **Prova:** pacote d7c683376, data/coleta/per-3/pacote (fases.csv 2017: Repescagem, Oitavas, Quartas, Fase final; jogos
  por clube contados por script); RSSSF https://www.rsssf.org/tablesp/peru2017.html (Copa Perú, a fonte do pacote: rsssf:peru2017;
  a Repescagem só para parte dos clubes).
- **Recomendação:** A. É o mesmo princípio da D-268 (o isento não perde por não ter jogado) e evita que dois jogos a mais
  numa fase preliminar valham mais que a fase em que todos caíram.
- **Ids:** RC5-463 (per-3 2015 a 2018), D-268.
