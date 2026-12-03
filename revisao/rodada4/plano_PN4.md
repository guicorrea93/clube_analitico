# Plano PN4 — painel nas 100 competições (03/12/2026)

Ordem = gravidade x tamanho x custo. Todos são do agente 1 (banco-painel), menos os três do fim.

## banco-painel

### painel/index.html (só JavaScript; não precisa refazer dados)
1. **PN4-002 (alta)** campeão oficial fora da tabela: em mostrar(), quando `e.of` existe e `tp.find` não acha, pódio só com o campeão (e o vice, campo `ofv`), `med` vazio e nota automática. Edições: uae-1 1982/83, 1985/86, 1989/90; ecu-2 1988. (Depende de PN4-D2.)
2. **PN4-003 (média)** Por clube quebra em 803 clubes sem jogo: `VITc[c] || [c,0,0,0,0,0,0]` em cabecalho(); proteger resumo(). Testar com usa-1 fall-river-marksmen e uru-1 independencia.
3. **PN4-005 (média)** "nullº"/"NaN"/"null": participantes() (pos nula → "—"), resumo() (lanterna e destaques só sobre `tp` com J > 0 e sem `r[10]`), cartão de pontos por vitória com `e.pv` nulo.
4. **PN4-011 (baixa)** rótulo repetido de duas edições no mesmo ano: inicial do torneio no bloco do Pódio e nos selos do Por clube.
5. **PN4-018 (baixa)** clubes fora da tabela num bloco à parte (depende de PN4-D3; junto com PN4-005).

### gerar_dashboard_v2.py (refaz os dados)
6. **PN4-001 (alta)** campeoes(): uma linha por edição de `dim_edicao_nacional`, mesmo sem classificação; conferência `len(ED) == len(EDP)` no fim (para o gerador). Hoje só o sur-1 (1929) cai nisso, mas qualquer edição nova sem classificação repete o erro.
7. **PN4-004 (média)** movimentos(): ano seguinte/anterior pela própria competição; "—" (0) só quando todas as divisões têm o ano; senão null. Conferir depois: bra-serie-a 2025 (4 rebaixados), arg-1 2019/20 e 2021, arg-2 2025, col-1 1996/97 e 1998.
8. **PN4-006 (média)** edicoes_detalhe(): linha parcial (`r[10]`) quando V, E ou D são nulos na tabela publicada; tirar linhas parciais dos destaques (index.html, Resumo da edição e Por clube). Conferir par-1 Olimpia ("Pior campanha 0,0% em 1911").
9. **PN4-014 (média)** jogos sem placar na aba Jogos (depende de PN4-D1): incluir `wo`, `awd`, `wo_m`, `wo_v` (e, se aprovado, `n/p` e `abd`) com placar nulo e o vencedor; observação como dica. As contas (resumo, duelo, goleada, mando, VIT) continuam pulando placar nulo — o duelo já pula.
10. **PN4-009 (baixa)** textos(): `niveis` fora do Brasil = "1ª divisão", "2ª divisão".
11. **PN4-010 (baixa)** textos(): "de 1948 a 1990/91" em competição extinta (gdr-1, tch-1).
12. **PN4-015 (baixa)** "Títulos por região" fora do Brasil (depende de PN4-D4).

### baixar_escudos.py e data/escudos/
13. **PN4-007 (baixa, mas muito visível)** arquivo(): nome único por clube quando dois caem no mesmo arquivo (olimpia, hercules, independencia, falcon-fc, botafogo-ba); aviso no gerador (escudos() e cores_auto()). Baixar de novo o escudo do Olimpia (PAR), Hercules (CUW), Independencia (URU), Falcón FC (VEN).
14. **PN4-008 (baixa)** ogol_auto.json: tirar a Sanjoanense (BRA); casos de linhagem conforme PN4-D5. Lista em revisao/PN4/escudos_colisao.txt.

## coleta-brasil
15. **PN4-017 (média)** coleta/bra-rs-1: "SÃO PAULO-RS" (codificação errada, 12 edições) junto ao São Paulo-RS; nome do "Osório(???) - D. Pedrito" (1935).
16. **PN4-012 (baixa)** coleta/bra-rj-1: nomes de fase em inglês (1973, 1983, 1991, 1997, 2004, 2009).

## coleta-europa
17. **PN4-013 (baixa)** coleta/tur-1: fases em inglês (1924, 1927, 1945, 1949, 1951, 1957/58).

## coleta-sulamerica
18. **PN4-016 (baixa)** coleta/chi-1: região "Metropolitana" → "Metropolitana de Santiago".

## Fontes
Nenhuma fonte nova para o painel. Para conferir subir/caiu, a infobox da Wikipédia es ("Ascendidos/Descendidos") de cada temporada bateu em 14 de 14 amostras.
