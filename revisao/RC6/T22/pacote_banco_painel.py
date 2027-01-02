"""RC6/T22 (02/01/2027; de RC6/T21, sem mudança de regra; PAINEL_REV 19c20a345; pacotes de chi-1 pelo 2564bd5c8 e das 28 do Brasil pelo 518a58421 em SCRATCH/RC6/T22/pacotes, e das 3 que esperam (bra-pi-1 e bra-serie-c de f0a64d701, bra-se-1 de 6121ddd97) com PACOTES=SCRATCH/RC6/T22/pac_esperam; gerador de 19c20a345 em SCRATCH/RC6/T22/ger; saídas resumo_carga_T22.csv e resumo_esperam_T22.csv). Antes: RC6/T21 (02/01/2027; de RC6/T20, sem mudança de regra; saídas em revisao/RC6/T22/). Antes: RC6/T20 (02/01/2027). Antes: RC6/T19 (30/12/2026; de RC6/T16; PAINEL_REV 8605fe60c; pacotes da América do Sul de d7c683376 e nzl-1 de 11475f125 em SCRATCH/RC6/T19/pacotes; gerador de 8605fe60c (SCRATCH/RC6/T19/ger) e nota "Sem campeão" por nota_sem_campeao). Antes: RC6/T16 (30/12/2026; de RC6/T15, sem mudança de regra; saídas em revisao/RC6/T16/). Antes: Cópia (RC6/T15, 30/12/2026; de RC6/T14, sem mudança de regra; PAINEL_REV abd276ea; pacotes da Oceania de e3b124fb2 e da América do Sul de 95cd0159e, em SCRATCH/pacotes). Antes: Cópia (RC6/T14, 30/12/2026; de RC6/T13, sem mudança de regra; PAINEL_REV 43d7be47; pacotes de bra-sp-1 e bra-to-1 de fa589a5a9, em SCRATCH/pacotes). Antes: Cópia (RC6/T13, 29/12/2026; de RC6/T12, sem mudança de regra; PAINEL_REV 18a5b1ea; pacotes da Oceania de 16520fc98 (tah-2 de 222315857) e da América do Sul de c91955e2). Antes: Cópia (RC6/T12, 29/12/2026; de RC6/T10, sem mudança de regra; PAINEL_REV a46affd3b; pacotes em SCRATCH/pacotes, extraídos do commit de cada recarga). Antes: Cópia (RC6/T10, 26/12/2026; de RC6/T9, sem mudança de regra; PAINEL_REV 5a862453). Antes: cópia (RC6/T9, 26/12/2026; de RC6/T8; posição pela regra de 82cbcee8 (RC5-217): vazia só quando o pacote a traz vazia). Antes: cópia (RC6/T8, 25/12/2026; de RC6/T6; posição vazia pela nota "posição desconhecida" (RC5-193) e e.rb conferidos). Antes: cópia (RC6/T6, 24/12/2026; de RC6/T5) de revisao/RC5/T1/pacote_banco_painel.py: pacote = o do commit (pasta PACOTES), painel = o do commit PAINEL_REV.
Original: RC5 etapa 3, grupo T1 (11/12/2026): a recarga de 10/12 levou ao banco e ao painel o que está nos pacotes?

Para cada competição com pacote (data/coleta/<slug>/pacote/) que está no banco:
  A) pacote x banco: refaz, a partir do pacote, as linhas que futebol/carregar_pacotes.py deveria gravar (com nomes no
     lugar dos ids) e compara com o banco, tabela por tabela e edição por edição (edição, fases, partidas, gols, cartões,
     classificação final e por rodada, tabelas publicadas, artilheiros, cadastro dos clubes e nomes da fonte).
  B) pacote x painel (painel/dados/<slug>.js = site): campeão, vice, co-campeões, 3º, nota, nº de jogos, gols,
     jogos (mandante, visitante, placar; sem placar; desempates), classificação (posição, clube, J V E D GP GC, pontos),
     acesso, artilheiros (lista oficial), edições presentes.
Só leitura. Saídas: revisao/RC5/T1/resumo_carga.csv (contagens por competição, edição e item, com 1 exemplo) e o
detalhe em SCRATCH/RC5/T1/detalhe/<slug>.txt.
Uso: python revisao/RC5/T1/pacote_banco_painel.py [slug ...]
"""
from __future__ import annotations

import csv
import json
import os
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC6/T22/ger")
os.chdir(RAIZ)
from gerar_dashboard_v2 import nota_da_edicao, nota_nao_oficial, NAO_CONTA, nota_sem_campeao  # noqa: E402

SCRATCH = Path(r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC6/T22")
DET = SCRATCH / os.environ.get("DET", "detalhe")
DET.mkdir(parents=True, exist_ok=True)
SAIDA = RAIZ / "revisao" / "RC6" / "T22" / os.environ.get("SAIDA", "resumo_carga_T22.csv")
db = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
COLETA = Path(os.environ.get("PACOTES", str(SCRATCH / "pacotes" / "data" / "coleta")))
PAINEL_REV = os.environ.get("PAINEL_REV", "8605fe60c")
PRESERVA = {"SEM_CONFEDERACAO": {"MON"}}


esperado_nomes = {}


def chave(s):
    import unicodedata
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return " ".join("".join(c if c.isalnum() else " " for c in s).split())


def num(x):
    return int(x) if x not in (None, "") else None


def pos_carga(r):
    """posição que a carga grava (82cbcee8, RC5-217): a do pacote; vazia só quando o pacote a traz vazia."""
    return num(r["posicao"])


def txt(x):
    return x if x not in (None, "") else None


def ler(slug, nome):
    f = COLETA / slug / "pacote" / nome
    return list(csv.DictReader(f.open(encoding="utf-8"))) if f.exists() else []


def cos(r):
    return [x.strip() for x in (r.get("co_campeao") or "").split(" / ") if x.strip()]


def painel(slug):
    import subprocess
    r = subprocess.run(["git", "show", f"{PAINEL_REV}:painel/dados/{slug}.js"], capture_output=True)
    if r.returncode:
        return None
    s = r.stdout.decode("utf-8")
    return json.loads(s[s.index("=") + 1:].strip().rstrip(";"))


class Resolver:
    """nome do pacote -> nome de exibição (clubes.csv), como cl() de carregar_pacotes.py."""
    def __init__(self, slug):
        self.clubes = {r["clube"] for r in ler(slug, "clubes.csv")}
        self.alvos = defaultdict(set)
        for r in ler(slug, "clubes.csv"):
            for item in filter(None, (r.get("nomes_fonte") or "").split("|")):
                self.alvos[item.split(":", 1)[1].rsplit(":", 1)[0]].add(r["clube"])
        self.sem = Counter()

    def __call__(self, n):
        if not n:
            return None
        if n in self.clubes:
            return n
        if len(self.alvos.get(n, ())) == 1:
            return next(iter(self.alvos[n]))
        self.sem[n] += 1
        return None


def esperado(slug):
    """Linhas que o banco deve ter, por tabela, a partir do pacote (com nomes)."""
    comp = json.loads((COLETA / slug / "pacote" / "competicao.json").read_text(encoding="utf-8"))
    cl = Resolver(slug)
    E = defaultdict(Counter)
    eds = ler(slug, "edicoes.csv")
    for r in eds:
        no = txt(r.get("nome_oficial"))
        E["edicao"][(r["temporada"], num(r["ano_inicio"]), num(r.get("ano_fim")), None if no == comp["nome"] else no,
                     num(r.get("num_clubes")), num(r.get("pontos_vitoria")), num(r.get("pontos_empate")), num(r.get("pontos_derrota")),
                     txt(r.get("formato")), cl(r.get("campeao")), cl(r.get("vice")), cl(cos(r)[0]) if cos(r) else None,
                     txt(r.get("fontes")), txt(r.get("observacao")),
                     0 if (r.get("oficial") or "").strip().lower() in ("não", "nao", "0") else None)] += 1
        for c in cos(r):
            E["co_campeao"][(r["temporada"], cl(c))] += 1
    for r in ler(slug, "fases.csv"):
        E["fase"][(r["temporada"], r["fase"], num(r["ordem"]), txt(r.get("tipo")), num(r.get("num_grupos")), txt(r.get("formato_serie")),
                   txt(r.get("criterio")))] += 1
    chave_p = {}
    for r in ler(slug, "partidas.csv"):
        k = (r["temporada"], r["fase"], txt(r.get("grupo")), num(r.get("rodada")), txt(r.get("data")), cl(r["mandante"]), cl(r["visitante"]),
             num(r["gols_mandante"]), num(r["gols_visitante"]))
        chave_p[r["id"]] = k
        E["partida"][k + (txt(r.get("hora")), num(r.get("penaltis_mandante")), num(r.get("penaltis_visitante")), txt(r.get("resultado_especial")),
                          txt(r.get("estadio")), txt(r.get("cidade")), num(r.get("publico")), txt(r.get("gols_texto")), txt(r.get("fonte")),
                          txt(r.get("fonte_id")), txt(r.get("observacao")), txt(r.get("arbitro")))] += 1
    for r in ler(slug, "gols.csv"):
        E["gol"][chave_p[r["partida_id"]] + (cl(r["clube"]), txt(r.get("jogador")), num(r.get("minuto")), num(r.get("acrescimo")),
                                             r.get("tipo") or "normal", txt(r.get("fonte")))] += 1
    for r in ler(slug, "cartoes.csv"):
        E["cartao"][chave_p[r["partida_id"]] + (cl(r["clube"]), txt(r.get("jogador")), num(r.get("minuto")), num(r.get("acrescimo")),
                                                txt(r.get("cor")), txt(r.get("fonte")))] += 1
    for r in ler(slug, "estatisticas.csv"):
        E["estatistica"][chave_p[r["partida_id"]] + (cl(r["clube"]), num(r.get("chutes")), num(r.get("chutes_alvo")), num(r.get("faltas")),
                                                     num(r.get("escanteios")), num(r.get("amarelos")), num(r.get("vermelhos")))] += 1
    cf = ler(slug, "classificacao_final.csv")
    for r in cf:
        E["classificacao_final"][(r["temporada"], cl(r["clube"]), pos_carga(r), num(r.get("jogos")), num(r.get("vitorias")),
                                  num(r.get("empates")), num(r.get("derrotas")), num(r.get("gols_pro")), num(r.get("gols_contra")),
                                  num(r.get("pontos")), num(r.get("ajuste_pontos")), txt(r.get("situacao")), txt(r.get("fonte")),
                                  txt(r.get("observacao")))] += 1
    com_tab = {r["temporada"] for r in cf}
    for r in eds:
        if r["temporada"] not in com_tab:
            for pos, c in ((1, cl(r.get("campeao"))), (2, cl(r.get("vice")))):
                if c is not None:
                    E["classificacao_final"][(r["temporada"], c, pos, None, None, None, None, None, None, None, None, None,
                                              "edicoes.csv (só campeão e vice)", None)] += 1
    rod = ler(slug, "classificacao_rodada.csv")
    vezes = Counter((r["temporada"], r["rodada"], r["clube"]) for r in rod)
    por_fase = {t for (t, _, _), n in vezes.items() if n > 1}
    for r in rod:
        if r["temporada"] in por_fase:
            continue
        E["classificacao_rodada"][(r["temporada"], num(r["rodada"]), cl(r["clube"]), num(r.get("posicao")), num(r.get("pontos")),
                                   num(r.get("jogos")), num(r.get("vitorias")), num(r.get("empates")), num(r.get("derrotas")),
                                   num(r.get("gols_pro")), num(r.get("gols_contra")), txt(r.get("zona")))] += 1
    for r in ler(slug, "tabelas_publicadas.csv"):
        E["tabela_publicada"][(r["temporada"], txt(r.get("fase")), txt(r.get("grupo")), num(r.get("posicao")),
                               cl(r["clube"]) if r.get("clube") else None, txt(r.get("nome_fonte")), num(r.get("jogos")),
                               num(r.get("vitorias")), num(r.get("empates")), num(r.get("derrotas")), num(r.get("gols_pro")),
                               num(r.get("gols_contra")), num(r.get("pontos")), txt(r.get("fonte")))] += 1
    for r in ler(slug, "artilheiros.csv"):
        E["artilheiro"][(r["temporada"], r["jogador"], cl(r.get("clube")), num(r.get("gols")), txt(r.get("fonte")))] += 1
    for r in ler(slug, "clubes.csv"):
        for item in filter(None, (r.get("nomes_fonte") or "").split("|")):
            fonte, resto = item.split(":", 1)
            nf, anos = resto.rsplit(":", 1) if ":" in resto else (resto, "")
            ns = re.findall(r"\d{4}", anos)
            E["clube_nome"][(r["clube"], chave(nf), fonte)] = 1   # INSERT OR IGNORE pela chave (nome_chave, fonte, clube)
    return comp, E, cl, por_fase


def banco(slug):
    (cid,) = db.execute("SELECT competicao_id FROM competicao WHERE slug = ?", (slug,)).fetchone()
    nm = dict(db.execute("SELECT clube_id, nome FROM clube"))
    B = defaultdict(Counter)
    ed_t = {}
    for r in db.execute("""SELECT edicao_id, temporada, ano_inicio, ano_fim, nome_oficial, num_clubes, pontos_vitoria, pontos_empate, pontos_derrota,
                                  formato, campeao_id, vice_id, co_campeao_id, fontes, observacao, oficial, chave FROM edicao WHERE competicao_id = ?""", (cid,)):
        ed_t[r[0]] = r[1]
        B["edicao"][(r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[9], nm.get(r[10]), nm.get(r[11]), nm.get(r[12]), r[13], r[14], r[15])] += 1
        if r[16] != r[1]:
            B["edicao_chave"][(r[1], r[16])] += 1
    for e, c in db.execute("SELECT edicao_id, clube_id FROM edicao_co_campeao WHERE edicao_id IN (SELECT edicao_id FROM edicao WHERE competicao_id = ?)", (cid,)):
        B["co_campeao"][(ed_t[e], nm.get(c))] += 1
    fase_n = {}
    for r in db.execute("SELECT fase_id, edicao_id, nome, ordem, tipo, num_grupos, formato_serie, criterio FROM fase WHERE edicao_id IN (SELECT edicao_id FROM edicao WHERE competicao_id = ?)", (cid,)):
        fase_n[r[0]] = r[2]
        B["fase"][(ed_t[r[1]], r[2], r[3], r[4], r[5], r[6], r[7])] += 1
    chave_p = {}
    for r in db.execute("""SELECT partida_id, edicao_id, fase_id, grupo, rodada, data, mandante_id, visitante_id, gols_mandante, gols_visitante, hora,
                                  penaltis_mandante, penaltis_visitante, resultado_especial, estadio, cidade, publico, gols_texto, fonte, fonte_id,
                                  observacao, arbitro FROM partida WHERE edicao_id IN (SELECT edicao_id FROM edicao WHERE competicao_id = ?)""", (cid,)):
        k = (ed_t[r[1]], fase_n.get(r[2]), r[3], r[4], r[5], nm.get(r[6]), nm.get(r[7]), r[8], r[9])
        chave_p[r[0]] = k
        B["partida"][k + tuple(r[10:])] += 1
    sub = "SELECT partida_id FROM partida WHERE edicao_id IN (SELECT edicao_id FROM edicao WHERE competicao_id = ?)"
    for r in db.execute(f"SELECT partida_id, clube_id, jogador, minuto, acrescimo, tipo, fonte FROM gol WHERE partida_id IN ({sub})", (cid,)):
        B["gol"][chave_p[r[0]] + (nm.get(r[1]),) + tuple(r[2:])] += 1
    for r in db.execute(f"SELECT partida_id, clube_id, jogador, minuto, acrescimo, cor, fonte FROM cartao WHERE partida_id IN ({sub})", (cid,)):
        B["cartao"][chave_p[r[0]] + (nm.get(r[1]),) + tuple(r[2:])] += 1
    for r in db.execute(f"SELECT partida_id, clube_id, chutes, chutes_alvo, faltas, escanteios, amarelos, vermelhos FROM estatistica_partida WHERE partida_id IN ({sub})", (cid,)):
        B["estatistica"][chave_p[r[0]] + (nm.get(r[1]),) + tuple(r[2:])] += 1
    eds = "SELECT edicao_id FROM edicao WHERE competicao_id = ?"
    for r in db.execute(f"""SELECT edicao_id, clube_id, posicao, jogos, vitorias, empates, derrotas, gols_pro, gols_contra, pontos, ajuste_pontos,
                                   situacao, fonte, observacao FROM classificacao_final WHERE edicao_id IN ({eds})""", (cid,)):
        B["classificacao_final"][(ed_t[r[0]], nm.get(r[1])) + tuple(r[2:])] += 1
    for r in db.execute(f"""SELECT edicao_id, rodada, clube_id, posicao, pontos, jogos, vitorias, empates, derrotas, gols_pro, gols_contra, zona
                            FROM classificacao_rodada WHERE edicao_id IN ({eds})""", (cid,)):
        B["classificacao_rodada"][(ed_t[r[0]], r[1], nm.get(r[2])) + tuple(r[3:])] += 1
    for r in db.execute(f"""SELECT edicao_id, fase, grupo, posicao, clube_id, nome_fonte, jogos, vitorias, empates, derrotas, gols_pro, gols_contra,
                                   pontos, fonte FROM tabela_publicada WHERE edicao_id IN ({eds})""", (cid,)):
        B["tabela_publicada"][(ed_t[r[0]], r[1], r[2], r[3], nm.get(r[4])) + tuple(r[5:])] += 1
    for r in db.execute(f"SELECT edicao_id, jogador, clube_id, gols, fonte FROM artilheiro WHERE edicao_id IN ({eds})", (cid,)):
        B["artilheiro"][(ed_t[r[0]], r[1], nm.get(r[2]), r[3], r[4])] += 1
    # nomes da fonte: o pacote grava com INSERT OR IGNORE; o nome que outro pacote já gravou para o mesmo clube fica com a
    # etiqueta do outro. Vale: a chave (clube, nome_chave, fonte) existe; sobra = etiqueta deste pacote sem linha no pacote
    meus = {k[0] for k in esperado_nomes.get(slug, ())}
    for c_, k_, f_, pac in db.execute("SELECT clube_id, nome_chave, fonte, pacote FROM clube_nome"):
        n_ = nm.get(c_)
        if pac == slug or (n_ in meus and (n_, k_, f_) in esperado_nomes[slug]):
            B["clube_nome"][(n_, k_, f_)] = 1
    return B


# ---------- cadastro dos clubes: simula a ordem da carga (pacotes em ordem alfabética; o do país do clube manda)
def cadastro_esperado(slugs_no_banco):
    exp = {}   # (nome, país) -> [regiao, cidade, observacao, pacote que deu cada um]
    for slug in sorted(slugs_no_banco):
        comp = json.loads((COLETA / slug / "pacote" / "competicao.json").read_text(encoding="utf-8"))
        for r in ler(slug, "clubes.csv"):
            p = r.get("pais") or comp.get("pais")
            k = (r["clube"], p)
            vals = [txt(r.get("regiao")), txt(r.get("cidade")), txt(r.get("observacao"))]
            if k not in exp:
                exp[k] = [vals[0], vals[1], vals[2], {slug}]
                continue
            e = exp[k]
            e[3].add(slug)
            if p == comp.get("pais"):
                for i in range(3):
                    e[i] = vals[i] if vals[i] is not None else e[i]
            else:
                for i in range(3):
                    e[i] = e[i] if e[i] is not None else vals[i]
    return exp


def comparar_painel(slug, comp, cl, P, out, conta):
    """pacote x painel, edição por edição."""
    eds = ler(slug, "edicoes.csv")
    por_t = {r["temporada"]: r for r in eds}
    cf = defaultdict(list)
    for r in ler(slug, "classificacao_final.csv"):
        cf[r["temporada"]].append(r)
    pj = defaultdict(list)
    for r in ler(slug, "partidas.csv"):
        pj[r["temporada"]].append(r)
    tp = {r["temporada"] for r in ler(slug, "tabelas_publicadas.csv")}
    art = defaultdict(list)
    for r in ler(slug, "artilheiros.csv"):
        if num(r.get("gols")) is not None:
            art[r["temporada"]].append([r["jogador"], cl(r.get("clube")) or "", num(r["gols"])])
    tem_acesso = any(r.get("situacao") == "acesso" for rs in cf.values() for r in rs)
    # edições que o painel deve ter (abrir(): classificação, jogos, tabela publicada ou observação que não seja ano vazio)
    def entra(t):
        r = por_t[t]
        obs = r.get("observacao") or ""
        return bool(cf.get(t)) or bool(pj.get(t)) or t in tp or (obs != "" and not obs.startswith("sem campeonato") and "não disputada" not in obs) \
            or bool(r.get("campeao")) or bool(r.get("vice"))   # (sem tabela: carregar_pacotes põe campeão e vice na classificação)
    esperadas = [t for t in por_t if entra(t)]
    ids = [e["id"] for e in P["EDS"]]
    for t in sorted(set(esperadas) - set(ids)):
        out(t, "painel_edicao_falta", f"edição {t} no pacote e fora do painel")
    for t in sorted(set(ids) - set(por_t)):
        out(t, "painel_edicao_sobra", f"edição {t} no painel e fora do pacote")
    for i, e in enumerate(P["EDS"]):
        t = e["id"]
        if t not in por_t:
            continue
        r = por_t[t]
        ed = P["ED"][i]
        oficial = not ((r.get("oficial") or "").strip().lower() in ("não", "nao", "0"))
        camp, vice, co = cl(r.get("campeao")), cl(r.get("vice")), [cl(x) for x in cos(r)]
        obs = r.get("observacao") or ""
        # --- pódio
        if not oficial:
            if not ed.get("nof") or ed.get("campeao"):
                out(t, "painel_nao_oficial", f"pacote oficial=não; painel nof={ed.get('nof')} campeão={ed.get('campeao')}")
        else:
            if (ed.get("campeao") or None) != camp:
                out(t, "painel_campeao", f"pacote {camp} | painel {ed.get('campeao')}")
            exp_vice = vice if camp else None
            if (ed.get("vice") or None) != exp_vice:
                out(t, "painel_vice", f"pacote {vice} (campeão {camp}) | painel {ed.get('vice')}")
            exp_co = [nm for nm in co] if camp else []
            if (ed.get("co") or []) != exp_co and sorted(ed.get("co") or []) != sorted(exp_co):
                out(t, "painel_co", f"pacote {exp_co} | painel {ed.get('co')}")
            # 3º: o da tabela (posições <= 8 sem os co-campeões), com campeão em 1º e vice que não é o 3º
            tab8 = [cl(x["clube"]) for x in sorted(cf.get(t, []), key=lambda x: pos_carga(x) or 999) if (pos_carga(x) or 999) <= 8]
            if not cf.get(t):
                tab8 = [x for x in (camp, vice) if x]
            resto = [x for x in tab8 if x not in exp_co]
            ter = resto[2] if (camp and vice and len(resto) >= 3 and resto[0] == camp and resto[2] != vice) else None
            if (ed.get("terceiro") or None) != ter:
                out(t, "painel_terceiro", f"pacote (3º da tabela) {ter} | painel {ed.get('terceiro')}")
        # --- nota (EDS)
        if not oficial:
            nota = nota_nao_oficial(obs)
        elif not camp:
            nota = nota_sem_campeao(obs or "título não atribuído")
        elif not vice and not co and obs.strip():
            nota = obs.strip()[0].upper() + obs.strip()[1:].rstrip(".") + "."
        else:
            nota = nota_da_edicao(obs)
        if (e.get("nota") or "") != nota:
            out(t, "painel_nota", f"esperada {nota[:160]!r} | painel {(e.get('nota') or '')[:160]!r}")
        # --- jogos
        com = [x for x in pj.get(t, []) if x["gols_mandante"] != ""]
        sem = [x for x in pj.get(t, []) if x["gols_mandante"] == ""]
        tab = e["tab"]
        nomes_tab = [x[0] for x in tab]
        pj_pain = Counter()
        for g in e["jogos"]:
            pj_pain[(nomes_tab[g[1]], nomes_tab[g[2]], g[3], g[4], g[6] if len(g) > 6 else None)] += 1
        for g in e.get("xj", []):
            pj_pain[(g[1], g[2], g[3], g[4], g[6] if len(g) > 6 else None)] += 1
        pj_pac = Counter()
        for x in com:
            pen = f"{x['penaltis_mandante']}-{x['penaltis_visitante']}" if x.get("penaltis_mandante") not in (None, "") and x.get("penaltis_visitante") not in (None, "") else None
            pj_pac[(cl(x["mandante"]), cl(x["visitante"]), num(x["gols_mandante"]), num(x["gols_visitante"]), pen)] += 1
        if pj_pac != pj_pain:
            a, b = pj_pac - pj_pain, pj_pain - pj_pac
            out(t, "painel_jogos", f"{sum(a.values())} só no pacote {list(a)[:3]} | {sum(b.values())} só no painel {list(b)[:3]}")
        # fase (ou rodada, nas edições de pontos corridos) e grupo de cada jogo, como a aba Jogos mostra
        gr = e.get("grupos") or []
        fg_pain = Counter()
        for g in e["jogos"]:
            fg_pain[(gr[g[0]] if g[0] < len(gr) else g[0], g[5] or None, nomes_tab[g[1]], nomes_tab[g[2]], g[3], g[4])] += 1
        for g in e.get("xj", []):
            fg_pain[(gr[g[0]] if g[0] < len(gr) else g[0], g[5] or None, g[1], g[2], g[3], g[4])] += 1
        fg_pac = Counter()
        for x in com:
            rot = f"Rodada {x['rodada']}" if e.get("cor") and not x["fase"].startswith("Desempate") else x["fase"]
            fg_pac[(rot, txt(x.get("grupo")) if not e.get("cor") or x["fase"].startswith("Desempate") else None, cl(x["mandante"]), cl(x["visitante"]),
                    num(x["gols_mandante"]), num(x["gols_visitante"]))] += 1
        if fg_pac != fg_pain:
            a, b = fg_pac - fg_pain, fg_pain - fg_pac
            out(t, "painel_fase_grupo", f"{sum(a.values())} só no pacote {list(a)[:2]} | {sum(b.values())} só no painel {list(b)[:2]}")
        sp_pain = Counter((x[1], x[2], x[3] or None, x[4] or None, x[5] or None) for x in e.get("sp", []))   # + observação (dica ⓘ) e grupo
        sp_pac = Counter((cl(x["mandante"]), cl(x["visitante"]), txt(x.get("resultado_especial")), txt(x.get("observacao")), txt(x.get("grupo"))) for x in sem)
        if sp_pac != sp_pain:
            a, b = sp_pac - sp_pain, sp_pain - sp_pac
            out(t, "painel_sem_placar", f"{sum(a.values())} só no pacote {list(a)[:3]} | {sum(b.values())} só no painel {list(b)[:3]}")
        if e["j"] != len(com):
            out(t, "painel_n_jogos", f"pacote {len(com)} com placar (+{len(sem)} sem) | painel j={e['j']}")
        g = sum(num(x["gols_mandante"]) + num(x["gols_visitante"]) for x in com)
        if e["g"] != g:
            out(t, "painel_gols", f"pacote {g} | painel {e['g']}")
        # --- classificação
        pac_tab = {}
        for x in cf.get(t, []):
            pac_tab.setdefault(cl(x["clube"]), x)
        if not cf.get(t):
            for pos, c in ((1, camp), (2, vice)):
                if c:
                    pac_tab[c] = {"posicao": str(pos), "clube": c, "jogos": "", "vitorias": "", "empates": "", "derrotas": "", "gols_pro": "",
                                  "gols_contra": "", "pontos": "", "situacao": "", "observacao": ""}
        pain_tab = {x[0]: x for x in tab}
        nc = {c for c, x in pac_tab.items() if NAO_CONTA.match(x.get("observacao") or "")}
        for c in sorted(set(pac_tab) - set(pain_tab) - nc, key=str):
            out(t, "painel_tab_falta", f"{c} (pos {pac_tab[c]['posicao']}) no pacote e fora da tabela do painel")
        for c in sorted(set(pain_tab) - set(pac_tab), key=str):
            x = pain_tab[c]
            if x[1] is None:   # D-38: jogou e está fora da classificação final do pacote
                conta["D-38 (jogou, fora da classificação)"] += 1
                out(t, "info_D38", f"{c}: jogou e está fora da classificação final do pacote; painel lista embaixo (D-38)")
            else:
                out(t, "painel_tab_sobra", f"{c} (pos {x[1]}) no painel e fora da classificação do pacote")
        pv = e.get("pv") or 0
        pe, pd = e.get("pe", 1), e.get("pd", 0)
        for c in set(pac_tab) & set(pain_tab):
            x, y = pac_tab[c], pain_tab[c]
            if pos_carga(x) != y[1]:
                out(t, "painel_posicao", f"{c}: pacote {x['posicao']} | painel {y[1]}")
            if x.get("jogos") not in (None, ""):
                pac_n = [num(x[k]) for k in ("jogos", "vitorias", "empates", "derrotas", "gols_pro", "gols_contra")]
                pain_n = y[2:8]
                if [n or 0 for n in pac_n] != pain_n:
                    out(t, "painel_numeros", f"{c}: pacote J V E D GP GC {pac_n} | painel {pain_n}")
            if x.get("pontos") not in (None, "") and pv:
                pts = y[9] if len(y) > 10 and y[10] == 1 and y[9] is not None else pv * y[3] + pe * y[4] + pd * y[5] + y[8]
                if pts != num(x["pontos"]):
                    out(t, "painel_pontos", f"{c}: pacote {x['pontos']} | painel {pts}")
        rb = sorted({cl(x["clube"]) for x in cf.get(t, []) if x.get("situacao") == "rebaixado"}, key=str)
        if sorted(e.get("rb") or [], key=str) != rb:
            out(t, "painel_rebaixados", f"pacote {rb} | painel {e.get('rb')}")
        for x in cf.get(t, []):
            if pos_carga(x) is None and x.get("situacao") == "rebaixado":
                conta["rebaixado sem posição"] += 1
                out(t, "info_rb_sem_pos", f"{cl(x['clube'])}: pacote posicao={x['posicao']!r} obs={(x.get('observacao') or '')[:60]!r} | painel pos={pain_tab.get(cl(x['clube']), [None, 'FORA'])[1]!r} terceiro={ed.get('terceiro')!r}")
        if tem_acesso and e.get("ac") is not None:
            ac = sorted({cl(x["clube"]) for x in cf.get(t, []) if x.get("situacao") in ("acesso", "campeao")}, key=str)
            if sorted(e["ac"]) != ac:
                out(t, "painel_acesso", f"pacote {ac} | painel {e['ac']}")
        # --- artilheiros (lista oficial: 10 primeiros, gols desc, jogador)
        a = sorted(art.get(t, []), key=lambda z: (-z[2], z[0]))[:10]
        b = e.get("artof") or []
        if sorted(map(tuple, a)) != sorted(map(tuple, b)):
            # empate na 10ª posição pode trocar quem entra; compara só os que têm mais gols que o 10º
            if len(a) == 10 and a[-1][2] == b[-1][2] if b else False:
                lim = a[-1][2]
                if sorted(tuple(z) for z in a if z[2] > lim) == sorted(tuple(z) for z in b if z[2] > lim):
                    continue
            out(t, "painel_artilheiros", f"pacote {a[:3]} | painel {b[:3]}")


CAMPOS = {
    "edicao": "temporada, ano_inicio, ano_fim, nome_oficial, num_clubes, pv, pe, pd, formato, campeão, vice, co, fontes, observação, oficial",
    "partida": "temporada, fase, grupo, rodada, data, mandante, visitante, gm, gv, hora, pen_m, pen_v, especial, estádio, cidade, público, gols_texto, fonte, fonte_id, obs, árbitro",
}


def main():
    no_banco = {s for (s,) in db.execute("SELECT slug FROM competicao")}
    slugs = sys.argv[1:] or [x.strip() for x in open(SCRATCH / "slugs.txt", encoding="utf-8") if x.strip()]
    linhas = []
    conta = Counter()
    for slug in slugs:
        comp, E, cl, por_fase = esperado(slug)
        esperado_nomes[slug] = set(E["clube_nome"])
        B = banco(slug)
        det = []
        def out(t, item, txt_):
            det.append((t, item, txt_))
        for tabela in sorted(set(E) | set(B)):
            if tabela == "edicao_chave":
                for k in B[tabela]:
                    out(k[0], "banco_edicao_chave", f"chave {k[1]} diferente da temporada")
                continue
            a, b = E[tabela] - B[tabela], B[tabela] - E[tabela]
            if not a and not b:
                continue
            # agrupa por temporada (1º campo; no cadastro de nomes, sem temporada)
            por = defaultdict(lambda: [[], []])
            for k, n in a.items():
                por[k[0] if tabela != "clube_nome" else "-"][0] += [k] * n
            for k, n in b.items():
                por[k[0] if tabela != "clube_nome" else "-"][1] += [k] * n
            for t, (sa, sb) in por.items():
                # mostra, para cada linha, o par mais parecido (mesma chave de jogo) e os campos que mudaram
                if tabela in ("partida", "edicao", "classificacao_final", "artilheiro", "fase"):
                    nk = {"partida": 9, "edicao": 1, "classificacao_final": 2, "artilheiro": 2, "fase": 2}[tabela]
                    bb = defaultdict(list)
                    for k in sb:
                        bb[k[:nk] if tabela != "partida" else k[:9]].append(k)
                    for k in sa:
                        par = bb.get(k[:nk])
                        if par:
                            o = par.pop(0)
                            sb.remove(o)
                            difs = [(i, k[i], o[i]) for i in range(len(k)) if k[i] != o[i]]
                            out(t, f"banco_{tabela}_campo", f"{k[:nk]} campos {difs}")
                        else:
                            out(t, f"banco_{tabela}_falta", f"só no pacote: {k}")
                    for o in sb:
                        out(t, f"banco_{tabela}_sobra", f"só no banco: {o}")
                else:
                    for k in sa:
                        out(t, f"banco_{tabela}_falta", f"só no pacote: {k}")
                    for o in sb:
                        out(t, f"banco_{tabela}_sobra", f"só no banco: {o}")
        if cl.sem:
            out("-", "pacote_nome_sem_clube", f"nomes do pacote que não casam com um clube: {dict(cl.sem)}")
        # datas vazias e conjunto de datas (pacote x banco): já cobertos em partida; conta as vazias por edição
        vaz_p = Counter(r["temporada"] for r in ler(slug, "partidas.csv") if not r.get("data"))
        vaz_b = Counter(t for (t, d) in db.execute("""SELECT e.temporada, p.data FROM partida p JOIN edicao e USING (edicao_id)
                                                      JOIN competicao c USING (competicao_id) WHERE c.slug = ?""", (slug,)) if not d)
        for t in set(vaz_p) | set(vaz_b):
            if vaz_p[t] != vaz_b[t]:
                out(t, "banco_datas_vazias", f"pacote {vaz_p[t]} | banco {vaz_b[t]}")
        P = painel(slug)
        if P is None:
            out("-", "info_sem_painel", "competição no banco e fora do painel (não está em LIBERADAS)")
        else:
            comparar_painel(slug, comp, cl, P, out, conta)
        with open(DET / f"{slug}.txt", "w", encoding="utf-8") as f:
            for t, item, x in sorted(det, key=lambda z: (z[1], str(z[0]))):
                f.write(f"{t}\t{item}\t{x}\n")
        agg = defaultdict(list)
        for t, item, x in det:
            agg[(t, item)].append(x)
        for (t, item), xs in sorted(agg.items(), key=lambda z: (z[0][1], str(z[0][0]))):
            linhas.append([slug, t, item, len(xs), xs[0][:300]])
        n = Counter(item for _, item, _ in det if not item.startswith("info"))
        print(f"{slug}: {sum(n.values())} diferenças {dict(n) if n else ''}")
    # cadastro dos clubes (regiao, cidade, observação) contra a simulação da ordem de carga
    exp = {}   # RC6/T5: cadastro dos clubes fora desta conferência
    for (nome, pais_c), (reg, cid, obs, de) in sorted(exp.items(), key=lambda z: (z[0][0], z[0][1] or "")):
        r = db.execute("SELECT c.regiao, c.cidade, c.observacao FROM clube c LEFT JOIN pais p USING (pais_id) WHERE c.nome = ? AND (p.codigo = ? OR c.pais_id IS NULL)",
                       (nome, pais_c)).fetchone()
        if r is None:
            usado = any(r_.get("clube") == nome or r_.get("mandante") == nome or r_.get("visitante") == nome or r_.get("campeao") == nome or r_.get("vice") == nome
                        for s_ in de for f_ in ("partidas.csv", "classificacao_final.csv", "edicoes.csv", "artilheiros.csv", "tabelas_publicadas.csv") for r_ in ler(s_, f_))
            linhas.append(["(cadastro)", "-", "banco_clube_falta" if usado else "info_clube_orfao", 1,
                           f"{nome} ({pais_c}) de {sorted(de)} não está no banco" + ("" if usado else " (nenhum arquivo do pacote usa o nome: a carga apaga clube órfão, RC4-020)")])
            continue
        difs = [(k, e_, b_) for k, e_, b_ in zip(("regiao", "cidade", "observacao"), (reg, cid, obs), r) if e_ is not None and e_ != b_]
        if difs:
            linhas.append(["(cadastro)", "-", "banco_clube_campo", 1, f"{nome} ({pais_c}) de {sorted(de)}: {difs}"[:300]])
    # cadastro: o mesmo clube com valores diferentes em pacotes diferentes (a carga fica com um deles)
    with open(SAIDA, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["competicao", "temporada", "item", "n", "exemplo"])
        w.writerows(linhas)
    print("contas:", dict(conta))
    print("resumo:", SAIDA, len(linhas), "linhas")


if __name__ == "__main__":
    main()
