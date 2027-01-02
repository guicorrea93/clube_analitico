"""RC6 / CC21, item 5 (D-313): grafias do mesmo jogador no mesmo clube. Duas grafias que ficam iguais sem acento, caixa,
pontuação e espaço (ex.: "Jose Perez" x "José Pérez") no mesmo clube, nos autores dos gols e nos artilheiros; e a mesma
pessoa com e sem o prenome abreviado ("J. Perez" x "Jose Perez") no mesmo clube em temporadas seguidas.
Uso: python -I revisao/RC6/CC21/grafias.py > revisao/RC6/CC21/grafias_saida.txt"""
import sys, re, collections
sys.path.insert(0, "revisao/RC6/CC21")
sys.path.insert(0, "coleta/comum-concacaf")
from comum import SLUGS, ler
from rsssf_concacaf import chave

for s in SLUGS:
    temp = {j["id"]: j["temporada"] for j in ler(s, "partidas")}
    uso = collections.defaultdict(lambda: collections.defaultdict(set))   # (clube, chave) -> grafia -> temporadas
    for g in ler(s, "gols"):
        if not g["jogador"] or g["jogador"] in ("?",):
            continue
        uso[(g["clube"], chave(g["jogador"]))][g["jogador"]].add(temp.get(g["partida_id"], "?"))
    for a in ler(s, "artilheiros"):
        uso[(a["clube"], chave(a["jogador"]))][a["jogador"] + " [artilheiro]"].add(a["temporada"])
    varios = {k: v for k, v in uso.items() if len({x.replace(" [artilheiro]", "") for x in v}) > 1}
    # abreviado: "J. Perez" e "Jose Perez" no mesmo clube
    por_sobrenome = collections.defaultdict(dict)
    for (c, k), v in uso.items():
        p = k.split()
        if len(p) >= 2:
            por_sobrenome[(c, p[-1])][k] = v
    abrev = []
    for (c, sob), ks in por_sobrenome.items():
        for k in ks:
            p = k.split()
            if len(p[0]) == 1:
                for k2 in ks:
                    p2 = k2.split()
                    if k2 != k and len(p2) == len(p) and p2[0].startswith(p[0]) and len(p2[0]) > 1 and p2[1:] == p[1:]:
                        t1 = set().union(*ks[k].values()); t2 = set().union(*ks[k2].values())
                        abrev.append(f"{c}: {sorted(ks[k])} {sorted(t1)[:3]} x {sorted(ks[k2])} {sorted(t2)[:3]}")
    print(f"== {s}: grafias só de acento/caixa/pontuação: {len(varios)}; prenome abreviado x inteiro: {len(abrev)}")
    for (c, k), v in list(varios.items())[:6]:
        print(f"   {c}: " + " | ".join(f"{g} ({','.join(sorted(ts)[:3])})" for g, ts in v.items()))
    for l in abrev[:4]:
        print("   abrev.", l)
