"""Artilheiros por várias fontes, com o voto da PE-T2 (ajustes da coleta Europa de 25/12/2026).

Usado pelo and-1 e pelo smr-1 (que o importa desta pasta, como o and-1 importa o wiki_gre do gre-1). Proposta: mudar
para coleta/comum-europa/ quando outra liga precisar.

Fontes lidas aqui (as da Wikipédia e da RSSSF ficam nos importadores, que conhecem o formato de cada artigo):
- ogol (zerozero): a tabela "Artilheiro" das estatísticas da edição (edition_stats.php?v=jt1): os 20 primeiros, com o
  clube e os gols. A edição sem estatísticas devolve a página da edição (sem a tabela). Quando o ogol não tem os autores
  dos gols da edição, a lista vem fora da ordem dos gols (0, 1, 0, 2...): não vale.
- transfermarkt: a lista de artilheiros da temporada (torschuetzenliste, com o "plus/1"): os 25 primeiros, com o clube
  e os gols. Também só vale ordenada pelos gols.

O voto (PE-T2: duas fontes que concordam valem contra uma): cada fonte dá o seu artilheiro (ou os empatados) com os
gols, e cada par (jogador, gols) é um fato. Um fato vale quando dois sites diferentes o dão (o artigo da temporada e a
lista da liga na mesma Wikipédia contam como um site só). Os artilheiros são os fatos que valem com o maior número de
gols. Sem nenhum fato que valha: com um site só, fica o dele (a fonte diz qual); com dois ou mais que divergem, a
temporada fica sem artilheiro, com as versões no relatório.
"""
from __future__ import annotations

import html as html_m
import re
import time
import unicodedata
from pathlib import Path

URL_OGOL = "https://www.ogol.com.br/edition_stats.php?v=jt1&id_edicao={ed}&ord=d"
URL_TM = "https://www.transfermarkt.com/x/torschuetzenliste/wettbewerb/{comp}/saison_id/{ano}/altersklasse/alle/plus/1"


# ------------------------------------------------------------------ download
def baixar_ogol(pegar, eds: dict[str, str], pasta: Path) -> None:
    """eds: temporada -> id da edição do ogol. Grava artilheiros_<temporada>_<id>.html; a página trocada (outra edição)
    é apagada e baixada de novo."""
    pasta.mkdir(parents=True, exist_ok=True)
    for t, ed in sorted(eds.items()):
        arq = pasta / f"artilheiros_{t.replace('/', '-')}_{ed}.html"
        d = b""
        for tentativa in range(5):
            d = pegar(URL_OGOL.format(ed=ed), arq, espera=3.0) or b""
            m = re.search(r'<link rel="canonical" href="([^"]+)"', d.decode("utf-8", "ignore"))
            if m and re.search(rf"/{ed}(/estatisticas|$)", m.group(1).split("?")[0]):
                break
            arq.unlink(missing_ok=True)
            time.sleep(20 * (tentativa + 1))
        print(f"ogol artilheiros {t}: {len(d)} bytes", flush=True)


def baixar_tm(pegar, comp: str, anos: dict[str, int], pasta: Path) -> None:
    """anos: temporada -> saison_id do transfermarkt (o ano do começo). Grava tm_<temporada>.html."""
    pasta.mkdir(parents=True, exist_ok=True)
    for t, ano in sorted(anos.items()):
        arq = pasta / f"tm_{t.replace('/', '-')}.html"
        d = pegar(URL_TM.format(comp=comp, ano=ano), arq, espera=4.0) or b""
        print(f"transfermarkt artilheiros {t}: {len(d)} bytes", flush=True)


# ------------------------------------------------------------------ leitura
def _ordenada(lista: list[tuple]) -> bool:
    g = [x[2] for x in lista]
    return bool(g) and g == sorted(g, reverse=True) and g[0] > 0


# (nome do arquivo, jogador) -> os clubes do jogador que passou por mais de um na temporada, na ordem do ogol
DOIS_CLUBES: dict[tuple[str, str], list[str]] = {}


def ler_ogol(arq: Path) -> list[tuple[str, str | None, int]] | None:
    """[(jogador, clube do ogol, gols)] na ordem da página; None se a edição não tem estatísticas ou a lista não vem
    ordenada pelos gols (o ogol sem os autores dos gols)."""
    if not arq.exists():
        return None
    t = arq.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'<link rel="canonical" href="([^"]+)"', t)
    i = t.find('class="zztable stats"')
    if not m or "/estatisticas" not in m.group(1) or i < 0:
        return None
    res = []
    for tr in re.findall(r"<tr>(.*?)</tr>", t[i:t.find("</table>", i)], flags=re.S):
        tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, flags=re.S)
        if len(tds) < 4:
            continue
        jog = re.search(r'<a href="/jogador/[^"]*">([^<]+)</a>', tds[1])
        # o clube entre colchetes: "[Inter Escaldes]" ou, com dois clubes na temporada, "[Inter Escaldes, UE Santa
        # Coloma]" (fica o 1º, e a lista vai para DOIS_CLUBES)
        br = re.search(r"\[(.*?)\]", re.sub(r"\s+", " ", tds[1]))
        cls = [html_m.unescape(c).strip()
               for c in re.findall(r'<a href="/equipe/[^"]*"[^>]*>([^<]+)</a>', br.group(1) if br else "")]
        g = re.sub(r"<[^>]+>", "", tds[3]).strip()
        if jog and g.isdigit():
            nome = html_m.unescape(jog.group(1)).strip()
            if len(cls) > 1:
                DOIS_CLUBES[(arq.name, nome)] = cls
            res.append((nome, cls[0] if cls else None, int(g)))
    return res if _ordenada(res) else None


def ler_tm(arq: Path) -> list[tuple[str, str | None, int]] | None:
    """[(jogador, clube do transfermarkt, gols)]; o jogador que passou por dois clubes fica com o 1º link de clube da
    linha. None sem a tabela ou fora da ordem dos gols."""
    if not arq.exists():
        return None
    t = arq.read_text(encoding="utf-8", errors="ignore")
    i = t.find('class="items"')
    if i < 0:
        return None
    j = t.find("<tbody>", i)
    corpo = t[j:t.find("</tbody>", j)]
    res = []
    # cada linha de jogador começa com <tr class="odd"> ou <tr class="even"> (as tabelas internas não têm classe)
    for tr in re.split(r'<tr class="(?:odd|even)">', corpo)[1:]:
        jog = re.search(r'<a title="([^"]+)" href="/[^"]*/profil/spieler/\d+"', tr)
        clu = re.search(r'<a title="([^"]+)" href="/[^"]*/startseite/verein/\d+', tr)
        g = re.findall(r'<td class="zentriert hauptlink">(?:<a [^>]*>)?(\d+)', tr)
        if jog and g:
            res.append((html_m.unescape(jog.group(1)).strip(),
                        html_m.unescape(clu.group(1)).strip() if clu else None, int(g[-1])))
    return res if _ordenada(res) else None


def topo(lista: list[tuple] | None) -> list[tuple]:
    """Os empatados no 1º lugar de uma lista."""
    if not lista:
        return []
    g = max(x[2] for x in lista)
    return [x for x in lista if x[2] == g]


# ------------------------------------------------------------------ listas da Wikipédia
def grade(tabela: str) -> list[list[str]]:
    """As linhas de dados de uma wikitable ("{| ... |}"), com o rowspan repetido nas linhas de baixo e as células
    separadas por "||" ou em linhas próprias; o cabeçalho ("!") fica de fora."""
    linhas, pend = [], {}   # coluna -> [valor, linhas que faltam]
    for bloco in re.split(r"\n\|-[^\n]*", tabela)[1:]:
        cels = []
        for ln in bloco.strip().split("\n"):
            if not ln.startswith("|") or ln.startswith("|}"):
                if cels and not ln.startswith(("!", "|}", "{|")) and ln.strip():
                    cels[-1] = (cels[-1][0] + "\n" + ln, cels[-1][1])   # (a célula continua na linha de baixo)
                continue
            for c in ln[1:].split("||"):
                attr, sep, val = c.partition("|")
                span = 1
                if sep and "=" in attr and "[[" not in attr and "{{" not in attr:
                    rs = re.search(r'rowspan\s*=\s*"?(\d+)', attr)
                    span = int(rs.group(1)) if rs else 1
                    c = val
                cels.append((c.strip(), span))
        if not cels:
            continue
        linha, col = [], 0
        while cels or pend.get(col, [None, 0])[1] > 0:
            if pend.get(col, [None, 0])[1] > 0:
                linha.append(pend[col][0])
                pend[col][1] -= 1
            else:
                c, sp = cels.pop(0)
                linha.append(c)
                if sp > 1:
                    pend[col] = [c, sp - 1]
            col += 1
        linhas.append(linha)
    return linhas


def tabela_da_secao(txt: str, titulo_re: str) -> str | None:
    """A 1ª wikitable da seção cujo título casa com `titulo_re` (até a próxima seção)."""
    m = re.search(rf"(?im)^=+\s*{titulo_re}\s*=+\s*$", txt)
    if not m:
        return None
    sec = txt[m.end():]
    prox = re.search(r"(?m)^==[^=]", sec)
    sec = sec[:prox.start()] if prox else sec
    i = sec.find("{|")
    return sec[i:sec.find("\n|}", i) + 3] if i >= 0 else None


def limpar_wiki(s: str) -> str:
    s = re.sub(r"<ref.*?(?:</ref>|/>)", "", s, flags=re.S)
    s = re.sub(r"\{\{(?:flagicon|bandera|flag|small)\|[^{}]*\}\}", "", s, flags=re.I)
    s = re.sub(r"\{\{[^{}|]*lippu[^{}]*\}\}", "", s)   # ("{{Suomen lippu}}", na Wikipédia em finlandês)
    return s.replace("'''", "").replace("''", "").strip()


def nome_link(cel: str) -> str:
    """O nome visível ("[[Lauri Lehtinen (footballer)|Lauri Lehtinen]]" -> "Lauri Lehtinen"; "[[Klauss (footballer)]]" ->
    "Klauss")."""
    cel = re.sub(r"\{\{ill\|([^|{}]+)[^{}]*\}\}", r"\1", limpar_wiki(cel))
    lk = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", cel)
    nome = (lk.group(2) or lk.group(1)) if lk else re.sub(r"<[^>]+>|\[\d+\]|[¹²³⁴⁵⁶⁷⁸⁹*]", "", cel)
    return re.sub(r"\s*\([^)]*\)$", "", html_m.unescape(nome)).strip()


def alvo_link(cel: str) -> tuple[str | None, str]:
    """(alvo do 1º link, texto visível) de uma célula de clube."""
    cel = limpar_wiki(cel)
    lk = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", cel)
    if lk:
        return lk.group(1).strip(), (lk.group(2) or lk.group(1)).strip()
    return None, re.sub(r"<[^>]+>", "", cel).strip()


def lista_wiki(tabela: str, temporada) -> dict[str, list[tuple[str, tuple, int]]]:
    """Lista de artilheiros em 4 colunas (temporada, jogador, clube, gols): temporada -> [(jogador, (alvo, texto) do
    clube, gols)]; os empatados numa célula só, separados por <br>, casam um a um com os clubes. `temporada(célula)`
    devolve a chave da temporada ou None."""
    res: dict[str, list] = {}
    for ln in grade(tabela):
        if len(ln) < 4:
            continue
        t = temporada(ln[0])
        g = re.search(r"\d+", re.sub(r"<[^>]+>|\{\{[^{}]*\}\}", "", limpar_wiki(ln[3])))
        if not t or not g:
            continue
        jogs = [x for x in re.split(r"<br\s*/?>|\n", ln[1]) if re.sub(r"\{\{[^{}]*\}\}", "", x).strip()]
        cls = [x for x in re.split(r"<br\s*/?>|\n", ln[2]) if x.strip()]
        for k, j in enumerate(jogs):
            res.setdefault(t, []).append((nome_link(j), alvo_link(cls[k] if k < len(cls) else cls[-1] if cls else ""),
                                          int(g.group(0))))
    return res


# ------------------------------------------------------------------ o voto
PARTICULAS = {"de", "da", "do", "dos", "das", "del", "la", "van", "von", "der", "di", "e", "y"}


def tokens(nome: str) -> list[str]:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return [w for w in re.split(r"[^a-z]+", s) if w and w not in PARTICULAS]


def mesmo(a: str, b: str, apelidos: dict[str, str] | None = None) -> bool:
    """O mesmo jogador com grafias diferentes: o último nome de um está no outro ("Gabi Riera" e "Gabriel Riera Lancha",
    "Genís" e "Genís Soldevila"), ou os dois dividem dois nomes. `apelidos` liga as grafias que não se reconhecem
    ("Victor Cuadros" -> "Victor Bernat")."""
    ap = apelidos or {}
    a, b = ap.get(a, a), ap.get(b, b)
    ta, tb = tokens(a), tokens(b)
    if not ta or not tb:
        return False
    return ta[-1] in tb or tb[-1] in ta or len(set(ta) & set(tb)) >= 2


def votar(fontes: list[dict], apelidos: dict[str, str] | None = None) -> tuple[list[dict], list[str]]:
    """fontes: [{"site", "fonte", "artilheiros": [(jogador, clube, gols)]}] (só o topo de cada fonte). Devolve
    ([{"jogador", "clube", "gols", "fontes": [textos], "sites": set}], ocorrências). O nome e o clube ficam os da
    primeira fonte da lista que dá o fato (a ordem das fontes é a preferência); o clube vazio é completado pelas outras."""
    fatos: list[dict] = []
    for f in fontes:
        for jog, clube, gols in f["artilheiros"]:
            x = next((x for x in fatos if x["gols"] == gols and mesmo(x["jogador"], jog, apelidos)), None)
            if x is None:
                x = {"jogador": jog, "clube": clube, "gols": gols, "fontes": [], "sites": set(), "clubes": []}
                fatos.append(x)
            if f["fonte"] not in x["fontes"]:
                x["fontes"].append(f["fonte"])
            x["sites"].add(f["site"])
            if clube:
                x["clubes"].append((clube, f["site"]))
            if not x["clube"] and clube:
                x["clube"] = clube
    validos = [x for x in fatos if len(x["sites"]) >= 2]
    sites = {f["site"] for f in fontes if f["artilheiros"]}
    ocorr = []
    def txt(x):
        return f"{x['jogador']} {x['gols']} ({', '.join(x['fontes'])})"
    ordem = {f["fonte"]: i for i, f in enumerate(fontes)}
    # o mesmo jogador com dois números que valem (duas fontes cada): fica o de mais sites; empatados, o da fonte
    # preferida (a 1ª da lista)
    escolha: list[dict] = []
    motivo: dict[int, str] = {}
    for x in sorted(validos, key=lambda x: (-len(x["sites"]), min(ordem[f] for f in x["fontes"]))):
        y = next((y for y in escolha if mesmo(y["jogador"], x["jogador"], apelidos)), None)
        if y is None:
            escolha.append(x)
        elif len(y["sites"]) > len(x["sites"]):
            motivo[id(x)] = f"o mesmo jogador com outro número, de menos sites que o de {y['gols']}"
        else:
            motivo[id(x)] = (f"o mesmo jogador com outro número e o mesmo número de sites que o de {y['gols']}: fica o da "
                             f"fonte preferida ({y['fontes'][0]})")
    validos = escolha
    if validos:
        g = max(x["gols"] for x in validos)
        res = [x for x in validos if x["gols"] == g]
        fora = [x for x in fatos if x not in res]
        for x in fora:
            if id(x) not in motivo:
                motivo[id(x)] = "uma fonte só (ou um site só)" if len(x["sites"]) < 2 else "menos gols que o artilheiro"
        if fora:
            ocorr.append("artilheiro: " + "; ".join(txt(x) for x in res) + ", com fontes de dois sites ou mais; ficam de "
                         "fora: " + "; ".join(f"{txt(x)}, {motivo[id(x)]}" for x in fora))
        return res, ocorr
    if len(sites) == 1:
        # um site só: fica a 1ª fonte dele na ordem de preferência (o artigo da temporada antes da lista da liga)
        f1 = next(f for f in fontes if f["artilheiros"])
        res = [x for x in fatos if f1["fonte"] in x["fontes"]]
        fora = [x for x in fatos if x not in res]
        if fora:
            ocorr.append(f"artilheiro: fica o de {f1['fonte']} ({'; '.join(txt(x) for x in res)}), a única fonte além da "
                         f"outra do mesmo site, que diverge: " + "; ".join(txt(x) for x in fora))
        return res, ocorr
    if fatos:
        ocorr.append("artilheiro: as fontes divergem e nenhuma versão tem duas fontes (fica sem artilheiro): "
                     + "; ".join(txt(x) for x in fatos))
    return [], ocorr
