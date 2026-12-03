# Revisão — Campeonato Catarinense (`bra-sc-1`)

4ª rodada, grupo BRB, 03/12/2026. Ids `BRASC1-001` a `BRASC1-010` (achados em `SCRATCH/achados_BRB.csv`).

**Resumo:** campeões certos nas 101 edições com campeão; **5 vices errados no ar** (1960, 1967, 1969, 1973 e 1976), três
deles porque o vice dado à mão não chega à classificação, que é o que o painel lê. 1976 tem a final cancelada no lugar da
final que valeu. 1982 e 1991 têm as fases misturadas, e o Futebol Nacional tem milhares de jogos que faltam (1925-1993).

## A. Edições e títulos

- Conferido: campeão e vice das 102 edições contra o Futebol Nacional (resumo do estado, fonte nova), a Wikipédia pt (artigo
  e predefinição de campeões) e a página da RSSSF de cada ano em caso de dúvida.
- Campeões: ok (1934 Atlético Catarinense de Florianópolis, 1968 Comerciário = Criciúma, 1933 sem campeão, 1946 não
  disputado; nada a mudar).
- Vices: **BRASC1-001** (1967, 1969, 2004: o `edicoes.csv` está certo, mas a classificação dá "vice" ao 2º da tabela e o
  painel mostra Guarani-SC, Criciúma e Chapecoense), **BRASC1-002** (1960: Avaí, que nem jogou a fase final; vice Marcílio
  Dias, empatado com o Caxias), **BRASC1-003** (1973: Juventus de Rio do Sul, não Figueirense), **BRASC1-004** (1976: a
  final Joinville x Figueirense foi cancelada; a nova final foi contra o Juventus de Rio do Sul).
- 1971 (Próspera; FN dá Caxias) e 1988 (Blumenau; FN dá Criciúma): pt e RSSSF apoiam o pacote; ficam.

## B. Classificação

- Conferido: coerência campeão/vice x 1º/2º da tabela nas 102 edições (pacote, banco e painel iguais; site = arquivo local).
- **BRASC1-007:** 1982 (307 jogos, até 4 jogos do mesmo par na mesma fase, grupos com o rótulo da página) e 1991 (4 jogos
  por par na "Segunda fase", sem data). As tabelas dessas edições não valem.
- Rebaixados: amostra de 1995 (3, como a RSSSF), ok.
- Fases "Repescagem" (1980, 1982, 1989, 1994, 1998) e "Torneio extra" (1990, 1991, 2014) são internas à 1ª divisão; não
  entram na regra 2.2 do plano. "Desempate da vaga" e "Desempate do vice" já ficam fora da tabela.

## C. Jogos

- Amostra: todos os jogos contra o Futebol Nacional (FN), casados por clubes e data: 8.276 casados, 8.005 com o mesmo placar.
  As diferenças de placar estão quase todas em 1982 e 1991 (BRASC1-007) e em 1966 (datas trocadas). Por década, casados /
  placar igual: 1940s 49/29, 1950s 77/70, 1960s 374/356, 1970s 1.606/1.590, 1980s 1.845/1.729, 1990s 1.745/1.664, 2000s
  1.095/1.085, 2010s 934/934, 2020s 525/525.
- 3ª opinião (calendários do ogol que a coleta guardou): onde existe (2001 em diante), o ogol confirma a data do pacote em 13
  de 16 diferenças.
- **BRASC1-006:** ida e volta com a mesma data em 9 edições (37 pares; páginas em duas colunas).
- **BRASC1-010:** cobertura. O FN tem jogos de 1925, 1926, 1934 e muito mais nos anos 1960-1990 (1964: 186 contra 24; 1979:
  298 contra 47; 1980: 365 contra 51).
- Varredura de tela (`revisao/BRB/saida_varredura.txt`): 291 avisos de clube com 2 jogos no mesmo dia, quase todos das
  duas colunas (BRASC1-006) e de 1982/1991.

## D. Artilheiros

- 77 edições contra o FN: 75 nomes e 74 números batem. **BRASC1-009** (1973 Toninho 18 x 16; 2001 Mahicon Librelato 19 x 21).

## E. Clubes

- 116 clubes, todos no Brasil e em SC; nenhum nome igual a clube de outro país.
- **BRASC1-005:** o Juventus de Rio do Sul está em dois cadastros ("Juventus-SC", que também leva o Juventus de Porto União
  de 1949, e "Juventus de Rio do Sul"); em 1998-1999 o "Atlético" é o Atlético Alto Vale, não o "Atlético-SC".
- Figueirense, Avaí, Joinville, Criciúma, Chapecoense, Brusque: mesmo cadastro das Séries A a D e da Copa (ok).
- Escudos: vistos na aba Pódio (os ~25 clubes com título ou vice); sem erro visível.

## F. Painel

- Telas no site (Chrome sem janela): História/Pódio, Classificação 1967, Jogos 1976. Os vices errados acima aparecem no Pódio.
- **BRASC1-008:** o cartão diz "101 edições" e 1933 (sem campeão) não aparece. Também "8.720 jogos" (o pacote tem 8.721;
  o jogo sem placar some, pendência já conhecida do agente 1).
- Celular: não refeito (largura maior que a tela já é conhecida).

## Fontes

- RSSSF Brasil (as páginas da coleta): https://rsssfbrasil.com/tablessz/sc1960.htm , sc1973.htm , sc1976.htm , sc1982.htm
- Futebol Nacional (resumo do estado e páginas de edição):
  https://futebolnacional.com.br/siteapp/controller.jsp?module=championshipfederationyear&state=SC&country=BR&lang=pt-br
- Wikipédia pt: https://pt.wikipedia.org/wiki/Campeonato_Catarinense_de_Futebol_Masculino ;
  https://pt.wikipedia.org/wiki/Clube_Atl%C3%A9tico_Alto_Vale
- Scripts e saídas: `revisao/BRB/` (`fn_comparar.py`, `terceira.py`, `vices.py`, `consistencia.py`, `saida_*.txt`).

## Perguntas ao Guilherme

- **D-BRB-05:** o Juventus Atlético Clube de Rio do Sul (vice de 1973 e 1976) e o Atlético Alto Vale (1995) são clubes
  diferentes? Recomendação: sim (regra da casa: refundação é outro cadastro); os vices vão para o Juventus.
