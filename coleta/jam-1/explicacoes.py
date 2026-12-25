"""Correções e explicações da coleta da 1ª divisão da Jamaica, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("jam01", 308): ("bt      Seba U.         [inferred (awarded 0-0 win?)]", "awd     Seba U.         [awarded to Hazard U. (inferred)]",
                     "\"bt\" (venceu) sem placar, com a nota da RSSSF de que a vitória foi dada fora de campo (inferida): vira "
                     "jogo decidido a favor do Hazard United; o leitor lia a nota como clube"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # JAM1-003: "Waterside" não é clube da liga de 1997/98 (só aparece nesta linha dos jogos adiados; a tabela tem 14 clubes,
    # sem ele): provável erro da página (talvez o Waterhouse, que jogou no mesmo fim de semana); fica fora até conferir no Gleaner
    ("1997/98", "jam98:258"): {"descartar": True, "motivo": "\"Constant 3-0 Waterside\": o Waterside não é da liga (a tabela publicada tem 14 clubes, sem ele); provável erro da página, a conferir no Gleaner"},
    # RC5-160: "Round 5 [Nov 4, ppd to Nov 13,14 due to hurricane Michelle]" (jam02 l.63): a data fica a de depois (código
    # comum, "data entre 13/11 e 14/11"); a nota do adiamento vai na observação
    **{("2001/02", f"jam02:{k}"): {"obs": "rodada adiada de 04/11/2001 por causa do furacão Michelle",
                                   "motivo": "rodada 5 adiada (\"ppd to Nov 13,14 due to hurricane Michelle\")"}
       for k in range(64, 69)},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_SO_RESULTADO = ("a página traz jogos só com o resultado (\"bt\", \"lt\", \"[away win]\", \"[draw]\") ou sem resultado nenhum; "
                 "ficam fora (sem placar), e a tabela publicada os conta: por isso clubes com um ou dois jogos a menos")
EXPLICACOES: dict[str, list[str]] = {
    "1998/99": [_SO_RESULTADO],
    "1999/00": [_SO_RESULTADO, "a própria página avisa que a tabela somada tem jogos faltando (\"NB: matches missing!\") e dá a "
                               "tabela do jornal à parte; pontos de bônus da Heroes Cup e das finais de turno"],
    "2000/01": [_SO_RESULTADO],
    "2002/03": [_SO_RESULTADO],
    "2003/04": ["a página avisa que a tabela publicada tem pontos que não fecham (Waterhouse com 53 em vez de 51, Village "
                "com 56 em vez de 57, um empate dado como vitória 2-0 contra o Star Cosmos); um ou dois resultados divergem"],
    "2004/05": ["a página avisa que a campanha do Waterhouse na segunda fase não fecha com os jogos confirmados pelos jornais; "
                "Waterhouse e Wadadah com um resultado trocado entre os jogos e a tabela"],
    "2008/09": ["Portmore United e Rivoli United: um jogo a menos nos jogos da página do que na tabela (com um empate)"],
    "2009/10": ["Arnett Gardens e August Town: um resultado invertido entre os jogos da página e a tabela do grupo do "
                "rebaixamento"],
    "2010/11": ["Tivoli Gardens e Benfica: dois jogos entre eles faltam na página (a tabela os conta)"],
    "2022/23": ["Cavalier: um resultado diferente entre os jogos da página e a tabela (vitória a mais e três gols)"],
}
