# Revisão: Torneo del Inca (`per-torneo-inca`)

Data: 23/12/2026 (1ª revisão, letra b). Agente dono: coleta América do Sul. Pacote: `b09e2f83` (fora do banco e do site).

**Resumo.** 3 edições (2011, 2014, 2015), 247 jogos: os 247 batem com a Wikipédia en (data e placar em 2011; 2014 e 2015 pela
matriz e pelas tabelas), campeões e vices certos, nenhum jogo repetido na per-1. Um médio: a punição do Cienciano em 2014 (-4)
não entrou na classificação (**PERTI-001**). Baixos: final de 2014 sem a prorrogação; sublinhado no nome dos autores (também na
per-1 do banco). O Pedro Anselmo Bazalar é clube novo de fato.

## A. Edições e títulos
- Campeões e vices das 3 edições contra a lista da Wikipédia en (Torneo del Inca): 3 de 3. Finais: 2011 1-1 (Huaraz) e 6-2
  (Chimbote); 2014 3-3 e 5-3 nos pênaltis (Callao); 2015 Alianza Lima 1-3 César Vallejo (Nacional): batem.
- Competição à parte: 0 jogos repetidos no banco e nos pacotes per-*; a en diz que o Inca 2014 "não era parte do campeonato
  nacional" e que a tabela acumulada de 2015 é só Apertura + Clausura (**PERTI-006**, nao-e-erro). Ano da edição = ano do jogo.

## B. Classificação
- D-02 nas 3 edições (`d02.py`): fase alcançada e, na fase de grupos, pontos, saldo e gols pró da fase. Ok.
- **PERTI-001** (médio): Cienciano 2014 com 11 pts e ajuste 0; a RSSSF e a en dão 7 (-4) e a RSSSF diz que ele acabou em
  último (por isso começou o Apertura com -3, que a per-1 tem). Deve ser 16º (San Simón 15º).

## C. Jogos
- 2011: 49 de 49 iguais à en (data, placar, pênaltis, mando). 2014: 113 casados; 4 placares da matriz da en diferem, mas as
  tabelas da en e da RSSSF fecham com o pacote (**PERTI-007**, nao-e-erro). 2015: 85 de 85.
- **PERTI-002**: final de 2014 sem "prorrogação" (a RSSSF "[aet, 5-3 pen]" e a en dizem que houve; o importador comum não grava).
- Datas da fase de grupos de 2014 e 2015: sem 2ª fonte com data (a en só tem a matriz); não conferidas.

## D. Gols e artilheiros
- Artilheiros: 2011 Lenci 6 e 2014 Luis Perea 12 (confirmados pela en); 2015 Pajoy e Giusti 7 (confirmados pela ficha es). D-75 ok.
- **PERTI-003**: 14 autores com "_" (Meza_Cuadra, Gonzales_Vigil...); o mesmo defeito está NO BANCO na per-1 (65 gols).

## E. Clubes
- 38 clubes; 35 já no banco com o mesmo nome e cidade; José María Arguedas e Sporting Pizarro vêm da per-3 (fora do banco).
- Pedro Anselmo Bazalar (Huacho): clube novo de fato (en: fundado em 2003, campeão da Liga Distrital de Huacho 2011); nenhum
  outro nome dele no banco nem nos pacotes (**PERTI-005**, nao-e-erro). "Real Garcilaso" da en = Cusco FC; "Inti Gas" = Ayacucho.
- **PERTI-004**: na per-3, "Sport Pizarro" (2007) e "Sporting Pizarro" (2012) são o mesmo clube de Tumbes (Wikipédia es e en).

## Ferramentas e testes
Scripts em `revisao/PERTI/` (servem às 13 copas da letra b): `varredura_pacote.py`, `dup_pacotes.py`, `wiki_x_pacote.py`,
`d02.py`, `prorrogacao.py`, `autores_lixo.py`, `estadios_fontes.py`, `gera_csv.py`. Teste de carga: OK nos dois (3 clubes novos,
2 da per-3). Não está no banco local nem no site.

## Fontes
- https://en.wikipedia.org/wiki/2011_Torneo_Intermedio ; https://en.wikipedia.org/wiki/2014_Torneo_del_Inca ;
  https://en.wikipedia.org/wiki/2015_Torneo_del_Inca ; https://en.wikipedia.org/wiki/Torneo_del_Inca ;
  https://en.wikipedia.org/wiki/2015_Torneo_Descentralizado ; https://en.wikipedia.org/wiki/Pedro_Anselmo_Bazalar_de_Huacho ;
  https://es.wikipedia.org/wiki/Club_Sporting_Pizarro ; https://www.rsssf.org/tablesp/peru2014.html (prova da punição)
