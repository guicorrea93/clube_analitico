"""RC6/T5 (24/12/2026): para cada competição com diferença pacote(HEAD) x banco, procura a versão do pacote que o banco
tem: a da pasta de trabalho (sem commit) e as dos commits do pacote, do mais novo ao mais velho (até N). Para cada versão,
roda pacote_banco_painel.py só nas tabelas e conta as diferenças banco_* e painel_*. Só leitura (git archive para o SCRATCH).
Uso: python revisao/RC6/T5/achar_versao.py N slug ..."""
import os, subprocess, sys, shutil, tarfile, io, re
sys.stdout.reconfigure(encoding="utf-8")
S = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC6/T5"
N = int(sys.argv[1])
def roda(slug, raiz):
    env = dict(os.environ, PACOTES=raiz, DET="detalhe_v", SAIDA="_tmp_resumo.csv")
    out = subprocess.run([sys.executable, "revisao/RC6/T5/pacote_banco_painel.py", slug], capture_output=True, env=env).stdout.decode("utf-8", "replace")
    m = re.search(rf"^{re.escape(slug)}: (\d+) diferenças (.*)$", out, re.M)
    return (int(m.group(1)), m.group(2)) if m else (None, out[-300:])
for slug in sys.argv[2:]:
    linhas = []
    # 1) pasta de trabalho
    n, d = roda(slug, os.path.abspath("data/coleta"))
    linhas.append(("trabalho", "", n, d))
    if n != 0:
        cs = subprocess.run(["git", "log", f"-{N}", "--format=%h %ci", "e733b0dc", "--", f"data/coleta/{slug}/pacote"], capture_output=True, text=True).stdout.split("\n")
        for c in list(filter(None, cs))[1:]:
            h = c.split()[0]
            raiz = os.path.join(S, "versoes", h, "data", "coleta")
            if not os.path.exists(os.path.join(raiz, slug)):
                os.makedirs(os.path.join(S, "versoes", h), exist_ok=True)
                tar = subprocess.run(["git", "archive", h, f"data/coleta/{slug}/pacote"], capture_output=True).stdout
                tarfile.open(fileobj=io.BytesIO(tar)).extractall(os.path.join(S, "versoes", h))
            n2, d2 = roda(slug, raiz)
            linhas.append((h, c[len(h) + 1:len(h) + 20], n2, d2))
            shutil.rmtree(os.path.join(S, "versoes", h), ignore_errors=True)   # disco quase cheio
            if n2 == 0:
                break
    for l in linhas:
        print(f"{slug}\t{l[0]}\t{l[1]}\t{l[2]}\t{l[3][:250]}", flush=True)
