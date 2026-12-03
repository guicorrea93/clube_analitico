"""Roda comparar_tm para várias temporadas e salva a saída completa em SCRATCH/ASI/tm_<slug>.txt.
Uso: python -I revisao/ASI/tm_lote.py <slug> <url_base_sem_saison> <ano_ini> <ano_fim> <calendario: europeu|ano>"""
import subprocess, sys, os
slug, base, a0, a1, cal = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
out = os.environ.get("SAIDA", f"tm_{slug}.txt")
with open(out, "w", encoding="utf-8") as f:
    for a in range(a0, a1 + 1):
        temp = f"{a}/{str(a+1)[2:]}" if cal == "europeu" else str(a + 1)
        r = subprocess.run([sys.executable, "-I", "revisao/ASI/comparar_tm.py", slug, temp, f"{base}/saison_id/{a}"], capture_output=True, text=True, encoding="utf-8")
        f.write(r.stdout + r.stderr); f.flush()
        print(r.stdout.splitlines()[0] if r.stdout else r.stderr[:200], flush=True)
