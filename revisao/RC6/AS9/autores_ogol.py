"""RC6 (AS9): autores novos da ksa-1 (a7661e6c0, transfermarkt) e da uae-1 (c7c6d4385, transfermarkt e site oficial)
conferidos numa amostra com a ficha do jogo do ogol (fonte independente dos autores): sobrenome e minuto de cada gol.
Baixa no máximo 1 página a cada 2 s para data/cache/revisao/RC6/AS9/ogol/. Só leitura do pacote.
Uso: python -I revisao/RC6/AS9/autores_ogol.py   Saída: revisao/RC6/AS9/autores_ogol.txt
"""
import collections, csv, html, io, json, random, re, subprocess, sys, time, unicodedata, urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
CACHE = RAIZ / "data/cache/revisao/RC6/AS9/ogol"
UA = "clube-analitico-revisao/1.0 (uso pessoal)"
LIGAS = {"ksa-1": ("a7661e6c0", {"transfermarkt": 14}), "uae-1": ("c7c6d4385", {"transfermarkt": 10, "site oficial": 10})}


def ler(slug, rev, a):
    r = subprocess.run(["git", "show", f"{rev}:data/coleta/{slug}/pacote/{a}.csv"], cwd=RAIZ, capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", s)


def baixar(url, oid):
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / f"jogo_{oid}.html"
    if not f.exists():
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        for _ in range(3):
            try:
                f.write_bytes(urllib.request.urlopen(req, timeout=60).read())
                break
            except urllib.error.HTTPError as e:
                if e.code == 429:
                    time.sleep(45)
                else:
                    raise
        time.sleep(2)
    return f.read_text(encoding="utf-8", errors="replace")


def gols_ogol(t):
    """Os autores do cabeçalho da ficha: [(nome, minuto)] entre o placar e o "Int:" (ou a data)."""
    txt = html.unescape(re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S))
    txt = re.sub(r"<[^>]+>", "|", txt)
    txt = re.sub(r"\|[\s|]*", "|", txt)
    m = re.search(r"\|(\d+)-(\d+)\|", txt)
    if not m:
        return None
    resto = txt[m.end():m.end() + 1500]
    resto = re.split(r"\|(?:SEG|TER|QUA|QUI|SEX|SÁB|SAB|DOM)\.?\s", resto)[0]
    resto = re.sub(r"\|Int: \d+-\d+", "", resto)
    partes = [x.strip() for x in resto.split("|") if x.strip()]
    out, nome = [], None
    for x in partes:
        if re.fullmatch(r"\d+(?:\+\d+)?'.*", x):
            if nome:
                for mm in re.findall(r"(\d+)(?:\+\d+)?'", x):
                    out.append((nome, int(mm), x))
        else:
            nome = x
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    o = []
    random.seed(26)
    for slug, (rev, quotas) in LIGAS.items():
        par = {p["id"]: p for p in ler(slug, rev, "partidas")}
        gols = collections.defaultdict(list)
        for g in ler(slug, rev, "gols"):
            gols[g["partida_id"]].append(g)
        urls = {}
        for f in (RAIZ / f"data/coleta/{slug}/ogol").glob("*.json"):
            for j in json.loads(f.read_text(encoding="utf-8")):
                urls[j["id"]] = j["url"]
        ok_total = n_total = 0
        for fonte, n in quotas.items():
            cand = [i for i, gs in gols.items() if gs and all(g["fonte"] == fonte for g in gs)
                    and par[i]["fonte_id"].startswith("ogol:") and par[i]["fonte_id"][5:] in urls and len(gs) >= 2]
            for i in sorted(random.sample(cand, min(n, len(cand)))):
                p = par[i]
                oid = p["fonte_id"][5:]
                g_og = gols_ogol(baixar(urls[oid], oid))
                g_pk = sorted((g["jogador"], int(g["minuto"] or 0) + 0, g["tipo"]) for g in gols[i])
                if g_og is None:
                    o.append(f"?   {slug} {i}: ficha do ogol sem placar"); continue
                # casa cada gol do pacote com um do ogol pelo minuto (±1) e por pedaço do sobrenome
                livres = list(g_og)
                faltam = []
                for nome, mi, tipo in g_pk:
                    pedacos = [norm(w)[:4] for w in nome.replace("-", " ").split() if len(norm(w)) >= 3 and norm(w) not in ("al", "abu", "bin")]
                    hit = next((x for x in livres if abs(x[1] - mi) <= 1 and (tipo == "contra" or any(pc in norm(x[0]) for pc in pedacos))), None)
                    if hit:
                        livres.remove(hit)
                    else:
                        faltam.append(f"{nome} {mi}' {tipo}")
                ok = not faltam and len(g_og) == len(g_pk)
                ok_total += ok
                n_total += 1
                o.append(f"{'OK ' if ok else 'DIF'} {slug} {i} {p['temporada']} {p['mandante']} {p['gols_mandante']}-{p['gols_visitante']} "
                         f"{p['visitante']} ({fonte}, {len(g_pk)} gols; ogol {len(g_og)})"
                         + ("" if ok else f" | sem par no ogol: {faltam} | ogol: {[(a, b) for a, b, _ in g_og]}"))
        o.append(f"== {slug}: {ok_total} de {n_total} jogos com todos os autores iguais ao ogol")
    txt = "\n".join(o)
    (Path(__file__).parent / "autores_ogol.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
