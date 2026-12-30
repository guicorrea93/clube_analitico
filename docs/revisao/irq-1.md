# Revisão: Campeonato Iraquiano (`irq-1`)

Data: 30/12/2026 (1ª revisão). Revisor: grupo IRQ1. Revisei o pacote **do commit 163fa383c** (25/12, "pendências de
fonte: 1979/80 e 1989/90 pela RSSSF, pares de mando pela matriz, autores; D-228 em 396 jogos"), lido por `git show`
(`git log -1 origin/main -- data/coleta/irq-1/pacote`), não do disco.

Achados com prefixo `IRQ1`: 15 no total.
- 1 alto, 7 médios, 4 baixos abertos e 3 `nao-e-erro`.
- Perguntas ao Guilherme: nenhuma.

**Resumo.**
- **O que está certo:** os 47 campeões, 47 vices e 47 terceiros, contra a lista da Wikipédia en (que tem campeão,
  vice e 3º). As 6 edições sem campeão estão sem vice (D-31). **1979/80 e 1989/90**, com os ids novos: 314 de 314 jogos
  iguais à lista da RSSSF, lida por um leitor meu. A identidade dos clubes está certa, e nenhum nome colide com outro
  país.
- **Erros sérios:**
  - **IRQ1-001 (alto):** 8 rebaixados a mais em 2006/07 e 2008/09. Nesses anos a RSSSF diz "eventually no
    relegation".
  - 3 rebaixados sem marca, que perderam a repescagem (IRQ1-002).
  - 2024/25: o jogo dado (awd) caiu também no outro jogo do par (IRQ1-003).
  - 2025/26: faltam 9 jogos e há 2 placares errados. O transfermarkt tem os 9, e com eles a tabela fecha 20 de 20
    (IRQ1-004).
  - 16 placares que a matriz da Wikipédia fecha e o pacote não (IRQ1-005).
  - 1994/95: o 11-0 foi lido como 1-0 (IRQ1-006).
  - 71 jogos com o ano errado em 2012/13 e 2016/17 (IRQ1-007).
  - 13 pares de 1974/75 e 1975/76 com o mando errado num dos jogos (IRQ1-008).
- **No ar:** nada. A `irq-1` não está no banco local nem no site.

## Pacote (números da ficha)
- **Números:** 53 edições, 14.244 jogos, 6.746 gols com autor, 80 clubes, 1.015 linhas de classificação e 1.088 de
  tabelas publicadas. Conferem com os CSVs do commit.
- **Varredura de tela** (`revisao/IRQ1/varredura_pacote.py`, cópia da QAT1; saída `varredura.txt`).
  - "mesmo mando repetido": 351 avisos, quase todos de 1986/87 e 1992/93 (quatro e três turnos: normal). Os outros
    estão na IRQ1-008.
  - "pontos fora de ordem": nas temporadas em fases (IRQ1-012).
  - 1988/89, "pontos != V*pv+E": o grupo de Bagdá dá 3, 2 ou 1 ponto por vitória. Já explicado pela coleta.
  - "clube 2 jogos no mesmo dia": 1977/78, 2004/05 e 2007/08, como na RSSSF (o desempate de 2007/08).
  - 1993/94: a seleção Iraq U-19 joga e não está na classificação (IRQ1-009).
- **D-228:** os 396 jogos com "data entre" estão sem data (0 com data).

## A. Edições e títulos
- **Campeões, vices e 3ºs (`revisao/IRQ1/campeoes.py`):** comparei com a Wikipédia en "List of Iraqi football
  champions", que tem campeão, vice e 3º. Bateram 51 de 51 (as 47 com campeão e 4 abandonadas). 1999/00 conferida
  à mão.
- **Edições sem campeão:** a "2020" (jan-jun de 2020) é uma edição à parte só na lista da RSSSF ("2020 abandoned").
  A Wikipédia en só tem "2019–20 Cancelled". A coleta segue a RSSSF e põe as duas sem campeão e sem vice (D-31). Ok
  (IRQ1-013, `nao-e-erro`).
- **Desempates e finais:** conferi a final e a disputa do 3º lugar das temporadas em fases (2004/05 a 2010/11,
  2014/15, 2015/16) pelo pódio da Wikipédia. Ok.

## B. Classificação, rebaixados e acessos
- **Tabela dos jogos x tabela final** (`revisao/IRQ1/consistencia.py`): conferi todas as temporadas de fase única.
  As que não fecham têm causa: jogos que faltam na fonte (1977/78, 1991/92, 2001/02, 2002/03, 2011/12) ou erro do
  pacote (IRQ1-003 a 006 e IRQ1-010).
- **Rebaixados:** comparei as marcas com a presença na temporada seguinte e com as notas da RSSSF.
  - **IRQ1-001 (alta):** 2006/07, 3 rebaixados a mais (Al-Adala, Al-Furat, Kirkuk). 2008/09, mais 5 (Al-Etisalat,
    Al-Hudood, Diyala, Karbalaa, Maysan). A RSSSF diz "eventually no teams were relegated" e "eventually no relegation
    took place", e todos jogaram a temporada seguinte.
  - **IRQ1-002 (média):** 3 rebaixados sem marca, todos 18º e perdedores da repescagem: 2020/21 Al-Sinaat
    Al-Kahrabaiya, 2024/25 Naft Al-Basra e 2025/26 Amanat Baghdad. O leitor não marca a linha "Relegation Playoff"
    (mesmo defeito da UZB1-012).
- **IRQ1-009 (baixa), campanhas juntas:** em 1993/94 a linha do Babil inclui a da seleção sub-19 ("includes record").
  Em 1992/93 os 5 clubes substituídos depois da rodada 46 ficam sem linha. Fica a linha da página (D-74), com uma nota.
- **IRQ1-010 (baixa):** 1979/80 Al-Sinaa. A RSSSF dá 6-10-6, mas os jogos e a Wikipédia dão 7-8-7 (os mesmos 22
  pontos).
- **IRQ1-012 (baixa), ordem: D-263/D-268:** nas temporadas em fases, os eliminados estão pela posição no grupo e pelos
  pontos somados. Exemplo: 2005/06, Samarra (25 pontos) acima de Karbalaa (32) no mesmo grupo e na mesma fase. Campeão,
  vice e rebaixados não mudam.

## C. Jogos
- **1979/80 e 1989/90 (ids novos)** — `revisao/IRQ1/lista_pares.py`, um leitor meu da lista "[d1, d2] A s1 s2 B":
  - 132 de 132 e 182 de 182 jogos iguais ao pacote (data, mando e placar).
  - O 2º placar é do ponto de vista do 1º clube. Essa leitura fecha a tabela da RSSSF em 11 de 12 e 14 de 14 linhas;
    a outra leitura não fecha nenhuma.
  - Locais e "date ?" conferidos. Nenhum arquivo do pacote usa os ids antigos.
  - Os 22 pares com o mando trocado na matriz de Ali Al-Sabti ficam pela RSSSF, que dá o mando e as datas (IRQ1-014,
    `nao-e-erro`).
- **IRQ1-003 (média), 2024/25:** o Naft Al-Basra x Al-Najaf da rodada 11 (10/12/2024) foi 0-0, pela RSSSF e pelo
  ogol. O pacote pôs nele o 0-3 dado (awd) do jogo da rodada 33. Com 0-0, a tabela fecha.
- **IRQ1-004 (média), 2025/26:** faltam os 9 jogos que o ogol marca "DA". O transfermarkt, já baixado pela coleta,
  tem os 9. Há também 2 placares errados (Al-Shorta 1-1 Al-Naft e Naft Maysan 0-3 Al-Shorta) e 1 mando trocado
  (Newroz x Naft Maysan). Com as correções, a tabela da RSSSF fecha 20 de 20 linhas; hoje fecha 7
  (`revisao/IRQ1/t2026.txt`).
- **IRQ1-005 (média):** 16 placares em que a matriz da Wikipédia fecha a tabela da RSSSF e o pacote não:
  - 1999/00: 13 placares (de 13 para 26 de 26 linhas);
  - 1996/97: 2 (de 12 para 16 de 16);
  - 1991/92: 1 (Al-Minaa x Al-Salam).
  - Teste em `revisao/IRQ1/wiki_fecha.py`.
- **IRQ1-006 (média):** 1994/95, Al-Ramadi 11-0 Kirkuk. O leitor da tabela de confrontos cortou o "11-0" para "1-0".
- **IRQ1-008 (média):** 13 pares de 1974/75 e 1975/76 com o mesmo mandante e o mesmo placar nos dois jogos. A matriz
  dá um jogo em cada mando, mas o código pula o par quando "os dois batem". Há mais 9 pares para conferir em
  temporadas de lista com mando (`revisao/IRQ1/mando_matriz.txt`).
- **Amostra independente:** não existe fonte nova para antes de 2018. O kooora antigo saiu do ar, o goalzz dá 404 e o
  globalsportsarchive redireciona, e as matrizes en/ar vêm do mesmo arquivo de Ali Al-Sabti. A conferência possível
  foi a tabela da RSSSF contra os jogos, em todas as temporadas, e o transfermarkt em 2025/26.

## D. Datas, gols e artilheiros
- **IRQ1-007 (média), ano errado:**
  - 2012/13: 46 jogos de agosto e setembro (a maioria das rodadas 31 a 34) estão em 2012; o certo é 2013.
  - 2016/17: 25 jogos das rodadas 36 a 38 estão em 2016-08; o certo é 2017-08.
  - Causa: `ler_rsssf.JANELA` não tem essas duas temporadas.
  - Teste: `revisao/IRQ1/datas.py` e a ordem das rodadas.
- **Gols:** nenhum gol a mais que o placar e nenhum autor com lixo cp1252. 19 gols sem minuto.
- **Artilheiros (D-75):** os 5 do pacote têm duas fontes. **IRQ1-011 (baixa):** em mais 24 temporadas, de 1975/76 a
  2004/05, a lista da RSSSF e a Wikipédia en dão o mesmo artilheiro com os mesmos gols (`revisao/IRQ1/artilheiros.txt`).

## E. Clubes
- Identidades (IRQ1-015, `nao-e-erro`):
  - Al-Rasheed ≠ Al-Karkh pela D-29 a: o Al-Karkh é de 1963 e recebeu a vaga do Al-Rasheed dissolvido em 1990.
  - Amanat Baghdad = Al-Baladiyat = Al-Amana = Nadi Baghdad (trocas de nome).
  - Al-Quwa Al-Jawiya = Al-Tayaran, Al-Etisalat = Al-Bareed e Al-Talaba = Al-Jamiaa, todas confirmadas pelas notas da
    RSSSF.
- `revisao/IRQ1/nomes.py`: nenhum dos 80 nomes colide com o banco nem com clube de outro país nos pacotes.
- Escudos: a liga não está no banco, então não há escudos para olhar.

## F. Painel
- A liga não está no banco nem no site. Não há telas para conferir.

## Perguntas ao Guilherme
- Nenhuma.

## Fontes
- RSSSF: https://www.rsssf.org/tablesi/iraqchamp.html e as páginas das temporadas (cópias da coleta em
  `data/coleta/irq-1/rsssf/`).
- Wikipédia en: https://en.wikipedia.org/wiki/List_of_Iraqi_football_champions e https://en.wikipedia.org/wiki/Al-Karkh_SC
  (cache em `data/cache/revisao/IRQ1/`).
- Matrizes dos artigos das temporadas (cópias da coleta em `data/coleta/irq-1/wikipedia/temporadas/`).
- transfermarkt, calendário da IRQ1 de 2025/26: `data/coleta/irq-1/transfermarkt/gols_2025.json`.
- Testadas e sem uso: goalzz (404), globalsportsarchive (redireciona), soccerway (307).
