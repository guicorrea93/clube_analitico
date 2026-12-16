# Plano da dom-1 (1ª revisão, 16/12/2026): tudo é da coleta CONCACAF

Nada está no ar (a dom-1 está só no pacote e no banco local; o site não tem). Pode corrigir antes da recarga do agente 1.

1. Depois da resposta do Guilherme (decisoes_DOM1.md):
   - coleta/dom-1/clubes_dom.py (REGRAS): DOM1-001 (Don Bosco Jarabacoa x Jarabacoa FC; alta), DOM1-005 (Bancredicard = Barcelona Atlético),
     DOM1-006 (La Romana 2005-2007), DOM1-007 (2006 por províncias), DOM1-016, DOM1-017.
   - coleta/comum-concacaf/nomes_ogol.py ("dom-1": "Don Bosco"): DOM1-018 (escudo do Jarabacoa FC).
2. Já (sem decisão):
   - coleta/dom-1/importar.py: DOM1-002 (NIVEL_FASE com as fases do Apertura/Clausura; alta), DOM1-003 (Moca 2019 -1), DOM1-010 (VICES 2001/02
     e 2004/05), DOM1-011 (TOPS, artilheiros da Wikipédia es e en).
   - coleta/dom-1/explicacoes.py: DOM1-004 (REBAIXADOS_OUTRAS_FONTES 2025/26; alta), DOM1-008 (CORRIGE: 11 mandos + 1 a conferir; linhas em
     revisao/DOM1/casos.txt), DOM1-009 (CONSERTA_TEXTO "{" -> "["), DOM1-012 (EXPLICACOES 1975).
   - coleta/dom-1/ler_rsssf.py: DOM1-013 (2020, as duas tabelas de zona), DOM1-014 (fase "Fase final" nas tabelas da liguilla).
   - coleta/comum-concacaf/documentar.py: DOM1-015 (rótulo "menos jogos"; gerar a ficha de novo).
Fontes novas: transfermarkt DOM1/DO1P/DOMP (mando e datas da LDF) e Wikipédia es (artilheiros, vices, clubes).
Código comum: os defeitos abertos de rebaixados_do_ano() e d02() (RC5-107 a 111, 113, 114) não aparecem na dom-1 (DOM1-023); não precisa
parar a coleta da guy-1 por causa da dom-1, mas o NIVEL_FASE (DOM1-002) vale para toda liga nova com Apertura/Clausura como fases.
