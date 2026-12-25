"""Nome dos jogadores chineses do transfermarkt na ordem chinesa (sobrenome primeiro), como a RSSSF e a Wikipédia
escrevem ("Lei Wu" -> "Wu Lei", "Dabao Yu" -> "Yu Dabao", "Wenjun Lü" -> "Lu Wenjun").

O transfermarkt escreve o nome dado antes do sobrenome. A troca só acontece com nome de duas palavras, sem hífen, as
duas em pinyin (sílabas da lista abaixo) e a última um sobrenome chinês comum (SOBRENOMES); os outros ficam como estão
(estrangeiros, coreanos com hífen, "Elkeson", "Tim Chow"). O "ü" vira "u", como na RSSSF.

Uso como biblioteca: ordem_chinesa(nome) -> nome.
"""
from __future__ import annotations

import re
import unicodedata

# as sílabas do pinyin (sem tom)
_SILABAS = set("""
a ai an ang ao ba bai ban bang bao bei ben beng bi bian biao bie bin bing bo bu ca cai can cang cao ce cen ceng cha chai
chan chang chao che chen cheng chi chong chou chu chua chuai chuan chuang chui chun chuo ci cong cou cu cuan cui cun cuo
da dai dan dang dao de dei den deng di dia dian diao die ding diu dong dou du duan dui dun duo e ei en eng er fa fan fang
fei fen feng fo fou fu ga gai gan gang gao ge gei gen geng gong gou gu gua guai guan guang gui gun guo ha hai han hang hao
he hei hen heng hong hou hu hua huai huan huang hui hun huo ji jia jian jiang jiao jie jin jing jiong jiu ju juan jue jun
ka kai kan kang kao ke ken keng kong kou ku kua kuai kuan kuang kui kun kuo la lai lan lang lao le lei leng li lia lian
liang liao lie lin ling liu long lou lu luan lun luo lv lu lue ma mai man mang mao me mei men meng mi mian miao mie min
ming miu mo mou mu na nai nan nang nao ne nei nen neng ni nian niang niao nie nin ning niu nong nou nu nuan nuo nv nue o
ou pa pai pan pang pao pei pen peng pi pian piao pie pin ping po pou pu qi qia qian qiang qiao qie qin qing qiong qiu qu
quan que qun ran rang rao re ren reng ri rong rou ru ruan rui run ruo sa sai san sang sao se sen seng sha shai shan shang
shao she shei shen sheng shi shou shu shua shuai shuan shuang shui shun shuo si song sou su suan sui sun suo ta tai tan
tang tao te teng ti tian tiao tie ting tong tou tu tuan tui tun tuo wa wai wan wang wei wen weng wo wu xi xia xian xiang
xiao xie xin xing xiong xiu xu xuan xue xun ya yan yang yao ye yi yin ying yo yong you yu yuan yue yun za zai zan zang zao
ze zei zen zeng zha zhai zhan zhang zhao zhe zhei zhen zheng zhi zhong zhou zhu zhua zhuai zhuan zhuang zhui zhun zhuo zi
zong zou zu zuan zui zun zuo
""".split())
SOBRENOMES = set("""
ai an bai bao bi bian bu cai cao cen chang chen cheng chi chu cui dai deng di ding dong dou du duan fan fang fei feng fu
gao ge geng gong gu guan guo han hao he hong hou hu hua huang ji jia jiang jiao jin jing ju kang ke kong kuang lai lan lang
lei li lian liang liao lin ling liu long lou lu luo lv ma mai mao mei meng mi miao min mo mu ni nie ning ou pan pang pei
peng pi piao pu qi qian qiang qiao qin qiu qu quan ran ren rong ruan rui shan shang shao shen sheng shi shu si song su sun
tan tang tao teng tian tong wan wang wei wen weng wu xi xia xiang xiao xie xin xing xiong xu xue yan yang yao ye yi yin
ying yong you yu yuan yue yun zang zeng gan hui jiao rao sui zong zhai zhan zhang zhao zhen zheng zhong zhou zhu zhuang zou zuo
""".split())


def _sem_acento(s: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", s.replace("ü", "u").replace("Ü", "U"))
                   if unicodedata.category(c) != "Mn")


def _pinyin(palavra: str) -> bool:
    """A palavra é feita de 1 a 3 sílabas de pinyin ("Wenjun", "Xiangchuang")."""
    p = palavra.lower()

    def parte(resto: str, n: int) -> bool:
        if not resto:
            return n > 0
        if n == 3:
            return False
        return any(parte(resto[k:], n + 1) for k in range(len(resto), 0, -1) if resto[:k] in _SILABAS)
    p = p.replace("'", "")   # "Wei'an"
    return bool(re.fullmatch(r"[a-z]+", p)) and parte(p, 0)


def ordem_chinesa(nome: str) -> str:
    n = re.sub(r"\s+", " ", nome or "").strip()
    partes = _sem_acento(n).split(" ")
    if len(partes) == 2 and "-" not in n and all(_pinyin(p) for p in partes) and partes[1].lower() in SOBRENOMES:
        return f"{partes[1]} {partes[0]}"
    return n
