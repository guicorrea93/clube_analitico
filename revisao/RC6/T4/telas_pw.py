"""RC6 T4 (24/12/2026): telas que precisam escolher a fase dos jogos (Chrome sem janela, perfil próprio no SCRATCH).
Só leitura do site. Uso: python revisao/RC6/T4/telas_pw.py <pasta de saída> <pasta do perfil>"""
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
OUT, PERFIL = sys.argv[1], sys.argv[2]
U = "https://clubeanalitico.pages.dev"
CH = "C:/Program Files/Google/Chrome/Application/chrome.exe"
TELAS = [  # nome, largura, url, fase (texto da opção do #cpj-sel) ou None, página inteira
    ("kir1_jogos_2006_3o_d", 1400, "?c=kir-1#campeonato/jogos/2006", "3º", False),
    ("kir1_jogos_2013_3o_m", 420, "?c=kir-1#campeonato/jogos/2013", "3º", False),
    ("nclcopa_jogos_2011_m", 420, "?c=ncl-copa#campeonato/jogos/2011", "Oitavas", True),
    ("tahcopa_jogos_1977_m", 420, "?c=tah-copa#campeonato/jogos/1977", None, False),
    ("tahcopa_jogos_1979_d", 1400, "?c=tah-copa#campeonato/jogos/1979", None, False),
    ("tah2_part_1999_m", 420, "?c=tah-2#campeonato/participantes/1999/00", None, True),
    ("tah2_part_2009_d", 1400, "?c=tah-2#campeonato/participantes/2009/10", None, True),
    ("tah1_class_2020_m", 420, "?c=tah-1#campeonato/classificacao/2020/21", None, True),
    ("nzlcopa_jogos_2023_reg_d", 1400, "?c=nzl-copa#campeonato/jogos/2023", "1ª fase", True),
    ("nzlcopa_jogos_1952_m", 420, "?c=nzl-copa#campeonato/jogos/1952", None, False),
    ("nzlcopa_jogos_1995_d", 1400, "?c=nzl-copa#campeonato/jogos/1995", None, False),
    ("asa1_podio_m", 420, "?c=asa-1#historia/podio", None, True),
    ("asa1_class_9900_m", 420, "?c=asa-1#campeonato/classificacao/1999/2000", None, False),
    ("asacopa_curio_m", 420, "?c=asa-copa#historia/curiosidades", None, True),
    ("asa2_curio_m", 420, "?c=asa-2#historia/curiosidades", None, True),
    ("tga1_class_7172_d", 1400, "?c=tga-1#campeonato/classificacao/1971/72", None, False),
]

with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(PERFIL, executable_path=CH, headless=True, viewport={"width": 1400, "height": 900})
    pg = ctx.new_page()
    for nome, w, url, fase, inteira in TELAS:
        pg.set_viewport_size({"width": w, "height": 900})
        pg.goto(U + "/" + url, wait_until="networkidle")
        pg.wait_for_timeout(2500)
        info = ""
        if fase:
            ops = pg.eval_on_selector_all("#cpj-sel option", "os => os.map(o => [o.value, o.textContent])")
            alvo = next((v for v, t in ops if fase in t), None)
            info = f"fases={[t for _, t in ops]} escolhida={alvo}"
            if alvo is not None:
                pg.eval_on_selector("#cpj-sel", "(s, v) => { s.value = v; s.dispatchEvent(new Event('change', {bubbles: true})); }", alvo)
                pg.wait_for_timeout(800)
        larg = pg.evaluate("() => [document.documentElement.scrollWidth, window.innerWidth]")
        pg.screenshot(path=f"{OUT}/{nome}.png", full_page=inteira)
        txt = pg.inner_text("main") if pg.query_selector("main") else pg.inner_text("body")
        open(f"{OUT}/{nome}.txt", "w", encoding="utf-8").write(txt)
        print(nome, "largura (página, janela):", larg, info)
    # o seletor de competições: a ncl-2 não pode aparecer
    pg.set_viewport_size({"width": 1400, "height": 900})
    pg.goto(U + "/?c=ncl-1#historia/podio", wait_until="networkidle")
    pg.wait_for_timeout(2000)
    html = pg.content()
    print("ncl-2 no HTML da página:", "ncl-2" in html, "| 'Nova Caledônia' 2ª no HTML:", "Caledônia 2" in html)
    pg.goto(U + "/?c=ncl-2#historia/podio", wait_until="networkidle")
    pg.wait_for_timeout(2500)
    pg.screenshot(path=f"{OUT}/ncl2_d.png")
    print("?c=ncl-2 abre:", pg.inner_text("h1") if pg.query_selector("h1") else "(sem h1)", "| url final:", pg.url)
    ctx.close()
