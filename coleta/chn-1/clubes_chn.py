"""Identidade dos clubes da liga chinesa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês, sem "F.C."
quando o nome tem outra palavra ("Beijing Guoan"; "Shenzhen FC", "Henan FC" e "Zhejiang FC" ficam com o FC, como no
artigo). Os nomes de patrocínio mudam quase todo ano (Dalian Wanda, Dalian Shide, Dalian Haichang; Shandong Taishan,
Shandong Luneng; Liaoning Far East, Fushun, Bird, Zhongshun, Zhongyu, Hongyun, Whowin...): todos apontam para o clube.

Identidade (regra D-29 a: troca de nome ou de patrocínio é o mesmo clube; mudança de cidade é o mesmo clube, com a
cidade de cada época na observação; a compra da vaga e a refundação geram outro clube). Do agente, pelos artigos dos
clubes na Wikipédia em inglês (data/coleta/chn-1/wikipedia/clubes/, consulta de 16/12/2026, com as listas de nomes de
cada um) e pelo código do clube no ogol (o mesmo código passa por todos os nomes):
- mudança de cidade, o mesmo clube: Beijing Chengfeng = Shanghai Pudong (1995) = Shanghai Zhongyuan Huili = Shanghai
  International (2003) = Xi'an Chanba (2006) = Shaanxi Chanba/Baorong/Zhongxin/Renhe = Guizhou Renhe (2012) = Beijing
  Renhe (2016; desfeito em 2021); Guangzhou City = Shenyang Liuyao/Haishi/Ginde = Changsha Ginde (2007) = Guangzhou R&F
  (2011); Chongqing Liangjiang Athletic = Wuhan Qianwei = Qianwei Huandao = Chongqing Longxin/Lifan/Qiche/SWM/Dangdai;
  Shanghai Shenxin = Nanchang Bayi Hengyuan = Nanchang Hengyuan; Shanghai United = Zhuhai/Shanghai Zobon (2005);
  Harbin Guoli = Shaanxi Guoli; Yanbian Funde = Jilin Samsung (1994) = Yanbian Hyundai/Aodong = Jilin Aodong; o
  Liaoning foi "Beijing Sanyuan" no fim de 2003 (RSSSF, china03: "Liaoning were renamed Beijing Sanyuan");
- troca de nome, o mesmo clube: Guangzhou FC = Guangzhou Apollo = Xiangxue = Pharmaceutical = Evergrande (desfeito em
  2025); Shanghai Port = Shanghai East Asia = SIPG; Shandong Taishan = Jinan Taishan = Shandong Luneng; Tianjin Jinmen
  Tiger = Tianjin FC/Samsung/Lifei = Tianjin TEDA; Shenzhen FC = Feiyada = Ping'an = Jianlibao = Kingway = Shangqingyin
  = Xiangxue = Ruby (desfeito em 2024); Zhejiang FC = Zhejiang Greentown/Lucheng = Hangzhou Greentown; Henan FC =
  Henan Construction/Jianye/Siwu = Henan Songshan Longmen; Jiangsu FC = Jiangsu Maint = Sainty = Suning (desfeito em
  2021); Sichuan First City = Sichuan Quanxing = Dahe = Guancheng; Wuhan Optics Valley = Wuhan Yaqi/Hongtao K/
  Hongjinlong/Huanghelou/Guanggu; Wuhan Yangtze River = Wuhan Zall = Wuhan FC; Qingdao Hainiu = Etsong Hainiu =
  Qingdao Beer/Hademen/Beilaite/Zhongneng/Jonoon; Cangzhou Mighty Lions = Shijiazhuang Yongchang/Ever Bright; Tianjin
  Tianhai = Tianjin Quanjian; Guizhou FC = Guizhou Hengfeng (Zhicheng); Dalian Shide = Dalian Wanda = Haichang; Dalian
  Professional = Dalian Aerbin = Yifang = Pro; Bayi = August 1st = Army August 1st (Zhenbang, Xiangtan); Chengdu
  Tiancheng = Chengdu Blades; Xiamen Blue Lions = Xiamen Xiaxin = Lanshi; Yunnan Hongta; Guangzhou Matsunichi =
  Guangzhou Songri;
- separados: Dalian Shide (desfeito em 2012) ≠ Dalian Professional (refundado em 2009 pelo Aerbin) ≠ Dalian Yingbo
  (2021); Guangzhou FC ≠ Guangzhou City ≠ Guangzhou Matsunichi; Guangdong Hongyuan (desfeito em 2001; vendeu a vaga)
  separado do resto; Shanghai Shenhua ≠ Shanghai Port ≠ Shanghai Shenxin ≠ Shanghai United ≠ Beijing Chengfeng; Qingdao
  Hainiu ≠ Qingdao FC (Huanghai, 2013-2022) ≠ Qingdao West Coast; Liaoning Whowin (desfeito em 2020) ≠ Liaoning
  Tieren; Wuhan Optics Valley ≠ Wuhan Yangtze River ≠ Wuhan Three Towns; Chongqing Liangjiang Athletic ≠ Chongqing
  Tonglianglong; Tianjin Jinmen Tiger ≠ Tianjin Tianhai;
- grafias erradas da RSSSF: "Guangzhou Xiangxue" (2008, rodada 30) é o Shenzhen Xiangxue; "Shangdong", "Sichuang",
  "Shenznen", "Yabian", "Chongqing Ligan/Lijun Xinganjue", "Liaoning Hunyong" (Hongyun), "Shanghai Zhongyuan H.".
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, região, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Bayi": ("Beijing", "Beijing", "CHN"),
    "Beijing Chengfeng": ("Beijing", "Beijing", "CHN"),
    "Beijing Guoan": ("Beijing", "Beijing", "CHN"),
    "Cangzhou Mighty Lions": ("Cangzhou", "Hebei", "CHN"),
    "Changchun Yatai": ("Changchun", "Jilin", "CHN"),
    "Chengdu Rongcheng": ("Chengdu", "Sichuan", "CHN"),
    "Chengdu Tiancheng": ("Chengdu", "Sichuan", "CHN"),
    "Chongqing Liangjiang Athletic": ("Chongqing", "Chongqing", "CHN"),
    "Chongqing Tonglianglong": ("Chongqing", "Chongqing", "CHN"),
    "Dalian Professional": ("Dalian", "Liaoning", "CHN"),
    "Dalian Shide": ("Dalian", "Liaoning", "CHN"),
    "Dalian Yingbo": ("Dalian", "Liaoning", "CHN"),
    "Guangdong Hongyuan": ("Guangzhou", "Guangdong", "CHN"),
    "Guangzhou City": ("Guangzhou", "Guangdong", "CHN"),
    "Guangzhou FC": ("Guangzhou", "Guangdong", "CHN"),
    "Guangzhou Matsunichi": ("Guangzhou", "Guangdong", "CHN"),
    "Guizhou FC": ("Guiyang", "Guizhou", "CHN"),
    "Harbin Guoli": ("Harbin", "Heilongjiang", "CHN"),
    "Harbin Yiteng": ("Harbin", "Heilongjiang", "CHN"),
    "Hebei FC": ("Langfang", "Hebei", "CHN"),
    "Henan FC": ("Zhengzhou", "Henan", "CHN"),
    "Jiangsu FC": ("Nanjing", "Jiangsu", "CHN"),
    "Liaoning Tieren": ("Shenyang", "Liaoning", "CHN"),
    "Liaoning Whowin": ("Shenyang", "Liaoning", "CHN"),
    "Meizhou Hakka": ("Meizhou", "Guangdong", "CHN"),
    "Nantong Zhiyun": ("Nantong", "Jiangsu", "CHN"),
    "Qingdao FC": ("Qingdao", "Shandong", "CHN"),
    "Qingdao Hainiu": ("Qingdao", "Shandong", "CHN"),
    "Qingdao West Coast": ("Qingdao", "Shandong", "CHN"),
    "Shandong Taishan": ("Jinan", "Shandong", "CHN"),
    "Shanghai Port": ("Shanghai", "Shanghai", "CHN"),
    "Shanghai Shenhua": ("Shanghai", "Shanghai", "CHN"),
    "Shanghai Shenxin": ("Shanghai", "Shanghai", "CHN"),
    "Shanghai United": ("Shanghai", "Shanghai", "CHN"),
    "Shenzhen FC": ("Shenzhen", "Guangdong", "CHN"),
    "Shenzhen Peng City": ("Shenzhen", "Guangdong", "CHN"),
    "Sichuan First City": ("Chengdu", "Sichuan", "CHN"),
    "Tianjin Jinmen Tiger": ("Tianjin", "Tianjin", "CHN"),
    "Tianjin Tianhai": ("Tianjin", "Tianjin", "CHN"),
    "Wuhan Optics Valley": ("Wuhan", "Hubei", "CHN"),
    "Wuhan Three Towns": ("Wuhan", "Hubei", "CHN"),
    "Wuhan Yangtze River": ("Wuhan", "Hubei", "CHN"),
    "Xiamen Blue Lions": ("Xiamen", "Fujian", "CHN"),
    "Yanbian Funde": ("Yanji", "Jilin", "CHN"),
    "Yunnan Hongta": ("Kunming", "Yunnan", "CHN"),
    "Yunnan Yukun": ("Yuxi", "Yunnan", "CHN"),
    "Zhejiang FC": ("Hangzhou", "Zhejiang", "CHN"),
}

# chave normalizada (sem acento, minúscula, sem "F.C."/"FC" no fim, sem a cidade entre parênteses; ', -, . e / viram
# espaço)
REGRAS: list[tuple[str, str]] = [
    (r"^(army )?(august 1st|bayi|ba yi)( (zhenbang|xiangtan))?$|^army august 1st( (zhenbang|xiangtan))?$", "Bayi"),
    (r"^shanghai (pudong|international|zhongyuan( h| huili)?)$|^xi ?an chanba( international)?$|"
     r"^shaanxi (chanba|baorong|zhongxin|neo china|zhongjian|renhe)$|^(guizhou|beijing) renhe$|^beijing chengfeng$|^guizhou moutai$|^inter shanghai$|^shaanxi chan ba$",
     "Beijing Chengfeng"),
    (r"^beijing (guo ?an|hyundai( cars)?|hongdeng|sinobo guoan)$", "Beijing Guoan"),
    (r"^(cangzhou mighty lions|shijiazhuang (yongchang|ever bright))$", "Cangzhou Mighty Lions"),
    (r"^changchun yatai$", "Changchun Yatai"),
    (r"^chengdu rongcheng$", "Chengdu Rongcheng"),
    (r"^chengdu (blades|tiancheng|wuniu)$", "Chengdu Tiancheng"),
    (r"^chongqing tongliang ?long$", "Chongqing Tonglianglong"),
    (r"^chongqing (lifan|li([gj]an|jun) xinganjue|lifan xinganjue|xinganjue|longxin|qiche|swm|dangdai( lifan)?|"
     r"liangjiang( athletic)?)$|^(wuhan )?qianwei( huandao)?$", "Chongqing Liangjiang Athletic"),
    (r"^dalian (aerbin|yifang|pro|professional)$", "Dalian Professional"),
    (r"^dalian (wanda( shide)?|shide|haichang)$", "Dalian Shide"),
    (r"^dalian yingbo$", "Dalian Yingbo"),
    (r"^guangdong hongyuan$", "Guangdong Hongyuan"),
    (r"^(shenyang (liuyao|huayang|haishi|haishe|sealion|ginde|jinde)|changsha ginde|guangzhou (r&f|city))$", "Guangzhou City"),
    (r"^guangzhou (songri|matsunichi)$", "Guangzhou Matsunichi"),
    (r"^guangzhou( (apollo|geely|sunray cave|pharmaceutical|gpc|evergrande( taobao)?))?$", "Guangzhou FC"),
    (r"^guizhou( (hengfeng( zhicheng)?|zhicheng))?$", "Guizhou FC"),
    (r"^(shaanxi guoli( (hans beer|lijun))?|shaanxi lijun guoli|harbin guoli)$", "Harbin Guoli"),
    (r"^harbin yiteng$", "Harbin Yiteng"),
    (r"^hebei( china fortune)?$", "Hebei FC"),
    (r"^henan( (construction|jianye|siwu( jianye)?|songshan longmen))?$", "Henan FC"),
    (r"^jiangsu( (maint|sainty|guoxin sainty|suning))?$", "Jiangsu FC"),
    (r"^liaoning tieren$", "Liaoning Tieren"),
    (r"^liaoning( (far east|yuandong|dongyao|hangxing|shuangxing|tianrun|fushun( tegang)?|bird|zhongshun|zhongyu|"
     r"hongyun|hunyong|whowin|xiyang))?$|^beijing sanyuan$", "Liaoning Whowin"),
    (r"^meizhou hakka$", "Meizhou Hakka"),
    (r"^nantong zhiyun$", "Nantong Zhiyun"),
    (r"^qingdao (huanghai|fc)$|^qingdao$", "Qingdao FC"),
    (r"^qingdao west coast$", "Qingdao West Coast"),
    (r"^qingdao ((etsong |yizhong )?hainiu|manatee|yizhong|beer|hade?men|hadamen|beilaite|sbright|zhongneng|zhongcheng|jonoon)$",
     "Qingdao Hainiu"),
    (r"^(shan[g]?dong|jinan) (taishan( (jiangjun|general))?|luneng( taishan)?)$", "Shandong Taishan"),
    (r"^shanghai (port|sipg|east asia|dongya)$", "Shanghai Port"),
    (r"^shanghai (greenland )?shenhua( (sva|top))?$", "Shanghai Shenhua"),
    (r"^(shanghai shenxin|nanchang( (august 1st|bayi))?( hengyuan)?)$", "Shanghai Shenxin"),
    (r"^shanghai (united|zobon)$", "Shanghai United"),
    (r"^shenzhen peng city$", "Shenzhen Peng City"),
    (r"^shen(zh|zn)en( (feiyada|ping ?an( (insurance|kejian))?|kejian ping ?an|jianlibao|kingway|shangqingyin|"
     r"xiangxue( eisiti)?|ruby|asia travel))?$", "Shenzhen FC"),
    (r"^sichuan[g]? (quanxing( (langjiu|shuijinfang))?|dahe|guancheng|first city|shangwutong)$", "Sichuan First City"),
    (r"^tianjin (jinmen tiger|tigers|teda( (cec|dingxin))?|kangshifu|samsung|lifei)$|^tianjin$", "Tianjin Jinmen Tiger"),
    (r"^tianjin (quanjian|tianhai)$", "Tianjin Tianhai"),
    (r"^wuhan (yaqi|hongtao k|hongjinlong|huanghelou|guanggu|optics valley)$", "Wuhan Optics Valley"),
    (r"^wuhan three towns$", "Wuhan Three Towns"),
    (r"^wuhan( (zall|yangtze river))?$", "Wuhan Yangtze River"),
    (r"^xiamen (xiaxin|lanshi|blue lions)$", "Xiamen Blue Lions"),
    (r"^(jilin (samsung|aodong)|yabian (hyundai|aodong)|yanbian( (hyundai|aodong|fude|funde))?)$", "Yanbian Funde"),
    (r"^yunnan hongta$", "Yunnan Hongta"),
    (r"^yunnan yukun$", "Yunnan Yukun"),
    (r"^(zhejiang( (greentown|lucheng))?|hangzhou( (nabel|9top|daikin))? (greentown|lucheng))$", "Zhejiang FC"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)$", "", s)                          # "Henan Jianye (Zhengzhou)": a cidade
    s = re.sub(r"['`\-/.,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r" f ?c$", "", s).strip()
    return s


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    if k == "guangzhou xiangxue" and tp == "2008":   # RSSSF, china08, rodada 30: é o Shenzhen Xiangxue
        return "Shenzhen FC"
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None
