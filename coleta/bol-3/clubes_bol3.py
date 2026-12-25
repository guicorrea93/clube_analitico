"""Clubes do 3º nível boliviano (bol-3, Copa Bolivia 2012-2016): os da bol-2 (coleta/bol-2/clubes_bol2.py, que já inclui a
bol-1) mais os que só jogaram o 3º nível. As regras daqui vêm antes e casam o nome inteiro, por faixa de anos: primeiro com
o que vem entre parênteses ("Universitario (Trinidad)"), depois sem ele.

A Copa Bolivia junta os vices departamentais: nomes iguais em departamentos diferentes ("Universitario"). Quando a página
escreve só o nome, o leitor põe o departamento pelo grupo (CONTEXTO_3, abaixo; depois o da bol-2).
Nome único no mundo (plano de coleta): cidade antes; sem cidade, o departamento; conferido com todos os pacotes e o banco.
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
from rsssf_sul import chave  # noqa: E402

# a bol-2 tem módulos com os mesmos nomes dos daqui: o clubes_bol2 entra pelo caminho do arquivo; a limpeza de módulos dele
# tiraria os daqui em importação (guardados e devolvidos)
_MODS = ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "wiki_tabelas", "conferir", "autores", "campeoes_wiki")
_daqui = {m: sys.modules[m] for m in _MODS if m in sys.modules}
_spec = importlib.util.spec_from_file_location("clubes_bol2", _AQUI.parent / "bol-2" / "clubes_bol2.py")
clubes_bol2 = importlib.util.module_from_spec(_spec)
sys.modules["clubes_bol2"] = clubes_bol2
_spec.loader.exec_module(clubes_bol2)
sys.modules.update(_daqui)
for _p in list(sys.path):
    if Path(_p).name in ("bol-1", "bol-2"):
        sys.path.remove(_p)
for _m in _MODS:
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
BE, PA, LP, OR, CB, CH, PT, TJ, SC = (clubes_bol2.BE, clubes_bol2.PA, clubes_bol2.LP, clubes_bol2.OR, clubes_bol2.CB,
                                      clubes_bol2.CH, clubes_bol2.PT, clubes_bol2.TJ, clubes_bol2.SC)
# nome de exibição -> (cidade, departamento)
# (cidade e departamento: a tabela de equipes das páginas "Copa Bolivia <ano>" da Wikipédia em espanhol)
# Identidade (decisões da coleta, 22/12/2026):
# - "San José de Pailón" (Santa Cruz) não é o San José (Oruro) da bol-1;
# - "San Joaquín" de 2013 (vice do Interprovincial, Guayaramerín) é o Club San Joaquín de Guayaramerín, não o San Joaquín
#   Gota de Oro da bol-2 (a Wikipédia tem um artigo para cada);
# - "Universitario" sem cidade: o de Pando em 2012 (Cobija), o de Cochabamba no grupo A de 2013 e o do Beni (Trinidad) no
#   grupo B (CONTEXTO_3);
# - "Nacional Emilio Alave" é o Emilio Alave;
# - "Enrique Happ Real Trópico" (2012) é o Real Trópico de Entre Ríos, que comprou a franquia da Escuela de Fútbol Enrique
#   Happ (Cochabamba): outro clube pela D-29 a 2 (BOL3-002, 23/12/2026; a regra está no clubes_bol2);
# - "Scara" e "Escara" são o Deportivo Escara da bol-2 (D-209 A, 23/12/2026: mesmo município e mesma associação, nomes que só
#   diferem no "Deportivo").
CLUBES_3: dict[str, tuple[str, str]] = {
    "San José de Pailón": ("Pailón", SC), "San Joaquín de Guayaramerín": ("Guayaramerín", BE),
    "San Juan de San Miguel de Velasco": ("San Miguel de Velasco", SC),
    "Deportivo Tiluchi": ("Trinidad", BE), "Felipe Hartmann": ("Porco", PT),
}
REGRAS_3: list[tuple[str, str, int, int]] = [
    (r"san jose de pailon", "San José de Pailón", 0, _T),
    (r"san joaquin( guayaramerin)?", "San Joaquín de Guayaramerín", 2013, 2013),
    (r"e?scara", "Deportivo Escara", 0, _T), (r"san juan", "San Juan de San Miguel de Velasco", 2014, 2014),
    (r"(deportivo|dvo) tiluchi", "Deportivo Tiluchi", 0, _T), (r"felipe hartmann", "Felipe Hartmann", 0, _T),
    (r"dvo kivon", "Deportivo Kivón", 0, _T), (r"guarani de sucre", "Guaraní de Sucre", 0, _T),
    (r"(nacional )?emilio alave", "Emilio Alave", 0, _T), (r"enrique happ( real tropico)?", "Real Trópico", 2012, _T),
    (r"universitario pando", "Universitario de Pando", 0, _T),
]
# (temporada, grupo ou fase) -> grafia da página -> grafia com o departamento
CONTEXTO_3: dict[tuple[str, str], dict[str, str]] = {
    ("2012", "*"): {"Universitario": "Universitario (Pando)"},
    ("2013", "A"): {"Universitario": "Universitario (Cochabamba)"},
    ("2013", "B"): {"Universitario": "Universitario (Trinidad)"},
}
CLUBES = clubes_bol2.CLUBES
CLUBES.update(CLUBES_3)
assert all(e in CLUBES for _, e, _, _ in REGRAS_3), [e for _, e, _, _ in REGRAS_3 if e not in CLUBES]
_RESERVA = clubes_bol2._RESERVA
CONTEXTO = clubes_bol2.CONTEXTO


def contexto(temporada: str, chave_ctx: str, nome: str) -> str:
    """Grafia com o departamento para um nome genérico ("Universitario" no grupo B de 2013 -> "Universitario (Trinidad)")."""
    for k in (chave_ctx, "*"):
        if nome in CONTEXTO_3.get((temporada, k), {}):
            return CONTEXTO_3[(temporada, k)][nome]
    return clubes_bol2.contexto(temporada, chave_ctx, nome)


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    limpo = re.sub(r"\{\{.*$", "", nome).strip()
    limpo = re.sub(r"\s*\[[^\]]*\]$", "", limpo).strip()
    limpo = limpo.split("|")[-1].strip()
    sem = re.sub(r"\s*\([^)]*\)$|\*+$", "", limpo).strip()
    for n in dict.fromkeys((limpo, sem)):
        k = re.sub(r" ([fsc]) c\b", r" \1c", re.sub(r"\s+", " ", chave(n)).strip())
        for rx, exib, a0, a1 in REGRAS_3:
            if a0 <= ano <= a1 and re.fullmatch(rx, k):
                return exib
    return clubes_bol2.clube(limpo, ano, cidade)
