# Revisão: Campeonato Tocantinense (`bra-to-1`)

1ª revisão, 23/12/2026 (grupo RC6, prefixo `BRTO1`). Pacote revisado: commit `80872043` ("Coleta: Capixaba (bra-es-1),
Tocantinense (bra-to-1) e Amapaense (bra-ap-1): os 27 estaduais prontos"). Ids `BRTO1-001` a `BRTO1-009` em
`SCRATCH/RC6/achados_BRTO1.csv`; perguntas em `SCRATCH/RC6/decisoes_BRTO1.md`.

**Resumo.** Campeões e vices das 34 edições certos (Bola n@ Área, Federação Tocantinense, Futebol Nacional, Wikipédia en)
e placares quase perfeitos contra o Futebol Nacional (870 de 882; as diferenças são do próprio FN em 1999 e 2000). O erro
alto é o mesmo do Capixaba: **rebaixados que faltam** (2009, 2018, 2020 e 2026, com a regra escrita na página). Mais o
Intercap de 1995 da Série C, que ficaria no cadastro do Paraíso, contra a decisão 3.

## O que foi conferido

- **Pacote:** 34 edições (1993-2026), todas com jogos, 1.874 jogos, 31 clubes, como o recado.
- **Banco e site:** não está no banco local nem no site (`dados/bra-to-1.js` devolve a página inicial).
- **testar_carga:** refeito numa pasta do SCRATCH (apagada): "34 edições, 1874 jogos, 17 clubes novos -> OK".
- **Varredura no pacote** (`revisao/BRES1/varredura_pacote.py bra-to-1`): nada de fase em inglês, clube contra ele mesmo,
  jogo repetido ou 2 jogos no mesmo dia. "Fase fora de ordem" em 2007 (quartas de 06-13/05 depois da terceira fase de
  20/05-17/06): a "Terceira fase" é o quadrangular final, nome só; "data fora dos anos" em 2020 (jogos de 2021, pandemia).

## A. Edições e títulos

- **Campeões:** 34 de 34 certos contra a Bola n@ Área (1993-2024), a lista da Federação Tocantinense (notícia de
  22/01/2022, 1993-2021, cópia do Internet Archive), o resumo do Futebol Nacional e a Wikipédia en. 2025 (Araguaína) e 2026
  (Tocantinópolis) batem com FN e Wikipédia.
- **Vices:** 34 de 34. Só 1993 diverge: a FTF e a Wikipédia pt dão o Gurupi, mas foi turno único e a tabela dá Intercap 2º
  (18 pts) e Gurupi 6º; FN, Bola e Wikipédia en dão o Intercap (`BRTO1-008`, não é erro).
- Amadores de 1989-1992 fora (decisão 1); a Bola e a Wikipédia en os listam à parte.

## B. Classificação, rebaixados e acessos

- `BRTO1-001` (alta): rebaixados que faltam. 2009: "bottom 4 are relegated" (Juventude-TO, Tocantins-TO, Kaburé e
  Ipiranga-TO, que somem em 2010; o regulamento na Bola diz o mesmo); 2018: "a pior equipe da 1ª fase é rebaixada"
  (Paraíso); 2020: "os dois últimos são rebaixados" (Sparta-TO e Atlético Cerrado); 2026: "Palmas e Guaraí foram
  rebaixados". A conferir: 2016, 2019, 2024 (a página diz que caem dois, mas os nomes não fecham com quem some no ano
  seguinte) e 2013-2014 (o regulamento da Bola diz que os dois piores caem; a página não diz).
- Os rebaixados marcados (2008, 2010-2012, 2015, 2021-2023) batem com as marcas "Relegated" das páginas; Palmas (2010 e
  2012), Tocantins Miracema (2015) e Gurupi (2021, 2022) jogam o ano seguinte: rebaixados que voltaram, não conferido.
- `BRTO1-004` (baixa): 2003, Tocantins-TO 6º (só a 1ª fase) acima do Interporto 7º (jogou a 2ª fase), pela classificação geral
  da página, contra a D-02.
- Pontos por vitória: 2 em 1993-1994, 3 desde 1995. Punições (2008, 2010, 2023, 2025) fora da classificação calculada, como nos
  outros estaduais (dito no recado).

## C. Jogos

- **Futebol Nacional** (19 edições: 1993, 1998-2000, 2005, 2007, 2010, 2012, 2014-2023 e 2026, sem as do próprio FN, D-60):
  882 casados, placar 870, data ~866. Por década: 1990s 127, 2000s 223, 2010s 353, 2020s 179. As 10 diferenças de 1999 são
  o FN corrompido (sem o Paraíso EC; "Palmas x Palmas"), e o Intercap 5-0 Interporto de 2000 no FN contradiz o próprio FN
  (o Interporto vai à final): o pacote está certo nos dois.
- **Bola n@ Área** (2002-2015 e 2022): 945 casados, placar 916, data 889. Onde a Bola diverge, o FN dá razão ao pacote em
  quase tudo (2005, 2007, 2015 inteiro, 2022): a Bola troca o Tocantins de Miracema com o Tocantinópolis em 2015.
- `BRTO1-003` (baixa): 2005 Intercap 0-2 Colinas; FN e Bola dão 1-2.
- `BRTO1-007` (baixa): autores "Nome/OG" com tipo normal (2004), "?", "??" e "Deusivan ?p".
- Sem amostra: 1994-1997 e 2001 (o FN tem esses anos "com pendências", sem jogos; a Bola começa em 2002). 2003, 2004 e 2006
  só com a Bola (11 placares diferentes, sem 3ª fonte; a Bola erra muito nos outros anos, não viraram achado); 2008-2014
  batem com a Bola menos 1 placar (2009, Tubarão-TO 0-0 Tocantinópolis; Bola 1-1). Nenhuma série de ida e volta com um jogo só, nenhum jogo em duas temporadas, nenhum jogo só do ogol.

## D. Artilheiros

35 linhas contra FN e Bola: 33 batem. `BRTO1-005` (baixa): 2020 (pacote Afonso 6; FN e Bola dão Thiago Accioli com 5) e
2023 (sem artilheiro no pacote, mas FN e Bola concordam: Everson Bilau e Tony Love, 5).

## E. Clubes

- 31 clubes, nomes únicos (os homônimos com "-TO"). Os do banco (Palmas, Gurupi, Interporto, Araguaína, Tocantinópolis,
  União Atlético, Kaburé, Alvorada-TO, Capital FC, Sparta-TO, Tocantins-TO, Tocantins Miracema, Colinas, Paraíso) têm o
  mesmo nome e cidade.
- **Tocantins:** o mapa da coleta (Miracema; Palmas em 2006-2013; "Atlético" 2002-2005 = Tocantins FC, decisão B) bate com o
  FN ("Tocantins(M)" x "Tocantins") e a Bola ("Tocantins-P"/"Tocantins-M"; em 2002-2004 "Atlético" e "Tocantins" no mesmo
  ano). 2015 (o ogol trocado): o FN confirma os 62 jogos do pacote.
- **Paraíso:** o Paraíso EC de 1999 próprio (decisão A) é coerente com o FN (que não tem o clube e dá a edição corrompida).
  `BRTO1-002` (média): a Série C de 1995 põe o Intercap no cadastro 3293 ("Paraíso"), que aqui é o Paraíso de 2007 em
  diante: contra a decisão 3 (pergunta D1). `BRTO1-006` (baixa): a cidade do "Paraíso" é "Paraíso" (banco e pacote), e não
  Paraíso do Tocantins.
- **União:** o FN usa três códigos (União Araguainense 1993-1996, União Carmolandense 2022-2023, União 2024-2026)
  (`BRTO1-009`, pergunta D2; recomendo manter a decisão 4).
- Escudos: não está no painel; não conferidos.

## F. Painel

Não está no site nem no banco.

## Recado da coleta (item 7)

- Tabelas que não batem de 1999, 2018 e 2023 (W.O. sem gols): é a D-59 (W.O. sem gols; as tabelas contam 1-0 ou 3-0),
  certo; em 2009 os 18 W.O. do Ipiranga estão na Bola como 3-0, os mesmos jogos.
- 2006 e 2001/2005: sem diferença de placar com o FN em 2005 fora o `BRTO1-003`; 2001 e 2006 o FN não tem.
- Identidade dos três Tocantins e dos três clubes de Paraíso: acima (E).

## Perguntas ao Guilherme

- **BRTO1-D1:** Série C de 1995 no Intercap (`rs-to1-intercap`), pela decisão 3? Recomendo sim.
- **BRTO1-D2:** o União de 2022-2026 continua o União Araguainense, apesar dos três códigos do Futebol Nacional? Recomendo
  manter.

## Fontes

- Bola n@ Área: https://www.bolanaarea.com/estaduais_to.htm (edições `estaduais_to_<ano>.htm`; lista e artilheiros
  `estaduais_to_ranking.htm`).
- Federação Tocantinense (lista 1993-2021):
  https://web.archive.org/web/2022/https://www.ftf.org.br/noticia-1878-noticia-campeonato-tocantinense-comeca-hoje-com-3-partidas-conheca-todos-os-campeoes-e-vices-de-1993-a-2021
  (o site atual só carrega por JavaScript).
- Futebol Nacional, resumo do Tocantins:
  https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=7ACFB075A3BA8D48F73A218354F0B5D3D504FCC6EE421F18D169E588569E6AA1&state=TO&country=BR
- Wikipédia en: https://en.wikipedia.org/wiki/Campeonato_Tocantinense; pt: predefinição "Campeões do Campeonato Tocantinense
  de Futebol" (os artigos de cada edição não existem mais).
- RSSSF Brasil (páginas da coleta, só leitura): https://www.rsssfbrasil.com/tablessz/to2003.htm, to2009.htm, to2018.htm,
  to2020.htm, to2026.htm.
- Scripts: `revisao/BRES1/` (os mesmos do Capixaba, com `bra-to-1` como argumento); dados em `revisao/BRTO1/`
  (`bola_jogos.json`, `fn_jogos.json`, `fn_resumo.json`); cache em `data/cache/revisao/BRTO1/`; saídas em
  `SCRATCH/RC6/BRTO1/`.
