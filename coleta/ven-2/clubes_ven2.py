"""Clubes da 2ª divisão venezuelana (ven-2): as regras daqui vêm antes das da Copa Venezuela (coleta/ven-copa/clubes_copa.py) e
da 1ª divisão (coleta/ven-1/clubes_ven.py), que valem para os clubes que já estão nelas. Casam o nome inteiro, por faixa de anos.

Times reservas de clubes da 1ª ("Deportivo Táchira B", "Caracas FC B", "Caracas \"B\"") entram como clube à parte,
"<clube> (reservas)", como na 2ª divisão argentina e na colombiana.
Nome único no mundo (plano de coleta): cidade antes; sem cidade, "(Venezuela)"; conferido com todos os pacotes e o banco.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

_AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(_AQUI.parent / "comum-sulamerica"))
sys.path.insert(0, str(_AQUI.parent / "ven-copa"))
import clubes_copa  # noqa: E402
from rsssf_sul import chave  # noqa: E402

# clubes_copa põe a pasta da ven-1 no sys.path: os nomes de módulo (edicoes, explicacoes, ler_rsssf...) coincidem com os da
# ven-2; tira as duas depois do import
for _p in [str(_AQUI.parent / "ven-1"), str(_AQUI.parent / "ven-copa")]:
    while _p in sys.path:
        sys.path.remove(_p)
for _m in ("edicoes", "explicacoes", "ler_rsssf", "wikipedia_jogos", "conferir", "autores"):
    _mod = sys.modules.get(_m)
    if _mod is not None and Path(getattr(_mod, "__file__", "") or ".").resolve().parent != _AQUI:
        del sys.modules[_m]

SEM = ("", "")
_T = 2100
# nome de exibição -> (cidade, estado): clubes que só jogaram a 2ª divisão (cidade pela tabela da RSSSF, "[Maracay]", ou
# pela tabela de clubes da página da temporada da Wikipédia em espanhol). Identidade como na ven-1 (clubes_ven.py): nome
# novo na mesma cidade é o mesmo clube; licença comprada ou mudança de cidade é outro clube. Pelas notas da RSSSF:
# Academia Rey virou Barquisimeto SC (2025, mesma cidade: um clube, com o nome atual); o CD Iberoamericano (Puerto Ordaz)
# virou AC Minervén Bolívar em 2007/08 e a EF San Tomé virou América FC, em Barcelona (ficam separados); o Guaros de Lara
# comprou a licença do UPEL Nacional e o Atlético El Vigía, a do Deportivo ItalMaracaibo (separados); o Deportivo Maracaibo
# virou o time B do Unión Atlético Maracaibo em 2006/07 (fica separado do UA Maracaibo); o "F.A. El Vigía" de 2017-2018 é
# a Fundación Atlético El Vigía, o Atlético El Vigía (mesmo artigo da Wikipédia); o Titanes de Guanare mudou para
# Maracaibo em 2021 ("Titanes FC Maracaibo" na RSSSF): um clube só; CIV FC = Centro Ítalo Venezolano (SD Centro Ítalo).
CLUBES_2: dict[str, tuple[str, str]] = {
    "Atlético El Piñal": ("El Piñal", "Táchira"), "Atlético La Victoria": ("San Mateo", "Aragua"),
    "Atlético Barinas": ("Barinas", "Barinas"), "Atlético Ávila": ("Caracas", "Distrito Capital"),
    "Barquisimeto SC": ("Barquisimeto", "Lara"), "Iberoamericano FC": ("Puerto Ordaz", "Bolívar"),
    "Club Atlético Táchira": ("", "Táchira"), "Deportivo Aragua": ("", "Aragua"), "Deportivo Gulima": SEM,
    "Deportivo Maracaibo": ("Maracaibo", "Zulia"), "Diorca Oriente": ("San Tomé", "Anzoátegui"),
    "EF San Tomé": ("San Tomé", "Anzoátegui"), "FA San Cristóbal": ("San Cristóbal", "Táchira"),
    "La Trinidad (Venezuela)": ("Maracay", "Aragua"), "Nueva Esparta FC": ("Pampatar", "Nueva Esparta"),
    "UD Aragua de Maturín": ("Aragua de Maturín", "Monagas"),
    "UD Marítimo": ("Caracas", "Distrito Capital"), "Unión Deportivo Carabobo": ("Valencia", "Carabobo"),
    "Unión Deportivo Falcón": ("", "Falcón"), "UPEL Andina": ("Rubio", "Táchira"), "UPEL Nacional": ("Colón", "Táchira"),
    "Caracas FC (reservas)": ("Caracas", "Distrito Capital"),
    # vices da lista da RSSSF (1979-1985): o Atlético Portuguesa tem artigo próprio na Wikipédia em espanhol (não é o
    # Portuguesa FC); o vice de 1980 é o "Unión Deportiva Valera" na RSSSF (a Wikipédia dá a Unión Deportiva Lara)
    "Atlético Portuguesa": ("", "Portuguesa"), "Unión Deportiva Valera": ("Valera", "Trujillo"),
}
# (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano); a primeira que casa vale. A chave vem sem a
# cidade entre parênteses da RSSSF ("UA El Vigía (El Vigía)") e com "F. C." / "S. C." juntos ("fc", "sc")
REGRAS_2: list[tuple[str, str, int, int]] = [
    # o Caracas FC jogou a 1ª divisão em todas essas temporadas: na 2ª, "Caracas" e "Caracas FC" sem o "B" (2001/02, jogos
    # soltos de 2002/03 a 2008/09) são o time B
    (r"caracas( fc)?", "Caracas FC (reservas)", 2000, 2011),
    (r"academia anzoategui", "Anzoátegui FC", 2020, _T),
    (r"academia (de )?puerto cabello", "Academia Puerto Cabello", 0, _T),
    (r"angostura( fc)?", "Angostura FC", 0, _T),
    (r"atl(etico)? nacional", "Atlético Nacional (Venezuela)", 0, _T),
    (r"atletico guanare( fc)?", "Atlético Guanare", 0, _T),
    (r"(union )?atletico piar( fc)?", "Unión Atlético Piar", 0, _T),
    (r"atl(etico)? varyna( cf)?", "Atlético Varyná", 0, _T),
    (r"bolivar( sc)?", "Bolívar SC", 2020, _T),
    (r"(c a|ca|club atletico|atletico) furrial", "Atlético Furrial", 0, _T),
    (r"(cd )?iberoamericano( fc)?", "Iberoamericano FC", 0, _T),
    (r"chico de guayana( fc)?", "Chicó de Guayana", 0, _T),
    (r"(club deportivo|cd) san antonio", "Deportivo San Antonio", 0, _T),
    (r"dep(ortivo)? (aragua|araguna)", "Deportivo Aragua", 1990, 1996),
    (r"de?po?r?tivo jbl (de |del )?zulia", "Deportivo JBL Zulia", 0, _T),
    (r"deportivo maracaibo", "Deportivo Maracaibo", 0, _T),
    # VEN2-007 (parte 3b): o Deportivo Miranda (2023 em diante) é o Deportivo Italia renomeado (Wikipédia es, "Deportivo
    # Miranda Fútbol Club": fundado em 1948 em Caracas como Deportivo Italia, levado a Petare, Miranda, em 2010, "Deportivo
    # Petare", e "Deportivo Miranda" em 2023, com sede em Los Teques): um cadastro só (D-29 a), o da ven-1
    (r"miranda", "Deportivo Italia", 2020, _T), (r"deportivo miranda( fc)?", "Deportivo Italia", 0, _T),
    (r"dvo metropolitano", "Deportivo Metropolitano", 0, _T),
    (r"dynamo( puerto)?( fc)?", "Dynamo Puerto", 0, _T),
    (r"(ef|escuela de futbol)( de)? sant?o? tome", "EF San Tomé", 0, _T),
    (r"estudiantes de caroni( fc)?", "Estudiantes de Caroní", 0, _T),
    (r"f a el vigia( fc)?", "Atlético El Vigía", 0, _T),
    (r"(fa )?san cristobal", "FA San Cristóbal", 2001, 2002),
    (r"falcon", "Héroes de Falcón", 2020, _T), (r"heroes del? falcon( fc)?", "Héroes de Falcón", 0, _T),
    (r"guaros( de lara)?( fc)?", "Guaros de Lara", 0, _T),
    (r"(hdad|hermandad) gallega( fc)?", "Hermandad Gallega", 0, _T),
    (r"la trinidad", "La Trinidad (Venezuela)", 0, _T),
    (r"libertador( fc)?", "Libertador FC", 0, _T),
    (r"maracaibo", "Unión Atlético Maracaibo", 2001, 2002),
    (r"margarita( fc)?", "Margarita FC", 2010, _T),
    (r"nueva esparta( fc)?", "Nueva Esparta FC", 2015, _T),
    (r"petroleros( de anzoategui)?( fc)?", "Petroleros de Anzoátegui", 2010, _T),
    (r"real bolivar( col)?", "Real Bolívar", 0, _T),
    (r"real frontera( sc)?", "Real Frontera", 0, _T),
    (r"(sc )?real anzoategui", "Real Anzoátegui", 0, _T),
    (r"sport club guarani", "SC Guaraní (Venezuela)", 0, _T),
    # 2005/06 e 2006/07: a tabela da RSSSF diz "Sport Zulia FC [Maracaibo]" e os jogos, "Zulia FC" (campeão de 2007/08):
    # o mesmo clube de Maracaibo, com o nome atual
    (r"sport zulia( fc)?", "Zulia FC", 0, _T),
    # 2001/02: os jogos chamam o UA El Vigía (o da tabela) só de "El Vigía"; de 2014 em diante, "El Vigía" é o Atlético El
    # Vigía (Fundación Atlético El Vigía)
    (r"el vigia", "Unión Atlético El Vigía", 2001, 2005), (r"el vigia( fc)?", "Atlético El Vigía", 2014, _T),
    (r"titanes( de guanare| fc| fc maracaibo| fc maracibo)?|tfc maracaibo", "Titanes FC", 0, _T),   # "Maracibo": lista da RSSSF
    (r"atletico portuguesa", "Atlético Portuguesa", 1970, 1990), (r"union deportiva valera", "Unión Deportiva Valera", 0, _T),
    (r"lara", "Lara FC", 2009, 2011),   # 2009/10: "Lara" na ficha da Wikipédia (o artilheiro Jorge Ripley) e na RSSSF
    (r"fund(acion)? cesarger( fc)?", "Fundación Cesarger", 0, _T), (r"tuc( de)? amazonas", "Tucanes de Amazonas", 0, _T),
    (r"sport maritimo", "CS Marítimo", 1980, 1990), (r"union deportivo lara", "Unión Deportiva Lara", 1986, 2002),
    (r"(u a|ua|union atletico) falcon", "Unión Atlético Falcón", 0, _T),
    (r"(ua|union atletico) el vigia( fc)?", "Unión Atlético El Vigía", 0, _T),
    (r"ucla( fc)?", "UCLA FC", 0, _T),
    (r"ud aragua( de)? maturin", "UD Aragua de Maturín", 0, _T),
    (r"(ud|union deportivo) falcon", "Unión Deportivo Falcón", 0, _T),
    (r"ud maritimo", "UD Marítimo", 0, _T),
    (r"(union atletico|ua) aragua", "UA Aragua", 0, _T),
    (r"union deportivo carabobo", "Unión Deportivo Carabobo", 0, _T),
    (r"upel andina( fc)?", "UPEL Andina", 0, _T), (r"upel nacional( fc)?", "UPEL Nacional", 0, _T),
    (r"yaracuy( fc)?", "Yaracuy FC", 0, _T),
    (r"academia rey( fc)?|barquisimeto( sc| sport club)?", "Barquisimeto SC", 2016, _T),
    (r"(atletico )?avila( fc)?", "Atlético Ávila", 0, _T),
    (r"(club )?atletico barinas", "Atlético Barinas", 0, _T),
    (r"club atletico tachira", "Club Atlético Táchira", 0, _T),
    (r"dep(ortivo)? gulima", "Deportivo Gulima", 0, _T),
    (r"diorca oriente", "Diorca Oriente", 0, _T),
    (r"atletico el pinal", "Atlético El Piñal", 0, _T),
    (r"atletico la victoria", "Atlético La Victoria", 0, _T),
    (r"civ( fc)?", "SD Centro Ítalo", 0, _T),
]
CLUBES = {**clubes_copa.CLUBES, **CLUBES_2}
for _x in ("Trujillanos", "Mineros de Guayana", "Zamora FC"):   # times B escritos sem o "B" (edicoes._RESERVAS)
    CLUBES.setdefault(f"{_x} (reservas)", CLUBES[_x])
assert all(e in CLUBES for _, e, _, _ in REGRAS_2), [e for _, e, _, _ in REGRAS_2 if e not in CLUBES]

_RESERVA = re.compile(r"^(.*?\S)\s+(?:\"B\"|'B'|B|II)$")


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    nome = re.sub(r"\{\{.*$", "", nome).strip()
    nome = re.sub(r"\s*\[[^\]]*\]$", "", nome).strip()   # notas grudadas no nome
    nome = nome.split("|")[-1].strip()   # link inteiro da Wikipédia: vale o texto mostrado
    nome = re.sub(r"\s*\([^)]*\)$|\*+$", "", nome).strip()   # cidade da RSSSF ("UA El Vigía (El Vigía)") e chamada ("F.C.*")
    if m := _RESERVA.match(nome):   # "Deportivo Táchira B", "Caracas \"B\"", "UA Táchira II": reservas
        x = clube(m.group(1), ano)
        if x is None:
            return None
        x = x if x.endswith(" (reservas)") else f"{x} (reservas)"
        CLUBES.setdefault(x, CLUBES.get(x[: -len(" (reservas)")], SEM))
        return x
    k = re.sub(r"\s+", " ", chave(nome)).strip()
    k = re.sub(r" ([fsc]) c$", r" \1c", k)   # "F. C.", "S. C.", "C. F." juntos
    for rx, exib, a0, a1 in REGRAS_2:
        if a0 <= ano <= a1 and re.fullmatch(rx, k):
            return exib
    return clubes_copa.clube(nome, ano)
