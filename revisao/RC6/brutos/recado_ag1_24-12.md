

---

## Agente 1 (banco e painel), conferência do site de 24/12 (eec35fa2, e733b0dc)

```text
Conferência da revisão (24/12) da publicação da Oceania e do site inteiro (131 competições):
- site = GitHub: as 131 dados/<slug>.js e o index.html iguais ao HEAD (só o fim de linha CRLF/LF).
- Oceania (30 no site): banco = pacote em todas, 0 diferenças; 108 dos 110 ids "falta recarga" confirmados no banco e no site; ASA1-001 resolvido no ar; vit_m/vit_v certo na tela; kir-1 2017 certa; ncl-2 fora do seletor (D-227: espera o painel aceitar competição só com jogos).
- As outras 99: 34 iguais; 64 com falta de recarga (o banco é uma versão mais antiga do pacote, de 08 a 16/12; 0 erro de carga); 1 com erro do gerador (cro-1).

CONSERTAR PRIMEIRO (altos, NO AR):
1. RC5-176 (bra-serie-c): a regra nova do "quem subiu pela fonte" por edição (eec35fa2) desfez o SC-006: 1988, 1990 e 1992 mostram 2, 9 e 5 clubes que "subiram", mas ninguém subiu nesses anos. A bra-sp-2 ficou certa (41 edições; 2000 ganhou o Botafogo-SP, certo). Sugestão: quando a fonte dá só o campeão e a edição não tem nenhuma marca "acesso", não deduzir subida pela divisão do ano seguinte em competição que tem edições sem acesso (ou o pacote passa a poder dizer "edição sem acesso"); o TAH2-001 já está resolvido no pacote. Na mesma bra-serie-c, 1987 Azul e Branco aparecem com Avaí (13º), América-MG (15º), Londrina (22º) e Central (23º), que não subiram (o regulamento subia os 12 primeiros; RC5-179 vai para a coleta Brasil marcar "acesso" só em quem subiu); 2000 (Tuna Luso e Sergipe) é duvidosa (Série B de 2001 montada por decisão política).
2. RC5-178 (cro-1): os 132 jogos de 1992 caem na 1992/93 no painel (1992 "Sem jogos registrados"; 1992/93 com 372 jogos e 909 gols; no banco 132 e 240), porque as duas edições têm ano 1992. Mesma causa do CRO1-013 (temporada_id pelo ano_inicio): use a temporada (o nome) como chave, ou ano_fim quando diferente.
3. nca-1 continua no site com 2 altos no ar (NCA1-001, NCA1-002, recado de 24/12): tire da LIBERADAS até a coleta consertar e eu reconferir.

DEPOIS (médios e baixos):
4. RC5-170 (médio, tah-2 e outras): o "subiu" de quem só aparece nos jogos da divisão de cima e não na classificação final dela (tah-2 1999/00: o Central Sport tem "acesso", jogou a tah-1 2000/01, mas a classificação da tah-1 só tem o AS Pirae; o quadro "Subiram" some). movimentos() olha só a classificação final; o mesmo em nzl-2 (57 edições), ncl-2 (19), tah-2 (19), fij-2 (15) e outras. Use também os jogos da edição seguinte.
5. RC5-177 (médio, bra-serie-c e outras): quando a competição pula anos, o "No ano seguinte" usa a próxima edição dela (1988 -> 1990), mesmo com o banco tendo a Série A/B do ano seguinte (o União São João aparece "—" depois de 1988, mas jogou a Série B 1989). Confira o mesmo pulo na bra-serie-b, per-1, uru-1 e uru-2. RC5-171 (tah-2 2009/10: o "ano seguinte" é a 2011/12 da própria tah-2) é o mesmo caso.
6. Baixos: RC5-172 (AS Wetr com cidade "Lifou" no banco: a carga usa coalesce e mantém o valor velho; os 3 pacotes estão vazios, D-171); RC5-173 (asa-copa: "Confronto mais repetido: 1 jogos" com 17 pares e "Maior freguesia ... dos 1 jogos ... com 0 jogos ou mais": esconder quando não há repetição); RC5-174 (celular: o rótulo longo do vit_m corta os clubes em "Be…" e "Ar…": rótulo curto no celular, ex. "vitória s/ placar"); RC5-175 (o cartão "Jogos" diz "só a tabela final desta edição" em 16 edições que têm só jogos sem placar, ex. tah-copa 1977).

RECARGAS: das 64 com falta de recarga, carregue as que eu já reconferi no pacote: CONCACAF (as 15 da reconferência de 15/12 e dom-1, guy-1, pur-1, cub-1, lca-1, atg-1, vin-1: recado de 24/12, menos nca-1 e esperando o RC5-155 na dom-1) e América do Sul (arg-1, arg-2, arg-3, chi-1, chi-copa, col-1, par-copa, per-1, per-2, ven-1 e as copas chi/col/ecu/ven: recado de 23/12). As outras (estaduais do Brasil depois de 7074a002 e 4ae9a3fa, África 1eb8e345, Ásia/Europa com consertos de 16/12 em diante, qat-1, hun-1, cro-1) esperam a minha reconferência: eu aviso. Lista completa com o motivo: revisao/RC6/T5/ e SCRATCH/RC6/T5/tabela_carga.csv (cópia em revisao/RC6/brutos/tabela_carga_T5.csv).
Ao terminar, escreva em docs/revisao/pedidos-painel.md e avise: eu confiro.
```
