"""Campeão e vice: 'Historial de temporadas' da Wikipédia es (Primera División de México), uma linha por torneio."""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
t = json.load(open("data/cache/revisao/CCA/es_ligamx.json", encoding="utf-8"))["parse"]["wikitext"]["*"]
sec = t[t.find("== Historial de temporadas =="):t.find("== Palmarés ==")]
def limpa(x):
    x = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", x, flags=re.S)
    x = re.sub(r"\[\[([^\]|]*\|)?([^\]]*)\]\]", r"\2", x)
    x = re.sub(r"'''?|<[^>]+>|\{\{[^}]*\}\}", "", x)
    return re.sub(r"\s+", " ", x).strip(" |")
for row in re.split(r"\n\|-[^\n]*", sec):
    row = row.strip()
    if not row.startswith("|") or row.startswith("|}"): continue
    flat = row.replace("\n|", "||").lstrip("|")
    cel = [limpa(c) for c in flat.split("||")]
    if not re.search(r"\d{4}", cel[0]): continue
    print(" ¦ ".join(cel[:4]))
