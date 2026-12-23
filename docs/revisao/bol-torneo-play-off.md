# Revisão: Torneo Play Off da Liga Boliviana (`bol-torneo-play-off`)

Data: 23/12/2026 (1ª revisão, letra b). Agente dono: coleta América do Sul. Pacote: `b09e2f83` (fora do banco e do site).

**Resumo.** 3 edições (2008, 2009, Torneo de Invierno 2010), 88 jogos: todos os confrontos batem com as páginas en das
temporadas (placar de cada jogo e desempate), campeões e vices certos, classificação na D-02, nenhum jogo repetido na bol-1. Dois
baixos: os pênaltis de Bolívar x The Strongest em 2010 (RSSSF x en) e os artilheiros de 2008 e 2009 de uma fonte só (D-75).

## A. Edições e títulos
- Campeões Real Potosí (2008, 2009) e Oriente Petrolero (2010); vices La Paz FC, Bolívar e San José: batem com a en.
- É torneio à parte: o título nacional da temporada está na bol-1 (Apertura e Clausura); 0 jogos repetidos (datas de nov-dez de
  2008 e 2009 e de jun-jul de 2010, fora das fases da bol-1).

## B. Classificação e fases
- D-02 ok: semifinalistas, perdedores das quartas, repescagem e 1ª fase; a regra de pontos dos confrontos (2009 e 2010) só
  decide quem passa (Oriente sobre San José em 2009 com 1-2 no agregado, nos pênaltis), não muda a ordem.
- "Quartas de final" depois da "Repescagem: final" no fases.csv, com datas cruzadas: coerente com o formato (**BOLPO-003**).

## C. Jogos
- 2008: 30 de 30 pelos confrontos da en (2008 semifinal La Paz x San José 1-1 e 3-3: La Paz pelos gols fora, sem pênaltis).
  2009: 30 de 30 (inclusive os 3º jogos). 2010: 28 de 28, menos **BOLPO-001**: pênaltis de 20/06/2010 (RSSSF 5-4 Strongest;
  en 4-3 Bolívar); os dois seguiram.

## D. Gols e artilheiros
- 2010 William Ferreira 8 (confirmado pela es). **BOLPO-002**: 2008 (Da Rosa 6) e 2009 (Gonzaga 6) sem 2ª fonte.

## E. Clubes
- 12 clubes, todos no banco.

## Testes
Teste de carga OK nos dois. Scripts em `revisao/PERTI/` (seções da en recortadas com `fatia.py`).

## Fontes
- https://en.wikipedia.org/wiki/2008_Liga_de_F%C3%BAtbol_Profesional_Boliviano ;
  https://en.wikipedia.org/wiki/2009_Liga_de_F%C3%BAtbol_Profesional_Boliviano ;
  https://en.wikipedia.org/wiki/2010_Liga_de_F%C3%BAtbol_Profesional_Boliviano ; https://en.wikipedia.org/wiki/2010_Club_Bol%C3%ADvar_season
