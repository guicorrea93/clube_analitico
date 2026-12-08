"""Correções e explicações da coleta da 2ª divisão argentina, edição a edição (entram no relatório).

- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str | None, str]] = {   # troca None: a linha toda sai
    ("arg2-01", 911): ("Atlético  Tucumán", "Atlético Tucumán", "espaço duplo no nome (o leitor cortava o visitante)"),
    ("arg2-27", 177): ("[Jan 8, 1932]", "[Jan 8, 1928]", "erro de ano da página: o jogo é do fim da temporada de 1927, em 1928 (ARG2-004)"),
    ("arg2-04", 808): ("Huracán  (Buenos Aires)", "Huracán (Buenos Aires)", "espaço duplo no nome"),
    ("arg2-04", 860): ("Huracán  (Buenos Aires)", "Huracán (Buenos Aires)", "espaço duplo no nome"),
    ("arg2-76", 916): ("lp-lp", "awd  ", "derrota dada aos dois (\"awarded 0-1 to both teams\"): resultado especial do tribunal"),
    ("arg2-87", 1431): ("Ch 1-0 CN ; CN 1-1 Ch ; G 2-2 Ch ; Ch 2-2 G ; CN 1-2 G ; G 3-2 CN", "",
                        "resumo dos jogos da temporada entre os três clubes do desempate (já contados na tabela)"),
    # 2001/02: tabelas com a posição sem o ponto
    ("arg2-02", 23): (" 8 Instituto", " 8.Instituto", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    ("arg2-02", 27): ("12 Atlético Rafaela", "12.Atlético Rafaela", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    ("arg2-02", 780): (" 8 Instituto", " 8.Instituto", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    ("arg2-02", 784): ("12 Atlético Rafaela", "12.Atlético Rafaela", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    ("arg2-02", 975): (" 3 Instituto", " 3.Instituto", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    ("arg2-02", 1158): (" 4 Atlético Rafaela", " 4.Atlético Rafaela", "posição sem o ponto (\" 8 Instituto\"): o leitor quebrava a tabela e perdia a linha"),
    # 2016/17: o jogo Paraná x All Boys está quebrado em duas linhas (visitante na linha de baixo)
    ("arg2017", 1985): ("0-1                                        abandoned at 0-0 in 78m, awarded",
                        "0-1      Club Atlético All Boys   [abandoned at 0-0 in 78m, awarded on Jul 14]",
                        "o visitante (All Boys) e a data da decisão estão na linha de baixo da página"),
    ("arg2017", 1986): ("                                       0-0      Club Atlético All Boys            on Jul 14, Pedro Mutio, Paraná, E",
                        "", "continuação da linha de cima (já juntada)"),
    # 1939: o Talleres (RE) da tabela geral é o time principal (caiu da 1ª em 1938 e joga o Promotion Tournament), não reserva
    ("arg2-39", 45): ("  [R]", "", "o \"[R]\" do Talleres (RE) está errado: é o time principal, que joga o Promotion Tournament "
                                     "(ARG2-005)"),
    ("arg2-39", 875): ("  [R]", "", "o \"[R]\" do Talleres (RE) está errado: é o time principal, que joga o Promotion Tournament "
                                      "(ARG2-005)"),
    # 2024: o reducido (1ª fase, jogo único) traz duas linhas repetidas
    ("arg2024", 2318): ("CSyD Madryn", None, "linha repetida: Madryn 0-0 San Miguel é um jogo só (ARG2-008)"),
    ("arg2024", 2321): ("CA All Boys", None, "linha repetida: All Boys 1-1 Colón é um jogo só (ARG2-008)"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    ("2016/17", "arg2017:1985"): {"esp": "awd", "motivo": "abandonado aos 78' com 0-0; o tribunal deu 0-1 contra o Paraná e "
                                                          "0-0 para o All Boys (nota da página): a tabela conta derrota para "
                                                          "um e empate para o outro"},
    ("2018/19", "arg2019:1447"): {"esp": "", "motivo": "Sarmiento 2-0 Arsenal suspenso aos 81' com 1-0 e completado em 14/11 "
                                                       "(os 9 minutos restantes): vale o 2-0, que a tabela conta"},
}
EXTRAS: dict[str, list[dict]] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2016/17": ["Paraná x All Boys (27/06/2017): abandonado aos 78' com 0-0; o tribunal deu derrota de 0-1 ao Paraná e empate "
                "de 0-0 ao All Boys. O pacote guarda o jogo como 0-1 (awd); a tabela publicada dá ao All Boys um empate, e não "
                "uma vitória, desse jogo (1 linha de diferença que fica)."],
}
