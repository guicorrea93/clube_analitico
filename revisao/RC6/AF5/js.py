import json, subprocess, sys, os
from pac import RAIZ
def carregar(slug, commit="HEAD"):
    t = subprocess.run(["git","show",f"{commit}:painel/dados/{slug}.js"],cwd=RAIZ,capture_output=True).stdout.decode("utf-8")
    i = t.index("{"); j = t.rindex("}")
    return json.loads(t[i:j+1])
if __name__=="__main__":
    d = carregar(sys.argv[1])
    for k,v in d.items():
        print(k, type(v).__name__, len(v) if hasattr(v,"__len__") else v)
        if isinstance(v,list) and v: print("   ", json.dumps(v[0],ensure_ascii=False)[:400])
        if isinstance(v,dict): print("   ", list(v)[:10])
