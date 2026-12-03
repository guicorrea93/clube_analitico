"""CL4: no mesmo país, clubes com nome-núcleo igual em que um só aparece na copa/2ª divisão e o outro só na 1ª
(ou em competições disjuntas), sem cidade conflitante. Só leitura."""
import sys, collections
sys.stdout.reconfigure(encoding="utf-8")
sys.argv = [sys.argv[0]]
exec(open("revisao/CL4/duplicados.py", encoding="utf-8").read().split("n = 0")[0])
for (pais, k), ids in sorted(grupos.items(), key=lambda x: (x[0][0], x[0][1])):
    if len(ids) < 2 or not k or pais == 1:
        continue
    for a in range(len(ids)):
        for b in range(a + 1, len(ids)):
            i, j = ids[a], ids[b]
            ci, cj = (info[i][2] or "").lower(), (info[j][2] or "").lower()
            if ci and cj and ci != cj:
                continue
            si, sj = set(info[i][4]), set(info[j][4])
            if not si or not sj or si & sj:
                continue
            if "(reservas)" in info[i][0] + info[j][0] or "(time B)" in info[i][0] + info[j][0]:
                continue
            print(f"[{pais}] {i} {info[i][0]} ({info[i][2]}) {fx(info[i][4])}  x  {j} {info[j][0]} ({info[j][2]}) {fx(info[j][4])}")
