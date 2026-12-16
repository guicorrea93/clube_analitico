# Revisão: Campeonato Líbio (`lby-1`)

Data: 16/12/2026 (primeira revisão). Revisor: grupo LBY1. Achados com prefixo `LBY1` (22: 4 altos, 9 médios, 8 baixos,
1 `nao-e-erro`). Coleta África, commit cc1fde25 (16/12, "Coleta Líbia (lby-1): 54 edições, 5.859 jogos"); o pacote de
hoje é o do commit (nenhuma mudança depois).

**Resumo.** Os 54 rótulos de edição e os 51 campeões batem com o palmarès da Wikipédia fr (54/54, com as três "non
terminé") e com os artigos de temporada da fr (35/35 onde a infobox diz o campeão); os vices batem com as tabelas da fr em 38 de 38 edições e com o
Soccerway nas 9 fases finais que ele cobre. Os placares de 2004/05 a 2025/26 batem 99,5% com o Soccerway (1.648 de 1.657).
Os erros sérios são de rebaixamento e de tabela: 17 rebaixados sem a marca e 8 marcados que jogam o ano seguinte
(LBY1-001/002), a fase do rebaixamento de 1998/99 ignorada (LBY1-003) e dois clubes da 2ª divisão na tabela de 2005/06
(LBY1-004). A `lby-1` já está no banco local (= pacote) e **no site** desde 16/12 às 10:00 (`/dados/lby-1.js` = arquivo local).

## Pacote, banco e site
- 54 edições, 5.859 jogos (5.773 com placar), 12.958 gols, 6 gols com autor, 76 clubes, 0 artilheiros, 774 linhas de
  tabelas publicadas: conferem com os CSVs e com a ficha. Banco local (`db/futebol.db`, 16/12 09:18) = pacote em edições,
  pódio, classificação e jogos (`revisao/LBY1/pacote_x_banco.py`: 0 diferenças). Site: `painel/dados/lby-1.js` (16/12 10:00)
  é igual ao publicado em https://clubeanalitico.pages.dev/dados/lby-1.js; campeão e vice das 54 edições = pacote.
- Varredura de tela adaptada ao pacote (`revisao/LBY1/varredura_pacote.py`, cópia da CIV1; saída `varredura.txt`):
  nenhum clube contra ele mesmo, jogo repetido, data fora dos anos da edição, posição repetida, V+E+D ≠ J ou pontos que não
  fecham. Avisos: "pontos fora de ordem" (LBY1-016, os grupos intercalados), "mesmo mando repetido" (os pares que a coleta
  listou; abandonado + replay em 2008/09, 2021, 2017/18 e 2023/24), "pódio x final" e "fase fora de ordem" em 2017/18
  (LBY1-005), "clube 2 jogos no mesmo dia" (1968/69 e 1971/72 como a página; 2000 a final, LBY1-017), e as edições só com o
  campeão ou com a tabela sem jogos (1987/88: os 17 clubes das 3 rodadas fora da tabela, D-38).
- País novo LBY (Líbia, CAF) no banco; **sem bandeira** no site (LBY1-021). Nenhum dos 76 nomes colide com clube de outro
  pacote ou do banco (comparação sem acento e caixa, D-35).

## Pedidos da coleta (seção 7 do recado)
- **1992/93:** a tabela de confrontos é da própria página e a própria página avisa que não fecha ("2 more losses than
  wins"); a matriz da Wikipédia fr 1992-1993 é a mesma da RSSSF (as 35 diferenças são só o nome "Ittihad Gheryan" que a fr
  dá ao Ittihad al-Askari). Sem outra fonte dos jogos: limite da fonte, nada a corrigir.
- **2025/26:** o Soccerway tem os 5 jogos sem placar no ogol e com eles os 7 clubes fecham com a tabela da RSSSF; ele também
  resolve o Al-Ahli x Al-Madina de 14/05 (Al-Madina 0-1 Al-Ahli de Trípoli, o placar que a coleta deduziu) (LBY1-008). Os
  outros "prováveis" da coleta: Al-Ittihad 0-1 Al-Swihli o Soccerway confirma 0-1 (o ogol, não a tabela); Swihli x Khums e
  Ta'awon x Darnes ficam antes do período do Soccerway. De quebra: 35 jogos do grupo 2 como grupo 1 (LBY1-009).
- **1968/69, 1983/84, 2002/03, 2003/04:** a página tem tabelas de confrontos (1968/69, 1971/72 a 1974/75, 1982/83 a
  1984/85; `revisao/LBY1/matrizes.py`): 920 de 922 células iguais aos jogos. 1968/69: a matriz confirma os jogos (o erro é
  da tabela, como a coleta disse). **1983/84 resolvido:** a matriz troca os placares de Al-Nasr x Al-Dhahra e Al-Nasr x Darnes e
  com isso fecha a tabela do grupo (era o grupo A, não o B) (LBY1-007). 2002/03 e 2003/04: a fr repete a tabela da RSSSF e
  não há outra fonte dos jogos (o Soccerway começa em 2004/05).
- **Mando repetido** (2000, 2003/04, 2008/09, 2017/18, 2021/22): o Soccerway cobre o 2º turno e confirma o mando dos jogos de
  volta (2008/09 Jazeera x Wifaq, 2017/18 Akhdar x Andalus e Madina x Abe, 2021/22 Khums x Abu Salim, 2023/24 Hilal x
  Akhdar); o do 1º turno continua sem 3ª fonte. Em 2003/04 a matriz da fr dá o mando invertido em 32 pares (LBY1-020).
- **2005/06:** os dois clubes da 2ª divisão não deveriam estar na tabela (plano 2.2) e faltam os 5 rebaixados do grupo de
  acesso e rebaixamento (LBY1-004, LBY1-001). **2007/08:** a repescagem fora está certa; mas a mesma repescagem ficou dentro em
  2003/04, 2009/10 e 2021/22 (LBY1-006).
- **Identidades:** ver E (LBY1-012 a 014).

## A. Edições e títulos
- 54 edições (escopo de 16/12; os anos sem campeonato não são edição; fora os regionais, a copa, a 2ª divisão e a liga de
  Wheelus): os mesmos 54 rótulos do palmarès da Wikipédia fr (que dá 1966-67 = "1966/68" e "1967-68 pas de championnat").
- **Campeões:** 54/54 com o palmarès da fr (51 campeões + 1978/79, 2010/11 e 2018/19 "non terminé"); 35/35 com a infobox dos
  artigos de temporada da fr; a lista da Wikipédia ar tem os 51 e mais dois (o Darnes em 1979, pela votação, e o Al-Nasr
  em 2002, que ela também dá ao Ittihad).
  A contagem (Ittihad 18, Ahli Trípoli 14, Ahli Benghazi 4, Tahaddi, Madina e Nasr 3, Mahalla 2) é a da fr e da ar.
- **Vices:** 38 edições conferidas com as tabelas da fr (os dois primeiros de alguma tabela do artigo = campeão e vice):
  38 certas (`revisao/LBY1/vices_fr.txt`); 9 fases finais (2005/06, 2013/14, 2016, 2017/18, 2021/22 a 2025/26) refeitas só com
  os jogos do Soccerway: 9 certas (`sw_fase_final.txt`). Sem 2ª fonte: 1963/64, 1964/65, 1966/68, 1969/70, 2000, 2000/01 (finais).
- **1978/79 e escopo (LBY1-022, `nao-e-erro`):** nenhum dos dois está em `decisoes-guilherme.md` (só no COMECE-AQUI da
  coleta). Concordo com a escolha: é a D-44 (lista da RSSSF, a outra contagem na nota) e a D-31 (sem campeão, sem vice); a fr
  também dá "non terminé" e a ar diz que o campeonato foi cancelado com o Darnes na frente. Falta só registrar.
- **LBY1-005** (média) 2017/18: o playoff de vaga na CAF (novembro de 2017) entrou como "Semifinal" e "Final" da edição; no
  site a disputa termina numa "Final" Al-Ittihad x Al-Tahaddi (o pódio, Al-Nasr campeão, está certo).

## B. Classificação
- Amostra: as 38 temporadas com tabela na fr, 638 linhas: 533 iguais. As 105 diferentes: 1972/73 a 1974/75 a fr recontou com
  3 pontos por vitória (29 linhas), nomes que a fr dá diferente (Ittihad Al-Shourta em 2007/08-2008/09, "Ittihad Gheryan" em
  1991/92-1993/94, "Al Dhahra" em 2001/02, "Wefaq Sabratha" em 1998/99), erros de digitação da fr (2004/05 Swihli, 2007/08 e
  2008/09 gols) e os achados abaixo. Tabelas publicadas x jogos: as divergências da coleta conferem.
- **LBY1-001** (alta) 17 rebaixados sem a marca: 1970/71 Al-Dhahra; 1998/99 Al-Intilaq, Al-Wiffak, Al-Soukour; 2000 Al-Hyad,
  Al-Jadida, Al-Ahli de Benghazi; 2001/02 Al-Sawaed; 2003/04 e 2006/07 Al-Charara; 2005/06 Al-Wahda, Al-Mustaqbal, Al-Majd,
  Al-Uruba, Al-Swihli; 2017/18 Al-Najma e Al-Tersana. O código só lê o "Relegated" da linha da tabela usada (não a linha
  "Relegated: ...", as notas nem as tabelas de playoff).
- **LBY1-002** (alta) 8 marcados que jogam o ano seguinte: 2001/02 Al-Swihli; 2004/05 Al-Ahli de Trípoli, Al-Swihli,
  Al-Tahaddi; 2009/10 Al-Najma, Al-Tahaddi ("all relegated teams were reprieved"); 2024/25 Al-Dhahra e Al-Wefaq de Ajdabiya
  ("apparently later reprieved").
- Conta dos rebaixados (`revisao/LBY1/rebaixados.txt`): 30 edições com tabela, contra a edição seguinte e as notas da página;
  das 71 marcas, 63 certas; contra os "relégués" da fr (25 edições), 10 iguais e 15 diferentes, quase todas pelos LBY1-001/002.
- **LBY1-003** (alta) 1998/99: as posições 9 a 16 são da 1ª fase; a página publica a tabela final do "Relegation Playoff".
- **LBY1-004** (alta) 2005/06: Al-Soukour (2ª divisão) 7º e Al-Harati 14º; o grupo de acesso e rebaixamento fora de ordem.
- **LBY1-006** (média) repescagens contra a 2ª divisão dentro do pacote: 2003/04 (Al-Shat 15º, play-off como rodada 26),
  2009/10 (Al-Wahda 15º), 2021/22 (Al-Thahra e Al-Wefaq 21º e 22º).
- **LBY1-011** (média) 1970/71: a tabela da página não foi lida (formato "  1 Nome  20 11 7 2 32 16 29"); a classificação foi
  calculada (8º e 9º trocados, sem o rebaixado e sem os três que desistiram); a conferência diz "sem tabela".
- **LBY1-016** (baixa) eliminados de grupos diferentes intercalados pela posição no grupo, não pelos pontos (D-02): herdado,
  é o CIV1-019 (mesmo código); casos em 1983/84, 1984/85, 2000, 2017/18, 2021, 2021/22, 2022/23 e 2024/25.
- Temporadas com fases (D-02/D-74): a fase final abre a tabela e os eliminados vêm pela 1ª fase, certo (2013/14, 2016,
  2021/22 a 2025/26; 2024/25 o hexagonal, depois os grupos da fase final); os desempates de título de 1992/93, 1993/94 e
  1996/97 (um jogo) estão como "Fase final" do tipo liga, fora da tabela: sem efeito.
- Punições e bônus (seção 6 da ficha): conferidos na página os de 2005/06 (bônus da 1ª fase, lib06 l.411-418), 2008/09
  (Jazeera -4, lib09 l.51-55), 2022/23 (-3 de seis clubes por W.O. na rodada 10, lib2023 l.31-39 e l.265-272) e 2024/25
  (bônus da fase final, lib2025 l.753-761): certos.

## C. Jogos
- **Soccerway** (fonte nova; ~105 jogos por temporada, o fim de cada uma, 2004/05 a 2025/26; `revisao/LBY1/sw_x_pacote.txt`):
  1.657 jogos casados, 1.648 placares iguais, 1.636 datas iguais (21 diferentes, quase todas de 1 dia: jogo noturno). As 9
  diferenças de placar: 2 finais com pênaltis (o Soccerway soma 1 ao vencedor: 2021 e 2025/26, não é erro), 1 W.O. de 2005/06
  e um "neither showed" de 2022/23 (o Soccerway dá o placar de campo/registro), e os 5 do LBY1-020/LBY1-008. 31 mandos
  diferentes: as fases finais de 2021/22, 2023/24 e 2025/26 (campo neutro; 2021/22 na Tunísia), 2013/14 (3) e 2018/19 (9,
  sem 3ª fonte, LBY1-020). 2010/11: 104 jogos que o pacote não tem (LBY1-015).
- **Wikipédia fr** (tabelas de confrontos de 1968/69 a 2016): 1.288 células, 1.029 iguais, 66 com o mando invertido (2003/04,
  LBY1-020) e 193 por nome (Ittihad Al-Shourta em 2008/09 = LBY1-012; Ittihad Gheryan em 1992/93) e 2010/11 (125, sem jogos
  no pacote).
- **Matrizes da própria RSSSF** (`matrizes.txt`): 922 células, 920 iguais (os 2 do LBY1-007; a outra diferença é o W.O. de 1968/69).
- Amostra por década (placar): 1960s 132 (matriz 1968/69) + 1970s 462 (matrizes 1971/72-1974/75) + 1980s 335 (matrizes
  1982/83-1984/85), só a RSSSF (mesma página) e a fr nas temporadas com matriz; 1990s 332 (1992/93, fr = RSSSF) e nada
  independente; 2000s 1.006 (fr 2001/02-2008/09) + 624 (Soccerway 2004/05-2009/10); 2010s 310 (Soccerway 2013/14-2018/19) +
  ~180 (fr 2013/14 e 2016); 2020s 525 (Soccerway 2021-2025/26). Datas: só o Soccerway (2004/05 em diante).
- **LBY1-007** (média) 1983/84 Nasr x Dhahra e Nasr x Darnes. **LBY1-008** (média) 2025/26: os 5 jogos que faltam e o Ahli x
  Madina. **LBY1-009** (média) 2025/26 e **LBY1-010** (média) 2013/14: grupos errados (2013/14 todos no "B").
- **LBY1-017** (baixa) 2000: a final herda a data da rodada 9 ("Championship Final" sem data; herdado, é o RC5-083/TAN1-001
  com o prefixo "Championship").
- **LBY1-018** (baixa) 3 observações com o resto da outra coluna (herdado, é o RC5-122).
- **LBY1-020** (baixa) 4 placares e 10 mandos diferentes do Soccerway (2018/19, 2021, 2021/22, 2022/23) e os 32 pares de
  2003/04 da fr: manter a RSSSF (as tabelas fecham) e pôr na observação.
- Defeitos comuns de hoje: RC5-121 (ano errado) não: nenhuma data fora dos anos da edição; RC5-123 (nota como jogador) não:
  os 6 gols com autor estão certos; RC5-124 (jogo repetido no mesmo dia) não; RC5-125 (ajuste apagado pela regra "números dos
  jogos") não: a regra só vale em 1968/69 Al-Wahda, sem ajuste de pontos; CIV1-012 (data na nota "played ...") não: nenhuma
  observação com data; CIV1-019 sim (LBY1-016); RC5-122 sim (LBY1-018).

## D. Gols e artilheiros
- 6 gols com autor (finais de 1992/93, 1993/94 e 2021/22): conferem com a página. 0 artilheiros.
- **LBY1-019** (baixa) 2003/04, 2007/08, 2008/09 e 2009/10: as Wikipédias en (guardada pela coleta) e fr dão o mesmo
  artilheiro (entrariam pela D-75; a fr parece copiar a en). A fr tem artilheiro em outras 20 temporadas, sem 2ª fonte.

## E. Clubes
- 76 cadastros conferidos pelos `nomes_fonte`, pelas Wikipédias fr e ar (tabela de participações e de nomes antigos) e pelo
  Soccerway: Al-Ahli de Trípoli x de Benghazi pela cidade da tabela, certo; Al-Shurta = Ittihad Al-Shurta = Polic, certo;
  Al-Ittihad Al-Askari = "Military Union" do Soccerway e do ogol, certo (a fr chama de "Ittihad Gheryan" em 1991/92-1993/94,
  contra a RSSSF e a ar: fica); Ittihad Tawergha (a fr diz "Taajoura"; a ar confirma Tawergha).
- **LBY1-012** (média) Al-Amen Al-Aam (2008/09) = Al-Shurta: a própria RSSSF diz que foi troca de nome (D-LBY1-1 a).
- **LBY1-013** (média) Al-Tahra (2001/02) = Al-Dhahra (Trípoli): a fr, a ar e a lista de promovidos da RSSSF (D-LBY1-1 b).
- **LBY1-014** (baixa) Al-Bashaer = Al-Bashayer (a ar conta 3 temporadas do Bashayer de Misrata); Al-Wiffak de Benghazi
  (a fr diz Sabratha); Al-Thahra de 2021/22 (o Soccerway diz Al-Dahra) (D-LBY1-1 c a e).
- Observação sem achado: a ar dá o "Al-Nahda" como nome antigo do Al-Olympique (até 1973) e a fr põe o "Al Nahtha" de
  1968/69 em Trípoli; o Al-Intilaq de 1996/97 e 1998/99 seria um dos clubes fundidos no Khaleej Surt em 1999 (ar). Sem fonte
  segura: ficam separados.
- Escudos (amostra: as telas de 2005/06, 2017/18 e 2025/26, ~45 clubes): os dos grandes (Ahli Benghazi, Ahli Trípoli,
  Ittihad, Nasr, Hilal, Madina, Swihli, Akhdar, Olympique, Tahaddi) sem nada estranho; sem escudo (círculo verde) Al-Uruba,
  Rafik, Al-Charara, Al-Harati, Al-Wahda, Al-Mustaqbal e Al-Wifaq. Escudos são do agente 1 (sem achado).

## F. Painel (site)
- Telas no site (Chrome sem janela, perfil próprio; prints em `SCRATCH/RC6/LBY1/`): Resumo 2017/18 (pódio certo; "Como foi a
  disputa" termina em "Semifinal" e "Final": LBY1-005), Classificação 2005/06 (Al-Soukour 7º, Al-Harati 14º: LBY1-004),
  Classificação 2017/18 (Al-Najma e Al-Tersana sem nada que diga que caíram; 12º Wahda 16 acima do 13º Khaleej 17:
  LBY1-016) e Jogos 2025/26 (grupo 1 com os jogos do grupo 2: LBY1-009). Sem erro de tela. O cartão "jogos" mostra 195
  em 2017/18 (o pacote tem 196: o não disputado fica fora, PN4-014).
- **LBY1-021** (baixa, agente 1) sem bandeira da Líbia no seletor.

## ERRADO NO AR (altos visíveis no site)
- LBY1-003 (1998/99, posições 9-16) e LBY1-004 (2005/06, clubes da 2ª divisão na tabela). LBY1-001 e LBY1-002 estão no banco e
  no arquivo do site, mas a tela não mostra a marca de rebaixado.

## Perguntas ao Guilherme
1. **D-LBY1-1** identidade: a) Al-Amen Al-Aam = Al-Shurta (rec. juntar); b) Al-Tahra (2001/02) = Al-Dhahra (rec. juntar);
   c) Al-Bashaer (1982/83) = Al-Bashayer (rec. juntar); d) Al-Wiffak de Benghazi = Wifaq de Sabratha? (rec. separados);
   e) Al-Thahra (2021/22) = Al-Dhahra? (rec. separados, e tirar a repescagem).
2. **D-LBY1-2** importar os 104 jogos de 2010/11 do Soccerway, conferidos com a tabela no abandono (rec. sim, como a D-78)?

Detalhes, opções e provas: entregas do grupo LBY1 (achados e decisões no scratchpad da sessão, em `RC6/`) e `revisao/LBY1/`.

## Para a coleta África
Pode seguir para a `cgo-1`, mas antes vale consertar duas coisas que se repetem: a leitura dos rebaixados (só a linha da
tabela usada; as notas "Relegated: ...", "reprieved", as tabelas de playoff de rebaixamento e as repescagens contra a 2ª
divisão ficam de fora ou entram erradas) e a ordem dos eliminados (CIV1-019 / LBY1-016).

## Fontes
- RSSSF (páginas já baixadas pela coleta, para ler as notas e as tabelas de confrontos): https://www.rsssf.org/tablesl/libchamp.html ,
  https://www.rsssf.org/tablesl/lib71.html , lib84, lib99, lib00, lib02, lib03, lib04, lib06, lib07, lib09, lib2010, lib2014,
  lib2018, lib2022, lib2025, lib2026
- Wikipédia fr: https://fr.wikipedia.org/wiki/Championnat_de_Libye_de_football e as temporadas
  "Championnat de Libye de football <AAAA-AAAA>" (ex.: https://fr.wikipedia.org/wiki/Championnat_de_Libye_de_football_2007-2008)
- Wikipédia ar: https://ar.wikipedia.org/wiki/الدوري_الليبي_الممتاز (campeões, participações, nomes antigos)
- Soccerway: https://int.soccerway.com/libya/premier-league-2025-2026/results/ (e 2004-2005 a 2024-2025; feed com ~105 jogos)
- Testados sem uso: kooora/goalzz (não tentados por tempo; a ar cita kooora), transfermarkt (não tentado).
