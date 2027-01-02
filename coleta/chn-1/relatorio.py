"""Escreve o relatório da coleta (docs/coleta/chn-1.md) a partir do pacote e de data/coleta/chn-1/conferencia_detalhe.json.

Uso: python coleta/chn-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "chn-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "chn-1.md"

CABECALHO = """# Campeonato Chinês (1ª divisão) — coleta de dados

Gerado por `python coleta/chn-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/chn-1/pacote/`.

**Edições:** {n_ed}, de 1951 a 2026 (escopo aprovado pelo Guilherme em 16/12/2026, opção C, em duas partes). Parte 1:
a era profissional, de 1994 a 2026 (Jia-A League até 2003, Chinese Super League de 2004 em diante), pontos corridos em
turno e returno (vitória valendo 2 pontos em 1994), 2020 e 2021 (covid) com duas fases. Parte 2: as eras amadora e
semiprofissional, de 1951 a 1993 (`historico.py`): torneios em fases de 1951 a 1977 (grupos em cidades-sede, grupo final
e grupos de colocação), liga de 1978 em diante, com seleções de região e de província, unidades do exército, institutos
de esporte e a seleção B; anos sem campeonato não entram. Campeão: a lista da RSSSF (`chinachamp.html`); vice: a lista de
campeões da Wikipédia (1951 a 1986) ou o 2º da classificação. Sem campeão: 1966 e 1976 (não terminados), 1983 (Jogos
Nacionais: só os vencedores dos grupos norte e sul) e 2003 (título do Shanghai Shenhua cassado em 2013 por manipulação de
resultados). Títulos: {titulos}.

**Fora do pacote:** a copa (FA Cup), a supercopa, a 2ª e a 3ª divisão (Jia-B, China League One e Two), a repescagem e o
jogo das estrelas (2006).

**Fontes:** ogol (competição "china-super-league", id 117: jogos de todas as temporadas menos 2002 e 2003; 1998 e 1999
sem as datas; `data/coleta/chn-1/ogol/` e `data/cache/ogol-chn-1/`); RSSSF (`data/coleta/chn-1/rsssf/`, pasta
`tablesc/`: uma página por temporada de 1990 a 2025, com a tabela e, menos em 2011 e 2025, os jogos, com os autores dos
gols de 2001 a 2010; `chinahist.html`, as tabelas de 1951 a 1989, com poucos jogos); Wikipédia em inglês (lista de campeões, artigos das temporadas com a tabela e, em várias, a matriz
de resultados, e os artigos dos clubes, em `data/coleta/chn-1/wikipedia/`). Pendências de fonte de 25/12/2026:
transfermarkt (rodadas, `baixar_tm_gols.py`, `data/coleta/chn-1/transfermarkt/` e `data/cache/tm-chn-1/`): os autores
dos gols de {n_tm} jogos de 1994 a 2026 (só onde o placar parcial sobe um gol por vez e termina no placar do pacote; de
1994 a 2001 o transfermarkt tem poucos lances; de 2002 a 2005 não tem os jogos); nome chinês na ordem chinesa
(`nomes_tm.py`); os placares conferem com os do pacote em todos os jogos casados, menos 2 (1999, Tianjin 4-1 Yanbian, e
2001, Guangzhou City 2-0 Bayi: fica o placar da RSSSF, que fecha a tabela);
zuqiuziliao.cn (中文足球资料大全, pelo Web Archive; `baixar_zuqiuziliao.py`, `ler_zuqiuziliao.py`,
`data/cache/zuqiuziliao-chn-1/`): os {n_zq} jogos de 1951 a 1988 dos quadros de resultados que fecham time a time com
uma tabela da RSSSF (turno único em sede: sem mando nem data; os resultados levados de uma fase para a outra entram uma
vez só).

**Clubes:** {n_cl}, todos da China. Nome atual (ou o último), na grafia da Wikipédia em inglês; de 1951 a 1993, os times
sem clube herdeiro com o nome da RSSSF (as seleções de província, as unidades do exército, os institutos, os times B e
de juventude). O time de antes de 1994 só é o clube de hoje quando o artigo dele tem o nome naquela época (Liaoning,
Tianjin, Shandong, Hubei, Jilin, Sichuan, Guangdong, Guangzhou, Dalian, Jiangsu, Shanghai, Beijing, Henan, August
1st/Army = Bayi); o Beijing Youth (campeão de 1963) é outro clube, à parte do Beijing Guoan (decisões do Guilherme de
24/12/2026). Homônimos com a cidade: Air Force de Beijing e Navy de Beijing. Os nomes de patrocínio
mudam quase todo ano; a identidade segue a regra D-29 a, pelos artigos dos clubes e pelo código do clube no ogol (motivos
no `coleta/chn-1/clubes_chn.py`): mudança de cidade é o mesmo clube (Beijing Chengfeng = Shanghai Pudong/International =
Xi'an e Shaanxi Chanba = Guizhou e Beijing Renhe; Guangzhou City = Shenyang Ginde = Changsha Ginde = Guangzhou R&F;
Chongqing Liangjiang Athletic = Wuhan Qianwei = Chongqing Lifan...); separados: Dalian Shide ≠ Dalian Professional ≠
Dalian Yingbo, Guangzhou FC ≠ Guangzhou City ≠ Guangzhou Matsunichi, Qingdao Hainiu ≠ Qingdao FC ≠ Qingdao West Coast.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado e o de campo na observação (2008: o Wuhan Guanggu,
excluído, com todos os jogos dados por 0-3; os que não foram jogados ficam sem data); jogo abandonado sem placar dado fica
de fora. Jogos: do ogol, com a RSSSF completando os que faltam; 2002 e 2003 (o ogol não tem) e 2020 e 2021 (o ogol não
separa as fases) pela RSSSF; o ogol e a RSSSF são casados pelo par e pela data mais perto; onde a RSSSF e a matriz da
Wikipédia dão o mesmo placar e o ogol outro, fica o das duas; onde o ogol discorda de uma delas só, fica o placar que fecha
a tabela da RSSSF; a data da RSSSF entra quando a do ogol é a do dia seguinte, falta (1998 e 1999, com o mesmo placar) ou
põe um clube em dois jogos no dia; os autores e o público da RSSSF entram também nos jogos do ogol (mesmo placar).
Correções com prova em `coleta/chn-1/explicacoes.py`: mando, data e placar do ogol contra duas fontes (RSSSF,
transfermarkt, Soccerway; revisão de 16/12/2026). Hora: a de Pequim, passada da hora de Brasília do ogol (com o horário
de verão); vazia de 1994 a 1999, em 2005 e onde o ogol tem a hora padrão. Classificação: a tabela final da RSSSF (a da
Wikipédia em 2026, com as punições do início da temporada), com o campeão em cima; 2020 pelas disputas de colocação;
2021 pelas tabelas da segunda fase; empatados pelo confronto direto (2014). Rebaixado: o marcado na tabela ("Relegated",
"Demoted"; 2026 pela Wikipédia) e as quedas que a tabela final não marca (2000, 2003, 2021); quem caiu em campo e ficou na
liga pela desistência, dissolução ou exclusão de outro fica com a marca e a nota (D-319; 1992, o Guangdong Hongyuan,
anfitrião do torneio de 1993, fica sem a marca). Na observação de cada linha: o motivo das punições, as saídas da liga
(desfeito, fundido, excluído), os resultados cassados pela CFA em 2013 (D-157 A) e a cidade de cada época (D-29 a 1).
Artilheiro: a lista publicada onde duas fontes se conferem e a soma erra (2001, 2002, 2005, 2009; D-75 A); nas outras, a
soma dos gols com autor quando ao menos 95% dos gols têm autor.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF (em 2020 e 2021, as dos grupos da primeira fase); a
tabela da RSSSF contra a da Wikipédia; os placares do ogol contra os da RSSSF e os que ficam contra a matriz da
Wikipédia.

**Edições sem jogos:** {sem_jogos} (de 1951 a 1992 a RSSSF quase só tem as tabelas: entram a
classificação e as tabelas dos grupos; pontos com meio ponto de bônus, 1988, ficam vazios, com o valor na observação).
Os quadros do zuqiuziliao de ida e volta (1978, 1989, 1991, 1992) fecham com a tabela da RSSSF, mas não dizem o mando:
ficam fora. 1963: o 11º e o 12º (Shanghai e Bayi, sem ordem entre os dois) entram sem os números.

**D-228 (25/12/2026):** jogo com intervalo de datas na página fica sem data, com "data entre X e Y (a página dá só o
intervalo)" na observação. Nas páginas da RSSSF de 1990 a 2025, nenhum jogo da liga tem cabeçalho de vários dias (os que
há são da copa e da 2ª divisão, fora do pacote), e o ogol e o transfermarkt dão o dia de cada jogo; a nota vai nos {n_d228}
jogos sem data dos torneios em sede de 1951 a 1988 (RSSSF e zuqiuziliao: "Held in Shanghai, February 25-March 5").

**Resumo:** {n_j} jogos, {n_g} gols com autor; sem cartões (nenhuma fonte acessível os tem; o transfermarkt só mostra os
vermelhos).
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
    n_tm = len({g["partida_id"] for g in gols if g["fonte"] == "transfermarkt"})
    n_zq = sum(1 for p in part if p["fonte"] == "zuqiuziliao")
    n_d228 = sum(1 for p in part if "a página dá só o intervalo" in p["observacao"])
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n_tm=n_tm, n_zq=n_zq, n_d228=n_d228,
                            titulos=", ".join(f"{c} {n}" for c, n in tit.most_common()),
                            sem_jogos=f"{len(sem)} ({', '.join(sem)})").strip(), "",
           "| Temporada | Clubes | Jogos | Gols | c/ autor | Fonte dos jogos | Campeão | Vice |", "|---|---|---|---|---|---|---|---|"]
    cf = {c["temporada"]: c for c in conf}
    for e in ed:
        t = e["temporada"]
        out.append(f"| {t} | {e['num_clubes']} | {cf[t]['jogos']} | {cf[t]['gols']} | {cf[t]['gols_com_autor']} | "
                   f"{det[t]['fonte_jogos']} | {e['campeao'] or '—'}{' e ' + e['co_campeao'] if e.get('co_campeao') else ''} | {e['vice'] or '—'} |")
    out += ["", "## Conferência e observações, edição a edição", ""]
    arts = {}
    for a in art:
        arts.setdefault(a["temporada"], []).append(a)
    for e in ed:
        t = e["temporada"]
        d = det[t]
        linhas = [f"### {t}", "", f"- Formato: {d['formato']}.", f"- Jogos: {d['fonte_jogos']}."]
        linhas += [f"- {o.rstrip('.')}." for o in d["obs"]]
        for fonte, (ok, dif) in d["conf"].items():
            linhas.append(f"- {fonte}: {ok} placares iguais, {dif} diferentes.")
        if d["difs"]:
            linhas.append("- Diferenças: " + "; ".join(d["difs"]) + ".")
        if t in arts:
            linhas.append("- Artilheiro: " + "; ".join(f"{a['jogador']} ({a['clube']}), {a['gols']}" for a in arts[t]) + ".")
        out += linhas + [""]
    ARQ.write_text("\n".join(out), encoding="utf-8")
    print("relatório:", ARQ)


if __name__ == "__main__":
    main()
