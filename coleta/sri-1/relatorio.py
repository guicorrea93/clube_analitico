"""Escreve o relatório da coleta (docs/coleta/sri-1.md) a partir do pacote e de data/coleta/sri-1/conferencia_detalhe.json.

Uso: python coleta/sri-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "sri-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "sri-1.md"

CABECALHO = """# Campeonato Cingalês (1ª divisão do Sri Lanka) — coleta de dados

Gerado por `python coleta/sri-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/sri-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): a lista de campeões inteira da RSSSF
(`srilankachamp.html`, "Number of Titles (35)", atualizada em 11/08/2026), de 1985 a 2021/22. A Colombo Football League
(1985 a 1988) conta como 1ª divisão, como na RSSSF e na Wikipédia. Os nomes da liga: Colombo Football League (1985 a
1988), Bristol League / Super League (1989 a 1998/99), Premier League (1999/00 a 2008/09), Champions League (2009/10 a
2018/19) e Super League (2021). Títulos: {titulos}.

Decisões do Guilherme (23/12/2026): (1) a Super League de 2026, em andamento, fica fora (entra quando acabar); (2)
rótulos: o ano civil nas cinco temporadas de um ano só (2002, 2007, 2008, 2009 e 2021), com o rótulo da RSSSF na
observação; nas outras, o rótulo da lista ("2003", "2013", "2015"); (3) 1988: Old Bens campeão (a final de 04/03/1989),
com a nota do York SC ("other sources report York SC as champions"); (4) o Champions of Champions fica fora (copa).

O que há em cada período:
- só o campeão: 1986, 1987, 1990, 1992 a 1995 e 1999/00; o campeão e o vice: 1991 e 1997 (o vice pela final,
  D-316, com os 4 rebaixados sem posição);
- só a tabela: 1985 (sem os gols, 2 pontos por vitória) e 2011/12 (os 132 jogos vêm do ogol);
- tabela parcial e jogos parciais: 1996 (o topo da tabela e 18 jogos), 2000/01 (a tabela e 44 jogos), 2001/02 (parte da
  tabela e 22 jogos), 2002 (o topo da tabela e 93 jogos, 8 deles sem placar) e 2003 (a tabela só com parte dos números e 139 de 210 jogos);
  as tabelas parciais estão digitadas em `explicacoes.MANUAL`;
- tabela e todos os jogos: 2004/05, 2005/06 e 2006/07 (o Segment A; em 2005/06, 8 jogos sem o placar), 2010/11,
  2014/15, 2017/18, 2018/19 e 2021;
- em fases (`parte2.py`): 1988 (dois grupos e a final), 1989 (dois grupos em tabela de confrontos, semifinais e final),
  1997/98 (dois grupos e o quadrangular final), 1998/99 (a liga, semifinais e final), 2007, 2008 e 2009 (dois grupos,
  semifinais e final), 2013 (dois grupos de 10, quartas, semifinais e final), 2015 e 2016/17 (dois grupos e o Super 8).

**Fora do pacote:** os anos não disputados (2019/20, 2020/21, 2022/23 a 2024/25); a I-League de 2025 (torneio de
convite); a Champions League desde 2021/22 (a 2ª divisão); o Segment B de 2005/06 e 2006/07 (a 2ª divisão); o Champions
of Champions (2003/04, 2005/06, 2006/07, 2011/12); as copas (FA Cup e outras); as ligas regionais (a Colombo City
League de antes de 1985, a liga de Kandy); a Super League de 2026 (em andamento).

**Fontes:** RSSSF (`data/coleta/sri-1/rsssf/`, pasta `tabless/`: a lista de campeões, as 27 páginas de temporada que ela
liga e a lista de datas de fundação dos clubes, `srilankafound.html`); a temporada de cada página vem do rótulo da lista
("1988/89" é a de 1989; "2003/04" é a de 2003; "2012/13" é a de 2013; "2015/16" é a de 2015; ver `ler_rsssf.ARQUIVO`);
ogol (competição "liga-sri-lanka": jogos só em 2010/11, 2011/12, 2017/18, 2018/19 e 2021, com os rótulos deslocados,
"2011" = 2010/11, "2018" = 2017/18; `fontes.OGOL_EDICAO`; `data/coleta/sri-1/ogol/` e `data/cache/ogol-sri-1/`);
Wikipédia em inglês (o artigo "Sri Lanka Champions League", com a lista de campeões, os vices e os artilheiros; o
"Sri Lanka Super League"; as temporadas, com a tabela em 2010/11, 2011/12, 2013, 2014/15, 2015, 2016/17, 2017/18, 2018/19 e 2021, a matriz em
2016/17 e 2021 e as caixas de jogo de 2021; os artigos dos clubes em `data/coleta/sri-1/wikipedia/clubes/`).

**Clubes:** {n_cl}, todos do Sri Lanka (país novo: SRI, o código da FIFA). Nome atual sem o patrocínio. Identidade pela
regra D-29 a (motivos no `coleta/sri-1/clubes_sri.py`): Defenders FC = Army SC (renomeado em 2018/19; a RSSSF soma os dois
títulos); Blue Eagles SC = Air Force SC (2021; o "Sri Lanka SC" do ogol); Navy Sea Hawks FC = Navy SC; Sri Lanka Police
SC = Police SC; Civil Security SC = Nandimithra SC (2016/17); Matara City SC = Matara SC; Old Bens SC = Old
Benedictans; Ratnam SC = Ratnams. Dois York SC: o de Colombo (a Colombo Football League de 1985 a 1989) e o de Kandy (de
1996 em diante). Levam a cidade entre parênteses os nomes que já existem no banco ou em outro pacote: Renown, Don Bosco,
Victory, Red Star, Crystal Palace, Blue Eagles e Municipal.

**Regras:** placar oficial (o jogo dado com o placar dado e o de campo na observação; o 1989 Saunders 3-3 Ratnam e o
2003 Jupiter x Saunders dados sem o placar, com o vencedor); os jogos abandonados e jogados de novo ("abd") ficam fora, com
a nota; os jogos só com o vencedor ou o empate ("bt", "lt", "drw") entram sem gols, com resultado_especial vit_m,
vit_v ou emp, no fim da temporada (código comum de 02/01/2027), e contam na tabela; os jogos dados sem o placar dado
ficam com o vencedor (wo_m/wo_v); os sem placar ("-", "ppd") ficam fora, na observação; os anulados de quem foi excluído
(Don Bosco 2015, Super Sun 2018/19) ficam fora. Regras comuns (30/12/2026, importar.regras_comuns): o dia com "?" da
RSSSF ("[Jul 14?]") fica, com "data incerta (a página: 14/07?)" (D-246); o jogo da rodada de vários dias ("[Aug 16,17]",
"[Aug 8-11]") fica sem data, com "data entre 16 e 17/08 (a página dá só o intervalo)" (D-228; nenhuma fonte independente
dá o dia); o jogo abandonado e completado depois do minuto em que parou ("[remaining 55']") é um jogo só, com a data do
início e "suspenso em ... e completado em ..." (D-259). Os jogos só com o mês ou com outra data incerta ("[Nov]",
"[dates unknown]", "[Aug 15 (Aug 20?)]") ficam sem a data, com o texto da RSSSF na observação. O mando: o da lista da RSSSF (às vezes o mesmo clube na frente nos dois
jogos do par). Classificação: a tabela final da RSSSF, com o campeão em cima; nas edições em fases, os finalistas, os
eliminados no mata-mata e os outros pela primeira fase (o Super 8 em 2015 e 2016/17), pela fase alcançada (D-02, D-263)
e, entre os eliminados na mesma fase, pela campanha toda (D-295: a primeira fase e o mata-mata, por jogo quando o
número de jogos difere), o saldo e os gols pró; os rebaixados conhecidos fora da tabela (1997, 2001/02 Wanathamulla)
entram sem posição; o rebaixado no campo que ficou pela desistência de outro fica com a marca e a nota (D-319: 2003
Matara City). Pontos por vitória: 2 em 1985; 3 nas outras. Artilheiro: o publicado, só com duas fontes que batem no nome
e nos gols (D-75; `explicacoes.ARTILHEIRO`; 2016/17 fora, uma fonte só para os gols).

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (fecha em todas as edições com todos os jogos, menos 2011/12,
com os jogos do ogol); a tabela da RSSSF contra a da Wikipédia; os placares da RSSSF contra os do ogol (2010/11, 2017/18,
2018/19 e 2021) e contra a matriz e as caixas de jogo da Wikipédia (2016/17 e 2021).

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor (de 1998/99 a 2017/18 só nos jogos com os autores na RSSSF; em 2021 pelas
caixas de jogo da Wikipédia); sem cartões (nenhuma fonte os tem).
"""


def ler(nome: str) -> list[dict]:
    with (PACOTE / f"{nome}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    ed, part, gols, clubes, conf, art = (ler(n) for n in ("edicoes", "partidas", "gols", "clubes", "conferencia", "artilheiros"))
    det = {x["temporada"]: x for x in json.loads((PACOTE.parent / "conferencia_detalhe.json").read_text(encoding="utf-8"))}
    por = Counter(p["temporada"] for p in part)
    sem = [e["temporada"] for e in ed if not por[e["temporada"]]]
    tit = Counter(e["campeao"] for e in ed if e["campeao"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols),
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)} ({', '.join(sem)})").strip(), "",
           "| Temporada | Clubes | Jogos | Esperados | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |",
           "|---|---|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        out.append(f"| {t} | {e['num_clubes']} | {cf[t]['jogos']} | {cf[t]['jogos_esperados']} | {cf[t]['gols']} | "
                   f"{cf[t]['gols_com_autor']} | {det[t]['fonte_jogos']} | {e['campeao'] or '—'} | {e['vice'] or '—'} |")
    out += ["", "## Conferência e observações, edição a edição", ""]
    arts = {}
    for a in art:
        arts.setdefault(a["temporada"], []).append(a)
    for e in ed:
        t = e["temporada"]
        d = det[t]
        linhas = [f"### {t}", "", f"- Formato: {d['formato']}.", f"- Jogos: {d['fonte_jogos']}."]
        linhas += [f"- {o.rstrip('.')}." for o in d["obs"]]
        og = d["conf"].get("ogol")
        if og:
            linhas.append(f"- ogol: {og['jogos_ogol']} jogos; {og['iguais']} placares iguais, {og['diferentes']} diferentes, "
                          f"{og['mando_trocado']} com o mando trocado, {og['sem_par']} jogos da RSSSF sem par no ogol; "
                          f"{og['datas_diferentes']} datas diferentes.")
        if "Wikipédia" in d["conf"]:
            linhas.append(f"- Wikipédia: {d['conf']['Wikipédia']} linhas da tabela iguais às da RSSSF.")
        for nome in ("matriz da Wikipédia", "caixas da Wikipédia"):
            mz = d["conf"].get(nome)
            if mz:
                linhas.append(f"- {nome[0].upper() + nome[1:]}: {mz['iguais']} jogos iguais, {mz['diferentes']} com outro "
                              f"placar, {mz['mando_trocado']} com o mando trocado, {mz['sem_par']} sem o jogo na RSSSF.")
        if d["conf"].get("autores das caixas da Wikipédia"):
            linhas.append(f"- Autores dos gols pelas caixas da Wikipédia em {d['conf']['autores das caixas da Wikipédia']} jogos.")
        if d["difs"]:
            linhas.append("- Diferenças: " + "; ".join(d["difs"]) + ".")
        if t in arts:
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']}" + (f" ({a['clube']})" if a["clube"] else "")
                                                       + f", {a['gols']}" for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
