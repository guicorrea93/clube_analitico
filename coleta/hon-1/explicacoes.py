"""Correções e explicações da coleta da 1ª divisão de Honduras, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {}

# rebaixados que a página da RSSSF não marca (HON1-003): pela coluna "Descendido" da Wikipédia es (Liga Nacional de Fútbol de
# Honduras, Historial; texto em data/coleta/hon-1/wiki/liga_nacional.wikitext), na última edição da temporada (o Clausura)
_WIKI = "Wikipédia es (Historial, Descendido)"
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {
    "1967/68": ("San Pedro", f"{_WIKI}; perdeu a repescagem para o Atlético Español (RSSSF hondhist)"),
    "1982": ("Independiente", f"{_WIKI}: Atlético Independiente"),
    "1985": ("Universidad", f"{_WIKI}; RSSSF hondhist: \"NB: Universidad relegated\""),
    "1989/90": ("Curacao", _WIKI), "1995/96": ("Broncos", _WIKI), "1999": ("Real Maya", _WIKI),
    "2001 Clausura": ("Broncos", f"{_WIKI} (tabela acumulada 2000/01)"),
    "2003 Apertura": ("Real Patepluma", f"{_WIKI}: descendido no Clausura 2004; a RSSSF (hond04): \"Real Patepluma excluded "
                                        "because of financial difficulties\" (não jogou o Clausura)"),
    "2006 Clausura": ("Hispano", _WIKI), "2011 Clausura": ("Hispano", f"{_WIKI} (tabela acumulada 2010/11)"),
    # 2012 Clausura: a Wikipédia põe o Platense, mas a página (hond2012) diz "Necaxa sold their license to Platense and were
    # relegated instead of them": vale a página (11/12)
    "2023 Clausura": ("Honduras Progreso", f"{_WIKI} (tabela acumulada 2022/23)"),
    "2024 Clausura": ("Vida", _WIKI), "2026 Clausura": ("Victoria", _WIKI),
}
