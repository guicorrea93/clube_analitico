import sys, json, urllib.parse
sys.path.insert(0,"revisao/SAC"); sys.stdout.reconfigure(encoding="utf-8")
from baixar import baixar
T = []
T += ["Copa Argentina 1969","Copa Argentina 1970"] + [f"Copa Argentina {a}-{str(a+1)[2:]}" for a in range(2011,2020)] + [f"Copa Argentina {a}" for a in (2022,2023,2024,2025)]
T += [f"Copa Chile {a}" for a in list(range(1958,1963))+[1974,1975,1977,1978]+list(range(1979,1997))+[1998,2000,2009,2010,2011,2015,2016,2017,2018,2019,2021,2022,2023,2024,2025]] + ["Copa Chile 2008-09","Copa Chile 2012-13","Copa Chile 2013-14","Copa Chile 2014-15"]
T += ["Copa Colombia 1950-51","Copa Colombia 1952-53"] + [f"Copa Colombia {a}" for a in range(2008,2026)]
T += ["Copa Ecuador 2018-19","Copa Ecuador 2022","Copa Ecuador 2024","Copa Ecuador 2025"]
T += [f"Copa Paraguay {a}" for a in (2018,2019,2021,2022,2023,2024,2025)]
T += [f"Copa AUF Uruguay {a}" for a in (2022,2023,2024,2025)]
T += [f"Copa Venezuela {a}" for a in list(range(1932,1996))+list(range(2008,2020))+[2024,2025]] + ["Copa Venezuela 2007-08","Copa Venezuela 2007"]
res = {}
for i in range(0, len(T), 50):
    ts = T[i:i+50]
    url = "https://es.wikipedia.org/w/api.php?action=query&format=json&redirects=1&titles=" + urllib.parse.quote("|".join(ts))
    t = baixar(url, f"existe_es_{i}.json")
    d = json.loads(t)["query"]
    red = {r["from"]: r["to"] for r in d.get("redirects", [])}
    norm = {r["from"]: r["to"] for r in d.get("normalized", [])}
    ok = {p["title"] for p in d["pages"].values() if "missing" not in p}
    for x in ts:
        y = red.get(norm.get(x, x), norm.get(x, x))
        res[x] = y if y in ok else None
json.dump(res, open("data/cache/revisao/SAC/existe_es.json","w",encoding="utf-8"), ensure_ascii=False, indent=0)
print("existem:", sum(1 for v in res.values() if v), "de", len(res))
print("faltam:", [k for k,v in res.items() if not v])
