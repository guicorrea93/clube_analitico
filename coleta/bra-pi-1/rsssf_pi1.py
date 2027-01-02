"""Leitura das páginas do Campeonato Piauiense da RSSSF Brasil (data/coleta/bra-pi-1/rsssfbrasil/pi{ano}.htm).
Copiado do Rondoniense (coleta/bra-ro-1/rsssf_ro1.py), que veio do Sul-Mato-Grossense e do Sergipano.

Usa o leitor comum (coleta/comum/rsssf.py), copiado do Baiano (coleta/bra-ba-1/rsssf_ba1.py), de onde vêm as correções
genéricas: a data "dd/Mon" na frente do jogo, as súmulas em caixa alta que repetem o jogo da lista, o grupo de cada jogo
pelas tabelas da fase, a linha de tabela de clube empatado sem a posição, o público "Att:" e as frases "X are
qualified". As correções de cada página ficam em CORRECOES, com o motivo; o nome em português das fases estranhas, em
FASE_ANO.

Uso: python coleta/bra-pi-1/rsssf_pi1.py [temporada ...]     (sem temporada: todas; com uma, lista as divergências)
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
from edicoes import PASTA_DADOS, ano_de, liga_de, pagina_rsssf  # noqa: E402
from edicoes import TEMPORADAS as _TODAS_AS_TEMPORADAS  # noqa: E402

# só as temporadas da Federação (1941-2026) têm página; as ligas de cidade de 1916-1940 são só pódio
TEMPORADAS = [t_ for t_ in _TODAS_AS_TEMPORADAS if not liga_de(t_)]

rsssf.PASTA = PASTA_DADOS / "rsssfbrasil"
rsssf.MODELO = "pi{ano}.htm"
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


def _bt_sem_placar(t: str) -> str:
    """1951, 1976 e 1985: "Independência  bt-  Nacional", "Moto Clube  bt  São Domingos": vitória sem o placar (a tabela da
    página conta a vitória): "awd", sem gols, com o vencedor na nota (como no Sul-Mato-Grossense de 1987)."""
    return re.sub(r"(?m)^([ \t]*(?:\[[^\]\n]*\][ \t]*)?)(\S.*?)[ \t]+bt-?[ \t]+(\S[^\[\n]*?)[ \t]*$",
                  r"\1\2  awd  \3  [score unknown; victory awarded to \2]", t)


def _venceu_sem_placar(t: str) -> str:
    """1954: "Vasco da Gama  -  Ferroviário   [Ferroviário won]": vitória sem o placar, que a tabela da página conta ->
    "awd" com o vencedor na nota. "[Ferroviário did not win; Ipiranga most likely won]" é dúvida da própria página: vira
    nota e o jogo fica de fora."""
    t = re.sub(r"(?m)^[ \t]*(\S.*?)[ \t]+-[ \t]+(\S.*?)[ \t]*\[([^\]\n]*likely[^\]\n]*)\][ \t]*$", r"(\1 x \2: \3)", t)
    return re.sub(r"(?m)^[ \t]*(\S.*?)[ \t]+-[ \t]+(\S.*?)[ \t]*\[([^\]\n]+?) won\][ \t]*$",
                  r"\1  awd  \2  [score unknown; victory awarded to \3]", t)



# correções de todas as páginas do Piauiense (as listas da mesma página se somam)
_TODAS: list = []
_POR_PAGINA: list[tuple[str, list]] = [
    # 2006: a final do 2º turno com o público depois do visitante ("Ríver 0-1 0-1 Parnahyba att: 4.850 (2nd leg)") não era
    # lida, e o Parnaíba não ganhava o turno (revisão de 23/12, item 8; o ogol dá os mesmos jogos, 03/11 e 06/11)
    ("pi2006.htm", [(r"(?m)^(Ríver[ \t]+0-1[ \t]+0-1[ \t]+Parnahyba)[ \t]+att: 4\.850 \(2nd leg\)[ \t]*$",
                     r"\1  [att: 4.850 (2nd leg)]", "público depois do visitante"),
                    # ... e o autor fora do colchete ("[Cristóvão 56'p] - 2nd leg") fazia o leitor tomar as linhas de baixo,
                    # com o título "Championship Finals", por continuação dos gols: a final do campeonato ia para o turno
                    (r"(?m)^([ \t]*)\[Cristóvão 56'p\] - 2nd leg[ \t]*$", r"\1[Cristóvão 56'p (2nd leg)]",
                     "autor do gol com o jogo fora do colchete")]),
    # 2005: "Comercial 4-0 1-3 Ríver [aet 2-4]": aqui o "aet" é o placar depois da prorrogação (Ríver 4-2, como o ogol:
    # "River 4-2 (Pro.) Comercial"), não os gols dela; os gols da prorrogação são 1-1 (BRPI1-003, revisão de 23/12)
    ("pi2005.htm", [(r"(Comercial[ \t]+4-0[ \t]+1-3[ \t]+Ríver[ \t]+)\[aet 2-4\]", r"\1[aet 1-1]",
                     "o placar depois da prorrogação no lugar dos gols dela")]),
    # 1961: a "Final Standings" dá ao Ríver, campeão, 14 jogos com 11 V, 3 E e 1 D (são 15; os 22 pontos e os jogos dão 10
    # V, 2 E e 2 D): o leitor recusava a linha e a tabela ficava sem o campeão (BRPI1-018, RC5-588: Comercial 3º)
    ("pi1961.htm", [(r"(?m)^([ \t]*1\.Ríver[ \t]+14[ \t]+)11([ \t]+)3([ \t]+)1([ \t]+44-11[ \t]+22)", r"\g<1>10\g<2>2\g<3>2\4",
                     "vitórias, empates e derrotas do Ríver na tabela final (11, 3 e 1 com 14 jogos)")]),
    # 1955: só os jogos do Ríver, sem título de fase (sem ele o leitor não lia nenhum)
    ("pi1955.htm", [(r"(?m)^(Ríver[ \t]+5-1[ \t]+Cruzeiro)", r"First Phase:\n\1",
                     "os 10 jogos do Ríver sem título de fase: entram como a fase única")]),
    # 1988: vitórias sem o placar ("Comercial won Paissandu", "Auto Esporte lost Flamengo"): "awd" com o vencedor na nota
    ("pi1988.htm", [(_sem_placar_com_vencedor, None, "vitória sem placar (\"won\"/\"lost\"): \"awd\" com o vencedor na nota"),
                    # o 2º jogo da final do 2º turno sem placar ("18/09 Flamengo - Ríver"): vira nota; como estava, a data
                    # entre colchetes "abria" os autores do jogo de cima e engolia os títulos do 3º turno
                    (r"(?m)^\[Sep 18\] Flamengo - Ríver[ \t]*$", "(18/09: Flamengo - Ríver, sem o placar na página)",
                     "o 2º jogo da final do 2º turno, sem placar")]),
    # 1989: dois jogos sem placar (um interrompido pela chuva e terminado em 07/06, outro adiado para 17/06; os dois
    # estão mais abaixo na página): viram nota
    # (o 4 de Julho já chega como "Quatro de Julho"; a nota vai para o jogo de 07/06, o mesmo jogo terminado: RC5-631)
    ("pi1989.htm", [(r"(?m)^\[May 28\] Caiçara - (?:4|Quatro) de Julho[ \t]+\[interrupted[^\n]*\n(\[May 30\] Ríver 0-0 Auto "
                     r"Esporte)[ \t]+finished in 07/06\]", r"\1",
                     "jogo interrompido, sem placar (o de 07/06 é o mesmo jogo)"),
                    (r"(?m)^(\[Jun 7\] Caiçara 1-0 (?:4|Quatro) de Julho)[ \t]*$",
                     r"\1  [interrupted at 55' due to rain on May 28; finished in 07/06]",
                     "a nota do jogo interrompido em 28/05 e terminado em 07/06"),
                    (r"(?m)^\[Jun 4\] Paysandu - Caiçara[ \t]+\[postponed to 17/06\]", "(04/06: Paysandu - Caiçara, adiado para 17/06)",
                     "jogo adiado, sem placar (o de 17/06 é o mesmo jogo)")]),
    # 1997: a final do 1º turno decidida na prorrogação ("[Picos won 2-0 in extra time]"): os gols entram no placar
    ("pi1997.htm", [(r"\[Picos won 2-0 in extra time\]", "[extra time: Picos 2-0]",
                     "prorrogação da 2ª final do 1º turno: os gols entram no placar")]),
    # 1998: a data por extenso sozinha na linha ("February 1st:", "March 15th:"): sem isso, todos os jogos ficavam sem data
    # e as duas fases ("First Phase:" e "Second Phase:", cada uma com grupos, semifinal e final) são os dois turnos; a "FINAL
    # STAGE" (semifinal e final dos campeões dos turnos e do melhor do Grupo Sul) é a decisão do campeonato
    ("pi1998.htm", [(_data_por_extenso, None, "data \"February 1st:\" sozinha na linha"),
                    (r"(?m)^[ \t]*First Phase:[ \t]*$", "First Stage:", "a 1ª fase (com grupos, semifinal e final) é o 1º turno"),
                    (r"(?m)^[ \t]*Second Phase:[ \t]*$", "Second Stage:", "a 2ª fase (com grupos, semifinal e final) é o 2º turno")]),
    # 2000: os títulos "Second Phase (22, 23 and 24/April)" e "Second Phase (25/June)" (com as datas, o leitor não os
    # tomava por fase); a data "[Jul 29" sem o fecho (engolia o jogo de baixo; fica sem data, o ogol completa); os jogos da
    # final com a data "1º game (12/July)"
    ("pi2000.htm", [(r"(?m)^[ \t]*Second Phase \([^)\n]*\)[ \t]*$", "Second Phase:", "título da 2ª fase com as datas"),
                    (r"(?m)^\[Jul 29[ \t]*$", "[unknown]", "data \"[Jul 29\" sem o fecho"),
                    (r"(?m)^[ \t]*\dº game \((\d{1,2})/July\)[ \t]*$", r"[Jul \1]", "data dos jogos da final (\"1º game (12/July)\")")]),
    # 2018: a data "[Apr 07}" (chave no lugar do colchete) do 2º jogo da semifinal Altos x 4 de Julho: o colchete aberto
    # juntava o jogo, o estádio e os autores numa linha só, e o leitor não o lia (o ogol o punha no 2º turno, e o River 0-0
    # Piauí ficava com 04/04)
    ("pi2018.htm", [(r"\[Apr 07\}", "[Apr 07]", "data \"[Apr 07}\" com chave no lugar do colchete")]),
    # 1995: "Caiçra" (letra faltando) num jogo
    ("pi1995.htm", [(r"\bCaiçra\b", "Caiçara", "\"Caiçra\": o Caiçara, com uma letra faltando")]),
    # 1971: o jogo-desempate do 1º turno ("Tie-breaking match:", Flamengo 3-2 Ríver) ficava dentro da fase de pontos
    # corridos, e a tabela dela não conferia (BRPI1-007, revisão de 23/12; plano de coleta 2.2)
    ("pi1971.htm", [(r"(?m)^[ \t]*Tie-breaking match:[ \t]*$", "FIRST STAGE - TIEBREAK:",
                     "o jogo-desempate do 1º turno é uma fase à parte")]),
    # 1991: a "Second Phase" de cada turno é mata-mata (semifinais e a final em dois jogos, decidida nos pênaltis): a final
    # do 1º turno (River x Flamengo, 28/07 e 04/08) ficava junto com as semifinais (BRPI1-007)
    ("pi1991.htm", [(r"(?m)^([1-2])\. Turno - Second Phase[ \t]*$", r"\1. Turno - Semifinals", "a 2ª fase do turno é a semifinal"),
                    (r"(?m)^(\[Jul 28, 1991\]\s*\nRiver[ \t]+0-0[ \t]+Flamengo)", r"1. Turno - Final\n\n\1",
                     "a final do 1º turno (dois jogos) depois das semifinais"),
                    (r"(?m)^(\[Nov 20, 1991\]\s*\nFlamengo[ \t]+0-0[ \t]+Picos)", r"2. Turno - Final\n\n\1",
                     "a final do 2º turno (dois jogos) depois das semifinais")]),
    # 1990: os dois jogos suspensos no intervalo (falta de luz) e refeitos em 10/04 ("[replay]") contavam como empates
    # (BRPI1-006): ficam "abd", sem gols, e vale o replay
    ("pi1990.htm", [(r"(?m)^(\S[^\n]*?)[ \t]+0-0[ \t]+(\S[^\n]*?)[ \t]+(\[suspended at half-time due to problems in the "
                     r"illumination system\])", r"\1  abd  \2  \3", "jogo suspenso no intervalo e refeito: \"abd\", sem gols")]),
    # 2000: a linha "Paysandu 0-3 Cori-Sabbá" repetida na 4ª rodada do 2º turno (o mesmo jogo da 2ª rodada, 16/05); o jogo
    # que falta ali é Parnaíba 0-3 Picos, 22/05 (Futebol Nacional e ogol: BRPI1-010)
    ("pi2000.htm", [(r"(?m)^(4\. round \(16, 17 and 21/May\)[ \t]*\n)Paysandu[ \t]+0-3[ \t]+Cori-Sabbá[ \t]*$",
                     r"\1Parnaíba        0-3  Picos", "o jogo repetido da página no lugar do Parnaíba 0-3 Picos (FN e ogol)")]),
]
for _arq, _lista in _POR_PAGINA:
    rsssf.CORRECOES.setdefault(_arq, []).extend(_lista)

# Piauiense: as letras acentuadas que a própria página perdeu (o caractere de substituição gravado nela; "?" aqui),
# palavra a palavra
_ACENTOS_PERDIDOS = {n.replace("?", "\ufffd"): c for n, c in (
    ("Prorroga??o", "Prorrogação"), ("prorroga??o", "prorrogação"),
    # 2011 (a página perdeu as letras acentuadas) e 1959
    ("Piau?", "Piauí"), ("PIAU?", "PIAUÍ"), ("R?ver", "Ríver"), ("R?VER", "RÍVER"), ("Parna?ba", "Parnaíba"),
    ("CORI-SABB?", "CORI-SABBÁ"), ("Atl?tico", "Atlético"), ("Atl?tica", "Atlética"), ("ATL?TICO", "ATLÉTICO"),
    ("Associa??o", "Associação"), ("campe?o", "campeão"), ("CAMPE?O", "CAMPEÃO"), ("Est?dio", "Estádio"),
    ("Maranh?o", "Maranhão"), ("Para?ba", "Paraíba"), ("ART?STICO", "ARTÍSTICO"), ("COMERCI?RIOS", "COMERCIÁRIOS"),
    ("CAI?ARA", "CAIÇARA"), ("Z?", "Zé"), ("Ara?jo", "Araújo"), ("V?tor", "Vítor"), ("Fran?a", "França"),
    ("F?bio", "Fábio"), ("An?bal", "Aníbal"), ("Ant?nio", "Antônio"), ("J?nior", "Júnior"), ("Jess?", "Jessé"),
    ("?rea", "área"), ("?s", "às"),
    )}
_PALAVRA_PERDIDA = re.compile(r"(?<![\w�])(" + "|".join(re.escape(k) for k in sorted(_ACENTOS_PERDIDOS, key=len, reverse=True))
                              + r")(?![\w�])")


def _acentos(t: str) -> str:
    """Páginas que perderam os acentos (o "ufffd" no lugar da letra): palavra inteira, a mais longa primeiro."""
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

# Piauiense: o "4 de Julho" (Piripiri) começa por número, e o leitor comum não lê a linha de tabela dele ("4.4 de Julho
# 8  4  1  3  12- 8  13", que virava título de fase em 2011) nem a data dia/mês na frente do jogo dele ("08/05 4 de
# Julho"); antes de tudo, o nome vira "Quatro de Julho" (importar.NOME_CODIGO o liga ao 4 de Julho do ogol, 3082). Em 2019 a
# posição vem colada ao nome ("24 de Julho": 2º, o 4 de Julho)
for _t in TEMPORADAS:
    rsssf.CORRECOES[pagina_rsssf(_t)][0:0] = [
        *([(r"(?m)^(\d)4 de Julho\b", r"\1  Quatro de Julho", "\"24 de Julho\": a posição (2) colada ao nome")]
          if ano_de(_t) == 2019 else []),
        (r"(?<!\d)4 de Julho\b", "Quatro de Julho", "o nome \"4 de Julho\", que começa por número"),
        # "[unknown dates]" / "[unknown date]" (1962 e outras): o leitor só conhece "[unknown]"; sem isso, os jogos ficavam
        # com a data do jogo de cima
        (r"\[unknown dates?\]", "[unknown]", "data desconhecida (\"[unknown dates]\")"),
        # "First Legs [May 23]" (1997): a data da rodada de ida ou de volta fica sozinha na linha, onde o leitor a lê
        (r"(?m)^[ \t]*(?:First|Second|Third)[ \t]+Legs?[ \t]*(\[[A-Z][a-z]{2}[ \t]+\d{1,2}[^\]\n]*\])[ \t]*$", r"\1",
         "data da ida ou da volta no título (\"First Legs [May 23]\")")]

# títulos que o leitor comum não toma por fase ("Jogo Desempate", "LEAGUE", "... Tournament", "Tie-break")
rsssf.FASE = re.compile(rsssf.FASE.pattern[:-1] + r"|tournament|^league$|tie-?break|desempate|^ta[çc]a |^finais$|"
                                                 r"^campeonato estadual$|eliminat[óo]ria)", re.I)

# nome da fase em português, por temporada, quando o nome da página não basta: temporada -> nome na página (sem ":" no
# fim) -> fase. O importador usa o nome como está.
# "fase|grupo": a fase e o grupo
FASE_ANO: dict[str, dict[str, str]] = {
    # 2000: dois turnos, cada um com a 1ª fase em grupos, a 2ª fase e o triangular final (Third Phase); a final do campeonato
    "2000": {"1. Turno - Second Phase": "1º Turno - Segunda fase", "1. Turno - Third Phase": "1º Turno - Fase final",
             "2. Turno - Second Phase": "2º Turno - Segunda fase", "2. Turno - Third Phase": "2º Turno - Fase final",
             "Final Playoff": "Final"},
    # 1970: o desempate pela 5ª vaga da 2ª fase, depois da 1ª fase ("COMERCIAL qualify for Second Stage")
    "1970": {"5th-place playoffs": "Primeira fase - Desempate"},
    # 2018: os dois turnos, a Taça Estado do Piauí e a Taça Cidade de Teresina
    "2018": {"Taça Estado do Piauí": "1º Turno", "Taça Cidade de Teresina": "2º Turno"},
    # 2005: as semifinais e a final do 2º turno vêm depois da "Overall Table" (que fechava os turnos)
    "2005": {"Semi-finals": "2º Turno - Semifinal", "Finals": "2º Turno - Final"},
    # 1971: o jogo-desempate do 1º turno (BRPI1-007)
    "1971": {"FIRST STAGE - TIEBREAK": "Primeira fase - Desempate"},
    # 1984: em cada turno, a decisão da 2ª fase entre os vencedores dos dois grupos ("Second Phase Playoff") e a decisão do
    # turno entre os vencedores da 1ª e da 2ª fase ("Playoff": Auto Esporte x River em três jogos; Flamengo x Tiradentes);
    # estavam dentro das fases de pontos corridos (BRPI1-007). A "Final Phase" do 2º turno é o quadrangular final do
    # campeonato (os vencedores dos turnos e das fases, com os pontos de bônus)
    "1984": {"1. Turno - Second Phase Playoff": "1º Turno - Semifinal", "1. Turno - Playoff": "1º Turno - Final",
             "2. Turno - Second Phase Playoff": "2º Turno - Semifinal", "2. Turno - Playoff": "2º Turno - Final",
             "2. Turno - Final Phase": "Fase final"},
    # 1995: a decisão do campeonato (o triangular dos vencedores dos turnos, com os pontos de bônus, e a final) vinha com o
    # título "4. Turno - ..." e ficava dentro do 4º turno (BRPI1-008: os bônus da tabela dela não entravam)
    "1995": {"4. Turno - Semifinal Phase": "Fase final", "4. Turno - FINAL": "Final"},
    # 2026: "Second Stage - Semifinals" e "Third Stage - Final" (o "Second Stage" era lido como 2º turno: BRPI1-012)
    "2026": {"First Stage": "Primeira fase", "Second Stage - Semifinals": "Semifinal", "Third Stage - Final": "Final"},
}

# grafias erradas da página (as páginas dos anos 1960-1990 vêm de texto escaneado): nome na página -> nome certo
GRAFIAS: dict[str, str] = {}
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
FORA_DO_CAMPEONATO = re.compile(r"\((?:[^()]*-)?(?:AC|AM|MT|PR|RS|SP|RJ|MS)\)|Romania|^\?|\?$|^(?:terminando|extra time|a favor|para o)\b|"
                                r"^(?:Preliminar|Na prorroga[çc][ãa]o):|"
                                r"\bx\b.*–")
# "INTERNACIONAL(SM)" com as letras trocadas pelo escaneamento ("INTERNACfONAL(SM)", "ÍNTERNACIGNAL{SM)", "INTERNACIONAMSM)")
INTER_SM = re.compile(r"$^")   # (no Gaúcho: o Internacional de Santa Maria escaneado)


# 1975-1996: turnos com fases dentro ("Primeiro Turno:" e, embaixo, "Primeira Fase:", "Semifinal:", "Quadrangular"); o
# leitor fica só com o título de baixo e junta os turnos. O turno vai na frente do título ("1. Turno - Semifinal") até o
# título do campeonato (FIM_DOS_TURNOS).
# Piauiense: também 1964 e 1965 ("FIRST STAGE" com fases dentro) e 1997-2006 ("First Stage" / "First Round", cada
# um com semifinal e final)
ANOS_TURNOS = {1964, 1965, *range(1975, 2007), 2009, 2011}
_N_TURNO = {"primeiro": 1, "first": 1, "1": 1, "segundo": 2, "second": 2, "2": 2, "terceiro": 3, "third": 3, "3": 3,
            "quarto": 4, "fourth": 4, "4": 4}
TURNO_TITULO = re.compile(r"(?i)^(?:(primeiro|segundo|terceiro|quarto|[1-4])\s*\.?\s*[ºo°]?\s*turno\b|"
                          r"(first|second|third|fourth)\s+(?:stage|round)\b|([1-4])\.\s*round\b(?!\s*\())\s*[:\-–\ufffd]*\s*(.*)$")
# (Piauiense: "First Round" / "Second Round" também abre turno, 1984 e 1999; "1. round (14 and 17/May)" é rodada, 2000)
FIM_TURNOS = re.compile(r"(?i)campeonato|^total of points|^final standings|^superturno|^tabela - classifica[çc][ãa]o final:"
                        # Sul-Mato-Grossense (1980-1987): as fases do campeonato depois dos dois turnos
                        r"|^league finals?\b|^overall table|^final stage|^semifinal stage|^tie-breaking final"
                        # Piauiense: a final do campeonato depois dos turnos (1977, 1999, 2001-2006, 2011)
                        r"|^championship finals?\b")
# o turno no fim do título ("Quadrangular Final do Primeiro Turno", "Fase Final - Segunda Fase do 1º Turno")
TURNO_NO_FIM = re.compile(r"(?i)^(.*?)[\s\-–]*\bdo\s+(primeiro|segundo|terceiro|quarto|[1-4])\s*[ºo°]?\s*turno\s*:?$")
# títulos do campeonato sem a palavra "campeonato", por temporada
FIM_DOS_TURNOS: dict[str, str] = {
    "1988": "FINAL PHASE",   # a fase final dos três campeões de turno (Flamengo, com o ponto extra, e 4 de Julho)
    "2000": "Final Playoff",   # a final do campeonato entre os campeões dos dois turnos
}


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
        # (as notas entre parênteses não fecham os turnos: "(... o campeão é finalista do campeonato ...)", Piauiense 1964)
        if s and not s.startswith("(") and (FIM_TURNOS.search(s) or s == FIM_DOS_TURNOS.get(temporada)):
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
# fora do pacote: o Torneio Início (1935 e outros anos, na mesma página do campeonato)
A_PARTE = re.compile(r"(?i)^torneio in[íi]cio")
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
    return jogos, tabelas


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
