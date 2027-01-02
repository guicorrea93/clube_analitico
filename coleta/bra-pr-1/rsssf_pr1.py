"""Leitura das páginas do Campeonato Paranaense da RSSSF Brasil (data/coleta/bra-pr-1/rsssfbrasil/pr{ano}.htm).

Usa o leitor comum (coleta/comum/rsssf.py), como o Gaúcho (coleta/bra-rs-1/rsssf_rs1.py), de onde vêm as correções
genéricas: a data "dd/Mon" na frente do jogo, as súmulas em caixa alta que repetem o jogo da lista, o grupo de cada jogo
pelas tabelas da fase, a linha de tabela de clube empatado sem a posição, o público "Att:" e as frases "X are
qualified". As correções de cada página ficam em CORRECOES, com o motivo; o nome em português das fases estranhas, em
FASE_ANO.

Uso: python coleta/bra-pr-1/rsssf_pr1.py [temporada ...]     (sem temporada: todas; com uma, lista as divergências)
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
rsssf.MODELO = "pr{ano}.htm"
rsssf.NOTA_EM_COLUNA = True   # a nota que continua à direita das linhas de baixo (RC5-631)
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


for _t in TEMPORADAS:
    _arq = pagina_rsssf(_t)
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


def _fase_final_1964(t: str) -> str:
    """1964: a "FASE FINAL" (março e abril de 1965) vem em súmulas ("14/03/1965" numa linha, "Grêmio Maringá 2 x 1 Cambará"
    na outra, depois juiz, renda e escalações) e ficava fora; vira uma linha por jogo com a data (RC5-008). A página traz 5
    dos 6 jogos (falta Cambará x Seleto, que o Futebol Nacional também não tem)."""
    m = re.search(r"(?m)^FASE FINAL[ \t]*\n(.*?)^Artilheiros:", t, re.S)
    if not m:
        return t
    jogos = re.findall(r"(?m)^(\d{2})/(\d{2})/(\d{4})[ \t]*\n([^\n]*?\S)[ \t]+(\d+)[ \t]*[xX][ \t]*(\d+)[ \t]+([^\n]*?\S)[ \t]*$",
                       m[1])
    linhas = [f"[{MESES_EN[int(mes) - 1]} {int(dia)}, {a}]\n{c1}  {g1}-{g2}  {c2}" for dia, mes, a, c1, g1, g2, c2 in jogos]
    return t[:m.start(1)] + "\n".join(linhas) + "\n\n" + t[m.end(1):]


rsssf.CORRECOES["pr1964.htm"].insert(0, (_fase_final_1964, None, "fase final de 1964 em súmulas: uma linha por jogo (RC5-008)"))


def _guarani_norte(inicio: str, fim: str):
    """1961 e 1963: "Guarani" é o de Ponta Grossa na Zona Sul e o de Bandeirantes na Zona Norte Velho; entre os dois títulos,
    vira "Guarani Bandeirantes" (importar.NOME_ANO; RC5-102). Em 1961 as tabelas o chamam "Guarani (Arapoti)" (a lista de
    participantes diz Bandeirantes), também na tabela do triangular final."""
    def trocar(t: str) -> str:
        t = re.sub(r"\bGuarani \(Arapoti\)", "Guarani Bandeirantes", t)
        i = t.find(inicio)
        j = t.find(fim, i + 1) if i >= 0 else -1
        if i < 0 or j < 0:
            return t
        return t[:i] + re.sub(r"\bGuarani\b(?! Bandeirantes)", "Guarani Bandeirantes", t[i:j]) + t[j:]
    return trocar


rsssf.CORRECOES["pr1961.htm"].insert(0, (_guarani_norte("ZONA NORTE VELHO - 1º", "FINAL ESTADUAL"), None,
                                         "o Guarani da Zona Norte Velho é o de Bandeirantes (RC5-102)"))
def _sem_copia_1963(t: str) -> str:
    """1963: a página repete os 74 jogos do Norte Velho (turno e returno) debaixo do título "TURNO NORTE NOVO", antes dos
    jogos do Norte Novo ("[may 25]"); a cópia sai (o sem_repetidos só tira o jogo repetido na mesma fase)."""
    i = t.find("TURNO NORTE NOVO")
    j = t.find("[may 25]", i)
    return t if i < 0 or j < 0 else t[:i] + "TURNO NORTE NOVO\n" + t[j:]


rsssf.CORRECOES["pr1963.htm"].insert(0, (_guarani_norte("TURNO NORTE VELHO", "TURNO NORTE NOVO"), None,
                                         "o Guarani da Zona Norte Velho é o de Bandeirantes (RC5-102)"))
rsssf.CORRECOES["pr1963.htm"].insert(0, (_sem_copia_1963, None, "cópia dos jogos do Norte Velho no Norte Novo"))


def _quadrangulares_1981(t: str) -> str:
    """1981: o "Quadrangular" do fim de cada turno é do turno (FASE_ANO: "1º Turno - Fase final" e "2º Turno - Fase
    final"); juntos numa "Fase final", ficavam como a fase do título e o Matsubara passava o Athletico (RC5-582)."""
    n = [0]
    def troca(m) -> str:
        n[0] += 1
        return f"Quadrangular do {n[0]}º Turno"
    return re.sub(r"(?m)^[ \t]*Quadrangular[ \t]*$", troca, t)


rsssf.CORRECOES.setdefault("pr1981.htm", []).insert(0, (_quadrangulares_1981, None, "o quadrangular de cada turno"))
# 2005: "[Luiz Carlos Capixaba, ... e Reginaldo Vital | ??)" fechado com ")": o Rio Branco 0-2 Paraná de baixo entrava nos
# autores do Coritiba 5-1 União Bandeirante e não era lido (RC5-632)
rsssf.CORRECOES.setdefault("pr2005.htm", []).insert(0, (r"(Reginaldo Vital) \| \?\?\)", r"\1]",
                                                          "colchete dos autores fechado com parêntese"))
# 1941: a data da volta da final sem o "]" ("[Out 26" / "Belfort Duarte" / "Coritiba 1-0 Atlético" / "Gol: Neno"): o
# jogo entrava no texto dos autores da ida e sumia (RC5-574)
rsssf.CORRECOES.setdefault("pr1941.htm", []).insert(0, (r"(?m)^\[Out 26[ \t]*$", "[Out 26]", "data da volta da final sem o \"]\""))
rsssf.CORRECOES["pr1941.htm"].insert(1, (r"(?m)^(Coritiba[ \t]+1-0[ \t]+Atl\S*tico)[ \t]*\n[ \t]*Gol:[ \t]*(Neno)[ \t]*$", r"\1\n[\2]",
                                         "o autor do gol da volta da final (\"Gol: Neno\")"))
# 1961 e 1962: o "Operario (Cambara)" da Zona Norte Velho é o CER Operário de Cambará, não o Operário Ferroviário de Ponta
# Grossa da Zona Sul; o leitor tirava a cidade dos parênteses e juntava os dois (RC5-009). Vira "Operário Cambará"
# (importar.NOME_ANO)
for _arq in ("pr1961.htm", "pr1962.htm"):
    rsssf.CORRECOES[_arq].insert(0, (r"\bOper[aá]rio ?\(Cambar[aá]\)", "Operário Cambará",
                                     "o Operário da Zona Norte Velho é o de Cambará (RC5-009)"))
# 1961: o 4º jogo da final da Zona Sul (17/12, Coritiba 1-1 Operário, prorrogação 0-0) tinha a nota do título colada na
# linha e o leitor perdia o jogo (o Operário ficava com 35 dos 36 jogos da tabela da página)
rsssf.CORRECOES["pr1961.htm"].insert(0, (r"(Coritiba[ \t]+1-1 Operario)[ \t]+Prorrogacao: 0-0[ \t]*$", r"\1  [aet 0-0]",
                                         "prorrogação colada no 4º jogo da final da Zona Sul"))
# 1926 (D-264, RC5-449): faltavam 7 jogos da página: o "0Palestra Itália 2-1 Atlético" de 09/05 (zero colado ao nome) e os
# 6 W.O. escritos "w-o" (o da esquerda venceu: Campo Alegre, Paraná e Savóia desistiram; a tabela da página os dá assim);
# as datas "[Out" / "31]" vinham em duas linhas; o Coritiba 13-1 Paraná de 07/11 foi anulado (o Paraná desistiu) e sai
rsssf.CORRECOES.setdefault("pr1926.htm", []).extend([
    (r"(?m)^0(?=Palestra)", "", "zero colado ao nome (\"0Palestra Itália 2-1 Atlético\", 09/05)"),
    (r"\[Out\s*\n\s*31\]", "[Oct 31]", "data \"[Out\" / \"31]\" em duas linhas"),
    (r"\[Nov\s*\n\s*07\]", "[Nov 7]", "data \"[Nov\" / \"07]\" em duas linhas"),
    (r"(?m)^[ \t]*Coritiba[ \t]+13-1[ \t]+Paraná[ \t]*\n[ \t]*annulled \*[ \t]*\n", "",
     "Coritiba 13-1 Paraná anulado (o Paraná desistiu; a tabela da página não o conta)"),
    (r"(?m)^([^\n\[]*?\S)[ \t]+w-o[ \t]+(\S[^\n]*?)[ \t]*$", r"\1  W-0  \2",
     "W.O. \"w-o\": o da esquerda venceu (a tabela da página)"),
])

MESES_PT ="jan fev mar abr mai jun jul ago set out nov dez".split()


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


# correções de cada página, com o motivo (a mesma página pode estar em mais de um grupo: as listas se somam)
_MESES_PT_DATA = dict(zip("jan fev mar abr mai jun jul ago set out nov dez".split(),
                          "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()))
_POR_PAGINA: list[tuple[str, list]] = [
    # 1960: a final estadual (Coritiba x Mandaguari) com a data "[02/abr/61]": os três jogos não eram lidos e faltavam no
    # pacote (revisão de 23/12, item 1)
    ("pr1960.htm", [(lambda t: re.sub(r"\[(\d{2})/(jan|fev|mar|abr|mai|jun|jul|ago|set|out|nov|dez)/(\d{2})\]",
                                      lambda m: f"[{_MESES_PT_DATA[m[2]]} {int(m[1])}, 19{m[3]}]", t), None,
                     "data \"[02/abr/61]\" com o mês em português")]),
    # revisão de 23/12, item 1: jogos com a explicação depois do visitante, que não eram lidos. Pontos dados fora de campo
    # ("X ganhou os pontos", "Y perdeu os pontos"): vitória sem gols de quem ganhou os pontos, com o placar de campo na nota
    # (D-15, como no Paulista); os outros, o placar da página com a explicação na nota
    ("pr1923.htm", [(r"^([ \t]*Coritiba)[ \t]+2-3[ \t]+(Universal)[ \t]+\*[ \t]*o Coritiba ganhou os pontos pois ([^\n]*)$",
                     r"\1  awd  \2  [W.O.: victory awarded to Coritiba; pontos dados fora de campo (\3); placar de campo 2-3]", "pontos dados fora de campo")]),
    # 1929: a tabela da página conta os dois jogos depois do abandono (Coritiba 12 jogos e 56-32; Paranaense e Aquidaban 7)
    ("pr1929.htm", [(r"^([ \t]*Paranaense[ \t]+0-10[ \t]+Coritiba)[ \t]+Paranaense abandonou o campeonato[ \t]*$",
                     r"\1  [o Paranaense abandonou o campeonato]", "explicação depois do jogo"),
                    (r"^([ \t]*Aquidaban[ \t]+1-10[ \t]+Coritiba)[ \t]+Aquibadan abandonou o campeonato[ \t]*$",
                     r"\1  [o Aquidaban abandonou o campeonato]", "explicação depois do jogo")]),
    ("pr1932.htm", [(r"\[Jan 1st, 1933\]", "[Jan 1, 1933]", "\"1st\" na data: o jogo (Ferroviário W.O. Britânia) ficava na nota do jogo ao lado"),
                    (r"\(stopped at 1-1; final minutes played on Sep 4\]", "[stopped at 1-1; final minutes played on Sep 4]",
                     "nota aberta com parêntese e fechada com colchete")]),
    ("pr1959.htm", [(r"^([ \t]*Gera)[ \t]+2x2[ \t]+(Nacional)[ \t]+(Est\. Vitorino Gonçalves Dias - Londrina)[ \t]+Gera perdeu os pontos por ter usado jogador irregular[ \t]*$",
                     r"\1  awd  \2  [W.O.: victory awarded to Nacional; pontos dados fora de campo (o Gera usou jogador irregular); placar de campo 2-2; \3]",
                     "pontos dados fora de campo")]),
    ("pr1960.htm", [(r"^([ \t]*Londrina)[ \t]+2-2[ \t]+(Nacional)[ \t]+\*Nacional ganhou os pontos da partida[ \t]*$",
                     r"\1  awd  \2  [W.O.: victory awarded to Nacional; pontos dados fora de campo; placar de campo 2-2]", "pontos dados fora de campo")]),
    ("pr1961.htm", [(r"^([ \t]*Nacional[ \t]+0-3[ \t]+Mandaguari)[ \t]+Resultado depende de confirmação[ \t]*$",
                     r"\1  [resultado a confirmar, diz a página]", "explicação depois do jogo")]),
    ("pr1962.htm", [(r"^([ \t]*Paranavaí)[ \t]+1-0[ \t]+(Nova Esperança)[ \t]+Paranavaí perdeu os pontos - utilizar jogador irregular[ \t]*$",
                     r"\1  awd  \2  [W.O.: victory awarded to Nova Esperança; pontos dados fora de campo (o Paranavaí usou jogador irregular); placar de campo 1-0]",
                     "pontos dados fora de campo"),
                    (r"^([ \t]*Londrina[ \t]+2-1[ \t]+Apucarana)[ \t]+Jogo realizado em Curitiba[ \t]*$", r"\1  [jogo em Curitiba]",
                     "explicação depois do jogo"),
                    (r"^([ \t]*Araucária)[ \t]+0-0[ \t]+(Pindorama Siq)[ \t]+Pindorama perdeu o ponto desse jogo por utilizar jogadores irregulares[ \t]*$",
                     r"\1  awd  \2  [W.O.: victory awarded to Araucária; pontos dados fora de campo (o Pindorama usou jogadores irregulares); placar de campo 0-0]",
                     "pontos dados fora de campo")]),
    ("pr1963.htm", [(r"^([ \t]*Comercial)[ \t]+0-0[ \t]+(Arapongas)[ \t]+Arapongas ganhou os pontos[ \t]*$",
                     r"\1  awd  \2  [W.O.: victory awarded to Arapongas; pontos dados fora de campo; placar de campo 0-0]", "pontos dados fora de campo"),
                    (r"^([ \t]*Independente)[ \t]+0-0[ \t]+(Comercial)[ \t]+Independente ganhou os pontos[ \t]*$",
                     r"\1  awd  \2  [W.O.: victory awarded to Independente; pontos dados fora de campo; placar de campo 0-0]", "pontos dados fora de campo"),
                    (r"^([ \t]*Mandaguari)[ \t]+0-0[ \t]+(Comercial)[ \t]+Mandaguari ganhou os pontos[ \t]*$",
                     r"\1  awd  \2  [W.O.: victory awarded to Mandaguari; pontos dados fora de campo; placar de campo 0-0]", "pontos dados fora de campo")]),
    ("pr1964.htm", [(r"^([ \t]*Palestra Itália)[ \t]+2-2[ \t]+(Primavera)[ \t]+Primavera ganhou os pontos da partida\.[ \t]*$",
                     r"\1  awd  \2  [W.O.: victory awarded to Primavera; pontos dados fora de campo; placar de campo 2-2]", "pontos dados fora de campo"),
                    (r"^([ \t]*Água Verde)[ \t]+1-2[ \t]+(Seleto)[ \t]+Água Verde ganhou os pontos da partida\.[ \t]*$",
                     r"\1  awd  \2  [W.O.: victory awarded to Água Verde; pontos dados fora de campo; placar de campo 1-2]", "pontos dados fora de campo"),
                    (r"^([ \t]*Iraty)[ \t]+2-1[ \t]+(Caramuru)[ \t]+Caramuru ganhou os pontos da partida\.[ \t]*$",
                     r"\1  awd  \2  [W.O.: victory awarded to Caramuru; pontos dados fora de campo; placar de campo 2-1]", "pontos dados fora de campo"),
                    (r"^([ \t]*Jandaia)[ \t]+1-0[ \t]+(Mandaguari)[ \t]+\* Mandaguari ganhou os pontos deste jogo\.[ \t]*$",
                     r"\1  awd  \2  [W.O.: victory awarded to Mandaguari; pontos dados fora de campo; placar de campo 1-0]", "pontos dados fora de campo"),
                    (r"^([ \t]*Comercial[ \t]+1-5[ \t]+Cambé)[ \t]+\* Comercial abandonou o campeonato e os pontos deste jogo[ \t]*$",
                     r"\1  [o Comercial abandonou o campeonato]", "explicação depois do jogo")]),
    ("pr1965.htm", [(r"^([ \t]*Paranavaí[ \t]+1-0[ \t]+Jandaia)[ \t]+\*Jogo cancelado e refeito em 01/01/1966[ \t]*$", r"\1 (cancelled)",
                     "jogo cancelado (refeito em 01/01/1966)")]),
    # 1971: a nota da linha é de outro jogo (o Apucarana desistiu), não do Paranavaí x Jandaia
    ("pr1971.htm", [(r"^([^\n]*Paranavaí[ \t]+2-3[ \t]+Jandaia)[ \t]+O Apucarana desistiu do campeonato e os seus jogos foram cancelados\.[ \t]*$",
                     r"\1", "nota de outro jogo na mesma linha")]),
    ("pr1992.htm", [(r"\bTOLE1DO\b", "TOLEDO", "lixo do escaneamento")]),
    *[(f"pr{a}.htm", [(_data_barra_mes, None, "data \"[12/mai]\"")])
      for a in (1918, 1919, 1920, 1922, 1923, 1924, 1925, 1933, 1934, 1935, 1936, 1960, 1964, 1965)],
    *[(f"pr{a}.htm", [(_data_traco_mes, None, "data \"29-abr\" na frente de cada jogo, vários na mesma linha")])
      for a in (1917, 1980, 1985)],
    ("pr1932.htm", [(_datas_na_linha, None, "vários jogos na mesma linha, cada um com a data \"[May 22]\"")]),
    ("pr1994.htm", [(_placar_depois_do_nome, None, "placar depois de cada nome (\"Apucarana 0 x Grêmio Maringá 0\")")]),
    ("pr2026.htm", [(_planilha_2026, None, "semifinais e final com a data \"14/02/26 16:00\" e o placar \"2x2\"")]),
    ("pr2026.htm", [(_planilha_ano(2026), None, "jogo em planilha com dia/mês e hora na frente (\"06/01 20:00\")")]),
    *[(f"pr{a}.htm", [(_wo_traco, None, "W.O. \"W-O\" sem placar")])
      for a in (1915, 1916, 1918, 1919, 1923, 1925, 1929, 1938, 1951, 1962, 1964, 1970)],
    ("pr1995.htm", [(r"\b(Francisco|Foz|Foz do|Coronel)[ \t]*\n[ \t]*(Beltrão|do Iguaçu|Iguaçu|Vivida)\b", r"\1 \2",
                     "nome do visitante quebrado em duas linhas (\"Foz do\" / \"Iguaçu\")")]),
    ("pr1982.htm", [(r"\bColocado\b", "Colorado", "\"Colocado\": o Colorado (erro de digitação)")]),
    ("pr1915.htm", [(r"[ \t]+Gols:[ \t]*(?=\[)", "  ", "\"Gols:\" antes dos autores dos gols")]),
    ("pr1963.htm", [(r"Cambará Cambará Ganhou os pontos", "Cambará", "nota \"Cambará ganhou os pontos\" colada ao nome")]),
    # páginas antigas com o placar "2×1", a data "13.03.1938" na linha e ", em Curitiba" depois do jogo (a fase estadual de
    # 1935, 1937, 1938 e 1941)
    *[(f"pr{a}.htm", [(r"(\d)[ \t]*×[ \t]*(\d)", r"\1-\2", "placar com \"×\" (\"Iraty 2×1 Matarazzo\")"),
                      (_data_pontos, None, "data \"13.03.1938\" no começo da linha"),
                      (r"(?m)^([^\n]*\d-\d[^\n,]*?),[ \t]*em[ \t]+[^\n]*$", r"\1", "\", em Curitiba\" depois do jogo")])
      for a in range(1915, 1950)],
    ("pr1937.htm", [(r"(?m)^(\[Apr 11, 1938\])", r"Final\n\1", "a final estadual (Operário x Ferroviário) vem sem título, "
                                                                 "logo depois da 2ª eliminatória")]),
    ("pr1995.htm", [(r"(FISRT STAGE[\s\S]*?)\bSECOND STAGE\b", r"\1SECOND STAGE B",
                     "o 2º turno do Grupo B tem o mesmo título do 2º turno do Grupo A")]),
    ("pr2022.htm", [(r"(?m)^[ \t]*1ª RODADA - 2ª FASE[ \t]*$", "Quartas de final", "rodadas do mata-mata como título"),
                    (r"(?m)^[ \t]*1ª RODADA - 3ª FASE[ \t]*$", "Semifinal", "rodadas do mata-mata como título"),
                    (r"(?m)^[ \t]*1ª RODADA - 4 FASE- FINAL[ \t]*$", "Final", "rodadas do mata-mata como título"),
                    (r"(?m)^[ \t]*2ª RODADA - (?:2ª FASE|3ª FASE|4 FASE- FINAL)[ \t]*$", "", "rodadas do mata-mata como título")]),
    ("pr1940.htm", [(r"(?m)^Juventus 2-0 Juventus", "Britânia 2-0 Juventus",
                     "\"Juventus 2-0 Juventus\": o jogo que falta ao Britânia e ao Juventus na 1ª fase; a tabela da página "
                     "fecha com o Britânia 2-0")]),
    ("pr1924.htm", [(r"(?m)^[ \t]*Atlético[ \t]+2-1 Atlético[ \t]*\n", "",
                     "\"Atlético 2-1 Atlético\": a página não diz o adversário (Britânia ou Campo Alegre, pela tabela); fica "
                     "fora (OBS_EDICAO)")]),
]
for _arq, _lista in _POR_PAGINA:
    rsssf.CORRECOES.setdefault(_arq, []).extend(_lista)

# títulos que o leitor comum não toma por fase ("Jogo Desempate", "LEAGUE", "... Tournament", "Tie-break")
rsssf.FASE = re.compile(rsssf.FASE.pattern[:-1] + r"|tournament|^league$|tie-?break|desempate|^ta[çc]a |^finais$|"
                                                 r"^campeonato estadual$|eliminat[óo]ria)", re.I)

# nome da fase em português, por temporada, quando o nome da página não basta: temporada -> nome na página (sem ":" no
# fim) -> fase. O importador usa o nome como está.
# "fase|grupo": a fase e o grupo (as duas ligas de 1916, as zonas de 1963, os grupos de 1977 e 1995)
_TACAS = {"First Taça - First Phase": "1º Turno", "First Taça - Semifinal": "1º Turno - Semifinal",
          "First Taça - Final": "1º Turno - Final", "Second Taça - First Phase": "2º Turno",
          "Second Taça - Semifinal": "2º Turno - Semifinal", "Second Taça - Final": "2º Turno - Final", "Final": "Final"}
FASE_ANO: dict[str, dict[str, str]] = {
    "1960": {"FINAL ESTADUAL": "Final"},   # a final estadual (Coritiba x Mandaguari), lida desde a revisão de 23/12
    "1916": {"APSA 1º Turno": "1º Turno|APSA", "APSA 2º Turno": "2º Turno|APSA", "LSP 1º Turno": "1º Turno|LSP",
             "LSP 2º Turno": "2º Turno|LSP", "FINAL": "Primeira fase - Final|LSP",
             "Jogo decisivo entre os campeões das ligas": "Final"},
    "1924": {"2. Turno - Quadrangular": "2º Turno"},
    "1935": {"SEGUNDO TURNO": "Fase preliminar"},   # jogos da liga do interior antes das semifinais estaduais
    "1936": {"FASE FINAL ESTADUAL": "Fase final"},
    # campeonato de Curitiba (turnos e a final da cidade) e depois a fase estadual com os campeões das ligas do interior
    "1937": {"FINALS": "Primeira fase - Final", "1ª Eliminatória": "Quartas de final", "2ª Eliminatória": "Semifinal"},
    "1938": {"CAMPEONATO ESTADUAL": "Semifinal"},
    "1939": {"3. TURNO": "3º Turno", "FASE ESTADUAL": "Final"},
    "1941": {"Finals": "Primeira fase - Final"},
    "1954": {"3. TURNO": "3º Turno"},
    "1956": {"RETURNO - JOGADO EM 1957": "2º Turno"},
    "1959": {"EXTRA TOURNAMENT FOR 7TH PLACE": "Desempate do 7º lugar"},
    "1963": {"TURNO NORTE VELHO - SETENTRIÃO": "1º Turno|Norte Velho", "RETURNO NORTE VELHO - SETENTRIÃO": "2º Turno|Norte Velho",
             "TURNO NORTE NOVO": "1º Turno|Norte Novo", "RETURNO NORTE NOVO": "2º Turno|Norte Novo",
             "TURNO ZONA SUL": "1º Turno|Zona Sul", "RETURNO ZONA SUL": "2º Turno|Zona Sul",
             "FINAL SEGUNDO TURNO": "2º Turno - Final", "FINAL ZONA SUL": "Primeira fase - Final|Zona Sul",
             "FINAL ESTADUAL": "Fase final"},
    "1964": {"Jogos desempates do 2º turno": "Desempate do 2º turno"},
    # 1965: o "First Stage" é o 1º turno da Zona Norte (o 2º é o "Second Stage" sem grupo), na mesma fase da Zona Sul: a
    # Zona Sul parecia isenta da 1ª fase e a Zona Norte entrava na conta só com o 2º turno (RC5-511)
    "1965": {"First Stage": "Segunda fase", "JOGOS DESEMPATE": "Desempate",
             "JOGOS DESEMPATE PARA REBAIXAMENTO": "Desempate do rebaixamento"},
    "1966": {"FISRT STAGE": "Primeira fase"},
    "1973": {"3. Turno": "3º Turno", "4. Turno": "4º Turno"},
    "1977": {"First Phase": "Primeira fase|Grupo A", "Non-qualified teams disputed the Repescagem": "Primeira fase|Grupo B",
             "Main Group - First Stage": "Segunda fase|", "First Stage Decision": "Segunda fase - Desempate",
             "Main Group - Second Stage": "Segunda fase|", "Southern Zone - First Stage": "Repescagem|Zona Sul",
             "Southern Zone - Second Stage": "Repescagem|Zona Sul", "Southern Zone Decision": "Repescagem|Zona Sul",
             "Northern Zone - First Stage": "Repescagem|Zona Norte", "Northern Zone - Second Stage": "Repescagem|Zona Norte",
             "Repescagem Decision": "Repescagem", "Final Phase - First Stage": "Fase final",
             "Final Phase - Second Stage": "Fase final"},
    "1981": {"Decisão do Ponto extra": "Desempate do ponto extra", "Decisão da 4ª Vaga": "Desempate da vaga",
             "Play-off to define a vacant in 82": "Desempate da vaga em 1982",
             "Quadrangular do 1º Turno": "1º Turno - Fase final", "Quadrangular do 2º Turno": "2º Turno - Fase final"},
    "1984": {"Third Round": "Terceira fase"},
    "1986": {"Quadrangular do 1º Turno": "Segunda fase"},
    "1989": {"3. Turno": "3º Turno", "Tie-Break Matches": "Quartas de final"},
    "1993": {"3ª FASE": "Terceira fase", "TORNEIO DE DESCENSO": "Torneio de rebaixamento"},
    "1995": {"FIRST STAGE": "Primeira fase|Grupo A", "SECOND STAGE": "Primeira fase|Grupo A",
             "FISRT STAGE": "Primeira fase|Grupo B", "SECOND STAGE B": "Primeira fase|Grupo B", "Torneio Extra": "Torneio extra",
             "2nd Phase": "Segunda fase"},
    "1996": {"2. Fase - 1. E 2. Rounds": "Segunda fase", "3. Fase - 1. and 2. Rounds": "Terceira fase"},
    "2018": _TACAS,
    "2019": _TACAS,
    "2022": {"1ª FASE - TURNO ÚNICO": "Primeira fase", "2ª FASE": "Quartas de final", "3ª FASE": "Semifinal",
             "4 FASE- FINAL": "Final"},
    "2024": {"QUARTAS DE FINAIS": "Quartas de final", "SEMIFINAIS": "Semifinal", "FINAIS": "Final"},
    "2026": {"Fase única": "Primeira fase", "RELEGATION PLAYOFF": "Torneio de rebaixamento"},
}

# grafias erradas da página (as páginas dos anos 1960-1990 vêm de texto escaneado): nome na página -> nome certo
GRAFIAS: dict[str, str] = {
    "Umurarama": "Umuarama", "INacional": "Nacional", "Aquibadan": "Aquidaban", "Estrêla do Norte": "Estrela do Norte",
    "Uniao Olimpico": "União Olímpico", "Uniao Olímpico": "União Olímpico", "Ribeirao Claro": "Ribeirão Claro",
    "Nova Esperanca": "Nova Esperança", "Gremio Maringá": "Grêmio Maringá", "Britania": "Britânia", "Cambe": "Cambé",
    "Paranavai": "Paranavaí", "Ferroviario": "Ferroviário", "Operario": "Operário", "Palestra Italia": "Palestra Itália",
    "Agua Verde": "Água Verde", "Água verde": "Água Verde", "União Bandeirate": "União Bandeirante",
    "U.Bandeirante": "U. Bandeirante", "Coronel vivida": "Coronel Vivida", "Rio Branco (WO)": "Rio Branco",
    "Spartano": "Espartano", "GOIO-ÊRE": "Goio-êre", "GOIOERÊ": "Goioerê",
}
# nota colada ao nome na página ("Londrina   Played in Rolândia", "Esperança  It did not finish", o estádio ou os
# autores dos gols na mesma coluna): sai do nome
NOTA_NO_NOME = re.compile(r"\s+(?:Played in .*|It did not finish.*|Orestes Thá - .*|Centenário - .*|Gatão e Bene)$|"
                          r",\s*em\s+[A-ZÀ-Ý].*$")
# "INTERNACIONAL(SM)" com as letras trocadas pelo escaneamento ("INTERNACfONAL(SM)", "ÍNTERNACIGNAL{SM)", "INTERNACIONAMSM)")
INTER_SM = re.compile(r"$^")   # (no Gaúcho: o Internacional de Santa Maria escaneado)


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
ANOS_A_PARTE: set[int] = {2014, 2015, 2016}   # 2014: BRAPR1-008
A_PARTE = re.compile(r"(?i)^.*(final do interior|countryside final)")


def trofeu(temporada: str) -> list:
    """Jogos do torneio à parte da temporada (ANOS_A_PARTE), como estão na página."""
    if ano_de(temporada) not in ANOS_A_PARTE:
        return []
    jogos, _ = rsssf.ler(ano_de(temporada), pagina_rsssf(temporada))
    return [j for j in jogos if A_PARTE.match(j.fase)]


# jogos anulados ou cancelados que a página traz ("[annulled]", "[cancelled]"): ficam fora; temporada -> jogos tirados
# (o importador registra no relatório e tira os mesmos do ogol)
ANULADO = re.compile(r"\bannul|\bcancel|\banulad", re.I)
# "[cancelled]" / "[Cancelados]" é o rótulo do jogo de baixo, não jogado; o jogo onde ficou conta, só o texto sai
# (RC5-509, como a D-307; rsssf.notas_d307)
NOTAS_D307: dict[str, list[tuple[str, str]]] = {
    "1961": [(r"\[cancelled\]", "fora")],
    "1962": [(r"\[Cancelados\]", "fora")],
}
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
NAO_E_JOGO: dict[str, list[tuple[str, str]]] = {
    "pr2021.htm": [(r"^FC Cascavel +1-1 +Londrina EC +PK: 5-6 +13/10", "súmula da volta da final, já lida (FC Cascavel 1-1 Londrina, "
                    "5-6 nos pênaltis)")],
    "pr1929.htm": [(r"^(?:Domingo|Segunda feira|Quinta feira),\s+\d+ de \w+ de 1929\s", "Liga Ponta-Grossense, regional: fica fora (o "
                    "pacote tem a final estadual Atlético x Operário)"),
                   (r"^(?:Olinda 4 x 3 Vila Estrella|União 3 x 3 B\.E\.Paranaense)", "Liga Ponta-Grossense, regional: fica fora")],
    "pr1930.htm": [(r"^O Operário desistiu do segundo jogo", "frase")],
    "pr1964.htm": [(r"^Primavera ganhou 1 ponto no empate", "frase (explica os pontos do Palestra x Primavera)"),
                   (r"^Caramuru ganhou os pontos da derrota", "frase (explica os pontos do Iraty x Caramuru)"),
                   (r"^Mandaguari[ \t]+1-1[ \t]+GERA[ \t]+\*Jogo aguardando confirmação", "a página diz que o jogo possivelmente não "
                    "aconteceu ou foi anulado: fica fora")],
    "pr1970.htm": [(r"^C\. A Seleto 1 X 4 C\. A\. Paranaense", "súmula do jogo do título (Seleto 1-4 Atlético, 13/09), já lido")],
    "pr1971.htm": [(r"^Grêmio Oeste[ \t]+1-2[ \t]+Coritiba[ \t]+O Grêmio Oeste desistiu", "jogo cancelado: o Grêmio Oeste desistiu e os "
                    "pontos dele foram cancelados")],
}


def ler(temporada: str):
    # (a nota em coluna só nas páginas antigas: de 2016 em diante o texto à direita é a súmula do jogo da linha, e a
    # "(5.1 - RETIFICAÇÃO DE" sem fechar do PR 2024 engolia os autores dos jogos de baixo; RC5-729)
    rsssf.NOTA_EM_COLUNA = ano_de(temporada) < 2016
    jogos, tabelas = rsssf.ler(ano_de(temporada), pagina_rsssf(temporada))
    import edicoes
    if temporada not in getattr(edicoes, "FUTEBOL_NACIONAL", {}):   # nos anos do Futebol Nacional (D-60) os jogos não vêm da página
        rsssf.parar_se_perdeu(pagina_rsssf(temporada), jogos, NAO_E_JOGO)
    rsssf.notas_d307(jogos, NOTAS_D307.get(temporada, []))   # antes da regra dos anulados
    ANULADOS[temporada] = [j for j in jogos if ANULADO.search(j.nota)]
    jogos = [j for j in jogos if j not in ANULADOS[temporada] and not A_PARTE.match(j.fase)]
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
