"""Correções e casos especiais da liga iraniana, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (ano em que a temporada
  termina, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (ano em que a temporada termina, nome no ogol) ->
  {"clube": clube certo, "motivo": a prova}.
- AWD: jogos que o calendário do ogol deixa sem placar ("DA", decisão administrativa) e que valem com o placar dado:
  chave (ano em que a temporada termina, mandante, visitante) -> {"gm", "gv", "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por ano em que a temporada termina.
"""
from __future__ import annotations

CONSERTA_TEXTO = {
    (1977, 1): (" 7 Malavan             30", " 7.Malavan             30",
                "falta o ponto depois da posição na tabela da RSSSF (iran77); sem ele a linha do Malavan não é lida"),
}

_NAFT = ("o ogol põe o Naft Tehran (código 46162) em 2019/20 e 2020/21, mas o Naft Tehran foi desfeito em outubro de 2018 "
         "(Wikipédia, \"Naft Tehran F.C.\"); quem jogou foi o Naft Masjed Soleyman (Wikipédia, \"Naft Masjed Soleyman F.C.\": "
         "Pro League de 2018/19 a 2022/23; RSSSF: \"Naft MS\" nos jogos e na tabela)")
OGOL_CORRIGE = {
    (2020, "Naft Tehran"): {"clube": "Naft Masjed Soleyman", "motivo": _NAFT},
    (2021, "Naft Tehran"): {"clube": "Naft Masjed Soleyman", "motivo": _NAFT},
}

AWD = {
    (2026, "Tractor", "Malavan"): {"gm": 3, "gv": 0,
                                   "motivo": "jogo de 30/12/2025 (rodada 7) marcado \"DA\" no calendário do ogol; a página do jogo "
                                             "diz \"Malavan FC: Derrota administrativa (3-0)\"; a tabela da RSSSF na parada conta "
                                             "o jogo (Tractor 22 jogos, 30-12)"},
}

TABELA_RSSSF = {
    1999: "A RSSSF publica a tabela oficial e avisa que ela não fecha com os resultados (\"* indicates discrepancy with "
          "results\"): Persepolis, Pas Tehran, Aboomoslem, Tractor, Zob Ahan e Malavan diferem por 1 a 3 gols. Fica a "
          "oficial na classificação; os jogos são os da página.",
    2011: "Sem os jogos na RSSSF (só a tabela), os jogos do ogol deixam 4 clubes com 1 gol de diferença (Zob Ahan, Shahrdari "
          "Tabriz, Naft Tehran e Paykan): dois placares do ogol devem ter 1 gol trocado; sem outra fonte, ficam os do ogol.",
    2012: "Sem os jogos na RSSSF (só a tabela), os jogos do ogol deixam Damash Gilan e Persepolis com 1 gol de diferença "
          "(um placar entre os dois, ou com um terceiro, deve ter 1 gol trocado); sem outra fonte, ficam os do ogol.",
    2026: "Na tabela da RSSSF na parada, Esteghlal (29-16, 11 vitórias e 8 empates) e Malavan (13-21, 7 empates e 7 derrotas) "
          "fecham só se o Esteghlal x Malavan de 10/12/2025 (1-1 no ogol) tiver sido dado por 3-0 ao Esteghlal, como o "
          "Tractor x Malavan; nenhuma fonte acessível diz isso, e fica o 1-1 do ogol.",
}
