"""Revisão PAR2: lê os jogos do feed embutido na página de resultados do Soccerway (formato Flashscore: ~AA÷id ¬AD÷hora unix
¬ER÷rodada ¬AE÷mandante ¬AF÷visitante ¬AG÷gols mandante ¬AH÷gols visitante)."""
import re, datetime as dt
def jogos(arq):
    t = open(arq, encoding="utf-8", errors="replace").read()
    out = []
    for bloco in t.split("~AA÷")[1:]:
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c: continue
        ts = int(c.get("AD", "0") or 0)
        # hora local do Paraguai (UTC-3/-4): o dia local é o de UTC-4
        dia = (dt.datetime.utcfromtimestamp(ts) - dt.timedelta(hours=4)).date().isoformat() if ts else None
        g = (int(c["AG"]), int(c["AH"])) if c.get("AG", "").isdigit() and c.get("AH", "").isdigit() else None
        out.append({"data": dia, "rodada": c.get("ER", ""), "m": c["AE"], "v": c["AF"], "g": g})
    return out
if __name__ == "__main__":
    import sys; sys.stdout.reconfigure(encoding="utf-8")
    js = jogos(sys.argv[1]); print(len(js)); print(js[:3]); print(sorted({j["m"] for j in js}))
