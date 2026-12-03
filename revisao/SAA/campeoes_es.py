"""Campeão, vice e 3º da tabela "Campeonatos por temporada" / "Historial" da Wikipédia em espanhol x banco (bol-1, ven-1).
Uso: python -I revisao/SAA/campeoes_es.py bol-1|ven-1
Lê data/cache/revisao/SAA/es_primera_bolivia.json ou es_primera_venezuela.json (API parse, wikitext)."""
import json, re, sqlite3, sys, unicodedata



def limpa(cel):
    cel = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", cel, flags=re.S)
    cel = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]", "", cel)
    cel = re.sub(r"\{\{[^{}]*\}\}", "", cel)
    cel = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", cel)
    cel = re.sub(r"\[\[([^\]]*)\]\]", r"\1", cel)
    cel = re.sub(r"\[https?://\S+ ([^\]]*)\]", r"\1", cel)
    cel = re.sub(r"<[^>]+>", " ", cel)
    cel = re.sub(r"^[^|]*?(?:align|style|bgcolor|colspan|rowspan)[^|]*\|", "", cel.strip())
    cel = cel.replace("'''", "").replace("''", "")
    cel = re.sub(r"\(\d+\)", "", cel)
    return re.sub(r"\s+", " ", cel).strip()


def chave(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)


if __name__ == "__main__":
    slug = sys.argv[1]
    arq = {"bol-1": "es_primera_bolivia.json", "ven-1": "es_primera_venezuela.json"}[slug]
    w = json.loads(open("data/cache/revisao/SAA/" + arq, encoding="utf-8").read())["parse"]["wikitext"]["*"]
    ini = w.find("Campeonatos por temporada") if slug == "bol-1" else w.find("== Historial")
    if ini < 0:
        ini = w.find("Historial")
    fim = w.find("== Palmarés", ini)
    tab = w[ini:fim]
    linhas = []
    for bloco in tab.split("\n|-")[1:]:
        cels = [c for c in re.split(r"\n\||\|\|", "\n" + bloco.split("\n", 1)[1] if "\n" in bloco else "") if c.strip()]
        cels = [limpa(c) for c in cels]
        if len(cels) >= 4:
            linhas.append(cels)
    for l in linhas:
        print(" | ".join(l[:6]))
