"""Revisão BER1 (24/12/2026): mostra o texto de uma página da RSSSF da coleta (data/coleta/ber-1/rsssf/<nome>.html) do mesmo
jeito que o leitor comum da coleta (cópia de coleta/comum-concacaf/rsssf_concacaf.texto), numerado como o fonte_id do pacote
("rsssf:berm97:91" = linha 91 aqui; o leitor conta a partir de 0). Só leitura.
Uso (raiz): python -I revisao/BER1/txt.py berm66 [linha_ini linha_fim]"""
import html, re, sys
sys.stdout.reconfigure(encoding='utf-8')


def linhas(nome):
    """Lista em que linhas(n)[i] é a linha de índice i do leitor da coleta."""
    b = open(f'data/coleta/ber-1/rsssf/{nome}.html', 'rb').read()
    try:
        t = b.decode('utf-8')
    except UnicodeDecodeError:
        t = b.decode('cp1252', 'ignore')
    t = re.sub(r'<br\s*/?>', '\n', t, flags=re.I)
    t = re.sub(r'</?(p|h\d|tr|div)\b[^>]*>', '\n', t, flags=re.I)
    t = html.unescape(re.sub(r'<[^>]+>', '', t)).replace('\xa0', ' ').replace('\r\n', '\n').replace('\r', '\n')
    return [l.expandtabs(8).rstrip() for l in t.split('\n')]


if __name__ == '__main__':
    ls = linhas(sys.argv[1])
    a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    b = int(sys.argv[3]) if len(sys.argv) > 3 else len(ls) - 1
    for i in range(a, min(b, len(ls) - 1) + 1):
        print(f'{i:4d} {ls[i]}')
