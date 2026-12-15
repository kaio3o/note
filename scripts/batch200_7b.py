# -*- coding: utf-8 -*-
"""批次 200-7b: 50 個單字 (native .. mission) 高品質 TOEIC 資料"""

BATCH_7B = {
    "native": {
        "phonetic": "/ˈneɪtɪv/",
        "pos": "adjective",
        "meaning": ["本國的", "母語的", "當地的", "本地人(名詞)"],
        "topics": ["人資招聘", "行銷宣傳"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The corporate translation agency requires all technical editors to be native English speakers.",
            "zh": "這家企業翻譯公司要求所有技術編輯人員均必須以英語為母語 (native English speaker)。"
        },
        "mnemonic": "nat- (出生) + -ive -> 本地出生的、母語的 (native speaker)。",
        "collocations": ["native speaker", "native language"],
        "roots": ["nat- 出生", "-ive 形容詞後綴"]
    },
    "fruit": {
        "phonetic": "/fruːt/",
        "pos": "noun",
        "meaning": ["水果", "成果", "收益"],
        "topics": ["公司營運", "餐飲生活"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "Years of relentless research and development finally bore fruit with a breakthrough patent.",
            "zh": "經過多年不懈的研發努力，這項突破性專利終於開花結果結出成果 (bear fruit)。"
        },
        "mnemonic": "bear fruit (結出豐碩成果) 是商務成果報導必考成語搭配。",
        "collocations": ["bear fruit", "fresh fruit"],
        "roots": ["fruct/fruit- 享受/結果實"]
    },
    "analyze": {
        "phonetic": "/ˈænəlaɪz/",
        "pos": "verb",
        "meaning": ["分析", "解析", "研析"],
        "topics": ["金融財務", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Business intelligence consultants analyze large volumes of consumer transaction metrics daily.",
            "zh": "商業智慧顧問每天分析大量消費者交易數據指標。"
        },
        "mnemonic": "ana- (向上/徹底) + lyze (解開/鬆開) -> 徹底拆解剖析 -> 分析。",
        "collocations": ["analyze data", "analyze trends"],
        "roots": ["ana- 徹底", "lys/lyz- 解開/分解"]
    },
    "witness": {
        "phonetic": "/ˈwɪtnəs/",
        "pos": "verb",
        "meaning": ["目睹", "見證", "證人(名詞)"],
        "topics": ["金融財務", "合約法律"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The renewable clean energy sector witnessed exponential investment growth over the past three fiscal years.",
            "zh": "再生綠能產業在過去三個財政年度見證了指數級的投資增長。"
        },
        "mnemonic": "wit (智慧/知曉) + -ness -> 親眼知曉情況的人或過程 -> 見證、證人。",
        "collocations": ["witness growth", "expert witness"]
    },
    "mail": {
        "phonetic": "/meɪl/",
        "pos": "noun",
        "meaning": ["郵件", "郵遞", "寄出(動詞)"],
        "topics": ["辦公室", "商務書信"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "Please mail the original signed contract documents directly to the corporate accounting office.",
            "zh": "請將簽署蓋章後的合約正本文件直接郵寄至企業會計辦公室。"
        },
        "mnemonic": "direct mail (直效郵件廣告) 或 certified mail (掛號郵件)。",
        "collocations": ["direct mail", "certified mail"]
    },
    "terrible": {
        "phonetic": "/ˈterəbl/",
        "pos": "adjective",
        "meaning": ["糟糕的", "嚴重的", "可怕的"],
        "topics": ["客戶服務", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "A terrible network connectivity outage prevented the support team from accessing remote tickets.",
            "zh": "一場嚴重的網路連線中斷事故使支援團隊無法存取遠端客服工單。"
        },
        "mnemonic": "terr- (恐懼/害怕) + -ible -> 令人感到可怕糟糕的 (terrible mistake)。",
        "collocations": ["terrible mistake", "terrible weather"],
        "roots": ["terr- 驚嚇/恐懼", "-ible 形容詞後綴"]
    },
    "researcher": {
        "phonetic": "/ˈriːsɜːrtʃər/",
        "pos": "noun",
        "meaning": ["研究員", "調查人員"],
        "topics": ["科技研發", "生產製造"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Pharmaceutical researchers conducted comprehensive clinical trials to evaluate drug efficacy.",
            "zh": "製藥研發人員進行了全面臨床試驗，以評估藥物療效。"
        },
        "mnemonic": "research (研究) + -er (人) -> 進行研發調查的專業人員 -> 研究員。",
        "collocations": ["lead researcher", "market researcher"],
        "roots": ["re- 再次", "search- 尋找", "-er 人"]
    },
    "ordinary": {
        "phonetic": "/ˈɔːrdneri/",
        "pos": "adjective",
        "meaning": ["普通的", "平常的", "常規的"],
        "topics": ["一般商務", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Under ordinary operating circumstances, spare part orders are fulfilled within forty-eight hours.",
            "zh": "在常規正常營運情況下，零組件訂單均在四十八小時內履約出貨完畢。"
        },
        "mnemonic": "ordin- (順序/秩序) + -ary -> 按常規順序運作的 -> 普通平常的 (ordinary circumstances)。",
        "collocations": ["ordinary circumstances", "ordinary people"],
        "roots": ["ordin- 秩序/常規", "-ary 形容詞後綴"]
    },
    "selection": {
        "phonetic": "/sɪˈlekʃn/",
        "pos": "noun",
        "meaning": ["挑選", "精選品", "品項選擇"],
        "topics": ["零售購物", "人資招聘"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Our downtown flagship store offers an extensive selection of imported artisanal office stationery.",
            "zh": "我們的市中心旗艦店提供琳瑯滿目且豐富多樣的進口精緻辦公文具品項 (wide selection)。"
        },
        "mnemonic": "select (挑選) + -ion -> 供挑選的品項集合 -> 廣泛選擇 (wide selection)。",
        "collocations": ["wide selection", "selection process"],
        "roots": ["se- 分開", "lect- 挑選", "-ion 名詞後綴"]
    },
    "anywhere": {
        "phonetic": "/ˈeniwer/",
        "pos": "adverb",
        "meaning": ["在任何地方", "無論何處"],
        "topics": ["交通差旅", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The mobile banking app allows corporate executives to authorize wire transfers from anywhere.",
            "zh": "這款行動網銀應用程式允許企業主管無論身在何處都能隨時授權電匯轉帳。"
        },
        "mnemonic": "any (任何) + where (地點) -> 任何地方。",
        "collocations": ["anywhere in the world", "work from anywhere"]
    },
    "mental": {
        "phonetic": "/ˈmentl/",
        "pos": "adjective",
        "meaning": ["心理的", "精神的", "智力的"],
        "topics": ["人資招聘", "公司政策"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The company introduced wellness days to support the mental health and emotional well-being of staff.",
            "zh": "公司推行身心健康假，以關懷支持同仁的心理健康 (mental health) 與情緒狀態。"
        },
        "mnemonic": "ment- (心智/心思) + -al -> 心理層面的、智力的 (mental health)。",
        "collocations": ["mental health", "mental wellbeing"],
        "roots": ["ment- 心智", "-al 形容詞後綴"]
    },
    "participant": {
        "phonetic": "/pɑːrˈtɪsɪpənt/",
        "pos": "noun",
        "meaning": ["參與者", "學員", "與會人員"],
        "topics": ["商務會議", "員工培訓"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Each conference participant will receive a binder containing seminar handouts and speaker bios.",
            "zh": "每位研討會與會者均將獲贈一本裝有研習講義與講者簡介的活頁資料夾。"
        },
        "mnemonic": "participate (參與) + -ant (人) -> 參加活動的人 -> 與會者、學員。",
        "collocations": ["conference participant", "active participant"],
        "roots": ["part- 部分", "cip- 拿取", "-ant 人"]
    },
    "vision": {
        "phonetic": "/ˈvɪʒn/",
        "pos": "noun",
        "meaning": ["願景", "視力", "眼光"],
        "topics": ["公司營運", "商務會議"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The founder articulated a compelling corporate vision for clean renewable urban transportation.",
            "zh": "創辦人闡述了企業對於乾淨永續城市綠色交通的宏大願景 (corporate vision)。"
        },
        "mnemonic": "vis- (看) + -ion -> 展望看見未來的藍圖 -> 願景、遠見。",
        "collocations": ["corporate vision", "vision statement"],
        "roots": ["vis- 看", "-ion 名詞後綴"]
    },
    "personality": {
        "phonetic": "/ˌpɜːrsəˈnæləti/",
        "pos": "noun",
        "meaning": ["個性", "人格特質", "名人"],
        "topics": ["人資招聘", "公關活動"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "During panel interviews, recruiters evaluate both core technical competence and candidate personality.",
            "zh": "在小組面試中，面試官會同時評估應徵者的核心技術能力與個人性格特質。"
        },
        "mnemonic": "person (人) + -ality -> 一個人所展現出的特徵 -> 個性、人格。",
        "collocations": ["personality traits", "strong personality"],
        "roots": ["person- 面具/人", "-ality 名詞後綴"]
    },
    "specifically": {
        "phonetic": "/spəˈsɪfɪkli/",
        "pos": "adverb",
        "meaning": ["特別地", "具體地", "明確地"],
        "topics": ["辦公室", "合約法律"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "This ergonomic workstation was designed specifically for software engineers requiring multiple monitors.",
            "zh": "這款人體工學工作站專門特別針對需要多螢幕的軟體工程師而設計。"
        },
        "mnemonic": "specific (具體的) + -ally -> 明確指定地、專門地 (specifically designed for)。",
        "collocations": ["specifically designed", "more specifically"],
        "roots": ["spec- 外觀/看", "fic/fac- 做", "-ally 副詞後綴"]
    },
    "fat": {
        "phonetic": "/fæt/",
        "pos": "noun",
        "meaning": ["脂肪", "油脂", "肥厚的(形容詞)"],
        "topics": ["餐飲生活", "零售購物"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "New nutritional labeling regulations require food manufacturers to list total saturated fat clearly.",
            "zh": "新版營養標示法規要求食品製造商必須清楚載明飽和脂肪總含量 (saturated fat)。"
        },
        "mnemonic": "低脂 (low-fat) 或飽和脂肪 (saturated fat) 是食品標籤核心字彙。",
        "collocations": ["low in fat", "saturated fat"]
    },
    "entry": {
        "phonetic": "/ˈentri/",
        "pos": "noun",
        "meaning": ["進入", "入場", "參賽作品", "記帳分錄"],
        "topics": ["辦公室", "金融財務"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Security staff inspect visitor identification credentials before granting building entry permission.",
            "zh": "保全人員在准予進入大樓 (building entry) 前，會嚴格查驗訪客身分證件。"
        },
        "mnemonic": "enter (進入) + -y -> 進入、入口、記帳分錄 (accounting entry)。",
        "collocations": ["entry requirements", "data entry"],
        "roots": ["enter- 進入", "-y 名詞後綴"]
    },
    "fellow": {
        "phonetic": "/ˈfeloʊ/",
        "pos": "adjective",
        "meaning": ["同儕的", "同事的", "研究員(名詞)"],
        "topics": ["辦公室", "人資招聘"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Junior engineers regularly collaborate with fellow team members during daily agile standup meetings.",
            "zh": "初階工程師在每日敏捷站立會議中定期與同儕同事 (fellow team members) 密切協作。"
        },
        "mnemonic": "fellow colleagues / fellow workers (同仁、同儕同事)。",
        "collocations": ["fellow workers", "fellow employees"]
    },
    "chemical": {
        "phonetic": "/ˈkemɪkl/",
        "pos": "noun",
        "meaning": ["化學品", "化學製品", "化學的(形容詞)"],
        "topics": ["生產製造", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Industrial safety protocols require hazardous chemicals to be stored in ventilated steel cabinets.",
            "zh": "工安規範要求危險化學品必須妥善存放在通風防護鋼櫃中。"
        },
        "mnemonic": "chemic (化學) + -al -> 化學物質 (hazardous chemicals)。",
        "collocations": ["hazardous chemicals", "chemical industry"],
        "roots": ["chem- 化學", "-al 形容詞/名詞後綴"]
    },
    "capture": {
        "phonetic": "/ˈkæptʃər/",
        "pos": "verb",
        "meaning": ["贏得", "捕獲", "捕捉", "佔據"],
        "topics": ["金融財務", "行銷宣傳"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The innovative smartphone maker managed to capture fifteen percent of the overseas premium market.",
            "zh": "這家創新智慧型手機製造商成功奪取佔據了百分之十五的海外高階市場 (capture market share)。"
        },
        "mnemonic": "capt- (抓取) + -ure -> 奪下攻佔 -> capture market share (奪得市場佔有率)。",
        "collocations": ["capture market share", "capture attention"],
        "roots": ["capt- 抓取", "-ure 名詞/動詞後綴"]
    },
    "tip": {
        "phonetic": "/tɪp/",
        "pos": "noun",
        "meaning": ["訣竅", "小費", "尖端", "給小費(動詞)"],
        "topics": ["客戶服務", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The onboarding orientation session concluded with helpful practical tips for time management.",
            "zh": "新進人員培訓會以時間管理方面的實用訣竅建議 (helpful tips) 作結。"
        },
        "mnemonic": "practical tips (實用技巧訣竅) 或餐廳差旅中的小費。",
        "collocations": ["practical tips", "leave a tip"]
    },
    "peak": {
        "phonetic": "/piːk/",
        "pos": "noun",
        "meaning": ["巔峰", "高峰期", "尖峰的(形容詞)"],
        "topics": ["交通差旅", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Public subway fares are marginally higher during morning and evening rush hour peak times.",
            "zh": "捷運地鐵票價在早晚通勤尖峰時段 (peak times / peak hours) 略高一些。"
        },
        "mnemonic": "peak hours (尖峰時間) 或 reach a peak (達到頂峰) 是多益圖表題核心字眼。",
        "collocations": ["peak hours", "peak season"]
    },
    "chairman": {
        "phonetic": "/ˈtʃermən/",
        "pos": "noun",
        "meaning": ["董事長", "主席"],
        "topics": ["公司營運", "商務會議"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The board of directors appointed Mr. Harrison as executive chairman of the multinational conglomerate.",
            "zh": "董事會任命哈里森先生擔任該跨國企業集團的執行董事長兼主席 (executive chairman)。"
        },
        "mnemonic": "chair (主持椅子) + man (人) -> 主持會議執掌大局者 -> 董事長、主席。",
        "collocations": ["board chairman", "appoint a chairman"]
    },
    "proportion": {
        "phonetic": "/prəˈpɔːrʃn/",
        "pos": "noun",
        "meaning": ["比例", "部分", "份額"],
        "topics": ["金融財務", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "A significant proportion of the annual operating budget is allocated toward digital marketing initiatives.",
            "zh": "年度營運預算中有相當大一部分比例 (significant proportion) 被配置於數位行銷計畫。"
        },
        "mnemonic": "pro- (相應) + port (部分) + -ion -> 相對應的部分份額 -> 比例。",
        "collocations": ["significant proportion", "in proportion to"],
        "roots": ["pro- 依據/相稱", "port- 部分", "-ion 名詞後綴"]
    },
    "ear": {
        "phonetic": "/ɪr/",
        "pos": "noun",
        "meaning": ["耳朵", "傾聽", "穗"],
        "topics": ["客戶服務", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Call center operators wear ergonomic headsets that deliver clear sound without irritating the ear.",
            "zh": "客服中心專員佩戴人體工學耳機，提供清晰音質且不刺激耳朵。"
        },
        "mnemonic": "have an ear for (善於傾聽/鑑賞)；耳機設備常見單字。",
        "collocations": ["ear protection", "lend an ear"]
    },
    "disappear": {
        "phonetic": "/ˌdɪsəˈpɪr/",
        "pos": "verb",
        "meaning": ["消失", "不見"],
        "topics": ["公司營運", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Unsold obsolete inventory quickly disappeared from warehouse shelves during the clearance discount sale.",
            "zh": "在庫滯銷過時庫存在清倉折扣特賣期間很快就從倉庫貨架上消失售罄。"
        },
        "mnemonic": "dis- (否定/消失) + appear (出現) -> 不再出現 -> 消失不見。",
        "collocations": ["disappear completely", "gradually disappear"],
        "roots": ["dis- 不/分離", "par/pear- 出現"]
    },
    "shout": {
        "phonetic": "/ʃaʊt/",
        "pos": "verb",
        "meaning": ["呼喊", "大聲嚷叫", "呼聲(名詞)"],
        "topics": ["生產製造", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "In high-noise factory environments, workers must not shout but instead utilize safety signal lights.",
            "zh": "在高噪音工廠作業環境中，工人不可大聲喊叫，而應利用安全信號指示燈示意。"
        },
        "mnemonic": "工安環境中高頻名詞/動詞：呼喊示意。",
        "collocations": ["shout instructions", "shout across"]
    },
    "yard": {
        "phonetic": "/jɑːrd/",
        "pos": "noun",
        "meaning": ["碼(長度單位)", "堆場", "院子", "貨場"],
        "topics": ["運輸物流", "生產製造"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Freight containers are systematically organized in the railway loading yard prior to train departure.",
            "zh": "貨運貨櫃在貨運列車啟程前，皆有條不紊地在鐵路裝載堆貨場 (loading yard) 進行編排。"
        },
        "mnemonic": "rail yard / container yard (貨櫃堆放場/貨場) 是多益運輸關鍵名詞。",
        "collocations": ["container yard", "loading yard"]
    },
    "constant": {
        "phonetic": "/ˈkɑːnstənt/",
        "pos": "adjective",
        "meaning": ["恆定的", "持續不變的", "不斷的"],
        "topics": ["生產製造", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The cleanroom laboratory maintains a constant temperature and humidity level twenty-four hours a day.",
            "zh": "無塵實驗室全天二十四小時維持恆定的溫度與濕度水準 (constant temperature)。"
        },
        "mnemonic": "con- (共同) + stant (站立) -> 始終站穩不變的 -> 恆定的、持續的。",
        "collocations": ["constant temperature", "constant speed"],
        "roots": ["con- 共同", "sta/stant- 站立"]
    },
    "significantly": {
        "phonetic": "/sɪɡˈnɪfɪkəntli/",
        "pos": "adverb",
        "meaning": ["顯著地", "大幅度地", "意味深長地"],
        "topics": ["金融財務", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Automating routine data entry tasks significantly reduced processing errors across all branch offices.",
            "zh": "將例行資料輸入作業自動化，大幅顯著地降低了各分行的處理錯誤率。"
        },
        "mnemonic": "significant (顯著重大的) + -ly -> 大幅度地 (significantly reduce/increase)。",
        "collocations": ["significantly improve", "significantly increase"],
        "roots": ["sign- 標記", "fic/fac- 做", "-ly 副詞後綴"]
    },
    "hill": {
        "phonetic": "/hɪl/",
        "pos": "noun",
        "meaning": ["小山", "丘陵", "坡道"],
        "topics": ["房地產", "交通差旅"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The new luxury corporate conference center is situated atop a scenic hill overlooking the valley.",
            "zh": "這座全新豪華企業會議中心坐落於俯瞰山谷景緻的秀麗山丘之巔。"
        },
        "mnemonic": "scenic hill (風景如畫的山丘) 常見於渡假村或景觀飯店介紹文。",
        "collocations": ["on the hill", "scenic hill"]
    },
    "considerable": {
        "phonetic": "/kənˈsɪdərəbl/",
        "pos": "adjective",
        "meaning": ["相當大的", "可觀的", "值得考慮的"],
        "topics": ["金融財務", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The tech firm invested a considerable amount of capital into renewable battery research.",
            "zh": "該科技公司將相當可觀的大筆資金 (considerable amount) 投入再生電池研發。"
        },
        "mnemonic": "consider (考慮) + -able -> 多到令人必須慎重考慮的 -> 相當可觀的、大量的。",
        "collocations": ["considerable amount", "considerable experience"],
        "roots": ["con- 共同", "sider- 星星/深思", "-able 形容詞後綴"]
    },
    "intelligence": {
        "phonetic": "/ɪnˈtelɪdʒəns/",
        "pos": "noun",
        "meaning": ["智力", "智慧", "情資", "情報"],
        "topics": ["科技研發", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Deploying artificial intelligence algorithms helped streamline our customer query ticketing workflows.",
            "zh": "導入人工智慧 (artificial intelligence) 演算法有助於簡化我們的客戶諮詢工單流程。"
        },
        "mnemonic": "inter- (在...之間) + leg/lig (選擇/挑出) + -ence -> 能明辨事理的智慧能力 -> 智慧、商業情報 (business intelligence)。",
        "collocations": ["artificial intelligence", "business intelligence"],
        "roots": ["inter- 在...之間", "leg/lig- 讀/選", "-ence 名詞後綴"]
    },
    "ideal": {
        "phonetic": "/aɪˈdiːəl/",
        "pos": "adjective",
        "meaning": ["理想的", "完美的", "理想(名詞)"],
        "topics": ["房地產", "人資招聘"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The spacious conference ballroom provides an ideal setting for hosting international gala banquets.",
            "zh": "寬敞的會議宴會廳為舉辦國際盛大晚宴提供了理想完美的場地環境 (ideal setting)。"
        },
        "mnemonic": "idea (構想) + -al -> 完美符合構想的 -> 理想的 (ideal candidate/location)。",
        "collocations": ["ideal candidate", "ideal location"],
        "roots": ["ide- 看/觀念", "-al 形容詞後綴"]
    },
    "folk": {
        "phonetic": "/foʊk/",
        "pos": "noun",
        "meaning": ["人們", "民俗的(形容詞)"],
        "topics": ["休閒生活", "公關活動"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The international cultural festival features authentic folk music performances and culinary stalls.",
            "zh": "這場國際文化節設有道地民俗音樂 (folk music) 表演與美食特色攤位。"
        },
        "mnemonic": "folk music (民俗音樂) 或 folks (各位朋友/同仁口語稱呼)。",
        "collocations": ["folk music", "local folk"]
    },
    "surely": {
        "phonetic": "/ˈʃʊrli/",
        "pos": "adverb",
        "meaning": ["必定", "無疑地", "確實"],
        "topics": ["商務會議", "日常商務"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Expanding into emerging European economies will surely increase our long-term export profitability.",
            "zh": "拓展進入新興歐洲經濟體無疑必定會增強我們長期的出口獲利能力。"
        },
        "mnemonic": "sure (確定的) + -ly -> 毫無疑問必定地 (slowly but surely)。",
        "collocations": ["surely know", "slowly but surely"]
    },
    "guard": {
        "phonetic": "/ɡɑːrd/",
        "pos": "noun",
        "meaning": ["保全警衛", "警衛", "保衛/防範(動詞)"],
        "topics": ["辦公室", "公司政策"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "A uniformed security guard is stationed at the corporate gate to verify visitor parking badges.",
            "zh": "一名身著制服的保全警衛 (security guard) 駐守於企業大門，以查核訪客停車證。"
        },
        "mnemonic": "security guard (保全警衛) 是辦公大樓情境中極高頻考點。",
        "collocations": ["security guard", "guard against"]
    },
    "cat": {
        "phonetic": "/kæt/",
        "pos": "noun",
        "meaning": ["貓"],
        "topics": ["休閒生活", "一般商務"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "The corporate pet care insurance policy provides medical coverage for employee dogs and cats.",
            "zh": "這項企業寵物照護保險方案為同仁飼養的貓狗提供醫療保險給付。"
        },
        "mnemonic": "現代企業福利中常見 pet insurance (寵物保險) 相關描述。",
        "collocations": ["pet cat", "cat food"]
    },
    "somewhat": {
        "phonetic": "/ˈsʌmwʌt/",
        "pos": "adverb",
        "meaning": ["有點", "稍微", "有幾分"],
        "topics": ["金融財務", "客戶服務"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Quarterly hardware shipments were somewhat lower than forecast due to international shipping delays.",
            "zh": "由於國際航運延誤，季度硬體出貨量稍微略低於 (somewhat lower than) 先前的預估。"
        },
        "mnemonic": "some (某個) + what (事物) -> 稍微有幾分地 (somewhat difficult/lower)。",
        "collocations": ["somewhat surprised", "somewhat different"]
    },
    "kiss": {
        "phonetic": "/kɪs/",
        "pos": "verb",
        "meaning": ["吻", "輕觸", "接吻(名詞)"],
        "topics": ["公關活動", "休閒生活"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "In certain international business cultures, a polite kiss on both cheeks is a traditional greeting.",
            "zh": "在特定國際商務文化中，在雙頰禮貌性輕吻是傳統社交問候禮儀。"
        },
        "mnemonic": "多益跨文化商務禮儀與社交習慣常見用詞。",
        "collocations": ["kiss goodbye", "blow a kiss"]
    },
    "presentation": {
        "phonetic": "/ˌpriːzenˈteɪʃn/",
        "pos": "noun",
        "meaning": ["簡報", "演講", "展示會"],
        "topics": ["商務會議", "行銷宣傳"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The senior marketing manager gave a persuasive multimedia presentation about the product launch.",
            "zh": "資深行銷經理針對新產品上市發表了一場極具說服力的多媒體簡報 (multimedia presentation)。"
        },
        "mnemonic": "present (呈現) + -ation -> 面向聽眾呈現的內容 -> 簡報 (give a presentation)。",
        "collocations": ["give a presentation", "presentation slides"],
        "roots": ["pre- 之前", "sent/ess- 存在", "-ation 名詞後綴"]
    },
    "joint": {
        "phonetic": "/dʒɔɪnt/",
        "pos": "adjective",
        "meaning": ["共同的", "聯合的", "關節(名詞)"],
        "topics": ["公司營運", "合約法律"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The two engineering giants entered into a joint venture to develop autonomous electric delivery vans.",
            "zh": "這兩家工程巨頭成立了一家合資合夥企業 (joint venture)，共同開發自動駕駛電動外送貨車。"
        },
        "mnemonic": "join (加入) 衍生形容詞 -> 連在一起的 -> joint venture (合資企業)。",
        "collocations": ["joint venture", "joint effort"],
        "roots": ["join/junct- 連接"]
    },
    "compete": {
        "phonetic": "/kəmˈpiːt/",
        "pos": "verb",
        "meaning": ["競爭", "比賽", "對抗"],
        "topics": ["公司營運", "金融財務"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Smaller retail firms struggle to compete against international e-commerce corporations on price.",
            "zh": "較小規模的零售店家在價格層面難以與跨國電子商務巨頭相抗衡競爭 (compete against)。"
        },
        "mnemonic": "com- (共同) + pete (追求/尋求) -> 眾人共同爭奪同一個目標 -> 競爭。",
        "collocations": ["compete with", "compete globally"],
        "roots": ["com- 共同", "pet- 追求/尋找"]
    },
    "poll": {
        "phonetic": "/poʊl/",
        "pos": "noun",
        "meaning": ["民意調查", "投票", "對...進行民調(動詞)"],
        "topics": ["行銷宣傳", "商務會議"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "A recent opinion poll indicated that eighty percent of shoppers prefer contactless payment options.",
            "zh": "一項近期的民意調查 (opinion poll) 顯示，百分之八十的購物顧客更偏好感應式非接觸支付。"
        },
        "mnemonic": "opinion poll (民意調查) 或 conduct a poll (進行民調)。",
        "collocations": ["opinion poll", "conduct a poll"]
    },
    "weak": {
        "phonetic": "/wiːk/",
        "pos": "adjective",
        "meaning": ["疲弱的", "虛弱的", "薄弱的"],
        "topics": ["金融財務", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Retail sales figures were unusually weak during the second fiscal quarter due to inflation.",
            "zh": "受通貨膨脹影響，第二財政季度的零售銷售數據異常疲弱 (weak sales)。"
        },
        "mnemonic": "weak sales (銷售疲軟) 或 weak currency (弱勢貨幣)。",
        "collocations": ["weak demand", "weak economy"]
    },
    "faith": {
        "phonetic": "/feɪθ/",
        "pos": "noun",
        "meaning": ["信任", "信心", "信念"],
        "topics": ["金融財務", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Venture investors reaffirmed their faith in the startup's innovative battery storage architecture.",
            "zh": "創投投資人再次重申了對該新創公司創新電池儲能架構的堅定信任 (faith in)。"
        },
        "mnemonic": "good faith (真誠信用) 是商務法律核心原則 (act in good faith)。",
        "collocations": ["good faith", "have faith in"],
        "roots": ["fid/fai- 信任"]
    },
    "reduction": {
        "phonetic": "/rɪˈdʌkʃn/",
        "pos": "noun",
        "meaning": ["降低", "減少", "縮減", "折扣"],
        "topics": ["金融財務", "公司政策"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Implementing lean manufacturing methodologies led to a twenty percent reduction in factory scrap waste.",
            "zh": "推行精實生產方法使工廠報廢廢料大幅降低減少了百分之二十 (reduction in)。"
        },
        "mnemonic": "re- (回) + duct (引導) + -ion -> 引導往回縮減 -> 降低、削減 (cost reduction)。",
        "collocations": ["cost reduction", "price reduction"],
        "roots": ["re- 回/再次", "duct- 引導", "-ion 名詞後綴"]
    },
    "reserve": {
        "phonetic": "/rɪˈzɜːrv/",
        "pos": "verb",
        "meaning": ["預訂", "保留", "儲備金(名詞)"],
        "topics": ["旅館住宿", "交通差旅"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Travelers must reserve their round-trip high-speed rail tickets at least forty-eight hours in advance.",
            "zh": "旅客必須至少提前四十八小時預訂往返高鐵車票 (reserve tickets)。"
        },
        "mnemonic": "re- (再/後) + serv (留住/保存) -> 提前把位子留起來 -> 預約預訂、儲備。",
        "collocations": ["reserve a seat", "cash reserves"],
        "roots": ["re- 再次/向後", "serv- 保存/服務"]
    },
    "bore": {
        "phonetic": "/bɔːr/",
        "pos": "verb",
        "meaning": ["使厭煩", "鑽孔", "承載(bear過去式)"],
        "topics": ["員工培訓", "生產製造"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The corporate compliance video was streamlined to ensure it would not bore newly hired employees.",
            "zh": "這支企業法令遵循培訓影片進行了精簡，以確保不會令新進員工感到枯燥厭煩。"
        },
        "mnemonic": "bore (使無聊)，形容詞為 boring；在工程上亦可指鑽孔 (bore a hole)。",
        "collocations": ["bore a hole", "bore to death"]
    },
    "mission": {
        "phonetic": "/ˈmɪʃn/",
        "pos": "noun",
        "meaning": ["使命", "任務", "宗旨"],
        "topics": ["公司營運", "商務會議"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The enterprise published a revised corporate mission statement emphasizing sustainability and inclusivity.",
            "zh": "該企業發布了一份強調永續性與多元包容的新版企業使命宣言 (mission statement)。"
        },
        "mnemonic": "miss (送出) + -ion -> 被指派送去達成的神聖職責 -> 使命宗旨 (mission statement)。",
        "collocations": ["mission statement", "trade mission"],
        "roots": ["miss/mit- 送出", "-ion 名詞後綴"]
    }
}
