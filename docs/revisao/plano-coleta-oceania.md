# Plano de correção — coleta Oceania

> **Reconferência de 10/12/2026:** este plano foi reconferido no pacote. O que falta, em ordem (regressões e
> código comum antes de voltar a coletar), está em `docs/revisao/recado-rc5-2026-12-10.md`, seção "Agente Oceania".
> Achados novos: RC5-xxx (e PAR2/HUN1 nas coletas América do Sul e Europa). A nota de cada id está no fim de
> `o_que_a_fonte_diz` do `achados.csv` ("RECONF 10/12: ..."). Ids que esta lista dá como abertos podem já estar
> corrigidos: vale a coluna `situacao` do `achados.csv`.

Para: agente de coleta Oceania (OFC). Revisão de 03/12/2026 (4ª rodada, grupo OCE).
Competições: Nova Zelândia (`nzl-1`), Taiti (`tah-1`), Nova Caledônia (`ncl-1`), Fiji (`fij-1`), Papua-Nova Guiné
(`png-1`), Ilhas Salomão (`sol-1`), Vanuatu (`van-1`), Ilhas Cook (`cok-1`) e Samoa (`sam-1`).


## Numeração das decisões

Este plano cita as decisões pelo id provisório do revisor. A numeração final (respostas do Guilherme) está em
`docs/revisao/decisoes-guilherme.md`:

| Id do revisor | Decisão |
|---|---|
| OCE-D1 | D-66 |
| OCE-D2 | D-66 |
| OCE-D3 | D-66 |
| OCE-D6 | D-32 |
| PNG1-002 | D-66 |

## Como usar

1. Só comece quando o Guilherme mandar corrigir. A exceção é "ANTES DA PRÓXIMA COLETA": faça antes da `asa-1`.
2. Corrija na ordem: "ANTES DA PRÓXIMA COLETA", "ERRADO NO AR", depois cada competição de cima para baixo.
3. Cada linha é um resumo. A correção completa de cada id (valor certo, fonte, lugar no código) está no
   `docs/revisao/achados.csv`, coluna `o_que_a_fonte_diz`, depois de "SUGESTÃO:".
4. "espera decisão OCE-Dx": o Guilherme ainda não respondeu. As decisões novas (D-26 em diante) estão sendo montadas em
   `docs/revisao/decisoes-guilherme.md`; o texto de cada uma está em `revisao/rodada4/decisoes_OCE.md`.
5. Identifique jogos por competição + data + clubes, nunca pelo `partida_id`.
6. Depois de cada liga: `python coleta/<slug>/importar.py`, `python coleta/comum-oceania/testar_carga.py <slug> <scratch>`,
   `python coleta/comum-oceania/documentar.py`.
7. No fim: escreva os ids corrigidos em `docs/coleta/pedidos-oceania.md` e rode as varreduras
   `python -I revisao/tela/varredura.py` e `python -I revisao/tela/datas_repetidas.py` (copie e troque a lista de
   competições). O agente 1 recarrega o banco e publica.

## ANTES DA PRÓXIMA COLETA (`asa-1`)

- **Leitor comum, data com "?"** — `coleta/comum-oceania/rsssf_oce.py`, `_linha_de_data()`: aceitar "[May 18?]" (data
  com observação "data aproximada (RSSSF)"). Hoje o jogo seguinte herda a data do anterior. Reimportar as 9 ligas e
  comparar os totais (plano de coleta 2.3). Resolve: FIJ1-002.
- **Ano da data pela janela da temporada** — o mesmo `ano < ano_fim + 1` que trocou o ano de 2.000 jogos na CONCACAF
  (JAM1-006) está no `rsssf_oce.py`. Conferir: nenhum jogo fora de `ano_inicio..ano_fim`. Aviso da revisão (sem id aqui).
- **Clube excluído com jogos que valeram** — entra no fim da tabela com observação, não some (`explicacoes.py` /
  `ler.py` de cada liga). Resolve: SAM1-001.

## ERRADO NO AR (altos já visíveis no site)

- NCL1-001 (alta, `ncl-1`): 1998, a "Final" mostra a volta da semifinal (Baco 1-0 Traput); falta a final AS Poum 4-2
  JS Traput.

## Nova Caledônia (`ncl-1`) — 2 ids

### `coleta/ncl-1/ler.py` (`linhas()`) e `edicoes.py`
- NCL1-001 (alta): 1998, semifinais e final no lugar certo; 3º/4º Baco e Wé-Luécilla.

### `coleta/ncl-1/explicacoes.py` (CORRIGE)
- NCL1-002 (média): 2001, volta da semifinal abandonada como "n/p" e replay em 2001-11-03.

## Samoa (`sam-1`) — 2 ids

### `coleta/sam-1/explicacoes.py` (CONSERTA_TEXTO) e `ler.py`
- SAM1-001 (média): excluídos no fim da tabela com observação (2009/10, 2018, 2024).

### `coleta/sam-1/importar.py`
- SAM1-002 (média, espera decisão OCE-D6): 2024, tabela somada (Vaipuna, Vaivase-Tai, Lupe).

## Papua-Nova Guiné (`png-1`) — 3 ids

### `coleta/png-1/explicacoes.py` (CORRIGE)
- PNG1-001 (média): 2014, replay Admiralty Palaiau 1-2 Lae FC e a tabela da fase regular.

### `coleta/png-1/clubes_png.py`
- PNG1-002 (média, espera decisão OCE-D1): "Lae FC" de 2014 = Lae City?
- PNG1-003 (baixa, espera decisão OCE-D3): Admiralty Palaiau x Admiralty Island.

## Fiji (`fij-1`) — 2 ids

### `coleta/comum-oceania/rsssf_oce.py`
- FIJ1-002 (média): data com "?" (ver "ANTES DA PRÓXIMA COLETA"; vale para 7 ligas).

### `coleta/fij-1/explicacoes.py`
- FIJ1-001 (média): 2004, tirar os 2 jogos repetidos (linhas fiji04:249 e :250).

## Nova Zelândia (`nzl-1`) — 4 ids

### `coleta/nzl-1/clubes_nzl.py`
- NZL1-001 (média, espera decisão OCE-D2): Tauranga City United = Tauranga City.
- NZL1-002 (média, espera decisão OCE-D2): Takapuna City = Takapuna.

### `coleta/nzl-1/ler.py` (`_wiki_regional()`)
- NZL1-003 (baixa): 2025, data do ogol nos 132 jogos da Northern League (par e placar únicos).

### `coleta/nzl-1/explicacoes.py` (CORRIGE)
- NZL1-004 (baixa): finais sem data (7 edições) e "após prorrogação" em 4 finais.

## Taiti (`tah-1`) — 1 id

### `coleta/tah-1/explicacoes.py` (CORRIGE)
- TAH1-001 (baixa): 1971, replay em 1971-07-03 ("3 ou 4/07"); gols do jogo anulado vazios.

## Causas comuns

- **Data que o leitor não entende** (data com "?"): FIJ1-002 é o principal; NZL1-004 e TAH1-001 são casos de data
  faltando ou herdada que saem à mão.
- **Jogo abandonado e replay**: NCL1-002 é o modelo ("n/p" + replay); PNG1-001 e TAH1-001 seguem o mesmo jeito.
- **Identidade de clube que só trocou de nome**: NZL1-001 e NZL1-002 (uma decisão, OCE-D2); PNG1-002 e PNG1-003 são casos
  à parte.
- **Escudos** (agente 1, fora deste plano): NZL1-005, SOL1-001, VAN1-001, SAM1-004.
- Já fechados como `nao-e-erro` (nada a fazer): NZL1-006, SAM1-003, SOL1-002.

## Fontes novas a usar

Detalhes em `docs/revisao/fontes.md` e em `revisao/rodada4/fontes_OCE.md`.
- Wikipédia fr (palmarès das ligas francófonas): Nova Caledônia 1998 e Taiti.
- Wikipédia en (artigos de temporada): replay de PNG 2014, finais da NZ.
- ogol (calendários já guardados em `data/coleta/<slug>/ogol/`): datas da NZ 2025, conferência de PNG.
- ultimatenzsoccer.com: finais e datas antigas da NZ.

Cobre 14 de 14 ids abertos de `coleta-oceania` no `achados.csv` (03/12/2026).
