"""Monta painel/mapa.js: o mapa-múndi (e os estados do Brasil) do seletor de competições, já projetado em SVG.

Fontes (baixadas uma vez, fora do repositório; o mapa não muda com os dados):
  - Natural Earth 5.1.2, países em "map units" 1:50m (domínio público; separa Inglaterra, Escócia, Gales e Irlanda
    do Norte): https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_50m_admin_0_map_units.geojson
  - IBGE, malha das UFs (qualidade mínima) e a lista dos estados:
    https://servicodados.ibge.gov.br/api/v3/malhas/paises/BR?formato=application/vnd.geo%2Bjson&qualidade=minima&intrarregiao=UF
    https://servicodados.ibge.gov.br/api/v1/localidades/estados

Uso: python -X utf8 futebol/montar_mapa.py <ne_50m_admin_0_map_units.geojson> <br_uf.geojson> <estados.json>

Projeção Natural Earth I, 1000 de largura; sem a Antártida; as ilhas da Oceania a oeste de 180° passam para o leste
(somam 360°), para a Oceania ficar inteira. Cada unidade leva o código FIFA usado no banco (pais.codigo), a confederação
(o "continente" do seletor), o nome em português, a caixa (x0, y0, x1, y1) e o ponto do rótulo.
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAIDA = ROOT / "painel" / "mapa.js"
LARGURA = 1000
TOLERANCIA = 0.12          # simplificação (Douglas-Peucker), em unidades do mapa de 1000 de largura

# unidade da Natural Earth (GU_A3) -> códigos do banco; as que não estão aqui usam o próprio ISO3 do NE quando ele bate
FIFA = {"DZA": ["ALG"], "AGO": ["ANG"], "BWA": ["BOT"], "COG": ["CGO"], "GIN": ["GUI"], "MRT": ["MTN"], "ZAF": ["RSA"],
        "TZA": ["TAN"], "ZMB": ["ZAM"], "CRI": ["CRC"], "GTM": ["GUA"], "HTI": ["HAI"], "HND": ["HON"], "NIC": ["NCA"],
        "PRI": ["PUR"], "KNA": ["SKN"], "TTO": ["TRI"], "VCT": ["VIN"], "CHL": ["CHI"], "PRY": ["PAR"], "URY": ["URU"],
        "ASM": ["ASA"], "WSM": ["SAM"], "SLB": ["SOL"], "PYF": ["TAH"], "TON": ["TGA"], "VUT": ["VAN"], "SAU": ["KSA"],
        "MYS": ["MAS"], "ARE": ["UAE"], "HRV": ["CRO"], "DNK": ["DEN"], "SCT": ["SCO"], "WLS": ["WAL"], "NIR": ["NIR"],
        "DEU": ["GER", "GDR"], "CZE": ["CZE", "TCH"], "GRC": ["GRE"], "NLD": ["NED"], "PRX": ["POR"], "PMD": ["POR"],
        "PAZ": ["POR"], "CHE": ["SUI"], "FXX": ["FRA"], "ESP": ["ESP"], "ENG": ["ENG"], "IRN": ["IRN"], "LBY": ["LBY"],
        "SDN": ["SDN"], "SEN": ["SEN"], "BGD": ["BAN"], "IDN": ["IDN"], "PHL": ["PHI"], "VNM": ["VIE"], "MNG": ["MGL"],
        "KHM": ["CAM"], "LKA": ["SRI"], "NPL": ["NEP"], "OMN": ["OMA"], "KWT": ["KUW"], "BHR": ["BHR"], "LBN": ["LIB"],
        "PSX": ["PLE"], "SGP": ["SGP"], "BRN": ["BRU"], "TWN": ["TPE"], "PRK": ["PRK"], "FJI": ["FIJ"]}
# países que a NE parte em pedaços e que ficam separados no mapa (o resto junta pelo ADM0_A3: Bélgica, Papua, Antígua...)
SEPARADOS = {"GBR", "FRA", "PRT", "NLD", "NOR"}
UEFA_NA_ASIA = {"TUR", "ISR", "CYP", "KAZ", "ARM", "AZE", "GEO", "CYN"}
CONCACAF_NA_AMSUL = {"GUY", "SUR", "GUF"}
# área de cada continente (confederação) no zoom, em graus: oeste, sul, leste, norte (Oceania depois de 180° somando 360)
AREAS = {"CONMEBOL": (-92, -56, -30, 13), "CONCACAF": (-128, 1, -52, 55), "UEFA": (-25, 34, 52, 71), "CAF": (-20, -36, 55, 38),
         "AFC": (30, -44, 155, 50), "OFC": (140, -48, 215, 2)}
NOMES = {"ENG": "Inglaterra", "SCT": "Escócia", "WLS": "País de Gales", "NIR": "Irlanda do Norte", "PRX": "Portugal",
         "FXX": "França", "PYF": "Taiti", "DEU": "Alemanha", "CZE": "Tchéquia", "NLD": "Holanda", "KNA": "São Cristóvão e Névis",
         "VCT": "São Vicente e Granadinas", "ATG": "Antígua e Barbuda", "LCA": "Santa Lúcia", "COD": "RD Congo",
         "COG": "Congo", "CIV": "Costa do Marfim", "BWA": "Botswana", "ASM": "Samoa Americana", "COK": "Ilhas Cook",
         "BEL": "Bélgica", "PNG": "Papua-Nova Guiné"}


def confederacao(p: dict) -> str | None:
    gu, cont = p["GU_A3"], p["CONTINENT"]
    if gu in UEFA_NA_ASIA or p["ADM0_A3"] in UEFA_NA_ASIA:
        return "UEFA"
    if gu in CONCACAF_NA_AMSUL:
        return "CONCACAF"
    if gu == "AUS":
        return "AFC"
    if p["ADM0_A3"] == "PRT":
        return "UEFA"
    cont = {"Seven seas (open ocean)": {"Africa": "Africa", "Oceania": "Oceania", "Americas": "North America"}.get(
        p["REGION_UN"], "Asia")}.get(cont, cont)
    return {"Europe": "UEFA", "Africa": "CAF", "South America": "CONMEBOL", "North America": "CONCACAF", "Asia": "AFC",
            "Oceania": "OFC"}.get(cont)


def projetar(lon: float, lat: float) -> tuple[float, float]:
    """Natural Earth I (Šavrič et al.), em unidades de um mapa de LARGURA de largura com o centro no meridiano 0."""
    l, f = math.radians(lon), math.radians(lat)
    f2 = f * f
    f4 = f2 * f2
    x = l * (0.8707 - 0.131979 * f2 + f4 * (-0.013791 + f4 * (0.003971 * f2 - 0.001529 * f4)))
    y = f * (1.007226 + f2 * (0.015085 + f4 * (-0.044475 + 0.028874 * f2 - 0.005916 * f4)))
    k = LARGURA / (2 * 0.8707 * math.pi)
    return LARGURA / 2 + x * k, -y * k


def simplificar(pts: list, tol: float) -> list:
    """Douglas-Peucker sem recursão; mantém o primeiro e o último ponto."""
    if len(pts) < 4:
        return pts
    manter = [False] * len(pts)
    manter[0] = manter[-1] = True
    pilha = [(0, len(pts) - 1)]
    while pilha:
        a, b = pilha.pop()
        (ax, ay), (bx, by) = pts[a], pts[b]
        dx, dy = bx - ax, by - ay
        n = math.hypot(dx, dy) or 1e-12
        maior, im = -1.0, -1
        for i in range(a + 1, b):
            px, py = pts[i]
            d = abs(dy * (px - ax) - dx * (py - ay)) / n if (dx or dy) else math.hypot(px - ax, py - ay)
            if d > maior:
                maior, im = d, i
        if maior > tol and im > 0:
            manter[im] = True
            pilha += [(a, im), (im, b)]
    return [p for p, m in zip(pts, manter) if m]


def area(pts: list) -> float:
    return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]))) / 2


def caminho(aneis: list) -> str:
    """Anéis projetados -> atributo d do SVG, relativo, com uma casa decimal."""
    partes = []
    for anel in aneis:
        q = [(round(x * 10), round(y * 10)) for x, y in anel]
        sem_rep = [q[0]] + [p for a, p in zip(q, q[1:]) if p != a]
        if len(sem_rep) < 3:
            continue
        x0, y0 = sem_rep[0]
        s = [f"M{x0 / 10:g} {y0 / 10:g}"]
        for (ax, ay), (bx, by) in zip(sem_rep, sem_rep[1:]):
            s.append(f"{(bx - ax) / 10:g} {(by - ay) / 10:g}".replace(" -", "-"))
        partes.append(s[0] + "l" + " ".join(s[1:]) + "z")
    return "".join(partes)


def poligonos(geom: dict) -> list:
    if geom["type"] == "Polygon":
        return [geom["coordinates"]]
    return geom["coordinates"] if geom["type"] == "MultiPolygon" else []


def unidade(geom: dict, oceania_leste: bool, tol: float, min_area: float) -> tuple[str, list, list] | None:
    aneis, caixa = [], [1e9, 1e9, -1e9, -1e9]
    maior = None
    for poli in poligonos(geom):
        for i, anel in enumerate(poli):
            pts = [projetar(lon + 360 if oceania_leste and lon < 0 else lon, max(lat, -58)) for lon, lat in anel]
            s = simplificar(pts, tol)
            a = area(s)
            if i == 0 and (maior is None or a > maior[0]):
                maior = (a, s)
            if a < min_area or len(s) < 4:
                continue
            aneis.append(s)
    if not aneis and maior:
        aneis = [maior[1]]
    if not aneis:
        return None
    for anel in aneis:
        for x, y in anel:
            caixa = [min(caixa[0], x), min(caixa[1], y), max(caixa[2], x), max(caixa[3], y)]
    xs, ys = [x for x, _ in maior[1]], [y for _, y in maior[1]]   # caixa da maior parte: o zoom no país (sem Alasca, Havaí...)
    return caminho(aneis), [round(v, 1) for v in caixa], [round(v, 1) for v in (min(xs), min(ys), max(xs), max(ys))]


def main(ne: str, uf_geo: str, uf_lista: str) -> None:
    grupos = {}   # chave da unidade -> (propriedades da parte principal, polígonos de todas as partes)
    for f in json.load(open(ne, encoding="utf-8"))["features"]:
        p = f["properties"]
        if p["ADM0_A3"] == "ATA" or not f["geometry"]:
            continue
        chave = p["GU_A3"] if p["ADM0_A3"] in SEPARADOS else p["ADM0_A3"]
        prop, polis = grupos.setdefault(chave, [p, []])
        if p["GU_A3"] == chave or (prop["GU_A3"] != chave and p["POP_EST"] > prop["POP_EST"]):
            grupos[chave][0] = p
        polis += poligonos(f["geometry"])
    mundo = []
    for gu, (p, polis) in grupos.items():
        conf = confederacao(p)
        leste = conf == "OFC" or gu in ("NZL", "FJI", "TON", "WSM", "ASM", "COK", "PYF", "NIU", "TKL", "WLF", "TUV", "KIR")
        r = unidade({"type": "MultiPolygon", "coordinates": polis}, leste, TOLERANCIA, 0.02)
        if not r:
            continue
        d, caixa, principal = r
        lx, ly = projetar(p["LABEL_X"] + (360 if leste and p["LABEL_X"] < 0 else 0), p["LABEL_Y"])
        nome = NOMES.get(gu) or p.get("NAME_PT") or p["NAME"]
        iso = p["ISO_A3"] if p["ISO_A3"] != "-99" else gu
        mundo.append({"id": gu, "f": FIFA.get(gu, [iso]), "n": nome, "c": conf,
                      "b": caixa, "bp": principal, "p": [round(lx, 1), round(ly, 1)], "d": d})
    siglas = {str(e["id"]): (e["sigla"], e["nome"]) for e in json.load(open(uf_lista, encoding="utf-8"))}
    ufs = []
    for f in json.load(open(uf_geo, encoding="utf-8"))["features"]:
        sigla, nome = siglas[str(f["properties"]["codarea"])]
        d, caixa, _ = unidade(f["geometry"], False, TOLERANCIA / 4, 0.0005)
        ufs.append({"id": sigla, "n": nome, "b": caixa, "p": [round((caixa[0] + caixa[2]) / 2, 1), round((caixa[1] + caixa[3]) / 2, 1)],
                    "d": d})
    y0 = min(u["b"][1] for u in mundo)
    y1 = max(u["b"][3] for u in mundo)
    x1 = max(u["b"][2] for u in mundo)
    areas = {}
    for conf, (o, s, l, n) in AREAS.items():
        xs, ys = zip(*(projetar(lon, lat) for lon in (o, (o + l) / 2, l) for lat in (s, n)))
        areas[conf] = [round(min(xs), 1), round(min(ys), 1), round(max(xs) - min(xs), 1), round(max(ys) - min(ys), 1)]
    dados = {"vb": [0, round(y0, 1), round(x1, 1), round(y1 - y0, 1)], "cont": areas, "mundo": mundo, "uf": ufs}
    SAIDA.write_text("// gerado por futebol/montar_mapa.py (Natural Earth 5.1.2 e IBGE); não editar à mão\nwindow.MAPA = "
                     + json.dumps(dados, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"{SAIDA.relative_to(ROOT)}: {len(mundo)} unidades, {len(ufs)} UFs, {SAIDA.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main(*sys.argv[1:4])
