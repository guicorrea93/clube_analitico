"""RC5/CC1 - rebaixados (situacao) antes (fd10782e) x agora, por clube, nas 4 ligas. Só leitura."""
import csv, io, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
for slug in sys.argv[1:] or ["mex-1", "usa-1", "can-1", "cuw-1"]:
    f = f"data/coleta/{slug}/pacote/classificacao_final.csv"
    a = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"fd10782e:{f}"], capture_output=True).stdout.decode("utf-8"))))
    d = list(csv.DictReader(open(f, encoding="utf-8")))
    ra = {(r["temporada"], r["clube"]) for r in a if r["situacao"] == "rebaixado"}
    rd = {(r["temporada"], r["clube"]) for r in d if r["situacao"] == "rebaixado"}
    print(f"== {slug}: antes {len(ra)}, agora {len(rd)}")
    for x in sorted(ra - rd): print("   saiu ", x)
    for x in sorted(rd - ra): print("   entrou", x)
