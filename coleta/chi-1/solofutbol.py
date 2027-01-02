"""CH-028 (02/01/2027): datas dos jogos de 1967, 1969 e 1970 pelo solofutbol.cl (cópia do Wayback Machine).

O calendário do ogol dessas edições não tem os jogos (baixado de novo em 02/01/2027: 0 a 2 links de jogo por página em
1951-1957, 1959, 1967 e 1970; 16 só da fase final em 1969), a RSSSF (chile67, chile69, chile70) não tem cabeçalho de data
e a Wikipédia em espanhol só dá a data da final ou do desempate. O solofutbol.cl (Ricardo Gatica, planilhas do Excel
exportadas para HTML, 2007-2008; o site não responde mais) traz cada jogo com data, estádio, placar e autores dos gols,
rodada por rodada ("1º Fecha"). As páginas vêm do Wayback Machine (captura de agosto de 2026):
http://web.archive.org/web/2026id_/http://www.solofutbol.cl/futbol%20chileno/Campeonatos%20Nacionales/
Campeonatos%20nacionales%20WEB/Temporada%20<ano>/<arquivo> (ARQUIVOS: o nome no site), guardadas em
data/coleta/chi-1/solofutbol/<ano>_<parte>.htm. Dos anos 1951-1957 e 1959 o site só tem a tabela cruzada dos resultados
("Resultados <ano>.htm"), sem data: esses anos ficam sem data (D-266).

A data vem daqui só no jogo da RSSSF sem data (jogo com data de outra fonte não muda; a diferença vai para o
relatório). A ligação é pelo par de clubes, nas fases da RSSSF que correspondem à parte do site (ARQUIVOS), com um
candidato só dos dois lados, em três passos: 1) o par e a mesma rodada (placar diferente: aviso, fica o da RSSSF);
2) sem a rodada (a liguilla final e os interzonais não têm "Fecha" no site; a RSSSF numera as rodadas da liguilla de 1969
de outro jeito), o par com o mesmo mandante e o mesmo placar; 3) o par com o mando trocado e o placar espelhado. O placar
fica o da RSSSF. RC5-619 (02/01/2027): o mando é o do solofutbol (o 1º clube joga sempre no próprio estádio: 1967,
Everton 17 de 17 em Sausalito; 1969, Green Cross 9 de 9 em Temuco; a RSSSF chile69 não põe o mandante primeiro); o
importar.py troca mandante e visitante no jogo em que o site dá o mando contrário, salvo quando o ogol dá o da RSSSF
(duas fontes contra uma). RC5-623 (02/01/2027): nem quando o estádio da própria linha está na cidade do 2º clube e não
na do 1º (ESTADIOS: a cidade de cada estádio do site; a do clube, clubes_chi.CLUBES): 1970, Nacional, "La Calera | Audax
Italiano 2 / Unión Calera 1" e "Nacional | Concepción 2 / Audax Italiano 0"; a ligação leva "casa_do_2o" e fica o mando
da RSSSF. Estádio que recebe, na mesma parte do site, um jogo sem clube da cidade dele é campo neutro nessa parte (as
liguillas finais de 1969 e 1970 no Nacional) e não conta; clássico de Santiago (os dois clubes da cidade do estádio,
no Nacional ou no Santa Laura) também não. RC5-624 (02/01/2027): a linha em que o site e a RSSSF põem o mesmo 1º clube,
mas o estádio da linha fica na cidade do 2º (casa_do_2o), só muda com uma 3ª fonte que dê o jogo lá (MANDO_DO_2O): 1967,
"Temuco | Union Española 4 / Green Cross 2", que a revista Estadio dá no Estadio Municipal de Temuco; o importar.py troca
o mando (o do 2º clube) e grava o estádio e a cidade da 3ª fonte. NAO_E_O_MESMO: linha do site ligada pelo par e pela rodada que não é o
mesmo jogo (fica fora).
A data fora da temporada (1970, Metropolitano, 14ª rodada: "1900-07-28"), mais de 14 dias antes da mediana (a de baixo)
das datas da rodada ou mais de 28 dias antes da mediana da rodada seguinte, na mesma parte e seção, é erro de digitação do
site e não entra (1970, liguilla final, 1ª rodada: "1970-09-12" em dois jogos, entre 9 e 16 de dezembro); o jogo fica
ligado, sem data. Adiado depois da rodada vale (1967: o Magallanes x Universidad de Chile da 1ª rodada, em 4 de maio).

Uso: jogos(ano) -> list[dict]; ligar(e, jogos_rsssf) -> (ligações, avisos); python coleta/chi-1/solofutbol.py <ano>
"""
from __future__ import annotations

import html
import re
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "chi-1" / "solofutbol"
URL = ("http://web.archive.org/web/2026id_/http://www.solofutbol.cl/futbol%20chileno/Campeonatos%20Nacionales/"
       "Campeonatos%20nacionales%20WEB/Temporada%20{ano}/{arquivo}")

# ano -> [(parte guardada, arquivo no site, fases da RSSSF a que os jogos da parte podem corresponder; "" = fase única)]
ARQUIVOS: dict[int, list[tuple[str, str, set[str]]]] = {
    1967: [("partidos", "Campeonato%20Nacional%201967%20-%20partidos.htm", {""})],
    1969: [("metropolitano", "Partidos%201969%20-%20Torneo%20Metropolitano.htm", {"Metropolitano"}),
           ("provincial", "Partidos%201969%20-%20Torneo%20Provincial.htm", {"Provincial"}),
           ("liguilla_final", "Partidos%201969%20-%20Liguilla%20Final.htm", {"Fase final"})],
    1970: [("metropolitano", "Partidos%201970%20-%20Metropolitano.htm", {"Metropolitano"}),
           ("provincial", "Partidos%201970%20-%20Provincial.htm", {"Provincial"}),
           ("2a_fase", "Partidos%201970%20-%202%C2%BA%20Fase.htm", {"Nacional", "Desempate do rebaixamento"}),
           # RC5-618: a final de 27/01/1971 ("Definición Campeonato Nacional 1970") está na página da liguilla
           ("liguilla_final", "Partidos%201970%20-%20Liguilla%20Final.htm", {"Fase final", "Final"})],
}
# RC5-622 (02/01/2027): 1969, Metropolitano, 8ª rodada: o site dá Universidad Católica 1-3 Magallanes em 04/06/1969 (Santa
# Laura), 6 semanas depois da rodada (26-27/04) e 3 dias depois da última (31/05-01/06); a RSSSF dá Magallanes 0-1
# Universidad Católica, que fecha a tabela do Metropolitano (chile69), e o site traz o par 3 vezes no turno e returno (1ª,
# 8ª e 10ª rodadas): não é o mesmo jogo (talvez um jogo repetido ou amistoso); o jogo da RSSSF fica sem data
NAO_E_O_MESMO: dict[str, str] = {
    "solofutbol:1969_metropolitano:92": "outro placar (1-3 com o mando trocado; a RSSSF dá 0-1, que fecha a tabela) e data "
                                        "6 semanas depois da 8ª rodada e depois da última: não é o mesmo jogo",
}
MESES = {"ene": 1, "feb": 2, "mar": 3, "abr": 4, "may": 5, "jun": 6, "jul": 7, "ago": 8, "sep": 9, "set": 9, "oct": 10,
         "nov": 11, "dic": 12}
_DATA = re.compile(r"^(\d{1,2})[-/](\d{1,2}|[a-z]{3})[-/](\d{2}|\d{4})$", re.I)


def _celulas(linha: str) -> list[str]:
    return [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", c))).strip()
            for c in re.findall(r"<td\b.*?</td>", linha, flags=re.S | re.I)]


def _data(s: str) -> str | None:
    m = _DATA.match(s)
    if not m:
        return None
    d, mes, a = m.groups()
    mes = int(mes) if mes.isdigit() else MESES.get(mes.lower())
    a = int(a) + 1900 if len(a) == 2 else int(a)
    try:
        return date(a, mes, int(d)).isoformat() if mes else None
    except ValueError:
        return None


def jogos(ano: int) -> list[dict]:
    """Jogos das partes do ano: {data, estadio, mandante, visitante, gm, gv, rodada, parte, secao, ref}. A linha da data
    traz o mandante; a seguinte, o visitante."""
    saida = []
    for parte, _, fases in ARQUIVOS.get(ano, []):
        arq = PASTA / f"{ano}_{parte}.htm"
        if not arq.exists():
            continue
        t = arq.read_bytes().decode("cp1252", "replace")
        rodada, secao, pend = None, "", None
        for n, linha in enumerate(re.findall(r"<tr\b.*?</tr>", t, flags=re.S | re.I), 1):
            cs = _celulas(linha)
            ne = [c for c in cs if c]
            if not ne:
                continue
            if (m := re.match(r"^(\d+)\D{0,3}\s*Fecha$", ne[0])) and len(ne) == 1:
                rodada = int(m.group(1))
                continue
            dt = _data(cs[0]) if cs else None
            if dt and len(cs) >= 4 and re.fullmatch(r"\d+", cs[3]):
                pend = {"data": dt, "estadio": cs[1], "mandante": cs[2], "gm": int(cs[3]), "rodada": rodada, "linha": n}
                continue
            if pend and len(cs) >= 4 and not cs[0] and not cs[1] and cs[2] and re.fullmatch(r"\d+", cs[3]):
                saida.append({**pend, "visitante": cs[2], "gv": int(cs[3]), "parte": parte, "fases": fases,
                              "secao": secao, "ref": f"solofutbol:{ano}_{parte}:{pend['linha']}"})
                pend = None
                continue
            if pend and not any(cs[:4]):   # continuação dos autores dos gols do mandante (1969: Unión Española 7-0)
                continue
            pend = None
            if len(ne) == 1 and not re.search(r"Fecha|^Campe[oó]n\s*:", ne[0]):
                secao = ne[0]
                rodada = None   # seção nova sem "Fecha" (1970: os interzonais e a definição do descenso)
    return saida


# grafias erradas no site (1969 e 1970)
GRAFIAS = {"Antofagsta": "Antofagasta", "Audax Italaiano": "Audax Italiano", "Conepción": "Concepción",
           "Lota Scwager": "Lota Schwager"}
# RC5-623 (02/01/2027): cidade de cada estádio do site (1967, 1969 e 1970), nos nomes de cidade de clubes_chi.CLUBES. O
# Braden e o El Teniente são o mesmo estádio de Rancagua; o Independencia (da Universidad Católica) e o San Eugenio ficam
# em Santiago; "Talca", "Temuco", "La Calera" etc.: o site dá só a cidade
ESTADIOS: dict[str, str] = {
    "Nacional": "Santiago", "Santa Laura": "Santiago", "Independencia": "Santiago", "San Eugenio": "Santiago",
    "Sausalito": "Viña del Mar", "Playa Ancha": "Valparaíso", "Quillota": "Quillota", "San Felipe": "San Felipe",
    "La Calera": "La Calera", "La Portada": "La Serena", "Antofagasta": "Antofagasta", "Braden": "Rancagua",
    "El Teniente": "Rancagua", "Talca": "Talca", "Las Higueras": "Talcahuano", "Concepción": "Concepción",
    "Coronel": "Coronel", "Temuco": "Temuco",
}
GRAFIAS_ESTADIO = {"Antofagsta": "Antofagasta", "Nacioanal": "Nacional", "Santa laura": "Santa Laura",
                   "Concepcion": "Concepción", "El teniente": "El Teniente"}
# RC5-624 (02/01/2027): linha com casa_do_2o em que o site e a RSSSF põem o mesmo 1º clube, e uma 3ª fonte dá o jogo na
# cidade do 2º: o mando é o do 2º clube. ref -> {estádio, cidade, fonte (a prova)}. A revista Estadio (nº 1264, 1º/09/1967,
# "Para la historia", segunda rueda, 1ª fecha; Memoria Chilena MC0068713.pdf, p. 465 do PDF; o texto da página em
# data/coleta/chi-1/estadio/MC0068713_p465.txt): "Estadio Municipal de Temuco. Público: 5.783 [...] Arbitro: Jaime Amor.
# U. ESPAÑOLA (4) [...] GREEN CROSS TEMUCO (2)" (a revista põe o vencedor primeiro em todas as fichas da rodada: o mando
# vem do estádio, não da ordem). No site, a 1ª rodada (09/04/1967, Union Española 1 / Green Cross 2) foi no Nacional: a
# 18ª, a 1ª do 2º turno, é a volta, em Temuco
MANDO_DO_2O: dict[str, dict[str, str]] = {
    "solofutbol:1967_partidos:379": {
        "estadio": "Estadio Municipal de Temuco", "cidade": "Temuco",
        "fonte": "revista Estadio nº 1264 (1º/09/1967, p. 465 do PDF MC0068713 da Memoria Chilena: \"Estadio Municipal "
                 "de Temuco. Público: 5.783\")"},
}


def casa_do_2o(fonte: list[dict]) -> list[str]:
    """RC5-623: marca g["casa_do_2o"] (o motivo) na linha cujo estádio está na cidade do 2º clube e não na do 1º, fora de
    campo neutro (estádio que recebe, na mesma parte, um jogo sem clube da cidade dele). Devolve os avisos (estádio sem
    cidade em ESTADIOS: a linha não é conferida)."""
    from clubes_chi import CLUBES
    cid = lambda c: CLUBES.get(c, ("",))[0]
    est = lambda g: GRAFIAS_ESTADIO.get(g["estadio"], g["estadio"])
    sem = sorted({est(g) for g in fonte if est(g) not in ESTADIOS})
    neutro = {(g["parte"], est(g)) for g in fonte
              if est(g) in ESTADIOS and ESTADIOS[est(g)] not in (cid(g["m"]), cid(g["v"]))}
    for g in fonte:
        c = ESTADIOS.get(est(g))
        if c and c == cid(g["v"]) != cid(g["m"]) and (g["parte"], est(g)) not in neutro:
            g["casa_do_2o"] = (f"o estádio da linha é {g['estadio']} ({c}), a cidade do {g['v']}, e não a do "
                               f"{g['m']} ({cid(g['m'])})")
    return ([f"solofutbol: estádios sem cidade em ESTADIOS {sem}; o mando dessas linhas não é conferido pelo estádio"]
            if sem else [])


def ligar(e, jogos_rsssf: list[dict]) -> tuple[dict[int, dict], list[str]]:
    """Liga jogos do solofutbol a jogos da RSSSF (índice em jogos_rsssf), nos três passos do cabeçalho. Devolve
    (ligações, avisos); a ligação com "data_errada" não dá a data (RC5-619: dá o mando)."""
    from clubes_chi import clube
    fonte = jogos(e.ano_inicio)
    if not fonte:
        return {}, []
    avisos: list[str] = []
    for g in fonte:
        for lado, nm in (("m", "mandante"), ("v", "visitante")):
            g[lado] = clube(GRAFIAS.get(g[nm], g[nm]), e.ano_inicio)
    nao = sorted({g[nm] for g in fonte for lado, nm in (("m", "mandante"), ("v", "visitante")) if not g[lado]})
    if nao:
        avisos.append(f"solofutbol: clubes não reconhecidos {nao}; esses jogos ficam de fora")
    fonte = [g for g in fonte if g["m"] and g["v"]]
    avisos += casa_do_2o(fonte)   # RC5-623: o estádio da linha confere o mando do site
    for g in [g for g in fonte if g["ref"] in NAO_E_O_MESMO]:   # RC5-622: linha que não é o mesmo jogo da RSSSF
        avisos.append(f"solofutbol fora da ligação — {g['mandante']} {g['gm']}-{g['gv']} {g['visitante']} ({g['data']}, rodada "
                      f"{g['rodada']}, {g['ref']}): {NAO_E_O_MESMO[g['ref']]}")
        fonte.remove(g)
    por_rodada: dict[tuple, list[int]] = {}
    for g in fonte:
        if g["rodada"] is not None:
            por_rodada.setdefault((g["parte"], g["secao"], g["rodada"]), []).append(date.fromisoformat(g["data"]).toordinal())
    mediana = lambda r, g: (lambda ds: ds[(len(ds) - 1) // 2] if ds else None)(
        sorted(por_rodada.get((g["parte"], g["secao"], r), [])))
    for g in fonte:
        d = date.fromisoformat(g["data"]).toordinal()
        m0 = mediana(g["rodada"], g) if g["rodada"] is not None else None
        m1 = mediana(g["rodada"] + 1, g) if g["rodada"] is not None else None
        if not e.ano_inicio - 1 <= int(g["data"][:4]) <= e.ano_fim + 1:
            motivo = "fora da temporada"
        elif m0 is not None and d < m0 - 14:
            motivo = f"antes da rodada, em {date.fromordinal(m0)}"
        elif m1 is not None and d < m1 - 28:
            motivo = f"antes da rodada seguinte, em {date.fromordinal(m1)}"
        else:
            continue
        avisos.append(f"data do solofutbol errada — {g['mandante']} {g['gm']}-{g['gv']} {g['visitante']} (rodada "
                      f"{g['rodada']}: {g['data']}, {motivo}; {g['ref']}): erro de digitação do site, fica sem data")
        g["data_errada"] = True
    rs = {k: j for k, j in enumerate(jogos_rsssf) if j.get("j")}
    ligado: dict[int, dict] = {}
    usado: set[int] = set()

    def par(g: dict, j: dict) -> bool:
        return {g["m"], g["v"]} == {j["m"], j["v"]} and j["fase"] in g["fases"]

    def placar(g: dict, j: dict) -> tuple[int | None, int | None]:   # o placar do site na ordem da RSSSF
        return (g["gm"], g["gv"]) if g["m"] == j["m"] else (g["gv"], g["gm"])

    passos = [
        lambda g, j: par(g, j) and g["rodada"] is not None and j["j"].rodada == g["rodada"],
        lambda g, j: par(g, j) and g["m"] == j["m"] and (g["gm"], g["gv"]) == (j["j"].gm, j["j"].gv),
        lambda g, j: par(g, j) and g["m"] == j["v"] and (g["gv"], g["gm"]) == (j["j"].gm, j["j"].gv),
    ]
    for bate in passos:
        for n, g in enumerate(fonte):
            if n in usado:
                continue
            cands = [k for k, j in rs.items() if k not in ligado and bate(g, j)]
            if len(cands) != 1 or sum(1 for n2, g2 in enumerate(fonte) if n2 not in usado and bate(g2, rs[cands[0]])) != 1:
                continue
            k = cands[0]
            ligado[k] = g   # (com "data_errada": ligado, mas sem data; o mando vale, RC5-619)
            usado.add(n)
            x = rs[k]["j"]
            gm, gv = rs[k].get("gm", x.gm), rs[k].get("gv", x.gv)   # (o placar depois do CORRIGE, RC5-622)
            if gm is not None and placar(g, rs[k]) != (gm, gv):
                avisos.append(f"placar diferente no solofutbol — {rs[k]['m']} x {rs[k]['v']} (rodada {x.rodada}): RSSSF "
                              f"{gm}-{gv}, solofutbol {g['mandante']} {g['gm']}-{g['gv']} {g['visitante']} "
                              f"({g['ref']}); fica o da RSSSF")
    for n, g in enumerate(fonte):
        if n not in usado and any(j["fase"] in g["fases"] for j in rs.values()):
            avisos.append(f"solofutbol sem jogo da RSSSF — {g['mandante']} {g['gm']}-{g['gv']} {g['visitante']} "
                          f"({g['data']}, rodada {g['rodada']}, {g['ref']}); fica de fora")
    return ligado, avisos


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in sys.argv[1:]:
        js = jogos(int(a))
        print(a, len(js), "jogos;", sum(1 for g in js if g["data"]), "com data")
        for g in js[:5]:
            print(" ", g["ref"], g["data"], g["rodada"], g["mandante"], g["gm"], "x", g["gv"], g["visitante"], "|", g["secao"])
