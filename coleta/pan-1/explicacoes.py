"""Correções e explicações da coleta da 1ª divisão do Panamá, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("panama97", 242): ("San Francisco, Euro 5-4 on pen", "San Francisco  [Eurokickers 5-4 pen]",
                        "os pênaltis vinham colados ao nome do visitante; viram nota (o leitor lia \"San Francisco, Euro 5-4 on pen\" "
                        "como clube)"),
    ("panama2023", 172): ("[Apr 31]", "[Mar 31]",
                          "dia que não existe (PAN1-003): a rodada 11 é de 24 a 26/03 e o jogo seguinte de 01/04, então 31/03"),
}
_MANDO = ("mando trocado na RSSSF (PAN1-008): o transfermarkt (gesamtspielplan PN1A) e o ogol (edição 182028) dão o outro "
          "clube como mandante")
CORRIGE: dict[tuple[str, str], dict] = {
    ("2024 Apertura", "panama2024:74"): {"m": "Alianza de Panamá", "v": "Plaza Amador", "gm": 0, "gv": 2, "motivo": _MANDO},
    ("2024 Apertura", "panama2024:179"): {"m": "Plaza Amador", "v": "Alianza de Panamá", "gm": 1, "gv": 1, "motivo": _MANDO},
    # a RSSSF põe o CD Universitario mandante nos dois jogos com o Atlético Veragüense (03/03 e 30/04, ambos 1-1)
    ("2017 Clausura", "panama2017:426"): {"m": "Atlético Veragüense", "v": "CD Universitario", "gm": 1, "gv": 1,
                                          "motivo": "mando trocado na RSSSF (PAN1-008): o transfermarkt (gesamtspielplan PN1C) e a "
                                                    "matriz do Clausura da Wikipédia en (2016–17 Liga Panameña de Fútbol season) "
                                                    "dão o Atlético Veragüense como mandante; a RSSSF põe o CD Universitario "
                                                    "mandante nos dois jogos entre eles"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1997/98": ["dois jogos da primeira fase estão na página só com o resultado, sem placar (\"Pan A ppd Nacional [away win]\" "
                "e \"Ejecutivo - Chiriqui [draw]\"): ficam fora; a tabela publicada os conta (Atlético Nacional, Chiriquí, Pan de "
                "Azúcar e Ejecutivo com um jogo a menos nos jogos lidos)"],
    "2004 Apertura": ["Tauro: os jogos da página somam 26-12, a tabela publicada diz 25-11 (um placar com um gol a mais de cada "
                      "lado; fica como a página)"],
    "2008 Apertura": ["San Francisco e Plaza Amador: os jogos da página dão ao San Francisco um empate a menos e uma derrota a "
                      "mais, e ao Plaza Amador o contrário, do que a tabela publicada (com os mesmos gols); fica como a página"],
}
