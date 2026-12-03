"""Folha de contato dos escudos (mapa ESCUDOS do painel/index.html) dos clubes de egy-1, mar-1, alg-1, tun-1.
Também lista os clubes sem escudo e os arquivos usados por mais de um clube.
Saída: SCRATCH/AFA/escudos_<slug>.png e revisao/AFA/saida/escudos.txt
Uso: python -I revisao/AFA/folha_escudos.py"""
import csv, json, os, re, sys
from collections import defaultdict
from PIL import Image, ImageDraw, ImageFont
sys.stdout.reconfigure(encoding="utf-8")
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
SCR = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/AFA"
t = open(os.path.join(RAIZ, "painel", "index.html"), encoding="utf-8").read()
m = re.search(r"const ESCUDOS = (\{.*?\});", t, re.S)
ESC = json.loads(m.group(1))
por_arq = defaultdict(list)
for k, v in ESC.items():
    por_arq[v].append(k)
linhas = []
try:
    fonte = ImageFont.truetype("arial.ttf", 11)
except Exception:
    fonte = ImageFont.load_default()
for slug in ["egy-1", "mar-1", "alg-1", "tun-1"]:
    cl = [r["clube"] for r in csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", "clubes.csv"), encoding="utf-8"))]
    sem = [c for c in cl if c not in ESC]
    dup = [(c, ESC[c], [x for x in por_arq[ESC[c]] if x != c]) for c in cl if c in ESC and len(por_arq[ESC[c]]) > 1]
    linhas.append(f"{slug}: {len(cl)} clubes, {len(cl) - len(sem)} com escudo, {len(sem)} sem: {sem}")
    for d in dup:
        linhas.append(f"   arquivo compartilhado: {d}")
    com = [c for c in cl if c in ESC]
    col, tam = 10, 110
    img = Image.new("RGB", (col * tam, ((len(com) + col - 1) // col) * (tam + 10)), "white")
    dr = ImageDraw.Draw(img)
    for i, c in enumerate(com):
        x, y = (i % col) * tam, (i // col) * (tam + 10)
        try:
            e = Image.open(os.path.join(RAIZ, "painel", ESC[c])).convert("RGBA")
            e.thumbnail((80, 80))
            img.paste(e, (x + 15, y + 5), e)
        except Exception as ex:
            dr.text((x + 5, y + 30), "ERRO", fill="red", font=fonte)
        dr.text((x + 3, y + 90), c[:18], fill="black", font=fonte)
    img.save(os.path.join(SCR, f"escudos_{slug}.png"))
open(os.path.join(AQUI, "saida", "escudos.txt"), "w", encoding="utf-8").write("\n".join(linhas) + "\n")
print("\n".join(linhas))
