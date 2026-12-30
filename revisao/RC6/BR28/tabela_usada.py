"""BR28: qual tabela da página o leitor do 8e11eb4a8 marca como classificação final (RC5-490), edição a edição.
Roda o leitor da própria coleta, NO CÓDIGO DO COMMIT (extraído com git archive numa pasta do SCRATCH, com a pasta data
ligada à do projeto, só leitura), e escreve, para cada edição com a fonte nova, as tabelas marcadas (fase, grupo, título,
linha da página, nº de linhas), as 4 linhas de texto acima da escolhida (a última com >= metade dos clubes) e quantas
linhas de jogo há depois dela na página.
Uso: python -B revisao/RC6/BR28/tabela_usada.py <pasta do código extraído>   (saída: tabela_usada.txt)"""
import csv, io, json, re, subprocess, sys, html, pathlib
from collections import defaultdict
COD = sys.argv[1]
UFS = "ac al am ap ba ce df es go ma mg ms mt pa pb pe pi pr rj rn ro rr rs sc se sp to".split()
FONTE = "RSSSF (classificação final publicada, do 3º para baixo)"
PROJ = pathlib.Path(r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico")

FILHO = r'''
import sys, json
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[1] + "/../comum")
mod = __import__(sys.argv[2])
for t in sys.argv[3].split(","):
    try:
        jogos, tabs = mod.ler(t)
    except Exception as e:
        print(json.dumps({"t": t, "erro": repr(e)})); continue
    out = [{"fase": tb.fase, "grupo": tb.grupo, "titulo": tb.titulo, "linha": tb.linha, "n": len(tb.linhas),
            "nomes": [l.get("nome") for l in tb.linhas], "cf": tb.classificacao_final} for tb in tabs]
    print(json.dumps({"t": t, "tabs": out}, ensure_ascii=False))
'''


def show(rev, c):
    r = subprocess.run(["git", "show", f"{rev}:{c}"], capture_output=True, cwd=PROJ)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8")))) if r.returncode == 0 else []


def texto(p):
    b = p.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("cp1252", "replace")
    return t


JOGO = re.compile(r"\S\s+\d{1,2}\s*[-x]\s*\d{1,2}\s+\S")
res = open(PROJ / "revisao/RC6/BR28/tabela_usada.txt", "w", encoding="utf-8")
for uf in UFS:
    s = f"bra-{uf}-1"
    cf = defaultdict(list)
    for l in show("8e11eb4a8", f"data/coleta/{s}/pacote/classificacao_final.csv"):
        cf[l["temporada"]].append(l)
    alvo = [t for t, ls in cf.items() if ls[0]["fonte"] == FONTE]
    if not alvo:
        continue
    r = subprocess.run([sys.executable, "-B", "-c", FILHO, f"{COD}/coleta/{s}", f"rsssf_{uf}1", ",".join(alvo)],
                       capture_output=True, cwd=f"{COD}/coleta/{s}")
    for linha in r.stdout.decode("utf-8", "replace").splitlines():
        try:
            d = json.loads(linha)
        except json.JSONDecodeError:
            continue
        t = d["t"]
        ls = sorted(cf[t], key=lambda l: int(l["posicao"]))
        n = len(ls)
        if "erro" in d:
            res.write(f"{uf.upper()} {t}: ERRO {d['erro']}\n"); continue
        marc = [tb for tb in d["tabs"] if tb["cf"]]
        boas = [tb for tb in marc if tb["n"] >= 0.5 * n]
        esc = boas[-1] if boas else None
        top = [l["clube"] for l in ls if l["situacao"] in ("campeao", "vice")]
        resto = [l["clube"] for l in ls if l["clube"] not in top]
        res.write(f"== {uf.upper()} {t} ({n} clubes) marcadas: {[(tb['fase'], tb['grupo'], tb['titulo'][:30], tb['linha'], tb['n']) for tb in marc]}\n")
        if esc:
            # contexto na página (a linha do leitor é a da página depois de tirar as tags? mostra pelo nome do 1º clube)
            res.write(f"   escolhida: fase={esc['fase']!r} grupo={esc['grupo']!r} titulo={esc['titulo'][:60]!r} linha={esc['linha']} n={esc['n']}: {esc['nomes']}\n")
        res.write(f"   pacote do 3º para baixo: {resto}\n")
res.close()
