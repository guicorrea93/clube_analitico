"""RC6 (AS9): jpn-1 1977-1979 (5e73b3118): o vencedor dos pênaltis deduzido da tabela final é mesmo o único possível?
Da tabela (observação da classificação final): vitórias e derrotas nos pênaltis; confere 4V+2PV+1PD = pontos. Cada empate é uma aresta a
orientar (vencedor); viabilidade por fluxo máximo. Para cada empate testa as duas orientações. Só leitura.
Uso: python -I revisao/RC6/AS9/jpn_penaltis_1977.py   Saída: revisao/RC6/AS9/jpn_penaltis_1977.txt
"""
import collections, csv, io, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]


def ler(a):
    r = subprocess.run(["git", "show", f"5e73b3118:data/coleta/jpn-1/pacote/{a}.csv"], cwd=RAIZ, capture_output=True)
    return list(csv.DictReader(io.StringIO(r.stdout.decode("utf-8-sig"))))


def viavel(jogos, pw, fixo):
    """jogos: lista (a, b); pw: vitórias nos pênaltis por clube; fixo: {i: vencedor}. Fluxo: fonte->jogo(1)->clube->sumidouro(pw)."""
    need = dict(pw)
    livres = []
    for i, (a, b) in enumerate(jogos):
        if i in fixo:
            need[fixo[i]] -= 1
        else:
            livres.append((a, b))
    if any(v < 0 for v in need.values()):
        return False
    # emparelhamento bipartido com capacidades (cada jogo dá 1 vitória a a ou b)
    cap = dict(need)
    dono = {}  # jogo -> clube
    porclube = collections.defaultdict(list)

    def tenta(j, vis):
        for c in livres[j]:
            if c in vis:
                continue
            vis.add(c)
            if len(porclube[c]) < cap[c]:
                porclube[c].append(j); dono[j] = c
                return True
            for k in list(porclube[c]):
                if tenta(k, vis):
                    porclube[c].remove(k); porclube[c].append(j); dono[j] = c
                    return True
        return False
    for j in range(len(livres)):
        if not tenta(j, set()):
            return False
    return sum(need.values()) == len(livres)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    par, cla = ler("partidas"), ler("classificacao_final")
    o = []
    for t in ("1977", "1978", "1979"):
        pw, pl = {}, {}
        for c in cla:
            if c["temporada"] == t:
                m = re.search(r"vitórias nos pênaltis: (\d+), derrotas nos pênaltis: (\d+)", c["observacao"])
                pw[c["clube"]], pl[c["clube"]] = int(m.group(1)), int(m.group(2))
                V, E, P = int(c["vitorias"]), int(c["empates"]), int(c["pontos"])
                if pw[c["clube"]] + pl[c["clube"]] != E or 4 * V + 2 * pw[c["clube"]] + pl[c["clube"]] != P:
                    print("tabela não fecha:", t, c["clube"], V, E, P, pw[c["clube"]], pl[c["clube"]])
        emp = [p for p in par if p["temporada"] == t and p["gols_mandante"] == p["gols_visitante"]]
        jogos = [(p["mandante"], p["visitante"]) for p in emp]
        o.append(f"== {t}: empates {len(emp)}; vitórias nos pênaltis pela tabela {sum(pw.values())}; derrotas {sum(pl.values())};"
                 f" negativos {[c for c in pw if pw[c] < 0 or pl[c] < 0]}; viável {viavel(jogos, pw, {})}")
        unicos, ded, erros = 0, 0, []
        for i, p in enumerate(emp):
            va, vb = viavel(jogos, pw, {i: p["mandante"]}), viavel(jogos, pw, {i: p["visitante"]})
            m = re.match(r"(.+?) venceu nos pênaltis \(placar da disputa desconhecido", p["observacao"])
            if m:
                ded += 1
            if va != vb:
                unicos += 1
                w = p["mandante"] if va else p["visitante"]
                if not m:
                    erros.append(f"   único sem observação: {p['id']} {p['mandante']} x {p['visitante']} -> {w}")
                elif m.group(1) != w:
                    erros.append(f"   DIVERGE: {p['id']} pacote {m.group(1)}, só é possível {w}")
            elif m:
                erros.append(f"   deduzido sem ser único: {p['id']} {p['mandante']} x {p['visitante']} ({m.group(1)})")
        o.append(f"   empates com vencedor único: {unicos}; deduzidos no pacote: {ded}")
        o.extend(erros or ["   todos os deduzidos são os únicos possíveis e batem com o pacote"])
    txt = "\n".join(o)
    (Path(__file__).parent / "jpn_penaltis_1977.txt").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
