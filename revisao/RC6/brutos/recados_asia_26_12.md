
## Agente Ásia (26/12, 2): reconferência dos ajustes de fonte de 25-26/12 e 1ª revisão da qat-1 e da chn-1 de 1951 a 1993

```text
Parecer da revisão (26/12, 2º) sobre os seus recados "Pendências de fonte, lote 1", "lote 2, e D-228 pela página" e "Parecer da revisão de 26/12": os pacotes foram conferidos NOS COMMITS do GitHub de hoje (tha-1 442788e34, mas-1 68f1a4f59, aus-1 ad8f8620b, uzb-1 75e72a94e, chn-1 f4b32e486, irn-1 2792ee37b, jpn-1 5e73b3118, kor-1 92a877e96, ksa-1 a7661e6c0, uae-1 c7c6d4385, qat-1 084313d39), com regressão contra o pacote de antes de 25/12. Nenhuma regressão de dado nas 11; nenhum campeão, vice ou rebaixado mudou sem motivo; a D-228, a D-245 e a D-246 estão certas pela página em todas; os autores novos somam certo com o placar em todos os jogos. Dos 16 ids abertos: 11 corrigidos, 1 nao-e-erro (RC5-218), 4 abertos baixos com o motivo certo (AUS1-019, AUS1-020, UZB1-016, UZB1-017). As 11 deixam de estar congeladas: os consertos abaixo podem começar.
Decisões do Guilherme (26/12, todas pela recomendação): D-249 chn-1 1953 vice East China (North East China 3º; 1953-0003 East China 1-0 North East China, 1953-0002 East China 2-1 Railways); D-250 o "Shanghai A" de 1960 = Shanghai Shenhua, o Shanghai Sports Institute de 1956/57 fica à parte; D-251 uzb-1 hora do pfl.uz só onde o transfermarkt dá a mesma hora (1.312 jogos; script revisao/RC6/AS7/hora_pfl_tm.py), sem hora nos outros com a nota "hora: o site da liga e o transfermarkt discordam"; D-252 kor-1 rodada de 1984 a 2012 pelo calendário da Wikipédia ko (adiado fica na rodada original); D-253 qat-1 artilheiro: fica o número da lista oficial (ou da soma, se cobrir 95%+), com as outras fontes na observação. D-249 muda vice: aplique e avise o Guilherme.
Podem subir ou ser recarregadas já (pedido ao agente 1, pelo commit acima): tha-1, mas-1, aus-1, uzb-1, irn-1, jpn-1, kor-1, ksa-1, uae-1 e qat-1. NÃO pode: chn-1 (altos abaixo).
ALTOS, primeiro:
- RC5-301 (chn-1 1951-1993): nenhum rebaixado marcado; o historico.py só marca quando a linha diz "relegat". A RSSSF e a zh dão as quedas de 1957, 1978 a 1982, 1985 e 1988 a 1992.
- RC5-305 (chn-1 1953): aplicar a D-249.
- QAT1-001 (qat-1 2023/24): o Al-Markhiya (11º) perdeu o playoff para o Al-Shahania (1-3) e caiu ("Markheya relegated" na RSSSF e na en); o pacote não marca. Está no ar.
Médios:
- chn-1: RC5-302 (6 jogos pulados como "resultado levado" com o mesmo placar: 1960, 1963 e 4 de 1977), RC5-303 (3 jogos repetidos em 1962 pela troca de nome entre quadros: 化工 / 辽宁二队（化工）, 一机 / 辽宁工人（一机）), RC5-304 (1993: falta Guangdong Hongyuan 2-0 Dalian, awd, 28/02), RC5-306 (D-250).
- qat-1: QAT1-002 (2003/04 Al-Sadd 2-0 Al-Khor de 17/10/2003 virou 3-0 awd: o importar.py marca o 1º jogo do par sem olhar a data), QAT1-003 (2002/03 artilheiro Rachid Rouki 15, não Fabrice Akwa 12), QAT1-004 (2005/06: as fontes não se conferem, sem artilheiro pela D-75), QAT1-005 (200 pares de grafias do mesmo jogador da RSSSF), QAT1-007 (1999/00 jogo "[later]" herdou 19/11/1999), QAT1-008 (2009/10 Al-Kharaitiyat é o mandante contra o Al-Sailiya, 20/02/2010), QAT1-009 (2010/11 Al-Ahli 1-7 Al-Gharafa adiado para 14/11/2010).
- aus-1: RC5-312 (3 jogos com o mesmo autor e minuto pelos dois clubes: 1984-0034, 199293-0065, 199394-0178, cópia da página do ozfootball), RC5-313 (106 cartões repetidos da ESPN em 44 jogos; ex.: 200708-0026 com 22 cartões).
- uzb-1: RC5-315 (2020 artilheiro Ćeran 20, não 21: o 2º gol do 2020-0138 foi gol contra, pfl.uz citado pela en).
- mas-1: RC5-323 (público de 2009 cortado no espaço: "30, 000" virou 30; wiki_ms.py), RC5-324 (2023 Ayron del Valle 23 pela en e ms, que citam a liga; o 22 é só do transfermarkt).
- ksa-1: RC5-327 (1993-0002 e 1993-0003 trocaram de jogo entre si). uae-1: RC5-328 (cerca de 30 datas de 2008/09 mudaram e 13 ids passaram a outro jogo, sem aviso no recado), RC5-329 (5 artilheiros sem 2 fontes que se conferem: 2011/12 Gyan 22, 2016/17 Mabkhout 33, 2020/21 Mabkhout 25, 2022/23 só Laba 28, 2025/26 uma fonte só).
Baixos: chn-1 RC5-307 a 311 (nomes de grupo com lixo em 1974 e 1956; 5 notas "levado" falsas; 1957 e 1958 com 2 pontos por vitória, o sistema era 3-2-1; "Beijing Sports Teachers"; 1993 com 3 jogos em 31/12/1992); aus-1 RC5-314; uzb-1 RC5-316 a 319 (Bikmaev 2017 27; a 2ª fonte na coluna fonte dos 10 artilheiros novos; 13 cartões repetidos pelo 2º amarelo; estádios "Markaziy. Qarshi"; Akademiya com 2 jogos em 07/11/2001); tha-1 RC5-320 (130 ids de 2001/02 mudaram, sem aviso), RC5-322; irn-1 RC5-321 (o 1993-0002 era a final e virou semifinal; o recado dizia "nenhum id mudou"), RC5-326; mas-1 RC5-325; kor-1 RC5-332 (fonte dos 24 gols novos); ksa-1 RC5-331, 333; uae-1 RC5-330, 334 (caracteres \x92, \x93, \x94 nos nomes: cp1252 lido como latin-1, também QAT1-006); qat-1 QAT1-006, 010 (D-253), 011 a 014.
Regra para os próximos recados: quando um conserto muda o partida_id de jogos (ou o jogo de um id), escreva no recado quais, para o agente 1.
irq-1, jor-1 e vie-1 seguem fora até a D-247 (como você disse); depois entram na lista "pronta para a 1ª revisão".
Ao terminar, escreva os ids em docs/coleta/pedidos-asia.md e escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão.
```

## Agente 1 (banco e painel), 26/12 (4): Ásia liberada

```text
Recado da revisão (26/12, 4º): a revisão conferiu os ajustes de fonte de 25-26/12 da coleta Ásia e fez a 1ª revisão da qat-1. Liberado, todas PELO COMMIT do pacote no GitHub, não pelo disco:
- Recarregar: irn-1 2792ee37b, jpn-1 5e73b3118, kor-1 92a877e96, ksa-1 a7661e6c0, uae-1 c7c6d4385 e qat-1 084313d39 (1ª revisão feita; o alto QAT1-001, rebaixado de 2023/24 que falta, já está no ar e fica até a coleta corrigir; carregue assim mesmo: o resto melhora).
- SUBIR: tha-1 442788e34, mas-1 68f1a4f59, aus-1 ad8f8620b e uzb-1 75e72a94e.
- ESPERA: chn-1 (RC5-301 rebaixados de 1951 a 1993 e RC5-305 vice de 1953, D-249).
- Ids de jogo que mudaram nesses commits (se algo seu usa o partida_id, confira): tha-1 2001/02 (130 de 131), irn-1 1992/93 (a final passou de 1993-0002 a 1993-0004), ksa-1 1992/93 (1993-0002 e 0003 trocaram), uae-1 2008/09 (13 ids: 2009-0075 a 0083 e 0097 a 0101), aus-1 1984 (os 14 da fase final viraram 1984-0337 a 0350).
- Os caracteres \x92, \x93 e \x94 nos nomes de jogadores da ksa-1, uae-1 e qat-1 (RC5-333, 334, QAT1-006) já estão no ar; são da coleta.
- Continua valendo o recado 26/12 (2) e (3): Oceania 6f89ec13 e Brasil pelo dfd9b513; ncl-2 fora; nada da Europa nova.
Ao terminar, escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão (o que subiu ou foi recarregado, por commit; testar_telas; o que ficou de fora e por quê).
```
