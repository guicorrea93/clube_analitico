# Revisão: Campeonato Suíço (`sui-1`)

Data: 03/12/2026 (4ª rodada). Revisor: grupo EUD. Achados com prefixo `SUI1`.

**Resumo.** Campeões certos (127) e placares muito bons (transfermarkt, 16 temporadas de 1938/39 a 2022/23: todos os da fase
regular iguais). O erro grande está no banco: de 1943/44 a 2001/02 quase nenhum rebaixado tem a marca (~105 casos, mesmo
erro de código do `nor-1` e do `aut-1`). Datas erradas no leitor da RSSSF (jogos de julho com o ano anterior, replays) e em jogos
adiados. Uma decisão de identidade (FC Neuchâtel de 1898-1906).

## Pacote x banco x painel
- 127 edições, 21.965 jogos, 65 clubes nos três; site igual ao local (md5); campeão, vice, jogos e clubes por edição iguais.
- As duas notas de punição novas do recado (Servette 2004/05 -3; Sion 2011/12 -36) estão no pacote e no banco em português; na
  tela a coluna Pts já desconta (Sion 17). País Suíça (SUI) e Liechtenstein (LIE, Vaduz) certos no banco.
- Nenhum clube com jogos fora da classificação.

## A. Edições e títulos
- it.wikipedia (Albo d'oro): 127 campeões iguais; 1897/98 e 1922/23 fora por decisão (27/11). Vices: 9 diferenças, 7 só de nome
  (Young Fellows, Nordstern, Étoile, Winterthur-Veltheim) e 2 de 2º lugar dividido (**SUI1-005**: 1902/03 e 1904/05). 3º: 1937/38 a
  it.wikipedia erra (dá o Zürich, que não jogou); a tabela cruzada da RSSSF confirma o pacote.
- Grasshopper 26 e Servette 17 títulos: iguais às listas (a de/it contam 27 com 1897/98, que o Guilherme deixou fora).

## B. Classificação
- **SUI1-001** (alta, só no banco): faltam ~105 rebaixados de 1943/44 a 2001/02 (lista em
  `revisao/EUD/sui1_rebaixados_sem_marca.txt`); 2001/02 Lugano, Sion e Lausanne-Sport (sem licença) pedem observação (D-18).
- **SUI1-008**: 2011/12, Xamax excluído aparece em 10º com 26 pontos e números (o pacote diz que deveria ficar sem números).
- Grupos finais com metade dos pontos (1976/77-1979/80, 1987/88-2002/03): pontos oficiais pelo ajuste, ok. A observação das
  edições 1995/96-2002/03 chama esses pontos de "punições" (texto, SUI1-009).

## C. Jogos
- transfermarkt (fonte nova): 1938/39, 1941/42, 1952/53, 1953/54, 1954/55, 1955/56, 1958/59, 1965/66, 1971/72, 1978/79, 1985/86,
  1996/97, 2004/05, 2011/12, 2014/15, 2022/23: todos os placares da fase regular iguais (~2.900 jogos). 1971/72 e 1978/79, que a
  coleta deu como divergentes com as tabelas, batem jogo a jogo.
- **SUI1-002** (media): leitor da RSSSF — jogos extras de julho com o ano anterior (1925/26, 1931/32, 1932/33), os 3 Basel x Old
  Boys de 1906/07 na mesma data, 10 W.O. de 1918/19 com data inventada.
- **SUI1-003**: jogos adiados com a data marcada (2004/05 rodada 21; 2014/15 Sion 3-1 Luzern, que a varredura acusa como repetido).
- **SUI1-004**: 1952/53-1958/59, rodadas inteiras no mesmo dia (o transfermarkt repete: mesma linhagem; a conferir).
- Até 1932/33 a base é a RSSSF; a única fonte independente achada (it.wikipedia) só tem a tabela cruzada de 1920/21: 85 de 98
  iguais, o resto é mando trocado entre as duas. **Não deu** para conferir o resto antes de 1933.

## D. Gols e artilheiros
- 93 temporadas contra a de.wikipedia: 77 iguais; 15 diferem em 1 gol (**SUI1-006**, a conferir) e 1 só pelo nome do clube.

## E. Clubes e escudos
- 65 clubes, nenhum nome repetido; Chiasso igual ao do `ita-1` (de propósito); Vaduz com país LIE.
- Montreux-Narcisse x Montreux-Sports separados como os links: sem prova nova contra.
- **SUI1-007** (decisão): o "FC Neuchâtel" (1898/99-1904/05) está no Neuchâtel Xamax, mas fundiu-se com o FC Vignoble em 1906.
- Escudos: folha de todos; os 43 que existem estão certos; 22 faltam, entre eles 3 campeões antigos (SUI1-009).

## F. Telas no site
- Pódio, Classificação 1995/96 e 2011/12, Jogos 1906/07, Por clube do Vaduz: sem erro de tela.

## Perguntas ao Guilherme
- SUI1-007: o FC Neuchâtel (1898-1906) fica no Neuchâtel Xamax ou à parte? Recomendação: à parte.
