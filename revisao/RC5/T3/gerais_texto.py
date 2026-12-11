"""RC5/T3: procura no texto das telas gerais (SCRATCH/RC5/T3/gerais_<largura>.jsonl) sinais de tela quebrada:
undefined, null, NaN, Infinity, [object, 'Grupo Grupo', tela vazia, nomes com lixo (?, �, dígitos soltos, colchetes).
Uso: python -I revisao/RC5/T3/gerais_texto.py 1400"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
SCR = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5\T3"
larg = sys.argv[1]
RUIM = re.compile(r"\bundefined\b|\bnull\b|\bNaN\b|Infinity|\[object|Grupo Grupo|�|\uFFFD|\?\?")
for l in open(f"{SCR}\\gerais_{larg}.jsonl", encoding="utf-8"):
    r = json.loads(l); t = r["texto"]
    achados = sorted(set(m.group(0) for m in RUIM.finditer(t)))
    linhas = [x for x in t.split("\n") if RUIM.search(x)][:4]
    lixo = [x for x in t.split("\n") if re.search(r"[\[\]{}<>]|\(\s*\)|^\s*[,;.]\s|\s{3,}\S", x)][:4]
    vazio = len(t) < 400
    if achados or lixo or vazio or r["erros_js"]:
        print(r["alvo"], "| tamanho", len(t), "| erros_js", r["erros_js"], "| achados", achados, "| linhas", linhas, "| lixo", lixo)
print("ok")
