"""Correções e explicações da coleta da 1ª divisão do Haiti, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {
    # RC5-161: 2ª final de 2020/21 abandonada com 1-1; o 0-3 dado em 15/01 foi desfeito ("awarded 0-3 on Jan 15 but that
    # decision was revoked on Feb 6 and a replay ordered", haiti2021 l.331-335): não é decidido fora de campo, e o replay de
    # 24/02 é o jogo que vale
    ("2020/21 Ouverture", "haiti2021:336"): {"gm_of": None, "gv_of": None,
                                             "motivo": "o 0-3 dado ao Violette foi revogado e o jogo repetido em 24/02: fica só "
                                                       "como abandonado (sem o rótulo de decidido fora de campo)"},
    ("2020/21 Ouverture", "haiti2021:340"): {"extra": {"obs": "jogo repetido (o primeiro, de 10/01, foi abandonado com 1-1; o "
                                                              "0-3 dado ao Violette foi revogado)"},
                                             "motivo": "replay da 2ª final (\"Second Leg Replay [Feb 24 ...]\")"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2017 Clôture": ["o \"Playoff\" de 17/12 (Racing G 2-0 Mirebalais) desempatou a semifinal, cuja volta foi abandonada: é jogo "
                     "da semifinal e entra na soma (RC5-113)"],
    "2018 Clôture": ["o \"Playoff\" de 27/12 (Arcahaie 1-2 Don Bosco) foi a final que deu o título, depois da 2ª final abandonada "
                     "no escuro: é jogo da final e entra na soma (RC5-113)"],
    "2003 Ouverture": ["a rodada 9 foi adiada e os jogos dela não estão na página (a tabela publicada os conta): Cavaly, AS "
                       "Capoise, Violette e Valencia com um ou dois jogos a menos"],
    "2003 Clôture": ["jogos adiados que a página não completa (\"FICA ppd Baltimore\"): Zénith, Cavaly, Baltimore e FICA com "
                     "um jogo a menos ou um resultado diferente da tabela"],
    "2005/06 Fermeture": ["a página avisa que os oito jogos dados como derrota 0-3 ao Dynamite valem com os gols descartados "
                          "nos desempates: Don Bosco e Victory com um gol de diferença entre os jogos e a tabela"],
    # HAI1-005: a RSSSF põe o Victory SC em Jacmel só em 2013 e 2014 (Port-au-Prince até 2010); a Wikipédia en o põe em
    # Port-au-Prince hoje (e em Jacmel na temporada 2010/11). Sem fonte que confirme a mudança: o mesmo clube
    "2013": ["Victory SC \"(Jacmel)\" na página (Port-au-Prince nas de 2002 a 2010): sem fonte que confirme a mudança de "
             "cidade, fica o mesmo clube (Victory)"],
    "2014 Ouverture": ["Victory SC \"(Jacmel)\" na página, excluído: o mesmo clube de Port-au-Prince (ver 2013)"],
}
