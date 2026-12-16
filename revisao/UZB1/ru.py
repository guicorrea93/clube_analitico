"""Revisão UZB1: lê os artigos de temporada da Wikipédia ru ("Чемпионат Узбекистана по футболу <ano>", cache da
revisão em data/cache/revisao/UZB1/wiki/, baixados por baixar_ru.py). Fonte que a coleta NÃO usou.

- tabela(ano): a tabela final (wikitable antiga, {{ФТ-команда}} ou Module:Sports table), com o clube no nome do pacote;
- matriz(ano): a matriz "Результаты матчей" (wikitable antiga ou #invoke:sports results): {(mandante, visitante): "g:g"};
- jogos(ano): a lista de jogos com data ("Список матчей", 2009-2016, e "Football box collapsible", 2019 em diante);
- artilheiros(ano): a tabela "Бомбардиры" (jogador, clube, gols);
- infobox(ano): campos da caixa (победитель, третье место, выбывшие команды...).
Só leitura."""
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from baixar_wiki import wikitext

# link (ou rótulo) da ru -> clube do pacote
LINK = [
    (r'^(АГМК|Алмалык) \(футбольный клуб\)$|^АГМК$|^Алмалык$|^ОКМК', 'OKMK'),
    (r'^Академия', 'Akademiya Tashkent'), (r'^Ангрен|^Семург', 'Angren'), (r'^Андижан|^Навруз', 'Andijon'),
    (r'^Арал|^Орол', 'Orol Nukus'), (r'^Атласчи', 'Atlaschi'), (r'^Бунёдкор|^Бунедкор|^Курувчи', 'Bunyodkor'),
    (r'^Бухара|^Нурафшон|^Бухоро', 'Bukhara'), (r'^Вабкент|^Вобкент', 'Vobkent'), (r'^Гулистан|^Шифокор', 'Guliston'),
    (r'^Динамо \(футбольный клуб, Самарканд\)|^Динамо$|^Мароканд|^Самарканд|^Афросиаб', 'Dinamo Samarqand'),
    (r'^Дустлик|^Политотдел', 'Dustlik'), (r'^Зарафшан', 'Zarafshon Navoiy'), (r'^Касансай', 'Kosonsoy'),
    (r'^Кимёгар \(футбольный клуб, Алмалык\)', 'Kimyogar Olmaliq'),
    (r'^Кимёгар \(футбольный клуб, Чирчик\)|^Чирчик', 'Kimyogar Chirchiq'),
    (r'^Коканд|^Темирйулчи', 'KOKAND'), (r'^Кызылкум', 'Qizilqum'), (r'^Локомотив', 'Lokomotiv Tashkent'),
    (r'^МХСК|^ЦСКА|^Пахтакор-79', 'MHSK'), (r'^Маш', "Mash'al Mubarek"), (r'^Металлург', 'Metallurg Bekabad'),
    (r'^Навбахор', 'Navbahor Namangan'), (r'^Насаф', 'Nasaf'), (r'^Нефтчи', 'Neftchi Fergana'), (r'^Обод', 'Obod'),
    (r'^Олимпик', 'Olympic Tashkent'), (r'^Пахтакор', 'Pakhtakor'), (r'^Согдиана', 'Sogdiana Jizzakh'),
    (r'^Сурхан|^АСК', 'Surkhon Termez'), (r'^Трактор', 'Traktor Tashkent'), (r'^Тупаланг|^Тўпаланг', "To'palang Sariosiyo"),
    (r'^Турон \(футбольный клуб, Фергана\)', 'Turon Yaypan'), (r'^Турон|^Туран', 'TURON'), (r'^Хорезм|^Динамо \(Ургенч', 'Khorazm'),
    (r'^Цементчи|^Сементчи', 'Sementchi Kuvasoy'), (r'^Чиланзар', 'Chilanzar'), (r'^Шахрихан', 'Shahrixon'),
    (r'^Шуртан', 'Shurtan Guzar'), (r'^Янгиер', 'Yangiyer'), (r'^Уз-Донг|^Уз Донг', 'Uz-Dong-Joo'),
]


def clube(txt, ano):
    m = re.search(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]', txt)
    cands = [m.group(1), m.group(2) or ''] if m else [re.sub(r"[\'{}\[\]]", '', txt).strip()]
    for c in cands:
        c = c.strip().replace('ФК ', '').strip('«» ')
        for rx, nome in LINK:
            if re.search(rx, c):
                if nome == 'KOKAND':
                    return 'Kokand' if ano <= 2011 else 'Kokand 1912'
                if nome == 'TURON':
                    return 'Orol Nukus' if ano <= 2001 else 'Turon Yaypan'
                return nome
    return '?' + (cands[0] if cands else txt)


def _secao(w, nomes):
    for n in nomes:
        m = re.search(r'\n=+\s*' + n + r'[^\n]*=+\s*\n', w)
        if m:
            fim = re.search(r'\n==[^=]', w[m.end():])
            return w[m.end(): m.end() + (fim.start() if fim else len(w))]
    return ''


def _num(s):
    s = re.sub(r"<[^>]+>|'''|''", '', s).strip()
    s = s.replace('−', '-').replace('–', '-')
    m = re.search(r'-?\d+', s)
    return int(m.group()) if m else None


def tabela(ano):
    w = wikitext('ru', 'Чемпионат Узбекистана по футболу %d' % ano) or ''
    s = _secao(w, ['Итоговая таблица', 'Турнирная таблица', 'Первый этап'])
    out = []
    if '{{ФТ-команда' in s:
        for m in re.finditer(r'\{\{ФТ-команда\|(.*?)\}\}(?=\s*(\{\{|\n|$))', s, re.S):
            ps = [p for p in re.split(r'\|(?![^\[]*\]\])', m.group(1))]
            pos, nome = _num(ps[0]), ps[1]
            v, e, d, gp, gc = (_num(x) for x in ps[2:7])
            extra = {k.strip(): val for k, _, val in (p.partition('=') for p in ps[7:] if '=' in p)}
            out.append(dict(pos=pos, clube=clube(nome, ano), nome=nome, j=v + e + d, v=v, e=e, d=d, gp=gp, gc=gc,
                            pts=3 * v + e + (_num(extra.get('штраф', '0')) or 0) * (-1 if extra.get('штраф') else 0), extra=extra))
        return out
    if '#invoke:Sports table' in s:
        ordem = re.search(r'team_order\s*=\s*([^\n]+)', s).group(1)
        ordem = [x.strip() for x in ordem.split(',') if x.strip()]
        def g(k, t):
            m = re.search(r'\|\s*' + k + '_' + t + r'\s*=\s*([^|\n]*)', s)
            return m.group(1).strip() if m else ''
        for i, t in enumerate(ordem, 1):
            v, e, d, gp, gc = (int(g(k, t) or 0) for k in ('win', 'draw', 'loss', 'gf', 'ga'))
            adj = int(g('adjust_points', t) or 0)
            out.append(dict(pos=i, clube=clube(g('name', t), ano), nome=g('name', t), j=v + e + d, v=v, e=e, d=d, gp=gp, gc=gc,
                            pts=3 * v + e + adj, adj=adj))
        return out
    m = re.search(r'\{\|(.*?)\n\|\}', s, re.S)
    if not m:
        return out
    for lin in re.split(r'\n\|-[^\n]*', m.group(1))[1:]:
        lin = lin.strip()
        if not lin.startswith('|') or lin.startswith('|}'):
            continue
        cel = [c for c in re.split(r'\|\||\n\|', lin.lstrip('|'))]
        cel = [re.sub(r'^\s*(align|style|bgcolor|width)[^|\[]*\|', '', c).strip() for c in cel]
        if len(cel) < 9:
            continue
        nums = [_num(c) for c in cel[2:]]
        pos = _num(cel[0])
        if len(nums) >= 7 and None not in nums[:7]:
            j, v, e, d, gp, gc, pts = nums[:7]
            out.append(dict(pos=pos, clube=clube(cel[1], ano), nome=cel[1], j=j, v=v, e=e, d=d, gp=gp, gc=gc, pts=pts))
    return out


def matriz(ano):
    w = wikitext('ru', 'Чемпионат Узбекистана по футболу %d' % ano) or ''
    s = _secao(w, ['Результаты матчей'])
    res = {}
    if '#invoke:sports results' in s:
        nomes = {k: clube(v, ano) for k, v in re.findall(r'\|\s*name_(\S+?)\s*=\s*(\[\[[^\n]*?\]\])', s)}
        for a, b, r in re.findall(r'\|\s*match_(\S+?)_(\S+?)\s*=\s*([^\n|]*)', s):
            r = r.strip()
            if r and a in nomes and b in nomes:
                res[(nomes[a], nomes[b])] = r
        return res
    m = re.search(r'\{\|(.*?)\n\|\}', s, re.S)
    if not m:
        return res
    linhas = []
    for lin in re.split(r'\n\|-[^\n]*', m.group(1))[1:]:
        lin = lin.strip()
        if not lin.startswith('|'):
            continue
        cel = re.split(r'\|\|', lin.lstrip('|'))
        nome = re.sub(r'^[^|\[]*\|', '', cel[0]) if '[[' not in cel[0].split('|')[0] else cel[0]
        vals = [re.sub(r'^\s*(bgcolor|style|align)[^|]*\|', '', c).strip() for c in cel[1:]]
        linhas.append((clube(cel[0], ano), vals))
    clubes = [c for c, _ in linhas]
    for c, vals in linhas:
        for k, v in enumerate(vals[:len(clubes)]):
            v = re.sub(r"<[^>]+>|'''", '', v).strip()
            if k < len(clubes) and clubes[k] != c and v:
                res[(c, clubes[k])] = v
    return res


def jogos(ano):
    w = wikitext('ru', 'Чемпионат Узбекистана по футболу %d' % ano) or ''
    out = []
    s = _secao(w, ['Список матчей'])
    for m in re.finditer(r'\|\s*(\d\d)\.(\d\d)\.(\d{4})\s*\|\|\s*([^|]*?)\s*\|\|\s*(\[\[[^\]]+\]\])\s*\|\|\s*([^|]+?)\s*\|\|\s*(\[\[[^\]]+\]\])', s):
        d, mo, y, hora, a, r, b = m.groups()
        out.append(dict(data=f'{y}-{mo}-{d}', hora=hora.strip(), m=clube(a, ano), v=clube(b, ano), res=r.strip()))
    for m in re.finditer(r'\{\{Football box collapsible(.*?)\n\}\}', w, re.S):
        b = m.group(1)
        def g(k):
            mm = re.search(r'\|\s*' + k + r'\s*=\s*([^\n]*)', b)
            return mm.group(1).strip() if mm else ''
        dt = re.search(r'Start date\|(\d{4})\|(\d+)\|(\d+)', g('date'))
        hora = re.match(r'(\d\d?:\d\d)', g('time'))
        out.append(dict(data='%s-%02d-%02d' % (dt.group(1), int(dt.group(2)), int(dt.group(3))) if dt else '',
                        hora=hora.group(1) if hora else '', m=clube(g('team1'), ano), v=clube(g('team2'), ano),
                        res=g('score'), rodada=g('round')))
    return out


def artilheiros(ano):
    w = wikitext('ru', 'Чемпионат Узбекистана по футболу %d' % ano) or ''
    s = _secao(w, ['Бомбардиры', 'Лучшие бомбардиры'])
    out = []
    for lin in re.split(r'\n\s*\|-[^\n]*', s):
        cel = [c.strip() for c in re.split(r'\|\|', lin.strip().lstrip('|'))]
        if len(cel) >= 4:
            nome = re.sub(r'\{\{[^}]*\}\}', '', cel[1])
            nome = re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]', r'\1', nome)
            nome = re.sub(r"^\s*align=\"?left\"?\s*\|", '', nome).strip(" '")
            g = _num(cel[-1])
            if g is not None and nome:
                out.append(dict(pos=_num(cel[0]), jogador=nome, clube=clube(cel[2], ano), gols=g))
    return out


def infobox(ano):
    w = wikitext('ru', 'Чемпионат Узбекистана по футболу %d' % ano) or ''
    m = re.search(r'\{\{Сезон спортивного соревнования(.*?)\n\}\}', w, re.S)
    out = {}
    if m:
        for k, v in re.findall(r'\n\|\s*([^=\n]+?)\s*=\s*([^\n]*)', m.group(1)):
            out[k] = v
    return out


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    a = int(sys.argv[1])
    for x in tabela(a):
        print(x)
    mz = matriz(a)
    print(len(mz), list(mz.items())[:5])
    js = jogos(a)
    print(len(js), js[:3])
    print(artilheiros(a)[:5])
