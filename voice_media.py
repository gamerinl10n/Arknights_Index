"""Exact voice-clip mappings from an operator-supplied, authorized collection."""

import json
from pathlib import Path
import re
from urllib.parse import quote


# Source roster: PseudoMon/tlvr@0c6baa53a232366dc298a8c3f657dbb34812c7d6.
# Character IDs were joined to published operator pages; outfit IDs are excluded.
_ARCHIVE_CHARACTERS = frozenset(
    """
    char_002_amiya char_003_kalts char_009_12fce char_010_chen char_017_huang
    char_1001_amiya2 char_101_sora char_1011_lava2 char_1012_skadi2 char_1013_chen2
    char_1014_nearl2 char_1016_agoat2 char_1019_siege2 char_102_texas char_1020_reed2
    char_1021_kroos2 char_1023_ghost2 char_1024_hbisc2 char_1026_gvial2
    char_1027_greyy2 char_1028_texas2 char_1029_yato2 char_103_angel char_1030_noirc2
    char_1031_slent2 char_1032_excu2 char_1033_swire2 char_1034_jesca2 char_1035_wisdel
    char_1036_fang2 char_1037_amiya3 char_1038_whitw2 char_1039_thorn2 char_1040_blaze2
    char_1041_angel2 char_1042_phatm2 char_106_franka char_107_liskam char_108_silent
    char_109_fmout char_110_deepcl char_112_siege char_113_cqbw char_115_headbr
    char_117_myrrh char_118_yuki char_120_hibisc char_121_lava char_122_beagle
    char_123_fang char_124_kroos char_126_shotst char_127_estell char_128_plosis
    char_129_bluep char_130_doberm char_131_flameb char_133_mm char_134_ifrit
    char_135_halo char_136_hsguma char_137_brownb char_140_whitew char_141_nights
    char_143_ghost char_144_red char_145_prove char_147_shining char_148_nearl
    char_149_scave char_150_snakek char_1502_crosly char_151_myrtle char_154_morgan
    char_155_tiger char_157_dagda char_158_milu char_159_peacok char_163_hpsts
    char_164_nightm char_166_skfire char_171_bldsk char_172_svrash char_173_slchan
    char_174_slbell char_179_cgbird char_180_amgoat char_181_flower char_183_skgoat
    char_185_frncat char_187_ccheal char_188_helage char_190_clour char_192_falco
    char_193_frostl char_194_leto char_195_glassb char_196_sunbr char_197_poca
    char_198_blackd char_199_yak char_201_moeshd char_2012_typhon char_2013_cerber
    char_2014_nian char_2015_dusk char_202_demkni char_2023_ling char_2024_chyue
    char_2025_shu char_2026_yu char_204_platnm char_206_gnosis char_208_melan
    char_209_ardign char_210_stward char_211_adnach char_212_ansel char_213_mostma
    char_214_kafka char_215_mantic char_218_cuttle char_219_meteo char_220_grani
    char_222_bpipe char_225_haak char_226_hmau char_230_savage char_235_jesica
    char_236_rope char_237_gravel char_240_wyvern char_241_panda char_242_otter
    char_243_waaifu char_245_cello char_248_mgllan char_249_mlyss char_250_phatom
    char_252_bibeak char_253_greyy char_254_vodfox char_258_podego char_260_durnar
    char_261_sddrag char_263_skadi char_264_f12yin char_265_sophia char_271_spikes
    char_272_strong char_274_astesi char_275_breeze char_277_sqrrel char_278_orchid
    char_279_excu char_281_popka char_282_catap char_283_midn char_284_spot
    char_285_medic2 char_286_cast3 char_289_gyuki char_290_vigna char_291_aglina
    char_293_thorns char_294_ayer char_297_hamoni char_298_susuro char_300_phenxi
    char_301_cutter char_302_glaze char_304_zebra char_306_leizi char_308_swire
    char_311_mudrok char_322_lmlee char_325_bison char_326_glacus char_328_cammou
    char_332_archet char_333_sidero char_336_folivo char_337_utage char_338_iris
    char_340_shwaz char_341_sntlla char_343_tknogi char_344_beewax char_345_folnic
    char_346_aosta char_347_jaksel char_348_ceylon char_349_chiave char_350_surtr
    char_355_ethan char_356_broca char_358_lisa char_362_saga char_363_toddi
    char_365_aprl char_366_acdrop char_367_swllow char_369_bena char_373_lionhd
    char_376_therex char_377_gdglow char_378_asbest char_379_sesa char_381_bubble
    char_383_snsant char_385_finlpp char_388_mint char_391_rosmon char_400_weedy
    char_4000_jnight char_4004_pudd char_4006_melnte char_4009_irene char_401_elysm
    char_4010_etlchi char_4011_lessng char_4013_kjera char_4014_lunacu char_4015_spuria
    char_4016_kazema char_4017_puzzle char_4019_ncdeer char_402_tuye char_4023_rfalcn
    char_4025_aprot2 char_4026_vulpis char_4027_heyak char_4032_provs char_4036_forcer
    char_4039_horn char_4040_rockr char_4041_chnut char_4042_lumen char_4043_erato
    char_4045_heidi char_4046_ebnhlz char_4047_pianst char_4048_doroth char_405_absin
    char_4052_surfer char_4054_malist char_4055_bgsnow char_4058_pepe char_4062_totter
    char_4063_quartz char_4064_mlynar char_4065_judge char_4066_highmo char_4067_lolxh
    char_4071_peper char_4072_ironmn char_4077_palico char_4078_bdhkgt char_4079_haini
    char_4080_lin char_4081_warmy char_4082_qiubai char_4083_chimes char_4087_ines
    char_4088_hodrer char_4091_ulika char_4093_frston char_4098_vvana char_4100_caper
    char_4102_threye char_4104_coldst char_4105_almond char_4106_bryota
    char_4107_vrdant char_4109_baslin char_411_tomimi char_4110_delphn char_4114_harold
    char_4116_blkkgt char_4117_ray char_4119_wanqin char_4121_zuole char_4122_grabds
    char_4123_ela char_4124_iana char_4125_rdoc char_4126_fuze char_4130_luton
    char_4131_odda char_4132_ascln char_4133_logos char_4134_cetsyr char_4136_phonor
    char_4137_udflow char_4138_narant char_4139_papyrs char_4140_lasher
    char_4141_marcil char_4142_laios char_4143_sensi char_4144_chilc char_4145_ulpia
    char_4146_nymph char_4147_mitm char_4148_philae char_415_flint char_4151_tinman
    char_4155_talr char_416_zumama char_4162_cathy char_4163_rosesa char_4164_tecno
    char_4165_ctrail char_4171_wulfen char_4172_xingzh char_4173_nowell
    char_4177_brigid char_4178_alanna char_4179_monstr char_4187_graceb
    char_4188_confes char_4191_tippi char_4193_lemuen char_4194_rmixer char_4198_christ
    char_420_flamtl char_421_crow char_422_aurora char_423_blemsh char_426_billro
    char_427_vigil char_430_fartth char_431_ashlok char_433_windft char_436_whispr
    char_437_mizuki char_440_pinecn char_445_wscoot char_446_aroma char_449_glider
    char_450_necras char_451_robin char_452_bstalk char_455_nothin char_456_ash
    char_457_blitz char_458_rfrost char_459_tachak char_464_cement char_466_qanik
    char_469_indigo char_472_pasngr char_473_mberry char_474_glady char_475_akafyu
    char_476_blkngt char_478_kirara char_479_sleach char_484_robrta char_485_pallas
    char_486_takila char_487_bobb char_488_buildr char_489_serum char_491_humus
    char_492_quercu char_493_firwhl char_494_vendla char_496_wildmn char_497_ctable
    char_498_inside char_499_kaitou char_500_noirc char_501_durin char_502_nblade
    char_503_rang char_508_aguard char_509_acast char_510_amedic char_511_asnipe
    char_513_apionr
    """.split()
)


def archive_url(character):
    if character in _ARCHIVE_CHARACTERS:
        slug = character.split("_", 2)[2]
        return f"https://pseudomon.github.io/tlvr/operators/{slug}"
    return None


# Source for the voice-page titles: https://prts.wiki/w/Category:干员语音
_PRTS_TITLES = {
    "char_002_amiya": "阿米娅",
    "char_003_kalts": "凯尔希",
    "char_009_12fce": "12F",
    "char_010_chen": "陈",
    "char_017_huang": "煌",
    "char_1001_amiya2": "阿米娅(近卫)",
    "char_1013_chen2": "假日威龙陈",
    "char_1016_agoat2": "纯烬艾雅法拉",
    "char_101_sora": "空",
    "char_1021_kroos2": "寒芒克洛丝",
    "char_1023_ghost2": "归溟幽灵鲨",
    "char_1026_gvial2": "百炼嘉维尔",
    "char_1027_greyy2": "承曦格雷伊",
    "char_1028_texas2": "缄默德克萨斯",
    "char_102_texas": "德克萨斯",
    "char_1030_noirc2": "火龙S黑角",
    "char_1031_slent2": "淬羽赫默",
    "char_1034_jesca2": "涤火杰西卡",
    "char_1036_fang2": "历阵锐枪芬",
    "char_1037_amiya3": "阿米娅(医疗)",
    "char_1038_whitw2": "荒芜拉普兰德",
    "char_103_angel": "能天使",
    "char_1042_phatm2": "酒神",
    "char_1049_catap2": "雷狼龙S空爆",
    "char_1050_chen3": "赤刃明霄陈",
    "char_1052_kalts2": "凯尔希·思衡托",
    "char_106_franka": "芙兰卡",
    "char_107_liskam": "雷蛇",
    "char_108_silent": "赫默",
    "char_118_yuki": "白雪",
    "char_120_hibisc": "芙蓉",
    "char_123_fang": "芬",
    "char_124_kroos": "克洛丝",
    "char_127_estell": "艾丝黛尔",
    "char_128_plosis": "白面鸮",
    "char_129_bluep": "蓝毒",
    "char_130_doberm": "杜宾",
    "char_140_whitew": "拉普兰德",
    "char_144_red": "红",
    "char_157_dagda": "达格达",
    "char_159_peacok": "断罪者",
    "char_163_hpsts": "火神",
    "char_171_bldsk": "华法琳",
    "char_172_svrash": "银灰",
    "char_174_slbell": "初雪",
    "char_180_amgoat": "艾雅法拉",
    "char_181_flower": "调香师",
    "char_183_skgoat": "地灵",
    "char_187_ccheal": "嘉维尔",
    "char_188_helage": "赫拉格",
    "char_190_clour": "红云",
    "char_196_sunbr": "古米",
    "char_199_yak": "角峰",
    "char_2013_cerber": "刻俄柏",
    "char_201_moeshd": "可颂",
    "char_204_platnm": "白金",
    "char_209_ardign": "卡缇",
    "char_211_adnach": "安德切尔",
    "char_212_ansel": "安赛尔",
    "char_214_kafka": "卡夫卡",
    "char_218_cuttle": "安哲拉",
    "char_220_grani": "格拉尼",
    "char_222_bpipe": "风笛",
    "char_225_haak": "阿",
    "char_226_hmau": "吽",
    "char_230_savage": "暴行",
    "char_235_jesica": "杰西卡",
    "char_236_rope": "暗索",
    "char_237_gravel": "砾",
    "char_243_waaifu": "槐琥",
    "char_250_phatom": "傀影",
    "char_252_bibeak": "柏喙",
    "char_253_greyy": "格雷伊",
    "char_258_podego": "波登可",
    "char_260_durnar": "坚雷",
    "char_265_sophia": "鞭刃",
    "char_271_spikes": "芳汀",
    "char_272_strong": "孑",
    "char_277_sqrrel": "阿消",
    "char_282_catap": "空爆",
    "char_284_spot": "斑点",
    "char_285_medic2": "Lancet-2",
    "char_286_cast3": "Castle-3",
    "char_289_gyuki": "缠丸",
    "char_290_vigna": "红豆",
    "char_291_aglina": "安洁莉娜",
    "char_293_thorns": "棘刺",
    "char_294_ayer": "断崖",
    "char_297_hamoni": "和弦",
    "char_300_phenxi": "菲亚梅塔",
    "char_301_cutter": "刻刀",
    "char_302_glaze": "安比尔",
    "char_304_zebra": "暴雨",
    "char_306_leizi": "惊蛰",
    "char_322_lmlee": "老鲤",
    "char_325_bison": "拜松",
    "char_326_glacus": "格劳克斯",
    "char_328_cammou": "卡达",
    "char_332_archet": "空弦",
    "char_338_iris": "爱丽丝",
    "char_340_shwaz": "黑",
    "char_341_sntlla": "寒檀",
    "char_346_aosta": "奥斯塔",
    "char_347_jaksel": "杰克",
    "char_349_chiave": "贾维",
    "char_356_broca": "布洛卡",
    "char_362_saga": "嵯峨",
    "char_367_swllow": "灰喉",
    "char_369_bena": "贝娜",
    "char_373_lionhd": "莱恩哈特",
    "char_377_gdglow": "澄闪",
    "char_388_mint": "薄绿",
    "char_393_toledo": "德·托莱多",
    "char_394_hadiya": "哈蒂娅",
    "char_4004_pudd": "布丁",
    "char_4009_irene": "艾丽妮",
    "char_4015_spuria": "空构",
    "char_4016_kazema": "风丸",
    "char_4019_ncdeer": "九色鹿",
    "char_401_elysm": "极境",
    "char_4023_rfalcn": "红隼",
    "char_4027_heyak": "霍尔海雅",
    "char_4031_liesel": "复奏",
    "char_4032_provs": "但书",
    "char_4036_forcer": "见行者",
    "char_4037_demetr": "贝洛内",
    "char_4039_horn": "号角",
    "char_4041_chnut": "褐果",
    "char_4043_erato": "埃拉托",
    "char_4045_heidi": "海蒂",
    "char_4046_ebnhlz": "黑键",
    "char_4047_pianst": "车尔尼",
    "char_4048_doroth": "多萝西",
    "char_4055_bgsnow": "鸿雪",
    "char_405_absin": "苦艾",
    "char_4065_judge": "斥罪",
    "char_4066_highmo": "海沫",
    "char_4072_ironmn": "白铁",
    "char_4078_bdhkgt": "截云",
    "char_4079_haini": "海霓",
    "char_4082_qiubai": "仇白",
    "char_4083_chimes": "铎铃",
    "char_4088_hodrer": "赫德雷",
    "char_4093_frston": "Friston-3",
    "char_4104_coldst": "冰酿",
    "char_4106_bryota": "苍苔",
    "char_4110_delphn": "戴菲恩",
    "char_4114_harold": "哈洛德",
    "char_4116_blkkgt": "锏",
    "char_4117_ray": "莱伊",
    "char_4123_ela": "艾拉",
    "char_4126_fuze": "导火索",
    "char_4131_odda": "奥达",
    "char_4132_ascln": "阿斯卡纶",
    "char_4140_lasher": "衡沙",
    "char_4142_laios": "莱欧斯",
    "char_4147_mitm": "渡桥",
    "char_4148_philae": "菲莱",
    "char_4155_talr": "裁度",
    "char_4162_cathy": "凯瑟琳",
    "char_4163_rosesa": "瑰盐",
    "char_4166_varkis": "摆渡人",
    "char_4169_caledo": "镜匠",
    "char_4178_alanna": "阿兰娜",
    "char_4182_oblvns": "丰川祥子",
    "char_4186_tmoris": "八幡海铃",
    "char_4188_confes": "CONFESS-47",
    "char_4191_tippi": "蒂比",
    "char_4193_lemuen": "蕾缪安",
    "char_4195_radian": "电弧",
    "char_4203_kichi": "吉星",
    "char_4208_wintim": "冬时",
    "char_4217_makoto": "结城理",
    "char_4218_aigis": "埃癸斯",
    "char_4220_kormr": "虎狼丸",
    "char_4221_ju": "矩",
    "char_4222_taraxa": "风絮",
    "char_4223_botany": "伯塔尼",
    "char_4227_gallus": "GALLUS²",
    "char_4228_closur": "可露希尔",
    "char_422_aurora": "极光",
    "char_4230_mcnist": "机械师",
    "char_4231_clemnt": "克莱门莎",
    "char_4237_jcinta": "嘉辛塔",
    "char_4241_renatu": "初旬",
    "char_4244_tocka": "冻河",
    "char_4245_alga": "奥尔佳",
    "char_4246_dminon": "国度",
    "char_426_billro": "卡涅利安",
    "char_427_vigil": "伺夜",
    "char_431_ashlok": "灰毫",
    "char_445_wscoot": "骋风",
    "char_446_aroma": "阿罗玛",
    "char_452_bstalk": "豆苗",
    "char_456_ash": "灰烬",
    "char_474_glady": "歌蕾蒂娅",
    "char_475_akafyu": "赤冬",
    "char_487_bobb": "波卜",
    "char_493_firwhl": "火哨",
    "char_494_vendla": "刺玫",
    "char_500_noirc": "黑角",
    "char_501_durin": "杜林",
}


def prts_url(character):
    title = _PRTS_TITLES.get(character)
    if title is not None:
        return f"https://prts.wiki/w/{quote(title)}/%E8%AF%AD%E9%9F%B3%E8%AE%B0%E5%BD%95"
    return None


class VoiceMedia:
    def __init__(self, root, *, stream_origin=None, stream_manifest=None):
        self.revision = None
        self.stream_origin = None
        self.characters = {}
        self.registered = {}
        self.files = {}
        if stream_origin is not None or stream_manifest is not None:
            if root is not None:
                raise ValueError("Choose local voice files or an external voice stream")
            if not stream_origin or not re.fullmatch(
                r"https://(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?[.])+[a-z]{2,63}",
                stream_origin,
            ):
                raise ValueError("Voice stream origin must be an HTTPS hostname")
            if not stream_manifest:
                raise ValueError("Voice stream manifest is required")
            self.stream_origin = stream_origin
            manifest = json.loads(stream_manifest)
        elif root is not None:
            root = Path(root).resolve()
            manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        else:
            return
        revision = manifest["revision"]
        if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
            raise ValueError("Invalid voice media revision")
        self.revision = revision

        for character, lines in manifest["characters"].items():
            if not re.fullmatch(r"char_[a-z0-9_]+", character):
                raise ValueError("Invalid voice media character ID")
            for line, recordings in lines.items():
                if not line.strip():
                    raise ValueError("Empty voice media line ID")
                for recording, filename in recordings.items():
                    if not re.fullmatch(r"[A-Z][A-Z0-9_]{0,31}", recording):
                        raise ValueError("Invalid voice media recording code")
                    pattern = r"[A-Za-z0-9_-]+[.](mp3|ogg|wav|m4a)"
                    if self.stream_origin:
                        pattern = r"(?:[A-Za-z0-9_-]+/)*" + pattern
                    if not isinstance(filename, str) or not re.fullmatch(
                        pattern, filename
                    ):
                        raise ValueError("Invalid voice media filename")
                    self.registered[(character, line, recording)] = filename
                    if not self.stream_origin:
                        path = (root / filename).resolve()
                        if path.parent != root:
                            raise ValueError("Voice media file escapes its directory")
                        if not path.is_file():
                            continue
                        self.files[filename] = path
                    self.characters.setdefault(character, {}).setdefault(line, {})[
                        recording
                    ] = filename

    def for_character(self, character, revision):
        if revision == self.revision:
            return self.characters.get(character, {})
        return {}
