"""BR34 (cópia do BR31, com a marca soma): roda o leitor da coleta NO CÓDIGO DO 518a58421 (extraído com git archive no SCRATCH, com a pasta data ligada à do
projeto, só leitura) e, para as edições pedidas, escreve as tabelas marcadas como classificação final (fase, grupo,
título, linha, nº de linhas, nomes) e a linha do último jogo da página: é o que o importador compara (tb.linha > último
jogo; campeão entre os dois primeiros; >= metade dos clubes; todos os nomes ligados).
Uso: python -B tabelas_marcadas.py <pasta do código extraído> <arquivo de saída .jsonl> <arquivo com uma linha 'uf:ano|ano' por liga>"""
import json, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
COD, SAIDA = sys.argv[1], sys.argv[2]
FILHO = r'''
import sys, json
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[1] + "/../comum")
mod = __import__(sys.argv[2])
for t in sys.argv[3].split("|"):
    try:
        jogos, tabs = mod.ler(t)
    except Exception as e:
        print(json.dumps({"t": t, "erro": repr(e)})); continue
    out = [{"fase": tb.fase, "grupo": tb.grupo, "titulo": tb.titulo, "linha": tb.linha, "n": len(tb.linhas),
            "nomes": [l.get("nome") for l in tb.linhas], "pos": [l.get("pos") for l in tb.linhas], "num": [[l.get(k) for k in ("j", "v", "e", "d", "gp", "gc", "pts")] for l in tb.linhas], "cf": tb.classificacao_final, "soma": getattr(tb, "soma", False)} for tb in tabs]
    print(json.dumps({"t": t, "ultimo_jogo": max((j.linha or 0 for j in jogos), default=0), "njogos": len(jogos), "tabs": out}, ensure_ascii=False))
'''
with open(SAIDA, "w", encoding="utf-8") as o:
    for arg in open(sys.argv[3], encoding="utf-8").read().splitlines():
        if not arg.strip():
            continue
        uf, anos = arg.split(":", 1)
        r = subprocess.run([sys.executable, "-B", "-c", FILHO, f"{COD}/coleta/bra-{uf}-1", f"rsssf_{uf}1", anos],
                           capture_output=True, cwd=f"{COD}/coleta/bra-{uf}-1", env={**__import__("os").environ, "PYTHONIOENCODING": "utf-8"})
        for linha in r.stdout.decode("utf-8", "replace").splitlines():
            try:
                d = json.loads(linha)
            except json.JSONDecodeError:
                continue
            d["uf"] = uf
            o.write(json.dumps(d, ensure_ascii=False) + "\n")
        if r.returncode:
            print(uf, r.stderr.decode("utf-8", "replace")[-500:])
