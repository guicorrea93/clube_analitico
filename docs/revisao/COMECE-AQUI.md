# Revisão: comece aqui

Estado da revisão do Clube Analítico para a próxima sessão. Atualizado em 03/12/2026 (4ª rodada).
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
- Na 4ª rodada, subagentes que abrem sub-revisores próprios podem entregar antes de os filhos terminarem: confira com
  `ListAgents` antes de disparar outra cópia (aconteceu com o RC4).

## 4. Números do `achados.csv` (03/12/2026)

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
- **Não reabrir** decisão do Guilherme sem prova nova (as já tomadas estão no fim de `decisoes-guilherme.md`).

## 6. Fila

1. **Quando o Guilherme responder** a D-26 a D-66: registrar em "Respostas do Guilherme" e liberar os ids nos planos.
2. **Quando um agente corrigir:** reconferir pelos ids que ele citar (pacote, banco e site) com o roteiro
   `revisao/RC4/brief-reconf.md` e atualizar o `achados.csv` com `atualizar_achados.py` (arquivo `reconferencia_*`).
   Atenção especial aos consertos de código comum ("Antes da próxima coleta" em cada plano): conferir que as ligas
   reimportadas não pioraram.
3. **Competições novas:** `qat-1` e `civ-1` (estavam em coleta em 03/12) e as que vierem; leia o "Recado de fim de
   coleta" de cada uma nos arquivos de pedidos.
