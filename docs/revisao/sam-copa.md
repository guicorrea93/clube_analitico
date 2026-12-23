# Revisão: copa de Samoa (`sam-copa`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo das copas pequenas da Oceania, prefixo `SAMC`. São 4 achados: 2 baixos abertos e 2
`nao-e-erro`. Não há pergunta ao Guilherme. Revisei o pacote do commit ff23b43e (22/12, "Coleta Oceania: copa de Samoa
(sam-copa)"), o último em `data/coleta/sam-copa/pacote`.

**A sam-copa não está no banco nem no site.** O `db/futebol.db` não tem a competição. O endereço
https://clubeanalitico.pages.dev/dados/sam-copa.js devolve a página inicial. Nada está no ar.

**Resumo.**
- **Títulos.** Os 4 campeões, os 3 vices e os 3 placares de final da Samoa Cup (2009/10 a 2014) batem com a Wikipédia en, que a
  coleta não usou. De 1997 a 2005 só a RSSSF tem a copa.
- **O que está certo.** O pacote segue o escopo aprovado. 2005 está sem campeão (D-31). Os W.O. de verdade ("w/o", "awd") estão
  certos.
- **Defeitos.** São dois, os mesmos das outras copas:
  - "bt"/"lt" gravado como W.O., inclusive na final de 1999 (SAMC-001);
  - as edições só com o campeão estão sem linha na classificação (SAMC-002).

## Pacote
- **Números.** Os da ficha batem com os CSVs: 9 edições, 58 jogos, 211 gols e 22 clubes (2 novos: Mynas Aele e EFKS Sinamoga).
- **Teste de carga.** "9 edições, 58 jogos, 2 clubes novos -> OK".
- **Varredura.** Saída em `revisao/SAMC/varredura.txt`. Não achou nenhum defeito. Os avisos que deu:
  - 2005 sem classificação: é a D-31, está certo;
  - Konica x Cruz Azul duas vezes em 2005: é o jogo que terminou empatado sem pênaltis, por causa da escuridão, e foi repetido.
    Está certo;
  - "pontos != V*2+E": é a falta de `pontos_vitoria` nas edições de mata-mata. Está certo.

## A. Edições e títulos
- **2ª fonte.**
  - Wikipédia en ("Samoa Cup" e "2010/2011/2013/2014 Samoa Cup"): 2010 Kiwi 3-1 Moaula United, 2011 Moaula United 5-2 Kiwi,
    2013 Lupe ole Soaga 2-1 Kiwi e 2014 Kiwi. Tudo bate;
  - a federação (footballsamoa.ws), que a coleta já usou, confirma 2010 e 2013;
  - 1997, 1998, 1999, 2002 e 2005: só a RSSSF. Não achei 2ª fonte (o Samoa Observer não tem arquivo dessa época na busca).
- **Champ of Champs 2000-2003 (item 7 do recado).** Ficou fora pelo escopo aprovado em 22/12 e vai para a fase 4. A lista da
  RSSSF não traz nada novo (**SAMC-003**, `nao-e-erro`).
- **Nomes das temporadas.** "2009/10", "2010/11" e "2012/13" são as temporadas da liga. A final de cada uma é de 22/05/2010,
  16/04/2011 e 15/06/2013, os anos que a Wikipédia usa. Está coerente com a sam-1.

## B. Classificação e fases
- **Fases.** 1999: 1ª fase, quartas, semifinal e final. 2005: 1ª fase, 2ª fase e fase intermediária, sem campeão. 2009/10:
  grupos (2 de 6), semifinais e final; a Plate e a Bowl ficam de fora. A classificação segue a fase alcançada (D-02).
- **Grupos de 2009/10.** O grupo A fecha com a tabela da RSSSF (Kiwi 4-1-0, 13-5, 13 pontos). O USP e o Central United foram
  excluídos, e os resultados deles valem para os adversários; os 4 "awd" estão no pacote. Está certo.
- **SAMC-002:** 1998, 2002 e 2014 estão sem nenhuma linha na classificação. A regra da D-31 na Oceania é uma linha; a tuv-copa
  faz assim.

## C. Jogos, datas, W.O.
- **SAMC-001:** em 1999, os 4 jogos das quartas e a final estão como "W.O.". A RSSSF diz "bt"/"lt", vitória sem placar.
- **1997.** A final foi abandonada com 3-2 e a taça dada ao Kiwi. Está como "awd" sem placar; aceitável.
- **1999, semifinal.** O jogo foi abandonado com 2-0 e o Moaula foi à final. Está como "awd"; aceitável.
- **2005 (item 7 do recado).** O "Lupe ole Soaga w/o Vaivase-tai (?!)" contradiz o Vaivase-Tai na 2ª fase. É a própria RSSSF que
  marca a dúvida, e não há 2ª fonte (**SAMC-004**, `nao-e-erro`).
- **Datas.** As da 5ª rodada de 2009/10 ("Mar 4-6") ficaram vazias, sem inventar dia. Está certo.

## D. Autores e artilheiros
- **Autores.** Só 4 jogos de 2009/10 têm autores, no `gols_texto`, e eles batem com a página.
- **Artilheiros.** Não há nenhum. Está certo.

## E. Clubes
- **Lista.** São 20 clubes da sam-1 (mesmo cadastro) e 2 novos: o EFKS Sinamoga, separado do OSM Sinamoga (jogaram a mesma
  rodada), e o Mynas Aele (também na 2ª divisão de 2005). Os nomes da fonte estão mapeados certo: Strickland Brothers = Lepea,
  Goldstar Sogi = Sogi e Toafuafua = Togafuafua.
- **Homônimos.** Nenhum em outro país. O "Central United" e o "Cruz Azul" já levam "(Samoa)".

## F. Telas
- A competição não está no site.

## Fontes
- **Nova:** Wikipédia en (Samoa Cup e as páginas por ano); copia a RSSSF, mas é uma 2ª listagem.
- **Testada sem resultado:** a busca no Samoa Observer não achou nada.
