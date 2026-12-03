"""Campeão, vice, 3º, jogos e gols por edição: painel da 3ª rodada (commit f1933349, 22/11 11:36) x site de hoje
(data/cache/revisao/RC4/site/<slug>.js, igual ao painel/dados local em 03/12).
Uso: python -I revisao/RC4/totais.py [ref] > SCRATCH/RC4/reg/totais_saida.txt"""
import json, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
REF = sys.argv[1] if len(sys.argv) > 1 else "f1933349"
SLUGS = ["bra-serie-a", "bra-serie-b", "bra-serie-c", "bra-serie-d", "bra-copa-do-brasil", "bra-sp-1", "bra-sp-2", "arg-1", "uru-1",
         "par-1", "chi-1", "col-1", "per-1", "ecu-1", "eng-1", "esp-1", "ita-1", "ger-1", "fra-1", "por-1"]
def ld(t): return json.loads(t[t.index("=") + 1:].strip().rstrip(";"))
def chave(e): return f"{e['ano']}{(' ' + e['comp']) if e.get('comp') else ''}"
for s in SLUGS:
    r = subprocess.run(["git", "show", f"{REF}:painel/dados/{s}.js"], capture_output=True)
    print(f"== {s}")
    if r.returncode: print("  (não existia em", REF, ")"); continue
    a = ld(r.stdout.decode("utf-8")); b = ld(open(f"data/cache/revisao/RC4/site/{s}.js", encoding="utf-8").read())
    ka = {chave(e): e for e in a["ED"]}; kb = {chave(e): e for e in b["ED"]}
    ea = {str(e["id"]): e for e in a["EDS"]}; eb = {str(e["id"]): e for e in b["EDS"]}
    print(f"  edições {len(ea)} -> {len(eb)}; jogos {sum(e['j'] for e in ea.values())} -> {sum(e['j'] for e in eb.values())}; gols {sum(e['g'] for e in ea.values())} -> {sum(e['g'] for e in eb.values())}")
    for campo in ("campeao", "vice", "terceiro"):
        d = [(k, ka[k].get(campo), kb[k].get(campo)) for k in ka if k in kb and ka[k].get(campo) != kb[k].get(campo)]
        print(f"  {campo} mudou ({len(d)}):")
        for x in d: print(f"     {x[0]}: {x[1]} -> {x[2]}")
    dj = [(i, ea[i]["j"], eb[i]["j"], ea[i]["g"], eb[i]["g"]) for i in ea if i in eb and (ea[i]["j"] != eb[i]["j"] or ea[i]["g"] != eb[i]["g"])]
    print(f"  jogos/gols mudaram ({len(dj)}) (ed: jogos antes->agora, gols antes->agora):")
    for x in dj: print(f"     {x[0]}: {x[1]}->{x[2]}, {x[3]}->{x[4]}")
    print("  edições novas:", sorted(set(eb) - set(ea)))
    print("  edições sumidas:", sorted(set(ea) - set(eb)))
    print("  chaves ED novas:", sorted(set(kb) - set(ka))[:80], "| sumidas:", sorted(set(ka) - set(kb))[:80])
