"""CL4: candidatos a mesmo clube com dois cadastros: mesmo país, nome-núcleo igual (sem acento, sem sigla de UF,
sem FC/EC/SC..., sem 'de <cidade>'), com competições e anos de cada cadastro. Só leitura."""
import sys, re, sqlite3, unicodedata, collections
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
PARAR = set("fc ec sc ac aa ad ce se cr cf cd sd ca club clube football futebol futbol esporte esportivo esporte sport sports sv sk fk ks afc cfc sa sad the de do da dos das del la le el los las y e and of".split())
def base(n):
    s = unicodedata.normalize("NFKD", n).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[-/ ]([a-z]{2})$", " ", s)          # -PR, /BA
    return s
def nucleo(n, cidade):
    s = base(n)
    toks = [t for t in re.split(r"[^a-z0-9]+", s) if t and t not in PARAR]
    if cidade:
        cid = [t for t in re.split(r"[^a-z0-9]+", base(cidade)) if t and t not in PARAR]
        if len(toks) > len(cid) and toks[-len(cid):] == cid:
            toks = toks[:-len(cid)]
    return " ".join(toks)
info = {}
for cid, nome, pais, cidade, reg in c.execute("select clube_id, nome, pais_id, cidade, regiao from clube"):
    info[cid] = [nome, pais, cidade, reg, collections.defaultdict(set)]
for cid, slug, a in c.execute("""select x.cid, k.slug, e.ano_inicio from (select edicao_id, mandante_id cid from partida union select edicao_id, visitante_id from partida
     union select edicao_id, clube_id from classificacao_final) x join edicao e using(edicao_id) join competicao k using(competicao_id)"""):
    info[cid][4][slug].add(a)
grupos = collections.defaultdict(list)
for cid, (nome, pais, cidade, reg, comps) in info.items():
    grupos[(pais, nucleo(nome, cidade))].append(cid)
def fx(comps):
    return "; ".join(f"{s} {min(a)}-{max(a)} ({len(a)})" for s, a in sorted(comps.items())) or "SEM JOGOS"
n = 0
for (pais, k), ids in sorted(grupos.items(), key=lambda x: (x[0][0], x[0][1])):
    if len(ids) < 2 or not k:
        continue
    n += 1
    print(f"[{pais}] '{k}'")
    for i in ids:
        nome, _, cidade, reg, comps = info[i]
        print(f"    {i} {nome} | {cidade} {reg or ''} | {fx(comps)}")
print("grupos:", n)

# --- filtro: mesmo lugar (cidade igual, ou cidade vazia e mesma UF/região) e nunca juntos na mesma edição
print("\n\n===== FILTRADOS (mesmo lugar, nunca na mesma edição) =====")
def lugar(i):
    return (base(info[i][2] or "").strip(), (info[i][3] or "").upper())
nf = 0
for (pais, k), ids in sorted(grupos.items(), key=lambda x: (x[0][0], x[0][1])):
    if len(ids) < 2 or not k:
        continue
    pares = []
    for a in range(len(ids)):
        for b in range(a + 1, len(ids)):
            i, j = ids[a], ids[b]
            (ci, ri), (cj, rj) = lugar(i), lugar(j)
            mesmo = (ci and ci == cj) or ((not ci or not cj) and (ri == rj or not ri or not rj))
            juntos = any(info[i][4][s] & info[j][4].get(s, set()) for s in list(info[i][4]))
            if mesmo and not juntos:
                pares.append((i, j))
    if pares:
        nf += 1
        print(f"[{pais}] '{k}'")
        for i in sorted({x for p in pares for x in p}):
            nome, _, cidade, reg, comps = info[i]
            print(f"    {i} {nome} | {cidade} {reg or ''} | {fx(comps)}")
print("grupos filtrados:", nf)
