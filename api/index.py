# v7.34 追加：新增獨立「🔋 底量超頂量」觀察分頁（觀察名單，不是買訊）；支撐壓力地圖另列未回補轉倉價差的近月連續大波段黃金切割（僅參考，不改計分）。
# v7.34（支撐壓力匯聚引擎＋方向判斷＋天地單劇本）：
#   (A) 後端 /api/futures-light 新增 sr_zones 欄位：整合當盤江波圖、多週期江波圖（5日／10日／近月，ref＝區間前一日收盤）、
#       前盤／前日高低點、三尺度黃金切割（15分短波段／60分中波段／近月20～30日大波段，含 0.382/0.5/0.618 與 1.0/1.382 延伸）、
#       15分／60分前波轉折高低點、60/30/15/5分 22T 布林、60分 240T/120T 與 5分 240T、日均線／多空線、百點整數關卡（低權重）；
#       上下方分開聚類並採同系統遞減計權＋跨系統匯聚加分，輸出前 3 大壓力區與前 3 大支撐區。
#   (B) 方向判斷與「今日天地單劇本」：結合 60分 240T、日均線 vs 多空線、15分中軌位置、價位區間位置、上軌下壓／下軌撐起、
#       趨勢盤／盤整盤判定，輸出偏多／偏空／盤整區間、主劇本與次劇本（含預掛對向匯聚區停利「空氣單」）、不做條件（兩關中間不做、一天一單、連假前收盤前平倉）。
#   (C) 前端「布林期貨多空燈」分頁最上方升級為「🎯 今日天地單劇本」＋「🗺️ 支撐壓力地圖（垂直價位梯，各區可展開看組成線條）」，
#       並保留江波圖關卡與日均線區塊；PDF 單頁報告同步納入劇本與價位梯。v7.34 已完整包含 v7.30～v7.33。
# v7.33（邏輯健檢＋族群代表股精選＋統一大盤燈號倉位）：
#   (A1) 統一大盤燈號與建議倉位規則：前端新增 unifiedMktLight(M)，後端新增 _unified_market_light(ix_act, dc20_state, ema20, ema60)；
#        寶塔買進／持有＋波段偏多 → 🟢 60%～80%；寶塔買進／持有＋波段偏空／非偏多 → 🟡 30%～50%（偏向下緣）；寶塔空手 → 🟡 15%～30%；寶塔賣出 → 🟠 10%～20%。
#        同步修正「今日決策」第 1 關 decLight()、第 3 關 decItem()（修復大盤偏弱時誤把過熱／等回踩標為「買」的錯誤）、renderDecide() 橫幅文案、.dec-light.w 樣式、「精選3+5」大盤濾網與 r.slot、以及 RS 雷達 posBadge。
#   (A2) 族群排行樣本門檻與官方產業合併：主流／弱勢判定須 n ≥ 3；n < 3 照常列出（不刪股票），改標「樣本不足」並做小樣本分數收斂，排在有效族群之後且不進今日決策主流／放空池；
#        官方產業名稱保守合併至既有自選族群（資訊服務業→資訊服務股、生技醫療業→生技股）。
#   (B)  「二、族群排行」每個族群下方直接列出代表個股（主流／偏多列最強 1～3 檔多方、弱勢列最弱 1～3 檔、中性列最強 1～2 檔觀察），含收盤、漲跌%、RS20、距MA20%、寶塔狀態、標籤與進場／目標／停損；
#        「三、精選表」改為依「二、族群排行」順序分組排列（樣本不足／未分類置於文末「單兵／其他」），不刪除任何一檔；「今日決策」第 2 關每個主流族群下方同步顯示第 1 強代表股。
#   (C)  修正「精選3+5」殘留之舊版 5 筆名額／寧缺勿濫文案與 RS 雷達舊版規則文案；v7.33 已完整包含 v7.30 PDF 按鈕、v7.31 日均線實務說明、v7.32 今日操作結論與江波圖。
# v7.32 追加（12/31 夜盤規則，已核准）：今日操作結論加入壓力區試單空／支撐區試單多與布林進出場規則：
#   燈號 🔴 波段多頭時，不再因為燈號而禁止放空；壓力區試單空可用小倉（約 1/3 倉）逆著燈號做，方向一致才用正常倉位。做多在支撐區對稱。
#   (R6) 壓力區試單空：區間＝min(15分 22T 上軌, 江波圖 +0.5D) ～ 江波圖 +1D（現價仍在 +1D 之下）；(R10) 先掛單在壓力區等，不等跌破才追。
#        停損＝+1D 上方一個緩衝，若上影高點更高則放在上影高點上方。鏡像：支撐區試單多＝max(15分 22T 下軌, −0.5D) ～ −1D，停損在 −1D 下方。
#   (R7) 上軌下壓：最近一根已收完的 15分或 5分 K，最高價突破該週期 22T 上軌、收盤回到上軌之下；目標先看 15分中軌，再看 15分下軌。鏡像：下軌撐起。
#   (R8) 分批：空單之後價格站回 15分中軌先停利；多口時中軌先出一半，其餘看 15分下軌。多單對稱。
#   (R9) 只有在壓力區內進場的空單，且 30分、60分下軌開口（帶寬擴大且下軌下彎）時，才留單看 30分、60分下軌。多單對稱看上軌。
#   (R11) 15分下軌跌破後，下一個目標換到 30分下軌，再來是 60分下軌。多單對稱。
#   後端新增 tf_detail（60／30／15／5 分：最近已收完 K 棒的高低收與當時 22T 上下軌、上下軌前一根值、帶寬是否擴大）與 m30_22t；
#   30分 K 由 5分 K 每 6 根合成。既有 timeframes 陣列、燈號與其他欄位不變；舊盤後快照沒有 tf_detail 時，以上規則只顯示可由江波圖算出的部分。
# v7.32：布林期貨多空燈新增「🎯 今日操作結論」與網頁版「🌊 江波圖關卡」，並加入 5分 240T 回測觀察：
#   (1) 今日操作結論：放在分頁最上方，由前端綜合四層已載入資料（多空燈 FL，含盤後快照；日均線 AV 目前選擇的夜盤／日盤）自動產生一句結論＋方向／倉位、進場區、停損、停利（分批）、什麼情況不做：
#       ① 60分 240T 燈號決定做哪一邊（🔴 多頭只做多拉回、🟢 偏空只空反彈、🟡 中性倉位減半並看 120T／240T）；
#       ② 當盤日均線 vs 多空線與燈號同向＝正常倉位，不一致＝不開新倉並寫出要等站回／跌回的日均線價位；
#       ③ 15分是否在 22T 中軌之上／下、5分寶塔紅／黑作為進場確認；④ 硬停損用日均線 ± 緩衝，波段最後防線用 60分 120T，停利到下一個江波圖關卡先出一半、其餘以 15分中軌移動停損。
#       乖離大時明確寫不追與等待的關卡；進場只在江波圖關卡 ± 緩衝內，兩關之間不進場。PDF 最上方同步加入此結論。
#   (2) 江波圖關卡：網頁新增表格（公式與 PDF 相同：D＝本盤高點或低點距多空線較遠的距離；+1D／+0.5D／多空線／−0.5D／−1D），標出現價位於哪兩關之間、上方與下方最近關卡，並附「一關一關看」規則。
#   (3) 5分 240T：後端 /api/futures-light 新增 m5_240 欄位（5分 K 240 根均線與方向，需至少 245 根）；走平時顯示「5分 240T（X）走平：價格常回測這條線」，距離合理時列入操作結論參考。舊盤後快照沒有此欄位時不顯示，按重新計算後才有。
#       既有燈號判定、日均線狀態、JSON 既有欄位與其他分頁完全不變。v7.32 已包含 v7.30 PDF 按鈕與 v7.31 日均線實務說明。
# v7.31：「📏 日均線 vs 多空線」說明改為依當盤實際數字撰寫，並著重實務操作：
#   (1) 說明（explain）：寫出價格比日均線高／低多少、日均線比多空線高／低多少、日均線方向與近 5 根變化、本盤最高／最低與時間，
#       並以乖離百分比判斷力道（|價格−日均線|÷價格 ≥ 0.6% 為「乖離大」、0.2～0.6% 為「乖離正常」、< 0.2% 為「貼近日均線」），
#       例如價格遠低於下彎的日均線＝空方強勢但不追空；同一狀態的日盤與夜盤會因數字不同而顯示不同內容。
#   (2) 建議（action）：給出具體價位——空方狀態：反彈到日均線附近（日均線−緩衝～日均線）站不回才空、停損、第一目標本盤低點與延伸目標、
#       做多條件（站回日均線且日均線翻揚，或收復多空線）、手上多單先出場或減碼；多方狀態對稱；警戒／回檔狀態給出不開新倉與轉強轉弱的分界價。
#       緩衝＝max(價格 0.1%, 3 個跳動點)，依跳動點取整（台指期 1 點、0050 期貨 0.05 元）。已收盤的盤改寫為「本盤已收盤…下一盤參考」。
#       有日均線穿越紀錄時，附上穿越時間與當時價格。
#   (3) 每一盤新增 stretch（乖離標籤）、stretch_pct、buffer、plan（操作步驟清單）欄位；既有欄位、狀態判定、emoji、顏色與門檻完全不變。
#       v7.30 的「📄 存成 PDF」按鈕保留，PDF 會直接帶入新的說明與建議。
# v7.30：布林期貨多空燈新增「📄 存成 PDF」按鈕：純前端將目前畫面資料整理成 A4 單頁報告並開啟列印，可另存 PDF；
#   不新增後端路由或相依套件，原有燈號判定、訊號算法與門檻完全不變。
# v7.29：改名 ＋ 修正「Too Many Requests」讀取失敗：
#   (1) 改名：網站上所有使用者看得到的名稱改為中性措辭——「🚦 布林期貨多空燈」、「📐 22T 布林」、「🧭 分時雷達」、「📏 日均線 vs 多空線」；
#       前端顯示版本號改為 v7.29。程式內部變數名、函式名、API 路徑、JSON key、localStorage key 一律不變。
#   (2) 修正讀取失敗：前端新增共用安全讀取 safeJson／safeJsonResponse（包裝 window.fetch，所有 fetch 自動套用）：
#       遇到純文字回應（如「Too Many Requests」）或 HTTP 429／5xx 時，不再丟出 JSON 解析錯誤，改以白話顯示
#       「資料計算中或伺服器忙碌，x 秒後自動重試」，GET 以 5→10→20 秒退避重試最多 3 次；輪詢間隔一律至少 3 秒（日均線 2 秒改 4 秒）。
#   (3) 後端向期交所下載逐筆檔遇到 429／5xx 時，依 Retry-After 或 3→6→12→24 秒等待後重試（最多 5 次），不會讓整個任務失敗；
#       逐筆檔之間至少間隔 0.4 秒，降低被期交所限流的機會。
#   (4) 布林期貨多空燈冷啟動時，若盤後快照已有 futures-light 的 MTX／TMF／NYF，先直接顯示快照，不必等期交所歷史逐筆檔下載完成。
#   v7.28 的盤後快照與官方整批收盤資料、所有訊號算法與門檻完全不變。
# v7.28：全面加速版（盤後預算快照 ＋ 官方整批收盤資料）：
#   (1) 盤後預算快照：搭配 GitHub Actions（.github/workflows/snapshot.yml，週一～五 14:10／19:30 台北時間自動執行），
#       預先算好大盤（/api/market-calc）、全市場買訊總表（/api/market-buy-table）、RS 雷達（/api/rs-radar）、
#       跌深反彈（/api/rebound-radar）、族群點火（/api/ignition-radar）、雙腳候選（/api/double-bottom）、
#       姍姊期貨多空燈（/api/futures-light），存成 JSON 推到獨立 snapshots 分支（不觸發 Render 重部署）。
#       網站冷啟動或快取比快照舊時，直接讀 GitHub raw 快照，幾秒內回應並標示「📦 盤後快照，產生時間 xx:xx（台北時間）」；
#       讀快照設短逾時，失敗自動退回原本即時計算；按「🔄 重新計算／↻ 重新掃描」或 ?refresh=1 仍可強制即時重算。
#       同時將計算結果與快照寫入本機 /tmp 快取檔，同容器重啟可沿用。
#   (2) 官方整批收盤資料：透過證交所 MI_INDEX／STOCK_DAY_ALL 與櫃買中心上櫃每日收盤行情一次抓完上市櫃全市場當日 OHLCV，
#       自動補齊或覆蓋個股當日 K 棒；yfinance 僅用於歷史資料與備援。所有既定訊號算法與門檻（寶塔、10MA、RS、布林、v7.26 三道關卡）完全不變。
# v7.27：「🚦 姍姊期貨多空燈」分頁新增姍姊「📏 日均線 vs 多空線」獨立一列（唯讀 GET /api/futures-avgline，支援 ?symbol=MTX|TMF|NYF、?session=night|day、?asof=YYYY-MM-DD HH:MM）：
#        多空線＝該盤參考價（日盤＝前一交易日結算價；夜盤＝當日日盤結算價，與 mis CRefPrice 相同）；日均線＝開盤以來成交量加權平均價（VWAP）。
#        四狀態：🟢盤中偏多／🟡警戒／🔴主導權轉空／🟢主導權轉多，附白話說明、建議動作、穿越時間與價格、穿越後高低點，並畫出走勢圖（價格、日均線、多空線）。
#        當日盤用 mis.taifex 1 分K，歷史盤用期交所逐筆檔；背景執行緒計算＋快取，不拖慢原多空燈。原 60分 240T／120T 燈號判定與其他功能完全不變。
# 天天STOCK - 即時追蹤 + 每日戰報整合版（後端與原 GA Stock v8 相同）
# v7.26：「去蕪存菁、化繁為簡、大賺小賠」全面限制刪減版（20 項盤點全數落地）：
#   - 進場核心門檻只留三條：① 寶塔翻紅（收盤突破前2日高，沿用 calc_signal）或「持有」 ② 收盤站上 10MA ③ 基本流動性（今日成交值 ≥ 3,000 萬或 20 日均 ≥ 3,000 萬）。
#   - 新增首要分頁「✅ 全市場買訊總表」（GET /api/market-buy-table，背景掃描＋30分鐘快取＋支援 ?asof=YYYY-MM-DD 重播），列出全市場符合三條門檻全部個股（不限檔數），含主流#／單兵突破／過熱／自選／跌深反彈標籤、隔日觸發價與 10MA／−7% 較近停損；提供篩選按鈕（全部／主流／首日突破／跌深反彈／自選／過熱）與排序（首日突破優先）。
#   - 今日決策整合全市場買訊總表、不再因大盤偏弱將多方判「避」或摺疊，改標「大盤偏弱：小倉（建議倉位）」並取消 5 列上限。
#   - RS 雷達取消 340 檔上限與前 5 強／每族 3 檔／熱度 20 族上限，流動性降為 3,000 萬，多頭條件改為三條核心門檻（創 20 日高改標籤），DC20 翻空改標示建議倉位，逆勢試單通道取消僅看第 1 名與過熱排除，跌深反彈候選永不列空方。
#   - 精選 3+5 取消僅取前 2 主流、≥4 檔門檻、短線／波段多層預篩、風報比／停損排除、檔數上限與舊資料日刪除（改標「資料較舊」）。
#   - 族群點火改為個股點火即列（量比 ≥2x 與族群同步皆改為標籤，取消每族前 3 上限）；跌深反彈取消僅限前主流與 2 億門檻（降為 3,000 萬）；儀表板精選取消排除與 5 檔上限；雙腳候選擴至全市場 ≥3,000 萬；姍姊布林預設顯示全部。
# v7.25：新增兩大實戰內化模組（唯讀 GET API＋前端分頁，不改動其他既有邏輯與門檻）：
#   (A)「🚦 姍姊期貨多空燈」（GET /api/futures-light，支援 ?symbol=MTX|TMF|NYF 與 ?asof=YYYY-MM-DD HH:MM）：
#       沿用期交所近月日夜盤連續 K 線，計算 60分 240T（對照前5根判讀翻揚／走平／下彎）與 120T 防守／壓力位，
#       並輸出 60分／15分／5分 22T 布林（上中下軌、中軌方向、開口擴大／收斂）＋ KD 9/3/3 ＋ TOWER 寶塔線與各週期一行判讀。
#   (B)「🔥 族群同步點火雷達」（GET /api/ignition-radar，支援 ?asof=YYYY-MM-DD 歷史重播，背景執行緒＋30分鐘快取）：
#       全市場動態掃描（16大細分主題＋官方產業別），不要求創20日新高，提早捕捉起漲：
#       個股點火＝漲幅≥+3%、量≥5日均量(不含當日)2倍、收盤站上10MA、成交值≥3,000萬；
#       族群點火＝同族≥3檔或達可交易檔數30%（且≥2檔），標註「🔥 首日點火」或「連續點火 N 日」，
#       列出前3強與隔日試單觸發價（當日高）、停損（當日低與-7%取較近）、小倉3～5%。
# v7.24：新增「🔄 空頭跌深反彈・前主流回歸通道」分頁與唯讀 GET /api/rebound-radar（背景執行緒＋30分鐘快取，不撞 Render 30s 逾時）：
#        全市場動態掃描前主流族群（PCB/CCL/ABF、記憶體、AI伺服器、散熱、光通訊CPO、半導體設備CoWoS，並動態納入近 120 日曾進 RS 前 2 之細分主題），
#        候選門檻為 20 日均成交值 ≥ 2 億且距 60 日最高收盤 ≥ 20%（PCB 必掃名單 29 檔一律納入並標示達標狀態），不套用 RS／20日新高／10MA 翻揚濾網；
#        新增跌深等級（極深：距60日高≥50%且MA20乖離≤−15%；深跌：距60日高≥30%且MA20乖離≤−10%；其餘一般回檔）、MA20／MA60 乖離%、大盤反彈四條件觸發燈與大盤跌深區背景燈（距60日高≥10%）；
#        同步於 RS 雷達與「今日決策」防呆：跌深反彈候選（含全部 PCB 必掃名單）不再被列為「避開」或空頭放空／破底警戒；其餘既有交易邏輯與門檻完全不變
# v7.23：在「📐 姍姊布林」分頁上半部新增「🧭 姍姊分時雷達」與唯讀 GET /api/shan-intraday（小台／微台／0050期近全、加權、0050，並支援自訂台股／ETF 代號，前端 localStorage 保存）：大週期定位（30分240T、60分60T/120T/240T 斜率、60分22T 中軌、日線5T 乖離）、5分K 雷達（60T/120T/240T、120撞240、黃金切割與 5分240T 重疊、爆量承接針）、四週期 22T 布林＋9KD、收K站穩確認、區間／趨勢盤、夜盤參考標註、一句話結論與點位階梯；期貨歷史以背景執行緒逐檔串流處理期交所逐筆檔並疊加 mis.taifex 當日 1 分K；原姍姊布林下半部與所有既有交易邏輯完全不變
# v7.22：新增兩個內建主流分頁「🧩 軟體-系統整合」（5212 凌網、6898 程曦資訊、7823 奧義賽博-KY創、6697 東捷資訊、7547 碩網、6902 GOGOLOOK）與「📡 電子中游-網通」（5388 中磊、5353 台林、3596 智易、3704 合勤控、6263 普萊德、3558 神準），以唯讀 GET /api/batch 載入原本的訊號卡，不寫雲端自選群組；RS 主流多空雷達「資服資安」主題補齊上述 6 檔資服股，並新增「網通」主題收錄上述 6 檔網通股；其他交易邏輯完全不變
# v7.21：補齊「🎯 RS 主流多空雷達」16 大細分主題中 'PCB/CCL/ABF' 清單（16→29 檔），新增 2316 楠梓電、3715 定穎投控、8155 博智、2355 敬鵬、8039 台虹、6153 嘉聯益、5349 先豐、6278 台表科、5469 瀚宇博、5439 高技、4927 泰鼎-KY、6672 騰輝電子-KY、8021 尖點，避免中小型 PCB 起爆股被歸到官方大類「電子零組件業」而看不出 PCB 族群發動；100% 保留 v7.20 逆勢試單通道與所有既有功能
# v7.20：新增「⚡ 空頭期・逆勢最強主流小倉試單通道」（依使用者 2026-12-22 拍板，免回測直接納入）：大盤非多頭（regime != bull）時，若多頭 #1 主流族群 ≥2 檔創 20 日新高且均 RS ≥ +25%，開放小倉 15%～20% 切入該族「距 MA20 ≤ 15%」的前 1～2 強；緊防守＝收盤跌破 10MA 或 −7% 硬停損取較近者；龍頭皆過熱（>15%）則列出前 1～2 強的 10MA／「持有＋收跌」低接參考價。/api/rs-radar 新增 counter_trend_probe 與個股 ma10 欄位，RS 雷達頁在非多頭時顯示試單通道區塊；100% 保留 v7.19 族群點擊展開與所有既有功能
# v7.19：「🎯 RS 主流多空雷達」族群標籤與 Top-2 主流／重災族群卡片改為可點擊（電腦點擊＋手機觸控），點開即在下方展開該族群「全部」個股明細表（收盤價、漲跌、RS、量比、出場防守、距高／低點等，沿用 renderRsTable）；後端 breakout/breakdown_sectors 與 leading_*_themes 新增 stocks 完整清單（多頭 RS 由大到小、空頭由小到大），族群熱度顯示上限由 8 個提高到 20 個；100% 保留 v7.18 與所有既有功能
# v7.18：「🎯 RS 主流多空雷達」升級 D 版主流歸納引擎（7年163檔零後見之明回測 +4,579.7%、CAGR +73.8%、連7年正報酬）：16大細分主題＋官方35產業動態補齊、低量點火放寬（20日均量≥5,000萬 OR 今日≥1億，以未還原真實成交額計算）、先歸納 Top-2 主流／重災族群（≥2檔創高／破底且平均RS前2）再從主流內優先挑前5強（每族上限3檔），並標註「🆕 首日突破／破底」與「距 MA20 風險區間（≤12%起漲區／>20%等拉回）」；100% 保留 v7.17 背景掃描與所有既有功能
# v7.17：「🎯 RS 主流多空雷達」修復 Render 30 秒逾時 502——/api/rs-radar 改為背景執行緒掃描＋狀態機（前端輪詢 < 50ms 回應並顯示進度條），日線改 45 檔一小批循序下載（threads=4）並即時釋放記憶體，快取 30 分鐘；v7.16 全市場動態掃描與所有功能完全保留
# v7.16：「🎯 RS 主流多空雷達」升級為全市場動態掃描（自動抓取證交所＋櫃買中心全市場 ~1,992 檔、35 個官方產業，動態鎖定成交值前 250 名＋漲跌幅前 50 名，絕不寫死名單；新增創 20 日新高／爆量破 20 日低熱門族群統計，官方行情失敗時自動備援 108 檔池）
# v7.15：新增「🎯 RS 主流多空雷達」分頁與唯讀 /api/rs-radar（6年跨產業108檔零後見之明回測3條骨幹：大盤 DC20＋EMA20/60 三態開關、多頭創20日新高 RS 前5強＋MA20 出場、空頭爆量1.5x破20日低 RS 最弱前5弱＋20日高/+8%停損，15分鐘快取）；自選股上方強化可點擊 KPI 篩選卡「持有＋收跌（多頭未壞・拉回低接觀察）」「空手＋收漲（空手反彈觀察）」
# v7.14：「今日決策」第 1 關改直接依大盤日線寶塔／收盤價訊號（買進・持有＝綠燈可做多；賣出・空手＝紅燈），
#        不再因波段方向偏空把寶塔買進／持有蓋成「觀望」；今日決策頁不再顯示「觀望」
# v7.13：新增「📐 姍姊布林」分頁（22T 布林可量化決策流程：中軌順勢多／下軌天地單候選／綜合評分0–100；防守均線、距下軌、5日量能、評分門檻可即時切換）；
#        /api/batch 只新增欄位 bb22_mid/up/lo、bb22_mid_dir、above_bb22_mid、dist_bb22_lo_pct、bb22_pct、ma5d/ma10d(+_dir)、open_price、chg_pct、vol_ratio_5d、shan_*；原有欄位與訊號完全不變
# v7.12：修正「今日漲幅前50／跌幅前50」上市資料停在前一天——上市改以證交所 MI_INDEX 為主要來源（備援 STOCK_DAY_ALL 開放資料，最後才用 OpenAPI STOCK_DAY_ALL）；
#        上市資料日比上櫃舊時自動改試其他來源；快取中上市較舊時不沿用；「↻ 重新整理」（refresh=1）維持繞過快取
# v7.11：全站可讀性改善（顏色加深、字略放大、徽章改飽和底色、雙腳灰列不再半透明）；新增首頁「今日決策」（三關：大盤能不能做多／錢在哪個族群／這檔能不能買，
#        只重新排列既有大盤計算與精選3+5 結果，不改評分、訊號）；底部導覽改為 今日決策｜大盤｜自選｜更多，其餘分頁收進「更多」（沒有刪除任何功能）
# v7.10：新增「雙腳候選清單」分頁（/api/double-bottom：W底頸線突破版，回測定義；只在大盤波段方向＝偏多時亮買點，其餘只列觀察）；
#        個股卡片與自選群組新增資訊標籤「持有收跌」「空手收漲」＋快速篩選（只是資訊，不改評分、不改訊號、不改精選）
# v7.9：「大盤」分頁改由伺服器自動計算（移植大盤分析 V3／V1.2.1：雙溫度計／止穩／極值偵測／降溫路徑／收盤價買賣訊號，
#       新增唯讀 /api/market-calc，快取12分鐘）；證交所官方收盤＋成交金額校正 Yahoo 缺日／幽靈K棒；不用再跑 Colab、不用複製貼上
# v7.8：新增「今日漲幅前50」「今日跌幅前50」（全市場上市＋上櫃普通股，官方盤後快照 /api/movers、/api/industry）
#       與「精選 3+5」分頁（主流族群→短線3、波段5，多空都列；結構停損≤12%、風報比≥2、每筆風險2%、同時最多5筆/總風險≤10%）
# v4.3：修正 Yahoo「幽靈佔位K棒」——Yahoo 對尚未更新/休市的最新交易日，會塞一根
#       成交量0、開高低收全等於前日收盤的假K棒 → 從尾端剔除，漲跌不再誤顯示 0%
# v4.2：修正除息日顯示——昨日收/前日收/漲跌/均線改用「原始收盤價」（與看盤軟體一致），
#       買賣訊號仍用「還原權息價」計算（除息缺口不會誤觸賣出訊號）
# v4.1：修正 Yahoo 幽靈K棒（重複/週末日K）造成漲跌 0%、昨日收錯誤的問題
# v4：大盤分頁新增「📌 收盤價買賣訊號」卡（讀大盤分析 V1.2+ JSON 的「收盤價訊號」欄位，
#     大字顯示 空手/買進/持有/賣出 + 天數 + 明日關卡價；舊版大盤 JSON 沒有此欄位則自動不顯示）
from flask import Flask, request, jsonify
from flask_cors import CORS
import yfinance as yf
import pandas as pd
import numpy as np
import time

app = Flask(__name__)
CORS(app)
try:
    app.json.ensure_ascii = False  # API 輸出直接顯示中文，不轉 \\uXXXX 編碼
except Exception:
    pass

@app.after_request
def _no_cache(resp):
    # 所有回應（含網頁本身）一律不快取：
    # 部署新版後，瀏覽器重新整理保證拿到最新程式，不會再跑舊版
    resp.headers['Cache-Control'] = 'no-store'
    return resp


# ════════ v7.28：盤後預算快照 ＋ /tmp 磁碟快取 ＋ 官方整批收盤 OHLCV 引擎 ════════
import os as _v28_os
import json as _v28_json
import tempfile as _v28_tmp
import threading as _v28_threading
import re as _v28_re
import csv as _v28_csv
import io as _v28_io
import requests as _v28_req
from concurrent.futures import ThreadPoolExecutor as _v28_TPE

_SNAP_BASE_URL = _v28_os.environ.get(
    'SNAPSHOT_BASE_URL',
    'https://raw.githubusercontent.com/dog871118/ga-stock/snapshots'
).rstrip('/')
_SNAP_TMP_DIR = _v28_os.path.join(_v28_tmp.gettempdir(), 'tiantian_v728_cache')
_SNAP_MANIFEST_TTL = 180   # 每 3 分鐘檢查一次 manifest.json 是否有更新快照
_SNAP_MANIFEST_CACHE = {'t': 0.0, 'data': None}
_SNAP_LOCK = _v28_threading.Lock()
_SNAP_UA = {'User-Agent': 'Mozilla/5.0 (compatible; TianTianStock/7.28)'}


def _snap_disabled():
    return _v28_os.environ.get('SNAPSHOT_DISABLE', '').strip() in ('1', 'true', 'yes')


def _snap_ensure_dir():
    try:
        _v28_os.makedirs(_SNAP_TMP_DIR, exist_ok=True)
    except Exception:
        pass


def _snap_disk_path(key):
    safe = _v28_re.sub(r'[^A-Za-z0-9_.-]+', '_', str(key))
    return _v28_os.path.join(_SNAP_TMP_DIR, safe + '.json')


def _snap_read_disk(key, max_age=86400):
    try:
        p = _snap_disk_path(key)
        if not _v28_os.path.exists(p):
            return None
        with open(p, 'r', encoding='utf-8') as f:
            obj = _v28_json.load(f)
        ts = float(obj.get('t') or 0.0)
        if ts <= 0 or (time.time() - ts) > max_age:
            return None
        data = obj.get('data')
        if not isinstance(data, dict):
            return None
        return {'t': ts, 'data': data, 'meta': obj.get('meta') or {}}
    except Exception:
        return None


def _snap_write_disk(key, data, meta=None, ts=None):
    try:
        _snap_ensure_dir()
        p = _snap_disk_path(key)
        tmp_p = p + '.tmp'
        payload = {'t': float(ts if ts is not None else time.time()), 'data': data, 'meta': meta or {}}
        with open(tmp_p, 'w', encoding='utf-8') as f:
            _v28_json.dump(payload, f, ensure_ascii=False)
        _v28_os.replace(tmp_p, p)
    except Exception:
        pass


def _snap_format_label(meta):
    if not isinstance(meta, dict) or meta.get('live'):
        return ''
    hhmm = str(meta.get('hhmm') or '').strip()
    gen = str(meta.get('generated_at_tw') or '').strip()
    if not hhmm and len(gen) >= 16:
        hhmm = gen[11:16]
    if hhmm:
        return f'📦 盤後快照，產生時間 {hhmm}（台北時間）'
    if gen:
        return f'📦 盤後快照，產生時間 {gen}（台北時間）'
    return '📦 盤後快照'


def _snap_get_manifest(force=False):
    if _snap_disabled():
        return None
    now = time.time()
    with _SNAP_LOCK:
        if (not force) and _SNAP_MANIFEST_CACHE['data'] is not None and (now - _SNAP_MANIFEST_CACHE['t'] < _SNAP_MANIFEST_TTL):
            return _SNAP_MANIFEST_CACHE['data']
    try:
        base = _v28_os.environ.get('SNAPSHOT_BASE_URL', _SNAP_BASE_URL).rstrip('/')
        r = _v28_req.get(f'{base}/manifest.json', headers=_SNAP_UA, timeout=4)
        if r.status_code == 200:
            m = r.json()
            if isinstance(m, dict) and isinstance(m.get('files'), dict):
                with _SNAP_LOCK:
                    _SNAP_MANIFEST_CACHE['t'] = time.time()
                    _SNAP_MANIFEST_CACHE['data'] = m
                return m
    except Exception:
        pass
    with _SNAP_LOCK:
        if _SNAP_MANIFEST_CACHE['data'] is not None and (time.time() - _SNAP_MANIFEST_CACHE['t'] < 1800):
            return _SNAP_MANIFEST_CACHE['data']
    return None


def _snap_tag_payload(data, meta):
    out = dict(data)
    lbl = _snap_format_label(meta)
    out['from_snapshot'] = True
    out['snapshot_time'] = (meta or {}).get('generated_at_tw') or ''
    out['snapshot_label'] = lbl
    if isinstance(out.get('stats'), dict):
        s2 = dict(out['stats'])
        s2['from_snapshot'] = True
        s2['snapshot_label'] = lbl
        out['stats'] = s2
    return out


def _snap_try_load(key, mem_ts=0.0, max_age=86400):
    """嘗試從 GitHub snapshots 分支讀取比 mem_ts 新的快照；失敗時若 mem_ts==0 則退回 /tmp 磁碟快取。
    回傳 (payload_dict, snap_ts, meta_dict) 或 (None, 0.0, None)。"""
    if _snap_disabled():
        return None, 0.0, None
    try:
        manifest = _snap_get_manifest()
        if manifest:
            info = (manifest.get('files') or {}).get(key)
            if isinstance(info, dict):
                snap_ts = float(info.get('generated_at_ts') or manifest.get('generated_at_ts') or 0.0)
                fname = str(info.get('file') or f'{key}.json').strip()
                if snap_ts > float(mem_ts or 0.0) and (time.time() - snap_ts) <= max_age:
                    base = _v28_os.environ.get('SNAPSHOT_BASE_URL', _SNAP_BASE_URL).rstrip('/')
                    r = _v28_req.get(f'{base}/{fname}', headers=_SNAP_UA, timeout=6)
                    if r.status_code == 200:
                        payload = r.json()
                        if isinstance(payload, dict) and payload.get('ok'):
                            meta = {
                                'generated_at_ts': snap_ts,
                                'generated_at_tw': info.get('generated_at_tw') or manifest.get('generated_at_tw') or '',
                                'hhmm': info.get('hhmm') or manifest.get('hhmm') or '',
                                'file': fname,
                            }
                            tagged = _snap_tag_payload(payload, meta)
                            _snap_write_disk(key, tagged, meta=meta, ts=snap_ts)
                            return tagged, snap_ts, meta
    except Exception:
        pass
    if float(mem_ts or 0.0) <= 0.0:
        disk = _snap_read_disk(key, max_age=max_age)
        if disk and isinstance(disk.get('data'), dict) and disk['data'].get('ok'):
            return disk['data'], float(disk['t']), disk.get('meta') or {}
    return None, 0.0, None


def _snap_save_live(key, data):
    if isinstance(data, dict) and data.get('ok'):
        _snap_write_disk(key, data, meta={'live': True}, ts=time.time())


# ── v7.28 官方整批收盤 OHLCV（證交所 MI_INDEX／STOCK_DAY_ALL ＋ 櫃買中心每日收盤行情）──
_OFF_LOCK = _v28_threading.Lock()
_OFF_CACHE = {'t': 0.0, 'data': None}
_OFF_TTL = 900  # 15 分鐘快取


def _off_num(x):
    if x is None:
        return None
    s = str(x).replace(',', '').replace('+', '').strip()
    if s in ('', '--', '---', 'X', 'N/A', '除權', '除息', '除權息'):
        return None
    try:
        return float(s)
    except Exception:
        return None


def _off_roc(s):
    s = _v28_re.sub(r'[^0-9]', '', str(s or ''))
    if len(s) == 8 and s.startswith('20'):
        return f'{s[:4]}-{s[4:6]}-{s[6:8]}'
    if len(s) == 7:
        try:
            return f'{int(s[:3]) + 1911:04d}-{s[3:5]}-{s[5:7]}'
        except Exception:
            return ''
    return ''


def _off_twse_mi():
    try:
        r = _v28_req.get(
            'https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX',
            params={'response': 'json', 'type': 'ALLBUT0999'},
            headers=_SNAP_UA, timeout=15
        )
        j = r.json()
        dt = _off_roc(j.get('date'))
        tbl = next(t for t in j.get('tables', []) if '每日收盤行情' in str(t.get('title', '')))
        ix = {k.strip(): i for i, k in enumerate(tbl['fields'])}
        rows = {}
        for row in tbl['data']:
            code = str(row[ix['證券代號']]).strip()
            if not _v28_re.fullmatch(r'[0-9A-Za-z]{4,6}', code):
                continue
            c = _off_num(row[ix['收盤價']])
            if c is None or c <= 0:
                continue
            rows[code] = {
                'date': dt,
                'open': _off_num(row[ix['開盤價']]) or c,
                'high': _off_num(row[ix['最高價']]) or c,
                'low': _off_num(row[ix['最低價']]) or c,
                'close': c,
                'volume': _off_num(row[ix['成交股數']]) or 0.0,
                'market': '上市',
            }
        if rows and dt:
            return rows, dt, '證交所 MI_INDEX'
    except Exception:
        pass
    return {}, '', ''


def _off_twse_csv():
    try:
        r = _v28_req.get(
            'https://www.twse.com.tw/exchangeReport/STOCK_DAY_ALL',
            params={'response': 'open_data'},
            headers=_SNAP_UA, timeout=15
        )
        text = r.content.decode('utf-8-sig', errors='ignore')
        rows, dt = {}, ''
        for x in _v28_csv.DictReader(_v28_io.StringIO(text)):
            x = {str(k).strip(): v for k, v in x.items() if k is not None}
            code = str(x.get('證券代號', '')).strip()
            if not _v28_re.fullmatch(r'[0-9A-Za-z]{4,6}', code):
                continue
            c = _off_num(x.get('收盤價'))
            if c is None or c <= 0:
                continue
            dt = dt or _off_roc(x.get('日期'))
            rows[code] = {
                'date': dt,
                'open': _off_num(x.get('開盤價')) or c,
                'high': _off_num(x.get('最高價')) or c,
                'low': _off_num(x.get('最低價')) or c,
                'close': c,
                'volume': _off_num(x.get('成交股數')) or 0.0,
                'market': '上市',
            }
        if rows and dt:
            return rows, dt, '證交所 STOCK_DAY_ALL CSV'
    except Exception:
        pass
    return {}, '', ''


def _off_twse_openapi():
    try:
        r = _v28_req.get('https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL', headers=_SNAP_UA, timeout=12)
        rows, dt = {}, ''
        for x in r.json():
            code = str(x.get('Code', '')).strip()
            if not _v28_re.fullmatch(r'[0-9A-Za-z]{4,6}', code):
                continue
            c = _off_num(x.get('ClosingPrice'))
            if c is None or c <= 0:
                continue
            dt = dt or _off_roc(x.get('Date'))
            rows[code] = {
                'date': dt,
                'open': _off_num(x.get('OpeningPrice')) or c,
                'high': _off_num(x.get('HighestPrice')) or c,
                'low': _off_num(x.get('LowestPrice')) or c,
                'close': c,
                'volume': _off_num(x.get('TradeVolume')) or 0.0,
                'market': '上市',
            }
        if rows and dt:
            return rows, dt, '證交所 OpenAPI'
    except Exception:
        pass
    return {}, '', ''


def _off_tpex():
    try:
        r = _v28_req.get(
            'https://www.tpex.org.tw/web/stock/aftertrading/otc_quotes_no1430/stk_wn1430_result.php',
            params={'l': 'zh-tw', 'o': 'json', 'se': 'EW'},
            headers=_SNAP_UA, timeout=15
        )
        t = r.json()['tables'][0]
        ix = {str(k).strip(): i for i, k in enumerate(t['fields'])}
        dt = _off_roc(t.get('date'))
        rows = {}
        for row in t['data']:
            code = str(row[ix['代號']]).strip()
            if not _v28_re.fullmatch(r'[0-9A-Za-z]{4,6}', code):
                continue
            c = _off_num(row[ix['收盤']])
            if c is None or c <= 0:
                continue
            rows[code] = {
                'date': dt,
                'open': _off_num(row[ix['開盤']]) or c,
                'high': _off_num(row[ix['最高']]) or c,
                'low': _off_num(row[ix['最低']]) or c,
                'close': c,
                'volume': _off_num(row[ix['成交股數']]) or 0.0,
                'market': '上櫃',
            }
        if rows and dt:
            return rows, dt, '櫃買中心每日收盤'
    except Exception:
        pass
    try:
        r = _v28_req.get('https://www.tpex.org.tw/openapi/v1/tpex_mainboard_daily_close_quotes', headers=_SNAP_UA, timeout=18)
        rows, dt = {}, ''
        for x in r.json():
            code = str(x.get('SecuritiesCompanyCode', '')).strip()
            if not _v28_re.fullmatch(r'[0-9A-Za-z]{4,6}', code):
                continue
            c = _off_num(x.get('Close'))
            if c is None or c <= 0:
                continue
            dt = dt or _off_roc(x.get('Date'))
            rows[code] = {
                'date': dt,
                'open': _off_num(x.get('Open')) or c,
                'high': _off_num(x.get('High')) or c,
                'low': _off_num(x.get('Low')) or c,
                'close': c,
                'volume': _off_num(x.get('TradingShares')) or 0.0,
                'market': '上櫃',
            }
        if rows and dt:
            return rows, dt, '櫃買中心 OpenAPI'
    except Exception:
        pass
    return {}, '', ''


def _official_daily_ohlcv(force=False):
    """一次抓取上市＋上櫃全市場當日官方收盤 OHLCV（15 分鐘記憶體快取）。"""
    now = time.time()
    with _OFF_LOCK:
        if (not force) and _OFF_CACHE['data'] is not None and (now - _OFF_CACHE['t'] < _OFF_TTL):
            return _OFF_CACHE['data']
    with _v28_TPE(max_workers=2) as ex:
        f_tw = ex.submit(_off_twse_mi)
        f_tp = ex.submit(_off_tpex)
        tw, tp = f_tw.result(), f_tp.result()
    if (not tw[0]) or (tp[1] and tw[1] < tp[1]):
        for fn in (_off_twse_csv, _off_twse_openapi):
            alt = fn()
            if alt[0] and ((not tw[0]) or (alt[1] > tw[1])):
                tw = alt
            if tw[0] and (not tp[1] or tw[1] >= tp[1]):
                break
    rows = {}
    rows.update(tw[0])
    rows.update(tp[0])
    res = {
        'ok': bool(rows),
        'date_twse': tw[1],
        'date_tpex': tp[1],
        'src_twse': tw[2],
        'src_tpex': tp[2],
        'count': len(rows),
        'rows': rows,
    }
    if rows:
        with _OFF_LOCK:
            _OFF_CACHE['t'] = time.time()
            _OFF_CACHE['data'] = res
    return res


def _patch_df_with_official(df, code, off_map=None):
    """用官方整批收盤資料補上或覆蓋個股當日 K 棒（不改變欄位結構與既有訊號算法）。"""
    try:
        if df is None or len(df) == 0:
            return df
        c_key = str(code or '').split('.')[0].strip()
        if not c_key:
            return df
        om = off_map if off_map is not None else _official_daily_ohlcv(force=False)
        row = ((om or {}).get('rows') or {}).get(c_key)
        if not row or not row.get('date') or not row.get('close'):
            return df
        dt = pd.Timestamp(row['date'])
        out = df.copy()
        if isinstance(out.columns, pd.MultiIndex):
            out.columns = out.columns.get_level_values(0)
        try:
            idx = pd.to_datetime(out.index).tz_localize(None)
        except Exception:
            idx = pd.to_datetime(out.index)
        out.index = idx
        last_dt = out.index[-1]
        if dt < last_dt:
            return out
        vals = {
            'Open': float(row['open']),
            'High': float(row['high']),
            'Low': float(row['low']),
            'Close': float(row['close']),
            'Adj Close': float(row['close']),
            'RawClose': float(row['close']),
            'Volume': float(row['volume']),
        }
        if dt == last_dt:
            for col in out.columns:
                if col in vals:
                    out.loc[dt, col] = vals[col]
        else:
            new_row = {col: vals[col] for col in out.columns if col in vals}
            add_df = pd.DataFrame([new_row], index=[dt])
            out = pd.concat([out, add_df])
            out = out[~out.index.duplicated(keep='last')].sort_index()
        return out
    except Exception:
        return df

def calc_signal(close_series):
    if len(close_series) < 5:
        return '', '空手', 0

    status   = 'watching'
    buy_day  = None
    sell_day = None

    for i in range(2, len(close_series)):
        price      = float(close_series.iloc[i])
        prev2_high = float(close_series.iloc[i-2:i].max())
        prev2_low  = float(close_series.iloc[i-2:i].min())
        if status == 'watching':
            if price > prev2_high:
                status   = 'holding'
                buy_day  = i
                sell_day = None
        else:
            if price < prev2_low:
                status   = 'watching'
                sell_day = i
                buy_day  = None

    n          = len(close_series)
    price      = float(close_series.iloc[-1])
    prev2_high = float(close_series.iloc[-3:-1].max())
    prev2_low  = float(close_series.iloc[-3:-1].min())

    if status == 'holding':
        if price < prev2_low:
            signal, action = '', '賣出'
        elif buy_day == n - 1:
            signal, action = '', '買進'
        else:
            signal, action = '', '持有'
        hold_days = (n - 1) - buy_day if buy_day is not None else 0
    else:
        if sell_day == n - 1:
            signal, action = '', '賣出'
        elif price > prev2_high:
            signal, action = '', '買進'
        else:
            signal, action = '', '空手'
        hold_days = 0

    return signal, action, hold_days
_TICKER_CACHE = {}  # 代號 → 完整 ticker 快取（避免重複試探下載）

def resolve_ticker(stock_id):
    if stock_id.endswith(".TW") or stock_id.endswith(".TWO"):
        return stock_id
    if stock_id in _TICKER_CACHE:
        return _TICKER_CACHE[stock_id]
    # 優先用 twstock 判斷上市/上櫃（零下載、最快）
    try:
        if twstock and stock_id in twstock.codes:
            mkt = getattr(twstock.codes[stock_id], 'market', '')
            if '上櫃' in mkt:
                t = stock_id + ".TWO"
            else:
                t = stock_id + ".TW"
            _TICKER_CACHE[stock_id] = t
            return t
    except:
        pass
    # twstock 查不到才退回試探下載
    t = stock_id + ".TW"
    try:
        df = yf.download(t, period="5d", auto_adjust=True, progress=False)
        if not df.empty and len(df) >= 1:
            _TICKER_CACHE[stock_id] = t
            return t
    except:
        pass
    t = stock_id + ".TWO"
    _TICKER_CACHE[stock_id] = t
    return t


# ── JSON NaN 防呆：NaN/Inf 一律轉 None，避免前端「格式不對」──
import math as _math

def _clean(obj):
    if isinstance(obj, dict):
        return {k: _clean(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_clean(v) for v in obj]
    if isinstance(obj, float) and (_math.isnan(obj) or _math.isinf(obj)):
        return None
    return obj


# ════════ v7.13：姍姊布林（可量化決策流程；純資訊欄位，不改原本日線／週線訊號、評分、精選）════════
# 22T 布林＝22 日均線 ± 2 倍「母體標準差」（ddof=0），與 v7.3 起的 bb_up/bb_mid/bb_low 完全同一套算法（看盤軟體 BBAND 22,2）。
# 5 日量比 vol_ratio_5d＝今日量 ÷「前 5 日（不含今日）」均量——與既有 vol_ratio（今日量 ÷ 前 20 日均量、不含今日）同一種寫法。
def _shan_dir(a, b):
    try:
        if a is None or b is None or b == 0: return 'flat'
        r = (float(a) - float(b)) / abs(float(b))
        if r > 1e-6: return 'up'
        if r < -1e-6: return 'down'
        return 'flat'
    except Exception:
        return 'flat'

def shan_calc(close_d, open_s=None, vol_s=None, daily_action='', weekly_action='',
              ma5_dir=None, ma10_dir=None):
    """close_d：原始收盤價序列（已清理，最後一根＝最新交易日）；open_s／vol_s：同日期索引可對齊即可（缺值容錯）。
    回傳 dict，全部是新增欄位；資料不足時對應欄位為 None／False，不會丟例外。"""
    out = {'bb22_mid': None, 'bb22_up': None, 'bb22_lo': None, 'bb22_mid_dir': 'flat',
           'above_bb22_mid': False, 'dist_bb22_lo_pct': None, 'bb22_pct': None,
           'ma5d': None, 'ma10d': None, 'ma5d_dir': ma5_dir or 'flat', 'ma10d_dir': ma10_dir or 'flat',
           'open_price': None, 'chg_pct': None, 'vol_ratio_5d': None,
           'shan_checks': [], 'shan_score': None, 'shan_trend': False, 'shan_tiandi': False, 'shan_mode': ''}
    try:
        c = close_d.astype(float)
        n = len(c)
        if n < 6: return out
        price = float(c.iloc[-1]); prev = float(c.iloc[-2])
        out['chg_pct'] = round((price / prev - 1) * 100, 2) if prev else None
        ma5 = float(c.iloc[-5:].mean()); out['ma5d'] = round(ma5, 2)
        ma10 = float(c.iloc[-10:].mean()) if n >= 10 else None
        ma20 = float(c.iloc[-20:].mean()) if n >= 20 else None
        ma60 = float(c.iloc[-60:].mean()) if n >= 60 else None
        out['ma10d'] = round(ma10, 2) if ma10 is not None else None
        if ma5_dir is None:
            out['ma5d_dir'] = _shan_dir(ma5, float(c.iloc[-8:-3].mean())) if n >= 8 else 'flat'
        if ma10_dir is None and n >= 13:
            out['ma10d_dir'] = _shan_dir(ma10, float(c.iloc[-13:-3].mean()))
        # 今日開盤（缺值＝日K由60分K補上、沒有開盤價 → 用漲跌判斷收紅）
        op = None
        try:
            if open_s is not None:
                v = open_s.get(c.index[-1])
                if v is not None and not pd.isna(v) and float(v) > 0: op = float(v)
        except Exception:
            op = None
        out['open_price'] = round(op, 2) if op is not None else None
        # 5 日量比
        try:
            if vol_s is not None:
                va = vol_s.reindex(c.index).astype(float)
                vt = va.iloc[-1]; v5 = va.iloc[-6:-1]
                if not pd.isna(vt) and v5.notna().sum() == 5 and float(v5.mean()) > 0:
                    out['vol_ratio_5d'] = round(float(vt) / float(v5.mean()), 2)
        except Exception:
            pass
        # 22T 布林
        if n >= 23:
            w = c.iloc[-22:]; wy = c.iloc[-23:-1]
            mid = float(w.mean()); sd = float(w.std(ddof=0)); mid_y = float(wy.mean())
            up = mid + 2 * sd; lo = mid - 2 * sd
            out['bb22_mid'] = round(mid, 2); out['bb22_up'] = round(up, 2); out['bb22_lo'] = round(lo, 2)
            out['bb22_mid_dir'] = _shan_dir(mid, mid_y)
            out['above_bb22_mid'] = bool(price > mid)
            if lo > 0: out['dist_bb22_lo_pct'] = round((price - lo) / lo * 100, 2)
            if up > lo: out['bb22_pct'] = round((price - lo) / (up - lo) * 100, 0)
        else:
            return out
        dist = out['dist_bb22_lo_pct']; vr5 = out['vol_ratio_5d']; bbp = out['bb22_pct']
        red = (price >= op) if op is not None else ((out['chg_pct'] or 0) >= 0)
        checks = []
        # 1 布林中軌位置與方向
        p1 = (10 if out['above_bb22_mid'] else 0) + (10 if out['bb22_mid_dir'] == 'up' else 0)
        checks.append({'k': 'mid', 'name': '布林中軌位置與方向', 'pts': p1,
                       'note': ('站上22T中軌' if out['above_bb22_mid'] else '在22T中軌下') + '・中軌' + {'up': '向上', 'down': '向下', 'flat': '走平'}[out['bb22_mid_dir']]})
        # 2 關鍵均線防守（後端固定用 5MA；前端可切 10MA／20MA 重新計分）
        p2 = 20 if price > ma5 else 0
        checks.append({'k': 'ma', 'name': '關鍵均線防守(日5T)', 'pts': p2, 'note': '收盤' + ('>' if p2 else '≤') + '5MA ' + str(round(ma5, 2))})
        # 3 位置優勢：中軌～上軌之間且未過熱（22T %B ≤ 90），或距下軌 -2%～+3%（天地單候選區）
        zone_trend = out['above_bb22_mid'] and bbp is not None and bbp <= 90
        zone_lo = dist is not None and -2.0 <= dist <= 3.0
        p3 = 20 if (zone_trend or zone_lo) else 0
        checks.append({'k': 'pos', 'name': '位置優勢', 'pts': p3,
                       'note': '中軌～上軌間、未貼上軌' if zone_trend else ('接近22T下軌（天地單區）' if zone_lo else ('貼近／突破上軌，過熱' if (bbp is not None and bbp > 90) else '中軌下、離下軌仍遠'))})
        # 4 5 日量能
        p4 = 0 if vr5 is None else (20 if vr5 >= 1.2 else (10 if vr5 >= 1.0 else 0))
        checks.append({'k': 'vol', 'name': '5日量能', 'pts': p4, 'note': ('5日量比 ' + str(vr5) + '倍') if vr5 is not None else '無量能資料'})
        # 5 結構基本確認：站上月線且（日線持有／買進 或 均線多頭排列）→20；只站上月線或週線持有／買進→10
        da = daily_action or ''; wa = weekly_action or ''
        bull_stack = ma20 is not None and ma60 is not None and ma5 > ma20 > ma60
        above20 = ma20 is not None and price > ma20
        if above20 and (da in ('買進', '持有') or bull_stack): p5 = 20; n5 = '站上月線＋' + ('日線' + da if da in ('買進', '持有') else '均線多頭排列')
        elif above20 or wa in ('買進', '持有'): p5 = 10; n5 = '站上月線' if above20 else '週線' + wa
        else: p5 = 0; n5 = '月線下、日週線都沒持有'
        checks.append({'k': 'struct', 'name': '結構基本確認', 'pts': p5, 'note': n5})
        out['shan_checks'] = checks
        out['shan_score'] = int(p1 + p2 + p3 + p4 + p5)
        out['shan_trend'] = bool(out['above_bb22_mid'] and out['bb22_mid_dir'] == 'up' and price > ma5 and vr5 is not None and vr5 >= 1.2)
        out['shan_tiandi'] = bool(zone_lo and red)
        out['shan_mode'] = '中軌順勢多' if out['shan_trend'] else ('天地單候選' if out['shan_tiandi'] else '')
    except Exception:
        pass
    return out


def get_signals(stock_id):
    try:
        ticker = resolve_ticker(stock_id)
        # 一次下載一年日線：日線訊號與52週新高共用，減少下載次數
        df_d = yf.download(ticker, period="1y", auto_adjust=False, progress=False)
        if df_d.empty or len(df_d) < 5:
            return None
        df_d = _patch_df_with_official(df_d, stock_id)
        def _col_d(nm):
            try:
                if isinstance(df_d.columns, pd.MultiIndex):
                    return df_d[nm].iloc[:, 0].dropna()
                return df_d[nm].dropna()
            except Exception:
                return None
        close_d   = _col_d('Close')       # 原始收盤價：顯示/均線用（與看盤軟體相同）
        close_adj = _col_d('Adj Close')   # 還原權息價：算訊號用（除息日不誤觸賣出）
        if close_d is None or len(close_d) < 5:
            return None
        if close_adj is None or len(close_adj) < 5:
            close_adj = close_d

        # ── v4.3：剔除尾端「幽靈佔位K棒」──
        # Yahoo 對還沒更新（或休市）的最新交易日，常塞一根 成交量0、
        # 開=高=低=收=前日收盤 的假K棒 → 會造成漲跌 0%、昨日收錯誤、訊號天數歪掉
        try:
            vol_s  = _col_d('Volume')
            high_s = _col_d('High')
            low_s  = _col_d('Low')
            while len(close_d) >= 2:
                t = close_d.index[-1]
                v = vol_s.get(t) if vol_s is not None else None
                if v is None or pd.isna(v):
                    v = 0.0
                hi = high_s.get(t) if high_s is not None else None
                lo = low_s.get(t)  if low_s  is not None else None
                flat = (hi is not None and lo is not None
                        and not pd.isna(hi) and not pd.isna(lo)
                        and abs(float(hi) - float(lo)) < 1e-9)
                same_as_prev = abs(float(close_d.iloc[-1]) - float(close_d.iloc[-2])) < 1e-9
                if float(v) == 0 and flat and same_as_prev:
                    close_d = close_d.iloc[:-1]      # 假棒 → 剔除，再檢查新的最後一根
                else:
                    break
        except:
            pass
        # 台股週一~五 09:00~13:30為交易時間
        from datetime import datetime, date
        import pytz
        now_tw = datetime.now(pytz.timezone('Asia/Taipei'))
        today_tw = now_tw.date()
        is_trading = (now_tw.weekday() < 5) and (
            (now_tw.hour == 9 and now_tw.minute >= 0) or
            (9 < now_tw.hour < 13) or
            (now_tw.hour == 13 and now_tw.minute < 30)
        )

        # ── 60分K提前下載（一魚兩吃：補日線掉尾 + 算60分MA240）──
        c60 = None
        try:
            df60 = yf.download(ticker, period="60d", interval="60m", auto_adjust=True, progress=False)
            if not df60.empty:
                if isinstance(df60.columns, pd.MultiIndex):
                    c60 = df60['Close'].iloc[:, 0].dropna()
                else:
                    c60 = df60['Close'].dropna()
        except:
            pass

        # ── 日線掉尾自我修補 ──
        # Yahoo 在台灣時間午夜~清晨常暫時缺最後一個交易日的日K，
        # 用60分K各交易日最後一根的收盤價，把缺的日子補回來
        try:
            if c60 is not None and len(c60) > 0 and len(close_d) > 0:
                last_d_date = close_d.index[-1]
                if hasattr(last_d_date, 'date'):
                    last_d_date = last_d_date.date()
                day_last = {}
                for ts_, v in c60.items():
                    d_ = ts_.date() if hasattr(ts_, 'date') else ts_
                    day_last[d_] = float(v)
                for d_ in sorted(day_last.keys()):
                    if d_ <= last_d_date:
                        continue
                    if d_ == today_tw and is_trading:
                        continue  # 今日盤中未收，不補
                    close_d = pd.concat([close_d, pd.Series([day_last[d_]], index=[pd.Timestamp(d_)])])
        except:
            pass

        # ── v4.1 幽靈K棒防呆 ──
        # Yahoo 收盤後偶爾會多給一根重複的日K（甚至掛在週六日的日期上），
        # 造成最後兩根收盤價相同 → 漲跌顯示 0%、昨日收錯誤、訊號天數歪掉。
        # 規則：台股週六日不交易 → 該日期的日K一律剔除；同一天重複只留第一筆
        try:
            mask = []
            seen = set()
            for ts_ in close_d.index:
                d_ = ts_.date() if hasattr(ts_, 'date') else ts_
                bad = (hasattr(d_, 'weekday') and d_.weekday() >= 5) or (d_ in seen)
                seen.add(d_)
                mask.append(not bad)
            if sum(mask) >= 5:
                close_d = close_d[mask]
        except:
            pass

        # 盤中（且最後一筆是今天）才去掉未收盤K棒
        last_date = close_d.index[-1]
        if hasattr(last_date, 'date'):
            last_date = last_date.date()
        is_today = (last_date == today_tw)
        if is_today and is_trading and len(close_d) > 1:
            close_d = close_d.iloc[:-1]

        price = round(float(close_d.iloc[-1]), 2)
        ma5   = round(float(close_d.iloc[-5:].mean()),  2) if len(close_d) >= 5  else None
        ma10  = round(float(close_d.iloc[-10:].mean()), 2) if len(close_d) >= 10 else None
        ma20  = round(float(close_d.iloc[-20:].mean()), 2) if len(close_d) >= 20 else None
        ma60d = round(float(close_d.iloc[-60:].mean()), 2) if len(close_d) >= 60 else None

        # ── v7.3：布林通道（22日、2倍標準差；母體標準差，與看盤軟體一致）──
        bb_up = bb_mid = bb_low = bb_pct = bb_bw = None
        bb_state = ''
        try:
            if len(close_d) >= 22:
                _bb = close_d.iloc[-22:]
                bb_mid = round(float(_bb.mean()), 2)
                _std = float(_bb.std(ddof=0))
                bb_up = round(bb_mid + 2 * _std, 2)
                bb_low = round(bb_mid - 2 * _std, 2)
                if bb_up > bb_low:
                    bb_pct = round((price - bb_low) / (bb_up - bb_low) * 100, 0)  # %B：0=下軌 100=上軌
                if bb_mid and bb_mid > 0:
                    bb_bw = round((bb_up - bb_low) / bb_mid * 100, 1)             # 帶寬%
                # 位置判讀
                if price >= bb_up:        bb_state = '觸上軌'
                elif price <= bb_low:     bb_state = '觸下軌'
                elif bb_pct is not None and bb_pct >= 80: bb_state = '近上軌'
                elif bb_pct is not None and bb_pct <= 20: bb_state = '近下軌'
                else:                     bb_state = '中軌區'
                # 布林收口偵測：近60日帶寬分位，越低越收斂（變盤前兆）
                if len(close_d) >= 50 and bb_bw is not None:
                    _rmid = close_d.rolling(22).mean()
                    _rstd = close_d.rolling(22).std(ddof=0)
                    _rbw = ((_rmid + 2 * _rstd) - (_rmid - 2 * _rstd)) / _rmid * 100
                    _recent = _rbw.iloc[-60:].dropna()
                    if len(_recent) >= 20:
                        _rank = float((_recent < bb_bw).sum()) / len(_recent) * 100
                        if _rank <= 15:
                            bb_state += '・收口'   # 帶寬在近期低檔，變盤前兆
                        elif _rank >= 85:
                            bb_state += '・開口'   # 帶寬在近期高檔，波動擴張
        except Exception:
            bb_up = bb_mid = bb_low = bb_pct = bb_bw = None
            bb_state = ''
        # ── v4.2：訊號用還原權息價（與 close_d 清理後的日期對齊；補的日子用原始價）──
        try:
            close_adj = close_adj.reindex(close_d.index)
            close_adj = close_adj.fillna(close_d)
        except Exception:
            close_adj = close_d
        d_signal, d_action, d_days = calc_signal(close_adj.iloc[-20:])
        # 昨日訊號
        if len(close_adj) >= 6:
            y_signal, y_action, _ = calc_signal(close_adj.iloc[-21:-1])
        else:
            y_signal, y_action = '', ''
        # 創10日新高
        new_high_10 = False
        if len(close_d) >= 10:
            new_high_10 = float(price) >= float(close_d.iloc[-10:].max())
        # v6.6：創10日新低（空方對稱訊號）
        new_low_10 = False
        if len(close_d) >= 10:
            new_low_10 = float(price) <= float(close_d.iloc[-10:].min())

        df_w = yf.download(ticker, period="60wk", interval="1wk", auto_adjust=True, progress=False)
        if df_w.empty or len(df_w) < 5:
            w_signal, w_action, w_days = '⬜', '空手', 0
        else:
            if isinstance(df_w.columns, pd.MultiIndex):
                close_w = df_w['Close'].iloc[:, 0].dropna()
            else:
                close_w = df_w['Close'].dropna()
            w_signal, w_action, w_days = calc_signal(close_w.iloc[-20:])

        ma60k240 = None
        try:
            if c60 is not None and len(c60) >= 20:
                ma60k240 = round(float(c60.iloc[-min(240,len(c60)):].mean()), 2)
        except:
            pass

        # 抓股名
        stock_name = ''
        try:
            sid = stock_id.replace('.TW','').replace('.TWO','')
            if twstock and sid in twstock.codes:
                stock_name = twstock.codes[sid].name
        except:
            pass

        # 昨日收盤價（T-1）、前日收盤價（T-2）
        prev_price  = round(float(close_d.iloc[-2]), 2) if len(close_d) >= 2 else None
        prev2_price = round(float(close_d.iloc[-3]), 2) if len(close_d) >= 3 else None

        # v6.8：量能比（今日量 / 前20日均量），供假突破品質判斷
        vol_ratio = None
        try:
            if vol_s is not None:
                v_al = vol_s.reindex(close_d.index)
                if len(v_al.dropna()) >= 21:
                    v_today = float(v_al.iloc[-1])
                    v20 = float(v_al.iloc[-21:-1].mean())
                    if v20 > 0:
                        vol_ratio = round(v_today / v20, 2)
        except Exception:
            vol_ratio = None

        # 接近均線判斷（3%以內）
        def near(p, ma):
            if p and ma:
                return abs(p - ma) / ma <= 0.03
            return False

        # ── v6.5：均線方向（上揚/下彎/走平）──
        # 「回踩買點」只在均線上揚時成立；下彎的均線是反壓，不是支撐。
        def _ma_dir(series, w, lag):
            try:
                m = series.rolling(w).mean()
                if len(m) < w + lag:
                    return 'flat'
                a = float(m.iloc[-1]); b = float(m.iloc[-1 - lag])
                if pd.isna(a) or pd.isna(b) or b == 0:
                    return 'flat'
                chg = (a - b) / b * 100
                if chg > 0.1:  return 'up'
                if chg < -0.1: return 'down'
                return 'flat'
            except Exception:
                return 'flat'
        ma5_dir   = _ma_dir(close_d, 5, 3)
        ma10_dir  = _ma_dir(close_d, 10, 3)
        ma20_dir  = _ma_dir(close_d, 20, 5)
        ma60d_dir = _ma_dir(close_d, 60, 5)
        ma60_dir  = 'flat'
        try:
            if c60 is not None and len(c60) >= 32:
                ma60_dir = _ma_dir(c60, min(240, len(c60) - 12), 12)
        except Exception:
            pass


        # v7.13：姍姊布林欄位（純新增；任何錯誤都不影響原本欄位）
        try:
            _shan = shan_calc(close_d, _col_d('Open'), vol_s, d_action, w_action, ma5_dir, ma10_dir)
        except Exception:
            _shan = {}
        _res = {
            'data_date':  (close_d.index[-1].date().isoformat() if hasattr(close_d.index[-1], 'date') else str(close_d.index[-1])),
            'price':      price,
            'prev_price': prev_price,
            'prev2_price': prev2_price,
            'name':       stock_name,
            'ma5':        ma5,
            'ma10':       ma10,
            'ma20':       ma20,
            'ma60d':      ma60d,
            'ma60k240':   ma60k240,
            'near_ma5':   near(price, ma5)      and ma5_dir   == 'up',
            'near_ma10':  near(price, ma10)     and ma10_dir  == 'up',
            'near_ma20':  near(price, ma20)     and ma20_dir  == 'up',
            'near_ma60d': near(price, ma60d)    and ma60d_dir == 'up',
            'near_ma60':  near(price, ma60k240) and ma60_dir  == 'up',
            'ma5_dir': ma5_dir, 'ma10_dir': ma10_dir, 'ma20_dir': ma20_dir,
            'ma60d_dir': ma60d_dir, 'ma60_dir': ma60_dir,
            'daily':      {'signal': d_signal, 'action': d_action, 'days': d_days},
            'yesterday':  {'signal': y_signal, 'action': y_action},
            'new_high_10': new_high_10,
            'new_low_10':  new_low_10,
            'bb_up': bb_up, 'bb_mid': bb_mid, 'bb_low': bb_low,
            'bb_pct': bb_pct, 'bb_bw': bb_bw, 'bb_state': bb_state,
            'vol_ratio':   vol_ratio,
            'weekly':     {'signal': w_signal, 'action': w_action, 'days': w_days},
        }
        for _k, _v in (_shan or {}).items():
            if _k not in _res: _res[_k] = _v   # 只新增、不覆蓋既有欄位
        return _res
    except:
        return None


@app.route('/api/ping', methods=['GET'])
def ping():
    # 輕量喚醒端點：前端自動掃描前先叫醒 Render 免費機器
    return jsonify({'ok': True})


@app.route('/api/check', methods=['GET'])
def check_stock():
    stock_id = request.args.get('id', '').strip().upper()
    if not stock_id:
        return jsonify({'error': '請輸入股票代號'}), 400
    result = get_signals(stock_id)
    if result is None:
        return jsonify({'error': '查無資料'}), 404
    return jsonify(_clean(result))


@app.route('/api/batch', methods=['GET'])
def batch_check():
    ids_raw = request.args.get('ids', '').strip().upper()
    if not ids_raw:
        return jsonify({'error': '請輸入股票代號'}), 400
    ids = [x.strip() for x in ids_raw.split(',') if x.strip()]
    result = {}
    # 多執行緒並行查詢（一次最多4支同時），大幅縮短時間、避開 30 秒逾時
    from concurrent.futures import ThreadPoolExecutor, as_completed
    with ThreadPoolExecutor(max_workers=4) as ex:
        futs = {ex.submit(get_signals, sid): sid for sid in ids}
        for fut in as_completed(futs):
            sid = futs[fut]
            try:
                data = fut.result()
                if data:
                    result[sid] = data
            except Exception:
                pass  # 單支股票失敗，略過繼續查下一支
    return jsonify(_clean(result))


import requests as http_requests
try:
    import twstock
except:
    twstock = None
import json as _json

GAS_ENDPOINT = "https://script.google.com/macros/s/AKfycbzQGJEw-gV9PwIcPFqXGQ0obOqEpYsLmLLyRhBVNd2Ck6uQpCjc-xO4ec7ZLPYj_vt8fQ/exec"

@app.route('/api/sync-load', methods=['GET'])
def sync_load():
    try:
        r = http_requests.get(GAS_ENDPOINT, params={'action': 'load'}, timeout=15)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/sync-save', methods=['POST'])
def sync_save():
    try:
        payload = request.json.get('payload', [])
        # 改用 POST 表單送出（與戰報存檔同模式）：
        # GET 會把資料塞在網址，股票一多、中文群組名經編碼膨脹，
        # 就會超過 Google 網址長度上限而失敗
        r = http_requests.post(GAS_ENDPOINT, data={
            'action': 'save',
            'payload': _json.dumps(payload)
        }, timeout=30)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/report-load', methods=['GET'])
def report_load():
    try:
        r = http_requests.get(GAS_ENDPOINT, params={'action': 'loadreport'}, timeout=20)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/report-save', methods=['POST'])
def report_save():
    try:
        report = request.json.get('report', '')
        r = http_requests.post(GAS_ENDPOINT, data={'action': 'savereport', 'payload': report}, timeout=30)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/market-load', methods=['GET'])
def market_load():
    try:
        r = http_requests.get(GAS_ENDPOINT, params={'action': 'loadmarket'}, timeout=20)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/market-save', methods=['POST'])
def market_save():
    try:
        market = request.json.get('market', '')
        r = http_requests.post(GAS_ENDPOINT, data={'action': 'savemarket', 'payload': market}, timeout=30)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({'error': str(e)}), 500



# ════════════════════════════════════════════════════════════════════
# v7.9：大盤分析整合進天天STOCK（移植自「大盤分析」Colab 版：雙溫度計、止穩、極值偵測、降溫路徑）
#   /api/market-calc：伺服器直接從 yfinance ^TWII 計算，結果快取 12 分鐘；不用再跑 Colab、不用複製貼上
#   演算法與輸出欄位照原程式搬（函式名加 mk_ 前綴避免撞名），只額外處理資料面的坑：
#   ① Yahoo ^TWII 日K常缺最新交易日 → 原程式用 60分K 補（收盤不準、量=0）→ 改用證交所官方 MI_5MINS_HIST 開高低收校正
#   ② 量：Yahoo 指數量不可靠、補的日子量=0 → 用證交所 FMTQIK 成交金額 × 近期 Yahoo量/成交金額 比例換算補上
#   ③ 幽靈K棒（開高低收=前收、或量0且高=低）從尾端剔除；週末/重複日期剔除
#   ④ 週線缺本週 → 用日K合成最後一週
# ════════════════════════════════════════════════════════════════════
import pytz
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor as _MkTPE
import threading as _mk_threading

INDEX_TICKER = "^TWII"          # 台股加權指數

def _clean_json(obj):
    """把 NaN/inf 清成 None、numpy 型別轉原生型別，確保瀏覽器 JSON.parse 不會失敗（同大盤分析原程式）"""
    if isinstance(obj, dict):
        return {k: _clean_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_clean_json(v) for v in obj]
    if isinstance(obj, float):
        return None if (_math.isnan(obj) or _math.isinf(obj)) else obj
    try:
        if isinstance(obj, np.floating):
            fv = float(obj)
            return None if (_math.isnan(fv) or _math.isinf(fv)) else fv
        if isinstance(obj, np.integer):
            return int(obj)
        if isinstance(obj, np.bool_):
            return bool(obj)
    except Exception:
        pass
    return obj

_MK_UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'}
_MK_MONTH_CACHE = {}   # (端點, YYYYMM) → dict；過去月份資料不會變，永久快取

def _mk_num(s):
    try: return float(str(s).replace(',', ''))
    except Exception: return None

def _mk_roc_date(s):
    # '115/12/14' → Timestamp('2026-12-14')
    y, m, d = str(s).split('/')
    return pd.Timestamp(int(y) + 1911, int(m), int(d))

def mk_twse_month(kind, ym, cur_ym):
    """證交所月資料（唯讀 GET）。kind='ohlc'：MI_5MINS_HIST 加權指數開高低收；kind='amt'：FMTQIK 成交金額（元）"""
    key = (kind, ym)
    if key in _MK_MONTH_CACHE and ym != cur_ym:
        return _MK_MONTH_CACHE[key]
    url = ('https://www.twse.com.tw/rwd/zh/TAIEX/MI_5MINS_HIST' if kind == 'ohlc'
           else 'https://www.twse.com.tw/rwd/zh/afterTrading/FMTQIK')
    out = {}
    try:
        r = http_requests.get(url, params={'response': 'json', 'date': ym + '01'}, headers=_MK_UA, timeout=8)
        j = r.json()
        for row in (j.get('data') or []):
            try:
                dt = _mk_roc_date(row[0])
                if kind == 'ohlc':
                    o, h, l, c = (_mk_num(x) for x in row[1:5])
                    if None not in (o, h, l, c) and c > 0: out[dt] = (o, h, l, c)
                else:
                    a = _mk_num(row[2])
                    if a: out[dt] = a
            except Exception:
                continue
    except Exception:
        return {}
    if out:
        _MK_MONTH_CACHE[key] = out
    return out

def mk_fetch_twse(tw_now):
    """抓本月＋上月的官方指數開高低收與成交金額（4 個請求並行，約 1～3 秒）"""
    cur = tw_now.strftime('%Y%m')
    first = tw_now.replace(day=1)
    prev = (first - pd.Timedelta(days=1)).strftime('%Y%m')
    jobs = [('ohlc', prev), ('ohlc', cur), ('amt', prev), ('amt', cur)]
    with _MkTPE(max_workers=4) as ex:
        res = list(ex.map(lambda a: mk_twse_month(a[0], a[1], cur), jobs))
    ohlc = {}; ohlc.update(res[0]); ohlc.update(res[1])
    amt = {}; amt.update(res[2]); amt.update(res[3])
    return {'ohlc': ohlc, 'amt': amt}

def mk_v79_fix(df_d, df_w, twse, tw_now, market_closed, fixes):
    """v7.9 資料校正（不改演算法）：官方收盤校正、量補值、幽靈K棒剔除、週線補最後一週"""
    d = df_d.copy()
    if isinstance(d.columns, pd.MultiIndex): d.columns = d.columns.get_level_values(0)
    d = d[~d.index.duplicated(keep='first')]
    d = d[[pd.Timestamp(t).weekday() < 5 for t in d.index]]
    if 'Volume' not in d.columns: d['Volume'] = 0.0
    d['Volume'] = d['Volume'].fillna(0.0)
    for _k in ('Open', 'High', 'Low', 'Close', 'Volume'):
        if _k in d.columns: d[_k] = d[_k].astype(float)
    # ① 證交所官方開高低收（補缺日／校正 60分K 拼出來的不準日K）
    if twse and twse.get('ohlc'):
        amt = twse.get('amt') or {}
        ratios = [float(d.loc[t, 'Volume']) / a for t, a in amt.items()
                  if t in d.index and float(d.loc[t, 'Volume']) > 0 and a > 0]
        scale = float(np.median(ratios)) if len(ratios) >= 3 else None
        for t in sorted(twse['ohlc'].keys()):
            if t.date() == tw_now.date() and not market_closed:
                continue
            if len(d) and t < d.index[-1] - pd.Timedelta(days=45):
                continue
            o, h, l, c = twse['ohlc'][t]
            tag = t.strftime('%m/%d')
            if t not in d.index:
                v = (amt[t] * scale) if (scale and t in amt) else 0.0
                d.loc[t, ['Open', 'High', 'Low', 'Close', 'Volume']] = [o, h, l, c, v]
                fixes.append(f"{tag} Yahoo 日K缺 → 用證交所官方開高低收補上（收 {c:,.2f}）" + ("；量用成交金額換算" if v else ""))
            else:
                oc = float(d.loc[t, 'Close'])
                if abs(oc - c) > 0.05 or abs(float(d.loc[t, 'High']) - h) > 0.05 or abs(float(d.loc[t, 'Low']) - l) > 0.05:
                    d.loc[t, ['Open', 'High', 'Low', 'Close']] = [o, h, l, c]
                    fixes.append(f"{tag} 日K與官方不符（Yahoo/60分K 收 {oc:,.2f}）→ 改用證交所官方收 {c:,.2f}")
                if float(d.loc[t, 'Volume']) <= 0 and scale and t in amt:
                    d.loc[t, 'Volume'] = amt[t] * scale
                    fixes.append(f"{tag} 成交量缺（Yahoo=0）→ 用證交所成交金額 {amt[t]/1e8:,.0f} 億換算")
        d = d.sort_index()
    # ② 尾端幽靈K棒：開高低收全等於前日收盤，或 量0 且 高=低
    while len(d) >= 3:
        r = d.iloc[-1]; pc = float(d['Close'].iloc[-2])
        flat_prev = all(abs(float(r[k]) - pc) < 1e-6 for k in ('Open', 'High', 'Low', 'Close'))
        dead = float(r['Volume']) <= 0 and abs(float(r['High']) - float(r['Low'])) < 1e-9
        if flat_prev or dead:
            fixes.append(f"{pd.Timestamp(d.index[-1]).strftime('%m/%d')} 幽靈K棒（未收盤佔位）→ 剔除")
            d = d.iloc[:-1]
        else:
            break
    # ③ 週線：本週（或上週）還沒進 Yahoo 週K → 用日K合成
    w = df_w.copy()
    try:
        if isinstance(w.columns, pd.MultiIndex): w.columns = w.columns.get_level_values(0)
        w = w[[x for x in ['Open', 'High', 'Low', 'Close', 'Volume'] if x in w.columns]].dropna(subset=['Close'])
        w.index = pd.to_datetime([pd.Timestamp(t).strftime('%Y-%m-%d') for t in w.index])
        last_d = pd.Timestamp(d.index[-1])
        wk = last_d - pd.Timedelta(days=last_d.weekday())
        seg = d[d.index >= wk]
        if len(seg):
            nc = float(seg['Close'].iloc[-1])
            if wk not in w.index or abs(float(w.loc[wk, 'Close']) - nc) > 0.05:
                w.loc[wk, ['Open', 'High', 'Low', 'Close', 'Volume']] = [float(seg['Open'].iloc[0]), float(seg['High'].max()),
                                                                      float(seg['Low'].min()), nc, float(seg['Volume'].sum())]
                w = w.sort_index()
                fixes.append(f"週K（{wk.strftime('%m/%d')} 那週）用日K合成，收 {nc:,.2f}")
    except Exception:
        w = df_w
    return d, w

def mk_fetch_frames():
    """抓 ^TWII 日K(3y)／週K(6y)／60分K(60d)／近1月日K（同原程式的來源與期間）"""
    df_d = yf.download(INDEX_TICKER, period="3y",  interval="1d",  auto_adjust=True, progress=False)
    df_w = yf.download(INDEX_TICKER, period="6y",  interval="1wk", auto_adjust=True, progress=False)
    try:
        df_h = yf.download(INDEX_TICKER, period="60d", interval="60m", auto_adjust=True, progress=False)
    except Exception:
        df_h = pd.DataFrame()
    try:
        hist = yf.Ticker(INDEX_TICKER).history(period="1mo", interval="1d", auto_adjust=True)
    except Exception:
        hist = None
    return df_d, df_w, df_h, hist

# ── 以下函式照「大盤分析 V3（V1.2.1）」原程式搬移（名稱加 mk_ 前綴），演算法未改 ──
# ---------- 共用：取單一收盤/OHLCV 序列（處理 MultiIndex） ----------
def mk_col(df, name):
    if isinstance(df.columns, pd.MultiIndex):
        return df[name].iloc[:, 0].dropna()
    return df[name].dropna()


# ---------- 指標計算 ----------
def mk_ma(s, n):
    return s.rolling(n).mean()

def mk_bias(price, ma_series):
    return (price - ma_series) / ma_series * 100.0

def mk_rsi(close, n=14):
    d = close.diff()
    up = d.clip(lower=0).rolling(n).mean()
    dn = (-d.clip(upper=0)).rolling(n).mean()
    rs = up / dn.replace(0, np.nan)
    return 100 - 100 / (1 + rs)

def mk_kd(high, low, close, n=9, k_s=3, d_s=3):
    ll = low.rolling(n).min()
    hh = high.rolling(n).max()
    rsv = (close - ll) / (hh - ll).replace(0, np.nan) * 100
    k = rsv.ewm(com=k_s - 1, adjust=False).mean()
    d = k.ewm(com=d_s - 1, adjust=False).mean()
    return k, d

def mk_macd(close, fast=12, slow=26, sig=9):
    ef = close.ewm(span=fast, adjust=False).mean()
    es = close.ewm(span=slow, adjust=False).mean()
    dif = ef - es
    dea = dif.ewm(span=sig, adjust=False).mean()
    osc = dif - dea
    return dif, dea, osc

def mk_atr(high, low, close, n=14):
    pc = close.shift(1)
    tr = pd.concat([(high - low), (high - pc).abs(), (low - pc).abs()], axis=1).max(axis=1)
    return tr.rolling(n).mean()

def mk_obv(close, vol):
    sign = np.sign(close.diff()).fillna(0)
    return (sign * vol).cumsum()

def mk_pct_rank(series, value):
    """value 在 series 歷史分布的百分位 (0~100)"""
    s = series.dropna()
    if len(s) < 20 or pd.isna(value):
        return None
    return float((s <= value).mean() * 100)


# ---------- 趨勢判斷 ----------
def mk_trend_of(close):
    """用 5/20/60 均線排列判斷 多 / 空 / 盤"""
    if len(close) < 60:
        return "資料不足"
    p  = float(close.iloc[-1])
    m5, m20, m60 = float(mk_ma(close,5).iloc[-1]), float(mk_ma(close,20).iloc[-1]), float(mk_ma(close,60).iloc[-1])
    if p > m5 > m20 > m60:
        return "多頭"
    if p < m5 < m20 < m60:
        return "空頭"
    return "盤整"


# ---------- 收盤價買賣訊號（V1.2：與天天app/V27 同一套 2 日收盤突破狀態機） ----------
def mk_close_signal(close):
    """
    逐根K棒跑完整狀態機（不跳關）：
      空手時：收盤 突破 前兩日收盤最高 → 買進（當根）→ 之後為 持有
      持有時：收盤 跌破 前兩日收盤最低 → 賣出（當根）→ 之後為 空手
    回傳 (訊號, 天數)：
      買進/賣出 = 訊號發生在最後一根，天數=1
      持有 = 進場中（含買進日）第 N 天；空手 = 出場後（含賣出日）第 N 天
    """
    if len(close) < 3:
        return "空手", 0
    in_market = False   # 是否在場內
    sig = "空手"; count = 0
    for i in range(2, len(close)):
        p  = float(close.iloc[i])
        hi = float(close.iloc[i-2:i].max())
        lo = float(close.iloc[i-2:i].min())
        if not in_market:
            if p > hi:
                in_market = True; sig = "買進"; count = 1
            else:
                sig = "空手"; count += 1
        else:
            if p < lo:
                in_market = False; sig = "賣出"; count = 1
            else:
                sig = "持有"; count += 1
    return sig, count

MK_SIG_ICON = {"買進": "🟢", "持有": "🟡", "賣出": "🔴", "空手": "⬜"}


# ---------- 背離偵測（V1.1 修正版：加三道過濾，避免多頭盤天天誤判） ----------
def mk_divergence(price, ind, look=40, ob=None, os_=None, margin=0.0):
    """
    背離偵測（價的擺動高低 vs 指標），三道過濾：
      1. 價必須「近期確實創高/創低」（極值落在視窗最後 1/4，且現價貼近視窗極值）
      2. 指標背道而馳幅度要超過 margin（差一點點不算）
      3. 指標必須「已在轉折」（頂背離→指標正下彎；底背離→指標正上彎）
         → 當天大漲、指標還往上時，不會誤報頂背離
      ob / os_：指標高/低檔門檻（RSI 等 0~100 指標才傳；MACD/OBV 傳 None 不檢查）
    """
    if len(price) < look or len(ind) < look:
        return "無"
    p = price.iloc[-look:].reset_index(drop=True)
    q = ind.iloc[-look:].reset_index(drop=True)
    n = len(p); half = n // 2; recent = max(3, look // 4)
    ind_down = float(q.iloc[-1]) < float(q.iloc[-3])
    ind_up   = float(q.iloc[-1]) > float(q.iloc[-3])
    # ── 頂背離：價創高、指標未同步創高、指標已下彎、（高檔才有頂）──
    p1i = int(p.iloc[:half].idxmax()); p2i = int(p.iloc[half:].idxmax())
    price_hh    = p.iloc[p2i] > p.iloc[p1i]
    high_recent = (p2i >= n - recent) and (float(p.iloc[-1]) >= float(p.max()) * 0.99)
    ind_lower   = q.iloc[p2i] < q.iloc[p1i] - margin
    zone_ok     = (ob is None) or (q.iloc[p1i] >= ob) or (q.iloc[p2i] >= ob)
    if price_hh and high_recent and ind_lower and zone_ok and ind_down:
        return "頂背離"
    # ── 底背離：對稱 ──
    l1i = int(p.iloc[:half].idxmin()); l2i = int(p.iloc[half:].idxmin())
    price_ll   = p.iloc[l2i] < p.iloc[l1i]
    low_recent = (l2i >= n - recent) and (float(p.iloc[-1]) <= float(p.min()) * 1.01)
    ind_higher = q.iloc[l2i] > q.iloc[l1i] + margin
    zone_ok2   = (os_ is None) or (q.iloc[l1i] <= os_) or (q.iloc[l2i] <= os_)
    if price_ll and low_recent and ind_higher and zone_ok2 and ind_up:
        return "底背離"
    return "無"


# ---------- 量價型態 ----------
def mk_vol_price(close, vol):
    if len(close) < 6 or vol is None or len(vol) < 6:
        return "量價不明"
    p_up = close.iloc[-1] > close.iloc[-2]
    v = float(vol.iloc[-1]); vma = float(vol.iloc[-6:-1].mean())
    if vma == 0: return "量價不明"
    r = v / vma
    if r >= 1.5 and p_up:   return "量增價漲（健康）"
    if r >= 1.5 and not p_up: return "量增價跌（賣壓/出貨）"
    if r <= 0.7 and p_up:   return "量縮價漲（背離、追價力弱）"
    if r <= 0.7 and not p_up: return "量縮價跌（賣壓減緩）"
    if r >= 2.2:            return "爆量（過熱或換手，留意變盤）"
    return "量價中性"


# ---------- K 線型態（輕量、當確認用） ----------
def mk_candle(open_, high, low, close):
    if len(close) < 2:
        return "無"
    o,h,l,c = float(open_.iloc[-1]),float(high.iloc[-1]),float(low.iloc[-1]),float(close.iloc[-1])
    po,pc = float(open_.iloc[-2]),float(close.iloc[-2])
    rng = h - l
    if rng == 0: return "無"
    body = abs(c - o)
    # 多頭吞噬 / 空頭吞噬
    if c > o and pc < po and c >= po and o <= pc: return "多頭吞噬"
    if c < o and pc > po and c <= po and o >= pc: return "空頭吞噬"
    # 十字星（變盤）
    if body / rng < 0.1: return "十字星（變盤）"
    # 長下影錘子 / 長上影流星
    lower = min(o,c) - l; upper = h - max(o,c)
    if lower > body*2 and upper < body: return "下影錘子（止跌）"
    if upper > body*2 and lower < body: return "上影流星（賣壓）"
    if c > o and body/rng > 0.7: return "長紅"
    if c < o and body/rng > 0.7: return "長黑"
    return "無明顯型態"


def mk_rnd(x, d=0):
    try:
        if pd.isna(x): return None
        return round(float(x), d) if d else int(round(float(x)))
    except: return None



def mk_analyze_core(df_d, df_w, df_h, _hist=None, tw_now=None, twse=None, _debug=None):
    # v7.9：原 analyze() 的下載改由 mk_fetch_frames() 先抓好傳進來（方便快取、計時、比對），演算法不變
    if tw_now is None: tw_now = datetime.now(pytz.timezone("Asia/Taipei"))
    TODAY = tw_now.strftime("%Y-%m-%d"); NOW = tw_now.strftime("%Y-%m-%d %H:%M")
    if df_h is None: df_h = pd.DataFrame()
    _fixes = []; _diag = []

    # ── 多來源補洞：^TWII 日線在 yfinance 常缺/延遲最近交易日，
    #    用 Ticker.history 與 60分K聚合成日K，補回日線缺少的交易日 ──
    def _normalize_daily(dfd):
        d = dfd.copy()
        if isinstance(d.columns, pd.MultiIndex): d.columns = d.columns.get_level_values(0)
        keep = [x for x in ["Open","High","Low","Close","Volume"] if x in d.columns]
        d = d[keep].copy()
        d.index = pd.to_datetime([pd.Timestamp(t).strftime("%Y-%m-%d") for t in d.index])
        return d
    def _daily_from_60m(dfh):
        try:
            if dfh is None or len(dfh) == 0: return None
            def g1(nm):
                if isinstance(dfh.columns, pd.MultiIndex): return dfh[nm].iloc[:, 0]
                return dfh[nm]
            o=g1("Open"); h=g1("High"); l=g1("Low"); c=g1("Close")
            try: v=g1("Volume")
            except Exception: v=pd.Series(0.0, index=dfh.index)
            idx = pd.to_datetime(dfh.index)
            try:
                if getattr(idx, "tz", None) is not None: idx = idx.tz_convert("Asia/Taipei")
            except Exception: pass
            key = pd.to_datetime([pd.Timestamp(t).strftime("%Y-%m-%d") for t in idx])
            fr = pd.DataFrame({"Open":list(o),"High":list(h),"Low":list(l),
                               "Close":list(c),"Volume":list(v)}, index=key).dropna(subset=["Close"])
            gg = fr.groupby(level=0)
            return pd.DataFrame({"Open":gg["Open"].first(),"High":gg["High"].max(),
                                 "Low":gg["Low"].min(),"Close":gg["Close"].last(),
                                 "Volume":gg["Volume"].sum()}).sort_index()
        except Exception:
            return None
    try:
        _rec = None
        try:
            _hh = _hist
            if _hh is not None and len(_hh): _rec = _normalize_daily(_hh)
        except Exception:
            _rec = None
        _dh = _daily_from_60m(df_h)
        _dd = _normalize_daily(df_d)
        for _src in [_rec, _dh]:        # 只補日線「缺少的日期」，不覆蓋既有日K
            if _src is not None and len(_src):
                _miss = _src[~_src.index.isin(_dd.index)]
                if len(_miss): _dd = pd.concat([_dd, _miss]).sort_index()
        df_d = _dd
    except Exception:
        pass

    # ★ 丟掉「未完成的當日K棒」：盤中(13:30前)抓到的當天那根還沒收完，
    #    會把昨天盤後資料擠掉，造成大盤分析比 V26 多一天/數字異常
    market_closed = (tw_now.hour > 13) or (tw_now.hour == 13 and tw_now.minute >= 30)
    def _drop_unfinished(d):
        if d is None or len(d) == 0: return d
        try:
            last_d = pd.Timestamp(d.index[-1]).date()
        except Exception:
            return d
        if last_d == tw_now.date() and not market_closed:
            return d.iloc[:-1]      # 當天還沒收盤 → 丟掉這根未完成K棒
        return d
    df_d = _drop_unfinished(df_d)
    df_h = _drop_unfinished(df_h)   # 週線(df_w)本週未收完屬正常，保留
    # ★ v7.9：證交所官方收盤校正 + 幽靈K棒剔除 + 週線補最後一週（只修資料，不改演算法）
    df_d, df_w = mk_v79_fix(df_d, df_w, twse, tw_now, market_closed, _fixes)
    if _debug is not None: _debug.update({"df_d": df_d, "df_w": df_w, "df_h": df_h})

    # 真正的資料日期 = 最後一根（已收盤）日K的日期
    try:
        DATA_DATE = pd.Timestamp(df_d.index[-1]).strftime("%Y-%m-%d")
    except Exception:
        DATA_DATE = TODAY

    # 診斷：印出資料最後幾個交易日 + 是否疑似延遲
    try:
        _last_dates = [pd.Timestamp(t).strftime("%Y-%m-%d") for t in df_d.index[-3:]]
        _diag.append(f"📅 大盤資料最後交易日：{' / '.join(_last_dates)}（取用 {DATA_DATE}）")
        _gap = (tw_now.date() - pd.Timestamp(df_d.index[-1]).date()).days
        if _gap >= 4:
            _diag.append(f"⚠ 注意：最後交易日距今 {_gap} 天，^TWII 資料可能延遲，請與 V26 核對日期")
    except Exception:
        pass

    cd  = mk_col(df_d, "Close")
    hd  = mk_col(df_d, "High"); ld = mk_col(df_d, "Low"); od = mk_col(df_d, "Open")
    vd  = mk_col(df_d, "Volume") if "Volume" in df_d.columns or isinstance(df_d.columns, pd.MultiIndex) else None
    cw  = mk_col(df_w, "Close")

    price = float(cd.iloc[-1])
    prev  = float(cd.iloc[-2])
    chg   = price - prev
    chgp  = chg / prev * 100

    # --- 均線 ---
    mas = {n: float(mk_ma(cd, n).iloc[-1]) if len(cd) >= n else None for n in (5,10,20,60,120,240)}
    def arrange():
        vals = [mas[n] for n in (5,20,60) if mas[n]]
        if len(vals) < 3: return "資料不足"
        if mas[5] > mas[20] > mas[60]: return "多頭排列"
        if mas[5] < mas[20] < mas[60]: return "空頭排列"
        # 糾結：5/10/20/60 帶寬很窄
        return "糾結"
    ma_arr = arrange()

    # --- 均線糾結 / 波動收縮 ---
    band_series = (pd.concat([mk_ma(cd,5),mk_ma(cd,10),mk_ma(cd,20),mk_ma(cd,60)],axis=1).max(axis=1)
                   - pd.concat([mk_ma(cd,5),mk_ma(cd,10),mk_ma(cd,20),mk_ma(cd,60)],axis=1).min(axis=1)) / cd * 100
    band_now = float(band_series.iloc[-1])
    band_pctile = mk_pct_rank(band_series.iloc[-500:], band_now)   # 越低=越糾結
    atr_series = mk_atr(hd, ld, cd) / cd * 100
    atr_pctile = mk_pct_rank(atr_series.iloc[-500:], float(atr_series.iloc[-1]))
    squeeze = (band_pctile is not None and band_pctile <= 20)    # 帶寬在過去最窄的 20%
    contraction = (atr_pctile is not None and atr_pctile <= 20)

    # --- 乖離（10/20/60 + 歷史分位）---
    b10 = float(mk_bias(cd, mk_ma(cd,10)).iloc[-1]) if mas[10] else None
    b20 = float(mk_bias(cd, mk_ma(cd,20)).iloc[-1]) if mas[20] else None
    b60 = float(mk_bias(cd, mk_ma(cd,60)).iloc[-1]) if mas[60] else None
    b10_pctile = mk_pct_rank(mk_bias(cd, mk_ma(cd,10)).iloc[-500:], b10) if b10 is not None else None
    b20_pctile = mk_pct_rank(mk_bias(cd, mk_ma(cd,20)).iloc[-500:], b20) if b20 is not None else None
    b60_pctile = mk_pct_rank(mk_bias(cd, mk_ma(cd,60)).iloc[-500:], b60) if b60 is not None else None
    if b10_pctile is None and b20_pctile is None: bias_warn = "—"
    elif (b10_pctile or 0) >= 90 or (b20_pctile or 0) >= 90: bias_warn = "過熱（少追高、留意拉回）"
    elif (b10_pctile is not None and b10_pctile <= 10): bias_warn = "超跌（留意反彈、勿追空）"
    else:                         bias_warn = "正常"

    # --- KD / RSI / MACD ---
    k, d = mk_kd(hd, ld, cd)
    k_now, d_now = float(k.iloc[-1]), float(d.iloc[-1])
    kd_state = ("高檔過熱" if k_now>80 else "低檔超跌" if k_now<20 else "中性")
    if k_now > d_now and k.iloc[-2] <= d.iloc[-2]: kd_state += "・黃金交叉"
    if k_now < d_now and k.iloc[-2] >= d.iloc[-2]: kd_state += "・死亡交叉"
    rsi_now = float(mk_rsi(cd).iloc[-1])
    dif, dea, osc = mk_macd(cd)
    macd_state = ("多方" if dif.iloc[-1] > dea.iloc[-1] else "空方")
    macd_state += ("・柱狀轉強" if osc.iloc[-1] > osc.iloc[-2] else "・柱狀轉弱")
    # ★ V1.1：MACD/OBV 無固定高低檔 → 不給 ob/os_；RSI 給 70/30 高低檔門檻 + margin
    macd_div = mk_divergence(cd, dif)
    rsi_div  = mk_divergence(cd, mk_rsi(cd), ob=70, os_=30, margin=2)

    # --- OBV ---
    obv_div = "無"
    if vd is not None and len(vd) == len(cd):
        o = mk_obv(cd, vd)
        obv_div = mk_divergence(cd, o)
        obv_trend = "上升" if o.iloc[-1] > o.iloc[-20] else "下降"
    else:
        obv_trend = "無量資料"

    # --- 量價 / K線 ---
    vp = mk_vol_price(cd, vd) if vd is not None else "無量資料"
    cline = mk_candle(od, hd, ld, cd)

    # --- 結構：近 N 日高低、突破/缺口 ---
    hi20 = float(cd.iloc[-20:].max()); lo20 = float(cd.iloc[-20:].min())
    new_high = price >= float(cd.iloc[-60:].max())
    new_low  = price <= float(cd.iloc[-60:].min())
    rng_pos = (price - lo20) / (hi20 - lo20) * 100 if hi20 > lo20 else 50
    gap = ""
    if float(ld.iloc[-1]) > float(hd.iloc[-2]): gap = "向上跳空"
    elif float(hd.iloc[-1]) < float(ld.iloc[-2]): gap = "向下跳空"

    # --- 多時間框架 ---
    tr_w = mk_trend_of(cw)
    tr_d = mk_trend_of(cd)
    tr_h = mk_trend_of(mk_col(df_h,"Close")) if not df_h.empty else "無60分資料"

    # --- ★ V1.2：收盤價買賣訊號（與天天app/V27 同邏輯，日線+週線）---
    sig_d, cnt_d = mk_close_signal(cd)
    sig_w, cnt_w = mk_close_signal(cw)
    sig_d_txt = f"{MK_SIG_ICON[sig_d]}{sig_d}" + (f"（第{cnt_d}天）" if sig_d in ("持有","空手") else "（今日觸發）")
    sig_w_txt = f"{MK_SIG_ICON[sig_w]}{sig_w}" + (f"（第{cnt_w}週）" if sig_w in ("持有","空手") else "（本週觸發）")
    # ★ V1.2.1：給 app「日線突破」那一行顯示用（app 讀 趨勢.突破訊號）
    sig_app_txt = f"{MK_SIG_ICON[sig_d]}{sig_d} 第{cnt_d}天｜週 {MK_SIG_ICON[sig_w]}{sig_w} 第{cnt_w}週"

    # --- 關鍵價位（只用均線 + 前高低，不用樞紐點）---
    sup = sorted({mk_rnd(v) for v in [mas[5],mas[10],mas[20],mas[60],lo20] if v and v < price}, reverse=True)[:3]
    res = sorted({mk_rnd(v) for v in [mas[5],mas[10],mas[20],mas[60],hi20] if v and v > price})[:3]
    turn_up   = mk_rnd(max([v for v in [mas[5],mas[20]] if v and v > price] or [hi20]))
    turn_down = mk_rnd(min([v for v in [mas[20],mas[60]] if v and v < price] or [lo20]))

    # --- ★ V1.2：訊號關卡價（明日收盤要看的兩條線）---
    #   在場內（買進/持有）→ 跌破「最近兩日收盤最低」= 賣出
    #   在場外（賣出/空手）→ 突破「最近兩日收盤最高」= 買進
    sig_hi2 = mk_rnd(float(cd.iloc[-2:].max()), 2)   # 明日突破此收盤價 → 買進
    sig_lo2 = mk_rnd(float(cd.iloc[-2:].min()), 2)   # 明日跌破此收盤價 → 賣出

    # --- 短線（日內/明日）轉強/轉弱關卡（今日高低 + 昨低 + 60分高低 + 缺口）---
    today_hi = float(hd.iloc[-1]); today_lo = float(ld.iloc[-1])
    prev_lo  = float(ld.iloc[-2])
    h60_hi = h60_lo = None
    if not df_h.empty:
        _hh = mk_col(df_h, "High"); _ll = mk_col(df_h, "Low")
        if len(_hh) >= 20: h60_hi = float(_hh.iloc[-20:].max()); h60_lo = float(_ll.iloc[-20:].min())
    gap_up_edge = prev_lo if gap == "向下跳空" else None     # 回補向下跳空要站回昨低
    res_c = [v for v in [today_hi, gap_up_edge, h60_hi] if v is not None and v > price]
    sup_c = [v for v in [today_lo, prev_lo, h60_lo] if v is not None and v < price]
    short_up   = mk_rnd(min(res_c)) if res_c else mk_rnd(today_hi)
    short_down = mk_rnd(max(sup_c)) if sup_c else mk_rnd(today_lo)

    # ===== 帶寬狀態（修正標籤：收斂/正常/發散）=====
    if band_pctile is None:       band_state = "—"
    elif band_pctile <= 20:       band_state = f"收斂(分位{mk_rnd(band_pctile)}%) ← 極窄，變盤在即"
    elif band_pctile >= 80:       band_state = f"發散(分位{mk_rnd(band_pctile)}%) ← 趨勢明確/延伸"
    else:                         band_state = f"正常(分位{mk_rnd(band_pctile)}%)"

    # ===== 長線乖離（距年線 + 歷史分位）=====
    ya_bias = ya_pctile = None; ya_warn = ""; struct_mom = None
    if mas[240]:
        ya_bias = (price - mas[240]) / mas[240] * 100
        ya_series = mk_bias(cd, mk_ma(cd,240))
        ya_pctile = mk_pct_rank(ya_series.iloc[-500:], ya_bias)
        # 結構動能：距年線乖離的5日變化（升=仍在加熱、降=降溫）→ 讓波段溫度會呼吸
        if len(ya_series) >= 6:
            d_ya = float(ya_series.iloc[-1]) - float(ya_series.iloc[-6])
            struct_mom = max(0.0, min(100.0, 50 + d_ya * 15))
        if ya_pctile is not None and ya_pctile >= 90:
            ya_warn = f"距年線 +{mk_rnd(ya_bias,1)}%（歷史{mk_rnd(ya_pctile)}%分位）→ 長線乖離過大，系統性回檔風險升高"
        elif ya_pctile is not None and ya_pctile <= 10:
            ya_warn = f"距年線 {mk_rnd(ya_bias,1)}%（歷史{mk_rnd(ya_pctile)}%分位）→ 長線超跌，留意打底"

    # ===== 量能模組（位階 / 危險量 / 築底量 / 量價背離）=====
    vol_level = "無量資料"; vol_state = "—"; vol_div = "無量資料"; vr20 = None; vol_pctile = None
    danger_vol = base_vol = False
    if vd is not None and len(vd) >= 21:
        v_now = float(vd.iloc[-1]); vma20 = float(vd.iloc[-21:-1].mean())
        vol_pctile = mk_pct_rank(vd.iloc[-120:], v_now)
        if vma20 > 0:
            vr20 = v_now / vma20
            if   vr20 >= 1.8: vol_level = f"爆量(約均量{mk_rnd(vr20,1)}倍)"
            elif vr20 >= 1.3: vol_level = f"放大({mk_rnd(vr20,1)}倍)"
            elif vr20 <= 0.6: vol_level = f"窒息量({mk_rnd(vr20,1)}倍)"
            elif vr20 <= 0.8: vol_level = f"量縮({mk_rnd(vr20,1)}倍)"
            else:             vol_level = f"正常({mk_rnd(vr20,1)}倍)"
            big_vol   = vr20 >= 1.8
            high_zone = (rng_pos >= 70) or (ya_pctile is not None and ya_pctile >= 85)
            low_zone  = (rng_pos <= 30) or (ya_pctile is not None and ya_pctile <= 15)
            danger_vol = high_zone and big_vol and (chgp <= 0.2)            # 高檔爆量但漲不動/收黑 → 出貨
            base_vol   = low_zone and ((big_vol and chgp >= -0.2) or vr20 <= 0.6)  # 低檔爆量止跌 或 窒息量
            if   danger_vol:               vol_state = "⚠ 高檔爆量但價滯漲/收黑 → 疑似出貨（危險量）"
            elif low_zone and vr20 <= 0.6: vol_state = "低檔窒息量 → 賣壓竭盡，留意築底"
            elif base_vol:                 vol_state = "低檔爆量止跌 → 疑似築底量"
            else:                          vol_state = "—"
            vol_div = "無"
            if   price >= hi20 and vr20 < 1.0: vol_div = "價創高量不跟（追價力弱）"
            elif price <= lo20 and vr20 < 0.8: vol_div = "破底量縮（殺盤力竭）"

    # ===== 波段方向（中長線、結構性，不被短線翻掉）=====
    wave = 0
    wave += {"多頭":40,"盤整":0,"空頭":-40}.get(tr_w, 0)          # 週線最重
    wave += {"多頭排列":25,"糾結":0,"空頭排列":-25}.get(ma_arr, 0)
    if mas[240]: wave += 20 if price > mas[240] else -20          # 年線牛熊
    if mas[60]:  wave += 15 if price > mas[60]  else -15          # 季線
    wave = max(-100, min(100, wave))
    if wave >= 35:   wave_dir = "偏多"
    elif wave > -35: wave_dir = "中性"
    else:            wave_dir = "偏空"
    conf = "強" if abs(wave) >= 60 else "中" if abs(wave) >= 30 else "弱"

    # ===== 短線時機（今日/數日；只修時機，不翻波段）=====
    st = 0; notes_st = []
    if   chgp <= -1.5: st -= 2; notes_st.append(f"單日大跌 {mk_rnd(chgp,2)}%")
    elif chgp <= -0.8: st -= 1; notes_st.append(f"下跌 {mk_rnd(chgp,2)}%")
    elif chgp >=  1.5: st += 2; notes_st.append(f"單日大漲 {mk_rnd(chgp,2)}%")
    elif chgp >=  0.8: st += 1; notes_st.append(f"上漲 {mk_rnd(chgp,2)}%")
    if gap == "向下跳空": st -= 1; notes_st.append("向下跳空")
    if gap == "向上跳空": st += 1; notes_st.append("向上跳空")
    if "死亡交叉" in kd_state and k_now > 70: st -= 1; notes_st.append("KD 高檔死叉")
    if "黃金交叉" in kd_state and k_now < 30: st += 1; notes_st.append("KD 低檔金叉")
    if rsi_div == "頂背離": st -= 1; notes_st.append("RSI 頂背離")
    if rsi_div == "底背離": st += 1; notes_st.append("RSI 底背離")
    if macd_div == "頂背離": st -= 1
    if macd_div == "底背離": st += 1
    if "柱狀轉弱" in macd_state: st -= 1;
    if "柱狀轉強" in macd_state: st += 1
    if sig_d == "買進": st += 1; notes_st.append("收盤突破前2日高 → 買進訊號")
    if sig_d == "賣出": st -= 1; notes_st.append("收盤跌破前2日低 → 賣出訊號")
    if rng_pos >= 75 and st < 0: notes_st.append("高檔短線轉弱")
    if rng_pos <= 25 and st > 0: notes_st.append("低檔短線轉強")
    if   st >=  2: short_dir = "轉強"
    elif st <= -2: short_dir = "轉弱"
    else:          short_dir = "中性"
    short_note = "、".join(notes_st) if notes_st else "無明顯短線訊號"

    # ===== 動態回檔買點區（依股價實際位置，不會叫人等已經跌破的均線）=====
    def _pullback_zone():
        m10, m20, m60 = mas.get(10), mas.get(20), mas.get(60)
        if m10 and price > m10:                       # 還在 MA10 上方 → 正常等拉回
            tail = f"／MA20（{mk_rnd(m20)}）" if m20 else ""
            return f"等回穩或拉回 MA10（{mk_rnd(m10)}）{tail} 找買點"
        if m20 and price > m20:                       # 已破 MA10、還在 MA20 上方
            return f"已跌破 MA10（{mk_rnd(m10)}），改看 MA20（{mk_rnd(m20)}）能否守住；守穩才找買點，跌破再轉保守"
        if m60 and price > m60:                       # 已破 MA20、還在季線上方
            return f"已跌破 MA10／MA20，改看季線（{mk_rnd(m60)}）支撐；守穩才找買點"
        if m60:                                        # 已破季線
            return f"已跌破季線（{mk_rnd(m60)}）→ 中期轉弱，先保守，等重新站回季線再說"
        return "等回穩再找買點"
    pb_zone = _pullback_zone()

    # ===== 綜合操作基調（波段 × 短線）=====
    if wave_dir == "偏多":
        if   short_dir == "轉強": tone = "波段偏多＋短線轉強 → 個股可積極、敢追帶量突破；回檔找買點。"
        elif short_dir == "中性": tone = "波段偏多 → 逢回布局、挑強勢；別追高、嚴設停損。"
        else:                     tone = f"波段方向偏多不變，但短線轉弱、拉回中 → 今天別追高，{pb_zone}；跌破季線才轉保守。"
    elif wave_dir == "偏空":
        if   short_dir == "轉強": tone = "波段偏空、短線反彈 → 別追，逢高減碼為宜。"
        else:                     tone = "波段偏空 → 保守、空手或減碼，等止穩再說。"
    else:
        tone = "波段震盪 → 快進快出、嚴設停損，不追高不摸底。"

    # ===== 雙溫度計（波段溫度=中長線結構過熱；短線溫度=今日過熱/拉回壓力）=====
    def _temp(parts):
        parts = [(v, w) for v, w in parts if v is not None and not pd.isna(v)]
        if not parts: return 50.0
        ws = sum(w for _, w in parts)
        return max(0.0, min(100.0, sum(v*w for v, w in parts)/ws))
    def _band(t):
        return "過熱" if t>=80 else "偏熱" if t>=60 else "中性" if t>=40 else "偏冷" if t>=20 else "過冷"
    def _bar(t):
        f = int(round(t/10)); return "▓"*f + "░"*(10-f)
    # 波段溫度（慢）：距年線分位40% + 60乖離分位20% + 帶寬分位10% + 結構動能30%
    swing_temp = _temp([(ya_pctile,0.40),(b60_pctile,0.20),(band_pctile,0.10),(struct_mom,0.30)])
    swing_i = int(round(swing_temp)); swing_band = _band(swing_temp); swing_bar = _bar(swing_i)
    # 短線溫度（快）：RSI + K + 10日乖離分位 + 區間位置
    short_temp = _temp([(rsi_now,0.30),(k_now,0.20),(b10_pctile,0.30),(float(rng_pos),0.20)])
    short_i = int(round(short_temp)); short_band = _band(short_temp); short_bar = _bar(short_i)

    # ===== 降溫路徑 + 止穩判定（緩跌 vs 急跌到冷，操作大不同）=====
    ret3 = (price/float(cd.iloc[-4])-1)*100 if len(cd) >= 4 else 0.0
    ret5 = (price/float(cd.iloc[-6])-1)*100 if len(cd) >= 6 else 0.0
    big_down_days = sum(1 for i in range(1, min(6, len(cd)))
                        if (float(cd.iloc[-i])/float(cd.iloc[-i-1])-1)*100 <= -1.5)
    atr_high = (atr_pctile is not None and atr_pctile >= 70)
    panic = (ret5 <= -6) or (chgp <= -2.5) or (big_down_days >= 2) or (gap == "向下跳空" and chgp <= -1.5 and atr_high)
    slow_grind = (not panic) and (ret5 <= -1) and (chgp > -1.5) and (not atr_high)
    if panic:        decline_path = "急跌（跳水）"
    elif slow_grind: decline_path = "緩跌（陰跌）"
    elif ret5 > 1:   decline_path = "上漲中"
    else:            decline_path = "未明顯下跌"

    prev_chgp = (float(cd.iloc[-2])/float(cd.iloc[-3])-1)*100 if len(cd) >= 3 else 0.0
    not_break_low = (float(ld.iloc[-1]) >= float(ld.iloc[-2])) if len(ld) >= 2 else False
    narrowing = (chgp >= -0.3) or (chgp > prev_chgp + 0.8 and prev_chgp <= -1)
    stab_candle = cline in ("下影錘子（止跌）", "多頭吞噬", "長紅", "十字星（變盤）")
    capit_vol = False
    if vd is not None and len(vd) >= 21:
        _vma20 = float(vd.iloc[-21:-1].mean())
        capit_vol = _vma20 > 0 and float(vd.iloc[-1]) >= _vma20 * 1.8
    reversal_sign = stab_candle or (chgp >= 0.5) or (narrowing and not_break_low) or base_vol
    stabilized = bool(reversal_sign and (panic or short_temp < 40))
    if stabilized:                 stab_label = "已出現止穩訊號" + ("・投降爆量" if (capit_vol or base_vol) else "")
    elif panic or short_temp < 40: stab_label = "尚未止穩"
    else:                          stab_label = "—"

    # ===== 組合判讀（波段溫度 × 短線溫度 × 方向）=====
    if wave_dir == "偏多":
        if swing_temp >= 80:
            if short_dir == "轉強" and short_temp >= 60:
                play = "波段熱(趨勢強/延伸) + 短線仍強 → 噴出延續：別逆勢，但別追高、分批、顧好停利；短線一轉弱就會拉回。"
            elif short_temp >= 60:
                play = f"波段熱 + 短線過熱轉弱 → 漲多回檔(非出場)：今天別追高，{pb_zone}；趨勢未破前不空。"
            else:
                play = "波段熱 + 短線已降溫 → 順勢回檔到位的相對低風險買點區；等止穩分批進。"
        else:
            if short_temp >= 80:
                play = "波段偏多、短線過熱 → 別追高，留意短線拉回；回檔找買點。"
            elif short_temp < 30:
                play = "波段偏多、短線偏冷 → 拉回到位，順勢找買點(等止穩)。"
            else:
                play = "波段偏多 → 正常操作，逢回布局、挑強勢，別追高、嚴設停損。"
    elif wave_dir == "偏空":
        if short_temp >= 70:
            play = "波段偏空、(跌深)反彈到短線過熱 → 別追反彈，逢高調節。"
        elif panic and not stabilized:
            play = "波段偏空、急跌未止穩 → 別接刀，等爆量止穩再評估。"
        elif panic and stabilized:
            play = f"波段偏空、急跌已止穩{'(投降爆量)' if capit_vol else ''} → 可短打搶反彈(逆勢)：小倉、嚴停(破今日低/前低)、目標保守、不轉波段。"
        elif slow_grind:
            play = "波段偏空、緩跌(陰跌) → 賣壓未清，不搶反彈；觀望，等波段轉強。"
        else:
            play = "波段偏空 → 保守、空手或減碼，等止穩或波段轉強。"
    else:
        play = "波段中性 → 快進快出、嚴設停損，不追高不摸底；看短線溫度抓買賣點。"
    if danger_vol:  play += "（量能:高檔爆量疑出貨，倉位偏多者降低積極度）"
    elif base_vol:  play += "（量能:低檔量能止跌，留意築底）"

    # ===== 極值偵測（噴出末端 / 急跌極值）=====
    extreme = ""
    if swing_temp >= 90 and (short_dir == "轉弱" or danger_vol or rsi_div == "頂背離"):
        extreme = "🔺 噴出末端警戒：結構極熱 + 出現轉弱/出貨/背離 → 慎防急速回檔（趨勢未破前不空，但別追、減碼控管）"
    elif swing_temp >= 90:
        extreme = "🔺 結構極熱（噴出區）：可續漲但很延伸 → 控管倉位、顧好停利，別重壓追"
    elif short_temp <= 15 and panic and stabilized:
        extreme = "🔻 急跌極值＋已止穩：常見兇猛反彈 → 可逆勢小搶（嚴停、目標保守、不轉波段）"
    elif short_temp <= 15 and panic:
        extreme = "🔻 急跌極值（未止穩）：別接刀 → 等爆量/長下影/翻紅止穩再評估"

    # ===== 變盤 / 風險警示 =====
    warns = []
    if squeeze: warns.append("均線帶寬極窄（過去最窄20%）→ 變盤在即，留意帶量突破方向")
    if contraction and not squeeze: warns.append("波動壓縮（ATR 低檔）→ 醞釀變盤")
    if short_dir == "轉弱": warns.append(f"短線轉弱：{short_note} → 今天不宜追高")
    if bias_warn.startswith("過熱"): warns.append(f"10日乖離過熱（歷史{mk_rnd(b10_pctile)}%分位）→ 別追高")
    if bias_warn.startswith("超跌"): warns.append(f"10日乖離超跌（歷史{mk_rnd(b10_pctile)}%分位）→ 別追空")
    if swing_temp >= 80 and short_dir == "轉弱":
        warns.append(f"結構過熱(波段溫度{swing_i}) + 短線轉弱 → 回檔風險升高，別追高、控管倉位")
    if ya_pctile is not None and ya_pctile <= 10:
        warns.append("距年線長線超跌 → 留意中長線打底")
    if danger_vol: warns.append("高檔爆量但價滯漲/收黑 → 疑似出貨，慎防變盤")
    if vol_div.startswith("價創高量不跟"): warns.append("價創新高量不跟 → 追價力弱，留意假突破")
    if rsi_div == "頂背離": warns.append("RSI 頂背離 → 漲勢動能轉弱，留意反轉")
    if macd_div == "頂背離": warns.append("MACD 頂背離 → 漲勢動能轉弱，留意反轉")
    if obv_div == "頂背離": warns.append("OBV 量能頂背離 → 價漲量不跟，追價力弱")
    if mas[60] and price < mas[60]: warns.append("跌破季線(60日) → 中期轉弱")
    if mas[240] and price < mas[240]: warns.append("跌破年線(240日) → 長線轉空，最高警戒")
    if "爆量" in vp: warns.append("爆量 → 過熱或換手，慎防變盤")
    if short_temp >= 85: warns.append(f"短線溫度 {short_i}（過熱）→ 別追高、留意拉回")
    if short_temp <= 15: warns.append(f"短線溫度 {short_i}（過冷）→ " + ("急跌未止穩，別接刀" if (panic and not stabilized) else ("急跌已止穩，可逆勢小搶嚴停" if (panic and stabilized) else "留意打底，等止穩")))
    if sig_d == "賣出": warns.append("收盤價訊號：日線今日觸發「賣出」（跌破前2日收盤低點）")
    if sig_d == "買進": warns.append("收盤價訊號：日線今日觸發「買進」（突破前2日收盤高點）")
    if not warns: warns.append("無明顯變盤/風險警訊")

    # ===== 文字報告 =====
    L = []
    L.append("="*52)
    L.append(f"  📊 大盤分析（加權指數）  資料日期 {DATA_DATE}（產出 {NOW}）")
    L.append("="*52)
    L.append(f"  指數 {mk_rnd(price,2)}   {'▲' if chg>=0 else '▼'}{mk_rnd(abs(chg),2)} ({mk_rnd(chgp,2)}%)")
    L.append("")
    L.append(f"  ★ 收盤價買賣訊號（同天天app/V27）")
    L.append(f"    日線：{sig_d_txt}　週線：{sig_w_txt}")
    if sig_d in ("持有", "買進"):
        L.append(f"    明日收盤 跌破 {sig_lo2} → 賣出；守住則續抱")
    else:
        L.append(f"    明日收盤 突破 {sig_hi2} → 買進；未突破續空手")
    L.append("")
    L.append(f"  ▶ 波段方向（中長線）：{wave_dir}（結構分 {wave}／信心 {conf}）")
    L.append(f"  ▶ 短線時機（今日）　：{short_dir}（{short_note}）")
    L.append(f"  ▶ 操作基調：{tone}")
    L.append("")
    L.append(f"  🌡 波段溫度 {swing_i}/100  {swing_bar}  {swing_band}（中長線結構）")
    if struct_mom is not None:
        _mtag = "加熱中" if struct_mom>=60 else "降溫中" if struct_mom<=40 else "持平"
        L.append(f"     波段組成：距年線分位{mk_rnd(ya_pctile)}% / 帶寬分位{mk_rnd(band_pctile)}% / 60乖離分位{mk_rnd(b60_pctile)}% / 結構動能{mk_rnd(struct_mom)}（{_mtag}）")
    L.append(f"  🌡 短線溫度 {short_i}/100  {short_bar}  {short_band}（今日過熱/拉回）")
    L.append(f"     組合判讀：{play}")
    if short_temp < 40 or panic:
        L.append(f"     降溫路徑：{decline_path}／止穩：{stab_label}")
    if extreme:
        L.append(f"  {extreme}")
    L.append("")
    L.append(f"  趨勢  週:{tr_w}  日:{tr_d}  60分:{tr_h}")
    L.append(f"  均線  排列:{ma_arr}")
    L.append(f"        MA5 {mk_rnd(mas[5])} / MA20 {mk_rnd(mas[20])} / 季線 {mk_rnd(mas[60])} / 年線 {mk_rnd(mas[240])}")
    L.append(f"  帶寬  {band_state}")
    if ya_bias is not None:
        L.append(f"  長線  距年線 {mk_rnd(ya_bias,1)}%（分位{mk_rnd(ya_pctile)}%）")
    L.append(f"  量能  位階:{vol_level}   量價:{vp}   OBV:{obv_trend}")
    if vol_state not in ("—", "無量資料"): L.append(f"        {vol_state}")
    if vol_div not in ("無", "無量資料"): L.append(f"        量價背離:{vol_div}")
    L.append(f"  乖離  10日:{mk_rnd(b10,2)}%(分位{mk_rnd(b10_pctile)}%)  20日:{mk_rnd(b20,2)}%(分位{mk_rnd(b20_pctile)}%)  60日:{mk_rnd(b60,2)}%(分位{mk_rnd(b60_pctile)}%) → {bias_warn}")
    L.append(f"  指標  KD {mk_rnd(k_now)}/{mk_rnd(d_now)}（{kd_state}）  RSI {mk_rnd(rsi_now)}  MACD {macd_state}")
    L.append(f"        背離 → MACD:{macd_div}  RSI:{rsi_div}  OBV:{obv_div}")
    L.append(f"  結構  區間位置 {mk_rnd(rng_pos)}%（0=近低 100=近高）{'  創60日新高' if new_high else ''}{'  創60日新低' if new_low else ''}{('  '+gap) if gap else ''}")
    L.append(f"  K線   {cline}")
    L.append("")
    L.append(f"  壓力 {res}    支撐 {sup}")
    L.append(f"  波段關卡  站上 {turn_up} 偏多轉強｜跌破 {turn_down} 偏空轉弱")
    L.append(f"  短線關卡  站上 {short_up} 短多轉強｜跌破 {short_down} 短空轉弱（日內/明日參考）")
    L.append(f"  訊號關卡  收盤突破 {sig_hi2} 買進｜收盤跌破 {sig_lo2} 賣出（2日收盤訊號）")
    L.append("")
    L.append("  ⚠ 警示")
    for w in warns: L.append(f"    • {w}")
    L.append("="*52)
    report_text = "\n".join(L)

    # ===== JSON =====
    data = {
        "產出時間": NOW, "日期": DATA_DATE, "指數": "加權指數",
        "收盤": mk_rnd(price,2), "漲跌": mk_rnd(chg,2), "漲跌幅": mk_rnd(chgp,2),
        "收盤價訊號": {"日線": sig_d, "日線天數": cnt_d, "週線": sig_w, "週線週數": cnt_w,
                "買進關卡": sig_hi2, "賣出關卡": sig_lo2},
        "波段方向": wave_dir, "波段分數": wave, "信心": conf,
        "短線時機": short_dir, "短線註記": notes_st,
        "操作基調": tone,
        "波段溫度": {"分數": swing_i, "等級": swing_band,
                "組成": {"距年線分位": mk_rnd(ya_pctile), "帶寬分位": mk_rnd(band_pctile), "60日乖離分位": mk_rnd(b60_pctile), "結構動能": mk_rnd(struct_mom)}},
        "短線溫度": {"分數": short_i, "等級": short_band,
                "組成": {"RSI": mk_rnd(rsi_now), "K": mk_rnd(k_now), "10日乖離分位": mk_rnd(b10_pctile), "區間位置": mk_rnd(rng_pos)}},
        "組合判讀": play,
        "降溫路徑": decline_path, "止穩": stab_label,
        "趨勢": {"週": tr_w, "日": tr_d, "60分": tr_h, "突破訊號": sig_app_txt},
        "均線": {"MA5": mk_rnd(mas[5]), "MA10": mk_rnd(mas[10]), "MA20": mk_rnd(mas[20]),
                "季線": mk_rnd(mas[60]), "半年線": mk_rnd(mas[120]), "年線": mk_rnd(mas[240]),
                "排列": ma_arr, "帶寬": band_state},
        "長線乖離": {"距年線": mk_rnd(ya_bias,1) if ya_bias is not None else None, "分位": mk_rnd(ya_pctile)},
        "量價": vp, "OBV": obv_trend,
        "量能": {"位階": vol_level, "判讀": vol_state, "量價背離": vol_div,
                "今量對20日均量": mk_rnd(vr20,2) if vr20 is not None else None, "量分位": mk_rnd(vol_pctile)},
        "乖離": {"10日": mk_rnd(b10,2), "20日": mk_rnd(b20,2), "60日": mk_rnd(b60,2),
                "10日分位": mk_rnd(b10_pctile), "20日分位": mk_rnd(b20_pctile), "60日分位": mk_rnd(b60_pctile), "警示": bias_warn},
        "指標": {"KD": f"{mk_rnd(k_now)}/{mk_rnd(d_now)}", "KD狀態": kd_state, "RSI": mk_rnd(rsi_now),
                "MACD": macd_state, "背離": {"MACD": macd_div, "RSI": rsi_div, "OBV": obv_div}},
        "結構": {"區間位置": mk_rnd(rng_pos), "創60日新高": bool(new_high), "創60日新低": bool(new_low), "缺口": gap or "無"},
        "K線": cline,
        "關鍵價位": {"壓力": res, "支撐": sup, "轉多關卡": turn_up, "轉空關卡": turn_down,
                "短線轉強": short_up, "短線轉弱": short_down},
        "極值偵測": extreme,
        "警示": warns,
    }
    data["資料修正"] = _fixes      # v7.9 新增（前端顯示資料校正說明用）
    data["資料診斷"] = _diag
    return data




def mk_analyze(_debug=None):
    tw_now = datetime.now(pytz.timezone("Asia/Taipei"))
    t0 = time.time()
    with _MkTPE(max_workers=2) as ex:
        f_tw = ex.submit(mk_fetch_twse, tw_now)
        df_d, df_w, df_h, hist = mk_fetch_frames()
        try: twse = f_tw.result(timeout=12)
        except Exception: twse = None
    t1 = time.time()
    data = mk_analyze_core(df_d, df_w, df_h, hist, tw_now, twse, _debug)
    t2 = time.time()
    data["計算耗時"] = {"抓資料秒": round(t1 - t0, 2), "計算秒": round(t2 - t1, 2),
                    "證交所校正": bool(twse and twse.get('ohlc'))}
    return _clean_json(data)

_MK_CACHE = {'t': 0.0, 'data': None, 'snap_meta': None}
_MK_LOCK = _mk_threading.Lock()
_MK_TTL = 12 * 60   # 快取 12 分鐘

@app.route('/api/market-calc', methods=['GET'])
def market_calc():
    """v7.28：大盤分析（優先讀盤後快照，?refresh=1 強制即時重算；唯讀不寫外部）"""
    refresh = request.args.get('refresh') == '1'
    now = time.time()
    c = _MK_CACHE
    if not refresh:
        snap, snap_ts, snap_meta = _snap_try_load('market-calc', mem_ts=c['t'])
        if snap and isinstance(snap.get('market'), dict):
            with _MK_LOCK:
                c['data'] = snap['market']; c['t'] = snap_ts; c['snap_meta'] = snap_meta
            return jsonify({
                'ok': True, 'market': snap['market'], 'cached': True,
                'from_snapshot': True,
                'snapshot_time': (snap_meta or {}).get('generated_at_tw', ''),
                'snapshot_label': _snap_format_label(snap_meta),
                'age_sec': max(0, int(time.time() - snap_ts)),
            })
    if c['data'] is not None and (now - c['t'] < _MK_TTL) and not (refresh and now - c['t'] > 60):
        resp = {'ok': True, 'market': c['data'], 'cached': True, 'age_sec': int(now - c['t'])}
        if c.get('snap_meta'):
            resp['from_snapshot'] = True
            resp['snapshot_time'] = c['snap_meta'].get('generated_at_tw', '')
            resp['snapshot_label'] = _snap_format_label(c['snap_meta'])
        return jsonify(resp)
    with _MK_LOCK:
        if c['data'] is not None and time.time() - c['t'] < 60 and not refresh:
            return jsonify({'ok': True, 'market': c['data'], 'cached': True, 'age_sec': int(time.time() - c['t'])})
        try:
            data = mk_analyze()
            c['data'] = data; c['t'] = time.time(); c['snap_meta'] = None
            _snap_save_live('market-calc', {'ok': True, 'market': data})
            return jsonify({'ok': True, 'market': data, 'cached': False, 'age_sec': 0})
        except Exception as e:
            if c['data'] is not None:
                return jsonify({'ok': True, 'market': c['data'], 'cached': True, 'stale': True,
                                'age_sec': int(time.time() - c['t']), 'error': str(e)})
            return jsonify({'ok': False, 'error': str(e)}), 500


HTML_PAGE = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0">
<meta name="apple-mobile-web-app-capable" content="yes">
<title>天天STOCK</title>
<style>
* { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
html, body {
  background: #0d1b2a;
  color: #ffffff;
  font-family: -apple-system, 'SF Pro Text', sans-serif;
  min-height: 100vh;
  font-size: 15px;
}
.hdr {
  position: sticky; top: 0; z-index: 100;
  background: #0d1b2a;
  border-bottom: 1px solid #1e3a5f;
  padding: 10px 14px 0;
}
.hdr-top { display: flex; align-items: center; justify-content: space-between; margin-bottom: 10px; }
.logo { font-size: 16px; font-weight: 800; color: #38bdf8; letter-spacing: 1px; }
.hdr-btns { display: flex; gap: 6px; }
.hbtn {
  font-size: 12px; padding: 5px 11px;
  border: 1px solid #2d5480; border-radius: 20px;
  background: transparent; color: #ffffff; cursor: pointer;
}
.hbtn:active { background: #1e3a5f; }
.hbtn:disabled { opacity: .4; }
/* 模式切換：即時追蹤 / 每日戰報 */
.mode-switch { display: flex; gap: 6px; margin-bottom: 8px; }
.mode-btn {
  flex: 1; padding: 8px; font-size: 14px; font-weight: 700;
  background: #132338; border: 1px solid #1e3a5f; border-radius: 10px;
  color: #7aa8d0; cursor: pointer; font-family: inherit;
}
.mode-btn.active { background: #38bdf8; color: #04223a; border-color: #38bdf8; }
.tabs { display: flex; gap: 4px; overflow-x: auto; scrollbar-width: none; padding-bottom: 0; }
.tabs::-webkit-scrollbar { display: none; }
.tab {
  flex-shrink: 0; padding: 7px 14px 8px;
  font-size: 13px; font-weight: 500;
  color: #ffffff; cursor: pointer;
  border-bottom: 2px solid transparent;
  white-space: nowrap; background: none;
  border-top: none; border-left: none; border-right: none;
}
.tab.active { color: #38bdf8; border-bottom-color: #38bdf8; font-weight: 700; }
.tab.sorting { border: 1px dashed rgba(56,189,248,.55); border-radius: 8px; margin: 2px 0; }
.tab.picked { background: #38bdf8; color: #04223a; border-radius: 8px; font-weight: 700; }
.tab-sort { color: #ff9f0a; font-weight: 700; }
.main { padding: 12px 0 80px; max-width: 540px; margin: 0 auto; }
.grp-bar { display: flex; align-items: center; gap: 8px; padding: 0 14px; margin-bottom: 4px; }
.grp-name-inp {
  flex: 1; background: transparent; border: none;
  color: #ffffff; font-size: 16px; font-weight: 700;
  padding: 4px 0; font-family: inherit;
  border-bottom: 1px dashed #2d5480;
}
.grp-name-inp:focus { outline: none; border-bottom-color: #38bdf8; }
.scan-btn {
  padding: 6px 16px; background: #38bdf8; color: #000;
  border: none; border-radius: 20px; font-size: 13px; font-weight: 700; cursor: pointer;
}
.scan-btn:disabled { background: #1e3a5f; color: #ffffff; cursor: default; }
.upd-time { font-size: 12px; color: #38bdf8; padding: 0 14px 8px; }
.add-row { display: flex; gap: 8px; padding: 0 14px 10px; }
.add-inp {
  flex: 1; background: #132338; border: 1px solid #1e3a5f;
  border-radius: 10px; padding: 9px 12px;
  color: #ffffff; font-size: 14px;
}
.add-inp::placeholder { color: #7aa8d0; }
.add-inp:focus { outline: none; border-color: #38bdf8; }
.add-btn {
  width: 42px; background: #132338; border: 1px solid #1e3a5f;
  border-radius: 10px; color: #38bdf8; font-size: 22px; cursor: pointer;
  display: flex; align-items: center; justify-content: center;
}
.tbl-hdr {
  display: flex; align-items: center;
  padding: 4px 14px; border-bottom: 1px solid #1e3a5f; margin-bottom: 2px;
}
.tbl-hdr span { font-size: 12px; color: #38bdf8; }
.col-id    { width: 70px; }
.col-price { width: 56px; text-align: right; }
.col-sig   { flex: 1; padding-left: 10px; }
.col-del   { width: 24px; }
.row {
  display: flex; align-items: center;
  padding: 11px 14px; border-bottom: 1px solid #132338;
}
.row:active { background: #132338; }
.r-id-wrap { width: 70px; display: flex; flex-direction: column; gap: 2px; }
.r-id { font-size: 16px; font-weight: 700; color: #38bdf8; font-variant-numeric: tabular-nums; }
.r-name { font-size: 14px; color: #ffd60a; white-space: nowrap; }
.r-price {
  width: 56px; text-align: right;
  font-size: 16px; font-weight: 600; color: #ffd60a;
  font-variant-numeric: tabular-nums;
}
.r-mid { flex: 1; padding-left: 10px; display: flex; flex-direction: column; gap: 4px; }
.sig-line { display: flex; align-items: baseline; gap: 5px; }
.sig-lbl  { font-size: 13px; color: #38bdf8; width: 16px; flex-shrink: 0; }
.sig-txt  { font-size: 15px; font-weight: 700; }
.sig-days { font-size: 13px; color: #ff9f0a; font-weight: 600; }
.ma-row   { display: flex; gap: 10px; }
.ma-item  { display: flex; flex-direction: column; align-items: flex-start; }
.ma-val   { font-size: 13px; font-weight: 600; font-variant-numeric: tabular-nums; }
.ma-lbl   { font-size: 11px; color: #38bdf8; }
.c-buy  { color: #ff453a; }   /* 台股：買進=漲=紅 */
.c-hold { color: #ffd60a; }
.c-sell { color: #30d158; }   /* 台股：賣出=跌=綠 */
.c-idle { color: #ffffff; }
.ma-up  { color: #ff453a; }   /* 站上均線=偏多=紅 */
.ma-dn  { color: #30d158; }   /* 跌破均線=偏空=綠 */
.ma-na  { color: #ffffff; }
.r-del {
  width: 24px; text-align: right;
  background: none; border: none;
  color: #ffffff; font-size: 16px; cursor: pointer; padding: 2px;
  align-self: flex-start; margin-top: 2px;
}
.r-del:active { color: #ff453a; }
.empty { padding: 40px 14px; text-align: center; color: #ffffff; font-size: 14px; line-height: 2.2; }
.loading { padding: 20px 14px; text-align: center; color: #ffffff; font-size: 13px; }
.card { position: relative; }
.card-del { position: absolute; top: 8px; right: 10px; background: none; border: none; color: #7aa8d0; font-size: 18px; cursor: pointer; padding: 2px 4px; line-height: 1; }
.card-del:active { color: #ff453a; }
.card-down { border-color: #0e6b6b; background: #0e2b2b; }
.tg-idle { background: rgba(122,168,208,.15); color: #7aa8d0; }
.ma-meta b { font-variant-numeric: tabular-nums; }
.tbl-hdr { display: none !important; }
/* ===== 每日戰報樣式 ===== */
.rpt-date { font-size: 12px; color: #7aa8d0; padding: 0 14px 4px; }
.rpt-src { font-size: 11px; padding: 0 14px 8px; }
.rpt-src.live { color: #34c759; } .rpt-src.cache { color: #ff9f0a; }
.card {
  background: #132338; border: 1px solid #1e3a5f; border-radius: 12px;
  padding: 11px 13px; margin: 0 14px 9px;
}
.card-row { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
.card-stk { display: flex; align-items: baseline; gap: 7px; flex-wrap: wrap; }
.card-nm { font-size: 16px; font-weight: 700; color: #ffffff; }
.card-cd { font-size: 11px; color: #38bdf8; font-variant-numeric: tabular-nums; }
.card-px { font-size: 18px; font-weight: 800; color: #ffd60a; font-variant-numeric: tabular-nums; }
.card-meta { margin-top: 8px; display: flex; flex-wrap: wrap; gap: 6px 14px; font-size: 12px; color: #7aa8d0; }
.card-meta b { color: #ffffff; font-weight: 600; }
.tg { display: inline-block; font-size: 11px; padding: 1px 7px; border-radius: 5px; font-weight: 700; }
.tg-buy { background: rgba(255,69,58,.18); color: #ff453a; }
.tg-sell { background: rgba(48,209,88,.18); color: #30d158; }
.tg-hold { background: rgba(255,214,10,.18); color: #ffd60a; }
.tg-go { background: rgba(56,189,248,.18); color: #38bdf8; }
.tg-rise { background: rgba(255,214,10,.22); color: #ffd60a; }
.tg-warn { background: rgba(255,159,10,.18); color: #ff9f0a; }
.ov { background: #132338; border: 1px solid #1e3a5f; border-radius: 14px; padding: 14px; margin: 0 14px 12px; }
.ov-bias { font-size: 22px; font-weight: 800; text-align: center; margin-bottom: 12px; }
.ov-grid { display: grid; grid-template-columns: repeat(2,1fr); gap: 8px; }
.ov-stat { background: #0d1b2a; border: 1px solid #1e3a5f; border-radius: 10px; padding: 9px 11px; }
.ov-k { font-size: 11px; color: #7aa8d0; } .ov-v { font-size: 20px; font-weight: 800; }
.ov-chips { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 10px; }
.ov-chip { font-size: 11px; background: #0d1b2a; border: 1px solid #1e3a5f; color: #ffd60a; padding: 2px 8px; border-radius: 6px; }
.rtoggle { display: flex; gap: 6px; padding: 0 14px; margin-bottom: 10px; }
.rtoggle button { flex: 1; background: #132338; border: 1px solid #1e3a5f; color: #7aa8d0; font-family: inherit; font-size: 13px; font-weight: 700; padding: 8px; border-radius: 9px; cursor: pointer; }
.rtoggle button.on { background: rgba(56,189,248,.16); border-color: #38bdf8; color: #38bdf8; }
.rpane { display: none; } .rpane.on { display: block; }
.pick { background: #0d1b2a; border: 1px solid #1e3a5f; border-radius: 9px; padding: 8px 10px; margin-top: 8px; }
.hist-overlay {
  position: fixed; inset: 0; z-index: 200;
  background: rgba(0,0,0,.6);
  display: none; align-items: flex-end;
}
.hist-overlay.open { display: flex; }
.hist-sheet {
  width: 100%; max-width: 540px; margin: 0 auto;
  background: #132338; border-radius: 18px 18px 0 0;
  border-top: 1px solid #1e3a5f;
  max-height: 70vh; display: flex; flex-direction: column;
}
.hist-top {
  display: flex; align-items: center; justify-content: space-between;
  padding: 14px 16px 10px; border-bottom: 1px solid #1e3a5f;
}
.hist-title { font-size: 15px; font-weight: 700; color: #ffffff; }
.hist-x { background: none; border: none; color: #ffffff; font-size: 22px; cursor: pointer; }
.sig-sheet { max-height: 84vh; }
.sig-body { overflow-y: auto; padding: 4px 16px 22px; }
.sig-sec { font-size: 14px; font-weight: 700; color: #38bdf8; margin: 16px 0 8px; }
.sig-sub { font-size: 11px; color: #7aa8d0; font-weight: 400; }
.sig-row { display: flex; align-items: flex-start; gap: 10px; padding: 8px 0; font-size: 13px; color: #dfe8f2; line-height: 1.55; border-bottom: 1px solid #0d1b2a; }
.sig-row b { color: #ffffff; }
.sig-tag { flex: 0 0 auto; min-width: 44px; text-align: center; padding: 3px 8px; border-radius: 6px; font-size: 12px; font-weight: 700; }
.sig-tag.buy  { background: rgba(52,199,89,.16); color: #34c759; }
.sig-tag.hold { background: rgba(255,214,10,.16); color: #ffd60a; }
.sig-tag.sell { background: rgba(255,69,58,.16);  color: #ff453a; }
.sig-tag.idle { background: rgba(255,255,255,.12); color: #ffffff; }
.sig-combo { font-size: 12.5px; color: #dfe8f2; padding: 8px 12px; margin: 7px 0; background: #0e1c30; border-left: 3px solid #38bdf8; border-radius: 6px; line-height: 1.55; }
.sig-combo b { color: #ffd60a; }
.sig-foot { font-size: 11px; color: #7aa8d0; margin-top: 16px; line-height: 1.6; padding-top: 12px; border-top: 1px solid #1e3a5f; }
.hist-list { overflow-y: auto; flex: 1; }
.h-date { font-size: 11px; color: #38bdf8; padding: 10px 16px 4px; }
.h-meta { font-size: 11px; color: #ffffff; padding: 0 16px 4px; }
.h-row {
  display: flex; align-items: center; gap: 10px;
  padding: 6px 16px; border-bottom: 1px solid #0d1b2a; font-size: 13px;
}
.h-id    { color: #38bdf8; width: 46px; font-weight: 600; }
.h-price { color: #ffffff; width: 50px; text-align: right; font-variant-numeric: tabular-nums; }
.hist-none { padding: 24px; text-align: center; color: #ffffff; font-size: 13px; }
.hist-clr {
  margin: 8px 14px; padding: 9px;
  border: 1px solid #1e3a5f; border-radius: 10px;
  background: none; color: #ffffff; font-size: 12px; cursor: pointer;
  width: calc(100% - 28px);
}
.bottomnav{position:fixed;bottom:0;left:0;right:0;z-index:120;display:flex;max-width:540px;margin:0 auto;background:#0a1a2e;border-top:1px solid #1e3a5f;padding:6px 2px calc(6px + env(safe-area-inset-bottom));}
.bottomnav button{flex:1;background:none;border:none;color:#7aa8d0;font-size:10.5px;font-family:inherit;padding:5px 1px;display:flex;flex-direction:column;align-items:center;gap:3px;cursor:pointer;border-radius:8px;}
.bottomnav button .ic{font-size:17px;line-height:1;}
.bottomnav button.on{color:#38bdf8;background:rgba(56,189,248,.12);}
.dash-wrap{padding:8px 10px 84px;max-width:540px;margin:0 auto;}
.dash-sec{margin-bottom:20px;}
.dash-sec-h{font-size:14px;font-weight:800;padding:6px 2px 8px;border-bottom:2px solid;margin-bottom:6px;}
.pick-sub{font-size:13px;font-weight:800;margin:4px 2px 6px;}
.pick-row{padding:9px 11px;margin-bottom:5px;background:rgba(255,214,10,.06);border-radius:8px;border-left:3px solid #ffd60a;cursor:pointer;}
.pick-row:active{background:rgba(255,214,10,.14);}
.pick-top{display:grid;grid-template-columns:52px 1fr 60px 52px 50px 50px;gap:5px;align-items:center;font-size:13px;}
.pk-nm{color:#ffd60a;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.pk-pr{font-weight:700;text-align:right;}
.pk-ch{text-align:right;font-size:11px;}
.pk-sg{text-align:center;font-weight:700;font-size:11px;}
.pick-why{font-size:12px;color:#cdd9e5;margin-top:5px;line-height:1.5;}
.pick-none{font-size:12.5px;color:#7aa8d0;padding:7px 4px 10px;}
.dash-cat{display:flex;align-items:center;justify-content:space-between;gap:8px;margin:6px 2px 2px;padding:9px 11px;background:rgba(56,189,248,.06);border-radius:7px;cursor:pointer;user-select:none;}
.dash-cat:active{background:rgba(56,189,248,.16);}
.dash-cat.open{background:rgba(56,189,248,.11);}
.dash-cat-t{font-size:13px;color:#cdd9e5;font-weight:700;}
.dash-cat-n{font-size:11px;color:#0d1b2a;background:#7aa8d0;border-radius:10px;padding:1px 9px;font-weight:800;}
.dash-mini{display:flex;flex-direction:column;gap:3px;margin:3px 2px 8px;}
.dmini{display:grid;grid-template-columns:50px 1fr 58px 52px 52px 52px;gap:4px;align-items:center;padding:7px 8px;background:rgba(56,189,248,.05);border-radius:6px;font-size:12.5px;cursor:pointer;}
.dmini:active{background:rgba(56,189,248,.16);}
.dm-id{color:#38bdf8;font-weight:700;}
.dm-nm{color:#ffd60a;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.dm-pr{font-weight:700;text-align:right;}
.dm-ch{text-align:right;font-size:11px;}
.dm-sg{text-align:center;font-weight:700;font-size:11px;}
.five-btn{margin:6px 10px 4px;padding:6px 14px;background:rgba(56,189,248,.12);border:1px solid rgba(56,189,248,.35);color:#38bdf8;border-radius:7px;font-size:12px;font-family:inherit;cursor:pointer;}
.five-btn:active{background:rgba(56,189,248,.28);}
.five-box{display:none;margin:2px 10px 10px;padding:11px 13px;background:#0e1c30;border-radius:9px;border:1px solid #1e3a5f;}
.fv-head{font-size:12px;color:#cdd9e5;padding-bottom:9px;margin-bottom:9px;border-bottom:1px solid #1e3a5f;line-height:1.7;}
.fv-sec{margin-bottom:11px;}
.fv-t{font-size:13px;font-weight:800;margin-bottom:4px;}
.fv-b{font-size:12px;color:#c8d6e5;line-height:1.75;}
.fv-loading{font-size:12px;color:#7aa8d0;padding:10px 0;text-align:center;}
.imp-bar{padding:8px 14px 4px;}
.imp-btn{width:100%;background:#132338;border:1px solid #1e3a5f;color:#38bdf8;font-family:inherit;font-size:13px;font-weight:700;padding:10px;border-radius:10px;cursor:pointer;}
.imp-panel{margin-top:8px;}
.imp-box{width:100%;height:90px;background:#132338;border:1px solid #1e3a5f;border-radius:10px;color:#cfe0f0;font-size:12px;padding:9px;font-family:monospace;box-sizing:border-box;}
.imp-do{margin-top:8px;width:100%;background:#38bdf8;color:#04223a;border:none;border-radius:10px;padding:10px;font-size:14px;font-weight:700;cursor:pointer;}

/* v7.8：漲跌幅前50、精選3+5 */
.tab-x{border-color:rgba(255,214,10,.45)!important;color:#ffd60a!important;}
.tab-x.active{background:#ffd60a!important;color:#04223a!important;}
.x-title{flex:1;font-size:16px;font-weight:800;color:#e6edf5;padding:6px 2px;}
.x-opt{padding:2px 14px 6px;font-size:12px;color:#7aa8d0;}
.x-opt select{background:#132338;color:#cfe0f0;border:1px solid #1e3a5f;border-radius:6px;padding:3px 6px;font-family:inherit;}
.x-sec{margin:14px 14px 6px;font-size:13px;font-weight:800;color:#38bdf8;border-left:3px solid #38bdf8;padding-left:8px;}
.x-note{margin:4px 14px;font-size:11.5px;color:#9fb6cc;line-height:1.7;}
.mv-tbl{margin:4px 10px;border:1px solid #1e3a5f;border-radius:10px;overflow:hidden;}
.mv-row{display:grid;grid-template-columns:26px 44px 1.3fr 58px 74px 58px 1.2fr;gap:4px;align-items:center;padding:7px 8px;font-size:12.5px;border-top:1px solid #16304d;color:#cdd9e5;cursor:pointer;}
.mv-row:first-child{border-top:none;}
.mv-hdr{background:#132338;color:#7aa8d0;font-size:11px;cursor:default;}
.mv-rk{color:#7aa8d0;font-size:11px;}
.mv-nm small{display:block;color:#6f8fae;font-size:10px;}
.mv-gp{font-size:10.5px;color:#9fb6cc;line-height:1.4;}
.mv-gp b{color:#ffd60a;font-weight:700;}
.pk-wrap{overflow-x:auto;margin:4px 10px;border:1px solid #1e3a5f;border-radius:10px;}
.pk-t{border-collapse:collapse;font-size:12px;color:#cdd9e5;min-width:980px;width:100%;}
.pk-t th{background:#132338;color:#7aa8d0;font-weight:700;padding:6px 6px;text-align:left;white-space:nowrap;font-size:11px;}
.pk-t td{padding:6px 6px;border-top:1px solid #16304d;vertical-align:top;line-height:1.5;}
.pk-t td.why{min-width:220px;font-size:11px;color:#a0b4c8;}
.pk-box{margin:6px 14px;padding:10px 12px;background:#0e1c30;border:1px solid #1e3a5f;border-radius:10px;font-size:12.5px;color:#cdd9e5;line-height:1.75;}
.pk-badge{display:inline-block;padding:1px 7px;border-radius:6px;font-size:11px;font-weight:800;margin-right:4px;}

/* v7.10：雙腳候選清單、持有收跌／空手收漲標籤與篩選 */
.dbl-ban{margin:6px 14px;padding:10px 12px;border-radius:10px;font-size:13px;font-weight:700;line-height:1.7;}
.dbl-ban.off{background:#2a2a2e;border:1px solid #55555c;color:#c7c7cc;}
.dbl-ban.on{background:#2a1212;border:1px solid #ff453a;color:#ffb4ae;}
.pk-t tr.dbl-grey td{opacity:.5;}
.pk-t tr.dbl-buy td{background:rgba(255,69,58,.10);}
.dbl-st{display:inline-block;padding:1px 7px;border-radius:6px;font-size:11px;font-weight:800;white-space:nowrap;}
.dbl-st.s0{background:rgba(255,69,58,.2);color:#ff453a;}
.dbl-st.s1{background:rgba(255,214,10,.18);color:#ffd60a;}
.dbl-st.s2{background:rgba(56,189,248,.18);color:#38bdf8;}
.dbl-st.s3{background:rgba(122,168,208,.15);color:#7aa8d0;}
.tg-hdn{background:rgba(45,212,191,.18);color:#2dd4bf;}
.tg-fup{background:rgba(255,159,10,.20);color:#ff9f0a;}
.flt-bar{display:flex;flex-wrap:wrap;gap:6px;padding:4px 14px 2px;}
.flt-btn{background:#132338;color:#9fb6cc;border:1px solid #1e3a5f;border-radius:14px;padding:4px 11px;font-size:12px;font-family:inherit;cursor:pointer;}
.flt-btn.on{background:#38bdf8;color:#04223a;border-color:#38bdf8;font-weight:800;}

/* ════════ v7.11：全站可讀性（只改顏色／字級／行距；不改任何邏輯、版面結構）════════ */
:root{
  --bg:#0d1b2a; --surface:#132338; --surface2:#0e1c30; --zebra:#172a42; --line:#2f5278;
  --text:#f1f5f9;        /* 主要文字 */
  --text2:#dbe4ee;       /* 內文次要 */
  --sub:#cbd5e1;         /* 日期、註記、表頭等小字 */
  --accent:#7dd3fc;      /* 藍色標示（代號、標題） */
  --yellow:#ffe066;      /* 名稱、價格 */
  --up:#ff8585;          /* 台股：漲／多方＝紅（亮版） */
  --down:#4ade80;        /* 台股：跌／空方＝綠（亮版） */
  --orange:#ffc15a;
  --teal:#5eead4;
  --purple:#c4b5fd;
}
html, body { background: var(--bg); color: var(--text); font-size: 16px; line-height: 1.55; }
.hdr { background: var(--bg); }
.logo span { color: var(--sub) !important; font-size: 12px !important; }
.hbtn { color: var(--text); border-color: #4a719c; font-size: 13px; }
.hbtn:disabled { opacity: .85; color: var(--sub); }
.mode-btn { color: var(--text2); }
.tab { color: var(--text); font-size: 14.5px; font-weight: 600; }
.tab.active { color: var(--accent); }
.tab-sort { color: var(--orange); }
.grp-name-inp { color: var(--text); }
.add-inp { color: var(--text); font-size: 15px; }
.add-inp::placeholder { color: var(--sub); }
.upd-time { font-size: 13px; color: var(--accent); }
.tbl-hdr span { color: var(--sub); font-size: 13px; }
.r-id { color: var(--accent); }
.r-name, .r-price { color: var(--yellow); }
.sig-lbl, .ma-lbl { color: var(--accent); }
.sig-days { color: var(--orange); }
.c-buy, .ma-up { color: var(--up); }
.c-sell, .ma-dn { color: var(--down); }
.c-hold { color: var(--yellow); }
.r-del, .card-del { color: var(--sub); }
.empty, .loading { color: var(--text); font-size: 15px; line-height: 1.8; }
.card { line-height: 1.55; }
.card-nm { font-size: 17px; }
.card-cd { color: var(--accent); font-size: 12.5px; }
.card-px { color: var(--yellow); }
.card-meta { color: var(--sub); font-size: 13.5px; }
.card-meta b { color: var(--text); }
/* 狀態徽章：飽和底色＋深色字，對比高 */
.tg { font-size: 12.5px; padding: 2px 8px; }
.tg-buy  { background: #ff8585; color: #2a0606; }
.tg-sell { background: #4ade80; color: #03240f; }
.tg-hold { background: #ffd60a; color: #1a1400; }
.tg-idle { background: #cbd5e1; color: #0d1b2a; }
.tg-go   { background: #7dd3fc; color: #04223a; }
.tg-rise { background: #ffe066; color: #1a1400; }
.tg-warn { background: #ffc15a; color: #2a1200; }
.tg-hdn  { background: #5eead4; color: #04201c; }
.tg-fup  { background: #fb923c; color: #2a1200; }
.rpt-date { color: var(--sub); font-size: 13px; }
.ov-k { color: var(--sub); font-size: 12.5px; }
.ov-chip { color: var(--yellow); font-size: 12.5px; }
.rtoggle button { color: var(--text2); font-size: 14px; }
.rtoggle button.on { color: var(--accent); }
.sig-sub, .sig-foot { color: var(--sub); font-size: 12.5px; }
.sig-row { color: var(--text); font-size: 14.5px; line-height: 1.65; }
.sig-combo { color: var(--text); font-size: 14px; line-height: 1.65; }
.sig-tag { font-size: 13px; }
.sig-tag.buy  { background: #4ade80; color: #03240f; }
.sig-tag.hold { background: #ffd60a; color: #1a1400; }
.sig-tag.sell { background: #ff8585; color: #2a0606; }
.sig-tag.idle { background: #cbd5e1; color: #0d1b2a; }
.h-date { color: var(--accent); font-size: 12.5px; }
.h-meta { font-size: 12.5px; }
.h-row { font-size: 14px; }
.h-id { color: var(--accent); }
.hist-clr { color: var(--text); font-size: 13px; }
.bottomnav button { color: var(--sub); font-size: 12.5px; font-weight: 600; }
.bottomnav button.on { color: var(--accent); background: rgba(125,211,252,.16); }
.bottomnav button .ic { font-size: 18px; }
.pick-top, .dmini { font-size: 14px; }
.pk-nm, .dm-nm { color: var(--yellow); }
.pk-ch, .dm-ch, .pk-sg, .dm-sg { font-size: 12.5px; }
.pick-why { color: var(--text2); font-size: 13.5px; line-height: 1.6; }
.pick-none { color: var(--sub); font-size: 13.5px; }
.dash-cat-t { color: var(--text); font-size: 14.5px; }
.dash-cat-n { color: #0d1b2a; background: #cbd5e1; font-size: 12.5px; }
.dm-id { color: var(--accent); }
.five-btn { color: var(--accent); font-size: 13px; }
.fv-head { color: var(--text2); font-size: 13.5px; }
.fv-b { color: var(--text2); font-size: 13.5px; line-height: 1.8; }
.fv-loading { color: var(--sub); font-size: 13px; }
.imp-btn { color: var(--accent); font-size: 14px; }
.imp-box { color: var(--text); font-size: 13px; }
.x-title { color: var(--text); font-size: 17px; }
.x-opt { color: var(--sub); font-size: 13px; }
.x-opt select { color: var(--text); font-size: 13px; }
.x-note { color: var(--text2); font-size: 13px; line-height: 1.75; }
.mv-row { color: var(--text); font-size: 14px; }
.mv-hdr { color: var(--sub); font-size: 12.5px; }
.mv-rk { color: var(--sub); font-size: 12.5px; }
.mv-nm small { color: var(--sub); font-size: 11.5px; }
.mv-gp { color: var(--text2); font-size: 12px; }
.mv-gp b { color: var(--yellow); }
.pk-t { color: var(--text); font-size: 13.5px; line-height: 1.6; }
.pk-t th { color: var(--sub); font-size: 12.5px; background: #1a2f4a; }
.pk-t td { padding: 7px 6px; }
.pk-t td.why { color: var(--text2); font-size: 12.5px; }
.pk-t small, .mv-row small { color: var(--sub); font-size: 12px; }
.pk-box { color: var(--text); font-size: 14px; line-height: 1.8; }
.pk-badge { font-size: 12.5px; }
/* 斑馬紋：表格偶數列 */
.pk-t tr:nth-child(odd):not(:first-child) td { background: var(--zebra); }
.mv-row:nth-child(even):not(.mv-hdr) { background: var(--zebra); }
.dmini:nth-child(even) { background: rgba(125,211,252,.10); }
/* 雙腳：非多頭的灰列改成「淡化但仍清楚」＋觀察標記，不再用透明度 */
.dbl-ban { font-size: 14.5px; }
.dbl-ban.off { background: #26303b; border: 1px solid #8a97a6; color: var(--text); }
.dbl-ban.off span { color: var(--text2) !important; font-size: 13px !important; }
.dbl-ban.on { background: #3a1717; border-color: #ff8585; color: #ffd9d6; }
.pk-t tr.dbl-grey td { opacity: 1; color: var(--text2); }
.pk-t tr.dbl-grey td small { color: var(--sub); }
.pk-t tr.dbl-grey td.dm-id { color: #a5e3ff; }
.pk-t tr.dbl-grey td:nth-child(3)::after { content: "觀察"; display: inline-block; margin-top: 3px; padding: 0 6px; border: 1px solid #94a3b8; border-radius: 5px; font-size: 11.5px; font-weight: 700; color: var(--text2); }
.dbl-st { font-size: 12.5px; padding: 2px 8px; }
.dbl-st.s0 { background: #ff8585; color: #2a0606; }
.dbl-st.s1 { background: #ffd60a; color: #1a1400; }
.dbl-st.s2 { background: #7dd3fc; color: #04223a; }
.dbl-st.s3 { background: #cbd5e1; color: #0d1b2a; }
.flt-btn { color: var(--text2); font-size: 13px; }
.flt-btn.on { color: #04223a; }

/* 程式動態寫入的行內顏色 → 對應的高對比色（只改顯示顏色） */
[style^="color:#7aa8d0"],[style*=";color:#7aa8d0"],[style*="; color:#7aa8d0"],
[style^="color:#62788f"],[style*=";color:#62788f"],[style*="; color:#62788f"],
[style^="color:#8aa4c0"],[style*=";color:#8aa4c0"],[style*="; color:#8aa4c0"],
[style^="color:#8e8e93"],[style*=";color:#8e8e93"],[style*="; color:#8e8e93"],
[style^="color:#9fb6cc"],[style*=";color:#9fb6cc"],[style*="; color:#9fb6cc"],
[style^="color:#9fb2c6"],[style*=";color:#9fb2c6"],[style*="; color:#9fb2c6"],
[style^="color:#a0b4c8"],[style*=";color:#a0b4c8"],[style*="; color:#a0b4c8"],
[style^="color:#6f8fae"],[style*=";color:#6f8fae"],[style*="; color:#6f8fae"],
[style^="color:#caa84a"],[style*=";color:#caa84a"],[style*="; color:#caa84a"],
[style^="color:#c7c7cc"],[style*=";color:#c7c7cc"],[style*="; color:#c7c7cc"] { color: var(--sub) !important; }
[style^="color:#cdd9e5"],[style*=";color:#cdd9e5"],[style*="; color:#cdd9e5"],
[style^="color:#c9d6e5"],[style*=";color:#c9d6e5"],[style*="; color:#c9d6e5"],
[style^="color:#cfe0f0"],[style*=";color:#cfe0f0"],[style*="; color:#cfe0f0"] { color: var(--text) !important; }
[style^="color:#38bdf8"],[style*=";color:#38bdf8"],[style*="; color:#38bdf8"] { color: var(--accent) !important; }
[style^="color:#ff453a"],[style*=";color:#ff453a"],[style*="; color:#ff453a"],
[style^="color:#ff6b6b"],[style*=";color:#ff6b6b"],[style*="; color:#ff6b6b"] { color: var(--up) !important; }
[style^="color:#30d158"],[style*=";color:#30d158"],[style*="; color:#30d158"],
[style^="color:#34c759"],[style*=";color:#34c759"],[style*="; color:#34c759"],
[style^="color:#35c46f"],[style*=";color:#35c46f"],[style*="; color:#35c46f"],
[style^="color:#5bd17a"],[style*=";color:#5bd17a"],[style*="; color:#5bd17a"] { color: var(--down) !important; }
[style^="color:#ff9f0a"],[style*=";color:#ff9f0a"],[style*="; color:#ff9f0a"] { color: var(--orange) !important; }
[style^="color:#ffd60a"],[style*=";color:#ffd60a"],[style*="; color:#ffd60a"] { color: var(--yellow) !important; }
[style^="color:#a78bfa"],[style*=";color:#a78bfa"],[style*="; color:#a78bfa"] { color: var(--purple) !important; }
[style*="opacity:.8"], [style*="opacity:.85"], [style*="opacity: .8"], [style*="opacity:0.8"] { opacity: 1 !important; }
/* 行內小字 +1px */
[style*="font-size:10px"], [style*="font-size: 10px"] { font-size: 12px !important; }
[style*="font-size:10.5px"], [style*="font-size: 10.5px"] { font-size: 12px !important; }
[style*="font-size:11px"], [style*="font-size: 11px"] { font-size: 12.5px !important; }
[style*="font-size:11.5px"] { font-size: 13px !important; }
[style*="font-size:12px"], [style*="font-size: 12px"] { font-size: 13.5px !important; }
[style*="font-size:12.5px"] { font-size: 13.5px !important; }
[style*="font-size:13px"], [style*="font-size: 13px"] { font-size: 14px !important; }
/* 頂端按鈕字放大後避免換行擠壓 */
.hbtn { white-space: nowrap; padding: 5px 8px; }
.logo { white-space: nowrap; }

/* ════════ v7.11：今日決策首頁、底部導覽、「更多」選單 ════════ */
.dec-wrap { padding: 10px 12px 90px; max-width: 540px; margin: 0 auto; color: var(--text); }
.dec-h { font-size: 19px; font-weight: 800; margin: 4px 2px 10px; display: flex; justify-content: space-between; align-items: center; gap: 8px; }
.dec-h small { font-size: 12.5px; color: var(--sub); font-weight: 500; }
.dec-gate { background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 12px 14px; margin-bottom: 12px; }
.dec-q { font-size: 16px; font-weight: 800; color: var(--accent); margin-bottom: 8px; }
.dec-light { display: flex; align-items: center; gap: 12px; padding: 12px 14px; border-radius: 12px; font-size: 26px; font-weight: 900; line-height: 1.25; }
.dec-light .dot { font-size: 34px; line-height: 1; }
.dec-light.g { background: #0f3a22; border: 2px solid #4ade80; color: #d9ffe6; }
.dec-light.r { background: #451717; border: 2px solid #ff8585; color: #ffe1df; }
.dec-light.y { background: #3f3208; border: 2px solid #ffd60a; color: #fff4c2; }
.dec-light.w { background: #3b2308; border: 2px solid #ff9f0a; color: #ffe8c2; }
.dec-stop.y { background: #3f3208; border-color: #ffd60a; color: #fff4c2; }
.pk-rep-row td { background: #0d1c30 !important; padding: 6px 8px 9px !important; border-top: none !important; }
.pk-rep-det summary { cursor: pointer; font-size: 12.5px; font-weight: 700; color: #8ec5ff; list-style: none; padding: 2px 0; }
.pk-rep-det summary::-webkit-details-marker { display: none; }
.pk-rep-det summary::before { content: "▸ "; color: #ffd60a; }
.pk-rep-det[open] summary::before { content: "▾ "; color: #ffd60a; }
.pk-rep-list { display: flex; flex-direction: column; gap: 5px; margin-top: 6px; }
.pk-rep-item { background: #132742; border: 1px solid #23456e; border-radius: 8px; padding: 6px 9px; font-size: 12.5px; line-height: 1.55; color: #dce8f5; }
.pk-rep-item.short { border-color: #2c5f43; background: #10261e; }
.pk-rep-head { display: flex; flex-wrap: wrap; align-items: center; gap: 6px; }
.pk-rep-id { color: #7cc4ff; font-weight: 800; }
.pk-rep-nm { font-weight: 800; color: #fff; }
.pk-rep-tag { display: inline-block; padding: 0 5px; border-radius: 4px; font-size: 11px; font-weight: 700; background: #1f3b5c; color: #ffd60a; }
.pk-rep-tag.hot { background: #4a2c0a; color: #ffb340; }
.pk-rep-tag.reb { background: #1d3a4f; color: #7dd3fc; }
.pk-rep-act { color: #b7cde3; font-size: 12px; margin-top: 2px; }
.pk-rep-act b { color: #ffd60a; }
.pk-grp-hdr td { background: #17304f !important; color: #ffd60a; font-weight: 800; font-size: 13px; padding: 7px 8px !important; border-top: 2px solid #2b5485 !important; }
.dec-rep-line { margin-top: 5px; padding: 5px 8px; border-radius: 8px; background: #132742; border: 1px solid #23456e; font-size: 12.5px; color: #dce8f5; line-height: 1.5; }
.dec-rep-line b { color: #ffd60a; }
.dec-light small { display: block; font-size: 14px; font-weight: 600; margin-top: 3px; }
.dec-line { font-size: 14.5px; line-height: 1.7; margin-top: 8px; color: var(--text); }
.dec-line b { color: var(--yellow); }
.dec-sub { font-size: 13.5px; line-height: 1.7; color: var(--text2); margin-top: 4px; }
.dec-stop { margin-top: 10px; padding: 9px 12px; border-radius: 10px; background: #451717; border: 1px solid #ff8585; color: #ffe1df; font-size: 16px; font-weight: 800; text-align: center; }
.dec-warn { color: var(--orange); font-weight: 700; }
details.dec-fold { margin-bottom: 12px; }
 details.dec-fold > summary, details.dec-more > summary { cursor: pointer; list-style: none; padding: 11px 14px; border-radius: 12px; background: #1a2f4a; border: 1px solid var(--line); color: var(--text); font-size: 15.5px; font-weight: 800; }
details.dec-fold > summary::-webkit-details-marker, details.dec-more > summary::-webkit-details-marker, details.dec-stk > summary::-webkit-details-marker { display: none; }
details.dec-fold > summary::before, details.dec-more > summary::before { content: "▸ "; color: var(--accent); }
details.dec-fold[open] > summary::before, details.dec-more[open] > summary::before { content: "▾ "; }
details.dec-fold > summary + * { margin-top: 10px; }
.dec-grp { padding: 9px 0; border-top: 1px dashed var(--line); }
.dec-grp:first-of-type { border-top: none; }
.dec-grp .nm { font-size: 17px; font-weight: 800; color: var(--yellow); }
.dec-grp .sc { font-size: 15px; font-weight: 800; color: var(--text); margin-left: 6px; }
.dec-stk { background: var(--surface); border: 1px solid var(--line); border-radius: 12px; margin-bottom: 8px; }
.dec-stk > summary { cursor: pointer; list-style: none; padding: 10px 12px; }
.dec-stk .l1 { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; font-size: 16px; font-weight: 800; }
.dec-stk .l2 { font-size: 14px; line-height: 1.65; color: var(--text); margin-top: 4px; }
.dec-stk .l3 { font-size: 14px; line-height: 1.65; color: var(--text2); margin-top: 2px; }
.dec-stk .l3 b { color: var(--yellow); }
.dec-stk .dt { padding: 2px 12px 11px; border-top: 1px dashed var(--line); font-size: 13.5px; line-height: 1.7; color: var(--text2); }
.vb { display: inline-block; min-width: 34px; text-align: center; padding: 1px 9px; border-radius: 7px; font-size: 15px; font-weight: 900; }
.vb-buy { background: #ff8585; color: #2a0606; }
.vb-wait { background: #ffd60a; color: #1a1400; }
.vb-avoid { background: #cbd5e1; color: #0d1b2a; }
.sb-short { display: inline-block; padding: 1px 7px; border-radius: 6px; font-size: 12.5px; font-weight: 800; background: #4ade80; color: #03240f; }
.sb-long { display: inline-block; padding: 1px 7px; border-radius: 6px; font-size: 12.5px; font-weight: 800; background: #ff8585; color: #2a0606; }
.dec-stk .nm { color: var(--yellow); }
.dec-stk .cd { color: var(--accent); font-size: 14px; }
.dec-refresh { font-size: 13px; padding: 5px 12px; border-radius: 16px; border: 1px solid #4a719c; background: transparent; color: var(--text); font-family: inherit; cursor: pointer; }
.more-overlay { position: fixed; inset: 0; z-index: 210; background: rgba(0,0,0,.6); display: none; align-items: flex-end; }
.more-overlay.open { display: flex; }
.more-sheet { width: 100%; max-width: 540px; margin: 0 auto; background: var(--surface); border-radius: 18px 18px 0 0; border-top: 1px solid var(--line); padding: 8px 14px calc(18px + env(safe-area-inset-bottom)); max-height: 82vh; overflow-y: auto; }
.more-top { display: flex; align-items: center; justify-content: space-between; padding: 8px 2px 10px; border-bottom: 1px solid var(--line); margin-bottom: 10px; }
.more-top b { font-size: 17px; color: var(--text); }
.more-x { background: none; border: none; color: var(--text); font-size: 26px; cursor: pointer; }
.more-sec { font-size: 13.5px; font-weight: 800; color: var(--accent); margin: 10px 2px 6px; }
.more-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
.more-btn { background: #1a2f4a; border: 1px solid var(--line); color: var(--text); font-family: inherit; font-size: 15.5px; font-weight: 700; padding: 12px 10px; border-radius: 11px; cursor: pointer; text-align: left; }
.more-btn.on { border-color: var(--accent); color: var(--accent); }
.more-btn.full { grid-column: 1 / -1; }

/* ════════ v7.13：📐 22T 布林（22T 布林量化篩選；純資訊，不改原本訊號）════════ */
.shan-modes{display:flex;gap:6px;margin:6px 14px;flex-wrap:wrap;}
.shan-mbtn{flex:1;min-width:96px;padding:8px 6px;border-radius:10px;border:1px solid #1e3a5f;background:#0e1c30;color:#9fb6cc;font-size:12.5px;font-weight:700;cursor:pointer;}
.shan-mbtn.on{background:#173a5e;border-color:#38bdf8;color:#fff;}
.shan-ctl{margin:6px 14px;padding:8px 10px;background:#0e1c30;border:1px solid #1e3a5f;border-radius:10px;font-size:12px;color:#cdd9e5;line-height:2;}
.shan-ctl .lb{color:#7aa8d0;margin-right:4px;}
.shan-ctl select{background:#132338;color:#e6edf3;border:1px solid #2a4a6b;border-radius:6px;padding:2px 4px;font-size:12px;margin-right:10px;}
.shan-ctl label{margin-right:10px;white-space:nowrap;}
.shan-tag{display:inline-block;padding:1px 7px;border-radius:6px;font-size:11px;font-weight:800;margin:1px 3px 1px 0;white-space:nowrap;}
.shan-tag.tr{background:rgba(255,69,58,.2);color:#ff6b6b;}
.shan-tag.td{background:rgba(56,189,248,.18);color:#38bdf8;}
.shan-tag.hot{background:rgba(255,159,10,.18);color:#ff9f0a;}
.shan-sc{font-weight:800;font-size:13px;}
.shan-bd{display:block;font-size:10px;color:#7f9bb8;white-space:nowrap;}
.shan-help{margin:6px 14px;padding:8px 12px;background:#0e1c30;border:1px solid #1e3a5f;border-radius:10px;font-size:12px;color:#b8c7d6;line-height:1.75;}
.shan-help summary{cursor:pointer;color:#ffd60a;font-weight:700;}

/* ════════ v7.15：持有＋收跌 / 空手＋收漲 KPI 篩選卡 & RS 主流多空雷達 ════════ */
.flt-kpi-bar{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;padding:8px 14px 4px;}
.flt-kpi{background:#0e1c30;border:1.5px solid #1e3a5f;border-radius:12px;padding:9px 10px;text-align:left;cursor:pointer;font-family:inherit;color:#e6eef8;transition:border-color .15s,background .15s;}
.flt-kpi:hover{border-color:#38bdf8;}
.flt-kpi-top{display:flex;align-items:baseline;justify-content:space-between;gap:6px;}
.flt-kpi-t{font-size:13px;font-weight:800;color:#d6e4f2;}
.flt-kpi-n{font-size:18px;font-weight:900;font-variant-numeric:tabular-nums;color:#38bdf8;}
.flt-kpi-sub{font-size:11px;color:#8ea6be;margin-top:3px;line-height:1.35;}
.flt-kpi.hd .flt-kpi-n{color:#ff9f0a;}
.flt-kpi.fu .flt-kpi-n{color:#5ac8fa;}
.flt-kpi.on{background:#12304d;border-color:#38bdf8;box-shadow:0 0 0 1px rgba(56,189,248,.35) inset;}
.flt-kpi.hd.on{background:#2d200a;border-color:#ff9f0a;box-shadow:0 0 0 1px rgba(255,159,10,.35) inset;}
.flt-kpi.fu.on{background:#0c2b3c;border-color:#5ac8fa;box-shadow:0 0 0 1px rgba(90,200,250,.35) inset;}
@media (max-width:520px){.flt-kpi-bar{grid-template-columns:1fr 1fr;}.flt-kpi.all{grid-column:1 / -1;display:flex;align-items:center;justify-content:space-between;padding:7px 12px;}}

.rs-ban{margin:8px 14px;padding:12px 14px;border-radius:12px;border:1.5px solid #1e3a5f;background:#0e1c30;line-height:1.65;}
.rs-ban.bull{border-color:#ff453a;background:linear-gradient(135deg,#2a1216,#121e32);}
.rs-ban.cash{border-color:#ffd60a;background:linear-gradient(135deg,#2a240e,#121e32);}
.rs-ban.short{border-color:#30d158;background:linear-gradient(135deg,#0f291a,#121e32);}
.rs-ban-h{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;font-size:16px;font-weight:900;}
.rs-ban-sub{font-size:12.5px;color:#cfe0f0;margin-top:6px;}
.rs-kpi-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px;margin-top:10px;}
.rs-kpi{background:rgba(7,16,29,.65);border:1px solid rgba(122,168,208,.22);border-radius:9px;padding:7px 10px;}
.rs-kpi small{display:block;font-size:11px;color:#8ea6be;}
.rs-kpi b{font-size:14.5px;font-variant-numeric:tabular-nums;color:#f4f8fc;}
.rs-rules{margin:8px 14px;padding:9px 12px;border-radius:10px;background:#0c1829;border:1px solid #1a3150;font-size:12px;color:#b8cbe0;line-height:1.7;}
.rs-sec-h{margin:14px 14px 6px;font-size:14.5px;font-weight:800;display:flex;align-items:center;justify-content:space-between;gap:8px;}
.rs-sec-h.long{color:#ff6b6b;}
.rs-sec-h.short{color:#30d158;}
.rs-sec-h.watch{color:#ffd60a;}
.rs-badge{display:inline-block;padding:2px 7px;border-radius:999px;font-size:11px;font-weight:700;background:#162b45;color:#9cc2e6;}
.rs-quick-btn{display:inline-flex;align-items:center;gap:6px;margin-top:8px;background:#132a46;color:#ffd60a;border:1px solid rgba(255,214,10,.55);border-radius:10px;padding:7px 12px;font-size:13px;font-weight:800;cursor:pointer;font-family:inherit;}
.rs-quick-btn:hover{background:#1b3b62;}
.rs-mode-badge{display:inline-flex;align-items:center;gap:6px;margin:8px 14px 4px;padding:6px 11px;border-radius:9px;font-size:12px;font-weight:700;background:#0e223a;border:1px solid #254b75;color:#8cd3ff;line-height:1.5;}
.rs-mode-badge.fb{background:#2a1f0b;border-color:#7a5818;color:#ffd60a;}
.rs-heat-box{margin:8px 14px;padding:9px 12px;border-radius:10px;background:#0c1829;border:1px solid #1a3150;}
.rs-heat-title{font-size:12px;font-weight:800;color:#cfe0f0;margin-bottom:6px;}
.rs-heat-pills{display:flex;flex-wrap:wrap;gap:6px;}
.rs-heat-pill{display:inline-flex;align-items:center;gap:4px;padding:3px 9px;border-radius:999px;font-size:11.5px;font-weight:700;}
.rs-heat-pill.long{background:rgba(255,69,58,.16);border:1px solid rgba(255,107,107,.45);color:#ff9b96;}
.rs-heat-pill.short{background:rgba(48,209,88,.14);border:1px solid rgba(48,209,88,.45);color:#7ae89b;}
.rs-heat-pill small{opacity:.8;font-weight:500;}
/* v7.17：RS 雷達背景掃描進度條 */
.rs-prog{margin:14px;padding:16px 14px;border-radius:12px;background:#0c1829;border:1px solid #1a3150;text-align:center;}
.rs-prog-t{font-size:13.5px;font-weight:800;color:#cfe0f0;margin-bottom:10px;}
.rs-prog-bar{height:10px;border-radius:999px;background:#13243d;overflow:hidden;border:1px solid #1f3a5c;}
.rs-prog-fill{height:100%;width:0;background:linear-gradient(90deg,#0a84ff,#5ac8fa);transition:width .4s ease;}
.rs-prog-sub{font-size:11.5px;color:#7aa8d0;margin-top:8px;}
/* v7.18：D 版 Top-2 主流族群卡片、來源/首日徽章與距 MA20 風險標記 */
.rs-lead-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin:8px 14px;}
@media (max-width:680px){.rs-lead-grid{grid-template-columns:1fr;}}
.rs-lead-card{padding:10px 12px;border-radius:11px;background:#0c1829;border:1.5px solid #1a3150;}
.rs-lead-card.long{border-color:rgba(255,107,107,.5);background:linear-gradient(160deg,#201218,#0c1829);}
.rs-lead-card.short{border-color:rgba(48,209,88,.45);background:linear-gradient(160deg,#0f2319,#0c1829);}
.rs-lead-h{font-size:12.5px;font-weight:800;margin-bottom:7px;display:flex;align-items:center;justify-content:space-between;gap:6px;}
.rs-lead-card.long .rs-lead-h{color:#ff8a80;}
.rs-lead-card.short .rs-lead-h{color:#6ee79c;}
.rs-lead-item{padding:7px 9px;border-radius:8px;background:rgba(7,16,29,.65);border:1px solid rgba(122,168,208,.18);margin-top:6px;}
.rs-lead-top{display:flex;align-items:center;justify-content:space-between;gap:6px;font-size:13px;font-weight:800;color:#f0f6fc;}
.rs-lead-meta{font-size:11.5px;color:#8eb4d6;margin-top:3px;}
.rs-lead-empty{font-size:12px;color:#7aa8d0;padding:6px 2px;line-height:1.5;}
.rs-tag{display:inline-block;padding:1.5px 6px;border-radius:999px;font-size:10.5px;font-weight:800;line-height:1.35;margin-top:2px;white-space:nowrap;}
.rs-tag.theme-l{background:rgba(255,69,58,.2);border:1px solid rgba(255,107,107,.55);color:#ffb0aa;}
.rs-tag.theme-s{background:rgba(48,209,88,.18);border:1px solid rgba(48,209,88,.55);color:#8af0ab;}
.rs-tag.solo{background:rgba(122,168,208,.14);border:1px solid rgba(122,168,208,.35);color:#9cc2e6;}
.rs-tag.new-l{background:#123d26;border:1px solid #30d158;color:#7dff9f;}
.rs-tag.new-s{background:#3a240c;border:1px solid #ff9f0a;color:#ffd080;}
.rs-tag.streak{background:#15273e;border:1px solid #2b4e78;color:#9cc2e6;}
.rs-risk{display:inline-block;padding:1.5px 6px;border-radius:6px;font-size:10.5px;font-weight:800;margin-top:2px;white-space:nowrap;}
.rs-risk.low{background:rgba(48,209,88,.18);border:1px solid rgba(48,209,88,.55);color:#6ee79c;}
.rs-risk.mid{background:rgba(255,214,10,.16);border:1px solid rgba(255,214,10,.55);color:#ffe066;}
.rs-risk.high{background:rgba(255,69,58,.2);border:1px solid rgba(255,107,107,.6);color:#ff9b96;}

/* v7.19：族群標籤與 Top-2 主流卡片可點擊展開完整個股明細 */
button.rs-heat-pill{font-family:inherit;line-height:1.4;cursor:pointer;-webkit-appearance:none;appearance:none;touch-action:manipulation;transition:background .15s ease,border-color .15s ease,box-shadow .15s ease;}
button.rs-heat-pill:hover{filter:brightness(1.18);}
button.rs-heat-pill.long:hover{background:rgba(255,69,58,.3);border-color:rgba(255,138,128,.8);}
button.rs-heat-pill.short:hover{background:rgba(48,209,88,.28);border-color:rgba(110,231,156,.8);}
button.rs-heat-pill:focus-visible{outline:2px solid #5ac8fa;outline-offset:1px;}
button.rs-heat-pill.active{box-shadow:0 0 0 2px #ffd60a;}
button.rs-heat-pill.long.active{background:rgba(255,69,58,.42);color:#fff;border-color:#ffd60a;}
button.rs-heat-pill.short.active{background:rgba(48,209,88,.38);color:#fff;border-color:#ffd60a;}
.rs-heat-pill .rs-chev{font-size:10px;opacity:.9;margin-left:1px;}
.rs-heat-hint{font-weight:500;color:#7aa8d0;font-size:11px;}
.rs-lead-item.clickable{cursor:pointer;touch-action:manipulation;transition:background .15s ease,border-color .15s ease,box-shadow .15s ease;}
.rs-lead-item.clickable:hover{border-color:rgba(255,214,10,.6);background:rgba(19,42,70,.85);}
.rs-lead-item.clickable:focus-visible{outline:2px solid #5ac8fa;outline-offset:1px;}
.rs-lead-item.active{border-color:#ffd60a;box-shadow:0 0 0 1px rgba(255,214,10,.55) inset;background:rgba(19,42,70,.9);}
.rs-lead-more{display:inline-block;margin-top:4px;font-size:11px;font-weight:800;color:#ffd60a;}
.rs-sec-drawer{margin-top:10px;padding:8px 8px 6px;border-radius:10px;background:#081321;border:1px solid #2a4d78;animation:rsDrawerIn .18s ease;}
.rs-sec-drawer.lead{margin:0 14px 8px;}
.rs-sec-drawer.long{border-color:rgba(255,107,107,.55);}
.rs-sec-drawer.short{border-color:rgba(48,209,88,.5);}
.rs-sec-drawer .pk-wrap{margin:0;}
.rs-sec-drawer-h{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:2px 4px 7px;font-size:13px;font-weight:800;flex-wrap:wrap;}
.rs-sec-drawer.long .rs-sec-drawer-h{color:#ff9b96;}
.rs-sec-drawer.short .rs-sec-drawer-h{color:#7ae89b;}
.rs-sec-close{font-family:inherit;cursor:pointer;border:1px solid #3a5d86;background:#132a46;color:#cfe0f0;border-radius:8px;padding:3px 10px;font-size:12px;font-weight:800;touch-action:manipulation;}
.rs-sec-close:hover{background:#1b3b62;}
@keyframes rsDrawerIn{from{opacity:0;transform:translateY(-4px);}to{opacity:1;transform:none;}}

/* v7.20：⚡ 空頭期・逆勢最強主流小倉試單通道 */
.rs-probe{margin:8px 14px;padding:10px 12px;border-radius:11px;background:linear-gradient(160deg,#241a06,#0c1829);border:1.5px solid #ffd60a;}
.rs-probe.off{background:#0c1829;border:1px solid #2a4d78;padding:8px 12px;font-size:12px;color:#b8cbe0;line-height:1.6;}
.rs-probe.off b{color:#ffd60a;}
.rs-probe-h{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:13.5px;font-weight:800;color:#ffe066;margin-bottom:4px;}
.rs-probe-sub{font-size:12px;color:#dbe7f3;line-height:1.6;margin-bottom:6px;}
.rs-probe-t{margin:8px 2px 5px;font-size:12.5px;font-weight:800;}
.rs-probe-t.ok{color:#7dff9f;}
.rs-probe-t.wait{color:#ffd080;}
.rs-probe .pk-wrap{margin:0;}
.rs-probe-rule{margin-top:7px;font-size:11.5px;color:#9cc2e6;line-height:1.6;}


/* v7.23：🧭 分時雷達 */
.sir-box{margin:8px 10px 4px;padding:10px;background:#0b1728;border:1px solid #24507e;border-radius:12px;color:#dbe7f3;}
.sir-head{display:flex;justify-content:space-between;align-items:center;gap:8px;}
.sir-refresh{padding:6px 10px;border-radius:8px;border:1px solid #38bdf8;background:#12304f;color:#fff;font-weight:700;cursor:pointer;}
.sir-tabs{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0;}
.sir-btn{padding:7px 10px;border-radius:9px;border:1px solid #1e3a5f;background:#0e1c30;color:#bcd0e4;font-size:13px;font-weight:700;cursor:pointer;}
.sir-btn.on{background:#1d4e7a;border-color:#38bdf8;color:#fff;}
.sir-cus{display:inline-flex;align-items:stretch;}
.sir-cus .sir-btn{border-radius:9px 0 0 9px;}
.sir-del{border:1px solid #1e3a5f;border-left:none;border-radius:0 9px 9px 0;background:#2a1a22;color:#ff8a80;padding:0 7px;cursor:pointer;}
.sir-add{display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-size:12.5px;color:#9fb6cc;margin-bottom:6px;}
.sir-add input{width:170px;padding:6px 8px;border-radius:8px;border:1px solid #1e3a5f;background:#07111f;color:#fff;font-size:14px;}
.sir-hint{font-size:11px;color:#6f8fae;}
.sir-msg{margin:6px 0;}
.sir-err{margin:6px 0;color:#ff9f0a;font-size:13px;}
.sir-concl{margin:8px 0;padding:10px;border-radius:10px;background:#10243c;border-left:4px solid #ffd60a;}
.sir-meta{font-size:12.5px;color:#9fb6cc;}
.sir-px{color:#fff;font-size:18px;}
.sir-cline{font-size:15px;font-weight:700;line-height:1.55;margin:6px 0;color:#fff;}
.sir-tags{display:flex;flex-wrap:wrap;gap:6px;}
.sir-tag{font-size:12px;padding:3px 8px;border-radius:999px;background:#1a2f4a;color:#cfe3f7;}
.sir-tag.rg{background:#3a2f0b;color:#ffd60a;}
.sir-tag.tr{background:#3b1620;color:#ff9f9f;}
.sir-tag.nt{background:#2b2150;color:#d6c8ff;}
.sir-tag.dy{background:#0f3326;color:#8ff0b5;}
.sir-small{font-size:11.5px;color:#8fa9c4;margin-top:5px;line-height:1.5;}
.sir-sec{margin:12px 0 6px;font-weight:800;color:#8fd3ff;font-size:14px;}
.sir-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;}
.sir-c{background:#0e1c30;border:1px solid #1e3a5f;border-radius:9px;padding:6px 8px;}
.sir-wide{grid-column:1 / -1;}
.sir-l{font-size:11.5px;color:#7aa8d0;}
.sir-v{font-size:15px;font-weight:800;color:#fff;}
.sir-s{font-size:11.5px;color:#9fb6cc;}
.sir-fib{margin-top:6px;font-size:12.5px;line-height:1.6;color:#dbe7f3;}
.sir-ov{color:#ffd60a;font-weight:800;}
.sir-t{font-size:12.5px;}
.sir-t td,.sir-t th{padding:5px 6px;white-space:nowrap;}
.sir-cur td{background:#3a3410;}
.sir-ovr td{background:#3a2a08;outline:1px solid #ffd60a;}
.sir-div{margin:12px 12px 2px;font-size:12.5px;color:#7aa8d0;border-top:1px dashed #24507e;padding-top:8px;}
@media (max-width:560px){.sir-grid{grid-template-columns:repeat(2,1fr);}.sir-cline{font-size:14px;}.sir-t{font-size:12px;}}

/* v7.26：✅ 全市場買訊總表 & 通用篩選列 */
.bt-bar{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:8px 0}
.bt-fbtn{padding:5px 10px;border-radius:16px;border:1px solid #2a4665;background:#102235;color:#cbd5e1;font-size:12px;font-weight:700;cursor:pointer}
.bt-fbtn.on{background:#1d4ed8;border-color:#60a5fa;color:#fff}
.bt-sort{padding:5px 8px;border-radius:8px;border:1px solid #2a4665;background:#0d1b2a;color:#e6eef7;font-size:12px}
.bt-tag{display:inline-block;padding:1px 6px;border-radius:10px;font-size:11px;font-weight:700;margin:1px 2px 1px 0;white-space:nowrap}
.bt-tag.main{background:#7c2d12;color:#fed7aa;border:1px solid #ea580c}
.bt-tag.solo{background:#1e293b;color:#cbd5e1;border:1px solid #475569}
.bt-tag.new{background:#991b1b;color:#fecaca;border:1px solid #ef4444}
.bt-tag.hot{background:#78350f;color:#fde68a;border:1px solid #f59e0b}
.bt-tag.watch{background:#1e3a8a;color:#bfdbfe;border:1px solid #3b82f6}
.bt-tag.reb{background:#064e3b;color:#a7f3d0;border:1px solid #10b981}
.bt-tag.stale{background:#3f3f46;color:#d4d4d8;border:1px solid #71717a}
.bt-banner{border-radius:12px;padding:12px 14px;margin:8px 0;border:1px solid #284664;background:#0f2134}
.bt-banner.bull{border-color:#22c55e;background:#0d281c}
.bt-banner.mid{border-color:#eab308;background:#27220d}
.bt-banner.weak{border-color:#f97316;background:#2a170d}
.bt-banner.bear{border-color:#ef4444;background:#2a1014}
/* v7.25：🔥 族群同步點火雷達 & 🚦 布林期貨多空燈 */
.ign-banner{background:linear-gradient(135deg,#1d1428,#101d30);border:1px solid #4c2d6e;border-radius:12px;padding:12px 14px;margin:8px 0}
.ign-card{background:#111c2b;border:1px solid #243850;border-radius:12px;padding:12px 14px;margin:10px 0}
.ign-card.first{border-color:#f97316;box-shadow:0 0 0 1px rgba(249,115,22,.22)}
.ign-head{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:8px}
.ign-th{font-size:15.5px;font-weight:800;color:#f1f5f9}
.ign-tag{display:inline-block;padding:3px 9px;border-radius:999px;font-size:11.5px;font-weight:800}
.ign-tag-first{background:rgba(249,115,22,.22);color:#fb923c;border:1px solid #f97316}
.ign-tag-streak{background:rgba(239,68,68,.2);color:#fca5a5;border:1px solid #ef4444}
.ign-tag-re{background:rgba(234,179,8,.18);color:#fde047;border:1px solid #ca8a04}
.ign-meta{font-size:12.5px;color:#9cc2e6;display:flex;flex-wrap:wrap;gap:12px;margin-bottom:8px}
.fl-banner{border-radius:12px;padding:14px 16px;margin:8px 0;border:1px solid #2a4058}
.fl-banner.bull{background:linear-gradient(135deg,#2a1216,#161c28);border-color:#ef4444}
.fl-banner.bear{background:linear-gradient(135deg,#0f2419,#111d2b);border-color:#22c55e}
.fl-banner.neutral{background:linear-gradient(135deg,#232012,#121c2a);border-color:#eab308}
.fl-title{font-size:17px;font-weight:800;color:#f8fafc}
.fl-rule{margin-top:6px;font-size:13px;color:#dbeafe;line-height:1.55}
.fl-kv-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:8px;margin:10px 0}
.fl-kv{background:#0f1926;border:1px solid #21344a;border-radius:10px;padding:10px 12px}
.fl-kv-l{font-size:11.5px;color:#8aa7c4}
.fl-kv-v{font-size:16px;font-weight:800;color:#f1f5f9;margin-top:2px}
.fl-kv-s{font-size:11.5px;color:#9fb6cc;margin-top:2px}
.fl-sym-bar{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0 10px} @media(max-width:520px){.fl-head>.x-title{flex:1 0 100%}.fl-head>.scan-btn:first-of-type{margin-left:auto}}
.fl-sym-btn{background:#132032;color:#b8d0e8;border:1px solid #27405c;border-radius:8px;padding:6px 12px;font-size:12.5px;cursor:pointer}
.fl-sym-btn.on{background:#1d4ed8;color:#fff;border-color:#60a5fa;font-weight:700}
.bv-note{padding:10px 12px;margin:8px 0;border:1px solid #854d0e;background:#241e10;border-radius:10px;color:#e2e8f0;font-size:12.5px;line-height:1.6}
.bv-filters{display:flex;gap:6px;flex-wrap:wrap;margin:10px 0}
.bv-filters .bv-on{background:#1d4ed8;color:#fff;border-color:#60a5fa}
.bv-table{min-width:0;width:100%}
.main:has(.bv-root){max-width:1120px}
.main:has(.bv-root) .x-note,.bv-note,.bv-filters{margin-left:10px;margin-right:10px}
.pk-t.bv-table td:nth-child(3)::after{content:none;display:none}
.bv-table th{white-space:normal}
.bv-filters select{max-width:100%}
@media(max-width:760px){
.bv-table{min-width:0;width:100%;display:block}
.bv-table thead{display:none}
.bv-table tbody{display:block}
.bv-table tr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);border:1px solid #243b55;border-radius:10px;margin:8px 0;padding:5px;background:#0f1c2d}
.bv-table td{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:3px;text-align:right;padding:6px;border:0;font-size:12px;min-width:0;overflow-wrap:anywhere}
.bv-table td:before{content:attr(data-label);color:#94a3b8;text-align:left;font-weight:400;margin-right:4px}
.bv-table td small{display:block;width:100%}
.bv-table td:nth-child(3){grid-column:1/-1}
}

.sr-tags{display:flex;gap:6px;flex-wrap:wrap;margin:6px 0}
.sr-tag{display:inline-block;padding:2px 8px;border-radius:999px;font-size:12px;font-weight:700;background:#1e293b;color:#e2e8f0;border:1px solid #334155}
.sr-tag.bull{background:#3b1319;color:#fca5a5;border-color:#ef4444}
.sr-tag.bear{background:#0f2b1c;color:#86efac;border-color:#22c55e}
.sr-tag.range{background:#2d2510;color:#fde047;border-color:#eab308}
.sr-tag.trend{background:#1e293b;color:#93c5fd;border-color:#3b82f6}
.sr-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:8px;margin-top:8px}
.sr-card{background:#0c1624;border:1px solid #243b55;border-radius:10px;padding:10px 12px}
.sr-card.main{border-color:#38bdf8;background:#0c1c2e}
.sr-card-h{font-size:12.5px;font-weight:800;color:#7dd3fc;margin-bottom:4px}
.sr-card-b{font-size:13px;color:#e2e8f0;line-height:1.55}
.sr-notrade{margin-top:8px;padding:8px 10px;background:#131c2b;border:1px dashed #334155;border-radius:8px;font-size:12px;color:#cbd5e1;line-height:1.5}
.sr-ladder{background:#0b1522;border:1px solid #21344a;border-radius:12px;padding:10px 12px;margin:10px 0}
.sr-ladder-h{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;margin-bottom:8px}
.sr-zone{border:1px solid #1e3148;border-radius:8px;margin:5px 0;background:#0f1c2d;overflow:hidden}
.sr-zone.res{border-left:4px solid #ef4444}
.sr-zone.sup{border-left:4px solid #22c55e}
.sr-zone>summary{list-style:none;cursor:pointer;padding:8px 10px;display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:13px;color:#f1f5f9}
.sr-zone>summary::-webkit-details-marker{display:none}
.sr-ztag{font-size:11px;font-weight:800;padding:2px 6px;border-radius:5px;min-width:30px;text-align:center}
.sr-ztag.res{background:#45151b;color:#fca5a5}
.sr-ztag.sup{background:#103521;color:#86efac}
.sr-zrange{font-weight:800;font-variant-numeric:tabular-nums;min-width:128px}
.sr-zdist{font-size:11.5px;color:#94a3b8;min-width:56px;font-variant-numeric:tabular-nums}
.sr-bar{flex:1;min-width:70px;height:8px;background:#17263a;border-radius:999px;overflow:hidden}
.sr-bar-fill{height:100%;border-radius:999px}
.sr-bar-fill.res{background:linear-gradient(90deg,#f97316,#ef4444)}
.sr-bar-fill.sup{background:linear-gradient(90deg,#10b981,#22c55e)}
.sr-zscore{font-size:12px;font-weight:700;color:#e2e8f0;min-width:86px;text-align:right;font-variant-numeric:tabular-nums}
.sr-zlines{padding:6px 12px 9px 14px;border-top:1px solid #1a2d44;background:#0a1320;font-size:12px;color:#cbd5e1;display:flex;flex-wrap:wrap;gap:6px}
.sr-chip{background:#132338;border:1px solid #243c5a;border-radius:6px;padding:2px 7px;font-variant-numeric:tabular-nums}
.sr-now{margin:7px 0;padding:8px 12px;border-radius:8px;background:linear-gradient(90deg,#172554,#0f2942);border:1px solid #38bdf8;color:#f8fafc;font-size:13px;font-weight:800;display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px}
@media(max-width:520px){.sr-zrange{min-width:105px;font-size:12.5px}.sr-zscore{min-width:68px;font-size:11.5px}}
/* v7.24：🔄 空頭跌深反彈・前主流回歸通道 */
.reb-banner{margin:8px 0 10px;padding:12px 14px;border-radius:12px;border:1px solid #24507e;background:#0e1c30;color:#dbe7f3;}
.reb-banner.on{border-color:#22c55e;background:linear-gradient(135deg,#0d261c,#0e1c30);}
.reb-banner.wait{border-color:#f59e0b;background:linear-gradient(135deg,#261e0d,#0e1c30);}
.reb-btop{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;}
.reb-light{font-size:16px;font-weight:800;color:#fff;}
.reb-bg-badge{font-size:12px;font-weight:700;padding:3px 9px;border-radius:999px;background:#1e3a5f;color:#cfe3f7;}
.reb-bg-badge.deep{background:#5c1d28;color:#ffd1d9;border:1px solid #f43f5e;}
.reb-conds{margin-top:8px;display:flex;flex-wrap:wrap;gap:6px;font-size:12px;}
.reb-cond{padding:3px 8px;border-radius:8px;background:#13243a;color:#8fa9c4;border:1px solid #1e3a5f;}
.reb-cond.hit{background:#123824;color:#86efac;border-color:#22c55e;font-weight:700;}
.reb-mantra{margin:8px 0 10px;padding:10px 12px;border-radius:10px;background:#10243c;border-left:4px solid #38bdf8;font-size:13px;font-weight:700;color:#e6f4ff;line-height:1.6;}
.reb-filters{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0;}
.reb-fbtn{padding:5px 10px;border-radius:999px;border:1px solid #24507e;background:#0e1c30;color:#bcd0e4;font-size:12px;font-weight:700;cursor:pointer;}
.reb-fbtn.on{background:#1d4e7a;border-color:#38bdf8;color:#fff;}
.reb-lvl{display:inline-block;padding:2px 7px;border-radius:6px;font-size:11.5px;font-weight:800;white-space:nowrap;}
.reb-lvl-ext{background:#7f1d1d;color:#fecaca;border:1px solid #ef4444;}
.reb-lvl-deep{background:#7c2d12;color:#fed7aa;border:1px solid #f97316;}
.reb-lvl-norm{background:#1e293b;color:#cbd5e1;border:1px solid #475569;}
.reb-st{display:inline-block;padding:2px 7px;border-radius:6px;font-size:11.5px;font-weight:700;white-space:nowrap;}
.reb-st-go{background:#14532d;color:#86efac;border:1px solid #22c55e;}
.reb-st-lock{background:#581c87;color:#e9d5ff;border:1px solid #a855f7;}
.reb-st-dip{background:#78350f;color:#fde68a;border:1px solid #f59e0b;}
.reb-st-hold{background:#1e3a5f;color:#bae6fd;border:1px solid #38bdf8;}
.reb-st-wait{background:#1e293b;color:#cbd5e1;border:1px solid #475569;}
.reb-prot-pill{display:inline-block;margin-top:3px;padding:2px 6px;border-radius:6px;background:#102a43;border:1px solid #38bdf8;color:#7dd3fc;font-size:10.5px;font-weight:700;white-space:nowrap;}
.reb-pcb-tag{display:inline-block;margin-left:3px;padding:1px 5px;border-radius:5px;background:#172554;color:#93c5fd;font-size:10px;font-weight:700;}

</style>
</head>
<body>

<div class="hdr">
  <div class="hdr-top">
    <div class="logo">天天STOCK <span style="font-size:10px;color:#7aa8d0;font-weight:400">v7.34</span></div>
    <div class="hdr-btns" id="trackBtns">
      <button class="hbtn" onclick="toggleSigHelp()">❔ 說明</button>
      <button class="hbtn" id="btnLoad" onclick="loadCloud()">⬇ 載雲端</button>
      <button class="hbtn" id="btnSave" onclick="saveCloud()">↑ 存雲端</button>
      <button class="hbtn" onclick="toggleHist()">≡ 歷史</button>
    </div>
  </div>
  <div class="tabs" id="tabs"></div>
</div>

<div class="main" id="main"></div>
<div class="main" id="rptMain" style="display:none"></div>
<div class="main" id="decMain" style="display:none"></div>
<div class="main" id="mktMain" style="display:none"></div>
<div class="main" id="dashMain" style="display:none"></div>

<nav class="bottomnav" id="bottomnav">
  <button data-view="decide" class="on" onclick="selectView('decide')"><span class="ic">🧭</span>今日決策</button>
  <button data-view="大盤" onclick="selectView('大盤')"><span class="ic">🌡</span>大盤</button>
  <button data-view="track" onclick="selectView('track')"><span class="ic">📈</span>自選</button>
  <button data-view="more" onclick="selectView('more')"><span class="ic">☰</span>更多</button>
</nav>

<div class="hist-overlay" id="histOverlay" onclick="closeHistBg(event)">
  <div class="hist-sheet">
    <div class="hist-top">
      <span class="hist-title">掃描歷史</span>
      <button class="hist-x" onclick="toggleHist()">×</button>
    </div>
    <div class="hist-list" id="histList"></div>
    <button class="hist-clr" onclick="clearHist()">清除所有歷史</button>
  </div>
</div>

<div class="hist-overlay" id="sigOverlay" onclick="closeSigBg(event)">
  <div class="hist-sheet sig-sheet">
    <div class="hist-top">
      <span class="hist-title">訊號說明</span>
      <button class="hist-x" onclick="toggleSigHelp()">×</button>
    </div>
    <div class="sig-body">
      <div class="sig-sec">日線訊號 <span class="sig-sub">短線進出節奏</span></div>
      <div class="sig-row"><span class="sig-tag buy">買進</span><span>今日收盤突破<b>前兩日高點</b>，短線轉強、出現進場點。</span></div>
      <div class="sig-row"><span class="sig-tag hold">持有</span><span>續抱中、尚未跌破前兩日低點，抱牢不動。</span></div>
      <div class="sig-row"><span class="sig-tag sell">賣出</span><span>今日收盤跌破<b>前兩日低點</b>，短線轉弱、該出場。</span></div>
      <div class="sig-row"><span class="sig-tag idle">空手</span><span>賣出後尚未再突破，空手觀望、等下一個買進。</span></div>

      <div class="sig-sec">週線訊號 <span class="sig-sub">波段方向</span></div>
      <div class="sig-row"><span class="sig-tag buy">買進</span><span>本週突破<b>前兩週高點</b>，波段翻多、中線可佈局。</span></div>
      <div class="sig-row"><span class="sig-tag hold">持有</span><span>波段續抱中，方向仍偏多。</span></div>
      <div class="sig-row"><span class="sig-tag sell">賣出</span><span>本週跌破<b>前兩週低點</b>，波段轉空、該減碼出場。</span></div>
      <div class="sig-row"><span class="sig-tag idle">空手</span><span>波段空手觀望，等波段翻多再進。</span></div>

      <div class="sig-sec">日週搭配看 <span class="sig-sub">實戰重點</span></div>
      <div class="sig-combo"><b>日買進 ＋ 週買進／持有</b>：短線與波段同方向，順勢做多最順手。</div>
      <div class="sig-combo"><b>日賣出 ＋ 週持有</b>：短線拉回但波段未壞，可能是洗盤，看週線守不守。</div>
      <div class="sig-combo"><b>日賣出 ＋ 週賣出</b>：短線與波段同步轉弱，果斷出場不留戀。</div>
      <div class="sig-combo"><b>日買進 ＋ 週賣出</b>：波段仍偏空、只是短線反彈，追高要小心。</div>

      <div class="sig-foot">訊號用「2 日高低點突破」計算：日線看日收盤、週線看週收盤，各自獨立判斷。盤中未收盤的 K 棒不列入計算。<br><br>均線標記：↗ 上揚、➡ 走平、↘ 下彎。😊 ＝ 股價接近「上揚中」的均線（3%內）＝支撐、回踩買點；⚠ ＝ 股價貼近「下彎中」的均線＝壓力、反彈減碼點。均線上揚是支撐、下彎是壓力，評分同時計算多方與空方條件（空頭排列、季線下彎、創10日新低皆會扣分）。</div>
    </div>
  </div>
</div>

<div class="more-overlay" id="moreOverlay" onclick="closeMore(event)">
  <div class="more-sheet">
    <div class="more-top"><b>更多</b><button class="more-x" onclick="closeMore()">×</button></div>
    <div id="moreList"></div>
  </div>
</div>

<script>
// ════════ v7.29：共用安全讀取（所有 fetch 自動套用）════════
// 伺服器或上游忙碌時可能回純文字（例如「Too Many Requests」）或 HTTP 429／5xx。
// 這裡統一：先讀文字再判斷是否為 JSON；非 JSON 或 429／5xx 時以白話提示「資料計算中或伺服器忙碌，x 秒後自動重試」，
// GET 依 5→10→20 秒退避重試最多 3 次；仍失敗則回傳 JSON 格式的錯誤物件，呼叫端不會再出現 JSON 解析錯誤。
const SAFE_BACKOFF=[5,10,20];
function safeSleep(ms){ return new Promise(r=>setTimeout(r,ms)); }
function safeBusyBanner(msg){
  try{
    let el=document.getElementById('safeBusyBanner');
    if(!msg){ if(el) el.style.display='none'; return; }
    if(!el){
      el=document.createElement('div'); el.id='safeBusyBanner';
      el.style.cssText='position:fixed;left:50%;bottom:18px;transform:translateX(-50%);z-index:99999;background:#102a43;border:1px solid #f6c343;color:#fde68a;padding:8px 14px;border-radius:10px;font-size:13px;box-shadow:0 4px 16px rgba(0,0,0,.35);max-width:92vw;text-align:center';
      (document.body||document.documentElement).appendChild(el);
    }
    el.style.display='block'; el.textContent=msg;
  }catch(e){}
}
function safeBusyMsg(sec){ return '資料計算中或伺服器忙碌，'+sec+' 秒後自動重試'; }
function safeErrObj(status, text){
  return {ok:false, state:'error', busy:true, http_status:status||0,
          error:'資料計算中或伺服器忙碌，自動重試多次仍未成功，請稍後再按重新整理'+(status?('（HTTP '+status+'）'):'')};
}
function safeJsonResponse(status, obj){
  return new Response(JSON.stringify(obj), {status: status, headers: {'Content-Type':'application/json; charset=utf-8'}});
}
// 判斷回應是否「忙碌／非 JSON」：回傳 {busy, json, text, status}
async function safeInspect(resp){
  let text='';
  try{ text=await resp.clone().text(); }catch(e){ text=''; }
  const st=resp.status;
  let parsed=undefined, isJson=false;
  const t=(text||'').trim();
  if(t && (t[0]==='{' || t[0]==='[')){ try{ parsed=JSON.parse(t); isJson=true; }catch(e){ isJson=false; } }
  const busy = (st===429) || (st>=500) || !isJson;
  return {busy:busy, json:parsed, text:text, status:st, isJson:isJson};
}
const _safeRawFetch = window.fetch.bind(window);
async function safeFetch(input, init){
  init = init || {};
  const method=String(init.method || (input && input.method) || 'GET').toUpperCase();
  const url=typeof input==='string' ? input : ((input && input.url) || '');
  const isPing = url.indexOf('/api/ping')>=0;
  // 只有 GET 會自動重試；POST（存雲端等）不自動重送，避免重複寫入
  const maxRetry = (method==='GET' && !isPing) ? SAFE_BACKOFF.length : 0;
  let last={status:0, text:''};
  for(let attempt=0; attempt<=maxRetry; attempt++){
    let resp=null;
    try{
      const opt=Object.assign({}, init);
      // 呼叫端的短逾時不應中斷退避等待；每次嘗試各自以原逾時計算（沒有設定時 60 秒）
      if(opt.signal){ opt.signal=AbortSignal.timeout(opt._safeTimeoutMs || 90000); }
      resp=await _safeRawFetch(input, opt);
    }catch(e){
      last={status:0, text:String(e && e.message || e)};
      if(attempt<maxRetry){
        const sec=SAFE_BACKOFF[attempt];
        safeBusyBanner(safeBusyMsg(sec));
        await safeSleep(sec*1000);
        continue;
      }
      safeBusyBanner('');
      if(method!=='GET' || isPing) throw e;
      return safeJsonResponse(200, safeErrObj(0, last.text));
    }
    const info=await safeInspect(resp);
    if(!info.busy){
      if(attempt>0) safeBusyBanner('');
      return resp;
    }
    last={status:info.status, text:info.text};
    if(attempt<maxRetry){
      let sec=SAFE_BACKOFF[attempt];
      try{ const ra=parseInt(resp.headers.get('Retry-After')||'',10); if(ra>0) sec=Math.max(sec, Math.min(ra,60)); }catch(e){}
      safeBusyBanner(safeBusyMsg(sec));
      await safeSleep(sec*1000);
      continue;
    }
    safeBusyBanner('');
    // 原本就是 JSON 的 5xx 錯誤（例如後端回 {"ok":false,"error":"計算失敗：…"}）保留原內容，只在非 JSON 時改成白話錯誤
    if(info.isJson && info.status!==429) return resp;
    if(isPing) return resp;  // 喚醒檢查只看 HTTP 狀態，保留原始回應
    return safeJsonResponse(200, safeErrObj(info.status, info.text));
  }
  return safeJsonResponse(200, safeErrObj(last.status, last.text));
}
window.fetch = safeFetch;
// 共用安全讀取函式：回傳解析後的 JSON；忙碌或非 JSON 時已自動退避重試，最後仍失敗則回傳 {ok:false,state:'error',error:'資料計算中或伺服器忙碌…'}
async function safeJson(url, init){
  const r=await safeFetch(url, init);
  try{ return await r.json(); }catch(e){ return safeErrObj(r.status, ''); }
}
const GK = 'ga_g_v5', HK = 'ga_h_v5', SK = 'ga_sig_v5';
const DN = ['自選群組1','自選群組2','自選群組3','自選群組4','自選群組5','自選群組6','自選群組7','自選群組8','自選群組9','自選群組10'];
const SPECIAL_GROUPS = [
  { name: '均線買點', idx: 5 },
  { name: '回踩買點', idx: 6 },
  { name: '訊號異動', idx: 7 },
];

function lgr() {
  try {
    const d=JSON.parse(localStorage.getItem(GK));
    if(d && d.length>=1){
      // 任何舊版數量 → 取前10、不足補空群組，統一成10群組
      const out = d.slice(0,10);
      for(let i=out.length;i<10;i++) out.push({name:DN[i],stocks:[]});
      return out;
    }
  } catch(e){}
  return DN.map(n=>({name:n,stocks:[]}));
}
function allGroups() {
  return [
    ...groups,
    { name:'買進訊號', stocks:[], special:'buy' },
    { name:'賣出訊號', stocks:[], special:'sell' },
    { name:'持有訊號', stocks:[], special:'hold' },
    { name:'空手訊號', stocks:[], special:'idle' },
    { name:'訊號異動', stocks:[], special:'change' },
    { name:'5日線支撐', stocks:[], special:'near5' },
    { name:'10日線支撐', stocks:[], special:'near10' },
    { name:'月線支撐', stocks:[], special:'near20' },
    { name:'季線支撐', stocks:[], special:'near60' },
    { name:'回踩買點', stocks:[], special:'down' },
    { name:'創新高',   stocks:[], special:'newhigh' },
    { name:'週持日買', stocks:[], special:'whold_dbuy' },
    { name:'週買進',   stocks:[], special:'wbuy' },
    { name:'週賣出',   stocks:[], special:'wsell' },
    { name:'均線反壓', stocks:[], special:'press' },
  ];
}
function sgr() { localStorage.setItem(GK,JSON.stringify(groups)); }
function lhi() { try { return JSON.parse(localStorage.getItem(HK))||[]; } catch(e){ return []; } }
function shi(h){ localStorage.setItem(HK,JSON.stringify(h)); }

let groups=lgr(), cur=0;

function sigColor(a){ return a==='買進'?'c-buy':a==='持有'?'c-hold':a==='賣出'?'c-sell':'c-idle'; }
function maColor(p,m){ if(!m||!p) return 'ma-na'; return p>=m?'ma-up':'ma-dn'; }
function ts(){
  const d=new Date();
  return d.getFullYear()+'/'+(d.getMonth()+1)+'/'+d.getDate()+' '+d.getHours()+':'+String(d.getMinutes()).padStart(2,'0');
}
function dk(){
  const d=new Date();
  return d.getFullYear()+'/'+(d.getMonth()+1)+'/'+d.getDate();
}

const TK = 'ga_taborder_v1';
let sortMode = false, sortPick = -1;

function loadTabOrder(){
  const n = groups.length;  // 只排自選群組(10)，特殊分類移到「自選總覽」
  let o = [];
  try{ o = JSON.parse(localStorage.getItem(TK)) || []; }catch(e){}
  o = [...new Set(o.filter(i => Number.isInteger(i) && i >= 0 && i < n))];
  for(let i = 0; i < n; i++) if(!o.includes(i)) o.push(i);  // 新增分頁自動補在後面
  return o;
}
function saveTabOrder(o){ localStorage.setItem(TK, JSON.stringify(o)); }

function renderTabs(){
  const all = allGroups(), order = loadTabOrder();
  let h = order.map((gi, pos) =>
    `<button class="tab${(gi===cur&&!xtab)?' active':''}${sortMode?' sorting':''}${sortMode&&sortPick===pos?' picked':''}" onclick="tabTap(${pos},${gi})">${all[gi].name}</button>`
  ).join('');
  if(!sortMode) h += XTABS.map(([k,l]) => `<button class="tab tab-x${xtab===k?' active':''}" onclick="xsw('${k}')">${l}</button>`).join('');  // v7.8 新分頁
  h += `<button class="tab tab-sort" onclick="toggleSort()">${sortMode?'✓ 完成':'⇄'}</button>`;
  if(sortMode) h += `<button class="tab tab-sort" onclick="resetTabOrder()">↺ 預設</button>`;
  document.getElementById('tabs').innerHTML = h;
}

function tabTap(pos, gi){
  if(!sortMode){ sw(gi); return; }
  if(sortPick < 0){ sortPick = pos; renderTabs(); return; }
  if(sortPick !== pos){
    const o = loadTabOrder();
    const [mv] = o.splice(sortPick, 1);
    o.splice(pos, 0, mv);
    saveTabOrder(o);
  }
  sortPick = -1; renderTabs();
}
function toggleSort(){ sortMode = !sortMode; sortPick = -1; renderTabs(); }
function resetTabOrder(){ localStorage.removeItem(TK); sortPick = -1; renderTabs(); }

function getPrevSig(id) {
  try {
    // 優先用掃描前備份，其次用上次掃描結果
    const pre = JSON.parse(localStorage.getItem(SK+'_pre')||'{}');
    if (pre[id]) return pre[id];
    const d = JSON.parse(localStorage.getItem(SK)||'{}');
    return d[id] || null;
  } catch(e){ return null; }
}
function saveSigs() {
  // 掃描完成後儲存最新訊號
  const d = {};
  groups.forEach(g => {
    (g.stocks||[]).forEach(s => {
      if (s.daily) d[s.id] = s.daily.action;
    });
  });
  localStorage.setItem(SK, JSON.stringify(d));
}
function savePreScanSigs() {
  // 掃描前儲存目前訊號，只在有資料時才儲存
  const d = JSON.parse(localStorage.getItem(SK)||'{}');
  const hasData = groups.some(g => (g.stocks||[]).some(s => s.daily));
  if (hasData) {
    const pre = {};
    groups.forEach(g => {
      (g.stocks||[]).forEach(s => {
        if (s.daily) pre[s.id] = s.daily.action;
      });
    });
    localStorage.setItem(SK+'_pre', JSON.stringify(pre));
  }
}

function sigOrder(action) {
  return action==='買進'?0: action==='持有'?1: action==='賣出'?2: 3;
}

// ===== 個股評分系統 =====
// 回傳 { swing: 0-100, short: 0-100, swingReasons: [], shortReasons: [] }
function calcScore(s) {
  if (!s || !s.daily) return null;
  const d  = s.daily  || {};
  const w  = s.weekly || { action:'空手', days:0 };
  const dA = d.action  || '空手';
  const wA = w.action  || '空手';
  const dD = d.days    || 0;
  const wD = w.days    || 0;

  // 取大盤溫度（有 MKT 就用，否則預設中性 50）
  let mktSwing = 50, mktShort = 50;
  try {
    if (typeof MKT !== 'undefined' && MKT) {
      const swT = MKT['波段溫度'] || {};
      const shT = MKT['短線溫度'] || {};
      mktSwing = Number(swT['分數'] || 50);
      mktShort = Number(shT['分數'] || 50);
    }
  } catch(e) {}

  let sw = 0, sh = 0;
  const swR = [], shR = [];

  // ── 波段強度分 ──────────────────────────────
  // 1. 週線訊號 (25分)（v6.6：賣出扣分加重，多空對稱）
  if      (wA==='買進') { sw+=25; swR.push('週線買進'); }
  else if (wA==='持有') {
    const pts = wD<=4 ? 20 : wD<=10 ? 18 : wD<=20 ? 15 : 12;
    sw+=pts; swR.push(`週線持有${wD}週`);
  }
  else if (wA==='賣出') { sw-=15; swR.push('週線賣出，波段轉空'); }
  // 空手：0分

  // 2. 日線訊號 (20分)
  if      (dA==='買進') { sw+=20; swR.push('日線買進'); }
  else if (dA==='持有') {
    const pts = dD<=3 ? 16 : dD<=7 ? 14 : dD<=15 ? 12 : 10;
    sw+=pts; swR.push(`日線持有${dD}天`);
  }
  else if (dA==='賣出') { sw-=12; swR.push('日線賣出'); }

  // 3. 均線多頭排列 (20分)
  if (s.ma5 && s.ma20 && s.ma60d) {
    if (s.price < s.ma5 && s.ma5 < s.ma20 && s.ma20 < s.ma60d) {
      // v6.8：數值空排 ≠ 趨勢向下。季線（慢線）也下彎才算「完整空頭」；
      // 季線未轉下＝下跌初期，快線先崩、趨勢尚未定案
      if (s.ma60d_dir==='down') { sw-=18; swR.push('均線完整空排，趨勢向下'); }
      else { sw-=10; swR.push('短中期空排，惟季線未轉下'); }
    } else if (s.price > s.ma5 && s.ma5 > s.ma20 && s.ma20 > s.ma60d) {
      sw+=20; swR.push('均線完整多排');
    } else if (s.price > s.ma5 && s.ma5 > s.ma20) {
      sw+=13; swR.push('MA5>MA20多排');
    } else if (s.price > s.ma20) {
      sw+=7;  swR.push('站上MA20');
    } else if (s.price < s.ma60d) {
      sw-=5;  swR.push('跌破MA60');
    }
  } else if (s.ma5 && s.ma20) {
    if (s.price > s.ma5 && s.ma5 > s.ma20) { sw+=10; swR.push('MA5>MA20多排'); }
    else if (s.price > s.ma20)              { sw+=5;  swR.push('站上MA20'); }
  }

  // 3b. 均線方向（v6.8修正）：上揚加分需「股價站在線上」——
  //   跌破後的上揚均線是過去漲勢的殘影，已是頭頂反壓，不能加分
  if      (s.ma60d_dir==='down')                     { sw-=12; swR.push('季線下彎，中期趨勢向下'); }
  else if (s.ma60d_dir==='up' && s.price>s.ma60d)    { sw+=8;  swR.push('季線上揚'); }
  else if (s.ma60d_dir==='up' && s.price<s.ma60d)    { swR.push('季線仍上揚但股價已跌破'); }
  if      (s.ma20_dir==='down')                      { sw-=8;  swR.push('月線下彎'); }
  else if (s.ma20_dir==='up' && s.price>s.ma20)      { sw+=5;  swR.push('月線上揚'); }

  // 4. 週日線共振加成 (10分)
  if ((wA==='買進'||wA==='持有') && (dA==='買進'||dA==='持有')) {
    sw+=10; swR.push('週日線共振');
  }

  // 5. 創10日新高 (10分)
  if (s.new_high_10) { sw+=10; swR.push('創10日新高'); }

  // 6. 大盤波段溫度加權 (10分)
  {
    const adj = Math.round((mktSwing - 50) / 10);  // -5 ~ +5
    sw += adj;
    if (adj > 0)      swR.push(`大盤波段偏熱+${adj}`);
    else if (adj < 0) swR.push(`大盤波段偏冷${adj}`);
  }

  // 7. 持有天數合理性修正
  if (dA==='持有') {
    if (dD > 25) { sw-=5; swR.push('持有過長留意'); }
    if (dD === 1) { sw+=3; swR.push('剛確認持有'); }
  }

  sw = Math.max(0, Math.min(100, sw));

  // ── 短線時機分 ──────────────────────────────
  // 1. 訊號剛翻轉 (25分)
  const ydA = (s.yesterday && s.yesterday.action) || '';
  if (dA==='買進' && (ydA==='空手'||ydA==='賣出'||ydA==='')) {
    sh+=25; shR.push('剛出現買進訊號');
  } else if (dA==='持有' && dD===1) {
    sh+=18; shR.push('持有第1天');
  } else if (dA==='持有' && dD<=3) {
    sh+=12; shR.push(`持有僅${dD}天`);
  } else if (dA==='買進') {
    sh+=15; shR.push('買進訊號中');
  }

  // 2. 均線買點回踩 (25分)——後端已把「買點」限定為上揚均線的回踩；下彎均線不會觸發
  let nearPts = 0, nearLbl = '';
  // v6.7：必須同時有方向欄位＝'up' 才能宣稱支撐——舊版掃描殘留的資料沒有方向欄位，
  // 其 near 旗標不看均線方向、不可信，一律不做方向性宣稱
  if (s.near_ma5  && s.ma5_dir==='up')   { nearPts=Math.max(nearPts,10); nearLbl='回踩5日線支撐（線上揚）'; }
  if (s.near_ma10 && s.ma10_dir==='up')  { nearPts=Math.max(nearPts,14); nearLbl='回踩10日線支撐（線上揚）'; }
  if (s.near_ma20 && s.ma20_dir==='up')  { nearPts=Math.max(nearPts,18); nearLbl='回踩月線支撐（線上揚）'; }
  if (s.near_ma60d&& s.ma60d_dir==='up') { nearPts=Math.max(nearPts,25); nearLbl='回踩季線支撐（線上揚）'; }
  if (nearLbl) {
    if (dA==='買進'||dA==='持有') sh+=nearPts;  // 加分維持原規則
    shR.push(nearLbl);  // 文字提示：只要接近均線就顯示
  }
  // 2b/2c. 下彎均線的兩種情境（v6.8）：
  //   還在均線下方＝反壓事實，不妄稱假突破；
  //   剛站上下彎均線＝看突破品質：量能夠不夠、能否站穩（回跌破才是假突破）
  {
    const nr=(p,m)=>p&&m&&Math.abs(p-m)/m<=0.03;
    const mas=[['5日線',s.ma5,s.ma5_dir],['10日線',s.ma10,s.ma10_dir],
               ['月線',s.ma20,s.ma20_dir],['季線',s.ma60d,s.ma60d_dir]];
    const below=mas.find(x=>x[2]==='down'&&x[1]>s.price&&nr(s.price,x[1]));
    const above=mas.find(x=>x[2]==='down'&&x[1]<s.price&&nr(s.price,x[1]));
    if(below){ sh-=8; shR.push('上方'+below[0]+'下彎反壓'); }
    else if(above && s.vol_ratio!=null){
      if(s.vol_ratio>=1.3){ shR.push('帶量('+s.vol_ratio+'倍)站上下彎'+above[0]+'，站穩3日才算有效突破'); }
      else { sh-=5; shR.push('站上下彎'+above[0]+'但量能不足('+s.vol_ratio+'倍)，回跌破即假突破'); }
    }
  }

  // 3. 今日漲跌幅表現 (15分)
  if (s.price && s.prev_price) {
    const pct = (s.price / s.prev_price - 1) * 100;
    if      (pct >  3) { sh+=15; shR.push(`今日強漲+${pct.toFixed(1)}%`); }
    else if (pct >  1) { sh+=8;  shR.push(`今日上漲+${pct.toFixed(1)}%`); }
    else if (pct > -1) { sh+=3;  }
    else if (pct > -3) { sh-=5;  shR.push(`今日下跌${pct.toFixed(1)}%`); }
    else               { sh-=10; shR.push(`今日大跌${pct.toFixed(1)}%`); }
  }

  // 4. 創10日新高 (15分)／創10日新低（v6.6 空方對稱：-15分）
  if (s.new_high_10) { sh+=15; shR.push('創10日新高'); }
  if (s.new_low_10)  { sh-=15; shR.push('創10日新低，短線弱勢'); }

  // 5. 持有中今日下跌：短線警示
  if (dA==='持有' && s.price && s.prev_price && s.price < s.prev_price) {
    sh-=8; shR.push('持有中拉回留意');
  }

  // 6. 噴出辨識（v6.7）：強漲必須有趨勢脈絡——創10日新高、或站上「上揚中」的月線。
  // 跌深後單日反彈（如跌一個月後的漲停）是搶反彈，不是噴出，不能誤導追價
  if (dA==='買進' && s.price && s.prev_price) {
    const pct = (s.price / s.prev_price - 1) * 100;
    const ctx = s.new_high_10 || (s.ma20 && s.price > s.ma20 && s.ma20_dir==='up');
    if (pct > 2 && ctx)      { sh+=10; shR.push('噴出特徵'); }
    else if (pct > 5 && !ctx){ shR.push('跌深反彈，追價風險高'); }
  }

  // 7. 大盤短線溫度加權 (10分)
  {
    const adj = Math.round((mktShort - 50) / 10);
    sh += adj;
    if (adj > 2)       shR.push(`大盤短線熱+${adj}`);
    else if (adj < -2) shR.push(`大盤短線冷${adj}`);
  }

  sh = Math.max(0, Math.min(100, sh));

  return { swing: sw, short: sh, swingReasons: swR, shortReasons: shR };
}

// 總分（波段 60% + 短線 40%）
function totalScore(s) {
  const sc = calcScore(s);
  if (!sc) return 0;
  return Math.round(sc.swing * 0.6 + sc.short * 0.4);
}

function sortBySignal(arr) {
  return arr.slice().sort((a,b) => {
    const da = a.daily ? sigOrder(a.daily.action) : 4;
    const db = b.daily ? sigOrder(b.daily.action) : 4;
    if (da !== db) return da - db;
    // 同訊號內：總分高的排前面
    return totalScore(b) - totalScore(a);
  });
}

function filterSpecial(type){
  const seen = new Set();
  const matched = [];
  groups.forEach(g => {(g.stocks||[]).forEach(s => {
      if (!s.daily) return;
      if (seen.has(s.id)) return;
      if (type==='buy') {
        if (s.daily.action==='買進') { matched.push(s); seen.add(s.id); }
      } else if (type==='whold_dbuy') {
        if (s.weekly && s.weekly.action==='持有' && s.daily.action==='買進') { matched.push(s); seen.add(s.id); }
      } else if (type==='wbuy') {
        if (s.weekly && s.weekly.action==='買進') { matched.push(s); seen.add(s.id); }
      } else if (type==='wsell') {
        if (s.weekly && s.weekly.action==='賣出') { matched.push(s); seen.add(s.id); }
      } else if (type==='sell') {
        if (s.daily.action==='賣出') { matched.push(s); seen.add(s.id); }
      } else if (type==='hold') {
        if (s.daily.action==='持有') { matched.push(s); seen.add(s.id); }
      } else if (type==='idle') {
        if (s.daily.action==='空手') { matched.push(s); seen.add(s.id); }
      } else if (type==='near5') {
        if (s.near_ma5 && s.ma5_dir==='up') { matched.push(s); seen.add(s.id); }
      } else if (type==='near10') {
        if (s.near_ma10 && s.ma10_dir==='up') { matched.push(s); seen.add(s.id); }
      } else if (type==='near20') {
        if (s.near_ma20 && s.ma20_dir==='up') { matched.push(s); seen.add(s.id); }
      } else if (type==='near60') {
        if (s.near_ma60d && s.ma60d_dir==='up') { matched.push(s); seen.add(s.id); }
      } else if (type==='press') {
        const nr=(p,m)=>p&&m&&Math.abs(p-m)/m<=0.03;
        const hit=[[s.ma5,s.ma5_dir],[s.ma10,s.ma10_dir],[s.ma20,s.ma20_dir],[s.ma60d,s.ma60d_dir]]
          .some(x=>x[1]==='down'&&x[0]>s.price&&nr(s.price,x[0]));
        if (hit) { matched.push(s); seen.add(s.id); }
      } else if (type==='down') {
        if (hdDown(s)) { matched.push(s); seen.add(s.id); }
      } else if (type==='idle_up') {
        if (flUp(s)) { matched.push(s); seen.add(s.id); }
      } else if (type==='change') {
        const prev = s.yesterday && s.yesterday.action;
        if (prev && prev !== s.daily.action) {
          matched.push({...s, prevAction: prev}); seen.add(s.id);
        }
      } else if (type==='newhigh') {
        if (s.new_high_10) { matched.push(s); seen.add(s.id); }
      } else if (type==='newlow') {
        if (s.new_low_10) { matched.push(s); seen.add(s.id); }
      } else if (type==='bull_align') {
        // 多頭排列：價>MA5>MA20>MA60，正向發散＝主升段候選
        if (s.ma5&&s.ma20&&s.ma60d && s.price>s.ma5 && s.ma5>s.ma20 && s.ma20>s.ma60d)
          { matched.push(s); seen.add(s.id); }
      } else if (type==='bear_align') {
        // 空頭排列：價<MA5<MA20<MA60，反向發散＝主跌段，該閃或該空
        if (s.ma5&&s.ma20&&s.ma60d && s.price<s.ma5 && s.ma5<s.ma20 && s.ma20<s.ma60d)
          { matched.push(s); seen.add(s.id); }
      } else if (type==='bb_squeeze') {
        // 布林收口：帶寬縮到近期低檔，變盤前兆（最值得留意）
        if (s.bb_state && s.bb_state.indexOf('收口')>=0) { matched.push(s); seen.add(s.id); }
      } else if (type==='bb_upper') {
        // 貼布林上軌：強勢／過熱
        if (s.bb_state && (s.bb_state.indexOf('觸上軌')>=0 || s.bb_state.indexOf('近上軌')>=0))
          { matched.push(s); seen.add(s.id); }
      } else if (type==='bb_lower') {
        // 貼布林下軌：弱勢／超跌
        if (s.bb_state && (s.bb_state.indexOf('觸下軌')>=0 || s.bb_state.indexOf('近下軌')>=0))
          { matched.push(s); seen.add(s.id); }
      }
    });
  });
  return matched;
}

function renderSpecial(type) {
  renderTabs();
  const titles = {
    'buy':'買進訊號','sell':'賣出訊號','hold':'持有訊號','idle':'空手訊號',
    'change':'訊號異動','near5':'5日線支撐','near10':'10日線支撐','near20':'月線支撐','near60':'季線支撐','press':'均線反壓','down':'回踩買點','newhigh':'創新高',
    'whold_dbuy':'週持有＋日買進','wbuy':'週線買進','wsell':'週線賣出'
  };
  const title = titles[type] || type;
  const matched = filterSpecial(type);

  let h = `<div class="grp-bar"><div class="grp-name-inp">${title}</div></div>
  <div class="upd-time">掃描前8個群組後自動更新</div>`;

  if (matched.length === 0) {
    h += `<div class="empty">目前無符合條件的股票</div>`;
  } else {
    h += `<div class="tbl-hdr">
      <span class="col-id">代號</span>
      <span class="col-price">收盤價</span>
      <span class="col-sig">訊號／均線</span>
      <span class="col-del"></span>
    </div>`;
    const sortedMatched = sortBySignal(matched);
  if (type==='change') {
    h += sortedMatched.map((s,si) => {
      const card = rc(s, cur, si, true);
      const arrow = `<div style="font-size:12px;color:#ff9f0a;padding:2px 14px 6px">${s.prevAction} → ${s.daily.action}</div>`;
      return card + arrow;
    }).join('');
  } else {
    h += sortedMatched.map((s,si) => rc(s, cur, si, true)).join('');
  }
  }
  document.getElementById('main').innerHTML = h;
}

function render(){
  if(xtab){ syncLatest(); renderTabs(); renderX(); return; }  // v7.8：在新分頁時
  if(cur>=groups.length||cur<0) cur=0;
  syncLatest();  // 防呆：cur只在自選群組範圍
  renderTabs();
  const g=groups[cur];
  let h=`
  <div class="grp-bar">
    <input class="grp-name-inp" value="${g.name}"
      onchange="rn(${cur},this.value)" onblur="rn(${cur},this.value)">
    <button class="scan-btn" id="scanBtn" onclick="scan(${cur})">⚡ 掃描</button>
  </div>
  <div class="upd-time" id="upd">${g.lastUpdate||'尚未掃描'}</div>
  <div class="add-row">
    <input class="add-inp" id="addInp" placeholder="輸入代號，如 2330、3624"
      onkeydown="if(event.key==='Enter')add(${cur})">
    <button class="add-btn" onclick="add(${cur})">＋</button>
  </div>`;

  if(!g.stocks||g.stocks.length===0){
    h+=`<div class="empty">尚無股票<br>輸入代號按 ＋ 新增</div>`;
  } else {
    h+=`<div class="tbl-hdr">
      <span class="col-id">代號</span>
      <span class="col-price">收盤價</span>
      <span class="col-sig">訊號／均線</span>
      <span class="col-del"></span>
    </div>`;
    h+=stkFilterBar(g);   // v7.10：持有收跌／空手收漲 篩選列
    const shown=g.stocks.map((s,si)=>[s,si]).filter(p=>STKF==='hd'?hdDown(p[0]):STKF==='fu'?flUp(p[0]):true);
    h+=shown.length?shown.map(p=>rc(p[0],cur,p[1])).join(''):'<div class="empty">本群組目前沒有符合的股票（需先按 ⚡ 掃描才有資料）</div>';
  }
  document.getElementById('main').innerHTML=h;
}

function tgCls(a){ return a==='買進'?'tg-buy':a==='持有'?'tg-hold':a==='賣出'?'tg-sell':'tg-idle'; }
function rc(s,gi,si,readonly=false){
  const delBtn = readonly ? '' : `<button class="card-del" onclick="del(${gi},${si})">×</button>`;
  if(!s.daily){
    return `<div class="card">
      ${delBtn}
      <div class="card-row"><div class="card-stk"><span class="card-cd">${s.id}</span></div>
        <span style="color:#7aa8d0;font-size:13px">尚未查詢</span></div>
    </div>`;
  }
  const d=s.daily, w=s.weekly||{action:'空手',days:0};
  const dtag=`<span class="tg ${tgCls(d.action)}">日 ${d.action}${d.days>0?' '+d.days+'天':''}</span>`;
  const wtag=`<span class="tg ${tgCls(w.action)}">週 ${w.action}${w.days>0?' '+w.days+'週':''}</span>`;
  const dirMark=(d)=> d==='up'   ? '<span style="color:#ff6b6b;font-size:13px;font-weight:900">↗</span>'
                    : d==='down' ? '<span style="color:#35c46f;font-size:13px;font-weight:900">↘</span>'
                    : d==='flat' ? '<span style="color:#8aa4c0;font-size:12px;font-weight:900">➡</span>' : '';
  // 😊＝接近上揚均線（支撐、回踩買點）；⚠＝接近下彎均線（壓力、反彈減碼點）
  const nearPress=(p,v,d)=> p&&v&&d==='down'&&Math.abs(p-v)/v<=0.03;
  const ma=(val,lbl,p,near,dir)=> val
    ? `<span>${lbl} <b class="${maColor(p,val)}">${val}${dirMark(dir)}${(near&&dir==='up')?' 😊':(nearPress(p,val,dir)?' ⚠':'')}</b></span>`
    : `<span>${lbl} <b class="ma-na">—</b></span>`;
  const down = hdDown(s);   // v7.10：與原本相同的定義（日線持有＋今日收盤＜昨收），抽成共用函式
  let chgHtml='';
  if(s.prev_price){
    const diff=Math.round((s.price-s.prev_price)*100)/100;
    const pct=Math.round((s.price/s.prev_price-1)*10000)/100;
    const up=diff>=0;
    chgHtml=`<div style="font-size:12px;font-weight:700;color:${up?'#ff453a':'#30d158'}">${up?'▲':'▼'}${Math.abs(diff)} (${up?'+':''}${pct}%)</div>`;
  }
  return `<div class="card${down?' card-down':''}">
    ${delBtn}
    <div class="card-row">
      <div class="card-stk">
        <span class="card-nm">${s.name||s.id}</span>
        <span class="card-cd">${s.id}</span>
      </div>
      <div style="text-align:right">
        <div class="card-px">${s.price}</div>
        ${chgHtml}
      </div>
    </div>
    <div class="card-meta">${dtag}${wtag}${hdDown(s)?'<span class="tg tg-hdn" title="'+HD_TIP+'">持有＋收跌</span>':''}${flUp(s)?'<span class="tg tg-fup" title="'+FU_TIP+'">空手＋收漲</span>':''}</div>
    <div class="card-meta cl-meta" style="padding-bottom:7px;border-bottom:1px dashed rgba(122,168,208,.18);font-size:13.5px">
      ${s.prev2_price?`<span style="color:#caa84a">前日收 <b style="color:#ffd60a;font-weight:800">${s.prev2_price}</b></span>`:''}
      ${s.prev_price?`<span style="color:#caa84a">昨日收 <b style="color:#ffd60a;font-weight:800">${s.prev_price}</b></span>`:''}
    </div>
    <div class="card-meta ma-meta">
      ${ma(s.ma5,'MA5',s.price,s.near_ma5,s.ma5_dir)}
      ${ma(s.ma10,'MA10',s.price,s.near_ma10,s.ma10_dir)}
      ${ma(s.ma20,'MA20',s.price,s.near_ma20,s.ma20_dir)}
      ${ma(s.ma60d,'MA60',s.price,s.near_ma60d,s.ma60d_dir)}
      ${ma(s.ma60k240,'60MA240',s.price,s.near_ma60,s.ma60_dir)}
    </div>
    ${s.bb_mid!=null?(()=>{
      const st=s.bb_state||'';
      const sqz=st.indexOf('收口')>=0, opn=st.indexOf('開口')>=0;
      const pos=st.split('・')[0];
      const posCol = pos.indexOf('上')>=0?'#ff453a': pos.indexOf('下')>=0?'#34c759':'#9fb6cc';
      let tag='';
      if(sqz){
        // 收口方向傾向：季線方向＋股價在中軌上下（↑偏多紅 ↓偏空綠 →未定橘）
        let lt='方向未定→', lc='#ff9f0a';
        if(s.ma60d_dir==='up' && s.price>=s.bb_mid){ lt='偏多變盤↑'; lc='#ff6b6b'; }
        else if(s.ma60d_dir==='down' && s.price<=s.bb_mid){ lt='偏空變盤↓'; lc='#5bd17a'; }
        tag='<span style="color:'+lc+';font-weight:800">收口·'+lt+'</span>';
      } else if(opn){
        tag='<span style="color:#38bdf8">開口·波動擴張</span>';
      }
      return '<div class="card-meta ma-meta" style="font-size:12.5px;padding-top:5px">'
        +'<span style="color:#7aa8d0">布林22</span>'
        +'<span>上 <b style="color:#c9d6e5">'+s.bb_up+'</b></span>'
        +'<span>中 <b style="color:#c9d6e5">'+s.bb_mid+'</b></span>'
        +'<span>下 <b style="color:#c9d6e5">'+s.bb_low+'</b></span>'
        +'<span style="color:'+posCol+';font-weight:700">'+pos+'</span>'
        +(s.bb_pct!=null?'<span style="color:#7aa8d0">%B '+s.bb_pct+'</span>':'')
        +tag+'</div>';
    })():''}
    ${(()=>{
      const sc=calcScore(s);
      if(!sc) return '';
      const bar=function(v,color){
        const w=Math.round(v);
        return '<div style="display:flex;align-items:center;gap:6px">'
          +'<div style="flex:1;height:7px;background:rgba(255,255,255,.1);border-radius:4px;overflow:hidden">'
          +'<div style="width:'+w+'%;height:100%;background:'+color+';border-radius:4px"></div>'
          +'</div>'
          +'<span style="width:26px;text-align:right;color:'+color+';font-weight:800;font-size:12px">'+w+'</span>'
          +'</div>';
      };
      // 台股慣例：紅=強(好)、綠=弱(差)。>50紅、≤50綠
      const swColor=sc.swing>50?'#ff453a':'#34c759';
      const shColor=sc.short>50?'#ff453a':'#34c759';
      const swR=sc.swingReasons.slice(0,3).join('・');
      const shR=sc.shortReasons.slice(0,3).join('・');
      const tot=Math.round(sc.swing*.6+sc.short*.4);
      let html='<div style="margin-top:6px;padding:7px 8px;background:rgba(56,189,248,.07);border-radius:7px;border:1px solid rgba(56,189,248,.15)">';
      html+='<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:5px">';
      html+='<span style="font-size:11px;color:#38bdf8;font-weight:700">▪ 個股評分</span>';
      html+='<span style="font-size:12px;color:'+(tot>50?'#ff453a':'#34c759')+';font-weight:800">總分 '+tot+'</span>';
      html+='</div>';
      html+='<div style="display:grid;grid-template-columns:1fr 1fr;gap:4px 10px;margin-bottom:5px">';
      html+='<div><div style="font-size:11px;color:#7aa8d0;margin-bottom:3px">趨勢健康 <span style="color:'+swColor+';font-weight:800">'+sc.swing+'</span></div>'+bar(sc.swing,swColor)+'</div>';
      html+='<div><div style="font-size:11px;color:#7aa8d0;margin-bottom:3px">進場時機 <span style="color:'+shColor+';font-weight:800">'+sc.short+'</span></div>'+bar(sc.short,shColor)+'</div>';
      html+='</div>';
      if(swR) html+='<div style="font-size:10.5px;color:#a0b4c8;line-height:1.6">趨勢：'+swR+'</div>';
      if(shR) html+='<div style="font-size:10.5px;color:#a0b4c8;line-height:1.6">時機：'+shR+'</div>';
      html+='</div>';
      return html;
    })()}
    <button class="five-btn" onclick="toggleFive('${s.id}','${(s.name||'').replace(/'/g,'')}',this)">▾ 五段式分析</button>
    <div class="five-box" id="five-${s.id}"></div>
  </div>`;
}

function sw(i){ cur=i; xtab=null; render(); }
function rn(gi,v){ groups[gi].name=v.trim()||DN[gi]; sgr(); renderTabs(); }

// ===== 五段式分析（點卡片展開，即時抓60分K計算）=====
function renderFiveHtml(d){
  const f=d.five||{};
  const C='#38bdf8';
  const sec=(t,body)=> body
    ? `<div class="fv-sec"><div class="fv-t" style="color:${C}">${t}</div><div class="fv-b">${String(body).split(String.fromCharCode(10)).join("<br>")}</div></div>`
    : '';
  const rr = d.rr!=null ? `　風報比 1:${d.rr}` : '';
  return `<div class="fv-head">${d.name||''} ${d.id}　收盤 <b style="color:#ffd60a">${d.close}</b>　`
       + `訊號 <b>${d.sig||''}</b>${d.hold_days?'（'+d.hold_days+'天）':''}<br>`
       + `停損 ${d.stop} ${d.stop_basis?'('+d.stop_basis+')':''}　波段目標 ${d.target}${rr}</div>`
       + sec('一、波段方向', f['波段方向'])
       + sec('二、多週期細看', f['多週期'])
       + sec('三、撐壓', f['撐壓'])
       + sec('四、交易計畫', f['交易計畫'])
       + sec('五、明日觀察', f['明日觀察']);
}
async function toggleFive(id,name,btn){
  const box=document.getElementById('five-'+id);
  if(!box) return;
  if(box.dataset.open==='1'){ box.style.display='none'; box.dataset.open='0'; btn.textContent='▾ 五段式分析'; return; }
  if(box.dataset.loaded==='1'){ box.style.display='block'; box.dataset.open='1'; btn.textContent='▴ 收合'; return; }
  btn.textContent='分析中…'; box.style.display='block';
  box.innerHTML='<div class="fv-loading">抓取 60 分 K、計算五段式中…（約 1～3 秒）</div>';
  try{
    const r=await fetch(`/api/five?id=${encodeURIComponent(id)}&name=${encodeURIComponent(name)}`,{signal:AbortSignal.timeout(25000)});
    const d=await r.json();
    if(d && d.ok){ box.innerHTML=renderFiveHtml(d); box.dataset.loaded='1'; box.dataset.open='1'; btn.textContent='▴ 收合'; }
    else { box.innerHTML='<div class="fv-loading">分析失敗：'+((d&&d.error)||'未知錯誤')+'</div>'; btn.textContent='▾ 五段式分析'; }
  }catch(e){ box.innerHTML='<div class="fv-loading">分析逾時，稍後再試</div>'; btn.textContent='▾ 五段式分析'; }
}

function add(gi){
  const inp=document.getElementById('addInp');
  const id=inp.value.trim().toUpperCase();
  if(!id) return;
  if(groups[gi].stocks.find(s=>s.id===id)){alert('已有此代號');return;}
  groups[gi].stocks.push({id}); sgr(); inp.value=''; render();
}

function del(gi,si){ groups[gi].stocks.splice(si,1); sgr(); render(); }

async function scan(gi){
  const stocks=groups[gi].stocks;
  if(!stocks||stocks.length===0){alert('請先新增股票');return false;}
  // 掃描前先備份當前訊號
  savePreScanSigs();
  const btn=document.getElementById('scanBtn');
  const setBtn=(t,d)=>{if(btn){btn.textContent=t;btn.disabled=d;}};
  setBtn('查詢中…',true);

  // 顯示 loading
  const tbl=document.getElementById('main');
  try{
    // ── 分批查詢：每5支一批，單批不會超過伺服器30秒限制，避免502 ──
    const allIds=stocks.map(s=>s.id);
    const CHUNK=5;
    const data={};
    const totalChunks=Math.ceil(allIds.length/CHUNK);
    for(let c=0;c<totalChunks;c++){
      const part=allIds.slice(c*CHUNK,(c+1)*CHUNK).join(',');
      setBtn('查詢中 '+(c+1)+'/'+totalChunks+'…',true);
      const res=await fetch('/api/batch?ids='+encodeURIComponent(part),{signal:AbortSignal.timeout(45000)});
      if(!res.ok) throw new Error('HTTP '+res.status);
      const j=await res.json();
      Object.assign(data,j);
    }
    const hs=[];
    stocks.forEach(s=>{
      const r=data[s.id];
      if(r){
        s.price=r.price; s.prev_price=r.prev_price; s.prev2_price=r.prev2_price;
        s.ma5=r.ma5; s.ma10=r.ma10; s.ma20=r.ma20; s.ma60d=r.ma60d; s.ma60k240=r.ma60k240;
        s.near_ma5=r.near_ma5; s.near_ma10=r.near_ma10;
        s.ma5_dir=r.ma5_dir; s.ma10_dir=r.ma10_dir; s.ma20_dir=r.ma20_dir;
        s.ma60d_dir=r.ma60d_dir; s.ma60_dir=r.ma60_dir;
        s.near_ma20=r.near_ma20; s.near_ma60d=r.near_ma60d; s.near_ma60=r.near_ma60;
        s.daily=r.daily; s.weekly=r.weekly; s.yesterday=r.yesterday; s.new_high_10=r.new_high_10;
        s.new_low_10=r.new_low_10; s.vol_ratio=r.vol_ratio; s.data_date=r.data_date;
        s.bb_up=r.bb_up; s.bb_mid=r.bb_mid; s.bb_low=r.bb_low;
        s.bb_pct=r.bb_pct; s.bb_bw=r.bb_bw; s.bb_state=r.bb_state;
        SHAN_KEYS.forEach(k=>{ if(r[k]!==undefined) s[k]=r[k]; });   // v7.13：22T 布林欄位（只存數值，不存說明文字，快照不會變太大）
        s.name=r.name||'';
        hs.push({id:s.id,price:r.price,daily:r.daily,weekly:r.weekly});
      }
    });
    if(hs.length>0){
      const hist=lhi(), today=dk();
      let de=hist.find(h=>h.date===today);
      if(!de){de={date:today,scans:[]};hist.unshift(de);}
      de.scans.unshift({time:ts(),group:groups[gi].name,stocks:hs});
      if(hist.length>30) hist.splice(30);
      shi(hist);
    }
    groups[gi].stocks = sortBySignal(groups[gi].stocks);
    groups[gi].lastUpdate='更新：'+ts(); sgr(); saveSigs();
    if(!window._autoScanning) saveSnapshotSilent();  // 手動掃完 → 快照上雲，其他設備直接用
  }catch(e){
    setBtn('✗ 查詢失敗',true);
    setTimeout(()=>{setBtn('⚡ 掃描',false);},3000);
    render();
    return false;
  }
  setBtn('⚡ 掃描',false);
  render();
  return true;
}

// ── 喚醒後端：Render 免費機器睡眠時，先 ping 到醒為止再開掃 ──
async function wakeServer(){
  for(let i=0;i<5;i++){
    try{
      const r=await fetch('/api/ping',{signal:AbortSignal.timeout(30000)});
      if(r.ok) return true;
    }catch(e){}
    await new Promise(rs=>setTimeout(rs,5000));
  }
  return false;
}

async function autoScanGroups(idxList){
  await wakeServer();  // 先確保伺服器醒著，第一組（持股）才不會白白失敗
  window._autoScanning=true;
  for(const i of idxList){
    if(groups[i].stocks&&groups[i].stocks.length>0){
      cur=i; render();
      let ok=false;
      try{ ok=await scan(i); }catch(e){ ok=false; }
      if(!ok){
        // 失敗自動重試一次（等3秒讓伺服器喘口氣），不再默默跳過
        await new Promise(rs=>setTimeout(rs,3000));
        try{ await scan(i); }catch(e){}
      }
    }
  }
  window._autoScanning=false;
  saveSnapshotSilent();  // 全部掃完 → 一次把快照上雲
  // 掃描完後，如果在特殊群組頁則重新渲染
  if(cur<10) {
    cur=groups.findIndex(g=>g.stocks&&g.stocks.length>0);
    if(cur<0) cur=0;
  }
  render();
}

async function autoScan(){
  await autoScanGroups([0,1,2,3,4,5,6,7,8,9]);
}

// ── 組出要上雲的資料列：自選清單 + 分頁順序 + 掃描快照（代號98，舊版載入會自動略過）──
function buildSyncRows(includeSnap){
  const rows=[];
  groups.slice(0,10).forEach((g,gi)=>{
    if(g.stocks&&g.stocks.length>0) g.stocks.forEach(s=>rows.push([gi,g.name,s.id]));
    else rows.push([gi,g.name,'']);
  });
  rows.push([99,'TABORDER',loadTabOrder().join(',')]);
  if(includeSnap){
    const hasData=groups.slice(0,10).some(g=>(g.stocks||[]).some(s=>s.daily));
    if(hasData){
      const snap={t:Date.now(),g:groups.slice(0,10).map(g=>({
        name:g.name,lastUpdate:g.lastUpdate||'',stocks:g.stocks||[]}))};
      const str=JSON.stringify(snap);
      const CH=40000;  // Google Sheet 單格上限5萬字，切4萬保險
      for(let i=0;i*CH<str.length;i++){
        rows.push([98,'SNAP#'+i,str.slice(i*CH,(i+1)*CH)]);
      }
    }
  }
  return rows;
}
async function _pushSync(rows){
  const res=await fetch('/api/sync-save',{
    method:'POST', headers:{'Content-Type':'application/json'},
    body:JSON.stringify({payload:rows})
  });
  return await res.json();
}

async function saveCloud(){
  const btn=document.getElementById('btnSave');
  btn.textContent='儲存中…'; btn.disabled=true;
  try{
    const j=await _pushSync(buildSyncRows(true));
    btn.textContent=j.ok?'✓ 已儲存':'✗ 失敗';
  }catch(e){btn.textContent='✗ 失敗';}
  setTimeout(()=>{btn.textContent='↑ 存雲端';btn.disabled=false;},2000);
}

// 掃描完自動把快照上雲（背景執行，不打擾操作；失敗就算了，下次掃描再存）
async function saveSnapshotSilent(){
  try{ await _pushSync(buildSyncRows(true)); }catch(e){}
}

async function loadCloud(){
  const btn=document.getElementById('btnLoad');
  btn.textContent='載入中…'; btn.disabled=true;
  try{
    const res=await fetch('/api/sync-load',{signal:AbortSignal.timeout(20000)});
    const j=await res.json();
    const rows=j.data||[];
    if(rows.length===0){alert('雲端無資料');btn.textContent='⬇ 載雲端';btn.disabled=false;return;}
    const ng=DN.map((n,i)=>({name:n,stocks:[]}));
    rows.forEach(row=>{
      const gi=parseInt(row[0]);
      if(gi>=0&&gi<10 && row[1]) ng[gi].name=row[1];
    });
    rows.filter(r=>r&&String(r[2]||'').trim()!=='').forEach(row=>{
      const gi=parseInt(row[0]), sid=String(row[2]||'').trim().toUpperCase();
      if(gi>=0&&gi<10 && sid && !ng[gi].stocks.find(s=>s.id===sid)) ng[gi].stocks.push({id:sid});
    });
    // 套用雲端的分頁順序（若雲端有存），讓每個裝置顯示一致
    const tor=rows.find(r=>parseInt(r[0])===99 && String(r[1]||'').trim()==='TABORDER');
    if(tor && String(tor[2]||'').trim()){
      const o=[...new Set(String(tor[2]).split(',').map(x=>parseInt(x)).filter(x=>Number.isInteger(x)&&x>=0))];
      if(o.length) saveTabOrder(o);  // loadTabOrder() 讀取時會自動剔除無效值、補齊缺漏
    }
    // ── 還原掃描快照（代號98）：其他設備掃過的資料直接拿來用，不用重掃 ──
    let snap=null;
    try{
      const chunks=rows.filter(r=>parseInt(r[0])===98 && String(r[1]||'').startsWith('SNAP#'))
        .sort((a,b)=>parseInt(String(a[1]).slice(5))-parseInt(String(b[1]).slice(5)))
        .map(r=>String(r[2]||''));
      if(chunks.length) snap=JSON.parse(chunks.join(''));
    }catch(e){ snap=null; }
    if(snap && snap.g){
      // 全域 id→資料 對照（股票被移到別的群組也找得到）
      const byId={};
      snap.g.forEach(sg=>(sg.stocks||[]).forEach(s=>{ if(s&&s.id) byId[s.id]=s; }));
      ng.forEach((g,gi)=>{
        const sg=snap.g[gi]||{};
        const gMap={};
        (sg.stocks||[]).forEach(s=>{ if(s&&s.id) gMap[s.id]=s; });
        g.stocks=g.stocks.map(s=> gMap[s.id]||byId[s.id]||s );
        if(sg.lastUpdate) g.lastUpdate=sg.lastUpdate;
      });
    }
    groups=ng; sgr(); 
    // 強制清掉舊版 key，避免下次讀到過期資料
    localStorage.removeItem('ga_g_v4');
    render();
    btn.textContent='✓ 已載入';
    setTimeout(()=>{btn.textContent='⬇ 載雲端';btn.disabled=false;},1500);
    // ── 智慧補掃：只掃「有股票缺資料」的群組（例如別台新增的）；快照齊全就完全不掃 ──
    const need=[];
    groups.slice(0,10).forEach((g,gi)=>{
      // v6.7：沒掃過(!daily) 或 是舊版掃的(!ma5_dir，缺均線方向) → 都要補掃
      if((g.stocks||[]).length>0 && g.stocks.some(s=>!s.daily || !s.ma5_dir || s.bb_mid===undefined)) need.push(gi);
    });
    if(!snap){
      setTimeout(()=>autoScan(),10000);            // 雲端沒有快照（第一次用）→ 照舊全掃
    }else if(need.length>0){
      setTimeout(()=>autoScanGroups(need),4000);   // 只補掃缺的群組，掃完自動更新快照
    }
    // need 為空 → 資料齊全，直接顯示，一支都不用重掃
  }catch(e){
    btn.textContent='✗ '+(e.message||'失敗'); btn.disabled=false;
    setTimeout(()=>{btn.textContent='⬇ 載雲端';btn.disabled=false;},3000);
  }
}

function toggleHist(){
  const o=document.getElementById('histOverlay');
  o.classList.toggle('open');
  if(o.classList.contains('open')) renderHist();
}
function closeHistBg(e){if(e.target===document.getElementById('histOverlay'))toggleHist();}
function toggleSigHelp(){document.getElementById('sigOverlay').classList.toggle('open');}
function closeSigBg(e){if(e.target===document.getElementById('sigOverlay'))toggleSigHelp();}

function renderHist(){
  const hist=lhi(), el=document.getElementById('histList');
  if(!hist||hist.length===0){el.innerHTML='<div class="hist-none">尚無歷史紀錄</div>';return;}
  let h='';
  hist.forEach(day=>{
    h+=`<div class="h-date">📅 ${day.date}</div>`;
    day.scans.forEach(sc=>{
      h+=`<div class="h-meta">${sc.time} · ${sc.group}</div>`;
      sc.stocks.forEach(s=>{
        const d=s.daily||{}, w=s.weekly||{};
        h+=`<div class="h-row">
          <span class="h-id">${s.id}</span>
          <span class="h-price">${s.price}</span>
          <span class="${sigColor(d.action)}" style="font-size:13px">${d.signal} 日${d.action||''}</span>
          <span class="${sigColor(w.action)}" style="font-size:13px">${w.signal} 週${w.action||''}</span>
        </div>`;
      });
    });
  });
  el.innerHTML=h;
}

function clearHist(){if(!confirm('確定清除所有歷史？'))return;shi([]);renderHist();}

/* ============================================================
   每日戰報（讀 V25 推上 GitHub 的 daily_report.json）
   ============================================================ */
const RPT_KEY = 'donG_rpt';
const EMBEDDED_RPT = {
 "產出時間": "2026-06-05 14:30",
 "日期": "2026-06-05",
 "市場總覽": {
  "市場偏向": "偏多 🔴",
  "多方族群數": 19,
  "空方族群數": 7,
  "起漲股數": 54,
  "強勢創新高": 73,
  "均線提醒數": 0,
  "早期族群": [
   "金融保險",
   "造紙",
   "資訊服務",
   "電器電纜",
   "橡膠"
  ]
 },
 "持股現況": [
  {
   "代號": "3481.TW",
   "名稱": "群創",
   "現價": 53.7,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "3504.TW",
   "名稱": "揚明光",
   "現價": 80.9,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "3221.TWO",
   "名稱": "台嘉碩",
   "現價": 57.1,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "5009.TWO",
   "名稱": "榮剛",
   "現價": 37.25,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "3550.TW",
   "名稱": "聯穎",
   "現價": 24.05,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "1477.TW",
   "名稱": "聚陽",
   "現價": 228.0,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "2330.TW",
   "名稱": "台積電",
   "現價": 2365,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "2492.TW",
   "名稱": "華新科",
   "現價": 416.0,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "3450.TW",
   "名稱": "聯鈞",
   "現價": 501.0,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "2408.TW",
   "名稱": "南亞科",
   "現價": 360.0,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "3630.TWO",
   "名稱": "新鉅科",
   "現價": 29.6,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "6116.TW",
   "名稱": "彩晶",
   "現價": 18.45,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "2618.TW",
   "名稱": "長榮航",
   "現價": 37.7,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "2409.TW",
   "名稱": "友達",
   "現價": 27.1,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  },
  {
   "代號": "1303.TW",
   "名稱": "南亞",
   "現價": 104.5,
   "訊號": "待更新",
   "停損": "−",
   "支撐": "−",
   "壓力": "−",
   "目標": "−",
   "均線慣性": "−",
   "明日預測": "−",
   "明日操作": "待 V25 重算"
  }
 ],
 "今日精選": [
  {
   "類型": "觀察",
   "代號": "2855.TW",
   "名稱": "統一證",
   "現價": 55.5,
   "RS60": "92.3%",
   "均線慣性": "10MA慣性",
   "訊號": "買訊",
   "支撐": "50.0～51",
   "停損": 46.5,
   "壓力": "58～59",
   "進場條件": "突破58或回踩51",
   "理由": "族群:金融保險 評分104.5"
  },
  {
   "類型": "★起漲",
   "代號": "2468.TW",
   "名稱": "華經",
   "現價": 44.75,
   "RS60": "77.6%",
   "均線慣性": "慣性偏弱",
   "訊號": "買訊",
   "支撐": "38.0～39.0",
   "停損": 38.5,
   "壓力": "45.0～46.0",
   "進場條件": "突破45.0或回踩39.0",
   "理由": "族群:資訊服務 評分99.0"
  },
  {
   "類型": "★起漲",
   "代號": "1904.TW",
   "名稱": "正隆",
   "現價": 22.3,
   "RS60": "70.9%",
   "均線慣性": "20MA慣性",
   "訊號": "買訊",
   "支撐": "20.0～20.5",
   "停損": 19.0,
   "壓力": "22.5～23.0",
   "進場條件": "突破22.5或回踩20.5",
   "理由": "族群:造紙 評分97.8"
  },
  {
   "類型": "觀察",
   "代號": "2851.TW",
   "名稱": "中再保",
   "現價": 36.85,
   "RS60": "77.3%",
   "均線慣性": "10MA慣性",
   "訊號": "買訊",
   "支撐": "34.0～36.0",
   "停損": 35.0,
   "壓力": "37.0～37.5",
   "進場條件": "突破37.0或回踩36.0",
   "理由": "族群:金融保險 評分93.3"
  },
  {
   "類型": "★起漲",
   "代號": "1611.TW",
   "名稱": "中電",
   "現價": 15.0,
   "RS60": "62.6%",
   "均線慣性": "慣性偏弱",
   "訊號": "買訊",
   "支撐": "12.5～13.0",
   "停損": 11.5,
   "壓力": "15.0～15.5",
   "進場條件": "突破15.0或回踩13.0",
   "理由": "族群:電器電纜 評分92.8"
  }
 ],
 "早期族群": [
  {
   "族群": "金融保險",
   "階段": "🌱蓄勢發動",
   "RS60": 55.0,
   "動能加速": 7.0,
   "精選個股": [
    {
     "代號": "2855.TW",
     "名稱": "統一證",
     "現價": 55.5,
     "支撐": "50.0～51",
     "壓力": "58～59",
     "停損": 46.5,
     "進場": "突破58或回踩51",
     "風報比": "1:0.3",
     "評分": 104.5
    },
    {
     "代號": "2851.TW",
     "名稱": "中再保",
     "現價": 36.85,
     "支撐": "34.0～36.0",
     "壓力": "37.0～37.5",
     "停損": 35.0,
     "進場": "突破37.0或回踩36.0",
     "風報比": "1:0.1",
     "評分": 93.3
    },
    {
     "代號": "2881.TW",
     "名稱": "富邦金",
     "現價": 114.0,
     "支撐": "110～112",
     "壓力": "114～116",
     "停損": 107.0,
     "進場": "突破114或回踩112",
     "風報比": "−",
     "評分": 91.3
    }
   ]
  },
  {
   "族群": "造紙",
   "階段": "👀早期起漲",
   "RS60": 49.3,
   "動能加速": 13.5,
   "精選個股": [
    {
     "代號": "1904.TW",
     "名稱": "正隆",
     "現價": 22.3,
     "支撐": "20.0～20.5",
     "壓力": "22.5～23.0",
     "停損": 19.0,
     "進場": "突破22.5或回踩20.5",
     "風報比": "1:0.1",
     "評分": 97.8
    },
    {
     "代號": "1905.TW",
     "名稱": "華紙",
     "現價": 14.0,
     "支撐": "12.5～13.0",
     "壓力": "14.0～18.5",
     "停損": 12.5,
     "進場": "突破14.0或回踩13.0",
     "風報比": "−",
     "評分": 90.3
    },
    {
     "代號": "1906.TW",
     "名稱": "寶隆",
     "現價": 11.45,
     "支撐": "10.5～11.0",
     "壓力": "12.0～14.0",
     "停損": 10.5,
     "進場": "突破12.0或回踩11.0",
     "風報比": "1:0.6",
     "評分": 70.7
    }
   ]
  },
  {
   "族群": "資訊服務",
   "階段": "👀早期起漲",
   "RS60": 47.9,
   "動能加速": 13.8,
   "精選個股": [
    {
     "代號": "2468.TW",
     "名稱": "華經",
     "現價": 44.75,
     "支撐": "38.0～39.0",
     "壓力": "45.0～46.0",
     "停損": 38.5,
     "進場": "突破45.0或回踩39.0",
     "風報比": "−",
     "評分": 99.0
    },
    {
     "代號": "5203.TW",
     "名稱": "訊連",
     "現價": 72.0,
     "支撐": "66～70",
     "壓力": "75～76",
     "停損": 65.0,
     "進場": "突破75或回踩70",
     "風報比": "1:0.4",
     "評分": 71.0
    },
    {
     "代號": "2453.TW",
     "名稱": "凌群",
     "現價": 61.0,
     "支撐": "58～61",
     "壓力": "66～67",
     "停損": 60.0,
     "進場": "突破66或回踩61",
     "風報比": "1:5.0",
     "評分": 64.1
    }
   ]
  },
  {
   "族群": "電器電纜",
   "階段": "👀早期起漲",
   "RS60": 44.1,
   "動能加速": 17.5,
   "精選個股": [
    {
     "代號": "1611.TW",
     "名稱": "中電",
     "現價": 15.0,
     "支撐": "12.5～13.0",
     "壓力": "15.0～15.5",
     "停損": 11.5,
     "進場": "突破15.0或回踩13.0",
     "風報比": "−",
     "評分": 92.8
    },
    {
     "代號": "1609.TW",
     "名稱": "大亞",
     "現價": 43.0,
     "支撐": "39.5～40.5",
     "壓力": "44.5～45.5",
     "停損": 36.0,
     "進場": "突破44.5或回踩40.5",
     "風報比": "1:0.2",
     "評分": 77.5
    },
    {
     "代號": "1612.TW",
     "名稱": "宏泰",
     "現價": 40.65,
     "支撐": "37.5～38.5",
     "壓力": "42.5～43.5",
     "停損": 36.5,
     "進場": "突破42.5或回踩38.5",
     "風報比": "1:0.4",
     "評分": 75.1
    }
   ]
  },
  {
   "族群": "橡膠",
   "階段": "👀早期起漲",
   "RS60": 41.0,
   "動能加速": 10.2,
   "精選個股": [
    {
     "代號": "2108.TW",
     "名稱": "南帝",
     "現價": 30.9,
     "支撐": "28.0～28.5",
     "壓力": "31.5～32.0",
     "停損": 27.0,
     "進場": "突破31.5或回踩28.5",
     "風報比": "1:0.2",
     "評分": 75.5
    },
    {
     "代號": "2103.TW",
     "名稱": "台橡",
     "現價": 22.25,
     "支撐": "20.0～20.5",
     "壓力": "22.5～23.0",
     "停損": 19.5,
     "進場": "突破22.5或回踩20.5",
     "風報比": "1:0.1",
     "評分": 66.3
    },
    {
     "代號": "2106.TW",
     "名稱": "建大",
     "現價": 18.4,
     "支撐": "17.0～17.5",
     "壓力": "18.5～19.0",
     "停損": 16.0,
     "進場": "突破18.5或回踩17.5",
     "風報比": "−",
     "評分": 53.8
    }
   ]
  }
 ],
 "明日操作": [
  {
   "代號": "3481.TW",
   "名稱": "群創",
   "動作": "⬜觀察",
   "停損": "−",
   "明日": "待 V25 重算"
  },
  {
   "代號": "3504.TW",
   "名稱": "揚明光",
   "動作": "⬜觀察",
   "停損": "−",
   "明日": "待 V25 重算"
  },
  {
   "代號": "3221.TWO",
   "名稱": "台嘉碩",
   "動作": "⬜觀察",
   "停損": "−",
   "明日": "待 V25 重算"
  },
  {
   "代號": "5009.TWO",
   "名稱": "榮剛",
   "動作": "⬜觀察",
   "停損": "−",
   "明日": "待 V25 重算"
  },
  {
   "代號": "3550.TW",
   "名稱": "聯穎",
   "動作": "⬜觀察",
   "停損": "−",
   "明日": "待 V25 重算"
  }
 ],
 "起漲股": [
  {
   "股票": "3312.TW",
   "名稱": "弘憶股",
   "產業": "電子通路",
   "收盤": 73.2,
   "RS60": "97.2%",
   "RS週": "97.4%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "追價點": 73.0,
   "停損點": 46.5,
   "平台": "無平台"
  },
  {
   "股票": "5285.TW",
   "名稱": "界霖",
   "產業": "半導體",
   "收盤": 99.3,
   "RS60": "95.7%",
   "RS週": "96.8%",
   "均線慣性": "5MA慣性",
   "買賣訊號": "買訊",
   "追價點": 99.0,
   "停損點": 78.0,
   "平台": "10日平台突破(振幅14.5%)"
  },
  {
   "股票": "8454.TW",
   "名稱": "富邦媒",
   "產業": "數位雲端",
   "收盤": 321.0,
   "RS60": "91.2%",
   "RS週": "93.8%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "追價點": 320.0,
   "停損點": 186.0,
   "平台": "無平台"
  },
  {
   "股票": "9136.TW",
   "名稱": "巨騰-DR",
   "產業": "其他",
   "收盤": 16.05,
   "RS60": "90.0%",
   "RS週": "92.3%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 16.0,
   "停損點": 10.5,
   "平台": "無平台"
  },
  {
   "股票": "2493.TW",
   "名稱": "揚博",
   "產業": "電子零組件",
   "收盤": 177.5,
   "RS60": "89.6%",
   "RS週": "91.3%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "追價點": 178.0,
   "停損點": 136.0,
   "平台": "無平台"
  },
  {
   "股票": "6907.TWO",
   "名稱": "雅特力-KY",
   "產業": "上櫃",
   "收盤": 169.0,
   "RS60": "87.1%",
   "RS週": "87.2%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 169.0,
   "停損點": 116.0,
   "平台": "無平台"
  },
  {
   "股票": "3288.TWO",
   "名稱": "點晶",
   "產業": "上櫃",
   "收盤": 24.25,
   "RS60": "87.0%",
   "RS週": "89.5%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 24.0,
   "停損點": 14.5,
   "平台": "無平台"
  },
  {
   "股票": "3114.TWO",
   "名稱": "好德",
   "產業": "上櫃",
   "收盤": 40.6,
   "RS60": "86.8%",
   "RS週": "87.7%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "追價點": 40.5,
   "停損點": 28.0,
   "平台": "無平台"
  },
  {
   "股票": "8070.TW",
   "名稱": "長華*",
   "產業": "電子通路",
   "收盤": 65.3,
   "RS60": "85.5%",
   "RS週": "85.5%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 65.0,
   "停損點": 44.0,
   "平台": "無平台"
  },
  {
   "股票": "5701.TWO",
   "名稱": "劍湖山",
   "產業": "上櫃",
   "收盤": 5.85,
   "RS60": "84.1%",
   "RS週": "87.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 5.75,
   "停損點": 3.25,
   "平台": "無平台"
  },
  {
   "股票": "3066.TWO",
   "名稱": "李洲",
   "產業": "上櫃",
   "收盤": 23.95,
   "RS60": "84.0%",
   "RS週": "78.7%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "追價點": 24.0,
   "停損點": 20.0,
   "平台": "10日平台突破(振幅5.6%)"
  },
  {
   "股票": "3147.TWO",
   "名稱": "大綜",
   "產業": "上櫃",
   "收盤": 266.5,
   "RS60": "82.4%",
   "RS週": "85.5%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "追價點": 265.0,
   "停損點": 178.0,
   "平台": "無平台"
  },
  {
   "股票": "5426.TWO",
   "名稱": "振發",
   "產業": "上櫃",
   "收盤": 27.25,
   "RS60": "81.4%",
   "RS週": "81.1%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 27.0,
   "停損點": 18.5,
   "平台": "無平台"
  },
  {
   "股票": "2440.TW",
   "名稱": "太空梭",
   "產業": "電子零組件",
   "收盤": 20.5,
   "RS60": "79.4%",
   "RS週": "82.4%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "追價點": 20.5,
   "停損點": 16.5,
   "平台": "10日平台突破(振幅10.7%)"
  },
  {
   "股票": "2468.TW",
   "名稱": "華經",
   "產業": "資訊服務",
   "收盤": 44.75,
   "RS60": "77.6%",
   "RS週": "64.3%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 45.0,
   "停損點": 32.5,
   "平台": "無平台"
  },
  {
   "股票": "6585.TW",
   "名稱": "鼎基",
   "產業": "其他",
   "收盤": 109.0,
   "RS60": "76.7%",
   "RS週": "76.0%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "追價點": 109.0,
   "停損點": 93.0,
   "平台": "10日平台突破(振幅8.1%)"
  },
  {
   "股票": "6890.TW",
   "名稱": "來億-KY",
   "產業": "運動休閒",
   "收盤": 231.5,
   "RS60": "76.2%",
   "RS週": "82.7%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "追價點": 230.0,
   "停損點": 166.0,
   "平台": "無平台"
  },
  {
   "股票": "3346.TW",
   "名稱": "麗清",
   "產業": "汽車",
   "收盤": 25.55,
   "RS60": "75.7%",
   "RS週": "76.0%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 25.5,
   "停損點": 16.0,
   "平台": "無平台"
  },
  {
   "股票": "1514.TW",
   "名稱": "亞力",
   "產業": "電機機械",
   "收盤": 149.5,
   "RS60": "75.3%",
   "RS週": "75.8%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "追價點": 150.0,
   "停損點": 118.0,
   "平台": "無平台"
  },
  {
   "股票": "3049.TW",
   "名稱": "精金",
   "產業": "光電",
   "收盤": 17.3,
   "RS60": "75.1%",
   "RS週": "81.3%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 17.5,
   "停損點": 12.0,
   "平台": "無平台"
  },
  {
   "股票": "2483.TW",
   "名稱": "百容",
   "產業": "電子零組件",
   "收盤": 27.7,
   "RS60": "74.8%",
   "RS週": "75.6%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "追價點": 27.5,
   "停損點": 24.0,
   "平台": "10日平台突破(振幅5.5%)"
  },
  {
   "股票": "1708.TW",
   "名稱": "東鹼",
   "產業": "化學",
   "收盤": 47.65,
   "RS60": "74.3%",
   "RS週": "69.5%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 47.5,
   "停損點": 36.5,
   "平台": "無平台"
  },
  {
   "股票": "1718.TW",
   "名稱": "中纖",
   "產業": "化學",
   "收盤": 9.68,
   "RS60": "73.2%",
   "RS週": "75.6%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 9.75,
   "停損點": 6.25,
   "平台": "無平台"
  },
  {
   "股票": "3332.TWO",
   "名稱": "幸康",
   "產業": "上櫃",
   "收盤": 72.6,
   "RS60": "72.6%",
   "RS週": "75.4%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "追價點": 73.0,
   "停損點": 63.0,
   "平台": "無平台"
  },
  {
   "股票": "1904.TW",
   "名稱": "正隆",
   "產業": "造紙",
   "收盤": 22.3,
   "RS60": "70.9%",
   "RS週": "75.5%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "追價點": 22.5,
   "停損點": 18.5,
   "平台": "10日平台突破(振幅8.0%)"
  },
  {
   "股票": "3073.TWO",
   "名稱": "天方能源",
   "產業": "上櫃",
   "收盤": 24.8,
   "RS60": "7.2%",
   "RS週": "7.2%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 25.0,
   "停損點": 19.5,
   "平台": "10日平台突破(振幅11.9%)"
  },
  {
   "股票": "9110.TW",
   "名稱": "越南控-DR",
   "產業": "其他",
   "收盤": 3.96,
   "RS60": "69.8%",
   "RS週": "72.3%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 4.0,
   "停損點": 2.5,
   "平台": "無平台"
  },
  {
   "股票": "1714.TW",
   "名稱": "和桐",
   "產業": "化學",
   "收盤": 12.1,
   "RS60": "69.4%",
   "RS週": "77.1%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "追價點": 12.0,
   "停損點": 9.25,
   "平台": "無平台"
  },
  {
   "股票": "3015.TW",
   "名稱": "全漢",
   "產業": "電子零組件",
   "收盤": 62.7,
   "RS60": "68.1%",
   "RS週": "70.4%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "追價點": 63.0,
   "停損點": 49.0,
   "平台": "10日平台突破(振幅13.5%)"
  },
  {
   "股票": "6140.TWO",
   "名稱": "訊達",
   "產業": "上櫃",
   "收盤": 25.35,
   "RS60": "67.3%",
   "RS週": "62.8%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 25.5,
   "停損點": 19.0,
   "平台": "無平台"
  },
  {
   "股票": "4534.TWO",
   "名稱": "慶騰",
   "產業": "上櫃",
   "收盤": 31.65,
   "RS60": "67.2%",
   "RS週": "53.1%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 31.5,
   "停損點": 22.5,
   "平台": "無平台"
  },
  {
   "股票": "6148.TWO",
   "名稱": "驊宏資",
   "產業": "上櫃",
   "收盤": 37.25,
   "RS60": "65.9%",
   "RS週": "46.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 37.0,
   "停損點": 28.0,
   "平台": "無平台"
  },
  {
   "股票": "9934.TW",
   "名稱": "成霖",
   "產業": "居家生活",
   "收盤": 11.25,
   "RS60": "64.5%",
   "RS週": "65.2%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "追價點": 11.0,
   "停損點": 9.5,
   "平台": "無平台"
  },
  {
   "股票": "1905.TW",
   "名稱": "華紙",
   "產業": "造紙",
   "收盤": 14.0,
   "RS60": "63.8%",
   "RS週": "69.9%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 14.0,
   "停損點": 11.5,
   "平台": "10日平台突破(振幅7.6%)"
  },
  {
   "股票": "8936.TWO",
   "名稱": "國統",
   "產業": "上櫃",
   "收盤": 60.1,
   "RS60": "63.7%",
   "RS週": "59.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 60.0,
   "停損點": 49.0,
   "平台": "10日平台突破(振幅9.4%)"
  },
  {
   "股票": "1611.TW",
   "名稱": "中電",
   "產業": "電器電纜",
   "收盤": 15.0,
   "RS60": "62.6%",
   "RS週": "61.1%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 15.0,
   "停損點": 11.5,
   "平台": "無平台"
  },
  {
   "股票": "3043.TW",
   "名稱": "科風",
   "產業": "其他電子",
   "收盤": 24.2,
   "RS60": "62.2%",
   "RS週": "61.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 24.0,
   "停損點": 20.5,
   "平台": "無平台"
  },
  {
   "股票": "9103.TW",
   "名稱": "美德醫療-DR",
   "產業": "其他",
   "收盤": 5.98,
   "RS60": "61.6%",
   "RS週": "64.9%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "追價點": 6.0,
   "停損點": 5.0,
   "平台": "10日平台突破(振幅11.0%)"
  },
  {
   "股票": "1805.TW",
   "名稱": "寶徠",
   "產業": "建材營造",
   "收盤": 12.1,
   "RS60": "61.6%",
   "RS週": "65.9%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 12.0,
   "停損點": 9.75,
   "平台": "無平台"
  },
  {
   "股票": "6124.TWO",
   "名稱": "業強",
   "產業": "上櫃",
   "收盤": 36.95,
   "RS60": "61.5%",
   "RS週": "57.3%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 37.0,
   "停損點": 29.0,
   "平台": "無平台"
  },
  {
   "股票": "8201.TW",
   "名稱": "無敵",
   "產業": "其他電子",
   "收盤": 15.05,
   "RS60": "60.2%",
   "RS週": "57.6%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 15.0,
   "停損點": 12.5,
   "平台": "10日平台突破(振幅6.5%)"
  },
  {
   "股票": "3027.TW",
   "名稱": "盛達",
   "產業": "通信網路",
   "收盤": 24.25,
   "RS60": "57.2%",
   "RS週": "61.7%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 24.0,
   "停損點": 17.5,
   "平台": "無平台"
  },
  {
   "股票": "911608.TW",
   "名稱": "明輝-DR",
   "產業": "其他",
   "收盤": 3.22,
   "RS60": "49.2%",
   "RS週": "51.0%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 3.25,
   "停損點": 2.5,
   "平台": "10日平台突破(振幅11.4%)"
  },
  {
   "股票": "5202.TWO",
   "名稱": "力新",
   "產業": "上櫃",
   "收盤": 14.75,
   "RS60": "47.1%",
   "RS週": "36.8%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 15.0,
   "停損點": 11.5,
   "平台": "無平台"
  },
  {
   "股票": "3308.TW",
   "名稱": "聯德",
   "產業": "電子零組件",
   "收盤": 23.95,
   "RS60": "46.7%",
   "RS週": "52.1%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 24.0,
   "停損點": 19.5,
   "平台": "10日平台突破(振幅9.0%)"
  },
  {
   "股票": "4426.TW",
   "名稱": "利勤",
   "產業": "紡織纖維",
   "收盤": 9.4,
   "RS60": "42.8%",
   "RS週": "46.5%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 9.5,
   "停損點": 7.5,
   "平台": "無平台"
  },
  {
   "股票": "1515.TW",
   "名稱": "力山",
   "產業": "電機機械",
   "收盤": 25.3,
   "RS60": "41.3%",
   "RS週": "42.6%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 25.5,
   "停損點": 21.0,
   "平台": "無平台"
  },
  {
   "股票": "3284.TWO",
   "名稱": "太普高",
   "產業": "上櫃",
   "收盤": 19.1,
   "RS60": "40.8%",
   "RS週": "32.6%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 19.0,
   "停損點": 15.5,
   "平台": "10日平台突破(振幅9.8%)"
  },
  {
   "股票": "911622.TW",
   "名稱": "泰聚亨-DR",
   "產業": "其他",
   "收盤": 4.1,
   "RS60": "39.2%",
   "RS週": "45.6%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 4.0,
   "停損點": 3.5,
   "平台": "10日平台突破(振幅6.0%)"
  },
  {
   "股票": "1906.TW",
   "名稱": "寶隆",
   "產業": "造紙",
   "收盤": 11.45,
   "RS60": "37.6%",
   "RS週": "42.5%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 11.5,
   "停損點": 9.75,
   "平台": "10日平台突破(振幅6.5%)"
  },
  {
   "股票": "8085.TWO",
   "名稱": "福華",
   "產業": "上櫃",
   "收盤": 16.1,
   "RS60": "33.7%",
   "RS週": "16.8%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 16.0,
   "停損點": 11.0,
   "平台": "無平台"
  },
  {
   "股票": "2072.TW",
   "名稱": "世紀風電",
   "產業": "綠能環保",
   "收盤": 199.0,
   "RS60": "3.8%",
   "RS週": "2.8%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 199.0,
   "停損點": 162.0,
   "平台": "10日平台突破(振幅9.4%)"
  },
  {
   "股票": "7794.TWO",
   "名稱": "宏碁智新",
   "產業": "上櫃",
   "收盤": 34.9,
   "RS60": "3.0%",
   "RS週": "2.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 35.0,
   "停損點": 28.0,
   "平台": "無平台"
  },
  {
   "股票": "9958.TW",
   "名稱": "世紀鋼",
   "產業": "鋼鐵",
   "收盤": 117.5,
   "RS60": "22.2%",
   "RS週": "17.6%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "追價點": 118.0,
   "停損點": 99.0,
   "平台": "10日平台突破(振幅5.4%)"
  }
 ],
 "強勢創新高": [
  {
   "股票": "1809.TW",
   "名稱": "中釉",
   "產業": "玻璃陶瓷",
   "收盤": 58.5,
   "RS60": "98.1%",
   "RS週": "97.7%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "4807.TW",
   "名稱": "日成-KY",
   "產業": "貿易百貨",
   "收盤": 35.35,
   "RS60": "95.9%",
   "RS週": "97.1%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "4931.TWO",
   "名稱": "新盛力",
   "產業": "上櫃",
   "收盤": 260.0,
   "RS60": "95.5%",
   "RS週": "92.8%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "3615.TWO",
   "名稱": "安可",
   "產業": "上櫃",
   "收盤": 57.9,
   "RS60": "93.2%",
   "RS週": "87.7%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2855.TW",
   "名稱": "統一證",
   "產業": "金融保險",
   "收盤": 55.5,
   "RS60": "92.3%",
   "RS週": "93.8%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2409.TW",
   "名稱": "友達",
   "產業": "光電",
   "收盤": 29.25,
   "RS60": "92.0%",
   "RS週": "92.7%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "6265.TWO",
   "名稱": "方土昶",
   "產業": "上櫃",
   "收盤": 63.9,
   "RS60": "91.8%",
   "RS週": "88.8%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "6465.TWO",
   "名稱": "威潤",
   "產業": "上櫃",
   "收盤": 58.0,
   "RS60": "90.7%",
   "RS週": "92.9%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "3406.TW",
   "名稱": "玉晶光",
   "產業": "光電",
   "收盤": 659.0,
   "RS60": "86.4%",
   "RS週": "87.1%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "3057.TW",
   "名稱": "喬鼎",
   "產業": "電腦周邊",
   "收盤": 23.55,
   "RS60": "85.8%",
   "RS週": "88.2%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "6282.TW",
   "名稱": "康舒",
   "產業": "電子零組件",
   "收盤": 70.8,
   "RS60": "85.2%",
   "RS週": "87.2%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "6485.TWO",
   "名稱": "點序",
   "產業": "上櫃",
   "收盤": 124.0,
   "RS60": "84.9%",
   "RS週": "83.9%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "3054.TW",
   "名稱": "立萬利",
   "產業": "食品",
   "收盤": 83.6,
   "RS60": "84.5%",
   "RS週": "63.9%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "5210.TWO",
   "名稱": "寶碩",
   "產業": "上櫃",
   "收盤": 31.3,
   "RS60": "81.7%",
   "RS週": "86.0%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "5353.TWO",
   "名稱": "台林",
   "產業": "上櫃",
   "收盤": 33.5,
   "RS60": "80.8%",
   "RS週": "80.2%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "3511.TWO",
   "名稱": "矽瑪",
   "產業": "上櫃",
   "收盤": 27.0,
   "RS60": "80.5%",
   "RS週": "81.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "8088.TWO",
   "名稱": "品安",
   "產業": "上櫃",
   "收盤": 67.6,
   "RS60": "79.7%",
   "RS週": "68.9%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2883.TW",
   "名稱": "凱基金",
   "產業": "金融保險",
   "收盤": 27.4,
   "RS60": "77.6%",
   "RS週": "80.0%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2390.TW",
   "名稱": "云辰",
   "產業": "其他電子",
   "收盤": 13.1,
   "RS60": "76.6%",
   "RS週": "79.0%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "8277.TWO",
   "名稱": "商丞",
   "產業": "上櫃",
   "收盤": 12.0,
   "RS60": "75.1%",
   "RS週": "83.7%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2364.TW",
   "名稱": "倫飛",
   "產業": "電腦周邊",
   "收盤": 80.6,
   "RS60": "74.2%",
   "RS週": "74.9%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "6126.TWO",
   "名稱": "信音",
   "產業": "上櫃",
   "收盤": 43.0,
   "RS60": "73.0%",
   "RS週": "77.8%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2414.TW",
   "名稱": "精技",
   "產業": "電子通路",
   "收盤": 53.3,
   "RS60": "73.0%",
   "RS週": "68.6%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "8077.TWO",
   "名稱": "洛碁",
   "產業": "上櫃",
   "收盤": 54.2,
   "RS60": "71.5%",
   "RS週": "73.0%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2108.TW",
   "名稱": "南帝",
   "產業": "橡膠",
   "收盤": 30.9,
   "RS60": "70.6%",
   "RS週": "67.9%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "1723.TW",
   "名稱": "中碳",
   "產業": "化學",
   "收盤": 86.5,
   "RS60": "70.0%",
   "RS週": "61.8%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "8076.TWO",
   "名稱": "伍豐",
   "產業": "上櫃",
   "收盤": 28.6,
   "RS60": "68.9%",
   "RS週": "61.3%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "1504.TW",
   "名稱": "東元",
   "產業": "電機機械",
   "收盤": 87.0,
   "RS60": "68.7%",
   "RS週": "71.6%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "1513.TW",
   "名稱": "中興電",
   "產業": "電機機械",
   "收盤": 187.0,
   "RS60": "68.2%",
   "RS週": "66.5%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "1709.TW",
   "名稱": "和益",
   "產業": "化學",
   "收盤": 20.7,
   "RS60": "67.4%",
   "RS週": "69.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "3628.TWO",
   "名稱": "盈正",
   "產業": "上櫃",
   "收盤": 77.5,
   "RS60": "66.5%",
   "RS週": "65.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "1612.TW",
   "名稱": "宏泰",
   "產業": "電器電纜",
   "收盤": 40.65,
   "RS60": "65.9%",
   "RS週": "67.5%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "6982.TWO",
   "名稱": "大井泵浦",
   "產業": "上櫃",
   "收盤": 63.2,
   "RS60": "65.8%",
   "RS週": "69.2%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "4771.TW",
   "名稱": "望隼",
   "產業": "生技醫療",
   "收盤": 207.0,
   "RS60": "65.1%",
   "RS週": "66.3%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "6569.TWO",
   "名稱": "醫揚",
   "產業": "上櫃",
   "收盤": 111.5,
   "RS60": "63.6%",
   "RS週": "63.5%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "1609.TW",
   "名稱": "大亞",
   "產業": "電器電纜",
   "收盤": 43.0,
   "RS60": "63.6%",
   "RS週": "68.0%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "3617.TW",
   "名稱": "碩天",
   "產業": "其他電子",
   "收盤": 221.5,
   "RS60": "63.5%",
   "RS週": "71.6%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2457.TW",
   "名稱": "飛宏",
   "產業": "電子零組件",
   "收盤": 32.05,
   "RS60": "62.7%",
   "RS週": "65.1%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2887.TW",
   "名稱": "台新新光金",
   "產業": "金融保險",
   "收盤": 28.55,
   "RS60": "62.7%",
   "RS週": "63.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "4147.TWO",
   "名稱": "中裕",
   "產業": "上櫃",
   "收盤": 58.6,
   "RS60": "61.9%",
   "RS週": "64.0%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2031.TW",
   "名稱": "新光鋼",
   "產業": "鋼鐵",
   "收盤": 43.0,
   "RS60": "61.0%",
   "RS週": "56.8%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2834.TW",
   "名稱": "臺企銀",
   "產業": "金融保險",
   "收盤": 17.1,
   "RS60": "58.6%",
   "RS週": "62.0%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2912.TW",
   "名稱": "統一超",
   "產業": "貿易百貨",
   "收盤": 246.0,
   "RS60": "58.1%",
   "RS週": "60.2%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "9917.TW",
   "名稱": "中保科",
   "產業": "其他",
   "收盤": 117.0,
   "RS60": "56.8%",
   "RS週": "46.2%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "1446.TW",
   "名稱": "宏和",
   "產業": "紡織纖維",
   "收盤": 16.75,
   "RS60": "56.6%",
   "RS週": "43.1%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "6123.TWO",
   "名稱": "上奇",
   "產業": "上櫃",
   "收盤": 47.3,
   "RS60": "56.2%",
   "RS週": "54.7%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "3058.TW",
   "名稱": "立德",
   "產業": "電子零組件",
   "收盤": 10.5,
   "RS60": "56.0%",
   "RS週": "62.2%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "5530.TWO",
   "名稱": "龍巖",
   "產業": "上櫃",
   "收盤": 54.8,
   "RS60": "54.8%",
   "RS週": "60.9%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "1460.TW",
   "名稱": "宏遠",
   "產業": "紡織纖維",
   "收盤": 7.53,
   "RS60": "54.7%",
   "RS週": "57.7%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "6170.TWO",
   "名稱": "統振",
   "產業": "上櫃",
   "收盤": 53.1,
   "RS60": "54.6%",
   "RS週": "48.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2880.TW",
   "名稱": "華南金",
   "產業": "金融保險",
   "收盤": 37.7,
   "RS60": "54.4%",
   "RS週": "58.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "2849.TW",
   "名稱": "安泰銀",
   "產業": "金融保險",
   "收盤": 14.2,
   "RS60": "52.9%",
   "RS週": "56.5%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "1338.TW",
   "名稱": "廣華-KY",
   "產業": "汽車",
   "收盤": 17.1,
   "RS60": "52.5%",
   "RS週": "60.5%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "1808.TW",
   "名稱": "潤隆",
   "產業": "建材營造",
   "收盤": 31.7,
   "RS60": "52.3%",
   "RS週": "40.5%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "1909.TW",
   "名稱": "榮成",
   "產業": "造紙",
   "收盤": 9.93,
   "RS60": "52.1%",
   "RS週": "53.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "1907.TW",
   "名稱": "永豐餘",
   "產業": "造紙",
   "收盤": 26.4,
   "RS60": "51.6%",
   "RS週": "57.5%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "6115.TW",
   "名稱": "鎰勝",
   "產業": "電子零組件",
   "收盤": 49.9,
   "RS60": "50.4%",
   "RS週": "52.7%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "5706.TW",
   "名稱": "鳳凰",
   "產業": "觀光餐旅",
   "收盤": 53.5,
   "RS60": "49.8%",
   "RS週": "48.2%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "1342.TW",
   "名稱": "八貫",
   "產業": "其他",
   "收盤": 100.5,
   "RS60": "48.0%",
   "RS週": "60.7%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "5508.TWO",
   "名稱": "永信建",
   "產業": "上櫃",
   "收盤": 54.6,
   "RS60": "46.1%",
   "RS週": "41.9%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "1726.TW",
   "名稱": "永記",
   "產業": "化學",
   "收盤": 79.2,
   "RS60": "46.0%",
   "RS週": "49.6%",
   "均線慣性": "10MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "3716.TW",
   "名稱": "中化控股",
   "產業": "生技醫療",
   "收盤": 35.4,
   "RS60": "46.0%",
   "RS週": "50.4%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2801.TW",
   "名稱": "彰銀",
   "產業": "金融保險",
   "收盤": 21.4,
   "RS60": "45.9%",
   "RS週": "46.8%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "3622.TW",
   "名稱": "洋華",
   "產業": "光電",
   "收盤": 61.3,
   "RS60": "45.7%",
   "RS週": "43.2%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "1535.TW",
   "名稱": "中宇",
   "產業": "電機機械",
   "收盤": 52.4,
   "RS60": "45.6%",
   "RS週": "30.2%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "初段"
  },
  {
   "股票": "1537.TW",
   "名稱": "廣隆",
   "產業": "電機機械",
   "收盤": 128.5,
   "RS60": "45.4%",
   "RS週": "44.9%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "1416.TW",
   "名稱": "廣豐",
   "產業": "其他",
   "收盤": 11.8,
   "RS60": "43.3%",
   "RS週": "40.1%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "8341.TW",
   "名稱": "日友",
   "產業": "綠能環保",
   "收盤": 78.6,
   "RS60": "42.7%",
   "RS週": "44.2%",
   "均線慣性": "20MA慣性",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "5880.TW",
   "名稱": "合庫金",
   "產業": "金融保險",
   "收盤": 23.7,
   "RS60": "41.8%",
   "RS週": "45.6%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "1307.TW",
   "名稱": "三芳",
   "產業": "塑膠",
   "收盤": 34.45,
   "RS60": "40.7%",
   "RS週": "45.8%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "2845.TW",
   "名稱": "遠東銀",
   "產業": "金融保險",
   "收盤": 12.55,
   "RS60": "40.5%",
   "RS週": "42.2%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "中段"
  },
  {
   "股票": "8432.TWO",
   "名稱": "東生華",
   "產業": "上櫃",
   "收盤": 52.0,
   "RS60": "40.4%",
   "RS週": "40.6%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  },
  {
   "股票": "4137.TW",
   "名稱": "麗豐-KY",
   "產業": "生技醫療",
   "收盤": 111.5,
   "RS60": "40.3%",
   "RS週": "47.4%",
   "均線慣性": "慣性偏弱",
   "買賣訊號": "買訊",
   "波段位置": "末段"
  }
 ],
 "均線提醒": []
};
let RPT=null, rptTab='市場總覽', rptLoaded=false;
const RTABS=['市場總覽','持股現況','今日精選','早期族群','明日操作'];
const rg=(o,k,d='−')=>(o&&o[k]!=null&&o[k]!=='')?o[k]:d;
function rsig(s){
  s=String(s||'');
  if(s.includes('買')) return `<span class="tg tg-buy">${s}</span>`;
  if(s.includes('賣')) return `<span class="tg tg-sell">${s}</span>`;
  if(s.includes('持有')) return `<span class="tg tg-hold">${s}</span>`;
  if(s.includes('待')) return `<span class="tg tg-warn">${s}</span>`;
  return s==='−'?'':`<span class="tg tg-go">${s}</span>`;
}

// ===== 大盤分頁（完全獨立於戰報：自己的資料 MKT、自己的 localStorage、自己的雲端 market-save/load）=====
const MKT_KEY='donG_mkt';
let MKT=null, mktLoaded=false;
const EMBEDDED_MKT={"日期":"2026-06-07","產出時間":"2026-06-07 15:27","收盤":45070.94,"漲跌":-606.52,"漲跌幅":-1.33,"波段方向":"偏多","波段分數":100,"信心":"強","短線時機":"轉弱","短線註記":["下跌 -1.33%","向下跳空","KD 高檔死叉","RSI 頂背離","高檔短線轉弱"],"操作基調":"波段方向偏多不變，但短線轉弱、拉回中 → 今天別追高，等回穩或回檔到 MA10／MA20 找買點；跌破季線才轉保守。","波段溫度":{"分數":97,"等級":"過熱","組成":{"距年線分位":99,"帶寬分位":99,"60日乖離分位":90}},"短線溫度":{"分數":66,"等級":"偏熱","組成":{"RSI":71,"K":76,"10日乖離分位":45,"區間位置":78}},"組合判讀":"波段熱 + 短線過熱轉弱 → 漲多回檔(非出場)：今天別追高，等拉回 MA10／MA20 找買點；趨勢未破前不空。","降溫路徑":"未明顯下跌","止穩":"—","趨勢":{"週":"多頭","日":"盤整","60分":"盤整","突破訊號":"⬜觀望"},"均線":{"MA5":45621,"MA10":44790,"MA20":43031,"季線":38316,"半年線":34582,"年線":29806,"排列":"多頭排列","帶寬":"發散(分位99%) ← 趨勢明確/延伸"},"長線乖離":{"距年線":51.2,"分位":99},"量價":"量價中性","OBV":"上升","量能":{"位階":"正常(1.0倍)","判讀":"—","量價背離":"無","今量對20日均量":1.0,"量分位":50},"乖離":{"10日":0.63,"20日":4.74,"60日":12.5,"10日分位":45,"20日分位":70,"60日分位":88,"警示":"正常"},"指標":{"KD":"76/83","KD狀態":"中性・死亡交叉","RSI":71,"MACD":"多方・柱狀轉弱","背離":{"MACD":"無","RSI":"頂背離","OBV":"無"}},"結構":{"區間位置":78,"創60日新高":false,"創60日新低":false,"缺口":"向下跳空"},"K線":"無明顯型態","關鍵價位":{"壓力":[45621,46459],"支撐":[44790,43031,40021],"轉多關卡":45621,"轉空關卡":38316,"短線轉強":45350,"短線轉弱":44950},"極值偵測":"🔺 噴出末端警戒：結構極熱 + 出現轉弱/出貨/背離 → 慎防急速回檔（趨勢未破前不空，但別追、減碼控管）","警示":["短線轉弱：下跌 -1.33%、向下跳空、KD 高檔死叉、RSI 頂背離、高檔短線轉弱 → 今天不宜追高","結構過熱(波段溫度97) + 短線轉弱 → 回檔風險升高，別追高、控管倉位","RSI 頂背離 → 漲勢動能轉弱，留意反轉"]};

function biasColor(d){ return d==='偏多'?'#ff453a': d==='偏空'?'#30d158':'#8e8e93'; }  // 台股：偏多=紅、偏空=綠
function tempColor(b){ return b==='過熱'?'#ff453a': b==='偏熱'?'#ff9f0a': b==='中性'?'#8e8e93': b==='偏冷'?'#5ac8fa':'#0a84ff'; }
function shortColor(d){ return d==='轉強'?'#ff453a': d==='轉弱'?'#30d158':'#8e8e93'; }  // 台股：轉強=紅、轉弱=綠

async function loadMarket(force){
  mktLoaded=true;
  const m=document.getElementById('mktMain');
  m.innerHTML='<div class="loading">'+(force?'重新計算今日大盤中…':'自動計算今日大盤中…（伺服器剛喚醒時約需 30～60 秒）')+'</div>';
  // v7.9：先用伺服器自動計算（/api/market-calc）；失敗才退回雲端貼上版 → 本機 → 內建預覽
  try{
    const r=await fetch('/api/market-calc'+(force?'?refresh=1':''),{signal:AbortSignal.timeout(90000)});
    const j=await r.json();
    if(j && j.ok && j.market && (j.market['波段方向']||j.market['波段溫度'])){
      MKT=j.market; MKT.__src='calc'; MKT.__cached=!!j.cached; MKT.__stale=!!j.stale; MKT.__snap_label=j.snapshot_label||'';
      renderMkt(); return;
    }
  }catch(e){}
  try{
    const r=await fetch('/api/market-load',{signal:AbortSignal.timeout(20000)});
    const j=await r.json();
    if(j && j.market){
      MKT=JSON.parse(j.market); MKT.__src='cloud'; MKT.__calcfail=true;
      try{ localStorage.setItem(MKT_KEY, j.market); }catch(e){}
      renderMkt(); return;
    }
  }catch(e){}
  try{
    const saved=localStorage.getItem(MKT_KEY);
    if(saved){ MKT=JSON.parse(saved); MKT.__src='paste'; }
    else { MKT=EMBEDDED_MKT; MKT.__src='preview'; }
  }catch(e){ MKT=EMBEDDED_MKT; MKT.__src='preview'; }
  MKT.__calcfail=true;
  renderMkt();
}
function toggleImportMkt(){
  const p=document.getElementById('impPanelMkt');
  if(p) p.style.display=(p.style.display==='none'||!p.style.display)?'block':'none';
}
function doImportMkt(){
  const box=document.getElementById('impBoxMkt');
  const t=(box.value||'').trim();
  if(!t){ alert('請先貼上「大盤分析」複製來的內容'); return; }
  let obj;
  try{ obj=JSON.parse(t); }catch(e){ alert('格式不對，請回大盤分析重新按「複製今日大盤」再貼一次'); return; }
  if(!obj['波段方向'] && !obj['波段溫度'] && !obj['溫度']){ alert('這份看起來不是大盤資料（少了溫度／波段方向）。請確認是按「複製今日大盤」複製來的，而不是每日戰報。'); return; }
  const str=JSON.stringify(obj);
  try{ localStorage.setItem(MKT_KEY, str); }catch(e){}
  MKT=obj; MKT.__src='paste';
  renderMkt();
  fetch('/api/market-save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({market:str})})
    .then(r=>r.json())
    .then(j=>{
      if(j && j.ok){ MKT.__src='cloud'; if(document.getElementById('mktMain').style.display!=='none') renderMkt(); }
      else { alert('已匯入，但雲端同步失敗，手機可能看不到'); }
    })
    .catch(e=>{ alert('已匯入，但雲端同步失敗，手機可能看不到'); });
}

function toggleTempHelp(){
  const p=document.getElementById('tempHelp');
  if(p) p.style.display=(p.style.display==='none'||!p.style.display)?'block':'none';
}
function renderMkt(){
  const m=document.getElementById('mktMain');
  if(!MKT){ loadMarket(); return; }
  const src=MKT.__src;
  const swT=MKT['波段溫度']||{}, shT=MKT['短線溫度']||{}, legacy=MKT['溫度']||null;
  const hasDual=(MKT['波段溫度']!=null || MKT['短線溫度']!=null);
  const swSc=Number(rg(swT,'分數', legacy?rg(legacy,'分數',0):0))||0, swBd=rg(swT,'等級', legacy?rg(legacy,'等級','—'):'—');
  const shSc=Number(rg(shT,'分數',0))||0, shBd=rg(shT,'等級','—');
  const combo=rg(MKT,'組合判讀', legacy?rg(legacy,'操作含義',''):'');
  const dpath=rg(MKT,'降溫路徑', legacy?rg(legacy,'降溫路徑','—'):'—'), stab=rg(MKT,'止穩', legacy?rg(legacy,'止穩','—'):'—');
  const wd=rg(MKT,'波段方向','—'), sd=rg(MKT,'短線時機','—');
  const tr=MKT['趨勢']||{}, ma=MKT['均線']||{}, ind=MKT['指標']||{}, ya=MKT['長線乖離']||{}, kp=MKT['關鍵價位']||{}, bx=MKT['乖離']||{}, vol=MKT['量能']||{};
  const chg=Number(rg(MKT,'漲跌',0))||0;
  const tbar=(label,sc,bd,sub)=>`<div style="margin:12px 6px 2px">
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:5px">
        <span style="color:#9fb6cc;font-size:13px">🌡 ${label}${sub?`<span style="color:#62788f;font-size:11px">　${sub}</span>`:''}</span>
        <span><b style="font-size:20px;color:${tempColor(bd)}">${sc}</b><span style="color:#62788f;font-size:12px">/100　${bd}</span></span>
      </div>
      <div style="background:#16273b;border-radius:6px;height:11px;overflow:hidden">
        <div style="width:${Math.max(0,Math.min(100,sc))}%;height:100%;background:${tempColor(bd)}"></div>
      </div>
    </div>`;
  let h=`<div class="imp-bar">
    <button class="imp-btn" onclick="toggleImportMkt()">📋 貼上今日大盤（從大盤分析複製來）</button>
    <div class="imp-panel" id="impPanelMkt" style="display:none">
      <textarea class="imp-box" id="impBoxMkt" placeholder="把「大盤分析」那顆「複製今日大盤」複製到的內容，貼在這裡"></textarea>
      <button class="imp-do" onclick="doImportMkt()">匯入</button>
    </div>
  </div>`;
  h+=`<div class="rpt-date">資料日期：${rg(MKT,'日期')}　產出 ${rg(MKT,'產出時間','')}</div>`;
  h+= src==='calc' ? `<div class="rpt-src live">● ${MKT.__snap_label ? MKT.__snap_label : ('自動計算・資料日 '+rg(MKT,'日期'))}${MKT.__stale?'（⚠ 本次重算失敗，顯示上一次結果）':''}　<a href="javascript:void(0)" onclick="loadMarket(true)" style="color:#38bdf8">🔄 重新計算</a></div>`
     : src==='cloud' ? `<div class="rpt-src live">● 已同步雲端（手機／電腦都看得到）</div>`
     : src==='paste' ? `<div class="rpt-src live">● 已匯入今日大盤</div>`
     : `<div class="rpt-src cache">● 內建預覽資料（貼上今日大盤後即更新）</div>`;
  if(src!=='calc' && MKT.__calcfail) h+=`<div class="rpt-src cache">● 自動計算暫時失敗，先顯示上面這份；<a href="javascript:void(0)" onclick="loadMarket(true)" style="color:#38bdf8">🔄 再試一次</a></div>`;
  if(src==='calc' && (MKT['資料修正']||[]).length) h+=`<div class="rpt-src" style="color:#7aa8d0">資料校正：${(MKT['資料修正']||[]).join('；')}</div>`;
  h+=`<div class="ov">
    <div class="ov-bias" style="color:${biasColor(wd)}">波段 ${wd}</div>
    <div style="text-align:center;color:#9fb6cc;font-size:14px;margin-top:-4px">
      加權指數 <b style="color:#fff">${rg(MKT,'收盤')}</b>
      <span style="color:${chg>=0?'#ff453a':'#30d158'}">${chg>=0?'▲':'▼'}${Math.abs(chg)} (${rg(MKT,'漲跌幅')}%)</span>
    </div>`;
  if(hasDual){
    h+=tbar('波段溫度',swSc,swBd,'中長線結構');
    h+=tbar('短線溫度',shSc,shBd,'今日過熱/拉回');
  } else {
    h+=tbar('大盤溫度',swSc,swBd,'');
  }
  if(combo) h+=`<div style="color:#cfe0f0;font-size:13px;margin:10px 6px 2px;line-height:1.55">組合判讀：${combo}</div>`;
  const _ex=rg(MKT,'極值偵測','');
  if(_ex){ const _up=_ex.indexOf('🔺')>=0; h+=`<div style="margin:8px 6px 2px;padding:9px 11px;border-radius:8px;font-size:13px;line-height:1.5;background:${_up?'#3a1d1d':'#10283f'};border:1px solid ${_up?'#7a2e2e':'#2e5a7a'};color:${_up?'#ff9f9f':'#9fd2ff'}">${_ex}</div>`; }
  if(dpath!=='—' && dpath!=='未明顯下跌'){
    h+=`<div style="color:#9fb6cc;font-size:12px;margin:2px 6px 0">降溫路徑：${dpath}／止穩：${stab}</div>`;
  }
  h+=`<button onclick="toggleTempHelp()" style="margin:10px 6px 0;background:#16273b;color:#9fb6cc;border:1px solid #1e3a5f;border-radius:8px;padding:6px 12px;font-size:12px;cursor:pointer">🌡 溫度怎麼看？（點開說明）</button>
    <div id="tempHelp" style="display:none;margin:8px 6px 0;background:#0f1d2e;border:1px solid #1e3a5f;border-radius:8px;padding:11px;font-size:12px;color:#cfe0f0;line-height:1.75">
      <div style="color:#ffd479;margin-bottom:7px">關鍵：溫度是「位階（有多熱）」，不是「方向」。要不要動，要配下面的「短線時機（轉強/轉弱）」一起看 —— 例如短線偏熱 + 轉弱 = 拉回。</div>
      <div style="color:#7fd1ff;margin:6px 0 2px"><b>🌡 波段溫度（慢・中長線結構）</b></div>
      80–100 過熱：別追高、控倉，但趨勢仍可能漲（高≠賣）<br>
      60–80 偏熱：多頭健康延伸，正常持有<br>
      40–60 中性：看波段方向操作<br>
      20–40 偏冷：結構打底中<br>
      0–20 過冷：中長線相對低風險區（等方向轉，不是一冷就買）
      <div style="color:#7fd1ff;margin:9px 0 2px"><b>🌡 短線溫度（快・今日）</b></div>
      80–100 過熱：隨時可能拉回，別追高<br>
      60–80 偏熱：一轉弱就是拉回訊號<br>
      40–60 中性：短線正常<br>
      20–40 偏冷：拉回到位（波段多→找買點）<br>
      0–20 過冷：急跌止穩→可短打搶反彈；緩跌→不搶
      <div style="color:#62788f;margin-top:8px;font-size:11px">溫度擅長標極端、給背景、提醒紀律；不擅長抓精確高低點。當風險溫度計用，不當買賣開關。</div>
    </div>`;
  h+=`</div>`;
  // ===== ★ v4 新增：收盤價買賣訊號卡（同天天app/V27 個股訊號邏輯，讀 大盤分析 V1.2+ 的「收盤價訊號」欄位）=====
  const cs=MKT['收盤價訊號']||null;
  if(cs){
    const dA=rg(cs,'日線','—'), wA=rg(cs,'週線','—');
    const dD=Number(rg(cs,'日線天數',0))||0, wD=Number(rg(cs,'週線週數',0))||0;
    const buyLv=rg(cs,'買進關卡','−'), sellLv=rg(cs,'賣出關卡','−');
    const inMkt=(dA==='買進'||dA==='持有');
    h+=`<div class="card" style="border-color:#38bdf8">
      <div class="card-meta" style="color:#38bdf8;font-weight:700">📌 收盤價買賣訊號（2日收盤突破，同個股訊號邏輯）</div>
      <div style="display:flex;gap:10px;margin-top:8px">
        <div style="flex:1;text-align:center;background:#0d1b2a;border:1px solid #1e3a5f;border-radius:10px;padding:10px 6px">
          <div style="font-size:11px;color:#7aa8d0">日線</div>
          <div class="${sigColor(dA)}" style="font-size:24px;font-weight:800">${dA}</div>
          ${dD>0?`<div style="font-size:12px;color:#ff9f0a;font-weight:600">第 ${dD} 天</div>`:''}
        </div>
        <div style="flex:1;text-align:center;background:#0d1b2a;border:1px solid #1e3a5f;border-radius:10px;padding:10px 6px">
          <div style="font-size:11px;color:#7aa8d0">週線</div>
          <div class="${sigColor(wA)}" style="font-size:24px;font-weight:800">${wA}</div>
          ${wD>0?`<div style="font-size:12px;color:#ff9f0a;font-weight:600">第 ${wD} 週</div>`:''}
        </div>
      </div>
      <div class="card-meta" style="margin-top:8px;font-size:13px">
        ${inMkt?`<span>明日收盤 跌破 <b class="c-sell">${sellLv}</b> → 賣出；守住則續抱</span>`
               :`<span>明日收盤 突破 <b class="c-buy">${buyLv}</b> → 買進；未突破續空手</span>`}
      </div>
    </div>`;
  }
  h+=`<div class="card">
    <div class="card-meta"><span>波段方向 <b style="color:${biasColor(wd)}">${wd}</b>（分 ${rg(MKT,'波段分數')}／信心 ${rg(MKT,'信心')}）</span></div>
    <div class="card-meta"><span>短線時機 <b style="color:${shortColor(sd)}">${sd}</b></span></div>
    <div class="card-meta" style="color:#cfe0f0;line-height:1.6">操作基調：${rg(MKT,'操作基調','')}</div>
  </div>`;
  h+=`<div class="card">
    <div class="card-meta"><span>趨勢　週<b>${rg(tr,'週')}</b>　日<b>${rg(tr,'日')}</b>　60分<b>${rg(tr,'60分')}</b></span></div>
    <div class="card-meta"><span>日線突破 <b>${rg(tr,'突破訊號')}</b></span></div>
    <div class="card-meta"><span>均線排列 <b>${rg(ma,'排列')}</b></span></div>
    <div class="card-meta"><span>MA5 <b>${rg(ma,'MA5')}</b>／MA10 <b>${rg(ma,'MA10')}</b>／MA20 <b>${rg(ma,'MA20')}</b>／季線 <b>${rg(ma,'季線')}</b>／年線 <b>${rg(ma,'年線')}</b></span></div>
    <div class="card-meta"><span>帶寬 <b>${rg(ma,'帶寬')}</b></span></div>
    <div class="card-meta"><span>長線 距年線 <b>${rg(ya,'距年線')}%</b>（分位${rg(ya,'分位')}%）</span></div>
  </div>`;
  h+=`<div class="card">
    <div class="card-meta" style="color:#ffd479">量能</div>
    <div class="card-meta"><span>位階 <b>${rg(vol,'位階','—')}</b>　量價 <b>${rg(MKT,'量價','—')}</b>　OBV <b>${rg(MKT,'OBV','—')}</b></span></div>`;
  if(rg(vol,'判讀','—')!=='—') h+=`<div class="card-meta"><span style="color:#cfe0f0">${rg(vol,'判讀')}</span></div>`;
  if(rg(vol,'量價背離','無')!=='無' && rg(vol,'量價背離','無')!=='無量資料') h+=`<div class="card-meta"><span style="color:#cfe0f0">量價背離：${rg(vol,'量價背離')}</span></div>`;
  h+=`</div>`;
  h+=`<div class="card">
    <div class="card-meta"><span>KD <b>${rg(ind,'KD')}</b>（${rg(ind,'KD狀態')}）　RSI <b>${rg(ind,'RSI')}</b>　MACD <b>${rg(ind,'MACD')}</b></span></div>
    <div class="card-meta"><span>乖離 10日 <b>${rg(bx,'10日')}%</b>(分位${rg(bx,'10日分位', rg(bx,'分位'))}%)　20日 <b>${rg(bx,'20日')}%</b>(分位${rg(bx,'20日分位','−')}%)　60日 <b>${rg(bx,'60日','−')}%</b>(分位${rg(bx,'60日分位','−')}%)</span></div>
    <div class="card-meta"><span>→ ${rg(bx,'警示')}</span></div>
  </div>`;
  h+=`<div class="card">
    <div class="card-meta"><span>壓力 <b class="c-sell">${(kp['壓力']||[]).join('、')||'−'}</b></span></div>
    <div class="card-meta"><span>支撐 <b class="c-buy">${(kp['支撐']||[]).join('、')||'−'}</b></span></div>
    <div class="card-meta"><span>波段　站上 <b class="c-buy">${rg(kp,'轉多關卡')}</b> 轉強｜跌破 <b class="c-sell">${rg(kp,'轉空關卡')}</b> 轉弱</span></div>
    <div class="card-meta"><span>短線　站上 <b class="c-buy">${rg(kp,'短線轉強')}</b> 轉強｜跌破 <b class="c-sell">${rg(kp,'短線轉弱')}</b> 轉弱（日內/明日）</span></div>
  </div>`;
  const warns=MKT['警示']||[];
  h+=`<div class="card"><div class="card-meta" style="color:#ffd479">⚠ 警示</div>`;
  h+= warns.length? warns.map(w=>`<div class="card-meta" style="color:#cfe0f0;line-height:1.5">• ${w}</div>`).join('') : '<div class="card-meta">無</div>';
  h+=`</div>`;
  m.innerHTML=h;
}

// ===== 自選總覽：垂直儀表板（v6.9）=====
const DASH_SECTIONS = [
  { title:'🔀 均線排列（趨勢濾網）', color:'#ff9f0a', items:[
      ['bull_align','多頭排列 · 主升段候選'], ['bear_align','空頭排列 · 主跌段／該閃'] ]},
  { title:'📊 訊號', color:'#38bdf8', items:[
      ['buy','買進'], ['sell','賣出'], ['hold','持有'], ['idle','空手'], ['down','持有＋收跌 · 拉回低接觀察'], ['idle_up','空手＋收漲 · 反彈觀察'], ['change','訊號異動'] ]},
  { title:'📈 型態', color:'#a78bfa', items:[
      ['newhigh','創10日新高'], ['newlow','創10日新低'] ]},
  { title:'🟢 均線支撐（上揚·回踩點）', color:'#34c759', items:[
      ['near5','5日線支撐'], ['near10','10日線支撐'], ['near20','月線支撐'], ['near60','季線支撐'] ]},
  { title:'🔴 均線壓力（下彎·反壓）', color:'#ff453a', items:[
      ['press','均線反壓'] ]},
  { title:'📏 布林通道（22日）', color:'#ff9f0a', items:[
      ['bb_squeeze','布林收口 · 變盤前兆'], ['bb_upper','貼上軌 · 強勢／過熱'], ['bb_lower','貼下軌 · 弱勢／超跌'] ]},
  { title:'📆 週線', color:'#7aa8d0', items:[
      ['whold_dbuy','週持有＋日買進'], ['wbuy','週線買進'], ['wsell','週線賣出'] ]},
];

function dashMini(s){
  const d=s.daily||{}, w=s.weekly||{};
  // 台股慣例：買進紅、賣出綠、持有黃、空手灰
  const sc=a=> a==='買進'?'#ff453a':a==='賣出'?'#34c759':a==='持有'?'#ffd60a':'#9fb2c6';
  const chg = s.prev_price ? ((s.price-s.prev_price)/s.prev_price*100) : null;
  const chgTxt = chg!=null ? ((chg>=0?'+':'')+chg.toFixed(1)+'%') : '';
  const chgCol = chg==null?'#9fb2c6':(chg>=0?'#ff453a':'#34c759');
  return `<div class="dmini" onclick="gotoStock('${s.id}')">
    <span class="dm-id">${s.id}</span>
    <span class="dm-nm">${s.name||''}</span>
    <span class="dm-pr" style="color:${chgCol}">${s.price!=null?s.price:'—'}</span>
    <span class="dm-ch" style="color:${chgCol}">${chgTxt}</span>
    <span class="dm-sg" style="color:${sc(d.action)}">日${d.action||'—'}</span>
    <span class="dm-sg" style="color:${sc(w.action)};opacity:.8">週${w.action||'—'}</span>
  </div>`;
}

// ===== 今日精選：從全部自選股挑出最佳進場標的（多方／空方）=====
// 設計原則（建東鐵律）：以「最佳進場點」為主、強勢為加分；追高/過熱扣分；
// 牛皮股（無排列、無發動）自然進不了榜；寧缺勿濫。
function longPickScore(s){
  if(!s || !s.daily) return null;
  const d=s.daily.action;
  // v7.26：只留核心門檻（寶塔買進/持有＋站上10MA），其餘排除條件改為標籤，不再刪除
  const ma10 = s.ma10d!=null ? s.ma10d : s.ma10;
  if(d!=='買進' && d!=='持有') return null;
  if(ma10 && s.price < ma10) return null;
  const bull = s.ma5&&s.ma20&&s.ma60d && s.price>s.ma5 && s.ma5>s.ma20 && s.ma20>s.ma60d;
  const bear = s.ma5&&s.ma20&&s.ma60d && s.price<s.ma5 && s.ma5<s.ma20 && s.ma20<s.ma60d;
  const chg = s.prev_price ? (s.price-s.prev_price)/s.prev_price*100 : 0;
  // 「撐住」判斷：股價要站在均線上方或僅微幅下方，才算回踩不破
  const holds=(m)=> m && s.price>=m*0.985;
  let sc=0; const why=[];
  // 結構（強勢加分）
  if(bull){ sc+=30; why.push('多頭排列'); }
  else if(s.ma20 && s.price>s.ma20){ sc+=10; }
  if(s.ma60d_dir==='up'){ sc+=12; why.push('季線上揚'); }
  if(s.ma20_dir==='up'){ sc+=6; }
  // 最佳進場點（回踩上揚均線「且撐住」，權重最高）
  if(s.near_ma60d && s.ma60d_dir==='up' && holds(s.ma60d)){ sc+=25; why.push('回踩季線撐住'); }
  else if(s.near_ma20 && s.ma20_dir==='up' && holds(s.ma20)){ sc+=22; why.push('回踩月線撐住'); }
  else if(s.near_ma10 && s.ma10_dir==='up' && holds(s.ma10)){ sc+=18; why.push('回踩10日線撐住'); }
  else if(s.near_ma5 && s.ma5_dir==='up' && holds(s.ma5)){ sc+=15; why.push('回踩5日線撐住'); }
  // 訊號
  if(d==='買進'){ sc += (s.daily.days||0)<=3 ? 18 : 12; why.push('日買進'); }
  else if(d==='持有'){ sc+=8; why.push('日持有'); }
  // 布林
  const bb=s.bb_state||'';
  if(bb.indexOf('收口')>=0 && s.ma60d_dir==='up'){ sc+=10; why.push('布林收口偏多'); }
  if(bb.indexOf('上軌')>=0){ sc-=12; why.push('貼上軌過熱'); }
  // 當日帶量發動（加分，不主導）
  if(s.vol_ratio && s.vol_ratio>=1.5 && chg>=5){ sc+=8; why.push('帶量發動'); }
  if(bear) why.push('⚠空頭排列');
  if(s.new_low_10) why.push('⚠近10日低');
  if(chg <= -3) why.push('⚠今日回檔'+chg.toFixed(1)+'%');
  if(s.ma20 && (s.price/s.ma20-1)*100 > 15) why.push('🔥過熱等拉回10MA');
  return {score:sc, why:why};
}
function shortPickScore(s){
  if(!s || !s.daily) return null;
  const d=s.daily.action;
  const bullReal = s.ma5&&s.ma20&&s.ma60d && s.price>s.ma5 && s.ma5>s.ma20 && s.ma20>s.ma60d;
  const bear = s.ma5&&s.ma20&&s.ma60d && s.price<s.ma5 && s.ma5<s.ma20 && s.ma20<s.ma60d;
  if(bullReal) return null;        // 多頭排列不做空
  if(s.new_high_10) return null;   // 創新高不做空
  if(d==='買進') return null;      // 日買進不做空
  let sc=0; const why=[];
  if(bear){ sc+=30; why.push('空頭排列'); }
  if(s.ma60d_dir==='down'){ sc+=15; why.push('季線下彎'); }
  if(s.ma20_dir==='down'){ sc+=8; }
  // 最佳空點：反彈到上方下彎均線反壓
  const nr=(p,m)=>p&&m&&Math.abs(p-m)/m<=0.03;
  const above=[['5日線',s.ma5,s.ma5_dir],['10日線',s.ma10,s.ma10_dir],['月線',s.ma20,s.ma20_dir],['季線',s.ma60d,s.ma60d_dir]]
    .find(x=>x[2]==='down' && x[1]>s.price && nr(s.price,x[1]));
  if(above){ sc+=20; why.push('反彈觸'+above[0]+'反壓'); }
  if(d==='賣出'){ sc+=15; why.push('日賣出'); }
  const bb=s.bb_state||'';
  if(bb.indexOf('上軌')>=0 && s.ma60d_dir==='down'){ sc+=12; why.push('反彈貼上軌'); }
  if(bb.indexOf('收口')>=0 && s.ma60d_dir==='down'){ sc+=8; why.push('布林收口偏空'); }
  if(bb.indexOf('下軌')>=0){ sc-=10; }   // 已超跌，避免追空殺低
  if(s.new_low_10){ sc-=5; }             // 已跌深
  return {score:sc, why:why};
}
function topPicks(){
  const seen=new Set(), all=[];
  groups.forEach(g=>(g.stocks||[]).forEach(s=>{
    if(s && s.id && s.daily && !seen.has(s.id)){ seen.add(s.id); all.push(s); }
  }));
  const longs=[], shorts=[];
  all.forEach(s=>{
    const L=longPickScore(s);  if(L) longs.push({s:s,score:L.score,why:L.why});
    const S=shortPickScore(s); if(S && S.score>=35 && !isReboundProtected(s.id)) shorts.push({s:s,score:S.score,why:S.why});
  });
  longs.sort((a,b)=>((b.s.daily&&b.s.daily.action==='買進'?1:0)-(a.s.daily&&a.s.daily.action==='買進'?1:0))||(b.score-a.score));
  shorts.sort((a,b)=>b.score-a.score);
  return {longs:longs, shorts:shorts};
}
function pickRow(p){
  const s=p.s, d=s.daily||{}, w=s.weekly||{};
  const col=a=> a==='買進'?'#ff453a':a==='賣出'?'#34c759':a==='持有'?'#ffd60a':'#9fb2c6';
  const chg=s.prev_price?((s.price-s.prev_price)/s.prev_price*100):null;
  const chgCol=chg==null?'#9fb2c6':(chg>=0?'#ff453a':'#34c759');
  const chgTxt=chg!=null?((chg>=0?'+':'')+chg.toFixed(1)+'%'):'';
  return `<div class="pick-row" onclick="gotoStock('${s.id}')">
    <div class="pick-top">
    <span class="dm-id">${s.id}</span>
    <span class="pk-nm">${s.name||''}</span>
    <span class="pk-pr" style="color:${chgCol}">${s.price!=null?s.price:'—'}</span>
    <span class="pk-ch" style="color:${chgCol}">${chgTxt}</span>
    <span class="pk-sg" style="color:${col(d.action)}">日${d.action||'—'}</span>
    <span class="pk-sg" style="color:${col(w.action)};opacity:.85">週${w.action||'—'}</span>
    </div>
    <div class="pick-why">${p.why.slice(0,4).join('・')}</div>
  </div>`;
}

function renderDashboard(){
  syncLatest();
  const anyData = groups.some(g=>(g.stocks||[]).some(s=>s.daily));
  let h='<div class="dash-wrap">';
  if(!anyData){
    h+='<div class="empty">尚無掃描資料——請先到「自選」讓它掃描一次，再回來看總覽</div>';
  } else {
    // ⭐ 今日精選（置頂）：多方／空方各挑最佳進場 3～5 檔
    const picks=topPicks();
    h+='<div class="dash-sec"><div class="dash-sec-h" style="color:#ffd60a;border-color:#ffd60a">⭐ 今日精選（最佳進場）</div>';
    h+='<div class="pick-sub" style="color:#ff6b6b">多方推薦'+(picks.longs.length?'（'+picks.longs.length+'）':'')+'</div>';
    h+= picks.longs.length ? picks.longs.map(pickRow).join('') : '<div class="pick-none">今日無明確多方標的（寧缺勿濫）</div>';
    h+='<div class="pick-sub" style="color:#5bd17a;margin-top:10px">空方推薦'+(picks.shorts.length?'（'+picks.shorts.length+'）':'')+'</div>';
    h+= picks.shorts.length ? picks.shorts.map(pickRow).join('') : '<div class="pick-none">今日無明確空方標的</div>';
    h+='</div>';
    let total=0;
    DASH_SECTIONS.forEach(sec=>{
      let block='';
      sec.items.forEach(([type,label])=>{
        const list=sortBySignal(filterSpecial(type));
        if(list.length===0) return;
        total+=list.length;
        const catId='cat_'+type;
        block+=`<div class="dash-cat" onclick="toggleCat('${catId}',this)"><span class="dash-cat-t">▸ ${label}</span><span class="dash-cat-n">${list.length}</span></div>`;
        block+=`<div class="dash-mini" id="${catId}" style="display:none">`+list.map(s=>dashMini(s)).join('')+`</div>`;
      });
      if(block){
        h+=`<div class="dash-sec"><div class="dash-sec-h" style="color:${sec.color};border-color:${sec.color}">${sec.title}</div>${block}</div>`;
      }
    });
    if(total===0) h+='<div class="empty">目前沒有任何分類觸發</div>';
  }
  h+='</div>';
  document.getElementById('dashMain').innerHTML=h;
}

// 同一股票可能在多個群組、資料不同步 → 全部統一成「資料日期最新」的那份，
// 讓自選各群組與總覽顯示同一個價格、同一套判斷，杜絕舊資料誤判（如錯誤的創新低）
function syncLatest(){
  const best={};
  groups.forEach(g=>(g.stocks||[]).forEach(s=>{
    if(!s||!s.id||!s.daily) return;
    const b=best[s.id];
    if(!b || String(s.data_date||'') > String(b.data_date||'')) best[s.id]=s;
  }));
  groups.forEach(g=>{
    if(!g.stocks) return;
    g.stocks.forEach((s,i)=>{
      if(s&&s.id&&best[s.id]&&best[s.id]!==s){
        g.stocks[i]=Object.assign({}, best[s.id], {id:s.id});
      }
    });
  });
}

function toggleCat(id,el){
  const box=document.getElementById(id);
  if(!box) return;
  const open = box.style.display!=='none';
  box.style.display = open ? 'none' : 'flex';
  const t = el.querySelector('.dash-cat-t');
  if(t) t.textContent = (open?'▸':'▾') + t.textContent.slice(1);
  el.classList.toggle('open', !open);
}

function gotoStock(id){
  for(let i=0;i<groups.length;i++){
    if((groups[i].stocks||[]).some(s=>s.id===id)){
      cur=i; selectView('track');
      setTimeout(()=>{
        const el=[...document.querySelectorAll('.stk-id,.col-id')].find(e=>e.textContent.trim()===id);
        if(el) el.scrollIntoView({block:'center',behavior:'smooth'});
      },120);
      return;
    }
  }
}

function selectView(v){
  const track=(v==='track');
  const mkt=(v==='大盤');
  const dash=(v==='dash');
  document.querySelectorAll('.bottomnav button').forEach(b=>b.classList.toggle('on', b.dataset.view===v));
  document.getElementById('tabs').style.display      = track?'flex':'none';
  document.getElementById('main').style.display      = track?'block':'none';
  document.getElementById('trackBtns').style.display = track?'flex':'none';
  document.getElementById('mktMain').style.display   = mkt?'block':'none';
  document.getElementById('dashMain').style.display  = dash?'block':'none';
  const rpt=document.getElementById('rptMain'); if(rpt) rpt.style.display='none';
  window.scrollTo(0,0);
  if(track){ render(); return; }
  if(mkt){ if(!mktLoaded){ loadMarket(); } else { renderMkt(); } return; }
  if(dash){ renderDashboard(); return; }
}

function renderRptTabs(){
  document.getElementById('rptTabs').innerHTML=RTABS.map(t=>
    `<button class="tab${t===rptTab?' active':''}" onclick="rptSw('${t}')">${t}</button>`
  ).join('');
}
function rptSw(t){ rptTab=t; renderRpt(); window.scrollTo(0,0); }

async function loadReport(){
  rptLoaded=true;
  const m=document.getElementById('rptMain');
  m.innerHTML='<div class="loading">載入每日戰報中…</div>';
  // 先試雲端（這樣手機也能讀到電腦貼的）
  try{
    const r=await fetch('/api/report-load',{signal:AbortSignal.timeout(20000)});
    const j=await r.json();
    if(j && j.report){
      RPT=JSON.parse(j.report); RPT.__src='cloud';
      try{ localStorage.setItem(RPT_KEY, j.report); }catch(e){}
      renderRpt(); return;
    }
  }catch(e){}
  // 雲端沒有 → 本機 → 內建預覽
  try{
    const saved=localStorage.getItem(RPT_KEY);
    if(saved){ RPT=JSON.parse(saved); RPT.__src='paste'; }
    else { RPT=EMBEDDED_RPT; RPT.__src='preview'; }
  }catch(e){ RPT=EMBEDDED_RPT; RPT.__src='preview'; }
  renderRpt();
}
function toggleImport(){
  const p=document.getElementById('impPanel');
  if(p) p.style.display = (p.style.display==='none'||!p.style.display)?'block':'none';
}
function doImport(){
  const box=document.getElementById('impBox');
  const t=(box.value||'').trim();
  if(!t){ alert('請先貼上 V25 複製來的內容'); return; }
  let obj;
  try{ obj=JSON.parse(t); }catch(e){ alert('格式不對，請回 V25 重新按「複製今日戰報」再貼一次'); return; }
  const str=JSON.stringify(obj);
  try{ localStorage.setItem(RPT_KEY, str); }catch(e){}
  RPT=obj; RPT.__src='paste';
  rptTab='市場總覽';
  renderRpt();
  // 背景同步到雲端（讓手機也讀得到）
  fetch('/api/report-save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({report:str})})
    .then(r=>r.json())
    .then(j=>{
      if(j && j.ok){ RPT.__src='cloud'; if(document.getElementById('rptMain').style.display!=='none') renderRpt(); }
      else { alert('已匯入，但雲端同步失敗，手機可能看不到'); }
    })
    .catch(e=>{ alert('已匯入，但雲端同步失敗，手機可能看不到'); });
}

function renderRpt(){
  const m=document.getElementById('rptMain');
  if(!RPT){ loadReport(); return; }
  const src = RPT.__src;
  let h=`<div class="imp-bar">
    <button class="imp-btn" onclick="toggleImport()">📋 貼上今日戰報（從 V25 複製來）</button>
    <div class="imp-panel" id="impPanel" style="display:none">
      <textarea class="imp-box" id="impBox" placeholder="把 V25 那顆「複製今日戰報」複製到的內容，貼在這裡"></textarea>
      <button class="imp-do" onclick="doImport()">匯入</button>
    </div>
  </div>`;
  h+=`<div class="rpt-date">資料日期：${rg(RPT,'日期')}　產出 ${rg(RPT,'產出時間','')}</div>`;
  h+= src==='cloud' ? `<div class="rpt-src live">● 已同步雲端（手機／電腦都看得到）</div>`
     : src==='paste' ? `<div class="rpt-src live">● 已匯入今日戰報</div>`
     : `<div class="rpt-src cache">● 內建預覽資料（貼上今日戰報後即更新）</div>`;
  if(rptTab==='市場總覽')      h+=rptMarket();
  else if(rptTab==='持股現況') h+=rptHold();
  else if(rptTab==='今日精選') h+=rptPick();
  else if(rptTab==='早期族群') h+=rptEarly();
  else if(rptTab==='明日操作') h+=rptTmr();
  m.innerHTML=h;
  document.querySelectorAll('.rtoggle button').forEach(b=>b.onclick=()=>{
    document.querySelectorAll('.rtoggle button').forEach(x=>x.classList.remove('on'));
    document.querySelectorAll('.rpane').forEach(x=>x.classList.remove('on'));
    b.classList.add('on');document.getElementById(b.dataset.pane).classList.add('on');
  });
}

function rptMarket(){
  const o=RPT['市場總覽']||{};
  const rise=RPT['起漲股']||[], nh=RPT['強勢創新高']||[];
  let h=`<div class="ov">
    <div class="ov-bias">${rg(o,'市場偏向')}</div>
    <div class="ov-grid">
      <div class="ov-stat"><div class="ov-k">多方族群</div><div class="ov-v c-buy">${rg(o,'多方族群數','0')}</div></div>
      <div class="ov-stat"><div class="ov-k">空方族群</div><div class="ov-v c-sell">${rg(o,'空方族群數','0')}</div></div>
      <div class="ov-stat"><div class="ov-k">起漲股</div><div class="ov-v">${rg(o,'起漲股數','0')}</div></div>
      <div class="ov-stat"><div class="ov-k">強勢創新高</div><div class="ov-v">${rg(o,'強勢創新高','0')}</div></div>
    </div>
    ${(o['早期族群']&&o['早期族群'].length)?`<div class="ov-chips">🌱 ${o['早期族群'].map(x=>`<span class="ov-chip">${x}</span>`).join('')}</div>`:''}
  </div>
  <div class="rtoggle">
    <button class="on" data-pane="pn-rise">起漲股 ${rise.length}</button>
    <button data-pane="pn-nh">強勢創新高 ${nh.length}</button>
  </div>
  <div class="rpane on" id="pn-rise">`;
  h+= rise.length?rise.map(r=>`<div class="card">
      <div class="card-row"><div class="card-stk"><span class="card-nm">${rg(r,'名稱')}</span>
        <span class="card-cd">${rg(r,'股票')}</span>${rsig(rg(r,'買賣訊號'))}</div>
        <span class="card-px">${rg(r,'收盤')}</span></div>
      <div class="card-meta"><span>RS60 <b>${rg(r,'RS60')}</b></span><span>慣性 <b>${rg(r,'均線慣性')}</b></span><span>平台 <b>${rg(r,'平台')}</b></span></div>
      <div class="card-meta"><span>追價 <b class="c-buy">${rg(r,'追價點')}</b></span><span>停損 <b class="c-sell">${rg(r,'停損點')}</b></span></div>
    </div>`).join(''):'<div class="empty">無起漲股</div>';
  h+=`</div><div class="rpane" id="pn-nh">`;
  h+= nh.length?nh.map(r=>`<div class="card">
      <div class="card-row"><div class="card-stk"><span class="card-nm">${rg(r,'名稱')}</span>
        <span class="card-cd">${rg(r,'股票')}</span>${rsig(rg(r,'買賣訊號'))}</div>
        <span class="card-px">${rg(r,'收盤')}</span></div>
      <div class="card-meta"><span>RS60 <b>${rg(r,'RS60')}</b></span><span>慣性 <b>${rg(r,'均線慣性')}</b></span><span>波段位置 <b>${rg(r,'波段位置')}</b></span></div>
    </div>`).join(''):'<div class="empty">無資料</div>';
  h+=`</div>`;
  return h;
}

// ===== V27：持股五段式分析（波段方向/多週期/撐壓/交易計畫/明日觀察）=====
function f5tg(btn){
  const e=btn.parentElement.lastElementChild;
  const open=e.style.display==='none';
  e.style.display=open?'block':'none';
  btn.textContent=open?'▲ 收合五段分析':'▼ 五段分析';
}
function fiveBlock(s){
  const f=s['五段'];
  if(!f||typeof f!=='object') return '';
  const secs=[['一、波段方向','波段方向'],['二、多週期細看','多週期'],['三、撐壓','撐壓'],['四、交易計畫','交易計畫'],['五、明日觀察','明日觀察']];
  const NL=String.fromCharCode(10);
  let inner='';
  for(const it of secs){
    const v=f[it[1]];
    if(!v) continue;
    const body=String(v).split(NL).map(x=>'<div style="margin:2px 0">'+x+'</div>').join('');
    inner+='<div style="margin:8px 0 2px"><div style="color:#38bdf8;font-weight:700;font-size:13px;margin-bottom:3px">◤'+it[0]+'◢</div><div style="color:#cdd9e5;font-size:13px;line-height:1.65">'+body+'</div></div>';
  }
  if(!inner) return '';
  const wkv=String(rg(s,'週線環境','−'));
  let wk='';
  if(wkv!=='−'){
    const col=wkv.includes('強')?'#ff6b6b':(wkv.includes('弱')?'#34c759':'#ffd479');
    wk='<span style="margin-left:8px;color:'+col+';font-size:12px;font-weight:700">週線'+wkv+'</span>';
  }
  return '<div style="margin-top:8px;border-top:1px solid #1e3a5f;padding-top:8px">'
    +'<button onclick="f5tg(this)" style="background:#132338;color:#38bdf8;border:1px solid #1e3a5f;border-radius:8px;padding:6px 12px;font-size:12px;font-weight:700;cursor:pointer">▼ 五段分析</button>'+wk
    +'<div style="display:none">'+inner+'</div></div>';
}

function rptHold(){
  const arr=RPT['持股現況']||[];
  if(!arr.length) return '<div class="empty">無持股資料</div>';
  return arr.map(s=>`<div class="card">
    <div class="card-row"><div class="card-stk"><span class="card-nm">${rg(s,'名稱')}</span>
      <span class="card-cd">${rg(s,'代號')}</span>${rsig(rg(s,'訊號'))}</div>
      <span class="card-px">${rg(s,'現價')}</span></div>
    ${rg(s,'RS60','−')!=='−'?`<div class="card-meta">
      <span>RS20 <b>${rg(s,'RS20')}</b></span>
      <span>RS60 <b>${rg(s,'RS60')}</b></span>
      <span>RS120 <b>${rg(s,'RS120')}</b></span>
      <span>RS週 <b>${rg(s,'RS週')}</b></span>
    </div>`:''}
    <div class="card-meta">
      <span>慣性 <b>${rg(s,'均線慣性')}</b></span>
      ${rg(s,'長期趨勢','−')!=='−'?`<span>長期 <b>${rg(s,'長期趨勢')}</b></span>`:''}
      ${rg(s,'波段位置','−')!=='−'?`<span>波段位置 <b>${rg(s,'波段位置')}</b></span>`:''}
      ${rg(s,'回檔健康','−')!=='−'?`<span>回檔 <b>${rg(s,'回檔健康')}</b></span>`:''}
    </div>
    ${rg(s,'乖離','−')!=='−'?`<div class="card-meta"><span>乖離 <b>${rg(s,'乖離')}</b></span></div>`:''}
    <div class="card-meta">
      <span>支撐 <b>${rg(s,'支撐')}</b></span>
      <span>壓力 <b>${rg(s,'壓力')}</b></span>
      <span>停損 <b class="c-sell">${rg(s,'停損')}</b></span>
      <span>目標 <b class="c-buy">${rg(s,'目標')}</b></span>
    </div>
    ${rg(s,'訊號說明','−')!=='−'?`<div class="card-meta"><span>訊號 <b style="color:#cdd9e5;font-weight:500">${rg(s,'訊號說明')}</b></span></div>`:''}
    ${(rg(s,'假跌破','正常')!=='正常'&&rg(s,'假跌破','−')!=='−')?`<div class="card-meta"><span>假跌破 <b style="color:#ffd479">${rg(s,'假跌破')}</b>　${rg(s,'假跌破說明','')}</span></div>`:''}
    ${rg(s,'波段操作','−')!=='−'?`<div class="card-meta"><span>波段 <b style="color:#cdd9e5;font-weight:500">${rg(s,'波段操作')}</b></span></div>`:''}
    ${rg(s,'均線提醒','−')!=='−'?`<div class="card-meta"><span style="color:#ffd479">⚡ ${rg(s,'均線提醒')}</span></div>`:''}
    <div class="card-meta"><span>明日 <b>${rg(s,'明日預測')}</b>　${rg(s,'明日操作','')}</span></div>
    ${fiveBlock(s)}
  </div>`).join('');
}

function rptPick(){
  const arr=RPT['今日精選']||[];
  if(!arr.length) return '<div class="empty">今日無精選標的</div>';
  return arr.map(s=>`<div class="card">
    <div class="card-row"><div class="card-stk"><span class="card-nm">${rg(s,'名稱')}</span>
      <span class="card-cd">${rg(s,'代號')}</span>
      ${String(rg(s,'類型')).includes('起漲')?`<span class="tg tg-rise">${rg(s,'類型')}</span>`:`<span class="tg tg-go">${rg(s,'類型')}</span>`}
      ${rsig(rg(s,'訊號'))}</div>
      <span class="card-px">${rg(s,'現價')}</span></div>
    <div class="card-meta"><span>RS60 <b>${rg(s,'RS60')}</b></span><span>慣性 <b>${rg(s,'均線慣性')}</b></span></div>
    <div class="card-meta"><span>進場 <b style="color:#38bdf8">${rg(s,'進場條件')}</b></span></div>
    <div class="card-meta"><span>支撐 <b>${rg(s,'支撐')}</b></span><span>停損 <b class="c-sell">${rg(s,'停損')}</b></span><span>壓力 <b>${rg(s,'壓力')}</b></span></div>
    <div class="card-meta"><span>${rg(s,'理由','')}</span></div>
  </div>`).join('');
}

function rptEarly(){
  const arr=RPT['早期族群']||[];
  if(!arr.length) return '<div class="empty">今日無早期族群</div>';
  return arr.map(grp=>`<div class="card">
    <div class="card-row"><span class="card-nm">${rg(grp,'族群')}</span>
      <span class="tg tg-rise">${rg(grp,'階段')}</span></div>
    <div class="card-meta"><span>族群RS60 <b>${rg(grp,'RS60')}</b></span><span>動能加速 <b class="c-buy">+${rg(grp,'動能加速')}</b></span></div>
    ${(grp['精選個股']||[]).map(p=>`<div class="pick">
      <div class="card-row"><div class="card-stk"><span class="card-nm" style="font-size:14px">${rg(p,'名稱')}</span>
        <span class="card-cd">${rg(p,'代號')}</span></div><span class="card-px" style="font-size:15px">${rg(p,'現價')}</span></div>
      <div class="card-meta"><span>進場 <b style="color:#38bdf8">${rg(p,'進場')}</b></span>
        <span>停損 <b class="c-sell">${rg(p,'停損')}</b></span><span>風報比 <b>${rg(p,'風報比')}</b></span>
        <span>評分 <b style="color:#ffd60a">${rg(p,'評分')}</b></span></div>
    </div>`).join('')}
  </div>`).join('');
}

function rptTmr(){
  const arr=RPT['明日操作']||[];
  if(!arr.length) return '<div class="empty">無明日操作</div>';
  return arr.map(s=>{
    const act=String(rg(s,'動作'));
    const cls=act.includes('出場')?'tg-sell':act.includes('續抱')?'tg-buy':act.includes('⭐')?'tg-rise':'tg-hold';
    return `<div class="card">
      <div class="card-row"><div class="card-stk"><span class="card-nm">${rg(s,'名稱')}</span>
        <span class="card-cd">${rg(s,'代號')}</span><span class="tg ${cls}">${act}</span></div></div>
      <div class="card-meta"><span>停損 <b class="c-sell">${rg(s,'停損')}</b></span><span>明日 <b>${rg(s,'明日')}</b></span></div>
    </div>`;
  }).join('');
}


// ════════ v7.8：今日漲幅／跌幅前50 ＋ 精選 3+5（多空都列）════════
let xtab=null;  // null＝自選群組；'up'／'down'／'picks'＝v7.8 新分頁
const XTABS=[['buytable','✅ 全市場買訊總表'],['rs','🎯 RS主流多空雷達'],['ignition','🔥 族群同步點火'],['rebound','🔄 跌深反彈候選'],['bottomvol','🔋 底量超頂量'],['futlight','🚦 布林期貨多空燈'],['shan','📐 22T 布林'],['up','📈 漲幅前50'],['down','📉 跌幅前50'],['picks','🎯 精選3+5'],['dbl','🦶 雙腳候選清單'],['si','🧩 軟體-系統整合'],['nc','📡 電子中游-網通']];  // v7.26：新增全市場買訊總表為首要分頁
function xsw(t){ xtab=t; renderTabs(); renderX(); window.scrollTo(0,0); }
function renderX(){ if(xtab==='buytable') renderBuyTable(); else if(xtab==='rs') renderRsRadar(); else if(xtab==='ignition') renderIgnitionRadar(); else if(xtab==='rebound') renderReboundRadar(); else if(xtab==='bottomvol') renderBottomVolume(); else if(xtab==='futlight') renderFuturesLight(); else if(xtab==='picks') renderPicks(); else if(xtab==='dbl') renderDbl(); else if(xtab==='shan') renderShan(); else if(THLIST[xtab]) renderThemeList(xtab); else renderMovers(xtab); }  // v7.26

// ── 漲跌幅前50 ──
const MOV={up:null,down:null}, MOVLOAD={up:false,down:false}, MOVCARD={};
let MOVMINVOL=0, MOVCARDLOAD=false, INDMAP=null, INDLOAD=false;
async function loadIndustry(){
  if(INDMAP||INDLOAD) return;
  INDLOAD=true;
  for(let t=0;t<4;t++){
    try{
      const r=await fetch('/api/industry',{signal:AbortSignal.timeout(30000)});
      const j=await r.json();
      if(j&&j.map&&Object.keys(j.map).length) INDMAP=j.map;
      if(j&&!j.pending) break;            // 抓完（或官方來源都失敗）就停
    }catch(e){}
    await new Promise(rs=>setTimeout(rs,8000));
  }
  INDLOAD=false;
  if(xtab==='up'||xtab==='down') renderMovers(xtab);
}
function inGroups(id){ return groups.filter(g=>(g.stocks||[]).some(s=>s.id===id)).map(g=>g.name); }
async function loadMovers(dir,refresh){
  MOVLOAD[dir]=true; if(xtab===dir) renderMovers(dir);
  try{
    await wakeServer();
    const r=await fetch('/api/movers?dir='+dir+'&n=50&minvol='+MOVMINVOL+(refresh?'&refresh=1':''),{signal:AbortSignal.timeout(45000)});
    MOV[dir]=await r.json();
  }catch(e){ MOV[dir]={ok:false,error:'載入逾時或失敗，請按「↻ 重新整理」再試'}; }
  MOVLOAD[dir]=false;
  if(xtab===dir) renderMovers(dir);
  loadIndustry();
}
function setMinVol(v){ MOVMINVOL=Number(v)||0; MOV.up=null; MOV.down=null; if(xtab==='up'||xtab==='down') renderMovers(xtab); }
function mvRefresh(dir){ MOV[dir]=null; loadMovers(dir,true); }
function renderMovers(dir){
  const m=document.getElementById('main');
  const d=MOV[dir];
  if(!d && !MOVLOAD[dir]){ loadMovers(dir,false); return; }
  const title=dir==='up'?'今日漲幅前50':'今日跌幅前50';
  let h='<div class="grp-bar"><div class="x-title">'+title+'</div><button class="scan-btn" onclick="mvRefresh('+"'"+dir+"'"+')">↻ 重新整理</button></div>';
  h+='<div class="x-opt">成交量門檻 <select onchange="setMinVol(this.value)">'
    +[0,100,500,1000].map(v=>'<option value="'+v+'"'+(v===MOVMINVOL?' selected':'')+'>'+(v===0?'不限':'≥ '+v+' 張')+'</option>').join('')
    +'</select>　（量太小的冷門股容易暴漲暴跌，可設門檻過濾）</div>';
  if(MOVLOAD[dir]||!d){ m.innerHTML=h+'<div class="loading">抓取證交所＋櫃買中心全市場收盤行情中…（約 5～15 秒）</div>'; return; }
  if(!d.ok){ m.innerHTML=h+'<div class="empty">'+(d.error||'載入失敗')+'</div>'; return; }
  h+='<div class="upd-time">資料日：上市 '+(d.date_twse||'—')+'／上櫃 '+(d.date_tpex||'—')
    +(d.note?'<br><span style="color:#ff9f0a">⚠ '+d.note+'</span>':'')
    +'<br>全市場普通股 '+d.universe+' 檔（已排除 ETF／權證／ETN），漲跌停標記依 ±9.5% 估計</div>';
  h+='<div class="mv-tbl"><div class="mv-row mv-hdr"><span>#</span><span>代號</span><span>名稱</span><span>收盤</span><span>漲跌幅</span><span>量(張)</span><span>族群</span></div>';
  h+=d.rows.map(r=>{
    const col=r.pct>=0?'#ff453a':'#30d158';
    const ind=(INDMAP&&INDMAP[r.id])||r.industry||'';
    const gs=inGroups(r.id);
    return '<div class="mv-row" onclick="mvGoto('+"'"+r.id+"'"+')">'
      +'<span class="mv-rk">'+r.rank+'</span><span class="dm-id">'+r.id+'</span>'
      +'<span class="mv-nm">'+r.name+'<small>'+r.market+'</small></span>'
      +'<span style="color:'+col+'">'+r.close+'</span>'
      +'<span style="color:'+col+';font-weight:800">'+(r.pct>=0?'+':'')+Number(r.pct).toFixed(2)+'%'+(r.limit?'<small> '+r.limit+'</small>':'')+'</span>'
      +'<span>'+Number(r.vol).toLocaleString()+'</span>'
      +'<span class="mv-gp">'+ind+(gs.length?'<br><b>★ '+gs.join('、')+'</b>':'')+'</span></div>';
  }).join('');
  h+='</div><div class="x-note">★＝已在你的自選群組裡。點一列可跳到下方訊號卡（需先載入）。</div>';
  const ids=d.rows.map(r=>r.id), have=ids.filter(id=>MOVCARD[id]).length;
  h+='<div class="x-sec">訊號卡（天天STOCK 原本的日／週訊號、均線、布林、評分、五段式）</div>';
  h+='<div class="imp-bar"><button class="imp-btn" id="mvCardBtn" onclick="loadMoverCards('+"'"+dir+"'"+')">'
    +(MOVCARDLOAD?'載入中…':(have<ids.length?'⚡ 載入 '+ids.length+' 檔訊號卡（每 5 檔一批，約 1～3 分鐘）':'✓ 已載入 '+have+' 檔，按此重抓'))+'</button></div>';
  h+=ids.filter(id=>MOVCARD[id]).map((id,i)=>'<div id="mvc-'+id+'">'+rc(Object.assign({id:id},MOVCARD[id]),-1,i,true)+'</div>').join('');
  m.innerHTML=h;
}
async function loadMoverCards(dir){
  const d=MOV[dir];
  if(MOVCARDLOAD||!d||!d.ok) return;
  MOVCARDLOAD=true;
  await wakeServer();
  const ids=d.rows.map(r=>r.id), C=5, total=Math.ceil(ids.length/C);
  for(let c=0;c<total;c++){
    const part=ids.slice(c*C,(c+1)*C);
    const btn=document.getElementById('mvCardBtn'); if(btn) btn.textContent='載入中 '+(c+1)+'/'+total+'…';
    for(let t=0;t<2;t++){
      try{
        const res=await fetch('/api/batch?ids='+encodeURIComponent(part.join(',')),{signal:AbortSignal.timeout(45000)});
        if(!res.ok) throw new Error('HTTP '+res.status);
        Object.assign(MOVCARD,await res.json()); break;
      }catch(e){ await new Promise(rs=>setTimeout(rs,3000)); }
    }
    if(xtab===dir && c%2===1) renderMovers(dir);
  }
  MOVCARDLOAD=false;
  if(xtab===dir) renderMovers(dir);
}
function mvGoto(id){ const el=document.getElementById('mvc-'+id); if(el) el.scrollIntoView({block:'start',behavior:'smooth'}); }

// ════════ v7.22：兩大主流內建分頁（軟體-系統整合／電子中游-網通）｜唯讀 GET /api/batch 載入原本訊號卡，不寫入雲端自選群組 ════════
const THLIST={
  si:{title:'軟體-系統整合（資服）', rows:[['5212','凌網','上櫃'],['6898','程曦資訊','上櫃'],['7823','奧義賽博-KY創','上市'],['6697','東捷資訊','上櫃'],['7547','碩網','上櫃'],['6902','GOGOLOOK','上市']]},
  nc:{title:'電子中游-網通', rows:[['5388','中磊','上市'],['5353','台林','上櫃'],['3596','智易','上市'],['3704','合勤控','上市'],['6263','普萊德','上櫃'],['3558','神準','上櫃']]}
};
const THCARD={}, THLOAD={};
function renderThemeList(k){
  const m=document.getElementById('main'), T=THLIST[k];
  if(!T) return;
  const ids=T.rows.map(r=>r[0]), have=ids.filter(id=>THCARD[id]&&THCARD[id].daily).length;
  let h='<div class="grp-bar"><div class="x-title">'+T.title+'（'+ids.length+' 檔）</div><button class="scan-btn" id="thScanBtn" onclick="scanThemeList('+"'"+k+"'"+')">'
    +(THLOAD[k]?'掃描中…':(have<ids.length?'⚡ 掃描':'↻ 重新掃描'))+'</button></div>';
  h+='<div class="mv-tbl"><div class="mv-row mv-hdr"><span>#</span><span>代號</span><span>名稱</span><span>收盤</span><span>漲跌幅</span><span>日線</span><span>所屬群組</span></div>';
  h+=T.rows.map((r,i)=>{
    const c=THCARD[r[0]], ok=c&&c.daily, pct=ok&&c.chg_pct!=null?Number(c.chg_pct):null;
    const col=pct==null?'#7aa8d0':(pct>=0?'#ff453a':'#30d158');
    const gs=inGroups(r[0]);
    return '<div class="mv-row" onclick="thGoto('+"'"+r[0]+"'"+')">'
      +'<span class="mv-rk">'+(i+1)+'</span><span class="dm-id">'+r[0]+'</span>'
      +'<span class="mv-nm">'+((ok&&c.name)||r[1])+'<small>'+r[2]+'</small></span>'
      +'<span>'+(ok&&c.price!=null?c.price:'—')+'</span>'
      +'<span style="color:'+col+';font-weight:800">'+(pct==null?'—':((pct>=0?'+':'')+pct.toFixed(2)+'%'))+'</span>'
      +'<span class="'+(ok?sigColor(c.daily.action):'')+'">'+(ok?c.daily.action:'—')+'</span>'
      +'<span class="mv-gp">'+(gs.length?'<b>★ '+gs.join('、')+'</b>':'')+'</span></div>';
  }).join('');
  h+='</div><div class="x-note">內建主流清單（不佔用自選群組、不會寫入雲端）。★＝已在你的自選群組裡。按「⚡ 掃描」載入下方訊號卡。</div>';
  if(have){
    h+='<div class="x-sec">訊號卡（天天STOCK 原本的日／週訊號、均線、布林、評分、五段式）</div>';
    h+=ids.filter(id=>THCARD[id]&&THCARD[id].daily).map((id,i)=>'<div id="thc-'+id+'">'+rc(Object.assign({id:id},THCARD[id]),-1,i,true)+'</div>').join('');
  } else if(!THLOAD[k]) {
    h+='<div class="empty">尚未掃描<br>按右上「⚡ 掃描」載入 '+ids.length+' 檔訊號</div>';
  }
  m.innerHTML=h;
}
async function scanThemeList(k){
  if(THLOAD[k]) return;
  THLOAD[k]=true; renderThemeList(k);
  await wakeServer();
  const ids=THLIST[k].rows.map(r=>r[0]);
  for(let t=0;t<2;t++){
    try{
      const res=await fetch('/api/batch?ids='+encodeURIComponent(ids.join(',')),{signal:AbortSignal.timeout(60000)});
      if(!res.ok) throw new Error('HTTP '+res.status);
      Object.assign(THCARD,await res.json()); break;
    }catch(e){ await new Promise(rs=>setTimeout(rs,3000)); }
  }
  THLOAD[k]=false;
  if(xtab===k) renderThemeList(k);
}
function thGoto(id){ const el=document.getElementById('thc-'+id); if(el) el.scrollIntoView({block:'start',behavior:'smooth'}); }


// ── 精選 3+5：規則（2026-12-15 使用者定案；數字皆系統自算）──
const PK={SHORT_TGT:0.10,SWING_TGT:0.20,MIN_RR:2,MAX_STOP:0.12,MIN_STOP_S:0.03,MIN_STOP_W:0.03,
  RISK:0.02,CAP_S:1.0,CAP_W:0.5,MAX_POS:5,MAX_RISK:0.10,ENTRY_MAX:0.08,WATCH_MAX:0.25,MIN_GROUP:3,
  BRK_B20:10,BRK_DAYS:2,EXT_B20:15,EXT_DAYS:3,FIVE_MAX:40};
// 這些分頁是「混合清單」不是族群 → 裡面的股票改用官方產業別分組
const PK_MIXED=['媽媽的股票','Attica的股票','我的股票','股票期貨股','長線追蹤股'];
// v7.33：官方產業別與既有自選族群保守合併對照（僅在目標自選族群存在時生效）
const PK_GRP_MERGE={'資訊服務業':'資訊服務股','生技醫療業':'生技股'};
function pkMergeGroupName(rawGrp, customNames){
  const mapped=PK_GRP_MERGE[rawGrp];
  return (mapped && customNames && customNames.has(mapped)) ? mapped : rawGrp;
}
// v7.33：全站前端統一大盤燈號與建議總倉位規則（與後端 /api/all-buy-signals 四級分級一致）
function unifiedMktLight(M){
  const m=M||{}, sig=m['收盤價訊號']||{};
  const dA=sig['日線']||'', wd=m['波段方向']||'';
  if(dA==='買進'||dA==='持有'){
    if(wd==='偏多') return {k:'g',dot:'🟢',t:'寶塔'+dA+'・波段偏多｜建議總倉位 60%～80%',pos:'60%～80%',fac:1.0,tier:'bull',stopMsg:''};
    const wLab=wd||'非偏多';
    return {k:'y',dot:'🟡',t:'寶塔'+dA+'・波段'+wLab+'｜建議總倉位 30%～50%（偏向下緣）',pos:'30%～50%',fac:0.5,tier:'mid',
      stopMsg:'大盤寶塔'+dA+'但波段'+wLab+'：建議總倉位 30%～50%（偏向下緣），精選主流不追高'};
  }
  if(dA==='賣出') return {k:'w',dot:'🟠',t:'大盤偏弱：小倉（寶塔賣出・建議總倉位 10%～20%）',pos:'10%～20%',fac:0.2,tier:'bear',
    stopMsg:'大盤偏弱（寶塔賣出）：以防守為主，僅小倉試單（總倉位 10%～20%）'};
  if(dA==='空手') return {k:'w',dot:'🟡',t:'大盤偏弱：小倉（寶塔空手・建議總倉位 15%～30%）',pos:'15%～30%',fac:0.3,tier:'weak',
    stopMsg:'大盤偏弱（寶塔空手）：控制小倉（總倉位 15%～30%），等站穩再放大'};
  return {k:'w',dot:'⬜',t:'大盤訊號載入中・建議小倉 15%～20%',pos:'15%～20%',fac:0.2,tier:'unknown',
    stopMsg:'大盤訊號載入中：先以小倉 15%～20% 觀察'};
}
let PKRES=null, PKBUSY=false, PKMSG='';
const PKFIVE={};
function pkPct(a,b){ return b?(a-b)/b*100:0; }
function pkF(v){ return v==null||isNaN(v)?'—':Number(v).toFixed(2); }
async function ensureMkt(){
  if(typeof MKT!=='undefined' && MKT && MKT.__src!=='preview') return;
  try{  // v7.9：先用自動計算
    const r=await fetch('/api/market-calc',{signal:AbortSignal.timeout(90000)});
    const j=await r.json();
    if(j&&j.ok&&j.market&&(j.market['波段方向']||j.market['波段溫度'])){ MKT=j.market; MKT.__src='calc'; return; }
  }catch(e){}
  try{
    const r=await fetch('/api/market-load',{signal:AbortSignal.timeout(20000)});
    const j=await r.json();
    if(j&&j.market){ MKT=JSON.parse(j.market); MKT.__src='cloud'; return; }
  }catch(e){}
  try{ const s=localStorage.getItem(MKT_KEY); if(s){ MKT=JSON.parse(s); MKT.__src='paste'; } }catch(e){}
}
function pkFeat(s){
  const M=(MKT&&MKT['均線'])||{}, ix=(MKT&&MKT['收盤'])||0;
  const p=s.price, pp=s.prev_price||p, p2=s.prev2_price||pp;
  const d=s.daily||{}, w=s.weekly||{};
  return {s:s,id:s.id,name:s.name||'',price:p,prev:pp,chg:pkPct(p,pp),up2:(p>pp&&pp>p2),
    vr:s.vol_ratio||0,bbp:s.bb_pct||0,bb_up:s.bb_up,d:d.action||'空手',dd:d.days||0,w:w.action||'空手',
    ma10:s.ma10,ma20:s.ma20,ma60:s.ma60d,m10up:s.ma10_dir==='up',m20up:s.ma20_dir==='up',m60up:s.ma60d_dir==='up',rs60:(typeof s.rs60==='number'?s.rs60:null),
    b10:pkPct(p,s.ma10),b20:pkPct(p,s.ma20),
    rs20:pkPct(p,s.ma20)-pkPct(ix,M.MA20||ix),nh:!!s.new_high_10,nl:!!s.new_low_10,
    pos:'',wave_hi:null,wave_lo:null,wkenv:'',f_stop:null,f_basis:'',sup:[],res:[]};
}
function pkParseLv(txt){
  const out=[], re=/([0-9.]+)（([^）]*)）/g; let m;
  while((m=re.exec(txt||''))) out.push([parseFloat(m[1]),m[2]]);
  return out;
}
function pkApplyFive(x,f){
  if(!f||!f.ok) return x;
  const fv=f.five||{}, wd=fv['波段方向']||'', cy=fv['撐壓']||'';
  const NL=String.fromCharCode(10);
  let m=wd.match(/位於(波段[高中低]檔)/); x.pos=m?m[1]:'';
  m=wd.match(/波段高([0-9.]+)/); x.wave_hi=m?parseFloat(m[1]):null;
  m=wd.match(/近低([0-9.]+)/); x.wave_lo=m?parseFloat(m[1]):null;
  x.wkenv=(fv['交易計畫']||'').split(NL)[0].replace('週線環境：','').trim();
  x.f_stop=(typeof f.stop==='number')?f.stop:null; x.f_basis=f.stop_basis||'五段式停損';
  const parts=cy.split('壓力');
  x.sup=cy.indexOf('支撐')>=0?pkParseLv(parts[0]):[]; x.res=parts.length>1?pkParseLv(parts.slice(1).join('壓力')):[];
  return x;
}
// 量價口訣＋例外（門檻為系統自定）
function pkRhyme(x){
  const v=x.vr>=1.5?'量增':x.vr<=0.8?'量縮':'量平';
  const lvl=(x.bbp>=80||x.pos==='波段高檔')?'高位':(x.bbp<=20||x.pos==='波段低檔')?'低位':'中位';
  const pr=x.chg>0?'價升':x.chg<0?'價跌':'價平';
  const up3=x.up2 && x.dd>=PK.EXT_DAYS && (x.d==='買進'||x.d==='持有');
  const extended=x.b20>PK.EXT_B20||up3;
  const crossUp=!!x.bb_up && x.price>x.bb_up && x.prev<=x.bb_up;
  const breakout=(x.nh||crossUp) && v==='量增' && x.chg>0 && x.b20<=PK.BRK_B20 && x.dd<=PK.BRK_DAYS && (x.d==='買進'||x.d==='持有') && !extended;
  const tags=[]; let hot=false;
  if(breakout) tags.push('突破首根放量(可追)');
  else if(v==='量增'&&lvl==='高位'){ if(extended) tags.push('高位放量要跑'); else { tags.push('放量偏熱(不追·不必跑)'); hot=true; } }
  else if(v==='量縮'&&lvl==='高位') tags.push('高位無量要拿');
  if(lvl==='低位'){ if(v==='量增') tags.push('低位放量要跟'); else if(v==='量縮') tags.push('低位無量要等'); }
  let combo={'量增價升':'量增價升進場','量縮價升':'量縮價升持有','量平價跌':'量平價跌出局','量增價跌':'量增價跌離場'}[v+pr]||'';
  if(combo==='量增價升進場'&&(extended||hot)) combo='';
  if(combo) tags.push(combo);
  const bull=tags.some(t=>['突破首根放量(可追)','低位放量要跟','量增價升進場'].includes(t));
  const bear=tags.some(t=>['高位放量要跑','量平價跌出局','量增價跌離場'].includes(t));
  return {vol:v,lvl:lvl,tags:tags,bull:bull,bear:bear,extended:extended,breakout:breakout,hot:hot};
}
function pkGroupStat(rows){
  const n=rows.length, r=fn=>rows.filter(fn).length/n*100;
  const med=a=>{ const b=a.slice().sort((p,q)=>p-q); const k=Math.floor(b.length/2); return b.length%2?b[k]:(b[k-1]+b[k])/2; };
  return {n:n,above60:r(x=>x.price>=x.ma60),m60up:r(x=>x.m60up),dbull:r(x=>x.d==='買進'||x.d==='持有'),
    wbull:r(x=>x.w==='買進'||x.w==='持有'),volup:r(x=>x.vr>=1.5&&x.chg>0),hl:r(x=>x.nh)-r(x=>x.nl),rs20:med(rows.map(x=>x.rs20))};
}
function pkScoreGroups(G){
  // v7.33：有效族群（n >= 3）獨立計算 RS20 百分位；n < 3 照常保留但標「樣本不足」且分數向中性 50 收斂，排在有效族群之後
  const allKeys=Object.keys(G);
  const validKeys=allKeys.filter(k=>G[k].n>=PK.MIN_GROUP).sort((a,b)=>G[a].rs20-G[b].rs20);
  validKeys.forEach((k,i)=>{ G[k].rs20_pr=validKeys.length>1?i/(validKeys.length-1)*100:50; });
  allKeys.forEach(k=>{
    const g=G[k];
    if(g.n<PK.MIN_GROUP) g.rs20_pr=50;
    const raw=0.20*g.above60+0.15*g.m60up+0.20*g.rs20_pr+0.15*g.dbull+0.15*g.wbull+0.10*Math.min(g.volup*2,100)+0.05*Math.max(Math.min(g.hl+50,100),0);
    if(g.n<PK.MIN_GROUP){
      g.raw_score=Math.round(raw*10)/10;
      g.score=Math.round(((raw*g.n + 50*2)/(g.n+2))*10)/10;
      g.tag='樣本不足';
    } else {
      g.raw_score=Math.round(raw*10)/10;
      g.score=g.raw_score;
      g.tag=(g.score>=60&&g.above60>=50&&g.rs20>0)?'主流':(g.score<=35&&g.above60<=30)?'弱勢':'中性';
    }
  });
  return allKeys.map(k=>[k,G[k]]).sort((a,b)=>{
    const va=a[1].n>=PK.MIN_GROUP?1:0, vb=b[1].n>=PK.MIN_GROUP?1:0;
    if(va!==vb) return vb-va;
    return b[1].score-a[1].score;
  });
}
function pkRegime(){
  const M=MKT||{}, wave=M['波段方向']||'', warns=M['警示']||[];
  const oversold=warns.some(a=>String(a).indexOf('別追空')>=0||String(a).indexOf('超跌')>=0);
  const stab=String(M['止穩']||'').indexOf('止穩訊號')>=0;
  const rebound=String(M['K線']||'').indexOf('長下影')>=0 && JSON.stringify(M['量能']||'').indexOf('爆量')>=0;
  if(wave==='偏多') return {regime:'多頭',nLS:3,nLW:5,size:1,shortSize:0.5,oversold:oversold,stab:stab,unlock:false};
  if(wave==='偏空') return {regime:'空頭',nLS:rebound?1:0,nLW:0,size:rebound?0.3:0,shortSize:1,oversold:oversold,stab:stab,unlock:rebound};
  return {regime:'盤整',nLS:2,nLW:3,size:0.5,shortSize:0.7,oversold:oversold,stab:stab,unlock:false};
}
// 結構撐壓：只用 前高前低＋均線＋爆量K棒（不用 Pivot Point）
function pkLevels(x){
  const L=[];
  const add=(p,l)=>{ if(!p||isNaN(p)) return; const q=L.find(q=>Math.abs(q[0]-p)/p<0.003); if(q){ if(q[1].indexOf(l)<0) q[1]+='＋'+l; return; } L.push([Number(p),l]); };  // 同價位合併標籤
  x.sup.concat(x.res).forEach(v=>add(v[0],v[1]));
  add(x.ma10,'10日線'); add(x.ma20,'月線MA20'); add(x.ma60,'季線MA60');
  add(x.wave_hi,'波段前高'); add(x.wave_lo,'波段前低');
  if(x.f_stop!=null && x.f_basis.indexOf('備援')<0 && x.f_basis.indexOf('%')<0) add(x.f_stop,'五段式停損·'+x.f_basis);
  return L;
}
function pkMinor(lv,style){ return lv[1].split('＋').every(p=>p.indexOf('5日線')===0 || (style==='波段' && p.indexOf('10日線')===0)); }  // 全是次要均線才算次要
function pkTry(side,style,x,e){
  const L=pkLevels(x).filter(lv=>!pkMinor(lv,style));
  const mind=style==='短線'?PK.MIN_STOP_S:PK.MIN_STOP_W, maxd=PK.MAX_STOP;
  let stop,tgt,blocker,reward,risk,red=null;
  if(side==='多'){
    const c=L.filter(lv=>lv[0]<e && (e-lv[0])/e>=mind && (e-lv[0])/e<=maxd && !(style==='波段' && x.ma20<e && lv[0]>x.ma20*0.999)).sort((a,b)=>b[0]-a[0]);
    const pref=style==='波段'?c.filter(lv=>Math.abs(lv[0]-x.ma60)/x.ma60<0.003):[];
    stop=(pref.length?pref:c)[0];
    let stopNote='';
    if(!stop){
      const s10=(x.ma10 && x.ma10<e)?x.ma10:0, s7=e*0.93;
      const sv=Math.max(s10, s7);
      stop=[sv, (s10>=s7?'10MA（備援）':'−7%硬停損（備援）')];
      stopNote='停損改採10MA/−7%較近';
    }
    tgt=style==='短線'?e*(1+PK.SHORT_TGT):Math.max(e*(1+PK.SWING_TGT),x.wave_hi||0);
    blocker=L.filter(lv=>lv[0]>e*1.01&&lv[0]<tgt).sort((a,b)=>a[0]-b[0])[0];
    reward=(blocker?blocker[0]:tgt)-e; risk=e-stop[0];
    if(style==='波段'&&x.ma20<e) red=x.ma20;
    const rr=risk>0?reward/risk:0, dist=risk/e;
    const cap=dist?Math.min(PK.RISK/dist, style==='短線'?PK.CAP_S:PK.CAP_W):0;
    const rrNote=rr>=PK.MIN_RR?'':(blocker?'目標前有'+blocker[1]+' '+pkF(blocker[0])+'擋著，風報比 '+rr.toFixed(1)+'<2（僅標示）':'風報比 '+rr.toFixed(1)+'<2（僅標示）');
    return {ok:true,rr_pass:rr>=PK.MIN_RR,entry:e,target:tgt,stop:stop[0],basis:stop[1],rr:rr,blocker:blocker||null,dist:dist,cap:cap,red:red,
      reason:[stopNote,rrNote].filter(Boolean).join('；')};
  } else {
    const c=L.filter(lv=>lv[0]>e && (lv[0]-e)/e>=mind && (lv[0]-e)/e<=maxd && !(style==='波段' && x.ma20>e && lv[0]<x.ma20*1.001)).sort((a,b)=>a[0]-b[0]);
    const pref=style==='波段'?c.filter(lv=>Math.abs(lv[0]-x.ma60)/x.ma60<0.003):[];
    stop=(pref.length?pref:c)[0];
    let stopNote='';
    if(!stop){ stop=[e*1.07,'+7%硬停損（備援）']; stopNote='停損改採+7%硬停損'; }
    tgt=style==='短線'?e*(1-PK.SHORT_TGT):Math.min(e*(1-PK.SWING_TGT),x.wave_lo||1e12);
    blocker=L.filter(lv=>lv[0]<e*0.99&&lv[0]>tgt).sort((a,b)=>b[0]-a[0])[0];
    reward=e-(blocker?blocker[0]:tgt); risk=stop[0]-e;
    if(style==='波段'&&x.ma20>e) red=x.ma20;
    const rr=risk>0?reward/risk:0, dist=risk/e;
    const cap=dist?Math.min(PK.RISK/dist, style==='短線'?PK.CAP_S:PK.CAP_W):0;
    const rrNote=rr>=PK.MIN_RR?'':(blocker?'目標前有'+blocker[1]+' '+pkF(blocker[0])+'擋著，風報比 '+rr.toFixed(1)+'<2（僅標示）':'風報比 '+rr.toFixed(1)+'<2（僅標示）');
    return {ok:true,rr_pass:rr>=PK.MIN_RR,entry:e,target:tgt,stop:stop[0],basis:stop[1],rr:rr,blocker:blocker||null,dist:dist,cap:cap,red:red,
      reason:[stopNote,rrNote].filter(Boolean).join('；')};
  }
}
function pkEntries(side,style,x,eNow,allowNow){
  const L=pkLevels(x).filter(lv=>!pkMinor(lv,style));
  const alt=side==='多'
    ? L.filter(lv=>(eNow-lv[0])/eNow>=0.02).sort((a,b)=>b[0]-a[0]).slice(0,3)
    : L.filter(lv=>(lv[0]-eNow)/eNow>=0.02).sort((a,b)=>a[0]-b[0]).slice(0,3);
  const lab=lv=>lv[1].split('，')[0];
  return (allowNow?[[eNow,'現價可進']]:[]).concat(alt.map(lv=>[lv[0],side==='多'?'等回踩'+lab(lv)+' '+pkF(lv[0])+'再接':'等反彈'+lab(lv)+' '+pkF(lv[0])+'再空']));
}
function pkPlan(side,style,x,ents){
  let last={ok:false,reason:'無可用進場價'};
  for(const [e,st] of ents){ const p=pkTry(side,style,x,e); if(p.ok){ p.status=st; return p; } last=p; }
  return last;
}
// 預篩（只用批次資料），找出要抓五段式的候選
function pkPre(xs,gscore,main,weakGrps){
  // v7.26：全面減法——只留「寶塔買進/持有＋站上10MA」，主流/週線/月季線/口訣/乖離/%B 全部改為標籤
  // v7.33：只有正式「弱勢」族群（n>=3）才列入空方放空池，樣本不足不觸發放空
  const C={ls:[],lw:[],ss:[],sw:[],watch:[]};
  const weakSet=new Set(weakGrps||[]);
  xs.forEach(x=>{
    const rh=pkRhyme(x), inMain=main.includes(x.grp), weak=weakSet.has(x.grp);
    const coreLong=(x.d==='買進'||x.d==='持有') && (!x.ma10 || x.price>=x.ma10);
    x.v726_tags=[];
    if(inMain) x.v726_tags.push('主流'); else x.v726_tags.push('單兵');
    if(x.stale_date) x.v726_tags.push('資料較舊('+x.stale_date+')');
    if(x.b20>15) x.v726_tags.push('過熱，等拉回10MA');
    if(x.bbp>=95) x.v726_tags.push('%B≥95');
    if(x.w==='賣出') x.v726_tags.push('週線賣出');
    if(x.ma20 && x.price<x.ma20) x.v726_tags.push('月線下');
    if(coreLong){
      if(x.d==='買進' || rh.breakout) C.ls.push(x);
      else C.lw.push(x);
    }
    if(weak&&!rh.bull&&!isReboundProtected(x.id)){
      const sc=(100-gscore[x.grp])-1.5*x.rs20+(rh.bear?10:0);
      if(x.price<x.ma20&&!x.m20up&&x.price<x.ma60&&(x.d==='賣出'||x.d==='空手')) C.ss.push([sc,x]);
      if(x.w==='賣出'&&!x.m60up&&x.price<x.ma60&&x.ma20<x.ma60) C.sw.push([sc,x]);
    }
  });
  C.ss=C.ss.sort((a,b)=>b[0]-a[0]).map(v=>v[1]);
  C.sw=C.sw.sort((a,b)=>b[0]-a[0]).map(v=>v[1]);
  return C;
}
async function pkFetchFive(ids){
  const need=ids.filter(id=>!PKFIVE[id]).slice(0,PK.FIVE_MAX);
  let done=0;
  const one=async id=>{
    const x=PKX[id];
    for(let t=0;t<2;t++){
      try{
        const r=await fetch('/api/five?id='+encodeURIComponent(id)+'&name='+encodeURIComponent((x&&x.name)||''),{signal:AbortSignal.timeout(30000)});
        const j=await r.json(); if(j&&j.ok){ PKFIVE[id]=j; break; }
      }catch(e){ await new Promise(rs=>setTimeout(rs,3000)); }  // v7.29：重試間隔至少 3 秒
    }
    done++; PKMSG='抓候選股五段式（撐壓、前高前低）'+done+'/'+need.length+'…'; if(xtab==='picks') renderPicks();
  };
  const q=need.slice();
  const workers=[0,1,2].map(async()=>{ while(q.length){ await one(q.shift()); } });
  await Promise.all(workers);
}
let PKX={};
// 名額：同時最多 5 筆、總風險 ≤10%（現價可進優先，其次依排名）；部位＝上限×大盤係數
function pkSlots(picks,reg){
  // v7.33：統一由 unifiedMktLight 決定大盤係數與倉位標示，消除與今日決策第 1 關的矛盾
  const L=unifiedMktLight(MKT);
  let slots=0, riskSum=0;
  picks.forEach(r=>{
    const fac=r.side==='空'?(reg.shortSize||0.3):L.fac;
    r.pos=r.cap*fac; r.risk=r.pos*r.dist; r.blocked=false; r.weakMkt=(r.side==='多' && L.tier!=='bull');
  });
  picks.slice().sort((a,b)=>((b.x&&b.x.d==='買進'?1:0)-(a.x&&a.x.d==='買進'?1:0))||(b.rank-a.rank)).forEach(r=>{
    slots++; riskSum+=r.risk;
    const pStr=(r.pos*100).toFixed(0)+'%';
    if(r.side==='空'){
      r.slot='空方參考（單筆 '+pStr+'）';
    } else if(L.tier==='bull'){
      r.slot='單筆 '+pStr+'（總倉 '+L.pos+'）';
    } else if(L.tier==='mid'){
      r.slot='波段偏空・中倉偏下緣（單筆 '+pStr+'｜總倉 '+L.pos+'）';
    } else {
      r.slot='大盤偏弱・小倉（單筆 '+pStr+'｜總倉 '+L.pos+'）';
    }
  });
  return {slots:slots,riskSum:riskSum};
}
async function runPicks(){
  if(PKBUSY) return;
  syncLatest();
  const seen={}, all=[];
  groups.forEach(g=>(g.stocks||[]).forEach(s=>{ if(s&&s.id&&s.daily&&s.price&&!seen[s.id]){ seen[s.id]=1; all.push(s); } }));
  if(!all.length){ PKMSG='尚無掃描資料——請先到自選群組掃描（或載雲端）一次'; renderPicks(); return; }
  PKBUSY=true; PKMSG='讀取大盤資料…'; renderPicks();
  await ensureMkt();
  if(!INDMAP){ PKMSG='讀取產業別…'; renderPicks(); await loadIndustry(); }
  const T=all.reduce((a,s)=>String(s.data_date||'')>a?String(s.data_date||''):a,'');
  const customGrpNames=new Set(groups.filter(g=>!PK_MIXED.includes(g.name) && g.name.indexOf('自選群組')!==0).map(g=>g.name));
  const xs=[]; PKX={};
  all.forEach(s=>{
    if(/^00/.test(s.id)) return;
    const x=pkFeat(s);
    // v7.26：資料日不是最新不刪除，改標「資料較舊（日期）」
    x.stale_date=(T && String(s.data_date||'')!==T)?String(s.data_date||'未知'):'';
    const sec=groups.filter(g=>!PK_MIXED.includes(g.name) && g.name.indexOf('自選群組')!==0 && (g.stocks||[]).some(t=>t.id===s.id)).map(g=>g.name);
    const rawGrp=sec.length?sec[0]:((INDMAP&&INDMAP[s.id])||'未分類');
    x.grp=pkMergeGroupName(rawGrp, customGrpNames);
    xs.push(x); PKX[x.id]=x;
  });
  const by={}; xs.forEach(x=>{ (by[x.grp]=by[x.grp]||[]).push(x); });
  // v7.33：全部族群照常列出不刪股，但主流／弱勢判定須 n ≥ 3，n < 3 標「樣本不足」
  const G={}; Object.keys(by).forEach(k=>{ if(by[k].length>=1 && k!=='未分類') G[k]=pkGroupStat(by[k]); });
  const ranked=pkScoreGroups(G), gscore={}; ranked.forEach(([k,g])=>gscore[k]=g.score);
  const reg=pkRegime();
  const main=ranked.filter(v=>v[1].tag==='主流').map(v=>v[0]);
  const weakGrps=ranked.filter(v=>v[1].tag==='弱勢').map(v=>v[0]);
  const C=pkPre(xs,gscore,main,weakGrps);
  const ids=[...new Set([].concat(C.ls,C.lw,C.ss,C.sw,C.watch).map(x=>x.id))];
  PKMSG='抓候選股五段式 0/'+ids.length+'…'; renderPicks();
  await pkFetchFive(ids);
  const picks=[], watch=[];
  const mk=(x,side,style,ents,extra)=>{
    const p=pkPlan(side,style,x,ents); if(!p.ok) return null;
    return Object.assign({x:x,side:side,style:style,away:Math.abs(p.entry-x.price)/x.price},p,extra||{});
  };
  const used=new Set();
  // v7.26：取消 3+5 檔數上限與進場價 >8% 刪除（改標示），且不再用口訣／過熱刪除
  const take=(arr,n,lab)=>{ arr.sort((a,b)=>((b.x&&b.x.d==='買進'?1:0)-(a.x&&a.x.d==='買進'?1:0))||(b.rank-a.rank));
    arr.forEach(r=>{ if(used.has(r.x.id)) return;
      if(r.away>PK.ENTRY_MAX) r.why2='進場價離現價 '+(r.away*100).toFixed(1)+'%（>8%，僅標示）';
      picks.push(r); used.add(r.x.id); }); };
  // 多方短線（新翻買進）
  const ls=[]; C.ls.forEach(x=>{ pkApplyFive(x,PKFIVE[x.id]); x.rh=pkRhyme(x);
    const r=mk(x,'多','短線',pkEntries('多','短線',x,x.price,true)); if(r){ r.rank=(gscore[x.grp]||50)+2*x.rs20+10*Math.min(x.vr,3)-(r.status==='現價可進'?0:15); ls.push(r);} });
  take(ls,999);
  const lw=[]; C.lw.forEach(x=>{ pkApplyFive(x,PKFIVE[x.id]); x.rh=pkRhyme(x);
    const r=mk(x,'多','波段',pkEntries('多','波段',x,x.price,true)); if(r){ r.rank=(gscore[x.grp]||50)+2*x.rs20+(x.wkenv==='續強'?10:0)-(r.status==='現價可進'?0:15); lw.push(r);} });
  take(lw,999);
  // 空方：大盤有超跌警示 → 不追空，只給等反彈進場價
  const shortEnt=(x,style)=>{
    const low=x.rh.lvl==='低位', e=x.price;
    const nearRes=pkLevels(x).filter(lv=>!pkMinor(lv,style)).some(lv=>lv[0]>e&&(lv[0]-e)/e<=0.02);
    const nowOk=style==='短線'?(((!reg.oversold)&&(!low)&&x.rh.bear)||nearRes):((e>=x.ma20*0.97)||(!reg.oversold&&!low&&x.d==='賣出'));
    let ents=pkEntries('空',style,x,e,nowOk);
    if(style==='波段'&&!nowOk&&x.ma20>e*1.02) ents=[[x.ma20*0.99,'等反彈到月線MA20 '+pkF(x.ma20)+'下緣再空']].concat(ents);
    return ents;
  };
  const ss=[]; C.ss.forEach(x=>{ pkApplyFive(x,PKFIVE[x.id]); x.rh=pkRhyme(x); if(x.rh.bull) return;
    const r=mk(x,'空','短線',shortEnt(x,'短線')); if(r){ r.rank=(100-gscore[x.grp])-1.5*x.rs20+(x.rh.bear?10:0)+(x.wkenv==='續弱'?8:0)-100*Math.max((r.entry-x.price)/x.price,0); ss.push(r);} });
  take(ss,3);
  const sw=[]; C.sw.forEach(x=>{ pkApplyFive(x,PKFIVE[x.id]); x.rh=pkRhyme(x); if(x.rh.bull) return;
    const r=mk(x,'空','波段',shortEnt(x,'波段')); if(r){ r.rank=(100-gscore[x.grp])-1.5*x.rs20+(x.rh.bear?10:0)+(x.wkenv==='續弱'?8:0)-100*Math.max((r.entry-x.price)/x.price,0); sw.push(r);} });
  take(sw,5);
  // 主流太熱 → 等回檔
  C.watch.forEach(x=>{ if(used.has(x.id)) return; pkApplyFive(x,PKFIVE[x.id]); x.rh=pkRhyme(x);
    let a=pkPlan('多','短線',x,pkEntries('多','短線',x,x.price,false)), b=pkPlan('多','波段',x,pkEntries('多','波段',x,x.price,false));
    const far=p=>p.ok&&(x.price-p.entry)/x.price>PK.WATCH_MAX;
    if(far(a)) a={ok:false,reason:'回檔>25%，不列'}; if(far(b)) b={ok:false,reason:'回檔>25%，不列'};
    if(a.ok||b.ok) watch.push({x:x,hot:true,a:a,b:b,why2:'主流股太熱（乖離20 '+x.b20.toFixed(1)+'%），等回檔'}); });
  const SL=pkSlots(picks,reg), slots=SL.slots, riskSum=SL.riskSum;
  // v7.33：為每個族群建立最具代表性個股（主流／偏多列最強 1～3 多頭、弱勢列最弱 1～3、中性列 1～2 觀察）
  const pickById={}; picks.forEach(r=>{ if(!pickById[r.x.id]) pickById[r.x.id]=r; });
  const groupReps={};
  const repLongScore=x=>{
    const rs=(x.rs60!=null)?(0.5*x.rs20+0.5*x.rs60):x.rs20;
    const rh=x.rh||pkRhyme(x);
    return rs + (x.d==='買進'?18:x.d==='持有'?10:0) + (x.nh||rh.breakout?12:0)
      + (x.ma10&&x.price>=x.ma10?(x.m10up?8:4):0) + (x.ma20&&x.price>=x.ma20?(x.m20up?6:3):0)
      + Math.min(x.vr||0, 3)*3;
  };
  const repShortScore=x=>{
    const rs=(x.rs60!=null)?(0.5*x.rs20+0.5*x.rs60):x.rs20;
    return -rs + (x.d==='賣出'?14:x.d==='空手'?6:0) + (x.nl?10:0)
      + (x.ma20&&x.price<x.ma20?6:0) + (x.ma60&&x.price<x.ma60?6:0);
  };
  ranked.forEach(([k,g])=>{
    const mem=(by[k]||[]).slice();
    if(!mem.length){ groupReps[k]={kind:'',items:[]}; return; }
    const isShort=(g.tag==='弱勢');
    const isMain=(g.tag==='主流');
    const isSmall=(g.tag==='樣本不足');
    const limit=isMain?3:(isShort?3:2);
    let cand=isShort
      ? mem.filter(x=>!isReboundProtected(x.id)).sort((a,b)=>repShortScore(b)-repShortScore(a))
      : mem.sort((a,b)=>repLongScore(b)-repLongScore(a));
    if(isShort && !cand.length) cand=mem.sort((a,b)=>repShortScore(b)-repShortScore(a));
    const chosen=cand.slice(0, limit).map(x=>{
      const rh=x.rh||pkRhyme(x);
      let plan=pickById[x.id]||null;
      const side=isShort?'空':'多';
      if(!plan){
        const p=pkPlan(side,'短線',x,pkEntries(side,'短線',x,x.price,true));
        if(p&&p.ok) plan=Object.assign({side:side,style:'短線'},p);
      }
      const tags=[];
      if(rh.breakout) tags.push('突破首根放量');
      if(x.b20>15) tags.push('過熱>15%不追');
      if(isSmall) tags.push('單兵');
      else if(!isMain && !isShort) tags.push('觀察');
      if(isReboundProtected(x.id)) tags.push('🔄跌深反彈候選');
      if(x.ma20 && x.price<x.ma20 && !isShort) tags.push('月線下');
      if(x.stale_date) tags.push('資料較舊');
      return {x:x, side:side, plan:plan, tags:tags};
    });
    groupReps[k]={
      kind: isMain?'主流最強多頭':(isShort?'弱勢空方／警戒':(isSmall?'樣本不足・單兵觀察':'中性領頭觀察')),
      items: chosen
    };
  });
  PKRES={t:ts(),T:T,mdate:(MKT&&MKT['日期'])||'',mclose:(MKT&&MKT['收盤'])||'',reg:reg,ranked:ranked,main:main,
    weak:weakGrps,groupReps:groupReps,picks:picks,watch:watch,n:xs.length,nall:all.length,riskSum:riskSum,slots:slots,
    unc:xs.filter(x=>x.grp==='未分類').length};
  PKBUSY=false; PKMSG='';
  renderPicks();
}
function renderPicks(){
  const m=document.getElementById('main');
  let h='<div class="grp-bar"><div class="x-title">🎯 精選 3+5（短線 3、波段 5；多空都列）</div>'
    +'<button class="scan-btn" onclick="runPicks()"'+(PKBUSY?' disabled':'')+'>'+(PKBUSY?'計算中…':'⚡ 計算')+'</button></div>';
  h+='<div class="x-note">用你自選群組已掃描的資料＋大盤分析計算；候選股會再抓五段式（撐壓、前高前低、爆量K）。<b>所有價位、分數、風報比、部位都是系統自動計算，不是保證。</b></div>';
  if(PKMSG) h+='<div class="loading">'+PKMSG+'</div>';
  const R=PKRES;
  if(!R){ if(!PKMSG) h+='<div class="empty">按右上「⚡ 計算」開始（約 30～90 秒）</div>'; m.innerHTML=h; return; }
  const M=MKT||{}, sig=M['收盤價訊號']||{}, reg=R.reg;
  const stale=R.mdate&&R.T&&R.mdate!==R.T?'<span style="color:#ff9f0a">⚠ 日期不同：'+(R.mdate<R.T?'大盤資料較舊':'個股資料較舊')+'</span>':'兩邊同日';
  h+='<div class="pk-box">計算時間 '+R.t+'<br>大盤資料日 <b>'+(R.mdate||'—')+'</b>（收盤 '+(R.mclose||'—')+'）／個股資料日 <b>'+(R.T||'—')+'</b>（'+R.n+' 檔）　'+stale+'</div>';
  const L=unifiedMktLight(MKT);
  h+='<div class="x-sec">一、大盤濾網</div><div class="pk-box">大盤燈號 <b>'+L.dot+' '+L.t+'</b>'
    +'<br>盤勢 <b>'+reg.regime+'</b>｜波段方向 '+(M['波段方向']||'—')+'｜日線 '+(sig['日線']||'—')+'、週線 '+(sig['週線']||'—')
    +'<br>倉位控管：不刪股、不設 5 筆硬上限，改依總倉位 <b>'+L.pos+'</b>（單筆風險上限 2%、係數 '+Math.round(L.fac*100)+'%）與出場紀律控管；目前精選表共 <b>'+R.slots+'</b> 檔。'
    +'<br>做空：'+(reg.oversold?'大盤有「超跌・別追空」警示 → 不追空，只列「等反彈到壓力再空」':'可依結構壓力評估')
    +'｜系統止穩旗標：'+(reg.stab?'亮':'未亮')+'</div>';
  const repCardHtml=(it)=>{
    const x=it.x, p=it.plan, chgCol=x.chg>=0?'#ff6b6b':'#4ade80';
    const tagHtml=it.tags.map(t=>'<span class="pk-rep-tag'+(t.indexOf('過熱')>=0?' hot':t.indexOf('跌深')>=0?' reb':'')+'">'+t+'</span>').join('');
    const act=p?('<b>'+(p.status||'參考')+'</b>｜進 <b>'+pkF(p.entry)+'</b>｜目標 <b>'+pkF(p.target)+'</b>｜停損 <b>'+pkF(p.stop)+'</b>（'+(p.basis||'結構位')+'）'):'觀察（無結構進場位）';
    return '<div class="pk-rep-item'+(it.side==='空'?' short':'')+'">'
      +'<div class="pk-rep-head"><span class="pk-rep-id">'+x.id+'</span><span class="pk-rep-nm">'+x.name+'</span>'
      +'<span>收 <b>'+pkF(x.price)+'</b> <span style="color:'+chgCol+'">('+(x.chg>=0?'+':'')+x.chg.toFixed(1)+'%)</span></span>'
      +'<span>RS20 <b>'+(x.rs20>=0?'+':'')+x.rs20.toFixed(1)+'%</b></span>'
      +'<span>距MA20 <b>'+(x.b20>=0?'+':'')+x.b20.toFixed(1)+'%</b></span>'
      +'<span>寶塔 <b>'+x.d+'</b></span>'+tagHtml+'</div>'
      +'<div class="pk-rep-act">'+act+'</div></div>';
  };
  h+='<div class="x-sec">二、族群排行與代表強股（系統自算 0～100｜主流／弱勢須 ≥3 檔）</div><div class="pk-wrap"><table class="pk-t" style="min-width:620px"><tr><th>族群</th><th>檔數</th><th>分數</th><th>判定</th><th>站上季線</th><th>季線上揚</th><th>日多</th><th>週多</th><th>量增價升</th><th>RS20</th></tr>'
    +R.ranked.map(([k,g])=>{
      const tCol=g.tag==='主流'?'#ff453a':g.tag==='弱勢'?'#30d158':g.tag==='樣本不足'?'#8b9bb0':'#9fb6cc';
      const rep=(R.groupReps&&R.groupReps[k])||{kind:'',items:[]};
      const openAttr=(g.tag==='主流'||g.tag==='弱勢')?' open':'';
      let row='<tr><td><b>'+k+'</b></td><td>'+g.n+'</td><td><b>'+g.score+'</b></td><td style="color:'+tCol+';font-weight:700">'+g.tag+'</td><td>'+Math.round(g.above60)+'%</td><td>'+Math.round(g.m60up)+'%</td><td>'+Math.round(g.dbull)+'%</td><td>'+Math.round(g.wbull)+'%</td><td>'+Math.round(g.volup)+'%</td><td>'+(g.rs20>=0?'+':'')+g.rs20.toFixed(1)+'</td></tr>';
      if(rep.items&&rep.items.length){
        row+='<tr class="pk-rep-row"><td colspan="10"><details class="pk-rep-det"'+openAttr+'><summary>'+rep.kind+'（'+rep.items.length+' 檔）：'+rep.items.map(it=>it.x.id+' '+it.x.name).join('、')+'</summary><div class="pk-rep-list">'+rep.items.map(repCardHtml).join('')+'</div></details></td></tr>';
      }
      return row;
    }).join('')
    +'</table></div><div class="x-note">主流（≥3檔）：'+(R.main.join('、')||'（無）')+'；弱勢（≥3檔，放空池）：'+(R.weak.join('、')||'（無）')+'；未達 3 檔之族群標示「樣本不足」照常列出、不判主流。'+(R.unc?'另有 '+R.unc+' 檔查不到產業別，不參與評分。':'')+'</div>';
  h+='<div class="x-sec">三、精選表（依族群排行分組，共 '+R.picks.length+' 檔）</div>';
  if(!R.picks.length) h+='<div class="empty">目前沒有符合核心買訊（寶塔買進／持有＋站上 10MA）或弱勢放空條件的標的</div>';
  else {
    const rankOrder=R.ranked.filter(v=>v[1].n>=PK.MIN_GROUP).map(v=>v[0]);
    const rankMeta={}; R.ranked.forEach(([k,g])=>{ rankMeta[k]=g; });
    const grpBuckets={}; const otherPicks=[];
    R.picks.forEach(r=>{
      const gm=rankMeta[r.x.grp];
      if(gm && gm.n>=PK.MIN_GROUP){ (grpBuckets[r.x.grp]=grpBuckets[r.x.grp]||[]).push(r); }
      else otherPicks.push(r);
    });
    const renderPickRow=r=>{ const x=r.x, col=r.side==='多'?'#ff453a':'#30d158';
      const why='族群「'+x.grp+'」；RS20 '+(x.rs20>=0?'+':'')+x.rs20.toFixed(1)+'；量比 '+x.vr+'；乖離20 '+x.b20.toFixed(1)+'%；週線'+x.w+(x.wkenv?'('+x.wkenv+')':'')
        +(r.blocker?'；目標前有'+r.blocker[1]+' '+pkF(r.blocker[0]):'')
        +(r.style==='波段'?(r.side==='多'?'；收盤破月線 '+pkF(x.ma20)+' 賣一半、破季線 '+pkF(x.ma60)+' 全出':'；收盤站上月線 '+pkF(x.ma20)+' 回補一半、站上季線 '+pkF(x.ma60)+' 全補'):'')
        +(x.rh.lvl==='低位'&&r.side==='多'?'；低檔鈍化：不因賣出訊號／布林下軌單獨出場，只看結構停損收盤跌破':'')
        +(x.rh.lvl==='低位'&&r.side==='空'?'；低位不追空，等反彈':'');
      return '<tr><td class="dm-id">'+x.id+'</td><td>'+x.name+'</td><td>'+x.grp+'</td><td>'+r.style+'</td><td style="color:'+col+';font-weight:800">'+r.side+'</td><td>'+r.status+(r.status!=='現價可進'?'（現價'+((r.entry-x.price)/x.price*100>=0?'+':'')+((r.entry-x.price)/x.price*100).toFixed(1)+'%）':'')+'</td>'
        +'<td>'+pkF(r.entry)+'</td><td>'+pkF(r.target)+'</td><td>'+pkF(r.stop)+'（'+(r.dist*100).toFixed(1)+'%）</td><td>'+r.basis+'</td><td>'+r.rr.toFixed(1)+'</td><td>'+(r.blocked?'0（未放行）':(r.pos*100).toFixed(0)+'%')+'</td><td>'+r.slot+'</td><td>'+(x.rh.tags.join('、')||x.rh.vol)+'</td><td class="why">'+why+'</td></tr>';
    };
    let rowsHtml='';
    rankOrder.forEach(k=>{
      const arr=grpBuckets[k]; if(!arr||!arr.length) return;
      const gm=rankMeta[k];
      arr.sort((a,b)=>((b.x&&b.x.d==='買進'?1:0)-(a.x&&a.x.d==='買進'?1:0))||(b.rank-a.rank));
      rowsHtml+='<tr class="pk-grp-hdr"><td colspan="15">📌 '+k+'（'+gm.tag+'｜'+gm.score+' 分｜本族入選 '+arr.length+' 檔）</td></tr>'+arr.map(renderPickRow).join('');
    });
    if(otherPicks.length){
      otherPicks.sort((a,b)=>((b.x&&b.x.d==='買進'?1:0)-(a.x&&a.x.d==='買進'?1:0))||(b.rank-a.rank));
      rowsHtml+='<tr class="pk-grp-hdr"><td colspan="15">📌 單兵／其他（樣本不足或未分類｜共 '+otherPicks.length+' 檔）</td></tr>'+otherPicks.map(renderPickRow).join('');
    }
    h+='<div class="pk-wrap"><table class="pk-t"><tr><th>代號</th><th>名稱</th><th>族群</th><th>短線/波段</th><th>多/空</th><th>狀態</th><th>進場</th><th>目標</th><th>停損</th><th>停損依據</th><th>風報比</th><th>部位上限%</th><th>建議倉位</th><th>口訣</th><th>理由</th></tr>'
      +rowsHtml+'</table></div>';
  }
  h+='<div class="x-note">部位上限＝每筆最多賠總資金 2% ÷ 停損距離；短線（重倉）最多 100%、波段（半倉）取 50% 與 2%÷停損 的較小者。空方（融券／個股期貨）實際可下單量以券商保證金規定為準。停損一律以「收盤」跌破／站上為準。</div>';
  h+='<div class="x-sec">四、觀察名單</div>';
  if(!R.watch.length) h+='<div class="empty">無</div>';
  else h+='<div class="pk-wrap"><table class="pk-t" style="min-width:760px"><tr><th>代號</th><th>名稱</th><th>族群</th><th>現價</th><th>原因</th><th>口訣</th><th>參考計畫（系統自算）</th></tr>'
    +R.watch.map(r=>{ const x=r.x;
      const g=(lab,p)=>p&&p.ok?lab+'：進 '+pkF(p.entry)+'（現價'+((p.entry-x.price)/x.price*100).toFixed(0)+'%）目標 '+pkF(p.target)+' 停損 '+pkF(p.stop)+'（'+p.basis+'）RR '+p.rr.toFixed(1):(p?lab+'：—（'+(p.reason||'')+'）':'');
      const plan=r.hot?g('短線',r.a)+'<br>'+g('波段',r.b):(r.style+r.side+'：進 '+pkF(r.entry)+' 目標 '+pkF(r.target)+' 停損 '+pkF(r.stop)+'（'+r.basis+'）RR '+r.rr.toFixed(1));
      return '<tr><td class="dm-id">'+x.id+'</td><td>'+x.name+'</td><td>'+x.grp+'</td><td>'+pkF(x.price)+'</td><td>'+r.why2+'</td><td>'+((x.rh&&x.rh.tags.join('、'))||'')+'</td><td class="why">'+plan+'</td></tr>'; }).join('')+'</table></div>';
  h+='<div class="x-note">規則：撐壓只用前高前低＋均線＋爆量K棒（不用 Pivot Point）；停損＝結構位且距離≤12%；風報比≥2，不足就改「等回踩支撐再接／等反彈壓力再空」；進場價離現價>8% 改列觀察。量價口訣例外：突破首根放量（量比≥1.5、創10日新高或突破布林上軌、訊號≤2天、乖離20≤10%）可追；乖離20>15% 或連漲≥3天的爆量才算「高位放量要跑」（門檻為系統自定）。</div>';
  m.innerHTML=h;
}


// ════════ v7.15：上方可點擊 KPI 篩選卡「持有＋收跌」「空手＋收漲」════════
const HD_TIP='多頭未壞・拉回低接觀察：日線寶塔線仍在「持有」訊號且今日收跌（開高不追、拉回仍守持有紀律的低接名單）';
const FU_TIP='空手反彈觀察：日線寶塔線仍在「空手」訊號但今日收漲（留意是否轉強翻買或僅為弱勢反彈）';
let STKF=null;   // null＝全部；'hd'＝只看持有＋收跌；'fu'＝只看空手＋收漲
function _stkChg(s){
  if(!s) return null;
  if(s.prev_price && s.price!=null) return Number(s.price) - Number(s.prev_price);
  if(s.chg!=null && !isNaN(s.chg)) return Number(s.chg);
  if(s.chg_pct!=null && !isNaN(s.chg_pct)) return Number(s.chg_pct);
  return null;
}
function hdDown(s){
  const d=_stkChg(s);
  return !!(s && s.daily && (s.daily.action||'空手')==='持有' && d!=null && d < 0);
}
function flUp(s){
  const d=_stkChg(s);
  return !!(s && s.daily && (s.daily.action||'空手')==='空手' && d!=null && d > 0);
}
function setStkF(v){ STKF=(STKF===v?null:v); render(); }
function stkCounts(list){
  const seen={}; let hd=0, fu=0, all=0;
  (list||[]).forEach(s=>{ if(!s||!s.daily) return; if(s.id&&seen[s.id]) return; if(s.id) seen[s.id]=1; all++; if(hdDown(s)) hd++; if(flUp(s)) fu++; });
  return {all:all,hd:hd,fu:fu};
}
function stkFilterBar(g){
  const c=stkCounts(g.stocks||[]);
  const seen={}, allS=[]; groups.forEach(x=>(x.stocks||[]).forEach(s=>{ if(s&&s.id&&!seen[s.id]){ seen[s.id]=1; allS.push(s); } }));
  const t=stkCounts(allS);
  return '<div class="flt-kpi-bar">'
    +'<button class="flt-kpi all'+(STKF===null?' on':'')+'" onclick="setStkF(null)">'
      +'<div class="flt-kpi-top"><span class="flt-kpi-t">📋 全部標的</span><span class="flt-kpi-n">'+(g.stocks||[]).length+'</span></div>'
      +'<div class="flt-kpi-sub">顯示本群組全部股票'+(STKF?'（點此重置篩選）':'')+'</div></button>'
    +'<button class="flt-kpi hd'+(STKF==='hd'?' on':'')+'" onclick="setStkF('+"'hd'"+')" title="'+HD_TIP+'">'
      +'<div class="flt-kpi-top"><span class="flt-kpi-t">🟠 持有＋收跌</span><span class="flt-kpi-n">'+c.hd+'</span></div>'
      +'<div class="flt-kpi-sub">多頭未壞・拉回低接觀察（全自選 '+t.hd+' 檔）</div></button>'
    +'<button class="flt-kpi fu'+(STKF==='fu'?' on':'')+'" onclick="setStkF('+"'fu'"+')" title="'+FU_TIP+'">'
      +'<div class="flt-kpi-top"><span class="flt-kpi-t">🔵 空手＋收漲</span><span class="flt-kpi-n">'+c.fu+'</span></div>'
      +'<div class="flt-kpi-sub">空手反彈觀察（全自選 '+t.fu+' 檔）</div></button>'
    +'</div>'
    +'<div class="x-note">點選上方卡片可即時篩選本群組（再點一次取消）。<b>持有＋收跌</b>＝寶塔線仍在「持有」且今日收盤＜昨收；<b>空手＋收漲</b>＝寶塔線「空手」且今日收盤＞昨收。</div>';
}

// ════════ v7.16：🎯 RS 主流多空雷達（全市場動態掃描 35 產業｜6年零後見之明回測 3 條骨幹，點開才載入）════════
// v7.17：後端改背景掃描，前端輪詢進度（每次輪詢 < 50ms，永不撞 Render 30 秒逾時）
let RSR=null, RSBUSY=false, RSMSG='', RSPROG={done:0,total:0,elapsed:0,stage:''};
async function loadRsRadar(refresh){
  if(RSBUSY) return;
  RSBUSY=true; RSMSG='喚醒伺服器…'; RSPROG={done:0,total:0,elapsed:0,stage:'喚醒伺服器…'};
  if(xtab==='rs') renderRsRadar();
  try{
    await wakeServer();
    RSMSG='掃描全市場活躍股中…（背景掃描，完成後自動顯示）';
    RSPROG.stage='掃描全市場活躍股中…'; if(xtab==='rs') renderRsRadar();
    let got=null, fails=0;
    for(let i=0;i<120;i++){
      let j=null;
      try{
        const r=await fetch('/api/rs-radar'+((refresh&&i===0)?'?refresh=1':''),{signal:AbortSignal.timeout(25000)});
        j=await r.json();
        if(!j) throw new Error('empty');
      }catch(e){
        fails++;
        if(fails>=8){ got={ok:false,error:'網路連線暫時不穩，請按「↻ 重新掃描」再試'}; break; }
        RSMSG='網路暫時不穩，重新連線中…（第 '+fails+' 次）';
        if(xtab==='rs') renderRsRadar();
        await new Promise(rs=>setTimeout(rs,3000));  // v7.29：輪詢間隔至少 3 秒
        continue;
      }
      fails=0;
      if(j.state==='ready' || (!j.state && j.ok && j.market)){ got=j; break; }
      if(j.state==='error' || (!j.state && j.ok===false)){ got={ok:false,error:j.error||'掃描失敗，請稍後再試'}; break; }
      RSPROG={done:j.done||0,total:j.total||0,elapsed:j.elapsed||0,stage:j.stage||'掃描全市場活躍股中…'};
      RSMSG=(RSPROG.stage||'掃描全市場活躍股中…')+(RSPROG.total?(' '+RSPROG.done+' / '+RSPROG.total):'')+'（已 '+RSPROG.elapsed+' 秒）';
      if(xtab==='rs') renderRsRadar();
      await new Promise(rs=>setTimeout(rs,3000));  // v7.29：輪詢間隔至少 3 秒
    }
    RSR=got||{ok:false,error:'等太久了，請稍後按「↻ 重新掃描」'};
  }catch(e){
    RSR={ok:false,error:'載入逾時或失敗，請按「↻ 重新掃描」再試'};
  }
  RSBUSY=false;
  if(xtab==='rs') renderRsRadar();
}
function rsFmt(v,d){ return v==null||isNaN(v)?'—':Number(v).toFixed(d==null?2:d); }
function rsPct(v){ if(v==null||isNaN(v)) return '—'; const n=Number(v); return (n>=0?'+':'')+n.toFixed(2)+'%'; }
function rsChgCls(v){ return v==null||isNaN(v)?'':(Number(v)>=0?'c-buy':'c-sell'); }
// ════════ v7.19：族群標籤／Top-2 主流卡片點擊展開該族群全部個股 ════════
let RS_OPEN_SEC=null; // {scope:'heat'|'lead', kind:'long'|'short', idx:number}
function rsSecList(scope, kind){
  const D=RSR||{};
  if(scope==='lead') return (kind==='long'?D.leading_long_themes:D.leading_short_themes)||[];
  return (kind==='long'?D.breakout_sectors:D.breakdown_sectors)||[];
}
function rsSecIsOpen(scope, kind, idx){
  return !!(RS_OPEN_SEC && RS_OPEN_SEC.scope===scope && RS_OPEN_SEC.kind===kind && RS_OPEN_SEC.idx===idx);
}
function rsRerenderKeepScroll(){
  const y=window.scrollY||window.pageYOffset||0;
  if(xtab==='rs') renderRsRadar();
  window.scrollTo(0, y);
}
function toggleRsSector(scope, kind, idx){
  // 點同一個＝收合；點另一個＝切換；✕ 收合＝關閉
  RS_OPEN_SEC = rsSecIsOpen(scope, kind, idx) ? null : {scope:scope, kind:kind, idx:idx};
  rsRerenderKeepScroll();
}
function closeRsSector(){ RS_OPEN_SEC=null; rsRerenderKeepScroll(); }
function renderRsSecDrawer(scope){
  if(!RS_OPEN_SEC || RS_OPEN_SEC.scope!==scope) return '';
  const kind=RS_OPEN_SEC.kind, sec=rsSecList(scope, kind)[RS_OPEN_SEC.idx];
  if(!sec) return '';
  const isL=(kind==='long');
  const stocks=Array.isArray(sec.stocks)?sec.stocks:null;
  const n=(sec.count!=null)?sec.count:(stocks?stocks.length:0);
  let h='<div class="rs-sec-drawer '+kind+(scope==='lead'?' lead':'')+'">' 
    +'<div class="rs-sec-drawer-h"><span>'+(isL?'🔥 ':'🧊 ')+decEsc(sec.sector)+' — 全部 '+n+' 檔'+(isL?'（創 20 日新高':'（爆量破 20 日低')+'｜均 RS '+rsPct(sec.avg_rs)+'）</span>'
    +'<button type="button" class="rs-sec-close" onclick="closeRsSector()">✕ 收合</button></div>';
  if(stocks===null){
    h+='<div class="empty" style="padding:12px">此族群完整明細尚未載入（伺服器可能仍是舊版或舊快取），請稍後按「↻ 重新掃描」。</div>';
  }else if(!stocks.length){
    h+='<div class="empty" style="padding:12px">此族群今日無個股明細</div>';
  }else{
    h+=renderRsTable(stocks, kind);
  }
  return h+'</div>';
}
function renderRsHeatPills(list, kind){
  if(!list || !list.length) return '<span style="font-size:11.5px;color:#7aa8d0">今日無符合條件族群</span>';
  return list.map((s,idx)=>{
    const tip=(s.top_stocks&&s.top_stocks.length)?('代表：'+s.top_stocks.join('、')):'';
    const on=rsSecIsOpen('heat', kind, idx);
    return '<button type="button" class="rs-heat-pill '+kind+(on?' active':'')+'" aria-expanded="'+(on?'true':'false')+'" title="'+decEsc(tip+(tip?'｜':''))+'點擊展開全部 '+s.count+' 檔" onclick="toggleRsSector(\\'heat\\',\\''+kind+'\\','+idx+')">'+decEsc(s.sector)+' <b>'+s.count+'</b> 檔 <small>(均RS '+rsPct(s.avg_rs)+')</small> <span class="rs-chev">'+(on?'▴':'▾')+'</span></button>';
  }).join('');
}
function renderRsLeadCard(list, kind){
  const isL=(kind==='long');
  let h='<div class="rs-lead-card '+kind+'">'
    +'<div class="rs-lead-h"><span>'+(isL?'🔥 多頭 Top-2 主流族群':'🧊 空頭 Top-2 重災族群')+'</span>'
    +'<span class="rs-badge">≥2 檔群聚・均 RS 排序</span></div>';
  if(!list || !list.length){
    h+='<div class="rs-lead-empty">今日無 ≥2 檔群聚之'+(isL?'主流':'重災')+'族群，選股自動降級為全市場 RS 排序。</div></div>';
    return h;
  }
  list.forEach((s,idx)=>{
    const topStr=(s.top_stocks&&s.top_stocks.length)?s.top_stocks.join('、'):'—';
    const on=rsSecIsOpen('lead', kind, idx);
    h+='<div class="rs-lead-item clickable'+(on?' active':'')+'" role="button" tabindex="0" aria-expanded="'+(on?'true':'false')+'" onclick="toggleRsSector(\\'lead\\',\\''+kind+'\\','+idx+')\" onkeydown="if(event.key==\\'Enter\\'||event.key==\\' \\'){event.preventDefault();toggleRsSector(\\'lead\\',\\''+kind+'\\','+idx+')}">'
      +'<div class="rs-lead-top"><span>#'+(idx+1)+' '+decEsc(s.sector)+'</span>'
      +'<span class="'+(isL?'c-buy':'c-sell')+'">均 RS '+rsPct(s.avg_rs)+'</span></div>'
      +'<div class="rs-lead-meta"><b>'+s.count+' 檔</b>'+(isL?'創 20 日新高':'爆量破 20 日低')+'｜代表：'+decEsc(topStr)+'</div>'
      +'<div class="rs-lead-more">'+(on?'收合 ▴':'點看全部 '+s.count+' 檔 ▾')+'</div>'
      +'</div>';
  });
  h+='</div>';
  return h;
}
function rsMa20RiskBadge(dist){
  if(dist==null||isNaN(dist)) return '';
  const n=Number(dist);
  if(n<=12) return '<span class="rs-risk low">起漲區</span>';
  if(n<=20) return '<span class="rs-risk mid">留意乖離</span>';
  return '<span class="rs-risk high">乖離大・等拉回</span>';
}
// ════════ v7.26：✅ 全市場買訊總表（唯讀 GET /api/market-buy-table）＋ 通用篩選工具 ════════
let BT=null, BTBUSY=false, BTMSG='', BTPROG={done:0,total:0,elapsed:0,stage:''};
let BT_FILT='ALL', BT_SORT='first', RS_FILT='ALL', RS_SORT='first';
function getWatchSet(){
  const s=new Set();
  (groups||[]).forEach(g=>(g.stocks||[]).forEach(x=>{ if(x&&x.id) s.add(String(x.id).trim()); }));
  return s;
}
function matchCommonFilter(r, filt, wset){
  if(!filt || filt==='ALL') return true;
  if(filt==='main') return !!(r.is_mainstream || r.pick_source==='theme' || (r.theme_rank && r.theme_rank.indexOf('主流')===0));
  if(filt==='first') return !!(r.is_first_breakout || r.tower_action==='新翻買進' || Number(r.breakout_streak||0)===1);
  if(filt==='rebound') return !!(r.is_rebound || r.rebound_candidate || isReboundProtected(r.id));
  if(filt==='watch') return wset.has(String(r.id||'').trim());
  if(filt==='hot') return !!(r.is_overheat || (r.dist_ma20_pct!=null && Number(r.dist_ma20_pct)>15));
  return true;
}
function sortCommonRows(rows, sortKey){
  const arr=(rows||[]).slice();
  if(sortKey==='rs') arr.sort((a,b)=>(Number(b.rs||0)-Number(a.rs||0)));
  else if(sortKey==='chg') arr.sort((a,b)=>(Number(b.chg_pct||0)-Number(a.chg_pct||0)));
  else if(sortKey==='ma20') arr.sort((a,b)=>(Number(a.dist_ma20_pct||0)-Number(b.dist_ma20_pct||0)));
  else if(sortKey==='vr') arr.sort((a,b)=>(Number(b.vol_ratio||b.vol_ratio_5d||0)-Number(a.vol_ratio||a.vol_ratio_5d||0)));
  else if(sortKey==='turn') arr.sort((a,b)=>(Number(b.today_turnover_yi||b.turnover_yi||0)-Number(a.today_turnover_yi||a.turnover_yi||0)));
  else {
    arr.sort((a,b)=>{
      const fa=(a.is_first_breakout||a.tower_action==='新翻買進'||Number(a.breakout_streak||0)===1)?1:0;
      const fb=(b.is_first_breakout||b.tower_action==='新翻買進'||Number(b.breakout_streak||0)===1)?1:0;
      if(fb!==fa) return fb-fa;
      return Number(b.rs||b.chg_pct||0)-Number(a.rs||a.chg_pct||0);
    });
  }
  return arr;
}
function setBtFilt(f){ BT_FILT=f; renderBuyTable(); }
function setBtSort(s){ BT_SORT=s; renderBuyTable(); }
function setRsFilt(f){ RS_FILT=f; renderRsRadar(); }
function setRsSort(s){ RS_SORT=s; renderRsRadar(); }
async function loadBuyTable(refresh){
  if(BTBUSY) return;
  BTBUSY=true; BTMSG=refresh?'啟動全市場買訊掃描…':'讀取全市場買訊總表…';
  BTPROG={done:0,total:0,elapsed:0,stage:''};
  if(xtab==='buytable') renderBuyTable();
  const url='/api/market-buy-table'+(refresh?'?refresh=1':'');
  try{
    if(typeof wakeServer==='function'){ try{ await wakeServer(); }catch(e){} }
    for(let i=0;i<120;i++){
      const r=await fetch(i===0?url:'/api/market-buy-table',{signal:AbortSignal.timeout(30000)});
      const j=await r.json();
      if(j.state==='running'){
        BTPROG={done:j.done||0,total:j.total||0,elapsed:j.elapsed||0,stage:j.stage||'掃描全市場日線中…'};
        BTMSG=BTPROG.stage+(BTPROG.total?(' '+BTPROG.done+'/'+BTPROG.total):'')+(BTPROG.elapsed?('（已 '+BTPROG.elapsed+' 秒）'):'');
        if(xtab==='buytable') renderBuyTable();
        await new Promise(rs=>setTimeout(rs,3000));  // v7.29：輪詢間隔至少 3 秒
        continue;
      }
      BT=j; break;
    }
  }catch(e){ BT={ok:false,error:'讀取失敗：'+(e&&e.message?e.message:e)}; }
  BTBUSY=false; BTMSG='';
  if(xtab==='buytable') renderBuyTable();
  if(DEC_VIEW==='decide') renderDecide();
}
function snapBanner(d){
  const lbl=(d&&(d.snapshot_label||(d.stats&&d.stats.snapshot_label)))||'';
  if(!lbl) return '';
  return '<div style="margin:6px 0 8px;padding:6px 10px;border-radius:8px;background:#102a43;border:1px solid #2b6cb0;color:#90cdf4;font-size:12px;display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap"><span>'+lbl+'</span><span style="color:#7aa8d0;font-size:11px">按右上按鈕可即時重算</span></div>';
}
function renderBuyTable(){
  const m=document.getElementById('main'); if(!m) return;
  if(!BT && !BTBUSY){ loadBuyTable(false); return; }
  let h='<div class="grp-bar"><div class="x-title">✅ 全市場買訊總表 <span class="rs-badge" style="margin-left:4px">v7.26 三條核心門檻</span></div>'
    +'<button class="scan-btn" onclick="BT=null;loadBuyTable(true)"'+(BTBUSY?' disabled':'')+'>'+(BTBUSY?'掃描中…':'↻ 重新掃描')+'</button></div>';
  if(BTBUSY || !BT){
    const P=BTPROG||{}, pct=(P.total>0)?Math.min(100,Math.round(P.done/P.total*100)):0;
    m.innerHTML=h+'<div class="rs-prog"><div class="rs-prog-t">'+decEsc(BTMSG||'載入中…')+'</div>'
      +'<div class="rs-prog-bar"><div class="rs-prog-fill" style="width:'+pct+'%"></div></div>'
      +'<div class="rs-prog-sub">'+(P.total>0?('進度 '+pct+'%｜'):'')+'全市場背景掃描中（共用 30 分鐘快取），畫面自動更新不逾時</div></div>';
    return;
  }
  const D=BT;
  if(!D.ok){ m.innerHTML=h+'<div class="empty">'+decEsc(D.error||'掃描失敗')+'</div>'; return; }
  h+=snapBanner(D);
  const M=D.market||{}, st=D.stats||{};
  const allRows=D.rows||[];
  const wset=getWatchSet();
  h+='<div class="bt-banner '+(M.banner_cls||'mid')+'">'
    +'<div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px;align-items:center">'
    +'<div style="font-size:15px;font-weight:800;color:#f8fafc">'+decEsc(M.light_label||'—')+'</div>'
    +'<span class="rs-badge">資料日 '+decEsc(D.data_date||'—')+'</span></div>'
    +'<div style="margin-top:6px;font-size:12.5px;color:#dbeafe"><b>建議總倉位：'+decEsc(M.suggested_position||'—')+'</b>｜加權 '+rsFmt(M.close)+'（'+rsPct(M.chg_pct)+'）｜寶塔：<b>'+decEsc(M.tower_status||'—')+'</b>｜DC20：'+(M.dc20_state===1?'🟢多':'🔴空')+'</div>'
    +'<div style="margin-top:4px;font-size:11.5px;color:#9cc2e6">門檻：① 寶塔翻紅或持有 ② 收盤站上 10MA ③ 成交值 ≥ 3,000 萬｜出場紀律：收盤破 10MA／寶塔轉賣出／−7%｜共 <b>'+allRows.length+'</b> 檔（新翻買進 <b>'+(st.new_buy_count||0)+'</b>｜創20日高 <b>'+(st.nh20_count||0)+'</b>｜耗時 '+(st.elapsed_sec||0)+'s）</div>'
    +'</div>';
  const fDefs=[['ALL','全部 ('+allRows.length+')'],['main','🔥 主流'],['first','🆕 首日突破'],['rebound','🔄 跌深反彈'],['watch','⭐ 自選'],['hot','⚠ 過熱']];
  h+='<div class="bt-bar">'
    +fDefs.map(([k,l])=>'<button class="bt-fbtn'+(BT_FILT===k?' on':'')+'" onclick="setBtFilt(\\''+k+'\\')">'+l+'</button>').join('')
    +'<select class="bt-sort" onchange="setBtSort(this.value)">'
    +[['first','排序：首日突破優先→RS'],['rs','排序：RS 由高到低'],['chg','排序：漲幅% 由高到低'],['vr','排序：5日量比 由高到低'],['turn','排序：成交值 由高到低'],['ma20','排序：距MA20 由低到高']].map(([k,l])=>'<option value="'+k+'"'+(BT_SORT===k?' selected':'')+'>'+l+'</option>').join('')
    +'</select></div>';
  const rows=sortCommonRows(allRows.filter(r=>matchCommonFilter(r,BT_FILT,wset)), BT_SORT);
  if(!rows.length){
    h+='<div class="empty">此篩選條件下目前沒有符合標的。</div>';
  } else {
    h+='<div class="pk-wrap"><table class="pk-t" style="min-width:1180px"><tr>'
      +'<th>#</th><th>代號</th><th>名稱</th><th>族群標籤</th><th>收盤</th><th>漲跌%</th>'
      +'<th>寶塔狀態</th><th>創20日高</th><th>距MA20%</th><th>量比</th><th>成交值</th><th>RS</th>'
      +'<th>標籤</th><th>隔日觸發價<br><small>前2日高/今日高</small></th><th>停損<br><small>10MA與−7%較近</small></th></tr>';
    rows.forEach((r,i)=>{
      const isW=wset.has(String(r.id));
      let tgs='';
      if(r.theme_rank && r.theme_rank.indexOf('主流')===0) tgs+='<span class="bt-tag main">'+decEsc(r.theme_rank)+'</span>';
      else tgs+='<span class="bt-tag solo">單兵突破</span>';
      if(r.is_first_breakout) tgs+='<span class="bt-tag new">🆕首日</span>';
      if(r.is_overheat) tgs+='<span class="bt-tag hot">過熱</span>';
      if(isW) tgs+='<span class="bt-tag watch">⭐自選</span>';
      if(r.is_rebound || isReboundProtected(r.id)) tgs+='<span class="bt-tag reb">🔄跌深反彈</span>';
      if(r.stale_date) tgs+='<span class="bt-tag stale">較舊'+decEsc(r.stale_date)+'</span>';
      const nh=r.is_new_high_20?'<span style="color:#fb923c;font-weight:800">✅ 創高'+(r.breakout_streak>1?('('+r.breakout_streak+'天)'):'')+'</span>':'<span style="color:#94a3b8">未創高</span>';
      h+='<tr><td>'+(i+1)+'</td><td class="dm-id">'+decEsc(r.id)+'</td>'
        +'<td><b>'+decEsc(r.name)+'</b></td>'
        +'<td><small>'+decEsc(r.sector)+'</small></td>'
        +'<td><b>'+rsFmt(r.close)+'</b></td>'
        +'<td class="'+rsChgCls(r.chg_pct)+'"><b>'+rsPct(r.chg_pct)+'</b></td>'
        +'<td><b style="color:'+(r.tower_action==='新翻買進'?'#ff6b6b':'#ffd60a')+'">'+decEsc(r.tower_label)+'</b></td>'
        +'<td>'+nh+'</td>'
        +'<td>'+rsPct(r.dist_ma20_pct)+'<br>'+rsMa20RiskBadge(r.dist_ma20_pct)+'</td>'
        +'<td'+(r.vol_ratio>=2?' style="color:#ffd60a;font-weight:800"':'')+'>'+rsFmt(r.vol_ratio,2)+'x</td>'
        +'<td><b>'+rsFmt(r.today_turnover_yi,2)+'億</b><br><small>均'+rsFmt(r.avg_turnover_yi,2)+'億</small></td>'
        +'<td class="'+rsChgCls(r.rs)+'"><b>'+rsPct(r.rs)+'</b></td>'
        +'<td>'+tgs+'</td>'
        +'<td><b style="color:#38bdf8">'+rsFmt(r.next_trigger)+'</b></td>'
        +'<td><b style="color:#fb923c">'+rsFmt(r.stop_loss)+'</b><br><small>'+decEsc(r.stop_type||'')+'</small></td></tr>';
    });
    h+='</table></div>';
  }
  h+='<div class="x-note">v7.26 去蕪存菁總表：不刪股票、不設檔數上限、不因大盤偏弱判避開；風險由建議倉位與出場紀律（收盤破 10MA／寶塔轉賣出／−7%）控管。</div>';
  m.innerHTML=h;
}

function renderRsTable(rows, mode){
  if(!rows || !rows.length){
    return '<div class="empty" style="padding:14px">'+(mode==='long'?'今日無符合「創 20 日新高」之多頭突破股':mode==='long_watch'?'今日無距離 20 日新高 3% 內之觀察股':mode==='short'?'今日無符合「爆量 ≥1.5x 破 20 日低」之放空股':'今日無接近 20 日低點之弱勢觀察股')+'</div>';
  }
  const isShort=(mode==='short'||mode==='short_watch');
  const isPick=(mode==='long'||mode==='short');
  let h='<div class="pk-wrap"><table class="pk-t" style="min-width:900px"><tr>'
    +'<th>#</th><th>代號</th><th>名稱／起漲狀態</th><th>細分主題'+(isPick?'／來源':'')+'</th>'
    +'<th>'+(isShort?'收盤放空參考':'收盤進場參考')+'</th><th>今日漲跌</th>'
    +'<th>RS 綜合<br><small>0.5×20d+0.5×60d</small></th><th>量比<br><small>Vol/MA20V</small></th>'
    +(isShort?'<th>防軋空出場點<br><small>min(20日高, +8%)</small></th><th>距 20 日低</th>':'<th>出場防守 MA20<br><small>距 MA20 風險區間</small></th><th>距 20 日高</th>')
    +'</tr>';
  rows.forEach((r,idx)=>{
    let streakTag='';
    if(mode==='long'){
      const sk=Number(r.breakout_streak||0);
      if(sk===1) streakTag='<br><span class="rs-tag new-l">🆕 首日突破</span>';
      else if(sk>=2) streakTag='<br><span class="rs-tag streak">連創高 '+sk+'天</span>';
    }else if(mode==='short'){
      const sk=Number(r.breakdown_streak||0);
      if(sk===1) streakTag='<br><span class="rs-tag new-s">🆕 首日破底</span>';
      else if(sk>=2) streakTag='<br><span class="rs-tag streak">連破底 '+sk+'天</span>';
    }
    let srcTag='';
    if(isPick){
      if(r.pick_source==='theme'){
        srcTag='<br><span class="rs-tag '+(isShort?'theme-s':'theme-l')+'">'+(isShort?'🧊 重災首選':'🔥 主流首選')+'</span>';
      }else if(r.pick_source==='solo'){
        srcTag='<br><span class="rs-tag solo">單兵候補</span>';
      }
    }
    const exitCell=isShort
      ? '<b>'+rsFmt(r.exit_stop)+'</b> <small style="color:#ff9f0a">(+'+rsFmt(r.short_stop_pct,1)+'%)</small><br><small>20日高 '+rsFmt(r.hi20)+'｜+8% '+rsFmt(r.hard_stop_8pct)+'</small>'
      : '<b>'+rsFmt(r.exit_ma20)+'</b> <small style="color:#9cc2e6">距 MA20 '+rsPct(r.dist_ma20_pct)+'</small><br>'+rsMa20RiskBadge(r.dist_ma20_pct);
    const distCell=isShort ? rsPct(r.dist_lo20_pct) : rsPct(r.dist_hi20_pct);
    const vrStyle=(r.vol_ratio>=1.5)?' style="color:#ffd60a;font-weight:800"':'';
    const turnNote='均 '+rsFmt(r.avg_turnover_yi,1)+'億'+(r.today_turnover_yi!=null?('｜今 '+rsFmt(r.today_turnover_yi,1)+'億'):'');
    const rebTag=(r.rebound_candidate || isReboundProtected(r.id))?'<br><span class="reb-prot-pill">🔄 跌深反彈候選中，不列避開</span>':'';
    h+='<tr><td>'+(idx+1)+'</td><td class="dm-id">'+decEsc(r.id)+'</td>'
      +'<td><b>'+decEsc(r.name)+'</b>'+streakTag+rebTag+'</td>'
      +'<td><small>'+decEsc(r.sector)+'</small>'+srcTag+'</td>'
      +'<td><b>'+rsFmt(r.close)+'</b><br><small>'+turnNote+'</small></td>'
      +'<td class="'+rsChgCls(r.chg_pct)+'"><b>'+rsPct(r.chg_pct)+'</b></td>'
      +'<td class="'+rsChgCls(r.rs)+'"><b>'+rsPct(r.rs)+'</b><br><small>20d '+rsPct(r.rs20)+'｜60d '+rsPct(r.rs60)+'</small></td>'
      +'<td'+vrStyle+'>'+rsFmt(r.vol_ratio,2)+'x</td>'
      +'<td>'+exitCell+'</td><td>'+distCell+'</td></tr>';
  });
  h+='</table></div>';
  return h;
}
// ════════ v7.20：⚡ 空頭期・逆勢最強主流小倉試單通道（僅大盤非多頭時顯示）════════
function rsProbeNameCell(r){
  let streakTag='';
  const sk=Number(r.breakout_streak||0);
  if(sk===1) streakTag='<br><span class="rs-tag new-l">🆕 首日突破</span>';
  else if(sk>=2) streakTag='<br><span class="rs-tag streak">連創高 '+sk+'天</span>';
  return '<td class="dm-id">'+decEsc(r.id)+'</td><td><b>'+decEsc(r.name)+'</b>'+streakTag+'</td>';
}
function renderRsCounterProbe(P){
  if(!P || P.active===false){
    // 舊快取／舊版後端沒有此欄位時，給一行提示，不影響其他區塊
    if(!P) return '<div class="rs-probe off">⚡ 逆勢最強主流試單通道：資料尚未更新（請按「↻ 重新掃描」）</div>';
    return '';
  }
  if(!P.triggered){
    const t=P.top_theme;
    const extra=t?('｜目前多頭 #1 主流：'+decEsc(t.sector)+'（'+(t.count||0)+' 檔・均 RS '+rsPct(t.avg_rs)+'）'):'｜今日無 ≥2 檔群聚之多頭主流';
    return '<div class="rs-probe off"><b>⚡ 逆勢最強主流試單通道：今日未觸發</b>（需多頭 #1 主流 ≥2 檔創高且均 RS ≥ +25%），維持原空頭／現金紀律。'+extra+'</div>';
  }
  const act=P.actionable||[], pb=P.pullback_watch||[];
  let h='<div class="rs-probe">'
    +'<div class="rs-probe-h"><span>⚡ 逆勢最強主流試單通道開啟｜'+decEsc(P.position_size||'小倉 15%～20%')+'｜'+decEsc(P.theme)+'（'+(P.count||0)+' 檔創高・均 RS '+rsPct(P.avg_rs)+'）</span></div>'
    +'<div class="rs-probe-sub">大盤非多頭，但此主流逆勢創高且夠強：只挑 <b>距 MA20 ≤ 15%</b> 的前 1～2 強小倉試單（突破首日或「持有＋收跌」拉回低接），不追過熱。</div>';
  if(act.length){
    h+='<div class="rs-probe-t ok">✅ 可直接試單（距 MA20 ≤ 15%・前 1～2 強）</div>'
      +'<div class="pk-wrap"><table class="pk-t" style="min-width:760px"><tr>'
      +'<th>#</th><th>代號</th><th>名稱／起漲狀態</th><th>收盤／漲跌%</th><th>RS 綜合</th><th>量比</th>'
      +'<th>緊防守<br><small>收盤破 10MA 或 −7% 取較近</small></th><th>距 MA20</th></tr>';
    act.forEach((r,i)=>{
      h+='<tr><td>'+(i+1)+'</td>'+rsProbeNameCell(r)
        +'<td><b>'+rsFmt(r.close)+'</b><br><small class="'+rsChgCls(r.chg_pct)+'">'+rsPct(r.chg_pct)+'</small></td>'
        +'<td class="'+rsChgCls(r.rs)+'"><b>'+rsPct(r.rs)+'</b></td>'
        +'<td'+(r.vol_ratio>=1.5?' style="color:#ffd60a;font-weight:800"':'')+'>'+rsFmt(r.vol_ratio,2)+'x</td>'
        +'<td><b>'+rsFmt(r.probe_stop)+'</b> <small style="color:#ff9f0a">('+decEsc(r.probe_stop_type||'')+'｜'+rsPct(r.probe_stop_pct)+')</small>'
        +'<br><small>10MA '+rsFmt(r.ma10)+'｜−7% '+rsFmt(r.hard_stop)+'</small></td>'
        +'<td>'+rsPct(r.dist_ma20_pct)+'<br>'+rsMa20RiskBadge(r.dist_ma20_pct)+'</td></tr>';
    });
    h+='</table></div>';
  }
  if(pb.length){
    h+='<div class="rs-probe-t wait">⏳ 龍頭已過熱（距 MA20 &gt; 15%・改等拉回 10MA 或「持有＋收跌」低接）</div>'
      +'<div class="pk-wrap"><table class="pk-t" style="min-width:760px"><tr>'
      +'<th>#</th><th>代號</th><th>名稱／起漲狀態</th><th>收盤／漲跌%</th><th>RS 綜合</th><th>量比</th>'
      +'<th>10MA 低接參考價</th><th>距 MA20</th></tr>';
    pb.forEach((r,i)=>{
      const gap=(r.pullback_ref!=null && r.close>0)?rsPct((r.pullback_ref/r.close-1)*100):'—';
      h+='<tr><td>'+(i+1)+'</td>'+rsProbeNameCell(r)
        +'<td><b>'+rsFmt(r.close)+'</b><br><small class="'+rsChgCls(r.chg_pct)+'">'+rsPct(r.chg_pct)+'</small></td>'
        +'<td class="'+rsChgCls(r.rs)+'"><b>'+rsPct(r.rs)+'</b></td>'
        +'<td>'+rsFmt(r.vol_ratio,2)+'x</td>'
        +'<td><b style="color:#ffd60a">'+rsFmt(r.pullback_ref)+'</b> <small>（距現價 '+gap+'）</small>'
        +'<br><small>−7% 硬停損 '+rsFmt(r.hard_stop)+'</small></td>'
        +'<td>'+rsPct(r.dist_ma20_pct)+'<br>'+rsMa20RiskBadge(r.dist_ma20_pct)+'</td></tr>';
    });
    h+='</table></div>';
  }
  if(!act.length && !pb.length){
    h+='<div class="rs-lead-empty">主流已觸發，但目前沒有可列出的個股明細。</div>';
  }
  h+='<div class="rs-probe-rule">紀律：小倉 15%～20%；進場優先突破首日或「持有＋收跌」拉回；出場＝收盤跌破 10MA 或 −7% 硬停損取較近者，隔日執行。若大盤 DC20 翻多，回歸正常多頭主流規則（MA20 出場）。</div>';
  return h+'</div>';
}
function renderRsRadar(){
  const m=document.getElementById('main');
  if(!RSR && !RSBUSY){ loadRsRadar(false); return; }
  let h='<div class="grp-bar"><div class="x-title">🎯 RS 主流多空雷達 <span class="rs-badge" style="margin-left:4px">D 版引擎</span></div>'
    +'<button class="scan-btn" onclick="RSR=null;RS_OPEN_SEC=null;loadRsRadar(true)"'+(RSBUSY?' disabled':'')+'>'+(RSBUSY?'掃描中…':'↻ 重新掃描')+'</button></div>';
  if(RSBUSY || !RSR){
    const P=RSPROG||{}, pct=(P.total>0)?Math.min(100,Math.round(P.done/P.total*100)):0;
    m.innerHTML=h+'<div class="rs-prog"><div class="rs-prog-t">'+decEsc(RSMSG||'載入中…')+'</div>'
      +'<div class="rs-prog-bar"><div class="rs-prog-fill" style="width:'+pct+'%"></div></div>'
      +'<div class="rs-prog-sub">'+(P.total>0?('進度 '+pct+'%｜'):'')+'全市場動態掃描在伺服器背景執行，畫面會自動更新，不會逾時</div></div>';
    return;
  }
  const D=RSR;
  if(!D.ok){
    m.innerHTML=h+'<div class="empty">'+(D.error||'掃描失敗')+'</div>';
    return;
  }
  h+=snapBanner(D);
  const M=D.market||{}, st=D.stats||{};
  const reg=M.regime||'cash';
  const sm=D.scan_mode||st.scan_mode||'full_market_dynamic';
  const isDyn=(sm==='full_market_dynamic');
  h+='<div class="rs-mode-badge'+(isDyn?'':' fb')+'">'
    +(isDyn
      ? '🌐 全市場動態掃描｜16 大細分主題＋官方 35 產業（全市場 '+(st.full_market_count||0)+' 檔 → 活躍池 '+(st.active_pool_count||st.scanned||0)+' 檔 → 合格流動性 '+(st.liquid||0)+' 檔）'
      : '⚠️ 備援掃描模式（固定 108 檔池｜官方盤後快照暫時無法取得）')
    +'</div>';
  h+='<div class="rs-ban '+reg+'">'
    +'<div class="rs-ban-h"><span>'+decEsc(M.regime_label||'—')+'</span><span class="rs-badge">資料日 '+decEsc(D.data_date||'—')+'</span></div>'
    +'<div class="rs-ban-sub">'+decEsc(M.action_note||'')+'</div>'
    +'<div class="rs-kpi-row">'
      +'<div class="rs-kpi"><small>加權指數 ^TWII</small><b>'+rsFmt(M.close)+'</b> <small style="display:inline" class="'+rsChgCls(M.chg_pct)+'">'+rsPct(M.chg_pct)+'</small></div>'
      +'<div class="rs-kpi"><small>DC20 狀態</small><b>'+(M.dc20_state===1?'🟢 多頭':'🔴 空頭')+'</b></div>'
      +'<div class="rs-kpi"><small>明日翻多 / 翻空關卡</small><b>'+rsFmt(M.dc20_hi,0)+' / '+rsFmt(M.dc20_lo,0)+'</b></div>'
      +'<div class="rs-kpi"><small>EMA20 vs EMA60</small><b>'+rsFmt(M.ema20,0)+' vs '+rsFmt(M.ema60,0)+'</b> <small style="display:inline">'+(M.is_struct_bear?'(結構空)':'(結構多)')+'</small></div>'
    +'</div></div>';
  h+='<div class="rs-rules"><b>D 版骨幹（v7.26 去蕪存菁＋v7.33 統一倉位燈號）</b><br>'
    +'① <b>大盤燈號</b>：依寶塔與 DC20／EMA 分四級控管總倉位（多頭 60%～80%｜寶塔多但DC20未翻 30%～50%｜回檔 15%～30%｜結構空頭 10%～20%），非多頭不刪多方改採小倉。<br>'
    +'② <b>全市場動態歸納（流動性 ≥ 3,000 萬，不設檔數上限）</b>：以 16 大細分主題＋官方 35 產業歸納主流（≥2 檔創高），符合核心買訊（寶塔買進／持有＋站上 10MA）全數列出，族群作標籤。<br>'
    +'③ <b>風險提示與出場</b>：不刪龍頭，改標 <b>🆕 首日突破</b> 與 <b>距 MA20</b>（≤12% 起漲區、&gt;20% 減碼或等「持有＋收跌」拉回低接）；多單收盤破 MA20 出、空單守 min(20日高, +8%)。<br>'
    +'④ <b>⚡ 逆勢最強主流試單通道</b>：大盤非多頭時，若多頭 #1 主流 ≥2 檔創高且均 RS ≥ +25%，開放 <b>小倉 15%～20%</b> 切入該族 <b>距 MA20 ≤ 15%</b> 前 1～2 強；出場改採緊防守（收盤破 <b>10MA</b> 或 <b>−7%</b> 硬停損取較近者），過熱則等拉回 10MA／「持有＋收跌」低接。'
    +'<br><span style="color:#7aa8d0">已掃描 '+st.scanned+' 檔（合格流動性 '+st.liquid+' 檔｜多頭突破 '+st.long_breakout_count+' 檔｜空頭爆量破底 '+st.short_breakdown_count+' 檔｜耗時 '+(st.elapsed_sec||0)+' 秒；快取 '+(st.cached?'命中':'即時')+'，已 '+Math.round((st.age_sec||0)/60)+' 分鐘）</span></div>';

  h+='<div class="rs-lead-grid">'
    +renderRsLeadCard(D.leading_long_themes,'long')
    +renderRsLeadCard(D.leading_short_themes,'short')
    +'</div>'
    +renderRsSecDrawer('lead');

  if(reg!=='bull') h+=renderRsCounterProbe(D.counter_trend_probe);  // v7.20：非多頭才顯示逆勢試單通道

  h+='<div class="rs-heat-box">'
    +'<div class="rs-heat-title">🔥 全部創 20 日新高族群熱度（共 '+(st.long_breakout_count||0)+' 檔）<span class="rs-heat-hint">　👆 點族群標籤看全部個股</span></div>'
    +'<div class="rs-heat-pills">'+renderRsHeatPills(D.breakout_sectors,'long')+'</div>'
    +'<div class="rs-heat-title" style="margin-top:9px">🧊 全部爆量破 20 日低族群熱度（共 '+(st.short_breakdown_count||0)+' 檔）</div>'
    +'<div class="rs-heat-pills">'+renderRsHeatPills(D.breakdown_sectors,'short')+'</div>'
    +renderRsSecDrawer('heat')
    +'</div>';

  const wset=getWatchSet();
  const rsLongAll=D.long_top5||[];
  const rsFDefs=[['ALL','全部 ('+rsLongAll.length+')'],['main','🔥 主流'],['first','🆕 首日突破'],['rebound','🔄 跌深反彈'],['watch','⭐ 自選'],['hot','⚠ 過熱']];
  h+='<div class="bt-bar">'
    +rsFDefs.map(([k,l])=>'<button class="bt-fbtn'+(RS_FILT===k?' on':'')+'" onclick="setRsFilt(\\''+k+'\\')">'+l+'</button>').join('')
    +'<select class="bt-sort" onchange="setRsSort(this.value)">'
    +[['first','排序：首日突破優先→RS'],['rs','排序：RS 由高到低'],['chg','排序：漲幅%'],['vr','排序：量比'],['ma20','排序：距MA20']].map(([k,l])=>'<option value="'+k+'"'+(RS_SORT===k?' selected':'')+'>'+l+'</option>').join('')
    +'</select></div>';
  const rsLongFiltered=sortCommonRows(rsLongAll.filter(r=>matchCommonFilter(r,RS_FILT,wset)), RS_SORT);
  const posBadge=M.regime_label||(reg==='bull'?'🟢 大盤多頭｜建議倉位 60%～80%':(reg==='short'?'🔴 大盤偏弱（結構空頭）｜建議小倉 10%～20%':'🟠 大盤偏弱（回檔）｜建議小倉 15%～30%'));
  h+='<div class="rs-sec-h long"><span>🔥 多頭買訊全名單（寶塔翻紅／持有＋站上 10MA＋流動性 ≥3,000萬｜共 '+rsLongFiltered.length+' 檔，不設上限）</span><span class="rs-badge">'+posBadge+'</span></div>';
  h+=renderRsTable(rsLongFiltered, 'long');
  h+='<div class="rs-sec-h watch"><span>👀 接近 20 日新高觀察（距突破 ≤ 3%｜共 '+(D.long_watch5||[]).length+' 檔）</span><span class="rs-badge">明日突破候選</span></div>';
  h+=renderRsTable(D.long_watch5, 'long_watch');

  h+='<div class="rs-sec-h short"><span>🧊 弱勢標示名單（爆量 ≥1.5x 破 20 日低｜跌深反彈候選已排除｜共 '+(D.short_top5||[]).length+' 檔）</span><span class="rs-badge">僅供弱勢標示（不寫避開）</span></div>';
  h+=renderRsTable(D.short_top5, 'short');
  h+='<div class="rs-sec-h watch"><span>⚠️ 接近破底弱勢標示（共 '+(D.short_watch5||[]).length+' 檔）</span><span class="rs-badge">弱勢參考</span></div>';
  h+=renderRsTable(D.short_watch5, 'short_watch');

  h+='<div style="margin:10px 0 6px"><button class="rs-quick-btn" onclick="xsw(\\'rebound\\')">🔄 查看「空頭跌深反彈・前主流回歸通道」（PCB／記憶體／AI 等跌深候選，不套用 RS 濾網）</button></div>';
  h+='<div class="x-note">所有分數與進出場價位均為系統依全市場收盤資料自動計算，僅供紀律執行參考，並非投資保證。</div>';
  m.innerHTML=h;
}

// ════════ v7.24：🔄 空頭跌深反彈・前主流回歸通道（不套用 RS／20日新高／10MA 翻揚濾網；PCB 必掃一律納入）════════
const REB_PCB_MUST = new Set(['2383','2368','6274','6213','3037','3189','8046','1815','5475','2313','3044','4958','8358','2367','6191','6269','2316','3715','8155','2355','8039','6153','5349','6278','5469','5439','4927','6672','8021']);
let REB=null, REBBUSY=false, REBMSG='', REBPROG={done:0,total:0,elapsed:0,stage:''};
let REB_SEC='ALL', REB_LVL='ALL';
function isReboundProtected(id){
  const s=String(id||'').trim();
  if(!s) return false;
  if(REB_PCB_MUST.has(s)) return true;
  if(RSR && Array.isArray(RSR.rebound_protected_ids) && RSR.rebound_protected_ids.includes(s)) return true;
  if(REB && Array.isArray(REB.candidates) && REB.candidates.some(c=>c.id===s)) return true;
  return false;
}
async function loadReboundRadar(refresh){
  if(REBBUSY) return;
  REBBUSY=true; REBMSG='喚醒伺服器…'; REBPROG={done:0,total:0,elapsed:0,stage:'喚醒伺服器…'};
  if(xtab==='rebound') renderReboundRadar();
  try{
    await wakeServer();
    REBMSG='掃描前主流跌深反彈候選中…（背景掃描，完成後自動顯示）';
    if(xtab==='rebound') renderReboundRadar();
    let got=null;
    for(let i=0;i<160;i++){
      const r=await fetch('/api/rebound-radar'+((refresh&&i===0)?'?refresh=1':''),{signal:AbortSignal.timeout(25000)});
      const j=await r.json();
      if(j && j.state==='ready'){ got=j; break; }
      if(j && j.state==='error'){ got={ok:false,error:j.error||'掃描失敗'}; break; }
      REBPROG={done:j.done||0,total:j.total||0,elapsed:j.elapsed||0,stage:j.stage||'掃描中…'};
      REBMSG=(j.stage||'掃描前主流候選中…')+(j.total?(' '+j.done+'/'+j.total):'')+'（已 '+(j.elapsed||0)+' 秒）';
      if(xtab==='rebound') renderReboundRadar();
      await new Promise(rs=>setTimeout(rs,3000));  // v7.29：輪詢間隔至少 3 秒
    }
    REB=got||{ok:false,error:'等太久了，請稍後按「↻ 重新掃描」'};
  }catch(e){
    REB={ok:false,error:'載入逾時或失敗，請按「↻ 重新掃描」再試'};
  }
  REBBUSY=false;
  if(xtab==='rebound') renderReboundRadar();
}
function setRebSec(sec){ REB_SEC=(REB_SEC===sec?'ALL':sec); renderReboundRadar(); }
function setRebLvl(lvl){ REB_LVL=(REB_LVL===lvl?'ALL':lvl); renderReboundRadar(); }
function rebLvlBadge(lvl){
  if(lvl==='極深') return '<span class="reb-lvl reb-lvl-ext">🔴 極深</span>';
  if(lvl==='深跌') return '<span class="reb-lvl reb-lvl-deep">🟠 深跌</span>';
  return '<span class="reb-lvl reb-lvl-norm">⚪ 一般回檔</span>';
}
function rebStatusBadge(code, tag){
  const cls = code==='limit_up' ? 'reb-st-lock'
    : (code==='triggered_vol'||code==='triggered') ? 'reb-st-go'
    : code==='hold_dip' ? 'reb-st-dip'
    : code==='holding' ? 'reb-st-hold'
    : 'reb-st-wait';
  return '<span class="reb-st '+cls+'">'+decEsc(tag||'⏳ 待觸發')+'</span>';
}
// ════════ v7.34：🔋 底量超頂量（獨立觀察名單，不是買訊）════════
let BV=null, BVBIZ=false, BVMSG='', BVFILTER='ALL', BVGROUP='ALL', BVT=0;
async function loadBottomVolume(refresh){
  if(BVBIZ) return;
  BVBIZ=true; BVMSG='載入底量超頂量觀察名單…';
  if(xtab==='bottomvol') renderBottomVolume();
  let got=null;
  try{
    for(let i=0;i<400;i++){
      const r=await fetch('/api/bottom-volume'+((refresh&&i===0)?'?refresh=1':''),{signal:AbortSignal.timeout(25000)});
      const j=await r.json();
      if(j&&j.state==='ready'){got=j;break;}
      if(!j||j.ok===false||j.state==='error'){got={ok:false,error:(j&&j.error)||'掃描失敗'};break;}
      BVMSG=(j.stage||'掃描中…')+(j.total?(' '+j.done+'/'+j.total):'')+'（已 '+(j.elapsed||0)+' 秒）';
      if(xtab==='bottomvol'){
        const el=document.getElementById('bv-progress');
        if(el) el.textContent=BVMSG;
      }
      await new Promise(rs=>setTimeout(rs,3000));
    }
  }catch(e){got={ok:false,error:'載入失敗，請按「↻ 重新掃描」再試'};}
  if(got&&got.ok) BV=got;
  else if(BV&&BV.ok&&BV.items) BV=Object.assign({},BV,{warning:(got&&got.error||'掃描逾時')+'；目前顯示上一次成功的資料。'});
  else BV=got||{ok:false,error:'掃描時間較久，請稍後按「↻ 重新掃描」再試'};
  BVT=Date.now(); BVBIZ=false;
  if(xtab==='bottomvol') renderBottomVolume();
}
function bvEsc(x){return String(x==null?'':x).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');}
function bvNum(x){return x==null||!isFinite(Number(x))?'—':Number(x).toLocaleString('en-US',{maximumFractionDigits:2});}
function renderBottomVolume(){
  const m=document.getElementById('main');
  if(!BV&&!BVBIZ){loadBottomVolume(false);return;}
  if(BV&&!BVBIZ&&BVT&&Date.now()-BVT>1800000){BVT=0;loadBottomVolume(false);return;}
  const note='歷史回測：綠燈後用寶塔線出場平均 −0.58%；綠燈後固定抱 60 天 +3.28%；隨機進場抱 60 天 +3.91%；黃燈後再跌破底量 K 低點 15% 以上的誘多陷阱比例 22.4%。因此本欄僅供觀察，不是買訊。';
  let h='<div class="grp-bar" style="flex-wrap:wrap"><div class="x-title">🔋 底量超頂量 <span class="rs-badge" style="margin-left:4px;color:#fde047">觀察名單，不是買訊</span></div>'
    +'<button class="scan-btn" onclick="loadBottomVolume(true)"'+(BVBIZ?' disabled':'')+'>'+(BVBIZ?'掃描中…':'↻ 重新掃描')+'</button></div>'
    +'<div class="bv-root" style="display:none"></div><div class="bv-note"><b style="color:#fde047">觀察名單，不是買訊。</b> '+note+'</div>';
  if(BVBIZ&&!BV){
    m.innerHTML=h+'<div class="rs-prog"><div class="rs-prog-t" id="bv-progress">'+decEsc(BVMSG)+'</div><div class="rs-prog-sub">背景分批掃描上市櫃全市場一年日線，完成後自動顯示。</div></div>';
    return;
  }
  if(!BV||!BV.ok){m.innerHTML=h+'<div class="empty">'+decEsc((BV&&BV.error)||'掃描失敗')+'</div>';return;}
  if(BVBIZ) h+='<div class="x-note" id="bv-progress">'+decEsc(BVMSG)+'</div>';
  h+=snapBanner(BV);
  if(BV.warning) h+='<div class="x-note" style="color:#fde047">'+decEsc(BV.warning)+'</div>';
  const all=Array.isArray(BV.items)?BV.items:[], st=BV.stats||{};
  h+='<div class="x-note">資料日 '+decEsc(BV.data_date||'—')+'｜'+decEsc(st.universe_note||'')+'｜已掃描 '+(st.scanned||0)+'/'+(st.universe||0)+' 檔'
    +(st.missing?('（另有 '+st.missing+' 檔資料不足）'):'')+'</div>'
    +'<details class="x-note" style="margin:6px 0"><summary style="cursor:pointer">觀察條件說明</summary>'
    +'頂量＝近 120 個交易日最高價前後 5 天內的最大成交量（不使用未來資料）。收盤較高點回落 ≥25% 後，某日成交量 ≥頂量，列為 🟡；臨界價＝該底量 K 最高價。之後收盤高於臨界價，且成交量 ≥前 5 日均量 1.5 倍，列為 🟢。收盤跌破底量 K 低點即失效；底量 K 後超過 60 個交易日移除。新的底量 K 會取代舊紀錄。盤中只使用已收盤資料。距臨界價＝（收盤－臨界價）÷臨界價，負數代表還在臨界價下方。</details>';
  const greens=all.filter(r=>r.state==='green').length, yellows=all.filter(r=>r.state==='yellow').length;
  h+='<div class="bv-filters">'
    +[['ALL','全部 '+all.length],['yellow','🟡 等突破 '+yellows],['green','🟢 已帶量突破 '+greens]].map(([k,l])=>'<button class="scan-btn'+(BVFILTER===k?' bv-on':'')+'" onclick="BVFILTER='+"'"+k+"'"+';renderBottomVolume()">'+l+'</button>').join('');
  const groupsCount={};
  all.forEach(r=>{const g=r.group||'其他';groupsCount[g]=(groupsCount[g]||0)+1;});
  h+='<select class="scan-btn" onchange="BVGROUP=this.value;renderBottomVolume()" aria-label="篩選族群"><option value="ALL">全部族群</option>'
    +Object.keys(groupsCount).sort((a,b)=>groupsCount[b]-groupsCount[a]).map(g=>'<option value="'+bvEsc(g)+'"'+(BVGROUP===g?' selected':'')+'>'+bvEsc(g)+' ('+groupsCount[g]+')</option>').join('')
    +'</select></div>';
  const rows=all.filter(r=>(BVFILTER==='ALL'||r.state===BVFILTER)&&(BVGROUP==='ALL'||(r.group||'其他')===BVGROUP));
  if(!rows.length){m.innerHTML=h+'<div class="empty">目前沒有符合條件的觀察股票。</div>';return;}
  h+='<div class="pk-wrap"><table class="pk-t bv-table"><thead><tr><th>股票</th><th>族群</th><th>狀態</th><th>收盤</th><th>臨界價</th><th>底量K低點<br><small>停損參考</small></th><th>距底量K<br><small>交易日</small></th><th>距臨界價</th></tr></thead><tbody>';
  rows.forEach(r=>{
    const dp=Number(r.distance_pct)||0;
    h+='<tr><td data-label="股票"><b>'+decEsc(r.id)+'</b> '+decEsc(r.name)+(r.low_liquidity?'<br><small style="color:#fbbf24">低成交值</small>':'')+'</td>'
      +'<td data-label="族群">'+decEsc(r.group||'其他')+'</td>'
      +'<td data-label="狀態"><span style="color:'+(r.state==='green'?'#86efac':'#fde047')+'">'+decEsc(r.state_label||'')+'</span>'
      +(r.green_date?'<br><small>突破日 '+decEsc(r.green_date)+'</small>':'')
      +(r.above_line_without_volume?'<br><small>站上臨界價，尚未確認帶量</small>':'')+'</td>'
      +'<td data-label="收盤">'+bvNum(r.close)+(r.data_date&&r.data_date!==BV.data_date?'<br><small>'+decEsc(r.data_date)+'</small>':'')+'</td>'
      +'<td data-label="臨界價"><b>'+bvNum(r.critical)+'</b></td>'
      +'<td data-label="底量K低點">'+bvNum(r.bottom_low)+'</td>'
      +'<td data-label="距底量K">'+decEsc(r.days_since)+' 天<br><small>'+decEsc(r.bottom_date)+'</small></td>'
      +'<td data-label="距臨界價" style="color:'+(dp>0?'#fca5a5':(dp<0?'#86efac':'#e2e8f0'))+'">'+(dp>0?'+':'')+dp.toFixed(2)+'%<br><small>'+(Number(r.distance_points)>0?'+':'')+bvNum(r.distance_points)+' 元</small></td></tr>';
  });
  h+='</tbody></table></div><div class="x-note">資料來源：'+decEsc(BV.source||'—')+'｜產生時間：'+decEsc(BV.generated_at||'—')+'（台北時間）。低成交值＝近 20 日均成交值低於 3,000 萬元，僅標示，不移除。</div>';
  m.innerHTML=h;
}

function renderReboundRadar(){
  const m=document.getElementById('main');
  if(!REB && !REBBUSY){ loadReboundRadar(false); return; }
  let h='<div class="grp-bar"><div class="x-title">🔄 跌深反彈候選 <span class="rs-badge" style="margin-left:4px">前主流回歸通道</span></div>'
    +'<button class="scan-btn" onclick="REB=null;loadReboundRadar(true)"'+(REBBUSY?' disabled':'')+'>'+(REBBUSY?'掃描中…':'↻ 重新掃描')+'</button></div>';
  if(REBBUSY || !REB){
    const P=REBPROG||{}, pct=(P.total>0)?Math.min(100,Math.round(P.done/P.total*100)):0;
    m.innerHTML=h+'<div class="rs-prog"><div class="rs-prog-t">'+decEsc(REBMSG||'載入中…')+'</div>'
      +'<div class="rs-prog-bar"><div class="rs-prog-fill" style="width:'+pct+'%"></div></div>'
      +'<div class="rs-prog-sub">'+(P.total>0?('進度 '+pct+'%｜'):'')+'背景掃描全市場前主流與 PCB 必掃名單，畫面會自動更新，不會逾時</div></div>';
    return;
  }
  const D=REB;
  if(!D.ok){
    m.innerHTML=h+'<div class="empty">'+decEsc(D.error||'掃描失敗')+'</div>';
    return;
  }
  h+=snapBanner(D);
  const M=D.market||{}, st=D.stats||{};
  const trig=!!M.triggered;
  h+='<div class="reb-banner '+(trig?'on':'wait')+'">'
    +'<div class="reb-btop">'
      +'<div class="reb-light">'+(trig?'🔄 大盤反彈觸發亮燈':'⏳ 大盤反彈待觸發')+' <span style="font-size:12.5px;font-weight:400;color:#bcd0e4">（加權 '+rsFmt(M.close)+'｜'+rsPct(M.chg_pct)+'｜資料日 '+decEsc(D.data_date||'—')+'）</span></div>'
      +'<span class="reb-bg-badge'+(M.market_deep_drop?' deep':'')+'">'+decEsc(M.bg_label||('大盤距60日高 '+rsPct(M.drop_60hi_pct)))+'</span>'
    +'</div>';
  const conds=M.all_conditions||[];
  if(conds.length){
    h+='<div class="reb-conds">'+conds.map(c=>'<span class="reb-cond'+(c.hit?' hit':'')+'">'+(c.hit?'✅ ':'○ ')+decEsc(c.label)+'</span>').join('')+'</div>';
  }
  h+='<div style="margin-top:6px;font-size:12px;color:#9cc2e6">大盤寶塔：<b>'+decEsc(M.tower_status||'—')+'</b>｜60MA 狀態：<b>'+decEsc(M.track_label||'—')+'</b>｜候選共 <b>'+(D.candidates||[]).length+'</b> 檔（極深 '+(st.ext_count||0)+'｜深跌 '+(st.deep_count||0)+'｜已突破/漲停 '+(st.triggered_count||0)+'）</div>'
    +'</div>';

  h+='<div class="reb-mantra">📌 操作口訣：盤前掛觸價＝前2日高；漲停不追，等持有＋收跌低接；破前2日低或−7%出；月線先減半｜建議單檔 3～5%，通道合計 ≤ 20%</div>';

  const allCands=D.candidates||[];
  // 族群統計
  const secCnt={};
  allCands.forEach(c=>{ secCnt[c.sector]=(secCnt[c.sector]||0)+1; });
  const secKeys=Object.keys(secCnt).sort((a,b)=>secCnt[b]-secCnt[a]);
  h+='<div class="reb-filters">'
    +'<button class="reb-fbtn'+(REB_SEC==='ALL'?' on':'')+'" onclick="setRebSec(\\'ALL\\')">全部族群 ('+allCands.length+')</button>'
    +secKeys.map(k=>'<button class="reb-fbtn'+(REB_SEC===k?' on':'')+'" onclick="setRebSec(\\''+decEsc(k)+'\\')">'+decEsc(k)+' ('+secCnt[k]+')</button>').join('')
    +'</div>';
  h+='<div class="reb-filters">'
    +'<button class="reb-fbtn'+(REB_LVL==='ALL'?' on':'')+'" onclick="setRebLvl(\\'ALL\\')">全部等級</button>'
    +'<button class="reb-fbtn'+(REB_LVL==='極深'?' on':'')+'" onclick="setRebLvl(\\'極深\\')">🔴 極深 ('+(st.ext_count||0)+')</button>'
    +'<button class="reb-fbtn'+(REB_LVL==='深跌'?' on':'')+'" onclick="setRebLvl(\\'深跌\\')">🟠 深跌 ('+(st.deep_count||0)+')</button>'
    +'<button class="reb-fbtn'+(REB_LVL==='一般回檔'?' on':'')+'" onclick="setRebLvl(\\'一般回檔\\')">⚪ 一般回檔 ('+(st.norm_count||0)+')</button>'
    +'</div>';

  const rows=allCands.filter(c=>(REB_SEC==='ALL'||c.sector===REB_SEC)&&(REB_LVL==='ALL'||c.drop_level===REB_LVL));
  if(!rows.length){
    h+='<div class="empty">此篩選條件下目前沒有候選標的。</div>';
  } else {
    h+='<div class="pk-wrap"><table class="pk-t" style="min-width:1120px"><tr>'
      +'<th>#</th><th>代號／名稱</th><th>族群</th><th>跌深等級</th>'
      +'<th>收盤／今日漲跌</th><th>距 60 日高</th><th>MA20／MA60 乖離</th>'
      +'<th>20日均成交值<br><small>5日量比</small></th><th>寶塔狀態</th>'
      +'<th>觸發價<br><small>前2日高</small></th><th>狀態標籤</th>'
      +'<th>停損價<br><small>前2日低/-7%</small></th><th>目標價<br><small>月線／0.5回撤</small></th><th>建議倉位</th>'
      +'</tr>';
    rows.forEach((r,idx)=>{
      const pcbTag=r.is_pcb_must?'<span class="reb-pcb-tag">PCB必掃</span>':'';
      const critNote=(!r.meets_criteria)?'<br><small style="color:#94a3b8">'+decEsc(r.criteria_note||'必掃保留')+'</small>':'';
      const vrStyle=(r.vol_ratio_5d>=1.3)?' style="color:#ffd60a;font-weight:800"':'';
      h+='<tr>'
        +'<td>'+(idx+1)+'</td>'
        +'<td><b class="dm-id">'+decEsc(r.id)+'</b> <b>'+decEsc(r.name)+'</b>'+pcbTag+critNote+'</td>'
        +'<td><small>'+decEsc(r.sector)+'</small></td>'
        +'<td>'+rebLvlBadge(r.drop_level)+'</td>'
        +'<td><b>'+rsFmt(r.close)+'</b><br><span class="'+rsChgCls(r.chg_pct)+'"><b>'+rsPct(r.chg_pct)+'</b></span></td>'
        +'<td class="'+rsChgCls(r.drop_60hi_pct)+'"><b>'+rsPct(r.drop_60hi_pct)+'</b><br><small>60高 '+rsFmt(r.hi60)+'</small></td>'
        +'<td><span class="'+rsChgCls(r.bias_ma20_pct)+'">MA20 <b>'+rsPct(r.bias_ma20_pct)+'</b></span><br><small>MA60 '+rsPct(r.bias_ma60_pct)+'</small></td>'
        +'<td><b>'+rsFmt(r.avg_turnover_yi,1)+'億</b><br><small'+vrStyle+'>量比 '+rsFmt(r.vol_ratio_5d,2)+'x</small></td>'
        +'<td><b>'+decEsc(r.tower_status)+'</b></td>'
        +'<td><b style="color:#38bdf8">'+rsFmt(r.trigger_price)+'</b>'+(r.next_trigger_price&&r.next_trigger_price!==r.trigger_price?('<br><small>明 '+rsFmt(r.next_trigger_price)+'</small>'):'')+'</td>'
        +'<td>'+rebStatusBadge(r.status_code, r.status_tag)+'</td>'
        +'<td><b style="color:#fb923c">'+rsFmt(r.stop_loss)+'</b><br><small>前2低 '+rsFmt(r.prev2_low)+'</small></td>'
        +'<td>① <b>'+rsFmt(r.target_1)+'</b><br><small>② '+rsFmt(r.target_2)+'</small></td>'
        +'<td><small>'+decEsc(r.position_advice)+'</small></td>'
        +'</tr>';
    });
    h+='</table></div>';
  }
  h+='<div class="x-note">涵蓋族群：'+decEsc((D.active_themes||[]).join('、'))
    +(D.dynamic_added_themes&&D.dynamic_added_themes.length?('（動態納入近120日曾進 RS 前2：'+decEsc(D.dynamic_added_themes.join('、'))+'）'):'')
    +'｜本通道刻意不套用 RS、20日新高、10MA 翻揚濾網，且不因 RS 弱列為避開或放空。</div>';
  m.innerHTML=h;
}


// ════════ v7.25：🔥 族群同步點火雷達（唯讀 GET /api/ignition-radar；背景掃描不逾時）════════
let IGN=null, IGNBUSY=false, IGNMSG='', IGNPROG=null;
async function loadIgnitionRadar(refresh){
  if(IGNBUSY) return;
  IGNBUSY=true; IGNMSG='喚醒伺服器…'; IGNPROG={stage:'喚醒伺服器…',done:0,total:0};
  if(xtab==='ignition') renderIgnitionRadar();
  try{
    await wakeServer();
    IGNMSG='啟動全市場族群同步點火掃描…';
    if(xtab==='ignition') renderIgnitionRadar();
    for(let i=0;i<36;i++){
      const r=await fetch('/api/ignition-radar'+((refresh&&i===0)?'?refresh=1':''),{signal:AbortSignal.timeout(25000)});
      const j=await r.json();
      if(j && j.status==='running'){
        IGNPROG=j;
        const pct=(j.total>0)?Math.min(100,Math.round(j.done/j.total*100)):0;
        IGNMSG=(j.stage||'背景掃描中…')+(j.total>0?(' ('+j.done+'/'+j.total+'・'+pct+'%)'):'')+(j.elapsed?('｜'+j.elapsed+'s'):'');
        if(xtab==='ignition') renderIgnitionRadar();
        await new Promise(rs=>setTimeout(rs,3000));  // v7.29：輪詢間隔至少 3 秒
        continue;
      }
      IGN=j; break;
    }
  }catch(e){ IGN={ok:false,error:'讀取族群同步點火雷達失敗：'+(e&&e.message||e)}; }
  IGNBUSY=false; IGNMSG='';
  if(xtab==='ignition') renderIgnitionRadar();
}
function renderIgnitionRadar(){
  const m=document.getElementById('main');
  if(!IGN && !IGNBUSY){ loadIgnitionRadar(false); return; }
  let h='<div class="grp-bar"><div class="x-title">🔥 族群同步點火 <span class="rs-badge" style="margin-left:4px">起漲雷達</span></div>'
    +'<button class="scan-btn" onclick="IGN=null;loadIgnitionRadar(true)"'+(IGNBUSY?' disabled':'')+'>'+(IGNBUSY?'掃描中…':'↻ 重新掃描')+'</button></div>';
  if(IGNBUSY || !IGN){
    const P=IGNPROG||{}, pct=(P.total>0)?Math.min(100,Math.round(P.done/P.total*100)):0;
    m.innerHTML=h+'<div class="rs-prog"><div class="rs-prog-t">'+decEsc(IGNMSG||'載入中…')+'</div>'
      +'<div class="rs-prog-bar"><div class="rs-prog-fill" style="width:'+pct+'%"></div></div>'
      +'<div class="rs-prog-sub">'+(P.total>0?('進度 '+pct+'%｜'):'')+'背景掃描全市場（16大細分主題＋官方產業），畫面會自動更新</div></div>';
    return;
  }
  const D=IGN;
  if(!D.ok){
    m.innerHTML=h+'<div class="empty">'+decEsc(D.error||'掃描失敗')+'</div>';
    return;
  }
  h+=snapBanner(D);
  const ths=D.ignited_themes||[];
  h+='<div class="ign-banner">'
    +'<div style="font-size:15px;font-weight:800;color:#f8fafc">🔥 族群同步點火雷達 <span style="font-size:12.5px;font-weight:400;color:#bcd0e4">（資料日 '+decEsc(D.data_date||'—')+'｜全市場 '+rsFmt(D.full_market_count,0)+' 檔｜當日點火股 '+rsFmt(D.total_ignited_stocks,0)+' 檔｜點火族群 <b>'+ths.length+'</b> 個）</span></div>'
    +'<div style="margin-top:6px;font-size:12px;color:#cbd5e1;line-height:1.55">'
    +'📌 個股點火：漲幅 ≥ +3%、量 ≥ 前5日均量 2 倍、收盤站上 10MA、成交值 ≥ 3,000 萬（<b>不要求創 20 日新高</b>）<br>'
    +'📌 族群點火：同族 ≥ 3 檔，或達可交易檔數 30%（且 ≥ 2 檔）｜試單觸發價＝隔日突破當日高｜停損＝當日低與 −7% 取較近｜建議單檔 3～5% 小倉</div>'
    +'</div>';
  if(!ths.length){
    h+='<div class="empty">當日無族群達到同步點火門檻（≥3 檔或 ≥30% 且 ≥2 檔）。</div>';
  } else {
    ths.forEach(t=>{
      const isFirst=!!t.first_day;
      const tagCls=isFirst?'ign-tag-first':(t.streak_days>=2?'ign-tag-streak':'ign-tag-re');
      h+='<div class="ign-card'+(isFirst?' first':'')+'">'
        +'<div class="ign-head">'
          +'<div class="ign-th">'+decEsc(t.theme)+'</div>'
          +'<span class="ign-tag '+tagCls+'">'+decEsc(t.status_tag)+'</span>'
        +'</div>'
        +'<div class="ign-meta">'
          +'<span>點火 <b>'+t.ignited_count+'</b> / '+t.tradable_count+' 檔（<b>'+rsFmt(t.ignited_ratio_pct,1)+'%</b>）</span>'
          +'<span>點火股均漲 <b class="'+rsChgCls(t.avg_chg_pct)+'">'+rsPct(t.avg_chg_pct)+'</b></span>'
          +'<span>規則：'+decEsc(t.trigger_rule||'—')+'</span>'
        +'</div>';
      const top3=t.stocks||t.top3||[];
      if(top3.length){
        h+='<div class="pk-wrap"><table class="pk-t" style="min-width:860px"><tr>'
          +'<th>代號／名稱</th><th>收盤／漲幅</th><th>5日量比<br><small>成交值</small></th>'
          +'<th>距 MA20</th><th>20日高狀態</th>'
          +'<th>隔日觸發價<br><small>當日高</small></th><th>停損價<br><small>當日低/-7%較近</small></th><th>建議小倉</th>'
          +'</tr>';
        top3.forEach(r=>{
          const nh=r.is_new_high_20?'<span style="color:#fb923c;font-weight:700">已創20日高</span>':'<span style="color:#38bdf8">未創高（距 '+rsFmt(r.dist_high20_pct,1)+'%）</span>';
          h+='<tr>'
            +'<td><b class="dm-id">'+decEsc(r.id)+'</b> <b>'+decEsc(r.name)+'</b></td>'
            +'<td><b>'+rsFmt(r.close)+'</b><br><span class="'+rsChgCls(r.chg_pct)+'"><b>'+rsPct(r.chg_pct)+'</b></span></td>'
            +'<td><b style="color:#ffd60a">'+rsFmt(r.vol_ratio_5d,2)+'x</b><br><small>'+rsFmt(r.turnover_yi,2)+'億</small></td>'
            +'<td class="'+rsChgCls(r.dist_ma20_pct)+'"><b>'+rsPct(r.dist_ma20_pct)+'</b></td>'
            +'<td>'+nh+'</td>'
            +'<td><b style="color:#38bdf8">'+rsFmt(r.trigger_price)+'</b></td>'
            +'<td><b style="color:#fb923c">'+rsFmt(r.stop_loss)+'</b></td>'
            +'<td><small>'+decEsc(r.pos_size||'3～5%')+'</small></td>'
            +'</tr>';
        });
        h+='</table></div>';
      }
      h+='</div>';
    });
  }
  if(D.note) h+='<div class="x-note">'+decEsc(D.note)+'</div>';
  m.innerHTML=h;
}

// ════════ v7.25：🚦 布林期貨多空燈（唯讀 GET /api/futures-light；沿用期交所近月日夜盤連續 K 線）════════
let FL_SYM='MTX', FL=null, FLBUSY=false, FLMSG='', FLPROG=null;
function setFlSym(s){ if(FL_SYM===s && FL) return; FL_SYM=s; FL=null; AV=null; AVSESS=''; loadFuturesLight(false); loadAvgLine(false); }
async function loadFuturesLight(refresh){
  if(FLBUSY) return;
  FLBUSY=true; FLMSG='喚醒伺服器…'; FLPROG={stage:'喚醒伺服器…',done:0,total:0};
  if(xtab==='futlight') renderFuturesLight();
  try{
    await wakeServer();
    FLMSG='讀取期交所近月日夜盤連續 K 線…';
    if(xtab==='futlight') renderFuturesLight();
    for(let i=0;i<36;i++){
      const url='/api/futures-light?symbol='+encodeURIComponent(FL_SYM)+((refresh&&i===0)?'&refresh=1':'');
      const r=await fetch(url,{signal:AbortSignal.timeout(25000)});
      const j=await r.json();
      if(j && j.state==='running'){
        FLPROG=j;
        const pct=(j.total>0)?Math.min(100,Math.round(j.done/j.total*100)):0;
        FLMSG=(j.stage||'下載期交所歷史逐筆檔…')+(j.total>0?(' ('+j.done+'/'+j.total+'・'+pct+'%)'):'')+(j.elapsed?('｜'+j.elapsed+'s'):'');
        if(xtab==='futlight') renderFuturesLight();
        await new Promise(rs=>setTimeout(rs,3000));
        continue;
      }
      FL=j; break;
    }
  }catch(e){ FL={ok:false,error:'讀取布林期貨多空燈失敗：'+(e&&e.message||e)}; }
  FLBUSY=false; FLMSG='';
  if(xtab==='futlight') renderFuturesLight();
}
// ════════ v7.30：布林期貨多空燈存成 PDF（純前端，使用目前畫面資料）════════
function flPdfNumOk(x){ return x!=null && x!=='' && typeof x!=='boolean' && isFinite(Number(x)); }
function flPdfClean(s){
  return String(s==null?'':s)
    .replace(/姍姊期貨多空燈/g,'布林期貨多空燈')
    .replace(/姍[姊氏]布林/g,'22T 布林')
    .replace(/姍[姊氏]分時雷達/g,'分時雷達')
    .replace(/姍[姊氏]?/g,'');
}
function flPdfEsc(s){
  return flPdfClean(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;');
}
function flPdfReport(D,A,sessionKey,now){
  now=now||new Date();
  const t=new Date(now.getTime()+8*3600000);
  const p2=n=>String(n).padStart(2,'0');
  const Y=String(t.getUTCFullYear()), M=p2(t.getUTCMonth()+1), DD=p2(t.getUTCDate());
  const HH=p2(t.getUTCHours()), MM=p2(t.getUTCMinutes()), SS=p2(t.getUTCSeconds());
  const short=({MTX:'小台',TMF:'微台',NYF:'0050期貨'})[D.symbol]||D.name||D.symbol||'期貨';
  const title='布林期貨多空燈_'+flPdfClean(short)+'_'+Y+M+DD+'_'+HH+MM;
  const stamp=Y+'-'+M+'-'+DD+' '+HH+':'+MM+':'+SS+'（台北時間）';
  const e=flPdfEsc;
  const dec=(D.decimals!=null)?Number(D.decimals):(D.symbol==='NYF'?2:0);
  const has=flPdfNumOk;
  const f=(x,d)=>has(x)?Number(x).toLocaleString('en-US',{minimumFractionDigits:d==null?dec:d,maximumFractionDigits:d==null?dec:d}):'—';
  const sg=(x,d)=>has(x)?((Number(x)>0?'+':'')+f(x,d)):'—';
  const dir=x=>x?(e(x)+(x==='翻揚'||x==='上揚'?' ↑':(x==='下彎'?' ↓':(x==='走平'?' →':'')))):'—';
  const cls=c=>c==='bull'?'bull':(c==='bear'?'bear':'neutral');
  let label=D.light_label||'';
  if(!label) label=D.light==='bull'?'🔴 波段多頭':(D.light==='bear'?'🟢 波段偏空':'🟡 中性');
  const contract=D.contract?String(D.contract):'';
  const contractText=/^[0-9]{6}$/.test(contract)?(contract.slice(0,4)+' 年 '+Number(contract.slice(4))+' 月'):(contract||'—');

  let h='<header><h1>天天STOCK｜布林期貨多空燈</h1>'
    +'<div class="product"><b>'+e(D.name||short)+'</b>（'+e(D.symbol||'')+'）　合約月份：<b>'+e(contractText)+'</b>'+(D.session?('　'+e(D.session)):'')+'</div>'
    +'<div class="times">最新 K 棒：'+e(D.last_bar||'—')+'（台北時間）　｜　本頁產生時間：'+e(stamp)+'</div>'
    +((D.from_snapshot)?('<div class="snapshot">'+e(D.snapshot_label||('📦 盤後快照，產生時間 '+(D.snapshot_time||D.generated_at||'—')+'（台北時間）'))+'</div>'):'')
    +'</header>';
  h+='<div class="hero '+cls(D.light)+'"><div class="light">'+e(label)+'</div><div class="price"><span>現價</span><b>'+f(D.price)+'</b></div></div>';
  try{  // v7.34：天地單劇本＋精簡支撐壓力地圖（單頁 A4）
    const SR=D&&D.sr_zones;
    if(SR && SR.script && SR.direction){
      const dir=SR.direction, sc=SR.script;
      h+='<section class="decision"><h2>🎯 今日天地單劇本（'+e(dir.bias)+'｜'+e(dir.regime)+'）</h2>';
      if(sc.main) h+='<p class="note first"><b>主劇本：</b>'+e(sc.main.text)+'</p>';
      if(sc.alt) h+='<p class="note"><b>次劇本：</b>'+e(sc.alt.text)+'</p>';
      if(sc.no_trade && sc.no_trade.length) h+='<p class="note small"><b>不做條件：</b>'+e(sc.no_trade.slice(0,3).join('／'))+'</p>';
      const res=(SR.resistance||[]).slice().sort((a,b)=>b.mid-a.mid);
      const sup=(SR.support||[]).slice().sort((a,b)=>b.mid-a.mid);
      const rRk=new Map((SR.resistance||[]).map((z,i)=>[z,i+1]));
      const sRk=new Map((SR.support||[]).map((z,i)=>[z,i+1]));
      const zRow=(z,lbl)=>{
        const rng=(z.low===z.high)?f(z.mid):(f(z.low)+'～'+f(z.high));
        const top2=(z.lines||[]).slice(0,3).map(x=>x.name+' '+f(x.value)).join('、');
        return '<tr><td><b>'+lbl+'</b></td><td><b>'+rng+'</b></td><td>'+Number(z.score).toFixed(1)+'（'+z.families+'系統）</td><td class="left">'+e(top2)+'</td></tr>';
      };
      h+='<table style="margin-top:4px"><colgroup><col style="width:10%"><col style="width:23%"><col style="width:17%"><col style="width:50%"></colgroup>'
        +'<tr><th>關卡</th><th>價位區間</th><th>匯聚強度</th><th>主要組成</th></tr>'
        +res.map(z=>zRow(z,'壓'+(rRk.get(z)||1))).join('')
        +'<tr style="background:#eef6ff"><td><b>現價</b></td><td><b>'+f(SR.price)+'</b></td><td colspan="2" class="left">多空線 '+f(SR.sess_ref)+'　｜　日均線 '+f(SR.sess_avg)+'（'+e(SR.sess_avg_dir||'—')+'）</td></tr>'
        +sup.map(z=>zRow(z,'撐'+(sRk.get(z)||1))).join('')
        +'</table></section>';
    }else{
      const R32=fl32Decision(D,A,sessionKey);
      if(R32 && R32.headline){
        h+='<section class="decision"><h2>🎯 今日操作結論</h2><p class="note first"><b>'+e(R32.headline)+'</b></p>'
          +(R32.lines&&R32.lines.length?('<ul>'+R32.lines.map(x=>'<li>'+e(x)+'</li>').join('')+'</ul>'):'')+'</section>';
      }
    }
  }catch(err32){}
  try{
    const m5p=fl32M5Text(D);
    if(m5p) h+='<p class="note small">'+e(m5p)+'</p>';
  }catch(err32b){}
  if(D.degraded_note) h+='<div class="warn">⚠ '+e(D.degraded_note)+'</div>';
  if(D.live_warning) h+='<div class="warn">'+e(D.live_warning)+'</div>';

  const m=D.m60_trend||{};
  if(D.m60_trend||D.rule_text){
    h+='<section><h2>60 分 240T／120T</h2>';
    if(D.m60_trend){
      h+='<table><colgroup><col style="width:32%"><col style="width:17%"><col style="width:16%"><col style="width:35%"></colgroup>'
        +'<tr><th>均線</th><th>數值</th><th>方向</th><th>現價位置</th></tr>'
        +'<tr><td class="left"><b>60 分 240T</b>（波段確認線）</td><td><b>'+f(m.ma240)+'</b></td><td>'+dir(m.ma240_dir)+'</td><td>現價在其'+e(m.price_vs_240||'—')+(has(m.diff_240)?('（'+sg(m.diff_240)+'）'):'')+'</td></tr>'
        +'<tr><td class="left"><b>60 分 120T</b>（'+e(D.defense_label||'防守/壓力')+'）</td><td><b>'+f(m.ma120)+'</b></td><td>'+dir(m.ma120_dir)+'</td><td>現價在其'+e(m.price_vs_120||'—')+(has(m.diff_120)?('（'+sg(m.diff_120)+'）'):'')+'</td></tr>'
        +'</table>';
    }
    if(D.rule_text) h+='<p class="note"><b>判讀：</b>'+e(D.rule_text)+'</p>';
    h+='</section>';
  }

  const tfs=Array.isArray(D.timeframes)?D.timeframes.filter(Boolean):[];
  if(tfs.length){
    h+='<section><h2>22T 布林（多週期）</h2><table><colgroup><col style="width:17%"><col style="width:15%"><col style="width:15%"><col style="width:15%"><col style="width:19%"><col style="width:19%"></colgroup>'
      +'<tr><th>週期</th><th>上軌</th><th>中軌</th><th>下軌</th><th>價格位置</th><th>中軌方向／開口</th></tr>';
    tfs.forEach(tf=>{
      h+='<tbody class="tf"><tr><td><b>'+e(tf.label||'—')+'</b></td><td>'+f(tf.bb_up)+'</td><td><b>'+f(tf.bb_mid)+'</b></td><td>'+f(tf.bb_lo)+'</td>'
        +'<td>'+e(tf.bb_pos||'—')+'</td><td>'+dir(tf.bb_mid_dir)+(tf.bb_open?('／'+e(tf.bb_open)):'')+'</td></tr>';
      const extra=[];
      if(tf.read) extra.push(e(tf.read));
      if(has(tf.K)||has(tf.D)) extra.push('KD：K '+(has(tf.K)?e(tf.K):'—')+'／D '+(has(tf.D)?e(tf.D):'—'));
      if(tf.tower_state) extra.push('寶塔線：'+e(tf.tower_state));
      if(extra.length) h+='<tr class="sub"><td colspan="6">'+extra.join('　｜　')+'</td></tr>';
      h+='</tbody>';
    });
    h+='</table></section>';
  }

  let S=null;
  if(A && A.ok && A.symbol===D.symbol && A.sessions){
    const pick=(sessionKey && A.sessions[sessionKey])?sessionKey:A.default_session;
    if(A.sessions[pick] && !A.sessions[pick].error) S=A.sessions[pick];
  }
  if(S){
    h+='<section><h2>日均線 vs 多空線 <small>'+e(S.label||'')+'</small></h2>'
      +'<p class="note first"><b>'+e(S.emoji||'')+' '+e(S.state_name||'—')+'</b>'+(S.explain?('　'+e(S.explain)):'')+'</p>'
      +'<table class="grid5"><tr><th>現價</th><th>多空線</th><th>日均線</th><th>本盤最高</th><th>本盤最低</th></tr>'
      +'<tr><td><b>'+f(S.price)+'</b></td><td><b>'+f(S.ref)+'</b></td><td><b>'+f(S.avg,dec+1)+'</b> '+dir(S.avg_dir).replace(/^—$/,'')+'</td>'
      +'<td>'+f(S.high)+(S.high_time?('<br><small>'+e(S.high_time)+'</small>'):'')+'</td><td>'+f(S.low)+(S.low_time?('<br><small>'+e(S.low_time)+'</small>'):'')+'</td></tr></table>';
    let cross='本盤日均線尚未穿越';
    if(S.last_cross){
      cross=(S.last_cross.dir==='down'?'日均線下穿多空線':'日均線上穿多空線')+'：'+e(S.last_cross.time)+'，當時價格 '+f(S.last_cross.price);
    }
    if(S.action) h+='<p class="note"><b>建議：</b>'+e(S.action)+'</p>';
    if(S.approaching) h+='<p class="note warn">⚠ '+e(S.approaching)+'</p>';
    h+='<p class="note small">'+cross+'　｜　最後 1 分K：'+e(S.last_bar||'—')+'（台北時間）'+(S.closed?'｜已收盤':'')+(S.cut_at?('｜回放到 '+e(S.cut_at)):'')+'</p>';
    if(S.contract && D.contract && String(S.contract)!==String(D.contract)) h+='<p class="note warn">⚠ 此盤合約為 '+e(S.contract)+'，與上方合約不同。</p>';
    h+='</section>';
  }

  let J=null, jLabel='';
  if(has(D.ref)&&has(D.high)&&has(D.low)){ J=D; jLabel=D.session||''; }
  else if(has(D.ref)&&has(D.session_high)&&has(D.session_low)){ J={ref:D.ref,high:D.session_high,low:D.session_low}; jLabel=D.session||''; }
  else if(S && has(S.ref)&&has(S.high)&&has(S.low)){ J=S; jLabel=S.label||''; }
  if(J && Number(J.high)>=Number(J.low)){
    const ref=Number(J.ref), hi=Number(J.high), lo=Number(J.low);
    const dist=Math.max(hi-ref,ref-lo);
    h+='<section><h2>江波圖關卡 <small>'+e(jLabel)+'</small></h2><table class="grid5"><tr>'
      +'<th>+1D</th><th>+0.5D</th><th class="mid">多空線</th><th>−0.5D</th><th>−1D</th></tr><tr>'
      +[1,0.5,0,-0.5,-1].map(k=>'<td class="level'+(k===0?' mid':'')+'">'+f(ref+k*dist)+'</td>').join('')
      +'</tr></table><p class="note small">D＝'+f(dist)+'（本盤高點或低點距多空線較遠的距離）｜本盤最高 '+f(hi)+'｜最低 '+f(lo)+'</p>';
    try{
      const J32=fl32Jiangbo(D,S);
      if(J32 && J32.price!=null){
        let pos='現價 '+f(J32.price)+' '+J32.pos;
        if(J32.above) pos+='｜上方最近關卡 '+J32.above.name+' '+f(J32.above.v);
        if(J32.below) pos+='｜下方最近關卡 '+J32.below.name+' '+f(J32.below.v);
        h+='<p class="note small">'+e(pos)+'　｜　一關一關看：到關卡看反應，兩關之間不進場；突破 ±1D 以新極端值重算。</p>';
      }
    }catch(err32c){}
    h+='</section>';
  }

  h+='<footer>'+(D.source?('<div>資料來源：'+e(D.source)+(D.generated_at?('｜資料產生時間 '+e(D.generated_at)+'（台北時間）'):'')+'</div>'):'')
    +'<div class="foot"><b>僅供分析參考，非投資建議</b><span>天天STOCK v7.34</span></div></footer>';

  const css='@page{size:A4 portrait;margin:9mm}'
    +'*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}'
    +'html,body{margin:0;padding:0;background:#fff;color:#111;font-family:"PingFang TC","Noto Sans TC","Noto Sans CJK TC",sans-serif;color-scheme:light}'
    +'body{font-size:11pt;line-height:1.38}'
    +'.sheet{width:192mm;max-width:100%;margin:0 auto;background:#fff}'
    +'h1{font-size:21pt;line-height:1.25;margin:0 0 5px}'
    +'header{border-bottom:2px solid #1e3a5f;padding-bottom:6px}'
    +'.product{font-size:12pt}.times{font-size:9.5pt;color:#333;margin-top:3px}'
    +'.snapshot{display:inline-block;margin-top:4px;padding:2px 7px;background:#e8f1fb;border:1px solid #8bb5df;border-radius:4px;color:#123e6b;font-size:10pt}'
    +'.hero{display:flex;justify-content:space-between;align-items:center;gap:12px;margin:9px 0 0;padding:9px 13px;border:1.5px solid;border-radius:7px}'
    +'.bull{background:#fff0f0;border-color:#d9534f;color:#b91c1c}.bear{background:#edf8f0;border-color:#3c9b57;color:#137333}.neutral{background:#fff9e6;border-color:#c9a227;color:#805b00}'
    +'.light{font-size:25pt;font-weight:800;line-height:1.2}.price{text-align:right;white-space:nowrap;color:#111}.price span{display:block;font-size:10pt;color:#444}.price b{font-size:23pt;line-height:1.1}'
    +'section{margin-top:8px;break-inside:avoid;page-break-inside:avoid}'
    +'h2{font-size:13pt;line-height:1.3;margin:0 0 5px;padding-left:7px;border-left:4px solid #1e3a5f;color:#17365d}'
    +'h2 small{font-size:10pt;font-weight:400;color:#444;margin-left:6px}'
    +'table{width:100%;border-collapse:collapse;table-layout:fixed;text-align:center}'
    +'th,td{border:1px solid #cbd2da;padding:4px 4px;vertical-align:middle;overflow-wrap:anywhere}'
    +'th{background:#edf1f5;color:#222;font-weight:700;font-size:10pt}'
    +'.left{text-align:left;padding-left:7px}.note{margin:4px 0 0}.first{margin:0 0 4px}'
    +'.small,td small{font-size:9pt;color:#444}.warn{color:#8a4b00;font-size:10pt;margin-top:4px}'
    +'.tf{break-inside:avoid;page-break-inside:avoid}.sub td{text-align:left;background:#fafafa;font-size:10pt;padding:3px 7px;border-bottom:1.5px solid #aeb8c4}'
    +'.level{font-size:13pt;font-weight:700}.mid{background:#fff6d6}'
    +'.decision{margin-top:8px;padding:6px 9px;border:1.5px solid #1e3a5f;border-radius:7px;background:#f7fafc}.decision ul{margin:2px 0 0 16px;padding:0;font-size:9pt;line-height:1.28}.decision h2{margin-bottom:3px}'
    +'footer{margin-top:12px;padding-top:6px;border-top:1px solid #aaa;font-size:9pt;color:#444}'
    +'.foot{display:flex;justify-content:space-between;gap:8px;margin-top:2px;font-size:10.5pt;color:#111}'
    +'.tools{max-width:192mm;margin:0 auto 14px;padding:10px 12px;background:#f1f5f9;border:1px solid #cbd5e1;border-radius:7px;font-size:14px;line-height:1.6}'
    +'.tools button{font:inherit;font-weight:700;padding:8px 18px;margin-bottom:5px;border:0;border-radius:18px;background:#1d4ed8;color:#fff;cursor:pointer}'
    +'@media screen{body{padding:14px}}'
    +'@media screen and (max-width:600px){body{padding:9px;font-size:13px}h1{font-size:22px}.light{font-size:25px}.price b{font-size:25px}th{font-size:11px}td{padding:4px 2px}.level{font-size:14px}}'
    +'@media print{html,body{padding:0;margin:0;background:#fff!important}.tools{display:none!important}.sheet{width:192mm;max-width:none;margin:0}.sheet.scaled{zoom:var(--pdf-scale);width:var(--pdf-width)}.hero,header,footer,tr{break-inside:avoid;page-break-inside:avoid}}';

  const html='<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light"><title>'+e(title)+'</title><style>'+css+'</style></head>'
    +'<body><div class="tools"><button type="button" onclick="window.print()">📄 列印／另存為 PDF</button><div>Mac：目的地選「另存為 PDF」。<br>iPhone：分享 → 列印 → 兩指放大預覽 → 分享存檔。</div></div><main class="sheet">'+h+'</main></body></html>';
  return {title:title,html:html};
}
function flPdfFit(w){
  try{
    const doc=w.document, sheet=doc.querySelector('.sheet');
    if(!sheet) return;
    sheet.removeAttribute('style');
    sheet.classList.remove('scaled');
    sheet.style.width='192mm'; sheet.style.maxWidth='none';
    const probe=doc.createElement('div');
    probe.style.cssText='position:absolute;visibility:hidden;width:1px;height:272mm;';
    doc.body.appendChild(probe);
    const limit=probe.getBoundingClientRect().height;
    const height=sheet.getBoundingClientRect().height;
    probe.remove();
    sheet.removeAttribute('style');
    if(limit>0 && height>limit){
      const z=Math.floor(limit/height*1000)/1000;
      sheet.style.setProperty('--pdf-scale',String(z));
      sheet.style.setProperty('--pdf-width',(192/z).toFixed(2)+'mm');
      sheet.classList.add('scaled');
    }
  }catch(err){}
}
function saveFuturesLightPdf(){
  if(FLBUSY || !FL || !FL.ok || FL.state==='running' || (!FL.light && !FL.light_label) || (FL.symbol && FL.symbol!==FL_SYM)){
    alert('多空燈資料尚未載入，請稍候再按'); return;
  }
  let report;
  try{ report=flPdfReport(FL,AV,AVSESS,new Date()); }
  catch(err){ alert('產生 PDF 報告失敗：'+(err&&err.message||err)); return; }
  const write=(w)=>{
    w.document.open(); w.document.write(report.html); w.document.close();
    w.document.title=report.title;
    w.addEventListener('beforeprint',()=>flPdfFit(w));
    flPdfFit(w);
  };
  let w=null;
  try{ w=window.open('','_blank'); }catch(err){ w=null; }
  if(w){
    try{
      write(w);
      w.setTimeout(()=>{ try{ if(!w.closed){ w.focus(); flPdfFit(w); w.print(); } }catch(err){} },350);
      return;
    }catch(err){ try{ w.close(); }catch(e2){} }
  }
  try{
    let old=document.getElementById('fl-pdf-frame');
    if(old) old.remove();
    const frame=document.createElement('iframe');
    frame.id='fl-pdf-frame'; frame.title=report.title;
    frame.style.cssText='position:fixed;left:-10000px;top:0;width:210mm;height:297mm;border:0;';
    document.body.appendChild(frame);
    const fw=frame.contentWindow;
    write(fw);
    const original=document.title;
    document.title=report.title;
    const restore=()=>{ if(document.title===report.title) document.title=original; };
    fw.addEventListener('afterprint',restore);
    setTimeout(()=>{ try{ fw.focus(); flPdfFit(fw); fw.print(); }catch(err){ restore(); alert('無法開啟列印視窗，請允許此網站開啟彈出式視窗後再按一次'); } },350);
  }catch(err){ alert('無法開啟列印視窗，請允許此網站開啟彈出式視窗後再按一次'); }
}


// ════════ v7.32：🎯 今日操作結論 ＋ 江波圖關卡（網頁）＋ 5分 240T ════════
// 全部在前端由已載入的多空燈（FL，含盤後快照）與日均線（AV）資料計算，不新增後端路由；不改任何既有判定。
function fl32Num(x){ return x!=null && x!=='' && typeof x!=='boolean' && isFinite(Number(x)); }
function fl32Tick(sym){ return sym==='NYF'?0.05:1; }
function fl32Round(x,sym){ const t=fl32Tick(sym); return Math.floor(Number(x)/t+0.5)*t; }
function fl32Fmt(x,dec){ return fl32Num(x)?Number(x).toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec}):'—'; }
function fl32Buffer(price,sym,S){
  if(S && fl32Num(S.buffer) && Number(S.buffer)>0) return Number(S.buffer);
  const t=fl32Tick(sym);
  const b=fl32Round(Math.max(Math.abs(Number(price))*0.001,3*t),sym);
  return b>=t?b:t;
}
function fl32Session(D,A,sessionKey){
  if(!(A && A.ok && A.sessions && (!D || !D.symbol || A.symbol===D.symbol))) return null;
  const pick=(sessionKey && A.sessions[sessionKey])?sessionKey:A.default_session;
  const S=A.sessions[pick];
  return (S && !S.error)?S:null;
}
// 江波圖：與 PDF 相同公式。多空線＝該盤參考價；D＝本盤高點或低點距多空線較遠的距離
function fl32Jiangbo(D,S){
  const ok=fl32Num;
  let J=null, label='';
  if(D && ok(D.ref)&&ok(D.high)&&ok(D.low)){ J=D; label=D.session||''; }
  else if(D && ok(D.ref)&&ok(D.session_high)&&ok(D.session_low)){ J={ref:D.ref,high:D.session_high,low:D.session_low}; label=D.session||''; }
  else if(S && ok(S.ref)&&ok(S.high)&&ok(S.low)){ J=S; label=S.label||''; }
  if(!J || Number(J.high)<Number(J.low)) return null;
  const ref=Number(J.ref), hi=Number(J.high), lo=Number(J.low);
  const Dd=Math.max(hi-ref, ref-lo);
  if(!(Dd>0)) return null;
  const price=(S && ok(S.price))?Number(S.price):((D&&ok(D.price))?Number(D.price):null);
  const defs=[[1,'+1D'],[0.5,'+0.5D'],[0,'多空線'],[-0.5,'−0.5D'],[-1,'−1D']];
  const levels=defs.map(([k,name])=>({k:k,name:name,v:ref+k*Dd}));
  const out={ref:ref,high:hi,low:lo,D:Dd,levels:levels,label:label,price:price,above:null,below:null,pos:'',atLevel:null};
  if(price!=null){
    const desc=levels.slice();
    if(price>levels[0].v){ out.above=null; out.below=levels[0]; out.pos='在 +1D 之上（已突破 +1D）'; }
    else if(price<levels[4].v){ out.above=levels[4]; out.below=null; out.pos='在 −1D 之下（已跌破 −1D）'; }
    else{
      for(let i=0;i<desc.length;i++){
        if(desc[i].v>=price) out.above=desc[i];
      }
      for(let i=0;i<desc.length;i++){
        if(desc[i].v<=price){ out.below=desc[i]; break; }
      }
      if(out.above && out.below && out.above===out.below) out.pos='正好在'+out.above.name+' '+'' ;
      else if(out.above && out.below) out.pos='在 '+out.below.name+' 與 '+out.above.name+' 之間';
    }
  }
  return out;
}
function fl32JiangboHtml(D,A,sessionKey){
  const S=fl32Session(D,A,sessionKey);
  const J=fl32Jiangbo(D,S);
  if(!J) return '<div class="grp-bar" style="margin-top:14px"><div class="x-title">🌊 江波圖關卡</div></div><div class="x-note">江波圖需要該盤的多空線、最高與最低，日均線資料載入後顯示。</div>';
  const dec=(D.decimals!=null)?Number(D.decimals):(D.symbol==='NYF'?2:0);
  const f=x=>fl32Fmt(x,dec);
  const buf=fl32Buffer(J.price!=null?J.price:J.ref,D.symbol,S);
  const near=(lv)=>J.price!=null && Math.abs(J.price-lv.v)<=buf;
  const th=J.levels.map(l=>'<th'+(l.k===0?' style="background:#3a3416"':'')+'>'+l.name+'</th>').join('');
  const td=J.levels.map(l=>{
    const tags=[];
    if(J.above===l) tags.push('上方最近');
    if(J.below===l) tags.push('下方最近');
    const hit=near(l);
    return '<td style="font-weight:700;font-size:15px'+(l.k===0?';background:#2a2610':'')+(hit?';outline:2px solid #facc15':'')+'">'+f(l.v)+(tags.length?'<br><small style="color:#fde047;font-weight:400">'+tags.join('／')+'</small>':'')+(hit?'<br><small style="color:#fde047;font-weight:400">現價在此關附近</small>':'')+'</td>';
  }).join('');
  let pos='';
  if(J.price!=null){
    pos='現價 <b>'+f(J.price)+'</b> '+J.pos;
    if(J.above) pos+='｜上方最近關卡 '+J.above.name+' <b>'+f(J.above.v)+'</b>';
    if(J.below) pos+='｜下方最近關卡 '+J.below.name+' <b>'+f(J.below.v)+'</b>';
  }
  return '<div class="grp-bar" style="margin-top:14px"><div class="x-title">🌊 江波圖關卡 <span class="rs-badge" style="margin-left:4px">'+decEsc(J.label)+'</span></div></div>'
    +'<div class="pk-wrap"><table class="pk-t" style="min-width:520px"><tr>'+th+'</tr><tr>'+td+'</tr></table></div>'
    +'<div class="x-note">'+pos+(pos?'<br>':'')+'D＝'+f(J.D)+'（本盤高點或低點距多空線較遠的距離）｜多空線 '+f(J.ref)+'｜本盤最高 '+f(J.high)+'｜最低 '+f(J.low)+'｜關卡附近＝±'+fl32Fmt(buf,D.symbol==='NYF'?2:0)
    +'<br>一關一關看：到關卡看反應，兩關之間不進場；突破 ±1D 以新極端值重算。</div>';
}
function fl32M5Text(D){
  const m=D && D.m5_240;
  if(!m || !fl32Num(m.ma)) return '';
  const dec=(D.decimals!=null)?Number(D.decimals):(D.symbol==='NYF'?2:0);
  const v=fl32Fmt(m.ma,dec);
  if(m.dir==='走平') return '5分 240T（'+v+'）走平：價格常回測這條線';
  return '5分 240T（'+v+'）'+(m.dir||'—')+(m.price_vs?('，現價在其'+m.price_vs):'');
}
function fl32Tf(D,label){
  const arr=(D && Array.isArray(D.timeframes))?D.timeframes:[];
  return arr.find(t=>t && String(t.label||'').indexOf(label)===0) || null;
}
function fl32Swing(side,entry,ma120,f){
  if(ma120==null) return '';
  if(entry==null) return '；波段參考 60分 120T '+f(ma120);
  if(side==='long') return ma120<entry ? ('；波段最後防線 60分 120T '+f(ma120)) : ('；60分 120T '+f(ma120)+' 在進場價上方，不作多單停損');
  if(side==='short') return ma120>entry ? ('；波段最後防線 60分 120T '+f(ma120)) : ('；60分 120T '+f(ma120)+' 在進場價下方，不作空單停損');
  return '；波段參考 60分 120T '+f(ma120);
}

function fl32Detail(D,k){
  const d=D && D.tf_detail && D.tf_detail[k];
  return d||null;
}
function fl32Rules(D,S,J,light,price,buf,sym,f,fp){
  const out=[];
  if(!J) return out;
  const lv={};
  J.levels.forEach(l=>{ lv[String(l.k)]=l.v; });
  const p05=lv['0.5'], p1=lv['1'], m05=lv['-0.5'], m1=lv['-1'];
  const d15=fl32Detail(D,'15'), d5=fl32Detail(D,'5'), d30=fl32Detail(D,'30'), d60=fl32Detail(D,'60');
  const tf15=fl32Tf(D,'15分');
  const up15=(tf15&&fl32Num(tf15.bb_up))?Number(tf15.bb_up):((d15&&fl32Num(d15.bb_up))?Number(d15.bb_up):null);
  const lo15=(tf15&&fl32Num(tf15.bb_lo))?Number(tf15.bb_lo):((d15&&fl32Num(d15.bb_lo))?Number(d15.bb_lo):null);
  const mid15=(d15&&fl32Num(d15.bb_mid))?Number(d15.bb_mid):((tf15&&fl32Num(tf15.bb_mid))?Number(tf15.bb_mid):null);
  const spikeHi=Math.max(J.high, (d15&&fl32Num(d15.high))?Number(d15.high):J.high, (d5&&fl32Num(d5.high))?Number(d5.high):J.high);
  const spikeLo=Math.min(J.low, (d15&&fl32Num(d15.low))?Number(d15.low):J.low, (d5&&fl32Num(d5.low))?Number(d5.low):J.low);

  // R6 / R10 壓力區試單空
  if(p1!=null && price<p1){
    const zlo=(up15!=null)?Math.min(up15,p05):p05;
    const stop=Math.max(p1, spikeHi)+buf;
    const aligned=(light==='bear');
    const size=aligned?'方向一致，可用正常倉位':'逆著燈號，只用小倉（約 1/3 倉）試單';
    let where='';
    if(price>=zlo-buf) where='現價已在壓力區內或附近';
    else where='現價在壓力區下方';
    out.push('壓力區試單空：'+fp(zlo)+'～'+fp(p1)+'（'+where+'）。先掛單在壓力區等，不等跌破才追。'+size+'。停損 '+fp(stop)+'（+1D 上方一個緩衝；上影高點更高時放在上影高點上方）。');
  }else if(p1!=null){
    out.push('壓力區試單空：現價已在 +1D '+fp(p1)+' 之上，壓力區已被突破，不在這裡放空；突破 ±1D 以新極端值重算。');
  }
  // 鏡像支撐區試單多
  if(m1!=null && price>m1){
    const zhi=(lo15!=null)?Math.max(lo15,m05):m05;
    const stop=Math.min(m1, spikeLo)-buf;
    const aligned=(light==='bull');
    const size=aligned?'方向一致，可用正常倉位':'逆著燈號，只用小倉（約 1/3 倉）試單';
    let where=(price<=zhi+buf)?'現價已在支撐區內或附近':'現價在支撐區上方';
    out.push('支撐區試單多：'+fp(m1)+'～'+fp(zhi)+'（'+where+'）。先掛單在支撐區等，不等突破才追。'+size+'。停損 '+fp(stop)+'（−1D 下方一個緩衝；下影低點更低時放在下影低點下方）。');
  }else if(m1!=null){
    out.push('支撐區試單多：現價已在 −1D '+fp(m1)+' 之下，支撐區已被跌破，不在這裡做多；突破 ±1D 以新極端值重算。');
  }

  // R7 上軌下壓／下軌撐起
  const rej=[];
  [['15分',d15],['5分',d5]].forEach(([nm,d])=>{
    if(!d) return;
    if(fl32Num(d.high)&&fl32Num(d.close)&&fl32Num(d.bb_up) && Number(d.high)>Number(d.bb_up) && Number(d.close)<Number(d.bb_up)) rej.push(nm+'（'+d.time+'）高 '+f(d.high)+' 突破上軌 '+f(d.bb_up)+'，收 '+f(d.close)+' 回到上軌下');
    if(fl32Num(d.low)&&fl32Num(d.close)&&fl32Num(d.bb_lo) && Number(d.low)<Number(d.bb_lo) && Number(d.close)>Number(d.bb_lo)) rej.push('撐:'+nm+'（'+d.time+'）低 '+f(d.low)+' 跌破下軌 '+f(d.bb_lo)+'，收 '+f(d.close)+' 回到下軌上');
  });
  const upRej=rej.filter(x=>x.indexOf('撐:')!==0);
  const loRej=rej.filter(x=>x.indexOf('撐:')===0).map(x=>x.slice(2));
  if(upRej.length) out.push('上軌下壓：'+upRej.join('；')+'。空單目標先看 15分中軌'+(mid15!=null?(' '+f(mid15)):'')+'，再看 15分下軌'+(lo15!=null?(' '+f(lo15)):'')+'。');
  if(loRej.length) out.push('下軌撐起：'+loRej.join('；')+'。多單目標先看 15分中軌'+(mid15!=null?(' '+f(mid15)):'')+'，再看 15分上軌'+(up15!=null?(' '+f(up15)):'')+'。');

  // R8 分批
  if(mid15!=null){
    out.push('分批停利：空單之後價格站回 15分中軌 '+f(mid15)+' 先停利；多口時中軌先出一半，其餘看 15分下軌'+(lo15!=null?(' '+f(lo15)):'')+'。多單對稱：價格跌回 15分中軌先停利，其餘看 15分上軌'+(up15!=null?(' '+f(up15)):'')+'。');
  }

  // R9 留單：30／60 下軌開口＝帶寬擴大且下軌下彎
  const openingDown=(d)=>d && d.bw_expanding===true && fl32Num(d.bb_lo) && fl32Num(d.bb_lo_prev) && Number(d.bb_lo)<Number(d.bb_lo_prev);
  const openingUp=(d)=>d && d.bw_expanding===true && fl32Num(d.bb_up) && fl32Num(d.bb_up_prev) && Number(d.bb_up)>Number(d.bb_up_prev);
  if(d30||d60){
    const okS=openingDown(d30)&&openingDown(d60);
    const t30=(d30&&fl32Num(d30.bb_lo))?f(d30.bb_lo):'—', t60=(d60&&fl32Num(d60.bb_lo))?f(d60.bb_lo):'—';
    out.push('留單：只有在壓力區內進場的空單，才考慮留向 30分下軌 '+t30+'、60分下軌 '+t60+'。目前 30分／60分下軌'+(okS?'正在開口（帶寬擴大且下軌下彎），條件符合':'尚未同時開口，不留單拚下軌')+'。');
    const okL=openingUp(d30)&&openingUp(d60);
    const u30=(d30&&fl32Num(d30.bb_up))?f(d30.bb_up):'—', u60=(d60&&fl32Num(d60.bb_up))?f(d60.bb_up):'—';
    out.push('留單（多單）：只有在支撐區內進場的多單，才考慮留向 30分上軌 '+u30+'、60分上軌 '+u60+'。目前 30分／60分上軌'+(okL?'正在開口（帶寬擴大且上軌上揚），條件符合':'尚未同時開口，不留單拚上軌')+'。');
  }

  // R11 換週期
  if(lo15!=null && price<lo15){
    const t30=(d30&&fl32Num(d30.bb_lo))?f(d30.bb_lo):'資料不足', t60=(d60&&fl32Num(d60.bb_lo))?f(d60.bb_lo):'—';
    out.push('換週期：現價已跌破 15分下軌 '+f(lo15)+'，空單下一個目標改看 30分下軌 '+t30+'，再來是 60分下軌 '+t60+'。');
  }
  if(up15!=null && price>up15){
    const t30=(d30&&fl32Num(d30.bb_up))?f(d30.bb_up):'資料不足', t60=(d60&&fl32Num(d60.bb_up))?f(d60.bb_up):'—';
    out.push('換週期（多單）：現價已突破 15分上軌 '+f(up15)+'，多單下一個目標改看 30分上軌 '+t30+'，再來是 60分上軌 '+t60+'。');
  }
  if(!d15 && !d5) out.push('上軌下壓、留單與換週期需要各週期已收完 K 棒的高低價；這份資料沒有（舊盤後快照），按「↻ 重新計算」後才會判斷。');
  return out;
}
function fl32Decision(D,A,sessionKey){
  const sym=(D && D.symbol)||'MTX';
  const dec=(D && D.decimals!=null)?Number(D.decimals):(sym==='NYF'?2:0);
  const nyf=sym==='NYF', unit=nyf?'元':'點';
  const f=x=>fl32Fmt(x,dec);
  const fa=x=>fl32Fmt(x,dec+1);
  const fp=x=>fl32Fmt(fl32Round(x,sym),dec);
  const S=fl32Session(D,A,sessionKey);
  const lines=[];
  const light=(D && D.light)||'neutral';
  const m60=(D && D.m60_trend)||{};
  const lightName=light==='bull'?'🔴 波段多頭':(light==='bear'?'🟢 波段偏空':'🟡 中性');
  if(!S){
    return {ok:false,tone:'neutral',headline:'日均線 vs 多空線資料尚未載入，載入後自動產生今日操作結論。',lines:['① 60分 240T：'+lightName+'。'],jiangbo:null};
  }
  const price=Number(S.price), avg=Number(S.avg), ref=Number(S.ref);
  const buf=fl32Buffer(price,sym,S);
  const stretchPct=Math.abs(price-avg)/price*100;
  const stretch=S.stretch || (stretchPct>=0.6?'乖離大':(stretchPct>=0.2?'乖離正常':'貼近日均線'));
  const st=S.state;
  const sessSide=(st==='bull'||st==='bull_control')?'bull':((st==='bear_below'||st==='bear_control')?'bear':'mixed');
  const sessName=S.state_name||st||'—';
  const closed=!!S.closed;
  const J=fl32Jiangbo(D,S);
  const tf15=fl32Tf(D,'15分'), tf5=fl32Tf(D,'5分');
  const mid15=(tf15 && fl32Num(tf15.bb_mid))?Number(tf15.bb_mid):null;
  const c15=(tf15 && fl32Num(tf15.close))?Number(tf15.close):null;
  const tw5=tf5?(tf5.tower_dir||''):'';
  const tw5s=tf5?(tf5.tower_state||'—'):'資料不足';
  const m5=(D && D.m5_240 && fl32Num(D.m5_240.ma))?D.m5_240:null;
  const ma120=fl32Num(m60.ma120)?Number(m60.ma120):null;
  const ma240=fl32Num(m60.ma240)?Number(m60.ma240):null;

  // 方向
  let side='none', size='', conflict=false;
  if(light==='bull'){
    if(sessSide==='bull'){ side='long'; size='正常倉位'; }
    else { side='none'; conflict=true; size='不開新倉'; }
  }else if(light==='bear'){
    if(sessSide==='bear'){ side='short'; size='正常倉位'; }
    else { side='none'; conflict=true; size='不開新倉'; }
  }else{
    size='倉位減半';
    if(sessSide==='bull') side='long';
    else if(sessSide==='bear') side='short';
    else side='range';
  }
  const sessWord=sessSide==='bull'?'當盤偏多':(sessSide==='bear'?'當盤偏空':'當盤未表態（'+sessName+'）');

  // 江波圖：找關卡
  const lv=J?J.levels.slice().sort((a,b)=>b.v-a.v):[];
  const atLevel=J&&J.price!=null?lv.find(l=>Math.abs(price-l.v)<=buf):null;
  const nextAbove=J?lv.filter(l=>l.v>price+buf).sort((a,b)=>a.v-b.v)[0]||null:null;
  const nextBelow=J?lv.filter(l=>l.v<price-buf).sort((a,b)=>b.v-a.v)[0]||null:null;
  const lvlName=(l)=>l?(l.name+' '+fp(l.v)):'—';
  // 停利目標：從進場關卡往獲利方向的下一關
  const targetFrom=(entry,dir)=>{
    if(!J) return null;
    if(dir==='short'){
      const c=lv.filter(l=>l.v<entry-buf).sort((a,b)=>b.v-a.v)[0];
      if(c) return c;
      return {name:'−1.5D（跌破 −1D 後以新低點重算）',v:J.ref-1.5*J.D};
    }
    const c=lv.filter(l=>l.v>entry+buf).sort((a,b)=>a.v-b.v)[0];
    if(c) return c;
    return {name:'+1.5D（突破 +1D 後以新高點重算）',v:J.ref+1.5*J.D};
  };

  // 5分 240T 走平且距離合理（≤ 價格 0.6%）
  let m5note='';
  if(m5 && m5.dir==='走平'){
    const dist=Math.abs(price-Number(m5.ma));
    m5note='5分 240T（'+f(m5.ma)+'）走平：價格常回測這條線';
    if(dist/price*100<=0.6){
      const nearLv=J?lv.find(l=>Math.abs(Number(m5.ma)-l.v)<=buf):null;
      m5note+='；目前距現價 '+fl32Fmt(dist,nyf?2:0)+' '+unit+(nearLv?('，且與江波圖 '+nearLv.name+' 重疊，可列為'+(side==='short'?'反彈':'拉回')+'進場候選'):'，但它不在江波圖關卡上，只當觀察，不在兩關之間進場');
    }else{
      m5note+='；目前距現價 '+fl32Fmt(dist,nyf?2:0)+' '+unit+'，距離較遠，先不當進場點';
    }
  }

  const timingLong = (mid15!=null && c15!=null && c15>=mid15) && tw5==='多';
  const timingShort = (mid15!=null && c15!=null && c15<mid15) && tw5==='空';
  const t15 = mid15!=null?('15分'+(c15!=null && c15>=mid15?'在中軌 '+f(mid15)+' 之上':'在中軌 '+f(mid15)+' 之下')):'15分中軌資料不足';
  const t5 = '5分寶塔 '+tw5s;

  let headline='';
  const pre=closed?'本盤已收盤，以下為下一盤參考：':'';

  if(side==='short'){
    const stretched = stretch==='乖離大' && price<avg;
    let entry=null, entryTxt='';
    if(J){
      if(stretched){
        entry = (price<avg) ? (lv.filter(l=>l.v>price+buf).sort((a,b)=>a.v-b.v)[0]||null) : null;
        // 反彈目標：上方最近關卡；若日均線附近有關卡且更高，仍先看第一關（一關一關）
        entryTxt='不追空：等反彈到上方最近關卡 '+lvlName(entry)+' 附近（±'+fp(buf)+'）站不回、再度轉弱才空';
      }else if(atLevel && price>=avg-buf*3){
        entry=atLevel;
        entryTxt='現價在江波圖 '+lvlName(atLevel)+' 附近，若此關站不回可考慮空單';
      }else{
        entry=nextAbove;
        entryTxt='現價在兩關之間，不進場；等反彈到上方最近關卡 '+lvlName(entry)+' 附近（±'+fp(buf)+'）站不回才空';
      }
    }else{
      entryTxt='等反彈到日均線 '+fa(avg)+' 附近站不回才空';
    }
    const stop = avg+buf;
    const tg = entry?targetFrom(entry.v,'short'):(J?targetFrom(price,'short'):null);
    headline=pre+lightName+'＋'+sessWord+' → 只空反彈，'+size+'。'+(stretched?'乖離大，現在不追空。':'');
    lines.push('方向／倉位：'+lightName+'，'+sessWord+'，'+size+'；只做空反彈；支撐區試單多仍可用小倉（約 1/3 倉）。');
    lines.push('進場區：'+entryTxt+'。確認：'+t15+'，且 '+t5+(timingShort?'（目前符合）':'（目前未全部符合，等條件到齊）')+'。日均線 '+fa(avg)+'。');
    lines.push('停損：空單硬停損 '+fp(stop)+'（日均線上方 '+fp(buf)+' '+unit+'）'+fl32Swing(side, (typeof entry!=='undefined' && entry)?entry.v:null, ma120, f)+'。');
    lines.push('停利（分批）：'+(tg?('到下一關 '+tg.name+' '+fp(tg.v)+' 先出一半'):'到下一個江波圖關卡先出一半')+'，剩下的以 15分中軌'+(mid15!=null?(' '+f(mid15)):'')+' 當移動停損。');
    const dont=[];
    if(stretched) dont.push('乖離大（'+stretchPct.toFixed(2)+'%）不追空');
    dont.push('兩關之間不進場');
    dont.push('價格站回日均線 '+fa(avg)+' 且日均線翻揚，或收復多空線 '+f(ref)+'，就不放空');
    lines.push('什麼情況不做：'+dont.join('；')+'。');
  }else if(side==='long'){
    const stretched = stretch==='乖離大' && price>avg;
    let entry=null, entryTxt='';
    if(J){
      if(stretched){
        entry=lv.filter(l=>l.v<price-buf).sort((a,b)=>b.v-a.v)[0]||null;
        entryTxt='不追多：等拉回到下方最近關卡 '+lvlName(entry)+' 附近（±'+fp(buf)+'）守住、再度轉強才買';
      }else if(atLevel){
        entry=atLevel;
        entryTxt='現價在江波圖 '+lvlName(atLevel)+' 附近，若此關守住可考慮多單';
      }else{
        entry=nextBelow;
        entryTxt='現價在兩關之間，不進場；等拉回到下方最近關卡 '+lvlName(entry)+' 附近（±'+fp(buf)+'）守住才買';
      }
    }else{
      entryTxt='等拉回到日均線 '+fa(avg)+' 附近守住才買';
    }
    const stop=avg-buf;
    const tg=entry?targetFrom(entry.v,'long'):(J?targetFrom(price,'long'):null);
    headline=pre+lightName+'＋'+sessWord+' → 只做多、拉回買，'+size+'。'+(stretched?'乖離大，現在不追多。':'');
    lines.push('方向／倉位：'+lightName+'，'+sessWord+'，'+size+'；只做多拉回；壓力區試單空仍可用小倉（約 1/3 倉）。');
    lines.push('進場區：'+entryTxt+'。確認：'+t15+'，且 '+t5+(timingLong?'（目前符合）':'（目前未全部符合，等 15分站回中軌且 5分寶塔翻紅）')+'。日均線 '+fa(avg)+'。');
    lines.push('停損：多單硬停損 '+fp(stop)+'（日均線下方 '+fp(buf)+' '+unit+'）'+fl32Swing(side, (typeof entry!=='undefined' && entry)?entry.v:null, ma120, f)+'。');
    lines.push('停利（分批）：'+(tg?('到上一關 '+tg.name+' '+fp(tg.v)+' 先出一半'):'到上一個江波圖關卡先出一半')+'，剩下的以 15分中軌'+(mid15!=null?(' '+f(mid15)):'')+' 當移動停損。');
    const dont=[];
    if(stretched) dont.push('乖離大（'+stretchPct.toFixed(2)+'%）不追多');
    dont.push('兩關之間不進場');
    dont.push('價格跌破日均線 '+fa(avg)+' 且日均線下彎，就不做多');
    lines.push('什麼情況不做：'+dont.join('；')+'。');
  }else if(side==='range'){
    headline=pre+lightName+'＋'+sessWord+' → 倉位減半，只在 60分 120T'+(ma120!=null?(' '+f(ma120)):'')+' 與 240T'+(ma240!=null?(' '+f(ma240)):'')+' 附近做來回，而且只在江波圖關卡上進出。';
    lines.push('方向／倉位：燈號中性，當盤也未表態，倉位減半。');
    lines.push('進場區：靠近 120T／240T，且同時位於江波圖關卡 ±'+fp(buf)+' 內才考慮；兩關之間不進場。');
    lines.push('停損：以日均線 '+fa(avg)+' 外側 '+fp(buf)+' '+unit+' 為硬停損'+(ma120!=null?('；60分 120T '+f(ma120)+' 為最後防線'):'')+'。');
    lines.push('停利（分批）：到下一個江波圖關卡先出一半，其餘以 15分中軌移動停損。');
    lines.push('什麼情況不做：方向不確定就不進單；乖離大不追。');
  }else{
    // conflict
    let wait='';
    if(light==='bull'){
      wait='大方向多頭，但'+sessWord+'，不開新多；等價格站回日均線 '+fa(avg)+(sessSide==='mixed'?'':' 且日均線翻揚')+'，並回到江波圖關卡附近，再評估做多。壓力區試單空仍可用小倉（約 1/3 倉）逆勢做，不必等 240T 下彎或跌破多空線。';
    }else{
      wait='大方向偏空，但'+sessWord+'，不開新空；等價格跌回日均線 '+fa(avg)+' 下方，並回到江波圖關卡附近，再評估放空。支撐區試單多仍可用小倉（約 1/3 倉）逆勢做，不必等 240T 翻揚或站上多空線。';
    }
    headline=pre+lightName+'＋'+sessWord+' → 方向不一致，不開新倉。'+wait;
    lines.push('方向／倉位：'+lightName+'，'+sessWord+'，兩者不一致，不開新倉。');
    if(J){
      const nearAvg=lv.slice().sort((a,b)=>Math.abs(a.v-avg)-Math.abs(b.v-avg))[0];
      if(nearAvg) wait+=' 日均線附近最近的江波圖關卡是 '+lvlName(nearAvg)+'（±'+fp(buf)+'）。';
    }
    lines.push('進場區：'+wait);
    if(J) lines.push('江波圖位置：現價 '+f(price)+' '+J.pos+'。上方最近 '+lvlName(J.above)+'，下方最近 '+lvlName(J.below)+'。兩關之間不進場。');
    lines.push('停損：若之後依條件進場，硬停損放日均線外側 '+fp(buf)+' '+unit+'（多方 '+fp(avg-buf)+'／空方 '+fp(avg+buf)+'）'+fl32Swing(side, (typeof entry!=='undefined' && entry)?entry.v:null, ma120, f)+'。');
    lines.push('停利（分批）：到下一個江波圖關卡先出一半，剩下的以 15分中軌'+(mid15!=null?(' '+f(mid15)):'')+' 當移動停損。');
    const dont=['方向不一致時不開新倉','兩關之間不進場'];
    if(stretch==='乖離大') dont.push('乖離大（'+stretchPct.toFixed(2)+'%），不追價');
    if(light==='bull') dont.push('燈號偏多不等於不能放空：壓力區試單空可用小倉，正常倉位才要求方向一致');
    if(light==='bear') dont.push('燈號偏空不等於不能做多：支撐區試單多可用小倉，正常倉位才要求方向一致');
    lines.push('什麼情況不做：'+dont.join('；')+'。');
  }
  if(m5note) lines.push(m5note+'。');
  if(side!=='long' && side!=='short') lines.push('時機參考：'+t15+'；'+t5+'。做多要 15分不在中軌下且 5分寶塔紅；做空要 15分在中軌下且 5分寶塔黑。');
  let tone='neutral';
  if(side==='long') tone='bull';
  else if(side==='short') tone='bear';
  else tone='wait';
  try{ fl32Rules(D,S,J,light,price,buf,sym,f,fp).forEach(x=>lines.push(x)); }catch(errR){}
  return {ok:true,tone:tone,headline:headline,lines:lines,jiangbo:J,side:side,stretch:stretch};
}
function fl34LadderHtml(D, SR){
  if(!SR) return '';
  const dec=(D&&D.decimals!=null)?Number(D.decimals):(D&&D.symbol==='NYF'?2:0);
  const f=x=>fl32Fmt(x,dec);
  const res=(SR.resistance||[]).slice().sort((a,b)=>b.mid-a.mid);
  const sup=(SR.support||[]).slice().sort((a,b)=>b.mid-a.mid);
  const all=res.concat(sup);
  const maxScore=Math.max(10, ...all.map(z=>Number(z.score)||0));
  const famZh={jiangbo:'江波',golden:'黃金',golden_major:'大波段黃金',pivot:'前波高低',bb:'22T布林',ma:'均線',round:'整數'};
  const row=(z,isRes,rankIdx)=>{
    const cls=isRes?'res':'sup';
    const tag=(isRes?'壓':'撐')+rankIdx;
    const rng=(z.low===z.high)?f(z.mid):(f(z.low)+'～'+f(z.high));
    const dist=(z.dist>=0?'+':'')+f(z.dist);
    const pct=Math.min(100,Math.max(12,Math.round((Number(z.score)||0)/maxScore*100)));
    const lines=(z.lines||[]).map(ln=>'<span class="sr-chip">'+decEsc(ln.name)+' <b>'+f(ln.value)+'</b> <small style="color:#94a3b8">['+(famZh[ln.family]||ln.family)+']</small></span>').join('');
    return '<details class="sr-zone '+cls+'"><summary>'
      +'<span class="sr-ztag '+cls+'">'+tag+'</span>'
      +'<span class="sr-zrange">'+rng+'</span>'
      +'<span class="sr-zdist">'+dist+'</span>'
      +'<span class="sr-bar"><span class="sr-bar-fill '+cls+'" style="width:'+pct+'%"></span></span>'
      +'<span class="sr-zscore">'+Number(z.score).toFixed(1)+'分｜'+z.families+'系統</span>'
      +'</summary><div class="sr-zlines">'+(lines||'<span>無明細</span>')+'</div></details>';
  };
  // Preserve strength rank (1=strongest) while displaying in vertical price order
  const rRank=new Map((SR.resistance||[]).map((z,i)=>[z,i+1]));
  const sRank=new Map((SR.support||[]).map((z,i)=>[z,i+1]));
  let h='<div class="sr-ladder"><div class="sr-ladder-h">'
    +'<div style="font-size:14px;font-weight:800;color:#f8fafc">🗺️ 支撐壓力地圖 <span class="rs-badge" style="margin-left:4px">多系統匯聚・點各區展開明細</span></div>'
    +'<div style="font-size:11.5px;color:#94a3b8">容差 ±'+f(SR.tol)+'｜越長越強</div></div>';
  res.forEach(z=>{ h+=row(z,true,rRank.get(z)||1); });
  h+='<div class="sr-now"><span>▶ 現價 '+f(SR.price)+'</span>'
    +'<span style="font-size:12px;font-weight:600;color:#bae6fd">多空線 '+f(SR.sess_ref)+'｜日均線 '+f(SR.sess_avg)+'（'+decEsc(SR.sess_avg_dir||'—')+'）</span></div>';
  sup.forEach(z=>{ h+=row(z,false,sRank.get(z)||1); });
  Object.keys(SR.golden||{}).forEach(k=>{
    const g=SR.golden[k];
    if(g&&g.reference_only&&g.levels){
      h+='<div class="x-note sr-unadj" style="margin-top:8px;line-height:1.6"><b>'+decEsc(k)+'（未回補轉倉價差）</b>：'+f(g.dir==='下跌段'?g.high:g.low)+' → '+f(g.dir==='下跌段'?g.low:g.high)
        +'｜由低點量 0.382：<b>'+f(g.levels['0.382'])+'</b>、0.5：<b>'+f(g.levels['0.5'])+'</b>、0.618：<b>'+f(g.levels['0.618'])+'</b>'
        +'<br>僅供對照近月連續圖，不列入上方區間計分與天地單劇本。</div>';
    }
  });
  h+='</div>';
  return h;
}
function fl32DecisionHtml(D,A,sessionKey){
  let R=null;
  try{ R=fl32Decision(D,A,sessionKey); }catch(err){ R=null; }
  const SR=D&&D.sr_zones;
  if(SR && SR.script && SR.direction){
    const dir=SR.direction, sc=SR.script;
    const bg=dir.bias==='偏多'?'bull':(dir.bias==='偏空'?'bear':'neutral');
    const bCls=dir.bias==='偏多'?'bull':(dir.bias==='偏空'?'bear':'range');
    let h='<div class="fl-banner '+bg+'" style="margin-top:8px">'
      +'<div class="fl-title">🎯 今日天地單劇本（方向判斷）</div>'
      +'<div class="sr-tags">'
      +'<span class="sr-tag '+bCls+'">方向：'+decEsc(dir.bias)+'</span>'
      +'<span class="sr-tag trend">盤型：'+decEsc(dir.regime)+(dir.regime==='盤整盤'?'（適合天地單）':'（逆勢減倉）')+'</span>'
      +(dir.price_zone_pos?'<span class="sr-tag">'+decEsc(dir.price_zone_pos)+'</span>':'')
      +(dir.upper_press?'<span class="sr-tag bear">⚠ 15分上軌下壓</span>':'')
      +(dir.lower_hold?'<span class="sr-tag bull">⚡ 15分下軌撐起</span>':'')
      +'</div>';
    if(dir.reasons && dir.reasons.length){
      h+='<div style="font-size:12.5px;color:#cbd5e1;margin-top:2px">依據：'+dir.reasons.map(x=>decEsc(x)).join('；')+'</div>';
    }
    h+='<div class="sr-grid">';
    if(sc.main){
      h+='<div class="sr-card main"><div class="sr-card-h">★ '+decEsc(sc.main.label||'主劇本')+'</div><div class="sr-card-b">'+decEsc(sc.main.text)+'</div></div>';
    }
    if(sc.alt){
      h+='<div class="sr-card"><div class="sr-card-h">◇ '+decEsc(sc.alt.label||'次劇本')+'</div><div class="sr-card-b">'+decEsc(sc.alt.text)+'</div></div>';
    }
    h+='</div>';
    if(sc.no_trade && sc.no_trade.length){
      h+='<div class="sr-notrade"><b>🚫 不做條件：</b>'+sc.no_trade.map(x=>decEsc(x)).join('　｜　')+'</div>';
    }
    if(R && R.lines && R.lines.length){
      h+='<details style="margin-top:8px"><summary style="cursor:pointer;font-size:12px;color:#93c5fd">展開四層進出場細項檢核（日均線／江波圖／22T布林）</summary>'
        +'<ul style="margin:6px 0 0 18px;padding:0;line-height:1.5;font-size:12.5px;color:#dbeafe">'+R.lines.map(x=>'<li>'+decEsc(x)+'</li>').join('')+'</ul></details>';
    }
    h+='<div class="fl-kv-s" style="margin-top:6px">整合多週期江波圖、三尺度黃金切割、前波高低點、22T布林與 60分 240T/120T。僅供操作參考。</div></div>';
    h+=fl34LadderHtml(D, SR);
    return h;
  }
  if(!R) return '<div class="empty">今日操作結論計算失敗</div>';
  const bg=R.tone==='bull'?'bull':(R.tone==='bear'?'bear':'neutral');
  let h='<div class="fl-banner '+bg+'" style="margin-top:8px"><div class="fl-title">🎯 今日操作結論</div>'
    +'<div class="fl-rule" style="font-size:15px;font-weight:700;margin-top:4px">'+decEsc(R.headline)+'</div>';
  if(R.lines && R.lines.length){
    h+='<ul style="margin:6px 0 0 18px;padding:0;line-height:1.55">'+R.lines.map(x=>'<li>'+decEsc(x)+'</li>').join('')+'</ul>';
  }
  h+='<div class="fl-kv-s" style="margin-top:6px">提示：目前顯示為舊版快照，按右上角「↻ 重新計算」即可載入 v7.34 支撐壓力地圖與天地單劇本。</div></div>';
  return h;
}

function renderFuturesLight(){
  const m=document.getElementById('main');
  if(!FL && !FLBUSY){ loadFuturesLight(false); return; }
  let h='<div class="grp-bar fl-head" style="flex-wrap:wrap"><div class="x-title">🚦 布林期貨多空燈 <span class="rs-badge" style="margin-left:4px">60分 240T／120T</span></div>'
    +'<button class="scan-btn" onclick="FL=null;loadFuturesLight(true)"'+(FLBUSY?' disabled':'')+'>'+(FLBUSY?'更新中…':'↻ 重新計算')+'</button><button type="button" class="scan-btn fl-pdf-btn" style="white-space:nowrap;background:#f8fafc;color:#0f172a" onclick="saveFuturesLightPdf()">📄 存成 PDF</button></div>';
  h+='<div class="fl-sym-bar">'
    +[['MTX','小台近全（台指期）'],['TMF','微台近全'],['NYF','0050期近全']].map(([k,l])=>
      '<button class="fl-sym-btn'+(FL_SYM===k?' on':'')+'" onclick="setFlSym(\\''+k+'\\')">'+l+'</button>'
    ).join('')
    +'</div>';
  if(FL && FL.ok && FL.state!=='running' && (FL.light || FL.light_label)){
    h+=fl32DecisionHtml(FL, AV, AVSESS);  // v7.32
  }
  if(FLBUSY || !FL){
    const P=FLPROG||{}, pct=(P.total>0)?Math.min(100,Math.round(P.done/P.total*100)):0;
    m.innerHTML=h+'<div class="rs-prog"><div class="rs-prog-t">'+decEsc(FLMSG||'載入中…')+'</div>'
      +'<div class="rs-prog-bar"><div class="rs-prog-fill" style="width:'+pct+'%"></div></div>'
      +'<div class="rs-prog-sub">首次建置會背景下載期交所近月日夜盤逐筆檔，畫面自動更新，不逾時</div></div>';
    return;
  }
  const D=FL;
  if(!D.ok){
    m.innerHTML=h+'<div class="empty">'+decEsc(D.error||'計算失敗')+'</div>';
    return;
  }
  h+=snapBanner(D);
  const dec=(D.decimals!=null)?D.decimals:0;
  const fnum=(x)=> (x==null||isNaN(x))?'—':Number(x).toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec});
  const m60=D.m60_trend||{};
  const cls=D.light==='bull'?'bull':(D.light==='bear'?'bear':'neutral');
  h+='<div class="fl-banner '+cls+'">'
    +'<div class="fl-title">'+decEsc(D.light_label||'—')+' <span style="font-size:13px;font-weight:400;color:#cbd5e1">（'+decEsc(D.name||D.symbol)+' 現價 '+fnum(D.price)+'｜'+decEsc(D.session||'')+'｜最新 K 棒 '+decEsc(D.last_bar||'—')+'）</span></div>'
    +'<div class="fl-rule">'+decEsc(D.rule_text||'')+'</div>'
    +(D.degraded_note?'<div style="margin-top:6px;font-size:12px;color:#fde047">⚠ '+decEsc(D.degraded_note)+'</div>':'')
    +(D.live_warning?'<div style="margin-top:4px;font-size:12px;color:#fde047">'+decEsc(D.live_warning)+'</div>':'')
    +'</div>';

  h+='<div class="fl-kv-grid">'
    +'<div class="fl-kv"><div class="fl-kv-l">60分 240T（波段確認線）</div>'
      +'<div class="fl-kv-v">'+fnum(m60.ma240)+' '+sirSlope(m60.ma240_dir)+'</div>'
      +'<div class="fl-kv-s">對照前5根：'+(m60.ma240_diff5!=null?((m60.ma240_diff5>=0?'+':'')+fnum(m60.ma240_diff5)+' 點'):'—')+'｜現價在其<b>'+decEsc(m60.price_vs_240||'—')+'</b>'+(m60.diff_240!=null?('（'+(m60.diff_240>=0?'+':'')+fnum(m60.diff_240)+'）'):'')+'</div></div>'
    +'<div class="fl-kv"><div class="fl-kv-l">60分 120T（'+decEsc(D.defense_label||'防守/壓力')+'）</div>'
      +'<div class="fl-kv-v">'+fnum(m60.ma120)+' '+sirSlope(m60.ma120_dir)+'</div>'
      +'<div class="fl-kv-s">現價在其<b>'+decEsc(m60.price_vs_120||'—')+'</b>'+(m60.diff_120!=null?('（'+(m60.diff_120>=0?'+':'')+fnum(m60.diff_120)+' 點）'):'')+'</div></div>'
    +'<div class="fl-kv"><div class="fl-kv-l">60分 K 樣本數</div>'
      +'<div class="fl-kv-v">'+(m60.bars_60m||0)+' 根</div>'
      +'<div class="fl-kv-s">合約 '+decEsc(D.contract||'近月連續')+'｜5分K '+(D.bars_5m||0)+' 根</div></div>'
    +'</div>';

  const tfs=D.timeframes||[];
  if(tfs.length){
    h+='<div class="pk-wrap"><table class="pk-t" style="min-width:920px"><tr>'
      +'<th>週期</th><th>現價／位置</th><th>22T 布林（上／中／下）</th><th>中軌方向／開口</th>'
      +'<th>KD (9/3/3)</th><th>TOWER 寶塔線</th><th>一行判讀</th>'
      +'</tr>';
    tfs.forEach(tf=>{
      const tColor=tf.tower_dir==='多'?'#ff6b6b':(tf.tower_dir==='空'?'#30d158':'#9fb6cc');
      h+='<tr>'
        +'<td><b>'+decEsc(tf.label)+'</b><br><small>'+decEsc(tf.last_bar||'')+'</small></td>'
        +'<td><b>'+fnum(tf.close)+'</b><br><small>'+decEsc(tf.bb_pos||'—')+(tf.pctB!=null?(' ('+tf.pctB+'%)'):'')+'</small></td>'
        +'<td>上 '+fnum(tf.bb_up)+'<br><b>中 '+fnum(tf.bb_mid)+'</b><br>下 '+fnum(tf.bb_lo)+'</td>'
        +'<td>'+sirSlope(tf.bb_mid_dir)+'<br><small>'+decEsc(tf.bb_open||'—')+(tf.bb_bw_pct!=null?(' ('+tf.bb_bw_pct+'%)'):'')+'</small></td>'
        +'<td>K <b>'+(tf.K!=null?tf.K:'—')+'</b> / D '+(tf.D!=null?tf.D:'—')+'<br><small>'+decEsc(tf.kd_state||'')+'</small></td>'
        +'<td><b style="color:'+tColor+'">'+decEsc(tf.tower_state||'—')+'</b><br><small>前2高 '+fnum(tf.tower_hi2)+'／低 '+fnum(tf.tower_lo2)+'</small></td>'
        +'<td style="text-align:left;max-width:260px">'+decEsc(tf.read||'—')+'</td>'
        +'</tr>';
    });
    h+='</table></div>';
  }
  const m5t=fl32M5Text(D);
  if(m5t) h+='<div class="x-note">'+decEsc(m5t)+'</div>';
  h+='<div class="x-note">資料來源：'+decEsc(D.source||'期交所逐筆檔＋即時1分K')+'｜產生時間：'+decEsc(D.generated_at||'—')+'</div>';
  h+=fl32JiangboHtml(D, AV, AVSESS);  // v7.32
  h+=renderAvgLine();  // v7.27：日均線 vs 多空線（獨立一列）
  m.innerHTML=h;
}

// ════════ v7.27：「日均線 vs 多空線」（唯讀 GET /api/futures-avgline；獨立一列顯示在布林期貨多空燈內）════════
let AV=null, AVBUSY=false, AVKEY='', AVSESS='', AVTIMER=null;
function setAvSess(k){ AVSESS=k; if(xtab==='futlight') renderFuturesLight(); }
async function loadAvgLine(refresh){
  const key=FL_SYM;
  if(AVBUSY && AVKEY===key && !refresh) return;
  AVBUSY=true; AVKEY=key;
  if(AVTIMER){ clearTimeout(AVTIMER); AVTIMER=null; }
  try{
    for(let i=0;i<40;i++){
      const url='/api/futures-avgline?symbol='+encodeURIComponent(key)+((refresh&&i===0)?'&refresh=1':'');
      const r=await fetch(url,{signal:AbortSignal.timeout(20000)});
      const j=await r.json();
      if(AVKEY!==key) return;
      if(j && j.state==='running'){
        if(!AV || AV.symbol!==key) AV={state:'running',symbol:key};
        if(xtab==='futlight') renderFuturesLight();
        await new Promise(rs=>setTimeout(rs,4000));  // v7.29：輪詢間隔至少 3 秒
        continue;
      }
      AV=j; break;
    }
  }catch(e){ AV={ok:false,state:'error',symbol:key,error:'讀取日均線失敗：'+(e&&e.message||e)}; }
  if(AVKEY!==key) return;
  AVBUSY=false;
  if(xtab==='futlight') renderFuturesLight();
  if(AV && AV.updating){ AVTIMER=setTimeout(()=>{ if(xtab==='futlight') loadAvgLine(false); },4000); }
  else if(!AVSESS || true){ AVTIMER=setTimeout(()=>{ if(xtab==='futlight' && AVKEY===FL_SYM) loadAvgLine(false); },60000); }
}
function avChart(S,dec){
  const pts=S.chart||[]; if(pts.length<2) return '';
  const W=720,H=220,L=58,R=10,T=10,B=24;
  const ref=Number(S.ref);
  let lo=Math.min(ref,...pts.map(p=>Math.min(p.c,p.a))), hi=Math.max(ref,...pts.map(p=>Math.max(p.c,p.a)));
  const pad=(hi-lo)*0.06||1; lo-=pad; hi+=pad;
  const X=(i)=>L+(W-L-R)*i/(pts.length-1);
  const Y=(v)=>T+(H-T-B)*(hi-v)/(hi-lo);
  const path=(k)=>pts.map((p,i)=>(i?'L':'M')+X(i).toFixed(1)+' '+Y(p[k]).toFixed(1)).join(' ');
  let g='';
  for(let k=0;k<=4;k++){ const v=lo+(hi-lo)*k/4; const y=Y(v); g+='<line x1="'+L+'" x2="'+(W-R)+'" y1="'+y.toFixed(1)+'" y2="'+y.toFixed(1)+'" stroke="#1e3350"/>'
    +'<text x="'+(L-4)+'" y="'+(y+4).toFixed(1)+'" fill="#9fb6cc" font-size="11" text-anchor="end">'+v.toFixed(dec)+'</text>'; }
  const step=Math.max(1,Math.round(pts.length/7));
  for(let i=0;i<pts.length;i+=step){ g+='<text x="'+X(i).toFixed(1)+'" y="'+(H-6)+'" fill="#9fb6cc" font-size="11" text-anchor="middle">'+pts[i].t+'</text>'; }
  (S.crosses||[]).forEach(x=>{
    if(x.dir!=='up'&&x.dir!=='down') return;
    const idx=pts.findIndex(p=>p.t===String(x.time).slice(6));
    if(idx<0) return;
    g+='<circle cx="'+X(idx).toFixed(1)+'" cy="'+Y(ref).toFixed(1)+'" r="5" fill="'+(x.dir==='down'?'#22c55e':'#ef4444')+'" stroke="#fff" stroke-width="1"/>'
      +'<text x="'+X(idx).toFixed(1)+'" y="'+(Y(ref)-9).toFixed(1)+'" fill="#fde047" font-size="11" text-anchor="middle">'+x.time.slice(6)+(x.dir==='down'?' 下穿':' 上穿')+'</text>';
  });
  const yr=Y(ref).toFixed(1);
  return '<svg viewBox="0 0 '+W+' '+H+'" style="width:100%;height:auto;background:#0b1626;border-radius:8px;margin-top:8px">'+g
    +'<line x1="'+L+'" x2="'+(W-R)+'" y1="'+yr+'" y2="'+yr+'" stroke="#facc15" stroke-width="1.6" stroke-dasharray="6 4"/>'
    +'<text x="'+(W-R-2)+'" y="'+(Number(yr)-4)+'" fill="#facc15" font-size="11" text-anchor="end">多空線 '+ref.toFixed(dec)+'</text>'
    +'<path d="'+path('c')+'" fill="none" stroke="#e5eefb" stroke-width="1.4"/>'
    +'<path d="'+path('a')+'" fill="none" stroke="#38bdf8" stroke-width="2"/>'
    +'</svg>'
    +'<div style="font-size:12px;color:#cbd5e1;margin-top:2px"><span style="color:#e5eefb">━</span> 價格（1分K收盤）　<span style="color:#38bdf8">━</span> 日均線　<span style="color:#facc15">┄</span> 多空線（平盤）</div>';
}
function renderAvgLine(){
  if(!AV || AV.symbol!==FL_SYM){ if(!AVBUSY) loadAvgLine(false); }
  let h='<div class="grp-bar" style="margin-top:14px"><div class="x-title">📏 日均線 vs 多空線 <span class="rs-badge" style="margin-left:4px">v7.27 盤中成本線</span></div>'
    +'<button class="scan-btn" onclick="loadAvgLine(true)"'+(AVBUSY?' disabled':'')+'>'+(AVBUSY?'更新中…':'↻ 更新')+'</button></div>';
  if(!AV || AV.symbol!==FL_SYM || (AV.state==='running' && !AV.sessions)){
    return h+'<div class="rs-prog"><div class="rs-prog-t">讀取期交所 1 分K，計算日均線與多空線…</div><div class="rs-prog-sub">背景計算，不影響上方多空燈</div></div>';
  }
  if(!AV.ok){ return h+'<div class="empty">'+decEsc(AV.error||'計算失敗')+'</div>'; }
  const dec=(AV.decimals!=null)?AV.decimals:0;
  const f=(x,d)=> (x==null||isNaN(x))?'—':Number(x).toLocaleString('en-US',{minimumFractionDigits:(d==null?dec:d),maximumFractionDigits:(d==null?dec:d)});
  const sg=(x,d)=> (x==null||isNaN(x))?'—':((x>0?'+':'')+f(x,d));
  const ss=AV.sessions||{};
  const pick=(AVSESS && ss[AVSESS])?AVSESS:AV.default_session;
  h+='<div class="fl-sym-bar">'+[['N','🌙 夜盤'],['D','☀️ 日盤']].map(([k,l])=>
      '<button class="fl-sym-btn'+(pick===k?' on':'')+'" onclick="setAvSess(\\''+k+'\\')">'+l+(ss[k]&&ss[k].label?('（'+decEsc(ss[k].label.replace(/^(夜盤|日盤) /,''))+'）'):'')+'</button>').join('')+'</div>';
  const S=ss[pick];
  if(!S){ return h+'<div class="empty">沒有這一盤的資料</div>'; }
  if(S.error){ return h+'<div class="empty">'+decEsc(S.label||'')+'：'+decEsc(S.error)+'</div>'; }
  const cls=S.color==='bull'?'bull':(S.color==='bear'?'bear':'neutral');
  h+='<div class="fl-banner '+cls+'">'
    +'<div class="fl-title">'+decEsc(S.emoji||'')+' '+decEsc(S.state_name||'—')+' <span style="font-size:13px;font-weight:400;color:#cbd5e1">（'+decEsc(AV.name||'')+'｜'+decEsc(S.label||'')+'｜最後 1 分K '+decEsc(S.last_bar||'—')+(S.closed?'｜已收盤':'')+'）</span></div>'
    +'<div class="fl-rule">'+decEsc(S.explain||'')+'</div>'
    +'<div class="fl-rule" style="margin-top:4px"><b>建議：</b>'+decEsc(S.action||'')+'</div>'
    +(S.approaching?'<div style="margin-top:4px;font-size:12px;color:#fde047">⚠ '+decEsc(S.approaching)+'</div>':'')
    +'</div>';
  const lc=S.last_cross, ac=S.after_cross;
  let crossTxt='本盤日均線尚未穿越';
  if(lc){
    crossTxt=(lc.dir==='down'?'日均線下穿多空線':'日均線上穿多空線')+'：'+decEsc(lc.time)+'，當時價格 '+f(lc.price)+'（日均線 '+f(lc.avg,dec+1)+'）';
    const rel=(S.crosses||[]).filter(x=>x.dir==='release_bear'||x.dir==='release_bull');
    if(rel.length){ const r=rel[rel.length-1]; crossTxt+='；其後 '+decEsc(r.time)+' 價格'+(r.dir==='release_bear'?'站回':'跌破')+'日均線且日均線'+(r.dir==='release_bear'?'翻揚':'下彎')+'，主導權狀態解除'; }
  }
  h+='<div class="fl-kv-grid">'
    +'<div class="fl-kv"><div class="fl-kv-l">現價</div><div class="fl-kv-v">'+f(S.price)+'</div><div class="fl-kv-s">距多空線 '+sg(S.price_minus_ref)+'｜距日均線 '+sg(S.price_minus_avg,dec+1)+'</div></div>'
    +'<div class="fl-kv"><div class="fl-kv-l">多空線（平盤參考價）</div><div class="fl-kv-v">'+f(S.ref)+'</div><div class="fl-kv-s">'+decEsc(S.ref_source||'')+'</div></div>'
    +'<div class="fl-kv"><div class="fl-kv-l">日均線（開盤以來均價）</div><div class="fl-kv-v">'+f(S.avg,dec+1)+' '+sirSlope(S.avg_dir)+'</div><div class="fl-kv-s">日均線 − 多空線：<b>'+sg(S.avg_minus_ref,dec+1)+'</b> 點</div></div>'
    +'<div class="fl-kv"><div class="fl-kv-l">穿越紀錄</div><div class="fl-kv-v" style="font-size:13px">'+crossTxt+'</div><div class="fl-kv-s">'
      +(ac?('穿越後'+(ac.kind==='low'?'最低 ':'最高 ')+f(ac.price)+'（'+decEsc(ac.time)+'），距穿越時價格 '+f(ac.from_cross)+' 點、距多空線 '+f(ac.from_ref)+' 點'):'本盤最高 '+f(S.high)+'（'+decEsc(S.high_time)+'）／最低 '+f(S.low)+'（'+decEsc(S.low_time)+'）')+'</div></div>'
    +'</div>';
  h+=avChart(S,dec);
  h+='<div class="x-note">'+decEsc(AV.rule||'')+'<br>日均線算法：'+decEsc(S.avg_method||'')+'｜資料：'+decEsc(S.source||'')+'｜合約 '+decEsc(S.contract||'')
    +'｜本盤最高 '+f(S.high)+'／最低 '+f(S.low)+(S.cut_at?('｜回放到 '+decEsc(S.cut_at)):'')+'｜產生時間 '+decEsc(AV.generated_at||'')+(AV.updating?'（更新中）':'')
    +'<br>這一列是盤中成本結構的參考，獨立顯示，不改變上方 60分 240T／120T 多空燈的判定。</div>';
  return h;
}

// ════════ v7.10：雙腳候選清單（W底；只在大盤多頭時亮買點）════════
let DBL=null, DBLBUSY=false, DBLMSG='';
async function loadDbl(refresh){
  if(DBLBUSY) return;
  DBLBUSY=true; DBLMSG='喚醒伺服器…'; if(xtab==='dbl') renderDbl();
  try{
    await wakeServer();
    DBLMSG='掃描中…（第一次約 1～2 分鐘，之後 30 分鐘內直接用快取）'; if(xtab==='dbl') renderDbl();
    let got=null;
    for(let i=0;i<160;i++){
      const r=await fetch('/api/double-bottom'+((refresh&&i===0)?'?refresh=1':''),{signal:AbortSignal.timeout(60000)});
      const j=await r.json();
      if(j&&j.state==='ready'){ got=j; break; }
      if(j&&j.state==='error'){ got={ok:false,error:j.error||'掃描失敗'}; break; }
      DBLMSG='掃描全市場成交值前300＋自選股的日線… '+(j.done||0)+'/'+(j.total||'?')+'（已 '+(j.elapsed||0)+' 秒）';
      if(xtab==='dbl') renderDbl();
      await new Promise(rs=>setTimeout(rs,3000));
    }
    DBL=got||{ok:false,error:'等太久了，請稍後按「重新掃描」'};
  }catch(e){ DBL={ok:false,error:'載入逾時或失敗，請按「重新掃描」再試'}; }
  DBLBUSY=false;
  if(xtab==='dbl') renderDbl();
}
function dblNum(v,d){ return v==null||isNaN(v)?'—':Number(v).toFixed(d==null?2:d); }
function renderDbl(){
  const m=document.getElementById('main');
  if(!DBL && !DBLBUSY){ loadDbl(false); return; }
  let h='<div class="grp-bar"><div class="x-title">🦶 雙腳候選清單（W底）</div>'
    +'<button class="scan-btn" onclick="DBL=null;loadDbl(true)"'+(DBLBUSY?' disabled':'')+'>'+(DBLBUSY?'掃描中…':'↻ 重新掃描')+'</button></div>';
  h+='<div class="x-note">雙腳＝W底：股價先跌到第一個低點 L1，反彈到「頸線」（兩腳之間的最高點），再回檔做第二個低點 L2（高於或接近 L1，不再破底），之後收盤站上頸線才算完成。'
    +'停損放 L2 低點下 1%（結構低點）；目標用量度法＝頸線＋（頸線−兩腳較低者）。支撐壓力只用前高前低、均線、爆量K，不用 Pivot Point。<b>所有價位、風報比都是系統自動計算，不是保證。</b></div>';
  if(DBLBUSY||!DBL){ m.innerHTML=h+'<div class="loading">'+(DBLMSG||'載入中…')+'</div>'; return; }
  const D=DBL;
  if(!D.ok){ m.innerHTML=h+'<div class="empty">'+(D.error||'載入失敗')+'</div>'; return; }
  const R=D.regime||{}, bull=!!R.bull;
  if(bull) h+='<div class="dbl-ban on">大盤多頭（波段方向 '+R.wave+'）：符合「首根突破＋停損≤12%＋風報比≥2」的雙腳才亮 🟢 買點（回測：多頭時平均 +4.7%）。</div>';
  else h+='<div class="dbl-ban off">大盤非多頭，雙腳只列觀察、不亮買點（回測：空頭時平均 -3.2%）<br><span style="font-weight:400;font-size:12px">大盤波段方向：'
    +(R.ok?R.wave+'（分 '+dblNum(R.score,0)+'／信心 '+(R.conf||'—')+'）':'抓不到大盤資料，保守視為非多頭')+'；只有「偏多」才算多頭。</span></div>';
  const stale=(R.date&&D.stock_date&&R.date!==D.stock_date)?'<span style="color:#ff9f0a">⚠ 日期不同：'+(R.date<D.stock_date?'大盤資料較舊':'個股資料較舊')+'</span>':'兩邊同日';
  const bs=D.by_status||{}, sk=D.skipped||{}, inf=D.info||{};
  h+=snapBanner(D)+'<div class="pk-box">大盤資料日 <b>'+(R.date||'—')+'</b>（收盤 '+(R.close||'—')+'）／個股資料日 <b>'+(D.stock_date||'—')+'</b>'+(D.stale_n?'（另有 '+D.stale_n+' 檔資料日較舊）':'')+'　'+stale
    +'<br>掃描 '+D.scanned+' 檔（成交值前300＋自選股 '+(inf.watch_added||0)+' 檔），找到候選 <b>'+D.n+'</b> 檔：已突破(首根) '+(bs['已突破']||0)+'、待突破頸線 '+(bs['待突破頸線']||0)+'、第二腳成形中 '+(bs['第二腳成形中']||0)+'、突破後回落／續漲(不追) '+((bs['突破後回落']||0)+(bs['突破後續漲']||0))
    +'<br>條件齊全（首根突破＋停損≤12%＋風報比≥2）<b>'+D.n_qual+'</b> 檔；亮買點 <b style="color:#ff453a">'+D.n_buy+'</b> 檔；被大盤擋掉 '+D.n_suppressed+' 檔'
    +'<br><span style="color:#7aa8d0">掃描耗時 '+D.scan_sec+' 秒，快取已 '+Math.round((D.age_sec||0)/60)+' 分鐘（30 分鐘內不重掃）；另排除：今天剛創新低的第二腳 '+(sk.today_low||0)+'、已跌破停損 '+(sk.stopped||0)+'、查無資料 '+(sk.nodata||0)+'</span></div>';
  if(!D.cands.length){ m.innerHTML=h+'<div class="empty">目前沒有符合雙腳定義的股票</div>'; return; }
  const stCls={'已突破':'s0','待突破頸線':'s1','第二腳成形中':'s2'};
  h+='<div class="pk-wrap"><table class="pk-t" style="min-width:1250px"><tr><th>代號</th><th>名稱</th><th>狀態</th><th>L1 日期／價</th><th>頸線</th><th>L2 日期／價</th><th>現價</th><th>距頸線</th><th>量比</th><th>停損（L2×0.99）</th><th>目標（量度）</th><th>風報比</th><th>結論</th></tr>'
    +D.cands.map(c=>{
      const grey=(!bull||c.status==='突破後續漲'||c.status==='突破後回落')&&!c.buy;
      const rr=c.rr==null?'—':'<span style="color:'+(c.rr_ok?'#ffd60a':'#ff9f0a')+'">'+c.rr.toFixed(2)+'</span>';
      const stp=(c.stop_ok?dblNum(c.stop)+'（-'+c.stop_dist_pct+'%）':'<span style="color:#ff9f0a">不適用（-'+c.stop_dist_pct+'%）</span>')+'<br><small>距參考進場價 '+dblNum(c.entry_ref)+'</small>';
      const vr=c.vol_ratio==null?'—':c.vol_ratio+'倍 '+c.vol_tag;
      const verdict=c.buy?'<b style="color:#ff453a">🟢 買點</b>：'+c.verdict:(c.suppressed?'<b style="color:#c7c7cc">條件齊全，但大盤非多頭 → 不亮買點</b>':c.verdict);
      return '<tr class="'+(c.buy?'dbl-buy':(grey?'dbl-grey':''))+'"><td class="dm-id">'+c.id+'</td><td>'+c.name+'</td>'
        +'<td><span class="dbl-st '+(stCls[c.status]||'s3')+'">'+c.status+'</span>'+(c.break_date?'<br><small>突破日 '+c.break_date+'</small>':'')+'</td>'
        +'<td>'+c.l1_date.slice(5)+'／'+dblNum(c.l1)+'</td><td>'+dblNum(c.neck)+'<br><small>'+c.neck_date.slice(5)+'</small></td>'
        +'<td>'+c.l2_date.slice(5)+'／'+dblNum(c.l2)+(c.l2_shrink?'<br><small>L2量縮</small>':'')+'</td>'
        +'<td>'+dblNum(c.close)+'</td><td>'+(c.dist_neck_pct>=0?'+':'')+c.dist_neck_pct+'%</td>'
        +'<td>'+vr+(c.rhyme?'<br><small>'+c.rhyme+'（自算）</small>':'')+'</td>'
        +'<td>'+stp+'</td><td>'+dblNum(c.target)+'</td><td>'+rr+'</td><td class="why">'+verdict+'</td></tr>'; }).join('')+'</table></div>';
  h+='<div class="x-note">狀態：<b>第二腳成形中</b>＝L2 在最近3天內、還沒確認；<b>待突破頸線</b>＝L2 已確認、尚未收盤站上頸線；<b>已突破</b>＝今天是第一根收盤站上頸線（可追）；之前就突破的列「突破後續漲／回落」，不追。'
    +'風報比＝（目標−參考進場價）÷（參考進場價−停損），參考進場價：已突破用現價、其他用頸線；&lt;2 顯示「風報比不足，等拉回」；停損距離 &gt;12% 顯示「不適用」，都不列買點。'
    +'量比＝今日量÷前20日均量（≥1.5量增、≤0.8量縮）；口訣欄為自行計算（%B≥80高位、≤20低位）；首根突破放量屬例外，可追。'
    +'<br>回測（3年、約380檔、含成本、已扣來回0.585%）：頸線突破版 20 日內平均 +3.9%，多頭 +4.7%、空頭 -3.2%；但勝率只有約四成、且「風報比≥2」幾乎篩光（387 筆只剩 2 筆），所以買點燈號會很少亮；股票池有存活者偏差，結果偏樂觀，僅供參考。</div>';
  m.innerHTML=h;
}

// ════════ v7.13：📐 22T 布林（22T 布林可量化決策流程）════════
// 資料來源：自選群組已掃描的 /api/batch 結果（新增欄位 bb22_*、ma5d、vol_ratio_5d…）。參數切換只在瀏覽器重算，不重新抓資料、不做任何 POST。
// 純資訊篩選：不改原本日線／週線買賣訊號、精選3+5、今日決策的任何結果。
const SHAN_KEYS=['bb22_mid','bb22_up','bb22_lo','bb22_mid_dir','above_bb22_mid','dist_bb22_lo_pct','bb22_pct',
  'ma5d','ma10d','ma5d_dir','ma10d_dir','open_price','chg_pct','vol_ratio_5d','shan_score','shan_trend','shan_tiandi','shan_mode'];
let SHAN={mode:'ALL',ma:5,lo:3,vol:1.2,min:0,aUp:true,bRed:true,bMA:false,bVol:true,busy:false,msg:''};  // v7.26：預設顯示全部，A/B 篩選保留為可選
function shanSet(k,v){ SHAN[k]=v; renderShan(); }
function shanDirTxt(d){ return d==='up'?'<span style="color:#ff6b6b">↑</span>':d==='down'?'<span style="color:#30d158">↓</span>':'<span style="color:#9fb6cc">→</span>'; }
function shanUniverse(){
  const seen={}, out=[]; let stale=0, nodata=0;
  groups.slice(0,10).forEach(g=>(g.stocks||[]).forEach(s=>{
    if(!s||!s.id||seen[s.id]) return; seen[s.id]=1;
    if(!s.price){ nodata++; return; }
    if(s.bb22_mid==null){ stale++; return; }
    out.push(s);
  }));
  return {list:out, stale:stale, nodata:nodata};
}
function shanEval(s,P){
  const price=s.price;
  const ma5=(s.ma5d!=null?s.ma5d:s.ma5), ma10=(s.ma10d!=null?s.ma10d:s.ma10), ma20=s.ma20;
  const defMA = P.ma===10?ma10 : P.ma===20?ma20 : P.ma===5?ma5 : null;
  const defName = P.ma===10?'10MA':P.ma===20?'20MA':P.ma===5?'5T':'不限';
  const holdMA = P.ma===0 ? true : (defMA!=null && price>defMA);
  const scoreMA = P.ma===0 ? ma5 : defMA;                       // 「不限」時評分仍用 5MA
  const vr5=s.vol_ratio_5d, dist=s.dist_bb22_lo_pct, bbp=s.bb22_pct;
  const volOK = P.vol===0 ? true : (vr5!=null && vr5>=P.vol);
  const above=!!s.above_bb22_mid, dirUp=s.bb22_mid_dir==='up';
  const chg = s.chg_pct!=null ? s.chg_pct : (s.prev_price? (price/s.prev_price-1)*100 : 0);
  const red = s.open_price!=null ? price>=s.open_price : chg>=0;
  const p1=(above?10:0)+(dirUp?10:0);
  const p2=(scoreMA!=null && price>scoreMA)?20:0;
  const zT = above && bbp!=null && bbp<=90;
  const zL = dist!=null && dist>=-2 && dist<=P.lo;
  const p3=(zT||zL)?20:0;
  const p4= vr5==null?0 : vr5>=1.2?20 : vr5>=1.0?10 : 0;
  const da=(s.daily||{}).action||'', wa=(s.weekly||{}).action||'';
  const above20 = ma20!=null && price>ma20;
  const stack = ma5!=null && ma20!=null && s.ma60d!=null && ma5>ma20 && ma20>s.ma60d;
  const p5 = (above20 && (da==='買進'||da==='持有'||stack)) ? 20 : (above20 || wa==='買進' || wa==='持有') ? 10 : 0;
  const score=p1+p2+p3+p4+p5;
  const isA = above && (!P.aUp||dirUp) && holdMA && volOK;
  const isB = zL && (!P.bRed||red) && (!P.bMA||holdMA) && (!P.bVol||volOK);
  return {s:s,price:price,chg:chg,red:red,defMA:defMA,defName:defName,holdMA:holdMA,vr5:vr5,dist:dist,bbp:bbp,
    p:[p1,p2,p3,p4,p5],score:score,isA:isA,isB:isB,zT:zT,zL:zL,hot:(bbp!=null&&bbp>90),da:da,wa:wa};
}
async function shanLoadCloud(){
  if(SHAN.busy) return;
  SHAN.busy=true; SHAN.msg='讀取雲端自選股掃描快照（唯讀）…'; renderShan();
  try{ await wakeServer(); await decFetchCloud(); SHAN.msg=''; }
  catch(e){ SHAN.msg='讀取失敗，請稍後再試，或到自選群組按 ⚡ 掃描'; }
  SHAN.busy=false; renderShan();
}

// ════════ v7.23：🧭 分時雷達（放在「📐 22T 布林」分頁上半部；下半部原本個股日線 22T 布林篩選不變）════════
// 唯讀 GET /api/shan-intraday?symbol=…；自訂代號只存在本機 localStorage，不做任何 POST。
const SIR_BUILTIN=[['MTX','小台近全'],['TMF','微台近全'],['NYF','0050期近全'],['TWII','加權日盤'],['0050','0050日盤']];
const SIR_LS='dd_shan_intraday_custom_v723', SIR_LS_CUR='dd_shan_intraday_cur_v723';
let SIR={sym:'MTX',data:null,busy:false,msg:'',poll:null,input:'',err:''};
function sirCustom(){ try{ const a=JSON.parse(localStorage.getItem(SIR_LS)||'[]'); return Array.isArray(a)?a.filter(x=>typeof x==='string'):[]; }catch(e){ return []; } }
function sirSaveCustom(a){ try{ localStorage.setItem(SIR_LS,JSON.stringify(a)); }catch(e){} }
function sirF(x,p){ if(x==null||isNaN(x)) return '—'; const d=(p==null?((SIR.data&&SIR.data.decimals!=null)?SIR.data.decimals:0):p); return Number(x).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d}); }
function sirSlope(s){ if(!s) return ''; const c=s==='上揚'?'#ff6b6b':s==='下彎'?'#30d158':'#9fb6cc'; const a=s==='上揚'?'↑':s==='下彎'?'↓':s==='走平'?'→':''; return '<span style="color:'+c+'">'+a+decEsc(s)+'</span>'; }
function sirRerender(){ if(xtab==='shan') renderShan(); }
async function sirLoad(sym, refresh){
  if(sym) SIR.sym=sym;
  try{ localStorage.setItem(SIR_LS_CUR,SIR.sym); }catch(e){}
  if(SIR.poll){ clearTimeout(SIR.poll); SIR.poll=null; }
  SIR.busy=true; SIR.err=''; SIR.msg='讀取 '+SIR.sym+' 分時資料…'; sirRerender();
  const want=SIR.sym;
  try{
    if(typeof wakeServer==='function') { try{ await wakeServer(); }catch(e){} }
    const r=await fetch('/api/shan-intraday?symbol='+encodeURIComponent(want)+(refresh?'&refresh=1':''),{signal:AbortSignal.timeout(40000)});
    const j=await r.json();
    if(want!==SIR.sym) return;
    if(j.state==='running'){
      SIR.msg='⏳ 首次載入期貨近全歷史（期交所逐筆檔，背景處理）：'+decEsc(j.stage||'')+(j.total?'　'+j.done+'/'+j.total:'')+(j.elapsed?'　已 '+j.elapsed+' 秒':'')+'<br><span style="color:#9fb6cc">約需數分鐘，完成後自動顯示；期間可先看加權／0050／自訂個股。</span>';
      SIR.busy=false; sirRerender();
      SIR.poll=setTimeout(()=>sirLoad(want,false),4000);
      return;
    }
    if(!j.ok || j.state==='error'){ SIR.err=j.error||'讀取失敗'; SIR.data=null; }
    else { SIR.data=j; SIR.msg=''; }
  }catch(e){ SIR.err='讀取失敗：'+(e&&e.message?e.message:e); }
  SIR.busy=false; sirRerender();
}
function sirPick(sym){ if(sym===SIR.sym && SIR.data) { sirRerender(); return; } SIR.data=null; sirLoad(sym,false); }
function sirAdd(){
  const el=document.getElementById('sirInput');
  let v=(el?el.value:SIR.input).trim().toUpperCase().replace(/[.]TWO?$/,'');
  if(!/^[0-9]{4,6}[A-Z]?$/.test(v)){ SIR.err='請輸入台股／ETF 代號，例如 2330、2316、00685L'; sirRerender(); return; }
  const a=sirCustom(); if(!a.includes(v) && !SIR_BUILTIN.some(b=>b[0]===v)){ a.push(v); sirSaveCustom(a); }
  SIR.input=''; SIR.data=null; sirLoad(v,false);
}
function sirDel(v){ sirSaveCustom(sirCustom().filter(x=>x!==v)); if(SIR.sym===v){ SIR.data=null; sirLoad('MTX',false); } else sirRerender(); }
function sirEnsure(){ if(!SIR.data && !SIR.busy && !SIR.poll && !SIR.err){ let c='MTX'; try{ c=localStorage.getItem(SIR_LS_CUR)||'MTX'; }catch(e){} SIR.sym=c; setTimeout(()=>sirLoad(c,false),0); } }
function sirPanel(){
  sirEnsure();
  const D=SIR.data, custom=sirCustom();
  let h='<div class="sir-box">';
  h+='<div class="sir-head"><div class="x-title">🧭 分時雷達</div><button class="sir-refresh" onclick="sirLoad(null,true)"'+(SIR.busy?' disabled':'')+'>🔄 重新整理</button></div>';
  h+='<div class="sir-tabs">'
    +SIR_BUILTIN.map(([k,l])=>'<button class="sir-btn'+(SIR.sym===k?' on':'')+'" onclick="sirPick(\\''+k+'\\')">'+l+'</button>').join('')
    +custom.map(c=>'<span class="sir-cus'+(SIR.sym===c?' on':'')+'"><button class="sir-btn'+(SIR.sym===c?' on':'')+'" onclick="sirPick(\\''+c+'\\')">'+decEsc(c)+'</button><button class="sir-del" title="刪除自訂代號" onclick="sirDel(\\''+c+'\\')">✕</button></span>').join('')
    +'</div>';
  h+='<div class="sir-add"><span>＋自訂代號</span><input id="sirInput" inputmode="text" placeholder="例如 2330、2316、00685L" value="'+decEsc(SIR.input)+'" oninput="SIR.input=this.value" onkeydown="if(event.key===\\'Enter\\'){sirAdd()}">'
    +'<button class="sir-btn" onclick="sirAdd()">加入</button><span class="sir-hint">自動判斷上市／上櫃，存在本機，重新整理仍保留</span></div>';
  if(SIR.msg) h+='<div class="loading sir-msg">'+SIR.msg+'</div>';
  if(SIR.err) h+='<div class="sir-err">⚠ '+decEsc(SIR.err)+'</div>';
  if(D && D.symbol===SIR.sym){
    const p=D.decimals;
    h+='<div class="sir-concl"><div class="sir-meta"><b>'+decEsc(D.symbol)+'</b> '+decEsc(D.name||'')+'　現價 <b class="sir-px">'+sirF(D.price,p)+'</b>　<span>'+decEsc(D.session||'')+'・最後一根 '+decEsc(D.last_bar||'')+'</span></div>'
      +'<div class="sir-cline">'+decEsc(D.conclusion||'')+'</div>'
      +'<div class="sir-tags"><span class="sir-tag '+(D.regime&&D.regime.type==='區間盤'?'rg':'tr')+'">盤型：'+decEsc((D.regime||{}).type||'—')+'</span>'
      +(D.night?'<span class="sir-tag nt">'+decEsc(D.night_note)+'</span>':'<span class="sir-tag dy">☀️ 日盤資料</span>')
      +(D.live_warning?'<span class="sir-tag nt">'+decEsc(D.live_warning)+'</span>':'')+(D.history_updating?'<span class="sir-tag">歷史更新中…</span>':'')+'</div>'
      +(D.regime&&D.regime.note?'<div class="sir-small">'+decEsc(D.regime.note)+'｜'+decEsc(D.regime.reason||'')+'</div>':'')
      +'</div>';
    // 大週期定位
    const B=D.big||{};
    const cell=(lab,v,sl,vs)=>'<div class="sir-c"><div class="sir-l">'+lab+'</div><div class="sir-v">'+(v==null?'—':sirF(v,p))+' '+sirSlope(sl)+'</div>'+(vs?'<div class="sir-s">現價在其'+vs+'</div>':'')+'</div>';
    h+='<div class="sir-sec">① 大週期定位</div><div class="sir-grid">'
      +cell('30分240T',B.m30_240,B.m30_240_slope,B.close_vs_m30_240)
      +cell('60分60T',B.m60_60,B.m60_60_slope,B.close_vs_m60_60)
      +cell('60分120T',B.m60_120,B.m60_120_slope,B.close_vs_m60_120)
      +cell('60分240T 生命線',B.m60_240,B.m60_240_slope,B.close_vs_m60_240)
      +cell('60分22T 布林中軌',B.m60_bb_mid,B.m60_bb_mid_slope,'')
      +'<div class="sir-c"><div class="sir-l">日線5T'+(B.d_date?'（'+decEsc(B.d_date)+'）':'')+'</div><div class="sir-v">'+(B.d_5==null?'—':sirF(B.d_5,p))+' '+sirSlope(B.d_5_slope)+'</div><div class="sir-s">乖離 '+(B.d_5_bias_pct==null?'—':((B.d_5_bias_pct>0?'+':'')+B.d_5_bias_pct+'%'))+(B.d_5_note?'・'+decEsc(B.d_5_note):'')+'</div></div>'
      +'</div>';
    // 5分雷達
    const M=D.m5||{}, X=M.cross_120_240||{}, F=M.fib;
    h+='<div class="sir-sec">② 5分K 實戰雷達</div><div class="sir-grid">'
      +cell('5分60T',M.ma60,M.ma60_slope,'')+cell('5分120T',M.ma120,M.ma120_slope,'')+cell('5分240T',M.ma240,M.ma240_slope,'')
      +'<div class="sir-c sir-wide"><div class="sir-l">120T 撞 240T</div><div class="sir-s" style="font-size:13px;color:#e6eef7">'+decEsc(X.text||X.state||'—')+(X.last_cross?'<br>最近交叉：'+decEsc(X.last_cross):'')+'</div></div></div>';
    if(F){
      const ov=(F.overlap_with_5m240||[]);
      h+='<div class="sir-fib">黃金切割（'+decEsc(F.timeframe)+'近波段 '+decEsc(F.direction)+'：'+decEsc(F.swing_from.type)+' '+sirF(F.swing_from.price,p)+' → '+decEsc(F.swing_to.type)+' '+sirF(F.swing_to.price,p)+'）　'
        +['0.382','0.500','0.618'].map(k=>'<span class="'+(ov.some(o=>o.fib===k)?'sir-ov':'')+'">'+k+'＝'+sirF(F.levels[k],p)+'</span>').join('　')
        +(ov.length?'<br><b class="sir-ov">★ 雙重重疊區：5分240T 與黃金切割 '+ov.map(o=>o.fib).join('、')+' 重疊（'+sirF(ov[0].zone[0],p)+'～'+sirF(ov[0].zone[1],p)+'）</b>':'')+'</div>';
    }
    const AB=M.absorption||[];
    h+='<div class="sir-fib">爆量承接針（近 12 根 5分K，量 ≥ 前 5T／10T 均量 2 倍）：'+(AB.length?AB.map(a=>a.note?decEsc(a.note):('<br>'+decEsc(a.t)+'　'+decEsc(a.tag)+'　量 '+a.x5T+'x(5T)／'+a.x10T+'x(10T)　低 '+sirF(a.l,p)+(a.near_support&&a.near_support.length?'　靠近 '+decEsc(a.near_support.join('、')):''))).join(''):'近期沒有爆量 K')+'</div>';
    // 階梯
    h+='<div class="sir-sec">③ 關鍵點位階梯（由高到低）</div><div class="pk-wrap"><table class="pk-t sir-t"><tr><th>價位</th><th>位置</th><th>點位</th><th>距現價</th></tr>'
      +(D.ladder||[]).map(x=>{
        const isP=x.kind==='price';
        const col=isP?'#ffd60a':x.side==='壓力'?'#ff8a80':'#7ee787';
        return '<tr class="'+(isP?'sir-cur ':'')+(x.overlap?'sir-ovr':'')+'"><td style="color:'+col+';font-weight:800">'+sirF(x.price,p)+'</td><td>'+decEsc(x.side)+'</td><td>'+(x.overlap?'★ ':'')+decEsc(x.label)+'</td><td>'+(x.dist_pct==null?'—':(x.dist_pct>0?'+':'')+x.dist_pct+'%')+'</td></tr>';
      }).join('')+'</table></div>';
    // 四週期
    const T=D.tfs||{};
    h+='<div class="sir-sec">④ 四週期 22T 布林 ＋ 9KD</div><div class="pk-wrap"><table class="pk-t sir-t" style="min-width:640px"><tr><th>週期</th><th>22T 上／中／下軌</th><th>%B・位置</th><th>帶寬</th><th>KD</th><th>KD 狀態</th><th>30根背離</th></tr>'
      +['5','15','30','60'].map(k=>{ const t=T[k]||{}; return '<tr><td><b>'+k+'分</b></td><td>'+sirF(t.bb_up,p)+'／'+sirF(t.bb_mid,p)+' '+sirSlope(t.bb_mid_slope)+'／'+sirF(t.bb_lo,p)+'</td><td>'+(t.pctB==null?'—':t.pctB)+'・'+decEsc(t.bb_pos||'')+'</td><td>'+(t.bb_bw_pct==null?'—':t.bb_bw_pct+'%')+'</td><td>K '+(t.K==null?'—':t.K)+'<br>D '+(t.D==null?'—':t.D)+'</td><td>'+decEsc(t.kd_state||'')+'</td><td>'+decEsc(t.kd_div||'')+'</td></tr>'; }).join('')
      +'</table></div>';
    // 站穩
    const S=D.stand||[];
    h+='<div class="sir-sec">⑤ 站穩確認（收K後不再跌破）</div><div class="pk-wrap"><table class="pk-t sir-t"><tr><th>關鍵位</th><th>價位</th><th>狀態</th></tr>'
      +S.map(x=>'<tr><td>'+decEsc(x.level)+'</td><td>'+sirF(x.price,p)+'</td><td style="color:'+(x.key==='hold_above'?'#ff8a80':x.key==='below'?'#7ee787':'#ffd60a')+'">'+decEsc(x.status)+'</td></tr>').join('')+'</table></div>';
    h+='<div class="sir-small">資料來源：'+decEsc(D.source||'')+(D.contract?'｜合約月份 '+decEsc(D.contract):'')+(D.live_sessions&&D.live_sessions.length?'｜即時疊加 '+decEsc(D.live_sessions.join('、')):'')+'｜產生時間 '+decEsc(D.generated_at||'')+'（台灣時間）<br>分時看盤法為輔助判讀，不取代寶塔線與雙軌制的進出場紀律。</div>';
  }
  h+='</div><div class="sir-div">📐 以下為原本的個股日線 22T 布林篩選</div>';
  return h;
}

function renderShan(){
  const m=document.getElementById('main'); if(!m) return;
  const P=SHAN, U=shanUniverse();
  const ev=U.list.map(s=>shanEval(s,P));
  let rows;
  if(P.mode==='A') rows=ev.filter(x=>x.isA && x.score>=P.min).sort((a,b)=>b.score-a.score||(b.vr5||0)-(a.vr5||0));
  else if(P.mode==='B') rows=ev.filter(x=>x.isB && x.score>=P.min).sort((a,b)=>a.dist-b.dist);
  else rows=ev.filter(x=>x.score>=P.min).sort((a,b)=>b.score-a.score);
  const dates=[...new Set(U.list.map(s=>s.data_date).filter(Boolean))].sort();
  const sel=(k,opts)=>'<select onchange="shanSet(\\''+k+'\\',Number(this.value))">'+opts.map(([v,l])=>'<option value="'+v+'"'+(P[k]===v?' selected':'')+'>'+l+'</option>').join('')+'</select>';
  const chk=(k,l)=>'<label><input type="checkbox"'+(P[k]?' checked':'')+' onchange="shanSet(\\''+k+'\\',this.checked)"> '+l+'</label>';
  let h=sirPanel();  // v7.23：上半部分時雷達
  h+='<div class="grp-bar"><div class="x-title">📐 22T 布林（量化篩選）</div></div>';
  h+='<div class="x-note">用自選群組已掃描的資料，在瀏覽器即時篩選（切換參數不重新抓資料）。<b>只是篩選工具，不是買賣訊號</b>；原本的日線／週線訊號、精選3+5 都沒有改。</div>';
  h+='<div class="shan-modes">'
    +[['A','A 中軌順勢多'],['B','B 下軌天地單候選'],['ALL','全部（依評分）']].map(([k,l])=>'<button class="shan-mbtn'+(P.mode===k?' on':'')+'" onclick="shanSet(\\'mode\\',\\''+k+'\\')">'+l+'</button>').join('')+'</div>';
  h+='<div class="shan-ctl">'
    +'<span class="lb">防守均線</span>'+sel('ma',[[5,'日5T (5MA)'],[10,'10MA'],[20,'20MA'],[0,'不限']])
    +'<span class="lb">5日量能</span>'+sel('vol',[[0,'不限'],[1,'≥1.0x'],[1.2,'≥1.2x'],[1.5,'≥1.5x']])
    +'<span class="lb">最低評分</span>'+sel('min',[[0,'不限'],[60,'≥60'],[80,'≥80']])
    +(P.mode==='A' ? chk('aUp','要求中軌向上') : '')
    +(P.mode==='B' ? '<br><span class="lb">距下軌上限</span>'+sel('lo',[[2,'2%'],[3,'3%'],[5,'5%']])
      +chk('bRed','要求收紅')+chk('bMA','要求站上防守均線')+chk('bVol','要求量能達標') : '')
    +'</div>';
  const rule = P.mode==='A' ? 'A 條件：收盤站上 22T 中軌'+(P.aUp?' ＋ 中軌向上':'')+' ＋ 收盤站上防守均線（'+(P.ma?P.ma===5?'日5T':P.ma+'MA':'不限')+'）＋ 5日量比 '+(P.vol?'≥'+P.vol+'x':'不限')
    : P.mode==='B' ? 'B 條件：收盤距 22T 下軌 −2%～+'+P.lo+'%'+(P.bRed?' ＋ 收紅（收≥開；沒開盤價用漲跌≥0）':'')+(P.bMA?' ＋ 站上防守均線':'')+(P.bVol?' ＋ 量能達標':'')+'（離下軌由近到遠排序）'
    : '全部已掃描股票，依綜合評分排序';
  h+='<div class="pk-box">'+rule+(P.min?'；評分 ≥'+P.min:'')+'<br>符合 <b>'+rows.length+'</b> 檔／已掃描 '+U.list.length+' 檔'
    +(dates.length?'｜資料日 '+dates[dates.length-1]+(dates.length>1?'（另有較舊：'+dates[0]+'）':''):'')
    +(U.stale?'<br><span style="color:#ff9f0a">⚠ '+U.stale+' 檔是 v7.13 之前的掃描資料（沒有 22T 欄位），到自選群組按 ⚡ 掃描後才會出現</span>':'')
    +'</div>';
  if(P.msg) h+='<div class="loading">'+P.msg+'</div>';
  if(!U.list.length && !U.stale){
    h+='<div class="empty">還沒有掃描資料。<br><button class="scan-btn" onclick="shanLoadCloud()"'+(P.busy?' disabled':'')+'>⬇ 讀雲端掃描快照</button>　或到自選群組按 ⚡ 掃描</div>';
  } else if(!rows.length){
    h+='<div class="empty">目前沒有符合條件的股票（可放寬防守均線、量能或評分門檻）</div>';
  } else {
    h+='<div class="pk-wrap"><table class="pk-t" style="min-width:760px"><tr><th>股票</th><th>收盤／漲跌</th><th>22T 中軌</th><th>距下軌</th><th>防守('+(rows[0].defName)+')</th><th>5日量比</th><th>評分</th><th>標籤</th><th>日／週線</th></tr>'
      +rows.map(x=>{
        const s=x.s, cc=x.chg>0?'#ff453a':x.chg<0?'#30d158':'#cdd9e5';
        const tags=(x.isA&&x.p[0]===20?'<span class="shan-tag tr">中軌順勢多</span>':'')+(x.zL&&x.red?'<span class="shan-tag td">天地單候選</span>':'')+(x.hot?'<span class="shan-tag hot">貼上軌過熱</span>':'');
        const ma = P.ma===0 ? '<span style="color:#9fb6cc">不限</span>' : (x.defMA==null?'—':(x.holdMA?'<span style="color:#ff6b6b">✓ 守住</span>':'<span style="color:#30d158">✗ 跌破</span>')+'<span class="shan-bd">'+pkF(x.defMA)+'</span>');
        return '<tr><td><b>'+decEsc(s.id)+'</b><span class="shan-bd">'+decEsc(s.name||'')+'</span></td>'
          +'<td>'+pkF(x.price)+'<span class="shan-bd" style="color:'+cc+'">'+(x.chg>0?'+':'')+x.chg.toFixed(2)+'%'+(x.red?' 紅K':' 黑K')+'</span></td>'
          +'<td>'+pkF(s.bb22_mid)+' '+shanDirTxt(s.bb22_mid_dir)+'<span class="shan-bd">'+(s.above_bb22_mid?'站上':'在下方')+'・上 '+pkF(s.bb22_up)+'</span></td>'
          +'<td>'+(x.dist==null?'—':(x.dist>0?'+':'')+x.dist.toFixed(2)+'%')+'<span class="shan-bd">下軌 '+pkF(s.bb22_lo)+'</span></td>'
          +'<td>'+ma+'</td>'
          +'<td>'+(x.vr5==null?'—':x.vr5+'x')+'</td>'
          +'<td><span class="shan-sc" style="color:'+(x.score>=80?'#ff6b6b':x.score>=60?'#ffd60a':'#9fb6cc')+'">'+x.score+'</span><span class="shan-bd">中'+x.p[0]+' 均'+x.p[1]+' 位'+x.p[2]+' 量'+x.p[3]+' 構'+x.p[4]+'</span></td>'
          +'<td>'+(tags||'<span style="color:#6f8fae">—</span>')+'</td>'
          +'<td>'+decEsc(x.da||'—')+'／'+decEsc(x.wa||'—')+'</td></tr>';
      }).join('')+'</table></div>';
  }
  h+='<details class="shan-help"><summary>📖 使用說明與風險提醒</summary>'
    +'<b>22T 布林是什麼？</b>中軌＝最近 22 根日K收盤的平均（約一個月）；上軌／下軌＝中軌 ± 2 倍標準差。股價大部分時間在上下軌之間：站上中軌且中軌向上＝短線偏多；跌到下軌附近＝短線跌深。<br>'
    +'<b>模式 A 中軌順勢多：</b>順勢做多候選。站上中軌、中軌翻上、守住防守均線、量能放大。出場紀律建議：收盤跌破防守均線（或中軌）隔天出。<br>'
    +'<b>模式 B 下軌天地單候選：</b>接近下軌又收紅的「低接」候選，屬<b>逆勢</b>操作，一定要先設停損（例如跌破當天低點或 −6%），不攤平。<br>'
    +'<b>綜合評分（0–100，每項 20 分）：</b>①中軌：站上 +10、向上 +10　②防守均線：收盤在上 +20（跟著上面的設定切換）　③位置：在中軌～上軌之間且沒貼上軌（22T %B ≤90），或距下軌 −2%～設定上限 +20　④5日量比 ≥1.2 +20、1.0～1.2 +10　⑤結構：站上月線且日線持有／買進或均線多頭排列 +20；只站上月線或週線持有 +10。<br>'
    +'<b>5日量比：</b>今天成交量 ÷ 前 5 個交易日（不含今天）平均量。<br>'
    +'<b>風險提醒：</b>原群組多用在台指期 <b>15 分K 盤中</b>，這裡是台股<b>日K 盤後</b>量化版，週期不同、效果不一定一樣。目前依雙軌制：多頭盤仍以四步法＋八大心法為主，非多頭盤以 10MA 規則為主；本分頁只當輔助確認，先看回測結果再決定要不要加重。'
    +'</details>';
  m.innerHTML=h;
}

// ════════ v7.11：今日決策（首頁）＋「更多」選單 ════════
// 只重新排列既有結果：第1關讀 /api/market-calc（ensureMkt），第2、3關直接用精選3+5 的 PKRES（族群評分、精選表、觀察名單、量價口訣 pkRhyme）。不改評分、不改訊號。
let DEC_VIEW='decide', DEC_BUSY=false, DEC_MSG='', DEC_ERR='', DEC_TRIED=false, MORE_FROM='decide';
function decEsc(s){ return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
function decHasData(){ return groups.some(g=>(g.stocks||[]).some(s=>s&&s.daily&&s.price)); }
async function decFetchCloud(){
  // 唯讀 GET /api/sync-load：把雲端自選股＋掃描快照讀進記憶體（不寫 localStorage、不觸發掃描、不做任何 POST）
  const res=await fetch('/api/sync-load',{signal:AbortSignal.timeout(60000)});
  const j=await res.json();
  const rows=(j&&j.data)||[];
  if(!rows.length) return false;
  const ng=DN.map((n,i)=>({name:n,stocks:[]}));
  rows.forEach(row=>{ const gi=parseInt(row[0]); if(gi>=0&&gi<10 && row[1]) ng[gi].name=row[1]; });
  rows.filter(r=>r&&String(r[2]||'').trim()!=='').forEach(row=>{
    const gi=parseInt(row[0]), sid=String(row[2]||'').trim().toUpperCase();
    if(gi>=0&&gi<10 && sid && !ng[gi].stocks.find(s=>s.id===sid)) ng[gi].stocks.push({id:sid});
  });
  let snap=null;
  try{
    const chunks=rows.filter(r=>parseInt(r[0])===98 && String(r[1]||'').startsWith('SNAP#'))
      .sort((a,b)=>parseInt(String(a[1]).slice(5))-parseInt(String(b[1]).slice(5))).map(r=>String(r[2]||''));
    if(chunks.length) snap=JSON.parse(chunks.join(''));
  }catch(e){ snap=null; }
  if(snap && snap.g){
    const byId={};
    snap.g.forEach(sg=>(sg.stocks||[]).forEach(s=>{ if(s&&s.id) byId[s.id]=s; }));
    ng.forEach((g,gi)=>{
      const sg=snap.g[gi]||{}, gMap={};
      (sg.stocks||[]).forEach(s=>{ if(s&&s.id) gMap[s.id]=s; });
      g.stocks=g.stocks.map(s=> gMap[s.id]||byId[s.id]||s);
      if(sg.lastUpdate) g.lastUpdate=sg.lastUpdate;
    });
  }
  groups=ng;
  return true;
}
async function decLoad(force){
  if(DEC_BUSY) return;
  DEC_BUSY=true; DEC_ERR='';
  const tick=setInterval(()=>{ if(DEC_VIEW==='decide' && (DEC_BUSY||PKBUSY)) renderDecide(); }, 1500);
  try{
    DEC_MSG='喚醒伺服器…（剛開機時約需 30～60 秒）'; renderDecide();
    await wakeServer();
    DEC_MSG='讀取大盤資料…'; renderDecide();
    if(force){ try{ const r=await fetch('/api/market-calc?refresh=1',{signal:AbortSignal.timeout(90000)}); const j=await r.json();
      if(j&&j.ok&&j.market){ MKT=j.market; MKT.__src='calc'; } }catch(e){} }
    await ensureMkt();
    if(!decHasData()){
      DEC_MSG='讀取自選股掃描資料…'; renderDecide();
      try{ await decFetchCloud(); }catch(e){}
    }
    for(let i=0;i<40 && !decHasData(); i++){   // 等原本的「載雲端」完成（開頁 5 秒後自動執行）
      DEC_MSG='等待自選股資料… '+(i+1); renderDecide();
      await new Promise(rs=>setTimeout(rs,1500));
    }
    if(decHasData() && (!PKRES || force)){
      for(let i=0;i<200 && PKBUSY;i++){ await new Promise(rs=>setTimeout(rs,1500)); }
      if(!PKRES || force){
        DEC_MSG='計算族群與精選（同「精選3+5」，約 30～90 秒）…'; renderDecide();
        PKRES=null;
        await runPicks();
      }
    }
    if(!decHasData()) DEC_ERR='讀不到自選股掃描資料：請到「自選」按「⬇ 載雲端」或掃描一次，再回來按「↻ 重新整理」。';
  }catch(e){ DEC_ERR='載入失敗：'+(e&&e.message?e.message:'請按「↻ 重新整理」再試'); }
  clearInterval(tick);
  DEC_BUSY=false; DEC_MSG=''; DEC_TRIED=true;
  renderDecide();
}
function decLight(){
  // v7.33：改由全站統一的 unifiedMktLight(MKT) 計算，兼顧日線寶塔與波段方向
  return unifiedMktLight(MKT);
}
function decStockDate(){
  let T='';
  groups.forEach(g=>(g.stocks||[]).forEach(s=>{ if(s&&s.daily&&s.data_date&&String(s.data_date)>T) T=String(s.data_date); }));
  return T;
}
function decPos(x){
  const rh=x.rh||pkRhyme(x);
  const ma=(x.ma20&&x.price>=x.ma20)?'站上月線':'跌破月線';
  const ma60=x.ma60?(x.price>=x.ma60?'、站上季線':'、跌破季線'):'';
  return '%B '+Math.round(x.bbp)+'（'+rh.lvl+(x.pos?'・'+x.pos:'')+'）、'+ma+ma60;
}
function decRhyme(x){ const rh=x.rh||pkRhyme(x); return '口訣：'+((rh.tags&&rh.tags.length)?rh.tags.join('、'):rh.vol+'・'+rh.lvl+'（無特別口訣）')+'（自算）'; }
// 把精選3+5 的一筆結果濃縮成一行
function decItem(r, kind){
  const x=r.x, rh=x.rh||pkRhyme(x);
  const L=decLight();
  let plan=r, label='', verdict='', why='';
  if(kind==='hot'){
    plan=(r.a&&r.a.ok)?r.a:((r.b&&r.b.ok)?r.b:null);
    label='多方・觀察';
  }
  const side=kind==='hot'?'多':r.side;
  const rrOk=plan? !!plan.ok : false;
  const tagStr=(x.v726_tags&&x.v726_tags.length)?(' ['+x.v726_tags.join('｜')+']'):'';
  if(side==='多'){
    // v7.33：先判斷是否可現價進場，再套用大盤倉位標示（修復大盤偏弱時誤把過熱／等回踩判成「買」）
    const canBuyNow=(kind==='pick' && r.status==='現價可進');
    if(!canBuyNow){
      verdict='等';
      const posNote=L.k==='y'?('｜波段偏空控倉（'+L.pos+'）'):(L.k==='w'?('｜大盤偏弱小倉（'+L.pos+'）'):'');
      why=(kind==='hot'?'過熱，等拉回10MA':(r.status||'等回踩'))+posNote+tagStr;
    } else if(L.k==='g'){
      verdict='買'; why='現價可進'+(rh.bear?'｜口訣留意':'')+tagStr;
    } else if(L.k==='y'){
      verdict='買'; why='寶塔多・波段偏空：中倉偏下緣（'+L.pos+'）'+(rh.bear?'｜口訣留意':'')+tagStr;
    } else {
      verdict='買'; why='大盤偏弱：小倉（'+L.pos+'）'+(rh.bear?'｜口訣留意':'')+tagStr;
    }
  } else {
    label='弱勢標示';
    if(isReboundProtected(x.id)){ verdict='等'; why='🔄 跌深反彈候選中，不列空方'; }
    else { verdict='等'; why='弱勢標示（'+(r.status||'觀察')+'）'; }
  }
  return {r:r, x:x, plan:plan, side:side, kind:kind, verdict:verdict, why:why, label:label||(side==='多'?(r.style||'')+'多方':'弱勢標示')};
}
function decRows(){
  // v7.26：取消 5 列上限，全部列出（新翻買進優先）
  const R=PKRES; if(!R) return [];
  const picks=R.picks||[], watch=R.watch||[];
  const longs=picks.filter(r=>r.side==='多'), shorts=picks.filter(r=>r.side==='空' && !isReboundProtected(r.x.id));
  let list=longs.map(r=>decItem(r,'pick')).concat(shorts.map(r=>decItem(r,'pick')));
  const seen=new Set(list.map(v=>v.x.id));
  const w=watch.filter(r=>!seen.has(r.x.id)).map(r=>decItem(r, r.hot?'hot':'watch'));
  list=list.concat(w);
  return list;
}
function decRowHtml(v,i){
  const x=v.x, p=v.plan, r=v.r;
  const vb=v.verdict==='買'?'vb-buy':v.verdict==='等'?'vb-wait':'vb-avoid';
  const sb=v.side==='空'?'<span class="sb-short">空方</span>':'<span class="sb-long">多方</span>';
  const src=v.kind==='pick'?'精選':(v.kind==='hot'?'觀察名單':'觀察名單');
  const rr=p&&p.rr!=null?p.rr.toFixed(1):'—';
  const rrTxt=p&&p.ok?'風報比 '+rr+' 通過':'風報比 '+rr+' 不足';
  const prices=p&&p.entry!=null?('進場 <b>'+pkF(p.entry)+'</b>　停損 <b>'+pkF(p.stop)+'</b>　目標 <b>'+pkF(p.target)+'</b>'):'進場／停損／目標：無合格計畫';
  const status=v.kind==='hot'?(r.why2||''):(r.status||'')+(r.why2?'（'+r.why2+'）':'');
  return '<details class="dec-stk"><summary><div class="l1"><span class="vb '+vb+'">'+v.verdict+'</span>'+sb
    +'<span class="nm">'+decEsc(x.name)+'</span><span class="cd">'+decEsc(x.id)+'</span><span class="cd">'+decEsc(x.grp)+'・'+decEsc(v.label)+'</span></div>'
    +'<div class="l2">'+decEsc(v.why)+'｜'+decEsc(decPos(x))+'｜'+decEsc(decRhyme(x))+'｜'+rrTxt+'</div>'
    +'<div class="l3">現價 '+pkF(x.price)+'　'+prices+'</div></summary>'
    +'<div class="dt">來源：精選3+5 '+src+(status?'　狀態：'+decEsc(status):'')
    +(p&&p.basis?'<br>停損依據：'+decEsc(p.basis)+(p.dist!=null?'（距離 '+(p.dist*100).toFixed(1)+'%）':''):'')
    +(p&&p.blocker?'<br>目標前壓力／支撐：'+decEsc(p.blocker[1])+' '+pkF(p.blocker[0]):'')
    +'<br>日線 '+decEsc(x.d)+'　週線 '+decEsc(x.w)+(x.wkenv?'（'+decEsc(x.wkenv)+'）':'')+'　量比 '+x.vr+'　乖離20 '+x.b20.toFixed(1)+'%'
    +(p&&p.reason?'<br>'+decEsc(p.reason):'')
    +'<br>判斷：買＝多方＋大盤綠燈＋現價可進＋風報比通過；等＝條件接近但要等價格到位（空方一律先列等）；避＝大盤未亮綠燈的多方，或口訣偏空。皆為系統自算，僅供參考。</div></details>';
}
function renderDecide(){
  const m=document.getElementById('decMain'); if(!m) return;
  if(!DEC_TRIED && !DEC_BUSY){ decLoad(false); }
  let h='<div class="dec-wrap"><div class="dec-h"><span>🧭 今日決策</span><button class="dec-refresh" onclick="decLoad(true)"'+(DEC_BUSY?' disabled':'')+'>'+(DEC_BUSY?'計算中…':'↻ 重新整理')+'</button></div>';
  if(DEC_BUSY || (!DEC_TRIED)){
    h+='<div class="loading">'+(DEC_MSG||PKMSG||'載入中…')+'<br>第一次開啟若伺服器剛醒來，可能要等 30～90 秒。</div></div>';
    m.innerHTML=h; return;
  }
  const M=MKT||{}, sig=M['收盤價訊號']||{}, kp=M['關鍵價位']||{};
  const L=decLight();
  // ── 第 1 關 ──
  h+='<div class="dec-gate"><div class="dec-q">第 1 關：大盤能不能做多？</div>';
  if(!MKT || M.__src==='preview'){
    h+='<div class="dec-light y"><span class="dot">🟡</span><span>無大盤資料<small>讀不到大盤資料，請按「↻ 重新整理」再試</small></span></div>';
  } else {
    h+='<div class="dec-light '+L.k+'"><span class="dot">'+L.dot+'</span><span>'+L.t+'<small>日線收盤價訊號：'+decEsc(sig['日線']||'—')+(sig['日線天數']?'（第 '+sig['日線天數']+' 天）':'')+'　波段方向：'+decEsc(M['波段方向']||'—')+'</small></span></div>';
    const inm=(sig['日線']==='買進'||sig['日線']==='持有');
    h+='<div class="dec-line">'+(inm?'明日收盤跌破 <b>'+rg(sig,'賣出關卡','−')+'</b> → 賣出':'買進觸發：明日收盤突破 <b>'+rg(sig,'買進關卡','−')+'</b>')
      +'　賣出線 <b>'+rg(sig,'賣出關卡','−')+'</b><br>短線轉強 <b>'+rg(kp,'短線轉強','−')+'</b>　短線轉弱 <b>'+rg(kp,'短線轉弱','−')+'</b>　（加權指數收盤 '+rg(M,'收盤','−')+'）</div>';
    if(M['操作基調']) h+='<div class="dec-sub">'+decEsc(M['操作基調'])+'</div>';
  }
  const md=(MKT&&MKT['日期'])||'', sd=decStockDate();
  let stale='兩邊同日';
  if(md&&sd&&md!==sd) stale='<span class="dec-warn">⚠ 日期不同：'+(md<sd?'大盤資料較舊':'個股資料較舊')+'</span>';
  h+='<div class="dec-sub">大盤資料日 '+decEsc(md||'—')+'／個股資料日 '+decEsc(sd||'—')+'　'+stale+'</div>';
  const green=(L.k==='g' && MKT && M.__src!=='preview');
  if(!green && MKT && M.__src!=='preview') h+='<div class="dec-stop'+(L.k==='y'?' y':'')+'">'+decEsc(L.stopMsg||'大盤偏弱：控制小倉')+'</div>';
  h+='</div>';
  if(DEC_ERR) h+='<div class="empty">'+decEsc(DEC_ERR)+'</div>';
  // ── 第 2、3 關 ──
  let g23='';
  const R=PKRES;
  g23+='<div class="dec-gate"><div class="dec-q">第 2 關：錢在哪個族群？</div>';
  if(!R){ g23+='<div class="dec-sub">'+(PKBUSY?decEsc(PKMSG||'計算中…'):'尚無精選3+5 計算結果')+'</div>'; }
  else {
    const mains=(R.ranked||[]).filter(v=>v[1].tag==='主流' && v[1].n>=PK.MIN_GROUP).slice(0,3);
    if(!mains.length){
      const top=(R.ranked||[]).find(v=>v[1].n>=PK.MIN_GROUP)||(R.ranked||[])[0];
      g23+='<div class="dec-line">今天沒有符合「主流（≥3檔）」條件的族群'+(top?'（分數最高：'+decEsc(top[0])+' '+top[1].score+' 分，判定 '+decEsc(top[1].tag)+'）':'')+'。</div>';
    } else {
      mains.forEach(([k,g],i)=>{
        const rep=(R.groupReps&&R.groupReps[k]&&R.groupReps[k].items&&R.groupReps[k].items[0])||null;
        let repHtml='';
        if(rep){
          const x=rep.x, p=rep.plan;
          repHtml='<div class="dec-rep-line">👑 代表強股：<b>'+decEsc(x.id)+' '+decEsc(x.name)+'</b>　收 '+pkF(x.price)+'（'+(x.chg>=0?'+':'')+x.chg.toFixed(1)+'%）｜RS20 '+(x.rs20>=0?'+':'')+x.rs20.toFixed(1)+'%｜距MA20 '+(x.b20>=0?'+':'')+x.b20.toFixed(1)+'%'
            +(p?('｜進 <b>'+pkF(p.entry)+'</b> / 標 <b>'+pkF(p.target)+'</b> / 損 <b>'+pkF(p.stop)+'</b>'):'')+'</div>';
        }
        g23+='<div class="dec-grp"><span class="nm">'+(i+1)+'. '+decEsc(k)+'</span><span class="sc">'+g.score+' 分</span>'
          +'<div class="dec-sub">理由：'+g.n+' 檔中 '+Math.round(g.above60)+'% 站上季線，相對大盤強弱 RS20 '+(g.rs20>=0?'+':'')+g.rs20.toFixed(1)+'%</div>'+repHtml+'</div>';
      });
    }
  }
  g23+='</div>';
  g23+='<div class="dec-gate"><div class="dec-q">第 3 關：這檔能不能買？</div>';
  if(R){
    const rows=decRows();
    const nPick=(R.picks||[]).length;
    g23+='<div class="dec-sub">'+(R.reg?'盤勢 '+decEsc(R.reg.regime)+'。':'')+(nPick?'精選3+5 共 '+nPick+' 檔':'精選3+5 今天沒有通過全部條件的標的')
      +(nPick<5?'，不足 5 檔的部分由精選3+5 的觀察名單補上（標「觀察」）':'')+'。點一列可看細節。</div>';
    if(!rows.length) g23+='<div class="dec-line">今天沒有可列的標的。</div>';
    else g23+='<div style="margin-top:8px">'+rows.map(decRowHtml).join('')+'</div>';
  }
  g23+='</div>';
  // v7.26：大盤偏弱不再摺疊進「僅供觀察」，直接展開並標註建議小倉
  if(!green) h+='<div class="bt-banner weak" style="margin:8px 0">⚠️ <b>'+decEsc(L.t)+'</b>｜以下多方標的照常列出，風險由 10MA／寶塔轉賣出／−7% 出場紀律控管。</div>';
  h+='<div class="dec-gate" style="border-color:#2563eb"><div class="dec-q">✅ 全市場買訊總表（不限自選・不設上限）</div>'
    +'<div class="dec-sub">三條核心門檻：寶塔買進／持有 ＋ 收盤站上 10MA ＋ 成交值 ≥ 3,000 萬；其餘全改標籤。</div>'
    +'<div style="margin-top:8px"><button class="rs-quick-btn" style="background:#1d4ed8;color:#fff;border-color:#60a5fa" onclick="moreGo(\\'buytable\\')">✅ 開啟「全市場買訊總表」'+(BT&&BT.ok?('（今日共 '+((BT.rows||[]).length)+' 檔｜新翻買進 '+(BT.stats&&BT.stats.new_buy_count||0)+' 檔）'):'（點擊載入全市場掃描）')+'</button></div></div>';
  h+=g23;
  h+='<div style="margin:10px 4px 4px;display:flex;flex-direction:column;gap:8px">'
    +'<button class="rs-quick-btn" onclick="moreGo(\\'buytable\\')">✅ 開啟全市場買訊總表（三條門檻全列・篩選與排序）</button>'
    +'<button class="rs-quick-btn" onclick="moreGo(\\'rs\\')">🎯 開啟 RS 主流多空雷達（全市場不限檔數＋主流標籤）</button>'
    +'<button class="rs-quick-btn" onclick="moreGo(\\'ignition\\')">🔥 開啟族群同步點火雷達（個股點火即列・不要求創20日高）</button>'+'<button class="rs-quick-btn" onclick="moreGo(\\'rebound\\')">🔄 開啟跌深反彈候選（全市場跌深 ≥20%・PCB 必掃）</button>'+'<button class="rs-quick-btn" onclick="moreGo(\\'bottomvol\\')">🔋 開啟底量超頂量（觀察名單，不是買訊）</button>'+'<button class="rs-quick-btn" onclick="moreGo(\\'futlight\\')">🚦 開啟布林期貨多空燈（60分 240T／120T ＋ 三週期22T布林）</button></div>';
  h+='<div class="dec-sub" style="margin:4px 4px 0">所有燈號、分數、價位、風報比都是系統自動計算，不是保證。詳細表格請到「更多 → 精選3+5」或「🎯 RS主流多空雷達」。</div></div>';
  m.innerHTML=h;
}
// ── 導覽 ──
function setNav(v){
  const more=['dash','more'].includes(v) || (v==='track' && !!xtab);
  document.querySelectorAll('.bottomnav button').forEach(b=>{
    const dv=b.dataset.view;
    b.classList.toggle('on', dv===v || (dv==='more' && more));
  });
}
function showOnly(id){
  ['main','decMain','mktMain','dashMain','rptMain'].forEach(k=>{ const e=document.getElementById(k); if(e) e.style.display=(k===id)?'block':'none'; });
  document.getElementById('tabs').style.display = (id==='main')?'flex':'none';
  document.getElementById('trackBtns').style.display = (id==='main')?'flex':'none';
}
const _selectView710 = selectView;
selectView = function(v){
  if(v==='decide'){
    DEC_VIEW='decide'; showOnly('decMain'); setNav('decide'); window.scrollTo(0,0); renderDecide(); return;
  }
  if(v==='more'){ openMore(); return; }
  DEC_VIEW=v;
  if(v==='track' || v==='大盤' || v==='dash'){
    _selectView710(v);
    const d=document.getElementById('decMain'); if(d) d.style.display='none';
    setNav(v);
    return;
  }
  _selectView710(v);
};
function openMore(){
  renderMore();
  document.getElementById('moreOverlay').classList.add('open');
}
function closeMore(e){ if(!e || e.target===document.getElementById('moreOverlay')) document.getElementById('moreOverlay').classList.remove('open'); }
function moreGo(k){
  document.getElementById('moreOverlay').classList.remove('open');
  if(k==='dash'){ selectView('dash'); return; }
  if(k==='rpt'){
    DEC_VIEW='rpt'; showOnly('rptMain'); setNav('more');
    if(typeof renderRpt==='function') renderRpt();
    window.scrollTo(0,0); return;
  }
  selectView('track');
  if(k==='groups'){ xtab=null; render(); setNav('track'); return; }
  xsw(k);
  setNav('more');
}
function renderMore(){
  const box=document.getElementById('moreList'); if(!box) return;
  const cur1=(k)=> (DEC_VIEW==='track' && xtab===k) ? ' on' : '';
  let h='<div class="more-sec">分析分頁</div><div class="more-grid">'
    +'<button class="more-btn'+(DEC_VIEW==='dash'?' on':'')+'" onclick="moreGo(\\'dash\\')">📊 自選總覽</button>'
    +XTABS.map(([k,l])=>'<button class="more-btn'+cur1(k)+'" onclick="moreGo(\\''+k+'\\')">'+l+'</button>').join('')
    +'</div>';
  h+='<div class="more-sec">自選群組</div><div class="more-grid">'
    +groups.map((g,i)=>'<button class="more-btn" onclick="moreGo(\\'groups\\');sw('+i+')">'+decEsc(g.name)+'</button>').join('')
    +'</div>';
  h+='<div class="more-sec">工具</div><div class="more-grid">'
    +'<button class="more-btn" onclick="closeMore();toggleSigHelp()">❔ 訊號說明</button>'
    +'<button class="more-btn" onclick="closeMore();toggleHist()">≡ 掃描歷史</button>'
    +'<button class="more-btn" onclick="closeMore();selectView(\\'track\\');xtab=null;render();loadCloud()">⬇ 載雲端</button>'
    +'<button class="more-btn" onclick="closeMore();selectView(\\'track\\');xtab=null;render();saveCloud()">↑ 存雲端</button>'
    +'</div>';
  box.innerHTML=h;
}

render();
selectView('decide');   // v7.11：開啟時先顯示「今日決策」
window.addEventListener('load',()=>{ setTimeout(()=>loadCloud(),5000); });
</script>
</body>
</html>"""


def fa_round_price(price):
    """價格整數化：依股價區間取合理單位"""
    if price < 10:
        return round(price * 4) / 4      # 0.25為單位
    elif price < 50:
        return round(price * 2) / 2      # 0.5為單位
    elif price < 200:
        return round(price)              # 1元為單位
    elif price < 500:
        return round(price / 5) * 5     # 5元為單位
    else:
        return round(price / 10) * 10   # 10元為單位


def fa_get_data(stock, interval="1d", period="1y"):
    try:
        df = yf.download(stock, period=period, interval=interval,
                         progress=False, auto_adjust=False)
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.get_level_values(0)
        df.dropna(inplace=True)
        return df if len(df) >= 10 else None
    except Exception as e:
        print(f"  {stock} [{interval}] 下載失敗：{e}")
        return None


def fa__daily_from_60m(df60):
    try:
        if df60 is None or len(df60) == 0:
            return None
        d = df60.copy()
        if isinstance(d.columns, pd.MultiIndex):
            d.columns = d.columns.get_level_values(0)
        idx = pd.to_datetime(d.index)
        try:
            if getattr(idx, "tz", None) is not None:
                idx = idx.tz_convert("Asia/Taipei")
        except Exception:
            pass
        key = pd.to_datetime([pd.Timestamp(t).strftime("%Y-%m-%d") for t in idx])
        vol = list(d["Volume"]) if "Volume" in d.columns else [0]*len(d)
        fr = pd.DataFrame({"Open":list(d["Open"]), "High":list(d["High"]),
                           "Low":list(d["Low"]), "Close":list(d["Close"]),
                           "Volume":vol}, index=key).dropna(subset=["Close"])
        g = fr.groupby(level=0)
        return pd.DataFrame({"Open":g["Open"].first(), "High":g["High"].max(),
                             "Low":g["Low"].min(), "Close":g["Close"].last(),
                             "Volume":g["Volume"].sum()}).sort_index()
    except Exception:
        return None


def fa_patch_daily_with_60m(df_daily, df60):
    """若日線缺最新交易日，用60分K聚合的日K補上；回傳(補好的df, 是否有補)"""
    try:
        if df_daily is None or len(df_daily) == 0 or df60 is None:
            return df_daily, False
        dd = fa__daily_from_60m(df60)
        if dd is None or len(dd) == 0:
            return df_daily, False
        last_daily = pd.Timestamp(df_daily.index[-1]).strftime("%Y-%m-%d")
        newer_mask = [pd.Timestamp(t).strftime("%Y-%m-%d") > last_daily for t in dd.index]
        newer = dd[newer_mask]
        if len(newer) == 0:
            return df_daily, False
        out = df_daily.copy()
        out.index = pd.to_datetime([pd.Timestamp(t).strftime("%Y-%m-%d") for t in out.index])
        for t, row in newer.iterrows():
            out.loc[pd.Timestamp(t), ["Open","High","Low","Close","Volume"]] = \
                [row["Open"], row["High"], row["Low"], row["Close"], row["Volume"]]
        return out.sort_index(), True
    except Exception:
        return df_daily, False


def fa_add_ma(df):
    df = df.copy()
    df["MA5"]   = df["Close"].rolling(5).mean()
    df["MA10"]  = df["Close"].rolling(10).mean()
    df["MA20"]  = df["Close"].rolling(20).mean()
    df["MA60"]  = df["Close"].rolling(60).mean()   # ★新增
    df["MA120"] = df["Close"].rolling(120).mean()  # ★新增
    df["MA50"]  = df["Close"].rolling(50).mean()
    df["MA150"] = df["Close"].rolling(150).mean()
    df["MA200"] = df["Close"].rolling(200).mean()
    df["VOL5"]  = df["Volume"].rolling(5).mean()   # ★新增
    df["VOL10"] = df["Volume"].rolling(10).mean()
    df["VOL20"] = df["Volume"].rolling(20).mean()
    return df


def fa_calc_ma_inertia(df):
    if len(df) < 20:
        return "無法判斷", "−"
    recent = df.iloc[-20:]
    def count_breaks(col):
        return sum(1 for i in range(len(recent))
                   if not pd.isna(recent[col].iloc[i])
                   and float(recent["Close"].iloc[i]) < float(recent[col].iloc[i]))
    b5, b10, b20 = count_breaks("MA5"), count_breaks("MA10"), count_breaks("MA20")
    if b5  <= 2: return "5MA慣性",  "最強"
    if b10 <= 4: return "10MA慣性", "強"
    if b20 <= 6: return "20MA慣性", "普通"
    return "慣性偏弱", "弱"


def fa_check_long_term_trend(df):
    try:
        c      = float(df["Close"].iloc[-1])
        ma60   = float(df["MA60"].iloc[-1])  if not pd.isna(df["MA60"].iloc[-1])  else None
        ma120  = float(df["MA120"].iloc[-1]) if not pd.isna(df["MA120"].iloc[-1]) else None

        if ma120 and len(df) >= 10:
            ma120_prev = float(df["MA120"].iloc[-10])
            ma120_up   = ma120 > ma120_prev

            if ma120_up and c > ma120:
                return "長期多頭", True   # 價格在MA120之上，MA120向上
            if ma120_up and ma60 and c > ma60:
                return "中期多頭", True   # 價格在MA60之上，MA120向上
            if ma120_up:
                return "長線向上", True   # ★ MA120向上即保留，不強求價格位置
        return "趨勢未確立", False
    except:
        return "無法判斷", False


def fa_check_volume(df):
    try:
        vol_today = float(df["Volume"].iloc[-1])
        vol10     = float(df["VOL10"].iloc[-1])
        # 當日量 >= 500張即可進入分析（原本10日均量>=1500張太嚴格）
        return vol_today >= 500, round(vol10, 0)
    except:
        return False, 0


def fa_check_new_high(df):
    try:
        c = float(df["Close"].iloc[-1])
        if len(df) >= 61 and c > float(df["High"].iloc[-61:-1].max()): return "60日新高", True
        if len(df) >= 21 and c > float(df["High"].iloc[-21:-1].max()): return "20日新高", True
        return "−", False
    except:
        return "−", False


def fa_calc_holding_days(df):
    """
    往回掃描K棒，找最近一次不間斷持有的起點
    規則：往前掃，遇到賣訊（收盤 < 前兩日最低）就停
    那個賣訊的隔天就是持有起點
    """
    closes = [float(x) for x in df["Close"].values]
    n = len(closes)
    if n < 3:
        return 1

    hold_start = n - 1  # 預設今天才開始

    for i in range(n-1, 2, -1):
        c        = closes[i]
        prev_low = min(closes[i-1], closes[i-2])
        if c < prev_low:
            # 遇到賣訊，持有從這天的下一天開始
            hold_start = i + 1
            break
    else:
        hold_start = 3  # 資料最早起點

    holding_days = n - hold_start
    return max(holding_days, 1)


def fa_calc_tower_signal(df, in_position=None):
    """
    四種訊號：
    🔴買訊  = 今日收盤 > 前兩日最高（進場訊號）
    🟡持有  = 今日收盤 >= 前兩日最低（不動作）
    🟢賣訊  = 今日收盤 < 前兩日最低（出場訊號）
    ⬜空手  = 賣訊後尚未出現買訊（等待）

    in_position：
      True  = 已持有（輸出持有/賣訊）
      False = 空手中（輸出買訊/空手）
      None  = 不知道持倉狀態（用舊邏輯，買訊/持有/賣訊三種）
    """
    if len(df) < 3:
        return "資料不足", "−", 0

    try:
        c0        = float(df["Close"].iloc[-1])
        c1        = float(df["Close"].iloc[-2])
        c2        = float(df["Close"].iloc[-3])
        prev_high = max(c1, c2)
        prev_low  = min(c1, c2)

        # 持有天數（賣訊或買訊時才有意義）
        hold_days = fa_calc_holding_days(df)

        if in_position is True:
            # 已持有
            if c0 < prev_low:
                return "賣訊", f"收盤{fa_round_price(c0)}跌破前兩天低點{fa_round_price(prev_low)}，應出場（持有{hold_days}天）", hold_days
            else:
                return "持有", f"收盤{fa_round_price(c0)}未跌破{fa_round_price(prev_low)}，繼續持有第{hold_days}天", hold_days

        elif in_position is False:
            # 空手中
            if c0 > prev_high:
                return "買訊", f"收盤{fa_round_price(c0)}突破前兩天高點{fa_round_price(prev_high)}，可進場", hold_days
            else:
                return "空手", f"收盤{fa_round_price(c0)}介於{fa_round_price(prev_low)}～{fa_round_price(prev_high)}，等待突破", hold_days

        else:
            # 不知道持倉狀態（全市場掃描用）
            # ★ 用寶塔線狀態機從頭走一遍，判斷「進今天前」是否持有（與 App 自選一致）
            cs = [float(x) for x in df["Close"].values]
            pos = False
            for j in range(2, len(cs) - 1):          # 走到「昨天」為止
                ph = max(cs[j-1], cs[j-2]); pl = min(cs[j-1], cs[j-2])
                if   (not pos) and cs[j] > ph: pos = True
                elif pos and cs[j] < pl:       pos = False
            pos_prev = pos                            # 進入今天前是否持有

            if (not pos_prev) and c0 > prev_high:
                return "買訊", f"收盤{fa_round_price(c0)}突破前兩天高點{fa_round_price(prev_high)}，今日進場", 1
            elif pos_prev and c0 < prev_low:
                return "賣訊", f"收盤{fa_round_price(c0)}跌破前兩天低點{fa_round_price(prev_low)}，今日出場（持有{hold_days}天）", hold_days
            elif pos_prev:
                return "持有", f"收盤{fa_round_price(c0)}未跌破{fa_round_price(prev_low)}，續抱第{hold_days}天", hold_days
            else:
                return "空手", f"收盤{fa_round_price(c0)}空手等待，站上{fa_round_price(prev_high)}才進場", hold_days

    except:
        return "無法判斷", "−", 0


def fa_detect_consolidation(df):
    """
    偵測整理平台
    偵測兩種時間長度：短期10天、中期20天
    條件：
    1. 振幅 < 15%（價格壓縮）
    2. 量能平穩（最大量不超過均量2.5倍）
    3. 今日收盤突破平台上緣 → 追價訊號
    回傳：找到的所有平台清單
    """
    results = []

    for period in [10, 20]:
        if len(df) < period + 2:
            continue

        # 整理區間：不含今日，往前數N天
        window     = df["Close"].iloc[-(period+1):-1]
        vol_window = df["Volume"].iloc[-(period+1):-1]

        platform_high = float(window.max())
        platform_low  = float(window.min())

        if platform_low <= 0:
            continue

        # 振幅 < 15%
        amplitude = (platform_high - platform_low) / platform_low * 100
        if amplitude > 15:
            continue

        # 量能平穩：最大量不超過均量2.5倍
        vol_mean   = float(vol_window.mean())
        vol_max    = float(vol_window.max())
        if vol_mean <= 0:
            continue
        vol_stable = vol_max < vol_mean * 2.5
        if not vol_stable:
            continue

        # 今日收盤是否突破平台上緣
        today_close  = float(df["Close"].iloc[-1])
        breakout     = today_close > platform_high

        results.append({
            "平台天數": period,
            "平台上緣": fa_round_price(platform_high),
            "平台下緣": fa_round_price(platform_low),
            "平台振幅": round(amplitude, 1),
            "突破訊號": breakout,
            "追價點":   fa_round_price(platform_high),
            "停損點":   fa_round_price(platform_low * 0.98),
        })

    return results


def fa_calc_smart_stoploss(df):
    """
    5MA慣性  → 停損 = MA5  略下方（跌破5日線出場）
    10MA慣性 → 停損 = MA10 略下方（跌破10日線出場）
    20MA慣性 → 停損 = MA20 略下方（跌破20日線出場）
    慣性偏弱  → 爆量K棒低點 → 整理平台下緣 → MA20備援
    所有結果套用 fa_round_price 整數化
    """
    ma_in, _ = fa_calc_ma_inertia(df)
    c  = float(df["Close"].iloc[-1])
    ma5  = float(df["MA5"].iloc[-1])  if not pd.isna(df["MA5"].iloc[-1])  else None
    ma10 = float(df["MA10"].iloc[-1]) if not pd.isna(df["MA10"].iloc[-1]) else None
    ma20 = float(df["MA20"].iloc[-1]) if not pd.isna(df["MA20"].iloc[-1]) else None

    if "5MA"  in ma_in and ma5  and ma5  < c: return fa_round_price(ma5  * 0.99), "跌破5MA"
    if "10MA" in ma_in and ma10 and ma10 < c: return fa_round_price(ma10 * 0.99), "跌破10MA"
    if "20MA" in ma_in and ma20 and ma20 < c: return fa_round_price(ma20 * 0.99), "跌破20MA"

    # 慣性偏弱 → 爆量K棒低點（★V27：距離超過12%視為遠在天邊，不採用，改走平台/均線）
    vol20_v = float(df["VOL20"].iloc[-1]) if not pd.isna(df["VOL20"].iloc[-1]) else None
    if vol20_v:
        mask = df["Volume"].iloc[-20:] > vol20_v * 1.5
        if mask.any():
            vol_low = float(df["Low"].iloc[-20:][mask].min())
            if (not np.isnan(vol_low) and vol_low < c
                    and (c - vol_low) / c <= 0.12):
                return fa_round_price(vol_low * 0.99), "爆量K棒低點"

    # → 整理平台下緣
    try:
        cons = fa_detect_consolidation(df)
        bp   = next((r for r in cons if r["突破訊號"]), None)
        if bp and bp["停損點"] < c:
            return fa_round_price(bp["停損點"]), "平台下緣"
    except:
        pass

    # → MA20備援
    if ma20 and ma20 < c: return fa_round_price(ma20 * 0.99), "跌破20MA（備援）"
    if ma10 and ma10 < c: return fa_round_price(ma10 * 0.99), "跌破10MA（備援）"
    if ma5  and ma5  < c: return fa_round_price(ma5  * 0.99), "跌破5MA（備援）"
    return fa_round_price(c * 0.95), "5%備援"


def fa_is_breakout_today(df):
    try:
        c     = float(df["Close"].iloc[-1])
        yc    = float(df["Close"].iloc[-2])
        h     = float(df["High"].iloc[-1])
        v     = float(df["Volume"].iloc[-1])
        vol20 = float(df["VOL20"].iloc[-1]) if not pd.isna(df["VOL20"].iloc[-1]) else None
        if vol20 is None: return False
        chg   = (c - yc) / yc * 100
        vol_x = v / vol20
        _, is_nh = fa_check_new_high(df)
        return chg > 7 and vol_x >= 2.0 and is_nh and c >= h * 0.97
    except:
        return False


def fa_analyze_60m(df60):
    result = {"wave_pos":"無法判斷","pullback":"無法判斷","target":None}
    if df60 is None or len(df60) < 20: return result
    df60 = fa_add_ma(df60)
    c  = float(df60["Close"].iloc[-1])
    hi = float(df60["High"].max()); lo = float(df60["Low"].min()); rng = hi - lo
    if rng > 0:
        pos = (c - lo) / rng
        result["wave_pos"] = "初段" if pos < 0.35 else ("中段" if pos < 0.65 else "末段")
    rh = float(df60["High"].iloc[-30:].max()); rl = float(df60["Low"].iloc[-15:].min())
    if rh > 0:
        pb = (rh - rl) / rh
        result["pullback"] = "健康" if pb <= 0.38 else ("正常" if pb <= 0.5 else "偏深")
    try:
        mid  = len(df60) // 2
        wave = float(df60["High"].iloc[:mid].max()) - float(df60["Low"].iloc[:mid].min())
        base = float(df60["Low"].iloc[-20:].min())
        tgt  = base + wave
        result["target"] = fa_round_price(tgt) if tgt > c else None
    except:
        pass
    return result


def fa_merge_sr(df):
    """
    支撐壓力計算：完全基於技術分析
    壓力：1.前高  2.爆量K棒高點
    支撐：1.前低  2.均線位置  3.爆量K棒低點  4.整理平台下緣
    最後做價格整數化
    """
    c     = float(df["Close"].iloc[-1])
    vol20 = float(df["VOL20"].iloc[-1]) if not pd.isna(df["VOL20"].iloc[-1]) else None

    ma5   = float(df["MA5"].iloc[-1])  if not pd.isna(df["MA5"].iloc[-1])  else None
    ma10  = float(df["MA10"].iloc[-1]) if not pd.isna(df["MA10"].iloc[-1]) else None
    ma20  = float(df["MA20"].iloc[-1]) if not pd.isna(df["MA20"].iloc[-1]) else None

    # ── 壓力計算 ──
    # 1. 近20日前高
    recent_high = float(df["High"].iloc[-20:].max())

    # 2. 爆量K棒高點（近60日）
    vol_high = None
    if vol20:
        mask = df["Volume"].iloc[-60:] > vol20 * 1.5
        if mask.any():
            vh = float(df["High"].iloc[-60:][mask].max())
            if not np.isnan(vh):
                vol_high = vh

    # 壓力取：前高 和 爆量高點 中較近現價的那個
    r_candidates = [p for p in [recent_high, vol_high] if p and p >= c * 0.98]
    if r_candidates:
        r1_raw = min(r_candidates)  # 最近的壓力
        r2_raw = max(r_candidates)  # 較遠的壓力
    else:
        r1_raw = recent_high
        r2_raw = recent_high * 1.05

    # ── 支撐計算 ──
    # 1. 近20日前低
    recent_low = float(df["Low"].iloc[-20:].min())

    # 2. 最近在現價以下的均線（最強支撐）
    ma_supports = [m for m in [ma5, ma10, ma20] if m and m < c]
    ma_support  = max(ma_supports) if ma_supports else None

    # 3. 爆量K棒低點（近20日，不抓太舊的）
    vol_low = None
    if vol20:
        mask = df["Volume"].iloc[-20:] > vol20 * 1.5
        if mask.any():
            vl = float(df["Low"].iloc[-20:][mask].min())
            if not np.isnan(vl):
                vol_low = vl

    # 4. 整理平台下緣
    platform_low = None
    try:
        cons = fa_detect_consolidation(df)
        bp   = next((r for r in cons if r["突破訊號"]), None)
        if bp:
            platform_low = bp["停損點"]
    except:
        pass

    # 支撐取：在現價10%以內的支撐才算（太遠的沒意義）
    s_candidates = [s for s in [ma_support, vol_low, platform_low, recent_low]
                    if s and s < c and s > c * 0.90]
    if s_candidates:
        s1_raw = max(s_candidates)  # 最近的支撐（最高）
        s2_raw = min(s_candidates)  # 較遠的支撐（最低）
    elif ma_support:
        # 退而求其次用均線
        s1_raw = ma_support
        s2_raw = ma_support * 0.97
    else:
        s1_raw = c * 0.95
        s2_raw = c * 0.92

    # ── 價格整數化（使用全域 fa_round_price）──
    r1 = fa_round_price(min(r1_raw, r2_raw))
    r2 = fa_round_price(max(r1_raw, r2_raw))
    s1 = fa_round_price(max(s1_raw, s2_raw))
    s2 = fa_round_price(min(s1_raw, s2_raw))

    # 確保不重疊
    if r1 == r2: r2 = fa_round_price(r1 * 1.02)
    if s1 == s2: s2 = fa_round_price(s1 * 0.98)

    return (r1, r2), (s2, s1)


def fa_analyze_weekly_env(df_daily):
    """週線環境：週寶塔狀態機、週MACD紅綠柱、5週線、本週K棒型態"""
    try:
        dfw = df_daily.resample("W-FRI").agg(
            {"Open": "first", "High": "max", "Low": "min",
             "Close": "last", "Volume": "sum"}).dropna()
        if len(dfw) < 15:
            return {"狀態": "資料不足", "文字": "週線：資料不足，無法判斷", "wma5": None}

        closes = [float(x) for x in dfw["Close"].values]
        c = closes[-1]

        # 週線寶塔狀態機（空手→突破前兩週高才翻多→跌破前兩週低才翻空）
        pos = False
        for j in range(2, len(closes)):
            ph_ = max(closes[j-1], closes[j-2])
            pl_ = min(closes[j-1], closes[j-2])
            if (not pos) and closes[j] > ph_:
                pos = True
            elif pos and closes[j] < pl_:
                pos = False
        tower_w = "續強" if pos else "續弱"

        # 週MACD（紅綠柱與擴大/收斂）
        ema12 = dfw["Close"].ewm(span=12, adjust=False).mean()
        ema26 = dfw["Close"].ewm(span=26, adjust=False).mean()
        dif   = ema12 - ema26
        macd9 = dif.ewm(span=9, adjust=False).mean()
        hist  = dif - macd9
        h0 = float(hist.iloc[-1])
        h1 = float(hist.iloc[-2]) if len(hist) >= 2 else 0.0
        dif0 = float(dif.iloc[-1])
        if h0 > 0:
            macd_txt = "MACD紅柱" + ("擴大" if h0 > h1 else "收斂")
        else:
            macd_txt = "MACD綠柱" + ("擴大" if h0 < h1 else "收斂")
        dif_txt = f"DIF {round(dif0, 2)}{'（零軸上）' if dif0 > 0 else '（零軸下）'}"

        # 5週線
        wma5_s = dfw["Close"].rolling(5).mean()
        wma5 = float(wma5_s.iloc[-1]) if not pd.isna(wma5_s.iloc[-1]) else None
        wma5_txt = ""
        if wma5:
            wma5_txt = f"收盤{'站上' if c >= wma5 else '跌破'}5週線({fa_round_price(wma5)})"

        # 本週K棒型態
        o = float(dfw["Open"].iloc[-1]); h = float(dfw["High"].iloc[-1]); l = float(dfw["Low"].iloc[-1])
        body  = abs(c - o)
        lower = min(c, o) - l
        upper = h - max(c, o)
        if lower > max(body, 0.0001) * 1.5 and lower > upper:
            k_txt = "本週留長下影線，急殺有買盤承接"
        elif upper > max(body, 0.0001) * 1.5 and upper > lower:
            k_txt = "本週留長上影線，高檔出現賣壓"
        elif c >= o:
            k_txt = "本週收紅"
        else:
            k_txt = "本週收黑"

        # 綜合判定
        if pos and h0 > 0:
            status = "續強"; concl = "週線多頭結構未壞，波段方向仍是多方。"
        elif (not pos) and h0 < 0:
            status = "續弱"; concl = "週線結構轉弱，波段方向偏空，操作保守。"
        else:
            status = "轉折中"; concl = "週線多空訊號分歧，屬轉折觀察期。"

        text = (f"週線：寶塔{tower_w}、{macd_txt}、{dif_txt}。"
                f"{k_txt}{('、' + wma5_txt) if wma5_txt else ''}。{concl}")
        return {"狀態": status, "文字": text, "wma5": fa_round_price(wma5) if wma5 else None}
    except Exception:
        return {"狀態": "無法判斷", "文字": "週線：計算失敗", "wma5": None}


def fa_detect_reversal_candle(df):
    """關鍵反轉K偵測：急跌段出現「大漲＋爆量＋收在當日高點附近」
    成立時，該K棒低點＝本波最重要的結構支撐，停損自動改用它"""
    try:
        if len(df) < 22:
            return (False, None, "")
        t = df.iloc[-1]
        c = float(t["Close"]); h = float(t["High"]); l = float(t["Low"]); v = float(t["Volume"])
        yc = float(df["Close"].iloc[-2])
        vol20 = float(df["VOL20"].iloc[-1]) if not pd.isna(df["VOL20"].iloc[-1]) else None
        if not vol20 or yc <= 0:
            return (False, None, "")
        chg = (c - yc) / yc * 100
        h20 = float(df["High"].iloc[-21:-1].max())
        prior_drop = (h20 - yc) / h20 * 100 if h20 > 0 else 0   # 反轉前的跌幅

        cond = (chg >= 4 and v > vol20 * 1.5
                and (h - l) > 0 and (h - c) / (h - l) <= 0.15
                and prior_drop >= 12)
        if cond:
            txt = (f"急跌{round(prior_drop, 1)}%後出現關鍵反轉K"
                   f"（+{round(chg, 1)}%爆量收最高），低點{fa_round_price(l)}成為新結構支撐")
            return (True, l, txt)
        return (False, None, "")
    except Exception:
        return (False, None, "")


def fa_analyze_60m_detail(df60):
    """60分結構：均線位置、MACD柱收斂/擴大、寶塔狀態"""
    try:
        if df60 is None or len(df60) < 30:
            return {"文字": "60分：資料不足", "寶塔": "−"}
        d = df60.copy()
        d["MA20"] = d["Close"].rolling(20).mean()
        c = float(d["Close"].iloc[-1])
        ma20 = float(d["MA20"].iloc[-1]) if not pd.isna(d["MA20"].iloc[-1]) else None

        # 60分寶塔狀態機
        closes = [float(x) for x in d["Close"].values]
        pos = False
        for j in range(2, len(closes)):
            ph_ = max(closes[j-1], closes[j-2]); pl_ = min(closes[j-1], closes[j-2])
            if (not pos) and closes[j] > ph_:
                pos = True
            elif pos and closes[j] < pl_:
                pos = False
        tower60 = "翻多" if pos else "仍偏弱"

        # 60分MACD柱
        ema12 = d["Close"].ewm(span=12, adjust=False).mean()
        ema26 = d["Close"].ewm(span=26, adjust=False).mean()
        dif = ema12 - ema26
        macd9 = dif.ewm(span=9, adjust=False).mean()
        hist = dif - macd9
        h0 = float(hist.iloc[-1])
        h3 = float(hist.iloc[-4]) if len(hist) >= 4 else h0
        if h0 < 0 and h0 > h3:
            macd_txt = "綠柱收斂、DIF勾頭"
        elif h0 < 0:
            macd_txt = "綠柱仍在擴大"
        elif h0 > 0 and h0 >= h3:
            macd_txt = "紅柱擴大"
        else:
            macd_txt = "紅柱收斂"

        if ma20:
            ma_txt = f"{'站回20T均線上方' if c >= ma20 else '仍在20T均線下方'}({fa_round_price(ma20)})"
        else:
            ma_txt = "均線無法計算"

        text = f"60分：{ma_txt}、MACD{macd_txt}、寶塔{tower60}。"
        return {"文字": text, "寶塔": tower60}
    except Exception:
        return {"文字": "60分：計算失敗", "寶塔": "−"}


def fa_analyze_today_candle(df):
    """當日K棒：漲跌幅、量增倍數、收盤位置（取代看不到的內外盤）"""
    try:
        t = df.iloc[-1]
        c = float(t["Close"]); h = float(t["High"]); l = float(t["Low"]); v = float(t["Volume"])
        yc = float(df["Close"].iloc[-2])
        vol20 = float(df["VOL20"].iloc[-1]) if not pd.isna(df["VOL20"].iloc[-1]) else None
        chg = round((c - yc) / yc * 100, 2) if yc > 0 else 0
        vr = round(v / vol20, 1) if vol20 and vol20 > 0 else None
        rng = max(h - l, 0.000001)

        pos_ratio = (c - l) / rng
        if (h - c) / rng <= 0.1:
            pos_txt = "收在最高點附近"
        elif pos_ratio <= 0.1:
            pos_txt = "收在最低點附近"
        elif pos_ratio >= 0.7:
            pos_txt = "收在高檔區"
        elif pos_ratio <= 0.3:
            pos_txt = "收在低檔區"
        else:
            pos_txt = "收在中段"

        if vr is None:
            vol_txt = "量能無法計算"
        elif vr >= 1.3:
            vol_txt = f"量增{vr}倍"
        elif vr <= 0.7:
            vol_txt = f"量縮（{vr}倍）"
        else:
            vol_txt = f"量平（{vr}倍）"

        chg_txt = f"{'+' if chg >= 0 else ''}{chg}%"

        strength = ""
        if chg >= 3 and vr and vr >= 1.3 and (h - c) / rng <= 0.1:
            strength = "尾盤強勢、買盤積極"
        elif chg <= -3 and vr and vr >= 1.3 and pos_ratio <= 0.1:
            strength = "尾盤弱勢、賣壓沉重"

        text = f"當日：{chg_txt}、{vol_txt}、{pos_txt}。" + (strength + "。" if strength else "")
        return {"文字": text}
    except Exception:
        return {"文字": "當日：資料計算失敗"}


def fa_build_sr_labeled(df, rev_low=None):
    """帶身分標籤的分層撐壓
    支撐來源：關鍵反轉K低點、爆量K棒低點、現價下方均線、整理平台下緣、近20日前低
    壓力來源：前兩日高（寶塔翻多點）、現價上方均線、近20日前高、爆量K棒高點、波段前高（60日高）
    （照長期規則：絕不用 pivot point 公式）"""
    c = float(df["Close"].iloc[-1])
    vol20 = float(df["VOL20"].iloc[-1]) if not pd.isna(df["VOL20"].iloc[-1]) else None

    ma_map = {}
    for nm, col in [("5日線", "MA5"), ("10日線", "MA10"), ("20日線", "MA20"), ("季線", "MA60")]:
        if col in df.columns and not pd.isna(df[col].iloc[-1]):
            ma_map[nm] = float(df[col].iloc[-1])

    sup_raw = []
    res_raw = []

    # 寶塔關鍵價
    try:
        ph = max(float(df["Close"].iloc[-2]), float(df["Close"].iloc[-3]))
        pl = min(float(df["Close"].iloc[-2]), float(df["Close"].iloc[-3]))
    except Exception:
        ph = pl = None

    # ── 支撐候選 ──
    if rev_low:
        sup_raw.append((float(rev_low), "關鍵反轉K低點，本波最重要結構支撐"))
    if vol20:
        mask = df["Volume"].iloc[-20:] > vol20 * 1.5
        if mask.any():
            vl = float(df["Low"].iloc[-20:][mask].min())
            if not np.isnan(vl):
                sup_raw.append((vl, "近20日爆量K棒低點"))
    for nm, v0 in ma_map.items():
        if v0 < c:
            sup_raw.append((v0, nm))
    if len(df) >= 20:
        sup_raw.append((float(df["Low"].iloc[-20:].min()), "近20日前低"))
    try:
        cons = fa_detect_consolidation(df)
        bp = next((x for x in cons if x["突破訊號"]), None)
        if bp:
            sup_raw.append((float(bp["平台下緣"]), "整理平台下緣"))
    except Exception:
        pass

    # ── 壓力候選 ──
    if ph and ph > c:
        res_raw.append((ph, "前兩日高，寶塔線翻多點"))
    for nm, v0 in ma_map.items():
        if v0 > c:
            res_raw.append((v0, nm))
    if len(df) >= 21:
        h20 = float(df["High"].iloc[-21:-1].max())
        if h20 > c:
            res_raw.append((h20, "近20日前高"))
    if vol20:
        mask = df["Volume"].iloc[-60:] > vol20 * 1.5
        if mask.any():
            vh = float(df["High"].iloc[-60:][mask].max())
            if not np.isnan(vh) and vh > c:
                res_raw.append((vh, "爆量K棒高點"))
    if len(df) >= 60:
        far_h = float(df["High"].iloc[-60:].max())
        if far_h > c:
            res_raw.append((far_h, "波段前高"))

    def _merge(raw, reverse):
        """整數化＋去重：1.5%以內視為同一價位，身分標籤用＋合併"""
        items = []
        for p, lbl in raw:
            rp = fa_round_price(p)
            merged = False
            for it in items:
                if it[0] > 0 and abs(rp - it[0]) / it[0] <= 0.015:
                    if lbl not in it[1]:
                        it[1].append(lbl)
                    merged = True
                    break
            if not merged:
                items.append([rp, [lbl]])
        items.sort(key=lambda x: x[0], reverse=reverse)
        return [(p, "＋".join(ls)) for p, ls in items]

    supports = _merge([x for x in sup_raw if x[0] < c and x[0] > c * 0.75], reverse=True)[:3]
    resists  = _merge([x for x in res_raw if x[0] > c], reverse=False)[:3]

    far = fa_round_price(float(df["High"].iloc[-60:].max())) if len(df) >= 60 else None
    return {"支撐": supports, "壓力": resists,
            "ph": fa_round_price(ph) if ph else None,
            "pl": fa_round_price(pl) if pl else None,
            "波段前高": far}


def fa_get_tomorrow_signal(df_daily, df5):
    today     = df_daily.iloc[-1]
    yesterday = df_daily.iloc[-2]
    c  = float(today["Close"]);  h = float(today["High"])
    l  = float(today["Low"]);    o = float(today["Open"])
    yc = float(yesterday["Close"]); v = float(today["Volume"])
    vol20 = float(df_daily["VOL20"].iloc[-1]) if not pd.isna(df_daily["VOL20"].iloc[-1]) else None
    ma5   = float(df_daily["MA5"].iloc[-1])   if not pd.isna(df_daily["MA5"].iloc[-1])   else None

    tail_bull = tail_bear = False
    if df5 is not None and len(df5) >= 6:
        tail = df5.iloc[-6:]
        tv = [float(tail["Volume"].iloc[i]) for i in range(6)]
        tc = [float(tail["Close"].iloc[i])  for i in range(6)]
        tail_bull = tv[-1] > tv[0] and tc[-1] > tc[0]
        tail_bear = tv[-1] < tv[0] and tc[-1] < tc[0]

    close_strong = c >= h * 0.97
    close_weak   = c <= l * 1.03
    vol_surge    = vol20 and v > vol20 * 1.3
    vol_shrink   = vol20 and v < vol20 * 0.7
    ma5_up = ma5 and len(df_daily) >= 6 and float(df_daily["MA5"].iloc[-1]) > float(df_daily["MA5"].iloc[-3])
    ma5_dn = ma5 and len(df_daily) >= 6 and float(df_daily["MA5"].iloc[-1]) < float(df_daily["MA5"].iloc[-3])

    # ★ V27.1：明日多方計畫改用結構撐壓＋風報比檢查（取代固定百分比）
    def _bull_plan(e0):
        """目標＝明日漲停內最近的結構壓力；停損＝進場下方最近的結構支撐
        風報比 < 1 → 不追價，改成回踩支撐再接"""
        try:
            sr_t = fa_build_sr_labeled(df_daily)
        except Exception:
            sr_t = {"支撐": [], "壓力": []}
        lu = fa_round_price(c * 1.10)
        ld = fa_round_price(c * 0.90)
        ups = [p for p, _l in sr_t.get("壓力", []) if e0 * 1.01 < p <= lu]
        dns = [p for p, _l in sr_t.get("支撐", []) if ld <= p < e0]
        target = ups[0] if ups else lu
        if dns:
            stop_b = dns[0]
        else:
            stop_b = fa_round_price(min(float(df_daily["Low"].iloc[-1]), e0 * 0.97))
        rr_b = 0
        if e0 > stop_b and target > e0:
            rr_b = round((target - e0) / (e0 - stop_b), 1)
        if rr_b >= 1:
            act = f"開盤站穩{e0}可進，目標{target}，跌破{stop_b}出（風報比1:{rr_b}）"
            return e0, target, stop_b, act
        # 風報比不足 → 不追價，回踩支撐再接（停損貼在支撐下方：跌破支撐＝看錯）
        if dns:
            e2 = dns[0]
            stop2 = fa_round_price(e2 * 0.99)
            rr2 = round((target - e2) / (e2 - stop2), 1) if e2 > stop2 and target > e2 else 0
            if rr2 >= 1:
                act = (f"壓力{target}太近、追價風報比僅1:{rr_b}不划算；"
                       f"改回踩{e2}再進，目標{target}，跌破{stop2}（跌破支撐）出（風報比1:{rr2}）")
                return e2, target, stop2, act
        act = f"壓力{target}太近、風報比僅1:{rr_b}，明日不追價，觀望為宜"
        return "−", target, stop_b, act

    if close_strong and tail_bull and vol_surge:
        entry, target, stop, act = _bull_plan(fa_round_price(c*1.005))
        return {"訊號":"明日續強","依據":"收盤強勢＋尾盤堆積＋放量","強訊號":True,
                "進場":entry,"目標":target,"停損":stop,
                "操作":act}
    if vol_shrink and not close_weak and tail_bull and ma5_up:
        entry, target, stop, act = _bull_plan(fa_round_price(c*1.01))
        return {"訊號":"明日轉強","依據":"縮量整理＋尾盤買盤＋MA5向上","強訊號":True,
                "進場":entry,"目標":target,"停損":stop,
                "操作":act}
    if close_weak and tail_bear and vol_surge:
        stop = fa_round_price(c*0.97)
        return {"訊號":"明日續弱","依據":"收盤弱勢＋尾盤賣壓＋放量","強訊號":True,
                "進場":"−","目標":"−","停損":stop,
                "操作":f"持股者明日開盤減碼50%，剩餘停損{stop}"}
    if close_weak and tail_bear and ma5_dn:
        stop = fa_round_price(l*0.99)
        return {"訊號":"明日轉弱","依據":"量增價跌＋尾盤破支撐＋MA5向下","強訊號":True,
                "進場":"−","目標":"−","停損":stop,
                "操作":f"持股者明日開盤跌破{stop}立即出清"}

    # ── 日線動能備援（df5 尾盤資料不足時，只用日線收盤＋量）──
    if close_strong and vol_surge:
        entry, target, stop, act = _bull_plan(fa_round_price(c*1.005))
        return {"訊號":"明日偏強","依據":"收盤強勢＋放量（日線）","強訊號":True,
                "進場":entry,"目標":target,"停損":stop,
                "操作":act}
    if close_weak and vol_surge:
        stop=fa_round_price(c*0.97)
        return {"訊號":"明日偏弱","依據":"收盤弱勢＋放量（日線）","強訊號":True,
                "進場":"−","目標":"−","停損":stop,
                "操作":f"持股者開盤減碼，跌破{stop}出清"}

    # ── 結構性備援：依寶塔線關鍵價，保證每檔都有明日計畫（強訊號=False，不進明日分頁）──
    try:
        ph = fa_round_price(max(float(df_daily["Close"].iloc[-2]), float(df_daily["Close"].iloc[-3])))
        pl = fa_round_price(min(float(df_daily["Close"].iloc[-2]), float(df_daily["Close"].iloc[-3])))
    except:
        return None
    if c > ph:
        return {"訊號":"偏多續抱","依據":"收盤站上前兩日高，趨勢偏多","強訊號":False,
                "進場":fa_round_price(c),"目標":"−","停損":pl,
                "操作":f"趨勢偏多，守{pl}（寶塔線）續抱，跌破出場；回踩不破可加碼"}
    elif c < pl:
        return {"訊號":"偏空保守","依據":"收盤跌破前兩日低，趨勢偏弱","強訊號":False,
                "進場":"−","目標":"−","停損":fa_round_price(c),
                "操作":f"轉弱保守，站回{ph}才轉多；持股者破低續抱風險高"}
    else:
        return {"訊號":"區間整理","依據":"收盤介於前兩日高低，方向待定","強訊號":False,
                "進場":ph,"目標":"−","停損":pl,
                "操作":f"站上{ph}轉多可進，跌破{pl}轉空出場，之間區間觀望"}


def fa_build_holder_advice(weekly_status, sig, rev_flag, fb_st):
    """持有者建議：以週線環境為最高層，結合日線寶塔狀態、反轉K、假跌破"""
    if weekly_status == "續強":
        if sig in ("持有", "買訊"):
            return "續抱。週線多頭未壞，沿慣性均線操作，未跌破停損不離場"
        if rev_flag:
            return "續抱。寶塔線雖未翻多，但週線續強＋出現關鍵反轉K，低檔反轉不停損"
        if fb_st == "疑似假跌破":
            return "暫不停損。量縮跌破疑似洗盤，觀察3日內能否收回前低；收回則續抱，收不回再出"
        if sig == "賣訊":
            return "減碼防守。日線出賣訊但週線未壞，可先減碼一半，站回寶塔翻多點再接回"
        return "已出場者等寶塔翻多再進；仍持有者以下方支撐為防守，跌破出場"
    if weekly_status == "續弱":
        if sig in ("賣訊", "空手"):
            return "出場為主。週線與日線同步轉弱，反彈至壓力區減碼，不留戀"
        return "嚴守停損。週線轉弱下的持有部位，跌破停損立即出場，不凹單"
    # 轉折中／無法判斷
    if sig in ("持有", "買訊"):
        return "續抱但提高警覺。週線進入轉折觀察期，停損務必執行"
    return "保守觀望。週線方向未明，等寶塔翻多且週線轉強再進場"


def fa_build_five_sections(r, df, weekly, sr):
    """組出五段式分析文字（每段為多行字串，行與行用\\n分隔）"""
    c    = r["close"]
    sig  = r["tower_sig"]
    rev_flag, rev_low, rev_txt = r.get("rev", (False, None, ""))
    stop = r["stop"]
    stop_basis = r.get("stop_basis", "−")
    ma_in = r.get("ma_in", "−")
    fb_st = r.get("fb_st", "正常")

    ph  = sr.get("ph"); far = sr.get("波段前高")
    sup = sr.get("支撐", []); res = sr.get("壓力", [])
    s1  = sup[0][0] if sup else stop
    r1  = res[0][0] if res else far

    # ── 一、波段方向 ──
    try:
        h60 = float(df["High"].iloc[-60:].max()) if len(df) >= 60 else float(df["High"].max())
        l20 = float(df["Low"].iloc[-20:].min())
        drop = round((h60 - l20) / h60 * 100, 1) if h60 > 0 else 0
    except Exception:
        h60, l20, drop = c, c, 0
    if rev_flag:
        day_line = f"日線：從波段高{fa_round_price(h60)}回檔至{fa_round_price(l20)}（約{drop}%），{rev_txt}。"
    else:
        pos_pct = (c - l20) / (h60 - l20) * 100 if h60 > l20 else 50
        pos_txt = "高檔" if pos_pct >= 70 else ("中段" if pos_pct >= 35 else "低檔")
        day_line = f"日線：波段高{fa_round_price(h60)}、近低{fa_round_price(l20)}，目前位於波段{pos_txt}（本波最大回檔約{drop}%）。"
    sec1 = weekly["文字"] + "\n" + day_line + "\n" + f"寶塔線判定「{sig}」：{r.get('tower_note', '−')}"

    # ── 二、多週期細看 ──
    sec2 = r.get("m60", {}).get("文字", "60分：無資料") + "\n" + r.get("day", {}).get("文字", "")

    # ── 三、撐壓 ──
    sup_txt = "、".join([f"{p}（{lbl}）" for p, lbl in sup]) if sup else "−"
    res_txt = "、".join([f"{p}（{lbl}）" for p, lbl in res]) if res else "−"
    sec3 = f"支撐：{sup_txt}\n壓力：{res_txt}"

    # ── 四、交易計畫 ──
    advice = fa_build_holder_advice(weekly["狀態"], sig, rev_flag, fb_st)
    entry  = r.get("entry", c)
    lines4 = [f"週線環境：{weekly['狀態']}",
              f"持有者建議：{advice}",
              f"停損：{stop}（{stop_basis}）"]
    if sig in ("空手", "賣訊") and ph:
        lines4.append(f"加碼條件：站上{ph}寶塔翻多再加，勿在半空中追")
    elif ma_in not in ("無法判斷", "慣性偏弱") and sig in ("持有", "買訊"):
        lines4.append(f"加碼條件：回踩{ma_in.replace('慣性', '')}不破可加碼")

    def _rr(t):
        try:
            if t and entry and stop and entry > stop and t > entry * 1.01:
                v = round((t - entry) / (entry - stop), 1)
                return v if v > 0 else None
        except Exception:
            pass
        return None

    rr_parts = []
    rr1 = _rr(r1)
    if rr1 is not None:
        tag = "⚠不划算" if rr1 < 1 else ("✓划算" if rr1 >= 1.5 else "△普通")
        rr_parts.append(f"至近壓{r1}＝{rr1}（{tag}）")
    rrf = _rr(far) if (far and far != r1) else None
    if rrf is not None:
        tag = "⚠不划算" if rrf < 1 else ("✓划算" if rrf >= 1.5 else "△普通")
        rr_parts.append(f"至波段前高{far}＝{rrf}（{tag}）")
    if rr_parts:
        lines4.append(f"風報比（以{entry}進場）：" + "；".join(rr_parts))
    sec4 = "\n".join(lines4)

    # ── 五、明日觀察（★V27.1：只用明日漲跌停範圍內的撐壓，破撐回測下一撐、過壓往下一壓）──
    limit_up = fa_round_price(c * 1.10)
    limit_dn = fa_round_price(c * 0.90)
    ups = [p for p, _l in res if c < p <= limit_up]
    dns = [p for p, _l in sup if limit_dn <= p < c]
    n_r1 = ups[0] if ups else None
    n_r2 = ups[1] if len(ups) > 1 else None
    n_s1 = dns[0] if dns else None
    n_s2 = dns[1] if len(dns) > 1 else None

    # 波段停損明日是否觸及得到
    stop_in_range = isinstance(stop, (int, float)) and stop >= limit_dn

    if sig in ("空手", "賣訊"):
        # 偏多劇本：站上寶塔翻多點 → 往近壓，再過看下一壓
        if n_r1:
            up_part = (f"盤中站上{ph if ph else n_r1} → 寶塔翻多買訊成立，往{n_r1}"
                       + (f"，再過看{n_r2}" if n_r2 else f"，再過挑戰漲停{limit_up}"))
        else:
            up_part = f"盤中站上{ph if ph else '前兩日高'} → 寶塔翻多買訊成立，明日漲停{limit_up}前無明顯壓力"
        bull = "偏多劇本：" + (f"開盤守住{n_s1}、" if n_s1 else "") + up_part

        # 偏空劇本：破撐 → 回測下一撐
        if n_s1:
            down_part = f"跌破{n_s1} → 回測{n_s2 if n_s2 else f'跌停{limit_dn}附近'}"
        else:
            down_part = f"明日跌停{limit_dn}之上無明顯支撐，轉弱就保守"
        if stop_in_range:
            if n_s1 and abs(stop - n_s1) / c <= 0.01:
                down_part = f"跌破{n_s1}＝波段停損（{stop_basis}）→ 照紀律出場"
            else:
                down_part += f"；跌破{stop}（{stop_basis}）照紀律出場"
        else:
            down_part += f"；波段停損{stop}在明日跌停{limit_dn}之外、明日不會觸發，先以{n_s1 if n_s1 else limit_dn}為防守"
        bear = "偏空劇本：" + down_part
    else:
        # 持有/買訊：逢支撐買、過壓力往下一壓
        if n_r1:
            up_part = f"放量過{n_r1} → 往{n_r2}" if n_r2 else f"放量過{n_r1} → 挑戰漲停{limit_up}"
        else:
            up_part = f"明日漲停{limit_up}前無明顯壓力，沿勢續抱"
        bull = "偏多劇本：" + (f"回踩{n_s1}有撐＝加碼點；" if n_s1 else "") + up_part

        if n_s1:
            down_part = f"跌破{n_s1} → 回測{n_s2 if n_s2 else f'跌停{limit_dn}附近'}"
        else:
            down_part = f"明日跌停{limit_dn}之上無明顯支撐，弱勢就先減碼"
        if stop_in_range:
            if n_s1 and abs(stop - n_s1) / c <= 0.01:
                down_part = f"跌破{n_s1}＝波段停損（{stop_basis}）→ 出場，站回{ph if ph else '前兩日高'}再接回"
            else:
                down_part += f"；跌破{stop}（{stop_basis}）出場，站回{ph if ph else '前兩日高'}再接回"
        else:
            defend = f"跌破{n_s1}先減碼防守" if n_s1 else "弱勢先減碼防守"
            down_part += f"；波段停損{stop}在明日跌停{limit_dn}之外、明日不會觸發，{defend}"
        bear = "偏空劇本：" + down_part
    sec5 = bull + "\n" + bear
    sec5 = bull + "\n" + bear

    return {"波段方向": sec1, "多週期": sec2, "撐壓": sec3,
            "交易計畫": sec4, "明日觀察": sec5}


def fa_calc_bias(df):
    """乖離率：收盤相對 MA20 與 季線(MA60)"""
    try:
        c = float(df["Close"].iloc[-1])
        ma20 = float(df["MA20"].iloc[-1]) if not pd.isna(df["MA20"].iloc[-1]) else None
        ma60 = float(df["MA60"].iloc[-1]) if not pd.isna(df["MA60"].iloc[-1]) else None
        parts = []
        if ma20:
            b = round((c-ma20)/ma20*100,1); parts.append(f"20MA{'+' if b>=0 else ''}{b}%")
        if ma60:
            b = round((c-ma60)/ma60*100,1); parts.append(f"季線{'+' if b>=0 else ''}{b}%")
        return "　".join(parts) if parts else "−"
    except:
        return "−"


def fa_check_false_breakdown(df):
    """假跌破偵測：今日若跌破前兩日低（賣訊），用量能判真/假跌破"""
    try:
        if len(df) < 21: return "正常", "−"
        c0 = float(df["Close"].iloc[-1])
        prev_low = min(float(df["Close"].iloc[-2]), float(df["Close"].iloc[-3]))
        if c0 >= prev_low:
            return "正常", "−"
        v = float(df["Volume"].iloc[-1])
        vol20 = float(df["VOL20"].iloc[-1]) if not pd.isna(df["VOL20"].iloc[-1]) else None
        if vol20 and v > vol20 * 1.2:
            return "真跌破", "量增跌破，確認出場，不回補"
        elif vol20 and v < vol20 * 0.8:
            return "疑似假跌破", "量縮跌破，可能洗盤，觀察3日內能否收回前低再決定"
        else:
            return "真跌破", "正常量跌破，先視為確認出場保護"
    except:
        return "正常", "−"



def fa_full_analysis(code, name, df):
    df60 = fa_get_data(resolve_ticker(code), "60m", "60d")
    df5  = fa_get_data(resolve_ticker(code), "5m",  "5d")
    time.sleep(0.2)

    df, _patched = fa_patch_daily_with_60m(df, df60)
    if _patched:
        df = fa_add_ma(df)

    wave_info         = fa_analyze_60m(df60)
    pressure, support = fa_merge_sr(df)
    c                 = round(float(df["Close"].iloc[-1]), 2)
    stop, stop_basis  = fa_calc_smart_stoploss(df)
    ma_in, ma_str     = fa_calc_ma_inertia(df)
    long_tr, long_ok  = fa_check_long_term_trend(df)
    new_high, _       = fa_check_new_high(df)
    tower_sig, tower_note, hold_days = fa_calc_tower_signal(df)
    tmr               = fa_get_tomorrow_signal(df, df5)

    rev_flag, rev_low, rev_txt = fa_detect_reversal_candle(df)
    if rev_flag and rev_low and fa_round_price(rev_low * 0.99) < c:
        stop, stop_basis = fa_round_price(rev_low * 0.99), "關鍵反轉K低點"

    m60_info = fa_analyze_60m_detail(df60)
    day_info = fa_analyze_today_candle(df)

    r1v, r2v = pressure[0], pressure[1]
    tgt_cand = [v for v in [r1v, r2v] if isinstance(v, (int, float)) and v > c * 1.03]
    if tgt_cand:
        target = fa_round_price(min(tgt_cand))
    elif wave_info["target"]:
        target = wave_info["target"]
    else:
        target = "−"

    if len(df) >= 3:
        entry_ref = fa_round_price(max(float(df["Close"].iloc[-2]), float(df["Close"].iloc[-3])))
    else:
        entry_ref = c
    if tower_sig in ("持有", "買訊"):
        entry_ref = c
    rr = None
    try:
        if isinstance(target, (int, float)) and target > entry_ref > stop:
            risk = entry_ref - stop; reward = target - entry_ref
            if risk > 0: rr = round(reward / risk, 1)
    except Exception:
        pass

    return {"code": code, "name": name, "close": c, "stop": stop, "stop_basis": stop_basis,
            "entry": entry_ref, "rr": rr, "df": df,
            "data_date": pd.Timestamp(df.index[-1]).strftime("%Y-%m-%d"),
            "ma_in": ma_in, "ma_str": ma_str, "long_tr": long_tr, "new_high": new_high,
            "pressure": pressure, "support": support,
            "wave_pos": wave_info["wave_pos"], "pullback": wave_info["pullback"],
            "target": target, "tower_sig": tower_sig, "tower_note": tower_note,
            "hold_days": hold_days, "rev": (rev_flag, rev_low, rev_txt),
            "m60": m60_info, "day": day_info, "tmr": tmr}

# ================= 五段式持股分析（自 V28 移植，fa_ 前綴避免撞名）=================
def fa_run(stock_id, name=""):
    ticker = resolve_ticker(stock_id)
    df = fa_get_data(ticker, "1d", "1y")
    if df is None or len(df) < 22:
        return None
    df = fa_add_ma(df)
    r = fa_full_analysis(stock_id, name or stock_id, df)
    df2 = r["df"]
    try:
        r["fb_st"], _ = fa_check_false_breakdown(df2)
    except Exception:
        r["fb_st"] = "正常"
    weekly = fa_analyze_weekly_env(df2)
    sr = fa_build_sr_labeled(df2, rev_low=(r["rev"][1] if r["rev"][0] else None))
    five = fa_build_five_sections(r, df2, weekly, sr)
    return {
        "id": stock_id, "name": name, "close": r["close"],
        "sig": r["tower_sig"], "hold_days": r["hold_days"],
        "stop": r["stop"], "stop_basis": r["stop_basis"],
        "target": r["target"], "rr": r["rr"], "five": five,
    }

@app.route('/api/five', methods=['GET'])
def api_five():
    sid = (request.args.get('id') or '').strip().upper()
    nm  = (request.args.get('name') or '').strip()
    if not sid:
        return _no_cache(jsonify({"ok": False, "error": "缺少代號"}))
    try:
        res = fa_run(sid, nm)
        if not res:
            return _no_cache(jsonify({"ok": False, "error": "資料不足，無法分析"}))
        return _no_cache(jsonify(_clean({"ok": True, **res})))
    except Exception as e:
        return _no_cache(jsonify({"ok": False, "error": str(e)}))



# ════════════════════════════════════════════════════════════════════
# v7.8：今日漲幅／跌幅前50（全市場：上市＋上櫃普通股）＋ 產業別對照
#   資料來源（官方盤後快照，一次抓全市場，不逐檔下載）：
#     上市：證交所 MI_INDEX ALLBUT0999（v7.12 起為主要來源；備援：STOCK_DAY_ALL 開放資料 CSV → OpenAPI STOCK_DAY_ALL）
#     上櫃：櫃買中心 上櫃股票每日收盤行情 JSON（備援：櫃買 OpenAPI daily_close_quotes）
#     產業別：上市＝證交所 OpenAPI t187ap03_L；上櫃＝ISIN 一覽表 strMode=4（背景抓取），快取 24 小時
#   只讀取、不寫入任何資料；結果快取 10 分鐘
# ════════════════════════════════════════════════════════════════════
import re as _re
import threading as _threading
from concurrent.futures import ThreadPoolExecutor as _MvTPE

_MV_UA = {'User-Agent': 'Mozilla/5.0 (ga-stock movers)'}
_MV = {'t': 0.0, 'data': None}
_MV_LOCK = _threading.Lock()
_MV_TTL = 600
_IND = {'t': 0.0, 'data': None}
_IND_LOCK = _threading.Lock()
_IND_TTL = 86400


def _mv_num(v):
    """'1,234.50'、'+0.12'、'-0.5'、' 0.00 ' → float；'--'、'---'、'X'、空白 → None"""
    try:
        s = str(v).replace(',', '').replace('+', '').strip()
        if s in ('', '-', '--', '---', '----', 'X', 'NaN', 'nan', 'None'):
            return None
        return float(s)
    except Exception:
        return None


def _mv_roc(s):
    """民國日期 '1151214' / '115/12/14' / 西元 '20261214' → '2026-12-14'"""
    s = str(s or '').strip()
    try:
        if '/' in s:
            p = s.split('/')
            y = int(p[0]); y = y + 1911 if y < 1911 else y
            return '%04d-%02d-%02d' % (y, int(p[1]), int(p[2]))
        d = _re.sub(r'\D', '', s)
        if len(d) == 7:
            return '%04d-%s-%s' % (int(d[:3]) + 1911, d[3:5], d[5:7])
        if len(d) == 8:
            return '%s-%s-%s' % (d[:4], d[4:6], d[6:8])
    except Exception:
        pass
    return ''


def _mv_common(code):
    """普通股：4 位數字、不以 0 開頭（排除 ETF 00xx、權證、ETN、特別股等）"""
    return bool(_re.fullmatch(r'[1-9]\d{3}', str(code or '').strip()))


def _mv_twse_mi():
    """v7.12 主要來源：證交所 MI_INDEX 每日收盤行情（收盤後當天就會更新；不帶日期＝最新交易日）"""
    try:
        r = http_requests.get('https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX',
                              params={'response': 'json', 'type': 'ALLBUT0999'}, headers=_MV_UA, timeout=20)
        j = r.json()
        date = _mv_roc(j.get('date'))
        tbl = next(t for t in j.get('tables', []) if '每日收盤行情' in str(t.get('title', '')))
        ix = {k.strip(): i for i, k in enumerate(tbl['fields'])}
        out = []
        for row in tbl['data']:
            code = str(row[ix['證券代號']]).strip()
            if not _mv_common(code):
                continue
            c, diff = _mv_num(row[ix['收盤價']]), _mv_num(row[ix['漲跌價差']])
            if c is None or diff is None:
                continue
            sign = -1 if '-' in str(row[ix['漲跌(+/-)']]) else 1
            out.append({'id': code, 'name': str(row[ix['證券名稱']]).strip(), 'market': '上市',
                        'close': c, 'change': sign * diff, 'shares': _mv_num(row[ix['成交股數']]) or 0})
        if out:
            return out, date, '證交所 MI_INDEX'
    except Exception:
        pass
    return [], '', ''


def _mv_twse_csv():
    """v7.12 第二來源：證交所 STOCK_DAY_ALL 開放資料 CSV（當天盤後即更新；漲跌價差本身帶正負號）"""
    try:
        import csv as _csv, io as _io
        r = http_requests.get('https://www.twse.com.tw/exchangeReport/STOCK_DAY_ALL',
                              params={'response': 'open_data'}, headers=_MV_UA, timeout=20)
        text = r.content.decode('utf-8-sig', errors='ignore')
        out, date = [], ''
        for x in _csv.DictReader(_io.StringIO(text)):
            x = {str(k).strip(): v for k, v in x.items() if k is not None}
            code = str(x.get('證券代號', '')).strip()
            if not _mv_common(code):
                continue
            c, ch, v = _mv_num(x.get('收盤價')), _mv_num(x.get('漲跌價差')), _mv_num(x.get('成交股數'))
            if c is None or ch is None:
                continue
            date = date or _mv_roc(x.get('日期'))
            out.append({'id': code, 'name': str(x.get('證券名稱', '')).strip(), 'market': '上市',
                        'close': c, 'change': ch, 'shares': v or 0})
        if out:
            return out, date, '證交所 STOCK_DAY_ALL 開放資料'
    except Exception:
        pass
    return [], '', ''


def _mv_twse_openapi():
    """v7.12 最後備援：證交所 OpenAPI STOCK_DAY_ALL（更新較晚，常要到晚上或隔天才換成當天資料）"""
    try:
        r = http_requests.get('https://openapi.twse.com.tw/v1/exchangeReport/STOCK_DAY_ALL', headers=_MV_UA, timeout=15)
        out, date = [], ''
        for x in r.json():
            code = str(x.get('Code', '')).strip()
            if not _mv_common(code):
                continue
            c, ch, v = _mv_num(x.get('ClosingPrice')), _mv_num(x.get('Change')), _mv_num(x.get('TradeVolume'))
            if c is None or ch is None:
                continue
            date = date or _mv_roc(x.get('Date'))
            out.append({'id': code, 'name': str(x.get('Name', '')).strip(), 'market': '上市',
                        'close': c, 'change': ch, 'shares': v or 0})
        if out:
            return out, date, '證交所 OpenAPI STOCK_DAY_ALL'
    except Exception:
        pass
    return [], '', ''


def _mv_newer(a, b):
    """b 的資料日是否比 a 新（日期空白視為最舊）"""
    return bool(b[0]) and (not a[0] or (b[1] or '') > (a[1] or ''))


def _mv_twse(ref_date=''):
    """上市全市場收盤行情。
    v7.12：依序 MI_INDEX → STOCK_DAY_ALL 開放資料 → OpenAPI STOCK_DAY_ALL；
    取到的資料日比 ref_date（上櫃資料日）舊，或該來源失敗時，自動改試下一個來源，最後取資料日最新的一份。"""
    best = _mv_twse_mi()
    if best[0] and (not ref_date or (best[1] and best[1] >= ref_date)):
        return best
    for fn in (_mv_twse_csv, _mv_twse_openapi):
        alt = fn()
        if _mv_newer(best, alt):
            best = alt
        if best[0] and ref_date and best[1] and best[1] >= ref_date:
            break
        if best[0] and not ref_date:
            break
    return best


def _mv_tpex():
    try:
        r = http_requests.get('https://www.tpex.org.tw/web/stock/aftertrading/otc_quotes_no1430/stk_wn1430_result.php',
                              params={'l': 'zh-tw', 'o': 'json', 'se': 'EW'}, headers=_MV_UA, timeout=20)
        t = r.json()['tables'][0]
        ix = {str(k).strip(): i for i, k in enumerate(t['fields'])}
        date = _mv_roc(t.get('date'))
        out = []
        for row in t['data']:
            code = str(row[ix['代號']]).strip()
            if not _mv_common(code):
                continue
            c, ch = _mv_num(row[ix['收盤']]), _mv_num(row[ix['漲跌']])
            if c is None or ch is None:
                continue
            out.append({'id': code, 'name': str(row[ix['名稱']]).strip(), 'market': '上櫃',
                        'close': c, 'change': ch, 'shares': _mv_num(row[ix['成交股數']]) or 0})
        if out:
            return out, date, '櫃買中心 上櫃每日收盤行情'
    except Exception:
        pass
    try:
        r = http_requests.get('https://www.tpex.org.tw/openapi/v1/tpex_mainboard_daily_close_quotes', headers=_MV_UA, timeout=25)
        out, date = [], ''
        for x in r.json():
            code = str(x.get('SecuritiesCompanyCode', '')).strip()
            if not _mv_common(code):
                continue
            c, ch = _mv_num(x.get('Close')), _mv_num(x.get('Change'))
            if c is None or ch is None:
                continue
            date = date or _mv_roc(x.get('Date'))
            out.append({'id': code, 'name': str(x.get('CompanyName', '')).strip(), 'market': '上櫃',
                        'close': c, 'change': ch, 'shares': _mv_num(x.get('TradingShares')) or 0})
        return out, date, '櫃買中心 OpenAPI'
    except Exception:
        return [], '', ''


def _mv_universe(force=False):
    with _MV_LOCK:
        if not force and _MV['data'] and time.time() - _MV['t'] < _MV_TTL:
            c = _MV['data']
            # v7.12：快取裡上市比上櫃舊（或上市抓取失敗）→ 不用這份快取，重新抓
            if not (c.get('date_tpex') and (not c.get('date_twse') or c['date_twse'] < c['date_tpex'])):
                return c
    with _MvTPE(max_workers=2) as ex:
        f1, f2 = ex.submit(_mv_twse_mi), ex.submit(_mv_tpex)
        tw, tp = f1.result(), f2.result()
    # v7.12：MI_INDEX 失敗，或上市資料日比上櫃舊 → 自動改試其他上市來源（取資料日最新者）
    if (not tw[0]) or (not tw[1]) or (tp[1] and tw[1] < tp[1]):
        alt = _mv_twse(ref_date=tp[1])
        if _mv_newer(tw, alt) or (not tw[0] and alt[0]):
            tw = alt
    rows = []
    for x in tw[0] + tp[0]:
        prev = x['close'] - x['change']
        if x['close'] <= 0 or prev <= 0 or not x['shares']:
            continue          # 沒成交、沒有昨收 → 不列
        pct = round(x['change'] / prev * 100, 2)
        x.update(prev=round(prev, 2), pct=pct, vol=int(round(x['shares'] / 1000.0)))
        x['limit'] = '漲停' if pct >= 9.5 else ('跌停' if pct <= -9.5 else '')   # 依 ±9.5% 估計
        rows.append(x)
    data = {'rows': rows, 'date_twse': tw[1], 'date_tpex': tp[1], 'src_twse': tw[2], 'src_tpex': tp[2], 't': time.time()}
    if rows:
        with _MV_LOCK:
            _MV['data'], _MV['t'] = data, data['t']
    return data


_TWSE_IND_NAME = {'01': '水泥工業', '02': '食品工業', '03': '塑膠工業', '04': '紡織纖維', '05': '電機機械', '06': '電器電纜',
    '08': '玻璃陶瓷', '09': '造紙工業', '10': '鋼鐵工業', '11': '橡膠工業', '12': '汽車工業', '14': '建材營造業', '15': '航運業',
    '16': '觀光餐旅', '17': '金融保險業', '18': '貿易百貨業', '19': '綜合', '20': '其他業', '21': '化學工業', '22': '生技醫療業',
    '23': '油電燃氣業', '24': '半導體業', '25': '電腦及週邊設備業', '26': '光電業', '27': '通信網路業', '28': '電子零組件業',
    '29': '電子通路業', '30': '資訊服務業', '31': '其他電子業', '32': '文化創意業', '33': '農業科技業', '34': '電子商務',
    '35': '綠能環保', '36': '數位雲端', '37': '運動休閒', '38': '居家生活', '91': '存託憑證'}


def _ind_twse():
    # 上市：證交所 OpenAPI 公司基本資料（產業別代碼）
    try:
        r = http_requests.get('https://openapi.twse.com.tw/v1/opendata/t187ap03_L', headers=_MV_UA, timeout=20)
        return {str(c.get('公司代號', '')).strip(): _TWSE_IND_NAME.get(str(c.get('產業別', '')).strip(), '其他')
                for c in r.json() if _mv_common(c.get('公司代號', ''))}
    except Exception:
        return _ind_isin(2)


def _ind_isin(mode):
    # ISIN 一覽表（上櫃 strMode=4；上市備援 strMode=2）。網站偶爾會擋頻繁存取 → 抓不到就回空
    try:
        r = http_requests.get('https://isin.twse.com.tw/isin/C_public.jsp', params={'strMode': mode}, headers=_MV_UA, timeout=25)
        t = r.content.decode('cp950', errors='ignore')
        pat = _re.compile(r'<td bgcolor=#FAFAD2>(\d{4})\u3000([^<]*)</td><td bgcolor=#FAFAD2>[^<]*</td>'
                          r'<td bgcolor=#FAFAD2>[^<]*</td><td bgcolor=#FAFAD2>[^<]*</td>'
                          r'<td bgcolor=#FAFAD2>([^<]*)</td><td bgcolor=#FAFAD2>(ES[^<]*)</td>')
        return {m.group(1): m.group(3).strip() for m in pat.finditer(t)}
    except Exception:
        return {}


def _ind_tpex():
    # v7.16 上櫃：優先用櫃買中心 OpenAPI 公司基本資料（快速結構化 JSON），失敗才退回 ISIN HTML
    try:
        r = http_requests.get('https://www.tpex.org.tw/openapi/v1/mopsfin_t187ap03_O', headers=_MV_UA, timeout=15)
        out = {}
        for c in r.json():
            code = str(c.get('SecuritiesCompanyCode', '')).strip()
            if not _mv_common(code):
                continue
            ind = str(c.get('SecuritiesIndustryCode', '')).strip().zfill(2)
            out[code] = _TWSE_IND_NAME.get(ind, '其他')
        if out:
            return out
    except Exception:
        pass
    return _ind_isin(4)


def _ind_load():
    try:
        with _MvTPE(max_workers=2) as ex:
            a, b = ex.submit(_ind_twse), ex.submit(_ind_tpex)
            tw, otc = a.result(), b.result()
        if not otc:                      # 備援重試 ISIN
            time.sleep(2)
            otc = _ind_isin(4)
        m = dict(tw); m.update(otc)
        if m:
            with _IND_LOCK:
                _IND['data'] = m
                # 上櫃沒抓到 → 30 分鐘後再重抓；都有 → 快取 24 小時
                _IND['t'] = time.time() if otc else time.time() - _IND_TTL + 1800
    finally:
        _IND['loading'] = False


def _ind_map(wait=20):
    """背景執行緒抓產業別（避免單一請求超過 Render 30 秒限制）；最多等 wait 秒"""
    with _IND_LOCK:
        if _IND['data'] and time.time() - _IND['t'] < _IND_TTL:
            return _IND['data'], False
        if not _IND.get('loading'):
            _IND['loading'] = True
            _IND['th'] = _threading.Thread(target=_ind_load, daemon=True)
            _IND['th'].start()
        th = _IND['th']
    th.join(timeout=wait)
    return (_IND['data'] or {}), bool(_IND.get('loading'))


@app.route('/api/movers', methods=['GET'])
def api_movers():
    # 今日漲幅／跌幅前 N（預設 50）：?dir=up|down&n=50&minvol=0（成交量門檻，單位張）
    d = (request.args.get('dir') or 'up').strip().lower()
    try:
        n = max(1, min(200, int(request.args.get('n', 50))))
    except Exception:
        n = 50
    try:
        minvol = max(0, int(request.args.get('minvol', 0) or 0))
    except Exception:
        minvol = 0
    try:
        u = _mv_universe(force=(request.args.get('refresh') == '1'))
        rows = [r for r in u['rows'] if r['vol'] >= minvol]
        if d == 'down':
            rows.sort(key=lambda r: (r['pct'], -r['vol']))
        else:
            rows.sort(key=lambda r: (-r['pct'], -r['vol']))
        if not _IND['data'] and not _IND.get('loading'):
            try:
                _ind_map(wait=0)      # 順便在背景預抓產業別，不等它
            except Exception:
                pass
        ind = _IND['data'] or {}
        out = []
        for i, r in enumerate(rows[:n]):
            out.append({'rank': i + 1, 'id': r['id'], 'name': r['name'], 'market': r['market'],
                        'close': r['close'], 'change': round(r['change'], 2), 'pct': r['pct'], 'vol': r['vol'],
                        'limit': r['limit'], 'industry': ind.get(r['id'], '')})
        note = ''
        if not u['date_twse'] or not u['date_tpex']:
            note = ('上市' if not u['date_twse'] else '上櫃') + '資料抓取失敗，名單只含另一個市場'
        elif u['date_twse'] != u['date_tpex']:
            older = '上市' if u['date_twse'] < u['date_tpex'] else '上櫃'
            note = '上市與上櫃資料日期不同：%s 那邊較舊（可能尚未更新）' % older
        return jsonify(_clean({'ok': bool(out), 'dir': d, 'n': len(out), 'minvol': minvol,
                               'date_twse': u['date_twse'], 'date_tpex': u['date_tpex'],
                               'src_twse': u['src_twse'], 'src_tpex': u['src_tpex'],
                               'universe': len(u['rows']), 'cached_age': int(time.time() - u['t']),
                               'note': note, 'rows': out,
                               'error': '' if out else '官方行情暫時抓不到，請稍後再試'}))
    except Exception as e:
        return jsonify({'ok': False, 'error': str(e)})


@app.route('/api/industry', methods=['GET'])
def api_industry():
    # 代號 → 產業別（上市＋上櫃普通股），快取 24 小時
    try:
        m, pending = _ind_map()
        return jsonify({'ok': bool(m), 'pending': pending, 'n': len(m), 'map': m})
    except Exception as e:
        return jsonify({'ok': False, 'error': str(e), 'map': {}})



# ════════════════════════════════════════════════════════════════════
# v7.10：雙腳（W底）候選清單  /api/double-bottom（唯讀 GET）
#   形態定義＝回測 bt2.py 的「頸線突破版」，邏輯逐字照搬（L1／頸線H／L2／30日內有效／停損 L2×0.99）
#   股票池＝自選群組（/api/sync-load 唯讀）＋全市場成交值前300（收盤×股數估算）；Yahoo 日線 1 年
#   背景執行緒掃描（避免 Render 30 秒逾時），前端輪詢進度；結果快取 30 分鐘
#   買點燈號只在「大盤波段方向＝偏多」時亮；其餘只列觀察。所有數字都是系統自算
# ════════════════════════════════════════════════════════════════════
DBL_P1_WIN, DBL_P1_DROP, DBL_P1_LOOK = 10, 0.15, 60
DBL_H_UP, DBL_PULL = 0.08, 0.05
DBL_GAP_MIN, DBL_GAP_MAX = 10, 60
DBL_P2_WIN = 3
DBL_L2_LO, DBL_L2_HI_A = 0.97, 1.10
DBL_STOP_MULT, DBL_MAX_STOP, DBL_EXPIRE, DBL_MIN_RR = 0.99, 0.12, 30, 2.0
DBL_TOPN = 300
_DBL = {'t': 0.0, 'data': None, 'running': False, 'done': 0, 'total': 0, 'err': '', 't0': 0.0}
_DBL_LOCK = _threading.Lock()
_DBL_TTL = 1800


def _dbl_pivot_low(La, i, w):
    n = len(La)
    if i - w < 0 or i + w >= n:
        return False
    return La[i] < La[i - w:i].min() and La[i] <= La[i + 1:i + w + 1].min()


def _dbl_find(La, Ha, A, V, last_open=True):
    """回測 bt2.find_setups 的原樣搬移（還原價 La/Ha/A、成交量 V 皆為 numpy 陣列）"""
    n = len(La)
    out = []; used = set()
    p1 = [i for i in range(DBL_P1_LOOK, n - DBL_P1_WIN)
          if _dbl_pivot_low(La, i, DBL_P1_WIN) and La[i] <= (1 - DBL_P1_DROP) * A[i - DBL_P1_LOOK:i].max()]
    for j in range(DBL_P1_LOOK + DBL_GAP_MIN, n):
        confirmed = j + DBL_P2_WIN <= n - 1
        if confirmed:
            if not _dbl_pivot_low(La, j, DBL_P2_WIN):
                continue
        else:
            if not last_open:
                continue
            if j - DBL_P2_WIN < 0 or not (La[j] < La[j - DBL_P2_WIN:j].min() and La[j] <= La[j + 1:].min() if j + 1 < n else La[j] < La[j - DBL_P2_WIN:j].min()):
                continue
        cand = [i for i in p1 if DBL_GAP_MIN <= j - i <= DBL_GAP_MAX and i not in used]
        for i in sorted(cand, reverse=True):
            hd = i + 1 + int(np.argmax(Ha[i + 1:j])) if j - i > 1 else None
            if hd is None:
                continue
            H = Ha[hd]; L1 = La[i]; L2 = La[j]
            if H < (1 + DBL_H_UP) * L1: continue
            if j - hd < 3 or (H - L2) / H < DBL_PULL: continue
            if La[i + 1:j].min() < DBL_L2_LO * L1: continue
            if not (DBL_L2_LO * L1 <= L2 <= DBL_L2_HI_A * L1): continue
            modeA = L2 > L1; modeB = abs(L2 / L1 - 1) <= 0.03
            if not (modeA or modeB): continue
            s0 = i - DBL_P1_LOOK + int(np.argmax(A[i - DBL_P1_LOOK:i]))
            v1 = V[s0 + 1:i + 1].mean(); v2 = V[hd + 1:j + 1].mean()
            used.add(i)
            out.append(dict(i=i, hd=hd, j=j, L1=L1, H=H, L2=L2, A=bool(modeA), B=bool(modeB), shrink=bool(v2 < v1), confirmed=confirmed))
            break
    return out


def _dbl_clean(x):
    """去掉缺值與 Yahoo 幽靈K棒（量0、高=低、收=前收）；與回測 bt.clean 相同"""
    x = x[~x['Adj Close'].isna() & ~x['Close'].isna()].copy()
    x = x[~x.index.duplicated(keep='last')]
    pc = x['Close'].shift(1)
    ghost = (x['Volume'].fillna(0) == 0) & ((x['High'] - x['Low']).abs() < 1e-9) & ((x['Close'] - pc).abs() < 1e-9)
    return x[~ghost]


def _dbl_analyze(code, name, x):
    """回傳這檔最新的一個候選（沒有回 (None, 原因)）。價位一律換算成最新原始價位尺度（÷最後一根還原係數）"""
    if len(x) < 120:
        return None, 'short'
    A = x['Adj Close'].values.astype(float); C = x['Close'].values.astype(float)
    f_all = A / C
    La = x['Low'].values.astype(float) * f_all; Ha = x['High'].values.astype(float) * f_all
    V = x['Volume'].fillna(0).values.astype(float)
    dates = x.index; n = len(x)
    f = A[-1] / C[-1]
    found = [s for s in _dbl_find(La, Ha, A, V, True) if s['j'] >= n - 1 - DBL_EXPIRE]
    if not found:
        return None, 'none'
    cnt = {'today_low': 0, 'stopped': 0}
    best = None
    for s in sorted(found, key=lambda z: -z['j']):
        j = s['j']
        if not s['confirmed'] and j >= n - 1:
            cnt['today_low'] += 1; continue          # L2 就是今天這根新低：還沒有任何反彈確認，不列
        stop_a = s['L2'] * DBL_STOP_MULT
        if j + 1 < n and La[j + 1:].min() < stop_a:
            cnt['stopped'] += 1; continue            # 之後已跌破 L2×0.99 → 形態作廢
        best = s; break
    if best is None:
        return None, ('today_low' if cnt['today_low'] else 'stopped')
    s = best; j = s['j']; H = s['H']; L1 = s['L1']; L2 = s['L2']
    c = j + DBL_P2_WIN
    t2 = None
    if s['confirmed']:
        for t in range(c, n):
            if A[t] > H:
                t2 = t; break
    if not s['confirmed']:
        status = '第二腳成形中'
    elif t2 is None:
        status = '待突破頸線'
    elif t2 == n - 1:
        status = '已突破'                                  # 今天就是第一根收盤站上頸線
    elif A[-1] > H:
        status = '突破後續漲'                              # 之前就突破了，今天不是第一根 → 不追
    else:
        status = '突破後回落'
    close = float(C[-1])
    H_r, L1_r, L2_r = H / f, L1 / f, L2 / f
    stop = L2_r * DBL_STOP_MULT
    entry = max(close, H_r)                                # 參考進場價：已突破用現價、尚未突破用頸線
    stop_dist = (entry - stop) / entry
    stop_ok = 0 < stop_dist <= DBL_MAX_STOP
    target = H_r + (H_r - min(L1_r, L2_r))                 # 量度目標：頸線 + (頸線 − 兩腳較低者)
    rr = (target - entry) / (entry - stop) if entry > stop else None
    rr_ok = bool(rr is not None and rr >= DBL_MIN_RR)
    vr = None
    if n >= 22:
        v20 = V[-21:-1].mean()
        if v20 > 0:
            vr = round(float(V[-1] / v20), 2)
    vtag = '' if vr is None else ('量增' if vr >= 1.5 else ('量縮' if vr <= 0.8 else '量平'))
    bbp = None
    if n >= 22:
        w = C[-22:]; mid = w.mean(); sd = w.std(); up, lo = mid + 2 * sd, mid - 2 * sd
        if up > lo:
            bbp = round(float((close - lo) / (up - lo) * 100), 0)
    lvl = '' if bbp is None else ('高位' if bbp >= 80 else ('低位' if bbp <= 20 else '中位'))
    first_break = (status == '已突破')
    if first_break and vtag == '量增':
        rhyme = '首根突破放量：可追（例外，不算高位放量要跑）'
    elif lvl == '高位' and vtag == '量增':
        rhyme = '高位放量要跑'
    elif lvl == '高位' and vtag == '量縮':
        rhyme = '高位無量要拿'
    elif lvl == '低位' and vtag == '量增':
        rhyme = '低位放量要跟'
    elif lvl == '低位' and vtag == '量縮':
        rhyme = '低位無量要等'
    else:
        rhyme = ''
    qual = bool(first_break and stop_ok and rr_ok)          # 只差「大盤是否多頭」這一關
    if not stop_ok:
        verdict = '停損不適用（距離 >12%，不列買點）'
    elif not rr_ok:
        verdict = '風報比不足，等拉回'
    elif status == '已突破':
        verdict = '條件齊全（首根突破、停損≤12%、風報比≥2）'
    elif status == '待突破頸線':
        verdict = '等收盤站上頸線 %.2f 再看' % H_r
    elif status == '第二腳成形中':
        verdict = '等第二腳確認（L2 後第3天收盤）'
    else:
        verdict = '已過首根突破，不追'
    mode = ('A' if s['A'] else '') + ('B' if s['B'] else '')
    return {
        'id': code, 'name': name, 'status': status, 'mode': mode, 'l2_shrink': bool(s['shrink']),
        'l1_date': str(dates[s['i']].date()), 'l1': round(L1_r, 2),
        'neck_date': str(dates[s['hd']].date()), 'neck': round(H_r, 2),
        'l2_date': str(dates[j].date()), 'l2': round(L2_r, 2),
        'break_date': str(dates[t2].date()) if t2 is not None else '',
        'close': round(close, 2), 'dist_neck_pct': round((close / H_r - 1) * 100, 2),
        'vol_ratio': vr, 'vol_tag': vtag, 'bb_pct': bbp, 'level': lvl, 'rhyme': rhyme,
        'stop': round(stop, 2), 'stop_dist_pct': round(stop_dist * 100, 1), 'stop_ok': bool(stop_ok),
        'entry_ref': round(entry, 2), 'target': round(target, 2), 'rr': (round(rr, 2) if rr is not None else None), 'rr_ok': rr_ok,
        'qual': qual, 'verdict': verdict, 'last_date': str(dates[-1].date()),
    }, ''


def _dbl_universe():
    u = _mv_universe()
    rows = u['rows']
    by_id = {r['id']: r for r in rows}
    # v7.26：取消前 300 檔上限，全市場成交值 ≥ 3,000 萬普通股皆納掃描
    top = sorted([r for r in rows if _mv_common(str(r.get('id') or '').strip()) and (r['close'] * r['shares']) >= 3e7], key=lambda r: -(r['close'] * r['shares']))
    ids = [r['id'] for r in top]
    watch = []
    try:
        j = http_requests.get(GAS_ENDPOINT, params={'action': 'load'}, timeout=15).json()
        for row in (j.get('data') or []):
            if isinstance(row[0], int) and row[0] < 98 and str(row[2]).strip():
                i = str(row[2]).strip().upper()
                if i not in watch:
                    watch.append(i)
    except Exception:
        pass
    n_w = 0
    for i in watch:
        if i in by_id and i not in ids:
            ids.append(i); n_w += 1
    uni = []
    for i in ids:
        r = by_id[i]
        uni.append({'id': i, 'name': r['name'], 'ticker': i + ('.TWO' if r['market'] == '上櫃' else '.TW')})
    return uni, {'universe_total': len(rows), 'top': len(top), 'watch': len(watch), 'watch_added': n_w,
                 'date_twse': u['date_twse'], 'date_tpex': u['date_tpex']}


def _dbl_scan():
    st = _DBL
    try:
        uni, info = _dbl_universe()
        off_map = _official_daily_ohlcv(force=False)
        st['total'] = len(uni); st['done'] = 0
        cands, skipped = [], {'short': 0, 'none': 0, 'today_low': 0, 'stopped': 0, 'nodata': 0}
        last_dates = {}
        B = 40
        for k in range(0, len(uni), B):
            part = uni[k:k + B]
            try:
                df = yf.download([p['ticker'] for p in part], period='1y', auto_adjust=False, progress=False,
                                 group_by='ticker', threads=True)
            except Exception:
                df = None
            for p in part:
                try:
                    if df is None or df.empty:
                        raise ValueError('nodata')
                    if isinstance(df.columns, pd.MultiIndex):
                        x = df[p['ticker']]
                    else:
                        x = df
                    x = _dbl_clean(x[['Open', 'High', 'Low', 'Close', 'Adj Close', 'Volume']])
                    x = _patch_df_with_official(x, p['id'], off_map)
                    if len(x) == 0:
                        raise ValueError('nodata')
                    last_dates[p['id']] = str(x.index[-1].date())
                    res, why = _dbl_analyze(p['id'], p['name'], x)
                    if res:
                        cands.append(res)
                    else:
                        skipped[why] = skipped.get(why, 0) + 1
                except Exception:
                    skipped['nodata'] += 1
            st['done'] = min(len(uni), k + B)
        from collections import Counter as _Ctr
        ld = _Ctr(last_dates.values())
        stock_date = ld.most_common(1)[0][0] if ld else ''
        stale_n = sum(v for d_, v in ld.items() if d_ != stock_date)
        order = {'已突破': 0, '待突破頸線': 1, '第二腳成形中': 2, '突破後回落': 3, '突破後續漲': 4}
        cands.sort(key=lambda c: (order.get(c['status'], 9), not c['qual'], abs(c['dist_neck_pct'])))
        data = {'cands': cands, 'scanned': len(uni), 'skipped': skipped, 'info': info,
                'stock_date': stock_date, 'stale_n': stale_n,
                'scan_sec': round(time.time() - st['t0'], 1), 'made': time.time()}
        with _DBL_LOCK:
            st['data'] = data; st['t'] = time.time(); st['err'] = ''
    except Exception as e:
        st['err'] = str(e)
    finally:
        st['running'] = False


def _dbl_market():
    """取大盤自動計算結果（優先用 /api/market-calc 的快取；過期才重算）。回傳 (market dict 或 None)"""
    c = _MK_CACHE
    if c['data'] is not None and time.time() - c['t'] < _MK_TTL:
        return c['data']
    try:
        with _MK_LOCK:
            if c['data'] is not None and time.time() - c['t'] < 60:
                return c['data']
            data = mk_analyze()
            c['data'] = data; c['t'] = time.time()
            return data
    except Exception:
        return c['data']


@app.route('/api/double-bottom', methods=['GET'])
def api_double_bottom():
    """v7.28 雙腳候選清單（唯讀；優先讀盤後快照，?refresh=1 強制重掃）。state: running／ready／error"""
    st = _DBL
    refresh = request.args.get('refresh') == '1'
    now = time.time()
    if not refresh:
        snap, snap_ts, _ = _snap_try_load('double-bottom', mem_ts=st['t'] if st['data'] is not None else 0.0)
        if snap:
            return jsonify(_clean(snap))
    with _DBL_LOCK:
        fresh = st['data'] is not None and now - st['t'] < _DBL_TTL and not (refresh and now - st['t'] > 60)
        if not fresh and not st['running']:
            st['running'] = True; st['t0'] = now; st['done'] = 0; st['total'] = 0
            _threading.Thread(target=_dbl_scan, daemon=True).start()
        running = st['running']
    if running:
        return jsonify({'ok': True, 'state': 'running', 'done': st['done'], 'total': st['total'],
                        'elapsed': int(now - st['t0'])})
    if st['data'] is None:
        return jsonify({'ok': False, 'state': 'error', 'error': st['err'] or '掃描失敗，請稍後再試'})
    d = st['data']
    M = _dbl_market() or {}
    wave = M.get('波段方向') or ''
    bull = (wave == '偏多')
    reg = {'wave': wave or '—', 'score': M.get('波段分數'), 'conf': M.get('信心'), 'date': M.get('日期'),
           'close': M.get('收盤'), 'bull': bull, 'ok': bool(M)}
    cands = []
    # v7.26：大盤非多頭不再隱藏買點，改標示建議倉位
    for c in d['cands']:
        cc = dict(c); cc['buy'] = bool(c['qual']); cc['suppressed'] = False
        cc['pos_note'] = '正常倉' if bull else '大盤偏弱：小倉（15%～20%）'
        cands.append(cc)
    cnt = {}
    for c in cands:
        cnt[c['status']] = cnt.get(c['status'], 0) + 1
    return jsonify(_clean({'ok': True, 'state': 'ready', 'regime': reg, 'cands': cands, 'n': len(cands), 'by_status': cnt,
                           'n_buy': sum(1 for c in cands if c['buy']), 'n_qual': sum(1 for c in cands if c['qual']),
                           'n_suppressed': sum(1 for c in cands if c['suppressed']),
                           'scanned': d['scanned'], 'skipped': d['skipped'], 'info': d['info'],
                           'stock_date': d['stock_date'], 'stale_n': d['stale_n'], 'scan_sec': d['scan_sec'],
                           'age_sec': int(time.time() - st['t']), 'error': st['err']}))



# ════════ v7.18：🎯 RS 主流多空雷達 D 版引擎（16大細分主題＋官方35產業、低量點火放寬、Top-2主流歸納→主流內優先選股、首日突破＋距MA20風險）｜沿用 v7.17 背景掃描＋30 分鐘快取 ════════
RS_UNIVERSE = [
    ('1101', '台泥', '金融／電信／傳產／鋼鐵／塑化／生技', '1101.TW'),
    ('1102', '亞泥', '金融／電信／傳產／鋼鐵／塑化／生技', '1102.TW'),
    ('1216', '統一', '金融／電信／傳產／鋼鐵／塑化／生技', '1216.TW'),
    ('1301', '台塑', '金融／電信／傳產／鋼鐵／塑化／生技', '1301.TW'),
    ('1303', '南亞', '金融／電信／傳產／鋼鐵／塑化／生技', '1303.TW'),
    ('1326', '台化', '金融／電信／傳產／鋼鐵／塑化／生技', '1326.TW'),
    ('1503', '士電', '重電／能源／工具機／軍工', '1503.TW'),
    ('1504', '東元', '重電／能源／工具機／軍工', '1504.TW'),
    ('1513', '中興電', '重電／能源／工具機／軍工', '1513.TW'),
    ('1514', '亞力', '重電／能源／工具機／軍工', '1514.TW'),
    ('1519', '華城', '重電／能源／工具機／軍工', '1519.TW'),
    ('1605', '華新', '重電／能源／工具機／軍工', '1605.TW'),
    ('1609', '大亞', '重電／能源／工具機／軍工', '1609.TW'),
    ('1795', '美時', '金融／電信／傳產／鋼鐵／塑化／生技', '1795.TW'),
    ('1815', '富喬', 'AI伺服器／散熱／機殼／網通／PCB', '1815.TWO'),
    ('2002', '中鋼', '金融／電信／傳產／鋼鐵／塑化／生技', '2002.TW'),
    ('2014', '中鴻', '金融／電信／傳產／鋼鐵／塑化／生技', '2014.TW'),
    ('2027', '大成鋼', '金融／電信／傳產／鋼鐵／塑化／生技', '2027.TW'),
    ('2049', '上銀', '重電／能源／工具機／軍工', '2049.TW'),
    ('2208', '台船', '重電／能源／工具機／軍工', '2208.TW'),
    ('2301', '光寶科', '半導體／權值', '2301.TW'),
    ('2303', '聯電', '半導體／權值', '2303.TW'),
    ('2308', '台達電', '半導體／權值', '2308.TW'),
    ('2313', '華通', 'AI伺服器／散熱／機殼／網通／PCB', '2313.TW'),
    ('2317', '鴻海', '半導體／權值', '2317.TW'),
    ('2324', '仁寶', '半導體／權值', '2324.TW'),
    ('2327', '國巨', '記憶體／面板／被動元件', '2327.TW'),
    ('2330', '台積電', '半導體／權值', '2330.TW'),
    ('2337', '旺宏', '記憶體／面板／被動元件', '2337.TW'),
    ('2344', '華邦電', '記憶體／面板／被動元件', '2344.TW'),
    ('2345', '智邦', 'AI伺服器／散熱／機殼／網通／PCB', '2345.TW'),
    ('2353', '宏碁', '半導體／權值', '2353.TW'),
    ('2356', '英業達', '半導體／權值', '2356.TW'),
    ('2357', '華碩', '半導體／權值', '2357.TW'),
    ('2367', '燿華', 'AI伺服器／散熱／機殼／網通／PCB', '2367.TW'),
    ('2368', '金像電', 'AI伺服器／散熱／機殼／網通／PCB', '2368.TW'),
    ('2379', '瑞昱', '半導體／權值', '2379.TW'),
    ('2382', '廣達', '半導體／權值', '2382.TW'),
    ('2383', '台光電', 'AI伺服器／散熱／機殼／網通／PCB', '2383.TW'),
    ('2395', '研華', '半導體／權值', '2395.TW'),
    ('2408', '南亞科', '記憶體／面板／被動元件', '2408.TW'),
    ('2409', '友達', '記憶體／面板／被動元件', '2409.TW'),
    ('2412', '中華電', '金融／電信／傳產／鋼鐵／塑化／生技', '2412.TW'),
    ('2421', '建準', 'AI伺服器／散熱／機殼／網通／PCB', '2421.TW'),
    ('2454', '聯發科', '半導體／權值', '2454.TW'),
    ('2455', '全新', '光通訊／矽光子', '2455.TW'),
    ('2492', '華新科', '記憶體／面板／被動元件', '2492.TW'),
    ('2603', '長榮', '航運／航空', '2603.TW'),
    ('2606', '裕民', '航運／航空', '2606.TW'),
    ('2609', '陽明', '航運／航空', '2609.TW'),
    ('2610', '華航', '航運／航空', '2610.TW'),
    ('2615', '萬海', '航運／航空', '2615.TW'),
    ('2618', '長榮航', '航運／航空', '2618.TW'),
    ('2634', '漢翔', '重電／能源／工具機／軍工', '2634.TW'),
    ('2637', '慧洋-KY', '航運／航空', '2637.TW'),
    ('2880', '華南金', '金融／電信／傳產／鋼鐵／塑化／生技', '2880.TW'),
    ('2881', '富邦金', '金融／電信／傳產／鋼鐵／塑化／生技', '2881.TW'),
    ('2882', '國泰金', '金融／電信／傳產／鋼鐵／塑化／生技', '2882.TW'),
    ('2884', '玉山金', '金融／電信／傳產／鋼鐵／塑化／生技', '2884.TW'),
    ('2885', '元大金', '金融／電信／傳產／鋼鐵／塑化／生技', '2885.TW'),
    ('2886', '兆豐金', '金融／電信／傳產／鋼鐵／塑化／生技', '2886.TW'),
    ('2887', '台新金', '金融／電信／傳產／鋼鐵／塑化／生技', '2887.TW'),
    ('2890', '永豐金', '金融／電信／傳產／鋼鐵／塑化／生技', '2890.TW'),
    ('2891', '中信金', '金融／電信／傳產／鋼鐵／塑化／生技', '2891.TW'),
    ('2892', '第一金', '金融／電信／傳產／鋼鐵／塑化／生技', '2892.TW'),
    ('2912', '統一超', '金融／電信／傳產／鋼鐵／塑化／生技', '2912.TW'),
    ('3013', '晟銘電', 'AI伺服器／散熱／機殼／網通／PCB', '3013.TW'),
    ('3017', '奇鋐', 'AI伺服器／散熱／機殼／網通／PCB', '3017.TW'),
    ('3034', '聯詠', '半導體／權值', '3034.TW'),
    ('3037', '欣興', 'AI伺服器／散熱／機殼／網通／PCB', '3037.TW'),
    ('3044', '健鼎', 'AI伺服器／散熱／機殼／網通／PCB', '3044.TW'),
    ('3045', '台灣大', '金融／電信／傳產／鋼鐵／塑化／生技', '3045.TW'),
    ('3081', '聯亞', '光通訊／矽光子', '3081.TWO'),
    ('3163', '波若威', '光通訊／矽光子', '3163.TWO'),
    ('3189', '景碩', 'AI伺服器／散熱／機殼／網通／PCB', '3189.TW'),
    ('3231', '緯創', '半導體／權值', '3231.TW'),
    ('3260', '威剛', '記憶體／面板／被動元件', '3260.TWO'),
    ('3324', '雙鴻', 'AI伺服器／散熱／機殼／網通／PCB', '3324.TWO'),
    ('3363', '上詮', '光通訊／矽光子', '3363.TWO'),
    ('3443', '創意', '半導體／權值', '3443.TW'),
    ('3450', '聯鈞', '光通訊／矽光子', '3450.TW'),
    ('3481', '群創', '記憶體／面板／被動元件', '3481.TW'),
    ('3653', '健策', 'AI伺服器／散熱／機殼／網通／PCB', '3653.TW'),
    ('3661', '世芯-KY', '半導體／權值', '3661.TW'),
    ('3711', '日月光投控', '半導體／權值', '3711.TW'),
    ('4743', '合一', '金融／電信／傳產／鋼鐵／塑化／生技', '4743.TWO'),
    ('4904', '遠傳', '金融／電信／傳產／鋼鐵／塑化／生技', '4904.TW'),
    ('4908', '前鼎', '光通訊／矽光子', '4908.TWO'),
    ('4938', '和碩', '半導體／權值', '4938.TW'),
    ('4958', '臻鼎-KY', 'AI伺服器／散熱／機殼／網通／PCB', '4958.TW'),
    ('4979', '華星光', '光通訊／矽光子', '4979.TWO'),
    ('5475', '德宏', 'AI伺服器／散熱／機殼／網通／PCB', '5475.TWO'),
    ('5608', '四維航', '航運／航空', '5608.TW'),
    ('6191', '精成科', 'AI伺服器／散熱／機殼／網通／PCB', '6191.TW'),
    ('6213', '聯茂', 'AI伺服器／散熱／機殼／網通／PCB', '6213.TW'),
    ('6269', '台郡', 'AI伺服器／散熱／機殼／網通／PCB', '6269.TW'),
    ('6274', '台燿', 'AI伺服器／散熱／機殼／網通／PCB', '6274.TWO'),
    ('6442', '光聖', '光通訊／矽光子', '6442.TW'),
    ('6446', '藥華藥', '金融／電信／傳產／鋼鐵／塑化／生技', '6446.TW'),
    ('6505', '台塑化', '金融／電信／傳產／鋼鐵／塑化／生技', '6505.TW'),
    ('6669', '緯穎', '半導體／權值', '6669.TW'),
    ('8033', '雷虎', '重電／能源／工具機／軍工', '8033.TW'),
    ('8046', '南電', 'AI伺服器／散熱／機殼／網通／PCB', '8046.TW'),
    ('8210', '勤誠', 'AI伺服器／散熱／機殼／網通／PCB', '8210.TW'),
    ('8299', '群聯', '記憶體／面板／被動元件', '8299.TWO'),
    ('8358', '金居', 'AI伺服器／散熱／機殼／網通／PCB', '8358.TWO'),
    ('9904', '寶成', '金融／電信／傳產／鋼鐵／塑化／生技', '9904.TW'),
    ('9910', '豐泰', '金融／電信／傳產／鋼鐵／塑化／生技', '9910.TW'),
]

# v7.18：16 大台股細分實戰主題對照表（來自 7 年 163 檔零後見之明回測最優 D 版；不在表內者自動沿用官方 35 產業）
RS_FINE_THEMES = {
    '航運貨櫃': ['2603', '2609', '2615', '2606', '2605', '2637', '5608', '2618', '2610', '2612'],
    'AI伺服器': ['2382', '3231', '2376', '6669', '2356', '2317', '2308', '2301', '3013', '8210', '2345', '2357'],
    '散熱': ['3017', '3324', '3653', '2421', '6230', '3338', '3483', '8996', '3071'],
    '光通訊CPO': ['3081', '6442', '4979', '3163', '3363', '4908', '3450', '4977', '6426', '2455'],
    # v7.21：補齊中小型 PCB／CCL／ABF／軟板 13 檔（2316 楠梓電、3715 定穎投控、8155 博智、2355 敬鵬、8039 台虹、6153 嘉聯益、5349 先豐、6278 台表科、5469 瀚宇博、5439 高技、4927 泰鼎-KY、6672 騰輝電子-KY、8021 尖點）
    'PCB/CCL/ABF': ['2383', '2368', '6274', '6213', '3037', '3189', '8046', '1815', '5475', '2313', '3044', '4958', '8358', '2367', '6191', '6269', '2316', '3715', '8155', '2355', '8039', '6153', '5349', '6278', '5469', '5439', '4927', '6672', '8021'],
    '記憶體': ['2344', '2408', '8299', '3260', '2337', '4967', '8271', '3006', '8110', '2451'],
    # v7.22：補齊軟體-系統整合 6 檔（5212 凌網、6898 程曦資訊、7823 奧義賽博-KY創、6697 東捷資訊、7547 碩網、6902 GOGOLOOK）
    '資服資安': ['6590', '8272', '7765', '3147', '6112', '2453', '2471', '6140', '6689', '6752', '5203', '6214', '5212', '6898', '7823', '6697', '7547', '6902'],
    # v7.22：新增「網通」主題（5388 中磊、5353 台林、3596 智易、3704 合勤控、6263 普萊德、3558 神準）
    '網通': ['5388', '5353', '3596', '3704', '6263', '3558'],
    '半導體設備CoWoS': ['3131', '3583', '6187', '6640', '3680', '2464', '6196', '2404', '5536', '3413'],
    '晶圓IC設計': ['2330', '2454', '2303', '3034', '3711', '3661', '3443', '3529', '2379', '5269', '6415', '2342'],
    '重電綠能': ['1519', '1513', '1503', '1514', '1609', '1605', '6806', '9958', '1504'],
    '機器人自動化': ['2049', '4576', '2359', '6188', '2395', '8234', '4540', '6215'],
    '光學面板': ['3008', '3406', '3504', '3019', '2409', '3481', '6116', '3059'],
    '金融保險': ['2881', '2882', '2891', '2886', '2884', '2885', '2880', '2892', '2887', '2890'],
    '傳產鋼鐵塑化紡織': ['2002', '2014', '2027', '1301', '1303', '1326', '6505', '1476', '1477', '1101', '1216', '9910'],
    '生技醫療': ['6446', '6472', '1795', '4743', '4128', '4147', '6547', '4105'],
    '觀光旅遊軍工': ['2731', '2727', '2707', '2634', '8033', '5222', '2208', '2704'],
}
RS_CODE_TO_THEME = {c: th for th, codes in RS_FINE_THEMES.items() for c in codes}

# v7.24：🔄 空頭跌深反彈・前主流回歸通道常數與共用日線快取
REBOUND_CORE_THEMES = [
    'PCB/CCL/ABF', '記憶體', 'AI伺服器', '散熱', '光通訊CPO', '半導體設備CoWoS',
]
REBOUND_PCB_MUST_SCAN = sorted(set(
    list(RS_FINE_THEMES.get('PCB/CCL/ABF', [])) + [
        '8046', '6213', '3189', '5475', '2316', '3715', '8155',
        '2355', '8039', '3037', '2313', '2383', '2368', '6274', '4958',
    ]
))
REBOUND_PCB_SET = set(REBOUND_PCB_MUST_SCAN)
_RS_FRAMES_CACHE = {'t': 0.0, 'twii_df': None, 'stock_frames': {}, 'meta_map': {}, 'disc_info': None}


def _rs_resolve_theme(code, official_ind=''):
    th = RS_CODE_TO_THEME.get(str(code).strip())
    if th:
        return th
    sec = (official_ind or '').strip()
    return sec if sec else '其他'


_RS_TTL = 1800  # v7.17/v7.18：30 分鐘快取
_RS_LOCK = _threading.Lock()
_RS_CACHE = {'t': 0.0, 'data': None, 'extra_key': ''}


def _discover_dynamic_rs_universe(force=False):
    """v7.18 全市場動態發現（上市＋上櫃普通股 ~1,969 檔｜16 大細分主題＋官方 35 產業補齊）：
    - 納入當日漲幅前 60 名 & 跌幅前 60 名（今日成交值 ≥ 5,000 萬，確保剛從低量點火的櫃買小飆股第一天入池）
    - PLUS 成交值前 240 名 & 其餘當日成交值 ≥ 1 億活躍股（總池上限 340 檔，維持低記憶體與 <25s 掃描）
    - 官方行情抓取失敗時，優雅降級為內建 108 檔 RS_UNIVERSE（scan_mode='fallback_108'）"""
    def _safe_mv():
        try:
            return _mv_universe(force=force)
        except Exception:
            return {}

    def _safe_ind():
        try:
            m, _ = _ind_map(wait=12)
            return m or {}
        except Exception:
            return _IND.get('data') or {}

    with _MvTPE(max_workers=2) as ex:
        f_mv = ex.submit(_safe_mv)
        f_ind = ex.submit(_safe_ind)
        u = f_mv.result() or {}
        ind_map = f_ind.result() or {}

    rows = u.get('rows') or []
    if not rows:
        meta_map = {c: (nm, _rs_resolve_theme(c, sec)) for c, nm, sec, _ in RS_UNIVERSE}
        code_to_yf = {c: yf_t for c, _, _, yf_t in RS_UNIVERSE}
        return code_to_yf, meta_map, {
            'scan_mode': 'fallback_108',
            'full_market_count': len(RS_UNIVERSE),
            'active_pool_count': len(RS_UNIVERSE),
            'twse_date': '',
            'tpex_date': '',
        }

    enriched = []
    for r in rows:
        code = str(r.get('id') or '').strip()
        if not _mv_common(code):
            continue
        close = float(r.get('close') or 0)
        shares = float(r.get('shares') or 0)
        if close <= 0 or shares <= 0:
            continue
        turnover = close * shares
        enriched.append({
            'id': code,
            'name': str(r.get('name') or code).strip(),
            'market': str(r.get('market') or '上市').strip(),
            'pct': float(r.get('pct') or 0.0),
            'turnover': turnover,
        })

    if not enriched:
        meta_map = {c: (nm, _rs_resolve_theme(c, sec)) for c, nm, sec, _ in RS_UNIVERSE}
        code_to_yf = {c: yf_t for c, _, _, yf_t in RS_UNIVERSE}
        return code_to_yf, meta_map, {
            'scan_mode': 'fallback_108',
            'full_market_count': len(RS_UNIVERSE),
            'active_pool_count': len(RS_UNIVERSE),
            'twse_date': u.get('date_twse', ''),
            'tpex_date': u.get('date_tpex', ''),
        }

    # v7.26：取消 340 檔上限！全市場符合基本流動性（當日成交值 ≥ 3,000 萬）之普通股＋PCB必掃一律入池
    liq30m = sorted([x for x in enriched if x['turnover'] >= 3e7], key=lambda x: x['turnover'], reverse=True)
    by_id_enr = {x['id']: x for x in enriched}
    code_to_yf = {}
    meta_map = {}
    for x in liq30m:
        c = x['id']
        if c in code_to_yf:
            continue
        suffix = '.TW' if x['market'] == '上市' else '.TWO'
        code_to_yf[c] = f'{c}{suffix}'
        sec = _rs_resolve_theme(c, ind_map.get(c) or '')
        meta_map[c] = (x['name'], sec)
    for c in sorted(REBOUND_PCB_SET):
        if c not in code_to_yf and c in by_id_enr:
            x = by_id_enr[c]
            suffix = '.TW' if x['market'] == '上市' else '.TWO'
            code_to_yf[c] = f'{c}{suffix}'
            meta_map[c] = (x['name'], _rs_resolve_theme(c, ind_map.get(c) or ''))

    return code_to_yf, meta_map, {
        'scan_mode': 'full_market_dynamic',
        'full_market_count': len(enriched),
        'active_pool_count': len(code_to_yf),
        'twse_date': u.get('date_twse', ''),
        'tpex_date': u.get('date_tpex', ''),
    }


def _rs_clean_df(df):
    if df is None or len(df) == 0:
        return None
    if isinstance(df.columns, pd.MultiIndex):
        df = df.copy()
        df.columns = df.columns.get_level_values(0)
    keep = [c for c in ['Open', 'High', 'Low', 'Close', 'Adj Close', 'Volume'] if c in df.columns]
    if 'Close' not in keep or 'Volume' not in keep:
        return None
    df = df[keep].copy()
    try:
        df.index = pd.to_datetime(df.index).tz_localize(None)
    except Exception:
        df.index = pd.to_datetime(df.index)
    df = df.dropna(subset=['Close'])
    df = df[df['Close'] > 0]
    df['Volume'] = df['Volume'].fillna(0)
    df = df[~df.index.duplicated(keep='last')].sort_index()
    # 剔除 Yahoo 尾端幽靈佔位 K 棒（量為 0 且 OHLC 全等於前日收盤）
    while len(df) >= 2:
        last = df.iloc[-1]
        prev_c = float(df['Close'].iloc[-2])
        if float(last['Volume']) == 0 and 'Open' in df.columns and 'High' in df.columns and 'Low' in df.columns:
            if (abs(float(last['Close']) - prev_c) < 1e-9
                    and abs(float(last['Open']) - prev_c) < 1e-9
                    and abs(float(last['High']) - prev_c) < 1e-9
                    and abs(float(last['Low']) - prev_c) < 1e-9):
                df = df.iloc[:-1]
                continue
        break
    # RawClose 保留未還原收盤價（計算真實 NT$ 成交金額）；Close 使用還原收盤價（計算 RS / MA20 / DC20）
    raw_c = df['Close'].astype(float)
    if 'Adj Close' in df.columns:
        adj_c = df['Adj Close'].astype(float).fillna(raw_c)
        adj_c = adj_c.where(adj_c > 0, raw_c)
    else:
        adj_c = raw_c
    out = pd.DataFrame(index=df.index)
    out['Close'] = adj_c.values
    out['RawClose'] = raw_c.values
    out['Volume'] = df['Volume'].astype(float).values
    if 'High' in df.columns:
        out['High'] = df['High'].astype(float).values
    if 'Low' in df.columns:
        out['Low'] = df['Low'].astype(float).values
    return out


def _unified_market_light(ix_act, dc20_state, ema20, ema60):
    """v7.33：全站後端統一四級大盤燈號與建議總倉位（供 RS 雷達與全市場買訊總表共用）"""
    if ix_act in ('買進', '持有') and int(dc20_state) == 1:
        return {'label': '🟢 大盤多頭（寶塔偏多＋DC20多頭）', 'suggested_position': '60%～80%', 'bcls': 'bull'}
    if ix_act in ('買進', '持有'):
        return {'label': '🟡 大盤反彈／震盪（寶塔翻多・DC20未翻）', 'suggested_position': '30%～50%', 'bcls': 'mid'}
    if float(ema20) >= float(ema60):
        return {'label': '🟠 大盤偏弱（回檔・寶塔' + str(ix_act) + '）', 'suggested_position': '15%～30%（小倉）', 'bcls': 'weak'}
    return {'label': '🔴 大盤偏弱（結構空頭・寶塔' + str(ix_act) + '）', 'suggested_position': '10%～20%（小倉試單）', 'bcls': 'bear'}


def _rs_calc_dc_state(close_1d, n_up=20, n_dn=20):
    n = len(close_1d)
    st = np.zeros(n, dtype=int)
    cur = 0
    for i in range(max(n_up, n_dn), n):
        if np.isnan(close_1d[i]):
            st[i] = cur
            continue
        hi = np.nanmax(close_1d[i - n_up:i])
        lo = np.nanmin(close_1d[i - n_dn:i])
        if cur == 0 and close_1d[i] > hi:
            cur = 1
        elif cur == 1 and close_1d[i] < lo:
            cur = 0
        st[i] = cur
    return st


def _rs_summarize_sectors(rows, reverse_rs=True, limit=None):  # v7.26: 取消 20 族上限，全部列出
    buckets = {}
    for r in rows:
        sec = r.get('sector') or '其他'
        buckets.setdefault(sec, []).append(r)
    out = []
    for sec, items in buckets.items():
        items_sorted = sorted(items, key=lambda x: x['rs'], reverse=reverse_rs)
        avg_rs = sum(x['rs'] for x in items_sorted) / len(items_sorted)
        out.append({
            'sector': sec,
            'count': len(items_sorted),
            'avg_rs': round(avg_rs, 2),
            'top_stocks': [f"{x['id']} {x['name']}" for x in items_sorted[:3]],
            'stocks': [dict(x) for x in items_sorted],  # v7.19: 該族群全部個股（多頭 RS 由大到小、空頭由小到大）
        })
    out.sort(key=lambda x: (x['count'], x['avg_rs'] if reverse_rs else -x['avg_rs']), reverse=True)
    return out if limit is None else out[:limit]


def _rs_pick_leading_themes(rows, reverse_rs=True, min_count=2, top_k=2):
    """D 版第一步：歸納家數 ≥ min_count 且族群平均 RS 排全市場前 top_k 的主流／重災族群"""
    buckets = {}
    for r in rows:
        sec = r.get('sector') or '其他'
        if sec in ('其他', '自選加測'):
            continue
        buckets.setdefault(sec, []).append(r)
    qual = []
    for sec, items in buckets.items():
        if len(items) < min_count:
            continue
        items_sorted = sorted(items, key=lambda x: x['rs'], reverse=reverse_rs)
        avg_rs = sum(x['rs'] for x in items_sorted) / len(items_sorted)
        qual.append({
            'sector': sec,
            'count': len(items_sorted),
            'avg_rs': round(avg_rs, 2),
            'top_stocks': [f"{x['id']} {x['name']}" for x in items_sorted[:3]],
            'stocks': [dict(x) for x in items_sorted],  # v7.19: 該主流／重災族群全部個股
        })
    qual.sort(key=lambda x: (x['avg_rs'] if reverse_rs else -x['avg_rs'], x['count']), reverse=True)
    return qual[:top_k]


def _rs_build_counter_trend_probe(market, leading_long_themes):
    """v7.26 ⚡ 空頭期・逆勢主流小倉試單通道（保留小倉 15%～20% 與 10MA/−7% 緊防守；
    拿掉「只看第 1 名」與「距 MA20 ≤ 15%」排除，所有達標主流個股全部列出，過熱只標示）"""
    regime = (market or {}).get('regime')
    if regime == 'bull':
        return {'active': False, 'reason': 'bull_market'}
    themes = [t for t in (leading_long_themes or []) if (t.get('count') or 0) >= 2 and t.get('avg_rs') is not None and float(t.get('avg_rs')) >= 25.0]
    if not themes:
        top = (leading_long_themes or [None])[0]
        return {
            'active': True,
            'triggered': False,
            'min_avg_rs': 25.0,
            'top_theme': top,
            'actionable': [],
            'pullback_watch': [],
        }
    enriched = []
    seen = set()
    for th in themes:
        for r in (th.get('stocks') or []):
            if r['id'] in seen:
                continue
            seen.add(r['id'])
            item = dict(r)
            close = float(item.get('close') or 0.0)
            ma10 = item.get('ma10')
            try:
                ma10 = float(ma10) if ma10 is not None else None
            except (TypeError, ValueError):
                ma10 = None
            if ma10 is not None and (np.isnan(ma10) or ma10 <= 0):
                ma10 = None
            hard_stop = round(close * 0.93, 2)
            probe_stop = round(max(ma10, hard_stop), 2) if ma10 is not None else hard_stop
            probe_stop_type = '10MA' if (ma10 is not None and ma10 >= hard_stop) else '-7%硬停損'
            probe_stop_pct = round((probe_stop / close - 1.0) * 100.0, 2) if close > 0 else None
            item['hard_stop'] = hard_stop
            item['probe_stop'] = probe_stop
            item['probe_stop_type'] = probe_stop_type
            item['probe_stop_pct'] = probe_stop_pct
            item['pullback_ref'] = round(ma10, 2) if ma10 is not None else None
            item['is_overheat'] = bool(item.get('dist_ma20_pct') is not None and float(item['dist_ma20_pct']) > 15.0)
            enriched.append(item)

    enriched.sort(key=lambda x: (1 if x.get('is_first_breakout') else 0, x.get('rs', 0.0)), reverse=True)
    return {
        'active': True,
        'triggered': True,
        'min_avg_rs': 25.0,
        'position_size': '小倉 15%～20%',
        'theme': '、'.join(t.get('sector') or '' for t in themes),
        'count': len(enriched),
        'avg_rs': themes[0].get('avg_rs'),
        'actionable': enriched,
        'pullback_watch': [x for x in enriched if x.get('is_overheat')],
    }


def _rs_select_top5(rows, leading_themes, reverse_rs=True, max_per_theme=None, limit=None):
    """v7.26：取消前 5 強與每族上限，全部列出！依「首日突破／寶塔新翻買進優先 → RS」排序，主流改為標籤（主流#1／主流#2／單兵突破）"""
    lead_rank = {t['sector']: idx + 1 for idx, t in enumerate(leading_themes or [])}
    if reverse_rs:
        ordered = sorted(rows, key=lambda x: (1 if x.get('is_first_breakout') else 0, x['rs']), reverse=True)
    else:
        ordered = sorted(rows, key=lambda x: x['rs'])
    out = []
    for r in ordered:
        if limit is not None and len(out) >= limit:
            break
        item = dict(r)
        sec = r.get('sector') or '其他'
        rk = lead_rank.get(sec)
        if rk:
            item['pick_source'] = 'theme'
            item['theme_rank'] = f'主流#{rk}'
            item['is_mainstream'] = True
        else:
            item['pick_source'] = 'solo'
            item['theme_rank'] = '單兵突破'
            item['is_mainstream'] = False
        out.append(item)
    return out


def _rs_calc_streak(c, direction='up', win=20):
    """計算連續幾天收盤創當時 20 日新高（up）或破當時 20 日低（down）"""
    n = len(c)
    streak = 0
    idx = n - 1
    while idx >= win:
        cur = c[idx]
        if np.isnan(cur):
            break
        window = c[idx - win:idx]
        if direction == 'up':
            ref = np.nanmax(window)
            if cur > ref:
                streak += 1
                idx -= 1
                continue
        else:
            ref = np.nanmin(window)
            if cur < ref:
                streak += 1
                idx -= 1
                continue
        break
    return streak


def _rs_compute_from_frames(twii_df, stock_frames, meta_map, elapsed_sec=0.0, disc_info=None):
    if twii_df is None or len(twii_df) < 65:
        return {'ok': False, 'error': '無法取得足夠的加權指數 (^TWII) 歷史資料'}
    disc = disc_info or {
        'scan_mode': 'full_market_dynamic',
        'full_market_count': len(stock_frames),
        'active_pool_count': len(stock_frames),
        'twse_date': '',
        'tpex_date': '',
    }
    ix_c = twii_df['Close'].values.astype(float)
    data_date = twii_df.index[-1].strftime('%Y-%m-%d')
    ix_dc20 = _rs_calc_dc_state(ix_c, 20, 20)
    dc20_state = int(ix_dc20[-1])
    dc20_hi = float(np.nanmax(ix_c[-20:]))
    dc20_lo = float(np.nanmin(ix_c[-20:]))
    dc20_hi_today = float(np.nanmax(ix_c[-21:-1]))
    dc20_lo_today = float(np.nanmin(ix_c[-21:-1]))
    ema20 = float(pd.Series(ix_c).ewm(span=20, adjust=False).mean().iloc[-1])
    ema60 = float(pd.Series(ix_c).ewm(span=60, adjust=False).mean().iloc[-1])
    is_struct_bear = bool(ema20 < ema60)
    ix_close = float(ix_c[-1])
    ix_prev = float(ix_c[-2]) if len(ix_c) >= 2 else ix_close
    ix_chg_pct = ((ix_close / ix_prev) - 1.0) * 100.0 if ix_prev > 0 else 0.0

    _, ix_act, _ = calc_signal(pd.Series(ix_c))
    regime = 'bull' if dc20_state == 1 else ('short' if is_struct_bear else 'cash')
    _ml = _unified_market_light(ix_act, dc20_state, ema20, ema60)
    regime_label = _ml['label'] + '｜建議倉位 ' + _ml['suggested_position']
    if _ml['bcls'] == 'bull':
        action_note = '大盤寶塔偏多且 DC20 多頭：全市場符合核心門檻（寶塔買進／持有＋站上 10MA＋成交值 ≥ 3,000 萬）全部列出，不設上限；出場紀律＝收盤破 10MA、寶塔轉賣出或 −7%。'
    elif _ml['bcls'] == 'mid':
        action_note = '大盤寶塔已翻多但 DC20 尚未翻多：建議總倉位 30%～50%（偏向下緣），精選主流不追高，嚴守 10MA／寶塔轉賣出／−7% 出場紀律。'
    elif _ml['bcls'] == 'bear':
        action_note = '大盤 DC20 翻空且 EMA20 < EMA60（結構空頭）：多方名單照常列出、不降級不判避，改以小倉（10%～20%）操作並嚴守出場紀律；跌深反彈請同步看「🔄 跌深反彈候選」。'
    else:
        action_note = '大盤 DC20 翻空但 EMA20 ≥ EMA60（回檔整理）：多方名單照常列出、不降級，建議倉位縮至 15%～30% 小倉操作，嚴守出場紀律。'

    market = {
        'close': round(ix_close, 2),
        'prev_close': round(ix_prev, 2),
        'chg_pct': round(ix_chg_pct, 2),
        'dc20_state': dc20_state,
        'dc20_hi': round(dc20_hi, 2),
        'dc20_lo': round(dc20_lo, 2),
        'dc20_hi_today': round(dc20_hi_today, 2),
        'dc20_lo_today': round(dc20_lo_today, 2),
        'ema20': round(ema20, 2),
        'ema60': round(ema60, 2),
        'is_struct_bear': is_struct_bear,
        'regime': regime,
        'tower_status': '新翻買進' if ix_act == '買進' else ix_act,
        'suggested_position': _ml['suggested_position'],
        'regime_label': regime_label,
        'action_note': action_note,
    }

    long_breakouts = []
    long_watches = []
    short_breakdowns = []
    short_watches = []
    rebound_protected_ids = set(REBOUND_PCB_SET)
    scanned = 0
    liquid_cnt = 0

    for code, df in stock_frames.items():
        if df is None or len(df) < 61:
            continue
        scanned += 1
        c = df['Close'].values.astype(float)
        raw_c = df['RawClose'].values.astype(float) if 'RawClose' in df.columns else c
        v = df['Volume'].values.astype(float)
        close = float(c[-1])
        prev_close = float(c[-2])
        if np.isnan(close) or close <= 0 or float(v[-1]) <= 0:
            continue
        # v7.26：基本流動性統一為 3,000 萬（今日成交值 ≥ 3,000 萬 OR 20 日均 ≥ 3,000 萬）
        turn = raw_c * v
        ma20_turn = float(np.nanmean(turn[-20:]))
        today_turn = float(turn[-1])
        if (np.isnan(ma20_turn) or ma20_turn < 3e7) and today_turn < 3e7:
            continue
        liquid_cnt += 1

        c20 = float(c[-21])
        c60 = float(c[-61])
        if np.isnan(c20) or c20 <= 0 or np.isnan(c60) or c60 <= 0:
            continue
        rs20 = (close / c20 - 1.0) * 100.0
        rs60 = (close / c60 - 1.0) * 100.0
        rs = 0.5 * rs20 + 0.5 * rs60

        ma20_v = float(np.nanmean(v[-20:]))
        vol_ratio = float(v[-1]) / ma20_v if ma20_v > 0 else 0.0
        hi20 = float(np.nanmax(c[-21:-1]))
        lo20 = float(np.nanmin(c[-21:-1]))
        ma20 = float(np.nanmean(c[-20:]))
        ma10 = float(np.nanmean(c[-10:]))  # v7.20：逆勢試單通道緊防守用 10MA
        chg_pct = (close / prev_close - 1.0) * 100.0 if prev_close > 0 else 0.0
        dist_hi20_pct = (close / hi20 - 1.0) * 100.0 if hi20 > 0 else 0.0
        dist_lo20_pct = (close / lo20 - 1.0) * 100.0 if lo20 > 0 else 0.0
        dist_ma20_pct = (close / ma20 - 1.0) * 100.0 if ma20 > 0 else 0.0

        hard_stop_8pct = close * 1.08
        exit_stop = min(hi20, hard_stop_8pct)
        short_stop_pct = (exit_stop / close - 1.0) * 100.0

        # v7.26：多頭核心門檻改為「寶塔翻紅／持有 ＋ 收盤站上 10MA ＋ 流動性」，創 20 日高改為標籤
        _, _t_act, _t_days = calc_signal(pd.Series(raw_c))
        _tower_action = '新翻買進' if _t_act == '買進' else ('持有' if _t_act == '持有' else _t_act)
        _is_nh20 = bool(close > hi20)
        is_long_bo = bool((_t_act in ('買進', '持有')) and (not np.isnan(ma10)) and (close > ma10))
        is_short_bd = bool((close < lo20) and (vol_ratio >= 1.5))

        bo_streak = _rs_calc_streak(c, 'up', 20) if _is_nh20 else 0
        bd_streak = _rs_calc_streak(c, 'down', 20) if (close < lo20) else 0
        _is_first_bo = bool((_t_act == '買進') or (bo_streak == 1))
        ma20_risk = 'low' if dist_ma20_pct <= 12.0 else ('mid' if dist_ma20_pct <= 20.0 else 'high')

        nm, sec = meta_map.get(code, (code, '其他'))
        sec = _rs_resolve_theme(code, sec)
        _win60 = raw_c[-60:] if len(raw_c) >= 60 else raw_c
        _hi60 = float(np.nanmax(_win60)) if len(_win60) > 0 else float(raw_c[-1])
        _drop60 = (float(raw_c[-1]) / _hi60 - 1.0) * 100.0 if _hi60 > 0 else 0.0
        # v7.26：凡跌深 ≥20% 或 PCB 必掃皆保護，一律不列空方
        _is_reb_prot = (code in REBOUND_PCB_SET) or (_drop60 <= -20.0)
        if _is_reb_prot:
            rebound_protected_ids.add(code)
        row = {
            'rebound_candidate': _is_reb_prot,
            'is_rebound': _is_reb_prot,
            'rebound_note': '🔄 跌深反彈候選中，不列空方' if _is_reb_prot else '',
            'tower_action': _tower_action,
            'hold_days': int(_t_days),
            'is_new_high_20': _is_nh20,
            'is_first_breakout': _is_first_bo,
            'is_overheat': bool(dist_ma20_pct > 15.0),
            'id': code,
            'name': nm,
            'sector': sec,
            'close': round(close, 2),
            'chg_pct': round(chg_pct, 2),
            'vol_ratio': round(vol_ratio, 2),
            'avg_turnover_yi': round(ma20_turn / 1e8, 2),
            'today_turnover_yi': round(today_turn / 1e8, 2),
            'rs20': round(rs20, 2),
            'rs60': round(rs60, 2),
            'rs': round(rs, 2),
            'hi20': round(hi20, 2),
            'lo20': round(lo20, 2),
            'exit_ma20': round(ma20, 2),
            'ma10': round(ma10, 2) if not np.isnan(ma10) else None,
            'dist_hi20_pct': round(dist_hi20_pct, 2),
            'dist_lo20_pct': round(dist_lo20_pct, 2),
            'dist_ma20_pct': round(dist_ma20_pct, 2),
            'ma20_risk': ma20_risk,
            'breakout_streak': int(bo_streak),
            'breakdown_streak': int(bd_streak),
            'hard_stop_8pct': round(hard_stop_8pct, 2),
            'exit_stop': round(exit_stop, 2),
            'short_stop_pct': round(short_stop_pct, 2),
            'is_long_breakout': is_long_bo,
            'is_short_breakdown': is_short_bd,
        }
        if is_long_bo:
            long_breakouts.append(row)
        elif -3.0 <= dist_hi20_pct <= 0.0:
            long_watches.append(row)

        # v7.24：跌深反彈候選（含全部 PCB 必掃名單）不因 RS 弱列為放空或避開
        if not _is_reb_prot:
            if is_short_bd:
                short_breakdowns.append(row)
            elif (close < lo20) or (0.0 <= dist_lo20_pct <= 3.0):
                short_watches.append(row)

    long_breakouts.sort(key=lambda x: x['rs'], reverse=True)
    long_watches.sort(key=lambda x: x['rs'], reverse=True)
    short_breakdowns.sort(key=lambda x: x['rs'])
    short_watches.sort(key=lambda x: x['rs'])

    leading_long_themes = _rs_pick_leading_themes(long_breakouts, reverse_rs=True, min_count=2, top_k=5)
    leading_short_themes = _rs_pick_leading_themes(short_breakdowns, reverse_rs=False, min_count=2, top_k=5)

    long_top5 = _rs_select_top5(long_breakouts, leading_long_themes, reverse_rs=True, max_per_theme=None, limit=None)
    short_top5 = _rs_select_top5(short_breakdowns, leading_short_themes, reverse_rs=False, max_per_theme=None, limit=None)

    breakout_sectors = _rs_summarize_sectors(long_breakouts, reverse_rs=True, limit=None)  # v7.26: 不設上限
    breakdown_sectors = _rs_summarize_sectors(short_breakdowns, reverse_rs=False, limit=None)  # v7.26: 不設上限

    counter_trend_probe = _rs_build_counter_trend_probe(market, leading_long_themes)  # v7.26

    return {
        'ok': True,
        'version': 'v7.26',
        'engine_version': 'D-v7.26',
        'scan_mode': disc['scan_mode'],
        'data_date': data_date,
        'market': market,
        'leading_long_themes': leading_long_themes,
        'leading_short_themes': leading_short_themes,
        'counter_trend_probe': counter_trend_probe,
        'breakout_sectors': breakout_sectors,
        'breakdown_sectors': breakdown_sectors,
        'long_top5': long_top5,
        'long_watch5': long_watches,
        'short_top5': short_top5,
        'short_watch5': short_watches,
        'rebound_protected_ids': sorted(rebound_protected_ids),
        'stats': {
            'scan_mode': disc['scan_mode'],
            'full_market_count': disc['full_market_count'],
            'active_pool_count': disc['active_pool_count'],
            'twse_date': disc.get('twse_date', ''),
            'tpex_date': disc.get('tpex_date', ''),
            'scanned': scanned,
            'liquid': liquid_cnt,
            'long_breakout_count': len(long_breakouts),
            'short_breakdown_count': len(short_breakdowns),
            'elapsed_sec': round(elapsed_sec, 1),
            'cached': False,
            'age_sec': 0,
        },
    }


_RS_JOB = {'state': 'idle', 'stage': '', 'done': 0, 'total': 0, 't0': 0.0, 'error': '',
           'running': False, 'extra_key': '', 'last_start': 0.0}
_RS_CHUNK = 45


def _rs_extract(raw_df, sym):
    try:
        if raw_df is None or len(raw_df) == 0:
            return None
        if isinstance(raw_df.columns, pd.MultiIndex):
            lv0 = raw_df.columns.get_level_values(0)
            if sym in lv0:
                return _rs_clean_df(raw_df[sym])
            lv1 = raw_df.columns.get_level_values(1) if raw_df.columns.nlevels > 1 else []
            if sym in lv1:
                return _rs_clean_df(raw_df.xs(sym, axis=1, level=1))
            return None
        return _rs_clean_df(raw_df)
    except Exception:
        return None


def _rs_dl(tickers):
    raw = None
    for attempt in range(2):
        try:
            raw = yf.download(tickers, period='6mo', auto_adjust=False, group_by='ticker',
                              progress=False, threads=4)
            if raw is not None and len(raw) > 0:
                return raw
        except Exception:
            raw = None
        time.sleep(1.0)
    return raw


def _rs_scan_job(extra_codes, extra_key, refresh):
    """v7.18 背景執行緒：全市場動態掃描＋D 版主流歸納（低記憶體分批），結果寫入 30 分鐘快取"""
    import gc
    st = _RS_JOB
    t0 = time.time()
    try:
        st['stage'] = '正在抓取上市櫃全市場名單與官方當日收盤…'
        off_map = _official_daily_ohlcv(force=refresh)
        code_to_yf, meta_map, disc_info = _discover_dynamic_rs_universe(force=refresh)
        for c in extra_codes:
            if c not in code_to_yf:
                code_to_yf[c] = f'{c}.TW'
                meta_map[c] = (c, _rs_resolve_theme(c, (_IND.get('data') or {}).get(c, '自選加測')))
        yf_to_code = {yf_t: c for c, yf_t in code_to_yf.items()}
        tickers = list(code_to_yf.values())
        st['stage'] = '抓取大盤與全市場活躍股日線…'
        st['total'] = len(tickers)
        st['done'] = 0

        twii_df = None
        raw = _rs_dl(['^TWII'])
        twii_df = _rs_extract(raw, '^TWII')
        del raw
        gc.collect()

        stock_frames = {}
        for k in range(0, len(tickers), _RS_CHUNK):
            chunk = tickers[k:k + _RS_CHUNK]
            df = _rs_dl(chunk)
            for sym in chunk:
                c = yf_to_code.get(sym)
                if not c:
                    continue
                try:
                    sub = _rs_extract(df, sym) if len(chunk) > 1 else _rs_clean_df(df)
                except Exception:
                    sub = None
                if sub is not None and len(sub) >= 61:
                    sub = _patch_df_with_official(sub, c, off_map)
                    _cols = [x for x in ['High', 'Low', 'Close', 'RawClose', 'Volume'] if x in sub.columns]
                    stock_frames[c] = sub[_cols].copy()
            del df
            gc.collect()
            st['done'] = min(len(tickers), k + len(chunk))
            st['stage'] = '掃描全市場活躍股中…'

        if twii_df is None or len(twii_df) < 65:
            raw = _rs_dl(['^TWII'])
            twii_df = _rs_extract(raw, '^TWII')
            del raw
            gc.collect()

        # Extra watchlist stocks that might be OTC (.TWO)
        missing_extra = [c for c in extra_codes if c not in stock_frames and code_to_yf.get(c, '').endswith('.TW')]
        if missing_extra:
            two_syms = [f'{c}.TWO' for c in missing_extra]
            raw2 = _rs_dl(two_syms)
            for c, sym in zip(missing_extra, two_syms):
                try:
                    sub = _rs_extract(raw2, sym) if len(two_syms) > 1 else _rs_clean_df(raw2)
                except Exception:
                    sub = None
                if sub is not None and len(sub) >= 61:
                    stock_frames[c] = sub[['Close', 'RawClose', 'Volume']].copy()
            del raw2
            gc.collect()

        if not stock_frames:
            raise RuntimeError('Yahoo Finance 暫時無法取得個股日線，請稍後再試')

        st['stage'] = '歸納 Top-2 主流與計算 RS 排名…'
        try:
            _RS_FRAMES_CACHE.update({'t': time.time(), 'twii_df': twii_df, 'stock_frames': dict(stock_frames), 'meta_map': dict(meta_map), 'disc_info': disc_info})
        except Exception:
            pass
        res = _rs_compute_from_frames(
            twii_df, stock_frames, meta_map,
            elapsed_sec=time.time() - t0,
            disc_info=disc_info,
        )
        stock_frames.clear()
        gc.collect()
        if not res.get('ok'):
            raise RuntimeError(res.get('error') or '計算失敗')
        if not extra_key:
            _snap_save_live('rs-radar', res)
        with _RS_LOCK:
            _RS_CACHE['t'] = time.time()
            _RS_CACHE['data'] = res
            _RS_CACHE['extra_key'] = extra_key
            st['state'] = 'ready'
            st['stage'] = '完成'
            st['error'] = ''
    except Exception as ex:
        with _RS_LOCK:
            st['state'] = 'error'
            st['error'] = str(ex)
    finally:
        with _RS_LOCK:
            st['running'] = False

@app.route('/api/rs-radar', methods=['GET'])
def api_rs_radar():
    """v7.17：永不阻塞。state: running／ready／error。?refresh=1 強制重掃；?extra= 自選加測代號"""
    refresh = request.args.get('refresh', '').strip() in ('1', 'true', 'yes')
    extra_raw = request.args.get('extra', '').strip()
    extra_codes = []
    if extra_raw:
        for tok in extra_raw.split(','):
            c = tok.strip()
            if c.isdigit() and 4 <= len(c) <= 6:
                extra_codes.append(c)
    extra_key = ','.join(sorted(set(extra_codes)))

    now = time.time()
    st = _RS_JOB
    if (not refresh) and (not extra_key):
        mem_ts = _RS_CACHE['t'] if (_RS_CACHE['data'] is not None and _RS_CACHE['extra_key'] == '') else 0.0
        snap, snap_ts, _ = _snap_try_load('rs-radar', mem_ts=mem_ts)
        if snap:
            with _RS_LOCK:
                _RS_CACHE['t'] = snap_ts
                _RS_CACHE['data'] = snap
                _RS_CACHE['extra_key'] = ''
                st['state'] = 'ready'
            out = dict(snap)
            out['state'] = 'ready'
            out['cached'] = True
            return jsonify(_clean(out))
    with _RS_LOCK:
        cached = (_RS_CACHE['data'] is not None and _RS_CACHE['extra_key'] == extra_key
                  and (now - _RS_CACHE['t']) < _RS_TTL)
        if st['running']:
            return jsonify({'ok': True, 'state': 'running', 'stage': st['stage'], 'done': st['done'],
                            'total': st['total'], 'elapsed': int(now - st['t0'])})
        if cached and not refresh:
            out = dict(_RS_CACHE['data'])
            s2 = dict(out.get('stats') or {})
            s2['cached'] = True
            s2['age_sec'] = int(now - _RS_CACHE['t'])
            out['stats'] = s2
            out['state'] = 'ready'
            out['cached'] = True
            return jsonify(_clean(out))
        # 剛掃完 30 秒內的重複 refresh 不重跑
        if refresh and cached and (now - _RS_CACHE['t']) <= 30:
            out = dict(_RS_CACHE['data'])
            s2 = dict(out.get('stats') or {})
            s2['cached'] = True
            s2['age_sec'] = int(now - _RS_CACHE['t'])
            out['stats'] = s2
            out['state'] = 'ready'
            out['cached'] = True
            return jsonify(_clean(out))
        # 上次掃描失敗且沒有任何可用快取：回報一次 error，下一次請求再重新啟動掃描
        if (st['state'] == 'error' and not refresh and not st.get('err_served')
                and (_RS_CACHE['data'] is None or _RS_CACHE['extra_key'] != extra_key)):
            st['err_served'] = True
            return jsonify({'ok': False, 'state': 'error', 'error': st['error'] or '掃描失敗，請稍後再試'})
        st['running'] = True
        st['state'] = 'running'
        st['stage'] = '正在抓取上市櫃全市場名單…'
        st['done'] = 0
        st['total'] = 0
        st['t0'] = now
        st['last_start'] = now
        st['error'] = ''
        st['err_served'] = False
        st['extra_key'] = extra_key
        _threading.Thread(target=_rs_scan_job, args=(extra_codes, extra_key, refresh), daemon=True).start()
    return jsonify({'ok': True, 'state': 'running', 'stage': '正在抓取上市櫃全市場名單…',
                    'done': 0, 'total': 0, 'elapsed': 0})




# ════════ v7.26：✅ 全市場買訊總表（GET /api/market-buy-table，支援 ?asof=YYYY-MM-DD 重播）════════
_BT_CACHE = {}  # asof -> {'t': float, 'data': dict}
_BT_LOCK = _threading.Lock()
_BT_JOB = {'state': 'idle', 'stage': '', 'done': 0, 'total': 0, 't0': 0.0, 'error': '', 'running': False}


def _buy_table_compute_from_frames(twii_df, stock_frames, meta_map, elapsed_sec=0.0, disc_info=None, asof=''):
    """v7.26 全市場買訊總表核心計算（三條門檻：寶塔翻紅或持有＋收盤站上 10MA＋成交值 ≥ 3,000 萬；其餘全為標籤）"""
    if twii_df is None or len(twii_df) < 25:
        return {'ok': False, 'error': '無法取得足夠的加權指數 (^TWII) 歷史資料'}
    if asof:
        try:
            cutoff = pd.to_datetime(asof)
            twii_df = twii_df[twii_df.index <= cutoff]
            sliced = {}
            for code, df in stock_frames.items():
                if df is not None and len(df) > 0:
                    s = df[df.index <= cutoff]
                    if len(s) >= 21:
                        sliced[code] = s
            stock_frames = sliced
        except Exception:
            pass
    if len(twii_df) < 25:
        return {'ok': False, 'error': f'截斷至 {asof} 後加權指數資料不足'}

    ix_c = twii_df['RawClose'].values.astype(float) if 'RawClose' in twii_df.columns else twii_df['Close'].values.astype(float)
    data_date = twii_df.index[-1].strftime('%Y-%m-%d')
    ix_dc20 = _rs_calc_dc_state(ix_c, 20, 20)
    dc20_state = int(ix_dc20[-1])
    ema20 = float(pd.Series(ix_c).ewm(span=20, adjust=False).mean().iloc[-1])
    ema60 = float(pd.Series(ix_c).ewm(span=60, adjust=False).mean().iloc[-1])
    _, ix_act, _ = calc_signal(pd.Series(ix_c))
    ix_close = float(ix_c[-1])
    ix_prev = float(ix_c[-2]) if len(ix_c) >= 2 else ix_close
    ix_chg = ((ix_close / ix_prev) - 1.0) * 100.0 if ix_prev > 0 else 0.0

    _ml = _unified_market_light(ix_act, dc20_state, ema20, ema60)
    light_label, sug_pos, bcls = _ml['label'], _ml['suggested_position'], _ml['bcls']

    market = {
        'close': round(ix_close, 2),
        'chg_pct': round(ix_chg, 2),
        'tower_status': '新翻買進' if ix_act == '買進' else ix_act,
        'dc20_state': dc20_state,
        'ema20': round(ema20, 2),
        'ema60': round(ema60, 2),
        'light_label': light_label,
        'suggested_position': sug_pos,
        'banner_cls': bcls,
    }

    rows = []
    scanned = 0
    for code, df in stock_frames.items():
        if df is None or len(df) < 21:
            continue
        scanned += 1
        c = df['Close'].values.astype(float)
        raw_c = df['RawClose'].values.astype(float) if 'RawClose' in df.columns else c
        v = df['Volume'].values.astype(float)
        close = float(raw_c[-1])
        prev_close = float(raw_c[-2])
        if np.isnan(close) or close <= 0 or float(v[-1]) <= 0:
            continue
        turn = raw_c * v
        ma20_turn = float(np.nanmean(turn[-20:]))
        today_turn = float(turn[-1])
        if (np.isnan(ma20_turn) or ma20_turn < 3e7) and today_turn < 3e7:
            continue
        ma10 = float(np.nanmean(raw_c[-10:]))
        if np.isnan(ma10) or close <= ma10:
            continue
        _, raw_act, hold_days = calc_signal(pd.Series(raw_c))
        if raw_act not in ('買進', '持有'):
            continue

        ma20 = float(np.nanmean(raw_c[-20:]))
        dist_ma20 = (close / ma20 - 1.0) * 100.0 if ma20 > 0 else 0.0
        hi20 = float(np.nanmax(c[-21:-1])) if len(c) >= 21 else float(np.nanmax(c[:-1]))
        is_nh20 = bool(float(c[-1]) > hi20)
        bo_streak = _rs_calc_streak(c, 'up', 20) if is_nh20 else 0
        is_first = bool((raw_act == '買進') or (bo_streak == 1))

        c20 = float(c[-21]) if len(c) >= 21 else float(c[0])
        c60 = float(c[-61]) if len(c) >= 61 else float(c[0])
        rs20 = (float(c[-1]) / c20 - 1.0) * 100.0 if c20 > 0 else 0.0
        rs60 = (float(c[-1]) / c60 - 1.0) * 100.0 if c60 > 0 else 0.0
        rs = 0.5 * rs20 + 0.5 * rs60

        ma5_v = float(np.nanmean(v[-6:-1])) if len(v) >= 6 else float(np.nanmean(v[-5:]))
        vol_ratio = float(v[-1]) / ma5_v if (ma5_v and ma5_v > 0) else 0.0
        chg_pct = (close / prev_close - 1.0) * 100.0 if prev_close > 0 else 0.0

        win60 = raw_c[-60:] if len(raw_c) >= 60 else raw_c
        hi60 = float(np.nanmax(win60))
        drop60 = (close / hi60 - 1.0) * 100.0 if hi60 > 0 else 0.0
        is_reb = bool((code in REBOUND_PCB_SET) or (drop60 <= -20.0))

        h_today = float(df['High'].values[-1]) if 'High' in df.columns and float(df['High'].values[-1]) > 0 else close
        prev2_hi = float(np.nanmax(raw_c[-2:]))
        next_trigger = max(prev2_hi, h_today)
        hard_stop = close * 0.93
        stop_loss = max(ma10, hard_stop)
        stop_type = '10MA' if ma10 >= hard_stop else '-7%'

        nm, sec = meta_map.get(code, (code, '其他'))
        sec = _rs_resolve_theme(code, sec)
        s_date = df.index[-1].strftime('%Y-%m-%d')
        stale_date = s_date if s_date != data_date else ''
        tower_action = '新翻買進' if raw_act == '買進' else '持有'
        tower_label = '新翻買進' if raw_act == '買進' else f'持有第 {max(1, int(hold_days))} 天'

        rows.append({
            'id': code,
            'name': nm,
            'sector': sec,
            'close': round(close, 2),
            'chg_pct': round(chg_pct, 2),
            'tower_action': tower_action,
            'hold_days': int(hold_days),
            'tower_label': tower_label,
            'is_new_high_20': is_nh20,
            'breakout_streak': int(bo_streak),
            'is_first_breakout': is_first,
            'dist_ma20_pct': round(dist_ma20, 2),
            'ma20_risk': 'low' if dist_ma20 <= 12.0 else ('mid' if dist_ma20 <= 20.0 else 'high'),
            'is_overheat': bool(dist_ma20 > 15.0),
            'vol_ratio': round(vol_ratio, 2),
            'today_turnover_yi': round(today_turn / 1e8, 2),
            'avg_turnover_yi': round(ma20_turn / 1e8, 2),
            'rs': round(rs, 2),
            'rs20': round(rs20, 2),
            'rs60': round(rs60, 2),
            'is_rebound': is_reb,
            'rebound_candidate': is_reb,
            'next_trigger': round(next_trigger, 2),
            'stop_loss': round(stop_loss, 2),
            'stop_type': stop_type,
            'ma10': round(ma10, 2),
            'ma20': round(ma20, 2),
            'data_date': s_date,
            'stale_date': stale_date,
        })

    leading = _rs_pick_leading_themes(rows, reverse_rs=True, min_count=2, top_k=5)
    lead_rank = {t['sector']: idx + 1 for idx, t in enumerate(leading)}
    for r in rows:
        rk = lead_rank.get(r['sector'])
        if rk:
            r['theme_rank'] = f'主流#{rk}'
            r['is_mainstream'] = True
        else:
            r['theme_rank'] = '單兵突破'
            r['is_mainstream'] = False

    rows.sort(key=lambda x: (1 if x['is_first_breakout'] else 0, x['rs']), reverse=True)
    return {
        'ok': True,
        'version': 'v7.26',
        'data_date': data_date,
        'market': market,
        'leading_themes': [{'sector': t['sector'], 'count': t['count'], 'avg_rs': t['avg_rs']} for t in leading],
        'rows': rows,
        'stats': {
            'scanned': scanned,
            'total_count': len(rows),
            'new_buy_count': sum(1 for r in rows if r['tower_action'] == '新翻買進'),
            'nh20_count': sum(1 for r in rows if r['is_new_high_20']),
            'elapsed_sec': round(elapsed_sec, 1),
            'cached': False,
        },
    }


def _bt_scan_job(refresh, asof):
    import gc
    st = _BT_JOB
    t0 = time.time()
    try:
        twii_df = None
        stock_frames = None
        meta_map = None
        disc_info = None
        if (not refresh) and _RS_FRAMES_CACHE.get('twii_df') is not None and (time.time() - _RS_FRAMES_CACHE.get('t', 0.0) < _RS_TTL):
            twii_df = _RS_FRAMES_CACHE['twii_df']
            stock_frames = dict(_RS_FRAMES_CACHE.get('stock_frames') or {})
            meta_map = dict(_RS_FRAMES_CACHE.get('meta_map') or {})
            disc_info = _RS_FRAMES_CACHE.get('disc_info')
        else:
            st['stage'] = '讀取全市場名單與官方當日收盤（成交值 ≥ 3,000 萬）…'
            off_map = _official_daily_ohlcv(force=refresh)
            code_to_yf, meta_map, disc_info = _discover_dynamic_rs_universe(force=refresh)
            yf_to_code = {yf_t: c for c, yf_t in code_to_yf.items()}
            tickers = list(code_to_yf.values())
            st['total'] = len(tickers)
            st['done'] = 0
            st['stage'] = '抓取大盤與全市場個股日線…'
            raw = _rs_dl(['^TWII'])
            twii_df = _rs_extract(raw, '^TWII')
            del raw
            gc.collect()
            stock_frames = {}
            for k in range(0, len(tickers), _RS_CHUNK):
                chunk = tickers[k:k + _RS_CHUNK]
                df = _rs_dl(chunk)
                for sym in chunk:
                    c = yf_to_code.get(sym)
                    if not c:
                        continue
                    try:
                        sub = _rs_extract(df, sym) if len(chunk) > 1 else _rs_clean_df(df)
                    except Exception:
                        sub = None
                    if sub is not None and len(sub) >= 21:
                        sub = _patch_df_with_official(sub, c, off_map)
                        _cols = [x for x in ['High', 'Low', 'Close', 'RawClose', 'Volume'] if x in sub.columns]
                        stock_frames[c] = sub[_cols].copy()
                del df
                gc.collect()
                st['done'] = min(len(tickers), k + len(chunk))
            if twii_df is not None and stock_frames:
                _RS_FRAMES_CACHE.update({
                    't': time.time(),
                    'twii_df': twii_df,
                    'stock_frames': dict(stock_frames),
                    'meta_map': dict(meta_map),
                    'disc_info': disc_info,
                })
        st['stage'] = '計算全市場買訊總表…'
        res = _buy_table_compute_from_frames(twii_df, stock_frames, meta_map, elapsed_sec=time.time() - t0, disc_info=disc_info, asof=asof)
        if not res.get('ok'):
            raise RuntimeError(res.get('error') or '計算失敗')
        if not asof:
            _snap_save_live('market-buy-table', res)
        with _BT_LOCK:
            _BT_CACHE[asof] = {'t': time.time(), 'data': res}
            st['state'] = 'ready'
            st['stage'] = '完成'
            st['error'] = ''
    except Exception as ex:
        with _BT_LOCK:
            st['state'] = 'error'
            st['error'] = str(ex)
    finally:
        with _BT_LOCK:
            st['running'] = False


@app.route('/api/market-buy-table', methods=['GET'])
def api_market_buy_table():
    """v7.26 唯讀 GET /api/market-buy-table：✅ 全市場買訊總表（背景掃描＋30分鐘快取，支援 ?asof=YYYY-MM-DD）"""
    refresh = request.args.get('refresh', '').strip() in ('1', 'true', 'yes')
    asof = request.args.get('asof', '').strip()
    now = time.time()
    st = _BT_JOB
    if (not refresh) and (not asof):
        c0 = _BT_CACHE.get('')
        snap, snap_ts, _ = _snap_try_load('market-buy-table', mem_ts=c0['t'] if c0 else 0.0)
        if snap:
            with _BT_LOCK:
                _BT_CACHE[''] = {'t': snap_ts, 'data': snap}
                st['state'] = 'ready'
            out = dict(snap)
            out['state'] = 'ready'
            return jsonify(_clean(out))
    with _BT_LOCK:
        c_entry = _BT_CACHE.get(asof)
        cached = c_entry is not None and (now - c_entry['t']) < _RS_TTL
        if st['running']:
            return jsonify({'ok': True, 'state': 'running', 'stage': st['stage'], 'done': st['done'],
                            'total': st['total'], 'elapsed': int(now - st['t0'])})
        if cached and not refresh:
            out = dict(c_entry['data'])
            s2 = dict(out.get('stats') or {})
            s2['cached'] = True
            s2['age_sec'] = int(now - c_entry['t'])
            out['stats'] = s2
            out['state'] = 'ready'
            return jsonify(_clean(out))
        st['running'] = True
        st['state'] = 'running'
        st['stage'] = '啟動全市場買訊掃描…'
        st['done'] = 0
        st['total'] = 0
        st['t0'] = now
        st['error'] = ''
        _threading.Thread(target=_bt_scan_job, args=(refresh, asof), daemon=True).start()
    return jsonify({'ok': True, 'state': 'running', 'stage': st['stage'], 'done': 0, 'total': 0, 'elapsed': 0})


# ════════ v7.24：🔄 空頭跌深反彈・前主流回歸通道（唯讀 GET /api/rebound-radar）════════
_REB_TTL = 1800
_REB_LOCK = _threading.Lock()
_REB_CACHE = {}  # key=asof ('' for latest) -> {'t': float, 'data': dict}
_REB_JOB = {
    'state': 'idle', 'stage': '', 'done': 0, 'total': 0, 't0': 0.0,
    'error': '', 'running': False, 'asof': '', 'last_start': 0.0, 'err_served': False,
}
_RS_UNIV_YF_MAP = {c: (nm, yf_t) for c, nm, _, yf_t in RS_UNIVERSE}


def _reb_discover_universe(force=False):
    """動態組合跌深反彈候選下載池：全市場活躍股（_discover_dynamic_rs_universe）＋16大細分主題全體＋PCB必掃29檔"""
    code_to_yf, meta_map, disc_info = _discover_dynamic_rs_universe(force=force)
    ind_map = _IND.get('data') or {}
    mv_by_id = {}
    try:
        u = _MV.get('data') or {}
        for r in (u.get('rows') or []):
            cid = str(r.get('id') or '').strip()
            if cid:
                mv_by_id[cid] = r
    except Exception:
        pass

    must_codes = set(REBOUND_PCB_SET)
    for th_codes in RS_FINE_THEMES.values():
        must_codes.update(th_codes)

    for c in sorted(must_codes):
        if c in code_to_yf:
            continue
        if c in mv_by_id:
            r = mv_by_id[c]
            sfx = '.TW' if str(r.get('market') or '上市').strip() == '上市' else '.TWO'
            code_to_yf[c] = f'{c}{sfx}'
            nm = str(r.get('name') or c).strip()
        elif c in _RS_UNIV_YF_MAP:
            nm, yf_t = _RS_UNIV_YF_MAP[c]
            code_to_yf[c] = yf_t
        else:
            yf_t = resolve_ticker(c)
            code_to_yf[c] = yf_t
            nm = c
            try:
                if twstock and c in twstock.codes:
                    nm = getattr(twstock.codes[c], 'name', c) or c
            except Exception:
                pass
        meta_map[c] = (nm, _rs_resolve_theme(c, ind_map.get(c) or ''))

    return code_to_yf, meta_map, disc_info


def _reb_detect_dynamic_themes(stock_frames, meta_map):
    """檢查近 120 個交易日內，哪些細分主題曾進入 RS 前 2 名，動態併入核心前主流族群"""
    active = list(REBOUND_CORE_THEMES)
    dynamic_added = []
    snapshots = [0, 20, 40, 60]
    seen_top2 = set()
    for back in snapshots:
        theme_rs = {}
        for code, df in stock_frames.items():
            if df is None or len(df) < 61 + back:
                continue
            sub = df.iloc[:len(df) - back] if back > 0 else df
            c = sub['Close'].values.astype(float)
            if len(c) < 61 or c[-1] <= 0 or c[-21] <= 0 or c[-61] <= 0:
                continue
            rs = 0.5 * ((c[-1] / c[-21] - 1.0) * 100.0) + 0.5 * ((c[-1] / c[-61] - 1.0) * 100.0)
            _, sec = meta_map.get(code, (code, '其他'))
            sec = _rs_resolve_theme(code, sec)
            if sec in RS_FINE_THEMES:
                theme_rs.setdefault(sec, []).append(rs)
        ranked = [
            (th, float(np.mean(vals)))
            for th, vals in theme_rs.items()
            if len(vals) >= 2
        ]
        ranked.sort(key=lambda x: x[1], reverse=True)
        for th, _ in ranked[:2]:
            seen_top2.add(th)
    for th in sorted(seen_top2):
        if th not in active:
            active.append(th)
            dynamic_added.append(th)
    return active, dynamic_added


def _reb_calc_market(twii_df):
    """大盤反彈觸發燈 (a)(b)(c)(d) ＋ 大盤跌深區背景燈（距 60 日高 ≥ 10%）"""
    ix_c = twii_df['RawClose'].values.astype(float) if 'RawClose' in twii_df.columns else twii_df['Close'].values.astype(float)
    n = len(ix_c)
    ix_close = float(ix_c[-1])
    ix_prev = float(ix_c[-2]) if n >= 2 else ix_close
    ix_chg_pct = ((ix_close / ix_prev) - 1.0) * 100.0 if ix_prev > 0 else 0.0

    win60 = ix_c[-60:] if n >= 60 else ix_c
    hi60 = float(np.nanmax(win60))
    drop_60hi_pct = (ix_close / hi60 - 1.0) * 100.0 if hi60 > 0 else 0.0
    market_deep_drop = bool(drop_60hi_pct <= -10.0)

    ma5_today = float(np.nanmean(ix_c[-5:])) if n >= 5 else ix_close
    ma5_prev = float(np.nanmean(ix_c[-6:-1])) if n >= 6 else ix_prev
    ma10 = float(np.nanmean(ix_c[-10:])) if n >= 10 else ix_close
    ma20 = float(np.nanmean(ix_c[-20:])) if n >= 20 else ix_close
    ma60 = float(np.nanmean(ix_c[-60:])) if n >= 60 else ix_close
    ma60_prev5 = float(np.nanmean(ix_c[-65:-5])) if n >= 65 else ma60
    is_track2 = bool((ix_close < ma60) or (ma60 < ma60_prev5))
    track_label = '軌道二（非多頭／季線下或下彎）' if is_track2 else '軌道一（多頭趨勢）'

    _, raw_act, _ = calc_signal(pd.Series(ix_c))
    tower_map = {'買進': '新翻買進', '持有': '持有', '賣出': '新翻賣出', '空手': '空手'}
    tower_status = tower_map.get(raw_act, raw_act)
    prev2_hi = float(np.nanmax(ix_c[-3:-1])) if n >= 3 else ix_prev

    # (a) 日線寶塔翻紅：收盤 > 前 2 日最高
    cond_a = bool(raw_act == '買進' or ix_close > prev2_hi)
    # (b) 加權單日漲 ≥ 1.5%
    cond_b = bool(ix_chg_pct >= 1.5)
    # (c) 加權 10 日跌幅 ≥ 5% 後，首日收盤站回 5MA
    drop10_hit = False
    if n >= 11:
        ret10 = (ix_prev / float(ix_c[-11]) - 1.0) * 100.0 if ix_c[-11] > 0 else 0.0
        peak10 = float(np.nanmax(ix_c[-11:-1]))
        trough10 = float(np.nanmin(ix_c[-10:]))
        dd10 = (trough10 / peak10 - 1.0) * 100.0 if peak10 > 0 else 0.0
        drop10_hit = (ret10 <= -5.0) or (dd10 <= -5.0)
    cond_c = bool(drop10_hit and (ix_close >= ma5_today) and (ix_prev < ma5_prev))
    # (d) 第 3／4 類落底警戒（急跌極值：10日負乖離 ≤ -5% 或 RSI14 ≤ 30 且出現止穩／反彈，或 _MKT_CACHE 急跌極值）
    bias10 = (ix_close / ma10 - 1.0) * 100.0 if ma10 > 0 else 0.0
    try:
        rsi14 = float(mk_rsi(pd.Series(ix_c), 14).iloc[-1])
    except Exception:
        rsi14 = 50.0
    cond_d = bool((bias10 <= -5.0 or rsi14 <= 30.0) and ix_chg_pct > 0)
    try:
        if not cond_d and isinstance(_MKT_CACHE, dict):
            mk_d = _MKT_CACHE.get('data') or {}
            if '急跌極值' in str(mk_d.get('極值偵測') or ''):
                cond_d = True
    except Exception:
        pass

    all_conditions = [
        {'code': 'a', 'hit': cond_a, 'label': f'(a) 日線寶塔翻紅（收盤 > 前2日高 {round(prev2_hi, 1)}）'},
        {'code': 'b', 'hit': cond_b, 'label': f'(b) 加權單日漲 ≥ 1.5%（今 {ix_chg_pct:+.2f}%）'},
        {'code': 'c', 'hit': cond_c, 'label': '(c) 10日跌 ≥ 5% 後首日站回 5MA'},
        {'code': 'd', 'hit': cond_d, 'label': f'(d) 落底警戒（10日乖離 {bias10:+.1f}%／RSI {rsi14:.0f}）'},
    ]
    triggers = [c['label'] for c in all_conditions if c['hit']]
    triggered = bool(len(triggers) > 0)
    bg_label = f'📉 大盤跌深區（距60日高 {drop_60hi_pct:.1f}%）' if market_deep_drop else f'大盤距60日高 {drop_60hi_pct:.1f}%'

    return {
        'close': round(ix_close, 2),
        'prev_close': round(ix_prev, 2),
        'chg_pct': round(ix_chg_pct, 2),
        'hi60': round(hi60, 2),
        'drop_60hi_pct': round(drop_60hi_pct, 2),
        'market_deep_drop': market_deep_drop,
        'bg_label': bg_label,
        'ma5': round(ma5_today, 2),
        'ma20': round(ma20, 2),
        'ma60': round(ma60, 2),
        'is_track2': is_track2,
        'track_label': track_label,
        'tower_status': tower_status,
        'prev2_hi': round(prev2_hi, 2),
        'triggered': triggered,
        'light_label': '🔄 大盤反彈觸發亮燈' if triggered else '⏳ 大盤反彈待觸發',
        'triggers': triggers,
        'all_conditions': all_conditions,
    }


def _reb_compute_from_frames(twii_df, stock_frames, meta_map, elapsed_sec=0.0, disc_info=None, asof=''):
    if twii_df is None or len(twii_df) < 25:
        return {'ok': False, 'error': '無法取得足夠的加權指數 (^TWII) 歷史資料'}

    # 若指定 asof=YYYY-MM-DD（唯讀歷史重播），截斷所有 DataFrame 到 <= asof
    if asof:
        try:
            cutoff = pd.to_datetime(asof)
            twii_df = twii_df[twii_df.index <= cutoff]
            sliced_frames = {}
            for code, df in stock_frames.items():
                if df is not None and len(df) > 0:
                    s = df[df.index <= cutoff]
                    if len(s) >= 21:
                        sliced_frames[code] = s
            stock_frames = sliced_frames
        except Exception:
            pass

    if len(twii_df) < 25:
        return {'ok': False, 'error': f'截斷至 {asof} 後加權指數資料不足'}

    data_date = twii_df.index[-1].strftime('%Y-%m-%d')
    market = _reb_calc_market(twii_df)
    active_themes, dynamic_added = _reb_detect_dynamic_themes(stock_frames, meta_map)
    active_theme_set = set(active_themes)

    tower_map = {'買進': '新翻買進', '持有': '持有', '賣出': '新翻賣出', '空手': '空手'}
    candidates = []
    scanned = 0

    for code, df in stock_frames.items():
        if df is None or len(df) < 21:
            continue
        nm, raw_sec = meta_map.get(code, (code, '其他'))
        sec = _rs_resolve_theme(code, raw_sec)
        is_pcb_must = (code in REBOUND_PCB_SET)
        is_prev_main = (sec in active_theme_set)
        # v7.26：取消「僅限前主流族群」限制，全市場跌深股皆可進榜，前主流改為標籤
        scanned += 1
        raw_c = df['RawClose'].values.astype(float) if 'RawClose' in df.columns else df['Close'].values.astype(float)
        v = df['Volume'].values.astype(float)
        close = float(raw_c[-1])
        prev_close = float(raw_c[-2])
        if np.isnan(close) or close <= 0:
            continue

        chg_pct = (close / prev_close - 1.0) * 100.0 if prev_close > 0 else 0.0
        win60 = raw_c[-60:] if len(raw_c) >= 60 else raw_c
        hi60 = float(np.nanmax(win60))
        lo60 = float(np.nanmin(win60))
        drop_60hi_pct = (close / hi60 - 1.0) * 100.0 if hi60 > 0 else 0.0

        ma20 = float(np.nanmean(raw_c[-20:]))
        ma60 = float(np.nanmean(win60))
        bias_ma20_pct = (close / ma20 - 1.0) * 100.0 if ma20 > 0 else 0.0
        bias_ma60_pct = (close / ma60 - 1.0) * 100.0 if ma60 > 0 else 0.0

        turn = raw_c * v
        ma20_turn = float(np.nanmean(turn[-20:]))
        today_turn = float(turn[-1])
        avg_turn_yi = ma20_turn / 1e8 if not np.isnan(ma20_turn) else 0.0
        today_turn_yi = today_turn / 1e8 if not np.isnan(today_turn) else 0.0

        # v7.26：非 PCB 流動性由 2 億降為基本流動性 3,000 萬（今日或 20 日均 ≥ 3,000 萬）
        meets_liq = bool(ma20_turn >= 3e7 or today_turn >= 3e7)
        meets_drop = bool(drop_60hi_pct <= -20.0)
        meets_criteria = bool(meets_liq and meets_drop)
        if not is_pcb_must and not meets_criteria:
            continue

        if meets_criteria:
            criteria_note = '前主流達標' if is_prev_main else '全市場達標'
        else:
            miss = []
            if not meets_drop:
                miss.append('跌幅<20%')
            if not meets_liq:
                miss.append('量<3000萬')
            criteria_note = 'PCB必掃(' + '/'.join(miss) + ')'

        # 跌深等級（依 2026-12-29 規格）
        if drop_60hi_pct <= -50.0 and bias_ma20_pct <= -15.0:
            drop_level, drop_rank, pos_pct = '極深', 3, '5%（極深，通道合計 ≤20%）'
        elif drop_60hi_pct <= -30.0 and bias_ma20_pct <= -10.0:
            drop_level, drop_rank, pos_pct = '深跌', 2, '4%（深跌，通道合計 ≤20%）'
        else:
            drop_level, drop_rank, pos_pct = '一般回檔', 1, '3%（一般，通道合計 ≤20%）'

        # 5日量比（今日量／前5日均量）
        ma5_v = float(np.nanmean(v[-6:-1])) if len(v) >= 6 else float(np.nanmean(v[-5:]))
        if np.isnan(ma5_v) or ma5_v <= 0:
            ma5_v = float(np.nanmean(v[-5:]))
        vol_ratio_5d = float(v[-1]) / ma5_v if (ma5_v and ma5_v > 0) else 0.0

        # 寶塔線狀態（沿用全站既有 calc_signal）
        _, raw_act, hold_days = calc_signal(pd.Series(raw_c))
        tower_status = tower_map.get(raw_act, raw_act)

        today_trigger = float(np.nanmax(raw_c[-3:-1])) if len(raw_c) >= 3 else prev_close
        next_trigger = float(np.nanmax(raw_c[-2:]))

        is_limit_up = bool(chg_pct >= 9.5)
        is_breakout_today = bool((tower_status == '新翻買進') or (close > today_trigger))

        if is_limit_up:
            status_code = 'limit_up'
            status_tag = '🔒 漲停不追，等持有＋收跌'
            trigger_price = today_trigger
            prev2_low = float(np.nanmin(raw_c[-3:-1])) if len(raw_c) >= 3 else float(np.nanmin(raw_c[-2:]))
        elif is_breakout_today and vol_ratio_5d >= 1.3:
            status_code = 'triggered_vol'
            status_tag = '🔥 今日已突破觸發（放量 ≥1.3x）'
            trigger_price = today_trigger
            prev2_low = float(np.nanmin(raw_c[-3:-1])) if len(raw_c) >= 3 else float(np.nanmin(raw_c[-2:]))
        elif is_breakout_today:
            status_code = 'triggered'
            status_tag = f'🔥 今日已突破觸發（量比 {vol_ratio_5d:.2f}x）'
            trigger_price = today_trigger
            prev2_low = float(np.nanmin(raw_c[-3:-1])) if len(raw_c) >= 3 else float(np.nanmin(raw_c[-2:]))
        elif tower_status == '持有' and chg_pct < 0:
            status_code = 'hold_dip'
            status_tag = '🟠 持有＋收跌 低接'
            trigger_price = next_trigger
            prev2_low = float(np.nanmin(raw_c[-2:]))
        elif tower_status == '持有':
            status_code = 'holding'
            status_tag = '📈 寶塔持有續抱'
            trigger_price = next_trigger
            prev2_low = float(np.nanmin(raw_c[-2:]))
        else:
            status_code = 'waiting'
            status_tag = '⏳ 待觸發'
            trigger_price = next_trigger
            prev2_low = float(np.nanmin(raw_c[-2:]))

        stop_7pct = close * 0.93
        stop_loss = max(prev2_low, stop_7pct) if prev2_low < close else stop_7pct
        target_1 = ma20
        target_2 = lo60 + 0.5 * (hi60 - lo60)

        sort_score = abs(min(0.0, drop_60hi_pct)) * max(avg_turn_yi, 0.01)

        candidates.append({
            'id': code,
            'name': nm,
            'sector': sec,
            'is_pcb_must': is_pcb_must,
            'meets_criteria': meets_criteria,
            'criteria_note': criteria_note,
            'close': round(close, 2),
            'chg_pct': round(chg_pct, 2),
            'hi60': round(hi60, 2),
            'lo60': round(lo60, 2),
            'drop_60hi_pct': round(drop_60hi_pct, 2),
            'bias_ma20_pct': round(bias_ma20_pct, 2),
            'bias_ma60_pct': round(bias_ma60_pct, 2),
            'drop_level': drop_level,
            'drop_level_rank': drop_rank,
            'avg_turnover_yi': round(avg_turn_yi, 2),
            'today_turnover_yi': round(today_turn_yi, 2),
            'vol_ratio_5d': round(vol_ratio_5d, 2),
            'tower_status': tower_status,
            'hold_days': int(hold_days),
            'trigger_price': round(trigger_price, 2),
            'today_trigger_price': round(today_trigger, 2),
            'next_trigger_price': round(next_trigger, 2),
            'status_code': status_code,
            'status_tag': status_tag,
            'prev2_low': round(prev2_low, 2),
            'stop_loss': round(stop_loss, 2),
            'target_1': round(target_1, 2),
            'target_2': round(target_2, 2),
            'position_advice': pos_pct,
            'sort_score': round(sort_score, 2),
        })

    # 排序：極深 > 深跌 > 一般回檔；同等級內依「距 60 日高跌幅 × 流動性」由大到小
    candidates.sort(key=lambda x: (x['drop_level_rank'], x['sort_score']), reverse=True)

    ext_cnt = sum(1 for c in candidates if c['drop_level'] == '極深')
    deep_cnt = sum(1 for c in candidates if c['drop_level'] == '深跌')
    norm_cnt = sum(1 for c in candidates if c['drop_level'] == '一般回檔')
    trig_cnt = sum(1 for c in candidates if c['status_code'] in ('limit_up', 'triggered_vol', 'triggered'))

    return {
        'ok': True,
        'version': 'v7.24',
        'data_date': data_date,
        'asof': asof,
        'market': market,
        'active_themes': active_themes,
        'dynamic_added_themes': dynamic_added,
        'mantra': '盤前掛觸價＝前2日高；漲停不追，等持有＋收跌低接；破前2日低或−7%出；月線先減半',
        'candidates': candidates,
        'stats': {
            'scanned': scanned,
            'candidate_count': len(candidates),
            'ext_count': ext_cnt,
            'deep_count': deep_cnt,
            'norm_count': norm_cnt,
            'triggered_count': trig_cnt,
            'elapsed_sec': round(elapsed_sec, 1),
            'cached': False,
            'age_sec': 0,
        },
    }


def _reb_scan_job(refresh, asof):
    import gc
    st = _REB_JOB
    t0 = time.time()
    try:
        st['stage'] = '整理前主流與 PCB 必掃名單＋官方當日收盤…'
        off_map = _official_daily_ohlcv(force=refresh)
        code_to_yf, meta_map, disc_info = _reb_discover_universe(force=refresh)

        # 若 _RS_FRAMES_CACHE 仍在 15 分鐘內且非強制重抓，直接重用已下載好的日線，只補抓缺漏標的
        twii_df = None
        stock_frames = {}
        if (not refresh) and _RS_FRAMES_CACHE.get('twii_df') is not None and (time.time() - _RS_FRAMES_CACHE.get('t', 0.0) < 900):
            twii_df = _RS_FRAMES_CACHE['twii_df']
            stock_frames = dict(_RS_FRAMES_CACHE.get('stock_frames') or {})
            for k, v in (_RS_FRAMES_CACHE.get('meta_map') or {}).items():
                meta_map.setdefault(k, v)

        missing_codes = [c for c in code_to_yf if c not in stock_frames]
        tickers = [code_to_yf[c] for c in missing_codes]
        yf_to_code = {code_to_yf[c]: c for c in missing_codes}

        st['total'] = len(tickers)
        st['done'] = 0

        if twii_df is None or len(twii_df) < 25:
            st['stage'] = '抓取加權指數 (^TWII) 日線…'
            raw = _rs_dl(['^TWII'])
            twii_df = _rs_extract(raw, '^TWII')
            del raw
            gc.collect()

        for k in range(0, len(tickers), _RS_CHUNK):
            chunk = tickers[k:k + _RS_CHUNK]
            st['stage'] = '抓取前主流與 PCB 必掃股日線…'
            df = _rs_dl(chunk)
            for sym in chunk:
                c = yf_to_code.get(sym)
                if not c:
                    continue
                try:
                    sub = _rs_extract(df, sym) if len(chunk) > 1 else _rs_clean_df(df)
                except Exception:
                    sub = None
                if sub is not None and len(sub) >= 21:
                    sub = _patch_df_with_official(sub, c, off_map)
                    stock_frames[c] = sub[['Close', 'RawClose', 'Volume']].copy()
            del df
            gc.collect()
            st['done'] = min(len(tickers), k + len(chunk))

        # 針對 .TW 抓不到但可能是上櫃 (.TWO) 的必掃／主題股補試一次
        still_missing = [c for c in missing_codes if c not in stock_frames and code_to_yf.get(c, '').endswith('.TW')]
        if still_missing:
            two_syms = [f'{c}.TWO' for c in still_missing]
            raw2 = _rs_dl(two_syms)
            for c, sym in zip(still_missing, two_syms):
                try:
                    sub = _rs_extract(raw2, sym) if len(two_syms) > 1 else _rs_clean_df(raw2)
                except Exception:
                    sub = None
                if sub is not None and len(sub) >= 21:
                    stock_frames[c] = sub[['Close', 'RawClose', 'Volume']].copy()
            del raw2
            gc.collect()

        if twii_df is not None and stock_frames:
            _RS_FRAMES_CACHE.update({
                't': time.time(),
                'twii_df': twii_df,
                'stock_frames': dict(stock_frames),
                'meta_map': dict(meta_map),
                'disc_info': disc_info,
            })

        st['stage'] = '計算跌深等級、寶塔訊號與觸發價…'
        res = _reb_compute_from_frames(twii_df, stock_frames, meta_map, elapsed_sec=time.time() - t0, disc_info=disc_info, asof=asof)
        if not res.get('ok'):
            with _REB_LOCK:
                st['state'] = 'error'
                st['error'] = res.get('error') or '計算失敗'
                st['running'] = False
            return

        with _REB_LOCK:
            _REB_CACHE[asof] = {'t': time.time(), 'data': res}
            st['state'] = 'ready'
            st['running'] = False
            st['error'] = ''
    except Exception as e:
        with _REB_LOCK:
            st['state'] = 'error'
            st['error'] = f'跌深反彈掃描失敗：{e}'
            st['running'] = False


@app.route('/api/rebound-radar', methods=['GET'])
def api_rebound_radar():
    """v7.24 唯讀 GET /api/rebound-radar：空頭跌深反彈・前主流回歸通道（背景執行緒＋30分鐘快取）"""
    refresh = request.args.get('refresh', '0') == '1'
    asof = (request.args.get('asof') or '').strip()
    sync_mode = request.args.get('sync', '0') == '1'
    now = time.time()

    if (not refresh) and (not asof):
        c0 = _REB_CACHE.get('')
        snap, snap_ts, _ = _snap_try_load('rebound-radar', mem_ts=c0['t'] if c0 else 0.0)
        if snap:
            with _REB_LOCK:
                _REB_CACHE[''] = {'t': snap_ts, 'data': snap}
                _REB_JOB['state'] = 'ready'
            out = dict(snap)
            out['state'] = 'ready'
            return jsonify(_clean_json(out))
    with _REB_LOCK:
        cached = _REB_CACHE.get(asof)
        if (not refresh) and cached and cached.get('data') and (now - cached['t'] < _REB_TTL):
            out = dict(cached['data'])
            out['state'] = 'ready'
            st_d = dict(out.get('stats') or {})
            st_d['cached'] = True
            st_d['age_sec'] = int(now - cached['t'])
            out['stats'] = st_d
            return jsonify(_clean_json(out))

        st = _REB_JOB
        if st['running'] and (now - st['t0'] < 240):
            return jsonify({
                'ok': True, 'state': 'running',
                'stage': st['stage'] or '掃描前主流候選中…',
                'done': st['done'], 'total': st['total'],
                'elapsed': int(now - st['t0']),
            })

        if (not refresh) and st['state'] == 'error' and (not st.get('err_served')) and (now - st['t0'] < 60):
            st['err_served'] = True
            return jsonify({'ok': False, 'state': 'error', 'error': st['error'] or '掃描失敗'})

        st['state'] = 'running'
        st['stage'] = '整理前主流與 PCB 必掃名單…'
        st['done'] = 0
        st['total'] = 0
        st['t0'] = now
        st['running'] = True
        st['last_start'] = now
        st['error'] = ''
        st['err_served'] = False
        st['asof'] = asof

    if sync_mode:
        _reb_scan_job(refresh, asof)
        with _REB_LOCK:
            cached = _REB_CACHE.get(asof)
            if cached and cached.get('data'):
                out = dict(cached['data'])
                out['state'] = 'ready'
                return jsonify(_clean_json(out))
            return jsonify({'ok': False, 'state': 'error', 'error': _REB_JOB.get('error') or '掃描失敗'})

    _threading.Thread(target=_reb_scan_job, args=(refresh, asof), daemon=True).start()
    return jsonify({
        'ok': True, 'state': 'running',
        'stage': '整理前主流與 PCB 必掃名單…',
        'done': 0, 'total': 0, 'elapsed': 0,
    })



# ════════ v7.25：🔥 族群同步點火雷達（唯讀 GET /api/ignition-radar，支援 ?asof=YYYY-MM-DD）════════
_IGN_TTL = 1800
_IGN_LOCK = _threading.Lock()
_IGN_CACHE = {}       # key -> (ts, data)
_IGN_JOB = {'status': 'idle', 'stage': '', 'done': 0, 'total': 0, 't0': 0.0, 'error': ''}
_IGN_MV_CACHE = {}    # 'YYYY-MM-DD' -> {'rows': [...], 'date_twse': ..., 'date_tpex': ...}


def _ign_mv_twse_date(date_str):
    """抓指定日期（YYYY-MM-DD）上市全市場收盤行情（MI_INDEX 唯讀）"""
    ymd = date_str.replace('-', '')
    try:
        r = http_requests.get(
            'https://www.twse.com.tw/rwd/zh/afterTrading/MI_INDEX',
            params={'date': ymd, 'type': 'ALLBUT0999', 'response': 'json'},
            headers=_MV_UA, timeout=20,
        )
        j = r.json()
        if j.get('stat') != 'OK':
            return [], ''
        tbl = None
        for t in (j.get('tables') or []):
            flds = [str(x).strip() for x in (t.get('fields') or [])]
            if '證券代號' in flds and '收盤價' in flds and '成交股數' in flds:
                tbl = t
                break
        if not tbl:
            return [], ''
        ix = {str(k).strip(): i for i, k in enumerate(tbl['fields'])}
        out = []
        for row in (tbl.get('data') or []):
            code = str(row[ix['證券代號']]).strip()
            if not _mv_common(code):
                continue
            c = _mv_num(row[ix['收盤價']])
            v = _mv_num(row[ix['成交股數']]) or 0
            if c is None or c <= 0 or v <= 0:
                continue
            hi = _mv_num(row[ix.get('最高價', -1)]) if '最高價' in ix else c
            lo = _mv_num(row[ix.get('最低價', -1)]) if '最低價' in ix else c
            sign_raw = str(row[ix.get('漲跌(+/-)', -1)]) if '漲跌(+/-)' in ix else ''
            diff = _mv_num(row[ix.get('漲跌價差', -1)]) if '漲跌價差' in ix else 0.0
            if diff is None:
                diff = 0.0
            ch = -abs(diff) if ('-' in sign_raw) else (abs(diff) if ('+' in sign_raw) else 0.0)
            prev = c - ch
            if prev <= 0:
                continue
            pct = round(ch / prev * 100.0, 2)
            out.append({
                'id': code, 'name': str(row[ix['證券名稱']]).strip(), 'market': '上市',
                'close': c, 'high': hi or c, 'low': lo or c, 'prev': round(prev, 2),
                'change': ch, 'pct': pct, 'shares': v,
            })
        return out, date_str
    except Exception:
        return [], ''


def _ign_mv_tpex_date(date_str):
    """抓指定日期（YYYY-MM-DD）上櫃全市場收盤行情（TPEX 唯讀）"""
    ymd_slash = date_str.replace('-', '/')
    try:
        r = http_requests.get(
            'https://www.tpex.org.tw/www/zh-tw/afterTrading/otc',
            params={'date': ymd_slash, 'type': 'EW', 'response': 'json'},
            headers=_MV_UA, timeout=20,
        )
        j = r.json()
        tbls = j.get('tables') or []
        if not tbls or not tbls[0].get('data'):
            return [], ''
        t = tbls[0]
        ix = {str(k).strip(): i for i, k in enumerate(t['fields'])}
        out = []
        for row in t['data']:
            code = str(row[ix['代號']]).strip()
            if not _mv_common(code):
                continue
            c = _mv_num(row[ix['收盤']])
            ch = _mv_num(row[ix['漲跌']])
            v = _mv_num(row[ix['成交股數']]) or 0
            if c is None or ch is None or c <= 0 or v <= 0:
                continue
            prev = c - ch
            if prev <= 0:
                continue
            hi = _mv_num(row[ix['最高']]) if '最高' in ix else c
            lo = _mv_num(row[ix['最低']]) if '最低' in ix else c
            pct = round(ch / prev * 100.0, 2)
            out.append({
                'id': code, 'name': str(row[ix['名稱']]).strip(), 'market': '上櫃',
                'close': c, 'high': hi or c, 'low': lo or c, 'prev': round(prev, 2),
                'change': ch, 'pct': pct, 'shares': v,
            })
        return out, date_str
    except Exception:
        return [], ''


def _ign_mv_on_date(asof_str=None, force=False):
    """取得全市場收盤快照：無 asof 沿用 _mv_universe()；有 asof 抓該日官方上市＋上櫃行情"""
    if not asof_str:
        u = _mv_universe(force=force) or {}
        d = max(u.get('date_twse') or '', u.get('date_tpex') or '')
        return u.get('rows') or [], d, 'live'
    if (not force) and asof_str in _IGN_MV_CACHE:
        c = _IGN_MV_CACHE[asof_str]
        return c['rows'], c['date'], c['mode']
    with _MvTPE(max_workers=2) as ex:
        f1 = ex.submit(_ign_mv_twse_date, asof_str)
        f2 = ex.submit(_ign_mv_tpex_date, asof_str)
        tw, d1 = f1.result()
        tp, d2 = f2.result()
    rows = tw + tp
    if rows:
        _IGN_MV_CACHE[asof_str] = {'rows': rows, 'date': asof_str, 'mode': 'official_asof'}
        return rows, asof_str, 'official_asof'
    return [], asof_str, 'empty'


def _ign_eval_stock_on_pos(df, pos):
    """在 DataFrame 第 pos 列（0-based）檢查是否符合固定點火門檻：
    1. 當日漲幅 ≥ +3%
    2. 當日量 ≥ 前5日（不含當日）均量 2 倍
    3. 收盤站上 10MA
    4. 當日成交值 ≥ 3,000 萬
    回傳 dict 或 None（門檻固定，絕不事後調參）"""
    if df is None or pos < 10 or pos >= len(df):
        return None
    try:
        closes = df['Close'].values
        raw_closes = df['RawClose'].values if 'RawClose' in df.columns else closes
        vols = df['Volume'].values
        highs = df['High'].values if 'High' in df.columns else raw_closes
        lows = df['Low'].values if 'Low' in df.columns else raw_closes

        c0 = float(closes[pos])
        c1 = float(closes[pos - 1])
        rc0 = float(raw_closes[pos])
        v0 = float(vols[pos])
        if c0 <= 0 or c1 <= 0 or rc0 <= 0 or v0 <= 0:
            return None

        chg_pct = (c0 - c1) / c1 * 100.0
        if chg_pct < 3.0:
            return None

        turnover = rc0 * v0
        if turnover < 30_000_000:
            return None

        v5_prev = vols[pos - 5:pos]
        if len(v5_prev) < 5:
            return None
        avg5 = float(v5_prev.mean())
        if avg5 <= 0:
            return None
        vr5 = v0 / avg5
        # v7.26：量比 ≥ 2x 改為標籤，不再刪除個股
        is_vol_burst = bool(vr5 >= 2.0)

        ma10 = float(closes[pos - 9:pos + 1].mean())
        if not (c0 > ma10):
            return None

        ma20 = float(closes[pos - 19:pos + 1].mean()) if pos >= 19 else ma10
        dist_ma20 = (c0 - ma20) / ma20 * 100.0 if ma20 > 0 else 0.0

        win20 = closes[max(0, pos - 19):pos + 1]
        hi20 = float(win20.max())
        is_nh20 = bool(c0 >= hi20 - 1e-9)
        dist_hi20 = (c0 - hi20) / hi20 * 100.0 if hi20 > 0 else 0.0

        h0 = float(highs[pos]) if float(highs[pos]) > 0 else rc0
        l0 = float(lows[pos]) if float(lows[pos]) > 0 else rc0
        trig = round(h0, 2)
        stop = round(max(l0, trig * 0.93), 2)
        return {
            'close': round(rc0, 2),
            'chg_pct': round(chg_pct, 2),
            'vol_ratio_5d': round(vr5, 2),
            'is_vol_burst': is_vol_burst,
            'vol_tag': '🔥 爆量≥2x' if is_vol_burst else f'量比 {vr5:.2f}x',
            'turnover_yi': round(turnover / 1e8, 2),
            'dist_ma20_pct': round(dist_ma20, 2),
            'is_new_high_20': is_nh20,
            'dist_high20_pct': round(dist_hi20, 2),
            'trigger_price': trig,
            'stop_loss': stop,
            'pos_size': '3～5%',
        }
    except Exception:
        return None


def _ign_dl_frames(codes, code_to_yf, stock_frames, st=None, stage_label='抓取候選股日線…'):
    import gc as _ign_gc
    missing = [c for c in codes if c not in stock_frames and c in code_to_yf]
    if not missing:
        return
    off_map = _official_daily_ohlcv(force=False)
    tickers = [code_to_yf[c] for c in missing]
    yf_to_code = {code_to_yf[c]: c for c in missing}
    if st is not None:
        st['total'] = len(tickers)
        st['done'] = 0
    for k in range(0, len(tickers), _RS_CHUNK):
        chunk = tickers[k:k + _RS_CHUNK]
        if st is not None:
            st['stage'] = stage_label
        df = _rs_dl(chunk)
        for sym in chunk:
            c = yf_to_code.get(sym)
            if not c:
                continue
            try:
                sub = _rs_extract(df, sym) if len(chunk) > 1 else _rs_clean_df(df)
            except Exception:
                sub = None
            if sub is not None and len(sub) >= 12:
                sub = _patch_df_with_official(sub, c, off_map)
                cols = [x for x in ['High', 'Low', 'Close', 'RawClose', 'Volume'] if x in sub.columns]
                stock_frames[c] = sub[cols].copy()
        del df
        _ign_gc.collect()
        if st is not None:
            st['done'] = min(len(tickers), k + len(chunk))


def _compute_ignition_radar(asof_str=None, force=False, st=None, preloaded_frames=None):
    """v7.25 族群同步點火雷達核心計算（固定門檻，全市場動態掃描，支援 ?asof=YYYY-MM-DD 重播）"""
    t0 = time.time()
    if st is not None:
        st['stage'] = '讀取全市場行情與官方產業別…'
    ind_map = {}
    try:
        m, _ = _ind_map(wait=12)
        ind_map = m or {}
    except Exception:
        ind_map = _IND.get('data') or {}

    rows, data_date, mv_mode = _ign_mv_on_date(asof_str=asof_str, force=force)
    if not rows:
        return {'ok': False, 'error': '無法取得 %s 的全市場行情（可能為非交易日或尚未收盤）' % (asof_str or '今日')}

    # 建立全市場代號→名稱／族群／yf代號 與 各族群可交易檔數
    code_to_yf = {}
    meta_map = {}
    theme_codes = {}
    cand_codes = []
    mv_by_code = {}
    for r in rows:
        c = str(r.get('id') or '').strip()
        if not _mv_common(c):
            continue
        cl = float(r.get('close') or 0)
        sh = float(r.get('shares') or 0)
        if cl <= 0 or sh <= 0:
            continue
        nm = str(r.get('name') or c).strip()
        mkt = str(r.get('market') or '上市')
        th = _rs_resolve_theme(c, ind_map.get(c, ''))
        code_to_yf[c] = f'{c}.TWO' if mkt == '上櫃' else f'{c}.TW'
        meta_map[c] = (nm, th, mkt)
        theme_codes.setdefault(th, []).append(c)
        mv_by_code[c] = r
        turnover = cl * sh
        pct = float(r.get('pct') or 0)
        if pct >= 3.0 and turnover >= 30_000_000:
            cand_codes.append(c)

    # 準備日線框架（支援外部傳入預載快取以加速多日重播）
    if preloaded_frames is not None:
        stock_frames = preloaded_frames
    else:
        stock_frames = {}
        if (not force) and _RS_FRAMES_CACHE.get('stock_frames') and (time.time() - _RS_FRAMES_CACHE['t'] < _RS_TTL):
            for k, v in _RS_FRAMES_CACHE['stock_frames'].items():
                if 'High' in v.columns and 'Low' in v.columns:
                    stock_frames[k] = v
        _ign_dl_frames(cand_codes, code_to_yf, stock_frames, st=st, stage_label='抓取當日強勢出量候選股日線…')

    asof_ts = pd.Timestamp(data_date) if data_date else None

    # 計算當日點火股
    ignited_by_theme = {}
    total_ignited = 0
    for c in cand_codes:
        df = stock_frames.get(c)
        if df is None or len(df) < 12:
            continue
        sub = df[df.index <= asof_ts] if asof_ts is not None else df
        if len(sub) < 12:
            continue
        # 確認最後一根日期與目標資料日一致（允許 Yahoo 未更新時最多差 0 天）
        if asof_ts is not None and sub.index[-1].strftime('%Y-%m-%d') != data_date:
            continue
        ev = _ign_eval_stock_on_pos(sub, len(sub) - 1)
        if ev is None:
            continue
        nm, th, mkt = meta_map[c]
        ev.update({'id': c, 'name': nm, 'theme': th, 'market': mkt})
        ignited_by_theme.setdefault(th, []).append(ev)
        total_ignited += 1

    # v7.26：個股點火成立即全數列出！族群同步（≥3檔或≥30%且≥2檔）改為加分標籤，取消每族前 3 限制
    qual_themes = []
    for th, lst in ignited_by_theme.items():
        n_ign = len(lst)
        n_trd = len(theme_codes.get(th, []))
        ratio = (n_ign / n_trd) if n_trd > 0 else 0.0
        if n_ign >= 3:
            rule = '🔥 族群同步點火（≥3檔）'
        elif n_ign >= 2 and ratio >= 0.30:
            rule = '🔥 族群同步點火（達30%且≥2檔）'
        else:
            rule = '單兵／少數點火（個股達標即列）'
        qual_themes.append((th, lst, n_trd, ratio, rule))

    # 補齊點火族群內其餘股票的日線，以準確計算「前 5 日是否點火 / 連續點火 N 日」
    if qual_themes and preloaded_frames is None:
        extra_codes = []
        for th, _, _, _, _ in qual_themes:
            tc = theme_codes.get(th, [])
            if len(tc) > 45:
                tc = sorted(tc, key=lambda x: float(mv_by_code[x].get('close', 0)) * float(mv_by_code[x].get('shares', 0)), reverse=True)[:45]
            for c in tc:
                if c not in stock_frames:
                    extra_codes.append(c)
        if extra_codes:
            _ign_dl_frames(extra_codes, code_to_yf, stock_frames, st=st, stage_label='檢查點火族群前5日紀錄…')

    # 計算每個點火族群的前 5 個交易日狀態（首日點火 vs 連續點火 N 日）
    ignited_themes_out = []
    for th, lst, n_trd, ratio, rule in qual_themes:
        # 蒐集該族群前 5 日（k=1..5）的點火檔數
        tc = theme_codes.get(th, [])
        prev_counts = {k: 0 for k in range(1, 6)}
        for c in tc:
            df = stock_frames.get(c)
            if df is None or len(df) < 17:
                continue
            sub = df[df.index <= asof_ts] if asof_ts is not None else df
            if len(sub) < 17:
                continue
            if asof_ts is not None and sub.index[-1].strftime('%Y-%m-%d') != data_date:
                continue
            last_p = len(sub) - 1
            for k in range(1, 6):
                if _ign_eval_stock_on_pos(sub, last_p - k) is not None:
                    prev_counts[k] += 1

        def _th_hit(cnt):
            return (cnt >= 3) or (cnt >= 2 and n_trd > 0 and (cnt / n_trd) >= 0.30)

        prev_hits = [k for k in range(1, 6) if _th_hit(prev_counts[k])]
        first_day = (len(prev_hits) == 0)
        streak = 1
        for k in range(1, 6):
            if _th_hit(prev_counts[k]):
                streak += 1
            else:
                break
        if first_day:
            status_tag = '🔥 首日點火'
        elif streak >= 2:
            status_tag = f'連續點火 {streak} 日'
        else:
            status_tag = '近5日再點火'

        lst_sorted = sorted(lst, key=lambda x: (x['chg_pct'], x['vol_ratio_5d']), reverse=True)
        avg_chg = round(sum(x['chg_pct'] for x in lst_sorted) / len(lst_sorted), 2)
        ignited_themes_out.append({
            'theme': th,
            'ignited_count': len(lst_sorted),
            'tradable_count': n_trd,
            'ignited_ratio_pct': round(ratio * 100.0, 1),
            'avg_chg_pct': avg_chg,
            'trigger_rule': rule,
            'first_day': first_day,
            'streak_days': streak,
            'status_tag': status_tag,
            'top3': lst_sorted,
            'stocks': lst_sorted,
            'all_ids': [x['id'] for x in lst_sorted],
        })

    ignited_themes_out.sort(key=lambda x: (x['ignited_count'], x['avg_chg_pct']), reverse=True)
    return {
        'ok': True,
        'version': 'v7.34',
        'data_date': data_date,
        'mv_mode': mv_mode,
        'full_market_count': len(code_to_yf),
        'candidate_count': len(cand_codes),
        'total_ignited_stocks': total_ignited,
        'ignited_themes': ignited_themes_out,
        'elapsed_sec': round(time.time() - t0, 1),
        'note': '全市場動態掃描（16大細分主題＋官方產業別，不寫死名單）；點火門檻固定（漲≥3%、5日量比≥2x、收>10MA、成交值≥3,000萬）。',
    }


def _ign_bg_worker(force=False):
    global _IGN_JOB
    try:
        res = _compute_ignition_radar(asof_str=None, force=force, st=_IGN_JOB)
        with _IGN_LOCK:
            if res.get('ok'):
                _IGN_CACHE['live'] = (time.time(), res)
            _IGN_JOB['status'] = 'done' if res.get('ok') else 'error'
            _IGN_JOB['error'] = res.get('error', '')
    except Exception as ex:
        with _IGN_LOCK:
            _IGN_JOB['status'] = 'error'
            _IGN_JOB['error'] = str(ex)


@app.route('/api/ignition-radar', methods=['GET'])
def api_ignition_radar():
    """v7.25 唯讀 GET /api/ignition-radar：🔥 族群同步點火雷達（背景執行緒＋30分鐘快取，支援 ?asof=YYYY-MM-DD）"""
    asof = (request.args.get('asof') or '').strip()
    refresh = request.args.get('refresh', '').strip() in ('1', 'true', 'yes')
    if asof:
        if not _re.fullmatch(r'\d{4}-\d{2}-\d{2}', asof):
            return jsonify({'ok': False, 'error': 'asof 格式須為 YYYY-MM-DD'}), 400
        ck = 'asof:' + asof
        with _IGN_LOCK:
            c = _IGN_CACHE.get(ck)
        if c and (not refresh) and (time.time() - c[0] < _IGN_TTL):
            return jsonify(_clean_json(c[1]))
        res = _compute_ignition_radar(asof_str=asof, force=refresh)
        if res.get('ok'):
            with _IGN_LOCK:
                _IGN_CACHE[ck] = (time.time(), res)
        return jsonify(_clean_json(res))

    if not refresh:
        c0 = _IGN_CACHE.get('live')
        snap, snap_ts, _ = _snap_try_load('ignition-radar', mem_ts=c0[0] if c0 else 0.0)
        if snap:
            with _IGN_LOCK:
                _IGN_CACHE['live'] = (snap_ts, snap)
            return jsonify(_clean_json(snap))
    with _IGN_LOCK:
        c = _IGN_CACHE.get('live')
        if c and (not refresh) and (time.time() - c[0] < _IGN_TTL):
            return jsonify(_clean_json(c[1]))
        if _IGN_JOB['status'] == 'running' and (time.time() - _IGN_JOB['t0'] < 180):
            return jsonify({
                'ok': True, 'status': 'running',
                'stage': _IGN_JOB['stage'], 'done': _IGN_JOB['done'], 'total': _IGN_JOB['total'],
                'elapsed': int(time.time() - _IGN_JOB['t0']),
            })
        _IGN_JOB.update({'status': 'running', 'stage': '啟動族群同步點火背景掃描…', 'done': 0, 'total': 0, 't0': time.time(), 'error': ''})
    _threading.Thread(target=_ign_bg_worker, args=(refresh,), daemon=True).start()
    return jsonify({'ok': True, 'status': 'running', 'stage': '啟動族群同步點火背景掃描…', 'done': 0, 'total': 0, 'elapsed': 0})


@app.route('/')
def home():
    return HTML_PAGE



# ════════ v7.23：🧭 姍姊分時雷達（唯讀 GET /api/shan-intraday）════════
# 把姍的分時看盤法量化：大週期定位（30分240T、60分60T/120T/240T 斜率、60分22T 布林中軌、日線5T 乖離）、
# 5分K 實戰雷達（5分60T/120T/240T、120撞240、黃金切割 0.382/0.5/0.618 與 5分240T 重疊、爆量承接針）、
# 四週期 22T 布林＋9KD（鈍化／背離）、「站穩＝收K後不再跌破」、區間盤／趨勢盤、夜盤參考標註、一句話結論與點位階梯。
# 資料：期貨近全（小台 MTX／微台 TMF／0050期 NYF）＝期交所每日逐筆檔（背景執行緒逐檔串流處理成 5 分K，處理完立刻釋放）
#       ＋ mis.taifex.com.tw 當日 1 分K 即時疊加；現貨（加權、0050、自訂台股／ETF）＝Yahoo Finance 分時（快取 3 分鐘）。
# 純資訊面板：不改任何既有交易邏輯、訊號與其他分頁。
import io as _sh_io
import os as _sh_os
import csv as _sh_csv
import gzip as _sh_gzip
import zipfile as _sh_zip
import tempfile as _sh_tmp
import datetime as _sh_dt
import threading as _sh_threading

_SH_TZ = _sh_dt.timezone(_sh_dt.timedelta(hours=8))
_SH_UA = {'User-Agent': 'Mozilla/5.0'}
_SH_FUT = {'MTX': '小台近全', 'TMF': '微台近全', 'NYF': '0050期近全'}
_SH_SPOT = {'TWII': ('^TWII', '加權指數（日盤）'), '0050': ('0050.TW', '元大台灣50（日盤）')}
_SH_MIS_PREFIX = {'MTX': 'MXF', 'TMF': 'TMF', 'NYF': 'NYF'}
_SH_KEEP_5M = 4200          # 5 分K 保留根數（60分240T 約需 240×12 根 5 分K；多留供帶寬比較與黃金切割）
_SH_HIST_DAYS = 62         # 期交所逐筆檔回看日曆天數
_SH_SPOT_TTL = 180
_SH_FUT_TTL = 45

def _sh_now():
    return _sh_dt.datetime.now(_SH_TZ).replace(tzinfo=None)

def _sh_num(x, p=2):
    try:
        if x is None:
            return None
        f = float(x)
        if _math.isnan(f) or _math.isinf(f):
            return None
        return round(f, p)
    except Exception:
        return None

# ───── 指標 ─────
def _sh_sma_last(c, n, back=0):
    end = len(c) - back
    if n <= 0 or end < n:
        return None
    return sum(c[end - n:end]) / n

def _sh_slope(c, n, look=3):
    a = _sh_sma_last(c, n, 0)
    b = _sh_sma_last(c, n, look)
    if a is None or b is None or b == 0:
        return None, None
    pct = (a - b) / abs(b) * 100
    return ('上揚' if pct > 0.02 else '下彎' if pct < -0.02 else '走平'), round(pct, 3)

def _sh_bb(c, n=22, k=2):
    if len(c) < n:
        return None
    w = c[-n:]
    m = sum(w) / n
    sd = (sum((x - m) ** 2 for x in w) / n) ** 0.5
    return m + k * sd, m, m - k * sd

def _sh_bb_series_bw(c, n=22):
    out = []
    for end in range(n, len(c) + 1):
        w = c[end - n:end]
        m = sum(w) / n
        sd = (sum((x - m) ** 2 for x in w) / n) ** 0.5
        out.append((4 * sd / m * 100) if m else 0.0)
    return out

def _sh_kd(bars, n=9):
    K = []
    D = []
    k = 50.0
    d = 50.0
    for i in range(len(bars)):
        w = bars[max(0, i - n + 1):i + 1]
        ll = min(b['l'] for b in w)
        hh = max(b['h'] for b in w)
        if i >= n - 1 and hh > ll:
            rsv = (bars[i]['c'] - ll) / (hh - ll) * 100
            k = k * 2 / 3 + rsv / 3
            d = d * 2 / 3 + k / 3
        K.append(k)
        D.append(d)
    return K, D

def _sh_kd_state(K, D):
    if len(K) < 3:
        return '資料不足'
    k = K[-1]
    st = []
    if k >= 80:
        st.append('高檔鈍化' if all(x >= 80 for x in K[-3:]) else '高檔')
    elif k <= 20:
        st.append('低檔鈍化' if all(x <= 20 for x in K[-3:]) else '低檔')
    else:
        st.append('中性')
    if K[-1] > D[-1] and K[-2] <= D[-2]:
        st.append('剛黃金交叉')
    elif K[-1] < D[-1] and K[-2] >= D[-2]:
        st.append('剛死亡交叉')
    st.append('K>D' if k > D[-1] else 'K<D')
    return '・'.join(st)

def _sh_divergence(bars, K, lb=30):
    if len(bars) < lb:
        lb = len(bars)
    if lb < 10:
        return '無'
    w = bars[-lb:]
    kw = K[-lb:]
    half = lb // 2
    lo = [b['l'] for b in w]
    hi = [b['h'] for b in w]
    i1l = min(range(half), key=lambda i: lo[i])
    i2l = half + min(range(lb - half), key=lambda i: lo[half + i])
    i1h = max(range(half), key=lambda i: hi[i])
    i2h = half + max(range(lb - half), key=lambda i: hi[half + i])
    out = []
    if lo[i2l] < lo[i1l] and kw[i2l] > kw[i1l] + 2:
        out.append('底背離')
    if hi[i2h] > hi[i1h] and kw[i2h] < kw[i1h] - 2:
        out.append('頂背離')
    return '・'.join(out) or '無'

def _sh_cross_120_240(c):
    if len(c) < 244:
        return {'state': '資料不足', 'text': '5分K 不足 240 根'}
    a = _sh_sma_last(c, 120)
    b = _sh_sma_last(c, 240)
    a3 = _sh_sma_last(c, 120, 3)
    b3 = _sh_sma_last(c, 240, 3)
    gap = a - b
    gap3 = a3 - b3
    rising = a > a3
    narrowing = abs(gap) < abs(gap3)
    # 最近一次交叉
    last_cross = None
    prev_sign = None
    closes_a = []
    n = len(c)
    start = max(240, n - 120)
    for end in range(start, n + 1):
        ma120 = sum(c[end - 120:end]) / 120
        ma240 = sum(c[end - 240:end]) / 240
        s = 1 if ma120 > ma240 else -1
        if prev_sign is not None and s != prev_sign:
            last_cross = (n - end, '黃金交叉（120 上穿 240）' if s > 0 else '死亡交叉（120 下穿 240）')
        prev_sign = s
    if gap > 0:
        state = '120在240上'
        if last_cross and last_cross[0] <= 6 and '黃金' in last_cross[1]:
            text = '120T 已向上撞過 240T（近 %d 根黃金交叉）' % last_cross[0]
        else:
            text = '120T 在 240T 之上' + ('，持續向上' if rising else '，動能轉弱')
    else:
        state = '120在240下'
        if rising and narrowing:
            text = '120T 翻揚、向上靠攏 240T（等撞上去再觀察）'
        elif rising:
            text = '120T 翻揚，但尚未向 240T 靠攏'
        else:
            text = '120T 仍在 240T 下方且未翻揚'
    return {'state': state, 'ma120': a, 'ma240': b, 'gap': gap, 'gap_pct': gap / b * 100 if b else None,
            'ma120_rising': rising, 'narrowing': narrowing, 'text': text,
            'last_cross': (last_cross[1] + '，%d 根前' % last_cross[0]) if last_cross else None}

def _sh_zigzag(bars, pct):
    if len(bars) < 3:
        return []
    piv = []
    trend = 0
    hi_i = 0
    lo_i = 0
    hi = bars[0]['h']
    lo = bars[0]['l']
    for i in range(1, len(bars)):
        h = bars[i]['h']
        l = bars[i]['l']
        if trend >= 0 and h > hi:
            hi = h
            hi_i = i
        if trend <= 0 and l < lo:
            lo = l
            lo_i = i
        if trend >= 0 and l < hi * (1 - pct / 100):
            piv.append((hi_i, 'H', hi))
            trend = -1
            lo = l
            lo_i = i
        elif trend <= 0 and h > lo * (1 + pct / 100):
            piv.append((lo_i, 'L', lo))
            trend = 1
            hi = h
            hi_i = i
    if trend >= 0:
        piv.append((hi_i, 'H', hi))
    else:
        piv.append((lo_i, 'L', lo))
    return piv

def _sh_fib(bars, price):
    """近波段黃金切割：優先用 60 分K 轉折（≥1.5%），不足則退回 5 分K；切割值一律由低點往上量（與姍圖一致）"""
    return None  # placeholder replaced below

def _sh_absorption(b5, supports, p):
    if len(b5) < 12:
        return []
    vols = [b['v'] for b in b5]
    if sum(vols[-60:]) <= 0:
        return [{'note': '此標的分時無成交量資料，無法判斷爆量承接'}]
    out = []
    for i in range(max(10, len(b5) - 12), len(b5)):
        b = b5[i]
        rng = b['h'] - b['l']
        if rng <= 0:
            continue
        v5 = sum(vols[i - 5:i]) / 5
        v10 = sum(vols[i - 10:i]) / 10
        x5 = b['v'] / v5 if v5 > 0 else 0
        x10 = b['v'] / v10 if v10 > 0 else 0
        lower = min(b['o'], b['c']) - b['l']
        upper = b['h'] - max(b['o'], b['c'])
        body = abs(b['c'] - b['o'])
        burst = x5 >= 2.0 or x10 >= 2.0
        tag = ''
        if burst and lower >= 0.5 * rng and lower >= body:
            tag = '爆量長下影（承接候選）'
        elif burst and upper >= 0.5 * rng and upper >= body:
            tag = '爆量長上影（賣壓候選）'
        elif burst:
            tag = '爆量'
        if not tag:
            continue
        near = [nm for nm, lv in supports if lv and abs(b['l'] - lv) / lv <= 0.004]
        out.append({'t': b['t'].strftime('%m-%d %H:%M'), 'o': _sh_num(b['o'], p), 'h': _sh_num(b['h'], p),
                    'l': _sh_num(b['l'], p), 'c': _sh_num(b['c'], p), 'vol': _sh_num(b['v'], 0),
                    'x5T': _sh_num(x5, 2), 'x10T': _sh_num(x10, 2), 'lower_wick_pct': _sh_num(lower / rng * 100, 0),
                    'upper_wick_pct': _sh_num(upper / rng * 100, 0), 'tag': tag,
                    'near_support': near})
    return out

# ───── K 棒聚合 ─────
def _sh_bucket(b, minutes):
    anchor = b['anchor']
    el = (b['t'] - anchor).total_seconds() / 60.0
    k = int(el // minutes)
    return b['sid'], anchor + _sh_dt.timedelta(minutes=k * minutes)

def _sh_resample(b5, minutes):
    if minutes == 5:
        return [dict(b) for b in b5]
    out = []
    cur_key = None
    for b in b5:
        key = _sh_bucket(b, minutes)
        if key != cur_key:
            out.append({'t': key[1], 'o': b['o'], 'h': b['h'], 'l': b['l'], 'c': b['c'], 'v': b['v'],
                        'sid': b['sid'], 'anchor': b['anchor'], 'night': b['night'], 'td': b.get('td')})
            cur_key = key
        else:
            x = out[-1]
            x['h'] = max(x['h'], b['h'])
            x['l'] = min(x['l'], b['l'])
            x['c'] = b['c']
            x['v'] += b['v']
    return out

def _sh_daily_from_5m(b5):
    days = {}
    order = []
    for b in b5:
        td = b.get('td')
        if td is None:
            continue
        if td not in days:
            days[td] = {'t': td, 'o': b['o'], 'h': b['h'], 'l': b['l'], 'c': b['c'], 'v': b['v']}
            order.append(td)
        else:
            x = days[td]
            x['h'] = max(x['h'], b['h'])
            x['l'] = min(x['l'], b['l'])
            x['c'] = b['c']
            x['v'] += b['v']
    return [days[k] for k in order]

# ───── 期貨：期交所逐筆檔 → 近全 5 分K ─────
def _sh_sess_info(d, t, prod):
    ti = int(t)
    day = _sh_dt.datetime.strptime(d, '%Y%m%d')
    if 84500 <= ti <= 134600:
        return d + 'D', day + _sh_dt.timedelta(hours=8, minutes=45), False
    nh = 17 if prod == 'NYF' else 15
    if ti >= 143000:
        return d + 'N', day + _sh_dt.timedelta(hours=nh), True
    if ti <= 50059:
        prev = day - _sh_dt.timedelta(days=1)
        return prev.strftime('%Y%m%d') + 'N', prev + _sh_dt.timedelta(hours=nh), True
    return None

def _sh_night_end(st):
    """夜盤結束＝夜盤開始日的隔天 05:00（指數類 15:00 起、0050期 17:00 起皆同）"""
    return (st + _sh_dt.timedelta(days=1)).replace(hour=5, minute=0, second=0, microsecond=0)

def _sh_parse_zip_bytes(content, acc):
    z = _sh_zip.ZipFile(_sh_io.BytesIO(content))
    names = [n for n in z.namelist() if n.lower().endswith('.csv')] or z.namelist()
    with z.open(names[0]) as f:
        first = True
        for raw in f:
            if first:
                first = False
                continue
            parts = raw.split(b',')
            if len(parts) < 6:
                continue
            p = parts[1].strip().decode('ascii', 'ignore')
            if p not in _SH_FUT:
                continue
            m = parts[2].strip()
            if len(m) != 6 or not m.isdigit():
                continue
            m = m.decode()
            try:
                px = float(parts[4])
                q = float(parts[5])
                t = parts[3].strip().decode().zfill(6)
                d = parts[0].strip().decode()
            except Exception:
                continue
            si = _sh_sess_info(d, t, p)
            if si is None:
                continue
            sid, st, night = si
            try:
                ts = _sh_dt.datetime.strptime(d + t, '%Y%m%d%H%M%S')
            except Exception:
                continue
            el = (ts - st).total_seconds() / 60.0
            if el < 0:
                el = 0
            bs = st + _sh_dt.timedelta(minutes=5 * int(el // 5))
            # 收盤集合競價（日盤 13:45、夜盤 05:00）併入最後一根 5 分K
            if night and bs >= _sh_night_end(st):
                bs = _sh_night_end(st) - _sh_dt.timedelta(minutes=5)
            if (not night) and bs >= st + _sh_dt.timedelta(hours=5):
                bs = st + _sh_dt.timedelta(hours=5) - _sh_dt.timedelta(minutes=5)
            A = acc[p]
            key = (sid, m)
            A['vol'][key] = A['vol'].get(key, 0.0) + q
            bars = A['bars'].setdefault(key, {})
            x = bars.get(bs)
            if x is None:
                bars[bs] = [px, px, px, px, q, ts, ts]
            else:
                if ts < x[5]:
                    x[0] = px
                    x[5] = ts
                if ts >= x[6]:
                    x[3] = px
                    x[6] = ts
                if px > x[1]:
                    x[1] = px
                if px < x[2]:
                    x[2] = px
                x[4] += q
            A['anchor'][sid] = st
            A['night'][sid] = night

def _sh_third_wed(y, m):
    d = _sh_dt.date(y, m, 1)
    first_wed = 1 + (2 - d.weekday()) % 7
    return _sh_dt.date(y, m, first_wed + 14)

def _sh_next_month(cm):
    y = int(cm[:4])
    m = int(cm[4:])
    m += 1
    if m > 12:
        y += 1
        m = 1
    return '%04d%02d' % (y, m)

def _sh_contract_after(cm, sid):
    """若 session sid 已在合約 cm 最後交易日之後，換到下個月"""
    d = _sh_dt.datetime.strptime(sid[:8], '%Y%m%d').date()
    while True:
        exp = _sh_third_wed(int(cm[:4]), int(cm[4:]))
        if sid.endswith('N'):
            if d >= exp:
                cm = _sh_next_month(cm)
                continue
        else:
            if d > exp:
                cm = _sh_next_month(cm)
                continue
        return cm

def _sh_continuous(p, A):
    sids = sorted(set(k[0] for k in A['vol']))
    cur = None
    out = []
    rolls = []
    for sid in sids:
        cand = {m: v for (s, m), v in A['vol'].items() if s == sid}
        if not cand:
            continue
        best = max(cand, key=lambda m: cand[m])
        if cur is None or best > cur:
            cur = best
        use = cur if (sid, cur) in A['bars'] else best
        bars = A['bars'].get((sid, use), {})
        for bs in sorted(bars):
            x = bars[bs]
            out.append({'t': bs, 'o': x[0], 'h': x[1], 'l': x[2], 'c': x[3], 'v': x[4] / 2.0,
                        'sid': sid, 'anchor': A['anchor'][sid], 'night': A['night'][sid], 'month': use})
    # 回補轉倉價差（讓轉倉前後連續，與看盤軟體近月連續相同做法：前一段加上「新約開盤－舊約收盤」）
    segs = []
    for b in out:
        if not segs or segs[-1][0] != b['month']:
            segs.append([b['month'], len(segs)])
    # 逐段由後往前累加
    idx_change = [i for i in range(1, len(out)) if out[i]['month'] != out[i - 1]['month']]
    adj = [0.0] * len(out)
    cum = 0.0
    nxt = len(out)
    for i in reversed(idx_change):
        gap = out[i]['o'] - out[i - 1]['c']
        cum += gap
        for j in range(i):
            pass
        rolls.append({'at': out[i]['t'].strftime('%Y-%m-%d %H:%M'), 'from': out[i - 1]['month'], 'to': out[i]['month'], 'gap': round(gap, 2)})
    # 重新計算：對每個 bar，加上其後所有轉倉 gap
    if idx_change:
        for i in idx_change:
            gap = out[i]['o'] - out[i - 1]['c']
            for j in range(i):
                adj[j] += gap
    for j, b in enumerate(out):
        if adj[j]:
            b['o'] += adj[j]
            b['h'] += adj[j]
            b['l'] += adj[j]
            b['c'] += adj[j]
    return out, rolls

def _sh_assign_trading_days(bars):
    """期貨交易日：夜盤屬於下一個日盤交易日"""
    day_dates = sorted(set(b['sid'][:8] for b in bars if b['sid'].endswith('D')))
    for b in bars:
        d = b['sid'][:8]
        if b['sid'].endswith('D'):
            b['td'] = d
        else:
            nxt = [x for x in day_dates if x > d]
            if nxt:
                b['td'] = nxt[0]
            else:
                dd = _sh_dt.datetime.strptime(d, '%Y%m%d').date() + _sh_dt.timedelta(days=1)
                while dd.weekday() >= 5:
                    dd += _sh_dt.timedelta(days=1)
                b['td'] = dd.strftime('%Y%m%d')

_SH_HIST_LOCK = _sh_threading.Lock()
_SH_HIST = {'state': 'idle', 'stage': '', 'done': 0, 'total': 0, 'error': '', 't0': 0.0, 'built_at': 0.0,
            'last_file': '', 'data': {}, 'rolls': {}, 'files': []}
_SH_DIR = _sh_os.path.join(_sh_tmp.gettempdir(), 'shan_intraday_v723')

def _sh_daily_file_dates():
    today = _sh_now().date()
    ds = []
    for i in range(_SH_HIST_DAYS, -1, -1):
        d = today - _sh_dt.timedelta(days=i)
        if d.weekday() < 5:
            ds.append(d)
    return ds

_SH_ZIP_LOCK = _sh_threading.Lock()
_SH_ZIP_LAST = {'t': 0.0}
_SH_ZIP_GAP = 0.4          # v7.29：兩次向期交所下載逐筆檔之間至少間隔秒數
_SH_ZIP_429_WAITS = [3, 6, 12, 24, 30]   # v7.29：遇到 429／5xx 的等待秒數（最多重試 5 次）


def _sh_zip_pace():
    """v7.29：限制向期交所下載逐筆檔的頻率，降低被回 429 的機會"""
    with _SH_ZIP_LOCK:
        wait = _SH_ZIP_GAP - (time.time() - _SH_ZIP_LAST['t'])
        if wait > 0:
            time.sleep(wait)
        _SH_ZIP_LAST['t'] = time.time()


def _sh_retry_wait(r, waits, k):
    w = waits[min(k, len(waits) - 1)]
    try:
        ra = int(float((r.headers.get('Retry-After') or '').strip()))
        if ra > 0:
            w = max(w, min(ra, 60))
    except Exception:
        pass
    return w


def _sh_fetch_zip(d):
    """下載期交所每日逐筆檔。v7.29：遇到 429／5xx 會等待後重試，不會讓整個任務失敗；404 代表當天沒有檔案。"""
    url = 'https://www.taifex.com.tw/file/taifex/Dailydownload/Dailydownload/Daily_%s.zip' % d.strftime('%Y_%m_%d')
    normal_fail = 0
    k429 = 0
    while True:
        _sh_zip_pace()
        try:
            r = http_requests.get(url, headers=_SH_UA, timeout=40)
            if r.status_code == 200 and r.content[:2] == b'PK':
                return r.content
            if r.status_code == 404:
                return None
            if r.status_code == 429 or r.status_code >= 500 or (r.status_code == 200 and b'Too Many' in r.content[:200]):
                if k429 < len(_SH_ZIP_429_WAITS):
                    time.sleep(_sh_retry_wait(r, _SH_ZIP_429_WAITS, k429))
                    k429 += 1
                    continue
                return None
        except Exception:
            pass
        normal_fail += 1
        if normal_fail >= 2:
            return None
        time.sleep(1)

def _sh_latest_available_file():
    """找最近一個已公布的逐筆檔日期（最多往回找 6 個平日）"""
    today = _sh_now().date()
    tried = 0
    d = today
    while tried < 7:
        if d.weekday() < 5:
            tried += 1
            url = 'https://www.taifex.com.tw/file/taifex/Dailydownload/Dailydownload/Daily_%s.zip' % d.strftime('%Y_%m_%d')
            try:
                r = http_requests.head(url, headers=_SH_UA, timeout=15)
                for _k in range(3):  # v7.29：HEAD 遇到 429／5xx 等待後重試
                    if r.status_code == 429 or r.status_code >= 500:
                        time.sleep(_sh_retry_wait(r, [3, 6, 12], _k))
                        r = http_requests.head(url, headers=_SH_UA, timeout=15)
                    else:
                        break
                if r.status_code == 200 and 'zip' in (r.headers.get('content-type', '') + 'zip'):
                    cl = int(r.headers.get('content-length') or 0)
                    if cl == 0 or cl > 10000:
                        return d.strftime('%Y_%m_%d')
            except Exception:
                return ''
        d -= _sh_dt.timedelta(days=1)
    return ''

def _sh_save_hist():
    try:
        _sh_os.makedirs(_SH_DIR, exist_ok=True)
        obj = {'built_at': _SH_HIST['built_at'], 'last_file': _SH_HIST['last_file'], 'rolls': _SH_HIST['rolls'],
               'data': {p: [[b['t'].isoformat(), b['o'], b['h'], b['l'], b['c'], b['v'], b['sid'], b['anchor'].isoformat(), b['night'], b['month'], b.get('td')]
                            for b in bars] for p, bars in _SH_HIST['data'].items()}}
        tmp = _sh_os.path.join(_SH_DIR, 'hist.json.gz.tmp')
        with _sh_gzip.open(tmp, 'wt', encoding='utf-8') as f:
            _json.dump(obj, f)
        _sh_os.replace(tmp, _sh_os.path.join(_SH_DIR, 'hist.json.gz'))
    except Exception:
        pass

def _sh_load_hist():
    try:
        fp = _sh_os.path.join(_SH_DIR, 'hist.json.gz')
        if not _sh_os.path.exists(fp):
            return False
        with _sh_gzip.open(fp, 'rt', encoding='utf-8') as f:
            obj = _json.load(f)
        data = {}
        for p, rows in (obj.get('data') or {}).items():
            data[p] = [{'t': _sh_dt.datetime.fromisoformat(r[0]), 'o': r[1], 'h': r[2], 'l': r[3], 'c': r[4], 'v': r[5],
                        'sid': r[6], 'anchor': _sh_dt.datetime.fromisoformat(r[7]), 'night': r[8], 'month': r[9], 'td': r[10]} for r in rows]
        if not data:
            return False
        with _SH_HIST_LOCK:
            _SH_HIST['data'] = data
            _SH_HIST['rolls'] = obj.get('rolls') or {}
            _SH_HIST['built_at'] = obj.get('built_at') or 0
            _SH_HIST['last_file'] = obj.get('last_file') or ''
            _SH_HIST['state'] = 'ready'
        return True
    except Exception:
        return False

def _sh_build_hist_job():
    try:
        dates = _sh_daily_file_dates()
        acc = {p: {'vol': {}, 'bars': {}, 'anchor': {}, 'night': {}} for p in _SH_FUT}
        with _SH_HIST_LOCK:
            _SH_HIST['total'] = len(dates)
            _SH_HIST['done'] = 0
        got = []
        for i, d in enumerate(dates):
            with _SH_HIST_LOCK:
                _SH_HIST['stage'] = '下載期交所逐筆檔 %s（%d/%d）' % (d.strftime('%m/%d'), i + 1, len(dates))
            content = _sh_fetch_zip(d)
            if content:
                _sh_parse_zip_bytes(content, acc)
                got.append(d.strftime('%Y_%m_%d'))
            del content
            # 控制記憶體：只保留最近的 sessions
            for p in _SH_FUT:
                A = acc[p]
                sids = sorted(set(k[0] for k in A['vol']))
                if len(sids) > 48:
                    drop = set(sids[:-48])
                    for k in [k for k in A['vol'] if k[0] in drop]:
                        A['vol'].pop(k, None)
                        A['bars'].pop(k, None)
            with _SH_HIST_LOCK:
                _SH_HIST['done'] = i + 1
        if not got:
            raise RuntimeError('無法下載期交所逐筆檔')
        with _SH_HIST_LOCK:
            _SH_HIST['stage'] = '組合近月連續 5 分K…'
        data = {}
        rolls = {}
        for p in _SH_FUT:
            bars, rl = _sh_continuous(p, acc[p])
            _sh_assign_trading_days(bars)
            data[p] = bars[-_SH_KEEP_5M:]
            rolls[p] = rl
        del acc
        with _SH_HIST_LOCK:
            _SH_HIST['data'] = data
            _SH_HIST['rolls'] = rolls
            _SH_HIST['built_at'] = time.time()
            _SH_HIST['last_file'] = got[-1]
            _SH_HIST['files'] = got
            _SH_HIST['state'] = 'ready'
            _SH_HIST['stage'] = '完成'
        _sh_save_hist()
    except Exception as ex:
        with _SH_HIST_LOCK:
            if _SH_HIST['data']:
                _SH_HIST['state'] = 'ready'
                _SH_HIST['error'] = '更新失敗，沿用前次資料：' + str(ex)
            else:
                _SH_HIST['state'] = 'error'
                _SH_HIST['error'] = str(ex)

def _sh_ensure_hist(refresh=False):
    with _SH_HIST_LOCK:
        if _SH_HIST['state'] == 'running':
            return 'running'
        have = bool(_SH_HIST['data'])
    if not have:
        _sh_load_hist()
        with _SH_HIST_LOCK:
            have = bool(_SH_HIST['data'])
    need = not have or refresh
    if have and not refresh:
        with _SH_HIST_LOCK:
            age = time.time() - (_SH_HIST['built_at'] or 0)
            last = _SH_HIST['last_file']
        if age > 1800:
            latest = _sh_latest_available_file()
            if latest and latest > last:
                need = True
            else:
                with _SH_HIST_LOCK:
                    _SH_HIST['built_at'] = time.time() - 600  # 避免每次都 HEAD
    if not need:
        return 'ready'
    with _SH_HIST_LOCK:
        if _SH_HIST['state'] == 'running':
            return 'running'
        _SH_HIST['state'] = 'running'
        _SH_HIST['stage'] = '準備下載期交所逐筆檔…'
        _SH_HIST['done'] = 0
        _SH_HIST['t0'] = time.time()
        if not have:
            _SH_HIST['error'] = ''
    _sh_threading.Thread(target=_sh_build_hist_job, daemon=True).start()
    return 'running' if not have else 'ready'

# ───── 期貨：盤中即時 1 分K 疊加 ─────
def _sh_mis_1m(sym):
    for attempt in range(7):
        try:
            # mis.taifex 偶發回 520，交替使用不同 User-Agent 重試
            ua = 'Mozilla/5.0' if attempt % 2 == 0 else 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
            r = http_requests.post('https://mis.taifex.com.tw/futures/api/getChartData1M', json={'SymbolID': sym},
                                   headers={'User-Agent': ua, 'Content-Type': 'application/json'}, timeout=15)
            if r.status_code == 200:
                j = r.json()
                d = j.get('RtData') or {}
                return d
        except Exception:
            pass
        time.sleep(0.8 + attempt * 0.6)
    return None

def _sh_month_code(cm):
    return 'ABCDEFGHIJKL'[int(cm[4:]) - 1] + cm[3]

def _sh_live_sessions(prod, cm):
    pre = _SH_MIS_PREFIX[prod]
    code = _sh_month_code(cm)
    out = []
    for suf, night in (('M', True), ('F', False)):
        d = _sh_mis_1m('%s%s-%s' % (pre, code, suf))
        if not d:
            continue
        ticks = d.get('Ticks') or []
        q = d.get('Quote') or {}
        cdate = str(q.get('CDate') or '')
        if len(cdate) != 8 or not ticks:
            continue
        out.append((cdate, night, ticks, q))
    return out

def _sh_live_to_5m(prod, sessions):
    res = []
    for cdate, night, ticks, q in sessions:
        anchor_sid = cdate + ('N' if night else 'D')
        si = _sh_sess_info(cdate, '150000' if night else '090000', prod)
        if si is None:
            continue
        _, st, _ = si
        sess_end = _sh_night_end(st) if night else st + _sh_dt.timedelta(hours=5)
        bars = {}
        order = []
        base = _sh_dt.datetime.strptime(cdate, '%Y%m%d')
        for row in ticks:
            try:
                t = str(row[0]).zfill(6)
                o, h, l, c, v = [float(x) for x in row[1:6]]
            except Exception:
                continue
            # 1 分K 時間戳為該分鐘結束時間
            end = base + _sh_dt.timedelta(hours=int(t[:2]), minutes=int(t[2:4]), seconds=int(t[4:6]))
            if night and int(t[:2]) < 8:
                end += _sh_dt.timedelta(days=1)
            ts = end - _sh_dt.timedelta(minutes=1)
            if ts < st:
                ts = st
            el = (ts - st).total_seconds() / 60.0
            bs = st + _sh_dt.timedelta(minutes=5 * int(el // 5))
            if bs >= sess_end:
                bs = sess_end - _sh_dt.timedelta(minutes=5)
            if bs not in bars:
                bars[bs] = {'t': bs, 'o': o, 'h': h, 'l': l, 'c': c, 'v': v, 'sid': anchor_sid, 'anchor': st, 'night': night, 'month': None}
                order.append(bs)
            else:
                x = bars[bs]
                x['h'] = max(x['h'], h)
                x['l'] = min(x['l'], l)
                x['c'] = c
                x['v'] += v
        res.append((anchor_sid, [bars[k] for k in sorted(order)], q))
    return res

def _sh_futures_bars(prod):
    with _SH_HIST_LOCK:
        hist = [dict(b) for b in (_SH_HIST['data'].get(prod) or [])]
        rolls = list(_SH_HIST['rolls'].get(prod) or [])
        last_file = _SH_HIST['last_file']
    if not hist:
        return [], {}, rolls
    cm = hist[-1]['month']
    live = _sh_live_sessions(prod, cm)
    live5 = _sh_live_to_5m(prod, live)
    notes = {'live_sessions': [], 'contract': cm, 'live_missing': [s for s in ('M', 'F') if not any((x[1] == (s == 'M')) for x in live)]}
    last_hist_sid = hist[-1]['sid']
    for sid, bars, q in sorted(live5, key=lambda x: (x[0][:8], 0 if x[0].endswith('D') else 1)):
        if not bars:
            continue
        # 只疊加歷史尚未包含、或歷史該 session 不完整的資料
        if sid < last_hist_sid:
            continue
        if sid == last_hist_sid:
            hb = [b for b in hist if b['sid'] == sid]
            if len(bars) <= len(hb):
                continue
        # 轉倉：即時資料屬於新合約時，與歷史最後一根比較不需調整（同一合約）
        hist = [b for b in hist if b['sid'] != sid] + bars
        notes['live_sessions'].append(sid)
    hist.sort(key=lambda b: b['t'])
    _sh_assign_trading_days(hist)
    notes['last_file'] = last_file
    notes['quote'] = None
    if live5:
        q = live5[-1][2]
    return hist[-_SH_KEEP_5M:], notes, rolls

# ───── 現貨：Yahoo 分時 ─────
_SH_SPOT_CACHE = {}
_SH_SPOT_LOCK = _sh_threading.Lock()
_SH_SUFFIX = {}

def _sh_yahoo(sym, iv, rg):
    r = http_requests.get('https://query1.finance.yahoo.com/v8/finance/chart/' + http_requests.utils.quote(sym),
                          params={'interval': iv, 'range': rg}, headers=_SH_UA, timeout=20)
    if r.status_code != 200:
        return None, None
    j = r.json()
    res = (j.get('chart') or {}).get('result')
    if not res:
        return None, None
    res = res[0]
    ts = res.get('timestamp') or []
    q = (res.get('indicators') or {}).get('quote') or [{}]
    q = q[0]
    out = []
    for i, t in enumerate(ts):
        try:
            c = q['close'][i]
            if c is None:
                continue
            tt = _sh_dt.datetime.fromtimestamp(t, _SH_TZ).replace(tzinfo=None)
            o = q['open'][i] if q['open'][i] is not None else c
            h = q['high'][i] if q['high'][i] is not None else c
            l = q['low'][i] if q['low'][i] is not None else c
            v = q['volume'][i] or 0
            out.append({'t': tt, 'o': float(o), 'h': float(h), 'l': float(l), 'c': float(c), 'v': float(v)})
        except Exception:
            continue
    return out, res.get('meta') or {}

def _sh_resolve_spot(code):
    if code in _SH_SPOT:
        return _SH_SPOT[code][0], _SH_SPOT[code][1]
    if code in _SH_SUFFIX:
        return _SH_SUFFIX[code]
    for suf in ('.TW', '.TWO'):
        bars, meta = _sh_yahoo(code + suf, '1d', '5d')
        if bars:
            nm = (meta or {}).get('longName') or (meta or {}).get('shortName') or code
            _SH_SUFFIX[code] = (code + suf, nm)
            return _SH_SUFFIX[code]
    return None, None

def _sh_spot_bars(ysym):
    b5, meta = _sh_yahoo(ysym, '5m', '60d')
    if not b5:
        return None
    b5 = [b for b in b5 if not (b['t'].hour == 13 and b['t'].minute >= 30)]
    for b in b5:
        d = b['t'].strftime('%Y%m%d')
        b['sid'] = d + 'D'
        b['anchor'] = b['t'].replace(hour=9, minute=0, second=0, microsecond=0)
        b['night'] = False
        b['td'] = d
    tf = {}
    for m, iv in ((15, '15m'), (30, '30m'), (60, '60m')):
        bars, _ = _sh_yahoo(ysym, iv, '60d')
        if bars:
            bars = [b for b in bars if not (b['t'].hour == 13 and b['t'].minute >= 30)]
            for b in bars:
                d = b['t'].strftime('%Y%m%d')
                b['sid'] = d + 'D'
                b['anchor'] = b['t'].replace(hour=9, minute=0, second=0, microsecond=0)
                b['night'] = False
                b['td'] = d
            tf[m] = bars
        else:
            tf[m] = _sh_resample(b5, m)
    dd, _ = _sh_yahoo(ysym, '1d', '1y')
    daily = []
    for b in dd or []:
        daily.append({'t': b['t'].strftime('%Y%m%d'), 'o': b['o'], 'h': b['h'], 'l': b['l'], 'c': b['c'], 'v': b['v']})
    # 日線若尚未含今天（盤中），用分時補上
    if b5:
        last_d = b5[-1]['td']
        if not daily or daily[-1]['t'] < last_d:
            daily += [x for x in _sh_daily_from_5m(b5) if x['t'] == last_d]
        elif daily and daily[-1]['t'] == last_d:
            pass
    return {'b5': b5, 'tf': tf, 'daily': daily, 'meta': meta}

# ───── 綜合判讀 ─────
def _sh_tf_block(bars, mas, p, label):
    c = [b['c'] for b in bars]
    o = {'label': label, 'bars': len(bars), 'last_bar': bars[-1]['t'].strftime('%m-%d %H:%M') if bars else None,
         'close': _sh_num(c[-1], p) if c else None}
    for n in mas:
        v = _sh_sma_last(c, n)
        if v is None:
            o['ma%d' % n] = None
            o['ma%d_slope' % n] = '不足%d根' % n
        else:
            sl, pct = _sh_slope(c, n)
            o['ma%d' % n] = _sh_num(v, p)
            o['ma%d_slope' % n] = sl
            o['ma%d_slope_pct' % n] = pct
            o['close_vs_ma%d' % n] = '上' if c[-1] > v else '下'
    bbv = _sh_bb(c)
    if bbv:
        u, m, l = bbv
        bw = _sh_bb_series_bw(c)
        o['bb_up'] = _sh_num(u, p)
        o['bb_mid'] = _sh_num(m, p)
        o['bb_lo'] = _sh_num(l, p)
        o['bb_mid_slope'] = _sh_slope(c, 22)[0]
        o['bb_bw_pct'] = _sh_num(bw[-1], 2)
        o['bb_bw_5ago_pct'] = _sh_num(bw[-6], 2) if len(bw) >= 6 else None
        o['pctB'] = _sh_num((c[-1] - l) / (u - l) * 100, 0) if u > l else None
        pb = o['pctB']
        o['bb_pos'] = ('突破上軌外' if pb is not None and pb > 100 else '貼近上軌' if pb is not None and pb >= 80 else
                       '跌破下軌外' if pb is not None and pb < 0 else '貼近下軌' if pb is not None and pb <= 20 else
                       '中軌之上' if pb is not None and pb >= 50 else '中軌之下')
    if len(bars) >= 9:
        K, D = _sh_kd(bars)
        o['K'] = _sh_num(K[-1], 1)
        o['D'] = _sh_num(D[-1], 1)
        o['kd_state'] = _sh_kd_state(K, D)
        o['kd_div'] = _sh_divergence(bars, K)
    return o

def _sh_closed_bars(b5, minutes, now, is_fut):
    """回傳已收完的 K 棒（最後一根若尚未走完則剔除）"""
    if not b5:
        return b5
    last = b5[-1]
    end = last['t'] + _sh_dt.timedelta(minutes=minutes)
    if now < end + _sh_dt.timedelta(seconds=30):
        return b5[:-1]
    return b5

def _sh_stand(closed, levels, p):
    out = []
    if len(closed) < 2:
        return out
    c1 = closed[-1]['c']
    c0 = closed[-2]['c']
    for nm, lv in levels:
        if lv is None:
            continue
        if c1 > lv and c0 > lv:
            s = '站穩其上（連兩根收K在上）'
            k = 'hold_above'
        elif c1 > lv and c0 <= lv:
            s = '剛站上，待下一根收K確認不再跌破'
            k = 'just_above'
        elif c1 <= lv and c0 <= lv:
            s = '在其下（連兩根收K在下）'
            k = 'below'
        else:
            s = '剛跌破（前一根還在上）'
            k = 'just_below'
        out.append({'level': nm, 'price': _sh_num(lv, p), 'status': s, 'key': k,
                    'last_closed': closed[-1]['t'].strftime('%m-%d %H:%M')})
    return out

def _sh_fib_calc(b60, b5, p):
    src = None
    piv = _sh_zigzag(b60[-160:], 1.5) if len(b60) >= 20 else []
    tf = '60分K'
    if len(piv) < 2:
        piv = _sh_zigzag(b5[-600:], 0.8)
        tf = '5分K'
    if len(piv) < 2:
        return None
    a, b = piv[-2], piv[-1]
    hi = max(a[2], b[2])
    lo = min(a[2], b[2])
    lv = {k: lo + (hi - lo) * x for k, x in (('0.382', 0.382), ('0.500', 0.5), ('0.618', 0.618))}
    bars = b60[-160:] if tf == '60分K' else b5[-600:]
    return {'timeframe': tf, 'swing_from': {'t': bars[a[0]]['t'].strftime('%m-%d %H:%M'), 'type': '高' if a[1] == 'H' else '低', 'price': _sh_num(a[2], p)},
            'swing_to': {'t': bars[b[0]]['t'].strftime('%m-%d %H:%M'), 'type': '高' if b[1] == 'H' else '低', 'price': _sh_num(b[2], p)},
            'direction': '低→高（上漲段回檔）' if b[1] == 'H' else '高→低（下跌段反彈）',
            'high': _sh_num(hi, p), 'low': _sh_num(lo, p),
            'levels': {k: _sh_num(v, p) for k, v in lv.items()}, '_lv': lv}

def _sh_fmt(x, p):
    if x is None:
        return '—'
    return ('{:,.%df}' % p).format(x)

def _sh_analyze(symbol, name, b5, tf, daily, is_fut, meta_extra):
    now = _sh_now()
    last = b5[-1]
    price = last['c']
    p = 2 if price < 2000 else 0
    b15 = tf.get(15) or _sh_resample(b5, 15)
    b30 = tf.get(30) or _sh_resample(b5, 30)
    b60 = tf.get(60) or _sh_resample(b5, 60)
    c5 = [b['c'] for b in b5]
    c30 = [b['c'] for b in b30]
    c60 = [b['c'] for b in b60]
    dc = [b['c'] for b in daily]

    big = {}
    v = _sh_sma_last(c30, 240)
    big['m30_240'] = _sh_num(v, p)
    big['m30_240_slope'] = _sh_slope(c30, 240)[0] if v is not None else '資料不足'
    big['close_vs_m30_240'] = (None if v is None else ('上' if price > v else '下'))
    for n in (60, 120, 240):
        vv = _sh_sma_last(c60, n)
        big['m60_%d' % n] = _sh_num(vv, p)
        big['m60_%d_slope' % n] = _sh_slope(c60, n)[0] if vv is not None else '資料不足'
        big['close_vs_m60_%d' % n] = None if vv is None else ('上' if price > vv else '下')
    bb60 = _sh_bb(c60)
    big['m60_bb_mid'] = _sh_num(bb60[1], p) if bb60 else None
    big['m60_bb_mid_slope'] = _sh_slope(c60, 22)[0] if bb60 else None
    d5 = sum(dc[-5:]) / 5 if len(dc) >= 5 else None
    dclose = dc[-1] if dc else None
    big['d_5'] = _sh_num(d5, p)
    big['d_close'] = _sh_num(dclose, p)
    big['d_5_bias_pct'] = _sh_num((dclose - d5) / d5 * 100, 2) if d5 and dclose else None
    big['d_5_slope'] = _sh_slope(dc, 5)[0] if len(dc) >= 8 else None
    big['d_date'] = daily[-1]['t'] if daily else None
    bias = big['d_5_bias_pct']
    big['d_5_note'] = ('' if bias is None else '正乖離過大，絕不追高' if bias >= 5 else '負乖離過大，不宜殺低' if bias <= -5 else '乖離正常')

    m5 = {}
    for n in (60, 120, 240):
        vv = _sh_sma_last(c5, n)
        m5['ma%d' % n] = _sh_num(vv, p)
        m5['ma%d_slope' % n] = _sh_slope(c5, n)[0] if vv is not None else '資料不足'
    cross = _sh_cross_120_240(c5)
    for k in ('ma120', 'ma240', 'gap', 'gap_pct'):
        if k in cross:
            cross[k] = _sh_num(cross[k], p if k != 'gap_pct' else 3)
    m5['cross_120_240'] = cross
    fib = _sh_fib_calc(b60, b5, p)
    ma240_5 = _sh_sma_last(c5, 240)
    overlaps = []
    if fib and ma240_5:
        for k, lv in fib['_lv'].items():
            if abs(lv - ma240_5) / ma240_5 <= 0.0015:
                overlaps.append({'fib': k, 'fib_price': _sh_num(lv, p), 'ma240_5': _sh_num(ma240_5, p),
                                 'zone': [_sh_num(min(lv, ma240_5), p), _sh_num(max(lv, ma240_5), p)]})
        fib['overlap_with_5m240'] = overlaps
        fib.pop('_lv', None)
    m5['fib'] = fib
    sup_candidates = [('30分240T', _sh_sma_last(c30, 240)), ('5分240T', ma240_5), ('5分120T', _sh_sma_last(c5, 120)),
                      ('5分60T', _sh_sma_last(c5, 60)), ('60分240T', _sh_sma_last(c60, 240))]
    absorb = _sh_absorption(b5, sup_candidates, p)
    m5['absorption'] = absorb

    tfs = {}
    for m, bars in ((5, b5), (15, b15), (30, b30), (60, b60)):
        tfs[str(m)] = _sh_tf_block(bars, (60, 120, 240) if m != 30 else (60, 240), p, '%d分K' % m)

    # 盤型
    bw = _sh_bb_series_bw(c60)
    regime = {'type': '資料不足', 'reason': ''}
    if len(bw) >= 30:
        recent = bw[-60:] if len(bw) >= 60 else bw
        srt = sorted(recent)
        med = srt[len(srt) // 2]
        cur = bw[-1]
        sl60 = _sh_slope(c60, 60)[0]
        expanding = len(bw) >= 6 and cur > bw[-6] * 1.15
        if sl60 in ('上揚', '下彎') and (cur >= med or expanding):
            regime = {'type': '趨勢盤', 'reason': '60分60T %s，且 60分 22T 帶寬 %.2f%%（近60根中位數 %.2f%%）%s' % (sl60, cur, med, '、正在擴張' if expanding else '')}
        else:
            regime = {'type': '區間盤', 'reason': '60分60T %s，60分 22T 帶寬 %.2f%%（近60根中位數 %.2f%%）%s' % (sl60, cur, med, '' if cur >= med else '、偏收斂')}
    regime['show_regression'] = regime['type'] == '區間盤'
    regime['regression_target'] = _sh_num(ma240_5, p) if regime['show_regression'] else None
    regime['note'] = ('區間盤：漲多跌多最終會回找 5分240T（%s），可當回歸目標參考' % _sh_fmt(ma240_5, p)) if regime['show_regression'] else '趨勢盤：不套用「5分240T 回歸」逆勢思維，順勢為主'

    night = bool(last.get('night'))
    closed5 = _sh_closed_bars(b5, 5, now, is_fut)
    stand_levels = [('5分240T', ma240_5), ('5分120T', _sh_sma_last(c5, 120)), ('5分60T', _sh_sma_last(c5, 60)),
                    ('30分240T', _sh_sma_last(c30, 240)), ('60分240T 生命線', _sh_sma_last(c60, 240))]
    if fib:
        for k in ('0.382', '0.500', '0.618'):
            stand_levels.append(('黃金切割 ' + k, fib['levels'].get(k)))
    stand = _sh_stand(closed5, stand_levels, p)

    # 點位階梯
    lad = []
    def add(v, label, kind):
        if v is not None:
            lad.append({'price': _sh_num(v, p), 'label': label, 'kind': kind})
    add(big['m30_240'], '30分240T（大週期等待區）', 'big')
    add(big['m60_240'], '60分240T 生命線', 'big')
    add(big['m60_120'], '60分120T', 'big')
    add(big['m60_60'], '60分60T', 'big')
    add(big['m60_bb_mid'], '60分22T 布林中軌', 'big')
    add(big['d_5'], '日線5T', 'daily')
    add(m5['ma240'], '5分240T', 'm5')
    add(m5['ma120'], '5分120T', 'm5')
    add(m5['ma60'], '5分60T', 'm5')
    if fib:
        for k in ('0.382', '0.500', '0.618'):
            add(fib['levels'].get(k), '黃金切割 ' + k, 'fib')
    t5 = tfs['5']
    add(t5.get('bb_up'), '5分22T 上軌', 'bb')
    add(t5.get('bb_lo'), '5分22T 下軌', 'bb')
    ov_prices = set()
    for o in overlaps:
        ov_prices.add(o['fib'])
    for x in lad:
        x['overlap'] = bool(overlaps) and (x['label'] == '5分240T' or (x['label'].startswith('黃金切割') and x['label'].split()[-1] in ov_prices))
        tol = max(abs(price) * 0.00005, 10 ** (-p) / 2)
        x['side'] = '現價附近' if x['price'] is None or abs(x['price'] - price) <= tol else ('壓力' if x['price'] > price else '支撐')
        x['dist_pct'] = _sh_num((x['price'] - price) / price * 100, 2) if x['price'] is not None and price else None
    lad.append({'price': _sh_num(price, p), 'label': '▶ 現價', 'kind': 'price', 'side': '現價', 'overlap': False, 'dist_pct': 0})
    lad.sort(key=lambda x: -(x['price'] or 0))

    # 一句話結論
    above = [x for x in lad if x['kind'] != 'price' and x['side'] == '壓力']
    below = [x for x in lad if x['kind'] != 'price' and x['side'] == '支撐']
    nr = min(above, key=lambda x: x['price']) if above else None
    ns = max(below, key=lambda x: x['price']) if below else None
    k5 = t5.get('K')
    pos240 = None if ma240_5 is None else ('上' if price > ma240_5 else '下')
    m30v = _sh_sma_last(c30, 240)
    near_wait = m30v is not None and abs(price - m30v) / m30v <= 0.004
    absorb_hit = [a for a in absorb if a.get('tag', '').startswith('爆量長下影')]
    parts = []
    if near_wait and absorb_hit:
        head = '🔵 等待區低接觀察'
        parts.append('價格回到 30分240T（%s）附近，且 5分K 出現爆量長下影承接' % _sh_fmt(m30v, p))
    elif near_wait:
        head = '🟡 進入大週期等待區'
        parts.append('價格在 30分240T（%s）附近，等 5分K 爆量止跌或站回短均再觀察' % _sh_fmt(m30v, p))
    elif pos240 == '上' and m5.get('ma60_slope') == '上揚' and (k5 is None or k5 < 85):
        head = '🔴 短線偏多・順勢看待'
        parts.append('現價站上 5分240T（%s），5分60T %s' % (_sh_fmt(ma240_5, p), m5.get('ma60_slope')))
    elif pos240 == '上':
        head = '🟡 站上 5分240T・觀察能否站穩'
        parts.append('現價在 5分240T（%s）之上，但短均尚未一致向上' % _sh_fmt(ma240_5, p))
    elif nr and overlaps and any(o for o in overlaps):
        head = '🟠 反彈遇壓觀察'
        parts.append('現價在 5分240T（%s）之下' % _sh_fmt(ma240_5, p))
    elif pos240 == '下' and big.get('m60_60_slope') == '下彎':
        head = '🔻 偏弱・不追反彈'
        parts.append('現價在 5分240T（%s）之下，60分60T 下彎' % _sh_fmt(ma240_5, p))
    else:
        head = '⚪ 震盪觀望'
        parts.append('現價在 5分240T（%s）之下，等方向表態' % _sh_fmt(ma240_5, p))
    if nr:
        parts.append('上方最近壓力 %s %s' % (_sh_fmt(nr['price'], p), nr['label']) + ('（雙重壓力區）' if nr.get('overlap') else ''))
    if ns:
        parts.append('下方最近支撐 %s %s' % (_sh_fmt(ns['price'], p), ns['label']) + ('（雙重支撐區）' if ns.get('overlap') else ''))
    if overlaps:
        parts.append('5分240T 與黃金切割 %s 重疊' % '、'.join(o['fib'] for o in overlaps))
    concl = head + '：' + '；'.join(parts) + '。站穩一律以「收K後不再跌破」確認。'

    out = {
        'ok': True, 'state': 'ready', 'symbol': symbol, 'name': name,
        'price': _sh_num(price, p), 'decimals': p,
        'last_bar': last['t'].strftime('%Y-%m-%d %H:%M'),
        'session': '夜盤' if night else '日盤',
        'night': night,
        'night_note': '🌙 夜盤參考（易失真，以日盤首根 60 分 K 確認為準）' if night else '',
        'conclusion': concl,
        'regime': regime,
        'ladder': lad,
        'big': big,
        'm5': m5,
        'tfs': tfs,
        'stand': stand,
        'bars_5m': len(b5),
        'generated_at': now.strftime('%Y-%m-%d %H:%M:%S'),
    }
    out.update(meta_extra or {})
    return out

_SH_RES_CACHE = {}
_SH_RES_LOCK = _sh_threading.Lock()

def _sh_norm_symbol(s):
    s = (s or '').strip().upper()
    if s.endswith('.TW') or s.endswith('.TWO'):
        s = s.split('.')[0]
    if s in ('^TWII', 'TAIEX', '加權'):
        s = 'TWII'
    return s

@app.route('/api/shan-intraday', methods=['GET'])
def api_shan_intraday():
    """v7.23 🧭 姍姊分時雷達（唯讀）。?symbol=MTX|TMF|NYF|TWII|0050|台股/ETF代號；?refresh=1 強制更新"""
    sym = _sh_norm_symbol(request.args.get('symbol', 'MTX'))
    refresh = request.args.get('refresh', '').strip() in ('1', 'true', 'yes')
    try:
        if sym in _SH_FUT:
            st = _sh_ensure_hist(refresh=refresh)
            with _SH_HIST_LOCK:
                have = bool(_SH_HIST['data'].get(sym))
                prog = {'stage': _SH_HIST['stage'], 'done': _SH_HIST['done'], 'total': _SH_HIST['total'],
                        'elapsed': int(time.time() - (_SH_HIST['t0'] or time.time())), 'error': _SH_HIST['error'],
                        'state': _SH_HIST['state']}
            if not have:
                if prog['state'] == 'error':
                    return jsonify({'ok': False, 'state': 'error', 'symbol': sym, 'error': '期交所歷史資料載入失敗：' + (prog['error'] or '')})
                return jsonify(dict({'ok': True, 'state': 'running', 'symbol': sym, 'name': _SH_FUT[sym]}, **prog))
            ck = 'F:' + sym
            with _SH_RES_LOCK:
                c = _SH_RES_CACHE.get(ck)
            if c and not refresh and time.time() - c[0] < _SH_FUT_TTL:
                return jsonify(_clean_json(c[1]))
            b5, notes, rolls = _sh_futures_bars(sym)
            if len(b5) < 30:
                return jsonify({'ok': False, 'state': 'error', 'symbol': sym, 'error': '期貨分時資料不足'})
            daily = _sh_daily_from_5m(b5)
            tf = {15: _sh_resample(b5, 15), 30: _sh_resample(b5, 30), 60: _sh_resample(b5, 60)}
            extra = {'source': '期交所逐筆檔（近月連續，轉倉價差回補）＋ mis.taifex 當日1分K', 'contract': notes.get('contract'),
                     'live_sessions': notes.get('live_sessions'), 'history_last_file': notes.get('last_file'),
                     'rolls': rolls, 'market': 'futures'}
            if notes.get('live_missing'):
                extra['live_warning'] = '⚠ 期交所即時 1 分K（' + '、'.join('夜盤' if x == 'M' else '日盤' for x in notes['live_missing']) + '）暫時抓不到，目前資料可能停在 ' + b5[-1]['t'].strftime('%m-%d %H:%M') + '，請稍後按重新整理'
            if prog['state'] == 'running':
                extra['history_updating'] = prog['stage']
            res = _sh_analyze(sym, _SH_FUT[sym], b5, tf, daily, True, extra)
            with _SH_RES_LOCK:
                _SH_RES_CACHE[ck] = (time.time(), res)
            return jsonify(_clean_json(res))
        # 現貨
        if sym not in _SH_SPOT and not (_re.fullmatch(r'[0-9]{4,6}[A-Z]?', sym or '')):
            return jsonify({'ok': False, 'state': 'error', 'error': '代號格式不正確（請輸入台股／ETF 代號，例如 2330、00685L）'}), 400
        ck = 'S:' + sym
        with _SH_SPOT_LOCK:
            c = _SH_SPOT_CACHE.get(ck)
        if c and not refresh and time.time() - c[0] < _SH_SPOT_TTL:
            out = dict(c[1])
            out['cached'] = True
            return jsonify(_clean_json(out))
        ysym, nm = _sh_resolve_spot(sym)
        if not ysym:
            return jsonify({'ok': False, 'state': 'error', 'symbol': sym, 'error': 'Yahoo Finance 查不到代號 %s（已試 .TW 與 .TWO）' % sym}), 404
        data = _sh_spot_bars(ysym)
        if not data or len(data['b5']) < 30:
            return jsonify({'ok': False, 'state': 'error', 'symbol': sym, 'error': '分時資料不足'}), 502
        extra = {'source': 'Yahoo Finance 分時（%s）' % ysym, 'market': 'spot', 'custom': sym not in _SH_SPOT}
        res = _sh_analyze(sym, nm, data['b5'], data['tf'], data['daily'], False, extra)
        with _SH_SPOT_LOCK:
            _SH_SPOT_CACHE[ck] = (time.time(), res)
            if len(_SH_SPOT_CACHE) > 60:
                for k in sorted(_SH_SPOT_CACHE, key=lambda k: _SH_SPOT_CACHE[k][0])[:20]:
                    _SH_SPOT_CACHE.pop(k, None)
        return jsonify(_clean_json(res))
    except Exception as ex:
        return jsonify({'ok': False, 'state': 'error', 'symbol': sym, 'error': '計算失敗：' + str(ex)}), 500


# ════════ v7.25：🚦 姍姊期貨多空燈（唯讀 GET /api/futures-light；台指期近月日夜盤合併）════════
_FL_CACHE = {}
_FL_LOCK = _sh_threading.Lock()


def _fl_slope5(c, n, look=5, thresh=0.01):
    """對照前 look 根（預設 5 根）判定均線方向：翻揚／走平／下彎"""
    a = _sh_sma_last(c, n, 0)
    b = _sh_sma_last(c, n, look)
    if a is None or b is None or b == 0:
        return None, None, None
    diff = a - b
    pct = diff / abs(b) * 100.0
    d = '翻揚' if pct > thresh else ('下彎' if pct < -thresh else '走平')
    return d, diff, round(pct, 4)


def _fl_tower(bars, p=0):
    """沿用寶塔線狀態機（收盤突破前2根高翻紅、跌破前2根低翻綠，介於之間維持原方向）"""
    if not bars or len(bars) < 3:
        return {'tower_state': '資料不足', 'tower_dir': '中性', 'tower_hi2': None, 'tower_lo2': None}
    cs = [float(b['c']) for b in bars]
    pos = False
    for j in range(2, len(cs) - 1):
        ph = max(cs[j - 1], cs[j - 2])
        pl = min(cs[j - 1], cs[j - 2])
        if (not pos) and cs[j] > ph:
            pos = True
        elif pos and cs[j] < pl:
            pos = False
    pos_prev = pos
    c0 = cs[-1]
    ph0 = max(cs[-2], cs[-3])
    pl0 = min(cs[-2], cs[-3])
    if (not pos_prev) and c0 > ph0:
        st, dr = '翻紅買訊', '多'
    elif pos_prev and c0 < pl0:
        st, dr = '翻綠賣訊', '空'
    elif pos_prev:
        st, dr = '續紅偏多', '多'
    else:
        st, dr = '續綠偏空', '空'
    return {'tower_state': st, 'tower_dir': dr, 'tower_hi2': _sh_num(ph0, p), 'tower_lo2': _sh_num(pl0, p)}


def _fl_tf_row(bars, p, label):
    """單一週期（60分／15分／5分）：22T 布林（上中下、中軌方向、開口）＋ KD 9/3/3 ＋ TOWER ＋ 一行判讀"""
    c = [b['c'] for b in bars]
    row = {
        'label': label,
        'bars': len(bars),
        'last_bar': bars[-1]['t'].strftime('%m-%d %H:%M') if bars else None,
        'close': _sh_num(c[-1], p) if c else None,
    }
    bbv = _sh_bb(c, n=22, k=2)
    if bbv:
        u, m, l = bbv
        bw = _sh_bb_series_bw(c, n=22)
        mid_dir, _, _ = _fl_slope5(c, 22, look=3, thresh=0.02)
        bw_now = bw[-1] if bw else None
        bw_5 = bw[-6] if len(bw) >= 6 else None
        if bw_now is not None and bw_5 is not None and bw_5 > 0:
            bb_open = '開口擴大' if bw_now > bw_5 * 1.05 else ('開口收斂' if bw_now < bw_5 * 0.95 else '帶寬持平')
        else:
            bb_open = '資料不足'
        pb = _sh_num((c[-1] - l) / (u - l) * 100.0, 0) if u > l else None
        bb_pos = ('突破上軌外' if pb is not None and pb > 100 else '貼近上軌' if pb is not None and pb >= 80 else
                  '跌破下軌外' if pb is not None and pb < 0 else '貼近下軌' if pb is not None and pb <= 20 else
                  '中軌之上' if pb is not None and pb >= 50 else '中軌之下')
        row.update({
            'bb_up': _sh_num(u, p), 'bb_mid': _sh_num(m, p), 'bb_lo': _sh_num(l, p),
            'bb_mid_dir': mid_dir or '走平', 'bb_bw_pct': _sh_num(bw_now, 2),
            'bb_bw_5ago_pct': _sh_num(bw_5, 2), 'bb_open': bb_open, 'pctB': pb, 'bb_pos': bb_pos,
        })
    if len(bars) >= 9:
        K, D = _sh_kd(bars, n=9)
        row['K'] = _sh_num(K[-1], 1)
        row['D'] = _sh_num(D[-1], 1)
        row['kd_state'] = _sh_kd_state(K, D)
    tw = _fl_tower(bars, p=p)
    row.update(tw)

    # 一行判讀
    if bbv:
        above = c[-1] >= bbv[1]
        md = row.get('bb_mid_dir') or '走平'
        op = row.get('bb_open') or ''
        td = tw.get('tower_dir') or '中性'
        if above and md == '翻揚':
            bias = '多方強勢' if td == '多' else '偏多震盪'
        elif (not above) and md == '下彎':
            bias = '空方主導' if td == '空' else '偏空反彈'
        elif above and md == '下彎':
            bias = '反彈遇壓、先看震盪'
        elif (not above) and md == '翻揚':
            bias = '多頭回測支撐'
        else:
            bias = '區間震盪'
        row['read'] = '價在中軌%s、中軌%s、%s，TOWER %s → %s' % ('上' if above else '下', md, op, tw['tower_state'], bias)
    else:
        row['read'] = 'K 棒不足 22 根，暫無法判讀布林'
    return row


def _fl_tf_detail(bars, p, minutes, last5_t):
    """v7.32 追加：最近一根「已收完」K 棒的高低收、當時 22T 上下軌與前一根上下軌、帶寬是否擴大。只新增欄位。"""
    try:
        if not bars:
            return None
        last = bars[-1]
        complete = True
        if last5_t is not None:
            complete = (last5_t + _sh_dt.timedelta(minutes=5)) >= (last['t'] + _sh_dt.timedelta(minutes=minutes))
        idx = len(bars) - 1 if complete else len(bars) - 2
        if idx < 0:
            return None
        b = bars[idx]
        c = [x['c'] for x in bars[:idx + 1]]
        out = {
            'time': b['t'].strftime('%m-%d %H:%M'),
            'complete': True,
            'high': _sh_num(b['h'], p), 'low': _sh_num(b['l'], p), 'close': _sh_num(b['c'], p),
            'forming': (not complete),
        }
        bb = _sh_bb(c, n=22, k=2)
        if bb:
            out['bb_up'], out['bb_mid'], out['bb_lo'] = [_sh_num(x, p) for x in bb]
            prev = _sh_bb(c[:-1], n=22, k=2) if len(c) > 22 else None
            if prev:
                out['bb_up_prev'], out['bb_mid_prev'], out['bb_lo_prev'] = [_sh_num(x, p) for x in prev]
            bw = _sh_bb_series_bw(c, n=22)
            if len(bw) >= 6 and bw[-6] > 0:
                out['bw_expanding'] = bool(bw[-1] > bw[-6] * 1.05)
                out['bb_open'] = '開口擴大' if bw[-1] > bw[-6] * 1.05 else ('開口收斂' if bw[-1] < bw[-6] * 0.95 else '帶寬持平')
        return out
    except Exception:
        return None


def _fl_compute(sym, b5, notes=None):
    """計算姍姊期貨多空燈（60分 240T/120T + 60/15/5分 22T布林/KD/TOWER）"""
    p = 2 if sym == 'NYF' else 0
    b60 = _sh_resample(b5, 60)
    b15 = _sh_resample(b5, 15)
    last = b5[-1]
    price = last['c']
    c60 = [b['c'] for b in b60]

    ma240 = _sh_sma_last(c60, 240, 0)
    ma120 = _sh_sma_last(c60, 120, 0)
    ma240_dir, ma240_diff5, ma240_pct5 = _fl_slope5(c60, 240, look=5, thresh=0.01)
    ma120_dir, ma120_diff5, ma120_pct5 = _fl_slope5(c60, 120, look=5, thresh=0.01)

    degraded = ''
    if ma240 is None or ma240_dir is None:
        light = 'neutral'
        light_label = '🟡 中性（60分 K 不足 245 根，降級計算）'
        defense_label = '120T 觀察位'
        rule_text = '60分 K 僅 %d 根（需 245 根算 240T 方向），目前僅供參考 120T（%s）與多週期布林。' % (len(b60), _sh_fmt(ma120, p) if ma120 else '—')
        degraded = '60分 K 數量不足 245 根（目前 %d 根），已降級顯示可取得的指標。' % len(b60)
    elif ma240_dir == '翻揚':
        light = 'bull'
        light_label = '🔴 波段多頭確認'
        defense_label = '多單防守位'
        rule_text = '60分 240T（%s）翻揚，波段多頭確認；120T（%s）為多單防守位，收 60 分 K 跌破且站不回就出場、不追多。' % (_sh_fmt(ma240, p), _sh_fmt(ma120, p))
    elif ma240_dir == '下彎':
        light = 'bear'
        light_label = '🟢 波段偏空'
        defense_label = '反彈壓力位'
        rule_text = '60分 240T（%s）下彎，波段偏空；120T（%s）／240T（%s）視為反彈壓力，不追多。' % (_sh_fmt(ma240, p), _sh_fmt(ma120, p), _sh_fmt(ma240, p))
    else:
        light = 'neutral'
        light_label = '🟡 中性'
        defense_label = '多空分界'
        rule_text = '60分 240T（%s）走平，波段中性；以 120T（%s）與 240T（%s）作為轉折觀察分界。' % (_sh_fmt(ma240, p), _sh_fmt(ma120, p), _sh_fmt(ma240, p))

    m60_trend = {
        'bars_60m': len(b60),
        'ma240': _sh_num(ma240, p),
        'ma240_dir': ma240_dir or '資料不足',
        'ma240_diff5': _sh_num(ma240_diff5, p),
        'ma240_pct5': ma240_pct5,
        'ma120': _sh_num(ma120, p),
        'ma120_dir': ma120_dir or '資料不足',
        'ma120_diff5': _sh_num(ma120_diff5, p),
        'price_vs_120': ('之上' if (ma120 is not None and price >= ma120) else '之下') if ma120 is not None else '—',
        'price_vs_240': ('之上' if (ma240 is not None and price >= ma240) else '之下') if ma240 is not None else '—',
        'diff_120': _sh_num(price - ma120, p) if ma120 is not None else None,
        'diff_240': _sh_num(price - ma240, p) if ma240 is not None else None,
    }
    tfs = [
        _fl_tf_row(b60, p, '60分K'),
        _fl_tf_row(b15, p, '15分K'),
        _fl_tf_row(b5, p, '5分K'),
    ]
    notes = notes or {}
    # v7.32：5分 240T（只新增欄位，不改燈號）
    m5_240 = None
    try:
        c5 = [b['c'] for b in b5]
        _m5 = _sh_sma_last(c5, 240, 0)
        _m5_dir, _m5_diff5, _m5_pct5 = _fl_slope5(c5, 240, look=5, thresh=0.01)
        if _m5 is not None:
            m5_240 = {
                'ma': _sh_num(_m5, p),
                'dir': _m5_dir or '資料不足',
                'diff5': _sh_num(_m5_diff5, p),
                'pct5': _m5_pct5,
                'bars': len(c5),
                'flat': _m5_dir == '走平',
                'price_vs': ('之上' if price >= _m5 else '之下'),
                'diff': _sh_num(price - _m5, p),
            }
    except Exception:
        m5_240 = None
    out = {
        'ok': True,
        'state': 'ready',
        'version': 'v7.25',
        'symbol': sym,
        'name': _SH_FUT.get(sym, sym),
        'price': _sh_num(price, p),
        'decimals': p,
        'last_bar': last['t'].strftime('%Y-%m-%d %H:%M'),
        'session': '夜盤' if last.get('night') else '日盤',
        'light': light,
        'light_label': light_label,
        'defense_label': defense_label,
        'rule_text': rule_text,
        'degraded_note': degraded,
        'm60_trend': m60_trend,
        'timeframes': tfs,
        'bars_5m': len(b5),
        'm5_240': m5_240,
        'contract': notes.get('contract') or '',
        'source': '期交所逐筆檔（近月連續，日夜盤合併）＋ mis.taifex 即時1分K',
        'generated_at': _sh_now().strftime('%Y-%m-%d %H:%M:%S'),
    }
    try:  # v7.32 追加：各週期最近已收完 K 棒細節（含 30 分），供今日操作結論使用
        _l5t = last['t']
        b30 = _sh_resample(b5, 30)
        out['tf_detail'] = {
            '60': _fl_tf_detail(b60, p, 60, _l5t),
            '30': _fl_tf_detail(b30, p, 30, _l5t),
            '15': _fl_tf_detail(b15, p, 15, _l5t),
            '5': _fl_tf_detail(b5, p, 5, _l5t),
        }
        _r30 = _fl_tf_row(b30, p, '30分K')
        out['m30_22t'] = {k: _r30.get(k) for k in ('label', 'last_bar', 'close', 'bb_up', 'bb_mid', 'bb_lo', 'bb_mid_dir', 'bb_open', 'bb_pos')}
    except Exception:
        pass
    try:  # v7.34：支撐壓力匯聚引擎＋方向判斷＋天地單劇本
        out['sr_zones'] = _fl_sr_zones(sym, b5, fl_out=out)
    except Exception:
        out['sr_zones'] = None
    if notes.get('live_missing'):
        out['live_warning'] = '⚠ 期交所即時 1 分K 暫時抓不到，資料停在 ' + last['t'].strftime('%m-%d %H:%M')
    return out

def _fl_unadj_joined(bars, rolls):
    # 還原各合約當時的實際成交價，依時間直接接成近月連續序列（僅供支撐壓力大波段參考）。
    if not rolls:
        return bars
    out = [dict(b) for b in bars]
    for rl in rolls:
        try:
            at = _sh_dt.datetime.fromisoformat(str(rl['at']))
            gap = float(rl.get('gap') or 0.0)
        except Exception:
            continue
        if not gap:
            continue
        for b in out:
            if b['t'] < at:
                for k in ('o', 'h', 'l', 'c'):
                    b[k] = b[k] - gap
    return out


def _fl_sr_zones(sym, b5, fl_out=None, sess_ref=None, sess_avg=None, sess_avg_dir=None):
    """v7.34：支撐壓力匯聚引擎＋方向判斷＋今日天地單劇本（零外部依賴，沿用 b5 連續 5 分K）"""
    import math
    if not b5 or len(b5) < 15:
        return None
    p = 2 if sym == 'NYF' else 0
    tick = 0.05 if sym == 'NYF' else 1.0
    price = float(b5[-1]['c'])
    if price <= 0:
        return None
    cur_sid = b5[-1]['sid']
    cur_night = bool(b5[-1].get('night'))

    b60 = _sh_resample(b5, 60)
    b30 = _sh_resample(b5, 30)
    b15 = _sh_resample(b5, 15)

    levels = []
    def add(val, name, family, weight):
        if val is None or (not math.isfinite(val)) or val <= 0:
            return
        if abs(val - price) / price > 0.06:
            return
        levels.append({'v': round(float(val), p), 'name': name, 'fam': family, 'w': float(weight)})

    # 依 session 分組
    sess_order = []
    sess_map = {}
    for b in b5:
        sid = b['sid']
        if sid not in sess_map:
            sess_map[sid] = {
                'sid': sid, 'night': bool(b.get('night')), 'td': b.get('td'),
                'o': float(b['o']), 'h': float(b['h']), 'l': float(b['l']), 'c': float(b['c']),
                'v': float(b['v']), 'pv': float(b['c']) * float(b['v']), 'bars': [b],
            }
            sess_order.append(sid)
        else:
            s = sess_map[sid]
            s['h'] = max(s['h'], float(b['h']))
            s['l'] = min(s['l'], float(b['l']))
            s['c'] = float(b['c'])
            s['v'] += float(b['v'])
            s['pv'] += float(b['c']) * float(b['v'])
            s['bars'].append(b)

    cur_s = sess_map[cur_sid]
    prev_s = sess_map[sess_order[-2]] if len(sess_order) >= 2 else None

    if sess_ref is None:
        if cur_night:
            sess_ref = prev_s['c'] if prev_s else cur_s['o']
        else:
            prev_days = [sess_map[sid] for sid in sess_order[:-1] if not sess_map[sid]['night']]
            sess_ref = prev_days[-1]['c'] if prev_days else (prev_s['c'] if prev_s else cur_s['o'])

    if sess_avg is None:
        sess_avg = (cur_s['pv'] / cur_s['v']) if cur_s['v'] > 0 else price
    if sess_avg_dir is None:
        sb = cur_s['bars']
        if len(sb) >= 6:
            v_tot = sum(float(x['v']) for x in sb[:-5])
            pv_tot = sum(float(x['c']) * float(x['v']) for x in sb[:-5])
            avg_prev = (pv_tot / v_tot) if v_tot > 0 else sess_avg
            diff = sess_avg - avg_prev
            sess_avg_dir = '上揚' if diff > price * 0.0001 else ('下彎' if diff < -price * 0.0001 else '走平')
        else:
            sess_avg_dir = '走平'

    # (1) 當盤江波圖
    D_sess = max(abs(cur_s['h'] - sess_ref), abs(sess_ref - cur_s['l']))
    sess_jb = None
    if D_sess > 0:
        sess_jb = {
            'ref': round(sess_ref, p), 'high': round(cur_s['h'], p), 'low': round(cur_s['l'], p), 'D': round(D_sess, p),
            'p1': round(sess_ref + D_sess, p), 'p05': round(sess_ref + 0.5 * D_sess, p),
            'm05': round(sess_ref - 0.5 * D_sess, p), 'm1': round(sess_ref - D_sess, p),
        }
        add(sess_ref + D_sess, '當盤江波 +1D', 'jiangbo', 3.0)
        add(sess_ref + 0.5 * D_sess, '當盤江波 +0.5D', 'jiangbo', 2.2)
        add(sess_ref - 0.5 * D_sess, '當盤江波 -0.5D', 'jiangbo', 2.2)
        add(sess_ref - D_sess, '當盤江波 -1D', 'jiangbo', 3.0)
    add(sess_ref, '當盤多空線', 'jiangbo', 2.0)
    add(sess_avg, '當盤日均線', 'ma', 2.0)

    # (2) 多週期江波圖（5日／10日／近月20交易日；ref＝區間開始前一日收盤）＋前盤／前日高低點
    daily = _sh_daily_from_5m(b5)
    if prev_s:
        add(prev_s['h'], '前盤高點', 'pivot', 2.5)
        add(prev_s['l'], '前盤低點', 'pivot', 2.5)
    if len(daily) >= 2:
        add(daily[-2]['h'], '前日高點', 'pivot', 2.5)
        add(daily[-2]['l'], '前日低點', 'pivot', 2.5)

    multi_jb = {}
    for n_days, lbl in ((5, '5日'), (10, '10日'), (20, '近月')):
        if len(daily) >= min(n_days, 3):
            win = daily[-n_days:]
            pref = daily[-(n_days + 1)]['c'] if len(daily) > n_days else win[0]['o']
            phi = max(d['h'] for d in win)
            plo = min(d['l'] for d in win)
            Dp = max(abs(phi - pref), abs(pref - plo))
            if Dp > 0:
                multi_jb[lbl] = {
                    'ref': round(pref, p), 'high': round(phi, p), 'low': round(plo, p), 'D': round(Dp, p),
                    'p1': round(pref + Dp, p), 'p05': round(pref + 0.5 * Dp, p),
                    'm05': round(pref - 0.5 * Dp, p), 'm1': round(pref - Dp, p),
                }
                add(pref + Dp, '%s江波 +1D' % lbl, 'jiangbo', 3.0)
                add(pref + 0.5 * Dp, '%s江波 +0.5D' % lbl, 'jiangbo', 2.0)
                add(pref - 0.5 * Dp, '%s江波 -0.5D' % lbl, 'jiangbo', 2.0)
                add(pref - Dp, '%s江波 -1D' % lbl, 'jiangbo', 3.0)

    # (3) 三尺度黃金切割（15分短波段／60分中波段／60分近月大波段 20~30交易日）
    golden_info = {}
    def add_golden(lbl, H, L, down, fam='golden', w_core=3.0, w_ext=2.0):
        rng = H - L
        if rng <= 0:
            return
        golden_info[lbl] = {'high': round(H, p), 'low': round(L, p), 'dir': '下跌段' if down else '上漲段'}
        if down:
            add(L + 0.382 * rng, '%s黃金 0.382' % lbl, fam, w_core - 0.5)
            add(L + 0.500 * rng, '%s黃金 0.5' % lbl, fam, w_core)
            add(L + 0.618 * rng, '%s黃金 0.618' % lbl, fam, w_core)
            add(L, '%s波段低點(1.0)' % lbl, fam, w_ext)
            add(L - 0.382 * rng, '%s黃金延伸 1.382' % lbl, fam, w_ext)
        else:
            add(H - 0.382 * rng, '%s黃金 0.382' % lbl, fam, w_core)
            add(H - 0.500 * rng, '%s黃金 0.5' % lbl, fam, w_core)
            add(H - 0.618 * rng, '%s黃金 0.618' % lbl, fam, w_core)
            add(H, '%s波段高點(1.0)' % lbl, fam, w_ext)
            add(H + 0.382 * rng, '%s黃金延伸 1.382' % lbl, fam, w_ext)

    sub15 = b15[-96:] if len(b15) >= 20 else b15
    if len(sub15) >= 10:
        hi15 = max(range(len(sub15)), key=lambda i: sub15[i]['h'])
        lo15 = min(range(len(sub15)), key=lambda i: sub15[i]['l'])
        if (sub15[hi15]['h'] - sub15[lo15]['l']) / price >= 0.008:
            add_golden('15分', sub15[hi15]['h'], sub15[lo15]['l'], lo15 > hi15, 'golden', 2.8, 1.8)

    sub60 = b60[-120:] if len(b60) >= 20 else b60
    if len(sub60) >= 10:
        hi60 = max(range(len(sub60)), key=lambda i: sub60[i]['h'])
        lo60 = min(range(len(sub60)), key=lambda i: sub60[i]['l'])
        if (sub60[hi60]['h'] - sub60[lo60]['l']) / price >= 0.012:
            add_golden('60分中波段', sub60[hi60]['h'], sub60[lo60]['l'], lo60 > hi60, 'golden', 3.0, 2.0)

    sub60_maj = b60[-450:]
    if len(sub60_maj) >= 30:
        lo_m = min(range(len(sub60_maj)), key=lambda i: sub60_maj[i]['l'])
        hi_m = max(range(len(sub60_maj)), key=lambda i: sub60_maj[i]['h'])
        hi_after_lo = max(x['h'] for x in sub60_maj[lo_m:])
        rng_up = hi_after_lo - sub60_maj[lo_m]['l']
        lo_after_hi = min(x['l'] for x in sub60_maj[hi_m:])
        rng_dn = sub60_maj[hi_m]['h'] - lo_after_hi
        if lo_m > hi_m and rng_up / price >= 0.035:
            add_golden('大波段(近月)', hi_after_lo, sub60_maj[lo_m]['l'], False, 'golden_major', 4.0, 2.5)
        elif hi_m > lo_m and rng_dn / price >= 0.035:
            add_golden('大波段(近月)', sub60_maj[hi_m]['h'], lo_after_hi, True, 'golden_major', 4.0, 2.5)
        elif rng_up >= rng_dn and rng_up / price >= 0.025:
            add_golden('大波段(近月)', hi_after_lo, sub60_maj[lo_m]['l'], False, 'golden_major', 4.0, 2.5)
        elif rng_dn / price >= 0.025:
            add_golden('大波段(近月)', sub60_maj[hi_m]['h'], lo_after_hi, True, 'golden_major', 4.0, 2.5)

    # v7.34 補充：另列「未回補轉倉價差」的近月連續黃金切割，僅供參考。
    # 測試加入計分後，開盤後 30 分鐘的逐盤回測報酬下降，因此不納入區間計分與劇本。
    # 網站歷史 K 棒會把轉倉缺口回補到舊合約；看盤軟體的近月連續圖常直接接上各合約實際成交價。
    # 微台與小台追蹤同一指數，但兩者轉倉時間可能不同，故微台優先參考小台近月連續。
    try:
        with _SH_HIST_LOCK:
            _ref_sym = sym
            _ref_bars = b5
            _ref_rolls = list((_SH_HIST.get('rolls') or {}).get(sym) or [])
            if sym == 'TMF':
                _mx = (_SH_HIST.get('data') or {}).get('MTX') or []
                if _mx and b5[-1]['t'] - _mx[0]['t'] > _sh_dt.timedelta(days=3):
                    _mx_cut_end = None
                    for _j in range(len(_mx) - 1, -1, -1):
                        if _mx[_j]['t'] <= b5[-1]['t']:
                            _mx_cut_end = _j
                            break
                    # 小台歷史可能比本商品的即時資料落後；只使用當下以前的資料。
                    if _mx_cut_end is not None and b5[-1]['t'] - _mx[_mx_cut_end]['t'] <= _sh_dt.timedelta(days=4):
                        _ref_sym = 'MTX'
                        _ref_bars = _mx[:_mx_cut_end + 1]
                        _ref_rolls = list((_SH_HIST.get('rolls') or {}).get('MTX') or [])
        if _ref_rolls and (sym in ('MTX', 'TMF', 'NYF')):
            # 只處理確實使用已轉倉資料的序列；合成／獨立傳入的資料不套用其他序列的轉倉紀錄。
            _start = _ref_bars[0]['t']
            if _ref_sym == sym:
                _stored = (_SH_HIST.get('data') or {}).get(sym) or []
                _match = False
                if _stored:
                    _probe = b5[0]
                    for _x in _stored:
                        if _x['t'] == _probe['t']:
                            _match = abs(float(_x['c']) - float(_probe['c'])) < 1e-6
                            break
                        if _x['t'] > _probe['t']:
                            break
            else:
                _match = True
            if _match:
                _raw = _fl_unadj_joined(_ref_bars[-5400:], _ref_rolls)
                _raw60 = _sh_resample(_raw, 60)[-450:]
                if len(_raw60) >= 30:
                    _lo = min(range(len(_raw60)), key=lambda i: _raw60[i]['l'])
                    _hi = max(range(len(_raw60)), key=lambda i: _raw60[i]['h'])
                    _L = float(_raw60[_lo]['l'])
                    _H0 = float(_raw60[_hi]['h'])
                    _cand = None
                    _upH = float(max(x['h'] for x in _raw60[_lo:]))
                    _dnL = float(min(x['l'] for x in _raw60[_hi:]))
                    if _lo > _hi and (_upH - _L) / price >= 0.025:
                        _cand = (_upH, _L, False)
                    elif _hi > _lo and (_H0 - _dnL) / price >= 0.025:
                        _cand = (_H0, _dnL, True)
                    elif (_upH - _L) >= (_H0 - _dnL) and (_upH - _L) / price >= 0.025:
                        _cand = (_upH, _L, False)
                    elif (_H0 - _dnL) / price >= 0.025:
                        _cand = (_H0, _dnL, True)
                    if _cand:
                        _H, _L2, _dn = _cand
                        _old = golden_info.get('大波段(近月)') or {}
                        if (abs(_H - float(_old.get('high') or 0)) > tick or
                                abs(_L2 - float(_old.get('low') or 0)) > tick):
                            _label = '小台近月連續大波段' if _ref_sym == 'MTX' else '近月連續大波段'
                            _R = _H - _L2
                            golden_info[_label] = {
                                'high': round(_H, p), 'low': round(_L2, p),
                                'dir': '下跌段' if _dn else '上漲段',
                                'source': _ref_sym, 'roll_adjusted': False,
                                'levels': {
                                    '0.382': round(_L2 + 0.382 * _R, p),
                                    '0.5': round(_L2 + 0.5 * _R, p),
                                    '0.618': round(_L2 + 0.618 * _R, p),
                                },
                            }
                            golden_info[_label]['reference_only'] = True
    except Exception:
        pass

    # (4) 前波轉折高低點（15分／60分，各取近 5 個）
    def find_pivots(bars_tf, left, right, max_n=5):
        ph, pl = [], []
        n = len(bars_tf)
        for i in range(left, n - right):
            h, l = bars_tf[i]['h'], bars_tf[i]['l']
            if all(h >= bars_tf[j]['h'] for j in range(i - left, i + right + 1)) and any(h > bars_tf[j]['h'] for j in range(i - left, i + right + 1)):
                ph.append(h)
            if all(l <= bars_tf[j]['l'] for j in range(i - left, i + right + 1)) and any(l < bars_tf[j]['l'] for j in range(i - left, i + right + 1)):
                pl.append(l)
        return ph[-max_n:], pl[-max_n:]

    ph15, pl15 = find_pivots(b15[-160:], 4, 4, 5)
    for v in ph15: add(v, '15分前波高點', 'pivot', 2.0)
    for v in pl15: add(v, '15分前波低點', 'pivot', 2.0)
    ph60, pl60 = find_pivots(b60[-160:], 3, 3, 5)
    for v in ph60: add(v, '60分前波高點', 'pivot', 3.0)
    for v in pl60: add(v, '60分前波低點', 'pivot', 3.0)

    # (5) 22T 布林（60/30/15/5分）
    bb_map = {}
    for tf_lbl, bars_tf, w_edge, w_mid in (
        ('60分', b60, 3.0, 2.0),
        ('30分', b30, 2.5, 1.5),
        ('15分', b15, 2.2, 1.5),
        ('5分', b5, 1.0, 0.8),
    ):
        bb = _sh_bb([x['c'] for x in bars_tf], n=22, k=2)
        if bb:
            bb_map[tf_lbl] = bb
            add(bb[0], '%s 22T上軌' % tf_lbl, 'bb', w_edge)
            add(bb[1], '%s 22T中軌' % tf_lbl, 'bb', w_mid)
            add(bb[2], '%s 22T下軌' % tf_lbl, 'bb', w_edge)

    # (6) 均線：60分 240T/120T、5分 240T
    c60 = [x['c'] for x in b60]
    ma240_60 = _sh_sma_last(c60, 240, 0)
    ma120_60 = _sh_sma_last(c60, 120, 0)
    ma240_dir, _, _ = _fl_slope5(c60, 240, look=5, thresh=0.01)
    add(ma240_60, '60分 240T', 'ma', 3.0)
    add(ma120_60, '60分 120T', 'ma', 2.5)
    c5 = [x['c'] for x in b5]
    ma240_5 = _sh_sma_last(c5, 240, 0)
    m5_dir, _, _ = _fl_slope5(c5, 240, look=5, thresh=0.01)
    add(ma240_5, '5分 240T', 'ma', 2.0 if m5_dir == '走平' else 1.5)

    # (7) 百點整數關卡（弱權重 0.5，僅做匯聚微調，不單獨成區）
    step = 1.0 if sym == 'NYF' else 100.0
    base_r = math.floor(price / step) * step
    for k in range(-20, 21):
        rv = base_r + k * step
        if rv > 0:
            add(rv, '整數關卡 %s' % (int(rv) if p == 0 else ('%.2f' % rv)), 'round', 0.5)

    # 上下方分開聚類，避免跨現價合併
    tol = max(price * 0.0018, 2.0 * tick)
    res_raw = sorted([x for x in levels if x['v'] > price + tick * 0.5], key=lambda x: x['v'])
    sup_raw = sorted([x for x in levels if x['v'] < price - tick * 0.5], key=lambda x: x['v'])

    def cluster_side(raw, side):
        clusters = []
        for lv in raw:
            if not clusters:
                clusters.append([lv])
                continue
            cur = clusters[-1]
            if lv['v'] - cur[-1]['v'] <= tol and (lv['v'] - cur[0]['v']) <= tol * 2.2:
                cur.append(lv)
            else:
                clusters.append([lv])
        zones = []
        for cl in clusters:
            non_round = [x for x in cl if x['fam'] != 'round']
            if not non_round:
                continue
            by_fam = {}
            for x in cl:
                by_fam.setdefault(x['fam'], []).append(x)
            fams = [f for f in by_fam if f != 'round']
            mults = (1.0, 0.5, 0.25, 0.15)
            w_sum = 0.0
            for fam, arr in by_fam.items():
                for idx, item in enumerate(sorted(arr, key=lambda z: -z['w'])):
                    w_sum += item['w'] * (mults[idx] if idx < len(mults) else 0.1)
            fam_bonus = (len(fams) - 1) * 1.8 if len(fams) >= 2 else 0.0
            raw_score = round(w_sum + fam_bonus, 1)
            lo = min(x['v'] for x in non_round)
            hi = max(x['v'] for x in non_round)
            tw = sum(x['w'] for x in non_round)
            mid = round(sum(x['v'] * x['w'] for x in non_round) / tw, p) if tw > 0 else round((lo + hi) / 2.0, p)
            dist_pct = abs(mid - price) / price * 100.0
            rank_score = round(raw_score / (1.0 + 0.18 * dist_pct), 2)
            # 去除完全相同的名稱與數值重複項
            seen = set()
            clean_lines = []
            for x in sorted(cl, key=lambda z: -z['w']):
                key = (x['name'], x['v'])
                if key in seen:
                    continue
                seen.add(key)
                clean_lines.append({'name': x['name'], 'value': x['v'], 'family': x['fam'], 'weight': x['w']})
            zones.append({
                'low': round(lo, p), 'high': round(hi, p), 'mid': mid,
                'score': raw_score, 'rank_score': rank_score,
                'families': len(fams), 'family_list': sorted(fams),
                'count': len(non_round), 'side': side,
                'dist': round(mid - price, p), 'dist_pct': round(dist_pct, 2),
                'lines': clean_lines,
            })
        zones.sort(key=lambda z: (-z['rank_score'], abs(z['dist'])))
        return zones

    res_all = cluster_side(res_raw, '壓力')
    sup_all = cluster_side(sup_raw, '支撐')
    res_top = res_all[:3]
    sup_top = sup_all[:3]

    # ── B. 方向判斷（偏多／偏空／盤整區間）＋ 趨勢盤 vs 盤整盤 ──
    bull_pts = 0
    bear_pts = 0
    reasons = []
    if ma240_dir == '翻揚':
        bull_pts += 2
        reasons.append('60分 240T 翻揚（波段偏多）')
    elif ma240_dir == '下彎':
        bear_pts += 2
        reasons.append('60分 240T 下彎（波段偏空）')
    else:
        reasons.append('60分 240T 走平（波段中性）')

    if price > sess_avg and sess_avg >= sess_ref:
        bull_pts += 2
        reasons.append('現價與日均線（%s）皆在多空線（%s）之上' % (_sh_fmt(sess_avg, p), _sh_fmt(sess_ref, p)))
    elif price < sess_avg and sess_avg <= sess_ref:
        bear_pts += 2
        reasons.append('現價與日均線（%s）皆在多空線（%s）之下' % (_sh_fmt(sess_avg, p), _sh_fmt(sess_ref, p)))
    elif price < sess_ref:
        bear_pts += 1
        reasons.append('現價位於多空線（%s）之下' % _sh_fmt(sess_ref, p))
    else:
        bull_pts += 1
        reasons.append('現價位於多空線（%s）之上' % _sh_fmt(sess_ref, p))

    bb15 = bb_map.get('15分')
    if bb15:
        if price > bb15[1]:
            bull_pts += 1
        elif price < bb15[1]:
            bear_pts += 1

    # 價格在最強壓力與最強支撐之間的位置（上／中／下三分之一）
    price_zone_pos = '中段（兩關之間）'
    R1 = res_top[0] if res_top else None
    S1 = sup_top[0] if sup_top else None
    if R1 and S1 and R1['low'] > S1['high']:
        pos_ratio = (price - S1['high']) / (R1['low'] - S1['high'])
        if pos_ratio >= 0.67:
            price_zone_pos = '上三分之一（逼近壓力區，不宜追多）'
            bear_pts += 1
        elif pos_ratio <= 0.33:
            price_zone_pos = '下三分之一（逼近支撐區，不宜殺空）'
            bull_pts += 1

    # 15分 上軌下壓 / 下軌撐起
    d15 = (fl_out.get('tf_detail') or {}).get('15') if isinstance(fl_out, dict) else None
    if d15 is None:
        d15 = _fl_tf_detail(b15, p, 15, b5[-1]['t'])
    upper_press = bool(d15 and d15.get('bb_up') is not None and d15['high'] >= d15['bb_up'] and d15['close'] < d15['bb_up'])
    lower_hold = bool(d15 and d15.get('bb_lo') is not None and d15['low'] <= d15['bb_lo'] and d15['close'] > d15['bb_lo'])
    if upper_press:
        bear_pts += 2
        reasons.append('15分剛收出「上軌下壓」（衝高收回上軌內）')
    if lower_hold:
        bull_pts += 2
        reasons.append('15分剛收出「下軌撐起」（殺低收回下軌內）')

    # 趨勢盤 vs 盤整盤（60分帶寬擴大＋價格貼軌＝趨勢盤，否則盤整盤）
    bw60 = _sh_bb_series_bw(c60, n=22)
    bw60_exp = bool(len(bw60) >= 6 and bw60[-6] > 0 and bw60[-1] > bw60[-6] * 1.05)
    bb60 = bb_map.get('60分')
    riding60 = False
    if bb60 and bb60[0] > bb60[2]:
        pb60 = (price - bb60[2]) / (bb60[0] - bb60[2])
        riding60 = (pb60 >= 0.85 or pb60 <= 0.15)
    regime = '趨勢盤' if (bw60_exp and riding60) else '盤整盤'

    if bear_pts >= bull_pts + 2:
        bias = '偏空'
    elif bull_pts >= bear_pts + 2:
        bias = '偏多'
    else:
        bias = '盤整區間'

    # ── 今日天地單劇本（主劇本＋次劇本＋不做條件）──
    stop_buf = round(max(price * 0.001, 4.0 * tick), p)
    def fmt_z(z):
        if not z:
            return '—'
        if z['low'] == z['high']:
            return _sh_fmt(z['mid'], p)
        return '%s～%s' % (_sh_fmt(z['low'], p), _sh_fmt(z['high'], p))

    def make_short_plan(is_main):
        if not R1:
            return None
        st = round(R1['high'] + stop_buf, p)
        tgt = S1
        tgt2 = sup_top[1] if len(sup_top) >= 2 else None
        sz = '逆勢小倉（約 1/3 倉，趨勢盤優先等回踩順勢）' if (regime == '趨勢盤' and bias == '偏多') else ('標準倉位' if is_main else '備案小倉（約 1/2 倉）')
        tgt_txt = ('預掛對向支撐區 %s 停利（空氣單）' % fmt_z(tgt)) if tgt else '先看 15分中軌，再看下軌'
        if tgt2:
            tgt_txt += '；續弱看次支撐 %s' % fmt_z(tgt2)
        return {
            'side': 'short',
            'label': '主劇本・高空天地單' if is_main else '次劇本・壓力區試空',
            'entry_low': R1['low'], 'entry_high': R1['high'], 'stop': st,
            'target_low': tgt['low'] if tgt else None, 'target_high': tgt['high'] if tgt else None,
            'size_note': sz,
            'text': '反彈到壓力區 %s 掛空，硬停損 %s，%s。（%s）' % (fmt_z(R1), _sh_fmt(st, p), tgt_txt, sz),
        }

    def make_long_plan(is_main):
        if not S1:
            return None
        st = round(S1['low'] - stop_buf, p)
        tgt = R1
        tgt2 = res_top[1] if len(res_top) >= 2 else None
        sz = '逆勢小倉（約 1/3 倉，趨勢盤優先等反彈順勢）' if (regime == '趨勢盤' and bias == '偏空') else ('標準倉位' if is_main else '備案小倉（約 1/2 倉）')
        tgt_txt = ('預掛對向壓力區 %s 停利（空氣單）' % fmt_z(tgt)) if tgt else '先看 15分中軌，再看上軌'
        if tgt2:
            tgt_txt += '；續強看次壓力 %s' % fmt_z(tgt2)
        return {
            'side': 'long',
            'label': '主劇本・低多天地單' if is_main else '次劇本・支撐區試多',
            'entry_low': S1['low'], 'entry_high': S1['high'], 'stop': st,
            'target_low': tgt['low'] if tgt else None, 'target_high': tgt['high'] if tgt else None,
            'size_note': sz,
            'text': '拉回到支撐區 %s 掛多，硬停損 %s，%s。（%s）' % (fmt_z(S1), _sh_fmt(st, p), tgt_txt, sz),
        }

    if bias == '偏空':
        main_plan, alt_plan = make_short_plan(True), make_long_plan(False)
    elif bias == '偏多':
        main_plan, alt_plan = make_long_plan(True), make_short_plan(False)
    else:
        # 盤整區間：離哪一側匯聚區較近就以該側為主劇本（或上軌下壓優先高空）
        prefer_short = upper_press or (R1 and S1 and abs(R1['mid'] - price) <= abs(price - S1['mid']))
        main_plan, alt_plan = (make_short_plan(True), make_long_plan(False)) if prefer_short else (make_long_plan(True), make_short_plan(False))

    no_trade = [
        '價格在壓力區與支撐區中間不打單（容易被雙向修理）。',
        '乖離過大不追高殺低，只等掛單價到才出手。',
        '一天一單就好，達標（例如 100 點或觸及對向停利區）即收工。',
        '連假前或方向不明確時，收盤前平倉不留倉。',
    ]
    if regime == '趨勢盤':
        no_trade.insert(0, '目前屬趨勢盤（60分開口擴大且貼軌），逆勢天地單減倉為 1/3 倉，優先順勢拉回／反彈進場。')

    headline = '%s（%s）｜%s' % (bias, regime, main_plan['text'] if main_plan else '等待關鍵匯聚區成形再出手。')

    return {
        'price': round(price, p),
        'tol': round(tol, p),
        'sess_ref': round(sess_ref, p),
        'sess_avg': round(sess_avg, p),
        'sess_avg_dir': sess_avg_dir,
        'resistance': res_top,
        'support': sup_top,
        'multi_jb': multi_jb,
        'golden': golden_info,
        'direction': {
            'bias': bias,
            'regime': regime,
            'reasons': reasons[:3],
            'price_zone_pos': price_zone_pos,
            'upper_press': upper_press,
            'lower_hold': lower_hold,
        },
        'script': {
            'headline': headline,
            'main': main_plan,
            'alt': alt_plan,
            'no_trade': no_trade,
        },
    }



@app.route('/api/futures-light', methods=['GET'])
def api_futures_light():
    """v7.25 唯讀 GET /api/futures-light：🚦 姍姊期貨多空燈（支援 ?symbol=MTX|TMF|NYF 與 ?asof=YYYY-MM-DD HH:MM）"""
    sym = _sh_norm_symbol(request.args.get('symbol', 'MTX'))
    if sym not in _SH_FUT:
        sym = 'MTX'
    refresh = request.args.get('refresh', '').strip() in ('1', 'true', 'yes')
    asof = (request.args.get('asof') or '').strip()
    try:
        # v7.29：冷啟動時若盤後快照已有此商品的多空燈，先直接顯示快照，不必等期交所歷史逐筆檔下載完成
        if (not refresh) and (not asof):
            ck0 = f'{sym}:{asof}'
            with _FL_LOCK:
                c0 = _FL_CACHE.get(ck0)
            if not (c0 and time.time() - c0[0] < _SH_FUT_TTL):
                snap0, snap0_ts, _ = _snap_try_load('futures-light-' + sym, mem_ts=c0[0] if c0 else 0.0)
                if snap0:
                    with _FL_LOCK:
                        _FL_CACHE[ck0] = (snap0_ts, snap0)
                    try:
                        _sh_ensure_hist(refresh=False)  # 背景先準備歷史資料，之後按重新計算可即時重算
                    except Exception:
                        pass
                    return jsonify(_clean_json(snap0))
        _sh_ensure_hist(refresh=refresh)
        with _SH_HIST_LOCK:
            have = bool(_SH_HIST['data'].get(sym))
            prog = {'stage': _SH_HIST['stage'], 'done': _SH_HIST['done'], 'total': _SH_HIST['total'],
                    'elapsed': int(time.time() - (_SH_HIST['t0'] or time.time())), 'error': _SH_HIST['error'],
                    'state': _SH_HIST['state']}
        if not have:
            if prog['state'] == 'error':
                return jsonify({'ok': False, 'state': 'error', 'symbol': sym, 'error': '期交所歷史資料載入失敗：' + (prog['error'] or '')})
            return jsonify(dict({'ok': True, 'state': 'running', 'symbol': sym, 'name': _SH_FUT[sym]}, **prog))

        ck = f'{sym}:{asof}'
        with _FL_LOCK:
            c = _FL_CACHE.get(ck)
        if (not refresh) and (not asof):
            snap, snap_ts, _ = _snap_try_load('futures-light-' + sym, mem_ts=c[0] if c else 0.0)
            if snap:
                with _FL_LOCK:
                    _FL_CACHE[ck] = (snap_ts, snap)
                return jsonify(_clean_json(snap))
        if c and (not refresh) and (time.time() - c[0] < _SH_FUT_TTL):
            return jsonify(_clean_json(c[1]))

        b5, notes, _ = _sh_futures_bars(sym)
        if asof:
            try:
                asof_dt = _sh_dt.datetime.strptime(asof, '%Y-%m-%d %H:%M') if ' ' in asof else _sh_dt.datetime.strptime(asof + ' 23:59', '%Y-%m-%d %H:%M')
            except Exception:
                return jsonify({'ok': False, 'error': 'asof 格式須為 YYYY-MM-DD 或 YYYY-MM-DD HH:MM'}), 400
            b5 = [b for b in b5 if b['t'] <= asof_dt]
        if len(b5) < 30:
            return jsonify({'ok': False, 'state': 'error', 'symbol': sym, 'error': '期貨分時資料不足（%d 根）' % len(b5)})

        res = _fl_compute(sym, b5, notes=notes)
        if not asof:
            _snap_save_live('futures-light-' + sym, res)
        with _FL_LOCK:
            _FL_CACHE[ck] = (time.time(), res)
        return jsonify(_clean_json(res))
    except Exception as ex:
        return jsonify({'ok': False, 'state': 'error', 'symbol': sym, 'error': '計算失敗：' + str(ex)}), 500



# ════════ v7.27：姍姊「日均線 vs 多空線」（唯讀 GET /api/futures-avgline；併入 🚦 姍姊期貨多空燈分頁，獨立一列）════════
# 姍的小台走勢圖看法：
#   多空線＝該盤參考價（平盤）：日盤＝前一交易日結算價；夜盤＝當日日盤結算價（與期交所 mis 即時報價 CRefPrice 相同）。
#   日均線＝該盤開盤以來的成交量加權平均價（VWAP）。
# 資料：當日／前一盤＝mis.taifex 1 分K（含成交量）；更早的盤＝期交所每日逐筆檔（逐筆價量，VWAP 精確）。全部在背景執行緒處理並快取。
_AV_LOCK = _sh_threading.Lock()
_AV = {'mis': {}, 'ticks': {}, 'settle': {}, 'jobs': {}, 'results': {}}
_AV_TTL_LIVE = 30
_AV_TTL_DONE = 600
_AV_DIR = _sh_os.path.join(_sh_tmp.gettempdir(), 'shan_avgline_v727')


def _av_f(x):
    try:
        v = float(str(x).replace(',', ''))
        return v
    except Exception:
        return None


def _av_third_wed(y, m):
    return _sh_third_wed(y, m)


def _av_front_month(d):
    """d 當天的近月合約（到期日＝該月第三個星期三；到期日當天仍為該月，隔天換月）"""
    y, m = d.year, d.month
    if d > _av_third_wed(y, m):
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return '%04d%02d' % (y, m)


def _av_mis_fetch(sym):
    """讀 mis.taifex 1 分K（沿用 v7.23 的 _sh_mis_1m），快取：交易中 30 秒、已收盤 10 分鐘"""
    now = time.time()
    with _AV_LOCK:
        c = _AV['mis'].get(sym)
    if c:
        ttl = _AV_TTL_LIVE if str((c[1] or {}).get('Info', {}).get('Status', '')) == '0' else _AV_TTL_DONE
        if now - c[0] < ttl:
            return c[1]
    d = _sh_mis_1m(sym)
    if d:
        with _AV_LOCK:
            _AV['mis'][sym] = (now, d)
        return d
    return c[1] if c else None


def _av_mis_bars(d):
    """mis 1 分K → [(結束時間, o, h, l, c, v)]；時間戳為該分鐘結束時間"""
    q = d.get('Quote') or {}
    cdate = str(q.get('CDate') or '')
    if len(cdate) != 8:
        return [], q
    base = _sh_dt.datetime.strptime(cdate, '%Y%m%d')
    out = []
    for row in d.get('Ticks') or []:
        try:
            t = str(row[0]).zfill(6)
            o, h, l, c, v = [float(x) for x in row[1:6]]
        except Exception:
            continue
        e = base + _sh_dt.timedelta(hours=int(t[:2]), minutes=int(t[2:4]))
        if int(t[:2]) < 8:
            e += _sh_dt.timedelta(days=1)
        out.append((e, o, h, l, c, v))
    out.sort(key=lambda x: x[0])
    return out, q


def _av_tick_file(datestr):
    """期交所每日逐筆檔（YYYY_MM_DD），記憶體＋磁碟快取"""
    with _AV_LOCK:
        if datestr in _AV['ticks']:
            return _AV['ticks'][datestr]
    fp = _sh_os.path.join(_AV_DIR, 'Daily_%s.zip' % datestr)
    content = None
    try:
        if _sh_os.path.exists(fp) and _sh_os.path.getsize(fp) > 10000:
            with open(fp, 'rb') as f:
                content = f.read()
    except Exception:
        content = None
    if not content:
        d = _sh_dt.datetime.strptime(datestr, '%Y_%m_%d').date()
        content = _sh_fetch_zip(d)
        if content:
            try:
                _sh_os.makedirs(_AV_DIR, exist_ok=True)
                with open(fp, 'wb') as f:
                    f.write(content)
            except Exception:
                pass
    with _AV_LOCK:
        if len(_AV['ticks']) > 6:
            _AV['ticks'].clear()
        _AV['ticks'][datestr] = content
    return content


def _av_next_weekday(d):
    d = d + _sh_dt.timedelta(days=1)
    while d.weekday() >= 5:
        d += _sh_dt.timedelta(days=1)
    return d


def _av_tick_bars(prod, kind, start_date):
    """從逐筆檔組出某一盤的 1 分K（含逐筆價×量，VWAP 精確）。
    kind='N'：start_date 15:00（0050期 17:00）起的夜盤，放在下一個平日的逐筆檔；kind='D'：start_date 的日盤。
    回傳 (bars, exact_pv, month, file_date)；bars=[(結束時間,o,h,l,c,v)]，exact_pv=[逐筆價×量累計用的每根 Σp·q]"""
    if kind == 'N':
        fdates = [_av_next_weekday(start_date)]
        # 假日前夜盤可能落在更後面的檔案，最多再找 3 天
        for _ in range(3):
            fdates.append(_av_next_weekday(fdates[-1]))
    else:
        fdates = [start_date]
    nh = 17 if prod == 'NYF' else 15
    for fd in fdates:
        content = _av_tick_file(fd.strftime('%Y_%m_%d'))
        if not content:
            continue
        try:
            z = _sh_zip.ZipFile(_sh_io.BytesIO(content))
        except Exception:
            continue
        names = [n for n in z.namelist() if n.lower().endswith('.csv')] or z.namelist()
        vol_by_m = {}
        rows = []
        sd = start_date.strftime('%Y%m%d')
        nd = (start_date + _sh_dt.timedelta(days=1)).strftime('%Y%m%d')
        with z.open(names[0]) as f:
            first = True
            for raw in f:
                if first:
                    first = False
                    continue
                p = raw.split(b',')
                if len(p) < 6 or p[1].strip().decode('ascii', 'ignore') != prod:
                    continue
                m = p[2].strip().decode('ascii', 'ignore')
                if len(m) != 6 or not m.isdigit():
                    continue
                d = p[0].strip().decode('ascii', 'ignore')
                t = p[3].strip().decode('ascii', 'ignore').zfill(6)
                if kind == 'N':
                    if not ((d == sd and t >= '150000') or (d == nd and t <= '050059') or (d > sd and d < nd)):
                        continue
                else:
                    if not (d == sd and '084500' <= t <= '134559'):
                        continue
                try:
                    px = float(p[4])
                    q = float(p[5]) / 2.0
                    ts = _sh_dt.datetime.strptime(d + t, '%Y%m%d%H%M%S')
                except Exception:
                    continue
                vol_by_m[m] = vol_by_m.get(m, 0.0) + q
                rows.append((ts, m, px, q))
        if not rows:
            continue
        month = max(vol_by_m, key=lambda k: vol_by_m[k])
        st = _sh_dt.datetime.combine(start_date, _sh_dt.time(nh if kind == 'N' else 8, 0 if kind == 'N' else 45))
        end = _sh_night_end(st) if kind == 'N' else st.replace(hour=13, minute=45)
        bars = {}
        for ts, m, px, q in rows:
            if m != month:
                continue
            key = ts.replace(second=0, microsecond=0) + _sh_dt.timedelta(minutes=1)
            if key > end:
                key = end
            if key <= st:
                key = st + _sh_dt.timedelta(minutes=1)
            x = bars.get(key)
            if x is None:
                bars[key] = [ts, ts, px, px, px, px, q, px * q]
            else:
                if ts < x[0]:
                    x[0] = ts
                    x[2] = px
                if ts >= x[1]:
                    x[1] = ts
                    x[5] = px
                x[3] = max(x[3], px)
                x[4] = min(x[4], px)
                x[6] += q
                x[7] += px * q
        out = []
        pv = []
        for k in sorted(bars):
            x = bars[k]
            out.append((k, x[2], x[3], x[4], x[5], x[6]))
            pv.append(x[7])
        return out, pv, month, fd.strftime('%Y_%m_%d')
    return [], [], None, None


def _av_settlements(prod, start, end):
    """期交所每日交易行情（一般時段結算價）：{(日期, 月份): 結算價}"""
    key = prod
    with _AV_LOCK:
        c = _AV['settle'].get(key)
    if c and time.time() - c[0] < 1800 and c[2] <= start and c[3] >= end:
        return c[1]
    out = dict(c[1]) if c else {}
    try:
        r = http_requests.post('https://www.taifex.com.tw/cht/3/futDataDown',
                               data={'down_type': '1', 'commodity_id': prod,
                                     'queryStartDate': start.strftime('%Y/%m/%d'), 'queryEndDate': end.strftime('%Y/%m/%d')},
                               headers=_SH_UA, timeout=25)
        txt = r.content.decode('big5', 'ignore')
        for line in txt.splitlines()[1:]:
            p = [x.strip() for x in line.split(',')]
            if len(p) < 18 or p[1] != prod or p[17] != '一般':
                continue
            m = p[2]
            if len(m) != 6 or not m.isdigit():
                continue
            s = _av_f(p[10])
            if s is None or s <= 0:
                continue
            out[(p[0].replace('/', ''), m)] = s
    except Exception:
        pass
    with _AV_LOCK:
        _AV['settle'][key] = (time.time(), out, start, end)
    return out


def _av_prev_settle(settle, month, day):
    """day（日盤日期）之前最近一個交易日的結算價"""
    ds = sorted(set(d for (d, m) in settle if m == month and d < day.strftime('%Y%m%d')))
    if not ds:
        return None, None
    return settle[(ds[-1], month)], ds[-1]


def _av_sessions_for(prod, asof):
    """決定要分析的兩個盤：最近的夜盤與最近的日盤（以 asof 為準），以及預設顯示哪一個"""
    nh = 17 if prod == 'NYF' else 15
    t = asof
    # 夜盤開始日：15:00 之後＝今天；否則往前找最近一個有夜盤的平日（週一凌晨→上週五）
    if t.hour >= nh:
        ns = t.date()
    else:
        ns = t.date() - _sh_dt.timedelta(days=1)
    while ns.weekday() >= 5:
        ns -= _sh_dt.timedelta(days=1)
    # 日盤日期
    if t.hour > 8 or (t.hour == 8 and t.minute >= 45):
        dd = t.date()
    else:
        dd = t.date() - _sh_dt.timedelta(days=1)
    while dd.weekday() >= 5:
        dd -= _sh_dt.timedelta(days=1)
    n_start = _sh_dt.datetime.combine(ns, _sh_dt.time(nh, 0))
    d_start = _sh_dt.datetime.combine(dd, _sh_dt.time(8, 45))
    default = 'N' if n_start > d_start else 'D'
    if t < n_start and t < d_start:
        default = 'N'
    return {'N': (ns, n_start), 'D': (dd, d_start)}, default


# ════════ v7.31：日均線 vs 多空線「依當盤數字」的實務操作說明 ════════
# 只改 explain／action 的文字內容，並新增 stretch／stretch_pct／buffer／plan 等欄位；
# 狀態判定、emoji、顏色、門檻與既有 JSON key 完全不變。

def _av_tick(prod):
    return 0.05 if prod == 'NYF' else 1.0


def _av_round_tick(x, tick):
    import math
    return math.floor(x / tick + 0.5) * tick


def _av_practical_text(S, prod, p):
    """依單一盤的實際數字產生 explain／action／plan。回傳要併入該盤 dict 的欄位。"""
    try:
        price = float(S['price']); avg = float(S['avg']); ref = float(S['ref'])
        hi = float(S['high']); lo = float(S['low'])
    except Exception:
        return {}
    nyf = (prod == 'NYF')
    unit = '元' if nyf else '點'
    tick = _av_tick(prod)
    dp = 2 if nyf else 0          # 價位小數
    dd = 2 if nyf else 1          # 差距小數

    def fp(x):
        return '{:,.{d}f}'.format(x, d=dp)

    def fa(x):   # 日均線：多一位小數
        return '{:,.{d}f}'.format(x, d=p + 1)

    def fd(x):   # 差距（絕對值）
        return '{:,.{d}f}'.format(abs(x), d=dd)

    def fs(x):   # 近 5 根變化：0050 期貨多一位小數，避免顯示成 0.00
        return '{:,.{d}f}'.format(abs(x), d=(3 if nyf else dd))

    def fb(x):   # 緩衝
        return '{:,.{d}f}'.format(x, d=(2 if nyf else 0))

    def ft(x):   # 依跳動點取整後的操作價位
        return fp(_av_round_tick(x, tick))

    st = S.get('state')
    closed = bool(S.get('closed'))
    adir = S.get('avg_dir') or '走平'
    adiff = S.get('avg_diff5')
    buf = _av_buffer_of(price, prod)
    stretch = abs(price - avg) / price * 100 if price else 0.0
    if stretch >= 0.6:
        stretch_tag = '乖離大'
    elif stretch >= 0.2:
        stretch_tag = '乖離正常'
    else:
        stretch_tag = '貼近日均線'
    gap = avg - ref
    gap_large = (abs(gap) / price * 100 >= 0.2) if price else False
    bear = st in ('bear_below', 'bear_control')
    bull = st in ('bull', 'bull_control')

    # ── 說明 ──
    pa = price - avg
    pos_pa = ('高 ' if pa > 0 else '低 ') + fd(pa) + ' ' + unit if abs(pa) >= tick / 2 else '幾乎相同'
    if abs(pa) < tick / 2:
        s_pa = '價格 %s 與日均線 %s 幾乎相同' % (fp(price), fa(avg))
    else:
        s_pa = '價格 %s 比日均線 %s %s' % (fp(price), fa(avg), pos_pa)
    if abs(gap) < tick / 2:
        s_ar = '日均線與多空線 %s 幾乎相同' % fp(ref)
    else:
        s_ar = '日均線比多空線 %s %s %s %s' % (fp(ref), '高' if gap > 0 else '低', fd(gap), unit)
    if adiff is None:
        s_dir = '日均線%s' % adir
    else:
        s_dir = '日均線%s（近 5 根 %s%s %s）' % (adir, '+' if adiff > 0 else ('-' if adiff < 0 else ''), fs(adiff), unit)
    s_hl = '本盤最高 %s（%s）、最低 %s（%s）' % (fp(hi), S.get('high_time') or '—', fp(lo), S.get('low_time') or '—')
    s_st = '乖離 %.2f%%，%s' % (stretch, stretch_tag)

    if bear:
        if stretch >= 0.6:
            strength = '空方強勢' if adir == '下彎' else '偏空且跌幅已拉開'
            strength += '；但乖離大，現在追空容易賣在低點，等反彈到日均線附近再看'
        elif stretch < 0.2:
            strength = '偏空但力道普通，價格貼近日均線，是多空抉擇點：站上日均線轉強，跌離日均線續弱'
        else:
            strength = '偏空，力道普通' + ('，日均線仍下彎，空方仍占上風' if adir == '下彎' else '')
    elif bull:
        if stretch >= 0.6:
            strength = '多方強勢' if adir == '翻揚' else '偏多且漲幅已拉開'
            strength += '；但乖離大，現在追多容易買在高點，等拉回到日均線附近再看'
        elif stretch < 0.2:
            strength = '偏多但力道普通，價格貼近日均線，是多空抉擇點：守住日均線續強，跌破日均線轉弱'
        else:
            strength = '偏多，力道普通' + ('，日均線仍翻揚，多方仍占上風' if adir == '翻揚' else '')
    elif st == 'warn':
        strength = '價格跌到多空線下、日均線還在多空線上，轉弱但空方尚未取得主導'
    else:
        strength = '價格還在多空線上、但跌到日均線下，短線買盤轉弱'
    state_txt = {
        'bear_below': '偏空：價格與日均線都在多空線下',
        'bear_control': '主導權轉空：日均線已下穿多空線',
        'bull': '盤中偏多：價格同時在多空線與日均線之上',
        'bull_control': '主導權轉多：日均線已上穿多空線',
        'warn': '警戒',
        'pullback': '多空線之上、日均線之下',
    }.get(st, S.get('state_name') or '')
    parts = [state_txt + '。', s_pa + '（' + s_st + '）；' + s_ar + '，' + s_dir + '。', s_hl + '。', strength + '。']
    lc = S.get('last_cross')
    if lc and lc.get('time'):
        parts.append('%s 日均線%s多空線，當時價格 %s。' % (
            lc.get('time'), '下穿' if lc.get('dir') == 'down' else '上穿', fp(float(lc.get('price') or 0))))
    explain = ''.join(parts)

    # ── 操作價位 ──
    z_lo = avg - buf
    z_hi = avg + buf
    plan = []
    if bear:
        if gap_large or ref <= avg:
            stop = avg + buf
            stop_why = '日均線上方 %s %s' % (fb(buf), unit)
        else:
            stop = ref + buf
            stop_why = '多空線上方 %s %s' % (fb(buf), unit)
        tgt1 = lo
        # 第二目標：以日均線到本盤低點的距離，從低點再往下量
        tgt2 = lo - max(avg - lo, 0)
        zone = '%s～%s' % (ft(z_lo), ft(avg))
        if closed:
            plan.append('下一盤偏空看待：反彈到日均線 %s 附近（%s）站不回，才考慮空單。' % (fa(avg), zone))
            plan.append('空單停損參考 %s（%s）；第一目標本盤低點 %s，跌破後看 %s。' % (ft(stop), stop_why, fp(tgt1), ft(tgt2)))
            plan.append('轉多條件：價格站回日均線 %s 且日均線翻揚，或收復多空線 %s。' % (fa(avg), fp(ref)))
            if stretch >= 0.6:
                plan.insert(0, '收盤時乖離大，下一盤開盤不追空。')
        else:
            if price > avg:
                plan.append('價格已在日均線 %s 上方，但日均線尚未翻揚，不算翻多；再跌回日均線下方才偏空。' % fa(avg))
            elif stretch >= 0.6:
                plan.append('不追空：價格已低於日均線 %s %s，等反彈到 %s 附近（日均線 %s）站不回、再度轉弱，才考慮空單。' % (fd(pa), unit, zone, fa(avg)))
            elif stretch < 0.2:
                plan.append('價格貼近日均線，先看方向：反彈不過日均線 %s（%s 附近轉弱）可考慮空單；站上並守住則不做空。' % (fa(avg), zone))
            else:
                plan.append('空單：等反彈到 %s 附近（日均線 %s）站不回、再度轉弱才進。' % (zone, fa(avg)))
            if price <= lo + buf:
                plan.append('空單停損 %s（%s）。價格已接近本盤低點 %s，第一目標看 %s（低點再往下量一段）。' % (ft(stop), stop_why, fp(lo), ft(tgt2)))
            else:
                plan.append('空單停損 %s（%s）；第一目標本盤低點 %s，跌破後看 %s。' % (ft(stop), stop_why, fp(tgt1), ft(tgt2)))
            plan.append('做多條件：價格站回日均線 %s 且日均線翻揚，或收復多空線 %s；兩者都沒有就不做多。' % (fa(avg), fp(ref)))
            plan.append('手上有多單：現在先出場或減碼，不要凹單。')
    elif bull:
        if gap_large or ref >= avg:
            stop = avg - buf
            stop_why = '日均線下方 %s %s' % (fb(buf), unit)
        else:
            stop = ref - buf
            stop_why = '多空線下方 %s %s' % (fb(buf), unit)
        tgt1 = hi
        tgt2 = hi + max(hi - avg, 0)
        zone = '%s～%s' % (ft(avg), ft(z_hi))
        if closed:
            plan.append('下一盤偏多看待：拉回到日均線 %s 附近（%s）守住，才考慮多單。' % (fa(avg), zone))
            plan.append('多單停損參考 %s（%s）；第一目標本盤高點 %s，突破後看 %s。' % (ft(stop), stop_why, fp(tgt1), ft(tgt2)))
            plan.append('轉空條件：價格跌破日均線 %s 且日均線下彎，或跌破多空線 %s。' % (fa(avg), fp(ref)))
            if stretch >= 0.6:
                plan.insert(0, '收盤時乖離大，下一盤開盤不追多。')
        else:
            if price < avg:
                plan.append('價格已在日均線 %s 下方，但日均線尚未下彎，不算翻空；重新站回日均線才偏多。' % fa(avg))
            elif stretch >= 0.6:
                plan.append('不追多：價格已高於日均線 %s %s，等拉回到 %s 附近（日均線 %s）守住、再度轉強，才考慮多單。' % (fd(pa), unit, zone, fa(avg)))
            elif stretch < 0.2:
                plan.append('價格貼近日均線，先看方向：拉回守住日均線 %s（%s 附近止穩）可考慮多單；跌破則不做多。' % (fa(avg), zone))
            else:
                plan.append('多單：等拉回到 %s 附近（日均線 %s）守住、再度轉強才進。' % (zone, fa(avg)))
            if price >= hi - buf:
                plan.append('多單停損 %s（%s）。價格已接近本盤高點 %s，第一目標看 %s（高點再往上量一段）。' % (ft(stop), stop_why, fp(hi), ft(tgt2)))
            else:
                plan.append('多單停損 %s（%s）；第一目標本盤高點 %s，突破後看 %s。' % (ft(stop), stop_why, fp(tgt1), ft(tgt2)))
            plan.append('放空條件：價格跌破日均線 %s 且日均線下彎；沒有就不放空。' % fa(avg))
            plan.append('手上有空單：現在先回補或減碼。')
    elif st == 'warn':
        if closed:
            plan.append('下一盤先不開新倉。')
        else:
            plan.append('不開新倉：價格在多空線 %s 之下，但日均線 %s 還在多空線之上。' % (fp(ref), fa(avg)))
        plan.append('轉強：價格站回多空線 %s 並守住，才重新評估做多。' % fp(ref))
        plan.append('轉空：日均線跌破多空線 %s（主導權轉空），反彈到日均線附近不過才考慮空單。' % fp(ref))
        plan.append('手上有多單：先減碼；若日均線也跌破多空線就出場。')
    else:  # pullback
        if closed:
            plan.append('下一盤先不追價。')
        else:
            plan.append('不追價：價格在日均線 %s 之下。' % fa(avg))
        plan.append('轉強：價格站回日均線 %s 並守住，才偏多，停損放日均線下方約 %s %s。' % (fa(avg), fb(buf), unit))
        plan.append('轉弱：價格跌破多空線 %s 就轉為警戒，不開新多單。' % fp(ref))
        plan.append('手上有多單：跌破多空線 %s 先減碼。' % fp(ref))

    if closed:
        head = '本盤已收盤：收盤 %s。下一盤參考：日均線 %s、多空線 %s 為多空分界。　' % (fp(price), fa(avg), fp(ref))
        action = head + '　'.join('%d. %s' % (i + 1, x) for i, x in enumerate(plan))
    else:
        action = '　'.join('%d. %s' % (i + 1, x) for i, x in enumerate(plan))
    return {
        'explain': explain, 'action': action, 'plan': plan,
        'stretch': stretch_tag, 'stretch_pct': round(stretch, 2),
        'buffer': round(buf, 2 if nyf else 0),
    }


def _av_buffer_of(price, prod):
    tick = _av_tick(prod)
    raw = max(abs(price) * 0.001, 3 * tick)
    b = _av_round_tick(raw, tick)
    return b if b >= tick else tick


def _av_analyze(bars, pv, ref, p, asof=None):
    """逐根計算日均線並判定姍的四種狀態"""
    if asof is not None:
        keep = [i for i, b in enumerate(bars) if b[0] <= asof]
        bars = [bars[i] for i in keep]
        pv = [pv[i] for i in keep] if pv else None
    if not bars or ref is None:
        return None
    cum_v = 0.0
    cum_pv = 0.0
    cum_c = 0.0
    series = []
    for i, (t, o, h, l, c, v) in enumerate(bars):
        cum_v += v
        cum_pv += (pv[i] if pv else c * v)
        cum_c += c
        if cum_v > 0:
            vw = cum_pv / cum_v
        else:
            vw = cum_c / (i + 1)
        series.append({'t': t, 'c': c, 'h': h, 'l': l, 'a': vw, 'v': v})
    n = len(series)
    no_vol = cum_v <= 0

    def slope(i):
        j = max(0, i - 5)
        if j == i:
            return '走平', 0.0
        d = series[i]['a'] - series[j]['a']
        th = max(abs(series[i]['a']) * 0.00002, 10 ** (-(p + 1)))
        return ('翻揚' if d > th else ('下彎' if d < -th else '走平')), d

    regime = None
    crosses = []
    states = []
    for i, s in enumerate(series):
        a = s['a']
        c = s['c']
        sd, _ = slope(i)
        if i > 0:
            pa = series[i - 1]['a']
            if pa >= ref and a < ref:
                regime = 'bear'
                crosses.append({'dir': 'down', 'i': i, 'time': s['t'].strftime('%m-%d %H:%M'), 'price': c, 'avg': a})
            elif pa < ref and a >= ref:
                regime = 'bull'
                crosses.append({'dir': 'up', 'i': i, 'time': s['t'].strftime('%m-%d %H:%M'), 'price': c, 'avg': a})
        if regime == 'bear' and c > a and sd == '翻揚' and i > crosses[-1]['i']:
            regime = None
            crosses.append({'dir': 'release_bear', 'i': i, 'time': s['t'].strftime('%m-%d %H:%M'), 'price': c, 'avg': a})
        elif regime == 'bull' and c < a and sd == '下彎' and i > crosses[-1]['i']:
            regime = None
            crosses.append({'dir': 'release_bull', 'i': i, 'time': s['t'].strftime('%m-%d %H:%M'), 'price': c, 'avg': a})
        if regime == 'bear':
            st = 'bear_control'
        elif regime == 'bull':
            st = 'bull_control'
        elif c >= ref and c >= a:
            st = 'bull'
        elif c < ref and a >= ref:
            st = 'warn'
        elif c < ref and a < ref:
            st = 'bear_below'
        else:
            st = 'pullback'
        states.append(st)
    last = series[-1]
    sd, sdiff = slope(n - 1)
    st = states[-1]
    hi = max(s['h'] for s in series)
    lo = min(s['l'] for s in series)
    hi_t = [s['t'] for s in series if s['h'] == hi][0]
    lo_t = [s['t'] for s in series if s['l'] == lo][0]
    real_cross = [x for x in crosses if x['dir'] in ('up', 'down')]
    last_cross = real_cross[-1] if real_cross else None
    after = None
    if last_cross:
        seg = series[last_cross['i']:]
        if last_cross['dir'] == 'down':
            m = min(seg, key=lambda s: s['l'])
            after = {'kind': 'low', 'price': m['l'], 'time': m['t'].strftime('%m-%d %H:%M'),
                     'from_cross': last_cross['price'] - m['l'], 'from_ref': ref - m['l']}
        else:
            m = max(seg, key=lambda s: s['h'])
            after = {'kind': 'high', 'price': m['h'], 'time': m['t'].strftime('%m-%d %H:%M'),
                     'from_cross': m['h'] - last_cross['price'], 'from_ref': m['h'] - ref}
    info = {
        'bull': ('🟢', '盤中偏多', 'bull', '價格同時在多空線與日均線之上，本盤買方的平均成本在獲利狀態。',
                 '偏多操作：回檔到日均線附近止穩可找買點，跌破日均線先減碼。'),
        'warn': ('🟡', '警戒', 'warn', '價格已跌到多空線之下，但日均線還在多空線之上：本盤進場的人平均還沒套牢，但已轉弱。',
                 '不開新多單；空手等日均線是否跟著穿下去。'),
        'bear_control': ('🔴', '主導權轉空', 'bear', '日均線已往下穿過多空線，本盤多數人成本在平盤之上，反彈容易遇到解套賣壓。',
                         '不做多；反彈到日均線站不回，是放空點。要等價格站回日均線、且日均線翻揚，才算解除。'),
        'bull_control': ('🟢', '主導權轉多', 'bull', '日均線已由下往上穿過多空線，本盤成本結構轉為多方。',
                         '偏多操作：回檔到日均線附近止穩可找買點；若價格跌破日均線且日均線下彎，才算解除。'),
        'bear_below': ('🔴', '偏空（價格與日均線都在多空線下）', 'bear', '價格與日均線都在多空線之下，本盤成本結構偏空。',
                       '不追多；等價格站回多空線或日均線再評估，反彈到日均線仍視為壓力。'),
        'pullback': ('🟡', '多空線之上、日均線之下', 'warn', '價格還在多空線之上，但已跌到日均線之下，短線買盤轉弱。',
                     '不追價；等站回日均線再偏多，若再跌破多空線就轉為警戒。'),
    }
    emo, name, color, expl, act = info[st]
    gap = last['a'] - ref
    approaching = ''
    if st in ('bull', 'warn') and 0 <= gap and sd == '下彎':
        approaching = '日均線在多空線上方 %.1f 點且持續下彎，若續跌可能往下穿過多空線。' % gap
    return {
        'state': st, 'emoji': emo, 'state_name': name, 'color': color, 'explain': expl, 'action': act,
        'approaching': approaching,
        'price': _sh_num(last['c'], p), 'ref': _sh_num(ref, p), 'avg': _sh_num(last['a'], p + 1),
        'avg_minus_ref': _sh_num(gap, p + 1), 'price_minus_ref': _sh_num(last['c'] - ref, p),
        'price_minus_avg': _sh_num(last['c'] - last['a'], p + 1),
        'avg_dir': sd, 'avg_diff5': _sh_num(sdiff, p + 1),
        'avg_method': ('開盤以來收盤價的累計平均（此盤無成交量資料）' if no_vol else
                       ('逐筆成交價×量的成交量加權平均（VWAP）' if pv else '1 分K 收盤價×成交量的成交量加權平均（VWAP 近似）')),
        'last_bar': last['t'].strftime('%Y-%m-%d %H:%M'),
        'bars': n,
        'high': _sh_num(hi, p), 'high_time': hi_t.strftime('%m-%d %H:%M'),
        'low': _sh_num(lo, p), 'low_time': lo_t.strftime('%m-%d %H:%M'),
        'crosses': [{k: (_sh_num(v, p + 1) if k == 'avg' else (_sh_num(v, p) if k == 'price' else v)) for k, v in x.items() if k != 'i'} for x in crosses],
        'last_cross': ({k: v for k, v in last_cross.items() if k != 'i'} if last_cross else None),
        'after_cross': after,
        'chart': [{'t': s['t'].strftime('%H:%M'), 'c': _sh_num(s['c'], p), 'a': _sh_num(s['a'], p + 1)} for s in series],
    }


def _av_build(prod, asof_s, session_req):
    p = 2 if prod == 'NYF' else 0
    now = _sh_now()
    asof = now
    if asof_s:
        if ' ' in asof_s:
            asof = _sh_dt.datetime.strptime(asof_s, '%Y-%m-%d %H:%M')
        elif session_req == 'N':
            # 只給日期＋夜盤：視為「交易日」當天清晨結束的夜盤（例：2026-12-22＝12/21 15:00 開始的夜盤）
            asof = _sh_dt.datetime.strptime(asof_s + ' 05:00', '%Y-%m-%d %H:%M')
        elif session_req == 'D':
            asof = _sh_dt.datetime.strptime(asof_s + ' 13:45', '%Y-%m-%d %H:%M')
        else:
            asof = _sh_dt.datetime.strptime(asof_s + ' 23:59', '%Y-%m-%d %H:%M')
    sess, default = _av_sessions_for(prod, asof)
    # mis 目前提供的盤
    with _SH_HIST_LOCK:
        hist = _SH_HIST['data'].get(prod) or []
        cm_hist = hist[-1]['month'] if hist else None
    months = []
    for m in (cm_hist, _av_front_month(asof.date())):
        if m and m not in months:
            months.append(m)
    mis = {}
    for kind, suf in (('N', 'M'), ('D', 'F')):
        for m in months:
            d = _av_mis_fetch('%s%s-%s' % (_SH_MIS_PREFIX[prod], _sh_month_code(m), suf))
            if d and (d.get('Ticks') or []):
                bars, q = _av_mis_bars(d)
                if bars:
                    mis[kind] = {'bars': bars, 'q': q, 'month': m}
                    break
    st_start = min(sess['N'][0], sess['D'][0]) - _sh_dt.timedelta(days=12)
    settle = None
    out_sessions = {}
    for kind in ('N', 'D'):
        sd, st = sess[kind]
        end = _sh_night_end(st) if kind == 'N' else st.replace(hour=13, minute=45)
        label = ('夜盤 %s 15:00～%s 05:00' % (sd.strftime('%m/%d'), (sd + _sh_dt.timedelta(days=1)).strftime('%m/%d'))) if kind == 'N' else ('日盤 %s 08:45～13:45' % sd.strftime('%m/%d'))
        if kind == 'N' and prod == 'NYF':
            label = label.replace('15:00', '17:00')
        info = {'kind': kind, 'label': label, 'start': st.strftime('%Y-%m-%d %H:%M')}
        bars = pv = None
        ref = None
        ref_src = ''
        month = None
        src = ''
        mb = mis.get(kind)
        if mb and mb['bars'][0][0].date() == sd:
            bars = mb['bars']
            month = mb['month']
            ref = _av_f((mb['q'] or {}).get('CRefPrice'))
            ref_src = '期交所即時報價參考價（CRefPrice，與看盤軟體平盤相同）'
            src = '期交所 mis 即時 1 分K'
            info['quote_high'] = _av_f(mb['q'].get('CHighPrice'))
            info['quote_low'] = _av_f(mb['q'].get('CLowPrice'))
            info['quote_last'] = _av_f(mb['q'].get('CLastPrice'))
        if bars is None:
            if st > now:
                info['error'] = '尚未開盤'
                out_sessions[kind] = info
                continue
            tb, tpv, month, fd = _av_tick_bars(prod, kind, sd)
            if not tb:
                info['error'] = '找不到這一盤的逐筆資料（期交所逐筆檔可能尚未公布）'
                out_sessions[kind] = info
                continue
            bars, pv = tb, tpv
            src = '期交所逐筆檔 Daily_%s' % fd
        if ref is None or ref <= 0:
            if settle is None:
                settle = _av_settlements(prod, st_start, max(now.date(), asof.date()))
            if kind == 'N':
                ref = settle.get((sd.strftime('%Y%m%d'), month))
                ref_src = '夜盤參考價＝%s 日盤結算價（期交所每日行情）' % sd.strftime('%m/%d')
            else:
                ref, pd_ = _av_prev_settle(settle, month, sd)
                ref_src = '日盤參考價＝前一交易日（%s）結算價（期交所每日行情）' % (pd_[4:6] + '/' + pd_[6:8] if pd_ else '—')
        if ref is None or ref <= 0:
            info['error'] = '查不到這一盤的參考價（多空線）'
            out_sessions[kind] = info
            continue
        cut = asof if (asof_s and asof < end) else None
        res = _av_analyze(bars, pv, ref, p, asof=cut)
        if not res:
            info['error'] = '這一盤在指定時間前沒有成交資料'
            out_sessions[kind] = info
            continue
        info.update(res)
        info.update({'ref_source': ref_src, 'source': src, 'contract': month, 'closed': now >= end,
                     'cut_at': cut.strftime('%Y-%m-%d %H:%M') if cut else None})
        try:  # v7.31：依當盤數字改寫說明與建議（只改文字，失敗時保留原文字）
            info.update(_av_practical_text(info, prod, p))
        except Exception:
            pass
        out_sessions[kind] = info
    pick = session_req if session_req in ('N', 'D') else default
    if out_sessions.get(pick, {}).get('error') and not session_req:
        other = 'D' if pick == 'N' else 'N'
        if not out_sessions.get(other, {}).get('error'):
            pick = other
    return {
        'ok': True, 'state': 'ready', 'version': 'v7.27', 'symbol': prod, 'name': _SH_FUT.get(prod, prod),
        'decimals': p, 'asof': asof_s or None, 'default_session': pick,
        'sessions': out_sessions,
        'generated_at': now.strftime('%Y-%m-%d %H:%M:%S'),
        'rule': '多空線＝該盤參考價（平盤）；日均線＝開盤以來成交量加權平均價。🟢 價在兩線之上＝盤中偏多，回檔日均線找買點；🟡 價跌破多空線、日均線仍在其上＝警戒，不開新多；🔴 日均線下穿多空線＝主導權轉空，反彈到日均線站不回是空點，價格站回日均線且日均線翻揚才解除；🟢 日均線由下往上穿過多空線＝主導權轉多。',
    }


def _av_job(key, prod, asof_s, session_req):
    try:
        res = _av_build(prod, asof_s, session_req)
        with _AV_LOCK:
            _AV['results'][key] = (time.time(), res)
            _AV['jobs'][key] = {'state': 'done'}
    except Exception as ex:
        with _AV_LOCK:
            _AV['jobs'][key] = {'state': 'error', 'error': str(ex), 't': time.time()}


@app.route('/api/futures-avgline', methods=['GET'])
def api_futures_avgline():
    """v7.27 唯讀 GET /api/futures-avgline：姍姊「日均線 vs 多空線」。?symbol=MTX|TMF|NYF；?session=night|day；?asof=YYYY-MM-DD HH:MM；?refresh=1"""
    prod = _sh_norm_symbol(request.args.get('symbol', 'MTX'))
    if prod not in _SH_FUT:
        prod = 'MTX'
    asof_s = (request.args.get('asof') or '').strip().replace('T', ' ')
    if asof_s:
        try:
            if ' ' in asof_s:
                _sh_dt.datetime.strptime(asof_s, '%Y-%m-%d %H:%M')
            else:
                _sh_dt.datetime.strptime(asof_s, '%Y-%m-%d')
        except Exception:
            return jsonify({'ok': False, 'state': 'error', 'error': 'asof 格式須為 YYYY-MM-DD 或 YYYY-MM-DD HH:MM'}), 400
    sreq = (request.args.get('session') or '').strip().lower()
    sreq = {'night': 'N', 'day': 'D', 'n': 'N', 'd': 'D'}.get(sreq, '')
    refresh = request.args.get('refresh', '').strip() in ('1', 'true', 'yes')
    key = '%s|%s|%s' % (prod, asof_s, sreq)
    with _AV_LOCK:
        c = _AV['results'].get(key)
        job = _AV['jobs'].get(key)
    if c and not refresh:
        age = time.time() - c[0]
        ttl = _AV_TTL_DONE if asof_s else _AV_TTL_LIVE
        if age < ttl:
            out = dict(c[1])
            out['cached'] = True
            return jsonify(_clean_json(out))
    running = bool(job and job.get('state') == 'running')
    if job and job.get('state') == 'error' and time.time() - job.get('t', 0) < 20 and not refresh:
        return jsonify({'ok': False, 'state': 'error', 'symbol': prod, 'error': '日均線計算失敗：' + job.get('error', '')})
    if not running:
        with _AV_LOCK:
            _AV['jobs'][key] = {'state': 'running', 't0': time.time()}
        _sh_threading.Thread(target=_av_job, args=(key, prod, asof_s, sreq), daemon=True).start()
    if c:
        out = dict(c[1])
        out['cached'] = True
        out['updating'] = True
        return jsonify(_clean_json(out))
    with _AV_LOCK:
        t0 = (_AV['jobs'].get(key) or {}).get('t0') or time.time()
    return jsonify({'ok': True, 'state': 'running', 'symbol': prod, 'stage': '讀取期交所 1 分K／逐筆資料…', 'elapsed': int(time.time() - t0)})


# ════════ v7.34：🔋 底量超頂量觀察名單（觀察名單，不是買訊；唯讀 GET /api/bottom-volume）════════
_BV_LOCK = _sh_threading.Lock()
_BV_CACHE = {}
_BV_JOB = {'running': False, 'state': 'idle', 'stage': '', 'done': 0, 'total': 0, 't0': 0.0, 'error': ''}
_BV_TTL = 1800
_BV_NOTE = '歷史回測：綠燈後用寶塔線出場平均 −0.58%；綠燈後固定抱 60 天 +3.28%；隨機進場抱 60 天 +3.91%；黃燈後再跌破底量 K 低點 15% 以上的誘多陷阱比例 22.4%。因此本欄僅供觀察，不是買訊。'


def _bv_dl(tickers):
    # 底量 K 需要前 120 個交易日，且最長觀察 60 天；既有 RS 掃描的 6 個月資料不足，改抓 1 年。
    raw = None
    for attempt in range(2):
        try:
            raw = yf.download(tickers, period='1y', auto_adjust=False, group_by='ticker',
                              progress=False, threads=4)
            if raw is not None and len(raw) > 0:
                return raw
        except Exception:
            pass
        if attempt == 0:
            time.sleep(1.0)
    return raw


def _bv_extract(raw, sym, asof=''):
    if raw is None or len(raw) == 0:
        return None
    df = raw
    if isinstance(raw.columns, pd.MultiIndex):
        if sym in raw.columns.get_level_values(0):
            df = raw[sym].copy()
        elif raw.columns.nlevels > 1 and sym in raw.columns.get_level_values(1):
            df = raw.xs(sym, axis=1, level=1).copy()
        else:
            return None
    cols = ['Open', 'High', 'Low', 'Close', 'Volume']
    if any(c not in df.columns for c in cols):
        return None
    x = df[cols].astype(float).copy()
    idx = pd.to_datetime(x.index)
    if getattr(idx, 'tz', None) is not None:
        idx = idx.tz_localize(None)
    x.index = idx.normalize()
    if asof:
        x = x[x.index <= pd.Timestamp(asof)]
    return x[~x.index.duplicated(keep='last')].sort_index()


def _bv_eval(code, df, name='', group='', asof=''):
    # 與 /workspace 回測相同：價格斷點（分割、減資）向後還原；量比用前 5 日均量，不含當天。
    import math
    if df is None or len(df) < 121:
        return None
    x = df[['Open', 'High', 'Low', 'Close', 'Volume']].astype(float).copy()
    if asof:
        x = x[x.index <= pd.Timestamp(asof)]
    x = x.replace([np.inf, -np.inf], np.nan).dropna()
    x = x[(x['Open'] > 0) & (x['High'] > 0) & (x['Low'] > 0) & (x['Close'] > 0) & (x['Volume'] > 0)]
    x = x.tail(300)
    n = len(x)
    if n < 121:
        return None
    o = x['Open'].tolist(); h = x['High'].tolist(); l = x['Low'].tolist()
    c = x['Close'].tolist(); v = x['Volume'].tolist()
    raw_c = list(c); raw_v = list(v)
    for i in range(n - 1, 0, -1):
        gap = o[i] / c[i - 1]
        if gap < 0.88 or gap > 1.12:
            for j in range(i):
                o[j] *= gap; h[j] *= gap; l[j] *= gap; c[j] *= gap
                v[j] /= gap
    dates = [pd.Timestamp(t).strftime('%Y-%m-%d') for t in x.index]
    active = None
    for t in range(120, n):
        if active is not None:
            age = t - active['b']
            if age > 60 or c[t] < active['low']:
                active = None
            elif active['state'] == 'yellow':
                v5 = sum(v[t - 5:t]) / 5.0
                if c[t] > active['crit'] and v5 > 0 and v[t] >= 1.5 * v5:
                    active['state'] = 'green'
                    active['green'] = t
                    active['green_vol_ratio'] = v[t] / v5
        a = t - 119
        mx = h[a]
        p = a
        for j in range(a + 1, t + 1):
            if h[j] >= mx:
                mx = h[j]
                p = j
        if p >= t or c[t] > mx * 0.75:
            continue
        tv = max(v[max(0, p - 5):min(t, p + 5) + 1])
        if tv > 0 and v[t] >= tv:
            # 一檔只保留最新一筆；新的底量 K 重新計算臨界價與 60 日期限。
            active = {'b': t, 'crit': h[t], 'low': l[t], 'topv': tv, 'peak': mx, 'p': p,
                      'bvol': v[t], 'state': 'yellow', 'green': None, 'green_vol_ratio': None}
    if active is None:
        return None
    A = active
    turns = [raw_c[j] * raw_v[j] for j in range(max(0, n - 20), n)]
    avg_turn = sum(turns) / len(turns)
    green = A['green']
    res = {
        'id': str(code), 'name': str(name or code), 'group': str(group or '其他'),
        'state': A['state'],
        'state_label': '🟢 突破' if A['state'] == 'green' else '🟡 底量過頂・等突破',
        'data_date': dates[-1], 'close': round(c[-1], 2),
        'critical': round(A['crit'], 2), 'bottom_low': round(A['low'], 2),
        'bottom_date': dates[A['b']], 'days_since': n - 1 - A['b'],
        'remaining_days': max(0, 60 - (n - 1 - A['b'])),
        'distance_points': round(c[-1] - A['crit'], 2),
        'distance_pct': round((c[-1] / A['crit'] - 1.0) * 100.0, 2),
        'top_volume': int(round(A['topv'])), 'bottom_volume': int(round(A['bvol'])),
        'volume_ratio': round(A['bvol'] / A['topv'], 2),
        'peak_date': dates[A['p']], 'peak': round(A['peak'], 2),
        'green_date': dates[green] if green is not None else None,
        'green_days_since': (n - 1 - green) if green is not None else None,
        'green_vol_ratio': round(A['green_vol_ratio'], 2) if A['green_vol_ratio'] is not None else None,
        'avg_turnover': int(round(avg_turn)),
        'low_liquidity': bool(avg_turn < 30_000_000),
        'above_line_without_volume': bool(A['state'] == 'yellow' and c[-1] > A['crit']),
        'watch_only': True,
    }
    if any(isinstance(z, float) and not math.isfinite(z) for z in res.values()):
        return None
    return res


def _bv_universe(refresh=False):
    try:
        u = _mv_universe(force=refresh) or {}
    except Exception:
        u = {}
    rows = u.get('rows') or []
    if rows:
        try:
            ind, _ = _ind_map(wait=8)
        except Exception:
            ind = {}
        ind = ind or {}
        codes, meta = {}, {}
        for r in rows:
            c = str(r.get('id') or '').strip()
            if not _mv_common(c) or c in codes:
                continue
            codes[c] = c + ('.TW' if str(r.get('market') or '上市').strip() == '上市' else '.TWO')
            meta[c] = (str(r.get('name') or c), _rs_resolve_theme(c, ind.get(c) or ''))
        if codes:
            return codes, meta, '上市櫃全市場普通股（不設成交值門檻）'
    codes, meta, info = _reb_discover_universe(force=refresh)
    return codes, meta, '既有跌深反彈掃描股池（全市場名單暫時無法取得，改用備援）'


def _bv_fallback(asof):
    with _BV_LOCK:
        c = _BV_CACHE.get(asof)
        if c and c.get('data'):
            return dict(c['data'])
    if not asof:
        try:
            d = _snap_read_disk('bottom-volume', max_age=7 * 86400)
            if d and isinstance(d.get('data'), dict) and d['data'].get('ok'):
                return _snap_tag_payload(d['data'], d.get('meta') or {'generated_at_tw': d['data'].get('generated_at', '')})
        except Exception:
            pass
    return None


def _bv_scan_job(refresh=False, asof=''):
    import gc
    t0 = time.time()
    st = _BV_JOB
    try:
        st['stage'] = '讀取上市櫃股票名單與官方收盤資料…'
        codes, meta, universe_note = _bv_universe(refresh)
        off = None if asof else _official_daily_ohlcv(force=refresh)
        tickers = list(codes.values())
        yf_to_code = {yf_t: c for c, yf_t in codes.items()}
        st['total'] = len(tickers)
        st['done'] = 0
        items = []
        scanned = 0
        date_counts = {}
        now = _sh_now()
        today = now.strftime('%Y-%m-%d')
        intraday = (now.hour * 60 + now.minute) < (13 * 60 + 40)
        batch = 60
        for k in range(0, len(tickers), batch):
            chunk = tickers[k:k + batch]
            st['stage'] = '分批讀取一年日線並計算底量超頂量…'
            raw = _bv_dl(chunk)
            for sym in chunk:
                code = yf_to_code[sym]
                try:
                    df = _bv_extract(raw, sym, asof=asof)
                    if df is None or len(df) == 0:
                        continue
                    if off and off.get('rows'):
                        df = _patch_df_with_official(df, code, off)
                    if asof:
                        df = df[df.index <= pd.Timestamp(asof)]
                    elif intraday:
                        # 盤中未收完的日 K 不確認黃燈、綠燈或失效。
                        df = df[df.index < pd.Timestamp(today)]
                    valid = df.dropna(subset=['Close'])
                    valid = valid[valid['Close'] > 0]
                    if len(valid) < 121:
                        continue
                    scanned += 1
                    dd = pd.Timestamp(valid.index[-1]).strftime('%Y-%m-%d')
                    date_counts[dd] = date_counts.get(dd, 0) + 1
                    nm, grp = meta.get(code, (code, '其他'))
                    item = _bv_eval(code, df, nm, grp, asof=asof)
                    if item:
                        items.append(item)
                except Exception:
                    continue
            del raw
            gc.collect()
            st['done'] = min(len(tickers), k + len(chunk))
        if scanned == 0:
            raise RuntimeError('目前無法取得足夠的個股日線資料')
        latest = max(date_counts, key=lambda d: (date_counts[d], d))
        items.sort(key=lambda r: (r['days_since'] if r['state'] == 'yellow' else r['green_days_since'], r['id']))
        res = {
            'ok': True, 'state': 'ready', 'watch_only': True,
            'label': '觀察名單，不是買訊', 'note': _BV_NOTE,
            'asof': asof or None, 'data_date': latest,
            'generated_at': _sh_now().strftime('%Y-%m-%d %H:%M'),
            'items': items,
            'stats': {'universe': len(tickers), 'scanned': scanned,
                      'missing': max(0, len(tickers) - scanned),
                      'yellow': sum(1 for r in items if r['state'] == 'yellow'),
                      'green': sum(1 for r in items if r['state'] == 'green'),
                      'universe_note': universe_note, 'elapsed_sec': round(time.time() - t0, 1)},
            'source': 'Yahoo Finance 一年日線＋證交所／櫃買中心官方收盤資料',
        }
        clean = _clean_json(res)
        with _BV_LOCK:
            _BV_CACHE[asof] = {'t': time.time(), 'data': clean}
            st.update({'running': False, 'state': 'ready', 'error': ''})
        if not asof:
            try:
                _snap_save_live('bottom-volume', clean)
            except Exception:
                pass
    except Exception as ex:
        with _BV_LOCK:
            st.update({'running': False, 'state': 'error', 'error': '底量超頂量掃描失敗：' + str(ex)})


@app.route('/api/bottom-volume', methods=['GET'])
def api_bottom_volume():
    # 唯讀觀察名單。可讀 bottom-volume 快照；舊快照沒有此項時改為獨立背景掃描。
    refresh = request.args.get('refresh', '0') == '1'
    asof = (request.args.get('asof') or '').strip()
    sync_mode = request.args.get('sync', '0') == '1'
    if asof:
        try:
            _sh_dt.datetime.strptime(asof, '%Y-%m-%d')
        except Exception:
            return jsonify({'ok': False, 'state': 'error', 'error': 'asof 格式須為 YYYY-MM-DD'}), 400
    now = time.time()
    with _BV_LOCK:
        running = bool(_BV_JOB['running'])
    if not refresh and not running:
        with _BV_LOCK:
            c0 = _BV_CACHE.get(asof)
        if not asof:
            try:
                snap, snap_ts, _ = _snap_try_load('bottom-volume', mem_ts=c0['t'] if c0 else 0.0, max_age=86400)
            except Exception:
                snap, snap_ts = None, 0.0
            if snap and isinstance(snap.get('items'), list):
                with _BV_LOCK:
                    _BV_CACHE[''] = {'t': snap_ts, 'data': snap}
                out = dict(snap); out['state'] = 'ready'
                return jsonify(_clean_json(out))
        if c0 and c0.get('data'):
            age = now - c0['t']
            # 盤後快照在 24 小時內可直接使用；自行計算的結果快取 30 分鐘。
            limit = 86400 if c0['data'].get('from_snapshot') else _BV_TTL
            if age < limit:
                out = dict(c0['data']); out['state'] = 'ready'
                return jsonify(_clean_json(out))
    with _BV_LOCK:
        if _BV_JOB['running'] and now - _BV_JOB['t0'] < 1200:
            if _BV_JOB.get('asof', '') == asof:
                return jsonify({'ok': True, 'state': 'running', 'stage': _BV_JOB['stage'],
                                'done': _BV_JOB['done'], 'total': _BV_JOB['total'],
                                'elapsed': int(now - _BV_JOB['t0'])})
            return jsonify({'ok': True, 'state': 'running', 'stage': '等待另一筆底量超頂量掃描完成…',
                            'done': 0, 'total': 0, 'elapsed': int(now - _BV_JOB['t0'])})
        failed = (_BV_JOB['state'] == 'error' and _BV_JOB.get('asof', '') == asof
                  and not _BV_JOB.get('err_served'))
        if failed:
            _BV_JOB['err_served'] = True
            fail_msg = _BV_JOB.get('error') or '掃描失敗'
    if failed:
        fb = _bv_fallback(asof)
        if fb:
            fb['state'] = 'ready'
            fb['warning'] = fail_msg + '；目前顯示上一次成功的資料。'
            return jsonify(_clean_json(fb))
        if not refresh:
            return jsonify({'ok': False, 'state': 'error', 'error': fail_msg})
    with _BV_LOCK:
        if _BV_JOB['running'] and time.time() - _BV_JOB['t0'] < 1200:
            return jsonify({'ok': True, 'state': 'running', 'stage': _BV_JOB['stage'],
                            'done': _BV_JOB['done'], 'total': _BV_JOB['total'],
                            'elapsed': int(time.time() - _BV_JOB['t0'])})
        _BV_JOB.update({'running': True, 'state': 'running', 'stage': '準備掃描底量超頂量…',
                        'done': 0, 'total': 0, 't0': time.time(), 'error': '',
                        'err_served': False, 'asof': asof})
    if sync_mode:
        _bv_scan_job(refresh, asof)
        fb = _bv_fallback(asof)
        if fb:
            if _BV_JOB['state'] == 'error':
                fb['warning'] = _BV_JOB['error'] + '；目前顯示上一次成功的資料。'
                _BV_JOB['err_served'] = True
            fb['state'] = 'ready'
            return jsonify(_clean_json(fb))
        _BV_JOB['err_served'] = True
        return jsonify({'ok': False, 'state': 'error', 'error': _BV_JOB.get('error') or '掃描失敗'})
    _sh_threading.Thread(target=_bv_scan_job, args=(refresh, asof), daemon=True).start()
    return jsonify({'ok': True, 'state': 'running', 'stage': _BV_JOB['stage'], 'done': 0, 'total': 0, 'elapsed': 0})


if __name__ == '__main__':
    app.run()
