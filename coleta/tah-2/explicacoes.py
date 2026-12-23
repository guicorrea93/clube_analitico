"""Correções e explicações da 2ª divisão de Tahiti (tah-2), cada uma com o motivo.

- CONSERTA_TEXTO: (página, linha de rsssf_oce.texto) -> (antes, depois, motivo): erro de digitação da RSSSF trocado antes da
  leitura;
- CORRIGE: (página, linha) -> (campos, motivo): campos do jogo lido trocados depois da leitura (None = o jogo sai);
- FTF_CORRIGE: (arquivo da FTF, número do jogo no site) -> (campos, motivo).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("tahiti2024", 396): ("16   9  5  4  51-21", "16   9  3  4  51-21", "Excelsior com 9+5+4 = 18 jogos numa tabela de 16: a "
                          "FTF dá 9 vitórias, 3 empates e 4 derrotas (46 pontos, a conta certa no 4-2-1)"),
    ("tahiti2024", 577): ("16   9  5  4  51-21", "16   9  3  4  51-21", "a mesma tabela, repetida no fim da seção"),
}

CORRIGE: dict[tuple[str, int], tuple[dict | None, str]] = {
    ("tahiti09", 791): ({"obs": ["placar em campo 4-0; vitória dada ao Vaiari Nui por 0-3 (o Vénus escalou um jogador "
                                 "irregular)"]},
                        "a nota \"[awarded 0-3; originally 4-0, Vénus fielded ineligible player]\" termina na linha de baixo"),
    ("tahiti09", 792): ({"obs": []}, "a nota \"fielded ineligible player\" ao lado é o fim da nota do Vénus x Vaiari Nui, de cima"),
    ("tahiti09", 795): ({"gm": None, "gv": None, "esp": "awd", "vence": "nenhum", "gols_texto": "", "gols_conta": (1, 0),
                         "obs": ["derrota para os dois clubes (o Arue escalou um jogador com menos de 16 anos); placar em "
                                 "campo 1-2"]},
                        "a RSSSF: \"awarded 1-0 loss to Roniu and 0-1 loss to Arue (fielded player under 16); originally "
                        "1-2\" e \"2 more losses than wins due to award Roniu vs Arue in round 1\"; a nota corre ao lado das "
                        "duas linhas de baixo; a tabela conta o 1-0 nos gols"),
    ("tahiti09", 797): ({"obs": []}, "a nota \"originally 1-2]\" ao lado é o fim da nota do Roniu x Arue, de cima"),
    ("tahiti2010", 804): ({"obs": []}, "a nota \"due to unplayable pitch]\" ao lado é o fim da nota do Aorai x Jeunes "
                          "Tahitiens (abandonado), de cima"),
}

FTF_CORRIGE: dict[tuple[str, str], tuple[dict | None, str]] = {
    ("2021-2022_ligue_2", "13045"): ({"gm": None, "gv": None, "esp": "n/p",
                                      "obs": ["jogo anulado e jogado de novo em 07/05 (Arue 4-3 Dragon B, mesma rodada na FTF); "
                                              "placar em campo 1-2"]},
                                     "a FTF lista o Arue x Dragon B da 5ª rodada do returno duas vezes (08/04, 1-2, e 07/05, "
                                     "4-3); o classement da FTF e a tabela da RSSSF contam só o de 07/05"),
    ("2021-2022_ligue_2", "13308"): ({"obs": ["a RSSSF dá este jogo como anulado (\"remaining match apparently declared "
                                              "void\", 21 jogos para o Arue e o Vaiete); a FTF o tem no calendário e no "
                                              "classement"]},
                                     "só a nota: o placar da FTF fica (fonte principal)"),
}
