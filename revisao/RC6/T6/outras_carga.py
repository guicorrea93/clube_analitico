"""RC6/T6: as competições do site que NÃO estão nas 31 recargas de 4f43dbc1: o banco de agora ainda é o pacote da mesma
versão que o T5 achou (revisao/RC6/brutos/tabela_carga_T5.csv) ou, na Oceania, o pacote do último commit antes de
e733b0dc? Roda revisao/RC6/T6/pacote_banco_painel.py (PAINEL_REV=4f43dbc1) com o pacote dessa versão (git archive para o
SCRATCH, apagado depois de cada uma). Só leitura. Saída: revisao/RC6/T6/outras_carga.txt"""
import csv, io, os, re, shutil, subprocess, sys, tarfile
sys.stdout.reconfigure(encoding="utf-8")
S = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC6/T6"
REC = set("crc-1 cuw-1 gua-1 guy-1 hai-1 hon-1 jam-1 mex-1 pan-1 pur-1 slv-1 sur-1 tri-1 usa-1 cub-1 lca-1 atg-1 vin-1 arg-1 arg-2 chi-1 col-1 per-1 ven-1 chi-copa par-copa col-copa ecu-copa ven-copa arg-3 per-2".split())
idx = open(os.path.join(S, "idx.html"), encoding="utf-8").read()
site = sorted(set(re.findall(r'"s":\s*"([a-z0-9-]+)"', idx)))
t5 = {r["competicao"]: r for r in csv.DictReader(open("revisao/RC6/brutos/tabela_carga_T5.csv", encoding="utf-8"))}
out = open("revisao/RC6/T6/outras_carga.txt", "w", encoding="utf-8")
alvo = [s for s in site if s not in REC] + [a for a in sys.argv[1:]]
for s in alvo:
    if not os.path.isdir(f"data/coleta/{s}/pacote"): out.write(f"{s}\tsem pacote (Séries A/B do banco antigo)\n"); continue
    nota = t5.get(s, {}).get("nota", "")
    m = re.search(r"banco = pacote (?:de|do último commit \()\s*([0-9a-f]{7,})", nota)
    h = m.group(1) if m else subprocess.run(["git", "log", "-1", "--format=%h", "e733b0dc", "--", f"data/coleta/{s}/pacote"], capture_output=True, text=True).stdout.strip()
    raiz = os.path.join(S, "v", s)
    os.makedirs(raiz, exist_ok=True)
    tar = subprocess.run(["git", "archive", h, f"data/coleta/{s}/pacote"], capture_output=True).stdout
    tarfile.open(fileobj=io.BytesIO(tar)).extractall(raiz)
    env = dict(os.environ, PACOTES=os.path.join(raiz, "data", "coleta"), DET="detalhe_outras", SAIDA="_tmp_outras.csv")
    r = subprocess.run([sys.executable, "revisao/RC6/T6/pacote_banco_painel.py", s], capture_output=True, env=env).stdout.decode("utf-8", "replace")
    mm = re.search(rf"^{re.escape(s)}: (\d+) diferenças (.*)$", r, re.M)
    linha = f"{s}\tversão {h} ({'T5' if m else 'último commit antes de e733b0dc'})\t" + (f"{mm.group(1)} diferenças {mm.group(2)}" if mm else "ERRO " + r[-200:].replace("\n", " "))
    out.write(linha + "\n"); out.flush(); print(linha)
    shutil.rmtree(raiz, ignore_errors=True)
