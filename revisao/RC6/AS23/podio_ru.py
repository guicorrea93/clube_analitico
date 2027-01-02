# -*- coding: utf-8 -*-
"""RC6/AS23: compara o pódio (1º, 2º, 3º) do pacote NO COMMIT com a tabela "Все призёры" da Wikipédia ru (wikitext
guardado em data/cache/revisao/<PREFIXO>/ru_chemp.json). Imprime lado a lado; a comparação de nomes é à mão.
Uso (raiz): python -I revisao/RC6/AS23/podio_ru.py <slug> <commit> <PREFIXO>"""
import csv, io, json, re, subprocess, sys
sys.stdout.reconfigure(encoding="utf-8")
slug, commit, pre = sys.argv[1:4]
t = json.load(open(f"data/cache/revisao/{pre}/ru_chemp.json", encoding="utf-8"))["parse"]["wikitext"]["*"]
i = t.find("призёры"); i = t.find("{|", i)
tab = t[i:t.find("\n|}", i)]
ru = {}
for bloco in tab.split("\n|-")[1:]:
    cel = [c.strip() for c in re.split(r"\n\|", "\n" + bloco.strip()) if c.strip()]
    def lim(c):
        c = re.sub(r"^[^|\[]*\|(?!\|)", "", c) if "[[" not in c.split("|")[0] else c
        c = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", c); c = re.sub(r"\[\[([^\]]*)\]\]", r"\1", c)
        c = re.sub(r"'''|<[^>]+>|\{\{[^}]*\}\}", "", c)
        return c.strip()
    cel = [lim(c) for c in cel]
    m = re.search(r"(\d{4}(?:/\d{2,4})?)", cel[0]) if cel else None
    if m and len(cel) >= 4:
        ru[m.group(1)] = cel[2:5]
r = subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/classificacao_final.csv"], capture_output=True)
cl = list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8"))))
ed = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{commit}:data/coleta/{slug}/pacote/edicoes.csv"],
                                                    capture_output=True).stdout.decode("utf-8"))))
pos = {}
for x in cl:
    if x["posicao"] in ("1", "2", "3"):
        pos.setdefault(x["temporada"], {})[x["posicao"]] = x["clube"]
for e in ed:
    t_ = e["temporada"]
    p = pos.get(t_, {})
    print(f"{t_:8} C {e['campeao'][:24]:24} V {e['vice'][:24]:24} 3º {p.get('3','')[:22]:22} || ru: {' | '.join(ru.get(t_, ['-']))}")
