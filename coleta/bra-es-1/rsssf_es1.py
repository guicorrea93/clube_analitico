"""Leitura das páginas do Campeonato Capixaba da RSSSF Brasil (data/coleta/bra-es-1/rsssfbrasil/es{ano}.htm).
Copiado do Acreano (coleta/bra-ac-1/rsssf_ac1.py), que veio do Rondoniense, do Sul-Mato-Grossense e do Sergipano.

Usa o leitor comum (coleta/comum/rsssf.py), copiado do Baiano (coleta/bra-ba-1/rsssf_ba1.py), de onde vêm as correções
genéricas: a data "dd/Mon" na frente do jogo, as súmulas em caixa alta que repetem o jogo da lista, o grupo de cada jogo
pelas tabelas da fase, a linha de tabela de clube empatado sem a posição, o público "Att:" e as frases "X are
qualified". As correções de cada página ficam em CORRECOES, com o motivo; o nome em português das fases estranhas, em
FASE_ANO.

Uso: python coleta/bra-es-1/rsssf_es1.py [temporada ...]     (sem temporada: todas; com uma, lista as divergências)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum"))
sys.path.insert(0, str(AQUI))
import rsssf  # noqa: E402
from observacao import penaltis_da_nota  # noqa: E402
from edicoes import PASTA_DADOS, TEMPORADAS, ano_de, pagina_rsssf  # noqa: E402

rsssf.PASTA = PASTA_DADOS / "rsssfbrasil"
rsssf.MODELO = "es{ano}.htm"
rsssf.QUEBRA_BLOCOS = True   # <P>/<PRE>/<H2> sem <br>: o título ficava colado no jogo
rsssf.RESULTADO_SEM_PLACAR = True   # "[X won]", "[Tie]", "bt", "W0-0", "WO x 0" (revisão de 23/12, item 1)


def _data_mes(t: str) -> str:
    """"13/Aug  Grêmio 5-0 Cruzeiro": a data com o mês por extenso na frente do jogo vai para o formato "[Aug 13]"
    que o leitor comum entende; também com o ano ("02/Jan/1955 ...": "[Jan 02, 1955]")."""
    return re.sub(r"^([ \t]*)(\d{1,2})/([A-Za-z]{3})(?:/(\d{4}))?\b\.?[ \t]+",
                  lambda m: f"{m[1]}[{m[3].capitalize()} {m[2]}{', ' + m[4] if m[4] else ''}] ", t, flags=re.M)


def _dia_mes(t: str) -> str:
    """Páginas antigas (até 1960): a data sem colchete na frente do jogo ("09 Oct   Cachoeira 2-1 Cruzeiro",
    "13 Oct 1946  Guarany Bagé 2-3 Grêmio Santanense") ou sozinha na linha ("07 Dec"): vira "[Oct 09] ..." /
    "[Oct 13, 1946] ...", que o leitor comum entende."""
    def troca(m) -> str:
        return f"{m[1]}[{m[3][:3].capitalize()} {m[2]}{', ' + m[4] if m[4] else ''}]{' ' if m[5] else ''}{m[5] or ''}"
    return re.sub(rf"^([ \t]*)(\d{{1,2}})[ \t]+({rsssf.MES_EN}|{rsssf.MES_PT})\.?(?:[ \t]+(\d{{4}}))?,?[ \t]*(?:[ \t]+(\S[^\n]*))?$",
                  troca, t, flags=re.M | re.I)


def _data_tracos(t: str) -> str:
    """1959: vários jogos na mesma linha, cada um com a data "10-Abr-1960" na frente: cada jogo vai para uma linha, com a
    data no formato "[Abr 10, 1960]" (1960: "22-Jan-61", ano com dois dígitos). Também a data sozinha na linha, sem
    colchete, com o mês na frente ("Jan 19", 2013)."""
    ano = lambda a: a if len(a) == 4 else f"19{a}" if int(a) > 30 else f"20{a}"
    t = re.sub(r"[ \t]*\b(\d{1,2})-([A-Za-z]{3})-(\d{4}|\d{2})\b[ \t]*", lambda m: f"\n[{m[2]} {m[1]}, {ano(m[3])}] ", t)
    return re.sub(rf"(?m)^[ \t]*({rsssf.MES_EN})[ \t]+(\d{{1,2}})[ \t]*$", r"[\1 \2]", t, flags=re.I)


def _prorrogacao(t: str) -> str:
    """Páginas antigas: a prorrogação numa linha depois do jogo ("Prorrogação: Gaúcho 2-0", "Prorrogação (20 Minutos):
    0-0", "Primeira Prorrogação: 0-0  Segunda Prorrogação: 1-0"), às vezes com o título seguinte colado ("Prorrogação: 1-0
    FINAL"): o placar da prorrogação vira nota do jogo de cima ("[prorrogação: Gaúcho 2-0]") e o resto da linha fica na
    linha de baixo."""
    pro = r"(?:Primeira |Segunda )?Prorroga[çc][ãa]o[^:\n]*:\s*((?:[\wÀ-úº.]+(?: [\wÀ-úº.]+)*? )?\d+\s*-\s*\d+)"
    def troca(m) -> str:
        notas = "".join(f"  [prorrogação: {re.sub(r'\s+', ' ', x)}]" for x in re.findall(pro, m[2]))
        resto = re.sub(rf"\s*{pro}\s*", " ", m[2]).strip()
        return f"{m[1].rstrip()}{notas}" + (f"\n{resto}" if resto else "")
    # duas prorrogações em linhas seguidas ("Primeira Prorrogação: 0-0" / "Segunda Prorrogação: 1-0"): numa linha só
    t = re.sub(r"(?m)^([ \t]*(?:Primeira |Segunda )?Prorroga[^\n]*)\n(?:[ \t]*\n)*(?=[ \t]*(?:Primeira |Segunda )?Prorroga)",
               r"\1  ", t)
    return re.sub(rf"(?m)^([^\n]*\d\s*[-x]\s*\d[^\n]*)\n(?:[ \t]*\n)*[ \t]*((?:{pro}[ \t]*)+[^\n]*)$", troca, t)


def _somar_prorrogacao(jogos: list) -> None:
    """Gols da prorrogação somados ao placar (como no Carioca de 1921): "[aet 1-0]", "[prorrogação: Gaúcho 2-0]",
    "(extra time: 3-0)", "[X win 2-0 in extra time]". Sem clube, o placar está na ordem da linha da página (no jogo de
    volta de "A 0-0 1-1 B [aet 0-1]", a ordem é A-B, ao contrário do jogo). O placar dos 90 minutos fica na nota."""
    pad = re.compile(r"(?i)(?:\baet|prorroga[çc][ãa]o|extra time)\s*:?\s*(?:([A-Za-zÀ-ú.]+(?: [A-Za-zÀ-ú.]+)*?)\s+)?(\d+)\s*-\s*(\d+)"
                     r"|\b([A-Za-zÀ-ú.]+(?: [A-Za-zÀ-ú.]+)*?)\s+win\s+(\d+)\s*-\s*(\d+)\s+in extra time")
    for k, j in enumerate(jogos):
        if j.gm is None:
            continue
        achados = pad.findall(j.nota or "")
        if not achados:
            continue
        volta = k > 0 and jogos[k - 1].linha == j.linha and (jogos[k - 1].mandante, jogos[k - 1].visitante) == (j.visitante, j.mandante)
        a_m = a_v = 0
        for c1, x1, y1, c2, x2, y2 in achados:
            clube, x, y = (c1, x1, y1) if x1 else (c2, x2, y2)
            x, y = int(x), int(y)
            if clube and rsssf.chave(clube)[:4] in (rsssf.chave(j.visitante)[:4],) and rsssf.chave(clube)[:4] != rsssf.chave(j.mandante)[:4]:
                a_m, a_v = a_m + y, a_v + x
            elif clube or not volta:
                a_m, a_v = a_m + x, a_v + y
            else:
                a_m, a_v = a_m + y, a_v + x
        if a_m or a_v:
            j.nota = f"{j.nota}; 90 minutos: {j.gm}-{j.gv}; prorrogação: {a_m}-{a_v}".strip("; ")
            j.gm, j.gv = j.gm + a_m, j.gv + a_v


ORDINAIS = {i: n for i, n in enumerate("Zero Primeiro Segundo Terceiro Quarto Quinto Sexto Sétimo Oitavo Nono Décimo".split())}
ORDINAL_DE = {n: i for i, n in ORDINAIS.items()}

MESES_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def _data_barra(t: str) -> str:
    """1976, 1989...: jogos em duas colunas, cada um com a data "26/02/89-" colada na frente ("26/02/89-Caxias 0x2
    Esportivo      01/03/89-Juventude 2x1 São Paulo(rg)"): cada jogo vai para uma linha, com a data "[Feb 26, 1989]";
    os pênaltis colados ao nome ("Juventude(4x5)") viram "[pen 4-5]"."""
    def data(m) -> str:
        a = int(m[3])
        return f"\n[{MESES_EN[int(m[2]) - 1]} {int(m[1])}, {a + 1900 if a > 30 else a + 2000}] "
    t = re.sub(r"[ \t]*\b(\d{1,2})/(\d{1,2})/(\d{2})\s*-\s*(?=\S)", data, t)
    t = re.sub(r"\(\s*(\d+)\s*x\s*(\d+)\s*\)[ \t]*$", r"  [pen \1-\2]", t, flags=re.M)
    # placar "1x2" -> "1-2" (com a data na mesma linha, o leitor comum só reconhece o placar com traço)
    return re.sub(r"(?m)^(\[[^\]\n]+\][^\n]*?\s)(\d{1,2})x(\d{1,2})(?=\s|$)", r"\1\2-\3", t)


def _empatados(t: str) -> str:
    """Linha de tabela de clube empatado sem o número da posição ("  .Renascença  15  6  4  5  27-24  16"): ganha a
    posição da linha de cima (o leitor comum só lê linha de tabela que começa com o número)."""
    saida, pos = [], None
    for l in t.splitlines():
        m = re.match(r"^\s*(\d{1,2})\s*\.\s*\D", l)
        if m:
            pos = m.group(1)
        elif pos and re.match(r"^\s+\.[^\s.]", l):
            l = re.sub(r"^\s+\.", f" {pos}.", l, count=1)
        saida.append(l)
    return "\n".join(saida)


_MESES_EN = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def _data_ano_na_frente(t: str, temporada: str | None = None) -> str:
    """Baiano (páginas do livro do Nirez, 1939-1999): "23/04/39 Penarol 5-3 Ferroviário" e "27/01/90 Tiradentes 1 x 0
    Ferroviário", a data com o ano na frente de cada jogo -> "[Apr 23, 1939] Penarol 5-3 Ferroviário". O ano de dois
    dígitos é do século do ano da página (o leitor só aceita a data de outro ano quando ela traz o ano)."""
    def troca(m):
        d, mes, a = int(m[1]), int(m[2]), m[3]
        if not 1 <= mes <= 12 or not 1 <= d <= 31:
            return m[0]
        if len(a) == 4:
            ano = int(a)
        elif temporada:   # o século da temporada ("28/08/27" na página de 1927 é 1927, não 2027)
            base = ano_de(temporada)
            ano = base // 100 * 100 + int(a)
            ano -= 100 if ano > base + 1 else 0
        else:
            ano = (1900 if int(a) > 30 else 2000) + int(a)
        jogo = re.sub(r"(\S)[ \t]+(\d{1,2})[ \t]*[xX×][ \t]*(\d{1,2})[ \t]+(?=\S)", r"\1 \2-\3 ", m[4])
        return f"[{_MESES_EN[mes - 1]} {d}, {ano}] {jogo}"
    return re.sub(r"(?m)^[ \t]*(\d{1,2})[/.-](\d{1,2})[/.-](\d{2}|\d{4})[ \t]+(\S[^\n]*)$", troca, t)   # Baiano: "11-05-1944"



def _data_pontos(t: str) -> str:
    """"26.01.69" sozinha na linha, com o jogo "Ferroviário 1 x 0 Tiradentes" embaixo (1941-1992) -> "[Jan 26, 1969]" e
    "Ferroviário 1-0 Tiradentes"; e "05.03-Ceará 2x1 Ferroviário   08.03-Fortaleza 4x0 Calouros do ar" (1995, duas
    colunas, sem o ano) -> um jogo por linha, com "[Mar 5]"."""
    def data(m):
        d, mes = int(m[1]), int(m[2])
        if not 1 <= mes <= 12 or not 1 <= d <= 31:
            return m[0]
        if not m[3]:
            return f"[{_MESES_EN[mes - 1]} {d}]"
        ano = int(m[3]) if len(m[3]) == 4 else (1900 if int(m[3]) > 30 else 2000) + int(m[3])
        return f"[{_MESES_EN[mes - 1]} {d}, {ano}]"
    t = re.sub(r"[ \t]{3,}(?=\d{2}\.\d{2}-\S)", "\n", t)   # duas colunas
    t = re.sub(r"(?m)^[ \t]*(\d{2})\.(\d{2})-(?=\S)", lambda m: data((m[0], m[1], m[2], "")) + " ", t)
    t = re.sub(r"(?m)^[ \t]*(\d{1,2})\.[ \t]*(\d{1,2})\.(\d{2}|\d{4})[ \t]*$", data, t)   # " 3. 9.1978" (BRMT1-002)
    # placar "1 x 0" / "2x1" numa linha de jogo (nome, placar, nome)
    return re.sub(r"(?m)^([ \t]*(?:\[[^\]\n]*\][ \t]*)?[A-Za-zÀ-ú][^\n\d]*?[A-Za-zÀ-ú.)])[ \t]*(\d{1,2})[ \t]*[xX×][ \t]*(\d{1,2})"
                  r"[ \t]*(?=[A-ZÀ-Ýa-zà-ý])", r"\1 \2-\3 ", t)


for _t in TEMPORADAS:
    _arq = pagina_rsssf(_t)
    rsssf.CORRECOES.setdefault(_arq, []).append((lambda t, _a=_t: _data_ano_na_frente(t, _a), None,
                                                  "data \"23/04/39\" na frente de cada jogo"))
    rsssf.CORRECOES[_arq].append((_data_pontos, None, "data \"26.01.69\" sozinha na linha e placar \"1 x 0\""))
    rsssf.CORRECOES.setdefault(_arq, []).append((_data_mes, None, "data com o mês por extenso na frente do jogo"))
    rsssf.CORRECOES[_arq].append((_dia_mes, None, "data \"09 Oct\" sem colchete na frente do jogo (páginas antigas)"))
    rsssf.CORRECOES[_arq].append((_data_tracos, None, "data \"10-Abr-1960\" na frente de cada jogo, vários na mesma linha"))
    rsssf.CORRECOES[_arq].append((_data_barra, None, "jogos em duas colunas com a data \"26/02/89-\" colada"))
    rsssf.CORRECOES[_arq].append((r"(?<![\dº])(\d{1,2})\s*\.\s*(?:RI\b|R\.\s?I\.|Regimento\b|Reg\.)",
                                  lambda m: f"{ORDINAIS[int(m[1])]} RI",
                                  "\"9. RI\" / \"9.Regimento\" (o clube do 9º Regimento de Infantaria): o leitor comum recusa "
                                  "nome com número; lê \"Nono RI\" e ler() devolve \"9º RI\""))
    rsssf.CORRECOES[_arq].append((r"\b14 Livramento\b", "14 de Julho", "\"14 Livramento\": o 14 de Julho de Livramento"))
    rsssf.CORRECOES[_arq].append((r"(?<=[A-Za-zÀ-ú])\s?\(([A-Z]{3,4}|[a-z]{2,4})[)}]", lambda m: f"/{m[1].upper()}",
                                  "cidade de três letras entre parênteses (\"BRASIL(PEL)\", \"BRASIL(FAR)\", \"GUARANY(GAR)\"): o "
                                  "leitor comum tira o parêntese do fim do nome; vira \"BRASIL/PEL\""))
    rsssf.CORRECOES[_arq].append((r"(?m)^[ \t]*Note\(s\):\s*Pk:[^\n]*$", "", "pênaltis repetidos na súmula (o jogo da lista já tem)"))
    rsssf.CORRECOES[_arq].append((r"(?m)^([^\n\[]*\d\s*-\s*\d[^\n]*)(\n[ \t]*\[[^\n]*\])?\n[ \t]*Pk:\s*(.+?)\s+(\d+)\s*-\s*(\d+)[ \t]*",
                                  r"\1  [\3 \4-\5 on pen]\2\n",
                                  "pênaltis numa linha depois do jogo (\"Pk: Cruzeiro 5-4\"): vira nota do jogo de cima"))
    rsssf.CORRECOES[_arq].append((_prorrogacao, None, "linha \"Prorrogação: ...\" depois do jogo vira nota dele"))
    rsssf.CORRECOES[_arq].append((r"^(\[[^\]\n]{3,14}\])(?=[^\s\d])", r"\1 ", "data colada ao nome (\"[Fev 27]São Luiz\")"))
    rsssf.CORRECOES[_arq].append((r"^(\[[A-Za-z]{3} \d{1,2}\])[ \t]+(\d{2})[ \t]+", lambda m: f"{m[1][:-1]}, 19{m[2]}] ",
                                  "ano com dois dígitos depois da data (\"[Dez 28] 52 ...\")"))
    rsssf.CORRECOES[_arq].append((r"(\d)[ \t]*–[ \t]*(\d)", r"\1-\2", "placar com travessão (\"1–2\")"))
    rsssf.CORRECOES[_arq].append((r"^([A-ZÀ-Ý][^\n(\[]*\bare (?:qualified|relegated|promoted)\b[^\n]*)$", r"(\1)",
                                  "frase (\"X are qualified ...\"), não título de fase"))
    rsssf.CORRECOES[_arq].append((r"[ \t]+Att:[ \t]*([\d.,]+)[ \t]*$", r"  att: \1", "público \"Att: 535\" (o leitor lê \"att:\")"))
    rsssf.CORRECOES[_arq].append((r"^([ \t]*\d{1,2})[ \t]*[°º][ \t]*", r"\1. ", "posição na tabela com \"°\" / \"º\" (\"1° Grêmio\")"))
    rsssf.CORRECOES[_arq].append((r"^[ \t]*(Classifica[çc][ãa]o\b[^\n]*)$", r"Tabela - \1",
                                  "\"Classificação Final - Primeira Fase:\" é o título da tabela, não uma fase nova"))
    rsssf.CORRECOES[_arq].append((_empatados, None, "linha de tabela de clube empatado sem o número da posição"))

MESES_PT = "jan fev mar abr mai jun jul ago set out nov dez".split()


def _data_barra_mes(t: str) -> str:
    """"[12/mai]" (dia/mês por extenso): vira "[mai 12]", que o leitor comum entende."""
    return re.sub(r"\[(\d{1,2})/([a-zç]{3})\]", r"[\2 \1]", t, flags=re.I)


def _data_traco_mes(t: str) -> str:
    """1917, 1980, 1985: vários jogos na mesma linha, cada um com a data "29-abr" na frente: um jogo por linha, com a data
    "[abr 29]"."""
    return re.sub(rf"[ \t]*\b(\d{{1,2}})-({'|'.join(MESES_PT)})\b[ \t]*", lambda m: f"\n[{m[2]} {m[1]}] ", t, flags=re.I)


def _datas_na_linha(t: str) -> str:
    """1932: vários jogos na mesma linha, cada um com a data "[May 22]" na frente: um jogo por linha."""
    return re.sub(r"(?<=\S)[ \t]+(\[[A-Z][a-z]{2} \d{1,2}(?:, \d{4})?\])", r"\n\1", t)


def _placar_depois_do_nome(t: str) -> str:
    """1994: "Apucarana 0 x Grêmio Maringá 0" (o placar depois de cada nome) e a data "2/2" sozinha na linha: viram
    "Apucarana  0-0  Grêmio Maringá" e "[Feb 2]"."""
    t = re.sub(r"(?m)^[ \t]*(\S.*?)\s+(\d{1,2})\s+x\s+(\S.*?)\s+(\d{1,2})[ \t]*$", r"\1  \2-\4  \3", t)
    return re.sub(r"(?m)^[ \t]*(\d{1,2})/(\d{1,2})[ \t]*$", lambda m: f"[{MESES_EN[int(m[2]) - 1]} {int(m[1])}]", t)


def _planilha_ano(ano: int):
    """2026: "06/01   20:00   São Joseense   2-0   Galo Maringá" (dia/mês e hora na frente): vira "[Jan 6, 2026] São
    Joseense  2-0  Galo Maringá"."""
    def f(t: str) -> str:
        return re.sub(r"(?m)^[ \t]*(\d{1,2})/(\d{1,2})[ \t]+\d{1,2}:\d{2}[ \t]+",
                      lambda m: f"[{MESES_EN[int(m[2]) - 1]} {int(m[1])}, {ano}] ", t)
    return f


def _wo_traco(t: str) -> str:
    """"Água Verde  W-O  Coritiba": W.O. sem dizer quem venceu; vira "awd" (o vencedor sai da tabela publicada, como no
    Carioca)."""
    return re.sub(r"(?m)^([ \t]*\S[^\n]*?)[ \t]+W-O[ \t]+(\S[^\n\[]*?)[ \t]*$", r"\1  awd  \2  [W.O.]", t)


MESES_EN = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def _data_pontos(t: str) -> str:
    """"13.03.1938" (ou "16.04.1939 Guarany 1-4 Operário") no começo da linha -> "[Mar 13, 1938]", que o leitor entende."""
    return re.sub(r"(?m)^[ \t]*(\d{1,2})\.[ \t]*(\d{1,2})\.(\d{4})[ \t]*",   # " 3. 9.1978" (BRMT1-002)
                  lambda m: f"[{MESES_EN[int(m[2]) - 1]} {int(m[1])}, {m[3]}] " if 1 <= int(m[2]) <= 12 else m[0], t)


def _planilha_2026(t: str) -> str:
    """Semifinais e final de 2026: "14/02/26 16:00 Operário-PR 2x2 Coritiba" -> "[Feb 14, 2026] Operário-PR 2-2 Coritiba"."""
    return re.sub(r"(?m)^(\d{2})/(\d{2})/26[ \t]+\d{1,2}:\d{2}[ \t]+(.+?)[ \t]+(\d+)[ \t]*[x-][ \t]*(\d+)[ \t]+(.+?)[ \t]*$",
                  lambda m: f"[{MESES_EN[int(m[2]) - 1]} {int(m[1])}, 2026] {m[3]}  {m[4]}-{m[5]}  {m[6]}", t)


_JOGO_2024 = re.compile(r"(?m)^[ \t]*(\S.*?)[ \t]+(\d+)[x-](\d+)[ \t]+(\S.*?)[ \t]+(?:Dom|Seg|Ter|Qua|Qui|Sex|S[áa]b),[ \t]*"
                        r"(\d{1,2})/(\d{1,2})[ \t]+\S+(?:[ \t]+(.*?))?[ \t]*$")
_GOL_2024 = re.compile(r"(\d+)'(?:\+\d+)?\s*([12])T\s+(.+?)\s*(?:\(([^()]+)\)|/(\w+))")   # "(BF)" ou "/ATL"


def _ficha_2024(t: str) -> str:
    """2024: "Bahia de Feira   6x1 Jacobina   Dom, 14/01 16h   Arena Cajueiro   02' 1T Cleyton (BF), ..., 41' 1T Lucas Pezão
    (JACO)" -> "[Jan 14, 2024] Bahia de Feira  6-1  Jacobina" e os autores entre colchetes ("Cleyton 2, ...; Lucas Pezão
    41"). O lado de cada gol sai da sigla: a que tem tantos gols quanto o placar de um dos lados; empate de contagem, a
    sigla que começa como o nome do clube."""
    def troca(m):
        mand, gm, gv, vis, dia, mes, resto = m[1], int(m[2]), int(m[3]), m[4], int(m[5]), int(m[6]), m[7] or ""
        gols = [(int(g[1]) + (45 if g[2] == "2" else 0), g[3].strip(), g[4] or g[5]) for g in _GOL_2024.finditer(resto)]
        linha = f"[{MESES_EN[mes - 1]} {dia}, 2024] {mand}  {gm}-{gv}  {vis}"
        if not gols or len(gols) != gm + gv:
            return linha
        siglas = {sg for _, _, sg in gols}
        conta = {sg: sum(1 for *_, x in gols if x == sg) for sg in siglas}
        casa = {sg for sg in siglas if conta[sg] == gm and gm != gv}
        if len(casa) != 1:
            casa = {sg for sg in siglas if mand[:1].upper() == sg[:1].upper() != vis[:1].upper()}
        if len(casa) > 1 or (not casa and gm):
            return linha
        lado = lambda sgs: ", ".join(f"{n} {mi}" for mi, n, sg in gols if sg in sgs)
        return f"{linha}\n [{lado(casa)}; {lado(siglas - casa)}]"
    return _JOGO_2024.sub(troca, t)


# correções de cada página, com o motivo (a mesma página pode estar em mais de um grupo: as listas se somam)
# público com ponto de milhar no fim da linha do jogo ("Juazeiro  1-3 Bahia de Feira  1.968"): o leitor recusava o jogo
_PUBLICO_NO_FIM = (r"^(\S.*?\d+-\d+\s+\S.*?)\s+\d{1,3}(?:\.\d{3})*(?:\s*\((?:em|in)\s[^)]*\))?\s*$", r"\1",
                   "público \"1.968\" no fim da linha do jogo, às vezes com a cidade \"(em Serrinha)\"")
_MESES_NUM = dict(zip(range(1, 13), ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")))


def _finais_1949(t: str) -> str:
    """1949: as finais em blocos ("Finais do Campeonato:", "27/11 - Primeiro Jogo:"); sem isso as quatro ficavam com a
    data e a fase do último jogo do 2º turno (20/11), e a 4ª (Bahia 2-0 Ypiranga, 18/12) saía como repetida da 2ª
    (BRABA1-003)."""
    t = re.sub(r"(?m)^[ \t]*Finais do Campeonato:[ \t]*$", "Final:", t)
    return re.sub(r"(?m)^[ \t]*(\d{1,2})/(\d{1,2})[ \t]*-[ \t]*\w+[ \t]+Jogo:[ \t]*$",
                  lambda m: f"[{_MESES_NUM[int(m[2])]} {int(m[1])}]", t)


_NOTA_ASTERISCO = (r"(?m)^[ \t]*(\*[^\n]*?)[ \t]*$", r"(\1)", "linha com \"*\" (\"* classificados para final\") é nota, não fase")
_MESES_LONGOS = {m[:3].lower(): m[:3] for m in ("January", "February", "March", "April", "May", "June", "July", "August",
                                                "September", "October", "November", "December")}


def _data_por_extenso(t: str) -> str:
    """1999: "April 3rd:" / "June 13th:" sozinha na linha -> "[Apr 3]" (sem isso, os jogos de abril a junho ficavam com a
    data de 28/03); "??/03" e "??/05" (1988, dia desconhecido) -> "[unknown]"."""
    t = re.sub(r"(?mi)^[ \t]*(january|february|march|april|may|june|july|august|september|october|november|december)[ \t]+"
               r"(\d{1,2})(?:st|nd|rd|th)?[ \t]*:?[ \t]*$", lambda m: f"[{_MESES_LONGOS[m[1][:3].lower()]} {int(m[2])}]", t)
    return re.sub(r"(?m)^[ \t]*\?\?/\d{2}[ \t]+", "[unknown]\n", t)


def _sem_placar_com_vencedor(t: str) -> str:
    """1987 ("Operário bt Aquidauana") e 1988 ("Ubiratan won Douradense", "Corumbaense lost Douradense"): vitória sem o
    placar, como no Alagoano de 1988 e no Mineiro ("A bt B"): "awd", sem gols, com o vencedor na nota. Os empates sem placar
    ("drew") e os resultados com dúvida da própria página ("[EASA won?]", "[drew?]") ficam de fora."""
    def troca(m) -> str:
        if "?" in (m[4] or ""):
            return f"{m[1]}({m[2]} {m[3]} {m[5]}{m[4] or ''})"   # dúvida da página: vira nota, não jogo
        venc = m[5] if m[3] == "lost" else m[2]
        return f"{m[1]}{m[2]}  awd  {m[5]}  [score unknown; victory awarded to {venc}]"
    return re.sub(r"(?m)^([ \t]*(?:\[[^\]\n]*\][ \t]*)?)(\S.*?)[ \t]+(bt|won|lost)[ \t]+(?=\S)(?:(?P<v>.*?)[ \t]*(\[[^\]\n]*\])?)$",
                  lambda m: troca((None, m[1], m[2], m[3], m[5], m["v"])), t)


def _datas_no_fim(t: str) -> str:
    """2011-2012: as datas da ida e da volta no fim da linha ("Aquidauanense  1-3 2-2  Naviraiense  [Apr 11 and 14]") vão
    para a linha de cima, onde o leitor comum as lê (a 1ª data para a ida, a 2ª para a volta)."""
    return re.sub(rf"(?mi)^([ \t]*\S[^\n\[]*?\d-\d[^\n\[]*?)[ \t]*(\[{rsssf.MES_EN}\.?[ \t]+\d{{1,2}}[ \t]+and[ \t]+\d{{1,2}}\])[ \t]*$",
                  r"\2\n\1", t)


def _data_e_hora(t: str) -> str:
    """2021 em diante: "07/07/2021  19h00  Galvez EC  0-0  Náuas" (data e hora na frente do jogo) -> "[Jul 7, 2021] Galvez
    EC  0-0  Náuas" (sem isso a hora entrava no nome do clube)."""
    return re.sub(r"(?m)^[ \t]*(\d{1,2})/(\d{1,2})/(\d{4})[ \t]+\d{1,2}h\d{0,2}[ \t]+",
                  lambda m: f"[{MESES_EN[int(m[2]) - 1]} {int(m[1])}, {m[3]}] " if 1 <= int(m[2]) <= 12 else m[0], t)


_MES_PT_EN = {"jan": "Jan", "fev": "Feb", "mar": "Mar", "abr": "Apr", "mai": "May", "jun": "Jun", "jul": "Jul", "ago": "Aug",
              "set": "Sep", "out": "Oct", "nov": "Nov", "dez": "Dec"}


def _data_mes_pt(t: str) -> str:
    """Capixaba (1970-1977): "29/jul/1970" (ou "04/jul/76") sozinha na linha ou na frente do jogo -> "[Jul 29, 1970]"."""
    def troca(m):
        mes = _MES_PT_EN.get(m["mes"].lower()) or next((x for x in MESES_EN if x.lower() == m["mes"].lower()), None)
        if not mes:
            return m[0]
        a = int(m["ano"])
        a = a if a > 999 else (1900 + a if a > 30 else 2000 + a)
        return f"{m['esp']}[{mes} {int(m['dia'])}, {a}]" + (f" {m['resto']}" if m["resto"] else "")
    return re.sub(r"(?mi)^(?P<esp>[ \t]*)(?P<dia>\d{1,2})/(?P<mes>[a-z]{3})/(?P<ano>\d{4}|\d{2})\b[ \t]*(?:-[ \t]*)?"
                  r"(?P<resto>\S[^\n]*)?$", troca, t)


def _wo_zero(t: str) -> str:
    """"CAXIAS W0-0 AMERICANO" (1944, 1970: o zero no lugar do "O") -> "WO-0", o W.O. que o leitor comum entende (vitória
    do mandante); "0-W0" -> "0-WO"."""
    t = re.sub(r"(?<=\s)W0-0(?=\s)", "WO-0", t)
    return re.sub(r"(?<=\s)0-W0(?=\s)", "0-WO", t)


def _ida_e_volta_1940(t: str) -> str:
    """1940: "AMERICANO - VILAVELHENSE 5-2, 2-2  AMERICANO - CENTENÁRIO 1-0, 2-4 ...": os dois jogos do campeão contra cada
    um, na mesma linha, sem data nem mando (o Futebol Nacional também põe o Americano na frente nos 14): um jogo por linha,
    o Americano na frente, sem data."""
    def troca(m):
        a, b = m[1].strip(), m[2].strip()
        return f"\n{a}  {m[3]}  {b}  [mando e data desconhecidos]\n{a}  {m[4]}  {b}  [mando e data desconhecidos]\n"
    t = re.sub(r"(?m)^[ \t]*(Others participating clubs and results unknown)[ \t]*$", r"(\1)\nFase única:\n[unknown]", t)
    t = re.sub(r"([A-ZÀ-Ý][A-ZÀ-Ý ]+?)[ \t]+-[ \t]+([A-ZÀ-Ý][A-ZÀ-Ý ]+?)[ \t]+(\d+-\d+),[ \t]*(\d+-\d+)", troca, t)
    return re.sub(r"(?m)^[ \t]*(AMERICANO are champions[^\n]*)$", r"(\1)", t)


def _chave_com_data(t: str) -> str:
    """1992 e 1993: a data da rodada vem antes do nome do grupo ("[Jul 26, 1992]" / "Chave Norte" / jogos / "Chave Sul" /
    jogos), e o leitor comum apaga a data no título do grupo: a data vai de novo depois de cada "Chave"."""
    data, saida = None, []
    for l in t.split("\n"):
        s = l.strip()
        if re.fullmatch(r"\[[A-Z][a-z]{2} \d{1,2}, \d{4}\]", s):
            data = s
        elif re.fullmatch(r"Chave (?:Norte|Sul)", s) and data:
            saida += [s, data]
            continue
        elif re.fullmatch(r"[12]\. Turno|Quartas de finais|Semifina\w*|Fina\w*", s):
            data = None
        saida.append(l)
    return "\n".join(saida)


_ESTADIOS = ("Salvador Costa", "Engenheiro Araripe", "Kleber Andrade", "Kléber Andrade", "Sernamby", "Sernambu",
             "José Olimpio da Rocha", "José Olimpio Perim", "Olimpio Perim", "Robertão", "Sumaré", "José Olívio Soares",
             "Emilio Nemer")


def _penaltis_entre_parenteses(t: str) -> str:
    """2019-2026: os pênaltis entre parênteses no placar ("Rio Branco VNI 0 (3) X (4) 0 Vitória", "Rio Branco FC 2 (4) X 2
    (3) Real Noroeste") -> "Rio Branco VNI  0-0  Vitória  [pen 3-4]"."""
    t = re.sub(r"(?m)^(\S[^\n]*?)[ \t]+(\d+)[ \t]*\((\d+)\)[ \t]*[xX][ \t]*\((\d+)\)[ \t]*(\d+)[ \t]+(\S[^\n]*?)[ \t]*$",
               r"\1  \2-\5  \6  [pen \3-\4]", t)
    return re.sub(r"(?m)^(\S[^\n]*?)[ \t]+(\d+)[ \t]*\((\d+)\)[ \t]*[xX][ \t]*(\d+)[ \t]*\((\d+)\)[ \t]+(\S[^\n]*?)[ \t]*$",
                  r"\1  \2-\4  \6  [pen \3-\5]", t)
_ESTADIO_NO_FIM = re.compile(r"[ \t]+(?:" + "|".join(re.escape(e) for e in _ESTADIOS) + r")\b,?[^\n]*$")


def _planilha_2018_2020(t: str) -> str:
    """2018 (do meio da página em diante), 2019 e 2020: o jogo com a hora na frente ("[Mar 23, 2019] 16:00   A 1-0 B") e o
    estádio e a cidade no fim ("A 0-0 B   Sernamby, São Mateus    16:00"); os autores em "Gols: X; Y"; os pênaltis
    "2 (4) X 2 (3)" e "(2 X 4)" (sozinho na linha, depois do jogo); o W.O. "W (0) X O (3)". O estádio sai (o leitor o lia
    como parte do nome do visitante)."""
    saida = []
    for l in t.split("\n"):
        l = re.sub(r"^(\s*\[[^\]\n]+\])[ \t]+\d{1,2}:\d{2}[ \t]+", r"\1 ", l)   # a hora depois da data
        m = re.match(r"^\s*\((\d+)\s*[xX]\s*(\d+)\)\s*$", l)
        if m and saida:   # pênaltis na linha de baixo
            k = len(saida) - 1
            while k > 0 and (not saida[k].strip() or (saida[k].lstrip().startswith("[")
                                                      and not re.search(r"\d\s*-\s*\d", saida[k]))):
                k -= 1
            saida[k] = f"{saida[k].rstrip()}  [pen {m[1]}-{m[2]}]"
            continue
        l = re.sub(r"(\d+)\s*\((\d+)\)\s*[xX]\s*(\d+)\s*\((\d+)\)(.*)$",
                   lambda m: f"{m[1]}-{m[3]}{_ESTADIO_NO_FIM.sub('', m[5])}  [pen {m[2]}-{m[4]}]", l)
        l = re.sub(r"\bW\s*\(0\)\s*X\s*O\s*\(3\)(.*?)[ \t]+Jogo cancelado[ \t]*$", r" 0-WO\1", l)
        if re.search(r"\d\s*-\s*\d", l) and not re.fullmatch(r"\s*\[[^\]]*\]\s*", l):
            l = _ESTADIO_NO_FIM.sub("", l)
            l = re.sub(r"[ \t]{2,}\d{1,2}:\d{2}[ \t]*$", "", l)
        l = re.sub(r"^[ \t]*Gols:[ \t]*(\S[^\n]*?)[ \t]*$", r"  [\1]", l)
        saida.append(l)
    return "\n".join(saida)


def _linhas_partidas_1979(t: str) -> str:
    """1979: a página é uma tabela HTML com as células quebradas: o nome do visitante continua na linha de baixo ("DESPORTIVA
    8-1 LEÃO DE SÃO" / "MARCOS"; "SANTO ANTÔNIO WO-0" / "VENECIANO") e a linha da tabela também ("01. VITÓRIA 10 06 03 01
    16" / "04 15"): as duas linhas viram uma."""
    linhas = t.split("\n")
    saida, i = [], 0
    while i < len(linhas):
        l = linhas[i].rstrip()
        j = i + 1
        while j < len(linhas) and not linhas[j].strip():
            j += 1
        prox = linhas[j].strip() if j < len(linhas) else ""
        jogo = re.search(r"(?:\d-\d|WO-0|0-WO)(?:[ \t]+\S.*)?$", l) and not l.lstrip().startswith("[")
        if jogo and prox and re.fullmatch(r"[A-ZÀ-Ý][A-ZÀ-Ý ]*", prox):
            linhas[j] = f"{l} {prox}"
            i = j
            continue
        if re.match(r"^\s*\d{2}\s*[.º°]\s", l) and prox and re.fullmatch(r"[\d ]+", prox):
            linhas[j] = f"{l} {prox}"
            i = j
            continue
        saida.append(l)
        i += 1
    return "\n".join(saida)


# correções que vêm antes de todas as outras (antes da troca dos acentos perdidos): página -> correções
_PRIMEIRO: list[tuple[str, list]] = [
    ("es1979.htm", [(_linhas_partidas_1979, None, "nomes e linhas da tabela partidos em duas linhas (células da tabela HTML)")]),
    *[(pagina_rsssf(_t), [(_data_mes_pt, None, "data \"29/jul/1970\" sozinha na linha ou na frente do jogo"),
                          (_wo_zero, None, "W.O. escrito \"W0-0\" (o zero no lugar do \"O\")")]) for _t in TEMPORADAS],
    *[(pagina_rsssf(_t), [(_data_e_hora, None, "data e hora (\"07/07/2021  19h00\") na frente do jogo")]) for _t in TEMPORADAS],
]

# correções de cada página do Capixaba (as listas da mesma página se somam)
_POR_PAGINA: list[tuple[str, list]] = [
    # 1936: o campeonato da capital (um jogo conhecido) e a final estadual contra o campeão do Sul (Comercial de Castelo)
    ("es1936.htm", [(r"(?m)^[ \t]*Campeonato de Vitória[ \t]*$", "Primeira fase:", "o campeonato da capital é a 1ª fase"),
                    (r"(?m)^[ \t]*Campeonato do Sul[ \t]*$", "(Campeonato do Sul)", "o campeonato do Sul (sem jogos): nota"),
                    (r"(?m)^[ \t]*Estadual[ \t]*$", "Final:", "a final estadual (Rio Branco x Comercial de Castelo)")]),
    # 1940: só os jogos do campeão, ida e volta na mesma linha, sem data nem mando ("AMERICANO - VILAVELHENSE 5-2, 2-2")
    ("es1940.htm", [(_ida_e_volta_1940, None, "os jogos do campeão em pares \"A - B 5-2, 2-2\" na mesma linha")]),
    # 1944: o campeonato da capital (só os jogos do Caxias, sem data), o do interior (sem jogos) e a final
    ("es1944.htm", [(r"(?m)^[ \t]*Championship of Vitória[ \t]*$", "Primeira fase:\n[unknown]",
                     "o campeonato da capital é a 1ª fase (jogos sem data)"),
                    (r"(?m)^[ \t]*Championship of Countryside[ \t]*$", "(Championship of Countryside)",
                     "o campeonato do interior (sem jogos): nota"),
                    (r"(?m)^[ \t]*Finals[ \t]*$", "Final:\n[unknown]", "a final, sem data na página")]),
    # 1953: os jogos do campeão na Taça Cidade de Vitória (o campeonato da capital) vêm sem título
    ("es1953.htm", [(r"(?m)^(Others participating clubs and results unknown)[ \t]*$", r"(\1)\nPrimeira fase:",
                     "os jogos do campeão da capital são a 1ª fase")]),
    # 1973: o desempate do 2º turno numa linha só ("Tie-Break Match: Rio Branco 1-0 Vitória")
    ("es1973.htm", [(r"(?m)^[ \t]*Tie-Break Match:[ \t]*(\S[^\n]*\d-\d[^\n]*)$", r"Tie-Break Match:\n\1",
                     "o desempate do 2º turno: título e jogo na mesma linha")]),
    # 1976: os grupos da 1ª fase com o cabeçalho das colunas na mesma linha ("Group A            PG   J ...")
    ("es1976.htm", [(r"(?m)^(Group [A-Z])[ \t]{3,}(PG\b[^\n]*)$", r"\1\n\2", "nome do grupo e cabeçalho da tabela na mesma linha")]),
    # 1980: os grupos da 1ª fase ("NORTHERN GROUP/GRUPO NORTE:")
    ("es1980.htm", [(r"(?m)^[ \t]*NORTHERN GROUP/GRUPO NORTE:?[ \t]*$", "Grupo Norte", "o grupo Norte da 1ª fase"),
                    (r"(?m)^[ \t]*SOUTHERN GROUP/GRUPO SUL:?[ \t]*$", "Grupo Sul", "o grupo Sul da 1ª fase")]),
    # 1981: a decisão do campeonato entre os vencedores dos turnos ("Finais do Campeonato")
    ("es1981.htm", [(r"(?m)^[ \t]*Finais do Campeonato[ \t]*$", "Final:", "a decisão do campeonato é a final")]),
    # 1983: "1. turno" e "2. turno" dentro de cada fase (as duas fases são os turnos do campeonato): saem
    ("es1983.htm", [(r"(?m)^[ \t]*[12]\. turno[ \t]*$", "", "o turno e o returno de dentro de cada fase não são fase")]),
    # 1988: o turno e o returno da 1ª fase, com os grupos Sul e Norte (as tabelas): o "Primeiro Turno" e o "Segundo
    # Turno" não são fase
    ("es1988.htm", [(r"(?m)^[ \t]*(Primeiro|Segundo) Turno[ \t]*$", "", "o turno e o returno de dentro da 1ª fase não são fase"),
                    (r"(?m)^[ \t]*Group (Sul|Norte)[ \t]*$", r"Grupo \1", "os grupos da 1ª fase")]),
    # 1992 e 1993: a data da rodada antes do nome do grupo ("Chave Norte")
    *[(f"es{_a}.htm", [(_chave_com_data, None, "a data da rodada antes do nome do grupo")]) for _a in (1992, 1993)],
    # 1994: "Muniz Freire 2-1Mariano" (sem o espaço)
    ("es1994.htm", [(r"(\d-\d)(Mariano)", r"\1 \2", "placar colado ao nome do visitante"),
                    # o "Aracruz 1-2 Colatina" de 24/04 é o Aracruz x São Mateus do 1º turno: a página traz o Aracruz x
                    # Colatina três vezes e o São Mateus x Aracruz uma vez só, e com o jogo trocado as linhas do São Mateus
                    # (30 16 8 6 55-32) e do Colatina (30 8 8 14 30-39) da tabela final fecham
                    (r"(?m)^(Alfredo Chaves 2-4 Rio Branco[ \t]*\nAracruz 1-2 )Colatina", r"\1São Mateus",
                     "o Aracruz 1-2 de 24/04 é contra o São Mateus (a tabela final), não o Colatina")]),
    # 1995: a 1ª e a 2ª fase têm turno e returno ("First Stage", "Second Stage") dentro dos grupos (as tabelas)
    ("es1995.htm", [(r"(?m)^[ \t]*(First|Second) Stage[ \t]*$", "", "o turno e o returno de dentro de cada fase não são fase")]),
    # 1996: a 1ª fase em dois grupos, cada um com turno, returno e a decisão do grupo; a 2ª fase em dois grupos; a fase
    # final em dois turnos
    ("es1996.htm", [(r"(?m)^[ \t]*(First|Second) Stage[ \t]*$", "", "o turno e o returno de dentro de cada fase não são fase"),
                    (r"(?m)^[ \t]*Northern Group[ \t]*$", "Grupo Norte", "o grupo Norte"),
                    (r"(?m)^[ \t]*Southern Group[ \t]*$", "Grupo Sul", "o grupo Sul"),
                    (r"(?m)^[ \t]*((?:Desportiva|Alfredo Chaves) qualified to Final Phase)[ \t]*$", r"(\1)", "frase, não fase"),
                    (r"(?m)^[ \t]*(Combined Tables[^\n]*)$", r"Table: \1", "a tabela das duas fases somadas é tabela, não fase")]),
    # 1997: as datas das semifinais e da final no título das partidas ("First Legs [Jun 9]")
    ("es1997.htm", [(r"(?m)^[ \t]*(?:First|Second) Legs?[ \t]*(\[[^\]\n]+\])[ \t]*$", r"\1", "a data da ida e da volta")]),
    # 1998: as datas por extenso sozinhas na linha ("March 8th:"; "April 25th and 26th:", dois dias: vale o 1º, e o
    # Futebol Nacional dá a data de cada jogo)
    # (revisão de 23/12, RC5-262 e 263): "April 25th and 26th:" é intervalo (D-228: sem data, com a nota "data entre ..."; o
    # Futebol Nacional dá a data de cada jogo); "[Mar 18]" vem antes do título "Round 6:" (a rodada sem data não herdava a
    # de cima e os 4 jogos ficavam sem data); os 3 jogos de "Scores missing:", depois da tabela, não têm data
    ("es1998.htm", [(r"(?mi)^[ \t]*april[ \t]+(\d{1,2})th and (\d{1,2})th:[ \t]*$", r"[Apr \1-\2]", "dois dias: intervalo (D-228)"),
                    (_data_por_extenso, None, "data \"March 8th:\" sozinha na linha"),
                    (r"(?m)^(\[[A-Z][a-z]{2} \d{1,2}\])[ \t]*\n(Round \d+:)[ \t]*$", r"\2\n\1", "a data antes do título da rodada"),
                    (r"(?m)^(Scores missing:)[ \t]*$", r"\1\n[unknown]", "os jogos sem placar, depois da tabela, sem data")]),
    # 2024: a página foi atualizada em 31/03/2024 e as semifinais saem em "Apr 23" e "Apr 30" (o ogol: 23/03 e 30/03; RC5-264):
    # com as datas depois da final, a final (só no ogol) ia para a fase "Semifinal"
    ("es2024.htm", [(r"(SEMIFINAIS[ \t]*\n\[)Apr 23\]", r"\1Mar 23]", "a 1ª semifinal em 23/03 (ogol)"),
                    (r"\[Apr 30\]([ \t]*\nRio Branco 2-1 Porto Vitória)", r"[Mar 30]\1", "a 2ª semifinal em 30/03 (ogol)")]),
    # 2000: as finais do 2º turno com as datas entre parênteses ("Final (25/June and 2/July)")
    ("es2000.htm", [(r"(?m)^[ \t]*Final \(25/June and 2/July\)[ \t]*$", "Final [Jun 25 and Jul 2]", "as datas da final do 2º turno"),
                    (r"(?m)^[ \t]*(NB: Desportiva and Serra qualified on overall record)[ \t]*$", r"(\1)", "frase, não fase")]),
    # 2001: a frase depois da tabela do 1º turno ("... qualifies to final phase as First Stage champions") não é fase
    ("es2001.htm", [(r"(?m)^[ \t]*(Alegrense qualifies to final phase as First Stage champions)[ \t]*$", r"(\1)",
                     "frase, não fase")]),
    # 2003: dois jogos do 2º turno escritos dentro da nota de outro jogo, na coluna do lado ("[victory awarded to Estrela,
    # originally 2-2, Alegrense fielded an Serra  4-1  Rio Branco  ineligible player (Luís Cláudio)]"); no Alegrense x
    # Vitória, a nota diz "Estrela" (cópia da nota do jogo de baixo): a vitória é do Vitória (a tabela do 2º turno a conta)
    ("es2003.htm", [(r"(?m)^(Alegrense[ \t]+awd[ \t]+Vitória[ \t]+\[victory awarded to )Estrela(, originally 2-2, Alegrense "
                     r"fielded an)\s+(Serra[ \t]+4-1[ \t]+Rio Branco)[ \t]+(ineligible player \(Luís Cláudio\)\])",
                     r"\1Vitória\2 \4\n\3", "o Serra 4-1 Rio Branco na coluna da nota; a vitória do Alegrense x Vitória é do Vitória"),
                    (r"(?m)^(Estrela do Norte[ \t]+awd[ \t]+Alegrense[ \t]+\[victory awarded to Estrela, originally 1-2, "
                     r"Alegrense fielded an)\s+(Tupy[ \t]+2-2[ \t]+Nova Venécia)[ \t]+(ineligible player \(Luís Cláudio\)\])",
                     r"\1 \3\n\2", "o Tupy 2-2 Nova Venécia na coluna da nota")]),
    # 2009: a 2ª final, encerrada por falta de jogadores do Rio Branco aos 2-2 ("São Mateus  2-2  Rio Branco  (awd 2-0)"):
    # o resultado dado é o 2-0 (o parêntese do fim saía do nome e ficava o 2-2)
    ("es2009.htm", [(r"(?m)^(São Mateus)[ \t]+2-2[ \t]+(Rio Branco)[ \t]+\(awd 2-0\)[ \t]*$",
                     r"\1  awd  \2  [awarded 2-0; 2-2 quando o jogo foi encerrado por falta de jogadores]",
                     "o resultado dado (2-0) da final encerrada aos 2-2")]),
    # 2015 e 2016: o quadrangular de rebaixamento ("RELEGATION GROUP:") é uma fase à parte
    *[(f"es{_a}.htm", [(r"(?m)^[ \t]*RELEGATION GROUP:[ \t]*$", "Torneio de rebaixamento:",
                        "o quadrangular de rebaixamento é uma fase")]) for _a in (2015, 2016)],
    # 2018 (do meio em diante), 2019 e 2020: o estádio no fim da linha do jogo, a hora, os pênaltis e os autores
    *[(f"es{_a}.htm", [(_planilha_2018_2020, None, "estádio e hora na linha do jogo, pênaltis e autores em outro formato")])
      for _a in (2018, 2019, 2020)],
    # 2019 e 2020: o título da 1ª fase com o nome do campeonato na frente
    *[(f"es{_a}.htm", [(rf"(?m)^[ \t]*Campeonato Capixaba Série A {_a}[ \t]*\S[ \t]*Primeira Fase[ \t]*$", "Primeira Fase",
                        "o título da 1ª fase")]) for _a in (2019, 2020)],
    # 2021-2026: os pênaltis entre parênteses no placar ("0 (3) X (4) 0")
    *[(f"es{_a}.htm", [(_penaltis_entre_parenteses, None, "pênaltis entre parênteses no placar")]) for _a in range(2021, 2027)],
    # 2023: a 2ª final (22/04) é contra o Nova Venécia, o outro finalista (classificação final da página, ogol e Futebol
    # Nacional); a página escreve "Porto Vitória"
    ("es2023.htm", [(r"(\[Apr 22\][ \t]*\nReal Noroeste[ \t]+3-1[ \t]+)Porto Vitória", r"\1Nova Venécia",
                     "a 2ª final de 22/04 é contra o Nova Venécia, não o Porto Vitória")]),
    # 2025: "Jaguaré 0  2 Desportiva Ferroviária" (sem o "x" do placar)
    ("es2025.htm", [(r"(?m)^(Jaguaré) 0  2 (Desportiva Ferroviária)[ \t]*$", r"\1  0-2  \2", "o placar sem o \"x\"")]),
    # 1982: os pênaltis da final do 1º turno no fim da linha ("P.K.:  4-2")
    ("es1982.htm", [(r"(?m)^(.*\d-\d[^\n]*?)[ \t]+P\.K\.:[ \t]*(\d+)-(\d+)[ \t]*$", r"\1  [pen \2-\3]", "os pênaltis no fim da linha")]),
    # 2003: a nota do São Mateus x Estrela do Norte continua depois da data do jogo de baixo ("[Apr 6]  than 7 players,
    # awarded 2-0]")
    ("es2003.htm", [(r"(had less)[ \t]*\n(\[Apr 6\])[ \t]+(than 7 players, awarded 2-0\])", r"\1 \3\n\2",
                     "a nota do jogo partida pela data da linha de baixo")]),
    # 2020: a volta das quartas Desportiva x Rio Branco com o mês errado ("28/01/2020"; a ida é de 21/11 e as semifinais
    # de 08/12): 28/11 (Futebol Nacional e ogol)
    ("es2020.htm", [(r"(?m)^28/01/2020([ \t]*\n[ \t]*A\. Desportiva Ferroviária V\.R\.D\. 1-1 Rio Branco A\.C)",
                     r"28/11/2020\1", "a volta das quartas é de 28/11/2020, não 28/01"),
                    (r"(?m)^(A\.A São Mateus\s+1\s*[X-]\s*0\s+C\. A\. Itapemirim)[ \t]+A definir[ \t]*$", r"\1",
                     "\"A definir\" (o estádio) no lugar do estádio, depois do nome do visitante"),
                    (r"(?m)^([ \t]*\d+[ \t]+Rio Branco )(FC|AC)\b", lambda m: f"{m[1]}{m[2][0]}.{m[2][1]}",
                     "\"Rio Branco FC\" e \"Rio Branco AC\" da tabela com a grafia dos jogos (\"F.C\", \"A.C\")")]),
]
# a tabela de cada fase ("Final Table", "Final Table (First Stage)", 1996-1997) não é uma fase nova: vira "Table"
for _t in TEMPORADAS:
    _POR_PAGINA.append((pagina_rsssf(_t), [(r"(?m)^[ \t]*Final Table\b[^\n]*$", "Table:",
                                           "\"Final Table (First Stage)\" é o título da tabela, não uma fase nova")]))
# 1977: o "Losers Group" da Segunda fase (os 6 piores da 1ª fase; devolve 1 clube à fase final) é um nível abaixo do grupo
# dos vencedores, como a Repescagem (D-294): os eliminados do grupo dos vencedores ficam do 5º ao 9º (RC5-491)
_POR_PAGINA.append(("es1977.htm", [(r"(?m)^Losers Group[ \t]*$", "Repescagem", "o grupo dos perdedores é a repescagem")]))
for _arq, _lista in _POR_PAGINA:
    rsssf.CORRECOES.setdefault(_arq, []).extend(_lista)

# Capixaba: as letras acentuadas que a própria página perdeu (o caractere de substituição gravado nela; "?" aqui),
# palavra a palavra
_ACENTOS_PERDIDOS = {n.replace("?", "\ufffd"): c for n, c in (
    ("Prorroga??o", "Prorrogação"), ("prorroga??o", "prorrogação"),
    # Capixaba: as páginas de 1947, 1996, 1998-2001 e 2004-2008 perderam os acentos no próprio arquivo (o site também);
    # nomes de clubes e cidades, e as palavras do texto
    ("S?o", "São"), ("S?O", "SÃO"), ("s?o", "são"), ("Vit?ria", "Vitória"), ("VIT?RIA", "VITÓRIA"), ("Jaguar?", "Jaguaré"),
    ("JAGUAR?", "JAGUARÉ"), ("Atl?tico", "Atlético"), ("ATL?TICO", "ATLÉTICO"), ("Atl?tica", "Atlética"),
    ("Esp?rito", "Espírito"), ("Ant?nio", "Antônio"), ("ANT?NIO", "ANTÔNIO"), ("Associa??o", "Associação"),
    ("Ferrovi?ria", "Ferroviária"), ("Gr?mio", "Grêmio"), ("Ven?cia", "Venécia"), ("Ibira?u", "Ibiraçu"), ("I?na", "Iúna"),
    ("Maril?ndia", "Marilândia"), ("Itagua?u", "Itaguaçu"), ("Jetib?", "Jetibá"), ("Gua?u?", "Guaçuí"), ("S?rie", "Série"),
    ("j?", "já"), ("est?", "está"), ("n?o", "não"), ("inscri??es", "inscrições"), ("substitu?das", "substituídas"),
    ("Por?m", "Porém"), ("tamb?m", "também"), ("est?dio", "estádio"), ("?s", "às"), ("?ltimos", "últimos"),
    # os nomes dos jogadores (só os de grafia sem dúvida; "G?", "F?", "Big?", "Ronni?", "Fai?li", "T?o", "Zar?", "D?nio",
    # "Bor?ato", "W?ldon", "?ldio" e "Mo?ses" ficam como estão; Roniê e Yomísio como o Futebol Nacional, Élcio a única
    # letra que cabe: RC5-268)
    ("Roni?", "Roniê"), ("Yom?sio", "Yomísio"), ("?lcio", "Élcio"),
    ("Andr?", "André"), ("F?bio", "Fábio"), ("Vin?cius", "Vinícius"), ("Fl?vio", "Flávio"), ("Edm?lson", "Edmílson"),
    ("Val?rio", "Valério"), ("L?o", "Léo"), ("C?sar", "César"), ("Ab?lio", "Abílio"), ("Alem?o", "Alemão"),
    ("Adm?lson", "Admílson"), ("Fabr?cio", "Fabrício"), ("Jo?ozinho", "Joãozinho"), ("Lu?s", "Luís"), ("M?rcio", "Márcio"),
    ("Fof?o", "Fofão"), ("Rog?rio", "Rogério"), ("J?lio", "Júlio"), ("H?rcules", "Hércules"), ("?ndio", "Índio"),
    ("Cabe??o", "Cabeção"), ("Nenz?o", "Nenzão"), ("A?lson", "Aílson"), ("Mois?s", "Moisés"), ("Dom?cio", "Domício"),
    ("Dami?o", "Damião"), ("?merson", "Émerson"), ("Estev?o", "Estevão"), ("Den?lson", "Denílson"),
    ("Eliv?lton", "Elivélton"), ("Alo?sio", "Aloísio"), ("Pav?o", "Pavão"), ("?lvaro", "Álvaro"), ("Jo?o", "João"),
    ("Ja?lson", "Jaílson"), ("Tarc?sio", "Tarcísio"), ("Marc?o", "Marcão"), ("W?sley", "Wésley"), ("Bar?o", "Barão"),
    ("H?lio", "Hélio"), ("M?rio", "Mário"), ("St?fano", "Stéfano"), ("J?ferson", "Jéferson"), ("?werton", "Éwerton"),
    ("Gen?lson", "Genílson"), ("Jos?", "José"), ("M?lson", "Mílson"), ("?nderson", "Ânderson"), ("Pel?", "Pelé"),
    ("Ded?", "Dedé"), ("Z?", "Zé"), ("Rinc?n", "Rincón"), ("Ram?n", "Ramón"), ("R?nnie", "Rônnie"), ("?rick", "Érick"),
    )}
_PALAVRA_PERDIDA = re.compile(r"(?<![\w�])(" + "|".join(re.escape(k) for k in sorted(_ACENTOS_PERDIDOS, key=len, reverse=True))
                              + r")(?![\w�])")


def _acentos(t: str) -> str:
    """Páginas que perderam os acentos (o "ufffd" no lugar da letra): palavra inteira, a mais longa primeiro."""
    t = t.replace("\u00ef\u00bf\u00bd", "\ufffd")   # o caractere de substituição em UTF-8 numa página lida como latin-1 (1997)
    t = re.sub(r"(\d)�", r"\1º", t)   # "1� Turno", "75�" (minuto)
    t = re.sub("devido \ufffd melhor", "devido à melhor", t)   # 1985 e 1987 (o "?" de "Taveirópolis ? Aquidauana", 1987,
    #                                                             é o resultado que falta e fica)
    return _PALAVRA_PERDIDA.sub(lambda m: _ACENTOS_PERDIDOS[m[1]], t)


def _autores_depois(t: str) -> str:
    """Baiano (anos 1940-1980): os autores dos gols depois do jogo, após um traço ("Vitória 4x3 Galícia		- Siri (2) e
    Viana (2)(Vit); Palito (Gal)") -> entre colchetes, como o leitor espera; com o número "(2)" no nome, o jogo era recusado."""
    return re.sub(r"(?m)^([^\n\[]*?\S[ \t]+\d{1,2}[ \t]*[x-][ \t]*\d{1,2}[ \t]+\S[^\n\t]*?)[ \t]+-[ \t]+([^\n]+)$", r"\1  [\2]", t)


def _dia_mes_sozinho(t: str) -> str:
    """Baiano (1943, 1946): a data "09/05" sozinha na linha, com o jogo embaixo -> "[May 9]"."""
    def troca(m):
        d, mes = int(m[1]), int(m[2])
        return f"[{_MESES_EN[mes - 1]} {d}]" if 1 <= mes <= 12 and 1 <= d <= 31 else m[0]
    return re.sub(r"(?m)^[ \t]*(\d{1,2})/(\d{1,2})[ \t]*$", troca, t)


for _t in TEMPORADAS:
    rsssf.CORRECOES[pagina_rsssf(_t)][0:0] = [(_acentos, None, "acentos perdidos na página (\"Vit\ufffdria\")"),
                                               (_dia_mes_sozinho, None, "data \"09/05\" sozinha na linha"),
                                               (_autores_depois, None, "autores dos gols depois do jogo, após \" - \"")]

_MESES_PT_CURTO = {"jan": "Jan", "fev": "Feb", "mar": "Mar", "abr": "Apr", "mai": "May", "jun": "Jun", "jul": "Jul",
                   "ago": "Aug", "set": "Sep", "out": "Oct", "nov": "Nov", "dez": "Dec"}


def _duas_colunas(t: str) -> str:
    """Baiano (anos 1940): dois jogos lado a lado, com as duas datas na linha de cima ("[07 Jan 1945]     [14 Jan 1945]"
    / "Palmeiras 3-0 Caxias       Caxias 4-6 Palmeiras") -> um jogo por linha, cada um com a sua data."""
    return re.sub(r"(?m)^[ \t]*(\[[^\]\n]+\])[ \t]{3,}(\[[^\]\n]+\])[ \t]*\n(?:[ \t]*\n)*[ \t]*([^\n]*?\d-\d[^\n]*?)[ \t]{3,}(\S[^\n]*?\d-\d[^\n]*)$",
                  r"\1\n\3\n\2\n\4", t)


def _mes_pt_colchete(t: str) -> str:
    """"[11 Fev 1945]" (mês em português, com ou sem o ano e o local) -> "[Feb 11, 1945]"."""
    def troca(m):
        mes = _MESES_PT_CURTO.get(m[2][:3].lower())
        return f"[{mes} {int(m[1])}{', ' + m[3] if m[3] else ''}]" if mes else m[0]
    return re.sub(r"\[(\d{1,2})[ /-]([A-Za-zç]{3})[a-zç]*[ /-]?(\d{4})?[^\]\n]*\]", troca, t)


def _jogo_quebrado(t: str) -> str:
    """Páginas dos anos 1920-1930: o jogo quebrado em duas linhas ("04.01.31 Marcílio Dias 1-0" / "Brasil")."""
    return re.sub(r"(?m)^([^\n]*[A-Za-zÀ-ú.)][ \t]+\d{1,2}[ \t]*-[ \t]*\d{1,2})[ \t]*\n[ \t]*(?![\[\d(])([A-ZÀ-Ý][^\n]*)$",
                  r"\1 \2", t)


for _t in TEMPORADAS:
    rsssf.CORRECOES[pagina_rsssf(_t)][0:0] = [
        (_jogo_quebrado, None, "jogo quebrado em duas linhas"),
        (_mes_pt_colchete, None, "data com o mês em português (\"[11 Fev 1945]\")"),
        (_duas_colunas, None, "dois jogos lado a lado, com as duas datas em cima"),
    ]
_MESES_PT = ("janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro",
             "dezembro")


def _data_extenso(t: str) -> str:
    """1996: "25.fevereiro.1996.domingo" sozinha na linha -> "[Feb 25, 1996]"."""
    def troca(m):
        mes = m[2].lower().replace("ç", "c").replace("marco", "março")
        return f"[{_MESES_EN[_MESES_PT.index(mes)]} {int(m[1])}, {m[3]}]" if mes in _MESES_PT else m[0]
    return re.sub(r"(?m)^[ \t]*(\d{1,2})\.([A-Za-zçÇ]+)\.(\d{4})(?:\.[A-Za-zá-ú-]+)?[ \t]*$", troca, t)


# notas da página que vêm depois do jogo, na coluna do nome: viram nota entre colchetes (o "jogo anulado" sai, como os
# "[annulled]"); antes de tudo, para a data do começo da linha ver o jogo limpo
_NOTAS_DEPOIS = [
    (r"(?m)[ \t]+jogo anulado[ \t]*$", "  [jogo anulado]", "\"jogo anulado\" depois do jogo (1939): o jogo sai"),
    (r"(?m)[ \t]+este jogo não terminou[ \t]*$", "  [jogo não terminado]", "\"este jogo não terminou\" depois do jogo (1939)"),
    (r"(?m)[ \t]+jogo decisivo[ \t]*$", "  [jogo decisivo]", "\"jogo decisivo\" depois do jogo (1928)"),
    (r"(?m)^---[ \t]*\?[ \t]*---[ \t]*", "[unknown] ", "jogo sem data (\"--- ? ---\", 1928)"),
]
for _t in TEMPORADAS:
    rsssf.CORRECOES[pagina_rsssf(_t)][0:0] = list(_NOTAS_DEPOIS)


def _dia_mes_na_frente(t: str) -> str:
    """A data dia/mês sem ano na frente do jogo ("22/06 - América 3-0 ABC" no Potiguar de 1919 e 1928, "08-05
    América 2-0 Potiguar-M" em 1983) -> "[Jun 22] América 3-0 ABC". Antes de tudo: "08-05"
    seria lido como placar."""
    def troca(m):
        d, mes = int(m[1]), int(m[2])
        return f"{m[0][:m.start(1) - m.start(0)]}[{_MESES_EN[mes - 1]} {d}] " if 1 <= mes <= 12 and 1 <= d <= 31 else m[0]
    return re.sub(r"(?m)^[ \t]*(\d{1,2})[/-](\d{1,2})(?![/-]?\d)[ \t]*(?:-[ \t]+)?(?=[A-Za-zÀ-ú])", troca, t)


for _t in TEMPORADAS:
    rsssf.CORRECOES[pagina_rsssf(_t)][0:0] = [(_dia_mes_na_frente, None, "data dia/mês sem ano na frente do jogo")]
for _arq, _lista in _PRIMEIRO:   # antes de tudo
    rsssf.CORRECOES[_arq][0:0] = _lista

# títulos que o leitor comum não toma por fase ("Jogo Desempate", "LEAGUE", "... Tournament", "Tie-break")
rsssf.FASE = re.compile(rsssf.FASE.pattern[:-1] + r"|tournament|^league$|tie-?break|desempate|^ta[çc]a |^finais$|"
                                                 r"^campeonato estadual$|eliminat[óo]ria)", re.I)

# nome da fase em português, por temporada, quando o nome da página não basta: temporada -> nome na página (sem ":" no
# fim) -> fase. O importador usa o nome como está.
# "fase|grupo": a fase e o grupo
_TURNOS_EN = {"First Stage": "1º Turno", "Second Stage": "2º Turno", "Third Stage": "3º Turno"}
FASE_ANO: dict[str, dict[str, str]] = {
    # 1932: o turno único da Taça Cidade de Vitória
    "1932": {"Taça Cidade de Vitória 1932": "Primeira fase"},
    # 1972: dois turnos, os vencedores na final (três jogos)
    "1972": {"FIRST STAGE": "1º Turno", "SECOND STAGE": "2º Turno", "FINALS": "Final"},
    # 1973: dois turnos (o 2º com desempate), os vencedores na final
    "1973": {"Tie-Break Match": "2º Turno - Desempate"},
    # 1975: três turnos (o 3º com desempate) e a final entre o vencedor do 1º (Desportiva) e o dos outros dois (Rio Branco)
    "1975": {**_TURNOS_EN, "Third Stage tie-breaking decision": "3º Turno - Desempate"},
    # 1978: dois turnos (o 2º decidido em jogo extra) e o quadrangular final
    "1978": {**_TURNOS_EN, "Second Stage Playoff": "2º Turno - Desempate", "Final Stage": "Fase final"},
    # 1979: dois turnos e o quadrangular final
    "1979": {"FASE FINAL": "Fase final"},
    # 1980: a 1ª fase em dois grupos, a repescagem dos últimos, a 2ª fase e o quadrangular final
    "1980": {"REQUALIFYING GROUP/REPESCAGEM": "Repescagem"},
    # 1982: três turnos (o 1º e o 3º em grupos), cada um com a sua final, e o quadrangular decisivo
    "1982": {"2ª Fase - Quadrangular Decisivo": "Fase final"},
    # 1983: duas fases (os turnos do campeonato), os vencedores na final
    "1983": {"1ª FASE": "1º Turno", "2ª FASE": "2º Turno", "FINALS": "Final"},
    # 1984: três turnos (o 1º e o 3º em grupos), cada um com a sua final, e o quadrangular final
    "1984": {"First Round": "1º Turno", "First Round Playoff": "1º Turno - Final", "Second Round": "2º Turno",
             "Second Round Playoff": "2º Turno - Final", "Third Round": "3º Turno", "Third Round Playoff": "3º Turno - Final",
             "Final Phase": "Fase final"},
    # 1985: dois turnos, cada um com a sua final, e o quadrangular final
    "1985": {"Finais do 1º Turno": "1º Turno - Final", "Finais do 2º Turno": "2º Turno - Final", "Quadrangular Final": "Fase final"},
    # 1986: dois turnos (o 2º com desempate) e o quadrangular final
    "1986": {"FIRST STAGE": "1º Turno", "SECOND STAGE": "2º Turno", "Tie-breaking match": "2º Turno - Desempate",
             "FINAL STAGE": "Fase final"},
    # 1987: dois turnos, cada um com o seu quadrangular decisivo, e o quadrangular final
    "1987": {"Primeiro Turno": "1º Turno", "Quadrangular Decisivo do Primeiro Turno": "1º Turno - Fase final",
             "Segundo Turno": "2º Turno", "Quadrangular Decisivo do Segundo Turno": "2º Turno - Fase final",
             "Quadrangular Final": "Fase final"},
    # 1988: a 1ª fase em dois grupos (turno e returno), o quadrangular final e o torneio de rebaixamento
    "1988": {"Primeira Fase": "Primeira fase", "FINAL PHASE": "Fase final"},
    # 1989: dois turnos e o quadrangular final
    "1989": {"Fase Final": "Fase final"},
    # 1995: duas fases em grupos, semifinais e final
    "1995": {"First Phase": "Primeira fase", "Second Phase": "Segunda fase"},
    # 1996: a 1ª fase em dois grupos (com a decisão de cada grupo), a 2ª fase em dois grupos e a fase final
    "1996": {"First Phase": "Primeira fase", "First Phase Decision (Northern Group)": "Primeira fase - Final|Grupo Norte",
             "First Phase Decision (Southern Group)": "Primeira fase - Final|Grupo Sul", "Second Phase": "Segunda fase",
             "Final Phase": "Fase final"},
    # 1997: dois turnos; os vencedores e os dois melhores na soma, semifinais e final
    "1997": {"First Phase": "1º Turno", "Second Phase": "2º Turno"},
    # 1998 e 1999: dois turnos e o quadrangular final
    **{a: {"First Phase": "1º Turno", "Second Phase": "2º Turno", "Final Quadrangular": "Fase final"} for a in ("1998", "1999")},
    # 2001: dois turnos e o quadrangular final
    "2001": {"FIRST PHASE": "1º Turno", "Second Stage": "2º Turno", "FINAL STAGE": "Fase final"},
    # 2003: dois turnos e o quadrangular final
    "2003": {**_TURNOS_EN, "Final Phase": "Fase final"},
    # 2004: dois turnos (o Serra ganhou os dois: sem final)
    "2004": _TURNOS_EN,
    # 2005: dois turnos, semifinais e final
    "2005": _TURNOS_EN,
    # 2006: dois turnos (o 1º em dois grupos), cada um com a sua final, e a final do campeonato
    "2006": {**_TURNOS_EN, "1st Stage Finals": "1º Turno - Final", "2nd Stage Finals": "2º Turno - Final", "Finals": "Final"},
    # 2007: dois turnos (o 1º em dois grupos), cada um com a sua final, e a final do campeonato
    "2007": {"Championship Finals": "Final"},
    # 2015: a 1ª fase em dois grupos, o hexagonal semifinal, a final e o quadrangular de rebaixamento
    "2015": {"SEMIFINAL STAGE": "Segunda fase"},
    # 2017: turno único, semifinais e final
    "2017": {"First Phase": "Primeira fase", "Second Phase - Semifinal": "Semifinal", "Third Phase - Final": "Final"},
    # 2022: as idas e as voltas das quartas e das semifinais com títulos próprios
    "2022": {"Quartas de Final/IDA": "Quartas de final", "Quartas de Final (volta)": "Quartas de final",
             "Semifinais/IDA": "Semifinal", "Semifinal (volta)": "Semifinal"},
}

# grafias erradas da página (as páginas dos anos 1960-1990 vêm de texto escaneado): nome na página -> nome certo
GRAFIAS: dict[str, str] = {
}
# nota colada ao nome na página ("Londrina   Played in Rolândia", "Esperança  It did not finish", o estádio ou os
# autores dos gols na mesma coluna): sai do nome
NOTA_NO_NOME = re.compile(r"\s+(?:Played in .*|It did not finish.*)$|\s+-\s+Gols?:.*$|\s+-$|\s+Estádio\s.*$|"
                          r"\s*\((?:[^()]|\([^()]*\))*\([^()]*\)(?:[^()]|\([^()]*\))*\)$|^\?\s*|"
                          r"\s*\([A-ZÀ-Ý][a-zà-ú]{3,}[^()]*\)$|"
                          r"\s+-\s+\S.*$|\s+W$|/AET$")   # Baiano: "Vitória - Ricky (Vit); Osni" (autor do gol), "Botafogo W"
# (autores do gol ou estádio na coluna do nome: "Blumenau - Gol: Zé Humberto" (1989), "AVAÍ (Nardela (J) e Passos (A))"
# (1983), "Metropol Estádio Vidal Ramos" (1967); "? Figueirense" (1941))
# jogos que não são do campeonato: clube de outro estado ou seleção estrangeira (amistosos nas páginas de 1941 e as tabelas
# lidas como jogo) e linhas de nota lidas como jogo ("terminando 3-2 para o Avaí", "extra time: Brusque 0-1 Avai")
FORA_DO_CAMPEONATO = re.compile(r"\((?:[^()]*-)?(?:AM|MT|PR|RS|SP|RJ|MS|RO)\)|Romania|^\?|\?$|^(?:terminando|extra time|a favor|para o)\b|"
                                r"^(?:Preliminar|Na prorroga[çc][ãa]o):|"
                                r"\bx\b.*–")
# "INTERNACIONAL(SM)" com as letras trocadas pelo escaneamento ("INTERNACfONAL(SM)", "ÍNTERNACIGNAL{SM)", "INTERNACIONAMSM)")
INTER_SM = re.compile(r"$^")   # (no Gaúcho: o Internacional de Santa Maria escaneado)


# 1975-1996: turnos com fases dentro ("Primeiro Turno:" e, embaixo, "Primeira Fase:", "Semifinal:", "Quadrangular"); o
# leitor fica só com o título de baixo e junta os turnos. O turno vai na frente do título ("1. Turno - Semifinal") até o
# título do campeonato (FIM_DOS_TURNOS).
ANOS_TURNOS: set[int] = {1981, 1982, 2000, 2007}   # Capixaba: os anos de turnos com fases dentro
_N_TURNO = {"primeiro": 1, "first": 1, "1": 1, "segundo": 2, "second": 2, "2": 2, "terceiro": 3, "third": 3, "3": 3,
            "quarto": 4, "fourth": 4, "4": 4}
TURNO_TITULO = re.compile(r"(?i)^(?:(primeiro|segundo|terceiro|quarto|[1-4])\s*\.?\s*[ºo°]?\s*turno\b|"
                          r"(first|second|third|fourth)\s+stage\b|([1-4])\.\s*round\b)\s*[:\-–\ufffd]*\s*(.*)$")
FIM_TURNOS = re.compile(r"(?i)campeonato|^total of points|^final standings|^superturno|^tabela - classifica[çc][ãa]o final:"
                                                r"|^league finals?\b|^overall table|^final stage|^semifinal stage|^tie-breaking final")
# o turno no fim do título ("Quadrangular Final do Primeiro Turno", "Fase Final - Segunda Fase do 1º Turno")
TURNO_NO_FIM = re.compile(r"(?i)^(.*?)[\s\-–]*\bdo\s+(primeiro|segundo|terceiro|quarto|[1-4])\s*[ºo°]?\s*turno\s*:?$")
# títulos do campeonato sem a palavra "campeonato", por temporada
FIM_DOS_TURNOS: dict[str, str] = {"1981": "Final:", "2000": "Final Phase", "2007": "Championship Finals"}


def _titulo(s: str) -> bool:
    """A linha é título de fase para o leitor comum (rsssf.ler)?"""
    return (len(s) <= 60 and not s.endswith(".") and not s.startswith(("[", "(")) and not rsssf.IGNORAR_TITULO.match(s)
            and not rsssf.RODADA.match(s) and not rsssf.GRUPO.search(s) and bool(rsssf.FASE.search(s))
            and not rsssf.COMECA_COM_POSICAO.match(s) and not re.search(r"\d\s*[x-]\s*\d", s))


def _turno_nos_titulos(t: str, temporada: str) -> str:
    n, saida = 0, []
    for linha in t.splitlines():
        s = linha.strip()
        m = TURNO_TITULO.match(s) if len(s) <= 60 else None
        if s and (FIM_TURNOS.search(s) or s == FIM_DOS_TURNOS.get(temporada)):
            n = 0
            if m and FIM_TURNOS.search(m[4] or ""):   # "Terceiro Turno - Final do Campeonato" (1979)
                linha = m[4]
        elif (f := TURNO_NO_FIM.match(s)) and f[1] and len(s) <= 60:
            linha = f"{_N_TURNO[f[2].lower()]}. Turno - {f[1]}"
        elif m:
            n = _N_TURNO[(m[1] or m[2] or m[3]).lower()]
            resto = re.sub(r"^\(.*\)$", "", m[4].strip(" :")).strip(" :")   # "(Taça Cidade do Salvador)", "(teams of...)"
            linha = f"{n}. Turno - {resto}" if resto else f"{n}. Turno"
        # ("Stage Semifinals:" é do turno; "Second Stage" abre outro)
        elif n and _titulo(s) and not re.search(r"(?i)turno|\b(first|second|third|fourth)\s+stage", s):
            linha = f"{n}. Turno - {s}"
        saida.append(linha)
    return "\n".join(saida)


for _t in TEMPORADAS:
    if ano_de(_t) in ANOS_TURNOS:
        rsssf.CORRECOES[pagina_rsssf(_t)].append((lambda t, _a=_t: _turno_nos_titulos(t, _a), None,
                                                   "o turno na frente das fases de dentro dele"))


def _grafia(n: str) -> str:
    n = NOTA_NO_NOME.sub("", n)
    n = GRAFIAS.get(n, n)
    return n


# até 1960: primeira fase estadual (os jogos antes dela que falam em zona ou região são a fase regional)
ESTADUAL = re.compile(r"(?i)^(primeira fase|1\.? fase|segunda fase|fase preliminar|quartas|semi|final$|finals?$|turno|"
                      r"quadrangular|triangular)")
REGIONAL = re.compile(r"(?i)\bzona\b|regi[ãa]o|regionais|^final serra")


def _fase_regional(jogos: list) -> None:
    """Até 1960 (campeonato por regiões): os jogos das decisões de zona e região que a página traz antes da fase estadual
    ("Final Zona Serra", "Decisão da Zona Centro", grupo "Zona Litoral") ficam na "Fase regional", com a zona no grupo
    (escopo aprovado em 25/11: entram as decisões de zona e região, não os campeonatos das cidades)."""
    if not any(REGIONAL.search(f"{j.fase} {j.grupo}") for j in jogos):
        return
    for j in jogos:
        if ESTADUAL.match(j.fase.strip(" :")):
            break
        zona = re.search(r"(?i)\bzona\s+([A-Za-zÀ-ú/]+)", j.grupo) or re.search(r"(?i)\bzona\s+([A-Za-zÀ-ú/]+)", j.fase) or \
            re.search(r"(?i)final (serra)", j.fase)
        j.fase = "Fase regional"
        j.grupo = f"Zona {zona.group(1).strip().title()}" if zona else ""


# turnos com mata-mata próprio (2009-2013): título de turno e as fases eliminatórias dentro dele
TURNO = re.compile(r"(?i)(primeiro|segundo|1º|2º|first|second)\s*(turno|stage)|^ta[çc]a (piratini|farroupilha)")
ELIMINATORIA = re.compile(r"(?i)^(stage\s+)?(quart|semi|final(?!\s*(phase|stage|standings)))")
FINAL_CAMPEONATO = re.compile(r"(?i)^(league|championship)\s+finals?|^final do campeonato|^finais$")
NOMES_ELIM = (("quart", "Quartas de final"), ("semi", "Semifinal"), ("final", "Final"))


def _turnos(jogos: list) -> None:
    """2009-2013: o 1º e o 2º turno (Taça Piratini, Taça Farroupilha, Taça Fernando Carvalho, Taça Fabio Koff) têm
    quartas, semifinal e final próprias ("Stage quarterfinals", "QUARTAS-DE-FINAL", "FINAL DO SEGUNDO TURNO"); viram
    "1º Turno - Quartas de final", "2º Turno - Final" etc. A final do campeonato ("LEAGUE FINALS", "CHAMPIONSHIP FINALS")
    fica "Final"."""
    n, vistos = 0, []
    for j in jogos:
        f = j.fase.strip(" :")
        if f not in vistos:
            vistos.append(f)
            if TURNO.search(f) and not ELIMINATORIA.match(f):
                n += 1
        if not n or FINAL_CAMPEONATO.match(f):
            continue
        if TURNO.search(f) and not ELIMINATORIA.match(f):
            j.fase = f"{min(n, 2)}º Turno"
            continue
        m = ELIMINATORIA.match(re.sub(r"(?i)^ta[çc]a \w+\s*-\s*", "", f))
        if m:
            nome = next(x for k, x in NOMES_ELIM if m.group(2).lower().startswith(k))
            turno = 2 if re.search(r"(?i)segundo|second", f) else min(n, 2)
            j.fase = f"{turno}º Turno - {nome}"


# 3º jogo de uma série eliminatória, com título próprio na página
DESEMPATE_SERIE = re.compile(r"(?i)^(primeiro |segundo |first |second )?(jogo[- ]?desempate|desempate|tie-?breaking match)$")

# torneios à parte que a página traz junto: ficam fora (o importador tira os mesmos jogos do ogol)
# a "Final do Interior" (2015 e 2016) é um título à parte, como o Troféu do Interior do Gaúcho: os jogos ficam fora
ANOS_A_PARTE: set[int] = set()
# fora do pacote: o Torneio Início ("Torneio Initium" em 1921, na mesma página do campeonato) e os amistosos
A_PARTE = re.compile(r"(?i)^torneio in[íi]ci|^torneio initium|^friendly|^amistoso")
# jogo lido sob o título da tabela final (linhas da classificação lidas como jogo); a tabela fica
JOGO_FORA = re.compile(r"(?i)^(final standings|final classification|elenco)")


def trofeu(temporada: str) -> list:
    """Jogos do torneio à parte da temporada (ANOS_A_PARTE), como estão na página."""
    if ano_de(temporada) not in ANOS_A_PARTE:
        return []
    jogos, _ = rsssf.ler(ano_de(temporada), pagina_rsssf(temporada))
    return [j for j in jogos if A_PARTE.match(j.fase)]


# jogos anulados ou cancelados que a página traz ("[annulled]", "[cancelled]"): ficam fora; temporada -> jogos tirados
# (o importador registra no relatório e tira os mesmos do ogol)
ANULADO = re.compile(r"\bannul|\bcancel|\banulad", re.I)
ANULADOS: dict[str, list] = {}


def tem_pagina(temporada: str) -> bool:
    return (rsssf.PASTA / pagina_rsssf(temporada)).exists()


# grupos em inglês com nome próprio: o nome em português
_GRUPOS_PT = {"winners group": "Grupo dos vencedores", "losers group": "Grupo dos perdedores"}


def _grupo_limpo(g: str) -> str:
    """"Group D   M  W  D  L  GF-GA  Pts": o cabeçalho das colunas sai do nome do grupo."""
    return re.split(r"\s{2,}|Pos(?=Team)", g)[0].strip(" :")


def _casar_tabela(nomes_tab: list[str], nomes_jogos: set[str]) -> dict[str, str]:
    """Nome da tabela -> nome nos jogos: igual; senão o de prefixo comum mais longo; o resto pelo casamento comum."""
    saida = {nt: nt for nt in nomes_tab if nt in nomes_jogos}
    for nt in nomes_tab:
        if nt in saida:
            continue
        k = rsssf.chave(nt)
        cands = [(len(rsssf.chave(nj)), nj) for nj in nomes_jogos - set(saida.values())
                 if k.startswith(rsssf.chave(nj)) or rsssf.chave(nj).startswith(k)]
        if cands:
            cands.sort(reverse=True)
            if len(cands) == 1 or cands[0][0] != cands[1][0]:
                saida[nt] = cands[0][1]
    resto = [nt for nt in nomes_tab if nt not in saida]
    if resto:
        saida.update(rsssf.casar(resto, nomes_jogos - set(saida.values())))
    return saida


def _grupos_pelas_tabelas(jogos: list, tabelas: list) -> None:
    """Fase com tabelas de grupo e os jogos misturados: os dois clubes no mesmo grupo -> esse grupo; em grupos diferentes ->
    sem grupo. Mata-mata: "grupo" de dois clubes não é grupo."""
    for fase in {j.fase for j in jogos}:
        tabs = [tb for tb in tabelas if tb.fase == fase and re.match(r"(group|grupo|s[ée]rie)\b", tb.grupo, re.I)]
        if len({tb.grupo for tb in tabs}) < 2:
            continue
        nos_jogos = {x for j in jogos if j.fase == fase for x in (j.mandante, j.visitante)}
        grupo_de = {}
        for tb in sorted(tabs, key=lambda tb: -len(tb.linhas)):
            for nt, nj in _casar_tabela([r["nome"] for r in tb.linhas], nos_jogos).items():
                grupo_de[nj] = tb.grupo
        menor = min(len(tb.linhas) for tb in tabs if tb.linhas) if any(tb.linhas for tb in tabs) else 0
        for tb in tabs:
            if menor and len(tb.linhas) >= 2 * menor:   # a tabela geral
                tb.grupo = ""
        for j in jogos:
            if j.fase == fase:
                gm, gv = grupo_de.get(j.mandante), grupo_de.get(j.visitante)
                if gm and gv:
                    j.grupo = gm if gm == gv else ""
    # fase em que cada clube só enfrenta os do outro grupo (2009-2012): nenhum jogo tem grupo; a tabela de cada grupo
    # é conferida com todos os jogos da fase
    for fase in {tb.fase for tb in tabelas if tb.grupo}:
        if any(j.fase == fase for j in jogos) and not any(j.grupo for j in jogos if j.fase == fase):
            for tb in tabelas:
                if tb.fase == fase:
                    tb.grupo = ""
    clubes: dict[tuple, set] = {}
    for j in jogos:
        clubes.setdefault((j.fase, j.grupo), set()).update((j.mandante, j.visitante))
    for x in [*jogos, *tabelas]:
        if x.grupo and x.fase != "Fase regional" and len(clubes.get((x.fase, x.grupo), ())) <= 2 and \
                (not hasattr(x, "linhas") or len(x.linhas) <= 2):
            x.grupo = ""


def _caixa_alta(n: str) -> bool:
    return bool(re.search(r"[A-ZÀ-Ý]{4,}", n)) and n == n.upper()


def sem_sumulas(jogos: list) -> list:
    """Súmula em caixa alta depois do jogo decisivo ("ATLÉTICO 2 x 1 CRUZEIRO"): é o mesmo jogo da lista e sai."""
    chave = lambda s: re.sub(r"[^a-z]", "", rsssf.chave(s).lower())[:6]
    normais = [j for j in jogos if not (_caixa_alta(j.mandante) and _caixa_alta(j.visitante))]
    saida = []
    for j in jogos:
        if _caixa_alta(j.mandante) and _caixa_alta(j.visitante) and any(
                {chave(k.mandante), chave(k.visitante)} == {chave(j.mandante), chave(j.visitante)}
                and (k.gm, k.gv) in ((j.gm, j.gv), (j.gv, j.gm)) for k in normais):
            continue
        saida.append(j)
    return saida


# linhas com cara de jogo que não são jogo do campeonato: a coleta para em toda linha com placar que não lê (revisão de
# 23/12, item 1); página -> [(padrão, motivo)]
NAO_E_JOGO: dict[str, list[tuple[str, str]]] = {}


def ler(temporada: str):
    from edicoes import SEM_JOGOS
    if temporada in SEM_JOGOS:   # a página só traz jogos soltos: a edição entra só com o pódio
        return [], []
    jogos, tabelas = rsssf.ler(ano_de(temporada), pagina_rsssf(temporada))
    import edicoes
    if temporada not in getattr(edicoes, "FUTEBOL_NACIONAL", {}):   # nos anos do Futebol Nacional (D-60) os jogos não vêm da página
        rsssf.parar_se_perdeu(pagina_rsssf(temporada), jogos, NAO_E_JOGO)
    ANULADOS[temporada] = [j for j in jogos if ANULADO.search(j.nota)]
    jogos = [j for j in jogos if j not in ANULADOS[temporada] and not A_PARTE.match(j.fase) and not JOGO_FORA.match(j.fase)]
    jogos = [j for j in jogos if not (FORA_DO_CAMPEONATO.search(j.mandante.strip()) or FORA_DO_CAMPEONATO.search(j.visitante.strip()))]
    tabelas = [tb for tb in tabelas if not A_PARTE.match(tb.fase)]
    for x in [*jogos, *tabelas]:
        x.fase = FASE_ANO.get(temporada, {}).get(x.fase.strip(" :"), x.fase)
        if "|" in x.fase:
            x.fase, x.grupo = x.fase.split("|")
        x.grupo = _grupo_limpo(x.grupo)
        x.grupo = _GRUPOS_PT.get(x.grupo.lower(), x.grupo)
    for j in jogos:
        j.mandante, j.visitante = j.mandante.lstrip("-– ").strip(), j.visitante.lstrip("-– ").strip()
    _somar_prorrogacao(jogos)
    for j in jogos:   # "[Cruzeiro 5-4 on pen]": pênaltis com o vencedor nomeado -> "pen 4-5" (mandante-visitante)
        if "on pen" in (j.nota or ""):
            pen = penaltis_da_nota(j.nota, j.mandante, j.visitante)
            if pen:
                j.nota = "; ".join(x for x in (re.sub(r"[^;\[\]]*\bon pen\b[^;\[\]]*", "", j.nota).strip(" ;[]"),
                                                f"pen {pen[0]}-{pen[1]}") if x)
    if ano_de(temporada) <= 1960:
        _fase_regional(jogos)

    for j in jogos:   # "Nono RI" -> "9º RI"; grafias erradas da página
        j.mandante, j.visitante = (_grafia(re.sub(r"\b(\w+) RI\b", lambda m: f"{ORDINAL_DE[m[1]]}º RI" if m[1] in ORDINAL_DE
                                                  else m[0], x)) for x in (j.mandante, j.visitante))
    for tb in tabelas:
        for r in tb.linhas:
            r["nome"] = _grafia(r["nome"])
    # "Jogo-desempate" de uma série eliminatória (o 3º jogo) e frase da página tomada por título ("with the top 2 of
    # Losers group...", "mau tempo, sendo finalizada...", "da Fase Constitutiva"): ficam na fase do jogo de cima
    frase = lambda f: bool(re.match(r"[a-zà-ú]", f)) or len(f.split()) > 7 or \
        bool(re.search(r"(?i)\b(sera|será|sendo|nessa)\b|^combined table", f))
    for k, j in enumerate(jogos):
        f = j.fase.strip(" :")
        if k and (DESEMPATE_SERIE.match(f) or frase(f)):
            j.fase, j.grupo = jogos[k - 1].fase, jogos[k - 1].grupo
    jogos = sem_sumulas(jogos)
    _grupos_pelas_tabelas(jogos, tabelas)
    # a mesma tabela repetida na página (antes e depois dos jogos da fase, 1972 e 1974): fica a primeira
    vistas, unicas = set(), []
    for tb in tabelas:
        k = (tb.fase, tb.grupo, tuple((r["nome"], r["j"], r["v"], r["e"], r["d"], r["gp"], r["gc"]) for r in tb.linhas))
        if tb.linhas and k in vistas:
            continue
        vistas.add(k)
        unicas.append(tb)
    return jogos, unicas


def conferir(temporada: str):
    jogos, tabelas = ler(temporada)
    return jogos, tabelas, rsssf.conferir(jogos, tabelas)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    alvo = sys.argv[1:] or [t for t in TEMPORADAS if tem_pagina(t)]
    for t in alvo:
        jogos, tabelas, erros = conferir(t)
        print(f"{t}: {len(jogos)} jogos, {len(tabelas)} tabelas ({sum(len(x.linhas) for x in tabelas)} linhas), {len(erros)} divergências")
        if len(alvo) == 1:
            for e in erros[:60]:
                print("   ", e)
