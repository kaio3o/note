# -*- coding: utf-8 -*-
"""批次 200-6b: 50 個單字 (west .. desk) 高品質 TOEIC 資料"""

BATCH_6B = {
    "west": {
        "phonetic": "/west/",
        "pos": "noun",
        "meaning": ["西方", "西部", "西部的(形容詞)"],
        "topics": ["交通差旅", "房地產"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "The corporate regional conference will take place at the west wing of the grand hotel.",
            "zh": "企業區域大會將在該豪華飯店的西翼展廳舉行。"
        },
        "mnemonic": "west wing (西翼/西廂展館) 為會展飯店指引中常考方位詞彙。",
        "collocations": ["west wing", "west coast"]
    },
    "friendly": {
        "phonetic": "/ˈfrendli/",
        "pos": "adjective",
        "meaning": ["友善的", "親切的", "便於使用的"],
        "topics": ["客戶服務", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "Software engineers revamped the portal to make it more user-friendly for mobile app subscribers.",
            "zh": "軟體工程師翻新了入門入口網站，使其對行動應用訂戶而言更加易於使用 (user-friendly)。"
        },
        "mnemonic": "friend (朋友) + -ly (形容詞後綴，注意此處為形容詞！) -> 友善的、使用者友善的。",
        "collocations": ["user-friendly", "environmentally friendly"],
        "roots": ["friend- 朋友", "-ly 形容詞後綴"]
    },
    "resident": {
        "phonetic": "/ˈrezɪdənt/",
        "pos": "noun",
        "meaning": ["居民", "住戶"],
        "topics": ["房地產", "公關活動"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Local city residents were invited to attend a community briefing regarding the commercial railway expansion.",
            "zh": "當地居民受邀參加一場關於商用鐵路擴建的社區簡報說明會。"
        },
        "mnemonic": "re- (回/留) + sid/sed (坐/居住) + -ent -> 留在某地定居之人 -> 居民。",
        "collocations": ["local resident", "apartment resident"],
        "roots": ["re- 再次", "sid/sed- 坐", "-ent 人"]
    },
    "provision": {
        "phonetic": "/prəˈvɪʒn/",
        "pos": "noun",
        "meaning": ["條款", "規定", "供應", "準備"],
        "topics": ["合約法律", "公司政策"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Article 4 contains an express provision stating that either party may terminate the contract with prior notice.",
            "zh": "第四條包含一項明文條款，載明任何一方均可經由事先通知而終止合約。"
        },
        "mnemonic": "pro- (提前) + vis (看) + -ion -> 提前看見做出的規劃或法律防範條款 -> 條款、供應。",
        "collocations": ["contract provision", "make provision for"],
        "roots": ["pro- 向前/預先", "vis- 看", "-ion 名詞後綴"]
    },
    "concentrate": {
        "phonetic": "/ˈkɑːnsntreɪt/",
        "pos": "verb",
        "meaning": ["專注於", "集中", "濃縮物(名詞)"],
        "topics": ["公司營運", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "During this fiscal restructuring, the company decided to concentrate exclusively on core enterprise software.",
            "zh": "在此次財務重組期間，該公司決定全心專注於核心企業軟體業務。"
        },
        "mnemonic": "con- (共同) + centr (中心) + -ate -> 全部聚集到中心 -> 專注於、集中 (concentrate on)。",
        "collocations": ["concentrate on", "concentrate efforts"],
        "roots": ["con- 共同", "centr- 中心", "-ate 動詞後綴"]
    },
    "plenty": {
        "phonetic": "/ˈplenti/",
        "pos": "pronoun",
        "meaning": ["大量", "充裕", "足夠"],
        "topics": ["一般商務", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The corporate event organizer confirmed there will be plenty of seating available in the auditorium.",
            "zh": "活動籌劃人員確認大禮堂內將有充足的座位可供使用。"
        },
        "mnemonic": "plen- (充滿) + -ty -> 充沛、大量 (plenty of)。",
        "collocations": ["plenty of", "in plenty"],
        "roots": ["plen- 充滿", "-ty 名詞後綴"]
    },
    "export": {
        "phonetic": "/ˈekspɔːrt/",
        "pos": "noun",
        "meaning": ["出口", "輸出品", "出口(動詞/ɪkˈspɔːrt/)"],
        "topics": ["運輸物流", "一般商務"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The semiconductor firm experienced a thirty percent surge in annual export sales to European partners.",
            "zh": "這家半導體公司對歐洲合作夥伴的年度出口銷售額激增了百分之三十。"
        },
        "mnemonic": "ex- (出) + port (港口) -> 出港運送到海外 -> 出口 (反義詞 import)。",
        "collocations": ["export license", "export market"],
        "roots": ["ex- 出", "port- 港口/攜帶"]
    },
    "entirely": {
        "phonetic": "/ɪnˈtaɪərli/",
        "pos": "adverb",
        "meaning": ["完全地", "全體地"],
        "topics": ["公司政策", "商務會議"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The keynote address will be conducted entirely in English with simultaneous translations available.",
            "zh": "專題演講將全程以英語進行，現場並提供同步口譯服務。"
        },
        "mnemonic": "entire (完整的) + -ly (副詞後綴) -> 全部地、完全地。",
        "collocations": ["entirely new", "depend entirely on"]
    },
    "strongly": {
        "phonetic": "/ˈstrɔːŋli/",
        "pos": "adverb",
        "meaning": ["強烈地", "堅決地"],
        "topics": ["商務會議", "合約法律"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Senior management strongly recommends completing the mandatory cybersecurity module before Monday.",
            "zh": "高階管理層強烈建議在週一前完成這項強制性資安培訓模組。"
        },
        "mnemonic": "strong (強壯/強烈) + -ly (副詞後綴) -> 強烈建議 (strongly recommend)。",
        "collocations": ["strongly recommend", "strongly believe"]
    },
    "bridge": {
        "phonetic": "/brɪdʒ/",
        "pos": "noun",
        "meaning": ["橋樑", "橋牌", "彌合/縮小差距(動詞)"],
        "topics": ["公司營運", "房地產"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The mentorship program was established to help junior analysts bridge the gap between theory and practice.",
            "zh": "導師計畫的設立旨在幫助初階分析師縮小理論與實務之間的差距 (bridge the gap)。",
        },
        "mnemonic": "多益常考比喻動詞：bridge the gap (彌合分歧、縮小差距)。",
        "collocations": ["bridge the gap", "suspension bridge"]
    },
    "consist": {
        "phonetic": "/kənˈsɪst/",
        "pos": "verb",
        "meaning": ["由...組成", "在於"],
        "topics": ["公司營運", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The audit committee will consist of three independent external accountants and two board representatives.",
            "zh": "審計委員會將由三位獨立外部會計師及兩位董事會代表所組成。"
        },
        "mnemonic": "con- (共同) + sist (站立) -> 站在一起構成群體 -> 由...組成 (consist of)。",
        "collocations": ["consist of", "consist in"],
        "roots": ["con- 共同", "sist- 站立"]
    },
    "graduate": {
        "phonetic": "/ˈɡrædʒuət/",
        "pos": "noun",
        "meaning": ["大學畢業生", "畢業(動詞/ˈɡrædʒueɪt/)"],
        "topics": ["人資招聘", "員工培訓"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Our management trainee program actively recruits outstanding university graduates across engineering and finance.",
            "zh": "我們的儲備幹部培育計畫積極招募工程與財務領域的優秀大學畢業生。"
        },
        "mnemonic": "grad- (步/階梯) + -uate -> 邁上新台階 -> 大學畢業生。",
        "collocations": ["recent graduate", "graduate program"],
        "roots": ["grad/gress- 步/走", "-ate 動詞/名詞後綴"]
    },
    "brand": {
        "phonetic": "/brænd/",
        "pos": "noun",
        "meaning": ["品牌", "商標"],
        "topics": ["行銷宣傳", "零售購物"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The rebranding initiative helped elevate the corporate brand image among younger tech consumers.",
            "zh": "品牌重塑計畫有助於在年輕科技消費客群中提升企業品牌形象。"
        },
        "mnemonic": "古英語 brand (燃燒印記) -> 在牛羊上打上烙印以標識所有權 -> 商業品牌。",
        "collocations": ["brand awareness", "brand loyalty"]
    },
    "moral": {
        "phonetic": "/ˈmɔːrəl/",
        "pos": "adjective",
        "meaning": ["道德的", "倫理的", "寓意(名詞)"],
        "topics": ["公司政策", "合約法律"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Corporations bear a moral and social obligation to conduct sustainable and ethical business practices.",
            "zh": "企業承擔著從事永續且符合商業道德規範之道德與社會義務。"
        },
        "mnemonic": "mor- (風俗/習俗) + -al -> 合乎風俗良規的 -> 道德的 (注意別與 morale 員工士氣搞混)。",
        "collocations": ["moral obligation", "moral responsibility"],
        "roots": ["mor- 風俗/道德", "-al 形容詞後綴"]
    },
    "insist": {
        "phonetic": "/ɪnˈsɪst/",
        "pos": "verb",
        "meaning": ["堅持", "硬要"],
        "topics": ["商務會議", "合約法律"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The purchasing director will insist on a penalty clause if delivery deadlines are repeatedly missed.",
            "zh": "如果交貨期限一再延誤，採購主管將堅持在合約中列入違約罰則條款。"
        },
        "mnemonic": "in- (進入/在上) + sist (站立) -> 堅決站立不退縮 -> 堅持 (insist on)。",
        "collocations": ["insist on", "insist that"],
        "roots": ["in- 進入/在上", "sist- 站立"]
    },
    "combination": {
        "phonetic": "/ˌkɑːmbɪˈneɪʃn/",
        "pos": "noun",
        "meaning": ["結合", "組合", "密碼"],
        "topics": ["科技研發", "金融財務"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "A winning combination of competitive pricing and superior customer service boosted sales figures.",
            "zh": "具競爭力的定價與卓越的客戶服務完美結合，帶動了銷售業績的大幅增長。"
        },
        "mnemonic": "com- (共同) + bin (兩兩成對) + -ation -> 結合在一起 -> 組合、密碼 (safe combination)。",
        "collocations": ["in combination with", "winning combination"],
        "roots": ["com- 共同", "bin- 二/雙", "-ation 名詞後綴"]
    },
    "abuse": {
        "phonetic": "/əˈbjuːs/",
        "pos": "noun",
        "meaning": ["濫用", "虐待", "弊端"],
        "topics": ["公司政策", "合約法律"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The corporate whistleblower hotline was established to uncover any potential abuse of corporate funds.",
            "zh": "設立企業吹哨者檢舉專線旨在揭發任何潛在濫用公司資金的弊端。"
        },
        "mnemonic": "ab- (離開/偏離) + use (使用) -> 不正確使用 -> 濫用 (substance abuse, abuse of power)。",
        "collocations": ["abuse of power", "drug abuse"],
        "roots": ["ab- 偏離", "use- 使用"]
    },
    "ice": {
        "phonetic": "/aɪs/",
        "pos": "noun",
        "meaning": ["冰", "冰塊"],
        "topics": ["旅館住宿", "餐飲生活"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "Complimentary ice machines are located near the elevator on every residential floor of the hotel.",
            "zh": "每層客房走廊電梯旁均設有免費取用的製冰機。"
        },
        "mnemonic": "飯店住宿常考 ice machine (製冰機)。",
        "collocations": ["ice machine", "crushed ice"]
    },
    "principal": {
        "phonetic": "/ˈprɪnsəpl/",
        "pos": "adjective",
        "meaning": ["主要的", "首要的", "本金(名詞)", "校長(名詞)"],
        "topics": ["金融財務", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Fluctuations in foreign exchange rates represent the principal reason for reduced export earnings.",
            "zh": "外匯匯率的波動是出口收益下滑的首要主因。"
        },
        "mnemonic": "princ- (第一/首位) + -pal -> 最首要的；金融中代表借款「本金」。",
        "collocations": ["principal reason", "principal and interest"],
        "roots": ["prim/princ- 第一/首要", "-al 形容詞/名詞後綴"]
    },
    "master": {
        "phonetic": "/ˈmæstər/",
        "pos": "verb",
        "meaning": ["精通", "掌握", "碩士(名詞)", "大師(名詞)"],
        "topics": ["員工培訓", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "New customer service representatives must master the internal database software before answering calls.",
            "zh": "新進客服代表在接聽電話之前，必須熟練掌握公司內部的資料庫系統。"
        },
        "mnemonic": "名詞指大師或碩士 (master's degree)，動詞指精通掌握某技能。",
        "collocations": ["master a skill", "master plan"]
    },
    "definitely": {
        "phonetic": "/ˈdefɪnətli/",
        "pos": "adverb",
        "meaning": ["必定", "無疑地", "明確地"],
        "topics": ["商務會議", "日常商務"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "We will definitely incorporate your suggested interface design modifications into the next product sprint.",
            "zh": "我們必定會將您建議的介面設計修訂納入下一輪產品衝刺開發中。"
        },
        "mnemonic": "define (定義) -> definite (明確的) + -ly -> 毫無疑問地、明確地。",
        "collocations": ["definitely worth", "definitely agree"]
    },
    "session": {
        "phonetic": "/ˈseʃn/",
        "pos": "noun",
        "meaning": ["會議", "培訓課程", "開會期"],
        "topics": ["商務會議", "員工培訓"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The afternoon conference breakout session will cover best practices in international supply chain logistics.",
            "zh": "下午的研討會分組研討場次將涵蓋國際供應鏈物流的最佳實踐規範。"
        },
        "mnemonic": "sess (坐) + -ion -> 大家坐下來開會研習 -> 場次、培訓會議。",
        "collocations": ["training session", "info session"],
        "roots": ["sess- 坐", "-ion 名詞後綴"]
    },
    "grade": {
        "phonetic": "/ɡreɪd/",
        "pos": "noun",
        "meaning": ["等級", "職等", "品級", "分級(動詞)"],
        "topics": ["生產製造", "人資招聘"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The industrial plant uses only commercial-grade stainless steel to ensure equipment longevity and safety.",
            "zh": "該工廠僅採用商用等級的不銹鋼，以確保設備的使用壽命與安全。"
        },
        "mnemonic": "grad (步/階梯) -> 階段、等級；如 commercial-grade (商用品級)。",
        "collocations": ["commercial grade", "pay grade"],
        "roots": ["grad- 階梯/步"]
    },
    "nevertheless": {
        "phonetic": "/ˌnevərðəˈles/",
        "pos": "adverb",
        "meaning": ["然而", "儘管如此", "不過"],
        "topics": ["商務會議", "公司政策"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The initial cost was substantial; nevertheless, the software upgrade generated positive returns within months.",
            "zh": "初期導入成本相當可觀；然而，該軟體升級在數月內便創造了正向的投資回報。"
        },
        "mnemonic": "never (決不) + the (這) + less (更少) -> 儘管如此、然而 (轉折副詞)。",
        "collocations": ["nevertheless however", "nevertheless it remains"]
    },
    "previously": {
        "phonetic": "/ˈpriːviəsli/",
        "pos": "adverb",
        "meaning": ["先前", "以前"],
        "topics": ["辦公室", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The newly hired Chief Operating Officer previously worked as a regional director at a multinational bank.",
            "zh": "新任營運長先前曾在一跨國銀行擔任區域總監職務。"
        },
        "mnemonic": "pre- (前) + vi (路) + -ous + -ly -> 先前在路上的 -> 以前、先前。",
        "collocations": ["previously announced", "previously worked"],
        "roots": ["pre- 之前", "vi- 道路", "-ly 副詞後綴"]
    },
    "protection": {
        "phonetic": "/prəˈtekʃn/",
        "pos": "noun",
        "meaning": ["保護", "防護", "保險保障"],
        "topics": ["科技研發", "合約法律"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The enterprise cybersecurity suite delivers robust firewall protection against malicious ransomware infiltrations.",
            "zh": "該企業資安防護套件提供強固的防火牆保護，防禦惡意勒索軟體入侵。"
        },
        "mnemonic": "protect (保護) + -ion -> 遮蔽覆蓋起來避免危害 -> 防護、保護。",
        "collocations": ["consumer protection", "data protection"],
        "roots": ["pro- 向前", "tect- 覆蓋", "-ion 名詞後綴"]
    },
    "largely": {
        "phonetic": "/ˈlɑːrdʒli/",
        "pos": "adverb",
        "meaning": ["主要地", "大致上", "在很大程度上"],
        "topics": ["金融財務", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The expansion project's tremendous success is largely due to our dedicated local marketing team.",
            "zh": "該擴建專案的巨大成功很大程度上歸功於我們敬業的在地行銷團隊。"
        },
        "mnemonic": "large (大) + -ly -> 大部分地、很大程度上 (largely due to)。",
        "collocations": ["largely due to", "largely responsible"]
    },
    "wed": {
        "phonetic": "/wed/",
        "pos": "verb",
        "meaning": ["結婚", "結合", "娶/嫁"],
        "topics": ["公關活動", "餐飲生活"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The resort hotel ballrooms are frequently reserved for couples choosing to wed in a seaside venue.",
            "zh": "該度假飯店宴會廳經常被選擇在海濱場地舉行婚禮的新人所預約。"
        },
        "mnemonic": "wedding (婚禮) 的動詞原型，引申為將兩者緊密結合。",
        "collocations": ["plan to wed", "wed tradition with innovation"]
    },
    "rent": {
        "phonetic": "/rent/",
        "pos": "noun",
        "meaning": ["租金", "租賃", "出租(動詞)"],
        "topics": ["房地產", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Monthly office rent includes all utilities, cleaning maintenance, and high-speed fiber internet services.",
            "zh": "每月辦公室租金包含所有水電公用事業費、清潔維護及高速光纖網路服務。"
        },
        "mnemonic": "多益租屋、租車必考核心單字 (rent a car, monthly rent)。",
        "collocations": ["monthly rent", "rent an apartment"]
    },
    "shot": {
        "phonetic": "/ʃɑːt/",
        "pos": "noun",
        "meaning": ["鏡頭", "照片", "射擊", "嘗試"],
        "topics": ["行銷宣傳", "公關活動"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The creative photographer captured stunning exterior shots of the corporate corporate headquarters campus.",
            "zh": "這位創意攝影師為企業總部園區拍攝了令人驚豔的外觀鏡頭照片。"
        },
        "mnemonic": "shoot 的名詞，在廣告設計中指攝影鏡頭、宣傳畫面照。",
        "collocations": ["headshot", "give it a shot"]
    },
    "appearance": {
        "phonetic": "/əˈpɪrəns/",
        "pos": "noun",
        "meaning": ["外觀", "出席", "露面"],
        "topics": ["辦公室", "公關活動"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Company dress guidelines emphasize maintaining a neat, professional business appearance during client meetings.",
            "zh": "公司穿著準則強調在客戶會談時保持端莊、專業的商務外表儀容。"
        },
        "mnemonic": "appear (出現) + -ance -> 出現的面貌 -> 外觀、儀容。",
        "collocations": ["professional appearance", "make an appearance"],
        "roots": ["ad- 朝向", "par- 出現", "-ance 名詞後綴"]
    },
    "reasonable": {
        "phonetic": "/ˈriːznəbl/",
        "pos": "adjective",
        "meaning": ["合理的", "公道的", "通情達理的"],
        "topics": ["採購", "金融財務"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The caterer offers gourmet business lunches at remarkably reasonable prices for corporate clients.",
            "zh": "這家外燴承包商為企業客戶提供價格極其公道合理的美食商務午餐。"
        },
        "mnemonic": "reason (道理/理由) + -able (可...的) -> 講得通的、合情合理的 (reasonable price)。",
        "collocations": ["reasonable price", "reasonable doubt"],
        "roots": ["rat/reas- 思考/計算", "-able 形容詞後綴"]
    },
    "till": {
        "phonetic": "/tɪl/",
        "pos": "preposition",
        "meaning": ["直到", "收銀機名詞"],
        "topics": ["辦公室", "零售購物"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "The discount sale promotion has been extended till Friday evening to accommodate heavy holiday shopping traffic.",
            "zh": "折扣特惠活動已延長至週五晚間，以因應龐大的假期購物人潮。"
        },
        "mnemonic": "口語常用介係詞等同 until；在英系零售中亦指 cash till (收銀抽屜)。",
        "collocations": ["open till", "till midnight"]
    },
    "theme": {
        "phonetic": "/θiːm/",
        "pos": "noun",
        "meaning": ["主題", "題目"],
        "topics": ["商務會議", "行銷宣傳"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The central theme of this year's annual symposium is sustainable green technological development.",
            "zh": "今年年度研討會的核心主題是永續綠色科技發展。"
        },
        "mnemonic": "希臘語 thema (提議之物) -> 演講或會議定下的中心題目 -> 主題。",
        "collocations": ["theme park", "main theme"]
    },
    "judgment": {
        "phonetic": "/ˈdʒʌdʒmənt/",
        "pos": "noun",
        "meaning": ["判斷力", "審判", "判決"],
        "topics": ["合約法律", "公司政策"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Executive directors must exercise sound professional judgment when evaluating potential merger risks.",
            "zh": "執行董事在評估潛在併購風險時，必須運用健全的專業判斷力。"
        },
        "mnemonic": "judge (判斷/法官) + -ment -> 做出的判斷或法院判決。",
        "collocations": ["sound judgment", "exercise judgment"],
        "roots": ["jud/jur- 法律/審判", "-ment 名詞後綴"]
    },
    "odd": {
        "phonetic": "/ɑːd/",
        "pos": "adjective",
        "meaning": ["奇特的", "奇數的", "零散的"],
        "topics": ["辦公室", "生產製造"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Technicians noticed an odd vibration coming from the motor during routine manufacturing inspections.",
            "zh": "技術人員在例行製造檢驗過程中注意到馬達發出異常奇特的震動。"
        },
        "mnemonic": "odd number (奇數)；形容情況不尋常、奇怪 (odd sound/vibration)。",
        "collocations": ["odd number", "odd behavior"]
    },
    "approve": {
        "phonetic": "/əˈpruːv/",
        "pos": "verb",
        "meaning": ["核准", "批准", "贊成"],
        "topics": ["公司營運", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The finance committee is expected to formally approve the revised corporate travel budget this afternoon.",
            "zh": "財務委員會預計將於今天下午正式核准修訂後的企業差旅預算案。"
        },
        "mnemonic": "ap- (朝向) + prove (證明良好) -> 經審核認可 -> 核准批准。",
        "collocations": ["approve the budget", "approve a request"],
        "roots": ["ap- 朝向", "prob/prov- 證明/測試"]
    },
    "loan": {
        "phonetic": "/loʊn/",
        "pos": "noun",
        "meaning": ["貸款", "借款", "出借(動詞)"],
        "topics": ["金融財務", "合約法律"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The bank approved a low-interest commercial loan to help the small business expand operations.",
            "zh": "銀行核准了一筆低利商業貸款，以協助這家小型企業擴大營運規模。"
        },
        "mnemonic": "多益銀行金融核心單字（loan application, mortgage loan）。",
        "collocations": ["bank loan", "apply for a loan"]
    },
    "definition": {
        "phonetic": "/ˌdefɪˈnɪʃn/",
        "pos": "noun",
        "meaning": ["定義", "清晰度"],
        "topics": ["合約法律", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The contractual appendix provides a clear definition of all technical terms referenced in the agreement.",
            "zh": "合約附錄對協議中所引用的所有技術術語提供了清晰明確的定義。"
        },
        "mnemonic": "define (下定義) + -ition -> 界定邊界 -> 定義；high definition (高解析度 HD)。",
        "collocations": ["clear definition", "high definition"],
        "roots": ["de- 完全", "fin- 界線/結束", "-ition 名詞後綴"]
    },
    "elect": {
        "phonetic": "/ɪˈlekt/",
        "pos": "verb",
        "meaning": ["選舉", "推選", "當選的(形容詞)"],
        "topics": ["公司營運", "商務會議"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Shareholders will convene next Thursday to elect three new members to the supervisory board.",
            "zh": "股東將於下週四召開會議，以推選三位新成員進入監事會。"
        },
        "mnemonic": "e- (出) + lect (挑選) -> 挑選出來 -> 選舉、推舉。",
        "collocations": ["elect a chairman", "newly elected"],
        "roots": ["e- 出", "lect- 挑選"]
    },
    "atmosphere": {
        "phonetic": "/ˈætməsfɪr/",
        "pos": "noun",
        "meaning": ["氣氛", "氛圍", "大氣層"],
        "topics": ["餐飲生活", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The newly opened downtown bistro offers fine dining in a relaxed, friendly atmosphere.",
            "zh": "這家新開的市中心小餐館在輕鬆親切的氛圍中提供精緻餐飲。"
        },
        "mnemonic": "atmo (蒸汽/呼吸) + sphere (球體) -> 圍繞四周的氣息 -> 氣氛、氛圍。",
        "collocations": ["friendly atmosphere", "relaxing atmosphere"],
        "roots": ["atm- 氣體", "spher- 球"]
    },
    "farmer": {
        "phonetic": "/ˈfɑːrmər/",
        "pos": "noun",
        "meaning": ["農民", "農場主"],
        "topics": ["採購", "餐飲生活"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "The supermarket chain signs long-term supply agreements with certified regional dairy farmers.",
            "zh": "該連鎖超市與通過認證的地區乳品酪農簽訂長期供應協議。"
        },
        "mnemonic": "farm (農場) + -er (人) -> 經營農場者 -> 農夫。",
        "collocations": ["local farmer", "farmers market"]
    },
    "comparison": {
        "phonetic": "/kəmˈpærɪsn/",
        "pos": "noun",
        "meaning": ["比較", "對照"],
        "topics": ["行銷宣傳", "金融財務"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "A side-by-side cost comparison revealed that our cloud hosting solution is twenty percent cheaper.",
            "zh": "並列成本比較分析顯示，我們的雲端託管方案便宜了百分之二十。"
        },
        "mnemonic": "compare (比較) + -ison (名詞後綴) -> 比較對照 (in comparison with)。",
        "collocations": ["in comparison with", "comparison table"],
        "roots": ["com- 共同", "par- 平等/配對", "-ison 名詞後綴"]
    },
    "characteristic": {
        "phonetic": "/ˌkærəktəˈrɪstɪk/",
        "pos": "noun",
        "meaning": ["特徵", "特色", "特有的(形容詞)"],
        "topics": ["行銷宣傳", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Durability and energy efficiency are key characteristics distinguishing this industrial heating unit.",
            "zh": "耐用度與高能效是此款工業加熱設備與眾不同的核心特徵。"
        },
        "mnemonic": "character (特質) + -istic -> 表現出的具體特徵。",
        "collocations": ["key characteristic", "defining characteristic"],
        "roots": ["charact- 刻劃/印記", "-istic 形容詞/名詞後綴"]
    },
    "license": {
        "phonetic": "/ˈlaɪsns/",
        "pos": "noun",
        "meaning": ["執照", "許可證", "特許", "授權(動詞)"],
        "topics": ["合約法律", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Commercial software developers must renew their corporate multi-user license annually.",
            "zh": "商用軟體開發人員必須每年展延更新其企業多用戶軟體授權許可。"
        },
        "mnemonic": "拉丁語 licere (准許) -> 官方發給的許可證明 -> 執照、授權。",
        "collocations": ["software license", "driver's license"],
        "roots": ["lic- 允許"]
    },
    "rely": {
        "phonetic": "/rɪˈlaɪ/",
        "pos": "verb",
        "meaning": ["依賴", "依靠", "信賴"],
        "topics": ["公司營運", "客戶服務"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Our international sales logistics depend heavily on courier partners we can rely upon consistently.",
            "zh": "我們的跨國銷售物流高度依賴我們始終能夠信賴的快遞夥伴。"
        },
        "mnemonic": "re- (再) + lig/ly (綁定) -> 與某人緊密相連 -> 依賴信賴 (rely on / upon)。",
        "collocations": ["rely on", "heavily rely on"],
        "roots": ["re- 再次", "lig- 綁縛"]
    },
    "narrow": {
        "phonetic": "/ˈnæroʊ/",
        "pos": "verb",
        "meaning": ["縮小", "變窄", "狹窄的(形容詞)"],
        "topics": ["人資招聘", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The recruitment search committee narrowed down the candidate pool to three finalists yesterday.",
            "zh": "招聘甄選委員會昨日將求職候選人名單縮小至三位決選人選 (narrow down)。"
        },
        "mnemonic": "narrow down (縮小範圍) 是多益面試與商業決策極高頻片語。",
        "collocations": ["narrow down", "narrow margin"]
    },
    "succeed": {
        "phonetic": "/səkˈsiːd/",
        "pos": "verb",
        "meaning": ["成功", "繼任", "接替"],
        "topics": ["公司營運", "人資招聘"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The board announced that vice president Miller will succeed Mr. Davis as chief executive officer next month.",
            "zh": "董事會宣布米勒副總裁將於下個月繼任戴維斯先生出任執行長職務。"
        },
        "mnemonic": "sub/suc- (在後) + ceed (走) -> 走在後面接班 -> 繼任；引申為接續成功 (succeed as / in)。",
        "collocations": ["succeed in", "succeed as CEO"],
        "roots": ["suc- 在後", "ceed/cess- 走"]
    },
    "identity": {
        "phonetic": "/aɪˈdentəti/",
        "pos": "noun",
        "meaning": ["身分", "識別", "一致性"],
        "topics": ["公司政策", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "All employees must present valid government-issued photo identity cards to receive building access passkeys.",
            "zh": "所有員工必須出示由政府核發的有效照片身分證明文件，方可領取大樓門禁通行感應卡。"
        },
        "mnemonic": "ident (相同) + -ity -> 與本人生理特質完全一致的證明 -> 身分、身分證 (identity card)。",
        "collocations": ["brand identity", "identity theft"],
        "roots": ["ident- 相同", "-ity 名詞後綴"]
    },
    "desk": {
        "phonetic": "/desk/",
        "pos": "noun",
        "meaning": ["書桌", "辦公桌", "服務台"],
        "topics": ["辦公室", "客戶服務"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "Hotel guests may drop off room keys at the front desk upon completing their check-out procedures.",
            "zh": "飯店房客在完成退房手續時，可將房間鑰匙交回前台服務處 (front desk)。"
        },
        "mnemonic": "front desk (前台)、help desk (諮詢台/服務台) 是多益必備詞彙。",
        "collocations": ["front desk", "help desk"]
    }
}
