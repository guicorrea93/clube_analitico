"""tch-1: campeão e 2º da Wikipédia tcheca (Fotbalová liga Československa, 'Historie vítězů') x banco."""
import re, sqlite3
w = open("revisao/EUC/cs_tch_liga.txt", encoding="utf-8").read()
i = w.find("=== Československá liga (1925–1993)"); j = w.find("==== Vysvětlivky")
bloco = w[i:j]
linhas = []
for row in bloco.split("|-")[1:]:
    cells = [c.strip() for c in row.strip().split("\n") if c.strip().startswith("|") and not c.strip().startswith("|-")]
    links = [re.findall(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", c) for c in cells]
    if len(cells) >= 4 and links[0]:
        ano = re.search(r"\|(\d{4})\]\]", cells[0]).group(1)
        linhas.append((ano, links[2][0][0], links[3][0][0] if links[3] else cells[3]))
MAP = {"SK Slavia Praha": "Slavia Praga", "AC Sparta Praha": "Sparta Praga", "FK Viktoria Žižkov": "Viktoria Žižkov",
       "SK Plzeň": "SK Plzeň", "1. SK Prostějov": "SK Prostějov", "ŠK Slovan Bratislava": "Slovan Bratislava",
       "FK Dukla Praha": "Dukla Praga", "FC Baník Ostrava": "Baník Ostrava", "ŠKP Inter Dúbravka Bratislava": "Inter Bratislava",
       "FC Hradec Králové": "Hradec Králové", "FC Nitra": "Nitra", "TTS Trenčín": "TTS Trenčín", "1. FC Tatran Prešov": "Tatran Prešov",
       "FC Spartak Trnava": "Spartak Trnava", "FC VSS Košice": "VSS Košice", "FC Zbrojovka Brno": "Zbrojovka Brno",
       "Bohemians Praha 1905": "Bohemians 1905", "FC Vítkovice": "Vítkovice", "MFK Vítkovice": "Vítkovice"}
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
eds = c.execute("""select e.temporada, e.ano_fim, e.campeao_id, e.vice_id, e.oficial from edicao e join competicao co using(competicao_id)
  where co.slug='tch-1' order by e.ano_inicio, e.temporada""").fetchall()
banco = {}
for t, af, ca, vi, of in eds:
    if of == "não" or of == "0": continue
    banco.setdefault(str(af), []).append((t, nome.get(ca), nome.get(vi)))
ok = dif = 0
for ano, ca, vi in linhas:
    b = banco.get(ano)
    cam, vic = MAP.get(ca, ca), MAP.get(vi, vi)
    if not b: print("SEM NO BANCO", ano, cam, vic); continue
    t, bc, bv = b[0]
    st = "ok" if (bc, bv) == (cam, vic) else "DIF"
    ok += st == "ok"; dif += st != "ok"
    if st != "ok": print(st, ano, t, "cs:", cam, "/", vic, "| banco:", bc, "/", bv)
print("linhas cs", len(linhas), "ok", ok, "dif", dif)
