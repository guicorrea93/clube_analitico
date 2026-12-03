# Revisão: Campeonato Venezuelano (`ven-1`)

4ª rodada, 03/12/2026, grupo SAA. Ids VEN1-001 a VEN1-012 (achados em `SCRATCH/achados_SAA.csv`; o agente principal junta no `achados.csv`).

**Resumo.** Os 106 campeões batem com a Wikipédia es, e o banco, o pacote e o site estão iguais (13.580 jogos).
Os placares batem com as fontes independentes: 140 de 142 na amostra, 99,2% contra a ESPN.
Erros NO AR: o vice de 1966 (a página da própria RSSSF dá o Portugués) e a classificação de 2021 (Portuguesa em 3º, Monagas em 8º). Também está errada a classificação das temporadas com Apertura e Clausura, que vem de um torneio só.

## A. Edições e títulos
- **Conferido:** as 106 edições, com campeão e vice, contra o "Anexo:Historial de la Primera División de Venezuela" da Wikipédia es (`revisao/SAA/campeoes_ven.py`).
- **Resultado:**
  - campeões: 106 de 106 certos (Atlético Zulia = Unicol, decisão C1, não reaberta);
  - vices: 104 de 105. **1966 (VEN1-005, alta, NO AR):** o banco dá Galicia (lista da RSSSF). A tabela da própria página RSSSF do ano põe Portugués em 2º, e es e en também dão Portugués;
  - **2015 Adecuación (VEN1-006):** a RSSSF conta o título; a es (Zamora com 4 títulos) e a en não contam. Decisão para o Guilherme;
  - 2026: a temporada ainda não terminou (final em 05 e 12/12/2026), então não entra.
- **Fontes:** https://es.wikipedia.org/wiki/Anexo:Historial_de_la_Primera_Divisi%C3%B3n_de_Venezuela ; https://www.rsssf.org/tablesv/venez66.html

## B. Classificação final
- **Conferido:** as 106 edições (J x jogos, `revisao/SAA/class_x_jogos.py`) e, a fundo, 1966, 1999/00, 2021 e 2025.
- **Resultado:**
  - **2021 (VEN1-001, alta, NO AR):** o Hexagonal B entrou na fase "Final", e a classificação põe os clubes dele em 3º-7º. A RSSSF numera o Hexagonal A de 1 a 6 e o B de 7 a 11 (print `SCRATCH/SAA/tela4.png`);
  - **um torneio só (VEN1-002, alta):** em cerca de 25 temporadas com Apertura e Clausura (1997/98 a 2025), a classificação é a tabela de um torneio, com campeão e vice puxados para cima. Exemplos:
    - 2025: 13 jogos de 35-41;
    - 1999/00: Carabobo em 4º sem ter jogado a fase final.

    A D-02 pede a soma da edição. A RSSSF publica a "Aggregate Table", que o `importar.classificacao()` descarta;
  - **1966 (VEN1-012):** Litoral com 25 pts e "ajuste +10". É erro de digitação da página: 5 V e 5 E dão 15 pts.
- **Avisos do painel:** o `avisos-do-painel.md` não tem aviso do `ven-1`. Os clubes sem posição da era amadora são limite de fonte (só campeão e vice).

## C. Jogos
- **Amostra contra a Wikipédia es:** 142 jogos.

  | Edição | Jogos | Placares certos | Datas |
  |---|---|---|---|
  | 1957 | 25 | 24 (a tabela da RSSSF fecha: deve ser erro da es) | 25 de 25 |
  | 1961 | 25 | 25 | 25 de 25 |
  | 1981 | 6 | 6 | — |
  | 1986 | 6 | 5 (VEN1-009) | — |
  | 2013/14 | 25 | 25 | 25 de 25 |
  | 2017 | 25 | 25 | 21 de 23 (1 dia) |
  | 2022 | 30 | 29 | — |

  O jogo de 2022 que não bate é do playoff da Sul-Americana, que fica fora do pacote (certo).
- **ESPN x banco** (2005-2025): 5.842 de 5.887 placares iguais. Os 45 diferentes são quase todos W.O. (0-3 no banco, 0-0 na ESPN) e estão em `revisao/SAA/espn_diferencas_ven-1.txt`.
- **Sem fonte independente de jogos:** 1921-1956, 1962-1980, os anos 1990 e 2000-2005. As páginas es desses anos não têm jogos, só tabelas. É limite de fonte.
- **Datas (VEN1-003):**
  - finais com data errada: 2006/07, 2007/08, 2009/10, 2020 e 2021. O colchete da data quebra a linha ("First Leg [May 6, Estadio...;"), e `_DATA_TITULO` exige o "]" na mesma linha;
  - 1999/00: a fase final está com o ano 2001;
  - 1973 (VEN1-010): os 8 W.O. do Aragua estão todos no mesmo dia.
- **Fases (VEN1-004):** em 2016-2019, 2024 e 2025, a fase "Final" junta a final do Apertura, a do Clausura e a do ano. Em 2009/10, a "Final do Clausura" é a final do ano.
- **Varredura:** Aragua x Caracas duas vezes em 07/12/2020 está certo: jogo suspenso e completado (VEN1-011, não é erro). Os jogos no mesmo dia de 1945-1947 são da era amadora, com jogos parciais.

## D. Gols e artilheiros
- Nenhum jogo tem mais gols com autor que o placar.
- Artilheiros: 19 edições comparadas com a es; 15 batem. As 4 que divergem (VEN1-007):

  | Edição | Banco | Wikipédia es |
  |---|---|---|
  | 1991/92 | Vogler, 22 | Vogler, 25 |
  | 1995/96 | Dolgetta, 22 | Dolgetta, 24 |
  | 2022 | Viveros, 21 | Viveros e Zapata, 18 |
  | 2023 | Luifer Hernández, 18 | Luifer Hernández, 17 |

## E. Clubes e escudos
- 108 clubes, sem clube compartilhado com outra competição.
- A única colisão de nome é Falcón FC x Falcon FC-SE, mesmo escudo, já registrada (CL4-001 e CL4-005).
- Identidades do recado:
  - três "Lara" e quatro "Anzoátegui" separados;
  - Atlético Monagas x Monagas SC: conferidos com as notas da RSSSF, nada a apontar.
- País: Venezuela, CONMEBOL, bandeira certa.
- Escudos: folha de contato dos 33 que existem (`SCRATCH/SAA/folha_escudos.png`), sem erro à vista além do Falcón. 75 clubes estão sem escudo, entre eles Galicia, Portugués, Marítimo, Minervén e UA Maracaibo (VEN1-008; lista em `revisao/SAA/escudos_faltando.txt`).

## F. Telas no site
- Classificação de 2021 e de 2025: erradas (`SCRATCH/SAA/tela4.png`, `tela5.png`).
- Pódio: certo com os dados (`tela6.png`).
- Site = `painel/dados/ven-1.js` local (arquivos idênticos).

## Perguntas ao Guilherme
- **D-SAA-03:** o Torneo de Adecuación 2015 conta como título do Zamora? A RSSSF conta; a es e a en não.
