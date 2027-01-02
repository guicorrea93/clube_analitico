"""Junta as fontes do Campeonato Capixaba (1ª divisão) e grava o pacote em data/coleta/bra-es-1/pacote/ e o relatório em
docs/coleta/bra-es-1.md. Mesmo método do Acreano (coleta/bra-ac-1/importar.py, de onde este foi copiado; ele veio do
Rondoniense, do Sul-Mato-Grossense, do Sergipano e do Maranhense).

Fontes: RSSSF Brasil (tablesae/es{ano}.htm, 69 edições de 1932 a 2026: jogos, fases, grupos, datas e autores; as tabelas
publicadas são a conferência); ogol (calendário de 2006 a 2026 e o código de cada clube, que dá a identidade; confere
placares e completa jogos); Futebol Nacional (edicoes.FUTEBOL_NACIONAL: 14 edições sem página ou com a página parcial, D-60;
os jogos que a página não traz, JOGOS_DO_FN; as datas que faltam; resumo da competição: terceira lista de campeão e vice);
Wikipédia (lista de campeões, segunda fonte do campeão e do vice).

A edição é a temporada ("1950"); o ano sai de temporada[:4].

Uso: python coleta/bra-es-1/importar.py [temporada ...]     (sem temporada: todas; com temporada, só confere e não grava)
"""
from __future__ import annotations

import csv
import json
import re
import unicodedata
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from difflib import SequenceMatcher
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum"))
sys.path.insert(0, str(AQUI))
import clubes_es1  # noqa: E402
import gols as gols_rsssf  # noqa: E402
import rsssf_es1  # noqa: E402
import datas_corrigidas  # noqa: E402
import punicoes  # noqa: E402
import futebol_nacional  # noqa: E402
import placares_corrigidos  # noqa: E402
import wiki  # noqa: E402
from edicoes import ANOS, NOME_OFICIAL, NOME_PADRAO, PACOTE, PASTA_DADOS, RELATORIO, SLUG  # noqa: E402
from rsssf_es1 import rsssf  # noqa: E402

wiki.PASTA = PASTA_DADOS / "wikipedia"
OGOL = PASTA_DADOS / "ogol"
ESPN = PASTA_DADOS / "espn"
FONTE_RSSSF = "https://rsssfbrasil.com/tablesae/{pagina}"


def fonte_rsssf(temporada) -> str:
    from edicoes import FUTEBOL_NACIONAL, pagina_rsssf
    if str(temporada) in FUTEBOL_NACIONAL:   # D-60: os jogos vêm do Futebol Nacional
        return futebol_nacional.url(PASTA_DADOS, str(temporada))
    return FONTE_RSSSF.format(pagina=pagina_rsssf(str(temporada)))


# --------------------------------------------------------------------------------------------- partidas

@dataclass
class Partida:
    ano: int
    fase: str                 # nome da fase como na fonte (normalizado depois por fase_pt)
    grupo: str
    rodada: int | None
    data: str | None
    mandante: str             # código do clube no ogol
    visitante: str
    gm: int | None
    gv: int | None
    hora: str | None = None
    pen_m: int | None = None
    pen_v: int | None = None
    especial: str = ""
    estadio: str | None = None
    cidade: str | None = None
    publico: int | None = None
    fonte: str = ""
    fonte_id: str = ""
    gols_texto: str = ""
    obs: str = ""
    gols: list[dict] = field(default_factory=list)
    linha: int = 0
    ogol_fase: str = ""
    ogol_placar: tuple | None = None   # placar do mesmo jogo no ogol (conferência)


def _dia(d: str | None) -> int | None:
    try:
        return datetime.strptime(d, "%Y-%m-%d").toordinal() if d else None
    except ValueError:   # "0000-00-00": jogo sem data no ogol
        return None


def _trocar_dia_mes(d: str | None) -> str | None:
    """'2015-01-06' -> '2015-06-01' (a página de 2015 trocou dia e mês quando o dia era até 12)."""
    if not d or not re.match(r"^\d{4}-\d{2}-\d{2}$", d) or int(d[8:]) > 12:
        return None
    return f"{d[:4]}-{d[8:]}-{d[5:7]}"


def _dist(a: str | None, b: str | None) -> int:
    """Dias entre duas datas; 0 quando uma delas falta (não desempata)."""
    x, y = _dia(a), _dia(b)
    return abs(x - y) if x and y else 0


def _sim(a: str, b: str) -> float:
    a, b = clubes_es1.chave(a), clubes_es1.chave(b)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    if a.startswith(b) or b.startswith(a):
        return 0.85
    if rsssf.abreviado(a, b) or rsssf.abreviado(a.replace(".", " "), b):   # "eng beltrao" x "engenheiro beltrao"
        return 0.85
    return SequenceMatcher(None, a, b).ratio()


# código de clube errado no calendário do ogol: (ano, código errado) -> (código certo, motivo)
CORRIGE_OGOL: dict[tuple[str, str], tuple[str, str]] = {
    ("2014", "20122"): ("9783", "o calendário de 2014 do ogol põe o Linhares EC (20122, que não jogava desde 2002) nos jogos do "
                              "Linhares FC (página da RSSSF e Futebol Nacional)"),
}


def ler_ogol(ano: int) -> list[dict]:
    f = OGOL / f"es1_{str(ano).replace(" ", "_")}.json"
    js = json.loads(f.read_text(encoding="utf-8")) if f.exists() and str(ano) not in OGOL_FORA else []
    for o in js:
        if (o.get("data") or "").startswith("0000"):   # o ogol escreve "0000-00-00" para a data desconhecida
            o["data"] = None
        elif o.get("data"):
            a, mes, t = int(o["data"][:4]), int(o["data"][5:7] or 0), int(str(ano)[:4])
            # erro de digitação ("3003-03-16") ou o ano vizinho fora dos meses em que a temporada entra nele (o ano
            # seguinte de julho em diante, o anterior até junho: Carioca 2020 com jogos de jan-fev "2019"; BRARJ1-005)
            if abs(a - t) > 1 or (a == t + 1 and mes >= 7) or (a == t - 1 and 1 <= mes <= 6):
                o["data"] = f"{t}{o['data'][4:]}"
        for lado in ("mandante", "visitante"):
            if (ano, o.get(f"{lado}_id")) in CORRIGE_OGOL:
                novo = CORRIGE_OGOL[(ano, o[f"{lado}_id"])][0]
                o[f"{lado}_id"] = clubes_es1.sem_ogol(novo[3:], inteiro=True) if novo.startswith("rs:") else novo
    return [o for o in js if o["id"] not in OGOL_IGNORAR]


def nomes_ogol(ano: int, og: list[dict]) -> dict[str, set[str]]:
    """Código do clube -> nomes que o ogol usa para ele (no calendário do ano e na ficha)."""
    fs = clubes_es1.fichas()
    saida: dict[str, set[str]] = defaultdict(set)
    for o in og:
        for lado in ("mandante", "visitante"):
            i = o.get(f"{lado}_id")
            if i:
                saida[i].add(o[lado])
                if i in fs:
                    saida[i] |= {fs[i]["curto"], fs[i].get("nome_completo") or ""}
    return saida


# nomes da RSSSF que o casamento automático não acerta (ano, nome) -> código do ogol, com o motivo
NOME_MANUAL: dict[tuple[str, str], tuple[str, str]] = {}


def _nomes(destino: str, *nomes: str) -> dict[str, str]:
    return {n: destino for n in nomes}


# nomes da página -> clube, para os nomes que o casamento pelo calendário do ogol não resolve (antes de 2006 o ogol não
# tem os jogos). Valor: código do ogol, ou "rs:<nome>" para um clube que o ogol não tem (todas as grafias dele num nome
# só). Mesmo clube com outro nome na mesma cidade é o mesmo clube (plano de coleta, 2.2).
NOME_CODIGO: dict[str, str] = {
    # os clubes que o cadastro comum já tem (Séries C e D, Copa do Brasil), com as grafias das páginas e do Futebol Nacional
    # o Rio Branco Atlético Clube (Vitória; "Rio Branco Football Club" até 1941, "(Cariacica)" quando mandava os jogos lá)
    **_nomes("3426", "Rio Branco", "RIU BRANCO", "Rio Branco A.C", "Rio Branco AC", "Rio Branco-ES", "Rio Branco/C",
             "Rio Branco/VTA", "Rio Branco FC"),
    # o Rio Branco Futebol Clube, de Venda Nova do Imigrante
    **_nomes("208784", "Rio Branco (VN)", "Rio Branco/VN", "Rio Branco-VN", "Rio Branco VN", "Rio Branco VNI",
             "Rio Branco/VNI", "Rio Branco F.C", "Rio Branco(VN)"),
    **_nomes("3224", "Desportiva", "Depsortiva", "Desportiva Ferroviária", "A. Desportiva Ferroviária V.R.D",
             "Desportiva Ferroviária V.R.D", "Desportiva Capixaba"),
    **_nomes("3537", "Vitória", "Vitoria", "Victoria", "Vitoria F.C", "Vitória F.C", "Vitória-ES"),
    **_nomes("102019", "Porto Vitória"), **_nomes("3474", "Serra", "Serra F.C"),
    **_nomes("3466", "São Mateus", "A.A São Mateus", "A.A. São Mateus"),
    **_nomes("8451", "CTE/Colatina", "CTE Colatina"), **_nomes("3163", "Cachoeiro"),
    **_nomes("3236", "Estrela do Norte", "Estrela", "E. do Norte", "Est. do Norte", "Estr. do Norte", "Estr.do Norte",
             "Esrela do Norte", "Estrea do Norte", "Estreal do Norte", "Estrela do Noret", "Estrela do Norte F.C"),
    **_nomes("44192", "Real Noroeste", "Real Noroeste F.C"),
    **_nomes("56556", "Atlético Itapemirim", "Atl. Itapemirim", "C. A. Itapemirim", "C.A Itapemirim"),
    **_nomes("9783", "Linhares F.C", "Linhares F. C"),   # 2020 (o "Linhares" sozinho fica em NOME_ANO)
    **_nomes("3090", "Alegrense"), **_nomes("20113", "Ibiraçu"), **_nomes("20128", "Muniz Freire"),
    **_nomes("35176", "Espírito Santo"), **_nomes("3534", "Vilavelhense", "Vilalvelhense"), **_nomes("46824", "Rio Pardo"),
    # as fichas do ogol desta coleta (a fundação da ficha antes dos primeiros jogos de cada um): o Castelo FC (58752, de
    # 1939), o EC Tupy (3503, de 1938, Vila Velha), o Conilon (56557, de 2011, Jaguaré; "Botafogo" em 2013 e 2014, NOME_ANO)
    # e o Clube Atlético Colatinense (15359, de 2005; o AC Colatinense de 1950-1969 é outro)
    **_nomes("58752", "Castelo", "Castelo F. C"), **_nomes("3503", "Tupy", "E.C. Tupy"), **_nomes("56557", "Conilon"),
    **_nomes("15359", "Atlético Colatinense", "Atl.Colatinense", "A. Colatinense"),
    # clubes que o ogol não tem (a cidade, quando a página dá, vai em data/coleta/comum/cidades_rsssf.csv)
    # de Vitória (o campeonato da capital, 1917-1961)
    **_nomes("rs:América", "América"), **_nomes("rs:Americano", "Americano"), **_nomes("rs:Caxias", "Caxias"),
    **_nomes("rs:Santo Antônio", "Santo Antônio"), **_nomes("rs:Floriano", "Floriano"), **_nomes("rs:Moscoso", "Moscoso", "Moscoso FC"),
    **_nomes("rs:Barroso", "Barroso"), **_nomes("rs:Botafogo de Vitória", "Botafogo(V)"), **_nomes("rs:São Cristóvão", "São Christovão"), **_nomes("rs:Tiradentes", "Tiradentes"),
    **_nomes("rs:Bangu", "Bangu"), **_nomes("rs:Uruguaiano", "Uruguaiano", "Uruguayano"), **_nomes("rs:São João", "São João"),
    **_nomes("rs:Viminas", "Viminas"), **_nomes("rs:Vinte de Novembro", "Vinte de Novembro"),
    **_nomes("rs:Centenário", "Centenário"), **_nomes("rs:Vasco da Gama", "Vasco da Gama"),
    **_nomes("rs:Vale do Rio Doce", "Vale do Rio Doce", "VALERIODOCE", "Vale"), **_nomes("rs:Ferroviário", "Ferroviário"),
    **_nomes("rs:União", "União"), **_nomes("rs:Vila Nova", "Vila Nova"),
    # de Vila Velha
    **_nomes("rs:Leopoldina Railway", "Leopoldina"), **_nomes("rs:Atlético de Vila Velha", "Atlético(VV)"),
    **_nomes("rs:Santos de Aribiri", "Santos de Aribiri"),
    # do interior
    **_nomes("rs:Comercial de Castelo", "Comercial(C)"), **_nomes("rs:Comercial de Alegre", "Comercial de Alegre"),
    **_nomes("rs:Comercial de Muqui", "Comercial de Muqui", "Comercial(M)"), **_nomes("rs:Ordem e Progresso", "Ordem e Progresso",
                                                                                  "O. e Progresso"),
    **_nomes("rs:AC Colatinense", "AC Colatinense"), **_nomes("rs:São Silvano", "São Silvano", "AA São Silvano"),
    **_nomes("rs:Ferroviária de João Neiva", "Ferroviária"), **_nomes("rs:Industrial", "Industrial"),
    **_nomes("rs:União Colatinense", "UACEC"), **_nomes("rs:América de Linhares", "América de Linhares"),
    **_nomes("rs:Santos de Barra de São Francisco", "Santos de Barra de São Francisco"),
    **_nomes("rs:CEUNES", "Ceunes", "CEUNES", "Universitário"), **_nomes("rs:III de Maio", "III de Maio"),
    **_nomes("rs:Leão de São Marcos", "Leão de São Marcos", "L. de S. Marcos"), **_nomes("rs:Veneciano", "Veneciano", "Venenciano"),
    **_nomes("rs:Guarapari", "Guarapari", "Guaraparai"),
    **_nomes("rs:Barrense", "Barrense"), **_nomes("rs:Grêmio Santo Agostinho", "Grêmio Santo Agostinho", "G. S. Agostinho"),
    **_nomes("rs:Nacional", "Nacional"), **_nomes("rs:Alfredo Chaves", "Alfredo Chaves"),
    **_nomes("rs:Atlético de Jerônimo Monteiro", "Atlético de Jerônimo Monteiro"),
    **_nomes("rs:Ipiranga de Afonso Cláudio", "Ipiranga de Afonso Cláudio"), **_nomes("rs:Mariano", "Mariano"),
    **_nomes("rs:Mimosense", "Mimosense"), **_nomes("rs:Santa Tereza", "Santa Tereza"),     **_nomes("rs:Santa Maria", "Santa Maria"),
    **_nomes("rs:São Gabriel", "São Gabriel"), **_nomes("rs:Riachuelo", "Riachuelo"),
}
NOME_ANO_SEPARADOS: dict = {}


def _anos(destino: str, motivo: str, anos, *nomes: str) -> dict:
    return {(str(a), n): (destino, motivo) for a in anos for n in nomes}


# nome ambíguo numa temporada: (temporada, nome da página) -> clube (código do ogol ou "rs:<nome>"), com o motivo. O nome
# vale sem acento nem caixa (_nome_ano).
NOME_ANO: dict[tuple[str, str], tuple[str, str]] = {
    # "Rio Branco" sozinho em 2018: o de Venda Nova (o Rio Branco AC não jogou a Série A de 2018; lista de participantes)
    **_anos("208784", "lista de participantes de 2018: só o Rio Branco FC (Venda Nova do Imigrante)", (2018,), "Rio Branco"),
    # "Rio Branco FC" em 2020: o de Venda Nova (em 1932 e no Futebol Nacional até 1941 é o Rio Branco AC)
    **_anos("208784", "página de 2020: \"Rio Branco F.C (Venda Nova do Imigrante) are champions\"", (2020,), "Rio Branco FC"),
    # "América" de 1973 a 1982: o América Futebol Clube de Linhares (listas de participantes de 1974, 1979 e 1980); antes, o
    # América de Vitória
    **_anos("rs:América de Linhares", "AMÉRICA Futebol Clube (Linhares): participantes de 1974, 1979 e 1980",
            range(1973, 1983), "América"),
    # "Atlético" de 1958 e 1959: o Atlético de Vila Velha ("Atlético(VV)" no Futebol Nacional de 1958 e 1969)
    **_anos("rs:Atlético de Vila Velha", "\"Atlético(VV)\" no Futebol Nacional de 1958", (1958, 1959), "Atlético"),
    # "Atlético" de 1991: o Atlético Futebol Clube de Jerônimo Monteiro (participantes de 1991)
    **_anos("rs:Atlético de Jerônimo Monteiro", "Atlético Futebol Clube (Jerônimo Monteiro): participantes de 1991", (1991,),
            "Atlético"),
    # "Atlético" de 2015, 2016 e 2018: o Clube Atlético Itapemirim (participantes)
    **_anos("56556", "Clube ATLÉTICO Itapemirim (Itapemirim): participantes de 2018", (2015, 2016, 2018), "Atlético"),
    # "Comercial" em 1936: o Comercial de Castelo (o campeão do Sul na final estadual); em 1951 (Futebol Nacional), o
    # Comercial Atlético Clube de Alegre (participantes do Futebol Nacional de 1951, o mesmo código de 1994, 1995 e 2000;
    # pesquisa de 23/12/2026, decisão do Guilherme)
    **_anos("rs:Comercial de Castelo", "SC Comercial (Castelo), campeão do Sul (página de 1936)", (1936,), "Comercial"),
    **_anos("rs:Comercial de Alegre", "Comercial Atlético Clube (Alegre): participantes do Futebol Nacional de 1951",
            (1951,), "Comercial"),
    # "Comercial" de 1991 a 1999: o Comercial Atlético Clube de Alegre (participantes de 1991, 1994, 1997 e 1999); em 2000, o
    # de Muqui ("Comercial (Muqui)", participantes de 2000)
    **_anos("rs:Comercial de Alegre", "Comercial Atlético Clube (Alegre): participantes de 1991, 1994, 1997 e 1999",
            range(1991, 2000), "Comercial"),
    **_anos("rs:Comercial de Muqui", "\"Comercial (Muqui)\": participantes de 2000", (2000,), "Comercial"),
    # "Santos" de 1942: o Santos de Aribiri (D-190 A: o Futebol Nacional de 1942 dá "Santos de Aribiri", com o mesmo código
    # de clube do de 1963 e 1964; a lista de participantes da página diz "SANTOS FUTEBOL CLUBE (VITÓRIA)"); de 1970 a 1993,
    # o de Barra de São Francisco (participantes)
    **_anos("rs:Santos de Aribiri", "D-190 A: o Futebol Nacional de 1942 dá \"Santos de Aribiri\" (o mesmo clube de 1963 e "
            "1964); a página diz \"SANTOS FUTEBOL CLUBE (VITÓRIA)\"", (1942,), "Santos"),
    **_anos("rs:Santos de Barra de São Francisco", "Santos Futebol Clube (Barra de São Francisco): participantes de 1970, "
            "1977 e 1979", range(1970, 1994), "Santos"),
    # "Capixaba" em 1997: o Sport Club Capixaba, de Guaçuí (participantes), o Capixaba Sport Club do ogol (43253, de Guaçuí,
    # fundado em 1917), o mesmo de 2025 e 2026
    **_anos("43253", "Sport Club Capixaba (Guaçuí): participantes de 1997; a ficha do ogol (43253) é de Guaçuí, de 1917",
            (1997,), "Capixaba"),
    # "Nova Venécia" de 1992 a 1995: a Associação Atlética Nova Venécia (participantes de 1994 e 1995); em 2002 e 2003, o SE
    # Veneciano com a inscrição da AA Nova Venécia na federação (nota das páginas de 2002 e 2003: "actually SE Veneciano are
    # the participants"; a página de 2002 escreve "Venenciano" em três jogos do mesmo clube)
    **_anos("rs:AA Nova Venécia", "Associação Atlética Nova Venécia: participantes de 1994 e 1995", range(1992, 1996),
            "Nova Venécia"),
    **_anos("rs:Veneciano", "páginas de 2002 e 2003: \"actually SE Veneciano are the participants, but using the entry in the "
            "FA as AA Nova Venécia\"", (2002, 2003), "Nova Venécia"),
    # "Vilavelhense" de 1940 a 1945: o Vilavelhense Futebol Clube de Vila Velha daquela época (participantes de 1940, 1942 e
    # 1945), não o do ogol (3534, fundado em 26/08/2002)
    **_anos("rs:Vilavelhense 1940", "o Vilavelhense do ogol (3534) foi fundado em 2002; o dos anos 1940 é outro clube",
            range(1940, 1946), "Vilavelhense"),
    # "Botafogo" em 2013 e 2014: o Botafogo FC de Jaguaré, o antigo Conilon (participantes de 2013: "BOTAFOGO Futebol Clube
    # (Jaguaré) - former/antigo Conilon FC"), o 56557 do ogol
    **_anos("56557", "participantes de 2013: \"BOTAFOGO Futebol Clube (Jaguaré) - former/antigo Conilon FC\"", (2013, 2014),
            "Botafogo"),
    # "Linhares" de 1991 a 2002: o Linhares Esporte Clube (participantes de 1991, 1994, 1997, 1999 e 2001; "Linhares EC" no
    # Futebol Nacional de 1999 e 2000); de 2006 em diante, o Linhares Futebol Clube (o antigo Centro de Futebol Linhares,
    # participantes de 2006 e 2007), sem vínculo com o EC (Wikipédia)
    **_anos("20122", "Linhares Esporte Clube (participantes de 1991 a 2001; Futebol Nacional)", range(1991, 2003), "Linhares"),
    **_anos("9783", "Linhares Futebol Clube, o antigo Centro de Futebol Linhares (participantes de 2006 e 2007)",
            range(2006, 2027), "Linhares"),
    # "Colatina" de 1978 a 1996 e no Futebol Nacional de 1990: a Associação Atlética Colatina (participantes)
    **_anos("18516", "Associação Atlética Colatina (participantes de 1978, 1980, 1991 e 1994)", range(1978, 1997),
            "Colatina", "COLATINA", "AA Colatina"),
}
NOME_ANO.update(NOME_ANO_SEPARADOS)
_NOME_ANO_NORMA = {(a, clubes_es1.norm(n)): v for (a, n), v in NOME_ANO.items()}
_CODIGO_NORMA = {clubes_es1.norm(k) for k in NOME_CODIGO}


def _nome_ano(ano, n: str) -> str | None:
    return (_NOME_ANO_NORMA.get((str(ano), clubes_es1.norm(n))) or (None,))[0]
# jogos do calendário do ogol que estão errados (a RSSSF e a tabela publicada mostram outro jogo): código do jogo -> motivo
OGOL_IGNORAR: dict[str, str] = {
}
# temporadas em que o calendário do ogol não é o do campeonato: temporada -> motivo (o ogol não entra, nem na identidade)
OGOL_FORA: dict[str, str] = {
}
# jogos da RSSSF que ficam de fora: (ano, nome do clube) -> motivo
RSSSF_FORA: dict[tuple[str, str], str] = {
}
# jogos da RSSSF anulados: (ano, mandante, visitante, gols, gols) como na página -> motivo
JOGOS_ANULADOS: dict[tuple, str] = {}
# jogos que a página da RSSSF não traz e o Futebol Nacional tem (escopo de 22/12/2026: completar pelo Futebol Nacional
# onde a página tem menos jogos e o ogol não cobre o ano): temporada -> {código do jogo no Futebol Nacional: (fase, motivo)}
JOGOS_DO_FN: dict[str, dict[str, tuple[str, str]]] = {
    "1958": {"484C5C39EDD72F76ABF73B5BCF62E4AD": ("2º Turno", "Ferroviário 2-0 Atlético de Vila Velha (15/11): a página só "
                                                             "traz os jogos do Vitória")},
    "1975": {"B9445720061ADFC4D6A5BAF2146D853A": ("3º Turno", "Vitória 1-0 Santo Antônio (16/07): a página não o traz, e a "
                                                             "tabela do 3º turno o conta")},
}


def mapear_nomes(ano: int, rs: list, og: list[dict], log: list[str]) -> dict:
    """Nome na RSSSF -> código do ogol, por grupo: a mesma página às vezes usa o mesmo nome curto para clubes
    diferentes em grupos diferentes ("Esportivo" de Bento Gonçalves e de Passos em 1988).
    Cada jogo da RSSSF vota nos jogos do ogol de mesmo placar e data próxima (o voto pesa mais quando os nomes
    parecem); depois, dentro de cada grupo, um para um, do par mais votado para o menos.
    Devolve chaves (nome, fase, grupo) e, para as tabelas gerais, o nome sozinho."""
    noms = nomes_ogol(ano, og)
    fs = clubes_es1.fichas()
    cache: dict[tuple, float] = {}
    def sim(n, i):
        """Parecença do nome; a UF escrita no nome da RSSSF ("São José(RS)") desempata homônimos."""
        if (n, i) not in cache:
            s = max((_sim(n, x) for x in noms.get(i, ()) if x), default=0)
            uf_n, uf_i = clubes_es1.separar_uf(n.replace("(", " (").strip())[1], fs.get(i, {}).get("uf")
            if uf_n and uf_i:
                s = s * 0.6 if uf_n != uf_i else min(1.0, s + 0.05)
            cache[(n, i)] = s
        return cache[(n, i)]
    nomes_todos = {x for j in rs for x in (j.mandante, j.visitante)}
    sem_uf = lambda n: re.sub(r"\s*\([A-Z]{2}\)$", "", n).strip()   # "Betim (MG)" vale como "Betim"
    por_base = {sem_uf(n): v[0] for (a, n), v in NOME_MANUAL.items() if a == ano}
    manual = {n: por_base[sem_uf(n)] for n in nomes_todos if sem_uf(n) in por_base}
    # as tabelas de nomes dadas à mão (NOME_ANO, NOME_CODIGO) valem antes do casamento pelo ogol ("Grêmio/SL" de 1995 é
    # o Grêmio Santanense, não o Grêmio)
    por_norma = {clubes_es1.norm(k): v for k, v in NOME_CODIGO.items()}
    for n in nomes_todos - set(manual):
        destino = _nome_ano(ano, n) or por_norma.get(clubes_es1.norm(n))
        if destino:
            manual[n] = clubes_es1.sem_ogol(destino[3:], inteiro=True) if destino.startswith("rs:") else destino
    nomes_rs = {x for j in rs for x in (j.mandante, j.visitante)}
    # 1ª etapa: nomes inequívocos (um só clube do ogol com nome igual ou quase)
    ancora: dict[str, str] = dict(manual)
    for n in nomes_rs - set(ancora):
        cands = sorted(((sim(n, i), i) for i in noms), reverse=True)
        if cands and cands[0][0] >= 0.85 and (len(cands) == 1 or cands[1][0] < cands[0][0]):
            ancora[n] = cands[0][1]
    # 2ª etapa: votos dos jogos de mesmo placar e data próxima; o voto vale muito quando o adversário já está ancorado
    # e bate com o do ogol, e pouco quando não
    v_nome: dict[tuple, float] = defaultdict(float)
    v_ctx: dict[tuple, float] = defaultdict(float)
    for j in rs:
        if j.gm is None:
            continue
        dj = _dia(j.data)
        for o in og:
            if (o["gols_mandante"], o["gols_visitante"]) != (j.gm, j.gv) or not o.get("mandante_id"):
                continue
            do = _dia(o["data"])
            if dj and do and abs(dj - do) > 4:
                continue
            base = 1.0 if dj and do else 0.3
            for n, i, adv, adv_i in ((j.mandante, o["mandante_id"], j.visitante, o["visitante_id"]),
                                     (j.visitante, o["visitante_id"], j.mandante, o["mandante_id"])):
                if adv in ancora:
                    peso = 6.0 * base if ancora[adv] == adv_i else 0.0
                else:
                    peso = 0.3 * base * (1 + 2 * sim(adv, adv_i))
                if peso:
                    v_nome[(n, i)] += peso
                    v_ctx[(n, j.fase, j.grupo, i)] += peso
        # o mesmo jogo com o mando invertido no ogol (placar espelhado) vota só na fase: o nome não troca de clube numa fase
        # porque o ogol escreve o jogo com o outro clube em casa (RJ 2007; revisão de 23/12, item 6)
        for o in og:
            if (o["gols_mandante"], o["gols_visitante"]) != (j.gv, j.gm) or j.gm == j.gv or not o.get("mandante_id"):
                continue
            do = _dia(o["data"])
            if not (dj and do) or abs(dj - do) > 4:
                continue
            for n, i, adv, adv_i in ((j.mandante, o["visitante_id"], j.visitante, o["mandante_id"]),
                                     (j.visitante, o["mandante_id"], j.mandante, o["visitante_id"])):
                if adv in ancora and ancora[adv] == adv_i:
                    v_ctx[(n, j.fase, j.grupo, i)] += 6.0
    saida: dict = {}
    # nome sozinho (tabelas gerais e reserva): âncoras primeiro, depois o resto, um para um
    pontos = [(v_nome.get((n, i), 0) + 6 * sim(n, i), n, i) for n in nomes_rs for i in noms if v_nome.get((n, i)) or sim(n, i) >= 0.6]
    usados: set[str] = set()
    for n, i in ancora.items():
        saida[n] = i; usados.add(i)
    for _, n, i in sorted(pontos, reverse=True):
        if n not in saida and i not in usados:
            saida[n] = i; usados.add(i)
    for n in nomes_rs - set(saida):   # duas grafias do mesmo clube na página ("Juventus" e "Juventus-SP")
        cands = [(sim(n, i), i) for i in usados]
        if cands and max(cands)[0] >= 0.85:
            saida[n] = max(cands)[1]
    # por grupo
    ctxs: dict[tuple, set] = defaultdict(set)
    for j in rs:
        ctxs[(j.fase, j.grupo)] |= {j.mandante, j.visitante}
    for (f, g), ns in ctxs.items():
        # vale o clube do nome; o grupo só troca quando os jogos dele apontam outro clube com folga
        for n in ns:
            base = manual.get(n) or saida.get(n)
            votos = {i: v for (n2, f2, g2, i), v in v_ctx.items() if (n2, f2, g2) == (n, f, g)}
            melhor = max(votos, key=votos.get) if votos else None
            # nome igual ao de um clube só do calendário (âncora quase exata) não troca por voto: em 1977 as datas da
            # página estão uma semana antes das do ogol, e os votos de placar e data casavam nomes errados
            palavras = lambda s: set(clubes_es1.norm(s).split()) - {"ec", "fc", "sc", "ac", "ge", "ga", "de", "do", "da"}
            firme = n in ancora and sim(n, ancora[n]) >= 0.95 and not any(
                palavras(n) & palavras(fs.get(i, {}).get("curto") or "") for i in noms if i != ancora[n])
            if melhor and melhor != base and n not in manual and not firme and votos[melhor] >= 4 and \
                    votos[melhor] >= 3 * votos.get(base, 0):
                saida[(n, f, g)] = melhor
            elif base:
                saida[(n, f, g)] = base
    sem = sorted(n for n in nomes_rs if n not in saida)
    for n in sem:
        log.append(f"{ano}: nome da RSSSF sem clube no ogol (jogos dele ficam de fora): {n}")
    return saida


def penaltis(nota: str) -> tuple[int | None, int | None]:
    m = re.search(r"(?:pen(?:alties|altis)?|on penalties|nos pênaltis)\D{0,4}(\d{1,2})\s*[-x]\s*(\d{1,2})|(\d{1,2})-(\d{1,2}) on penalties", nota or "", re.I)
    if not m:
        return None, None
    a, b = (m[1], m[2]) if m[1] else (m[3], m[4])
    return int(a), int(b)


def ler_rsssf(ano: int, mapa: dict[str, str], rs: list) -> list[Partida]:
    saida = []
    for j in rs:
        m, v = mapa.get((j.mandante, j.fase, j.grupo)) or mapa.get(j.mandante), mapa.get((j.visitante, j.fase, j.grupo)) or mapa.get(j.visitante)
        if not (m and v):
            continue
        p = Partida(ano, j.fase, j.grupo, j.rodada, j.data, m, v, j.gm, j.gv, hora=j.hora or None, especial=j.especial,
                    estadio=j.estadio or None, publico=j.publico, gols_texto=j.gols, obs=j.nota, linha=j.linha,
                    fonte=futebol_nacional.url(PASTA_DADOS, str(ano)) if getattr(j, "do_fn", False) else fonte_rsssf(ano))
        p.pen_m, p.pen_v = penaltis(f"{j.nota} {j.gols}")
        if j.gm is None and j.especial == "emp":   # "[Tie]": empate de placar desconhecido (revisão de 23/12, item 1)
            p.obs = "; ".join(x for x in ["placar desconhecido: empate (a página diz só que empataram; conta como empate sem gols)",
                                          re.sub(r"^(?:score unknown;\s*)?draw;?\s*", "", j.nota or "").strip(" ;")] if x)
        if j.gm is None and j.especial in ("awd", "dns"):
            # W.O. sem placar ("A awd B [W.O.: victory awarded to A]"): vitória sem gols (D-15), pelo nome da própria página
            mw = re.search(r"awarded(?:\s+[\d-]+)?\s+to\s+(.+?)(?:[;,\]]|$)", j.nota or "")
            if mw:
                sm, sv = _sim(mw.group(1).strip(), j.mandante), _sim(mw.group(1).strip(), j.visitante)
                if max(sm, sv) >= 0.5 and sm != sv:
                    p.especial = "wo-m" if sm > sv else "wo-v"
                    venc = nome(m if sm > sv else v)
                    resto = [x.strip(" ,") for x in re.split(r";", re.sub(r"(?:W\.O\.:\s*)?(?:score unknown;\s*)?victory awarded to [^;,\]]+",
                                                                      "", j.nota)) if x.strip(" ;")]
                    p.obs = "; ".join([f"placar desconhecido: vitória do {venc} (a página diz só quem venceu; conta como "
                                       f"vitória sem gols, como o W.O.)" if "score unknown" in j.nota else f"W.O.: vitória do {venc}",
                                       *resto])
        txt = re.sub(r"\[pen \d+-\d+\]", "", j.gols or "").strip()   # pênaltis que vieram junto dos autores (2015)
        p.gols_texto = txt
        if txt:
            lidos = gols_rsssf.ler_planilha(txt, j.gm, j.gv) if j.hora or j.estadio else None
            if lidos is None and txt.startswith("["):
                lidos = gols_rsssf.ler(txt, j.gm, j.gv, j.mandante, j.visitante)
            if lidos is not None and (lidos or (j.gm == 0 and j.gv == 0)):
                p.gols = [{**g, "fonte": "RSSSF"} for g in lidos]
        if j.estadio:
            p.estadio = re.sub(r"[-/][^-/]*-[A-Z]{2}$|[-/][A-Za-zÀ-ú .]+$", "", j.estadio).strip() or j.estadio
            mc = re.search(r"[-/]([^-/]+?)(?:-[A-Z]{2})?$", j.estadio)
            p.cidade = mc.group(1).strip() if mc else None
        saida.append(p)
    return saida


def campanha(partidas: list[Partida], so: set | None = None) -> dict[str, list[int]]:
    c: dict[str, list[int]] = defaultdict(lambda: [0] * 6)
    for p in partidas:
        if p.gm is None and p.especial == "emp":   # empate de placar desconhecido: o empate conta, sem gols
            for eu in (p.mandante, p.visitante):
                c[eu][0] += 1; c[eu][2] += 1
            continue
        if p.gm is None and p.especial in ("wo-m", "wo-v"):   # W.O. sem placar: vitória sem gols (wo_do_ogol)
            venc, perd = (p.mandante, p.visitante) if p.especial == "wo-m" else (p.visitante, p.mandante)
            c[venc][0] += 1; c[venc][1] += 1
            c[perd][0] += 1; c[perd][3] += 1
            continue
        if p.gm is None:
            continue
        for eu, a, b in ((p.mandante, p.gm, p.gv), (p.visitante, p.gv, p.gm)):
            x = c[eu]
            x[0] += 1; x[4] += a; x[5] += b
            x[1 if a > b else 2 if a == b else 3] += 1
    return c


def wo_do_ogol(ano, partidas: list[Partida], og: list[dict], tabs: list[tuple], log: list[str]) -> None:
    """Jogos que o ogol traz como "WO", sem placar e sem dizer quem venceu (anos antigos e de ligas rivais), e que a RSSSF
    não tem. O vencedor sai da tabela publicada: o clube com vitórias a mais na tabela do que nos jogos, contra o clube com
    derrotas a mais. Conta como vitória sem gols (como na tabela). Sem como decidir, o jogo fica fora (e vai para o log)."""
    wos = []
    for o in og:
        if o.get("resultado") != "WO" or not (o.get("mandante_id") and o.get("visitante_id")):
            continue
        m, v = o["mandante_id"], o["visitante_id"]
        if any({p.mandante, p.visitante} == {m, v} and p.data and o["data"] and abs(_dia(p.data) - _dia(o["data"])) <= 3
               for p in partidas):
            continue
        wos.append(o)
    if not wos:
        return
    # a tabela publicada com mais clubes da edição (a classificação geral)
    geral = max(tabs, key=lambda x: len(x[1]), default=None)
    linhas = geral[1] if geral else {}
    camp = campanha(partidas)
    falta_v = {c: x[1] - camp[c][1] for c, x in linhas.items()}
    falta_d = {c: x[3] - camp[c][3] for c, x in linhas.items()}
    pendentes = list(wos)
    while pendentes:
        decididos = []
        for o in pendentes:
            m, v = o["mandante_id"], o["visitante_id"]
            ganha_m = falta_v.get(m, 0) > 0 and falta_d.get(v, 0) > 0
            ganha_v = falta_v.get(v, 0) > 0 and falta_d.get(m, 0) > 0
            if ganha_m == ganha_v:
                continue
            venc, perd = (m, v) if ganha_m else (v, m)
            falta_v[venc] -= 1
            falta_d[perd] -= 1
            fase, grupo = fase_do_ogol(o, partidas)
            partidas.append(Partida(ano, fase, grupo, o.get("rodada"), o["data"], m, v, None, None, especial="wo-m" if ganha_m else "wo-v",
                                    fonte="ogol", fonte_id=f"ogol:{o['id']}", ogol_fase=o["fase"],
                                    obs=f"W.O.: vitória do {nome(venc)} (o ogol não diz o vencedor; vencedor pela tabela publicada)"))
            log.append(f"{ano}: W.O. do ogol incluído: {nome(m)} x {nome(v)} ({o['data']}), vitória do {nome(venc)} pela tabela publicada")
            decididos.append(o)
        if not decididos:
            break
        pendentes = [o for o in pendentes if o not in decididos]
    for o in pendentes:
        log.append(f"{ano}: W.O. do ogol sem vencedor que a tabela publicada decida, fica de fora: {o['mandante']} x {o['visitante']} ({o['data']})")


def tabelas_por_clube(tabelas: list, mapa: dict[str, str], rs: list) -> list[tuple]:
    """[(tabela, {código: [J, V, E, D, GP, GC]})] com os nomes da tabela trocados pelo código do clube."""
    saida = []
    for tb in tabelas:
        if not tb.linhas:
            continue
        # (a classificação final da edição traz clubes de todas as fases: liga pelos nomes de todos os jogos, senão o
        # "Atlético-TC", que não jogou a última fase, virava o Atlético-MG; MG 1987, RC5-520)
        nomes_fase = (set() if getattr(tb, "classificacao_final", False) else
                      {x for j in rs if j.fase == tb.fase and (not tb.grupo or j.grupo == tb.grupo)
                       for x in (j.mandante, j.visitante)})
        alias = rsssf.casar([r["nome"] for r in tb.linhas], nomes_fase or {x for j in rs for x in (j.mandante, j.visitante)})
        if len(alias) < len(tb.linhas):
            alias.update(rsssf.casar([r["nome"] for r in tb.linhas if r["nome"] not in alias], {x for j in rs for x in (j.mandante, j.visitante)}))
        linhas, nome_id = {}, {}
        for r in tb.linhas:
            nr = alias.get(r["nome"], "")
            # (a tabela final não tem fase própria: o mesmo nome ligado numa fase da edição vem antes do nome solto, que
            # dava o "Atlético-TC" ao Atlético-MG; MG 1987, RC5-520)
            c = mapa.get((nr, tb.fase, tb.grupo)) or next((v for k, v in mapa.items() if isinstance(k, tuple) and k[0] == nr),
                                                          None) or mapa.get(nr)
            if c:
                linhas[c] = [r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"]]
                nome_id[r["nome"]] = c
        saida.append((tb, linhas, nome_id))
    return saida


def bloco_da_tabela(tb, partidas: list[Partida]) -> list[Partida]:
    b = [p for p in partidas if p.fase == tb.fase and (p.grupo == tb.grupo or not tb.grupo)]
    if not tb.grupo and len({p.fase for p in partidas}) > 1 and re.search(r"final standings|classifica|overall|geral|^table$", tb.titulo or "", re.I):
        return partidas
    return b


def decidir_placar(p: Partida, alt: tuple[int, int], partidas: list[Partida], tabs: list[tuple]) -> bool:
    """True se o placar alternativo fecha melhor com as tabelas publicadas (dos dois clubes) que o atual."""
    def erros(lista):
        n = 0
        for tb, linhas, _ in tabs:
            if p.mandante not in linhas and p.visitante not in linhas:
                continue
            bl = bloco_da_tabela(tb, lista)
            if p not in bl and not any(q is p for q in bl):
                continue
            camp = campanha(bl)
            n += sum(camp.get(c) != linhas[c] for c in (p.mandante, p.visitante) if c in linhas)
        return n
    antes = erros(partidas)
    velho = (p.gm, p.gv)
    p.gm, p.gv = alt
    depois = erros(partidas)
    p.gm, p.gv = velho
    return depois < antes


def juntar_ogol(ano: int, partidas: list[Partida], og: list[dict], tabs: list[tuple], rs_ok: bool, log: list[str]) -> list[Partida]:
    """Casa cada jogo da RSSSF com o do ogol (mesmo par de clubes, data mais próxima); confere o placar; traz a hora,
    a data que falta e a rodada oficial ("R12"); inclui o que só o ogol tem."""
    usados: set[str] = set()
    datas_trocadas: list[Partida] = []
    datas_dif: list[tuple] = []
    datas_mantidas: list[tuple] = []
    dois_no_dia: Counter = Counter((p.data, x) for p in partidas if p.data for x in (p.mandante, p.visitante))
    por_par: dict[tuple, list[dict]] = defaultdict(list)
    for o in og:
        por_par[(o.get("mandante_id"), o.get("visitante_id"))].append(o)
    # antes: o mesmo jogo com o mando invertido, no mesmo dia e com o placar espelhado. Nas finais a RSSSF escreve as
    # partidas com o mesmo clube na frente ("[Dec 08] São Paulo 3-0 Corinthians", "[Dec 15] São Paulo 0-0 Corinthians"):
    # quando o mesmo par aparece assim mais de uma vez na fase, vale o mando do ogol
    for p in partidas:
        if p.gm is None or not _dia(p.data):
            continue
        if any(_dist(o["data"], p.data) <= 1 and (o["gols_mandante"], o["gols_visitante"]) == (p.gm, p.gv)
               for o in por_par.get((p.mandante, p.visitante), []) if o["id"] not in usados):
            continue
        inv = [o for o in por_par.get((p.visitante, p.mandante), []) if o["id"] not in usados and _dia(o["data"])
               and _dist(o["data"], p.data) <= 1 and (o["gols_mandante"], o["gols_visitante"]) == (p.gv, p.gm)]
        if len(inv) != 1:
            continue
        o = inv[0]
        usados.add(o["id"])
        repetido = sum((q.fase, q.mandante, q.visitante) == (p.fase, p.mandante, p.visitante) for q in partidas) > 1
        if repetido:
            log.append(f"{ano}: mando da RSSSF trocado pelo do ogol (a página escreve as partidas de {nome(p.mandante)} x "
                       f"{nome(p.visitante)} na {p.fase} sempre na mesma ordem) — ogol {nome(o['mandante_id'])} "
                       f"{o['gols_mandante']}-{o['gols_visitante']} {nome(o['visitante_id'])} ({o['data']})")
            p.mandante, p.visitante, p.gm, p.gv = p.visitante, p.mandante, p.gv, p.gm
            p.pen_m, p.pen_v = p.pen_v, p.pen_m
            p.gols = [{**g, "lado": "visitante" if g.get("lado") == "mandante" else "mandante"} for g in p.gols]
        else:
            log.append(f"{ano}: mando invertido no ogol — RSSSF {nome(p.mandante)} {p.gm}-{p.gv} {nome(p.visitante)}, ogol "
                       f"{nome(o['mandante_id'])} {o['gols_mandante']}-{o['gols_visitante']} {nome(o['visitante_id'])} "
                       f"({o['data']}); fica a RSSSF")
        p.fonte_id, p.ogol_fase, p.data = f"ogol:{o['id']}", o["fase"], o["data"]
        p.hora = p.hora or o.get("hora")
        p.rodada = p.rodada or o.get("rodada")
    for p in sorted(partidas, key=lambda p: (p.data is None, p.data or "")):
        # jogo não disputado ("n/p") não casa com o ogol: o jogo do ogol daquele dia é outro (Mineiro 1940: "Atlético n/p
        # Palestra Itália" na liga e o 1-3 da 1ª final, no mesmo 29/12; o n/p levava o placar e a final sumia)
        if p.fonte_id or p.especial == "n/p":
            continue
        cands = [o for o in por_par.get((p.mandante, p.visitante), []) if o["id"] not in usados]
        if not cands:
            continue
        trocada = _trocar_dia_mes(p.data)
        dist = lambda o: min(_dist(o["data"], p.data), _dist(o["data"], trocada) if trocada else 999)
        cands.sort(key=lambda o: (dist(o), (o["gols_mandante"], o["gols_visitante"]) != (p.gm, p.gv)))
        o = cands[0]
        mesmo_placar = (o["gols_mandante"], o["gols_visitante"]) == (p.gm, p.gv)
        if dist(o) > 40 and not (mesmo_placar and dist(o) <= 120):   # data do título da fase nos jogos (1991, 1994)
            continue
        # o jogo do ogol longe da data da RSSSF é de outro jogo do confronto quando esse outro está mais perto dele (DF 2006:
        # o Ceilândia 1-2 Luziânia da fase final, 05/03, casava com o da 1ª fase, 12/02, e sumia; revisão de 23/12, item 6)
        # (só disputa o jogo ainda sem par e com o placar do jogo do ogol: os outros não são este jogo); o candidato tomado
        # passa a vez ao próximo do ogol, dentro dos mesmos limites de dias (PR 2001: o 2-2 da final de 20/05 é o de 03/06)
        # (pela data direta: a de dia e mês trocados não vale contra um jogo da página que está naquela data; AM 1996)
        # (e só quando o jogo do ogol é o melhor candidato desse outro: MG 1976, o 2-0 do 2º turno tem o próprio jogo do ogol)
        livres_par = [y for y in por_par.get((p.mandante, p.visitante), []) if y["id"] not in usados]
        melhor_de = lambda q: min((_dist(q.data, y["data"]) for y in livres_par
                                   if (y["gols_mandante"], y["gols_visitante"]) == (q.gm, q.gv) and _dia(y["data"])), default=999)
        de_outro = lambda x: _dia(p.data) and _dist(x["data"], p.data) > 3 and any(
            q is not p and not q.fonte_id and (q.mandante, q.visitante) == (p.mandante, p.visitante)
            and (q.gm, q.gv) == (x["gols_mandante"], x["gols_visitante"]) and _dia(q.data)
            and _dist(q.data, x["data"]) < _dist(x["data"], p.data) and _dist(q.data, x["data"]) <= melhor_de(q)
            for q in partidas)
        if de_outro(o):
            livres = [x for x in cands[1:] if not de_outro(x) and (dist(x) <= 40 or (
                (x["gols_mandante"], x["gols_visitante"]) == (p.gm, p.gv) and dist(x) <= 120))]
            if not livres:
                continue
            o = livres[0]
            mesmo_placar = (o["gols_mandante"], o["gols_visitante"]) == (p.gm, p.gv)
        usados.add(o["id"])
        if p.data and o["data"] and _dia(o["data"]) and _dist(o["data"], p.data) > 3:
            if trocada and _dist(o["data"], trocada) <= 3:
                datas_trocadas.append(p)
                p.data = o["data"]   # dia e mês trocados na RSSSF: a do ogol
            elif (_dist(o["data"], p.data) <= 40
                  and futebol_nacional.confirma(PASTA_DADOS, str(ano), o["data"], p.gm, p.gv, nome(p.mandante), nome(p.visitante))
                  and not futebol_nacional.confirma(PASTA_DADOS, str(ano), p.data, p.gm, p.gv, nome(p.mandante), nome(p.visitante))
                  # ... a não ser que outro jogo da página, do mesmo confronto, já esteja naquele dia: o Futebol Nacional
                  # confirma o outro jogo (RJ 2000: o 1-1 do 1º turno ia para o dia do 1-1 da fase preliminar e sumia)
                  and not any(q is not p and {q.mandante, q.visitante} == {p.mandante, p.visitante} and _dia(q.data)
                              and _dist(q.data, o["data"]) <= 3 for q in partidas)) \
                    or dois_no_dia[(p.data, p.mandante)] > 1 or dois_no_dia[(p.data, p.visitante)] > 1:
                # o Futebol Nacional dá a do ogol (3ª fonte), ou a data da página não é a do jogo: um dos clubes tem outro jogo
                # nela (a data do turno ou da rodada em todos os jogos, Gaúcho 1980); a da RSSSF fica no relatório
                datas_dif.append((p, o["data"]))
                p.data = o["data"]
            else:
                # sem 3ª fonte, fica a da RSSSF (revisão de 23/12, item 6: RN 2006 e 2007, PB 2007, DF 2006)
                datas_mantidas.append((p, o["data"]))
        p.fonte_id = f"ogol:{o['id']}"
        p.ogol_fase = o["fase"]
        p.ogol_placar = (o["gols_mandante"], o["gols_visitante"])
        p.hora = p.hora or o.get("hora")
        if not p.data:
            p.data = o["data"]
        if o.get("rodada") and not p.rodada:
            p.rodada = o["rodada"]
        alt = (o["gols_mandante"], o["gols_visitante"])
        # o placar do ogol só corrige o da página quando os dois jogos estão a até uma rodada (7 dias) um do outro: mais longe,
        # o jogo do ogol pode ser outro (AM 1980: o vice mudava por um placar tirado de outro jogo; revisão de 23/12, item 6)
        if alt[0] is not None and p.gm is not None and alt != (p.gm, p.gv) and not p.especial and dist(o) > 7:
            log.append(f"{ano}: placar diferente no ogol, num jogo a mais de 7 dias — {nome(p.mandante)} x {nome(p.visitante)} "
                       f"(RSSSF {p.gm}-{p.gv}, ogol {alt[0]}-{alt[1]}, {o['data']}); fica o da RSSSF")
        elif alt[0] is not None and p.gm is not None and alt != (p.gm, p.gv) and not p.especial:
            if decidir_placar(p, alt, partidas, tabs):
                log.append(f"{ano}: placar corrigido pelo ogol — {nome(p.mandante)} x {nome(p.visitante)} ({p.data}): "
                           f"RSSSF {p.gm}-{p.gv}, ogol {alt[0]}-{alt[1]}; fica o do ogol, que fecha com a tabela publicada")
                p.obs = (p.obs + "; " if p.obs else "") + f"placar da RSSSF {p.gm}-{p.gv} corrigido pelo ogol (fecha com a tabela publicada)"
                p.gm, p.gv = alt
                if p.gols and len(p.gols) != p.gm + p.gv:
                    p.gols = []
            else:
                log.append(f"{ano}: placar diferente no ogol — {nome(p.mandante)} x {nome(p.visitante)} ({p.data}): "
                           f"RSSSF {p.gm}-{p.gv}, ogol {alt[0]}-{alt[1]}; fica o da RSSSF")
        elif p.gm is None and alt[0] is not None and p.especial not in ("wo-m", "wo-v", "emp"):
            p.gm, p.gv = alt   # W.O. (e "bt", vitória sem placar conhecido) fica sem gols (D-15); o ogol grava 1-0
    if datas_trocadas:
        log.append(f"{ano}: data com dia e mês trocados na RSSSF em {len(datas_trocadas)} jogos (ex.: {nome(datas_trocadas[0].mandante)} x "
                   f"{nome(datas_trocadas[0].visitante)}); fica a data do ogol")
    if datas_dif:
        p, d = datas_dif[0]
        log.append(f"{ano}: data diferente entre RSSSF e ogol (mais de 3 dias) em {len(datas_dif)} jogos, com o Futebol Nacional "
                   f"dando a do ogol (ex.: {nome(p.mandante)} x {nome(p.visitante)}, ogol {d}); fica a do ogol")
    for p, d in datas_mantidas:
        log.append(f"{ano}: data diferente entre RSSSF e ogol (mais de 3 dias), sem 3ª fonte que confirme a do ogol — "
                   f"{nome(p.mandante)} {p.gm}-{p.gv} {nome(p.visitante)}: RSSSF {p.data}, ogol {d}; fica a da RSSSF")
    # o que sobrou nas duas fontes e é o mesmo jogo: mando invertido (placar espelhado) ou um dos clubes diferente
    # no mesmo dia e com o mesmo placar. Fica o da RSSSF (base), e a diferença vai para o relatório.
    sobra = [p for p in partidas if not p.fonte_id]
    for o in og:
        if o["id"] in usados or o["gols_mandante"] is None:
            continue
        m, v, gm, gv = o.get("mandante_id"), o.get("visitante_id"), o["gols_mandante"], o["gols_visitante"]
        perto = lambda p: _dia(p.data) and _dia(o["data"]) and _dist(p.data, o["data"]) <= 4
        inv = [p for p in sobra if (p.mandante, p.visitante) == (v, m) and (p.gm, p.gv) == (gv, gm) and _dist(p.data, o["data"]) <= 3]
        inv_placar = [p for p in sobra if (p.mandante, p.visitante) == (v, m) and perto(p)]
        mesmo_par = [p for p in sobra if (p.mandante, p.visitante) == (m, v) and perto(p)]
        outro = [p for p in sobra if perto(p) and (p.gm, p.gv) == (gm, gv) and (p.mandante == m) != (p.visitante == v)]
        # mesmo jogo, mesmo dia e mês, ano diferente (1979: "19.08.78" num jogo de agosto de 1979)
        ano_errado = [p for p in sobra if (p.mandante, p.visitante) == (m, v) and (p.gm, p.gv) == (gm, gv) and p.data
                      and o["data"] and p.data[4:] == o["data"][4:] and p.data[:4] != o["data"][:4]]
        if len(ano_errado) == 1:
            p = ano_errado[0]
            usados.add(o["id"]); sobra.remove(p)
            if p.data[:4] == str(ano)[:4] and o["data"][:4] != str(ano)[:4]:
                # o ano da RSSSF é o da temporada e o do ogol não: o erro é do calendário do ogol (RN 2001: seis jogos em 2002;
                # revisão de 23/12, item 6, BRRN1-006)
                log.append(f"{ano}: ano errado na data do ogol — {nome(m)} {gm}-{gv} {nome(v)}: RSSSF {p.data}, ogol "
                           f"{o['data']}; fica a da RSSSF")
                p.fonte_id, p.ogol_fase = f"ogol:{o['id']}", o["fase"]
            else:
                log.append(f"{ano}: ano errado na data da RSSSF — {nome(m)} {gm}-{gv} {nome(v)}: RSSSF {p.data}, ogol {o['data']}; "
                           f"fica a do ogol")
                p.data, p.fonte_id, p.ogol_fase = o["data"], f"ogol:{o['id']}", o["fase"]
            p.hora = p.hora or o.get("hora")
            continue
        for lista, texto in ((inv, "mando invertido"), (inv_placar, "mando invertido e placar diferente"),
                             (mesmo_par, "placar diferente (jogo não achado pela data)"), (outro, "adversário diferente")):
            if len(lista) == 1:
                p = lista[0]
                usados.add(o["id"]); sobra.remove(p)
                p.fonte_id = f"ogol:{o['id']}"
                p.hora = p.hora or o.get("hora")
                log.append(f"{ano}: {texto} no ogol — RSSSF {nome(p.mandante)} {p.gm}-{p.gv} {nome(p.visitante)}, ogol {nome(m)} {gm}-{gv} "
                           f"{nome(v)} ({o['data']}); fica a RSSSF")
                break
    novos = []
    # anos com torneio à parte que o calendário do ogol traz junto (rsssf_es1.ANOS_A_PARTE; no Baiano, nenhum por ora):
    # depois da 1ª fase, jogo só do ogol fica de fora quando é um jogo do torneio na página da RSSSF, quando os dois
    # clubes jogaram o torneio ou quando nenhum dos dois está no mata-mata do campeonato
    fim_1a, mata = None, set()
    # disputa do 3º lugar (só no ogol): jogo entre os dois clubes que perderam as semifinais
    na_semi = {x for p in partidas if fase_pt(p.fase) == "Semifinal" for x in (p.mandante, p.visitante)}
    na_final = {x for p in partidas if fase_pt(p.fase) == "Final" for x in (p.mandante, p.visitante)}
    perdedores_semi = na_semi - na_final if len(na_semi - na_final) == 2 and len(na_final) == 2 else set()
    trof_pares, trof_clubes = TROFEU.get(str(ano), (set(), set()))
    if rs_ok and int(str(ano)[:4]) in rsssf_es1.ANOS_A_PARTE and partidas:
        com_data = sorted((p for p in partidas if p.data), key=lambda p: p.data)
        primeira = com_data[0].fase
        fim_1a = max(p.data for p in com_data if p.fase == primeira)
        mata = {x for p in partidas if p.fase != primeira for x in (p.mandante, p.visitante)}
    for o in og:
        if o["id"] in usados or o["gols_mandante"] is None or not (o.get("mandante_id") and o.get("visitante_id")):
            continue
        m, v = o["mandante_id"], o["visitante_id"]
        if fim_1a and o["data"] > fim_1a and (frozenset((m, v)) in trof_pares or {m, v} <= trof_clubes
                                              or not (m in mata or v in mata)):
            log.append(f"{ano}: jogo do torneio à parte no ogol "
                       f"(torneio à parte), fica de fora: "
                       f"{nome(m)} {o['gols_mandante']}-{o['gols_visitante']} {nome(v)} ({o['data']})")
            continue
        fase, grupo = fase_do_ogol(o, partidas)
        if {m, v} == perdedores_semi:   # 2022: Caldense x Athletic, que a página não traz
            fase, grupo = "Disputa do 3º lugar", ""
        q = Partida(ano, fase, grupo, o.get("rodada"), o["data"], m, v, o["gols_mandante"], o["gols_visitante"], hora=o.get("hora"),
                    fonte="ogol", fonte_id=f"ogol:{o['id']}", ogol_fase=o["fase"])
        if re.search(r"\(\s*\d+\s*-\s*\d+\s*\)|pen", o.get("resultado") or "", re.I):
            # "1-0 (4-2 Pen.)" (2021): os pênaltis com a palavra dentro do parêntese
            mp = re.search(r"\(\s*(\d+)\s*-\s*(\d+)\s*(?:pen\.?)?\s*\)", o["resultado"], re.I)
            if mp:
                q.pen_m, q.pen_v = int(mp[1]), int(mp[2])
        novos.append(q)
        if rs_ok:
            log.append(f"{ano}: jogo só no ogol, incluído em {fase}{' / ' + grupo if grupo else ''}: "
                       f"{nome(m)} {q.gm}-{q.gv} {nome(v)} ({q.data})")
    if rs_ok:
        for p in partidas:
            if not p.fonte_id and og:
                log.append(f"{ano}: só na RSSSF (não achado no ogol): {nome(p.mandante)} {p.gm}-{p.gv} {nome(p.visitante)} ({p.data})")
    return partidas + novos


OGOL_FASE = {"1F": "Primeira fase", "2F": "Segunda fase", "3F": "Terceira fase", "4F": "Quarta fase", "1/16": "Primeira fase eliminatória",
             "1/8": "Oitavas de final", "QF": "Quartas de final", "SF": "Semifinal", "F": "Final"}


def fase_do_ogol(o: dict, partidas: list[Partida]) -> tuple[str, str]:
    """Fase e grupo de um jogo que só o ogol tem: a fase e o grupo em que os dois clubes jogaram juntos, perto da data;
    senão, pelo código de fase do ogol."""
    m, v, d = o["mandante_id"], o["visitante_id"], _dia(o["data"])
    if o.get("fase") == "POff":   # playoff do rebaixamento (2026)
        return "Torneio de rebaixamento", ""
    grupos = agrupar(partidas)
    if d:
        perto, cobre = [], []
        for (f, g), ps in grupos.items():
            ds = [x for x in (_dia(p.data) for p in ps) if x]
            if not ds:
                continue
            cl = {x for p in ps for x in (p.mandante, p.visitante)}
            if m in cl and v in cl and min(ds) - 3 <= d <= max(ds) + 3:
                perto.append((min(abs(x - d) for x in ds), f, g))
            if min(ds) - 1 <= d <= max(ds) + 1:
                cobre.append(f)
        if perto:
            _, f, g = min(perto)
            return f, g
        # jogo que falta na página (o confronto todo): a única fase jogada naqueles dias (2022: quartas de final)
        if len(set(cobre)) == 1:
            return cobre[0], ""
    # mata-mata que a página não traz (2020: quartas, semifinais e final): vale o código do ogol, não a fase em que os dois
    # clubes se cruzaram antes (a 1ª fase de turno único)
    if o.get("fase") == "F" and d:   # final de turno (2018): até 14 dias depois da semifinal do turno, entre dois semifinalistas
        for (f, g), ps in grupos.items():
            if f.endswith(" - Semifinal"):
                ds = [x for x in (_dia(p.data) for p in ps) if x]
                cl = {x for p in ps for x in (p.mandante, p.visitante)}
                if ds and 0 < d - max(ds) <= 14 and m in cl and v in cl:
                    return f.replace(" - Semifinal", " - Final"), g
    if o.get("fase") in ("1/16", "1/8", "QF", "SF", "F"):
        return OGOL_FASE[o["fase"]], ""
    # hexagonal, quadrangular ou triangular que a página não traz: a fase depois da 1ª, não a 1ª fase em que os dois clubes
    # já tinham se cruzado (SE 2018: a página só tem a 1ª fase; BRSE1-008, revisão de 23/12, item 7)
    if o.get("fase") in ("HXF", "QDF", "TRF") and d:
        return "Segunda fase", ""
    juntos = []
    for (f, g), ps in grupos.items():
        cl = {x for p in ps for x in (p.mandante, p.visitante)}
        if m in cl and v in cl:
            ds = [x for x in (_dia(p.data) for p in ps) if x]
            dist = min((abs(x - d) for x in ds), default=99) if d else 50
            juntos.append((dist, f, g))
    if juntos:
        _, f, g = min(juntos)
        return f, g
    f = o.get("fase") or ""
    if f in OGOL_FASE:
        return OGOL_FASE[f], ""
    if re.match(r"^R\d+$", f):
        return "Primeira fase", ""
    return "Primeira fase", f"Grupo {f}" if f else ""


def agrupar(partidas: list[Partida]) -> dict[tuple, list[Partida]]:
    d: dict[tuple, list[Partida]] = defaultdict(list)
    for p in partidas:
        d[(p.fase, p.grupo)].append(p)
    return d


def ler_espn(ano: int) -> list[dict]:
    f = ESPN / f"es1_{str(ano).replace(" ", "_")}.json"
    return [j for j in json.loads(f.read_text(encoding="utf-8")) if j["situacao"] in ("STATUS_FULL_TIME", "STATUS_FINAL", "STATUS_FINAL_PEN",
                                                                                      "STATUS_FINAL_AET")] if f.exists() else []


def juntar_espn(ano: int, partidas: list[Partida], log: list[str]) -> None:
    """ESPN: hora local, estádio e cidade. O nome da ESPN vira código do ogol pelos jogos de mesmo placar no mesmo dia."""
    es = ler_espn(ano)
    if not es:
        return
    votos: dict[tuple, int] = defaultdict(int)
    por_dia: dict[str, list[Partida]] = defaultdict(list)
    for p in partidas:
        if p.data:
            por_dia[p.data].append(p)
    def local(e):
        utc = datetime.strptime(e["data_hora"][:16], "%Y-%m-%dT%H:%M")
        return utc - timedelta(hours=3)
    for e in es:
        l = local(e)
        for dia in (l.strftime("%Y-%m-%d"), (l - timedelta(days=1)).strftime("%Y-%m-%d"), (l + timedelta(days=1)).strftime("%Y-%m-%d")):
            for p in por_dia.get(dia, []):
                if (p.gm, p.gv) == (int(e["gols_mandante"]), int(e["gols_visitante"])):
                    votos[(e["mandante_id"], p.mandante)] += 1
                    votos[(e["visitante_id"], p.visitante)] += 1
    mapa, usados = {}, set()
    for (eid, cid), n in sorted(votos.items(), key=lambda x: -x[1]):
        if eid not in mapa and cid not in usados and n >= 2:
            mapa[eid] = cid; usados.add(cid)
    casados = 0
    for e in es:
        m, v = mapa.get(e["mandante_id"]), mapa.get(e["visitante_id"])
        l = local(e)
        cands = [p for p in partidas if (p.mandante, p.visitante) == (m, v) and _dia(p.data) and abs(_dia(p.data) - l.toordinal()) <= 2]
        if len(cands) != 1:
            continue
        p = cands[0]
        casados += 1
        if (p.gm, p.gv) != (int(e["gols_mandante"]), int(e["gols_visitante"])):
            log.append(f"{ano}: placar diferente na ESPN — {nome(m)} x {nome(v)} ({p.data}): aqui {p.gm}-{p.gv}, "
                       f"ESPN {e['gols_mandante']}-{e['gols_visitante']}; fica o daqui")
        p.hora = l.strftime("%H:%M")
        p.estadio = p.estadio or e.get("estadio")
        p.cidade = p.cidade or e.get("cidade")
        if e.get("publico"):
            p.publico = e["publico"]
        p.fonte_id = (p.fonte_id + ";" if p.fonte_id else "") + f"espn:{e['id']}"
    if casados < len(es):
        log.append(f"{ano}: ESPN — {casados} de {len(es)} jogos casados (hora e estádio)")


# --------------------------------------------------------------------------------------------- fases e nomes

FASES_PT = [
    # os desempates (em inglês ou em português) e as fases de nome próprio
    (r"^desempate do primeiro turno", "1º Turno - Desempate"), (r"^desempate do segundo turno", "Desempate do 2º turno"),
    (r"^desempate em melhor de tr|^(first|second) tiebreak|^first place tiebreak|^fourth place tiebreak|"
     r"^desempate pelo quarto|^\*?empate de tr[eê]s clubes", "Desempate"),
    (r"^turno eliminat", "Primeira fase"),   # 1957
    (r'^league finals "superchampionship"', "Fase final"),   # 1959: o quadrangular dos vencedores dos turnos
    # turnos (com as grafias das páginas) e fases com outro nome (vindos do Paulista; os do Mineiro, abaixo)
    (r"^final table", "Primeira fase"),   # 1996: os jogos do 1º turno vêm sob o título da tabela final
    (r"^finais$", "Final"), (r"^campeonato estadual$", "Fase final"),   # títulos em português (Paranaense)
    # Baiano: os títulos que se repetem nas páginas do livro do Nirez
    # Baiano (1945-2015): as decisões dos turnos e as fases dentro de cada turno, com os nomes de cada página
    (r"^super-super turno|^superturno$|^decision$", "Final"),   # 1965, 1983 (Bahia x Catuense), 1972-1973
    (r"^super turno \(\s*decis.o do 1", "1º Turno - Final"), (r"^super turno \(\s*decis.o do 2", "2º Turno - Final"),
    (r"^turno extra", "Fase final"),   # 1954: o triangular dos vencedores dos turnos
    (r"^(decis.o|finais) do (segundo|2)", "2º Turno - Final"), (r"^finais do primeiro turno", "1º Turno - Final"),
    (r"^decis.o - primeira fase do 2", "2º Turno - Fase final"), (r"^desempate do 2.? turno", "Desempate do 2º turno"),
    (r"^decis.o do (third|3th|3\S*) lugar", "Disputa do 3º lugar"), (r"^quarto turno", "4º Turno"),
    (r"^pentagonal do primeiro turno|^fase final do 1|^1\.?\s*(turno|round)\s*\W+\s*2\S*\s*(fase|phase)", "1º Turno - Fase final"),
    (r"^pentagonal do segundo turno|^fase final do 2|^2\.?\s*(turno|round)\s*\W+\s*2\S*\s*(fase|phase)", "2º Turno - Fase final"),
    (r"^1\.?\s*(turno|round)\s*(\W+\s*1\S*\s*(fase|phase)|\W*jogos de ida)", "1º Turno"),
    (r"^2\.?\s*(turno|round)\s*(\W+\s*1\S*\s*(fase|phase)|\W*jogos de volta)", "2º Turno"),
    (r"^decis[ãa]o da zona", "Fase regional"),   # Baiano: as decisões de zona antes da fase estadual
    (r"^3\.?\s*turno$", "3º Turno"), (r"^4\.?\s*turno$", "4º Turno"), (r"^fase classificat", "Primeira fase"),
    (r"^turno de classifica", "Primeira fase"), (r"^tie-?break", "Desempate"), (r"^decis[ãa]o\s*/\s*desempate", "Final"),
    (r"^1\.?\s*turno\s*-\s*fase preliminar", "1º Turno"), (r"^2\.?\s*turno\s*-\s*fase preliminar", "2º Turno"),
    (r"^3\.?\s*turno\s*-\s*fase preliminar", "3º Turno"), (r"^1\.?\s*turno\s*-\s*(fase )?final", "1º Turno - Fase final"),
    (r"^2\.?\s*turno\s*-\s*(fase )?final", "2º Turno - Fase final"), (r"^3\.?\s*turno\s*-\s*(fase )?final", "3º Turno - Fase final"),
    (r"^(decis[ãa]o do 1|final do turno$)", "1º Turno - Final"), (r"^(decis[ãa]o do|final do) 2", "2º Turno - Final"),
    (r"^(decis[ãa]o do|final do) 3", "3º Turno - Final"), (r"^(decis[ãa]o do|final do) 4", "4º Turno - Final"),
    (r"^(decis[ãa]o do campeonato|championship final|decis[ãa]o)$", "Final"),
    (r"^(1º|1o\.?|1ª|primeiro)\s*turno\s*-\s*qualifying", "1º Turno - Classificatória"),
    (r"^(2º|2o\.?|segundo)\s*turno\s*-\s*qualifying", "2º Turno - Classificatória"),
    (r"^(2º|2o\.?|segundo)\s*turno\s*-\s*1st phase", "2º Turno - 1ª fase"),
    (r"^(2º|2o\.?|segundo)\s*turno\s*-\s*2nd phase", "2º Turno - 2ª fase"),
    (r"^(1º|1o\.?|1ª|primeiro)\s*turno", "1º Turno"), (r"^(2º|2o\.?|segundo)\s*turno", "2º Turno"),
    (r"^phase 1$", "Primeira fase"), (r"^phase 2$", "Segunda fase"), (r"^phase 3$", "Terceira fase"),
    (r"^repescagem", "Repescagem"), (r"relegation", "Torneio de rebaixamento"),
    # Mineiro: torneio de classificação (1958-1973), a liga depois dele ("LEAGUE"), "1st Stage" / "2nd Stage" (1951, 1995-2000)
    (r"^qualif\w* stage tiebreak", "Fase classificatória - Desempate"), (r"^qualif", "Fase classificatória"),
    (r"^league$", "Primeira fase"), (r"^1st stage", "Primeira fase"), (r"^2nd stage", "Segunda fase"),
    (r"^third stage", "Terceira fase"),
    (r"^preliminary", "Fase preliminar"),
    # Gaúcho: títulos em português das páginas antigas
    (r"^fase preliminar", "Fase preliminar"), (r"^(turno único|quadrangular em turno único)", "Primeira fase"),
    (r"^1\.?\s*fase", "Primeira fase"), (r"^(triangular|quadrangular)( final)?$", "Fase final"),
    (r"^decis[ãa]o$", "Final"),
    (r"^jogo e.tra/final primeiro turno", "1º Turno - Final"), (r"^terceiro turno", "3º Turno"),
    (r"^(1|10|1\.|1º|1a|1o|1\*|1\"|primeiro)\s*\.?\s*\"?\s*turno$|^turno$", "1º Turno"),
    (r"^(2|20|2\.|2º|2\"|2a|2o|2Â°|segundo)\s*\.?\s*\"?\s*turno$|^returno$", "2º Turno"),
    (r"^\"miss[õo]es\" group first place playoff", "Primeira fase - Desempate"),
    (r"^-?\s*série a - segunda fase|^2 fase$", "Segunda fase"), (r"^(championship tournament)$", "Fase final"),
    (r"^championship playoff$", "Final"), (r"^(classification phase|fase constitutiva)$", "Primeira fase"),
    (r"^decis[ãa]o da quarta vaga$", "Desempate da vaga"), (r"^decagonal", "Segunda fase"),
    (r"^decis[ãa]o do segundo lugar$", "Desempate do vice"), (r"^decis[ãa]o do terceiro lugar$", "Disputa do 3º lugar"),
    (r"^(first place decision|first stage decision)$", "Primeira fase - Final"),
    (r"torneio da morte|^losers group - repescagem", "Torneio de rebaixamento"),
    (r"^(todos contra todos|resultados - primeira fase|geral primeira fase|first round - first phase|first round$|"
     r"first sub-stage)", "Primeira fase"),
    (r"^first round - second phase", "Segunda fase"), (r"^preliminar phase", "Fase preliminar"),
    (r"^hexagonal", "Fase final"),
    (r"tie-?break.*second stage", "Segunda fase - Desempate"), (r"tie-?break.*third stage", "Terceira fase - Desempate"),
    (r"second place playoff", "Desempate do vice"),
    (r"decide which team would be eliminated", "Desempate"), (r"1995 - final fase", "Fase final"),
    (r"^semfinals?$", "Semifinal"), (r"^final playoff", "Final"), (r"^classifica[çc][ãa]o final", "Fase final"),
    # 1977: três turnos, os dois primeiros com semifinal e final próprias
    (r"^first stage - first phase", "1º Turno"), (r"^first stage - semi", "1º Turno - Semifinal"),
    (r"^first stage - final", "1º Turno - Final"), (r"^second stage - first phase", "2º Turno"),
    (r"^second stage - semi", "2º Turno - Semifinal"), (r"^second stage - final", "2º Turno - Final"),
    (r"^(fase única|first stage|first phase|1st phase|1a fase|1ª fase|primeira fase|grupo único|group stage)", "Primeira fase"),
    (r"^(second (phase|stage|round)|2nd phase|2a fase|2ª fase|segunda fase)", "Segunda fase"),
    (r"^(third (phase|stage)|3rd phase|3a fase|terceira fase)(?!.*(semi|final))", "Terceira fase"),
    (r"^(fourth (phase|stage)|4th phase|quarta fase)(?!.*(semi|final))", "Quarta fase"),
    (r"serie c\s*-\s*-\s*fourth phase", "Quarta fase"),
    (r"round of 32", "Segunda fase"), (r"^(round of 16|1/8|eighth|oitavas)", "Oitavas de final"),
    (r"(quarter|quartas)", "Quartas de final"), (r"(semi)", "Semifinal"),
    (r"(final phase|final stage|quadrangular final|final standings)", "Fase final"),
    (r"(^|\W)finals?\W*$|final$|^final", "Final"), (r"knockout", "Mata-mata"),
]


def grupo_pt(g: str) -> str:
    """"Group A" -> "Grupo A"; "Green Group" -> "Grupo Verde"; "Série Branca (Torneio de Rebaixamento)" -> "Série Branca";
    "teams of Group 1 against teams of Group 2" (jogos entre os grupos) -> sem grupo."""
    g = (g or "").strip(" :")
    if re.match(r"teams\b", g, re.I):
        return ""
    g = re.sub(r"\s*\(.*\)$", "", g)
    cores = {"green": "Verde", "yellow": "Amarelo", "blue": "Azul", "white": "Branco", "red": "Vermelho", "black": "Preto",
             "gold": "Dourado", "silver": "Prata"}
    if (m := re.match(r"^(\w+) group$|^group (\w+)$", g, re.I)) and (m[1] or m[2]).lower() in cores:
        return f"Grupo {cores[(m[1] or m[2]).lower()]}"
    return re.sub(r"^group\b", "Grupo", g, flags=re.I)


def fase_turno(n: str, resto: str) -> str:
    """Fase de dentro de um turno (rsssf_es1._turno_nos_titulos: "2. Turno - Semifinals") -> "2º Turno - Semifinal"."""
    r = resto.lower()
    for padrao, sufixo in ((r"semi", " - Semifinal"), (r"quart|quarter", " - Quartas de final"),
                           (r"tie-?break|desempate|decis.o do grupo", " - Desempate"),
                           (r"^(first|1st|primeira|1\.?\s*[ºª]?\s*(fase|etapa|phase))", ""),
                           (r"^(second|2nd|segunda|2\.?\s*[ºª]?\s*(fase|etapa|phase))", " - Segunda fase"),
                           (r"quadrangular|triangular|pentagonal|final phase|fase final", " - Fase final"),
                           (r"final|finais|decis", " - Final")):
        if re.search(padrao, r):
            return f"{n}º Turno{sufixo}"
    return f"{n}º Turno"


def fase_pt(nome_fase: str) -> str:
    n = nome_fase.strip(" :")
    if n in ORDEM:   # já em português (rsssf_es1.FASE_ANO)
        return n
    if m := re.match(r"^([1-4])\. Turno(?: - (.*))?$", n):   # 1975-1996 (rsssf_es1._turno_nos_titulos)
        return fase_turno(m[1], m[2] or "")
    for padrao, pt in FASES_PT:
        if re.search(padrao, n, re.I):
            return pt
    return n


# nome da RSSSF -> código do ogol, de todas as temporadas já lidas (o mesmo clube em anos sem calendário no ogol)
JA_CASADOS: dict[str, str] = {}
# temporada -> (pares de clubes, clubes) dos jogos do Troféu do Interior na página da RSSSF (2017-2022)
TROFEU: dict[str, tuple[set, set]] = {}


def completar_sem_ogol(ano, mapa: dict, rs: list, og: list, log: list[str]) -> None:
    """Nomes da RSSSF sem clube no ogol daquela temporada: usa o clube do mesmo nome em outra temporada do Baiano;
    se nunca apareceu, vira clube só da RSSSF ("rs-..."), com o nome da página."""
    base = lambda s: re.sub(r"\b(?:f c|e c|a c|s c|g s|aa|ec|fc|ac|sc|cr|ge|rj)\b", " ", clubes_es1.norm(s)).split()
    for n, i in list(mapa.items()):
        if isinstance(n, str) and not _nome_ano(ano, n):   # o casado à mão só para umas temporadas não vale nas outras
            JA_CASADOS.setdefault(clubes_es1.norm(n), i)
            if clubes_es1.norm(n) not in _CODIGO_NORMA:   # "Paraná SC" (dado à mão) não é o "Paraná" de outros anos
                JA_CASADOS.setdefault(" ".join(base(n)), i)   # "PALMEIRAS" e "Palmeiras"; "Barra Mansa FC" e "Barra Mansa"
    sem = sorted({x for j in rs for x in (j.mandante, j.visitante)} - {n for n in mapa if isinstance(n, str)})
    fs = clubes_es1.fichas()
    # clubes do calendário do ogol deste ano ainda sem nome da RSSSF: o nome da página parecido, quando é um só
    usados = {i for k, i in mapa.items() if isinstance(k, str)}
    noms = nomes_ogol(ano, og)
    # nomes da página já casados com cada código (segunda grafia do mesmo clube na página: "RIACHUELO F. C" e "Riachuelo")
    for k, i in mapa.items():
        if isinstance(k, str) and i in noms:
            noms[i] = noms[i] | {k}
    def bate(a: str, b: str) -> bool:
        """As palavras do nome mais curto (sem siglas) estão todas no outro: "Riachuelo" e "Riachuelo-RJ" sim; "Americano FC" e
        "América" não."""
        ta, tb = set(base(a)), set(base(b))
        return bool(ta and tb) and (ta <= tb or tb <= ta)
    for n in list(sem):
        cands = [i for i, ns in noms.items() if any(bate(n, x) for x in ns if x)]
        livres = [i for i in cands if i not in usados]
        # um só clube do calendário com esse nome: o que ainda não tem nome da página, senão a segunda grafia do mesmo clube
        i = livres[0] if len(livres) == 1 else cands[0] if len(cands) == 1 else None
        if i:
            mapa[n] = i
            usados.add(i)
            sem.remove(n)
            log.append(f"{ano}: {n} — casado pelo nome com o clube do calendário do ogol deste ano ({nome(i)})")
    por_norma = {clubes_es1.norm(k): v for k, v in NOME_CODIGO.items()}
    for n in list(sem):   # tabelas de nomes dadas à mão (NOME_ANO, NOME_CODIGO)
        destino = _nome_ano(ano, n) or por_norma.get(clubes_es1.norm(n))
        if destino:
            mapa[n] = clubes_es1.sem_ogol(destino[3:], inteiro=True) if destino.startswith("rs:") else destino
            sem.remove(n)
            log.append(f"{ano}: {n} — casado à mão ({nome(mapa[n])})")
    for n in sem:
        i = JA_CASADOS.get(clubes_es1.norm(n)) or JA_CASADOS.get(" ".join(base(n)))
        if not i:   # o mesmo nome numa ficha do ogol (clube de temporadas lidas mais adiante: Atlético Sorocaba em 2003)
            achados = [k for k, f in fs.items() if not k.startswith("rs-") and clubes_es1.norm(n) in
                       {clubes_es1.norm(x) for x in (f.get("curto"), *f.get("nomes_ogol", [])) if x}]
            if not achados:   # sem as siglas e a caixa alta ("PALMEIRAS" de 1919 = "Palmeiras-RJ", que o ogol tem de 1920 em diante)
                achados = [k for k, f in fs.items() if not k.startswith("rs-") and base(n) and " ".join(base(n)) in
                           {" ".join(base(x)) for x in (f.get("curto"), *f.get("nomes_ogol", [])) if x}]
            i = achados[0] if len(achados) == 1 else None
        if i:
            mapa[n] = i
            log.append(f"{ano}: {n} — sem calendário no ogol nesta temporada; é o clube do mesmo nome em outras temporadas ({nome(i)})")
        else:
            mapa[n] = clubes_es1.sem_ogol(n)
            JA_CASADOS[clubes_es1.norm(n)] = mapa[n]
            JA_CASADOS.setdefault(" ".join(base(n)), mapa[n])   # "Paduano EC" (1992) = "Paduano" (1991)
            log.append(f"{ano}: {n} — clube que o ogol não tem; entra só pela RSSSF")
    for j in rs:   # chaves por grupo, como as de mapear_nomes
        for n in (j.mandante, j.visitante):
            mapa.setdefault((n, j.fase, j.grupo), mapa.get(n))


def nome(cid: str) -> str:
    return clubes_es1.exibicao().get(cid, {}).get("clube", cid)


# --------------------------------------------------------------------------------------------- classificação

def pontos_vitoria(ano) -> int:
    return 3 if int(str(ano)[:4]) >= 1995 else 2


def ajustes_wiki(ano: int, ids_do_ano: set[str]) -> dict[str, int]:
    """Punições de pontos na Wikipédia em inglês (adjust_points), com o nome casado ao código do ogol."""
    saida = {}
    fs = clubes_es1.exibicao()
    for nome_w, v in wiki.ajustes(ano).items():
        cands = sorted(((_sim(nome_w, fs[i]["clube"]), i) for i in ids_do_ano if i in fs), reverse=True)
        if cands and cands[0][0] >= 0.75 and v:
            saida[cands[0][1]] = v
    return saida


# problemas que param a importação antes de gravar o pacote (main): fase sem lugar em ORDEM, TURNO_ALCANCE ou
# FORA_DO_ALCANCE (antes ia para o topo, logo abaixo do campeão: BRARJ1-002) e vice da tabela diferente do da Wikipédia
# (a decisão vai em VICES_MANUAIS, com o motivo: BRMT1-001)
PARAR: list[str] = []


def _chave_vice(s: str) -> str:
    """"Internacional-RS", "Internacional (Porto Alegre)", "ADRC Icasa" -> chave sem UF, acento, parênteses e sigla."""
    s = unicodedata.normalize("NFD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"-[a-z]{2}\b|\(.*?\)|\[.*?\]", "", s)
    s = re.sub(r"\b(fc|ec|sc|ac|adrc|aa|clube|club|futebol|esporte|sport|de|do|da)\b", " ", s)
    return re.sub(r"[^a-z0-9]", "", s)


def _achar_vice(ano, partidas: list[Partida], wiki: str) -> str | None:
    """O clube da edição com o nome do vice da Wikipédia: campeao_oficial e, sem ele, a chave do nome (sem UF e sigla)."""
    oficial = campeao_oficial(ano, partidas, {}, {str(ano): wiki})
    if oficial:
        return oficial
    alvo = _chave_vice(wiki.split(" / ")[0])
    fs = clubes_es1.fichas()
    ids = {x for p in partidas for x in (p.mandante, p.visitante)}
    achados = [i for i in ids if alvo and any(_chave_vice(n) == alvo for n in
                                              (nome(i), *(fs.get(i, {}).get("nomes_ogol") or []), fs.get(i, {}).get("curto", "")))]
    return achados[0] if len(achados) == 1 else None


def classificacao(ano: int, partidas: list[Partida], tabs: list[tuple], ajustes: dict[str, int], campeao: str | None,
                  log: list[str], ajustes_fase: dict | None = None) -> list[dict]:
    """Campeão, co-campeões e vice em cima (D-02); depois a fase alcançada e, na mesma fase, os pontos da última fase que o
    clube jogou (a tabela da fase final, triangular ou hexagonal: D-02), os pontos sem a fase classificatória, o total
    (com punições), vitórias, saldo e gols pró.
    Vice: o outro clube da final de dois clubes; VICES_MANUAIS, quando a decisão foi dada à mão; senão, o 2º da tabela,
    conferido com a Wikipédia (VICES_WIKI): quando divergem, a importação para (PARAR).
    Quando a RSSSF publica a classificação geral com todos os clubes, ela fecha com os jogos e começa pelo campeão e pelo
    vice, vale a ordem dela."""
    camp = campanha(partidas)
    pv = pontos_vitoria(ano)
    ordem_fase: dict[str, float] = {}
    for p in partidas:
        if p.fase in ordem_fase:
            continue
        if p.fase in FORA_DO_ALCANCE:
            ordem_fase[p.fase] = 0
        elif p.fase in TURNO_ALCANCE:
            ordem_fase[p.fase] = TURNO_ALCANCE[p.fase]
        elif p.fase in ORDEM:
            ordem_fase[p.fase] = ORDEM[p.fase]
        else:
            ordem_fase[p.fase] = 0
            PARAR.append(f"{ano}: fase {p.fase!r} sem lugar em ORDEM, TURNO_ALCANCE ou FORA_DO_ALCANCE")
    alcance: dict[str, float] = defaultdict(int)
    for p in partidas:
        for c in (p.mandante, p.visitante):
            alcance[c] = max(alcance[c], ordem_fase[p.fase])
    divididos = set(CAMPEOES_DIVIDIDOS.get(str(ano), []))
    co = {c for c in camp if c != campeao and nome(c) in divididos}
    final = [p for p in partidas if p.fase == "Final"]
    vice = None
    if campeao and final:
        fin = {x for p in final for x in (p.mandante, p.visitante)} - {campeao} - co
        vice = next(iter(fin)) if len(fin) == 1 else None
    manual = VICES_MANUAIS.get(str(ano))
    if campeao and manual:
        achados = [c for c in camp if nome(c) == manual[0]]
        if achados:
            vice = achados[0]
        else:   # a página só traz parte da fase (Catarinense 1967): ninguém da tabela é o vice; edicoes.csv leva o da lista
            log.append(f"{ano}: vice de VICES_MANUAIS ({manual[0]}) não está nos jogos; ninguém leva \"vice\" na classificação")
    def pts(c):
        x = camp[c]
        return pv * x[1] + x[2] + ajustes.get(c, 0)
    # pontos sem a fase classificatória e o torneio de rebaixamento (que só parte dos clubes jogou): desempatam antes do
    # total (1921: o Luzitano, que jogou o torneio eliminatório, passava o Atlético, vice); a Repescagem (o grupo dos
    # perdedores de 1977, D-294) conta: dentro do bloco vale a campanha toda (D-306; RC5-584: o Santos à frente do Leão)
    camp_nivel = campanha([p for p in partidas if ordem_fase[p.fase] >= 1 or p.fase == "Repescagem"])
    ajustes_fase = ajustes_fase or {}
    fases_jogos = {p.fase for p in partidas}
    def aj(c, fases):   # punições e bônus das fases dadas (punicoes.das_tabelas)
        # (o ajuste de uma tabela de fase sem jogos vale em toda conta: o -5 do São Francisco do BA 1997 está na tabela
        # "Fase final" e os jogos na "Segunda fase"; RC5-488)
        return sum(d for (f, k), d in ajustes_fase.items() if k == c and (f in fases or f not in fases_jogos))
    def pts_nivel(c):
        # ... só quando há fase de liga a partir da 1ª: sem ela, seriam os pontos do mata-mata, e quem cai na mesma fase fica
        # pela campanha toda (D-02 A; MS 2000 e 2011: a "Fase classificatória" é a 1ª fase de todos e depois só há mata-mata,
        # e o Paranaibense, 25 pontos, ficava à frente do Corinthians, 26; RC5-014, BRMS1-002)
        if not any(ordem_fase[f] >= 1 for f in fases_liga):
            return 0
        x = camp_nivel.get(c)
        return pv * x[1] + x[2] + aj(c, {f for f, o in ordem_fase.items() if o >= 1}) if x else 0
    # pontos da última fase que o clube jogou (a de alcance igual ao dele): a tabela da fase final ordena quem chegou a ela
    na_ultima: dict[str, list] = defaultdict(list)
    for p in partidas:
        for c in (p.mandante, p.visitante):
            if ordem_fase[p.fase] == alcance[c]:
                na_ultima[c].append(p)
    # (a Repescagem, fora do alcance e jogada depois, é a última fase de quem a jogou: no grupo dos perdedores de 1977 o
    # empate de campanha do Leão e do Santos se desfazia pela 1ª fase; RC5-584)
    for c in {x for p in partidas if p.fase == "Repescagem" for x in (p.mandante, p.visitante)}:
        na_ultima[c] = [p for p in partidas if p.fase == "Repescagem" and c in (p.mandante, p.visitante)]
    # ... só quando ela é de liga (algum clube enfrenta dois ou mais): quem caiu no mata-mata (semifinal, quartas) fica pelos
    # pontos da campanha (D-02 A; RC5-014: o Limoeiro de 2004 do Cearense, 27 pontos, tinha caído de 3º para 6º)
    rivais: dict[tuple, set] = defaultdict(set)
    for p in partidas:
        rivais[(p.fase, p.mandante)].add(p.visitante)
        rivais[(p.fase, p.visitante)].add(p.mandante)
    fases_liga = {f for (f, _), r in rivais.items() if len(r) >= 2}
    def pts_ultima(c):
        if not any(p.fase in fases_liga for p in na_ultima[c]):
            return 0
        x = campanha(na_ultima[c]).get(c)
        return pv * x[1] + x[2] + aj(c, {p.fase for p in na_ultima[c]}) if x else 0
    # D-263 (29/12): a fase alcançada (D-02); na mesma fase, os pontos da última fase, em pontos por jogo só quando os
    # eliminados dela vêm de grupos de tamanhos diferentes (D-247 A; RC5-260: MS 2000 e 2008, RO 2020); depois a campanha
    # e o desempate (vitórias, saldo, gols pró). A ordem de 29/12 (pontos por jogo para todos) mudava 131 terceiros (RC5-446)
    clubes_grupo: dict[tuple, set] = defaultdict(set)
    rivais_grupo: dict[tuple, set] = defaultdict(set)   # (fase, grupo, clube) -> adversários no grupo
    for p in partidas:
        clubes_grupo[(p.fase, p.grupo)].update((p.mandante, p.visitante))
        rivais_grupo[(p.fase, p.grupo, p.mandante)].add(p.visitante)
        rivais_grupo[(p.fase, p.grupo, p.visitante)].add(p.mandante)
    # ... só quando todos os que pararam no mesmo alcance jogaram a mesma fase de liga, em grupos de tamanhos diferentes
    # (turnos e fases diferentes no mesmo alcance ficam pelos pontos)
    fases_nivel: dict = defaultdict(set)   # alcance -> fases de liga da última fase de quem parou nele
    grupos_nivel: dict = defaultdict(set)  # alcance -> grupos (fase, grupo) dessas fases
    for c in camp:
        # só grupo de liga (o clube enfrentou dois ou mais nele): a chave do interior é mata-mata (SE 1943-1958: a "Fase
        # regional" junta a liga da capital e as chaves do interior; RC5-448)
        gs = {(p.fase, p.grupo) for p in na_ultima[c] if len(rivais_grupo[(p.fase, p.grupo, c)]) >= 2}
        fases_nivel[alcance[c]].update({f for f, _ in gs} or {None})   # None: a última fase não é de liga
        grupos_nivel[alcance[c]].update(gs)
    def por_jogo(a):
        tamanhos = {len(clubes_grupo[g]) for g in grupos_nivel[a]}
        # e todos os grupos com nome (jogos da fase sem grupo junto de grupos com nome são cruzamentos ou leitura
        # incompleta, não grupos de tamanhos diferentes: MT 1980, PR 1965 e 1983, RS 1996)
        return (len(fases_nivel[a]) == 1 and None not in fases_nivel[a] and len(tamanhos) > 1
                and all(g for _, g in grupos_nivel[a]))
    # D-268 e D-295 (30/12): entre os que pararam no mesmo alcance, só quando há isento (alguém pulou uma fase, ou o grupo
    # de uma fase, anterior à última que jogou: RS 2000, o Internacional, isento dos grupos da 1ª fase) contam só as fases
    # que todos jogaram: a última de liga (as da mesma ordem somam) ou, sem liga comum, os jogos de mata-mata comuns
    # (D-292). Sem isento, a campanha toda (D-02 A, D-295), e os pontos da última fase só para quem chegou à fase
    # final. O expulso que parou antes não é isento (RO 1975)
    fases_clube: dict[str, set] = defaultdict(set)   # fases de liga com alcance
    fora_clube: dict[str, set] = defaultdict(set)   # o torneio de rebaixamento de cada clube
    sinal: dict[str, set] = defaultdict(set)   # (fase, False) das fases com alcance que o clube jogou, sem as de turno
    jogou: dict[str, set] = defaultdict(set)   # todas as fases com alcance que o clube jogou (o mata-mata da D-292)
    for p in partidas:
        o = ordem_fase.get(p.fase, 0)
        for c in (p.mandante, p.visitante):
            if p.fase in fases_liga and o > 0:
                fases_clube[c].add(p.fase)
            elif p.fase in fases_liga:
                fora_clube[c].add(p.fase)
            # (sem as fases de dentro de um turno: o mata-mata de turno não é isenção, AP 2000; sem os desempates, que só
            # alguns jogam: PR 1981, RC5-582; e só a fase, sem o grupo: o rótulo de grupo partido não é isenção, CE 2024,
            # RO 1997, AP 1976, RC5-579)
            if o > 0 and "Turno" not in p.fase and "Desempate" not in p.fase:
                sinal[c].add((p.fase, False))
            if o > 0:
                jogou[c].add(p.fase)
    nivel: dict = defaultdict(list)
    for c in camp:
        nivel[alcance[c]].append(c)
    fases_comuns: dict = {}
    rebaix_comum: dict = {}
    isento: dict = {}
    for a, cs in nivel.items():
        # quando todos do nível jogaram o mesmo torneio de rebaixamento (fora do alcance, jogado depois), ele decide entre
        # eles: o rebaixado não fica à frente de quem se salvou (PE 2020, RC5-478)
        rebaix = set.intersection(*(fora_clube[c] for c in cs))
        rebaix_comum[a] = rebaix if rebaix and len(cs) > 1 else set()
        todas = set().union(*(sinal[c] for c in cs))
        def pulou(c):
            topo = max((ordem_fase.get(f, 0) for f, _ in sinal[c]), default=0)
            return any(x not in sinal[c] and ordem_fase.get(x[0], 0) < topo for x in todas)
        isento[a] = len(cs) > 1 and any(pulou(c) for c in cs)
        comuns = set.intersection(*(sinal[c] for c in cs))
        liga = {f for f, _ in comuns if f in fases_liga}
        topo_f = max((ordem_fase.get(f, 0) for f in liga), default=None)
        fases_comuns[a] = ({f for f in liga if ordem_fase.get(f, 0) == topo_f} if liga else
                           set.intersection(*(jogou[c] for c in cs)))
    camp_fases: dict = {}
    def pts_fases(c, fs):
        k = frozenset(fs)
        if k not in camp_fases:
            camp_fases[k] = campanha([p for p in partidas if p.fase in fs])
        x = camp_fases[k].get(c)
        return pv * x[1] + x[2] + aj(c, fs) if x else 0
    def ult(c):
        a = alcance[c]
        if por_jogo(a):
            j = (campanha(na_ultima[c]).get(c) or [0])[0]
            return pts_ultima(c) / j if j else 0
        if rebaix_comum[a]:
            return pts_fases(c, rebaix_comum[a])
        if isento[a]:
            return pts_fases(c, fases_comuns[a]) if fases_comuns[a] else pts(c)
        return pts_ultima(c) if alcance[c] == max_alcance else 0
    max_alcance = max(alcance.values(), default=0)
    # a disputa do 3º lugar decide o 3º e o 4º antes de qualquer conta (D-295; RC5-512: MT 2020 Luverdense, PE 2015 Sport)
    terceiro = quarto = None
    disputa = [p for p in partidas if re.search(r"(?i)3º lugar|terceiro lugar|third place", p.fase)]
    lados3 = {x for p in disputa for x in (p.mandante, p.visitante)}
    if len(lados3) == 2 and not (lados3 & ({campeao, vice} | set(co))):
        cd = campanha(disputa)
        a3, b3 = sorted(lados3)
        pen = next(((p.pen_m, p.pen_v) if p.mandante == a3 else (p.pen_v, p.pen_m)
                    for p in reversed(disputa) if p.pen_m is not None), (0, 0))
        va = (pv * cd[a3][1] + cd[a3][2], cd[a3][4] - cd[a3][5], pen[0])
        vb = (pv * cd[b3][1] + cd[b3][2], cd[b3][4] - cd[b3][5], pen[1])
        if va != vb:
            terceiro, quarto = (a3, b3) if va > vb else (b3, a3)
    # D-331: os pontos da última fase só desempatam quando ela é uma fase de verdade; o estágio (liga só, sem grupos, com os
    # mesmos clubes da fase anterior: um turno) não (PE 2002 Central 4º; RC5-642)
    clubes_da_fase: dict = defaultdict(set)
    for p in partidas:
        clubes_da_fase[p.fase].update((p.mandante, p.visitante))
    def estagio(c):
        fs = {p.fase for p in na_ultima[c]}
        ant = max((o for o in set(ordem_fase.values()) if 1 <= o < alcance[c]), default=None)
        if not fs or ant is None:
            return False
        cant = set().union(*(clubes_da_fase[f] for f, o in ordem_fase.items() if o == ant))
        cult = set().union(*(clubes_da_fase[f] for f in fs))
        return bool(cant) and cult == cant and all(not p.grupo for p in partidas if p.fase in fs)
    def desempate_d332(c):   # D-332: quem perdeu por W.O. na última fase fica atrás de quem perdeu em campo (RC5-735)
        return (any((p.especial == "wo-m" and p.visitante == c) or (p.especial == "wo-v" and p.mandante == c)
                    for p in na_ultima[c]),)
    def desempate_d321(c):   # D-321: com isento, o empate nos pontos das fases comuns sai pelas vitórias e o saldo nelas
        a = alcance[c]
        if por_jogo(a) or rebaix_comum[a] or not isento[a] or not fases_comuns[a]:
            return ()
        k = frozenset(fases_comuns[a])
        if k not in camp_fases:
            camp_fases[k] = campanha([p for p in partidas if p.fase in k])
        x = camp_fases[k].get(c) or [0] * 6
        return (-x[1], -(x[4] - x[5]))
    def desempate_d247(c):   # D-247 A: depois dos pontos por jogo, saldo e gols pró por jogo da fase (ES 1977; RC5-491)
        if not por_jogo(alcance[c]):
            return ()
        xu = campanha(na_ultima[c]).get(c) or [0] * 6
        return (-(xu[4] - xu[5]) / xu[0], -xu[4] / xu[0]) if xu[0] else (0, 0)
    def chave(c):
        x = camp[c]
        # (no empate de campanha, os pontos da última fase do clube desempatam antes das vitórias: MA 1974, o Sampaio, 3
        # pontos no Third Stage, à frente do Ferroviário, 2; RC5-480)
        return (c != campeao, c not in co, c != vice, c != terceiro, c != quarto, -alcance[c], -ult(c),
                *(desempate_d332(c) if isento[alcance[c]] else ()), *desempate_d321(c), *desempate_d247(c),
                -pts_nivel(c), -pts(c),
                -(0 if estagio(c) else pts_ultima(c)), -x[1], -(x[4] - x[5]), -x[4], nome(c))
    ordem = sorted(camp, key=chave)
    # o vice calculado (o 2º da tabela) fica pela ordem sem os pontos por jogo (D-262: o vice vem das fontes)
    def chave_vice(c):
        x = camp[c]
        return (-alcance[c], -pts_ultima(c), -pts_nivel(c), -pts(c), -x[1], -(x[4] - x[5]), -x[4], nome(c))
    if campeao and vice is None and not manual:
        resto = sorted((c for c in camp if c != campeao and c not in co), key=chave_vice)
        vice = resto[0] if resto else None
        ordem = sorted(camp, key=chave)
        if vice and VICES_WIKI.get(str(ano)):
            oficial = _achar_vice(ano, partidas, VICES_WIKI[str(ano)])
            if oficial == vice or str(ano) in VICE_PELA_TABELA or str(ano) in SEM_VICE:
                pass
            elif str(ano) in VICE_PELA_WIKI and oficial and oficial != campeao:
                vice = oficial
                ordem = sorted(camp, key=chave)
                log.append(f"{ano}: vice pela Wikipédia: {nome(vice)} ({VICE_PELA_WIKI[str(ano)]})")
            else:
                PARAR.append(f"{ano}: vice pela tabela {nome(vice)}; pela Wikipédia {VICES_WIKI[str(ano)]}"
                             f"{' = ' + nome(oficial) if oficial else ' (não achado nos jogos)'}")
    # classificação geral publicada pela RSSSF (todos os clubes da edição)
    geral = [(tb, linhas) for tb, linhas, _ in tabs if len(linhas) >= len(camp) and len(tb.linhas) >= len(camp)]
    fonte = "calculada (fase alcançada, pontos da última fase, pontos, vitórias, saldo, gols pró)"
    if geral:
        tb, linhas = geral[-1]
        bate = sum(camp.get(c) == v for c, v in linhas.items())
        topo = list(linhas)[:2]
        # a ordem das linhas é a ordem da tabela; só quando ela começa pelo campeão e pelo vice da final (2013: a "Final
        # Standings" é a soma dos pontos, com o Juazeirense em 1º)
        # ... e a classificação final que a página publica ("Final standings", "Classificação final") vale mesmo quando
        # os números não fecham com os jogos (D-263 e D-74; RC5-014: CE 2009 Ferroviário 3º, CE 2011 Fortaleza 3º)
        # ... mas a marcada que vem antes do último jogo (a de uma fase: a "Final table" da Taça Guanabara, RJ 2022; a da 1ª
        # fase do 2º turno, RN 1997) só vale quando os jogos de cada clube são os da campanha toda (RC5-585; a do alto da
        # página, igual à do fim, vale: GO 1999); e a de soma de pontos nunca (D-296)
        ultimo_jogo = max((p.linha or 0 for p in partidas), default=0)
        jogos = sum(camp.get(c, [None])[0] == v[0] for c, v in linhas.items())
        final_pag = getattr(tb, "classificacao_final", False) and (tb.linha > ultimo_jogo or jogos >= 0.8 * len(linhas))
        if ((bate >= 0.9 * len(camp) or final_pag) and not getattr(tb, "soma", False)
                and (not campeao or topo[0] == campeao) and (not vice or topo[1:] == [vice] or co)):
            ordem = list(linhas) + [c for c in ordem if c not in linhas]
            fonte = "RSSSF (classificação geral publicada)"
    # a classificação final que a página publica vale do 3º para baixo também quando o 2º dela não é o vice do pacote ou
    # quando faltam clubes nela (D-263 item 4 e D-74; RC5-490: CE 1994 "Overall Table", RO 1975, PI 1961), mas só a da
    # EDIÇÃO (RC5-517 a 519, D-296): depois do último jogo da página (não a tabela de uma fase, nem a do rebaixamento), com
    # o campeão em 1º (a de soma de pontos não vale, esteja o campeão onde estiver: D-296, RC5-586 e 587; nem a do modelo
    # "PTS M W D L GP GA GD AVG", rsssf.Tabela.soma) e com todos os nomes ligados a clubes (senão fica de fora, com aviso);
    # a do alto da página, antes dos jogos, vale quando os jogos de cada clube são os da campanha (AL 2007 "Overall
    # Table", RC5-588).
    # Campeão, co-campeões e vice ficam em cima; os que ela não traz vão depois
    if fonte.startswith("calculada"):
        ultimo_jogo = max((p.linha or 0 for p in partidas), default=0)
        finais = [(tb, linhas) for tb, linhas, _ in tabs
                  if getattr(tb, "classificacao_final", False) and not getattr(tb, "soma", False)
                  and len(linhas) >= 0.5 * len(camp) and list(linhas)[:1] in ([campeao], *[[c] for c in co])
                  and (tb.linha > ultimo_jogo
                       or sum(camp.get(c, [None])[0] == v[0] for c, v in linhas.items()) >= 0.8 * len(linhas))]
        if finais and len(finais[-1][1]) < len(finais[-1][0].linhas):
            log.append(f"{ano}: AVISO a classificação final da página tem nome que não liga a clube; fica a ordem calculada")
        elif finais:
            tb, linhas = finais[-1]
            topo_c = [c for c in ordem if c == campeao or c in co or c == vice]
            # (o clube que ela não traz e foi mais longe que todos os dela fica acima deles: a tabela da liga da capital,
            # antes das finais estaduais, não passa o semifinalista do interior, PR 1941 Jacarezinho; D-02. Quem parou numa
            # fase que os dela também jogaram fica depois, como antes: GO 1959 Ipiranga e Ceres)
            meio = [c for c in linhas if c not in topo_c]
            teto = max((alcance[x] for x in meio), default=0)
            fora = [c for c in ordem if c not in topo_c and c not in linhas]
            # (entre eles, a ordem de outra tabela final da página que os traga: a do Interior no SE 1953, RC5-639)
            pos_outra: dict = {}
            for tb2, l2, _ in tabs:
                if tb2 is not tb and getattr(tb2, "classificacao_final", False) and not getattr(tb2, "soma", False):
                    for k2, c2 in enumerate(l2):
                        pos_outra.setdefault(c2, k2)
            # (só entre os que a outra tabela traz, nas vagas que já eram deles: PB 1943, a tabela partida pelo "19 de Março")
            vagas = [k for k, c in enumerate(fora) if c in pos_outra]
            for k, c in zip(vagas, sorted((fora[k] for k in vagas), key=lambda c: pos_outra[c])):
                fora[k] = c
            ordem = topo_c + [c for c in fora if alcance[c] > teto] + meio + [c for c in fora if alcance[c] <= teto]
            fonte = "RSSSF (classificação final publicada, do 3º para baixo)"
    # clube com os jogos anulados pela federação depois do campeonato: vai para o fim da classificação (NO_FIM)
    fim = [c for c in ordem if nome(c) in NO_FIM.get(str(ano), {})]
    if fim:
        ordem = [c for c in ordem if c not in fim] + fim
        log.append(f"{ano}: no fim da classificação: {', '.join(nome(c) for c in fim)} (NO_FIM)")
    saida = []
    for i, c in enumerate(ordem, 1):
        x = camp[c]
        saida.append({"pos": i, "clube": c, "j": x[0], "v": x[1], "e": x[2], "d": x[3], "gp": x[4], "gc": x[5], "pts": pts(c),
                      "ajuste": ajustes.get(c, 0), "fonte": fonte})
    return saida


ORDEM = {"Fase única": 1, "Primeira fase": 1, "Segunda fase": 2, "Terceira fase": 3, "Quarta fase": 4, "Mata-mata": 5, "Primeira fase eliminatória": 5,
         "Oitavas de final": 6, "Quartas de final": 7, "Semifinal": 8, "Fase final": 9, "Final": 10,
         # os turnos e as suas semifinais e finais ficam juntos na 1ª fase (do 3º lugar em diante vale a soma dos pontos);
         # a fase preliminar vem antes
         "Fase preliminar": 0.5, "1º Turno": 1, "1º Turno - Semifinal": 1.3, "1º Turno - Final": 1.6, "2º Turno": 2,
         "2º Turno - Semifinal": 2.3, "2º Turno - Final": 2.6, "3º Turno": 3, "Primeira fase - Desempate": 1.5,
         "Torneio de rebaixamento": 2.8,
         # Mineiro: o torneio de classificação (1958-1973) vem antes de tudo; desempates logo depois da sua fase; a final
         # entre os vencedores dos turnos de 1983 depois dos turnos
         "Fase classificatória": 0.5, "Fase classificatória - Desempate": 0.6, "Segunda fase - Desempate": 2.5,
         "Primeira fase - Final": 2.9, "Disputa do 3º lugar": 8.5,
         # Gaúcho até 1960: as decisões de zona e região vêm antes da fase estadual; 2009-2013: quartas de cada turno
         "Fase regional": 0.4, "1º Turno - Quartas de final": 1.2, "2º Turno - Quartas de final": 2.2,
         "Repescagem": 2.7, "Terceira fase - Desempate": 3.5,
         # desempate do 2º lugar, fora da tabela (plano de coleta, 2.2: o nome começa por "Desempate")
         "Desempate do vice": 9.5, "Desempate da vaga": 1.5,
         # Baiano: 4º turno (1973), torneio extra dos eliminados (1995) e os desempates fora da tabela
         "4º Turno": 4, "Torneio extra": 2.8, "Desempate do 7º lugar": 1.5, "Desempate do 2º turno": 2.5, "Desempate": 2.5,
         "Desempate do rebaixamento": 2.9, "Desempate do ponto extra": 1.5, "Desempate da vaga em 1982": 9.6,
         # Baiano: a fase final de cada turno (quadrangular ou triangular) e as fases de todos os turnos juntos
         "1º Turno - Fase final": 1.5, "2º Turno - Fase final": 2.5, "3º Turno - Fase final": 3.5, "3º Turno - Final": 3.6,
         "4º Turno - Fase final": 4.5, "4º Turno - Final": 4.6, "Turnos - Segunda fase": 4.7, "Turnos - Semifinal": 4.8,
         "Turnos - Fase final": 4.85, "Turnos - Final": 4.9}
# 1975-1996: as fases de dentro de cada turno (rsssf_es1._turno_nos_titulos)
for _n in range(1, 5):
    for _suf, _d in (("", 0), (" - Segunda fase", 0.1), (" - Desempate", 0.15), (" - Quartas de final", 0.2),
                     (" - Semifinal", 0.3), (" - Fase final", 0.5), (" - Final", 0.6)):
        ORDEM.setdefault(f"{_n}º Turno{_suf}", _n + _d)
# fases que não são avanço na classificação: quem as joga fica com a fase anterior (o torneio de rebaixamento)
FORA_DO_ALCANCE = {"Torneio de rebaixamento", "Repescagem", "Torneio extra", "Desempate do rebaixamento",
                   "Desempate da vaga em 1982"}
# turnos: valem como a 1ª fase para a fase alcançada (a ordem entre eles sai dos pontos)
TURNO_ALCANCE = {"1º Turno": 1, "1º Turno - Semifinal": 1, "1º Turno - Final": 1, "2º Turno": 1, "2º Turno - Semifinal": 1,
                 "2º Turno - Final": 1, "3º Turno": 1, "Primeira fase - Desempate": 1,
                 "Fase classificatória - Desempate": 0.5, "Segunda fase - Desempate": 2, "Primeira fase - Final": 1,
                 "Fase regional": 0.4, "1º Turno - Quartas de final": 1, "2º Turno - Quartas de final": 1,
                 "Terceira fase - Desempate": 3, "Desempate do vice": 9, "Desempate da vaga": 1,
                 "4º Turno": 1, "Desempate do 7º lugar": 1, "Desempate do 2º turno": 1, "Desempate": 2,
                 "Desempate do ponto extra": 1, "1º Turno - Fase final": 1, "2º Turno - Fase final": 1,
                 "3º Turno - Fase final": 1, "3º Turno - Final": 1, "4º Turno - Fase final": 1, "4º Turno - Final": 1,
                 "Turnos - Segunda fase": 1, "Turnos - Semifinal": 1, "Turnos - Fase final": 1, "Turnos - Final": 1}
for _f in ORDEM:
    if re.match(r"[1-4]º Turno", _f):
        TURNO_ALCANCE.setdefault(_f, 1)


# --------------------------------------------------------------------------------------------- uma edição

# temporada -> vice pela Wikipédia (tabela de resultados), para a conferência do vice; campeoes() preenche
VICES_WIKI: dict[str, str] = {}
# temporada -> vice pela lista da RSSSF (não tem); campeoes() preenche
VICES_RSSSF: dict[str, str] = {}

# campeão que a lista da RSSSF não traz: temporada -> (nome, motivo)
CAMPEOES_MANUAIS: dict[str, tuple[str, str]] = {
    # a lista da RSSSF (escamp.htm) vai até 2024
    "2025": ("Rio Branco Atlético Clube", "a lista da RSSSF vai até 2024; página da RSSSF, Futebol Nacional e Wikipédia (Rio Branco)"),
    "2026": ("Porto Vitória Futebol Clube", "a lista da RSSSF vai até 2024; página da RSSSF, Futebol Nacional e Wikipédia "
                                            "(Porto Vitória)"),
}
# os nomes das listas de campeões (RSSSF, Wikipédia e vices da Wikipédia) -> clube (código do ogol ou "rs:<nome>"): o
# casamento pelo texto confundia "Sociedade Desportiva Serra" com a Desportiva e "Rio Branco-VN" com o Rio Branco AC
NOME_LISTA: dict[str, str] = {
    **_nomes("3426", "Rio Branco Atlético Clube", "Rio Branco"),
    **_nomes("208784", "Rio Branco Futebol Clube", "Rio Branco-VN"),
    **_nomes("3224", "Associação Desportiva Ferroviária", "Desportiva Ferroviária", "Desportiva Capixaba"),
    **_nomes("3537", "Vitória Futebol Clube", "Vitória"), **_nomes("3474", "Sociedade Desportiva Serra Futebol Clube", "Serra"),
    **_nomes("3466", "Associação Atlética São Mateus", "São Mateus"),
    **_nomes("18516", "Associação Atlética Colatina", "AA Colatina"), **_nomes("8451", "CTE Colatina"),
    **_nomes("20122", "Linhares Esporte Clube", "Linhares EC"), **_nomes("9783", "Linhares Futebol Clube", "Linhares FC"),
    **_nomes("3236", "Estrela do Norte Futebol Clube", "Estrela do Norte"), **_nomes("3163", "Cachoeiro Futebol Clube", "Cachoeiro"),
    **_nomes("43250", "Esporte Clube Aracruz", "Aracruz"), **_nomes("44192", "Real Noroeste Futebol Clube", "Real Noroeste"),
    **_nomes("56556", "Clube Atlético Itapemirim", "Atlético Itapemirim"), **_nomes("102019", "Porto Vitória Futebol Clube",
                                                                                     "Porto Vitória"),
    **_nomes("3090", "Alegrense Futebol Clube", "Alegrense"), **_nomes("20113", "Ibiraçu Esporte Clube", "Ibiraçu"),
    **_nomes("20128", "Muniz Freire Futebol Clube", "Muniz Freire"), **_nomes("35176", "Espírito Santo"),
    **_nomes("13252", "Jaguaré"), **_nomes("262496", "Nova Venécia"),
    **_nomes("rs:América", "América Futebol Clube", "América"), **_nomes("rs:Americano", "Americano Futebol Clube", "Americano"),
    **_nomes("rs:Caxias", "Caxias Futebol Clube", "Caxias"), **_nomes("rs:Santo Antônio", "Santo Antônio Futebol Clube",
                                                                      "Santo Antônio"),
    **_nomes("rs:Floriano", "Floriano Futebol Clube", "Floriano"), **_nomes("rs:Guarapari", "Guarapari Esporte Clube", "Guarapari"),
    **_nomes("rs:Comercial de Castelo", "Comercial de Castelo"), **_nomes("rs:Comercial de Muqui", "Comercial de Muqui"),
    **_nomes("rs:Ordem e Progresso", "Ordem e Progresso"), **_nomes("rs:União Colatinense", "União Colatinense"),
    **_nomes("rs:Vale do Rio Doce", "Vale do Rio Doce"), **_nomes("rs:Ferroviário", "Ferroviário"), **_nomes("rs:Viminas", "Viminas"),
    **_nomes("rs:Santos de Aribiri", "Santos"),
}
# títulos divididos (D-07): temporada -> clubes campeões; o 1º fica em campeao e o outro na coluna co_campeao de
# edicoes.csv (formato do agente 1, 23/11)
CAMPEOES_DIVIDIDOS: dict[str, list[str]] = {}
# edições sem jogos (edicoes.SEM_JOGOS): temporada -> (campeão, vice), cada um o código do ogol ou "rs:<nome>" (como em
# NOME_CODIGO; vice vazio: indefinido). Campeão pelas três listas (RSSSF, Wikipédia e Futebol Nacional), que concordam; vice
# por duas das três fontes (Wikipédia, Futebol Nacional e a página da RSSSF): só a Wikipédia (1918, 1924, 1928, 1931, 1937,
# 1939, 1946 e 1949) ou nenhuma (1920, 1922, 1923, 1925, 1933-1935, 1938 e 1941): indefinido (escopo de 22/12/2026)
PODIO_SEM_JOGOS: dict[str, tuple[str, str]] = {
    "1918": ("3426", ""), "1920": ("3537", ""), "1922": ("rs:América", ""), "1923": ("rs:América", ""),
    "1924": ("3426", ""), "1925": ("rs:América", ""), "1928": ("rs:América", ""),
    "1930": ("3426", "3163"),   # Wikipédia e Futebol Nacional (Cachoeiro, com os 2 jogos da final no Futebol Nacional)
    "1931": ("rs:Santo Antônio", ""), "1933": ("3537", ""), "1934": ("3426", ""), "1935": ("3426", ""), "1937": ("3426", ""),
    "1938": ("3426", ""), "1939": ("3426", ""), "1941": ("3426", ""),
    "1943": ("3537", "rs:Caxias"),   # as três (a página só com a classificação final)
    "1946": ("3426", ""), "1949": ("3426", ""),
    "1952": ("3537", "rs:Ordem e Progresso"),   # Wikipédia e Futebol Nacional
    "1961": ("rs:Santo Antônio", "rs:União Colatinense"), "1962": ("3426", "rs:União Colatinense"),
    "1963": ("3426", "rs:Santos de Aribiri"),   # "Santos" na Wikipédia, "Santos de Aribiri" no Futebol Nacional
    "1965": ("3224", "3426"),
    "1966": ("3426", "3537"),   # as três (a página só com a classificação final)
    "1967": ("3224", "3426"), "1968": ("3426", "3224"),
}

def codigo_podio(c: str) -> str:
    return clubes_es1.sem_ogol(c[3:], inteiro=True) if c.startswith("rs:") else c
# vice dado à mão (nome de exibição), com o motivo: o 2º na soma das fases não é o vice oficial e a regra da Wikipédia não
# acha o clube pelo nome
# vice sem final de dois clubes, quando o 2º da tabela e o vice da Wikipédia divergem (revisão de 03/12): a decisão
# pelo Futebol Nacional (temporada -> motivo); sem decisão, a importação para (classificacao, PARAR)
VICE_PELA_WIKI: dict[str, str] = {
    "1945": "Caxias: Wikipédia, Futebol Nacional e a tabela final da página (a página e o Futebol Nacional só trazem os jogos "
            "do Vitória, e o 2º pela soma dos jogos é o Vitória)",
    "2001": "Estrela do Norte: Wikipédia e a tabela do quadrangular final da página (com os pontos de bonificação); o 2º pela "
            "soma dos jogos é o Serra",
}
VICE_PELA_TABELA: dict[str, str] = {}
VICES_MANUAIS: dict[str, tuple[str, str]] = {}
# clube que vai para o fim da classificação (jogos anulados pela federação depois do campeonato): temporada -> {nome:
# motivo}
NO_FIM: dict[str, dict[str, str]] = {}
# edição sem vice (vazio em edicoes.csv): temporada -> motivo
_SO_WIKI = "só a Wikipédia dá o vice ({}): indefinido, pela regra das duas fontes (escopo de 22/12/2026)"
_PAGINA_SEM_VICE = "a página da RSSSF só traz {}, sem o vice; " + _SO_WIKI
SEM_VICE: dict[str, str] = {
    "1926": "nenhuma fonte dá o vice (a Wikipédia e o Futebol Nacional não o dão)",
    "1929": _SO_WIKI.format("Vitória"), "1956": _SO_WIKI.format("Santo Antônio"),
    "1940": _PAGINA_SEM_VICE.format("os 14 jogos do campeão", "Rio Branco"),
    "1954": _PAGINA_SEM_VICE.format("os jogos do campeão", "Estrela do Norte"),
    "1957": "o Futebol Nacional não dá o vice e a página da RSSSF só traz os jogos do Vitória no 1º turno; "
            + _SO_WIKI.format("Vale do Rio Doce"),
    "1958": _PAGINA_SEM_VICE.format("os jogos do Vitória", "Ferroviário"),
    "1959": _PAGINA_SEM_VICE.format("os jogos do Vitória no 1º turno", "Vale do Rio Doce"),
}
# observação de cada edição (coluna "observacao" de edicoes.csv)
OBS_EDICAO: dict[str, list[str]] = {
    **{str(a): ["Taça Cidade de Vitória (só clubes da capital): a federação (FES) reconhece os campeonatos de 1917 a 1929 "
                "como estaduais, e a RSSSF, a Wikipédia e o Futebol Nacional os contam"] for a in range(1917, 1930)},
    **{str(a): ["Taça Estadual: o campeão da capital (Taça Cidade de Vitória) contra o campeão do Sul"]
       for a in (1930, 1936, 1944, 1950, 1951, 1952, 1953)},
    **{str(a): ["o campeão da Taça Cidade de Vitória (o campeonato da capital) foi o campeão estadual (Wikipédia)"]
       for a in (*range(1931, 1936), *range(1937, 1944), *range(1945, 1950), *range(1954, 1962))},
    "1917": ["5 jogos cancelados ficam de fora (o Vitória e o Moscoso saíram da liga depois do jogo de 15/07; Futebol "
             "Nacional)"],
    "1919": ["campeão o Rio Branco: os jogos com o Vitória foram anulados e o desempate só foi jogado em 18/04/1920 (as três "
             "listas); os jogos anulados ficam de fora"],
    "1945": ["o América foi eliminado do campeonato e os seus pontos cancelados (página da RSSSF e Futebol Nacional): o Rio "
             "Branco 15-0 América de 05/05/1945, que o Futebol Nacional traz, fica de fora, como nas duas tabelas"],
    "1951": ["vice o Comercial de Alegre (Futebol Nacional, com os dois jogos da final contra o Rio Branco, 21/04 e 27/04/1952); a "
             "Wikipédia dá o Ordem e Progresso, sem fonte do jogo (decisão do Guilherme, 22/12/2026: Comercial)"],
    "1971": ["campeão o Rio Branco, declarado campeão depois que a Desportiva escalou dois jogadores irregulares e não "
             "aceitou novo jogo (as três listas)"],
    "1985": ["vice a Desportiva (Wikipédia e Futebol Nacional); a tabela do quadrangular final da página põe o Estrela do "
             "Norte em 2º, mas está incompleta (a Desportiva tem 5 jogos)"],
    "2009": ["campeão o São Mateus: a final contra o Rio Branco foi encerrada por falta de jogadores (a página dá \"2-2 (awd "
             "2-0)\"; as três listas)"],
    "2014": ["o Aracruz desistiu depois da divulgação da tabela e foi rebaixado: os 18 W.O. dele (Futebol Nacional) ficam "
             "de fora, como na página da RSSSF, que traz a tabela de 9 clubes (decisão do Guilherme, 22/12/2026)",
             # (a nota estava no jogo da 1ª rodada, Botafogo 1-0 Desportiva, e a observação do jogo não leva nota de
             # pontos perdidos, que é da edição; RC5-573)
             "nota da página da RSSSF no Botafogo 1-0 Desportiva da 1ª rodada (o Botafogo é o Conilon do pacote): "
             "\"Botafogo fielded two irregular players and lost 6 points\""],
}
# D-190 e as datas de 1982 e 1983 sem 2ª fonte (BRES1-003, BRES1-006, revisão de 23/12)
OBS_EDICAO.setdefault("1942", []).append("o \"Santos\" é o Santos de Aribiri (D-190 A): o Futebol Nacional dá \"Santos de "
                                         "Aribiri\", com o mesmo clube de 1963 e 1964; a lista de participantes da página "
                                         "diz \"Santos Futebol Clube (Vitória)\"")
for _a, _dias in (("1982", "22/07"), ("1983", "15/05, 29/05, 19/06 e 07/08")):
    OBS_EDICAO.setdefault(_a, []).append(f"datas da página da RSSSF, com clubes em dois jogos no mesmo dia ({_dias}); sem 2ª "
                                         "fonte (o Futebol Nacional tem 3 jogos de 1982 e nenhum de 1983)")
for _a, _m in __import__("edicoes").FUTEBOL_NACIONAL.items():
    OBS_EDICAO.setdefault(_a, []).append(f"jogos do Futebol Nacional (D-60): {_m}")

def _sem_cidade(n: str) -> str:
    """"Rio Branco Atlético Clube (Vitória)" -> "Rio Branco Atlético Clube"."""
    return re.sub(r"\s*[\(\[].*$", "", n).strip()


def campeoes() -> tuple[dict[str, str], dict[str, str]]:
    """Campeões pela RSSSF (escamp.htm): temporada -> nome completo ("1917 - América Futebol Clube (Vitória)"); a lista
    vai até 2024 (2025 e 2026 em CAMPEOES_MANUAIS).
    E pela Wikipédia (artigo "Campeonato Capixaba de Futebol", seção "Lista de campeões": três tabelas, 1917-1929,
    1930-1961 e 1962-presente, com as colunas Ed. | Temporada | Campeão | Vice-campeão; o clube em "[[Artigo|Nome]] (N)",
    com o número de títulos, ou em texto puro): temporada -> campeão; o vice vai em VICES_WIKI."""
    rs: dict[str, str] = {}
    for l in rsssf.texto(0, "escamp.htm").splitlines():
        m = re.match(r"^\s*(\d{4})\s*-\s*(.+?)\s*$", l)
        if m:
            nome_c = _sem_cidade(re.sub(r"\[[^\]]*\]", "", m.group(2)).strip())
            if nome_c and not nome_c.lower().startswith(("not played", "unknown", "not finished")):
                rs.setdefault(m.group(1), nome_c)
    rs.update({t_: n for t_, (n, _) in CAMPEOES_MANUAIS.items()})
    wk: dict[str, str] = {}
    f = PASTA_DADOS / "wikipedia" / "pt_lista.txt"
    if not f.exists():
        return rs, wk
    texto = f.read_text(encoding="utf-8")
    texto = texto[texto.index("== Lista de campeões =="):texto.index("== Títulos por clube ==")]

    def limpa(c: str) -> str:
        """Célula -> clube (o texto do link), sem o número de títulos, nota e "desconhecido"."""
        c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", c, flags=re.S)
        c = re.sub(r"<small>.*?</small>", "", c)
        c = re.sub(r"\[\[(?:Ficheiro|File|Imagem):[^\]]*\]\]", "", c)
        m = re.search(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", c)
        c = (m[2] or m[1]) if m else re.sub(r"'{2,}", "", c)
        c = re.sub(r"\s*\(\d+\)\s*$", "", c)   # o número de títulos do campeão
        c = re.sub(r"\s+", " ", c).strip()
        return "" if re.match(r"(?i)desconhecido|não houve|—|-$", c) else c

    for linha in re.split(r"\n\|-", texto):
        cel = [x[1:] for x in linha.split("\n") if x.startswith("|") and not x.startswith(("|-", "|}"))]
        if len(cel) < 3 or cel[0].lstrip().startswith("colspan"):
            continue
        ano = re.sub(r"<ref.*", "", cel[1]).strip()
        ano = re.sub(r"\[\[[^|\]]*\|(\d{4})\]\]", r"\1", ano)
        if not re.match(r"^\d{4}$", ano):
            continue
        campeao, vice = limpa(cel[2]), limpa(cel[3]) if len(cel) > 3 else ""
        if campeao:
            wk[ano] = campeao
        if vice:
            VICES_WIKI[ano] = vice
    return rs, wk


def montar_edicao(ano: int, log: list[str], rs_campeoes: dict, wk_campeoes: dict) -> dict:
    from edicoes import FASES_FN, FUTEBOL_NACIONAL
    fn = str(ano) in FUTEBOL_NACIONAL
    inicio_log = len(log)
    if fn:   # D-60: os jogos vêm do Futebol Nacional, no formato da RSSSF (sem tabelas)
        rs, tabelas = futebol_nacional.jogos(PASTA_DADOS, str(ano), FASES_FN.get(str(ano))), []
        log.append(f"{ano}: jogos do Futebol Nacional ({len(rs)}): {FUTEBOL_NACIONAL[str(ano)]}")
        for x in futebol_nacional.tirados(PASTA_DADOS, str(ano)):
            log.append(f"{ano}: jogo cancelado ou anulado fica de fora (Futebol Nacional): {x}")
    else:
        rs, tabelas = rsssf_es1.ler(ano) if rsssf_es1.tem_pagina(ano) else ([], [])
        rs = rs + jogos_do_fn(str(ano), log)   # os que a página não traz (JOGOS_DO_FN)
    fora_total = []   # tirados aqui também saem do ogol (mesmo_jogo_tirado)
    for (a, n), motivo in RSSSF_FORA.items():
        if a == ano:
            fora = [j for j in rs if n in (j.mandante, j.visitante)]
            rs = [j for j in rs if j not in fora]
            fora_total += fora
            log.append(f"{ano}: {len(fora)} jogos do {n} ficam de fora: {motivo}")
    for (a, m, v, gm, gv), motivo in JOGOS_ANULADOS.items():
        if a == ano:
            fora = [j for j in rs if (j.mandante, j.visitante, j.gm, j.gv) == (m, v, gm, gv)]
            rs = [j for j in rs if j not in fora]
            fora_total += fora
            log.append(f"{ano}: jogo anulado fica de fora ({len(fora)}): {m} {gm}-{gv} {v} — {motivo}")
    for i, motivo in OGOL_IGNORAR.items():
        if motivo.startswith(str(ano)):
            log.append(f"{ano}: jogo do ogol ignorado — {motivo[6:]}")
    # jogos anulados ou cancelados (rsssf_es1.ANULADOS): já saíram da leitura; ficam no relatório
    tirados = list(rsssf_es1.ANULADOS.get(str(ano), []))
    for j in tirados:
        log.append(f"{ano}: jogo anulado ou cancelado fica de fora: {j.mandante} {j.gm if j.gm is not None else ''}-"
                   f"{j.gv if j.gv is not None else ''} {j.visitante} ({j.data}) [{j.nota}]")
    # D-04 a: repescagem contra clube de fora da divisão (o campeão da 2ª divisão) fica só na observação da edição
    # cancelados na própria linha da página (rsssf.CANCELADOS): só para tirar o mesmo jogo do ogol (RC5-019)
    tirados += repescagem_fora(ano, rs, log) + fora_total + rsssf.CANCELADOS.get(int(str(ano)[:4]), [])
    rs = [j for j in rs if j not in tirados]
    og = [o for o in ler_ogol(ano) if not mesmo_jogo_tirado(o, tirados, ano, log)]
    rs_ok = ano not in BASE_OGOL
    if not rs_ok:
        log.append(f"{ano}: {BASE_OGOL[ano]}")
        rs_usado, tabelas = [], []
    else:
        rs_usado = rs
    if ano in TABELAS_PARCIAIS:
        log.append(f"{ano}: {TABELAS_PARCIAIS[ano]}")
        tabelas = []
    de_um_jogo = [tb for tb in tabelas if tb.linhas and max(r["j"] for r in tb.linhas) <= 1]
    if de_um_jogo:   # "Standings" depois da 1ª rodada do mata-mata (2020): retrato parcial, não é conferência
        log.append(f"{ano}: {len(de_um_jogo)} tabelas da página com um jogo por clube (retrato parcial de mata-mata) ficam fora da conferência")
        tabelas = [tb for tb in tabelas if tb not in de_um_jogo]
    mapa = mapear_nomes(ano, rs_usado, og, log) if rs_usado else {}
    completar_sem_ogol(ano, mapa, rs_usado, og, log)
    partidas = ler_rsssf(ano, mapa, rs_usado)
    # o mesmo nome curto para os dois clubes do jogo ("Inter 2-3 Inter" em 1987, "Grêmio 7-0 Grêmio" em 1995): valem os
    # dois clubes do jogo do ogol de mesma data (até 1 dia) e mesmo placar, quando um dos dois é o clube casado
    for p in partidas:
        if p.mandante != p.visitante:
            continue
        achados = [o for o in og if o.get("mandante_id") and o.get("visitante_id") and p.mandante in (o["mandante_id"], o["visitante_id"])
                   and (o["gols_mandante"], o["gols_visitante"]) == (p.gm, p.gv) and _dist(o["data"], p.data) <= 1]
        if len(achados) == 1:
            p.mandante, p.visitante = achados[0]["mandante_id"], achados[0]["visitante_id"]
            log.append(f"{ano}: a página dá o mesmo nome aos dois clubes; vale o jogo do ogol: {nome(p.mandante)} {p.gm}-{p.gv} "
                       f"{nome(p.visitante)} ({p.data})")
        else:
            log.append(f"{ano}: AVISO a página dá o mesmo nome aos dois clubes e o ogol não resolve: {nome(p.mandante)} "
                       f"{p.gm}-{p.gv} ({p.data})")
    partidas = [p for p in partidas if p.gm is not None or p.especial]
    tabs = tabelas_por_clube(tabelas, mapa, rs_usado)
    if int(str(ano)[:4]) in rsssf_es1.ANOS_A_PARTE:   # jogos do torneio à parte, para tirar do ogol
        tj = rsssf_es1.trofeu(str(ano))
        cod = lambda n: mapa.get(n) or JA_CASADOS.get(clubes_es1.norm(n))
        TROFEU[str(ano)] = ({frozenset((cod(j.mandante), cod(j.visitante))) for j in tj},
                            {c for j in tj for c in (cod(j.mandante), cod(j.visitante)) if c})
    # nos anos do Futebol Nacional o ogol só dá a identidade dos clubes (o calendário dele, quando existe, é parcial e
    # casa jogos errados: no Pernambucano de 1991, a final de 15/12 com o jogo de 17/11)
    partidas = juntar_ogol(ano, partidas, [] if fn else og, tabs, rs_ok, log)
    wo_do_ogol(ano, partidas, [] if fn else og, tabs, log)   # W.O. do ogol sem placar: vencedor pela tabela publicada
    juntar_espn(ano, partidas, log)   # sem arquivo da ESPN, não faz nada
    # fases em português, nos jogos e nas tabelas (as tabelas já estão ligadas aos códigos dos clubes)
    for p in partidas:
        p.fase = fase_pt(p.fase) if rs_ok else fase_pt(OGOL_FASE.get(p.ogol_fase, p.fase))
        p.grupo = grupo_pt(p.grupo) if not p.grupo.lower().startswith(("grupo único", "grupo unico")) else ""
    for tb in tabelas:
        tb.fase = fase_pt(tb.fase)
        tb.grupo = grupo_pt(tb.grupo)
    for f_ in sorted({p.fase for p in partidas} - set(ORDEM) - {"Fase única"}):
        log.append(f"{ano}: AVISO fase sem ordem (importar.ORDEM): {f_}")
    # "Final" com mais de dois clubes é uma fase final de pontos (o título da página termina em "final": "FINAL PHASE",
    # "Octogonal Final"...)
    if len({x for p in partidas if p.fase == "Final" for x in (p.mandante, p.visitante)}) > 2:
        for x in [*partidas, *tabelas]:
            if x.fase == "Final":
                x.fase = "Fase final"
    if len({p.fase for p in partidas}) == 1 and not any(p.grupo for p in partidas):
        for x in [*partidas, *tabelas]:
            x.fase = "Fase única"
    # autores: só quando fecham com o placar
    for p in partidas:
        if p.gols and p.gm is not None and len(p.gols) != p.gm + p.gv:
            p.gols = []
    ids = {x for p in partidas for x in (p.mandante, p.visitante)}
    # campeão: vencedor da final; conferido com a RSSSF e a Wikipédia (final empatada sem pênaltis: vale a lista oficial)
    # datas por jogo com a fonte (data/coleta/<slug>/datas_corrigidas.csv): os confrontos com dois jogos no mesmo dia, pelo
    # Futebol Nacional (BRARJ1-007)
    # (nos anos do Futebol Nacional, não: as datas corrigidas desses anos vieram do próprio Futebol Nacional; SC 1989)
    if not fn:
        datas_corrigidas.aplicar(PASTA_DADOS, ano, partidas, nome, log)
        # o que ainda ficou sem data: a data do Futebol Nacional, pelos clubes e pelo placar (sem arquivo do ano, nada)
        futebol_nacional.datas_que_faltam(PASTA_DADOS, str(ano), partidas, nome, log)
    # placares por jogo com a fonte (data/coleta/<slug>/placares_corrigidos.csv): 1929, os pontos dados fora de campo
    placares_corrigidos.aplicar(PASTA_DADOS, ano, partidas, nome, log)
    # o mesmo jogo duas vezes depois de juntar RSSSF e ogol (a final de 1993 do Carioca; revisão de 03/12): fica o 1º
    antes = len(partidas)
    partidas[:] = rsssf.sem_repetidos(partidas, int(str(ano)[:4]), entre_fases=True)
    if len(partidas) < antes:
        log.append(f"{ano}: {antes - len(partidas)} jogo(s) repetido(s) tirado(s) (o mesmo jogo duas vezes)")
    # um grupo só numa fase não é grupo (os "Grupo C" das edições de turno único do Carioca; BRARJ1-019)
    grupos_da_fase: dict[str, set] = defaultdict(set)
    for p in partidas:
        grupos_da_fase[p.fase].add(p.grupo or "")
    for p in partidas:
        if p.grupo and grupos_da_fase[p.fase] == {p.grupo}:
            p.grupo = ""
    campeao = vencedor_final(partidas)
    oficial = campeao_oficial(ano, partidas, rs_campeoes, wk_campeoes)
    tem_final = any(p.fase in ("Final", "Fase final") for p in partidas)
    if campeao is None and oficial and not tem_final:
        # sem final (pontos corridos, ou finais com outro nome): confere com o 1º da campanha da última fase
        lider = lider_ultima_fase(ano, partidas)
        campeao = oficial
        if lider != oficial:
            log.append(f"{ano}: campeão pela lista oficial, {nome(oficial)}; o 1º pela soma dos jogos da última fase é "
                       f"{nome(lider) if lider else '?'} (desempate, jogo extra ou pontos tirados fora de campo)")
    elif campeao is None and oficial:
        campeao = oficial
        log.append(f"{ano}: final sem vencedor nos placares (decidida por campanha ou fora de campo): campeão pela lista oficial, {nome(oficial)}")
    elif oficial and campeao != oficial:
        log.append(f"{ano}: vencedor da final pelos jogos ({nome(campeao)}) diferente do campeão oficial ({nome(oficial)}); fica o oficial")
        campeao = oficial
    # punições e bônus de pontos pelas tabelas publicadas (revisão de 23/12, item 3; coleta/comum/punicoes.py)
    ajustes_fase = punicoes.das_tabelas(ano, partidas, tabs, pontos_vitoria(ano), campanha, nome, log)
    ajustes = punicoes.total(ajustes_fase)
    final = classificacao(ano, partidas, tabs, ajustes, campeao, log, ajustes_fase)
    conf = conferir(ano, partidas, tabs)
    if fn:   # as mensagens do caminho da RSSSF falam da página; aqui a fonte dos jogos é o Futebol Nacional
        log[inicio_log:] = [re.sub(r"\b(da|na|pela) RSSSF\b", lambda m: {"da": "do", "na": "no", "pela": "pelo"}[m[1]] + " Futebol Nacional", l)
                            for l in log[inicio_log:]]
    return {"partidas": partidas, "tabelas": tabelas, "tabs": tabs, "final": final, "conf": conf, "rs": rs, "og": og,
            "mapa": mapa, "campeao": campeao, "ajustes": ajustes}


def jogos_do_fn(temporada: str, log: list[str]) -> list:
    """Os jogos de JOGOS_DO_FN (os que a página da RSSSF não traz), lidos do Futebol Nacional no formato da RSSSF, na fase
    dada à mão; a fonte de cada um é a página do Futebol Nacional (ler_rsssf)."""
    pedidos = JOGOS_DO_FN.get(temporada)
    if not pedidos:
        return []
    linha_de = {j["code"]: n for n, j in enumerate(futebol_nacional.info(PASTA_DADOS, temporada)["jogos"], 1)}
    todos = {j.linha: j for j in futebol_nacional.jogos(PASTA_DADOS, temporada)}
    saida = []
    for code, (fase, motivo) in pedidos.items():
        j = todos[linha_de[code]]
        j.fase, j.grupo, j.linha = fase, "", 100000 + j.linha
        j.do_fn = True
        j.nota = "; ".join(x for x in (j.nota, "jogo que a página da RSSSF não traz: Futebol Nacional") if x)
        saida.append(j)
        log.append(f"{temporada}: jogo do Futebol Nacional incluído ({fase}): {j.mandante} {j.gm}-{j.gv} {j.visitante} "
                   f"({j.data}) — {motivo}")
    return saida


def repescagem_fora(ano, rs: list, log: list[str]) -> list:
    """Jogos do torneio de rebaixamento em que um dos dois clubes só aparece nele (o campeão da 2ª divisão): saem da
    edição e vão para a observação (decisão D-04 a, como o Paulista A2). Com os dois clubes fora do resto da edição
    (grafia diferente), fica e vai para o log."""
    noutras = {x for j in rs if fase_pt(j.fase) != "Torneio de rebaixamento" for x in (j.mandante, j.visitante)}
    fora = []
    for j in rs:
        if fase_pt(j.fase) != "Torneio de rebaixamento":
            continue
        de_fora = [x for x in (j.mandante, j.visitante)
                   if not any(_sim(x.replace("/", "-"), y.replace("/", "-")) >= 0.85 for y in noutras)]
        if len(de_fora) == 1:
            fora.append(j)
        elif de_fora:
            log.append(f"{ano}: repescagem com os dois clubes fora do resto da edição (conferir): {j.mandante} {j.gm}-{j.gv} {j.visitante}")
    if fora:
        jogos = "; ".join(f"{j.mandante} {j.gm}-{j.gv} {j.visitante}"
                          + (f" ({datetime.strptime(j.data, '%Y-%m-%d').strftime('%d/%m/%Y')})" if j.data else "") for j in fora)
        clubes = sorted({x for j in fora for x in (j.mandante, j.visitante)
                         if not any(_sim(x.replace("/", "-"), y.replace("/", "-")) >= 0.85 for y in noutras)})
        OBS_EDICAO.setdefault(str(ano), []).append(f"repescagem contra {' e '.join(clubes)}, de fora da 1ª divisão: {jogos} "
                                                    f"(fica só na observação, decisão D-04)")
        log.append(f"{ano}: {len(fora)} jogos de repescagem contra clube de fora da divisão ficam fora (D-04): {jogos}")
    return fora


def mesmo_jogo_tirado(o: dict, tirados: list, ano, log: list[str]) -> bool:
    """Jogo do ogol que é um dos jogos tirados da RSSSF (anulado ou repescagem): mesma data e mesmo placar."""
    if o.get("gols_mandante") is None:
        return False
    for j in tirados:
        if j.data == o["data"] and j.gm is not None and {(j.gm, j.gv), (j.gv, j.gm)} & {(o["gols_mandante"], o["gols_visitante"])}:
            log.append(f"{ano}: jogo do ogol tirado junto com o da RSSSF: {o['mandante']} {o['gols_mandante']}-{o['gols_visitante']} "
                       f"{o['visitante']} ({o['data']})")
            return True
    return False


def campeao_oficial(ano: int, partidas: list[Partida], rs_c: dict, wk_c: dict) -> str | None:
    """O clube da edição cujo nome bate com o campeão da lista da Wikipédia (ou, sem ela, da RSSSF)."""
    alvo = rs_c.get(ano) or (wk_c.get(str(ano)) or wk_c.get(str(ano)[:4], "")).split(" / ")[0]
    if not alvo:
        return None
    fs = clubes_es1.fichas()
    ids = {x for p in partidas for x in (p.mandante, p.visitante)}
    if alvo in NOME_LISTA:   # o nome da lista dado à mão
        cod = codigo_podio(NOME_LISTA[alvo])
        return cod if cod in ids else None
    def nota(i):
        nomes = {nome(i), *(fs.get(i, {}).get("nomes_ogol") or []), fs.get(i, {}).get("nome_completo") or "", fs.get(i, {}).get("curto", "")}
        uf = clubes_es1.separar_uf(alvo)[1]   # "Botafogo-PB" x "Botafogo-SP": a UF desempata
        # "Associação Atlética São Bento" (nome completo na lista da RSSSF): também sem a sigla por extenso
        curto = re.sub(r"^(Associa[çc][ãa]o|Sport|Clube|Club|Esporte|Sociedade|Gr[eê]mio|Athletic|Atl[eé]tica|Atl[eé]tico|"
                       r"Esportiva|Esportivo|Recreativa|Recreativo|Club[e]?|de|Futebol|Football|Porto|Alegrense|\s)+\b", "", alvo, flags=re.I).strip()
        cheio = max(_sim(alvo, x) for x in nomes if x)
        # o nome completo desempata ("Internacional": o SC da capital e o CA de Santos, em 1907)
        return (max(cheio, max(_sim(curto, x) for x in nomes if x) if curto else 0) + 0.05 * cheio
                + (0.1 if uf and fs.get(i, {}).get("uf") == uf else 0))
    melhor = sorted(((nota(i), i) for i in ids), reverse=True)
    return melhor[0][1] if melhor and melhor[0][0] >= 0.8 and (len(melhor) == 1 or melhor[1][0] < melhor[0][0]) else None


# edições em que a RSSSF não serve de base (o ogol é a base dos jogos)
BASE_OGOL: dict[str, str] = {}
# edições em que as tabelas publicadas pela RSSSF são parciais (a página parou no meio): não servem de conferência
TABELAS_PARCIAIS: dict[str, str] = {}


def lider_ultima_fase(ano, partidas: list[Partida]) -> str | None:
    """O 1º pela soma dos jogos da fase do último jogo (pontos, vitórias, saldo, gols pró)."""
    com_data = [p for p in partidas if p.data and p.gm is not None]
    if not com_data:
        return None
    fase = max(com_data, key=lambda p: p.data).fase
    camp = campanha([p for p in partidas if p.fase == fase])
    pv = pontos_vitoria(ano)
    return max(camp, key=lambda c: (pv * camp[c][1] + camp[c][2], camp[c][1], camp[c][4] - camp[c][5], camp[c][4])) if camp else None


def vencedor_final(partidas: list[Partida]) -> str | None:
    final = [p for p in partidas if p.fase == "Final"]
    if not final:
        final = [p for p in partidas if p.fase == "Fase final"]
        if not final:
            return None
        camp = campanha(final)
        return max(camp, key=lambda c: (3 * camp[c][1] + camp[c][2], camp[c][4] - camp[c][5], camp[c][4]))
    gols, pen = Counter(), Counter()
    for p in final:
        gols[p.mandante] += p.gm or 0; gols[p.visitante] += p.gv or 0
        if p.pen_m is not None:
            pen[p.mandante] += p.pen_m; pen[p.visitante] += p.pen_v
    times = list(gols)
    if len(times) != 2:
        return None
    a, b = times
    if gols[a] != gols[b]:
        return a if gols[a] > gols[b] else b
    if pen[a] != pen[b]:
        return a if pen[a] > pen[b] else b
    return None


def motivo_divergencia(c: str, tabela: list, jogos: list | None, bloco: list[Partida]) -> str:
    """Por que a linha da tabela publicada não bate com os jogos do clube."""
    ps = [p for p in bloco if c in (p.mandante, p.visitante)]
    if jogos is None or not ps:
        return "o clube não aparece nos jogos desse bloco (tabela de outra fase ou grupo da página)"
    if tabela[0] != jogos[0]:
        return f"a tabela conta {tabela[0]} jogos e as fontes trazem {jogos[0]}"
    sem_ogol = [p for p in ps if p.ogol_placar is None]
    difere = [p for p in ps if p.ogol_placar is not None and p.ogol_placar != (p.gm, p.gv)]
    if difere:
        p = difere[0]
        return (f"placar diverge entre RSSSF e ogol em {nome(p.mandante)} x {nome(p.visitante)} ({p.gm}-{p.gv} x "
                f"{p.ogol_placar[0]}-{p.ogol_placar[1]}) e nenhuma das versões fecha com a tabela; fica a RSSSF")
    if sem_ogol:
        return "há jogo do clube sem conferência no ogol"
    return "RSSSF e ogol trazem os mesmos placares para todos os jogos do clube: o erro é da tabela publicada"


def conferir(ano: int, partidas: list[Partida], tabs: list[tuple]) -> dict:
    """Cada tabela publicada pela RSSSF contra a soma dos jogos do pacote, do mesmo grupo (ou da edição inteira,
    na classificação geral)."""
    ok, dif, linhas_dif = 0, 0, []
    for tb, linhas, _ in tabs:
        if not linhas:
            continue
        # o bloco da tabela; a fase dela; cada fase (a "Standings" de 2015, no fim da página, é a da 1ª fase); a edição
        cands = [bloco_da_tabela(tb, partidas), [p for p in partidas if p.fase == tb.fase],
                 [p for p in partidas if p.linha and p.linha < tb.linha],   # tabela que soma os turnos de antes
                 *[[p for p in partidas if p.fase == f] for f in {p.fase for p in partidas}], partidas]
        melhor, bloco = None, []
        for bl in cands:
            camp = campanha(bl)
            e = [(c, v, camp.get(c)) for c, v in linhas.items() if camp.get(c) != v]
            if melhor is None or len(e) < len(melhor):
                melhor, bloco = e, bl
        if melhor:
            dif += 1
            linhas_dif += [f"{tb.fase} / {tb.grupo or '-'}: {nome(c)} tabela {v} jogos {x} — {motivo_divergencia(c, v, x, bloco)}"
                           for c, v, x in melhor]
        else:
            ok += 1
    return {"ok": ok, "dif": dif, "linhas": linhas_dif}


# --------------------------------------------------------------------------------------------- saída

def main(anos: list[int], gravar: bool) -> None:
    log: list[str] = []
    rs_c, wk_c = campeoes()
    edicoes = {}
    for ano in anos:
        e = montar_edicao(ano, log, rs_c, wk_c)
        edicoes[ano] = e
        ps = e["partidas"]
        print(f"{ano}: {len(ps)} jogos (RSSSF {len(e['rs'])}, ogol {len(e['og'])}), tabelas ok {e['conf']['ok']} / divergentes "
              f"{e['conf']['dif']}, gols c/ autor {sum(len(p.gols) for p in ps)} de {sum((p.gm or 0) + (p.gv or 0) for p in ps)}, "
              f"campeão {nome(e['campeao']) if e['campeao'] else '?'} (RSSSF: {rs_c.get(ano, '-')}; Wikipédia: {wk_c.get(ano, '-')})", flush=True)
        if len(anos) == 1:
            for l in e["conf"]["linhas"]:
                print("   !", l)
    if len(anos) == 1:
        for l in log:
            print("   ", l)
    if PARAR:
        raise SystemExit("importação parada antes de gravar (classificacao):\n" + "\n".join(PARAR))
    if gravar:
        import pacote
        pacote.gravar(edicoes, log, rs_c, wk_c)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    anos = [a for a in sys.argv[1:] if a[:4].isdigit()]
    main(anos or ANOS, gravar=not anos)
