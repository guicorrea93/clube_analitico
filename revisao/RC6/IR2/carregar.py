"""IR2: carrega o inventário de dois commits (competicoes.csv e ordem) e compara a CONMEBOL."""
import csv, io, subprocess, sys
REPO = r"C:\Users\guilhermecorrea\Downloads\Gui\GitHub\clube_analitico"
CONMEBOL = {"ARG","BOL","BRA","CHI","COL","ECU","PAR","PER","URU","VEN","CONMEBOL"}

def ler(commit, arq):
    txt = subprocess.run(["git","-C",REPO,"show",f"{commit}:docs/inventario/{arq}"],capture_output=True).stdout.decode("utf-8")
    return list(csv.DictReader(io.StringIO(txt), delimiter=";"))

def comp(commit):
    return {r["id"]: r for r in ler(commit, "competicoes.csv")}

def ordem(commit):
    return {r["id"]: r for r in ler(commit, "ordem-de-importancia.csv")}
