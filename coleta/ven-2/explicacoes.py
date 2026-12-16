"""Correções e explicações da coleta da 2ª divisão venezuelana (ven-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_TAB_WIKI = "a tabela da Wikipédia em espanhol não bate com os resultados da própria página (diferenças de 1 gol ou de um " \
            "resultado; sem outra fonte com os jogos)"
_TAB_RSSSF = "a tabela da RSSSF não bate com os resultados da própria página (sem outra fonte com os jogos)"
_SO_CAMPEAO = "Sem jogos nem tabelas nas fontes: o campeão e o vice são os da lista da RSSSF (venez2champ.html)."
EXPLICACOES: dict[str, list[str]] = {
    "1944": ["Era amadora: a página da RSSSF de 1943/44 (venez43.html) diz só \"Segunda División 1944 — Champions: La "
             "Salle\". Entra pelo escopo A (o 2º nível de cada época)."],
    "1962": ["O Unión Deportiva Canarias campeão vem só do historial do artigo \"Segunda División de Venezuela\" da Wikipédia "
             "em espanhol (sem vice, sem página da temporada); a lista da RSSSF começa em 1979 (\"the 1979 edition was the "
             "first\"). Entra pelo escopo A, com a fonte única anotada."],
    "1979": ["A RSSSF (venez79.html) dá os 8 participantes e só o primeiro jogo (Aragua FC 1-1 \"Lara\", sem dizer se é o "
             "Endeca-Lara ou o Polisport-Lara): o jogo fica de fora. " + _SO_CAMPEAO],
    "1980": ["O vice é o Unión Deportiva Valera na lista da RSSSF; a Wikipédia em espanhol dá a Unión Deportiva Lara: fica a "
             "RSSSF. " + _SO_CAMPEAO],
    "1991/92": ["Só a tabela da liguilla final e o desempate do 2º lugar (Llaneros x UD Falcón) na RSSSF (venez92.html)."],
    "1992/93": ["Só as tabelas da primeira fase e da fase final (venez93.html)."],
    "1993/94": ["Só as tabelas do Torneo Apertura (com jogos não disputados) e do Torneo Oficial (venez94.html)."],
    "1994/95": ["A página da RSSSF de 1994/95 traz o \"Torneo Ascenso y Permanencia\", que mistura clubes da 1ª e da 2ª "
                "divisão (a final ULA x Atlético Zamora é a do título da lista): fica de fora. " + _SO_CAMPEAO],
    "1996/97": ["O \"Torneo de Promoción 1997\" da página da RSSSF mistura clubes da 1ª e da 2ª divisão (o Nacional "
                "Táchira, campeão da lista, ganhou o triangular): fica de fora. " + _SO_CAMPEAO],
    "2004/05": ["Os \"Aspirantes 2004-05 (Third Level)\" da página (linha 1401 em diante) são o 3º nível: ficam de fora. A "
                "tabela do Clausura (venez05:1033) dá 20 jogos ao Aragua FC e ao Deportivo Maracaibo, que têm 22 na página "
                "(a final do Clausura): a tabela é só da fase de pontos."],
    "2005/06": ["O \"Torneo de Ascenso y Permanencia\" (venez06, linha 1295 em diante) junta os últimos da 2ª divisão com os "
                "primeiros dos Aspirantes (3º nível): fica de fora (como os playoffs contra a 3ª divisão da 2ª argentina). "
                "O \"Trujillanos FC\" desta temporada é o time B (o Trujillanos jogou a 1ª divisão)."],
    "2007/08": ["Os jogos do América FC (a EF San Tomé levada a Barcelona) e do Caracas FC B com W.O. contam na tabela da "
                "RSSSF de outro jeito (sem o jogo ou com os gols do campo); as outras linhas que não fecham são de 1 gol ou "
                "de um resultado entre a tabela e os jogos da página: " + _TAB_RSSSF + "."],
    "2010/11": ["A página da RSSSF de 2010/11 só tem o Torneo Apertura (o Clausura e a final ficam só no título): o Clausura "
                "e o quadrangular final (\"Serie Final\", campeão Llaneros de Guanare) vêm da Wikipédia em espanhol. Na "
                "matriz do Clausura há jogos sem placar (\"PC\"), que ficam de fora."],
    "2011/12": [f"Diferenças de gols em 5 linhas do Apertura: {_TAB_WIKI}."],
    "2012/13": ["A \"Serie de Promoción y Permanencia\" (os últimos da 2ª com os primeiros da Segunda División B, o 3º nível) "
                f"fica de fora. O \"Mineros de Guayana\" da Serie de Ascenso é o time B (o Mineros jogou a 1ª). {_TAB_WIKI}."],
    "2013/14": [f"A \"Serie de Promoción y Permanencia\" fica de fora (como em 2012/13). {_TAB_WIKI}."],
    "2014/15": [f"O \"Torneo de Promoción y Permanencia 2015\" fica de fora (como em 2012/13). {_TAB_WIKI}; faltam na "
                "página 2 jogos do grupo Centro-Occidental (Atlético Socopó e Policía de Lara)."],
    "2015": ["Torneo de Adecuación: a fase de grupos só tem as tabelas na Wikipédia (os números delas entram na campanha); "
             "os jogos são os da Serie de Ascenso. A \"Permanencia\" (playoff com a Segunda B) fica de fora."],
    "2016": ["A fase de grupos só tem a tabela na Wikipédia; os jogos são os dos quadrangulares finais e da final."],
    "2017": ["As tabelas dos hexagonais finais da Wikipédia param na 9ª rodada; os jogos da página têm as 10 rodadas (cada "
             "clube tem um jogo a mais que a tabela). O \"Atlético Falcón\" dos jogos é o UA Falcón das tabelas e o \"Zamora "
             "FC\" do grupo do rebaixamento é o time B. A fase de grupos só tem as tabelas."],
    "2018": ["A Wikipédia só tem as tabelas da fase de grupos e a final (os números das tabelas entram na campanha)."],
    "2019": ["A Wikipédia só tem as tabelas do Apertura e do Clausura e a final."],
    "2023": ["Duas tabelas da Wikipédia diferem de 1 gol ou de um resultado dos jogos da página; a outra tabela da mesma "
             "fase fecha com os jogos."],
    "2024": ["A Wikipédia só tem as tabelas do Apertura e do Clausura e o mata-mata."],
    "2025": ["A Wikipédia só tem as tabelas da fase regular e parte do mata-mata (os cruzamentos das quartas sem placar)."],
    "2026": ["Final Absoluta: Deportivo Lara 1-0 Barquisimeto SC e Barquisimeto SC 1-0 Deportivo Lara (1-1 no agregado); a "
             "Wikipédia dá o título ao Barquisimeto SC sem dizer como o empate foi decidido (sem pênaltis nem datas na "
             "página): o desempate fica sem registro (3ª fonte em aberto). Os jogos da fase regular vêm sem grupo (a "
             "página lista as rodadas dos dois grupos juntas)."],
}
