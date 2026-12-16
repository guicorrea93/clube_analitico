"""Correções e explicações da coleta do 3º nível argentino (arg-3), edição a edição (entram no relatório).

- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo); troca None tira a linha.
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são classificação da edição.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str | None, str]] = {
    # 2010/11: o playoff 2ª/3ª da página anual tem dois confrontos; o do Desamparados (Argentino A, o 3º nível do interior)
    # contra o San Martín de Tucumán fica de fora (escopo A: só a Primera B Metropolitana)
    ("arg2011", 1501): ("Svo Desamparados", None, "confronto do 3º nível do interior (Argentino A): fora do escopo"),
    ("arg2011", 1505): ("Svo Desamparados", None, "confronto do 3º nível do interior (Argentino A): fora do escopo"),
    # 2017/18: o jogo Español x Sacachispas está quebrado em duas linhas (visitante e decisão na linha de baixo)
    ("arg2018", 1786): ("0-1                                        abandoned at 0-0 in 45m+3 (90m+9), awarded",
                        "0-1      Sacachispas FC   [abandoned at 0-0 in 45m+3, awarded on Jan 24]",
                        "o visitante (Sacachispas) e a data da decisão estão na linha de baixo da página"),
    ("arg2018", 1787): ("                                       0-0      Sacachispas FC                    on Jan 24",
                        "", "continuação da linha de cima (já juntada)"),
    # 1993/94: a volta da final do campeonato (Chacarita x Tigre) vem com a mesma data da ida ("[May 28]", os dois jogos no
    # River): erro da página; a volta fica sem data
    ("arg3-94", 654): ("[May 28]", "", "a volta da final traz a data da ida (erro da página): fica sem data"),
    # 2015: a tabela do reducido vem antes das rodadas do campeonato, com o título "Reducido" sozinho: o leitor abria o bloco
    # do reducido e punha a temporada inteira nele
    ("arg2015a", 1894): ("Reducido", "Reducido Table", "título da tabela do reducido, antes das rodadas do campeonato"),
    ("arg2015a", 1867): ("Championship", "Championship Table", "título da tabela do campeonato (não é a fase final)"),
    # 2021: o índice do alto da seção ("Championship Final", "Torneo Reducido"...) mudava a fase dos jogos de baixo
    **{("arg2021", n): (t, "", "linha do índice da seção (não é título de fase)") for n, t in (
        (1944, "Torneo Apertura - Opening Tournament"), (1945, "Torneo Clausura - Closing Tournament"),
        (1946, "Championship Final"), (1947, "Torneo Reducido - Second Promotion Tournament"),
        (1948, "Torneo Complemento - Complement Tournament"))},
}
CORRIGE: dict[tuple[str, str], dict] = {
    ("2017/18", "arg2018:1786"): {"esp": "awd", "motivo": "abandonado no intervalo com 0-0; o tribunal deu 0-1 contra o "
                                                          "Español e 0-0 para o Sacachispas (nota da página, como na arg-2 em "
                                                          "2016/17)"},
}
EXTRAS: dict[str, list[dict]] = {}
# tabelas da página que não são classificação da edição: (página, linha da tabela) -> motivo
TABELAS_FORA: dict[tuple[str, int], str] = {
    ("arg3-06", 15): "tabela parcial no alto da página (32 dos 34 jogos); a final é a da linha 794",
}   # jogos que a página traz em texto corrido (à mão, com a fonte)
EXPLICACOES: dict[str, list[str]] = {
    "2005/06": ["1ª fase em duas zonas com rodadas interzonais: a tabela da zona B (11 clubes, 20 jogos entre eles) conta "
                "também os 2 jogos interzonais de cada clube; por isso as linhas dela têm 2 jogos a mais que os jogos da zona. "
                "A tabela do alto da página (32 jogos) é parcial e fica fora (a final, com os 34, fecha)."],
}
