"""Monta o pacote do campeonato letão (lva-1), 1922 a 2026, e o relatório docs/coleta/lva-1.md.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): ver coleta/lva-1/edicoes.py. Quatro partes:
  1922-1939/40   antes da guerra: as tabelas finais (a da Wikipédia, cópia da RSSSF lethist.html) e, nas temporadas em
                 que a matriz do kazhe.lv fecha com elas (1924 a 1926, 1928, 1934, 1936 e 1939/40), os jogos da liga, sem
                 datas (montar_antigas, no fim deste arquivo; kazhe.py); de 1923 a 1925, o jogo final entre o campeão de
                 Riga e o da província, e em 1926 a tabela do torneio final; em 1932, o jogo extra pelo título;
  1991           as matrizes das duas fases na RSSSF (let91.html), sem datas (montar_1991, no fim deste arquivo);
  1992-2004      a matriz de resultados da Wikipédia (en), sem datas, com a rodada e a data da RSSSF (de 1996 a 2004);
  2005-2026      o calendário do ogol (data, hora e rodada), conferido com a matriz da Wikipédia; 2008 pela matriz (o
                 ogol só tem a 1ª fase), com as datas do ogol e da RSSSF.
As trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1).
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (lethist.html até 1996 e a página de cada temporada),
casadas pelo nome e pelos números. Campeões: RSSSF (letchamp.html); artilheiros: RSSSF (lettops.html). Autores dos gols:
RSSSF, nas rodadas da página da temporada (1997, 1999 a 2006, o começo de 2007, 2022 e 2026; rsssf_autores.py, nesta
pasta). Sem a ESPN e sem o football-data (não têm a liga letã).

Pontos: 2-1-0 até 1994; 3-1-0 desde 1995.

Uso: python coleta/lva-1/importar.py
"""
from __future__ import annotations

import csv
import html
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(0, str(AQUI))
sys.path.append(str(AQUI.parent / "gre-1"))   # fichas e seções da Wikipédia, no fim da busca
import clubes_lva as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import epocas as epocas_comum  # noqa: E402  (D-03: nomes de época, parecer de 26/12/2026)
import wiki_gre  # noqa: E402
import rsssf_autores  # noqa: E402  (o leitor dos autores dos gols da RSSSF, nesta pasta; o ltu-1 também o usa)
import kazhe  # noqa: E402  (as matrizes do kazhe.lv, antes da guerra; ajustes de 25/12/2026)
from edicoes import (ANTIGAS, DADOS, GRUPOS, INTERROMPIDA, OGOL_DESDE, OUTONO, RAIZ, TEMPORADAS,  # noqa: E402
                     VIRSLIGA_ANTIGA, ano_fim, ano_inicio, nome_oficial, rsssf_nome, rsssf_url, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "lva-1.md"
SLUG = "lva-1"
LOCAL = fuso.fuso(SLUG)   # fuso dos jogos (coleta/comum-europa/fuso.py; PE-T1)
MEIA_NOITE_EUROPA = (ZoneInfo("Europe/Paris"), ZoneInfo("Europe/Lisbon"), LOCAL,   # (hora_ogol)
                     ZoneInfo(fuso.FUSO_FONTE["ogol"]))
MEIA_NOITE_OGOL: dict[str, list[str]] = defaultdict(list)   # jogos com a hora que o ogol põe quando não a tem
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
PROXIMA = "2027"   # a temporada depois da última do escopo (o ogol ainda não tem: os rebaixados de 2026 pela marca)
# dois grupos, a final e a disputa do 3º lugar (jogo único)
FINAL_GRUPOS: set = set()
# os grupos finais começam com a metade dos pontos da fase regular
METADE: set = set()
# o play-off pela vaga na Liga Europa depois da liga: fora do campeonato
PLAYOFF_EUROPA: set = set()
# jogo do ogol numa fase à parte: (temporada, código da fase) -> fase
DESEMPATE_OGOL: dict[tuple, str] = {}
# o ogol só tem os jogos desde 2005 (as edições de 1992 a 2004 vêm vazias): antes, a matriz da Wikipédia, sem datas

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo A": 1, "Grupo B": 2, "Grupo do título": 4,
               "Grupo intermediário": 5, "Grupo de rebaixamento": 6, "Desempate": 7, "Semifinal": 8,
               "Disputa do 3º lugar": 9, "Final": 10, "Torneio final": 10, "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
_R12 = "o ogol dá à 12ª rodada de 2013 a data da 10ª (16/06/2013), em que os clubes já jogavam; a RSSSF dá {}"
CORRIGE_OGOL: dict[str, tuple] = {
    "741344": ("2009-04-04", 3, 0, "o ogol dá Skonto 3-0 Daugava Rīga (2003) em 27/05/2009, o dia do jogo de volta (0-3, "
                                   "12ª rodada); a RSSSF dá o 3-0 na 3ª rodada, em 04/04/2009"),
    "2810157": ("2013-06-26", 0, 2, _R12.format("26/06/2013")), "2810158": ("2013-06-26", 0, 2, _R12.format("26/06/2013")),
    "2810159": ("2013-06-26", 2, 2, _R12.format("26/06/2013")), "2810160": ("2013-06-26", 0, 0, _R12.format("26/06/2013")),
    "2810161": ("2013-06-27", 0, 3, _R12.format("27/06/2013")),
    "8543552": ("2022-04-18", 1, 4, "o ogol dá Tukums 2000 0-3 Liepāja (7ª rodada); a RSSSF dá 1-4, como a matriz da "
                                    "Wikipédia, e as duas tabelas fecham com ele"),
    "8543645": ("2022-08-05", 2, 1, "o ogol dá Tukums 2000 1-2 Liepāja (25ª rodada); a RSSSF dá 2-1, como a matriz da "
                                    "Wikipédia, e as duas tabelas fecham com ele"),
}
# jogo que o ogol dá como adiado ("ADI"), sem placar, mas que foi jogado no dia: id -> (gols, gols, motivo)
PLACAR_ADI_OGOL: dict[str, tuple[int, int, str]] = {}
# mando e placar do ogol trocados, sem a matriz da Wikipédia na temporada: id -> (mandante, visitante, gols, gols, motivo)
_MANDO = "o ogol inverte o mando; a RSSSF ({}) e a matriz da Wikipédia dão {}"
CORRIGE_MANDO: dict[str, tuple] = {
    "741330": ("Dinaburg", "Olimps", 2, 1, _MANDO.format("let09.html, 25/05/2009", "Dinaburg 2-1 Olimps/RFS")),
    "741366": ("Olimps", "Dinaburg", 1, 1, _MANDO.format("let09.html, 22/06/2009", "Olimps/RFS 1-1 Dinaburg")),
    "741405": ("Olimps", "Skonto", 0, 2, _MANDO.format("let09.html, 13/09/2009", "Olimps/RFS 0-2 Skonto")),
    "2810148": ("Liepājas Metalurgs", "Metta", 0, 0, _MANDO.format("let2013.html, 10ª rodada", "Metalurgs 0-0 Metta/LU")),
    "2810194": ("Metta", "Liepājas Metalurgs", 0, 3, _MANDO.format("let2013.html, 19ª rodada", "Metta/LU 0-3 Metalurgs")),
}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {}
# jogo do ogol cujo placar a matriz da Wikipédia muda, mas que a RSSSF confirma (fica o do ogol): id -> motivo
PLACAR_OGOL_CERTO: dict[str, str] = {
    "3878423": ("placar do ogol, igual ao da RSSSF (Jūrmala 0-7 Ventspils, 28ª rodada); a matriz da Wikipédia dá 0-6, o "
                "placar do outro Jūrmala x Ventspils (10ª rodada), e a tabela dela dá 73 gols ao Ventspils (a RSSSF, 75)"),
    "3878434": ("placar do ogol, igual ao da RSSSF (Spartaks 1-0 Skonto, 30ª rodada); a matriz da Wikipédia dá 0-2, o "
                "placar do outro Spartaks x Skonto (12ª rodada)"),
}
# avisos da leitura do ogol (jogos corrigidos ou deixados de fora), para o relatório: temporada -> [texto]
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
# jogos que o ogol tem sem placar ("ANU" anulado, "ADI" adiado), fora do calendário: temporada -> [jogo]
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
# clube trocado pelo ogol numa temporada: (temporada, código do ogol) -> (chave certa, motivo)
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {}
# clube trocado num jogo do ogol: id -> (lado, chave certa, motivo)
CLUBE_OGOL_JOGO: dict[str, tuple[str, str, str]] = {}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {
    "741344": (3, "o ogol dá a 12ª; a RSSSF dá Skonto 3-0 Daugava Rīga (2003) na 3ª rodada (04/04/2009)"),
    "741310": (12, "o ogol dá a 3ª; a RSSSF dá Daugava Rīga (2003) 0-3 Skonto na 12ª rodada (27/05/2009)"),
}
COMPLETA_FD: set = set()
TRIANGULAR: set = set()
# clube excluído no meio da temporada: os jogos que fez valem para os adversários; ele fica sem números na tabela
EXCLUI_CLUBE: dict[str, tuple] = {}
# jogos que o ogol não traz: temporada -> [(data, mandante, visitante, gols, gols, fase, observação, fonte)]
EXTRAS_OGOL: dict[str, list[tuple]] = {}
# códigos de fase do ogol fora da fase regular e dos grupos: os jogos de desempate e as barragens com a 2ª divisão
FASES_OGOL = {"1R", "2R", "1E", "QF", "SF", "F"}
FASE_PLAYOFF: dict[str, str] = {}
PLAYOFF: set = set()
ARTILHEIROS_NOME: dict[str, str] = {}
# nome da lista de campeões da RSSSF que o cadastro não reconhece sozinho -> chave
CAMPEAO_RSSSF: dict[str, str] = {"Daugava (Daugavpils)": "Daugava Daugavpils",
                                 "JPFS/FK Spartaks (Jūrmala)": "Spartaks Jūrmala"}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {
    ("2009", "Dinaburg", "Olimps", "2009-11-01"): (0, 3, "W.O. depois da exclusão do Dinaburg (RSSSF, let09.html: "
                                                         "\"awarded 3-0, Dinaburg excluded\", com o Olimps/RFS como "
                                                         "mandante; o mando fica o do ogol e da matriz da Wikipédia)"),
    ("2026", "Riga FC", "RFS", "2026-11-08"): (0, 3, "o Riga FC não entrou em campo e perdeu por W.O. de 0-3 (RSSSF, "
                                                     "let2026.html: \"Rīga FC have been handed a 0–3 forfeit defeat for "
                                                     "refusing to take the pitch\"; e começa 2027 com -3 pontos); o ogol "
                                                     "dá \"ANU\" e a matriz e a tabela da Wikipédia ainda não têm o jogo"),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1994", "VEF Rīga"): ("o DAG Rīga (o VEF) fundiu-se em 1995 com o FK Liepāja (o Liepājas Metalurgs), formando o DAG "
                           "Liepāja (Wikipédia, artigo do FK Liepājas Metalurgs: \"In 1995 FK Liepāja was merged with FC Dag "
                           "Rīga to form DAG Liepāja\")"),
    ("1994", "Interskonto"): ("8º de 12, fora da zona de queda (a RSSSF, let94.html, risca a linha depois do 10º); não está "
                              "em 1995 e as fontes não dizem por quê (o time B do Skonto em 1995 é o Skonto/Metāls; "
                              "suposição: foi a mesma vaga)"),
    ("1997", "RAF Jelgava"): ("o Universitāte (RAF Jelgava) recusou-se a jogar a Virslīga de 1998 por problemas financeiros "
                              "(RSSSF, let98.html: \"Universitate refused to play in Virsliga due to financial problems\")"),
    ("1998", "Torpedo Rīga"): ("o LU/Daugava (Torpedo Rīga) foi dissolvido, e o FK Rīga, novo, ficou com a vaga (RSSSF, "
                               "let99.html: \"LU/Daugava were dissolved; their place is taken by newly founded FK Riga\")"),
    ("2002", "Policijas FK"): ("o PFK/Daugava desistiu de 2003 por dificuldades financeiras, e o Auda, que tinha caído, "
                               "ficou com a vaga (RSSSF, let03.html: \"kept their place due to the withdrawal of PFK/Daugava "
                               "Rîga due to financial difficulties\")"),
    ("2003", "Valmiera"): ("o Gauja (Valmiera) desistiu de 2004 por problemas financeiros, e a vaga foi ao Ditton (RSSSF, "
                           "let04.html: \"Gauja Valmiera withdrew due to financial troubles, their place was given to "
                           "Ditton\")"),
    ("2014", "Daugava Daugavpils"): ("excluído antes de 2015 (RSSSF, let2015.html: \"FC Daugava Daugavpils and FK Daugava "
                                     "Rīga were excluded before the season\")"),
    ("2014", "Daugava Rīga (2003)"): ("excluído antes de 2015 (RSSSF, let2015.html: \"FC Daugava Daugavpils and FK Daugava "
                                      "Rīga were excluded before the season\")"),
    ("2022", "Spartaks Jūrmala"): "sem licença para 2023 (RSSSF, let2022.html: \"Denied License\")",
    ("2008", "Daugava Daugavpils"): ("fundiu-se com o Dinaburg para 2009 (RSSSF, let09.html: \"FC Dinaburg (Daugavpils) and "
                                     "FC Daugava (Daugavpils) merged into FC Dinaburg\"); voltou à liga em 2010, com o fim da "
                                     "fusão (let2010.html)"),
    ("2008", "FK Rīga"): "desistiu antes de 2009 (RSSSF, let09.html: \"FK Rīga and FK Vindava (Ventspils) apparently withdrew\")",
    ("2008", "Vindava"): "desistiu antes de 2009 (RSSSF, let09.html: \"FK Rīga and FK Vindava (Ventspils) apparently withdrew\")",
    ("2009", "Dinaburg"): ("excluído em 7/10/2009 por apostas nos próprios jogos, com os jogos que faltavam dados por W.O. "
                           "de 0-3 (RSSSF, let09.html: \"excluded and relegated on Oct 7 due to betting on own matches; "
                           "remaining matches awarded 0-3 losses\"; Wikipédia); a exclusão não é queda em campo (D-18)"),
    ("2010", "Blāzma"): "desistiu antes de 2011 (RSSSF, let2011.html: \"SK Blāzma Rēzekne withdrew before the start of the season\")",
    ("2013", "Liepājas Metalurgs"): ("dissolvido depois de 2013, com a falência do patrocinador, e substituído pelo FK "
                                     "Liepāja (RSSSF, let2014.html: \"SK Liepājas Metalurgs were replaced by FK Liepāja\"; "
                                     "Wikipédia, artigo do clube)"),
    ("2015", "Skonto"): "sem licença para 2016 (RSSSF, let2016.html: \"Skonto FC (Rīga) were denied a license for the 2016 Virslīga\")",
    ("2020", "Jelgava"): "sem licença para 2021 (RSSSF, let2021.html: \"FK Jelgava were denied a license\")",
    ("2021", "Noah Jurmala"): ("desistiu depois de 14 jogos, com os outros dados por W.O. de 0-3 (RSSSF, let2021.html: \"they "
                               "withdrew after playing 14 matches and had all others awarded 0-3 losses against them\"); a "
                               "desistência não é queda em campo (D-18)"),
    ("2024", "Valmiera"): ("9 pontos a menos por quebra das regras de licença e sem licença para 2025: rebaixado à força para "
                           "a 3ª divisão, o que salvou o FS Jelgava (RSSSF, let2024.html: \"denied a license of the 2025 "
                           "season and forcibly relegated to the third level; because of that, FS Jelgava were reprieved "
                           "from relegation\"); o rebaixamento à força não é queda em campo (D-18)"),
    # (item 1 do parecer de 26/12/2026, D-18: dissolvido, sem licença ou desistente fora da zona não é queda)
    ("1994", "Pārdaugava"): ("6º de 12, fora da zona de queda (a RSSSF, let94.html, risca a linha depois do 10º; a "
                             "Wikipédia, 1994 Latvian Higher League, dá como rebaixados só o FK Liepāja e o Ķīmiķis): "
                             "dissolvido depois da temporada (Wikipédia: \"Dissolved after the season\")"),
    ("1994", "Gemma"): ("10º de 12, fora da zona de queda (a RSSSF, let94.html, risca a linha depois do 10º; a Wikipédia, "
                        "1994 Latvian Higher League, dá como rebaixados só o FK Liepāja e o Ķīmiķis): dissolvido depois da "
                        "temporada (Wikipédia: \"Dissolved after the season\")"),
    ("1996", "Starts"): ("6º, no grupo do título (a zona de queda era o grupo B: o 9º na barragem e o 10º rebaixado): não "
                         "cumpriu as exigências da federação para a Virslīga e jogou a Pirmā līga de 1997 (RSSSF, let97.html: "
                         "\"like Starts, Jurnieks could not fulfill all requirements that the LFF imposes on Virsliga clubs, "
                         "and therefore both will play in the Pirma liga in 1997\")"),
    ("1997", "Lokomotīve Daugavpils"): ("8º de 9, fora da zona de queda (a RSSSF, let97.html, risca a linha depois do 8º): "
                                        "desistiu da Virslīga de 1998 e o FK Rēzekne ficou na liga (RSSSF, let97.html: "
                                        "\"after the season, Universitate and Lokomotive withdrew from the Virsliga 1998, "
                                        "and FK Rezekne retained its first division status\"; let98.html: \"Lokomotive do "
                                        "not exist anymore due to financial problems\")"),
}
# na zona de queda e na temporada seguinte (D-18 d; parecer de 26/12/2026): a nota "rebaixado em campo, readmitido"
READMITIDOS: dict[tuple, str] = {
    ("1997", "Blāzma"): ("o Universitāte e o Lokomotīve desistiram de 1998 (RSSSF, let97.html: \"FK Rezekne retained its "
                         "first division status\")"),
    ("2024", "FS Jelgava"): ("o Valmiera ficou sem licença para 2025 (RSSSF, let2024.html: \"because of that, FS Jelgava were "
                             "reprieved from relegation\")"),
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
# temporadas em que "rebaixado" é a marca da Wikipédia
REBAIXADOS_PELA_MARCA: set = set()
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
ARTILHEIRO_CERTO: dict[str, list[tuple[str, str, int]]] = {}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1992": ["a matriz da Wikipédia fecha com a tabela dela; a da RSSSF (só a tabela) dá 3 gols a menos ao Skonto e ao "
             "Metalurgs e 3 a menos sofridos ao Dinaburg e ao Dilar (Augšdaugavas NSS): sem 3ª fonte jogo a jogo, ficam os "
             "jogos da matriz"],
    "1939/40": ["a RSSSF dá ao Riga Vanderer (Rīgas Vilki) 5-2-6 em 14 jogos (soma 13); a Wikipédia dá 5-2-7, que fecha "
                "com os 14 jogos e os 12 pontos: fica a Wikipédia"],
    "1994": ["a Wikipédia marca o FK Liepāja (Liepājas Metalurgs) como rebaixado (11º), mas ele se fundiu com o DAG Rīga "
             "(VEF) e o DAG Liepāja (o mesmo clube, pela Wikipédia) jogou 1995: pela regra (rebaixado é quem não está na "
             "seguinte), não caiu"],
    "1993": ["a matriz da Wikipédia dá ao Skonto 61-6 gols e ao Olimpija Rīga 33-18; as duas tabelas (a da Wikipédia é cópia "
             "da RSSSF) dão 63-7 e 31-17. Nenhum placar entre os dois fecha as duas linhas ao mesmo tempo (os outros clubes "
             "fecham): sem 3ª fonte, os jogos ficam os da matriz e a classificação fica com os números publicados"],
    "2008": ["o grupo de rebaixamento começou em 17/08/2008, o dia da última rodada da 1ª fase (a RSSSF: \"Round 1 [Aug "
             "17]\"), uma semana antes do grupo do título"],
    "2012": ["o ogol dá dois jogos do Liepājas Metalurgs em 29/07/2012 (o 1-0 sobre o Daugava Rīga, da 17ª rodada, e o 3-2 "
             "sobre o Jūrmala, da 20ª); a RSSSF de 2012 só tem a matriz, sem datas: um dos dois está com a data errada, "
             "mas não há fonte para saber qual (ficam as do ogol)"],
    "2009": ["o Dinaburg, excluído em 7/10/2009, fica em 9º (último) na tabela oficial, com os pontos dos jogos que fez e "
             "as derrotas por W.O. depois da exclusão; por isso nenhum critério reproduz a ordem só pelos números"],
}
# temporada interrompida (INTERROMPIDA, em edicoes.py): o que houve, para o formato da edição
INTERROMPIDA_TEXTO: dict[str, str] = {}
# temporada interrompida com o campeão declarado (o 1º da tabela): temporada -> o que diz a fonte
CAMPEAO_DECLARADO: dict[str, str] = {}
# derrota para os dois: temporada -> [(mandante, visitante, fase, motivo)]
DERROTA_DOIS: dict[str, list[tuple]] = {}
# jogo da matriz (antes do ogol) que valeu derrota para os dois: (temporada, mandante, visitante) -> motivo e fonte
MATRIZ_DOIS: dict[tuple, str] = {}
IGNORA_OGOL: dict[str, str] = {}
# resultado de mesa em que as tabelas contam os gols de campo: (temporada, mandante, visitante, data) -> (vencedor, gols
# de campo, gols de campo, motivo)
MESA: dict[tuple, tuple] = {}
EXCLUIDO: dict[str, tuple[str, str]] = {}

# nome da época (D-03): vai no nomes_fonte como "epoca:" e o painel o mostra nas telas de edição. O nome com que o clube
# aparece nas tabelas da Wikipédia das temporadas, quando é outro que o de hoje
EPOCAS: dict[str, list[tuple[str, str, str]]] = {}
# (preenchido por epocas_d03, a função comum; aqui os nomes conferidos à mão que são só outra forma do nome de hoje)
EPOCAS_IGNORAR: dict[str, set] = {
    "BFC Daugavpils": {"Daugavpils"}, "Tukums 2000": {"Tukums"},   # (a forma curta)
    "RFK Riga": {"Rīgas FK"}, "RFS": {"Rīgas FS"}, "Universitātes Sports": {"US"},   # (a sigla por extenso, ou o contrário)
}

COMPETICAO = {
    "slug": "lva-1", "nome": "Campeonato Letão", "nome_curto": "Letão", "tipo": "liga", "nivel": 1,
    "pais": "LVA", "pais_nome": "Letônia", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Letão", "menu_painel": "Letônia · 1ª divisão",
    "do_painel": "do Campeonato Letão", "o_painel": "o Campeonato Letão",
    "observacao": "Os títulos da Letônia independente: o campeonato letão de 1922 a 1926, a Virslīga de 1927 a 1939/40 "
                  "e o campeonato desde 1991 (Virslīga desde 1992). Fora a guerra e a liga da RSS da Letônia (1942-1990).",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
# as temporadas pela liga (matriz da Wikipédia ou ogol); antes da guerra e 1991 têm montagem própria
LIGA = [t for t in TEMPORADAS if ano_inicio(t) >= 1992]


SEM_PONTO_0A0: set = set()


def pontos(t: str) -> tuple:
    if t in SEM_PONTO_0A0:
        return (2, 1, 0, 30)
    return TRES if ano_inicio(t) >= 1995 else DOIS   # 3 pontos por vitória desde 1995 (winpoints=2 até 1994)


def minuto(s: str | None) -> tuple[int | None, int | None]:
    m = re.match(r"^(\d+)'?(?:\+(\d+)'?)?", s or "")
    return (int(m.group(1)), int(m.group(2)) if m.group(2) else None) if m else (None, None)


def _normal(s: str) -> str:
    s = s.replace("ø", "o").replace("Ø", "O").replace("æ", "ae").replace("å", "a").replace("Å", "A")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


# ------------------------------------------------------------------ fontes
def texto_wiki(t: str) -> str:
    return "\n".join(x.read_text(encoding="utf-8") for x in sorted((DADOS / "wikipedia").glob(f"{wiki_titulo(t)}*.wiki")))


def url_wiki(t: str) -> str:
    return f"https://en.wikipedia.org/wiki/{wiki_titulo(t).replace(' ', '_')}"


def ler_wiki(t: str) -> dict:
    """Tabelas (clube pelo link) e matrizes (blocos) e o texto; {{nowrap|...}} desembrulhado (2016/17)."""
    txt = re.sub(r"\{\{\s*nowrap\s*\|(.*?)\}\}", r"\1", texto_wiki(t), flags=re.I)
    cod, vis = {}, {}
    for c, alvo, nome in re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", txt):
        cod.setdefault(c, alvo.strip())
        vis.setdefault((nome or alvo).strip(), alvo.strip())

    def ident(alvo: str | None, nome: str) -> str:
        if (t, (nome or "").strip()) in NOME_TEMPORADA:   # o time B ou o clube com o link de outro (1994-1996)
            return NOME_TEMPORADA[(t, nome.strip())][0]
        c = clubes.link(alvo, nome, t) if alvo else None
        c = LINK_TEMPORADA.get((t, c), c)
        c = c or clubes.link(vis.get((nome or "").strip()), nome, t)
        if c is None:   # clube da 2ª divisão sem link, nas tabelas dela no mesmo artigo: só para se cair na 1ª (sem_cadastro)
            return f"?{nome} ({alvo})"
        return c

    caminho = wiki_gre.secao_em(txt)
    tbs = []
    for tb in wiki_tabelas(txt):
        for x in tb["times"]:
            m = re.match(r"\s*\[\[([^\]|]+)", x["nome_wiki"])
            x["clube"] = ident(m.group(1) if m else cod.get(x["codigo"]), x["nome"])
            if x["vitorias"] is None and (x["empates"] is not None or x["derrotas"] is not None):
                # campo em branco é zero ("win_ACA= |draw_ACA= |loss_ACA=9": o Clinceni no play-out de 2021/22)
                x["vitorias"], x["empates"], x["derrotas"] = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
            # (o clube com os resultados anulados fica fora da tabela, mesmo com a linha zerada: 2013/14)
            # (e a linha sem os gols: o clube retirado com os resultados anulados, como o de 1992 no grupo A)
            # (e a linha zerada: o clube que desistiu antes de começar, como o Kəpəz em 2006/07 e o Araz em 2014/15)
            x["ativo"] = (x["vitorias"] is not None and x["gols_pro"] is not None
                          and (x["vitorias"], x["empates"], x["derrotas"]) != (0, 0, 0)
                          and x["clube"] != ANULADOS_OGOL.get(t, ("",))[0])
            pw, pl_ = _num(tb["params"].get(f"PKwin_{x['codigo']}")), _num(tb["params"].get(f"PKloss_{x['codigo']}"))
            x["bonus"] = pw or 0   # o ponto a mais do vencedor nos pênaltis
            x["pk"] = (pw, pl_) if pw is not None or pl_ is not None else None
            if x["pk"]:
                x["empates"] = (x["empates"] or 0) + (pw or 0) + (pl_ or 0)
        tb["ativos"] = [x for x in tb["times"] if x["ativo"]]
        tb["caminho"] = caminho(tb["inicio"])
        tbs.append(tb)
    tbl_cod = {x["codigo"]: x["clube"] for tb in tbs for x in tb["times"]}
    blocos = []
    tm = re.sub(r"(?i)#invoke:\s*sports table", "#invoke:sports results", txt)
    # matriz com dois jogos por par no mesmo quadro ("match1_MAR_OLI", "match2_MAR_OLI", 2025/26): um quadro para cada
    variantes = []
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bl = tm[mm.start():_fecha(tm, mm.start())]
        ks = sorted(set(re.findall(r"\|\s*match(\d)_", bl)))
        for k in ks:
            v_ = re.sub(r"\|\s*match(?!" + k + r"_)\d_[^\n]*", "", bl)
            variantes.append((mm, re.sub(r"\|\s*match" + k + "_", "|match_", v_)))
        if not ks:
            variantes.append((mm, bl))
    for mm, bloco in variantes:
        pens = {(a, b): (int(p), int(q)) for a, b, p, q in
                re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=[^\n]*?<sup>\s*\(?\s*(\d+)\s*[–-]\s*(\d+)", bloco)}
        limpo = re.sub(r"<sup>.*?</sup>", "", bloco, flags=re.S)
        # W.O. de 2019/20: "{{small|{{small|+/-}}{{efn|name=karpaty}}}}" -> "+:-"
        limpo = re.sub(r"\{\{\s*small\s*\|\s*\{\{\s*small\s*\|\s*([+-])\s*/\s*([+-])\s*\}\}\s*(?:\{\{\s*efn[^{}]*\}\})?\s*\}\}",
                       r"\1:\2", limpo)
        # nota de rodapé dentro do placar, com modelos aninhados ("3–0{{efn|...{{cite web|...}}...}}", 2016/17): sai
        # inteira (o placar ficava com os números do texto dela) e o texto vira a nota do jogo
        notas_efn = {}
        for me in reversed(list(re.finditer(r"\{\{\s*(?:efn|refn)\s*\|", limpo, flags=re.I))):
            fim = _fecha(limpo, me.start())
            dentro = limpo[me.end():fim - 2]
            antes = limpo[:me.start()]
            mm_ = list(re.finditer(r"\|\s*match\d*_([^_|=\s]+)_([^_|=\s]+)\s*=", antes))   # (também "match2_": 2025/26)
            if mm_ and "\n" not in antes[mm_[-1].end():]:
                txt_n = re.sub(r"<ref.*?(?:</ref>|/>)|\{\{.*?\}\}", "", dentro, flags=re.S)
                txt_n = re.sub(r"^\s*name\s*=\s*[^|]*\|?", "", txt_n).strip()
                if txt_n:
                    notas_efn[(mm_[-1].group(1), mm_[-1].group(2))] = limpar(txt_n)
            limpo = limpo[:me.start()] + limpo[fim:]
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        # W.O. ("+:-" = vitória do mandante, "-:+" = do visitante, sem gols nas tabelas): 3-0 com os gols de campo 0-0
        wo = {(a, b): x for a, b, x in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*([+-])\s*:\s*[+–-]", limpo)}
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)\+\s*:\s*[–-]", r"\g<1>3–0", limpo)
        limpo = re.sub(r"(\|\s*match_[^_|=\s]+_[^_|=\s]+\s*=\s*)[–-]\s*:\s*\+", r"\g<1>0–3", limpo)
        rr = wiki_resultados(limpo)
        if not rr:
            continue
        g = rr[0]
        alvos = dict(re.findall(r"\|\s*name_([^=|\s]+)\s*=\s*\[\[([^\]|]+)", bloco))
        notas = {(a, b): re.split(r"\|\s*[\w ]+=", v)[0].strip()
                 for a, b, v in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)_note\s*=([^\n]*)", bloco)}
        for k_, v_ in notas_efn.items():
            notas.setdefault(k_, v_)
        jogos = []
        for (a, b), pl in g["jogos"].items():
            # o link da própria matriz primeiro: o mesmo código pode ser outro clube noutra tabela do artigo (1960/61: "LIN"
            # é o SVS Linz numa tabela e o LASK noutra; CL4-023); sem link na matriz, o código da tabela
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            # (placar impossível é texto lido como placar: "1962–2004" do nome de um artigo, 1998/99)
            for gm, gv in [x for x in pl if x[0] <= 40 and x[1] <= 40]:
                n = notas.get((a, b), "")
                k = tuple(n.split("_"))
                if len(k) == 2 and k in notas:
                    n = notas[k]
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "pen": pens.get((a, b)), "nota": limpar(n) or None, "wo": (a, b) in wo})
        for trecho, a, b, motivo in TROCA_MATRIZ.get(t, []):   # dois clubes com os jogos trocados na matriz
            if trecho in " / ".join(caminho(mm.start()) or []):
                sw = {a: b, b: a}
                for j in jogos:
                    # (os jogos entre os dois ficam: em 1989/90 eles batem com o ogol)
                    if {j["m"], j["v"]} & {a, b} and {j["m"], j["v"]} != {a, b}:
                        j["m"], j["v"] = sw.get(j["m"], j["m"]), sw.get(j["v"], j["v"])
                        j["troca"] = f"a matriz da Wikipédia troca os jogos do {a} e do {b}: {motivo}"
        for j in jogos:   # jogo da matriz na coluna de outro clube, que a RSSSF corrige (1997)
            k = (t, j["m"], j["v"], j["gm"], j["gv"])
            if k in CORRIGE_PAR_MATRIZ:
                USADOS_MATRIZ.add(k)
                m2, v2, fonte = CORRIGE_PAR_MATRIZ[k]
                j["troca"] = "; ".join(x for x in (j.get("troca"), f"clubes de {fonte}; a matriz da Wikipédia (en) põe o "
                                                   f"{j['gm']}-{j['gv']} em {j['m']} x {j['v']}") if x)
                j["m"], j["v"] = m2, v2
        for j in jogos:   # placar da matriz que uma 3ª fonte corrige (HUN1-009)
            k = (t, j["m"], j["v"], j["gm"], j["gv"])
            if k in CORRIGE_MATRIZ:
                USADOS_MATRIZ.add(k)
                gm2, gv2, fonte = CORRIGE_MATRIZ[k]
                j["troca"] = "; ".join(x for x in (j.get("troca"), f"placar de {fonte}; a matriz da Wikipédia (en) e a "
                                                   f"RSSSF dão {j['gm']}-{j['gv']}, que não fecha com as tabelas") if x)
                j["gm"], j["gv"] = gm2, gv2
        # célula "–" com a nota de resultado dado fora de campo ("The match was rated with 2–0 points", 1993/94): W.O. sem
        # placar e sem o vencedor; o vencedor sai das tabelas publicadas (resolver_wo)
        vazios = []
        for a, b in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*[–-]\s*(?=\n|\|)", limpo):
            n = notas.get((a, b), "")
            k = tuple(n.split("_"))
            if len(k) == 2 and k in notas:
                n = notas[k]
            if not n or not FORA_DE_CAMPO.search(n):
                continue
            ma = (ident(alvos[a], g["nomes"].get(a, a)) if a in alvos else
                  tbl_cod.get(a) or ident(cod.get(a), g["nomes"].get(a, a)))
            mb = (ident(alvos[b], g["nomes"].get(b, b)) if b in alvos else
                  tbl_cod.get(b) or ident(cod.get(b), g["nomes"].get(b, b)))
            vazios.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "nota": limpar(n)})
        blocos.append({"clubes": {c for j in jogos for c in (j["m"], j["v"])}, "jogos": jogos,
                       "caminho": caminho(mm.start()), "vazios": vazios})
    return {"tbs": tbs, "blocos": blocos, "texto": txt, "ident": ident, "caminho": caminho}


def hora_ogol(t: str, o: dict, m: str, v: str) -> str | None:
    """A hora do ogol, que vem no horário de Brasília, na hora local (PE-T1, coleta/comum-europa/fuso.py). Quando não tem
    a hora, o ogol põe a meia-noite da Europa (a da Europa Central, a de Lisboa ou a do país), vista de Brasília (na hora
    local, 23:00, 00:00, 01:00 ou 02:00), ou a meia-noite de Brasília. Essa hora, e a que passa da meia-noite na hora
    local, fica sem hora (como no rus-1); a lista vai às ocorrências da temporada."""
    h, d = o.get("hora"), o.get("data")
    if not (h and d):
        return None
    inst = datetime.fromisoformat(f"{d}T{h[:5]}").replace(tzinfo=ZoneInfo(fuso.FUSO_FONTE["ogol"]))
    if fuso.mudou_dia(d, h, "ogol", SLUG) or any(inst.astimezone(z).strftime("%H:%M") == "00:00" for z in MEIA_NOITE_EUROPA):
        MEIA_NOITE_OGOL[t].append(f"{m} x {v} ({d}, {h} no ogol)")
        o["hora_desc"] = True   # (a data pode estar 1 dia antes: data_hora_desconhecida)
        return None
    return fuso.hora_local(d, h, "ogol", SLUG)


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"lva1_{t}.json").read_text(encoding="utf-8")):
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2021/22 (19 a 30)
        if str(o["id"]) in PLACAR_ADI_OGOL:
            gm_, gv_, motivo_ = PLACAR_ADI_OGOL[str(o["id"])]
            OGOL_AVISOS[t].append(f"{o['mandante']} x {o['visitante']} ({o['data']}): fica {gm_}-{gv_} ({motivo_})")
            o = dict(o, gols_mandante=gm_, gols_visitante=gv_, resultado=f"{gm_}-{gv_}")
        anu_jogo = o["resultado"] == "ANU" and not (t in INTERROMPIDA and (o.get("rodada") or 0) > 18)
        try:   # (o ogol dá "0000-00-00" aos jogos sem data: 1995/96)
            date.fromisoformat(o["data"] or "")
        except ValueError:
            o = dict(o, data=None, hora=None)
        if (o["resultado"] in ("ADI", "ANU") and not anu_jogo) or str(o["id"]) in IGNORA_OGOL:
            if str(o["id"]) in IGNORA_OGOL:
                OGOL_AVISOS[t].append(f"jogo do ogol fora do pacote: {IGNORA_OGOL[str(o['id'])]}")
            elif o["resultado"] in ("ADI", "ANU"):
                SEM_PLACAR_OGOL[t].append({"m": clubes.ogol(o["mandante_id"], t), "v": clubes.ogol(o["visitante_id"], t),
                                           "data": o["data"], "rodada": o.get("rodada"), "id": o["id"],
                                           "resultado": o["resultado"]})
            continue
        m = (OGOL_CLUBE_ERRADO.get((t, o["mandante_id"]), ("",))[0] or clubes.ogol(o["mandante_id"], t)
             or clubes.esd(o["mandante"], t))
        v = (OGOL_CLUBE_ERRADO.get((t, o["visitante_id"]), ("",))[0] or clubes.ogol(o["visitante_id"], t)
             or clubes.esd(o["visitante"], t))
        if str(o["id"]) in CLUBE_OGOL_JOGO:
            lado, certo, motivo = CLUBE_OGOL_JOGO[str(o["id"])]
            OGOL_AVISOS[t].append(f"{m} x {v} ({o['data']}): fica {certo} no lugar do {v if lado == 'v' else m} ({motivo})")
            m, v = (m, certo) if lado == "v" else (certo, v)
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            o_q = "data" if (corr[1], corr[2]) == (o["gols_mandante"], o["gols_visitante"]) else "placar"
            OGOL_AVISOS[t].append(f"{m} x {v}: {o_q} corrigid{'a' if o_q == 'data' else 'o'} para "
                                  f"{corr[0] if o_q == 'data' else f'{corr[1]}-{corr[2]}'} ({corr[3]})")
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        if mando:
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"{o_q} corrigid{'a' if o_q == 'data' else 'o'}: {corr[3]}"
        res.append({"data": o["data"], "hora": hora_ogol(t, o, m, v), "hora_desc": bool(o.get("hora_desc")), "m": m, "v": v,
                    "nm": o["mandante"], "nv": o["visitante"],
                    "gm": o["gols_mandante"], "gv": o["gols_visitante"],
                    "rodada": rod[0] if rod else int(r.group(1)) if r else None,
                    "fonte": "ogol", "fonte_id": f"ogol:{o['id']}", "ogol": o, "fase": "Liga", "grupo": None,
                    "especial": None, "obs": "; ".join(x for x in ((ob if corr else ""), (f"rodada corrigida: {rod[1]}" if rod else ""),
                                                                   (f"mando e placar corrigidos: {mando[4]}" if mando else ""))
                                                       if x) or None, "pen": None, "mando_certo": str(o["id"]) in MANDO_OGOL_CERTO,
                    "regular": bool(r) or not (o["fase"] or ""),
                    "fase_fixa": (DESEMPATE_OGOL.get((t, o["fase"])) or
                                  ((FASE_PLAYOFF.get(o["fase"], "Desempate") if t in PLAYOFF else "Desempate")
                                   if (o["fase"] or "") in FASES_OGOL else None))})
    # data do ogol fora da temporada (1946/47: 1944-04-26; 1999/00: 2009-10-26): o mesmo dia e mês no ano da temporada,
    # quando cai perto dos outros jogos da mesma rodada (até 7 dias)
    def na_temporada(d: str) -> bool:
        return (f"{ano_inicio(t)}-06-15" <= d <= f"{ano_inicio(t) + 1}-07-31") if "/" in t else d[:4] == t[:4]
    for j in res:
        if not j["data"] or na_temporada(j["data"]):
            continue
        rod = sorted(k["data"] for k in res if k["rodada"] == j["rodada"] and k is not j and k["data"]
                     and na_temporada(k["data"]))
        for a in (ano_inicio(t), ano_inicio(t) + 1):
            d = f"{a}{j['data'][4:]}"
            if na_temporada(d) and rod and min(abs((date.fromisoformat(d) - date.fromisoformat(r)).days) for r in rod) <= 7:
                quais = f"da rodada {j['rodada']}" if j["rodada"] else "da mesma fase (o ogol não dá a rodada)"
                j["obs"] = "; ".join(x for x in (j["obs"], f"data do ogol com o ano errado ({j['data']}): o mesmo dia e mês "
                                                 f"no ano da temporada, perto dos outros jogos {quais}") if x)
                j["data_ano"], j["data"] = j["data"], d
                break
    # datas do ogol x RSSSF (mesmo par e mesmo placar): com o mesmo dia e mês e outro ano, o ano do ogol está errado
    # (1926/27, 1943/44); as outras diferenças (muitas são a data da rodada na RSSSF) ficam, contadas no relatório
    rs = datas_rsssf(t)
    for j in res:
        if not j["data"] or j["gm"] is None or str(j["ogol"]["id"]) in CORRIGE_OGOL:
            continue
        cand = [x for x in rs if j["m"] in x[0] and j["v"] in x[1] and (x[2], x[3]) == (j["gm"], j["gv"])]
        if len(cand) != 1:
            continue
        # data do ogol fora da temporada, com o mesmo dia e mês da RSSSF: o ano do ogol está errado
        fora = not ((f"{ano_inicio(t)}-06-15" <= j["data"] <= f"{ano_inicio(t) + 1}-07-31") if "/" in t else
                    (f"{ano_inicio(t)}-01-01" <= j["data"] <= f"{ano_inicio(t)}-12-31"))   # (ano civil de 1950 a 1956)
        if fora and cand[0][4][5:] == j["data"][5:]:
            j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"data da RSSSF; o ogol dá {j['data']} (ano errado)"
            j["data_ogol"], j["data"] = j["data"], cand[0][4]
            continue
        # senão, o ano da data da RSSSF é o mais perto da data do ogol (2019/20 foi até julho de 2020)
        validas = []
        for a in (ano_inicio(t), ano_inicio(t) + 1):
            try:
                validas.append((abs((date.fromisoformat(f"{a}{cand[0][4][4:]}") - date.fromisoformat(j["data"])).days),
                                f"{a}{cand[0][4][4:]}"))
            except ValueError:   # 29/02 fora de ano bissexto
                pass
        d_rs = min(validas)[1] if validas else j["data"]
        if d_rs != j["data"]:
            j["data_rs"] = d_rs
    return res


def football_data() -> dict[str, list[dict]]:
    """(Sem uso no lva-1: o football-data não tem a liga letã.)"""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "SRB.csv"
    if not arq.exists():
        return res
    with open(arq, encoding="utf-8-sig") as f:
        for x in csv.DictReader(f):
            if not x.get("HG"):
                continue
            t = f"{x['Season'][:4]}/{x['Season'][-2:]}"
            d, mth, y = x["Date"].split("/")
            data = f"{y if len(y) == 4 else '20' + y}-{mth}-{d}"
            res[t].append({"data": data, "hora": x.get("Time") or None, "m": clubes.esd(x["Home"], t),
                           "v": clubes.esd(x["Away"], t), "nm": x["Home"], "nv": x["Away"],
                           "gm": int(x["HG"]), "gv": int(x["AG"])})
    return res


def carregar_espn() -> dict[str, list[dict]]:
    res = {}
    for arq in sorted((DADOS / "espn").glob("lva1_*.json")):
        jogos = []
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL"):
                continue
            utc = datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00"))
            jogos.append(dict(j, data=utc.astimezone(LOCAL).date().isoformat(), utc=utc, gm=int(j["gols_mandante"]),
                              gv=int(j["gols_visitante"])))
        if jogos:
            res[arq.stem[5:].replace("-", "/")] = jogos
    return res


def votar_espn(ogol: dict[str, list[dict]], espn: dict[str, list[dict]]) -> dict[str, str]:
    """Código do clube na ESPN -> chave, pelos jogos de mesma data (±1 dia) e mesmo placar no ogol."""
    votos: dict[str, Counter] = defaultdict(Counter)
    for t, jogos in espn.items():
        por_dia = defaultdict(list)
        for b in ogol.get(t, []):
            if b["data"] and b["gm"] is not None:
                por_dia[(b["data"], b["gm"], b["gv"])].append(b)
        for j in jogos:
            d = date.fromisoformat(j["data"])
            cand = [b for k in (-1, 0, 1) for b in por_dia.get(((d + timedelta(days=k)).isoformat(), j["gm"], j["gv"]), [])]
            if len(cand) == 1:
                votos[j["mandante_id"]][cand[0]["m"]] += 1
                votos[j["visitante_id"]][cand[0]["v"]] += 1
    return {k: c.most_common(1)[0][0] for k, c in votos.items()}


def _texto_html(raw: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", raw)).replace("\r", "").replace("\x96", "-")


def sem_pontos(s: str) -> str:
    """"C.F.R. Cluj" -> "CFR Cluj", "F.C.S.B." -> "FCSB" (as siglas da RSSSF com pontos)."""
    return re.sub(r"\b((?:[A-Z]\.){2,})", lambda m: m.group(1).replace(".", ""), s).strip()


def campeoes_rsssf() -> dict[str, str]:
    """letchamp.html, as duas partes "as independent state": "1922   Kaiserwald (Rīga)", "2012   Daugava (Daugavpils)";
    os títulos de 1938, 1939 e 1940 são as temporadas 1937/38, 1938/39 e 1939/40. O nome fica inteiro (CAMPEAO_RSSSF)."""
    t = texto_rsssf(DADOS / "rsssf" / "letchamp.html")
    res = {}
    for parte in t.split("as independent state")[1:]:
        parte = parte.split("during World War II")[0]
        for m in re.finditer(r"^(\d{4})\s+(\S.*?)\s*(?:\[\*\])?\s*$", parte, re.M):
            a = int(m.group(1))
            if m.group(2).strip() in ("-", "abandoned"):
                continue
            chave = f"{a - 1}/{str(a)[-2:]}" if 1938 <= a <= 1940 else str(a)
            res[chave] = m.group(2).strip()
    return res


def texto_rsssf(arq: Path) -> str:
    """(Algumas páginas vêm em UTF-16, com o BOM.)"""
    raw = arq.read_bytes()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        txt = raw.decode("utf-16")
    else:   # (as páginas antigas vêm em Latin-1 ou ISO-8859-2, com entidades; as de agora, em UTF-8)
        try:
            txt = raw.decode("utf-8")
        except UnicodeDecodeError:
            txt = raw.decode("iso-8859-2")
    # (o travessão de 2008 vem como "\x96": vira o hífen do placar)
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "").replace("\x96", "-").replace("–", "-")


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da temporada na RSSSF (rsssf_nome em edicoes.py): a página da temporada (que traz depois a copa e as divisões
    de baixo)."""
    arq = DADOS / "rsssf" / f"{rsssf_nome(t)}.html"
    if not arq.exists():
        return None
    return texto_rsssf(arq), rsssf_url(t)


# nomes curtos das páginas de temporada da RSSSF que o cadastro não reconhece sozinho
RSSSF_APELIDOS: dict[str, str] = {
    "fk ventspilss": "Ventspils", "ventsplis": "Ventspils", "ventpils": "Ventspils", "stalkers": "Zibens/Zemessardze",
    "bfk valmiera": "Valmiera", "ditton": "Daugava Daugavpils", "metal'gs": "Liepājas Metalurgs",
    "metalrugs": "Liepājas Metalurgs", "olimps/rfs": "Olimps", "metta/lu": "Metta", "ilūkste": "Augšdaugavas NSS",
    "rīgas fs": "RFS", "gulbene": "Gulbene", "babīte": "Babīte", "tukums2000": "Tukums 2000", "grobiņas": "Grobiņa",
    "ogre utd": "Ogre United",
}


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """(Sem uso no lva-1: as datas da era do ogol ficam as do ogol.)"""
    return []


def campeao_rs(nome: str | None, t: str) -> str | None:
    """O clube do nome da lista de campeões da RSSSF ("RFK (Rīga)" -> RFK Riga)."""
    if not nome:
        return None
    return CAMPEAO_RSSSF.get(nome) or nome_rs_1(re.sub(r"\s*\(.*?\)$", "", nome), t)


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    return (RSSSF_NOMES.get((t, s.strip())) or RSSSF_APELIDOS.get(s.strip().lower())
            or clubes.esd(sem_pontos(s), t))


# nome curto da página da temporada da RSSSF que, naquela temporada, é outro clube: (temporada, nome) -> chave. 2009: o
# "Daugava" é o Daugava Rīga que a Wikipédia liga ao FK RFS; o "Jūrmala", o Jūrmala-VV (Daugava Rīga (2003))
RSSSF_NOMES: dict[tuple, str] = {
    ("2009", "Daugava"): "RFS", ("2009", "Olimps/RFS"): "Olimps", ("2009", "Jūrmala"): "Daugava Rīga (2003)",
    # o Daugava de 1996 a 2000 é o Torpedo Rīga (a Wikipédia liga o "Daugava Rīga" e o "LU/Daugava" ao Torpedo Rīga)
    ("1996", "Daugava"): "Torpedo Rīga", ("1997", "Daugava"): "Torpedo Rīga", ("1998", "LU/Daugava"): "Torpedo Rīga",
    ("2000", "LU/Daugava"): "Torpedo Rīga", ("2000", "LU Daugava"): "Torpedo Rīga",
    ("1996", "FK Liepaja"): "Liepājas Metalurgs", ("2003", "Gauja"): "Valmiera",
    # o Jūrmala de 2004 a 2010 é o Daugava Rīga (2003); o Daugava de 2007 e 2008, o FC Daugava de Daugavpils
    ("2004", "Jurmala"): "Daugava Rīga (2003)", ("2005", "Jurmala"): "Daugava Rīga (2003)",
    ("2006", "Jūrmala"): "Daugava Rīga (2003)", ("2007", "Jūrmala"): "Daugava Rīga (2003)",
    ("2008", "Jūrmala"): "Daugava Rīga (2003)", ("2010", "Jūrmala"): "Daugava Rīga (2003)",
    ("2007", "Daugava"): "Daugava Daugavpils", ("2008", "Daugava"): "Daugava Daugavpils",
    # desde 2014, "Daugavpils" é o BFC Daugavpils; desde 2023, "Jelgava" é o FS Jelgava
    **{(str(a), "Daugavpils"): "BFC Daugavpils" for a in range(2014, 2027)},
    **{(str(a), "Jelgava"): "FS Jelgava" for a in range(2023, 2027)},
}


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str, cs: set) -> list[tuple[set, set, str]]:
    """Os W.O. da página da temporada da RSSSF ("Dinaburg   awd Skonto     [awarded 0-3, Dinaburg excluded]"): o par (os
    nomes curtos entre os clubes da temporada) e a nota."""
    return [(nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t), r["nota"]) for r in rodadas_rsssf(t)
            if r["nota"] and re.search(r"(?i)award", r["nota"])]


# ------------------------------------------------------------------ rodadas da RSSSF (1996 a 2008)
MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# títulos de seção da página da temporada: as fases da liga (2008: "First Stage", "Championship Playoff", "Relegation
# Playoff") e o que vem depois da liga (a tabela final de novo, a copa, a 2ª divisão, os artilheiros: o leitor para)
SECAO_LIGA = re.compile(r"(?i)^\s*(first stage|second stage|championship (?:playoff|round|group)|relegation (?:playoff|round|"
                        r"group))\s*$")
SECAO_FIM = re.compile(r"(?i)^\s*(final table|latvia(?:n)? cup|latvijas kauss|cup\b|second level|pirma liga|1\. ?liga|"
                       r"top ?scorers|promoted|promotion|relegation/promotion|list of champions)")


def _data_rs(txt: str | None, t: str) -> str | None:
    """"Aug 22" ou "Apr-12" -> "1997-08-22" (o ano da temporada); "Aug 9,10", "Jul 1-5" e as datas com "?" ficam sem data
    (a RSSSF dá os dias da rodada, não o do jogo)."""
    m = re.match(r"^\s*([A-Z][a-z]{2})[ -](\d{1,2})\s*$", txt or "")
    if not m or m.group(1) not in MESES:
        return None
    return f"{ano_inicio(t)}-{MESES[m.group(1)]:02d}-{int(m.group(2)):02d}"


# D-228 (Guilherme, 25/12/2026): o jogo cuja página dá só um intervalo de dias ("[May 13, 14]", "[Jul 1-5]", "[May 29 -
# Jun 3]", "[Apr-18,19]") fica sem data, com "data entre ... (a página dá só o intervalo)" na observação. O intervalo de
# mais de 7 dias não é o de uma rodada (são as duas datas de um jogo de ida e volta, "[Sep 11, 24]"): não vale.
_MES_IV = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?"
_INTERVALOS = (re.compile(rf"^\s*{_MES_IV}[\s-]*(\d{{1,2}})\s*[-,/&]\s*(\d{{1,2}})\s*$"),       # May 13, 14; Apr-18,19
               re.compile(rf"^\s*{_MES_IV}[\s-]*(\d{{1,2}})\s*[-,/]\s*{_MES_IV}[\s-]*(\d{{1,2}})\s*$"))   # May 29 - Jun 3


def _intervalo_rs(txt: str | None, t: str) -> tuple[str, str] | None:
    """D-228: "May 13, 14" -> ("2000-05-13", "2000-05-14"); None quando não é um intervalo de até 7 dias."""
    s = (txt or "").strip()
    m = _INTERVALOS[0].match(s)
    if m:
        m1, d1, m2, d2 = m.group(1), m.group(2), m.group(1), m.group(3)
    else:
        m = _INTERVALOS[1].match(s)
        if not m:
            return None
        m1, d1, m2, d2 = m.groups()
    try:
        a, b = date(ano_inicio(t), MESES[m1], int(d1)), date(ano_inicio(t), MESES[m2], int(d2))
    except (KeyError, ValueError):
        return None
    return (a.isoformat(), b.isoformat()) if 1 <= (b - a).days <= 7 else None


def dias_intervalo(iv: tuple[str, str]) -> str:
    """"13 e 14/05"; se atravessa o mês, "29/05 e 03/06" (como o cze-1)."""
    a, b = date.fromisoformat(iv[0]), date.fromisoformat(iv[1])
    if a.month == b.month:
        return f"{a.day} e {b.day}/{b.month:02d}"
    return f"{a:%d/%m} e {b:%d/%m}"


def texto_intervalo(iv: tuple[str, str], data: str | None = None, fonte: str = "") -> str:
    """D-228: "data entre 13 e 14/05 (a página dá só o intervalo)"; com a data exata de outra fonte que cai fora do
    intervalo, "a RSSSF dá só o intervalo (entre ...); a data do <fonte>, que fica, cai fora dele" (como o cze-1)."""
    if data and not iv[0] <= data <= iv[1]:
        return f"a RSSSF dá só o intervalo (entre {dias_intervalo(iv)}); a data do {fonte}, que fica, cai fora dele"
    return "" if data else f"data entre {dias_intervalo(iv)} (a página dá só o intervalo)"


def rodadas_rsssf(t: str) -> list[dict]:
    """Os jogos da liga, rodada a rodada, na página da temporada da RSSSF (1996 a 2008): "Round 3 [Apr 22]" ou "Round 1"
    seguido de "[Apr 7]", e "Skonto       2-0 Policija     [Miholaps 11]" (os autores dos gols, na mesma linha, nas
    linhas recuadas ou, em 1997, entre parênteses, vão em "autores_txt"; o intervalo de dias do cabeçalho, em "intervalo"). 1996 tem outro formato: "------ ROUND 1 ------", "20-Apr-96" e "1. Skonto/Metals -
    Skonto  0 : 5 (0:1)". A seção (2008: "First Stage", "Championship Playoff") separa as fases."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, secao, rodada, data, comecou, acabou = [], "", None, None, False, False
    adiados = atrasado = False
    iv = None   # (o intervalo de dias do cabeçalho, D-228)
    linhas_pg = pg[0].split("\n")
    for i_l, l in enumerate(linhas_pg):
        st = l.strip()
        if not st:
            continue
        if SECAO_LIGA.match(l):   # (2008: a fase seguinte tem o seu título, depois da tabela da anterior)
            secao, rodada, acabou = st, None, False
            continue
        if re.match(r"^Group [A-Z]$", st):   # (1996: o grupo B da 2ª fase vem sem rodadas e sem datas)
            rodada, data, iv = None, None, None
            continue
        if comecou and SECAO_FIM.match(l) and not l[0].isspace():
            # a tabela final, a copa, a 2ª divisão: a liga acabou (as rodadas de depois são de outra competição)
            comecou, acabou = False, True
            continue
        if acabou:
            continue
        m = re.match(r"^(?:-+\s*)?Round (\d+)\s*(?:-+)?\s*(?:\[(.*?)\])?", st, flags=re.I)
        if m and not l[0].isspace():
            comecou, rodada, data, adiados = True, int(m.group(1)), _data_rs(m.group(2), t), False
            iv = _intervalo_rs(m.group(2), t)
            continue
        if re.match(r"(?i)^-+\s*postponed games\s*-+$", st):
            # (1996: os adiados vêm juntos sob uma data, com o FK Liepaja duas vezes em 22/07: ficam sem data)
            rodada, data, adiados, iv = None, None, True, None
            comecou = True
            continue
        if re.match(r"(?i)^delayed match:?$", st):   # (1996: o jogo atrasado listado na 18ª rodada: sem data)
            atrasado = True
            continue
        m = re.match(r"^(\d{1,2})-([A-Z][a-z]{2})-(\d{2})\s*$", st)   # 1996: "20-Apr-96"
        if m and comecou and m.group(2) in MESES:
            data = None if adiados else f"{ano_inicio(t)}-{MESES[m.group(2)]:02d}-{int(m.group(1)):02d}"
            iv = None
            continue
        m = re.match(r"^\[([^\]]*)\]\s*$", st)
        if m and not l[0].isspace() and comecou:   # "[Aug 7]": a data dos jogos de baixo
            data, iv = _data_rs(m.group(1), t), _intervalo_rs(m.group(1), t)
            continue
        if not comecou or l[0].isspace() or st.startswith("("):
            continue
        m96 = re.match(r"^\d+\.\s+(\S.*?)\s+-\s+(\S.*?)\s+(\d+)\s*:\s*(\d+)(.*)$", st)
        if m96:
            res.append({"secao": secao, "rodada": None if atrasado else rodada, "data": None if atrasado else data,
                        "a": m96.group(1).strip(), "b": m96.group(2).strip(), "gm": int(m96.group(3)),
                        "gv": int(m96.group(4)), "nota": None, "intervalo": None})
            atrasado = False
            continue
        if re.match(r"^\d+\.", st):   # (linha de tabela: " 1.Skonto   28 21 ...")
            continue
        # W.O.: "Neste            awd  FK Rezekne   [awarded 3-0]"
        w_, aw_ = re.match(r"^(\S.*?)\s+awd\s+(.*)$", l), re.search(r"award\w*\s+(\d+)-(\d+)", l)
        if w_ and aw_:
            l = f"{w_.group(1)}  {aw_.group(1)}-{aw_.group(2)} {w_.group(2)}"
        m = re.match(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+([^\[]*?)\s*(\[.*)?$", l.strip())
        if not m:
            continue
        notas = re.findall(r"\[([^\]]*)\]?", m.group(5) or "")
        d_jogo = next((_data_rs(n, t) for n in notas if _data_rs(n, t)), None)
        incerta = any("?" in n or "later" in n for n in notas)
        res.append({"secao": secao, "rodada": rodada, "data": d_jogo or (None if incerta else data),
                    "intervalo": None if d_jogo or incerta else iv, "a": m.group(1).strip(),
                    "b": m.group(4).strip(), "gm": int(m.group(2)), "gv": int(m.group(3)),
                    # (o começo dos autores dos gols, quando o colchete continua na linha de baixo, não é nota: "Voronkov 8,
                    # Poljakovs" ia para a observação)
                    "nota": "; ".join(n.strip() for n in notas if not _data_rs(n, t) and not re.search(r"\d+\s*$", n)
                                      and "Att" not in n and not rsssf_autores.parece_autores(f"[{n}]")) or None,
                    # (os autores dos gols: os colchetes da linha do jogo ou o bloco recuado logo abaixo; ajustes de 25/12/2026,
                    # rsssf_autores)
                    "autores_txt": rsssf_autores.bloco(linhas_pg, i_l, mesma_linha=True)
                    or rsssf_autores.bloco_parenteses(linhas_pg, i_l)})   # (1997: entre parênteses, na linha de baixo)
    return res


def nome_rs_curto(nome: str, cs: set, t: str) -> set:
    """Nome curto da RSSSF ("Radnicki K", "Hajduk K", "Obilic B", "OFK") entre os clubes da temporada: o do cadastro, ou
    os clubes cujo nome (com a cidade) tem as palavras dele no começo das palavras, na ordem."""
    c = nome_rs_1(nome, t)
    if c in cs:   # (no lva-1, o nome do cadastro basta: "Skonto" não é o Skonto/Metāls)
        return {c}
    n = re.sub(r"^(?:fk|fc|bfk|sk|jfk|fs) ", "", clubes._normal(nome)).split()
    res = set()
    for c in cs:
        alvo = clubes._normal(f"{c} {clubes.CLUBES[c][0]}").split()
        k = 0
        for w in alvo:
            if k < len(n) and w.startswith(n[k]):
                k += 1
        if n and k == len(n) and alvo[0].startswith(n[0]):
            res.add(c)
    return res


def casar_rsssf(t: str, etapas: list[dict], jogos: list[dict], pts, ocorr: list[str]) -> None:
    """Rodada e data da RSSSF nos jogos da matriz da Wikipédia (o mesmo par, e o mesmo placar quando o par tem mais de um
    jogo na fase); com o placar diferente, fica o da RSSSF só quando ele fecha melhor com as tabelas publicadas (a da
    Wikipédia e a da RSSSF) — a RSSSF é a 3ª fonte. Jogo da matriz a mais (a fase com a RSSSF inteira e um jogo da matriz
    sem par nela, que, tirado, fecha as tabelas: a matriz repetida, 1996/97): sai."""
    rs = rodadas_rsssf(t)
    if not rs:
        return
    cs = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
    for r in rs:
        r["A"], r["B"] = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)

    def fase_da(r):   # (2008: "First Stage", "Championship Playoff", "Relegation Playoff")
        s_ = r["secao"].lower()
        return ("Fase regular" if "first" in s_ else "Grupo do título" if "championship" in s_ else
                "Grupo de rebaixamento" if "relegation" in s_ else None)

    def liga_da(r):
        return None

    def cand(r, mesmo_placar):
        res = []
        for e in etapas:
            if fase_da(r) and e["fase"] != fase_da(r) or liga_da(r) and e["grupo"] and e["grupo"] != liga_da(r):
                continue
            for j in e["jogos"]:
                if j.get("_rs") or j["gm"] is None or j["m"] not in r["A"] or j["v"] not in r["B"]:
                    continue
                if mesmo_placar and (j["gm"], j["gv"]) != (r["gm"], r["gv"]):
                    continue
                res.append((e, j))
        return res

    def dist(e, par):
        pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
        if e["rs"]:
            pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})
        c_ = calcular(e["base"] + e["jogos"] if e.get("acumula") else e["jogos"], pts)
        return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in par if c in p_ for q in range(6))

    def marca(j, r):
        j["_rs"] = r
        r["_j"] = j
        j["rodada"] = r["rodada"]
        j["data"] = j["data"] or r["data"]
        if r.get("intervalo"):   # (D-228: sem data, com o intervalo na observação; com a data de outra fonte, ela fica)
            nota_iv = texto_intervalo(r["intervalo"], j["data"], "ogol")
            j["obs"] = "; ".join(x for x in (j["obs"], nota_iv) if x)
            j["intervalo"] = r["intervalo"]
        j["fonte"] = "Wikipédia (matriz) + RSSSF"
        if r["nota"] and re.search(r"(?i)award", r["nota"]):
            j["especial"] = "awd"
        if r["nota"]:
            j["obs"] = "; ".join(x for x in (j["obs"], f"RSSSF: {r['nota']}") if x)
    for r in rs:   # 1º, o mesmo par com o mesmo placar
        c_ = cand(r, True)
        if c_:
            marca(c_[0][1], r)
    trocas = []
    for r in rs:   # depois, o mesmo par com outro placar: um jogo só do par sem a RSSSF
        if r.get("_j"):
            continue
        c_ = cand(r, False)
        if len(c_) != 1:
            continue
        e, j = c_[0]
        antes = dist(e, (j["m"], j["v"]))
        velho = (j["gm"], j["gv"])
        j["gm"], j["gv"] = r["gm"], r["gv"]
        if dist(e, (j["m"], j["v"])) < antes:
            j["obs"] = "; ".join(x for x in (j["obs"], f"placar da RSSSF (rodada {r['rodada']}), que fecha com as tabelas; a "
                                             f"matriz da Wikipédia dá {velho[0]}-{velho[1]}") if x)
            j["trocado"] = True
            trocas.append(f"{j['m']} x {j['v']} (rodada {r['rodada']}): fica {r['gm']}-{r['gv']} pela RSSSF, que fecha com as "
                          f"tabelas; a matriz da Wikipédia dá {velho[0]}-{velho[1]}")
        else:
            j["gm"], j["gv"] = velho
            ocorr.append(f"placar diferente na RSSSF — {j['m']} x {j['v']} (rodada {r['rodada']}): matriz {velho[0]}-{velho[1]}, "
                         f"RSSSF {r['gm']}-{r['gv']} (fica a matriz, que fecha melhor com as tabelas)")
        marca(j, r)
    ocorr.extend(trocas)
    for e in etapas:
        n_esp = sum(pub_wiki(x, pts)[0] for x in e["tb"]["ativos"]) // 2
        sobra = [j for j in e["jogos"] if not j.get("_rs")]
        if not sobra or sum(1 for j in e["jogos"] if j.get("_rs")) != n_esp:
            continue
        for j in sobra:
            antes = dist(e, (j["m"], j["v"]))
            e["jogos"].remove(j)
            if dist(e, (j["m"], j["v"])) < antes:
                if jogos is not e["jogos"]:
                    jogos.remove(j)
                ocorr.append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: jogo a mais na matriz da Wikipédia (a RSSSF tem os "
                             f"{n_esp} jogos da {(e['grupo'] or e['fase'])}, sem este; sem ele, as tabelas fecham): fora do "
                             f"pacote")
            else:
                e["jogos"].append(j)
    total = sum(len(e["jogos"]) for e in etapas)
    casados = sum(1 for e in etapas for j in e["jogos"] if j.get("_rs"))
    sem = [r for r in rs if not r.get("_j")]
    iv_ = [j for e in etapas for j in e["jogos"] if j.get("intervalo")]
    if iv_:   # (D-228)
        ocorr.append(f"D-228: {len(iv_)} jogos com só o intervalo de dias na RSSSF ficam sem data, com \"data entre ... (a "
                     f"página dá só o intervalo)\" ({sum(1 for j in iv_ if j['data'])} com a data de outra fonte)")
    ocorr.append(f"RSSSF rodada a rodada: {casados} de {total} jogos da matriz com a rodada"
                 f" ({sum(1 for e in etapas for j in e['jogos'] if j.get('_rs') and j['data'])} com a data)"
                 + (f"; {len(sem)} jogos da RSSSF sem par na matriz (ex.: {sem[0]['a']} {sem[0]['gm']}-{sem[0]['gv']} "
                    f"{sem[0]['b']}, rodada {sem[0]['rodada']})" if sem else ""))


def epocas_d03(nomes: dict, ignorar: dict[str, set] | None = None) -> dict[str, list[tuple[str, str, str]]]:
    """D-03 (item 6 do parecer de 26/12/2026): os nomes de época pela função comum (coleta/comum-europa/epocas.py), a partir
    dos nomes das tabelas da Wikipédia em cada temporada ("wikipedia:<nome>" no nomes_fonte). A cidade de hoje no começo
    do nome de exibição ("Pärnu Vaprus", "Tallinna Dünamo") não é a palavra principal: compara-se com o nome sem ela
    ("Vaprus"), e a cidade, a chave e a exibição contam como nome de hoje. Numa temporada com dois nomes na Wikipédia,
    vale o que não é de época. `ignorar`: {exibição: nomes conferidos à mão que não são de época (a forma curta)}."""
    res = {}
    for c, fontes in nomes.items():
        if c not in clubes.CLUBES:
            continue
        ex, cid = clubes.exibicao(c), clubes.CLUBES[c][0] or ""
        palavras = ex.split()
        while len(palavras) > 1 and epocas_comum._palavras(palavras[0]) and epocas_comum._palavras(cid) and all(
                any(epocas_comum._mesma(p, q, 0.75) for q in epocas_comum._palavras(cid))
                for p in epocas_comum._palavras(palavras[0])):
            palavras = palavras[1:]
        base, cidades = " ".join(palavras), [cid, ex, c]
        por_t = defaultdict(set)
        for k, ts in fontes.items():
            fonte, _, nome = k.partition(":")
            if fonte == "wikipedia":
                for t in ts:
                    por_t[t].add(nome)
        um = {t: sorted(ns, key=lambda n: (epocas_comum.e_nome_de_epoca(n, base, cidades), n))[0]
              for t, ns in por_t.items()}
        fx = epocas_comum.faixas(um, base, cidades, TEMPORADAS_ORDEM.get, ignorar=(ignorar or {}).get(ex, ()))
        if fx:
            res[ex] = fx
    return res


# ------------------------------------------------------------------ tabela
def calcular(jogos: list[dict], pts) -> dict[str, list[int]]:
    """J V E D GP GC Pts Extra (o ponto a mais do vencedor nos pênaltis de 1987)."""
    t = defaultdict(lambda: [0] * 8)
    for j in jogos:
        if j.get("dois"):   # derrota para os dois: um jogo e uma derrota para cada, sem gols
            for c in (j["m"], j["v"]):
                t[c][0] += 1
                t[c][3] += 1
            continue
        if j["gm"] is None:
            continue
        cm, cv = j.get("campo") or (j["gm"], j["gv"])   # resultado de mesa: as tabelas contam os gols de campo
        for c, gp, gc, gp_t, gc_t in ((j["m"], j["gm"], j["gv"], cm, cv), (j["v"], j["gv"], j["gm"], cv, cm)):
            x = t[c]
            x[0] += 1; x[4] += gp_t; x[5] += gc_t
            k = 1 if gp > gc else 2 if gp == gc else 3
            x[k] += 1
            x[6] += 0 if len(pts) > 3 and gp == gc == 0 else pts[k - 1]   # o 0-0 sem ponto (SEM_PONTO_0A0)
        if j["gm"] == j["gv"] and j["fase"] == "Liga" and (j.get("pen") or j.get("pen_venc")):
            t[j.get("pen_venc") or (j["m"] if j["pen"][0] > j["pen"][1] else j["v"])][7] += 1
    return t


def ordenar(t, ajuste, criterio, jogos, pts) -> list[str]:
    def p(c):
        return t[c][6] + t[c][7] + ajuste.get(c, 0)

    def geral(c):
        _, v, e, d, gp, gc, *_ = t[c]
        if criterio == "media":
            return (-(gp / gc if gc else float("inf")), -gp)
        if criterio == "vitorias":   # 1992 a 1993/94, 2002/03 e 2008/09: o número de vitórias antes do saldo
            return (-v, -(gp - gc), -gp)
        return (-(gp - gc), -gp)
    if criterio != "confronto":
        return sorted(sorted(t), key=lambda c: (-p(c), *geral(c)))
    grupos = defaultdict(list)
    for c in sorted(t):
        grupos[p(c)].append(c)
    res = []
    for pt in sorted(grupos, reverse=True):
        g = grupos[pt]
        if len(g) > 1:
            mini = calcular([j for j in jogos if j["m"] in g and j["v"] in g], pts)
            g.sort(key=lambda c: (-(mini[c][6] + mini[c][7]), -(mini[c][4] - mini[c][5]), *geral(c)))
        else:
            g.sort(key=geral)
        res += g
    return res


def pub_wiki(x: dict, pts) -> list[int]:
    v, e, d = x["vitorias"] or 0, x["empates"] or 0, x["derrotas"] or 0
    p = pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)
    if len(pts) > 3:   # os 0-0 que a tabela da Wikipédia não conta (SEM_PONTO_0A0): empates sem ponto
        e += pts[3] - (v + e + d)
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"], p]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
# linha de tabela da RSSSF: " 1.Maribor   36  22  8  6  70-35  74" (o leitor veio do ukr-1 e do isr-1: aceita o grupo na
# frente e a coluna do saldo antes dos pontos)
# (o grupo na frente da 1ª linha; "_7": o empate decidido no confronto direto)
LINHA_TAB = re.compile(r"^\s*(?:([A-Z]):\s+)?_?(?:(\d+)(?:\.\s*|\s+))?(\S.*?[^\s.])[.\s]+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*"
                       r"[:-]\s*(\d+)\s+(?:(?:[+-]\s*\d+|0)\s+(?=-?\d+\b))?(-?\d+)(?:\s.*)?$")


# linha da matriz de 1995 com a tabela no fim: "Skonto          *** 5:0 0:0 ...  +16=2- 0  59- 8  50"
LINHA_CRUZ = re.compile(r"^(\S.*?)\s+(?:(?:\*\*\*|\d+:\d+)\s+)+\+\s*(\d+)=\s*(\d+)-\s*(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\b")


def tabelas_rsssf(t: str) -> list[list[dict]]:
    """As tabelas da temporada na RSSSF, na ordem da página (a 1ª é a da liga ou a da fase regular; nos anos de dois
    grupos, os grupos; nas páginas de temporada, depois vêm o play-off, o play-out e as divisões de baixo)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, linhas = [], []
    for l in pg[0].split("\n"):
        m = LINHA_TAB.match(l.replace("\t", " "))
        mc = LINHA_CRUZ.match(l)   # (1995: a tabela no fim da linha da matriz)
        if mc and not m:
            nome, v, e, d, gp, gc, p = mc.groups()
            linhas.append({"posicao": len(linhas) + 1, "nome": nome.strip(), "jogos": int(v) + int(e) + int(d),
                           "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                           "gols_contra": int(gc), "pontos": int(p)})
            continue
        if m:
            grupo, pos, nome, j, v, e, d, gp, gc, p = m.groups()
            if grupo and linhas:   # 1992: o grupo B começa logo depois do A
                res.append(linhas)
                linhas = []
            linhas.append({"posicao": int(pos) if pos else len(linhas) + 1, "nome": nome.strip(" ."), "jogos": int(j),
                           "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                           "gols_contra": int(gc), "pontos": int(p)})
        elif linhas and l.strip() and not re.match(r"^[-_=\s]+$", l):   # (" - - - -": a zona do play-off)
            res.append(linhas)
            linhas = []
    if linhas:
        res.append(linhas)
    return res


def tabela_rsssf(t: str) -> tuple[list[dict], str] | None:
    """A primeira tabela da temporada na RSSSF (a da liga ou a da fase regular)."""
    tbs = tabelas_rsssf(t)
    return (tbs[0], pagina_rsssf(t)[1]) if tbs else None


def sem_cadastro(t: str, tbs: list[dict]) -> None:
    for tb in tbs:
        for x in tb["ativos"]:
            if x["clube"].startswith("?"):
                raise SystemExit(f"{t}: clube da Wikipédia sem cadastro numa tabela da 1ª divisão: {x['clube'][1:]}")


def fora_do_campeonato(tb: dict) -> bool:
    """Tabela de outra competição no mesmo artigo: a 2ª divisão (First Division, Birinci Divizion) e as barragens de
    acesso e rebaixamento ("relegation play-offs", "promotion")."""
    return bool(re.search(r"(?i)first division|birinci|promotion|qualification|relegation play-?offs?\b",
                          " / ".join(tb["caminho"] or [])))


def liga_wiki(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    tb = max(W["tbs"], key=lambda tb: len(tb["ativos"]))
    cs = {x["clube"] for x in tb["ativos"]}
    js = []
    for b in W["blocos"]:
        if not b["clubes"] <= cs:
            ocorr.append(f"matriz da Wikipédia com outros clubes, fora do pacote: {sorted(b['clubes'] - cs)}")
            continue
        for j in b["jogos"]:
            nota = j["nota"]
            obs = f"nota da matriz da Wikipédia: {nota}" if nota else None
            if j["wo"]:
                venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                obs = "; ".join(x for x in (f"W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+:-\" na matriz da "
                                            f"Wikipédia; o 3-0 é o placar do pacote para o W.O.)", obs) if x)
            if j.get("troca"):
                obs = "; ".join(x for x in (obs, j["troca"]) if x)
            js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": "Liga",
                       "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                       "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                       "campo": (0, 0) if j["wo"] else None, "obs": obs})
    for (t_, m, v), (venc, motivo) in PENALTI_VENCEDOR.items():   # vencedor dos pênaltis trocado na matriz (HUN1-012)
        cand = [j for j in js if t_ == t and (j["m"], j["v"]) == (m, v) and j["gm"] == j["gv"]]
        if t_ == t and len(cand) != 1:
            raise SystemExit(f"{t}: pênaltis sem o jogo: {m} x {v}")
        for j in cand:
            j["pen"], j["pen_venc"] = None, venc
            j["obs"] = "; ".join(x for x in (j["obs"], f"empate; {venc} venceu nos pênaltis: {motivo}") if x)
            ocorr.append(f"{m} x {v}: {venc} venceu nos pênaltis ({motivo})")
    for m, v, motivo in JOGOS_SEM_PONTOS.get(t, []):   # anulados e registrados 0-0 sem pontos, fora da matriz (HUN1-011)
        if any((j["m"], j["v"]) == (m, v) for j in js):
            raise SystemExit(f"{t}: o jogo anulado {m} x {v} já está na matriz")
        js.append({"m": m, "v": v, "nm": m, "nv": v, "gm": 0, "gv": 0, "fase": "Liga", "grupo": None, "rodada": None,
                   "data": None, "hora": None, "fonte": "magyarfutball", "fonte_id": None, "especial": "awd", "pen": None,
                   "campo": None, "obs": motivo})
        ocorr.append(f"{m} x {v}: a matriz da Wikipédia não tem o jogo; entra 0-0 decidido fora de campo, sem pontos ({motivo})")
    if t in VAGA_VENDIDA:   # os jogos do clube que vendeu a vaga, na matriz com o nome do comprador (D-70)
        comprador, vendedor, lista, motivo = VAGA_VENDIDA[t]
        for m, v, gm, gv, data, rodada in lista:
            alvo = (comprador if m == vendedor else m, comprador if v == vendedor else v, gm, gv)
            cand = [j for j in js if (j["m"], j["v"], j["gm"], j["gv"]) == alvo]
            if len(cand) != 1:
                raise SystemExit(f"{t}: jogo do {vendedor} sem um jogo só na matriz: {m} x {v} {gm}-{gv}")
            j = cand[0]
            j["m"], j["v"], j["data"], j["rodada"] = m, v, data, rodada
            j["fonte"] = "Wikipédia (matriz) + transfermarkt"
            j["obs"] = "; ".join(x for x in (j["obs"], motivo) if x)
        ocorr.append(f"os {len(lista)} jogos do {vendedor} (rodadas 1 a 17) estão na matriz com o nome do {comprador}: voltam ao "
                     f"{vendedor} (transfermarkt; D-70); a classificação fica com a linha oficial do {comprador}")
    if t in ANULADOS_CLUBE:   # resultados apagados: o jogo fica, sem placar (n/p), com o placar de campo na observação
        c, motivo = ANULADOS_CLUBE[t]
        anul = [j for j in js if c in (j["m"], j["v"])]
        for j in anul:
            j["obs"] = "; ".join(x for x in (f"jogo anulado ({j['gm']}-{j['gv']}): {motivo}",
                                             (j["obs"] or "").replace("nota da matriz da Wikipédia: Due to the exclusion of "
                                                                      "Szeged LC, the results against him did not count "
                                                                      "towards the final table of the championship.", "")) if x)
            j["gm"] = j["gv"] = None
            j["especial"], j["campo"] = "n/p", None
        ocorr.append(f"{len(anul)} jogos do {c} anulados (n/p, sem placar; o de campo na observação): {motivo}")
    for b in W["blocos"]:
        if b["clubes"] <= cs:
            js += [wo_pendente(v, "Liga", None) for v in b.get("vazios", [])]
    e = {"fase": "Liga", "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": False}
    return {"etapas": [e], "jogos": js, "ordem": None, "formato": "pontos corridos (turno e returno); sem datas (só a matriz "
            "de resultados)", "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": False}


# fases das temporadas com grupos, pelo título da seção da tabela na Wikipédia: trecho -> (fase, grupo). 1992: os grupos A e
# B; de 2016/17 a 2019/20: o grupo do título ("Championship round") e o de rebaixamento ("Relegation round")
FASES_WIKI = [("group a", ("Primeira fase", "Grupo A")), ("group b", ("Primeira fase", "Grupo B")),
              ("7-10 group", ("Grupo intermediário", None)),
              ("championship", ("Grupo do título", None)), ("relegation", ("Grupo de rebaixamento", None)),
              ("first stage", ("Fase regular", None)), ("first round", ("Fase regular", None)),
              ("regular season", ("Fase regular", None))]
FASE_NACIONAL: dict[str, list[tuple]] = {}
# link da Wikipédia que, numa temporada, aponta para outro cadastro: (temporada, chave do link) -> chave certa
_OLIMPIJA = ("o Olimpija Liepāja de 1990 a 1993 é o Liepājas Metalurgs (os artigos do Olimpia Liepaja e do FK Liepājas "
             "Metalurgs: \"The name of Olimpija was briefly adopted by the club FK Liepājas Metalurgs from 1990 to 1993\"; a "
             "tabela de 1992 já liga ao Metalurgs)")
LINK_TEMPORADA: dict[tuple, str] = {
    ("1992", "Olimpia Liepaja"): "Liepājas Metalurgs", ("1993", "Olimpia Liepaja"): "Liepājas Metalurgs",
    # (1997: a matriz liga o Daugava ao FC Daugava, de Daugavpils, fundado em 2001, e o Universitāte ao FK Jelgava, de 2004;
    # a tabela do mesmo artigo liga ao Torpedo Rīga e ao RAF Jelgava, como as temporadas de antes)
    ("1997", "Daugava Daugavpils"): "Torpedo Rīga", ("1997", "Jelgava"): "RAF Jelgava",
}
LINK_TEMPORADA_MOTIVO = {
    "1992": _OLIMPIJA, "1993": _OLIMPIJA,
    "1997": ("a matriz da Wikipédia liga o Daugava Rīga ao FC Daugava (de Daugavpils, fundado em 2001) e o Universitāte ao "
             "FK Jelgava (fundado em 2004); a tabela do mesmo artigo liga os dois ao Torpedo Rīga e ao RAF Jelgava, como as "
             "temporadas de antes: ficam os da tabela"),
}
# clube com o link de outro na mesma temporada (o time B ou o clube que não tem artigo): (temporada, nome na Wikipédia)
# -> (chave, motivo)
NOME_TEMPORADA: dict[tuple, tuple[str, str]] = {
    ("1994", "Interskonto"): ("Interskonto", "o Interskonto, o time B do Skonto, tem o link do Skonto FC na Wikipédia, mas "
                                             "jogou a mesma liga que ele (RSSSF: \"INTERSKONTO Riga\"): clube à parte"),
    ("1995", "Skonto/Metāls"): ("Skonto/Metāls", "o Skonto/Metāls, time ligado ao Skonto, tem o link do Skonto FC na "
                                                 "Wikipédia, mas jogou a mesma liga que ele (RSSSF: \"Skonto/Metals\"): "
                                                 "clube à parte"),
    ("1996", "Skonto/Metāls"): ("Skonto/Metāls", "o Skonto/Metāls, time ligado ao Skonto, tem o link do Skonto FC na "
                                                 "Wikipédia, mas jogou a mesma liga que ele (RSSSF: \"Skonto/Metals\"): "
                                                 "clube à parte"),
    ("1994", "Ķīmiķis"): ("Ķīmiķis", "o Ķīmiķis tem o link do Dinaburg FC na Wikipédia (o nome soviético do clube), mas "
                                     "jogou a mesma liga que o Auseklis, que o artigo do Dinaburg dá como o clube em 1994 "
                                     "(\"In 1992-1994 the team briefly played as Auseklis Daugavpils\"): clube à parte"),
}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {}
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {}
# jogo da matriz posto na coluna de outro clube: (temporada, mandante, visitante, gols, gols) -> (mandante, visitante,
# fonte). 1997: o 3º turno do Skonto na matriz da Wikipédia vem com o 4-2 sobre o Dinaburg e o 7-0 sobre o Metalurgs nas
# colunas do Ventspils e do Universitāte (que ficavam com 4 jogos contra ele, e o Dinaburg e o Metalurgs com 2)
CORRIGE_PAR_MATRIZ: dict[tuple, tuple] = {
    ("1997", "Skonto", "Ventspils", 4, 2): ("Skonto", "Dinaburg", "RSSSF (let97.html, 25ª rodada: \"Skonto 4-2 Dinaburga\")"),
    ("1997", "Skonto", "RAF Jelgava", 7, 0): ("Skonto", "Liepājas Metalurgs", "RSSSF (let97.html, 23ª rodada: \"Skonto 7-0 "
                                                                            "Metalurgs\")"),
}
USADOS_MATRIZ: set = set()
DATAS_FINAL: dict[str, tuple] = {}
ANULADOS_CLUBE: dict[str, tuple] = {}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
# (2008: o ogol só tem a 1ª fase; os grupos do título e de rebaixamento vêm da matriz, com as datas da RSSSF)
MATRIZ_COM_DATAS_OGOL: set = set(GRUPOS) | {"2008"}
OGOL_SO_1A_FASE = {"2008"}
LEVA_SO_DO_GRUPO: set = set()
ULTIMA_FASE: dict[str, tuple] = {}
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {t: "levados do outono para a primavera" for t in ("1993/94", "1994/95", "1995/96")}


def tabelas_liga(W: dict) -> list[dict]:
    """Tabelas da 1ª divisão no artigo, sem a de classificação final sem jogos ("Final standings", só jogos e pontos)."""
    return [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
            and not re.search(r"(?i)only_pld_pts\s*=\s*y", str(tb.get("params")))
            and not re.search(r"(?i)^(?!.*group).*final standings", " / ".join(tb["caminho"] or []))]


def mata_mata_wiki(W: dict) -> list[tuple]:
    """Tabela de confrontos de colocação ("|1st place || Time 1 || 4–3 || Time 2 || 3–2 || 1–1"): [(posição, mandante
    do 1º jogo, visitante, gols, gols, gols, gols)]."""
    res = []
    for m in re.finditer(r"^\|\s*(\d+)(?:st|nd|rd|th) place\s*\|\|(.*)$", W["texto"], re.M):
        cel = [c.strip() for c in m.group(2).split("||")]
        alvos = [re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", c) for c in cel]
        pl = [re.match(r"^\s*(\d+)\s*[–-]\s*(\d+)", limpar(c)) for c in cel]
        if len(cel) < 5 or not alvos[0] or not alvos[2] or not pl[3] or not pl[4]:
            continue
        a = W["ident"](alvos[0].group(1), alvos[0].group(2) or alvos[0].group(1))
        b = W["ident"](alvos[2].group(1), alvos[2].group(2) or alvos[2].group(1))
        res.append((int(m.group(1)), a, b, int(pl[3].group(1)), int(pl[3].group(2)), int(pl[4].group(1)), int(pl[4].group(2))))
    return res


def liga_wiki_fases(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """Temporada com grupos e fase final (1945/46: grupos Leste e Oeste, depois o grupo do título e o de rebaixamento;
    1970: grupos A e B e os confrontos de colocação entre as mesmas posições). Cada tabela, com a sua matriz, é uma fase."""
    etapas, jogos = [], []
    for tb in tabelas_liga(W):
        cam = " / ".join(tb["caminho"] or []).lower()
        fase, grupo = next((fg for k, fg in FASES_WIKI if k in cam), ("Liga", None))
        cs = {x["clube"] for x in tb["ativos"]}
        js = []
        for b in blocos_da(W, cs):
            for j in b["jogos"]:
                js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": fase,
                           "grupo": grupo, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                           "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                           "campo": (0, 0) if j["wo"] else None,
                           "obs": "; ".join(x for x in (f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else "",
                                                        j.get("troca")) if x) or None})
        for b in blocos_da(W, cs):
            js += [wo_pendente(v, fase, grupo) for v in b.get("vazios", [])]
        if t in RETIRADO_WO and not fase.startswith("Grupo d"):
            # o clube retirado com os resultados anulados (linha sem os números): os adversários ganham por W.O. os jogos
            # que a matriz não tem (o vencedor pelas tabelas, em resolver_wo)
            tem_ = {(j["m"], j["v"]) for j in js}
            for x in tb["times"]:
                if x["clube"] in cs or x["clube"].startswith("?"):
                    continue
                for c in sorted(cs):
                    for m_, v_ in ((c, x["clube"]), (x["clube"], c)):
                        if (m_, v_) not in tem_:
                            js.append(wo_pendente({"m": m_, "v": v_, "nm": m_, "nv": v_, "nota": RETIRADO_WO[t]}, fase, grupo))
        if not js:
            ocorr.append(f"tabela da fase {fase}{' · ' + grupo if grupo else ''} sem a matriz da Wikipédia")
        # grupo do título e de rebaixamento: a base são os jogos da fase anterior dos seus clubes (a conferência soma os
        # dois quando isso fecha melhor com a tabela: 2001/02)
        # (1945/46: os grupos finais levam só os jogos da 1ª fase entre os clubes do mesmo grupo, 8 + 10 = 18 jogos)
        base = [k for k in jogos if k["fase"] in ("Primeira fase", "Fase regular") and
                ({k["m"], k["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (k["m"] in cs or k["v"] in cs))] \
            if fase.startswith(("Grupo d", "Grupo i")) else []
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": not js})
        jogos += js
    # os dois placares da tabela de confrontos estão do ponto de vista do time 1 (MTK 2-6 Honvéd = 1-3 e 1-3): o 2º jogo, no
    # campo do time 2, é h2-h1 (HUN1-016); as datas da final, pelas fichas do artigo
    for pos, a, b, g1, g2, h1, h2 in mata_mata_wiki(W):
        fase = "Final" if pos == 1 else "Play-off de colocação"
        for m, v, gm, gv, k in ((a, b, g1, g2, 1), (b, a, h2, h1, 2)):
            jogos.append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase,
                          "grupo": None if pos == 1 else f"{pos}º lugar", "rodada": None,
                          "data": DATAS_FINAL.get(t, ("", ""))[k - 1] or None if pos == 1 else None, "hora": None,
                          "fonte": "Wikipédia (confrontos)", "fonte_id": None, "especial": None, "pen": None,
                          "obs": f"{'final' if pos == 1 else f'disputa do {pos}º lugar'}, {k}º jogo"})
    if t in FINAL_GRUPOS:
        # 1993: semifinais (1º de um grupo x 2º do outro) e final em jogo único, pelas fichas da Wikipédia (seção
        # "Championship play-offs"); empate, pênaltis. Data e hora do ogol depois, pelo par e pelo placar
        txt = W["texto"]
        i = txt.find("==Championship play-offs==")
        sec = txt[i:txt.find("\n==Season statistics", i)] if i >= 0 else ""
        decisoes = {"Semifinal": [], "Final": []}
        for sub in re.split(r"\n===\s*", sec)[1:]:
            fase = "Final" if sub.lower().startswith("final") else "Semifinal"
            for fb in re.findall(r"\{\{\s*football box(.*?)\n\}\}", sub, flags=re.S | re.I):
                campo = dict((k.strip(), v.strip()) for k, v in re.findall(r"\n\s*\|\s*([a-z0-9_]+)\s*=([^\n]*)", fb))
                a_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", campo.get("team1", ""))
                b_ = re.search(r"\[\[([^\]|]+)(?:\|([^\]]*))?\]\]", campo.get("team2", ""))
                pl = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("score", ""))
                if not (a_ and b_ and pl):
                    raise SystemExit(f"{t}: ficha da fase final sem times ou placar: {campo}")
                a, b = W["ident"](a_.group(1), a_.group(2) or a_.group(1)), W["ident"](b_.group(1), b_.group(2) or b_.group(1))
                gm, gv = int(pl.group(1)), int(pl.group(2))
                pk = re.match(r"(\d+)\s*[–-]\s*(\d+)", campo.get("penaltyscore", ""))
                pen = (int(pk.group(1)), int(pk.group(2))) if pk else None
                if gm == gv and not pen:
                    raise SystemExit(f"{t}: jogo da fase final empatado sem pênaltis: {a} x {b}")
                venc = (a if gm > gv else b) if gm != gv else (a if pen[0] > pen[1] else b)
                data = None
                try:
                    data = datetime.strptime(re.sub(r"\{\{.*?\}\}", "", campo.get("date", "")).strip(), "%d %B %Y").date().isoformat()
                except ValueError:
                    pass
                obs = "jogo único" + ("; prorrogação" if campo.get("aet", "").lower() == "yes" else "")
                jogos.append({"m": a, "v": b, "nm": a_.group(2) or a_.group(1), "nv": b_.group(2) or b_.group(1), "gm": gm, "gv": gv,
                              "fase": fase, "grupo": None, "rodada": None, "data": data, "hora": None,
                              "fonte": "Wikipédia (fichas)", "fonte_id": None, "especial": None, "pen": pen,
                              "pen_venc": venc if pen else None, "obs": obs})
                decisoes[fase].append((venc, b if venc == a else a))
        if len(decisoes["Final"]) != 1 or len(decisoes["Semifinal"]) != 2:
            raise SystemExit(f"{t}: fase final sem as duas semifinais e a final: {decisoes}")
        campeao, vice = decisoes["Final"][0]
        semi = [p for _, p in decisoes["Semifinal"]]
        pos_tb = {x_["clube"]: x_ for e in etapas for x_ in e["tb"]["ativos"]}

        def chave(c):
            x_ = pos_tb[c]
            return (x_["posicao"], -pub_wiki(x_, pts)[6], -(pub_wiki(x_, pts)[4] - pub_wiki(x_, pts)[5]))
        topo = [campeao, vice] + sorted(semi, key=chave)
        ordem = topo + sorted((c for c in pos_tb if c not in topo), key=chave)
        fonte_ordem = ("Wikipédia (o campeão e o vice pela final, os eliminados nas semifinais em 3º e 4º; os outros pela "
                       "posição no grupo, depois pontos e saldo)")
        formato = (f"dois grupos (turno e returno); semifinais entre os dois primeiros de cada grupo e final, em jogo único "
                   "(empate, pênaltis); os números da classificação são os dos grupos")
        return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
                "numeros": None, "ogol": False}
    final = next((tb for tb in W["tbs"] if re.search(r"(?i)final standings", " / ".join(tb["caminho"] or []))), None)
    if final:
        ordem = [x["clube"] for x in final["ativos"] or final["times"]]
        fonte_ordem = "Wikipédia (classificação final, depois dos confrontos de colocação)"
    else:
        ordem = [x["clube"] for nome in ("Grupo do título", "Segunda fase", "Grupo intermediário", "Grupo de rebaixamento")
                 for e in etapas if e["fase"] == nome for x in e["tb"]["ativos"]]
        ordem = list(dict.fromkeys(ordem + [x["clube"] for e in etapas for x in e["tb"]["ativos"]]))
        fonte_ordem = "Wikipédia (grupo do título, depois o de rebaixamento)"
    formato = "fase regular; depois, o grupo do título e o de rebaixamento em turno e returno"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


# 1993/94 a 1995/96: a 1ª divisão em duas ligas de 10 (IA e IB), cada uma em turno e returno no outono e de novo na
# primavera; os 4 últimos da IA e os 4 primeiros da IB trocam de liga no inverno, e a primavera começa com pontos de bônus
# pelo outono. 1996/97 e 1997/98: IA e IB de 12, em três turnos. As duas ligas são a 1ª divisão (a IB abaixo da IA)
# (sem uso no lva-1)
IA_IB: set = set()
BONUS_DA_FINAL: set = set()


def liga_ia_ib(t: str, W: dict, pts, ocorr: list[str]) -> dict:
    """Uma etapa por tabela da IA e da IB: outono (Primeira fase) e primavera (Segunda fase) até 1995/96; depois, a liga
    (Liga) com as duas. Os jogos de cada etapa: as matrizes da mesma seção. A classificação: a IA e depois a IB da última
    fase; os pontos oficiais são os da tabela da primavera (com o bônus do outono)."""
    final = next((tb for tb in W["tbs"] if "Final table" in (tb["caminho"] or [])), None)
    bonus_f = {x["clube"]: x["ajuste"] or 0 for x in final["ativos"]} if final and t in BONUS_DA_FINAL else {}
    etapas, jogos = [], []
    for tb in W["tbs"]:
        cam = tb["caminho"] or []
        liga = next((g for g in ("IA", "IB") if f"{g} league" in cam), None)
        if not liga or not tb["ativos"]:
            continue
        fase = "Primeira fase" if "Autumn" in cam else "Segunda fase" if "Spring" in cam else "Liga"
        grupo = f"Liga {liga}"
        if fase == "Segunda fase" and bonus_f:
            # (e na ordem dos pontos da primavera, sem o bônus: a ordem oficial é a da "Final table", como a da RSSSF)
            for x in tb["ativos"]:
                x["ajuste"] = bonus_f.get(x["clube"], 0)
            ordem_f = [x["clube"] for x in final["ativos"]]
            tb["ativos"].sort(key=lambda x: ordem_f.index(x["clube"]))
            for k, x in enumerate(tb["ativos"], 1):
                x["posicao"] = k
        prefixo = cam[:-1]   # ["Autumn", "IA league"]: as matrizes da mesma seção
        js = []
        for b in W["blocos"]:
            if (b["caminho"] or [])[:len(prefixo)] != prefixo:
                continue
            for j in b["jogos"]:
                js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": fase,
                           "grupo": grupo, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                           "fonte_id": None, "especial": "awd" if j["wo"] else None, "pen": j["pen"],
                           "campo": (0, 0) if j["wo"] else None,
                           "obs": "; ".join(x for x in (f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else "",
                                                        j.get("troca")) if x) or None})
            js += [wo_pendente(v, fase, grupo) for v in b.get("vazios", [])]
        if not js:
            ocorr.append(f"tabela da {grupo} ({fase.lower()}) sem a matriz da Wikipédia")
        etapas.append({"fase": fase, "grupo": grupo, "tb": tb, "rs": None, "jogos": js, "base": [], "sem_jogos": not js,
                       "oficial": fase != "Primeira fase"})
        jogos += js
    ultima = "Segunda fase" if any(e["fase"] == "Segunda fase" for e in etapas) else "Liga"
    if bonus_f:
        ocorr.append("as tabelas da primavera da Wikipédia vêm sem os pontos de bônus do outono e na ordem dos pontos da "
                     "primavera; o bônus e a ordem oficial são os da \"Final table\" do artigo, como na RSSSF (\"Bonus "
                     "Points from fall\")")
    ordem = [x["clube"] for g in ("Liga IA", "Liga IB") for e in etapas if (e["fase"], e["grupo"]) == (ultima, g)
             for x in e["tb"]["ativos"]]
    if ultima == "Segunda fase":
        formato = ("a 1ª divisão em duas ligas de 10 (IA e IB): no outono, turno e returno em cada uma; no inverno, os 4 "
                   "últimos da IA descem para a IB e os 4 primeiros da IB sobem; na primavera, turno e returno de novo, com "
                   "pontos de bônus pelo outono; o campeão é o 1º da IA da primavera")
        fonte_ordem = ("Wikipédia (a IA da primavera e depois a IB; os números somam o outono e a primavera, os pontos são "
                       "os oficiais da primavera, com o bônus)")
    else:
        formato = ("a 1ª divisão em duas ligas de 12 (IA e IB), em três turnos (33 jogos); o campeão é o 1º da IA; os "
                   "últimos da IA e os primeiros da IB trocam de liga para a temporada seguinte")
        fonte_ordem = "Wikipédia (a IA e depois a IB)"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato, "fonte_ordem": fonte_ordem,
            "numeros": None, "ogol": False}


# clube que desistiu no meio da temporada, com os resultados anulados (fora das tabelas; o ogol não tem os jogos):
# temporada -> (clube, motivo e fonte)
ANULADOS_OGOL: dict[str, tuple[str, str]] = {
    "2015": ("Gulbene", "o FB Gulbene foi excluído depois de 8 jogos e teve todos os resultados anulados (RSSSF, "
                        "let2015.html: \"excluded; all results annulled\"; os anulados entre colchetes)"),
    "2017": ("Babīte", "o SK Babīte foi excluído depois de 12 jogos e teve todos os resultados anulados (RSSSF, let2017.html: "
                       "\"they were excluded after playing 12 matches and had all results annulled\")"),
    "2021": ("Ventspils", "o FK Ventspils desistiu depois de 13 jogos e teve todos os resultados anulados (RSSSF, "
                          "let2021.html: \"withdrew; all results annulled\")"),
}
# clube excluído no meio da temporada, com os jogos depois de uma rodada anulados: temporada -> (clube, última rodada que
# vale, motivo e fonte). Os jogos dele depois dela ficam sem placar (n/p) e os que só a matriz tem não entram
EXCLUIDO_APOS: dict[str, tuple[str, int, str]] = {}
RETIRADO_WO: dict[str, str] = {}
# nota da matriz que diz que o resultado não saiu de campo (não jogado, interrompido, W.O.)
FORA_DE_CAMPO = re.compile(r"(?i)rated with|awarded|walk ?over|forfeit|technical|not (?:to )?conduct|interrupted|abandon|expell?ed|"
                           r"fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive)|would not travel|refused")


def wo_pendente(v: dict, fase: str, grupo) -> dict:
    """Jogo da matriz com a célula "–" e a nota de resultado dado fora de campo: sem placar até resolver_wo."""
    return {"m": v["m"], "v": v["v"], "nm": v["nm"], "nv": v["nv"], "gm": None, "gv": None, "fase": fase, "grupo": grupo,
            "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None, "especial": "awd",
            "pen": None, "campo": None, "obs": f"nota da matriz da Wikipédia: {v['nota']}", "wo_incerto": True}


def resolver_wo(e: dict, pts, ocorr: list[str]) -> None:
    """O vencedor dos W.O. sem placar da matriz, pelas tabelas publicadas (a da Wikipédia e a da RSSSF, quando casou):
    o clube que ainda precisa de uma vitória contra o que ainda precisa de uma derrota. Fica o 3-0 (ou 0-3) sem os gols,
    como os outros W.O.; os que não dá para decidir ficam sem placar (n/p)."""
    pend = [j for j in e["jogos"] if j.get("wo_incerto")]
    if not pend:
        return
    pub = {x["clube"]: pub_wiki(x, pts) for x in e["tb"]["ativos"]}
    base = e["base"] if e.get("base") else []
    mudou = True
    while mudou and pend:
        mudou = False
        calc = calcular([j for j in base + e["jogos"] if not j.get("wo_incerto")], pts)
        falta_v = {c: pub[c][1] - calc[c][1] for c in pub}
        # (o clube retirado, fora da tabela, perde todos)
        falta_d = defaultdict(lambda: 99, {c: pub[c][3] - calc[c][3] for c in pub})
        for j in list(pend):
            a, b = j["m"], j["v"]
            ga = falta_v.get(a, 0) > 0 and falta_d[b] > 0
            gb = falta_v.get(b, 0) > 0 and falta_d[a] > 0
            dois = not ga and not gb and a in pub and b in pub and falta_d[a] > 0 and falta_d[b] > 0
            if ga == gb and not dois:
                continue
            if dois:
                j.update(gm=None, gv=None, dois=True)
                j["obs"] += "; derrota para os dois (pelas tabelas da Wikipédia e da RSSSF)"
            else:
                venc = a if ga else b
                j["gm"], j["gv"] = (3, 0) if ga else (0, 3)
                j["campo"] = (0, 0)
                j["obs"] += (f"; W.O.: vitória dada ao {venc}, pelas tabelas da Wikipédia e da RSSSF (sem os gols; o 3-0 é o "
                             f"placar do pacote para o W.O.)")
            j.pop("wo_incerto")
            pend.remove(j)
            mudou = True
            break
    for j in pend:
        j.pop("wo_incerto")
        j["especial"] = "n/p"
        j["obs"] += "; o vencedor não sai das tabelas: fica sem placar"
    n_ok = sum(1 for j in e["jogos"] if j["fonte"] == "Wikipédia (matriz)" and "W.O.: vitória dada" in (j["obs"] or ""))
    ocorr.append(f"{n_ok + len(pend)} W.O. sem placar na matriz da Wikipédia (\"–\", com a nota de resultado dado fora "
                 f"de campo): {n_ok} com o vencedor pelas tabelas" + (f", {len(pend)} sem decidir (n/p)" if pend else ""))


def marca_matriz(j: dict, w: dict) -> None:
    """Jogo que entra pela matriz da Wikipédia: a nota dela na observação; W.O. ("+:-", sem os gols nas tabelas) e
    resultado dado fora de campo (pela nota) com a marca "awd"."""
    if w.get("nota"):
        j["obs"] = "; ".join(x for x in (j["obs"], f"nota da matriz da Wikipédia: {w['nota']}") if x)
    if w.get("wo"):
        j["especial"], j["campo"] = "awd", (0, 0)
        venc = j["m"] if j["gm"] > j["gv"] else j["v"]
        j["obs"] += f"; W.O.: vitória dada ao {venc}, sem gols nas tabelas (\"+/-\" na matriz; o 3-0 é o placar do pacote)"
    elif w.get("nota") and FORA_DE_CAMPO.search(w["nota"]):
        j["especial"] = "awd"


def caiu_marca(x: dict) -> bool:
    """A marca de rebaixado na tabela da Wikipédia: "R", "REL" ou junto com outra ("R,X" = caiu e desistiu: 2017/18)."""
    return bool({s.strip() for s in (x["status"] or "").split(",")} & {"R", "REL"}) or x["resultado"] in ("R", "REL")


def blocos_da(W: dict, cs: set) -> list[dict]:
    """Blocos da matriz de uma fase: todos com os clubes dela (a liga de 10 tem dois, rodadas 1-18 e 19-36); aceita um clube
    a menos (clube excluído no meio da temporada só está no primeiro)."""
    return [b for b in W["blocos"] if b["clubes"] <= cs and len(b["clubes"]) >= len(cs) - 1]


def separar(jogos: list[dict], so: set) -> tuple[list[dict], list[dict]]:
    """Fase regular (o primeiro jogo de cada par mandante x visitante, pela data, entre os clubes de `so`) e o resto."""
    vistos, regular, resto = set(), [], []
    for j in sorted(jogos, key=lambda j: (j["data"] or "9999", j["rodada"] or 0)):
        if (j["m"], j["v"]) in vistos or not {j["m"], j["v"]} <= so:
            resto.append(j)
        else:
            vistos.add((j["m"], j["v"]))
            regular.append(j)
    return regular, resto


def liga_ogol(t: str, W: dict, jogos: list[dict], ocorr: list[str]) -> dict:
    tbs = [tb for tb in W["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)]
    sem_cadastro(t, tbs)
    cs_reg = {c for j in jogos if j["regular"] for c in (j["m"], j["v"])}
    maior = max(tbs, key=lambda tb: (len({x["clube"] for x in tb["ativos"]} & cs_reg), len(tb["ativos"])))
    liga = {x["clube"] for x in maior["ativos"]}
    if t in EXCLUIDO_APOS:
        ex_c, ex_r, ex_m = EXCLUIDO_APOS[t]
        ex_js = [j for j in jogos if ex_c in (j["m"], j["v"]) and (j["rodada"] or 99) > ex_r and j["gm"] is not None]
        for j in ex_js:
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {ex_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        ocorr.append(f"{len(ex_js)} jogos do {ex_c} depois da {ex_r}ª rodada anulados (n/p, sem placar; o de campo na "
                     f"observação): {ex_m}")
    if t in ANULADOS_OGOL:
        an_c, an_m = ANULADOS_OGOL[t]
        an_js = [j for j in jogos if an_c in (j["m"], j["v"]) and {j["m"], j["v"]} - {an_c} <= liga]
        for j in an_js:
            campo_ = (f"{j['gm']}-{j['gv']} em campo" if j["gm"] is not None else
                      f"sem o placar de campo: \"{j['ogol']['resultado']}\" no ogol")
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({campo_}): {an_m}") if x)
            j["gm"] = j["gv"] = None
            j["especial"] = "n/p"
        liga = liga | {an_c}
        ocorr.append(f"{len(an_js)} jogos do {an_c} anulados (n/p, sem placar; o de campo na observação): {an_m}" if an_js else
                     f"{an_c}: {an_m}; o ogol não tem os jogos dele, e ele fica no fim da classificação, sem números")
    fora = [j for j in jogos if not {j["m"], j["v"]} <= liga]
    if fora:
        ocorr.append(f"{len(fora)} jogos do ogol com clube de fora da 1ª divisão (grupo de acesso e rebaixamento ou "
                     f"play-off com a 2ª divisão), fora do pacote; ex.: {fora[0]['m']} x {fora[0]['v']} ({fora[0]['data']})")
    jogos = [j for j in jogos if j not in fora]
    if t in EXCLUI_CLUBE:
        c, motivo = EXCLUI_CLUBE[t]
        ocorr.append(f"{c}: {motivo}; os {sum(1 for j in jogos if c in (j['m'], j['v']))} jogos dele ficam no pacote")
    fixos = [j for j in jogos if j.get("fase_fixa")]   # desempates, fora da fase regular e dos grupos
    if fixos and t in PLAYOFF_EUROPA:   # o play-off pela vaga na Liga Europa (2019/20): fora do campeonato
        ocorr.append(f"{len(fixos)} jogos do play-off pela vaga europeia (entre o play-off e o play-out, depois da liga), fora "
                     f"do pacote: " + "; ".join(f"{j['m']} x {j['v']} ({j['data']})" for j in fixos))
        jogos = [j for j in jogos if j not in fixos]
        fixos = []
    for j in fixos:
        j["fase"] = j["fase_fixa"]
    base_js = [j for j in jogos if not j.get("fase_fixa")]
    grupos_tb = [tb for tb in tbs if tb is not maior and {x["clube"] for x in tb["ativos"]} < liga]
    if not grupos_tb:
        e = {"fase": "Liga", "grupo": None, "tb": maior, "rs": None, "jogos": base_js, "base": [], "sem_jogos": False}
        formato = "pontos corridos (turno e returno)"
        if fixos:
            formato += "; desempate em jogo extra"
        return {"etapas": [e], "jogos": jogos, "ordem": None, "formato": formato,
                "fonte_ordem": "Wikipédia (ordem oficial)", "numeros": None, "ogol": True}
    regular, resto = separar([j for j in base_js if j["regular"]], liga)
    resto += [j for j in base_js if not j["regular"]]
    for j in regular:
        j["fase"] = "Fase regular"
    etapas = [{"fase": "Fase regular", "grupo": None, "tb": maior, "rs": None, "jogos": regular, "base": [],
               "sem_jogos": False}]
    ordem_reg = [x["clube"] for x in maior["ativos"]]
    if t in TRIANGULAR:
        nomes = ["Desempate da final"]
    else:
        nomes = ["Grupo do título", "Grupo de rebaixamento"]
    grupos_tb.sort(key=lambda tb: min(ordem_reg.index(x["clube"]) for x in tb["ativos"]))
    sobra = list(resto)
    for tb, fase in zip(grupos_tb, nomes):
        cs = {x["clube"] for x in tb["ativos"]}
        cand = [j for j in sobra if {j["m"], j["v"]} <= cs]
        js, _ = separar(cand, cs)
        sobra = [j for j in sobra if j not in js]
        for j in js:
            j["fase"] = fase
        # (2009/10: os grupos finais levam só os jogos da fase regular entre os clubes do mesmo grupo)
        base = [j for j in regular if ({j["m"], j["v"]} <= cs if t in LEVA_SO_DO_GRUPO else (j["m"] in cs or j["v"] in cs))]
        etapas.append({"fase": fase, "grupo": None, "tb": tb, "rs": None, "jogos": js, "base": base, "sem_jogos": False})
    if sobra:   # jogos entre clubes da 1ª no grupo de acesso e rebaixamento com a 2ª divisão (fora do escopo)
        ocorr.append(f"{len(sobra)} jogos entre clubes da 1ª divisão fora da fase regular e dos grupos finais (grupo de "
                     f"acesso e rebaixamento com a 2ª divisão), fora do pacote; ex.: {sobra[0]['m']} x {sobra[0]['v']} "
                     f"({sobra[0]['data']})")
        jogos = [j for j in jogos if j not in sobra]
    ordem = [x["clube"] for nome in nomes for e in etapas if e["fase"] == nome for x in e["tb"]["ativos"]]
    ordem += [c for c in ordem_reg if c not in ordem]
    if t in TRIANGULAR:
        formato = "pontos corridos (turno e returno); três clubes empatados no 1º lugar decidiram o título num triangular"
    elif len(grupos_tb) == 2:   # 2006/07 e desde 2015/16: o grupo do título e o de rebaixamento
        turno = "turno e returno" if len(grupos_tb[0]["ativos"]) <= 6 else "turno único"
        formato = (f"fase regular em turno e returno; depois, o grupo do título ({len(grupos_tb[0]['ativos'])} clubes) e o "
                   f"de rebaixamento ({len(grupos_tb[1]['ativos'])} clubes) em {turno}, "
                   + ("com a metade dos pontos da fase regular (arredondada para cima)" if t in METADE else
                      "com os pontos da fase regular"))
    else:
        formato = "fase regular em turno e returno; depois, um grupo final em turno e returno"
    if fixos:
        formato += "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


# o jogo extra pelo título, depois da liga empatada em pontos no 1º lugar: temporada -> (mandante, visitante, gols, gols,
# fonte). (A ordem de mando é a da RSSSF; o jogo não tem data nas fontes.)
DESEMPATE_TITULO: dict[str, tuple] = {
    "1992": ("Skonto", "RAF Jelgava", 3, 2, "RSSSF, let92.html: \"Championship Match (because of equality on points): "
                                           "Skonto 3-2 RAF\"; sem data e sem o local"),
}
# temporadas do ogol com a rodada errada (o ogol numera de 1 a 12 as 28 rodadas): a rodada da RSSSF
RODADA_DA_RSSSF = ["2005", "2006", "2007"]


def rodadas_pela_rsssf(t: str, jogos: list[dict], cs: set, ocorr: list[str]) -> None:
    """A rodada de cada jogo do ogol pela RSSSF (o mesmo par e o mesmo placar; com dois jogos do par com o mesmo placar,
    o mais perto da data). Os que não casam ficam sem rodada."""
    rs = rodadas_rsssf(t)
    for r in rs:
        r["A"], r["B"] = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
    casados = 0
    for j in jogos:
        cand = [r for r in rs if not r.get("_j") and j["m"] in r["A"] and j["v"] in r["B"] and (r["gm"], r["gv"]) == (j["gm"], j["gv"])]
        if len(cand) > 1 and j["data"]:
            cand.sort(key=lambda r: abs((date.fromisoformat(r["data"]) - date.fromisoformat(j["data"])).days) if r["data"] else 999)
        if cand and cand[0]["rodada"]:
            cand[0]["_j"] = j
            j["rodada"] = cand[0]["rodada"]
            casados += 1
        else:
            j["rodada"] = None
    ocorr.append(f"rodada do ogol errada (vai de 1 a 12): fica a da RSSSF em {casados} de {len(jogos)} jogos (o mesmo par e "
                 f"o mesmo placar)" + (f"; {len(jogos) - casados} ficam sem rodada" if casados < len(jogos) else ""))


# Data dos jogos do ogol com a hora desconhecida (ajustes de 25/12/2026; seção 3a das pendências da Europa, "Data dos jogos
# com a hora desconhecida"): o ogol guarda o jogo sem horário na meia-noite da Europa do dia do jogo, e a mostra em
# Brasília, às 19:00 ou 20:00 do dia anterior; a data que ele dá fica 1 dia antes. Conferido com as datas exatas da
# RSSSF (o mesmo par e o mesmo placar): na grande maioria desses jogos a RSSSF dá o dia seguinte ao do ogol.
def data_hora_desconhecida(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """Nos jogos do ogol com a hora desconhecida ("hora_desc", de hora_ogol), fica a data exata da RSSSF quando ela é o
    dia seguinte ao do ogol (o mesmo par e o mesmo placar; com dois jogos do par, o mais perto). Sem a RSSSF, com a mesma
    data ou com outra diferença, fica a do ogol. A conta vai às ocorrências da temporada."""
    alvo = [j for j in jogos if j.get("hora_desc") and j.get("data") and j.get("gm") is not None]
    if not alvo:
        return
    cs = {j["m"] for j in jogos} | {j["v"] for j in jogos}
    rs = [r for r in rodadas_rsssf(t) if r.get("data")]
    for r in rs:
        r["A"], r["B"] = nome_rs_curto(r["a"], cs, t), nome_rs_curto(r["b"], cs, t)
    mudou, iguais, outra, sem, ex = 0, 0, 0, 0, []
    for j in alvo:
        cand = [r for r in rs if j["m"] in r["A"] and j["v"] in r["B"] and (r["gm"], r["gv"]) == (j["gm"], j["gv"])]
        if not cand:
            sem += 1
            continue
        r = min(cand, key=lambda r: abs((date.fromisoformat(r["data"]) - date.fromisoformat(j["data"])).days))
        dif = (date.fromisoformat(r["data"]) - date.fromisoformat(j["data"])).days
        if dif == 1:
            j["obs"] = "; ".join(x for x in (j.get("obs"), f"data da RSSSF ({r['data']}); o ogol dá {j['data']}, o dia "
                                             f"anterior, com a hora que ele põe quando não a tem (a meia-noite da Europa "
                                             f"vista de Brasília)") if x)
            if len(ex) < 3:
                ex.append(f"{j['m']} x {j['v']} (ogol {j['data']}, RSSSF {r['data']})")
            j["data_ogol"], j["data"] = j["data"], r["data"]
            mudou += 1
        elif dif == 0:
            iguais += 1
        else:
            outra += 1
    ocorr.append(f"data dos {len(alvo)} jogos do ogol com a hora desconhecida, pela RSSSF: {mudou} ficam com o dia seguinte, "
                 f"o da RSSSF" + (f" (ex.: {'; '.join(ex)})" if ex else "") + f"; {iguais} com a mesma data nas duas"
                 + (f"; {outra} com outra diferença (fica a do ogol)" if outra else "")
                 + (f"; {sem} sem o jogo com a data exata na RSSSF (fica a do ogol, que pode estar 1 dia antes)" if sem else ""))


# ------------------------------------------------------------------ artilheiros
# clube da lista de artilheiros da RSSSF que o cadastro não reconhece sozinho: nome -> chave
ARTILHEIROS_CLUBE: dict[str, str] = {"Celtnieks": "Dinaburg", "Venta/Ventspils": "Ventspils",
                                     "Daugava Daugavpils": "Daugava Daugavpils", "Liepaja": "Liepāja",
                                     "FC Riga": "Riga FC", "FC Riga/Rigas FS": "Riga FC", "Rigas FS": "RFS",
                                     "Spartaks Jurmala": "Spartaks Jūrmala"}


def artilheiros(ocorr) -> list[dict]:
    """lettops.html (RSSSF), de 1991 a 2025: "1992 Vjaceslavs Zevnerovics  (VEF Riga)             19"; os empates nas
    linhas seguintes, sem o ano; por dois clubes ("FC Riga/Rigas FS"), o primeiro."""
    txt = texto_rsssf(DADOS / "rsssf" / "lettops.html")
    res, t = [], None
    for l in txt.split("\n"):
        m = re.match(r"^(\d{4})?\s+(\S.*?)\s+\((.*?)\)\s+(\d+)\s*$", l)
        if not m:
            continue
        if m.group(1):
            t = m.group(1) if m.group(1) in TEMPORADAS_ORDEM else None
        if t is None:
            continue
        jogador, clube_txt = m.group(2).strip(), m.group(3).strip()
        if "/" in clube_txt and clube_txt not in ARTILHEIROS_CLUBE:
            ocorr[t].append(f"artilheiro por dois clubes na temporada ({clube_txt}): fica o primeiro")
        c = ARTILHEIROS_CLUBE.get(clube_txt) or nome_rs_1(re.split(r"\s*/\s*", clube_txt)[0], t)
        if c is None:
            ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da RSSSF: {jogador} ({clube_txt})")
        res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(jogador, jogador),
                    "clube": clubes.exibicao(c) if c else None, "gols": int(m.group(4)),
                    "fonte": "RSSSF (tablesl/lettops.html)"})
    return res


# ------------------------------------------------------------------ principal
def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    camp_rs = campeoes_rsssf()
    fd = football_data()
    espn = carregar_espn()
    nomes = defaultdict(lambda: defaultdict(set))
    ocorr = defaultdict(list)
    tab = defaultdict(list)
    linhas_rel, criterios = [], {}

    wikis = {t: ler_wiki(t) for t in LIGA}
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if t >= OGOL_DESDE and (DADOS / "ogol" / f"lva1_{t}.json").exists()}
    ogol = {t: js for t, js in ogol.items() if js}   # (as edições vazias do ogol: 2000/01 a 2002/03)
    # clube que o ogol junta num código e a Wikipédia separa (Innsbruck, Klagenfurt): o membro da família que está nas
    # tabelas da temporada
    for t, js in ogol.items():
        cs = clubes_de.get(t, set())
        for j in js:
            for k in ("m", "v"):
                if cs and j[k] not in cs:
                    alt = [c for c in clubes.familia(j[k]) if c in cs]
                    if len(alt) == 1:
                        j[k] = alt[0]
    if PROXIMA in ogol:
        clubes_de[PROXIMA] = {c for j in ogol[PROXIMA] for c in (j["m"], j["v"])}
    for t, lista in EXTRAS_OGOL.items():
        for d, m, v, gm, gv, fase, obs, fonte in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": None, "regular": False,
                            "fase_fixa": fase})

    mapa_espn = votar_espn(ogol, espn)
    for t in RODADA_DA_RSSSF:   # (2005-2007: a rodada do ogol não vai além da 12ª; a da RSSSF, pelo par e pelo placar)
        rodadas_pela_rsssf(t, ogol[t], clubes_de[t], ocorr[t])

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        if t in LINK_TEMPORADA_MOTIVO:
            ocorr[t].append(f"link corrigido: {LINK_TEMPORADA_MOTIVO[t]}")
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in NOME_TEMPORADA.items() if t_ == t)
        if t in CAMPEAO_DECLARADO:
            ocorr[t].append(CAMPEAO_DECLARADO[t])
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in OGOL_CLUBE_ERRADO.items() if t_ == t)
        ocorr[t].extend(OGOL_AVISOS.get(t, []))
        if MEIA_NOITE_OGOL.get(t):   # (PE-T1: hora_ogol)
            js_ = MEIA_NOITE_OGOL[t]
            ocorr[t].append(f"{len(js_)} jogo{'s' if len(js_) > 1 else ''} do ogol com a hora que ele põe quando não a tem "
                            f"(a meia-noite da Europa vista de Brasília, ou uma hora que passa da meia-noite na hora local), "
                            f"sem hora: " + "; ".join(js_[:5]) + (f"; e mais {len(js_) - 5}" if len(js_) > 5 else ""))
        W = wikis[t]
        pts = pontos(t)
        if t in MATRIZ_COM_DATAS_OGOL:
            # fases que o ogol não separa (a rodada recomeça em "R1" na 2ª fase): base na matriz da Wikipédia, que separa as
            # fases; data e hora do ogol, pelo par e pelo placar (um jogo só)
            est = liga_wiki_fases(t, W, pts, ocorr[t])
            usados_og: set = set()
            for j in est["jogos"]:
                if t in OGOL_SO_1A_FASE and j["fase"] != "Fase regular":
                    continue   # (2008: o ogol só tem a 1ª fase; os grupos finais ficam com as datas da RSSSF)
                cand = [o for o in ogol.get(t, []) if (o["m"], o["v"], o["gm"], o["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])
                        and id(o) not in usados_og]
                if len(cand) == 1:
                    usados_og.add(id(cand[0]))
                    j["data"], j["hora"] = cand[0]["data"], cand[0]["hora"]
                    j["fonte"], j["fonte_id"] = "Wikipédia (matriz) + ogol", cand[0]["fonte_id"]
            sem_d = [j for j in est["jogos"] if not j["data"]]
            if sem_d:
                ocorr[t].append(f"{len(sem_d)} jogos da matriz sem um jogo do ogol com o mesmo par e placar: ficam sem data "
                                f"(ex.: {sem_d[0]['m']} x {sem_d[0]['v']} {sem_d[0]['gm']}-{sem_d[0]['gv']})")
        elif t in ogol:
            # jogos que o ogol não tem e o football-data tem (grupos de classificação de 2016/17): entram pelo football-data
            for x in fd.get(t, []) if t in COMPLETA_FD else []:
                if x["m"] is None or x["v"] is None:
                    continue
                d = date.fromisoformat(x["data"])
                if any((j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] and
                       abs((date.fromisoformat(j["data"]) - d).days) <= 2 for j in ogol[t]):
                    continue
                ogol[t].append({"data": x["data"], "hora": None, "m": x["m"], "v": x["v"], "nm": x["nm"], "nv": x["nv"],
                                "gm": x["gm"], "gv": x["gv"], "rodada": None, "fonte": "football-data", "fonte_id": None,
                                "ogol": {"fase": "", "resultado": "", "id": None}, "fase": "Liga", "grupo": None,
                                "especial": None, "obs": "jogo que o ogol não tem: placar e data do football-data", "pen": None})
                ocorr[t].append(f"{x['m']} x {x['v']} ({x['data']}): o ogol não tem o jogo; entra {x['gm']}-{x['gv']} pelo "
                                f"football-data")
            for j in ogol[t]:
                for lado in ("m", "v"):
                    nomes[j[lado]][f"ogol:{j['n' + lado]}"].add(t)
            est = liga_ogol(t, W, ogol[t], ocorr[t])
        else:
            est = (liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(
                t, W, pts, ocorr[t])
        if t in FASE_NACIONAL:   # depois da liga de Budapeste: os jogos da fase nacional, fora da tabela
            est["jogos"] = list(est["jogos"])   # a lista da liga (a da conferência) fica sem eles
            for fase, m, v, gm, gv, obs in FASE_NACIONAL[t]:
                est["jogos"].append({"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": fase, "grupo": None,
                                     "rodada": None, "data": None, "hora": None, "fonte": "RSSSF", "fonte_id": None,
                                     "especial": None, "pen": None,
                                     "obs": "; ".join(x for x in (obs, "sem data; mando não informado (a ordem é a da "
                                                                       "RSSSF)") if x)})
            # a classificação é só a da liga de Budapeste: os clubes do interior jogaram só a fase nacional, uma fase à parte
            # (D-72, HUN1-013)
            est["formato"] += ("; depois, a fase nacional contra os campeões do interior (RSSSF), uma fase à parte, fora "
                               "dos números da liga")
            est["fonte_ordem"] = "Wikipédia (ordem oficial da liga de Budapeste)"
        if t in DESEMPATE_TITULO:   # o jogo extra pelo título (1992), fora da tabela da liga
            m_, v_, gm_, gv_, obs_ = DESEMPATE_TITULO[t]
            est["jogos"] = list(est["jogos"])
            est["jogos"].append({"m": m_, "v": v_, "nm": m_, "nv": v_, "gm": gm_, "gv": gv_, "fase": "Desempate", "grupo": None,
                                 "rodada": None, "data": None, "hora": None, "fonte": "RSSSF", "fonte_id": None,
                                 "especial": None, "pen": None, "obs": obs_})
            est["formato"] += "; desempate pelo título em jogo extra"
            ocorr[t].append(f"{m_} {gm_}-{gv_} {v_}: jogo extra pelo título ({obs_})")
        etapas, jogos = est["etapas"], est["jogos"]
        era_ogol = est["ogol"]
        unica = len(etapas) == 1
        # tabela da RSSSF (a página da temporada) para conferir a da Wikipédia, casada pelo nome e, no que sobrar, pelos
        # números; nunca pela posição (CL4-037: em 2019/20 a posição trocava LASK e Red Bull Salzburg)
        # (cada fase com a tabela da RSSSF do mesmo tamanho que casa: os dois grupos; a fase regular, o play-off e o
        # play-out desde 2015/16)
        livres = tabelas_rsssf(t)   # a RSSSF tem a tabela de todas as temporadas (roemhist e as páginas de temporada)
        url_rs = (pagina_rsssf(t) or ("", ""))[1]
        e0_ = max(etapas, key=lambda e: len(e["tb"]["ativos"]), default=None)
        for e_ in sorted(etapas, key=lambda e: -len(e["tb"]["ativos"])):
            if e_["rs"] or e_["sem_jogos"]:
                continue
            faltam = []
            # (as tabelas que casam pelo nome: a de números mais iguais aos da Wikipédia. Nos anos da IA e da IB, o outono e
            # a primavera têm quase os mesmos clubes)
            casadas = []
            for k_, tr in enumerate(livres):
                if len(tr) != len(e_["tb"]["ativos"]):
                    continue
                f_ = []
                ok = casar_tabela.casar(tr, e_["tb"]["ativos"],
                                        lambda n: set(clubes.familia(nome_rs_1(n, t))) if nome_rs_1(n, t) else set(),
                                        lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], f_)
                if ok:
                    pw_ = {y["clube"]: pub_wiki(y, pts)[1:6] for y in e_["tb"]["ativos"]}
                    casadas.append((-sum(pub_rs(x)[1:6] == pw_.get(x["clube"]) for x in ok), k_, ok))
                faltam = faltam or f_
            if casadas:
                _, k_, ok = min(casadas, key=lambda c_: c_[:2])
                e_["rs"], e_["fonte_rs"] = ok, url_rs
                livres.pop(k_)
            if not e_["rs"] and e_ is e0_:
                ocorr[t].append("tabela da RSSSF sem casar com a da Wikipédia pelo nome nem pelos números (não conferida)"
                                + (f": {', '.join(faltam)}" if faltam else ""))
        mz_w = defaultdict(list)
        pen_w = {}
        for b in W["blocos"]:
            for w in b["jogos"]:
                mz_w[(w["m"], w["v"])].append((w["gm"], w["gv"]))
                if w["pen"]:
                    pen_w[(w["m"], w["v"])] = w["pen"]

        if era_ogol:
            e0 = etapas[0]
            # ---- decididos fora de campo (sem placar no ogol): placar da matriz da Wikipédia
            nao_jogados = []
            for j in jogos:
                chave_d = (t, j["m"], j["v"], j["data"]) if (t, j["m"], j["v"], j["data"]) in DECIDIDOS else (t, j["m"], j["v"])
                if chave_d in DECIDIDOS and len(chave_d) == 4 and not j.get("especial"):
                    j["gm"], j["gv"], motivo = DECIDIDOS[chave_d]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
                    continue
                if j["gm"] is not None or (t, j["m"], j["v"], j["data"]) in MESA or j.get("especial") == "n/p":
                    continue   # (o anulado do clube excluído fica sem placar: ANULADOS_OGOL)
                if (t, j["m"], j["v"]) in DECIDIDOS:
                    j["gm"], j["gv"], motivo = DECIDIDOS[(t, j["m"], j["v"])]
                    j["especial"], j["obs"] = "awd", f"resultado decidido fora de campo: {motivo}"
                    continue
                # a matriz da fase do jogo (todos os blocos dela: 1-18 e 19-36 na liga de 10), sem o placar dos outros
                # jogos do mesmo par nessa fase
                e_j = next((e for e in etapas if j in e["jogos"]), etapas[0])
                cs_e = {x["clube"] for x in e_j["tb"]["ativos"]}
                cand = [(w["gm"], w["gv"]) for b in blocos_da(W, cs_e) for w in b["jogos"]
                        if (w["m"], w["v"]) == (j["m"], j["v"])] or list(mz_w.get((j["m"], j["v"]), []))
                for k in e_j["jogos"]:
                    if k is not j and (k["m"], k["v"]) == (j["m"], j["v"]) and k["gm"] is not None and (k["gm"], k["gv"]) in cand:
                        cand.remove((k["gm"], k["gv"]))
                if not cand and j["ogol"]["resultado"] == "ANU":   # não jogado e fora das tabelas (2014/15)
                    nao_jogados.append(j)
                    continue
                if not cand:
                    raise SystemExit(f"{t}: jogo sem placar no ogol ({j['ogol']['resultado']}) e sem a matriz da Wikipédia: "
                                     f"{j['m']} x {j['v']} ({j['data']})")
                j["gm"], j["gv"] = cand[0]
                j["especial"] = "awd"
                j["obs"] = (f"resultado decidido fora de campo (no ogol: \"{j['ogol']['resultado']}\", sem placar); placar "
                            f"oficial pela matriz da Wikipédia")
                w_ = next((w for b in blocos_da(W, cs_e) for w in b["jogos"]
                           if (w["m"], w["v"], w["gm"], w["gv"]) == (j["m"], j["v"], j["gm"], j["gv"])), None)
                if w_:   # a nota da matriz e o W.O. sem gols ("+/-")
                    marca_matriz(j, w_)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): {j['ogol']['resultado']} no ogol; fica {j['gm']}-{j['gv']} "
                                f"pela matriz da Wikipédia")
            for j in nao_jogados:   # "ANU" sem o jogo na matriz nem nas tabelas: não houve
                jogos.remove(j)
                for e in etapas:
                    if j in e["jogos"]:
                        e["jogos"].remove(j)
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}, rodada {j['rodada']}): \"ANU\" no ogol, sem o jogo na matriz "
                                f"da Wikipédia e nas tabelas (não jogado nem contado): fora do pacote")
            for j in jogos:
                mesa = MESA.get((t, j["m"], j["v"], j["data"]))
                if mesa:
                    venc, cm, cv, motivo = mesa
                    j["campo"] = (cm, cv)
                    j["gm"], j["gv"] = (3, 0) if venc == j["m"] else (0, 3)
                    j["especial"], j["trocado"] = "awd", True
                    j["obs"] = f"resultado decidido fora de campo: {motivo}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} ({motivo})")
            if t in PENALTIS:
                for j in jogos:
                    if j["gm"] == j["gv"] and (j["m"], j["v"]) in pen_w:
                        j["pen"] = pen_w[(j["m"], j["v"])]
                sem = [j for j in jogos if j["gm"] == j["gv"] and not j["pen"]]
                pk = {x["clube"]: x["pk"][0] or 0 for x in e0["tb"]["ativos"] if x["pk"]}
                feitas = Counter(j["m"] if j["pen"][0] > j["pen"][1] else j["v"] for j in jogos if j["pen"])
                for j in sem:   # o vencedor pela contagem de vitórias nos pênaltis da tabela
                    falta_m, falta_v = pk.get(j["m"], 0) - feitas[j["m"]], pk.get(j["v"], 0) - feitas[j["v"]]
                    if (falta_m, falta_v) in ((1, 0), (0, 1)) and sum(1 for k in sem if j["m"] in (k["m"], k["v"])) == 1:
                        j["pen_venc"] = j["m"] if falta_m else j["v"]
                        j["obs"] = (f"empate; {j['pen_venc']} venceu nos pênaltis (pela contagem da tabela da Wikipédia; o "
                                    f"placar dos pênaltis não está nas fontes)")
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): empate sem os pênaltis na matriz da Wikipédia; "
                                        f"{j['pen_venc']} venceu, pela contagem da tabela")
                    else:
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): empate sem os pênaltis na matriz da Wikipédia")
            for m, v, fase, motivo in DERROTA_DOIS.get(t, []):
                e_ = next(e for e in etapas if e["fase"] == fase)
                j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": fase, "grupo": None, "rodada": None,
                     "data": None, "hora": None, "fonte": "Wikipédia (tabela)", "fonte_id": None, "especial": "awd", "pen": None,
                     "obs": f"derrota para os dois: {motivo}", "dois": True}
                e_["jogos"].append(j)
                jogos.append(j)
                ocorr[t].append(f"{m} x {v}: derrota para os dois ({motivo})")
            mz_reg = defaultdict(list)
            for e in etapas:
                blocos_e = blocos_da(W, {x["clube"] for x in e["tb"]["ativos"]})
                for w in (w for b in blocos_e for w in b["jogos"]):
                    if e is e0:
                        mz_reg[(w["m"], w["v"])].append((w["gm"], w["gv"]))
                    if not (w["nota"] and re.search(r"(?i)awarded|walk ?over|forfeit", w["nota"])):
                        continue
                    par = [j for j in e["jogos"] if (j["m"], j["v"]) == (w["m"], w["v"])]
                    if any(j["especial"] and (j["gm"], j["gv"]) == (w["gm"], w["gv"]) for j in par):
                        continue   # já resolvido (jogo sem placar no ogol)
                    cand = [j for j in par if not j["especial"]]
                    orig = re.search(r"(?i)original (?:result|score)(?: was)?:?\s*(\d+)\s*[–-]\s*(\d+)", w["nota"])
                    if len(cand) > 1 and orig:   # o jogo do par com o placar de campo da nota
                        cand = [j for j in cand if (j["gm"], j["gv"]) == (int(orig.group(1)), int(orig.group(2)))]
                    if len(cand) != 1:
                        continue
                    j = cand[0]
                    if (j["gm"], j["gv"]) != (w["gm"], w["gv"]):
                        ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {w['gm']}-{w['gv']}, decidido fora de campo "
                                        f"(nota da matriz da Wikipédia); o ogol dá {j['gm']}-{j['gv']}")
                    j["gm"], j["gv"], j["especial"] = w["gm"], w["gv"], "awd"
                    j["obs"] = "resultado decidido fora de campo pela federação (nota da matriz da Wikipédia)"
            if not mz_reg:
                mz_reg = mz_w
            # trava (do isr-1): as trocas pela matriz (mando, placar, W.O.) só ficam se melhoram a conferência da temporada
            # inteira com a tabela da Wikipédia (a matriz de três e quatro turnos confunde o casamento jogo a jogo)
            CAMPOS_ = ("m", "v", "nm", "nv", "gm", "gv", "especial", "obs", "campo", "trocado")
            foto_ = [(j, {k: j.get(k) for k in CAMPOS_}) for j in jogos]
            n_oc_ = len(ocorr[t])
            pub_e0_ = {x["clube"]: pub_wiki(x, pts)[:6] for x in e0["tb"]["ativos"]}

            def dist_total_():
                c_ = calcular(e0["jogos"], pts)
                return sum(abs(c_[c][q] - v[q]) for c, v in pub_e0_.items() for q in range(6))
            d_ogol_ = dist_total_()
            # ---- mando trocado pelo ogol (HUN1-007): o jogo do ogol que não está na matriz da Wikipédia e cujo par invertido
            # está, com os mesmos gols de cada clube (ou o mesmo placar escrito), fica com o mando da matriz
            for par in sorted({frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"}, key=sorted):   # (ordem fixa)
                js_par = [j for j in jogos if j["fonte"] == "ogol" and j["fase"] in ("Liga", "Fase regular") and not j["especial"]
                          and frozenset((j["m"], j["v"])) == par and j["gm"] is not None and not j.get("mando_certo")]
                if len(par) != 2 or not js_par:
                    continue
                a_, b_ = sorted(par)
                mz_p = Counter((m, v, gm, gv) for m, v in ((a_, b_), (b_, a_)) for gm, gv in mz_reg.get((m, v), []))
                og_p = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in js_par)
                if og_p == mz_p or sum(og_p.values()) != sum(mz_p.values()):
                    continue
                for j in js_par:
                    sobra_og, falta_og = og_p - mz_p, mz_p - og_p
                    k = (j["m"], j["v"], j["gm"], j["gv"])
                    if not sobra_og[k]:
                        continue
                    for novo, como in (((j["v"], j["m"], j["gv"], j["gm"]), "mando"),
                                       ((j["v"], j["m"], j["gm"], j["gv"]), "mando e placar")):
                        if falta_og[novo]:
                            og_p[k] -= 1
                            og_p[novo] += 1
                            j["obs"] = "; ".join(x for x in (j["obs"], f"{como} da matriz da Wikipédia (o par invertido, com o "
                                                             f"mesmo placar); o ogol dá {j['m']} {j['gm']}-{j['gv']} {j['v']}") if x)
                            ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {novo[0]} {novo[2]}-{novo[3]} {novo[1]} "
                                            f"({como} da matriz da Wikipédia); o ogol dá {j['m']} {j['gm']}-{j['gv']} {j['v']}")
                            j["m"], j["v"], j["gm"], j["gv"] = novo
                            j["nm"], j["nv"] = j["nv"], j["nm"]
                            j["trocado"] = True
                            break
            # ---- RSSSF: tabela e jogos da página da temporada (desde 1998)
            # (os nomes curtos da RSSSF, entre os clubes da temporada: nome_rs_curto; só os de um clube só)
            cs_rs = {x["clube"] for e_ in etapas for x in e_["tb"]["ativos"]}
            rs_jogos = []
            for r in rodadas_rsssf(t):
                a_, b_ = nome_rs_curto(r["a"], cs_rs, t), nome_rs_curto(r["b"], cs_rs, t)
                if len(a_) == 1 and len(b_) == 1:
                    rs_jogos.append({"cm": a_.pop(), "cv": b_.pop(), "gm": r["gm"], "gv": r["gv"], "m": r["a"], "v": r["b"]})
            if rs_jogos:
                pares = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in jogos)
                iguais = sum(1 for x in rs_jogos if pares[(x["cm"], x["cv"], x["gm"], x["gv"])])
                if iguais < 0.9 * len(rs_jogos):
                    ocorr[t].append(f"jogos da página da RSSSF fora da conferência: só {iguais} de {len(rs_jogos)} batem com o "
                                    f"ogol (a página mistura outras competições ou a leitura falhou)")
                    rs_jogos = []
            # ---- ogol x matriz da Wikipédia: placar diferente; fica a matriz quando fecha melhor com as tabelas ou, empatada,
            # quando o football-data ou a RSSSF concordam com ela
            fd_idx = defaultdict(list)
            for x in fd.get(t, []):
                fd_idx[(x["m"], x["v"])].append((x["gm"], x["gv"]))
            rs_idx = defaultdict(list)
            for x in rs_jogos:
                rs_idx[(x["cm"], x["cv"])].append((x["gm"], x["gv"]))
            pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e0["tb"]["ativos"]}]
            if e0["rs"]:
                pubs.append({x["clube"]: pub_rs(x)[:6] for x in e0["rs"]})

            def distancia(cs, qs=range(6)):
                c_ = calcular(e0["jogos"], pts)
                return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs if c in p_ for q in qs)
            difs = defaultdict(list)
            mudados = []
            for j in jogos:
                pl = mz_reg.get((j["m"], j["v"]))
                if not (j["fase"] in ("Liga", "Fase regular") and j["fonte"] == "ogol" and not j["especial"] and pl
                        and (j["gm"], j["gv"]) not in pl):
                    continue
                if str(j["ogol"]["id"]) in PLACAR_OGOL_CERTO:   # (o placar do ogol, que a RSSSF confirma)
                    j["obs"] = "; ".join(x for x in (j["obs"], PLACAR_OGOL_CERTO[str(j["ogol"]["id"])]) if x)
                    continue
                if len(pl) == 1:
                    j["_mz"] = pl[0]
                else:   # liga de três turnos (2 jogos do par na matriz): só quando sobra um placar de cada lado
                    og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"])
                                 and k["fase"] == j["fase"])
                    falta, sobra = Counter(pl) - og, og - Counter(pl)
                    if sum(falta.values()) != 1 or sum(sobra.values()) != 1:
                        continue
                    j["_mz"] = next(iter(falta))
                difs[frozenset((j["m"], j["v"]))].append(j)
            # (duas passadas: a troca de um par pode depender da de outro, como o Partizan com o OFK e com o Radnički Niš
            # em 1999/00)
            for _passada in range(2):
                for par, js in difs.items():
                    for grupo_js in ([js] if len(js) > 1 else []) + [[j] for j in js]:
                        if any(j.get("trocado") for j in grupo_js):
                            continue
                        antes = distancia(tuple(par))
                        antes_res = distancia(tuple(par), (1, 2, 3))
                        velhos = [(j["gm"], j["gv"]) for j in grupo_js]
                        for j in grupo_js:
                            j["gm"], j["gv"] = j["_mz"]
                        d = distancia(tuple(par))
                        # W.O. dos primeiros anos: o ogol dá 3-0 e a matriz o placar de campo; as tabelas contam os gols de campo
                        # e a vitória dada pela federação. Fica o 3-0 (o resultado que vale), com o placar de campo na observação
                        if all(vp in ((3, 0), (0, 3)) for vp in velhos) and antes_res < distancia(tuple(par), (1, 2, 3)):
                            campos = [(j["gm"], j["gv"]) for j in grupo_js]
                            for j, vp, campo in zip(grupo_js, velhos, campos):
                                j["gm"], j["gv"], j["especial"], j["trocado"], j["campo"] = vp[0], vp[1], "awd", True, campo
                            # os gols das tabelas: os de campo (W.O. dos primeiros anos) ou os do 3-0 (placar de campo)
                            com_campo = distancia(tuple(par), (4, 5))
                            for j in grupo_js:
                                j["campo"] = None
                            usa_campo = com_campo < distancia(tuple(par), (4, 5))
                            if not usa_campo:
                                # as tabelas contam os gols do 3-0: é o placar de campo, e a matriz está errada (1960/61
                                # Schwechat 3-0 LASK, 1924/25 Hakoah 3-0 Amateure, pela RSSSF); W.O. assim vai em DECIDIDOS
                                for j, vp, campo in zip(grupo_js, velhos, campos):
                                    j["especial"] = None
                                    j["obs"] = f"placar do ogol, que fecha com as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}"
                                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {vp[0]}-{vp[1]} (ogol), que fecha com "
                                                    f"as tabelas; a matriz da Wikipédia dá {campo[0]}-{campo[1]}")
                                continue
                            for j, vp, campo in zip(grupo_js, velhos, campos):
                                j["campo"] = campo
                                j["obs"] = (f"resultado decidido fora de campo ({vp[0]}-{vp[1]} no ogol); placar de campo "
                                            f"{campo[0]}-{campo[1]} pela matriz da Wikipédia, cujos gols as tabelas contam")
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {vp[0]}-{vp[1]} (W.O., ogol), que fecha "
                                                f"os resultados com as tabelas; placar de campo {campo[0]}-{campo[1]} pela matriz; "
                                                f"as tabelas contam os gols de campo")
                            continue
                        vts = [[f for f, ok in (("football-data", (j["gm"], j["gv"]) in fd_idx.get((j["m"], j["v"]), [])),
                                                ("RSSSF", (j["gm"], j["gv"]) in rs_idx.get((j["m"], j["v"]), []))) if ok]
                               for j in grupo_js]
                        if d < antes or (d == antes and all(vts)):
                            for j, vp, vt in zip(grupo_js, velhos, vts):
                                j["trocado"] = True
                                art_ = {"football-data": "ao football-data", "RSSSF": "à RSSSF"}
                                txt = f" (igual {' e '.join(art_[f] for f in vt)})" if vt else ""
                                j["obs"] = f"placar da matriz da Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['gm']}-{j['gv']} pela matriz da "
                                                f"Wikipédia{txt}; o ogol dá {vp[0]}-{vp[1]}"
                                                + (", que fecha pior com as tabelas" if d < antes else ""))
                                mudados.append((j, vp, ocorr[t][-1], bool(vt)))
                        else:
                            for j, vp in zip(grupo_js, velhos):
                                j["gm"], j["gv"] = vp
            # a troca vista par a par depende da ordem (2006/07: o Pandurii 2-0 Gloria Bistrița da matriz só parecia melhor
            # antes de os jogos do Gloria com o Argeș mudarem): volta ao ogol a troca que, com todas feitas, fecha pior
            for j, vp, txt_oc, com_voto in mudados:
                if com_voto:
                    continue
                antes = distancia((j["m"], j["v"]))
                mz_ = (j["gm"], j["gv"])
                j["gm"], j["gv"] = vp
                if distancia((j["m"], j["v"])) < antes:
                    j["trocado"], j["obs"] = False, None
                    ocorr[t].remove(txt_oc)
                else:
                    j["gm"], j["gv"] = mz_
            # ---- W.O. sem os gols (até 2004/05): as tabelas contam a vitória dada pela federação, mas não os gols do 3-0. O
            # ogol dá o placar de campo (0-0, 2-1) ou o 3-0; a matriz da Wikipédia, o 3-0. Fica o 3-0, sem os gols nas
            # tabelas, quando os dois clubes passam a fechar melhor com elas
            for j in jogos:
                if j["fase"] not in ("Liga", "Fase regular") or j.get("campo"):
                    continue
                pl = mz_reg.get((j["m"], j["v"]), [])
                wo = [x for x in pl if x in ((3, 0), (0, 3))]
                if not ((j["especial"] == "awd" and (j["gm"], j["gv"]) in ((3, 0), (0, 3))) or
                        (not j["especial"] and wo and (j["gm"], j["gv"]) not in pl) or
                        (j.get("trocado") and (j["gm"], j["gv"]) in wo)):   # (já com o placar da matriz: 1993/94)
                    continue
                antes = distancia((j["m"], j["v"]))
                velho = (j["gm"], j["gv"], j["especial"], j["obs"])
                if not j["especial"]:
                    j["gm"], j["gv"] = wo[0]
                j["campo"] = (0, 0)
                if distancia((j["m"], j["v"])) < antes:
                    venc = j["m"] if j["gm"] > j["gv"] else j["v"]
                    era = f"; o ogol dá {velho[0]}-{velho[1]}" if not velho[2] else ""
                    j["especial"], j["trocado"] = "awd", True
                    j["obs"] = (f"W.O.: vitória dada ao {venc} ({j['gm']}-{j['gv']} na matriz da Wikipédia), sem os gols nas "
                                f"tabelas da Wikipédia e da RSSSF{era}")
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): W.O., fica {j['gm']}-{j['gv']} sem os gols nas tabelas"
                                    + era)
                else:
                    j["gm"], j["gv"], j["especial"], j["obs"] = velho
                    j["campo"] = None
            if dist_total_() >= d_ogol_ and len(ocorr[t]) > n_oc_:
                for j, f_ in foto_:
                    j.update(f_)
                del ocorr[t][n_oc_:]
                ocorr[t].append("as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela "
                                "dela: ficam os placares do ogol")
            # W.O. pelas notas da RSSSF: o ogol já traz o placar dado pela federação; aqui o jogo ganha a marca e a nota
            for a, b, nota in awd_rsssf(t, cs_rs):
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j["fonte"] == "ogol"]
                aw = re.search(r"awarded (\d+)[-:](\d+)", nota)
                if len(cand) > 1 and aw:
                    cand = [j for j in cand if (j["gm"], j["gv"]) == (int(aw.group(1)), int(aw.group(2)))]
                if any(j["especial"] == "awd" for j in cand):   # (já resolvido: sem placar no ogol, ou DECIDIDOS)
                    continue
                if len(cand) != 1:
                    ocorr[t].append(f"nota de W.O. da RSSSF sem um jogo do ogol: {sorted(a)} x {sorted(b)} [{nota}]")
                    continue
                j = cand[0]
                if not j["especial"]:
                    j["especial"] = "awd"
                    j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"resultado decidido fora de campo (RSSSF: \"{nota}\")"
            for j in jogos:
                if j.get("data_ano"):
                    quais = f"da rodada {j['rodada']}" if j["rodada"] else "da mesma fase (o ogol não dá a rodada)"
                    ocorr[t].append(f"{j['m']} x {j['v']}: o ogol dá {j['data_ano']} (fora da temporada); fica {j['data']}, o "
                                    f"mesmo dia e mês no ano da temporada (perto dos outros jogos {quais})")
            ano_rs = [j for j in jogos if j.get("data_ogol")]
            if ano_rs:
                ocorr[t].append(f"{len(ano_rs)} datas do ogol com o ano errado, corrigidas pela RSSSF (mesmo dia e mês; ex.: "
                                f"{ano_rs[0]['m']} x {ano_rs[0]['v']}, {ano_rs[0]['data_ogol']} -> {ano_rs[0]['data']})")
            outra = [j for j in jogos if j.get("data_rs")]
            if outra:
                ocorr[t].append(f"{len(outra)} datas do ogol diferentes da RSSSF (ficam as do ogol: a RSSSF às vezes dá a data "
                                f"da rodada; ex.: {outra[0]['m']} x {outra[0]['v']}, ogol {outra[0]['data']}, RSSSF "
                                f"{outra[0]['data_rs']})")
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]
                        and j["fonte"] == "ogol" and not j["especial"] and (j["gm"], j["gv"]) != (x["gm"], x["gv"])]
                if len(cand) != 1:
                    continue
                j = cand[0]
                # o par com os mesmos placares nas duas fontes, só em outra data (o ogol trocou as datas): fica o ogol
                par_og = Counter((k["gm"], k["gv"]) for k in jogos if (k["m"], k["v"]) == (j["m"], j["v"]) and k["fase"] == j["fase"])
                par_fd = Counter((y["gm"], y["gv"]) for y in fd.get(t, []) if (y["m"], y["v"]) == (j["m"], j["v"]))
                if par_og == par_fd:
                    continue
                vt = [f for f, ok in (("RSSSF", (x["gm"], x["gv"]) in rs_idx.get((j["m"], j["v"]), [])),
                                      ("matriz da Wikipédia", (x["gm"], x["gv"]) in mz_w.get((j["m"], j["v"]), []))) if ok]
                if vt:
                    velho = (j["gm"], j["gv"])
                    j["gm"], j["gv"] = x["gm"], x["gv"]
                    j["obs"] = f"placar do football-data (igual à {' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}"
                    ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): fica {x['gm']}-{x['gv']} pelo football-data (igual à "
                                    f"{' e à '.join(vt)}); o ogol dá {velho[0]}-{velho[1]}")
            novos = []   # (jogo, fase) que entram pela matriz: depois, o teste do W.O. sem os gols
            for e in etapas[1:]:
                cs = {x["clube"] for x in e["tb"]["ativos"]}
                bloco = next((b for b in W["blocos"] if b["clubes"] == cs), None)
                if bloco is None:
                    continue
                tem_e = Counter((j["m"], j["v"]) for j in e["jogos"])
                # turno único (o play-out desde 2020/21: 9 jogos de cada um entre 10): a matriz mostra o jogo nas duas
                # casas; basta o jogo num sentido
                unico = all(pub_wiki(x, pts)[0] == len(cs) - 1 for x in e["tb"]["ativos"])
                tem_par_e = Counter(frozenset((j["m"], j["v"])) for j in e["jogos"])
                for w in bloco["jogos"]:
                    if tem_e[(w["m"], w["v"])]:
                        tem_e[(w["m"], w["v"])] -= 1
                        continue
                    if unico and tem_par_e[frozenset((w["m"], w["v"]))]:
                        continue
                    j = {"m": w["m"], "v": w["v"], "nm": w["nm"], "nv": w["nv"], "gm": w["gm"], "gv": w["gv"], "fase": e["fase"],
                         "grupo": e["grupo"], "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                         "fonte_id": None, "especial": None, "pen": None,
                         "obs": "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data"}
                    marca_matriz(j, w)
                    e["jogos"].append(j)
                    jogos.append(j)
                    novos.append((j, e))
                    ocorr[t].append(f"{w['m']} x {w['v']} ({e['fase'].lower()}): o ogol não tem o jogo; entra "
                                    f"{w['gm']}-{w['gv']} pela matriz da Wikipédia, sem data")
            # ---- jogos que faltam no ogol: da matriz da Wikipédia, sem data
            anulados_t = []
            tem = Counter((j["m"], j["v"]) for j in jogos)
            tem_par = Counter(frozenset((j["m"], j["v"])) for j in jogos)
            # (o ogol já tem todos os jogos que a tabela publicada conta: a matriz não acrescenta nada, 2001/02)
            n_tab_ = sum(pub_wiki(x, pts)[0] for x in e0["tb"]["ativos"]) // 2
            completo_ = unica and sum(1 for j in e0["jogos"] if j["especial"] != "n/p") >= n_tab_
            for (m, v), pl in ([] if completo_ else mz_w.items()):
                if not unica or not {m, v} <= {x["clube"] for x in e0["tb"]["ativos"]} | {ANULADOS_OGOL.get(t, ("",))[0]}:
                    continue
                if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] in (m, v):
                    continue
                falta = min(len(pl) - tem[(m, v)], len(pl) + len(mz_w.get((v, m), [])) - tem_par[frozenset((m, v))])
                # a matriz com o mesmo jogo duas vezes (2000/01: Dinamo București 4-5 Foresta Fălticeni em duas linhas):
                # cada par se enfrenta tantas vezes quantas a tabela publicada dá
                n_e0 = len(e0["tb"]["ativos"])
                por_par_esp = sum(pub_wiki(x, pts)[0] for x in e0["tb"]["ativos"]) // 2 / (n_e0 * (n_e0 - 1)) if n_e0 > 1 else 1
                if falta > 0 and len(pl) > por_par_esp and tem[(m, v)] >= por_par_esp:
                    ocorr[t].append(f"{m} x {v}: a matriz da Wikipédia tem o jogo repetido ({', '.join(f'{a}-{b}' for a, b in pl)}); "
                                    f"fica o do ogol")
                    continue
                for gm, gv in (pl[len(pl) - falta:] if falta > 0 else []):
                    w = next((w for b in W["blocos"] for w in b["jogos"]
                              if (w["m"], w["v"], w["gm"], w["gv"]) == (m, v, gm, gv)), None)
                    if t in EXCLUIDO_APOS and EXCLUIDO_APOS[t][0] in (m, v):
                        continue   # (os jogos anulados do excluído que o ogol não tem: fora)
                    if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] in (m, v):
                        # resultados anulados (o clube desistiu no meio da temporada): o jogo fica sem placar (n/p), com o
                        # de campo na observação, fora das tabelas
                        j = {"m": m, "v": v, "nm": m, "nv": v, "gm": None, "gv": None, "fase": "Liga", "grupo": None,
                             "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None,
                             "especial": "n/p", "pen": None,
                             "obs": f"jogo anulado ({gm}-{gv} em campo, pela matriz da Wikipédia; sem data): {ANULADOS_OGOL[t][1]}"}
                        jogos.append(j)
                        if e0["jogos"] is not jogos:
                            e0["jogos"].append(j)
                        anulados_t.append(j)
                        continue
                    # o jogo que o ogol tem sem placar ("ANU", "ADI"): a data e a rodada dele
                    anu = next((o for o in SEM_PLACAR_OGOL.get(t, []) if (o["m"], o["v"]) == (m, v)), None)
                    j = {"m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "fase": "Liga", "grupo": None,
                         "rodada": anu["rodada"] if anu else None, "data": anu["data"] if anu else None, "hora": None,
                         "fonte": "Wikipédia (matriz)" + (" + ogol" if anu else ""),
                         "fonte_id": f"ogol:{anu['id']}" if anu else None, "especial": None, "pen": pen_w.get((m, v)),
                         "obs": (f"no ogol, \"{anu['resultado']}\" sem placar: placar da matriz da Wikipédia (que as tabelas "
                                 f"contam), data e rodada do ogol" if anu else
                                 "jogo que o ogol não tem: placar da matriz da Wikipédia, sem data")}
                    if anu:
                        SEM_PLACAR_OGOL[t].remove(anu)
                        j["especial"] = "awd"   # (sem placar no ogol: o resultado foi dado pela federação)
                    if w:
                        marca_matriz(j, w)
                    jogos.append(j)
                    if e0["jogos"] is not jogos:   # (a lista da fase, que a conferência usa)
                        e0["jogos"].append(j)
                    novos.append((j, e0))
                    ocorr[t].append(f"{m} x {v}: " + (f"no ogol, \"{anu['resultado']}\" sem placar ({anu['data']}); entra "
                                                      f"{gm}-{gv} pela matriz da Wikipédia" if anu else
                                                      f"o ogol não tem o jogo; entra {gm}-{gv} pela matriz da Wikipédia, "
                                                      f"sem data"))
            if anulados_t:
                ocorr[t].append(f"{len(anulados_t)} jogos do {ANULADOS_OGOL[t][0]} anulados (n/p, sem placar; o de campo na "
                                f"observação; o ogol não os tem): {ANULADOS_OGOL[t][1]}")

            def dist_fase(e_, cs_):
                c_ = calcular(e_["base"] + e_["jogos"], pts)
                c_so = calcular(e_["jogos"], pts)
                pub_ = {x["clube"]: pub_wiki(x, pts)[:6] for x in e_["tb"]["ativos"]}
                return min(sum(abs(cc[c][q] - pub_[c][q]) for c in cs_ if c in pub_ for q in range(6)) for cc in (c_, c_so))
            # W.O. que entrou pela matriz com o 3-0 (ou sem placar no ogol): sem os gols, quando fecha melhor com a tabela
            for j, e_ in novos:
                if j["especial"] != "awd" or (j["gm"], j["gv"]) not in ((3, 0), (0, 3)) or j.get("campo"):
                    continue
                antes = dist_fase(e_, (j["m"], j["v"]))
                j["campo"] = (0, 0)
                if dist_fase(e_, (j["m"], j["v"])) < antes:
                    j["obs"] += "; sem os gols nas tabelas da Wikipédia e da RSSSF"
                    ocorr[t].append(f"{j['m']} x {j['v']}: W.O., {j['gm']}-{j['gv']} sem os gols nas tabelas")
                else:
                    j["campo"] = None
            # ---- conferência: matriz da Wikipédia, football-data, RSSSF
            por_par = defaultdict(list)
            for j in jogos:
                # (o play-off do título não está na matriz da liga; os anulados ficam sem placar)
                if not j["fase"].startswith("Play-off") and j["especial"] != "n/p":
                    por_par[(j["m"], j["v"])].append((j["gm"], j["gv"]))
            dif = [f"{m} x {v}: ogol {', '.join(f'{a}-{b}' for a, b in sorted(por_par[(m, v)]))}; Wikipédia "
                   f"{', '.join(f'{a}-{b}' for a, b in pl)}" for (m, v), pl in mz_w.items()
                   if por_par.get((m, v)) and (sorted(pl) != sorted(por_par[(m, v)]) if unica else
                                               any(x not in por_par[(m, v)] for x in pl))]
            ocorr[t] += [f"placar diferente na matriz da Wikipédia — {d}" for d in dif[:15]]
            if len(dif) > 15:
                ocorr[t].append(f"... e mais {len(dif) - 15} pares com placar diferente na matriz da Wikipédia")
            for fonte, lista in (("football-data", [(x["m"], x["v"], x["data"], x["gm"], x["gv"], x["nm"], x["nv"]) for x in fd.get(t, [])]),
                                 ("RSSSF", [(x["cm"], x["cv"], None, x["gm"], x["gv"], x["m"], x["v"]) for x in rs_jogos])):
                if not lista:
                    continue
                difs_f = []
                for m, v, data, gm, gv, nm, nv in lista:
                    if m is None or v is None:
                        ocorr[t].append(f"nome do {fonte} sem cadastro: {nm} x {nv}")
                        continue
                    if (gm, gv) not in por_par.get((m, v), []) and por_par.get((m, v)):
                        difs_f.append(f"{m} x {v}{(' (' + data + ')') if data else ''}: ogol "
                                      f"{', '.join(f'{a}-{b}' for a, b in por_par[(m, v)])}, {fonte} {gm}-{gv}")
                ocorr[t] += [f"{fonte} — {d}" for d in difs_f[:10]]
                if len(difs_f) > 10:
                    ocorr[t].append(f"... e mais {len(difs_f) - 10} diferenças com o {fonte}")
            # ---- ESPN (gols e cartões) e football-data (hora), casados pelo par e pela data
            usados = set()
            for x in espn.get(t, []):
                m, v = mapa_espn.get(x["mandante_id"]), mapa_espn.get(x["visitante_id"])
                cand = [j for j in jogos if (j["m"], j["v"]) == (m, v) and id(j) not in usados and j["data"]]
                if not cand:
                    continue
                j = min(cand, key=lambda j: abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days))
                if abs((date.fromisoformat(j["data"]) - date.fromisoformat(x["data"])).days) > 3:
                    continue
                usados.add(id(j))
                j["espn"] = x
                nomes[m][f"espn:{x['mandante']}"].add(t)
                if (x["gm"], x["gv"]) != (j["gm"], j["gv"]) and not j["especial"]:
                    ocorr[t].append(f"placar diferente na ESPN — {m} x {v} ({j['data']}): {j['gm']}-{j['gv']}, ESPN "
                                    f"{x['gm']}-{x['gv']}")
            for x in fd.get(t, []):
                cand = [j for j in jogos if (j["m"], j["v"]) == (x["m"], x["v"]) and j["data"] == x["data"]]
                if cand:
                    cand[0]["fd"] = x
                    nomes[x["m"]][f"football-data:{x['nm']}"].add(t)

        if not era_ogol:
            casar_rsssf(t, etapas, jogos, pts, ocorr[t])   # rodada, data e o 3º placar (1995/96 a 2002/03)
            for e in etapas:
                resolver_wo(e, pts, ocorr[t])
        # ---- matriz da Wikipédia (antes do ogol) com o placar invertido num jogo: inverte só quando, com isso, os dois
        # clubes passam a fechar exatamente com as duas tabelas publicadas (a da Wikipédia e a da RSSSF), que concordam
        # entre si; não há outra fonte jogo a jogo (como no tch-1)
        if not era_ogol:
            # derrota para os dois (nota da matriz "lost by both teams", ou a RSSSF): o jogo fica sem placar, com o de campo
            # na observação, e conta uma derrota para cada, sem gols
            for e in etapas:
                for j in e["jogos"]:
                    k_ = (t, j["m"], j["v"])
                    if not (k_ in MATRIZ_DOIS or re.search(r"(?i)lost by both", j["obs"] or "")):
                        continue
                    if j["gm"] is None and k_ not in MATRIZ_DOIS:   # (sem placar: só o da lista, como o abandonado de 1998/99)
                        continue
                    motivo = MATRIZ_DOIS.get(k_) or "nota da matriz da Wikipédia: " + (j["obs"] or "").split(": ", 1)[-1]
                    campo = f" (em campo {j['gm']}-{j['gv']})" if j["gm"] is not None else ""
                    j["obs"] = f"derrota para os dois{campo}: {motivo}"
                    j["gm"] = j["gv"] = None
                    j.update(dois=True, especial="awd", campo=None)
                    ocorr[t].append(f"{j['m']} x {j['v']}: derrota para os dois ({motivo})")
            # W.O. sem os gols: o 3-0 da matriz que as duas tabelas publicadas contam como vitória sem gols (os dois clubes
            # passam a fechar exatamente com elas quando o jogo fica sem os gols)
            for e in etapas:
                if e["sem_jogos"]:
                    continue
                pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]}]
                if e["rs"]:
                    pubs.append({x["clube"]: pub_rs(x)[:6] for x in e["rs"]})

                def dist_wo(cs_):
                    c_ = calcular(e["jogos"], pts)
                    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs_ if c in p_ for q in range(6))
                for j in e["jogos"]:
                    if (j["gm"], j["gv"]) not in ((3, 0), (0, 3)) or j["especial"] or not dist_wo((j["m"], j["v"])):
                        continue
                    j["campo"] = (0, 0)
                    if dist_wo((j["m"], j["v"])) == 0:
                        venc = j["m"] if j["gm"] else j["v"]
                        j["especial"] = "awd"
                        j["obs"] = "; ".join(x for x in (j["obs"], f"W.O.: vitória dada ao {venc}, sem gols nas tabelas da "
                                                         f"Wikipédia{' e da RSSSF' if e['rs'] else ''} (o 3-0 é o placar "
                                                         f"do pacote para o W.O.)") if x)
                        ocorr[t].append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: W.O. (as tabelas contam a vitória sem os "
                                        f"gols)")
                    else:
                        j["campo"] = None
            for e in etapas:
                if not e["rs"] or e["sem_jogos"]:
                    continue
                pubs = [{x["clube"]: pub_wiki(x, pts)[:6] for x in e["tb"]["ativos"]},
                        {x["clube"]: pub_rs(x)[:6] for x in e["rs"]}]

                def dist_inv(cs_):
                    c_ = calcular(e["jogos"], pts)
                    return sum(abs(c_[c][q] - p_[c][q]) for p_ in pubs for c in cs_ if c in p_ for q in range(6))
                for j in e["jogos"]:
                    if j["gm"] == j["gv"] or j["especial"] or not dist_inv((j["m"], j["v"])):
                        continue
                    j["gm"], j["gv"] = j["gv"], j["gm"]
                    if dist_inv((j["m"], j["v"])) == 0:
                        j["obs"] = "; ".join(x for x in (j["obs"], f"placar invertido: a matriz da Wikipédia dá {j['gv']}-{j['gm']}, "
                                                         f"que não fecha com as tabelas da Wikipédia e da RSSSF") if x)
                        ocorr[t].append(f"{j['m']} x {j['v']}: fica {j['gm']}-{j['gv']}; a matriz da Wikipédia dá "
                                        f"{j['gv']}-{j['gm']} (invertido), que não fecha com as tabelas")
                    else:
                        j["gm"], j["gv"] = j["gv"], j["gm"]

        # ---- tabelas publicadas x jogos, fase a fase
        conferidas = divergentes = 0
        ajuste: dict[str, int] = {}
        punicao: dict[str, int] = {}   # só a da fase regular; nos grupos finais o ajuste é a divisão dos pontos ao meio
        bonus: dict[str, int] = {}     # pontos levados da 1ª fase para a 2ª (2000/01)
        publicados: dict[str, list[int]] = {}
        publicados_liga: dict[str, list[int]] = {}
        for e in etapas:
            tb = e["tb"]
            for x in tb["ativos"]:
                nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                if x["ajuste"] and EXCLUIDO.get(t, ("",))[0] != x["clube"]:   # (o excluído com os jogos anulados: sem ajuste)
                    ajuste[x["clube"]] = x["ajuste"]
                    if t in BONUS and x["ajuste"] > 0:
                        bonus[x["clube"]] = x["ajuste"]
                    # (nos grupos finais, a tabela leva os pontos da fase regular: a punição dela é a total, 2016/17)
                    elif ((not e["fase"].startswith("Grupo") or t not in METADE) and (t, x["clube"]) not in PONTOS_OFICIAIS
                          and (t, x["clube"]) not in PUNICAO_DEVOLVIDA):
                        punicao[x["clube"]] = x["ajuste"]
            for x in e["rs"] or []:
                if x.get("casado_por", "nome") in casar_tabela.APELIDO_OK:   # nome sem casar de fato não vira apelido
                    nomes[x["clube"]][f"rsssf:{x['nome']}"].add(t)
            rot = f" ({e['grupo']})" if e["grupo"] else ""
            if e["sem_jogos"] or est["numeros"] == "publicados":
                for x in tb["ativos"]:
                    publicados[x["clube"]] = pub_wiki(x, pts)[:6]
            if e["sem_jogos"]:
                for x in tb["ativos"]:
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), **dict(zip(("jogos", "vitorias", "empates", "derrotas", "gols_pro",
                                                                         "gols_contra", "pontos"), pub_wiki(x, pts))),
                        "fonte": e.get("fonte_tb") or url_wiki(t)})
                continue
            so = calcular(e["jogos"], pts)
            if e["base"]:
                com = calcular(e["base"] + e["jogos"], pts)

                def dist(c_):
                    return sum(abs(c_[x["clube"]][q] - pub_wiki(x, pts)[q]) for x in tb["ativos"] for q in range(1, 6))
                e["acumula"] = dist(com) <= dist(so)
                calc = com if e["acumula"] else so
            else:
                calc = so
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            erros = {}
            for fonte, url, linhas, f_pub in (("Wikipédia", url_wiki(t), tb["ativos"], lambda x: pub_wiki(x, pts)),
                                              ("RSSSF", e.get("fonte_rs") or (pagina_rsssf(t) or ("", ""))[1], e["rs"] or [],
                                               pub_rs)):
                if not linhas:
                    continue
                erro = []
                for x in linhas:
                    c = calc.get(x["clube"])
                    pub = f_pub(x)
                    meu = (c[:6] + [c[6] + c[7] + aj_tb.get(x["clube"], 0)]) if c else None
                    if pub != meu:
                        erro.append((x["clube"], pub, meu))
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": e["fase"], "grupo": e["grupo"], "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), "jogos": pub[0], "vitorias": pub[1], "empates": pub[2],
                        "derrotas": pub[3], "gols_pro": pub[4], "gols_contra": pub[5], "pontos": pub[6], "fonte": url})
                erros[fonte] = erro
                if erro:
                    divergentes += 1
                else:
                    conferidas += 1
            for fonte, erro in erros.items():
                outra = [f_ for f_ in erros if f_ != fonte]
                for c, pub, meu in erro[:8]:
                    fecha = outra and c not in {x[0] for x in erros[outra[0]]}
                    ocorr[t].append(f"tabela{rot} da {fonte} x jogos — {c} tabela {pub} jogos {meu}"
                                    + (f" (a tabela da {outra[0]} fecha com os jogos)" if fecha else ""))
            if not era_ogol and (len(etapas) == 1 or t in FINAL_GRUPOS or all(e_["fase"] == "Liga" for e_ in etapas)):
                for x in tb["ativos"]:
                    y = next((y for y in e["rs"] or [] if y["clube"] == x["clube"]), None)
                    pub = pub_wiki(x, pts)[:6]
                    c_ = calc.get(x["clube"])
                    if (y is None or pub_rs(y)[:6] == pub) and (c_ is None or pub != c_[:6]):
                        publicados_liga[x["clube"]] = pub
                if publicados_liga:
                    ocorr[t].append(f"os jogos da matriz não fecham com as tabelas publicadas em {len(publicados_liga)} clubes: a "
                                    f"classificação final fica com os números publicados (observação na linha)")
            ordem_tb = [x["clube"] for x in tb["ativos"]]
            crits = ("saldo", "confronto", "vitorias")
            so_tb = {c: calc[c] for c in ordem_tb}
            aj_tb = {x["clube"]: x["ajuste"] or 0 for x in tb["ativos"]}
            tent = {cr: ordenar(so_tb, aj_tb, cr, (e["base"] + e["jogos"]) if e.get("acumula") else e["jogos"], pts)
                    for cr in crits}
            ok = [cr for cr, o in tent.items() if o == ordem_tb]
            cr = ok[0] if ok else min(tent, key=lambda q: sum(a != b for a, b in zip(tent[q], ordem_tb)))
            if not ok:
                d_ = [c for c, d in zip(ordem_tb, tent[cr]) if c != d]
                ocorr[t].append(f"nenhum critério calculado reproduz a ordem oficial{rot}; o mais próximo ({cr}) difere em "
                                f"{len(d_)} posições (ex.: {d_[:2]})")
            criterios[(t, id(e))] = (cr, bool(ok))
            e["criterio"] = cr
            n_esp = None if e.get("acumula") else sum(pub_wiki(x, pts)[0] for x in tb["ativos"]) // 2   # pela tabela publicada
            n_jogos = sum(1 for j in e["jogos"] if j["especial"] != "n/p")   # (sem os anulados)
            if n_esp is not None and n_jogos != n_esp:
                ocorr[t].append(f"{len(e['jogos'])} jogos{rot} para {len(tb['ativos'])} clubes (esperados {n_esp})")

        # ---- classificação final
        ordem = list(est["ordem"] or [x["clube"] for x in etapas[0]["tb"]["ativos"]])
        # o vencedor do jogo extra pelo título fica à frente (a tabela da Wikipédia de 1970/71 põe o Basel em 1º)
        fin_ = sorted((j for j in jogos if j["fase"] in ("Desempate da final", "Desempate") and j["gm"] is not None
                       and j["gm"] != j["gv"]),
                      key=lambda j: j["data"] or "")
        if fin_ and t not in TRIANGULAR:
            u = fin_[-1]
            venc, perd = (u["m"], u["v"]) if u["gm"] > u["gv"] else (u["v"], u["m"])
            if venc in ordem and perd in ordem and ordem.index(perd) < ordem.index(venc):
                i, k = ordem.index(perd), ordem.index(venc)
                ordem[i], ordem[k] = venc, perd
        # play-off do título (1982-1990): o campeão (o da lista da RSSSF, conferido com a final) e o vice (o outro finalista)
        # em 1º e 2º; os outros pela ordem da liga
        if t in PLAYOFF:
            finais_p = [j for j in jogos if j["fase"] == "Play-off · Final"]
            camp_p = clubes.esd(camp_rs.get(t, "")) if camp_rs.get(t) else None
            par = {c for j in finais_p for c in (j["m"], j["v"])}
            if camp_p not in par or len(par) != 2:
                raise SystemExit(f"{t}: campeão da RSSSF ({camp_p}) fora da final do play-off ({sorted(par)})")
            vice_p = next(iter(par - {camp_p}))
            ordem = [camp_p, vice_p] + [c for c in ordem if c not in par]
            ocorr[t].append(f"play-off do título: {camp_p} campeão e {vice_p} vice (a liga: {etapas[0]['tb']['ativos'][0]['clube']} "
                            f"em 1º); a classificação traz os dois em 1º e 2º, depois a ordem da liga")
        # (os jogos do play-off ficam fora dos números da classificação: são os da liga)
        todos = [j for j in jogos if not j["fase"].startswith(("Desempate", "Play-off", "Final", "Disputa", "Semifinal"))]
        if t in ULTIMA_FASE:   # a tabela publicada da última fase (D-74); os eliminados antes, com os jogos da 1ª fase
            numeros = calcular([j for j in todos if j["fase"] == "Primeira fase"], pts)
            for e in etapas:
                if e["fase"] in ULTIMA_FASE[t]:
                    for x in e["tb"]["ativos"]:
                        q = pub_wiki(x, pts)
                        numeros[x["clube"]] = q[:6] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], 0]
        elif est["numeros"] == "publicados":   # tabelas sem os jogos: o grupo pela tabela, mais o mata-mata
            numeros = defaultdict(lambda: [0] * 8)
            ko = calcular(todos, pts)
            for c in set(publicados) | set(ko):
                q = publicados.get(c, [0] * 6)
                k_ = ko.get(c, [0] * 8)
                numeros[c] = [q[i] + k_[i] for i in range(6)] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3] + k_[6], 0]
        else:
            numeros = calcular(todos, pts)
        # pontos oficiais dos grupos finais (acumulados ou com o ponto de partida): o ajuste é a diferença
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas
                   if e["fase"].startswith(("Grupo d", "Grupo i")) or e.get("oficial")
                   for x in e["tb"]["ativos"]}
        prox = LIGA[LIGA.index(t) + 1] if t != LIGA[-1] else PROXIMA
        if t in REBAIXADOS_PELA_MARCA:
            prox = "-"
        if t in ANULADOS_OGOL and ANULADOS_OGOL[t][0] not in ordem:   # o clube dos jogos anulados, no fim, sem números
            ordem.append(ANULADOS_OGOL[t][0])
        retirados = []
        if t in RETIRADO_WO:   # o clube retirado (só com as derrotas por W.O.), no fim, sem números
            retirados = sorted({c for j in jogos for c in (j["m"], j["v"])} - set(ordem))
            ordem += retirados
        for c, (pos_, motivo) in POSICAO_OFICIAL.get(t, {}).items():   # posição oficial fora da ordem da tabela
            ordem.remove(c)
            ordem.insert(pos_ - 1, c)
            ocorr[t].append(f"{c} em {pos_}º: {motivo}")
        if prox not in clubes_de:   # a temporada seguinte ainda não tem jogos (2027): a marca da Wikipédia
            rebaixados = {x["clube"] for e in etapas for x in e["tb"]["ativos"]
                          if caiu_marca(x)}
            rebaixados |= REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]
            for c in sorted(rebaixados):
                if (t, c) in NAO_REBAIXADOS:
                    rebaixados.discard(c)
                    ocorr[t].append(f"{c} marcado como rebaixado na Wikipédia, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
        else:
            rebaixados = set()
            da_liga_t = {x["clube"] for e in etapas for x in e["tb"]["ativos"]}
            for c in ordem:
                if c not in clubes_de[prox] and c in da_liga_t:   # os clubes da fase nacional não eram da liga
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
            # na 1ª fase dos anos com grupos, "R" é a vaga no grupo de rebaixamento: aí só os grupos contam
            com_grupo = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
            marca_w = {x["clube"] for e in com_grupo for x in e["tb"]["ativos"]
                       if caiu_marca(x)}
            if marca_w and marca_w != rebaixados:
                ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                                f"({', '.join(sorted(marca_w))})")
        if t in INTERROMPIDA:   # 1998/99: sem rebaixamento (o campeão foi declarado: CAMPEAO_DECLARADO)
            for c in sorted(rebaixados):
                ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu (temporada interrompida, sem "
                                f"rebaixamento): {NAO_REBAIXADOS.get((t, c), 'sem o motivo nas fontes')}")
            rebaixados = set()
        campeao = None if t in INTERROMPIDA and t not in CAMPEAO_DECLARADO else ordem[0]
        nome_rs = camp_rs.get(t)
        if (nome_rs or campeao) and campeao_rs(nome_rs, t) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_rs} (classificação: {campeao})")
        bonus_pk = {x["clube"]: x.get("bonus", 0) for e in etapas for x in e["tb"]["ativos"]}
        notas_tb = {}
        for e in etapas:
            for x in e["tb"]["ativos"]:
                if x["nota"] or x["hth"]:
                    try:
                        notas_tb.setdefault(x["clube"], notas_wiki.traduzir(x["nota"] or x["hth"]))
                    except KeyError as k:
                        notas_tb.setdefault(x["clube"], None)
                        ocorr[t].append(f"nota da tabela sem tradução: {k}")
        for pos, c in enumerate(ordem, 1):
            j_, v_, e_, d_, gp, gc, p, b = numeros[c] if c in numeros else [0] * 8
            obs = []
            if c in publicados_liga and (t, c) not in PONTOS_OFICIAIS:
                obs.append(f"números da tabela publicada; os jogos da matriz somam {j_} jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = publicados_liga[c]
                # (o ponto a mais das vitórias nos pênaltis de 1988/89 é o da tabela: HUN1-012)
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, bonus_pk.get(c, 0)
            if c in PUBLICADOS_CONFIRMADOS.get(t, (set(), ""))[0]:   # (HUN1-010)
                x_ = next(x for e in etapas for x in e["tb"]["ativos"] if x["clube"] == c)
                obs.append(f"números da tabela publicada ({PUBLICADOS_CONFIRMADOS[t][1]}); os jogos da matriz somam {j_} "
                           f"jogos, {v_}-{e_}-{d_} e {gp}-{gc} gols")
                j_, v_, e_, d_, gp, gc = pub_wiki(x_, pts)[:6]
                p, b = pts[0] * v_ + pts[1] * e_ + pts[2] * d_, 0
            if est["numeros"] == "publicados":
                obs.append("números do grupo pela tabela publicada (sem os jogos), mais os do mata-mata")
            if notas_tb.get(c):
                obs.append(notas_tb[c])
            if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] == c:
                obs.append(EXCLUI_CLUBE[t][1])
            if (t, c) in NAO_REBAIXADOS and t not in INTERROMPIDA:   # saiu da liga sem cair (D-18)
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, c)]}")
            if (t, c) in READMITIDOS:   # (D-18 d)
                obs.append(f"rebaixado em campo, readmitido: {READMITIDOS[(t, c)]}")
            if c in REBAIXADOS_SEM_SEGUINTE.get(t, (set(), ""))[0]:
                obs.append(REBAIXADOS_SEM_SEGUINTE[t][1])
            if c in POSICAO_OFICIAL.get(t, {}):
                obs.append(POSICAO_OFICIAL[t][c][1])
            if t in VAGA_VENDIDA and c == VAGA_VENDIDA[t][0]:
                obs.append(f"linha oficial: soma os 17 jogos do {VAGA_VENDIDA[t][1]} (rodadas 1 a 17), que lhe vendeu a vaga; "
                           f"nos jogos, cada um com o seu clube (D-70)")
            if t in ANULADOS_OGOL and c == ANULADOS_OGOL[t][0]:
                obs.append(f"sem números (resultados anulados): {ANULADOS_OGOL[t][1]}")
            if c in retirados:
                obs.append(f"sem números (fora da tabela): {RETIRADO_WO[t]}")
                j_ = v_ = e_ = d_ = gp = gc = p = b = 0
            if t in ANULADOS_CLUBE and c == ANULADOS_CLUBE[t][0]:
                obs.append(f"sem números: {ANULADOS_CLUBE[t][1]}")
            aj = (oficial[c] - p) if c in oficial else ajuste.get(c, 0) + b
            if (t, c) in PONTOS_OFICIAIS:   # (HUN1-011)
                aj = PONTOS_OFICIAIS[(t, c)][0] - p
                obs.append(PONTOS_OFICIAIS[(t, c)][1])
            if (t, c) in PUNICAO_DEVOLVIDA:
                obs.append(PUNICAO_DEVOLVIDA[(t, c)])
            tab["classificacao_final"].append({
                "temporada": t, "posicao": pos, "clube": clubes.exibicao(c), "jogos": j_, "vitorias": v_, "empates": e_,
                "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p + aj, "ajuste_pontos": aj,
                "situacao": "campeao" if c == campeao else "rebaixado" if c in rebaixados else None,
                "fonte": est["fonte_ordem"], "observacao": "; ".join(obs) or None})

        # ---- autores dos gols pelas rodadas da RSSSF (1997, 1999 a 2006, o começo de 2007, 2022 e 2026, onde a página traz;
        # ajustes de 25/12/2026): o mesmo par, a rodada ou a data, o mesmo placar e a conta que fecha
        if ano_inicio(t) >= 1991:
            cs_au = {j["m"] for j in jogos} | {j["v"] for j in jogos}
            n_au, av_au, conf_au = rsssf_autores.ligar(jogos, rodadas_rsssf(t), lambda s_: nome_rs_curto(s_, cs_au, t),
                                                       ja_tem=lambda j_: bool(j_.get("autores_rs")))
            ocorr[t].extend(rsssf_autores.resumo(jogos, n_au, av_au, conf_au))

        # ---- data dos jogos do ogol com a hora desconhecida, pela RSSSF (ajustes de 25/12/2026)
        if era_ogol:
            data_hora_desconhecida(t, jogos, ocorr[t])

        # ---- partidas, gols e cartões
        if era_ogol or all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"] or "9999", j["rodada"] or 0, ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["rodada"] or 99, j["data"] or "",
                                      j["m"], j["v"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            e, x = j.get("espn"), j.get("fd")
            if j["fonte"] != "ogol":
                for lado in ("m", "v"):
                    nomes[j[lado]][f"{'rsssf' if j['fonte'] == 'RSSSF' else 'wikipedia'}:{j['n' + lado]}"].add(t)
            hora = j["hora"]
            if not hora and x and x.get("hora"):
                hora = fuso.hora_local(x["data"], x["hora"], "football-data", SLUG)
            elif not hora and e:
                local = e["utc"].astimezone(LOCAL)
                if local.date().isoformat() == j["data"]:
                    hora = local.strftime("%H:%M")
            fontes = [j["fonte"]] + (["football-data"] if x else []) + (["ESPN"] if e else [])
            ids = ([j["fonte_id"]] if j["fonte_id"] else []) + ([f"espn:{e['id']}"] if e else [])
            obs = j["obs"]
            if j.get("pen"):
                obs = "; ".join(x_ for x_ in (obs, f"empate; {j['pen'][0]}-{j['pen'][1]} nos pênaltis (o vencedor ganhou 2 "
                                                   f"pontos e o perdedor 1)") if x_)
            tab["partidas"].append({
                "id": pid, "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": j["rodada"], "data": j["data"],
                "hora": hora, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"],
                "penaltis_mandante": j["pen"][0] if j.get("pen") else None,
                "penaltis_visitante": j["pen"][1] if j.get("pen") else None,
                "resultado_especial": j["especial"], "estadio": (e or {}).get("estadio"), "cidade": (e or {}).get("cidade"),
                "publico": (e or {}).get("publico") or None, "fonte": " + ".join(fontes), "fonte_id": "|".join(ids) or None,
                "gols_texto": None, "observacao": obs, "arbitro": None, "_derrota_dois": bool(j.get("dois"))})
            gols_ano += (j["gm"] or 0) + (j["gv"] or 0)
            lado_de = {"home": j["m"], "away": j["v"]}
            if e and e["lances"] and not j["especial"]:
                vistos = set()
                lances = [l for l in e["lances"] if not ((k_ := (l["tipo"], l["minuto"], l["lado"], tuple(l["jogadores"] or ()),
                                                                 l["gol"], l["amarelo"], l["vermelho"])) in vistos or vistos.add(k_))]
                gl = [l for l in lances if l["gol"]]
                if all(l["lado"] in lado_de for l in gl) and \
                        (sum(l["lado"] == "home" for l in gl), sum(l["lado"] == "away" for l in gl)) == (j["gm"], j["gv"]):
                    for l in gl:
                        mi, ac = minuto(l["minuto"])
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(lado_de[l["lado"]]),
                                            "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                            "tipo": "contra" if l["contra"] else "penalti" if l["penalti"] else "normal",
                                            "fonte": "ESPN"})
                    autor_ano += len(gl)
                for l in lances:
                    if (l["amarelo"] or l["vermelho"]) and l["lado"] in lado_de:
                        mi, ac = minuto(l["minuto"])
                        tab["cartoes"].append({"partida_id": pid, "clube": clubes.exibicao(lado_de[l["lado"]]),
                                               "jogador": (l["jogadores"] or [None])[0], "minuto": mi, "acrescimo": ac,
                                               "cor": "vermelho" if l["vermelho"] else "amarelo", "fonte": "ESPN"})
            elif j.get("autores_rs"):
                for c, lista in zip((j["m"], j["v"]), j["autores_rs"]):
                    for nome, mi, ac, tipo in lista:
                        tab["gols"].append({"partida_id": pid, "clube": clubes.exibicao(c), "jogador": nome, "minuto": mi,
                                            "acrescimo": ac, "tipo": tipo, "fonte": "RSSSF"})
                autor_ano += j["gm"] + j["gv"]

        # ---- classificação rodada a rodada (era do ogol)
        reg = [j for j in jogos if j["fase"] in ("Liga", "Fase regular")]
        if reg and all(j["rodada"] for j in reg) and len({j["grupo"] for j in reg}) == 1:   # (e os anos com a RSSSF)
            jogos_r, jogos = jogos, reg
            e0 = etapas[0]
            pos_reb = {p for p, c in enumerate(ordem, 1) if c in rebaixados}
            for r in sorted({j["rodada"] for j in jogos}):
                ate = [j for j in jogos if j["rodada"] <= r]
                parcial = calcular(ate, pts)
                for pos, c in enumerate(ordenar(parcial, ajuste, e0["criterio"], ate, pts), 1):
                    jj, v_, e_, d_, gp, gc, p, b = parcial[c]
                    tab["classificacao_rodada"].append({
                        "temporada": t, "rodada": r, "clube": clubes.exibicao(c), "posicao": pos,
                        "pontos": p + b + ajuste.get(c, 0), "jogos": jj, "vitorias": v_, "empates": e_, "derrotas": d_,
                        "gols_pro": gp, "gols_contra": gc,
                        "zona": "titulo" if pos == 1 else "rebaixamento" if pos in pos_reb else "meio"})
            jogos = jogos_r

        # ---- edição, fases, conferência
        pun = "; ".join(f"{c} {v:+d} pontos" for c, v in punicao.items())
        metade = t in METADE
        obs_ed = [x for x in (
            f"punições: {pun}" if pun else "",
            f"pontos de bônus {BONUS.get(t, '')} (em ajuste_pontos): "
            + "; ".join(f"{c} {v}" for c, v in bonus.items()) if bonus else "",
            "pontos oficiais da RSSSF e do magyarfutball: " + "; ".join(f"{c}, {pt} ({m})" for (t_, c), (pt, m)
                                                                           in PONTOS_OFICIAIS.items() if t_ == t)
            if any(t_ == t for t_, _ in PONTOS_OFICIAIS) else "",
            "; ".join(f"{c}: {m}" for (t_, c), m in PUNICAO_DEVOLVIDA.items() if t_ == t),
            DIVERGENCIAS.get(t, ""),
            "pontos da fase regular divididos ao meio (arredondados para cima) no início do play-off e do play-out (a "
            "diferença fica em ajuste_pontos)"
            if metade else "",
            "empate decidido nos pênaltis: 2 pontos ao vencedor e 1 ao perdedor (o ponto a mais em ajuste_pontos)"
            if t in PENALTIS else "",
        ) if x]
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": pts[0],
            "pontos_empate": pts[1] if pts == (3, 2, 1) else None, "pontos_derrota": pts[2] if pts == (3, 2, 1) else None,
            "formato": est["formato"] + (f"; {INTERROMPIDA_TEXTO[t]}" if t in INTERROMPIDA else ""),
            "campeao": clubes.exibicao(campeao) if campeao else None,
            "vice": clubes.exibicao(ordem[1]) if campeao else None,
            "co_campeao": None,
            "fontes": (("Wikipédia + ogol + RSSSF" if t in MATRIZ_COM_DATAS_OGOL else
                        "RSSSF + Wikipédia" if etapas else "RSSSF")
                       if not era_ogol else
                       "ogol + Wikipédia" + (" + RSSSF" if pagina_rsssf(t) else "") + (" + football-data" if t in fd else "")
                       + (" + ESPN" if t in espn else "")),
            "observacao": "; ".join(obs_ed) or None, "oficial": None})
        crit_txt = {"saldo": "pontos, saldo de gols, gols marcados", "media": "pontos, média de gols (goal average)",
                    "confronto": "pontos, confronto direto, saldo de gols",
                    "vitorias": "pontos, número de vitórias, saldo de gols"}
        fases_ed = {}
        for e in etapas:
            if e["fase"] not in fases_ed:
                n_g = sum(1 for x in etapas if x["fase"] == e["fase"])
                liga_ = e["fase"] in ("Liga", "Fase regular")
                fases_ed[e["fase"]] = {"temporada": t, "fase": e["fase"], "tipo": "liga" if liga_ else "grupos",
                                       "num_grupos": None if liga_ else n_g, "formato_serie": "pontos_corridos",
                                       "criterio": crit_txt[e.get("criterio", "saldo")] +
                                       ("; pontos acumulados com a fase regular" if e.get("acumula") else "")}
        for f in dict.fromkeys(j["fase"] for j in jogos):
            if f in fases_ed:
                continue
            if f.startswith(("Grupo", "Fase regional")):   # grupo sem tabela publicada
                grupo_ = f.startswith("Grupo")
                fases_ed[f] = {"temporada": t, "fase": f, "tipo": "grupos" if grupo_ else "mata_mata",
                               "num_grupos": 1 if grupo_ else None,
                               "formato_serie": "pontos_corridos" if grupo_ else "jogo_unico",
                               "criterio": "pontos, saldo de gols" if grupo_ else "jogo único; empate, jogo extra"}
                continue
            ida_volta = f.startswith("Play-off")
            fases_ed[f] = {"temporada": t, "fase": f, "tipo": "mata_mata", "num_grupos": None,
                           "formato_serie": "ida_volta" if ida_volta else "jogo_unico",
                           "criterio": "soma dos placares; empate, jogo extra ou sorteio" if ida_volta else
                           "jogo único; empate, jogo extra"}
        for k, f in enumerate(sorted(fases_ed, key=lambda f: ORDEM_FASES.get(f, 50)), 1):
            tab["fases"].append({"ordem": k, **fases_ed[f]})
        # jogos esperados pela tabela publicada (só nas temporadas de uma fase sem a fase nacional e sem desempates): a ficha
        # lista as temporadas com jogos a menos ou a mais (HUN1-020)
        esperados = (sum(pub_wiki(x, pts)[0] for x in etapas[0]["tb"]["ativos"]) // 2
                     if len(etapas) == 1 and t not in FASE_NACIONAL and not any(j["fase"] != etapas[0]["fase"] for j in jogos)
                     else None)
        tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": esperados, "tabelas_conferidas": conferidas,
                                   "tabelas_divergentes": divergentes, "gols": gols_ano, "gols_com_autor": autor_ano,
                                   "observacao": (f"campeão {clubes.exibicao(campeao)}" if campeao else
                                                  "sem campeão (temporada interrompida)") + f"; lista da RSSSF: {nome_rs or '—'}"})
        linhas_rel.append((t, len(ordem), len(jogos), gols_ano, autor_ano, conferidas, divergentes,
                           clubes.exibicao(campeao) if campeao else "— (interrompida)",
                           pun))
        print(f"{t}: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, autores {autor_ano}, "
              f"campeão {campeao or '—'}", flush=True)

    linhas_rel += montar_antigas(tab, nomes, ocorr, camp_rs)   # 1922 a 1939/40: as tabelas finais e os jogos do kazhe.lv
    linhas_rel += montar_1991(tab, nomes, ocorr, camp_rs)      # 1991: as matrizes da RSSSF
    for x in tab["classificacao_final"]:   # quem só está nas tabelas (a seleção de 1953, sem jogos): o nome da Wikipédia
        if x["clube"] not in nomes:
            nomes[x["clube"]][f"wikipedia:{x['clube']}"].add(x["temporada"])
    if (set(CORRIGE_MATRIZ) | set(CORRIGE_PAR_MATRIZ)) - USADOS_MATRIZ:
        raise SystemExit(f"correção da matriz sem o jogo: {sorted((set(CORRIGE_MATRIZ) | set(CORRIGE_PAR_MATRIZ)) - USADOS_MATRIZ)}")
    EPOCAS.update(epocas_d03(nomes, EPOCAS_IGNORAR))   # (D-03, item 6 do parecer de 26/12/2026)
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "LVA", "nome": "Letônia", "confederacao": "UEFA"}]
    tab["artilheiros"] = artilheiros(ocorr)
    da_liga = defaultdict(set)
    for x in tab["classificacao_final"]:
        da_liga[x["temporada"]].add(x["clube"])
    for a in tab["artilheiros"]:   # "Tirol", "Innsbruck", "Linz": o membro da família que está na classificação da temporada
        cs = da_liga.get(a["temporada"], set())
        if a["clube"] and cs and a["clube"] not in cs:
            alt = [c for c in clubes.familia(a["clube"]) if c in cs]
            if len(alt) == 1:
                a["clube"] = clubes.exibicao(alt[0])
    gravar(PACOTE, COMPETICAO, tab)
    relatorio(linhas_rel, ocorr, tab, criterios, mapa_espn)


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_rodada = sum(1 for x in tab["partidas"] if x["rodada"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Letão — coleta de dados", "",
        "Gerado por `python coleta/lva-1/importar.py`. Pacote em `data/coleta/lva-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}, de 1922 a 2026: os títulos da Letônia independente na lista da RSSSF (\"as independent "
        "state\"). O campeonato letão de 1922 a 1926 (o grupo de Riga, com o jogo ou o torneio final com a província), a "
        "Virslīga de 1927 a 1939/40 (outono-primavera de 1937/38 a 1939/40; não houve campeão em 1937) e o campeonato "
        "desde 1991 (1991 ainda com o nome da RSS; Virslīga desde 1992). Ficam de fora 1921 (abandonado), 1940/41 e 1941 "
        "(interrompidos), 1942 a 1945 (guerra), a liga da RSS da Letônia (1946-1990), as barragens com a 2ª divisão e "
        "2027.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_rodada} com rodada), {gols} gols ({len(tab['gols'])} com o "
        f"autor, pela RSSSF, em 1997, de 1999 a 2006, no começo de 2007, em 2022 e em 2026), {len(tab['clubes'])} clubes. Sem a ESPN "
        "e sem o football-data (não têm a liga letã): sem cartões, e sem autores dos gols nas outras temporadas. De 1922 a "
        f"1939/40, as tabelas finais e, em 1924, 1925, 1926, 1928, 1934, 1936 e 1939/40, os jogos da liga pelo kazhe.lv "
        f"({sum(1 for x in tab['partidas'] if x['fonte'] == 'kazhe.lv')}, sem datas).", "",
        "**Fontes:**",
        "- ogol (zerozero, \"liga-leta\"): base dos jogos desde 2005, com data, hora (convertida do horário de "
        "Brasília para a hora local) e rodada (as edições de 1992 a 2004 "
        "vêm vazias; 2008 só com a 1ª fase; de 2005 a 2007 a rodada do ogol vai de 1 a 12 e fica a da RSSSF); "
        "calendários em `data/cache/ogol-lva-1/`;",
        "- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2004 e dos grupos finais de 2008, sem datas; "
        "depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); antes da guerra, só as tabelas "
        "(cópia da RSSSF);",
        "- RSSSF: as tabelas finais de 1921 a 1996 (tablesl/lethist.html), a página de cada temporada (let91.html a "
        "let09.html, let2010.html a let2026.html: as tabelas; as matrizes de 1991, base dos jogos dele; os jogos rodada a "
        "rodada de 1996 a 2026, menos 2011, 2012 e 2025, com a rodada e a data dos jogos da matriz de 1996 a 2004 e de "
        "2008 e o voto na conferência do ogol; os autores dos gols, na linha do jogo ou debaixo dela (em 1997, entre "
        "parênteses), em 1997, de 1999 a 2006, no começo de 2007, em 2022 e em 2026, só no jogo do mesmo par e do mesmo placar, quando a conta fecha: "
        "`coleta/lva-1/rsssf_autores.py`), a lista de campeões (letchamp.html) e a de artilheiros (lettops.html);",
        "- kazhe.lv (\"Latvijas futbola vēsture 1907-1940\", a página de cada ano, `data/coleta/lva-1/kazhe/`): a matriz "
        "de resultados da liga antes da guerra (sem datas; a linha é o mandante; no turno único de 1924 a 1926 a matriz não "
        "diz o mando). Os jogos só entram na temporada em que a matriz está inteira e a tabela calculada dela é igual, clube "
        "a clube, à tabela publicada (`kazhe.py` e `jogos_kazhe`); nas outras, os gols de alguns clubes diferem da RSSSF e "
        "fica só a tabela.", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando "
        "melhoram a conferência da temporada inteira (trava do isr-1); com a RSSSF como 3ª fonte, as correções ficam "
        "listadas (CORRIGE_OGOL, CORRIGE_MANDO, PLACAR_OGOL_CERTO, CORRIGE_PAR_MATRIZ). Rebaixado = clube que não está na "
        "temporada seguinte, depois de buscar o motivo (fusão, desistência, licença negada e exclusão não são queda em "
        "campo: D-18). Clube excluído com os resultados anulados (Gulbene 2015, Babīte 2017, Ventspils 2021): os jogos "
        "ficam sem placar (n/p) e ele fica no fim, sem números. Pontos: 2 por vitória até 1994, 3 desde 1995.", "",
        "**Formatos:** 1922 a 1926, o grupo de Riga e depois o jogo final (1923 a 1925) ou o torneio final (1926) com a "
        "província, numa fase à parte (a classificação é a do grupo de Riga, como a fase nacional do hun-1, D-72); 1927 a "
        "1939/40, Virslīga em turno e returno (1932 com jogo extra pelo título); 1991, dois grupos de 10 e depois o grupo "
        "do título e o de rebaixamento; 1992 a 1994, turno e returno (1992 com jogo extra pelo título); 1995, 1996 e 2008, "
        "1ª fase e depois o grupo do título e o de rebaixamento; desde 1997, três ou quatro turnos (8 a 10 clubes).", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, número de vitórias em {cr['vitorias']}; antes da guerra e em 1991, a ordem publicada).", "",
        "| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for t, n, j, g, au, ok, dv, camp, pun in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out.append(f"| {t} | {n} | {j} | {g} | {au} | {ok} / {dv} | {camp} | {pun or '—'} |")
    out += ["", "## Conferência e ocorrências, temporada a temporada", ""]
    for t, *_ in sorted(linhas, key=lambda x: TEMPORADAS_ORDEM[x[0]]):
        out += [f"### {t}", ""] + [f"- {o}" for o in ocorr.get(t, []) or ["sem ocorrências"]] + [""]
    out += [
        "## Identidade dos clubes", "",
        "- Cadastro em `coleta/comum-europa/clubes_lva.py` (identidade 1, Guilherme, 22/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 22/12/2026 (o Auseklis e o Celtnieks Daugavpils com o "
        "Dinaburg; o Strautmala, o Vairogs, o FK Rēzekne e o Blāzma num só; o FK Jūrmala e o Jūrmala-VV com o FK Daugava "
        "(2003); o Riga Wanderer e o Rīgas Vilki com o Riga Vanderer). O Olimpija Liepāja de 1990 a 1993 é o Liepājas "
        "Metalurgs (os dois artigos dizem), e o de antes da guerra é o Olimpia Liepaja; o FK Liepāja (desde 2014) fica "
        "separado do Metalurgs (até 2013).",
        "- Times B com o link do clube principal na Wikipédia (Interskonto 1994, Skonto/Metāls 1995 e 1996) e o Ķīmiķis de "
        "1994 (com o link do Dinaburg, no ano em que o Auseklis era o Dinaburg) ficam à parte (NOME_TEMPORADA).",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol (com a temporada, quando o ogol usa o mesmo código para dois "
        "clubes: OGOL_TEMPORADA) e os padrões do cadastro; os nomes curtos da RSSSF entre os clubes da temporada "
        "(`nome_rs_curto`, RSSSF_NOMES por temporada).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`.", "",
        "## O que não deu para coletar", "",
        "- **Jogos de 1922 a 1939/40:** o kazhe.lv tem a matriz de quase todas as temporadas, mas em 1922, 1923, 1927, 1929 "
        "a 1933, 1937/38 e 1938/39 a tabela calculada dela não fecha com a tabela publicada (RSSSF e Wikipédia) nos gols de "
        "alguns clubes, e em 1935 falta um resultado (a célula vem \":12\"): sem uma 3ª fonte (os jornais da época), essas "
        "temporadas ficam só com a tabela. Não há datas.",
        "- **Datas de 1991 a 1995:** não há fonte com a data de cada jogo (1991 e 1995 em matrizes; de 1992 a 1994, a "
        "matriz da Wikipédia sem datas); de 1996 a 2004, as datas são as da rodada na RSSSF (as rodadas com só o "
        "intervalo de dias, em 1997, 1998 e 2001, ficam sem data, com \"data entre ... (a página dá só o intervalo)\" na "
        "observação: D-228).",
        "- **Data dos jogos do ogol sem hora (2005 a 2007):** o ogol dá o dia anterior (a meia-noite da Europa vista de "
        "Brasília); fica a data da RSSSF quando ela tem o jogo com o dia seguinte; sem ela, a do ogol, que pode estar 1 dia "
        "antes.",
        "- **Autores dos gols:** só onde a RSSSF os traz, em 1997, de 1999 a 2006, no começo de 2007, em 2022 e em 2026 "
        "(lidos nos ajustes de 25/12/2026); nas outras temporadas nenhuma fonte em lote os tem.",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


# ------------------------------------------------------------------ antes da guerra (1922-1939/40)
PRE_GUERRA = ANTIGAS + VIRSLIGA_ANTIGA + OUTONO
# nome sem link nas tabelas de 1922 a 1926 que é outro clube: (temporada, nº da tabela no artigo, nome) -> chave. O ASK do
# torneio final de 1926 é o de Daugavpils (RSSSF: "ASK [Daugavpils]"), não o FK ASK de Riga do grupo de Riga
NOMES_ANTIGAS: dict[tuple, str] = {("1926", 1, "ASK"): "ASK Daugavpils"}
# clube da RSSSF (lethist.html) pelo nome e pela cidade entre colchetes: (nome, cidade) -> chave
RSSSF_CIDADE: dict[tuple, str] = {("ASK", "Liepaja"): "Liepājas ASK", ("ASK", "Daugavpils"): "ASK Daugavpils"}
# o que a RSSSF conta de cada temporada antiga (desistências, formato): temporada -> texto
ANTIGAS_TEXTO = {
    "1924": "o Kaiserwald desistiu depois de 2 rodadas, quando a federação proibiu os jogadores estrangeiros (RSSSF, "
            "lethist.html: \"Kaiserwald withdrew after 2 rounds\"); fica fora da tabela",
    "1937/38": "o V. Kuze desistiu depois de 7 rodadas (RSSSF, lethist.html: \"V. Kuze withdrew after 7 rounds\"); fica fora "
               "da tabela",
}
NAO_REBAIXADOS.update({
    ("1936", "V Kuze"): ("jogou a temporada seguinte (1937/38) e desistiu depois de 7 rodadas (RSSSF, lethist.html: "
                         "\"V. Kuze withdrew after 7 rounds\"): não caiu em 1936"),
})
# clube com os números da RSSSF na classificação, quando a tabela da Wikipédia (que cita a RSSSF) os copiou errado
NUMEROS_RSSSF: dict[tuple, str] = {
    ("1931", "Cēsu Sporta biedrība"): ("a Wikipédia, que cita a lethist.html da RSSSF, dá 15-45 gols; a RSSSF dá 13-43 (os "
                                       "totais da tabela da RSSSF fecham: 210 marcados e 210 sofridos)"),
}
LINHA_HIST = re.compile(r"^\s*(?:(\d+)\.\s+|\s+)(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)"
                        r"\s*(?:\[([^\]]*)\])?\s*$")


def secao_hist(t: str) -> str:
    """O trecho da temporada na lethist.html da RSSSF: da linha "1926" (ou "1937/38") até a próxima temporada."""
    linhas = texto_rsssf(DADOS / "rsssf" / "lethist.html").split("\n")
    i = next(k for k, l in enumerate(linhas) if l.strip() == t)
    fim = next((k for k in range(i + 1, len(linhas)) if re.match(r"^\d{4}(?:/\d{2})?\s*$", linhas[k].strip())), len(linhas))
    return "\n".join(linhas[i + 1:fim])


def tabelas_hist(sec: str) -> list[list[dict]]:
    """As tabelas do trecho, na ordem: "1.  RFK   5    5  0  0  32-7   10   [Riga]" (e a linha sem posição do empate de
    1932, "    Riga Wanderer  14 ...")."""
    res, cur = [], []
    for l in sec.split("\n"):
        m = LINHA_HIST.match(l)
        if m:
            pos, nome, j, v, e, d, gp, gc, p, cidade = m.groups()
            cur.append({"posicao": int(pos) if pos else len(cur) + 1, "nome": nome.strip(), "jogos": int(j),
                        "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                        "gols_contra": int(gc), "pontos": int(p), "cidade": (cidade or "").strip()})
        elif cur and l.strip():
            res.append(cur)
            cur = []
    if cur:
        res.append(cur)
    return res


def clube_hist(x: dict, t: str) -> str | None:
    return RSSSF_CIDADE.get((x["nome"], x["cidade"])) or nome_rs_1(x["nome"], t)


# kazhe.lv (ajustes de 25/12/2026): os jogos da liga antes da guerra, pela matriz da página do ano (coleta/lva-1/kazhe.py).
# Clube cujos jogos saem antes de conferir (o que desistiu e a tabela publicada não conta): temporada -> nomes do kazhe.lv
KAZHE_FORA: dict[str, set] = {"1924": {"Kaiserwald"}, "1937/38": {"V. Ķuze"}}
# nome do kazhe.lv que não lembra a chave do cadastro: nome -> chave (os outros conferem pela 1ª palavra)
KAZHE_NOMES: dict[str, str] = {"Ķeizarmežs": "Kaiserwald", "Olimpija": "Olimpia Liepaja", "Liepājas Olimpija": "Olimpia Liepaja",
                               "Vanderers": "Riga Vanderer", "US": "Universitātes Sports", "V. Ķuze": "V Kuze",
                               "Liepājas LNJS": "LNJS", "16. JAPSK": "16 JAPSK", "Makkabi": "Maccabi", "YMCA": "JKS Riga"}


def jogos_kazhe(t: str, ativos: list[dict], pts) -> tuple[list[dict], str]:
    """Os jogos da liga da temporada pelo kazhe.lv, só quando a matriz está inteira e a tabela calculada dela é igual, clube
    a clube, à tabela publicada (a da RSSSF lethist.html, que a Wikipédia copia): cada linha da matriz casa com a linha da
    tabela de números iguais (jogos, V-E-D, gols e pontos), e o nome do kazhe.lv tem de conferir com o clube (KAZHE_NOMES ou
    a 1ª palavra). Devolve ([{"m", "v", "nm", "nv", "gm", "gv", "wo", "turno_unico"}], aviso)."""
    arq = DADOS / "kazhe" / f"gadi_{kazhe.PAGINA[t]}.html"
    if not arq.exists():
        return [], ""
    m = kazhe.matriz(arq)
    if not m:
        return [], "kazhe.lv: a página não tem a matriz da liga; fica sem os jogos"
    fora = KAZHE_FORA.get(t, set())
    if fora:
        m = dict(m, clubes=[c for c in m["clubes"] if c not in fora],
                 jogos=[j for j in m["jogos"] if j["m"] not in fora and j["v"] not in fora])
    n = len(m["clubes"])
    pub = {x["clube"]: pub_wiki(x, pts) for x in ativos}
    j_pub = max((v[0] for v in pub.values()), default=0)
    esperados = j_pub * len(pub) // 2   # (turno e returno, ou turno único quando cada clube jogou n - 1 vezes)
    turno_unico = j_pub == len(pub) - 1
    if len(m["jogos"]) != esperados or n != len(pub):
        return [], (f"kazhe.lv: a matriz da liga tem {len(m['jogos'])} jogos e {n} clubes, e a tabela publicada pede "
                    f"{esperados} jogos e {len(pub)} clubes (faltam resultados); fica sem os jogos, só com a tabela publicada")
    calc = kazhe.tabela(m, pts[0])
    mapa, ruins = {}, []
    for c, v in calc.items():
        hit = [k for k, w in pub.items() if w == v]
        nome_ok = lambda k: KAZHE_NOMES.get(c) == k or clubes._normal(k).split()[0].startswith(  # noqa: E731
            clubes._normal(c).split()[0].rstrip("."))
        if len(hit) == 1 and nome_ok(hit[0]):
            mapa[c] = hit[0]
        else:
            k_ = next((k for k in pub if nome_ok(k)), None)
            ruins.append(f"{c}: {v[4]}-{v[5]} gols e {v[6]} pontos nos jogos do kazhe.lv"
                         + (f", {pub[k_][4]}-{pub[k_][5]} e {pub[k_][6]} na tabela publicada" if k_ else ""))
    if ruins or len(mapa) != len(pub):
        return [], (f"kazhe.lv: a tabela calculada da matriz da liga não fecha com a tabela publicada em {len(ruins)} de {n} "
                    f"clubes (ex.: {ruins[0] if ruins else '—'}); fica sem os jogos, só com a tabela publicada (PE-T2: uma "
                    f"fonte contra a outra, sem a terceira)")
    aviso = (f"kazhe.lv: os jogos de {', '.join(sorted(fora))} saem (desistiu, e a tabela publicada não os conta)"
             if fora else "")
    return [dict(j, m=mapa[j["m"]], v=mapa[j["v"]], nm=j["m"], nv=j["v"], turno_unico=turno_unico)
            for j in m["jogos"]], aviso


def montar_antigas(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict) -> list[tuple]:
    """As temporadas de 1922 a 1939/40: as tabelas finais (a da Wikipédia, cópia da RSSSF lethist.html, conferida com
    ela linha a linha) e, onde a matriz do kazhe.lv fecha com elas, os jogos da liga (jogos_kazhe). De 1922 a 1926 a classificação é a do grupo de Riga (a 1ª classe, "1. grupas A
    apakšgrupa"), cujo 1º foi sempre o campeão; o jogo final com o campeão da província (1923 a 1925) e o torneio final de
    1926 ficam numa fase à parte, fora dos números (como a fase nacional do hun-1, D-72). Em 1932, o jogo extra pelo título
    (ASK 3-1 Riga Wanderer), também fora dos números."""
    pts = DOIS
    linhas = []
    principais = {}
    for t in PRE_GUERRA:   # (1º, os clubes de cada temporada: "rebaixado" é quem não está na seguinte)
        W = ler_wiki(t)
        for k, tb in enumerate(W["tbs"]):
            for x in tb["times"]:
                if x["clube"].startswith("?"):
                    x["clube"] = NOMES_ANTIGAS.get((t, k, x["nome"])) or clubes.esd(x["nome"], t) or x["clube"]
                elif (t, k, x["nome"]) in NOMES_ANTIGAS:
                    x["clube"] = NOMES_ANTIGAS[(t, k, x["nome"])]
            tb["ativos"] = [x for x in tb["times"] if x["vitorias"] is not None]
        sem_cadastro(t, W["tbs"])
        principais[t] = W
    for i, t in enumerate(PRE_GUERRA):
        ocorr[t].extend(EXPLICACOES.get(t, []))
        W = principais[t]
        sec = secao_hist(t)
        tbs_rs = tabelas_hist(sec)
        tb = W["tbs"][0]
        conferidas = divergentes = 0
        etapas = [("Liga", tb, tbs_rs[0] if tbs_rs else [])]
        if len(W["tbs"]) > 1:   # 1926: o torneio final
            etapas.append(("Torneio final", W["tbs"][1], tbs_rs[1] if len(tbs_rs) > 1 else []))
        for fase, tb_, rs_ in etapas:
            erro = []
            if len(rs_) != len(tb_["ativos"]):
                erro.append(f"a RSSSF tem {len(rs_)} clubes e a Wikipédia {len(tb_['ativos'])}")
            for x, y in zip(tb_["ativos"], rs_):
                c_rs = clube_hist(y, t)
                if c_rs != x["clube"]:
                    erro.append(f"{x['posicao']}º: Wikipédia {x['clube']}, RSSSF {y['nome']} ({c_rs})")
                if pub_wiki(x, pts) != [y["jogos"], y["vitorias"], y["empates"], y["derrotas"], y["gols_pro"],
                                        y["gols_contra"], y["pontos"]]:
                    erro.append(f"{x['clube']}: Wikipédia {pub_wiki(x, pts)}, RSSSF {[y[k] for k in ('jogos', 'vitorias', 'empates', 'derrotas', 'gols_pro', 'gols_contra', 'pontos')]}")
                nomes[x["clube"]][f"rsssf:{y['nome']}"].add(t)
            for x in tb_["ativos"]:
                nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                j_, v_, e_, d_, gp, gc, p = pub_wiki(x, pts)
                for fonte, url in (("Wikipédia", url_wiki(t)), ("RSSSF", rsssf_url(t))):
                    tab["tabelas_publicadas"].append({
                        "temporada": t, "fase": fase, "grupo": None, "posicao": x["posicao"], "nome_fonte": x["nome"],
                        "clube": clubes.exibicao(x["clube"]), "jogos": j_, "vitorias": v_, "empates": e_, "derrotas": d_,
                        "gols_pro": gp, "gols_contra": gc, "pontos": p, "fonte": url})
            # (os números de cada tabela: as vitórias, os empates e as derrotas fecham com os jogos e os pontos)
            for x in tb_["ativos"]:
                j_, v_, e_, d_, gp, gc, p = pub_wiki(x, pts)
                if j_ != v_ + e_ + d_:
                    erro.append(f"{x['clube']}: {j_} jogos e {v_}-{e_}-{d_}")
            tot_gp = sum(pub_wiki(x, pts)[4] for x in tb_["ativos"])
            tot_gc = sum(pub_wiki(x, pts)[5] for x in tb_["ativos"])
            if tot_gp != tot_gc:
                ocorr[t].append(f"tabela ({fase.lower()}): a soma dos gols marcados ({tot_gp}) não é a dos sofridos ({tot_gc})")
            if erro:
                divergentes += 1
                ocorr[t].append(f"tabela ({fase.lower()}) da Wikipédia x RSSSF: " + "; ".join(erro[:6]))
            else:
                conferidas += 1
        # jogos: o jogo final (1923 a 1925) e o jogo extra pelo título (1932), da RSSSF
        jogos = []
        for a, b, gm, gv in re.findall(r"2nd stage:\s*(\S[^\[\n]*?)\s*\[[^\]]*\]\s*[-–]\s*(\S[^\[\n]*?)\s*\[[^\]]*\]\s+(\d+)-(\d+)", sec):
            jogos.append(("Final", a, b, int(gm), int(gv), "jogo final entre o campeão de Riga e o da província (RSSSF, "
                                                          "lethist.html); sem data, sem o local e sem o mando"))
        for a, b, gm, gv in re.findall(r"Additional match to decide the champions:\s*\n\s*(\S.*?)\s+-\s+(\S.*?)\s+(\d+)-(\d+)", sec):
            jogos.append(("Desempate", a, b, int(gm), int(gv), "jogo extra pelo título, com os dois empatados em pontos no "
                                                              "1º lugar (RSSSF, lethist.html: \"Additional match to decide "
                                                              "the champions\"); sem data e sem o local"))
        ordem = [x["clube"] for x in tb["ativos"]]
        campeao = ordem[0]
        # os jogos da liga pelo kazhe.lv (ajustes de 25/12/2026): só quando a matriz está inteira e fecha, clube a clube, com a tabela
        # publicada (jogos_kazhe); sem data, sem rodada; no turno único, a matriz não diz o mando
        jogos_kz, aviso_kz = jogos_kazhe(t, tb["ativos"], pts)
        if aviso_kz:
            ocorr[t].append(aviso_kz)
        if jogos_kz:
            ocorr[t].append(f"jogos da liga pelo kazhe.lv ({len(jogos_kz)}, a matriz da página de {kazhe.PAGINA[t]}): a tabela "
                            f"calculada deles é igual, clube a clube, à tabela publicada (RSSSF e Wikipédia); sem data e sem "
                            f"rodada" + ("; turno único, e a matriz não diz o mando (o clube da linha fica como mandante)"
                                         if jogos_kz[0]["turno_unico"] else ""))
        for k, j in enumerate(jogos_kz, len(jogos) + 1):   # (depois dos jogos da RSSSF, que ficam com o id de antes)
            nomes[j["m"]][f"kazhe:{j['nm']}"].add(t)
            nomes[j["v"]][f"kazhe:{j['nv']}"].add(t)
            obs = []
            if j["turno_unico"]:
                obs.append("turno único; o kazhe.lv dá o placar na matriz, sem o mando (o clube da linha fica como mandante)")
            if j["wo"]:
                obs.append(f"W.O.: vitória do {clubes.exibicao(j['m'] if j['wo'] == 'm' else j['v'])} (kazhe.lv \"w:o\"; a "
                           f"tabela conta a vitória sem gols)")
            tab["partidas"].append({
                "id": f"{t.replace('/', '-')}-{k:04d}", "temporada": t, "fase": "Liga", "grupo": None, "rodada": None,
                "data": None, "hora": None, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
                "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": None, "penaltis_visitante": None,
                "resultado_especial": "wo" if j["wo"] else None, "estadio": None, "cidade": None, "publico": None,
                "fonte": "kazhe.lv", "fonte_id": f"https://kazhe.lv/futbols/gadi/{kazhe.PAGINA[t]}", "gols_texto": None,
                "observacao": "; ".join(obs) or None, "arbitro": None, "_derrota_dois": False})
        for k, (fase, a, b, gm, gv, obs) in enumerate(jogos, 1):
            ca, cb = nome_rs_1(a, t), nome_rs_1(b, t)
            if ca is None or cb is None:
                raise SystemExit(f"{t}: clube do jogo da RSSSF sem cadastro: {a} x {b}")
            nomes[ca][f"rsssf:{a}"].add(t)
            nomes[cb][f"rsssf:{b}"].add(t)
            venc = ca if gm > gv else cb
            if venc != campeao:
                raise SystemExit(f"{t}: o vencedor do jogo {fase} ({venc}) não é o 1º da tabela ({campeao})")
            tab["partidas"].append({
                "id": f"{t.replace('/', '-')}-{k:04d}", "temporada": t, "fase": fase, "grupo": None, "rodada": None,
                "data": None, "hora": None, "mandante": clubes.exibicao(ca), "visitante": clubes.exibicao(cb),
                "gols_mandante": gm, "gols_visitante": gv, "penaltis_mandante": None, "penaltis_visitante": None,
                "resultado_especial": None, "estadio": None, "cidade": None, "publico": None, "fonte": "RSSSF",
                "fonte_id": None, "gols_texto": None, "observacao": obs, "arbitro": None, "_derrota_dois": False})
            ocorr[t].append(f"{ca} {gm}-{gv} {cb}: {fase.lower()} ({obs})")
        nome_rs = camp_rs.get(t)
        if campeao_rs(nome_rs, t) != campeao:
            ocorr[t].append(f"campeão diferente na lista de campeões da RSSSF: {nome_rs} (tabela: {campeao})")
        # rebaixados: quem não está na seguinte (de 1927 a 1938/39); de 1922 a 1926 a liga era a de Riga, e em 1927 a
        # Virslīga começou com 4 clubes (não houve queda); 1939/40 é a última antes da guerra (1940/41 foi interrompido)
        rebaixados = set()
        prox = PRE_GUERRA[i + 1] if i + 1 < len(PRE_GUERRA) else None
        if prox and ano_inicio(t) >= 1927:
            seguinte = {x["clube"] for tb_ in principais[prox]["tbs"][:1] for x in tb_["times"]}
            for c in ordem:
                if c not in seguinte:
                    if (t, c) in NAO_REBAIXADOS:
                        ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu: {NAO_REBAIXADOS[(t, c)]}")
                    else:
                        rebaixados.add(c)
        rs_por = {x["clube"]: y for x, y in zip(tb["ativos"], etapas[0][2])}
        for x in tb["ativos"]:
            j_, v_, e_, d_, gp, gc, p = pub_wiki(x, pts)
            obs = ["números da tabela publicada" + (", iguais aos dos jogos do kazhe.lv" if jogos_kz else " (sem os jogos)")]
            if (t, x["clube"]) in NUMEROS_RSSSF:
                y = rs_por[x["clube"]]
                obs.append(f"números da RSSSF: {NUMEROS_RSSSF[(t, x['clube'])]}")
                j_, v_, e_, d_, gp, gc, p = (y["jogos"], y["vitorias"], y["empates"], y["derrotas"], y["gols_pro"],
                                             y["gols_contra"], y["pontos"])
                ocorr[t].append(f"{x['clube']}: {NUMEROS_RSSSF[(t, x['clube'])]}")
            if (t, x["clube"]) in NAO_REBAIXADOS:
                obs.append(f"não caiu: {NAO_REBAIXADOS[(t, x['clube'])]}")
            if x["clube"] == campeao and jogos:
                obs.append("campeão: " + "; ".join(f"{f.lower()} {a} {gm}-{gv} {b}" for f, a, b, gm, gv, _ in jogos))
            tab["classificacao_final"].append({
                "temporada": t, "posicao": x["posicao"] if t != "1932" else ordem.index(x["clube"]) + 1,
                "clube": clubes.exibicao(x["clube"]), "jogos": j_, "vitorias": v_, "empates": e_, "derrotas": d_,
                "gols_pro": gp, "gols_contra": gc, "pontos": p, "ajuste_pontos": x["ajuste"] or 0,
                "situacao": "campeao" if x["clube"] == campeao else "rebaixado" if x["clube"] in rebaixados else None,
                "fonte": "Wikipédia (tabela final, cópia da RSSSF)", "observacao": "; ".join(obs)})
        # (turno único quando cada clube jogou uma vez contra cada um: 1924 a 1926, pela tabela publicada e pelo kazhe.lv)
        unico = max(pub_wiki(x, pts)[0] for x in tb["ativos"]) == len(tb["ativos"]) - 1
        if ano_inicio(t) <= 1926:
            fase0 = ("o grupo de Riga (1ª classe) em " + ("turno único" if unico else "turno e returno") +
                     "; o 1º é o campeão letão")
            formato = (fase0 + (" (o campeão de Riga não teve adversário da província)" if t == "1922" else
                                "; depois, um jogo final com o campeão da província" if t != "1926" else
                                "; depois, um torneio final de 5 clubes (Riga e os quatro distritos), em turno único"))
            formato += ("; os jogos do grupo pelo kazhe.lv (sem datas)" if jogos_kz else
                        "; só as tabelas finais (sem os jogos do grupo)")
        else:
            formato = ("Virslīga em pontos corridos (turno e returno" + (", outono-primavera" if "/" in t else "") +
                       ")" + ("; os jogos pelo kazhe.lv (sem datas)" if jogos_kz else "; só a tabela final (sem os jogos)"))
            if jogos:
                formato += "; desempate pelo título em jogo extra"
        if t in ANTIGAS_TEXTO:
            formato += f"; {ANTIGAS_TEXTO[t]}"
            ocorr[t].append(ANTIGAS_TEXTO[t])
        tab["fases"].append({"temporada": t, "ordem": 1, "fase": "Liga", "tipo": "liga", "num_grupos": None,
                             "formato_serie": "pontos_corridos", "criterio": "pontos (a ordem da tabela publicada)"})
        k_ = 2
        for fase, *_ in jogos[:1]:
            tab["fases"].append({"temporada": t, "ordem": k_, "fase": fase, "tipo": "mata_mata", "num_grupos": None,
                                 "formato_serie": "jogo_unico", "criterio": "jogo único"})
            k_ += 1
        if len(etapas) > 1:
            tab["fases"].append({"temporada": t, "ordem": k_, "fase": "Torneio final", "tipo": "grupos", "num_grupos": 1,
                                 "formato_serie": "pontos_corridos", "criterio": "pontos (só a tabela publicada)"})
            ocorr[t].append("torneio final (RFK, Olimpija, ASK de Daugavpils, 1. Jelgavas SB e Valkas SB): só a tabela, "
                            "numa fase à parte, fora da classificação (a classificação é a do grupo de Riga, como a fase "
                            "nacional do hun-1, D-72); o RFK venceu os dois")
        tab["edicoes"].append({
            "temporada": t, "ano_inicio": ano_inicio(t), "ano_fim": ano_fim(t), "nome_oficial": nome_oficial(t),
            "num_clubes": len(ordem), "pontos_vitoria": 2, "pontos_empate": None, "pontos_derrota": None,
            "formato": formato, "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(ordem[1]), "co_campeao": None,
            "fontes": "Wikipédia + RSSSF", "observacao": "; ".join(EXPLICACOES.get(t, [])) or None, "oficial": None})
        gols = sum(gm + gv for _, _, _, gm, gv, _ in jogos) + sum((j["gm"] or 0) + (j["gv"] or 0) for j in jogos_kz)
        n_jogos = len(jogos) + len(jogos_kz)
        tab["conferencia"].append({"temporada": t, "jogos": n_jogos,
                                   "jogos_esperados": (len(jogos_kz) + len(jogos)) if jogos_kz else None,
                                   "tabelas_conferidas": conferidas, "tabelas_divergentes": divergentes, "gols": gols,
                                   "gols_com_autor": 0,
                                   "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_rs or '—'}; " +
                                                 (f"os {len(jogos_kz)} jogos da liga pelo kazhe.lv, que fecham com a tabela "
                                                  f"publicada" if jogos_kz else "só a tabela final, sem os jogos da liga")})
        linhas.append((t, len(ordem), n_jogos, gols, 0, conferidas, divergentes, clubes.exibicao(campeao), ""))
        print(f"{t}: tabela final, {len(ordem)} clubes, {n_jogos} jogos ({len(jogos_kz)} do kazhe.lv), campeão {campeao}",
              flush=True)
    return linhas


# ------------------------------------------------------------------ 1991 (as matrizes da RSSSF)
# nome da RSSSF de 1991 (o começo, normalizado) -> chave; a Wikipédia (só a tabela final) liga os mesmos clubes
RS91 = [("forums", "Skonto"), ("pardaugava", "Pārdaugava"), ("vef", "VEF Rīga"), ("varpa", "Augšdaugavas NSS"),
        ("strautmala", "Blāzma"), ("jurnieks", "Jūrnieks"), ("auda", "Auda"), ("faless", "Faless"),
        ("eck", "Celtnieks Rīga"), ("daugava", "Daugava Riga"), ("olimpija", "Liepājas Metalurgs"),
        ("celtnieks daugavpils", "Dinaburg"), ("gauja", "Gauja"), ("torpedo", "Torpedo Rīga"), ("starts", "Starts"),
        ("sarkanais", "Sarkanais Kvadrāts"), ("rigas audums", "Rīgas Audums"), ("betons", "Betons"),
        ("apgaismes", "Apgaismes tehnika"), ("dizelists", "Dīzelists")]
LINHA_CRUZ91 = re.compile(r"^\s*(\d+)\.\s+(\S.*?)\s+((?:(?:-|#|\d+-\d+)\s*)+)$")
LINHA_TAB91 = re.compile(r"^\s*(\d+)\.\s+(\S.*?)\s+(\d+)-\s*(\d+)\s+\((\d+)-\s*(\d+)\)\s+(\d+)\s+(\d+)\s+(\d+)")


def clube91(nome: str) -> str:
    n = clubes._normal(nome)
    c = next((c for p, c in RS91 if n.startswith(p)), None)
    if c is None:
        raise SystemExit(f"1991: clube da RSSSF sem cadastro: {nome}")
    return c


def ler_1991() -> dict:
    """let91.html: as matrizes ("Cross-Tables") e as tabelas ("Final Tables") da 1ª fase (grupos A e B) e da 2ª (o grupo
    do título, com os resultados da 1ª fase entre os classificados, e o de rebaixamento, só com os jogos novos). "#" é o
    W.O. de 3-0."""
    txt = texto_rsssf(DADOS / "rsssf" / "let91.html")
    fase, modo, grupo = 0, None, None
    cruz, tabs = defaultdict(list), defaultdict(list)
    for l in txt.split("\n"):
        st = l.strip()
        if st == "First Phase":
            fase = 1
        elif st == "Second Phase":
            fase = 2
        elif st.startswith("Cross-Tables"):
            modo = "cruz"
        elif st.startswith("Final Tables"):
            modo = "tab"
        elif mg := re.match(r"^(Group [AB]|Championship|Relegation|Promotion/Relegation):", st):
            grupo = mg.group(1)
        if modo == "cruz" and grupo and (m := LINHA_CRUZ91.match(l)):
            cruz[(fase, grupo)].append((int(m.group(1)), m.group(2).strip(), m.group(3).split()))
        elif modo == "tab" and grupo and grupo != "Promotion/Relegation" and (m := LINHA_TAB91.match(l)):
            pos, nome, j, p, gp, gc, v, e, d = m.groups()
            tabs[(fase, grupo)].append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "pontos": int(p),
                                        "gols_pro": int(gp), "gols_contra": int(gc), "vitorias": int(v),
                                        "empates": int(e), "derrotas": int(d)})
    return {"cruz": cruz, "tabs": tabs}


def montar_1991(tab: dict, nomes: dict, ocorr: dict, camp_rs: dict) -> list[tuple]:
    """1991: 20 clubes em dois grupos de 10 (turno e returno); depois os 5 primeiros de cada grupo no grupo do título e os
    outros no de rebaixamento, em turno e returno contra os do outro grupo. O grupo do título leva os resultados da 1ª fase
    entre os classificados; o de rebaixamento, todos os da 1ª fase. Os jogos são os das matrizes da RSSSF (sem datas); a
    classificação é a da tabela da Wikipédia (o grupo do título e depois o de rebaixamento), com os números oficiais de cada
    grupo, conferidos com os jogos e com a RSSSF."""
    t, pts = "1991", DOIS
    L = ler_1991()
    W = ler_wiki(t)
    tbw = W["tbs"][0]
    sem_cadastro(t, [tbw])
    jogos, ocorr_t = [], ocorr[t]
    grupo_de = {}

    def matriz(chave, fase, grupo, so_novos):
        linhas = L["cruz"][chave]
        cs = [clube91(n) for _, n, _ in linhas]
        for c, (_, n, _) in zip(cs, linhas):
            nomes[c][f"rsssf:{n}"].add(t)
        res = []
        n_ = len(cs)
        for i, (_, _, cel) in enumerate(linhas):
            if chave[1] == "Relegation":   # (só os jogos contra o outro grupo: o resto em branco)
                k = cel.index("-")
                cols = list(range(n_ // 2, n_)) if i < n_ // 2 else list(range(0, n_ // 2))
                cel = [x for x in cel if x != "-"] if i < n_ // 2 else cel[:k]
            else:
                cols = [k for k in range(n_) if k != i]
                cel = [x for k, x in enumerate(cel) if k != i]
            if len(cel) != len(cols):
                raise SystemExit(f"1991: linha da matriz {chave} com {len(cel)} jogos para {len(cols)} colunas")
            for k, x in zip(cols, cel):
                m, v = cs[i], cs[k]
                if so_novos and grupo_de.get(m) == grupo_de.get(v):
                    continue   # (resultado da 1ª fase levado: conferido abaixo)
                if x == "#":
                    res.append({"m": m, "v": v, "gm": 3, "gv": 0, "fase": fase, "grupo": grupo, "wo": True})
                else:
                    a, b = map(int, x.split("-"))
                    res.append({"m": m, "v": v, "gm": a, "gv": b, "fase": fase, "grupo": grupo, "wo": False})
        return cs, res

    for g in ("Group A", "Group B"):
        cs, js = matriz((1, g), "Primeira fase", g[-1], False)
        for c in cs:
            grupo_de[c] = g
        jogos += js
    cs_t, js_t = matriz((2, "Championship"), "Grupo do título", None, True)
    cs_r, js_r = matriz((2, "Relegation"), "Grupo de rebaixamento", None, True)
    jogos += js_t + js_r
    # os resultados levados para o grupo do título (a matriz repete os da 1ª fase): conferidos com os da 1ª fase
    linhas = L["cruz"][(2, "Championship")]
    fase1 = {(j["m"], j["v"]): (j["gm"], j["gv"]) for j in jogos if j["fase"] == "Primeira fase"}
    for i, (_, _, cel) in enumerate(linhas):
        for k, x in enumerate(cel):
            m, v = cs_t[i], cs_t[k]
            if k != i and grupo_de[m] == grupo_de[v]:
                f1 = fase1.get((m, v))
                x_ = (3, 0) if x == "#" else tuple(map(int, x.split("-")))
                if f1 != x_:
                    ocorr_t.append(f"matriz do grupo do título: {m} x {v} {x} levado da 1ª fase, onde é {f1}")

    def conferir(js, linhas_rs, fonte, rot, quais=None):
        """Os números calculados x a tabela; o W.O. com e sem os gols do 3-0: fica o que fecha."""
        melhor = None
        for sem_gols in (False, True):
            for j in js:
                j["campo"] = (0, 0) if (j["wo"] and sem_gols) else None
            c_ = calcular(js, pts)
            erro = []
            for y in linhas_rs:
                c = y["clube"]
                meu = c_[c][:7]
                pub = [y["jogos"], y["vitorias"], y["empates"], y["derrotas"], y["gols_pro"], y["gols_contra"], y["pontos"]]
                if meu != pub:
                    erro.append(f"{c} tabela {pub} jogos {meu}")
            if melhor is None or len(erro) < len(melhor[1]):
                melhor = (sem_gols, erro)
        for j in js:
            j["campo"] = (0, 0) if (j["wo"] and melhor[0]) else None
        for e in melhor[1][:8]:
            ocorr_t.append(f"tabela ({rot}) da {fonte} x jogos — {e}")
        return not melhor[1]

    conferidas = divergentes = 0
    rs_tabs = L["tabs"]
    for chave, (fase, grupo, rot) in {(1, "Group A"): ("Primeira fase", "A", "1ª fase, grupo A"),
                                      (1, "Group B"): ("Primeira fase", "B", "1ª fase, grupo B"),
                                      (2, "Championship"): ("Grupo do título", None, "grupo do título"),
                                      (2, "Relegation"): ("Grupo de rebaixamento", None, "grupo de rebaixamento")}.items():
        linhas_rs = rs_tabs[chave]
        for y in linhas_rs:
            y["clube"] = clube91(y["nome"])
            nomes[y["clube"]][f"rsssf:{y['nome']}"].add(t)
        cs_ = {y["clube"] for y in linhas_rs}
        if fase == "Primeira fase":
            js = [j for j in jogos if j["fase"] == fase and j["grupo"] == grupo]
        elif fase == "Grupo do título":   # os jogos da 1ª fase entre os classificados, mais os novos
            js = [j for j in jogos if (j["fase"] == "Primeira fase" and {j["m"], j["v"]} <= cs_) or j["fase"] == fase]
        else:   # todos os jogos da 1ª fase dos clubes do grupo, mais os novos
            js = [j for j in jogos if (j["fase"] == "Primeira fase" and (j["m"] in cs_ or j["v"] in cs_))
                  or j["fase"] == fase]
        ok = conferir(js, linhas_rs, "RSSSF", rot)
        conferidas, divergentes = conferidas + ok, divergentes + (not ok)
        for y in linhas_rs:
            tab["tabelas_publicadas"].append({
                "temporada": t, "fase": fase, "grupo": grupo, "posicao": y["posicao"], "nome_fonte": y["nome"],
                "clube": clubes.exibicao(y["clube"]), "jogos": y["jogos"], "vitorias": y["vitorias"],
                "empates": y["empates"], "derrotas": y["derrotas"], "gols_pro": y["gols_pro"],
                "gols_contra": y["gols_contra"], "pontos": y["pontos"], "fonte": rsssf_url(t)})
        if fase != "Primeira fase":   # a tabela da Wikipédia (o título e depois o rebaixamento) x a da RSSSF
            w_ = tbw["ativos"][:10] if fase == "Grupo do título" else tbw["ativos"][10:]
            dif = []
            for x, y in zip(w_, linhas_rs):
                if x["clube"] != y["clube"] or pub_wiki(x, pts) != [y["jogos"], y["vitorias"], y["empates"], y["derrotas"],
                                                                     y["gols_pro"], y["gols_contra"], y["pontos"]]:
                    dif.append(f"{x['posicao']}º {x['clube']} {pub_wiki(x, pts)} x RSSSF {y['clube']}")
            if dif:
                divergentes += 1
                ocorr_t.append(f"tabela ({rot}) da Wikipédia x RSSSF — " + "; ".join(dif[:5]))
            else:
                conferidas += 1
            for x in w_:
                nomes[x["clube"]][f"wikipedia:{x['nome']}"].add(t)
                j_, v_, e_, d_, gp, gc, p = pub_wiki(x, pts)
                tab["tabelas_publicadas"].append({
                    "temporada": t, "fase": fase, "grupo": None, "posicao": x["posicao"] - (0 if fase == "Grupo do título" else 10),
                    "nome_fonte": x["nome"], "clube": clubes.exibicao(x["clube"]), "jogos": j_, "vitorias": v_,
                    "empates": e_, "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p, "fonte": url_wiki(t)})
    wo = [j for j in jogos if j["wo"]]
    ocorr_t.append(f"{len(wo)} W.O. de 3-0 nas matrizes da RSSSF (\"#\"): " + "; ".join(f"{j['m']} x {j['v']}" for j in wo)
                   + (" (as tabelas contam a vitória sem os gols)" if any(j["campo"] for j in wo) else
                      " (as tabelas contam os gols do 3-0)"))
    # classificação: a ordem da Wikipédia; os números oficiais de cada grupo (o do título com os 8 jogos levados da 1ª fase)
    ordem = [x["clube"] for x in tbw["ativos"]]
    campeao = ordem[0]
    nome_rs = camp_rs.get(t)
    if campeao_rs(nome_rs, t) != campeao:
        ocorr_t.append(f"campeão diferente na lista de campeões da RSSSF: {nome_rs} (classificação: {campeao})")
    # rebaixados: os 10 do grupo de rebaixamento, que não estão em 1992 (a liga passou de 20 para 12 clubes)
    em_1992 = {x["clube"] for x in ler_wiki("1992")["tbs"][0]["times"]}
    rebaixados = {c for c in ordem if c not in em_1992}
    ocorr_t.append(f"rebaixados: os {len(rebaixados)} clubes que não estão em 1992 (a liga passou de 20 para 12 clubes); a "
                   "RSSSF dá a barragem do Faless e do Auda com dois clubes da 2ª divisão (fora do escopo), com o resultado "
                   "\"Promotion / Relegation unknown\"")
    # (os números são os da RSSSF, que fecham com os jogos; a tabela da Wikipédia tem dois erros de um gol, acima)
    rs_clube = {y["clube"]: y for ch in ((2, "Championship"), (2, "Relegation")) for y in rs_tabs[ch]}
    for pos, x in enumerate(tbw["ativos"], 1):
        y = rs_clube[x["clube"]]
        j_, v_, e_, d_, gp, gc, p = (y["jogos"], y["vitorias"], y["empates"], y["derrotas"], y["gols_pro"], y["gols_contra"],
                                     y["pontos"])
        obs = ("números oficiais do grupo do título: os 8 jogos da 1ª fase contra os outros classificados, levados, mais os "
               "10 da 2ª fase" if pos <= 10 else
               "números oficiais do grupo de rebaixamento: os 18 jogos da 1ª fase, levados, mais os 10 da 2ª fase")
        tab["classificacao_final"].append({
            "temporada": t, "posicao": pos, "clube": clubes.exibicao(x["clube"]), "jogos": j_, "vitorias": v_,
            "empates": e_, "derrotas": d_, "gols_pro": gp, "gols_contra": gc, "pontos": p, "ajuste_pontos": 0,
            "situacao": "campeao" if x["clube"] == campeao else "rebaixado" if x["clube"] in rebaixados else None,
            "fonte": "Wikipédia (a ordem: o grupo do título, depois o de rebaixamento) + RSSSF (os números)",
            "observacao": obs})
    ordem_f = {"Primeira fase": 0, "Grupo do título": 1, "Grupo de rebaixamento": 2}
    jogos.sort(key=lambda j: (ordem_f[j["fase"]], j["grupo"] or "", j["m"], j["v"]))
    gols = 0
    for i, j in enumerate(jogos, 1):
        tab["partidas"].append({
            "id": f"1991-{i:04d}", "temporada": t, "fase": j["fase"], "grupo": j["grupo"], "rodada": None, "data": None,
            "hora": None, "mandante": clubes.exibicao(j["m"]), "visitante": clubes.exibicao(j["v"]),
            "gols_mandante": j["gm"], "gols_visitante": j["gv"], "penaltis_mandante": None, "penaltis_visitante": None,
            "resultado_especial": "awd" if j["wo"] else None, "estadio": None, "cidade": None, "publico": None,
            "fonte": "RSSSF", "fonte_id": None, "gols_texto": None,
            "observacao": ("W.O.: \"# = awarded 3-0\" na matriz da RSSSF" + (" (sem os gols nas tabelas)" if j["campo"] else "")
                           if j["wo"] else None) or "matriz da RSSSF (let91.html), sem data",
            "arbitro": None, "_derrota_dois": False})
        gols += j["gm"] + j["gv"]
    for k, (f, tipo, ng) in enumerate((("Primeira fase", "grupos", 2), ("Grupo do título", "grupos", 1),
                                        ("Grupo de rebaixamento", "grupos", 1)), 1):
        tab["fases"].append({"temporada": t, "ordem": k, "fase": f, "tipo": tipo, "num_grupos": ng,
                             "formato_serie": "pontos_corridos",
                             "criterio": "pontos (a ordem da tabela publicada)" + ("" if k == 1 else
                                                                                   "; resultados levados da 1ª fase")})
    tab["edicoes"].append({
        "temporada": t, "ano_inicio": 1991, "ano_fim": 1991, "nome_oficial": nome_oficial(t), "num_clubes": len(ordem),
        "pontos_vitoria": 2, "pontos_empate": None, "pontos_derrota": None,
        "formato": "dois grupos de 10 (turno e returno); depois os 5 primeiros de cada grupo no grupo do título e os outros "
                   "no de rebaixamento, em turno e returno contra os do outro grupo, levando os resultados da 1ª fase (o do "
                   "título, só entre os classificados); sem datas (só as matrizes da RSSSF)",
        "campeao": clubes.exibicao(campeao), "vice": clubes.exibicao(ordem[1]), "co_campeao": None,
        "fontes": "RSSSF + Wikipédia", "observacao": None, "oficial": None})
    tab["conferencia"].append({"temporada": t, "jogos": len(jogos), "jogos_esperados": 280, "tabelas_conferidas": conferidas,
                               "tabelas_divergentes": divergentes, "gols": gols, "gols_com_autor": 0,
                               "observacao": f"campeão {clubes.exibicao(campeao)}; lista da RSSSF: {nome_rs or '—'}"})
    print(f"1991: {len(jogos)} jogos, {len(ordem)} clubes, tabelas {conferidas} ok / {divergentes} div, campeão {campeao}",
          flush=True)
    return [(t, len(ordem), len(jogos), gols, 0, conferidas, divergentes, clubes.exibicao(campeao), "")]



if __name__ == "__main__":
    main()
