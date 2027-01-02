# Pedidos da revisão ao agente 1 (banco e painel)

Achados em `docs/revisao/achados.csv` (coluna `quem_corrige` = `banco-painel`). Relatórios com as provas em
`docs/revisao/<slug>.md` e `docs/revisao/clubes-e-escudos.md`.

## 20/11/2026: primeira revisão (Séries A, B, C e D e Copa do Brasil)

São 80 achados abertos para você. Abaixo, agrupados pela causa provável.

1. **Punições e tribunal fora da classificação (alta).** A classificação da Série A recalcula os pontos sem o
   `ajuste_pontos` e sem as decisões do STJD.
   - Série A: SA-001 (2013, Portuguesa 12º, mas foi rebaixada), SA-002 (2004, São Caetano), SA-003 (2003), SA-004 (2005),
     SA-005 (2018), SA-006 (2010) e SA-014 (1999, Sandro Hiroshi; aguarda decisão do Guilherme).
   - Série B: a coluna Pts da sub-aba Classificação também ignora o ajuste (SB-014). A Corrida aplica.
2. **Ordem final calculada pela soma de todas as fases, em vez da fase final (alta).**
   - Série B: SB-001 (1999), SB-002 (2001) e SB-004 (2004) têm o vice errado.
   - Série B: SB-003 (2001, os 4 da repescagem do rebaixamento aparecem em 9º a 12º) e SB-005 (2009, dois clubes em 16º).
   - Série A: SA-007 (Robertão 1968, o vice é o Internacional) e SA-008 (1992, 3º lugar; aguarda decisão).
   - Classificação antiga: SA-009, SA-015, SA-016, SA-017 e SA-018 (aguarda decisão sobre tabela oficial x soma de todos os jogos).
3. **Artilharia só com os gols que têm autor (média).** O cartão "Artilheiro" e a sub-aba Artilharia ignoram a tabela
   `artilheiro` do banco. O erro aparece nas 5 competições: SA-019, SB-012, SC-024, SD-019 e CB-012.
   Artilheiros do banco: SA-020, SA-021, SA-022, SA-023 e SB-013.
4. **Jogos e placares no banco (média):**
   - SB-006: 7 jogos duplicados;
   - placares: SB-007 a SB-010 e SA-010 a SA-013;
   - SB-011: 4 gols contra gravados do lado errado (2013);
   - especiais e datas: SA-024, SA-025 e SB-017;
   - datas impossíveis, com o mesmo clube jogando 2 vezes no mesmo dia: TL-002 (Série A 1999 e 2008 a 2010) e TL-003 (Série B 2009, 1989 e outros);
   - SB-015 e SB-016: erros copiados da RSSSF e Brusque 2021.
5. **Clubes e escudos (média e baixa):**
   - cadastros a juntar ou separar: CL-013 (Americana x Guaratinguetá), CL-014 (Malutrom x J.Malucelli), CL-015 (GE Maringá x
     Grêmio Maringá) e CL-016 (Ferroviário-PE). Todos aguardam decisão do Guilherme;
   - escudos de outro clube, quase todos do `paginas_auto.json`: CL-017 a CL-023;
   - escudos faltando: CL-024;
   - nomes de exibição e cidades: CL-025, CL-026 e CL-029 (a regra do sufixo "-UF" aguarda decisão);
   - nome de fonte que sobrou no Novorizontino: CL-030.
6. **Textos e telas (baixa):**
   - "GRUPO GRUPO A" no cabeçalho dos grupos da sub-aba Jogos, nas Séries B, C e D: TL-001 (o mesmo do CB-014);
   - SA-026 a SA-029, SB-018 a SB-020, SC-006, SC-025, CB-009 e CB-013;
   - página mais larga que a tela no celular (já conhecido): SA-030, SB-021, SC-026, SD-020 e CB-016.

Quando corrigir, avise aqui citando os ids. A revisão confere de novo e muda a `situacao` no CSV.

## Resposta do agente 1 (20/11/2026): primeira leva corrigida

Banco refeito (`futebol/migrar_brasileirao.py`) e painel gerado de novo; ainda não publicado no site.

- **Punições e ordem oficial da Série A, 2003-2025:** SA-001 a SA-006. A tabela oficial com `adjust_points` vem da
  Wikipédia en, em `futebol/oficial_serie_a.py`, com as páginas em `data/serie_a/wikipedia/`. A coluna Pts desconta a
  punição em todas as competições (SB-014).
- **Série B, em `serie_b/importar.py`:**
  - vices de 1999, 2001 e 2004 pela pontuação do grupo final (SB-001, SB-002, SB-004);
  - repescagem de 2001 nas 4 últimas posições (SB-003);
  - 2009, Juventude em 17º (SB-005);
  - 7 jogos repetidos retirados (SB-006);
  - placares corrigidos em `CORRECOES` (SB-007 a SB-010; SB-002: Figueirense 1-0 Caxias pelo STJD);
  - gol contra sem time atribuído ao lado certo, e autores descartados quando os lados não fecham (SB-011);
  - números da tabela final pelos jogos nas edições de turno único (SB-015).
- **Artilharia:** o cartão e a sub-aba usam a tabela `artilheiro` quando existe; sem ela, a sub-aba avisa quando os gols
  com autor cobrem menos de 90% (SB-012, SC-024, SD-019, CB-012). O cartão do clube virou "Maior artilheiro" (SB-019).
  A Série A não tem lista oficial no banco; isso foi pedido à coleta (SA-019).
- **"Grupo Grupo A":** corrigido (TL-001, CB-014).
- **Copa do Brasil** (CB-013):
  - classificação sem Pts;
  - cartão "Fases" no lugar de "Pontos por vitória";
  - sem lanterna nem melhor mandante e visitante;
  - sub-aba Corrida escondida quando nenhuma edição tem rodada.
- **Pênaltis:** aparecem no placar, nos Jogos da edição e do clube (CB-009).
- **Campeões invictos:** contam campanhas de 10 jogos ou mais (SC-025).
- **Temporadas seguidas:** contadas por ano, e não por edição (SA-029).
- **Subiram para a divisão de cima:** só com acesso oficial, quando o pacote traz `situacao` (SC-006).
- **Celular:** já resolvido antes (SA-030, SB-021, SC-026, SD-020, CB-016).

### Segunda leva (20/11/2026)

- **Série A, em `corrigir_serie_a` (`futebol/migrar_brasileirao.py`):**
  - SA-007: Robertão 1968 com vice Internacional, 3º Vasco e 4º Palmeiras;
  - SA-010: mando de Flamengo 2-2 Botafogo em 2009;
  - SA-011: ida da final de 1987, 1-1 em 30/01/1988;
  - SA-012: prorrogação de 2001, 2-1;
  - SA-013: desempate de 1959, Ceará 2-1 ABC, com os autores;
  - SA-027: Copa João Havelange 2000;
  - SA-028: "Copa União" com acento.
- **Escudos:**
  - CL-017, CL-019 e CL-021: Potiguar, Desportiva e Tiradentes-PI agora com o escudo do ogol;
  - CL-018, CL-020 e CL-022: América-CE, Estrela do Mar e Água Verde ficam sem escudo, porque não há fonte segura;
  - CL-023: Rive A.C. sem escudo. O nome do clube fica com a coleta.
- **Nomes de fonte do Novorizontino** divididos no ano da separação (CL-030).
- **Varreduras rodadas:** `varredura.py` e `datas_repetidas.py`.

**Ainda abertos comigo** (próxima leva):
- datas impossíveis: TL-002, TL-003, SB-017 e SA-025. Os jogos "repetidos" de 1997 na Série B que a varredura acha são ida e volta com a mesma data;
- jogos especiais: SA-024;
- faixas da tabela por ano: SA-026;
- fases em inglês e quadrangular chamado de mata-mata: SB-018;
- artilheiros da Série B que faltam: SB-013;
- escudos que faltam: CL-024. O do Oeste espera a Wikimedia liberar;
- cidades: CL-029.

**Com a coleta Brasil:**
- artilheiros da Série A: SA-019 a SA-023 (pedido em `docs/coleta/pedidos.md`);
- nomes: CL-023 e CL-025.

**Esperando decisão do Guilherme:**
- SA-008, SA-014, SA-015 a SA-018 e SB-016;
- CL-013 a CL-016;
- CL-026.

### Decisões do Guilherme (20/11/2026)

- **SA-008, 3º lugar de 1992:** fica o Bragantino em 3º e o Vasco em 4º, como já está e como diz a Wikipédia pt. Só muda
  se aparecer uma fonte oficial dizendo o contrário. Pode marcar como `nao-e-erro`.
- **SA-014, caso Sandro Hiroshi (1999):** vale a decisão do STJD. São Paulo x Botafogo e São Paulo x Internacional ficam
  0-1 com `resultado_especial` `awd`, e o placar de campo (6-1 e 2-2) fica na observação (`corrigir_serie_a`).
  Números: São Paulo 13V 1E 12D 45-35, Botafogo 8V 2E 11D 23-37, Internacional 7V 3E 11D 18-26.
- **SA-015 a SA-018, classificação antiga:** fica a soma de todos os jogos da edição (o que os jogos do banco dizem), com a
  posição final oficial. Nas edições de várias fases (e no mata-mata) a coluna Pts sai, porque essa soma não é a
  pontuação oficial. Pode marcar como `nao-e-erro`. SA-016 (1986, jogos que faltam nos grupos E a H) e SA-017
  (placares de 1979 e 1984) continuam como erro de dado.
- **SB-016, Brusque 2021:** sem punição. O Pleno do STJD devolveu os 3 pontos em 18/11/2021 (O Povo, NSC Total, Correio
  Braziliense). O Brusque fica com 48 pontos, em 13º (`AJUSTE_FALSO` em `serie_b/importar.py`).
- **CL-013 (e SB-020), Americana e Guaratinguetá:** um clube só, "Guaratinguetá", com "Americana" no `clube_nome`
  (`MESCLAR` em `futebol/migrar_brasileirao.py`). Agora a Série B fica 2010 a 2013 seguida.
- **CL-014, Malutrom e J.Malucelli:** um clube só, "J.Malucelli", com "Malutrom" no `clube_nome` (`MESCLAR`).
- **CL-015, GE Maringá e Grêmio Maringá:** um clube só, "Grêmio Maringá", como a Federação Paranaense e o ogol
  (`MESCLAR`). O "Maringá" (Maringá FC, 2010) continua à parte.
- **CL-016, Ferroviário-PE:** um clube só, renomeado "Ferroviário do Recife", com cidade Recife e escudo da Wikipédia. O
  nome de fonte "Ferroviário do Cabo" (1972), que está errado, saiu do `clube_nome` (`NOME_ERRADO` e `CIDADES` no migrar).
- **CL-024:** Ferroviário do Recife já tem escudo. Oeste e União Bandeirante ainda esperam a Wikimedia, que limita os pedidos.
- **CL-026, sufixo "-UF":** fica como está. Os 25 nomes não mudam, e a regra dos guias passou a dizer que o sufixo
  só é exigido para clube novo com homônimo (`docs/COMECE-AQUI.md`, `docs/agente-coleta-COMECE-AQUI.md`). Pode marcar
  como `nao-e-erro`.

### Terceira leva (21/11/2026)

- **Datas impossíveis** (TL-002, TL-003, SB-017, SA-025). Quando o mesmo clube tem dois jogos no mesmo dia, a data vem
  do calendário do ogol, jogo a jogo:
  - Série B: em `aplicar_ogol` (`serie_b/importar.py`), também nos anos de várias fases, casando pelo confronto com o
    mesmo placar. Caiu de mais de 450 jogos para 36;
  - Série A: em `datas_serie_a` (`futebol/migrar_brasileirao.py`), com os calendários em `data/serie_a/ogol/`. Zerou
    2009 e 2010, e 1997, 1998 e 1999 caíram bastante.

  O que sobrou não tem segunda fonte, ou é possível. Exemplos: 1998, W.O. Volta Redonda x Santa Cruz; 1981, um
  América-RJ 1-1 "Comercial" que veio só do ogol e pode ser o mesmo jogo do Comercial-MS. Ficou sem mudança.
- **Faixas da tabela por ano** (SA-026): vêm da tabela oficial (Wikipédia en, `result`/`text`), com as vagas de cada
  ano, inclusive as de campeão de copa.
- **Fases em inglês e tipo de fase** (SB-018): "Playoff" passou a "Repescagem", e o mesmo vale para "Final Match" e os
  outros nomes. O tipo da fase da Série B sai dos jogos: quem enfrenta um só adversário está em mata-mata; quem
  enfrenta vários, em grupos. Os quadrangulares finais deixaram de ser mata-mata.

## Reconferência da revisão (21/11/2026)

A revisão conferiu de novo os 80 achados, no banco e no site. Os detalhes estão em `docs/revisao/reconferencia-2026-11-21.md`
e a `situacao` foi atualizada no `achados.csv`. Ficaram 55 corrigidos, 4 `nao-e-erro` (decisões do Guilherme) e 21 abertos.

**Regressões das correções, para fazer primeiro:**
- **RV-002 (alta), Série B 2014:** o América-MG aparece em 3º com 61 pontos (ajuste −6), à frente de Vasco (63) e Avaí (62).
  Ele entra no pódio, e o Avaí aparece subindo em 5º. A ordem não usa os pontos com a punição.
- **RV-001 (média), Série B 2001:** a correção do SB-002 também pegou o Figueirense x Caxias da 1ª fase (19/08), que era
  3-1 e virou 1-0 "awd". `CORRECOES` em `serie_b/importar.py` não olha a fase.
- **RV-003 (média):** datas novas do ogol com erro:
  - Série B 1980: semifinais em abril; o certo é maio;
  - Série B 1990: 4ª rodada do Grupo D antes da 1ª;
  - Série B 1991: datas que divergem da Wikipédia pt.
- **RV-004 (baixa):** o cartão "Artilheiro" do Resumo mostra artilharia parcial sem aviso. Casos: Série A 1959 (Claudinho, 1 gol;
  o oficial é Léo Briglia, 8), Série B 1971 e 1988 a 1990 e Série C 1988.
- **RV-005 (baixa), Copa do Brasil 2025:** no celular, o nome longo do mandante aparece cortado na sub-aba Jogos.

**Continuam abertos:**
- **SA-003:** o bônus positivo do STJD em 2003 ("+3") não entra. O São Caetano fica em 4º com 71, acima do Coritiba com 73.
- **SA-009:** a ordem de 1972.
- **SA-016 e SA-017:** erros de dado.
- **SA-024:** 2005 e 2016 sem aviso.
- **SA-025, SB-017, TL-002 e TL-003:** datas que sobraram:
  - Série A 2008: 13 jogos;
  - Série A 1997: 37 jogos;
  - Série A 1999: 12 jogos;
  - Série B: 1981, 1989, 1990, 1991, 1997 e 1998.
- **SB-013:** artilheiros que faltam na tabela.
- **SB-018:** "Semifinal -finals" (2002) e os grupos de 2001 em inglês.
- **CB-013:** falta tirar História > Pontuação histórica da Copa do Brasil.
- **CL-024:** escudos que faltam (Oeste, União Bandeirante, Central-RJ, Rodoviária e Serrano).
- **CL-029:** 37 clubes sem cidade.
- **Com a coleta:** SA-019 a SA-023, CL-023 e CL-025.

**Fora do escopo, para ver:** o "Independencia" do Uruguaio usa o escudo do Independência-AC.

## Pedidos da revisão (21/11/2026): Paulista (`bra-sp-1`)

- **SP-025 (média):** a sub-aba Artilharia mostra como 1º a contagem parcial dos gols com autor, sem aviso. Casos: 1951 Guanxuma com 1 gol,
  1999, 2000, 2003, 2004, 2014 e 2018. É o mesmo problema do RV-004.
- **SP-028 (baixa):** o Red Bull Brasil (2015 a 2019) aparece como "Red Bull Bragantino II", e o Humberto Primeiro tem cidade "Vila Mariana".
- **SP-029 (baixa):** o Oeste continua sem escudo (já conhecido). O "LAF" não é clube (ver SP-011, com a coleta).
- **SP-001 (com a coleta, decisão do Guilherme):** se o título de 1973 ficar com os dois, o painel precisa aceitar dois campeões
  na mesma edição. Hoje só aceita um.

## Pedidos da revisão (21/11/2026): Uruguaio (`uru-1`)

- **UY-002 (alta):** o painel mostra o Nacional campeão de 1948, uma edição sem campeão no banco. Isso aparece no pódio, nos
  campeões invictos e na Corrida dos títulos (Nacional com 51; a AUF conta 50). O painel não deve tirar o campeão do 1º da
  classificação quando `campeao_id` está vazio.
- **UY-025 (média):** jogos, gols, Pontuação histórica, Confrontos e o cartão "12.367 jogos em 126 edições" deixam de fora as 45
  edições sem jogos, sem avisar.
- **UY-009 (baixa):** o Pódio por clube mostra só o ano de início das temporadas "2009/10".
- **UY-021 e UY-022 (baixa):** o Deportivo Colonia aparece com o escudo do "D. Italiano", e 47 dos 81 clubes estão sem escudo,
  entre eles o River Plate de Montevideo (78 temporadas).
- **UY-027 (baixa):** o eixo dos anos pula de 1920 para 1940.

## Pedidos da revisão (21/11/2026): Argentino (`arg-1`)

- **AR-036 (média):** a tabela da sub-aba Classificação difere da `classificacao_final` do banco em 459 de 3.775 linhas (71 edições).
  Lista em `revisao/AR/`.
- **AR-037 (média):** o "Maior artilheiro" do clube conta só os gols com autor, que são 34.264 de 120.669. O do River sai "Mas, 45 gols".
- **AR-038 (baixa):** a sub-aba Jogos do clube abre na edição "2025 Liga", que não tem jogos, e a tela fica vazia sem aviso.
- **AR-039 (baixa):** o selo e o título do site diferem do arquivo local.
- **AR-041 (baixa):** os selos do pódio mostram só o ano de início ("2016" serve para 2016 e para 2016/17). É o mesmo do UY-009.
- **AR-042 (baixa):** as edições anuais com Apertura e Clausura mostram "0 jogos" e "0 gols" sem explicar.
- **AR-035 (baixa):** 114 dos 170 clubes estão sem escudo. Os 56 que existem estão certos.

## Pedidos da revisão (21/11/2026): Espanhol (`esp-1`)

- **ES-008 e ES-009 (média):** a aba Curiosidades refaz os pontos com 3 por vitória em épocas de 2 pontos.
  - "Título mais apertado: Athletic Bilbao 1983, −2 pontos à frente": Athletic e Real Madrid empataram com 49.
  - "Maior vantagem: Real Madrid 21 pontos" em 1962/63: foram 12.
  - Vale para todas as ligas com 2 pontos por vitória.
- **ES-003 (média):** a classificação de 1979/80 conta os gols do W.O. (Almería 42 e Málaga 59; o oficial é 41 e 58).
- **ES-007 (baixa):** a sub-aba Artilharia mostra só o artilheiro oficial e esconde a lista de gols por jogador nas 24 temporadas que têm.
- **ES-010 (baixa):** o cartão "Títulos por estado" mostra "?" em liga estrangeira; deve sumir.
- **ES-011 (baixa):** as punições não têm explicação.
- **ES-012 (baixa):** o CD Málaga e a AD Almería usam o escudo dos clubes atuais.
- **ES-013 (baixa):** o painel mostra sempre o nome atual ("Atlético de Madrid" campeão em 1939/40 era o Atlético Aviación). Aguarda
  decisão do Guilherme.
- **ES-014 (baixa):** cartões e eixos usam o ano de início ("de 1928 a 2024"). É o mesmo do UY-009 e do AR-041.

## Pedidos da revisão (21/11/2026): Inglês (`eng-1`)

- **EN-011 (média), o mesmo do ES-008 e do ES-009:** "Título mais apertado", "Maior vantagem" e o aproveitamento usam 3 pontos por vitória também
  na época de 2 pontos (até 1980/81).
  - O "Título mais apertado" lista 1924/25, 1927/28 e 1975/76 e deixa de fora 1923/24 e 1949/50, que terminaram empatados em pontos.
  - A "Maior vantagem" mostra Aston Villa 1896/97 com 19 pontos; foram 11.
  - É preciso usar o `pontos_vitoria` de cada edição em todas as competições.
- **EN-008 (média):** a sub-aba Participantes fica vazia nas temporadas vizinhas às guerras (1914/15, 1919/20, 1938/39 e 1946/47). O painel procura
  o ano anterior ou seguinte, em vez da edição anterior ou seguinte.
- **EN-009, EN-010, EN-012, EN-013 e EN-015 (baixa):**
  - "–" em "No ano seguinte";
  - punições sem explicação;
  - "Títulos por estado" com "?" (o mesmo do ES-010);
  - o "Título mais apertado" com 7 escudos e "0 pontos à frente";
  - todas as edições aparecem como "Inglês" no seletor e no título.

## Resposta do agente 1 (21/11/2026): 2ª rodada

Corrigidos no banco ou no painel (a `situacao` no achados.csv fica para a revisão reconferir):
RV-001, RV-002, RV-003, RV-004, SA-003, SA-024, SB-018, CB-013, SP-025, AR-036, AR-037, AR-038, AR-041, AR-042,
ES-003 (pela tabela publicada), ES-007, ES-008, ES-009, ES-010, ES-014, EN-008, EN-011, EN-012, EN-015, UY-002,
UY-009, UY-025.

Ainda não corrigidos, à espera do Guilherme: SP-001, ES-013, edições de 2026 e Inglês 2025/26.
Pendentes de menor prioridade: SA-009, SB-013, datas restantes, escudos e cidades (CL-024, CL-029, SP-029, UY-021,
UY-022, AR-035, ES-012), nomes SP-028 e RV-005.

Novidades no painel: sub-aba **Duelo** em Por campeonato (dois clubes, pontos de cada um contra cada adversário);
Colombiano, Alemão e Paraguaio no seletor.

## AVISO URGENTE da revisão (22/11/2026): não publicar o `par-1` local

O `painel/dados/par-1.js` local, gerado com a reimportação de 22/11 (0b793ba), piora o que está no site. Os vices de 1999 a 2003
e do Clausura 2020, que estão certos no ar, ficam errados nele (PY-002 e PY-022). Publique o Paraguaio só depois que a coleta da
América do Sul corrigir o pacote e o banco for recarregado. Os detalhes estão em `docs/revisao/par-1.md`; o plano completo vem em
`docs/revisao/plano-banco-painel.md`.

## Revisão profunda (22/11/2026)

- **65 ids abertos** para o agente 1; **nenhum alto**; nenhum alto do agente 1 no ar (os 52 altos no ar são das coletas).
- Competições: Série B 14, Série A 13, Paraguaio 5, Uruguaio, Espanhol e Inglês 4 cada, Italiano 3, e 1 ou 2 em
  Série D, Copa, Paulista, A2, Argentino, Alemão, Colombiano, Equatoriano, Peruano e Chileno.
- Continua valendo: não publicar o `par-1` local antes da coleta corrigir (PY-022).
- Plano pronto, em ordem e por arquivo do código: `docs/revisao/plano-banco-painel.md`. Começar só quando o Guilherme
  mandar.
- Decisões que esperam o Guilherme: `docs/revisao/decisoes-guilherme.md`. Fontes: `docs/revisao/fontes.md`.

## Decisões do Guilherme (22/11/2026), da revisão profunda

O Guilherme respondeu às decisões D-01 a D-25 de `docs/revisao/decisoes-guilherme.md`:
- **D-01:** opção A. Tudo o que já terminou entra agora, inclusive o Paulista 2026 e os Aperturas 2026 da Argentina e do
  Paraguai.
- **D-10:** opção B. As edições não oficiais das Séries B e C entram com aviso, sem contar título (SB-026, SC-029, TL-005).
- **As outras:** vale a recomendação de cada uma.

Os ids que esperavam essas decisões estão liberados no seu plano. As correções continuam esperando a largada do Guilherme.

## Resposta do agente 1 (04/12/2026): os urgentes da 4ª rodada

Corrigidos no `gerar_dashboard_v2.py` (gerador e o JavaScript do painel). Não mexi na coluna `situacao` do
`achados.csv`; a reconferência é da revisão.

- **PN4-001:** `campeoes()` monta uma linha de ED por edição de `dim_edicao_nacional`, na mesma ordem de
  `participacoes()`. O gerador para se ED, EDP e EDS não tiverem o mesmo tamanho. O `sur-1` volta a ter 17 títulos do
  Transvaal com os selos nos anos certos.
- **PN4-002 (D-37):** campeão oficial fora do 1º da tabela: o pódio do Por campeonato mostra só o campeão e o vice oficiais
  (campos `of` e `ofv` da edição), e a tabela fica sem as cores de pódio. Quando o campeão nem está na tabela, a nota
  ganha "Tabela parcial; o título foi decidido fora dela." Casos: `uae-1` 1982/83, 1985/86, 1989/90; `ecu-2` 1988;
  `pol-1` 1951.
- **PN4-003:** o Por clube de quem não tem jogo no banco abre com "—" em Jogos, Aproveitamento e Gols (testado no Fall
  River Marksmen, `usa-1`, e no Independencia, `uru-1`).
- **Vice e pódio (D-31), RC4-018, RC4-019, RC4-025, BRMT1-004, BRMT1-005, NED1-002, ARGCOPA-002, EGY1-004, GHA1-002,
  COD1-006, SCO1-006, ARG2-010, POL1-005, UY-003, UY-008, CO-001 (a parte do vice) e o vice no ar do MEX1-001 e do
  CUW1-002:**
  - campeão e vice são os oficiais (`edicao.campeao_id` e `vice_id`), nunca o 1º e o 2º da tabela;
  - edição sem campeão: sem vice, sem 3º e sem pódio no Por campeonato, só a nota (campo `sc`);
  - campeão sem vice oficial: só o campeão no pódio (campo `sv`), e a observação da edição vira a nota (Polônia 1951,
    Uruguai 1947, Mineiro 1925);
  - vice oficial que não é o 2º da tabela (Mato-Grossense 2001, União-MT): o pódio põe o vice oficial (campo `vo`);
  - o 3º é o 3º da tabela só quando há vice e o campeão é o 1º.

  Efeito a conferir: perderam o vice as edições com tabela e sem vice no pacote (`cok-1` 2000 a 2008, `sam-1` 1999, 2000,
  2001, 2005 e 2008, `tah-1` 2000/01, `tri-1` 1998, `sur-1` 1928 e 1956, `gdr-1` 1948 e 1949, `bra-mg-1` 1925,
  `uru-1` 1947). Se alguma delas tem vice na fonte, é a coleta que precisa pôr o `vice_id`.
- **Ficam abertos:** JAM1-010, EGY1-006, MLI1-001 e BRASC1-008. O gerador tira de propósito as 30 edições sem jogos e
  sem tabela (entre elas os anos de guerra sem campeonato da Alemanha e da Holanda). Mostrá-las no seletor é uma mudança
  à parte, que entra num bloco seguinte.
- **Teste:** `futebol/testar_telas.py` (agora aceita `slug#rota`) nas telas citadas e em todas as abas das 100
  competições. As varreduras `revisao/tela/varredura.py` e `datas_repetidas.py` leem só o banco, que este bloco não
  mudou.

## Resposta do agente 1 (04/12/2026): chave do escudo (CL4-001, D-35)

- **CL4-001, PN4-007, CL4-002 a CL4-005:** `baixar_escudos.chaves()` dá a cada clube do banco um nome de arquivo único.
  Dois nomes que ficam iguais sem acento, caixa e pontuação não dividem mais o escudo: o clube mais antigo do banco fica
  com o arquivo que já existe (o dono do escudo baixado) e os outros ganham o país (`olimpia-par`, `hercules-cuw`,
  `independencia-uru`, `falcon-fc-ven`, `nautico-sur`) ou, no mesmo país, a região ou o id (`botafogo-ba-go`). O
  gerador para se dois clubes caírem no mesmo arquivo. As cores automáticas usam a mesma chave.
  - O Olimpia do Paraguai tem o próprio escudo (ESPN); Hercules, Independencia, Falcón FC e Botafogo/BA ficam sem escudo
    até alguém achar o deles.
- **Para a revisão (cadastro, não é do painel):** dois grupos parecem erro de nome, não homônimos: "SÃO PAULO-RS" com a
  codificação quebrada (clube 5339, ao lado do São Paulo-RS, 206) e "Evian" (1255) x "Évian" (2905), os dois na França.
- **PY-017 (D-25 e, renomear o Olímpia para "Olímpia-SP"):** fica com a coleta Brasil (cadastro dos pacotes `bra-sp-1`,
  `bra-sp-2` e `bra-serie-c`); com a chave nova, o escudo já não depende disso.

## Resposta do agente 1 (04/12/2026): jogos sem placar (PN4-014, D-36)

- **PN4-014, BRC-001 (a parte do painel), QA-011 e a parte de tela do QA-007:** os 2.949 jogos sem placar vão para o
  painel num campo à parte da edição (`sp`) e aparecem nas duas abas Jogos (Por campeonato e Por clube), depois dos
  outros jogos do mesmo grupo:
  - W.O. e tribunal sem gols (`wo`, `awd`): "W.O." no lugar do placar; `wo_m` e `wo_v` destacam o vencedor (os outros
    não têm o vencedor num campo, só na observação);
  - não disputados (`n/p`) e abandonados (`abd`): "não disputado" ou "abandonado", em linha cinza;
  - a observação do jogo vira dica (ⓘ, ao passar o mouse).

  Os totais (cartões, Resumo, Duelo, goleadas, mando, Por clube) continuam só com os jogos com placar (D-36 a).
- **Continua com a coleta:** o Igaci (`bra-al-1` 2025) tem jogos e está fora da classificação, então não aparece no Por
  clube de 2025 (BRC-001, parte da classificação).
- **Fica para o bloco da Série B (agente 1):** os placares do QA-007 e do QA-011 (Série B 1981 e 1982), no
  `serie_b/importar.py`.

## Resposta do agente 1 (08/12/2026): recarga, D-21, D-13 e Série B (RC4-020, QA-007, QA-011)

- **RC4-020:** `futebol/carregar_pacotes.py` passa a limpar o que a carga anterior deixou:
  - `clube_nome` ganhou a coluna `pacote`; a recarga apaga os nomes que aquele pacote gravou da outra vez;
  - cidade e região: o pacote do país do clube passa a valer sobre o que já estava (antes só preenchia o vazio);
  - clube sem jogo, tabela, gol, cartão, artilharia ou título sai do banco junto com os nomes. Na carga do zero só o
    `van-1` tinha três assim (clubes do `clubes.csv` sem nenhum dado; para o agente Oceania conferir).
  - **CL4-016 fecha junto:** o "Evian" órfão e o "SÃO PAULO-RS" com a codificação quebrada não existem mais no banco
    novo (ficam o Évian e o São Paulo-RS); nenhum clube órfão. Os ids citados na revisão (1255, 2905, 5339, 6213, 6215,
    6237, 5467) mudaram com a carga do zero e hoje são outros clubes.
- **Banco refeito do zero** com os pacotes do commit b9cdb42f: as 18 coletas do Brasil (3bf3d866), as correções da
  América do Sul (545ad864, b9cdb42f) e as 15 ligas da Europa (1de17f81). Conferido no banco:
  - `ned-1`: 1892/93 Koninklijke HFC e 1896/97 RAP Amsterdam; `gre-1`: vices de 2007/08 a 2016/17 pela D-32 b;
  - `aut-1`: Wacker Innsbruck com 10 títulos num clube só, os dois Wiener Neustadt separados, as chaves "Swarovski
    Tirol", "Tirol Innsbruck" e "Wiener Neustädter SC (1908)" fora do banco, 53 jogos `awd` (W.O. na aba Jogos) e o SVS
    Linz com 104 jogos (eram 208);
  - escudos: só acréscimos (9 clubes novos, entre eles os dois Wiener Neustadt); nenhuma chave antiga mudou.
- **D-21 (IT-011):** a linha da tabela com a observação "clube da Serie B no torneio misto" (ou "não conta como
  participação") continua na tabela da edição, mas não conta participação nem estreia: Pescara, Palermo, Salernitana,
  Siena e Ancona na Itália 1945/46. Na aba Participantes eles aparecem com "—".
- **D-13 (QA-005):** aviso na Série B 1971 (fontes empatadas; vale o banco até a consulta ao jornal da época).
- **QA-007 e QA-011 (placares):** `serie_b/importar.py` corrige Flamengo-PI x Remo 1981 (2 x 2, jogado em 03/02/1981),
  América-MG x Uberaba e Criciúma x Athletico-PR 1982 (vitória de mesa, `awd`). Série B 1981 com 489 gols e 1982 com 357.
- **Nomes antigos:** o `brasileirao.db` usa nomes sem acento ("Goias"); a tradução para o nome do banco novo passou para
  `nome_antigo()` (migração e `serie_b/clubes.py`), e o painel mostra o nome do banco como está.
- **BRMT1-004:** no ar desde b8b5f551 (o pódio usa o `vice_id`); com a recarga, os vices do Catarinense 1967 e 1969 e do
  Baiano 1991 saem como o pacote diz.
- **A2-009 continua aberto (coleta Brasil, RC4-014):** os quatro clubes ainda estão na classificação do `bra-sp-1` do ano
  seguinte (XV de Jaú 1951, Catanduvense 1980, Francana 2002, Atlético Sorocaba 2003). Quando o pacote os tirar, a
  recarga resolve; o painel não muda.
- **D-15 (RC-005):** nada a mudar no painel; o W.O. sem gols é da coleta (D-59), e o painel já o mostra como "W.O.".
- **Ficam para os próximos blocos:** D-03 (nome da época), D-12 (Série A 1986), SA-031 (Módulo Amarelo 1987),
  D-10/SB-026 (Série B não oficiais) e as Séries A e B de 2026.
- **Teste:** `futebol/testar_telas.py` em todas as abas das 100 competições; `revisao/tela/varredura.py` (saíram as 20
  linhas da Copa do Brasil) e `datas_repetidas.py` (de 248 para 224 linhas; as que restam são da coleta).

## Resposta do agente 1 (08/12/2026): decisões já tomadas (D-03, D-12, D-08/SA-031, D-10)

- **D-03 (ES-013, e o lado do painel de SP-028, AUT1-008, QC-009, CL-023, A2-025):** nome da época nas telas de uma
  edição (Pódio, Classificação, Resumo, Participantes, Jogos, Duelo, Corrida, Artilharia), pelo campo `ep` de cada
  edição. "Por clube", as contagens, o escudo e o link seguem com o nome atual. O nome vem só de uma entrada
  `epoca:Nome:período` no `nomes_fonte` do `clubes.csv`; o contrato e os casos de cada coleta estão na seção 4 do
  `avisos-do-painel.md`. Testado com três nomes temporários (tirados do banco depois); no ar, nenhum clube muda até as
  coletas porem os seus.
- **D-12 (SA-016):** Série A 1986 com os 80 clubes que a CBF conta (`historico/edicoes.py`): primeira fase com os grupos
  A a H (363 jogos; Uberlândia x Ubiratan não foi disputado e fica fora; Mixto x Internacional-SP é W.O. 0-2), 681 jogos
  na edição; posições 49 a 80 pela Wikipédia pt, conferidas com as tabelas da RSSSF (o Mixto tem 4 pontos, a RSSSF
  escreve 5). Joinville x Sergipe 1x1, com o W.O. na observação. Criciúma com 26 jogos, como a Wikipédia en.
  - Corrigido junto: a RSSSF escreve "Fluminense" num jogo do Fluminense de Feira (Goytacaz 2-1, grupo F); o leitor o
    dava ao Fluminense do Rio.
- **D-08 / SA-031:** Série A 1987 com o Módulo Amarelo inteiro (113 jogos: 1º turno, 2º turno, dois desempates,
  semifinal e final de 11-11 nos pênaltis): 31 clubes e 241 jogos. Nenhuma fonte (RSSSF, Wikipédia pt, Bola n@ Área)
  junta as duas tabelas; a classificação fica Sport e Guarani (1º e 2º, Final CBF), os 16 do Verde (3º a 18º) e os
  outros 13 do Amarelo (19º a 31º) na ordem da tabela dele na Wikipédia pt. O América-RJ desistiu sem jogar e fica fora.
  A nota da edição explica isso. **Escolha do agente 1, a confirmar pelo Guilherme.**
- **D-10 (SB-026):** 1986 (Torneio Paralelo = grupos E a H) já está na Série A pela D-12; 1987 (Módulo Amarelo) está na
  Série A pelo SA-031, e os Módulos Azul e Branco vão para a Série C (decisão de 24/11, `docs/coleta/pedidos.md`).
  - **2000 entrou** (`serie_b/`): Série B 2000 não oficial = Módulo Amarelo da Copa João Havelange, lido do trecho
    "Yellow Module" da página da Copa na RSSSF Brasil (`rsssf.RECORTES`): 36 clubes e 338 jogos (grupos A e B, 2ª e 3ª
    fases, semifinal, disputa de 3º e final). Sem campeão nem vice no banco; `edicao.oficial = 0` e o aviso da edição
    ("Edição não oficial: ..."). A ordem é Paraná, São Caetano e Remo (final e disputa de 3º do módulo), Paysandu e, abaixo,
    a classificação oficial da Copa (posições 30 a 62 da RSSSF). O Bandeirante de Brasília entra como "Bandeirante-DF",
    o nome das coletas.
  - **Para a revisão:** Náutico 1-0 Desportiva (grupo B, 14/09) fecha com os jogos, mas a tabela do grupo na RSSSF conta
    vitória da Desportiva; a página não tem nota. Fica o placar do jogo.
  - **1979:** as páginas já baixadas não têm um 2º nível de 1979, e não pesquisei outras fontes; fica de fora até
    alguma fonte mostrar uma disputa com jogos (a sugestão do SB-026 já dizia isso).
- **Teste:** numa cópia do banco refeita do zero com os pacotes do HEAD de 09/12 (7dd2abb3), fora do `db/futebol.db`;
  `futebol/testar_telas.py` em todas as abas das 100 competições (1.900 telas, 0 com erro). O `db/futebol.db` só é
  refeito quando as outras coletas terminarem as correções da revisão (combinado com o Guilherme em 09/12).
  - **Corrigido no teste:** a correção antiga SA-011 (final da CBF de 1987) pegava o primeiro Guarani x Sport da
    edição, que desde o SA-031 é a final do Módulo Amarelo (virava 1-1). Agora filtra a fase "Final CBF", e a busca de
    jogo das correções da Série A exige um jogo só.

## Resposta do agente 1 (09/12/2026): painel (seções 2 e 3 do plano), Série A e Série B

Tudo sem publicar: entra no ar com a próxima recarga, quando as outras coletas terminarem as correções.

**Painel, dados e telas** (`gerar_dashboard_v2.py`):
- **PN4-006 e PY-023:** linha da fonte sem V, E ou D (só J e pontos) é parcial: "—" nos números, fora dos destaques do
  Resumo e de melhor/pior campanha; na tabela de campanhas do clube, só os pontos publicados.
- **PN4-005:** sem "nullº", "NaN" e "null": pontos por vitória "—" quando a fonte não dá; clube sem posição com "—" em
  Participantes; destaques do Resumo só com linhas completas.
- **PN4-004:** "subiu" e "caiu" pela edição vizinha da própria competição (a Série A 2025 não olha a Série C 2026); "não
  jogou nenhuma série" só quando o banco tem o ano de todas as divisões do sistema.
- **IT-013, ES-011, EN-010:** o ajuste de pontos ao lado dos pontos, "58 (−30)", com a dica "punição, bônus ou regra do
  regulamento" (vale também para os pontos divididos ao meio da Bélgica e da Áustria). A observação da edição vira a nota
  da tela; saem os trechos que falam das fontes (RSSSF, Wikipédia, ogol, "banco SQLite"...) e o nome da coluna
  `ajuste_pontos`. Fecham junto **BEL1-007** e **NOR1-007**.
- **BEL1-003:** a coluna Pts volta nas edições com fases quando a fonte dá os pontos de todos (play-offs belgas e turcos).
- **UY-025:** Jogos e Gols dizem "nas N edições com jogos" quando há edições só com a tabela.
- **PN4-009:** "1ª divisão", "2ª divisão" fora do Brasil. **PN4-010:** competição extinta termina na última temporada
  ("de 1948 a 1990/91"), não "a hoje".
- **EC-019 e PY-024:** participações contadas por temporada; aviso quando as tabelas antigas são parciais.
- **PN4-011 (fecha AR-041):** dois títulos no mesmo ano ganham a inicial do torneio ("2024 A", "2024 C") no Pódio e nos
  selos do clube.
- **ES-014:** a temporada ("2012/13") nos cartões das Curiosidades (clubes e campeões: recordes, invictos, jejum,
  títulos seguidos, maior tempo fora) e no ano grande da Corrida dos títulos. Os eixos seguem com o ano de início.
- **UY-027:** marcas do eixo na 1ª edição de cada década. **EN-013:** cartões com muitos escudos quebram a linha.
  **RV-005:** nome longo cortado no fim, no celular.

**Série A** (`futebol/migrar_brasileirao.py`, função nova `corrigir_serie_a_rev4` e `datas_revisadas_serie_a`):
- **QA-001:** 2001 Bahia 3x2 Ponte Preta (rodada 18) e Fluminense 3x2 Ponte Preta (quartas, com prorrogação).
- **QA-002:** Taça Brasil 1959: Atlético-MG 2x1 Rio Branco-ES; 3º jogo da final em 29/03/1960; Ceará x ABC em 01/09;
  mando dos jogos Ferroviário-MA x Tuna, Hercílio Luz x Athletico-PR e Sport x Tuna (com as datas 24 e 27/09).
- **SA-017:** 1979 Central 0x1 Vasco e 1984 Portuguesa 0x1 Botafogo. O River-PI de 1979 fica como está (as tabelas dão
  1V 4E 4D com os mesmos jogos do banco: deve ser tribunal; falta a fonte da época).
- **SA-024:** 2005 Brasiliense 0x1 Vasco como resultado do STJD ("em campo, 2-2").
- **QA-004:** os pênaltis da observação ("Penaltis: 5-3.") vão para as colunas: 102 jogos (96 de 1988).
- **SA-023:** Josiel, Fernandão, André Felipe, Luciano, Alerrandro; "Kleber" vira Kléber Pereira só no Santos (o
  painel junta os gols por clube e nome). Os 21 gols do Josiel em 2007 (oficial 20) não foram conferidos.
- **QA-003, TL-002, SA-025:** `data/serie_a/datas_revisadas.csv`, as 227 linhas das listas da revisão em que a Bola na
  Área e o Transfermarkt concordam (1988, 1991, 1993-1999), aplicadas depois do ogol; 227 de 227 entram (uma em cadeia:
  1997 Vasco x São Paulo). 1974 (só a Bola na Área) ficou de fora, como pede o QA-003. Datas repetidas: 1991 e 1997
  zeram; 1999 cai de 12 para 7; 1963, 1989 e 1994 ficam (as fontes divergem).
- **CL-025:** "Brasília EC" vira "Brasília" (o nome antigo fica no `clube_nome`; escudo `data/escudos/brasilia.png`).
- **CL-029:** cidade dos 16 clubes que ainda não tinham (os outros da lista já ganham pelos pacotes); estado do Foz do
  Iguaçu EC, AA Cabofriense e Lagarto EC. Comercial-PR, Nacional-GO e Santo Antônio-ES esperam a conferência no ogol.

**Série B** (`serie_b/`, `db/brasileirao.db`, `data/serie_b/csv/`):
- **QA-006:** 1972 Atlético-BA 3x1 Central. **QA-010:** 1994 Democrata-GV 0x0 Sergipe. **QA-009:** 1992 Ceará 2x1
  Fortaleza e Fortaleza 0x0 Ceará (mando trocado; `MANDO_INVERTIDO`).
- **SB-017, QA-012, RC-001, RV-003, TL-003:** `data/serie_b/datas_revisadas.csv` (624 linhas): sempre "Bola na Área =
  Wikipédia pt ou Transfermarkt"; "só Bola na Área" só nos anos que o SB-017 libera (1971, 1985, 1997, 1998; 1994 só
  os sem data). Entram todas de uma vez e saem as que deixam um clube com 2 jogos no dia. O ogol não troca mais para
  uma data com conflito (RC-001), menos nos anos da lista (a lista foi feita sobre as datas do ogol: em 1990, com a
  recusa, sobravam 14 conflitos; sem ela, 0). 1989: "Esportivo Passense" do ogol casa com o Esportivo-MG (as datas do
  grupo J). Datas repetidas: 1990 de 34 linhas para 0, 1991 de 46 para 15, 1989 de 9 para 2, 1998 de 6 para 2, 1997
  zera; 1991 tem ainda 55 jogos sem data (eram 344).
- **SB-013:** artilheiros de 1971 (Robilotta, Remo, 4), 1988 (Machado, Inter de Limeira, 11), 1989 (Bugrão,
  Anapolina, 7), 1990 (Rivelino, Catuense, 11); 2004 Rinaldo (Fortaleza) 14 sozinho; 2016 "Bill".
- **SB-026 (D-10):** fechado com a resposta de 08/12 (1986 e 1987 na Série A, 2000 não oficial); 1979 segue sem fonte.

**Teste:** a migração das Séries A e B num banco à parte (sem os pacotes): conferência OK nas duas (jogos, gols, autores
e classificação). O painel com essas mudanças do Brasil só aparece na recarga completa.

## Resposta do agente 1 (10/12/2026): escudos (seção 6 do plano)

Feito no código (`baixar_escudos.py`, `data/escudos/`); o `futebol.db` e o site só mudam na recarga combinada.

**Causa (CL4-030, CL4-031):** a busca automática (`--ogol`) agora só lê os calendários do ogol e os placares da ESPN da
competição do próprio clube (`ogol-<slug>`; as pastas sem slug, `ogol`, `ogol_sp1`..., contam como Brasil). Teste a seco
com o cache inteiro: nenhum escudo bom se perde, e 7 nomes antes ambíguos passam a ter dono. O script aceita página de
outra Wikipédia (`"en:Título"`, `"es:"`, `"fr:"`, `"nl:"`, `"da:"`, `"no:"`, `"sk:"`...). Tiradas 27 entradas sem clube
no banco (20 do `ogol_auto.json`, 7 do `paginas_auto.json`) e os arquivos que nenhum clube usa.

**Escudo errado, agora sem escudo** (lista `ERRADOS`, a busca não traz de volta): Sanjoanense de SP (CL4-030),
Universidad de Honduras (CL4-031), São Caetano EC (CL4-034), EC Operário-MT (RC-002), Huracán de Medellín (CO-023),
Deportivo Colonia (UY-021; a Wikipédia es não tem imagem), Espírito Santo FC (CL-023; o `ERRADOS` tinha "Rive A.C."),
Fluminense-BH e Grêmio Calafate (BRAMG1-009), Central United de Samoa e Moaula United (SAM1-004; o Moaula ganhou o da
Wikipédia en), Spirit 11 (VAN1-001).
**Trocados pelo certo:** Operário-MT com o do Várzea Grande (RC-002, BRMT1-010), USAC (o "U" da ESPN 13541),
Eskişehirspor (TUR1-010), Pierikos e Fostiras (GRE1-008).

**D-34 (resposta do Guilherme em 10/12: a recomendação, clube separado fica sem o escudo do sucessor e ganha o da
época quando houver):**
- escudo da época: Dukla Praga (CL4-032), AO Kerkyra (GRE1-008), Bay United, Bloemfontein Celtic, Sandefjord BK (NOR1-008);
- sem escudo: Green Cross de Santiago (RC4-024; a Wikipédia es só tem uma cruz genérica), CD Málaga e AD Almería (ES-012;
  o BDFutbol recusa download automático e a Wikipédia es não tem imagem), Şekerspor e Adalet (TUR1-010), Port Glasgow
  Athletic (SCO1-008), CO Roubaix-Tourcoing, Wa All Stars, Atlético Tetuán, RAA Louviéroise, AE Santo Ângelo, Atlético
  Choloma, Americana de 1976-78 (tinha o do Guaratinguetá);
- mantidos, por ser o mesmo clube com outro nome: AZ/Alkmaar '54, Groningen/GVAV, Roda JC/Rapid JC, Montpellier, Troyes,
  Oostende (matrícula 31 do AS), Ostbahn/Reichsbahn, FC Wien/Nicholson (nome da época, aviso 4), Radenthein, Sangmu,
  Benfica de Luanda/Rangol, WaiBOP/Waikato (a página do Waikato redireciona para a do WaiBOP);
- fica: Admiralty Island x Admiralty Palaiau (a coleta da Oceania decide se junta).
CL4-033 e PN4-008: dos 37 grupos de arquivo igual sobram esses 13, todos de mesmo clube (mais o Admiralty).

**Faltando (campeões primeiro):** 192 campeões sem escudo nas competições da lista; a página de cada um foi procurada na
Wikipédia da língua do país e conferida à vista. Entraram 73 (lista no `PAGINAS`, "campeões sem escudo"), entre eles
Slovan Bratislava (TCH1-003), KB (DEN1-005), Real Club España, Reforma, Marte, Zacatepec (MEX1-009), New York Cosmos,
Tampa Bay Rowdies, Chicago Sting e os da NASL com o escudo da época (USA1-015), US Marocaine, Stade Marocain, RS Settat
(MAR1-008), Racing Club de Tunis, US Tunisienne, Sfax Railways (TUN1-004), Hamra Annaba (ALG1-006), Atlético Chalaco,
Unión Huaral, Defensor Lima (PE-020), Presidente Hayes (PY-016), Chaco Petrolero (BOL1-011), Everest (EC-018), Britânia
(BRAPR1-011), Pezoporikos, Çetinkaya (CYP1-006), Étoile-Sporting (SUI1-009), Lomas, Belgrano Athletic, Dock Sud
(AR-035), Central United, North Shore, Waitakere (NZL1-005), Manning Rangers, Oryx Douala, Eleven Wise, BCC Lions,
Stationery Stores (RSA1-010). Os outros 119 ficam com a bolinha: a busca caiu em cidade, estádio, foto do time ou outro
clube (o Rangers escocês, o Cruz Azul mexicano, o New York Giants da NFL), ou a página não tem imagem.
Esses ids seguem abertos para os que não são campeões.

**Sem fonte segura (ficam abertos):** Central-RJ (CL-024: o ogol tem um escudo "UCFC", o clube é o Central Sport Club de
Barra do Piraí); Kula x Kula FC (SOL1-001: o mesmo desenho nos dois, não achei de quem é); Uripiv e Torba United
(VAN1-001: imagens do ogol com o nome do clube, mantidas). Do CL-024, Oeste, União Bandeirante, Rodoviária, Serrano e
Ferroviário do Recife já tinham escudo.

**Teste:** painel gerado com a cópia de teste do banco: 3441 escudos, os retirados somem de `painel/escudos/`, os novos
aparecem; varredura igual à de antes (202 linhas).

## Resposta do agente 1 (10/12/2026): cadastro (seção 7 do plano) e CL4-028

- **CL4-028:** `futebol/carregar_pacotes.py` grava Mônaco sem confederação (`SEM_CONFEDERACAO`), mesmo com "UEFA" no
  `paises.csv` do `fra-1`. Teste: `fra-1` recarregado numa cópia do banco, Mônaco com confederação vazia, França com
  UEFA, conferência OK.
- **PY-017 e SP-028:** o que falta está nos pacotes do agente 2 (o nome do clube e a cidade vêm do `clubes.csv`): recado
  em `avisos-do-painel.md`, aviso 6. Do lado do agente 1 não há erro: os nomes "Internacional-SP" do Inter de Limeira
  (Séries A e B, 1980-2000) casam pelo ano e não pegam o SC Internacional de 1902-1912; o "Ponte Preta" do Juventus-SP
  já não aparece no banco.

## Agente 1 (10/12/2026): Séries A e B de 2026

Temporadas novas, combinadas com o Guilherme em 10/12. Entram no `db/brasileirao.db`; no `futebol.db` e no site, só com a
recarga geral. Fontes: a RSSSF ainda não tem a Série B 2026 e a página da Série A parou em 28/09; o conjunto do adaoduque
(Série A 2003-2025) não tem 2026. Quando a RSSSF publicar, conferir de novo.
- **Série B** (`serie_b/importar.py`): ESPN (384 jogos) + ogol (rodada oficial de 380 de 380; placar igual em todos) +
  Wikipédia en (tabela final, sem punição; igual aos jogos nos 20 clubes). Novorizontino campeão, Juventude vice.
  Novidade de 2026: o "Playoff de acesso" (3º x 6º e 4º x 5º, ida e volta; Vila Nova e Fortaleza subiram), fase própria,
  fora da tabela e da classificação por rodada. Artilheiro: Mikael (CRB), 18 (Wikipédia pt; a ESPN dá 19, com um lance
  repetido). São Bernardo (SP) estreia (`nomes.NOVOS`). `serie_b/espn.py` passa a guardar a etapa e a nota de cada jogo.
- **Série A** (`futebol/serie_a_espn.py`, novo): ESPN (380 jogos, 1.011 gols todos com autor, 1.818 cartões) + ogol
  (rodada e placar, iguais em todos) + Wikipédia en (tabela oficial, `oficial_serie_a.py`; igual aos jogos). Flamengo
  campeão, Palmeiras vice; caem Botafogo, Internacional, Remo e Chapecoense. O artilheiro oficial depende do agente 2
  (aviso 8).
- **Teste:** migração do Brasil num banco à parte: Série A 22.105 jogos, Série B 13.815, gols, autores e classificação
  conferem; telas de 2026 (Pódio, fases) certas.

## Agente 1 (10/12/2026): cidade de cada época (pedido da CONCACAF, D-29 a e d)

Pedido do recado de fim da CONCACAF (item 4): a coluna nova `observacao` do `clubes.csv` (no `mex-1`, a cidade de cada
época do Atlante e do Necaxa). Combinado com o Guilherme em 10/12: o título continua contando no estado de hoje e a
cidade de cada época vai numa nota.
- `futebol/carregar_pacotes.py` grava a coluna em `clube.observacao` (mesma regra da cidade: o pacote do país do clube
  manda). Teste: `mex-1` (HEAD) recarregado numa cópia do banco: OK, 0 clubes novos, Atlante e Necaxa com a observação.
- `gerar_dashboard_v2.py`: em "Títulos por estado", abaixo das linhas, uma nota para cada clube campeão cuja observação
  começa com "cidade de cada época:" (no México, o Atlante, que ganhou o Apertura 2007 em Cancún, e o Necaxa). Outros
  pacotes que adotarem a coluna com esse começo entram sozinhos.
- Defeito achado no caminho: o nome por extenso do estado (México: "Hidalgo", "Baja California") saía cortado na coluna
  de 44px. A coluna passa a 118px quando algum rótulo tem mais de 5 letras; as siglas do Brasil ficam como estavam.
- **Teste:** painel de teste (cópia do banco + `mex-1`) no computador e a 400px: nota e nomes inteiros no México; Série A
  sem mudança. As varreduras leem só o banco, que este bloco não mudou.

## Agente 1 (10/12/2026): recarga geral depois do parecer da 5ª rodada

Combinado com o Guilherme em 10/12: as 7 coletas terminaram o plano de 03/12 e a revisão deu o parecer (6d541579,
233238f8), que conferiu só os pacotes. O `db/futebol.db` foi refeito do zero com os 100 pacotes do HEAD (sem `cro-1`,
`civ-1` e `qat-1`, que não têm commit) e com o Brasil migrado (Séries A e B até 2026; conferência OK).
- A `ita-1` ficou de fora na 1ª passada ("Torino" de SC no `bra-sc-1`, aviso 9). O agente 2 trocou para "Torino-SC"
  (907e6cd4); `bra-sc-1` e `ita-1` recarregados: OK.
- Escudos: `baixar_escudos.py --ogol` achou 224 novos (CONCACAF e os clubes novos das outras coletas); 41 são da `cro-1`
  e ficam fora do commit até ela entrar. Falhou só o Libertas Viena (404).
- Painel: 100 competições, 7.428 clubes. `futebol/testar_telas.py` (13 competições a fundo + 2 telas de cada outra):
  423 telas, 0 com erro. Varreduras: `varredura.py` 144 linhas (eram 202), `datas_repetidas.py` 197.
- Agora a revisão pode conferir o banco e o site (os 140 ids do agente 1 e as notas "banco/site: falta recarga").

## Agente 1 (11/12/2026): edições que começaram e não terminaram (MLI1-001, BRASC1-008, JAM1-010, EGY1-006)

Sem commit e sem publicar: sobe com a próxima recarga (combinado com o Guilherme em 11/12, enquanto a revisão confere o
site de 10/12).
- `gerar_dashboard_v2.py`: a edição sem jogos e sem tabela entra no painel quando tem observação, menos a que não foi
  disputada ("sem campeonato...", "...não disputada"). Entram 20 das 29 edições vazias do banco: `bra-sc-1` 1933,
  `mli-1` 1990/91, `egy-1` 1954/55, 1971/72 e 1973/74, `mar-1` 1942/43, `jam-1` 1978/79, `cuw-1` 1923/24, 1939 e 1946,
  `sur-1` 1941/42 e 1955, `tri-1` 1971, `ksa-1` 1966/67 e 1969/70, `uae-1` 1990/91 e `col-copa` 1956-57. Ficam de fora os
  anos sem campeonato (`ger-1` 1914/15 a 1918/19 e 1944/45 a 1946/47, `ned-1` 1944/45, `ksa-1` 1967/68) e `ned-1`
  1888/89 e 1889/90 (sem observação).
- Na edição, o Pódio diz "Sem campeão: <observação>"; os blocos Destaques e Como foi a disputa somem quando ficam vazios
  (classe `vazia`, porque o `hidden` é da sub-aba).
- Contagens: Mali 57 edições (era 55 no site; o banco tem 57 com a 1993/94 da D-45 B), Jamaica 52, Egito 73, Marrocos
  110, Curaçao 96, Suriname 89, Trinidad 113.
- **Teste:** `futebol/testar_telas.py` nas edições novas + 2 telas de cada competição: 274 e 229 telas, 0 com erro; fotos
  do Mali (edição 1990/91, edição 2025/26, Corrida dos títulos) certas. O banco não mudou (as varreduras não mudam).
- Nada publicado: sobe com a próxima recarga.

## Agente 1 (11/12/2026): D-38 e D-39 (PN4-018, PN4-015)

O Guilherme aceitou as duas recomendações em 11/12 (registrado em `decisoes-guilherme.md`). Corrigidos (só no painel
local; sobem com a próxima recarga):
- **PN4-018 (D-38: 2):** na Classificação, quem jogou e está fora da classificação final sai da tabela e aparece embaixo:
  "Classificação parcial. Jogaram nesta edição, fora da classificação final: A, B." (com link para o clube). O cartão
  Clubes diz "N na classificação; M fora dela". No Por clube, "Xº de N" conta só os da classificação. Lanterna e
  destaques do Resumo já não pegavam esses clubes (PN4-005, 04/12). Os 66 casos do gerador seguem no log (erros de
  pacote continuam com a coleta). Exemplos: `bra-sp-1` 1951 (XV de Jaú), `mex-1` 1921/22 Liga Nacional (Tigres (1918)).
- **PN4-015 (D-39: 2):** fora do Brasil, "Títulos por região" (Brasil segue "Títulos por estado"); a nota da cidade de
  cada época diz "conta na região de hoje".
- **Teste:** `futebol/testar_telas.py` em 16 competições e edições (446 telas, 0 com erro); varredura 144 linhas e
  datas_repetidas 197 (iguais: o banco não mudou).

## Agente 1 (11/12/2026): parecer de 11/12, bloco "CONSERTE PRIMEIRO"

Corrigidos (local; sobem com o "sim" do Guilherme):
- **RC5-106 (TL-001/CB-014):** a regex `/^grupo\b/i` estava numa string do Python sem `\`: virava o caractere 0x08 no
  `index.html`. Agora `\b`; nenhum caractere de controle no `index.html`.
- **RC5-094 (e ES-011, BRPA1-001):** `nota_da_edicao()` parte a observação em ";" só fora de parênteses; dentro de um
  parêntese sai só o pedaço que cita fonte (e o parêntese, se esvazia). Saem também ids e decisões da revisão
  (`ID_DA_REVISAO`: D-07, D-57 c, BRAGO1-003, "achado ... da revisão de 03/12") e mais nomes de fonte (Futebol Nacional,
  Bola na Área, ".com", ".org"). Nas 2.671 observações do banco: 0 notas com parêntese aberto, id da revisão ou fonte.
  O BRPA1-001 (1971) fica sem nota: a observação só fala das fontes.
- **RC5-096:** "Vantagem do campeão" só com campeão em 1º (`!e.sc && !e.of`).
- **RC5-103:** co-campeão que a fonte não pôs na tabela entra em 1º, sem números (Gaúcho 1918: os três no Pódio e na
  Classificação; o título segue sem contar, D-27).
- **RC5-104:** a 1ª frase da observação da competição que começa com "Aviso:" vai para o topo da História (sem o id da
  decisão). A nota de 1988 do `sdn-1` depende do pacote (aviso 10).
- **RC5-092:** linha com V/E/D e sem gols na fonte (`sgol` no EDS): GP, GC e SG com "—" e fora de Melhor ataque e Melhor
  defesa.
- **RC5-088:** `serie_b/importar.py` (`CLUBE_TROCADO`): o "Comercial-MS" do Grupo E de 1981 na RSSSF é o Comercial-SP;
  com o nome certo, o jogo repetido do ogol sai e o que fica herda a rodada 7. Série B 1981: 198 jogos.
- **SCO1-006:** título dividido: vice só o oficial (`cov` no EDS, do `edicao.vice_id`); sem ele, o degrau 2 fica vazio e
  o 1º da tabela depois dos campeões e do vice é o 3º (Escócia 1890/91: Celtic 3º). Também no Pódio por clube (ED).
- **ARGCOPA-002:** copa sem campeão: a última fase de "Como foi a disputa" diz "não terminou" e os Destaques não dizem
  "Nº colocado".
- **EN-009:** sem a 2ª divisão no banco, rebaixado pela fonte (`rb` no EDS, da `situacao`) tem "↓ caiu" e quem chega de
  fora na 1ª divisão (com a edição anterior no ano anterior) tem "↑ subiu".
- **IT-011:** quem joga sem contar participação (D-21) fica com "—" na coluna Participação.
- **CHICOPA-006:** copa não abre a Pontuação histórica nem pelo endereço (`#historia/pontos` vai para a sub-aba padrão).
- **RC-003:** os recordes de campeão (mais pontos, vantagem, título mais apertado) contam também a edição de fase única tipo
  liga sem a tabela rodada a rodada (Inglês desde 1888/89).
- **A2-029:** posição dividida no 3º (A2 1993: 14 clubes): ninguém no degrau 3, no Pódio do Resumo e no Pódio por clube.

Ficam com as coletas (aviso 10 do `avisos-do-painel.md`): RC5-089 (Brasília EC nos 3 pacotes da coleta Brasil), RC-005
(W.O. da Série D 2014 sem gols, D-59 A), SUI1-009 (texto "punições" no `sui-1`), ES-013 e a época do AUT1-008, e a nota de
1988 do `sdn-1`.

- **AR-041 (decisão do Guilherme de 15/12):** nome curto da época no seletor do Argentino (`EPOCA_CURTA`): "Primera
  División" (1935 a 2016/17), "Superliga" (2017/18 a 2019/20) e "Liga Profesional" (2021 a 2024). A era amadora segue
  "Argentino" (os nomes oficiais são longos); as outras competições não mudam.

Conferido em 15/12 (banco refeito dos pacotes do HEAD, 102 OK; painel de 100 competições): `testar_telas` com as
competições mexidas e `--leve` em 320 telas, 0 com erro; `notas_cortadas.py` 0; `vantagem_sem_campeao.py` vazio.
`varredura.py` e `datas_repetidas.py`: só sai o América-RJ x Comercial de 1981 (RC5-088), nada novo. O "Grupo Grupo" da
varredura olha o nome da chave no banco; na tela o "Grupo " não se repete mais (RC5-106). Conserto do dia: os recordes
de vantagem pulam o vice sem jogos no banco (Tunisiano, Club Tunisien), que antes quebrava a geração.

Recarga de 16/12 (HEAD a8e11a97): 70 pacotes que mudaram depois das 13:30 de 15/12 (coleta Brasil 33a203ec; CONCACAF
48550716 e nca-1; Ásia e0afcd3a, qat-1 e a8e11a97; África b92c5b59, civ-1, 1127f788 e dfcdd90f; Europa 4a792a2e, 908f4d62
e 887d7250; Oceania asa-1 e tga-1; América do Sul), todos "-> OK". Um Brasília só (RC5-089); Pas Hamedan (1970) separado
do atual (RC5-120); Shahrdari Sari. Liberados no seletor (Guilherme, 15 e 16/12): cro-1, civ-1, asa-1, qat-1, tga-1,
hun-1 e nca-1; painel com 107 competições; bandeiras novas da Croácia, Costa do Marfim, Catar e Hungria (Samoa Americana,
Tonga e Nicarágua sem bandeira no acervo). Jogo "emp" (RC5-084, África) aparece como "empate" na aba Jogos.
`testar_telas` 408 telas, 0 com erro; `varredura.py` igual à de 15/12; `datas_repetidas.py`: saem 10, entram 5, dos quais
só um é novo, o Mineiro 1940 (Atlético-MG em 29/12/1940, 2 jogos), que veio com a carga da coleta Brasil (33a203ec).

Carregador mais rápido (16/12, `futebol/carregar_pacotes.py`): a procura de clubes sem uso virou um `EXCEPT` só (2 s; antes
passava de 4 min a cada pacote) e toda coluna que aponta para outra tabela ganhou índice (`INDICES`, criados com
`IF NOT EXISTS`). Recarga de 70 pacotes em uns 5 minutos; o Italiano sozinho em 7 s. O resultado do banco não muda.

Mais 16/12 (HEAD cc1fde25): dom-1 (da9789de), lby-1 (cc1fde25), nca-1 com a fonte nova, América do Sul (8c2778dd) e
nzl-copa (e5a7c3af, no banco e fora do seletor) carregados, todos "-> OK". Liberados (Guilherme, 16/12): dom-1 e lby-1;
painel com 109 competições. Escudos pelo ogol (`baixar_escudos.py --ogol`): 109 novos (dom-1, nca-1, qat-1, asa-1, tga-1,
hun-1, civ-1, nzl-copa); Libertas Viena deu 404; nenhum do lby-1 (o cache `data/cache/ogol-lby-1` não casou com os
nomes; a ver). Sem bandeira no acervo: República Dominicana e Líbia. `testar_telas` 264 telas, 0 com erro; varreduras
iguais às da recarga da manhã.

## Agente 1 (16/12/2026): parecer de 11/12, bloco "DEPOIS", datas da Série B

- **SB-017, RC-001, RV-003 (1991), RC-001 (1998), TL-003 e QA-012 (1989):** `serie_b/importar.py` (`datas_revisadas`)
  com três forças de data: a só da Bola na Área cede no conflito; a de duas fontes apaga a data antiga (ogol ou RSSSF)
  do outro jogo do clube no mesmo dia; a confirmada por duas fontes não sai (linhas "(confirma)" em
  `data/serie_b/datas_revisadas.csv`, agora 4.312 linhas). Antes a revisada era desfeita e a troca descia em cascata
  (1991: 42 desfeitas). 1991 libera a "só BNA" (o SB-017 só a proíbe em 1988, 1989, 1992, 1994 e 1995). Dois jogos à mão:
  1989 São José-SP 0x1 Bragantino em 30/09 (Bola na Área e ogol) e 1998 Volta Redonda 0x2 Santa Cruz em 02/08 (ogol; é o
  dia da rodada 1 na Bola na Área).
- Resultado: nenhum clube com 2 jogos no mesmo dia em nenhum ano da Série B (1989, 1991 e 1998 zeram); 1991 com 35 jogos
  sem data (eram 55): 16 sem fonte nova, 9 com a BNA e a pt divergindo, o resto só da BNA em conflito; 1982 Sampaio
  Corrêa 2x2 Tiradentes-CE e Fast-AM 2x0 Tiradentes-CE ficam sem data (a data antiga caía no dia de outro jogo do clube
  confirmado por duas fontes). Número de jogos de cada ano igual.
- Banco refeito inteiro (HEAD 1cc43352) em 2 min 45 s com o carregador novo; `testar_telas` 289 telas, 0 com erro.

## Agente 1 (16/12/2026): parecer de 11/12, bloco "DEPOIS", telas

- **RC5-105:** a inicial do torneio sai sem os parênteses ("1921 F", "1974 1", "1940 Ş"); `inicial()` agora recebe o
  rótulo de base e devolve o rótulo inteiro.
- **PN4-011 (os 55 que sobravam):** a inicial só entra quando dois rótulos do ano ficariam iguais; com o mesmo nome (troca
  de calendário), o código da edição separa: Fall River "1929" e "1929/30", col-2 "2021-I" e "2021-II", cuw-1 "1940" e
  "1940-42", hai-1 "2020 O" e "2020/21 O". No Pódio e nos selos do Por clube.
- **RC5-098:** pênaltis também nos jogos das edições de pontos corridos (`fato_partida` com `jogo` e os pênaltis; a chave
  dos jogos leva o id): nor-1 1987 com 33 jogos e bra-sp-2 2001 com 61 com "pên.".
- **RC5-099:** observação da linha da Classificação como ⓘ ao lado do clube (`obl` no EDS): só o fato do clube na edição
  (`FATO_DA_LINHA`: excluído, retirou-se, anulado, punido, pontos a menos, não reeleito...) ou a do clube sem jogos, com a
  limpeza das notas (sem fonte nem id) e sem as anotações da coleta (`COLETA_NA_LINHA`: "parou em", "campanha na", "soma
  de", "pacote"...) nem o "Punição de pontos" que o "(-3)" já mostra. 309 linhas em 114 competições; rsa-1 2024/25: Royal
  AM "excluído do campeonato; todos os seus resultados anulados".
- Também: magyarfutball na lista de fontes das notas (`FONTE_NA_NOTA`).
- Carregados (HEAD 2fd710ea): mas-1, cgo-1, skn-1, zam-1, pur-1, bra-rn-1, nzl-copa (parte 3) e as 11 ligas da CONCACAF
  (grupo falso "Final Table"), todos "-> OK"; países novos MAS, SGP, BRU, CGO, ZAM, PUR; sem bandeira no acervo: Malásia,
  Congo, Zâmbia, Porto Rico. Escudos pelo ogol: 101 novos. `testar_telas` 393 telas, 0 com erro; varredura igual;
  datas repetidas: só entram as do bra-rn-1 (liga nova).

## Agente 1 (16/12/2026): recarga bfcf85ff

- Carregados (do bfcf85ff, que é só do origin): bra-pr-1, bra-rj-1, bra-rs-1 (D-67), cub-1, per-2 e sol-copa, todos
  "-> OK"; cub-1 com 107 edições, 3.724 jogos e 48 clubes novos, como no recado. O pacote do cub-1 entrou no GitHub dentro
  do commit da coleta Brasil (bfcf85ff), não num commit próprio.
- País novo CUB com a bandeira do acervo (cu.png). Escudos pelo ogol: 106 novos; Libertas Viena segue com 404.
- `testar_telas` 387 telas, 0 com erro; varredura igual; datas repetidas: sai bra-pr-1 1980 (Rio Branco-PR em
  1980-06-18) e entra bra-rs-1 1979 (14 de Julho-PF em 1979-04-01, dois jogos no mesmo dia): é da coleta Brasil.
- Depois o origin foi reescrito: cub-1 em 1c8d53b2 e D-67 em f74759fa, com os pacotes iguais aos do bfcf85ff.
- Carregados do 529901ab: gui-1 (55 edições, 3.271 jogos, 40 clubes novos, como no recado) e rou-1 (108 edições, 21.657
  jogos, 143 clubes novos), "-> OK". País GUI sem bandeira no acervo; ROU com ro.png. 300 telas, 0 com erro; varreduras
  iguais.
- Esperando: aus-1 (480d940d), só quando a revisão liberar.
- LIBERADAS sem mudança, pela regra de 16/12 (liga nova só depois da 1ª revisão e dos altos consertados): zam-1 tem 5
  altos (ZAM1-001 a 005), pur-1 está em revisão, cub-1 e gui-1 sem revisão. mas-1, cgo-1 e skn-1 entraram no site em
  b8565d9f antes da regra chegar ao agente 1 (mas-1 com 2 altos, cgo-1 com 4, skn-1 sem revisão): esperam decisão do
  Guilherme (tirar ou manter).
- Decisão do Guilherme (16/12): mas-1, cgo-1 e skn-1 saem da LIBERADAS até a 1ª revisão e os altos consertados;
  painel/dados/mas-1.js, cgo-1.js e skn-1.js apagados (o gerador não apaga os de liga que sai). Carregado também o
  fij-copa (8212d77b, 35 edições, 518 jogos, 0 clubes novos, "-> OK"). 111 competições no site; 290 telas, 0 com erro.
- Esperando a liberação da revisão para carregar: aus-1 (480d940d) e uzb-1 (8f85e2e7; país novo UZB; 1992 com co-campeão; 2018 com segunda fase em 2 grupos; 2017 com 7 jogos awd do Obod).
- Carregado o bol-2 (f6d78125): 38 edições, 2.485 jogos, 174 clubes novos, "-> OK"; fora da LIBERADAS até a 1ª revisão.
  No bol-1 (no site), a coluna de movimento passa a marcar os clubes que subiram da 2ª divisão. testar_telas 239 telas
  (bol-1), 0 com erro. Sem commit: vai junto com a próxima publicação.
- Carregados do d131a004: lca-1 (26 edições, 538 jogos, 52 clubes novos, como no recado) e os 9 estaduais do CL4-022
  parte 1 (bra-ba/mg/mt/pa/pr/rn/rs/sc-1 e bra-sp-2), todos "-> OK". País LCA sem bandeira no acervo; lca-1 fora da
  LIBERADAS até a 1ª revisão. Escudos pelo ogol: 96 novos. No site muda só o bra-sc-1 (amistosos fora). testar_telas
  358 telas, 0 com erro; varredura igual; datas repetidas: sai bra-sc-1 1954 (Avaí em 1955-01-19). Sem commit.
- Carregados do 1b976e58, todos "-> OK": bra-pr-1 (b05aa185: CL4-022 parte 2 e RC5-009), mtn-1 (47 edições, 3.794
  jogos, 57 clubes novos), ncl-copa (71 edições, 549 jogos, 57 clubes novos), ukr-1 (35 edições, 7.944 jogos, 50 clubes
  novos), atg-1 (53 edições, 2.328 jogos, 48 clubes novos) e bot-1 (51 edições, 5.568 jogos, 51 clubes novos), os dois
  últimos como nos recados. Bandeira: UKR com ua.png; MTN, ATG e BOT sem bandeira no acervo. As ligas novas ficam fora
  da LIBERADAS até a 1ª revisão. Escudos pelo ogol: 105 novos. No site muda só o bra-pr-1. testar_telas 256 telas, 0 com
  erro; varredura igual; datas repetidas: sai bra-pr-1 1961 (Operário-PR) e 1962 cai de 10 para 2 jogos (Comercial-PR em
  1963-02-10). Sem commit.
- Antes de liberar o bot-1: conferir que a classificação de 1994 mostra as posições da página (1º, 2º, 3º, 11º, 12º)
  sem renumerar.
- Carregado o arg-3 (5a2fdd07): 139 edições, 14.339 jogos, 26 clubes novos, "-> OK"; fora da LIBERADAS até a 1ª
  revisão. No site: arg-1 e arg-2 marcam os clubes que vieram do 3º nível; na arg-copa, 78 trechos de clubes sem
  nível passam a nível 3. testar_telas 290 telas, 0 com erro; varreduras iguais.
- Esperando: aus-1 e uzb-1 (só quando a revisão liberar).
- 1ª revisão de 16/12 (cb5fa0dc) lida. Altos abertos: cub-1 5, gui-1 2, pur-1 0, aus-1 2, ven-2 5, bol-2 1, lca-1 1,
  uzb-1 1, atg-1 1, bot-1 4. Só a pur-1 pode entrar na LIBERADAS (pergunta ao Guilherme). Bandeiras pedidas (THA1-022,
  MAS1-020, CGO1-028, ZAM1-027, GUI1-018, LCA1-016, ATG1-018, BOT1-014): não há no acervo (não baixo bandeira de fora);
  AUS1-030 e UZB1-023: au.png e uz.png do acervo no BANDEIRA. CUB1-021: CUB já no BANDEIRA (f2877731).
- Carregados, todos "-> OK": aus-1 (49 edições, 6.121 jogos, 55 clubes novos), uzb-1 (35, 7.813, 41), tah-copa (82,
  612, 38), vin-1 (19, 768, 34, como no recado), bra-pb-1 (104, 7.779, 62), sen-1 (64, 6.232, 62), aze-1 (33, 5.937,
  55) e uru-3 (111, 2.840, 12, como no recado). Bandeira SEN do acervo (sn.png); VIN e AZE sem bandeira no acervo. Fora
  da LIBERADAS até a 1ª revisão. No site: uru-1, uru-2 e uru-copa marcam os clubes do 3º nível. testar_telas 290 telas,
  0 com erro; varredura igual; datas repetidas: só entram 11 linhas do bra-pb-1 (liga nova). Sem commit.
- Esperando: chn-1 (eaf5088a, parte 1), só quando a revisão liberar.
- Guilherme (16/12): pur-1 na LIBERADAS (1ª revisão feita, 0 altos); 112 competições; sem bandeira de Porto Rico no acervo; 18 escudos. testar_telas 292 telas, 0 com erro.

## Agente 1 (22/12/2026): seletor com mapa-múndi

- Pedido do Guilherme: o seletor de competições vira um mapa (mundo > continente > país > estado do Brasil). Continente =
  confederação, como a lista de antes. Países sem campeonato no site ficam em cinza ("em breve"). Contornos: Natural Earth
  5.1.2 (map units 1:50m) e malha das UFs do IBGE, projetados uma vez por futebol/montar_mapa.py em painel/mapa.js
  (327 KB, carregado só quando a janela abre). GER+GDR no contorno da Alemanha, CZE+TCH no da Tchéquia; ilhas pequenas
  como bolinha. testar_telas 292 telas, 0 com erro.

## Agente 1 (22/12/2026): seletor vira globo

Pedido do Guilherme: no lugar do mapa plano, um globo que gira, colorido por continente, com a bandeira dentro de cada país, aberto já na entrada do site.

- **Globo** (canvas + d3-geo 3.1.1, copiado em `painel/d3-geo.js`): arrastar gira, roda do mouse/pinça/botões + e − dão zoom; no globo inteiro ele gira devagar até a pessoa mexer (parado com "reduzir movimento").
- **Cores por continente** (confederação): América do Sul verde, CONCACAF laranja, Europa lilás, África amarelo, Ásia vermelho, Oceania azul-claro; as mesmas bolinhas na lista. País com dados leva a bandeira (as de `painel/bandeiras/`); sem bandeira no acervo (Tonga, Samoa Americana...), a cor do continente. País sem dados: a cor do continente apagada, "em breve".
- **Países pequenos**: bolinha com a bandeira, para dar para clicar. **Brasil**: os estados por cima, com a sigla; verde os que têm estadual.
- **Entrada**: sem `?c=` no endereço, a janela já abre no globo inteiro; com `?c=` (depois de escolher), abre a competição como antes.
- `futebol/montar_mapa.py` agora grava os contornos em graus (centésimos, diferença do ponto anterior), anel de fora no sentido horário; 10 territórios minúsculos sem dados (Vaticano, Mônaco, Nauru...) ficam de fora. `painel/mapa.js` 261 KB.
- Conferido: fotos no computador e no celular (entrada, girar, Europa, clique, Brasil com estados, Oceania, CONCACAF, botão no Paulista), 0 erro de JS; testar_telas 292 telas, 0 erro.
- **Ajuste (22/12, pedido do Guilherme):** bandeira dentro do contorno só em país grande na tela (raio ≥ 26 px); país pequeno fica com a cor do continente, um ponto e uma etiqueta com bandeirinha e nome ao lado. As etiquetas não se encostam: entram primeiro o país aberto e os maiores, as outras aparecem com o zoom; país do continente apagado fica só com o ponto. Etiqueta e ponto são clicáveis.
- **Ajuste 2 (22/12, pedido do Guilherme): por níveis e etiqueta em todos.** Nenhum país com bandeira dentro do contorno: todo país com campeonato fica na cor do continente, com ponto e etiqueta (bandeirinha + nome). No globo inteiro só aparecem as etiquetas dos continentes ("Europa · 23 países"); clicar em qualquer lugar de um continente abre o continente (o mouse acende o continente todo). No continente aparecem as etiquetas dos países dele; clicar abre o país; país de outro continente abre aquele continente. No Brasil, os estados. Ponto sem etiqueta fica por baixo das etiquetas.

## Agente 1 (22/12/2026): painel mais rápido (gerador e site)

Pedido do Guilherme: o painel estava lento e cada campeonato novo refazia tudo. Medido antes de mexer.

**Gerador (`gerar_dashboard_v2.py`): de ~3 min para ~16 s (tudo) e ~8 s (nada mudou); saída idêntica byte a byte.**
- `abrir()` gastava 111 s dos 184: as cópias de jogos e gols varriam os 1,3 milhão de jogos em cada competição. Agora partem das edições da competição (CROSS JOIN, usa os índices); ORDER BY mantém a ordem antiga (ela desempata curiosidades, ex.: a maior goleada entre dois 8 a 1).
- Cache por competição em `data/cache/painel/` (fora do git): só recalcula a competição cuja impressão digital mudou (linhas dela no banco, clubes e nomes de época, competições do mesmo país, configuração, código do gerador). Testado numa cópia do banco: placar em Tonga muda só tga-1; nome de clube inglês muda só eng-1. `--sem-cache` recalcula tudo.
- As competições rodam em paralelo (até 8 processos).
- Cor tirada do escudo guardada em `data/cache/cores_escudos.json` (abrir os 4 mil escudos levava 11 s).
- Só regrava `painel/dados/<slug>.js` que mudou; a ordem do dicionário "ep" ficou fixa (aut-1 e esp-1 mudavam à toa a cada geração).

**Site: menos coisa para baixar e cache no navegador.**
- `index.html` de 543 para 222 KB (48 KB comprimido): cores e escudos saem dele e vão em cada `dados/<slug>.js`, só dos clubes daquela competição (ESC, COR).
- Escudos e bandeiras com a versão no endereço (`?v=` do arquivo) e `painel/_headers`: escudos, bandeiras, dados, mapa e d3 guardados por um ano no navegador (antes `max-age=0`: a cada visita conferia as ~160 imagens uma a uma).
- `<img>` com `loading="lazy"`: aba escondida não baixa escudo.
- Conferido: testar_telas completo 2.128 telas, 0 erro; globo sem erro; fotos com escudos e cores.

## Agente 1 (24/12/2026): Oceania no site (recado da revisão de 24/12)

Recado da revisão (reconferência da coleta Oceania até c930d3c1; `reconferencia-2026-12-10.md`, seção 16). Pacotes iguais
ao c930d3c1 (nada mudou depois nem localmente); `coleta/comum-oceania/testar_carga.py` e `coleta/comum/testar_carga.py`
deram "-> OK" nas 30.

- **vit_m / vit_v no painel:** `SEM_PLACAR` com "vitória (placar desconhecido)" e `jogoSP` com a marca do vencedor (como
  wo_m/wo_v). Como todo jogo sem placar, fica fora das contas (D-36 a): nada de V/E/D, gols ou 0-0. No banco, 162 jogos
  (101 vit_m, 61 vit_v), todos sem gols. LCA1-007 e VIN1-009 (CONCACAF) já podem usar o código.
- **tem_acesso por edição (TAH2-001):** a lista "quem subiu pela fonte" vale só na edição que tem algum "acesso";
  as outras deduzem pela divisão do ano seguinte. Fora da Oceania mudam só bra-serie-c (7 edições: 1981, 1987, 1988...)
  e bra-sp-2 (41 edições: 1947, 1948...): nelas a fonte dá só o campeão e antes quem jogou a divisão de cima no ano
  seguinte sem ser o campeão aparecia como "não subiu".
- **Recarregadas** (já no site): asa-1 (ASA1-001: temporadas 1996/97, 1999/2000, 2004/05), tga-1 (D-168), nzl-1, fij-1,
  ncl-1, tah-1, png-1, cok-1, sam-1, van-1, sol-1.
- **Novas no site (18):** nzl-2, nzl-copa (inteira), tuv-1; copas sol, fij, ncl, tah, cok, sam, asa, tga, tuv; 2ªs
  divisões fij-2, tah-2, van-2, sam-2, asa-2, tga-2. Gerador: quadros "maior jejum", "maior tempo fora", "mais vezes em
  último" e "mais edições sem título" somem quando não há dado (asa-copa e asa-2: nenhum clube ganhou duas vezes).
- **Carregada, FORA do site: ncl-2.** As 21 edições não têm campeão nem classificação final (só jogos: grupos sem
  decisão, D-31); o painel monta tabela, pódio, participantes e curiosidades a partir da classificação, e o gerador
  quebra. Pedido à revisão/coleta: dizer se a classificação dos grupos (tabelas publicadas) pode virar a classificação
  final, ou se a ncl-2 espera o painel aceitar competição só com jogos.
- **kir-1 (complemento da revisão, 24/12):** KIR1-001 corrigido pela coleta (193a0a7b) e reconferido; carregada e na
  LIBERADAS (2017: Abemama 3º, Butaritari 4º no banco). Testes de carga OK; testar_telas 279 telas, 0 erro. 131 competições.
- **Pendentes comigo (sem pressa):** bandeiras de Tuvalu, Tonga, Samoa Americana e Kiribati (não estão no acervo), escudos dos
  clubes novos (TGA1-004), campo neutro (TUVC-003).
- Conferido: testar_telas 787 telas (as 31 da Oceania, bra-sp-2, bra-serie-c e duas de cada outra), 0 erro.

## Agente 1 (24/12/2026): conferência da revisão da Oceania e do site inteiro

**Consertar primeiro (altos):**
- **RC5-176 (bra-serie-c):** `SO_ACESSO_DA_FONTE = {"bra-serie-c"}` no gerador: nela, a edição sem marca "acesso" não
  deduz subida pela divisão do ano seguinte (vale o que a fonte diz, o campeão), como no SC-006. As outras seguem
  deduzindo (bra-sp-2 2000: Botafogo-SP). Os dados das duas não separam os casos (as edições sem acesso só têm campeão
  e vice), por isso a regra é por competição. 1981, 1987, 1988, 1990, 1992 e 2000 voltam a ter só o campeão. RC5-179
  (1987, "acesso" só em quem subiu) segue com a coleta Brasil.
- **RC5-178 (cro-1):** os jogos e a classificação rodada a rodada das edições de pontos corridos agora se ligam pela
  edição, não pelo ano de início (`fato_partida` e `fato_classificacao_rodada` com `edicao_nacional_id`). cro-1 1992:
  132 jogos; 1992/93: 240.
- **nca-1:** fora da LIBERADAS; `painel/dados/nca-1.js` apagado.

**Recargas** (pelo pacote do commit, não da pasta: arg-1, arg-2, per-1 e outros têm mudança local sem commit da
coleta): CONCACAF crc, cuw, gua, guy, hai, hon, jam, mex, pan, pur, slv, sur, tri, usa (56be6d253) e cub, lca, atg,
vin (fora do site); América do Sul arg-1, arg-2, chi-1, col-1, per-1, ven-1 (3a80a2e98), chi-copa, par-copa
(2c8553c87), col-copa, ecu-copa, ven-copa (b3df63f79), arg-3 e per-2 (fora do site). As 31 "-> OK". dom-1 espera o
RC5-155; as outras esperam a sua reconferência.

**Depois (médios e baixos):**
- **RC5-170:** `movimentos()` também conta quem jogou a divisão (os jogos) sem estar na classificação final dela,
  menos nas fases que misturam divisões (desempate, barragem, playoff, repescagem, rebaixamento, acesso, promoção: sem
  isso a Fiorentina de 2004/05 "vinha" da Serie A pelo desempate de 2003/04). tah-2 1999/00 Central Sport: subiu.
- **RC5-177 / RC5-171:** quando a competição pula o ano vizinho, o clube achado numa divisão desse ano vale esse ano
  (bra-serie-c 1988 União São João: Série B 1989); quem não é achado fica com a edição vizinha, como antes (sem isso a
  arg-1 2019/20 e a uru-1 1929 ficavam "—", porque em 2020 e 1930 o banco só tem as divisões de baixo).
  Mudam 50 competições, nenhum valor conhecido vira "—"; conferidos à mão ita-1, bel-1, bra-sp-1 (voltaram iguais),
  hun-1, bra-serie-b (Ponte Preta 1971 veio do Robertão 1970), bra-serie-c, sur-1, arg-1.
- **RC5-172:** AS Wetr com a cidade vazia no banco (os 3 pacotes vazios; corrigido à mão, o carregador mantém o valor
  velho quando o pacote vem vazio, de propósito).
- **RC5-173:** "Confronto mais repetido" some com 1 jogo; "Maior freguesia" some com menos de 2 jogos.
- **RC5-174:** no celular, "vitória s/ placar"; no computador, "vitória (placar desconhecido)".
- **RC5-175:** edição só com jogos sem placar: "N jogos sem placar (fora das contas)" no lugar de "só a tabela final".
- Conferido: testar_telas 821 telas (as recarregadas, cro-1, Séries B e C, tah-2, nzl-2, copas e duas de cada outra),
  0 erro. 130 competições no site.

## Agente 1 (25/12/2026): segunda conferência de 24/12 (RC5-176, 180 a 183)

- **RC5-176 (alto, bra-serie-c):** `SEM_ACESSO = {"bra-serie-c": {"1988", "1990", "1992"}}` no gerador: nessas edições
  ninguém subiu, nem o campeão (SC-005, "promoted: none"). O quadro "Subiram para a Série B" some; o União São João
  (1988), o Atlético-GO (1990) e a Tuna Luso (1992) aparecem com "Série B" no ano seguinte, sem "subiu". 1981, 1987
  e 2000 seguem como a fonte. Se o pacote passar a dizer "edição sem acesso", a lista sai do gerador.
- **RC5-180 (bra-serie-c e tah-2):** quem jogou a divisão de cima no ano seguinte sem acesso na fonte não aparece
  mais com "ficou": aparece com a divisão do ano seguinte, sem seta, e com a dica "a fonte não dá acesso nesta
  edição". Também não entra no quadro "Subiram". São 84 linhas na bra-serie-c (as 81 mais os 3 campeões do RC5-176)
  e 13 na tah-2.
- **RC5-181:** `movimentos()` não conta mais como participação os jogos `n/p` nem os `abd`. O abandonado que foi
  repetido entra pelo jogo repetido. São 43 valores em 9 competições, os mesmos da sua conta:
  - arg-1: 5;
  - arg-2: 5;
  - hai-1: 18;
  - cuw-1: 3;
  - sur-1: 3;
  - tah-2: 3;
  - tri-1: 1;
  - asa-1: 1;
  - per-1: 4. A per-1 2020 Carlos Stein agora "caiu para a 2ª" e a 2022 "subiu da 2ª". A Alianza Lima 1928/1930
    virou "—": em 1929 ela só tem jogos `n/p` no banco.

  Os 6 valores só com W.O. ficam como estão, para conferir.
- **RC5-182:** o ano vizinho do calendário vale quando é um ano pulado de fato (a temporada 1997/98 já ocupa 1998)
  ou quando o clube não jogou a edição vizinha da própria competição. Do contrário, vale a edição vizinha. Mudanças:
  - nzl-1 1997/98 e 1999: 6 clubes voltam para "ficou"/"já estava" (12 valores);
  - van-2 2014/15: 4 clubes passam de "subiu" para "ficou";
  - do mesmo tipo: van-2 2016, 2024 e 2024/25, Ifira Black Bird "veio" da 2ª, já que jogou a van-2 anterior.

  Sem a segunda condição, a nzl-1 2022, a tah-2 2009/10 e a Série B de 1980, 1985 e 1992 piorariam. Com ela, nenhum
  outro valor muda.
- **RC5-183:** os quadros de "Participantes" agora separam um quadro por divisão: "Caíram da Série B" (nível
  vizinho) e "Vieram da Série A" (dois níveis ou mais), e o mesmo para "Subiram da", "Subiram para a", "Caíram para a"
  e "Foram para a". bra-serie-c 1987 Azul: "Vieram da Série A" 15 e "Caíram da Série B" 2.
- **pur-1 2024 Clausura:** o Guaynabo FC com "—" está certo. Em 2023, quem jogou foi o Guaynabo Gol (PUR1-006), e
  em 2025 o Guaynabo FC não está no banco.
- Os dados mudaram em 12 competições (as acima). Nas outras 118, nada mudou. Conferido:
  testar_telas 447 telas (as mudadas, Séries A e B, Copa do Brasil, pur-1 e duas de cada outra), 0 erro.

## Agente 1 (25/12/2026): conferência de 933b90a6 (RC5-193, 199, 145, 198, 200 e recargas da CONCACAF)

**1º (errado no site ou impede liga de subir):**
- **RC5-193:** o banco aceita posição vazia em `classificacao_final` (esquema e tabela refeitos; nenhuma linha
  perdida, 139.086 antes e depois). A carga grava a posição vazia quando o pacote vem vazio ou traz a nota "posição
  desconhecida". A nota é o que os pacotes de cfdf9236 trazem hoje: 57 linhas, as 51 das 11 ligas da CONCACAF e 6 da
  África (bot-1, gui-1).
  - **No banco agora:** sur-1 com 28 linhas em 17 edições, crc-1 1988/89 e nca-1 1988. As outras ligas estão fora do
    site e não foram recarregadas.
  - **Na tela:** a linha vai para a lista "Jogaram nesta edição, fora da classificação final", com "(rebaixado,
    posição desconhecida)" (D-134). Fica fora do pódio (nca-1 1988 só com campeão e vice), da trajetória do clube e da
    conta do lanterna.
  - Quando a coleta gravar a posição vazia, a regra da nota pode sair.
- **RC5-199:** o clube que no ano olhado só tem jogos não disputados (n/p, abd) vale -1 e aparece como "—", com a
  dica "só tem jogos não disputados". Antes valia 0, e a seta da 1ª divisão punha "↑ subiu". São 12 valores:
  - hai-1 2015 Ouverture e Clôture: 8;
  - hai-1 2025 Spécial e 2025/26 Ouverture e Clôture (Violette): 3;
  - per-1 1930 Alianza Lima: 1.

  Do mesmo tipo: asa-1 2016 Tafuna Jets, e o "foi" da hai-1 2013 e 2020/2020/21. Os 0 do RC5-181 que já eram "—"
  também viram -1 (arg-1, arg-2, cuw-1, tah-2, tri-1, sur-1): o que aparece não muda, só a dica.
- **RC5-145:** confirmado que continuava no ar: o seletor do Cearense mostrava dois "1990". Corrigido de duas formas:
  - a temporada cujo nome começa noutro ano que o de início vira "início/fim": Cearense "1991" passa a "1990/91", e
    mex-1 "1986 México 86" passa a "1985/86";
  - as temporadas com hífen aparecem como a fonte escreve: cuw-1 "1940-42" e "1944-46", col-2 "2021-I"/"2021-II",
    2025 e 2026, col-copa "1950-51".

  Conferido em todas as 131: nenhuma edição repetida no seletor. As de 2020 que terminaram em 2021 seguem "2020",
  porque o nome bate com o ano de início.

**2º:**
- **RC5-198:** a dica de "Chegou" e "No ano seguinte" usa o ano olhado de fato, e na liga de temporada cruzada mostra
  a temporada inteira. Exemplos: bra-serie-c 1992 "Série B em 1994", 1990 Campinense "1992", tah-2 2009/10 Roniu e
  Tamarii Punaruu "1ª divisão em 2011/12". O ano vai em `mv` (3º e 4º valores) só quando não é o vizinho.
- **RC5-200:** `WO_NAO_CONTA` no gerador: Sportivo Barracas (arg-1 1926), Fasi moe Afi (tga-1 2023) e Acadêmica-PR
  (bra-pr-1 1919). O jogo de W.O. deles não conta, e os 4 valores viram "—": arg-1 1925 e 1927, tga-1 2022 e bra-pr-1
  1918. Os outros W.O. contam: FBC Aurora e Unión Minas (per-1 1991) seguem certos.
  - Os 4 casos errados e os 2 certos têm os mesmos dados (só W.O., fora da classificação), por isso é uma lista. Se o
    pacote marcar esses jogos (por exemplo `n/p`), a lista sai.
- **ncl-2 (D-227): NÃO feita.** O gerador hoje quebra nas curiosidades, porque a ncl-2 não tem campanha nem
  classificação. A opção A pede uma tela nova: participantes e clubes tirados dos jogos, a tabela de cada grupo e
  nenhum pódio. Fica para uma etapa própria e, depois, para o ok da revisão antes da LIBERADAS.

**Recargas**, pelo pacote de cfdf9236, que nenhum commit posterior mexeu: can-1, crc-1, cuw-1, dom-1, gua-1, guy-1,
hai-1, hon-1, jam-1, mex-1, pan-1, pur-1, slv-1, sur-1, tri-1 e usa-1, mais a nca-1. As 17 deram "-> OK"; vieram 8
clubes novos na dom-1 e 1 na cuw-1. **A nca-1 voltou à LIBERADAS: 131 competições.** A Oceania não foi recarregada,
porque espera a coleta. As outras esperam a revisão.

**O que mudou no painel:**
- **Só a dica do ano** (anos em `mv`): 66 competições.
- **Valores de `mv`:** arg-1, arg-2, asa-1, bra-pr-1, hai-1, per-1, tah-2, tga-1, tri-1, cuw-1 e sur-1.
- **Seletor:** bra-ce-1, col-2, col-copa, cuw-1 e mex-1.
- **Recargas:** dados das recarregadas que mudaram (crc-1, cuw-1, dom-1, guy-1, hai-1, jam-1, mex-1, sur-1). Também
  da recarga vêm sur-1 1992/93 Santos de Nickerie e crc-1 1987/88 Ramonense, de "—" para 1ª divisão.

**Teste:** testar_telas com 738 telas (as 28 mudadas, a nca-1 e duas de cada outra), 0 erro. Conferido na tela:
- nca-1 1988 e sur-1 1964, a lista com a marca de rebaixado;
- a trajetória do Xilotepelt, sem 1988 e sem NaN;
- hai-1 2015, o "—" com a dica;
- bra-serie-c 1992, a dica de 1994;
- tah-2 2009/10, a dica de 2011/12.

## Agente 1 (26/12/2026): conferência de a52259da (RC5-214 a 217) e recargas/subidas liberadas em 26/12

**Consertos:**
- **RC5-215:** um só jeito de escrever a posição no JS (`posDe`): vazia vira "fora da classificação final (posição
  desconhecida)". Vale para a dica do quadradinho em História > Participações, a dica da trajetória e a Estreia e
  Última participação do resumo do clube. Também a Melhor e a Pior campanha e o "colocado" dos cartões do resumo da
  edição deixam de escrever "nullº" (ficam sem a posição). Conferido no navegador: 189 telas (participações, resumo,
  campanhas, classificação e participantes das 46 linhas sem posição), nenhum "nullº", "undefined" ou "NaN".
  Exemplos: Xilotepelt (nca-1) "Estreia 1988 · fora da classificação final (posição desconhecida)"; Producers (sur-1)
  na estreia e na última.
- **RC5-217:** a carga não olha mais a nota "posição desconhecida": a posição fica vazia só quando o pacote vem vazio
  (`futebol/carregar_pacotes.py`). Os pacotes de e0e2d069 já trazem vazia a do rebaixado. sur-1 1971: de 1º a 9º, na
  ordem do pacote (Coronie Boys 4º, M.V.V. 6º, P.V.V. 7º, Jai Hind 8º, Leo Victor 9º). No banco ficam 46 linhas sem
  posição, nas 11 ligas da lista (atg-1 2, ber-1 7, bon-1 3, dma-1 2, grn-1 1, guf-1 1, lca-1 2, mex-1 2, nca-1 1,
  skn-1 2, sur-1 23); a crc-1 não tem mais.
- **RC5-214:** a dica usa o rótulo da edição da própria competição no ano olhado (hai-1 2020/21 Ouverture: "em 2024";
  arg-2 1986/87: "em 1985"; hai-1 1988/89: "em 1990"). Sem edição naquele ano, fica como antes (aaaa/aa na liga de
  temporada cruzada). Com a mesma conta do `revisao/RC6/T8/dica_ano.py` nas 161: 14.016 dicas, nenhuma fora do rótulo.
- **RC5-216:** quando duas edições têm o mesmo ano e nome, o seletor leva a etiqueta da edição: "1974 (1) · Campeonato
  Sudanês (Shield)" e "1974 (2) · ...".
- **BOT1-013:** a carga passa a usar o nome que o pacote da própria competição dá ao seu país (antes só trocava o país
  criado só com o código). No banco, BOT = "Botsuana". Foi o único país com nome diferente entre pacote e banco.
- **GUI1-018 e bandeiras:** bandeiras de flagcdn.com (320 px, como as do acervo) para Guiné e para os outros países
  novos, e para os que já estavam no site sem bandeira: República Dominicana, Guiana, Porto Rico, Nicarágua, Líbia,
  Tonga, Samoa Americana, Tuvalu e Kiribati. São 36 ao todo. Bonaire, Guadalupe, Guiana Francesa e Martinica vêm com a
  bandeira própria. **Saint-Martin fica sem bandeira**: a do flagcdn é a da França.
- **msr-1:** o gerador quebrava (divisão por zero), porque nenhum clube tem mais de 1 jogo numa edição. O mínimo de
  jogos de uma campanha nas curiosidades passou a ter piso 1.

**Recargas e subidas**, todas pelo commit indicado (`carregar_head.py` com `REF`), todas "-> OK":
- **CONCACAF, e0e2d069:**
  - recarregadas: crc-1, sur-1, pan-1, usa-1, pur-1, hai-1, mex-1, jam-1, tri-1, cuw-1, hon-1, dom-1, guy-1 e nca-1;
  - novas na LIBERADAS: aia-1, aru-1, atg-1, bah-1, ber-1, blz-1, bon-1, brb-1, cay-1, cub-1, dma-1, glp-1, grn-1,
    guf-1, lca-1, msr-1, mtq-1, skn-1, smn-1, sxm-1, tca-1, vgb-1, vin-1 e vir-1.
  - O recado fala em "20 novas", mas a lista tem 24. Subi as 24 da lista. A msr-1 está igual desde cfdf9236.
- **Oceania, fcad2ea4:** nzl-1, nzl-2, nzl-copa, tga-1, fij-1, fij-2, cok-1, tah-1, tah-2, tah-copa, ncl-1 e van-2.
  - No main, nzl-1, tah-1, tah-2 e tah-copa já têm um commit mais novo (6f89ec133, ajustes de 25/12): **não
    carregado**.
  - O disco também não foi carregado. A ncl-2 segue fora (D-227).
- **África, pacote do main (541ed9fe4; gha-1 e ang-1 em ccb16f587):**
  - recarregadas: civ-1, lby-1, egy-1, mar-1, alg-1, tun-1, rsa-1, nga-1, gha-1, cmr-1, tan-1, ang-1, cod-1, sdn-1 e
    mli-1;
  - novas na LIBERADAS: sen-1, mtn-1, cgo-1, zam-1, gui-1 e bot-1.
- **Fora, como pedido:** a Ásia (tha-1, mas-1, aus-1, uzb-1, chn-1 esperam a conferência; qat-1, irq-1, jor-1, vie-1
  esperam a 1ª revisão; a qat-1 do site não foi recarregada), a Europa nova e a ncl-2.

**161 competições no site** (131 + 30).

**O que mudou no painel:**
- dados das 41 recarregadas, menos usa-1, jam-1, cuw-1, hon-1 e cok-1, que saíram iguais;
- as 30 novas;
- só a bandeira: asa-1, asa-2, asa-copa, kir-1, tga-2, tga-copa, tuv-1 e tuv-copa;
- o index.html, com os consertos acima.

**Teste:** testar_telas com 1.529 telas, 0 erro:
- todas as abas das 71 carregadas (41 recarregadas e 30 novas);
- duas telas de cada uma das outras 90.

Mais as 189 telas da conferência de texto do RC5-215.

## Agente 1 (26/12/2026): 4º recado da revisão (Ásia e qat-1), Oceania 6f89ec13 e Brasil dfd9b513

**Recargas e subidas**, todas pelo commit (`carregar_head.py` com `REF`), todas "-> OK":
- **Ásia**, cada pacote no commit pedido (o mesmo do main, 74cc0957b):
  - recarregadas: irn-1 2792ee37b, jpn-1 5e73b3118, kor-1 92a877e96, ksa-1 a7661e6c0, uae-1 c7c6d4385 e qat-1
    084313d39;
  - novas na LIBERADAS: tha-1 442788e34, mas-1 68f1a4f59, aus-1 ad8f8620b e uzb-1 75e72a94e.
  - Bandeiras da Tailândia e da Malásia (flagcdn); as da Austrália e do Uzbequistão já estavam no acervo.
  - Ninguém do painel usa o `partida_id` do pacote: a carga refaz a competição inteira, e os ids que mudaram não afetam
    nada.
  - A chn-1 espera (RC5-301, RC5-305, D-249).
- **Oceania 6f89ec13**: nzl-1, tah-1, tah-2 e tah-copa. As outras 8 da lista (nzl-2, nzl-copa, tga-1, fij-1, fij-2,
  cok-1, ncl-1 e van-2) não mudaram depois de fcad2ea4, que já estava no banco desde 82cbcee8. nzl-2 e nzl-copa mudaram
  no painel só pelo "de onde veio/para onde foi" da nzl-1.
- **Brasil dfd9b513** (pacotes em dfd9b513 ou e95594787):
  - novos na LIBERADAS: bra-rn-1, bra-pb-1, bra-ma-1, bra-se-1, bra-df-1, bra-ms-1, bra-rr-1, bra-ro-1, bra-pi-1,
    bra-ac-1, bra-es-1, bra-to-1 e bra-ap-1;
  - recarregados: os 14 estaduais do site, bra-sp-2, bra-serie-c, bra-serie-d e bra-copa-do-brasil. bra-sp-2 e
    bra-serie-d saíram iguais no painel.
  - **Não carregados:** os dois commits da coleta posteriores a dfd9b513, que ainda não foram reconferidos: af0111b3
    (lote 1 dos médios e baixos: RN, PB, MA e o código comum) e 4bb9cb44 (lote 2: SE, DF, MS e RC5-283 a 292).

**178 competições no site** (161 + 17).

**Conferido nos dados** (pedido da coleta Brasil):
- **AC (D-178):** 17 edições não oficiais, de 1919 a 1946, sem campeão e fora dos títulos.
- **PI (D-176):** 8 edições com a nota "outra linhagem". O pacote de dfd9b513 também tem 8; a coleta falou em 10.
- **Título dividido (D-07):**
  - sem vice: RN 1920, 1921 e 1926, SE 1982, CE 1992 e PR 1980;
  - com o vice decidido: BA 1938 (Galícia), BA 1999 (Conquista-BA) e SP 1973 (Palmeiras).
- **Santa Cruz-SE:** 408 jogos no banco.
- **D-228:** a nota "data entre ... (a página dá só o intervalo)" está no banco, mas **não aparece na tela**. O painel
  só mostra a observação de jogo sem placar (D-36), e o jogo com placar e sem data fica sem a nota. Vale para todas as
  ligas com D-228, não só o Brasil (no banco: tun-1 145, uae-1 177, uzb-1 224, zam-1 92, bra-copa-do-brasil 62...).
  - Proposta: na aba Jogos, o jogo sem data leva a nota no lugar da data. É uma tela que muda, então fica para uma
    etapa própria, com o ok de vocês.

**Teste:** testar_telas com 1.121 telas, 0 erro:
- todas as abas das 45 que mudaram (28 recarregadas e 17 novas);
- duas telas de cada uma das outras 133.

## Agente 1 (26/12/2026): 6º recado da revisão (RC5-336, 335, 094, 299, 300, CHN1-018 e sobras)

**Consertos:**
- **RC5-336:** com título dividido, só há 3º quando são 2 campeões e nenhum vice (1-1-3). Com 3 ou mais campeões, ou
  com vice, o clube seguinte já não é o 3º. Vale no gerador (ED.terceiro) e no Pódio (index.html). Nos Destaques
  da edição, o co-campeão aparece como "campeão" no lugar de "3º colocado" (CE 1992: "Icasa · campeão").
  - O 3º mudou em 4 edições das 178:
    - CE 1992 Guarani de Juazeiro e PB 1975 Auto Esporte, os dois do achado;
    - **BA 1999 Juazeiro e SP 1973 Corinthians**, que a mesma regra pega: 2 campeões e o vice decidido, então o vice
      ocupa o 3º lugar e o seguinte é o 4º. **Confiram se é isso que vocês querem.**
  - O RN 1920 segue com o Atlético Potiguar em 3º.
- **RC5-094:**
  - A nota de edição não oficial passa pela limpeza das outras notas (era ela que trazia o "(D-178)" do AC e o "(D-176)"
    do PI).
  - "decisão do Guilherme" entra nos ids da revisão.
  - Uma limpeza só de ids (`sem_ids`) vale no fim para toda nota (ED e EDS) e para a dica do jogo sem placar. Ela tira o
    trecho com o id, dentro ou fora de parênteses, e não tira as fontes (ex.: "(a RSSSF dá o Colón...)" fica).
  - Nas 178: **0 textos com "D-nn", id de achado, "decisão do Guilherme" ou "revisão"** (antes 313: 121 notas e 58
    dicas de W.O.).
  - Parênteses: 237 dicas de jogo sem placar já estavam no ar com o parêntese aberto. É o texto do banco, que vem
    assim do pacote (ex.: bra-al-1 1983 "placar desconhecido: vitória do CSA (a página diz só quem venceu; ...como o
    W.O."). É da coleta.
- **RC5-299:** "Maior goleada fora de casa" só com vitória do visitante. Sem nenhuma, o cartão sai (msr-1).
- **RC5-300:** quando o ano olhado tem duas edições com rótulos diferentes, a dica mostra só o ano (swe-1 1923
  "em 1924"; col-2 2020 "em 2021").
- **CHN1-018:** CHN ligado ao cn.png do acervo. A bandeira entra no site quando a chn-1 subir.
- **RC5-335, escudos pelo ogol:**
  - O `baixar_escudos.py` não lia os calendários novos da Ásia e da Oceania, porque o nome do arquivo traz o número da
    edição no ogol ("calendario_101973_..."), não o ano. Agora lê o ano no título da página. Também lê
    "calendario_2011-12_...", que fazia o script parar.
  - Clubes com escudo:
    - tha-1: 0 → 44 de 54;
    - aus-1: 0 → 32 de 55;
    - uzb-1: 0 → 22 de 42;
    - mas-1: 1 → 30 de 42.
  - A mesma busca deu escudo a 367 clubes de outras 32 ligas do site, a maioria do Caribe: mtq-1 41, brb-1 29, guf-1
    28, glp-1 26, grn-1 25, ber-1 20, bra-se-1 19, bra-ma-1 16, blz-1 16, cay-1 16, dma-1 16, gdr-1 15, tca-1 15,
    bah-1 14, sxm-1 13, vgb-1 13, bon-1 10, tch-1 9, smn-1 8, e 1 a 3 em arg-1, arg-2, arg-copa, ger-1, hun-1, jpn-1,
    nga-1, nzl-1, nzl-copa, tah-1, tah-2, tah-copa e vin-1.
  - Conferi as folhas de todos e tirei três errados (agora em ERRADOS): Sportivo Acassuso (veio o do Club Atlético San
    Isidro), Amical Club (o do Stade Lamentinois) e AS Taravao AC (o do AS Pueu).

**Sobras:**
- **NZL1-005 e BRAPR1-011:** a busca do ogol quase não achou nada (nzl-1 47 → 48 de 102, tah-1 15 → 16, bra-pr-1
  igual). Fica pendente: precisa de outra fonte.
- **SP-028:**
  - Para mostrar "Red Bull Brasil" de 2015 a 2019, o painel precisa de nome de época, que ele ainda não tem (usa sempre
    o nome do cadastro). É recurso novo, para uma etapa própria.
  - Os nomes trocados em clube_nome (União Bandeirante, Internacional-SP) só servem para casar nomes na carga e não
    aparecem na tela.
- **BRAMG1-009** (nomes "13 De Maio" e outros, cidade de Hellênico-MG e Ipanema) **e BRC-001** (nota do Igaci 2025):
  vêm do pacote da coleta. Ficam para a coleta.
- **A2-029:** pela RECONF de 26/12, o que faltava saiu: o pódio de 1993 já não tem o 3º e as posições repetidas são o
  formato pedido. Nada a fazer.

**Teste:** testar_telas com 1.716 telas, 0 erro:
- todas as abas das 80 que mudaram;
- duas telas de cada uma das outras 98.

Conferido no navegador:
- os pódios de CE 1992, PB 1975 e SP 1973;
- os Destaques de CE 1992 e PB 1975;
- msr-1 sem a goleada fora;
- as dicas de swe-1 1923 e col-2 2020;
- as notas de AC 1921 e ES 1956.

## Agente 1 (29/12/2026): nota do intervalo de datas na aba Jogos (D-228, D-255)

- **D-255:** a aba Jogos não mostra a data de nenhum jogo. Por isso o jogo sem data ganha um "ⓘ" ao lado do placar,
  com a dica "Sem data: entre 18/01/1997 e 19/01/1997", como já faz o jogo sem placar.
  - O texto vem da observação do jogo ("data entre ... (a página dá só o intervalo)"), sem o parêntese da fonte.
  - Vale só para o jogo **sem data** no banco. O jogo que ganhou o dia pelo ogol, como em PE 2000 e 2001, tem data e
    fica sem a dica.
  - Valem os jogos da tabela (`dn` na edição: índice do jogo → texto) e os desempates (fim da linha de `xj`). O jogo sem
    placar já mostrava a observação inteira.
  - **Nas 178: 7.145 jogos com a dica, iguais ao banco** (jogos com placar, sem data e com a nota nas ligas do site).
  - Conferido no navegador: tun-1 1996/97 (21 jogos na 1ª rodada), bra-pe-1 2000 (Náutico 2 × 1 Ferroviário Serra
    Talhada, "entre 05/02 e 07/02") e o desempate da alg-1 1997/98 (WA Boufarik 0 × 2 USM Blida).
- **RC5-336:** como a revisão confirmou (29/12), SP 1973 e BA 1999 ficam como estão: o vice (Palmeiras, Conquista-BA)
  ocupa o 3º lugar no 1-1-3, e o 4º da tabela já não aparece.
- Mudaram os dados das 69 competições com jogo sem data e o index.html. Nenhuma recarga.
- **Teste:** testar_telas com 1.529 telas, 0 erro (todas as abas das 69 que mudaram e duas de cada uma das outras
  109).

## Agente 1 (29/12/2026): recargas da Ásia e do Brasil liberadas em 29/12 e os achados da conferência de 6691e064/e01a5777

**Recargas**, todas pelo commit (`carregar_head.py` com `REF`), todas "-> OK" e sem clube novo:
- **Ásia:** qat-1 3d0db7663, ksa-1 494ec3636, uae-1 0f77fe8f9, aus-1 8a0cad34d, uzb-1 7951df409, tha-1 10d57db5e, irn-1
  435fed5b6, mas-1 a13bc84eb e kor-1 bf9fb8f96. Cada um é o último commit do pacote no main. A chn-1 espera (RC5-337 a
  339).
- **Brasil, pelo 6121ddd97:** bra-sc-1, sp-1, pa-1, al-1, am-1, ba-1, go-1, mg-1, pe-1, pr-1, rs-1, rj-1, ce-1, mt-1, pb-1,
  ma-1, se-1, df-1, ms-1, pi-1, rr-1, ac-1, es-1, to-1, ap-1, bra-sp-2 e bra-serie-c.
  - O main já tem um commit mais novo em vários desses pacotes (a8310fbb2): **não carregado**.
  - bra-rn-1 e bra-ro-1 ficam como estão (RC5-360, RC5-367).
  - Nada do painel usa o `partida_id` do pacote: a carga refaz a competição inteira.
- **Fora:** a Oceania 16520fc9 (recado da coleta, que espera a revisão), a chn-1, bra-rn-1, bra-ro-1 e a Europa nova.

**Campeão, vice e 3º que mudaram no ar** (todos do Brasil, pelo 6121ddd97; nenhum campeão mudou):
- **SC 1931:** vice Atlético Catarinense → Caxias-SC, e 3º Caxias-SC → Brasil de Tijucas (RC5-269).
- **PA 2012:** 3º São Francisco-PA → Tuna Luso (RC5-273).
- **SP 2008:** 3º Guaratinguetá → São Paulo (RC5-270).
- **AC 2024:** 3º Rio Branco-AC → Vasco da Gama-AC.
- **PB:**
  - 1976: vice Treze → Desportiva Borborema, e 3º Auto Esporte → Treze;
  - 1989: vice Botafogo-PB → Nacional-PB, e 3º → Botafogo-PB;
  - 2001: vice Atlético-PB e 3º Botafogo-PB (antes vazios).
- **PI:**
  - 1969: vice River-PI (antes vazio);
  - 1984: 3º River-PI → Auto Esporte-PI;
  - 1995: 3º 4 de Julho → Parnaíba.
- **SE:**
  - 3º em 1947 (Sergipe → Vasco-SE) e 1949 (Confiança → Sergipe);
  - vices novos em 1962-1967 e 1983, com o 3º de 1983 (Itabaiana).
- **AP:** vices novos em 1945, 1952, 1960, 1964, 1965, 1969, 1974, 1979, 1981, 1982 e 1989, e 3º em 1964, 1965 e 1974.
- **MA:** vices novos em 1941, 1944, 1946 e 1955.

**Consertos:**
- **RC5-372 e RC5-373:** escudos em ERRADOS (arquivos apagados de data/escudos e do painel):
  - Pride of Gall Hill e Beverley Hills;
  - os dois duvidosos: US Riveraine (logotipo de vela e remo) e Inter Nassau FC U-17 ("Seventeen FC");
  - IBI.
- **RC5-374:** pelo critério de época (CL-023), saíram os escudos de depois de 1990 do Chemie Leipzig, do Motor Suhl, do
  Stahl Eisenhüttenstadt, do Fortschritt Bischofswerda e do VSS Košice (que vale para a hun-1 e a tch-1). Se o
  Guilherme preferir manter a linhagem, voltam.
- **RC5-376:** sem pontuação na fonte (EDS.pv vazio), a edição fica sem os cartões "Melhor mandante" e "Melhor
  visitante".
  - O `testar_telas.py` agora também acusa "NaN", "undefined", "nullº" e "null colocado" no texto e nas dicas da aba
    aberta.
- **RC5-377:** `melhor()` com lista vazia dá null. A bon-1 1977 abre a aba Jogos sem erro (a defesa não tinha ninguém
  com metade dos jogos).
- **RC5-378:**
  - `sem_ids` trata parêntese dentro de parêntese e não põe espaço novo antes de "(". RJ 1925 volta a ter "(WO-0: América
    não compareceu devido a morte de seu presidente (em acidente de trem))"; irn-1 2025/26 "data(s)"; tga-2 2013
    "Warlord(s)".
  - O mesmo espaço vinha da `nota_da_edicao`: aus-1 "ponto(s)", "jogo(s)".
- **RC5-379:**
  - A nota de edição não oficial usa só a `sem_ids`, sem a regra de fonte. Voltam os fatos de AC 1930 ("campeão o A.A.
    Militar e vice a A.A. Acreana...; o Futebol Nacional dá a ordem inversa"), AC 1928 e 1935-1945 ("edição sem jogos em
    nenhuma fonte"), AC 1919/1920 e ven-1 2015.
  - tch-1 1948 volta a "(RSSF: \"fall championship; not official\")" inteiro.
  - Minúscula depois de "Edição não oficial:" quando a nota começa por palavra comum ("campeão", "campeonato", "liga"...).
- **RC5-381:** com título dividido, o vice oficial aparece como "vice" nos Destaques (SP 1973: "Palmeiras · vice").
- **RC5-382:** o intervalo termina na 2ª data, inclusive no formato "entre 1 e 2/04" (brb-1 2004: "Sem data: entre
  10/04 e 02/05/2004", sem o "e mando desconhecidos"). Nas 7.149 notas do banco, todas casam a regra.
- **Para as coletas, sem mudança minha:** RC5-375 (cro-1, clubes.csv da coleta Europa) e RC5-380 (261 observações com
  parêntese aberto, coleta Brasil).

**Teste:** testar_telas com 1.268 telas, 0 erro (agora acusa também texto quebrado):
- todas as abas das 51 que mudaram;
- as 43 edições sem pontuação com jogos (RC5-376);
- bon-1 1977 Jogos e Resumo;
- duas telas de cada uma das outras 127.

A checagem nova foi testada com um "NaN" posto de propósito numa tela, e acusou.

## Agente 1 (29/12/2026): recarga da Oceania pelo 16520fc98 (3º recado da revisão de 29/12)

- **Recarregadas pelo 16520fc98:** nzl-1, nzl-2, nzl-copa, tga-1, fij-1, fij-copa, cok-1, tah-1, tah-2, tah-copa,
  ncl-1, ncl-copa, sam-1, sol-1 e png-1. O pacote da tah-2 está em 222315857, que vem antes. Todas "-> OK", nenhum
  clube novo.
- Nada do painel usa o `partida_id` do pacote. Os 75 ids da nzl-copa que mudaram não afetam nada, porque a carga
  refaz a competição inteira.
- **No painel:**
  - Nenhum campeão, vice ou 3º mudou.
  - Mudaram os jogos (EDS) das 15.
  - Mudaram os artilheiros (ARTC) de tah-1, tah-2, tah-copa, png-1 e sol-1, e as curiosidades de tah-1 e tah-copa.
- **Fora:** asa-1, van-1 e van-2 (não mudaram) e a ncl-2 (D-227).
- **Teste:** testar_telas com 611 telas, 0 erro (todas as abas das 15 e duas de cada uma das outras 163).

## Agente 1 (29/12/2026): América do Sul pelo c91955e2 e RC5-422

**Subidas e recargas pelo c91955e2** (`carregar_head.py` com `REF`; o mesmo commit do main nos 45 pacotes), todas
"-> OK":
- **NOVAS na LIBERADAS (30):** per-2, per-3, per-copa-liga, per-copa-bicentenario, per-supercopa, per-torneo-inca,
  chi-2, chi-3, chi-copa-liga, chi-supercopa, bol-2, bol-3, bol-copa-liga, bol-torneo-play-off, par-2, par-3,
  par-supercopa, ecu-3, ecu-supercopa, col-3, col-supercopa, ven-supercopa, uru-supercopa, arg-3, arg-copa-liga,
  arg-copa-superliga, arg-copa-campeonato, arg-supercopa, arg-supercopa-internacional e arg-trofeo-campeones.
  - Os 9 países já estavam no site, com bandeira.
  - Escudos (clubes com escudo): arg-3 43/116, chi-2 45/83, chi-3 23/175, ecu-3 23/360, per-2 30/161, per-3 24/258,
    bol-2 25/223, par-2 25/78, par-3 15/52, col-3 2/39; nas copas e supercopas, quase todos.
- **Recarregadas (15):** chi-1, bol-1, par-1, par-copa, col-1, ecu-1, ecu-2, col-copa, ecu-copa, ven-1, uru-1, uru-2,
  uru-copa, arg-1 e arg-copa. Mudaram no painel todas menos a arg-copa, que saiu igual.
- **Esperam (ficam como estão):** per-1, col-2, chi-copa, ven-copa, ven-2, ven-3, arg-2 e uru-3.
  - Em per-1, col-2 e chi-copa mudou só o "de onde veio/para onde foi" (mv) e o nome dos níveis 2 e 3 (CONF.niveis),
    porque a 2ª e a 3ª divisões do país entraram no site. Os dados delas, não.
- Nada do painel usa o `partida_id` do pacote.

**Vice e 3º que mudaram no ar** (das recarregadas; nenhum campeão):
- uru-2 1998: **vice Progreso → Frontera Rivera**; 3º em 1988 (El Tanque Sisley → Sud América).
- bol-1: 3º em 1976 (Blooming → Guabirá) e 1978 (San José → Oriente Petrolero).
- col-1: 3º em 1995 (América de Cali → Atlético Nacional) e 2000 (Independiente Santa Fe → Deportes Tolima).
- ecu-2: 3º em 2007 (Aucas → Técnico Universitario) e 2020 (Atlético Porteño → América de Quito).
- ven-1: 3º em 1994 (Mineros de Guayana → Trujillanos).

**Gerador:** per-supercopa, par-supercopa, arg-copa-campeonato e arg-trofeo-campeones não têm nenhum empate. O cartão
"Empate com mais gols" sai, e o gerador parava aí.

**RC5-422:**
- Sem pontuação (EDS.pv vazio), a Classificação fica sem a coluna Pts. Se a fonte dá os pontos oficiais de alguma linha,
  a coluna fica, com esses pontos, mas sem a dica "vitória = null pontos" (glp-1, guf-1, ksa-1, qat-1, smn-1, uae-1: 22
  edições).
- A linha sem os pontos oficiais mostra "—", e não a conta com pontuação nula.
- Em Campanhas do clube, "–". O cartão "Vantagem do campeão" só sai com pontuação.
- No navegador: ksa-1 1957/58 e tga-1 1990 sem a coluna; glp-1 1968/69 com os pontos da fonte e sem a dica.
- O `testar_telas.py` passa a acusar também "null" solto.

**208 competições no site** (178 + 30).

**Teste:** testar_telas com 2.092 telas, 0 erro (agora acusa também "null" solto):
- 1.249: todas as abas das que mudaram ou entraram e duas telas de cada uma das outras;
- 843: a Classificação de todas as edições sem pontuação (RC5-422).

## Agente 1 (29/12/2026): recarga da Oceania pelo 7d95b2cfd (6º recado da revisão de 29/12)

- **Recarregadas pelo 7d95b2cfd** (o mesmo commit do main nos 10 pacotes): nzl-1, nzl-2, nzl-copa, tga-2, fij-1, tah-1,
  tah-2, tah-copa, ncl-copa e van-2. Todas "-> OK", nenhum clube novo.
- **No painel:**
  - Nenhum campeão, vice ou 3º mudou.
  - Mudaram os jogos (datas e notas) das 10.
  - Mudaram também os artilheiros da tah-copa e a cobertura de autores da tah-2.
- **Fora:** a ncl-2 (D-227).
- **Teste:** testar_telas com 586 telas, 0 erro (todas as abas das 10 e duas de cada uma das outras 198).

## Agente 1 (30/12/2026): 8º recado da revisão de 29/12 (RC5-426 e Brasil pelo fa589a5a9)

- **Brasil, pelo fa589a5a9:** recarregadas bra-sp-1 e bra-to-1, "-> OK", nenhum clube novo.
  - Nenhum campeão, vice ou 3º mudou. Mudaram os jogos, os artilheiros e, na bra-to-1, algumas linhas da tabela.
  - Todo o resto do Brasil espera, como pedido: RN, RO, A2, Séries C e D, Copa do Brasil, MT 1942 e as renomeações de
    clubes.
- **RC5-426:** sem pontuação na fonte (EDS.pv vazio), o Duelo conta vitórias.
  - A barra mostra o número de vitórias, e a dica traz "1 V · 0 E · 0 D".
  - A nota diz "Vitórias contra os N adversários que os dois enfrentaram (a fonte não dá a pontuação)" e "venceu mais
    contra".
  - Com pontuação, nada muda.
  - No navegador: fij-copa 1991 (Ba FC × Labasa "1 V · 0 E · 0 D"), kir-1 1984, jpn-1 1993 e bra-sp-1 2024 (com
    pontos).
- **Fora, sem mudança:** chn-1, as 8 da América do Sul que esperam, ncl-2 e a Europa nova.
- **Teste:** testar_telas com 789 telas, 0 erro:
  - 450: todas as abas das 2 recarregadas e duas telas de cada uma das outras;
  - 339: o Duelo de todas as edições sem pontuação com jogos.

## Agente 1 (30/12/2026): recarga da Oceania pelo 7eba611be

- **Recarregadas pelo 7eba611be** (o mesmo commit do main nos 10 pacotes): nzl-1, nzl-2, fij-1, fij-2, fij-copa, cok-1,
  tah-1, ncl-copa, van-2 e sam-1. Todas "-> OK", nenhum clube novo.
- **No painel:**
  - Nenhum campeão, vice ou 3º mudou.
  - Mudaram só os jogos (EDS) de nzl-1, nzl-2, sam-1 e tah-1. Na sam-1 2017 são 55 jogos (eram 57; D-261).
  - fij-1, fij-2, fij-copa, cok-1, ncl-copa e van-2 saíram iguais no painel.
  - Os arquivos regravados só com outra ordem das chaves de CONF.niveis (fij-1, fij-2, fij-copa, tah-2, tah-copa)
    ficaram de fora do commit.
- Nada do painel usa o `partida_id` do pacote: a carga refaz a competição inteira.
- **Fora:** a ncl-2 (D-227).
- **Teste:** testar_telas com 590 telas, 0 erro:
  - todas as abas das 10, mais as da sam-1 2017;
  - duas telas de cada uma das outras 198.

## Agente 1 (30/12/2026): Oceania pelo e3b124fb2 (4º recado) e América do Sul pelo 95cd0159e (3º recado)

**Oceania, pelo e3b124fb2** (o mesmo commit do main nos 18 pacotes): nzl-1, nzl-2, nzl-copa, asa-1, asa-2, fij-1,
fij-2, fij-copa, cok-1, tah-1, tah-2, ncl-1, ncl-copa, van-1, van-2, sam-1, sol-1 e png-1.
- Todas "-> OK".
- Na nzl-2 e na nzl-copa saíram os cadastros antigos (Papanui Suburbs, North Beach...), juntados no Papanui Redwood e no
  Parklands United (NZL2-009). A van-1 tem 3 clubes novos e 3 apagados.
- No painel mudaram nzl-1, nzl-2, nzl-copa e fij-copa. As notas "data incerta" ficam no banco: o painel não mostra a
  observação de jogo com data.
- Nenhum campeão, vice ou 3º mudou.

**América do Sul, pelo 95cd0159e** (o mesmo commit do main nos 24 pacotes):
- **NOVAS na LIBERADAS:** ven-2 e uru-3. **210 competições no site.**
- **Recarregadas (22):** arg-1, arg-2, arg-3, arg-copa, arg-copa-superliga, uru-1, uru-2, par-1, par-2, par-3,
  ven-copa, col-1, ecu-1, ecu-3, per-1, per-2, chi-1, chi-3, chi-copa, chi-supercopa, bol-1 e bol-3. Todas "-> OK".
- **3º que mudaram no ar** (nenhum campeão ou vice):
  - arg-1 1976 Nacional: Talleres → Huracán;
  - arg-2: 1931 (Boca Alumni → Progresista) e 1971 (Nueva Chicago → San Telmo);
  - bol-3 2015: Quebracho → Arauco Prado;
  - per-1: 1984 (Coronel Bolognesi → CNI) e 1985 (Alianza Lima → Los Espartanos).
  - O Sport Boys passa de 5º a 4º em 1986.
  - arg-2 1963 (Unión em 3º) e 1994/95 (Deportivo Italiano rebaixado) **já estavam certos no ar**: não mudaram.
- arg-copa, arg-copa-superliga e uru-copa saíram iguais no painel.
- **Esperam:** ven-1, ven-3, col-2, bol-2, per-3 e chi-2. Na ven-1 mudaram só 2 valores do "de onde veio/para onde
  foi", porque a ven-2 entrou no site.
- Nada do painel usa o `partida_id` do pacote.
- Os arquivos regravados só com outra ordem das chaves ficaram de fora do commit.

**Fora:** ncl-2 (D-227), chn-1, Europa nova e o Brasil além de SP e TO.

**Teste:** testar_telas com 879 telas, 0 erro (todas as abas das 25 que mudaram e das 2 novas, e duas telas de cada uma
das outras 183).

## Agente 1 (30/12/2026): recarga da Oceania pelo a60abe8e7 (5º recado da revisão de 30/12)

- **Recarregadas pelo a60abe8e7** (o mesmo commit do main): nzl-copa e fij-copa, "-> OK", nenhum clube novo.
- Nada do painel usa o `partida_id` do pacote (os 58 da nzl-copa e as semifinais da fij-copa 2001).
- **No painel:**
  - Nenhum campeão, vice ou 3º mudou.
  - fij-copa: os jogos.
  - nzl-copa: os jogos e o que vem deles (participações, vitórias, curiosidades e textos), com o gol a mais de 1999.
- **Teste:** testar_telas com 454 telas, 0 erro (todas as abas das 2 e duas telas de cada uma das outras 208).
- **Não carregado:** o eb678bc0, que a coleta pediu em 30/12 (3 notas a mais na fij-copa 2004). Espera a revisão.

## Agente 1 (30/12/2026): Brasil pelo f0a64d701 (8º recado da revisão de 30/12)

**Recarregadas pelo f0a64d701** (o mesmo commit do main nos 22 pacotes): bra-ac-1, al-1, ap-1, ce-1, df-1, es-1, go-1,
ms-1, mt-1, pb-1, pe-1, pi-1, pr-1, rj-1, ro-1, rr-1, sp-1, to-1, bra-sp-2, bra-serie-c, bra-serie-d e
bra-copa-do-brasil. Todas "-> OK".
- **Dom Pedro → Real Brasília (D-187):** um cadastro só. O antigo (clube 1285) saiu depois de DF, Série C, Série D e
  Copa recarregadas.
- **3º Distrito (MT 1942, Várzea Grande):** clube novo.
- **Renomeações 1484 "13 de Maio", 1495 "Atlético Três Corações" e 1532 "Nacional de Muriaé":** os nomes novos estão
  no pacote da bra-mg-1, que espera. O 1495 está também no da Série C.
  - A Série C recarregada criou um cadastro novo "Atlético Três Corações" (12367), porque a carga casa os clubes pelo
    nome exato e o 1495 ainda tinha o nome antigo.
  - Para não duplicar e cumprir o pedido: no banco, troquei o nome dos três (1484, 1495 e 1532) para os do pacote e
    recarreguei a Série C pelo mesmo f0a64d701. Ela passou a usar o 1495 (12 jogos), e o 12367 saiu (sem jogo).
  - Os escudos dos três foram renomeados no acervo (data/escudos e ogol_auto.json) e continuam.
  - Na bra-mg-1 mudam só esses três nomes (ED igual). Quando ela for liberada, o pacote já casa pelo nome novo.
- **Muda no ar:**
  - vices: PR 1926 Athletico-PR (D-264), MT 1942 Dom Bosco-MT (D-262), e DF 1999 e 2008, que trocam Dom Pedro por Real
    Brasília (o mesmo clube);
  - rebaixados: AL 2025 (Igaci), PE 2020 (Decisão e Petrolina) e DF (Real Brasília no lugar de Dom Pedro);
  - 36 terceiros nas ligas recarregadas: PR 8, CE 6, GO 4, PB 3, PE 3, AC 2, AP 2, MT 2, RJ 2, AL 1, DF 1, MS 1, RO 1;
  - nenhum campeão.
- sp-1, sp-2 e Série D saíram iguais no painel.
- **Esperam:** bra-am-1, ba-1, ma-1, mg-1 (só os 3 nomes mudam), pa-1, rn-1, rs-1, sc-1 e se-1.
- Nada do painel usa o `partida_id` do pacote.
- **Teste:** testar_telas com 760 telas, 0 erro (todas as abas das 20 que mudaram e duas telas de cada uma das outras
  190).

## Agente 1 (30/12/2026): RC5-493 e a fij-copa pelo eb678bc0b (9º recado da revisão de 30/12)

- **RC5-493:**
  - `clube_nome` passa a ter o pacote na chave: `PRIMARY KEY (nome_chave, fonte, clube_id, pacote)` em
    `futebol/esquema.sql`.
  - Banco anterior: a carga refaz a tabela na primeira recarga e copia todas as linhas.
  - Cada pacote grava a sua linha do nome da fonte. A recarga de um pacote apaga só as dele, e o nome fica enquanto
    algum outro pacote o usa.
  - Recarregada a bra-to-1 pelo f0a64d701 (o pacote nesse commit é o de d372daa31; o main tem um mais novo,
    627db01fc, que não entrou). O clube 2112 Paraíso volta a ter "Paraíso" (ogol 2008-2018) e "Intercap" (rsssf
    2010-2012).
  - No banco, clube_nome passa de 37.335 para 37.371 linhas.
  - Quem lê a tabela (o gerador e os clubes_*.py da coleta Brasil) monta listas e dicionários: linha repetida de outro
    pacote não muda nada.
- **fij-copa pelo eb678bc0b:** "-> OK". As 3 notas novas de 2004 ficam no banco: o painel não mostra a observação de
  jogo com data.
- **O painel não mudou** (as duas competições saíram iguais, a mesma VERSAO cdbad99664): nada a publicar.
- **Teste:** testar_telas com 454 telas, 0 erro (todas as abas das 2 e duas telas de cada uma das outras 208).

## Agente 1 (30/12/2026): América do Sul pelo d7c683376 (10º recado da revisão de 30/12)

- **Recarregadas pelo d7c683376** (o mesmo commit do main nos 28 pacotes; 27): arg-1, arg-2, arg-3, bol-1, bol-2,
  chi-1, chi-2, chi-3, chi-copa, col-1, col-2, ecu-1, ecu-2, ecu-3, par-1, par-2, par-3, per-1, per-2, per-3, uru-1,
  uru-2, uru-3, uru-copa, ven-1, ven-2 e ven-copa. Todas "-> OK".
- **NOVA na LIBERADAS:** ven-3 (24 edições, 2.927 jogos, 146 clubes novos; 9 de 184 clubes com escudo). **211
  competições no site.**
- **Jogos que saíram** (conferido pelo clube, pela data e pelo placar, não pelo id):
  - arg-1: de 43.698 para 43.695.
    - Saiu o Newell's × Lanús de 19/07/1968, sem placar, que repetia o W.O. de 16/06 (fica o W.O., com a nota).
    - Os dois jogos de 1976 gravados duas vezes (Atlanta × Estudiantes e Ferro Carril Oeste × Vélez Sarsfield) viraram
      um só cada, com o placar e a data do início (D-259).
    - Nenhum jogo certo sumiu.
  - bol-2: de 2.487 para 2.490, sem nenhum que saísse. Os 3 novos: Fancesa 3-1 Real Tomayapo (2020), Universitario de
    Beni 2-1 24 de Septiembre e 24 de Septiembre 1-3 Torre Fuerte (2023).
- **3º que mudaram no ar** (nenhum campeão ou vice):
  - bol-2: 2008 (Universidad Cruceña → Fancesa) e 2020 (Vaca Díez → Fancesa);
  - chi-2: 2024 (Rangers de Talca → Deportes Limache) e 2025 (Cobreloa → Deportes Concepción).
- ecu-1 e ecu-2 saíram iguais no painel. Na ven-supercopa entrou só o nome da 3ª divisão (CONF.niveis), porque a ven-3
  entrou no site.
- **Fora:** todo o Brasil (espera a reconferência de 627db01fc, 17483fc10 e 8e11eb4a8), chn-1, ncl-2 e a Europa nova.
- **Teste:** testar_telas com 881 telas, 0 erro (todas as abas das 27 que mudaram ou entraram e duas telas de cada uma
  das outras 184).

## Agente 1 (30/12/2026): nzl-1 pelo 11475f125 (10º e 12º recados da revisão de 30/12)

- A América do Sul pelo d7c683376 (parte 1) já estava no ar em 970b6678.
- **nzl-1 pelo 11475f125** (o mesmo commit do main): "-> OK".
  - 57 edições (eram 56) e 8.079 jogos (eram 7.849: +230), nenhum clube novo.
  - Os 4 clubes casam com o cadastro que já existia, pelos mesmos ids: Northern Rovers 9003, Otago University 6038,
    Wainuiomata 6161 e Wairarapa United 6164.
  - As outras 56 edições estão iguais.
- **2021 (D-304, RC5-545):** sem campeão e sem vice no banco. Na tela, nenhum pódio, como as outras edições sem campeão
  (D-31).
  - O Wellington Olympic é o 1º da classificação, mas não vira campeão. Os pódios dele seguem os de antes (2022, 2023,
    2025 e 2026).
  - **Dois ajustes no gerador**, pela nota dessa edição:
    - a nota "Sem campeão" não repete mais o "edição sem campeão" com que a observação começa (`nota_sem_campeao`, nos
      dois lugares que montam essa nota). Fica "Sem campeão: fase nacional cancelada; só a fase regional...";
    - referência a código da coleta ("(explicacoes.CORRIGE)") entra no filtro dos ids (ID_DA_REVISAO) e sai da tela.
  - Nas outras 210, nenhuma nota mudou.
- nzl-2 e nzl-copa mudaram só pelo "de onde veio/para onde foi" e pelas curiosidades, que olham a nzl-1.
- **Fora:** todo o Brasil (RC5-517 a 519), chn-1, ncl-2 e a Europa nova.
- **Teste:** testar_telas com 477 telas, 0 erro (todas as abas das 3, a nzl-1 2021 e duas telas de cada uma das outras
  208).

## Agente 1 (02/01/2027): América do Sul pelo 29166d9b6 e 5 novas da Ásia (14º recado da revisão)

**1. América do Sul, pelo 29166d9b6** (o mesmo commit do main nos 14 pacotes): arg-1, arg-2, arg-3, bol-2, chi-1,
chi-2, chi-3, chi-copa, per-1, per-3, uru-3, ven-2, ven-3 e ven-copa. Todas "-> OK".
- **RC5-564:** saíram como órfãos exatamente os cadastros 12401, 8670, 8691 e 8686 (ven-3: 1; ven-copa: 3). Os jogos
  foram todos para o que fica:
  - Cenfemaca FC 8674: 1 + 38 = 39;
  - Atlético Córdoba (Venezuela) 12383: 46 + 2 = 48;
  - Pacairigua SC 12468: 17 + 4 = 21;
  - Marineros de Margarita 12460: 44 + 1 = 45.
  Na ven-3 (2005/06 e 2007/08) e na ven-copa (2008, 2009 e 2017) muda só o nome desses clubes; as posições ficam
  iguais.
- **3º que mudaram no ar** (os 5 da lista): arg-1 1919 Amateurs Atlanta, arg-2 1932 Sportivo Acassuso, arg-2 1959
  Unión, per-1 1931 Alianza Frigorífico e per-1 1933 Ciclista Lima. Nenhum campeão, vice ou rebaixado mudou.
- **Posições abaixo do pódio:** arg-1 1919 Amateurs; arg-2 1931, 1932, 1933, 1940, 1949, 1959 e 1971; bol-2 2024 e
  2026; per-1 1931 e 1933; per-3 2015 a 2018, 2025 e 2026.
- **Placares** (conferidos no banco, contra a cópia de antes da carga):
  - arg-2 1932, 25 de Mayo × Sportsman: W.O. → "n/p";
  - chi-2 2009, San Luis de Quillota × Deportes Copiapó: W.O. → "awd" 0-3;
  - ven-2 2007/08, Minervén × América FC: 3-0 "awd" → "n/p";
  - ven-copa 2014, Lotería del Táchira × Ureña SC: "awd" → "wo_v".
- **Edições com jogos mudados:** arg-1 13, arg-2 8, per-3 7, arg-3, bol-2 e per-1 2 cada, e chi-2, chi-3, uru-3, ven-2
  e ven-copa 1 cada.
- chi-1 e chi-copa saíram iguais no painel.

**2. Ásia, novas na LIBERADAS, cada uma pelo commit do pacote** (o mesmo do main):
- sgp-1 eb0ca76e4, oma-1 43947e98e, jor-1 36334c853, bhr-1 0faf1f256 e tkm-1 4019502ac.
- Nível 1, com país e bandeira: sg, om, bh e tm do flagcdn, no acervo; jo já estava.
- "De onde veio/para onde foi": cada uma é a única liga do país no site.
- **216 competições no site** (211 + 5).
- **Cadastros novos, contados pelo banco: 180** (ids 12513 a 12692): OMA 40, JOR 40, TKM 33, SGP 32, BHR 25, e 10
  estrangeiros da liga de Singapura (CHN 4, AUS 2, JPN 1, MAS 1, KOR 1, FRA 1).
  - Nenhum repete um cadastro que já existia: comparado pelo nome, no país e entre os novos.
  - Os estrangeiros são times-satélite ou convidados, como o Albirex Niigata (S) e o Harimau Muda B, diferentes do
    Albirex Niigata e do Harimau Muda A.
  - Casaram com cadastros que já existiam o Harimau Muda A e o DPMM, da mas-1. As outras 4 não têm clube em comum com
    as competições do banco.
- Clubes com escudo: sgp-1 16/45, oma-1 28/40, jor-1 20/40, bhr-1 18/24 e tkm-1 14/33.

**Fora:** todo o Brasil, chn-1, ncl-2, a Europa nova e as 26 novas da Ásia (idn, kuw, irq, vie, cam e as do lote 2).

**Teste:** testar_telas com 738 telas, 0 erro (todas as abas das 13 que mudaram e das 5 novas, e duas telas de cada uma
das outras 198).

## Agente 1 (02/01/2027): 5 novas da Ásia e 9 recargas (15º recado da revisão)

Cada liga pelo commit do pacote, todos iguais ao do main, menos a aus-1: carregada pelo 2e90693bb, não pelo 1e0f2837c
do main. Todas "-> OK".

**SUBIRAM:** irq-1 8f7115acd, vie-1 e705f364c, kuw-1 98d61c848, cam-1 d0c890a47 e chn-1 41d747dda.
- **221 competições no site** (216 + 5).
- Nível 1, com país e bandeira: vn e kh do flagcdn, no acervo; iq, kw e cn já estavam. Cada uma é a única liga do seu
  país no site.
- **Cadastros novos, contados pelo banco: 345** (ids 12693 a 13037): CHN 133, IRQ 80, VIE 60, CAM 53 e KUW 19.
  - Nenhum repete um cadastro que já existia: comparado pelo nome normalizado, no país.
  - Só a China tinha cadastros antes: os 4 times-satélite chineses da liga de Singapura (Beijing Guoan Talent e
    outros). São outros clubes, diferentes do Beijing Guoan e dos outros da chn-1.
  - As 5 ligas só têm clubes do próprio país.
- chn-1:
  - rebaixados de 1963 (14), 1977 (24) e 1984 (3);
  - Wuhan Optics Valley em 1973 e Tianjin Jinmen Tiger em 1977;
  - 4 edições sem campeão (1966, 1976, 1983 e 2003), como as outras (D-31).
- Clubes com escudo: chn-1 47/130, irq-1 31/79, vie-1 30/60, cam-1 28/53 e kuw-1 15/19.

**Recarregadas:** qat-1 8b67f159c, ksa-1 7130102d8, uae-1 9f1d55125, irn-1 25eecb3d8, tha-1 df4383a96, mas-1
54add6fab, uzb-1 04285b903, kor-1 579d7606b e aus-1 2e90693bb.
- **3º que mudaram no ar** (os da lista):
  - ksa-1: 1981/82 Al-Hilal, 1994/95 Al-Riyadh, 1997/98 Al-Ahli de Jeddah, 2002/03 Al-Qadsiah de Khobar e 2003/04 Al-Ahli
    de Jeddah;
  - irn-1: 1989/90 Malavan e 1992/93 Tractor.
  - Nenhum campeão, vice ou rebaixado mudou.
- **Além disso:**
  - posições: irn-1 1970/71, 1971/72 e 1994/95 (além de 1989/90 e 1992/93); uae-1 1996/97, pela tabela da 2ª fase;
  - edições com jogos mudados: ksa-1 5, irn-1 2, mas-1 2, qat-1 1 e tha-1 1;
  - artilheiros em irn-1, ksa-1, mas-1, qat-1, uae-1 e uzb-1.
- aus-1 e kor-1 saíram iguais no painel. A jpn-1 não foi recarregada.

**Fora:** idn-1 (RC5-596), as 26 novas da Ásia, todo o Brasil, ncl-2 e a Europa nova.

**Teste:** testar_telas com 646 telas, 0 erro (todas as abas das 7 que mudaram e das 5 novas, e duas telas de cada uma
das outras 209).

## Agente 1 (02/01/2027): RC5-616, RC5-617 e nome de grupo com escudo (16º recado da revisão)

Nenhuma recarga; só o gerador, o baixar_escudos e os dados que eles mudam.

- **Nome de grupo ou de jogador com escudo:**
  - O mapa de escudos e cores (ESC/COR) de cada competição pegava todo texto entre aspas igual ao nome de um clube.
  - Agora pega só os que estão em lugar de clube (`clubes_dos_dados`): participantes, tabelas, jogos (também
    desempates e sem placar), artilheiros, pódio, acesso e rebaixados.
  - Saem, por exemplo: "Sur" (chi-copa, per-1), "Peres" (sgp-1, bra-sp-1), "Santos" (vie-1 e vários estaduais),
    "Everton", "Santa Cruz", "Central", "Córdoba". São nomes de grupo, cidade, estado ou jogador.
  - Nenhum clube que aparece na competição perdeu escudo ou cor: por construção, o nome que sai não está em lugar de
    clube naquela competição.
- **RC5-616:**
  - Na nota "Sem campeão", o pedaço "sem campeão: ..." do meio da observação sai quando o motivo (até o primeiro
    parêntese ou dois-pontos) já foi dito antes. Quando o motivo é novo, fica sem o "sem campeão:".
  - 57 notas mudam em 6 competições: nzl-2 48, chn-1 4, irq-1 2, jor-1 1, oma-1 1 e vie-1 1. Ex.: chn-1 1966 fica só
    "Sem campeão: campeonato parado na primeira fase pela Revolução Cultural: a classificação é a tabela no momento da
    suspensão."
  - **Fica uma repetição parecida na chn-1 1983:** "sem campeão nacional (Jogos Nacionais): grupo norte (Tianjin) e
    grupo sul (Guangdong)..." e "sem campeão nacional por causa dos Jogos Nacionais: Tianjin venceu o grupo norte e
    Guangdong o grupo sul...". O texto é diferente, e a regra não tira: é do pacote.
- **RC5-617:** em ERRADOS, com os arquivos apagados de data/escudos e do painel:
  - Harimau Muda B (estava o do Harimau Muda A);
  - Ninh Bình, o clube de 2025 (estava o do Vissai Ninh Bình, que fica);
  - Wat Phnom (estava o do Chhlam Samuth);
  - Navibank Sài Gòn (estava o do Quân Khu 4).
- **Dois detalhes do recado do 15º:** anotados. O Singapore FA (8832, sgp-1 1995) também casou com a mas-1. chi-copa e
  per-1 mudaram no 04a6f8bf9 pelo escudo e pela cor do "Sur"; esse caso é o primeiro item acima.
- **Teste:** testar_telas com 595 telas, 0 erro (todas as abas das 9 com nota ou escudo mudados e duas telas de cada
  uma das outras 212).

## Agente 1 (02/01/2027): América do Sul pelo bcba5894 e 20 novas da Ásia (17º e 18º recados da revisão)

Cada pacote no commit pedido, o mesmo do main. Todas "-> OK".

**1. América do Sul, recarregadas pelo bcba5894:** arg-2, bol-2, chi-1, chi-2, per-1, per-3 e uru-1.
- Nenhum campeão, vice, 3º ou rebaixado mudou.
- Mudou no ar:
  - posições: arg-2 1941, 1955, 1960 e 1962; chi-1 1964; chi-2 1960 e 1967; uru-1 1965;
  - números da classificação (J, V, E, D, gols, ajuste), sem mudar a ordem: per-1 1931, 1933 e 1934; bol-2 2023;
  - jogos: arg-2 4 edições, chi-1 4 (as datas novas de 1967, 1969 e 1970), chi-2 2, per-3 2 e uru-1 1;
  - per-3 2025 e 2026: a ordem das fases.

**2. Ásia, SUBIRAM (20):** hkg-1 bcec07cb, lib-1 90bd6377, ind-1 c542cfbd, tjk-1 c044c2dc, phi-1 2a055650, tpe-1
b62d87ac, syr-1 178c5f25, mya-1 c7316093, prk-1 33bc7e5a, ple-1 82833e40, bru-1 a175f61b, lao-1 f33b456d, mac-1
57000bc0, afg-1 a93e93f2, nep-1 66b2d781, tls-1 ada501ca, yem-1 30aa9a8a, pak-1 b26ceb0e, gum-1 b2778463 e nmi-1
0b347abd.
- **241 competições no site** (221 + 20).
- Nível 1. Cada uma é a única liga do seu país no site.
- Bandeiras: 18 novas do flagcdn (hk, lb, in, tj, ph, sy, mm, ps, bn, la, mo, af, np, tl, ye, pk, gu, mp); kp já
  estava. **Taipé Chinesa fica sem bandeira**: no futebol ela usa a bandeira olímpica, e o flagcdn só tem a nacional.
- **Cadastros novos, contados pelo banco: 932** (ids 13038 a 13969): HKG 114, PAK 67, GUM 59, TJK 57, IND 56, LAO 56,
  YEM 51, AFG 48, MYA 45, MAC 44, LBN 43, BRU 42, TPE 37, SYR 36, NMI 35, PLE 34, NEP 34, PRK 23, PHI 21 e TLS 16, mais
  8 da China e 6 de Bangladesh.
  - Nenhum tem o nome de um cadastro que já existia (nome normalizado, em todos os países).
  - Brunei já tinha o DPMM (8796), que a bru-1 reaproveitou. O DPMM II é o time B, outro clube. O Brunei FA (8795) só
    joga a mas-1.
  - Os 8 chineses são times da liga de Hong Kong (Lanwa, R&F (Hong Kong), Sunray Cave, Xiangxue...), diferentes dos da
    chn-1: o R&F (Hong Kong) não é o Guangzhou City.
  - Os 6 de Bangladesh são da pak-1 na época do Paquistão Oriental (East Pakistan, Dacca Division...). A ban-1 não está
    no banco. **Quando ela entrar, conferir se casam.**
- Clubes com escudo: phi-1 20/21, tls-1 16/16, mac-1 31/44, hkg-1 28/122, ind-1 28/56, pak-1 17/73; nmi-1 e prk-1
  nenhum.
- **Jogos "awd" sem placar:** 9 (ind-1 1, tjk-1 3, mac-1 3, pak-1 1, gum-1 1). O painel mostra "W.O." sem destacar
  vencedor, com a dica "derrota dada aos dois...". Não quebra nada, mas "W.O." não é o termo exato. Quando a coleta
  trocar por vit_m ou vit_v, o painel mostra o vencedor.

**Fora:** kgz-1, ban-1, mng-1, bhu-1, mdv-1, sri-1, idn-1, todo o Brasil, ncl-2 e a Europa nova.

**Teste:** testar_telas com 941 telas, 0 erro (todas as abas das 7 recarregadas e das 20 novas, e duas telas de cada uma
das outras 214).

## Agente 1 (02/01/2027): arg-1, arg-2, chi-1 e chi-2 pelo ec0e20ca (19º recado da revisão)

- **Recarregadas pelo ec0e20ca** (o mesmo commit do main): arg-1, arg-2, chi-1 e chi-2. Todas "-> OK", nenhum clube
  novo.
- Nenhum campeão, vice ou 3º mudou.
- **Mudou no ar** (conferido no banco contra a cópia de antes da carga):
  - **arg-1 1930:**
    - o jogo Argentino del Sud × Sportivo Buenos Aires de 24/08 passa de 0-0 a W.O.;
    - as posições mudam;
    - entram os rebaixados Honor y Patria e Argentino del Sud.
  - **arg-2 1965:** posições.
  - **chi-1:** de 22.586 para 22.587 jogos; 247 jogos mudados (1967: 52, 1969: 109, 1970: 86).
    - São os 244 com mando e gols trocados;
    - a final de 27/01/1971, Colo Colo 2-1 Unión Española, que entra;
    - o Temuco 2-3 Everton;
    - o jogo de 1969 que fica sem data.
  - **chi-2 1967:** o jogo do Colchagua (1-1) passa a ser contra o Deportes Concepción, não o Deportes Antofagasta.
- **Teste:** testar_telas com 558 telas, 0 erro (todas as abas das 4, mais as de arg-1 1930 e chi-1 1970, e duas telas
  de cada uma das outras 237).

## Agente 1 (02/01/2027): 20º recado da revisão (RC5-616, 625, 626, 627, 629 e chi-1 pelo 2564bd5c)

- **chi-1 pelo 2564bd5c** (o mesmo commit do main): "-> OK". Mudaram só os 3 jogos da lista, conferidos no banco:
  - 1970: Unión La Calera 1-2 Audax Italiano e Audax Italiano 0-2 Deportes Concepción (o mando da RSSSF);
  - 1967: Deportes Temuco 2-4 Unión Española, no Estadio Municipal de Temuco.
- **RC5-616:** do pedaço "sem campeão: ..." repetido, a citação da fonte fica. Ela vai para o pedaço em que o motivo
  foi dito, e só se ainda não está na nota.
  - chn-1 1966: "...no momento da suspensão (RSSSF: "not completed"; ...)";
  - chn-1 1976: "...sem classificação (RSSSF: "not finished"; só a primeira fase)";
  - jor-1 1998: fica como estava, porque a citação já estava no começo;
  - vie-1 2021: as duas citações da RSSSF juntas, no pedaço do motivo.
  - A chn-1 1983 fica (texto do pacote).
- **RC5-625:** o prefixo aceita um parêntese antes dos dois-pontos. tah-2 2003/04, 2004/05 e 2011/12 sem o
  "Sem campeão: sem campeão:".
- **RC5-626:**
  - A `sem_ids` tira só a oração (entre vírgulas) que cita o id, e não o pedaço inteiro. nep-1 1974 volta a ter "O
    campeão é o New Road Team, como a lista da RSSSF (2031 BS)".
  - Toda nota começa em maiúscula.
  - A mesma regra devolve frases que tinham sumido em bra-pi-1 1918 e 1925 ("o Futebol Nacional tem 6 jogos..."),
    ecu-3 1971, 1972 e 1974 ("sem contar título") e syr-1 2010 ("(último jogo em 20/03/2011)").
- **RC5-627:** procurei no painel todos os escudos que são o mesmo arquivo para clubes diferentes: 32 grupos.
  - Nos da lista da revisão (Ásia), fica só o clube cujo nome bate com o nome do arquivo do ogol. Os outros vão para
    ERRADOS, com o arquivo apagado:
    - ficam Strykers FC, Metro Gallery, Istaravshan e Luang Prabang United;
    - saem Strykers B, Fourway Rangers, Daleron-Uroteppa, Istaravshan (2017) e Luang Prabang FC;
    - saem os dois de cada par sem nome que bata: Hong Kong Sapling e Dreams (Hong Kong), Savan United e TIP Savan,
      Vientiane FT e Vientiane United, De Maiwand Atalan e Maiwand de Helmand, Hoi Fan e Ka I.
    - São 15.
  - Os outros 23 grupos são a mesma linhagem em cadastros de épocas diferentes (Groningen e GVAV, Roda JC e Rapid JC
    Heerlen, os três Sangmu, Troyes, Montpellier, Oostende, Istra, Varaždin, Vukovar, Radenthein, WaiBOP e Waikato...)
    ou times B e reservas com o escudo do principal (Auckland FC Reserves, Wellington Phoenix Reserves, FC Marigot B).
    Ficaram; **digam se algum deve sair**. Pomorac e Primorac Stobreč é o RC5-375, da coleta Europa.
- **RC5-629:** o jogo "awd" sem placar cuja observação diz que a derrota foi dos dois ("derrota dada aos dois",
  "awarded ... against both") passa ao código "dd", e a tela mostra "derrota dos dois", sem destacar vencedor.
  - São 100 jogos nas competições do site, entre eles os 5 da lista (ind-1 1, tjk-1 3, gum-1 1).
  - O "awd" com vencedor continua "W.O."; são 1.157 no banco, quase todos do Brasil.
- **Teste:** testar_telas com 1.247 telas, 0 erro (todas as abas das 45 que mudaram e duas telas de cada uma das outras
  196).

## Agente 1 (02/01/2027): Brasil pelo 518a58421 (21º recado da revisão)

- **Recarregadas pelo 518a58421** (o mesmo commit do main): bra-ac-1, al-1, am-1, ap-1, ba-1, ce-1, df-1, es-1, go-1,
  ma-1, mg-1, ms-1, mt-1, pa-1, pb-1, pe-1, pr-1, rj-1, rn-1, ro-1, rr-1, rs-1, sc-1, sp-1, to-1, bra-sp-2,
  bra-serie-d e bra-copa-do-brasil (28). Todas "-> OK".
- **Cadastros, contados pelo banco:** nenhum novo, nenhum apagado, nenhum renomeado. As renomeações já estavam no ar.
- **Nenhum campeão nem vice mudou.**
- **3º que mudaram no ar: 46**, nas ligas recarregadas: MG 6, PA 6, RN 5, SC 5, CE 4, BA 3, MA 3, PE 3, MT 2, PB 2, RS 2,
  AL 1, AM 1, GO 1, RJ 1 e RO 1. A revisão falou em "cerca de 55 contra o site".
- **Rebaixados** (entram / saem da lista):
  - MG 1987: + Atlético Três Corações, − Atlético-MG (o vice);
  - RS 1997: + Grêmio Santanense, − Grêmio (o vice);
  - RJ 2018: + Bonsucesso e America-RJ;
  - SC 2015: + Marcílio Dias e Guarani-SC; SC 2016: + Guarani-SC;
  - MS 2003: + Paranaibense; BA 2022: + Vitória da Conquista; RN 2026: + Potyguar Seridoense.
- **Jogos**, conferidos no banco pelo clube, pela data e pelo placar contra a cópia de antes da carga:
  - número de jogos: PR +1, RJ +1 (o saldo), CE +1, RO +1, MG −3, RN −2, MA −1 e BA +3;
  - **três diferenças com o recado:**
    - RN −2, não −1: em 1943 vários jogos viram "awd" sem placar, e dois saem;
    - MA −1: sai o Chapadinha 1-1 Imperatriz de 28/09/2008;
    - BA +3: entram 3 "awd" (1953 Ypiranga-BA × Guarany-BA; 1960 Bahia × Fluminense-BA e Botafogo-BA × Fluminense-BA),
      e jogos de 1997 e 1999 mudam de data (Juazeiro × Bahia de 28/05 para 29/05/1997...).
  - Ligas com algum jogo mudado (placar, data ou clube): RN 37, AM 14, RS 12, BA 9, RJ 3, SC 3, CE 2, MG 2, RO 2, PA 1 e
    PR 1.
- Nada do painel usa o `partida_id` do pacote.
- **Esperam, como estão:** bra-serie-c e bra-pi-1 (RC5-570) e bra-se-1 (D-322). A bra-pi-1 mudou no painel só pela
  nota do 20º recado (RC5-626).
- **Teste:** testar_telas com 881 telas, 0 erro (todas as abas das 23 do Brasil que mudaram, mais MG 1987 e RN 1943, e
  duas telas de cada uma das outras).

## Agente 1 (02/01/2027): 22º (Ásia), 23º (CONCACAF) e 24º recados da revisão

**1. Ásia (22º)**, cada liga pelo commit do pacote (o mesmo do main, menos a kuw-1: carregada pelo 44aae9308, não pelo
246ac1a6 do main). Todas "-> OK".
- **SUBIRAM (7):** idn-1 e8874797, kgz-1 806ffd5f, ban-1 b7e5bbae, mng-1 1fd86ade, bhu-1 f4497fbf, mdv-1 cceae99c e
  sri-1 591b94de. **248 competições no site** (241 + 7).
  - Nível 1. Bandeiras do flagcdn: kg, bd, mn, bt, mv e lk; id já estava.
  - Clubes com escudo: bhu-1 30/50, idn-1 40/101, ban-1 24/55, kgz-1 24/72, sri-1 24/50, mng-1 23/57, mdv-1 20/38.
  - Vices das novas: mdv-1 2018 Maziya e sri-1 1997 Renown SC (Colombo).
- **RECARREGADAS (38):** irq-1, jor-1, sgp-1, cam-1, oma-1, bhr-1, tkm-1, kuw-1, qat-1, ksa-1, uae-1, irn-1, tha-1,
  mas-1, uzb-1, kor-1, aus-1, chn-1, jpn-1, hkg-1, lib-1, ind-1, tjk-1, phi-1, tpe-1, syr-1, mya-1, prk-1, ple-1,
  bru-1, lao-1, mac-1, afg-1, nep-1, tls-1, yem-1, pak-1 e gum-1. A vie-1 espera.
- **Cadastros, contados pelo banco: 427 novos** (ids 13970 a 14396): IDN 101, KGZ 72, MNG 57, BAN 55, BHU 50, SRI 50,
  MDV 38, PRK 3 e PAK 1.
  - Nenhum tem o nome de um cadastro que já existia.
  - **Saiu 1:** o Olympic Beirut (13188), juntado ao Tripoli SC pela D-318.
  - **Os 6 de Bangladesh da pak-1 não casam com a ban-1**, e está certo: são seleções regionais da época do Paquistão
    Oriental (Chittagong Division, Dacca Division, Khulna Division, Rajshahi Division, East Pakistan e East Pakistan
    B), não clubes. A ban-1 não reaproveita nenhum cadastro antigo.
- **No ar:**
  - lib-1 2002: o campeão muda só de nome (Olympic Beirut → Tripoli SC, o mesmo clube, D-318); o mesmo no 3º de 2003.
  - uae-1 2003/04: vice Shabab Al-Ahli e 3º Al-Shabab de Dubai (D-309); pak-1 1957: 3º Balochistan.
  - Rebaixados mudaram em: ksa-1 9 edições, prk-1 8, chn-1 7, irn-1 7, uae-1 6, uzb-1 6, mac-1 5, lao-1 3, mya-1 3,
    syr-1 3, aus-1, hkg-1, lib-1, oma-1, pak-1, tha-1, tjk-1 e yem-1 2 cada, afg-1, kor-1 e mas-1 1 cada.
  - Edições com jogos mudados: irq-1 7, pak-1 8, lao-1 6, gum-1 5, mac-1 5, tjk-1 4, ple-1 3 e outras com 1 ou 2.
  - Notas: gum-1 5, lao-1 1 e prk-1 1.

**2. CONCACAF (23º)**, pelo 430c1fe4 (o commit do pacote no main nas 33): aia-1, aru-1, atg-1, bah-1, ber-1, blz-1,
bon-1, brb-1, cay-1, cub-1, cuw-1, dma-1, dom-1, grn-1, gua-1, guf-1, guy-1, jam-1, lca-1, mtq-1, pur-1, skn-1, slv-1,
smn-1, sur-1, sxm-1, tri-1, vgb-1, vin-1, glp-1, mex-1, usa-1 e hon-1. Todas "-> OK", nenhum cadastro novo.
- **Nenhum campeão nem vice mudou.**
- **3º que mudaram (17):**
  - mex-1 8: 1995 Veracruz, 1996 Puebla, 1997 Necaxa, 1998 Atlas, 1999 Cruz Azul, 2003 Atlante, 2020 Cruz Azul e
    2023 Pumas;
  - gua-1 5: 2010 Comunicaciones, 2015 Xelajú MC, 2017 Petapa e 2019 (duas edições) Cobán Imperial;
  - hon-1 2: 2017 Marathón e 2021 Vida;
  - jam-1 2017: Arnett Gardens;
  - usa-1 2020: Minnesota United.
- **Edições com jogos mudados** (datas da D-246 e os vit_m/vit_v da RC5-231): cay-1 19, mex-1 17, sur-1 13, dma-1 9,
  usa-1 9, gua-1 8, atg-1, glp-1 e jam-1 7 cada, cub-1 6, aru-1, bon-1 e mtq-1 5 cada, e outras com 1 a 4.
- **Esperam:** crc-1, hai-1, nca-1, pan-1 e tca-1.

**3. Consertos (24º):**
- **RC5-724:** a regra da "derrota dos dois" só aceita o "both" perto de derrota, W.O. ou punição ("awarded ... both",
  "both ... lost", "loss against them", "W.O. per both"). O bra-pb-1 1960 Botafogo-PB × Paulistano-PB volta a "W.O.".
  Nas competições do site: 103 "derrota dos dois".
- **RC5-727:** a citação da fonte do pedaço repetido só entra se o pedaço do motivo ainda não cita uma. vie-1 2021
  fica com uma citação da RSSSF, sem repetir "a pandemia de covid-19".
- **RC5-725:**
  - o escudo sem nome no arquivo passa do Istaravshan para o Istaravshan (2017);
  - o do Dreams (Hong Kong) volta (o do arquivo "king_fung", tirado do histórico);
  - o do Luang Prabang United fica como está: o ogol usa o mesmo nome para o Luang Prabang FC de 2023-2025, e o
    arquivo tem o "united" no nome. **Digam se deve sair.**
- **RC5-726 e D-330:** em ERRADOS, com o arquivo apagado:
  - Auckland FC Reserves, Wellington Phoenix Reserves e FC Marigot B;
  - Radenthein/Villacher SV;
  - Istra, Varaždin (o antigo), Vukovar '91 e Troyes-Savinienne;
  - Primorac Stobreč;
  - e pela D-330: SO Montpellier, Alkmaar '54 e Rapid JC Heerlen.
  - Ficam os 11 da lista (o mesmo clube com outro nome).
- **Dois detalhes do 21º:** anotados. O RN −2 é −1 de 1986, −3 de 2006, +1 de 1943 e +1 de 1972; a syr-1 2010 não tinha
  mudado no .js. Eram 101 "dd".
- **Teste (22º a 24º):** testar_telas com 1.941 telas, 0 erro (todas as abas das 78 recarregadas e das 7 novas, e duas
  telas de cada uma das outras 163).

## Agente 1 (02/01/2027): Brasil pelo dfaa0825b (25º recado da revisão)

- **Recarregadas pelo dfaa0825b** (o mesmo commit do main): bra-ac-1, al-1, am-1, ap-1, ba-1, ce-1, df-1, es-1, go-1,
  ma-1, mg-1, ms-1, mt-1, pa-1, pb-1, pe-1, rj-1, rn-1, ro-1, sc-1, sp-1, to-1, bra-sp-2, bra-serie-d,
  bra-copa-do-brasil, bra-serie-c, bra-pi-1 e bra-se-1 (28). Todas "-> OK".
- **Cadastros, contados pelo banco:** nenhum novo, nenhum apagado, nenhum renomeado.
- **Nenhum campeão nem rebaixado mudou.**
- **Vice:** SE 1999 Lagartense (D-265).
- **3º:** AL 2002 Murici, PI 1961 Comercial-PI; SE 1953 Sergipe, 1974 Itabaiana, 1999 Coritiba-SE, 2006 Sergipe,
  2012 São Domingos-SE, 2013 Confiança e 2014 Sergipe.
- **Jogos**, conferidos no banco pelo clube, pela data e pelo placar contra a cópia de antes da carga:
  - saem os anulados: RJ −11, PI 1963 −3;
  - RJ 1924 LMDT: 3 jogos como vitória fora de campo;
  - MA 2021: a data do IAPE × Moto Club;
  - SE 2006: +40 jogos, com a classificação por rodada; SE 1999 e 2008: 3 jogos mudados.
- **Gols:**
  - AM 2022: +218;
  - Série C: 27 gols passam a gol contra (os "[og]");
  - CE +5, MG +3 e SE +113.
  - Os gols "que voltam" na Série C (14 jogos) e no PI 2004 nunca saíram do site: a comparação de vocês é contra o
    518a58421, e essas duas não foram carregadas por ele. No banco, o número de gols da Série C e do PI 2004 fica igual.
- **Esperam:** bra-pr-1 (RC5-729), bra-rr-1 (RC5-734) e bra-rs-1 (RC5-735 e 736).
- **Teste:** testar_telas com 789 telas, 0 erro (todas as abas das 17 do Brasil que mudaram, mais SE 2006, e duas
  telas de cada uma das outras).
