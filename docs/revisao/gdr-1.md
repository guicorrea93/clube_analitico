# Revisão: Alemanha Oriental (`gdr-1`) — 4ª rodada, 03/12/2026 (grupo EUC)

**Resumo.** Títulos, vices, 3ºs e 4ºs das 44 edições batem com a Wikipédia alemã, e 2.337 de 2.341 placares de 12 temporadas batem
com o transfermarkt e a Wikipédia alemã. Os erros estão nas datas (~375 jogos com a data da rodada anterior, por linha de
data da RSSSF que o leitor não entende), em 3 "punições" que são erros de digitação da RSSSF (Aue 11 pontos em 1967/68, no
ar), em 5 jogos de desempate que faltam e na identidade do SG Planitz (dois cadastros). 10 achados: 4 médios, 5 baixos, 1 não-é-erro.

Fontes da coleta: RSSSF (base) e Wikipédia em inglês. Fontes da revisão: Wikipédia alemã, transfermarkt.

## A. Edições e títulos
- 44 edições (1948 e 1949 mata-mata; 1949/50 a 1990/91; 1955 sem título; 1956-1960 ano civil). Conferidos campeão, vice,
  3º e 4º de todas contra a "Liste der deutschen Fußballmeister" (Ostzonen e Oberliga-Meister): **44/44 certos**
  (`revisao/EUC/de_ddr_medalhas.py`). Contagem de títulos (BFC 10, Dresden 8, Vorwärts 6…) certa.
- Título de 1952/53 com o Dynamo Dresden: confirmado (**GDR1-010**, não é erro). 1955 sem campeão, com nota no Pódio: certo.
- 1948 e 1949: `vice` vazio no banco, mas o painel mostra o vice certo (2º da tabela: Hallescher FC e Rot-Weiß Erfurt).

## B. Classificação
- Punições (10 no banco), contra a Wikipédia alemã ("Abzug"): 1961/62 Aue -2, 1967/68 Vorwärts -2 e 1973/74 Riesa -2 certas;
  **1967/68 Aue -11, 1990/91 BFC Dynamo +4 e 1966/67 Wismut Gera -2 são erros de digitação da RSSSF (GDR1-002)**; 1949/50
  (Erfurt/Stendal ±1) e 1953/54 (Chemie/Thale ±1) são jogos dados fora de campo registrados como empate + ajuste
  (**GDR1-007**). Fonte: https://de.wikipedia.org/wiki/DDR-Fußball-Oberliga_1967/68 (e 1966/67, 1990/91, 1949/50, 1953/54).
- Rebaixados: fluxo de clubes temporada a temporada conferido (quem sai e quem entra); coerente, inclusive a saída do
  Chemie Leipzig e do Dynamo Dresden em 1954 sem marca de rebaixado. SG Friedrichstadt
  1949/50 marcado "rebaixado", mas foi dissolvido (GDR1-007). 1990/91 sem rebaixados (não há temporada seguinte): aceitável.
- Avisos do painel: nenhum para o gdr-1.

## C. Jogos
- Placares por década contra fonte independente: 1949/50, 1952/53, 1958, 1967/68, 1975/76, 1976/77, 1985/86 (transfermarkt,
  1.364 jogos) e 1951/52, 1955, 1963/64, 1980/81, 1990/91 (Kreuztabelle da Wikipédia alemã, 977 jogos) + 1958 e 1952/53
  conferidos de novo na de wiki. **2.337 de 2.341 iguais**; os 4: 2 erros do TM (1958, a de wiki confirma o banco), 1949/50
  Erfurt x Stendal (0-0 no banco e na RSSSF, 3-4 no TM; ver GDR1-007) e 1955 Zwickau x Erfurt (mando diferente na de wiki).
- Datas: transfermarkt 1967/68 e 1985/86 182/182; 1975/76 179/182; **1976/77 R18 e 1958 R2, R4-R6 com a data da rodada anterior
  (GDR1-001)**, ~375 jogos em 51 rodadas (lista em `revisao/EUC/gdr_datas_afetados.txt`). 1952/53: o TM troca os turnos; a de
  wiki ("27. Spieltag Dynamo Dresden – Wismut Aue") confirma a RSSSF. 1949/50 sem datas (a RSSSF não traz).
- Varredura: 479 "clube com 2 jogos no mesmo dia" (todos do GDR1-001), nada mais.
- **Faltam 5 jogos de desempate** (1949/50, 1950/51 título, 1952/53 título, 1983/84 rebaixamento): **GDR1-003**.

## D. Artilheiros
- 42 temporadas contra a "Liste der Torschützenkönige der DDR-Oberliga": 41 certas; 1951/52 falta Weißenfels (27), **GDR1-008**.

## E. Clubes e escudos
- 52 clubes, todos com país Alemanha (GER) e a competição com país Alemanha Oriental (GDR, bandeira certa, CL4).
- Mesmos cadastros do ger-1: Hansa Rostock, Dynamo Dresden, Energie Cottbus, Union Berlin, VfB Leipzig, Carl Zeiss Jena (certo).
- **SG Planitz em dois cadastros** (FSV Zwickau no gdr-1, Planitzer SC no ger-1 1947/48): **GDR1-004**.
- Pré-guerra x RDA com critérios diferentes (Jena e VfB ligados; Dessau 05 x Motor Dessau e Dresdner SC x SG Friedrichstadt
  separados): **GDR1-005**. Mudanças de cidade (Lauter -> Rostock, Leipzig -> Berlim -> Frankfurt) x regra do plano:
  **GDR1-006**. Chemie Leipzig x SC Lok 1954-63 (a de wiki liga o SC Lok ao Chemie): **GDR1-009**.
- Escudos: 5 de 52 (já registrado: CL4-036).

## F. Painel (site)
- Telas: Classificação 1967/68 (Aue com 11 pontos à vista), Resumo 1955 (nota "Sem campeão" certa), História/Pódio, Jogos
  1976/77. As telas carregaram inteiras (sem checar o console). Textos "de 1948 a hoje" já registrados (PN4-010).

## Perguntas ao Guilherme
- D-EUC-01: clube que mudou de cidade por ordem do regime (Hansa, Vorwärts) continua o mesmo? (rec.: sim, exceção no plano)
- D-EUC-02: SG Planitz/Planitzer SC num cadastro só com o FSV Zwickau? (rec.: sim)
- D-EUC-03: juntar Motor Dessau ao Dessau 05; SG Friedrichstadt continua à parte? (rec.: sim e sim)
- D-EUC-04: Chemie Leipzig como está, com nota? (rec.: sim)
Detalhes em SCRATCH/decisoes_EUC.md.

Data: 03/12/2026.
