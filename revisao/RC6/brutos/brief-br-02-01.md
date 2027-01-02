# Reconferência Brasil (02/01/2027): o parecer de 02/01 (518a58421)

Siga o roteiro projeto/revisao/RC6/brutos/brief-br-30-12-c.md (regras, pastas, saídas, fontes, formato), com estas trocas.
Hoje é 02/01/2027. Faça o trabalho VOCÊ MESMO, sem lançar subagentes. Nada de bancos de teste.

- **Pacote no commit 518a58421.** **Base da regressão = o site** (f0a64d701 para as 22 recarregadas; 6121ddd97 para am, ba, ma, mg,
  pa, rs, sc, se; dfd9b513 para rn) **e o 596e7d9d7** (o que a revisão viu), para separar o que é novo.
- O que a coleta diz: o fim de docs/coleta/pedidos.md, seção "Parecer da revisão de 02/01/2027". O que ela recebeu:
  docs/revisao/recado-rc6-2026-12-15.md, "Agente 2, coleta Brasil (02/01/2027)". Decisões até D-320; em especial D-295, D-296,
  D-306, D-307, D-319.
- Entrada: SCRATCH/RC6/abertos_<G>.csv. Saídas: reconf_<G>.csv (uma linha por id) e novos_<G>.csv; decisoes_<G>.md só se houver
  escolha do Guilherme.
- Campeões e vices: nenhum pode mudar. A coleta diz: 55 terceiros diferentes do site (18 desta rodada, todos com id: AL 2007, AP
  1976, BA 2006, CE 2024, MA 1986, PA 2007, PB 1999, PB 2013, PI 1961, PR 1981, RJ 2022, RO 1975, RO 1997, RS 2001, SC 1951, SC 1995,
  SE 1953, SE 2013; os outros 37 iguais ao 596e7d9d7); rebaixados: nenhum muda contra o 596e7d9d7 (SC 1995: Imbituba, Tupy e Sombrio).
  **Antes de tudo, faça a comparação do 3º de TODAS as edições contra o site e contra o 596e7d9d7**: toda troca com id ou decisão.

## Grupos
- **BR32 (jogos, autores e notas, todas as 27 e as nacionais):** RC5-570 (os 79 gols de volta: Série C 2021/2022, SP 2014/2018/2025,
  A2 2014, BA 2013, PI 2004; nenhum "og] Fulano"), RC5-509 e RC5-571 (o texto de outro jogo sai; os 4 jogos com autores colados;
  RJ 1991 e PR 2024 de volta), RC5-572 (os rodapés da Copa e de RS 2008, PE 1979, CE 2000), RC5-573, RC5-574 (PR 1941 a volta da
  final; RJ 1971 e 1973 os não jogados saem), RC5-575, RC5-576, RC5-577 (em parte: os não feitos têm motivo verdadeiro?), D-307 (os 4
  anulados saem; os 8 ficam). Os 9 jogos que perdem "gols" que eram datas ou rodapés: nenhum autor certo perdido? Os "[cancelled]"
  fora da D-307 (GO 1982-0131, PB 1932-0015 e 0017, PB 1933-0043, PB 1983-0199): o que são pela página? A lista de partida_id
  contra o site de HOJE, liga por liga (para o agente 1). A regressão de jogos (entraram, saíram, placar, data; clube com 2 jogos no
  dia); RJ 1924 LMDT os 3 W.O. novos.
- **BR33 (a ordem: isento e turnos):** RC5-579 (o isento só pela fase, sem rótulo de grupo; desempate não é fase pulada: CE 2024,
  RO 1997, AP 1976; a lista grupo_misto "igual ao 596e7d9d7"), RC5-578 (RS 2000 e 2001: a "Fase classificatória" com os byes),
  RC5-580 (SC 1995), RC5-581 (SC 1951), RC5-582 (PR 1981), RC5-584 (ES 1977, D-306), RC5-583 (PA 2016, não feito: motivo verdadeiro?).
  PB 1999 (as quartas de cada turno). PB 2013, SE 2013, PA 2007 (isentos, D-295): certo? As outras ordens que mudam sem mudar o 3º
  (MG 1954, MG 1958, ES 1995, MS 2017, PE 2010, PR 1941, RJ 1924 LMDT, RJ 1973): cada uma com id ou decisão?
- **BR34 (a tabela final da página):** RC5-517, 585, 587 (a regra nova: a tabela só vale com o campeão em 1º, nunca no modelo
  PTS/AVG; antes do último jogo só quando os jogos de cada clube são os da campanha: RJ 2022, RN 1997, BA 2006, PA 2021), RC5-586
  (BA 2011, MA 2013), RC5-588 (AL 2007, PI 1961, RO 1975, SE 1953, MA 1986: as linhas da página "corrigidas pelos jogos" na PI 1961 e
  RO 1975: a correção é razoável e tem nota?), RC5-482, 483, 490 (PR 1941 Jacarezinho 3º: o clube que a tabela não traz fica acima;
  certo pela D-02?). Com a regra nova "campeão em 1º": alguma tabela certa em que o campeão não é o 1º (ex.: campeão por final) caiu?
  Amostra de 30 edições com tabela da página contra a página.

## Resposta final (curta, em português)
Por grupo: ids corrigidos/abertos (um a um); campeões, vices, terceiros e rebaixados que mudaram contra o site e com que
autorização; regressões; achados novos por gravidade; por liga, pode ser recarregada pelo 518a58421? Caminhos dos CSVs. No fim,
apague SCRATCH/RC6/<G>/.
