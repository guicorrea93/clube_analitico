# Revisão: Campeonato Sul-Mato-Grossense (`bra-ms-1`)

1ª revisão, 23/12/2026. Pacote do commit `e5da83b3` (`git log --oneline -1 -- data/coleta/bra-ms-1/pacote`; o anterior,
`97a67fcc`, é a coleta). Ids `BRMS1-001` a `BRMS1-008` em `achados_BRMS1.csv`; decisão `BRMS1-D1` em `decisoes_BRMS1.md`.

**Resumo.** Campeões das 48 edições certos; vices certos menos a dúvida nova de 1986 (duas listas dão o Corumbaense).
Nenhum erro alto. Médios: a ordem dos eliminados no mata-mata de 2000 e 2011 (o RC5-014 de novo), a 1ª fase de 1999 (13
placares diferentes do Futebol Nacional, sem tabela) e um placar de 2005. O 2026 novo bate com o Futebol Nacional.

## O que foi conferido

- **Banco e site:** não está no `db/futebol.db` nem no site (`dados/bra-ms-1.js` devolve a página inicial). Revisão só do
  pacote: 48 edições, 3.515 jogos, 66 clubes, 2.432 gols com autor.
- **testar_carga:** OK (48 edições, 3.515 jogos, 43 clubes novos; aviso de 6 sem cidade). Banco de teste apagado.
- **Varredura:** nenhuma fase em inglês, jogo repetido ou campeão fora do 1º; um clube com 2 jogos no mesmo dia (EC
  Aquidauana, 03/05/1987, já na pendência da coleta); "fase fora de ordem" em 1985, 1998 e 2003 é o calendário das
  páginas.

## A. Edições e títulos

- **Fontes novas:** Bola n@ Área (almanaque) e Campeões do Futebol (lista do MS); a coleta usou RSSSF, Wikipédia e o resumo
  do FN. Campeão: 48 de 48 (o CdF só escreve "Naviraíensae" em 2009). Vice: 45 sem divergência.
- `BRMS1-001` (média, decisão BRMS1-D1): 1986, vice Comercial (Wikipédia) contra Corumbaense (Bola e CdF). As mesmas duas
  listas erram 1985 e 1987, que têm finais na página; recomendo manter.
- 1984 só com o pódio e 1987 com o vice da página (Corumbaense): decisões de 22/12, ok.
- **MS 2026** (página nova, `e5da83b3`): 55 jogos, iguais aos do Futebol Nacional nos placares e nas datas; Operário x
  Corumbaense 2-1 (18/03). Ok.

## B. Classificação

- `BRMS1-002` (média): 2000 e 2011, eliminados na semifinal e nas quartas pela pontuação da fase de mata-mata, não da
  campanha (D-02; é o RC5-014, aberto, no código copiado).
- Rebaixados: 27, das marcas da página (2003-2022). Pontos por vitória 2 até 1994, 3 desde 1995. Sem punições.
- `BRMS1-007` (baixa): tabelas publicadas repetidas em 17 temporadas.

## C. Jogos

- **Amostra:** Bola n@ Área 1.419 jogos (2002-2015, 2020-2022): placar 1.388 (quase todas as diferenças são W.O., que a Bola
  dá 3-0 e o pacote "awd", D-59), data 1.350. Futebol Nacional 810 jogos (1979, 1980, 1998, 1999, 2000, 2007, 2010, 2012,
  2018): placar 791, data 785. Por década: 1970s 45, 1980s 67, 1990s 265, 2000s ~620, 2010s ~650, 2020s ~150 (mais 2026 = FN).
  Sem amostra: 1981-1997 menos 1998 (FN sem jogos).
- `BRMS1-003` (média): 1999, 13 placares da 1ª fase diferentes do FN e 5 jogos a menos; a final com 2 jogos (FN: 3). Lista em
  `revisao/BRMS1/ms1999_fn_x_pacote.txt`.
- `BRMS1-004` (média): 2005 Maracaju 1-2 Operário (FN e Bola; o pacote tem 1-3 da página).
- `BRMS1-005` (baixa): as duas finais de 1997 sem data, que estão na linha do título da página.
- `BRMS1-008` (não é erro): os 2 jogos de 2018 que o FN tem e o pacote não estão "[Cancelled]" na página.
- 2013 (mata-mata pelo ogol): os 14 jogos batem com o FN (a coleta conferiu) e com a Bola. 1983 (fase final do 1º turno):
  os jogos são os da página, que imprime a tabela antes e depois; ok.

## D. Artilheiros

45 edições: 45 conferem com o FN ou a Bola. `BRMS1-006` (baixa): autores "??", "?", "?p" e gols contra "/OG" como gol normal
(2004, 2005, 2009, 2015).

## E. Clubes

- 66 clubes, nomes únicos. **Operário:** o de Campo Grande é o "Operário-MS" do banco (Séries A-D, Copa, Mato-Grossense);
  o Operário de Dourados é o mesmo cadastro do Mato-Grossense; nenhum se mistura com o Operário-PR (Ponta Grossa) nem com
  o Operário-MT (Várzea Grande). **Comercial:** "Comercial-MS" = o do banco (Campo Grande); o de Ponta Porã e o de Jardim à
  parte. **CENE** (= Nova Esperança 2000-2001) e **Ivinhema** (o de 2006) com o cadastro das Séries C/D e da Copa. Os
  Ivinhemas antigos (1994, 1998, 2001-2003) separados: sem fonte nova que os junte. Ubiratan, Corumbaense, XXI de Abril,
  SERC, Águia Negra, Novoperário: mesmo cadastro do banco.
- Nomes com o ano ("Ivinhema FC 1994", "Naviraiense 1994", "Costa Rica 1998"): únicos, mas feios na tela; fica para a
  coleta escolher o nome de época.

## F. Painel

Não está no banco nem no site.

## Recado da coleta (item 7)

- Tabelas que não batem (28): 2001, 2007 e 2012 são em boa parte as tabelas repetidas (`BRMS1-007`); 2011 o grupo B com o
  rótulo do A.
- 1988 (vitórias sem placar como awd): 5 na página, 5 no pacote, ok. 1ª fase de 1999: `BRMS1-003`.

## Perguntas ao Guilherme

- **BRMS1-D1:** vice de 1986, Comercial (como está) ou Corumbaense? Recomendo manter o Comercial, com nota.

## Fontes

- RSSSF Brasil: https://www.rsssfbrasil.com/tablesfq/ms1997.htm, ms1999.htm, ms2005.htm, ms2011.htm, ms2018.htm
- Futebol Nacional, resumo do MS: https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=928DB36C5B0DB0A40FB03C1E349DC55B29E0FE6873E567001A089A12723CC367&state=MS&country=BR
- Bola n@ Área: https://www.bolanaarea.com/estaduais_ms.htm e estaduais_ms_ranking.htm
- Campeões do Futebol: https://www.campeoesdofutebol.com.br/mato_grosso_do_sul.html
- Scripts: `revisao/BRDF1/` (comuns, com o slug como argumento); saídas em `revisao/BRMS1/`.
