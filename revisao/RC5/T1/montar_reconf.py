"""Monta SCRATCH/RC5/reconf_T1.csv e novos_T1.csv a partir de:
- revisao/RC5/T1/resumo_carga.csv (pacote x banco x painel em bloco, pacote_banco_painel.py)
- revisao/RC5/T1/altos_saida.txt (os 112 altos, um a um, altos.py)
python revisao/RC5/T1/montar_reconf.py <SCRATCH>"""
import csv
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
SCR = Path(sys.argv[1])
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from q import temporadas, P, db  # noqa: E402

ent = list(csv.DictReader(open(SCR / "RC5" / "corrigidos_T1.csv", encoding="utf-8")))
no_banco = {s for (s,) in db.execute("SELECT slug FROM competicao")}
FORA = {"cro-1", "civ-1", "qat-1", "nca-1"}
# diferenças do bloco (fora as informativas)
dif = {}
for r in csv.DictReader(open(AQUI / "resumo_carga.csv", encoding="utf-8")):
    if not r["item"].startswith("info") and r["competicao"] != "(cadastro)" and not (r["competicao"] == "van-1" and r["item"] == "banco_clube_nome_falta"):   # os 3 órfãos
        dif.setdefault(r["competicao"], []).append(r)
altos = {}
cur = None
for ln in open(AQUI / "altos_saida.txt", encoding="utf-8"):
    if not ln.startswith("   "):
        cur = ln.split("\t")[0]
        altos[cur] = []
    else:
        altos[cur].append(ln.strip()[3:].strip())

O_QUE = {"A": "campeão, vice, co-campeões, 3º e nota", "B": "classificação (posição, clube, J V E D GP GC, pontos, ajuste, situação, obs)",
         "C": "jogos (data, clubes, placar, pênaltis, resultado especial, fase, grupo, obs) e datas vazias",
         "D": "artilheiros e autores dos gols", "E": "cadastro do clube (nome, país, cidade, região, obs), nomes da fonte e o clube em jogos e tabelas",
         "F": "fases, grupos, nomes e nota da edição"}

ESPECIAL = {
    "RSA1-006": ("aberto", "RECONF 11/12: banco e painel iguais ao pacote (Royal AM 2024/25 16º, 0 J, 0 pts, situação vazia, obs 'excluído do campeonato; "
                 "todos os seus resultados anulados' só em classificacao_final.observacao); mas o painel não mostra observação de linha da classificação "
                 "e o site segue como no achado: Royal AM último da tabela com 0 J e sem explicação (nota da edição vazia). Falta o painel: T1-N02. no ar: sim"),
    "CL4-007": ("corrigido", "RECONF 11/12: banco e painel iguais ao pacote; um cadastro 'Ferroviário do Recife' (PE, Recife) com bra-pe-1 1955-1998 (686 jogos) e "
                "Série B 1971-1972 (14 jogos); 'Ferroviário Recife' não existe no banco; site = painel. no ar: não"),
    "CL4-010": ("corrigido", "RECONF 11/12: banco e painel iguais ao pacote; 'AA Cabofriense' (Cabo Frio) com Carioca 1987-1999 (145 jogos), Série C 1988 e "
                "Série B 1989; o Carioca 1999 nele segue no BR3-N01 (pacote); site = painel. no ar: não"),
    "CL4-011": ("corrigido", "RECONF 11/12: banco e painel iguais ao pacote; 'Barra FC' (Teresópolis) com Carioca 1995 (1 jogo) e Série C 1995 (10); "
                "'Barra-RJ' não existe; site = painel. no ar: não"),
    "CL4-014": ("corrigido", "RECONF 11/12: banco e painel iguais ao pacote; um cadastro 'Omonia Nicosia' (CYP) com cyp-1 1953-2025 (1873 jogos) e gre-1 1972/73 "
                "(34); site = painel. no ar: não"),
    "CL4-015": ("corrigido", "RECONF 11/12: banco e painel iguais ao pacote; um cadastro 'DFC Praga' (CZE) com ger-1 1902/03 (3 jogos) e tch-1 1925-1935/36 (57); "
                "'DFC Prag' não existe; site = painel. no ar: não"),
    "CL4-035": ("corrigido", "RECONF 11/12: escudos no painel para todos os clubes com nome do ogol no clubes.csv: hai 15/15, jam 34/34, pan 19/19, sur 28/28, "
                "tri 21/21, cuw 13/13, can 10/10 (os sem ogol seguem sem escudo); banco e painel iguais ao pacote; site = painel. no ar: não"),
    "UY-003": ("corrigido", "RECONF 11/12: banco e painel iguais ao pacote; 1948 sem campeão e sem vice no banco; painel sem pódio, nota 'Sem campeão: campeonato "
               "abandonado na 10ª rodada...' (RC4-019 feito); site = painel. no ar: não"),
    "UY-008": ("corrigido", "RECONF 11/12: banco e painel iguais ao pacote; 1947 campeão Nacional, vice vazio no banco; painel só o campeão, nota 'Sem vice: o "
               "triangular pelo 2º lugar não terminou (D-22 c).' (RC4-019 feito); site = painel. no ar: não"),
    "JPN1-003": ("corrigido", "RECONF 11/12: banco e painel iguais ao pacote; 2026 com oficial=0 e 200 jogos no banco; painel lê a coluna: edição 'nof', sem "
                 "campeão, nota 'Edição não oficial: torneio especial...'; site = painel. no ar: não"),
    "MEX1-011": ("corrigido", "RECONF 11/12: banco e painel iguais ao pacote; Atlante e Necaxa um cadastro cada, com clube.observacao da cidade de cada época; "
                 "o painel (mex-1) traz 'uf_epoca' em Títulos por estado (Atlante: Cancún do Apertura 2007 a 2020); site = painel. no ar: não"),
}
EXTRA = {   # complemento de nota para corrigidos com detalhe de tela
    "BOL1-005": "a nota da FBF está só em classificacao_final.observacao (linha do Litoral); o painel não mostra observação de linha (T1-N02)",
    "BRPA1-001": "a nota da edição sai vazia no painel porque todos os trechos citam fonte (FONTE_NA_NOTA, de propósito)",
    "BRAL1-001": "'jogos incompletos' está na observação (formato 'pontos corridos'); nota do painel 'Jogos incompletos: só o 1º turno.'",
    "NOR1-002": "(nor-1 1987 tem 33 jogos com pênaltis que a aba Jogos não mostra: T1-N01, fora deste achado)",
    "A2-009": "(bra-sp-2 2001 tem 61 jogos com pênaltis que a aba Jogos não mostra: T1-N01, fora deste achado)",
}


def slugs_de(comp):
    return [s for s in re.findall(r"[a-z]{3}-[a-z0-9-]+?(?=[;,)\s]|$)", comp + " ") if s in no_banco or s in FORA or s.startswith("bra-")]


def edicoes_de(slug, ed):
    ts = temporadas(slug)
    anos = set(re.findall(r"\d{4}(?:/\d{2,4})?", ed))
    achadas = [t for t in ts if any(t == a or t.startswith(a + " ") or t.startswith(a) and a.find("/") > 0 for a in anos)]
    if not achadas:
        achadas = [t for t in ts if t[:4] in {a[:4] for a in anos}]
    for a, b in re.findall(r"(\d{4})(?:/\d{2,4})?\s*(?:-|a|até)\s*(\d{4})", ed):   # intervalo "1927-1975", "1943/44-2001/02", "2002 a 2025"
        achadas += [t for t in ts if a <= t[:4] <= b and t not in achadas]
    return sorted(achadas, key=ts.index)


saida = []
for r in ent:
    i = r["id"]
    if i in ESPECIAL:
        saida.append([i, *ESPECIAL[i]])
        continue
    ss = slugs_de(r["competicao"]) or (["tah-1", "ncl-1", "fij-1", "png-1", "sol-1", "van-1", "cok-1"] if "varias" in r["competicao"] else [])
    fora = [s for s in ss if s in FORA]
    if fora:
        saida.append([i, "corrigido", f"RECONF 11/12: {', '.join(fora)} fora do banco; fica como está. no ar: não"])
        continue
    letras = sorted(set(re.findall(r"(?:^|[/ ])([A-F])(?=[ /]|$)", r["item"])) | {r["item"][:1]})
    oq = "; ".join(O_QUE[x] for x in letras if x in O_QUE)
    partes = []
    problema = []
    for s in ss:
        if s in ("bra-serie-a", "bra-serie-b"):
            continue
        eds = edicoes_de(s, r["edicao"])
        lbl = (", ".join(eds[:4]) + (f" e mais {len(eds) - 4}" if len(eds) > 4 else "")) if eds else "todas as edições"
        partes.append(f"{s} {lbl}")
        for d in dif.get(s, []):
            if d["temporada"] in eds or d["temporada"] == "-" and not eds:
                problema.append(f"{s} {d['temporada']} {d['item']}")
    alvo = "; ".join(partes) if partes else r["competicao"]
    base = f"RECONF 11/12: banco e painel iguais ao pacote ({oq}: {alvo})"
    if i in altos:
        oks = "; ".join(altos[i])
        base += f"; sugestão conferida um a um ({len(altos[i])} conferências OK, revisao/RC5/T1/altos_saida.txt): " + (oks if len(oks) <= 320 else oks[:317] + "...")
    if i in EXTRA:
        base += "; " + EXTRA[i]
    if problema and i not in EXTRA:
        base += "; diferença no bloco: " + ", ".join(problema)
    saida.append([i, "corrigido", base + "; site = painel. no ar: não"])

with open(SCR / "RC5" / "reconf_T1.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(saida)

novos = [
    ["T1-N01", "nor-1; bra-sp-2", "C pênaltis na aba Jogos (edições de pontos corridos)", "nor-1 1987; bra-sp-2 2001", "",
     "Aba Jogos (Por campeonato e Por clube): os empates decididos nos pênaltis aparecem só como empate, sem os pênaltis: nor-1 1987 (33 jogos, "
     "ex.: Vålerenga 0-0 Tromsø, pên. 3-2; Kongsvinger 2-2 Vålerenga, pên. 4-2) e bra-sp-2 2001 (61 jogos, ex.: Juventus-SP 0-0 América-SP, pên. 3-4; "
     "Rio Preto 1-1 Nacional-SP, pên. 2-3). No banco os pênaltis estão (partida.penaltis_mandante/visitante = pacote); o 7º campo do jogo falta em "
     "painel/dados/nor-1.js e bra-sp-2.js nessas edições.",
     "Pacote e banco têm os pênaltis desses 94 jogos (revisao/RC5/T1/pacote_banco_painel.py: painel_jogos só nessas 2 edições de 100 competições); "
     "o painel só lê os pênaltis de fato_partida_nacional_historica: nas edições 'modernas' (tabela rodada a rodada) os jogos vêm de fato_partida, que "
     "não tem as colunas, e nunca entram em pen{} (o CB-009 pôs os pênaltis só nas outras) | SUGESTÃO: levar penaltis_mandante/visitante para "
     "fato_partida e pôr o 7º campo também nos jogos das edições de pontos corridos (2001 e 1987 davam ponto extra ao vencedor dos pênaltis; os pontos "
     "já estão certos pelo ajuste); fonte: data/coleta/nor-1/pacote/partidas.csv e data/coleta/bra-sp-2/pacote/partidas.csv; mexer em: "
     "gerar_dashboard_v2.py, abrir() (CREATE TABLE fato_partida) e edicoes_detalhe() (laço de fato_partida)",
     "pacote nor-1 e bra-sp-2 (partidas.csv); db/futebol.db; painel/dados/nor-1.js e bra-sp-2.js", "baixa", "banco-painel", "aberto"],
    ["T1-N02", "rsa-1 (e todas)", "B observação da linha da classificação", "rsa-1 2024/25", "Royal AM",
     "rsa-1 2024/25: Royal AM 16º com 0 J e 0 pts, sem situação e sem nenhuma explicação na tela (nota da edição vazia); a observação 'Royal AM "
     "excluído do campeonato; todos os seus resultados anulados' está só no banco (classificacao_final.observacao).",
     "O painel não leva classificacao_final.observacao para a tela (só usa para a D-21); o pacote e o banco têm a observação pedida no RSA1-006 "
     "(RECONF 10/12: 'o painel tem de mostrar a observação'); 8.565 linhas do banco têm observação (ex.: BOL1-005 nota da FBF no vice de 1968; "
     "CYP1-004 'retirou-se'/'fundiu-se'; SCO1-004 liquidação do Rangers) | SUGESTÃO: mostrar a observação da linha na Classificação (dica ⓘ, como a "
     "dos jogos sem placar) ou, ao menos, a do clube sem jogos (RSA1-006); fonte: data/coleta/rsa-1/pacote/classificacao_final.csv (2024/25); "
     "mexer em: gerar_dashboard_v2.py edicoes_detalhe() (tab) e painel (tabela da Classificação)",
     "data/coleta/rsa-1/pacote/classificacao_final.csv; db/futebol.db; painel/dados/rsa-1.js", "baixa", "banco-painel", "aberto"],
]
with open(SCR / "RC5" / "novos_T1.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"])
    w.writerows(novos)
from collections import Counter
print(len(saida), Counter(x[1] for x in saida))
