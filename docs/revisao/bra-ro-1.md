# Revisão: Campeonato Rondoniense (`bra-ro-1`)

1ª revisão, 23/12/2026. Pacote do commit `fd03943f` (`git log --oneline -1 -- data/coleta/bra-ro-1/pacote`). Ids
`BRRO1-001` a `BRRO1-011` em `achados_BRRO1.csv`; decisão `BRRO1-D1` em `decisoes_BRRO1.md`.

**Resumo.** Campeões das 82 edições certos (as diferenças do Futebol Nacional são outra liga, já tratadas no escopo). Um erro
alto: **8 W.O. escritos "W0-0" (com zero) somem** (1992-1996), e a classificação de 1996 troca o 4º e o 5º. Médios: o título
de 2011 decidido nos pênaltis aparece como empate, as datas da final de 1999, o "Genus 0-3 Ji-Paraná" de 2003 (é o CFA,
pela Bola) e o vice de 1996, que três listas dão ao Ariquemes.

## O que foi conferido

- **Banco e site:** não está no `db/futebol.db` nem no site. Revisão só do pacote: 82 edições, 2.097 jogos, 67 clubes, 1.997
  gols com autor.
- **testar_carga:** OK (82 edições, 2.097 jogos, 49 clubes novos; aviso de 10 sem cidade). Banco de teste apagado.
- **Varredura:** nada de fase em inglês ou jogo repetido; um clube com 2 jogos no mesmo dia (Genus, 17/05/2003:
  `BRRO1-004`); "data fora dos anos" em 1975, 1983 e 1984 (`BRRO1-009`).

## A. Edições e títulos

- **Fontes novas:** Bola n@ Área (almanaque) e Campeões do Futebol (lista de RO). Campeão: 77 sem divergência; as 5 são o
  FN com campeões de Guajará-Mirim (1962, 1965, 1967) ou outro (1974, Marechal Rondon) e 1988 (a Bola e o CdF dizem "não
  houve"; o pacote segue a decisão do escopo). Vice: 65 sem divergência.
- `BRRO1-006` (média, decisão BRRO1-D1): 1996, Cruzeiro (página e Wikipédia) contra Ariquemes (FN, Bola e CdF).
- `BRRO1-007` (baixa): 1967, o FN e a Bola dão Ypiranga de vice, mas de campeonatos diferentes; manter sem vice, com nota.
- A Bola dá vices de 1945-1981 que nenhuma outra fonte tem: ficam sem vice (regra das duas fontes).
- 1998 vice Cruzeiro: Bola e CdF dão Guajará; a página e a Wikipédia, Cruzeiro: ok.

## B. Classificação

- `BRRO1-001` (alta): os W.O. "W0-0" que faltam mudam a classificação de 1996 (Ariquemes 4º na página, 5º no pacote) e as
  tabelas de 1992-1995.
- Ordem pela D-02: sem eliminados de mata-mata fora da ordem da campanha. Rebaixados 14, das marcas das páginas. 1998 com 2
  pontos por vitória (a página): ok.
- `BRRO1-010` (baixa): tabelas publicadas repetidas em 14 temporadas.

## C. Jogos

- **Amostra:** Bola n@ Área 717 jogos (2002-2015, 2021, 2022): placar 702 (W.O. e erros da própria Bola: em 2007 e 2011 o FN
  confirma o pacote), data 633. Futebol Nacional 293 jogos (1985, 1998, 1999, 2000, 2010, 2013, 2016) e mais 143 das edições
  que a coleta copiou: placar 289, data 288. Por década: 1980s 55, 1990s 50, 2000s ~410, 2010s ~450, 2020s ~140. Sem
  amostra: 1945-1984 (FN e Bola sem jogos da era amadora) e 1991-1997 (FN sem jogos).
- `BRRO1-002` (média): pênaltis "(pen. 5-6)" da final de 2011, de 1992 e de 2012 perdidos.
- `BRRO1-003` (média): 1999, a 2ª final em 01/08 (página e FN: 31/10) e a semifinal Genus x Pinheiros em 14/10 (17/10): a
  data está na linha do título ("Second Leg [Oct 31]").
- `BRRO1-004` (média): 2003 "Genus 0-3 Ji-Paraná" (17/05) é Genus 0-3 CFA de 20/04 (Bola; o Ji-Paraná não é do grupo),
  o que resolve a pendência do Genus com 2 jogos no mesmo dia.
- 2000: 29 jogos sem data (o FN só tem parte): limite da fonte. 1975-1976: W.O. e jogos anulados conferidos na página
  (1975: 3 awd, os outros anulados), ok.

## D. Artilheiros

33 edições: 28 conferem com o FN ou a Bola. `BRRO1-005` (média): 2023 por contagem (quatro com 3 gols; FN e Bola: Léo
Mineiro 4), 2025 Ariel 10 (FN 11), 1986 de uma fonte só. `BRRO1-008` (baixa): "Ademir[zinho?]", "Fábio [Fabinho?]" e autores
"?" ou "X/OG".

## E. Clubes

- 67 clubes, nomes únicos. **Genus, Ji-Paraná, Vilhena, Real Ariquemes, Barcelona-RO, Guaporé, Rondoniense, Ulbra-RO,
  Espigão, União Cacoalense, SE Ariquemes, CFA, Jaruense, Pinheiros-RO, Palmares-RO e Gazin Porto Velho EC** com o cadastro
  das Séries C/D e da Copa. **Moto Clube-RO** e **Ferroviário-RO** (Porto Velho) só aqui, com o "-RO": não se juntam ao Moto
  Clube-MT nem ao Moto Club de São Luís, nem aos Ferroviários de outros estados. Ok.
- `BRRO1-011` (não é erro): Real Desportivo = Real Ariquemes (Wikipédia); Jaru FC à parte da AD Jaruense (fundada em
  07/09/1995). Os dois Grêmios e o "Ajax" de 1982: sem fonte nova.

## F. Painel

Não está no banco nem no site.

## Recado da coleta (item 7)

- Tabelas que não batem (42): 1992-1996 são em boa parte os W.O. "W0-0" (`BRRO1-001`); 1985 e 2007-2013 as tabelas
  repetidas (`BRRO1-010`); 2020 W.O. 3-0 nas tabelas (D-59, ok).
- 1991 (fichas do ogol trocadas pelo CORRIGE_OGOL): o CA Vilhenense e o Colorado de Pimenta Bueno da página, ok.

## Perguntas ao Guilherme

- **BRRO1-D1:** vice de 1996, Cruzeiro (como está) ou Ariquemes? Recomendo manter o Cruzeiro, com nota.

## Fontes

- RSSSF Brasil: https://www.rsssfbrasil.com/tablesr/ro1992.htm a ro1996.htm, ro1999.htm, ro2003.htm, ro2011.htm, ro2012.htm,
  rotops.htm (as de 1998 e 1999 só no Internet Archive, cópias da coleta)
- Futebol Nacional, resumo de RO: https://futebolnacional.com.br/siteapp/controller.jsp?module=summary&lang=pt-br&name=4417C93FB01B00B4608333C5F334D253553CA9050E9CC23B0FEAEDE47F31DD18&state=RO&country=BR
- Bola n@ Área: https://www.bolanaarea.com/estaduais_ro.htm, estaduais_ro_2003.htm e estaduais_ro_ranking.htm
- Campeões do Futebol: https://www.campeoesdofutebol.com.br/rondonia.html
- Wikipédia pt: https://pt.wikipedia.org/wiki/Real_Ariquemes_Esporte_Clube, Associa%C3%A7%C3%A3o_Desportiva_Jaruense
- Scripts: `revisao/BRDF1/` (comuns, com o slug como argumento); saídas em `revisao/BRRO1/`.
