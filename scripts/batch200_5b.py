# -*- coding: utf-8 -*-
"""批次 200-5b: 50 個單字 (quote .. proper) 高品質 TOEIC 資料"""

BATCH_5B = {
    "quote": {
        "phonetic": "/kwoʊt/",
        "pos": "noun",
        "meaning": ["報價", "引言", "報價單"],
        "topics": ["採購", "金融財務"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The procurement specialist requested a written price quote from three competitive suppliers.",
            "zh": "採購專員向三家具有競爭力的供應商索取了書面價格報價單。"
        },
        "mnemonic": "商務中最常用的名詞/動詞之一，提供價位估算 (price quote)。",
        "collocations": ["price quote", "request a quote"]
    },
    "climb": {
        "phonetic": "/klaɪm/",
        "pos": "verb",
        "meaning": ["攀升", "上升", "攀爬"],
        "topics": ["金融財務", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Quarterly operating profits continue to climb following the successful rollout of the new software.",
            "zh": "隨著新軟體的成功推出，季度營業利潤持續攀升。"
        },
        "mnemonic": "多益圖表題高頻動詞，形容股價、業績持續向上攀爬爬升。",
        "collocations": ["climb steadily", "profits climb"]
    },
    "basically": {
        "phonetic": "/ˈbeɪsɪkli/",
        "pos": "adverb",
        "meaning": ["基本上", "大體上"],
        "topics": ["商務會議", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The new cloud solution is basically identical in functionality to our legacy system, but much faster.",
            "zh": "這套新的雲端解決方案在功能上基本上與我們的舊系統相同，但速度快得多。"
        },
        "mnemonic": "base (基礎) + -ic (形容詞) + -ally (副詞後綴) -> 基本上。",
        "collocations": ["basically identical", "basically agree"],
        "roots": ["bas- 底/基礎", "-ic 形容詞後綴", "-ally 副詞後綴"]
    },
    "violence": {
        "phonetic": "/ˈvaɪələns/",
        "pos": "noun",
        "meaning": ["暴力", "激烈衝突"],
        "topics": ["公司政策", "合約法律"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Corporate code of conduct strictly prohibits workplace harassment, intimidation, and any form of violence.",
            "zh": "企業行為準則嚴格禁止工作場所騷擾、恐嚇及任何形式的暴力行為。"
        },
        "mnemonic": "viol- (力量/侵犯) + -ence (名詞後綴) -> 暴力、強暴力量。",
        "collocations": ["workplace violence", "zero tolerance for violence"],
        "roots": ["viol- 侵犯/強迫", "-ence 名詞後綴"]
    },
    "minister": {
        "phonetic": "/ˈmɪnɪstər/",
        "pos": "noun",
        "meaning": ["部長", "大臣"],
        "topics": ["公司營運", "一般商務"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The commerce minister met with industry executives to discuss cross-border trade tariffs.",
            "zh": "商務部長與產業界高層會晤，共同商討跨境貿易關稅議題。"
        },
        "mnemonic": "mini (微小/服侍) + -ster (人) -> 服侍國政之人 -> 部長、大臣。",
        "collocations": ["trade minister", "foreign minister"],
        "roots": ["mini- 小/僕人", "-ster 人"]
    },
    "mainly": {
        "phonetic": "/ˈmeɪnli/",
        "pos": "adverb",
        "meaning": ["主要地", "大部分"],
        "topics": ["行銷宣傳", "金融財務"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The firm's recent revenue growth is attributed mainly to expansion in Southeast Asian markets.",
            "zh": "該公司近期的營收增長主要歸功於東南亞市場的拓展。"
        },
        "mnemonic": "main (主要的) + -ly (副詞後綴) -> 主要地。",
        "collocations": ["mainly because", "focus mainly on"]
    },
    "mouth": {
        "phonetic": "/maʊθ/",
        "pos": "noun",
        "meaning": ["嘴", "口", "開口"],
        "topics": ["行銷宣傳", "客戶服務"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Word-of-mouth recommendations remain our most effective marketing strategy for acquiring new clients.",
            "zh": "口碑推薦仍是我們獲取新客戶最有效的行銷策略。"
        },
        "mnemonic": "多益必考片語：word-of-mouth (口耳相傳的、口碑)。",
        "collocations": ["word of mouth", "mouth of the river"]
    },
    "noise": {
        "phonetic": "/nɔɪz/",
        "pos": "noun",
        "meaning": ["噪音", "聲響"],
        "topics": ["辦公室", "生產製造"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Noise-cancelling headsets were distributed to call center staff to improve audio clarity during calls.",
            "zh": "降噪耳機已分發給客服中心人員，以提升通話時的音質清晰度。"
        },
        "mnemonic": "名詞「噪音」，多益常考 noise pollution (噪音污染) 或 noise-cancelling (抗噪)。",
        "collocations": ["background noise", "noise reduction"]
    },
    "manner": {
        "phonetic": "/ˈmænər/",
        "pos": "noun",
        "meaning": ["方式", "態度", "禮儀(複數)"],
        "topics": ["客戶服務", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Customer service representatives are trained to handle challenging complaints in a polite and timely manner.",
            "zh": "客服代表接受培訓，以禮貌且及時的方式處理具有挑戰性的投訴。"
        },
        "mnemonic": "in a timely manner (及時地) 為多益聽力閱讀超高頻片語。",
        "collocations": ["in a professional manner", "timely manner"]
    },
    "gun": {
        "phonetic": "/ɡʌn/",
        "pos": "noun",
        "meaning": ["槍", "噴槍", "掃描槍"],
        "topics": ["運輸物流", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Warehouse clerks use handheld barcode scanner guns to record incoming inventory packages efficiently.",
            "zh": "倉儲人員使用手持條碼掃描槍高效率地登記進貨包裹。"
        },
        "mnemonic": "在多益物流與倉儲情境中，常指條碼掃描槍 (scanner gun) 或噴槍 (spray gun)。",
        "collocations": ["barcode scanner gun", "heat gun"]
    },
    "square": {
        "phonetic": "/skwer/",
        "pos": "noun",
        "meaning": ["廣場", "正方形", "平方"],
        "topics": ["房地產", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The corporate headquarters features fifty thousand square feet of newly renovated office space.",
            "zh": "企業總部擁有五萬平方英尺新近翻修的辦公空間。"
        },
        "mnemonic": "square foot / square meter (平方英尺/平方公尺) 為租賃買賣必考。",
        "collocations": ["square feet", "public square"]
    },
    "occasion": {
        "phonetic": "/əˈkeɪʒn/",
        "pos": "noun",
        "meaning": ["場合", "時機", "重大盛事"],
        "topics": ["公關活動", "商務會議"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The company dinner dance provided an enjoyable occasion for employees to network socially.",
            "zh": "公司餐宴舞會為員工提供了一個歡樂的社交交流場合。"
        },
        "mnemonic": "oc- (朝向) + cas (落下) -> 事情降臨之時 -> 場合、時機。",
        "collocations": ["formal occasion", "on this occasion"],
        "roots": ["oc- 朝向", "cas- 落下/發生", "-ion 名詞後綴"]
    },
    "familiar": {
        "phonetic": "/fəˈmɪliər/",
        "pos": "adjective",
        "meaning": ["熟悉的", "常見的"],
        "topics": ["辦公室", "員工培訓"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "New hires should become familiar with standard operating procedures outlined in the handbook.",
            "zh": "新進員工應熟悉員工手冊中所列的標準作業程序。"
        },
        "mnemonic": "family (家庭) -> 像家人一樣熟悉的 -> 熟悉的。",
        "collocations": ["familiar with", "familiar voice"],
        "roots": ["famili- 家庭", "-ar 形容詞後綴"]
    },
    "ignore": {
        "phonetic": "/ɪɡˈnɔːr/",
        "pos": "verb",
        "meaning": ["忽視", "不予理會"],
        "topics": ["公司政策", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Supervisors must not ignore machine malfunction alerts displayed on the diagnostic panel.",
            "zh": "主管絕不可忽視診斷面板上顯示的機器故障警示。"
        },
        "mnemonic": "i- (不) + gnor (知道) -> 當作不知道 -> 忽視。",
        "collocations": ["ignore warnings", "simply ignore"],
        "roots": ["i- 不", "gnor- 知道"]
    },
    "destroy": {
        "phonetic": "/dɪˈstrɔɪ/",
        "pos": "verb",
        "meaning": ["銷毀", "破壞", "摧毀"],
        "topics": ["辦公室", "公司政策"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Confidential financial audits must be securely destroyed after the statutory seven-year retention period.",
            "zh": "機密財務審計文件在法定七年保存期滿後必須安全銷毀。"
        },
        "mnemonic": "de- (向下/相反) + struct/stroy (建造) -> 反向建造 -> 破壞、銷毀。",
        "collocations": ["securely destroy", "destroy records"],
        "roots": ["de- 向下", "stroy- 建造"]
    },
    "affair": {
        "phonetic": "/əˈfer/",
        "pos": "noun",
        "meaning": ["事務", "事件", "業務"],
        "topics": ["公關活動", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The corporate affairs department handles communications with media and government regulators.",
            "zh": "公共事務部門負責處理與媒體及政府監管機構的溝通事宜。"
        },
        "mnemonic": "a- (朝向) + fair (做) -> 該做的事情 -> 事務、公共事務 (public affairs)。",
        "collocations": ["corporate affairs", "public affairs"]
    },
    "civil": {
        "phonetic": "/ˈsɪvl/",
        "pos": "adjective",
        "meaning": ["民事的", "公民的", "土木的"],
        "topics": ["合約法律", "房地產"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The engineering consortium hired a team of civil engineers to oversee bridge infrastructure renovation.",
            "zh": "工程財團聘請了一隊土木工程師來監督橋樑基礎設施的翻新工程。"
        },
        "mnemonic": "civi- (公民/城市) -> 與市民、工程相關的 -> 土木工程 (civil engineering)。",
        "collocations": ["civil engineer", "civil lawsuit"],
        "roots": ["civ- 公民/城市", "-il 形容詞後綴"]
    },
    "locate": {
        "phonetic": "/ˈloʊkeɪt/",
        "pos": "verb",
        "meaning": ["找到", "坐落於", "確定位置"],
        "topics": ["房地產", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The IT technician was able to locate the corrupted network cable within minutes.",
            "zh": "資訊技術人員在幾分鐘內就找出了損壞的網路線。"
        },
        "mnemonic": "loc- (地方/位置) + -ate (動詞後綴) -> 找到地點、座落於。",
        "collocations": ["conveniently located", "locate the problem"],
        "roots": ["loc- 地方", "-ate 動詞後綴"]
    },
    "citizen": {
        "phonetic": "/ˈsɪtɪzn/",
        "pos": "noun",
        "meaning": ["公民", "市民"],
        "topics": ["公關活動", "合約法律"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The public transit initiative was designed to offer local citizens affordable commuting options.",
            "zh": "該大眾運輸倡議旨在為當地市民提供負擔得起的通勤選擇。"
        },
        "mnemonic": "city (城市) + -zen (居民) -> 城市居民、公民。",
        "collocations": ["senior citizen", "local citizen"],
        "roots": ["civ/cit- 城市/公民", "-izen 人"]
    },
    "temperature": {
        "phonetic": "/ˈtemprətʃər/",
        "pos": "noun",
        "meaning": ["溫度", "氣溫"],
        "topics": ["生產製造", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Pharmaceutical vaccines must be stored in climate-controlled units at a constant low temperature.",
            "zh": "醫藥疫苗必須存放在恆定低溫的溫控設備中。"
        },
        "mnemonic": "temper (調節/適度) + -ature (名詞後綴) -> 測量出的熱度水準 -> 溫度。",
        "collocations": ["room temperature", "temperature control"],
        "roots": ["temper- 適度/調節", "-ature 名詞後綴"]
    },
    "gold": {
        "phonetic": "/ɡoʊld/",
        "pos": "noun",
        "meaning": ["黃金", "金牌", "金色的(形容詞)"],
        "topics": ["金融財務", "客戶服務"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Frequent flyer club members holding gold status receive complimentary airport lounge privileges.",
            "zh": "持有黃金會員資格的常客俱樂部會員享有免費使用機場貴賓室的禮遇。"
        },
        "mnemonic": "常指會員等級 (gold membership/status) 或金融貴金屬投資。",
        "collocations": ["gold member", "gold standard"]
    },
    "domestic": {
        "phonetic": "/dəˈmestɪk/",
        "pos": "adjective",
        "meaning": ["國內的", "家庭的"],
        "topics": ["交通差旅", "金融財務"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The regional airline added three additional daily domestic flights between Chicago and Detroit.",
            "zh": "該區域航空公司在芝加哥與底特律之間新增了三個每日國內航班。"
        },
        "mnemonic": "dom- (家/統治) + -estic (形容詞後綴) -> 家內的、國內的。",
        "collocations": ["domestic flight", "domestic market"],
        "roots": ["dom- 家/統治", "-estic 形容詞後綴"]
    },
    "load": {
        "phonetic": "/loʊd/",
        "pos": "verb",
        "meaning": ["裝載", "加載", "負擔(名詞)"],
        "topics": ["運輸物流", "科技研發"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Logistics workers must load the refrigerated containers before the cargo train departs.",
            "zh": "物流人員必須在貨運列車啟程前裝載好冷凍貨櫃。"
        },
        "mnemonic": "名詞負載、動詞裝載；多益電腦情境中亦可指 load data (加載資料)。",
        "collocations": ["load cargo", "heavy load"]
    },
    "belief": {
        "phonetic": "/bɪˈliːf/",
        "pos": "noun",
        "meaning": ["信念", "信仰", "確信"],
        "topics": ["公司政策", "商務會議"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Our corporate mission is grounded in the strong belief that sustainability drives innovation.",
            "zh": "我們的企業使命立足於一項堅定信念：永續性是推動創新的源動力。"
        },
        "mnemonic": "believe (相信) 的名詞形式 -> 堅定抱持的理念。",
        "collocations": ["strong belief", "contrary to popular belief"]
    },
    "troop": {
        "phonetic": "/truːp/",
        "pos": "noun",
        "meaning": ["軍隊", "部隊", "成群結隊(動詞)"],
        "topics": ["公關活動", "一般商務"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Volunteer troops from our corporate philanthropy program helped restore the local botanical garden.",
            "zh": "來自我們企業慈善計畫的志工團隊協助修復了當地的植物園。"
        },
        "mnemonic": "原指部隊，商務職場引申為成群的行動隊伍、團隊。",
        "collocations": ["volunteer troops", "troop in"]
    },
    "technical": {
        "phonetic": "/ˈteknɪkl/",
        "pos": "adjective",
        "meaning": ["技術的", "專業的", "機械的"],
        "topics": ["科技研發", "客戶服務"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Our dedicated technical support team offers twenty-four-seven assistance for software subscribers.",
            "zh": "我們的專屬技術支援團隊為軟體訂閱用戶提供全天候二十四小時的協助。"
        },
        "mnemonic": "techn- (技能/工藝) + -ical (形容詞後綴) -> 專業技術的。",
        "collocations": ["technical support", "technical specification"],
        "roots": ["techn- 技能/技藝", "-ical 形容詞後綴"]
    },
    "remind": {
        "phonetic": "/rɪˈmaɪnd/",
        "pos": "verb",
        "meaning": ["提醒", "使想起"],
        "topics": ["辦公室", "商務書信"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "This memo is to remind all project managers that budget revisions are due this Friday.",
            "zh": "本備忘錄旨在提醒所有專案經理，預算修訂案須於本週五前繳交。"
        },
        "mnemonic": "re- (再) + mind (心思) -> 再次進入心思 -> 提醒某人。",
        "collocations": ["remind somebody to", "gentle reminder"],
        "roots": ["re- 再次", "mind 心智/在意"]
    },
    "arrangement": {
        "phonetic": "/əˈreɪndʒmənt/",
        "pos": "noun",
        "meaning": ["安排", "準備工作", "約定"],
        "topics": ["商務會議", "交通差旅"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The executive administrative assistant finalized travel arrangements for the overseas trade delegation.",
            "zh": "行政特助為海外貿易代表團敲定了最終的差旅安排。"
        },
        "mnemonic": "arrange (安排) + -ment (名詞後綴) -> 籌備安排好的事項。",
        "collocations": ["travel arrangements", "make arrangements"],
        "roots": ["range- 排列", "-ment 名詞後綴"]
    },
    "skin": {
        "phonetic": "/skɪn/",
        "pos": "noun",
        "meaning": ["皮膚", "外皮", "外殼"],
        "topics": ["生產製造", "零售購物"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The cosmetics brand formulated a new moisturizing lotion specifically for sensitive skin.",
            "zh": "該化妝品品牌專門針對敏感肌膚研發了一款全新保濕乳液。"
        },
        "mnemonic": "護膚品、化妝品與消費品零售常考單字 (skincare)。",
        "collocations": ["sensitive skin", "skin care"]
    },
    "prison": {
        "phonetic": "/ˈprɪzn/",
        "pos": "noun",
        "meaning": ["監獄", "監禁"],
        "topics": ["合約法律", "公司政策"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "White-collar corporate fraud cases can lead to severe financial penalties and prison sentences.",
            "zh": "白領企業詐欺案件可能導致嚴厲的財務罰款及有期徒刑判決。"
        },
        "mnemonic": "pris- (抓/逮) + -on (名詞) -> 關押被逮捕者的地方 -> 監獄。",
        "collocations": ["prison sentence", "sent to prison"],
        "roots": ["prehend/pris- 抓住"]
    },
    "switch": {
        "phonetic": "/swɪtʃ/",
        "pos": "verb",
        "meaning": ["轉換", "切換", "開關(名詞)"],
        "topics": ["科技研發", "客戶服務"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Many corporate enterprise clients decided to switch to renewable energy suppliers last year.",
            "zh": "去年許多企業大客戶決定轉換改用再生能源供應商。"
        },
        "mnemonic": "名詞開關，動詞常考 switch to (切換至/轉用某服務)。",
        "collocations": ["switch to", "light switch"]
    },
    "acquire": {
        "phonetic": "/əˈkwaɪər/",
        "pos": "verb",
        "meaning": ["收購", "獲得", "購得"],
        "topics": ["金融財務", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The telecommunications giant plans to acquire a regional broadband provider to expand network coverage.",
            "zh": "這家電信巨頭計劃收購一家地區性寬頻業者，以拓展網路覆蓋率。"
        },
        "mnemonic": "ac- (朝向) + quire (尋求/獲得) -> 努力取得 -> 商業收購 (M&A)。",
        "collocations": ["acquire a company", "acquire skills"],
        "roots": ["ac- 朝向", "quir- 尋求/獲得"]
    },
    "corporate": {
        "phonetic": "/ˈkɔːrpərət/",
        "pos": "adjective",
        "meaning": ["企業的", "公司的", "整體的"],
        "topics": ["公司營運", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The annual corporate retreat focuses on strategic team-building and leadership development.",
            "zh": "年度企業研討會聚焦於策略性團隊建設與領導力培育。"
        },
        "mnemonic": "corpor- (肉體/團體) + -ate (形容詞後綴) -> 組織法人的 -> 企業的。",
        "collocations": ["corporate culture", "corporate headquarters"],
        "roots": ["corpor- 身體/團體", "-ate 形容詞後綴"]
    },
    "fairly": {
        "phonetic": "/ˈferli/",
        "pos": "adverb",
        "meaning": ["相當地", "公平地", "公正地"],
        "topics": ["人資招聘", "公司政策"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Human resources ensures that all job candidates are evaluated fairly based on objective merits.",
            "zh": "人資部門確保所有求職應徵者均根據客觀實力獲得公平評估。"
        },
        "mnemonic": "fair (公平的/相當的) + -ly (副詞後綴) -> 公平地、相當地。",
        "collocations": ["treated fairly", "fairly common"]
    },
    "wood": {
        "phonetic": "/wʊd/",
        "pos": "noun",
        "meaning": ["木材", "木頭", "樹林(複數)"],
        "topics": ["生產製造", "辦公室"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "All executive conference tables are crafted from sustainably harvested solid oak wood.",
            "zh": "所有高階主管會議桌皆採用以永續方式採伐的實心橡木精工打造。"
        },
        "mnemonic": "常用於辦公家具材質或建材採購清單中。",
        "collocations": ["solid wood", "wood furniture"]
    },
    "participate": {
        "phonetic": "/pɑːrˈtɪsɪpeɪt/",
        "pos": "verb",
        "meaning": ["參加", "參與"],
        "topics": ["員工培訓", "商務會議"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "All junior marketing associates are strongly encouraged to participate in the international webinar.",
            "zh": "強烈鼓勵所有初階行銷人員參加這場國際線上研討會。"
        },
        "mnemonic": "part (部分) + cip (拿取) + -ate -> 分得一部分 -> 參與其中 (participate in)。",
        "collocations": ["participate in", "actively participate"],
        "roots": ["part- 部分", "cip- 拿取", "-ate 動詞後綴"]
    },
    "tough": {
        "phonetic": "/tʌf/",
        "pos": "adjective",
        "meaning": ["艱難的", "嚴格的", "堅韌的"],
        "topics": ["商務會議", "公司營運"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "The trade negotiators faced tough challenges during final rounds of contract price discussions.",
            "zh": "貿易談判代表在合約價格最終輪協商中面臨了艱鉅的挑戰。"
        },
        "mnemonic": "形容談判或局面堅硬、棘手 -> tough decision / tough negotiations。",
        "collocations": ["tough competition", "tough decision"]
    },
    "tear": {
        "phonetic": "/ter/",
        "pos": "verb",
        "meaning": ["撕裂", "撕開", "眼淚(名詞/tɪr/)"],
        "topics": ["運輸物流", "生產製造"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Please tear along the perforated line to submit the return warranty registration voucher.",
            "zh": "請沿著虛線撕下以寄回保固登記憑證。"
        },
        "mnemonic": "wear and tear (磨損消耗) 是多益合約租賃極高頻片語。",
        "collocations": ["wear and tear", "tear down"]
    },
    "representative": {
        "phonetic": "/ˌreprɪˈzentətɪv/",
        "pos": "noun",
        "meaning": ["代表", "專員", "代理人"],
        "topics": ["客戶服務", "商務會議"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "An authorized sales representative will contact your purchasing manager within twenty-four hours.",
            "zh": "獲授權的業務代表將在二十四小時內與您的採購經理聯繫。"
        },
        "mnemonic": "re- (再) + present (呈現) + -ative (人) -> 代表企業出面呈現的人 -> 代表。",
        "collocations": ["sales representative", "customer service representative"],
        "roots": ["re- 再次", "sent/esse 存在", "-ative 人/形容詞"]
    },
    "border": {
        "phonetic": "/ˈbɔːrdər/",
        "pos": "noun",
        "meaning": ["邊界", "國界", "邊緣"],
        "topics": ["運輸物流", "交通差旅"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Freight shipments traveling across the national border must clear customs inspections promptly.",
            "zh": "跨越國境的貨物運輸必須迅速完成海關清關查驗。"
        },
        "mnemonic": "cross-border (跨境) 是多益電商與物流熱門考點。",
        "collocations": ["cross-border trade", "national border"]
    },
    "shake": {
        "phonetic": "/ʃeɪk/",
        "pos": "verb",
        "meaning": ["握手", "搖動", "震動"],
        "topics": ["商務會議", "公關活動"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "Both company chief executives paused to shake hands warmly before signing the partnership accord.",
            "zh": "兩位企業執行長在簽署合作協議前停下握手致意。"
        },
        "mnemonic": "shake hands (握手) 是商務社交禮儀的核心動作。",
        "collocations": ["shake hands", "shake up"]
    },
    "assessment": {
        "phonetic": "/əˈsesmənt/",
        "pos": "noun",
        "meaning": ["評估", "估價", "考核"],
        "topics": ["金融財務", "人資招聘"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Management commissioned an independent environmental impact assessment prior to site acquisition.",
            "zh": "管理層在取得土地前，委託進行了一項獨立的環境影響評估。"
        },
        "mnemonic": "assess (評估) + -ment (名詞後綴) -> 評估、考評。",
        "collocations": ["performance assessment", "risk assessment"],
        "roots": ["as- 靠近", "sess- 坐", "-ment 名詞後綴"]
    },
    "shoe": {
        "phonetic": "/ʃuː/",
        "pos": "noun",
        "meaning": ["鞋子"],
        "topics": ["零售購物", "生產製造"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "Factory technicians must wear steel-toed safety shoes whenever operating heavy machinery.",
            "zh": "工廠技術員在操作重型機械時，必須一律穿著鋼頭安全鞋。"
        },
        "mnemonic": "工安規定中常出現 safety shoes (安全防護鞋)。",
        "collocations": ["safety shoes", "shoe store"]
    },
    "ought": {
        "phonetic": "/ɔːt/",
        "pos": "modal verb",
        "meaning": ["應該", "應當"],
        "topics": ["辦公室", "公司政策"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Employees ought to report any suspicious email attachments directly to the cybersecurity desk.",
            "zh": "員工應當將任何可疑的電子郵件附件直接通報給資安服務台。"
        },
        "mnemonic": "ought to + 原形動詞 ＝ should，表示義務或強烈建議。",
        "collocations": ["ought to submit", "ought to be"]
    },
    "ad": {
        "phonetic": "/æd/",
        "pos": "noun",
        "meaning": ["廣告"],
        "topics": ["行銷宣傳", "零售購物"],
        "tags": ["TOEIC", "高頻單字", "A1"],
        "example": {
            "en": "The marketing department placed a full-page recruitment ad in the regional business journal.",
            "zh": "行銷部門在地區商業期刊上刊登了一整頁的徵才廣告。"
        },
        "mnemonic": "advertisement 的口語與標題簡稱。",
        "collocations": ["place an ad", "online ad"]
    },
    "fee": {
        "phonetic": "/fiː/",
        "pos": "noun",
        "meaning": ["費用", "服務費", "手續費"],
        "topics": ["金融財務", "客戶服務"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The corporate conference registration fee covers admission, lunch, and access to workshop materials.",
            "zh": "企業研討會報名費包含入場、午餐以及研習資料的使用權限。"
        },
        "mnemonic": "多益金錢費用類核心詞彙（registration fee, admission fee, service fee）。",
        "collocations": ["registration fee", "cancellation fee"]
    },
    "hall": {
        "phonetic": "/hɔːl/",
        "pos": "noun",
        "meaning": ["大廳", "展覽館", "走廊"],
        "topics": ["辦公室", "商務會議"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The trade exhibition will take place in Hall B of the metropolitan convention center.",
            "zh": "貿易展覽將於都會會議中心 B 展館舉行。"
        },
        "mnemonic": "展覽大廳 (exhibition hall) 或市政廳 (city hall)。",
        "collocations": ["exhibition hall", "conference hall"]
    },
    "escape": {
        "phonetic": "/ɪˈskeɪp/",
        "pos": "verb",
        "meaning": ["逃避", "逃離", "外洩"],
        "topics": ["公司政策", "生產製造"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Emergency exit corridors must remain unobstructed so building occupants can escape quickly during a fire.",
            "zh": "緊急逃生走廊必須保持暢通，以便建築內人員在火災時能迅速逃離。"
        },
        "mnemonic": "e- (出) + cape (披風) -> 脫掉披風溜走 -> 逃離、安全脫逃。",
        "collocations": ["emergency escape", "escape route"],
        "roots": ["es/ex- 出", "cap- 斗篷/抓住"]
    },
    "studio": {
        "phonetic": "/ˈstuːdioʊ/",
        "pos": "noun",
        "meaning": ["工作室", "錄音室", "單間公寓"],
        "topics": ["辦公室", "行銷宣傳"],
        "tags": ["TOEIC", "高頻單字", "A2"],
        "example": {
            "en": "The graphic design agency leased a sunlit loft studio in the creative district.",
            "zh": "該平面設計公司在創意園區租下了一間採光良好的閣樓工作室。"
        },
        "mnemonic": "stud- (熱情/學習) + -io -> 進行創作研究的工作室。",
        "collocations": ["design studio", "recording studio"],
        "roots": ["stud- 學習/熱心"]
    },
    "proper": {
        "phonetic": "/ˈprɑːpər/",
        "pos": "adjective",
        "meaning": ["適當的", "合宜的", "合格的"],
        "topics": ["公司政策", "生產製造"],
        "tags": ["TOEIC", "高頻單字", "B1"],
        "example": {
            "en": "Without proper authorization from the department director, expenditure requests will not be processed.",
            "zh": "若無部門主管的正式適當授權，支出請款申請將不予受理。"
        },
        "mnemonic": "propr- (自己的/合宜的) -> 適當合規的。",
        "collocations": ["proper authorization", "proper maintenance"],
        "roots": ["propr- 專屬/合適"]
    }
}
