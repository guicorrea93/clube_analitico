"""Clubes da 2ª divisão paraguaia (par-2): as regras daqui vêm antes das da Copa Paraguay (coleta/par-copa/clubes_copa.py) e da
1ª divisão (coleta/par-1/clubes_par.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de anos.

Times B (reservas) de clubes da 1ª, campeões antes de 1921 ("Nacional (B)", "Cerro Porteño (B)"), entram como "<clube>
(reservas)". Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Paraguai)"; conferido com todos os pacotes e
o banco.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(_AQUI.parent / "par-copa"))
import clubes_copa  # noqa: E402
from rsssf_sul import chave  # noqa: E402

# clubes_copa põe as pastas da par-1 e da par-copa no sys.path: os nomes de módulo (edicoes, explicacoes, ler_rsssf...)
# coincidem com os da par-2; tira as duas depois do import
for _p in [str(_AQUI.parent / "par-1"), str(_AQUI.parent / "par-copa")]:
    while _p in sys.path:
        sys.path.remove(_p)
for _m in ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "conferir", "autores", "campeoes_wiki", "wiki_tabelas"):
    _mod = sys.modules.get(_m)
    if _mod is not None and str(_AQUI) not in str(getattr(_mod, "__file__", "")):
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
ASU = ("Asunción", "Asunción")
# nome de exibição -> (cidade, departamento), pela página do clube ou pela tabela de participantes das temporadas da
# Wikipédia em espanhol; sem cidade quando nenhuma fonte a dá
CLUBES_2: dict[str, tuple[str, str]] = {
    # 1910-1950 (só campeão e vice): clubes que só aparecem nas listas
    "10 de Agosto de San Lorenzo": ("San Lorenzo", "Central"),   # antecessor do Sportivo San Lorenzo (RSSSF)
    "Villa del Salto": SEM, "Vencedor de Luque": ("Luque", "Central"), "Atlético Triunfo": SEM,
    "12 de Octubre de Villa Aurelia": ASU,   # extinto, do bairro Villa Aurelia (Wikipédia); não é o de Itauguá
    "Atlético Sajonia": SEM, "24 de Setiembre de Asunción": ASU,   # do bairro Mburicaó (Wikipédia); não é o de Valle Pucú
    # 2000-2025
    "Sport Barrio Guaraní": ("San Lorenzo", "Central"),   # caiu para a Liga San Lorenzana (RSSSF, 2000)
    "Choré Central": ("Choré", "San Pedro"),
    "Caacupé FBC": ("Caacupé", "Cordillera"), "Paranaense FC": ("Ciudad del Este", "Alto Paraná"),
    "Guaraní de Trinidad": ("Trinidad", "Itapúa"), "Guaraní de Fram": ("Fram", "Itapúa"), "12 de Junio de Villa Hayes": ("Villa Hayes", "Presidente Hayes"),
    "Paraguarí Atlético Club": ("Paraguarí", "Paraguarí"),   # 2026: campeão do Nacional de Interligas 2024-25 (Wikipédia)
}
REGRAS_2: list[tuple[str, str, int, int]] = [
    # 1910-1950
    (r"10 de agosto( de san lorenzo)?", "10 de Agosto de San Lorenzo", 0, 1930), (r"villa del salto", "Villa del Salto", 0, _T),
    (r"vencedor( luque| de luque)?", "Vencedor de Luque", 0, 1930), (r"(club )?atletico triunfo", "Atlético Triunfo", 0, 1930),
    # PAR2-015 (D-29 a): nomes da época de clubes que só trocaram de nome (o nome da época fica nos nomes da fonte, D-03)
    (r"deportivo meilicke", "General Caballero", 0, 1930), (r"atletico sajonia", "Atlético Sajonia", 0, _T),
    (r"24 de sep?tiembre( de asuncion)?", "24 de Setiembre de Asunción", 1930, 1960),
    (r"12 de octubre( de villa aurelia| va)?", "12 de Octubre de Villa Aurelia", 1930, 1960),
    (r"c a l t|calt", "Atlético Corrales", 0, 1935), (r"sastre sport", "Sastre Sport", 0, 1935),
    (r"marte atletico( de luque)?", "Marte Atlético", 0, 1930), (r"asuncion f ?b ?c", "Asunción FBC", 0, 1960),
    (r"deportivo pinoza", "Deportivo Pinozá", 0, _T), (r"general genes( de villa morra)?", "General Genes", 0, 1970),
    (r"fernando de la mora", "Fernando de la Mora", 1930, 1930),   # a lista da Wikipédia linka o Club Fernando de la Mora
    (r"(club )?oriental", "Club Oriental (Paraguai)", 0, _T),
    # 1990-2025: o Cerro Porteño e o Olimpia de Asunción nunca jogaram a 2ª divisão; aqui são o de Presidente Franco e o de Itá
    (r"(club )?(cerro porteno|cerro p|c porteno|cerro pf|cerro puerto franco)( pf| presidente franco| de franco)?", "Cerro Porteño PF", 1990, _T),
    (r"(club )?olimpia( de)?( ita)?", "Olimpia de Itá", 1997, _T),
    (r"12 de octubre( sd| santo domingo)", "12 de Octubre de Santo Domingo", 0, _T),
    (r"12 (de )?octubre", "12 de Octubre de Santo Domingo", 2000, 2000),   # 2000: a tabela da RSSSF dá "12 de Octubre (SD)"
    (r"(club )?guarani( fbc| f b c)?( de)? trinidad|guarani f b c", "Guaraní de Trinidad", 2000, _T),
    (r"(club )?guarani( de)? fram", "Guaraní de Fram", 2000, _T), (r"(club )?12 de junio( villa hayes)?", "12 de Junio de Villa Hayes", 2000, _T),
    (r"caacupe( fbc| football club)?", "Caacupé FBC", 2000, _T), (r"(club )?chore central", "Choré Central", 0, _T),
    (r"paranaense( fc| futbol club)?", "Paranaense FC", 0, _T),
    (r"(club )?(atletico )?paraguari( atletico club| ac| atletico)?", "Paraguarí Atlético Club", 2020, _T), (r"(sport )?(club )?barrio g(uarani)?", "Sport Barrio Guaraní", 0, _T),
    # o "Benjamín Aceval" da par-copa é o Club Dr. Benjamín Aceval, de Villa Hayes (o único com esse nome na Wikipédia)
    (r"(club )?(dr )?benjamin aceval", "Benjamín Aceval", 0, _T),
    (r"(club )?(sportivo |sp |spvo |svo )?iteno", "Sportivo Iteño", 0, _T),
    (r"(club )?(deportivo |dep |depvo |dvo )?caaguazu", "Deportivo Caaguazú", 2000, _T),
    (r"(dep |depvo |dvo )santani", "Deportivo Santaní", 0, _T), (r"dvo capiata", "Deportivo Capiatá", 0, _T),
    (r"(spvo |svo )san lorenzo", "Sportivo San Lorenzo", 0, _T), (r"spvo carapegua", "Sportivo Carapeguá", 0, _T),
    (r"(fdo|f) (de la )?mora", "Fernando de la Mora", 0, _T), (r"(g|gen) caballero( zc)?", "General Caballero", 0, _T),
    (r"(pdte )?hayes", "Presidente Hayes", 0, _T), (r"r plate", "River Plate de Asunción", 0, _T),
    (r"sp colombia", "Sport Colombia", 0, _T), (r"2 mayo|sportivo 2 de mayo", "2 de Mayo", 0, _T),
    (r"tres de febrero", "3 de Febrero", 0, _T), (r"guairena|guariena", "Guaireña", 0, _T),
    (r"22 de sep?tiembre( enc| encarnacion)?", "22 de Setiembre de Encarnación", 2000, _T),
    (r"29 de sep?tiembre", "29 de Setiembre", 2000, _T), (r"(r i )?3 corrales", "R.I. 3 Corrales", 0, _T),
    (r"atyra( fc| f c| futbol club)?", "Atyrá FC", 0, _T),
    (r"(club )?cristobal colon( n| nemby)?", "Cristóbal Colón de Ñemby", 2010, _T),
    (r"(deportivo )?liberacion", "Liberación", 0, _T), (r"(club )?fulgencio yegros( nemby)?", "Fulgencio Yegros", 0, _T),
    (r"(club general )?martin ledesma", "Martín Ledesma", 0, _T),
    (r"silvio pett?irossi asuncion|pettirossi as", "Silvio Pettirossi", 0, _T),
    (r"(silvio )?pett?irossi \(?enc(arnacion)?\)?", "Pettirossi de Encarnación", 0, _T),
]
CLUBES = {**clubes_copa.CLUBES, **CLUBES_2}
assert all(e in CLUBES for _, e, _, _ in REGRAS_2), [e for _, e, _, _ in REGRAS_2 if e not in CLUBES]


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    nome = re.sub(r"\{\{.*$", "", nome).strip()
    nome = nome.replace("&nbsp;", " ").strip()
    nome = re.sub(r"\s*\[[^\]]*\]$", "", nome).strip()
    nome = nome.split("|")[-1].strip()   # link inteiro da Wikipédia: vale o texto mostrado
    reservas = bool(re.search(r"\((II|2|B)\)\s*$|\s(II|B)$", nome))
    if reservas:
        nome = re.sub(r"\s*\((II|2|B)\)\s*$|\s+(II|B)$", "", nome).strip()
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
