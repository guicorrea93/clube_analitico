"""Correções e explicações da coleta da 1ª divisão de Curaçao, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
_CRUZ23 = ("tabela de confrontos de 1922/23: repete os jogos que a página já lista rodada a rodada, com notação própria (\"0x0\" = "
           "jogo anulado contra o Juliana; a primeira partida acima da diagonal): fica fora da leitura")
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("nedant23", 105): ("Cross-Table:", "", _CRUZ23),
    ("nedant23", 106): ("Spa Vol JHo Pro Leo Asi Jul", "", _CRUZ23),
    ("nedant23", 107): ("Sparta         xxx 2-0 3-0 2-0 0-0 0-0 0x0", "", _CRUZ23),
    ("nedant23", 108): ("Volharding     1-2 xxx 1-0 2-0 3-0 8-0", "", _CRUZ23),
    ("nedant23", 109): ("Jong Holland   1-1 2-1 xxx 0-1 2-1 4-0 0x0", "", _CRUZ23),
    ("nedant23", 110): ("Progreso       0-1 0-0 0-2 xxx 0-0 1-0", "", _CRUZ23),
    ("nedant23", 111): ("Leonidas       0-2 0-2 2-0 0-1 xxx 0-1", "", _CRUZ23),
    ("nedant23", 112): ("Asiento        0-1 0-5 0-4 1-1 0-4 xxx 1x2", "", _CRUZ23),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # revisão de 24/12: "Sparta drw Stormvogels [annulled; probably 1-1]" (nedant26 l.62): o leitor comum lê o "drw" como
    # empate sem placar, mas o jogo foi anulado com os outros do Sparta, que desistiu ("all results annulled")
    ("1925/26", "nedant26:62"): {"esp": "anulado", "motivo": "jogo do Sparta, que desistiu e teve todos os resultados anulados "
                                                             "(«withdrew; all results annulled»): fora da soma"},
}
_MEIO = "parte de baixo da tabela de meia temporada (\"Halfway Table\"), separada da de cima pela linha divisória: parcial"
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2015", "curacao2015:141"): _MEIO, ("2017", "curacao2017:150"): _MEIO,
    ("2021", "curacao2021:143"): _MEIO, ("2022", "curacao2022:191"): _MEIO,
    ("1937/38", "nedant37:156"): "tabela parcial de 22/12/1937 (depois a liga foi encurtada a quatro jogos)",
}
_SEM_PLACAR = ("a página traz jogos só com o resultado (\"lt\", \"bt\") ou sem resultado (\"-\"); ficam fora, e a tabela publicada "
               "os conta: por isso clubes com um jogo a menos")
EXPLICACOES: dict[str, list[str]] = {
    "1937/38": ["a liga foi encurtada depois de dezembro (nascimento da princesa Beatriz): dois dos quatro jogos finais estão na "
                "página sem placar (\"presumably win\", \"presumably drawn\"); o Volharding saiu da federação e o Jong Holland foi "
                "declarado campeão"],
    "1966/67": ["Sithoc x Veendam: um jogo entre eles falta na página (a tabela o conta, empate 1-1)"],
    "1969/70": ["Jong Holland: um gol a mais pró e contra nos jogos da página do que na tabela"],
    "2003/04": [_SEM_PLACAR, "Centro Barber, Victory Boys e Jong Colombia: placares da página com dois gols de diferença da tabela"],
    "2004/05": [_SEM_PLACAR],
    "2006/07": [_SEM_PLACAR],
    "2009/10": ["Sithoc: um gol a mais nos jogos da página do que na tabela da fase final"],
}


# Rebaixado que a página da temporada não marca (reconferência de 15/12, RC5-055): temporada -> (nome, fonte)
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {
    # nedant02 l.59: Hubentut Fortuna 10º "Relegation Playoff" (a página não traz a repescagem); nedant03 l.493 "Hubentut
    # Fortuna won the 2nd level and qualified for the promotion playoff" e l.500 "Jong Holland remain at 1st level, Hubentut
    # Fortuna at 2nd level": jogou a 2ª divisão em 2002/03 (na 1ª entrou o Inter Willemstad)
    "2001/02": ("Hubentut Fortuna", "jogou a 2ª divisão em 2002/03 (RSSSF nedant03: \"Hubentut Fortuna won the 2nd level\"; "
                                    "\"Hubentut Fortuna at 2nd level\")"),
}
