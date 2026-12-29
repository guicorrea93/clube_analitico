"""RC6/T13 (29/12/2026): grava as entregas em SAIDA: reconf_T13.csv (id,situacao_nova,nota), novos_T13.csv (colunas de
achados.csv) e abertos_T13.csv (as linhas dos ids reconferidos em origin/main:docs/revisao/achados.csv, como estão).
Uso: python -I -X utf8 revisao/RC6/T13/saidas_T13.py SAIDA"""
import csv, sys, os, subprocess, io
S = sys.argv[1]
P = "revisao/RC6/T13/"
reconf = [
 ("RC5-422", "corrigido",
  "No ar (18a5b1ea, VERSAO c29abc279b; site = GitHub). Nas 834 edições sem pontuação (EDS.pv vazio) com tabela das 208 "
  "competições, aberta uma a uma no site: 449 sem a coluna Pts (pv vazio, nenhum ponto oficial; ex. ksa-1 1957/58, tga-1 1990), "
  "364 de mata-mata/várias fases sem a coluna (como antes) e 21 com a coluna, sem a dica, só com os pontos da fonte (r[9]) e '—' "
  "nas outras linhas (glp-1 1968/69 a 1979/80, guf-1, ksa-1 1977/78 a 1979/80, qat-1 1993/94, smn-1 1970, uae-1 1982/83; o agente "
  "fala em 22); nenhuma com 'vitória = null pontos', 'null' ou 0 da conta; Resumo sem o cartão 'Vantagem do campeão' nas 834; "
  "Campanhas do 1º da tabela com '–' (ou os pontos da fonte na linha parcial). Controle: 60 edições com pontuação ao acaso "
  "(semente 13) seguem com a dica 'vitória = N pontos', o cartão e os pontos. testar_telas.py acusa 'null' solto (\\bnull\\b). "
  "Segue igual em 5dc177ad (VERSAO 2109dd3471: o index.html só mudou a VERSAO). Fica de fora deste id a aba Duelo, que ainda soma 0 por vitória nessas edições: T13-N01. Prova: " + P + "rc5422_telas.py, "
  + P + "ver_vantagem.py; telas: 1.575 telas (todas as abas das 67 que mudaram ou entraram, duas de cada uma das outras 141, e os pedidos), 0 falha (" + P + "telas_site.py)."),
 ("PER2-024", "corrigido",
  "No ar (18a5b1ea): a per-2 entrou pelo c91955e2 e o banco = pacote (" + P + "pacote_banco_painel.py, 0 diferenças): Coopsol "
  "Trujillo (Trujillo) na per-1 2000-2002; Deportivo Coopsol (Lima) campeão de 2000 e vice de 2014 e 2019; Sport Coopsol (Lima) "
  "campeão de 2003; 2021 com 12 linhas (Los Chankas, sem Cultural Santa Rosa à parte). O site mostra o mesmo (per-2 e per-1)."),
 ("ARGTC-002", "corrigido",
  "No ar (18a5b1ea): arg-trofeo-campeones 2020 (sem campeão) com o Pódio vazio e os Destaques sem '1º colocado' "
  "('River Plate', sem colocação); a nota explica a final não jogada. Prova: " + P + "telas_site.py (texto da tela)."),
 ("ARGCL-007", "corrigido",
  "No ar (18a5b1ea): (1) a 2020 Superliga sem campeão ficou na arg-copa-superliga 2020: Pódio vazio e Destaques sem '1º "
  "colocado'; (2) na arg-copa-liga 2021-2024 a Classificação final conta o interzonal: quem parou nos grupos tem 14 jogos em "
  "2022-2024 (13 em 2021, 26 clubes), e a nota diz que o interzonal fica sem grupo. Prova: " + P + "telas_site.py (texto de "
  "arg-copa-liga 2023 e arg-copa-superliga 2020)."),
]
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"]
novos = [
 ("T13-N01", "nzl-copa; ncl-copa; tah-copa; cok-copa; tuv-copa; ksa-1; tga-1; fij-copa; ncl-1 e mais 13 (22 competições)",
  "F aba Duelo: pontos sem pontuação na fonte",
  "331 edições sem pontuação com jogo decidido (nzl-copa 98, ncl-copa 68, tah-copa 56, cok-copa 25, tuv-copa 18, ksa-1 13, tga-1 9, "
  "fij-copa 8, ncl-1 8, asa-copa 4, sam-copa 4, tga-copa 4, asa-1 3, tga-2 3, jpn-1 2, sol-copa 2, glp-1, guf-1, kir-1, tah-1, tah-2, tuv-1)",
  "Ba FC; Labasa; Tokyo Verdy; Kashima Antlers e outros",
  "Site (no ar, 18a5b1ea): nas edições sem pontuação (EDS.pv vazio) a aba Duelo soma 0 ponto por vitória e 1 por empate: "
  "fij-copa 1991 'Ba FC × Labasa 1 × 0 em casa · Final 0 pontos'; kir-1 1984 'South Tarawa × Abaiang 3 × 1 · Final 0 pontos'; "
  "jpn-1 1993 Tokyo Verdy × Kashima Antlers (4 vitórias e 1 empate do Verdy) '... 1 ponto'; asa-1 1996/97 e guf-1 1981/82 '1 ponto' "
  "no empate e '0 pontos' na vitória. As barras saem do mesmo número. É o resto do RC5-422 (a Classificação, as Campanhas e a "
  "Vantagem do campeão já estão certas)",
  "EDS.pv = null (a fonte não dá a pontuação); index.html (18a5b1ea) no duelo: pts[adv] = (pts[adv] || 0) + (meus > deles ? e.pv : "
  "meus === deles ? (e.pe ?? 1) : (e.pd ?? 0)) (null vira 0) | SUGESTÃO: sem pontuação, o Duelo mostrar vitórias/empates/derrotas "
  "(ou gols) no lugar dos pontos, ou usar 3-1-0 com aviso; mexer em: painel/index.html (função duelo)",
  "revisao/RC6/T13/duelo_sem_pontos.py; https://clubeanalitico.pages.dev/?c=fij-copa#campeonato/duelo/1991",
  "media", "banco-painel", "aberto"),
]


def main():
    with open(os.path.join(S, "reconf_T13.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"]); w.writerows(reconf)
    with open(os.path.join(S, "novos_T13.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(CAB); w.writerows(novos)
    txt = subprocess.run(["git", "show", "origin/main:docs/revisao/achados.csv"], capture_output=True).stdout.decode("utf-8")
    ids = {r[0] for r in reconf}
    brutas = txt.splitlines(keepends=True)   # as linhas como estão (achados.csv não tem quebra de linha dentro de campo)
    assert len(list(csv.reader(io.StringIO(txt)))) == len(brutas)
    sel = [brutas[0]] + [l for l in brutas[1:] if l.split(",", 1)[0] in ids]
    with open(os.path.join(S, "abertos_T13.csv"), "w", encoding="utf-8", newline="") as f:
        f.writelines(sel)
    sel = [l.split(",", 1) for l in sel]
    print(len(reconf), len(novos), len(sel) - 1, sorted(ids - {l[0] for l in sel[1:]}))


main()
