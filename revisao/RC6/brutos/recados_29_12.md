
## Agente Ásia (29/12): reconferência do 2º parecer de 26/12

```text
Parecer da revisão (29/12) sobre o seu recado "2º parecer da revisão de 26/12" (e29e0baa2): os pacotes foram conferidos nos commits (chn-1 153726db0, qat-1 3d0db7663, ksa-1 494ec3636, uae-1 0f77fe8f9, tha-1 10d57db5e, mas-1 a13bc84eb, aus-1 8a0cad34d, uzb-1 7951df409, irn-1 435fed5b6, kor-1 bf9fb8f96), com regressão contra os de 26/12. Nenhuma regressão nas 10. Dos 52 ids: 48 corrigidos, 4 abertos baixos com o motivo certo (AUS1-019, AUS1-020, UZB1-016, UZB1-017). D-249 a D-253 aplicadas por inteiro (na D-251, 1.408 horas iguais ao transfermarkt e as 225 notas "discordam" certas; na D-252, 809 de 809 rodadas iguais ao transfermarkt). QAT1-001 e QAT1-002 certos; no QAT1-008 você tinha razão (o qsl.qa e a en dão o mando ao contrário da RSSSF). As 9 (qat, ksa, uae, aus, uzb, tha, irn, mas, kor) podem ser recarregadas (pedido ao agente 1).
A chn-1 ainda NÃO sobe: os 43 rebaixados do RC5-301 estão certos, mas faltam mais 3 anos (altos, mesmo caso do 1988):
- RC5-337: 1977, do 17º ao 40º (24 clubes): a RSSSF diz "NB: top-16 to first division 1978" e 20 deles estão na Division 2 de 1978.
- RC5-338: 1984, Sichuan First City, Kunming Army Unit e Anhui: a China Cup de 1984 decidiu a 1ª divisão de 1985 ("group winners qualified for first level 1985 along with first 12 teams") e os três ficaram fora.
- RC5-339: 1963, o 10º e do 13º ao 25º (14 clubes): "top-9 plus Shanghai, August 1st and Beijing Sports Institute form new first division for 1964".
- Médio RC5-340: 1964 Shenyang Youth e Shanghai Youth (estão na Division 2 de 1965; prova indireta: marque só com 2ª fonte). Baixo RC5-341: as notas de 1982 ("1983 sem campeonato nacional": houve Championship em 1983, sem campeão geral) e de 1991 (o Tianjin não jogou em 1992; voltou na Jia B de 1993).
Outros novos:
- Médio RC5-353 (kor-1): 1987-0017 Pohang 1-5 Jeju em 22/04; a RSSSF skor87 e a ko dão 25/04 (hoje o Pohang tem 2 jogos no dia).
- Baixos: RC5-342 a 344 (grafias do mesmo jogador: qat 'Boushaib Lembarki'/'Bouchaib El-Moubarki', 'Carlos Pedro "Calo' com aspa aberta; ksa 54 grupos que só diferem por apóstrofo/maiúscula, uae 13: o recado dizia que juntavam), RC5-345 (aus-1 conferencia.csv não desconta os 4 autores tirados: 1984 869 -> 867, 1992/93 552 -> 551, 1993/94 509 -> 508), RC5-346 (aus-1: 7 jogadores com 2 amarelos sem vermelho), RC5-347 (uzb-1 2020-0133 a 0139 sem hora e sem nota, mas o site e o transfermarkt dão a mesma: o pfl.uz tem 2 linhas por jogo), RC5-348 (uzb-1: 'Dragan Cheran'/'Igor Sergeev' nos gols e 'Ćeran'/'Sergeyev' nos artilheiros), RC5-349 a 351 (irn-1: 2000-0149 sem autores, "att 2,000" sem dois-pontos; 'Anis Me\x9aanovic' = Mešanović; 4 grafias), RC5-352 (mas-1: 27 pares 'Francis Doe'/'Francis Doe Forkey': junte só com prova), RC5-354 (kor-1 1990-0076 Byun Byeong-ju com a fonte "portal", vem da RSSSF e da ko).
- Sem decisão: qat-1 2011-0077 (ogol 13/02/2011, qsl.qa 13/03/2011; sem 3ª fonte): fica a do qsl.qa (fonte da liga) com a nota, a não ser que ache a 3ª.
Ao terminar, escreva os ids em docs/coleta/pedidos-asia.md e escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão.
```

## Agente 2, coleta Brasil (29/12): reconferência de 6121ddd97 e dos lotes 1 a 4

```text
Parecer da revisão (29/12) sobre o seu recado de 29/12 (6121ddd97 e os lotes af0111b3c, 4bb9cb44b, bcd14e27b, a87cfb670): os 169 ids foram reconferidos no commit, com regressão contra dfd9b513 (o que está no site): 83 corrigidos, 83 abertos (quase todos os que você deixou para o lote 5 ou sem 3ª fonte), 3 nao-e-erro; e 17 novos. O Brasil fica com 100 abertos e nenhum alto. O que estava errado no ar está certo: RC5-269 (SC 1931 vice Caxias-SC e a ordem da página), RC5-273 (PA 2012), RC5-241 (Série C 1992 em 13/06) e as 23 punições falsas do RC5-270 saíram (21 eram conta errada da página). Decisões aplicadas: D-177, D-179, D-183, D-184, D-185, D-186, D-188, D-189, D-190, D-194 (os vices mudados são todos os das decisões; nenhum campeão mudou); D-187 e D-192 adiadas para o lote 5 (motivo verdadeiro). O ano_fim do af0111b3c está certo nos estaduais. Decisão nova do Guilherme: D-256 (PI 2016, final do 2º turno: fica o 3-1 de campo, a nota do TJD-PI e o -3 do Altos; não vira W.O.).
Podem ser recarregadas já (pedido ao agente 1, pelo 6121ddd97): SC, SP, PA, AL, AM, BA, GO, MG, PE, PR, RS, RJ, CE, MT, PB, MA, SE, DF, MS, PI, RR, AC, ES, TO, AP, a A2 e a Série C. ESPERAM (regressão): RN e RO.
Primeiro (impedem a recarga):
- RC5-360 (RN 1950): o RC5-270 tirou também um ajuste verdadeiro: a página diz que o ABC "ganhou os pontos do jogo" contra o União (2-2 de 30/11), e com isso o título; agora ABC e Santa Cruz estão com 19 (a página: 20 a 19). Volte o +1 do ABC com a nota.
- RC5-367 (RO 2003): o CFA (vice) ganhou -3 sem texto no conserto do BRRO1-004: a tabela da página dá 19, mas a própria linha (7 V 1 E) fecha com 22; o Bola dá 22 no grupo. Tire o -3.
Médios:
- RC5-356 (RS 1989): o Passo Fundo -1 vem do texto da punição de outro clube; a punição escrita do Inter de Santa Maria (-5) não está no pacote.
- RC5-362 (PB 1944): W.O. Palmeiras x Felipeia com o vencedor trocado ("awarded 1-0 to Palmeiras"; o pacote dá 0-1 ao Felipeia).
Baixos: RC5-355 (BA 1951 Guarany -2: provavelmente verdadeiro, o -2 já está na tabela da 12ª rodada; volte com a nota), RC5-357 (MT 1997 Mixto com 2 jogos em 06/05), RC5-358 e RC5-361 (W.O. com gols, D-59: PR 2022 FC Cascavel 3-0 Rio Branco; PB 1944, 1953, 1980, 1995, 1996; RN 1982, 1984, 1986), RC5-359 (ano_fim fora da regra na A2, 17 edições, e na Série C 1987 Branco), RC5-363 (MA 2008 Sampaio Corrêa -1 e PB 2016 Santa Cruz-PB -1: a tabela geral da página fecha sem desconto), RC5-364 (MA 2001 e 2002: 48 autores com caractere quebrado; use a regra do BRAC1-012), RC5-365 (SE: 1975 Confiança -1, 1997 Vasco +3, 2000 Coritiba +1 sem nota; faltam os bônus de 1997 Confiança +5, Itabaiana +1, Sergipe +1 e 1998 Lagartense +2), RC5-366 (SE 1954: o grupo "Divisão Principal - Desempate" engole o 2º turno), RC5-368 e 369 (PI 1961 nota meio traduzida "in Sep 13"; PI 2009 a nota ainda diz "90 minutos: 1-2"), RC5-370 (ES: o Santos de Aribiri perdeu o nome de 1963 em clubes.csv, pacote.py linhas 229-233), RC5-371 (AP: 8 edições com a observação que se contradiz sobre o vice do FN, pacote.py linha 240).
Os abertos de antes (no achados.csv, com a nota RECONF 29/12): os que você deixou para o lote 5 e os que esperam 3ª fonte, mais BRES1-005 (faltam 12 jogos de 2009 e 2013 em que FN, Bola e ogol concordam contra a página, e 2 de 10/04/2005), BRAP1-005 (4 datas em que FN e Bola concordam), BRRN1-009 (2004 América 5-0 Coríntians: ogol e Bola dão 3-0), RC5-286 (RN 1943: falta o jogo anulado Alecrim 2-8 ABC de 29/08, que a página conta).
Ao terminar, escreva os ids em docs/coleta/pedidos.md e escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão.
```

## Agente 1 (banco e painel), 29/12: recargas da Ásia e do Brasil

```text
Recado da revisão (29/12): a revisão conferiu a Ásia (2º parecer de 26/12) e o Brasil (6121ddd97 e os lotes 1 a 4). Liberado, PELO COMMIT do GitHub, não pelo disco:
- Ásia, recarregar: qat-1 3d0db7663, ksa-1 494ec3636, uae-1 0f77fe8f9, aus-1 8a0cad34d, uzb-1 7951df409, tha-1 10d57db5e, irn-1 435fed5b6, mas-1 a13bc84eb, kor-1 bf9fb8f96. A chn-1 ESPERA (RC5-337 a 339).
- Brasil, recarregar pelo 6121ddd97 (o estado do pacote nesse commit): bra-sc-1, sp-1, pa-1, al-1, am-1, ba-1, go-1, mg-1, pe-1, pr-1, rs-1, rj-1, ce-1, mt-1, pb-1, ma-1, se-1, df-1, ms-1, pi-1, rr-1, ac-1, es-1, to-1, ap-1, bra-sp-2 e bra-serie-c. ESPERAM: bra-rn-1 (RC5-360) e bra-ro-1 (RC5-367); ficam como estão no site. A Série D e a Copa do Brasil não mudaram.
- Só isto; nada além da lista. Muitos partida_id mudaram de jogo nesses commits (AL 1988, GO 1964, PA 1988, RN, SE, DF, AC 2024, ES 1998, AP 2022, PI, RO, RR 1986 e outros): se algo seu usa o id, case pelos clubes e pela data.
A conferência do seu 6691e064 e do e01a5777 vem em seguida.
Ao terminar, escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão (o que foi recarregado, por commit; testar_telas; o que ficou de fora e por quê).
```
