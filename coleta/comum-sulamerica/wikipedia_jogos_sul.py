"""Leitor comum dos jogos da Wikipédia em espanhol das ligas sul-americanas (páginas em data/coleta/<slug>/wikipedia/
es_<chave>.txt). Junta as cópias do wikipedia_jogos.py que andaram de liga em liga (col-1 -> bol-1, col-2 -> col-3, uru-2,
uru-3, ecu-2, ecu-3, par-2, par-3; col-2 -> ven-2 -> ven-3, chi-2, chi-3, per-2, per-3, bol-2, bol-3, arg-3, arg-2) num
leitor só (item 5 do parecer da revisão de 23/12/2026). O que cada liga tinha de próprio virou parâmetro do Leitor; o
wikipedia_jogos.py de cada liga só configura e reexporta (jogos, _fase, fase_de, grupo_de, _limpa, _celulas, _conhecida...).

As páginas não têm modelo único; o leitor aceita:
- lista: tabela com colunas "Local / Resultado / Visitante" (às vezes "Equipo Local", "Visita"), com "Fecha N" no título da
  tabela ou da seção (a data da rodada vem no título da seção: "Fecha 3 — 18 de febrero de 1962");
- matriz: tabela de confrontos, com as siglas dos clubes no cabeçalho ("[[América de Cali|AME]]") e o mandante na linha;
  ou com as siglas sem link e "X" na diagonal (matriz_diag) ou na ordem das linhas (siglas_ordem);
- moldes {{Partido}} / {{Partidos}} (local, resultado, visita, fecha, estadio, resultado penalti).
Numa mesma seção com lista e matriz, fica a lista (a matriz repete os jogos).

Consertos do parecer de 23/12/2026 (item 5), valendo para todas as ligas:
- o placar sai do texto do link, nunca do endereço ("[http://.../58-2da-division... 3 – 2]" é 3-2: CHI3-001), e de dentro de
  {{Enlace roto|1=[url 1 - 1]|...}} (CHI2-014, CHI3-001, CHI3-002);
- pênaltis na célula do placar: "{{small|(4 - 3 p.)}}", "1-1 (3-2 pen.)", "0 - 0(5-4)" (empate e par entre parênteses);
  o par entre parênteses depois de um placar sem empate e sem marca fica como não lido (NAO_LIDAS);
- jogo de mesa (W.O., walkover, "por reglamento", "no se presentó", "resultado de escritorio", "alineación indebida",
  "otorgó/dio los puntos") vira "awd", com o placar dado como oficial;
- data sem ano em temporada que cruza o ano: chave "aaaa-aa" (janeiro a junho no 2º ano) e, nas chaves de um ano, o mês
  antes do mês de início da ficha ("fecha de inicio") vai para o ano seguinte (CHI2-015, CHI3-010);
- identidade: cada jogo guarda o artigo linkado e a bandeira de província de cada clube (alvo_m, alvo_v, prov_m, prov_v);
  pelo_link (artigo -> nome) troca o nome curto pelo nome do clube certo quando dois clubes têm o mesmo nome curto
  (ECU3-002 a 007);
- célula de placar que o leitor não entende vai para NAO_LIDAS (texto, motivo), como o rsssf_sul.NAO_LIDAS: o importador
  para nelas, salvo as listadas com o motivo em explicacoes.LINHAS_NAO_LIDAS.

Devolve rsssf_sul.Jogo com texto "wiki-es_<chave>:<linha>".
"""
from __future__ import annotations

import os
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from rsssf_sul import NAO_LIDAS, Jogo  # noqa: E402

MESES = {m: k for k, m in enumerate(["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
                                     "octubre", "noviembre", "diciembre"], 1)}
FORA_PADRAO = r"goleador|referencia|enlaces|bibliograf|fuentes|notas|datos de los clubes|equipos participantes|localizaci|" \
              r"clasificaci[oó]n$|tabla|bonificaci|desarrollo|antecedentes|sistema|hitos|clubes inscritos|estad[ií]sticas|" \
              r"campe[oó]n|p[uú]blico|asistencia|reclasificaci"
_SCORE = re.compile(r"(\d{1,2})\s*[-–:]\s*(\d{1,2})")
_SIGLA = re.compile(r"[A-ZÁÉÍÓÚÑ]{2,4}")
FORA_ESCOPO = "__fora__"
_FINAIS = ("Oitavas de final", "Quartas de final", "Semifinal", "Final", "Desempate do título")

# consertos do item 5 (parecer de 23/12/2026); WJS_SEM_CONSERTOS=1 desliga todos (só para comparar com as cópias antigas)
CONSERTOS = os.environ.get("WJS_SEM_CONSERTOS") != "1"

# NAO_LIDAS (do rsssf_sul, a mesma lista): (texto, motivo) das células de placar que o leitor não leu. O importador já chama
# rsssf_sul.conferir_nao_lidas() no fim e para nelas, salvo as listadas com o motivo em explicacoes.LINHAS_NAO_LIDAS; o texto
# é "wiki-es_<chave>:<linha> <célula>"

# jogo decidido fora de campo: o placar da célula é o dado (W.O., mesa, tribunal)
_MESA = re.compile(r"\bw\.?\s?o\.?(?![a-z])|walkover|por reglamento|no se present|escritorio|alineaci[oó]n indebida|"
                   r"(?:otorg|di[oó]|da) (?:los puntos|el partido|por ganador|la victoria)|gana(?:do)? por w|mesa\b|"
                   r"perdi[oó] los puntos|decisi[oó]n del tribunal", re.I)
_TRIBUNAL = re.compile(r"demand|dada|otorg|w\.?\s*o\b|walkover|mesa|sanci|perdi[oó] los puntos", re.I)
_PEN = re.compile(r"\(\s*'*\s*(\d{1,2})\s*'*\s*[-–:]\s*'*\s*(\d{1,2})\s*'*\s*(p\.?|pen\.?|penal(?:es|ti|ty)?|c\.?|g\.?\s*f\.?)?\s*\)",
                  re.I)

# D-228 (25/12/2026): intervalo de datas no título da rodada ou na célula ("Fecha 8 — 26–27 de marzo de 1967", "8 y 9 de
# septiembre", "29 de febrero al 1 de marzo"): o jogo fica sem data, com o intervalo na observação (antes valia o último
# dia, o único "N de mes" que o leitor via). "Fecha 1 - 13 de noviembre" não é intervalo (o 1 é a rodada)
_MES_ES = r"(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre)"
_INTERVALO_ES = re.compile(r"(?<![\w/])(?<!Fecha )(?<!fecha )(?<!FECHA )(?<!Jornada )(?<!jornada )(\d{1,2})\s*(?:–|-|y|al|a)\s*"
                           r"(\d{1,2})\s+de\s+" + _MES_ES + r"(?:\s+(?:de\s+)?(\d{4}))?|"
                           r"(?<![\w/])(\d{1,2})\s+de\s+" + _MES_ES + r"(?:\s+de\s+\d{4})?\s*(?:–|-|y|al|a)\s*(\d{1,2})\s+de\s+"
                           + _MES_ES + r"(?:\s+(?:de\s+)?(\d{4}))?", re.I)


class _Entre(str):
    """Data de um intervalo (D-228): o valor é a data que o leitor dava antes (o "N de mes" do texto, em geral o último
    dia), com o 1º e o último dia em .ini e .fim. No fim de jogos() o jogo fica com data_intervalo e data_entre; a data de
    antes continua em data, como no leitor da RSSSF, para casar com a ESPN e o ogol: o importador da liga a tira na saída."""
    ini: str
    fim: str


def _entre(velho: str, ini: str, fim: str) -> _Entre:
    d = _Entre(velho)
    d.ini, d.fim = ini, (fim if fim >= ini else ini)
    return d


class _NomeLink(str):
    """Nome do clube dado pelo artigo linkado (pelo_link), com o nome como a página o escreve em .pagina (para o
    nomes_fonte do clubes.csv: parte 3a do parecer de 23/12/2026; antes ia o nome de exibição, "Patria (Los Ríos)")."""
    pagina: str


def _nome_link(nome: str, pagina: str) -> _NomeLink:
    n = _NomeLink(nome)
    n.pagina = pagina
    return n


def _sem_moldes(c: str, nomes: str) -> str:
    """Tira os moldes {{nome|...}} (com moldes e links dentro) da célula."""
    while (m := re.search(r"\{\{\s*(?:" + nomes + r")\b", c, re.I)):
        n, k = 0, m.start()
        while k < len(c):
            if c.startswith("{{", k):
                n += 1
                k += 2
            elif c.startswith("}}", k):
                n -= 1
                k += 2
                if n == 0:
                    break
            else:
                k += 1
        c = c[:m.start()] + " " + c[k:]
    return c


def texto_placar(cru: str, riscado: bool = False) -> str:
    """Texto da célula de placar sem as notas, com o placar do link (o rótulo, nunca o endereço), o de dentro do
    {{Enlace roto}} e o do {{small}} / <small>. O placar riscado (<s>1:1</s>, o de campo trocado pelo tribunal) sai; com
    riscado=True, devolve só ele."""
    c = re.sub(r"<!--.*?-->", "", cru)
    c = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?(?:</ref>|$)", " ", c, flags=re.S)
    c = _sem_moldes(c, r"refn|efn|nota al pie|cita|cita web|cita noticia")
    rx_s = r"<(s|del|strike)>(.*?)</\1>"
    if riscado:
        c = " ".join(m.group(2) for m in re.finditer(rx_s, c, re.I | re.S))
    else:
        c = re.sub(rx_s, " ", c, flags=re.I | re.S)
    # {{Enlace roto|1=[url 1 - 1] |2=url |bot=...}}: vale o 1º parâmetro
    while (m := re.search(r"\{\{\s*enlace roto\s*\|\s*(?:1\s*=\s*)?", c, re.I)):
        fim = c.find("}}", m.end())
        fim = len(c) if fim < 0 else fim
        corpo = c[m.end():fim]
        corpo = re.split(r"\|\s*(?:2|bot|fecha|t[ií]tulo)\s*=", corpo)[0]
        c = c[:m.start()] + corpo + c[fim + 2:]
    # link externo: o rótulo ("[http://... 3 – 2]" -> "3 – 2"; per-3 2014: "[http://...san-pedro'''0 – 0''']", o negrito
    # grudado no endereço)
    c = re.sub(r"\[https?://(?:[^\s\]']|'(?!''))*\s*([^\]]*)\]", r"\1", c)
    c = re.sub(r"https?://\S+", " ", c)
    c = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]", " ", c)
    # moldes de formatação em volta do placar ("{{small|(4 - 3 p.)}}", "{{esd|'''0 – 3 (w.o.)'''}}", um dentro do outro)
    antes = None
    while antes != c:
        antes = c
        c = re.sub(r"\{\{\s*(?:small|smaller|nowrap|centrado|center|esd|resize|big|sin negrita)\s*\|([^{}]*)\}\}", r" \1 ", c,
                   flags=re.I)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", c)
    c = re.sub(r"\{\{[^{}]*\}\}|<[^>]+>", " ", c)
    if re.match(r"^\s*(?:[a-z-]+\s*=\s*\"?[^|\"]*\"?\s*)+\|", c, re.I):   # atributos da célula
        c = c.split("|", 1)[1]
    c = c.replace("'''", "").replace("''", "").replace("&nbsp;", " ")
    c = c.replace("−", "-").replace("ː", ":").replace("—", "-")   # sinal de menos, dois-pontos fonético (per-2 2026), travessão
    # "1 - O" (letra O no lugar do zero, col-1 1990)
    c = re.sub(r"(?<=\d)(\s*[-–:]\s*)O\b", r"\g<1>0", c)
    c = re.sub(r"\bO(\s*[-–:]\s*)(?=\d)", r"0\1", c)
    return re.sub(r"\s+", " ", c).strip()


def parece_placar(t: str) -> bool:
    """Texto que tenta ser um placar ("2. 0", "3 (7) - 3 (6)"), não um número solto nem uma hora."""
    if re.fullmatch(r"\s*\d{1,2}:\d{2}\s*(?:h|hrs?\.?|horas)?\s*", t, re.I):
        return False
    return bool(re.search(r"\d\s*[^\w\s]{1,3}\s*\d|\d\s*\(\s*\d", t))


def ler_placar(cru: str, limpo: str | None = None, molde: bool = False) -> dict | None:
    """Placar de uma célula: {gm, gv, pen_m, pen_v, awd, oficial, placar_90, nota, nao_lido}. None sem placar.
    limpo: o texto que a cópia antiga usava (sem os consertos, o placar sai dele). molde: o "resultado" do {{Partido}},
    em que o par entre parênteses sem marca é o placar do 1º tempo ("3:0 (0:0)")."""
    if not CONSERTOS:
        ms = _SCORE.search(limpo if limpo is not None else cru)
        return {"gm": int(ms.group(1)), "gv": int(ms.group(2))} if ms else None
    t = texto_placar(cru)
    # pênaltis entre parênteses junto de cada lado: "0(4) - (2)2" (chi-2 2009), "3 (7) - 3 (6)" (ecu-2 1976), "1 (6)-1 (5)"
    if mx := re.fullmatch(r"\s*(\d{1,2})\s*\((\d{1,2})\)\s*[-–:]\s*\((\d{1,2})\)\s*(\d{1,2})\s*", t):
        return {"gm": int(mx.group(1)), "gv": int(mx.group(4)), "pen_m": int(mx.group(2)), "pen_v": int(mx.group(3))}
    if mx := re.fullmatch(r"\s*(\d{1,2})\s*\((\d{1,2})\)\s*[-–:]\s*(\d{1,2})\s*\((\d{1,2})\)\s*", t):
        return {"gm": int(mx.group(1)), "gv": int(mx.group(3)), "pen_m": int(mx.group(2)), "pen_v": int(mx.group(4))}
    # "2. 0": o ponto no lugar dos dois-pontos (col-2 2012, Alianza Petrolera x Atlético Bucaramanga, o jogo que faltava)
    if mx := re.fullmatch(r"\s*(\d{1,2})\.\s+(\d{1,2})\s*", t):
        return {"gm": int(mx.group(1)), "gv": int(mx.group(2)), "nota": f"placar escrito \"{t}\" na página (ponto no lugar de dois-pontos)"}
    ms = _SCORE.search(t)
    if not ms:
        return None
    r = {"gm": int(ms.group(1)), "gv": int(ms.group(2))}
    resto = t[ms.end():]
    mp = _PEN.search(resto)
    tribunal = _TRIBUNAL.search(cru)
    # "4:3 (3:3, 2:2)": placar depois da prorrogação, com o dos 90 minutos e o do 1º tempo (chi-2 1987, per-2, ven-2)
    if m2 := re.match(r"\s*\(\s*(\d{1,2})\s*[-–:]\s*(\d{1,2})\s*[,;]\s*(\d{1,2})\s*[-–:]\s*(\d{1,2})\s*\)", resto):
        a, b = int(m2.group(1)), int(m2.group(2))
        if (a, b) != (r["gm"], r["gv"]):
            if a == b and a <= min(r["gm"], r["gv"]):
                r["placar_90"] = (a, b)
                r["nota"] = f"depois da prorrogação (90 minutos: {a}-{b})"
            else:
                r["nao_lido"] = f"dois placares na célula ({t})"
        mp = None
        resto = ""
    elif m2 := re.match(r"\s*→\s*(\d{1,2})\s*[-–:]\s*(\d{1,2})", resto):   # "2:1 → 0:3": o de campo e o do tribunal (bol-2 2019)
        r["oficial"] = (int(m2.group(1)), int(m2.group(2)))
        r["so_tribunal"] = True
        mp = None
        resto = ""
    if mp and re.fullmatch(r"\s*'*\s*", resto[:mp.start()]):
        a, b, marca = int(mp.group(1)), int(mp.group(2)), (mp.group(3) or "").lower().replace(" ", "")
        if marca.startswith("c") or marca.startswith("g"):   # "(1–0 c.)": desempate pelos escanteios / gol fora: fica na nota
            r["nota"] = f"desempate {a}-{b} ({'escanteios' if marca.startswith('c') else 'gol fora'}, nota da Wikipédia)"
        elif marca.startswith("p"):
            r["pen_m"], r["pen_v"] = a, b
        elif tribunal:   # "2 - 2 (0-1)" com a nota do tribunal: vale o do tribunal
            r["oficial"] = (a, b)
        else:
            # sem marca: pênaltis ("0 - 0(5-4)": empate, par sem empate e com 3 ou mais) ou o placar do 1º tempo ("3:0 (0:0)"
            # no molde {{Partido}}: cada lado com no máximo os gols do fim); os dois possíveis, ou nenhum: não lido
            pode_pen = r["gm"] == r["gv"] and a != b and max(a, b) >= 3
            pode_ht = a <= r["gm"] and b <= r["gv"]
            if pode_pen and not pode_ht:
                r["pen_m"], r["pen_v"] = a, b
            elif molde and pode_ht:
                pass   # o 1º tempo do molde
            elif molde and not pode_pen and r["gm"] != r["gv"]:
                r["nota"] = f"({a}-{b}) na página: o placar somado ou o da ida (nota da Wikipédia)"
            elif not pode_ht or pode_pen:
                r["nao_lido"] = f"par entre parênteses depois do placar ({t})"
    elif mt := re.match(r"\s*(\d{1,2})\s*[-–:]\s*(\d{1,2})\s*\(?\s*(?:pen|penales|p\.)", resto, re.I):
        r["pen_m"], r["pen_v"] = int(mt.group(1)), int(mt.group(2))   # "0 : 0<br/>{{small|0 : 3 (pen.)}}" (col-2 1998)
    elif (mt := _SCORE.search(resto)) and not re.search(r"[a-záéíóú]{3}", resto[:mt.start()], re.I) and \
            not re.search(r"/|y\b|ida|vuelta", resto[:mt.start()], re.I):
        r["nao_lido"] = f"dois placares na célula ({t})"
    # placar riscado: o de campo, trocado pelo tribunal ("3:0 <br> <s>1:1 (0:1)</s>", per-3 2023)
    if "oficial" not in r and (mr := _SCORE.search(texto_placar(cru, riscado=True))):
        r["oficial"] = (r["gm"], r["gv"])
        r["so_tribunal"] = True
        r["gm"], r["gv"] = int(mr.group(1)), int(mr.group(2))
    if "oficial" not in r and _MESA.search(cru):
        r["awd"] = True
    return r


def provincia(c: str) -> str | None:
    """Bandeira da célula: "{{bandera|Manabí}}", "[[Archivo:Bandera Provincia Los Ríos.svg|...]]" -> "Manabí"."""
    if m := re.search(r"\{\{\s*bandera\|([^}|]+)", c, re.I):
        return m.group(1).replace("(Ecuador)", "").strip()
    if m := re.search(r"Bandera (?:de la )?Prov[ií]ncia (?:de |del )?([^.|\]]+)\.(?:svg|png)", c, re.I):
        return m.group(1).strip()
    return None


def alvo_clube(c: str) -> str | None:
    """Artigo linkado na célula do clube (sem escudos e bandeiras): "[[Club Sport Patria|Patria]]" -> "Club Sport Patria"."""
    c = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]|\{\{[^{}]*\}\}|<ref[^>]*/>|<ref[^>]*>.*?(?:</ref>|$)", " ", c)
    # o link do clube é o de rótulo mais longo ("[[Regla del gol de visitante|(v.)]] [[Club X|X]]": o 2º)
    links = [(len((m.group(2) or m.group(1)).strip()), m.group(1).strip()) for m in re.finditer(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|([^\]]*))?\]\]", c)]
    return max(links)[1] if links else None


def rotulo_e_alvo(c: str) -> list[tuple[str, str, str | None]]:
    """[(rótulo, artigo, província)] dos clubes de uma linha "|nombre_PAT={{bandera|Los Ríos}} [[Club ...|Patria]]" (módulo
    de tabela) ou de uma célula com bandeira e link ("{{bandera|Manabí}} [[Club Deportivo Politécnico de Manabí|Politécnico]]")."""
    saida = []
    for m in re.finditer(r"(\{\{\s*bandera\|[^}]*\}\}|\[\[Archivo:Bandera[^\]]*\]\])\s*'*\s*\[\[([^\]|#]+)(?:\|([^\]]*))?\]\]", c, re.I):
        saida.append(((m.group(3) or m.group(2)).strip().strip("'"), m.group(2).strip(), provincia(m.group(1))))
    return saida


class Leitor:
    """Configuração e leitura de uma liga. Os parâmetros repetem o que cada cópia antiga fazia (ver o docstring do módulo
    e o wikipedia_jogos.py de cada liga)."""

    def __init__(self, liga: str, pasta: Path, fases: list, torneios: tuple = ("Apertura", "Clausura"),
                 modo: str = "fase_de", fora: str = FORA_PADRAO, **op):
        self.liga, self.pasta, self.fases, self.torneios, self.modo, self.fora = liga, pasta, fases, torneios, modo, fora
        self.ano = 0
        padrao = dict(
            limpa_rsplit=True, limpa_auf=False, limpa_link="",        # _limpa: "|" sobrando; {{AUF|X}}; link externo
            data_molde=True, data_mes_dia=True, data_molde_sem_ano=False, ano_fim=False,
            cab_visita=False, data_titulo_so_rodada=False, jornada=False, coluna_dia=False,
            siglas_ordem=False, partidos_na_linha=False, tpl_encadeado=False, tpl_campo_sem_barra=False,
            tpl_fecha_na_linha=True, matriz_diag=False, mand_link_sem_barra=True, chaves_ecu3=False,
            sem_comentarios=False, penalti_barra_dupla=False, bol2=False, fase_grupos_2020=False, final_nivel2=False,
            chaveamento=(), negrito_fase_final=False, lista_tira_matriz="sempre", pilha=True, col1_texto=False,
            col2_desempate=False, sobe=None, fora_escopo=True, anos_listas=(), anos_texto=(), pelo_link={},
            ano_fim_ficha=True, notas={})
        for k, v in op.items():
            if k not in padrao:
                raise TypeError(f"parâmetro desconhecido: {k}")
        padrao.update(op)
        for k, v in padrao.items():
            setattr(self, k, v)

    # ------------------------------------------------------------------------------------------- títulos e fases
    def _fase(self, titulo: str) -> str | None:
        if self.fase_grupos_2020 and self.ano >= 2020 and re.search(r"fase de grupos", titulo, re.I):
            return "Segunda fase"   # bol-2: de 2020 em diante a "Fase de grupos" é a Segunda fase
        for rx, nome in self.fases:
            if re.search(rx, titulo, re.I):
                return nome
        return None if self.modo == "fase_de" else titulo

    def _conhecida(self, titulo: str) -> bool:
        return any(re.search(rx, titulo, re.I) for rx, _ in self.fases)

    def fase_de(self, tit: dict[int, str]) -> str:
        """Fase pelos títulos de nível 2 em diante: o torneio do ano (Apertura, Clausura) vira prefixo ("Apertura: Final"); o
        título conhecido mais fundo vale; "Mata-mata" sem fase mais funda vale "Final". FORA_ESCOPO em qualquer nível tira a
        seção."""
        if self.final_nivel2 and re.fullmatch(r"final(es)?", tit.get(2, "").strip(), re.I):
            return "Final"   # arg-2: a final do título (fora do reducido)
        torneio, fase = "", ""
        for n in sorted(tit):
            if n < 2:
                continue
            f = self._fase(tit[n])
            if f == FORA_ESCOPO:
                return FORA_ESCOPO
            if f in self.torneios:
                torneio, fase = f, ""
            elif f is not None and not (f == "" and fase):
                fase = f
        if fase == "Mata-mata":
            fase = "Final"
        return f"{torneio}: {fase}" if torneio and fase else (torneio or fase)

    @staticmethod
    def _departamento(t: str) -> str:
        """"Beni (ABF)" -> "Beni"; título que não é de departamento -> "" (bol-2)."""
        return "" if re.search(r"fase|grupo|resultado|cuadrangular", t, re.I) else re.sub(r"\s*\(.*$", "", t).strip()

    def grupo_de(self, tit: dict[int, str]) -> str:
        """Grupo pelos títulos de nível 3 a 5: "Grupo A" -> "A"; "Grupo Occidental" -> o nome (ven-2)."""
        if self.bol2:
            t3 = tit.get(3, "")
            if m := re.search(r"cuadrangular final\s*—\s*([^(]+)", t3, re.I):
                return m.group(1).strip()
            if re.search(r"fase preliminar", tit.get(2, ""), re.I) and (m := re.match(r"Grupo\s+([A-Z0-9])\b", tit.get(4, ""), re.I)):
                return f"{self._departamento(t3)} {m.group(1).upper()}".strip()
        grupo = ""
        for n in (3, 4, 5):
            if m := re.match(r"(?:Grupo|Group|Hexagonal|Cuadrangular)\s+([A-Z0-9])\b", tit.get(n, ""), re.I):
                grupo = m.group(1).upper()
            elif m := re.match(r"(?:Grupo|Group)\s+(\w[\w\s–-]*?)\s*$", tit.get(n, ""), re.I):
                grupo = m.group(1).replace("–", "-")
            elif self.bol2 and (m := re.search(r"(?:Serie|Grupo)\s+\"([A-Z])\"", tit.get(n, ""))):
                grupo = m.group(1)
        return grupo

    def sobe_tit(self, tit: dict[int, str]) -> dict[int, str]:
        """ecu-3: sob "Etapa nacional" / "Fase nacional" / "Fases finales" (nível 2), os títulos sobem um nível."""
        if self.sobe and re.match(self.sobe, tit.get(2, ""), re.I):
            return {k - 1: v for k, v in tit.items() if k > 2}
        return tit

    def contexto(self, tit_: dict[int, str]) -> tuple[str, str, str]:
        """(fase, grupo, chave da seção) pelos títulos em vigor, no modo da cópia de origem."""
        secao = " / ".join(tit_[k] for k in sorted(tit_))
        tit = self.sobe_tit(tit_)
        if self.modo == "fase_de":
            return self.fase_de(tit), self.grupo_de(tit), secao
        _f = self._fase
        fase = _f(tit.get(2, ""))
        if self.modo == "col2":
            if fase in self.torneios:   # col-2: fase dentro do Apertura ou do Finalización ("Apertura: Final")
                if tit.get(3) and self._conhecida(tit[3]) and _f(tit[3]) not in ("", *self.torneios):
                    fase = f"{fase}: {_f(tit[3])}"
            elif tit.get(3) and (fase == "" and self._conhecida(tit.get(2, "")) and self._conhecida(tit[3])
                                 and _f(tit[3]) not in ("", *self.torneios)
                                 or _f(tit[3]) in _FINAIS or (self.col2_desempate and _f(tit[3]).startswith("Desempate"))):
                fase = _f(tit[3])   # col-2: também os quadrangulares sob "Todos contra todos" (2021-I, 2021-II)
            rx_g = r"(?:Grupo|Group)\s+([A-Z0-9])\b"
        elif self.modo == "col1":
            if tit.get(3) and _f(tit[3]) in _FINAIS:
                fase = _f(tit[3])
            if re.match(r"repechaje", tit.get(3, ""), re.I):   # 1989: quadrangular de repescagem (CO-012)
                fase = "Repescagem dos quadrangulares"
            rx_g = r"(?:Grupo|Group|Cuadrangular)\s+([A-Z0-9])\b"
        else:   # "bol1": BOL1-002, a final no nível 4 (1982)
            for n in (3, 4):
                if tit.get(n) and _f(tit[n]) in (*_FINAIS, "Desempate do vice"):
                    fase = _f(tit[n])
            rx_g = r"(?:Grupo|Group)\s+([A-Z0-9])\b"
        grupo = ""
        for n in (3, 4):
            if m := re.match(rx_g, tit.get(n, ""), re.I):
                grupo = m.group(1).upper()
        return fase, grupo, secao

    # --------------------------------------------------------------------------------------------- texto
    def _limpa(self, c: str) -> str:
        # identidade pelo artigo (ECU3-002 a 007): a célula que linka um artigo de pelo_link vira o nome do clube certo (nos
        # jogos e nas tabelas, que usam este _limpa); o nome como a página o escreve fica em .pagina
        if CONSERTOS and self.pelo_link and "[[" in c:
            for m in re.finditer(r"\[\[([^\]|#]+)", c):
                if m.group(1).strip() in self.pelo_link:
                    return _nome_link(self.pelo_link[m.group(1).strip()], self._limpa_texto(c))
        return self._limpa_texto(c)

    def _limpa_texto(self, c: str) -> str:
        if self.limpa_link == "ecu3":   # ecu-3: placar como rótulo do link para a súmula, às vezes dentro de {{Enlace roto}}
            c = re.sub(r"\{\{\s*Enlace roto\s*\|\s*(?:1\s*=\s*)?(\[[^\]]*\])[^{}]*\}\}", r"\1", c, flags=re.I)
            c = re.sub(r"\[https?://[^\s\]]+\s*([^\]]*)\]", r"\1", c)
        if self.limpa_auf:
            c = re.sub(r"\{\{\s*AUF\s*\|([^}|]+)[^}]*\}\}", r"\1", c)   # uru-2: clube no molde "{{AUF|Albion}}"
            c = re.sub(r"\{\{\s*(?:abreviaci[oó]n|abreviatura)\s*\|([^}|]+)[^}]*\}\}", r"\1", c, flags=re.I)
        c = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]|<ref[^>]*/>|<ref[^>]*>.*?(?:</ref>|$)", " ", c)
        c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", c)
        if self.limpa_link == "par2":   # par-2: placar dentro de link externo ("[https://... 2 - 2]")
            c = re.sub(r"\[https?://\S+\s+([^\]]*)\]", r"\1", c)
        c = re.sub(r"\{\{[^{}]*\}\}|<[^>]+>", " ", c)
        if re.match(r"^\s*(?:[a-z-]+\s*=\s*\"?[^|\"]*\"?\s*)+\|", c, re.I):   # atributos da célula: "bgcolor=#D0E7FF|'''Santa Fe"
            c = c.split("|", 1)[1]
        if self.limpa_rsplit:   # COL2-004 (1995): "|" sobrando na célula: vale o texto depois dele
            c = c.rsplit("|", 1)[-1]
        return re.sub(r"\s+", " ", c.replace("'''", "").replace("''", "")).strip()

    @staticmethod
    def _alvo(c: str) -> str | None:
        """Alvo do link da célula: "[[América de Cali|AME]]" -> "América de Cali"."""
        m = re.search(r"\[\[([^\]|]+)\|[^\]]*\]\]", c)
        return m.group(1).strip() if m else None

    @staticmethod
    def _celulas(linha: str) -> list[str]:
        s = linha.strip()
        sep = "!!" if s.startswith("!") else "||"
        return [c for c in s[1:].split(sep)]

    # --------------------------------------------------------------------------------------------- datas
    def _data_ano(self, txt: str, ano: int) -> str | None:
        if CONSERTOS and (mi := _INTERVALO_ES.search(txt)) and not re.search(r"\{\{fecha\|", txt, re.I):   # D-228
            if mi.group(1):
                a = int(mi.group(4) or ano)
                m1 = m2 = MESES.get(mi.group(3).lower().replace("setiembre", "septiembre"))
                d1, d2 = int(mi.group(1)), int(mi.group(2))
            else:
                a = int(mi.group(9) or ano)
                m1 = MESES.get(mi.group(6).lower().replace("setiembre", "septiembre"))
                m2 = MESES.get(mi.group(8).lower().replace("setiembre", "septiembre"))
                d1, d2 = int(mi.group(5)), int(mi.group(7))
            if m1 and m2 and 1 <= d1 <= 31 and 1 <= d2 <= 31 and (m1, d1) != (m2, d2):
                velho = self._data_ano_texto(txt, ano)
                if velho:
                    return _entre(velho, f"{a}-{m1:02d}-{d1:02d}", f"{a}-{m2:02d}-{d2:02d}")
        return self._data_ano_texto(txt, ano)

    def _data_ano_texto(self, txt: str, ano: int) -> str | None:
        if self.data_molde:
            # CO-009: "{{fecha|12|12|2025}}"; per-3 (Copa Perú 2023 e 2024): sem o ano, "{{fecha|24|11|}}"
            rx = r"\{\{fecha\|(\d{1,2})\|(\d{1,2})\|(\d{4})?" if self.data_molde_sem_ano else r"\{\{fecha\|(\d{1,2})\|(\d{1,2})\|(\d{4})"
            if m := re.search(rx, txt, re.I):
                return f"{int(m.group(3) or ano)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
        if m := re.search(r"(\d{1,2}) de (\w+)(?: de (\d{4}))?", txt):
            mes = MESES.get(m.group(2).lower())
            if mes:
                return f"{int(m.group(3) or ano)}-{mes:02d}-{int(m.group(1)):02d}"
        if self.data_mes_dia:
            # CO-020: título da rodada com o mês antes do dia ("Fecha 1 septiembre 14", "Fecha 1 (Marzo 5)", "(febrero 16/1975)")
            for m in re.finditer(r"\b([a-záéíóú]{4,10})\.?\s+(\d{1,2})\b(?:\s*/\s*(\d{4})|,?\s*(?:de\s+)?(\d{4}))?", txt, re.I):
                mes = MESES.get(m.group(1).lower())
                if mes and 1 <= int(m.group(2)) <= 31:
                    return f"{int(m.group(3) or m.group(4) or ano)}-{mes:02d}-{int(m.group(2)):02d}"
        return None

    def _data(self, txt: str, ano: int, ano_fim: int | None = None, mes_inicio: int | None = None) -> str | None:
        """Data do texto; sem o ano escrito, o da temporada. Temporada de dois anos ("2015-16"): janeiro a junho no
        segundo ano; temporada de um ano que começa tarde (mes_inicio, da ficha): o mês antes do início vai para o ano
        seguinte (CHI2-015, CHI3-010)."""
        d = self._data_ano(txt, ano)
        if d and not re.search(r"\d{4}", txt):
            acerta = lambda x: (f"{ano_fim}{x[4:]}" if ano_fim and int(x[5:7]) <= 6 else
                                f"{ano + 1}{x[4:]}" if mes_inicio and int(x[5:7]) < mes_inicio and int(x[5:7]) <= 6 else x)
            d = _entre(acerta(d), acerta(d.ini), acerta(d.fim)) if isinstance(d, _Entre) else acerta(d)
        return d

    @staticmethod
    def mes_inicio_ficha(ls: list[str]) -> int | None:
        """Mês da "fecha de inicio" da ficha (só quando a ficha não põe o fim num ano antes do início)."""
        for l in ls[:200]:
            if m := re.match(r"^\s*\|\s*fecha de inicio\s*=\s*(\d{1,2}) de (\w+)", l, re.I):
                return MESES.get(m.group(2).lower())
        return None

    # --------------------------------------------------------------------------------------------- jogos
    def _jogo_lista(self, i: int, loc: tuple, vis: tuple, res: tuple, chave: str, **kw) -> Jogo | None:
        """Jogo de uma linha de lista (ou de molde): placar, pênaltis, tribunal, mesa e identidade."""
        p = ler_placar(res[1], res[0])
        if p is None:
            return None
        gm, gv = p["gm"], p["gv"]
        esp, nota, gmo = "", "", None
        tribunal = _TRIBUNAL.search(res[1])
        if CONSERTOS:
            if "oficial" in p:
                gmo = p["oficial"]
                # (o importador já põe o "placar em campo" na observação; o texto antigo fica no par entre parênteses)
                esp, nota = "awd", (f"o tribunal deu {gmo[0]}-{gmo[1]} (nota da Wikipédia)" if p.get("so_tribunal") else
                                    f"placar em campo {gm}-{gv}; o tribunal deu {gmo[0]}-{gmo[1]}")
            elif p.get("awd"):
                gmo, esp, nota = (gm, gv), "awd", "decidido fora de campo (W.O. ou mesa, nota da Wikipédia)"
            if p.get("nota"):
                nota = (nota + "; " if nota else "") + p["nota"]
        elif tribunal and (mo := re.search(r"\(\s*(\d{1,2})\s*[-–:]\s*(\d{1,2})\s*\)", res[0])):
            gmo = (int(mo.group(1)), int(mo.group(2)))
            esp, nota = "awd", f"placar em campo {gm}-{gv}; o tribunal deu {gmo[0]}-{gmo[1]}"
        j = Jogo(linha=i, mandante=loc[0], visitante=vis[0], gm=gm, gv=gv, especial=esp, nota=nota,
                 texto=f"wiki-es_{chave.replace(' ', '_')}:{i}", **kw)
        if gmo:
            j.gm_of, j.gv_of = gmo
        if CONSERTOS and p.get("placar_90"):
            j.prorrogacao, j.placar_90 = True, p["placar_90"]
        if CONSERTOS and p.get("pen_m") is not None and j.pen_m is None:
            j.pen_m, j.pen_v = p["pen_m"], p["pen_v"]
        if CONSERTOS and p.get("nao_lido"):
            NAO_LIDAS.append((f"wiki-es_{chave.replace(' ', '_')}:{i} {res[1].strip()[:200]}", p["nao_lido"]))
        self._identidade(j, loc[1], vis[1])
        return j

    @staticmethod
    def _identidade(j: Jogo, cru_m: str, cru_v: str) -> None:
        j.alvo_m, j.alvo_v = alvo_clube(cru_m), alvo_clube(cru_v)
        j.prov_m, j.prov_v = provincia(cru_m), provincia(cru_v)

    def _pelo_link(self, js: list[Jogo], clubes_tab: dict) -> None:
        """Identidade pelo artigo (ECU3-002 a 007): o jogo sem link (lista com o nome solto) recebe o artigo e a bandeira da
        tabela do mesmo grupo (módulo "nombre_XXX=", ou da página, se o rótulo só aparece uma vez); depois, o artigo que está
        em pelo_link troca o nome curto pelo nome do clube certo."""
        for j in js:
            for lado in ("m", "v"):
                nome = j.mandante if lado == "m" else j.visitante
                if getattr(j, f"alvo_{lado}", None):
                    continue
                cand = clubes_tab.get((j.fase, j.grupo), {}).get(nome) or                     (next(iter(clubes_tab.get(None, {}).get(nome, ())), None) if len(clubes_tab.get(None, {}).get(nome, ())) == 1 else None)
                setattr(j, f"alvo_{lado}", cand[0] if cand else None)
                if cand and not getattr(j, f"prov_{lado}", None):
                    setattr(j, f"prov_{lado}", cand[1])
            if self.pelo_link:
                # o nome como a página o escreve (nome_pagina_m, nome_pagina_v): o do _limpa ou o de antes da troca
                for lado, alvo in (("m", j.alvo_m), ("v", j.alvo_v)):
                    atr = "mandante" if lado == "m" else "visitante"
                    nome = getattr(j, atr)
                    if isinstance(nome, _NomeLink):
                        setattr(j, f"nome_pagina_{lado}", nome.pagina)
                        setattr(j, atr, str(nome))
                    elif alvo in self.pelo_link and nome != self.pelo_link[alvo]:
                        setattr(j, f"nome_pagina_{lado}", nome)
                        setattr(j, atr, self.pelo_link[alvo])

    def _nao_lida(self, chave: str, i: int, cru: str, motivo: str) -> None:
        if CONSERTOS:
            NAO_LIDAS.append((f"wiki-es_{chave.replace(' ', '_')}:{i} {cru.strip()[:200]}", motivo))

    def _chaveamento(self, ls: list[str], chave: str) -> list[Jogo]:
        """bol-2 (2026): o mata-mata final só no chaveamento ({{Copa}}: RDn, RDn-teamK, RDn-scoreK-1/-2 = ida e volta, -3 =
        soma, com os pênaltis entre parênteses). Mando presumido: a ida na casa do primeiro do par; sem data."""
        campos: dict[str, tuple[int, str]] = {}
        dentro = False
        for i, l in enumerate(ls):
            s = l.strip()
            if re.match(r"^\|?\s*\{\{Copa\b", s):
                dentro = True
                continue
            if dentro and (m := re.match(r"^\|\s*(RD\d+(?:-\w+?\d+(?:-\d)?)?)\s*=\s*(.*)$", s)):
                campos[m.group(1)] = (i, m.group(2))
            elif dentro and s.startswith("}}"):
                dentro = False
        saida = []
        r = 1
        _l = self._limpa
        while f"RD{r}" in campos:
            fase = self._fase(_l(campos[f"RD{r}"][1])) or ""
            k = 1
            while f"RD{r}-team{k}" in campos and f"RD{r}-team{k + 1}" in campos:
                (i, ta), (_, tb) = campos[f"RD{r}-team{k}"], campos[f"RD{r}-team{k + 1}"]
                a, b = _l(ta), _l(tb)
                g = lambda t, n: campos.get(f"RD{r}-score{t}-{n}", (0, ""))[1]
                gols = lambda t, n: int(m.group(1)) if (m := re.match(r"\D*(\d{1,2})", _l(g(t, n)))) else None
                pa, pb = re.search(r"\((\d{1,2})\)", g(k, 3)), re.search(r"\((\d{1,2})\)", g(k + 1, 3))
                ida = (gols(k, 1), gols(k + 1, 1))
                volta = (gols(k + 1, 2), gols(k, 2))
                texto = f"wiki-es_{chave.replace(' ', '_')}:{i}"
                nota = "chaveamento da Wikipédia: mando presumido"
                if None not in ida:
                    saida.append(Jogo(linha=i, mandante=a, visitante=b, gm=ida[0], gv=ida[1], fase=fase, nota=nota, texto=texto))
                if None not in volta:
                    saida.append(Jogo(linha=i, mandante=b, visitante=a, gm=volta[0], gv=volta[1], fase=fase, nota=nota, texto=texto,
                                      pen_m=int(pb.group(1)) if pa and pb else None, pen_v=int(pa.group(1)) if pa and pb else None))
                k += 2
            r += 1
        return saida

    def jogos(self, chave: str, forca_listas: bool = False) -> list[Jogo]:
        arq = self.pasta / f"es_{chave.replace(' ', '_')}.txt"
        ls = arq.read_text(encoding="utf-8").splitlines()
        if self.sem_comentarios:
            # chi-3 (2012): matriz com comentário HTML na célula ("|<!--   Colo Colo   -->7-4") e cabeçalho "!|[[...|AI B]]"
            ls = [re.sub(r"<!--.*?-->", "", l).replace("!|[[", "![[") for l in ls]
        if self.penalti_barra_dupla:
            # per-3 (Copa Perú 2024, semifinal): o campo com a barra dobrada ("||resultado penalti = 5:4") perdia os pênaltis
            ls = [re.sub(r"^\|\|(resultado penalti\s*=)", r"|\1", l) for l in ls]
        self.ano = ano = int(chave[:4])
        ano_fim = ano + 1 if (self.ano_fim or CONSERTOS) and re.fullmatch(r"\d{4}-\d{2}", chave) else None
        mes_ini = self.mes_inicio_ficha(ls) if CONSERTOS and self.ano_fim_ficha and not ano_fim else None
        _data = lambda txt: self._data(txt, ano, ano_fim, mes_ini)
        _limpa, _alvo, _celulas, contexto_ = self._limpa, self._alvo, self._celulas, self.contexto
        listas = ano in self.anos_listas or forca_listas
        saida: list[tuple[str, str, Jogo]] = []   # (seção, tipo, jogo)
        st = {"tit": {}, "rodada": None, "data": None}
        pilha: list[list[tuple[int, str]]] = []
        linhas_tab: list[tuple[int, str]] = []
        nivel_tab = 0
        texto_de = lambda i: f"wiki-es_{chave.replace(' ', '_')}:{i}"

        def contexto() -> tuple[str, str, str]:
            return contexto_(st["tit"])

        def processa_tabela(tab: list[tuple[int, str]]):
            tit = st["tit"]
            linhas = []   # [(nº da linha, [células cruas])]
            atual: list[tuple[int, str]] = []
            for i, l in tab:
                s = l.strip()
                if s.startswith("|-") or s.startswith("{|") or s.startswith("|}"):
                    if atual:
                        linhas.append((atual[0][0], [c for _, c in atual]))
                    atual = []
                    continue
                if s.startswith(("|", "!")):
                    atual += [(i, c) for c in _celulas(s)]
            if atual:
                linhas.append((atual[0][0], [c for _, c in atual]))
            # célula com rowspan=N vale também para as N-1 linhas seguintes, na mesma coluna ("Primera" da rodada, a data)
            carregadas: dict[int, list] = {}
            for k, (i, cel) in enumerate(linhas):
                nova, col = [], 0
                for c in cel + [None]:
                    while col in carregadas:
                        resto, valor = carregadas[col]
                        nova.append(valor)
                        if resto <= 1:
                            del carregadas[col]
                        else:
                            carregadas[col] = [resto - 1, valor]
                        col += 1
                    if c is None:
                        break
                    if (mr := re.search(r"rowspan\s*=\s*\"?(\d+)", c)) and int(mr.group(1)) > 1:
                        carregadas[col] = [int(mr.group(1)) - 1, c]
                    nova.append(c)
                    col += 1
                linhas[k] = (i, nova)
            fase, grupo, secao = contexto()
            if self.fora_escopo and fase == FORA_ESCOPO:
                return
            isento = r"resultado|fecha|partido|(Serie|Grupo) \"[A-Z]\"" if self.bol2 else r"resultado|fecha|partido"
            if re.search(self.fora, secao.split(" / ")[-1] if secao else "", re.I) and not re.search(isento, secao, re.I):
                return
            if re.search(r"estad[ií]stica|goleador|r[eé]cord|asistencia", tit.get(2, ""), re.I):
                return
            cab: list[str] | None = None
            siglas: list[str] | None = None
            diag: list | None = None
            n_sig = 0
            ordem: list[str] | None = None   # par-2 (2011): mandantes na ordem das linhas, para as siglas sem link
            ini_saida = len(saida)
            rx_fecha = r"(?:fecha|jornada)\s+(\d+)" if self.jornada else r"fecha\s+(\d+)"
            for k, (i, cel) in enumerate(linhas):
                txt = [_limpa(c) for c in cel]
                junto = " ".join(txt).lower()
                if m := re.search(rx_fecha, junto):
                    if len([t for t in txt if t]) <= 2:
                        st["rodada"] = int(m.group(1))
                        st["data"] = _data(junto) if self.data_titulo_so_rodada else (_data(junto) or st["data"])
                        continue
                if self.chaves_ecu3 and "local en la ida" in junto and "local en la vuelta" in junto:
                    # ecu-3: tabela de chaves (2020-2025): "Fechas | Local en la ida | Global | Local en la vuelta | Ida | Vuelta"
                    cab = ["chave:" + ("ida" if t.lower() == "ida" else "vuelta" if t.lower() == "vuelta" else
                                       "a" if "ida" in t.lower() else "b" if "vuelta" in t.lower() else t.lower()) for t in txt]
                    continue
                if self.chaves_ecu3 and cab and cab[0].startswith("chave:"):
                    d = {cab[n][6:]: (txt[n], cel[n]) for n in range(min(len(cab), len(txt)))}
                    a_, b_ = d.get("a", ("", ""))[0], d.get("b", ("", ""))[0]
                    if not a_ or not b_:
                        continue
                    glob = d.get("global", ("", ""))[0]
                    pen = re.search(r"\(\s*(\d{1,2})\s*[-–:]\s*(\d{1,2})\s*(?:p|pen)", glob + " " + d.get("vuelta", ("", ""))[0], re.I)
                    # os placares da ida e da volta vêm do lado de quem jogou a ida em casa (como o global): a volta inverte
                    for lado, m_, v_ in (("ida", a_, b_), ("vuelta", b_, a_)):
                        t_, c_ = d.get(lado, ("", ""))
                        ms = _SCORE.search(texto_placar(c_) if CONSERTOS else t_)
                        if not ms:   # "Cancelado": sem jogo
                            continue
                        ga, gb = int(ms.group(1)), int(ms.group(2))
                        gm, gv = (ga, gb) if lado == "ida" else (gb, ga)
                        j = Jogo(linha=i, mandante=m_, visitante=v_, gm=gm, gv=gv, fase=fase, grupo=grupo, data=None,
                                 texto=texto_de(i) + ("v" if lado == "vuelta" else ""))
                        if re.search(r"no se present|por reglamento|walkover", c_, re.I):
                            j.especial = "awd"
                            j.nota = "partido ganado por reglamento (nota da Wikipédia)"
                            if CONSERTOS:
                                j.gm_of, j.gv_of = j.gm, j.gv
                        if pen and lado == "vuelta":
                            j.pen_m, j.pen_v = int(pen.group(2)), int(pen.group(1))
                        ca, cb = d.get("a", ("", ""))[1], d.get("b", ("", ""))[1]
                        self._identidade(j, ca if lado == "ida" else cb, cb if lado == "ida" else ca)
                        saida.append((secao, "lista", j))
                    continue
                if self.chaves_ecu3 and "equipo 1" in junto and "equipo 2" in junto:   # ecu-3: final de 2020-2025
                    cab = ["local" if t.lower() == "equipo 1" else "visitante" if t.lower() == "equipo 2" else
                           "res" if re.search(r"resultado", t, re.I) else t.lower() for t in txt]
                    continue
                vis_rx = "visita" if self.cab_visita else "visitante"
                if "local" in junto and vis_rx in junto:   # chi-2: "Visita" (2025, 2026) além de "Visitante"
                    cab = [("local" if "local" in t.lower() else "visitante" if vis_rx in t.lower() else
                            "res" if re.search(r"resultado|marcador|score", t, re.I) or (listas and re.fullmatch(r"res\.?", t.strip(), re.I))
                            else t.lower()) for t in txt]
                    continue
                if cab:
                    d = {cab[n]: (txt[n], cel[n]) for n in range(min(len(cab), len(txt)))}
                    loc, vis, res = d.get("local"), d.get("visitante"), d.get("res")
                    if loc and vis and res:
                        col_data = (d.get("fecha") or d.get("día") or d.get("dia") or ("", "")) if self.coluna_dia else d.get("fecha", ("", ""))
                        g_jogo = grupo
                        if self.bol2:
                            g_col = d.get("grupo", ("", ""))[0].strip()   # 2026: coluna "Grupo"
                            g_jogo = (f"{self._departamento(tit.get(3, ''))} {g_col}".strip()
                                      if re.search(r"fase preliminar", tit.get(2, ""), re.I) else g_col) if re.fullmatch(r"[A-Z0-9]", g_col) else grupo
                        j = self._jogo_lista(i, loc, vis, res, chave, rodada=st["rodada"],
                                             data=_data(col_data[0]) or st["data"], fase=fase, grupo=g_jogo)
                        if j is not None:
                            if self.chaves_ecu3 and (mp := re.search(r"\(\s*'*\s*(\d{1,2})\s*[:\-–]\s*(\d{1,2})\s*'*\s*\[\[Tiros", res[1])):
                                j.pen_m, j.pen_v = int(mp.group(1)), int(mp.group(2))
                            saida.append((secao, "lista", j))
                        elif CONSERTOS and parece_placar(texto_placar(res[1])):
                            self._nao_lida(chave, i, res[1], "célula de placar sem placar legível")
                    continue
                # CO-004: lista sem cabeçalho, uma linha por jogo em 4 células ("América | 1 | 0 | Medellín")
                if (listas and not cab and len(txt) == 4 and txt[0] and txt[3] and not txt[0][:1].isdigit()
                        and re.fullmatch(r"\d{1,2}", txt[1]) and re.fullmatch(r"\d{1,2}", txt[2])):
                    saida.append((secao, "lista", Jogo(linha=i, mandante=txt[0], visitante=txt[3], gm=int(txt[1]), gv=int(txt[2]),
                                                       rodada=st["rodada"], data=st["data"], fase=fase, grupo=grupo, texto=texto_de(i))))
                    continue
                # CO-004: lista sem cabeçalho em 3 células ("Quindío || 2–1 || América", 1961)
                if (listas and not cab and len(txt) == 3 and txt[0] and txt[2] and not txt[0][:1].isdigit() and not txt[2][:1].isdigit()
                        and (ms := re.fullmatch(r"\s*(\d{1,2})\s*[-–:]\s*(\d{1,2})\s*", txt[1]))):
                    saida.append((secao, "lista", Jogo(linha=i, mandante=txt[0], visitante=txt[2], gm=int(ms.group(1)),
                                                       gv=int(ms.group(2)), rodada=st["rodada"], data=st["data"], fase=fase,
                                                       grupo=grupo, texto=texto_de(i))))
                    continue
                # ven-2: matriz com siglas sem link no cabeçalho ("!SOC") e "X" na diagonal; a coluna n é o clube da linha
                # que tem o "X" na posição n (resolvido no fim da tabela; só o primeiro cabeçalho)
                if self.matriz_diag and not diag and not siglas and not cab and sum(1 for t in txt if _SIGLA.fullmatch(t)) >= 3 and \
                        not any(_SCORE.search(t) for t in txt):
                    n_sig = sum(1 for t in txt if _SIGLA.fullmatch(t))
                    diag = []
                    continue
                if diag is not None:
                    # a diagonal é o "X" ou, em 2010/11, a célula vazia pintada de #006699
                    pos = (txt[1:].index("X") if "X" in txt[1:] else
                           next((n for n, c in enumerate(cel[1:]) if "006699" in c and not _limpa(c)), None))
                    if len(txt) == n_sig + 1 and txt[0] and pos is not None:
                        diag.append((i, txt[0], txt[1:], pos, cel[1:]))
                    continue
                # matriz: cabeçalho com siglas que linkam para os clubes
                alvos = [_alvo(c) for c in cel]
                if sum(1 for a in alvos if a) >= 3 and not any(_SCORE.search(t) for t in txt):
                    siglas = [_alvo(c) or "" for c in cel]
                    desloc = 1 if not alvos[0] else 0   # 1ª célula vazia ou com o título
                    siglas = siglas[desloc:] if desloc else siglas
                    continue
                # par-2 (2011): cabeçalho com as siglas sem link ("|'''12O'''"); a sigla da coluna n é o mandante da linha n
                if (self.siglas_ordem and len(txt) >= 4 and not any(alvos) and not any(_SCORE.search(t) for t in txt)
                        and sum(1 for t in txt[1:] if re.fullmatch(r"[A-Z0-9ÑÁÉÍÓÚ]{2,4}", t)) >= 3):
                    siglas, ordem = [f"@col{n}" for n in range(len(txt) - 1)], []
                    continue
                if siglas and len(txt) >= 3:
                    # CO-006 (1976): "{{nowrap|[[Atlético Nacional]]}}", link sem "|", também vale como mandante
                    mand = _alvo(cel[0]) or txt[0] or (self.mand_link_sem_barra and (ml := re.search(r"\[\[([^\]|]+)\]\]", cel[0]))
                                                       and ml.group(1).strip()) or ""
                    if ordem is not None:
                        ordem.append(mand)
                    for n, t in enumerate(txt[1:]):
                        if n >= len(siglas) or not siglas[n]:
                            continue
                        self._matriz(saida, secao, i, mand, siglas[n], t, cel[n + 1], fase, grupo, chave)
            if diag:   # matriz de siglas: o clube de cada coluna é o da linha com a diagonal nela
                col = {pos: mand for _, mand, _, pos, _ in diag}
                for i, mand, cs, _, crus in diag:
                    for n, t in enumerate(cs):
                        if n in col and col[n] != mand:
                            self._matriz(saida, secao, i, mand, col[n], t, crus[n] if n < len(crus) else t, fase, grupo, chave)
            if ordem is not None:
                for _sec, _tp, j in saida[ini_saida:]:
                    if j.visitante.startswith("@col"):
                        n = int(j.visitante[4:])
                        j.visitante = ordem[n] if len(ordem) == len(siglas or []) else ""

        def partidos_na_linha(i: int, s: str) -> None:
            """par-2 (1998-2008): modelos {{Partido|...}} colados numa linha só, com os campos separados por "|"."""
            k = 0
            while (mk := re.compile(r"\{\{partidos?\|", re.I).search(s, k)):
                k = mk.start()
                nivel, campos, atual, n = 0, [], "", k + 2
                while n < len(s):
                    dois = s[n:n + 2]
                    if dois in ("{{", "[["):
                        nivel += 1
                        atual += dois
                        n += 2
                        continue
                    if dois in ("}}", "]]"):
                        if nivel == 0:
                            break
                        nivel -= 1
                        atual += dois
                        n += 2
                        continue
                    if s[n] == "|" and nivel == 0:
                        campos.append(atual)
                        atual = ""
                    else:
                        atual += s[n]
                    n += 1
                campos.append(atual)
                k = n + 2
                t = {c.split("=", 1)[0].strip().lower(): c.split("=", 1)[1] for c in campos if "=" in c}
                self._molde(saida, t, i, contexto(), chave, _data, None)

        tpl: dict[str, str] | None = None
        clubes_tab: dict = {None: {}}   # (fase, grupo) -> {rótulo: (artigo, província)}; None -> {rótulo: {(artigo, província)}}
        for i, l in enumerate(ls):
            s = l.strip()
            if CONSERTOS and ("nombre_" in s or "andera" in s) and s.startswith(("|", "!")):
                for rot, alvo, prov in rotulo_e_alvo(s):
                    fase_, grupo_, _ = contexto()
                    clubes_tab.setdefault((fase_, grupo_), {})[rot] = (alvo, prov)
                    clubes_tab[None].setdefault(rot, set()).add((alvo, prov))
            if self.partidos_na_linha and tpl is None and re.search(r"\{\{partidos?\|.*\}\}", s, re.I):
                partidos_na_linha(i, s)   # par-2: modelos inteiros na linha
                continue
            if re.match(r"^\{\{Partidos?\b", s, re.I):   # jogo avulso (finais, mata-matas)
                tpl = {"_linha": str(i)}
                continue
            if tpl is not None:
                # col-2: o molde fecha também no fim da última linha de campo ("|resultado penalti = 4:3}}", 2017)
                if self.tpl_fecha_na_linha and not s.startswith("}}") and s.endswith("}}") and s.count("}}") > s.count("{{") and \
                        (mt := re.match(r"^\|\s*([\w ]+?)\s*=\s*(.*)\}\}$", s)):
                    tpl[mt.group(1).lower()] = mt.group(2)
                    s = "}}"
                if s.startswith("}}"):
                    ctx = contexto()
                    if not (self.fora_escopo and ctx[0] == FORA_ESCOPO):
                        self._molde(saida, tpl, int(tpl["_linha"]), ctx, chave, _data, None)
                    # par-2: "}}{{partidos|" (o molde seguinte começa na mesma linha)
                    tpl = {"_linha": str(i)} if self.tpl_encadeado and re.search(r"\{\{partidos?\|?\s*$", s, re.I) else None
                elif mt := re.match(r"^\|\s*([\w ]+?)\s*=\s*(.*)$", s):
                    tpl[mt.group(1).lower()] = mt.group(2)
                elif self.tpl_campo_sem_barra and (mt := re.match(r"^([\w ]+?)\s*=\s*(.*?)\|?\s*$", s)):   # par-2 (2011): "local = [[X]]|"
                    tpl[mt.group(1).lower()] = mt.group(2)
                continue
            if m := re.match(r"^(=+)\s*(.*?)\s*=+\s*(<!--.*)?$", s):
                n = len(m.group(1))
                texto = _limpa(m.group(2))
                tit = st["tit"]
                if self.bol2:
                    if n == 3 and re.search(r"cuadrangular final", tit.get(3, ""), re.I) and self._departamento(texto):
                        texto = f"Fase Preliminar • Cuadrangular Final — {texto}"
                    # 2011/12: "=== Resultados ===" no mesmo nível de 'Tabla de Posiciones Serie "A"': a série continua valendo
                    fica = n if re.search(r"resultado", texto, re.I) and re.search(r"(Serie|Grupo) \"[A-Z]\"", tit.get(n, "")) else n - 1
                    tit = {k: v for k, v in tit.items() if k <= fica}
                else:
                    tit = {k: v for k, v in tit.items() if k < n}
                rx = r"(?:Fecha|Jornada)\s+(\d+)" if self.jornada else r"Fecha\s+(\d+)"
                if mf := re.match(rx, texto, re.I):
                    st["rodada"], st["data"] = int(mf.group(1)), _data(texto)
                elif not re.search(r"resultado|vuelta|partidos", texto, re.I) or n == 2:
                    tit[n] = texto
                    st["rodada"] = st["data"] = None
                st["tit"] = tit
                continue
            # bol-3 (Copa Bolivia 2012): as rodadas da fase final só em negrito ("'''Semifinales'''"), dentro da seção
            if self.negrito_fase_final and (mb := re.match(r"^'''(Semifinal(?:es)?|Tercer (?:lugar|puesto)|Final)'''\s*$", s)):
                n = 9   # um nível abaixo de qualquer título (o próximo título de seção o tira)
                tit = {k: v for k, v in st["tit"].items() if k < n}
                tit[n] = mb.group(1)
                st["tit"] = tit
                st["rodada"] = st["data"] = None
                continue
            nivel_atual = len(pilha) if self.pilha else nivel_tab
            # CO-006 (1989): jogos em texto solto sob o título "==== Fecha 1 (Marzo 5) ====" ("Quindío 1–5 Nacional")
            if (ano in self.anos_texto and not nivel_atual and st["rodada"] is not None
                    and (mj := re.match(r"^([^\d|{!=*'\[][^\d]*?)\s+(\d{1,2})\s*[–-]\s*(\d{1,2})\s+(\D.*?)\s*$", s))):
                fase, grupo, secao = contexto()
                saida.append((secao, "lista", Jogo(linha=i, mandante=mj.group(1).strip(), visitante=mj.group(4).strip(),
                                                   gm=int(mj.group(2)), gv=int(mj.group(3)), rodada=st["rodada"], data=st["data"],
                                                   fase=fase, grupo=grupo, texto=texto_de(i))))
                continue
            if listas and not nivel_atual and (mf := re.match(r"^'''\s*Fecha\s+(\d+)(.*)$", s, re.I)):   # CO-004: rodada fora da tabela
                st["rodada"], st["data"] = int(mf.group(1)), _data(_limpa(mf.group(2)))
                continue
            # CO-020 (col-1): rodada e data em texto solto antes da tabela ("Fecha 01 (abril 19)") ou a data sozinha
            if self.col1_texto and listas and not nivel_atual and s and not s.startswith(("|", "!", "{", "=", "*", "#")):
                limpo = _limpa(s)
                if (mf := re.match(r"^(?:Liga Colombiana \d{4}\s*)?Fecha\s+(\d+)\b\s*(.{0,30})$", limpo, re.I)):
                    st["rodada"], st["data"] = int(mf.group(1)), _data(mf.group(2))
                    continue
                if st["rodada"] is not None and re.fullmatch(r"\d{1,2} de [a-záéíóú]+(?: de \d{4})?", limpo, re.I):
                    st["data"] = _data(limpo)
                    continue
            if self.pilha:
                # pilha de tabelas; cada uma é lida ao fechar, sem as linhas das que estão dentro dela
                if s.startswith("{|"):
                    pilha.append([])
                if pilha:
                    pilha[-1].append((i, l))
                if s.startswith("|}") and pilha:
                    processa_tabela(pilha.pop())
            else:   # col-1 e bol-1: a tabela de fora é lida inteira, com as de dentro
                if s.startswith("{|"):
                    nivel_tab += 1
                    if nivel_tab == 1:
                        linhas_tab = []
                if nivel_tab:
                    linhas_tab.append((i, l))
                if s.startswith("|}") and nivel_tab:
                    nivel_tab -= 1
                    if nivel_tab == 0:
                        processa_tabela(linhas_tab)
        if chave in self.chaveamento:
            saida += [("chaveamento", "lista", j) for j in self._chaveamento(ls, chave)]
        if CONSERTOS:
            self._pelo_link([j for _, _, j in saida], clubes_tab)
            for _, _, j in saida:   # notas da liga para jogos da página (o que a página diz em texto, fora da célula)
                if j.texto in self.notas:
                    j.nota = (j.nota + "; " if j.nota else "") + self.notas[j.texto]
        for _, _, j in saida:   # D-228: o jogo com o intervalo da página (o importador da liga tira a data na saída)
            if isinstance(j.data, _Entre):
                j.data, j.data_intervalo, j.data_entre = str(j.data), True, (j.data.ini, j.data.fim)
        # seção com lista e matriz: fica a lista
        com_lista = {sec for sec, tp, _ in saida if tp == "lista"}
        # CO-005 (1964): quando a página tem pelo menos tantos jogos em lista quanto em matriz, a matriz repete a lista e
        # sai (col-1: só em 1964, RC4-002; bol-1: nunca)
        regra = self.lista_tira_matriz == "sempre" or (self.lista_tira_matriz == "1964" and ano == 1964)
        if regra and sum(1 for _, tp, _ in saida if tp == "lista") >= sum(1 for _, tp, _ in saida if tp == "matriz") > 0:
            return [j for _, tp, j in saida if tp == "lista"]
        return [j for sec, tp, j in saida if tp == "lista" or sec not in com_lista]

    def _matriz(self, saida: list, secao: str, i: int, mand: str, vis: str, t: str, cru: str, fase: str, grupo: str,
                chave: str) -> None:
        """Jogos de uma célula da matriz (célula com dois jogos, "2:1 / 0:0", vira dois)."""
        alvo = texto_placar(cru) if CONSERTOS else t
        for ms in _SCORE.finditer(alvo):
            j = Jogo(linha=i, mandante=mand, visitante=vis, gm=int(ms.group(1)), gv=int(ms.group(2)), fase=fase, grupo=grupo,
                     texto=f"wiki-es_{chave.replace(' ', '_')}:{i}")
            if CONSERTOS and _MESA.search(cru):
                j.especial, j.gm_of, j.gv_of = "awd", j.gm, j.gv
                j.nota = "decidido fora de campo (W.O. ou mesa, nota da Wikipédia)"
            saida.append((secao, "matriz", j))

    def _molde(self, saida: list, t: dict, k: int, ctx: tuple, chave: str, _data, _unused) -> None:
        """Jogo do molde {{Partido}} / {{Partidos}}."""
        fase, grupo, secao = ctx
        _limpa = self._limpa
        res_cru = t.get("resultado", "")
        p = ler_placar(res_cru, _limpa(res_cru), molde=True)
        if not (p and t.get("local") and (t.get("visita") or t.get("visitante"))):
            if CONSERTOS and t.get("local") and parece_placar(texto_placar(res_cru)):
                self._nao_lida(chave, k, res_cru, "molde {{Partido}} com resultado ilegível")
            return
        pen = re.search(r"(\d{1,2})\s*[-–:]\s*(\d{1,2})", t.get("resultado penalti", "") or t.get("penales", ""))
        j = Jogo(linha=k, mandante=_limpa(t["local"]), visitante=_limpa(t.get("visita") or t["visitante"]),
                 gm=p["gm"], gv=p["gv"], fase=fase, grupo=grupo, data=_data(t.get("fecha", "")),
                 pen_m=int(pen.group(1)) if pen else None, pen_v=int(pen.group(2)) if pen else None,
                 local=_limpa(t.get("estadio", "")) or None, texto=f"wiki-es_{chave.replace(' ', '_')}:{k}")
        if CONSERTOS:
            if p.get("placar_90"):
                j.prorrogacao, j.placar_90 = True, p["placar_90"]
            if j.pen_m is None and p.get("pen_m") is not None:
                j.pen_m, j.pen_v = p["pen_m"], p["pen_v"]
            if "oficial" in p:
                j.gm_of, j.gv_of = p["oficial"]
                j.especial, j.nota = "awd", (f"o tribunal deu {j.gm_of}-{j.gv_of} (nota da Wikipédia)" if p.get("so_tribunal") else
                                             f"placar em campo {j.gm}-{j.gv}; o tribunal deu {j.gm_of}-{j.gv_of}")
            elif p.get("awd") or _MESA.search(t.get("suceso", "") + " " + t.get("notas", "")) and \
                    re.search(r"w\.?\s?o\b|walkover|reglamento|no se present|escritorio|mesa", t.get("suceso", "") + t.get("notas", ""), re.I):
                j.especial, j.gm_of, j.gv_of = "awd", j.gm, j.gv
                j.nota = "decidido fora de campo (W.O. ou mesa, nota da Wikipédia)"
            if p.get("nota"):
                j.nota = (j.nota + "; " if j.nota else "") + p["nota"]
            # o par entre parênteses do molde com os pênaltis no campo próprio é o placar do 1º tempo
            if p.get("nao_lido") and not (pen and p["nao_lido"].startswith("par entre")):
                self._nao_lida(chave, k, res_cru, p["nao_lido"])
        self._identidade(j, t["local"], t.get("visita") or t["visitante"])
        saida.append((secao, "lista", j))


# ------------------------------------------------------------------------------------------------ chi-1 e uru-1
# O leitor das ligas mais antigas (chi-1 e uru-1, a mesma cópia nas duas; a chi-1 não o usa): lê as tabelas da seção
# "Fixture" (uma por rodada, "Fecha N", ou uma só com data e cancha) e, em 1916, a "Tabla de resultados" (tabela cruzada).
# Seções que entram: o campeonato, "Grupo A – Ronda de Campeonato" (fase final), "Grupo B – Ronda de Descenso" (grupo do
# rebaixamento), o desempate do título e o da permanência; o repechaje, a liguilla e as rondas de ascenso ficam de fora.
# As páginas destas ligas não têm os defeitos do item 5 (placar no link, {{Enlace roto}}, {{small}}): o leitor fica como era.

def _fase_fixture(titulos: list[str]) -> str | None:
    """Fase pela pilha de títulos de seção; None = fica de fora."""
    t = " / ".join(titulos).lower()
    if re.search(r"repechaje|liguilla|ascenso|clasificación a torneos|equipos clasificados", t):
        return None
    if "ronda de campeonato" in t or "fase de campeonato" in t:
        return "Fase final"
    if "ronda de descenso" in t:
        return "Grupo do rebaixamento"
    if "permanencia" in t:
        return "Desempate do rebaixamento"
    if "desempate" in t or re.search(r"(^|/ )final$", t):
        return "Desempate do título"
    return ""


def _limpa_fixture(c: str) -> str:
    c = re.sub(r"\[\[(?:Archivo|File|Imagen):[^\]]*\]\]|<ref[^>]*/>|<ref[^>]*>.*?(?:</ref>|$)", " ", c)
    c = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", c)         # [[alvo|texto]] -> texto
    c = re.sub(r"\{\{[^{}]*\}\}|<[^>]+>", "", c)
    if "|" in c:                                                     # atributos da célula: "bgcolor=#D0E7FF|'''Danubio"
        c = c.split("|")[-1]
    return re.sub(r"\s+", " ", c.replace("'''", "").replace("''", "")).strip()


def _data_fixture(txt: str, ano: int) -> str | None:
    if m := re.match(r"(\d{1,2})/(\d{1,2})/(\d{4})", txt):
        return f"{m.group(3)}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
    if (m := re.match(r"(\d{1,2}) de (\w+)", txt)) and m.group(2).lower() in MESES:
        return f"{ano}-{MESES[m.group(2).lower()]:02d}-{int(m.group(1)):02d}"
    return None


def _placar_fixture(txt: str) -> tuple[int | None, int | None, str] | None:
    t = txt.replace("–", "-").replace(":", "-")
    if m := re.match(r"^(\d{1,2})\s*-\s*(\d{1,2})", t):
        return int(m.group(1)), int(m.group(2)), ""
    if re.search(r"\bw\.?/?o\b", t, re.I):
        return None, None, "wo"
    return None


def jogos_fixture(pasta: Path, ano: int) -> list[Jogo]:
    """Leitor da chi-1 e da uru-1 (a mesma cópia nas duas): seção \"Fixture\" e tabela cruzada de 1916."""
    ls = (pasta / f"es_{ano}.txt").read_text(encoding="utf-8").splitlines()
    saida: list[Jogo] = []
    titulos: list[str] = []
    em_fixture = em_cruzada = False
    nivel_fix = 0
    rodada = None
    cab: list[str] = []
    celulas: list[tuple[int, str, str]] = []
    colunas: list[str] = []          # tabela cruzada: times das colunas (ordem das linhas)
    linhas_cruz: list[tuple[int, str, list[str]]] = []

    def fecha_linha():
        if not em_fixture or not celulas or not cab or fase is None:
            return
        d = {cab[k]: v for k, (_, v, _) in enumerate(celulas) if k < len(cab)}
        loc, vis, res = d.get("local"), d.get("visitante"), d.get("resultado")
        p = _placar_fixture(res or "")
        if not loc or not vis or p is None:
            return
        gm, gv, esp = p
        nota = d.get("notas", "")
        if esp == "wo":   # o vencedor do W.O. vem em destaque (bgcolor)
            k_m, k_v = cab.index("local"), cab.index("visitante")
            esp = "wo_v" if "D0E7FF" in celulas[k_v][2] and "D0E7FF" not in celulas[k_m][2] else "wo_m"
        saida.append(Jogo(linha=celulas[0][0], mandante=loc, visitante=vis, gm=gm, gv=gv, rodada=rodada,
                          data=_data_fixture(d.get("fecha", ""), ano), fase=fase, especial=esp, nota=nota,
                          local=d.get("cancha") or d.get("estadio") or None, texto=f"wiki-es_{ano}:{celulas[0][0]}"))

    fase: str | None = ""
    tpl: dict[str, str] | None = None
    for i, l in enumerate(ls):
        s = l.strip()
        if m := re.match(r"^(=+)\s*(.*?)\s*=+\s*$", s):
            nivel, tit = len(m.group(1)), m.group(2)
            if em_fixture and nivel > nivel_fix:   # "Primera vuelta" dentro do Fixture
                continue
            if tit.lower() == "fixture":           # o Fixture é filho da seção irmã de cima ("Grupo A"), salvo se ela
                em_fixture, nivel_fix = True, nivel   # fica de fora ("Equipos clasificados")
                titulos = titulos[:max(0, nivel - 1)]
                if titulos and _fase_fixture(titulos) is None:
                    titulos = titulos[:max(0, nivel - 2)]
            else:
                titulos = titulos[:max(0, nivel - 2)] + [tit]
                em_fixture = False
            em_cruzada = ano == 1916 and tit.lower() == "tabla de resultados"
            fase = _fase_fixture(titulos)
            continue
        # jogo avulso ({{Partidos ...}}), nos desempates
        if s.startswith("{{Partidos"):
            tpl = {"_linha": str(i)}
            continue
        if tpl is not None:
            if s.startswith("}}"):
                p = _placar_fixture(_limpa_fixture(tpl.get("resultado", "")))
                if fase is not None and p and tpl.get("local") and tpl.get("visita"):
                    k = int(tpl["_linha"])
                    saida.append(Jogo(linha=k, mandante=_limpa_fixture(tpl["local"]), visitante=_limpa_fixture(tpl["visita"]), gm=p[0], gv=p[1],
                                      data=_data_fixture(tpl.get("fecha", ""), ano), fase=fase or "Desempate do título",
                                      local=_limpa_fixture(tpl.get("estadio", "")) or None, texto=f"wiki-es_{ano}:{k}"))
                tpl = None
            elif mt := re.match(r"^\|\s*(\w+)\s*=\s*(.*)$", s):
                tpl[mt.group(1)] = mt.group(2)
            continue
        if em_cruzada:
            if s.startswith("|'''") or (s.startswith("|[[Archivo") and not linhas_cruz and "align=left" not in s):
                colunas.append(_limpa_fixture(s))
            elif "align=left" in s:
                linhas_cruz.append((i, _limpa_fixture(s), []))
            elif s.startswith("!") and linhas_cruz:
                linhas_cruz[-1][2].append(s[1:].strip())
            continue
        if not em_fixture:
            continue
        if s.startswith("!") and "colspan" in s:
            rm = re.search(r"Fecha\s+(\d+)", s)
            rodada = int(rm.group(1)) if rm else None
            cab = []
        elif s.startswith("!"):
            cab.append(_limpa_fixture(s[1:]).lower())
        elif s.startswith("|-") or s.startswith("|}"):
            fecha_linha()
            celulas = []
        elif s.startswith("|"):
            for c in s[1:].split("||"):
                celulas.append((i, _limpa_fixture(c), c))
    if em_cruzada or linhas_cruz:
        for k, (i, mand, res) in enumerate(linhas_cruz):
            for c, r in enumerate(res):
                p = _placar_fixture(r)
                if c == k or p is None:
                    continue
                saida.append(Jogo(linha=i, mandante=mand, visitante=linhas_cruz[c][1], gm=p[0], gv=p[1], fase="",
                                  texto=f"wiki-es_{ano}:{i}"))
    return saida


def resumo(js: list[Jogo]) -> str:
    return f"{len(js)} jogos {dict(Counter((j.fase, j.grupo) for j in js))}"
