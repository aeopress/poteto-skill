# poteto-skill 新技能與升級功能詳細使用指南

[回到中文 README](../README.zh-TW.md) | [English README](../README.md) | [互動選刀器（GitHub Pages）](https://aeopress.github.io/poteto-skill/)

這份指南專門說明 `poteto-skill` 近期新增與大幅升級的四項能力：

1. `/reframe` 升級版：軌道 A 五大教詞機制、8 大領域按需詞庫（共 309 組詞條）與軌道 B `Move 37` 護欄。
2. `/be-delusional` 升級版：薄測試前置閘門（characterization tests）與分支／`git worktree` 隔離機制。
3. `/poteto audit`（第 7 模式，兩層升級）：階段 1 唯讀位元組盤點、三分類主張篩子與 `A1` 至 `A6` 跨模型規則健檢；階段 2 按需加 `--ablate` 執行盲測 A/B/C 消融評測（`audit-ablation.md`）。
4. `explain-this`（選配附帶技能）：個人學習檔、三種深度檔位、原稿測驗與 SM-2 間隔複習迴路。

每項功能都附上實際呼叫指令、背後運作方式、適用場景、具體輸入輸出範例與防踩雷提醒，方便你在日常開發、寫作、研究與學習中直接套用。

## 零、安裝確認與共用操作規則

### 1. 確認四核心技能與選配技能都已就定位

`scripts/install.sh` 預設安裝 4 個核心技能（`poteto`、`be-delusional`、`sharpen`、`reframe`）至四個全域目錄（`~/.gemini/config/skills`、`~/.agents/skills`、`~/.claude/skills`、`~/.codex/skills`）。若要使用 `explain-this`，安裝時加上 `--with-explain-this` 或 `--all`：

```bash
cd poteto-skill

# 驗證全部 5 個技能、8 份領域詞庫與內部連結
python3 scripts/validate.py

# 僅安裝 4 個核心技能
./scripts/install.sh

# 一併安裝選配的 explain-this 學習技能
./scripts/install.sh --with-explain-this

# 檢查全部四個全域目錄的符號連結狀態
./scripts/install.sh --status
```

安裝完成後請開一個新對話，讓 Agent 載入最新的技能清單與觸發詞。

### 2. 共用預設行為

* **輸出跟隨輸入語言**：用中文提問就會以台灣繁體中文分析與改寫，同時保留精準英文術語，方便後續直接當作對 Agent 的指令。
* **預設停等確認**：`/reframe`、`/be-delusional` 等改寫模式產出分析與升級版 Prompt 後，會先停下來等你審查。只有在指令末尾明確加上 `--run` 或「直接執行」，才會連續往下跑（`/reframe` 軌道 B 未指定方案時仍會先停等你選案；`/be-delusional` 獨立分支／worktree 合併前也須核准）。
* **強制唯讀與停等模式**：`/poteto audit`（與 `restate`、`interview`）會忽略 `--run`，永遠先交付報告並等你挑選要執行的項目，絕不擅自改檔。
* **夠明確就直接裸跑（Fast exit）**：透過 `/poteto` 呼叫且未指定子模式時，若你的任務原本就具體、有邊界且可驗證，工具會用一句話放行，不會為了套流程而硬改。

### 3. 四項新能力速查選刀表

| 你現在卡在哪裡 | 該呼叫哪一個 | 預設是否停等 | 需要額外安裝或前置條件 |
| --- | --- | --- | --- |
| 說不出領域專詞、形容手感或症狀很模糊，或一開始就鎖死在直覺方案 | `/reframe <需求或草稿>` | 是（軌道 A 可加 `--run`；軌道 B 須先選案） | 核心預設已裝；8 大領域詞庫按需自動載入 |
| 想大幅加速或砍半老舊模組，但該模組測試稀少、怕改壞正式行為 | `/be-delusional <目標>` | 是（可加 `--run`；合併前仍停等） | 核心預設已裝；建議在 Git 倉庫內執行 |
| `AGENTS.md`、`CLAUDE.md`、`SKILL.md`、規格檔或系統提示詞越疊越肥、懷疑多餘文字反而拖累模型 | `/poteto audit [範圍]` 或 `/poteto audit --ablate` | 永遠停等（忽略 `--run`） | 核心預設已裝；階段 1 唯讀掃描，階段 2 需核准預算與淘汰門檻才跑消融 |
| 想真正讀懂論文、PDF、長文、PR Diff 或開源專案，且不想一週後忘光 | `/explain-this <檔案或路徑>` | 首次先做約 10 分鐘建檔訪談 | 需以 `--with-explain-this` 安裝；執行 SM-2 腳本需 Node 22.18+／23.6+（22.6–22.17 須加 `--experimental-strip-types`）或 Bun |

## 一、`/reframe` 升級版：詞彙解鎖、8 大領域按需詞庫與 `Move 37`

### 1. 什麼時候該用 `/reframe`

你只能要求 AI 做出你能想像並命名的東西。當你只會說「下拉選單怪怪的」「微調後模型變笨了」「影片人物轉頭就變臉」，模型往往只能猜一個平庸改法；當你能精準叫出 `hover intent`、`catastrophic forgetting` 或 `identity preservation`，模型就能直接調出對應的工程機制與驗證標準。

新版 `/reframe` 會先用一句話診斷你的卡點，再自動分流到三條路徑之一：

* **軌道 A（Vocabulary Unlock，詞彙解鎖）**：你缺乏該領域的專業術語、只描述了模糊的症狀或體感，或想知道專家怎麼稱呼與拆解這個問題。
* **軌道 B（Structural Move 37，結構破框）**：你一開頭就已經指定了某種具體解法（例如「幫報表加 Redis 快取」「做一個 40 個開關的權限設定頁」），需要退回本質問題比較三種結構截然不同的架構。
* **混合軌道（Combined）**：你既缺少術語，又先猜了一個站不太住腳的解法。工具會先給精簡術語表，再跑軌道 B 的三種架構比較。

### 2. 軌道 A 的五段運作機制

進入軌道 A 後，Agent 會先讀你提供的實際檔案、程式碼或原始描述，再依序產出五個區塊：

1. **步驟 0（多問題歧義拆解）**：若你的描述可能同時指向兩種以上的問題，先列出 2 至 3 種候選問題、各自的正式術語與可觀察的鑑別訊號，挑出最可能的一種再往下教詞。
2. **步驟 1（8 至 12 個依實作影響力排序的專家術語）**：不列空洞流行語，只挑真正會改變實作方式的機制名詞。每個術語固定交代四件事：一句白話定義、對應你原話或檔案中的哪一段、一個真實使用該機制的系統或論文案例（只有透過網頁工具實際開啟確認過的網址才會附上連結，避免編造 URL），以及有了這個詞之後下一步可以怎麼要求 Agent。
3. **步驟 2（2 至 3 個鄰近領域遷移與類比失效邊界）**：指出有哪些相鄰領域用不同名字解過同形狀的問題、什麼概念可以借用，以及**類比在哪裡會失效**（例如遊戲手感的 `hitstop` 不可照搬進高頻結帳流程）。
4. **步驟 3（1 至 3 個漏提盲點）**：點出你沒提到但在實作時容易翻車的關鍵細節。
5. **步驟 4（4 要素專家版 Prompt 重寫）**：挑出最關鍵的 3 至 5 個術語，寫成單一區塊、緊湊可驗收的 4 要素 Prompt，然後停下來等你確認。

### 3. 兩層漸進揭露的 8 大領域按需詞庫（共 309 組詞條）

為了不讓詞表塞爆核心提示詞，`/reframe` 透過 [INDEX.md](../skills/reframe/references/INDEX.md) 實作兩層漸進揭露：

* 只有任務明確落在以下 8 個領域時，Agent 才會依可觀察症狀讀取 **1 份**命中詞庫（僅當單一需求明確橫跨兩個列出領域，例如 K-12 教具加觸控手感、或數位人嘴形加語音對齊時，才允許最多讀 **2 份**），且不整份倒出，只挑對應你症狀的詞條。
* 若你的問題落在 8 個領域之外（例如冷鏈物流、餐飲動線、電影配樂、咖啡烘焙），Agent 會**零讀取**任何詞庫，直接依該領域知識動態產詞，完全不會被詞庫污染。

| 領域 | 詞條數 | 命中時機 | 代表術語範例 | 參考詞庫 |
| --- | --- | --- | --- | --- |
| UI/UX 與互動設計 | 40（另含 3 個遊戲手感鄰近詞） | 前端手感、動效、狀態連續性、HCI 認知、字體排版、無障礙、AI 介面 | `Hover intent`、`Hysteresis`、`Tabular-nums`、`Scroll anchoring`、`Interruptible animation` | [ui-ux-lexicon.md](../skills/reframe/references/ui-ux-lexicon.md) |
| 軟體工程與系統架構 | 41 | 後端架構、並行與分散式、型別設計、效能延遲、測試與重構 | `Linearizability`、`Transactional outbox`、`Fencing token`、`Parse, don't validate`、`Coordinated omission` | [swe-systems-lexicon.md](../skills/reframe/references/swe-systems-lexicon.md) |
| 寫作、論證與編輯技法 | 42 | 文章結構、開場推進、論證修辭、句法節奏、非虛構與敘事修改 | `Buried lede`、`Nut graf`、`Steelmanning`、`Given-new contract`、`Sentence-length cadence` | [writing-lexicon.md](../skills/reframe/references/writing-lexicon.md) |
| 學習科學與知識建構 | 36 | 成人自學、記憶留存、PKM 筆記系統、概念整合、研究查證 | `Retrieval practice`、`FSRS`、`Desirable difficulty`、`Threshold concepts`、`Collector's fallacy` | [learning-pkm-lexicon.md](../skills/reframe/references/learning-pkm-lexicon.md) |
| K-12 互動教學與評量補救 | 44 | 國小至高中互動網頁教材、教學影片、知識圖譜、考題與測後補救 | `Explorable explanations`、`CRA`、`Segmenting principle`、`Prerequisite dependency graph`、`Interpolated testing` | [k12-edtech-lexicon.md](../skills/reframe/references/k12-edtech-lexicon.md) |
| AI 繪圖、影片與數位人 | 37 | 生成式圖像光影與 ControlNet、AI 影片運鏡與連戲、唇形與 3DGS 數位人 | `Chiaroscuro`、`ControlNet conditioning`、`Temporal consistency`、`Camera grammar`、`Identity preservation` | [genai-media-avatar-lexicon.md](../skills/reframe/references/genai-media-avatar-lexicon.md) |
| LLM 後訓練與資料集工程 | 36 | SFT／LoRA／DPO／GRPO 微調、對齊與過度拒答校準、表徵工程、資料去重去污染 | `Catastrophic forgetting`、`Loss masking`、`RLVR / GRPO`、`Over-refusal`、`Alignment tax` | [llm-posttrain-data-lexicon.md](../skills/reframe/references/llm-posttrain-data-lexicon.md) |
| 語音與音訊 AI 研究 | 33 | TTS 語音合成、聲音複製、神經音訊編解碼、ASR 辨識、說話者分離與即時對話 | `Neural audio codec`、`RVQ`、`G2P`、`Time-to-First-Audio (TTFA)`、`Code-switching` | [speech-audio-lexicon.md](../skills/reframe/references/speech-audio-lexicon.md) |

### 4. `/reframe` 實戰範例

#### 範例 1-1：前端介面手感與跳動修復（軌道 A + `ui-ux-lexicon.md`）

**使用場景**：產品經理或全端工程師覺得頁面「用起來毛毛的」，但只描述得出體感，丟給 AI 改了三輪還是修不好。

**直接輸入**：

```text
/reframe 我們後台的下拉子選單滑鼠稍微斜著移就會關掉，即時報價的數字每次更新都在左右晃，而且圖片載入時整頁會往下跳。請幫我整理成給前端工程師的精準需求，檔案在 src/components/NavMenu.tsx 和 src/pages/Quotes.tsx。
```

**工具會怎麼回應（重點結構）**：

1. **自動分流與詞庫載入**：判定為軌道 A，透過 `INDEX.md` 只讀取 `ui-ux-lexicon.md`。
2. **歧義拆解**：將你的三個症狀明確分開為指標互動幾何（`Steering law` / `Hover intent`）、字體等寬排版（`Tabular-nums`）與動態版面穩定度（`Cumulative Layout Shift` / `Scroll anchoring`）。
3. **影響力排序術語**：依實作影響力排出 `Hover intent`、`Hysteresis`、`Tabular-nums`、`Interruptible animation`、`Pointer cancel` 等 8 至 12 個詞，逐一對應到 `NavMenu.tsx` 與 `Quotes.tsx` 的症狀，並寫明可交給 Agent 的實作要求。
4. **鄰近領域與失效邊界**：借用遊戲手感的 `Coyote time` 解釋移出選單後的短暫寬限延遲，同時明講不可把遊戲的 `Hitstop` 搬進高頻操作後台。
5. **盲點提醒**：點出你沒提到但容易遺漏的鍵盤 `Focus management` 與觸控裝置中斷時的 `pointercancel` 狀態回滾。
6. **單一區塊 4 要素 Prompt（節錄示意）**：

```text
針對 src/components/NavMenu.tsx 與 src/pages/Quotes.tsx 修復三項互動與版面缺陷：
1. 子選單加入 safe-triangle / hover intent 與 hysteresis 寬限延遲（開合採不同門檻），並處理 pointercancel 與鍵盤 focus management，確保斜向移動至子選單不誤關。
2. 報價數字套用 CSS `font-variant-numeric: tabular-nums`，消除數字更新時的水平寬度抖動。
3. 圖片容器補齊固定長寬比預留與 scroll anchoring，將載入期間 CLS 壓至 < 0.01。
實證要求：改完附上前後 Playwright 軌跡測試結果、CLS 實測數值與 60fps 錄影截圖；不更動既有 API 資料格式與子選單路由結構。
```

#### 範例 1-2：K-12 國中數學互動網頁與測後補救（軌道 A + `k12-edtech-lexicon.md`）

**使用場景**：教育科技團隊想改版國中代數單元，但只知道「學生看完影片還是不會寫應用題，想做得更互動」。

**直接輸入**：

```text
/reframe 我們在做國一「一元一次方程式」的互動教學網頁和 15 分鐘講解影片，學生看完都點頭說懂，但寫文字應用題還是整片錯，考完也不知道要回去補哪一段。請幫我升級成能交付開發與教研團隊的規格方向。
```

**工具會怎麼回應（重點結構）**：

* 只命中並讀取 `k12-edtech-lexicon.md`（不會誤讀面向成人自學的 `learning-pkm-lexicon.md`）。
* 帶出精準教研與互動術語並排序：`Concrete-Representational-Abstract (CRA)`（先操作天平虛擬教具再進符號）、`Segmenting principle`（把 15 分鐘拆成 3 至 6 分鐘單概念段落）、`Interpolated testing`（影片中每 2 至 3 分鐘插播檢核）、`Prerequisite dependency graph`（把應用題錯因回溯到分數或移項等先備節點）、`Worked-example fading`（示範題漸退法）與 `Near vs. Far transfer`（區分套公式與真實文字題遷移）。
* 借用軟體工程的相依圖與遊戲的新手教學曲線，同時指出類比失效點（遊戲可以靠反覆試錯過關，但國中代數若沒對照錯因容易固化迷思）。
* 最後產出可驗收的 4 要素改版規格並停等確認。

#### 範例 1-3：自架開源 LLM 微調變笨又亂拒答（軌道 A + `llm-posttrain-data-lexicon.md`）

**使用場景**：團隊拿內部客服與資安知識做 LoRA 微調後，發現模型格式變整齊了，但原本會寫的程式變差，還會拒絕回答正常的資安防禦提問。

**直接輸入**：

```text
/reframe 我們用 LoRA 微調自架開源模型做資安維運助手，調完 JSON 格式變準了，但原本的推理與寫腳本能力退步，而且問它怎麼檢查弱點時一直跳安全拒絕。我想重新規劃下一輪微調與評測流程。
```

**工具會怎麼回應（重點結構）**：

* 只讀取 `llm-posttrain-data-lexicon.md`。
* 拆解兩個獨立問題：通用能力退化（`Catastrophic forgetting` / `Alignment tax`）與良性邊界誤攔截（`Over-refusal / Exaggerated safety`）。
* 排序產出 `Loss masking (Completion-only loss)`、`Catastrophic forgetting`、`Over-refusal`、`Refusal calibration / Boundary tuning`、`Data deduplication`、`RLVR / GRPO` 等詞條，要求你用「通用能力基準 + 良性邊界 False-Refusal Rate（FRR）+ 真實有害集安全率」雙軸驗收，而不是只看 JSON 格式成功率。

#### 範例 1-4：破除「先加一層快取」的直覺方案（軌道 B：`Move 37`）

**使用場景**：你心裡已經先想到一個技術方案，但隱約覺得這可能只是在打補丁，想在寫程式前看有沒有更乾淨的架構。

**直接輸入**：

```text
/reframe 我們的月結營運報表查詢要跑 8 秒，幫我在 API 前面加一層 Redis 快取，TTL 設 5 分鐘。
```

**工具會怎麼回應（重點結構）**：

1. **自動分流**：你直接指定了「加 Redis 快取」這個解法，因此走軌道 B。
2. **重述真實問題**：你真正要的是「主管打開報表能在 1 秒內看到可信任的最新數字」，而非「多養一套快取叢集」。
3. **揭露隱藏假設**：假設報表只能在讀取當下即時掃描交易表計算；假設 5 分鐘過期後的瞬間流量不會觸發快取雪崩。
4. **三種結構架構比選**（各附核心做法、打破的假設、優勢、最大風險與 1 小時低成本驗證實驗）：
   * **Move 1（Direct）**：補齊複合索引並加 Redis TTL + single-flight。
   * **Move 2（Upstream / Elimination）**：在寫入或批次管線端維護增量預彙總表或 materialized view，直接消滅 8 秒查詢。
   * **Move 3（Move 37）**：將唯讀報表快照匯出成小型 DuckDB／SQLite 檔同步至邊緣或查詢節點，完全不吃主庫資源。
5. **誠實推薦護欄（`Rules for Move 37`）**：若你的資料量其實很小、補一個索引搭 materialized view 就能穩定壓進 150 毫秒，工具會直接建議走 Move 2，絕不為了炫技硬推 Move 37。

## 二、`/be-delusional` 升級版：薄測試閘門與 `git worktree` 隔離

### 1. 為什麼需要薄測試前置閘門與隔離護欄

`/be-delusional` 的核心是把「幫我整理一下」「稍微加速」這類保守需求，沿著**同一條主軸**（速度、精簡度、覆蓋率或嚴謹度）推高 10x 至 100x，並用硬性不變量與 `be empirical` 實證要求鎖死防作弊底線。

實務上最大的風險是：如果對一段沒有測試保護的老舊核心程式直接喊「砍掉 50% 程式碼」，模型很容易刪掉看不懂但線上客戶仍仰賴的邊界邏輯。第六輪升級在 `/be-delusional` 補齊了兩道硬護欄：

1. **薄測試前置閘門（Thin-test gate）**：進入程式碼庫先檢查現有測試覆蓋。若目標模組零測試或測試稀薄，**禁止直接進入激進刪減**，改寫出的 Prompt 會強制拆成兩階段：
   * **Phase 1**：先補 characterization tests 或 golden tests，把現有外部行為、邊界輸入與回傳格式鎖成基線。
   * **Phase 2**：在 Phase 1 測試全數通過且鎖定不可刪改斷言的前提下，才開始砍冗餘抽象與重寫。
2. **獨立分支或 `git worktree` 隔離**：凡屬大幅重構或 50%+ 刪減，預設在獨立分支或 `git worktree` 執行，跑完前後原始指標與完整測試輸出確認無迴歸後才合併回主分支。
3. **尺度錨點防僵化**：內建 `@poteto` 四句原話（100x faster、delete half the codebase、every past bug into a property test、prove implicit invariants）僅作量級校準而非死板配額，會依實際程式碼的真實改善空間抓合理且具野心的數字。

### 2. 什麼時候不要用 `/be-delusional`

遇到以下四種情況請跳過 `/be-delusional`：

* 例行機械式小改動（改錯字、換設定值、升相依小版號）。
* 其實是想加新功能（這會違反「同軸推高、零範圍膨脹」原則）。
* 本來就只需要最小保守修補的緊急止血單。
* 零測試的高風險正式環境路徑（例如直連銀行金流或正式庫寫入），除非先經過 Phase 1 離線隔離與 characterization tests 閘門。

### 3. `/be-delusional` 實戰範例

#### 範例 2-1：僅有 1 個 smoke test 的 1,500 行計費模組瘦身（觸發薄測試閘門 + worktree）

**使用場景**：老舊計費模組層層轉包、沒人敢動，原本測試只有 1 個基本 smoke test。

**直接輸入**：

```text
/be-delusional 幫我整理 src/billing/ 的舊計費模組，讓它比較好維護。
```

**工具會怎麼回應（重點結構）**：

1. 先快速檢查 `src/billing/` 行數與對應測試檔，發現覆蓋率嚴重不足。
2. 逐項交代：
   * **保守上限**：重命名幾個函式、補幾行註解，實際行數與複雜度幾乎不變。
   * **量級槓桿（Radical subtraction）**：將 `src/billing/` 總行數砍掉 50% 以上並消除冗餘抽象層。
   * **硬性不變量（含 Phase 1 閘門）**：所有公開介面、帳單四捨五入與稅率邊界行為 100% 不變；因目前測試薄弱，必須先在 Phase 1 補齊 characterization／golden tests 鎖住現行輸出，且 Phase 2 嚴禁刪除、skip 或放寬任何既有與新增斷言。
   * **實證門檻與誠實下限**：要求貼出前後行數、`git diff --stat`、完整測試數與原始執行 log；若因法規必填欄位導致無法砍到 50%，須逐項列出無法移除的具體業務邏輯作為誠實下限證明。
3. **產出的緊湊 Prompt（節錄示意）**：

```text
先在獨立 git worktree（分支 refactor/billing-slim）執行，禁止直接改動 main：
- Phase 1（薄測試閘門）：針對 src/billing/ 現行所有公開介面、折扣、稅率與異常邊界補齊 characterization / golden tests 並跑通，鎖定現有行為基線後才進下一階段。
- Phase 2（激進刪減）：在公開介面與全部測試 100% 通過（不准刪除、skip 或放寬任何斷言）的不變量下，刪除 50%+ 程式碼與冗餘轉包抽象。
- 實證要求（be empirical）：回報改動前後 src/billing/ 總行數、`git diff --stat`、未減少的測試總數與原始測試輸出；若實體業務規則限制無法達到 50%，列出無法再刪的具體邏輯作為誠實下限。全部實證通過後再等待核准合併。
```

#### 範例 2-2：覆蓋率充足的 12 分鐘 CI 測試套件加速（直接推進 10x）

**使用場景**：測試覆蓋率已經很高（例如 420 個測試、88% 覆蓋率），不需要多餘的補測前置步驟。

**直接輸入**：

```text
/be-delusional 目前 CI 整合測試要跑 12 分鐘，幫我加速一下。
```

**工具會怎麼回應（重點結構）**：

* 確認現有 420 個測試已具防線，直接走 **10x–100x leap**，把目標定在壓進 75 秒內（約 10 倍加速），逼出並行化、共用測試資料庫交易回滾或移除重複環境啟動，而不是微調單純快取。
* 硬性不變量鎖定「420 個測試與斷言總數不得減少、覆蓋率不降」。
* 誠實下限寫明：若第三方無法 mock 的外部沙盒 I/O 實測佔用固定 45 秒，須貼出 profiler 計時剖析證明上限，不可跳過測試造假。

#### 範例 2-3：非程式碼場景：Q3 產品提案瘦身與邏輯漏洞壓力測試

**使用場景**：簡報或策略提案寫了 24 頁，大家看完還是抓不到決策重點。

**直接輸入**：

```text
/be-delusional 幫我把 docs/q3-proposal.md 潤色得更有說服力。
```

**工具會怎麼回應（重點結構）**：

* 結合 **Radical subtraction** 與 **Exhaustive proof or counterexample**：
  * 目標：將字數砍半（50% 以下），同時保留全部核心結論、預算數字與時程承諾，零資料遺漏。
  * 壓力測試：站在審查主管立場，找出這份提案最致命的 5 個邏輯漏洞或未驗證假設，逐條附上原稿精確段落或行號出處（`prove empirically`）。

## 三、`/poteto audit`（第 7 模式）：唯讀規則健檢與 `--ablate` 盲測消融

### 1. 什麼時候該用 `/poteto audit` 與 `--ablate`

當一個專案經歷過好幾代模型（例如早期寫滿防呆指令的 `CLAUDE.md`、`AGENTS.md`、`.cursorrules`、內部架構／規格 Markdown 或本地 `skills/*/SKILL.md`），你會發現文字越堆越長、開始跟實際程式碼脫節，甚至反而拖慢或傷害模型表現。

`/poteto audit` 結合 `@poteto`「程式碼庫即記憶、文字須自證價值」心法與 `fable-5-2-prompt-audit` 唯讀紀律，拆成兩層按需載入，並嚴格遵守**全程停等確認（即使加了 `--run` 也不會自動改檔、刪檔或開跑燒錢消融）**：

* **階段 1（預設 `/poteto audit`，[audit.md](../skills/poteto/references/audit.md)）**：唯讀盤點所有面向代理的文字檔與位元組大小，用「三分類主張篩子」加上 `A1` 至 `A6` 跨模型規則逐行健檢，產出報告後停等核准。
* **階段 2（按需 `/poteto audit --ablate`，[audit-ablation.md](../skills/poteto/references/audit-ablation.md)）**：完成階段 1 清理後，若仍有「無法化約的判斷」或 `Needs a test` 規則／skill 拿不定主意該留或刪，再透過 A/B/C 三條件盲測消融與對話紀錄開啟率稽核，用客觀計分卡決定去留。

### 2. 階段 1：自動盤點範圍、三分類主張篩子與 `A1` 至 `A6`

執行階段 1 時會先盤點所有面向代理的文字檔並計算各檔與總計 **byte size（位元組大小）**，主動略過 `node_modules`、`.venv`、`dist`、`.git` 與測試夾具裡故意寫壞的提示詞範本，並將面向人類的公開產品文件（如公開 `README` 或使用者指南）與面向代理的內部規則明確區隔：

1. 專案規則檔：`AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`.cursorrules`、`.cursor/rules/`。
2. Agent 與技能檔：`skills/*/SKILL.md`、`.agents/`、`.claude/`、`.codex/`。
3. 面向代理的架構、規格與記憶文件：`MEMORY.md`、長期交接筆記與寫給代理看的內部架構／規格 Markdown。
4. 程式碼與 harness 提示詞：組合系統提示詞的函式、工具／MCP 描述，以及在對話迴圈中動態修改訊息或注入中繼資料的程式。

盤點完後，先把每一條主張過一次**三分類主張篩子**：

| 主張分類 | 判準 | 處置方式 |
| --- | --- | --- |
| 重述程式碼或型別（`Restates code or types`） | 重複描述檔案結構、函式簽名、schema 或程式裡已經寫清楚的邏輯 | 直接刪除（`delete`），避免程式改動後文件過期誤導模型 |
| 可機械化強制執行（`Mechanically enforceable`） | 可以轉成 linter、編譯器檢查、強型別 API、CI 閘門或單元測試的約束 | 先把規則移進程式碼／CI，再刪除散文（`promote`） |
| 無法化約的判斷（`Irreducible judgment call`） | 自動化抓不到的品味、工作流確認閘門或架構權衡 | 只有在足夠精簡時才列為保留候選；爭議項目送入階段 2 `--ablate` 實證 |

接著逐檔核對六條跨模型審查規則（`A1` 至 `A6`）：

| 規則編號 | 檢查項目 | 建議動作 | 明確不該誤判的例外（Do not flag） |
| --- | --- | --- | --- |
| `A1` | 該升格進程式碼、型別、Lint 或 CI 的重複文字規則（格式、命名、禁用 import、硬性不變量） | `promote` | 寫作品味、語氣風格或人類工作流偏好 |
| `A2` | 沒有範圍、理由或例外的絕對禁令（`NEVER`／`ALWAYS`）與過期事件補丁 | `rewrite` / `remove` | 高風險或不可逆操作的確認閘門，或已寫明適用範圍與理由的規則 |
| `A3` | 過時的防禦性微管理（逐字步數限制、寫死句字數上限、提示詞內手動配 token 預算、「少思考」指令） | `remove` / `test` | 明確的受眾、語氣或輸出格式需求 |
| `A4` | 無條件強迫每一步或每個檔案都派子代理的全面委派規則 | `test` / `remove` | 專職編排器技能（標記為 `test` 而非直接刪除），或用來「限制」濫派子代理的規則 |
| `A5` | 破壞 Prompt Cache 的 harness 寫法（每回合把變動時間戳塞進 system prompt、執行中動態增刪工具、原地修改歷史訊息） | `rewrite` | 純附加（append-only）的對話歷史或明確的上下文壓縮 |
| `A6` | 跨設定檔互相矛盾的規則、重述程式碼／型別的死文字，或塞滿長篇故事導致膨脹的 `SKILL.md` | `dedupe` / `remove` | 正常的精簡操作指引 |

### 3. 階段 2：`/poteto audit --ablate` 盲測消融評測（按需載入）

只有當你明確輸入 `--ablate`，或在階段 1 結束後點頭要驗證 `Needs a test` 候選規則時，Agent 才會讀取 [audit-ablation.md](../skills/poteto/references/audit-ablation.md)。全程設有兩道強制停等閘門：

1. **前置整理**：先確認階段 1 的「重述程式碼」與「可進 lint／型別」項目已移除或隔離，不浪費消融成本去測本來就該進 CI 的規則。
2. **Gate 1（設計與成本停等）**：開跑前先交出完整實驗計畫並等你核准：
   * 挑出 1 至 2 個專案內具代表性的真實任務，配好客觀評分標準與自動化探測／壓力測試。
   * **開跑前預先登記淘汰門檻**（例如：「較大文字組的中位數若沒有高出較小組至少 2 分，就捨棄較大文字組」），禁止看完成績後臨時放寬標準。
   * 規劃在只差受測文字的乾淨 commit 或獨立 `git worktree` 上，對三個條件各跑 **3 次全新隔離複本**（共 9 至 18 次執行）：**A**（完整現行規則／skill／規格）、**B**（僅領域指示）、**C**（最小根目錄指示，0 skill／額外文件），並事先列出預估耗時與 token 費用。
3. **執行、開啟率稽核與盲測評分**：核准後於隔離環境執行，先稽核每次對話紀錄（確認哪些檔案真的被打開、哪些從未被開啟、有無條件洩漏），再把所有 diff 與建置產物的分支名、SHA 與註記剝除，交由**獨立評審模型加上自動化探測測試**盲測給分。
4. **Gate 2（計分卡與刪除停等）**：交付 A/B/C 中位數計分卡、零開啟檔案清單、多餘文字在哪裡反而傷分或加分的實證案例，以及未通過預先登記門檻的刪除清單與「將反覆失敗模式轉為測試／lint、而非新散文」的建議，等你確認才動手刪檔。

### 4. `/poteto audit` 實戰範例

#### 範例 3-1：階段 1 健檢累積半年的專案規則檔與規格文件

**使用場景**：每次開新任務 Agent 都變得綁手綁腳，或者不同設定檔與架構 Markdown 開始跟程式碼打架。

**直接輸入**：

```text
/poteto audit 幫我健檢這個專案的 AGENTS.md、CLAUDE.md、docs/architecture-agent.md 和 .claude/skills/ 底下的規則檔。
```

**工具交付的四段式唯讀報告（示意）**：

```markdown
### Inventory & Summary
| File | Bytes | Restates Code | Mechanically Enforceable | Irreducible Judgment |
| --- | --- | --- | --- | --- |
| `AGENTS.md` | 4,820 | 3 | 2 | 2 |
| `CLAUDE.md` | 3,140 | 1 | 3 | 1 |
| `docs/architecture-agent.md` | 9,650 | 8 | 0 | 1 |
| `.claude/skills/writer/SKILL.md` | 2,410 | 0 | 0 | 2 |
| `.claude/skills/api-patterns/SKILL.md` | 5,120 | 0 | 0 | 4 |
| `.claude/skills/deploy-check/SKILL.md` | 1,160 | 0 | 0 | 2 |
總上下文稅：26,300 bytes（共 6 份已審查檔案）；A1 (5)、A2 (1)、A3 (1)、A6 (9)；A4、A5 為 0。

### Findings（依成本與風險排序）
1. `docs/architecture-agent.md:1-140`（引用：逐檔列舉 `src/` 目錄樹與 TypeScript interface 欄位）
   - 分類與規則：Restates code or types / `A6`
   - 動作：`remove`
   - 建議：與現行型別重複且已有 3 個欄位過期，直接刪除整段重述。

2. `CLAUDE.md:14`（引用：「禁止使用 console.log，且所有函式必須寫滿 JSDoc」）
   - 分類與規則：Mechanically enforceable / `A1`
   - 動作：`promote`
   - 建議：改由 ESLint `no-console` 與 `jsdoc/require-jsdoc` 在 CI 強制檢查，從 `CLAUDE.md` 刪除本行。

3. `AGENTS.md:27`（引用：「NEVER touch migration files.」）
   - 分類與規則：Irreducible judgment / `A2`（缺範圍與理由）
   - 動作：`rewrite`
   - 建議：改寫為「不可修改已套用至 production 的既有 migration；新增欄位請透過 `npm run db:migrate:new` 建立新檔。」

4. `.claude/skills/writer/SKILL.md:41`（引用：「每句嚴格限制在 18 字以內，且回覆總字數不得超過 450 token」）
   - 分類與規則：`A3`（舊模型機械字數與 token 微管理）
   - 動作：`remove`
   - 建議：改為描述目標讀者與簡潔語氣需求，移除機械字數限制。

### Needs a test（階段 2 消融候選）
5. `.claude/skills/api-patterns/SKILL.md`（5,120 bytes）：無法自動轉成 lint，建議完成上述清理後以 `/poteto audit --ablate` 驗證它是否真的比 0 skill 表現更好。

### Clean & Skipped surfaces
- Clean：`.claude/skills/deploy-check/SKILL.md`（0 問題）
- Out of scope（人類產品文件）：`README.md`
- Skipped：`tests/fixtures/bad-prompt.md`（刻意保留的壞範例測試夾具）

目前未修改任何檔案。請回覆要套用哪些編號（例如「套用 1 至 4」），以及是否要在清理後跑階段 2 `--ablate`。
```

#### 範例 3-2：抓出 AI Agent 程式碼裡的 Prompt Cache 殺手（`A5`）

**使用場景**：自建 Agent 服務的 API 帳單居高不下，懷疑 Prompt Cache 命中率偏低。

**直接輸入**：

```text
/poteto audit 檢查 src/agent/promptBuilder.ts 與 src/agent/loop.ts 有沒有破壞 Prompt Cache 或過時的系統提示寫法。
```

**工具會怎麼回應**：

* 逐行檢查 `promptBuilder.ts` 與 `loop.ts`，若發現系統提示詞開頭每次請求都寫入 `Current timestamp: ${new Date().toISOString()}`，或在迴圈中途依條件增刪 MCP tools 清單，會標註為 `A5`（`rewrite`），附上 `file:line` 與修正方案（將變動時間資訊移到最新 user message，並固定工具定義順序），同樣停下來等你核准才動手改程式。

#### 範例 3-3：用 `--ablate` 盲測驗證 6 份內部 Skill 到底該留還是刪（階段 2）

**使用場景**：團隊累積了 6 份合計 28 KB 的內部開發 Skill 與規格文件，工程師爭論到底有沒有幫到忙，卻沒人敢刪。

**直接輸入**：

```text
/poteto audit --ablate 幫我們實證評估目前 .claude/skills/ 與 docs/agent-specs/ 裡剩下的規則值不值得留著。
```

**工具的兩段停等與交付流程**：

1. **Gate 1（先交計畫與預估成本，不直接開跑）**：先為每個擬評估的候選技能配對所屬觸發域的真實任務（例如用計費 webhook 與狀態機任務測 2 份後端技能，另確認其餘 4 份非後端技能在本批標記為「不屬本批觸發域、不得僅因未開啟刪除」），預先登記淘汰門檻為「較大文字組 3 次複本中位數須比精簡組高出 ≥ 2 分（滿分 20）且必要契約探針零退化」，並列明在獨立環境變數（隔離全域 `$HOME` 技能）下跑 A／B／C 三組與 Pre-Flight 預檢的總次數及成本，等你點頭才開跑。
2. **Gate 2（交付四態曝光計分卡，不自動刪檔）**：回報四態開檔率（`not_exposed` / `exposed_metadata` / `opened` / `untriggered_by_task`）與盲測分數，例如「後端觸發域內，條件 B 中位數 18.0 分、條件 C 17.5 分、條件 A 掉到 15.0 分，其中一份過期認證說明在 2 次複本誤導 middleware 寫法；4 份非後端技能屬 `untriggered_by_task` 判為未定保留」。最後只將實測失敗的該份過期說明列入建議移除清單，並把誤寫認證的失敗模式提案轉成整合測試，等你核准才執行修改。

## 四、`explain-this`（選配技能）：真正讀懂、原稿測驗與 SM-2 間隔複習

### 1. 與一般「幫我總結」的差別

如果你只需要 30 秒看個大概（TL;DR），請直接問模型，不要用 `explain-this`。`explain-this` 的設計前提是「理解才是瓶頸，資訊不是」。它把閱讀論文、PDF、長文、PR Diff 或整個程式碼庫，變成一套可追蹤的學習與留存系統：

* 根據你個人的背景與學習偏好客製化解釋，跳過你本來就會的東西，並用你熟悉的領域打比方。
* 透過從**原始材料**（不是剛寫的解釋）產出的理解測驗，戳破「看得很順、其實沒懂」的能力錯覺。
* 透過 SM-2 間隔複習與跨材料弱點追蹤，把短期看懂變成幾個月後仍能調用的能力。

### 2. 本地個人狀態檔結構（跨平台共用且不隨更新遺失）

所有個人資料都存放在 `$EXPLAIN_THIS_HOME`（預設 `~/.explain-this/`），不會寫進技能安裝目錄：

```text
~/.explain-this/
├── LEARNER.md             # 你的個人學習檔（約 150 行以內，你完全擁有並可直接手動編輯）
└── memory/
    ├── cards.jsonl        # SM-2 間隔複習卡片（每份材料約上限 5 張，區間超過約 120 天自動退休）
    └── signals.jsonl      # 只增不改的測驗作答證據紀錄
```

### 3. 四階段完整使用流程

#### 階段一：首次使用自動建檔（約 10 分鐘，7 題行為訪談）

當 `~/.explain-this/LEARNER.md` 還不存在時，即使你直接貼一篇論文叫它「帶我讀懂」，`explain-this` 也會先停下來做一次約 10 分鐘、一次一題的建檔訪談。這 7 題刻意問你的真實行為，而不是空泛的自我評估：

1. 你熟到能教別人的 2 到 3 個領域（建立你的深厚知識類比庫，不限工作領域）。
2. 最近一次你真正透徹理解某件事的經過（抓出你的學習入口模式）。
3. 相反地，一次學到一半卡關放棄的經驗（初始化薄弱知識與弱點種子）。
4. 打開論文或長文時你實際先看哪裡（摘要、圖表、略讀全篇或從頭細讀）。
5. 什麼會讓你真正相信一個解釋（數學推導、可跑的範例，還是背景動機故事）。
6. 今年你想做出什麼或成為什麼樣的人（Formation Goals，讓每次講解都接上你的長期目標）。
7. 超出舒適圈的講法會讓你興奮還是疲憊（設定 Stretch Policy 抗過擬合，預設約每 5 次有 1 次刻意用陌生框架開場）。

接著確認三個設定：預設深度（`orient`／`working`／`rederivable`）、預設輸出位置（對話框、Obsidian 筆記資料夾或 HTML 檔），以及測驗閘門（`gate`／`appendix`／`off`）。完成後它會展示整份 `LEARNER.md` 草稿讓你修正，才正式開始講解。

#### 階段二：依載體轉接器與深度檔位講解

每次講解前都會先讀 `LEARNER.md`，自動套用對應的轉接器（Adapter）：

* **論文／PDF（`paper.md`）**：按證據順序讀（摘要 → 圖表與說明 → 結果 → 方法 → 討論），特別點出「作者實際測了什麼」與「標題宣稱了什麼」之間的落差。
* **文章／專欄（`article.md`）**：拆解論點推進弧線，分清哪些是論證、哪些只是斷言，並直指論證最弱的一環。
* **程式碼／Diff／Repo（`code.md`）**：聚焦「行為改變與設計意圖」，沿著一條代表性端對端路徑講解，區分核心想法與管線樣板，特別警覺「行數很少但行為影響半徑很大」的改動。

講解固定沿著五段骨架展開：**Why does this exist（為何存在）→ The one idea（唯一核心句）→ How it works（運作機制，依個人背景跳過已知並用熟悉領域類比）→ What can you now do（對應你的養成目標，現在你能做什麼）→ Check yourself（檢核測驗）**。

單次提問可隨時用口語覆蓋預設深度檔位：

| 深度檔位 | 目標程度 | 測驗題數與配比 | 單次覆蓋說法 |
| --- | --- | --- | --- |
| `orient` | 5 分鐘快速定位 | 3 題（全貌 + 核心概念，不考細部機制） | 「先幫我快速定位就好」「just orient me」「quick pass」 |
| `working`（預設） | 能用白話講給同事聽 | 5 題（2 題關鍵回憶 + 2 題跨場景遷移 + 1 題三句話回講） | 不特別指定即採預設 |
| `rederivable` | 能自己重推或從頭實作 | 7 至 8 題（working 配比加上 `derivation` 推導題） | 「帶我深挖到能自己重寫」「really grok」「go deep」 |

#### 階段三：原稿測驗與防膨脹評分

測驗題採兩階段產生：**直接從原始論文或程式碼出題，而非從剛生成的講解文字出題**，避免變成照抄剛讀過句子的回音題。

作答時你直接用自己的話自由回答（也可以隨時說「跳過」，系統會照實記錄）。評分一律由 Agent 對照原稿與評分準則給出 `hit`、`partial` 或 `miss`（不讓使用者自我打分以免過度寬鬆）。只要答錯（`miss`），Agent 會當場**換一條完全不同的路徑重新講解**，再把卡片存進 `~/.explain-this/memory/cards.jsonl`。

#### 階段四：SM-2 間隔複習與證據驅動弱點自適應

往後想複習時，只要在對話中說 `explain-this review`、「複習卡片」或「出題考我」：

* 系統呼叫零相依腳本 `skills/explain-this/scripts/sm2.ts due` 抓出今天到期、最逾期的卡片（每次預設上限 8 張）。
* 每答完一題呼叫 `sm2.ts grade <id> <hit|partial|miss>` 更新間隔並寫入 `signals.jsonl`；當某張卡間隔超過約 120 天即自動退休（`retired`），不想再被考某張卡也可請 Agent 標為 `suspended`。
* 每次複習結束後自動呼叫 `skills/explain-this/scripts/scan-signals.ts scan`：只有當**同一標籤（`terminology`、`mechanism`、`derivation`、`transfer`、`big-picture`）在 60 天內跨至少 2 份不同材料累計錯滿 4 次**，才會提議寫入 `LEARNER.md` 的 `Known Weak Patterns`，並附上可稽核證據（例如 `[evidence: 5 misses / 3 artifacts, Jul-Sep]`）。單次考差絕不會被貼標籤。
* 弱點也會復原：當 `scan-signals.ts heal` 偵測到該標籤最近 6 次作答命中率達 80% 以上，就會提議把該條弱點從 `LEARNER.md` 退休。若你覺得某題出得不好，直接反映即可把該次訊號標記為 `"excluded": true`，不污染個人檔案。

你也可以直接在終端機檢查自己的卡片統計（支援 Node 22.18+／23.6+、Node 22.6–22.17 加 `--experimental-strip-types`，或 Bun，無需安裝任何套件）：

```bash
node skills/explain-this/scripts/sm2.ts stats
node skills/explain-this/scripts/sm2.ts due --limit 8
node skills/explain-this/scripts/scan-signals.ts scan
node skills/explain-this/scripts/scan-signals.ts heal
```

### 4. `explain-this` 實戰範例

#### 範例 4-1：第一次使用並讀懂一篇技術論文 PDF

**使用場景**：下載了一篇注意力機制或分散式共識論文 PDF，不想只看 AI 吐出五點條列摘要就關掉。

**直接輸入**：

```text
帶我讀懂 ~/papers/raft-extended.pdf，我想達到能對同事講清楚核心機制的程度。
```

**實際互動流程**：

1. **若為首次使用**：Agent 先暫停解釋論文，逐題問完 7 個學習行為問題並確認預設設定，產出 `~/.explain-this/LEARNER.md` 讓你校對。
2. **正式講解**：依 `paper.md` 轉接器拆解 Raft 為何要取代 Paxos（可理解性切分）、一句話核心（Leader election + Log replication + Safety 三段解耦）、用你 `LEARNER.md` 裡熟悉的領域打比方講解 term 與 log matching，並連結到你的養成目標。
3. **檢核測驗（5 題）**：出題例如「如果舊 Leader 在網路分區恢復後收到較高 term 的 AppendEntries，會發生什麼事？若沒有這個規則哪個安全性質會破掉？」你用白話作答後，Agent 依原稿評分並存入 `cards.jsonl`。

#### 範例 4-2：接手高風險 PR Diff 或陌生程式碼庫

**使用場景**：同事發了一個改動 12 個檔案的並行佇列重構 PR，你要做 Code Review 並在下週接手維護。

**直接輸入**：

```text
explain this diff：幫我讀懂目前 git diff HEAD~1 的行為變化，我要真的搞懂（go deep），最後跟我說哪個地方亂改最容易出事。
```

**實際互動流程**：

* 覆蓋深度檔位為 `rederivable`，啟用 `code.md` 轉接器。
* Agent 會先讀周圍既有程式碼與測試，再沿著一筆請求的端對端執行順序說明行為前後差異，點出哪 30 行是真正的核心設計、哪 200 行只是管線搬運，最後出 7 至 8 題（含推導與並行遷移題，例如「兩支 worker 同時重試同一筆 job 時會走哪個分支？」）。

#### 範例 4-3：每週五分鐘間隔複習與查看個人學習進度

**使用場景**：已經用 `explain-this` 讀過 4 篇論文與 2 個模組，想趁空檔複習到期卡片。

**直接輸入**：

```text
explain-this review
```

**實際互動流程**：

* Agent 執行 `sm2.ts due`，逐題出 8 張內最逾期的卡片。
* 假設你在 `derivation` 標籤的推導題答錯，Agent 先標記 `miss`，接著換一種更直覺的視覺或數值例子重新講解，最後在結尾回報分數（例如 `6/8`，兩題 `derivation` 失誤）並執行 `scan-signals.ts scan`／`heal`，只有跨過證據門檻時才向你提案更新 `LEARNER.md`。
* 之後你在新對話請它講解新文章時，若有卡片到期，它只會輕輕提醒一句「有 4 張卡到期，要先複習還是講完再複習？」，不會強行打斷。

## 五、跨技能實戰組合技（Combo Playbooks）

這四項能力各自獨立，但串在一起用威力更大。以下四組是最常見的雙步與三步接力：

### 組合 1：陌生領域開新專案（`/reframe` 軌道 A → `/be-delusional`）

1. 先用 `/reframe` 補齊領域專家詞彙與盲點，避免需求本身方向就偏了。
2. 確認術語後，若實作目標仍偏保守，接著把改寫結果丟給 `/be-delusional` 拉高效能或系統化驗證門檻。

```text
# 第一步：先拿到精準術語與盲點
/reframe 我們要做台灣中英夾雜的即時語音客服，現在常常唸錯多音字、而且講完一句要等 3 秒才出聲。

# 第二步：確認術語後，針對首包延遲與評測基線拉高量級
/be-delusional 沿用剛剛確認的 G2P 多音字消歧與 Streaming TTS 方向，把 TTFA 壓到 300ms 以內，並建立中英夾雜 CER 與多音字回歸測試集。
```

### 組合 2：接手零測試的遺留系統重構（`explain-this` → `/be-delusional`）

1. 先用 `explain-this`（`working` 或 `rederivable`）把老模組的真實行為路徑與危險改動點讀透。
2. 再呼叫 `/be-delusional` 啟動 Phase 1 characterization tests 閘門與 `git worktree` 隔離瘦身。

```text
# 第一步：先建立行為心智模型，不急著改程式
帶我讀懂 src/legacy-sync/ 的端對端資料流，重點標出哪些地方改動最容易破壞資料一致性。

# 第二步：鎖住基線再砍半
/be-delusional 重構並瘦身 src/legacy-sync/，維持所有外部同步行為不變。
```

### 組合 3：專案規則膨脹、AI 越跑越不穩（`/poteto audit` → `/be-delusional` → `--ablate`）

1. 先用 `/poteto audit` 唯讀盤點全部 `AGENTS.md`、`CLAUDE.md`、內部規格檔與本地技能，列出「重述程式碼的死文字」與 `A1` 類規則清單後停等確認。
2. 經你核准後，再刪除無用散文並用 `/be-delusional` 把原本靠文字叮嚀的約束，一次性系統化成 ESLint 規則、型別或 CI 閘門。
3. 最後對仍存疑的剩餘 skill 跑 `/poteto audit --ablate`，在觸發域對齊下用盲測計分卡與開啟率決定去留。

### 組合 4：把論文方法實際導入產品（`explain-this` → `/reframe` 軌道 B → `/poteto prototype`）

1. 用 `explain-this` 加上 `go deep` 讀懂論文的方法與限制（特別是「實驗測了什麼 vs 標題宣稱什麼」）。
2. 用 `/reframe` 軌道 B 檢查「我們真的需要整套搬這篇論文的架構嗎？有沒有更簡單的上游解法？」
3. 若仍有 2 至 3 種作法難分高下，交給 `/poteto prototype` 寫最小隔離原型，用實跑指標拍板。

## 六、常見誤區與防踩雷清單

1. **誤把詞庫整份貼進對話框**：你不需要手動讀取或貼上 `skills/reframe/references/*.md`。直接呼叫 `/reframe` 描述症狀與檔案路徑，讓它透過 `INDEX.md` 按需挑單一詞庫與對應詞條即可，避免稀釋注意力。
2. **對薄測試老程式硬加 `--run`**：`/be-delusional` 預設停等正是為了讓你先審查 Phase 1 的 characterization tests 範圍與誠實下限。高風險模組請先看過重寫 Prompt 再放行，不要盲目加 `--run`。
3. **期待 `/poteto audit --run` 直接幫你修好檔案**：`audit` 刻意設計成永遠唯讀並忽略 `--run`。正確流程是先看 `file:line` 報告，再明確指定「套用編號 1、3、4」。
4. **把 `explain-this` 當作快速 TL;DR 工具**：如果只是要 3 條重點，直接請 Agent 摘要更快；`explain-this` 會走 5 段骨架、出原稿測驗並寫入 `cards.jsonl`，適合你真的打算長期記住或拿來實作的材料。
5. **手動刪改或清空 `~/.explain-this/memory/`**：`LEARNER.md` 你可以放心親手編修，但 `cards.jsonl` 與 `signals.jsonl` 應透過 `sm2.ts` 與 `scan-signals.ts` 維護，避免弄壞 JSONL 格式或遺失長期複習紀錄。
6. **已經很清楚的小任務還硬套流程**：如果需求早就寫明目標、驗收標準、檔案路徑與邊界，直接執行即可；就算呼叫了 `/poteto`，遇到這類任務也會自動觸發 `Fast exit` 讓你直接開工。
