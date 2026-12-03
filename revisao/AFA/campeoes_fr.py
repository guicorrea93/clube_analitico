"""Campeão e vice do pacote x Wikipédia em francês (listas da página da liga e 1º/2º do artigo da temporada).
- Marrocos: tabela "Palmarès par saison" (campeão e vice);
- Argélia: "Bilan par année du championnat d'Algérie de football" (campeão, vice e 3º);
- Egito e Tunísia: lista de campeões da página da liga; vice = 2º da tabela do artigo da temporada.
Imprime só as edições em que o nome não casa (pelos apelidos em APELIDOS).
Uso: python -I revisao/AFA/campeoes_fr.py"""
import csv, json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
from baixar import wiki, CACHE, RAIZ
from comparar_tabelas_fr import blocos

# nome no pacote -> pedaços que podem aparecer no francês (minúsculas, sem acento)
APELIDOS = {
    "Al-Ahly": ["ahly"], "Zamalek": ["zamalek", "farouk"], "Tersana": ["tersana"], "Ismaily": ["ismaily", "ismaili"],
    "Olympic Club": ["olymp"], "Ghazl El-Mahalla": ["ghazl", "mahall"], "Al-Mokawloon Al-Arab": ["moqaw", "mokaw", "arab contractors", "moqaouloun"],
    "ENPPI": ["enppi"], "Smouha": ["smouha"], "Pyramids": ["pyramid"], "Misr Lel Makkasa": ["makkasa", "maqassa", "misr"],
    "Petrojet": ["petrojet"], "Al-Masry": ["masry"],
    "CA Marocain": ["athletique marocain", "ca casablanca"], "US Marocaine": ["us marocaine", "usm casa", "union sportive marocaine"],
    "Rabat FC": ["rabat"], "Olympique Marocain": ["om rabat", "olympique marocain"], "USD Meknès": ["meknes"],
    "Racing Club Marocain": ["racing"], "US Fès": ["us fes"], "USA Casablanca": ["us athletique", "usa casa", "athletique"],
    "Stade Marocain": ["stade marocain", "cs marocain"], "Racing Casablanca": ["racing"], "ASPTT Casablanca": ["asptt"],
    "SA Marrakech": ["marrakech"], "Wydad Casablanca": ["wydad"], "Kawkab Marrakech": ["kac marrakech", "kawkab"],
    "EJS Casablanca": ["etoile", "ejs"], "KAC Kénitra": ["kenitra"], "FAR Rabat": ["far", "asfar"], "MAS Fès": ["maghreb", "mas "],
    "Raja Casablanca": ["raja c", "raja club", "raja ca"], "RS Settat": ["settat"], "US Sidi Kacem": ["kacem"],
    "FUS Rabat": ["fus", "fath"], "Raja Béni Mellal": ["mellal"], "MC Oujda": ["oujda"], "DH El Jadida": ["jadida", "difaa"],
    "Chabab Mohammédia": ["mohammedia", "chabab"], "RS Berkane": ["berkane"], "OC Khouribga": ["khouribga"],
    "IR Tanger": ["tanger"], "Olympique de Casablanca": ["olympique de casa", "olympique casa", "oc casa"],
    "CODM Meknès": ["meknes", "codm"], "Hassania Agadir": ["agadir", "hassania"], "IZ Khémisset": ["khemisset"],
    "Moghreb Tétouan": ["tetouan"], "USM Alger": ["usm alger", "usma"], "MC Alger": ["mc alger", "mp alger", "mouloudia club d'alger", "gca"],
    "Hamra Annaba": ["hamra"], "NA Hussein Dey": ["hussein dey"], "CR Belouizdad": ["belcourt", "belouizdad"],
    "MSP Batna": ["batna"], "ES Guelma": ["guelma"], "RC Kouba": ["kouba"], "ES Sétif": ["setif", "staifi"],
    "MC Oran": ["mc oran", "mp oran", "mouloudia club oranais", "oran"], "CS Constantine": ["constantine"], "JS Kabylie": ["kabylie", "tizi", "kawkabi"],
    "MO Constantine": ["mo constantine", "constantine"], "GC Mascara": ["mascara"], "USM El Harrach": ["harrach"],
    "ASM Oran": ["asm oran", "asc oran", "oran"], "US Chaouia": ["chaouia"], "JS Bordj Ménaïel": ["bordj"],
    "USM Blida": ["blida"], "ASO Chlef": ["chlef", "asnam"], "JSM Béjaïa": ["jsm bejaia", "bejaia"], "MO Béjaïa": ["mo bejaia", "bejaia"],
    "JS Saoura": ["saoura"], "Racing Club de Tunis": ["racing"], "Sporting Club de Ferryville": ["ferryville"],
    "Stade Gaulois": ["gaulois"], "Sporting Club de Tunis": ["sporting"], "Avant-Garde de Tunis": ["avant"],
    "US Tunisienne": ["union sportive tunisienne", "us tunisienne"], "Italia de Tunis": ["italia"], "Sfax Railways Sports": ["railway"],
    "Savoia de La Goulette": ["savoia"], "CS Gabésien": ["gabes"], "Espérance de Tunis": ["esperance"], "CA Bizertin": ["bizert"],
    "Club Africain": ["africain"], "Étoile du Sahel": ["etoile", "sahel"], "CS Hammam-Lif": ["hammam"], "Stade Tunisien": ["stade tunisien"],
    "CS Sfaxien": ["sfaxien"], "JS Kairouan": ["kairouan"], "Club Tunisien": ["club tunisien"], "US Musulmane Olympique": ["musulmane", "olympique"],
    "Stade Soussien": ["soussien"], "CO Transports": ["transports"], "US Monastir": ["monastir"], "Stade Maritime de Bizerte": ["maritime"],
    "Collège Alaoui": ["alaoui"],
}


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9' ]", " ", s)).strip()


def casa(nosso, fr):
    if not nosso and not fr:
        return True
    if not nosso or not fr:
        return False
    f = norm(fr)
    al = APELIDOS.get(nosso, [norm(nosso)])
    return any(norm(a) in f for a in al) or norm(nosso) in f


def ligacao(cel):
    m = re.search(r"\[\[([^\]|]+)\|?([^\]]*)\]\]", cel)
    if m:
        return (m.group(2) or m.group(1)).strip()
    return re.sub(r"'''?|\{\{[^}]*\}\}|<[^>]+>", "", cel).strip()


def temporada_de(txt):
    m = re.search(r"(\d{4})[-–](\d{2,4})", txt)
    if not m:
        m2 = re.search(r"\b(\d{4})\b", txt)
        return m2.group(1) if m2 else None
    a, b = m.group(1), m.group(2)
    return f"{a}/{b[-2:]}"


def linhas_tabela(w, ini, fim=None):
    trecho = w[ini:fim]
    out = []
    for bloco in trecho.split("\n|-"):
        cels = [c.strip() for c in re.split(r"\n\||\|\|", bloco) if c.strip()]
        out.append(cels)
    return out


def pacote(slug):
    return {e["temporada"]: e for e in csv.DictReader(open(os.path.join(RAIZ, "data", "coleta", slug, "pacote", "edicoes.csv"), encoding="utf-8"))}


def lista_mar():
    w = wiki("fr", "Championnat du Maroc de football")
    i = w.find("== Palmarès par saison ==")
    j = w.find("== Statistiques ==")
    res = {}
    for cels in linhas_tabela(w, i, j):
        if len(cels) >= 3 and re.search(r"\d{4}-\d{4}", cels[0]):
            t = temporada_de(ligacao(cels[0].split("|", 1)[-1] if cels[0].startswith("align") else cels[0]))
            res[t] = (ligacao(cels[1]), ligacao(cels[2]))
    return res


def lista_alg():
    w = wiki("fr", "Bilan par année du championnat d'Algérie de football")
    res = {}
    for cels in linhas_tabela(w, w.find("{|")):
        if len(cels) >= 4 and re.search(r"\d{4}-\d{4}", cels[0]):
            res[temporada_de(cels[0])] = (ligacao(cels[1]), ligacao(cels[3]))
    return res


def lista_simples(titulo, padrao_sec):
    w = wiki("fr", titulo)
    res = {}
    for m in re.finditer(r"\[\[Championnat d[^|\]]+ (\d{4})-(\d{4})\|[^\]]*\]\][^\n]*\n?\s*\|\|?\s*([^\n]+)", w):
        t = f"{m.group(1)}/{m.group(2)[-2:]}"
        cel = m.group(3)
        if "colspan" in cel or "non disput" in cel or "arrêt" in cel:
            res.setdefault(t, ("", None))
        else:
            res.setdefault(t, (ligacao(cel.split("||")[0]), None))
    return res


def vice_fr(slug):
    fr = json.load(open(os.path.join(CACHE, f"fr_{slug}.json"), encoding="utf-8"))
    out = {}
    for t, d in fr.items():
        bl = blocos(d["texto"])
        if bl:
            b = bl[0]
            out[t] = [r[1] for r in sorted(b, key=lambda r: r[0] or 99)[:2]]
    return out


def main():
    fontes = {
        "mar-1": lista_mar(),
        "alg-1": lista_alg(),
        "egy-1": lista_simples("Championnat d'Égypte de football", ""),
        "tun-1": lista_simples("Championnat de Tunisie de football", ""),
    }
    for slug, lst in fontes.items():
        pk = pacote(slug)
        vf = vice_fr(slug)
        n = dif = 0
        print("=" * 10, slug, "lista fr com", len(lst), "temporadas")
        for t, e in pk.items():
            c, v = lst.get(t, (None, None))
            tab = vf.get(t, [None, None])
            msgs = []
            if c is not None:
                n += 1
                if not casa(e["campeao"], c):
                    msgs.append(f"campeão pacote {e['campeao']!r} x lista fr {c!r}")
            if v is not None and e["vice"] and not casa(e["vice"], v):
                msgs.append(f"vice pacote {e['vice']!r} x lista fr {v!r}")
            if tab[0] and e["campeao"] and not casa(e["campeao"], tab[0]):
                msgs.append(f"1º do artigo fr {tab[0]!r} (campeão pacote {e['campeao']!r})")
            if len(tab) > 1 and tab[1] and e["vice"] and not casa(e["vice"], tab[1]):
                msgs.append(f"2º do artigo fr {tab[1]!r} (vice pacote {e['vice']!r})")
            if c is None and t not in vf:
                msgs.append("sem lista nem artigo fr")
            if msgs:
                dif += 1
                print(f"{t}: " + " | ".join(msgs))
        print(f"-- {slug}: {n} campeões na lista fr; {dif} edições com algum aviso")


if __name__ == "__main__":
    main()
