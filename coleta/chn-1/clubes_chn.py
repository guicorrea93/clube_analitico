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
  (2011; a compra de 2011, pela Mazamba e depois pela R&F, foi do clube inteiro, com o registro: um clube só, decisão
  D-156 A do Guilherme, 16/12/2026, CHN1-019); a cidade de cada época vai na observação da classificação
  (explicacoes.CIDADE_EPOCA, D-29 a 1); Chongqing Liangjiang Athletic = Wuhan Qianwei = Qianwei Huandao = Chongqing Longxin/Lifan/Qiche/SWM/Dangdai;
  Shanghai Shenxin = Nanchang Bayi Hengyuan = Nanchang Hengyuan; Shanghai United = Zhuhai/Shanghai Zobon (2005);
  Harbin Guoli = Shaanxi Guoli; Yanbian Funde = Jilin Samsung (1994) = Yanbian Hyundai/Aodong = Jilin Aodong; o
  Liaoning foi "Beijing Sanyuan" no fim de 2003 (RSSSF, china03: "Liaoning were renamed Beijing Sanyuan");
- troca de nome, o mesmo clube: Guangzhou FC = Guangzhou Apollo = Xiangxue = Pharmaceutical = Evergrande (desfeito em
  2025); Shanghai Port = Shanghai East Asia = SIPG; Shandong Taishan = Jinan Taishan = Shandong Luneng; Tianjin Jinmen
  Tiger = Tianjin FC/Samsung/Lifei = Tianjin TEDA; Shenzhen FC = Feiyada = Ping'an = Jianlibao = Kingway = Shangqingyin
  = Xiangxue = Ruby (desfeito em 2024); Zhejiang FC = Zhejiang Greentown/Lucheng = Hangzhou Greentown; Henan FC =
  Henan (a seleção da província, 1973 a 1990) = Henan Construction/Jianye/Siwu = Henan Songshan Longmen; Jiangsu FC = Jiangsu Maint = Sainty = Suning (desfeito em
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
    # 1951 a 1993 (parte 2): as seleções de província e de região, as unidades do exército, os institutos de esporte,
    # os times B e de juventude e as seleções nacionais, sem clube herdeiro
    "1st Ministry Machine Building": ("Shenyang", "Liaoning", "CHN"),
    "Air Force de Beijing": ("Beijing", "Beijing", "CHN"),
    "Anhui": ("Hefei", "Anhui", "CHN"),
    "Bayi Youth": ("Beijing", "Beijing", "CHN"),
    "Beijing Army Unit": ("Beijing", "Beijing", "CHN"),
    "Beijing Sports Institute": ("Beijing", "Beijing", "CHN"),
    "Beijing Sports Institute B": ("Beijing", "Beijing", "CHN"),
    "Beijing Sports Teachers": ("Beijing", "Beijing", "CHN"),
    "Beijing Sports Teachers B": ("Beijing", "Beijing", "CHN"),
    "Beijing Sports Teachers C": ("Beijing", "Beijing", "CHN"),
    "Beijing Workers": ("Beijing", "Beijing", "CHN"),
    "Beijing Youth": ("Beijing", "Beijing", "CHN"),
    "Beijing Youth B": ("Beijing", "Beijing", "CHN"),
    "Central Sports Institute": ("Beijing", "Beijing", "CHN"),
    "Chemicals": ("Shenyang", "Liaoning", "CHN"),
    "Chengdu": ("Chengdu", "Sichuan", "CHN"),
    "Chengdu Army Unit": ("Chengdu", "Sichuan", "CHN"),
    "China B": ("Beijing", "Beijing", "CHN"),
    "China Olympic XI": ("Beijing", "Beijing", "CHN"),
    "China national team": ("Beijing", "Beijing", "CHN"),
    "Chongqing": ("Chongqing", "Chongqing", "CHN"),
    "Dalian Shipyards": ("Dalian", "Liaoning", "CHN"),
    "East China": ("Shanghai", "Shanghai", "CHN"),
    "East China Sports Institute": ("Shanghai", "Shanghai", "CHN"),
    "Engineering Industry": ("Beijing", "Beijing", "CHN"),
    "Foshan": ("Foshan", "Guangdong", "CHN"),
    "Fujian": ("Fuzhou", "Fujian", "CHN"),
    "Gansu": ("Lanzhou", "Gansu", "CHN"),
    "Guangdong Meixian": ("Meizhou", "Guangdong", "CHN"),
    "Guangdong Youth": ("Guangzhou", "Guangdong", "CHN"),
    "Guangdong Youth A": ("Guangzhou", "Guangdong", "CHN"),
    "Guangdong Youth B": ("Guangzhou", "Guangdong", "CHN"),
    "Guangxi": ("Nanning", "Guangxi", "CHN"),
    "Guangzhou Army Unit": ("Guangzhou", "Guangdong", "CHN"),
    "Guangzhou Qianwei": ("Guangzhou", "Guangdong", "CHN"),
    "Guiyang": ("Guiyang", "Guizhou", "CHN"),
    "Guizhou": ("Guiyang", "Guizhou", "CHN"),
    "Hebei": ("Shijiazhuang", "Hebei", "CHN"),
    "Hebei Youth": ("Shijiazhuang", "Hebei", "CHN"),
    "Heilongjiang": ("Harbin", "Heilongjiang", "CHN"),
    "Hunan": ("Changsha", "Hunan", "CHN"),
    "Inner Mongolia": ("Hohhot", "Inner Mongolia", "CHN"),
    "Ji'nan Army Unit": ("Jinan", "Shandong", "CHN"),
    "Jiangxi": ("Nanchang", "Jiangxi", "CHN"),
    "Jilin Youth": ("Changchun", "Jilin", "CHN"),
    "Kunming Army Unit": ("Kunming", "Yunnan", "CHN"),
    "Lanzhou Army Unit": ("Lanzhou", "Gansu", "CHN"),
    "Liaoning B": ("Shenyang", "Liaoning", "CHN"),
    "Liaoning Workers": ("Shenyang", "Liaoning", "CHN"),
    "Liaoning Youth": ("Shenyang", "Liaoning", "CHN"),
    "Light Industry": ("Beijing", "Beijing", "CHN"),
    "Locomotive": ("Beijing", "Beijing", "CHN"),
    "Nanjing Army Unit": ("Nanjing", "Jiangsu", "CHN"),
    "Navy de Beijing": ("Beijing", "Beijing", "CHN"),
    "Ningxia": ("Yinchuan", "Ningxia", "CHN"),
    "North China": ("Beijing", "Beijing", "CHN"),
    "North East China": ("Shenyang", "Liaoning", "CHN"),
    "North East Sports Institute": ("Shenyang", "Liaoning", "CHN"),
    "North West China": ("Xi'an", "Shaanxi", "CHN"),
    "Qinghai": ("Xining", "Qinghai", "CHN"),
    "Red Flag": ("Beijing", "Beijing", "CHN"),
    "Shaanxi": ("Xi'an", "Shaanxi", "CHN"),
    "Shanghai C": ("Shanghai", "Shanghai", "CHN"),
    "Shanghai D": ("Shanghai", "Shanghai", "CHN"),
    "Shanghai Red Team": ("Shanghai", "Shanghai", "CHN"),
    "Shanghai Sports Institute": ("Shanghai", "Shanghai", "CHN"),
    "Shanghai Workers": ("Shanghai", "Shanghai", "CHN"),
    "Shanghai Yangpu": ("Shanghai", "Shanghai", "CHN"),
    "Shanghai Youth": ("Shanghai", "Shanghai", "CHN"),
    "Shanxi": ("Taiyuan", "Shanxi", "CHN"),
    "Shenyang": ("Shenyang", "Liaoning", "CHN"),
    "Shenyang Army Unit": ("Shenyang", "Liaoning", "CHN"),
    "Shenyang Sports Institute": ("Shenyang", "Liaoning", "CHN"),
    "Shenyang Youth": ("Shenyang", "Liaoning", "CHN"),
    "Sichuan Youth": ("Chengdu", "Sichuan", "CHN"),
    "South Central China": ("Wuhan", "Hubei", "CHN"),
    "South Central Sports Institute": ("Wuhan", "Hubei", "CHN"),
    "South West China": ("Chengdu", "Sichuan", "CHN"),
    "South West Sports Institute": ("Chengdu", "Sichuan", "CHN"),
    "Tianjin B": ("Tianjin", "Tianjin", "CHN"),
    "Tianjin Youth": ("Tianjin", "Tianjin", "CHN"),
    "Tibet": ("Lhasa", "Tibet", "CHN"),
    "Wuhan": ("Wuhan", "Hubei", "CHN"),
    "Wuhan Army Unit": ("Wuhan", "Hubei", "CHN"),
    "Wuhan Sports Institute": ("Wuhan", "Hubei", "CHN"),
    "Xinjiang": ("Ürümqi", "Xinjiang", "CHN"),
    "Yunnan": ("Kunming", "Yunnan", "CHN"),
    "Zhejiang": ("Hangzhou", "Zhejiang", "CHN"),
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


# os times de 1951 a 1993 sem clube herdeiro (o nome de exibição é o da RSSSF)
NOMES_ANTIGOS = {
    "1st Ministry Machine Building",
    "Air Force de Beijing",
    "Anhui",
    "Bayi Youth",
    "Beijing Army Unit",
    "Beijing Sports Institute",
    "Beijing Sports Institute B",
    "Beijing Sports Teachers",
    "Beijing Sports Teachers B",
    "Beijing Sports Teachers C",
    "Beijing Workers",
    "Beijing Youth",
    "Beijing Youth B",
    "Central Sports Institute",
    "Chemicals",
    "Chengdu",
    "Chengdu Army Unit",
    "China B",
    "China Olympic XI",
    "China national team",
    "Chongqing",
    "Dalian Shipyards",
    "East China",
    "East China Sports Institute",
    "Engineering Industry",
    "Foshan",
    "Fujian",
    "Gansu",
    "Guangdong Meixian",
    "Guangdong Youth",
    "Guangdong Youth A",
    "Guangdong Youth B",
    "Guangxi",
    "Guangzhou Army Unit",
    "Guangzhou Qianwei",
    "Guiyang",
    "Guizhou",
    "Hebei",
    "Hebei Youth",
    "Heilongjiang",
    "Hunan",
    "Inner Mongolia",
    "Ji'nan Army Unit",
    "Jiangxi",
    "Jilin Youth",
    "Kunming Army Unit",
    "Lanzhou Army Unit",
    "Liaoning B",
    "Liaoning Workers",
    "Liaoning Youth",
    "Light Industry",
    "Locomotive",
    "Nanjing Army Unit",
    "Navy de Beijing",
    "Ningxia",
    "North China",
    "North East China",
    "North East Sports Institute",
    "North West China",
    "Qinghai",
    "Red Flag",
    "Shaanxi",
    "Shanghai C",
    "Shanghai D",
    "Shanghai Red Team",
    "Shanghai Sports Institute",
    "Shanghai Workers",
    "Shanghai Yangpu",
    "Shanghai Youth",
    "Shanxi",
    "Shenyang",
    "Shenyang Army Unit",
    "Shenyang Sports Institute",
    "Shenyang Youth",
    "Sichuan Youth",
    "South Central China",
    "South Central Sports Institute",
    "South West China",
    "South West Sports Institute",
    "Tianjin B",
    "Tianjin Youth",
    "Tibet",
    "Wuhan",
    "Wuhan Army Unit",
    "Wuhan Sports Institute",
    "Xinjiang",
    "Yunnan",
    "Zhejiang",
}

# 1951 a 1993: chave -> nome de exibição; o clube de hoje só quando o artigo dele tem o nome naquela época (a lista de
# nomes do artigo ou o link da lista de campeões da Wikipédia): Liaoning, Tianjin, Shandong, Hubei, Jilin (e Changchun,
# 1957-1958), Sichuan, Guangdong, Guangzhou, Dalian, Jiangsu, Henan, Shanghai (o link da lista de campeões é o do Shanghai
# Shenhua; a RSSSF conta os títulos do "Shanghai" para o Shenhua), Beijing, Army/August 1st (Bayi) e Shenyang (de 1986 em
# diante, o Guangzhou City). O "Beijing Youth" é outro clube, separado do Beijing Guoan, em todas as temporadas (1960 a
# 1963, 1973, 1974 e 1977; decisão do Guilherme de 24/12/2026): a RSSSF (chinachamp) conta o "Beijing" com 5 títulos
# (1957, 1958, 1973, 1982, 1984) e o "Beijing Youth" com 1, à parte; o artigo en do Guoan dá 5 títulos, sem 1963 ("the
# youth team" ganhou 1963); as listas de campeões en e zh contam o "Beijing Youth"/"北京青年" à parte do "Beijing"/"北京";
# em 1960 os dois jogaram o mesmo campeonato. Só a lista de nomes do artigo en ("1961-1964: Beijing Youth") ligava os
# dois. O "Henan" (a seleção da província, 1973 a 1990) é o Henan FC (decisão do Guilherme de 24/12/2026): o artigo en
# do Henan FC, "originally known as Henan Provincial team and was founded in 1958 ... became professional on August 27,
# 1994", com os títulos do "semi-professional Henan Provincial team period"; a zh 河南足球俱乐部: "前身为河南省足球队"
# (o mesmo caso do Shanghai = Shanghai Shenhua). O "Locomotive" é o "Railways" de 1951 a 1954 e o "Beijing Railways" de 1962
# (RSSSF: "Locomotive were called Beijing Railways"); em 1962, o "Liaoning Workers" é o 1st Ministry Machine Building e o
# "Liaoning B" o Chemicals (RSSSF); o "Beijing Sports Institute" (a seleção, 1956 a 1965) e o "National Team" (1973), que
# não concorriam à colocação, separados.
# Conferido em 24/12/2026 (data/cache/ident-chn-1/): Shanghai = Shanghai Shenhua (a RSSSF conta "Shanghai Shenhua
# [includes Shanghai] 3"; o artigo en: "On 10 December 1993, the club was reorganized to become a completely professional
# football club"; a lista en de campeões dá 1961 e 1962 ao Shenhua). O Hebei (seleção da província) fica separado do
# Hebei FC: o artigo en e o zh dão a fundação do Hebei FC em 28/05/2010 ("河北中基，成立于2010年5月28日"), pela empresa
# Zhongji com a federação da província, e em 2011 os jogadores da federação saíram para um time à parte.
ANTIGAS: list[tuple[str, str]] = [
    (r"^(army|august (1st|first)( (army|999))?)$", "Bayi"),
    (r"^(august 1st youth)$", "Bayi Youth"),
    (r"^beijing$", "Beijing Guoan"),
    (r"^beijing guoan$", "Beijing Guoan"),
    (r"^liaoning( dongyao)?$", "Liaoning Whowin"),
    (r"^tianjin$", "Tianjin Jinmen Tiger"),
    (r"^shandong$", "Shandong Taishan"),
    (r"^hubei$", "Wuhan Optics Valley"),
    (r"^(jilin|changchun)$", "Yanbian Funde"),
    (r"^sichuan$", "Sichuan First City"),
    (r"^guangdong( hongyuan)?$", "Guangdong Hongyuan"),
    (r"^guangzhou( apollo)?$", "Guangzhou FC"),
    (r"^dalian( (hualu|pearl))?$", "Dalian Shide"),
    (r"^jiangsu$", "Jiangsu FC"),
    (r"^henan$", "Henan FC"),   # a seleção da província (decisão do Guilherme de 24/12/2026)
    (r"^shanghai( agfa)?$", "Shanghai Shenhua"),
    (r"^(locomotive( railways)?|railways|beijing railways)$", "Locomotive"),
    (r"^1st (ministry|min) (m bdg|machine building)$", "1st Ministry Machine Building"),   # "1st Min." (1956)
    (r"^beijing (sports i|sports inst|sports institute)$", "Beijing Sports Institute"),
    (r"^beijing sp inst b$", "Beijing Sports Institute B"),
    (r"^beijing sports t$", "Beijing Sports Teachers"),
    (r"^beijing sports t b$", "Beijing Sports Teachers B"),
    (r"^beijing sports t c$", "Beijing Sports Teachers C"),
    (r"^national team$", "China national team"),
    (r"^air force$", "Air Force de Beijing"),   # homônimos de clubes da Nova Zelândia e da Tailândia
    (r"^navy$", "Navy de Beijing"),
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
    if tp and int(tp[:4]) <= 1993:
        a = int(tp[:4])
        if k == "shenyang":
            return "Guangzhou City" if a >= 1986 else "Shenyang"
        if a == 1962 and k == "liaoning workers":
            return "1st Ministry Machine Building"
        if a == 1962 and k == "liaoning b":
            return "Chemicals"
        # D-250 (revisão de 26/12/2026, RC5-306): o "Shanghai A" (3º de 1960, o "Shanghai" do grupo de Guangzhou) é o
        # Shanghai Shenhua: a lista en de campeões dá "[[Shanghai Greenland Shenhua|Shanghai]]" em 1960, e a Wikipédia zh
        # 上海足球队 o chama de "上海一队或上海队"; o "Shanghai Sports Institute" de 1956 e 1957 fica à parte
        if a == 1960 and k == "shanghai a":
            return "Shanghai Shenhua"
        for rx, c in ANTIGAS:
            if re.search(rx, k):
                return c
        exibe = {chave(n): n for n in NOMES_ANTIGOS}
        return exibe.get(k) or clube_moderno(k, tp)
    return clube_moderno(k, tp)


def clube_moderno(k: str, tp: str | None) -> str | None:
    if k == "guangzhou xiangxue" and tp == "2008":   # RSSSF, china08, rodada 30: é o Shenzhen Xiangxue
        return "Shenzhen FC"
    for rx, c in REGRAS:
        if re.search(rx, k):
            return c
    return None
