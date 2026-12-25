"""Correções e explicações da coleta da 1ª divisão da Costa Rica, edição a edição (entram no relatório).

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
    ("1999/00", "cos00:123"): {"esp": "", "motivo": "San Carlos x Limonense interrompido em 17/10 (1-0, mau tempo) e jogado de "
                                                    "novo: 1-1, o placar que vale (a tabela conta o jogo); o San Carlos x Limonense "
                                                    "da linha 442 é o do 2º turno, não a repetição"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2002/03": ["San Carlos x Herediano (21ª rodada do Clausura) foi dado como derrota sem gols para os dois clubes; o banco não "
                "tem como registrar isso no jogo (fica sem placar), e a tabela publicada conta uma derrota a mais para cada um"],
    "2003/04": ["falta um Pérez Zeledón x Carmelita no Apertura (a página só tem o jogo de ida, 3-0); pela tabela, a volta foi "
                "empate 1-1"],
}


# Vice por outra fonte, onde a lista de campeões da RSSSF não tem ou erra (revisão de 03/12/2026): temporada -> (vice, fonte)
VICES_OUTRAS_FONTES: dict[str, tuple[str, str]] = {
    # CRC1-004: a lista diz "La Libertad (Orión?)"; a tabela final de cos32 tem o Orión em 2º (18 pts) e a Wikipédia es
    # dá o Orión como subcampeão
    "1932": ("Orión", "RSSSF cos32 (tabela final) e Wikipédia es"),
}


# Rebaixamento que a página desfaz (reconferência de 15/12, RC5-109): temporada -> (nome, motivo). O perdedor da repescagem
# entra como rebaixado pela regra comum; aqui a nota da página o devolve à 1ª divisão.
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {
    # cos49 l.51: "NB: Uruguay promoted; La Libertad were readmitted to the first level" (joga 1950, 5º)
    "1949": ("La Libertad", "perdeu a repescagem para o Uruguay, mas foi readmitido na 1ª divisão (RSSSF cos49)"),
    # cos89 l.36-38: "as the 1990 edition was cancelled ..., Palmares were eventually reprieved" (joga 1990/91; o mesmo tipo
    # do RC5-108, achado na conferência de 23/12)
    "1989/90": ("Palmares", "marcado 'Relegated' na tabela, mas foi mantido na 1ª divisão porque a edição de 1990 foi cancelada (RSSSF cos89)"),
}


# motivo do ajuste de pontos que a página explica numa frase que a regra comum não lê: (temporada, clube) -> motivo
# ordem final que a página dá e a regra não monta (RC5-202, 1988/89): os 6 do Hexagonal antes dos 2 que não se classificaram
# (D-02), o Herediano em 2º (vice da lista); o Guanacasteca (9º, sem números) e o Ramonense (10º, rebaixado) com a posição da
# página ("Regular Stage / Final Standings" de cos88)
ORDEM_FINAL: dict[str, list[str]] = {
    "1988/89": ["Saprissa", "Herediano", "Alajuelense", "Municipal Puntarenas", "Cartaginés", "Limón Northern",
                "Uruguay de Coronado", "San Carlos", "Guanacasteca", "Ramonense"],
}
MOTIVO_AJUSTE: dict[tuple[str, str], str] = {
    # cos88 l.37 e l.44-45: "1.CD Saprissa 10 5 4 1 21- 7 15 [1,0]" e "NB: bonus for winning 9-match stages in regular season"
    ("1988/89", "Saprissa"): "bônus de pontos pelas etapas da fase regular («bonus for winning 9-match stages», RSSSF cos88)",
}
