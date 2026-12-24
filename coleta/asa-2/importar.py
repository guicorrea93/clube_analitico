"""Segunda Divisão Samoano-Americana (asa-2): a Division 2 da FFAS Senior League, a única 2ª divisão nacional que a Samoa
Americana teve (2012 a 2015; antes de 2012 e desde 2016, a FFAS National League, uma liga só). Grava o pacote em
data/coleta/asa-2/pacote/ e o relatório em docs/coleta/asa-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Samoa Americana, Tonga, Tuvalu e Kiribati"):
- as 4 edições, 2012 a 2015, todas pela RSSSF (as páginas da asa-1, copiadas para data/coleta/asa-2/rsssf/);
- 2012 e 2013 completas; 2014 e 2015 com "jogos incompletos" (2014: faltam as rodadas 7 a 9; 2015: só as rodadas 1 a 4
  e um jogo de 07/11);
- o playoff de acesso de 2013 (Vaiala Tongan 3-1 Black Roses, o 2º da Divisão 2 contra o 7º da Divisão 1, "[Dec 14?]")
  entra como fase da asa-2 ("Desempate da promoção (contra a 1ª divisão)"); o de 2012 (FC SKBC e Taputimu Youth contra
  Pago Youth B e Kiwi Soccers, sem placar conhecido) fica só na observação;
- clubes como na asa-1 (coleta/asa-1/clubes_asa.py): times B à parte (Lion Heart B, Vaiala Tongan B); nenhum clube novo.

Decisões da coleta (sem recomendação na pesquisa; a opção mais conservadora):
- 2015: os dois jogos jogados pelo Tafuna Jets (3-0 no Black Roses, 2-3 para o Green Bay) foram anulados com a exclusão
  dele (a tabela da página não os conta): "n/p", com o placar de campo na observação; os dois W.O. do Tafuna Jets ("n/p"
  na página) entram como "n/p" com a nota;
- "bt"/"lt" (só o vencedor, sem placar) = vitória sem placar ("vit_m"/"vit_v", revisão de 23/12), como na tuv-1 e na fij-copa;
- 2014 e 2015: a classificação final é a da página (2014: os números só dos 3 primeiros; 2015: os pontos só dos 2
  primeiros); as tabelas do meio da temporada (2014 depois da 6ª rodada, 2015 depois da 4ª) ficam fora das tabelas
  publicadas, mas são conferidas com os jogos;
- 2015: o jogo de 07/11 (Black Roses bt Pago Youth, depois da tabela da 4ª rodada) fica sem rodada.

Fora: a Divisão 1 (asa-1), a President's Cup (asa-copa) e o "Shield"/"Cup Match" (troféu de desafio dentro da liga: a nota
sai, como na asa-1).

Uso: python coleta/asa-2/importar.py
"""
from __future__ import annotations

import csv
import importlib.util
import json
import re
import shutil
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import rsssf_oce  # noqa: E402

_spec = importlib.util.spec_from_file_location("clubes_asa", AQUI.parent / "asa-1" / "clubes_asa.py")
clubes_asa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clubes_asa)

SLUG = "asa-2"
PASTA = RAIZ / "data" / "coleta" / SLUG
PACOTE = PASTA / "pacote"
RSSSF = PASTA / "rsssf"
LIGA = RAIZ / "data" / "coleta" / "asa-1" / "rsssf"
RELATORIO = RAIZ / "docs" / "coleta" / f"{SLUG}.md"
UNICA = "Fase única"
PLAYOFF = "Desempate da promoção (contra a 1ª divisão)"
PAGINAS = ["amsamoa2012", "amsamoa2013", "amsamoa2014", "amsamoa2015", "amsamoa2016"]

# ano -> trechos (página, linha inicial, linha final, fase), em linhas de rsssf_oce.texto (1 = a primeira)
TRECHOS = {2012: [("amsamoa2012", 148, 262, UNICA)],
           2013: [("amsamoa2013", 117, 167, UNICA), ("amsamoa2013", 99, 104, PLAYOFF)],
           2014: [("amsamoa2014", 92, 150, UNICA)],
           2015: [("amsamoa2015", 96, 146, UNICA)]}
NUM_CLUBES = {2012: 8, 2013: 6, 2014: 6, 2015: 5}
ESPERADOS = {2012: 56, 2013: 16, 2014: 30, 2015: None}   # 2015: o formato da 2ª metade não é conhecido
TURNO = {2012: "turno e returno", 2013: "turno único", 2014: "turno e returno", 2015: "o formato depois da 4ª rodada não é conhecido"}
# tabela final publicada de cada edição: (página, linha); 2014 e 2015 sem os gols, à mão (o leitor comum não lê)
TABELA_FINAL = {2012: ("amsamoa2012", 253), 2013: ("amsamoa2013", 160)}
FINAL_MANUAL = {
    2014: (("amsamoa2014", 144), [("Ilaoa & To'omata (Leone)", 10, 9, 1, 0, 28), ("Atu'u Broncos", 10, 5, 2, 3, 17),
                                  ("Vaitogi United", 10, 5, 2, 3, 17), ("Black Roses",), ("Green Bay (Faga'alu)",),
                                  ("Vaiala Tongan B",)]),
    2015: (("amsamoa2015", 142), [("Pago Youth", None, None, None, None, 12), ("Black Roses", None, None, None, None, 10),
                                  ("Green Bay (Faga'alu)",), ("Vaitogi United",)]),
    # o Tafuna Jets, excluído com todos os jogos anulados, fica fora (só na observação), como os excluídos da sam-2 de 2021
    # (revisão de 23/12/2026, ASA2-004: uma regra só para os dois pacotes)
}
# tabelas do meio da temporada: conferidas com os jogos de cima, fora das tabelas publicadas
TABELAS_MEIO = {("amsamoa2014", 127): "depois da 6ª rodada", ("amsamoa2015", 129): "depois da 4ª rodada"}
# (página, linha) -> (campos, motivo)
CORRIGE: dict[tuple[str, int], tuple[dict, str]] = {
    ("amsamoa2015", 104): ({"especial": "anulado"}, "jogo do Tafuna Jets, anulado com a exclusão dele (a tabela da página "
                                                      "não o conta: o Black Roses tem 2 jogos, 3-4 em gols)"),
    ("amsamoa2015", 109): ({"especial": "anulado"}, "jogo do Tafuna Jets, anulado com a exclusão dele (a tabela da página "
                                                      "não o conta: o Green Bay tem 2 jogos, 0-0 em gols)"),
    ("amsamoa2015", 138): ({"rodada": None}, "jogo de 07/11, depois da tabela da 4ª rodada: a RSSSF não dá a rodada"),
    ("amsamoa2015", 117): ({"especial": "wo_v"}, "provável W.O.: a RSSSF dá só o vencedor (\"lt\"), e o Vaitogi United foi "
                                                 "excluído depois de dois W.O. (ASA2-003)"),
}
NOTA_NP = {("amsamoa2015", 115): "não jogado: W.O. do Tafuna Jets (\"Tafuna Jets forfeited\"), anulado com a exclusão dele",
           ("amsamoa2015", 122): "não jogado: W.O. dos dois (\"both teams forfeited the match\"), anulado com a exclusão do "
                                 "Tafuna Jets"}
SITUACAO_OBS = {
    (2012, "FC SKBC"): "foi ao playoff de acesso com o 7º e o 8º da Divisão 1 (sem placar conhecido) e está na Divisão 1 de "
                       "2013",
    (2012, "Taputimu Youth"): "foi ao playoff de acesso com o 7º e o 8º da Divisão 1 (sem placar conhecido) e está na Divisão "
                              "1 de 2013",
    (2013, "PanSa"): "subiu direto à Divisão 1",
    (2013, "Vaiala Tongan"): "subiu pelo playoff de acesso (3-1 no Black Roses, 7º da Divisão 1)",
    (2014, "Ilaoa & To'omata"): "subiu à Divisão 1",
    (2015, "Vaitogi United"): "excluído depois de 2 W.O.",
    (2015, "Tafuna Jets"): "excluído depois de 2 W.O. (os jogos dele foram anulados)",
}
OBS = {
    2012: "Divisão 2 da FFAS Senior League, 8 clubes, turno e returno; o 1º (FC SKBC) e o 2º (Taputimu Youth) foram ao "
          "playoff de acesso com o 7º e o 8º da Divisão 1 (Pago Youth B e Kiwi Soccers): os jogos não são conhecidos, mas o "
          "FC SKBC e o Taputimu Youth estão na Divisão 1 de 2013 (RSSSF; a Wikipédia, \"2012 FFAS Senior League\", só "
          "confirma o formato)",
    2013: "Divisão 2 da FFAS Senior League, 6 clubes, turno único; o PanSa subiu direto; o Vaiala Tongan (2º) ganhou o "
          "playoff de acesso do Black Roses (7º da Divisão 1), 3-1, e subiu (a data, \"Dec 14?\", é aproximada)",
    2014: "Divisão 2 da FFAS Senior League, 6 clubes, turno e returno; o Ilaoa & To'omata subiu",
    2015: "Divisão 2 da FFAS Senior League, 5 clubes (o Pago Youth e o Tafuna Jets voltaram depois de ficar fora em 2014); "
          "Tafuna Jets e Vaitogi United excluídos depois de 2 W.O. (os jogos do Tafuna Jets foram anulados, e ele fica fora da "
          "classificação; o Vaitogi, com os jogos valendo, fica no fim); em 2016 as "
          "duas divisões viraram uma liga só (FFAS National League), com os clubes da Divisão 2 marcados [P] pela RSSSF",
}
INCOMPLETA = {2014: "faltam as rodadas 7 a 9 (\"Rounds 7-9 not available\"); a tabela final só com os números dos 3 primeiros",
              2015: "a RSSSF só tem as rodadas 1 a 4 e um jogo de 07/11; a classificação final só com os pontos dos 2 "
                    "primeiros"}
_CUP = re.compile(r"\s*(?:(?:Cup|Shield) Match|.*\b(?:retains?|wins?) (?:the )?(?:Cup|Shield))\s*", re.I)


def clube(nome: str, ano: int) -> str:
    c = clubes_asa.clube(nome.strip(), ano)
    assert c, (ano, nome)
    return c


def ler(ano: int) -> tuple[list, list]:
    """Jogos e tabelas dos trechos de um ano, com o leitor comum (rsssf_oce.ler)."""
    jogos, tabelas = [], []
    for pag, ini, fim, fase in TRECHOS[ano]:
        ls = rsssf_oce.texto(RSSSF / f"{pag}.html")[ini - 1:fim]
        # "Rounds 5 [Sep 15]" (2012, erro de digitação): o leitor comum só reconhece "Round 5"
        ls = [re.sub(r"^Rounds (\d+)(?=\s*\[)", r"Round \1", l) for l in ls]
        # "Rounds 7-9 not available" (2014) é lido como jogo ("Rounds" 7-9 "not available"): vira nota
        ls = [re.sub(r"^(Rounds \d+-\d+ not available)", r"NB: \1", l) for l in ls]
        # "A bt B" / "A lt B" (só o vencedor): o leitor comum não lê; como na tuv-1
        ls = [re.sub(r"^(\S.*?)\s+(bt|lt)\s+(\S.*?)\s*$", lambda m: f"{m[1]}  {'w-l' if m[2] == 'bt' else 'l-w'}  {m[3]}", l)
              for l in ls]
        js, ts = rsssf_oce.ler(ls, ano)
        for j in js:
            j.pagina, j.linha, j.fase = pag, ini + j.linha, fase
            j.mandante_ex, j.visitante_ex = clube(j.mandante, ano), clube(j.visitante, ano)
            j.correcao = ""
            if (pag, j.linha) in CORRIGE:
                campos, motivo = CORRIGE[(pag, j.linha)]
                for k, v in campos.items():
                    setattr(j, k, v)
                j.correcao = motivo
            # "[Cup Match; X retain Cup]", "[Shield Match]": o troféu de desafio disputado dentro da liga (a nota sai)
            j.nota = "; ".join(x.strip() for x in j.nota.split(";") if x.strip() and not _CUP.fullmatch(x))
            jogos.append(j)
        for t in ts:
            t.pagina, t.linha = pag, ini + t.linha
            tabelas.append(t)
    return jogos, tabelas


def placar(j) -> tuple:
    """(gols do mandante, do visitante, resultado especial, observações), como o pacote grava."""
    obs = []
    gm, gv, esp = j.gm, j.gv, ""
    if j.especial in rsssf_oce.COM_VENCEDOR:
        venc = j.mandante_ex if j.especial[-1] == "m" else j.visitante_ex
        esp = j.especial if j.especial in rsssf_oce.VITORIA else "wo"
        obs.append(f"vitória do {venc} sem placar conhecido (a RSSSF diz só quem venceu)" if esp != "wo" else
                   f"W.O. a favor do {venc}" + (f"; {j.correcao}" if j.correcao else ""))
        gm = gv = None
    elif j.especial == "anulado":
        obs.append(f"jogo anulado (placar em campo {j.gm}-{j.gv}) com a exclusão do Tafuna Jets; não vale na tabela")
        gm = gv = None
        esp = "n/p"
    elif j.especial == "n/p":
        obs.append(NOTA_NP.get((j.pagina, j.linha), "não jogado"))
        gm = gv = None
        esp = "n/p"
    elif j.especial == "awd":
        gm, gv, esp = j.gm_of, j.gv_of, "awd"
        faltou = j.mandante_ex if j.gm_of < j.gv_of else j.visitante_ex
        obs.append(f"jogo não disputado: W.O. do {faltou} (\"dns\"), placar dado {gm}-{gv}")
    nota = "" if j.especial == "n/p" else re.sub(r"awarded \d-\d, [^;]*? dns", "", j.nota).strip("; ")
    if nota:
        obs.append(nota)
    return gm, gv, esp, obs


def soma(jogos: list, ate_linha: int | None = None) -> dict:
    """Campanha de cada clube pelos jogos (até a linha dada): W.O. sem placar conta a vitória sem gols; "n/p" não conta."""
    s: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0, 0, 0, 0, 0])   # j v e d gp gc pts
    for j in jogos:
        if j.fase != UNICA or (ate_linha and j.linha >= ate_linha):
            continue
        gm, gv, esp, _ = placar(j)
        if esp == "n/p":
            continue
        if j.especial in rsssf_oce.COM_VENCEDOR:
            res = (1, 0) if j.especial[-1] == "m" else (0, 1)
            gm = gv = 0
        else:
            res = (1 if gm > gv else 0, 1 if gv > gm else 0)
        for c, a, b, w, l in ((j.mandante_ex, gm, gv, res[0], res[1]), (j.visitante_ex, gv, gm, res[1], res[0])):
            x = s[c]
            x[0] += 1
            x[1] += w
            x[3] += l
            x[2] += 0 if (w or l) else 1
            x[4] += a
            x[5] += b
            x[6] += 3 * w + (0 if (w or l) else 1)
    return s


def conferir(ano: int, jogos: list, tabelas: list) -> tuple[int, int, list[str]]:
    """Tabelas com números contra os jogos: a final (2012, 2013) e as do meio da temporada (2014, 2015)."""
    conf, div, notas = 0, 0, []
    for t in tabelas:
        chave_t = (t.pagina, t.linha)
        if chave_t in TABELAS_MEIO:
            s, rot = soma(jogos, t.linha), f"tabela {TABELAS_MEIO[chave_t]}"
        elif TABELA_FINAL.get(ano) == chave_t:
            s, rot = soma(jogos), "tabela final"
        else:
            continue
        conf += 1
        erros = []
        for r in t.linhas:
            c = clube(r["nome"], ano)
            esp = [r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"]]
            if s.get(c) != esp:
                erros.append(f"{c}: página {esp}, jogos {s.get(c)}")
        if erros:
            div += 1
            notas.append(f"{rot} (linha {t.linha}) diverge: " + "; ".join(erros))
        else:
            notas.append(f"{rot} (linha {t.linha}) fecha com os jogos")
    return conf, div, notas


def _csv(arq: str, cab: list[str], linhas: list[list]) -> None:
    with open(PACOTE / arq, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(linhas)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    PACOTE.mkdir(parents=True, exist_ok=True)
    RSSSF.mkdir(parents=True, exist_ok=True)
    for p in PAGINAS:
        if not (RSSSF / f"{p}.html").exists():
            shutil.copy2(LIGA / f"{p}.html", RSSSF / f"{p}.html")
    ed_l, fa_l, pa_l, cl_l, tp_l, co_l, resumo, correcoes = [], [], [], [], [], [], [], []
    nomes: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for ano in TRECHOS:
        jogos, tabelas = ler(ano)
        gols, n = 0, 0
        for j in jogos:
            n += 1
            nomes[j.mandante_ex][f"rsssf:{j.mandante}"].append(ano)
            nomes[j.visitante_ex][f"rsssf:{j.visitante}"].append(ano)
            gm, gv, esp, obs = placar(j)
            if j.correcao:
                correcoes.append(f"{ano}, {j.mandante_ex} x {j.visitante_ex} ({j.pagina}, linha {j.linha}): {j.correcao}")
            gols += (gm or 0) + (gv or 0)
            pa_l.append([f"{ano}-{n:04d}", ano, j.fase, "", j.rodada or "", j.data or "", "", j.mandante_ex, j.visitante_ex,
                         "" if gm is None else gm, "" if gv is None else gv, "", "", esp, "", "", "", "RSSSF",
                         f"rsssf:{j.pagina}:{j.linha}", j.gols_texto, "; ".join(obs)])
        # classificação final e tabela publicada
        linhas_cl = []
        if ano in TABELA_FINAL:
            pag, lin = TABELA_FINAL[ano]
            tab = next(t for t in tabelas if (t.pagina, t.linha) == (pag, lin))
            for r in tab.linhas:
                c = clube(r["nome"], ano)
                nomes[c][f"rsssf:{r['nome']}"].append(ano)
                aj = r["pts"] - (3 * r["v"] + r["e"])
                linhas_cl.append([ano, r["pos"], c, r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"], aj or "",
                                  "", f"RSSSF ({pag}, linha {lin})", SITUACAO_OBS.get((ano, c), "")])
                tp_l.append([ano, UNICA, "", r["pos"], r["nome"], c, r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"], r["pts"],
                             f"RSSSF ({pag}, linha {lin})"])
        else:
            (pag, lin), lista = FINAL_MANUAL[ano]
            for k, linha in enumerate(lista, 1):
                nome, *nums = linha
                nums = (nums + [None] * 5)[:5]
                c = clube(nome, ano)
                nomes[c][f"rsssf:{nome}"].append(ano)
                excl = "excluído" in SITUACAO_OBS.get((ano, c), "")
                v = lambda x: "" if x is None else x
                obs = SITUACAO_OBS.get((ano, c), "")
                if all(x is None for x in nums):
                    obs = "; ".join(x for x in ("a RSSSF dá só a posição" if not excl else "", obs) if x)
                elif nums[0] is None:
                    obs = "; ".join(x for x in ("a RSSSF dá só os pontos", obs) if x)
                else:
                    obs = "; ".join(x for x in ("sem os gols na página", obs) if x)
                linhas_cl.append([ano, k, c, v(nums[0]), v(nums[1]), v(nums[2]), v(nums[3]), "", "", v(nums[4]), "", "",
                                  f"RSSSF ({pag}, linha {lin})", obs])
                tp_l.append([ano, UNICA, "", k, nome, c, v(nums[0]), v(nums[1]), v(nums[2]), v(nums[3]), "", "", v(nums[4]),
                             f"RSSSF ({pag}, linha {lin})"])
        camp, vice = linhas_cl[0][2], linhas_cl[1][2]
        linhas_cl[0][11], linhas_cl[1][11] = "campeao", "vice"
        cl_l += linhas_cl
        # fases
        fases = list(dict.fromkeys(j.fase for j in jogos))
        for k, f in enumerate(fases, 1):
            if f == UNICA:
                crit = f"todos contra todos ({TURNO[ano]}); o 1º é o campeão" + {
                    2012: "; o 1º e o 2º ao playoff de acesso com o 7º e o 8º da Divisão 1 (sem dados)",
                    2013: " e sobe; o 2º joga o playoff de acesso com o 7º da Divisão 1",
                    2014: " e sobe", 2015: ""}[ano]
                fa_l.append([ano, k, f, "liga", "", "pontos_corridos", crit])
            else:
                fa_l.append([ano, k, f, "mata_mata", "", "jogo_unico",
                             "o 2º da Divisão 2 contra o 7º da Divisão 1; quem vence fica com a vaga na Divisão 1"])
        desc = f"pontos corridos ({NUM_CLUBES[ano]} clubes)" + (" + desempate da promoção (contra a 1ª divisão)"
                                                                 if PLAYOFF in fases else "")
        formato = desc + "; 3 pontos por vitória, 1 por empate e 0 por derrota"
        if ano in INCOMPLETA:
            formato = f"jogos incompletos: {formato}"
        ed_l.append([ano, ano, ano, f"FFAS Senior League {ano} Division 2", NUM_CLUBES[ano], 3, 1, 0, formato, camp, vice, "",
                     "RSSSF", OBS[ano] + (f"; {INCOMPLETA[ano]}" if ano in INCOMPLETA else ""), ""])
        conf, div, notas = conferir(ano, jogos, tabelas)
        co_l.append([ano, n, ESPERADOS[ano] or "", conf, div, gols, 0, "; ".join(notas)])
        resumo.append((ano, n, gols, camp, vice, formato, notas))
    _csv("edicoes.csv", ["temporada", "ano_inicio", "ano_fim", "nome_oficial", "num_clubes", "pontos_vitoria", "pontos_empate",
                         "pontos_derrota", "formato", "campeao", "vice", "co_campeao", "fontes", "observacao", "oficial"], ed_l)
    _csv("fases.csv", ["temporada", "ordem", "fase", "tipo", "num_grupos", "formato_serie", "criterio"], fa_l)
    _csv("partidas.csv", ["id", "temporada", "fase", "grupo", "rodada", "data", "hora", "mandante", "visitante", "gols_mandante",
                          "gols_visitante", "penaltis_mandante", "penaltis_visitante", "resultado_especial", "estadio", "cidade",
                          "publico", "fonte", "fonte_id", "gols_texto", "observacao"], pa_l)
    _csv("gols.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "tipo", "fonte"], [])
    _csv("cartoes.csv", ["partida_id", "clube", "jogador", "minuto", "acrescimo", "cor", "fonte"], [])
    _csv("classificacao_final.csv", ["temporada", "posicao", "clube", "jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                     "gols_contra", "pontos", "ajuste_pontos", "situacao", "fonte", "observacao"], cl_l)
    _csv("tabelas_publicadas.csv", ["temporada", "fase", "grupo", "posicao", "nome_fonte", "clube", "jogos", "vitorias",
                                    "empates", "derrotas", "gols_pro", "gols_contra", "pontos", "fonte"], tp_l)
    _csv("artilheiros.csv", ["temporada", "jogador", "clube", "gols", "fonte"], [])
    _csv("conferencia.csv", ["temporada", "jogos", "jogos_esperados", "tabelas_conferidas", "tabelas_divergentes", "gols",
                             "gols_com_autor", "observacao"], co_l)
    clubes_l = []
    for c in sorted(nomes):
        assert c in clubes_asa.CLUBES, c   # nenhum clube novo: todos já estão na asa-1
        cidade, regiao = clubes_asa.CLUBES[c]
        nf = "|".join(f"{k}:{min(a)}" + (f"-{max(a)}" if max(a) != min(a) else "") for k, a in sorted(nomes[c].items()))
        clubes_l.append([c, regiao, cidade, "ASA", nf])
    _csv("clubes.csv", ["clube", "regiao", "cidade", "pais", "nomes_fonte"], clubes_l)
    comp = {"slug": SLUG, "nome": "Segunda Divisão Samoano-Americana", "nome_curto": "Samoano-Americano 2ª div.",
            "tipo": "liga", "nivel": 2, "pais": "ASA", "pais_nome": "Samoa Americana", "regiao": None, "confederacao": "OFC",
            "rotulo_painel": "Samoano-Americano 2ª divisão", "menu_painel": "Samoa Americana · 2ª divisão",
            "do_painel": "da 2ª divisão samoano-americana", "o_painel": "a 2ª divisão samoano-americana",
            "observacao": "2ª divisão da Samoa Americana: a Division 2 da FFAS Senior League, a única que o país teve (2012 a "
                          "2015; antes e depois, uma liga só). 4 edições, pela RSSSF; 2012 e 2013 completas, com o playoff de "
                          "acesso de 2013 contra o 7º da Divisão 1; 2014 e 2015 com parte dos jogos."}
    (PACOTE / "competicao.json").write_text(json.dumps(comp, ensure_ascii=False, indent=1), encoding="utf-8")
    out = ["# Coleta: Segunda Divisão Samoano-Americana (`asa-2`)", "",
           "Gerado por `python coleta/asa-2/importar.py`. Pacote em `data/coleta/asa-2/pacote/`.", "", "## Resumo", "",
           f"- {len(resumo)} edições (2012 a 2015), {sum(r[1] for r in resumo)} jogos, {sum(r[2] for r in resumo)} gols, "
           f"{len(clubes_l)} clubes (todos já na asa-1; nenhum novo).",
           "- Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12; docstring de "
           "`coleta/asa-2/importar.py`).", "",
           "## Fontes", "", "- **RSSSF** (`data/coleta/asa-2/rsssf/`, copiadas da asa-1): amsamoa2012 a amsamoa2015 (a Division 2 "
           "vem depois da Division 1 em cada página) e amsamoa2016 (o fim da Division 2: os clubes dela com [P]).",
           "- **Wikipédia** (\"2012 FFAS Senior League\"): só o formato de 2012 (o playoff entre as divisões); sem os jogos.",
           "- O ogol (753) só tem a 1ª divisão.", "",
           "## Edição a edição", "", "| Ano | Jogos | Gols | Campeão | Vice | Formato |", "|---|---|---|---|---|---|"]
    out += [f"| {a} | {n} | {g} | {c} | {v} | {fm} |" for a, n, g, c, v, fm, _ in resumo]
    out += ["", "## Conferência das tabelas com os jogos", "", *[f"- {a}: {'; '.join(nt)}." for a, *_, nt in resumo], "",
            "## Decisões", "", *[f"- {a}: {t}." for a, t in OBS.items()],
            *[f"- {a}: {t}." for a, t in INCOMPLETA.items()],
            "- \"bt\"/\"lt\" (só o vencedor) = vitória sem placar (`vit_m`/`vit_v`); o \"Shield\"/\"Cup Match\" (troféu de desafio dentro da "
            "liga) sai da nota, como na asa-1.", "",
            "## Correções", "", *([f"- {x}" for x in correcoes] or ["- nenhuma"]), "",
            "## O que não deu para coletar", "", "- Os jogos do playoff de acesso de 2012 (FC SKBC e Taputimu Youth contra Pago "
            "Youth B e Kiwi Soccers); as rodadas 7 a 9 de 2014; a 2ª metade de 2015 (só um jogo, de 07/11); os números "
            "completos das tabelas finais de 2014 e 2015; autores dos gols, cartões, estádios e público (a RSSSF não dá).", ""]
    RELATORIO.write_text("\n".join(out), encoding="utf-8")
    for r in resumo:
        print(r[:6])
        for nt in r[6]:
            print("   ", nt)


if __name__ == "__main__":
    main()
