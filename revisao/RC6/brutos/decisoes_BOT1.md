# Decisões para o Guilherme: Campeonato Botsuanês (`bot-1`), 1ª revisão (16/12/2026)

### BOT1-D1 1999 (mini liga de transição): conta como título?
- **Hoje:** a 1999 entra como edição, com o título do Mogoditshane Fighters e a nota da RSSSF ("this title may not be
  official"). A coleta escreveu que isso foi "decisão do Guilherme, 16/12, opção A". Essa decisão não está registrada em
  `docs/revisao/decisoes-guilherme.md` nem em `docs/coleta/pedidos-africa.md`, só no COMECE-AQUI da coleta.
- **Opções:**
  - A) manter como está: título com a nota. É o que fazem a lista da RSSSF e as 5 Wikipédias (Mogoditshane com 4 títulos).
  - B) edição não oficial pela D-10: entra com aviso e sem título. O Mogoditshane fica com 3 títulos.
- **Prova:**
  - https://www.rsssf.org/tablesb/botschamp.html ("[*1] includes 1999 transitional mini league without
    promotion/relegation; this title may not be official");
  - https://www.rsssf.org/tablesb/bots99.html (turno único, 11 jogos por clube, "no relegation");
  - prova nova: na Liga dos Campeões da CAF de 2000 o Botswana foi representado pelo Notwane FC, campeão de 1998, e não
    pelo Mogoditshane: https://en.wikipedia.org/wiki/2000_CAF_Champions_League ("Notwane FC|BOT"). Isso indica que a
    federação não tratou a mini liga como o campeonato.
- **Recomendação:** A, com a nota. Todas as listas contam o título, e a própria RSSSF o soma. A prova da CAF não basta para
  tirá-lo. Se o Guilherme preferir a D-10, a opção B custa uma linha em `coleta/bot-1/edicoes.py`.
- **Ids:** BOT1-017.

### BOT1-D2 2003/04: como mostrar a classificação, se a página só tem a tabela "reportada"?
- **Hoje:** a classificação é a "Reported Table" (20 a 22 jogos por clube), com o campeão BDF XI (38 pts) e o vice Police
  XI (33) puxados para 1º e 2º. Fica assim:
  - o TASC em 3º, com 39 pts;
  - o Jwaneng Comets em 9º e "rebaixado", acima de três clubes que não caíram (TAFIC, Prisons XI e Centre Chiefs).
- **Opções:**
  - A) classificação incompleta, como em 1994:
    - 1º BDF XI e 2º Police XI;
    - no fim, os dois da repescagem: Jwaneng Comets (rebaixado) e Mochudi Centre Chiefs (ficou);
    - os outros 8 sem posição, com os números da tabela reportada na observação.
  - B) a tabela reportada na ordem da página (TASC 1º), com o campeão e o vice só marcados. Isso contraria a regra
    "campeão em 1º".
  - C) como está.
- **Prova:** https://www.rsssf.org/tablesb/bots04.html, onde a página diz:
  - "Reported Table (progressed with known results since May 10)";
  - "Champions: Botswane Defence Force / Runners-Up: Police XI / Relegation Playoff: Comets, Centre Chiefs";
  - "obviously there must be a mistake in either Comets' or TAFIC's record".
- **Recomendação:** A. É o único jeito de não mostrar uma ordem que a fonte não tem.
- **Ids:** BOT1-003.
