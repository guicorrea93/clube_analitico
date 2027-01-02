# Decisões para o Guilherme: AS29 (reconferência de 02/01/2027, 2ª; cam, oma, kuw, bhr, tkm)

## AS29-D1 (kuw-1 2020/21): Al-Yarmouk e Al-Tadamon, que caíram e voltaram pelo acesso, ficam com a marca de rebaixado?

- **O caso:** em 2020/21 a liga teve uma fase de classificação com 15 clubes. Os 10 primeiros jogaram a Premier League e os 5
  últimos (11º ao 15º) jogaram a "First League", a 2ª divisão, na mesma temporada (RSSSF kuw2021). Na First League o Al-Tadamon
  e o Al-Yarmouk subiram ("Promoted") e jogam a 1ª divisão de 2021/22. O Burgan, o Al-Jahra e o Al-Sulaibikhat não subiram:
  estão marcados como rebaixados, e isso está certo.
- **O que mudou:** o site (98d61c848) tem os dois sem a marca, com a nota "caiu na fase de classificação e voltou pela First
  League". Foi a sugestão da 1ª revisão (KUW1-003), e a reconferência de 02/01 a aceitou. No 246ac1a65 a coleta pôs a marca nos
  dois e citou a D-319.
- **Por que é uma pergunta:** a D-319 fala do clube que caiu e **ficou** na 1ª divisão porque outro desistiu ou foi excluído. Estes
  dois não ficaram assim: jogaram a 2ª divisão e subiram por ela. Nenhuma decisão cobre este caso. E a mesma liga tem o mesmo
  desenho em 1999/00 (RSSSF kuw00: "First Division (Relegation Playoff)", "Promoted: Al-Arabi and Al-Nasr"). Ali o pacote deixa
  o Al-Arabi e o Al-Nasr sem a marca.
- **A)** Sem a marca, com a nota "caiu para a First League na fase de classificação e subiu por ela; joga 2021/22". É como o
  KUW1-003, como 1999/00 e como o site hoje.
- **B)** Com a marca nos dois e também no Al-Arabi e no Al-Nasr de 1999/00. A regra seria: quem jogou a 2ª divisão na temporada
  conta como rebaixado, mesmo que tenha subido de novo. Nesse caso, tirar o "(D-319)" da nota.
- **Recomendação: A.** O clube termina a temporada na 1ª divisão pelo próprio resultado, não pela vaga de outro. A opção A mantém
  a kuw-1 igual de um ano para o outro, segue o que a revisão já tinha aceitado e não muda o que está no site. A marca de hoje
  vem de uma leitura da D-319 que vai além do texto dela.
- **Efeito:** só os rebaixados de 2020/21 (em A, nenhum rebaixado muda contra o site). Nenhum campeão, vice ou 3º muda.
  Recarga da kuw-1: se a resposta for A, pelo 44aae9308 agora (tem o RC5-597 e o KUW1-011; falta só o texto das notas de
  ampliação da D-319) ou pelo próximo conserto; se for B, pelo commit que trouxer também 1999/00.
- Ids: AS29-N01 (e KUW1-003).
