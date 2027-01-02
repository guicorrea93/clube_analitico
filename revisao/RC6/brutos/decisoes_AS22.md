# Decisões para o Guilherme — AS22 (Ásia no site e bloco de regras comuns), 02/01/2027

Revisor AS22. Pacotes conferidos no commit de agora de cada liga (origin/main 664c4ccd9).

## AS22-D1 — uae-1 2003/04: quem é o vice?
- **Hoje (9f1d55125):** vice Al-Shabab de Dubai (6 jogos, 7 pontos no grupo do título); Shabab Al-Ahli 3º (13 pontos).
- **Opções:** A) vice Shabab Al-Ahli (o Al-Ahli de Dubai da época), pela tabela do grupo do título (D-74); B) fica o
  Al-Shabab (a lista de campeões da Wikipédia en, D-262).
- **Prova:** RSSSF uae04, "Championship Playoff, Final Table: 1.Al-Ain 15, 2.Al-Ahli 13, 3.Al-Shabab 7, 4.Al-Wasl 0", com os
  12 jogos e os autores (Al-Ahli 4V 1E 1D; Al-Shabab 2V 1E 3D); Wikipédia en "2003–04 UAE Football League": as vagas da
  AFC Champions League 2005 foram para Al Ain e Al Ahli (o campeão e o vice). Só a tabela de campeões da página "UAE Pro
  League" da en põe "Al Shabab", sem fonte.
- **Recomendação: A** (igual à da coleta). São duas fontes que se conferem; a lista da en não tem fonte.
- **Muda o vice** de 2003/04 (e o 3º passa ao Al-Shabab de Dubai).

## AS22-D2 — chn-1 1961: os 19 clubes dos torneios de cidade entram na classificação?
- **Hoje (41d747dda):** só os 9 do grupo final (observação diz "8 times"); a edição diz 32 clubes.
- **Opções:** A) os 19 que jogaram os torneios de Changchun, Changsha e Xangai e não foram ao grupo final entram abaixo dos 9,
  pela D-263 (primeiro os eliminados no grupo do título de cada torneio, depois os do grupo de consolação; entre torneios,
  pontos por jogo), com a nota "ordem calculada: a página dá só a posição dentro de cada torneio"; o Beijing Sports
  Institute B e o Hunan ("did not play for position") e os que desistiram (Locomotive, Shandong) ficam fora; B) só os 9,
  com nota.
- **Prova:** RSSSF chinahist 1961 (Championship: First Round com os 3 torneios; "Division 2: Not played").
- **Recomendação: A** (a coleta recomenda B). Os torneios de cidade são a 1ª fase do campeonato de 1961 (não havia 2ª
  divisão): com B, 19 clubes perdem a temporada na 1ª divisão. A D-263 é a regra comum para ordenar quem caiu na mesma fase
  em grupos de tamanhos diferentes, e 1973 e 1977 já listam todos. Não muda campeão, vice nem 3º.

## AS22-D3 — Grafias do mesmo jogador entre temporadas (ksa-1 9 grupos, uae-1 3)
- **Hoje:** a regra junta só no mesmo clube e temporada. Ficam separados, por exemplo, "Abdulaziz Al-Sa'aran" (Al-Shabab
  2002/03 e 2003/04) e "Abdulaziz Al-Saaran" (Al-Shabab 2005/06); "Fabio de Lima" (Al-Wasl 2018/19) e "Fabio De Lima"
  (Al-Wasl 2019/20 a 2025/26); "Yahya Alghassani"/"AlGhassani" (Al-Wahda 2018/19 a 2020/21).
- **Opções:** A) juntar entre temporadas quando os nomes só diferem por apóstrofo, maiúscula, acento ou hífen E o jogador
  está no mesmo clube em temporadas seguidas (ou uma fonte com id de jogador confirma), pela grafia mais usada; B) nunca
  entre temporadas; C) sempre que só diferem por apóstrofo ou maiúscula.
- **Recomendação: A.** Junta os casos claros (ksa: BoRasheed, Al-Mesh'el, Al-Da'ajani no Al-Shoulla, Al-Sa'aran,
  Nasha'at Akram, Hassan Ma'az, Ala'a Al-Kowaykabi; uae: Fabio de Lima, Alghassani no Al-Wahda) e deixa separados os que
  mudam de clube sem prova (ksa: Malek Ma'az do Al-Ansar 2001/02 e do Al-Ahli 2005/06; Saeed Al-Wada'ani do Al-Qadsiah e do
  Al-Ittihad; uae: Abdulsalam Juma'a do Al-Wahda 1998-2005 e Abdulsalam Jumaa de outros clubes 2010-2016, que podem ser dois
  jogadores). A opção C juntaria esses também.

## AS22-D4 — Recarregar as ligas do site com os altos novos de rebaixamento já no ar?
- **Hoje:** a revisão achou rebaixados errados que já estão no site, iguais na base e no commit de agora: ksa-1 (AS22-N01:
  5 a mais, 8 a menos), uae-1 (AS22-N02: 3 a mais, 1 a menos), aus-1 (AS22-N03: 10 a menos em 1986), irn-1 (AS22-N04: 10 a
  menos, mais 4 a conferir). Pela regra da revisão, alto aberto impede a recarga.
- **Opções:** A) recarregar já pelos commits de agora (os consertos das partes 1 e 2 sobem; o erro de rebaixamento fica
  igual ao que está no ar), como a D-293; B) esperar o conserto dos altos.
- **Recomendação: A.** A recarga não piora nada no rebaixamento e leva os consertos já conferidos; os altos entram no
  próximo recado da coleta (o mesmo conserto de código comum do lote 1). A aus-1 vai pelo 2e90693bb (ver parecer: o
  1e0f2837c tem a regressão AS22-N05).
