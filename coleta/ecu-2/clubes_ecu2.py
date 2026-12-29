"""Clubes da 2ª divisão equatoriana (ecu-2): as regras daqui vêm antes das da Copa Ecuador (coleta/ecu-copa/clubes_copa.py) e da
1ª divisão (coleta/ecu-1/clubes_ecu.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de anos.

Times filiais de clubes da 1ª (o Independiente Juniors, do Independiente del Valle, vice em 2022) entram como clube à parte.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Equador)"; conferido com todos os pacotes e o banco.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(_AQUI.parent / "ecu-copa"))
import clubes_copa  # noqa: E402
from rsssf_sul import chave  # noqa: E402

# clubes_copa põe as pastas da ecu-1 e da ecu-copa no sys.path: os nomes de módulo (edicoes, explicacoes, ler_rsssf...)
# coincidem com os da ecu-2; tira as duas depois do import
for _p in [str(_AQUI.parent / "ecu-1"), str(_AQUI.parent / "ecu-copa")]:
    while _p in sys.path:
        sys.path.remove(_p)
for _m in ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "conferir", "autores", "campeoes_wiki"):
    _mod = sys.modules.get(_m)
    if _mod is not None and str(_AQUI) not in str(getattr(_mod, "__file__", "")):
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
# nome de exibição -> (cidade, província), pelo artigo da Wikipédia em espanhol linkado nas páginas de temporada. Puerto Quito
# é o Atlético Santo Domingo (mudou de nome); River Plate Ecuador é o Guayaquil City (como na ecu-1); Centro Juvenil
# Deportivo é o Juvenil de Esmeraldas; UDJ é a UD Juvenil (Quinindé).
CLUBES_2: dict[str, tuple[str, str]] = {
    "9 de Octubre de Manta": ("Manta", "Manabí"),
    "Colón de Portoviejo": ("Portoviejo", "Manabí"), "Municipal Cañar": ("Cañar", "Cañar"),
    "UT Cotopaxi": ("Latacunga", "Cotopaxi"), "Grecia de Chone": ("Chone", "Manabí"), "Atlético Audaz": ("Machala", "El Oro"),
    "Ferroviarios de Durán": ("Durán", "Guayas"), "Rocafuerte FC": ("Guayaquil", "Guayas"), "Valle del Chota": ("Ibarra", "Imbabura"),
    "Liga Deportiva Estudiantil": ("Guayaquil", "Guayas"), "Tungurahua SC": ("Ambato", "Tungurahua"),
    "UT Equinoccial": ("Quito", "Pichincha"),
    # ECU2-006 (parecer de 23/12/2026, parte 3b): província pela bandeira e pela vaga da associação provincial nas páginas da
    # Segunda Categoría da Wikipédia em espanhol (data/coleta/ecu-2/wikipedia/): El Globo e Abdón Calderón de Tungurahua
    # (es_1987-seg:1006 e :95; es_1984-seg:838), San Pedro de Pichincha (es_1987-seg:1004 e :91), Palestino de Riobamba
    # (artigo "Palestino Fútbol Club (Riobamba)", campeão da Segunda Categoría de Chimborazo, es_1971:972); El Globo em
    # Ambato ("El Globo [Ambato]" na tabela de 2003 da RSSSF, ecua03; o mesmo artigo "Club Social y Deportivo El Globo" em
    # 1987 e em 2024, es_2024 da ecu-3:430). A cidade do Abdón Calderón, do San Pedro e do Estudiantes del Guayas fica vazia
    # (nenhuma fonte baixada diz; o San Pedro de 2003 da ecu-3 é de Cayambe, mas sem prova de que é o mesmo clube)
    "El Globo (Equador)": ("Ambato", "Tungurahua"), "Abdón Calderón (Equador)": ("", "Tungurahua"),
    "San Pedro (Equador)": ("", "Pichincha"),
    "Estudiantes del Guayas": ("", "Guayas"), "Palestino (Equador)": ("Riobamba", "Chimborazo"),
    # 2026 (ECU2-007): duas vagas compradas, clubes novos pela regra do plano 2.2. O Atlético FC ("Atlético Rojiblanco") comprou
    # o Atlético Vinotinto e foi para Guayaquil; a Sociedad Deportivo Santo Domingo comprou o Vargas Torres (de Esmeraldas)
    "Atlético Rojiblanco": ("Guayaquil", "Guayas"),
    "Sociedad Deportivo Santo Domingo": ("Santo Domingo", "Santo Domingo de los Tsáchilas"),
}
REGRAS_2: list[tuple[str, str, int, int]] = [
    # D-29 f (04/12/2026; ECU2-003): o "9 de Octubre" da Segunda de 1988 é o de Manta, cuja franquia virou o Delfín em 1989
    (r"(club deportivo )?(9|nueve) de octubre( de manta| m)?", "9 de Octubre de Manta", 1988, 1988),   # "9 de Octubre(M)"
    (r"(club deportivo )?atletico audaz", "Atlético Audaz", 0, _T), (r"brasilia", "Brasilia (Equador)", 0, _T),
    (r"(c d )?espoli", "Espoli", 0, _T), (r"calvi( f c| fc)?", "Calvi", 0, _T), (r"(centro deportivo )?olmedo", "Olmedo", 0, _T),
    (r"chacaritas?", "Chacaritas", 0, _T), (r"(club deportivo )?macara", "Macará", 0, _T),
    (r"(club deportivo )?politecnico", "Politécnico", 0, _T),
    (r"(club deportivo )?univ?e?r?sidad catolica( \(?ecuador\)?)?|univesidad catolica", "Universidad Católica de Quito", 0, _T),
    (r"(club social y deportivo )?brasil", "Brasil de Ambato", 0, _T),
    (r"(club sport )?norte ?america", "Norte América", 0, _T), (r"(club )?valle del chota", "Valle del Chota", 0, _T),
    (r"colon( fc)?", "Colón de Portoviejo", 2008, _T), (r"dep(ortivo)? ?azog(u|ue)[sz]", "Deportivo Azogues", 0, _T),
    (r"depop?rtivo saquisili", "Deportivo Saquisilí", 0, _T), (r"el globo", "El Globo (Equador)", 0, _T),
    (r"estudiantes del guayas", "Estudiantes del Guayas", 0, _T), (r"fer+oviarios", "Ferroviarios de Durán", 0, _T),
    (r"grecia", "Grecia de Chone", 0, _T), (r"green cross", "Green Cross", 0, _T),
    (r"independ(iente)? jose teran", "Independiente del Valle", 0, _T), (r"lde|liga deportiva estudiantil", "Liga Deportiva Estudiantil", 0, _T),
    (r"ldu", "LDU de Portoviejo", 2000, 2000),   # 2000: a LDU da Serie B é a de Portoviejo (tabela "LDU [Portoviejo]")
    (r"ldu ?c", "LDU de Cuenca", 0, _T), (r"ldu ?l", "LDU de Loja", 0, _T), (r"(ldu ?p|l d u de portoviejo|liga deportiva universitaria de portoviejo)",
     "LDU de Portoviejo", 0, _T), (r"ldu ?q", "LDU de Quito", 0, _T),
    (r"(mpal|municipal)( de)? canar", "Municipal Cañar", 0, _T), (r"musc?huc runa", "Mushuc Runa", 0, _T),
    (r"palestino", "Palestino (Equador)", 0, _T), (r"petrorelo|petrolero", "Esmeraldas Petrolero", 0, _T),
    (r"puerto quito", "Atlético Santo Domingo", 0, _T),
    (r"river plate( ec| ecuador)?", "Guayaquil City", 2007, _T), (r"rocafuerte( f c| fc)?", "Rocafuerte FC", 0, _T),
    (r"s d aucas", "Aucas", 0, _T), (r"san pedro", "San Pedro (Equador)", 0, _T), (r"santa rita", "Santa Rita de Vinces", 0, _T),
    (r"santos", "Santos de El Guabo", 0, _T), (r"(tungurahua|tngurahua)( sc| sporting club)?", "Tungurahua SC", 0, _T),
    (r"tecnico universitar(io)?", "Técnico Universitario", 0, _T),
    (r"u ?t ?c|ut( de)? cotopaxi|universidad tecnica de cotopaxi", "UT Cotopaxi", 0, _T),
    (r"u ?t ?e|ut equinoccial|universidad tecnologica equinoccial", "UT Equinoccial", 0, _T),
    (r"udj", "UD Juvenil", 0, _T), (r"abdon calderon", "Abdón Calderón (Equador)", 0, _T),
    (r"delfin( sporting club| s c)?", "Delfín", 0, _T),
    (r"centro juvenil( deportivo)?( de esmeraldas)?", "Juvenil de Esmeraldas", 0, _T),
    (r"union deportiva valdez", "UD Valdez", 0, _T),
    (r"atletico rojiblanco( f(utbol)? ?c(lub)?)?( c)?|atletico f ?c", "Atlético Rojiblanco", 2026, _T),
    (r"(sociedad )?(deportivo )?santo domingo", "Sociedad Deportivo Santo Domingo", 2026, _T),
]
CLUBES = {**clubes_copa.CLUBES, **CLUBES_2}
assert all(e in CLUBES for _, e, _, _ in REGRAS_2), [e for _, e, _, _ in REGRAS_2 if e not in CLUBES]


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido). Com `cidade` (a tabela de 2000 dá
    "Deportivo [Quevedo]", "LDU [Portoviejo]"), o nome genérico se resolve pela cidade."""
    if cidade and re.fullmatch(r"(?i)deportivo|ldu|liga", nome.strip()):
        for cand in (f"{nome.strip()} {cidade}", f"{nome.strip()} de {cidade}"):
            if (x := clube(cand, ano)):
                return x
    nome = re.sub(r"\{\{.*$", "", nome).strip()
    nome = nome.replace("&nbsp;", " ").strip()
    nome = re.sub(r"\s*\[[^\]]*\]$", "", nome).strip()
    nome = nome.split("|")[-1].strip()   # link inteiro da Wikipédia: vale o texto mostrado
    reservas = bool(re.search(r"\((II|2)\)\s*$|\bII$", nome))
    if reservas:
        nome = re.sub(r"\s*\((II|2)\)\s*$|\s+II$", "", nome).strip()
    k = re.sub(r"\s+", " ", chave(nome)).strip()
    x = None
    for rx, exib, a0, a1 in REGRAS_2:
        if a0 <= ano <= a1 and re.fullmatch(rx, k):
            x = exib
            break
    else:
        x = clubes_copa.clube(nome, ano)
    if x and reservas:
        x = f"{x} (reservas)"
        CLUBES.setdefault(x, CLUBES.get(x[: -len(" (reservas)")], SEM))
    return x
