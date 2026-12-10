# Plano de correção — coleta Ásia

> **Reconferência de 10/12/2026:** este plano foi reconferido no pacote. O que falta, em ordem (regressões e
> código comum antes de voltar a coletar), está em `docs/revisao/recado-rc5-2026-12-10.md`, seção "Agente Ásia".
> Achados novos: RC5-xxx (e PAR2/HUN1 nas coletas América do Sul e Europa). A nota de cada id está no fim de
> `o_que_a_fonte_diz` do `achados.csv` ("RECONF 10/12: ..."). Ids que esta lista dá como abertos podem já estar
> corrigidos: vale a coluna `situacao` do `achados.csv`.

Para: agente de coleta Ásia (AFC). Revisão de 03/12/2026 (4ª rodada, grupo ASI).
Competições: Japão (`jpn-1`), Coreia do Sul (`kor-1`), Arábia Saudita (`ksa-1`), Emirados (`uae-1`) e Irã (`irn-1`).


## Numeração das decisões

Este plano cita as decisões pelo id provisório do revisor. A numeração final (respostas do Guilherme) está em
`docs/revisao/decisoes-guilherme.md`:

| Id do revisor | Decisão |
|---|---|
| D-ASI-01 | D-29 |
| D-ASI-02 | D-53 |
| D-ASI-03 | D-30 |

## Como usar

1. Só comece quando o Guilherme mandar corrigir. A exceção é "ANTES DA PRÓXIMA COLETA": faça antes do `qat-1`, que usa
   a mesma receita do leitor da RSSSF.
2. Corrija na ordem: "ANTES DA PRÓXIMA COLETA", "ERRADO NO AR", depois cada competição de cima para baixo.
3. Cada linha é um resumo. A correção completa de cada id está no `docs/revisao/achados.csv`, coluna
   `o_que_a_fonte_diz`, depois de "SUGESTÃO:".
4. "espera decisão D-ASI-xx": o Guilherme ainda não respondeu. As decisões novas (D-26 em diante) estão sendo montadas em
   `docs/revisao/decisoes-guilherme.md`; o texto de cada uma está em `revisao/rodada4/decisoes_ASI.md`.
5. Identifique jogos por competição + data + clubes, nunca pelo `partida_id`.
6. Depois de cada liga: `python coleta/<slug>/importar.py`, `python coleta/comum-asia/testar_carga.py <slug> <scratch>`,
   `python coleta/comum-asia/documentar.py`.
7. No fim: escreva os ids corrigidos em `docs/coleta/pedidos-asia.md` e rode as varreduras
   `python -I revisao/tela/varredura.py` e `python -I revisao/tela/datas_repetidas.py` (copie e troque a lista de
   competições). Para conferir: `python -I revisao/ASI/datas_falsas_rsssf.py ksa-1 uae-1 irn-1` deve dar 0. O agente 1
   recarrega o banco e publica.

## ANTES DA PRÓXIMA COLETA (`qat-1`)

O `coleta/qat-1/` ainda não tem leitor: ele deve nascer com estes consertos.
- **Data lida dos autores** — `_data()` de `coleta/ksa-1/ler_rsssf.py` e `coleta/irn-1/ler_rsssf.py` (o mesmo em
  `uae-1` e `kor-1`): aceitar só mês inteiro ou abreviado + dia 1-31, validado com `datetime`; "[Junior 6" é autor, não
  data. Resolve: KSA1-001, IRN1-001.
- **Data herdada ao abrir seção nova** — `ler_rsssf.py` do `ksa-1`: zerar a data ao começar "Round N" ou "Third Place
  Match" sem data. Resolve: KSA1-002.
- **Linha de tabela sem número de posição** (empate) herda a posição anterior — `coleta/uae-1/ler_rsssf.py`. Resolve:
  UAE1-003.
- **Tabelas fora do padrão** "N.Nome J V E D Pts" (sem gols) e "N.Nome NN points" — `coleta/uae-1/ler_rsssf.py`.
  Resolve: UAE1-001, UAE1-002.
- **Data do ogol +1 dia em jogo noturno** — usar a data da RSSSF ou do transfermarkt quando houver
  (`fontes.py` do `irn-1` e do `uae-1`). Resolve: IRN1-002, UAE1-006, KSA1-005.
- **Ano da data pela janela da temporada** — o `ano < ano_fim + 1` que trocou o ano na CONCACAF (JAM1-006) e a data com
  "?" que a Oceania não lia (FIJ1-002) estão também no `rsssf_asia.py`. Conferir; aviso da revisão, sem id aqui.
- Reimportar `ksa-1`, `uae-1` e `irn-1` e comparar os pacotes (plano de coleta 2.3).

## ERRADO NO AR (altos já visíveis no site)

- UAE1-003 (alta, `uae-1`): 1989/90 sem o campeão Al-Shabab de Dubai na tabela.
- UAE1-001 (alta, `uae-1`): 1985/86 com 8 clubes; faltam o campeão Al-Nasr de Dubai e o vice Al-Wasl.
- UAE1-002 (alta, `uae-1`): 1982/83 só com o Sharjah; falta o campeão Al-Wasl.

Os três somem do painel também o PN4-002 (pódio da `uae-1`) e o aviso "1989/90 é esperado" do `avisos-do-painel.md`.

## Emirados (`uae-1`) — 6 ids

### `coleta/uae-1/ler_rsssf.py`
- UAE1-003 (alta): linha sem posição herda a posição; 1989/90 com 14 clubes.
- UAE1-001 (alta): padrão sem gols; 1985/86 com 10 clubes.
- UAE1-002 (alta): padrão "NN points"; 1982/83 Al-Wasl 1º, Sharjah 2º (tabela parcial).

### `coleta/uae-1/explicacoes.py`
- UAE1-004 (média): 2022/23 Al-Wasl x Al-Nasr de Dubai awd 3-0 ("2-0 em campo").
- UAE1-005 (média): 2010/11 Ittihad Kalba 1-2 Al-Nasr (OGOL_CORRIGE).

### `coleta/uae-1/fontes.py`
- UAE1-006 (baixa): 2023/24, 28 datas do transfermarkt (ogol +1 dia).

## Arábia Saudita (`ksa-1`) — 7 ids

### `coleta/ksa-1/ler_rsssf.py`
- KSA1-001 (média): `_data()` lendo autor como data; 5 datas impossíveis.
- KSA1-002 (média): zerar a data em seção nova; 3º lugar de 1996/97 em 04/06/1997.

### `coleta/ksa-1/explicacoes.py`
- KSA1-006 (média): finais e 3º lugar de 1994/95 e 1995/96; fecha a pendência.
- KSA1-003 (média): 7 placares e mandos do ogol (2009/10, 2011/12, 2018/19).
- KSA1-004 (média): 2002/03 Al-Nassr 6-2 Al-Raed.
- KSA1-005 (média): datas de 2012/13 e 2000/01 pelo transfermarkt; sem 2ª fonte, data vazia.
- KSA1-007 (baixa): 1996/97, 3ª fonte antes de mudar; até lá, observação.

## Irã (`irn-1`) — 8 ids

### `coleta/irn-1/ler_rsssf.py`
- IRN1-001 (média): o mesmo `_data()` do KSA1-001.

### `coleta/irn-1/fontes.py` e `importar.py`
- IRN1-002 (média): data da RSSSF quando a página tem data por jogo; ogol só no resto.
- IRN1-006 (média): 1970/71 e 1971/72 com os clubes da fase regional abaixo dos 8.

### `coleta/irn-1/explicacoes.py`
- IRN1-003 (média): 2025/26 Esteghlal x Malavan awd 3-0; Chadormalou x Gol Gohar só com 2ª fonte.
- IRN1-005 (média): 2018/19 Sanat Naft 2-1 Tractor em 20/10; 2010/11 Shahrdari Tabriz 2-4 Paykan e 4 mandos.
- IRN1-004 (baixa): 2006/07 Fajr Sepasi 0-3 Pas Tehran awd.

### `coleta/irn-1/clubes_irn.py`
- IRN1-007 (baixa): "Sha. Sari", "IrSotter", "Pas Hamedan (anos 1970)" com o nome completo.
- IRN1-008 (baixa, espera decisão D-ASI-01): Paykan de Qazvin e Qods = Paykan de Tehran.

## Japão (`jpn-1`) — 2 ids

### `coleta/jpn-1/explicacoes.py` e `importar.py`
- JPN1-001 (média): JSL 1980 e 1981 pela tabela do 全史 (Wikipédia ja).

### `coleta/jpn-1/edicoes.py`
- JPN1-003 (baixa, espera decisão D-ASI-02): J1 do 1º semestre de 2026.

Sem id: tirar do `coleta/comum-asia/documentar.py` a pendência do artilheiro de 1986/87 (JPN1-002 é `nao-e-erro`).

## Coreia do Sul (`kor-1`) — 2 ids

### `coleta/kor-1/nomes_kor.py` e `importar.py`
- KOR1-001 (baixa): nomes de jogo dos artilheiros estrangeiros (Caboré, Dudu, Marcão, Júnior Negrão).

### `coleta/kor-1/competicoes.py` e `edicoes.py`
- KOR1-002 (baixa, espera decisão D-ASI-03): 2026 quando acabar.

## Causas comuns

- **`_data()` lendo autor como data**: KSA1-001 é o principal; IRN1-001 sai junto (mesmo código, também em `uae-1` e
  `kor-1`).
- **Tabela da RSSSF fora do padrão**: UAE1-003 é o principal; UAE1-001 e UAE1-002 no mesmo leitor. O pódio errado da
  `uae-1` no painel (PN4-002, agente 1) some com eles.
- **Data do ogol +1 dia**: IRN1-002 é o principal; UAE1-006 e KSA1-005 pelo mesmo caminho.
- **Decidido fora de campo sem "awd"**: UAE1-004, IRN1-003 e IRN1-004 (mesmo dicionário AWD).

## Fontes novas a usar

Detalhes em `docs/revisao/fontes.md` e em `revisao/rodada4/fontes_ASI.md`.
- transfermarkt (gesamtspielplan): datas e mandos das 5 ligas (`revisao/ASI/comparar_tm.py`).
- Wikipédia ja (temporadas da JSL, 全史): tabelas de 1980 e 1981.
- Wikipédia ar: finais sauditas de 1994/95 e 1995/96; lista dos Emirados.
- Wikipédia fa e en: Irã (fase regional, nomes de clubes).
- Emirates 24|7 (jornal): o awd de 2022/23.

Cobre 25 de 25 ids abertos de `coleta-asia` no `achados.csv` (03/12/2026).
