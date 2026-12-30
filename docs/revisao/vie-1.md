# Revisão: Campeonato Vietnamita (`vie-1`)

Data: 30/12/2026 (1ª revisão). Revisor: grupo VIE1 (lote 1 da Ásia, RC6). Revisei o pacote **do commit 3b733cb9c**
(25/12, "pendências de fonte: jogos de 1987, 1989, 1997 e 1998 pela VFF; autores do transfermarkt e da Wikipédia vi"),
lido por `git show` e não do disco. No fim da revisão, a classificacao_final.csv e a edicoes.csv no disco já tinham
mudanças ainda sem commit na ordem dos eliminados (a coleta trabalhando no bloco da D-263); não as revisei. A liga
não está no banco nem no site.

Achados com prefixo `VIE1`: 10 no total.
- 2 altos, 4 médios, 2 baixos abertos e 2 `nao-e-erro`.
- Pergunta ao Guilherme: 1 (VIE1-D1).

**Resumo.**
- **O que está certo:**
  - campeão e vice das 42 edições com título (2021 foi abandonada), e os 3ºs;
  - a leitura dos PDFs da VFF: os 434 jogos batem com as páginas;
  - as datas de 2016 a 2025/26 (1.593 de 1.600 iguais ao transfermarkt);
  - a identidade dos clubes.
- **Problemas:**
  - faltam 7 rebaixados, a maioria pela repescagem (VIE1-004, o mesmo defeito do QAT1-001);
  - a classificação de 1997 não é a tabela oficial impressa no PDF da VFF (VIE1-001; decisão VIE1-D1);
  - a ordem pelo D-263 e o desempate pelo confronto direto estão errados (VIE1-005);
  - 5 datas herdadas de cabeçalho (VIE1-006).

## A. Edições e títulos
- **Campeões e vices:** `revisao/VIE1/campeoes_vi.py` compara com a predefinição da Wikipédia vi "Các đội đoạt huy
  chương Giải bóng đá Vô địch Quốc gia Việt Nam":
  - 42 de 42 campeões e 42 de 42 vices batem. A coleta usou a lista da RSSSF e a Wikipédia en; a vi é independente
    para esta lista.
  - Os 3ºs também batem, inclusive os semifinalistas de 1991 a 1993/94.
  - 1991: o vice Quảng Nam-Đà Nẵng (Đà Nẵng) está certo. A vi, o PDF da VFF e o Vietnamnet dão a final contra o Hải
    Quan; a RSSSF está errada.
  - 1985: a vi não dá 3º ("Không có"), porque as semifinais foram por W.O. O pacote põe o TP HCM em 3º pela tabela
    agregada da RSSSF. É a ordem agregada, não um pódio.
- **Edições:**
  - 2021: abandonada, sem campeão, com a tabela do abandono (D-31). Está certo.
  - 1988 e 1999: sem liga. Está certo.
  - **VIE1-007 (baixa):** 2012 começou em 31/12/2011 (en e vi). Os 2 jogos dessa data estão certos, mas a edição tem
    `ano_inicio` 2012.

## B. Classificação, rebaixados e acessos
**PDFs da VFF (o pedido da tarefa).** Os PDFs são os mesmos da coleta (md5 igual) e os conferi como imagem, página a
página, e não pelo texto extraído (VIE1-009, `nao-e-erro`):
- 1997: 132 de 132;
- 1998: 179 de 179, mais os 3 resultados cancelados da nota do PDF. Os 2 placares trocados pela Wikipédia vi estão
  documentados;
- 1987: 72 de 72 no Grupo B e 6 de 6 no Grupo 3 da 2ª fase;
- 1989 Grupo B: a tabela dos 45 jogos é igual à impressa no PDF nos 10 clubes.

**O problema é a tabela, não os jogos:**
- **VIE1-001 (alta):** em 1997, o PDF imprime uma tabela final ("Bảng xếp hạng chung cuộc") diferente da do pacote
  em 10 dos 12 clubes, e a Wikipédia vi copia essa tabela.
  - A tabela do pacote é a da Wikipédia en: diz ter a VFF como fonte, mas é a soma dos jogos do PDF.
  - A tabela do PDF fecha por dentro: V = D e 314 gols pró, os "314 bàn thắng" do texto. Os jogos somam 317.
  - Mudam do 4º ao 12º. Campeão, vice, 3º e os 2 rebaixados ficam.
  - Decisão VIE1-D1, com a recomendação A pela D-74.
- **VIE1-002 (média):** 1997, An Giang x Lâm Đồng da 2ª rodada. O PDF dá 2-0; a grade da vi, 0-2. As outras 109
  partidas da grade batem com o pacote. Com o 0-2, o An Giang fecha a tabela do pacote e o Lâm Đồng fecha a do PDF.
- **VIE1-003 (média):** 1987, as tabelas impressas dos grupos B, C e A trocam a ordem de vários clubes. No B, o Cảng
  Sài Gòn é o 1º e não o 2º. Os classificados de cada grupo não mudam. Vai junto com a VIE1-D1.
- **VIE1-008 (`nao-e-erro`):** em 1998, a tabela impressa tem erros à vista (Đồng Tháp 8-12-16). A do pacote é a da
  vi, que tem o relatório da época de cada jogo.

**Amostra: Wikipédia vi.** `revisao/VIE1/tabelas_vi.py` compara as tabelas "Bảng xếp hạng" dos artigos da vi (cópias
da coleta, que não usou as tabelas da vi), casando as linhas pelos números:
- 358 linhas e 256 iguais.
- O resto se explica:
  - 1997 (VIE1-001);
  - 2020 e 2023: a vi tem a tabela da 1ª fase;
  - 2001/02 e 2010: erros de 1 gol na vi; a RSSSF fecha com os jogos;
  - 2008: o -3 gols do SLNA, já anotado;
  - ordem de empates (VIE1-005);
  - rebaixados (VIE1-004).

**Rebaixados:**
- **VIE1-004 (alta):** faltam 7 rebaixados. A RSSSF dá todos, e nenhum está na 1ª divisão do ano seguinte:
  - 2000/01: Đồng Tháp e Khánh Hòa, abaixo da linha de corte;
  - pela repescagem: 2001/02 Huế, 2006 Hải Phòng, 2008 Bình Định, 2014 An Giang e 2025/26 PVF-CAND. A página dá
    "NB: X relegated".
  - Em `importar.py`, a regra "caiu" descarta a nota com "playoff" e não lê a linha "NB".
- O resto (1980 a 1999/00, 2003 a 2005, 2007, 2009 a 2024/25) bate com a lista de quem sai e entra.

**Ordem:**
- **VIE1-005 (média):** "ordem: D-263/D-268". Exemplos nas temporadas em fases (`parte2.py`):
  - 1987: os perdedores das quartas com Lâm Đồng 20 à frente de Sở Công nghiệp 30;
  - 1989: 5º Long An 20, 6º Dệt Nam Định 21, 7º TP HCM 24;
  - 1991: 3º Hải Phòng 11, 4º TP HCM 19;
  - 1986.
- Na mesma VIE1-005, o empate em pontos das ligas de turno e returno: o pacote desempata pelo saldo geral; o
  critério oficial é o confronto direto, que a vi segue. `revisao/VIE1/confronto_direto.py`:
  - 2007: Thanh Hóa 9º e Khánh Hòa 10º;
  - 2008: TP HCM 5º, Khánh Hòa 6º, HAGL 7º;
  - 2023/24: Thanh Hóa 8º, Bình Dương 9º.
  - Em 2003 o pacote já está certo.

**Ajustes de pontos:**
- 1998: CA Hà Nội -3 e Bình Dương -2, e os 3 cancelados. Batem com a nota do PDF.
- Os "-N" das tabelas de 1986, 1987 e 1991 seguem as tabelas publicadas. O PDF de 1987 tem os mesmos -2 do Cảng Sài
  Gòn, por exemplo. Não reabro.

## C. Jogos e datas
- **Varredura:** `revisao/VIE1/varredura_pacote.py` (cópia do QAT1; saída em `varredura.txt`) achou:
  - "pontos fora de ordem" nas temporadas em fases (VIE1-005);
  - 1982/83 "V+E+D != jogos" (Cảng Hải Phòng e Cảng Sài Gòn; limite da tabela agregada da RSSSF, já anotado);
  - "fase sem jogos" nos grupos sem jogos de 1986 a 1996;
  - 2012, os dois jogos de 31/12/2011 (VIE1-007).
  - Não achou clube com 2 jogos no dia nem jogo repetido.
- **Datas contra o transfermarkt.** `revisao/VIE1/datas_tm.py` usa as rodadas guardadas pela coleta, que usou o
  transfermarkt só para os autores e para conferir placares. De 2016 a 2025/26:
  - 1.600 jogos casados, 1.593 com a mesma data e nenhum placar diferente;
  - **VIE1-006 (média):** a 1ª rodada de 2023 (4 jogos) está sob o cabeçalho "[Feb 2]" da RSSSF, mas o transfermarkt
    e o ogol dão 03/02. O mesmo vale para o Hà Nội 2-1 Quảng Nam de 2024/25, que é de 27/04;
  - nos 2 outros, o ogol confirma o pacote.
- **1997 e 1998:** a grade da vi confere os placares de 1997 (VIE1-002) e a de 1998 (179 de 179).

## D. Artilheiros
São 14 linhas:
- 1997 (Lê Huỳnh Đức 16) e 1998 (Nguyễn Văn Dũng 17) batem com o PDF da VFF, conferido na imagem;
- de 2019 a 2025/26, a coleta já tem a soma igual à lista da Wikipédia en;
- 2004: Amaobi Honest 15, igual ao infobox da en (Amaobi Uzowuru 15);
- **VIE1-010 (baixa):** 2005, Kesley 19 pela soma, que cobre 323 de 340 gols (95,0%). A en dá 21: fica a soma, com
  nota (D-253).

## E. Clubes
- **Banco:** nenhum clube do Vietnã está no banco e nenhum nome do pacote coincide com um clube do banco
  (`revisao/SGP1/clubes_banco.py`). Não há copa da AFC no banco.
- **Identidade:** as decisões de 24/12 (Công An Thanh Hóa ≠ Thanh Hóa; Quân Khu 4 ≠ Navibank) e a regra D-29 a estão
  aplicadas. Os nomes da lista da vi casam com os do pacote em todas as edições: Tổng cục Đường sắt = Hà Nội (1956);
  Ngân hàng Đông Á = Công An TP HCM (1979); Cảng Sài Gòn = Thành phố Hồ Chí Minh.

## F. Painel
A liga não está no banco nem no site: não há tela para conferir.

## Perguntas ao Guilherme
- **VIE1-D1:** 1997 e os grupos de 1987, a tabela impressa no PDF da VFF ou a da Wikipédia en? Recomendação: A, a do
  PDF quando ela fecha por dentro (D-74); em 1998 fica a de hoje. Detalhes em `SCRATCH/RC6/decisoes_VIE1.md`.

## Arquivos
`revisao/VIE1/`:
- `tabela_jogos.py`, `vi1997_grade.py`, `campeoes_vi.py`;
- `tabelas_vi.py` (`.txt`), `datas_tm.py` (`.txt`), `confronto_direto.py`;
- `varredura_pacote.py` (`varredura.txt`), `baixar.py`, `gera_csv.py`.

O cache fica em `data/cache/revisao/VIE1/`: os 4 PDFs da VFF e a Wikipédia vi.
