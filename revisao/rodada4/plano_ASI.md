# Plano de correção — grupo ASI (coleta Ásia) — 03/12/2026

Todos os ids são da coleta Ásia (quem_corrige = coleta-asia). Ordem: gravidade x tamanho x custo.
Ferramentas da revisão para conferir depois de corrigir: revisao/ASI/varredura.py, datas_repetidas.py,
datas_falsas_rsssf.py, comparar_tm.py (transfermarkt), jsl_tabelas.py, kor_wiki_jogos.py.

## 1. Leitores da RSSSF (código comum a três ligas; corrigir ANTES do qat-1, que usa a mesma receita)
- coleta/uae-1/ler_rsssf.py
  1. UAE1-003 (alta, no ar): linha de tabela sem número de posição (empate) herda a posição -> 1989/90 com o Al-Shabab de Dubai.
  2. UAE1-001 (alta, no ar): padrão "N.Nome J V E D Pts" sem gols -> 1985/86 com 10 clubes, Al-Nasr de Dubai campeão em 1º.
  3. UAE1-002 (alta, no ar): padrão "N.Nome NN points" -> 1982/83 com Al-Wasl em 1º e Sharjah em 2º.
- coleta/ksa-1/ler_rsssf.py, coleta/irn-1/ler_rsssf.py (o mesmo _data() está em coleta/uae-1/ e coleta/kor-1/ler_rsssf.py; no kor-1 a RSSSF é só conferência; o coleta/qat-1/ ainda não tem leitor: nascer já corrigido)
  4. KSA1-001 e IRN1-001 (media): _data() lê autores como data ("[Junior 6", "[Faysal Marzooq 80", "[Janmaleki 32"): 22 linhas no ksa-1, 7 no irn-1; 5 datas impossíveis no banco (1981-03-74, 2003-03-65, 2003-03-80, 2005-01-32, 2006-03-52) e autores perdidos. Conferir com: python -I revisao/ASI/datas_falsas_rsssf.py ksa-1 uae-1 irn-1 (deve dar 0) e a busca de datas inválidas.
  5. KSA1-002 (media): zerar a data ao abrir seção nova sem data (1997/98 rodadas 19, 21, 22; 3º lugar de 1996/97 = 04/06/1997).
  Reimportar ksa-1, uae-1 e irn-1 e comparar os pacotes (git diff --stat), como pede o plano 2.3.

## 2. Correções de jogos (explicacoes.py de cada liga), fonte nova: transfermarkt + Wikipédia ar/en
- coleta/uae-1/explicacoes.py
  6. UAE1-004 (media): awd 3-0 Al-Wasl x Al-Nasr de Dubai 2022/23 (Emirates 24|7).
  7. UAE1-005 (media): Ittihad Kalba 1-2 Al-Nasr 2010/11 (fecha a tabela da RSSSF).
  8. UAE1-006 (baixa): 28 datas de 2023/24 (ogol +1 dia).
- coleta/ksa-1/explicacoes.py
  9. KSA1-006 (media): finais e 3º lugar de 1994/95 e 1995/96 (Wikipédia ar) — fecha a pendência.
  10. KSA1-003 (media): 7 placares/mandos do ogol (2009/10, 2011/12, 2018/19).
  11. KSA1-004 (media): Al-Nassr 6-2 Al-Raed 2002/03.
  12. KSA1-005 (media): datas de 2012/13 (17 e 26/11/2012) e 2000/01 (18/02/2001).
  13. KSA1-007 (baixa): 1996/97, achar 3ª fonte antes.
- coleta/irn-1/explicacoes.py, fontes.py, importar.py
  14. IRN1-003 (media): awd 3-0 Esteghlal x Malavan 2025/26 (resolve a pendência); Chadormalou x Gol Gohar 0-3 depois de 2ª fonte.
  15. IRN1-002 (media): data da RSSSF em vez da do ogol quando houver (2006/07, 2007/08, 2008/09, 2012/13, 2013/14, 2017/18, 2018/19).
  16. IRN1-005 (media): Sanat Naft 2-1 Tractor (20/10/2018); 2010/11 Shahrdari Tabriz 2-4 Paykan e os 4 mandos.
  17. IRN1-006 (media): classificação de 1970/71 e 1971/72 com os clubes da fase regional.
  18. IRN1-004 (baixa): awd Fajr Sepasi 0-3 Pas Tehran 2006/07.
  19. IRN1-007 (baixa): nomes "Sha. Sari", "IrSotter", "Pas Hamedan (anos 1970)" (coleta/irn-1/clubes_irn.py).
- coleta/jpn-1/explicacoes.py e importar.py
  20. JPN1-001 (media): tabelas da JSL 1980 e 1981 pelo 全史 (Wikipédia ja).
- coleta/kor-1/nomes_kor.py
  21. KOR1-001 (baixa): nomes de jogo dos artilheiros estrangeiros.
- coleta/comum-asia/documentar.py
  22. JPN1-002 (nao-e-erro): tirar a pendência do artilheiro de 1986/87.

## 3. Depois das decisões do Guilherme
- IRN1-008 (D-ASI-01, Paykan), JPN1-003 (D-ASI-02, J1 2026), KOR1-002 (D-ASI-03, K League 2026).

## Para o agente 1 (sem id novo)
- PN4-002 (pódio da uae-1) deixa de acontecer em 1982/83, 1985/86 e 1989/90 quando os itens 1 a 3 forem feitos; o aviso "1989/90 é esperado" do avisos-do-painel.md está errado (é o UAE1-003).
