"""Lista os modelos {{Partido}} das páginas da Wikipédia em espanhol baixadas (data/cache/revisao/<PREFIXO>/wiki/es_*.json):
fecha, local, resultado, visita, estadio, ciudad, penales. Uso: python -I revisao/ARGSC/partidos_wiki.py <PREFIXO> [filtro]"""
import json, re, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
sys.stdout.reconfigure(encoding="utf-8")
def limpa(s):
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{(?:bandera|bandera2|banderaS)\|[^}]*\}\}", "", s, flags=re.I)
    s = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"'''?|<br\s*/?>|<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", s).strip()
def partidos(t):
    for m in re.finditer(r"\{\{\s*Partido\b", t, re.I):
        i, n = m.end(), 1
        while n and i < len(t):
            if t.startswith("{{", i): n += 1; i += 2
            elif t.startswith("}}", i): n -= 1; i += 2
            else: i += 1
        corpo = t[m.end():i - 2]
        campos = {}
        for c in re.split(r"\n\s*\|", "\n" + corpo):
            if "=" in c:
                k, v = c.split("=", 1); campos[k.strip().lower()] = v.strip()
        yield campos
if __name__ == "__main__":
    pref = sys.argv[1]; filtro = sys.argv[2] if len(sys.argv) > 2 else ""
    for f in sorted((RAIZ / "data/cache/revisao" / pref / "wiki").glob("es_*.json")):
        if filtro not in f.name: continue
        d = json.loads(f.read_text(encoding="utf-8"))
        if "parse" not in d: continue
        t = d["parse"]["wikitext"]
        for c in partidos(t):
            print(f.stem[3:60], "|", limpa(c.get("fecha", "")), "|", limpa(c.get("local", "")), limpa(c.get("resultado", "")),
                  limpa(c.get("visita", "")), "| pen:", limpa(c.get("penaltis", c.get("penales", ""))), "|", limpa(c.get("estadio", "")),
                  "/", limpa(c.get("ciudad", "")), "|", limpa(c.get("asistencia", c.get("espectadores", "")))[:20])
