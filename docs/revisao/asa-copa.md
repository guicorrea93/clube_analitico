# Revisão: FFAS President's Cup (`asa-copa`)

Data: 23/12/2026 (1ª revisão). Revisor: grupo das copas pequenas da Oceania, prefixo `ASAC`. São 3 achados: 2 baixos abertos e 1
`nao-e-erro`. Não há pergunta ao Guilherme. Revisei o pacote do commit d230cb0b (22/12, "Coleta Oceania: President's Cup da
Samoa Americana (asa-copa)"), o último em `data/coleta/asa-copa/pacote`.

**A asa-copa não está no banco nem no site.** O `db/futebol.db` não tem a competição. O endereço
https://clubeanalitico.pages.dev/dados/asa-copa.js devolve a página inicial. Nada está no ar.

**Resumo.**
- **Títulos.** Os 4 campeões e os 4 vices batem com a lista da RSSSF e com a Wikipédia en. Para 2013 e 2014 há também uma fonte
  independente, o Samoa News (matérias da FFAS Media), com placar e local.
- **Item 7 do recado.**
  - a final de 2014 foi no sábado, 29/11/2014: é o que dizem as legendas das fotos do Samoa News (ASAC-001);
  - a lista da RSSSF não confundiu a final de 2014 com o "Cup Match" da liga (ASAC-003).
- **2013.** Faltam o estádio e os autores (ASAC-002).

## Pacote
- **Números.** Os da ficha batem com os CSVs: 4 edições, 17 jogos, 90 gols e 16 clubes, todos da asa-1.
- **Teste de carga.** "4 edições, 17 jogos, 0 clubes novos -> OK".
- **Varredura.** Saída em `revisao/ASAC/varredura.txt`. Os avisos são os esperados:
  - pontos com 3 por vitória;
  - em 2010, o 8º lugar do Pago Youth B, que perdeu nas quartas por W.O., à frente do Pago Youth, eliminado na 1ª fase
    (D-02);
  - as finais únicas sem classificação.

## A. Edições e títulos
- **2010.** Vailoatai Youth 3-2 Lion Heart, depois da prorrogação, em 07/12 no Kananafou. RSSSF e Wikipédia en batem.
- **2012.** Taputimu Youth 1-0 Lion Heart (08/12). Só RSSSF e Wikipédia. A busca achou uma matéria do Samoa News com um jogo
  da fase de grupos de 2012 (Taputimu 2-1 Pago Youth A), mas a página não abriu.
- **2013.** FC SKBC 3-2 Taputimu Youth em 14/12. O Samoa News (17/12/2013) confirma placar e data e acrescenta o estádio (Pago
  Park) e os autores: Gun Kang, 3 gols de pênalti (**ASAC-002**).
- **2014.** Utulei Youth 2-1 Lion Heart. Pelo Samoa News de 05/12/2014, é a final da copa: troféu, MVP da final e "President's
  Perpetual Cup" (**ASAC-003**, `nao-e-erro`). O texto diz "Saturday, Nov. 28", mas as legendas dizem "Saturday, November
  29, 2014" (**ASAC-001**).
- **2011.** "Not held" na RSSSF e na Wikipédia. A edição não está no pacote, o que está certo.

## B. Classificação e fases
- **2010.** 1ª fase com 7 jogos e o Pago Youth B de folga, depois quartas, semifinais e final. A classificação segue a fase
  alcançada (D-02) e está certa.
- **2012 a 2014.** Só a final; a classificação está vazia, como na sam-copa e na tga-copa.

## C. Jogos, datas, W.O.
- **2010.** Os 14 jogos batem com a RSSSF amsamoa2010 em data, placar e mando. O W.O. das quartas (Pago Youth B, "awarded
  0-3") está certo. Os pênaltis da 1ª fase (Pago Youth A 0-0 Lion Heart, 3-5 pên., depois da prorrogação) também.
- **Datas.** A 1ª fase de 2010 foi numa segunda-feira, 11/10, que é feriado (White Monday) na Samoa Americana. É a data da
  página.

## D. Autores e artilheiros
- **Autores.** Há autores em 2012 (Fred Pepa Meredith, pênalti) e 2014 (Samuelu e um gol contra, como no Samoa News). 2013 é
  o ASAC-002.
- **Artilheiros.** Não há nenhum. Está certo.

## E. Clubes
- **Lista.** Os 16 clubes são os da asa-1, com cidade e região iguais.
- **Times B e nomes.** Os times B são clubes à parte (Pago Youth B, Tafuna Jets B). "Pago Youth A" = Pago Youth e "Lion Heart
  A" = Lion Heart.
- **Homônimos.** Nenhum em outro país.

## F. Telas
- A competição não está no site.

## Fontes
- **Nova:** Samoa News, pelo web.archive.org. As matérias da FFAS Media trazem placar, local, autores e legendas com data:
  - 2013: https://web.archive.org/web/20140911001935/http://www.samoanews.com/node/79714
  - 2014: https://web.archive.org/web/20160201172145/http://www.samoanews.com/content/en/utulei-youth-wins-president%E2%80%99s-cup-2-1-thriller
  - o site direto (samoanews.com/node/...) não respondeu hoje.
