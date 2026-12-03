# Decisões do grupo CL4 (clubes e países, 03/12/2026)

Já decididas e não reabertas: D-24 a (Toulouse de 1937 separado), D-24 b (SO Montpellier separado), D-24 c (fusão do
Estrela da Amadora = um só), D-25 a (Green Cross separado), D-25 e ("Olímpia" brasileiro vira "Olímpia-SP": ainda não
aplicada; o CL4-002 mostra o efeito no escudo). Pendente de antes, só lembrada aqui: Paykan (Teerã x Qazvin x Qods,
irn-1; docs/revisao/avisos-do-painel.md).

### D-CL4-01 FC Nancy (1935-1965) e AS Nancy-Lorraine (1967): um clube ou dois?
- Hoje: um cadastro "Nancy" (fra-1 1946/47-1962/63 e 1970/71-2016/17). Achado CL4-017.
- Opções: A) separar "FC Nancy (1935)" e "Nancy" (rec.); B) manter um só.
- Prova: https://fr.wikipedia.org/wiki/Football_Club_de_Nancy ("ne doit pas être confondu avec l'Association sportive
  Nancy-Lorraine, autre club qui a pris sa suite"; a ASNL nasceu em 1967 depois que o FC Nancy perdeu o profissionalismo).
- Recomendação: A. É o mesmo caso do Toulouse FC de 1937 (D-24 a) e a regra "clube refundado é outro cadastro".

### D-CL4-02 Escudo de clube separado por refundação ou compra de vaga
- Hoje: o ogol dá o mesmo código ao clube antigo e ao novo, e os dois saem com o escudo do novo (37 grupos em
  revisao/CL4/lista_escudos_iguais.txt). Ex.: Green Cross com o do Temuco, Bloemfontein Celtic com o do Royal AM, Bay United
  com o do Polokwane City, Wa All Stars com o do Legon Cities, SO Montpellier com o do Montpellier HSC, Dukla Praga com o do
  Příbram. Achados CL4-032 e CL4-033.
- Opções: A) o clube antigo fica sem escudo até achar o da época (rec.); B) aceitar o escudo do sucessor; C) buscar já o
  escudo da época na Wikipédia para os mais vistos (Dukla, Green Cross, Bloemfontein Celtic) e A para o resto.
- Prova: SCRATCH/CL4/folha_suspeitos_1.png; https://fr.wikipedia.org/wiki/Football_Club_de_Nancy (exemplo de clube
  distinto); a própria regra das decisões D-24 e D-25.
- Recomendação: C. Escudo de outro clube é informação errada; os poucos famosos têm escudo na Wikipédia.

### D-CL4-03 Regra de nome único: comparar sem acento, caixa e pontuação
- Hoje: o plano de coleta (2.2, "Nome que já existe") compara o nome exato; "Olimpia" x "Olímpia", "Hercules" x
  "Hércules", "Falcón FC" x "Falcon FC", "Nautico" x "Náutico" passaram e dividem o escudo e as cores no painel (CL4-001).
- Opções: A) a regra passa a comparar sem acento, caixa e pontuação (o mesmo critério do arquivo de escudo), e o agente 1
  muda a chave do escudo para não depender do nome (rec.); B) só o agente 1 muda a chave do escudo; C) deixar.
- Prova: revisao/CL4/homonimos.py; https://clubeanalitico.pages.dev/?c=par-1#clube/resumo/olimpia
- Recomendação: A. Custa uma linha em cada conferência de nomes e evita o mesmo erro nas próximas coletas.

### D-CL4-04 Atlético Tetuán (Liga espanhola 1951/52) e Moghreb Tétouan (Marrocos)
- Hoje: dois cadastros (esp-1 e mar-1) com o mesmo escudo do Moghreb. Sem achado aberto.
- Opções: A) separados, como hoje, e o Atlético Tetuán sem o escudo do Moghreb (rec.); B) um só.
- Prova: https://es.wikipedia.org/wiki/Club_Atl%C3%A9tico_de_Tetu%C3%A1n (o clube espanhol se dividiu em 1956: a parte
  espanhola foi para Ceuta e a marroquina virou o Moghreb).
- Recomendação: A, porque a divisão de 1956 mudou a federação e parte do clube foi para outra cidade (regra: mudança de
  cidade gera outro clube).
