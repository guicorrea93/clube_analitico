# Recado final da 4ª rodada de revisão (03/12/2026)

Para o Guilherme colar a seção de cada agente na conversa dele. Cada seção vale sozinha.

Números da rodada: 100 competições revisadas, 1.296 achados, 769 abertos (138 altos, 114 no ar). Decisões novas: D-26 a
D-66, em `docs/revisao/decisoes-guilherme.md`.

---

## Agente 1 (banco e painel)

```text
Revisão de 03/12: o seu plano é docs/revisao/plano-banco-painel.md (140 ids abertos, 3 altos). A correção completa de cada id está no docs/revisao/achados.csv, depois de "SUGESTÃO:".

URGENTE (errado no ar), antes do próximo lote:
1. PN4-001: sur-1 com as medalhas deslocadas uma edição de 1930/31 em diante. Ponha a trava len(ED) == len(EDP) no gerar_dashboard_v2.py, senão qualquer edição nova sem classificação repete o erro.
2. PN4-002: campeão oficial fora da tabela; o pódio do Por campeonato põe o 1º da tabela (uae-1 1982/83, 1985/86 e 1989/90; ecu-2 1988). D-37 respondida (opção 1): pódio só com o campeão e o vice oficiais, tabela sem as cores de pódio e nota automática "tabela parcial; título decidido fora dela".
3. PN4-003: o Por clube quebra em 803 clubes sem jogos (1 linha em cabecalho()).
4. Vice e pódio em edição sem campeão (principal RC4-018; também RC4-019, RC4-025 e os ids da D-31). D-31 respondida (A): sem campeão, sem vice e sem pódio, só a nota da edição; Polônia 1951 com o vice vazio e a nota no Pódio.
5. BRMT1-004: vice do Mato-Grossense 2001 no painel.

Depois, em ordem:
- chave do escudo sem acento junta clubes de países diferentes (CL4-001). D-35 respondida (A): tire a chave do escudo do nome do clube;
- jogos sem placar fora da lista (PN4-014). D-36 respondida (3 com a): todos aparecem na aba Jogos (W.O. e tribunal com "W.O." no lugar do placar; não disputados e abandonados em linha cinza, com a observação como dica); os totais do clube seguem sem os W.O.;
- A2-009, que depende do RC4-014;
- recarga do banco que não apaga sobras (RC4-020);
- decisões já tomadas que faltam aplicar: D-12 (Série A 1986, grupos E a H), D-15 (gols de W.O. na Série D 2014), D-21, D-03 (nome da época nas telas), D-10 (Série B não oficial, SB-026) e SA-031 (Módulo Amarelo de 1987);
- o resto do plano, de cima para baixo.

Você não tem coleta para parar: corrija os 5 urgentes antes de publicar o próximo lote. Ao terminar cada bloco, rode python -I revisao/tela/varredura.py e python -I revisao/tela/datas_repetidas.py, e escreva os ids corrigidos em docs/revisao/pedidos-painel.md. Não mude a coluna situacao do achados.csv.
```

---

## Agente 2 (coleta Brasil)

```text
Revisão de 03/12: o seu plano é docs/revisao/plano-coleta-brasil.md (158 ids abertos, 33 altos). A correção completa de cada id está no docs/revisao/achados.csv, depois de "SUGESTÃO:".

PARE antes do Potiguar. Os 3 revisores dos estaduais acharam os mesmos defeitos no código copiado de estadual para estadual, e eles vão se repetir. Faça primeiro o bloco "Antes da próxima coleta" do plano:
- fase desconhecida vai para o topo da classificação (deve dar erro), e o vice da Wikipédia passa por cima da tabela (principal BRARJ1-002);
- o regex "relegat" marca como rebaixado quem só jogou o grupo do rebaixamento;
- a virada de ano no rsssf.py e o ano de 2 dígitos (2028, 2033, "0000");
- jogos "(cancelled)" entram como válidos (JOGOS_ANULADOS está vazio);
- travas no testar_carga.py: nome só com dígitos ou com caractere quebrado, ano "0000", clube sem cidade, jogos em dobro;
- W.O. com placar 3-0 (D-59 respondida: A; W.O. sem gols, vitória "awd", como a D-15; ids BRAL1-006, BRPA1-009, BRMT1-008).
Depois reimporte os estaduais.

URGENTE (errado no ar): Carioca com 15 vices errados (BRARJ1-001 a 003); Catarinense com 5 (BRASC1-001 a 004); Goiano 1990 (BRAGO1-001); Paraense 1971, que é cópia de 1970 (BRPA1-001), e os jogos em dobro e o ano trocado (BRPA1-002 e 003); Alagoano 1984, 2008 e 2009 (BRAL1-001 a 003; 1984 pela D-58 respondida: A, tirar os jogos que repetem 1983 e deixar o 1º turno com "jogos incompletos"); vices do Mato-Grossense (BRMT1-001); Gaúcho 1933 "SÃO PAULO-RS" (BRARS1-001); Pernambucano com clubes "16927" e "66985" (BRAPE1-001); Copa do Brasil 2001 com as datas da volta erradas (RC4-001).

Decisões respondidas em 04/12 (docs/revisao/decisoes-guilherme.md, "Respostas do Guilherme (04/12/2026)"), ids liberados:
- D-27: B. Gaúcho 1918 vira edição não oficial, com os três honoríficos e o aviso, sem contar título (BRARS1-012).
- D-56: Cearense 1979 vice Ceará, com nota (BRACE1-001); Goiano 1958 vice Atlético-GO, com nota (BRAGO1-003); Goiano 1985 fica Goiânia, com nota (BRAGO1-004); Paraense 1988 vice Paysandu (BRPA1-007); Alagoano 1957 fica ASA, com a nota "vice em dúvida" (BRAL1-007).
- D-58 e D-59: acima.
Ainda sem resposta (deixe esses ids para o fim): D-60 (completar pelo Futebol Nacional, só depois das correções) e D-63 (identidade de 3 clubes). No plano, a tabela "Numeração das decisões" traduz os ids do revisor (D-BRB-xx, D-BRC-xx) para estes números.

O resto pode esperar: siga o plano de cima para baixo. Ao terminar cada bloco, rode as varreduras (revisao/tela/varredura.py e datas_repetidas.py) e escreva os ids corrigidos em docs/coleta/pedidos.md.
```

---

## Agente 3 (coleta Europa)

```text
Revisão de 03/12: o seu plano é docs/revisao/plano-coleta-europa.md (111 ids abertos, 16 altos). A correção completa de cada id está no docs/revisao/achados.csv, depois de "SUGESTÃO:".

PARADA CURTA antes da Hungria, só para o bloco "Antes da próxima coleta" do plano:
- "rebaixado = não está na temporada seguinte" marca retiradas, fusões e exclusões e esquece play-offs (principal NOR1-002; clubes_de);
- casar a tabela publicada pelo nome, não pela posição (POL1-002, CYP1-001);
- ano "0000" vindo do ogol (SCO1-001) e as datas do ogol de 1960 a 2000;
- punição tirada só da RSSSF (SCO1-003, GDR1-002);
- mando corrigido só pelo football-data (exige 3ª fonte);
- o leitor das eras antigas da it.wiki (vice e mando da volta: RC4-004 e RC4-005), antes de usá-lo em outra liga.

URGENTE (errado no ar): Italiano antigo com 4 vices errados (RC4-004); Grécia, vices de 2007/08 a 2016/17 e de 1932/33 (GRE1-001, pela D-32 b; GRE1-002); Turquia 1946 (TUR1-001); Polônia 1952 (POL1-001); Escócia, Rangers "rebaixado" em 2011/12 (SCO1-004); Bélgica, Lommel e Mouscron (BEL1-001); Holanda 1892/93 e 1896/97 (NED1-001, pela D-40).

Decisões respondidas em 04/12 (docs/revisao/decisoes-guilherme.md, "Respostas do Guilherme (04/12/2026)"), ids liberados:
- D-32 b: A. Grécia 2007/08 a 2016/17: o play-off europeu dá do 2º ao 5º, como a classificação oficial (GRE1-001).
- D-40: B. Holanda: 1892/93 para o HFC e 1896/97 para o RAP; 1888/89 e 1889/90 seguem sem campeão (NED1-001).
- D-29 a: regra nova de identidade (vale para todas as coletas): mudança de cidade do mesmo clube = mesmo clube, com a cidade de cada época na observação; compra de vaga ou de franquia que cria time novo, e refundação = outro clube; troca só de nome ou de sociedade na mesma cidade = mesmo clube; fusão = continuação quando o clube resultante assume a história de um dos dois, senão clube novo. O item 2.2 do docs/coleta/plano-de-coleta.md ainda diz que toda mudança de cidade gera outro clube; vale a D-29 a.
- D-29 c: RDA, Hansa Rostock e Vorwärts num cadastro cada, como está (GDR1-006).
- D-29 h: Innsbruck: Wacker, Swarovski Tirol e Tirol Innsbruck num clube, o de 2002 à parte; Red Bull Salzburg junto do Austria Salzburg, com o nome da época (AUT1-002, AUT1-007).
- D-29 i: Atlético Tetuán e Moghreb Tétouan separados; o Atlético sem o escudo do Moghreb.
- D-62: B. Escócia 1938/39: caem Queen's Park e Raith, com nota da reorganização de 1946 (SCO1-005).
- D-64: FC Nancy e AS Nancy-Lorraine separados (CL4-017); Admira como está (AUT1-007); Dinamarca, clubes de base separados dos "overbygninger" (DEN1-006); FC Neuchâtel à parte do Xamax (SUI1-007); SG Planitz no FSV Zwickau (GDR1-004); só o Motor Dessau junto ao Dessau 05 (GDR1-005); Chemie Leipzig como está, com nota (GDR1-009).
Já valia: D-31 (sem campeão, sem vice; Polônia 1951 com o vice vazio). No plano, a tabela "Numeração das decisões" traduz os ids do revisor (NED-A, SCO-A, D-EUC-xx...) para estes números. Nenhum id seu espera decisão agora.

O resto pode esperar: siga o plano de cima para baixo. Ao terminar cada bloco, rode as varreduras (revisao/tela/varredura.py e datas_repetidas.py) e escreva os ids corrigidos em docs/coleta/pedidos-europa.md.
```

---

## Agente 4 (coleta América do Sul)

```text
Revisão de 03/12: o seu plano é docs/revisao/plano-coleta-sulamerica.md (137 ids abertos, 39 altos). A correção completa de cada id está no docs/revisao/achados.csv, depois de "SUGESTÃO:".

PARE antes da par-2. Quatro revisores acharam o mesmo no código comum, e vai se repetir em toda liga nova. Faça primeiro o bloco "Antes da próxima coleta" do plano:
- datas no rsssf_sul.py: o ano que "vaza" para os jogos seguintes, o mês por extenso ("August 13") e o colchete de data que quebra a linha (ARG2-004, BOL1-007, RC4-003);
- a classificação final descarta a tabela acumulada da temporada (D-02; VEN1-002, BOL1-009, ECU2-001);
- vice só quando há campeão;
- copa_rsssf.py: ignora a disputa do 3º lugar, herda datas e deixa sumir os jogos com placar diferente da ESPN (PARCOPA-001, ARGCOPA-003);
- conferência "clube em duas divisões ao mesmo tempo" (ARG2-002).

URGENTE (errado no ar), em ordem: Colombiano, que perdeu 118 jogos (RC4-002), e os vices e a classificação (CO-001, 002, 004, 006); Argentino (AR-005, 010, 012, 013); Uruguaio (UY-006); Paraguaio (PY-003, 004); Chileno (CH-005, 007, 009); Equatoriano (EC-001, 003); Bolívia (BOL1-001, 002, 005, 009); Venezuela (VEN1-001, 002, 005); 2ª da Argentina (ARG2-001 a 003, 007); 2ª do Equador (ECU2-001 a 003); 2ª do Uruguai (URU2-001); Copa Chile 1983 (CHICOPA-001) e Copa Paraguay (PARCOPA-001).

Decisões respondidas em 04/12 (docs/revisao/decisoes-guilherme.md, "Respostas do Guilherme (04/12/2026)"), ids liberados:
- D-26: A. Argentino 2ª 1970: Ferro campeão, Almirante Brown vice; Morón com a nota "1º da fase regular" (ARG2-001 e a ordem no ARG2-007).
- D-29 f: A. Equador 2ª 1988: clube novo "9 de Octubre de Manta", campeão e 1º, com nota; o Delfín fica com 2 títulos (ECU2-003).
- D-52: A. Copa Chile 1983 = Copa Polla Gol, U. Católica campeã e O'Higgins vice (CHICOPA-001).
- D-54: A. Bolívia 1977-1999: vice = finalista, com o "subcampeón" da FBF na observação (BOL1-002, BOL1-010).
- D-55: 1968 vice Litoral, com nota (BOL1-005); 1963 fica Municipal, com a divergência na observação (BOL1-006).
- D-48: A. Colômbia 2ª 2025 em duas edições: 2025-I (Jaguares, vice Patriotas) e 2025-II (Cúcuta, vice Real Cundinamarca) (COL2-001).
- D-57 a: Colômbia 2ª 2002 vice Alianza Petrolera, com nota (COL2-002). D-57 c: Copa Venezuela 1971 vice UD Canarias, com a divergência na observação (VENCOPA-002).
- D-30: A. Edições de 2026 terminadas entram já, com a fonte que tiver o ano inteiro; confira com a RSSSF quando ela fechar (ARG2-013, COL2-003, ECU2-007).
- D-47: B. Adecuación 2015 com aviso, sem título (VEN1-006).
- D-49: B. Argentina 2ª 2014 sem campeão nas duas zonas, nota "subiram os 5 primeiros de cada zona" (ARG2-011).
- D-50: A. Banfield Athletic 1899-1900 é o Banfield, como está (ARG2-014). D-51: A. 1906 com os reservas do Estudiantes, como está.
- D-65 d: A. Copa Colombia: Depor FC e Atlético FC de Cali juntos (COLCOPA-003).
Já valiam: D-31 (sem campeão, sem vice e sem pódio) e D-02 (ordem final; resolve VEN1-002, BOL1-009, ARG2-007, ECU2-001, URU2-001). No plano, a tabela "Numeração das decisões" traduz os ids do revisor (SAB D-26, D-SAA-01...) para estes números.

O resto pode esperar: siga o plano de cima para baixo. Ao terminar cada bloco, rode as varreduras e escreva os ids corrigidos em docs/coleta/pedidos-sulamerica.md.
```

---

## Agente CONCACAF

```text
Revisão de 03/12: o seu plano é docs/revisao/plano-coleta-concacaf.md (117 ids abertos, 32 altos). A correção completa de cada id está no docs/revisao/achados.csv, depois de "SUGESTÃO:".

PARE antes da nca-1. Os 3 revisores acharam os mesmos defeitos no código comum, e a Nicarágua tem o mesmo formato. Faça primeiro o bloco "Antes da próxima coleta" do plano:
- rsssf_concacaf.py: data no título da fase ("First Leg [Dec 14]") e rodada do mata-mata (principal HON1-001; 1.277 jogos), e o ano no fixa_data (2.002 jogos; 373 em 2027);
- linhas de tabela descartadas: nome com número (Vancouver 86ers, York9), sem ponto na posição, soma errada;
- a conferência "clube que jogou tem de estar na classificação";
- situacao(): vice só com campeão; classificação pela fase alcançada e pela tabela acumulada (D-02); rebaixado não é quem só foi à repescagem;
- guardar os calendários do ogol de cada liga (sem eles não há escudo).

URGENTE (errado no ar): Guatemala com 37 vices errados (GUA1-001, 002); Costa Rica (CRC1-001 a 004); El Salvador (SLV1-001, pela D-43; SLV1-002); EUA (USA1-001, 002); México (MEX1-001); Canadá (CAN1-001, 002); Trinidad e Tobago (TRI1-001 a 005); Curaçao (CUW1-001, 002); Jamaica (JAM1-001 a 003); Suriname (SUR1-001, 002).

Decisões que já valiam (docs/revisao/decisoes-guilherme.md, "Respostas do Guilherme (04/12/2026)"):
- D-31: A. Edição sem campeão não tem vice nem pódio, só a nota (MEX1-001, CUW1-002 e os outros da D-31).
- D-30: A. Edições de 2026 terminadas entram já, com a fonte que tiver o ano inteiro; no Haiti (Clôture 2025/26, HAI1-003), só com uma 2ª fonte.
- D-29 a: regra nova de identidade (vale para todas as coletas): mudança de cidade do mesmo clube = mesmo clube, com a cidade de cada época na observação; compra de vaga ou de franquia que cria time novo, e refundação = outro clube; troca só de nome ou de sociedade na mesma cidade = mesmo clube; fusão = continuação quando o clube resultante assume a história de um dos dois, senão clube novo. O item 2.2 do docs/coleta/plano-de-coleta.md ainda diz que toda mudança de cidade gera outro clube; vale a D-29 a.
Decisões respondidas em 09/12 ("Respostas do Guilherme (09/12/2026)"), ids liberados:
- D-43: A. El Salvador, Clausura 2020: sem campeão (como o Clausura 2023), com nota, e sem vice (SLV1-001).
- D-41: B. Trinidad e Tobago 1982 e 1983: Defence Force (liga da federação), ASL Sports na observação. Muda a decisão de 02/12, pela prova nova da RSSSF (TRI1-008).
- D-29 d: A. Atlante e Necaxa: um clube só cada, com a cidade de cada época (MEX1-011).
- D-29 g: A. Hércules de 2025 (vaga do Once Deportivo) separado do campeão de 1927-1930; o escudo de 1904 sai do clube de 2025 (SLV1-009).
- D-32 a: B. México, torneios curtos: ordem por fase alcançada em todos, como a D-02 (MEX1-006).
- D-33: A. Artilheiro da MLS só da fase regular, a Chuteira de Ouro oficial (USA1-010).
- D-42: A. Haiti 1996: Aigle Noir, como está, com a divergência na observação (HAI1-004).
- D-65: Toronto Metros-Croatia e Toronto Blizzard juntos (USA1-012); ASL com os nomes de época "New York Giants (1923)" e "New York Nationals" (USA1-013); Honduras: Progreso = Honduras Progreso (HON1-004).
Nenhum id seu espera decisão agora. No plano, a tabela "Numeração das decisões" traduz os ids do revisor (D-CCA-x, D-CCC-0x...) para estes números.

O resto pode esperar: siga o plano de cima para baixo. Ao terminar cada bloco, rode as varreduras e escreva os ids corrigidos no seu arquivo de pedidos em docs/coleta/.
```

---

## Agente Ásia

```text
Revisão de 03/12: o seu plano é docs/revisao/plano-coleta-asia.md (25 ids abertos, 3 altos). A correção completa de cada id está no docs/revisao/achados.csv, depois de "SUGESTÃO:".

PARADA CURTA antes do qat-1, só para os leitores da RSSSF (bloco "Antes da próxima coleta" do plano):
- _data() lê linha de autores como data ("[Junior 6]" vira 6 de junho), o que deixou datas impossíveis no banco e apagou autores (KSA1-001, IRN1-001; o mesmo código está na uae-1 e na kor-1);
- rodada sem data herda a data anterior (KSA1-002);
- formatos de tabela que o leitor da uae-1 não lê;
- o ano pela janela da temporada.

URGENTE (errado no ar): Emirados, campeão fora da tabela em 1982/83, 1985/86 e 1989/90 (UAE1-001 a 003).

Decisões respondidas em 04/12 (docs/revisao/decisoes-guilherme.md, "Respostas do Guilherme (04/12/2026)"):
- D-30: A. Edições de 2026 terminadas entram já, com a fonte que tiver o ano inteiro (site da liga, ESPN, transfermarkt, Wikipédia); confira com a RSSSF quando ela fechar (KOR1-002: K League 2026, FC Seoul).
- D-29 a: regra nova de identidade (vale para todas as coletas): mudança de cidade do mesmo clube = mesmo clube, com a cidade de cada época na observação; compra de vaga ou de franquia que cria time novo, e refundação = outro clube; troca só de nome ou de sociedade na mesma cidade = mesmo clube; fusão = continuação quando o clube resultante assume a história de um dos dois, senão clube novo. O item 2.2 do docs/coleta/plano-de-coleta.md ainda diz que toda mudança de cidade gera outro clube; vale a D-29 a.
- D-37: o agente 1 informa que o pódio da uae-1 já mostra só o campeão oficial (b8b5f551); os UAE1-001 a 003 continuam seus (completar as tabelas, para o 1º da tabela ser o campeão).
Decisões respondidas em 09/12 (mesmo arquivo, "Respostas do Guilherme (09/12/2026)"):
- D-29 b: A. Paykan (Teerã, Qazvin 2008-2012 e Qods desde 2013) é um clube só, com as cidades na observação (IRN1-008).
- D-53: B. Japão 2026: o torneio especial do 1º semestre entra com aviso, sem contar título, até a J.League dizer se conta (JPN1-003).
Nenhum id seu espera decisão agora. No plano, D-ASI-01 = D-29, D-ASI-02 = D-53, D-ASI-03 = D-30.

O resto pode esperar: siga o plano de cima para baixo. Ao terminar cada bloco, rode as varreduras e escreva os ids corrigidos no seu arquivo de pedidos em docs/coleta/.
```

---

## Agente Oceania

```text
Revisão de 03/12: o seu plano é docs/revisao/plano-coleta-oceania.md (14 ids abertos, 1 alto). A correção completa de cada id está no docs/revisao/achados.csv, depois de "SUGESTÃO:".

PODE SEGUIR, mas antes da asa-1 faça o bloco "Antes da próxima coleta" do plano e reimporte as 9 ligas:
- datas com "?" ("[May 18?]") no rsssf_oce.py: 35 jogos em 7 ligas (FIJ1-002);
- o ano pela janela da temporada;
- clube excluído listado no fim da tabela com "-." é descartado (SAM1-001).

URGENTE (errado no ar): Nova Caledônia 1998, sem a final (NCL1-001; o defeito é do ler.linhas() da ncl-1).

Decisões que já valiam (docs/revisao/decisoes-guilherme.md, "Respostas do Guilherme (04/12/2026)"):
- D-31: A. Edição sem campeão não tem vice nem pódio, só a nota.
- D-29 a: regra nova de identidade (vale para todas as coletas): mudança de cidade do mesmo clube = mesmo clube, com a cidade de cada época na observação; compra de vaga ou de franquia que cria time novo, e refundação = outro clube; troca só de nome ou de sociedade na mesma cidade = mesmo clube; fusão = continuação quando o clube resultante assume a história de um dos dois, senão clube novo. O item 2.2 do docs/coleta/plano-de-coleta.md ainda diz que toda mudança de cidade gera outro clube; vale a D-29 a.
Decisões respondidas em 09/12 ("Respostas do Guilherme (09/12/2026)"), ids liberados:
- D-32 c: B. Samoa 2024: a tabela é a soma de todas as fases, que é o critério do título (SAM1-002).
- D-66 d: B. Papua-Nova Guiné: o "Lae FC" de 2014 é o Lae City; o vice de 2014 passa ao Lae City, com observação. Muda a decisão de 24/11, pela prova nova (ogol "Lae City Dwellers FC"; Wikipédia en "formal successor of Lae F.C.") (PNG1-002).
- D-66 e: A. Nova Zelândia: Tauranga City United = Tauranga City; Takapuna City = Takapuna (NZL1-001, NZL1-002).
- D-66 f: A. Papua-Nova Guiné: Admiralty Palaiau e Admiralty Island separados até achar fonte; pesquise e anote o que achar (PNG1-003).
Nenhum id seu espera decisão agora. No plano, OCE-D1, D2 e D3 = D-66 d, e e f; OCE-D6 = D-32 c.

O resto pode esperar: siga o plano de cima para baixo. Ao terminar, rode as varreduras e escreva os ids corrigidos no seu arquivo de pedidos em docs/coleta/.
```

---

## Agente África

```text
Revisão de 03/12: o seu plano é docs/revisao/plano-coleta-africa.md (67 ids abertos, 11 altos). A correção completa de cada id está no docs/revisao/achados.csv, depois de "SUGESTÃO:".

PARADA CURTA antes da civ-1, para o bloco "Antes da próxima coleta" do plano:
- o ano pela janela da temporada (_acerta_anos) no egy-1, no mar-1 e no tun-1: cerca de 6.400 jogos com o ano errado (EGY1-001, MAR1-003, TUN1-001);
- linha de data com texto ("[Mar 26, Lukala]", "First leg [Mar 2]") e "[May 14, replay]" (RSA1-009, TAN1-001);
- a conferência do campeão com a Wikipédia nunca rodou: wiki_tabelas.campeoes() devolve vazio, e o nome não reconhecido segue sem campeão em vez de parar (NGA1-003);
- podio() reordena pelo vice da lista da RSSSF (MAR1-001);
- autores com lixo e nome de clube com número.
Depois reimporte as ligas afetadas.

URGENTE (errado no ar): Marrocos 1972/73 e 1973/74 (MAR1-001, 002); Argélia 1999/00 e 2019/20 (ALG1-001, 002); Egito 1977/78 e 1993/94 (EGY1-002, 003); Nigéria, 3 títulos faltando (NGA1-001); Gana 1969 e 1970 (GHA1-001).

Decisões que já valiam (docs/revisao/decisoes-guilherme.md, "Respostas do Guilherme (04/12/2026)"):
- D-31: A. Edição sem campeão não tem vice nem pódio, só a nota. O painel já trata (agente 1); no seu pacote, não grave vice em edição abandonada ou sem título (Egito, Tunísia, Angola, RD Congo, Gana, Nigéria).
- D-29 a: regra nova de identidade (vale para todas as coletas): mudança de cidade do mesmo clube = mesmo clube, com a cidade de cada época na observação; compra de vaga ou de franquia que cria time novo, e refundação = outro clube; troca só de nome ou de sociedade na mesma cidade = mesmo clube; fusão = continuação quando o clube resultante assume a história de um dos dois, senão clube novo. O item 2.2 do docs/coleta/plano-de-coleta.md ainda diz que toda mudança de cidade gera outro clube; vale a D-29 a.
Decisões respondidas em 09/12 ("Respostas do Guilherme (09/12/2026)"), ids liberados:
- D-57 b: A. Nigéria 1995: vice Gombe United, com a nota "tabela antes do fim" (NGA1-001).
- D-61: Tunísia: Wikipédia fr só onde ela cita fonte (kawarji.com e RSSSF) (TUN1-002); Argélia: os 16 jogos de 1974/75 e 1975/76 pela fr, com a fonte escrita e aviso no formato (ALG1-003); Marrocos 1973/74: a fr só para o vice e a tabela, com aviso (MAR1-002).
- D-28: A. Sudão 2026: o Al-Hilal fica com o título; troque só se o CAS mudar (SDN1-001). Confira o CAS de tempos em tempos.
- D-44: A. Sudão: lista da RSSSF, com aviso de que a contagem local é outra; 1988 com nota (as Wikipédias dão Al-Mourada) (SDN1-003).
- D-45: B. Mali: 1993/94 para o Stade Malien (edição só com o campeão), se a página da FIFA confirmar ao abrir; 1990/91 sem campeão (MLI1-003).
- D-29 e: B. África do Sul: como está (troca de cidade no meio da temporada fica no clube daquela temporada, com nota).
- D-46: A. Marrocos colonial: RSSSF, 1919/20 US Marocaine e 1942/43 abandonado (MAR1-004).
- D-66 a: Racing Club Marocain = Racing Casablanca (MAR1-005). D-66 b: Highlands Park (1959) separado do (1990) e do Welkom Eagles 1993; Fairway Stars = Free State Stars; PUBS 1990 = Rangers renomeado; Botafogo de Buéa e de Douala são dois (RSA1-002 a 004, CMR1-001). D-66 c: Angola: juntar Desportivo da TAAG = ASA, Diabos Verdes = Leões de Luanda = Sporting de Luanda, Estrela Vermelha = Mambroa = Benfica do Huambo; Desportivo da Chela e Benfica do Lubango ficam separados (ANG1-003 a 006).
Nenhum id seu espera decisão agora. No plano, a tabela "Numeração das decisões" traduz os ids do revisor (D-AFA-xx, D-AFB-xx, D-AFC-xx) para estes números.

O resto pode esperar: siga o plano de cima para baixo. Ao terminar cada bloco, rode as varreduras e escreva os ids corrigidos no seu arquivo de pedidos em docs/coleta/.
```
