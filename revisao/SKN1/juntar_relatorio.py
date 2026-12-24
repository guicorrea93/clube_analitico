"""Revisão SKN1 (24/12/2026, 2º revisor do grupo): acrescenta ao docs/revisao/skn-1.md (do 1º revisor) os achados SKN1-017
a 021, os complementos de SKN1-004 e 011 e a lista do código comum. Roda uma vez só. Uso (raiz): python -I revisao/SKN1/juntar_relatorio.py"""
import sys

p = 'docs/revisao/skn-1.md'
s = open(p, encoding='utf-8').read()
if 'SKN1-017' in s:
    sys.exit('já juntado')
Q = '"'
rep = [
    ("Achados com prefixo `SKN1`: 16 no total, sendo 3 altos, 5 médios e 5 baixos\nabertos e 3 `nao-e-erro`.",
     "Achados com prefixo `SKN1`: 21 no total, sendo 3 altos, 7 médios e 6 baixos\nabertos e 5 `nao-e-erro`. Dois revisores "
     "fizeram o grupo SKN1 ao mesmo tempo; este relatório junta os dois (os\nachados SKN1-017 a 021 e os complementos de SKN1-004 "
     "e 011 são do 2º revisor)."),
    ("Os problemas estão em três pontos:", "Os problemas estão em quatro pontos:"),
    ("- **a leitura da coluna da direita da página.** Ela trouxe 3 datas erradas e 6 notas cortadas.",
     "- **a leitura da coluna da direita da página.** Ela trouxe 3 datas erradas e 6 notas cortadas;\n- **o que a página tem e o "
     "pacote não:** a 1ª divisão de 1978 inteira (tabela, 37 jogos e 2 rebaixados; SKN1-017) e os dois\n  empates " + Q + "drw" + Q +
     " de 2004/05 (SKN1-018)."),
    ("  - 2006/07: o Cayon, pela Wikipédia en.",
     "  - 2006/07: o Cayon, pela Wikipédia en;\n  - complemento (24/12): 2002/03 Blackburns, 2003/04 Cayon (" + Q + "Cayon promoted" + Q +
     " da Division I de 2004/05) e 2009/10 CFBC e WAHS\n    (na Division One de 2010/11) estão na 2ª divisão do ano seguinte, com a "
     "mesma prova do St. Thomas: entram no SKN1-004."),
    ("2009/10 (CFBC e WAHS). Não marquei, porque é limite da fonte.",
     "2009/10 (CFBC e WAHS). A página do ano seguinte os põe na 2ª divisão: foram para o SKN1-004\n  (`revisao/SKN1/rebaixados.py`).\n"
     "- **SKN1-017** (media), 1978: a página `stkitts78` (da própria coleta) tem a 1ª divisão inteira: a tabela de 9 clubes\n"
     "  (Superstars campeão, Newtown 2º, Santos 3º; Electrofab Soho e Sun Island Chelsea " + Q + "relegated" + Q + ") e 37 jogos de "
     "10/08 a\n  25/10/1978. O pacote tem só o campeão e diz que " + Q + "a RSSSF não tem os jogos" + Q + ". Em 1963 falta o 3º "
     "(Rivals, `stkitts63`)."),
    ("- **SKN1-006** (media): em 2001/02, o " + Q + "Pre-Season Match" + Q + " de 23/09/2001 está na fase de liga.",
     "- **SKN1-006** (media): em 2001/02, o " + Q + "Pre-Season Match" + Q + " de 23/09/2001 está na fase de liga.\n"
     "- **SKN1-018** (media): os dois " + Q + "drw" + Q + " de 2004/05 (Newtown x St. Peter's, 19/02/2005; St. Paul's x St. Peter's, "
     "27/02/2005)\n  ficaram de fora. O conserto do ATG1-006 ficou só no `ler_rsssf.py` do atg-1; o da skn-1 (copiado do guy-1) "
     "ainda descarta,\n  e os do aru-1, bah-1, ber-1 e aia-1 também (`revisao/SKN1/linhas_fora.py`: fora disso, só ficaram de fora "
     "os terceiros\n  jogos " + Q + "n/p" + Q + " e dois " + Q + "abd" + Q + " completados depois, como deve).\n"
     "- **SKN1-019** (baixa): o autor 'Orlando " + Q + "Mitchum' (2009/10, aspas da página) e os 3 gols do Garden 0-3 St. Paul's de\n"
     "  16/07/2009 perdidos (" + Q + "also credited to" + Q + ")."),
    ("  - anos 2020: 593 jogos, dos quais 536 conferidos (SKNFA).",
     "  - anos 2020: 593 jogos, dos quais 536 conferidos (SKNFA);\n  - 2ª contagem, do 2º revisor (`revisao/SKN1/comparar_sknfa.py`, "
     "casando até 5 dias e lendo o gol de cada clube no\n    campo " + Q + "results" + Q + " da API): 1.118 casados, 1.110 placares "
     "iguais (99,3%), 1.098 datas iguais; os mesmos placares divergentes.\n    Imprensa (SKN1-021): 2 jogos do Final Four de 2009/10 "
     "e as finais de 2019/20 e de 2025 batem;\n  - participantes de 2015/16 a 2025/26 iguais aos da SKNFA "
     "(`revisao/SKN1/participantes_sknfa.py`): os rebaixados marcados\n    nesses anos não jogam o ano seguinte; os clubes a mais no "
     "site são de jogos da Division 1 com a etiqueta errada."),
    ("Nenhuma temporada tem duas fontes que se conferem, então está certo pela D-75.",
     "Nenhuma temporada tem duas fontes que se conferem, então está certo pela D-75. Em 2019/20 o nome\n  (Keithroy Freeman) tem "
     "duas fontes (Wikipédia e SKN Pulse, " + Q + "Golden Boot" + Q + "), mas o número só uma (SKN1-021)."),
    ("- **Qual é a 1ª divisão.** É a liga de São Cristóvão:",
     "- **SKN1-021** (`nao-e-erro`): campeões e finais pela imprensa e pela SKNFA, independentes da RSSSF: 2008/09 (SKNVibes),\n"
     "  2015/16 (SKNFA, Best of 3), 2019/20 (SKN Pulse), 2024 (SportsMax) e 2025 (SKNVibes). Todos batem.\n"
     "- **Qual é a 1ª divisão.** É a liga de São Cristóvão:"),
    ("  - a liga de Névis tem campeões próprios e é regional. Fica fora, como no escopo A.",
     "  - a liga de Névis tem campeões próprios e é regional. Fica fora, como no escopo A;\n  - **SKN1-020** (`nao-e-erro`): houve "
     "um só playoff entre os campeões das duas ilhas, o " + Q + "Champion of Champions Cup 2005" + Q + "\n    (`stkitts05` l.149-158: "
     "Bath United 0-3 Village Superstars no 1º jogo, a volta sem resultado). Não há outra edição, a\n    lista não o conta, e o Village "
     "já é o campeão de 2004/05. O Bath United (Névis) jogou a liga em 2015/16 e de 2021/22 a\n    2025/26 e nunca foi campeão nem "
     "vice. Nenhum título saiu de torneio com clubes de Névis: não há pergunta."),
    ("e pela SKNFA (o mesmo patrocinador, " + Q + "Fast Cash" + Q + "). Decisão SKN1-D1;",
     "e pela SKNFA (o mesmo patrocinador, " + Q + "Fast Cash" + Q + "). A própria RSSSF diz " + Q + "SPD United were renamed Saddlers "
     "United" + Q + "\n    (`stkitts2018` l.38), e na SKNFA é o mesmo cadastro (team 144, `fast-cash-spd-united`). Decisão SKN1-D1;"),
    ("- Não se aplica, porque a skn-1 não está no site. Antes de entrar, faltam o SKN1-001 a 003.",
     "- Não se aplica, porque a skn-1 não está no site. Antes de entrar, faltam o SKN1-001 a 003.\n\n"
     "## Código comum da coleta CONCACAF (para juntar com as outras ligas)\n"
     "- `classificacao_comum._REL_NEGADO` não conhece " + Q + "eventually retained" + Q + " (SKN1-002);\n"
     "- `classificacao_comum.d02()` só ordena pela fase final quando a tabela tem fase, e o leitor grava a tabela com fase\n"
     "  vazia; nas edições " + Q + "incompleta" + Q + " o `importar.py` nem chama a `d02()` (SKN1-001; como DOM1-002 e CUB1-003);\n"
     "- `rebaixados_do_ano()` só marca quem está na classificação: o rebaixado de edição com classificação parcial se perde\n"
     "  (SKN1-003; LCA1-001, CUB1-002), e `REBAIXADOS_OUTRAS_FONTES` aceita um clube por temporada (SKN1-004);\n"
     "- o leitor copiado do guy-1 ainda descarta " + Q + "drw" + Q + " (SKN1-018; o conserto do ATG1-006 ficou só no atg-1);\n"
     "- a nota da coluna da direita que divide a linha com o cabeçalho de data: data perdida e nota cortada (SKN1-007, SKN1-008;\n"
     "  o 56be6d25 juntou só as notas recuadas)."),
    ("- Nota: outros revisores trabalharam ao mesmo tempo em `revisao/SKN1/`. Os meus scripts têm o prefixo `cc_`.",
     "- Nota: outros revisores trabalharam ao mesmo tempo em `revisao/SKN1/`. Os scripts do 1º revisor têm o prefixo `cc_`; os do\n"
     "  2º, sem prefixo: `comparar_sknfa.py`, `participantes_sknfa.py`, `d02.py`, `rebaixados.py`, `linhas_fora.py`,\n"
     "  `clubes_banco.py`, `homonimos.py`, `pacote_banco_site.py`, `juntar_achados.py` (cada um com a saída `.txt`).\n"
     "- Imprensa (cache em `data/cache/revisao/SKN1/`): https://www.sknvibes.com/news/newsdetails.cfm/12585 ;\n"
     "  https://www.sknvibes.com/news/newsdetails.cfm/14155 ; https://www.sknvibes.com/news/newsdetails.cfm/126522 ;\n"
     "  https://sknpulse.com/?p=29157 ;\n"
     "  https://sportsmax.tv/football/item/150858-s-l-horsfords-st-paul-s-united-crowned-2024-national-bank-premier-league-champions ;\n"
     "  https://www.sknis.gov.kn/?p=23703 (Final Four de 2017)."),
]
falta = 0
for a, b in rep:
    if a not in s:
        print('NÃO ACHEI:', a[:80])
        falta += 1
        continue
    s = s.replace(a, b, 1)
open(p, 'w', encoding='utf-8').write(s)
print('trocas feitas:', len(rep) - falta, 'de', len(rep))
