"""Escreve o relatório da coleta (docs/coleta/cam-1.md) a partir do pacote e de data/coleta/cam-1/conferencia_detalhe.json.

Uso: python coleta/cam-1/relatorio.py   (rode depois do importar.py)
"""
from __future__ import annotations

import csv
import json
import sys
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PACOTE = RAIZ / "data" / "coleta" / "cam-1" / "pacote"
ARQ = RAIZ / "docs" / "coleta" / "cam-1.md"

CABECALHO = """# Campeonato Cambojano (1ª divisão) — coleta de dados

Gerado por `python coleta/cam-1/relatorio.py` depois do `importar.py`. Pacote em `data/coleta/cam-1/pacote/`.

**Edições:** {n_ed}. Escopo aprovado pelo Guilherme em 23/12/2026 (opção A: de 1982 a 2025/26, as 41 edições da
contagem de títulos da RSSSF; as antigas só com o campeão onde não há mais nada; fora 1965, que a RSSSF lista mas não
conta, e 2026/27, em andamento). Campeão e vice: a lista da RSSSF (`cambodchamp.html`). Títulos: {titulos}.

**Fora do pacote:** 1965; os anos sem liga (2001 "not held", 2003 e 2004 "not played"; a Wikipédia dá 2004 ao Naga
Corp, mas a página da RSSSF de 2004 diz que a liga foi cancelada e só houve a CFF Cup, um mata-mata de 40 clubes); a
Hun Sen Cup, a League Cup, a Super Cup, a Charity Cup, a Second League / League 2, a Division A1/A2 e a repescagem de
acesso.

**Formatos:**
- 1982 a 1999 e 2002: só o campeão (nenhuma fonte tem tabela ou jogos);
- 2000, 2005, 2006, 2009, 2010, 2012, 2013, 2015 e 2017: primeira fase em pontos corridos e playoff dos 4 primeiros
  (semifinais, 3º lugar e final; 2015 em ida e volta; 2017 em escada); o campeão é o da final;
- 2007, 2008, 2011, 2014, 2016, 2018 e 2019: tabela única;
- 2020, 2021, 2024/25 e 2025/26: fase regular e depois os grupos do título e do rebaixamento, com os pontos da fase
  regular; 2022 e 2023/24: fase regular em três turnos e um Top-4 com os pontos acumulados.

**Fontes:** RSSSF (`data/coleta/cam-1/rsssf/`, pasta `tablesc/`: uma página por temporada de 2000 em diante, menos
2001; tabela e jogos com a data; autores em 2005 e de 2007 a 2010); ogol (competição "liga-camboja", jogos de 2010 em
diante, `data/coleta/cam-1/ogol/` e `data/cache/ogol-cam-1/`); Wikipédia em inglês (artigos das temporadas, com a tabela
e, de 2016 em diante, a matriz de resultados; os artigos dos clubes, em `data/coleta/cam-1/wikipedia/`). Conferidos em
26/12/2026 (`coleta/cam-1/conferir_sw_gsa.py`): o Soccerway (desde 2010, os ~105 últimos jogos de cada temporada) e o
globalsportsarchive (os jogos de 2009 em diante; 2006 a 2008 sem jogos): não decidem o mando de 2009, 2011 e 2014 (o de
2009 copia a RSSSF; os de 2011 e 2014 dão o mando do ogol) e corrigem a data de Phnom Penh Crown 3-3 Nagaworld de 2011
(04/09, não 04/08).

**Clubes:** {n_cl}, todos do Camboja. Nome atual, sem o patrocinador ("Tiffy Army", "Metfone") e sem o "FC";
"Military Police de Phnom Penh" (o nome já é de um clube de Uganda) e "Royal Navy (Camboja)" (o "Royal Navy" é o do de
Auckland no banco). Identidade pela regra D-29 a, pelos artigos dos
clubes na Wikipédia e pelas notas da RSSSF (motivos no `coleta/cam-1/clubes_cam.py`): Phnom Penh Crown = Samart United
= Hello United = Phnom Penh United = Phnom Penh Empire; Nagaworld = Naga Corp; Royal Cambodian Armed Forces = Ministry
of Defense (campeão de 1985, 1986 e 1993; a RSSSF conta à parte) = Kang Yothipoi Khemara Phumin = National Defense
Ministry = Tiffy Army; Preah Khan Reach Svay Rieng = Preah Khan Reach = Royal Sword = Svay Rieng (mudou para Svay Rieng
em 2013); Boeung Ket = Boeung Ket Rubber Field = Boeung Ket Angkor; MOI Kompong Dewa = Nokorbal Cheat (National Police,
campeão de 2000) = National Police Commissary = Ministry of Interior FA; Angkor Tiger = TriAsia Phnom Penh = Cambodian
Tiger (mudou para Siem Reap em 2017); Khemara Keila = Khemara/Khemera; Wat Phnom = Spark; Post Tel = Intry Kraham Post;
Western Phnom Penh = Western University; Asia Euro United = Asia Euro University; Kampong Cham (2019) = Kampong Cham
Province (campeão de 1988; a confirmar). Separados: Prey Veng Province (2000) ≠ Prey Veng (2020); Khmer Empire ≠ Phnom
Penh Crown; Red Eagle ≠ Royal Cambodian Armed Forces; Military Police de Phnom Penh ≠ MOI Kompong Dewa; Wat Phnom ≠
Chhlam Samuth (confirmado em 26/12/2026). Os campeões de
1982 a 1999 com nome de ministério ou de órgão (Ministry of Commerce, Ministry of Health, Ministry of Transports,
Department of Municipal Constructions, Civil Aviation, Body Guards Club, Royal Dolphins) ficam com um cadastro cada.

**Regras:** placar oficial; jogo dado (`awd`) com o placar dado; jogo abandonado sem o resultado mantido fica de fora
(o jogo de novo entra); data em intervalo ("[Jul 9-12]", "Round 6 [Jul 16,17]") fica vazia, com "data entre ..." na
observação (D-228: {n228}). Jogos: a RSSSF; o ogol em 2011 e na primeira fase de
2012 (a RSSSF só tem a tabela), e para conferir. Correções com prova em `coleta/cam-1/explicacoes.py`. Classificação: a
tabela final da RSSSF, com o campeão em cima; nas de playoff, a final, o 3º lugar, os semifinalistas (pela posição na
primeira fase) e depois a primeira fase, com os números da primeira fase; nas acumuladas, as tabelas finais dos grupos
e o resto da fase regular. Pontos por vitória tirados da tabela. Rebaixado: o marcado na tabela e, com a nota da prova,
o que a tabela não marca (2011 pela Wikipédia en e a temporada seguinte; 2019 pela nota da RSSSF); quem caiu e ficou pela
desistência de outro fica rebaixado, com a nota (D-269; explicacoes.REBAIXADO_NOTA, 30/12/2026); o salvo pela ampliação
da liga fica sem a marca, com a nota (D-319: 2013 e 2016). Resultado sem placar ("bt", "lt", "drw", 2008: 11 jogos):
vit_m, vit_v ou emp, sem gols (código comum a). Os 4 jogos dados ao adversário do Moha Garuda, que desistiu em 2008
(a página não os lista, só a nota): "awd" 0-3, sem data, no mando contrário ao do outro jogo do par (RC5-652); com eles
a tabela final de 2008 fecha. Grafias do mesmo jogador no mesmo clube e temporada (só espaço e ponto): uma só (D-313;
explicacoes.GRAFIA). Artilheiro: o
publicado, só onde duas fontes dão o mesmo nome e os mesmos gols (D-75: RSSSF ou transfermarkt com a Wikipédia en; 2005,
2009, 2014, 2024/25 e 2025/26; explicacoes.ARTILHEIRO_FONTE); a soma dos gols com autor não chega a 95% em nenhuma.

**Conferência:** a tabela calculada dos jogos contra a da RSSSF; a tabela da RSSSF contra a da Wikipédia; os placares
da RSSSF contra os do ogol (o mesmo jogo com o mando trocado no ogol conta à parte) e contra a matriz da Wikipédia.

**Edições sem jogos:** {sem_jogos}.

**Resumo:** {n_j} jogos, {n_g} gols com autor; sem cartões (nenhuma fonte acessível os tem).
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
    d228 = Counter(p["temporada"] for p in part if "data entre" in p["observacao"])
    n228 = f"{sum(d228.values())} jogos, " + ", ".join(f"{t} {n}" for t, n in sorted(d228.items())) if d228 else "nenhum jogo"
    out = [CABECALHO.format(n_ed=len(ed), n_cl=len(clubes), n_j=len(part), n_g=len(gols), n228=n228,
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
