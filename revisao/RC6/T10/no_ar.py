"""RC6/T10: o que o painel 5a862453 (= site) mostra nos achados que a carga levou ao ar (RC5-241, 269, 270, 273; D-183,
D-184, D-186; QAT1-001). Só leitura. Uso: python -I -X utf8 revisao/RC6/T10/no_ar.py"""
import json, subprocess
def P(s, rev="5a862453"):
    t = subprocess.run(["git", "show", f"{rev}:painel/dados/{s}.js"], capture_output=True).stdout.decode("utf-8")
    return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
def ed(s, anos, rev="5a862453"):
    D = P(s, rev)
    for e, x in zip(D["EDS"], D["ED"]):
        if str(e.get("t") or e["ano"]) in anos:
            yield e, x
for s, anos in (("bra-sc-1", ["1931"]), ("bra-pa-1", ["2012"]), ("bra-sp-1", ["2008"]), ("bra-rs-1", ["2008"]), ("bra-mg-1", ["2021"]), ("bra-go-1", ["1971"]),
                ("bra-pb-1", ["1936", "1937", "1943", "1944", "1950", "1953", "1958", "1976", "1989", "2001"]),
                ("bra-ma-1", ["1927", "1928", "1941", "1944", "1946", "1955"]), ("bra-se-1", ["1962", "1963", "1964", "1965", "1966", "1967", "1983"])):
    for e, x in ed(s, anos):
        pun = [p for p in (e.get("pun") or [])]
        print(s, e.get("t") or e["ano"], "campeão", x.get("campeao"), "| vice", x.get("vice"), "| 3º", x.get("terceiro"), "| tab", [r[:2] + ([r[9]] if len(r) > 9 else []) for r in e["tab"][:5]], "| pun", pun[:4], "| nota", (e.get("nota") or "")[:160])
D = P("bra-serie-c")
for e in D["EDS"]:
    if e["ano"] == 1992:
        tab = [r[0] for r in e["tab"]]
        print("bra-serie-c 1992 chaves jogo:", list(e.keys()))
        for g in e["jogos"]:
            if {tab[g[1]], tab[g[2]]} == {"Tuna Luso", "Fluminense-BA"}: print("  jogo", g, tab[g[1]], tab[g[2]])
for e, x in ed("qat-1", ["2023/24"]):
    print("qat-1 2023/24 rb", e.get("rb"), [r[:2] for r in e["tab"][-3:]])
