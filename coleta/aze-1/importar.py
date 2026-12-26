"""Monta o pacote do campeonato azerbaijano (aze-1), 1992 a 2025/26, e o relatório docs/coleta/aze-1.md.

Escopo (Guilherme, 16/12/2026, opção A e identidade 1): ver coleta/aze-1/edicoes.py. A Top League (1992 a 2006/07) e a
Premier League (desde 2007/08), as 33 temporadas com campeão, pelo calendário do ogol (data, hora e rodada), conferido
com a matriz de resultados da Wikipédia (en). Fora 2001/02 (abandonado, resultados anulados) e 2002/03 (não houve).
Tabelas publicadas: Wikipédia (ordem oficial, punições) e RSSSF (a página de cada temporada), casadas pelo nome e pelos
números. Campeões: RSSSF (azerchamp.html); artilheiros: a lista de campeões do artigo da liga na Wikipédia.
Sem a ESPN e sem o football-data (não têm a liga azerbaijana): sem autores dos gols nem cartões.

Parecer da revisão de 26/12/2026 (AZE1-001 a AZE1-014; código comum de 26/12): rebaixado só na zona de queda
(rebaixados.situacao_queda, ZONA_QUEDA, SAIDAS, READMITIDOS); a ordem da RSSSF e da Wikipédia ru quando concordam contra a en
(ordem.ordem_oficial); a tabela publicada da última fase (ULTIMA_FASE, D-74); os W.O. da nota e da célula da matriz
(fora_de_campo); o jogo extra de 2000/01 (DESEMPATE_EXTRA); os W.O. de 1993/94 pela matriz da RSSSF; datas e mando do ogol
pelo transfermarkt e pela RSSSF juntos (datas.data_por_fontes e corrigir_par); artilheiros só com 2 fontes (D-75: a
Wikipédia ru e a RSSSF); 1993 pelos pontos por jogo (D-247).

Uso: python coleta/aze-1/importar.py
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
import clubes_aze as clubes  # noqa: E402
import casar_tabela  # noqa: E402
import datas as datas_c  # noqa: E402
import fora_de_campo  # noqa: E402
import fuso  # noqa: E402
import notas_wiki  # noqa: E402
import ordem as ordem_c  # noqa: E402
import rebaixados as rebaix  # noqa: E402
import transfermarkt  # noqa: E402
import wiki_gre  # noqa: E402
import wiki_ru  # noqa: E402
from edicoes import (DADOS, GRUPOS, INTERROMPIDA, RAIZ, TEMPORADAS, ano_fim, ano_inicio, nome_oficial,  # noqa: E402
                     rsssf_nome, wiki_titulo)
from pacote import gravar  # noqa: E402
from wiki_tabela import _fecha, _num, limpar  # noqa: E402
from wiki_tabela import resultados as wiki_resultados  # noqa: E402
from wiki_tabela import tabelas as wiki_tabelas  # noqa: E402

PACOTE = DADOS / "pacote"
RELATORIO = RAIZ / "docs" / "coleta" / "aze-1.md"
OSLO = ZoneInfo("Asia/Baku")   # fuso dos jogos (o nome vem do importador do nor-1)
LONDRES = ZoneInfo("Europe/London")
DOIS, TRES = (2, 1, 0), (3, 1, 0)
PENALTIS: set = set()
MEIA_NOITE: dict = defaultdict(list)   # jogos com a hora do ogol de quando ele não a tem
PROXIMA = "2026/27"   # a temporada depois da última do escopo (o ogol já tem: só para saber quem caiu)
# dois grupos, a final e a disputa do 3º lugar (jogo único)
FINAL_GRUPOS = {"1993"}   # dois grupos, semifinais e final
# (sem divisão dos pontos ao meio: os grupos finais levam os pontos da fase regular)
METADE: set = set()
# o play-off pela vaga na Liga Europa depois da liga (semifinais e final no ogol): fora do campeonato
PLAYOFF_EUROPA: set = set()
# jogo do ogol numa fase à parte: (temporada, código da fase) -> fase. 2004/05: Neftçi e Xəzər Lənkəran empataram em
# pontos no 1º lugar e decidiram o título num jogo extra
DESEMPATE_OGOL = {("2004/05", "POff"): "Desempate da final"}
# jogo extra pelo título fora da matriz e do ogol (AZE1-007): temporada -> [(data, mandante, visitante, nome na RSSSF, nome na
# RSSSF, gols, gols, observação)]
# (fase "Desempate", fora dos números da classificação, como os jogos de ouro do kaz-1)
DESEMPATE_EXTRA: dict[str, list[tuple]] = {
    "2000/01": [("2001-05-15", "Şəmkir", "Neftçi Bakı", "Shamkir", "Neftchi", 1, 0,
                 "jogo extra pelo título (Şəmkir e Neftçi Bakı empatados com 51 pontos), em Sumqayıt, no estádio Mehdi "
                 "Hüseynzadə, campo neutro; gol contra de Arif Asadov (Neftçi Bakı) aos 21 minutos (RSSSF: \"Championship "
                 "Playoff [Sumgayit, May 15] Shamkir 1-0 Neftchi [Arif Asadov 21og]\"; Wikipédia ru: «золотой матч», 15/05/2001, "
                 "1:0, 12.000 espectadores)")],
}
# o ogol só tem os jogos desde 2003/04 (as edições de antes vêm vazias): antes, a matriz da Wikipédia, sem datas
OGOL_DESDE = "2003/04"

ORDEM_FASES = {"Liga": 0, "Fase regular": 0, "Primeira fase": 0, "Grupo do título": 4, "Grupo intermediário": 5, "Grupo de rebaixamento": 6,
               "Desempate": 7, "Semifinal": 8, "Disputa do 3º lugar": 9, "Final": 10, "Desempate da final": 11}
# jogo do ogol com data ou placar errados, pelo código: id -> (data, gols, gols, motivo)
CORRIGE_OGOL: dict[str, tuple] = {
    "6149591": ("2018-12-03", 0, 0, "o ogol dá \"SUSP\" sem placar em 19/04/2019 (o dia do jogo da 25ª rodada entre os "
                                    "dois); data e placar da RSSSF (13ª rodada, 0-0), placar igual ao da matriz da Wikipédia"),
    "11332585": ("2025-10-04", 1, 0, "o ogol dá 20/03/2026 (o dia do jogo da 25ª rodada entre os dois); data da RSSSF "
                                     "(7ª rodada)"),
}
# mando e placar do ogol trocados, sem a matriz da Wikipédia na temporada: id -> (mandante, visitante, gols, gols, motivo)
CORRIGE_MANDO: dict[str, tuple] = {}
# jogo do ogol cujo mando a matriz da Wikipédia inverte, mas que outra fonte confirma (fica o do ogol): id -> motivo
MANDO_OGOL_CERTO: dict[str, str] = {}
# avisos da leitura do ogol (jogos corrigidos ou deixados de fora), para o relatório: temporada -> [texto]
OGOL_AVISOS: dict[str, list[str]] = defaultdict(list)
# jogos que o ogol tem sem placar ("ANU" anulado, "ADI" adiado), fora do calendário: temporada -> [jogo]
SEM_PLACAR_OGOL: dict[str, list[dict]] = defaultdict(list)
# clube trocado pelo ogol numa temporada: (temporada, código do ogol) -> (chave certa, motivo)
OGOL_CLUBE_ERRADO: dict[tuple, tuple[str, str]] = {}
# rodada do ogol trocada: id -> (rodada, motivo)
CORRIGE_RODADA: dict[str, tuple[int, str]] = {
    # 2024/25 Zirə x Şamaxı (AZE1-008): o ogol troca as rodadas dos dois jogos do par (as datas estão certas); a RSSSF
    # (azer2025, rodada a rodada) e as datas dos outros jogos de cada rodada no próprio ogol (a 4ª de 23 a 25/08, a 12ª de 01 a
    # 03/11) dão a rodada certa. O transfermarkt põe os dois jogos em 02/11/2024 (erro dele num dos dois)
    "10296449": (4, "o ogol dá a 12ª; RSSSF: \"Round 4\" Zirə 0-1 Şamaxı, e a 4ª rodada do ogol foi de 23 a 25/08/2024"),
    "10296410": (12, "o ogol dá a 4ª; RSSSF: \"Round 12 [Nov 2]\" Şamaxı 0-2 Zirə, e a 12ª rodada do ogol foi de 01 a 03/11/2024"),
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
# o mesmo jogador com dois nomes (AZE1-009): Mahir Madatov passou a Mahir Emreli em 2019 (a Wikipédia ru dá Эмрели nas duas)
ARTILHEIROS_NOME: dict[str, str] = {"Mahir Madatov": "Mahir Emreli"}
CAMPEAO_RSSSF: dict[str, str] = {}
# (temporada, mandante, visitante, data) -> (gols, gols, motivo): placar oficial de jogo decidido fora de campo
DECIDIDOS: dict[tuple, tuple] = {
    ("2025/26", "İmişli", "Sumqayıt", "2025-09-13"): (0, 3, "resultado técnico, 0-3; o placar de campo, 1-0, foi anulado "
                                                         "(RSSSF: \"Technical result. Original score (1-0) canceled\"); as "
                                                         "tabelas da Wikipédia e da RSSSF contam o 0-3, e a matriz da "
                                                         "Wikipédia ainda dá o 1-0"),
}
# clube que não está na temporada seguinte sem ter caído em campo (D-18; regra HUN1-004): o motivo e a fonte
NAO_REBAIXADOS: dict[tuple, str] = {
    ("1994/95", "ABN Bərdə"): "desistiu antes do fim do campeonato (RSSSF: \"Pambygchi withdrew before the end of the championship\")",
    ("1997/98", "Xəzri Buzovna"): ("desistiu depois de 8 rodadas, e a seleção sub-18 ficou com a vaga (RSSSF: \"Khazri withdrew "
                                   "after 8 rounds; their place was taken by U18\")"),
    ("1998/99", "Şahdağ Qusar"): ("desistiu depois do 1º turno (Wikipédia: \"withdrew after the first round fixtures\"); os jogos "
                                  "que faltavam viraram W.O."),
    ("1999/00", "ANS Pivani Bakı"): ("dissolvido por problemas financeiros (RSSSF: \"ANS Pivani ceased to be due to financial "
                                     "problems\"), o que salvou do rebaixamento o Xəzər Universiteti"),
    ("2000/01", "Şahdağ Qusar"): ("desistiu depois da pausa de inverno; os jogos que faltavam viraram W.O. (RSSSF: \"Shahdagh "
                                  "withdrew after the winter break\")"),
    ("2004/05", "Şəfa Bakı"): ("desistiu na pausa de inverno por razões financeiras; os jogos que faltavam viraram 0-3 (Wikipédia: "
                               "\"Safa withdrew during the winter break for financial reasons\")"),
    ("2006/07", "İmişli"): "dissolvido: a UEFA declarou o MKT-Araz extinto em 13/08/2007 (Wikipédia, 2007/08)",
    ("2007/08", "Viləş Masallı"): ("desistiu de 2008/09 em 08/07/2008, por problemas financeiros e de competição "
                                   "(Wikipédia, 2008/09)"),
    ("2010/11", "Muğan Salyan"): ("desistiu de 2011/12 por falta de patrocínio e foi substituído pelo Simurq (Wikipédia, "
                                  "18/07/2011)"),
    ("2015/16", "Rəvan Bakı"): ("teve a licença para 2016/17 negada, e nenhum clube da 2ª divisão ficou com a vaga (Wikipédia, "
                                "13/06/2016)"),
    ("2014/15", "Simurq Zaqatala"): ("recusou-se a disputar 2015/16 por problemas financeiros e foi substituído pelo Rəvan Bakı "
                                     "(Wikipédia, 21/06/2015)"),
    # (revisão de 26/12/2026, D-18, AZE1-001)
    ("1993", "Daşqın Zaqatala"): ("rebaixado pela federação por problemas financeiros, fora da zona de queda (Wikipédia: "
                                  "\"Daşqın Zaqatala were relegated due to their financial problems\"), o que salvou o "
                                  "Şahdağ Qusar (Neftəqaz)"),
    ("2014/15", "Araz-Naxçıvan"): ("desistiu da liga em 03/11/2014, com os resultados anulados (Wikipédia; ANULADOS_OGOL)"),
    ("2003/04", "Lokomotiv İmişli"): ("excluído do campeonato depois da 15ª rodada, com os jogos que faltavam em 0-3 (RSSSF: "
                                      "\"Lokomotiv were taken out of the championship after round 15\"), e dissolvido "
                                      "(Wikipédia: \"Team Dissolved\")"),
}
# a zona de queda quando a marca da tabela da Wikipédia não serve (D-18; AZE1-001): temporada -> (clubes, prova)
ZONA_QUEDA: dict[str, tuple[set, str]] = {
    "1993": ({"Avey Ağstafa", "Azneftyağ Bakı", "Ümid Cəlilabad", "İnşaatçı Sabirabad", "Boz Qurd Samux", "Şahdağ Qusar"},
             "os 3 últimos de cada grupo (Wikipédia: \"the bottom three clubs were relegated\"); a tabela marca o Daşqın "
             "Zaqatala, rebaixado por problemas financeiros, e não o Şahdağ, que ficou"),
    "1996/97": ({"Pambıqçı Neftçala", "Azerbaijan U-18"},
                "o 15º e o 16º (RSSSF: \"Relegated\"; Wikipédia ru: \"Зона вылета\"); o 13º e o 14º jogaram o play-off "
                "de rebaixamento e ficaram"),
    "1997/98": ({"Energetik Mingəçevir", "Azerbaijan U-18", "ABN Bərdə"},
                "RSSSF: \"Relegated: Kur Nur (Mingachevir), U18 and Garabagh (Barda)\"; a Wikipédia en marca o U-18 e o "
                "Qarabağ Bərdə e diz que o Kür-Nur desistiu no fim da temporada"),
    "1999/00": ({"Şamaxı", "MOİK Bakı"}, "o 11º e o 12º, abaixo da linha da RSSSF (\"Relegated\")"),
    "2000/01": ({"Araz-Naxçıvan", "Şahdağ Qusar"},
                "o 10º e o 11º, abaixo da linha da RSSSF; Wikipédia ru: \"Вылет в Первый дивизион\""),
    "2003/04": ({"Lokomotiv İmişli"}, "o 14º, abaixo da linha da RSSSF (o Turan Tovuz, 13º, ficou acima)"),
    "2004/05": ({"MOİK Bakı", "Adliyyə Bakı", "Bakılı Bakı", "Şəfa Bakı"},
                "do 15º ao 18º, abaixo da linha da RSSSF (\"Relegated\"); a tabela da Wikipédia marca o Karat Bakı (10º) e "
                "o Şəmkir (13º), que desistiram, e não o MOİK Bakı"),
}
# fora da zona e fora da temporada seguinte: o motivo da saída (D-18) -> "não caiu: <motivo>"
SAIDAS: dict[tuple, str] = {
    ("1997/98", "Energetik Mingəçevir"): "desistiu no fim da temporada (Wikipédia: \"Team withdrew at the end of the season\")",
    ("1999/00", "Xəzər Sumqayıt"): ("desistiu de 2000/01 (RSSSF 2000/01: \"Kimyachi announced they are not prepared to take part "
                                   "in the championship\"; Wikipédia ru 2000/01)"),
    ("2003/04", "Xəzər Sumqayıt"): ("dissolvido (Wikipédia: \"Team Dissolved\"; RSSSF 2004/05: \"Xazar Sumqayit who collapsed "
                                   "due to financial difficulties\")"),
    ("2004/05", "Karat Bakı"): ("desistiu de 2005/06 por problemas financeiros (RSSSF 2005/06: \"FK Samkir, Karat Baki and "
                                "Energetik all withdrew due to financial troubles\")"),
    ("2004/05", "Şəmkir"): ("desistiu de 2005/06 por problemas financeiros (RSSSF 2005/06: \"FK Samkir, Karat Baki and Energetik "
                            "all withdrew due to financial troubles\")"),
}
# na zona de queda e na temporada seguinte: o motivo da readmissão (D-18 d) -> "rebaixado em campo, readmitido: <motivo>"
READMITIDOS: dict[tuple, str] = {
    ("1993", "Şahdağ Qusar"): ("ficou com a vaga do Daşqın Zaqatala, rebaixado por problemas financeiros (Wikipédia: "
                               "\"Nefteqaz were spared relegation\")"),
    ("1995/96", "MOİK Bakı"): "a liga passou de 11 para 16 clubes em 1996/97 (não houve rebaixamento)",
    ("1995/96", "Pambıqçı Neftçala"): "a liga passou de 11 para 16 clubes em 1996/97 (não houve rebaixamento)",
    ("1996/97", "Azerbaijan U-18"): ("a seleção sub-18 manteve o lugar (Wikipédia ru: \"Команда U-18 сохранила место в высшей "
                                     "лиге\")"),
    ("1999/00", "Şamaxı"): ("ficou com a vaga do ANS Pivani Bakı, dissolvido (RSSSF: \"Hazar Universiteti later saved from "
                            "relegation due to dissolving of ANS Pivani\")"),
    ("2000/01", "Araz-Naxçıvan"): "jogou a liga de 2001/02, abandonada e com os resultados anulados (Wikipédia ru 2001/02)",
    ("2004/05", "MOİK Bakı"): ("admitido em 2005/06 para deixar par o número de clubes (RSSSF 2005/06: \"MOIK were admitted to "
                               "make the number of participants even\")"),
    ("2010/11", "Simurq Zaqatala"): "ficou com a vaga do Muğan Salyan, que desistiu de 2011/12 (Wikipédia)",
    ("2011/12", "Sumqayıt"): ("não houve rebaixamento: nenhum clube da 2ª divisão foi admitido (RSSSF: \"no relegation as no "
                              "clubs from the 2nd level were admitted\")"),
    ("2011/12", "Turan Tovuz"): ("não houve rebaixamento: nenhum clube da 2ª divisão foi admitido (RSSSF: \"no relegation as no "
                                 "clubs from the 2nd level were admitted\")"),
}
REBAIXADOS_SEM_SEGUINTE: dict[str, tuple[set, str]] = {}
# temporadas em que "rebaixado" é a marca da Wikipédia (a seguinte só veio dois anos depois)
REBAIXADOS_PELA_MARCA = {"2000/01"}
PUBLICADOS_CONFIRMADOS: dict[str, tuple[set, str]] = {}
PONTOS_OFICIAIS: dict[tuple, tuple[int, str]] = {}
JOGOS_SEM_PONTOS: dict[str, list[tuple[str, str, str]]] = {}
PENALTI_VENCEDOR: dict[tuple, tuple[str, str]] = {}
PUNICAO_DEVOLVIDA: dict[tuple, str] = {}
DIVERGENCIAS: dict[str, str] = {}
# artilheiro que a Wikipédia en dá errado e duas outras fontes conferem (D-75; AZE1-009): temporada -> [(jogador, clube ou
# None, gols, fonte)]; a lista da en da temporada sai inteira
ARTILHEIRO_CERTO: dict[str, list[tuple]] = {
    "1994/95": [("Nazim Aliyev", "Neftçi Bakı", 27, "RSSSF (azer95: \"Nazim Aliev (Neftchi) 27\") e Wikipédia ru; a Wikipédia en "
                                                   "dá 26")],
    "1995/96": [("Nazim Aliyev", None, 23, "RSSSF (azer96: \"Nazim Aliev (Neftchi/Garabag) 23\") e Wikipédia ru (pelo Neftçi "
                                           "Bakı e pelo Qarabağ)"),
                ("Fazil Parvarov", "Kəpəz", 23, "Wikipédia (Azerbaijan Premier League) e Wikipédia ru"),
                ("Rovshan Ahmadov", "Kəpəz", 23, "Wikipédia (Azerbaijan Premier League) e Wikipédia ru")],
}
ARTILHEIRO_DIVERGE: dict[str, str] = {}
POSICAO_OFICIAL: dict[str, dict[str, tuple[int, str]]] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1995/96": ["a liga passou de 11 para 16 clubes em 1996/97: o MOİK Bakı e o Pambıqçı Neftçala, marcados como rebaixados na "
                "tabela da Wikipédia, jogaram 1996/97 (não houve rebaixamento)"],
    "2000/01": ["sem campeonato válido em 2001/02 (abandonado, resultados anulados) e em 2002/03 (não houve): os rebaixados são a "
                "marca da tabela da Wikipédia, não a ausência em 2003/04"],
    "2004/05": ["Neftçi Bakı e Xəzər Lənkəran empataram em pontos no 1º lugar: o título foi decidido num jogo extra (Neftçi 2-1)"],
    "2010/11": ["o Simurq Zaqatala, marcado como rebaixado, jogou 2011/12 no lugar do Muğan Salyan, que desistiu (Wikipédia)"],
    "1997/98": ["rebaixados como na RSSSF (\"Relegated: Kur Nur, U18 and Garabagh (Barda)\"); a tabela da Wikipédia marca o "
                "Xəzri Buzovna, que desistiu depois de 8 rodadas"],
    "2011/12": ["não houve rebaixamento: nenhum clube da 2ª divisão foi admitido na Premyer Liqası (RSSSF: \"no relegation as "
                "no clubs from the 2nd level were admitted\"); a tabela da Wikipédia marca o Sumqayıt e o Turan Tovuz"],
}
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
EPOCAS: dict[str, list[tuple[str, str, str]]] = {
    "ABN Bərdə": [("Pambıqçı Bərdə", "1992", "1996/97"), ("Qarabağ Bərdə", "1997/98", "1997/98")],
    "ANS Pivani Bakı": [("Nicat Maştağa", "1992", "1993/94"), ("Bakı Fəhləsi", "1994/95", "1999/00")],
    "Azneftyağ Bakı": [("Tərəqqi Bakı", "1992", "1992")],
    "Energetik Mingəçevir": [("Kür", "1992", "1994/95"), ("Kür-Nur", "1993/94", "1997/98")],
    "FK Bakı": [("Polis Akademiyası", "1996/97", "1996/97"), ("Dinamo Bakı", "1997/98", "2003/04")],
    "Kəpəz": [("FK Gəncə", "2000/01", "2010/11")],
    "Qarabağ": [("Qarabağ Ağdam", "1992", "2000/01")],
    "Şahdağ Qusar": [("Neftəqaz", "1992", "1993/94")],
    "Şamaxı": [("Xəzər Universiteti", "1999/00", "2003/04"), ("İnter Bakı", "2004/05", "2016/17"), ("Keşla", "2017/18", "2020/21")],
    "Şüvəlan": [("Olimpik Bakı", "2005/06", "2008/09"), ("Olimpik-Şüvəlan", "2009/10", "2009/10"), ("AZAL", "2010/11", "2016/17")],
    "Standard Sumqayıt": [("Standard Bakı", "2007/08", "2008/09")],
    "Xəzər Sumqayıt": [("Kimyaçı Sumqayıt", "1999/00", "1999/00")],
    "İmişli": [("MKT-Araz", "2004/05", "2006/07")],
}

COMPETICAO = {
    "slug": "aze-1", "nome": "Campeonato Azerbaijano", "nome_curto": "Azerbaijano", "tipo": "liga", "nivel": 1,
    "pais": "AZE", "pais_nome": "Azerbaijão", "regiao": None, "confederacao": "UEFA",
    "rotulo_painel": "Azerbaijano", "menu_painel": "Azerbaijão · 1ª divisão",
    "do_painel": "do Campeonato Azerbaijano", "o_painel": "o Campeonato Azerbaijano",
    "observacao": "A liga do Azerbaijão independente: a Top League de 1992 a 2006/07 e a Premier League desde 2007/08. "
                  "Não inclui 2001/02 (abandonado, com os resultados anulados), 2002/03 (não houve) nem os campeonatos "
                  "da república soviética do Azerbaijão (1928 a 1991), abaixo da liga soviética.",
}


def faixa(rotulos) -> str:
    a = sorted(rotulos, key=TEMPORADAS_ORDEM.get)
    return f"{a[0]}-{a[-1]}" if a[0] != a[-1] else a[0]


TEMPORADAS_ORDEM = {t: i for i, t in enumerate(TEMPORADAS + [PROXIMA])}
LIGA = list(TEMPORADAS)


def pontos(t: str) -> tuple[int, int, int]:
    return TRES if ano_inicio(t) >= 1994 else DOIS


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
    for mm in re.finditer(r"\{\{\s*#invoke:\s*sports results\s*\|", tm, flags=re.I):
        bloco = tm[mm.start():_fecha(tm, mm.start())]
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
            mm_ = list(re.finditer(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=", antes))
            if mm_ and "\n" not in antes[mm_[-1].end():]:
                txt_n = re.sub(r"<ref.*?(?:</ref>|/>)|\{\{.*?\}\}", "", dentro, flags=re.S)
                txt_n = re.sub(r"^\s*name\s*=\s*[^|]*\|?", "", txt_n).strip()
                if txt_n:
                    notas_efn[(mm_[-1].group(1), mm_[-1].group(2))] = limpar(txt_n)
            limpo = limpo[:me.start()] + limpo[fim:]
        limpo = re.sub(r"\{\{\s*(?:efn|refn|sfn|note|cref|ref label|abbr)[^{}]*\}\}", "", limpo, flags=re.I)
        # W.O. ("+:-" = vitória do mandante, "-:+" = do visitante, sem gols nas tabelas): 3-0 com os gols de campo 0-0
        wo = {(a, b): x for a, b, x in re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*([+-])\s*:\s*[+–-]", limpo)}
        # a célula que marca ela mesma o resultado técnico ("[[Walkover|3–0]]", 2014/15 Sumqayıt x Qarabağ: AZE1-006)
        cel_wo = {(a, b): fora_de_campo.celula(x) for a, b, x in
                  re.findall(r"\|\s*match_([^_|=\s]+)_([^_|=\s]+)\s*=\s*(\[\[\s*[Ww]alk ?over\s*\|[^\]]*\]\])", bloco)}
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
            for gm, gv in pl:
                n = notas.get((a, b), "")
                k = tuple(n.split("_"))
                if len(k) == 2 and k in notas:
                    n = notas[k]
                jogos.append({"m": ma, "v": mb, "nm": g["nomes"].get(a, a), "nv": g["nomes"].get(b, b), "gm": gm, "gv": gv,
                              "pen": pens.get((a, b)), "nota": limpar(n) or None, "wo": (a, b) in wo,
                              "cel": cel_wo.get((a, b))})
        for trecho, a, b, motivo in TROCA_MATRIZ.get(t, []):   # dois clubes com os jogos trocados na matriz
            if trecho in " / ".join(caminho(mm.start()) or []):
                sw = {a: b, b: a}
                for j in jogos:
                    # (os jogos entre os dois ficam: em 1989/90 eles batem com o ogol)
                    if {j["m"], j["v"]} & {a, b} and {j["m"], j["v"]} != {a, b}:
                        j["m"], j["v"] = sw.get(j["m"], j["m"]), sw.get(j["v"], j["v"])
                        j["troca"] = f"a matriz da Wikipédia troca os jogos do {a} e do {b}: {motivo}"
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


def carregar_ogol(t: str) -> list[dict]:
    res = []
    for o in json.loads((DADOS / "ogol" / f"aze1_{t.replace('/', '-')}.json").read_text(encoding="utf-8")):
        # "ANU" no ogol é o jogo decidido fora de campo (W.O., não jogado): fica no calendário, sem placar, e
        # ganha o da matriz da Wikipédia; menos as rodadas que não houve depois da interrupção de 2021/22 (19 a 30)
        anu_jogo = o["resultado"] == "ANU" and not (t in INTERROMPIDA and (o.get("rodada") or 0) > 18)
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
        if m is None or v is None:
            raise SystemExit(f"{t}: clube do ogol sem cadastro: {o['mandante']} ({o['mandante_id']}) x "
                             f"{o['visitante']} ({o['visitante_id']})")
        corr = CORRIGE_OGOL.get(str(o["id"]))
        if corr:
            OGOL_AVISOS[t].append(f"{m} x {v}: data corrigida para {corr[0]} ({corr[3]})")
            o = dict(o, data=corr[0], gols_mandante=corr[1], gols_visitante=corr[2])
        mando = CORRIGE_MANDO.get(str(o["id"]))
        if mando:
            m, v = mando[0], mando[1]
            o = dict(o, mandante=o["visitante"], visitante=o["mandante"], gols_mandante=mando[2], gols_visitante=mando[3])
        r = re.match(r"^R(\d+)$", o["fase"] or "")
        rod = CORRIGE_RODADA.get(str(o["id"]))
        if corr:   # (o placar só muda quando o motivo diz)
            ob = f"data corrigida: {corr[3]}"
        res.append({"data": o["data"], "hora": o.get("hora") or None, "m": m, "v": v, "nm": o["mandante"], "nv": o["visitante"],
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
        if fora and cand[0][4][5:] == j["data"][5:] and cand[0][4] != j["data"]:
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
    """(Sem uso no aze-1: o football-data não tem a liga azerbaijana.)"""
    res = defaultdict(list)
    arq = DADOS / "football-data" / "AZE.csv"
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
    for arq in sorted((DADOS / "espn").glob("aze1_*.json")):
        jogos = []
        for j in json.loads(arq.read_text(encoding="utf-8")):
            if j["situacao"] not in ("STATUS_FULL_TIME", "STATUS_FINAL"):
                continue
            utc = datetime.fromisoformat(j["data_hora"].replace("Z", "+00:00"))
            jogos.append(dict(j, data=utc.astimezone(OSLO).date().isoformat(), utc=utc, gm=int(j["gols_mandante"]),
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
    """azerchamp.html (UTF-16), a parte "as independent championship": "1992    Neftçi Bakı", "1993/94 Turan Tovuz",
    "2001/02   championship abandoned" (fica fora)."""
    t = texto_rsssf(DADOS / "rsssf" / "azerchamp.html")
    t = t[t.find("as independent championship"):t.find("Number of Titles")]
    res = {}
    for m in re.finditer(r"^(\d{4})(?:/(\d{2}))?\s+(\S.*?)\s*$", t, re.M):
        a = int(m.group(1))
        chave = f"{a}/{str(a + 1)[-2:]}" if m.group(2) else m.group(1)
        if not re.match(r"(?i)championship abandoned|not played", m.group(3)):
            res[chave] = m.group(3)
    return res


def texto_rsssf(arq: Path) -> str:
    """(As páginas desde 2022/23 vêm em UTF-16, com o BOM.)"""
    raw = arq.read_bytes()
    txt = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "")


def pagina_rsssf(t: str) -> tuple[str, str] | None:
    """Texto da página da temporada na RSSSF (rsssf_nome em edicoes.py; a mesma página traz depois a copa e as divisões
    de baixo)."""
    nome = rsssf_nome(t)
    arq = DADOS / "rsssf" / f"{nome}.html"
    return (texto_rsssf(arq), f"https://www.rsssf.org/tablesa/{nome}.html") if arq.exists() else None


# nomes curtos das páginas de temporada da RSSSF que o cadastro não reconhece sozinho
RSSSF_APELIDOS: dict[str, str] = {
    # rodada a rodada (as datas, desde 2003/04): os nomes curtos de cada página
    "xazar sum": "Xəzər Sumqayıt", "xazar uni": "Şamaxı", "nefci": "Neftçi Bakı", "xazar": "Xəzər Lənkəran",
    "xäzär": "Xəzər Lənkəran", "gilan": "Qəbələ", "omik": "MOİK Bakı", "keşlə": "Şamaxı",
    # a matriz de 1993/94 (os dois W.O. do İnşaatçı Bakı com o Viləş Masallı: AZE1-005)
    "vilyazh masally": "Viləş Masallı", "kyur-nur mingechaur": "Energetik Mingəçevir", "kyumruk kakhi": "Kürmük Qax",
    "avtomobilchi yevlakh": "Avtomobilçi Yevlax", "baki fekhlesi mashtagi": "ANS Pivani Bakı",
    "khazri-eltazhd buzavna": "Xəzri Buzovna", "shakhdag kusary": "Şahdağ Qusar", "pambygchi barda": "ABN Bərdə",
}


MESES = {m: i for i, m in enumerate(("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"), 1)}
# fim da 1ª divisão na página da temporada (depois vêm a copa e as divisões de baixo)
FIM_LIGA_RS = re.compile(r"(?im)^\s*(?:az[əä]rbaycan kuboku|bizon|azerbaijan cup|birinci divizion|second level|first league|"
                         r"az[əä]rbaycan liqa|top scorers|promotion/relegation playoff)")
LIGA_DE: dict[str, set] = {}   # clubes da 1ª divisão de cada temporada (o main preenche): para os nomes curtos da RSSSF


def nome_rs_curto(s: str, t: str) -> set:
    """O nome da página da temporada ("Xəzər", "İnter", "Bakı") pelo cadastro; sem casar, o único clube da temporada cujo nome
    começa por ele ("Xəzər" em 2009/10 = Xəzər Lənkəran)."""
    c = nome_rs(s, t)
    if c:
        return c
    n = clubes._normal(s)
    cand = [k for k in LIGA_DE.get(t, ()) if clubes._normal(k) == n or clubes._normal(k).startswith(n + " ")]
    return set(cand) if len(cand) == 1 else set()


def jogos_rsssf(t: str) -> list[dict]:
    """Os jogos da 1ª divisão rodada a rodada na página da temporada da RSSSF (desde 1999/00): "Round 13" / "[Nov 11]" /
    "Neftçi       1-2 Sumqayıt". A data só quando o colchete é UM dia (a data própria do jogo: "[Oct 25]" do adiado, ou
    "Moved Matches [Mar 24]"); o colchete de vários dias ou com "?" é intervalo (intervalos.py) e fica sem data. Linhas
    com nota ("[annulled]", "awd", "n/p") ficam de fora. Devolve [{m, v (conjuntos de chaves), gm, gv, data, rodada, linha}]."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    tx = pg[0]
    i = tx.find("Round 1")
    if i < 0:
        return []
    fim = FIM_LIGA_RS.search(tx, i)
    tx = tx[i:fim.start() if fim else len(tx)]
    # o ano de cada data: o mais perto da data anterior da página (as páginas vão em ordem, com os adiados no meio; 2003/04
    # começou em 17/05/2003)
    ponteiro = [ano_inicio(t) * 12 + (6 if "/" in t else 0)]

    def um_dia(s: str) -> str | None:   # "[Nov 11]" -> a data; intervalo ("[Oct 2-4]", "[Nov 20,21]") ou "?" -> None
        mm = re.fullmatch(r"\s*\[([A-Z][a-z]{2}) (\d{1,2})\]\s*", s or "")
        if not mm or mm.group(1) not in MESES:
            return None
        mes, dia = MESES[mm.group(1)], int(mm.group(2))
        ano = min((ano_inicio(t) + k for k in (-1, 0, 1, 2)), key=lambda a: abs(a * 12 + mes - 1 - ponteiro[0]))
        try:
            d = date(ano, mes, dia)
        except ValueError:
            return None
        ponteiro[0] = ano * 12 + mes - 1
        return d.isoformat()
    res, rodada, data = [], None, None
    for l in tx.split("\n"):
        m = re.match(r"^\s*Round (\d+)\b(.*)$", l)
        if m:
            rodada = int(m.group(1))
            data = um_dia(re.sub(r"\[Total Att[^\]]*\]", "", m.group(2)))
            continue
        m = re.match(r"^(?:Moved Matches\s*)?(\[[^\]]*\])?\s*$", l)   # (as linhas recuadas são os autores dos gols)
        if m and (m.group(1) or l.strip().startswith("Moved")):
            data = um_dia(m.group(1) or "")
            continue
        g = re.match(r"^(\S.*?\S)\s+(\d+)-(\d+)\s+(\S.*?)\s*$", l)
        if not g or re.search(r"\d", g.group(1)) or "[" in g.group(4) or re.search(r"\d", g.group(4)):
            continue
        a, b = nome_rs_curto(g.group(1), t), nome_rs_curto(g.group(4), t)
        if a and b:
            res.append({"m": a, "v": b, "gm": int(g.group(2)), "gv": int(g.group(3)), "data": data, "rodada": rodada,
                        "linha": l.strip()})
    return res


def datas_rsssf(t: str) -> list[tuple[set, set, int, int, str]]:
    """Os jogos da RSSSF com data própria (jogos_rsssf), no formato da conferência das datas do ogol (ano errado)."""
    return [(x["m"], x["v"], x["gm"], x["gv"], x["data"], x["rodada"]) for x in jogos_rsssf(t) if x["data"]]


def cruzada_rsssf(t: str) -> dict[tuple[str, str], str]:
    """A matriz ("Crosstable") da página da RSSSF das temporadas sem os jogos rodada a rodada (1992 a 1995/96): (mandante,
    visitante) -> célula ("2-1", "+:-", "-:+"). A linha k é o clube da linha k da matriz; a coluna k, o mesmo clube."""
    pg = pagina_rsssf(t)
    if not pg:
        return {}
    tx = pg[0]
    i = tx.find("Crosstable")
    if i < 0:
        return {}
    linhas = []
    for l in tx[i:].split("\n")[2:]:
        m = re.match(r"^\s*(\d+)\.\s*(.*?\S)\s{2,}((?:(?:\d+-\d+|\+:-|-:\+|XXX)\s*)+)$", l)
        if not m:
            if linhas:
                break
            continue
        linhas.append((m.group(2), re.findall(r"\d+-\d+|\+:-|-:\+|XXX", m.group(3))))
    chaves = [next(iter(nome_rs(n, t)), None) if len(nome_rs(n, t)) == 1 else None for n, _ in linhas]
    res = {}
    for (n, cel), a in zip(linhas, chaves):
        if a is None or len(cel) != len(linhas):
            continue
        for k, c in enumerate(cel):
            if chaves[k] and c != "XXX":
                res[(a, chaves[k])] = c
    return res


def calendario_tm(t: str) -> list[dict]:
    """O calendário da temporada no transfermarkt (AZ1, saison_id = o ano do início), em data/coleta/aze-1/transfermarkt/cal/
    (copiados do cache da revisão, data/cache/revisao/AZE1/tm_<ano>.html, em 26/12/2026; o transfermarkt só tem a liga desde
    2008/09)."""
    arq = DADOS / "transfermarkt" / "cal" / f"{ano_inicio(t)}.html"
    return transfermarkt.calendario(arq.read_text(encoding="utf-8", errors="replace")) if arq.exists() else []


def mando_por_fontes(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """Mando do ogol que o transfermarkt e a RSSSF (rodada a rodada) invertem juntos (datas.corrigir_par; KAZ1-013, CRO1-005):
    os jogos de cada par no ogol contra os jogos em que as duas fontes concordam (mandante, visitante e placar); a troca de
    mando vem antes da troca de placar (que aqui não se faz: o placar fica com a matriz da Wikipédia). Só quando as duas
    fontes cobrem todos os jogos do par."""
    cal, rs = calendario_tm(t), jogos_rsssf(t)
    if not cal or not rs:
        return
    ogs = [j for j in jogos if (j.get("fonte_id") or "").startswith("ogol:") and j["gm"] is not None
           and j["fase"] in ("Liga", "Fase regular") and not j["especial"]]
    nomes = transfermarkt.votar_nomes(cal, ogs)
    tm_c = Counter((nomes.get(x["m"], (None,))[0], nomes.get(x["v"], (None,))[0], x["gm"], x["gv"]) for x in cal)
    rs_c = Counter((next(iter(x["m"])), next(iter(x["v"])), x["gm"], x["gv"]) for x in rs if len(x["m"]) == len(x["v"]) == 1)
    ref = tm_c & rs_c   # os jogos em que as duas fontes concordam
    por_par = defaultdict(list)
    for j in ogs:
        por_par[frozenset((j["m"], j["v"]))].append(j)
    for par, js in por_par.items():
        r_par = [k for k, n in ref.items() for _ in range(n) if frozenset(k[:2]) == par]
        if len(r_par) != len(js):
            continue
        acoes = datas_c.corrigir_par(js, r_par)
        if any(a == "conflito" or a == "trocar_placar" for _, a in acoes):
            continue
        for j, a in acoes:
            if a != "trocar_mando":
                continue
            velho = f"{j['m']} {j['gm']}-{j['gv']} {j['v']}"
            j["m"], j["v"], j["gm"], j["gv"], j["nm"], j["nv"] = j["v"], j["m"], j["gv"], j["gm"], j["nv"], j["nm"]
            j["trocado"] = True
            j["obs"] = "; ".join(x for x in (j["obs"], f"mando do transfermarkt e da RSSSF, que concordam; o ogol dá {velho}") if x)
            ocorr.append(f"{j['m']} x {j['v']} ({j['data']}): fica {j['m']} {j['gm']}-{j['gv']} {j['v']} (mando do transfermarkt "
                         f"e da RSSSF); o ogol dá {velho}")


def datas_por_fontes(t: str, jogos: list[dict], ocorr: list[str]) -> None:
    """Datas do ogol que o transfermarkt e a RSSSF (rodada a rodada) corrigem juntos (datas.data_por_fontes; AZE1-008 e
    AZE1-014): em jogo adiado ou antecipado o ogol dá às vezes a data da rodada, ou troca as datas dos dois jogos do par. Os
    jogos casam pelo par e pelo placar (um só de cada lado). Com a data, a rodada da RSSSF quando o ogol dá outra (o ogol
    troca a rodada junto com a data, AZE1-008); a hora do ogol sai (era a da data dele)."""
    cal, rs = calendario_tm(t), jogos_rsssf(t)
    if not cal or not rs:
        return
    ogs = [j for j in jogos if (j.get("fonte_id") or "").startswith("ogol:") and j["gm"] is not None and j["data"]]
    nomes = transfermarkt.votar_nomes(cal, ogs)
    casados = transfermarkt.casar(cal, ogs, lambda n: nomes.get(n, (None,))[0])
    tm_d = {id(j): x["data"] for j, x, como in casados if como == "par e placar" and x and x["data"]}
    tm_idx = defaultdict(list)   # (os pares com dois jogos do mesmo placar: o transfermarkt casa pela data da RSSSF)
    for x in cal:
        a_, b_ = nomes.get(x["m"], (None,))[0], nomes.get(x["v"], (None,))[0]
        if a_ and b_ and x["data"]:
            tm_idx[(a_, b_, x["gm"], x["gv"])].append(x["data"])
    rs_idx = defaultdict(list)
    for x in rs:
        for m in x["m"]:
            for v in x["v"]:
                rs_idx[(m, v, x["gm"], x["gv"])].append(x)
    mudou = []
    n_og = Counter((j["m"], j["v"], j["gm"], j["gv"]) for j in ogs)
    for j in ogs:
        c = rs_idx.get((j["m"], j["v"], j["gm"], j["gv"]), [])
        if len(c) != n_og[(j["m"], j["v"], j["gm"], j["gv"])] or len(c) > 1:
            # o par com dois jogos do mesmo placar (liga de 4 turnos): o da mesma rodada do ogol; e só quando a RSSSF tem
            # tantos jogos com esse mando e esse placar quanto o ogol (senão é o mando trocado: mando_por_fontes)
            c = [x for x in c if x["rodada"] == j["rodada"]] if len(c) == n_og[(j["m"], j["v"], j["gm"], j["gv"])] else []
        x_rs = c[0] if len(c) == 1 else None
        d_tm = tm_d.get(id(j))
        if d_tm is None and x_rs and x_rs["data"] in tm_idx.get((j["m"], j["v"], j["gm"], j["gv"]), []):
            d_tm = x_rs["data"]
        d, _, nota = datas_c.data_por_fontes({"ogol": j["data"], "tm": d_tm, "rsssf": x_rs and x_rs["data"]})
        if not nota:
            continue
        antes = (j["data"], j["rodada"])
        j["data"], j["hora"] = d, None
        j.pop("data_rs", None)
        txt = [nota]
        if x_rs["rodada"] and j["rodada"] and x_rs["rodada"] != j["rodada"] and j["fase"] in ("Liga", "Fase regular"):
            txt.append(f"rodada {x_rs['rodada']} da RSSSF; o ogol dá a {j['rodada']}")
            j["rodada"] = x_rs["rodada"]
        j["obs"] = "; ".join(x for x in (j["obs"], *txt, "sem a hora do ogol (a da data dele)") if x)
        mudou.append(f"{j['m']} x {j['v']} {j['gm']}-{j['gv']}: {antes[0]} (rodada {antes[1]}) -> {d}"
                     + (f" (rodada {j['rodada']})" if j["rodada"] != antes[1] else ""))
    if mudou:
        ocorr.append(f"{len(mudou)} datas do ogol corrigidas pelo transfermarkt e pela RSSSF, que concordam (datas.data_por_fontes): "
                     + "; ".join(mudou))
    sem_tm = sum(1 for j in ogs if id(j) not in tm_d)
    ocorr.append(f"transfermarkt: {len(tm_d)} de {len(ogs)} jogos do ogol casados pelo par e pelo placar ({sem_tm} sem par)")


# ------------------------------------------------------------------ Wikipédia ru (3ª fonte; parecer de 26/12, item 8)
def texto_ru(t: str) -> str:
    """A página da temporada na Wikipédia ru (data/coleta/aze-1/wikipedia_ru/; copiadas do cache da revisão,
    data/cache/revisao/AZE1/ru_s_*.txt, em 26/12/2026). Duas formas que o leitor comum (wiki_ru.tabelas) não lê: o link
    {{нп5|artigo|rótulo|az|...}} (o Karat de 2004/05) e as colunas "ЗГ"/"ПГ" (gols pró e contra, 1993/94 a 1999/00)."""
    a = ano_inicio(t)
    arq = DADOS / "wikipedia_ru" / (f"{a}-{a + 1}.txt" if "/" in t else f"{a}.txt")
    if not arq.exists():
        return ""
    w = arq.read_text(encoding="utf-8")
    w = re.sub(r"\{\{нп5\|([^|{}]+)\|([^|{}]+)\|[^{}]*\}\}", r"[[\1|\2]]", w)
    w = re.sub(r'(!\s*(?:width="?\d+"?\s*)?\|?\s*)ЗГ\s*$', r"\1Заб", w, flags=re.M)
    return re.sub(r'(!\s*(?:width="?\d+"?\s*)?\|?\s*)ПГ\s*$', r"\1Проп", w, flags=re.M)


RU_MAPA: dict[str, str] = {}   # artigo da ru -> chave (pelos números das tabelas: wiki_ru.casar_por_numeros, no main)


def ordem_ru(t: str, ativos: list[dict], pts) -> list[str] | None:
    """A ordem da Wikipédia ru para os clubes de uma tabela (a da fase): a tabela ru que tem todos eles com as mesmas vitórias,
    empates e derrotas; a tabela final da ru (os 12 de 2012/13) serve para o grupo, na ordem dela."""
    w = texto_ru(t)
    if not w:
        return None
    alvo = {x["clube"]: pub_wiki(x, pts)[1:4] for x in ativos}
    for tb in wiki_ru.tabelas(w):
        o = [(r, RU_MAPA.get(r["alvo"])) for r in sorted(tb, key=lambda r: r["pos"] or 0)]
        o = [(r, c) for r, c in o if c in alvo]
        if len(o) == len(alvo) and len({c for _, c in o}) == len(alvo) and \
                all([r["v"], r["e"], r["d"]] == alvo[c] for r, c in o):
            return [c for _, c in o]
    return None


def nome_rs_1(s: str, t: str | None = None) -> str | None:
    return RSSSF_APELIDOS.get(s.strip().lower()) or clubes.esd(sem_pontos(s), t)


def nome_rs(s: str, t: str | None = None) -> set:
    c = nome_rs_1(s, t)
    return set(clubes.familia(c)) if c else set()


def awd_rsssf(t: str) -> list[tuple[set, set, str]]:
    """(Sem uso no aze-1: os W.O. vêm do ogol e das notas da matriz da Wikipédia.)"""
    return []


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
            x[6] += pts[k - 1]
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
    return [v + e + d, v, e, d, x["gols_pro"], x["gols_contra"],
            pts[0] * v + pts[1] * e + pts[2] * d + (x["ajuste"] or 0) + x.get("bonus", 0)]


def pub_rs(x: dict) -> list[int]:
    return [x["jogos"], x["vitorias"], x["empates"], x["derrotas"], x["gols_pro"], x["gols_contra"], x["pontos"]]


# ------------------------------------------------------------------ eras
# linha de tabela da RSSSF do Azerbaijão: " 1.Neftci Baki              26  22  3  1  66-15  69" (páginas de temporada) e
# " 1. FK Neftchi Baku           24  23  0  1  68-10  46" (1992; o leitor veio do ukr-1, que tinha o grupo na frente)
# (o grupo na frente da 1ª linha; "_7": o empate decidido no confronto direto)
LINHA_TAB = re.compile(r"^\s*(?:([A-Z]):\s+)?_?(?:(\d+)(?:\.\s*|\s+))?(\S.*?[^\s.])[.\s]+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*"
                       r"[:-]\s*(\d+)\s+(-?\d+)(?:\s.*)?$")


def tabelas_rsssf(t: str) -> list[list[dict]]:
    """As tabelas da temporada na RSSSF, na ordem da página (a 1ª é a da liga ou a da fase regular; nos anos de dois
    grupos, os grupos; nas páginas de temporada, depois vêm o play-off, o play-out e as divisões de baixo)."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    res, linhas = [], []
    for l in pg[0].split("\n"):
        m = LINHA_TAB.match(l.replace("\t", " "))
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
            wo_n = None if j["wo"] else wo_da_matriz(j)
            if wo_n:
                obs = "; ".join(x for x in (wo_n, obs) if x)
            js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": "Liga",
                       "grupo": None, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                       "fonte_id": None, "especial": "awd" if j["wo"] or wo_n else None, "pen": j["pen"],
                       "campo": (0, 0) if j["wo"] else None, "obs": obs, "wo_nota": bool(wo_n)})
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
LINK_TEMPORADA: dict[tuple, str] = {}
# clubes com os jogos trocados na matriz da Wikipédia: temporada -> [(trecho do título da seção, clube, clube, prova)]
TROCA_MATRIZ: dict[str, list[tuple]] = {}
# placar da matriz que não fecha com as tabelas e que uma 3ª fonte resolve: (temporada, mandante, visitante, gols, gols) ->
# (gols, gols, fonte)
CORRIGE_MATRIZ: dict[tuple, tuple] = {}
USADOS_MATRIZ: set = set()
DATAS_FINAL: dict[str, tuple] = {}
ANULADOS_CLUBE: dict[str, tuple] = {}
VAGA_VENDIDA: dict[str, tuple] = {}
# temporadas do ogol com fases que ele não separa: a base é a matriz da Wikipédia, com as datas do ogol
MATRIZ_COM_DATAS_OGOL: set = set(GRUPOS)
LEVA_SO_DO_GRUPO = {"1995/96", "2009/10"}   # "carrying over head-to-head results" (RSSSF)
# a classificação final com os números das tabelas publicadas da última fase (D-74; AZE1-003, AZE1-004, como a arm-1): os
# grupos finais de 1992 (acumulados, com os W.O. contra o Nicat Maştağa que a matriz não tem), de 1995/96 e de 2009/10 (com
# o confronto direto da fase regular entre os clubes do grupo) e de 1998/99 (só os jogos do grupo); os eliminados antes
# (o Şahdağ de 1998/99, que desistiu), com os jogos da 1ª fase
ULTIMA_FASE: dict[str, tuple] = {"1992": ("Grupo do título", "Grupo de rebaixamento"),
                                 "1995/96": ("Grupo do título", "Grupo de rebaixamento"),
                                 "1998/99": ("Grupo do título", "Grupo intermediário", "Grupo de rebaixamento"),
                                 "2009/10": ("Grupo do título", "Grupo de rebaixamento")}
# nota da linha da classificação que a tabela publicada da última fase explica: (temporada, clube) -> texto
NOTA_ULTIMA_FASE: dict[tuple, str] = {}
_WO_NICAT_A = ("a tabela publicada conta as 2 vitórias por W.O. contra o Nicat Maştağa (retirado do grupo A depois de 8 "
               "rodadas) na 1ª fase")
_WO_NICAT_B = ("a tabela publicada (Wikipédia e RSSSF) conta 2 vitórias por W.O. contra o Nicat Maştağa no grupo de "
               "rebaixamento, jogos que a matriz da Wikipédia não tem")
for _c in ("Neftçi Bakı", "Xəzər Sumqayıt", "İnşaatçı Bakı", "Energetik Mingəçevir", "Ümid Cəlilabad", "Şahdağ Qusar",
           "Viləş Masallı", "Xəzər Lənkəran", "Avtomobilçi Yevlax", "Çıraqqala Siyəzən", "Şirvan Şamaxı",
           "Energetik Əli-Bayramlı"):
    NOTA_ULTIMA_FASE[("1992", _c)] = _WO_NICAT_A
for _c in ("Avey Ağstafa", "Daşqın Zaqatala", "Azəri Bakı", "ABN Bərdə", "Plastik Salyan", "Göyəzən Qazax"):
    NOTA_ULTIMA_FASE[("1992", _c)] = _WO_NICAT_B
NOTA_ULTIMA_FASE[("1992", "Şirvan Kürdəmir")] = (
    "a tabela publicada (Wikipédia e RSSSF) traz 26 jogos: os 24 da 1ª fase e as 2 vitórias por W.O. contra o Nicat Maştağa; "
    "os jogos dele no grupo de rebaixamento, W.O. para os adversários, não contam para ele")
# ajuste positivo da tabela que é bônus, não punição: temporada -> o que é
BONUS: dict[str, str] = {}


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
                wo_n = None if j["wo"] else wo_da_matriz(j)
                js.append({"m": j["m"], "v": j["v"], "nm": j["nm"], "nv": j["nv"], "gm": j["gm"], "gv": j["gv"], "fase": fase,
                           "grupo": grupo, "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)",
                           "fonte_id": None, "especial": "awd" if j["wo"] or wo_n else None, "pen": j["pen"],
                           "campo": (0, 0) if j["wo"] else None, "wo_nota": bool(wo_n),
                           "obs": "; ".join(x for x in (wo_n, f"nota da matriz da Wikipédia: {j['nota']}" if j["nota"] else "",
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

        def chave(c):   # D-247: entre os que pararam na mesma fase, pontos por jogo, saldo por jogo e gols pró por jogo
            q = pub_wiki(pos_tb[c], pts)
            return ordem_c.chave_d247({"jogos": q[0], "pontos": q[6], "gols_pro": q[4], "gols_contra": q[5]})
        topo = [campeao, vice] + sorted(semi, key=chave)
        ordem = topo + sorted((c for c in pos_tb if c not in topo), key=chave)
        fonte_ordem = ("Wikipédia (o campeão e o vice pela final, os eliminados nas semifinais em 3º e 4º; os outros pelos "
                       "pontos por jogo, depois saldo e gols pró por jogo: D-02 e D-247)")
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


# clube que desistiu no meio da temporada, com os resultados anulados (fora das tabelas; o ogol não tem os jogos):
# temporada -> (clube, motivo e fonte)
ANULADOS_OGOL: dict[str, tuple[str, str]] = {
    "2014/15": ("Araz-Naxçıvan", "o Araz-Naxçıvan desistiu da liga em 03/11/2014 (oficialmente em 17/11/2014), alegando "
                                 "arbitragens tendenciosas; os resultados dele foram anulados e ele saiu da tabela (Wikipédia)"),
}
# clube retirado no meio da fase, com os resultados anulados e os adversários com a vitória por W.O. (sem a linha na
# tabela): temporada -> motivo e fonte
RETIRADO_WO: dict[str, str] = {
    "1992": ("o Nicat Maştağa (Gənclik Nəvahı na RSSSF) foi retirado do grupo A depois de 8 rodadas; os resultados dele foram "
             "anulados e os adversários ganharam por W.O. (RSSSF: \"the results are cancelled; to the contenders are awarded "
             "a victory +:-\")"),
}
# nota da matriz que diz que o resultado não saiu de campo (não jogado, interrompido, W.O.)
FORA_DE_CAMPO = re.compile(r"(?i)rated with|awarded|walk ?over|forfeit|technical|not (?:to )?conduct|interrupted|abandon|expell?ed|"
                           r"fail(?:ed|ing)? to appear|did not (?:travel|appear|arrive)|would not travel|refused")


def wo_pendente(v: dict, fase: str, grupo) -> dict:
    """Jogo da matriz com a célula "–" e a nota de resultado dado fora de campo: sem placar até resolver_wo."""
    return {"m": v["m"], "v": v["v"], "nm": v["nm"], "nv": v["nv"], "gm": None, "gv": None, "fase": fase, "grupo": grupo,
            "rodada": None, "data": None, "hora": None, "fonte": "Wikipédia (matriz)", "fonte_id": None, "especial": "awd",
            "pen": None, "campo": None, "obs": f"nota da matriz da Wikipédia: {v['nota']}", "wo_incerto": True}


def resolver_wo(e: dict, pts, ocorr: list[str], cruz: dict | None = None) -> None:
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
    # os que as tabelas não decidem: a matriz da RSSSF ("+:-" = vitória do mandante, "-:+" = do visitante), quando ela dá o
    # vencedor de cada jogo (1993/94 İnşaatçı Bakı x Viləş Masallı, um W.O. para cada lado: AZE1-005)
    for j in list(pend):
        c_ = (cruz or {}).get((j["m"], j["v"]))
        if c_ not in ("+:-", "-:+"):
            continue
        venc = j["m"] if c_ == "+:-" else j["v"]
        j["gm"], j["gv"] = (3, 0) if c_ == "+:-" else (0, 3)
        j["campo"] = (0, 0)
        j["obs"] += (f"; W.O.: vitória dada ao {venc}, pela matriz da RSSSF (\"{c_}\"), que fecha com as tabelas da "
                     f"Wikipédia e da RSSSF nas vitórias e nos pontos (sem os gols; o 3-0 é o placar do pacote para o W.O.)")
        ocorr.append(f"{j['m']} x {j['v']}: W.O. que as tabelas não decidem; vitória do {venc} pela matriz da RSSSF ({c_})")
        j.pop("wo_incerto")
        pend.remove(j)
    for j in pend:
        j.pop("wo_incerto")
        j["especial"] = "n/p"
        j["obs"] += "; o vencedor não sai das tabelas: fica sem placar"
    n_ok = sum(1 for j in e["jogos"] if j["fonte"] == "Wikipédia (matriz)" and
               re.search(r"W\.O\.: vitória dada ao [^;]*, pel(?:as tabelas|a matriz da RSSSF)", j["obs"] or ""))
    ocorr.append(f"{n_ok + len(pend)} W.O. sem placar na matriz da Wikipédia (\"–\", com a nota de resultado dado fora "
                 f"de campo): {n_ok} com o vencedor pelas tabelas" + (f", {len(pend)} sem decidir (n/p)" if pend else ""))


def wo_da_matriz(w: dict) -> str | None:
    """W.O. que a matriz da Wikipédia marca só na nota ("Walkover.", "Match rated as walkover due to the withdrawal of X") ou
    na célula ("[[Walkover|3–0]]"), sem o "+:-" (AZE1-006; fora_de_campo.py): o texto da observação, com o vencedor; None
    quando não é W.O. O placar fica o da célula (o 3-0 que as tabelas contam); sem os gols nas tabelas, decide o teste
    das tabelas publicadas (main)."""
    r = w.get("cel") or fora_de_campo.ler(w.get("nota"))
    if not r or r["tipo"] != "awd" or w["gm"] is None or w["gm"] == w["gv"]:
        return None
    venc = w["m"] if w["gm"] > w["gv"] else w["v"]
    return fora_de_campo.observacao(r, "célula da matriz da Wikipédia" if w.get("cel") else "nota da matriz da Wikipédia",
                                    venc)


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
    if t in ANULADOS_OGOL:
        an_c, an_m = ANULADOS_OGOL[t]
        an_js = [j for j in jogos if an_c in (j["m"], j["v"]) and {j["m"], j["v"]} - {an_c} <= liga]
        for j in an_js:
            j["obs"] = "; ".join(x for x in (j["obs"], f"jogo anulado ({j['gm']}-{j['gv']} em campo): {an_m}") if x)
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
    elif len(grupos_tb) == 2:   # desde 2015/16: play-off e play-out com a metade dos pontos da fase regular
        formato = (f"fase regular em turno e returno; depois, o play-off do título ({len(grupos_tb[0]['ativos'])} clubes) e o "
                   f"play-out ({len(grupos_tb[1]['ativos'])} clubes) em turno e returno, com a metade dos pontos da fase "
                   "regular (arredondada para cima)")
    else:
        formato = "fase regular em turno e returno; depois, um grupo final em turno e returno"
    if fixos:
        formato += "; desempate em jogo extra"
    return {"etapas": etapas, "jogos": jogos, "ordem": ordem, "formato": formato,
            "fonte_ordem": "Wikipédia (grupo do título, depois o de rebaixamento, depois a fase regular)", "numeros": None,
            "ogol": True}


def ordem_tres_fontes(t: str, etapas: list[dict], ordem: list[str], pts, ocorr: list[str]) -> tuple[list[str], dict]:
    """A ordem oficial de cada tabela que fecha a classificação (a liga, ou os grupos finais) pela Wikipédia en, a RSSSF e a
    Wikipédia ru (ordem.ordem_oficial; AZE1-002): vale a dupla que concorda. A en sozinha contra as outras duas perde
    (1996/97: a en põe 37 pontos no 11º lugar; 2012/13: Xəzər Lənkəran e Rəvan Bakı). Devolve a ordem e a nota de cada
    clube que mudou de lugar."""
    notas = {}
    finais = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
    for e in finais:
        if t in FINAL_GRUPOS or e["sem_jogos"]:
            continue
        en = [x["clube"] for x in e["tb"]["ativos"]]
        rs = [x["clube"] for x in sorted(e["rs"], key=lambda x: x["posicao"])] if e["rs"] else None
        ru = ordem_ru(t, e["tb"]["ativos"], pts)
        r = ordem_c.ordem_oficial(en, rs, ru)
        rot = f" ({e['fase'].lower()})" if e["fase"] not in ("Liga", "Fase regular") else ""
        if r["conflito"] and rs and ru:
            ocorr.append(f"ordem{rot}: {r['nota']}; fica a da Wikipédia en")
        if r["ordem"] == en or r["conflito"]:
            continue
        lugares = sorted(ordem.index(c) for c in en if c in ordem)
        if len(lugares) != len(en):
            continue
        for k, c in zip(lugares, r["ordem"]):
            ordem[k] = c
        for pos, c_en, c_novo in r["diferentes"]:
            notas[c_novo] = f"posição pela {r['fonte'].replace(' + ', ' e pela ')} (a Wikipédia en dá outra ordem)"
        ocorr.append(f"ordem{rot}: {r['nota']}")
    return ordem, notas


# ------------------------------------------------------------------ artilheiros
def artilheiros(ocorr) -> list[dict]:
    """A coluna "Top scorers" da lista de campeões do artigo da liga na Wikipédia ("Azerbaijan Premier League"), linha a
    linha desde 1992: "{{flagicon|Azerbaijan}} [[Nazim Aliyev]] ([[FK Khazar Sumgayit|Khazar Sumgayit]], 39 goals)"; os
    empates separados por "/" ou "&" (e às vezes com vírgula antes do parêntese)."""
    txt = (DADOS / "wikipedia" / "Azerbaijan Premier League.wiki").read_text(encoding="utf-8")
    txt = txt[txt.find("==Azerbaijani League Champions"):txt.find("==Performances==")]
    por_titulo = {wiki_titulo(t): t for t in LIGA}
    res = []
    for linha in re.split(r"\n\|-", txt):
        m = re.search(r"\[\[([^\]|]+)\|", linha)
        t = por_titulo.get(m.group(1).strip()) if m else None
        if t is None:
            continue
        # (o nome com link ou sem: "Fazil Parvarov ([[Kapaz PFK|Kapaz]], 23 goals)", 1995/96)
        achou = [(a or s_.strip(), n_, c_, g_) for a, n_, s_, c_, g_ in
                 re.findall(r"(?:\[\[([^\]|]+)(?:\|([^\]]*))?\]\]|([A-ZÀ-ÿ][^\[\]()|{}/&]*?))\s*,?\s*\(\[\[([^\]|]+)(?:\|[^\]]*)?\]\],"
                            r"\s*(\d+) goals?\)", linha)]
        if not achou:
            ocorr[t].append("artilheiro sem a linha na lista de campeões da Wikipédia")
        for alvo, nome, clube_alvo, gols in achou:
            c = clubes.link(clube_alvo, None, t)
            if c is None:
                ocorr[t].append(f"artilheiro com o clube sem cadastro na lista da Wikipédia: {nome or alvo} ({clube_alvo})")
            res.append({"temporada": t, "jogador": ARTILHEIROS_NOME.get(nome or alvo, re.sub(r"\s*\(.*?\)$", "", nome or alvo)),
                        "clube": clubes.exibicao(c) if c else None, "gols": int(gols),
                        "fonte": "Wikipédia (Azerbaijan Premier League)"})
    return res


_RU_LAT = dict(zip("абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
                   ["a", "b", "v", "g", "d", "e", "e", "zh", "z", "i", "y", "k", "l", "m", "n", "o", "p", "r", "s", "t", "u",
                    "f", "kh", "ts", "ch", "sh", "shch", "", "y", "", "e", "yu", "ya"]))


def _esq_nome(s: str) -> str:
    """O nome sem acento e sem as diferenças de transliteração (Cirílico -> latim; zh/j, kh/h, ph/f, c/k, y/i)."""
    s = "".join(_RU_LAT.get(ch, ch) for ch in (s or "").lower())
    s = unicodedata.normalize("NFKD", s.replace("ə", "e").replace("ı", "i")).encode("ascii", "ignore").decode()
    for a, b in (("zh", "j"), ("kh", "h"), ("ph", "f"), ("sh", "s"), ("ch", "c"), ("ts", "c"), ("c", "k"), ("q", "k"),
                 ("x", "h"), ("w", "v"), ("y", "i"), ("ie", "i")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z]+", " ", s).strip()


def _tem_nome(jogador: str, texto: str) -> bool:
    """O sobrenome (a última palavra) do jogador está no texto da outra fonte (ou o nome único: "Kady", "Reynaldo")."""
    import difflib
    sob = _esq_nome(jogador).split()[-1:] or [""]
    return any(difflib.SequenceMatcher(None, sob[0], w).ratio() >= 0.75 for w in _esq_nome(texto).split())


def artilheiros_ru() -> dict[str, tuple[int, str]]:
    """A coluna dos artilheiros da tabela de campeões do artigo da liga na Wikipédia ru ("Чемпионат Азербайджана по
    футболу", em data/coleta/aze-1/wikipedia_ru/liga.html, copiado do cache da revisão em 26/12/2026): temporada -> (gols,
    texto da célula)."""
    arq = DADOS / "wikipedia_ru" / "liga.html"
    if not arq.exists():
        return {}
    s, res = arq.read_text(encoding="utf-8"), {}
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", s, re.S):
        tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
        m = re.search(r"Чемпионат_Азербайджана_по_футболу_(\d{4})(?:/(\d{4}))?", tds[0]) if len(tds) >= 5 else None
        if not m:
            continue
        t = f"{m.group(1)}/{m.group(2)[-2:]}" if m.group(2) else m.group(1)
        txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", tds[4]))).strip()
        g = re.search(r"(\d+)\s*(?:мяч|гол)", txt)
        if g:
            res[t] = (int(g.group(1)), txt)
    return res


def artilheiros_rsssf_pagina(t: str) -> list[tuple[str, int]]:
    """A lista "Top scorers" da página da temporada na RSSSF (1992 a 2005/06 e 2025/26): [(linha, gols)]."""
    pg = pagina_rsssf(t)
    if not pg:
        return []
    m = re.search(r"(?i)top ?scorers?:?[ \t]*\n(?:[=\- ]*\n)?(.*?)(?:\n\s*\n)", pg[0], re.S)
    res = []
    for l in (m.group(1).split("\n") if m else []):
        g = re.match(r"^\s*(?:\d+\.)?\s*(\D+?)\s+(\d+)\b", l) or re.match(r"^\s*(\d+)\s*-\s*(\D+)$", l)
        if g and g.group(2).isdigit():
            res.append((g.group(1), int(g.group(2))))
        elif g:
            res.append((g.group(2), int(g.group(1))))
    return res


def conferir_artilheiros(lista: list[dict], ocorr) -> list[dict]:
    """D-75 (AZE1-009): o artilheiro só entra com 2 fontes que se conferem. A Wikipédia en (a lista de campeões) é conferida
    com a Wikipédia ru (a tabela de campeões do artigo da liga) e com a lista da RSSSF da temporada: o mesmo jogador (pelo
    sobrenome, com a transliteração) com os mesmos gols. ARTILHEIRO_CERTO troca a temporada que a en dá errado."""
    ru = artilheiros_ru()
    res = []
    for a in lista:
        t = a["temporada"]
        if t in ARTILHEIRO_CERTO:
            continue
        confere = []
        if t in ru and ru[t][0] == a["gols"] and _tem_nome(a["jogador"], ru[t][1]):
            confere.append("Wikipédia ru (Чемпионат Азербайджана по футболу)")
        if any(g == a["gols"] and _tem_nome(a["jogador"], n) for n, g in artilheiros_rsssf_pagina(t)):
            confere.append(f"RSSSF ({rsssf_nome(t)})")
        if confere:
            res.append(dict(a, fonte=" e ".join([a["fonte"]] + confere)))
        else:
            ocorr[t].append(f"artilheiro fora (D-75: uma fonte só): {a['jogador']} ({a['clube']}), {a['gols']} gols, na Wikipédia "
                            f"en; Wikipédia ru: {ru.get(t, (None, '—'))[1]}")
    for t, linhas in ARTILHEIRO_CERTO.items():
        for jogador, clube, gols, fonte in linhas:
            res.append({"temporada": t, "jogador": jogador, "clube": clube, "gols": gols, "fonte": fonte})
        ocorr[t].append("artilheiros: " + "; ".join(f"{j} {g} ({f})" for j, _, g, f in linhas))
    return sorted(res, key=lambda a: (TEMPORADAS_ORDEM[a["temporada"]], -a["gols"]))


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
    for t, w in wikis.items():   # (para os nomes curtos das páginas da RSSSF)
        LIGA_DE[t] = {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
    # clubes da 1ª divisão de cada temporada: só as tabelas dela (não as da 2ª divisão, do grupo intermediário ou dos
    # play-offs do mesmo artigo); "rebaixado" é quem não está na seguinte (AUT1-001)
    clubes_de = {t: {x["clube"] for tb in w["tbs"] if not fora_do_campeonato(tb) for x in tb["times"]}
                 for t, w in wikis.items()}
    ogol = {t: carregar_ogol(t) for t in LIGA + [PROXIMA]
            if t >= OGOL_DESDE and (DADOS / "ogol" / f"aze1_{t.replace('/', '-')}.json").exists()}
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
    # o artigo de cada clube na Wikipédia ru, pelos números das tabelas (wiki_ru.casar_por_numeros), para a 3ª fonte da ordem
    classif_en = [{"temporada": t, "clube": x["clube"], **dict(zip(("vitorias", "empates", "derrotas", "gols_pro", "gols_contra"),
                                                                  pub_wiki(x, pontos(t))[1:6]))}
                  for t, w in wikis.items() for tb in w["tbs"] if tb["ativos"] and not fora_do_campeonato(tb)
                  for x in tb["ativos"]]
    RU_MAPA.update(wiki_ru.casar_por_numeros({t: wiki_ru.tabelas(texto_ru(t)) for t in LIGA if texto_ru(t)}, classif_en))
    for t, lista in EXTRAS_OGOL.items():
        for d, m, v, gm, gv, fase, obs, fonte in (lista if t in ogol else []):
            ogol[t].append({"data": d, "hora": None, "m": m, "v": v, "nm": m, "nv": v, "gm": gm, "gv": gv, "rodada": None,
                            "fonte": fonte, "fonte_id": None, "ogol": {"fase": "", "resultado": "", "id": None},
                            "fase": fase, "grupo": None, "especial": None, "obs": obs, "pen": None, "regular": False,
                            "fase_fixa": fase})

    mapa_espn = votar_espn(ogol, espn)

    for t in LIGA:
        ocorr[t].extend(EXPLICACOES.get(t, []))
        ocorr[t].extend(f"{c}: {m}" for (t_, _), (c, m) in OGOL_CLUBE_ERRADO.items() if t_ == t)
        ocorr[t].extend(OGOL_AVISOS.get(t, []))
        W = wikis[t]
        pts = pontos(t)
        if t in MATRIZ_COM_DATAS_OGOL:
            # fases que o ogol não separa (a rodada recomeça em "R1" na 2ª fase): base na matriz da Wikipédia, que separa as
            # fases; data e hora do ogol, pelo par e pelo placar (um jogo só)
            est = liga_wiki_fases(t, W, pts, ocorr[t])
            usados_og: set = set()
            for j in est["jogos"]:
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
            est = (liga_wiki_fases if len(tabelas_liga(W)) > 1 else liga_wiki)(t, W, pts, ocorr[t])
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
        if t in DESEMPATE_EXTRA:   # o jogo extra pelo título, fora da tabela (AZE1-007)
            est["jogos"] = list(est["jogos"])   # (a lista da fase, a da conferência, fica sem ele)
            for d_, m_, v_, nm_, nv_, gm_, gv_, obs_ in DESEMPATE_EXTRA[t]:
                est["jogos"].append({"m": m_, "v": v_, "nm": nm_, "nv": nv_, "gm": gm_, "gv": gv_, "fase": "Desempate",
                                     "grupo": None, "rodada": None, "data": d_, "hora": None, "fonte": "RSSSF",
                                     "fonte_id": None, "especial": None, "pen": None, "obs": obs_})
                ocorr[t].append(f"jogo extra pelo título: {m_} {gm_}-{gv_} {v_} ({d_}), fora da classificação (RSSSF e "
                                f"Wikipédia ru)")
            est["formato"] += "; empate em pontos no 1º lugar decidido num jogo extra"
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
            for k_, tr in enumerate(livres):
                if len(tr) != len(e_["tb"]["ativos"]):
                    continue
                f_ = []
                ok = casar_tabela.casar(tr, e_["tb"]["ativos"],
                                        lambda n: set(clubes.familia(nome_rs_1(n, t))) if nome_rs_1(n, t) else set(),
                                        lambda x: pub_rs(x)[1:6], lambda y: pub_wiki(y, pts)[1:6], f_)
                if ok:
                    e_["rs"], e_["fonte_rs"] = ok, url_rs
                    livres.pop(k_)
                    break
                faltam = faltam or f_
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
                if j["gm"] is not None or (t, j["m"], j["v"], j["data"]) in MESA:
                    continue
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
            # ---- mando trocado pelo ogol (HUN1-007): o jogo do ogol que não está na matriz da Wikipédia e cujo par invertido
            # está, com os mesmos gols de cada clube (ou o mesmo placar escrito), fica com o mando da matriz
            # (na ordem dos jogos: o conjunto mudava a ordem das ocorrências de uma execução para outra)
            for par in dict.fromkeys(frozenset((j["m"], j["v"])) for j in jogos if j["fonte"] == "ogol"):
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
            rs_jogos = []   # (os jogos das páginas da RSSSF ficam fora: nomes curtos, sem a conferência jogo a jogo)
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
                            txt = f" (igual ao {' e à '.join(vt)})" if vt else ""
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
            # W.O. pelas notas da RSSSF: o ogol já traz o placar dado pela federação; aqui o jogo ganha a marca e a nota
            for a, b, nota in awd_rsssf(t):
                cand = [j for j in jogos if j["m"] in a and j["v"] in b and j["fonte"] == "ogol"]
                aw = re.search(r"awarded (\d+)[-:](\d+)", nota)
                if len(cand) > 1 and aw:
                    cand = [j for j in cand if (j["gm"], j["gv"]) == (int(aw.group(1)), int(aw.group(2)))]
                if len(cand) != 1:
                    ocorr[t].append(f"nota de W.O. da RSSSF sem um jogo do ogol: {sorted(a)} x {sorted(b)} [{nota}]")
                    continue
                j = cand[0]
                if not j["especial"]:
                    j["especial"] = "awd"
                    j["obs"] = (j["obs"] + "; " if j["obs"] else "") + f"resultado decidido fora de campo (RSSSF: \"{nota}\")"
            # célula "[[Walkover|3–0]]" da matriz (resultado técnico; AZE1-006): o placar oficial da célula, com "awd", e o de
            # campo do ogol na observação (2014/15 Sumqayıt 3-0 Qarabağ; em campo 0-3, pelo ogol e pelo transfermarkt)
            cel_idx = {(w["m"], w["v"]): w for b in W["blocos"] for w in b["jogos"] if w.get("cel")}
            cel_usadas: set = set()
            for j in jogos:
                w = cel_idx.get((j["m"], j["v"]))
                if not w or not j["fonte_id"] or not j["fonte_id"].startswith("ogol:") or j["especial"] == "awd":
                    continue
                of = w["cel"]["placar_oficial"] or (w["gm"], w["gv"])
                campo = (j["ogol"]["gols_mandante"], j["ogol"]["gols_visitante"])
                if (j["gm"], j["gv"]) != of or id(w) in cel_usadas:   # (o outro jogo do par, com o placar de campo, fica)
                    continue
                cel_usadas.add(id(w))
                r_ = {"tipo": "awd", "placar_campo": campo if campo != of else None}
                j["gm"], j["gv"], j["especial"] = of[0], of[1], "awd"
                j["obs"] = fora_de_campo.observacao(r_, "célula \"[[Walkover|...]]\" da matriz da Wikipédia; o placar de campo é "
                                                         "o do ogol", j["m"] if of[0] > of[1] else j["v"])
                ocorr[t].append(f"{j['m']} x {j['v']} ({j['data']}): W.O., fica {of[0]}-{of[1]} (célula da matriz da Wikipédia); "
                                f"em campo {campo[0]}-{campo[1]} (ogol)")
            mando_por_fontes(t, jogos, ocorr[t])   # (item 5 do parecer: o mando antes do placar)
            datas_por_fontes(t, jogos, ocorr[t])   # (AZE1-008, AZE1-014)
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
            for (m, v), pl in mz_w.items():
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
            cruz = cruzada_rsssf(t)
            for e in etapas:
                resolver_wo(e, pts, ocorr[t], cruz)
        # ---- matriz da Wikipédia (antes do ogol) com o placar invertido num jogo: inverte só quando, com isso, os dois
        # clubes passam a fechar exatamente com as duas tabelas publicadas (a da Wikipédia e a da RSSSF), que concordam
        # entre si; não há outra fonte jogo a jogo (como no tch-1)
        if not era_ogol:
            # derrota para os dois (nota da matriz "lost by both teams", ou a RSSSF): o jogo fica sem placar, com o de campo
            # na observação, e conta uma derrota para cada, sem gols
            for e in etapas:
                for j in e["jogos"]:
                    k_ = (t, j["m"], j["v"])
                    if not (k_ in MATRIZ_DOIS or re.search(r"(?i)lost by both", j["obs"] or "")) or j["gm"] is None:
                        continue
                    motivo = MATRIZ_DOIS.get(k_) or "nota da matriz da Wikipédia: " + (j["obs"] or "").split(": ", 1)[-1]
                    j["obs"] = f"derrota para os dois (em campo {j['gm']}-{j['gv']}): {motivo}"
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
                    if (j["gm"], j["gv"]) not in ((3, 0), (0, 3)) or (j["especial"] and not j.get("wo_nota")) or                             j.get("campo") or not dist_wo((j["m"], j["v"])):
                        continue
                    j["campo"] = (0, 0)
                    if dist_wo((j["m"], j["v"])) == 0:
                        venc = j["m"] if j["gm"] else j["v"]
                        if j.get("wo_nota"):   # (W.O. da nota da matriz: só os gols saem das tabelas)
                            j["obs"] += "; sem os gols nas tabelas da Wikipédia" + (" e da RSSSF" if e["rs"] else "")
                            ocorr[t].append(f"{j['m']} {j['gm']}-{j['gv']} {j['v']}: W.O. da nota da matriz, sem os gols nas "
                                            f"tabelas")
                            continue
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
            if not era_ogol and (len(etapas) == 1 or t in FINAL_GRUPOS):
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
        fin_ = sorted((j for j in jogos if j["fase"] == "Desempate da final" and j["gm"] is not None and j["gm"] != j["gv"]),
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
            numeros = calcular([j for j in todos if j["fase"] in ("Primeira fase", "Fase regular")], pts)
            na_ultima = {x["clube"] for e in etapas if e["fase"] in ULTIMA_FASE[t] for x in e["tb"]["ativos"]}
            # (a última fase de cada clube: o grupo final, ou a 1ª fase do que não chegou a ele, como o Şahdağ de 1998/99,
            # que desistiu; sempre pela tabela publicada dela)
            for e in sorted(etapas, key=lambda e: e["fase"] in ULTIMA_FASE[t]):
                if e["fase"] in ULTIMA_FASE[t] or e["fase"] in ("Primeira fase", "Fase regular"):
                    for x in e["tb"]["ativos"]:
                        if e["fase"] in ULTIMA_FASE[t] or x["clube"] not in na_ultima:
                            q = pub_wiki(x, pts)
                            numeros[x["clube"]] = q[:6] + [pts[0] * q[1] + pts[1] * q[2] + pts[2] * q[3], 0]
            ocorr[t].append(f"a classificação final traz os números das tabelas publicadas da última fase "
                            f"({', '.join(ULTIMA_FASE[t]).lower()}; D-74), não a soma das fases")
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
        oficial = {x["clube"]: pub_wiki(x, pts)[6] for e in etapas if e["fase"].startswith(("Grupo d", "Grupo i"))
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
        ordem, nota_ordem = ordem_tres_fontes(t, etapas, ordem, pts, ocorr[t])   # (AZE1-002)
        for c, (pos_, motivo) in POSICAO_OFICIAL.get(t, {}).items():   # posição oficial fora da ordem da tabela
            ordem.remove(c)
            ordem.insert(pos_ - 1, c)
            ocorr[t].append(f"{c} em {pos_}º: {motivo}")
        # ---- rebaixados (D-18; AZE1-001): só a zona de queda é rebaixamento (rebaixados.situacao_queda). A zona é a marca da
        # tabela da Wikipédia, ou ZONA_QUEDA (a linha da RSSSF ou o regulamento) quando ela não serve; quem não está na
        # temporada seguinte fora da zona "não caiu" (com o motivo de SAIDAS, ou sem motivo nas fontes); quem está na zona e
        # na seguinte foi readmitido (READMITIDOS)
        com_grupo = [e for e in etapas if e["fase"].startswith("Grupo")] or etapas
        marca_w = {x["clube"] for e in com_grupo for x in e["tb"]["ativos"] if caiu_marca(x)}
        zona = ZONA_QUEDA[t][0] if t in ZONA_QUEDA else marca_w
        if t in ZONA_QUEDA:
            ocorr[t].append(f"zona de queda: {', '.join(sorted(zona))} ({ZONA_QUEDA[t][1]})")
        if prox in clubes_de:
            presentes = clubes_de[prox]
        elif t in REBAIXADOS_PELA_MARCA:   # (a seguinte, 2001/02, foi anulada: vale a zona, com os readmitidos)
            presentes = set(ordem)
        else:   # a temporada seguinte ainda não tem jogos: vale a zona
            presentes = None
        sq = rebaix.situacao_queda(ordem, zona, presentes,
                                   nao_rebaixados={c: m for (t_, c), m in NAO_REBAIXADOS.items() if t_ == t},
                                   saidas={c: m for (t_, c), m in SAIDAS.items() if t_ == t},
                                   readmitidos={c: m for (t_, c), m in READMITIDOS.items() if t_ == t})
        rebaixados = {c for c, r in sq.items() if r["rebaixado"]}
        nota_queda = {c: r["nota"] for c, r in sq.items() if r["nota"]}
        ocorr[t].extend(r["ocorrencia"] for r in sq.values() if r["ocorrencia"])
        if marca_w and marca_w != rebaixados:
            ocorr[t].append(f"rebaixados ({', '.join(sorted(rebaixados)) or '—'}) diferentes da marca da Wikipédia "
                            f"({', '.join(sorted(marca_w))}): " + "; ".join(f"{c}: {nota_queda[c]}" for c in sorted(marca_w ^ rebaixados)
                                                                         if c in nota_queda))
        if t in INTERROMPIDA:   # 2021/22: sem campeão e sem rebaixamento
            for c in sorted(rebaixados):
                ocorr[t].append(f"{c} não está na temporada seguinte, mas não caiu (temporada interrompida, sem "
                                f"rebaixamento): {NAO_REBAIXADOS.get((t, c), 'sem o motivo nas fontes')}")
            rebaixados = set()
        campeao = None if t in INTERROMPIDA else ordem[0]
        nome_rs = camp_rs.get(t)
        if (nome_rs or campeao) and CAMPEAO_RSSSF.get(nome_rs, nome_rs_1(nome_rs or "", t)) != campeao:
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
            if (t, c) in NOTA_ULTIMA_FASE:
                obs.append(NOTA_ULTIMA_FASE[(t, c)])
            if c in nota_ordem:
                obs.append(nota_ordem[c])
            if t in EXCLUI_CLUBE and EXCLUI_CLUBE[t][0] == c:
                obs.append(EXCLUI_CLUBE[t][1])
            if nota_queda.get(c) and t not in INTERROMPIDA:   # saiu da liga sem cair, ou readmitido (D-18)
                obs.append(nota_queda[c])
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

        # ---- partidas, gols e cartões
        if era_ogol or all(j["data"] for j in jogos):
            jogos.sort(key=lambda j: (j["data"] or "9999", j["rodada"] or 0, ORDEM_FASES.get(j["fase"], 50), j["m"]))
        else:
            jogos.sort(key=lambda j: (ORDEM_FASES.get(j["fase"], 50), j["grupo"] or "", j["m"], j["v"]))
        gols_ano = autor_ano = 0
        rot_id = t.replace("/", "-")
        for i, j in enumerate(jogos, 1):
            pid = f"{rot_id}-{i:04d}"
            e, x = j.get("espn"), j.get("fd")
            if j["fonte"] != "ogol":
                for lado in ("m", "v"):
                    nomes[j[lado]][f"{'rsssf' if j['fonte'] == 'RSSSF' else 'wikipedia'}:{j['n' + lado]}"].add(t)
            # hora local (PE-T1): a do ogol vem no horário de Brasília; a do football-data, no do Reino Unido; a da ESPN, em
            # UTC. A hora do ogol que passa da meia-noite na hora local é a que ele põe quando não tem a hora (a meia-noite
            # do dia do jogo, vista de Brasília: 19:00 a 22:00): fica sem hora, contada nas ocorrências da temporada
            hora = None
            for fonte_h, d_h, h_h in (("ogol", j["data"], j["hora"]), ("football-data", (x or {}).get("data"),
                                                                        (x or {}).get("hora"))):
                if hora or not (d_h and h_h):
                    continue
                if fuso.mudou_dia(d_h, h_h, fonte_h, "aze-1"):
                    MEIA_NOITE[t].append(f"{j['m']} x {j['v']} ({d_h}, {h_h} no {fonte_h})")
                    continue
                hora = fuso.hora_local(d_h, h_h, fonte_h, "aze-1")
            if not hora and e:
                local = e["utc"].astimezone(OSLO)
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
        if era_ogol and reg and all(j["rodada"] for j in reg):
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
            "formato": est["formato"] + ("; interrompido depois da 18ª rodada (invasão russa, 24/02/2022), sem campeão e "
                                         "sem rebaixamento" if t in INTERROMPIDA else ""),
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

    if set(CORRIGE_MATRIZ) - USADOS_MATRIZ:
        raise SystemExit(f"correção de placar da matriz sem o jogo: {sorted(set(CORRIGE_MATRIZ) - USADOS_MATRIZ)}")
    for c, (cidade, pais) in sorted(clubes.CLUBES.items()):
        if c in nomes:
            tab["clubes"].append({"clube": clubes.exibicao(c), "regiao": None, "cidade": cidade, "pais": pais,
                                  "nomes_fonte": "|".join([f"{k}:{faixa(v)}" for k, v in sorted(nomes[c].items())]
                                                          + [f"epoca:{n}:{a}-{b}" if a != b else f"epoca:{n}:{a}"
                                                             for n, a, b in EPOCAS.get(clubes.exibicao(c), [])])})
    tab["paises"] = [{"codigo": "AZE", "nome": "Azerbaijão", "confederacao": "UEFA"}]
    tab["artilheiros"] = conferir_artilheiros(artilheiros(ocorr), ocorr)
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
    for t_, js in MEIA_NOITE.items():   # (a hora que o ogol põe quando não a tem: fica sem hora)
        ocorr[t_].append(f"{len(js)} jogo{'s' if len(js) > 1 else ''} com a hora da fonte depois da meia-noite na hora "
                         f"local (a meia-noite do dia, vista de Brasília: o ogol não tem a hora), sem hora: "
                         + "; ".join(js[:5]) + (f"; e mais {len(js) - 5}" if len(js) > 5 else ""))
    relatorio(linhas_rel, ocorr, tab, criterios, mapa_espn)


def relatorio(linhas, ocorr, tab, criterios, mapa_espn) -> None:
    jogos = len(tab["partidas"])
    gols = sum(int(x["gols_mandante"] or 0) + int(x["gols_visitante"] or 0) for x in tab["partidas"])
    com_data = sum(1 for x in tab["partidas"] if x["data"])
    com_hora = sum(1 for x in tab["partidas"] if x["hora"])
    cr = Counter(c for c, _ in criterios.values())
    out = [
        "# Campeonato Azerbaijano — coleta de dados", "",
        "Gerado por `python coleta/aze-1/importar.py`. Pacote em `data/coleta/aze-1/pacote/`.", "",
        f"**Edições:** {len(linhas)}: a liga do Azerbaijão independente com campeão, a Top League de 1992 a 2006/07 e a "
        "Premier League desde 2007/08. Ficam de fora 2001/02 (abandonado, com os resultados anulados), 2002/03 (não "
        "houve), os campeonatos da república soviética do Azerbaijão (1928 a 1991, abaixo da liga soviética), as barragens "
        "com a 2ª divisão e 2026/27.", "",
        f"**Total:** {jogos} jogos ({com_data} com data, {com_hora} com a hora local), {gols} gols, {len(tab['clubes'])} clubes. Sem a ESPN e sem o "
        "football-data (não têm a liga azerbaijana): sem autores dos gols nem cartões.", "",
        "**Fontes:**",
        "- ogol (zerozero, \"premyer-liqasi\"): base dos jogos desde 2003/04, com data, hora (no horário de Brasília; no pacote, a hora local do Azerbaijão) e rodada; calendários em "
        "`data/cache/ogol-aze-1/` (as edições de antes vêm vazias);",
        "- Wikipédia (en): matriz de resultados (base dos jogos de 1992 a 2000/01, sem datas; depois, conferência jogo a "
        "jogo), tabelas (ordem oficial, punições, notas), as fichas das semifinais e da final de 1993 e a lista de campeões "
        "do artigo da liga (com os artilheiros);",
        "- RSSSF: a página de cada temporada (tablesa/azerYY.html; a tabela, conferida com a da Wikipédia; a matriz de 1993/94; "
        "os jogos rodada a rodada, para as datas; a lista de artilheiros) e a lista de campeões (azerchamp.html);",
        "- transfermarkt (desde 2008/09; `data/coleta/aze-1/transfermarkt/cal/`): as datas e o mando, só quando concordam com a "
        "RSSSF;",
        "- Wikipédia ru (`data/coleta/aze-1/wikipedia_ru/`): 3ª fonte da ordem das tabelas e dos artilheiros (D-75).", "",
        "**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela "
        "calculada dos jogos. Pontos 2-1-0 até 1993/94 e 3-1-0 desde 1994/95. Placar do ogol diferente da matriz da "
        "Wikipédia: fica o que fecha com as tabelas. W.O. sem placar na matriz (\"–\", com a nota de resultado dado fora de "
        "campo): o vencedor pelas tabelas publicadas, com o 3-0 sem os gols. Quando a matriz não fecha com as tabelas, a "
        "classificação fica com os números publicados; nas temporadas com grupos finais, os da tabela publicada da última fase "
        "(D-74). W.O. da nota da matriz (\"Walkover.\") com a marca awd. Ordem: a da Wikipédia en, menos quando a RSSSF e a "
        "Wikipédia ru concordam noutra. Rebaixado só na zona de queda (D-18): a marca da Wikipédia ou a linha da RSSSF; quem "
        "saiu da liga fora dela não caiu (com o motivo, quando as fontes o dão), e quem estava nela e jogou a seguinte foi "
        "readmitido. Datas do ogol trocadas só quando o transfermarkt e a RSSSF concordam noutro dia. Artilheiros só com duas "
        "fontes (D-75).", "",
        "**Formatos:** 1992 em dois grupos e depois o grupo do título e o de rebaixamento (com os números da 1ª fase); 1993 "
        "em dois grupos, semifinais e final em jogo único (os outros pelos pontos por jogo: D-02 e D-247); 1995/96 e 2009/10, "
        "fase regular e grupos finais com o confronto direto da fase regular; 1998/99, grupos finais só com os jogos deles; de "
        "2010/11 a 2012/13, fase regular e grupos finais com os pontos dela; os outros anos em pontos corridos (de dois, três ou "
        "quatro turnos); 2000/01 e 2004/05 com o jogo extra pelo título.", "",
        f"**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em {cr['saldo']} tabelas, confronto direto "
        f"em {cr['confronto']}, número de vitórias em {cr['vitorias']}).", "",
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
        "- Cadastro em `coleta/comum-europa/clubes_aze.py` (identidade 1, Guilherme, 16/12/2026): um clube por artigo da "
        "Wikipédia (em inglês), seguindo os redirecionamentos de 16/12/2026. Şamaxı = Xəzər Universiteti, İnter Bakı e "
        "Keşla; FK Bakı = Dinamo Bakı; Kəpəz com o FK Gəncə; Şüvəlan = Olimpik e AZAL; İmişli = MKT-Araz; separados o "
        "Xəzər Sumqayıt (até 2003/04) e o Sumqayıt (desde 2011). A seleção sub-18 jogou a liga em 1996/97 e 1997/98.",
        "- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`; o código "
        "\"Araz FK\" do ogol é o MKT-Araz até 2006/07 e o Araz-Naxçıvan desde 2014/15).",
        "- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes da época, nas entradas "
        "`epoca:`.", "",
        "## O que não deu para coletar", "",
        "- **Datas de 1992 a 2000/01:** o ogol não tem os jogos (só os de 1993, as fichas da Wikipédia); a RSSSF dá as "
        "datas de algumas rodadas, não de todas.",
        "- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga. A RSSSF traz os autores nas páginas das "
        "temporadas recentes (fonte possível para depois).",
    ]
    RELATORIO.parent.mkdir(parents=True, exist_ok=True)
    RELATORIO.write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
