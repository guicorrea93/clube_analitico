"""Baixa da ESPN (placar do dia) a copa da liga (arg.copa_lpf) nos dias dos jogos do pacote e no dia seguinte (a ESPN data
em UTC), menos a edição 2020 (Copa Maradona), que o cache da arg-1 já tem. Cache: data/cache/revisao/ARGCL/espn/<liga>/<dia>.json;
1 pedido a cada 2 s. Uso: python revisao/ARGCL/baixar_espn_dias.py"""
import csv, json, sys, time, urllib.request, datetime as dt
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
UA = {"User-Agent": "clube-analitico-revisao/1.0 (uso pessoal)"}
def baixar(liga, dias):
    pasta = RAIZ / "data/cache/revisao/ARGCL/espn" / liga; pasta.mkdir(parents=True, exist_ok=True)
    for d in sorted(dias):
        arq = pasta / f"{d:%Y%m%d}.json"
        if arq.exists(): continue
        url = f"https://site.api.espn.com/apis/site/v2/sports/soccer/{liga}/scoreboard?dates={d:%Y%m%d}"
        for t in range(3):
            try:
                arq.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()); break
            except urllib.error.HTTPError as e:
                if e.code == 429: time.sleep(45); continue
                print("erro", d, e); break
        time.sleep(2)
if __name__ == "__main__":
    dias = set()
    for p in csv.DictReader(open(RAIZ / "data/coleta/arg-copa-liga/pacote/partidas.csv", encoding="utf-8")):
        if p["temporada"] == "2020": continue
        d = dt.date.fromisoformat(p["data"]); dias |= {d, d + dt.timedelta(days=1)}
    print(len(dias), "dias", flush=True)
    baixar("arg.copa_lpf", dias)
    print("fim")
