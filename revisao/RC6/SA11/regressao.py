"""SA11 (29/12): regressão do pacote no commit contra 06582ab0, por competição.
Uso: python -I regressao.py <dir_velho> <dir_novo> slug [slug...]
"""
import csv, sys, os
from collections import Counter, defaultdict

def ler(d, s, f):
    p = os.path.join(d, s, f + ".csv")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))

def resumo(d, s):
    ed = {e["temporada"]: e for e in ler(d, s, "edicoes")}
    pt = ler(d, s, "partidas")
    cl = ler(d, s, "classificacao_final")
    por = defaultdict(lambda: {"jogos": 0, "gols": 0, "semdata": 0})
    for p in pt:
        r = por[p["temporada"]]
        r["jogos"] += 1
        try:
            r["gols"] += int(p["gols_mandante"] or 0) + int(p["gols_visitante"] or 0)
        except ValueError:
            pass
        if not p["data"]:
            r["semdata"] += 1
    cls = defaultdict(list)
    for c in cl:
        cls[c["temporada"]].append(c)
    return ed, pt, por, cls

def main():
    dv, dn = sys.argv[1], sys.argv[2]
    for s in sys.argv[3:]:
        print("=" * 30, s)
        ev, pv, rv, cv = resumo(dv, s)
        en, pn, rn, cn = resumo(dn, s)
        temps = sorted(set(ev) | set(en) | set(rv) | set(rn))
        for t in temps:
            a, b = ev.get(t, {}), en.get(t, {})
            msgs = []
            if not a or not b:
                msgs.append("edição " + ("NOVA" if b else "SUMIU"))
            for k in ("campeao", "vice", "num_clubes", "formato", "oficial"):
                if a.get(k, "") != b.get(k, "") and a and b:
                    msgs.append(f"{k}: {a.get(k,'')!r} -> {b.get(k,'')!r}")
            for k in ("jogos", "gols", "semdata"):
                if rv[t][k] != rn[t][k]:
                    msgs.append(f"{k} {rv[t][k]}->{rn[t][k]}")
            ca = [(c["posicao"], c["clube"], c["situacao"]) for c in cv.get(t, [])]
            cb = [(c["posicao"], c["clube"], c["situacao"]) for c in cn.get(t, [])]
            if ca != cb:
                top_a = [x[1] for x in ca[:3]]; top_b = [x[1] for x in cb[:3]]
                if top_a != top_b:
                    msgs.append(f"top3 {top_a} -> {top_b}")
                sa = sorted((x[1], x[2]) for x in ca if x[2] not in ("", "campeao", "vice"))
                sb = sorted((x[1], x[2]) for x in cb if x[2] not in ("", "campeao", "vice"))
                if sa != sb:
                    msgs.append(f"situacao {sorted(set(sa)-set(sb))} -> {sorted(set(sb)-set(sa))}")
                if len(ca) != len(cb):
                    msgs.append(f"clubes_class {len(ca)}->{len(cb)}")
                elif top_a == top_b and sa == sb:
                    msgs.append("ordem/posições mudaram")
            if msgs:
                print(t, "|", "; ".join(msgs))
        # jogos: por id
        iv = {p["id"]: p for p in pv}; inn = {p["id"]: p for p in pn}
        trocou = []
        for i in sorted(set(iv) & set(inn)):
            a, b = iv[i], inn[i]
            if (a["mandante"], a["visitante"]) != (b["mandante"], b["visitante"]) and \
               {a["mandante"], a["visitante"]} != {b["mandante"], b["visitante"]}:
                trocou.append((i, a["data"], a["mandante"], a["visitante"], b["data"], b["mandante"], b["visitante"]))
        print("ids que mudaram de jogo (clubes diferentes):", len(trocou))
        for x in trocou[:40]:
            print("   ", x)
        mando = [(i, iv[i]["mandante"], iv[i]["visitante"]) for i in set(iv) & set(inn)
                 if (iv[i]["mandante"], iv[i]["visitante"]) == (inn[i]["visitante"], inn[i]["mandante"])]
        print("ids com mando invertido:", len(mando), sorted(mando)[:10])
        placar = [(i, iv[i]["temporada"], iv[i]["mandante"], iv[i]["visitante"],
                   iv[i]["gols_mandante"] + "-" + iv[i]["gols_visitante"],
                   inn[i]["gols_mandante"] + "-" + inn[i]["gols_visitante"])
                  for i in set(iv) & set(inn)
                  if (iv[i]["mandante"], iv[i]["visitante"]) == (inn[i]["mandante"], inn[i]["visitante"]) and
                  (iv[i]["gols_mandante"], iv[i]["gols_visitante"]) != (inn[i]["gols_mandante"], inn[i]["gols_visitante"])]
        print("ids com placar mudado:", len(placar))
        for x in sorted(placar)[:30]:
            print("   ", x)
        sum_ids = sorted(set(iv) - set(inn)); nov_ids = sorted(set(inn) - set(iv))
        print("ids sumidos:", len(sum_ids), sum_ids[:15]); print("ids novos:", len(nov_ids), nov_ids[:15])
        # jogos sumidos por chave (temporada, mandante, visitante, placar)
        kv = Counter((p["temporada"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"]) for p in pv)
        kn = Counter((p["temporada"], p["mandante"], p["visitante"], p["gols_mandante"], p["gols_visitante"]) for p in pn)
        sumiu = kv - kn
        print("jogos (temp,mand,vis,placar) sumidos:", sum(sumiu.values()))
        for x in list(sumiu)[:40]:
            print("   ", x, sumiu[x])
        # datas: perdidas / trocadas por id (mesmo jogo)
        perd, troc = [], []
        for i in set(iv) & set(inn):
            a, b = iv[i], inn[i]
            if {a["mandante"], a["visitante"]} != {b["mandante"], b["visitante"]}:
                continue
            if a["data"] and not b["data"]:
                perd.append((i, a["data"], a["mandante"], a["visitante"], b["observacao"][:90]))
            elif a["data"] and b["data"] and a["data"] != b["data"]:
                troc.append((i, a["data"], b["data"], a["mandante"], a["visitante"]))
            elif not a["data"] and b["data"]:
                pass
        ganhou = sum(1 for i in set(iv) & set(inn) if not iv[i]["data"] and inn[i]["data"])
        print("datas perdidas:", len(perd), " trocadas:", len(troc), " ganhas:", ganhou)
        porano = Counter(x[0][:4] if "-" in x[0] else x[0] for x in perd)
        print("   perdidas por temporada(id):", dict(sorted(Counter(iv[x[0]]["temporada"] for x in perd).items())))
        semnota = [x for x in perd if "data entre" not in inn[x[0]]["observacao"]]
        print("   perdidas sem nota 'data entre':", len(semnota))
        for x in semnota[:15]:
            print("     ", x)
        print("   trocadas por temporada:", dict(sorted(Counter(iv[x[0]]["temporada"] for x in troc).items())))
        for x in sorted(troc)[:20]:
            print("     ", x)
        # 2 jogos no mesmo dia (novos)
        def dobra(pt):
            c = defaultdict(list)
            for p in pt:
                if p["data"]:
                    for cl in (p["mandante"], p["visitante"]):
                        c[(p["data"], cl)].append(p["id"])
            return {k: v for k, v in c.items() if len(v) > 1}
        dv_, dn_ = dobra(pv), dobra(pn)
        novos = {k: v for k, v in dn_.items() if k not in dv_}
        print("clube 2 jogos no mesmo dia: velho", len(dv_), "novo", len(dn_), "novos", len(novos))
        for k, v in list(novos.items())[:20]:
            print("    ", k, v)
        auto = [p["id"] for p in pn if p["mandante"] == p["visitante"]]
        print("clube contra ele mesmo:", auto)
        # clubes
        cv_ = {c["clube"] for c in ler(dv, s, "clubes")}; cn_ = {c["clube"] for c in ler(dn, s, "clubes")}
        print("clubes novos:", sorted(cn_ - cv_)); print("clubes sumidos:", sorted(cv_ - cn_))

main()
