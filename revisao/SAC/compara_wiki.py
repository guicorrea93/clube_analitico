"""Compara placares (e datas, quando há) dos jogos do banco com as páginas de edição da Wikipédia em espanhol.
Só confere jogos cuja fonte NÃO é a Wikipédia (es). Uso: python -I revisao/SAC/compara_wiki.py [slug...]"""
import sqlite3, sys, re, json, unicodedata, os
from collections import defaultdict
sys.stdout.reconfigure(encoding="utf-8")
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
CACHE = "data/cache/revisao/SAC/"
MESES = {"enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6, "julio": 7, "agosto": 8, "septiembre": 9,
         "setiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12}
STOP = {"club", "de", "del", "la", "el", "los", "las", "fc", "f", "c", "cf", "sc", "cd", "ca", "ac", "cs", "y", "futbol",
        "football", "sad", "fbc", "s", "a", "d", "the", "sociedad", "asociacion", "corporacion", "deportiva", "deportivo",
        "deportes", "atletico", "sport", "sporting", "social", "cultural", "clube", "municipal", "union", "real", "dep", "atl"}


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def toks(s):
    t = {x for x in norm(s).split() if x not in STOP}
    return t or set(norm(s).split())


def limpa(x):
    x = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?(</ref>|$)", "", x, flags=re.S)
    x = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]", "", x, flags=re.I)
    x = re.sub(r"\{\{[Bb]andera[^{}]*\}\}|\{\{flagicon[^{}]*\}\}|\{\{flagbdr[^{}]*\}\}", "", x)
    x = re.sub(r"\{\{abbr\|([^|{}]*)\|[^{}]*\}\}", r"\1", x)
    x = re.sub(r"\{\{(?:small|nowrap|center|esd)\|?([^{}]*)\}\}", r"\1", x)
    x = re.sub(r"\[\[([^\]|]*)\|([^\]]*)\]\]", r"\1 ## \2", x)
    x = re.sub(r"\[\[([^\]]*)\]\]", r"\1", x)
    x = re.sub(r"\[https?://\S+\s+([^\]]*)\]", r"\1", x)
    x = re.sub(r"https?://\S+", "", x)
    x = re.sub(r"^\s*(?:(?:style|align|bgcolor|rowspan|colspan|width|class)\s*=\s*\"?[^|\"]*\"?\s*)+\|(?!\|)", "", x)
    x = re.sub(r"\{\{[^{}]*\}\}|<[^>]+>|'''?", "", x)
    return re.sub(r"\s+", " ", x).strip(" |")


SC = re.compile(r"^(?!\d{1,2}:\d\d)(\d{1,2})\s*[-–:]\s*(\d{1,2})(?!\d)")


def data_es(txt, anos):
    m = re.search(r"(\d{1,2})\s+de\s+([a-zé]+)(?:\s+de\s+(\d{4}))?", txt.lower())
    if not m or m.group(2) not in MESES:
        m2 = re.search(r"(\d{4})-(\d\d)-(\d\d)", txt)
        return m2.group(0) if m2 else None
    mes = MESES[m.group(2)]
    a0, a1 = anos
    ano = int(m.group(3)) if m.group(3) else (a0 if a1 == a0 or mes >= 7 else a1)
    return f"{ano}-{mes:02d}-{int(m.group(1)):02d}"


def eh_time(x, anos):
    return (re.search(r"[A-Za-zÁ-ú]{3}", x) and not SC.match(x) and not data_es(x, anos)
            and not re.search(r"(?i)estadio|^\d|^(ida|vuelta|global|local|visitante|resultado|fecha|equipo)", x))


def candidatos(t, anos):
    out = []
    for m in re.finditer(r"\{\{\s*[Pp]artidos?\b", t):
        i = m.start()
        nivel, j = 0, i
        while j < len(t):
            if t.startswith("{{", j):
                nivel += 1; j += 2; continue
            if t.startswith("}}", j):
                nivel -= 1; j += 2
                if nivel == 0:
                    break
                continue
            j += 1
        bloco = t[i:j]
        campos = {}
        for mc in re.finditer(r"\|\s*(\w+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^{}]*\}\}|[^|\n])*)", bloco):
            campos[mc.group(1).lower()] = mc.group(2)
        res = limpa(campos.get("resultado", ""))
        ms = SC.match(res)
        if not ms:
            continue
        out.append(("tpl", limpa(campos.get("local", "")), int(ms.group(1)), int(ms.group(2)),
                    limpa(campos.get("visita", "")), data_es(limpa(campos.get("fecha", "")), anos), res))
    # chaves (brackets): RDn-teamX / RDn-scoreX[-1|-2]
    tm, scd = {}, {}
    for mt in re.finditer(r"\|\s*RD(\d+)-team(\d+)\s*=\s*([^\n]*)", t):
        tm[(mt.group(1), int(mt.group(2)))] = limpa(mt.group(3))
    for mq in re.finditer(r"\|\s*RD(\d+)-score(\d+)(-[12])?\s*=\s*([^\n]*)", t):
        v = re.sub(r"<small>.*?</small>|\(.*?\)", "", mq.group(4))
        v = limpa(v)
        mv = re.match(r"^(\d{1,2})", v)
        if mv:
            scd[(mq.group(1), int(mq.group(2)), mq.group(3) or "")] = int(mv.group(1))
    for (rd, k), nm in list(tm.items()):
        if k % 2 == 0 or (rd, k + 1) not in tm:
            continue
        for leg in ("", "-1", "-2"):
            if (rd, k, leg) in scd and (rd, k + 1, leg) in scd:
                out.append(("chave", nm, scd[(rd, k, leg)], scd[(rd, k + 1, leg)], tm[(rd, k + 1)], None, f"chave RD{rd}{leg}"))
    for linha in re.split(r"\n\|-[^\n]*", t):
        cel = [limpa(x) for x in re.split(r"\|\||\n\||\n!|!!", linha)]
        cel = [x for x in cel if x]
        dd = None
        for x in cel:
            d = data_es(x, anos)
            if d and re.search(r"de [a-z]", x.lower()) and len(x) < 40:
                dd = d
        idx = [k for k, x in enumerate(cel) if SC.match(x)]
        if not idx:
            continue
        k0 = idx[0]
        a = next((cel[k] for k in range(k0 - 1, -1, -1) if eh_time(cel[k], anos)), None)
        b = next((cel[k] for k in range(k0 + 1, len(cel)) if eh_time(cel[k], anos)), None)
        if not a or not b:
            continue
        scs = [SC.match(cel[k]) for k in idx]
        if len(idx) >= 3:
            i1, v1 = scs[1], scs[2]
            out.append(("ida", a, int(i1.group(1)), int(i1.group(2)), b, None, cel[idx[1]]))
            out.append(("volta", b, int(v1.group(2)), int(v1.group(1)), a, None, cel[idx[2]]))
        else:
            out.append(("tab", a, int(scs[0].group(1)), int(scs[0].group(2)), b, dd, cel[k0]))
    return out


def tipo_ok(cands, wd):
    return any(cc[0] == "tpl" and cc[5] == wd for cc in cands)


def casa(nome_wiki, aliases):
    tw = toks(nome_wiki)
    best = 0
    for al in aliases:
        ta = toks(al)
        if ta and ta <= tw:
            best = max(best, len(ta) + 1)
        elif tw and tw <= ta:
            best = max(best, len(tw))
    return best


SL = sys.argv[1:] or ["arg-copa", "chi-copa", "col-copa", "ecu-copa", "par-copa", "uru-copa", "ven-copa"]
PAG = {"arg-copa": "Copa Argentina", "chi-copa": "Copa Chile", "col-copa": "Copa Colombia", "ecu-copa": "Copa Ecuador",
       "par-copa": "Copa Paraguay", "uru-copa": "Copa AUF Uruguay", "ven-copa": "Copa Venezuela"}
alias = defaultdict(set)
for cid, n in c.execute("select clube_id, nome from clube"):
    alias[cid].add(n)
for cid, n in c.execute("select clube_id, nome from clube_nome"):
    alias[cid].add(n)
nome = dict(c.execute("select clube_id,nome from clube"))
resumo = []
for s in SL:
    for eid, temp, a0, a1 in c.execute("select edicao_id,temporada,ano_inicio,coalesce(ano_fim,ano_inicio) from edicao join competicao using(competicao_id) where slug=? order by ano_inicio", (s,)).fetchall():
        base = temp.split("/")[0].split("-")[0]
        chaves = [PAG[s] + " " + temp.replace("/", "-")]
        if "/" in temp:
            chaves.append(PAG[s] + " " + base + "-" + str(int(base) + 1)[2:])
        chaves.append(PAG[s] + " " + base)
        arq = next((CACHE + "ed_es_" + ch.replace(" ", "_") + ".json" for ch in chaves
                    if os.path.exists(CACHE + "ed_es_" + ch.replace(" ", "_") + ".json")), None)
        if not arq:
            continue
        try:
            t = json.load(open(arq, encoding="utf-8"))["parse"]["wikitext"]["*"]
        except Exception:
            continue
        cands = candidatos(t, (a0, a1))
        jogos = c.execute("""select p.data,p.mandante_id,p.visitante_id,p.gols_mandante,p.gols_visitante,f.nome from partida p join fase f using(fase_id)
                              where p.edicao_id=? and p.gols_mandante is not null and coalesce(p.fonte,'') not like 'Wikip%' and f.nome not like '%grupo%' and f.tipo='mata_mata'""", (eid,)).fetchall()
        ok = dif = nao = dok = ddif = 0
        for d, m, v, gm, gv, fn in jogos:
            iguais, outros = [], []
            for k, (tp, wa, x, y, wb, wd, raw) in enumerate(cands):
                if casa(wa, alias[m]) and casa(wb, alias[v]):
                    (iguais if (x, y) == (gm, gv) else outros).append((x, y, wd, "=", raw))
                elif casa(wa, alias[v]) and casa(wb, alias[m]):
                    (iguais if (y, x) == (gm, gv) else outros).append((y, x, wd, "inv", raw))
            if not iguais and not outros:
                nao += 1
                continue
            if iguais:
                ok += 1
                x, y, wd, ori, raw = next((q for q in iguais if q[3] == "="), iguais[0])
                if ori == "inv" and not any(q[3] == "=" for q in iguais) and not str(raw).startswith("chave"):
                    print(f"MANDO?\t{s}\t{temp}\t{fn}\t{d}\t{nome[m]} {gm}-{gv} {nome[v]}\twiki com o mando invertido ('{raw}')")
            else:
                dif += 1
                x, y, wd, ori, raw = outros[0]
                print(f"PLACAR\t{s}\t{temp}\t{fn}\t{d}\t{nome[m]} {gm}-{gv} {nome[v]}\twiki: {[(q[0], q[1], q[3]) for q in outros]} '{raw}'")
            if d and wd and (iguais[0] if iguais else outros[0])[4] is not None and tipo_ok(cands, wd):
                if wd == d:
                    dok += 1
                else:
                    ddif += 1
                    print(f"DATA\t{s}\t{temp}\t{fn}\t{nome[m]} {gm}-{gv} {nome[v]}\tbanco {d}\twiki {wd}")
        resumo.append((s, temp, len(jogos), ok, dif, nao, dok, ddif, os.path.basename(arq)))
print("\nRESUMO\tslug\ttemporada\tjogos_nao_wiki\tplacar_ok\tplacar_dif\tsem_par\tdata_ok\tdata_dif\tpagina")
for r in resumo:
    print("RESUMO", *r, sep="\t")
