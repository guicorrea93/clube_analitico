# Revisão: comece aqui

Estado da revisão do Clube Analítico para a próxima sessão. Atualizado em 10/12/2026 (5ª rodada).
Leia antes: `docs/COMECE-AQUI.md` (projeto) e `docs/agente-revisao-COMECE-AQUI.md` (o que conferir e como registrar).

## 1. O que já foi revisado

| Rodada | Data | O que | Prefixos dos ids |
|---|---|---|---|
| 1ª | 20/11 | Séries A, B, C, D, Copa do Brasil e clubes/escudos | SA, SB, SC, SD, CB, CL |
| 2ª | 21/11 | Reconferência do agente 1, varredura de tela, Paulista, Argentino, Uruguaio, Espanhol, Inglês | RV, TL, SP, AR, UY, ES, EN |
| 3ª | 22/11 | Reconferência dos corrigidos | RC |
| 3ª | 22/11 | Revisão profunda das novas: Italiano, Alemão, Francês, Português, Paulista A2, Chileno, Colombiano, Paraguaio, Peruano, Equatoriano | IT, DE, FR, PT, A2, CH, CO, PY, PE, EC |
| 3ª | 22/11 | Aprofundamento das já revisadas: Séries A e B; C, D e Copa; Paulista; Argentino e Uruguaio; Inglês e Espanhol | QA, QC, QS, QU, QE |
| 4ª | 03/12 | Reconferência dos 406 abertos e das decisões D-01 a D-25 | RC4 |
| 4ª | 03/12 | Transversais: clubes e países; site e painel nas 100 competições | CL4, PN4 |
| 4ª | 03/12 | As 80 competições novas: 13 estaduais, 14 da Europa, 13 da América do Sul (inclui 2ªs divisões e copas), 13 da CONCACAF, 5 da Ásia, 9 da Oceania, 13 da África | slug em maiúsculas sem hífen (BRARJ1, NED1, ARGCOPA, USA1...; no Pará e no MT: BRPA1, BRMT1, BRAM1, BRAL1) |
| 5ª | 10/12 | Reconferência no PACOTE das coletas que terminaram o plano de 03/12 (Brasil, América do Sul, Europa, Oceania, Ásia) + regressão contra o pacote de 03/12 (`fd10782e`) | RC5 (achados novos RC5-001 a 054) |
| 5ª (etapa 2) | 10/12 | Mesma reconferência para CONCACAF e África | RC5 (achados novos RC5-055 a 087) |
| 5ª (etapa 3) | 11/12 | Agente 1 (140 ids) e conferência do banco e do site: pacote x banco x painel, varreduras, telas dos altos | RC5 (achados novos RC5-088 a 106) |
| 6ª (reconf.) | 15/12 | Consertos do recado de 10/12: CONCACAF e Ásia (as outras quando pedirem) | RC6 (novos seguem RC5-107 a 120) |
| 6ª (reconf.) | 16/12 | África, Europa e América do Sul; 1ªs revisões da civ-1, cro-1 e dom-1 | RC6 (RC5-121 a 137); CIV1 a ZAM1 e mais CUB1, GUI1, PUR1, AUS1, VEN2, BOL2, LCA1, UZB1, ATG1, BOT1, VIN1, URU3, MTN1, SEN1, ARG3, CHN1 |
| 5ª | 10/12 | Revisão nova: 2ª divisão paraguaia e Húngaro | PAR2, HUN1 |

A 5ª rodada (10/12) reconferiu 445 ids de 5 coletas no pacote (o banco estava incompleto e o site antigo): 333
corrigidos, 102 abertos, 10 `nao-e-erro`, e 54 achados novos, muitos deles regressões das próprias correções. Ficaram para a
próxima etapa CONCACAF, África e o agente 1 (ainda corrigindo) e a conferência do banco e do site (depois da recarga).
Na etapa 2 (mesmo dia) CONCACAF e África: 184 ids, 151 corrigidos, 26 abertos, 7 `nao-e-erro`, 33 novos (RC5-055 a 087;
seção 8 do relatório). Na etapa 3 (11/12): banco = pacote e site = GitHub; dos 484 "falta recarga", 483 confirmados no
banco e no site; agente 1: 140 ids, 81 corrigidos, 59 abertos (escudos, na maioria); 19 novos (RC5-088 a 106), 6 deles no ar
no painel (seção 9 do relatório).
Relatório: `reconferencia-2026-12-10.md`; recado por agente: `recado-rc5-2026-12-10.md`.

A 4ª rodada (03/12) revisou as 100 competições do painel. Os planos agora são 8, um por agente dono, cada um com o
bloco "Antes da próxima coleta" (consertos de código comum que se repetiriam). Ficaram de fora `qat-1` e `civ-1`, que
estavam em coleta.

A 3ª rodada deixou a correção pronta: sugestão em cada achado, um plano por agente, as decisões num arquivo só e um
catálogo de fontes. Decisão do Guilherme (22/11): as coletas só coletam campeonatos novos; as correções começam quando
ele mandar.

## 2. Arquivos de `docs/revisao/`

| Arquivo | Para que serve |
|---|---|
| `achados.csv` | Todos os achados (formato no guia da revisão). Os abertos têm "SUGESTÃO:" em `o_que_a_fonte_diz`. |
| `decisoes-guilherme.md` | "ERRADO NO AR" (altos visíveis no site, 03/12), D-01 a D-25 (respondidas em 22/11) e D-26 a D-66 (novas, 03/12). |
| `plano-coleta-brasil.md` | Ids da coleta Brasil, em ordem, por arquivo do código. |
| `plano-coleta-europa.md` | Ids da coleta Europa. |
| `plano-coleta-sulamerica.md` | Ids da coleta América do Sul. |
| `plano-banco-painel.md` | Ids do agente 1 (banco, painel, escudos, Séries A e B). |
| `plano-coleta-concacaf.md`, `-asia.md`, `-oceania.md`, `-africa.md` | Ids das coletas novas (4ª rodada). |
| `reconferencia-2026-12-10.md`, `recado-rc5-2026-12-10.md` | 5ª rodada: reconferência no pacote e recado por agente (o que falta antes de voltar a coletar). |
| `par-2.md`, `hun-1.md` | Revisões novas da 5ª rodada. |
| `recado-final-2026-12-03.md` | Recado da 4ª rodada ao Guilherme, uma seção por agente, para colar na conversa de cada um. |
| `clubes-e-paises.md`, `painel-100-competicoes.md` | Revisões transversais da 4ª rodada (homônimos, cadastros, países, escudos; telas do site). |
| `avisos-do-painel.md` | Escrito pelo agente 1: clubes fora da tabela e pendências do painel (ponto de partida da 4ª rodada). |
| `fontes.md` | Catálogo das fontes testadas (44 + "a testar"), descartadas e bloqueadas. |
| `<slug>.md` | Relatório de cada competição (blocos A a F, amostras, provas). |
| `clubes-e-escudos.md` | Clubes e escudos das Séries A a D e Copa (1ª rodada). |
| `reconferencia-2026-11-21.md`, `-22.md`, `-2026-12-03.md` | Reconferências dos achados dados como corrigidos. |
| `pedidos-painel.md` | Recados da revisão ao agente 1 (e as decisões de 20/11). |

Fora daqui: `revisao/rodada3/` e `revisao/rodada4/` guardam as entregas brutas das rodadas (achados_, sugestoes_, plano_, fontes_ e
decisoes_ de cada revisor). Os recados às coletas ficam em `docs/coleta/pedidos.md`, `pedidos-europa.md` e
`pedidos-sulamerica.md`.

## 3. Ferramentas

- `revisao/ferramentas/briefing-subagentes.md`: briefing comum dos subagentes. Valem as seções "3ª rodada" e "4ª rodada"
  (por cima do resto). Troque `<scratchpad da sessão>` pelo scratchpad da sua sessão.
- `revisao/RC4/brief-reconf.md`: roteiro de reconferência por grupo (G1 a G5), bom para reconferir depois das correções.
- `revisao/ferramentas/tarefa-aprofundar.md`: tarefa para aprofundar uma competição já revisada.
- `revisao/ferramentas/atualizar_achados.py`: junta as entregas no `achados.csv`. Uso, na raiz do projeto:
  `python revisao/ferramentas/atualizar_achados.py <pasta> achados_XX.csv sugestoes_XX.csv reconferencia_XX.csv`.
  - `achados_*`: acrescenta os novos (ou atualiza o mesmo id);
  - `sugestoes_*` (id,sugestao): acrescenta "SUGESTÃO:" (ou "COMPLEMENTO (22/11):");
  - `reconferencia_*` (id,situacao_nova,nota): muda a situação.
- `revisao/tela/varredura.py`: o que salta aos olhos por edição (vice que não jogou a final, fases em inglês, clube
  contra ele mesmo, jogo repetido...). `revisao/tela/datas_repetidas.py`: clube com 2 jogos no mesmo dia. Copie para
  `revisao/<prefixo>/`, troque a lista de competições e rode com `python -I` na raiz.

- Decisões D-01 a D-25 respondidas pelo Guilherme em 22/11 (ver `decisoes-guilherme.md`, "Respostas do Guilherme").
  Em 04/12 o Guilherme aceitou as recomendações do agente 1 (D-31, D-35, D-36, D-37), da coleta Brasil (D-27, D-56,
  D-58, D-59), da coleta América do Sul (D-26, D-29 f, D-30, D-47 a D-52, D-54, D-55, D-57 a e c, D-65 d) e da coleta
  Europa (D-29 a, c, h, i, D-32 b, D-40, D-62, D-64; a D-29 a é a regra nova de identidade para todas). Em 09/12, as
  da coleta Ásia (D-29 b, D-53) da coleta CONCACAF (D-29 d e g, D-32 a, D-33, D-41 a D-43, D-65 a a c) da coleta
  África (D-28, D-29 e, D-44 a D-46, D-57 b, D-61, D-66 a a c) e da coleta Oceania (D-32 c, D-66 d a f). Abertas só
  D-34, D-38, D-39 (agente 1); D-60 e D-63 respondidas e feitas em 09/12 (coleta Brasil). A lista do que falta está no fim de "Respostas do Guilherme (09/12/2026)".
- Decisões novas de 10/12: D-67 a D-74 (estender a D-60 a RJ, RS, PR e MG; 2ª paraguaia; Húngaro), respondidas no mesmo dia: recomendação em todas. Em 10/12 o
  Guilherme confirmou D-60, D-63 e D-34 (recomendação) e mudou a D-66 f (Admiralty juntos).
- `revisao/RC5/brief-reconf5.md`: roteiro da reconferência NO PACOTE com regressão contra o pacote de uma data
  (`git show <commit>:data/coleta/<slug>/pacote/...`). `revisao/RC5/consolidar.py` (etapa 1) e `consolidar2.py` (etapa 2) e `consolidar3.py` (etapa 3; continuam a numeração): aplica `reconf_<G>.csv` (a nota vai
  para o fim de `o_que_a_fonte_diz`, "RECONF dd/mm: ...") e `novos_<G>.csv` (ids provisórios viram RC5-xxx).
- Na 4ª rodada, subagentes que abrem sub-revisores próprios podem entregar antes de os filhos terminarem: confira com
  `ListAgents` antes de disparar outra cópia (aconteceu com o RC4).

## 4. Números do `achados.csv` (30/12/2026)

- 4140 achados: 407 abertos (34 altos, 148 médios, 225 baixos), 3132 corrigidos, 589 `nao-e-erro`, 12 `sem-prova` (D-266).
- Abertos por quem corrige: coleta-europa 141, banco-painel 76, coleta-brasil 66, coleta-concacaf 48, coleta-asia 37, coleta-africa 20, coleta-sulamerica 18, inventario 1.
- "Corrigido" quer dizer certo no pacote; se a nota termina em "banco/site: falta recarga", o banco e o site ainda não têm.

Números de 03/12 (4ª rodada):

- 1.296 achados: 769 abertos, 416 corrigidos, 111 `nao-e-erro`. Os 8 planos cobrem os 769.
- Abertos por gravidade: 138 altos, 326 médios, 305 baixos. Altos no ar: 114 (lista em `decisoes-guilherme.md`).
- Abertos por quem corrige: coleta Brasil 158, banco e painel 140, coleta América do Sul 137, coleta CONCACAF 117,
  coleta Europa 111, coleta África 67, coleta Ásia 25, coleta Oceania 14.
- Reconferência dos 406 de 22/11: 261 corrigidos, 136 abertos, 9 `nao-e-erro`, mais 25 achados novos (RC4).

## 5. Regras aprendidas

- **Celular:** o Chrome sem janela não desce de 504 px. O corte que aparece em `--window-size=420` é do método. Para
  conferir 420 px de verdade, ponha o site num iframe de 420 px (reconferência de 21/11, SA-030, ES-020).
- **footballdatabase.eu:** limite de 50 páginas por dia por IP (os revisores dividem o IP) e página "Adblocker
  detected" depois de ~40 seguidas.
- **Bloqueiam (403):** worldfootball, weltfussball, livefutbol, fbref, kicker, fussballdaten, zerozero. Não tente contornar.
- **Fontes que copiam outras:** a Wikipédia pt cita o Bola n@ Área (Copa e Série C); muitas páginas da Wikipédia copiam a
  RSSSF. Bola + pt contra RSSSF + ogol é uma linhagem contra outra, não duas contra duas.
- **A tela só mostra parte do banco:** a marca "rebaixado" não aparece no painel (só "acesso" e "campeão"). Erro só de
  "rebaixado" está no banco, não na tela.
- **ogol:** grava o dia seguinte em jogo noturno; na Itália repete as datas da base (não serve para conferir data).
- **Jogos:** identifique por competição + data + clubes, nunca pelo `partida_id` (muda quando a coleta reimporta).
- **Wikipédia:** a API dá muito 429 quando há vários revisores; use o HTML ou espere 45 s.
- **Defeitos de código comum se repetem** em toda liga nova da mesma coleta: leitor de datas da RSSSF (ano, mês por
  extenso, "[May 18?]", data no título da fase), vice/classificação pela fase errada, "rebaixado = ausente no ano
  seguinte", tabela casada pela posição. Ao revisar uma liga nova, procure esses primeiro.
- **O site só mostra jogos com placar** (PN4-014): W.O. sem gols, não disputados e abandonados ficam fora da lista.
- **Futebol Nacional** (futebolnacional.com.br) tem todos os estaduais brasileiros; **transfermarkt** `gesamtspielplan`
  é a terceira fonte mais útil fora do Brasil (códigos em `fontes.md`).
- **Correção cria regressão:** na 5ª rodada, quase todo conserto de código comum piorou algo que estava certo (datas que
  passaram de ano, jogos de volta apagados como repetidos, vices trocados por regra nova). Sempre compare o pacote atual
  com o da rodada anterior, edição por edição, e exija explicação para cada mudança.
- **Não reabrir** decisão do Guilherme sem prova nova (as já tomadas estão no fim de `decisoes-guilherme.md`).

## 6. Fila

0. **Reconferência dos consertos (RC6, desde 15/12):** CONCACAF e Ásia feitas em 15/12; África, Europa e América do Sul
   em 16/12, com as 1ªs revisões da civ-1, cro-1 e dom-1 (recados em
   `recado-rc6-2026-12-15.md`; roteiro: `revisao/RC5/brief-reconf5.md` com regressão contra `773deb0b`; consolidação:
   `python -I revisao/RC6/consolidar.py <SCRATCH> <dd/mm> <grupos>`). Oceania e Brasil já commitaram parte dos consertos:
   reconferir quando pedirem. 1ª revisão feita (16/12): lby-1, tha-1, swe-1, mas-1, guy-1, cgo-1, zam-1, cub-1, gui-1, pur-1, aus-1, ven-2, bol-2,
   lca-1, uzb-1, atg-1, bot-1, vin-1, uru-3, mtn-1, sen-1, arg-3, chn-1. Sem revisão (não pedidas): rou-1, qat-1.
   Oceania completa revisada em 23/12 (22 competições novas e as 9 antigas; seção 12 do relatório;
   roteiro em revisao/RC6/brutos/brief-oce-23-12.md). Brasil revisado em 23/12 (1ª revisão dos 13 estaduais novos,
   inclusive o bra-rn-1, e reconferência dos já tratados; seção 13; roteiro em revisao/RC6/brutos/brief-bra-23-12.md).
   América do Sul revisada em 23/12 (1ª revisão de 27 competições novas, inclusive chi-2 e per-2, e reconferência das
   pendências; seção 14; roteiro em revisao/RC6/brutos/brief-sul-23-12.md). CONCACAF revisada em 24/12 (1ª revisão das
   21 ligas novas, inclusive nca-1, e reconferência de 56be6d25; seção 15; roteiro em revisao/RC6/brutos/brief-cc-24-12.md;
   cuidado: um revisor que lança subagentes e devolve cedo deixa os subagentes vivos: não relance sem ver ListAgents).
   Oceania: as 6 partes do parecer de 23/12 reconferidas em 24/12 (seção 16; 97 de 116 corrigidos); KIR1-001 corrigido
   (193a0a7b) e reconferido em 24/12: nenhum alto aberto na Oceania, tudo liberado para o site (adendo ao agente 1).
   Site conferido depois da carga da Oceania em 24/12 (seção 17: 131 = GitHub; 64 esperam recarga).
   4f43dbc1 do agente 1 conferido em 24/12 (seção 18; RC5-176 segue aberto e no ar).
   25/12: CONCACAF (182 ids), Oceania (25) e agente 1 (933b90a6) reconferidos (seção 19).
   25-26/12: Ásia, África, CONCACAF, Oceania e agente 1 reconferidos; 1ª revisão da Europa, lote 1 (as 9 da antiga URSS;
   lotes 2 a 4 esperam a coleta Europa dizer que os ajustes terminaram); seção 20. Ordem para receber recados: agente 1
   sempre; Europa e África; Ásia; Brasil; América do Sul; CONCACAF e Oceania. Liga em 1ª revisão fica congelada.
   26/12 (2): Brasil (173 ids; RC5-269 alto novo; recarga de 14 e subida de PI, AC, TO pelo dfd9b513) e Oceania
   6f89ec13 reconferidos; seção 21. 82cbcee8 do agente 1 conferido (seção 22).
   Ásia: ajustes de 25-26/12 nas 11 do site ou prontas reconferidos e 1ª revisão da qat-1 e da chn-1 1951-93 (seção 23;
   10 liberadas, chn-1 espera RC5-301 e D-249). Falta conferir: af0111b3c e 4bb9cb44b do Brasil.
   5a862453 do agente 1 conferido (seção 24; 178 no site; o Brasil subiu além do liberado, D-254: fica e a coleta
   conserta RC5-269 primeiro).
   29/12: Ásia (2º parecer) e Brasil (6121ddd97 e lotes 1-4) reconferidos (seção 25); 9 da Ásia e 27 do Brasil liberadas;
   chn-1, RN e RO esperam. 6691e064 e e01a5777 do agente 1 conferidos (seção 26); Oceania 16520fc9 reconferida (seção 27; 15 recarregam).
   América do Sul reconferida (seção 28; 30 sobem, 15 recarregam). a46affd3 do agente 1 conferido (seção 29); Oceania 7d95b2cf (seção 30). f38e8ff4, 18a5b1ea e 5dc177ad do agente 1 (seção 31). Brasil partes A, B, C reconferidas (seção 32; a ordem nova piorou: D-263). 30/12: Oceania 7eba611b (seção 33). 43d7be47 e 5044675b do agente 1 (seção 34). América do Sul 95cd0159 (seção 35; a chave da ordem larga demais, D-263). Oceania e3b124fb (seção 36) e a60abe8e (seção 37). abd276ea e 9f10f112 do agente 1 (seção 38). Brasil 2º parecer de 29/12 (seção 39; sem altos). Inventário (revisão a fundo) e Ásia lote 1 (seção 40). América do Sul d7c68337 (seção 41; 27 recarregam e a ven-3 sobe; D-291 a D-293). Agente 1 158884ad e Brasil 8e11eb4a8 (seção 42; RC5-517 a 521 altos, nenhuma recarga do Brasil; D-294 a D-296). Inventário e7eb66540 reconferido (seção 43; 39 abertos, 6 altos; D-297 a D-305; a Oceania pode começar o 1º lote). Oceania 11475f125 (seção 44; nzl-1 2021; Oceania sem abertos). Inventário cdedbc9c2 (seção 45; 12 abertos, 1 alto; prontos UEFA, CAF, AFC, CONCACAF, OFC e MUNDO; CONMEBOL depois do RC5-554). Agente 1 970b66785 e 8605fe60c e inventário 75a286c18 (seção 46; INVENTÁRIO PRONTO para a coleta, 7 abertos sem alto). Inventário 2cb4e9845 (seção 47). 02/01: inventário 664c4ccd9 (seção 48; INVR-012 feito, só INVU1-014); Brasil 596e7d9d7 reconferido (seção 49; RC5-570 a 588, 5 altos; D-306, D-307; nenhuma recarga); América do Sul 29166d9b6 reconferida (seção 50; sem alto; D-308; 14 recarregam); Ásia lote 1 e site reconferidos (seções 50 e 51; D-309 a D-314; sobem 10 e a chn-1, recarregam 9; idn-1 espera); agente 1 04a6f8bf9 e 6164b6fbf conferidos (seção 52; 221 no site); América do Sul bcba5894 reconferida (seção 53; 7 recarregam); 1ª revisão das 26 da Ásia feita (seção 54; 6 altos, 20 sobem; D-315 a D-320); América do Sul ec0e20ca e 5916145f conferidos (seções 55 e 56; 19 abertos, sem alto); agente 1 até o d312a28a conferido (seção 57; 241 no site); Brasil 518a58421 reconferido (seção 59; 1 alto; 28 recarregam; D-321, D-322); Ásia, as 47, reconferida (seção 60; NENHUM alto; 7 sobem, 38 recarregam; D-323 a D-325); CONCACAF 430c1fe4 reconferida (seção 61; 12 altos; 33 recarregam; D-326 a D-329); agente 1 19c20a34 conferido (seção 62; D-330); Brasil dfaa0825b reconferido (seção 63; 4 altos; 28 recarregam; D-331, D-332);  Falta: Brasil a8310fbb2 (RN, RO), Europa ex-URSS 4e9213e58, África
   b07617608, CONCACAF 430c1fe4, 
   30/12: D-266, fechado por falta de prova (situação "sem-prova"); Oceania sem abertos.
   Decisões até D-332, todas respondidas (D-228 e D-245: intervalo de datas; D-246: dia com "?"; D-247: D-02 por pontos por jogo).
   Primeira revisão: roteiro `revisao/rodada4/briefing-revisao-v4.md` (modelo `civ-1.md`); juntar com
   `python -I revisao/RC6/consolidar_novas.py <SCRATCH> <PREFIXO>`.
   **5ª rodada concluída em 11/12** (etapas 1 a 3; TUN1-002 fechado pela D-61 estrita). Próximo: reconferir cada agente
   (as 7 coletas e o agente 1) quando mandar os consertos do `recado-rc5-2026-12-10.md`: no pacote (roteiro
   `revisao/RC5/brief-reconf5.md`, regressão contra o pacote anterior) e, depois da recarga, no banco e no site (roteiro
   `revisao/RC5/brief-etapa3.md`; comparação em bloco `revisao/RC5/T1/pacote_banco_painel.py`).

1. **Quando o Guilherme responder** a D-26 a D-66: registrar em "Respostas do Guilherme" e liberar os ids nos planos.
2. **Quando um agente corrigir:** reconferir pelos ids que ele citar (pacote, banco e site) com o roteiro
   `revisao/RC4/brief-reconf.md` e atualizar o `achados.csv` com `atualizar_achados.py` (arquivo `reconferencia_*`).
   Atenção especial aos consertos de código comum ("Antes da próxima coleta" em cada plano): conferir que as ligas
   reimportadas não pioraram.
3. **Competições novas:** `qat-1` e `civ-1` (estavam em coleta em 03/12) e as que vierem; leia o "Recado de fim de
   coleta" de cada uma nos arquivos de pedidos.
