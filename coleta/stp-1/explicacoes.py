"""Correções e explicações da coleta do campeonato nacional de São Tomé e Príncipe, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {
    # 1998: a RSSSF não tem a página da temporada (saotome98 dá 404); a final só está na lista de campeões ("1998  Sport
    # Operário e Benfica [Príncipe]  2-1 Vitória Futebol Club de Riboque [São Tomé]"), sem data e com o campeão primeiro
    # (o mando não é conhecido): entra sem data (decisão 8 do escopo, opção A), com o campeão como mandante
    "1998": [{"mandante": "Sport Operário e Benfica", "visitante": "Vitória Futebol Club de Riboque", "gm": 2, "gv": 1,
              "fase": "Final", "base": "rsssf", "fonte_id": "rsssf:saotomechamp:73",
              "obs": "final só na lista de campeões da RSSSF (\"2-1\"), sem data; mando desconhecido (a lista põe o "
                     "campeão primeiro)"}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_SEM_OGOL = "O ogol tem a edição ({id}), mas sem nenhum jogo: só a RSSSF."
EXPLICACOES: dict[str, list[str]] = {
    "1975/76": ["Sem 2ª fonte do campeão: as Wikipédias en, fr e pt começam em 1977 (a 1976/77), e a página de 2000 da "
                "RSSSF chama a de 2000 de \"20th edition\", conta que só fecha sem a 1975/76. Fica a lista da RSSSF, que a "
                "conta entre os 40 títulos (\"includes 1975/76\"; decisão 3 do escopo, opção A)."],
    "1992/93": ["A Wikipédia pt põe o Operários campeão em 1992 e em 1993; para a RSSSF, a Wikipédia en e a fr não houve "
                "campeonato em 1991/92 (fica de fora). A nota da lista da RSSSF diz que algumas fontes dão o Praia Cruz "
                "campeão em 1992 e em 1997 (em 1997 ele ganhou a liga de São Tomé, mas o título não foi entregue)."],
    "1998": ["O campeão (Sport Operário e Benfica) bate com a Wikipédia en e a fr; a final é a da lista da RSSSF."],
    "2001": ["Na 1ª mão (GD Sundy 0-2 Bairros Unidos FC) a página só dá \"[Kabagema]\" para os dois gols: o texto fica em "
             "gols_texto, sem autor por gol (não se sabe se ele fez os dois)."],
    "2004": ["A final da edição de 2004 foi jogada em 16/04/2005 (o ano está escrito na página); a lista da RSSSF e as "
             "Wikipédias a chamam de 2004."],
    "2009/10": ["A Wikipédia pt rotula esta edição como 2009 (e diz que \"2010 não houve\"); a en e a fr, 2009-10. O campeão "
                "é o mesmo (GD Sundy)."],
    "2011": ["O gol do Vitória Riboque na final vem sem autor (\"[Artur (2); ?]\")."],
    "2014": [_SEM_OGOL.format(id="76611"),
             "O FC Porto Real aparece na página como \"Desportivo Porto Real Nova Geração\" (campeão de Príncipe); a lista "
             "da RSSSF chama o vice de \"FC Porto Real\": um clube só (decisão 9 do escopo, opção A)."],
    "2015": [_SEM_OGOL.format(id="100672")],
    "2017": [_SEM_OGOL.format(id="130605")],
    "2023": ["O ogol dá a 2ª mão (Sport Operário e Benfica 1-1 Desportivo 6 de Setembro, 6-5 nos pênaltis para o 6 de "
             "Setembro) com a data 0000-00-00: casado pelo par de clubes; fica a data da RSSSF (04/11/2023)."],
    "2024": ["2ª mão da final (Agrosport 2-1 FC Porto Real): a RSSSF dá 23/10 e o ogol, 26/10; fica a da RSSSF. O ogol "
             "chama o Agrosport de \"Monte Café\"."],
    "2026": ["2ª fonte do campeão: o palmarès do artigo da Wikipédia em francês (\"Desportivo Primeiro de Maio\"); a lista "
             "do artigo em inglês vai até 2025."],
}
