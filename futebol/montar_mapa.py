"""Monta painel/mapa.js: os contornos do globo do seletor de competições (países e estados do Brasil), em graus.

Fontes (baixadas uma vez, fora do repositório; o mapa não muda com os dados):
  - Natural Earth 5.1.2, países em "map units" 1:50m (domínio público; separa Inglaterra, Escócia, Gales e Irlanda
    do Norte): https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.2/geojson/ne_50m_admin_0_map_units.geojson
  - IBGE, malha das UFs (qualidade mínima) e a lista dos estados:
    https://servicodados.ibge.gov.br/api/v3/malhas/paises/BR?formato=application/vnd.geo%2Bjson&qualidade=minima&intrarregiao=UF
    https://servicodados.ibge.gov.br/api/v1/localidades/estados

Uso: python -X utf8 futebol/montar_mapa.py <ne_50m_admin_0_map_units.geojson> <br_uf.geojson> <estados.json>

Sem a Antártida. Cada unidade leva o código FIFA usado no banco (pais.codigo), a confederação (o "continente" do
seletor), o nome em português, o ponto do rótulo (centro do zoom), o raio da parte principal em graus (o tamanho do
zoom) e os polígonos: anéis em centésimos de grau, cada ponto como diferença do anterior. O anel de fora vai no sentido
horário e os buracos no anti-horário (a convenção da d3-geo, que desenha o globo no painel).
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SAIDA = ROOT / "painel" / "mapa.js"
TOLERANCIA = 0.04          # simplificação (Douglas-Peucker), em graus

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
# área de cada continente (confederação) no zoom, em graus: oeste, sul, leste, norte (Oceania passa de 180°: soma 360)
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
    """Área com sinal (lon para a direita, lat para cima): negativa no sentido horário."""
    return sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])) / 2


def distancia(a: tuple, b: tuple) -> float:
    """Distância no globo, em graus."""
    (l1, f1), (l2, f2) = (map(math.radians, a)), (map(math.radians, b))
    h = math.sin((f2 - f1) / 2) ** 2 + math.cos(f1) * math.cos(f2) * math.sin((l2 - l1) / 2) ** 2
    return math.degrees(2 * math.asin(min(1, math.sqrt(h))))


def codificar(anel: list) -> list:
    """Anel -> [lon0, lat0, dlon1, dlat1, ...] em centésimos de grau, sem pontos repetidos e fechado."""
    q = [(round(x * 100), round(y * 100)) for x, y in anel]
    q = [q[0]] + [p for a, p in zip(q, q[1:]) if p != a]
    if q[-1] != q[0]:
        q.append(q[0])
    if len(q) < 4:
        return []
    saida = list(q[0])
    for (ax, ay), (bx, by) in zip(q, q[1:]):
        saida += [bx - ax, by - ay]
    return saida


def poligonos(geom: dict) -> list:
    if geom["type"] == "Polygon":
        return [geom["coordinates"]]
    return geom["coordinates"] if geom["type"] == "MultiPolygon" else []


def unidade(geom: dict, tol: float, min_area: float, rotulo: tuple | None) -> dict | None:
    """Polígonos simplificados e codificados; o raio é a maior distância do rótulo (ou do centro) à parte principal."""
    polis, maior = [], None
    for poli in poligonos(geom):
        aneis = []
        for i, anel in enumerate(poli):
            s = simplificar([(lon, max(lat, -85)) for lon, lat in anel], tol)
            a = area(s)
            if i == 0 and (maior is None or abs(a) > abs(maior[0])):
                maior = (a, s, poli)
            if abs(a) < min_area or len(s) < 4:
                if i == 0:
                    break
                continue
            if (a < 0) != (i == 0):   # fora no sentido horário, buraco no anti-horário
                s = s[::-1]
            cod = codificar(s)
            if cod:
                aneis.append(cod)
        if aneis:
            polis.append(aneis)
    if not polis and maior:
        s = maior[1] if maior[0] < 0 else maior[1][::-1]
        polis = [[codificar(s)]] if codificar(s) else []   # pequena demais para o centésimo de grau (Vaticano, Mônaco...): fica de fora
    if not polis or not maior:
        return None
    pts = maior[1]
    if rotulo is None:
        xs, ys = [x for x, _ in pts], [y for _, y in pts]
        rotulo = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2)
    raio = max(distancia(rotulo, p) for p in pts)
    return {"p": [round(rotulo[0], 2), round(rotulo[1], 2)], "r": round(raio, 2), "g": polis}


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
        r = unidade({"type": "MultiPolygon", "coordinates": polis}, TOLERANCIA, 0.003, (p["LABEL_X"], p["LABEL_Y"]))
        if not r:
            continue
        nome = NOMES.get(gu) or p.get("NAME_PT") or p["NAME"]
        iso = p["ISO_A3"] if p["ISO_A3"] != "-99" else gu
        mundo.append({"id": gu, "f": FIFA.get(gu, [iso]), "n": nome, "c": confederacao(p), **r})
    siglas = {str(e["id"]): (e["sigla"], e["nome"]) for e in json.load(open(uf_lista, encoding="utf-8"))}
    ufs = []
    for f in json.load(open(uf_geo, encoding="utf-8"))["features"]:
        sigla, nome = siglas[str(f["properties"]["codarea"])]
        ufs.append({"id": sigla, "n": nome, **unidade(f["geometry"], TOLERANCIA / 4, 0.00005, None)})
    areas = {}
    for conf, (o, s, l, n) in AREAS.items():
        centro = ((o + l) / 2, (s + n) / 2)
        cantos = [(x, y) for x in (o, centro[0], l) for y in (s, centro[1], n)]
        areas[conf] = [round(centro[0] - 360 if centro[0] > 180 else centro[0], 2), round(centro[1], 2),
                       round(max(distancia(centro, c) for c in cantos), 2)]
    dados = {"cont": areas, "mundo": mundo, "uf": ufs}
    SAIDA.write_text("// gerado por futebol/montar_mapa.py (Natural Earth 5.1.2 e IBGE); não editar à mão\nwindow.MAPA = "
                     + json.dumps(dados, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
    print(f"{SAIDA.relative_to(ROOT)}: {len(mundo)} unidades, {len(ufs)} UFs, {SAIDA.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main(*sys.argv[1:4])
