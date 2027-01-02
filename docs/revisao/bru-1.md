# Revisão: Campeonato Bruneano (`bru-1`)

Data: 02/01/2027 (1ª revisão). Revisor: grupo AS26 (prefixo `BRU1`). Revisei o pacote **do commit a175f61b** (30/12,
"bru-1: pendências de fonte (parte 3) e rebaixamento"), lido por `git show` e não do disco. O disco é igual ao commit. A
liga não está no banco nem no site.

Achados com prefixo `BRU1`: 6 no total.
- Nenhum alto nem médio: 3 baixos abertos e 3 `nao-e-erro`.
- Nenhuma pergunta ao Guilherme.

**Resumo.**
- **O que está certo:**
  - os 21 campeões e os 15 vices;
  - o rebaixamento, conferido edição a edição: as 20 marcas batem com a página;
  - os placares: o transfermarkt bate em 157 de 157 (2024/25 e 2025/26).
- **O que falta:**
  - o artilheiro de 2025/26 (Pedro Alves, 22), que agora tem duas fontes;
  - os dois jogos "bt", que ficaram fora dos jogos;
  - os autores de 2025/26, que o transfermarkt tem jogo a jogo.
- **Pode subir pelo a175f61b:** sim.

## A. Edições e títulos
- **Campeões:** os 21 de 1984 a 2025/26 (sem campeão: 2011, 2020 e 2021, abandonadas) batem com a lista da RSSSF e com a
  Wikipédia en.
  - De 2012/13 a 2023 batem também com a lista da Wikipédia ms ("Kejuaraan"), que copia a en.
  - https://www.rsssf.org/tablesb/bruneichamp.html ; https://ms.wikipedia.org/wiki/Liga_Super_Brunei
- **Vices:** os 15 de 2002 a 2025/26 são o 2º da tabela da RSSSF e batem com a Wikipédia ms/en.
  - 2018/19 Kasuka, não o Indera da lista en: a própria coleta explica, e a ms dá Kasuka.
  - De 1984 a 1993 não há vice (D-31). O "fechado por falta de prova" (Borneo Bulletin e Pelita Brunei não estão na
    rede) fica aceito.

## B. Classificação, rebaixados e ordem
- **Rebaixamento, edição a edição** (`revisao/BRU1/resumo_rebaixamento.py` e as páginas; BRU1-005, `nao-e-erro`):
  - as 20 marcas batem: 2003 (10), 2004 (2), 2005/06, 2007/08, 2009/10 (2), 2015 (2) e 2017/18 (2);
  - **2003 é queda de verdade**, não só reforma: "bottom-5 of each group relegated to Premier II";
  - 2007/08 March United: a repescagem foi cancelada e "March United do not enter at all" (brunei09). Não caiu;
  - 2004 e 2005/06 Indera ficou;
  - as saídas sem marca têm a frase da página (desistência, não inscrição, a seleção nova de 2012/13).
- **Ordem (BRU1-006, `nao-e-erro`):** a liga usa o `parte2.py` próprio, não o `_ordem_eliminados` do bloco (RC5-597).
  - Em 2002 e 2003 os eliminados só jogaram a 1ª fase, e a campanha toda (D-295) dá a mesma ordem.
  - Nada muda.
- **Varredura** (`varredura_pacote.py`):
  - 10 "mesmo mando repetido", os 10 pares que a coleta já nota;
  - 1 "pontos fora de ordem" esperado (2002, a 2ª fase acima da 1ª).

## C. Jogos e datas
- **Transfermarkt** (BSL1; só tem 2024/25 e 2025/26; `comparar_tm2.py`, casando pelo par sem ordem): 157 jogos casados.
  - O placar bate nos 157 e a data em 155 (BRU1-004, `nao-e-erro`).
  - 202425-0070: o TM dá o dia do complemento (D-259).
  - 202526-0034: o TM e o ogol dão 05/12/2025, mas a RSSSF lista o jogo à parte em 10/12, como adiado. Fica a RSSSF.
- **Datas** (`datas.py`):
  - 10 jogos sem data com "data entre" (D-228) e 7 sem data ("[date?]"), como a página;
  - nenhum jogo fora do ano nem repetido.
- **BRU1-002 (baixa):** "MS ABDB bt Kasuka" (2002) e "Kota Ranger bt Jerudong" (2003) ficam fora dos jogos.
  - A tabela conta os dois.
  - A regra comum (RC5-084, nmi-1) é `vit_m`/`vit_v`, que o painel já mostra.
- **Antes de 2024:** só as fontes da coleta (RSSSF, ogol, Wikipédia). O transfermarkt não tem essas temporadas.

## D. Autores e artilheiros
- Os 6 artilheiros (2004, 2005/06, 2007/08 dois, 2009/10, 2016) têm duas fontes.
- **BRU1-001 (baixa):** 2025/26 tem agora a 2ª fonte.
  - Transfermarkt: "Pedrinho" (Kasuka) 22 gols; no perfil, "Pedro Conceição Alves", nascido em 1999.
  - É o Pedro Alves (born 1999) da Wikipédia, com 22.
  - Entra pela D-75.
- **BRU1-003 (baixa):** o "fechado por falta de prova" dos autores não vale para 2025/26.
  - As 66 fichas do transfermarkt têm os autores (jogo a jogo).
  - Em 2024/25 o TM é incompleto (15 artilheiros, o maior com 3).
- A Wikipédia ms copia a en (mesmas referências), e a D-312 não se aplica.

## E. Clubes
- DPMM = o clube 8796 do banco (mas-1, sgp-1). Nenhum outro nome coincide com clube do banco ou de outro pacote
  (`clubes_banco.py`).
- As identidades da D-29 a e as decisões de 23 e 24/12 (Najip x Bakes, Kuala Belait (1988), Brunei Muara) não foram
  reabertas. Não há prova nova.

## Perguntas ao Guilherme
Nenhuma (`decisoes_BRU1.md`, no scratchpad).

## Arquivos
- Scripts: `revisao/BRU1/`:
  - `resumo_rebaixamento`, `varredura_pacote`, `datas`, `comparar_tm`, `comparar_tm2`, `clubes_banco`, `txt`, `baixar`;
  - servem também às outras 4 ligas do grupo, e as saídas ficam em cada `revisao/<PREFIXO>/`.
- Cache: `data/cache/revisao/BRU1/` (transfermarkt BSL1, Wikipédia ms).
