"""Revisão MTN1 (cópia de revisao/GUI1) (cópia de revisao/CGO1/sw_ler.py): lê os jogos do feed embutido na página de resultados do Soccerway (formato Flashscore: ~AA÷id ¬AD÷hora unix
¬ER÷rodada ¬AE÷mandante ¬AF÷visitante ¬AG÷gols mandante ¬AH÷gols visitante)."""
import re, datetime as dt
def jogos(arq):
    t = open(arq, encoding="utf-8", errors="replace").read()
    out = []
    vistos = set()
    for bloco in t.split("~AA÷")[1:]:
        jid = bloco.split("¬", 1)[0]
        if jid in vistos:  # o feed repete a última rodada (mesmo id): conta uma vez
            continue
        vistos.add(jid)
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c: continue
        ts = int(c.get("AD", "0") or 0)
        # Mauritânia: UTC+0 (o dia local)
        dia = (dt.datetime.fromtimestamp(ts, dt.timezone(dt.timedelta(hours=0)))).date().isoformat() if ts else None
        g = (int(c["AG"]), int(c["AH"])) if c.get("AG", "").isdigit() and c.get("AH", "").isdigit() else None
        out.append({"id": jid, "data": dia, "rodada": c.get("ER", ""), "m": c["AE"], "v": c["AF"], "g": g})
    return out
if __name__ == "__main__":
    import sys; sys.stdout.reconfigure(encoding="utf-8")
    js = jogos(sys.argv[1]); print(len(js)); print(js[:3]); print(sorted({j["m"] for j in js}))
