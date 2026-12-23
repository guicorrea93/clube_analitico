# Pontas soltas da Oceania: reanálise de 23/12/2026

Feita por 3 subagentes, só análise (nada mudado). Fase 4 parada por ordem do Guilherme (23/12), sem as 3ªs divisões
por enquanto. Nada aqui foi corrigido: cada item espera a ordem do Guilherme. **Feitos em 23/12 (ordem do Guilherme): itens 1, 2, 3,
5, 6 e 7** (correção de identidades da Nova Zelândia; ver o item 36 do COMECE-AQUI). **Item 13 (tah-2) feito em 23/12** (item 37 do
COMECE-AQUI). **Item 14 (tuv-copa) feito em 23/12** (item 38); item 16: Kiribati registrado como
sem copa, com a nota da National Day Tournament de 2025. **Itens 9, 10 e 12 (fiji91, fiji96, newcal88) feitos em 23/12** (item 39);
item 11 sem nada a fazer. **Item 8 (nzl-1 de 2026) feito em 23/12** (item 40). Item 15: sem data para a 2ª fase da
KIFF Pro League (campeão entre fevereiro e maio de 2027; conferir no fim de janeiro). Item 4 (Waterside Canterbury):
pesquisa de 23/12 (Ultimate NZ Soccer, DBSouthern/id77: "FORMED 1944 as Waterside ... Name changed to Woolston Working
Men's Club in 1969", com a ficha dos jogos de 1965-1968; RSSSF sem conflito): o mesmo clube, evidência média-forte;
8 jogos da nzl-copa (1964-1968); **juntado ao Woolston em 23/12, com o ok do Guilherme** (item 41).

## Nova Zelândia

1. **FC Nelson x Nelson Suburbs (nzl-copa): dois clubes; a regra da copa está errada. Prioridade alta.**
   `clubes_copa.ERROS` tem `"fc nelson": "Nelson Suburbs"`: a copa tem 9 jogos do Nelson Suburbs contra ele mesmo
   (2011-0039, 2012-0066, 2017-0058, 2018-0047, 2019-0067, 2022-0077, 2024-0091, 2025-0057, 2026-0068) e o clube duas
   vezes na mesma fase em 2012, 2022, 2023, 2024, 2026. Evidência forte: Wikipédia "FC Nelson" (fusão de 2011, "Not to
   be confused with Nelson Suburbs FC"), as páginas da Chatham Cup e a RSSSF põem os dois no mesmo jogo; o jogo de 2014
   que justificou a regra é do FC Nelson (erro da Wikipédia). Impacto: ~29 jogos em 15 edições passam para o FC Nelson,
   +1 clube; a nzl-2 já separa. **Sugestão: o teste de carga conferir mandante = visitante.**
2. **"Woolston Working Mens Club" / "Woolston WMC" = Woolston (o mesmo clube). Prioridade alta.** Wikipédia "Woolston
   Technical" (Waterside 1951 -> Woolston WMC 1969; Christchurch City = fusão 2000-01; Woolston Technical 2007; Cashmere
   Technical 2012); RSSSF nz01 ("replaced by founding clubs Christchurch Technical and Woolston WMC"). nzl-2: 174 jogos
   passam a "Woolston", 18 de 1999 a "Woolston B" (RSSSF nz99: "Woolston WMC B"), 22 de 2002 a "Woolston"; nzl-copa: 7
   jogos. Mudar `clubes_nzl.py` (linha 206: aceitar "working mens club", fim em 2006).
3. **Christchurch City de 2000-2001 posto no "Christchurch City AFC" (o clube antigo). Prioridade alta.** Regra sem ano
   em `clubes_copa.py` (linha 125). nzl-copa: 5 jogos -> "Christchurch City" (nzl-1); nzl-2: 42 jogos (Mainland
   2000-2001) -> "Christchurch City B" (RSSSF nz00 "Christchurch City B", nz01 "2nds"). Acrescentar
   `(r"^christchurch city$", "Christchurch City", 2000, 2001)` em `REGRAS_ANO`.
4. **Waterside Canterbury (1964-1968) = Woolston antes de 1969:** evidência média (só a Wikipédia); nzl-copa 8 jogos (1964
   já no banco). Prioridade baixa.
5. **Queenstown = Queenstown Rovers** (forte: Wikipédia "Queenstown AFC"; o "Queenstown" preenche 2009-2010 dos Rovers):
   nzl-2 33 jogos, nzl-copa 3. Prioridade média.
6. **Tauranga City United (2000) = Tauranga City** (forte: Wikipédia; D-66 e): nzl-2 24 jogos e o vice de 2000, nzl-copa
   3. Começar a regra da nzl-1 em 2000 e tirar o `FIXOS_ANO` da nzl-2. Prioridade média.
7. **Red Sox de 2002-2004 = Red Sox Riverside** (a fusão de 1998, RSSSF nz97; os três clubes continuam separados; o
   Red Sox Manawatu é de 2005): nzl-2 54 jogos, nzl-copa 5. Prioridade média/baixa.
8. **nzl-1 de 2026: a temporada terminou** (final 13/12/2026, Auckland City 3-3 Wellington Olympic, 5-6 pen.; campeão
   Wellington Olympic; RSSSF nzchamp atualizada em 20/12, mas nz2026 ainda 404). Fontes: Wikipédia "2026 New Zealand
   National League" (completa: Northern 132, Central 90, Southern 90, fase nacional 55, final em artigo próprio; 3 jogos
   de playoff de acesso a 2027), ogol 214719, soccerassociation pasta 2526, Ultimate NZ Soccer. ~368 jogos (+3).
   Decisões: o playoff de acesso a 2027; o formato novo de 2027 (liga nacional de temporada inteira). Prioridade média:
   fazer agora ou esperar a nz2026 da RSSSF.

## Nova Caledônia, Samoa Americana, Fiji

9. **ncl-copa 2022, OC Hmeleck de Lifou: o erro não existe.** O jogo de Lifou (newcal2022 l.334) está nas eliminatórias,
   fora do trecho da copa; os 4 jogos do Hmeleck na copa (2022 e 2026) são do de Nouméa. Corrigir só as anotações
   erradas em `coleta/ncl-2/clubes_ncl2.py` (docstring, linhas 23-24) e `docs/coleta/pedidos-oceania.md` (linha ~1030).
10. **asa-1 2012 (Vaitogi, Kiwi, Pago Youth B): o pacote segue a fonte.** O Pago Youth B foi 7º (não 8º); a OFC
    (09/08/2013, archives-9051) confirma que Vaitogi United (6º) e Kiwi Soccers (8º) saíram, "replaced" por FC SKBC e
    Taputimu Youth, sem dizer a causa (o Kiwi não teve time masculino em 2013). Só completar a observação de 2012.
    Prioridade baixa.
11. **fij-copa 1997: título dividido confirmado** (fiji97 "title and prize were shared", fijicuphist, Wikipédia "Joint
    winners", Fijivillage 2013). O "1997 Labasa 1-0 Nadi" da fijicuphist é a final do Battle of the Giants. Nada a mudar.
12. **Páginas antigas da RSSSF:** fiji24, 34, 38-76, 90, 95: nada para a fij-1 nem a fij-copa (só o IDC de 1938-1976, 125
    jogos, para a fase 4). **fiji91 -> fij-1 1991:** vice Nasinu, 3º e 4º Nadroga e Ba, repescagem Suva x Levuka;
    **fiji96 -> fij-1 1996:** nota da repescagem (Rewa x Lami). **newcal88 -> ncl-copa 1988:** a data da final (16/10/1988).
    newcal74, 75, 76, 79: nada. Cópias no scratchpad `pontas\ilhas\web\`.

## Taiti, Tuvalu, Kiribati

13. **tah-2 2015/16 e 2016/17 pela FTF: dá para pôr os jogos. Prioridade alta.** L2_P1_2015 (108 jogos) e L2_P1_2016 (84,
    4 W.O.): J-V-E-D-GP-GC batem 100% com a RSSSF; em 2015/16 a FTF não tem os bônus (vale a RSSSF). 3 regras de clube
    por ano: "AS PUEU" (2015) = AS Taravao AC; "TEFANA" (2016) = AS Tefana B; "TAIARAPU FC" (2016) = AS Taiarapu B.
    +192 jogos (1.803 -> 1.995), 2 edições completas.
14. **tuv-copa (Independence Cup), a fase 2 que faltou: 28 edições, ~86 jogos (84 com placar). Prioridade alta.** Fontes:
    RSSSF tuvalucuphist e tuvalucup02 + páginas da tuv-1. A pesquisa da fase 4 errou em dois pontos: 2015 tem a final
    (2-1 Manu Laeva) e 2022 não tem jogos de grupo com placar. Precisa de mapa próprio ilha = clube (o da tuv-1 só vale
    até 2006). Decisões: a) mapa ilha = clube, contagem de títulos da lista na observação; b) "Vaitupu" de 2015 = Tofaga;
    c) 2018 só Funafuti "A"; d) 2023 só "Taulaga"; e) "bt" sem placar; fora o 3º lugar de 2012, o "n/p" de 2021 e os
    grupos de 2022; f) datas só onde a página dá; g) final de 2022 2-0 ("1-0" na observação); h) fora B-Teams, Outer
    Islands, Overall, Tutokotasi Cup.
15. **KIFF Pro League 2026: sem campeão** (2ª fase sem data nem resultados). Conferir de novo em janeiro.
16. **Kiribati "sem copa": vale, mas corrigir o texto:** a RSSSF kiri2025 (já no repositório) tem a "Tarawa - National Day
    Tournament 2025" inteira (final 12/07, SB Rainbow I 2-1 Tekinati FC), uma edição só de clubes de Tarawa.
    Alternativa: `kir-copa` com 1 edição. Prioridade média (decisão).
