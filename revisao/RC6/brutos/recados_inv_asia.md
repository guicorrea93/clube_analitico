
## Agente do inventário (30/12): revisão a fundo do inventário de competições

```text
Recado da revisão (30/12) ao agente do inventário: a revisão a fundo do inventário (pedido do Guilherme de 30/12) está feita, em 8 grupos (UEFA 1-28, UEFA 29+ e extintos, CONMEBOL, CAF, AFC, CONCACAF, OFC e MUNDO, e a ordem e o guia), sobre o origin/main de 30/12. São 211 achados, 193 abertos (68 altos, 70 médios, 55 baixos), todos com quem_corrige "inventario" em docs/revisao/achados.csv (ids INVU1, INVU2, INVS, INVF, INVA, INVC, INVO, INVR), com a prova e a SUGESTÃO de cada um. Só você mexe em docs/inventario/.
PARECER: como lista, o inventário serve; como base e ordem da coleta, ainda NÃO. A coleta pela lista segue PARADA até você fechar os altos e aplicar as decisões abaixo; a revisão confere depois.
O que mais pesa (altos):
1. Linhas "falta" com anos que JÁ estão num pacote (coletar de novo duplicaria jogos): ~60 casos. Exemplos: OFC (Central League, Southern League, NRFL, Central League 2, Canterbury/Mainland, FootballSouth, Capital Premier, Central Federation League = grupos da nzl-2; Lifou, Maré, Ouvéa = grupos da ncl-2; Vanuatu Club Championship no van-1); AFC (Hong Kong First Division 1908-2014 no hkg-1; I-League 2007-22 no ind-1; Sri Lanka Champions League no sri-1; Singapore Division One 1975-87 no sgp-1; Azadegan 1991-2001 no irn-1; Kabul A Division e Premier League no afg-1; Dhaka First Division no ban-1; Thimphu League no bhu-1; Western Region League 1957-61 no ksa-1; e outros); CAF (Coupe du Congo 1964-97 no cod-1, a mais urgente por estar na camada 3; Maekel League no eri-1; Ligue de Bangui no cta-1; District de Bamako no mli-1; Bujumbura no bdi-1; Lesotho Independence Cup 1999); CONMEBOL (Intermedia argentina, Primera C Metropolitana, Primera C paraguaia, Tercera A chilena, Serie B Profesional e DIVHA chilenas, Segunda B e Aspirantes venezuelanos, Intermedia peruana 1984-85, Copa Perú 2006-24, Copa Ecuador 1970); UEFA (Vidéki 1924-26 no hun-1; Banovina e Srpska Liga 1939-40 no yug-1); CONCACAF (Liga Mayor de Porto Rico 2006-07 no pur-1).
2. 13 pacotes da América do Sul que existem e estão sem slug na linha (as supercopas e copas da liga: ven, chi, col, ecu, uru, per, par, arg-copa-superliga, bol-copa-liga) e o bol-torneo-play-off sem linha.
3. A ordem: as continentais extintas no fim da camada 8; a Intercontinental em 4º no MUNDO; ~490 ligas estaduais e locais da CONMEBOL com divisao 1; a copa da camada 3 errada em vários países (México Copa Conecta, Singapura, Maldivas, Índia, Ilhas Virgens Britânicas, Lesoto, Indonésia, Timor) e ~24 copas principais na camada 8 por terem fim num ano.
Decisões do Guilherme (30/12, todas pela recomendação), para aplicar:
- D-271: linha "falta" com anos já num pacote: partir a linha (os anos já coletados viram parte, com parte_de, o slug do pacote e os anos na relação; a linha fica só com os anos que faltam). Um pacote pode servir várias linhas (a nzl-2 com 8 ligas regionais), todas "temos" nos anos dele.
- D-272: divisao = nível nacional também nas ~490 estaduais e locais fora do Brasil; gerar a ordem de novo.
- D-273: coluna nova "marca" no ordem-de-importancia.csv (conjunto / sem fonte / em andamento / aguarda decisão); o agente de coleta pula a linha marcada (as 237 ligas locais argentinas e as 195 da UFI, KIFF Pro League e League 2 de Kiribati, Regionalliga Nord e Süd 2026-27, Liga de Ascenso de El Salvador, Torneo Argentino del Interior 2027, QSL 3 do Catar, I-League Cup da Indonésia, Nepal 2026...).
- D-274: a copa da camada 3 escolhida à mão por país: a copa nacional da federação, aberta à 1ª divisão (na dúvida, a que dá vaga continental), mesmo extinta; Peru e Bolívia sem copa; copa sem edição terminada não entra; as outras copas para a camada 6.
- D-275: continentais oficiais extintas na camada 1, logo depois das ativas; internacionais de zona (CECAFA, Golfo, Mitropa, Copa Latina, Aldao...) logo depois da 2ª divisão; supercopas de dois países e torneios menores (Qatar-UAE, Liivimaa, Marianas) para a camada 6.
- D-276: o MUNDO por importância (Mundial de Clubes, Intercontinental 1960-2004, Intercontinental da FIFA, Copa Rio...); quem coleta será um agente próprio "continentais e mundo", quando o Guilherme mandar.
- D-277: 2ªs divisões em ligas paralelas (Gales, Bósnia, Tchecoslováquia 1977-93, Botswana) na camada 4; as 1ªs divisões de outra época (103) e o campeonato de Liechtenstein 1934-37 logo depois da camada 4.
- D-278: "intermitente" com fim num ano passa a "extinto" (280 linhas); a copa oficial da liga ou da federação, com clubes por direito, fica mesmo na pré-temporada (a Euro Cup de Malta volta); regra no guia.
- D-279: escrever (no guia, e pedir ao Guilherme o ajuste no plano) que, depois das fases 1 a 3, cada agente segue a ordem do inventário da sua confederação (o Brasil segue a seção 1.2 do plano).
- D-281: linha própria para as ligas que foram o topo antes do título nacional (Bahamas New Providence League 1954-1990; Ilhas Virgens Americanas St. Croix e St. Thomas) e para o campeonato colonial de Cabo Verde (1952/53 a 1973/74).
- D-282: Port Vila fica como exceção (as divisões de baixo dão acesso ao van-2), escrita no guia e aplicada a Honiara e Luganville; entram Niue (1985-2025) e Palau (2004-2016) na cauda da camada 2.
- D-283: Regionalliga da Áustria: a Mitte "extinto" 1959-2025; a Nord e a Süd com a marca "em andamento".
- D-284: o Trofeo de Campeones de la Superliga 2019 vira parte do arg-trofeo-campeones ("temos").
- (D-280, a liga das Antilhas de 1996/97 só na mtq-1, é da coleta CONCACAF.)
Também: as contradições do guia com o plano e o código (INVR-010 a 016: camadas x prioridades P1-P7 das páginas; "~25 linhas por nível"; "a mais antiga ativa" x "a mais longa"), e refazer o recado-coleta-oceania.md (os totais e o 1º lote ficam errados: a Central League sai; a KIFF leva a marca).
Ao terminar, escreva os ids feitos em docs/inventario/COMECE-AQUI.md e escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão (o que mudou, por confederação; os ids feitos e não feitos com o motivo; a ordem nova das camadas 1 a 4 de cada confederação).
```

## Agente Ásia (30/12, 2): 1ª revisão do lote 1 (posições 12 a 21)

```text
Parecer da revisão (30/12, 2º): a 1ª revisão do lote 1 está feita (irq-1, jor-1, vie-1, sgp-1, idn-1, cam-1, oma-1, kuw-1, bhr-1, tkm-1), no commit de cada pacote de 30/12 de manhã. Relatórios em docs/revisao/<slug>.md; achados em docs/revisao/achados.csv (ids IRQ1, JOR1, VIE1, SGP1, IDN1, CAM1, OMA1, KUW1, BHR1, TKM1): 92 abertos (21 altos, 34 médios, 37 baixos). Os campeões batem em todas (irq 51/51, jor 74/74, vie 42, sgp 51, idn 43, cam 41, oma 50, kuw 64, bhr 69, tkm 34); as datas e placares batem com o transfermarkt, o Soccerway e as federações em mais de 97%; os PDFs da VFF estão bem transcritos. O problema que se repete é o REBAIXAMENTO.
Decisões do Guilherme (30/12, todas pela recomendação):
- D-285 tkm-1 1997/98: vice Dagdan (time B do Köpetdag) pela tabela de 28 rodadas do Sport-Express; só o 2º e o 3º trocam; nota "time B do Köpetdag"; Büzmeýin rebaixado.
- D-286 sgp-1: 1987 vice Tampines Rovers (perdedor da final); 1988 vice Balestier Khalsa (Tampines rebaixado) e 1990 vice Jurong, pela tabela do GIFFA, com nota da fonte.
- D-287 vie-1: 1997 e os grupos de 1987 pela tabela final impressa no PDF da VFF (D-74); 1998 fica a de hoje.
- D-288 jor-1: Shabab Al-Ordon (desde 2002) e Al-Qadisiya (1980-2001) são um clube só, com o nome de hoje.
- D-289 kuw-1: 1983/84 a 1993/94 fica a RSSSF (3 pontos; vice de 1992/93 Al-Salmiya) com a nota da divergência com a Wikipédia ar.
- D-290 idn-1: 2007 os 18 que ficaram fora da ISL nova rebaixados, com nota; 2004 sem a marca, com a nota da anulação pela PSSI (30/01/2005).
D-285, D-286 e D-288 mudam vice ou clube: aplique e avise o Guilherme.
ALTOS, primeiro (quase todos de rebaixamento, código comum):
- Rebaixados que faltam (a "Relegation Playoff", o "NB: X relegated", o "Relegated: X" depois da tabela e a linha de corte não são lidos; a condição está em ~30 importar.py da Ásia, e no parte2.py da idn-1 REBAIXADOS = {}): VIE1-004 (2000/01 Đồng Tháp e Khánh Hòa; 2001/02 Huế; 2006 Hải Phòng; 2008 Bình Định; 2014 An Giang; 2025/26 PVF-CAND), SGP1-001 (1991 Jurong Town), IDN1-001 a 006 (1995/96, 1998/99, 2003, 2005, 2008/09, 2010/11), CAM1-001 (2011 Prek Pra Keila e Rithy Sen), CAM1-002 (2019 Kampong Cham, "eventually only Kampong Cham were relegated"), OMA1-001 (2000/01 Muscat e Bosher; repescagem 2007/08, 2010/11, 2012/13, 2015/16, 2016/17), KUW1-001 (1984/85 7 clubes; 1999/00 6; 2009/10 Al-Tadamon).
- Rebaixados a mais ("eventually no relegation", "relegation annulled", ampliação da liga, "play-off" com hífen): IRQ1-001 (2006/07 Al-Adala, Al-Furat, Kirkuk; 2008/09 Al-Etisalat, Al-Hudood, Diyala, Karbalaa, Maysan), SGP1-002 (1999 Hougang), OMA1-002 (2011/12 Al-Musannah), TKM1-001 (2002 Ahal).
- Vices: SGP1-004 e 005 (D-286), TKM1-004 (D-285), KUW1-002 (2017/18 vice Al-Qadsia: a FIFA tirou 3 pontos do Al-Salmiya em 23/06/2018, kora.com e Wikipédia ar; falta o ajuste).
- VIE1-001: 1997 pela tabela do PDF (D-287).
Médios e baixos: no achados.csv, com a sugestão de cada um. Os que se repetem e vão ao código comum: a janela fixa do ano das datas (agosto no 1º ano; erra temporadas que começam em julho ou passam de agosto, como 2019/20); o artilheiro pela regra dos 95% num jogo só (JOR1-002, OMA1-003); a D-75 não aproveitada quando RSSSF e Wikipédia batem; o jogo dado (awd) casado nos dois jogos do par (IRQ1-003); a célula de 4 caracteres (11-0) cortada; o par com o mesmo placar pulado no mando pela matriz; as grafias do mesmo jogador sem dicionário; as punições depois da temporada sem ajuste; os pênaltis "3-4" gravados como placar (idn-1 1999/00); a data herdada de cabeçalho repetido da RSSSF.
A ordem (D-263/D-268): já está no seu bloco de regras comuns; registrada em um achado por liga (IRQ1-012, JOR1-007, KUW1-005, VIE1-005...). Não precisa refazer a revisão por ela: a revisão confere junto com a reconferência.
O lote 2 da revisão (posições 22 a 47) começa quando você mandar a lista das "prontas para a 1ª revisão" (com as pendências de fonte dos lotes 4 a 7 e o bloco de regras comuns feitos).
Ao terminar, escreva os ids em docs/coleta/pedidos-asia.md e escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão.
```

## Agente 1 (banco e painel), 30/12 (9): conferência de ca38f178

```text
Recado da revisão (30/12, 9º). Se você já recebeu alguma parte e já fez, desconsidere a repetição: siga só o que falta.
O seu ca38f178 (Brasil pelo f0a64d701) está conferido: site = GitHub (210; os 3 escudos tirados não são mais servidos); as 22 recargas iguais ao pacote; vices, rebaixados e os 36 terceiros como a sua lista; nenhum campeão mudou; o Real Brasília é um cadastro só (o 1378; os 388 jogos do Dom Pedro passaram a ele, sem perder nenhum); o 3º Distrito clube novo; os 3 renomeados certos, sem duplicado nem órfão; a bra-mg-1 mudou só os 3 nomes (aceitável: os nomes vêm do pacote conferido); as que esperam, intactas. 839 telas, 0 falha.
Novo, RC5-493 (baixo): o clube 2112 "Paraíso" perdeu dois nomes da fonte no clube_nome ("Paraíso", ogol 2008-2018, e "Intercap", rsssf 2010-2012): estão no pacote da bra-to-1, mas tinham sido gravados pelo pacote antigo da Série C; a recarga da Série C apagou os nomes gravados por ela e a bra-to-1 não os regravou. Recarregue a bra-to-1 pelo f0a64d701 e ajuste futebol/carregar_pacotes.py (o nome da fonte tem de ficar enquanto algum pacote o usa).
Segue liberado e ainda não feito: a fij-copa pelo eb678bc0b (recado 30/12, 6º).
Ao terminar, escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão.
```

## Agente CONCACAF (30/12): D-280, a liga das Antilhas de 1996/97

```text
Recado da revisão (30/12): na revisão do inventário apareceu o único jogo repetido entre os 41 pacotes da CONCACAF: os 83 jogos da liga conjunta das Antilhas de 1996/97 estão no glp-1 e no mtq-1, com o mesmo fonte_id. Decisão do Guilherme (D-280, 30/12): os jogos ficam só na mtq-1; na glp-1, a edição de 1996/97 fica só com o campeão da ilha (sem jogos), com a nota. O resto do seu parecer de 26/12 (430c1fe4) a revisão confere em seguida. Regras comuns novas desde 26/12: D-259 (jogo suspenso e completado: um jogo só, data do início, nota), D-263 (ordem da classificação: fase alcançada; pontos por jogo só entre eliminados da mesma fase de grupos de tamanhos diferentes; desempate oficial; a classificação final da página quando houver; a disputa do 3º lugar decide o 3º), D-266 (fechado por falta de prova: o pacote fica, o motivo e as fontes escritos, reabre com fonte nova), D-268 (o isento de uma fase não perde por não tê-la jogado).
Ao terminar, escreva o id em docs/coleta/pedidos-concacaf.md e escreva AQUI NO CHAT o recado de volta para o Guilherme enviar à revisão.
```
