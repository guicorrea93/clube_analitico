"""Print ou DOM de uma tela do site (Chrome sem janela, perfil do P2).
uso: python tela.py <slug> <rota> <nome> [png|dom] [largura]"""
import subprocess, sys, os, urllib.parse

SCR = r'C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC5/P2'
CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
slug, rota, nome = sys.argv[1:4]
modo = sys.argv[4] if len(sys.argv) > 4 else 'png'
larg = sys.argv[5] if len(sys.argv) > 5 else '1400'
alt = sys.argv[6] if len(sys.argv) > 6 else '900'
url = f'https://clubeanalitico.pages.dev/?c={slug}#{rota}'
args = [CHROME, '--headless=new', '--disable-gpu', f'--user-data-dir={SCR}/chrome-perfil', f'--window-size={larg},{alt}',
        '--virtual-time-budget=8000', '--hide-scrollbars']
os.makedirs(f'{SCR}/telas', exist_ok=True)
if modo == 'png':
    out = f'{SCR}/telas/{nome}.png'
    subprocess.run(args + [f'--screenshot={out}', url], capture_output=True, timeout=120)
    print(out)
else:
    r = subprocess.run(args + ['--dump-dom', url], capture_output=True, timeout=120)
    out = f'{SCR}/telas/{nome}.html'
    open(out, 'wb').write(r.stdout)
    print(out, len(r.stdout))
