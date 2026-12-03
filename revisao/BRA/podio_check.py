"""Campeão e vice do banco (só leitura) x Futebol Nacional (resumo), e a ordem da última fase de liga x a classificação final.
Uso: python -I revisao/BRA/podio_check.py <slug> [...]"""
import json, re, sqlite3, sys, unicodedata
from collections import defaultdict
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
AQUI = Path(__file__).resolve().parent
c = sqlite3.connect("file:db/futebol.db?mode=ro", uri=True)
nome = dict(c.execute("select clube_id, nome from clube"))
MANUAL = {"bra-mg-1": {"Palestra Itália": "Cruzeiro", "Palestra Mineiro": "Cruzeiro", "Atlético": "Atlético-MG", "América": "América-MG",
                       "Democrata(GV)": "Democrata-GV", "Democrata(SL)": "Democrata-SL", "Villa Nova": "Villa Nova-MG", "Yale": "Yale-MG",
                       "Palmeiras": "Palmeiras-MG", "Sete de Setembro": "Sete de Setembro-MG"},
          "bra-rs-1": {"9º Regimento": "Farroupilha", "Floriano": "Novo Hamburgo", "Guarany(B)": "Guarany de Bagé", "Brasil": "Brasil de Pelotas",
                       "Riograndense": "FC Riograndense", "Riograndense(SM)": "Riograndense", "Guarani(A)": "Guarani de Alegrete",
                       "Guarany(CS)": "Guarany (Cachoeira do Sul)", "São Paulo": "São Paulo-RS", "Americano": "Americano-RS",
                       "Cruzeiro": "Cruzeiro-RS", "ULBRA": "Canoas", "Esportivo": "Esportivo-RS", "Ypiranga": "Ypiranga-RS"},
          "bra-pr-1": {"Athletico": "Athletico-PR", "Operário": "Operário-PR", "Operário SC": "Operário-PR", "Operário FC": "Operário-PR",
                       "Ferroviário": "Ferroviário-PR", "Guarani": "Guarani-PR", "Britannia FC": "Britânia", "Internacional FC": "Internacional-PR",
                       "Savóia": "Água Verde", "Colorado": "Colorado-PR", "Pinheiros": "Pinheiros-PR", "J Malucelli": "J.Malucelli",
                       "GEM Grêmio Maringá": "Grêmio Maringá", "Grêmio Maringá¹": "Grêmio Maringá", "Cascavel": "FC Cascavel",
                       "Londrina FR": "Londrina", "Londrina FC": "Londrina", "AE Jacarezinho": "Jacarezinho", "CAMA": "Monte Alegre",
                       "Comercial": "Comercial-PR", "Elite": "Elite-PR"},
          "bra-rj-1": {"America": "América-RJ", "Botafogo FC": "Botafogo", "Vasco da Gama": "Vasco", "Paysandu": "Paysandu-RJ",
                       "São Cristóvão AC": "São Cristóvão", "Madureira AC": "Madureira", "SC Americano": "SC Americano-RJ",
                       "Americano": "Americano-RJ", "Sampaio Corrêa": "Sampaio Corrêa-RJ", "Boavista": "Boavista-RJ"}}


def k(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)


def aliases(slug):
    t = (AQUI / f"fn_comparar_{slug}.txt").read_text(encoding="utf-8").split("ALIASES\n", 1)[1]
    a = dict(l.split(" -> ") for l in t.splitlines() if " -> " in l)
    a.update(MANUAL.get(slug, {}))
    return a


def main(slug):
    al = aliases(slug)
    fn = {r["t"]: r for r in []}
    res = json.loads((AQUI / "fn_resumo.json").read_text(encoding="utf-8"))[slug]["edicoes"]
    sys.path.insert(0, str(AQUI))
    from fn_temporada import temporada
    fnr = {temporada(slug, r["temporada"]): r for r in res}
    eds = c.execute("select edicao_id, temporada, campeao_id, vice_id, pontos_vitoria from edicao e join competicao k using(competicao_id) where slug=? order by ano_inicio, edicao_id", (slug,)).fetchall()
    for eid, t, camp, vice, pv in eds:
        cos = [nome[x] for (x,) in c.execute("select clube_id from edicao_co_campeao where edicao_id=?", (eid,))]
        r = fnr.get(t)
        msg = []
        if r:
            fc = [al.get(x.strip(), x.strip()) for x in re.split(r"\s{2,}|\(\*\)", r["campeao"].replace("(*) Dividido", "")) if x.strip()]
            fv = r["vice"].replace("(*) Dividido", "").strip()
            if k(fc[0]) != k(nome.get(camp)) and not any(k(x) == k(nome.get(camp)) for x in fc):
                msg.append(f"CAMPEÃO banco={nome.get(camp)} FN={r['campeao']}")
            if fv and fv != "-" and not cos:
                fvm = al.get(fv, fv)
                if k(fvm) != k(nome.get(vice)) and k(nome.get(vice) or "") not in k(fv):
                    msg.append(f"VICE banco={nome.get(vice)} FN={fv}")
        # última fase de liga (a de jogo mais tardio, se for liga com 3+ clubes)
        fases = c.execute("select fase_id, nome, tipo from fase where edicao_id=?", (eid,)).fetchall()
        ult = None
        for fid, fnm, tp in fases:
            if fnm.startswith("Desempate") or "rebaixamento" in fnm.lower():
                continue
            d = c.execute("select max(data) from partida where edicao_id=? and fase_id=? and data not like '0000%'", (eid, fid)).fetchone()[0]
            if d and (ult is None or d > ult[0]):
                ult = (d, fid, fnm, tp)
        if ult and ult[3] == "liga":
            tab = defaultdict(lambda: [0, 0, 0, 0])
            for m, v, gm, gv in c.execute("select mandante_id, visitante_id, gols_mandante, gols_visitante from partida where edicao_id=? and fase_id=? and gols_mandante is not null", (eid, ult[1])):
                for a, b, ga, gb in ((m, v, gm, gv), (v, m, gv, gm)):
                    tab[a][0] += pv if ga > gb else 1 if ga == gb else 0
                    tab[a][1] += ga > gb; tab[a][2] += ga - gb; tab[a][3] += ga
            if 3 <= len(tab) <= 12:
                ordem_fase = sorted(tab, key=lambda x: (-tab[x][0], -tab[x][1], -tab[x][2], -tab[x][3]))
                pos = dict(c.execute("select clube_id, posicao from classificacao_final where edicao_id=?", (eid,)))
                ordem_cf = sorted(tab, key=lambda x: pos.get(x, 999))
                if ordem_fase[1] != ordem_cf[1] and camp in tab:
                    msg.append(f"ÚLTIMA FASE '{ult[2]}' 2º={nome[ordem_fase[1]]} ({tab[ordem_fase[1]][0]} pts), na classificação o 2º dela é {nome[ordem_cf[1]]}; ordem da fase: {[nome[x] for x in ordem_fase]}")
        if msg:
            print(slug, t, " || ".join(msg))


if __name__ == "__main__":
    for s in sys.argv[1:]:
        main(s)
