# Revisão: Campeonato Guamês (`gum-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS27 (prefixo `GUM1`). Revisei o pacote **do commit b27784634** (30/12,
"gum-1: pendências de fonte (parte 3) e rebaixamento"), lido por `git show`. É o último commit do pacote no
origin/main. A liga não está no banco nem no site.

Achados com prefixo `GUM1`: 3, todos `nao-e-erro`. Nenhuma pergunta ao Guilherme.

**Resumo.**
- **O que está certo:**
  - os 34 campeões (35 edições; 2019/20 abandonada) e os 20 vices;
  - os 10 rebaixados, inclusive os 7 da reforma de 2024;
  - as identidades de época (G-Force, Silver Bullets, Staywell Zoom e Shipyard Haya = Guam Shipyard; Tumon Taivon =
    Tumon SC);
  - a ordem das fases finais de 2024 e 2025, pela disputa do 3º.
- **O que não deu:** os placares de 2000 a 2006 e de 2015/16 a 2019/20 só têm as fontes da coleta (a RSSSF, a
  Wikipédia en e o ogol, que não cobre esses anos).
- **Pode subir pelo b27784634:** sim.

## A. Edições e títulos
- **Campeões** (GUM1-002, `nao-e-erro`): os 34 batem com a lista da RSSSF (guamchamp) e com a da Wikipédia en.
  - 1994: o "Tumon Taivon" é o Tumon Soccer Club (a RSSSF soma os 2 títulos).
- **Vices de 1998 e 1999:** são os perdedores da final geral entre os campeões da Spring e da Fall (D-02).
- **2019/20:** abandonada, sem campeão (D-31).

## B. Classificação, rebaixados e acessos
- **Rebaixados** (GUM1-001, `nao-e-erro`):
  - 2012/13: Doosan ("Relegated").
  - 2015/16: Sidekick e Southern Cobras, pela Wikipédia ("Team changes"). A Division One de 2016/17 tem 5 clubes.
  - **2024 (o "para a revisão olhar"):** os 7 de baixo. A liga de 2025 foi dividida, e "the top-8 were placed in the
    Håya Division". A marca está certa, como na D-113.
  - 2004: "Crushers, Carpet Master and GKTV do not enter fall league (presumably relegated)" é dentro da mesma edição
    (Spring e Fall), e sem prova. Sem marca, certo.
  - 2025 e 2026: sem rebaixamento. O Guam Shipyard desistiu antes de 2026 e fica fora.
- **Ordem (D-295):** em 2024 e 2025 a disputa do 3º decide o 3º e o 4º (Quality Distributors e Strykers nos pênaltis).
  - 2024: os lugares do 5º ao 8º são os dos jogos de classificação.
  - Não achei caso do RC5-597.
  - As edições de 2000 a 2006 (Spring e Fall, com muitos jogos sem placar) não conferi a fundo: a ordem é a da coleta.
- **Tabelas x jogos:** 179 de 225 linhas fecham. As outras são das edições de 2001 a 2006 (jogos incompletos) e de
  2017/18 (Guam Shipyard e Pago Bay, o jogo "awarded 0-3 against both", que a tabela da RSSSF conta).

## C. Jogos e datas
- **Varredura:**
  - os "mesmo mando repetido" são dos três a cinco turnos da liga (2007 a 2016/17) e da ordem da lista;
  - 7 "pontos fora de ordem", todos da fase alcançada;
  - nenhum jogo repetido, nenhum clube com 2 jogos no dia, nenhuma data fora da temporada.
- **"awd" sem placar:** o 201718-0106 é a derrota dada aos dois clubes, que o plano de coleta prevê. Está certo.
- **Fonte independente:** não achei.
  - O site da GFA dá 403.
  - O transfermarkt não tem a liga.
  - O Pacific Daily News não tem arquivo aberto.

## D. Autores e artilheiros
- Os 12 artilheiros (2007/08 a 2025) têm duas fontes: a RSSSF, a Wikipédia e as notas da GFA.
- 2026 fica sem artilheiro, certo: nenhuma fonte dá.

## E. Clubes
- **Shipyard Haya** (GUM1-003, `nao-e-erro`): a fusão Guam Shipyard + Haya United de 2017/18 continua o Shipyard (D-29 a
  3). O Haya United de 2016/17 fica à parte.
- **Seleções de base** (Guam U-18 campeão de 2004, U-15, U-17, U-19) estão como clubes, como a RSSSF e a lista de
  campeões.
- **Homônimos:** nenhum nome coincide com clube de outro país. Os genéricos já levam "(Guam)": Navy, Pumas, Tigers,
  Islanders, Rovers.

## Perguntas ao Guilherme
Nenhuma.

## Arquivos
- Scripts: `revisao/GUM1/` (`txt`, `baixar`, `varredura_pacote`).
- Scripts comuns do grupo: `revisao/SRI1/ordem.py`, `revisao/SRI1/datas.py` e `revisao/PAK1/fecha_tabela.py`.
