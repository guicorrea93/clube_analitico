# Decisões para o Guilherme: Campeonato Antiguano (atg-1), 1ª revisão (16/12/2026)

### ATG1-D1 Celtics (2012/13) = Smitty (Goldsmitty)?
- **Hoje:** o Celtics de 2012/13 é um clube à parte do Smitty (Goldsmitty em 2009/10, Smitty em 2010/11). A coleta diz que "a RSSSF não liga os dois".
- **Opções:** A) um clube só, com os nomes de época Goldsmitty (2009/10), Smitty (2010/11) e Celtics (2012/13); B) como está, separados.
- **Prova:** https://www.rsssf.org/tablesa/antig2012.html ("Promoted: Celtics (formerly Goldsmitty and Smitty), Fort Road"); o ogol chama o clube de "Goldsmitty Celtic" de 2009/10 a 2012/13 (https://www.ogol.com.br/jogo/2009-11-27-sap-fc-goldsmitty-celtic/1241316); a Wikipédia en de 2011-12 o chama de "A&R Smitty FC" (https://en.wikipedia.org/wiki/2011%E2%80%9312_Antigua_and_Barbuda_Premier_Division).
- **Recomendação:** A. A própria página da RSSSF que a coleta usou diz "formerly Goldsmitty and Smitty". O ogol concorda, e é troca só de nome (D-29 a, item 3).
- **Ids:** ATG1-002.

### ATG1-D2 Villa Lions = Aston Villa? (a) o clube atual; (b) o Aston Villa de 1974/75
- **Hoje:** o Villa Lions (campeão em 1983/84 e 1985/86, na 1ª até 2010/11) e o Aston Villa (Antígua) (de 2018/19 em diante) são dois clubes. O Aston Villa de 1974/75 está junto do de 2018/19.
- **Opções:**
  - a) A: juntar o Villa Lions e o Aston Villa (Antígua), com os nomes de época; B: como está;
  - b) A: o Aston Villa de 1974/75 fica no mesmo clube, com a dúvida na observação; B: separá-lo como "Aston Villa (1974)", até achar prova.
- **Prova:** https://www.rsssf.org/tablesa/antig2017.html (First Division 2016/17: "[*] Villa Lions were renamed Aston Villa"); https://en.wikipedia.org/wiki/F.C._Aston_Villa_(Antigua_and_Barbuda) ("Football Club Aston Villa or Villa Lions ... founded in 1968 ... as the Villa Lions", com os títulos de 1983-84 e 1985-86); a lista de campeões da en liga o Villa Lions ao F.C. Aston Villa (https://en.wikipedia.org/wiki/Antigua_and_Barbuda_Premier_Division); o ogol chama o clube atual de "Aston Villa Lions".
- **Recomendação:** a) A. São duas fontes, e é troca de nome na mesma cidade (St. John's; D-29 a, item 3). b) A. A en dá o clube como fundado em 1968 com os dois nomes, então o Aston Villa de 1974/75 cabe na mesma linha. Se preferir a regra estrita do Pas Hamedan, a opção é B, porque nenhuma fonte cita 1974/75.
- **Ids:** ATG1-003 (e ATG1-016, a cidade).

### ATG1-D3 2011/12: importar os 90 jogos do ogol?
- **Hoje:** a edição tem só a tabela final da RSSSF (a página não tem os jogos).
- **Opções:** A) importar os 90 jogos do ogol (cache da coleta) com fonte "ogol", com a tabela da RSSSF como classificação e a diferença de 1 gol na observação; B) como está, só a tabela.
- **Prova:** `data/cache/ogol-atg-1/40804.json` (jogos de 15/10/2011 a 22/02/2012, por exemplo https://www.ogol.com.br/jogo/2011-10-15-pigotts-bullets-sea-view-farm/2142568). A soma dá a tabela da RSSSF (https://www.rsssf.org/tablesa/antig2012.html) em 7 dos 10 clubes; nos outros 3 a diferença é de 1 gol (um placar). Nas outras 16 temporadas, o ogol deu 1.524 de 1.558 placares iguais ao pacote (`revisao/ATG1/comparar_ogol.txt`). Precedente: a D-78 (civ-1, Soccerway conferido com as tabelas).
- **Recomendação:** A. É a mesma regra da D-78, e o ogol fecha com a tabela quase toda. Uma ressalva: as datas do ogol nas temporadas antigas erram por 1 dia (em 2009/10, todas). Recomendo guardar as datas com uma nota de "data do ogol".
- **Ids:** ATG1-009.

### ATG1-D4 2000/01: Police e Lion Hill Spliff, rebaixados ou não?
- **Hoje:** sem a marca de rebaixado, como diz a nota da página.
- **Opções:** A) como está (sem a marca), com a contradição na observação da edição; B) marcar os dois como rebaixados, porque não jogam a 1ª de 2001/02.
- **Prova:** https://www.rsssf.org/tablesa/antig01.html ("after the season, the relegation of Police and Lion Hill was annulled; they remain at the 1st level"); https://www.rsssf.org/tablesa/antig02.html (os 12 clubes de 2001/02 não incluem os dois; "Promoted: Liberta and Lion Hill" da 2ª divisão em 2002).
- **Recomendação:** A. A frase da página manda, pela regra das frases negadas (RC5-108). A ausência no ano seguinte não basta para marcar (é o defeito que a revisão já apontou no código comum). A observação explica o que a 2ª página mostra.
- **Ids:** ATG1-019.
