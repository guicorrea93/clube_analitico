"""Revisão CHI3 (cópia de revisao/BOL2/sw_ler.py; hora do Chile ~UTC-4): lê os jogos do feed embutido na página de resultados do Soccerway (formato Flashscore: ~AA÷id ¬AD÷hora unix
¬ER÷rodada ¬AE÷mandante ¬AF÷visitante ¬AG÷gols mandante ¬AH÷gols visitante)."""
import re, datetime as dt
def jogos(arq):
    t = open(arq, encoding="utf-8", errors="replace").read()
    out = []
    for bloco in t.split("~AA÷")[1:]:
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c: continue
        ts = int(c.get("AD", "0") or 0)
        # hora local da Bolívia (UTC-4)
        dia = (dt.datetime.utcfromtimestamp(ts) - dt.timedelta(hours=4)).date().isoformat() if ts else None
        g = (int(c["AG"]), int(c["AH"])) if c.get("AG", "").isdigit() and c.get("AH", "").isdigit() else None
        out.append({"data": dia, "rodada": c.get("ER", ""), "m": c["AE"], "v": c["AF"], "g": g})
    # a página traz o mesmo feed duas vezes: um jogo só por (data, mandante, visitante)
    vistos, unicos = set(), []
    for j in out:
        k = (j["data"], j["m"], j["v"])
        if k not in vistos:
            vistos.add(k); unicos.append(j)
    return unicos
if __name__ == "__main__":
    import sys; sys.stdout.reconfigure(encoding="utf-8")
    js = jogos(sys.argv[1]); print(len(js)); print(js[:3]); print(sorted({j["m"] for j in js}))
