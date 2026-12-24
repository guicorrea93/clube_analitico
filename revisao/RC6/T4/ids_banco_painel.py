"""RC6 grupo T4 (24/12/2026): os ids da Oceania 'corrigido' + 'banco/site: falta recarga' estão certos no banco e no painel?
Só leitura (banco em modo ro; painel/dados/<slug>.js = site, conferido por site_hash.py).
Uso: python revisao/RC6/T4/ids_banco_painel.py > SCRATCH/RC6/T4/ids_saida.txt
"""
import json
import sqlite3
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[3]
db = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)
_P = {}


def P(slug):
    if slug not in _P:
        f = RAIZ / "painel" / "dados" / f"{slug}.js"
        if not f.exists():
            _P[slug] = None
        else:
            s = f.read_text(encoding="utf-8")
            _P[slug] = json.loads(s[s.index("=") + 1:].strip().rstrip(";"))
    return _P[slug]


def ed(slug, t):
    return db.execute("""SELECT e.temporada, e.ano_inicio, e.ano_fim, c1.nome, c2.nome, c3.nome, e.formato, e.pontos_vitoria, e.observacao, e.num_clubes
                         FROM edicao e JOIN competicao k USING (competicao_id) LEFT JOIN clube c1 ON c1.clube_id = e.campeao_id
                         LEFT JOIN clube c2 ON c2.clube_id = e.vice_id LEFT JOIN clube c3 ON c3.clube_id = e.co_campeao_id
                         WHERE k.slug = ? AND e.temporada = ?""", (slug, t)).fetchone()


def eds(slug):
    return [r[0] for r in db.execute("SELECT e.temporada FROM edicao e JOIN competicao k USING (competicao_id) WHERE k.slug = ? ORDER BY ano_inicio, temporada", (slug,))]


def jogos(slug, t, m=None, v=None, fase=None):
    q = """SELECT p.data, f.nome, p.grupo, cm.nome, cv.nome, p.gols_mandante, p.gols_visitante, p.penaltis_mandante, p.penaltis_visitante,
                  p.resultado_especial, p.observacao, p.gols_texto, p.estadio, p.cidade, p.fonte, p.rodada
           FROM partida p JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id) LEFT JOIN fase f USING (fase_id)
           JOIN clube cm ON cm.clube_id = p.mandante_id JOIN clube cv ON cv.clube_id = p.visitante_id WHERE k.slug = ? AND e.temporada = ?"""
    rs = db.execute(q, (slug, t)).fetchall()
    return [r for r in rs if (m is None or m in (r[3], r[4])) and (v is None or v in (r[3], r[4])) and (fase is None or r[1] == fase)]


def cf(slug, t):
    return db.execute("""SELECT x.posicao, c.nome, x.jogos, x.vitorias, x.empates, x.derrotas, x.gols_pro, x.gols_contra, x.pontos, x.situacao, x.observacao
                         FROM classificacao_final x JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id) JOIN clube c USING (clube_id)
                         WHERE k.slug = ? AND e.temporada = ? ORDER BY x.posicao""", (slug, t)).fetchall()


def pe(slug, t):
    """painel: (ED, EDS) da edição."""
    p = P(slug)
    if p is None:
        return None, None
    for i, e in enumerate(p["EDS"]):
        if e["id"] == t:
            return p["ED"][i], e
    return None, None


def pj(slug, t, a, b=None):
    """painel: jogos com placar e sem placar da edição em que a (e b) jogam."""
    _, e = pe(slug, t)
    if e is None:
        return "painel: edição ausente"
    nt = [x[0] for x in e["tab"]]
    gr = e.get("grupos") or []
    out = []
    for g in e["jogos"]:
        m, v = nt[g[1]], nt[g[2]]
        if a in (m, v) and (b is None or b in (m, v)):
            out.append((gr[g[0]] if g[0] < len(gr) else g[0], m, v, g[3], g[4]) + tuple(g[6:]))
    for g in e.get("xj", []):
        if a in (g[1], g[2]) and (b is None or b in (g[1], g[2])):
            out.append(("xj", g[1], g[2], g[3], g[4]))
    for g in e.get("sp", []):
        if a in (g[1], g[2]) and (b is None or b in (g[1], g[2])):
            out.append(("sp", gr[g[0]] if isinstance(g[0], int) and g[0] < len(gr) else g[0], g[1], g[2], g[3], (g[4] or "")[:90]))
    return out


def clube(nome):
    return db.execute("SELECT c.nome, p.codigo, c.regiao, c.cidade FROM clube c LEFT JOIN pais p USING (pais_id) WHERE c.nome = ?", (nome,)).fetchall()


def nomes(nome):
    return db.execute("SELECT n.nome, n.fonte, n.ano_inicio, n.ano_fim, n.pacote FROM clube_nome n JOIN clube c USING (clube_id) WHERE c.nome = ?", (nome,)).fetchall()


def esp(slug, codigos):
    return db.execute(f"""SELECT p.resultado_especial, count(*) FROM partida p JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id)
                          WHERE k.slug = ? AND p.resultado_especial IN ({','.join('?' * len(codigos))}) GROUP BY 1""", (slug, *codigos)).fetchall()


def na_comp(slug, nome):
    return db.execute("""SELECT count(*) FROM partida p JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id)
                         JOIN clube cm ON cm.clube_id = p.mandante_id JOIN clube cv ON cv.clube_id = p.visitante_id
                         WHERE k.slug = ? AND (cm.nome = ? OR cv.nome = ?)""", (slug, nome, nome)).fetchone()[0]


def show(i, *xs):
    print(f"## {i}")
    for x in xs:
        if isinstance(x, list) and len(x) > 8:
            print("   ", x[:8], f"... ({len(x)})")
        else:
            print("   ", x)


def sem_cf(slug, ts):
    return {t: len(cf(slug, t)) for t in ts}


show("NCL1-001", jogos("ncl-1", "1998", fase="Final"), jogos("ncl-1", "1998", fase="Semifinal"), cf("ncl-1", "1998")[:4], pj("ncl-1", "1998", "AS Poum", "JS Traput"))
show("NCL1-002", jogos("ncl-1", "2001", "JS Baco", "ACB Poya"), pj("ncl-1", "2001", "JS Baco", "ACB Poya"))
show("FIJ1-001", len(jogos("fij-1", "2004")), [r[:7] for r in jogos("fij-1", "2004", "Tavua", "Lautoka")], [r[:7] for r in jogos("fij-1", "2004", "Nadroga", "Nadi")])
show("FIJ1-002", [r[:7] + (r[10],) for r in jogos("fij-1", "2005", "Tavua", "Navua")])
show("PNG1-001", [r[:10] for r in jogos("png-1", "2014", "Lae City", "Admiralty Island")], [r[:9] for r in cf("png-1", "2014") if r[1] in ("Lae City", "Admiralty Island")])
show("PNG1-002", clube("Lae FC"), [r[:3] for r in cf("png-1", "2014")][:3], ed("png-1", "2014")[3:5])
show("PNG1-003", clube("Admiralty Palaiau"), clube("Admiralty Island"), nomes("Admiralty Island"))
show("NZL1-001", clube("Tauranga City United"), clube("Tauranga City"), nomes("Tauranga City"))
show("NZL1-002", clube("Takapuna City"), clube("Takapuna"), [r[1] for r in cf("nzl-1", "1981") if "Takapuna" in r[1]])
show("NZL1-003", sum(1 for r in jogos("nzl-1", "2025") if not r[0]), len(jogos("nzl-1", "2025")))
show("TAH1-001", [r[:7] + (r[9], r[10], r[11]) for r in jogos("tah-1", "1971", "AS Manu-Ura", "AS Tamarii Punaruu")])
show("SAM1-001", [(t, [r[:3] + (r[10],) for r in cf("sam-1", t) if r[10] and "xclu" in r[10]]) for t in ("2009/10", "2018", "2024")])
show("SAM1-002", [r[:9] for r in cf("sam-1", "2024")[:3]], ed("sam-1", "2024")[3:5])
show("RC5-138", [r[:7] + (r[10],) for r in jogos("tah-1", "2001/02", "AS Pirae", "AS Dragon")], [r[:7] + (r[10],) for r in jogos("ncl-1", "2011", "Hienghène Sport", "AS Mouli")])
show("RC5-141", [r[:7] for r in jogos("nzl-copa", "1971", "Seatoun") if "Waterside" in r[3] + r[4]], pj("nzl-copa", "1971", "Seatoun"))
show("COKC-001", [r[:7] + (r[9], (r[10] or '')[:60], (r[11] or '')[:60]) for r in jogos("cok-copa", "2011", fase="Semifinal")], pj("cok-copa", "2011", "Nikao Sokattak", "Titikaveka"))
show("COKC-002", esp("cok-copa", ["wo", "vit_m", "vit_v"]), pj("cok-copa", "1998/99", "Avatiu"), pj("cok-copa", "2007", "Nikao Sokattak", "Tupapa Maraerenga"))
show("COKC-003", ed("cok-copa", "1984")[3:7], len(jogos("cok-copa", "1984")), cf("cok-copa", "1984"), len(jogos("cok-1", "1984", "Titikaveka", "Puaikura")))
show("COKC-004", [r[:7] + (r[9],) for r in jogos("cok-copa", "2016", fase="Final")])
show("COKC-005", [r[:7] for r in jogos("cok-copa", "2013")], [r[:7] for r in jogos("cok-copa", "2017", fase="Final")])
show("COKC-006", [(r[0], r[3], r[4], r[5], r[6], r[11], r[10]) for r in jogos("cok-copa", "2011", fase="Final")])
show("COKC-007", [(r[0], r[3], r[4], r[5], r[6], r[10]) for r in jogos("cok-copa", "2024", fase="Final")])
show("COKC-008", sem_cf("cok-copa", ["1950", "1978", "1985", "1991", "2005", "2008", "2000", "2001", "2004", "2007"]), cf("cok-copa", "2007"))
show("COKC-009", "documentação (ficha coleta/comum-oceania/documentacao/cok-copa.md): fora do banco e do site")
show("SAMC-001", [(r[3], r[4], r[9]) for r in jogos("sam-copa", "1999")], pj("sam-copa", "1999", "Moaula United"))
show("SAMC-002", sem_cf("sam-copa", ["1998", "2002", "2014"]), [cf("sam-copa", t) for t in ("1998", "2002", "2014")], pe("sam-copa", "1998")[0])
show("ASAC-001", [r[:7] for r in jogos("asa-copa", "2014", fase="Final")])
show("ASAC-002", [(r[0], r[3], r[4], r[5], r[6], r[11], r[12], r[13]) for r in jogos("asa-copa", "2013", fase="Final")])
show("TGAC-001", [(r[0], r[3], r[4], r[7], r[8], r[9], r[10]) for r in jogos("tga-copa", "2020", "Lotoha'apai United", "Nukuhetulu")], [r[:3] + (r[10],) for r in cf("tga-copa", "2020") if r[1] in ("Nukuhetulu", "Lotoha'apai United")], pj("tga-copa", "2020", "Nukuhetulu", "Lotoha'apai United"))
show("TGAC-003", [r[:7] for r in jogos("tga-copa", "1988", fase="Final")])
show("TGAC-004", [(t, [(r[3], r[4], r[9]) for r in jogos("tga-copa", t, fase="Final")]) for t in ("1985", "2002")], esp("tga-copa", ["wo", "vit_m", "vit_v"]))
show("TGAC-005", sem_cf("tga-copa", ["1981", "1982", "1983", "1984", "1986", "1987", "1989", "2003"]))
show("TUVC-001", db.execute("SELECT count(*) FROM artilheiro a JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id) WHERE k.slug='tuv-copa'").fetchone(), (pe("tuv-copa", "2020")[1] or {}).get("artof"))
show("TUVC-002", [(t, [(r[3], r[4], r[9]) for r in jogos("tuv-copa", t, fase="Final")]) for t in ("2020", "2023")], pj("tuv-copa", "2020", "Tofaga"))
show("FIJ2-003", ed("fij-2", "2018")[3:5], (ed("fij-2", "2018")[8] or "")[:200], (pe("fij-2", "2018")[1] or {}).get("nota", "")[:200])
show("FIJ2-004", cf("fij-2", "2021"), (ed("fij-2", "2021")[8] or "")[:160], (pe("fij-2", "2021")[1] or {}).get("ac"))
show("FIJ2-006", [(r[3], r[4], r[5], r[6], r[9], (r[10] or "")[:110]) for t in ("2019", "2025") for r in jogos("fij-2", t) if r[9] == "awd" and ("Tailevu North" in r[3] + r[4] or "Taveuni" in r[3] + r[4])])
show("FIJ2-010", [r[:7] + (r[10],) for r in jogos("fij-2", "2023", "Nadogo", "Taveuni")])
show("NCL2-001", clube("AS Wet"), clube("AS Wetr"), clube("ES Wetr"), na_comp("ncl-1", "AS Wetr"), na_comp("ncl-2", "AS Wetr"), na_comp("ncl-copa", "AS Wetr"))
show("NCL2-002", len(jogos("ncl-2", "2007/08")), [r[:7] for r in jogos("ncl-2", "2007/08", "Thio Sport") if "Wet" in r[3] + r[4]], ed("ncl-2", "2007/08")[9])
show("NCL2-003", esp("ncl-2", ["wo", "vit_m", "vit_v"]))
show("NCL2-004", clube("ES Nengone"), clube("CS Nengone"), na_comp("ncl-2", "ES Nengone"), na_comp("ncl-2", "CS Nengone"))
show("NCL2-005", clube("FC Thuahaïck"), clube("SC Thuahaïck"))
# TAH2-001: 'Subiram para a 1ª divisão' do painel (como participantes() do index.html) x lista da fonte
p = P("tah-2")
tot = 0
lin = []
for e in p["EDS"]:
    nt = [x[0] for x in e["tab"]]
    mv = e.get("mv") or [[None, None]] * len(nt)
    foi = []
    for k, c in enumerate(nt):
        f = mv[k][1]
        if e.get("ac") and f and f < 2 and c not in e["ac"]:
            f = 2
        if f and f < 2:
            foi.append(c)
    ac_b = [r[1] for r in cf("tah-2", e["id"]) if r[9] in ("acesso", "campeao")]
    lin.append((e["id"], sorted(foi), "acesso/campeão no banco:", sorted(ac_b)))
show("TAH2-001", *lin)
show("TAH2-002", clube("AS Pueu"), [n for n in nomes("AS Taravao AC") if "Pueu" in n[0]], [r[1] for r in cf("tah-1", "2020/21") if r[1] in ("AS Pueu", "AS Taravao AC")], na_comp("tah-1", "AS Pueu"), na_comp("tah-copa", "AS Pueu"), [t for t in eds("tah-copa") if jogos("tah-copa", t, "AS Pueu")])
show("NZL2-001", [(r[3], r[4], r[5], r[6], (r[10] or "")[:90]) for r in jogos("nzl-2", "1971", "Takapuna", "Western Suburbs")], [r[:9] for r in cf("nzl-2", "1971")[:4]])
show("NZL2-002", [(r[3], r[4], r[5], r[6], (r[10] or "")[:90]) for r in jogos("nzl-2", "1974", "Caversham", "Porirua United")], [r[:9] for r in cf("nzl-2", "1974")[:3]])
show("NZL2-003", db.execute("""SELECT e.temporada, c.nome, t.gols_pro, t.gols_contra, t.derrotas, t.fonte FROM tabela_publicada t JOIN edicao e USING (edicao_id)
     JOIN competicao k USING (competicao_id) JOIN clube c USING (clube_id) WHERE k.slug='nzl-2' AND ((e.temporada='1983' AND c.nome='Green Island') OR
     (e.temporada='1985' AND c.nome='East Coast Bays') OR (e.temporada='1995' AND c.nome LIKE 'Tararua%'))""").fetchall())
show("NZL2-004", [(r[0], r[3], r[4], (r[10] or "")[:70]) for r in jogos("nzl-2", "2001") if r[0] == "2001-08-31"])
show("NZL2-006", [(t, sum(1 for r in jogos("nzl-2", t) if r[0]), len(jogos("nzl-2", t))) for t in ("2000", "2001", "2002", "2003", "2004", "2005")])
show("NZL2-007", clube("AFC Waikato"), [n for n in nomes("Waikato United") if "AFC" in n[0]])
show("NZL2-008", clube("New Plymouth Old Boys"), clube("New Plymouth Rangers"), [n for n in nomes("New Plymouth Rangers") if "Old" in n[0]][:3])
show("NZL2-010", [(t, (ed("nzl-2", t)[8] or "")[-160:]) for t in ("1977", "1989")])
show("NZL2-012", [(t, ed("nzl-2", t)[3:5], [r[1] for r in cf("nzl-2", t)][:4]) for t in ("1971", "1973", "1974", "1975", "2002")])
show("NZLC-001", clube("Wellington United (1964-1967)"), [(r[1], r[3], r[4], r[5], r[6]) for r in jogos("nzl-copa", "1966") if "Wellington United" in r[3] + r[4]])
show("NZLC-002", [c for c in ("Western Suburbs (Wanganui)", "Shamrock (Hawke's Bay)", "Eastern Suburbs (Whangarei)", "Western (Taranaki)", "Central SC (Blenheim)") if clube(c)], na_comp("nzl-copa", "Western Suburbs (Wanganui)"), na_comp("nzl-copa", "Central SC (Blenheim)"))
show("NZLC-004", [(r[1], r[3], r[4], r[5], r[6], r[9], (r[10] or "")[:80]) for r in jogos("nzl-copa", "1978", "Mount Wellington", "Courier Rangers")], [r[:6] + (r[10],) for r in cf("nzl-copa", "1978") if r[1] in ("Mount Wellington", "Courier Rangers")])
show("NZLC-007", [(r[1], r[2], r[3], r[4], r[5], r[6]) for r in jogos("nzl-copa", "1929") if r[1] == "Final" or "Thistle" in r[3]], [r[:2] for r in cf("nzl-copa", "1929")[:4]])
show("NZLC-008", ed("nzl-copa", "1952")[3:6], [r[:2] + (r[9],) for r in cf("nzl-copa", "1952")[:4]], pe("nzl-copa", "1952")[0], pj("nzl-copa", "1952", "North Shore United", "Western AFC"))
show("NZLC-009", clube("Hospital"), ed("nzl-copa", "1935")[3], pe("nzl-copa", "1935")[0])
show("NZLC-010", clube("Tramurewa"), ed("nzl-copa", "1931")[3], ed("nzl-copa", "1929")[3], pe("nzl-copa", "1931")[0])
show("NZLC-011", clube("FC Nelson"), ed("nzl-copa", "1977")[3], na_comp("nzl-copa", "Nelson United"))
show("NZLC-012", [(r[3], r[4], r[5], r[6], r[10]) for r in jogos("nzl-copa", "1947", fase="Final")])
show("NZLC-013", sorted({r[0] for r in jogos("nzl-copa", "2023", fase="Quartas de final")}), [t for t in eds("nzl-copa") for r in jogos("nzl-copa", t) if r[0] and not r[0].startswith(t[:4])][:5])
show("NZLC-018", [(r[3], r[4], r[5], r[6], (r[10] or "")[:60]) for r in jogos("nzl-copa", "1962") if r[5] == r[6] and r[5] is not None and r[3] in ("St Kilda", "Nelson Rangers")], [(r[0], r[3], r[4], r[5], r[6], r[10]) for r in jogos("nzl-copa", "1976", "Blockhouse Bay", "Christchurch United")])
show("VAN2-001", [r[:3] + (r[9], (r[10] or '')[:80]) for r in cf("van-2", "2012/13") if r[1] == "Seveners United"])
show("VAN2-002", len(jogos("van-2", "2011/12")), sum(1 for r in jogos("van-2", "2011/12") if not r[0]), (pe("van-2", "2011/12")[1] or {}).get("j"))
show("VAN2-003", [r[:2] + (r[8], (r[10] or '')[:60]) for r in cf("van-2", "2022/23") if r[0] in (7, 8)])
show("VAN2-004", esp("van-2", ["wo", "vit_m", "vit_v"]), [(r[3], r[4], r[9]) for r in jogos("van-2", "2018/19", "Tupuji Imere", "ABM Galaxy")])
show("SAM2-005", sum(1 for r in jogos("sam-2", "2010/11") if r[10] and "data duvidosa" in r[10]))
show("ASA2-003", [(r[0], r[3], r[4], r[9], (r[10] or "")[:80]) for r in jogos("asa-2", "2015") if r[9] in ("wo", "vit_m", "vit_v")], pj("asa-2", "2015", "Black Roses", "Pago Youth"))
show("ASA2-004", [r[:3] + ((r[10] or "")[:50],) for r in cf("asa-2", "2015")])
show("TGA2-001", [(r[1], r[3], r[4], r[9]) for r in jogos("tga-2", "2021") if r[1] in ("Final", "Semifinal")], pj("tga-2", "2021", "Nukuhetulu", "Ha'amoko United"))
show("TGA2-002", clube("Fua'amotu"), clube("Longolongo"))
show("SOLC-001", [(r[0], r[3], r[4], r[5], r[6], r[10]) for r in jogos("sol-copa", "2012", "KOSSA", "Koloale")])
show("FIJC-001", esp("fij-copa", ["wo", "vit_m", "vit_v"]), pj("fij-copa", "1991", "Ba FC", "Nasinu"))
show("NCLC-001", (ed("ncl-copa", "1991")[8] or "")[:160], ed("ncl-copa", "1991")[3:5])
show("NCLC-002", clube("Croix Bleue"))
show("NCLC-003", [r[:7] for r in jogos("ncl-copa", "2010", fase="Final")])
show("NCLC-005", {t: len(cf("ncl-copa", t)) for t in eds("ncl-copa") if t[:4].isdigit() and 1954 <= int(t[:4]) <= 1998})
show("NCLC-006", [(r[0], r[3], r[4], r[5], r[6], r[10]) for r in jogos("ncl-copa", "1988", fase="Final")])
show("NCLC-007", clube("ES Wetr"), [(r[0], r[3], r[4], r[5], r[6]) for r in jogos("ncl-copa", "2008/09", "Gaïtcha FC") if "Wetr" in r[3] + r[4]])
show("TAHC-001", [(r[0], r[1], r[3], r[4], r[5], r[6], (r[10] or "")[:50]) for r in jogos("tah-copa", "2005") if r[1] == "Quartas de final"])
show("TAHC-002", (ed("tah-copa", "2000")[8] or "")[:200])
show("TAHC-003", clube("ASPT"), na_comp("tah-copa", "AS PTT"), [r[3:7] for r in jogos("tah-copa", "1970", "AS PTT")])
show("TAHC-004", esp("tah-copa", ["wo", "vit_m", "vit_v"]), [(t, [(r[3], r[4], r[9]) for r in jogos("tah-copa", t, fase="Final")], ed("tah-copa", t)[3]) for t in ("1977", "1979", "1986", "1990", "1992", "1996")], pj("tah-copa", "1977", "Central Sport"))
show("TAHC-005", sorted({(r[0], r[1]) for r in jogos("tah-copa", "2016/17", fase="Semifinal")}), sorted({r[0] for r in jogos("tah-copa", "2019/20", fase="Quartas de final")}))
show("TAHC-006", [(t, sorted({r[1] for r in jogos("tah-copa", t)})) for t in ("2016/17", "2018/19", "2024")])
show("TAHC-007", [r[11] for r in jogos("tah-copa", "2005", "AS Tiare Tahiti", "AS Pirae") if r[0] == "2005-04-24"])
show("TAHC-008", {t: len(cf("tah-copa", t)) for t in ("1938", "1945", "1971", "1998", "1947", "1968", "1977", "1997")})
# ASA1: edições e rótulos
pa = P("asa-1")
show("ASA1-001", eds("asa-1"), [(e["id"], e["ano"], e.get("t")) for e in pa["EDS"]], [(x["ano"], x.get("t"), x.get("campeao")) for x in pa["ED"] if x["ano"] in (1996, 1999, 2004)])
show("ASA1-002", len(jogos("asa-1", "2025")), (pe("asa-1", "2025")[1] or {}).get("j"), [r[:9] for r in cf("asa-1", "2025")[:2]])
show("ASA1-003", [(r[0], r[3], r[4], r[5], r[6]) for r in jogos("asa-1", "2023") if r[15] == 11 and ("Taputimu" in r[3] + r[4] or "Pago Youth" in r[3] + r[4])])
show("ASA1-004", len(jogos("asa-1", "2023")), (ed("asa-1", "2023")[8] or "")[-200:])
show("ASA1-005", ed("asa-1", "1999/2000")[3:6], [r[:2] + (r[9],) for r in cf("asa-1", "1999/2000")], pe("asa-1", "1999/2000")[0])
show("TGA1-001", ed("tga-1", "1971/72")[3:6], [r[:2] + (r[9],) for r in cf("tga-1", "1971/72")], pe("tga-1", "1971/72")[0])
show("TGA1-002", len(jogos("tga-1", "2023")), [r[:9] for r in cf("tga-1", "2023")[:1]], ed("tga-1", "2023")[6])
show("TGA1-003", [r[:9] + ((r[10] or "")[:40],) for r in cf("tga-1", "2022") if r[1] == "Popua"])
show("TUV1-001", [(t, ed("tuv-1", t)[6]) for t in ("2005", "2006", "2019", "2021", "2022", "2026")], [(t, (pe("tuv-1", t)[1] or {}).get("inc")) for t in ("2005", "2006", "2019", "2021", "2022", "2026")])
show("TUV1-002", db.execute("SELECT e.temporada, a.jogador, c.nome, a.gols FROM artilheiro a JOIN edicao e USING (edicao_id) JOIN competicao k USING (competicao_id) LEFT JOIN clube c USING (clube_id) WHERE k.slug='tuv-1'").fetchall(), (pe("tuv-1", "2019")[1] or {}).get("artof"))
show("TUV1-003", esp("tuv-1", ["wo", "vit_m", "vit_v"]))
show("TUV1-004", [(r[3], r[4], r[5], r[6], (r[10] or "")[:60]) for r in jogos("tuv-1", "2012") if r[10] and "W.O." in r[10]])
show("KIR1-002", len(jogos("kir-1", "2006")), [(r[3], r[4], r[5], r[6], r[0]) for r in jogos("kir-1", "2006") if (r[5] or 0) + (r[6] or 0) >= 20], (pe("kir-1", "2006")[1] or {}).get("j"))
show("KIR1-003", [(r[0], r[1], r[3], r[4], r[5], r[6], r[9], (r[10] or "")[:60]) for r in jogos("kir-1", "2006", "Makin", "Nikunau")], [r[:3] for r in cf("kir-1", "2006") if r[1] == "Makin"])
show("KIR1-004", len(cf("kir-1", "2010")), len(cf("kir-1", "2019")), (pe("kir-1", "2010")[1] and len(pe("kir-1", "2010")[1]["tab"])))
show("KIR1-005", ed("kir-1", "2010")[6], ed("kir-1", "2019")[6], (pe("kir-1", "2010")[1] or {}).get("inc"), (pe("kir-1", "2019")[1] or {}).get("inc"))
show("KIR1-006", [c for c in ("Teinainano Urban Council FC", "Marakei FC", "Nonouti FC", "Keangini Makin", "DJ Joren Trading") if clube(c)], sorted({r[3] for r in jogos("kir-1", "2025")} | {r[4] for r in jogos("kir-1", "2025")}))
show("KIR1-007", ed("kir-1", "2010")[7], ed("kir-1", "2019")[7], ed("kir-1", "1984")[7])
show("KIR1-008", [(r[0], r[1], r[3], r[4], r[9], (r[10] or "")[:70]) for r in jogos("kir-1", "2013", "Betio Town Council", "Arorae")])
show("KIR1-009", [(t, [(r[1], r[3], r[4], r[9]) for r in jogos("kir-1", t) if "3" in (r[1] or "")]) for t in ("2006", "2013")], pj("kir-1", "2013", "Betio Town Council", "Arorae"))
# kir-1 2017 (KIR1-001)
show("kir-1 2017", [r[:3] for r in cf("kir-1", "2017")[:4]], pe("kir-1", "2017")[0])
